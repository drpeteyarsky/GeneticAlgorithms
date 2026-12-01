---
id: QA-RERUN-CALC-003
type: review
author_role: qa-reviewer
milestone: M3.1
version: 1
status: in-review
owner: team
inputs: [CALC-003 (v1), SPEC-TECH-001 (v5, 7.4), build/prototypes/v0/, build/prototypes/regression/, D-0009]
visible_to: [team-lead, test-engineer, engineer, architect, qa-reviewer, liaison]
---

# QA review QA-RERUN-CALC-003 of CALC-003 v1 (regression noise floor): clean rerun
Verdict: pass

## What I did
- **Copy rerun.** I copied `build/calcs/CALC-003-regression-noise-floor.ipynb` v1 unchanged into my run folder, at `_runs/D-0009-qaB2/rerun/ws/build/calcs/`. The notebook asserts that it runs from a folder named `calcs` and finds the workspace two levels up. So that folder holds links to the real `build/prototypes/v0/`, `build/prototypes/regression/` and `build/calcs/.venv-calc003-numpy24`. I read all three in place and changed nothing in them.
- **SHA-256 of the copy before the run:** `f5dd6728b4cb8ed5ee78a1c8d7ca16e95730c04d21ebe1a1f4ce7bd184ee7172`. This is the same as the workspace file and the D-0009 input copy.
- **Clean kernel.** I ran `jupyter nbconvert --to notebook --execute --inplace` in a new kernel, with `PYTHONDONTWRITEBYTECODE=1`. The run took 1 min 29 s and finished with no errors.
- **Machine.** The machine was shared with other heavy runs; the load average rose to 8.1 during the run. CALC-003 measures numbers, not times, so this does not affect the result. No timing window was open.
- **Environment.** Python 3.13.18, numpy 2.5.3 and scipy 1.18.1 (system). The second environment had numpy 2.4.6 and scipy 1.18.1.
- **Read-only inputs.** I hashed all 684 files in `build/prototypes/v0/` and `build/prototypes/regression/` before both reruns and again after them. They did not change.
- **Comparison.** I compared every code-cell output of the rerun with the stored v1 output, text for text.

## Does each kind of number repeat?
| Kind of number | Cell | Repeats? |
|---|---|---|
| v0 commit, Python and numpy versions, SHA-256 of the generator, B0 `.npz`/`.json` and the three data files | set-up | Yes, identical. Only the workspace path (my copy) and the load average differ, as expected. |
| Second numpy environment (2.4.6 / scipy 1.18.1) | venv check | Yes, identical |
| Variant runs: numpy version, OpenBLAS thread count, batch order, commit, 200 arrays each | variants | Yes, identical |
| Sanity checks (threads, versions, commit, data hashes, inputs byte-equal) | checks | Yes, all pass |
| Noise floor per tolerance key and variant (29 keys × 5 variants), including the worst case | spread table | Yes, identical to every printed digit. The plain repeat, the reversed order and numpy 2.4.6 give 0. Only 4 threads gives round-off: for example `keff_rod` 1.22e-15, `rpf_states` 1.95e-13, `L_efpd` 2.96e-12. |
| **Every lock tolerance**, which is max(start, 10 × spread) for all 29 keys | tolerance table | **Yes, identical.** Every key stays at its starting value, and no key is raised. |
| "Above the B-8.2 ceiling" line | Results | **Yes, identical:** `[('cost', 1e-09, 0.0), ('problem_BWR-cost/s', 1e-09, 0.0)]`. Only `cost` (and BWR-cost `s`, which is the same number) appears, as F-0150 says. |
| `cost`, `n_fresh`, `n_lim` and BWR-cost `s` identical in every variant | Results | Yes (True) |
| Largest spread as a fraction of the ceiling (`rpf_states` 1.95e-9) | Results | Yes, identical |
| CLI text identical to B0 in every variant | CLI | Yes, identical |

Every number that the Conclusions use repeats exactly. I raise no findings.

## Observation (no finding; outside this rerun)
SPEC-TECH-001 v5, section 7.4, now makes `cost` and BWR-cost `s` exact (tolerance 0) under F-0150. The lock test `test_bwr_toy_regression.py` still holds `cost: 1e-9` ("pending F-0150"). CALC-003 v1 takes its starting values from the lock module, so a rerun prints the v1 line until the lock changes. When the lock is set to 0, the rule gives 0 for `cost`, and the "above the ceiling" line will print "none". This is consistent with v1. I record it so that the change in that line is expected when the lock is updated.

## Notes
- The second numpy environment already existed in the workspace (`build/calcs/.venv-calc003-numpy24`). I did not rebuild it. A rerun that has to create it needs network access to PyPI, as the notebook's "How to reproduce" section says.
- Rerun copy: `_runs/D-0009-qaB2/rerun/ws/build/calcs/CALC-003-regression-noise-floor.ipynb`. Original copy: `_runs/D-0009-qaB2/rerun/orig/`.
