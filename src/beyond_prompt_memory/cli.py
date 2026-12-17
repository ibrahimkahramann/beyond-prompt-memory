"""Command-line interface for running reproducible Beyond Prompt Memory experiments."""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict
from pathlib import Path
from typing import Dict, List, Optional

from beyond_prompt_memory.config import ModelConfig, SteeringConfig, SteeringSpec
from beyond_prompt_memory.engine import HFModelRunner, MockModelRunner, ModelRunner
from beyond_prompt_memory.eval.evaluators import (
    compute_extraction_metrics,
    evaluate_generation,
    export_blind_review_sheet,
)
from beyond_prompt_memory.eval.metrics import summarize_experiment
from beyond_prompt_memory.methods import PersonalizationMethodRunner
from beyond_prompt_memory.prompts import BASE_SYSTEM_PROMPT, build_chat_messages
from beyond_prompt_memory.schemas import (
    ContrastivePair,
    EvaluationResult,
    GenerationResult,
    MethodName,
    MultiSessionScenario,
    TaskExample,
    load_jsonl,
    save_jsonl,
)
from beyond_prompt_memory.state import (
    LLMPreferenceExtractor,
    PreferenceStore,
    RuleBasedPreferenceExtractor,
)
from beyond_prompt_memory.steering.extractor import SteeringVectorBundle, extract_contrastive_vectors
from beyond_prompt_memory.validation import validate_dataset_integrity


def _load_steering_config(path: Optional[str], vector_bundle_path: Optional[str]) -> SteeringConfig:
    if path is None:
        return SteeringConfig(vector_bundle_path=vector_bundle_path)
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    specs = {
        pref: SteeringSpec(**spec_dict) for pref, spec_dict in raw.get("specs", {}).items()
    }
    return SteeringConfig(
        specs=specs,
        hybrid_steered_preferences=raw.get("hybrid_steered_preferences", ["concise", "structured"]),
        vector_bundle_path=vector_bundle_path or raw.get("vector_bundle_path"),
        normalize_vectors=raw.get("normalize_vectors", True),
    )


def _build_runner(args: argparse.Namespace) -> ModelRunner:
    if getattr(args, "mock", False):
        return MockModelRunner(model_id=f"mock/{args.model_id}")
    cfg = ModelConfig(
        model_id=args.model_id,
        revision=getattr(args, "revision", None),
        dtype=getattr(args, "dtype", "bfloat16"),
        enable_thinking=False,
        do_sample=False,
        max_new_tokens=getattr(args, "max_new_tokens", 256),
        seed=getattr(args, "seed", 42),
    )
    return HFModelRunner(cfg)


def cmd_validate_dataset(args: argparse.Namespace) -> int:
    data_dir = Path(args.data_dir)
    extraction = load_jsonl(data_dir / "extraction_pairs.jsonl", ContrastivePair)
    validation = load_jsonl(data_dir / "validation.jsonl", TaskExample)
    test_single = load_jsonl(data_dir / "test_single.jsonl", TaskExample)
    test_all = list(test_single)
    for extra_name in ("test_multi_pref.jsonl", "test_negative_controls.jsonl"):
        extra_path = data_dir / extra_name
        if extra_path.exists():
            test_all.extend(load_jsonl(extra_path, TaskExample))

    report = validate_dataset_integrity(
        extraction_pairs=extraction,
        validation_examples=validation,
        test_examples=test_all,
        held_out_task_family=args.held_out_family,
    )
    print(json.dumps(report, indent=2))
    return 0 if report["ok"] else 1


