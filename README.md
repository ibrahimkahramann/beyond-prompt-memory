# Beyond Prompt Memory

**Efficient and Persistent LLM Personalization through Activation Steering**

An independent empirical research prototype comparing prompt-based user memory against inference-time activation steering for persistent, multi-session personalization in open-weights Large Language Models (LLMs).

---

## Research Question

When a user states a preference in natural language (e.g., *"From now on, expand technical acronyms on first use"*), how effectively can a model apply that preference across future sessions **without re-injecting the preference text into every prompt and without updating model weights**?

**Primary question:** On the same open-weights model, user preference, and new task, how well does activation steering preserve both **preference adherence** and **task correctness** compared to explicit text instructions—and at what cost in input/output tokens, latency, and GPU memory?

**Secondary questions:**
1. How reliably can natural user feedback distinguish persistent preferences, one-shot overrides, updates, cancellations, and non-preferences?
2. Do steering representations transfer to paraphrased queries and **unseen (held-out) task families**?
3. When multiple compatible preferences are composed simultaneously, do they interfere?
4. When a user requests a one-shot exception or cancels a preference, does stale behavior persist (*false persistence*)?
5. Can a simple **selective text memory** match or outperform steering at lower total cost?

---

## Compared Approaches

All five methods run on the **same open-weights model (`Qwen/Qwen3-8B`, non-thinking mode, `bfloat16`)**, tokenizer, base system prompt, decoding parameters, and hardware:

| Method | Mechanism | Role in Study |
|---|---|---|
| `baseline` | No stored preference; current user query only | Measures default model behavior |
| `full_profile` | All active persistent user preferences injected as text | Simple, strong text-memory reference |
| `selective_text` | Only task-relevant active preferences injected as text | Isolates retrieval/selection gains from representation gains |
| `steering` | Selected behavior applied via mid-layer residual stream vector (`h' = h + alpha * v`); **zero past preference text in prompt** | Tests non-textual representation transfer |
| `hybrid` | Subset of behaviors steered via vectors, remainder passed as text | Tests whether textual and activation representations complement each other |

---

## Experimental Design & Validity Controls

To prevent conflating preference-detection errors with representation limits, the study separates two tracks:

1. **Representation Experiment (Oracle Preferences):** All preference-aware methods receive the exact ground-truth active preference(s). Measures how well each representation mechanism transfers behavior to new tasks.
2. **End-to-End Multi-Session Experiment:** The system observes raw natural-language user utterances across sessions (global preferences, one-shot exceptions, updates, cancellations, non-preferences, and cross-user isolation). Extraction, state selection, and generation errors are reported separately.

**Core validity rules:**
- **Zero data leakage:** Distinct splits for vector extraction (`extraction`), layer/strength selection (`validation`), and final evaluation (`test`). No paraphrased overlap across splits.
- **Held-out OOD transfer:** At least one task family is completely excluded from vector extraction and hyperparameter tuning.
- **Zero-coefficient control:** Steering with `alpha = 0.0` is explicitly verified to match `baseline`.
- **Anti-shortcut evaluation:** Preference adherence uses deterministic Python checks designed to catch degenerate shortcuts (e.g., truncating key facts to be concise, empty/repeated bullet points, or avoiding acronyms instead of expanding them).
- **Honest scope:** Selecting from pre-extracted behavioral steering vectors is distinct from learning arbitrary novel vectors directly from free-form user text at runtime. Both capabilities and limitations are documented explicitly.

---

## Key Results (`Qwen/Qwen3-8B`, `bfloat16`, NVIDIA L4 24 GB)

