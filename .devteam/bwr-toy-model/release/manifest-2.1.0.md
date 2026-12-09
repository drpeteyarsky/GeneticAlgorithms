---
id: REL-MANIFEST-2.1.0
type: manifest
author_role: release-manager
milestone: MC-01 (MX5)
version: 1.0
status: approved
owner: team
inputs: ["D-0047 (T-MC01-8b)", "log/decisions.md rows 27 to 30", tests/TEST-RESULTS-2.1.0.md (v1.4), maintenance/cycles/MC-01.md (v10), release/manifest.md (2.0.0, v2.5, for form), "repository head 119ea0c, code commit c3b975a", "D-0048 (T-MC01-8d)", findings/F-0692.md, "D-0048 (T-MC01-8c)", release/release-notes-2.1.0.md (v6), release/CHANGELOG.md (v2), release/release-notes.md (2.0.0, v2.4), findings/F-0677.md, "D-0047 (T-MC01-8a)", findings/F-0552.md]
visible_to: [team-lead, liaison, release-manager, qa-reviewer]
---

# Release manifest 2.1.0

I started this manifest at T-MC01-8a (D-0047) for the maintenance release 2.1.0 of the toy BWR model (cycle MC-01, a minor release), and updated it at T-MC01-8c and T-MC01-8d (D-0048). This version (1.0, T-MC01-8b) is final: it records the customer's sign-off, the full commit list, the tag and the checklist.

*v1.0 (2026-12-09, T-MC01-8b): final. Adds sections 0, 1a, 1b, 4 (filled), 5 and 6. Sections 2 to 3 are as in v0.3.*

## 0. Verdict