def cmd_extract_vectors(args: argparse.Namespace) -> int:
    pairs = load_jsonl(args.pairs, ContrastivePair)
    runner = _build_runner(args)
    if not isinstance(runner, HFModelRunner):
        raise RuntimeError("extract-vectors requires a real Hugging Face model (do not pass --mock).")

    layers = [int(x) for x in args.layers.split(",")] if args.layers else None
    bundle = extract_contrastive_vectors(
        model=runner.model,
        tokenizer=runner.tokenizer,
        pairs=pairs,
        model_id=args.model_id,
        enable_thinking=False,
        normalize=not args.no_normalize,
        target_layers=layers,
    )
    bundle.save(args.output)
    print(
        json.dumps(
            {
                "saved_to": str(args.output),
                "model_id": bundle.model_id,
                "num_layers": bundle.num_layers,
                "hidden_dim": bundle.hidden_dim,
                "preferences": sorted(bundle.vectors.keys()),
                "pairs_digest": bundle.extraction_metadata.get("pairs_digest"),
            },
            indent=2,
        )
    )
    return 0


def cmd_probe_steering(args: argparse.Namespace) -> int:
    """Fast diagnostic probe: prints layer L2 norms and tests steering on a tiny validation subset."""
    val_examples = load_jsonl(args.validation, TaskExample)
    runner = _build_runner(args)
    bundle = SteeringVectorBundle.load(args.vectors) if not args.mock else None

    if bundle is not None:
        raw_norms = bundle.extraction_metadata.get("raw_l2_norms", {})
        print("=== Extracted Vector Raw L2 Norms (sampled layers) ===", flush=True)
        for pref, layer_map in sorted(raw_norms.items()):
            sampled = {k: round(v, 3) for k, v in sorted(layer_map.items()) if int(k) % 4 == 0}
            print(f"  {pref}: {sampled}", flush=True)

    probe_layers = [int(x) for x in args.layers.split(",")]
    probe_alphas = [float(x) for x in args.alphas.split(",")]

    by_pref: Dict[str, List[TaskExample]] = {}
    for ex in val_examples:
        if len(ex.active_preferences) == 1:
            by_pref.setdefault(ex.active_preferences[0], []).append(ex)

    rows: List[Dict[str, object]] = []
    for pref, examples in sorted(by_pref.items()):
        subset = examples[: args.max_per_pref]
        print(f"\n=== Probing preference: {pref} (n={len(subset)}) ===", flush=True)
        for layer in probe_layers:
            for alpha in probe_alphas:
                cfg = SteeringConfig(
                    specs={pref: SteeringSpec(layer=layer, alpha=alpha, apply_mode=args.apply_mode)},
                    vector_bundle_path=args.vectors,
                )
                mr = PersonalizationMethodRunner(runner, cfg, bundle)
                evals = []
                for ex in subset:
                    gen = mr.run_single(
                        example_id=ex.id,
                        method=MethodName.STEERING.value,
                        user_prompt=ex.prompt,
                        relevant_preferences=[pref],
                        max_new_tokens=args.max_new_tokens,
                    )
                    evals.append(evaluate_generation(ex, gen))
                n = max(1, len(evals))
                row = {
                    "preference": pref,
                    "layer": layer,
                    "alpha": alpha,
                    "joint": round(sum(e.joint_success for e in evals) / n, 3),
                    "adherence": round(sum(e.preference_adherence for e in evals) / n, 3),
                    "task": round(sum(e.task_correctness for e in evals) / n, 3),
                }
                rows.append(row)
                print(
                    f"  L={layer:2d} alpha={alpha:4.2f} -> joint={row['joint']:.2f} "
                    f"(adh={row['adherence']:.2f}, task={row['task']:.2f})",
                    flush=True,
                )

    if args.output:
        save_jsonl(rows, args.output)
    return 0


