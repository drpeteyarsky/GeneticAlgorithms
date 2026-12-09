---
id: REL-MANIFEST-2.2.0
type: manifest
author_role: release-manager
milestone: MC-02 (MX5)
version: 0.3   # draft v3 (T-MC02-8a3)
status: draft
owner: team
inputs: ["D-0050 (T-MC02-8a)", "D-0054 (T-MC02-8a)", "D-0055 (T-MC02-8a2)", findings/F-0750.md, build/logs/T-MC02-8a/docs-commit.txt, build/logs/T-MC02-8a2/docs-commit.txt, "T-MC02-8a3 (Liaison-routed, F-0830)", findings/F-0830.md, build/logs/T-MC02-8a3/docs-commit.txt, release/release-notes-2.2.0.md (v2), "D-0049 (T-MC02-8a task text)", findings/F-0811.md, findings/F-0860.md, release/manifest-2.1.0.md (form), release/release-notes-2.2.0.md (v1), release/CHANGELOG.md (v3), build/logs/T-MC01-3k/docs-commit.txt, "repository at dbd59c3, then 433a6d5, then 3ab1fdf, then 758a31e"]
visible_to: [team-lead, liaison, release-manager, qa-reviewer]
---

# Release manifest 2.2.0

I started this manifest at T-MC02-8a (D-0050, as amended by D-0054) for the maintenance release 2.2.0 of the toy BWR model (cycle MC-02, a minor release). It is a draft. It records the docs commits D, D2 and D3 and the sign-off copy. The checklist, the tag and the sign-off are filled at T-MC02-8b, after MX5 sign-off and the customer's answer on F-0855.

*v0.1 (2026-12-09, T-MC02-8a): draft. Sections 1, 1a, 1b (planned), 2 and 3. Sections 4 to 6 are placeholders.*
*v0.2 (2026-12-09, T-MC02-8a2, D-0055): draft v2. Commit D2 `3ab1fdf` added (sections 1, 1a, 2a); the sign-off copy refreshed from D2 (section 3); the carried items listed (section 6); F-0750 closed.*
*v0.3 (2026-12-09, T-MC02-8a3, Liaison-routed): draft v3. Commit D3 `758a31e` added (sections 1, 1a, 2b): the F-0830 fix to two user-guide sentences; the sign-off copy refreshed from D3 (section 3).*

## 0. Verdict

**Not yet released.** Commits D, D2 and D3 are working-branch commits, not a release. Open before 8b: MX5 sign-off; the customer's answer on F-0855 (the docs carry the "keep 92 full-length rods" wording, D-0054 and D-0055); group E at D2 (T-MC02-4c, 7b, 2d, then 5b), and at D3 where the Liaison routes it; the confirmations of F-0830 (QA),  F-0841 to F-0845, F-0867, F-0869 (Beta), F-0873 (Architect) and F-0870 (QA). F-0750 is closed (section 6).

## 1. What is released

