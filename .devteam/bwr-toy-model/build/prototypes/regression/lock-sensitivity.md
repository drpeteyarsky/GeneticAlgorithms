---
id: TEST-RES-M3.1-LOCK-SENSITIVITY
type: test-results
author_role: test-engineer
milestone: M3
version: 1
status: in-review
inputs: [SPEC-TECH-001 v3 (7.3, 7.4), SPEC-BEH-001 (B-5.6, B-5.7, B-8.2), PLAN-TASKS-001 v2 (T-M3.1-5), B0, build/prototypes/v0/]
visible_to: [team-lead, test-engineer, engineer, architect, qa-reviewer]
---

# Regression lock prototype: does it tell a change from noise? (T-M3.1-5)

**Result: yes.** With the SPEC-TECH-001 7.4 starting tolerances, the lock behaves as follows:

- it **passes** on v0;
- it **fails with the B-5.6 message** when one value in a workspace copy of a data file is changed;
- it **fails with B-5.7 messages** on a patched v0 copy whose GA-path solve tolerance is 1e-5 instead of 1e-6. The messages name the case (and so the core), the key, the loading, the largest difference and both numpy versions.

CALC-003 measured the noise from batch order, BLAS threads and the numpy minor version at 1e-12 or less. The smallest real change I tried moved outputs by 1e-7 to 1e-4. So the lock separates the two by about five orders of magnitude.

## Files

| File | What it is |
|---|---|
| `test_bwr_toy_regression.py` | The lock: the GA-side reader of SPEC-TECH-001 7.3, through `ssga.bwr_toy`. It lands at `tests/test_bwr_toy_regression.py` at M4.1. |
| `run_lock_sensitivity.py` | The driver for the four scenarios below. It makes copies in a temporary folder, never in the v0 export. |
| `make_bwr_regression_baseline.py` | The generator. The lock imports its case builder, so both evaluate the cases in the same way. |

## How the lock works

1. **Data hashes first (B-5.6).** The lock computes the canonical hash (SPEC-TECH-001 5.3) of the three files in `ssga/data/` and, once it exists, of `toybwr/data/`. It compares each with the baseline metadata.
   - On a mismatch, every test fails before any output is compared. The message is `<path> differs from the released data file used for the baseline; regenerate the baseline only with an approved MAJOR version change`.
2. **Inputs.** The decoded loadings, the `solve_core` k-inf maps and the 21 problem key vectors must equal the baseline's exactly.
3. **Outputs (B-5.7).** There is one test per case of SPEC-TECH-001 7.1 (14 cases). Each compares every key with its 7.4 tolerance. NaN matches only NaN.
   - A failure lists every key over tolerance, in the form: `case <case> (core <core>), key <key>, loading <i>: largest difference <d> exceeds the lock tolerance <t>; numpy <v> for the baseline, numpy <v> for this run`.
4. **Command-line text.** There is one test per core: `python -m ssga.bwr_toy --random 5 --seed 0 --data <file>` must print the same lines as the baseline. A failure shows the differing lines and both numpy versions.

To run it on another checkout, set the environment variables `BWR_REGRESSION_REPO` (the checkout) and `BWR_REGRESSION_BASELINE` (the baseline path without extension). At M4.1 the defaults point at the repository root and `toybwr/tests/data/bwr_toy_regression_baseline_v0`, so no variable is needed there.

## The four scenarios

I ran `python3 run_lock_sensitivity.py` (exit 0: every scenario behaved as expected). Machine: Linux x86_64, Python 3.13.18, numpy 2.5.3, 1 BLAS thread. The lock has 19 tests: data hashes, inputs, 14 cases and 3 command lines.

| Scenario | Change | Expected | Result |
|---|---|---|---|
| `v0` | none | pass | **19 passed** |
| `data-edit` | `ssga/data/bwr_toy_data.json`: fuel type A `"k0": 1.04` → `1.0401`, edited as text | B-5.6 | **1 failed, 18 errors**: every test stops at the data-hash check with the B-5.6 message |
| `tol-1e-5` | `ssga/bwr_toy.py`: all four GA-path `power_iteration` calls with `tol=1e-6` changed to `tol=1e-5` (`haling_shape`, `critical_search`, `state_solve`, the cold stuck-rod solve in `evaluate_loading`) | B-5.7 | **12 failed, 7 passed**: all 11 evaluation and problem cases fail, as does the 560-core command line |
| `tol-1e-5-state-only` | as above, but only the `state_solve` call (hot all-rods-out solve) | B-5.7 | **11 failed, 8 passed**: all 11 evaluation and problem cases fail |

The tests that pass in the two tolerance scenarios are the expected ones:

- the data-hash and inputs tests, since the data and the loadings are unchanged;
- the three `solve_core` cases, since `solve_core` uses its own tolerance of 1e-10, which was not patched;
- some command lines, since their printed digits did not change.

"The GA-path solve tolerance" is one number in SPEC-BEH-001 and PLAN-TASKS-001, but in v0 it appears at four call sites. I patched all four for the scenario the plan names. I added the one-site scenario to show that a narrower change is also caught.

### Message excerpts

