---
id: QA-REVIEW-M4.8b-docs
type: review
author_role: qa-reviewer
milestone: M4.8b
version: 1.2
status: in-review
owner: team
inputs: ["D-0036 (Phase D step 6; T-M4.8b-8, T-M4.9b-7)", "D-0038 (T-M4.8b-16)", "log/decisions.md row 21", "docs commit 3, d614576 (parent 74b4848), read by git archive", "build/logs/D-0038-eng/docs-commit-3.txt", "docs commit 4416000 on toybwr-hardening (parent dbafa59 = tag 2.0.0), read by git archive", "build/logs/D-0036-eng/docs-commit.txt", "build/logs/D-0036-eng/rule-copy-grep.txt", "build/calcs/CALC-014-final-version-report.ipynb v2.1 (SHA-256 98e65378…, and the text-only edit b3e5fa28…)", "build/calcs/CALC-015-before-after-control-cells.ipynb v1.1 (SHA-256 c4af5ad9…)", "build/calcs/CALC-006-diffusion-verification.ipynb v5", "build/calcs/CALC-012-batch-dependence.ipynb v5", findings/F-0382.md, findings/F-0390.md, QA-REVIEW-M4.8-docs, QA-REVIEW-M4.14]
visible_to: [team-lead, writer, engineer, test-engineer, architect, qa-reviewer, liaison, release-manager]
---

# QA review QA-REVIEW-M4.8b-docs of the 2.0.0 docs commit (T-M4.8b-8)
Verdict: **pass with fixes** (v1); **pass** on the follow-up docs commit `74b4848` (v1.1, section 8); **pass** on docs commit 3, `d614576` (v1.2, section 9)

The docs commit `4416000` matches the model at T2. Every number I checked agrees with CALC-014 v2.1, CALC-015 v1.1, CALC-006 v5 and CALC-012 v5. Figures 1 and 4 are drawn from the model's own `cell` and `cell_bladed`, and they regenerate pixel for pixel. No PENDING mark, team header, internal finding or task id, or must-not-ship file is in the commit, and "center" is used throughout. I found three small fixes, all polish, in F-0393. One item is open with the Team Lead and is noted, not failed: manual Appendix B's wall times (section 6).

## 1. What I reviewed, and on what

- **The commit.** `4416000` on `toybwr-hardening`, whose parent is `dbafa59` (T2, tag `2.0.0`). I used `git archive` exports of `/home/user/ga-team` and made no git writes. The Engineer's record is `build/logs/D-0036-eng/docs-commit.txt`.
- **What it changes.** The manual (Markdown and PDF), its four figure PNGs, `make_figures.py`, `make_variants.py`, the presentation README (two lines), the new programmer's manual, the user guide and the glossary. The programmer's manual has its own review, QA-REVIEW-M4.14 (pass).
- **Validity.** `git diff --name-only dbafa59 4416000` lists only files under `docs/`. Nothing outside the paths allowed after T2 changes, so the model is T2.
- **Environment.** Python 3.13, Linux. Every run was in my scratch area, outside `_runs/`.

## 2. Results

| Check (D-0036) | Result |
|---|---|
| Numbers against CALC-014 v2.1, CALC-015 v1.1, CALC-006 v5 and CALC-012 v5 | **Pass** (section 3) |
| Figures 1 and 4 against `cell` and `cell_bladed` at T2 | **Pass** (section 4) |
| F-0390 items 1 and 2: Figure 4, `make_figures.py:44`, `make_variants.py:279`, the rule-copy grep | **Confirmed** (section 4), with a note on the grep record (F-0393 item 3) |
| PDF | **Pass.** I rebuilt it from the Markdown with `build_pdf.py`. Its text is identical to the shipped PDF: 90 pages, with images on pages 8, 11, 50 and 65. There are no PENDING marks, no raw `$$`, no "centre", no "decision #", no "F-0" and no "SPEC-". The one "KaTeX" hit is the build credit |
| No PENDING mark, team YAML header, internal id or must-not-ship file | **Pass with one fix** (section 5; F-0393 item 1) |
| "center" used consistently | **Pass** (section 5) |
| User guide examples | **Pass.** `python -m toybwr --reference` at T2 prints exactly the guide's row (717.4, 0.0, 24, 28.80, 1.296, 2.536, 0.0141, 0.296), and the 13.10 snippet prints `22 (60,) 17` |
| F-0382 (CALC-014 v2.1) | **Confirmed and closed** (section 7) |
| Appendix B line 1176 wall times | **Noted, open with the Team Lead** (section 6) |

