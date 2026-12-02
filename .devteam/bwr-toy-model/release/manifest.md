---
id: REL-MANIFEST-2.0.0
type: manifest
author_role: release-manager
milestone: M6
version: 1.1
status: in-review
owner: team
inputs: [D-0033 (F-0326 sweep; M5→M6 gate), D-0031 v1.1 B4 (T-M6-2), D-0032, release/M7-release-plan.md v1.4, release/team-branch.md v5, release/release-notes.md v1, findings/ (all), findings/F-0355.md, findings/F-0362.md, reviews/QA-REVIEW-M4.8-docs.md v1.2, reviews/QA-REVIEW-M4.9.md, reviews/QA-REVIEW-M5.md, reviews/QA-RERUN-*.md, reviews/BETA-WALK-M5.md, tests/TEST-RESULTS-2.0.0.md v2, 02-plan/team.md, "toybwr-hardening at 25ca531"]
visible_to: [team-lead, liaison, release-manager, qa-reviewer]
---

# Release manifest 2.0.0

I assembled this manifest at T-M6-2 for the toy BWR model 2.0.0, on the branch head I recorded in T-M4.9-8. **Verdict (v1.1, after the D-0033 sweep): ready except for the customer's M7 sign-off.** The open-findings item is now met (section 4, item 1). v1 recorded it as failed and raised F-0326; F-0326 is closed.

## 1. What is released

| Item | Value |
|---|---|
| Product | Toy BWR core model, package `toybwr`, with the GA-side name `ssga.bwr_toy` |
| Version | `2.0.0` (`MODEL_VERSION`) |
| Identifiers | 240: `bwr-toy-2.0.0+data.4b40e548443b`; 560: `bwr-toy-2.0.0+data.563ac062b072`; 764: `bwr-toy-2.0.0+data.7aee4f6596df` |
| Package type | Codebase: repository-ready, delivered as one pull request into `main` (M7 plan v1.4) |
| Repository | `/home/user/ga`, worktree `/home/user/ga-team` |
| Branch | `toybwr-hardening` (local, not pushed) |
| Base | `2de313f9fd1ecc6d00c83d6e9f746afc47066b52` (`main`) |
| Recorded head | `25ca531a8f428779c6bd8abd68ec02d0d6eaa183` (docs commit 2) |
| Release notes | `release/release-notes.md` |

## 2. Tags

All three are annotated and local. None is pushed. The M7 merge keeps each tagged commit reachable from the pull request.

| Tag | Tag object | Commit | Meaning |
|---|---|---|---|
| `1.0.0` | `7e0fab1f64fe18acf159b8994f67e67c9153f5cd` | `b1f1c6fd047d3b11602bd79b6fbed5920bac714e` | Internal step: hardening, no number moved |
| `2.0.0-dev.1` | `eb103bce542e1cda77f1165ee708e62cb12d007f` | `94cc5e7c3b4a660799ec6c70835f0b0027705ba5` | Internal step: hot worth 0.22 |
| `2.0.0` | `0c7390d60ecc282feebb0182a8fea927fc247c90` | `c477d3b769c110826707e58f1c3e891a25f1bb75` | **The release** |

The six commits after `2.0.0` (`d90131e`, `f729ca8`, `ebc0cc7`, `dd78c52`, `cdbb624`, `25ca531`) touch only tests, `benchmarks/analyze.py`, `docs/` and `README.md`. No model file, data file or baseline changes after the tag (`release/team-branch.md`, "Ready state").

## 3. Shipped files

