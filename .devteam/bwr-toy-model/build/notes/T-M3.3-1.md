---
id: BN-T-M3.3-1
type: build-note
author_role: engineer
milestone: M3
version: 1
status: in-review
owner: team
inputs: [PLAN-TASKS-001 v2 (T-M3.3-1), SPEC-TECH-001 v4 (2.4, 2.5, 8.8, 8.9), build/prototypes/v0/, build/prototypes/regression/ (B0, lock prototype), D-0008]
visible_to: [team-lead, engineer, test-engineer, architect, qa-reviewer]
---

# Build note T-M3.3-1: prototype solver seam and per-version exports

## Outputs

| Path | What it is |
|---|---|
| `build/prototypes/solver/v0/` | `git archive` export of the B0 commit `2de313f9fd1ecc6d00c83d6e9f746afc47066b52`, plus `COMMIT.txt` |
| `build/prototypes/solver/seam.patch` | unified diff of `ssga/bwr_toy.py` (apply with `patch -p1` in an export root) |
| `build/prototypes/solver/cheb-v0/` | a second export of the same commit with `seam.patch` applied, plus `COMMIT.txt` |

## What the patch does

The patch changes only `ssga/bwr_toy.py`:

- **`_SOLVER = "cheb-v0"`** is a new private module constant.
- **`_SOLVERS = ("cheb-v0", "cheb-v0-rowstop")`** lists the known method names.
- **`ToyBWR.__init__`** copies `_SOLVER` to `self._solver`, so one instance can be switched (2.4).
- **`ToyBWR._solve(which, kin, phi0=None, tol=1e-6)`** is the new seam.
  - `which` is `"hot"` or `"cold"`. It selects `Ainv_hot` and `beta_hot`, or `Ainv_cold` and `beta_cold`.
  - With `"cheb-v0"` it returns `power_iteration(Ainv, kin, phi0=phi0, tol=tol, beta=beta)`. That is exactly the v0 call at every site.
  - With `"cheb-v0-rowstop"` it raises `NotImplementedError`. This is the stub for per-loading convergence. SPEC-TECH-001 v4 2.5 designs it and M3.6 builds it; it is not implemented here.
  - Any other name raises `ValueError`, and so does any other `which`.
- **Call sites.** The four solve calls now go through `self._solve`. Together they cover the five call sites of 8.9:
  - `haling_shape`;
  - `critical_search`;
  - `state_solve`, which also serves the predictor solves;
  - the cold stuck-rod solves in `evaluate_loading`.
- **Unchanged.** Public `power_iteration` and `solve_core`, and the importance solve in `__init__`, keep their own `power_iteration` calls (2.4).

## Checks

| Done-when item | Result |
|---|---|
| With `"cheb-v0"`, the lock prototype passes against B0 | `BWR_REGRESSION_REPO=solver/cheb-v0` with the B0 baseline gives `test_bwr_toy_regression.py`: **19 passed** |
| Bit-identical outputs | `make_bwr_regression_baseline.py --repo solver/cheb-v0` into a scratch folder, compared with B0 in the same way as `b0-repeat-check.md`: 200 of 200 arrays byte-equal (dtype, shape, bytes). CLI text identical for c240, c560 and c764. Data hashes equal. OpenBLAS 1 thread |
| The three existing test files pass in the export | in `solver/cheb-v0/`: `tests/test_bwr_toy.py` 15 passed, `tests/test_reference_ga.py` 18 passed, `tests/test_ssga.py` 12 passed. Also `tests/test_cpga.py` 12 passed |
| Every eigenvalue solve of an evaluation goes through the seam | one `evaluate_patterns` call on the 240 reference loading: 120 `_solve` calls and 120 `power_iteration` calls (the wrapped module function) |
| The `repo:` tree is unchanged | no git command that writes was run. `git status --short` in `/home/user/ga` is the same before and after, apart from the new files under `.devteam/bwr-toy-model/` |

## Export checks

- **Blob check.** Every one of the 674 files in `solver/v0/` matches its blob in the commit tree (`git hash-object`, 0 mismatches).
- **Same as the M3.1 export.** `solver/v0/` equals `build/prototypes/v0/` (`diff -rq`, ignoring `COMMIT.txt` and cache folders).
- **Patch reproduces.** `patch -p1 < seam.patch`, applied to a fresh copy of `v0/ssga`, reproduces `cheb-v0/ssga/bwr_toy.py` byte for byte.
- **Only intended differences.** `diff -rq solver/v0 solver/cheb-v0` lists only `COMMIT.txt` and `ssga/bwr_toy.py`.

## Facts for the Team Lead

- **Source commit.** The exports are of the B0 commit `2de313f`, which is `origin/main`. The local branch `main` in `/home/user/ga` points at an older commit, `00dad94`.
- **Not git-ignored.** The workspace `.gitignore` ignores `build/prototypes/v0/` but not `build/prototypes/solver/`. The two exports (about 77 MB each) appear as untracked files under `.devteam/` in the repository working tree.
- **No cap flag yet.** The prototype seam reports no per-row cap flag. SPEC-TECH-001 v4 2.4 puts that side output in the M4 build. The timing worker finds cap hits from the iteration counts instead (`build/notes/T-M3.3-2.md`).

## How to reproduce

```bash
cd /home/user/ga/.devteam/bwr-toy-model/build/prototypes/solver
git -C /home/user/ga archive --format=tar 2de313f9fd1ecc6d00c83d6e9f746afc47066b52 | tar -x -C v0
git -C /home/user/ga archive --format=tar 2de313f9fd1ecc6d00c83d6e9f746afc47066b52 | tar -x -C cheb-v0
(cd cheb-v0 && patch -p1 < ../seam.patch)
(cd cheb-v0 && PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider tests/test_bwr_toy.py tests/test_reference_ga.py tests/test_ssga.py)
cd ../regression
BWR_REGRESSION_REPO=../solver/cheb-v0 BWR_REGRESSION_BASELINE=$PWD/bwr_toy_regression_baseline_v0 \
  PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider test_bwr_toy_regression.py
PYTHONDONTWRITEBYTECODE=1 python3 make_bwr_regression_baseline.py --repo ../solver/cheb-v0 --out "$(mktemp -d)"
```

Then compare the new `.npz` and `.json` with B0 as shown in `b0-repeat-check.md`.
