---
id: TEST-RES-M4.10
type: test-results
author_role: test-engineer
milestone: M4.10
version: 1
status: in-review
owner: team
inputs: [D-0018, SPEC-COMP-M4.10-SPLIT, "SPEC-COMP-M4.1-LOCK (v1.1)", "SPEC-TECH-001 (v7.3: 6.9, 7.3, 9, 10)", TEST-PLAN-M4, F-0173, F-0274, REL-BRANCH-001, build/prototypes/split/, build/prototypes/cpga/, build/prototypes/batch/]
visible_to: [team-lead, liaison, architect, planner, engineer, test-engineer, qa-reviewer, writer, release-manager]
---

# Results M4.10: tests for the package split, bit-identity, callers and WT-s

## 1. Summary

- **Tests committed.** I committed the M4.10 tests as `d693b95acc377058ccb00fc54a8b2c8865ce1dc5` on `toybwr-hardening` (worktree `/home/user/ga-team`), on top of the Engineer's move commit `431eee6` (T-M4.10-5). I did not push. Only test files changed: 5 new, 5 edited (section 2).
- **T-M4.10-8 (bit-identity) passes.** All 200 B0 arrays are bit-identical on all four routes (both names, both data folders). Both command lines print the B0 text byte for byte.
- **T-M4.10-9 (callers) passes.** 35 of 35 checks, the same set as T-M3.5-5, including the CPGA branch's code from `build/prototypes/cpga/` (commit `8f657667efee`).
- **T-M4.10-10 (WT-s) passes.** `python -m pytest tests` on one core: **142 passed, 8 skipped in 24.9 s** wall time (limit 300 s, target 180 s). `python -m pytest toybwr/tests` alone: **88 passed, 10 skipped in 6.3 s**.
- **F-0260 stays closed.** `tests/test_cpga.py` is unchanged from the B0 commit and passes (12 of 12) in 5.2 s, inside its 10 s budget.
- **F-0274 is fixed** in the test commit (one BLAS thread pinned in `toybwr/tests/conftest.py`). **F-0173** items 1 to 5 are fixed and each fix names its item.
- **New finding F-0275:** SPEC-TECH-001 6.4 and CALC-001 were not in my inputs, so `test_physics.py` uses analytic and dense-solver references, not the V-01 to V-15 expected values.

## 2. What the test commit holds (T-M4.10-6, -7, -16)

**Terms.** *Bit-identical:* same dtype, shape and raw bytes. *B-8.2 ceiling:* the largest change of any output that SPEC-TECH-001 7.4 allows (k-type 1e-5, powers 1e-4, exposures and `rod_x` 1e-3, cycle length 0.1 EFPD, violations 1e-4, counts and costs identical).

