---
id: NOTE-T-M4.9-6
type: build-note
author_role: engineer
milestone: M4.9
version: 1
status: in-review
owner: team
inputs: [D-0025 (T-M4.9-12, T-M4.9-6; Team Lead's ruling of 2026-12-02 ~05:45Z), SPEC-COMP-M4.3-CHECKS (v1.1, section 8), CALC-004 (v2.1), CALC-009 (v1.2)]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, liaison]
---

# Build note T-M4.9-12 and T-M4.9-6: the standing pre-check, WT-h and WT-h2 on the 2.0.0 build

## Summary

| Item | Result |
|---|---|
| Build timed (C, "2.0.0") | `c477d3b769c110826707e58f1c3e891a25f1bb75`, MODEL_VERSION 2.0.0, data `_2.0.0`, identifier `bwr-toy-2.0.0+data.4b40e548443b` (240 core) |
| Reference (R) | main before hardening, `2de313f9fd1ecc6d00c83d6e9f746afc47066b52` |
| T-M4.9-12, standing pre-check (240 / P = 75, one-cycle `evaluate_population`) | t_ref / t_test = 0.148 44 s / 0.157 11 s = **0.945 ≥ 0.80: pass** |
| T-M4.9-6, WT-h (nine judged rows, B_h = 1.10) | **all nine pass**; c from 1.008 to 1.069; no fail, no unresolved row, no rerun, no replacement |
| WT-h2 (nine information rows) | reported; one rule-3 flag (560 / P = 10, information) |

The judged numbers, the CALC-009 work change and c / (1 + w) per row are in CALC-004 v3 (`build/calcs/CALC-004-timing-overhead.ipynb`), Steps 7 to 10, the part B Results and Conclusions. I changed no code.

## WT-h per row (from CALC-004 v3)

| Judged row | c | c ± 2 × SE | Verdict (B_h = 1.10) | w (CALC-009; information) | c / (1 + w) (information) |
|---|---|---|---|---|---|
| `evaluate_patterns` 240 / 75 | 1.0084 | [0.9616, 1.0553] | pass | +1.59% | 0.9927 |
| `evaluate_patterns` 240 / 100 | 1.0598 | [1.0147, 1.1048] | pass | +0.43% | 1.0553 |
| `evaluate_patterns` 560 / 75 | 1.0372 | [0.9907, 1.0836] | pass | +3.28% | 1.0043 |
| `evaluate_patterns` 560 / 100 | 1.0270 | [0.9759, 1.0781] | pass | +3.48% | 0.9925 |
| `evaluate_patterns` 764 / 75 | 1.0692 | [1.0108, 1.1277] | pass | +7.76% | 0.9922 |
| `evaluate_patterns` 764 / 100 | 1.0620 | [1.0111, 1.1129] | pass | +7.39% | 0.9889 |
| `evaluate_population`, 1 cycle, 240 / 75 | 1.0423 | [0.9969, 1.0876] | pass | +2.91% | 1.0129 |
| `evaluate_population`, 1 cycle, 560 / 75 | 1.0625 | [1.0158, 1.1093] | pass | +4.47% | 1.0171 |
| `evaluate_population`, 1 cycle, 764 / 75 | 1.0209 | [0.9626, 1.0793] | pass | +1.58% | 1.0051 |

## Window record

| Stage | Start (UTC) | End (UTC) | Time |
|---|---|---|---|
| WINDOW-OPEN created; idle wait (load 0.29 after 60 s) | 06:03:16 | 06:04:16 | 60 s |
| Pre-check (T-M4.9-12) | 06:04:16 | 06:04:28 | 11 s |
| WT-h | 06:04:28 | 06:17:00 | 752 s |
| WT-h2 | 06:17:00 | 06:23:27 | 386 s |
| WINDOW-OPEN removed | 06:23:27 | | |

No other job of mine ran during the window. T-M4.9-4 had finished at 06:03 UTC, before it opened.

## Tooling and raw files

All in `build/prototypes/solver/wth-T-M4.9-6/` (new for D-0025; not the WT-d tooling):

| File | What |
|---|---|
| `wth_worker.py` | timing worker: one process of one version; one BLAS thread, read from OpenBLAS |
| `wth_run.py` | driver: stages `slots`, `precheck`, `wth`, `wth2`; the designs of SPEC-COMP-M4.3-CHECKS 8.2 and 8.3; rules 2, 2c and 3 |
| `run_window.sh` | window script: WINDOW-OPEN, idle wait, pre-check, then WT-h and WT-h2 on a pass |
| `EXPORTS.txt`, `slot-hashes.tsv`, `slot-a/`, `slot-b/` | the exports timed (`v0` = `2de313f9` `ssga`; `v2` = `c477d3b` `ssga toybwr`) and their tree digests |
| `precheck.jsonl`, `wth.jsonl`, `wth2.jsonl` | raw records: every timed call |
| `window.log`, `run_window.out` | window times and loads; the driver's progress lines |

## Validity

Per the Team Lead's ruling, these timings count for 2.0.0 only if `toybwr/`, `ssga/`, `benchmarks/` and the scripts are byte-identical between `c477d3b` and the tag commit. I did not change any of them. The check belongs to the tag step.
