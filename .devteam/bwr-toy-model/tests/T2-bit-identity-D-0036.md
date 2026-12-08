---
id: T2-BIT-IDENTITY-D-0036
type: test-results
author_role: test-engineer
milestone: M4.13
version: 1
status: in-review
owner: team
inputs: [D-0036 (P2 step 2, T2), "SPEC-COMP-M4.13-CELLS v1.2 section 7", "SPEC-COMP-M4.12-FINAL 3 and 4", "final commit A 48d33fd", "toybwr/tests/data/bwr_toy_regression_baseline_2.0.0-dev.2 (bd7a810)"]
visible_to: [team-lead, release-manager, qa-reviewer, test-engineer, engineer]
---

# T2: the final baseline `_2.0.0` is bit-identical to `_2.0.0-dev.2`

**Result.** All 218 arrays of the regenerated `_2.0.0.npz` are byte-identical to `_2.0.0-dev.2.npz`. I made the comparison before I switched the new files in. T2 is commit `dbafa5964614b95a5d227829987c99d0d2407fb8` on toybwr-hardening. Its parent is 48d33fd, and it is not tagged or pushed.

## How I made the baseline

- **Export.** A `git archive` of 48d33fd into the scratchpad. Its `MODEL_VERSION` is 2.0.0, and its identifier is `bwr-toy-2.0.0+data.4b40e548443b`.
- **Generator.** `tests/make_bwr_regression_baseline.py --repo <export> --out <scratch> --commit 48d33fdcf45ebe4afb1c9aea9de1182836ee55c3 --decision "#16 ... with #12 (1) ... and #18 to #20 ..."`. It wrote 218 arrays, 14 cases and 3 CLI runs.

## What I compared

**Arrays.** The array names are the same set in both files. Each array has the same dtype, the same shape and the same bytes (`tobytes()`). Result: 218 of 218 equal, and none differ.

**Metadata.** Both files have the same fields. Only these fields differ:
- `commit`
- `date_utc`
- `decision`
- `identifier`
- `model_version`

All five are in the pin test's `MAY_DIFFER`. The other fields are equal, including `cli`, `cases`, `seeds`, `data_files` and the environment.

## Test runs

The runs used a clean export of `dbafa59`, with no `BWR_*` set.

| Run | Result |
|---|---|
| `python -m pytest -q tests` (full suite; includes the model suite in its own process) | 228 passed, 1 skipped |
| `python -m pytest -q toybwr/tests` (model only) | 406 passed, 8 skipped |
| Lock, model-side reader (`toybwr/tests/test_regression.py`) | 18 passed, 2 skipped |
| Lock, GA-side reader (`tests/test_bwr_toy_regression.py`) | 19 passed |
| `tests/test_bwr_toy.py` (TB, unchanged) | 15 passed |
| `toybwr/tests/test_final_baseline_metadata.py` | 7 passed |

Both lock readers now select `_2.0.0`. At 48d33fd, `test_regression.py` failed 12 tests. At T2 all of them pass.

## Pin test change

The file is `toybwr/tests/test_final_baseline_metadata.py`. Three things changed:
- `STEP` is now `2.0.0-dev.2`. It was `2.0.0-dev.1`.
- `COMMIT_A` is now 48d33fd. It was 7975a4e.
- The decision must also cite "#18 to #20".

The docstrings say the same.
