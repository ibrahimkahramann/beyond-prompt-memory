# Synthetic Benchmark Dataset Card

All benchmark files in `data/` are **synthetic English evaluation datasets** constructed deterministically via [scripts/build_datasets.py](../scripts/build_datasets.py). They are designed to test representation transfer, compositionality, out-of-distribution (OOD) generalization, preference lifecycle management, and cross-user isolation. They are **not** real user interaction logs and must not be presented as human satisfaction measurements.

## Split Overview

| File | Size | Task Families Included | Purpose |
|---|---:|---|---|
| `extraction_pairs.jsonl` | 108 contrastive pairs (36/preference) | `technical_qa`, `summarization`, `code_explanation` | Contrastive activation vector extraction (`mean(h_pos - h_neg)`) |
| `validation.jsonl` | 36 examples (12/preference) | `technical_qa`, `summarization`, `code_explanation` | Selecting steering `(layer, alpha)` and hybrid policy rule |
| `test_single.jsonl` | 120 examples (3 prefs × 4 families × 10) | All 4 families (30 held-out OOD `option_comparison`) | Primary Track 1 oracle representation comparison |
| `test_multi_pref.jsonl` | 48 examples (4 combos × 4 families × 3) | All 4 families (12 held-out OOD `option_comparison`) | Pairwise and 3-way preference compositionality |
| `test_negative_controls.jsonl` | 12 examples (4 families × 3) | All 4 families (3 held-out OOD `option_comparison`) | No-active-preference control against over-application |
| `test_multisession.jsonl` | 36 scenarios (130 total turns) | All 4 families | Track 2 end-to-end persistence, exceptions, cancellation, task-scoping, and cross-user isolation |

## Validity Guarantees

1. **Held-out OOD family:** `option_comparison` never appears in `extraction_pairs.jsonl` or `validation.jsonl`.
2. **Disjoint topics & zero prompt overlap:** Verified automatically by `bpm validate-dataset --data-dir data --held-out-family option_comparison`.
3. **Anti-shortcut evaluation criteria:** Every test item defines explicit `required_facts` patterns evaluated independently of style, alongside deterministic style criteria (`max_words`, `required_min_bullets`, `target_acronyms`).
