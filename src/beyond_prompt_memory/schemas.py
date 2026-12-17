"""Typed data schemas and JSONL serialization utilities."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from enum import Enum
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Type, TypeVar


class PreferenceType(str, Enum):
    CONCISE = "concise"
    STRUCTURED = "structured"
    EXPAND_ACRONYMS = "expand_acronyms"


class TaskFamily(str, Enum):
    TECHNICAL_QA = "technical_qa"
    SUMMARIZATION = "summarization"
    CODE_EXPLANATION = "code_explanation"
    OPTION_COMPARISON = "option_comparison"


class PersistenceClass(str, Enum):
    PERSISTENT_GLOBAL = "persistent_global"
    PERSISTENT_TASK_SCOPED = "persistent_task_scoped"
    ONE_SHOT = "one_shot"
    UPDATE = "update"
    CANCEL = "cancel"
    NONE = "none"


class MethodName(str, Enum):
    BASELINE = "baseline"
    FULL_PROFILE = "full_profile"
    SELECTIVE_TEXT = "selective_text"
    STEERING = "steering"
    HYBRID = "hybrid"


@dataclass
class FactCriterion:
    """One required factual element with accepted lexical patterns (any match passes)."""

    label: str
    patterns: List[str]


@dataclass
class AcronymSpec:
    """Target technical acronym and acceptable full expansions."""

    acronym: str
    accepted_expansions: List[str]


@dataclass
class TaskExample:
    """Single evaluation or tuning task example."""

    id: str
    split: str  # extraction | validation | test_single | test_multi_pref
    task_family: str
    prompt: str
    active_preferences: List[str] = field(default_factory=list)
    user_profile_preferences: List[str] = field(default_factory=list)
    required_facts: List[FactCriterion] = field(default_factory=list)
    target_acronyms: List[AcronymSpec] = field(default_factory=list)
    max_words: Optional[int] = None
    required_min_bullets: int = 3
    is_ood_task_family: bool = False
    is_negative_control: bool = False
    metadata: Dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "TaskExample":
        facts = [
            FactCriterion(**f) if isinstance(f, dict) else f
            for f in data.get("required_facts", [])
        ]
        acronyms = [
            AcronymSpec(**a) if isinstance(a, dict) else a
            for a in data.get("target_acronyms", [])
        ]
        copied = dict(data)
        copied["required_facts"] = facts
        copied["target_acronyms"] = acronyms
        return cls(**copied)


@dataclass
class ContrastivePair:
    """Paired positive/negative prompt pair for extracting a behavioral steering vector."""

    id: str
    preference: str
    task_family: str
    user_query: str
    positive_system_instruction: str
    negative_system_instruction: str = ""

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ContrastivePair":
        return cls(**data)


@dataclass
class PreferenceEvent:
    """Structured preference update extracted from a user utterance."""

    persistence_class: str  # PersistenceClass value
    preference: Optional[str] = None  # PreferenceType value or None
    scope_task_family: Optional[str] = None  # TaskFamily value when task-scoped
    override_disable: bool = False  # True when one-shot explicitly suppresses a stored preference
    confidence: float = 1.0
    raw_utterance: str = ""


@dataclass
class SessionTurn:
    """One session inside a multi-session evaluation scenario."""

    session_index: int
    user_id: str
    utterance: str
    task_family: str
    is_task_turn: bool = True
    expected_persistence_class: str = PersistenceClass.NONE.value
    expected_event_preference: Optional[str] = None
    expected_active_preferences: List[str] = field(default_factory=list)
    suppressed_preferences: List[str] = field(default_factory=list)
    required_facts: List[FactCriterion] = field(default_factory=list)
    target_acronyms: List[AcronymSpec] = field(default_factory=list)
    max_words: Optional[int] = None
    required_min_bullets: int = 3

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "SessionTurn":
        copied = dict(data)
        copied["required_facts"] = [
            FactCriterion(**f) if isinstance(f, dict) else f
            for f in data.get("required_facts", [])
        ]
        copied["target_acronyms"] = [
            AcronymSpec(**a) if isinstance(a, dict) else a
            for a in data.get("target_acronyms", [])
        ]
        return cls(**copied)


@dataclass
class MultiSessionScenario:
    """Multi-session dialogue sequence testing persistence, exceptions, cancellation, and isolation."""

    scenario_id: str
    description: str
    turns: List[SessionTurn]
    tags: List[str] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "MultiSessionScenario":
        copied = dict(data)
        copied["turns"] = [
            SessionTurn.from_dict(t) if isinstance(t, dict) else t
            for t in data.get("turns", [])
        ]
        return cls(**copied)


@dataclass
class GenerationResult:
    """Full generation output and systems telemetry for a single inference call."""

    example_id: str
    method: str
    response_text: str
    input_tokens: int
    output_tokens: int
    ttft_ms: float
    total_latency_ms: float
    peak_vram_mb: float
    applied_preferences_text: List[str] = field(default_factory=list)
    applied_preferences_steered: List[str] = field(default_factory=list)
    steering_layers: Dict[str, int] = field(default_factory=dict)
    steering_alphas: Dict[str, float] = field(default_factory=dict)
    is_cold_start: bool = False
    model_id: str = ""
    extractor_input_tokens: int = 0
    extractor_output_tokens: int = 0
    extractor_latency_ms: float = 0.0
    metadata: Dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "GenerationResult":
        return cls(**data)


@dataclass
class EvaluationResult:
    """Per-example evaluation metrics."""

    example_id: str
    method: str
    preference_adherence: bool
    task_correctness: bool
    joint_success: bool
    false_persistence: bool = False
    per_preference_pass: Dict[str, bool] = field(default_factory=dict)
    preference_details: Dict[str, Any] = field(default_factory=dict)
    task_details: Dict[str, Any] = field(default_factory=dict)
    metadata: Dict[str, Any] = field(default_factory=dict)


T = TypeVar("T")


def save_jsonl(records: Iterable[Any], path: Path | str) -> None:
    """Serialize dataclass or dict records to a UTF-8 JSONL file."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8") as fh:
        for item in records:
            payload = asdict(item) if hasattr(item, "__dataclass_fields__") else item
            fh.write(json.dumps(payload, ensure_ascii=False) + "\n")


def load_jsonl(path: Path | str, cls: Optional[Type[T]] = None) -> List[Any]:
    """Load records from a JSONL file, optionally deserializing into a dataclass."""
    source = Path(path)
    items: List[Any] = []
    with source.open("r", encoding="utf-8") as fh:
        for line in fh:
            stripped = line.strip()
            if not stripped:
                continue
            raw = json.loads(stripped)
            if cls is not None:
                if hasattr(cls, "from_dict"):
                    items.append(cls.from_dict(raw))  # type: ignore[attr-defined]
                else:
                    items.append(cls(**raw))
            else:
                items.append(raw)
    return items
