---
id: SPEC-COMP-M4.1-LOCK
type: component
author_role: architect
milestone: M4.1
version: 1.1
status: in-review
owner: team
inputs: ["D-0017 (the Team Lead's ruling on F-0260)", findings/F-0260, "SPEC-TECH-001 (v7.3: 10.2)", "PLAN-TASKS-001 (v6.1: T-M4.1-2, the lean-rule table, T-M4.1-7, T-M3.1-8 to T-M3.1-15)", "SPEC-TECH-001 (v7.1: 6.6, 6.9, 7.3, 7.4, 7.6, 10)", "log/decisions.md (row 16)", build/prototypes/regression/ (B0 and its metadata, the generator, the lock prototype, b0-repeat-check.md, lock-sensitivity.md, make_bwr_regression_baseline-fix-F-0155.md, review-engineer.md), reviews/QA-RERUN-CALC-003]
visible_to: [team-lead, liaison, architect, planner, engineer, test-engineer, qa-reviewer, writer, researcher, release-manager]
---

# Regression lock and test-suite layout (T-M4.1-2, lean note)

## 0. Change note

**Version 1.1 (dispatch D-0017, F-0260).** `tests/test_cpga.py` is an existing GA-side test file that this note left out. It tests the CPGA and must pass unchanged in every model version (B-2.3, SPEC-TECH-001 v7.3 10.2). In 4.2 it now has a budget of its own, 10 s, taken from the 25 s the other three existing files had together. Those three now have 15 s. The GA-side total stays at 177 s. F-0260 reports `test_cpga.py` at 4.6 to 5.7 s on one core, and the other three at 5 to 7 s together, in the WT-a0 timing run (`build/prototypes/suite-timing.md`, which I did not read). Nothing else changed.

## 1. What this note is

This is the short note the lean rule asks for (PLAN-TASKS-001 v6.1 section 6). M3.1 (accepted, D-0010) already prototyped the lock. So I add no new design here. I cite the M3.1 records, fix the M4.1 file list, and fix how the test files are split, with a runtime budget for each.

**Terms.**
- **B0:** the regression baseline made on main (v0), stored as `bwr_toy_regression_baseline_v0.npz` and `.json` (SPEC-TECH-001 7.3, 7.6).
- **Lock:** the test that re-evaluates every case of 7.1 and compares each output with B0 within its lock tolerance (7.4). The GA-side lock is the lock of record.
- **Runtime budget:** the share of the 5-minute suite limit (B-5.1, 10.4) that I give to one test file. It is an allocation for planning, not a measurement.

## 2. The M3.1 records this note cites

| Record | Where | What it shows |
|---|---|---|
| B0 and its metadata | `build/prototypes/regression/bwr_toy_regression_baseline_v0.npz`, `.json` | 14 cases, 200 arrays, 3 command-line texts; commit `2de313f9fd1ecc6d00c83d6e9f746afc47066b52` |
| B0 repeat check (T-M3.1-4) | `build/prototypes/regression/b0-repeat-check.md` | A second run is bit-identical. A full generator run takes about 2.5 s. |
| Generator review (T-M3.1-7) | `build/prototypes/regression/review-engineer.md` | Uses only names on main (plus `solve_core`, also frozen), covers every case of 7.1, runs unchanged through the adapter |
| Generator fix, F-0155 (T-M3.1-11) | `build/prototypes/regression/make_bwr_regression_baseline-fix-F-0155.md` | Tag, metadata and worktree-commit fixes; B0 regenerates byte-equal; lock still 19 of 19 |
| Generator fix, F-0184 (T-M3.1-14) | `build/prototypes/regression/make_bwr_regression_baseline.py` | The code carries the F-0184 change (no bytecode written into `--repo`). F-0184 itself was not in my inputs. |
| Lock prototype (T-M3.1-5) | `build/prototypes/regression/lock-sensitivity.md`, `test_bwr_toy_regression.py` | Passes on v0 (19 tests), fails with the B-5.6 message on a data edit and with B-5.7 messages on a 1e-6 → 1e-5 solve tolerance. Each lock run takes about 3 s. |
| CALC-003 and QA's rerun (T-M3.1-9) | `reviews/QA-RERUN-CALC-003.md` | Clean rerun. Every lock tolerance stays at its 7.4 starting value. `cost` spread is exactly 0. |
| CALC-003 v2 and QA's addendum (T-M3.1-10, T-M3.1-13) | not in `reviews/` | I did not find the addendum. The lock prototype already holds `cost: 0` (F-0150), as 7.4 v5 requires. |
| Batch set (T-M3.2-8) | `bwr_toy_batch_set.json`, written by CALC-012 at M3.2 (6.9 item 2) | Not in my inputs; I cite it by name only. |

## 3. The M4.1 file list

T-M4.1-7 copies exactly these files to the team branch. Data files must be byte-identical to the workspace copies.

