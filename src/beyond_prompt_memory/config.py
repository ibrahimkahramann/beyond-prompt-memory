"""Configuration dataclasses for reproducible experiments."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional


@dataclass(frozen=True)
class ModelConfig:
    """Open-weights model and decoding configuration shared across all 5 methods."""

    model_id: str = "Qwen/Qwen3-8B"
    revision: Optional[str] = None
    dtype: str = "bfloat16"
    device_map: str = "auto"
    enable_thinking: bool = False
    do_sample: bool = False
    temperature: float = 0.0
    top_p: float = 1.0
    max_new_tokens: int = 256
    seed: int = 42


@dataclass(frozen=True)
class SteeringSpec:
    """Layer and scalar strength for a single behavioral steering vector."""

    layer: int
    alpha: float
    apply_mode: str = "decode_and_last_prompt"


@dataclass
class SteeringConfig:
    """Per-preference steering configuration selected strictly on the validation split."""

    specs: Dict[str, SteeringSpec] = field(default_factory=dict)
    hybrid_steered_preferences: List[str] = field(default_factory=lambda: ["concise", "structured"])
    vector_bundle_path: Optional[str] = None
    normalize_vectors: bool = True

    def get_spec(self, preference: str) -> Optional[SteeringSpec]:
        return self.specs.get(preference)


@dataclass
class ExperimentConfig:
    """Top-level experiment configuration."""

    experiment_name: str = "pilot_v1"
    model: ModelConfig = field(default_factory=ModelConfig)
    steering: SteeringConfig = field(default_factory=SteeringConfig)
    data_dir: Path = field(default_factory=lambda: Path("data"))
    output_dir: Path = field(default_factory=lambda: Path("outputs"))
    warmup_runs: int = 2
    held_out_task_family: str = "option_comparison"
