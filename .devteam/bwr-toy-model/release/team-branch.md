---
id: REL-BRANCH-001
type: manifest
author_role: release-manager
milestone: M4.12b
version: 5.6
status: in-review
owner: team
inputs: [TASKS-001 v6.2 T-M4.1-5, D-0017, T-M4.4-9, D-0021, T-M4.5-12, D-0024, release/M7-release-plan.md, T-M4.12-14, D-0031, SPEC-COMP-M4.12-FINAL v1.4, SPEC-COMP-M4.9-INTEG v2, log/decisions.md #17, D-0031 v1.1 B4 (T-M4.9-8), D-0032, release/M7-release-plan.md v1.4, D-0036 (T-M4.12b-14), findings/F-0387 (c), tests/T2-bit-identity-D-0036.md, SPEC-COMP-M4.9-INTEG v2, "docs commits 4416000 and 74b4848 (T-M4.8b-13)", build/logs/D-0036-eng/docs-commit-2.txt, "D-0038 (T-M6-2c)", "docs commit 3 d614576 (T-M4.8b-15)", build/logs/D-0038-eng/docs-commit-3.txt, "docs commit 4 7a5a22f (F-0400)", build/logs/D-0038-eng/docs-commit-4.txt, "D-0039 (T-M6-2d)", "docs commit 5 d66ef30", build/logs/D-0039-eng/docs-commit-5.txt]
visible_to: [team-lead, liaison, release-manager, test-engineer, qa-reviewer, engineer, writer, architect]
---

# Team branch record (T-M4.1-5; tags from T-M4.4-9, T-M4.5-12, T-M4.12-14, T-M4.13 and T-M4.12b-14; ready state T-M4.9-8)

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
| `2.0.0-dev.2` | `fe2e536ac59356362ade41896ca0e6da2aa0e8f7` | `bd7a8107cf139d6f5fe258f352f919afd15e2013` | T-M4.13 (D-0035); recorded here under F-0387 (c) | 2026-12-08 |
| `2.0.0` | `40c85f21889bb37e4d1f63ab21a8f2b65e76591e` | `dbafa5964614b95a5d227829987c99d0d2407fb8` (T2) | T-M4.12b-14 (D-0036); moved from `c477d3b` | 2026-12-08 |

*Superseded row (v5.1):* `2.0.0`, tag object `0c7390d60ecc282feebb0182a8fea927fc247c90`, commit `c477d3b769c110826707e58f1c3e891a25f1bb75`, T-M4.12-14 (D-0031), 2026-12-02. I moved the tag on 2026-12-08; see "`2.0.0` moved to T2" below.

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

### `2.0.0` (T-M4.12-14) — superseded by the move to T2

*v5.2 note: this section records the tag as it stood on `c477d3b` until 2026-12-08. The tag now points at T2 (`dbafa59`); the current record is "`2.0.0` moved to T2" below. The checks in this section remain a true record of `c477d3b`, but they no longer describe the `2.0.0` tag.*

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

**Decision #17.** Pete answered at 12:32Z: option (0), "Accept measured, document it". The eight 764 maps (sets 330 to 335, 339 and 340) are held to their measured per-map V-13 bounds (worst warm 2.2234e-4, set 330; worst flat 1.9026e-4, set 333). *(v5 correction: v4 gave the worst flat value as 1.4665e-4. That is set 330's flat value, which the first form of the decision row quoted. The worst flat value is 1.9026e-4, on set 333, as `log/decisions.md` #17 now states and as the manual's Table 12-1 gives. The tag message quotes neither number, so the tag is unaffected.)*; every other map stays at 1e-4. The tag message cites this, and says the check-in summary drew no objection (the Team Lead's ruling in D-0031). The tag is local and can be moved if that changes.

## Ready state of the branch (T-M4.9-8, D-0031 v1.1 B4, D-0032)

I checked the branch on 2026-12-02, after QA's T-M4.8-8 pass (QA-REVIEW-M4.8-docs v1.2: **pass** on `25ca531`) and the Test Engineer's run on `cdbb624` (TEST-RESULTS-2.0.0 v2). I made no commit, moved no tag and pushed nothing.

**Recorded head:** `25ca531a8f428779c6bd8abd68ec02d0d6eaa183` ("D-0032: docs commit 2"). The worktree was clean (`git status --short` printed nothing). This is the head that M7 plan v1.4 step 1 checks.

### Commits after the `2.0.0` tag

`git log --oneline 2.0.0..toybwr-hardening` lists six commits. Each touches only the paths shown.

| Commit | Subject | Files |
|---|---|---|
| `d90131e` | F-0335: the model-side lock explains a bit-identity failure (test code only) | `tests/test_bwr_toy_adapter.py`, `tests/test_bwr_toy_regression.py`, `toybwr/tests/conftest.py`, `toybwr/tests/lock_limits.py`, `toybwr/tests/test_batch_dependence.py`, `toybwr/tests/test_cli.py`, `toybwr/tests/test_isolation.py`, `toybwr/tests/test_physics.py`, `toybwr/tests/test_regression.py`, `toybwr/tests/test_step_baseline_metadata.py`, `toybwr/tests/test_version.py` |
| `f729ca8` | T-M4.9-4: the M4.9 integration tests | `tests/test_cpga_usage_shim.py`, `tests/test_integration_workers.py` |
| `ebc0cc7` | F-0323: `analyze` draws its figures when a problem's medians are all infinite | `benchmarks/analyze.py` |
| `dd78c52` | T-M4.8-7: docs for 2.0.0 | `README.md`, `docs/bwr-toy/manual/build_pdf.py`, `docs/bwr-toy/manual/bwr-toy-manual.md`, `docs/bwr-toy/manual/bwr-toy-manual.pdf`, `docs/bwr-toy/manual/figures/fig-cycle-history.png`, `docs/bwr-toy/manual/figures/fig-kinf-and-power.png`, `docs/bwr-toy/manual/manual.css`, `docs/bwr-toy/report.md`, `docs/bwr-toy/user-guide/bwr-toy-user-guide.md`, `docs/glossary.md` |
| `cdbb624` | B2a (F-0356): decision #17 is final in `test_physics.py` comments | `toybwr/tests/test_physics.py` |
| `25ca531` | D-0032: docs commit 2 | `docs/bwr-toy/manual/bwr-toy-manual.md`, `docs/bwr-toy/manual/bwr-toy-manual.pdf`, `docs/bwr-toy/report.md`, `docs/bwr-toy/user-guide/bwr-toy-user-guide.md`, `docs/glossary.md` |

`git diff --name-only 2.0.0..toybwr-hardening` lists 24 files:

```
README.md
benchmarks/analyze.py
docs/bwr-toy/manual/build_pdf.py
docs/bwr-toy/manual/bwr-toy-manual.md
docs/bwr-toy/manual/bwr-toy-manual.pdf
docs/bwr-toy/manual/figures/fig-cycle-history.png
docs/bwr-toy/manual/figures/fig-kinf-and-power.png
docs/bwr-toy/manual/manual.css
docs/bwr-toy/report.md
docs/bwr-toy/user-guide/bwr-toy-user-guide.md
docs/glossary.md
tests/test_bwr_toy_adapter.py
tests/test_bwr_toy_regression.py
tests/test_cpga_usage_shim.py
tests/test_integration_workers.py
toybwr/tests/conftest.py
toybwr/tests/lock_limits.py
toybwr/tests/test_batch_dependence.py
toybwr/tests/test_cli.py
toybwr/tests/test_isolation.py
toybwr/tests/test_physics.py
toybwr/tests/test_regression.py
toybwr/tests/test_step_baseline_metadata.py
toybwr/tests/test_version.py
```

**Result: every path is one the plan permits** (`toybwr/tests/`, `tests/`, `benchmarks/analyze.py`, `docs/`, `README.md`, `docs/glossary.md`; M7 plan v1.4 step 1, D-0031 v1.1 addendum item 4). No file under `toybwr/` outside `toybwr/tests/` changed. No file under `ssga/`, no data file (`toybwr/data/`, `ssga/data/`), no baseline or stored test set (`toybwr/tests/data/`), no generator (`tests/make_*.py`), no other benchmark script and no `requirements.txt` changed.

### The validity rule after the tag (superseded in v5.2)

*v5.2 note: this rule was anchored at `c477d3b`. Decision #18 changed model code after it (`toybwr/model.py` in `37be9f9`, and the `ssga/reference_ga.py` docstrings in `45b12b1`), so results recorded on `c477d3b` no longer stand for 2.0.0. The rule after T2 is in "`2.0.0` moved to T2" below.*

- **As the rule is written** (INTEG v2 7.2 item 1, FINAL v1.4 7 item 6): `git diff --name-only c477d3b 2.0.0 -- toybwr ssga benchmarks tests requirements.txt` lists nothing, because the tag is on `c477d3b`. This still holds: the `2.0.0` tag object is `0c7390d60ecc282feebb0182a8fea927fc247c90` and `git rev-parse 2.0.0^{commit}` is still `c477d3b769c110826707e58f1c3e891a25f1bb75`.
- **From the tag commit to the head**, as the coordinator asked: `git diff --name-only c477d3b 25ca531 -- toybwr ssga benchmarks tests requirements.txt` lists 14 files: `benchmarks/analyze.py`, the four `tests/` files and the nine `toybwr/tests/` files of the table above. Each is a test file or `benchmarks/analyze.py`. **No model file is listed** (nothing in `toybwr/` outside `toybwr/tests/`, nothing in `ssga/`, no `requirements.txt`).
- These later test and `analyze.py` changes are the ones the Team Lead dispatched after the tag (D-0031 B2, B2a). The integration tests were run on `f729ca8` (I-1, I-2) and I-6 on `ebc0cc7` (Liaison notes D-0031). My own run on the head is below.

### Other ready-state checks

| Check | Command | Result |
|---|---|---|
| History is clean | `git rev-list --merges 2de313f9..HEAD`; `git ls-files` for `__pycache__`, `.pyc`, `.pytest_cache`, `.ipynb_checkpoints` | no merge commits; 44 linear commits since `2de313f9`; no cache or build files tracked; worktree clean |
| Tags present, annotated | `git cat-file -t <tag>`; `git rev-parse <tag>^{commit}` | `1.0.0` → `b1f1c6f`; `2.0.0-dev.1` → `94cc5e7`; `2.0.0` → `c477d3b`; all three are `tag` objects |
| All baselines in `toybwr/tests/data/` | `git ls-files toybwr/tests/data` | `_v0`, `_2.0.0-dev.1` and `_2.0.0`, each `.npz` and `.json` |
| No workspace on the branch (F-0264) | `git diff --quiet 2de313f9..toybwr-hardening -- .devteam` | empty (exit 0) |
| Not pushed | `git rev-parse --abbrev-ref @{upstream}`; `git ls-remote origin refs/heads/toybwr-hardening refs/tags/2.0.0` | no upstream; neither ref on the remote |
| CPGA commit (INTEG 7.2 item 2) | `git ls-remote origin refs/heads/claude/project-thread-iijlec refs/pull/10/head` | both `8f657667efee7e564e8d437bc19a70f54c65aa90`; `main` still `2de313f9` |

### Suites on the recorded head

The Test Engineer's B3 run was on `cdbb624`. `25ca531` changes only docs, but M7 plan v1.4 step 1 asks that the suite pass on the head, so I ran it on a clean export of `25ca531` (`git archive`, no `BWR_*` variables set). Environment: Python 3.13.18, numpy 2.5.3, scipy 1.18.1, Linux x86_64.

| Check | Command | Result |
|---|---|---|
| Identifier | `ssga.bwr_toy.model().version` | `bwr-toy-2.0.0+data.4b40e548443b` |
| Lock, model-side reader | `python -m pytest -q toybwr/tests/test_regression.py` | 18 passed, 2 skipped |
| Lock, GA-side reader (separate process) | `python -m pytest -q tests/test_bwr_toy_regression.py` | 19 passed |
| Full suite, model | `python -m pytest -q -rs toybwr/tests` | 397 passed, 8 skipped |
| Full suite, GA side (with the integration tests) | `python -m pytest -q -rs tests` | 228 passed, 1 skipped (`tests/test_bwr_toy_adapter.py:694`, "at 2.x the tag is the version's own baseline") |

These match the Test Engineer's counts on `cdbb624`. The skips are the same version-gated skips as at the tag; the adapter skip moved from line 691 to 694 with `d90131e`.

## F-0326 sweep and the M5→M6 gate (D-0033, v5.1)

After the D-0033 finder confirmations, I listed every finding whose status is not `closed`:

| Finding | Status | Next step |
|---|---|---|
| F-0144 | escalated | Customer-owned; the Liaison closes it at Pete's sign-off (T-M7-1) |
| F-0146 | deferred | Team Lead ruling; recorded in the lessons appendix |
| F-0355 | deferred | Team Lead ruling; finder confirmed; release notes' follow-up list, item 1 |

F-0266 was closed outright by QA, so it is not on the follow-up list. I closed F-0326. The manifest (v1.1) now shows the open-findings item as met.

**M5→M6 gate (T-M5-7): held under D-0033.** The F-0355 difference from the dispatch's expected list (only F-0144 and F-0146) is reported to the Team Lead in F-0326. I made no repository write; the head is still `25ca531`.

## Control-cell step and the final tag (D-0036, v5.2)

I wrote this part on 2026-12-08, for T-M4.12b-14 and F-0387 (c). Decision #18 corrected the control cells after the first `2.0.0` tag, so the 2.0.0 numbers changed before release. The step went through an internal tag, `2.0.0-dev.2`, and then a new final commit A and T2. I moved the local tag `2.0.0` to T2.

### Commits after `25ca531`

`git log --oneline 25ca531..dbafa59` lists five commits. The history is linear: `git rev-list --merges 2de313f9..dbafa59` prints nothing, and there are 49 commits since `2de313f9`.

| Commit | Subject | Files |
|---|---|---|
| `37be9f9` | T-M4.13-6: commit A of `2.0.0-dev.2`, corrected control cells (decision #18) | `toybwr/model.py`, `toybwr/version.py` |
| `bd7a810` | T-M4.13-7: commit B of `2.0.0-dev.2`, step baseline and test changes (decision #18) | `toybwr/tests/data/bwr_toy_regression_baseline_2.0.0-dev.2.npz` and `.json`, `toybwr/tests/test_control_cells.py`, `toybwr/tests/test_cycle.py`, `toybwr/tests/test_physics.py` |
| `45b12b1` | F-0387 (d): reference_ga docstrings describe the decision #18 control cells | `ssga/reference_ga.py` |
| `48d33fd` | D-0036 P2a item 4: MODEL_VERSION 2.0.0 (final commit A) | `toybwr/version.py` |
| `dbafa59` | T2: final baseline `_2.0.0` regenerated at 48d33fd, pin test updated (decision #18) | `toybwr/tests/data/bwr_toy_regression_baseline_2.0.0.npz` and `.json`, `toybwr/tests/test_final_baseline_metadata.py` |

### `2.0.0-dev.2` (T-M4.13; recorded for F-0387 (c))

I did not create this tag; it was made during T-M4.13 (D-0035). F-0387 (c) found that it had no release record, and the Team Lead ruled in D-0036 that I record it here. I read it from git; I did not change it.

| Item | Value |
|---|---|
| Tag object | `fe2e536ac59356362ade41896ca0e6da2aa0e8f7` (`git cat-file -t` prints `tag`, so it is annotated) |
| Commit | `bd7a8107cf139d6f5fe258f352f919afd15e2013` (commit B of the step) |
| Commit A of the step | `37be9f9` (`toybwr/model.py`, `toybwr/version.py`) |
| Step baseline | `toybwr/tests/data/bwr_toy_regression_baseline_2.0.0-dev.2.npz` and `.json` |
| Decisions cited | #18, #19, #20 |
| Pushed | no (`git ls-remote origin 'refs/tags/*'` prints nothing) |

Tag message, as `git cat-file -p 2.0.0-dev.2` prints it:

```
2.0.0-dev.2: corrected control cells (decisions #18, #19, #20)

Commit A 37be9f9 (model: cells centred on the core centre, blades only on
cells of four assemblies, cell_bladed); commit B bd7a810 (step baseline
_2.0.0-dev.2, V-13 record of the five 764 maps, cell-map regression test,
F-0385 diagnostics test). SPEC-COMP-M4.13-CELLS v1 section 7. Local tag.
```

I did not rerun the step's own checks at `bd7a810`. The Team Lead accepted M4.13 in D-0036, with the step's calculations reproduced by the Test Engineer and QA. The step's numbers are carried unchanged into 2.0.0: T2's baseline is bit-identical to `_2.0.0-dev.2` (below).

### The docstring commit (`45b12b1`, F-0387 (d))

`45b12b1819ed12ce74da0abfc19ecba6bbfe6a56` changes `ssga/reference_ga.py` only (9 lines added, 4 removed). The Team Lead ruled it in before T2 (F-0387 (d)). The Engineer owns the AST compare. As my own spot check, I parsed the file at `bd7a810` and at `45b12b1`, removed the module, class and function docstrings, and compared `ast.dump`: the two are equal. So no code line changed. `ssga/reference_ga.py` also lives on the CPGA branch, so the Liaison's corrected CPGA notice (T-M4.12b-13) names this change.

### `2.0.0` moved to T2 (T-M4.12b-14)

**Old commit.** The tag was on `c477d3b769c110826707e58f1c3e891a25f1bb75`, tag object `0c7390d60ecc282feebb0182a8fea927fc247c90` (T-M4.12-14, D-0031). I saved the old tag text before the move. The old tag object is now unreferenced; I did not prune it.

**New commit.** T2, `dbafa5964614b95a5d227829987c99d0d2407fb8`. It was the branch head when I tagged, and the worktree was clean (`git status --short` printed nothing). Its parent chain is `48d33fd` (final commit A, `MODEL_VERSION` 2.0.0), then `45b12b1` (the docstring commit), then `bd7a810` (commit B of `2.0.0-dev.2`, tagged `2.0.0-dev.2`).

I ran exactly this command (the message is the text below, passed with `-F`):

```
git -C /home/user/ga-team tag -f -a 2.0.0 -F <message file> dbafa5964614b95a5d227829987c99d0d2407fb8
```

Git printed `Updated tag '2.0.0' (was 0c7390d)`.

Tag message:

```
toybwr 2.0.0 (final version, moved to T2, T-M4.12b-14, dispatch D-0036)

Internal tag on the local team branch toybwr-hardening. Not merged to
main, not pushed (decision #12 (2)); it reaches main only through the
single M7 pull request.

Moved from c477d3b (tag object 0c7390d6, T-M4.12-14, D-0031) to T2,
dbafa59, because the 2.0.0 numbers changed before release with the
control-cell correction.

Decisions:
- #17: option (0) "Accept measured, document it". The 764 maps that
  miss 1e-4 are held to their measured per-map V-13 bounds (recorded
  at 2.0.0-dev.2 in bd7a810); every other map stays at 1e-4.
- #18: control cells corrected: cells centred on the core centre
  (central blade; the first quarter-core cell has one node), blades
  only on cells of four assemblies; cell_bladed is new.
- #19: the reference GA and CPGA follow the corrected cells as their
  crossover regions (cell and n_cells keep their names and calls, new
  values; 240 core: 17 -> 22 cells). No GA code change.
- #20: the new measured results are accepted. SDM no longer binds: a
  few random loadings violate SDM, and each also violates bundle power.

Commits since 25ca531 (the head after the old tag):
- 37be9f9: commit A of 2.0.0-dev.2, toybwr/model.py, toybwr/version.py
- bd7a810: commit B of 2.0.0-dev.2 (tag 2.0.0-dev.2), step baseline
  and tests
- 45b12b1: ssga/reference_ga.py docstrings only (F-0387 (d); AST
  equal to bd7a810 with docstrings removed)
- 48d33fd: final commit A, toybwr/version.py only (MODEL_VERSION 2.0.0)
- dbafa59: T2, final baseline _2.0.0 regenerated at 48d33fd (all 218
  arrays bit-identical to _2.0.0-dev.2) and its pin test

MODEL_VERSION 2.0.0; identifier bwr-toy-2.0.0+data.4b40e548443b.

Checks at this commit, on a clean export, no BWR_* set; both readers
select the final baseline _2.0.0:
- lock, model-side reader (toybwr/tests/test_regression.py):
  18 passed, 2 skipped (problem triples; the GA-side reader checks them)
- lock, GA-side reader (tests/test_bwr_toy_regression.py), separate
  process: 19 passed
- full suite: toybwr/tests 406 passed, 8 skipped; tests 228 passed,
  1 skipped (all skips version-gated)
- CPGA refs (git ls-remote origin): both at 8f657667efee7e564e8d437bc19a70f54c65aa90

Validity rule after T2: only toybwr/tests/, tests/,
benchmarks/analyze.py, docs/ and README.md may change after dbafa59.
```

**Bit-identity (the Test Engineer's record).** `tests/T2-bit-identity-D-0036.md` shows that all 218 arrays of the regenerated `_2.0.0.npz` are byte-identical to `_2.0.0-dev.2.npz`, checked before the switch. Only the metadata fields `commit`, `date_utc`, `decision`, `identifier` and `model_version` differ, and all five are in the pin test's `MAY_DIFFER`. I cite this; I did not repeat the comparison.

**Checks I made before the move.** I ran the tests on a clean export of `dbafa59` (`git archive dbafa59 | tar -x` into a scratch folder, no `BWR_*` variables set). Environment: Python 3.13.18, numpy 2.5.3, scipy 1.18.1, Linux x86_64.

| Check | Command | Result |
|---|---|---|
| Branch head | `git rev-parse toybwr-hardening` | `dbafa5964614b95a5d227829987c99d0d2407fb8` |
| Version | `python -c "import toybwr.version as v; print(v.MODEL_VERSION)"` | `2.0.0` |
| Identifier | `ssga.bwr_toy.model().version` | `bwr-toy-2.0.0+data.4b40e548443b` (unchanged from the old tag: the data hashes did not change) |
| Shim identity | `ssga.bwr_toy.ToyBWR is toybwr.ToyBWR` | `True` |
| Baseline chosen, model-side reader | `toybwr.tests.test_regression.BASELINE` | `toybwr/tests/data/bwr_toy_regression_baseline_2.0.0` |
| Baseline chosen, GA-side reader | `test_bwr_toy_regression.BASELINE` | `toybwr/tests/data/bwr_toy_regression_baseline_2.0.0` |
| Lock, model-side reader | `python -m pytest -q toybwr/tests/test_regression.py` | 18 passed, 2 skipped |
| Lock, GA-side reader (separate process) | `python -m pytest -q tests/test_bwr_toy_regression.py` | 19 passed |
| Full suite, model | `python -m pytest -q -rs toybwr/tests` | 406 passed, 8 skipped |
| Full suite, GA side | `python -m pytest -q -rs tests` | 228 passed, 1 skipped |
| Branch rule (F-0264) | `git diff --quiet 2de313f9..dbafa59 -- .devteam` | empty |
| CPGA commit (INTEG 7.2 item 2) | `git ls-remote origin refs/heads/claude/project-thread-iijlec refs/pull/10/head` | both `8f657667efee7e564e8d437bc19a70f54c65aa90`; `main` still `2de313f9` |

These counts match the Test Engineer's T2 record. The skips are all gated on the version:

- `toybwr/tests/test_regression.py:284` (2): the problem triples `problem_BWR-cost` and `problem_BWR-margin`; the GA-side reader checks them.
- `toybwr/tests/test_version.py` (5): three cases at line 130, one at 155 and one at 225, all for model version 1 only.
- `toybwr/tests/test_step_baseline_metadata.py:101` (1): applies only to an intermediate development version.
- `tests/test_bwr_toy_adapter.py:694` (1): "at 2.x the tag is the version's own baseline".

The skip reasons now use plain wording (for example "applies to model version 1 only"). The tests that skip are the same as at the old tag.

**Checks I made after the move:**

- `git cat-file -t 2.0.0` prints `tag`; the new tag object is `40c85f21889bb37e4d1f63ab21a8f2b65e76591e`.
- `git rev-parse 2.0.0^{commit}` prints `dbafa5964614b95a5d227829987c99d0d2407fb8`, the commit the checks ran at.
- The four tags are `1.0.0` → `b1f1c6f`, `2.0.0-dev.1` → `94cc5e7`, `2.0.0-dev.2` → `bd7a810`, `2.0.0` → `dbafa59`. All are annotated.
- The branch head is still `dbafa59`, and the worktree is still clean. I made no commit.
- I pushed nothing. The branch has no upstream, and `git ls-remote origin 'refs/tags/*' refs/heads/toybwr-hardening` prints nothing.
- I did not change git state in `/home/user/ga`.

### The validity rule after T2

The old rule, anchored at `c477d3b`, no longer holds. `git diff --name-only c477d3b dbafa59 -- toybwr ssga benchmarks tests requirements.txt` lists `toybwr/model.py` and `ssga/reference_ga.py`, as well as test files and `benchmarks/analyze.py`. So the M4.9 integration and timing results recorded on `c477d3b` do not stand for 2.0.0. The Engineer reruns them on T2 (D-0036 P2d), and the Test Engineer reruns WT-g on T2 (P2e).

**The rule from T2 on** (D-0036 T-M4.12b-14; the coordinator cites plan v6.5, which I was not given): after `dbafa59`, only these paths may change:

- `toybwr/tests/`
- `tests/`
- `benchmarks/analyze.py`
- `docs/`
- `README.md`

The check is:

```
git diff --name-only dbafa59 <head> | grep -v -E '^(toybwr/tests/|tests/|benchmarks/analyze\.py$|docs/|README\.md$)'
```

It must print nothing. At the tag it prints nothing, because the head is `dbafa59` (`git diff --name-only 2.0.0 HEAD` lists no file). Any other path changed after T2 goes to the Team Lead first. The docs commit (T-M4.8b-13) falls inside the rule.

**Provisional items.** None. Decisions #17 to #20 are all logged and cited in the tag message. The tag is local and can be moved again if a later decision changes a number.

## Docs commits after T2 (T-M4.8b-13, v5.3)

I recorded these on 2026-12-08.  I made no commit, moved no tag and pushed nothing.  The Engineer made both commits.

| Commit | Parent | Subject | Files |
|---|---|---|---|
| `441600022938b27a65e1cd4452d928ee3586d377` | `dbafa59` | T-M4.8b-13: docs for the final 2.0.0 (decision #18 control cells) | 12 files under `docs/`: the manual (`.md`, `.pdf`), Figures 1 to 4, `make_figures.py`, `make_variants.py`, the presentation `README.md`, the programmer's manual (added), the user guide and the glossary |
| `74b48487761de215bf33b86a53bd58a71e880a27` | `4416000` | T-M4.8b-13: follow-up docs (Appendix B timing, review fixes, programmer's manual row) | `README.md` (the programmer's-manual row) and 9 files under `docs/`: the manual (`.md`, `.pdf`), Figures 1 and 4 (new hatching), the two figure scripts, the programmer's manual, the user guide and the glossary |

**Head after these two commits:** `74b48487761de215bf33b86a53bd58a71e880a27` (superseded as the final head by docs commit 3, below).  The tag `2.0.0` stays on `dbafa59`.  The worktree was clean.

**Checks at `74b4848`.**

| Check | Command | Result |
|---|---|---|
| Validity rule after T2 | `git diff --name-only dbafa59 74b4848 \| grep -v -E '^(toybwr/tests/\|tests/\|benchmarks/analyze\.py$\|docs/\|README\.md$)'` | prints nothing: only `README.md` and `docs/` files changed after the tag |
| Lock, model-side reader | `python -m pytest -q toybwr/tests/test_regression.py` (clean export of `74b4848`, no `BWR_*`) | 18 passed, 2 skipped |
| Lock, GA-side reader (separate process) | `python -m pytest -q tests/test_bwr_toy_regression.py` | 19 passed |
| Full suite, model | `python -m pytest -q toybwr/tests` | 406 passed, 8 skipped |
| Full suite, GA side | `python -m pytest -q tests` | 228 passed, 1 skipped |
| Identifier | `python -m toybwr --version` | `bwr-toy-2.0.0+data.4b40e548443b` |
| History | `git rev-list --merges 2de313f9..74b4848`; `git rev-list --count 2de313f9..74b4848` | no merge; 51 commits |
| Branch rule (F-0264) | `git diff --quiet 2de313f9..74b4848 -- .devteam` | empty |
| Not pushed | `git ls-remote origin refs/heads/toybwr-hardening 'refs/tags/*'`; `git rev-parse --abbrev-ref @{upstream}` | neither on the remote; no upstream |
| CPGA commit (INTEG 7.2 item 2) | `git ls-remote origin refs/heads/claude/project-thread-iijlec refs/pull/10/head` | both `8f657667efee7e564e8d437bc19a70f54c65aa90`; `main` still `2de313f9` |

The suite counts equal those at the tag, as expected: the two docs commits change no code or test.

## Docs commit 3 (T-M4.8b-15, D-0038, v5.4)

I recorded this on 2026-12-08.  I made no commit, moved no tag and pushed nothing.  The Engineer made the commit; the record is `build/logs/D-0038-eng/docs-commit-3.txt`.

| Commit | Parent | Subject | Files |
|---|---|---|---|
| `d6145761b45681f285f291436952349038a13e4b` | `74b4848` | T-M4.8b-15: docs commit 3 (manual restructure; programmer's manual source appendices) | 18 files under `docs/`.  The manual (`.md`, `.pdf`, `build_pdf.py`) is restructured under decision #21.  The presentation `README.md` now points to Appendix H.  The user guide gets a spelling fix.  The programmer's manual (`.md`) gains line citations under decision #22.  Added for #22: the programmer's manual PDF, its `build_pdf.py`, `make_listings.py`, `check_citations.py`, Appendices A to G and the symbol table under `appendices/` |

**Head after this commit:** `d6145761b45681f285f291436952349038a13e4b` (superseded as the final head by docs commit 4, below).  The tag `2.0.0` stays on `dbafa59`.  The worktree was clean.

**Checks at `d614576`.**

| Check | Command | Result |
|---|---|---|
| Validity rule after T2 | `git diff --name-only dbafa59 d614576 \| grep -v -E '^(toybwr/tests/\|tests/\|benchmarks/analyze\.py$\|docs/\|README\.md$)'` | prints nothing |
| Lock, model-side reader | `python -m pytest -q toybwr/tests/test_regression.py` (clean export of `d614576`, no `BWR_*`) | 18 passed, 2 skipped |
| Lock, GA-side reader (separate process) | `python -m pytest -q tests/test_bwr_toy_regression.py` | 19 passed |
| Full suite, model | `python -m pytest -q toybwr/tests` | 406 passed, 8 skipped |
| Full suite, GA side | `python -m pytest -q tests` | 228 passed, 1 skipped |
| Listings equal the tag | `python -I docs/bwr-toy/programmers-manual/make_listings.py --repo /home/user/ga-team --check` (on the export) | 8 files, 0 differ |
| Citations | `python -I docs/bwr-toy/programmers-manual/check_citations.py` (on the export) | 32 step rows, 0 table failures; 325 citations, 0 failures |
| History | `git rev-list --merges 2de313f9..d614576`; `git rev-list --count 2de313f9..d614576` | no merge; 52 commits |
| Branch rule (F-0264) | `git diff --quiet 2de313f9..d614576 -- .devteam` | empty |
| Not pushed | `git ls-remote origin refs/heads/toybwr-hardening 'refs/tags/*'`; `git rev-parse --abbrev-ref @{upstream}` | neither on the remote; no upstream |
| CPGA commit (INTEG 7.2 item 2) | `git ls-remote origin refs/heads/claude/project-thread-iijlec refs/pull/10/head` | both `8f657667efee7e564e8d437bc19a70f54c65aa90`; `main` still `2de313f9` |

## Docs commit 4 (F-0400, v5.5)

I recorded this on 2026-12-08.  I made no commit, moved no tag and pushed nothing.  The Engineer made the commit; the record is `build/logs/D-0038-eng/docs-commit-4.txt`.

| Commit | Parent | Subject | Files |
|---|---|---|---|
| `7a5a22ff3bc87d3743f911ad1d74ae996d3fdcab` | `d614576` | Docs commit 4 (F-0400): clickable citations in the programmer's manual PDF | `docs/bwr-toy/programmers-manual/bwr-toy-programmers-manual.md`, `build_pdf.py` and `bwr-toy-programmers-manual.pdf` |

**Head after this commit:** `7a5a22ff3bc87d3743f911ad1d74ae996d3fdcab` (superseded as the final head by docs commit 5, below).  The tag `2.0.0` stays on `dbafa59`.  The worktree was clean.

**Checks at `7a5a22f`.**

| Check | Command | Result |
|---|---|---|
| Validity rule after T2 | `git diff --name-only dbafa59 7a5a22f \| grep -v -E '^(toybwr/tests/\|tests/\|benchmarks/analyze\.py$\|docs/\|README\.md$)'` | prints nothing |
| Lock, model-side reader | `python -m pytest -q toybwr/tests/test_regression.py` (clean export of `7a5a22f`, no `BWR_*`) | 18 passed, 2 skipped |
| Lock, GA-side reader (separate process) | `python -m pytest -q tests/test_bwr_toy_regression.py` | 19 passed |
| Full suite, model | `python -m pytest -q toybwr/tests` | 406 passed, 8 skipped |
| Full suite, GA side | `python -m pytest -q tests` | 228 passed, 1 skipped |
| Listings equal the tag | `python -I docs/bwr-toy/programmers-manual/make_listings.py --repo /home/user/ga-team --check` (on the export) | 8 files, 0 differ |
| Citations | `python -I docs/bwr-toy/programmers-manual/check_citations.py` (on the export) | 326 citations, 0 failures |
| PDF bookmarks | `pypdf` outline count | programmer's manual 28; user manual 0 (unchanged) |
| History | `git rev-list --merges 2de313f9..7a5a22f`; `git rev-list --count 2de313f9..7a5a22f` | no merge; 53 commits |
| Branch rule (F-0264) | `git diff --quiet 2de313f9..7a5a22f -- .devteam` | empty |
| Not pushed | `git ls-remote origin refs/heads/toybwr-hardening 'refs/tags/*'`; `git rev-parse --abbrev-ref @{upstream}` | neither on the remote; no upstream |
| CPGA commit (INTEG 7.2 item 2) | `git ls-remote origin refs/heads/claude/project-thread-iijlec refs/pull/10/head` | both `8f657667efee7e564e8d437bc19a70f54c65aa90`; `main` still `2de313f9` |

## Docs commit 5 and the T-M7-2 dry run (D-0039, v5.6)

I recorded this on 2026-12-08.  I made no commit, moved no tag and pushed nothing.  The Engineer made the commit; the record is `build/logs/D-0039-eng/docs-commit-5.txt`.  It carries Pete's decision #23, "Sign off, rebuild slides in PR".

| Commit | Parent | Subject | Files |
|---|---|---|---|
| `d66ef300c08bfec59645f1438afe535d6664e4af` | `7a5a22f` | Docs commit 5 (T-M6-6): presentation rebuilt on 2.0.0 | 15 files under `docs/bwr-toy/presentation/`: the README, `build_slides.py`, `make_slide_figures.py`, `narration.md`, the slides PDF (13 pages, 2,091,893 bytes), the MP4 (22,011,062 bytes, 581.53 s), seven changed figures, `fig-pbpr.png` added and `fig-mflcpr.png` deleted |

**Final head:** `d66ef300c08bfec59645f1438afe535d6664e4af`.  The tag `2.0.0` stays on `dbafa59`.  The worktree was clean.

**Checks at the final head.**

| Check | Command | Result |
|---|---|---|
| Validity rule after T2 | `git diff --name-only dbafa59 d66ef30 \| grep -v -E '^(toybwr/tests/\|tests/\|benchmarks/analyze\.py$\|docs/\|README\.md$)'` | prints nothing |
| Lock, model-side reader | `python -m pytest -q toybwr/tests/test_regression.py` (clean export of `d66ef30`, no `BWR_*`) | 18 passed, 2 skipped |
| Lock, GA-side reader (separate process) | `python -m pytest -q tests/test_bwr_toy_regression.py` | 19 passed |
| Full suite, model | `python -m pytest -q toybwr/tests` | 406 passed, 8 skipped |
| Full suite, GA side | `python -m pytest -q tests` | 228 passed, 1 skipped |
| History | `git rev-list --merges 2de313f9..d66ef30`; `git rev-list --count 2de313f9..d66ef30` | no merge; 54 commits |
| Branch rule (F-0264) | `git diff --quiet 2de313f9..d66ef30 -- .devteam` | empty |
| Tags | `git tag -l`; `git rev-parse 2.0.0^{commit}` | `1.0.0`, `2.0.0`, `2.0.0-dev.1`, `2.0.0-dev.2`; `2.0.0` → `dbafa59` |
| Not pushed | `git ls-remote origin refs/heads/toybwr-hardening 'refs/tags/*'`; `git rev-parse --abbrev-ref @{upstream}` | neither on the remote; no upstream |
| CPGA commit (INTEG 7.2 item 2) | `git ls-remote origin refs/heads/claude/project-thread-iijlec refs/pull/10/head` | both `8f657667efee7e564e8d437bc19a70f54c65aa90`; `origin/main` still `2de313f9` |

**T-M7-2 dry run.**  I ran the merge `--no-ff` of `toybwr-hardening` into `claude/project-thread-grcbyg` (`104093a`) in a scratch clone only.  It is clean.  The pull request's product diff against `2de313f9` is 93 files, equal to `git diff 2de313f9 d66ef30`.  The `.devteam/sexual-selection-ga` diff is empty.  The merge base is `00dad94`, not `2de313f9`, and the local `main` ref is stale at `00dad94` (F-0405).  The manifest v2.5, section 9, gives the file lists and the trim.

