"""Collect compact experiment summaries, failure cases, and sample replays into one JSON artifact."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, List


def _read_json(path: Path) -> Any:
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def _read_jsonl(path: Path) -> List[Dict[str, Any]]:
    if not path.exists():
        return []
    rows = []
    with path.open("r", encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if s:
                rows.append(json.loads(s))
    return rows


def collect_failure_samples(
    evals: List[Dict[str, Any]],
    gens: List[Dict[str, Any]],
    max_per_method: int = 8,
) -> Dict[str, List[Dict[str, Any]]]:
    gen_map = {(g["method"], g["example_id"]): g for g in gens}
    by_method: Dict[str, List[Dict[str, Any]]] = {}
    for ev in evals:
        if ev.get("joint_success"):
            continue
        method = ev["method"]
        bucket = by_method.setdefault(method, [])
        if len(bucket) >= max_per_method:
            continue
        g = gen_map.get((method, ev["example_id"]), {})
        bucket.append(
            {
                "example_id": ev["example_id"],
                "task_family": ev.get("metadata", {}).get("task_family"),
                "active_preferences": ev.get("metadata", {}).get("active_preferences"),
                "preference_adherence": ev.get("preference_adherence"),
                "task_correctness": ev.get("task_correctness"),
                "preference_details": ev.get("preference_details"),
                "task_details": ev.get("task_details"),
                "response_excerpt": (g.get("response_text", "")[:400]),
                "input_tokens": g.get("input_tokens"),
                "output_tokens": g.get("output_tokens"),
            }
        )
    return by_method


def collect_demo_replays(
    e2e_gens: List[Dict[str, Any]],
    e2e_evals: List[Dict[str, Any]],
    e2e_traces: List[Dict[str, Any]],
    scenario_ids: List[str],
) -> Dict[str, Any]:
    keep = set(scenario_ids)
    return {
        "scenario_ids": scenario_ids,
        "traces": [t for t in e2e_traces if t.get("scenario_id") in keep],
        "generations": [
            g for g in e2e_gens if g.get("metadata", {}).get("scenario_id") in keep
        ],
        "evaluations": [
            e for e in e2e_evals if e.get("example_id", "").split("__s")[0] in keep
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Package experiment summaries and failure samples.")
    parser.add_argument("--artifact-dir", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    art = Path(args.artifact_dir)
    payload: Dict[str, Any] = {
        "steering_config": _read_json(art / "tuning" / "steering_config.json"),
        "tuning_sweep": _read_jsonl(art / "tuning" / "tuning_sweep.jsonl"),
        "track1_single_summary": _read_json(art / "track1_single" / "summary.json"),
        "track1_multi_summary": _read_json(art / "track1_multi" / "summary.json"),
        "track1_negative_summary": _read_json(art / "track1_negative" / "summary.json"),
        "track2_e2e_summary": _read_json(art / "track2_e2e" / "e2e_summary.json"),
    }

    t1_evals = _read_jsonl(art / "track1_single" / "evaluations.jsonl")
    t1_gens = _read_jsonl(art / "track1_single" / "generations.jsonl")
    payload["track1_single_failures"] = collect_failure_samples(t1_evals, t1_gens, max_per_method=8)

    t1m_evals = _read_jsonl(art / "track1_multi" / "evaluations.jsonl")
    t1m_gens = _read_jsonl(art / "track1_multi" / "generations.jsonl")
    payload["track1_multi_failures"] = collect_failure_samples(t1m_evals, t1m_gens, max_per_method=6)

    e2e_gens = _read_jsonl(art / "track2_e2e" / "e2e_generations.jsonl")
    e2e_evals = _read_jsonl(art / "track2_e2e" / "e2e_evaluations.jsonl")
    e2e_traces = _read_jsonl(art / "track2_e2e" / "e2e_state_traces.jsonl")
    payload["demo_replays"] = collect_demo_replays(
        e2e_gens,
        e2e_evals,
        e2e_traces,
        scenario_ids=[
            "ms_A_persist_concise_01",
            "ms_B_override_expand_acronyms_01",
            "ms_C_cancel_structured_01",
            "ms_E_isolation_expand_acronyms_01",
        ],
    )

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"Exported compact results bundle to {out_path} ({out_path.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
