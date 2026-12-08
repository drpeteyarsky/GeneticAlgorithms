---
id: TEST-RES-D-0021
type: test-results
author_role: test-engineer
milestone: M4
version: 1
status: in-review
owner: team
inputs: [D-0021, REL-BRANCH-001, QA-REVIEW-M4.3-M4.4, F-0287, F-0289, F-0291, F-0288, F-0294, "CALC-006 v4", "SPEC-TECH-001 v7.5 (6.1, 6.4, 6.6, 10.1)", "SPEC-COMP-M4.2-VERIF v1.1 (2, 5, 6.3)", "toybwr-hardening commits aabce6a (Engineer, F-0289) and b1f1c6f (the candidate I ran)"]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, writer, release-manager]
---

# Results D-0021: the F-0289 tests, the provisional F-0287 bound, and the full suite at the 1.0.0 candidate

## 1. Where I ran

- Branch `toybwr-hardening`, worktree `/home/user/ga-team`. **Candidate: `b1f1c6fd047d`** (HEAD when I ran the full suite): the Engineer's F-0289 commit `aabce6a` plus my four test-only commits below.
- Python 3.13.18, numpy 2.5.3, scipy 1.18.1, pytest 9.1.1; Linux, 4 logical processors, shared machine. `PYTHONDONTWRITEBYTECODE=1`, `-p no:cacheprovider`. The model's `conftest.py` pins one BLAS thread itself.
- Mutation checks and the doc examples ran on `git archive` exports in my scratch folder. I changed no git state other than my commits. I pushed nothing.

**Terms.**
- *Mutation check:* a deliberate small change to the code in a scratch copy, to see whether a test notices it (QA-REVIEW-M4.3-M4.4).
- *Per-row cap rule:* a row of a batched solve counts as "at its cap" only if the loop ended at the cap **and** that row's own last flux change was not below the stop tolerance (SPEC-COMP-M4.4-STAMP 4.4).
- *`rows=` mapping:* the private keyword by which a solve on a subset of an evaluation's loadings tells the seam which loadings those rows are, so a capped row is counted against the right loading.

## 2. My commits (test-only)

| Commit | What |
|---|---|
| `3ff36c1` | F-0289 item 1: `test_cap_rule_is_per_row`, `test_cap_count_uses_rows_mapping`, `test_cap_count_of_a_search_solve_goes_to_its_loading` in `toybwr/tests/test_cycle.py` |
| `d7fe51f` | F-0289 item 2, GA-side reader: `test_lock_metadata_check_names_both` (8 cases) in `tests/test_bwr_toy_adapter.py` |
| `b0fde01` | F-0289 item 2, model-side reader: `test_metadata_check_names_both` (9 cases) in `toybwr/tests/test_version.py` |
| `b1f1c6f` | F-0287 option 1, PROVISIONAL: `test_v13b_seam_fast_subset` judges the known exception's warm-started solves at the measured 1.0296e-4 |

Note on `d7fe51f`: its message says the model-side cases "went in with beb47bb". The Engineer replaced `beb47bb` by `aabce6a` without them, so they went in with `b0fde01` instead. The content is unchanged; only that sentence of the message is out of date.

The Engineer's key fix (F-0289 item 2, second part) is in `aabce6a`: `test_running_version_selects_a_baseline_with_matching_metadata` reads `meta["identifier"]`. My failing-case tests ran after it.

## 3. Test plan (C11)