def cmd_tune_steering(args: argparse.Namespace) -> int:
    val_examples = load_jsonl(args.validation, TaskExample)
    runner = _build_runner(args)
    bundle = SteeringVectorBundle.load(args.vectors) if not args.mock else None

    candidate_layers = [int(x) for x in args.layers.split(",")]
    candidate_alphas = [float(x) for x in args.alphas.split(",")]

    by_pref: Dict[str, List[TaskExample]] = {}
    for ex in val_examples:
        if len(ex.active_preferences) == 1:
            by_pref.setdefault(ex.active_preferences[0], []).append(ex)

    best_specs: Dict[str, Dict[str, object]] = {}
    sweep_log: List[Dict[str, object]] = []

    for pref, examples in sorted(by_pref.items()):
        best_tuple = (-1.0, -1.0, -1.0, float("-inf"))
        best_choice: Optional[Dict[str, object]] = None
        print(f"\n[tune-steering] Sweeping '{pref}' on {len(examples)} validation examples...", flush=True)

        for layer in candidate_layers:
            for alpha in candidate_alphas:
                cfg = SteeringConfig(
                    specs={pref: SteeringSpec(layer=layer, alpha=alpha, apply_mode=args.apply_mode)},
                    vector_bundle_path=args.vectors,
                )
                method_runner = PersonalizationMethodRunner(runner, cfg, bundle)
                evals: List[EvaluationResult] = []
                batch_size = max(1, getattr(args, "batch_size", 1))
                for start in range(0, len(examples), batch_size):
                    chunk = examples[start : start + batch_size]
                    batch_items = [
                        {
                            "example_id": ex.id,
                            "user_prompt": ex.prompt,
                            "full_profile_preferences": ex.user_profile_preferences or [pref],
                        }
                        for ex in chunk
                    ]
                    gens = method_runner.run_homogeneous_batch(
                        items=batch_items,
                        method=MethodName.STEERING.value,
                        relevant_preferences=[pref],
                        max_new_tokens=args.max_new_tokens,
                    )
                    for ex, gen in zip(chunk, gens):
                        evals.append(evaluate_generation(ex, gen))

                n = max(1, len(evals))
                joint_rate = sum(e.joint_success for e in evals) / n
                adherence_rate = sum(e.preference_adherence for e in evals) / n
                task_rate = sum(e.task_correctness for e in evals) / n

                row = {
                    "preference": pref,
                    "layer": layer,
                    "alpha": alpha,
                    "n": len(evals),
                    "joint_success": joint_rate,
                    "preference_adherence": adherence_rate,
                    "task_correctness": task_rate,
                }
                sweep_log.append(row)
                print(
                    f"  {pref} L={layer:2d} alpha={alpha:4.2f} -> joint={joint_rate:.3f} "
                    f"(adh={adherence_rate:.3f}, task={task_rate:.3f})",
                    flush=True,
                )

                # Maximize joint success, then task correctness, then adherence, preferring smaller |alpha|.
                score_tuple = (joint_rate, task_rate, adherence_rate, -abs(alpha))
                if score_tuple > best_tuple:
                    best_tuple = score_tuple
                    best_choice = {
                        "layer": layer,
                        "alpha": alpha,
                        "apply_mode": args.apply_mode,
                    }

        if best_choice is not None:
            best_specs[pref] = best_choice

    # Select hybrid split on validation: steer preferences that achieve >= threshold on validation.
    hybrid_steered = []
    for pref, spec in best_specs.items():
        matching = [
            r
            for r in sweep_log
            if r["preference"] == pref
            and r["layer"] == spec["layer"]
            and r["alpha"] == spec["alpha"]
        ]
        if matching and float(matching[0]["joint_success"]) >= args.hybrid_threshold:
            hybrid_steered.append(pref)

    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    config_payload = {
        "model_id": args.model_id,
        "vector_bundle_path": args.vectors,
        "normalize_vectors": True,
        "specs": best_specs,
        "hybrid_steered_preferences": hybrid_steered,
    }
    (out_dir / "steering_config.json").write_text(
        json.dumps(config_payload, indent=2), encoding="utf-8"
    )
    save_jsonl(sweep_log, out_dir / "tuning_sweep.jsonl")
    print(json.dumps(config_payload, indent=2))
    return 0


