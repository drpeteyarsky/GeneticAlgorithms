# Manual change note

This file records the revisions of `bwr-toy-manual.md` in this folder. It is not part of the manual and is not built into the PDF.

## 2.2.0 docs polish (T-MC02-6c, routed under D-0055): F-0830

- **User guide only (v14); the manual, its PDF, the glossary and the release notes are unchanged.**  2.2, the `"all"` paragraph: the coarse ordering is now expected on the 560- and 764-assembly cores only, with "the developers did not measure this ordering for `"all"`".  3.1: for `["A", "B"]`, coarse only on the 560- and 764-assembly cores (0.692 and 0.526) and 0.969 on the 240-assembly core (CALC-021 cell 33); for `"all"`, a similarly coarse ordering expected on the larger cores, not measured.  No number for `"all"`.  A search for "coarse" in the guide, manual, glossary and release notes 2.2.0 found no other unscoped use (the rest are coarse-mesh terms).  No rerun.

## 2.2.0 docs fix round (D-0055, T-MC02-6b): F-0841, F-0842, F-0843, F-0844, F-0845, F-0867, F-0869, F-0873

- **Base:** the workspace manual and guide of T-MC02-6 (equal to the repository docs at `433a6d5` apart from frontmatter), glossary v13, release notes v1.  Every new number, example and output was run at `433a6d5` (code of M `576c314`, `PYTHONPATH` at the repository root), or is already in the manual or CALC-021 (named per item below).  Voice: active, "the developers"; the guide stays a task guide.  No product file changed.
- **Manual Section 5 (F-0843).**  "How to read the tables": one sentence for the cell "assumed; no source on record".  New rows 10b (`fuel_types.A/B.gd2o3_wt_pct`: Does not support, weak; no source, the burnout rule of Table J-2, Appendix J.2), 14a (`cycle.linear_slope_dk_per_GWd_t`, λ = 0.008: Does not support, weak; "assumed; no source on record"; compared with the library slopes `b` 0.00853 to 0.009 of Table J-1 and the declines 0.0233 and 0.0289 of Section 4.7; hence the overestimates of Table 4-1), 14b (`loading_basis.active_height_m`: Supports, moderate; J13, J15, Appendix J.7) and 14c (`loading_basis.n_fuel_rods`: Roughly supports, moderate, the full-length simplification; J13 to J15, Appendix J.7).  No source invented.
- **Manual Appendix I** and **guide Appendix G:** the "Loading" row, from glossary v14 (F-0869).
- **PDFs rebuilt** with each `build_pdf.py` (`KATEX_DIR=/tmp/vc/katex/node_modules/katex/dist`; Chromium `/opt/pw-browsers/chromium-1243/chrome-linux64/chrome`): manual 116 pages, 1,987,303 bytes (row 14a, with λ, checked on page 27); programmer's manual 81 pages, 719,132 bytes, 28 bookmarks, 380 citation links (text unchanged).
- **Checks.**  `check_citations.py`: 33 step rows, 0 table failures; 380 citations, 0 failures, 0 uncited Section 20 names.  `make_listings.py --repo <repository> --check`: 8 files, 0 differ; 0 modules at HEAD differ from `576c314`.

### User guide (same task)

- **2.2 (F-0841).**  "A few EFPD different" replaced: the difference is small only where the 7-step cycle ends inside the window or just past it (240 reference loading, 0.33 steps past: 717.42 against 711.51 EFPD); where it is extrapolated well past, the 11-step length can be hundreds of EFPD shorter (560: 4.06 steps, 1081.68 against 839.32; 764: 4.72 steps, 1146.28 against 870.01 EFPD), with pointers to 5.1 and manual Table 4-1.  Run: `ToyBWR(path)` and `ToyBWR(path, fresh_types=["A", "B", "E45G4"])`, reference loading by type (mapped by name) and exposure.
- **2.2 and 15.4 (F-0845).**  The random-key figures now name their keys, `np.random.default_rng(0).random((300, m.n_cand))` (240) and `((10, m.n_cand))` (560, 764).  Run: 240 `["A", "B"]` 27 to 42 fresh (was "30 to 40"), default problem 18 to 28 (was "19 to 28"); 39 of 300 (13%, was 17%) at 880.43 EFPD or more; 560 and 764 unchanged (76 to 84, 52 to 61, 98 to 109, 68 to 81; 10 of 10).  The `"all"` figures are unchanged.
- **15.4 heading (F-0873)** scoped to the larger cores and to loadings packed with fresh gadolinia fuel, without the `"all"` claim.  The guide has no contents list.
- **5.1, Table 7 (F-0842).**  `L_efpd`: the back-extrapolation from the peak at 0.008 per GWd/t when hot ARO k-eff never reaches the target, which can be negative (run: all type A at 40 GWd/t on 240, −310.6 EFPD, flag `False`).  `L_extrapolated`: "`False` otherwise", including that case.  `L_extrap_efpd`: defined by `cycle.dE_step_GWd_t`, `cycle.assembly_mass_tHM` and `cycle.assembly_power_MWt`; 39.13 EFPD per GWd/t and 97.83 EFPD per step as the shipped files' rounded values (run: 39.1304, 97.8261).
- **Section 10 step 2, Appendix E, Appendix A (F-0844).**  Section 10 step 2: two code lines for `L_efpd`, `L_extrapolated` and `L_extrap_efpd / 97.83`, with the run outputs (step 1 loading: `542.951274577777 False`, `0.0`; 560 reference: `1081.684187385527 True`, `4.057053855564497`) and the pointer to 5.1.  Appendix E: new step 4 (old 4 and 5 become 5 and 6), the expected result, a common-mistakes row.  Appendix A: a common-mistakes row (`shortfall` with confidence; `L_efpd` with the two flags).
- **7.4 and "Read the lock messages" (F-0867).**  For `"all"`, leave out the argument, `m.fuel_loadings()` (run: `"all"` and `["all"]` both refused, `m.fuel_loadings()` gives 42).  The "MAJOR" wording predates 2.2.0; the advice is unchanged.
- **2.6 (F-0869).**  New step 3: loadings by candidate and by position through `m.cand_type` and `m.types`, with its printed output (run as written; also on a choice of fresh types).
- **Glossary v14** (`docs/glossary.md`): "Loading" points to "Assembly loading" (F-0869).
- **Release notes 2.2.0 v2,** Known limitations: one bullet for both messages (F-0867).  CHANGELOG unchanged.
- Every new code line was extracted from the guide and run as written.  The user guide has no PDF.

## 2.2.0 assembly loadings and uncapped extrapolation (D-0050 with D-0051 to D-0053, T-MC02-6): F-0701, F-0781, F-0857

- **Base:** the workspace manual and guide of T-MC01-6g (equal to the repository docs at `dbd59c3` apart from frontmatter), glossary v12.  Sources: SPEC-BEH-001 v5.9, SPEC-COMP assembly-loadings v1.1, cycle-extrapolation v1.1 ("For the Writer", 11), build note T-MC02-3, the results cells of CALC-020 and CALC-021, research/literature-addendum-03.md, findings F-0701, F-0781 and F-0857.  Every example, message, identifier and count was run at `dbd59c3` (code at M `576c314`).  Voice: active, "the developers"; the guide stays a task guide.
- **Subtitle, Sections 1 and 4.4, the Section 5 tables.**  Version 2.2.0.
- **Section 4.7 (F-0781).**  The cap is replaced by the two-segment rule (unnumbered displayed equation; slope floor 10⁻⁴; second segment at the steeper of the last slope and λ = 0.008; no upper limit) and the two new keys.  New paragraphs "How far an extrapolated cycle length can be trusted", Table 4-1 (CALC-021 (c) cell-35, default problem, all three cores), the causes (cell-37), the Spearman paragraph (cell-33, D-0053 cells only; `"all"` in words only) and the advice ("very reactive", "ranks designs; does not predict").
- **Sections 7 and 8 (F-0701, F-0781).**  Table 5: loading keys and a `loading_basis` row.  8.1: window sentence.  8.3: `m.fuel_loadings` row and paragraph; `MODEL_VERSION` example.  8.4: `L_efpd` row, `L_extrapolated` and `L_extrap_efpd` rows, paragraph "Extrapolated cycle lengths".  8.5: the table shows no flag; the `--fresh-types` cap sentence removed.  8.6: the 2.2.0 identifiers.  8.7: a loadings row, the E-L19/E-L20 message list, five `fuel_loadings` rows.
- **Section 12.4.**  The extrapolation limitation; the `"all"` and A/B items reworded without the cap.
- **Appendices B to D.**  Table B-1 reference cycle lengths 717 / 1082 / 1146 EFPD (extrapolated); B.3 and B.4 (C and D) text.
- **Appendix H.**  Intro: 2.2.0 gives the 2.1.0 numbers except cycle lengths at the old cap.  H.3 note with the 2.2.0 reference values.  H.8: the 2.1.0 cap stated as history.  New **H.9 "What Changed in 2.2.0"** with Table H-1 (CALC-021 (b)).
- **Appendix J.**  J.1 purpose and window text; J.2 A and B state 5.0 and 3.75 wt% (the old null rule kept for 2.1.0 files) and the new `about` sentence; J.4 A and B rows.  New **J.7 "Assembly Loadings"** with the F-0855 "keep" wording (paragraph "A stated simplification: all 92 rods are treated as full length"), Equations J-1 to J-5, molar masses (AME2003, never AME2020 as the source), the type A hand check, Table J-4 (42 rows from CALC-020) and Table J-5 (margins).  References become J.8, J1 to J20.
- **Appendix I** regenerated from glossary v13.
- **PDF rebuilt** with `build_pdf.py` (`KATEX_DIR=/tmp/vc/katex/node_modules/katex/dist`; Chromium `/opt/pw-browsers/chromium-1243/chrome-linux64/chrome`): 115 pages, 1,983,346 bytes.  Section 4.7 and its equation checked on page 15.
- **Not changed:** `variants*.json` (finding F-0820).

### User guide (same task)

- Version 2.2.0 (lines 19 and 50).  2.2: window table column "Cycle length at the last state of the window" (684.78 / 1076.09 EFPD), the random-key paragraphs reworded (extrapolated, ordered coarsely; Beta figures kept as "two steps or more past the window").  2.3: A/B wt% numbers, the example output rerun (`['B', 'E42G0', 'E42G2', 'E43G0']`), the `null` advice kept for 2.1.0 files.  New 2.6 "Read the assembly loadings".  2.4, 6.x and Appendix A: 2.2.0 identifiers.  3.1, 12, 15.4: extrapolation wording.  5.1: two new keys and "Extrapolated cycle lengths" (D-0053 cells; what to do with a flagged result).  7.3 and 7.4: loading messages.  8: the table shows no flag.  9: counts 277 tests (276 passed, 1 skipped) and 565 tests (555 passed, 10 skipped); `_2.2.0`; the T-6 hash-half skip row; "skips 10 tests"; lock-tolerance rows for the new keys.  11: J1 to J20.  Appendix G regenerated.  The user guide has no PDF.

