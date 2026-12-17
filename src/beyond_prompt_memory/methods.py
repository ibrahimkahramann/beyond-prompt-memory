"""Unified runner for all five compared personalization approaches."""

from __future__ import annotations

from typing import Dict, List, Optional, Sequence

from beyond_prompt_memory.config import SteeringConfig
from beyond_prompt_memory.engine import ModelRunner
from beyond_prompt_memory.prompts import BASE_SYSTEM_PROMPT, build_chat_messages, build_system_prompt
from beyond_prompt_memory.schemas import GenerationResult, MethodName
from beyond_prompt_memory.steering.extractor import SteeringVectorBundle
from beyond_prompt_memory.steering.hooks import ActiveSteering


class PersonalizationMethodRunner:
    """Executes any of the five experimental methods under strictly matched conditions.

    Validity guarantee:
    - `baseline` receives `BASE_SYSTEM_PROMPT` and zero steering vectors.
    - `full_profile` receives all active persistent user preferences in text, zero steering.
    - `selective_text` receives only the task-relevant active preferences in text, zero steering.
    - `steering` receives `BASE_SYSTEM_PROMPT` ONLY (zero past preference text) + steering hooks.
    - `hybrid` steers preferences configured in `steering_config.hybrid_steered_preferences`
      and injects the remaining active preferences as explicit text.
    """

    def __init__(
        self,
        runner: ModelRunner,
        steering_config: Optional[SteeringConfig] = None,
        vector_bundle: Optional[SteeringVectorBundle] = None,
    ) -> None:
        self.runner = runner
        self.steering_config = steering_config or SteeringConfig()
        self.vector_bundle = vector_bundle

    def _build_steering_list(
        self,
        preferences: Sequence[str],
        alpha_override: Optional[float] = None,
    ) -> List[ActiveSteering]:
        steerings: List[ActiveSteering] = []
        for pref in preferences:
            spec = self.steering_config.get_spec(pref)
            if spec is None:
                continue
            alpha = spec.alpha if alpha_override is None else alpha_override
            vector = (
                self.vector_bundle.get_vector(pref, spec.layer)
                if self.vector_bundle is not None
                else None
            )
            steerings.append(
                ActiveSteering(
                    preference=pref,
                    layer=spec.layer,
                    alpha=alpha,
                    vector=vector,
                    apply_mode=spec.apply_mode,
                )
            )
        return steerings

    def run_single(
        self,
        example_id: str,
        method: str,
        user_prompt: str,
        relevant_preferences: Sequence[str],
        full_profile_preferences: Optional[Sequence[str]] = None,
        alpha_override: Optional[float] = None,
        max_new_tokens: Optional[int] = None,
        extra_metadata: Optional[Dict[str, object]] = None,
    ) -> GenerationResult:
        """Run one method on a single task turn and return GenerationResult."""
        method_enum = MethodName(method)
        text_prefs: List[str] = []
        steered_prefs: List[str] = []

        if method_enum == MethodName.BASELINE:
            text_prefs = []
            steered_prefs = []
        elif method_enum == MethodName.FULL_PROFILE:
            profile = (
                list(full_profile_preferences)
                if full_profile_preferences is not None
                else list(relevant_preferences)
            )
            text_prefs = sorted(set(profile))
            steered_prefs = []
        elif method_enum == MethodName.SELECTIVE_TEXT:
            text_prefs = sorted(set(relevant_preferences))
            steered_prefs = []
        elif method_enum == MethodName.STEERING:
            text_prefs = []
            steered_prefs = sorted(set(relevant_preferences))
        elif method_enum == MethodName.HYBRID:
            steerable_set = set(self.steering_config.hybrid_steered_preferences)
            for pref in sorted(set(relevant_preferences)):
                if pref in steerable_set and self.steering_config.get_spec(pref) is not None:
                    steered_prefs.append(pref)
                else:
                    text_prefs.append(pref)
        else:
            raise ValueError(f"Unknown method: {method}")

        system_prompt = build_system_prompt(text_prefs)

        # Hard guard against accidental prompt leakage in pure steering or baseline.
        if method_enum in (MethodName.BASELINE, MethodName.STEERING):
            assert system_prompt == BASE_SYSTEM_PROMPT, (
                f"Prompt leakage detected in {method_enum.value}: system prompt must equal BASE_SYSTEM_PROMPT."
            )

        active_steerings = self._build_steering_list(steered_prefs, alpha_override=alpha_override)
        messages = build_chat_messages(system_prompt, user_prompt)

        raw = self.runner.generate_messages(
            messages=messages,
            steering_vectors=active_steerings,
            max_new_tokens=max_new_tokens,
        )

        return GenerationResult(
            example_id=example_id,
            method=method_enum.value,
            response_text=raw["text"],
            input_tokens=int(raw["input_tokens"]),
            output_tokens=int(raw["output_tokens"]),
            ttft_ms=float(raw["ttft_ms"]),
            total_latency_ms=float(raw["total_latency_ms"]),
            peak_vram_mb=float(raw["peak_vram_mb"]),
            applied_preferences_text=text_prefs,
            applied_preferences_steered=[s.preference for s in active_steerings if s.alpha != 0.0],
            steering_layers={s.preference: s.layer for s in active_steerings},
            steering_alphas={s.preference: s.alpha for s in active_steerings},
            is_cold_start=bool(raw["is_cold_start"]),
            model_id=self.runner.model_id,
            metadata=dict(extra_metadata or {}),
        )