`data-edit` (B-5.6). The path is the workspace copy:

```
.../lock-sensitivity/data-edit/ssga/data/bwr_toy_data.json differs from the released data file used for the baseline; regenerate the baseline only with an approved MAJOR version change
```

`tol-1e-5` (B-5.7):

```
case c240_base (core c240), key keff, loading 8: largest difference 1.958e-07 exceeds the lock tolerance 1e-07; numpy 2.5.3 for the baseline, numpy 2.5.3 for this run
case c240_base (core c240), key rpf_states, loading 16: largest difference 2.881e-05 exceeds the lock tolerance 1e-06; numpy 2.5.3 for the baseline, numpy 2.5.3 for this run
case c764_base (core c764), key rpf_states, loading 6: largest difference 8.130e-05 exceeds the lock tolerance 1e-06; numpy 2.5.3 for the baseline, numpy 2.5.3 for this run
case c240_fresh_given (core c240), key L_efpd, loading 0: largest difference 1.723e-03 exceeds the lock tolerance 0.001; numpy 2.5.3 for the baseline, numpy 2.5.3 for this run
CLI text for c560 (python -m ssga.bwr_toy --random 5 --seed 0 --data bwr_toy_data_560.json) differs; numpy 2.5.3 for the baseline, numpy 2.5.3 for this run:
line 1: baseline '      0   750.8       0.0       59    70.70   2.810   5.499  0.0131  1.810', this run '      0   750.8       0.0       59    70.70   2.810   5.498  0.0131  1.810'
```

### Size of the `tol-1e-5` change, per key (largest over all cases)

| Key | Largest difference | Lock tolerance (7.4) | B-8.2 ceiling |
|---|---|---|---|
| `keff` | 4.5e-7 | 1e-7 | 1e-5 |
| `keff_rod` | 5.6e-7 | 1e-7 | 1e-5 |
| `k_stuck`, `R`, `sdm` | 2.1e-7, 2.0e-7, 2.5e-7 | 1e-7 | 1e-5 |
| `rpf_states`, `rpf_max`, `pbpr` | 8.1e-5, 6.4e-5, 3.2e-5 | 1e-6 | 1e-4 |
| `rpf_boc`, `p_haling` | 1.5e-5, 9.2e-6 | 1e-6 | 1e-4 |
| `rod_x` | 2.1e-5 | 1e-5 | 1e-3 |
| `E_states`, `E_target` (GWd/t) | 1.4e-4, 8.8e-5 | 1e-5 | 1e-3 |
| `L_efpd` (EFPD) | 1.7e-3 | 1e-3 | 0.1 |
| `violations`, `cv` | 3.2e-5, 3.2e-5 | 1e-5 | 1e-4 |
| BWR-margin `s` (PBPR) | 7.8e-6 | 1e-6 | 1e-4 |

What I read from this:

1. **The lock sees a small real change on every scored output.** The noise floor (CALC-003) is at most about 2e-13 for powers and 1e-15 for k-eff. This change is about 1e8 times larger.
2. **This change is inside the B-8.2 ceiling.** Every difference above is below its ceiling, though `rpf_states` reaches 0.8 of it. Under B-8.2 a tenfold looser solve tolerance would count as "no number change" (class N, SPEC-TECH-001 7.5). The lock still fails on it, as 7.3 intends: a class N change needs the Team Lead's approval and a comparison run before the baseline is regenerated (7.3 (b)). It is not waved through by the lock.
3. **The command-line check is coarse.** Printed to 1 to 4 decimals, the change showed in one digit of one line (`RPFmax` on the 560 core). The array checks are what make the lock sensitive. The command-line check guards the text format.

## Coverage of this prototype against T-M3.1-5

| Done-when item | Evidence | Status |
|---|---|---|
| The lock passes on v0 with the 7.4 starting tolerances | scenario `v0`: 19 passed | met |
| It fails with the B-5.6 message when one data value in a workspace copy changes | scenario `data-edit` | met |
| It fails with the B-5.7 message on a patched v0 copy (solve tolerance 1e-6 → 1e-5), naming case, key, loading, largest difference and both numpy versions | scenario `tol-1e-5` | met |

## What this prototype does not cover

- **The second copy of each data file.** The rule in B-5.6 that the two copies must not differ is a separate test (SPEC-TECH-001 9.2). It needs `toybwr/data/`, which does not exist on v0. The lock already checks the hashes in `toybwr/data/` whenever that folder exists.
- **The model-side reader** `toybwr/tests/test_regression.py`, which lands at M4.10.
- **The `cost` tolerance.** See F-0150: B-8.2 says costs are identical, while 7.4 starts `cost` at 1e-9.

## How to repeat

From `build/prototypes/regression/`:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 run_lock_sensitivity.py --work "$(mktemp -d)"
```

Exit status 0 means every scenario behaved as expected. The full pytest output of each scenario is printed. The lock alone on v0:

```bash
BWR_REGRESSION_REPO=../v0 BWR_REGRESSION_BASELINE=$PWD/bwr_toy_regression_baseline_v0 \
  PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider test_bwr_toy_regression.py
```

Each lock run takes about 3 s on this machine.
