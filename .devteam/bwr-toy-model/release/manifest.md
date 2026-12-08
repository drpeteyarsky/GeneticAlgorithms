---
id: REL-MANIFEST-2.0.0
type: manifest
author_role: release-manager
milestone: M6
version: 2.5
status: in-review
owner: team
inputs: [D-0036 (T-M6-2b), D-0034, D-0033, release/M7-release-plan.md v1.4, release/team-branch.md v5.6, release/release-notes.md v2.4, tests/T2-bit-identity-D-0036.md, tests/TEST-RESULTS-2.0.0.md v3, reviews/QA-REVIEW-M4.13.md, reviews/QA-REVIEW-M4.9b.md, "findings/ (all)", "build/calcs/ (CALC-006 v5, CALC-012 v5, CALC-014 v2, CALC-015 v1.1, CALC-016)", "docs/ (workspace, Writer's D-0036 pass)", 01-spec/behaviour.md v5.6, 01-spec/components/control-cells.md v1.2, 02-plan/team.md, release/manifest.md v1.1, "toybwr-hardening at dbafa59 (tag 2.0.0)", "docs commit 4416000 (T-M4.8b-13)", "CALC-014 v2.1", "findings/F-0382 (Team Lead rulings)", "follow-up docs commit 74b4848", build/logs/D-0036-eng/docs-commit-2.txt, reviews/QA-REVIEW-M4.9b.md v2, reviews/QA-REVIEW-M4.8b-docs.md v1.1, reviews/QA-REVIEW-M4.14.md, reviews/BETA-WALK-M5b.md, "D-0038 (T-M6-2c)", "log/decisions.md rows 21 and 22", "docs commit 3 d614576", build/logs/D-0038-eng/docs-commit-3.txt, findings/F-0400.md, "docs commit 4 7a5a22f", build/logs/D-0038-eng/docs-commit-4.txt, reviews/QA-REVIEW-M4.14.md v1.1, reviews/QA-REVIEW-M4.8b-docs.md v1.2, findings/F-0394.md, reviews/QA-REVIEW-M4.14.md v1.2, "D-0038 acceptance record", release/release-notes.md v2.4, "D-0039 (T-M6-2d, T-M7-2)", "log/decisions.md row 23", "docs commit 5 d66ef30", build/logs/D-0039-eng/docs-commit-5.txt, reviews/QA-REVIEW-M6-presentation.md, findings/F-0403.md, release/M7-release-plan.md v1.6, findings/F-0405.md]
visible_to: [team-lead, liaison, release-manager, qa-reviewer]
---

# Release manifest 2.0.0

