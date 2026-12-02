---
id: TEST-RES-D-0022
type: test-results
author_role: test-engineer
milestone: M4
version: 1
status: in-review
owner: team
inputs: [TEST-PLAN-D-0022, TEST-NOTES-D-0022, CALC-006 v4.2, CALC-009 v1, F-0287, F-0296, F-0299]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, release-manager, liaison, writer]
---

# Results D-0022

I ran the tests of `tests/test-plan-D-0022.md` on the team branch `toybwr-hardening`. Every run used a `git archive` export of the named commit, so other roles' uncommitted files played no part. Environment: Linux x86_64, Python 3.13.18, numpy 2.5.3, scipy 1.18.1, one BLAS thread.

**Commits on the branch during this dispatch:**

| Commit | Author role | What |
|---|---|---|
| `d20c92d` | Test Engineer | F-0296 item 4: the GA-side metadata test gains the identifier-only case; `test_lock_cites_no_v5` reads the generator |
| `7ec93ef` | Engineer | commit A: hot worth 0.22, `MODEL_VERSION` `2.0.0-dev.1` |
| `74505f6` | Test Engineer | commit B: step baseline `_2.0.0-dev.1` (`.npz`, `.json`) and `toybwr/tests/test_step_baseline_metadata.py` |
| `4f054d3` | Engineer | docstrings only (`toybwr/model.py`) |
| `c0402b6` | Test Engineer | `test_physics.py`: the known exception's warm-start bound is the value measured on the version under test (2.2234e-4 from MAJOR 2) |

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| T1 Prototype: TB and TR on 0.22 | **Pass** | Export of `b1f1c6f` with only the hot worth changed in the six data files (identical to commit A's data): 33 passed; the TB and TR files are byte-identical to the branch. T-M4.5-4 (proceed) recorded. `tests/notes-D-0022-prototypes.md` section 1 | — |
| T2 Step baseline from commit A | **Pass** | Unchanged generator on an export of `7ec93ef`, `--commit 7ec93ef…`, `--decision` citing #3 with #16. 218 arrays, 14 cases, 3 CLI runs. Identifier `bwr-toy-2.0.0-dev.1+data.4b40e548443b`. A second run gave the same arrays. B0 files byte-identical to `b1f1c6f`. Committed as `74505f6` | — |
| T3 Baseline-metadata test | **Pass** | `toybwr/tests/test_step_baseline_metadata.py`: 8 passed at `74505f6` and at `c0402b6` | — |
| T4 Lock readers on `_2.0.0-dev.1` (separate processes) | **Fail** (GA side) | Model side `toybwr/tests/test_regression.py`: 18 passed, 2 skipped. GA side `tests/test_bwr_toy_regression.py`: 9 failed, 10 passed. Every failure is `KeyError: 'n_solve_unconverged'`: the reader has no lock tolerance for the two diagnostic keys that the generator now stores | F-0299 item 2.1 |
| T5 Full suites at the branch head `c0402b6` | **Fail** | `toybwr/tests`: 6 failed, 379 passed, 7 skipped (`test_cli.py` ×4 pin the B0 CLI text; `test_physics.py` c764 ×2 V-13). `tests`: 17 failed, 178 passed, 1 skipped (`test_cli_equivalence` ×7 pin the B0 text; lock ×9; `test_toybwr_suite` fails because of the model-side failures). TB and TR: 33 passed | F-0299 items 1 and 2 |
| T6 Diagnostics on the B0 cases at `2.0.0-dev.1` | **Pass** | From the step baseline: `n_solve_unconverged` sum 0 in each of the 9 result cases (149 loadings); `search_converged` all True (168 entries for each 21-loading 240 case, 88 for 560 and 764, 8 for `c240_fresh_given`) | — |
| T7 V-13 (b) at `2.0.0-dev.1` | **Measured; fails on 764** | CALC-006 v4.2 at `74505f6`: 131 of 136 checks pass. Known exception (764, set 330, hot rodded): **warm 2.2234e-4** (was 1.0296e-4 on 1.0.0), **flat 1.4665e-4** (above 1.008e-4). Worst other solve: **set 333, 1.9158e-4** GA path (warm), 1.9026e-4 flat; 5 other maps fail flat and 13 other GA-path solves fail warm. k-eff within 1e-6 everywhere; `n_solve_unconverged` 0 | F-0299 item 1 |
| T8 Fast V-13 tests at `2.0.0-dev.1` | **Fail** (c764) | With the warm bound 2.2234e-4 (`c0402b6`) the warm-start failures are gone. The known exception's flat start, 1.4665e-4, still fails both tests. The 240 and 560 cases pass. On 1.0.0 (`b1f1c6f` export with this test file) all 6 pass | F-0299 items 1 and 2.3 |
| T9 CALC-009 independent check | **Pass** | `tests/calc009_recount.py`, run on exports of `b1f1c6f` and `74505f6`. (a) Reference-loading table, all 3 cores, all 78 rows (scalars, keff and rod_x per state): every one of 234 printed values equals mine at its printed precision. (b) Sample of differences, recomputed from the two committed baselines: `c240_base`, `c560_base`, `c764_base`, `c240_rods_off`, `c240_mode_sequence`: largest and median |change| of `L_efpd`, `pbpr`, `cv`, `sdm`, and the feasibility and 620 EFPD crossings all equal CALC-009's item 3 table. (c) Counts at `evaluate_patterns` 240 / P = 75: solves, row solves, iterations and row iterations at all 6 call sites, on both versions, **equal** to CALC-009 (method below) | — |
| T10 Final-baseline prototype (P1) | **Pass** | Every one of 218 arrays equal in dtype, shape and bytes; only metadata differs (`identifier`, `model_version`, `commit`, `decision`, `date_utc`). T-M4.12-4 (proceed) recorded. `tests/notes-D-0022-prototypes.md` section 2 | F-0299 item 3.1 (spec wording) |
| T11 UC-001 snippets | **Pass** | All 11 blocks ran in one session on an export of `74505f6`; every "You should see" held; block 7 through `ssga.bwr_toy`. T-M4.8-4 (proceed) recorded. `tests/notes-D-0022-prototypes.md` section 3 | — |
| T12 F-0296 item 4 | **Pass** | `d20c92d`: `test_lock_metadata_check_names_both` now has 9 cases, the same as the model side; `test_lock_cites_no_v5` reads the generator. 10 passed. Mutation (appending "SPEC-TECH-001 v5" to the generator in an export) fails the test as it should | F-0296 item 4 (ready for QA) |

## CALC-009 recount method (T9)

I wrote the counter myself, so it shares no code with CALC-009's recorder:

- **Call site:** pass-through wrappers on the instance's `haling_shape`, `state_solve` and `critical_search` set a label while they run. Calls to `state_solve` alternate main, predictor, main, ..., following the loop of `_cycle`. A seam call with no label is a cold stuck-rod solve.
- **Iterations:** each recorded seam call is replayed through `_SOLVERS["cheb-v0"]` with a bisection on `max_iter`. The count is the smallest cap that gives the same `(k, phi)` bytes. `cheb-v0` runs one first step and then blocks of 4, testing convergence after each block, so a call with `it` iterations needs a cap of `it − 3`. The script asserts that the cap is 2 mod 4 for every call, and adds 3.
- The wrappers change nothing: every result key is equal with and without them.

Counts (solves / row solves / iterations / row iterations), 1.0.0 → `2.0.0-dev.1`, all equal to CALC-009:

| Site | 1.0.0 | `2.0.0-dev.1` |
|---|---|---|
| haling | 60 / 4500 / 1244 / 93300 | 60 / 4500 / 1244 / 93300 |
| aro | 8 / 600 / 312 / 23400 | 8 / 600 / 308 / 23100 |
| search | 37 / 1508 / 1437 / 66388 | 38 / 1470 / 1514 / 67998 |
| pred_aro | 7 / 525 / 275 / 20625 | 7 / 525 / 271 / 20325 |
| pred_search | 31 / 1188 / 1203 / 53076 | 31 / 1168 / 1279 / 56264 |
| cold | 2 / 150 / 102 / 7650 | 2 / 150 / 102 / 7650 |

Note: CALC-009 ran on commit A (`7ec93ef`). Commit B adds only test files, so its model and data are the same; my `2.0.0-dev.1` side ran on B.

## CALC-006 v4.2 (D-0022 item 3, F-0296 item 1)

`build/calcs/CALC-006-diffusion-verification.ipynb`, run end to end at `74505f6`. The F-0296 item 1 text fixes are in:
- the Assumptions cell no longer says V-13 (b) is "not in this version";
- `V13B_LINE` names v4.2;
- the title and inputs cite SPEC-TECH-001 v7.6 6.4 and 6.6 for the known-exception rule;
- the Results table prints each check's bound (5 significant figures) instead of `0.0e+00` for the known-exception checks.

The Liaison asked me to note that SPEC-TECH-001 is now v7.7 and VERIF v1.2. I was not given those versions, so the notebook cites v7.6, the version in my inputs.

## Regression tests for findings assigned to me

- F-0296 item 4: `tests/test_bwr_toy_adapter.py::test_lock_metadata_check_names_both` (identifier-only case) and `::test_lock_cites_no_v5` (generator), commit `d20c92d`.
- F-0296 item 1 is a notebook text fix; its check is the v4.2 run itself.

## Proposed glossary entries

- **Step baseline:** the regression baseline generated from one number-moving step, named by its model version (`_2.0.0-dev.1`).
- **Workspace export:** a `git archive` copy of a branch commit, unpacked outside the repository, used for runs that must not touch the repository.
