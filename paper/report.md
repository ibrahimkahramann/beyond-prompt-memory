# Beyond Prompt Memory: An Empirical Comparison of Activation Steering and Selective Text Memory for Persistent LLM Personalization

**Author:** Ibrahim Kahraman  
**Date:** December 2026  
**Repository:** `github.com/ibrahimkahramann/beyond-prompt-memory`  

---

## Abstract

When users express behavioral preferences in natural language (e.g., *"From now on, expand technical acronyms on first use"*), standard assistants persist those preferences by re-injecting textual profile instructions into every subsequent prompt. We empirically investigate whether inference-time **activation steering**—adding pre-extracted residual-stream behavioral vectors without modifying model weights or re-injecting preference text—can match prompt-based memory in preference adherence, task correctness, and systems cost.

Using a single open-weights model (`Qwen/Qwen3-8B`, `bfloat16`, non-thinking mode, NVIDIA L4 24 GB) under strictly matched decoding and hardware conditions, we compare five approaches—`baseline`, `full_profile`, `selective_text`, `steering`, and a validation-selected `hybrid` policy—across two separated evaluation tracks: **(1) Track 1 (Oracle Representation)** on 120 single-preference tasks (including 30 held-out out-of-distribution `option_comparison` tasks), 48 multi-preference composition tasks, and 12 negative controls; and **(2) Track 2 (End-to-End Multi-Session)** on 36 multi-session scenarios (130 turns) testing persistence, one-shot exceptions, cancellations, task-scoped rules, and cross-user isolation.

Our results reveal a sharp behavioral and structural trade-off. In Track 1 single-preference evaluation, pure `steering` significantly outperforms `baseline` (`50.8%` vs. `36.7%` joint success, `+14.2 pp`, McNemar exact `p = 0.0095`) with **zero extra input tokens** (`73.9` vs. `73.9` tokens/request), driven primarily by stylistic preferences (`concise`: `+40.0 pp` at `97.5%` task correctness). However, `selective_text` substantially outperforms pure `steering` (`80.0%` vs. `50.8%`, `p = 3.11e-8`) due to three clear failure modes of linear activation steering: (i) poor transfer to lexical/factual behaviors (`expand_acronyms`: `40.0%` vs. `75.0%`), (ii) a pronounced out-of-distribution drop on held-out `option_comparison` tasks (`-27.8 pp` vs. `-8.9 pp` for `selective_text`), and (iii) severe multi-vector interference when composing two or three preferences simultaneously (`8.3%` joint success, with task correctness dropping from `75.0%` to `54.2%`). In Track 2 end-to-end multi-session dialogues, where single active preferences predominate and `hybrid` routes stylistic preferences to steering and lexical preferences to text, `hybrid` (`84.4%` joint success, `66.8` mean input tokens) matches `selective_text` (`83.3%`, `85.1` mean input tokens, `p = 1.0`), while preference extraction errors on cancellations (`50.0%` recall) and task-scoped rules (`16.7%` recall) drive an `8.5%` system-level false persistence rate.

---

## 1. Introduction

Personalizing Large Language Models (LLMs) across sessions requires solving two distinct problems: **(a) state management**—deciding which user remarks represent lasting preferences versus one-shot instructions, updates, or cancellations—and **(b) behavioral representation**—transferring active preferences into model outputs on new tasks without degrading factual accuracy.

In production assistants, behavioral representation is almost universally implemented via **prompt memory**: appending textual user profiles into the system prompt on every turn. While simple and effective, prompt memory scales with profile length, risks cross-preference interference when irrelevant preferences remain in context, and incurs repeated prefill token overhead. Recent work on **activation steering** (Stolfo et al., 2024; Bo et al., 2025) suggests an alternative: encoding behavioral directions as low-dimensional vectors in the transformer residual stream and adding them during inference (`h' = h + alpha * v`).

This study asks a concrete, falsifiable **primary research question**:
> *On the same open-weights model, user preference, and new task, how well does activation steering preserve preference adherence and task correctness compared to explicit text memory—and at what cost in input/output tokens, latency, and GPU memory?*

