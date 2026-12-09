---
id: REL-MANIFEST-2.2.0
type: manifest
author_role: release-manager
milestone: MC-02 (MX5)
version: 1.0   # final (T-MC02-8b)
status: approved
owner: team
inputs: ["D-0056 (T-MC02-8b), with D-0050, D-0054 and D-0055 (T-MC02-8b texts) and D-0049 (T-MC02-8b task text)", "log/decisions.md rows 34 to 36", findings/F-0855.md, findings/F-0811.md, findings/F-0853.md, "findings F-0700 to F-0885 with cycle or milestone MC-02 (frontmatter; Confirmation of F-0700, F-0701, F-0780, F-0781)", "tests/TEST-RESULTS-2.2.0.md (4a, 4b, 4c)", "reviews/QA-REVIEW-MC02.md (verdict, notebook audit)", "reviews/QA-REVIEW-MC02-docs.md (verdict, addendum D3)", tests/beta-MC02-7b.md, maintenance/queue.md (10 rows), maintenance/backlog.md, maintenance/cycles/MC-02.md, 02-plan/team.md, build/logs/T-MC02-8a3/docs-commit.txt, release/manifest-2.1.0.md (form), "repository at 758a31e (D3) and head 7b69f93"]
visible_to: [team-lead, liaison, release-manager, qa-reviewer]
---

# Release manifest 2.2.0

This is the final manifest of the maintenance release 2.2.0 of the toy BWR model (cycle MC-02, a minor release). I started it at T-MC02-8a and finished it at T-MC02-8b (D-0056, which amends D-0050, D-0054 and D-0055), after the customer's MX5 sign-off.

*v0.1 (2026-12-09, T-MC02-8a): draft. Sections 1, 1a, 1b (planned), 2 and 3.*
*v0.2 (2026-12-09, T-MC02-8a2, D-0055): commit D2 `3ab1fdf` added; sign-off copy refreshed from D2; carried items listed; F-0750 closed.*
*v0.3 (2026-12-09, T-MC02-8a3, Liaison-routed): commit D3 `758a31e` added (F-0830); sign-off copy refreshed from D3.*
*v1.0 (2026-12-09, T-MC02-8b, D-0056): final. Pre-checks (section 0a); tag `2.2.0` made on M `576c314` (section 1b); checklist (section 4); supporting material and workspace (section 5); carried items with the customer's decisions #34 and #35 (section 6); F-0855 closed by decision #34; sign-off decision #36.*

## 0. Verdict