## 3. Numbers

I extracted every number this commit adds to the manual, the guide and the glossary, and found each one in a calc output.
- **CALC-014 v2.1.** The reference pattern: 717 EFPD (717.42030282), 24 fresh assemblies, 28.80 M$, PBPR 1.296 (RPF 2.54), SDM +0.0141 Δk, and the end of cycle at about 18.3 GWd/t (717.42 EFPD × 15.84 / 620). The random-loading table: 240: 21.8 (4.98) EFPD, 0.283 (0.0562); 560: 120 (7.9), 1.03 (0.13); 764: 114 (14.5), 1.62 (0.27). Also the Kendall tau of 0.58 with 24 of 30, the medians 527, 642 and 713 EFPD, the R values 0.01049 → 0.01058, 0.00636 → 0.00527 and 0.00458 → 0.00432, `rpf_max` 2.4648 → 2.5365, and the regression row 66.6 (5.33), 1.66 (0.0493).
- **CALC-015 v1.1.** The feasible share on 240, 10.7% → 9.3% (32 → 28 of 300). The five-seed results: 560: 0, 25.7, 45.8, 53.7 and 77.0 EFPD; 764: shortfall 0 to 47.6 EFPD, cv 0.006 to 0.308, and seed 1's 622 EFPD with 77 fresh assemblies (93.10 M$), PBPR 1.046 (RPF 2.05) and SDM 0.0600 Δk (cv 0.046). Also the falls in k_stuck of 0.0235, 0.0244 and 0.0249.
- **CALC-006 v5.** Table 12-1's five maps are above 1 × 10⁻⁴, up to 1.3416 × 10⁻⁴, with the margin of 9.9964 × 10⁻⁵ at set 334 and the maximum DR of 0.979420 at set 310. These agree with SPEC-COMP-M4.13-CELLS 8. The guide's "about 1.4 × 10⁻⁴" and "five maps" agree too.
- **CALC-012 v5.** The batch effect: up to 1.9 × 10⁻⁴ on the 560 core, and 1.2 × 10⁻³ on power shape and 1.3 × 10⁻³ on `E_states` on the 764 core. Table 12-2's 764 row (1.2e-3, 1.6e-4, 8.4e-5, 1.3e-3, 8.2e-4) matches the 2.0.0 maxima (1.190e-3, 1.634e-4, 8.4e-5, 1.335e-3, 8.2e-4). The "typical effect" sentence (median at most 8.0 × 10⁻⁶ on `rpf_states` and 1.4 × 10⁻⁵ GWd/t on `E_states`, over the 67 random loading patterns) matches the 764 filler medians on 2.0.0, 7.99e-6 and 1.37e-5. So do the iteration counts (361 against 297). The glossary's "up to about 1 × 10⁻³" is a fair rounding of 1.2 × 10⁻³.
- **The model.** Cells per core: 22 / 17 / 11 nodes never rodded (240), 44 / 39 / 11 (560) and 62 / 52 / 14 (764). Rod groups: 10, 22 and 29. Figure 1's caption (1 center cell, 8 plane cells, 8 interior cells, and 5 edge cells holding 11 nodes) matches `np.bincount(m.cell)` and `m.cell_bladed` exactly.
- **Not touched by this commit.** 15.84 GWd/t, the uniform-core k-eff (1.0753, 1.0882, 1.0909), the RPFs and the dominance ratios are unchanged lines. They do not depend on the control cells.

## 4. Figures and F-0390

