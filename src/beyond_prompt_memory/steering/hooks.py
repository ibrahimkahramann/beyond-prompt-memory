"""PyTorch forward-hook manager for mid-layer residual stream activation steering."""

from __future__ import annotations

from collections import defaultdict
from contextlib import contextmanager
from dataclasses import dataclass
from typing import Any, Dict, Iterator, List, Sequence


@dataclass(frozen=True)
class ActiveSteering:
    """One steering vector application attached to a specific transformer decoder layer."""

    preference: str
    layer: int
    alpha: float
    vector: Any  # torch.Tensor of shape (hidden_dim,)
    apply_mode: str = "decode_and_last_prompt"


def resolve_decoder_layers(model: Any) -> Sequence[Any]:
    """Locate the transformer decoder layer list across common Hugging Face causal LM architectures."""
    if hasattr(model, "model") and hasattr(model.model, "layers"):
        return model.model.layers
    if hasattr(model, "transformer") and hasattr(model.transformer, "h"):
        return model.transformer.h
    if hasattr(model, "layers"):
        return model.layers
    raise AttributeError(
        f"Could not locate decoder layers on model of type {type(model).__name__}."
    )


class SteeringHookManager:
    """Safely registers and cleans up residual-stream steering hooks on transformer layers.

    Supports:
    - Single or multi-preference additive steering (`h' = h + sum_i alpha_i * v_i`).
    - Exact zero-coefficient control (`alpha == 0.0` registers no modification).
    - Both tuple-returning and tensor-returning Hugging Face decoder layers.
    - KV-cache friendly `decode_and_last_prompt` application mode:
      * During prefill (`seq_len > 1`), adds the steering shift to the last prompt token position.
      * During autoregressive decode (`seq_len == 1`), adds the shift to each newly generated token.
    """

    def __init__(self, model: Any) -> None:
        self._model = model
        self._layers = resolve_decoder_layers(model)

    @property
    def num_layers(self) -> int:
        return len(self._layers)

    @contextmanager
    def apply(self, steerings: Sequence[ActiveSteering]) -> Iterator[None]:
        """Context manager applying all non-zero steering vectors and guaranteeing cleanup."""
        by_layer: Dict[int, List[ActiveSteering]] = defaultdict(list)
        for item in steerings:
            if item.alpha == 0.0:
                # Zero-coefficient control: exact no-op to preserve baseline identity.
                continue
            if not (0 <= item.layer < len(self._layers)):
                raise IndexError(
                    f"Layer index {item.layer} out of range for model with {len(self._layers)} layers."
                )
            by_layer[item.layer].append(item)

        handles: List[Any] = []
        try:
            for layer_idx, items in by_layer.items():
                hook_fn = self._make_layer_hook(items)
                handle = self._layers[layer_idx].register_forward_hook(hook_fn)
                handles.append(handle)
            yield
        finally:
            for handle in handles:
                handle.remove()

    @staticmethod
    def _make_layer_hook(items: List[ActiveSteering]):
        def _hook(_module: Any, _inputs: Any, output: Any) -> Any:
            is_tuple = isinstance(output, tuple)
            hidden_states = output[0] if is_tuple else output

            # Clone once so in-place-unsafe autograd / view buffers are never corrupted.
            modified = hidden_states.clone()
            seq_len = modified.shape[1]

            for spec in items:
                vec = spec.vector.to(device=modified.device, dtype=modified.dtype)
                delta = spec.alpha * vec
                if spec.apply_mode == "all_positions":
                    modified = modified + delta
                elif spec.apply_mode == "last_token_only":
                    if seq_len > 1:
                        modified[:, -1, :] = modified[:, -1, :] + delta
                elif spec.apply_mode == "decode_and_last_prompt":
                    if seq_len > 1:
                        modified[:, -1, :] = modified[:, -1, :] + delta
                    else:
                        modified[:, :, :] = modified[:, :, :] + delta
                else:
                    raise ValueError(f"Unsupported apply_mode: {spec.apply_mode}")

            if is_tuple:
                return (modified,) + output[1:]
            return modified

        return _hook
