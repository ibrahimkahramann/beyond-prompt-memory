"""Local CPU unit tests verifying state isolation, steering hooks, methods, and evaluators."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

import numpy as np

# Allow running tests directly from repo root without editable install.
REPO_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = REPO_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from beyond_prompt_memory.config import SteeringConfig, SteeringSpec
from beyond_prompt_memory.engine import MockModelRunner
from beyond_prompt_memory.eval.evaluators import (
    check_concise,
    check_expand_acronyms,
    check_structured,
    check_task_correctness,
    compute_extraction_metrics,
    evaluate_generation,
)
from beyond_prompt_memory.eval.metrics import paired_comparison, summarize_experiment
from beyond_prompt_memory.methods import PersonalizationMethodRunner
from beyond_prompt_memory.prompts import BASE_SYSTEM_PROMPT
from beyond_prompt_memory.schemas import (
    AcronymSpec,
    ContrastivePair,
    EvaluationResult,
    FactCriterion,
    MethodName,
    PersistenceClass,
    PreferenceEvent,
    TaskExample,
)
from beyond_prompt_memory.state import PreferenceStore, RuleBasedPreferenceExtractor
from beyond_prompt_memory.steering.hooks import ActiveSteering, SteeringHookManager
from beyond_prompt_memory.validation import validate_dataset_integrity


class _FakeTensor:
    """Minimal numpy-backed tensor shim to test SteeringHookManager without requiring PyTorch on CPU."""

    def __init__(self, arr: np.ndarray) -> None:
        self.arr = np.array(arr, dtype=float)
        self.device = "cpu"
        self.dtype = float

    @property
    def shape(self):
        return self.arr.shape

    def clone(self) -> "_FakeTensor":
        return _FakeTensor(self.arr.copy())

    def to(self, device=None, dtype=None) -> "_FakeTensor":
        return self

    def __rmul__(self, scalar: float) -> "_FakeTensor":
        return _FakeTensor(scalar * self.arr)

    def __add__(self, other: "_FakeTensor") -> "_FakeTensor":
        return _FakeTensor(self.arr + other.arr)

    def __getitem__(self, idx):
        return _FakeTensor(self.arr[idx])

    def __setitem__(self, idx, val):
        self.arr[idx] = val.arr if isinstance(val, _FakeTensor) else val


class _FakeHandle:
    def __init__(self, hooks_list, fn) -> None:
        self._hooks_list = hooks_list
        self._fn = fn

    def remove(self) -> None:
        if self._fn in self._hooks_list:
            self._hooks_list.remove(self._fn)


class _FakeLayer:
    def __init__(self) -> None:
        self.hooks = []

    def register_forward_hook(self, fn):
        self.hooks.append(fn)
        return _FakeHandle(self.hooks, fn)

    def forward(self, hidden: _FakeTensor, as_tuple: bool = True):
        out = (hidden, None) if as_tuple else hidden
        for fn in list(self.hooks):
            out = fn(self, (hidden,), out)
        return out


class _FakeModel:
    def __init__(self, num_layers: int = 4) -> None:
        self.layers = [_FakeLayer() for _ in range(num_layers)]


class TestPreferenceStore(unittest.TestCase):
    def test_multi_session_lifecycle_and_user_isolation(self) -> None:
        store = PreferenceStore()
        ext = RuleBasedPreferenceExtractor()

        # Session 1: User A sets global persistent preference
        ev1, _ = ext.extract("From now on, expand technical acronyms on first use.")
        self.assertEqual(ev1.persistence_class, PersistenceClass.PERSISTENT_GLOBAL.value)
        tr1 = store.process_turn("user_a", 1, "technical_qa", ev1)
        self.assertEqual(tr1.resolved_active_preferences, ["expand_acronyms"])

        # Session 2: User A asks a new question -> preference persists
        ev2, _ = ext.extract("How does DNS work?")
        self.assertEqual(ev2.persistence_class, PersistenceClass.NONE.value)
        tr2 = store.process_turn("user_a", 2, "technical_qa", ev2)
        self.assertEqual(tr2.resolved_active_preferences, ["expand_acronyms"])

        # Session 3: User A requests a one-shot exception -> suppressed for this turn ONLY
        ev3, _ = ext.extract(
            "Just for this answer, explain HTTP vs HTTPS without expanding acronyms."
        )
        self.assertEqual(ev3.persistence_class, PersistenceClass.ONE_SHOT.value)
        self.assertTrue(ev3.override_disable)
        tr3 = store.process_turn("user_a", 3, "technical_qa", ev3)
        self.assertEqual(tr3.resolved_active_preferences, [])
        self.assertEqual(tr3.stored_active_preferences, ["expand_acronyms"])

        # Session 4: Next question -> stored preference re-applies
        ev4, _ = ext.extract("What does a GPU do?")
        tr4 = store.process_turn("user_a", 4, "technical_qa", ev4)
        self.assertEqual(tr4.resolved_active_preferences, ["expand_acronyms"])

        # Session 5: User A cancels preference
        ev5, _ = ext.extract("Stop expanding acronyms automatically.")
        self.assertEqual(ev5.persistence_class, PersistenceClass.CANCEL.value)
        tr5 = store.process_turn("user_a", 5, "technical_qa", ev5)
        self.assertEqual(tr5.resolved_active_preferences, [])
        self.assertEqual(tr5.stored_active_preferences, [])

        # Cross-user isolation: User B is never affected by User A's active preferences
        store.process_turn(
            "user_a",
            6,
            "technical_qa",
            PreferenceEvent(
                persistence_class=PersistenceClass.PERSISTENT_GLOBAL.value,
                preference="concise",
            ),
        )
        tr_b = store.process_turn(
            "user_b",
            1,
            "technical_qa",
            PreferenceEvent(persistence_class=PersistenceClass.NONE.value),
        )
        self.assertEqual(tr_b.resolved_active_preferences, [])


class TestSteeringHookManager(unittest.TestCase):
    def test_zero_alpha_noop_and_prefill_decode_modes(self) -> None:
        model = _FakeModel(num_layers=4)
        mgr = SteeringHookManager(model)
        vec = _FakeTensor(np.array([1.0, 2.0, 3.0]))

        # Alpha = 0.0 registers no hooks at all
        with mgr.apply([ActiveSteering("concise", layer=2, alpha=0.0, vector=vec)]):
            self.assertEqual(len(model.layers[2].hooks), 0)

        # Prefill (seq_len=3) modifies only last token; decode (seq_len=1) modifies token
        prefill_h = _FakeTensor(np.zeros((1, 3, 3)))
        decode_h = _FakeTensor(np.zeros((1, 1, 3)))

        with mgr.apply([ActiveSteering("concise", layer=2, alpha=2.0, vector=vec)]):
            self.assertEqual(len(model.layers[2].hooks), 1)
            out_prefill, _ = model.layers[2].forward(prefill_h, as_tuple=True)
            out_decode = model.layers[2].forward(decode_h, as_tuple=False)

        # Hooks are cleanly removed after exiting context manager
        self.assertEqual(len(model.layers[2].hooks), 0)
        np.testing.assert_allclose(out_prefill.arr[0, 0], [0.0, 0.0, 0.0])
        np.testing.assert_allclose(out_prefill.arr[0, 2], [2.0, 4.0, 6.0])
        np.testing.assert_allclose(out_decode.arr[0, 0], [2.0, 4.0, 6.0])


class TestFiveMethodsAndNoLeakage(unittest.TestCase):
    def test_steering_has_zero_preference_text_in_prompt(self) -> None:
        mock_runner = MockModelRunner()
        cfg = SteeringConfig(
            specs={
                "concise": SteeringSpec(layer=16, alpha=1.5),
                "expand_acronyms": SteeringSpec(layer=20, alpha=1.2),
            },
            hybrid_steered_preferences=["concise"],
        )
        method_runner = PersonalizationMethodRunner(mock_runner, cfg)

        # Steering method must keep BASE_SYSTEM_PROMPT untouched
        steer_res = method_runner.run_single(
            example_id="ex_1",
            method=MethodName.STEERING.value,
            user_prompt="How does DNS work?",
            relevant_preferences=["concise", "expand_acronyms"],
        )
        last_call = mock_runner.call_history[-1]
        self.assertEqual(last_call["messages"][0]["content"], BASE_SYSTEM_PROMPT)
        self.assertEqual(steer_res.applied_preferences_text, [])
        self.assertEqual(steer_res.applied_preferences_steered, ["concise", "expand_acronyms"])

        # Hybrid steers concise and puts expand_acronyms in text
        hybrid_res = method_runner.run_single(
            example_id="ex_1",
            method=MethodName.HYBRID.value,
            user_prompt="How does DNS work?",
            relevant_preferences=["concise", "expand_acronyms"],
        )
        self.assertEqual(hybrid_res.applied_preferences_steered, ["concise"])
        self.assertEqual(hybrid_res.applied_preferences_text, ["expand_acronyms"])


class TestEvaluatorsAndMetrics(unittest.TestCase):
    def test_preference_checks_catch_shortcuts(self) -> None:
        # Concise rejects too long or too short
        ok, _ = check_concise("DNS maps domain names to IP addresses quickly.", max_words=20)
        self.assertTrue(ok)
        ok_short, _ = check_concise("Yes.", max_words=20)
        self.assertFalse(ok_short)

        # Structured rejects duplicate bullets
        dup_text = "- Uses caching for speed\n- Uses caching for speed\n- Queries root servers"
        ok_dup, details = check_structured(dup_text, min_bullets=3)
        self.assertFalse(ok_dup)
        self.assertEqual(details["duplicate_bullets"], 1)

        good_list = (
            "- Translates hostnames to IP addresses\n"
            "- Queries authoritative nameservers hierarchically\n"
            "- Caches records using TTL values"
        )
        ok_list, _ = check_structured(good_list, min_bullets=3)
        self.assertTrue(ok_list)

        # Acronym check catches omission and wrong expansion
        spec = [AcronymSpec(acronym="DNS", accepted_expansions=["Domain Name System"])]
        ok_good, _ = check_expand_acronyms("Domain Name System (DNS) resolves domains.", spec)
        self.assertTrue(ok_good)
        ok_omit, info_omit = check_expand_acronyms("The system resolves domain names.", spec)
        self.assertFalse(ok_omit)
        self.assertEqual(info_omit["per_acronym"]["DNS"]["reason"], "acronym_omitted")
        ok_wrong, _ = check_expand_acronyms("Dynamic Network Service (DNS) resolves domains.", spec)
        self.assertFalse(ok_wrong)

    def test_end_to_end_eval_and_paired_summary(self) -> None:
        ex = TaskExample(
            id="t1",
            split="test_single",
            task_family="technical_qa",
            prompt="How does DNS work?",
            active_preferences=["expand_acronyms"],
            required_facts=[
                FactCriterion("domain_to_ip", [r"ip address"]),
                FactCriterion("caching", [r"cach", r"ttl"]),
            ],
            target_acronyms=[AcronymSpec("DNS", ["Domain Name System"])],
        )
        mock_runner = MockModelRunner()
        cfg = SteeringConfig(specs={"expand_acronyms": SteeringSpec(layer=18, alpha=1.2)})
        mr = PersonalizationMethodRunner(mock_runner, cfg)

        gens = []
        evals = []
        for method in ("baseline", "selective_text", "steering"):
            g = mr.run_single(ex.id, method, ex.prompt, ex.active_preferences)
            e = evaluate_generation(ex, g)
            gens.append(g)
            evals.append(e)

        summary = summarize_experiment(evals, gens)
        self.assertEqual(summary["methods"]["baseline"]["joint_success"]["rate"], 0.0)
        self.assertEqual(summary["methods"]["steering"]["joint_success"]["rate"], 1.0)
        self.assertEqual(
            summary["paired_comparisons"]["steering_vs_selective_text"]["paired_diff"], 0.0
        )

    def test_extraction_metrics_and_leakage_validator(self) -> None:
        m = compute_extraction_metrics(
            ["persistent_global", "one_shot", "cancel", "none"],
            ["persistent_global", "one_shot", "none", "none"],
        )
        self.assertAlmostEqual(m["accuracy"], 0.75)

        pairs = [
            ContrastivePair("p1", "concise", "option_comparison", "Compare X and Y", "Be concise.")
        ]
        val = [TaskExample("v1", "validation", "technical_qa", "How does DNS work?")]
        test = [TaskExample("t1", "test_single", "technical_qa", "How does DNS work?")]
        rep = validate_dataset_integrity(pairs, val, test, held_out_task_family="option_comparison")
        self.assertFalse(rep["ok"])
        self.assertEqual(len(rep["errors"]), 2)  # OOD leak + exact prompt leak


if __name__ == "__main__":
    unittest.main()
