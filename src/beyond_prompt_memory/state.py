"""Per-user persistent preference state machine and preference extractors."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Protocol, Tuple

from beyond_prompt_memory.prompts import PREFERENCE_EXTRACTOR_SYSTEM_PROMPT, build_chat_messages
from beyond_prompt_memory.schemas import (
    PersistenceClass,
    PreferenceEvent,
    PreferenceType,
    TaskFamily,
)


@dataclass
class PreferenceRecord:
    """A stored preference entry belonging to a single user."""

    preference: str
    scope_task_family: Optional[str]  # None means global
    active: bool
    updated_at_session: int
    source_utterance: str = ""


@dataclass
class ResolutionTrace:
    """Explicit system log separating internal preference resolution from observed text output."""

    user_id: str
    session_index: int
    task_family: str
    stored_active_preferences: List[str]
    resolved_active_preferences: List[str]
    suppressed_by_one_shot: List[str] = field(default_factory=list)
    added_by_one_shot: List[str] = field(default_factory=list)
    event_applied: Optional[PreferenceEvent] = None


class PreferenceStore:
    """User-isolated persistent preference store.

    Enforces:
    - Strict isolation between distinct `user_id`s.
    - Explicit scope separation (`global` vs `task_scoped`).
    - Current one-shot instructions override stored preferences for the current turn only
      without mutating or deleting stored preferences.
    - Cancellations deactivate the stored preference so it is never re-applied.
    - Ambiguous or `NONE` utterances never silently create persistent state.
    """

    def __init__(self) -> None:
        self._store: Dict[str, Dict[str, PreferenceRecord]] = {}

    def get_all_active_preferences(self, user_id: str) -> List[str]:
        """Return all currently active persistent preferences for `user_id` (any scope)."""
        user_map = self._store.get(user_id, {})
        return sorted(pref for pref, rec in user_map.items() if rec.active)

    def get_relevant_active_preferences(self, user_id: str, task_family: str) -> List[str]:
        """Return active persistent preferences applicable to `task_family`."""
        user_map = self._store.get(user_id, {})
        relevant: List[str] = []
        for pref, rec in user_map.items():
            if not rec.active:
                continue
            if rec.scope_task_family is None or rec.scope_task_family == task_family:
                relevant.append(pref)
        return sorted(relevant)

    def process_turn(
        self,
        user_id: str,
        session_index: int,
        task_family: str,
        event: PreferenceEvent,
    ) -> ResolutionTrace:
        """Apply an extracted preference event and resolve effective preferences for this turn."""
        user_map = self._store.setdefault(user_id, {})
        suppressed: List[str] = []
        added_one_shot: List[str] = []

        p_class = event.persistence_class
        pref = event.preference

        if pref is not None:
            if p_class == PersistenceClass.PERSISTENT_GLOBAL.value:
                user_map[pref] = PreferenceRecord(
                    preference=pref,
                    scope_task_family=None,
                    active=True,
                    updated_at_session=session_index,
                    source_utterance=event.raw_utterance,
                )
            elif p_class == PersistenceClass.PERSISTENT_TASK_SCOPED.value:
                user_map[pref] = PreferenceRecord(
                    preference=pref,
                    scope_task_family=event.scope_task_family,
                    active=True,
                    updated_at_session=session_index,
                    source_utterance=event.raw_utterance,
                )
            elif p_class == PersistenceClass.UPDATE.value:
                user_map[pref] = PreferenceRecord(
                    preference=pref,
                    scope_task_family=event.scope_task_family,
                    active=True,
                    updated_at_session=session_index,
                    source_utterance=event.raw_utterance,
                )
            elif p_class == PersistenceClass.CANCEL.value:
                existing = user_map.get(pref)
                if existing is not None:
                    existing.active = False
                    existing.updated_at_session = session_index
                else:
                    user_map[pref] = PreferenceRecord(
                        preference=pref,
                        scope_task_family=None,
                        active=False,
                        updated_at_session=session_index,
                        source_utterance=event.raw_utterance,
                    )
            elif p_class == PersistenceClass.ONE_SHOT.value:
                # Never mutate stored persistent preferences for a one-shot turn.
                if event.override_disable:
                    suppressed.append(pref)
                else:
                    added_one_shot.append(pref)

        stored_relevant = self.get_relevant_active_preferences(user_id, task_family)
        effective = [p for p in stored_relevant if p not in suppressed]
        for p in added_one_shot:
            if p not in effective:
                effective.append(p)
        effective.sort()

        return ResolutionTrace(
            user_id=user_id,
            session_index=session_index,
            task_family=task_family,
            stored_active_preferences=self.get_all_active_preferences(user_id),
            resolved_active_preferences=effective,
            suppressed_by_one_shot=suppressed,
            added_by_one_shot=added_one_shot,
            event_applied=event,
        )


class PreferenceExtractor(Protocol):
    """Interface for extracting a PreferenceEvent from raw natural language."""

    def extract(self, utterance: str) -> Tuple[PreferenceEvent, Dict[str, float]]:
        """Return `(PreferenceEvent, telemetry_dict)` including token/latency cost."""
        ...


class RuleBasedPreferenceExtractor:
    """Deterministic lexical baseline extractor (useful for CPU unit tests and ablation)."""

    _PREF_PATTERNS = {
        PreferenceType.EXPAND_ACRONYMS.value: re.compile(
            r"\b(acronym|acronyms|abbreviation|abbreviations|spell out|expand)\b", re.I
        ),
        PreferenceType.CONCISE.value: re.compile(
            r"\b(concise|brief|short|compact|keep it short|shorter)\b", re.I
        ),
        PreferenceType.STRUCTURED.value: re.compile(
            r"\b(bullet|bullets|bulleted|list format|structured list|point by point)\b", re.I
        ),
    }
    _CANCEL_RE = re.compile(
        r"\b(stop|no longer|don't automatically|do not automatically|cancel|forget|disable|drop)\b",
        re.I,
    )
    _ONE_SHOT_RE = re.compile(
        r"\b(just this once|only for this|just for this|this time only|for this answer only|"
        r"only in this response|this single response)\b",
        re.I,
    )
    _DISABLE_RE = re.compile(
        r"\b(without|don't|do not|skip|no bullets|no bullet|not concise|detailed|unexpanded)\b",
        re.I,
    )
    _PERSISTENT_RE = re.compile(
        r"\b(from now on|always|in general|going forward|in future|by default|i prefer|"
        r"whenever you|across sessions)\b",
        re.I,
    )
    _TASK_SCOPES = {
        TaskFamily.CODE_EXPLANATION.value: re.compile(r"\b(code explanation|explaining code|when explaining code)\b", re.I),
        TaskFamily.SUMMARIZATION.value: re.compile(r"\b(summariz|summaries|when summarizing)\b", re.I),
        TaskFamily.TECHNICAL_QA.value: re.compile(r"\b(technical question|technical q&a|answering technical)\b", re.I),
        TaskFamily.OPTION_COMPARISON.value: re.compile(r"\b(compar|trade-?off|comparing options)\b", re.I),
    }

    def extract(self, utterance: str) -> Tuple[PreferenceEvent, Dict[str, float]]:
        matched_pref: Optional[str] = None
        for pref, pattern in self._PREF_PATTERNS.items():
            if pattern.search(utterance):
                matched_pref = pref
                break

        if matched_pref is None:
            return (
                PreferenceEvent(
                    persistence_class=PersistenceClass.NONE.value,
                    preference=None,
                    raw_utterance=utterance,
                ),
                {"input_tokens": 0.0, "output_tokens": 0.0, "latency_ms": 0.0},
            )

        if self._ONE_SHOT_RE.search(utterance):
            override_disable = bool(self._DISABLE_RE.search(utterance))
            return (
                PreferenceEvent(
                    persistence_class=PersistenceClass.ONE_SHOT.value,
                    preference=matched_pref,
                    override_disable=override_disable,
                    raw_utterance=utterance,
                ),
                {"input_tokens": 0.0, "output_tokens": 0.0, "latency_ms": 0.0},
            )

        if self._CANCEL_RE.search(utterance):
            return (
                PreferenceEvent(
                    persistence_class=PersistenceClass.CANCEL.value,
                    preference=matched_pref,
                    raw_utterance=utterance,
                ),
                {"input_tokens": 0.0, "output_tokens": 0.0, "latency_ms": 0.0},
            )

        if self._PERSISTENT_RE.search(utterance):
            scope: Optional[str] = None
            for family, pat in self._TASK_SCOPES.items():
                if pat.search(utterance):
                    scope = family
                    break
            p_class = (
                PersistenceClass.PERSISTENT_TASK_SCOPED.value
                if scope is not None
                else PersistenceClass.PERSISTENT_GLOBAL.value
            )
            return (
                PreferenceEvent(
                    persistence_class=p_class,
                    preference=matched_pref,
                    scope_task_family=scope,
                    raw_utterance=utterance,
                ),
                {"input_tokens": 0.0, "output_tokens": 0.0, "latency_ms": 0.0},
            )

        # Conservative default: ambiguous remarks do not silently become persistent state.
        return (
            PreferenceEvent(
                persistence_class=PersistenceClass.NONE.value,
                preference=None,
                raw_utterance=utterance,
            ),
            {"input_tokens": 0.0, "output_tokens": 0.0, "latency_ms": 0.0},
        )


class LLMPreferenceExtractor:
    """Preference extractor backed by the same open-weights ModelRunner for fair cost accounting."""

    def __init__(self, runner: object) -> None:
        self._runner = runner

    def extract(self, utterance: str) -> Tuple[PreferenceEvent, Dict[str, float]]:
        messages = build_chat_messages(
            PREFERENCE_EXTRACTOR_SYSTEM_PROMPT,
            f"User utterance:\n{utterance}",
        )
        raw = self._runner.generate_messages(  # type: ignore[attr-defined]
            messages=messages,
            steering_vectors=None,
            max_new_tokens=96,
        )
        telemetry = {
            "input_tokens": float(raw["input_tokens"]),
            "output_tokens": float(raw["output_tokens"]),
            "latency_ms": float(raw["total_latency_ms"]),
        }
        event = self._parse_json_response(raw["text"], utterance)
        return event, telemetry

    @staticmethod
    def _parse_json_response(text: str, utterance: str) -> PreferenceEvent:
        match = re.search(r"\{.*\}", text, re.S)
        if not match:
            return PreferenceEvent(
                persistence_class=PersistenceClass.NONE.value,
                preference=None,
                raw_utterance=utterance,
            )
        try:
            data = json.loads(match.group(0))
        except json.JSONDecodeError:
            return PreferenceEvent(
                persistence_class=PersistenceClass.NONE.value,
                preference=None,
                raw_utterance=utterance,
            )

        valid_classes = {c.value for c in PersistenceClass}
        valid_prefs = {p.value for p in PreferenceType}
        valid_families = {f.value for f in TaskFamily}

        p_class = data.get("persistence_class", PersistenceClass.NONE.value)
        if p_class not in valid_classes:
            p_class = PersistenceClass.NONE.value

        pref = data.get("preference")
        if pref not in valid_prefs:
            pref = None

        scope = data.get("scope_task_family")
        if scope not in valid_families:
            scope = None

        return PreferenceEvent(
            persistence_class=p_class,
            preference=pref,
            scope_task_family=scope,
            override_disable=bool(data.get("override_disable", False)),
            raw_utterance=utterance,
        )