| File | Status | What it checks | Traces to |
|---|---|---|---|
| `toybwr/tests/conftest.py` | edited | Pins one BLAS thread (variables and the loaded OpenBLAS), shows it in the report header | F-0274; 10.1 |
| `toybwr/tests/test_physics.py` | new | Two-mode k-inf closed form; albedo limits; reflective core gives k-inf; k-eff and power against dense eigen-solves; leakage trends; quarter core equals the mirrored full core; normalization and batching; Chebyshev equals plain power method; dominance ratio; fast V-13 subset of the adversarial set | B-8.0 fast subset, TP-36 (see F-0275) |
| `toybwr/tests/test_cycle.py` | new | Decode shapes (P = 1, 21, 75; three cores); encode round trip; key and shape list; depletion, `n_lim`, thermal limit, SDM, `cv`, shortfall relations; critical search holds k_crit; rods off; octant-symmetric rods; `evaluate_loading` equals `evaluate_patterns`; no fresh mask means no cost; permuted batch; determinism; A-B-A; 1D input and diagnostic keys from 1.0.0 | TP-02, TP-06 to TP-11, TP-14, TP-15, TP-24, TP-35, TP-39, TP-43 |
| `toybwr/tests/test_data_files.py` | new | Every fuel type has a label in every shipped file (labels part); labels agree; each file loads at its size; `core_data_path` from M4.3 | 3.5, 3.10, TP-06, TP-24, TP-25 |
| `toybwr/tests/test_cli.py` | new | B0 table per core; no `--data`; `--keys` equals `--random`; eight bad inputs give one `error:` line and exit 2; unknown option; `python -m toybwr` entry point; `--version`/`--reference` from M4.4 | TP-20 to TP-23, TP-39 |
| `toybwr/tests/test_batch_dependence.py` | new | 240 core, stored seeds and first stored batch, as built and reversed, against each seed alone, within the B-8.2 ceiling for every result key | 6.9 item 6, decision #16, TP-13 |
| `toybwr/tests/test_isolation.py` | edited | F-0173 items 1 and 5; plus the TP-03 import scan and the TP-43 GA-word scan | 9.8, 9.11, TP-03, TP-43 |
| `toybwr/tests/test_regression.py` | edited | Docstring brought to M4.10; failure message names the BLAS thread setting | 7.3, F-0274 |
| `tests/test_bwr_toy_adapter.py` | edited | F-0173 items 1 to 4 (section 3) | 9.4, 9.7, 10.2 |
| `tests/test_bwr_toy_data_copies.py` | edited | F-0173 item 1 | 9.2 |

Each model-side file imports only `toybwr` from this repository, plus the standard library, `numpy`, `scipy` and `pytest`; the new TP-03 scan enforces this. `python -m pytest toybwr/tests` passes with `ssga` blocked, and also on a copy of `toybwr/` alone (87 passed, 11 skipped; the extra skip is the "GA package next to toybwr" precondition).

`test_batch_dependence.py` takes 0.78 s on one core (fixture 0.77 s, the asserts under 0.01 s), under the one-second bound of 6.9 item 6. Every seed passes the B-8.2 ceiling on every key in both orders.

Not in my assignment and not written: `test_errors.py` and `test_version.py` (budgeted for M4.10 in SPEC-COMP-M4.1-LOCK 4.1, but their content is 1.0.0 work of M4.3 and M4.4).

## 3. F-0173: one test per item

| Item | Test | Now |
|---|---|---|
| 1. Unconditional skips | `tests/test_bwr_toy_adapter.py::test_cli_new_options`, `toybwr/tests/test_isolation.py::test_command_line_version_imports_no_ga_module`, `tests/test_bwr_toy_data_copies.py::test_released_hashes` | Each runs its check when the item exists (`--help` lists the option; `toybwr` has `RELEASED_DATA_SHA256` and `data_sha256`), and skips naming M4.4 until then |
| 2. One exception type | `tests/test_bwr_toy_adapter.py::test_cli_wrong_keys_value_error` | A 3-column `--keys` file: same `error: ValueError: …` line, no output, exit 2 through both commands. Passes |
| 3. Narrow `model` check | `tests/test_bwr_toy_adapter.py::test_row_ga_glue_only_in_adapter[model]` | Also asserts `toybwr.model.__name__ == "toybwr.model"`, no attribute `model`, no module-level `ToyBWR` in `toybwr` or `toybwr.model`. Passes |
| 4. Silent B0 comparison | `_b0_cli()` now asserts the file exists; `tests/test_bwr_toy_adapter.py::test_b0_cli_fails_when_baseline_missing` proves it | Passes |
| 5. Wrong citation | Comment above `FRESH_SCRIPT` in `toybwr/tests/test_isolation.py` cites SPEC-TECH-001 9.3 item 3 | Done |