These are the 59 files that the pull request changes outside `.devteam/` (`git diff --name-status 2de313f9..25ca531`): 42 added and 17 changed. The `.devteam/bwr-toy-model/` team record travels separately on the PR branch (M7 plan v1.4 section 4).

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
| `toybwr/tests/data/bwr_toy_regression_baseline_2.0.0.json` | added |
| `toybwr/tests/data/bwr_toy_regression_baseline_2.0.0.npz` | added |
| `toybwr/tests/data/bwr_toy_regression_baseline_v0.json` | added |
| `toybwr/tests/data/bwr_toy_regression_baseline_v0.npz` | added |
| `toybwr/tests/lock_limits.py` | added |
| `toybwr/tests/test_batch_dependence.py` | added |
| `toybwr/tests/test_cli.py` | added |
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
- **GA side:** `ssga/bwr_toy.py` (shim) and the three `ssga/data/` copies.
- **Tests:** 22 files under `toybwr/tests/`, including the six baseline files and the two stored test sets, and 9 under `tests/`, including the two generators.
- **Scripts:** `benchmarks/analyze.py`, `benchmarks/run_benchmark.py`, `benchmarks/run_reference_ga.py`.
- **Documentation:** the manual (Markdown, PDF, build script, CSS, figure scripts and figures), the user guide, `docs/bwr-toy/report.md`, `docs/glossary.md` and `README.md`.

## 4. Release checklist (B10)

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | No open findings; nothing deferred without a logged decision | pass (v1.1), apart from F-0144 and the two deferrals | After the D-0033 sweep, three findings are not `closed`. **F-0144** (escalated, customer-owned) closes at Pete's sign-off. **F-0146** (deferred) is deferred by the Team Lead's ruling and recorded in the lessons appendix. **F-0355** (deferred) is deferred by the Team Lead's ruling and is item 1 of the release notes' follow-up list. F-0266 was closed outright by QA. F-0326 is closed. *(v1: FAIL, 26 not closed; raised as F-0326.)* |
| 2 | All tests pass | pass | On a clean export of the head `25ca531`: `toybwr/tests` 397 passed, 8 skipped; `tests` 228 passed, 1 skipped; both lock readers pass in separate processes (18 passed and 2 skipped; 19 passed). These match the Test Engineer's run on `cdbb624` (TEST-RESULTS-2.0.0 v2, section K). All skips are version-gated and named in `release/team-branch.md`. |
| 3 | QA verdicts are pass | pass | QA-REVIEW-M4.8-docs v1.2: **pass** on `25ca531`. QA-REVIEW-M4.9: pass with fixes (fixes text only, done in INTEG v2). QA-REVIEW-M5: pass with fixes. QA-RERUN-CALC-014: pass. Each "with fixes" was followed by the fix dispatch the Team Lead recorded. |
| 4 | Beta and appendix walkthroughs confirmed | pass, with the M7 confirmation still to come | BETA-WALK-M5 v4; the Beta Tester confirmed F-0335, F-0351, F-0361 and every F-0362 item on `25ca531`. The customer's appendix confirmation comes with the M7 card (T-M7-1). |
| 5 | Team matches `02-plan/team.md`; omitted roles covered | pass | All eleven roles are on the team; none is omitted. |
| 6 | Docs match the delivered version | pass | QA T-M4.8-8 on `25ca531`: names, keys, defaults and numbers match the code; no PENDING mark, team header or internal decision id remains in the public docs. My search of the manual, guide, glossary, report and README at `25ca531` finds no "PENDING". |
| 7 | **Glossary appendix included** | pass | Manual Appendix H and user guide Appendix G (also in the PDF); `docs/glossary.md` ships. |
| 8 | **Calculation notebooks included** as supporting material, QA-reproduced ones marked | pass | In the team record, `build/calcs/` (section 5). |
| 9 | **Literature review included**, QA-verified citations marked | pass | In the team record, `research/` (section 5). |
| 10 | Docstrings present (per QA) | pass | QA-REVIEW-M4.10 (F-0278, closed), QA-REVIEW-M4.3-M4.4 and QA-REVIEW-M5 check the docstrings of the model, CLI, checks and the scripts. |
| 11 | No secrets or test credentials in the package | pass | A search of the 59 shipped files at `25ca531` for keys, tokens, passwords and private-key headers finds nothing. |
| 12 | Customer sign-off (M7) | **waiting** | The Liaison brings the M7 package and the sign-off card to the customer (T-M7-1). I deliver only after the Liaison confirms sign-off. |
| 13 | Branch ready (T-M4.9-8) | pass | `release/team-branch.md` v5: clean history, three tags, all baselines, no `.devteam` on the branch, permitted paths after the tag, validity rule holds. |