- **Regenerated.** In a scratch export of `4416000`, I ran `make_figures.py` and `make_variants.py figure`. All four PNGs are pixel-identical to the committed ones. The scripts print the counts 22/17/11, 44/39/11 and 62/52/14.
- **Figure 1.** I viewed it. Thick lines outline the cells. The center cell, the plane cells and the interior cells are shaded by kind, and the 11 hatched nodes are exactly the nodes of the unbladed cells: 46, 47, 48, 49, 52, 53, 54, 56, 57, 59 and 60. The caption says what has a blade and that the hatched nodes are never rodded. It no longer speaks of "2 × 2 cells starting at the symmetry plane".
- **Figure 4.** I viewed it. The three outlines are at the same scale, with the shading of Figure 1, and the caption's counts (22, 44 and 62 cells; 17, 39 and 52 with a blade) match the model.
- **F-0390 item 1 (Figure 4) and item 2 (`make_figures.py:44`).** `make_figures.py` no longer holds `ci, cj = i // 2, j // 2`; the cells come from `m.cell` and `m.cell_bladed`. `make_variants.py`'s old rule at line 279 is replaced in the same way. **Confirmed**, so the Engineer can close F-0390.
- **The rule-copy sweep.** My own `git grep` at `4416000` finds no copy of the cell rule in any docs script outside `presentation/`, which the ruling leaves as it is. The only matches left are `make_variants.py` lines 93, 98, 127 and 140, which are fuel-type and parity code, not the cell rule. The Engineer's record agrees in its conclusion. But its section A still shows the "centre" lines with line numbers from before the spelling change (F-0393 item 3).
- **Presentation README.** The new note says that the slides show the model before 2.0.0, that 2.0.0 centers the blades and leaves edge cells of fewer than four assemblies unbladed, and where to look in the manual. It is accurate, and the slides are unchanged, as the ruling says.

## 5. Shipping hygiene and spelling

- **PENDING and headers.** There is no PENDING mark in any shipped file. The guide and the glossary start with their titles, without the team YAML header. The manual and the programmer's manual keep their pandoc title blocks (title, subtitle, date), which are not team headers.
- **Must-not-ship.** `git ls-tree` of `4416000` holds neither `CHANGES.md`, nor the voice-pass notes, nor `readme-rows.md`, nor any `__pycache__`.
- **Internal ids.** There are no finding, dispatch, task or spec ids in the manual, guide, glossary, README note or programmer's manual. Two kinds of text remain:
  - **New in this commit:** "decision #18" in `make_figures.py` (docstring and a comment) and `make_variants.py` (a docstring). The docs leave decision numbers out on purpose (F-0362 a4), so this is F-0393 item 1.
  - **Already there before this commit:** the "SPEC-TECH-001 2.1, 9; F-0307 item 1" references in both scripts' docstrings, and the guide's quoted error message "(SPEC-TECH-001 5.5)", which is the model's real message, explained in place.
  - **Calculation references.** The manual's appendix of supporting calculations names CALC notebooks by design, as it did before. Its new rows cite CALC-014 (v2) and CALC-015 (v1), not v2.1 and v1.1. No number differs, so this is only polish (F-0393 item 2).
- **"center".** There is no "centre" in any shipped doc or script at `4416000`. The counts of "center" are: manual 22, `make_figures.py` 9, `make_variants.py` 7, presentation README 1, programmer's manual 5, guide 4 and glossary 2. Other British spellings ("neighbour", "normalised", and "analyse" in a code error message) were there before this commit and are outside the check. I note them only.

## 6. Open with the Team Lead: Appendix B line 1176

Line 1176 of the manual reads "Cost per pattern (batch of 300, one core; median of 5 calls) | 2.0 ms | 14.8 ms | 32.9 ms". These are CALC-014 v2's medians. The v2.1 rerun of the same code measured 2.7, 14.7 and 38.8 ms. The Team Lead's note in F-0382 says Appendix B should give order-of-magnitude values ("about 2 to 3, 15 and 35 to 40 ms per call") with a pointer to CALC-004, and no ratio to v0. The line has no ratio to v0, and the manual's "approximately 2 ms per pattern" for the base core (Section 9, line 783) fits either run. As the coordinator asked, I note this and do not fail on it. A ruling is coming, and the fix is a one-line text change.

## 7. F-0382: CALC-014 v2.1 confirmed by rerun

