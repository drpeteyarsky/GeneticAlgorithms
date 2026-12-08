---
id: BN-M3.5
type: build-note
author_role: engineer
milestone: M3
version: 1
status: in-review
owner: team
inputs: [SPEC-TECH-001 v4, SPEC-BEH-001 v4, PLAN-TASKS-001 v2, EXT-CPGA-001, build/prototypes/v0/, build/prototypes/regression/]
visible_to: [team-lead, architect, planner, engineer, test-engineer, qa-reviewer]
---

# Build note M3.5 (T-M3.5-1 to T-M3.5-5, dispatch D-0008)

Intended path: `build/notes/M3.5.md`. This run could write only to its run folder and to `build/prototypes/`, so the note is here.

## Inputs used
- SPEC-TECH-001 v4 (sections 2.1, 2.3, 3, 7, 9, 10), SPEC-BEH-001 v4 (B-2, B-12), PLAN-TASKS-001 v2 (M3.5), EXT-CPGA-001.
- B0 in `build/prototypes/regression/`, and the v0 export.
- tasks.md v3 had not reached my inputs; I followed v2. During the run, the workspace file `02-plan/tasks.md` changed (seen in `git status`). I did not read it.

## T-M3.5-1: exports
- `build/prototypes/split/` is a `git archive` of `2de313f9fd1e` (origin/main, the B0 commit): 674 files, 0 blob mismatches against the commit tree (`git hash-object`). See its `COMMIT.txt`.
- `build/prototypes/cpga/` is a `git archive` of `8f657667efee`, the CPGA branch tip (PR 10 head): 674 files, 0 mismatches. The local ref `origin/claude/project-thread-iijlec` is stale and holds no CPGA code (F-0159). The commit was already in the object store, so there was no fetch. See its `COMMIT.txt`.
- Git commands used: `git archive`, `git ls-tree`, `git hash-object` (no `-w`), `git rev-parse`, `git log`, `git diff --stat`, `git cat-file`, `git ls-remote`, and `git diff --no-index` and `git apply` outside the repository (for the patch). There was no checkout, worktree, clone, fetch or commit. The repository's refs and HEAD are unchanged. `git status` lists no file of mine; the only differences from my start come from other agents' workspace files.

## T-M3.5-2: the split (in `build/prototypes/split/`)
- `toybwr/model.py`: a new neutral module docstring, `import json`, `import os`, `import numpy as np`, then lines 34 to 611 of v0's `ssga/bwr_toy.py` without change (checked with `diff`).
- `toybwr/cli.py`: `main(argv=None, *, default_data=None)`. The body is v0's `main` with two changes: the default `--data` (`toybwr.DATA_PATH` when `default_data` is None) and `prog="python -m toybwr"` for the model's own command line. The docstring's usage line names `python -m toybwr`.
- `toybwr/__main__.py`, and `toybwr/__init__.py` (re-exports `DATA_PATH`, `ToyBWR`, the five physics functions and `main`; `__all__`).
- `toybwr/data/`: the three files, byte-identical to `ssga/data/`.
- `ssga/bwr_toy.py`, the adapter, follows 9.3 items 1 to 8: docstring; `json`, `os`, `np`; `import toybwr.cli`; re-exports from `toybwr.model` (including `_albedo_coeff`); `from .problems import Problem`; `DATA_PATH` unchanged; the GA glue of v0 lines 614 to 668 with one line changed (`_MODEL = ToyBWR(DATA_PATH)`); `main(argv=None)` calling `toybwr.cli.main(argv, default_data=DATA_PATH)` with v0's docstring.
- Not made, as T-M3.5-2 says: `toybwr/checks.py` and `toybwr/version.py`, so there is no `ToyBWRInputError`, `core_data_path`, `MODEL_VERSION`, `__version__`, `RELEASED_DATA_SHA256`, `data_sha256`, `--version`, `--reference` or `model:` line.
- `split.patch`: the full change against the export (`git diff --binary` form, apply with `git apply` or `patch -p1`). It was checked by applying it to a fresh copy of v0: the result equals the split, apart from `toybwr/tests/data/`. That folder holds the B0 baseline, which M4.1 supplies, so it is left out of the patch.

## T-M3.5-3: tests (written from the spec)
- `toybwr/tests/`: `__init__.py`, `conftest.py` (path rule, `ssga` blocker, own-process exit, 10.1), `test_isolation.py` (9.8 checks 1 to 3, plus a self-test of the static scan), `test_regression.py` (model-side reader of 7.3, demanding bit-identity), and `data/` (a copy of B0).
- `tests/`: `test_bwr_toy_adapter.py` (every 9.4 row, the completeness list, the `model()` rule, the 9.3 "must not" list, no warnings in a fresh process, 9.5 rebinding, 9.6 pickles, 9.7 command lines, and the 9.11 objective equality), `test_bwr_toy_data_copies.py` (9.2 guard) and `test_toybwr_suite.py` (10.2).
- Rows and checks whose names are 1.0.0 items skip, naming their milestone.

## T-M3.5-4 and T-M3.5-5: results
- `bit-identity.md`: every B0 case (200 arrays) is byte-equal and `np.array_equal` through both names and both data folders. Both command lines print the B0 text byte for byte, with equal error lines and exit codes.
- `callers-check.md`: 35 of 35 checks pass. These cover the existing tests unchanged, RBB with pool workers under fork and spawn, RRG with 2 seeds on 2 workers, the CPGA's own code and calls, pickles, and the `toybwr` tests with `ssga` blocked and with `ssga` absent.
- `optimizer-neutral-review.md`: passed for M3.5. The gaps are M4.10 docstring items and M4.3/M4.4 items.
- Full suite in the split: `python -m pytest tests` gives 121 passed, 8 skipped, in about 23 s.
- Environment: Python 3.13.18, numpy 2.5.3, one BLAS thread, Linux x86_64, 4 processors; light compute; no timing window.

## Records in `build/prototypes/split/`
`COMMIT.txt`, `split.patch`, `bit-identity.md` and `.log`, `callers-check.md` and `.log`, `optimizer-neutral-review.md`, `neutral-review.log`, `full-suite.log`, and the scripts `run_bit_identity.py`, `run_callers_check.py` and `run_neutral_review.py`.

## Findings
- F-0158 (spec-gap-technical, minor, Architect): `toybwr.model` is the submodule, against the "no attribute `model`" rule of 9.3 and 9.4.
- F-0159 (defect in the plan input, minor, Planner): the CPGA remote-tracking ref is stale.

## No calculation notebook
M3.5 makes no engineering calculation. The evidence is exact comparisons, recorded in the test records above.