We also investigate five secondary questions:
1. How reliably can natural user feedback separate persistent global preferences, task-scoped preferences, one-shot exceptions, cancellations, and non-preferences?
2. Do steering vectors generalize to an **unseen (held-out) task family** excluded from vector extraction and hyperparameter tuning?
3. Does composing multiple steering vectors simultaneously cause behavioral or factual interference?
4. Do cancelled preferences or one-shot overrides cause *false persistence* in subsequent sessions?
5. Does a simple **selective text memory** outperform activation steering at lower total systems cost?

**Critical Scope Distinction:** A system that selects from a finite bank of pre-extracted behavioral vectors does *not* learn arbitrary novel vectors from free-form natural language at runtime. We evaluate user-specific *selection* over three well-defined behaviors (`concise`, `structured`, `expand_acronyms`) and explicitly separate representation quality (Track 1) from natural-language preference extraction (Track 2).

---

## 2. Related Work

**Activation Steering for Instruction Following.** Stolfo et al. (2024) showed that contrastive activation differences between instruction-conditioned and unconditioned forward passes isolate linear directions in mid-to-late transformer layers that steer formatting and length constraints without prompt instructions. Our contrastive extraction and residual-stream hook design follows this paradigm, adding an explicit zero-coefficient (`alpha = 0.0`) identity verification and measuring both task correctness and systems latency alongside style adherence.

**Steerable Personalization Interfaces.** Bo et al. (2025) explored activation steering as a continuous control interface for chatbot personalization. We complement this line of work with a controlled five-way benchmark against both naive (`full_profile`) and strong (`selective_text`) text baselines, testing out-of-distribution task transfer, multi-preference composition, and multi-session preference lifecycles.

---

## 3. Methodology and Experimental Design

### 3.1 Model, Hardware, and Fairness Controls
All five methods run on the identical open-weights model **`Qwen/Qwen3-8B`** (36 decoder layers, hidden dimension 4096) in **`bfloat16`** precision with `enable_thinking=False` and deterministic greedy decoding (`do_sample=False`), on a single **NVIDIA L4 (24 GB VRAM)** GPU (CUDA 13.0, peak allocated VRAM `15.65–15.68 GB`). All methods share the exact same base system prompt (`BASE_SYSTEM_PROMPT`) and user message. An explicit runtime assertion guarantees that `baseline` and pure `steering` receive **zero past preference text** in the system prompt or chat history.

To verify hook integrity before running experiments, we executed a zero-coefficient control (`alpha = 0.0`) on `Qwen/Qwen3-8B`: the `steering` output matched `baseline` token-for-token (`zero_alpha_matches_baseline: true`).

### 3.2 Five Compared Approaches
1. **`baseline`**: Base system prompt only; no stored preferences, no steering hooks.
2. **`full_profile`**: All active preferences in the user's profile injected as explicit text.
3. **`selective_text`**: Only task-relevant active preferences injected as text (isolating selection gains from representation gains).
4. **`steering`**: Base system prompt only (zero preference text) + additive residual-stream hooks (`h' = h + sum_i alpha_i * v_i`) applied at the final prompt token during prefill (`seq_len > 1`) and at every generated token during autoregressive decode (`seq_len == 1`).
5. **`hybrid`**: Preferences whose validation joint success meets a pre-registered threshold (`>= 0.70`) are applied via steering vectors; remaining active preferences are injected as text.

### 3.3 Contrastive Vector Extraction and Validation Tuning
We extracted raw (unnormalized) mean-difference vectors `v_l = mean(h_pos_l - h_neg_l)` across all 36 layers from **108 contrastive pairs** (`36` per preference across 3 seen task families: `technical_qa`, `summarization`, `code_explanation`; deterministic digest `411d8a926fbd92aa`). Raw mean differences preserve each layer's natural residual-stream scale (L2 norms grow monotonically from `~0.5` at layer 0 to `~100–440` at layer 32).

Hyperparameters `(layer, alpha)` were selected **strictly on the 36-example validation split** (`12` per preference, seen families only) over a shared grid `layers in {16, 20, 22, 24}` and `alpha in {0.5, 1.0, 1.5, 2.0}`, maximizing joint success (breaking ties by task correctness, then smallest `|alpha|`):