**Ready to deliver.** Pete signed off 2.1.0 (decision #30, 2026-12-09 00:05Z): "Sign off and open the PR". The three escalations are closed by his decisions #27 to #29 (F-0409, F-0439, F-0441). Every checklist item in section 4 passes. The findings not closed are deferred by the Team Lead with a recorded place (section 6). I tagged `2.1.0` on the code commit `c3b975a`, locally. The push and the pull request are the Liaison's.

## 1. What is released

| Item | Value |
|---|---|
| Product | Toy BWR core model, package `toybwr`, with the GA-side name `ssga.bwr_toy` |
| Version | `2.1.0` (`MODEL_VERSION` in `toybwr/version.py` at `c3b975a`) |
| Change | 40-type fuel-type library (4.2 to 4.9 wt% U-235 in 0.1 steps; Gd2O3 none, 2, 4, 6, 8 wt% in 12 rods, decision #25); per-problem selection of fresh types (`fresh_types=`, `--fresh-types`, `"all"`); an 11-step depletion window when a library type is chosen (decision #26); manual Appendix J (the library and its basis) and updated guide, programmer's manual, glossary, release notes and changelog |
| Default problem | Bit-identical to 2.0.0 on all three cores; only the identifier changes (TEST-RESULTS-2.1.0 MC-2f, MC-R3c, MC-R4) |
| Identifier (240 core) | `bwr-toy-2.1.0+data.2516412fdf24`; a choice adds a `.types.` part (e.g. `…types.60c2dbcdee2c` for E45G4, E46G4) |
| Package type | Codebase, delivered as one pull request into `main` |
| Repository | `/home/user/GeneticAlgorithms` |
| Branch | `claude/project-thread-gibxdl` (pushed up to `119ea0c` before this run; the tag is not pushed) |
| Base | `dbd6484` (merge of PR #17; the 2.0.0 reference for this cycle, as no `2.0.0` tag exists in this clone) |
| Code commit (tag `2.1.0`) | `c3b975a26c0c4b2bae5da761a1bc9027dd80c9f7` (T-MC01-3i) |
| Final head | `119ea0ce2b52ed735d0668416a888fe7e8ec86c7` (T-MC01-8d) |
| Release notes and changelog | `docs/bwr-toy/release-notes-2.1.0.md`, `docs/bwr-toy/CHANGELOG.md` (with `docs/bwr-toy/release-notes-2.0.0.md` beside them) |

**Shipped files.**
- Product: `toybwr/` (model, checks, command line, version, data files for the 240, 560 and 764 cores with the library, tests, regression baseline `_2.1.0`); the GA-side data copies `ssga/data/bwr_toy_data*.json` (three files).
- Tests: `toybwr/tests/`, `tests/test_bwr_toy_fresh_types.py`, `tests/make_bwr_adversarial_set.py` (F-0550).
- General docs: `docs/bwr-toy/manual/bwr-toy-manual.pdf`, `docs/bwr-toy/programmers-manual/bwr-toy-programmers-manual.pdf` (listings pinned to `c3b975a`), `docs/bwr-toy/user-guide/bwr-toy-user-guide.md`.
- Glossary: `docs/glossary.md` (manual Appendix I, guide Appendix G).
- Release notes and changelog: as in the table.
- Size: `git diff --shortstat dbd6484 119ea0c`: 47 files, 8705 insertions, 2508 deletions (toybwr 13, ssga 3, tests 2, docs 29).

## 1a. Commits

17 commits from the base `dbd6484` to the head `119ea0c`, linear (no merge commit). "Touches" is the top-level folders the commit changes.

| # | Commit | Task | What it does | Touches | Size |
|---|---|---|---|---|---|
| 1 | `8557ff9` | T-MC01-3 (A) | Fuel-type library and `fresh_types` selection; version 2.1.0 | `toybwr/`, `ssga/data/` | 10 files, +3639 −41 |
| 2 | `394194e` | T-MC01-3 (B) | Regression baseline `_2.1.0` (lock switch) | `toybwr/tests/` | 2 files, +687 |
| 3 | `9c10cb3` | T-MC01-3 | Tests T-1 to T-17 and the library figures | `toybwr/tests/`, `tests/`, `docs/` | 13 files, +530 −4 |
| 4 | `c666cc5` | T-MC01-3b | Listings pinned to `9c10cb3` | `docs/` | 9 files, +2349 −2136 |
| 5 | `ea9583a` | T-MC01-3c | Spec v1.2 messages and checks | `toybwr/` | 3 files, +29 −8 |
| 6 | `5bd114a` | T-MC01-3c | Listings pinned to `ea9583a` | `docs/` | 9 files, +653 −646 |
| 7 | `517b1d2` | T-MC01-3d | F-0486 message, F-0501 comment | `toybwr/` | 3 files, +23 −2 |
| 8 | `faa1018` | T-MC01-3d | Listings pinned to `517b1d2` | `docs/` | 9 files, +469 −464 |
| 9 | `2a4b439` | T-MC01-3e | Docs for 2.1.0 (manual Appendix J, guide, glossary) | `docs/` | 8 files, +767 −243 |
| 10 | `a440f31` | T-MC01-3h | F-0550: adversarial-set generator uses the bladed cold rule | `tests/` | 1 file, +14 −5 |
| 11 | **`c3b975a`** | T-MC01-3i (G) | **Code commit, tag `2.1.0`.** Depletion window N = 11 for a library choice (decision #26); F-0564 hint | `toybwr/` | 3 files, +190 −15 |
| 12 | `b7e5288` | T-MC01-3i (H) | Listings pinned to `c3b975a` | `docs/` | 9 files, +1557 −1532 |
| 13 | `72096bf` | T-MC01-3j | Docs for the depletion window | `docs/` | 7 files, +328 −237 |
| 14 | `cf839e9` | T-MC01-3k | Docs fixes F-0650, F-0660, F-0665, F-0666 | `docs/` | 5 files, +17 −12 |
| 15 | `66ecb11` | T-MC01-8a | Release notes and changelog (section 2) | `docs/` | 2 files, +122 |
| 16 | `8ff8855` | T-MC01-8c | Release-notes pointers, F-0677 (section 2a) | `docs/` | 5 files, +249 −4 |
| 17 | `119ea0c` | T-MC01-8d | Presentation `CHANGES.md` stays in the workspace, F-0692 (section 2b) | `docs/` | 1 file, −77 |

**Validity rule after the code commit.** `git diff --name-only c3b975a 119ea0c` lists only files under `docs/`. So the code, tests and data at the head are those of the tag.

## 1b. Tag

| Tag | Tag object | Commit | Message | State |
|---|---|---|---|---|
| `2.1.0` | `e1ebd01a42948afd30e0dd0c9a3947a6415cc3a2` | `c3b975a26c0c4b2bae5da761a1bc9027dd80c9f7` | "toybwr 2.1.0: fuel-type library" | Annotated, local, not pushed (the Liaison pushes it) |

As 2.0.0 was tagged on its code commit `dbafa59`, 2.1.0 is tagged on its code commit; the docs commits after it are reachable from the branch. If the tag cannot be pushed, the release is commit `c3b975a26c0c4b2bae5da761a1bc9027dd80c9f7`. The remote held no tags when I checked (`git ls-remote --tags origin`: empty).

## 2. Release notes commit (T-MC01-8a, F-0552)
- Commit `66ecb11ad830d5261a35baf5ac6b8d99006750f1`, "MC-01 T-MC01-8a: release notes and changelog for 2.1.0", parent `cf839e9` (T-MC01-3k). It holds only the two files below.
- `docs/bwr-toy/release-notes-2.1.0.md`: from `release/release-notes-2.1.0.md` v5, frontmatter stripped, no other change.
- `docs/bwr-toy/CHANGELOG.md`: from `release/CHANGELOG.md` v1, frontmatter stripped, no other change.
- Neither file holds `PENDING`.
- F-0677 (minor, Writer): workspace paths in the changelog's and notes' pointers to other release notes. Fixed by the next commit; closed at T-MC01-8c.

## 2a. Pointer fix commit (T-MC01-8c, F-0677)
- Commit `8ff88558c2d085109f6bda92d341fe6101df2bc3`, "MC-01 T-MC01-8c: release-notes pointers (F-0677)", parent `66ecb11`. It holds only the five files below, all under `docs/`, each the workspace text with the frontmatter stripped; none starts with `---` or holds `PENDING`.
- `docs/bwr-toy/CHANGELOG.md`: from `release/CHANGELOG.md` v2.
- `docs/bwr-toy/release-notes-2.1.0.md`: from `release/release-notes-2.1.0.md` v6.
- `docs/bwr-toy/release-notes-2.0.0.md` (new): from `release/release-notes.md` (2.0.0) v2.4.
- `docs/bwr-toy/presentation/README.md`: from the workspace presentation folder. (The commit also added the presentation `CHANGES.md`; it is a workspace record and was removed at T-MC01-8d, F-0692.)
- Every file pointer in the changelog and the 2.1.0 notes names a file that `git ls-files` lists outside `.devteam/` (F-0677 Confirmation).
- F-0692 (minor): the committed presentation `CHANGES.md` said it is a workspace record that does not ship. Removed by the next commit; closed at T-MC01-8d.

## 2b. Removal commit (T-MC01-8d, F-0692)
- Commit `119ea0ce2b52ed735d0668416a888fe7e8ec86c7`, "MC-01 T-MC01-8d: presentation CHANGES.md stays in the workspace (F-0692)", parent `8ff8855`. It only deletes `docs/bwr-toy/presentation/CHANGES.md` (`git diff --stat 8ff8855..HEAD`: one file, 77 deletions).
- The workspace copy `.devteam/bwr-toy-model/docs/bwr-toy/presentation/CHANGES.md` is kept. No repository file links to the removed path.

## 3. Sign-off copy
- Folder: `/mnt/project-files/bwr-toy-model/signoff-2.1.0/`.
- Redone at T-MC01-8d from the repository head `119ea0ce2b52ed735d0668416a888fe7e8ec86c7` with `git show HEAD:<path>` (committed content, not the working tree). I re-read the folder 10 s after writing; `sha256sum -c SHA256SUMS` gave OK for all six files. The blobs and SHA-256 values are the same as at T-MC01-8c (`8ff8855`): the 8d commit changes none of the six files.

| File in the folder | Repository path | Git blob | SHA-256 |
|---|---|---|---|
| `bwr-toy-manual.pdf` | `docs/bwr-toy/manual/bwr-toy-manual.pdf` | `bf46fe5` | `0c983bf56b02d03ea7ebf3ae409fdab93234c172e8bf2a1f923cd0ad8003b6cb` |
| `bwr-toy-programmers-manual.pdf` | `docs/bwr-toy/programmers-manual/bwr-toy-programmers-manual.pdf` | `47271e8` | `80c787c34759a69e2e246a7d7f3109bab8bf92eb3730a6e48b6391b0ed95cc43` |
| `bwr-toy-user-guide.md` | `docs/bwr-toy/user-guide/bwr-toy-user-guide.md` | `435e685` | `094824754b83731650a6aec2aac096c28ce5a1d7de4b2a22e9d6370f53c25b0d` |
| `glossary.md` | `docs/glossary.md` | `40a0a2c` | `7701c81c5a0f31dfac13787c23eaff7c5a82619c2009ae45d27580451b463fb3` |
| `release-notes-2.1.0.md` | `docs/bwr-toy/release-notes-2.1.0.md` | `9f7e598` | `7b64ffc7140518873cf42c9e0519e8484cc0545788053a9ab3c64e9e8fd46472` |
| `CHANGELOG.md` | `docs/bwr-toy/CHANGELOG.md` | `c613889` | `c8a70fe3bd9c2f6f284cadbb8c4ef28c536ac8b84be5a273ccc0345046911c12` |

- If a later check reopens a finding, or a fix changes any of the six files, this copy is redone on the new head and this section is updated.

## 4. Checklist (maintenance release, B10; filled at T-MC01-8b)

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | No open findings in the cycle; deferrals have a recorded decision | pass | MC-01 v10: every cycle finding closed except those in section 6, which the Team Lead deferred with a place (queue, backlog, presentation) or ruled moot. F-0552 and F-0660 closed at 4g; F-0677 at 8c; F-0692 at 8d. F-0409, F-0439, F-0441 closed by decisions #27 to #29. F-0406 to F-0408 close with decision #30. |
| 2 | All tests pass | pass | TEST-RESULTS-2.1.0 (D-0046 4f) at `72096bf`, code as `c3b975a`: `toybwr/tests` **499 passed, 9 skipped**; `tests` **275 passed, 1 skipped**; model suite without `ssga` 499/9; pinned tests 88/7 and 147/1. Only `docs/` changed after `72096bf` (4g row 3; my check to `119ea0c`), so the counts stand at the head. |
| 3 | Regression scope (A14.6) ran | pass | MC-01 regression scope items 1 to 11: full suites (above); default problem bit-identical to 2.0.0 on all three cores (765 arrays MC-2f, 218 baseline arrays MC-R3c, command-line text MC-R4); N = 7 problems bit-identical to `a440f31` (369/369, MC-7b); `ssga/*.py` and benchmarks unchanged since `dbd6484` (MC-R2h); generators run (MC-R2f); `make_listings.py --check` 0 differ and `check_citations.py` 356/0 (MC-6d). |
| 4 | Every fixed item confirmed by its finder | pass | Per MC-01 v8 to v10 and TEST-RESULTS-2.1.0 4g: each closure above is recorded by its finder. F-0677 and F-0692 (mine) confirmed by me at 8c and 8d. |
| 5 | QA verdicts | pass | MC-01 v8: QA passes with fixes (CALC-019 reproduced, `check_citations` 356/0); the fixes closed in D-0047 and D-0048. I did not read the QA reviews themselves. |
| 6 | Beta walkthroughs | pass | MC-01 v8: the Beta reports all six use cases succeed (beta-MC01-7b); Beta 7c rechecked the touched use cases after the docs fixes (MC-01 v9). |
| 7 | Docs match this version; changelog updated | pass | 4g: counts in the docs equal the runs (F-0660 closed); release notes and changelog committed, no frontmatter, no `PENDING`; every pointer names a tracked file. Listings pinned to `c3b975a` (MC-6d). |
| 8 | Glossary appendix included | pass | `docs/glossary.md` (in the sign-off copy, section 3); manual Appendix I, guide Appendix G. |
| 9 | Calc notebooks included (reproduced ones marked) | pass | In the workspace `build/calcs/` (section 5; not yet committed). |
| 10 | Literature review included | pass | In the workspace `research/` (section 5; the MC-01 addendum not yet committed). |
| 11 | Docstrings present (per QA) | pass | Per QA's pass in MC-01 v8; no QA finding on docstrings is open. |
| 12 | Shortcut ledger complete | pass | `git grep -n "shortcut:" c3b975a -- toybwr` finds no marker, so the ledger is empty. The release notes' Known limitations list the assumed library values, and point to the 2.0.0 limitations. |
| 13 | No secrets or test credentials | pass | A search of the added lines in `git diff dbd6484 119ea0c` for keys, tokens, passwords and private-key headers finds nothing. |
| 14 | Parked items back in the queue | pass | Section 6. |
| 15 | Workspace location recorded (A14.9) | pass | Section 5. |
| 16 | MX5 sign-off confirmed by Liaison | **pass** | Decision #30 (2026-12-09 00:05Z, decision card): "Sign off and open the PR", on the package in `signoff-2.1.0/` at head `119ea0c`. The sign-off copy still checks: `sha256sum -c SHA256SUMS` OK for all six files on 2026-12-09, and each SHA-256 equals `git show 119ea0c:<path>`. `SHA256SUMS` itself has SHA-256 `6479e7c5eec6c63a2501b9fc152581928236bb7101e13123935bad81db997a5a`. |

## 5. Supporting material and workspace (A14.9)

- **Workspace.** The team record is `.devteam/bwr-toy-model/` in the repository `/home/user/GeneticAlgorithms`. Its 2.0.0 part is tracked on the branch (1074 files at `119ea0c`). **The MC-01 part is not committed:** at `119ea0c`, `git status` shows the cycle's findings, dispatches, calc notebooks, reviews, test records, `maintenance/`, `research/literature-addendum-02.md` and this manifest as untracked, and several 2.0.0 workspace files as modified. Whether they go into the pull request is the Liaison's call; the shipped product and docs do not depend on them. The sign-off copy is `/mnt/project-files/bwr-toy-model/signoff-2.1.0/`.
- **Calc notebooks** (`build/calcs/`, new this cycle): CALC-017 (library generator; the regression scope requires QA's rerun with byte-identical data), CALC-018 (decoder cap study, F-0580), CALC-019 (depletion window; **QA-reproduced**, MC-01 v8). The 2.0.0 notebooks are as listed in the 2.0.0 manifest, section 5.
- **Literature review** (`research/`): `literature-addendum-02.md` (RES-LIT-003, v1.2) for the library scaling, with QA-CIT-005; the 2.0.0 review and addenda unchanged.

## 6. Open items carried

| Item | State | Where |
|---|---|---|
| F-0636 GA-side test for T-26 (`python -m ssga.bwr_toy --fresh-types ALL`) | deferred, queue (S) | Checked by hand at each run (MC-7i, pass); no test in `tests/` yet |
| F-0464 (presentation) | deferred | Next presentation rebuild |
| F-0672 "at least 880 EFPD" in the 2.0.0 presentation | deferred with F-0464 | README stop-gap (Writer 6g); slides, narration and video at the next rebuild |
| F-0413 | deferred, backlog | Backlog (MC-01 Outcome) |
| F-0585 | moot (Team Lead) | No action |

No finding is raised by this run.