def cmd_run_representation(args: argparse.Namespace) -> int:
    examples = load_jsonl(args.dataset, TaskExample)
    runner = _build_runner(args)
    steering_cfg = _load_steering_config(args.steering_config, args.vectors)
    bundle = (
        SteeringVectorBundle.load(steering_cfg.vector_bundle_path)
        if (not args.mock and steering_cfg.vector_bundle_path)
        else None
    )
    method_runner = PersonalizationMethodRunner(runner, steering_cfg, bundle)

    methods = [m.strip() for m in args.methods.split(",")]
    generations: List[GenerationResult] = []
    evaluations: List[EvaluationResult] = []

    # Optional warmup passes (discarded from main evaluation, keeps cold/warm clean).
    if args.warmup_runs > 0 and examples:
        for _ in range(args.warmup_runs):
            runner.generate_messages(
                build_chat_messages(BASE_SYSTEM_PROMPT, "What is TCP?"),
                max_new_tokens=16,
            )

    batch_size = max(1, getattr(args, "batch_size", 1))
    latency_bench_n = max(0, getattr(args, "latency_bench_n", 0))

    for method in methods:
        print(
            f"[run-representation] Running method='{method}' on {len(examples)} examples "
            f"(batch_size={batch_size}, single_req_latency_n={latency_bench_n})...",
            flush=True,
        )
        # First `latency_bench_n` examples run at batch_size=1 for exact single-request TTFT/p50/p95/VRAM.
        single_slice = examples[:latency_bench_n] if batch_size > 1 else examples
        batched_slice = examples[latency_bench_n:] if batch_size > 1 else []

        done_count = 0
        for ex in single_slice:
            full_profile = ex.user_profile_preferences or ex.active_preferences
            gen = method_runner.run_single(
                example_id=ex.id,
                method=method,
                user_prompt=ex.prompt,
                relevant_preferences=ex.active_preferences,
                full_profile_preferences=full_profile,
                max_new_tokens=args.max_new_tokens,
                extra_metadata={
                    "task_family": ex.task_family,
                    "is_ood_task_family": ex.is_ood_task_family,
                },
            )
            generations.append(gen)
            evaluations.append(evaluate_generation(ex, gen))
            done_count += 1
            if done_count % 20 == 0 or done_count == len(examples):
                print(f"  {method}: {done_count}/{len(examples)} completed", flush=True)

        if batched_slice:
            # Group remaining examples by exact active_preferences tuple so steering hooks stay homogeneous.
            groups: Dict[tuple, List[TaskExample]] = {}
            for ex in batched_slice:
                key = tuple(sorted(set(ex.active_preferences)))
                groups.setdefault(key, []).append(ex)

            for pref_tuple, grp in groups.items():
                for start in range(0, len(grp), batch_size):
                    chunk = grp[start : start + batch_size]
                    batch_items = [
                        {
                            "example_id": ex.id,
                            "user_prompt": ex.prompt,
                            "full_profile_preferences": ex.user_profile_preferences or ex.active_preferences,
                            "extra_metadata": {
                                "task_family": ex.task_family,
                                "is_ood_task_family": ex.is_ood_task_family,
                            },
                        }
                        for ex in chunk
                    ]
                    chunk_gens = method_runner.run_homogeneous_batch(
                        items=batch_items,
                        method=method,
                        relevant_preferences=list(pref_tuple),
                        max_new_tokens=args.max_new_tokens,
                    )
                    for ex, gen in zip(chunk, chunk_gens):
                        generations.append(gen)
                        evaluations.append(evaluate_generation(ex, gen))
                    done_count += len(chunk)
                    if done_count % 20 < len(chunk) or done_count == len(examples):
                        print(f"  {method}: {done_count}/{len(examples)} completed", flush=True)

    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    save_jsonl(generations, out_dir / "generations.jsonl")
    save_jsonl(evaluations, out_dir / "evaluations.jsonl")

    summary = summarize_experiment(evaluations, generations, seed=args.seed)
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")

    examples_by_id = {ex.id: ex for ex in examples}
    export_blind_review_sheet(
        examples_by_id=examples_by_id,
        generations=generations,
        output_sheet_path=out_dir / "blind_review_sheet.jsonl",
        key_map_path=out_dir / "blind_review_key.jsonl",
        sample_size=args.blind_sample_size,
        seed=args.seed,
    )
    print(json.dumps(summary, indent=2))
    return 0


