---
id: REL-BRANCH-001
type: manifest
author_role: release-manager
milestone: M4.4
version: 2
status: approved
owner: team
inputs: [TASKS-001 v6.2 T-M4.1-5, D-0017, T-M4.4-9, D-0021, release/M7-release-plan.md]
visible_to: [team-lead, liaison, release-manager, test-engineer, qa-reviewer, engineer, writer, architect]
---

# Team branch record (T-M4.1-5; tags from T-M4.4-9)

I created the team branch. This is the first write to the repository.

## Branch

| Item | Value |
|---|---|
| Repository | `/home/user/ga` |
| Branch name | `toybwr-hardening` (local only) |
| Worktree path | `/home/user/ga-team` |
| Base commit | `2de313f9fd1ecc6d00c83d6e9f746afc47066b52` (the B0 commit: main before hardening) |
| Upstream | none set |
| Pushed | no |

I ran exactly this command:

```
git -C /home/user/ga worktree add /home/user/ga-team -b toybwr-hardening 2de313f9
```

## `git -C /home/user/ga-team log -1`

```
commit 2de313f9fd1ecc6d00c83d6e9f746afc47066b52
Merge: 00dad94 8f65766
Author: drpeteyarsky <pete.yarsky@gmail.com>
Date:   Tue Dec 1 01:14:45 2026 -0500

    Merge pull request #10 from drpeteyarsky/claude/project-thread-iijlec

    CPGA: specification, prototype and comparison with the reference GA
```

## Checks I made

- `git worktree list` shows two worktrees:
  - `/home/user/ga` at `82a2569` on `claude/project-thread-grcbyg` (the main checkout);
  - `/home/user/ga-team` at `2de313f` on `toybwr-hardening`.
- The new worktree is clean: `git status --short` prints nothing.
- The main checkout is unchanged. Its branch is still `claude/project-thread-grcbyg` and its HEAD is still `82a25691bdc9`. Its working-tree changes (other team members' uncommitted workspace edits under `.devteam/bwr-toy-model/`) are the same before and after my command. I did not commit, reset or switch anything there.
- The team branch holds no `.devteam/bwr-toy-model/` files. It does hold `.devteam/sexual-selection-ga/` (11 files), which was already on main at the B0 commit. I raised F-0264 about this.
- I pushed nothing. The branch has no remote configured.

## Rules for later tasks

- All repository writes for M4 to M7 go to `/home/user/ga-team` on `toybwr-hardening`.
- Nothing merges to main before the single pull request at M7 (decision #12 (2)). Internal steps are tags on the team branch.
- The branch is pushed only at M7, for that pull request.

## Tags

Internal steps are annotated tags on `toybwr-hardening`. They are local only: none is merged to main and none is pushed before M7.

| Tag | Tag object | Commit | Task | Date |
|---|---|---|---|---|
| `1.0.0` | `7e0fab1f64fe18acf159b8994f67e67c9153f5cd` | `b1f1c6fd047d3b11602bd79b6fbed5920bac714e` | T-M4.4-9 (D-0021) | 2026-12-02 |

### `1.0.0` (T-M4.4-9)

The tagged commit is `b1f1c6f` ("F-0287 (provisional, option 1): V-13 (b) judges the known exception's warm starts at the measured value"). It was the branch head when I tagged.

I ran exactly this command (the message is the text below, passed with `-F`):

```
git -C /home/user/ga-team tag -a 1.0.0 -F <message file> b1f1c6fd047d3b11602bd79b6fbed5920bac714e
```

Tag message:

```
toybwr 1.0.0 (internal step, T-M4.4-9, dispatch D-0021)

Internal tag on the local team branch toybwr-hardening. Not merged to
main, not pushed (decision #12 (2)); it reaches main only through the
single M7 pull request.

Checks at this commit (b1f1c6f):
- lock, model-side reader (toybwr/tests/test_regression.py):
  18 passed, 2 skipped (problem triples are checked by the GA-side reader)
- lock, GA-side reader (tests/test_bwr_toy_regression.py): 19 passed
- full suite: toybwr/tests 382 passed, 2 skipped; tests 195 passed
- QA closed F-0289 before tagging.

Provisional: the F-0287 test bound (V-13 (b), known exception's warm
starts judged at the measured value) is provisional on decision #17
(option 1 planned). If decision #17 settles otherwise, that bound
changes in a later step.
```

**Checks I made before tagging**, in `/home/user/ga-team` at `b1f1c6f`, with a clean tree (`git status --short` printed nothing):

| Check | Command | Result |
|---|---|---|
| Lock, model-side reader | `python -m pytest -q toybwr/tests/test_regression.py` | 18 passed, 2 skipped |
| Lock, GA-side reader | `python -m pytest -q tests/test_bwr_toy_regression.py` | 19 passed |
| Full suite, model | `python -m pytest -q toybwr/tests` | 382 passed, 2 skipped |
| Full suite, GA side | `python -m pytest -q tests` | 195 passed |
| Branch rule (F-0264) | `git diff --quiet 2de313f9..HEAD -- .devteam/bwr-toy-model .devteam/sexual-selection-ga` | empty |

- The two lock readers run in separate pytest processes. The model-side `conftest.py` blocks `ssga`, so one combined run fails at collection by design (SPEC-TECH-001 9.8).
- The two skips in the model-side lock are the problem triples (`problem_BWR-cost`, `problem_BWR-margin`). They are GA glue, and the GA-side reader checks them (SPEC-TECH-001 7.3).
- The full-suite counts match the Test Engineer's results at the candidate (tests/results-D-0021.md, as the Liaison reported them).

**Checks I made after tagging:**

- `git cat-file -t 1.0.0` prints `tag`, so the tag is annotated.
- `git rev-parse 1.0.0^{commit}` prints `b1f1c6fd047d3b11602bd79b6fbed5920bac714e`, the commit the suite ran at.
- I pushed nothing. The repository has a remote configured (`origin`), but I ran no push and the branch still has no upstream.

**Provisional item.** The F-0287 test bound is provisional on decision #17 (option 1 planned). The tag message says so.