## 5. Supporting material (in the team record, `.devteam/bwr-toy-model/`)

**Calculation notebooks (`build/calcs/`).** "QA-reproduced" means QA reran the notebook and recorded the result.

| Notebook | QA-reproduced |
|---|---|
| CALC-001 benchmark expected values | no |
| CALC-002 solver cost profile | no |
| CALC-003 regression noise floor | **yes** (QA-RERUN-CALC-003) |
| CALC-004 timing overhead | no rerun; QA recomputed every WT-h reading from the raw file (QA-REVIEW-M4.9) |
| CALC-005 research addendum checks | **yes** (QA-RERUN-CALC-005) |
| CALC-006 diffusion verification | **yes** (QA-RERUN-CALC-006, -v2, -v4; QA-REVIEW-M5 reran v4.5 on `c477d3b`, 165 of 165 checks) |
| CALC-007 solver candidates | **yes** (QA-RERUN-CALC-007) |
| CALC-008 class S derived limits | **yes** (QA-RERUN-CALC-008-v1, -v2) |
| CALC-009 before and after hot worth | **yes** (QA-RERUN-CALC-009) |
| CALC-011 timing calibration | **yes** (QA-RERUN-CALC-011) |
| CALC-012 batch dependence | **yes** (QA-RERUN-CALC-012, -v2) |
| CALC-014 final version report | **yes** (QA-RERUN-CALC-014). Its inputs did not change after the tag, so QA cites it without a rerun (D-0031 B3 item 3). |

**Literature review (`research/`).** `literature-review.md`, `literature-addendum-01.md`, `benchmarks.md`, `RES-REV-M4.7-001.md` and its addendum, `RES-PROV-SRC-001.md` and `RES-CIT-CHECK-D-0028.md`. QA citation checks: QA-CIT-001 to QA-CIT-004 (verdicts pass or pass with fixes).

## 6. Follow-up list (in the release notes)

| Item | Source | Where |
|---|---|---|
| Four test failure messages that name internal check ids | F-0355 (deferred past 2.0.0 by the Team Lead) | `toybwr/tests/test_physics.py:985`, `:992`, `:1203`; `toybwr/tests/test_batch_dependence.py:75` |
| The data-copy message ends "(SPEC-TECH-001 5.5)" | D-0031 B4 | `tests/test_bwr_toy_data_copies.py:20` |
| Test names and docstrings say "B0" | F-0362 item b (D-0032) | e.g. `toybwr/tests/test_step_baseline_metadata.py:108`, `:114`; `tests/test_bwr_toy_adapter.py:411`; the glossary defines B0 |
| Figure 3's line at k = 1.000 looks like a gridline (polish) | F-0362, Beta Tester's note | `docs/bwr-toy/manual/make_figures.py`, `figures/fig-cycle-history.png` |

## 7. Before delivery (T-M7-2)

1. *(Done in v1.1: the D-0033 sweep left only F-0144, F-0146 and F-0355, each ruled.)*
2. Get the Liaison's confirmation of the customer's M7 sign-off (item 12).
3. Recheck that the head is still `25ca531`, and that the CPGA refs are still `8f657667…`.
4. Follow M7 plan v1.4 sections 3 and 4: merge `--no-ff`, trim the record, verify, push `claude/project-thread-grcbyg`, open the PR with base `main`. If the tags cannot be pushed, the release notes' version table already gives the tag commit by hash.

## 8. Gates (v1.1)

- **M4→M5 gate (T-M4.9-10):** held by the Team Lead in D-0033.
- **M5→M6 gate (T-M5-7):** held under D-0033. Its condition is that the F-0326 sweep returns with only the customer-owned F-0144 and the deferred F-0146 left. The sweep returned those two plus F-0355, which is deferred by the Team Lead's ruling and confirmed by its finder; I have reported this to the Team Lead in F-0326. D-0033 says the gate need not go back to the Team Lead before the card to Pete.
- **M7:** waits on Pete's sign-off (T-M7-1). T-M7-2 runs only after the Liaison records it.
