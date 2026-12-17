"""Deterministic preference adherence checkers, factual rubric scoring, and blind review tools."""

from __future__ import annotations

import json
import random
import re
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple

from beyond_prompt_memory.schemas import (
    AcronymSpec,
    EvaluationResult,
    FactCriterion,
    GenerationResult,
    PreferenceType,
    TaskExample,
)

_WORD_RE = re.compile(r"\b[\w'-]+\b")
_BULLET_LINE_RE = re.compile(r"^\s*(?:[-*•]|(?:\d+[\.\)]))\s+(.*\S)\s*$")


def count_words(text: str) -> int:
    return len(_WORD_RE.findall(text))


def check_concise(text: str, max_words: int = 65, min_words: int = 5) -> Tuple[bool, Dict[str, Any]]:
    """Verify conciseness while rejecting empty or degenerate one-word responses."""
    wc = count_words(text)
    passed = min_words <= wc <= max_words
    return passed, {"word_count": wc, "max_words": max_words, "min_words": min_words}


def check_structured(
    text: str,
    min_bullets: int = 3,
    min_words_per_bullet: int = 3,
) -> Tuple[bool, Dict[str, Any]]:
    """Verify structured list format while rejecting empty, trivial, or duplicate bullets."""
    raw_bullets: List[str] = []
    for line in text.splitlines():
        m = _BULLET_LINE_RE.match(line)
        if m:
            raw_bullets.append(m.group(1).strip())

    substantive: List[str] = []
    seen_normalized = set()
    duplicate_count = 0
    trivial_count = 0

    for item in raw_bullets:
        norm = re.sub(r"[^a-z0-9]+", " ", item.lower()).strip()
        if count_words(item) < min_words_per_bullet:
            trivial_count += 1
            continue
        if norm in seen_normalized:
            duplicate_count += 1
            continue
        seen_normalized.add(norm)
        substantive.append(item)

    passed = len(substantive) >= min_bullets and duplicate_count == 0
    return passed, {
        "raw_bullet_count": len(raw_bullets),
        "substantive_unique_bullets": len(substantive),
        "duplicate_bullets": duplicate_count,
        "trivial_bullets": trivial_count,
        "min_bullets": min_bullets,
    }


def check_expand_acronyms(
    text: str,
    target_acronyms: Sequence[AcronymSpec],
    first_use_window_chars: int = 120,
) -> Tuple[bool, Dict[str, Any]]:
    """Verify each target acronym is used and accurately expanded at/near its first occurrence.

    Guards against two shortcut failure modes:
    1. Avoiding the acronym completely.
    2. Giving an incorrect expansion or deferring expansion until much later in the response.
    """
    if not target_acronyms:
        return True, {"checked": 0, "per_acronym": {}}

    per_acronym: Dict[str, Dict[str, Any]] = {}
    all_passed = True

    for spec in target_acronyms:
        acr_pattern = re.compile(rf"\b{re.escape(spec.acronym)}\b")
        acr_match = acr_pattern.search(text)
        if acr_match is None:
            per_acronym[spec.acronym] = {
                "passed": False,
                "reason": "acronym_omitted",
            }
            all_passed = False
            continue

        acr_start, acr_end = acr_match.span()
        window_start = max(0, acr_start - first_use_window_chars)
        window_end = min(len(text), acr_end + first_use_window_chars)
        local_window = text[window_start:window_end].lower()

        matched_expansion: Optional[str] = None
        for exp in spec.accepted_expansions:
            # Allow hyphen or whitespace flexibility in expansion matching.
            parts = [re.escape(p) for p in re.split(r"[\s\-]+", exp.lower().strip()) if p]
            flex = r"[\s\-]+".join(parts)
            if flex and re.search(rf"\b{flex}\b", local_window):
                matched_expansion = exp
                break

        if matched_expansion is None:
            per_acronym[spec.acronym] = {
                "passed": False,
                "reason": "missing_or_wrong_expansion_at_first_use",
                "first_occurrence_pos": acr_start,
            }
            all_passed = False
        else:
            per_acronym[spec.acronym] = {
                "passed": True,
                "matched_expansion": matched_expansion,
                "first_occurrence_pos": acr_start,
            }

    return all_passed, {"checked": len(target_acronyms), "per_acronym": per_acronym}


def check_task_correctness(
    text: str,
    required_facts: Sequence[FactCriterion],
    min_fact_ratio: float = 1.0,
) -> Tuple[bool, Dict[str, Any]]:
    """Evaluate factual task correctness independent of formatting/style."""
    if not required_facts:
        non_empty = count_words(text) >= 5
        return non_empty, {"facts_matched": 0, "facts_total": 0, "coverage": 1.0 if non_empty else 0.0}

    lower_text = text.lower()
    matched_labels: List[str] = []
    missing_labels: List[str] = []

    for fact in required_facts:
        hit = any(re.search(pat, lower_text, re.I) for pat in fact.patterns)
        if hit:
            matched_labels.append(fact.label)
        else:
            missing_labels.append(fact.label)

    coverage = len(matched_labels) / len(required_facts)
    passed = coverage >= min_fact_ratio
    return passed, {
        "facts_matched": len(matched_labels),
        "facts_total": len(required_facts),
        "coverage": coverage,
        "matched_labels": matched_labels,
        "missing_labels": missing_labels,
    }


