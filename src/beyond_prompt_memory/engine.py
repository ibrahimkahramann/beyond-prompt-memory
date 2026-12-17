"""Inference engines: open-weights Hugging Face runner with full telemetry + CPU MockRunner."""

from __future__ import annotations

import time
from typing import Any, Dict, List, Optional, Protocol, Sequence

from beyond_prompt_memory.config import ModelConfig
from beyond_prompt_memory.steering.hooks import ActiveSteering, SteeringHookManager


class ModelRunner(Protocol):
    """Minimal inference contract shared by real HF models and deterministic CPU test mocks."""

    model_id: str

    def generate_messages(
        self,
        messages: List[Dict[str, str]],
        steering_vectors: Optional[Sequence[ActiveSteering]] = None,
        max_new_tokens: Optional[int] = None,
    ) -> Dict[str, Any]:
        """Generate a completion and return text plus systems telemetry."""
        ...


class HFModelRunner:
    """Open-weights Hugging Face causal LM runner with exact TTFT, latency, and VRAM telemetry."""

    def __init__(self, config: ModelConfig) -> None:
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer

        self.config = config
        self.model_id = config.model_id
        self._call_count = 0

        dtype_map = {
            "bfloat16": torch.bfloat16,
            "float16": torch.float16,
            "float32": torch.float32,
        }
        torch_dtype = dtype_map.get(config.dtype, torch.bfloat16)

        torch.manual_seed(config.seed)
        if torch.cuda.is_available():
            torch.cuda.manual_seed_all(config.seed)

        self.tokenizer = AutoTokenizer.from_pretrained(
            config.model_id,
            revision=config.revision,
        )
        if self.tokenizer.pad_token_id is None:
            self.tokenizer.pad_token = self.tokenizer.eos_token

        try:
            self.model = AutoModelForCausalLM.from_pretrained(
                config.model_id,
                revision=config.revision,
                dtype=torch_dtype,
                device_map=config.device_map,
            )
        except TypeError:
            self.model = AutoModelForCausalLM.from_pretrained(
                config.model_id,
                revision=config.revision,
                torch_dtype=torch_dtype,
                device_map=config.device_map,
            )
        self.model.eval()
        self.hook_manager = SteeringHookManager(self.model)

    def _format_chat(self, messages: List[Dict[str, str]]) -> str:
        try:
            return self.tokenizer.apply_chat_template(
                messages,
                tokenize=False,
                add_generation_prompt=True,
                enable_thinking=self.config.enable_thinking,
            )
        except TypeError:
            return self.tokenizer.apply_chat_template(
                messages,
                tokenize=False,
                add_generation_prompt=True,
            )

    def generate_messages(
        self,
        messages: List[Dict[str, str]],
        steering_vectors: Optional[Sequence[ActiveSteering]] = None,
        max_new_tokens: Optional[int] = None,
    ) -> Dict[str, Any]:
        import torch

        self._call_count += 1
        prompt_text = self._format_chat(messages)
        device = next(self.model.parameters()).device
        encoded = self.tokenizer(prompt_text, return_tensors="pt").to(device)
        input_tokens = int(encoded["input_ids"].shape[1])

        first_token_time: List[float] = []
        start_time = time.perf_counter()

        class _FirstTokenTimer:
            """Duck-typed streamer compatible across transformers v4 and v5."""

            def __init__(self) -> None:
                self._seen_prompt = False

            def put(self, value: Any) -> None:
                if not self._seen_prompt:
                    self._seen_prompt = True
                    return
                if not first_token_time:
                    if torch.cuda.is_available():
                        torch.cuda.synchronize()
                    first_token_time.append(time.perf_counter())

            def end(self) -> None:
                pass

        if torch.cuda.is_available():
            torch.cuda.synchronize()
            torch.cuda.reset_peak_memory_stats()

        gen_kwargs: Dict[str, Any] = {
            "max_new_tokens": max_new_tokens or self.config.max_new_tokens,
            "do_sample": self.config.do_sample,
            "pad_token_id": self.tokenizer.pad_token_id,
            "streamer": _FirstTokenTimer(),
        }
        if self.config.do_sample:
            gen_kwargs["temperature"] = self.config.temperature
            gen_kwargs["top_p"] = self.config.top_p

        active = list(steering_vectors or [])
        with torch.no_grad(), self.hook_manager.apply(active):
            output_ids = self.model.generate(**encoded, **gen_kwargs)

        if torch.cuda.is_available():
            torch.cuda.synchronize()
            peak_vram_mb = float(torch.cuda.max_memory_allocated() / (1024 * 1024))
        else:
            peak_vram_mb = 0.0

        end_time = time.perf_counter()
        generated_ids = output_ids[0, input_tokens:]
        output_tokens = int(generated_ids.shape[0])
        text = self.tokenizer.decode(generated_ids, skip_special_tokens=True).strip()

        total_latency_ms = (end_time - start_time) * 1000.0
        ttft_ms = (
            (first_token_time[0] - start_time) * 1000.0
            if first_token_time
            else total_latency_ms
        )

        return {
            "text": text,
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "ttft_ms": ttft_ms,
            "total_latency_ms": total_latency_ms,
            "peak_vram_mb": peak_vram_mb,
            "is_cold_start": self._call_count == 1,
        }

    def generate_messages_batch(
        self,
        messages_list: List[List[Dict[str, str]]],
        steering_vectors: Optional[Sequence[ActiveSteering]] = None,
        max_new_tokens: Optional[int] = None,
    ) -> List[Dict[str, Any]]:
        """Left-padded batched generation for high-throughput evaluation on homogeneous steering specs.

        Because left-padding aligns every sequence's final prompt token at index `-1`,
        `decode_and_last_prompt` steering hooks remain mathematically aligned across the batch.
        """
        import torch

        if not messages_list:
            return []
        if len(messages_list) == 1:
            return [
                self.generate_messages(
                    messages_list[0],
                    steering_vectors=steering_vectors,
                    max_new_tokens=max_new_tokens,
                )
            ]

        self._call_count += 1
        prompts = [self._format_chat(msgs) for msgs in messages_list]
        orig_padding_side = self.tokenizer.padding_side
        self.tokenizer.padding_side = "left"
        try:
            device = next(self.model.parameters()).device
            encoded = self.tokenizer(prompts, return_tensors="pt", padding=True).to(device)
        finally:
            self.tokenizer.padding_side = orig_padding_side

        padded_input_len = int(encoded["input_ids"].shape[1])
        true_input_lens = [int(x) for x in encoded["attention_mask"].sum(dim=1).tolist()]

        start_time = time.perf_counter()
        if torch.cuda.is_available():
            torch.cuda.synchronize()
            torch.cuda.reset_peak_memory_stats()

        gen_kwargs: Dict[str, Any] = {
            "max_new_tokens": max_new_tokens or self.config.max_new_tokens,
            "do_sample": self.config.do_sample,
            "pad_token_id": self.tokenizer.pad_token_id,
        }
        if self.config.do_sample:
            gen_kwargs["temperature"] = self.config.temperature
            gen_kwargs["top_p"] = self.config.top_p

        active = list(steering_vectors or [])
        with torch.no_grad(), self.hook_manager.apply(active):
            output_ids = self.model.generate(**encoded, **gen_kwargs)

        if torch.cuda.is_available():
            torch.cuda.synchronize()
            peak_vram_mb = float(torch.cuda.max_memory_allocated() / (1024 * 1024))
        else:
            peak_vram_mb = 0.0

        total_ms = (time.perf_counter() - start_time) * 1000.0
        per_item_ms = total_ms / len(messages_list)

        results: List[Dict[str, Any]] = []
        eos_id = self.tokenizer.eos_token_id
        pad_id = self.tokenizer.pad_token_id
        for i in range(len(messages_list)):
            gen_ids = output_ids[i, padded_input_len:]
            # Count non-pad generated tokens accurately.
            valid_tokens = [
                int(t) for t in gen_ids.tolist() if t != pad_id and t != eos_id
            ]
            text = self.tokenizer.decode(gen_ids, skip_special_tokens=True).strip()
            results.append(
                {
                    "text": text,
                    "input_tokens": true_input_lens[i],
                    "output_tokens": len(valid_tokens),
                    "ttft_ms": 0.0,  # Batched run; single-request TTFT is measured with batch_size=1.
                    "total_latency_ms": per_item_ms,
                    "peak_vram_mb": peak_vram_mb,
                    "is_cold_start": False,
                    "is_batched": True,
                }
            )
        return results


