---
id: TEST-RESULTS-D-0023
type: test-results
author_role: test-engineer
milestone: M4
version: 1
status: in-review
owner: team
inputs: [TEST-PLAN-D-0023, D-0023, F-0304, F-0305, "SPEC-TECH-001 v7.8", "SPEC-COMP-M4.5-HOTWORTH v1.1", "SPEC-COMP-M4.12-FINAL v1.1", "CALC-006 v4.3"]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, release-manager]
---

# Results D-0023 (team branch head `94cc5e7`, model `2.0.0-dev.1`, baseline `_2.0.0-dev.1`)

I ran every check in `/home/user/ga-team` at `94cc5e7` with a clean tree. The two lock readers and the two suites each ran in their own pytest process (`python -m pytest -q -p no:cacheprovider <path>`), one BLAS thread. Python 3.13.18, numpy 2.5.3, scipy 1.18.1.

**Counts at the head**

| Run | Result | At `c0402b6` + B (F-0299, for comparison) |
|---|---|---|
| Lock, model-side reader (`toybwr/tests/test_regression.py`) | 18 passed, 2 skipped (the problem triples) | 18 passed, 2 skipped |
| Lock, GA-side reader (`tests/test_bwr_toy_regression.py`) | **19 passed** | 9 failed (KeyError) |
| Full suite, model (`toybwr/tests`) | **390 passed, 7 skipped**, 55 s | 6 failed, 379 passed, 7 skipped |
| Full suite, GA side (`tests`) | **198 passed, 1 skipped**, 90 s | 17 failed, 178 passed, 1 skipped |
| `toybwr/tests/test_physics.py` alone | 56 passed, about 40 s (budget 45 s; F-0306 item 3) | 2 failed, 50 passed, 12 s |
| CALC-006 v4.3 | 157 of 157 measured checks pass, 467 s | v4.2: 131 of 136 |

The new tests: model side 5 (`test_cli_baseline_follows_running_version`, `test_v13_picks_dr_matches_loading_alone` ×3, `test_v13_map_record_rule`); GA side 3 (`test_lock_diagnostic_keys_are_exact` ×2, `test_cli_baseline_follows_running_version`).

# Results D-0023

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| T1 GA-side lock | Pass | 19 passed against `_2.0.0-dev.1` | F-0304 (a) |
| T2 diagnostics exact | Pass | 2 passed | F-0304 (a) |
| T3 model-side lock | Pass | 18 passed, 2 skipped | — |
| T4 CLI table = running baseline | Pass | `test_cli.py` 18 passed (the 3 table tests and the entry point compare with `_2.0.0-dev.1`) | F-0304 (b) |
| T5 CLI equivalence | Pass | 7 of 7 against `_2.0.0-dev.1` | F-0304 (b) |
| T6 CLI baseline selection | Pass | both sides; tag `2.0.0-dev.1`, text differs from B0 | F-0304 (b) |
| T7 B0 text still pinned | Pass | `test_b0_cli_fails_when_baseline_missing` | — |
| T8 fast set re-picked | Pass | top DR per type on `2.0.0-dev.1`: 240 sets 310 / 334 / 350, 560 310 / 333 / 316, 764 310 / 333 / 313 (ARO / rodded / cold), the same as CALC-006 v4.3; batch vs alone DR agree to 1e-8. Before the per-map commit, the 764 V-13 tests also failed on set 333, which the old v0-DR pick missed | F-0304 (c) |
| T9 per-map rule | Pass | `test_v13_map_record_rule` | — |
| T10 V-13 (a), fast | Pass | 3 of 3; the eight 764 maps within their flat bounds | — |
| T11 V-13 (b), fast | Pass | 3 of 3; the eight 764 maps within their flat and warm bounds; `n_solve_unconverged` 0 | — |
| T12 full suites | Pass | counts above | — |
| T13 CALC-006 v4.3 | Pass | 157 of 157; exactly the eight 764 maps exceed 1e-4; (b) values equal the record at 5 significant figures; digits beyond v7.8 6.6.1's | F-0306 item 1 |
| T14 branch rule | Pass | `git diff --quiet 2de313f9..HEAD -- .devteam/bwr-toy-model .devteam/sexual-selection-ga` empty | — |
| T15 F-0305 text | Pass | FINAL v1.1 3 names `identifier`, `model_version`, `date_utc`, `commit`, `decision` and the run-filled environment fields, and requires byte-identical arrays; the generator's metadata keys (from `_2.0.0-dev.1.json`) are all covered. HOTWORTH v1.1 2 change 6 names `build/calcs/CALC-009-before-after-hot-worth.ipynb`, which exists | F-0305 closed |

## The eight 764 maps on `2.0.0-dev.1` (CALC-006 v4.3, 5 significant figures)

| Set | Flat max \|Δφ\| | Warm max \|Δφ\| | Max \|Δk\| |
|---|---|---|---|
| 330 | 1.4665e-4 | 2.2234e-4 | 6.8e-9 |
| 331 | 4.8611e-5 | 1.2376e-4 | 7.1e-9 |
| 332 | 1.5745e-4 | 1.5823e-4 | 7.9e-9 |
| 333 | 1.9026e-4 | 1.9158e-4 | 7.8e-9 |
| 334 | 1.4542e-4 | 1.4627e-4 | 7.5e-9 |
| 335 | 1.0353e-4 | 1.0477e-4 | 8.1e-9 |
| 339 | 7.4047e-5 | 1.2336e-4 | 6.8e-9 |
| 340 | 1.1289e-4 | 1.1717e-4 | 7.5e-9 |

Every other map on every core meets 1e-4 (764 worst: 9.390e-5 flat, set 337; 9.470e-5 GA path, set 336). Largest \|Δk\| anywhere 8.62e-8. These bounds are **PROVISIONAL** on decision #17 option (0).
