---
id: REL-BRANCH-001
type: manifest
author_role: release-manager
milestone: M4.12
version: 4
status: in-review
owner: team
inputs: [TASKS-001 v6.2 T-M4.1-5, D-0017, T-M4.4-9, D-0021, T-M4.5-12, D-0024, release/M7-release-plan.md, T-M4.12-14, D-0031, SPEC-COMP-M4.12-FINAL v1.4, SPEC-COMP-M4.9-INTEG v2, log/decisions.md #17]
visible_to: [team-lead, liaison, release-manager, test-engineer, qa-reviewer, engineer, writer, architect]
---

# Team branch record (T-M4.1-5; tags from T-M4.4-9, T-M4.5-12 and T-M4.12-14)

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
| `2.0.0-dev.1` | `eb103bce542e1cda77f1165ee708e62cb12d007f` | `94cc5e7c3b4a660799ec6c70835f0b0027705ba5` | T-M4.5-12 (D-0024) | 2026-12-02 |
| `2.0.0` | `0c7390d60ecc282feebb0182a8fea927fc247c90` | `c477d3b769c110826707e58f1c3e891a25f1bb75` | T-M4.12-14 (D-0031) | 2026-12-02 |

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

### `2.0.0-dev.1` (T-M4.5-12)

The tagged commit is `94cc5e7` ("Decision #17 option (0), provisional: V-13 per-map bounds on 2.x"). It was the branch head when I tagged. This step raises the hot worth from 0.16 to 0.22 and sets `MODEL_VERSION` to `2.0.0-dev.1` (T-M4.5-5, `7ec93ef`), with its own step baseline `_2.0.0-dev.1` (T-M4.5-6, `74505f6`). A *step baseline* is the regression baseline file pair (`bwr_toy_regression_baseline_2.0.0-dev.1.npz` and `.json`) that the lock readers select while the running version is `2.0.0-dev.1`.

I ran exactly this command (the message is the text below, passed with `-F`):

```
git -C /home/user/ga-team tag -a 2.0.0-dev.1 -F <message file> 94cc5e7c3b4a660799ec6c70835f0b0027705ba5
```

Tag message:

```
toybwr 2.0.0-dev.1 (internal step, T-M4.5-12, dispatch D-0024)

Internal tag on the local team branch toybwr-hardening. Not merged to
main, not pushed (decision #12 (2)); it reaches main only through the
single M7 pull request.

This step: hot worth 0.16 -> 0.22, MODEL_VERSION 2.0.0-dev.1 (T-M4.5-5),
with its own step baseline _2.0.0-dev.1 (T-M4.5-6).

Checks at this commit (94cc5e7), on a clean export of the commit;
both lock readers select the step baseline _2.0.0-dev.1:
- lock, model-side reader (toybwr/tests/test_regression.py):
  18 passed, 2 skipped (problem triples are checked by the GA-side reader)
- lock, GA-side reader (tests/test_bwr_toy_regression.py): 19 passed
  (run in a separate process; the model-side conftest blocks ssga)
- full suite: toybwr/tests 390 passed, 7 skipped; tests 198 passed,
  1 skipped (all skips are version-gated: 1.x-only or GA-glue checks)
- existing tests on hot worth 0.22: T-M4.5-3 record, TB and TR,
  33/33 passed.

PROVISIONAL: the V-13 bounds on the eight 764 maps (sets 330 to 335,
339 and 340, at 2.x) are provisional on decision #17 (option 0). If
decision #17 settles otherwise, those bounds change in a later step.
```

**Checks I made before tagging.** The worktree was clean at `94cc5e7` when I started. While my runs finished, another role began uncommitted edits in the worktree (`tests/test_bwr_toy_adapter.py`, `toybwr/tests/test_cli.py`, `toybwr/tests/test_physics.py`, modified 03:57 to 03:59 UTC). They are not part of the tag. So that the results describe exactly the tagged commit, I ran every check again on a clean export of `94cc5e7` (`git archive 94cc5e7 | tar -x` into a scratch folder, no `BWR_*` variables set). Both runs gave the same counts.

| Check | Command | Result |
|---|---|---|
| Version | `python -c "import toybwr.version as v; print(v.MODEL_VERSION)"` | `2.0.0-dev.1` |
| Baseline chosen, model-side reader | `toybwr.tests.test_regression.BASELINE` | `toybwr/tests/data/bwr_toy_regression_baseline_2.0.0-dev.1` |
| Baseline chosen, GA-side reader | `test_bwr_toy_regression.BASELINE` | `toybwr/tests/data/bwr_toy_regression_baseline_2.0.0-dev.1` |
| Lock, model-side reader | `python -m pytest -q toybwr/tests/test_regression.py` | 18 passed, 2 skipped |
| Lock, GA-side reader (separate process) | `python -m pytest -q tests/test_bwr_toy_regression.py` | 19 passed |
| Full suite, model | `python -m pytest -q toybwr/tests` | 390 passed, 7 skipped |
| Full suite, GA side | `python -m pytest -q tests` | 198 passed, 1 skipped |
| Branch rule (F-0264) | `git diff --quiet 2de313f9..94cc5e7 -- .devteam/bwr-toy-model .devteam/sexual-selection-ga` | empty |

The skips are all gated on the version, by design:

- `toybwr/tests/test_regression.py` (2): the problem triples `problem_BWR-cost` and `problem_BWR-margin` are GA glue; the GA-side reader checks them (SPEC-TECH-001 7.3).
- `toybwr/tests/test_version.py` (5): three cases of the 3.1 table and the `RELEASED_DATA_SHA256` check hold only for 1.x, and one literal is the 1.0.0 identifier.
- `tests/test_bwr_toy_adapter.py` (1): "at 2.x the tag is the version's own baseline".

**Existing tests on the new hot worth.** I cite T-M4.5-3's record as the dispatch gives it: the existing tests (TB and TR) passed 33 of 33 on hot worth 0.22. I did not rerun T-M4.5-3 or read its record file; that record was not one of my inputs.

**Checks I made after tagging:**

- `git cat-file -t 2.0.0-dev.1` prints `tag`, so the tag is annotated.
- `git rev-parse 2.0.0-dev.1^{commit}` prints `94cc5e7c3b4a660799ec6c70835f0b0027705ba5`, the commit the checks ran at.
- The branch head is still `94cc5e7`. I made no commit, and I did not touch the other role's uncommitted edits.
- I pushed nothing. The branch still has no upstream.

**Provisional item.** The V-13 bounds on the eight 764 maps (sets 330 to 335, 339 and 340, MAJOR 2) are provisional on decision #17 (option 0). The tag message says so. The 1.x bound of tag `1.0.0` was provisional on decision #17 option 1; at `94cc5e7` the plan has moved to option 0, and the 1.x flat bound of set 330 is now 1.0085e-4 (the commit message records this).

**Update (T-M4.12-14).** Decision #17 is now answered: option (0), "Accept measured, document it" (`log/decisions.md` #17). The provisional item above is final. The 2.0.0 tag message says so.

### `2.0.0` (T-M4.12-14)

The tagged commit is `c477d3b` ("F-0311 item 2: pin the final baseline _2.0.0 metadata"). It is T, the Test Engineer's last phase-1 commit (SPEC-COMP-M4.12-FINAL v1.4 4). It was the branch head when I tagged. The lock switch is commit B, `4871a68`. 2.0.0 is the final version: `MODEL_VERSION` is `2.0.0`, and its numbers are those of `2.0.0-dev.1` (hot worth 0.22, decision #16).

I ran exactly this command (the message is the text below, passed with `-F`):

```
git -C /home/user/ga-team tag -a 2.0.0 -F <message file> c477d3b769c110826707e58f1c3e891a25f1bb75
```

Tag message:

```
toybwr 2.0.0 (final version, T-M4.12-14, dispatch D-0031)

Internal tag on the local team branch toybwr-hardening. Not merged to
main, not pushed (decision #12 (2)); it reaches main only through the
single M7 pull request.

Tagged commit: c477d3b (T, the Test Engineer's last phase-1 commit;
SPEC-COMP-M4.12-FINAL v1.4 4). Lock switch: commit B 4871a68.
MODEL_VERSION 2.0.0; identifier bwr-toy-2.0.0+data.4b40e548443b.
Numbers are those of 2.0.0-dev.1 (hot worth 0.22, decision #16).

Decision #17: option (0) "Accept measured, document it" (Pete,
12:32Z). The eight 764 maps (sets 330 to 335, 339, 340) are held to
their measured per-map V-13 bounds; every other map stays at 1e-4. The
earlier provisional option (0) text is now final. The check-in summary
drew no objection (Team Lead ruling, D-0031).

Commits since 2.0.0-dev.1 (94cc5e7):
- d9dfba5: the three test files authorised under the D-0024 rulings:
  toybwr/tests/test_cli.py, toybwr/tests/test_physics.py,
  tests/test_bwr_toy_adapter.py
- 7975a4e: commit A, toybwr/version.py only
- 4871a68: commit B, the _2.0.0 baseline pair only
- 5bba80a: docs/bwr-toy/manual/make_figures.py, make_variants.py
- c477d3b: toybwr/tests/test_final_baseline_metadata.py (pin test)

Checks at this commit, on a clean export, no BWR_* set; both readers
select the final baseline _2.0.0:
- lock, model-side reader (toybwr/tests/test_regression.py):
  18 passed, 2 skipped (problem triples; the GA-side reader checks them)
- lock, GA-side reader (tests/test_bwr_toy_regression.py), separate
  process: 19 passed
- full suite: toybwr/tests 397 passed, 8 skipped; tests 198 passed,
  1 skipped
- the 8 + 1 skips are all version-gated. Extra skip at 2.0.0 (FINAL 7
  item 3, F-0314 item 4):
  toybwr/tests/test_step_baseline_metadata.py::
  test_step_baseline_matches_running_version
  ("checked only while the running version is 2.0.0-dev.1")
- validity rule: git diff --name-only c477d3b 2.0.0 -- toybwr ssga
  benchmarks tests requirements.txt lists nothing
- CPGA refs (git ls-remote origin): both at 8f657667efee7e564e8d437bc19a70f54c65aa90
```

**Commits since `2.0.0-dev.1`.** `git log --oneline 2.0.0-dev.1..c477d3b` lists five commits:

| Commit | Role | Files |
|---|---|---|
| `d9dfba5` | The Test Engineer's D-0024 test commit (FINAL 6.2) | `toybwr/tests/test_cli.py`, `toybwr/tests/test_physics.py`, `tests/test_bwr_toy_adapter.py` |
| `7975a4e` | Commit A | `toybwr/version.py` |
| `4871a68` | Commit B, the lock switch | `toybwr/tests/data/bwr_toy_regression_baseline_2.0.0.npz` and `.json` |
| `5bba80a` | The manual's figure scripts (FINAL 6.3) | `docs/bwr-toy/manual/make_figures.py`, `docs/bwr-toy/manual/make_variants.py` |
| `c477d3b` | The `_2.0.0` metadata pin test (FINAL 6.3, F-0311 item 2) | `toybwr/tests/test_final_baseline_metadata.py` |

**The three authorised `d9dfba5` test files** are `toybwr/tests/test_cli.py`, `toybwr/tests/test_physics.py` and `tests/test_bwr_toy_adapter.py`. The Team Lead dispatched them in D-0024 (FINAL 6.2). They change tests only.

**Checks I made before tagging.** The worktree `/home/user/ga-team` was clean at `c477d3b` (`git status --short` printed nothing), and the branch head was `c477d3b769c110826707e58f1c3e891a25f1bb75`. I ran the tests on a clean export of `c477d3b` (`git archive c477d3b | tar -x` into a scratch folder, no `BWR_*` variables set). Environment: Python 3.13.18, numpy 2.5.3, scipy 1.18.1, Linux x86_64.

| Check | Command | Result |
|---|---|---|
| Branch head | `git rev-parse toybwr-hardening` | `c477d3b769c110826707e58f1c3e891a25f1bb75` |
| Version | `python -c "import toybwr.version as v; print(v.MODEL_VERSION)"` | `2.0.0` |
| Identifier | `ssga.bwr_toy.model().version`; `python -m toybwr --version` | `bwr-toy-2.0.0+data.4b40e548443b` (both) |
| Shim identity | `ssga.bwr_toy.ToyBWR is toybwr.ToyBWR` | `True` |
| Baseline chosen, model-side reader | `toybwr.tests.test_regression.BASELINE` | `toybwr/tests/data/bwr_toy_regression_baseline_2.0.0` |
| Baseline chosen, GA-side reader | `test_bwr_toy_regression.BASELINE` | `toybwr/tests/data/bwr_toy_regression_baseline_2.0.0` |
| Lock, model-side reader | `python -m pytest -q toybwr/tests/test_regression.py` | 18 passed, 2 skipped |
| Lock, GA-side reader (separate process) | `python -m pytest -q tests/test_bwr_toy_regression.py` | 19 passed |
| Full suite, model | `python -m pytest -q -rs toybwr/tests` | 397 passed, 8 skipped |
| Full suite, GA side | `python -m pytest -q -rs tests` | 198 passed, 1 skipped |
| Diff, tag `2.0.0-dev.1` to B (FINAL 7 item 1) | `git diff --name-only 2.0.0-dev.1 4871a68` | exactly the six allowed files: `toybwr/version.py`, the two `_2.0.0` baseline files, and the three `d9dfba5` test files |
| Diff, A^ to B (FINAL 7 item 1 cross-check) | `git diff --name-only 7975a4e^ 4871a68` | `toybwr/version.py` and the two `_2.0.0` baseline files only |
| Diff, B to T (FINAL 6.3, 7 item 1) | `git diff --name-only 4871a68 c477d3b` | `docs/bwr-toy/manual/make_figures.py`, `docs/bwr-toy/manual/make_variants.py`, `toybwr/tests/test_final_baseline_metadata.py` |
| Arrays and data unchanged from B (FINAL 7 item 6) | `git diff --name-only 4871a68 2.0.0 -- toybwr ssga` | `toybwr/tests/test_final_baseline_metadata.py` only: the one pin test file, a new file of 139 lines. No data, baseline, reader, generator or model code changes |
| Branch rule (F-0264) | `git diff --quiet 2de313f9..c477d3b -- .devteam/bwr-toy-model .devteam/sexual-selection-ga` | empty |

The full model-side suite has 7 more passes than at `94cc5e7` (390 to 397). They come from the pin test, which adds passing tests only (FINAL 7 item 3).

**Version-gated skips.** All nine skips are gated on the version, by design:

- `toybwr/tests/test_regression.py` (2): the problem triples `problem_BWR-cost` and `problem_BWR-margin` are GA glue; the GA-side reader checks them (SPEC-TECH-001 7.3).
- `toybwr/tests/test_version.py` (5): three cases of the 3.1 table and the `RELEASED_DATA_SHA256` check hold only for 1.x, and one literal is the 1.0.0 identifier.
- `toybwr/tests/test_step_baseline_metadata.py::test_step_baseline_matches_running_version` (1): **the extra 2.0.0 skip** (FINAL 7 item 3, F-0314 item 4). Reason: "checked only while the running version is 2.0.0-dev.1".
- `tests/test_bwr_toy_adapter.py:691` (1): "at 2.x the tag is the version's own baseline".

There is no other new skip.

**SPEC-COMP-M4.9-INTEG v2 7.2 checks at the tag.**

1. **Validity rule (item 1; FINAL v1.4 7 item 6).** I ran, after tagging:

   ```
   git diff --name-only c477d3b 2.0.0 -- toybwr ssga benchmarks tests requirements.txt
   ```

   It printed nothing (exit 0). The list is empty by construction, because the tag commit is `c477d3b`. So the M4.9 integration results recorded on `c477d3b` stand for 2.0.0, and the WT-h and pre-check timings count for 2.0.0 under the same rule.
2. **Same CPGA commit (item 2).** `git ls-remote origin refs/heads/claude/project-thread-iijlec refs/pull/10/head` (read only) gives `8f657667efee7e564e8d437bc19a70f54c65aa90` for both refs. The tip has not moved, so nothing of I-1 to I-5 needs to run again. Item 2 is checked once more just before the Liaison's notice to the CPGA thread (INTEG 7.2).

**Checks I made after tagging:**

- `git cat-file -t 2.0.0` prints `tag`, so the tag is annotated. The tag object is `0c7390d60ecc282feebb0182a8fea927fc247c90`.
- `git rev-parse 2.0.0^{commit}` prints `c477d3b769c110826707e58f1c3e891a25f1bb75`, the commit the checks ran at.
- The branch head is still `c477d3b` and the worktree is still clean. I made no commit.
- I pushed nothing. The branch still has no upstream, and `git ls-remote origin refs/tags/2.0.0` prints nothing.
- I did not change git state in `/home/user/ga`.

**Decision #17.** Pete answered at 12:32Z: option (0), "Accept measured, document it". The eight 764 maps (sets 330 to 335, 339 and 340) are held to their measured per-map V-13 bounds (worst warm 2.2234e-4, flat 1.4665e-4); every other map stays at 1e-4. The tag message cites this, and says the check-in summary drew no objection (the Team Lead's ruling in D-0031). The tag is local and can be moved if that changes.
