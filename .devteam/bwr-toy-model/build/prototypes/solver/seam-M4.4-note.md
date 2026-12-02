---
id: PROTO-SEAM-M4.4
type: build-note
author_role: engineer
milestone: M4.4
version: 1
status: draft
owner: team
inputs: [D-0019, SPEC-COMP-M4.4-STAMP v1 (sections 4, 9, 10), "SPEC-TECH-001 (v7.4: 2.4, 9.5)", build/prototypes/solver/seam.patch (M3.3), "toybwr-hardening at 7038417"]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer]
---

# Build note T-M4.4-3: the M3.3 seam prototype ported to `toybwr.model`

**Result: the riskiest assumption of SPEC-COMP-M4.4-STAMP (section 10) held.** The seam, with its own copy of the arithmetic and per-row cap flags, gives results bit-identical to v0. The lock passes 19 of 19 with cap reporting on. Nothing went to the branch.

## What I built

- **Workspace export:** `build/prototypes/solver/seam-M4.4/`, a `git archive` of `toybwr-hardening` at `7038417` (the M4.10 head, after commit 3) with one file changed, `toybwr/model.py`.
- **Patch:** `build/prototypes/solver/seam-M4.4.patch` (203 lines, SHA-256 `fb72f12b…6bf28e`). The patched `model.py` has SHA-256 `b3868657…6b4544`.
- **Checks:** `build/prototypes/solver/seam-M4.4-check.py`, output in `seam-M4.4-check.log`.

What the patch adds, by note section:

| Note | In the export |
|---|---|
| 4.1 | `_SOLVER = "cheb-v0"`; `ToyBWR.__init__` copies it to `self._solver`; `ToyBWR._solve(which, kin, phi0=None, tol=1e-6, *, rows=None)`; the table `_SOLVERS = {"cheb-v0": _cheb_v0}`; an unknown name raises `ValueError` listing the known names |
| 4.2 | `_cheb_v0`: a private copy of the Chebyshev branch of `power_iteration`, same operations in the same order, called with `_SEAM_MAX_ITER = 5000`. Public `power_iteration` is unchanged |
| 4.3 | The four call-site lines (Haling, all-rods-out, rod-search step with `rows=rows`, cold stuck rod) call `self._solve`. `solve_core` and the importance solve in `__init__` are unchanged |
| 4.4 | `_cheb_v0` returns a per-row flag only when the loop ends at the cap: a row is at its cap when its own last flux change, `abs(x - xold).max(axis=1) * n`, is not below tol. `_solve` adds 1 at `rows[at_cap]` with `np.add.at` while `self._cap_count` is not None |

**One difference from the note.** Note 4.4 puts the counter in `_evaluate_loading`, the unchecked core that M4.3 creates. M4.3 is not on the branch yet. So the prototype renames today's body to `_evaluate_loading` and adds a thin `evaluate_loading` that sets `self._cap_count = np.zeros(P, np.int64)`, calls it, and sets the counter back to None in `finally`. For the checks only, it also keeps the last counts in `self._last_cap_count`. The result dict is unchanged: the prototype adds no result key. The F-0023 B keys (note 5) are for the commit.

## Results

All runs: Python 3.13, numpy 2.5.3, one BLAS thread, on the export.

| Check | Result |
|---|---|
| Lock of record, `tests/test_bwr_toy_regression.py` | **19 passed** |
| Model-side lock and suite, `python -m pytest toybwr/tests` | 88 passed, 10 skipped (the same as the branch) |
| GA-side suite, `python -m pytest tests` | 141 passed, 8 skipped, **1 failed**: `test_rebinding_through_adapter_does_not_reach_model`. Cause and fix in **F-0279**. It is not a number change |
| Seam identity (note 9.3): `m._solve` against `power_iteration` with the matching β and tol 1e-6, `np.array_equal` on keff and phi | 24 of 24 equal: 3 cores × {reference loading, P = 75} × {hot, cold} × {flat, warm start} |
| Cap counts with reporting on (note 9.4), reference loading and P = 75 on each core | all 0 |
| Counter is off after each evaluation | yes, on each core |
| Cap reporting works: cap lowered to 9 iterations, 5 random loadings | counts 88, 99, 103, 105, 104 per loading |
| Per-row flag: a two-row batch, one row warm-started at its own converged flux, one flat | counts [0, 1]: the converged row is not counted |
| `rows` maps the count | `rows=[3, 1]` on a 4-row counter gives [0, 1, 0, 0] |
| Cap restored to 5000 | counts all 0 again |

The lock runs `evaluate_patterns` and `evaluate_loading` through the wrapper, so every lock case ran with cap counting on.

## How to reproduce

```
cd build/prototypes/solver
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 -B seam-M4.4-check.py
cd seam-M4.4
PYTHONDONTWRITEBYTECODE=1 python -m pytest -p no:cacheprovider tests/test_bwr_toy_regression.py toybwr/tests
PYTHONDONTWRITEBYTECODE=1 python -m pytest -p no:cacheprovider tests
```

To rebuild the export: `git -C /home/user/ga-team archive 7038417 | tar -x -C seam-M4.4`, then apply `seam-M4.4.patch` with `patch -p1`.

## Findings

- **F-0279** (minor, spec-gap-technical, routed to the Architect): the seam breaks `tests/test_bwr_toy_adapter.py::test_rebinding_through_adapter_does_not_reach_model`, and the 9.5 "Fact" no longer holds for the four seam call sites.