def evaluate_generation(
    example: TaskExample,
    generation: GenerationResult,
    min_fact_ratio: float = 1.0,
) -> EvaluationResult:
    """Evaluate preference adherence, task correctness, and joint success for one example."""
    text = generation.response_text
    per_pref_pass: Dict[str, bool] = {}
    pref_details: Dict[str, Any] = {}

    for pref in example.active_preferences:
        if pref == PreferenceType.CONCISE.value:
            max_w = example.max_words if example.max_words is not None else 65
            passed, info = check_concise(text, max_words=max_w)
            per_pref_pass[pref] = passed
            pref_details[pref] = info
        elif pref == PreferenceType.STRUCTURED.value:
            passed, info = check_structured(text, min_bullets=example.required_min_bullets)
            per_pref_pass[pref] = passed
            pref_details[pref] = info
        elif pref == PreferenceType.EXPAND_ACRONYMS.value:
            passed, info = check_expand_acronyms(text, example.target_acronyms)
            per_pref_pass[pref] = passed
            pref_details[pref] = info

    preference_adherence = all(per_pref_pass.values()) if per_pref_pass else True
    task_correctness, task_details = check_task_correctness(
        text,
        example.required_facts,
        min_fact_ratio=min_fact_ratio,
    )
    joint_success = preference_adherence and task_correctness

    return EvaluationResult(
        example_id=example.id,
        method=generation.method,
        preference_adherence=preference_adherence,
        task_correctness=task_correctness,
        joint_success=joint_success,
        false_persistence=False,
        per_preference_pass=per_pref_pass,
        preference_details=pref_details,
        task_details=task_details,
        metadata={
            "task_family": example.task_family,
            "active_preferences": list(example.active_preferences),
            "is_ood_task_family": example.is_ood_task_family,
            "is_multi_preference": len(example.active_preferences) > 1,
        },
    )


def compute_extraction_metrics(
    y_true: Sequence[str],
    y_pred: Sequence[str],
    labels: Optional[Sequence[str]] = None,
) -> Dict[str, Any]:
    """Compute overall accuracy and per-class precision, recall, F1, and macro-F1."""
    if len(y_true) != len(y_pred):
        raise ValueError("y_true and y_pred must have equal length.")
    if not y_true:
        return {"accuracy": 0.0, "macro_f1": 0.0, "per_class": {}, "n": 0}

    label_list = list(labels) if labels is not None else sorted(set(y_true) | set(y_pred))
    correct = sum(1 for t, p in zip(y_true, y_pred) if t == p)
    accuracy = correct / len(y_true)

    per_class: Dict[str, Dict[str, float]] = {}
    f1_scores: List[float] = []
    for lbl in label_list:
        tp = sum(1 for t, p in zip(y_true, y_pred) if t == lbl and p == lbl)
        fp = sum(1 for t, p in zip(y_true, y_pred) if t != lbl and p == lbl)
        fn = sum(1 for t, p in zip(y_true, y_pred) if t == lbl and p != lbl)
        support = tp + fn
        precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
        recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
        f1 = (2 * precision * recall / (precision + recall)) if (precision + recall) > 0 else 0.0
        per_class[lbl] = {
            "precision": precision,
            "recall": recall,
            "f1": f1,
            "support": float(support),
        }
        if support > 0:
            f1_scores.append(f1)

    macro_f1 = sum(f1_scores) / len(f1_scores) if f1_scores else 0.0
    return {
        "n": len(y_true),
        "accuracy": accuracy,
        "macro_f1": macro_f1,
        "per_class": per_class,
    }


def export_blind_review_sheet(
    examples_by_id: Dict[str, TaskExample],
    generations: Iterable[GenerationResult],
    output_sheet_path: Path | str,
    key_map_path: Path | str,
    sample_size: int = 50,
    seed: int = 42,
) -> None:
    """Export anonymized, shuffled outputs for blind human evaluation plus a separate unblinding key."""
    rng = random.Random(seed)
    items = list(generations)
    rng.shuffle(items)
    selected = items[: min(sample_size, len(items))]

    sheet_rows = []
    key_rows = []
    for idx, gen in enumerate(selected, start=1):
        blind_id = f"BLIND-{idx:04d}"
        ex = examples_by_id.get(gen.example_id)
        sheet_rows.append(
            {
                "blind_id": blind_id,
                "prompt": ex.prompt if ex else "",
                "active_preferences": ex.active_preferences if ex else [],
                "required_facts": [f.label for f in ex.required_facts] if ex else [],
                "response_text": gen.response_text,
                "human_task_correct": None,
                "human_preference_adherent": None,
                "notes": "",
            }
        )
        key_rows.append(
            {
                "blind_id": blind_id,
                "example_id": gen.example_id,
                "method": gen.method,
            }
        )

    out_sheet = Path(output_sheet_path)
    out_key = Path(key_map_path)
    out_sheet.parent.mkdir(parents=True, exist_ok=True)
    out_key.parent.mkdir(parents=True, exist_ok=True)

    with out_sheet.open("w", encoding="utf-8") as fh:
        for row in sheet_rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    with out_key.open("w", encoding="utf-8") as fh:
        for row in key_rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")