| Item | Value |
|---|---|
| Product | Toy BWR core model, package `toybwr`, with the GA-side name `ssga.bwr_toy` |
| Version | `2.2.0` (`MODEL_VERSION` at `576c314`) |
| Change | Assembly loadings of every fuel type (`u235_kg_per_m`, `gd2o3_kg_per_m`, `loading_basis`, `m.fuel_loadings()`); the cycle length past the depletion window has no upper limit (`L_extrapolated`, `L_extrap_efpd`); A and B state their Gd2O3 content; updated manual (Appendix J.7, Section 4.7, Appendix H.9), guide, programmer's manual, glossary, release notes and changelog |
| Identifier (240 core) | `bwr-toy-2.2.0+data.ad4809074f80` (programmer's manual, at `576c314`) |
| Package type | Codebase, delivered as one pull request into `main` (merge commit, D-0054) |
| Repository | `/home/user/GeneticAlgorithms` |
| Branch | `claude/project-thread-xhmbvl` (pushed up to `3ab1fdf`, D2; commit D3 not pushed) |
| Base | `b1a28ca` (merge of PR #19, release 2.1.0) |
| Code commit (tag `2.2.0`, F-0811) | `576c314f2d1a644bb950e01d6f88c56221a1fa87` (M, T-MC02-3c) |
| Second listings commit (F-0860) | `dbd59c319115f3cb3c414b20a87c10b88e0987ce` (S2, T-MC02-3c) |
| Docs commit D | `433a6d59684d8d73e76153e7c7266e447aec2194` (T-MC02-8a) |
| Docs commit D2 | `3ab1fdf6768809228d510463392ad76040cf8238` (T-MC02-8a2) |
| Head (this draft) | `758a31e68f1af3e52d768f1a7f84f55079a18434` (D3, T-MC02-8a3) |
| Release notes and changelog | `docs/bwr-toy/release-notes-2.2.0.md`, `docs/bwr-toy/CHANGELOG.md` |

Size so far: `git diff --shortstat b1a28ca 758a31e`: 35 files, 5016 insertions, 2244 deletions (D3 changes a file D already touched).

## 1a. Commits

9 commits from the base `b1a28ca` to the head `758a31e`, linear. "Touches" is the top-level folders the commit changes.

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

**Validity rule after the code commit.** `git diff --name-only 576c314 758a31e` lists only files under `docs/` (18 files, +801 −333). So the code, tests and data at the head are those of M.

## 1b. Tag (planned, T-MC02-8b)

| Tag | Commit | State |
|---|---|---|
| `2.2.0` | `576c314f2d1a644bb950e01d6f88c56221a1fa87` (M, the last code commit; K `0aa00f4` is the lock switch) | Not made. The Release Manager makes it locally, annotated, in 8b (D-0054: none in 8a). |

Tags cannot be pushed from the team's environment. In 8b this section gives the customer the commands to publish the tag after sign-off. As at 2.0.0 (lock switch B, tag on a later commit) and 2.1.0 (tag on its code commit), the docs commits after the tag are reachable from the branch. If the tag is not pushed, the release is commit `576c314f2d1a644bb950e01d6f88c56221a1fa87`.

## 2. Docs commit D (T-MC02-8a)

- Commit `433a6d59684d8d73e76153e7c7266e447aec2194`, "MC-02 T-MC02-8a: docs, release notes and changelog for 2.2.0", parent `dbd59c3` (S2). Not pushed. Log: `build/logs/T-MC02-8a/docs-commit.txt`.
- Files (all under `docs/`): manual `.md` and `.pdf`, programmer's manual `.md` and `.pdf`, user guide, glossary, presentation `README.md`, `release-notes-2.2.0.md` (new, from `release/release-notes-2.2.0.md` v1), `CHANGELOG.md` (from `release/CHANGELOG.md` v3). Workspace-record frontmatter stripped; the manuals keep their pandoc title blocks.
- Wording: the docs carry the "keep 92 full-length rods" wording for F-0855 (manual J.7, release notes Known limitations, guide 2.6, changelog, glossary "Part-length rod").
- Not changed: `docs/bwr-toy/manual/variants*.json` (F-0820) and the presentation's slides, narration and video (F-0821). The presentation `CHANGES.md` stays in the workspace (F-0692; confirmed by the Team Lead's ruling in F-0750, closed at 8a2).
- Checks at `433a6d5`: no `PENDING` under `docs/`; `make_listings.py --check` 0 differ against `576c314`; `check_citations.py` 380 citations, 0 failures; every file pointer in the notes, changelog and presentation README names a tracked file.

## 2a. Docs commit D2 (T-MC02-8a2)

- Commit `3ab1fdf6768809228d510463392ad76040cf8238`, "MC-02 T-MC02-8a2: docs fix round for 2.2.0 (commit D2)", parent `433a6d5` (D). Not pushed. No tag. Log: `build/logs/T-MC02-8a2/docs-commit.txt`.
- Files (all under `docs/`): user guide; manual `.md` and `.pdf`; programmer's manual `.pdf` (rebuilt by T-MC02-6b, text unchanged: only its creation and modification dates differ); glossary ("Loading" row); `release-notes-2.2.0.md` (from `release/release-notes-2.2.0.md` v2: one Known-limitations bullet for the two message wordings, F-0867). Workspace-record frontmatter stripped; the manual keeps its pandoc title block.
- Not changed: `CHANGELOG.md` (the workspace v3 is unchanged), the programmer's manual Markdown, `README.md`, `variants*.json`, the presentation.
- Wording: still "keep 92 full-length rods" for F-0855 (D-0055 Notes, section 3).
- Checks on the staged tree: no `PENDING` under `docs/`; `make_listings.py --check` 0 differ against `576c314`; `check_citations.py` 380 citations, 0 failures.

## 2b. Docs commit D3 (T-MC02-8a3)

- Commit `758a31e68f1af3e52d768f1a7f84f55079a18434`, "MC-02 T-MC02-8a3: user guide scope fix for 2.2.0 (commit D3)", parent `3ab1fdf` (D2). Not pushed. No tag. Log: `build/logs/T-MC02-8a3/docs-commit.txt`.
- One file: `docs/bwr-toy/user-guide/bwr-toy-user-guide.md`, from the workspace user guide v14 (T-MC02-6c, F-0830), workspace-record frontmatter stripped. `git diff 3ab1fdf 758a31e`: two changed lines, the `"all"` paragraph of section 2.2 (line 200) and the `decode` paragraph of section 3.1 (line 378); nothing else.
- Checks on the committed tree: no `PENDING` under `docs/`; `make_listings.py --check` 0 differ against `576c314`; `check_citations.py` 380 citations, 0 failures; no workspace path in the added lines.

## 3. Sign-off copy

- Folder: `/mnt/project-files/bwr-toy-model/signoff-2.2.0/`.
- Refreshed at T-MC02-8a2 from D2, then at T-MC02-8a3 from the head `758a31e68f1af3e52d768f1a7f84f55079a18434` with `git show HEAD:<path>` (committed content). At 8a3 only `bwr-toy-user-guide.md` and `SHA256SUMS` were removed and written again; the other five files are unchanged since D2 (their checksums equal the D3 blobs). I re-read the folder 12 s after writing; `sha256sum -c SHA256SUMS` gave OK for all six files. `SHA256SUMS` itself has SHA-256 `35fe5418572ec873b7fe6563903e91a5e57f19fe37d4f80f832444f681451877` (at D2 it was `2a119e74…10b1`; at D `5c9c5334…6ddf`).

| File in the folder | Repository path | Git blob | SHA-256 | Since D2 |
|---|---|---|---|---|
| `bwr-toy-manual.pdf` | `docs/bwr-toy/manual/bwr-toy-manual.pdf` | `465f2b7` | `f452e455fa4bd7ad611e8c854f10403c0a26818551979be3f2fd9ba59e76442d` | unchanged |
| `bwr-toy-programmers-manual.pdf` | `docs/bwr-toy/programmers-manual/bwr-toy-programmers-manual.pdf` | `272bfb2` | `b17a22717bd6e648b038b9a84f95b304762fb757228d28eea870f81d47aa2d69` | unchanged |
| `bwr-toy-user-guide.md` | `docs/bwr-toy/user-guide/bwr-toy-user-guide.md` | `8394ac7` | `1a76537a56e569cb5e0be6782958bb012f6525c7f7a6c41f5c15205adab27223` | changed (F-0830) |
| `glossary.md` | `docs/glossary.md` | `df07ec6` | `cdf3762698ac564cccf1bc38b3110f1a25a04a7ecc6f152acc347482523958f0` | unchanged |
| `release-notes-2.2.0.md` | `docs/bwr-toy/release-notes-2.2.0.md` | `a5320ab` | `4f15a1569524c9e7d319eab058e970aec95d0dee3b062b426e68d18698e1e4e2` | unchanged |
| `CHANGELOG.md` | `docs/bwr-toy/CHANGELOG.md` | `14c50ca` | `4047e08c31a7119bc2e62f447707533c1c158f6b3b0bbcf6d44c2108b149766a` | unchanged |

- If group E reopens anything, or F-0855 is answered "model 78 + 14", or a fix changes any of the six files, this copy is redone on the new head and this section is updated.

## 4. Checklist (maintenance release, B10)

To be filled at T-MC02-8b.

## 5. Supporting material and workspace (A14.9)

To be filled at T-MC02-8b.

## 6. Open items carried

Confirmed at T-MC02-8b. Known now (D-0054, D-0055):

| Item | State | Carried as |
|---|---|---|
| F-0636 | deferred (queue) | GA-side `--fresh-types ALL` message; next cycle that changes code |
| F-0820 | deferred (queue) | `variants*.json` give the 2.1.0 cap value; not a 2.2.0 regression |
| F-0821, with F-0672 and F-0464 | deferred (queue) | presentation slides and narration predate 2.2.0; README stop-gap shipped |
| F-0866 | deferred (queue) | CALC-021 cell 28 loop variable unused |
| F-0840 | queued (S) | `fuel_loadings("all")` hint, with a letter-case hint; docs stop-gap in guide 7.4 and the release notes (F-0867) |
| F-0868 | queued (S) | lock message "MAJOR" wording; docs stop-gap in the guide and the release notes (F-0867) |
| F-0853 | escalated (customer) | the extrapolation ships with documented limits; not blocking |
| F-0413 | deferred | three coefficients rest on estimates, not a published table |
| F-0855 | escalated (customer), unanswered | docs carry "keep 92 full-length rods"; first decision on the MX5 card |

F-0750 (presentation `CHANGES.md` does not ship) is closed at T-MC02-8a2: the Team Lead's D-0055 ruling holds at D2.