**Ready to deliver.** Pete signed off 2.2.0 (decision #36, 2026-12-09 06:13Z): "I approve - proceed." The Liaison closed the card as "Sign off and open the PR", on the package in `signoff-2.2.0/` at D3 `758a31e`. His answer on F-0855 is "keep 92 full-length rods" (decision #34); F-0855 is closed with it. He put F-0853 and the command-line marker on the backlog as "later" (decision #35). Every checklist item in section 4 passes. I tagged `2.2.0` on the code commit M `576c314`, locally. The release is commit `576c314f2d1a644bb950e01d6f88c56221a1fa87` whether or not the tag is pushed. The branch push and the pull request are the Liaison's (section 7).

## 0a. Pre-checks (T-MC02-8b, before anything else)

All pass. Run 2026-12-09 about 06:14Z in `/home/user/GeneticAlgorithms`.

| # | Check | Result |
|---|---|---|
| 1 | Branch and head | Branch `claude/project-thread-xhmbvl`, head `7b69f93`. The head is no longer D3: two Liaison workspace-record commits sit on top, `9abd553` and `7b69f93`. The Liaison stated this is expected and replaced the head check with check 2. `origin/claude/project-thread-xhmbvl` is also `7b69f93`. |
| 2 | `git diff --name-only 758a31e HEAD` lists only `.devteam/` paths | Pass: 451 paths, every one under `.devteam/`; none outside it. |
| 3 | D3 lineage | `758a31e` parent `3ab1fdf` (D2); `3ab1fdf` parent `433a6d5` (D). Pass. |
| 4 | `git diff --name-only 576c314 758a31e` lists only `docs/` | Pass: 18 files, +801 −333, all under `docs/`. |
| 5 | Sign-off copy, `sha256sum -c SHA256SUMS` in `/mnt/project-files/bwr-toy-model/signoff-2.2.0/` | OK for all six files. |
| 6 | Each of the six files equals the D3 blob | Pass: the SHA-256 of `git show 758a31e:<path>` equals the file for all six (blobs `465f2b7`, `272bfb2`, `8394ac7`, `df07ec6`, `a5320ab`, `14c50ca`). The folder also holds `what-moved-2.2.0.md` (the Liaison's one-page note for the card); it is not one of the six and is not in `SHA256SUMS`. |
| 7 | Start conditions (D-0056) | Decisions #34 (F-0855 "keep"), #35 (both "later") and #36 (sign-off) are in `log/decisions.md`. #36 was an uncommitted working-tree change when I started; I commit it with this record (section 7). |

## 1. What is released

| Item | Value |
|---|---|
| Product | Toy BWR core model, package `toybwr`, with the GA-side name `ssga.bwr_toy` |
| Version | `2.2.0` (`MODEL_VERSION` in `toybwr/version.py` line 24 at `576c314`) |
| Change | Assembly loadings of every fuel type (`u235_kg_per_m`, `gd2o3_kg_per_m`, `loading_basis`, `m.fuel_loadings()`); the cycle length past the depletion window has no upper limit (`L_extrapolated`, `L_extrap_efpd`); A and B state their Gd2O3 content (5.0 and 3.75 wt%, decision #32); updated manual (Appendix J.7, Section 4.7, Appendix H.9), guide, programmer's manual, glossary, release notes and changelog |
| Identifier (240 core) | `bwr-toy-2.2.0+data.ad4809074f80` (programmer's manual, at `576c314`) |
| Package type | Codebase, delivered as one pull request into `main` (merge commit, D-0054) |
| Repository | `/home/user/GeneticAlgorithms` |
| Branch | `claude/project-thread-xhmbvl`, pushed at `7b69f93` (section 7 adds one workspace-record commit) |
| Base | `b1a28ca` (merge of PR #19, release 2.1.0) |
| Code commit, tag `2.2.0` (F-0811) | `576c314f2d1a644bb950e01d6f88c56221a1fa87` (M, T-MC02-3c) |
| Second listings commit (F-0860) | `dbd59c319115f3cb3c414b20a87c10b88e0987ce` (S2, T-MC02-3c) |
| Docs commit D | `433a6d59684d8d73e76153e7c7266e447aec2194` (T-MC02-8a) |
| Docs commit D2 | `3ab1fdf6768809228d510463392ad76040cf8238` (T-MC02-8a2) |
| Docs commit D3 (signed-off package) | `758a31e68f1af3e52d768f1a7f84f55079a18434` (T-MC02-8a3) |
| Release notes and changelog | `docs/bwr-toy/release-notes-2.2.0.md`, `docs/bwr-toy/CHANGELOG.md` |

Product and docs size: `git diff --shortstat b1a28ca 758a31e`: 35 files, 5016 insertions, 2244 deletions.

## 1a. Commits

Nine product and docs commits from the base `b1a28ca` to D3 `758a31e`, linear. "Touches" is the top-level folders the commit changes.

| # | Commit | Task | What it does | Touches | Size |
|---|---|---|---|---|---|
| 1 | `51388a4` | T-MC02-3 (L) | Assembly loadings, 2.2.0-dev.1 (F-0700) | `toybwr/`, `ssga/`, `tests/` | 12 files, +1092 −46 |
| 2 | `56387cb` | T-MC02-3 (X) | Uncapped cycle-length extrapolation, 2.2.0 (F-0780) | `toybwr/` | 6 files, +254 −27 |
| 3 | `0aa00f4` | T-MC02-3 (K) | Regression lock `_2.2.0` and the EXTRAP 6.4 test (lock switch) | `toybwr/` | 3 files, +805 −2 |
| 4 | `b2be786` | T-MC02-3 (S) | Listings pinned to `56387cb` | `docs/` | 9 files, +2090 −1862 |
| 5 | **`576c314`** | T-MC02-3c (M) | **Code commit, tag `2.2.0`.** Molar-mass source label (F-0854) | `toybwr/` | 1 file, +2 −2 |
| 6 | `dbd59c3` | T-MC02-3c (S2) | Listings pinned to `576c314` (F-0860) | `docs/` | 9 files, +22 −22 |
| 7 | `433a6d5` | T-MC02-8a (D) | Docs, release notes and changelog for 2.2.0 (section 2) | `docs/` | 9 files, +732 −303 |
| 8 | `3ab1fdf` | T-MC02-8a2 (D2) | Docs fix round of D-0055 (F-0841 to F-0845, F-0867, F-0869, F-0873; section 2a) | `docs/` | 6 files, +55 −16 |
| 9 | `758a31e` | T-MC02-8a3 (D3) | User guide 2.2 and 3.1: "coarsely" scoped to the larger cores (F-0830; section 2b) | `docs/` | 1 file, +2 −2 |

After D3, the branch carries workspace-record commits that touch only `.devteam/`: `9abd553` and `7b69f93` (Liaison), and the T-MC02-8b record commit (section 7). They change no product, test or user-doc file.

**Validity rule after the code commit.** `git diff --name-only 576c314 758a31e` lists only files under `docs/`, and `git diff --name-only 758a31e HEAD` only files under `.devteam/`. So the code, tests and data at the head are those of M.

## 1b. Tag

| Tag | Tag object | Commit | Message | State |
|---|---|---|---|---|
| `2.2.0` | `26c668899fd5dcebe701d81dcd164ae194ebfc6f` | `576c314f2d1a644bb950e01d6f88c56221a1fa87` (M, the last code commit; K `0aa00f4` is the lock switch) | "toybwr 2.2.0" | Annotated, local, not pushed |

Tags cannot be pushed from the team's environment. The remote held no tags when I checked (`git ls-remote --tags origin`: empty). As at 2.0.0 and 2.1.0, the docs commits after the tag are reachable from the branch, and the merge commit keeps `576c314` in main's history.

**To publish the tag, after the pull request is merged,** update your own clone with `git fetch origin` (so it has commit `576c314`), then run these two commands. Your clone does not have my local tag, so the first command makes it there:

```
git tag -a 2.2.0 576c314 -m "toybwr 2.2.0"
git push origin 2.2.0
```

**The release is commit `576c314f2d1a644bb950e01d6f88c56221a1fa87` whether or not the tag is pushed.**

## 2. Docs commit D (T-MC02-8a)

- Commit `433a6d59684d8d73e76153e7c7266e447aec2194`, "MC-02 T-MC02-8a: docs, release notes and changelog for 2.2.0", parent `dbd59c3` (S2). Log: `build/logs/T-MC02-8a/docs-commit.txt`.
- Files (all under `docs/`): manual `.md` and `.pdf`, programmer's manual `.md` and `.pdf`, user guide, glossary, presentation `README.md`, `release-notes-2.2.0.md` (new, from `release/release-notes-2.2.0.md` v1), `CHANGELOG.md` (from `release/CHANGELOG.md` v3). Workspace-record frontmatter stripped; the manuals keep their pandoc title blocks.
- Wording: the docs carry the "keep 92 full-length rods" wording for F-0855 (manual J.7, release notes Known limitations, guide 2.6, changelog, glossary "Part-length rod"). Decision #34 keeps it.
- Not changed: `docs/bwr-toy/manual/variants*.json` (F-0820) and the presentation's slides, narration and video (F-0821). The presentation `CHANGES.md` stays in the workspace (F-0692; Team Lead's ruling in F-0750).
- Checks at `433a6d5`: no `PENDING` under `docs/`; `make_listings.py --check` 0 differ against `576c314`; `check_citations.py` 380 citations, 0 failures; every file pointer in the notes, changelog and presentation README names a tracked file.

## 2a. Docs commit D2 (T-MC02-8a2)

- Commit `3ab1fdf6768809228d510463392ad76040cf8238`, "MC-02 T-MC02-8a2: docs fix round for 2.2.0 (commit D2)", parent `433a6d5` (D). Log: `build/logs/T-MC02-8a2/docs-commit.txt`.
- Files (all under `docs/`): user guide; manual `.md` and `.pdf`; programmer's manual `.pdf` (rebuilt, text unchanged); glossary ("Loading" row); `release-notes-2.2.0.md` (v2: one Known-limitations bullet for the two message wordings, F-0867).
- Checks on the staged tree: no `PENDING` under `docs/`; `make_listings.py --check` 0 differ against `576c314`; `check_citations.py` 380 citations, 0 failures.

## 2b. Docs commit D3 (T-MC02-8a3)

- Commit `758a31e68f1af3e52d768f1a7f84f55079a18434`, "MC-02 T-MC02-8a3: user guide scope fix for 2.2.0 (commit D3)", parent `3ab1fdf` (D2). Log: `build/logs/T-MC02-8a3/docs-commit.txt`.
- One file: `docs/bwr-toy/user-guide/bwr-toy-user-guide.md`, two changed lines (section 2.2 line 200, section 3.1 line 378; F-0830). QA confirmed it (QA-REVIEW-MC02-docs, addendum D3).
- Checks on the committed tree: no `PENDING` under `docs/`; `make_listings.py --check` 0 differ against `576c314`; `check_citations.py` 380 citations, 0 failures; no workspace path in the added lines.

## 3. Sign-off copy

- Folder: `/mnt/project-files/bwr-toy-model/signoff-2.2.0/`, written from D3 `758a31e` with `git show <commit>:<path>`. Pete signed off on this package (decision #36).
- Rechecked at T-MC02-8b (section 0a): `sha256sum -c SHA256SUMS` OK for all six files, and each equals its D3 blob. `SHA256SUMS` itself has SHA-256 `35fe5418572ec873b7fe6563903e91a5e57f19fe37d4f80f832444f681451877`.

| File in the folder | Repository path | Git blob | SHA-256 |
|---|---|---|---|
| `bwr-toy-manual.pdf` | `docs/bwr-toy/manual/bwr-toy-manual.pdf` | `465f2b7` | `f452e455fa4bd7ad611e8c854f10403c0a26818551979be3f2fd9ba59e76442d` |
| `bwr-toy-programmers-manual.pdf` | `docs/bwr-toy/programmers-manual/bwr-toy-programmers-manual.pdf` | `272bfb2` | `b17a22717bd6e648b038b9a84f95b304762fb757228d28eea870f81d47aa2d69` |
| `bwr-toy-user-guide.md` | `docs/bwr-toy/user-guide/bwr-toy-user-guide.md` | `8394ac7` | `1a76537a56e569cb5e0be6782958bb012f6525c7f7a6c41f5c15205adab27223` |
| `glossary.md` | `docs/glossary.md` | `df07ec6` | `cdf3762698ac564cccf1bc38b3110f1a25a04a7ecc6f152acc347482523958f0` |
| `release-notes-2.2.0.md` | `docs/bwr-toy/release-notes-2.2.0.md` | `a5320ab` | `4f15a1569524c9e7d319eab058e970aec95d0dee3b062b426e68d18698e1e4e2` |
| `CHANGELOG.md` | `docs/bwr-toy/CHANGELOG.md` | `14c50ca` | `4047e08c31a7119bc2e62f447707533c1c158f6b3b0bbcf6d44c2108b149766a` |

## 4. Checklist (maintenance release, B10; filled at T-MC02-8b)

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | No open findings in the cycle; deferrals have a recorded decision | pass | From the finding files (frontmatter `cycle` or `milestone` naming MC-02), at 8b: **41 findings; 31 closed, 6 queued, 4 deferred, 0 open, 0 escalated.** Queued: F-0840, F-0861, F-0868, F-0882, F-0884, F-0885 (D-0055, D-0056 triage). Deferred: F-0820, F-0821, F-0866 (D-0054 triage), F-0853 (decision #35, backlog). F-0855 closed by decision #34. Since D-0056 counted 30/6/3/2, the change is F-0855 to closed and F-0853 to deferred. |
| 2 | All tests pass | pass | TEST-RESULTS-2.2.0 (4a) at the code head `576c314`: `toybwr/tests` **555 passed, 10 skipped**; `tests` **276 passed, 1 skipped**; 73 of 73 plan rows pass with 4b. 4c at D2: D1 to D6, D8, D9 and B12 pass; D7 fails at polish only (F-0882, queued: the last digits of one quoted printout under one BLAS thread, about 2e-12 EFPD), which the Team Lead counted as clean (D-0056 section 1). Only `docs/` changed from M to D3 and only `.devteam/` after D3 (section 0a), so the counts stand at the head. |
| 3 | Regression scope (A14.6) ran | pass | MC-02 regression scope items 1 to 8: suites (above); **proof 1** (candidate `_2.2.0` from L equals `_2.1.0` on 218 of 218 arrays, byte for byte; reproduced by the Test Engineer and QA); **proof 2** (from X, only `L_efpd` moves, on c560_base row 0 and c764_base rows 0 and 1, the capped set, each equal to the new rule bit for bit; reproduced by the Test Engineer); selection identity on all three cores (L = b1a28ca, 336 arrays; X against L only the 107 capped rows; M = X); lock `_2.2.0` regenerated byte-identical (236 arrays); callers covered (4a); both notebooks rerun by QA; docs checks (section 2); Beta reran all six use cases. Item 9 (reproduction) does not apply: both items are features. |
| 4 | Every fixed item confirmed by its finder | pass | F-0700 and F-0780 confirmed and closed by the Test Engineer (4a, 4b); F-0701 and F-0781 confirmed and closed by QA (5b at D2). The Team Lead's D-0056 acceptance note asks the Liaison to check these against FB-0002, FB-0003 and decisions #31 to #33. Every other closed cycle finding carries its finder's Confirmation (D-0056 section 1). |
| 5 | QA verdicts | pass | QA-REVIEW-MC02 (code, spec, notebooks): **pass with fixes**, fixes closed. QA-REVIEW-MC02-docs (docs at D2): **pass with fixes** (F-0830); addendum at D3: F-0830 confirmed and closed, D3 passes. |
| 6 | Beta walkthroughs | pass | beta-MC02-7b at D2: all six use cases succeed (UC-001, UC-005, UC-006 in full; UC-002 to UC-004 quick); the D-0055 confirmations closed. D3 changes two prose lines and adds no step or number, so the Team Lead did not ask for a rerun (D-0056 section 1). |
| 7 | Docs match this version; changelog updated | pass | 4b and 4c: every printed number checked equals a run at M. Listings pinned to `576c314` (`make_listings.py --check` 0 differ at D3). Release notes 2.2.0 and the changelog are committed in D (notes updated in D2), no frontmatter, no `PENDING`. The F-0855 wording matches decision #34. |
| 8 | Glossary appendix included | pass | `docs/glossary.md` (in the sign-off copy, section 3). |
| 9 | Calc notebooks included (reproduced ones marked) | pass | Section 5: CALC-020 and CALC-021, both **QA-reproduced** (QA-REVIEW-MC02, notebook audit). |
| 10 | Literature review included | pass | Section 5: `research/literature-addendum-03.md` (RES-LIT-004); its sources checked by QA as Appendix J cites them (QA-REVIEW-MC02-docs, citation check). |
| 11 | Docstrings present (per QA) | pass | Per QA's code review pass; no QA finding on docstrings is open. |
| 12 | Shortcut ledger complete | pass | `git grep -n "shortcut:" 576c314 -- toybwr ssga` finds no marker, so the ledger is empty. The release notes' Known limitations list the extrapolation's accuracy limits, the two message wordings and the 92-rod simplification. |
| 13 | No secrets or test credentials | pass | A search of the added lines in `git diff b1a28ca 758a31e` for keys, tokens, passwords and private-key headers finds nothing. |
| 14 | Parked items back in the queue | pass | `maintenance/queue.md` holds 10 rows (section 6); the "later" items are in `maintenance/backlog.md`. |
| 15 | Team matches `02-plan/team.md` | pass | Standard team, every role on it; no role omitted. |
| 16 | Workspace location recorded (A14.9) | pass | Section 5. |
| 17 | MX5 sign-off confirmed by Liaison | **pass** | Decision #36 (2026-12-09 06:13Z, in words, relayed; card closed as "Sign off and open the PR"), on the package in `signoff-2.2.0/` at D3 `758a31e`. The copy still checks (section 0a). |

## 5. Supporting material and workspace (A14.9)

- **Workspace.** The team record is `.devteam/bwr-toy-model/` in the repository `/home/user/GeneticAlgorithms`, tracked on the branch `claude/project-thread-xhmbvl`. The Liaison committed the MC-02 record in `9abd553` and `7b69f93`; I commit the 8b record (this manifest, decision #36, the F-0855 confirmation line and the 8b log) in one more `.devteam/`-only commit (section 7). With the merge, the workspace goes to `main` with the release, as at 2.1.0. No decision row names another workspace home (A14.9), so the repository is the place it is kept. The sign-off copy is `/mnt/project-files/bwr-toy-model/signoff-2.2.0/`.
- **Calc notebooks** (`build/calcs/`, new this cycle): `CALC-020-assembly-loadings.ipynb` (loadings and the data values; **QA-reproduced**), `CALC-021-cycle-extrapolation.ipynb` (proof 2, the B-8.6 report and the accuracy and ranking tables; **QA-reproduced**), and the prototype `CALC-021-proto-extrapolation.ipynb` (superseded by CALC-021; no doc quotes it). Earlier notebooks are as listed in the 2.0.0 and 2.1.0 manifests.
- **Literature review** (`research/`): `literature-addendum-03.md` (RES-LIT-004) for the loading basis and the part-length-rod comparison behind F-0855; earlier reviews and addenda unchanged.
- **Release record:** this manifest; `release/release-notes-2.2.0.md` and `release/CHANGELOG.md` (workspace sources of the committed docs); `release/acceptance-report-2.2.0.md`; `build/logs/T-MC02-8b/release.txt`.

## 6. Open items carried

**Customer decisions at MX5:**

| Item | Decision | State |
|---|---|---|
| F-0855 (rod count in the loading basis) | #34: keep 92 full-length rods; the docs note that a realistic assembly has part-length rods (already in D3: manual J.7, section 5 row 14c, glossary "Part-length rod", release notes) | **closed** (Resolution by the Liaison; recorded here and in the finding at 8b) |
| F-0853 (longer depletion window for far-extrapolated designs) | #35: later | deferred, `maintenance/backlog.md` |
| Command-line marker for extrapolated cycle lengths (for example a trailing `*`) | #35: later | `maintenance/backlog.md` (no finding id) |
| Sign-off | #36: sign off and open the PR | done (this manifest) |

**Queue (`maintenance/queue.md`, 10 rows):**

| Item | State | Carried as |
|---|---|---|
| F-0636 | queued (S; MC-01, not taken into 2.2.0) | GA-side `--fresh-types ALL` test in `tests/`; next cycle that changes code |
| F-0820 | deferred (queue, S) | `variants*.json` hold pre-2.0.0 values; regenerate at the next cycle that touches the manual |
| F-0821, with F-0672 and F-0464 | deferred (queue, M) | presentation slide 12 and narration predate 2.2.0; README stop-gap shipped |
| F-0866 | deferred (queue, S) | CALC-021 cell 28 unused loop variable; next CALC-021 rerun |
| F-0840 | queued (S) | `fuel_loadings("all")` and letter-case hints; docs stop-gap in guide 7.4 and the release notes |
| F-0868 | queued (S) | lock-message "MAJOR" wording; docs stop-gap in the guide and the release notes |
| F-0882 | queued (S) | guide section 10 step 2 quotes digits that depend on BLAS thread count |
| F-0884 | queued (S) | three "no source" wordings; guide names only one |
| F-0885 | queued (S) | guide quotes the lock message without `_2.2.0`; with F-0868 |
| F-0861 | queued (S) | LOADINGS 3.6 readers table lacks `tests/test_toybwr_suite.py` (workspace spec text only) |

**Other:** F-0413 (three coefficients rest on estimates, not a published table): deferred, backlog, unchanged since 2.1.0.

No finding is raised by this run (F-0775 to F-0779 not used).

## 7. Delivery (T-MC02-8b)

- **Tag:** made locally (section 1b). Not pushed.
- **Record commit:** one commit "devteam: MC-02 T-MC02-8b release record" on the branch, staging only `.devteam/` paths. Its hash is in `build/logs/T-MC02-8b/release.txt` and in my return (a commit cannot hold its own hash). Not pushed.
- **Branch push and pull request:** the Liaison's. I wrote the pull request title and body to `_runs/D-0056-release-manager/pr-title.txt` and `pr-body.md`. The body asks for a **merge commit, not a squash or rebase**, so that `576c314` stays in main's history and the tag points into it, and gives the two tag commands.
- **Not changed:** no file under `docs/`, `toybwr/` or `tests/`.