| Test | Traces to | Kind | Steps / file | Expected |
|---|---|---|---|---|
| T21-1 per-row cap rule | STAMP 4.4 (first rule); F-0289 item 1 | auto | `test_cycle.py::test_cap_rule_is_per_row` | `cheb-v0` at cap 5 on a converged warm row + a flat row gives `at_cap` `[False, True]`; the converged row alone `[False]`; both flat `[True, True]` |
| T21-2 `rows=` mapping, unit | STAMP 4.1, 4.4 (second rule); F-0289 item 1 | auto | `test_cycle.py::test_cap_count_uses_rows_mapping` | `_solve(..., rows=[5, 2])` with `_cap_count` of length 8 adds 1 at index 2 only; no `rows` adds at index 1; `_cap_count` None counts nothing |
| T21-3 `rows=` mapping, through an evaluation | STAMP 4.3, 4.4; F-0289 item 1 | auto | `test_cycle.py::test_cap_count_of_a_search_solve_goes_to_its_loading` | with an entry that reports every row of a subset call at its cap, `n_solve_unconverged` per loading equals the number of subset calls that name it; at least one subset is not 0..k-1 |
| T21-4 metadata check, model side | SPEC-TECH-001 7.6; STAMP 7.1; F-0289 item 2 | auto | `test_version.py::test_metadata_check_names_both` (9 cases) | None for matching metadata (`identifier` or bare `model_version`); otherwise a message naming both the baseline's value and the running one |
| T21-5 metadata check, GA side | 7.6; STAMP 7.1, 7.2; F-0289 item 2 | auto | `test_bwr_toy_adapter.py::test_lock_metadata_check_names_both` (8 cases) | as T21-4 |
| T21-6 V-13 (b) with the provisional bound | 6.4 V-13; VERIF 5 assertion 2; F-0287 option 1 | auto | `test_physics.py::test_v13b_seam_fast_subset` | warm-started known exception ≤ 1.02965e-4 (1.0296e-4 plus half a unit of the last digit); flat-started known exception ≤ 1.008e-4; every other solve ≤ 1e-4 |
| T21-7 full suite at the candidate | STAMP 9 item 1; D-0021 item 3 | auto | `python -m pytest toybwr/tests`; `python -m pytest tests` | everything passes; no skip names M4.3 or M4.4 |
| T21-8 fast physics set | 6.1, 10.1; VERIF 2, 5; T-M4.2-7 | auto | `python -m pytest toybwr/tests/test_physics.py` | V-01 to V-09 at m ≤ 4, V-11, fast V-13 (a) and (b), V-14 (a) pass with `ssga` blocked, within the file's 45 s budget |
| T21-9 one-dimensional input | 4.3 (F-0022 A); B-1.10, B-12.11 | auto | `test_cycle.py::test_one_dimensional_input_is_a_batch_of_one` | runs (no skip) and passes |
| T21-10 mutation checks | F-0289 item 1 and 2 (QA's evidence) | manual | section 5 | each mutation fails at least one new test |

## 4. Results (C11)

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| T21-1 | Pass | 4.1 | F-0289 item 1 |
| T21-2 | Pass | 4.1 | F-0289 item 1 |
| T21-3 | Pass | 4.1 | F-0289 item 1 |
| T21-4 | Pass (9 of 9) | 4.1 | F-0289 item 2 |
| T21-5 | Pass (8 of 8) | 4.1 | F-0289 item 2 |
| T21-6 | Pass on all three cores | 4.2 | F-0287 (PROVISIONAL) |
| T21-7 | **Pass**: `toybwr/tests` 382 passed, 2 skipped; `tests` 195 passed | 4.3 | none |
| T21-8 | Pass: 52 passed in 10.5 to 11.0 s | 4.4 | none |
| T21-9 | Pass (ran, not skipped) | 4.5 | none |
| T21-10 | Pass: every mutation is caught | 5 | none |

### 4.1 The F-0289 tests

On the worktree at `b1f1c6f`: `python -m pytest toybwr/tests/test_cycle.py toybwr/tests/test_version.py` gave `120 passed`; `python -m pytest tests/test_bwr_toy_adapter.py` gave `104 passed`.

### 4.2 V-13 (b) on the candidate

Before my change (at `aabce6a` and `500046e`) the c764 case failed on exactly one solve:

```
AssertionError: V-13 (b) failures on c764 (6.6: a finding with owner customer): [('warm c764 330 call 64', 'hot', np.float64(7.031877302665634e-10), 0.00010296100032070044)]
```

That is |Δφ| = 1.029610e-4, which is 1.0296e-4 at 5 significant figures, as CALC-006 v4 recorded. It is above 1.0296e-4 written as a bare number, so the test bound is 1.0296e-4 plus half a unit of its last digit, 1.02965e-4. That is the same rule the test already used for the flat record (1.008e-4 → 1.0085e-4). After `b1f1c6f`: `test_v13b_seam_fast_subset` passes on c240, c560 and c764. The flat-started known exception still meets 1.008e-4, and every other solve 1e-4.

**PROVISIONAL.** The bound rests on F-0287 option 1, and decision #17 is still pending. If the customer picks option 2, the test judges flat starts only. Then the warm-started solves of that map are recorded but not judged, and the 1.0296e-4 constant goes. If the customer picks option 3, the Team Lead re-plans.

### 4.3 The full suite at the candidate `b1f1c6fd047d`

| Command | Result | Time |
|---|---|---|
| `python -m pytest toybwr/tests` | `382 passed, 2 skipped` | 19.6 s |
| `python -m pytest tests` | `195 passed` | 47.0 s |

The two skips are `toybwr/tests/test_regression.py:218`, `problem_BWR-cost` and `problem_BWR-margin`: "the problem triples are GA glue (SPEC-TECH-001 7.3); the GA-side reader checks them". They are by design and name no milestone. **No skip names M4.3 or M4.4.** `tests/test_toybwr_suite.py` (which runs `toybwr/tests` in its own process) passes.

The worktree was clean apart from my then-uncommitted files when I started; HEAD was `b1f1c6fd047d` before and after the run. If more commits land before the tag, the suite must be rerun at the tagged commit.

### 4.4 T-M4.2-7: the fast physics set

`toybwr/tests/test_physics.py` holds V-01 to V-09 at m ≤ 4, V-11, the fast V-13 (a) and the fast seam V-13 (b) (with the seam identity tests), and V-14 (a). It runs under the model's `conftest.py`, which blocks `ssga` and every `ssga.*` import (SPEC-TECH-001 10.1 item 2), so it passes with `ssga` blocked. `python -m pytest toybwr/tests/test_physics.py` gives `52 passed in 10.53s` (11.00 s on an earlier run). That is within the 45 s budget of SPEC-COMP-M4.1-LOCK 4.2 (VERIF 2), so I dropped nothing from the fast V-13. The slowest test is `test_v13b_seam_fast_subset[c764]` at 1.95 s.

### 4.5 The one-dimensional `evaluate_loading` test (SPEC-TECH v7.6 4.3, the Architect's question)

The test is `toybwr/tests/test_cycle.py::test_one_dimensional_input_is_a_batch_of_one` (F-0022 A; B-1.10, B-12.11, TP-14). It calls `evaluate_loading` with one-dimensional `t` and `E0` (the reference loading) and asserts `r["L_efpd"].shape == (1,)`. The same test covers 1D `decode` and 1D `evaluate_patterns`. Its skip condition is `not hasattr(toybwr, "ToyBWRInputError")`. That condition is false at the candidate, so the test runs: `PASSED` with `-v` at `b1f1c6f`, and it is not among the two skips of 4.3.

## 5. Mutation checks (manual)

Each ran on its own `git archive` export of the branch with the new tests copied in. Steps: change one line, then run the named tests.

| Mutation (QA's, F-0289) | Change | Result |
|---|---|---|
| Ignore `rows` in `_solve` | `toybwr/model.py` line 494: `r = np.arange(len(at_cap))` | `toybwr/tests`: 3 failed. They are `test_cap_count_uses_rows_mapping`, `test_cap_count_of_a_search_solve_goes_to_its_loading`, and the then-known V-13 (b) c764 failure. QA saw the same suite pass with this change, apart from that known failure |
| Mark every row at the cap | `toybwr/model.py` line 305: `at_cap = np.ones(len(x), bool)` | `toybwr/tests`: 3 failed. They are `test_cap_rule_is_per_row`, `test_cap_count_uses_rows_mapping`, and the same known V-13 (b) failure |
| `_metadata_mismatch` always returns None, both readers | first line of the function body: `return None` | model side: 5 of 9 cases fail; GA side: 5 of 8 fail (each case that expects a message) |

## 6. How to repeat

1. `git -C /home/user/ga-team archive b1f1c6f | tar -x -C <empty folder>`, then `cd` into it.
2. `PYTHONDONTWRITEBYTECODE=1 python -m pytest toybwr/tests -p no:cacheprovider -q -rs`, then the same with `tests`.
3. For section 5, edit the named line in a second export and run `python -m pytest toybwr/tests` (or `-k metadata` on `toybwr/tests/test_version.py` and `tests/test_bwr_toy_adapter.py`).
