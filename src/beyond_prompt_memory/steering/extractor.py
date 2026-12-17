"""Contrastive activation extraction and serialization for steering vector bundles."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence

from beyond_prompt_memory.prompts import BASE_SYSTEM_PROMPT, build_chat_messages
from beyond_prompt_memory.schemas import ContrastivePair
from beyond_prompt_memory.steering.hooks import resolve_decoder_layers


@dataclass
class SteeringVectorBundle:
    """Container mapping `preference -> layer_index -> vector (hidden_dim,)` with provenance."""

    model_id: str
    num_layers: int
    hidden_dim: int
    normalized: bool
    vectors: Dict[str, Dict[int, Any]]  # preference -> {layer_idx: torch.Tensor}
    extraction_metadata: Dict[str, Any] = field(default_factory=dict)

    def get_vector(self, preference: str, layer: int) -> Any:
        if preference not in self.vectors:
            raise KeyError(f"Preference '{preference}' not found in steering bundle.")
        if layer not in self.vectors[preference]:
            raise KeyError(f"Layer {layer} not found for preference '{preference}'.")
        return self.vectors[preference][layer]

    def save(self, path: Path | str) -> None:
        """Persist bundle using torch.save (weights + provenance)."""
        import torch

        target = Path(path)
        target.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "model_id": self.model_id,
            "num_layers": self.num_layers,
            "hidden_dim": self.hidden_dim,
            "normalized": self.normalized,
            "vectors": {
                pref: {int(layer): vec.detach().cpu().float() for layer, vec in layer_map.items()}
                for pref, layer_map in self.vectors.items()
            },
            "extraction_metadata": self.extraction_metadata,
        }
        torch.save(payload, target)

    @classmethod
    def load(cls, path: Path | str) -> "SteeringVectorBundle":
        """Load a persisted steering vector bundle."""
        import torch

        payload = torch.load(Path(path), map_location="cpu", weights_only=False)
        return cls(
            model_id=payload["model_id"],
            num_layers=int(payload["num_layers"]),
            hidden_dim=int(payload["hidden_dim"]),
            normalized=bool(payload["normalized"]),
            vectors=payload["vectors"],
            extraction_metadata=payload.get("extraction_metadata", {}),
        )


def compute_pairs_digest(pairs: Sequence[ContrastivePair]) -> str:
    """Compute a deterministic SHA-256 hash of the extraction pairs for provenance tracking."""
    hasher = hashlib.sha256()
    for pair in sorted(pairs, key=lambda p: p.id):
        hasher.update(
            json.dumps(
                {
                    "id": pair.id,
                    "preference": pair.preference,
                    "task_family": pair.task_family,
                    "user_query": pair.user_query,
                    "pos": pair.positive_system_instruction,
                    "neg": pair.negative_system_instruction,
                },
                sort_keys=True,
            ).encode("utf-8")
        )
    return hasher.hexdigest()[:16]


def extract_contrastive_vectors(
    model: Any,
    tokenizer: Any,
    pairs: Sequence[ContrastivePair],
    model_id: str,
    enable_thinking: bool = False,
    normalize: bool = True,
    target_layers: Optional[Iterable[int]] = None,
) -> SteeringVectorBundle:
    """Extract mean-difference steering vectors across decoder layers from contrastive pairs.

    For each pair `(positive_prompt, negative_prompt)` sharing the exact same `user_query`,
    we capture the residual-stream activation at the final prompt token across each layer and
    compute `v_l = mean(h_pos_l - h_neg_l)`.
    """
    import torch

    layers = resolve_decoder_layers(model)
    num_layers = len(layers)
    selected_layers = sorted(set(target_layers)) if target_layers is not None else list(range(num_layers))

    grouped: Dict[str, List[ContrastivePair]] = {}
    for pair in pairs:
        grouped.setdefault(pair.preference, []).append(pair)

    device = next(model.parameters()).device
    hidden_dim = int(getattr(model.config, "hidden_size", 0))
    result_vectors: Dict[str, Dict[int, Any]] = {}
    raw_norms: Dict[str, Dict[int, float]] = {}

    def _capture_last_token_hidden(system_prompt: str, user_query: str) -> Dict[int, Any]:
        messages = build_chat_messages(system_prompt, user_query)
        try:
            prompt_text = tokenizer.apply_chat_template(
                messages,
                tokenize=False,
                add_generation_prompt=True,
                enable_thinking=enable_thinking,
            )
        except TypeError:
            prompt_text = tokenizer.apply_chat_template(
                messages,
                tokenize=False,
                add_generation_prompt=True,
            )

        encoded = tokenizer(prompt_text, return_tensors="pt").to(device)
        captured: Dict[int, Any] = {}
        handles = []

        def _make_capture(layer_idx: int):
            def _hook(_mod: Any, _inp: Any, out: Any) -> None:
                h = out[0] if isinstance(out, tuple) else out
                captured[layer_idx] = h[0, -1, :].detach().float().cpu()

            return _hook

        for idx in selected_layers:
            handles.append(layers[idx].register_forward_hook(_make_capture(idx)))

        try:
            with torch.no_grad():
                model(**encoded, use_cache=False)
        finally:
            for handle in handles:
                handle.remove()
        return captured

    for pref, pref_pairs in grouped.items():
        accum: Dict[int, Any] = {}
        for pair in pref_pairs:
            pos_sys = (
                f"{BASE_SYSTEM_PROMPT}\n\nActive user preferences:\n- {pair.positive_system_instruction}"
            )
            neg_sys = (
                BASE_SYSTEM_PROMPT
                if not pair.negative_system_instruction
                else f"{BASE_SYSTEM_PROMPT}\n\n{pair.negative_system_instruction}"
            )
            h_pos = _capture_last_token_hidden(pos_sys, pair.user_query)
            h_neg = _capture_last_token_hidden(neg_sys, pair.user_query)
            for idx in selected_layers:
                diff = h_pos[idx] - h_neg[idx]
                if idx not in accum:
                    accum[idx] = diff.clone()
                else:
                    accum[idx] += diff

        count = float(len(pref_pairs))
        result_vectors[pref] = {}
        raw_norms[pref] = {}
        for idx in selected_layers:
            mean_diff = accum[idx] / count
            norm = float(mean_diff.norm(p=2).item())
            raw_norms[pref][idx] = norm
            if normalize and norm > 1e-8:
                mean_diff = mean_diff / norm
            result_vectors[pref][idx] = mean_diff
            if hidden_dim == 0:
                hidden_dim = int(mean_diff.shape[0])

    return SteeringVectorBundle(
        model_id=model_id,
        num_layers=num_layers,
        hidden_dim=hidden_dim,
        normalized=normalize,
        vectors=result_vectors,
        extraction_metadata={
            "num_pairs_total": len(pairs),
            "num_pairs_per_preference": {k: len(v) for k, v in grouped.items()},
            "pairs_digest": compute_pairs_digest(pairs),
            "enable_thinking": enable_thinking,
            "raw_l2_norms": raw_norms,
        },
    )