## 2.1.0 cap wording and A/B limitation (D-0047, T-MC01-6f): F-0650, F-0665, F-0666, F-0625

- **Base:** the workspace manual and guide of T-MC01-6e (docs commit `72096bf`), findings F-0650, F-0665, F-0666 and F-0625 with the Team Lead's D-0047 triage.  The figures for A and B only (F-0665) and for the reference loading on the two windows (F-0666) are the Beta Tester's, quoted from the findings; the developers did not rerun them in this task.
- **Section 4.7 (F-0650).**  This entry corrects the 4.7 item of the D-0046 entry below, which is kept as written.  "A loading pattern at the cap has a true cycle length at or above the cap" is replaced: a loading pattern at the cap is still above the target k-eff at the last depletion state, so its true cycle length is at least $N\,\Delta E$ (684.78 EFPD at 7 steps, 1076.09 EFPD at 11) and can be below or above the cap; the cap is not a lower bound.
- **Appendix B (F-0650, same claim in other words).**  Table B-1: "≥ 880 EFPD" becomes "880 EFPD (the cap)" for the 560 and 764 reference patterns.  The core-size results: "so their true cycle length is longer still" becomes "so their cycle length is not resolved by the 7-step window".  B.3 and B.4: "reaches at least 880 EFPD" becomes "reaches the cap of 880 EFPD".  A search for "at or above", "longer still", "at least", "lower bound", "≥ 880" and "true cycle length" over the manual, guide, programmer's manual, glossary and both release notes finds no other such claim; the presentation still carries it (finding F-0672).
- **Section 12.4 (F-0665).**  New item: a choice of A and B only keeps the 7-step window but offers twice the fresh candidates, so random-key loading patterns can sit at the 880.43 EFPD cap, most of all on the 560- and 764-assembly cores.
- **Appendix H.8.**  The window item now states what a cycle length at either cap means (Section 4.7 wording).
- **PDF rebuilt** with `build_pdf.py` (`KATEX_DIR=/tmp/vc/katex/node_modules/katex/dist`; Chromium `/opt/pw-browsers/chromium-1243/chrome-linux64/chrome`): 105 pages, 1,914,897 bytes.  Section 4.7 checked on page 15.

### User guide (same task)

- **Section 2.2.**  The `["A", "B"]` bullet says that the choice keeps the 7-step window but lets random keys reach the cap (F-0665).  After the window table: on a choice that holds a library type the window is 11 steps whatever the file's `cycle.n_steps` says, and a file with more than 11 steps follows fewer on such a choice (F-0625; Team Lead ruling D-0047, no change to the rule); the 7-step window ends at 684.78 EFPD, a longer cycle is found past the last state, and the reference loading of the 240-assembly core gives 717.42 EFPD on the default problem and 711.51 EFPD on a library choice (F-0666).  New paragraph "A choice of A and B only and random keys" with the Beta figures (fresh counts per core; 17% of 300 loadings at the cap on 240, 10 of 10 on 560 and 764) and the same advice as for `"all"` (F-0665).
- **Section 3.1.**  One sentence on A and B only (F-0665).
- **Section 5.1, Table 7, `L_efpd` row (F-0650).**  The "at or above the cap" sentence is replaced with the bound that holds (684.78 and 1076.09 EFPD).
- **Section 15.4.**  Retitled "Under `"all"` or A and B only, random keys give many loadings the same cycle length"; new paragraph on A and B only (F-0665).
- No test count in the guide changed: 275 passed and 1 skipped, and 499 passed and 9 skipped, agree with the D-0046 runs.  The user guide has no PDF.

## 2.1.0 depletion window (D-0046, T-MC01-6e): rule (a), the "all" and range-of-use limitations, F-0564 hints, F-0610, F-0630

- **Base:** the workspace manual, guide and release notes of T-MC01-6d, glossary v11.  Sources: SPEC-COMP-MC01-FUELLIB v1.4 (3.3 F-0564 rows, 3.4.1 to 3.4.3, 9.1), SPEC-BEH-001 v5.8 (B-13.5, B-13.6), build note T-MC01-3 section T-MC01-3i (counts, commits), findings F-0564, F-0610 and F-0630.  Every changed example and message was run at commit H (`b7e5288`, code of commit G `c3b975a`).
- **Section 4.6.**  The window: `cycle.n_steps` (7) on the default problem and on choices without a library type, 11 (twelve states, 0 to 27.5 GWd/t) on a choice that holds one; no data key; `m.n_steps`.
- **Section 4.7.**  The cap, $(N + 2)\,\Delta E$: 880.43 EFPD at 7 steps, 1271.74 EFPD at 11; a loading pattern at the cap has a true length at or above it.
- **Section 4.8 and 4.9.**  "all eight states" becomes "the first eight states" (all at 7 steps, eight of twelve at 11; `n_lim` is 8 at every window from 7 on, spec 3.4.1 item 3).
- **Section 8.1.**  The choice paragraph: 11 steps on a library choice, cap, 12 states, the B-13.5 identity for A and B loadings in the first 7 steps, cost (like for like, F-0640), E-L15 checked at the window with lowest hot k-inf 0.12.  Table 6 note: `m.n_steps` in the attribute list.
- **Section 8.4, Table 7.**  S defined as `m.n_steps` (7, or 11 on a library choice); the file's value `m.data["cycle"]["n_steps"]`; the `L_efpd` row gives both caps.
- **Section 8.5.**  `--fresh-types` row: the cycle-length column can show up to 1271.74 EFPD.
- **Section 8.7 (F-0564).**  Three new `fresh_types` rows (`"ALL"`; `["ALL"]` and `--fresh-types ALL`; `["all"]`) and one command-line row.  I ran `"ALL"`, `"All"`, `["ALL"]`, `("All",)`, `["all"]`, `["E45G4", "ALL"]`, `"E45G4"`, `--fresh-types ALL` and `--fresh-types " All "` at H: each prints the text quoted, the command line exits with 2.
- **Section 12.4.**  Two new items: `"all"` at the cap (Appendix J.1) and the range of use (Appendix J.5).
- **Appendix H intro and H.8.**  "move no number" now says "of the default problem".  New H.8 item on the window, with its basis in words (the project lead's choice; the developers' calculation: 11 resolves every one- and two-type choice measured, margin 0.12, the check fails from 13 steps, default bit-identical); the F-0564 hint in "New checks and messages".
- **Appendix J.1.**  New paragraph "A choice that holds a library type": 11 steps and the cap; under `"all"` the medians 58 of 60, 135 of 140, 184 of 191 fresh; every `L_efpd` at 1271.74 EFPD; whatever generates the loading patterns must control the fresh count; why the window stops at 11 (−0.02 at 13 steps, 0.12 at 11).
- **Appendix J.5.**  New paragraph after "The single line for fuel without gadolinia": the range of use (0 to 40 GWd/t stated; 52 to 65 GWd/t at 7 steps, 58 to 68 GWd/t at 11; lowest nodal hot k-inf 0.42; figures to 60 GWd/t, positive k-inf checked to 120 GWd/t; not a check).
- **Not quoted:** no 880.43 figure of a choice from the earlier prototype is given as 2.1.0 behaviour.  The H.1 to H.7 and Appendix B numbers are 2.0.0 or default-problem numbers and stay.
- **Glossary v12 and both appendices rebuilt** (manual Appendix I, guide Appendix G; same rule).  New: "Depletion window".
- **PDF rebuilt** with `build_pdf.py` (KaTeX via `KATEX_DIR`; Chromium `/opt/pw-browsers/chromium-1243/chrome-linux64/chrome` via `PDF_CHROME_EXECUTABLE`): 103 pages, 1,910,971 bytes.  Section 4.7 checked on page 15: the cap formula renders.

### User guide (same task)