| # | Repository path | Source in the workspace | Basis |
|---|---|---|---|
| 1 | `toybwr/tests/data/bwr_toy_regression_baseline_v0.npz` | `build/prototypes/regression/` | 7.3, 7.6 (B0) |
| 2 | `toybwr/tests/data/bwr_toy_regression_baseline_v0.json` | `build/prototypes/regression/` | 7.3, 7.6 |
| 3 | `toybwr/tests/data/bwr_toy_adversarial_set.npz` | `build/prototypes/adversarial/` | 6.6; T-M4.1-7 |
| 4 | `toybwr/tests/data/bwr_toy_batch_set.json` | `build/prototypes/batch/` | 6.9 item 2; F-0149; T-M4.1-7 |
| 5 | `tests/make_bwr_regression_baseline.py` | `build/prototypes/regression/` (with the F-0155 and F-0184 fixes) | 7.3; 10.2 |
| 6 | `tests/make_bwr_adversarial_set.py` | `build/prototypes/adversarial/` | 6.6; 10.2 |
| 7 | `tests/test_bwr_toy_regression.py` | `build/prototypes/regression/` | 7.3 (the GA-side reader, lock of record); 10.2 |

Rules for the copy:
- **Nothing else under `toybwr/`** than `toybwr/tests/data/` (7.3). No `__init__.py`, no product code.
- **No code edits are needed for the new location.** The generator's defaults are `--repo` = the parent of its folder and `--out` = `<repo>/toybwr/tests/data`. The lock's defaults are the repository root and `toybwr/tests/data/bwr_toy_regression_baseline_v0`. The lock imports the generator from its own folder, so files 5 and 7 must sit together in `tests/`.
- **Tolerances:** the lock keeps the CALC-003 tolerances as the prototype holds them, with `cost` and BWR-cost `s` exact (7.4, F-0150).
- **Not copied:** `run_lock_sensitivity.py`, `test_make_bwr_regression_baseline.py`, the `.md` records and `__pycache__/`. They stay in the workspace as the M3.1 record. 10.2 lists the generator, not its own tests, for the repository.
- **Size:** the Test Engineer reports B0's real size (7.6).
- Files 3, 4 and 6 come from folders I was not given. If either folder lacks the named file, the Test Engineer raises a finding.

## 4. Test-file split and runtime budgets

The split is the one in 10.1 and 10.2; I do not change it. The limit is 300 s for the whole suite on one core, with a target of 180 s (B-5.1, 10.4). The budgets below add up to 177 s. The only measured numbers in the cited records are the GA-side lock (about 3 s) and a generator run (about 2.5 s); every other budget is an allocation that T-M4.1-3 checks. (v1.1: F-0260 also reports the WT-a0 times of the four existing files; I quote them in the change note.)

### 4.1 Model side: `toybwr/tests/` (one subprocess, run by `tests/test_toybwr_suite.py`)

| File | Lands | Budget (s) |
|---|---|---|
| `conftest.py`, `__init__.py`, process start | M4.10 | 5 |
| `test_physics.py` | M4.10 | 45 |
| `test_cycle.py` | M4.10 | 15 |
| `test_errors.py` | M4.10 | 10 |
| `test_version.py` | M4.10 | 5 |
| `test_data_files.py` | M4.10 | 5 |
| `test_regression.py` (model-side reader of 7.3) | M4.10 | 10 |
| `test_batch_dependence.py` (6.9 item 6; bound: the B-8.2 ceiling, since per-loading convergence is not adopted, decision #16) | M4.10 | 5 |
| `test_isolation.py` | M4.10 | 10 |
| `test_cli.py` | M4.10 | 10 |
| **Model side total** | | **120** |

### 4.2 GA side: `tests/`

| File | Lands | Budget (s) |
|---|---|---|
| `test_bwr_toy.py`, `test_reference_ga.py`, `test_ssga.py` (unchanged, B-2.3) | exist | 15 together |
| `test_cpga.py` (unchanged, B-2.3; v1.1, F-0260) | exist | 10 |
| `test_bwr_toy_regression.py` (the lock) | **M4.1** | 10 |
| `test_bwr_toy_adapter.py` | M4.10 | 10 |
| `test_saved_results_stamp.py` | M4.4 | 5 |
| `test_bwr_toy_data_copies.py` | M4.10 | 2 |
| `test_toybwr_suite.py` | M4.10 | the model side, 120 |
| Integration shim test (M4.9) | M4.9 | 5 |
| **GA side total, including the model side** | | **177** |

Generators (`make_bwr_regression_baseline.py`, `make_bwr_adversarial_set.py`) are not collected by pytest and have no budget.

### 4.3 Using the budgets
- T-M4.1-3 estimates each file against its budget; T-M4.1-8 measures the M4.1 files.
- The Test Engineer may move seconds between files, as long as the total stays at or under 180 s.
- If the total cannot stay under 300 s, T-M4.1-4 decides: proceed, or move tests to the notebooks (10.4).

## 5. Riskiest assumption

That the lock, copied unchanged, passes on the team branch at B0's commit as it did on the v0 export. The M3.1 prototype tested this on the export (19 passed); T-M4.1-8 tests it on the branch.

## 6. Proposed glossary entries
- **B0:** the regression baseline made from main before any hardening change.
- **Regression lock:** the test that compares every locked output with the stored baseline within its lock tolerance.
- **Runtime budget:** the seconds of the suite limit given to one test file.