I assembled this manifest at T-M6-2b (D-0036) for the toy BWR model 2.0.0, now with the control-cell correction (decisions #18 to #20).  It replaces v1.1, which described the first 2.0.0 build at `c477d3b`.

*v2.1 (2026-12-08): records the docs commit `4416000`, CALC-014 v2.1, and the Team Lead's F-0382 ruling on CALC-014's wall times.*

*v2.2 (2026-12-08): on the final head `74b4848`, the follow-up docs commit.  Records the README row, the closed findings, the QA and Beta verdicts and CALC-014 v2.1's final hash.*

*v2.3 (2026-12-08): on the new head `d614576`, docs commit 3 (decisions #21 and #22).  Adds the programmer's manual PDF, its source appendices and its three scripts to the shipped files.*

*v2.4 (2026-12-08): on the new head `7a5a22f`, docs commit 4 (the F-0400 fix: clickable citations and bookmarks in the programmer's manual PDF).  Records QA's D-0038 passes on `d614576`.*

*v2.4.1 (2026-12-08): both conditions of v2.4 have landed.  F-0400 is closed by its finder, and QA confirmed `7a5a22f` (QA-REVIEW-M4.14 v1.2: 326 citation links, all resolving, no `.md` link, 28 bookmarks).  The Team Lead accepted D-0038 on `7a5a22f` and held the M5→M6 gate again.  I closed F-0394.  Bookmarks for the user manual's PDF go to the follow-up list (section 6, item 5).*

*v2.5 (2026-12-08, D-0039 T-M6-2d): on the new head `d66ef30`, docs commit 5 (the presentation rebuilt on 2.0.0).  Records Pete's decision #23 and QA's presentation review.  Drops the presentation follow-up item.  Adds the T-M7-2 dry run (section 9).*

**Verdict (v2.5): ready for T-M7-2.**  Pete signed off 2.0.0 (decision #23, 13:01:58Z): "Sign off, rebuild slides in PR".  The presentation is rebuilt on 2.0.0 in docs commit 5, and QA passed it (QA-REVIEW-M6-presentation).  F-0144 and F-0403 are closed.  The only findings not closed are F-0146 and F-0355, deferred by the Team Lead's ruling.  Every checklist item passes.

The T-M7-2 dry run (section 9) finds a clean merge and an empty `sexual-selection-ga` diff.  It also finds one point in M7 plan v1.6 to correct before the real run: the PR branch's base is `00dad94`, not `2de313f9`, and the local `main` ref is stale.  I raise it as F-0405.  The merge, the push and the PR are the coordinator's.

## 1. What is released

| Item | Value |
|---|---|
| Product | Toy BWR core model, package `toybwr`, with the GA-side name `ssga.bwr_toy` |
| Version | `2.0.0` (`MODEL_VERSION`) |
| Identifiers | 240: `bwr-toy-2.0.0+data.4b40e548443b`; 560: `bwr-toy-2.0.0+data.563ac062b072`; 764: `bwr-toy-2.0.0+data.7aee4f6596df` (unchanged from the first build: no data value changed) |
| Package type | Codebase: repository-ready, delivered as one pull request into `main` (M7 plan v1.4) |
| Repository | `/home/user/ga`, worktree `/home/user/ga-team` |
| Branch | `toybwr-hardening` (local, not pushed) |
| Base | `2de313f9fd1ecc6d00c83d6e9f746afc47066b52` (`main`) |
| Release commit (tag `2.0.0`) | `dbafa5964614b95a5d227829987c99d0d2407fb8` (T2) |
| Final head | `d66ef300c08bfec59645f1438afe535d6664e4af` (docs commit 5, T-M6-6; parent `7a5a22f`) |
| Release notes | `release/release-notes.md` v2 |
| Branch record | `release/team-branch.md` v5.6 |

**Number-moving changes against v0:** the hot blade worth 0.16 → 0.22 (decisions #3, #16) and the control cells (decisions #18 to #20).  CALC-014 v2 shows that these two steps account for the whole change (36 of 36 bounds hold).

## 2. Tags

All four are annotated and local.  None is pushed.  The M7 merge keeps each tagged commit reachable from the pull request.

| Tag | Tag object | Commit | Meaning |
|---|---|---|---|
| `1.0.0` | `7e0fab1f64fe18acf159b8994f67e67c9153f5cd` | `b1f1c6fd047d3b11602bd79b6fbed5920bac714e` | Internal step: hardening, no number moved |
| `2.0.0-dev.1` | `eb103bce542e1cda77f1165ee708e62cb12d007f` | `94cc5e7c3b4a660799ec6c70835f0b0027705ba5` | Internal step: hot worth 0.22 |
| `2.0.0-dev.2` | `fe2e536ac59356362ade41896ca0e6da2aa0e8f7` | `bd7a8107cf139d6f5fe258f352f919afd15e2013` | Internal step: corrected control cells |
| `2.0.0` | `40c85f21889bb37e4d1f63ab21a8f2b65e76591e` | `dbafa5964614b95a5d227829987c99d0d2407fb8` | **The release** (moved from `c477d3b` on 2026-12-08) |

**Validity rule after T2** (D-0036 T-M4.12b-14; `release/team-branch.md` v5.6): after `dbafa59`, only `toybwr/tests/`, `tests/`, `benchmarks/analyze.py`, `docs/` and `README.md` may change.  At the head `d66ef30` the rule holds: `git diff --name-only dbafa59 d66ef30` lists only `README.md` and files under `docs/`.

**Superseded build.**  The first 2.0.0 build (`c477d3b`) carries the same identifier string as the release.  None of its results was released.  Team records made on it do not stand for 2.0.0.

## 3. Shipped files

### 3.1 At the tag

These are the 63 files that the pull request changes outside `.devteam/` at `dbafa59` (`git diff --name-status 2de313f9..dbafa59`): 45 added and 18 changed.  The `.devteam/bwr-toy-model/` team record travels separately on the PR branch (M7 plan v1.4 section 4).

Against v1.1's list of 59, four files are new: `ssga/reference_ga.py` (docstrings only, `45b12b1`), the step baseline pair `_2.0.0-dev.2` (`.npz`, `.json`) and `toybwr/tests/test_control_cells.py`.  `toybwr/model.py`, the `_2.0.0` baseline pair, `test_cycle.py`, `test_physics.py` and `test_final_baseline_metadata.py` have new content.

| File | Change |
|---|---|
| `README.md` | changed |
| `benchmarks/analyze.py` | changed |
| `benchmarks/run_benchmark.py` | changed |
| `benchmarks/run_reference_ga.py` | changed |
| `docs/bwr-toy/manual/build_pdf.py` | changed |
| `docs/bwr-toy/manual/bwr-toy-manual.md` | changed |
| `docs/bwr-toy/manual/bwr-toy-manual.pdf` | changed |
| `docs/bwr-toy/manual/figures/fig-cycle-history.png` | changed |
| `docs/bwr-toy/manual/figures/fig-kinf-and-power.png` | changed |
| `docs/bwr-toy/manual/make_figures.py` | changed |
| `docs/bwr-toy/manual/make_variants.py` | changed |
| `docs/bwr-toy/manual/manual.css` | changed |
| `docs/bwr-toy/report.md` | changed |
| `docs/bwr-toy/user-guide/bwr-toy-user-guide.md` | added |
| `docs/glossary.md` | added |
| `ssga/bwr_toy.py` | changed |
| `ssga/data/bwr_toy_data.json` | changed |
| `ssga/data/bwr_toy_data_560.json` | changed |
| `ssga/data/bwr_toy_data_764.json` | changed |
| `ssga/reference_ga.py` | changed |
| `tests/make_bwr_adversarial_set.py` | added |
| `tests/make_bwr_regression_baseline.py` | added |
| `tests/test_bwr_toy_adapter.py` | added |
| `tests/test_bwr_toy_data_copies.py` | added |
| `tests/test_bwr_toy_regression.py` | added |
| `tests/test_cpga_usage_shim.py` | added |
| `tests/test_integration_workers.py` | added |
| `tests/test_saved_results_stamp.py` | added |
| `tests/test_toybwr_suite.py` | added |
| `toybwr/__init__.py` | added |
| `toybwr/__main__.py` | added |
| `toybwr/checks.py` | added |
| `toybwr/cli.py` | added |
| `toybwr/data/bwr_toy_data.json` | added |
| `toybwr/data/bwr_toy_data_560.json` | added |
| `toybwr/data/bwr_toy_data_764.json` | added |
| `toybwr/model.py` | added |
| `toybwr/tests/__init__.py` | added |
| `toybwr/tests/conftest.py` | added |
| `toybwr/tests/data/bwr_toy_adversarial_set.npz` | added |
| `toybwr/tests/data/bwr_toy_batch_set.json` | added |
| `toybwr/tests/data/bwr_toy_regression_baseline_2.0.0-dev.1.json` | added |
| `toybwr/tests/data/bwr_toy_regression_baseline_2.0.0-dev.1.npz` | added |
| `toybwr/tests/data/bwr_toy_regression_baseline_2.0.0-dev.2.json` | added |
| `toybwr/tests/data/bwr_toy_regression_baseline_2.0.0-dev.2.npz` | added |
| `toybwr/tests/data/bwr_toy_regression_baseline_2.0.0.json` | added |
| `toybwr/tests/data/bwr_toy_regression_baseline_2.0.0.npz` | added |
| `toybwr/tests/data/bwr_toy_regression_baseline_v0.json` | added |
| `toybwr/tests/data/bwr_toy_regression_baseline_v0.npz` | added |
| `toybwr/tests/lock_limits.py` | added |
| `toybwr/tests/test_batch_dependence.py` | added |
| `toybwr/tests/test_cli.py` | added |
| `toybwr/tests/test_control_cells.py` | added |
| `toybwr/tests/test_cycle.py` | added |
| `toybwr/tests/test_data_files.py` | added |
| `toybwr/tests/test_errors.py` | added |
| `toybwr/tests/test_final_baseline_metadata.py` | added |
| `toybwr/tests/test_isolation.py` | added |
| `toybwr/tests/test_physics.py` | added |
| `toybwr/tests/test_regression.py` | added |
| `toybwr/tests/test_step_baseline_metadata.py` | added |
| `toybwr/tests/test_version.py` | added |
| `toybwr/version.py` | added |

**Main groups:**
- **Model:** `toybwr/`: six modules and the three data files.
- **GA side:** `ssga/bwr_toy.py` (shim), `ssga/reference_ga.py` (docstrings only) and the three `ssga/data/` copies.
- **Tests:** 25 files under `toybwr/tests/`, including the eight baseline files and the two stored test sets, and 9 under `tests/`, including the two generators.
- **Scripts:** `benchmarks/analyze.py`, `benchmarks/run_benchmark.py`, `benchmarks/run_reference_ga.py`.
- **Documentation at the tag:** the manual of the first build (Markdown, PDF, build script, CSS, figure scripts and figures), the user guide, `docs/bwr-toy/report.md`, `docs/glossary.md` and `README.md`.  The docs commit replaces them (3.2).

### 3.2 The docs commit (T-M4.8b-13)

The docs commit is `441600022938b27a65e1cd4452d928ee3586d377` ("T-M4.8b-13: docs for the final 2.0.0 (decision #18 control cells)"), on `dbafa59`.  The worktree was clean at it.  It changes 12 files, all under `docs/` (`git show --name-status 4416000`):

| File | Change |
|---|---|
| `docs/bwr-toy/manual/bwr-toy-manual.md` | changed |
| `docs/bwr-toy/manual/bwr-toy-manual.pdf` | changed (rebuilt PDF) |
| `docs/bwr-toy/manual/figures/fig-geometry.png` (Figure 1) | changed: bladed cells and never-rodded nodes marked |
| `docs/bwr-toy/manual/figures/fig-kinf-and-power.png` (Figure 2) | changed |
| `docs/bwr-toy/manual/figures/fig-cycle-history.png` (Figure 3) | changed: the k = 1.000 line is now dark and labelled |
| `docs/bwr-toy/manual/figures/fig-variants.png` (Figure 4) | changed (F-0390 redraw; equal to the workspace copy) |
| `docs/bwr-toy/manual/make_figures.py` | changed (figure script) |
| `docs/bwr-toy/manual/make_variants.py` | changed (figure script) |
| `docs/bwr-toy/presentation/README.md` | changed: the note at the top says the slides and video show the model before 2.0.0 |
| `docs/bwr-toy/programmers-manual/bwr-toy-programmers-manual.md` | **added**: the programmer's manual (T-M4.14) |
| `docs/bwr-toy/user-guide/bwr-toy-user-guide.md` | changed |
| `docs/glossary.md` | changed |

**What I checked on it.**
- **Validity rule after T2:** every changed path is under `docs/`.
- **Workspace match:** the manual, the programmer's manual, the presentation README and Figure 4 are byte-identical to the workspace copies.  The user guide and the glossary differ from the workspace copies only by the team header (frontmatter), which the commit strips.
- **Nothing that must not ship:** no `CHANGES.md`, `voice-pass-notes.md`, `readme-rows.md` or `__pycache__` is in the commit or on the branch.  `git grep PENDING 4416000 -- docs README.md` finds nothing.
- **No secrets:** a search of the committed text files for keys, tokens, passwords and private-key headers finds nothing.

**Not in this commit.**
- **`README.md`** was byte-identical to `dbafa59` at `4416000`.  The follow-up docs commit `74b4848` adds its programmer's-manual row (3.3).
- **`docs/bwr-toy/report.md`** is unchanged since `25ca531`.  It is the proof-of-concept report of an earlier, smaller toy core (39 positions, 13 cells, "2 × 2 blocks").  *(v2.2: resolved.)*  Its opening note says that it describes the model before version 2.0.0, with that model's parameters and results, and points to the manual and the guide, so its 2 × 2 wording is not a statement about 2.0.0.
- The presentation's slides, narration, figures and video stay as they are on `main` (section 6, item 4).

### 3.3 The follow-up docs commit (T-M4.8b-13)

The follow-up docs commit is `74b48487761de215bf33b86a53bd58a71e880a27` ("T-M4.8b-13: follow-up docs (Appendix B timing, review fixes, programmer's manual row)"), with parent `4416000`.  The Engineer's record is `build/logs/D-0036-eng/docs-commit-2.txt`.  It changes 10 files (`git show --name-status 74b4848`):

| File | Change |
|---|---|
| `README.md` | changed: one new row (line 13) for the programmer's manual |
| `docs/bwr-toy/manual/bwr-toy-manual.md` and `.pdf` | changed: QA review fixes; Appendix B gives the cost per pattern as order-of-magnitude values (about 2 to 3, 15 and 35 to 40 ms), with no ratio to v0 (F-0382 ruling) |
| `docs/bwr-toy/manual/figures/fig-geometry.png` (Figure 1) | changed: new hatching of the never-rodded nodes |
| `docs/bwr-toy/manual/figures/fig-variants.png` (Figure 4) | changed: the same hatching |
| `docs/bwr-toy/manual/make_figures.py`, `make_variants.py` | changed (figure scripts) |
| `docs/bwr-toy/programmers-manual/bwr-toy-programmers-manual.md` | changed: review fixes |
| `docs/bwr-toy/user-guide/bwr-toy-user-guide.md` | changed: review fixes, including the test count (F-0381) |
| `docs/glossary.md` | changed |

**What I checked on `74b4848`.**
- **Validity rule after T2:** `git diff --name-only dbafa59 74b4848` lists only `README.md` and files under `docs/`.  No model, data, baseline, test, script or `requirements.txt` file changed after the tag.
- **Nothing that must not ship:** no `CHANGES.md`, `voice-pass-notes.md`, `readme-rows.md` or `__pycache__` on the branch.  `git grep PENDING 74b4848 -- docs README.md` finds nothing.
- **No secrets:** a search of `README.md` and the shipped docs at `74b4848` for keys, tokens, passwords and private-key headers finds nothing.
- **Suites:** see item 2.

**Shipped-file count at `74b4848`:** 67 files outside `.devteam/` (`git diff --name-status 2de313f9..74b4848`): the 63 of 3.1 plus the programmer's manual, `fig-geometry.png`, `fig-variants.png` and the presentation `README.md`.

### 3.4 Docs commit 3 (T-M4.8b-15)

Docs commit 3 is `d6145761b45681f285f291436952349038a13e4b` ("T-M4.8b-15: docs commit 3 (manual restructure; programmer's manual source appendices)"), with parent `74b4848`.  The Engineer's record is `build/logs/D-0038-eng/docs-commit-3.txt`.  It carries two of Pete's decisions:

- **#21, the manual restructure.**  The SDM note of Section 4.9 is struck.  "Versions" becomes Appendix H and the glossary Appendix I.  Sections 14 and 15 become 13 and 14.
- **#22, source listings in the programmer's manual.**  Appendices A to G list the `toybwr` package at the tag `2.0.0` with real line numbers, and the text cites code by appendix and line.  A generator, a citation checker, a symbol table and a shipped PDF come with them.

It changes 18 files (`git show --name-status d614576`):

| File | Change |
|---|---|
| `docs/bwr-toy/manual/build_pdf.py` | changed |
| `docs/bwr-toy/manual/bwr-toy-manual.md` | changed: restructure (#21) |
| `docs/bwr-toy/manual/bwr-toy-manual.pdf` | changed (rebuilt, 90 pages) |
| `docs/bwr-toy/presentation/README.md` | changed (one line: the new manual references) |
| `docs/bwr-toy/programmers-manual/bwr-toy-programmers-manual.md` | changed: line citations (#22) |
| `docs/bwr-toy/programmers-manual/bwr-toy-programmers-manual.pdf` | **added**: the shipped PDF (66 pages) |
| `docs/bwr-toy/programmers-manual/build_pdf.py` | **added**: builds that PDF |
| `docs/bwr-toy/programmers-manual/make_listings.py` | **added**: writes the source appendices and the symbol table from the tag |
| `docs/bwr-toy/programmers-manual/check_citations.py` | **added**: checks every citation against the listings and the symbol table |
| `docs/bwr-toy/programmers-manual/appendices/appendix-a-model-functions.md` | **added**: `toybwr/model.py`, lines 1–327 |
| `docs/bwr-toy/programmers-manual/appendices/appendix-b-model-toybwr.md` | **added**: `toybwr/model.py`, lines 328–974 (`ToyBWR`) |
| `docs/bwr-toy/programmers-manual/appendices/appendix-c-checks.md` | **added**: `toybwr/checks.py` |
| `docs/bwr-toy/programmers-manual/appendices/appendix-d-version.md` | **added**: `toybwr/version.py` |
| `docs/bwr-toy/programmers-manual/appendices/appendix-e-cli.md` | **added**: `toybwr/cli.py` |
| `docs/bwr-toy/programmers-manual/appendices/appendix-f-init.md` | **added**: `toybwr/__init__.py` |
| `docs/bwr-toy/programmers-manual/appendices/appendix-g-main.md` | **added**: `toybwr/__main__.py` |
| `docs/bwr-toy/programmers-manual/appendices/symbol-table.md` | **added**: the symbol table |
| `docs/bwr-toy/user-guide/bwr-toy-user-guide.md` | changed (two spelling fixes, "Normalized") |

`README.md` and `docs/glossary.md` are not in the commit; both are unchanged from `74b4848`.

**What I checked on `d614576`.**  The worktree was clean.
- **Validity rule after T2:** `git diff --name-only dbafa59 d614576` lists only `README.md` and files under `docs/`.
- **Suites** (clean `git archive` export, no `BWR_*` set): lock 18 passed, 2 skipped, and 19 passed, in separate processes; `toybwr/tests` 406 passed, 8 skipped; `tests` 228 passed, 1 skipped.  The same counts as at the tag.
- **Listings:** on the export, `make_listings.py --repo /home/user/ga-team --check` prints "8 files, 0 differ".  So the committed appendices and symbol table equal what the generator writes from the tag.
- **Citations:** `check_citations.py` prints "32 step rows, 0 table failures; 325 citations, 0 failures, 0 uncited Section 20 names".
- **Nothing that must not ship:** no `CHANGES.md`, `voice-pass-notes.md`, `readme-rows.md`, `__pycache__`, `.html` or checker test file on the branch.  `git grep PENDING d614576 -- docs README.md` finds nothing.
- **No secrets:** a search of `README.md` and the shipped docs at `d614576` for keys, tokens, passwords and private-key headers finds nothing.
- **Branch:** 52 commits since `2de313f9`, no merge; no `.devteam` on the branch; nothing pushed (no tag and no `toybwr-hardening` on the remote; no upstream); CPGA refs at `8f657667efee7e564e8d437bc19a70f54c65aa90`; `main` at `2de313f9`.

**Shipped-file count at `d614576`:** 79 files outside `.devteam/` (`git diff --name-status 2de313f9..d614576`).  They are the 67 of 3.3 plus the 12 new programmer's-manual files: the PDF, `build_pdf.py`, `make_listings.py`, `check_citations.py` and the eight files under `appendices/`.

### 3.5 Docs commit 4 (F-0400)

Docs commit 4 is `7a5a22ff3bc87d3743f911ad1d74ae996d3fdcab` ("Docs commit 4 (F-0400): clickable citations in the programmer's manual PDF"), with parent `d614576`.  The Engineer's record is `build/logs/D-0038-eng/docs-commit-4.txt`.  It changes 3 files, all already in the shipped list:

| File | Change |
|---|---|
| `docs/bwr-toy/programmers-manual/bwr-toy-programmers-manual.md` | changed: two text fixes from F-0400 (the `cv` row of Table 7 now cites `ToyBWR._cycle:stuck-cell`; Section 16.4 points to Section 8.6 for the version form) |
| `docs/bwr-toy/programmers-manual/build_pdf.py` | changed: makes each citation a link to its first line in the listing, and adds bookmarks |
| `docs/bwr-toy/programmers-manual/bwr-toy-programmers-manual.pdf` | changed: 66 pages, 445 citation links and 28 bookmarks |

**What I checked on `7a5a22f`.**  The worktree was clean.
- **Validity rule after T2:** `git diff --name-only dbafa59 7a5a22f` lists only `README.md` and files under `docs/`.
- **Suites** (clean `git archive` export, no `BWR_*` set): lock 18 passed, 2 skipped, and 19 passed, in separate processes; `toybwr/tests` 406 passed, 8 skipped; `tests` 228 passed, 1 skipped.
- **Listings:** `make_listings.py --repo /home/user/ga-team --check` prints "8 files, 0 differ".
- **Citations:** `check_citations.py` prints "326 citations, 0 failures" (32 step rows, 0 table failures).
- **Bookmarks:** read with `pypdf`, the programmer's manual PDF has 28 bookmarks; the user manual PDF (unchanged since `d614576`) has 0.
- **Nothing that must not ship:** no PENDING mark in `docs/` or `README.md`, and no team file on the branch.
- **No secrets:** none found in `README.md` or the shipped docs.
- **Branch:** 53 commits since `2de313f9`, no merge; no `.devteam` on the branch; nothing pushed; CPGA refs at `8f657667efee7e564e8d437bc19a70f54c65aa90`; `main` at `2de313f9`; tag `2.0.0` still on `dbafa59`.

**F-0400's other points.**  The internal-ids note is in: each appendix header carries the generated line "Comments in the source cite the developers' internal design records by identifier; those records are not part of this document.", and the programmer's manual's Section 1 has a matching sentence (QA-REVIEW-M4.14 v1.1, item 6).  The user manual's PDF has no bookmarks.  It never had them, so nothing has regressed, and D-0038 covered only the programmer's manual.  It goes to the follow-up list (section 6, item 5).

**Shipped-file count at `7a5a22f`:** 79 files outside `.devteam/`, the same 79 as at `d614576`.

### 3.6 Docs commit 5 (T-M6-6): the presentation rebuilt, the final head

Docs commit 5 is `d66ef300c08bfec59645f1438afe535d6664e4af` ("Docs commit 5 (T-M6-6): presentation rebuilt on 2.0.0"), with parent `7a5a22f`.  The Engineer's record is `build/logs/D-0039-eng/docs-commit-5.txt`.  It carries Pete's decision #23 (row 23, 2026-12-08, 13:01:58Z): **"Sign off, rebuild slides in PR"**.  2.0.0 is signed off at `7a5a22f`, F-0144 closes, and the presentation is rebuilt on 2.0.0 in this pull request.

It changes 15 files, all under `docs/bwr-toy/presentation/`:

| File | Change |
|---|---|
| `README.md`, `build_slides.py`, `make_slide_figures.py`, `narration.md` | changed |
| `toy-bwr-core-models-slides.pdf` | changed: 13 pages, 2,091,893 bytes (2.1 MB; was 1,978,199) |
| `toy-bwr-core-models.mp4` | changed: **22.0 MB** (22,011,062 bytes; was 18,754,972), **581.5 s** (581.53 s), H.264 1920 × 1080 with AAC audio |
| `figures/fig-burnup.png`, `fig-cores.png`, `fig-keff.png`, `fig-kinf.png`, `fig-power-boc.png`, `fig-rods-cycle.png`, `fig-sizes.png` | changed |
| `figures/fig-pbpr.png` | **added** |
| `figures/fig-mflcpr.png` | **deleted** (it was on `main`; the pull request shows the deletion) |

`fig-loading.png` and `fig-power-aro.png` are unchanged.  The workspace's `CHANGES.md` and the gitignored `slides/` folder are not committed.

**The other shipped PDFs at the final head:** the manual, 1,004,998 bytes (90 pages); the programmer's manual, 599,036 bytes (66 pages).

**QA.**  QA-REVIEW-M6-presentation passes with one polish fix: F-0403, a record-only fix in the workspace provenance table, now closed.  Every number on the 13 slides and in the 13 narration blocks traces to the model at the tag, CALC-014 v2.1 or the manual.  The figures regenerate byte for byte.

**What I checked on `d66ef30`.**  The worktree was clean.
- **Validity rule after T2:** `git diff --name-only dbafa59 d66ef30` lists only `README.md` and files under `docs/`.
- **Suites** (clean `git archive` export, no `BWR_*` set): lock 18 passed, 2 skipped, and 19 passed, in separate processes; `toybwr/tests` 406 passed, 8 skipped; `tests` 228 passed, 1 skipped.
- **Nothing that must not ship:** no PENDING mark in `docs/` or `README.md`.
- **No secrets:** none found in the presentation files.
- **Branch:** 54 commits since `2de313f9`, no merge; no `.devteam` on the branch; the four tags unchanged (`2.0.0` on `dbafa59`); nothing pushed.

**Shipped-file count at the final head:** 93 files outside `.devteam/` (`git diff --name-status 2de313f9..d66ef30`): 59 added, 33 changed and 1 deleted.  The 79 of 3.5 plus the 14 presentation files of this commit that were not yet in the list.

## 4. Release checklist (B10)

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | No open findings; nothing deferred without a logged decision | pass | Not `closed` on 2026-12-08: only **F-0146** and **F-0355**, deferred by the Team Lead's ruling (F-0355 is follow-up item 1).  F-0144 closed at Pete's sign-off (decision #23).  F-0394, F-0400 and F-0403 are closed.  F-0405 (raised by me in this version) is a plan correction for T-M7-2 and touches no shipped file. |
| 2 | All tests pass | pass | On a clean export of the final head `d66ef30`, no `BWR_*` set: `toybwr/tests` 406 passed, 8 skipped; `tests` 228 passed, 1 skipped; both lock readers select `_2.0.0` and pass in separate processes (18 passed and 2 skipped; 19 passed).  The same counts as at the tag `dbafa59`, at every docs commit and in the Test Engineer's T2 record.  `_2.0.0` is bit-identical to `_2.0.0-dev.2` in all 218 arrays (`tests/T2-bit-identity-D-0036.md`).  WT-g on T2: TEST-RESULTS-2.0.0 v3. |
| 3 | QA verdicts are pass | pass | QA-REVIEW-M4.13: pass with fixes, and the fixes (F-0387) are closed.  QA-REVIEW-M4.9b v2: **pass**.  QA-REVIEW-M4.8b-docs v1.2: **pass**.  QA-REVIEW-M4.14 v1.2: **pass** on `7a5a22f`.  QA-REVIEW-M6-presentation: **pass** on `d66ef30`, with one polish fix (F-0403, record only, closed). |
| 4 | Beta and appendix walkthroughs confirmed | pass, with the M7 confirmation still to come | BETA-WALK-M5b: UC-001 to UC-006 all succeed on `4416000`; F-0381 is fixed and closed.  The Beta Tester's D-0038 read of the programmer's manual raised F-0400.  Docs commit 4 fixes it, and its finder closed it.  The customer's appendix confirmation comes with the M7 card (T-M7-1b). |
| 5 | Team matches `02-plan/team.md`; omitted roles covered | pass | All eleven roles are on the team; none is omitted. |
| 6 | Docs match the delivered version | pass | QA-REVIEW-M4.8b-docs v1.2 and QA-REVIEW-M4.14 v1.2 pass on the docs; QA-REVIEW-M6-presentation passes on the rebuilt presentation, whose numbers trace to the model at the tag.  The listings equal the generator's output from the tag, and all 326 citations check (3.5).  No PENDING mark or team header ships.  The release notes v2.4 cite the restructured manual's numbers. |
| 7 | **Glossary appendix included** | pass | Manual Appendix I (decision #21; it was H) and user guide Appendix G (also in the PDF); `docs/glossary.md` ships.  CELLS v1.2 14 proposes "bladed cell", "unrodded node" and "stuck rod (symmetric set)". |
| 8 | **Calculation notebooks included** as supporting material, QA-reproduced ones marked | pass | In the team record, `build/calcs/` (section 5). |
| 9 | **Literature review included**, QA-verified citations marked | pass | In the team record, `research/` (section 5).  Unchanged from v1.1. |
| 10 | Docstrings present (per QA) | pass | As v1.1 for the code of the first build.  The new code in `toybwr/model.py` was reviewed in QA-REVIEW-M4.13.  The `reference_ga.py` docstrings (F-0387 (d)) are confirmed by QA, and F-0387 is closed. |
| 11 | No secrets or test credentials in the package | pass | A search of the shipped files at `dbafa59` and at each docs commit up to `d66ef30` for keys, tokens, passwords and private-key headers finds nothing. |
| 12 | Customer sign-off (M7) | **pass** | Decision #23 (row 23, 2026-12-08, 13:01:58Z, card tap): Pete chose "Sign off, rebuild slides in PR".  2.0.0 is signed off at `7a5a22f`; the presentation rebuild (docs commit 5) is part of this pull request.  F-0144 is closed. |
| 13 | Branch ready | pass | `release/team-branch.md` v5.6: linear history (54 commits since `2de313f9`, no merge), four annotated tags (`2.0.0` on `dbafa59`), all baselines present, no `.devteam` on the branch, validity rule holds at `d66ef30`, nothing pushed, CPGA refs at `8f657667…`. |

## 5. Supporting material (in the team record, `.devteam/bwr-toy-model/`)

**Calculation notebooks (`build/calcs/`).**  "QA-reproduced" means QA reran the notebook and recorded the result.

| Notebook | QA-reproduced |
|---|---|
| CALC-001 benchmark expected values | no |
| CALC-002 solver cost profile | no |
| CALC-003 regression noise floor | **yes** (QA-RERUN-CALC-003) |
| CALC-004 timing overhead (v4 on T2) | no rerun; QA recomputed the WT-h readings and the re-timed checks-alone row (QA-REVIEW-M4.9b v2: pass) |
| CALC-005 research addendum checks | **yes** (QA-RERUN-CALC-005) |
| CALC-006 diffusion verification (v5, on `2.0.0-dev.2`) | earlier versions **yes** (QA-RERUN-CALC-006, -v2, -v4; QA-REVIEW-M5).  v5 was run by the Test Engineer; QA read it and checked its records against CELLS 8 (QA-REVIEW-M4.13 5.3) |
| CALC-007 solver candidates | **yes** (QA-RERUN-CALC-007) |
| CALC-008 class S derived limits | **yes** (QA-RERUN-CALC-008-v1, -v2).  It does not apply to the control-cell step: no solve method changed (CELLS 10) |
| CALC-009 before and after hot worth | **yes** (QA-RERUN-CALC-009) |
| CALC-011 timing calibration | **yes** (QA-RERUN-CALC-011) |
| CALC-012 batch dependence (v5, on `2.0.0-dev.2`) | earlier versions **yes** (QA-RERUN-CALC-012, -v2).  v5 was run by the Test Engineer; QA read it (QA-REVIEW-M4.13 5.4).  CALC-014 v2 reruns its measurement and agrees |
| CALC-014 final version report (v2.1) | **yes** (v2: QA-REVIEW-M4.13 5.2; v2.1 confirmed by QA's rerun, F-0382 closed).  v2.1 is the Engineer's rerun on the tag `2.0.0` (`dbafa59`): item 11 cites the T2 bit-identity record, shares are given as counts, and Step 12's wall times are labelled as information only.  Final SHA-256 `b3e5fa28bde1ee86212ddb842a69910d56698250dd99973f8cf479f1a03b644b` (after the text-only Step 12 relabel) |
| CALC-015 before and after control cells (v1.1) | v1 **yes** (QA-REVIEW-M4.13 5.1).  v1.1 (F-0387 (a), counts not "0%") confirmed by QA; F-0387 closed |
| CALC-016 control-cell prototype impact | no; it is the prototype record.  CALC-015 repeats its reference rows (30 of 30) |

**Literature review (`research/`).**  `literature-review.md`, `literature-addendum-01.md`, `benchmarks.md`, `RES-REV-M4.7-001.md` and its addendum, `RES-PROV-SRC-001.md` and `RES-CIT-CHECK-D-0028.md`.  QA citation checks: QA-CIT-001 to QA-CIT-004 (verdicts pass or pass with fixes).

**CALC-014 Step 12 wall times (F-0382 ruling).**  The per-call times are unpaired wall-clock times on a shared machine, and they are not judged.  v2 gave 2.0, 14.8 and 32.9 ms and v2.1 gave 2.7, 14.7 and 38.8 ms on identical code.  Wherever the release documents quote them (the manual's Appendix B, in `74b4848`), they give order-of-magnitude values on the developers' machine (about 2 to 3, 15 and 35 to 40 ms per call on the 240-, 560- and 764-assembly cores), with a pointer to CALC-004 for the controlled timing, and they make no ratio-to-v0 claim.  The release notes and this manifest quote no per-call time.

## 6. Follow-up list (in the release notes)

| Item | Source | Where |
|---|---|---|
| 1. Four test failure messages that name internal check ids | F-0355 (deferred past 2.0.0 by the Team Lead) | `toybwr/tests/test_physics.py:1015`, `:1022`, `:1233`; `toybwr/tests/test_batch_dependence.py:75` (line numbers at `dbafa59`) |
| 2. The data-copy message ends "(SPEC-TECH-001 5.5)" | D-0031 B4 | `tests/test_bwr_toy_data_copies.py:21` |
| 3. Test names and docstrings say "B0" | F-0362 item b (D-0032) | e.g. `toybwr/tests/test_step_baseline_metadata.py:108`, `:114`; `tests/test_bwr_toy_adapter.py`; the glossary defines B0 |
| 4. The user manual's PDF has no bookmarks | F-0400 (closed; the Team Lead's coordinator note, 2026-12-08) | `docs/bwr-toy/manual/bwr-toy-manual.pdf`, `docs/bwr-toy/manual/build_pdf.py`.  The programmer's manual's PDF has them (28) |

v1.1's Figure 3 item is dropped: Figure 3 is redrawn with a distinct k = 1.000 line (T-M4.8b-12).  v2.4.1's presentation item is dropped: the presentation is rebuilt on 2.0.0 in docs commit 5 (decision #23).

## 7. Before delivery (T-M7-2)

1. *(Done: findings, docs commits, QA and Beta verdicts, the final-head checks and Pete's sign-off, decision #23, are recorded above.)*
2. Get the Liaison's confirmation of the corrected CPGA notice (T-M4.12b-13), if it is not already recorded.
3. Recheck that the head is still `d66ef30`, that the tag `2.0.0` is still on `dbafa59`, and that the CPGA refs are still `8f657667…`.
4. Follow M7 plan v1.6 sections 3 and 4, as corrected by F-0405 (section 9): merge `--no-ff`, trim the record, verify against `origin/main` (`2de313f9`), push `claude/project-thread-grcbyg`, and open the PR with its base set to `main`.  The merge message cites decision #12 (2) and lists the internal tags `1.0.0`, `2.0.0-dev.1`, `2.0.0-dev.2` and `2.0.0`.  If the tags cannot be pushed, the release notes' version table gives the tag commit by hash.

## 8. Gates

- **M4→M5 gate:** the Team Lead holds it until the returns of M4.12b, M4.9b, M4.8b and M4.14 (D-0036 notes 4).
- **M5→M6 gate (T-M5b-7):** after the rework and my sweep.  On my side, the sweep finds only F-0144 open, with F-0146 and F-0355 deferred by ruling.
- **M7:** Pete signed off (decision #23).  T-M7-2 is the coordinator's: the merge, the push and the PR.

## 9. T-M7-2 dry run (D-0039; no merge into `/home/user/ga`)

I ran the merge in a scratch clone, never in `/home/user/ga`.  I made it with `git clone --shared --no-checkout /home/user/ga`, then checked out `origin/claude/project-thread-grcbyg` and ran `git merge --no-ff origin/toybwr-hardening` there.  I changed no ref, index or file in `/home/user/ga` or `/home/user/ga-team`, and I pushed nothing.

### 9.1 Starting state

| Item | Value |
|---|---|
| PR branch `claude/project-thread-grcbyg` (local and `origin`) | `104093a4ba47374c89538a71bf3d487e35fab6da`; 0 ahead and 0 behind its upstream |
| Uncommitted in `/home/user/ga` | 3 workspace files under `.devteam/bwr-toy-model/` (`docs/bwr-toy/presentation/CHANGES.md` modified; `findings/F-0403.md` and `reviews/QA-REVIEW-M6-presentation.md` untracked).  Commit or stash them before the merge |
| `toybwr-hardening` | `d66ef300c08bfec59645f1438afe535d6664e4af` |
| `origin/main` | `2de313f9fd1ecc6d00c83d6e9f746afc47066b52` |
| Local `main` | `00dad94d16a6ab0a64b9c709af1732090afa4ec9`: **stale**, one merge behind `origin/main` (F-0405) |
| `git merge-base claude/project-thread-grcbyg toybwr-hardening` | `00dad94`, **not** `2de313f9` as plan v1.6 step 2 says (F-0405) |
| PR branch's own changes since `00dad94` | 165 commits, all under `.devteam/bwr-toy-model/` (no other path) |

### 9.2 What the merge brings in

- **Clean merge.**  `git merge --no-ff` completes with no conflict.  The PR branch touches only `.devteam/bwr-toy-model/`, and `toybwr-hardening` never touches it.  The merge commit's parents are `104093a` and `d66ef30`.
- **Commits.**  The merge makes all 54 commits of `2de313f9..d66ef30` reachable, with the four tags on them.  Because the base is `00dad94`, it also brings the 7 commits of `00dad94..2de313f9`, which end in the PR #10 (CPGA) merge.  Those are already on `origin/main`, so they add nothing to the pull request's diff.
- **The pull request's product diff,** `git diff --name-status 2de313f9...<merge>` outside `.devteam/`: **93 files, 59 added, 33 modified, 1 deleted.**  It equals `git diff --name-status 2de313f9 d66ef30` line for line, as plan step 4 requires:

```
M	README.md
M	benchmarks/analyze.py
M	benchmarks/run_benchmark.py
M	benchmarks/run_reference_ga.py
M	docs/bwr-toy/manual/build_pdf.py
M	docs/bwr-toy/manual/bwr-toy-manual.md
M	docs/bwr-toy/manual/bwr-toy-manual.pdf
M	docs/bwr-toy/manual/figures/fig-cycle-history.png
M	docs/bwr-toy/manual/figures/fig-geometry.png
M	docs/bwr-toy/manual/figures/fig-kinf-and-power.png
M	docs/bwr-toy/manual/figures/fig-variants.png
M	docs/bwr-toy/manual/make_figures.py
M	docs/bwr-toy/manual/make_variants.py
M	docs/bwr-toy/manual/manual.css
M	docs/bwr-toy/presentation/README.md
M	docs/bwr-toy/presentation/build_slides.py
M	docs/bwr-toy/presentation/figures/fig-burnup.png
M	docs/bwr-toy/presentation/figures/fig-cores.png
M	docs/bwr-toy/presentation/figures/fig-keff.png
M	docs/bwr-toy/presentation/figures/fig-kinf.png
D	docs/bwr-toy/presentation/figures/fig-mflcpr.png
A	docs/bwr-toy/presentation/figures/fig-pbpr.png
M	docs/bwr-toy/presentation/figures/fig-power-boc.png
M	docs/bwr-toy/presentation/figures/fig-rods-cycle.png
M	docs/bwr-toy/presentation/figures/fig-sizes.png
M	docs/bwr-toy/presentation/make_slide_figures.py
M	docs/bwr-toy/presentation/narration.md
M	docs/bwr-toy/presentation/toy-bwr-core-models-slides.pdf
M	docs/bwr-toy/presentation/toy-bwr-core-models.mp4
A	docs/bwr-toy/programmers-manual/appendices/appendix-a-model-functions.md
A	docs/bwr-toy/programmers-manual/appendices/appendix-b-model-toybwr.md
A	docs/bwr-toy/programmers-manual/appendices/appendix-c-checks.md
A	docs/bwr-toy/programmers-manual/appendices/appendix-d-version.md
A	docs/bwr-toy/programmers-manual/appendices/appendix-e-cli.md
A	docs/bwr-toy/programmers-manual/appendices/appendix-f-init.md
A	docs/bwr-toy/programmers-manual/appendices/appendix-g-main.md
A	docs/bwr-toy/programmers-manual/appendices/symbol-table.md
A	docs/bwr-toy/programmers-manual/build_pdf.py
A	docs/bwr-toy/programmers-manual/bwr-toy-programmers-manual.md
A	docs/bwr-toy/programmers-manual/bwr-toy-programmers-manual.pdf
A	docs/bwr-toy/programmers-manual/check_citations.py
A	docs/bwr-toy/programmers-manual/make_listings.py
M	docs/bwr-toy/report.md
A	docs/bwr-toy/user-guide/bwr-toy-user-guide.md
A	docs/glossary.md
M	ssga/bwr_toy.py
M	ssga/data/bwr_toy_data.json
M	ssga/data/bwr_toy_data_560.json
M	ssga/data/bwr_toy_data_764.json
M	ssga/reference_ga.py
A	tests/make_bwr_adversarial_set.py
A	tests/make_bwr_regression_baseline.py
A	tests/test_bwr_toy_adapter.py
A	tests/test_bwr_toy_data_copies.py
A	tests/test_bwr_toy_regression.py
A	tests/test_cpga_usage_shim.py
A	tests/test_integration_workers.py
A	tests/test_saved_results_stamp.py
A	tests/test_toybwr_suite.py
A	toybwr/__init__.py
A	toybwr/__main__.py
A	toybwr/checks.py
A	toybwr/cli.py
A	toybwr/data/bwr_toy_data.json
A	toybwr/data/bwr_toy_data_560.json
A	toybwr/data/bwr_toy_data_764.json
A	toybwr/model.py
A	toybwr/tests/__init__.py
A	toybwr/tests/conftest.py
A	toybwr/tests/data/bwr_toy_adversarial_set.npz
A	toybwr/tests/data/bwr_toy_batch_set.json
A	toybwr/tests/data/bwr_toy_regression_baseline_2.0.0-dev.1.json
A	toybwr/tests/data/bwr_toy_regression_baseline_2.0.0-dev.1.npz
A	toybwr/tests/data/bwr_toy_regression_baseline_2.0.0-dev.2.json
A	toybwr/tests/data/bwr_toy_regression_baseline_2.0.0-dev.2.npz
A	toybwr/tests/data/bwr_toy_regression_baseline_2.0.0.json
A	toybwr/tests/data/bwr_toy_regression_baseline_2.0.0.npz
A	toybwr/tests/data/bwr_toy_regression_baseline_v0.json
A	toybwr/tests/data/bwr_toy_regression_baseline_v0.npz
A	toybwr/tests/lock_limits.py
A	toybwr/tests/test_batch_dependence.py
A	toybwr/tests/test_cli.py
A	toybwr/tests/test_control_cells.py
A	toybwr/tests/test_cycle.py
A	toybwr/tests/test_data_files.py
A	toybwr/tests/test_errors.py
A	toybwr/tests/test_final_baseline_metadata.py
A	toybwr/tests/test_isolation.py
A	toybwr/tests/test_physics.py
A	toybwr/tests/test_regression.py
A	toybwr/tests/test_step_baseline_metadata.py
A	toybwr/tests/test_version.py
A	toybwr/version.py
```

- **The team record,** `git diff 2de313f9 <merge> -- .devteam/bwr-toy-model`: 3,635 files added, 412.7 MB.  No other `.devteam/` path changes.
- **`git diff 2de313f9 <merge> -- .devteam/sexual-selection-ga` is empty (F-0285).**  The diff has no files.

### 9.3 What the `.devteam` trim will remove

Plan v1.6 section 4: remove the prototype export copies from the PR branch in one commit (`git rm -r --cached`), with the paths added to `.devteam/bwr-toy-model/.gitignore`.  I found every tracked directory that holds a code export (a `toybwr/` or `ssga/` package tree).  These are the 20 roots below.  Each one is a `git archive` of a recorded commit, sometimes with a recorded patch, or a byte copy of one.  The `EXPORTS.txt`, build note or notebook beside each says how to rebuild it.  The tree hash is the git tree object at the PR head `104093a`.

| Path under `.devteam/bwr-toy-model/` | Files | MB | Git tree hash |
|---|---|---|---|
| `build/prototypes/cells/export/` | 62 | 10.87 | `b86cb5c5722d0705d658dfe5bc72273cb3746338` |
| `build/prototypes/solver/checks-T-M4.9b-6/slot-a/hd/` | 46 | 12.57 | `9cc82f2e0b63bd133ec04307f66dfcb5cd5f9ca1` |
| `build/prototypes/solver/checks-T-M4.9b-6/slot-a/v0/` | 12 | 0.16 | `b12f94c947558233b998d520b9ce287fcfae03ef` |
| `build/prototypes/solver/checks-T-M4.9b-6/slot-b/hd/` | 46 | 12.57 | `9cc82f2e0b63bd133ec04307f66dfcb5cd5f9ca1` |
| `build/prototypes/solver/checks-T-M4.9b-6/slot-b/v0/` | 12 | 0.16 | `b12f94c947558233b998d520b9ce287fcfae03ef` |
| `build/prototypes/solver/ck/` | 701 | 84.73 | `32cdec7eb03a2c34a88243a88434931b6a1dc47e` |
| `build/prototypes/solver/seam-M4.4/` | 700 | 84.71 | `00632740c220a09ae9282621bfc928a04cefbad1` |
| `build/prototypes/solver/va/` | 675 | 78.23 | `b9ba8f5cb73b8414f44ff352bd787e5f5d3dbd7b` |
| `build/prototypes/solver/wtd-T-M4.4-8/slot-a/hd/` | 36 | 6.71 | `99223688f0e1b507c59bfb00b54b9e50df3ecdfc` |
| `build/prototypes/solver/wtd-T-M4.4-8/slot-a/v0/` | 12 | 0.16 | `b12f94c947558233b998d520b9ce287fcfae03ef` |
| `build/prototypes/solver/wtd-T-M4.4-8/slot-b/hd/` | 36 | 6.71 | `99223688f0e1b507c59bfb00b54b9e50df3ecdfc` |
| `build/prototypes/solver/wtd-T-M4.4-8/slot-b/v0/` | 12 | 0.16 | `b12f94c947558233b998d520b9ce287fcfae03ef` |
| `build/prototypes/solver/wth-T-M4.9-6/slot-a/v0/` | 12 | 0.16 | `b12f94c947558233b998d520b9ce287fcfae03ef` |
| `build/prototypes/solver/wth-T-M4.9-6/slot-a/v2/` | 42 | 10.61 | `a72403ca9971c4467b5c929880f423dbdf1d6d88` |
| `build/prototypes/solver/wth-T-M4.9-6/slot-b/v0/` | 12 | 0.16 | `b12f94c947558233b998d520b9ce287fcfae03ef` |
| `build/prototypes/solver/wth-T-M4.9-6/slot-b/v2/` | 42 | 10.61 | `a72403ca9971c4467b5c929880f423dbdf1d6d88` |
| `build/prototypes/solver/wth-T-M4.9b-6/slot-a/v0/` | 12 | 0.16 | `b12f94c947558233b998d520b9ce287fcfae03ef` |
| `build/prototypes/solver/wth-T-M4.9b-6/slot-a/v2/` | 46 | 12.57 | `9cc82f2e0b63bd133ec04307f66dfcb5cd5f9ca1` |
| `build/prototypes/solver/wth-T-M4.9b-6/slot-b/v0/` | 12 | 0.16 | `b12f94c947558233b998d520b9ce287fcfae03ef` |
| `build/prototypes/solver/wth-T-M4.9b-6/slot-b/v2/` | 46 | 12.57 | `9cc82f2e0b63bd133ec04307f66dfcb5cd5f9ca1` |
| **Total** | **2,574** | **344.7** | |

- **Notes on what is cited.**
  - `solver/va/` is the byte copy of `v0/` that QA's A/A check cites by its file-level SHA-256, `9ae9360fb4c0107e3e93f6dc234a392d9b67426f11c96e980dc76bf1ab27419e` (675 files).
  - `solver/ck/` and `solver/seam-M4.4/` are `git archive` of `7038417` plus `ck-M4.3.patch` and `seam-M4.4.patch`.
  - `cells/export/` is `git archive 25ca531` plus `cells-prototype.patch`.  CALC-016 reads it directly, so CALC-016 needs that export rebuilt first after the trim.
  - The slot trees are the CALC-004 timing exports.  Their `EXPORTS.txt` and `slot-hashes.tsv` stay.
- **What stays.**  Every file beside these roots stays: run scripts, raw results (`*.jsonl`), logs, `EXPORTS.txt`, `slot-hashes*.tsv`, patches and notes.
- **After the trim:** the record holds **1,061 files, 67.9 MB** (from 3,635 files, 412.7 MB).  That is the count and size for the PR description (plan section 4, "Pete's say").
- **Not trimmed, for the coordinator's call.**
  - The 52 files (9.7 MB) under `_runs/` that were committed before `_runs/` was gitignored.
  - The workspace copies of the shipped docs under `docs/bwr-toy/`, including a second 22.0 MB MP4.
  - Neither is a prototype export, so plan section 4 does not name them.

### 9.4 F-0405: two corrections to plan v1.6 for the real run

1. **Step 2 says the two branches share base `2de313f9`.**  The real merge base is `00dad94`.  The merge is still clean, and it also brings the PR #10 commits, which are already on `origin/main`.
2. **Step 4 says `git diff main...HEAD`.**  The local `main` is at `00dad94`.  With it, the outside-`.devteam` diff would list 424 files instead of 93, because the 334 CPGA files of PR #10 would appear.  Use `origin/main`, or `2de313f9`, in every step-4 check, and set the PR base to `main` on the remote, as step 5 already says.

Neither point changes a shipped file or blocks the merge.


## 10. Trim record (T-M7-2, Liaison, 2026-12-08)

The Liaison removed the 20 prototype export roots in section 9.3 and the workspace copy of the narrated MP4, which matches `docs/bwr-toy/presentation/toy-bwr-core-models.mp4` byte for byte.  Each root can be rebuilt from its listed tree hash.  A rerun of CALC-016 first rebuilds `build/prototypes/cells/export/` with `git archive 25ca531` plus `cells-prototype.patch`.
