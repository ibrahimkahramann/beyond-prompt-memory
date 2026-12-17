"""Automated verification of all generated benchmark splits and multi-session state traces."""

from __future__ import annotations

import sys
import unittest
from collections import Counter
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = REPO_ROOT / "src"
DATA_DIR = REPO_ROOT / "data"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from beyond_prompt_memory.eval.evaluators import compute_extraction_metrics
from beyond_prompt_memory.schemas import (
    ContrastivePair,
    MultiSessionScenario,
    TaskExample,
    load_jsonl,
)
from beyond_prompt_memory.state import PreferenceStore, RuleBasedPreferenceExtractor
from beyond_prompt_memory.validation import validate_dataset_integrity


class TestBenchmarkDatasets(unittest.TestCase):
    def test_split_counts_and_balance(self) -> None:
        extraction = load_jsonl(DATA_DIR / "extraction_pairs.jsonl", ContrastivePair)
        validation = load_jsonl(DATA_DIR / "validation.jsonl", TaskExample)
        test_single = load_jsonl(DATA_DIR / "test_single.jsonl", TaskExample)
        test_multi = load_jsonl(DATA_DIR / "test_multi_pref.jsonl", TaskExample)
        test_neg = load_jsonl(DATA_DIR / "test_negative_controls.jsonl", TaskExample)
        scenarios = load_jsonl(DATA_DIR / "test_multisession.jsonl", MultiSessionScenario)

        self.assertEqual(len(extraction), 108)
        self.assertEqual(len(validation), 36)
        self.assertEqual(len(test_single), 120)
        self.assertEqual(len(test_multi), 48)
        self.assertEqual(len(test_neg), 12)
        self.assertEqual(len(scenarios), 36)

        # Verify 3 preferences x 4 task families x 10 questions in test_single
        cells = Counter((ex.active_preferences[0], ex.task_family) for ex in test_single)
        self.assertEqual(len(cells), 12)
        for cell, count in cells.items():
            self.assertEqual(count, 10, f"Unbalanced cell {cell}: {count}")

        # Verify exactly 30 OOD examples in test_single, all option_comparison
        ood_single = [ex for ex in test_single if ex.is_ood_task_family]
        self.assertEqual(len(ood_single), 30)
        self.assertTrue(all(ex.task_family == "option_comparison" for ex in ood_single))

        # Verify zero leakage and zero near-duplicate warnings across splits
        report = validate_dataset_integrity(
            extraction_pairs=extraction,
            validation_examples=validation,
            test_examples=test_single + test_multi + test_neg,
            held_out_task_family="option_comparison",
        )
        self.assertTrue(report["ok"], f"Dataset validation errors: {report['errors']}")
        self.assertEqual(report["warnings"], [], f"Unexpected overlap warnings: {report['warnings']}")

    def test_multisession_state_machine_and_rule_extractor(self) -> None:
        scenarios = load_jsonl(DATA_DIR / "test_multisession.jsonl", MultiSessionScenario)
        extractor = RuleBasedPreferenceExtractor()

        y_true = []
        y_pred = []
        exact_state_matches = 0
        false_persistence_count = 0
        total_turns = 0

        for scenario in scenarios:
            store = PreferenceStore()
            for turn in scenario.turns:
                total_turns += 1
                event, _ = extractor.extract(turn.utterance)
                trace = store.process_turn(
                    user_id=turn.user_id,
                    session_index=turn.session_index,
                    task_family=turn.task_family,
                    event=event,
                )
                y_true.append(turn.expected_persistence_class)
                y_pred.append(event.persistence_class)
                if sorted(trace.resolved_active_preferences) == sorted(turn.expected_active_preferences):
                    exact_state_matches += 1
                unexpected = set(trace.resolved_active_preferences) - set(turn.expected_active_preferences)
                if unexpected:
                    false_persistence_count += 1

        metrics = compute_extraction_metrics(y_true, y_pred)
        self.assertEqual(metrics["accuracy"], 1.0, f"Rule extractor mismatch: {metrics}")
        self.assertEqual(exact_state_matches, total_turns)
        self.assertEqual(false_persistence_count, 0)


if __name__ == "__main__":
    unittest.main()