- **The rerun.** I copied CALC-014 v2.1 as the coordinator cited it (SHA-256 `98e65378…`, saved 09:49:13Z) into a scratch layout with the sibling notebooks and the manual folder it reads. I ran it from a clean kernel with `jupyter nbconvert --execute`, from 09:50 to 10:11Z. It took 20 min 43 s and exited 0.
- **The comparison.** I compared every code cell's source and output with the stored notebook. The sources are identical. Only cell 37 differs, in 8 lines, all of them Step 12 wall-clock times. My medians of 5 calls are 2.2, 14.0 and 39.7 ms, against v2.1's 2.7, 14.7 and 38.8 ms. Every model number repeats.
- **The text-only edit.** At 09:50:58Z, after the cited save, the stored file changed to SHA-256 `b3e5fa28…`. I diffed it against `98e65378…`. Only Markdown changed: the change note, the Check and Results text of Step 12, Conclusion 12 and How to reproduce. Every code cell and every output is the same. The edit labels Step 12 as unpaired wall-clock times, information only, shows v2 and v2.1 side by side, points to CALC-004, and draws nothing from the ratio to v0. That is the Team Lead's Step 12 rule in F-0382.
- **F-0382 item 1.** No PENDING row is left; the word appears only in the change-note history. Item 11 reads "pass" on `dbafa59`: 218 of 218 arrays byte-identical, with `tests/T2-bit-identity-D-0036.md` cited. Step 8 reads CALC-015 v1.1 and prints its SHA-256, `c4af5ad9…`, which matches the file.
- **F-0382 item 2.** Shares print as counts ("k of n (p%)", or "0 of n"). No rounded "0%" is left.
- **Docs against v2.1.** The numbers in section 3 hold for v2.1, since no model number changed.

**F-0382: confirmed and closed.**

## Findings

| ID | Type | Severity | Routed to | Summary |
|---|---|---|---|---|
| F-0393 | docs | polish | engineer | "decision #18" in `make_figures.py` and `make_variants.py`; the manual's appendix cites CALC-014 (v2) and CALC-015 (v1), not v2.1 and v1.1; section A of the rule-copy grep record predates the spelling change |

## Confirmations

| Finding | What I checked | Status |
|---|---|---|
| F-0390 items 1 and 2 | Section 4 | confirmed; the Engineer closes it |
| F-0382 | Section 7: rerun reproduces every model number; only Step 12's wall times differ, now labelled information only | **closed** |
| F-0385 item 4 (the Writer) | The guide and the manual now say "All `True` expected with the shipped settings" and explain that the test-only "sequence" mode can end outside tolerance. No "always converges" text is left | confirmed |

## 8. v1.1: the follow-up docs commit `74b4848` (parent `4416000`)

I worked from exports only. The Engineer's record is `build/logs/D-0036-eng/docs-commit-2.txt`.