Full analysis, statistical tests, and failure cases are documented in **[paper/report.md](paper/report.md)**. **[Open the interactive demo](https://ibrahimkahramann.github.io/beyond-prompt-memory/)** to compare all 5 methods on real `Qwen/Qwen3-8B` outputs across multiple sessions.

![Overall Joint Success Across Experimental Tracks](results/figures/fig1_overall_comparison.svg)

| Method | Track 1 Single (`n=120`) Joint / Adh / Task | Track 1 Seen vs. OOD (`option_comparison`) | Track 1 Multi-Pref (`n=48`) Joint | Track 2 E2E Multi-Session (`n=90`) Joint | Track 1 Mean In / Out Tokens |
|---|---:|---:|---:|---:|---:|
| `baseline` | 0.367 / 0.517 / 0.825 | 0.378 / 0.333 (`-4.4 pp`) | 0.083 | 0.511 | 73.9 / 166.1 |
| `full_profile` | 0.683 / 0.792 / **0.892** | 0.689 / 0.667 (`-2.2 pp`) | 0.333 | 0.833 | 146.5 / 100.8 |
| `selective_text` | **0.800** / **0.942** / 0.858 | **0.822 / 0.733** (`-8.9 pp`) | **0.417** | 0.833 | 111.9 / 127.4 |
| `steering` | 0.508 / 0.675 / 0.775 | 0.578 / 0.300 (`-27.8 pp`) | 0.083 | 0.767 | **73.9** / 132.7 |
| `hybrid` | 0.625 / 0.775 / 0.792 | 0.722 / 0.333 (`-38.9 pp`) | 0.229 | **0.844** | 88.5 / 133.4 |

**Main takeaways:**
- **Activation steering transfers stylistic behaviors with zero prompt overhead:** Pure `steering` significantly beats `baseline` (`+14.2 pp` in Track 1, McNemar `p = 0.0095`; `+25.6 pp` in Track 2, `p = 5.65e-6`), led by `concise` (`+40.0 pp` at `97.5%` task correctness). Zero-coefficient control (`alpha = 0.0`) matches `baseline` token-for-token.
- **Selective text memory remains strongest overall:** Pure `steering` trails `selective_text` (`-29.2 pp`, `p = 3.11e-8`) due to poor lexical steering (`expand_acronyms`: `0.400` vs. `0.750`), OOD degradation (`-27.8 pp` on held-out `option_comparison`), and severe additive multi-vector interference (`0.083` joint success).
- **Hybrid steering + text matches selective text in end-to-end multi-session dialogues:** Automatically routing stylistic traits (`concise`, `structured`) to vectors and lexical traits (`expand_acronyms`) to text achieves `84.4%` vs. `83.3%` (`p = 1.0`) while saving `-18.3` input tokens/turn.
- **End-to-end preference extraction (`Qwen/Qwen3-8B`):** `93.85%` accuracy (`0.765` macro-F1; `1.000` F1 on `none` and `one_shot`), with missed cancellations (`50%` recall) and over-generalized task-scoped rules (`16.7%` recall) driving an `8.46%` system false-persistence rate.

---

## Target Behaviors (v1)

| Preference | Deterministic Adherence Check | Degenerate Shortcut Guarded Against |
|---|---|---|
| `concise` | Word count within task limit + required facts present | Omitting essential content just to shorten output |
| `structured` | Valid bullet/numbered list with minimum items + required facts | Empty, redundant, or filler bullets |
| `expand_acronyms` | Target acronym(s) present and accurately expanded on first use | Avoiding target acronyms or giving incorrect expansions |

---

## Repository Structure

```text
beyond-prompt-memory/
├── pyproject.toml
├── README.md
├── LICENSE
├── data/                        # Synthetic leakage-free English benchmark splits (JSONL)
├── notebooks/
│   └── colab_runner.ipynb       # Lightweight Colab A100/L4 GPU experiment runner
├── src/beyond_prompt_memory/
│   ├── config.py                # Model, decoding, and experiment configuration
│   ├── schemas.py               # Typed data models for tasks, sessions, and telemetry
│   ├── prompts.py               # Shared base prompt and contrastive/profile templates
│   ├── state.py                 # Per-user preference state machine & extractor interface
│   ├── engine.py                # Open-weights HF runner (TTFT, latency, VRAM) + Mock runner
│   ├── methods.py               # Unified interface for all 5 compared methods
│   ├── cli.py                   # Reproducible command-line experiment runner
│   ├── steering/
│   │   ├── hooks.py             # PyTorch residual-stream forward hooks (multi-vector, alpha=0 control)
│   │   └── extractor.py         # Contrastive mean-difference vector extraction & serialization
│   └── eval/
│       ├── evaluators.py        # Deterministic preference checks + rubric & optional judge interface
│       └── metrics.py           # Paired diffs, bootstrap CIs, transfer gaps, cost & latency summaries
└── tests/                       # Local CPU unit tests (no GPU required)
```

---

## Quick Start

### Local Development & Unit Tests (CPU)
```bash
pip install -e ".[dev]"
python -m unittest discover -s tests -v
```

### GPU Experiments (Google Colab L4 / A100)
Open `notebooks/colab_runner.ipynb` in Google Colab with an L4 (24 GB) or A100 (40/80 GB) runtime, mount Google Drive for persistent artifacts, and invoke the CLI commands (`bpm extract-vectors`, `bpm tune-steering`, `bpm run-representation`, `bpm run-e2e`, `bpm evaluate`).

---

## References

- Stolfo et al. (2024), *Improving Instruction-Following in Language Models through Activation Steering* ([arXiv:2410.12877](https://arxiv.org/abs/2410.12877))
- Bo et al. (2025), *Steerable Chatbots: Exploring Personalization Control Interfaces via LLM Activation Steering* ([arXiv:2505.04260](https://arxiv.org/abs/2505.04260))

---

## License

MIT License. See [LICENSE](LICENSE).
