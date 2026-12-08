---
id: BN-T-M3.1-1
type: build-note
author_role: engineer
milestone: M3.1
version: 1
status: in-review
owner: team
inputs: [PLAN-TASKS-001 (v2), "repository (read only): main branch", D-0008]
visible_to: [team-lead, engineer, architect, test-engineer, qa-reviewer]
---

# Build note T-M3.1-1

## What was built
`build/prototypes/v0/` holds a `git archive` export of main. `build/prototypes/v0/COMMIT.txt` records the commit and the date.

- **Commit:** `2de313f9fd1ecc6d00c83d6e9f746afc47066b52`, dated 2026-12-01 01:14:45 -0500 (the merge of PR #10, the CPGA prototype).
- **Source ref:** `origin/main` after `git fetch origin main`. The local branch `main` was at `00dad94d16a6ab0a64b9c709af1732090afa4ec9` (2026-11-30), a direct ancestor.
- **Difference between the two refs:**
  - `ssga/cpga.py`, `ssga/pairlog.py` and `tests/test_cpga.py` are new.
  - `ssga/reference_ga.py` changes only in `run()`: it gains an optional `hook` argument.
  - The rest is under `.quickdev/`, `docs/` and `results/`.
  - `ssga/bwr_toy.py`, `ssga/data/` and `ssga/reference_ga.evaluate_population` are the same in both.
- **Command:** `git archive --format=tar 2de313f… | tar -x -C build/prototypes/v0`.

## Checks
| Check | Result |
|---|---|
| The export matches the recorded commit | 674 files, the same as `git ls-tree -r 2de313f`. Each file's `git hash-object` equals its blob id in the tree: 0 mismatches. `COMMIT.txt` is the only extra file. The `__pycache__` folders that the test run created were removed afterwards. |
| `python -m pytest tests/test_bwr_toy.py tests/test_reference_ga.py tests/test_ssga.py -p no:cacheprovider` inside the export | 45 passed in 12.0 s. `ssga` was imported from the export (`build/prototypes/v0/ssga/__init__.py`), and no installed `ssga` package exists. |
| `git status` in the repository | Compared before and after the work: the only new entry is `?? .devteam/bwr-toy-model/build/prototypes/`, the export itself, because the workspace sits inside the repository's working tree. No tracked file and no file outside `.devteam/bwr-toy-model/` changed. |
| No worktree created | `git worktree list` shows only `/home/user/ga`. |
| No write to the repository | The repository commands were: fetch, archive, ls-tree, log, diff, status, worktree list, hash-object (without `-w`). HEAD stayed at `0d81554`, and the local `main` ref was not moved. |

## Environment
Python 3.13.18, numpy 2.5.3, scipy 1.18.1, pytest 9.1.1, Linux.