| Preference | Selected Layer | Selected `alpha` | Validation Joint Success | Validation Adherence | Validation Task Correctness | Hybrid Assignment |
|---|---:|---:|---:|---:|---:|---|
| `concise` | 22 | 1.50 | **0.917** (11/12) | 0.917 | 1.000 | **Steered (vector)** |
| `structured` | 24 | 1.00 | **0.833** (10/12) | 0.833 | 0.833 | **Steered (vector)** |
| `expand_acronyms` | 20 | 1.50 | **0.500** (6/12) | 0.500 | 1.000 | **Text** (`< 0.70`) |

### 3.4 Leakage-Free Synthetic Benchmark & Anti-Shortcut Evaluation
All benchmark splits (`data/DATASET_CARD.md`) are synthetic English datasets verified by automated leakage checks (`0` exact overlaps, `0` near-duplicate warnings at Jaccard `>= 0.85`, and `0` occurrences of the held-out OOD family `option_comparison` in `extraction` or `validation`):
- **Track 1 — Single-Preference (`test_single.jsonl`, `n = 120`):** 3 preferences × 4 task families × 10 unique items (`90` seen + `30` held-out OOD `option_comparison`).
- **Track 1 — Multi-Preference (`test_multi_pref.jsonl`, `n = 48`):** All 3 pairwise combinations and the 3-way combination × 4 families × 3 items (`12` OOD).
- **Track 1 — Negative Controls (`test_negative_controls.jsonl`, `n = 12`):** No active preferences (`active_preferences = []`), testing against unintended over-application.
- **Track 2 — End-to-End Multi-Session (`test_multisession.jsonl`, `36` scenarios, `130` turns, `90` evaluated task turns):** Global persistence + OOD transfer (9), one-shot exceptions with persistence recovery (9), explicit cancellations (6), task-scoped preferences (6), and cross-user isolation / one-shot non-persistence / ambiguous remarks (6).

**Evaluation Metrics.** Our primary quality metric is **Joint Success** (`preference_adherence AND task_correctness`). Deterministic Python evaluators enforce anti-shortcut rules: `concise` checks `5 <= word_count <= max_words` (`65` single, `75–80` multi); `structured` requires `>= 3` unique, substantive (`>= 3` words) bullet items with zero duplicates; `expand_acronyms` verifies that each target acronym appears *and* is accurately expanded within 120 characters of its first occurrence. Task correctness checks coverage of example-specific `required_facts` patterns independent of formatting. For systems efficiency, the first 12 examples per method run at `batch_size = 1` for exact warm TTFT, p50/p95 latency, and peak VRAM, while remaining examples use left-padded homogeneous batching (`batch_size = 8`).

---

## 4. Empirical Results

### 4.1 Track 1: Single-Preference Representation Comparison (`n = 120`)

![Overall Joint Success Across Experimental Tracks](../results/figures/fig1_overall_comparison.svg)

