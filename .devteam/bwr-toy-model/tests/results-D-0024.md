---
id: TEST-RESULTS-D-0024
type: test-results
author_role: test-engineer
milestone: M4.12
version: 1
status: in-review
owner: team
inputs: [TEST-PLAN-D-0024, D-0024, F-0302, F-0306, F-0311, "SPEC-TECH-001 v7.9 (6.6.1, 6.9, 7.6, 7.7, 12)", "SPEC-COMP-M4.12-FINAL v1.1", "SPEC-COMP-M4.2-VERIF v1.3", "CALC-006 v4.4", "CALC-012 v4", "CALC-014 v1"]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, release-manager]
---

# Results D-0024 (team branch, commit B `4871a68`, model `2.0.0`, baseline `_2.0.0`)

I ran every check in `/home/user/ga-team` with a clean tree for my files, one BLAS thread, each reader and each suite in its own pytest process. Python 3.13.18, numpy 2.5.3, scipy 1.18.1. The commits after the `2.0.0-dev.1` tag (`94cc5e7`) are `d9dfba5` (mine: tests), `7975a4e` (commit A, Engineer), `4871a68` (commit B, mine: the `_2.0.0` baseline) and `5bba80a` (another role's documents).

**Counts**

| Run | At B `4871a68` | At A `7975a4e` (lock stops by design) | At `d9dfba5` (`2.0.0-dev.1`) |
|---|---|---|---|
| Lock, model-side reader | **18 passed, 2 skipped** (the problem triples) | fails with the rule-5 message | 18 passed, 2 skipped |
| Lock, GA-side reader | **19 passed** | fails with the rule-5 message | 19 passed |
| Full suite, model (`toybwr/tests`) | **390 passed, 8 skipped** | — | 391 passed, 7 skipped, 30 s |
| Full suite, GA side (`tests`) | **198 passed, 1 skipped** | — | 198 passed, 1 skipped, 64 s |
| `toybwr/tests/test_physics.py` alone | about 21.5 s | about 21.5 s | **19.45 s** (was 37.3 s at `94cc5e7`); 11.8 s on 1.0.0. Budget 45 s |
| CALC-006 v4.4 | every number equal to the `d9dfba5` run (scratch copy) | — | **165 of 165** measured checks pass, 502 s |

The eighth skip at B is `test_step_baseline_matches_running_version`, which is keyed to `2.0.0-dev.1` (F-0311 item 2).

# Results D-0024

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| T1 CLI module collects on a version with no baseline | Pass | archives of `7ec93ef` and `7975a4e` with the new `test_cli.py`: no collection error; 5 failed, each with the rule-5 message; 14 passed | F-0302 item 4 |
| T2 lazy lookup regression test | Pass | `test_baseline_lookup_is_lazy` passes | F-0302 item 4 |
| T3 B0 check on both sides | Pass | per core on both sides, at `d9dfba5` and at B | F-0302 item 5 |
| T4 `_baseline_cli` reuses `_lock()` | Pass | `tests/test_bwr_toy_adapter.py` passes; `tests/` added to `sys.path` only if absent | F-0302 item 5 |
| T5 stored fast V-13 set | Pass | `test_v13_fast_set_record` 3 passed; the stored 2.x list equals SPEC-TECH-001 v7.9 6.6.1; a MAJOR with no list gives a `LookupError` naming CALC-006 | F-0306 (closed) |
| T6 `test_physics.py` time | Pass | 19.45 s (2.x), 11.8 s (1.x), about 21.5 s at A and B; budget 45 s | F-0306 item 3 |
| T7 CALC-006 v4.4 records and checks the fast set | Pass | 165 of 165, the 8 "V-13 set" checks included; the notebook's list equals `test_physics.py`'s (read with `ast` from the export) | F-0306; F-0302 item 1 |
| T8 CALC-006 at 2.0.0 repeats `2.0.0-dev.1` | Pass | scratch copy at `4871a68`: every check passes, every printed number equal; only Setup identifiers, commit and times differ | — |
| T9 four pre-hardening test files | Pass | `git diff --quiet 2de313f9 HEAD` on the four files: no difference; 57 passed | — |
| T10 final baseline equals the step baseline | Pass | `tests/check_final_baseline-D-0024.out`: 218 of 218 arrays byte-identical; only `commit`, `date_utc`, `decision`, `identifier`, `model_version` differ; same `+data` part | — |
| T11 lock through both readers at B | Pass | 18 passed, 2 skipped; 19 passed | — |
| T12 full suites at B | Pass | 390 passed, 8 skipped; 198 passed, 1 skipped | F-0311 item 2 (one skip) |
| T13 earlier baselines kept | Pass | `_v0` unchanged since `1.0.0`; `_2.0.0-dev.1` unchanged since `74505f6` | — |
| T14 identifier four ways | Pass | `bwr-toy-2.0.0+data.4b40e548443b` from both names and both `--version` commands | — |
| T15 CALC-012 on 2.0.0 | Pass | CALC-012 v4, run with `CALC012_FINAL=4871a68` (scoring 22.6 min). Sanity checks pass on the final export, and identifier and hot worth 0.22 are asserted per core. Parts A and B print the same lines as v3, except the worker count and the number of counter batches. Part C: R1 on 2.0.0 is within on the 240 core; the 560 core exceeds on `rpf_states` 5.7e-4 and `rpf_max` 1.1e-4; the 764 core exceeds on the same ten keys as v0 (power shape 2.7e-3, PBPR, violation sum and cv 3.8e-4, `E_states` 3.6e-3, `E_target` 1.4e-3). No whole-batch ranking moves. The slowest solve is 153, 389 and 2,125 iterations (v0 153, 297, 1,041). All 75 per-key rows equal CALC-014 item 9 | — |
| T16 CALC-014 check | Pass | `tests/check_calc014.py`, output `tests/check_calc014-D-0024.out`: reference-loading table, 234 numbers on 3 cores, all equal to CALC-014 item 2 (and `n_solve_unconverged` 0, every search converged, on 2.0.0); step contribution, 4 rows (regression result cases from the stored `_v0` and `_2.0.0` baselines, 149 loadings; 300 random loadings per core evaluated here), every cell equal to CALC-014 item 3 and item 8 | — |

## Notes

- **CALC-014 check route (T16).** My script exports v0 (`2de313f9`) and B (`4871a68`) with `git archive` and evaluates each in its own `python -I` process; it does not use CALC-014's worker. For the regression row it reads the stored lock baselines instead of re-evaluating the cases, so it checks CALC-014's evaluation and the baselines against each other. Numbers are compared as the strings CALC-014 prints (`%.6g`, `%.6f`, `%+.4g`, `%.3g`).
- **Step = whole move.** At these precisions the v0 → 2.0.0 numbers equal CALC-009 v1.1's 1.0.0 → `2.0.0-dev.1` numbers, which is what decision #16 (v0's solver kept) and the byte-identical final baseline predict.
- Decision #17 is still provisional on option (0). Tagging 2.0.0 is the Release Manager's.