## 4. Results (C11)

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| T-M4.10-6 model-side tests | Pass | `python -m pytest toybwr/tests` at `d693b95`: 88 passed, 10 skipped (every skip names a 1.0.0 item and its milestone, or the GA problem triples of 7.3) | F-0274 (fixed), F-0275 |
| T-M4.10-7 GA-side tests | Pass | `test_bwr_toy_adapter.py` 60 passed, 7 skipped; `test_bwr_toy_data_copies.py` 5 passed, 1 skipped; `test_toybwr_suite.py` 1 passed | — |
| T-M4.10-16 batch dependence | Pass | 3 passed in 0.80 s; one core 0.78 s | — |
| T-M4.10-8 bit-identity | Pass | `run_bit_identity.py` (from `build/prototypes/split/`, unchanged) on a `git archive` export of `d693b95`, B0 taken from the branch's `toybwr/tests/data/`: four routes, 200 of 200 arrays byte-equal and `np.array_equal` on each; 7 command-line cases byte-identical between the commands and equal to B0, missing file gives the same `error:` line and exit 2. Log: `_runs/D-0018-te/logs/bit-identity.log` | — |
| T-M4.10-9 callers | Pass | `run_callers_check.py` (unchanged) on the same export, with the v0 export made by `git archive 2de313f`, the lock and generator taken from the branch, and `build/prototypes/cpga/` read in place (no file there changed): 35 of 35. Log: `_runs/D-0018-te/logs/callers-check.log` | — |
| T-M4.10-10 WT-s, full suite | Pass | `taskset -c 0`, one BLAS thread, `python -m pytest tests` at `d693b95`: 142 passed, 8 skipped, 24.94 s wall (pytest 24.56 s). Log: `logs/wt-s-full-suite.log` | — |
| T-M4.10-10 WT-s, model suite alone | Pass | `python -m pytest toybwr/tests`, same settings: 88 passed, 10 skipped, 6.26 s. Log: `logs/wt-s-model-suite.log` | — |
| F-0260 stays closed | Pass | `git diff 2de313f HEAD -- tests/test_bwr_toy.py tests/test_reference_ga.py tests/test_ssga.py tests/test_cpga.py` is empty; `test_cpga.py` 12 passed in 5.22 s (budget 10 s); the other three 45 passed in 6.39 s (budget 15 s) | — |
| Lock artefacts untouched | Pass | `git diff ed029b8 HEAD -- toybwr/tests/data tests/make_bwr_regression_baseline.py tests/make_bwr_adversarial_set.py tests/test_bwr_toy_regression.py` is empty; the lock passes 19 of 19 | — |

## 5. WT-s conditions and load

- Machine: 4 cores (`nproc`), Linux, Python 3.13.18, numpy 2.5.3, scipy 1.18.1, pytest 9.1.1.
- Run pinned to core 0 with `taskset -c 0`; `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS` = 1.
- **Load before:** I waited 90 s after my last run. Load average (1, 5, 15 min) 0.15, 0.29, 0.17 at 00:11:33 UTC; 1 running task. The busiest process was the agent host at 3% CPU.
- **During** (sampled every 10 s): 0.15, 0.28, 0.39 (1-minute average), rising only with the suite itself.
- **After:** 0.44, 0.35, 0.20 at 00:11:58 UTC.
- No other test, notebook or timing run was running. An earlier run, started 10 s after the callers check (1-minute load average 0.85, residue of that check), gave 142 passed, 8 skipped in 26.4 s; I report the clean run.

Per-file times on one core: the model suite through `test_toybwr_suite.py` 6.45 s (budget 120 s); adapter 5.36 s (10 s); lock 2.28 s (10 s); data copies 0.30 s (2 s); `test_cpga.py` 5.22 s (10 s); the other three existing files 6.39 s (15 s). Every file is inside its budget.

## 6. Proposed glossary entries

- **BLAS thread pin:** limiting the linear-algebra library to one thread so that results repeat bit for bit against a baseline made the same way.
- **B-8.2 ceiling:** the largest change of an output that the behaviour spec allows between two evaluations of the same loading.