- **Section 2, attribute table.**  New row `m.n_steps` (7, or 11 on a library choice; the file's value).
- **Section 2.2.**  New bullet "A longer depletion window when you choose a library type" with the table of 3.4.1 item 2 (window, cap, states), the B-13.5 identity, and the cost.  New paragraph "`"all"` and random keys: every cycle length is at the cap" with the v1.4 figures and what to do.
- **Section 3.1.**  New paragraph: `decode` does not limit fresh bundles; under `"all"` random keys all sit at 1271.74 EFPD.  The task named "user guide 4.2"; in this guide 4.2 is the data-file table and decoding is 3.1, so the text went to 3.1 (spec 9.1 uses the component note's own section numbers).
- **Section 3.4.**  The cost sentence where speed is discussed.
- **Section 5 and Table 7.**  S is `m.n_steps`; the cap row becomes the rule (formula, 880.43 and 1271.74 EFPD).
- **Section 10, step 2.**  "three rows of 8 numbers" becomes `m.n_steps + 1` numbers (8, or 12).  I ran steps 1 to 4 at H on the default problem and on `["E45G4", "E46G4"]`: 8 and 12 values per state, `n_lim` 8, a (9, 9) grid.
- **Sections 2.5, 7.4 and 7.5 (F-0564).**  The new messages, as in manual 8.7, and one sentence on a longer list and on a defined type named `All`.
- **Section 9 (F-0610 and counts).**  Step 1 of "Run the whole test suite" gains "If your copy has no GA code, run `python -m pytest toybwr/tests` instead."  Step 2: `python -m pytest toybwr/tests` reports 508 tests (499 passed and 9 skipped); `python -m pytest tests` 276 tests (275 passed, 1 skipped), unchanged.  I ran both suites at H and got these counts.
- **Appendix D (F-0610).**  Step 3 loses its first sentence.
- **Section 15.**  New 15.4 (`"all"` at the cap) and 15.5 (range of use, one sentence).
- The other examples of sections 2.1, 3.1 and 4.3 were rerun at H and print what the guide says.  `grep -rn PENDING` on the guide, the manual, the programmer's manual, the glossary and the release notes finds no mark; the word appears only in the history of the `CHANGES.md` files and in the old `voice-pass-notes.md`.

### Release notes 2.1.0 (same task, version 4)

- F-0630: "Only the identifier differs: both its version part and its `+data.` part change, because the data files now hold the library."
- What this does for you: the longer window.  What's included: the window, the hints, manual 4.6, 4.7, 12.4, guide 2.2, 15.4, 15.5, the new glossary entry.  Known limitations: `"all"` at the cap, the range of use, the cost.  Notable decisions: the window follows the choice, why it stops at 11, no identifier part.

## 2.1.0 docs fixes (D-0044, T-MC01-6d): row 10a, J.2, Table J-2 range, cost basis, guide fixes, test counts

- **Base:** the workspace manual and guide of T-MC01-6c, glossary v10.  Sources: the library basis fragment v1.3 (the "−0.002·w term" range and the paragraph "Cost basis"), findings F-0540, F-0542, F-0543, F-0544, F-0560, F-0561 (Table 7 part only), F-0562, F-0563, F-0565, F-0566, F-0567 and F-0568.  Every changed command was run at `2a4b439`.
- **Section 5.1, row 10a (F-0540).**  Source cell: "Scaling rules: the developers' assumption. Coefficients: graded weak or assumed; the cost scaling moderate (unit costs of Reference J8); the size of the residual weak to moderate (Reference J3) (Appendix J.5, Table J-2)."  Reasoning cell: "most coefficients are the developers' assumptions or estimates".  Checked against the fragment v1.3 table: α and n weak, s weak, r weak to moderate for the size, C moderate, H12, the w term and G assumed.
- **Appendix J.2 (F-0543).**  "now reads" becomes "reads"; the sentence on the earlier gadolinium statement is removed.  H.8 is unchanged.
- **Table J-2 (F-0544).**  The `k0` row's last cell now gives the further term its range: "Further term $-0.002\,w$: range 0 to −0.005 per wt% Gd2O3; assumed".  The cold swing and the cost scaling are now the only coefficients without a range.
- **Appendix J.5, "The cost basis" (F-0568).**  New paragraph after the sentence that follows Table J-2, in the fragment's words: $C(e)$ with the unit costs of Reference J8, the feed $F(e)$ with the tails assay (0.25 wt%, the developers' assumption) and natural assay 0.711 wt%, the separative work $S(e)$ with the value function in mass fractions, 180 kgU per bundle, and new Table J-3 (feed, separative work and $C(e)$ at 3.6, 4.2, 4.5 and 4.9 wt%).  The cost row of Table J-2 points to it.  I recomputed the four rows of Table J-3 from the formulas: they agree to the printed digits.
- **Glossary v11 and both appendices rebuilt** (manual Appendix I, guide Appendix G; the same rule as before).  New: "Tails assay", from the fragment v1.3.
- **PDF rebuilt** with `build_pdf.py` (KaTeX via `KATEX_DIR`; Chromium `/opt/pw-browsers/chromium` via `PDF_CHROME_EXECUTABLE`): 101 pages, 1,896,521 bytes.  The cost basis and Table J-3 checked on pages 99 and 100: the formulas render, no overflow.

### User guide (same task)

- **Test counts (F-0542, F-0560).**  Section 9 step 2 and "Messages of the model-only run" now give the counts.  I ran both suites at `2a4b439`: `python -m pytest tests` 275 passed, 1 skipped (276 tests); `python -m pytest toybwr/tests` 474 passed, 9 skipped (483 tests).  The guide, the manual, the programmer's manual and the glossary hold no PENDING mark.
- **Table 7, `L_efpd` (F-0561, the part that does not wait for the customer).**  The row says the value is capped at 880.43 EFPD, the longest cycle the model reports (two steps past the last depletion state; manual Section 4.7).  Sections 2.2, 3.1, 4.2 and 8 are unchanged.
- **Section 11 and Appendix F (F-0562).**  Version 2.1.0; step 3 lists the manual's Appendix J, "Fuel-type library", for the library curves, rules and cost basis; Appendix F's expected result and common-mistakes row follow.
- **Section 10 step 1 and Appendix E step 1 (F-0563).**  The example decodes one key vector (`m.decode(X[0])`), so it works on any problem; the text says that the reference loading exists only on the default problem.  I ran section 10 steps 1 to 4 on the default problem and on `fresh_types=["E45G4", "E46G4"]`: 8 values per state, `n_lim` 8, the SDM parts and a (9, 9) grid on both.
- **Section 6.5 and Appendix D (F-0565).**  6.5 advises saving `m.fresh_types` (or the `--fresh-types` value) with results scored on a choice and shows the one-line check of section 2.4's rule (`60c2dbcdee2c` for E45G4, E46G4, run).  Appendix D's expected result says a `.types.` part is normal on a problem with a choice.
- **Section 9 and Appendix D (F-0566).**  Section 9 defines the root as the folder that holds `toybwr/`, with `tests/` and `ssga/` when the GA code is present.  Appendix D says before step 1 to run `python -m pytest toybwr/tests` in a copy without the GA code, and its table lists `ERROR: file or directory not found: tests` (seen in a folder without `tests/`).
- **Sections 1 and 2 and Appendix A (F-0567).**  A script stored outside the repository runs with the repository root on `PYTHONPATH` (POSIX form shown), or is kept in the root.  No packaging is suggested.  I ran a script from outside the repository: without `PYTHONPATH` it gives `No module named 'toybwr'`, with it the model builds.

### Release notes 2.1.0 (same task)

- The further hold-down row gives the range 0 to 0.005 (the notes write the hold-down as +0.002; the fragment writes the term as −0.002 with range 0 to −0.005).  "Two coefficients have no range: the cost scaling and the cold swing."  The gadolinia-cost item points to Appendix J.5 for the cost basis, with the tails assay.

## 2.1.0 final code (D-0043, T-MC01-6c): new `reference_keys()` message, coefficient ranges, glossary v10

- **Base:** the workspace manual of T-MC01-6a and 6b, glossary v9.  Sources: commit E (`517b1d2`) run from the repository at commit F; the library basis fragment v1.2 ("Coefficients, ranges and grades" and "Terms for the glossary"); SPEC-COMP-MC01-FUELLIB v1.3 (3.3, 3.5, 3.8); findings F-0470, F-0485, F-0486, F-0525.
- **Section 8.7 (F-0486).**  The `reference_keys()` row is split in two: a data file with no reference loading pattern keeps `the data file has no reference_pattern`; a problem with a choice of fresh types now gives `this model was built with fresh_types and has no reference_pattern; the reference loading belongs to the default problem`.  Table 6 (8.3), the `m.reference_keys()` row, names both cases.  I ran the call at commit E for `("E45G4",)`, `"all"` and `["A", "B"]`; each gives the new text.
- **Messages (F-0470).**  I ran every case of E-L12 (both messages), E-L16 (a) to (h), E-L17, E-L18 (seven cases), E-E05 (default and `"all"`), E-E12 and the four `--fresh-types` command-line cases at commit E, and compared each output with the text that 8.7 quotes.  Every quoted text matches; the only shortened text is the E-L18 unknown-name list, whose row already says the "..." only shortens the example.  No other change.
- **Table J-2 (F-0485).**  A fifth column, "Range and grade", gives each coefficient's central value, range and grade in the fragment's words (two coefficients in the `k0` row, two in the cost row; the cold swing and the further 0.002 per wt% Gd2O3 have no range).  One sentence after the table says the library uses the central values and what the column holds.  The Evidence column is unchanged.
- **Glossary v10 and both appendices rebuilt** (manual Appendix I, guide Appendix G; same rule: the manual leaves out "(GA code)" rows).  New, from the fragment v1.2: Burnout exposure (`E_bo`), Hold-down, Onion-skin depletion, Residual penalty, Separative work (SWU).  The SWU example writes "125 dollars per SWU", so that no dollar sign reaches KaTeX.
- **PDF rebuilt** with `build_pdf.py` (KaTeX via `KATEX_DIR`; Chromium `/opt/pw-browsers/chromium` via `PDF_CHROME_EXECUTABLE`): 100 pages, 1,890,703 bytes.  Table J-2 checked on pages 97 and 98: five columns, no overflow.

### User guide (same task)

- 2.2 "No reference loading" bullet: quotes the new message.  2.5: one sentence after the table says that the unknown-name list is shortened in the example only, and that the last row comes from `evaluate_loading`, not from building the model.  7.4: the `reference_keys()` row is split in two, as in manual 8.7.  Appendix G rebuilt from glossary v10.
- The guide quotes the same message texts as manual 8.7, and all match the code at commit E (F-0470 check above).

## Release 2.1.0 (D-0042, T-MC01-6a): fuel-type library chapter, main body, user guide, glossary

- **Base:** the 2.0.0 workspace manual (after Pete's sign-off edits), guide v11, glossary v8.  Sources: the library basis fragment v1.1, CALC-017's library table, the fuel-library component note v1.2 and the technical spec v7.21 (message texts, 4.2 to 4.4), findings F-0410, F-0411 (Resolution), F-0412, F-0420, F-0439, F-0441 (Architect's recommendation) and F-0459.  Every example was run against the package at `c666cc5` with the Engineer's v1.2 message changes in the working tree.
- **Placement of the chapter: new Appendix J, "Fuel-Type Library", after Appendix I.**  No existing section or appendix is renumbered, so no cross-reference in the programmer's manual, the user guide, `docs/glossary.md` or the presentation README changes.  The glossary rebuild still targets `# Appendix I. Glossary`; it replaces only that appendix's table and stops at the next top-level heading.  Appendix J has its own figures (J-1 to J-8), tables (J-1, J-2) and reference list (J1 to J12, the fragment's 1 to 12 in the same order).
- **Appendix J.**  J.1 purpose and terms; J.2 names, descriptors, the `library` key, the null rule and the new `about` text (and the end of "every fuel type carries gadolinium"); J.3 the curves, the single-mode rule and the eight figures `fig-library-e42.png` to `fig-library-e49.png` (copied from the repository into `figures/`); J.4 Table J-1, all 42 types from CALC-017 (Label column left out: the name and the label rule in J.2 carry it; values checked against `toybwr/data/bwr_toy_data.json`, 0 mismatches); J.5 the basis, in the fragment's words, with Table J-2 giving each rule (the formulas of the F-0411 Resolution), its basis and its grade; J.6 A and B against the library (0.0325 and 1.119 M$), the gadolinia trend (F-0410) and the cost (F-0412, F-0459 sentence); J.7 references.
- **Main body.**  Subtitle and Section 1 first sentence: 2.1.0.  Section 1 roadmap: Appendix H covers 2.0.0 and 2.1.0; Appendix J added.  4.3: the F-0410 sentence (A's higher peak from its higher enrichment; at the same enrichment more gadolinia gives a later and lower peak, Reference J1) and a pointer to Appendix J.  4.4: "Version 2.1.0 uses power iteration".  Section 5: intro and both column heads "Value in 2.1.0"; row 9 no longer says the released files use only fuel with gadolinia; new row 10a for the library curves pointing to Appendix J (letter suffix, as rows 13a and 13b, so no row is renumbered).  6.1 item 3: library types without gadolinia enter only as chosen fresh types.  Section 7: the descriptor and inventory rule; Table 5 rows `fuel_types` and `inventory`.
- **Section 8.**  8.1 "Choose the fresh fuel types" (`fresh_types`, its three forms, the candidate rule, `["A", "B"]`, `reference_pattern` `None`, `m.fresh_types`, indices); 8.3 Table 6 constructor signature and `MODEL_VERSION` example, attribute list; 8.5 `--fresh-types` row; 8.6 grammar with `[.types.<12 hex>]`, the 2.1.0 identifiers (`2516412fdf24`, `1906666a4259`, `a9f9b90bd3d7`, from `python -m toybwr --version`), the selection-part row, `--version` with `--fresh-types`, "A choice of fresh types" under "When the identifier changes"; 8.7 the v1.2 E-L12 text, the library-type inventory row, the descriptor row and the list of E-L16 (a) to (h) and E-L17 messages with the value-printing rule, the seven E-L18 rows, the E-E05 full-list note, the E-E12 row, `reference_keys()` under a choice, and four command-line rows with the check order and the repeated-option rule.
- **Appendix H.**  Intro: the document describes 2.1.0, and the 2.0.0 numbers hold for 2.1.0 on the default problem.  H.1 points to H.8.  New H.8 "What Changed in 2.1.0": what changed, what did not (bit-identical default problem; only the identifier differs), what to do with earlier results.
- **Left as 2.0.0 on purpose:** sentences that quote numbers computed on 2.0.0 or describe 2.0.0 history (Section 1 blade worth and five searches; 6.1 item 7; Section 7 last paragraph; 10.4; Figure 3 caption; 11; 12.1 to 12.2; B.3; G; H.1 to H.7; the CALC rows of G.5).  The Appendix H intro now says that these numbers hold for 2.1.0.
- **Glossary v9 and both appendices rebuilt** (manual Appendix I, guide Appendix G, same rule as before: the manual leaves out "(GA code)" rows).  New: Default problem, Descriptors, Enrichment (wt% U-235), Fresh-type choice (`fresh_types`), Fuel-type library, Gadolinia rod (Gd rod), Gd2O3 loading (wt% Gd2O3), Library type, Problem inventory, Relative cost (cost index), Selection part, Single-mode curve.  Changed: Baseline (`_2.1.0`, `_2.0.0`), Model version (example `"2.1.0"`), Version identifier (selection part; example 2.1.0).  New rows are inserted at their alphabetical place; existing row order is kept.
- **Spacing.**  Prose has two spaces after each sentence.  Table cells and glossary rows keep one space, as in the 2.0.0 tables.
- **PDF rebuilt** with `build_pdf.py` (KaTeX from a local npm install via `KATEX_DIR`; Chromium from `/opt/pw-browsers`): 99 pages, 1,886,802 bytes.

### User guide 2.1.0 (the guide has no change record of its own)

- Header and quick start: version 2.1.0 (numbers the same as 2.0.0).  Section 2: `m.fresh_types` in the attribute table; new 2.1 "Choose the fresh fuel types" (Python and command line), 2.2 "What a choice does to the candidates" (with the F-0420 sentence in optimizer-neutral words and a runnable example), 2.3 "Read the fuel-type descriptors" (generic reader, the `null` rule), 2.4 "The identifier's selection part", 2.5 "Messages about the choice".  New subsections only, so no guide section is renumbered.
- Section 6: version examples, grammar, 2.1.0 identifiers, selection-part row, `--version` with `--fresh-types`, "A choice of fresh types".  Section 7: the same message rows as manual 8.7.  Section 8: `--fresh-types` row.  Section 9: lock messages name `_2.1.0`; the new skip `checked only while the running version is 2.0.0` (seen in a run of `python -m pytest -rs toybwr/tests` at `c666cc5`: 471 passed, 9 skipped); the test counts are `PENDING (count, TEST-RESULTS-2.1.0)` because `tests/TEST-RESULTS-2.1.0.md` did not exist when I finished.  Appendix A identifier form: 2.1.0.  Section 13 (the existing GA-code section) is unchanged.
- Every new code block in 2.1 to 2.3 was run and printed what the guide says.

## Pete's sign-off edits: SDM note struck from 4.9; Versions moved to Appendix H

- **4.9.**  The paragraph "The SDM limit does not bind in version 2.0.0" is removed (Pete: the note describes a change that comes from correcting the blade positions, so it does not belong in the theory).  4.9 now ends with the stuck-rod paragraph.  The fact stays in the versions material: the H.2 bullet now reads "The SDM limit no longer binds.  The reference loading pattern of every core meets it.  A few random loading patterns still violate it, and every one of them also violates the bundle power limit, so the SDM limit no longer decides the feasibility of any loading pattern."  No number changed.  The struck paragraph's counts (up to 5, 1 and 0 of 300) and the project lead's acceptance sentence are not carried over.
- **Restructure.**  Section 13, "Versions", is now Appendix H, with 13.1 to 13.7 as H.1 to H.7, placed after Appendix G.  The glossary is now Appendix I.  Sections 14 and 15 are now 13 and 14.
- **Cross-references in the manual.**  Section 1 roadmap (Sections 13 and 14; Appendix H for the 2.0.0 changes; Appendix I the glossary); 4.5 (hot blade worth, "Appendix H"); 6.1 item ("Appendix H.4"); Section 7 ("Appendix H.2" for the SDM statement, "Appendix H" at the end); 10.2 ("Appendix H"); Section 11 ("Figure 2; Appendix H"); H.1 ("Appendices H.2 to H.6"); H.2 ("Appendix H.4"); B.1 ("Section 13", reproducing); B.3 ("Appendix H"); G.5 rows CALC-014 ("1, 4.1, 4.5, 7, 11, Appendices B to D, H.2 to H.5"; 4.9 dropped with the paragraph) and CALC-015 ("Appendices B to D, H.2, H.6").
- **Other docs.**  Programmer's manual Section 12 ("manual Appendix H.2"), the Section 16 heading ("Manual Section 8.6 and Appendix H"), 16.4 steps 1 and 5 ("Appendix H"); Table 3 maps only Sections 4.1 to 4.10 and needs no change.  `docs/glossary.md` front matter: "Appendix I".  `docs/bwr-toy/presentation/README.md` note: "Section 4.1 and Appendix H".  The user guide cites no manual Section 13 to 15 or Appendix H (its own Sections 13 to 15 are its own), so it is unchanged.
- **Glossary rebuild.**  The rebuild now targets `# Appendix I. Glossary` in the manual.

## Follow-up docs commit (F-0381, Beta re-walk): nine minor items

- **Guide test count.** Guide section 9, step 2: `python -m pytest toybwr/tests` reports 414 (406 passed and 8 skipped); the full suite stays 229 (228 passed and 1 skipped).  Both match T2.
- **Glossary.** "Map" and "Project lead": the five maps of Table 12-1, not eight (the eight-map wording predates CALC-006 v5).  "Rod group": one bladed cell on the core diagonal, or two bladed cells that are mirror images across it.  Appendix H (manual) and Appendix G (guide) rebuilt from `docs/glossary.md`.
- **Guide section 12 bullet** now matches section 15.2: `rpf_states` and `rpf_max` go beyond the limits on the 560- and 764-assembly cores, and `E_states` on the 764-assembly core; `pbpr`, `violations`, `cv` and `E_target` stay within them.
- **Links to the programmer's manual.** Manual Section 1 (roadmap paragraph) and the Section 8 introduction; guide Section 1 (introduction).
- **Appendix B code comment** shortened to `# keys: (P, 247)`, so the PDF line no longer wraps.
- **Guide 13.10.**  Only the reference GA crosses over on the control cells (every cell, bladed or not), and it exchanges a cell's genes, not its candidates.  The CPGA does not use the cells (`ssga/cpga.py` at T2); the earlier text said it did.
- Figure 4 hatching left to the Engineer.

## Follow-up (Team Lead rulings, after QA and Beta): wall times and the README row

- **Wall times (order of magnitude).** Lines 9, 783, 1163, 1176, 1205 and 1219: the CALC-014 v2 figures (2.0 / 14.8 / 32.9 ms) are replaced by "about 2 to 3 ms", "about 15 ms" and "about 35 to 40 ms" per pattern on the developers' machine (a rerun of the same code gave 2.7 / 14.7 / 38.8 ms).  The 764-assembly search time is now "about 12 to 13 minutes" (20,000 × 35 to 40 ms).  Line 1163 says the row is order of magnitude, from a shared machine, and points to CALC-004 for the controlled timing.  New G.5 row for CALC-004 (v4), line 1478.  No "ratio to v0" claim was in the manual; the guide and the programmer's manual quote no wall times.
- **README row.** `docs/README.md` is a workspace copy of the repository README at `dbafa59` with one new row (line 13) for the programmer's manual, after the user-guide row.

## Phase D step 2 (D-0036, T-M4.8b-7): figures, sweep, F-0385 item 4, presentation note

- **Base:** the numbers pass below.  T2 = `dbafa59`, tag `2.0.0`; numbers bit-identical to `2.0.0-dev.2`.
- **Captions:** Figure 1 now says what is bladed (centre, plane and interior cells, by shading) and what is never rodded (hatched grey edge nodes), with the counts from the Engineer's log (22 cells: 1 centre, 8 plane, 8 interior, 5 unbladed; 11 nodes).  Figures 2 and 3: marks cleared; Figure 3 names the dark labelled k-eff = 1.000 line.  Figure 4 (F-0390 ruling, redraw in progress): "2 × 2 control cells" dropped; the caption follows Figure 1's legend and gives 22/44/62 cells, 17/39/52 bladed.  Check it against the new PNG.
- **Sweep hits:** G.1 terms "Control cell: the 2 × 2 block" → "the four assemblies around one cross-shaped control blade"; Figure 4 caption (above); programmer's manual 12 gains the SDM line (a few random loadings violate SDM, and every one also violates bundle power).  No other "2 × 2" cell wording or SDM-binds wording in the manual, guide, glossary or programmer's manual.  (Manual 12.3's "2 × 2, 4 × 4 and 8 × 8 nodes" is mesh refinement, not cells; `report.md` already carries its pre-2.0.0 note.)
- **F-0385 item 4:** manual Table 7 and guide Table 7 say "All `True` expected with the shipped settings"; manual 10.4 and guide 5.2 add that the sequence mode, for testing only, can end a search outside its tolerance (one case, 5.4 × 10⁻⁵ after 16 iterations) and that `search_converged` reports it.  The shipped mode's statements are unchanged.
- **F-0378:** Table 12-1 and Table 12-2 were filled in the numbers pass (CALC-006 v5, CALC-012 v5).
- **Presentation:** new workspace copy `docs/bwr-toy/presentation/README.md` (from T2) with a note at the top that the presentation describes the original model and its control-cell layout, which 2.0.0 corrects.  Slides and video unchanged.

## Numbers filled from CALC-014 v2, CALC-015 v1, CALC-006 v5 and CALC-012 v5 (D-0035, T-M4.8b-7)

- **Base:** the CELLS/v7.18 check below; glossary v8; guide v11.
- **Sources:** CALC-014 v2 (Conclusions 1 to 5, 8, 12; Step 4 and Step 5 tables; Step 7 maps), CALC-015 v1 (Conclusions 1, 3, 7 to 10), CALC-006 v5 (Conclusions; V-13 (a) and (b) lines; per-map record), CALC-012 v5 (Part C table and per-key tables).  The CLI row and the `[717.42030282]` value repeat CALC-014's reference values (the prototype prints the same row).
- **SDM wording (Team Lead's correction):** no "no random loading violates SDM".  Manual 4.9 and Section 7 now say that a few do (up to 5 of 300 on 240, 1 of 300 on 560, none on 764), that each also violates bundle power, that SDM decides no loading's feasibility, and that the tables round the share to 0 percent.  Table B-1 has a new SDM row, "0% (1 of 300)".
- **Seed spread:** the 560 search is quoted as a spread over five seeds (0 / 45.8 / 77.0 EFPD) in Section 1, B.3, Table B-1 (new row) and Appendix C, with the 764 and 240 spreads beside it.

| File and where | Change |
|---|---|
| Manual 1 | Reference pattern 717 EFPD, PBPR 1.296, SDM +0.0141 (meets); searches as seed spreads; cost about 2 ms. |
| Manual 4.1, 4.5 | PENDING marks removed; counts confirmed (22/17/11, 10 groups). |
| Manual 4.9 | Reference SDMs +0.0141/+0.0212/+0.0234; the SDM-violation wording above. |
| Manual 7 | Paragraph rewritten: 92% violate bundle power, median 527 EFPD, 28 of 300 feasible in the second sample, none reaching 620; seed-1 search 620 EFPD, 26 fresh, 31.40 M$, PBPR 0.995, SDM 0.0281; 9 to infeasible and 5 to feasible. |
| Manual 9 | Cost about 2 ms; batch effect: PBPR and cv now within. |
| Manual 11; Figures 2 and 3 | 717 EFPD (97 past), PBPR 1.296 (RPF 2.54), R 0.0106, end at about 18.3 GWd/t (717.42 / 39.13), rodded BOC peak 1.54 with the centre blade fully in, late peak 2.54.  Figures 2 (right panel) and 3 still show the earlier numbers, so each caption carries PENDING (figure, Engineer's redraw). |
| Manual 12.1, Table 12-1 | Five rows filled (CALC-006 v5); DRs 0.979 to 0.994 (240) and up to 0.9995 (764); k-eff max 1.1 × 10⁻⁷; 240/560 flux max 2.35e-5/3.06e-5; others on 764 max 9.9964e-5 (set 334); the "which maps" sentence written; advice "about 1.4 × 10⁻⁴" (the worst warm value, 1.3416e-4, rounded up). |
| Manual 12.2, Table 12-2 | CALC-012 v5 values: 560 rpf_states 1.9e-4, rpf_max 1.2e-4; 764 rpf_states 1.2e-3, rpf_max 1.6e-4, E_states 1.3e-3; PBPR, violations, cv, E_target within; slowest 560 solve 361; L_efpd at most 3.6e-3 EFPD; medians over the random loadings of a batch. |
| Manual 13.1 to 13.6 | Rewritten as the combined v0 to 2.0.0 change (CALC-014 v2), with 13.6 per step (CALC-009 v1.2, CALC-015 v1). |
| Manual B.3, Table B-1, C, D | 2.0.0 values; cell counts in C and D (44/39, 62/52); unrodded nodes in C and D. |
| Manual G.5 | Four provenance rows: CALC-006 v5, CALC-012 v5, CALC-014 v2, CALC-015 v1. |
| Guide 2, 11 (CLI rows), troubleshooting `[717.42030282]` | 2.0.0 row: `717.4 0.0 24 28.80 1.296 2.536 0.0141 0.296`. |
| Guide 13.10 | Three stray "+PV+" placeholders left in D-0035 (not PENDING marks, so missed by the count) removed; counts confirmed. |
| Guide 15.1, 15.2 | Marks removed; advice 1.4 × 10⁻⁴; batch-effect paragraph to CALC-012 v5. |
| Glossary v8; appendices rebuilt | Count marks removed; batch-dependence example "about 1 × 10⁻³". |

## Check against CELLS v1 and SPEC-TECH-001 v7.18 (D-0035)

- **Base:** the D-0035 section-text revision above; glossary v7; guide v10.
- **CELLS v1:** the manual, the guide and the glossary name only `cell`, `n_cells` and `cell_bladed` of the cell attributes, and none of the private names.  Nothing to change.
- **v7.18 (12.1.2 now states the five-map facts):** the PENDING (check, SPEC-TECH-001 12.1.2 for the five maps) mark is removed from manual 12.1 and guide 15.1.  The PENDING (value, CALC-006 v5) marks stay, and one is added to the k-eff maximum "8.6 × 10⁻⁸" in manual 12.1, which v7.18 takes from CALC-006 v5.
- **Glossary v7; both appendices rebuilt:** new "Hot path", "Solver seam" (proposed by the programmer's-manual spec), "Stuck rod (symmetric set)" and "Unrodded node" (proposed by CELLS; the count of unrodded nodes marked PENDING (value, CALC-014 v2)).

## Control cells, SDM and the five maps (D-0035, T-M4.8b-7), section text; numbers to follow

- **Base:** the D-0032 revision; glossary v5; guide v8.
- **Inputs:** decision log rows 18 to 20; NOTE-T-M4.13-3 and the prototype code (`build/prototypes/cells/`).  The CELLS spec, CALC-014 v2 and CALC-006 v5 were not available.
- **Status:** section text only.  Every number that waits for a calc carries a PENDING (value, CALC-014 v2) or PENDING (value, CALC-006 v5) mark.  The five-map wording also carries PENDING (check, SPEC-TECH-001 12.1.2 for the five maps).  The Figure 1 caption waits for the Engineer's redraw.

| File and where | Change |
|---|---|
| Manual 4.1; Figure 1 caption | Control cells centred on the core.  The centre cell has 1 quarter node, plane cells 2, interior cells 4.  Edge cells with fewer than four assemblies have no blade and are never rodded.  Counts marked PENDING. |
| Manual 4.5 | Rod groups are formed from bladed cells only; unbladed nodes are never rodded. |
| Manual 4.9 | The cold map rods bladed nodes only; only a bladed cell can be stuck; the stuck rod is a symmetric set of 1, 2 or 4 blades.  New paragraph: the SDM limit does not bind in 2.0.0 (reference SDMs and the 0 % random share marked PENDING).  R is defined over the counted states, as the code and the guide's Table 7 have it. |
| Manual 6.2 item 6; Section 7 random-pattern paragraph; Section 11 | "37 percent the SDM limit" and "the SDM fails" are removed; the SDM is met; numbers marked PENDING. |
| Manual 12.1 and Table 12-1 | Rewritten for five maps (sets 330 to 333 and 340), with the worst warm and flat values from the decision log; every table cell and the "about 2 × 10⁻⁴" advice marked PENDING (value, CALC-006 v5). |
| Manual 13.1 | Two changes in 2.0.0: the control cells and the hot worth.  Sections 13.2 to 13.6 marked PENDING. |
| Manual Table B-1 | Cells (with a blade) row, marked PENDING. |
| Guide 13.10 (new) | Control cells as the GA's crossover regions: `m.cell`, `m.n_cells`, the new `m.cell_bladed`; an example with its output marked PENDING. |
| Guide 15.1 | Five maps; values marked PENDING. |
| Glossary v6; both appendices rebuilt | "Control cell" rewritten; new "Bladed cell"; "Rod group" names bladed cells. |

## Docs fix pass (D-0032; F-0360, F-0361, F-0362)

- **Base:** the workspace manual after the Liaison's two-space pass; guide v7; glossary v4; `report.md` as after D-0029.
- **Author:** Technical Writer.
- **Inputs:** F-0360 (QA, items 1 to 5), F-0361, F-0362 (Team Lead rulings a1 to a4, b, c, fig3), `tests/D-0032-te-notes.md`, `build/notes/D-0032-fig3.md`, SPEC-TECH-001 v7.16 12.1.2.
- **Status:** ready for the Liaison's two-space check and then the Engineer. The PDF is not rebuilt. No model number changed. The only count that changed is the guide's whole-suite test count (F-0361), and the only numbers removed from the text are the decision ids (a4).

| File and where | Change | Item |
|---|---|---|
| `report.md`, top | New note: the report describes the proof-of-concept model, before version 2.0.0; the manual and the guide describe 2.0.0. | F-0360 item 1 |
| Manual 10.1, statement 2 | "a full square with no symmetry" becomes "the same outline with no symmetry (reflective on every side)". | F-0360 item 2 |
| Guide 15.1; manual Table 12-1 caption; glossary | "The project lead" is introduced at first use ("who owns the model's goals and decides its open questions"), and the guide points to the manual's 12.1. New glossary entry "Project lead". | F-0360 item 3 |
| Manual Table 12-1 | No-break spaces around "×" in every value, so that no value breaks over two lines. The digits are unchanged. Not checked in a rebuilt PDF. If a value still wraps, the column needs a CSS change. | F-0360 item 4 |
| Manual 13.5 | "…no random loading pattern is feasible, and all 300 `cv` values differ, so `cv` decides every pair." | F-0360 item 5 |
| Guide 9, "Run the whole test suite", step 2 | `python -m pytest tests` reports 229 tests (228 passed and 1 skipped); `python -m pytest toybwr/tests` 405 (397 passed and 8 skipped), with or without the GA code. Counts at `cdbb624` from the Test Engineer's note. | F-0361 |
| Guide 15.1; manual 12.1; glossary | "Map" is defined at first use (one loading at one depletion state and rod position, as one solve sees it). New glossary entry "Map". | F-0362 a1 |
| Guide 15.1; manual 12.1 | "Every other map in the stored difficult-loading and regression sets" (guide) and "…of the 764-assembly core in the stored difficult-loading and regression sets" (manual). No claim about all loadings. | F-0362 a2 |
| Guide 15.1; manual 12.1, last paragraph | The "about 2 × 10⁻⁴" advice says where the measured cases lie (deeply rodded hot states at the beginning of the cycle, with a dominance ratio above the Chebyshev bound; the eight misses on the 764-assembly core). It says plainly that the model gives no per-loading signal: each solve meets its own stopping test, so the diagnostic keys do not flag it. | F-0362 a3 |
| Manual 12.1, Table 12-1, 12.2, 13.1, 15, F intro, F.6, G.1, G.2 (five places), G.3; guide 15.1 | Every "decision #N" is replaced with plain words ("the project lead decided", "the accuracy allowance", "the project lead's decision", or the content alone). Appendix G's introduction now says that the project lead's decisions cited in the manual are recorded in the project's decision log. 12.1 now says the project lead (not the developers) decided to document the error, as the decision log records. | F-0362 a4 |
| Glossary; guide Appendix G; manual Appendix H | New entry "B0": the baseline of the original model, stored as the `_v0` files; the test names and descriptions still say B0. | F-0362 b |
| Guide 9, "Messages that stop the model-only run" | The `baseline _v0 names commit …` item, which a 2.0.0 run never prints, is replaced by what the user sees: the two `test_b0_*` failures with their hash or commit asserts, how to read the `-` and `+` lines, what `_v0` (B0) is, and the fix (restore `toybwr/tests/data/`). It also gives the one failing test this produces in `python -m pytest tests`. | F-0362 c |
| Manual Figure 3 caption; section 11 | The caption says that the left panel plots the eight computed states and that the cycle end, past the last state, comes from extending the last step in a straight line to 1.000, which the dashed line marks at 728 EFPD. Section 11's "crosses 1.000 at approximately 18.6 GWd/t" now says the same. | F-0362 fig3 |
| Glossary v5; guide v8; both glossary appendices rebuilt from it | — | — |

## Decision #17 wording (D-0031)

- **Base:** the D-0029 revision below.
- **Author:** Technical Writer.
- **Inputs:** `log/decisions.md` row 17 (option (0), "Accept measured, document it"); SPEC-COMP-M4.12-FINAL v1.4 (the provisional option (0) text).
- **Status:** the #17 text is final and matches SPEC-TECH-001 v7.15 12.1.2. `bwr-toy-manual.pdf` is not rebuilt.

| File and where | Change | Item |
|---|---|---|
| Manual 12.1 | The PENDING (decision #17) paragraph at the head of the section is removed. A new statement follows the decision #14 sentence: the developers accepted the measured values of the eight maps and documented them (decision #17), so the check holds each of the eight maps to its own measured values in Table 12-1, and every other map on every core to 1 × 10⁻⁴. | #17 |
| Manual Table 12-1 caption | The PENDING mark becomes "The check holds each of these maps to its own measured values (decision #17)." | #17 |
| Guide 15.1 | The PENDING mark becomes the same statement, written for the guide. | #17 |
| Guide, draft-notes box | The box is removed, as it asked to be once the PENDING marks were cleared. Its v1 to v6 items are recorded in the D-0022 to D-0029 sections of this file. | #17 |
| Guide frontmatter | Guide v7. | - |

**Checked against SPEC-TECH-001 v7.15 12.1.2 ("The wording the docs must match"), and fixed:**

| Where | Change |
|---|---|
| Manual 12.1, k-eff bullet | "within 1 × 10⁻⁶ of the converged value on every map (largest difference 8.6 × 10⁻⁸)", the spec's digits (was 8.62 × 10⁻⁸). |
| Manual 12.1, 764 bullet | Adds the stopping tolerance of 1 × 10⁻⁶, the set indexes (330 to 335, 339 and 340), the verification limit, the warm start "as the rod search does", the largest warm value (2.2234 × 10⁻⁴ on set 330, about 2.2 times the limit) and the largest flat value (1.9026 × 10⁻⁴ on set 333). No text calls set 330's flat 1.4665 × 10⁻⁴ the worst flat value. |
| Manual 12.1, decision paragraph, and Table 12-1 caption | "The customer accepted these measured values (decision #17)", and the verification holds each map to its own measured flux error. Any new solve method must still pass the flux check on every map, with no exception (decision #14). |
| Manual Table 12-1 | Values unchanged; every value and digit matches. The extra column part (the dominance ratio of the warm solve) is kept. |
| Guide 15.1 | The first paragraph now holds the spec's guide sentence, plus "Every other map, on every core, meets 1 × 10⁻⁴." It no longer pairs 2.2234 × 10⁻⁴ with 1.4665 × 10⁻⁴ as "the worst". |

The manual does not quote the 1.x history figure (1.008 × 10⁻⁴), so spec item 3 does not apply.

**Figures (after the Engineer's redraw on the 2.0.0 tag, `bwr-toy-2.0.0+data.4b40e548443b`):**

| Where | Change |
|---|---|
| Figure 2 caption | The PENDING (figure, T-M4.8-7) mark is removed, and the caption says "in version 2.0.0". I checked the new right panel: its BOC peak is 1.64, as section 11 says. |
| Figure 3 caption | The PENDING mark is removed, and the caption says "in version 2.0.0". I checked the new panels: BOC ARO k-eff 1.062, end of cycle at 728 EFPD, Haling-target peak 1.52, limit 1.96, and a peak of 2.47 at 17.5 GWd/t. |
| Section 11, rodded-peak sentence | The 0.16-era figures (1.47 to 1.66; BOC peak 1.58) are replaced. The rodded peak now "stays between about 1.5 and 1.8 from BOC to 15 GWd/t, inside the bundle power limit". The BOC peak of 1.64 is tied to Figure 2. I read the range from the plot of Figure 3, not from a printed table. |
| Manual 12.1, Table 12-1; guide 15.1 | "The project lead accepted" (the Liaison's change, to match the Appendix G ruling) is kept. |

The manual, the guide, `report.md` and the glossary now have no PENDING marks. `docs/fragments/` is not shipped and is not changed.

## Docs fixes of D-0029 (findings F-0345 and F-0343; glossary "Reproducibility limit")

- **Base:** the D-0028 revision below.
- **Author:** Technical Writer.
- **Inputs:** F-0345 and F-0343 (Team Lead rulings of D-0029); `docs/glossary.md` v3; SPEC-TECH-001 section 7.4: v7.13 at first, then v7.14 (now in the workspace), whose values match the F-0343 ruling; the Engineer's NOTE-F-0335 v2 and its logs.
- **Status:** draft. `bwr-toy-manual.pdf` is not rebuilt. Every PENDING mark and every decision #17 passage is unchanged. The message texts follow NOTE-F-0335 v2, from the Engineer's export and logs, not a commit. I ran none of it.

| File and where | Change | Item |
|---|---|---|
| `report.md`, last section | After the `.quickdev/bwr-toy/bundle/` pointer, a new sentence: the bundle is the proof-of-concept record made with the original model, so its numbers are those of the model version before 2.0.0. | F-0345 |
| `docs/glossary.md` (v3 to v4); manual Appendix H; guide Appendix G | "Reproducibility limit" now reads "The largest difference the model allows between a result and the released baseline for one output, for example on another installation." The example is kept. I left out the Team Lead's "(B-8.2)", because the glossary ships and carries no internal ids (F-0339 ruling). "Batch dependence" now says that it is judged against the same limits but is a different check. | Glossary item |
| Guide 9, section terms | "Reproducibility limit" uses the same wording as the glossary. | Glossary item |
| Guide 9, table of tolerances and limits | The `solve_core` reproducibility limit reads "1 × 10⁻⁵ (k), 1 × 10⁻⁴ (maps)", because the flux map also has 1 × 10⁻⁴. New row: `n_solve_unconverged` and `search_converged` must be identical, for both the lock and the limit. The other rows match 7.4. | F-0343; item 3 |
| Guide 9, "Messages of the model-only run" | The "none set for this output" variant and its step now say that every output in the table has both bounds, so you should not see it. If you do, report it. | F-0343 |
| Guide 9, "Run the whole test suite", step 2 | The 405 count is split as 397 passed and 8 skipped, with or without the GA code (NOTE-F-0335 v2). | NOTE-F-0335 v2 |
| Guide 9, tolerances table | The two "must be identical" rows add "(0 in messages)", which is how the v2 messages print these bounds. The table matches SPEC-TECH-001 v7.14 7.4. | NOTE-F-0335 v2; F-0343 |
| Guide 9, "Messages of the model-only run" | New bullet: both bounds print as 0 for an output that must be identical. "None set" can now appear only for an output that the table does not list. The problem-case skip reason uses the v2 text. The isolation skip row is removed, because that test now passes without the GA code; the count is 8 skips with or without the GA code. New paragraph "Messages that stop the model-only run": the missing-baseline message, the `_v0` commit message and the blocked GA import, each with what to do. | NOTE-F-0335 v2 |
| Guide frontmatter and draft notes | Guide v6, with v5 and v6 items. | - |

## Docs fixes of D-0028 (findings F-0339, F-0335 and F-0341; Researcher's citation check)

- **Base:** the D-0027 revision below.
- **Author:** Technical Writer.
- **Inputs:** F-0339, F-0341 and F-0335 (Team Lead rulings of D-0028); `docs/glossary.md` v2; NOTE-F-0335 v1; SPEC-COMP-M4.8-DOCS v1.1 section 2; the Liaison's relay of the Researcher's citation check of D-0028.
- **Status:** draft. `bwr-toy-manual.pdf` is not rebuilt. Every PENDING mark and every decision #17 passage is unchanged.
- **Message texts (F-0335):** from the Engineer's build note `build/notes/F-0335.md` (NOTE-F-0335 v1, in review) and the logs of the workspace export `build/prototypes/F-0335/`. The code is not yet committed, so the guide describes the export. I ran none of it.
- **`report.md`:** the workspace copy `docs/bwr-toy/report.md`, exported from `c477d3b`.

| File and where | Change | Item |
|---|---|---|
| `docs/glossary.md` (v2 to v3) | "Calculation notebook" no longer names `build/calcs/` or CALC-005; it says the developers' notebooks are team records, not shipped, and points to the manual's Appendix G.5. New entries "Baseline (`_2.0.0`)", "Bit-identical" and "BLAS thread". No "B0" entry: the new F-0335 messages name the baseline `_2.0.0`. The "Baseline" example is the new message `c240_base/keff: not bit-identical to the baseline _2.0.0`. | F-0339, F-0335 |
| Manual Appendix H | The table is rebuilt from `docs/glossary.md` v3, leaving out the (GA code) rows. It is now in the glossary's order; "Batch (P)" takes the glossary's wording; the three new entries are added. | F-0339 |
| Guide Appendix G | The table is rebuilt from `docs/glossary.md` v3, with every row. The "B0 (in lock messages)" row is removed. | F-0339 |
| Guide 9, "Messages of the model-only run" | Rewritten to the new messages. The "not bit-identical" line names `_2.0.0` and gives the largest difference with its position, the lock tolerance and the reproducibility limit, each marked "within" or "exceeded". The subsection also covers the three variants ("none set for this output", different shape, equal values with a different data type), the other model-side messages (`inputs differ from the baseline _2.0.0`, `the baseline _2.0.0 has None`, `standard output differs from the baseline _2.0.0`), and a table of the skip reasons in user terms (8 skips in a full checkout, 9 without the GA code). The steps now say what to do when every difference is within the reproducibility limits, when any is beyond them, and when no limit is set. The old text `differs from the _2.0.0 baseline text` is replaced by the code's message `standard output differs from the baseline _2.0.0`. | F-0335 |
| Guide Appendix D, step 3 and common mistakes | Step 3 says how to read "within" and "exceeded". The single model-only row is split into two: within the limits (install the baseline's numpy; compare only results from this installation), and beyond them or CLI text differs (look for the data-file line, then section 9; do not use the results). | F-0335 |
| `report.md`, summary, 2.4 heading, verification table row, and the last section | "coarse-mesh nodal diffusion solution", "Two-Dimensional One-Group Nodal Solution", "2D one-group nodal solution" and "the standalone nodal solver" now use "coarse-mesh finite-difference diffusion". "Nodal k-inf" (summary and 2.4 body) is kept, because it means the k-inf of each node, not a nodal method. | F-0341 item 1 |
| Guide draft-notes box, "Batch-dependence statement" | No longer says 15.2 quotes no number: 15.2 quotes the 764-assembly exposure figures (F-0333 B-2). | F-0341 item 2 |
| Guide 15, introduction | "points to the manual for the numbers" becomes "gives what each limit is, its main figures ... and points to the manual for the full measured sizes", because 15.1 and 15.2 now quote figures. | F-0341 item 2 (same cause) |
| Manual G.2, third bullet | "(the developers' reading of R18, R19 and R36)" becomes "(the developers' reading of R19 and R36)": R18 was not read for this point. R18 stays cited in the bullet before it and in G.4. | Researcher's check, fix 2 |
| Manual E.4, "D." | The clause on fast-neutron leakage is marked as the developers' reading: "close to D1.  On the developers' reading, this is expected when most leakage is by fast neutrons." R15 and R25 do not state it. | Researcher's check, fix 1 |
| Guide frontmatter and draft notes | Guide v4, with a v4 item. | - |

## Docs fixes of D-0027 (T-M5-5; findings F-0332 and F-0333 B-1 to B-8; Appendix G project lead)

- **Base:** the Liaison's voiced manual and user guide (voice pass D-0026), and `docs/bwr-toy/readme-rows.md` v1.
- **Author:** Technical Writer.
- **Inputs:** F-0333 (Team Lead's rulings); reviews/BETA-WALK-M5; voice-pass-notes item 18; the Engineer's confirmation, relayed by the Liaison, that the base core's reference `L_efpd` on `c477d3b` prints as `[728.11005825]`.
- **Status:** draft. `bwr-toy-manual.pdf` is not rebuilt by this revision. Every PENDING mark and every decision #17 passage is unchanged. New prose follows the voice pass: "the developers" and active voice in the manual; "you" and imperatives in the guide.
- **F-0332** uses the Test Engineer's note `build/notes/F-0332-lock-messages.md` (NOTE-F-0332-LOCK-MESSAGES v1, in review), which landed during this dispatch.

| File and where | Change | Item |
|---|---|---|
| readme-rows.md, Quick Start | The "whole block" ends with `python benchmarks/run_cpga.py --seeds 0 1 2 3 4`, as in the README at `c477d3b`. I did not see the README, so I took the line from the Beta Tester's report, and its place at the end is assumed. | B-1 |
| readme-rows.md, Contents table | New instruction: in the `docs/bwr-toy/report.md` row, write "coarse-mesh finite-difference diffusion solution" instead of "nodal solution". I could not see `report.md`, so I used the term the manual (4.4) and the guide use. | B-5 |
| Guide 15.2; 12 "Things to keep in mind"; batch rows of Appendices A, C and E | On the 764-assembly core, `E_states` (up to 3.6 × 10⁻³ GWd/t) and `E_target` (up to 1.4 × 10⁻³ GWd/t) go beyond their limit of 1 × 10⁻³ GWd/t. These are the values in the manual's 12.2 and Table 12-2. The 15.2 steps now cover exposures as well. | B-2 |
| Guide Appendix E, Common mistakes, first row | `[701.]` (the 1.0.0 value) becomes `[728.11005825]`, the plain print on 2.0.0, which the Engineer confirmed. The row is not a rounding example, so I used the unrounded print. The rest of Appendix E quotes no other output values, and the steps refer to section 10, whose outputs the Beta Tester saw match. | B-3 |
| Guide 8, key-file example | The block starts with `import numpy as np`. | B-4 |
| Guide 9, Run the whole test suite, step 2 | One sentence: the model's own tests run inside `tests/test_toybwr_suite.py`, so `python -m pytest tests` reports 199 tests and `python -m pytest toybwr/tests` reports 405. The counts come from BETA-WALK-M5 (198 + 1 and 397 + 8 on `c477d3b`), because TEST-RESULTS-2.0.0 was not visible to me. | B-6 |
| Manual 5 (How to read the tables; rows 5, 8, 12, 14), 12.3 Sources, E.2, E.4, F.5, G.1, G.2, G.4 intro, Appendix H "Calculation notebook" | Internal record ids are removed from the body. Each place now cites the published R-numbered sources the record rests on, or says that the figure is the developers' own work. A new **G.5 "Provenance: team records"** lists RES-LIT-001, RES-LIT-002 v4.3, RES-REV-M4.7-001 add. 01, RES-BEN-001, CALC-001, CALC-005 v2 Part B, CALC-006 v4 and CALC-007 v5. It marks them as team records not shipped with the code and says where each one is used. `build/calcs/` is no longer named. Two new R-pairings are my reading: G.2 "(the developers' reading of R18, R19 and R36)" for the flux-dependent nodal and CMFD coupling, and E.4 "(R15, R25; Section E.3)" for the cold D. | B-7 |
| Guide Appendix G (glossary), "Calculation notebook" | Same definition as the manual, pointing to the manual's G.5. No CALC id. | B-7 |
| Guide 13.2 | One sentence: `ssga.bwr_toy.model` is a function, called as `ssga.bwr_toy.model()`, and `toybwr.model` is the module `toybwr/model.py`, which cannot be called. On the `toybwr` side, a model is built with `toybwr.ToyBWR()`. | B-8 |
| Guide 9, new subsection "Messages of the model-only run" (before "Other lock messages"); pointer in "Run only the model's own tests"; Appendix D step 3 and a new common-mistakes row; glossary entries "B0 (in lock messages)", "Bit-identical" and "BLAS thread" | The subsection explains the two lock messages that `python -m pytest toybwr/tests` prints: "not bit-identical to B0 (...BLAS...)" and "differs from the _2.0.0 baseline text". Both are bit-identity checks with no tolerance. B0 is the `_2.0.0` baseline. On an unchanged installation the run passes, because the tests pin one BLAS thread, and its two skips ("SPEC-TECH-001 7.3") are expected. The steps say to read the data-file line first, then the numpy and BLAS settings, then the code. I did not add a model-only route to the reproducibility limits. That gap is a product question, raised as F-0335. | F-0332 |
| Manual G.2 (twice) and G.3 | "Pete" becomes "the project lead" as decision-maker. The Liaison lists this for Pete at sign-off. | TL ruling D-0027; voice-pass note 18 |
| Guide frontmatter and draft notes; readme-rows frontmatter and notes | Guide v3 and readme-rows v2, each with a short record of this revision. | — |

**Not checked by me against the running product.** The repository was not among my inputs, so I ran no example. B-4 and B-8 are as the Beta Tester observed them. B-3 is as the Engineer confirmed it.

**Still marked:** PENDING (decision #17) in manual 12.1 and guide 15.1; PENDING (figure, T-M4.8-7) on Figures 2 and 3.

## Rulings of D-0025 (findings F-0313, F-0310 item 1)

- **Base:** the D-0024 revision below.
- **Author:** Technical Writer.
- **Inputs:** F-0313 and the coordinator's relay of the Researcher's close (RES-PROV-SRC-001 v1.1, row 10); F-0310 (item 1 ruled covered by decision #16); CALC-012 v4 Part C; CALC-014 v1 Step 9.
- **Status:** draft. The PDF and the figures are not changed by this revision.

| Where | Change | Basis |
|---|---|---|
| 5, row 10 | Value: 12.0 GWd/t (type A) and 9.0 GWd/t (type B), both assumed. Source: "Peak below about 20 GWd/MTU: R11, R13. The values 12.0 and 9.0 themselves: assumed, no published source found." No text gives "about 10 to 15 GWd/t". | F-0313; RES-PROV-SRC-001 v1.1 row 10 |
| 12.2, Table 12-2 | The 560 `rpf_max` line is part of the documented batch effect: 1.1e-4 against the 1e-4 limit, 6.1e-5 before 2.0.0, with the slowest-seed iterations (389 against 297). PENDING (F-0310) removed. | F-0310 item 1, decision #16; CALC-012 v4 Part C |

| 1, 6.1 item 7, 7, 9 (batch-size item), Table B-1, Appendices B to D | F-0312: the four "(hot worth 0.16)" groups now give their 2.0.0 values. The groups are the random-sample medians (528 / 641 / 715 EFPD; RPF 2.52 / 4.48 / 5.71), the 240 violation split (93% bundle power, 37% SDM), the best pattern of one search per core, and the cost per pattern (2.4 / 12.8 / 33.2 ms). Two statements change in substance: the 764 best pattern misses the bundle power limit by about 9% ($cv$ 0.086), not 2%, and the 240 best pattern meets the target with about 1 EFPD of margin, not 5. The Appendix B conclusion now calls the 764 core the hardest and drops "a longer search would likely" for it. | CALC-014 v1.1 Step 12 |

**Still marked:** PENDING (decision #17) in 12.1 (Pete has not answered); PENDING (figure, T-M4.8-7) on Figures 2 and 3 (Engineer). Section 11's sentence on the rodded peak "with the earlier hot worth of 0.16" (1.47 to 1.66) belongs to Figure 3 and stays until the redraw.

## Final numbers of 2.0.0 (dispatch D-0024, T-M4.8-7; findings F-0307, F-0310, F-0312)

- **Base:** the D-0023 revision below.
- **Author:** Technical Writer.
- **Inputs:** CALC-014 v1 (v0 against 2.0.0 at commit B `4871a68`, with the CALC-012 rerun as Step 9), CALC-009 v1.1, CALC-006 v4.4, SPEC-TECH-001 v7.9 6.6.1, F-0310.
- **Status:** draft. The Engineer redraws Figures 2 and 3, rebuilds the PDF and makes the docs-only commit (next dispatch). `bwr-toy-manual.pdf` and the figures are not changed by this revision.

| Where | Change | Basis |
|---|---|---|
| 1 | PENDING mark removed: the reference numbers (728 EFPD, PBPR 1.262, SDM −0.0083) are those of 2.0.0. The search results are labelled as those of the hot worth of 0.16, not repeated on 2.0.0. | CALC-014 Step 4 |
| 6.1 item 7, 7 | 2.0.0: 93% of 300 random patterns violate a limit; 21 are feasible, none reaches the target. The 0.16 figures (90%, 38%, 522 EFPD, the search) are kept and labelled as such. | CALC-014 Steps 5 and 6 |
| 8.6, 13.1 | The three 2.0.0 identifiers. | CALC-014 Step 3 |
| 8.9 | PENDING mark removed; the section needs no test count. | — |
| 10.4 | On 2.0.0 no solve stops at its cap and every rod search converges, on 300 random patterns per core and the reference patterns. | CALC-014 Step 5 |
| 11 | Section PENDING mark removed (numbers equal CALC-014); BOC peak 1.64 on 2.0.0. Figure marks stay. | CALC-014 Steps 4 and 7 |
| 12.1 | Rewritten for 2.0.0 under option (0): 240 and 560 cores meet 1e-4; the eight 764 maps in new Table 12-1 (flat and warm); max \|Δk\| 8.62e-8; DRs of 2.0.0. PENDING (decision #17) stays. | SPEC-TECH-001 v7.9 6.6.1; CALC-006 v4.4 |
| 12.2 | Rewritten from CALC-014 Step 9: new Table 12-2, one row per core; the three old rows of unnamed or mismatched source are dropped (F-0310 item 3). The 560 `rpf_max` sentence (1.09e-4) is marked PENDING (F-0310). | CALC-014 Step 9; F-0310 items 1 and 3 |
| 13 | Section PENDING mark removed (CALC-014 repeats every number). 13.5 gives CALC-009 v1.1's corrected reason why the two orderings agree (F-0310 item 2). | CALC-014 Steps 5, 6 and 8; CALC-009 v1.1 Conclusion 4 |
| Table B-1, Appendices C and D | "Random patterns violating a limit" is 93% / 100% / 100% on 2.0.0. The random-sample medians, the search rows and the cost per pattern are labelled "(hot worth 0.16)": no input repeats them on 2.0.0. | CALC-014 Step 5 |
| Appendix H | "Batch dependence" example: about 3 × 10⁻³ on the 764 core. | CALC-014 Step 9 |

**Still marked:** PENDING (decision #17) in 12.1; PENDING (F-0310) on the 560 `rpf_max` sentence of 12.2; PENDING (figure, T-M4.8-7) on Figures 2 and 3.

## Revision for model version 2.0.0 (dispatch D-0023, milestone M4.8, finding F-0301)

- **Base:** the manual as copied from the team branch (last changed at `28a35af`; SHA-256 of `bwr-toy-manual.md` begins `e31159c8b44cc33a`).
- **Author:** Technical Writer.
- **Status:** draft. The Engineer rebuilds the PDF and commits the manual, the user guide and the README rows at T-M4.8-7, in one docs-only commit. The figures and `bwr-toy-manual.pdf` are not changed by this revision.

### What I changed

| Where | Change | Basis |
|---|---|---|
| Whole manual | Describes the package `toybwr` (imports, paths `toybwr/data/`, `python -m toybwr`). It no longer names the GA code or its module, and new text uses no GA words. The old section 8 (ready-made problem objects, `register`, the registry, Table 8 of problem fields) is replaced by an optimizer-neutral section 9. | F-0301; SPEC-COMP-M4.8-DOCS 4; SPEC-TECH-001 v7.7 9.11, 12 |
| Title block | Subtitle names the package and model version 2.0.0; "User Guide" dropped from the subtitle, because the user guide is a separate document. Date set to December 2026. | SPEC-COMP-M4.8-DOCS 2 |
| Sections 1 to 3 | Any optimizer (a genetic algorithm one use, simulated annealing another); the solve named "coarse-mesh finite-difference diffusion"; P defined as the number of loading patterns in the batch, 1 or more; Table 1 code column follows the 2.0.0 names. | B-11.3, B-12.10; F-0024 item 6 |
| 4.4 | Title and text: coarse-mesh finite-difference diffusion, not "nodal"; D/Σa is the diffusion area L² (Equation 3, Table 4, Appendix A), cold L² 70.5 cm²; new paragraphs "The name of the solve" and "The solve method in use" (provenance fragment Part 2); pointers to Known limits. | F-0024 items 2 and 6; DOCS-FRAG-M4.7 v5 Part 2 |
| 4.5, 6.1, 6.2, Table 5, Appendix A | Hot blade worth 0.22 (cold stays 0.16). | SPEC-TECH-001 v7.7 3.5; DOCS-FRAG-M4.5 v1 |
| New section 5 | "Where the model inputs come from" (provenance fragment Part 1). Placed as section 5, so that the user guide's pointer "section 5 of the manual" holds. Its title stays in sentence case, exactly as the data files' `about` text names it. Rows 9, 10 and 16: values filled from SPEC-TECH-001 v7.7 3.5 (only the hot worth changes in 2.0.0); row 9 adds "The released data files use only fuel with gadolinia."; row 10 gives 12.0 and 9.0 GWd/t and its reasoning says "No source gives 9 or 12 GWd/t itself" (see F-0307). | SPEC-COMP-M4.8-DOCS 4 item 5; DOCS-FRAG-M4.7 v5 |
| Sections 6 to 11 | Renumbered from 5 to 10; every cross-reference updated. Section 7 (input data): `ToyBWRInputError`, the `about` key. Section 10.1: the unit tests are described as part of the repository suite; a paragraph on the lock and other checks. Section 10.4: the diagnostic keys. Section 11: reference-pattern numbers of 2.0.0 (from the internal step with the same data). | SPEC-TECH-001 v7.7 3, 4 |
| New section 8 | The package `toybwr`: import, data folders, Table 6 and Table 7 as `toybwr` names (with `evaluate_loading`, `n_lim`, `E_states`, `E_target`, `model_version`, `n_solve_unconverged`, `search_converged`), the command line (`--random 0` gives 5), the version identifier, errors, unchecked functions, the model's tests. | F-0024 items 3 and 7; DOCS-FRAG-M4.10 v4 Part 1; M4.4 v2 Parts 1 and 2; M4.3 v3 Parts 1 and 4; user guide v1 section 14 |
| New section 12, "Known Limits" | 12.1 flux error (decision #14; PENDING decision #17), written in the option 1 form of SPEC-TECH-001 v7.7 12 with the 2.0.0 figures (warm start 2.223e-4, flat start 1.467e-4); 12.2 batch dependence (decision #16, F-0144 option 1 wording); 12.3 coarse-mesh error; 12.4 pointers. | B-8.0, B-8.1, B-1.9; DOCS-FRAG-M4.8-batch v3; M4.2 v2; M4.5 v1 |
| New section 13, "Versions" | The hot-worth change (fragment M4.5 Part 1). Earlier results are called "before 2.0.0" rather than by an internal-step name. | B-8.8; DOCS-FRAG-M4.5 v1 |
| Section 14 | Commands use `toybwr`; the `make_variants.py write` step is dropped, because the released data files are not regenerated (see F-0307). | SPEC-TECH-001 v7.7 9.2 |
| New Appendices E, F, G | Diffusion parameters, CPR-equivalent bundle power and research rationale (provenance fragment Parts 3 to 5), with the R-numbered reference list in G.4. The body keeps its numbered References 1 to 12. | B-11.5 to B-11.7 |
| New Appendix H | Glossary from `docs/glossary.md` v1, without the four entries that concern only the GA code's way in (Adapter, GA glue, Re-export, Guarded copy) and without the "population" sentence of "Batch (P)". Nine entries added for terms of the manual: All-rods-out, Beginning of cycle, Constraint violation, Linear reactivity model, Predictor-corrector depletion, Radial peaking factor, Reference loading, Rod group, Shortfall (proposed for `docs/glossary.md` in F-0307). | B-11.4; SPEC-COMP-M4.8-DOCS 2 |

### What is still PENDING

- **PENDING (value, T-M4.8-7):** every number that changes with 2.0.0 and that the inputs gave only for the earlier hot worth or for the internal step with the same data: sections 1, 6.1 item 7, 7, 8.6 (the 12 hash characters), 8.9 (test count and run time), 10.4, 11, 12.1 (dominance ratios, k-eff figures), 12.2 (every number, from the CALC-012 rerun on 2.0.0), 13, Table B-1 and Appendices C and D.
- **PENDING (figure, T-M4.8-7):** Figure 2 (right panel) and Figure 3 show the reference pattern with the earlier hot worth.
- **PENDING (decision #17):** section 12.1, the judged figure and the final wording.

### Not checked by me against the running product

The repository was not among my inputs, and `toybwr` is not importable in my environment, so I did not run any example. New or changed examples: section 9 (scoring with the two instances' result keys) and Appendix B.1 (`toybwr.ToyBWR(toybwr.core_data_path(764))`). The same calls ran in the user guide v1 at the 1.0.0 candidate `b1f1c6f`. The text of section 8 comes from fragments that TEST-RES-DOC-CHECKS v1 to v3 ran on the team branch.

### Source text spacing

Pete's text keeps two spaces after a full stop; text taken from the fragments has one. `build_pdf.py` renders both correctly. The voice pass at M5 can make them uniform.
