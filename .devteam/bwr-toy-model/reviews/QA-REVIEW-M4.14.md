---
id: QA-REVIEW-M4.14
type: review
author_role: qa-reviewer
milestone: M4.14
version: 1
status: in-review
owner: team
inputs: ["D-0036 (Phase D step 6; T-M4.14-5)", "01-spec/components/programmers-manual.md (v1: sections 2 to 4, done checks 1 to 8)", "docs commit 4416000 on toybwr-hardening (parent dbafa59, T2), read by git archive", "T2 dbafa59 (tag 2.0.0), read by git archive", "docs/bwr-toy/manual/bwr-toy-manual.md at 4416000", "build/logs/D-0036-eng/docs-commit.txt"]
visible_to: [team-lead, writer, engineer, test-engineer, architect, qa-reviewer, liaison, release-manager]
---

# QA review QA-REVIEW-M4.14 of the programmer's manual (T-M4.14-5)
Verdict: **pass**

The programmer's manual matches the code at T2. Every code reference resolves, every signature and claim I checked is right, and the Section 17 example runs as printed. It has no line pointers and no internal ids. I found nothing to fix.

## 1. What I reviewed, and on what

- **The document.** `docs/bwr-toy/programmers-manual/bwr-toy-programmers-manual.md` (582 lines, new in `4416000`). As the spec says, there is no PDF of it.
- **The code.** The docs commit changes nothing under `toybwr/`, so the code is T2 (`dbafa59`, tag `2.0.0`). I used `git archive` exports of `/home/user/ga-team` and made no git writes.
- **Environment.** Python 3.13, Linux, run from the root of the export.

## 2. Done checks (spec section 4)

| # | Check | Result |
|---|---|---|
| 1 | Every equation mapped | **Pass.** Table 3 (Section 19) has a row for each of Eq. 1 to 15 of the user manual at `4416000`. Each row names a function that exists. |
| 2 | Every method mapped | **Pass.** Table 3 also has rows for the unnumbered methods of manual 4.1 to 4.10: the outline, the loading order and the control cells (4.1); decoding and encoding (4.2); the standalone solve (4.4); rod groups, rod order, sequence mode and the critical search (4.5); exposures at the target (4.6); and the stuck-rod choice (4.9). The control-cell text also has its own Section 8. |
| 3 | Every public name named | **Pass.** All 14 names in `toybwr.__all__`, every public `ToyBWR` attribute and method of the interface, and every result key are in the Section 20 index and in the section that explains them. |
| 4 | Every code reference resolves | **Pass.** I wrote a script that imports `toybwr` at T2 and resolves every backticked name (329 tokens). All resolve. The only tokens that are not code names are the notation `ToyBWR.attribute` and `ToyBWR.method`, and data file names, which exist in `toybwr/data` and `toybwr/tests/data`. Two data keys, `geometry.quarter_grid` and `geometry.core_radius_nodes`, are not in any shipped file. The manual correctly calls them a legacy form that no shipped file uses, and the code accepts them (`toybwr/checks.py` and `ToyBWR.__init__`). |
| 5 | Correct | **Pass, for the rows and claims I read in the code.** These include the octant assertion on the blade set; the `rod_fraction` formulas; the Illinois search with its 1.1 extrapolation factor and the clip to [0.05·x_max, x_max]; `_cycle_length` (the −1e-4 slope floor and the limit of 2·dE); `_SEAM_MAX_ITER` = 5000; the signatures of `haling_shape`, `critical_search` and `state_solve`; and `_finish_diagnostics` adding `model_version`. Section 8's counts match the model: 22 cells in the base core's quarter, 17 with a blade, 10 rod groups and 11 nodes never rodded. |
| 6 | The example runs | **Pass.** I ran the Section 17 example as printed from the repository root, both from standard input and as a file, with default threads and with one thread. The output matches the printed output exactly, ending with "model: bwr-toy-2.0.0+data.4b40e548443b" and "L_efpd 545.7 cv 0.0". It takes about 0.85 s. |
| 7 | Stand-alone | **Pass, for the parts QA checks.** There are no line numbers, no decision numbers, no finding, dispatch or task ids, and no spec section numbers. It cites the user manual by section, equation and table, and names "the project lead" as the user manual does. Whether the two Beta Tester changes can be made from it is for T-M4.14-6. |
| 8 | Agrees with the user manual | **Pass.** It repeats few numbers. Apart from the example output, the counts in Section 8 agree with the user manual's Figure 1 caption and Appendix B. |

## 3. Other observations (not findings)

- The test-file table lists every test module except `toybwr/tests/__init__.py`, which is empty. That is reasonable.
- It spells "center" throughout (5 uses), as the user manual does.

## Findings

None.
