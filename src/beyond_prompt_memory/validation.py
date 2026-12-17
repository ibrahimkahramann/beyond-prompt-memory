"""Dataset integrity and leakage verification across extraction, validation, and test splits."""

from __future__ import annotations

import re
from typing import Dict, List, Sequence, Set, Tuple

from beyond_prompt_memory.schemas import ContrastivePair, TaskExample


def _normalize_text(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def _token_set(text: str) -> Set[str]:
    return set(_normalize_text(text).split())


def _jaccard(a: Set[str], b: Set[str]) -> float:
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def validate_dataset_integrity(
    extraction_pairs: Sequence[ContrastivePair],
    validation_examples: Sequence[TaskExample],
    test_examples: Sequence[TaskExample],
    held_out_task_family: str = "option_comparison",
    near_duplicate_jaccard: float = 0.85,
) -> Dict[str, object]:
    """Verify split disjointness, OOD holdout isolation, and near-duplicate leakage."""
    errors: List[str] = []
    warnings: List[str] = []

    # 1. Held-out task family MUST NOT appear in extraction or validation.
    for pair in extraction_pairs:
        if pair.task_family == held_out_task_family:
            errors.append(
                f"Held-out task family '{held_out_task_family}' leaked into extraction pair '{pair.id}'."
            )
    for ex in validation_examples:
        if ex.task_family == held_out_task_family:
            errors.append(
                f"Held-out task family '{held_out_task_family}' leaked into validation example '{ex.id}'."
            )

    # 2. Check ID uniqueness within and across splits.
    all_ids: Dict[str, str] = {}
    for split_name, items in [
        ("extraction", extraction_pairs),
        ("validation", validation_examples),
        ("test", test_examples),
    ]:
        for item in items:
            if item.id in all_ids:
                errors.append(
                    f"Duplicate ID '{item.id}' found in '{split_name}' and '{all_ids[item.id]}'."
                )
            all_ids[item.id] = split_name

    # 3. Exact & near-duplicate prompt leakage across distinct splits.
    split_prompts: List[Tuple[str, str, str, Set[str]]] = []
    for pair in extraction_pairs:
        split_prompts.append(
            ("extraction", pair.id, _normalize_text(pair.user_query), _token_set(pair.user_query))
        )
    for ex in validation_examples:
        split_prompts.append(
            ("validation", ex.id, _normalize_text(ex.prompt), _token_set(ex.prompt))
        )
    for ex in test_examples:
        split_prompts.append(
            ("test", ex.id, _normalize_text(ex.prompt), _token_set(ex.prompt))
        )

    for i in range(len(split_prompts)):
        s_a, id_a, norm_a, tok_a = split_prompts[i]
        for j in range(i + 1, len(split_prompts)):
            s_b, id_b, norm_b, tok_b = split_prompts[j]
            if s_a == s_b:
                continue
            if norm_a == norm_b:
                errors.append(f"Exact prompt leakage between {s_a}:{id_a} and {s_b}:{id_b}.")
            elif _jaccard(tok_a, tok_b) >= near_duplicate_jaccard:
                warnings.append(
                    f"High lexical overlap (>={near_duplicate_jaccard}) between {s_a}:{id_a} and {s_b}:{id_b}."
                )

    return {
        "ok": len(errors) == 0,
        "errors": errors,
        "warnings": warnings,
        "counts": {
            "extraction_pairs": len(extraction_pairs),
            "validation_examples": len(validation_examples),
            "test_examples": len(test_examples),
        },
    }
