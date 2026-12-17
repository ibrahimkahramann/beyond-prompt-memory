"""Paired statistical comparisons, transfer gaps, and systems cost/latency aggregation."""

from __future__ import annotations

import math
from collections import defaultdict
from typing import Any, Dict, List, Sequence, Tuple

import numpy as np

from beyond_prompt_memory.schemas import EvaluationResult, GenerationResult


def _bootstrap_ci(
    values: np.ndarray,
    n_bootstrap: int = 2000,
    alpha: float = 0.05,
    seed: int = 42,
) -> Tuple[float, float]:
    if len(values) == 0:
        return 0.0, 0.0
    if len(values) == 1:
        v = float(values[0])
        return v, v
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(values), size=(n_bootstrap, len(values)))
    means = values[idx].mean(axis=1)
    low = float(np.quantile(means, alpha / 2.0))
    high = float(np.quantile(means, 1.0 - alpha / 2.0))
    return low, high


def _exact_two_sided_mcnemar_p(b: int, c: int) -> float:
    """Exact two-sided binomial McNemar p-value for discordant counts (b, c)."""
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    # Sum binomial probabilities for i = 0..k with p=0.5.
    tail = sum(math.comb(n, i) for i in range(0, k + 1)) / (2.0**n)
    return min(1.0, 2.0 * tail)


def paired_comparison(
    evals_target: Sequence[EvaluationResult],
    evals_reference: Sequence[EvaluationResult],
    metric: str = "joint_success",
    n_bootstrap: int = 2000,
    seed: int = 42,
) -> Dict[str, Any]:
    """Compute paired metric difference (`target - reference`), 95% bootstrap CI, and McNemar test."""
    ref_map = {e.example_id: e for e in evals_reference}
    pairs: List[Tuple[int, int]] = []
    for e_t in evals_target:
        e_r = ref_map.get(e_t.example_id)
        if e_r is None:
            continue
        v_t = int(bool(getattr(e_t, metric)))
        v_r = int(bool(getattr(e_r, metric)))
        pairs.append((v_t, v_r))

    if not pairs:
        return {"n_paired": 0}

    arr_t = np.array([p[0] for p in pairs], dtype=float)
    arr_r = np.array([p[1] for p in pairs], dtype=float)
    diffs = arr_t - arr_r

    b = int(np.sum((arr_t == 1) & (arr_r == 0)))  # target wins
    c = int(np.sum((arr_t == 0) & (arr_r == 1)))  # reference wins
    ci_low, ci_high = _bootstrap_ci(diffs, n_bootstrap=n_bootstrap, seed=seed)

    return {
        "metric": metric,
        "n_paired": len(pairs),
        "target_rate": float(arr_t.mean()),
        "reference_rate": float(arr_r.mean()),
        "paired_diff": float(diffs.mean()),
        "ci_95_low": ci_low,
        "ci_95_high": ci_high,
        "target_only_wins": b,
        "reference_only_wins": c,
        "mcnemar_exact_p": _exact_two_sided_mcnemar_p(b, c),
    }


def _rate_with_ci(flags: Sequence[bool], seed: int = 42) -> Dict[str, Any]:
    arr = np.array([1.0 if f else 0.0 for f in flags], dtype=float)
    if len(arr) == 0:
        return {"n": 0, "rate": 0.0, "ci_95_low": 0.0, "ci_95_high": 0.0}
    lo, hi = _bootstrap_ci(arr, seed=seed)
    return {
        "n": int(len(arr)),
        "rate": float(arr.mean()),
        "ci_95_low": lo,
        "ci_95_high": hi,
    }