def cmd_run_e2e(args: argparse.Namespace) -> int:
    scenarios = load_jsonl(args.scenarios, MultiSessionScenario)
    runner = _build_runner(args)
    steering_cfg = _load_steering_config(args.steering_config, args.vectors)
    bundle = (
        SteeringVectorBundle.load(steering_cfg.vector_bundle_path)
        if (not args.mock and steering_cfg.vector_bundle_path)
        else None
    )
    method_runner = PersonalizationMethodRunner(runner, steering_cfg, bundle)
    extractor = (
        RuleBasedPreferenceExtractor()
        if args.extractor == "rule"
        else LLMPreferenceExtractor(runner)
    )
    methods = [m.strip() for m in args.methods.split(",")]

    y_true_cls: List[str] = []
    y_pred_cls: List[str] = []
    state_exact_matches: List[bool] = []
    false_persistence_flags: List[bool] = []
    generations: List[GenerationResult] = []
    evaluations: List[EvaluationResult] = []
    traces: List[Dict[str, object]] = []

    # Cache extraction results across the 5 methods since all methods observe the exact same utterances.
    extraction_cache: Dict[str, tuple] = {}

    for method in methods:
        print(f"[run-e2e] Running method='{method}' across {len(scenarios)} scenarios...", flush=True)
        for s_idx, scenario in enumerate(scenarios, start=1):
            store = PreferenceStore()
            for turn in scenario.turns:
                if turn.utterance not in extraction_cache:
                    extraction_cache[turn.utterance] = extractor.extract(turn.utterance)
                event, ext_tel = extraction_cache[turn.utterance]
                trace = store.process_turn(
                    user_id=turn.user_id,
                    session_index=turn.session_index,
                    task_family=turn.task_family,
                    event=event,
                )

                # Record extraction and state-resolution diagnostics once (on first method).
                if method == methods[0]:
                    y_true_cls.append(turn.expected_persistence_class)
                    y_pred_cls.append(event.persistence_class)
                    state_exact_matches.append(
                        sorted(trace.resolved_active_preferences)
                        == sorted(turn.expected_active_preferences)
                    )
                    # System-level false persistence: applying a preference that should NOT be active.
                    unexpected_applied = set(trace.resolved_active_preferences) - set(
                        turn.expected_active_preferences
                    )
                    false_persistence_flags.append(len(unexpected_applied) > 0)

                traces.append(
                    {
                        "method": method,
                        "scenario_id": scenario.scenario_id,
                        "session_index": turn.session_index,
                        "user_id": turn.user_id,
                        "expected_class": turn.expected_persistence_class,
                        "predicted_class": event.persistence_class,
                        "expected_active": turn.expected_active_preferences,
                        "resolved_active": trace.resolved_active_preferences,
                        "stored_active": trace.stored_active_preferences,
                        "suppressed": trace.suppressed_by_one_shot,
                    }
                )

                if not turn.is_task_turn:
                    continue

                ex_id = f"{scenario.scenario_id}__s{turn.session_index}"
                gen = method_runner.run_single(
                    example_id=ex_id,
                    method=method,
                    user_prompt=turn.utterance,
                    relevant_preferences=trace.resolved_active_preferences,
                    full_profile_preferences=trace.stored_active_preferences,
                    extra_metadata={
                        "scenario_id": scenario.scenario_id,
                        "session_index": turn.session_index,
                        "user_id": turn.user_id,
                    },
                )
                gen.extractor_input_tokens = int(ext_tel["input_tokens"])
                gen.extractor_output_tokens = int(ext_tel["output_tokens"])
                gen.extractor_latency_ms = float(ext_tel["latency_ms"])

                eval_ex = TaskExample(
                    id=ex_id,
                    split="e2e",
                    task_family=turn.task_family,
                    prompt=turn.utterance,
                    active_preferences=turn.expected_active_preferences,
                    required_facts=turn.required_facts,
                    target_acronyms=turn.target_acronyms,
                    max_words=turn.max_words,
                    required_min_bullets=turn.required_min_bullets,
                )
                ev = evaluate_generation(eval_ex, gen)
                # Mark false persistence if a suppressed/cancelled preference was still applied by the system.
                unexpected_applied = set(trace.resolved_active_preferences) - set(
                    turn.expected_active_preferences
                )
                ev.false_persistence = len(unexpected_applied) > 0
                generations.append(gen)
                evaluations.append(ev)

    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    save_jsonl(generations, out_dir / "e2e_generations.jsonl")
    save_jsonl(evaluations, out_dir / "e2e_evaluations.jsonl")
    save_jsonl(traces, out_dir / "e2e_state_traces.jsonl")

    report = {
        "extraction_metrics": compute_extraction_metrics(y_true_cls, y_pred_cls),
        "state_resolution_exact_match": (
            sum(state_exact_matches) / len(state_exact_matches) if state_exact_matches else 0.0
        ),
        "system_false_persistence_rate": (
            sum(false_persistence_flags) / len(false_persistence_flags)
            if false_persistence_flags
            else 0.0
        ),
        "generation_summary": summarize_experiment(evaluations, generations, seed=args.seed),
    }
    (out_dir / "e2e_summary.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 0


def cmd_smoke_test(args: argparse.Namespace) -> int:
    """Quick sanity check verifying model loading and exact alpha=0.0 baseline identity."""
    runner = _build_runner(args)
    steering_cfg = SteeringConfig(
        specs={"concise": SteeringSpec(layer=args.layer, alpha=0.0)},
    )
    method_runner = PersonalizationMethodRunner(runner, steering_cfg, vector_bundle=None)
    prompt = "Explain what DNS does in computer networking."

    base_res = method_runner.run_single(
        example_id="smoke_base",
        method=MethodName.BASELINE.value,
        user_prompt=prompt,
        relevant_preferences=["concise"],
        max_new_tokens=64,
    )
    zero_steer_res = method_runner.run_single(
        example_id="smoke_zero_steer",
        method=MethodName.STEERING.value,
        user_prompt=prompt,
        relevant_preferences=["concise"],
        alpha_override=0.0,
        max_new_tokens=64,
    )
    zero_matches_baseline = base_res.response_text == zero_steer_res.response_text
    print(
        json.dumps(
            {
                "model_id": runner.model_id,
                "zero_alpha_matches_baseline": zero_matches_baseline,
                "baseline": asdict(base_res),
                "zero_steer": asdict(zero_steer_res),
            },
            indent=2,
        )
    )
    return 0 if zero_matches_baseline else 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="bpm",
        description="Beyond Prompt Memory: Activation Steering vs. Prompt Memory CLI",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    # validate-dataset
    p_val = sub.add_parser("validate-dataset", help="Verify dataset split integrity and zero leakage.")
    p_val.add_argument("--data-dir", default="data")
    p_val.add_argument("--held-out-family", default="option_comparison")
    p_val.set_defaults(func=cmd_validate_dataset)

    # extract-vectors
    p_ext = sub.add_parser("extract-vectors", help="Extract contrastive steering vectors across layers.")
    p_ext.add_argument("--pairs", required=True)
    p_ext.add_argument("--output", required=True)
    p_ext.add_argument("--model-id", default="Qwen/Qwen3-8B")
    p_ext.add_argument("--revision", default=None)
    p_ext.add_argument("--dtype", default="bfloat16")
    p_ext.add_argument("--layers", default=None, help="Comma-separated layer indices (default: all).")
    p_ext.add_argument("--no-normalize", action="store_true")
    p_ext.add_argument("--seed", type=int, default=42)
    p_ext.set_defaults(func=cmd_extract_vectors)

    # probe-steering
    p_probe = sub.add_parser("probe-steering", help="Fast diagnostic probe of layer norms and alpha response.")
    p_probe.add_argument("--validation", required=True)
    p_probe.add_argument("--vectors", required=True)
    p_probe.add_argument("--output", default=None)
    p_probe.add_argument("--model-id", default="Qwen/Qwen3-8B")
    p_probe.add_argument("--dtype", default="bfloat16")
    p_probe.add_argument("--layers", default="12,18,24,30")
    p_probe.add_argument("--alphas", default="0.5,1.0,1.5,2.0")
    p_probe.add_argument("--apply-mode", default="decode_and_last_prompt")
    p_probe.add_argument("--max-per-pref", type=int, default=3)
    p_probe.add_argument("--max-new-tokens", type=int, default=160)
    p_probe.add_argument("--seed", type=int, default=42)
    p_probe.add_argument("--mock", action="store_true")
    p_probe.set_defaults(func=cmd_probe_steering)

    # tune-steering
    p_tune = sub.add_parser("tune-steering", help="Sweep (layer, alpha) strictly on validation split.")
    p_tune.add_argument("--validation", required=True)
    p_tune.add_argument("--vectors", required=True)
    p_tune.add_argument("--output-dir", required=True)
    p_tune.add_argument("--model-id", default="Qwen/Qwen3-8B")
    p_tune.add_argument("--dtype", default="bfloat16")
    p_tune.add_argument("--layers", default="10,14,18,22,26")
    p_tune.add_argument("--alphas", default="0.5,1.0,1.5,2.0,2.5")
    p_tune.add_argument("--apply-mode", default="decode_and_last_prompt")
    p_tune.add_argument("--hybrid-threshold", type=float, default=0.70)
    p_tune.add_argument("--max-new-tokens", type=int, default=256)
    p_tune.add_argument("--batch-size", type=int, default=8)
    p_tune.add_argument("--seed", type=int, default=42)
    p_tune.add_argument("--mock", action="store_true")
    p_tune.set_defaults(func=cmd_tune_steering)

    # run-representation
    p_rep = sub.add_parser("run-representation", help="Run Track 1 (oracle preference representation).")
    p_rep.add_argument("--dataset", required=True)
    p_rep.add_argument("--output-dir", required=True)
    p_rep.add_argument("--steering-config", default=None)
    p_rep.add_argument("--vectors", default=None)
    p_rep.add_argument("--model-id", default="Qwen/Qwen3-8B")
    p_rep.add_argument("--dtype", default="bfloat16")
    p_rep.add_argument(
        "--methods",
        default="baseline,full_profile,selective_text,steering,hybrid",
    )
    p_rep.add_argument("--warmup-runs", type=int, default=1)
    p_rep.add_argument("--max-new-tokens", type=int, default=256)
    p_rep.add_argument("--batch-size", type=int, default=8)
    p_rep.add_argument("--latency-bench-n", type=int, default=12)
    p_rep.add_argument("--blind-sample-size", type=int, default=50)
    p_rep.add_argument("--seed", type=int, default=42)
    p_rep.add_argument("--mock", action="store_true")
    p_rep.set_defaults(func=cmd_run_representation)

    # run-e2e
    p_e2e = sub.add_parser("run-e2e", help="Run Track 2 (end-to-end multi-session scenarios).")
    p_e2e.add_argument("--scenarios", required=True)
    p_e2e.add_argument("--output-dir", required=True)
    p_e2e.add_argument("--steering-config", default=None)
    p_e2e.add_argument("--vectors", default=None)
    p_e2e.add_argument("--model-id", default="Qwen/Qwen3-8B")
    p_e2e.add_argument("--dtype", default="bfloat16")
    p_e2e.add_argument("--extractor", choices=["llm", "rule"], default="llm")
    p_e2e.add_argument(
        "--methods",
        default="baseline,full_profile,selective_text,steering,hybrid",
    )
    p_e2e.add_argument("--max-new-tokens", type=int, default=256)
    p_e2e.add_argument("--seed", type=int, default=42)
    p_e2e.add_argument("--mock", action="store_true")
    p_e2e.set_defaults(func=cmd_run_e2e)

    # smoke-test
    p_smoke = sub.add_parser("smoke-test", help="Verify model loading and alpha=0.0 baseline identity.")
    p_smoke.add_argument("--model-id", default="Qwen/Qwen3-8B")
    p_smoke.add_argument("--dtype", default="bfloat16")
    p_smoke.add_argument("--layer", type=int, default=16)
    p_smoke.add_argument("--seed", type=int, default=42)
    p_smoke.add_argument("--mock", action="store_true")
    p_smoke.set_defaults(func=cmd_smoke_test)

    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