- **Validity.** Since `dbafa59`, only `docs/` and `README.md` change.
- **Appendix B.** It now reads "about 2 to 3 ms / about 15 ms / about 35 to 40 ms" (order of magnitude), with a note on the shared machine and a CALC-004 (v4) pointer, and it makes no ratio-to-v0 claim. Section 9 item 1 says "about 2 to 3 ms". This closes the item in section 6 and matches the Team Lead's rule in F-0382. My own rerun medians (2.2 / 14.0 / 39.7 ms) fall within these ranges.
- **PDF.** It has 90 pages. PENDING, "centre", "decision #", "F-0", "SPEC-" and `$$` each appear 0 times.
- **Figures.** All four regenerate pixel for pixel. The hatching is now darker (hatch color #4d4d4d on #d9d9d9) and visible in Figures 1 and 4 at print size. The node numbers under the hatching in Figure 1 are a little fainter but legible.
- **Hygiene.** There are no team headers. The tree holds no `CHANGES.md`, voice-pass notes, `readme-rows.md`, `__pycache__` or `.pyc`. No finding, dispatch or task id appears in any shipped doc. The README row is new and correct.
- **F-0393:** items 1 to 3 are confirmed, and the finding is closed.
- **F-0381:** items 1 to 9 are confirmed (notes in the finding). The Beta Tester had already closed it, and I agree. The CPGA statement is right at `8f65766`: blend crossover on the genes, with no control cells.
- **Programmer's manual.** The Section 17 example is unchanged. The new code references (`checks.as_patterns`, `region_crossover`, `ssga/cpga.py`, `blend`) exist.
- **For information, not a finding.** A few British spellings remain outside the manual: "Normalised" in two guide table rows (lines 272 and 736), and "neighbouring" in a `make_figures.py` comment. "analyse" appears in a quoted code error message. Literature-review files are out of scope.

## 9. v1.2: docs commit 3, `d614576` (Pete's restructure, decision #21; T-M4.8b-16)

I worked from exports only and made no git writes. The programmer's manual part of this commit is in QA-REVIEW-M4.14 v1.1.

| Check | Result |
|---|---|
| The SDM note in 4.9 is gone | **Pass.** The only change to 4.9 is the removal of the paragraph "The SDM limit does not bind in version 2.0.0. …", which ended "The project lead accepted this result rather than retune the data." It is not in the rebuilt PDF either |
| Versions is Appendix H, the glossary is Appendix I, and Sections 14 and 15 are now 13 and 14 | **Pass.** The headings are 1 to 14, then References, then Appendices A to I. Apart from the renumbering, old Section 13 and new Appendix H differ in three places: the heading numbers, "Sections 13.2 to 13.6" now reads "Appendices H.2 to H.6", and the SDM bullet in H.2 (next row). Nothing else in the text changed |
| H.2 keeps the plain SDM sentence | **Pass.** "The SDM limit no longer binds. The reference loading pattern of every core meets it. A few random loading patterns still violate it, and every one of them also violates the bundle power limit, so the SDM limit no longer decides the feasibility of any loading pattern." It no longer points back to 4.9 |
| Cross-references | **Pass** (details below) |
| The manual PDF's table of contents | **Pass.** The printed contents list 13 "Reproducing the Results", 14 "Future Work", G.1 to G.5, Appendix H "Versions" with H.1 to H.7, and Appendix I "Glossary". I followed the links to 13, 14, 4.9, Appendix H, H.2 and Appendix I, and each lands on its heading (pages 57, 58, 16, 79, 79 and 83). The PDF has no bookmark outline, as before |
| Manual PDF | **Pass.** It has 90 pages, and its text is identical to my rebuild from the Markdown. PENDING, "centre", "decision #", "F-0", "SPEC-", `$$` and "Section 13." each appear 0 times. There are 83 internal links, all resolved, with no URI and no `.md` link |
| Validity | **Pass.** `git diff --name-only dbafa59 d614576` lists only paths under `docs/`. `README.md` is not changed by this commit |
| Hygiene | **Pass.** There is no PENDING in any shipped doc. Every changed Markdown file starts with its title or its pandoc title block, so no team header shipped. `git ls-tree` holds no `CHANGES.md`, voice-pass notes, `readme-rows.md`, `__pycache__`, `.pyc`, `.html` or checker test files. The new scripts and the symbol table hold no internal ids |

**The cross-reference sweep.**
- **The manual.** I resolved every "Section(s) …", "Appendix …" and "Appendices …" reference against the new headings, and every one resolves. My script flagged six tokens, and all six are false positives: reference numbers R18 to R20, a percentage, and a plant's technical specification sections.
- **The meaning of moved references.** The references that used to point at Section 13 now point at Appendix H, H.2 or H.4 (body lines 180, 331, 373, 811, 849 and 1098). In B.1 (line 1049), the old "(Section 14)" for `make_variants.py` is now "(Section 13)", Reproducing the Results. Section 1's road map and the supporting-calculations table (H.2 to H.5; H.2, H.6) are updated. Section 7 (line 373) now cites Appendix H.2, instead of Section 4.9, for the SDM fact that the removed note held.
- **The guide.** Its references to the manual (sections 8.3, 12, 12.1, 12.2 and 12.3, and Table 12-1) are unchanged and still resolve. Its own glossary is its Appendix G, as before. The commit also fixes "Normalised" to "Normalized" in two rows, which I had noted in v1.1.
- **The glossary** cites only Table 12-1, which still resolves.
- **The presentation README** now cites "Section 4.1 and Appendix H".
- **The programmer's manual** cites "the manual's Appendix H" (Section 16) and "the manual's Appendix H.2" (Section 12), with no bare letters. Its own "Section 14" and "Section 15" are its own Batches and Errors sections, and they are correct.

**Verdict, v1.2: pass.** I found nothing to fix, so I raised no F-0397.

