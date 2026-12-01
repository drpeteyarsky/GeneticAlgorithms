---
id: TEST-RES-M3.5-BIT-IDENTITY
type: test-results
author_role: engineer
milestone: M3
version: 1
status: in-review
owner: team
inputs: [SPEC-TECH-001 v4, SPEC-BEH-001 v4, PLAN-TASKS-001 v2, B0 (build/prototypes/regression/), build/prototypes/split/]
visible_to: [team-lead, test-engineer, engineer, qa-reviewer]
---

# Bit-identity of the split (T-M3.5-4)

**Result: every B0 case is bit-identical through both names and from both data folders, and both command lines print the B0 text byte for byte.** No finding is needed for this task.

## What I compared

- **B0:** `build/prototypes/regression/bwr_toy_regression_baseline_v0.npz` and `.json` (T-M3.1-3; 200 arrays, 3 CLI texts), made from commit `2de313f9fd1e`.
- **Split:** this folder, a `git archive` export of the same commit with the package split of SPEC-TECH-001 v4 section 9 applied (`split.patch`).
- **Machine:** Linux x86_64, Python 3.13.18, numpy 2.5.3, one BLAS thread (the same as B0).
- **Script:** `run_bit_identity.py` in this folder. It builds the cases with B0's own generator function (`make_bwr_regression_baseline.compute_cases`), so the cases are made the same way as B0. Each route runs in its own fresh Python process.

"Bit-identical" here means two things, and both must hold for every array: `np.array_equal` (with NaN equal to NaN, since the `solve_core` maps hold NaN outside the fuel), and the same dtype, shape and raw bytes. The byte test is the stricter one: it also tells -0.0 from 0.0.

## The four routes

| Route | Names used | Data files | `ssga` |
|---|---|---|---|
| 1 | `ssga.bwr_toy` (`ToyBWR`, `solve_core`, `BWR_PROBLEMS`) | `ssga/data/` | imported |
| 2 | `ssga.bwr_toy` | `toybwr/data/` | imported |
| 3 | `toybwr` | `toybwr/data/` | blocked (an import raises) |
| 4 | `toybwr` | `ssga/data/`, read as plain files | blocked |

On route 1 the problem triples come from `ssga.bwr_toy.BWR_PROBLEMS`, the GA glue. On routes 2 to 4 they come from the result keys that SPEC-TECH-001 9.11 names: BWR-cost is (`shortfall`, `cost`, `cv`) and BWR-margin is (`shortfall`, `pbpr`, `cv`) of `evaluate_patterns(decode(X))`. That is because the shared model behind `BWR_PROBLEMS` is built from `ssga/data/` only, and `toybwr` has no problems.

**Objective scalars.** Spec v4 does not move the objective scalars into `toybwr` (2.3, 9.11). Routes 3 and 4 still show that the key mapping, computed from `toybwr` alone, equals the GA glue's triples in B0 bit for bit on all 21 B0 key vectors of both problems. `tests/test_bwr_toy_adapter.py::test_objectives_equal_result_keys_bit_for_bit` checks the same thing in the suite.

## Command lines

I ran `python -m ssga.bwr_toy` and `python -m toybwr` with `--random 5 --seed 0` and with `--data` pointing at each of the three files in each folder, with no `--data`, and with a missing data file. For each case I compared standard output bytes between the two commands and with the B0 text, and I compared the exit codes and the `model:`/`error:` lines on standard error.

`--version`, `--reference` and the `model:` line are 1.0.0 items (SPEC-TECH-001 3.6, 5.2). They arrive at M4.3 and M4.4 and are not in this prototype, so neither command prints a `model:` line yet. The usage text differs between the two commands, as 9.7 allows.

## Script output

```
python 3.13.18, numpy 2.5.3, BLAS threads 1, split export <split>
B0: <prototypes>/regression/bwr_toy_regression_baseline_v0.npz / .json

# Every B0 case through both names and both data folders
ssga-names/ssga-data: ROUTE_OK ssga ssga 200 ga_modules=ssga,ssga.algorithms,ssga.bwr_toy,ssga.metrics,ssga.operators,ssga.problems ToyBWR_module=toybwr.model
  arrays compared: 200 of B0's 200; missing []; extra []
  not np.array_equal: 0 []
  not byte-equal: 0 []
ssga-names/toybwr-data: ROUTE_OK ssga toybwr 200 ga_modules=ssga,ssga.algorithms,ssga.bwr_toy,ssga.metrics,ssga.operators,ssga.problems ToyBWR_module=toybwr.model
  arrays compared: 200 of B0's 200; missing []; extra []
  not np.array_equal: 0 []
  not byte-equal: 0 []
toybwr-names/toybwr-data: ROUTE_OK toybwr toybwr 200 ga_modules=none ToyBWR_module=toybwr.model
  arrays compared: 200 of B0's 200; missing []; extra []
  not np.array_equal: 0 []
  not byte-equal: 0 []
toybwr-names/ssga-data: ROUTE_OK toybwr ssga 200 ga_modules=none ToyBWR_module=toybwr.model
  arrays compared: 200 of B0's 200; missing []; extra []
  not np.array_equal: 0 []
  not byte-equal: 0 []

# Command lines (SPEC-TECH-001 9.7)
ssga/data/bwr_toy_data.json: exit 0/0; stdout identical True (449 bytes); equal to B0 True; model:/error: lines equal True []
ssga/data/bwr_toy_data_560.json: exit 0/0; stdout identical True (449 bytes); equal to B0 True; model:/error: lines equal True []
ssga/data/bwr_toy_data_764.json: exit 0/0; stdout identical True (449 bytes); equal to B0 True; model:/error: lines equal True []
toybwr/data/bwr_toy_data.json: exit 0/0; stdout identical True (449 bytes); equal to B0 True; model:/error: lines equal True []
toybwr/data/bwr_toy_data_560.json: exit 0/0; stdout identical True (449 bytes); equal to B0 True; model:/error: lines equal True []
toybwr/data/bwr_toy_data_764.json: exit 0/0; stdout identical True (449 bytes); equal to B0 True; model:/error: lines equal True []
no --data: exit 0/0; stdout identical True (449 bytes); equal to B0 True; model:/error: lines equal True []
missing --data file: exit 2/2; stdout identical True (0 bytes); equal to B0 n/a; model:/error: lines equal True ["error: FileNotFoundError: [Errno 2] No such file or directory: '<split>/no_such_dir/missing.json'"]

RESULT: routes PASS; command lines PASS
```

`<split>` is `build/prototypes/split/`; `<prototypes>` is `build/prototypes/`.

## Also checked

- The GA-side lock `build/prototypes/regression/test_bwr_toy_regression.py` on this split, with `BWR_REGRESSION_REPO` pointed here, gives 19 passed. Its data-hash check covers both `ssga/data/` and `toybwr/data/` (see `callers-check.md`).
- The model-side reader `toybwr/tests/test_regression.py` demands bit-identity, not the 7.4 tolerances. It passes on every result and `solve_core` case and on the three CLI texts. It skips the two problem cases by name, because they are GA glue (7.3).
- `toybwr/model.py` holds lines 34 to 611 of v0's `ssga/bwr_toy.py` without change. Under a new module docstring and import block, `diff <(sed -n 34,611p v0/ssga/bwr_toy.py) <(sed -n '/^DATA_PATH = /,$p' toybwr/model.py)` gives no output.

## How to reproduce

From any folder: `python build/prototypes/split/run_bit_identity.py`. It needs about one minute, sets one BLAS thread itself, and exits 0 when every check holds.