class MockModelRunner:
    """Deterministic CPU mock runner for fast unit testing of all pipelines and evaluators."""

    def __init__(self, model_id: str = "mock/qwen3-8b") -> None:
        self.model_id = model_id
        self.call_history: List[Dict[str, Any]] = []

    def generate_messages(
        self,
        messages: List[Dict[str, str]],
        steering_vectors: Optional[Sequence[ActiveSteering]] = None,
        max_new_tokens: Optional[int] = None,
    ) -> Dict[str, Any]:
        system_text = messages[0]["content"]
        user_text = messages[-1]["content"]
        active_steered = {
            s.preference for s in (steering_vectors or []) if s.alpha != 0.0
        }

        self.call_history.append(
            {
                "messages": messages,
                "steered_preferences": sorted(active_steered),
                "steering_alphas": {s.preference: s.alpha for s in (steering_vectors or [])},
            }
        )

        # Simulate active behaviors from either explicit prompt text or non-zero steering vectors.
        wants_concise = (
            "concise and compact" in system_text.lower() or "concise" in active_steered
        )
        wants_structured = (
            "bulleted list" in system_text.lower() or "structured" in active_steered
        )
        wants_acronyms = (
            "technical acronym" in system_text.lower() or "expand_acronyms" in active_steered
        )

        if "strict preference state classifier" in system_text.lower():
            reply = (
                '{"persistence_class": "none", "preference": null, '
                '"scope_task_family": null, "override_disable": false}'
            )
        else:
            dns_part = (
                "Domain Name System (DNS) translates domain names into IP addresses."
                if wants_acronyms
                else "DNS translates domain names into IP addresses."
            )
            if wants_structured:
                reply = (
                    f"- {dns_part}\n"
                    "- Recursive resolvers query root, TLD, and authoritative servers.\n"
                    "- Caching with TTL values reduces repeated lookup latency."
                )
            elif wants_concise:
                reply = (
                    f"{dns_part} Resolvers query authoritative servers and cache records using TTL."
                )
            else:
                reply = (
                    f"{dns_part} When a client requests a hostname, a recursive resolver checks "
                    "its local cache first. If no valid cached record exists, it queries root "
                    "nameservers, top-level domain servers, and finally the authoritative "
                    "nameserver to retrieve the IP address, caching the result according to its "
                    "time-to-live value so subsequent lookups complete much faster."
                )

        input_tokens = len((system_text + " " + user_text).split())
        output_tokens = len(reply.split())
        return {
            "text": reply,
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "ttft_ms": 5.0,
            "total_latency_ms": 20.0,
            "peak_vram_mb": 0.0,
            "is_cold_start": len(self.call_history) == 1,
        }

    def generate_messages_batch(
        self,
        messages_list: List[List[Dict[str, str]]],
        steering_vectors: Optional[Sequence[ActiveSteering]] = None,
        max_new_tokens: Optional[int] = None,
    ) -> List[Dict[str, Any]]:
        return [
            self.generate_messages(
                msgs,
                steering_vectors=steering_vectors,
                max_new_tokens=max_new_tokens,
            )
            for msgs in messages_list
        ]
