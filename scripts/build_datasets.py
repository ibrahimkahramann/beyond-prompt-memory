"""Deterministic builder script generating all leakage-free English JSONL benchmark splits.

Usage:
    python scripts/build_datasets.py --output-dir data
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Dict, List

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = REPO_ROOT / "src"
SCRIPTS_DIR = Path(__file__).resolve().parent
for p in (str(SRC_DIR), str(SCRIPTS_DIR)):
    if p not in sys.path:
        sys.path.insert(0, p)

from beyond_prompt_memory.prompts import PREFERENCE_INSTRUCTIONS
from beyond_prompt_memory.schemas import (
    ContrastivePair,
    MultiSessionScenario,
    PreferenceType,
    TaskExample,
    save_jsonl,
)
from beyond_prompt_memory.validation import validate_dataset_integrity

from dataset_bank_seen import (
    EXTRACTION_CODE_ACRONYMS,
    EXTRACTION_CODE_CONCISE,
    EXTRACTION_CODE_STRUCTURED,
    EXTRACTION_QA_ACRONYMS,
    EXTRACTION_QA_CONCISE,
    EXTRACTION_QA_STRUCTURED,
    EXTRACTION_SUMMARIZATION_ACRONYMS,
    EXTRACTION_SUMMARIZATION_CONCISE,
    EXTRACTION_SUMMARIZATION_STRUCTURED,
    VALIDATION_ITEMS,
)
from dataset_bank_sessions import build_multisession_scenarios
from dataset_bank_test_acronyms import TEST_ACRONYMS_ITEMS
from dataset_bank_test_concise import TEST_CONCISE_ITEMS
from dataset_bank_test_multi_and_neg import (
    TEST_MULTI_PREF_ITEMS,
    TEST_NEGATIVE_CONTROL_ITEMS,
)
from dataset_bank_test_structured import TEST_STRUCTURED_ITEMS


def build_extraction_pairs() -> List[ContrastivePair]:
    """Build 108 contrastive pairs (3 prefs x 3 seen families x 12 unique items)."""
    groups = [
        (PreferenceType.CONCISE.value, "technical_qa", EXTRACTION_QA_CONCISE),
        (PreferenceType.CONCISE.value, "summarization", EXTRACTION_SUMMARIZATION_CONCISE),
        (PreferenceType.CONCISE.value, "code_explanation", EXTRACTION_CODE_CONCISE),
        (PreferenceType.STRUCTURED.value, "technical_qa", EXTRACTION_QA_STRUCTURED),
        (PreferenceType.STRUCTURED.value, "summarization", EXTRACTION_SUMMARIZATION_STRUCTURED),
        (PreferenceType.STRUCTURED.value, "code_explanation", EXTRACTION_CODE_STRUCTURED),
        (PreferenceType.EXPAND_ACRONYMS.value, "technical_qa", EXTRACTION_QA_ACRONYMS),
        (PreferenceType.EXPAND_ACRONYMS.value, "summarization", EXTRACTION_SUMMARIZATION_ACRONYMS),
        (PreferenceType.EXPAND_ACRONYMS.value, "code_explanation", EXTRACTION_CODE_ACRONYMS),
    ]

    pairs: List[ContrastivePair] = []
    for pref, family, prompts in groups:
        pos_inst = PREFERENCE_INSTRUCTIONS[pref]
        for idx, query in enumerate(prompts, start=1):
            pairs.append(
                ContrastivePair(
                    id=f"ext_{pref}_{family}_{idx:02d}",
                    preference=pref,
                    task_family=family,
                    user_query=query,
                    positive_system_instruction=pos_inst,
                    negative_system_instruction="",
                )
            )
    return pairs


def _to_examples(items: List[Dict[str, object]], split: str) -> List[TaskExample]:
    examples: List[TaskExample] = []
    for raw in items:
        rec = dict(raw)
        rec["split"] = split
        examples.append(TaskExample.from_dict(rec))
    return examples


def main() -> int:
    parser = argparse.ArgumentParser(description="Build leakage-free benchmark JSONL files.")
    parser.add_argument("--output-dir", default="data")
    args = parser.parse_args()

    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    extraction_pairs = build_extraction_pairs()
    validation_examples = _to_examples(VALIDATION_ITEMS, split="validation")
    test_single_examples = _to_examples(
        TEST_CONCISE_ITEMS + TEST_STRUCTURED_ITEMS + TEST_ACRONYMS_ITEMS,
        split="test_single",
    )
    test_multi_examples = _to_examples(TEST_MULTI_PREF_ITEMS, split="test_multi_pref")
    test_neg_examples = _to_examples(TEST_NEGATIVE_CONTROL_ITEMS, split="test_negative_controls")
    multisession_scenarios = [
        MultiSessionScenario.from_dict(s) for s in build_multisession_scenarios()
    ]

    # Run hard integrity check BEFORE writing final outputs.
    report = validate_dataset_integrity(
        extraction_pairs=extraction_pairs,
        validation_examples=validation_examples,
        test_examples=test_single_examples + test_multi_examples + test_neg_examples,
        held_out_task_family="option_comparison",
    )
    if not report["ok"]:
        print("DATASET VALIDATION FAILED:", report["errors"], file=sys.stderr)
        return 1

    save_jsonl(extraction_pairs, out_dir / "extraction_pairs.jsonl")
    save_jsonl(validation_examples, out_dir / "validation.jsonl")
    save_jsonl(test_single_examples, out_dir / "test_single.jsonl")
    save_jsonl(test_multi_examples, out_dir / "test_multi_pref.jsonl")
    save_jsonl(test_neg_examples, out_dir / "test_negative_controls.jsonl")
    save_jsonl(multisession_scenarios, out_dir / "test_multisession.jsonl")

    print("Successfully built all datasets in:", out_dir.resolve())
    print(f"  extraction_pairs.jsonl       : {len(extraction_pairs)} pairs")
    print(f"  validation.jsonl             : {len(validation_examples)} examples")
    print(f"  test_single.jsonl            : {len(test_single_examples)} examples (30 OOD)")
    print(f"  test_multi_pref.jsonl        : {len(test_multi_examples)} examples (12 OOD)")
    print(f"  test_negative_controls.jsonl : {len(test_neg_examples)} examples (3 OOD)")
    print(
        f"  test_multisession.jsonl      : {len(multisession_scenarios)} scenarios "
        f"({sum(len(s.turns) for s in multisession_scenarios)} turns)"
    )
    print(f"  integrity warnings           : {len(report['warnings'])}")
    if report["warnings"]:
        for w in report["warnings"]:
            print("   WARNING:", w)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