| Method | Joint Success (95% CI) | Pref. Adherence | Task Correctness | Seen / OOD (`gap`) | Mean In / Out Tokens | Warm TTFT p50 (ms) | Warm Latency p50 (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `baseline` | 0.367 `[0.283, 0.450]` | 0.517 | 0.825 | 0.378 / 0.333 (`-0.044`) | 73.9 / 166.1 | 81.0 | 13,252 |
| `full_profile` | 0.683 `[0.600, 0.767]` | 0.792 | **0.892** | 0.689 / 0.667 (`-0.022`) | 146.5 / 100.8 | 87.6 | 3,669 |
| `selective_text` | **0.800** `[0.725, 0.867]` | **0.942** | 0.858 | **0.822 / 0.733** (`-0.089`) | 111.9 / 127.4 | 84.9 | **2,665** |
| `steering` | 0.508 `[0.417, 0.600]` | 0.675 | 0.775 | 0.578 / 0.300 (`-0.278`) | **73.9** / 132.7 | 81.7 | 4,605 |
| `hybrid` | 0.625 `[0.542, 0.708]` | 0.775 | 0.792 | 0.722 / 0.333 (`-0.389`) | 88.5 / 133.4 | 81.7 | 4,607 |

**Paired Statistical Tests (`n = 120`):**
- `steering` vs. `baseline`: **`+0.142`** (`95% CI [+0.042, +0.234]`, `28` vs. `11` discordant wins, McNemar exact **`p = 0.0095`**). Steering genuinely transfers behavioral signal without any prompt text.
- `steering` vs. `selective_text`: **`-0.292`** (`95% CI [-0.383, -0.200]`, `4` vs. `39`, **`p = 3.11e-8`**).
- `hybrid` vs. `selective_text`: **`-0.175`** (`95% CI [-0.267, -0.100]`, `4` vs. `25`, **`p = 1.04e-4`**).

### 4.2 Per-Preference Breakdown: Stylistic vs. Lexical Behaviors

![Per-Preference Breakdown](../results/figures/fig2_per_preference.svg)

| Method | `concise` (`n=40`) Joint / Adh / Task | `structured` (`n=40`) Joint / Adh / Task | `expand_acronyms` (`n=40`) Joint / Adh / Task |
|---|---|---|---|
| `baseline` | 0.250 / 0.250 / 1.000 | 0.375 / 0.725 / 0.575 | 0.475 / 0.575 / 0.900 |
| `full_profile` | **0.950** / 0.950 / 1.000 | 0.700 / 0.975 / 0.725 | 0.400 / 0.450 / 0.950 |
| `selective_text` | 0.900 / 1.000 / 0.900 | **0.750** / 1.000 / 0.750 | **0.750** / 0.825 / 0.925 |
| `steering` | 0.650 / 0.675 / 0.975 | 0.475 / 0.825 / 0.475 | 0.400 / 0.525 / 0.875 |
| `hybrid` | 0.650 / 0.675 / 0.975 | 0.475 / 0.825 / 0.475 | **0.750** / 0.825 / 0.925 |

Two sharp insights emerge:
1. **Stylistic vs. lexical divergence:** Activation steering yields a `+40.0 pp` gain on `concise` while preserving `97.5%` task correctness, and `+10.0 pp` on `structured` adherence (`0.725 -> 0.825`). By contrast, `expand_acronyms` fails completely under steering (`0.400` vs. `0.475` baseline)—a single linear shift in residual space cannot reliably trigger exact lexical expansions of arbitrary domain acronyms. Routing `expand_acronyms` to text in `hybrid` immediately recovers `0.750` joint success.
2. **Why `selective_text` beats `full_profile`:** On `expand_acronyms`, `full_profile` drops to `0.400` (worse than `baseline` `0.475`!) because irrelevant `concise` instructions present in the full user profile pressure the model to omit acronym expansions. Selective retrieval eliminates this cross-preference prompt conflict.

### 4.3 Out-of-Distribution Transfer (`option_comparison`, `n = 30`)

![Seen vs Held-Out OOD Transfer](../results/figures/fig3_ood_transfer.svg)

While text-based methods generalize smoothly to the held-out `option_comparison` task family (`selective_text`: `82.2% -> 73.3%`, gap `-8.9 pp`; `full_profile`: `68.9% -> 66.7%`, gap `-2.2 pp`), activation steering experiences a steep OOD cliff (`steering`: `57.8% -> 30.0%`, gap **`-27.8 pp`**; `hybrid`: `72.2% -> 33.3%`, gap **`-38.9 pp`**). Contrastive vectors extracted from QA, summarization, and code explanation partially entangle behavioral style with the surface structure of those seen task families, weakening transfer to comparative reasoning prompts.

### 4.4 Multi-Preference Composition (`n = 48`) and Negative Controls (`n = 12`)

| Method | Multi-Pref Joint (`n=48`) | Multi-Pref Adherence | Multi-Pref Task Correctness | Negative Controls Joint (`n=12`) | Neg. Control Mean In / Out Tokens |
|---|---:|---:|---:|---:|---:|
| `baseline` | 0.083 | 0.167 | 0.750 | 1.000 | 59.9 / 155.8 |
| `full_profile` | 0.333 | 0.417 | 0.875 | 1.000 | 122.2 / 93.3 |
| `selective_text` | **0.417** | **0.500** | **0.896** | 1.000 | 59.9 / 155.8 |
| `steering` | 0.083 | 0.104 | 0.542 | 1.000 | 59.9 / 155.8 |
| `hybrid` | 0.229 | 0.250 | 0.708 | 1.000 | 59.9 / 155.8 |

**Vector Interference.** Naively summing two or three steering vectors collapses multi-preference joint success to `baseline` (`8.3%`, `p = 1.0` vs. `baseline`; `p = 3.05e-5` vs. `selective_text`) and degrades task correctness by `-20.8 pp` (`0.750 -> 0.542`). `hybrid` partially mitigates interference (`22.9%`, `task = 70.8%`) by reducing simultaneous vectors, while `selective_text` retains `89.6%` task correctness.

**Negative Controls.** When no preference applies (`n = 12`), `selective_text`, `steering`, and `hybrid` cleanly abstain (identical `59.9` input / `155.8` output tokens as `baseline`), whereas `full_profile` needlessly injects `62.3` extra input tokens and compresses output length from `155.8` to `93.3` tokens.

### 4.5 Track 2: End-to-End Multi-Session Evaluation (`36` Scenarios, `130` Turns)

Separating natural-language preference extraction (running on the same `Qwen/Qwen3-8B` model) from downstream generation exposes where real-world multi-session errors arise:

**Preference Extraction & State Resolution (`n = 130` turns):**
- Overall accuracy: **`93.85%`** (`122/130`), macro-F1: **`0.765`**.
- `none` (`n=80`): F1 = **`1.000`**; `one_shot` (`n=11`): F1 = **`1.000`** (zero false promotions of temporary exceptions or ambiguous remarks).
- `persistent_global` (`n=27`): F1 = `0.871` (P `0.771`, R `1.000`).
- `cancel` (`n=6`): F1 = `0.667` (P `1.000`, **R `0.500`** — 3 of 6 cancellation turns missed).
- `persistent_task_scoped` (`n=6`): F1 = `0.286` (P `1.000`, **R `0.167`** — 5 of 6 task-scoped preferences misclassified as `persistent_global`).
- Exact state resolution match: **`91.54%`**; system-level **false persistence rate: `8.46%`** (directly caused by the missed cancellations and over-generalized task-scoped rules; cross-user isolation remained `100%` airtight by architecture).

**End-to-End Generation (`n = 90` evaluated task turns per method):**

| Method | Joint Success (95% CI) | Pref. Adherence | Task Correctness | Mean In / Out Tokens | Warm TTFT p50 (ms) |
|---|---:|---:|---:|---:|---:|
| `baseline` | 0.511 `[0.411, 0.611]` | 0.667 | 0.811 | 55.6 / 174.1 | 80.6 |
| `full_profile` | 0.833 `[0.756, 0.911]` | **0.989** | 0.844 | 88.5 / 138.0 | 84.4 |
| `selective_text` | 0.833 `[0.756, 0.911]` | **0.989** | 0.844 | 85.1 / 139.7 | 84.3 |
| `steering` | 0.767 `[0.678, 0.845]` | 0.889 | 0.867 | **55.6** / 146.8 | 81.4 |
| `hybrid` | **0.844** `[0.767, 0.911]` | 0.944 | **0.889** | 66.8 / 148.1 | 81.5 |

In multi-session settings—where most turns have 0 or 1 active preference and seen-family QA/summarization tasks dominate—**`hybrid` (`84.4%`) matches `selective_text` (`83.3%`, McNemar `p = 1.0`) while saving `-18.3` input tokens/turn**, and even pure `steering` reaches `76.7%` (`+25.6 pp` over `baseline`, `p = 5.65e-6`, statistically indistinguishable from `selective_text` at `p = 0.210`).

### 4.6 Systems Cost, Latency, and the "Short Prompt" Myth

![Quality vs Input Prompt Cost](../results/figures/fig4_quality_vs_tokens.svg)

A shorter prompt does **not** automatically yield cheaper or faster inference:
1. **Output length dominates decode latency:** In Track 1 single-preference warm runs (`batch_size = 1`), `steering` saves `-38.0` input tokens over `selective_text` (`73.9` vs. `111.9`) and shaves `3.2 ms` off TTFT (`81.7` vs. `84.9 ms`), yet incurs higher p50 total latency (`4,605 ms` vs. `2,665 ms`) because `selective_text` terminates more crisply under `concise` (`127.4` vs. `132.7` mean output tokens; `concise` adherence `100%` vs. `67.5%`).
2. **Upfront & extractor amortization:** Vector extraction requires `216` forward passes once per model (`~20 s` on L4), and Track 2's LLM preference extractor consumes `32,362` input + `3,167` output tokens across 130 turns (`~249` input tokens/turn)—far exceeding the `~30` input tokens saved per turn by steering unless extraction is amortized via a lightweight classifier or triggered only on user feedback turns.
3. **VRAM parity:** Residual-stream hooks add negligible memory (`< 10 MB` difference; all methods peak at `15.67 GB` on L4).

---

## 5. Failure Analysis

Inspecting representative failures from `results/results_export.json` clarifies the underlying mechanics:

1. **Under-steered verbosity (`ts_concise_qa_01`, `steering`):** Asked *"How does a load balancer distribute incoming requests across backend servers?"*, `steering` preserves `100%` factual coverage (`2/2` required facts) but slips into a numbered multi-paragraph explanation of `125` words (`max_words = 65`), whereas `selective_text` stays strictly within budget.
2. **Multi-vector telegram interference (`mp_cs_qa_01`, `steering`, `concise + structured`):** Summing the `concise` (`L=22`) and `structured` (`L=24`) vectors pushes the model to emit **10 ultra-terse telegram-style bullets** (`"- faster deployments: pre-built, tested servers deploy instantly, no setup needed..."`), exceeding the 75-word cap (`85` words) while dropping a core required fact (`no_drift`).
3. **Extraction scope collapse (Track 2):** Natural utterances like *"From now on, when summarizing documents, always keep the summary concise"* were classified by `Qwen3-8B` as `persistent_global` instead of `persistent_task_scoped` (`5/6` cases), causing the system to apply `concise` on subsequent `technical_qa` sessions (`false_persistence = 8.46%`). Similarly, polite cancellation phrasing (*"Please disable my bullet-point preference going forward"*) was occasionally missed (`cancel` recall `50%`).

---

## 6. Limitations and Threats to Validity

- **Single model scale:** All findings are measured on `Qwen/Qwen3-8B` (`bfloat16`); steering transfer and vector interference may differ across model families (e.g., Llama, Gemma) or larger scales (32B–70B).
- **Synthetic English benchmark:** While leakage-free and reproducible, synthetic prompts do not capture messy real-world user discourse or human subjective preference satisfaction.
- **Finite preference basis:** Our steering bank covers three pre-extracted behaviors. Supporting arbitrary open-vocabulary preferences without prompting requires runtime vector generation (e.g., hypernetworks or LoRA adapters), which is outside the current scope.
- **Deterministic lexical rubrics:** Regex-based `required_facts` checks eliminate LLM-judge bias and ensure reproducibility, but may occasionally penalize valid paraphrases outside the pattern list. To enable human auditing, our CLI exports anonymized blind review sheets (`blind_review_sheet.jsonl`).

---

## 7. Conclusion

Activation steering on open-weights LLMs is **not** a drop-in replacement for prompt memory—but neither is it ineffective. On `Qwen/Qwen3-8B`, mid-layer residual steering reliably transfers stylistic preferences (`+40.0 pp` on conciseness with `97.5%` factual retention and zero prompt tokens) and enables a **hybrid** architecture that matches selective text memory in end-to-end multi-session dialogues (`84.4%` vs. `83.3%`) while trimming input tokens. Yet for lexical/factual preferences, out-of-distribution task families, and multi-preference composition, **selective text memory remains the strongest, most robust, and often fastest baseline**. Future work should investigate orthogonalized multi-vector composition, task-invariant vector extraction across diverse prompt templates, and lightweight preference-lifecycle classifiers to close the `8.5%` false-persistence gap.

---

## References

- Bo, J., et al. (2025). *Steerable Chatbots: Exploring Personalization Control Interfaces via LLM Activation Steering*. arXiv:2505.04260.
- Stolfo, A., Balachandran, V., Yousefi, S., Horvitz, E., & Nushi, B. (2024). *Improving Instruction-Following in Language Models through Activation Steering*. arXiv:2410.12877.