def summarize_experiment(
    evaluations: Sequence[EvaluationResult],
    generations: Sequence[GenerationResult],
    seed: int = 42,
) -> Dict[str, Any]:
    """Produce a full structured report across all methods, breakdowns, and systems telemetry."""
    evals_by_method: Dict[str, List[EvaluationResult]] = defaultdict(list)
    gens_by_method: Dict[str, List[GenerationResult]] = defaultdict(list)

    for ev in evaluations:
        evals_by_method[ev.method].append(ev)
    for gen in generations:
        gens_by_method[gen.method].append(gen)

    method_summaries: Dict[str, Any] = {}
    for method in sorted(set(evals_by_method.keys()) | set(gens_by_method.keys())):
        m_evals = evals_by_method.get(method, [])
        m_gens = gens_by_method.get(method, [])

        # Per-preference breakdown
        by_pref: Dict[str, List[EvaluationResult]] = defaultdict(list)
        seen_evals: List[EvaluationResult] = []
        ood_evals: List[EvaluationResult] = []
        multi_evals: List[EvaluationResult] = []

        for ev in m_evals:
            prefs = ev.metadata.get("active_preferences", [])
            if len(prefs) == 1:
                by_pref[prefs[0]].append(ev)
            elif len(prefs) > 1:
                multi_evals.append(ev)
            if ev.metadata.get("is_ood_task_family"):
                ood_evals.append(ev)
            else:
                seen_evals.append(ev)

        single_req_gens = [g for g in m_gens if not g.metadata.get("is_batched")]
        warm_gens = [g for g in single_req_gens if not g.is_cold_start]
        cold_gens = [g for g in single_req_gens if g.is_cold_start]

        def _latency_stats(gs: Sequence[GenerationResult]) -> Dict[str, float]:
            if not gs:
                return {
                    "n": 0.0,
                    "ttft_p50_ms": 0.0,
                    "ttft_p95_ms": 0.0,
                    "latency_p50_ms": 0.0,
                    "latency_p95_ms": 0.0,
                    "peak_vram_max_mb": 0.0,
                }
            ttfts = np.array([g.ttft_ms for g in gs], dtype=float)
            lats = np.array([g.total_latency_ms for g in gs], dtype=float)
            vrams = np.array([g.peak_vram_mb for g in gs], dtype=float)
            return {
                "n": float(len(gs)),
                "ttft_p50_ms": float(np.percentile(ttfts, 50)),
                "ttft_p95_ms": float(np.percentile(ttfts, 95)),
                "latency_p50_ms": float(np.percentile(lats, 50)),
                "latency_p95_ms": float(np.percentile(lats, 95)),
                "peak_vram_max_mb": float(vrams.max()),
            }

        seen_joint = _rate_with_ci([e.joint_success for e in seen_evals], seed=seed)
        ood_joint = _rate_with_ci([e.joint_success for e in ood_evals], seed=seed)

        method_summaries[method] = {
            "joint_success": _rate_with_ci([e.joint_success for e in m_evals], seed=seed),
            "preference_adherence": _rate_with_ci(
                [e.preference_adherence for e in m_evals], seed=seed
            ),
            "task_correctness": _rate_with_ci([e.task_correctness for e in m_evals], seed=seed),
            "false_persistence_rate": _rate_with_ci(
                [e.false_persistence for e in m_evals], seed=seed
            ),
            "multi_preference_joint": _rate_with_ci(
                [e.joint_success for e in multi_evals], seed=seed
            ),
            "transfer": {
                "seen_task_families": seen_joint,
                "unseen_ood_task_family": ood_joint,
                "transfer_gap_ood_minus_seen": ood_joint["rate"] - seen_joint["rate"]
                if (seen_joint["n"] > 0 and ood_joint["n"] > 0)
                else None,
            },
            "by_preference": {
                pref: {
                    "joint_success": _rate_with_ci([e.joint_success for e in evs], seed=seed),
                    "preference_adherence": _rate_with_ci(
                        [e.preference_adherence for e in evs], seed=seed
                    ),
                    "task_correctness": _rate_with_ci(
                        [e.task_correctness for e in evs], seed=seed
                    ),
                }
                for pref, evs in sorted(by_pref.items())
            },
            "tokens": {
                "total_input_tokens": int(sum(g.input_tokens for g in m_gens)),
                "total_output_tokens": int(sum(g.output_tokens for g in m_gens)),
                "mean_input_tokens": float(np.mean([g.input_tokens for g in m_gens]))
                if m_gens
                else 0.0,
                "mean_output_tokens": float(np.mean([g.output_tokens for g in m_gens]))
                if m_gens
                else 0.0,
                "total_extractor_input_tokens": int(sum(g.extractor_input_tokens for g in m_gens)),
                "total_extractor_output_tokens": int(
                    sum(g.extractor_output_tokens for g in m_gens)
                ),
            },
            "performance_warm": _latency_stats(warm_gens),
            "performance_cold": _latency_stats(cold_gens),
        }

    comparisons: Dict[str, Any] = {}
    if "steering" in evals_by_method and "selective_text" in evals_by_method:
        comparisons["steering_vs_selective_text"] = paired_comparison(
            evals_by_method["steering"],
            evals_by_method["selective_text"],
            metric="joint_success",
            seed=seed,
        )
    if "hybrid" in evals_by_method and "selective_text" in evals_by_method:
        comparisons["hybrid_vs_selective_text"] = paired_comparison(
            evals_by_method["hybrid"],
            evals_by_method["selective_text"],
            metric="joint_success",
            seed=seed,
        )
    if "steering" in evals_by_method and "baseline" in evals_by_method:
        comparisons["steering_vs_baseline"] = paired_comparison(
            evals_by_method["steering"],
            evals_by_method["baseline"],
            metric="joint_success",
            seed=seed,
        )

    return {
        "methods": method_summaries,
        "paired_comparisons": comparisons,
    }
