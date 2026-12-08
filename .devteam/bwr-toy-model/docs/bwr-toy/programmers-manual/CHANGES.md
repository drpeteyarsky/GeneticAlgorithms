# Programmer's manual change note

This file records the revisions of `bwr-toy-programmers-manual.md` in this folder.  It is a workspace record.  It is not part of the document and does not ship.

## Draft 1 (D-0035, T-M4.14-3), Technical Writer

- **Basis.** Pete's request (decision log row 18, 2026-12-02 20:32Z): a stand-alone programmer's manual that maps the theory to the code.  The structure follows the manual's Sections 3 and 4.1 to 4.10 one by one, then the version identifier and the checks, then the points where the code goes beyond the description.
- **Code read.** `build/prototypes/cells/export/toybwr/` (25ca531 plus the control-cell prototype patch, NOTE-T-M4.13-3).  The fixed code is not committed yet.  The document carries one PENDING (check, code at T2) mark, and every function statement is checked against the committed 2.0.0 code before release.
- **Spec.** SPEC-COMP-M4.14-PROGMAN (`01-spec/components/programmers-manual.md`) did not exist when I wrote this.  When it lands, I restructure to its outline and done checks.
- **Numbers.** The only numbers are the base core's cell counts (from the decision log and the prototype), marked PENDING (value, CALC-014 v2), and constants that the code holds (tolerances, factors).
- **Format.** Markdown with the manual's title header.  Whether it gets a PDF is the spec's call.

## Draft 2 (D-0035, T-M4.14-3), Technical Writer: restructured to PROGMAN v1

- **Basis.** SPEC-COMP-M4.14-PROGMAN v1 (`01-spec/components/programmers-manual.md`): the 20-section outline, the map format and the 8 done checks; SPEC-COMP-M4.13-CELLS v1 for the cell attributes.  Markdown only, no PDF.
- **Structure.** Rewritten into the 20 sections in the spec's order.  New: the opening lines (version, identifier form, the code is the authority), data flow (3), batches and diagnostics (14), errors and how to add a check (15), version, baselines, the lock and what to do when a change moves numbers (16), adding an optimizer with a runnable example (17), the tests with a which-to-extend table (18), the equation and method map (19, Table 3: Eq. 1 to 15 plus 12 method rows) and the index of public names (20, Tables 4 to 7).  Draft 1's "where the code goes beyond the description" list is folded into the sections and the map's Notes column.
- **Voice.** Second person with imperatives; "Eq. n" notation; no internal ids, line numbers or spec section numbers.
- **CELLS v1.** `cell_group` is −1 on a cell without a blade; `cell_bladed` is the only new public attribute; the per-cell assembly count and the node flag are named only as private (`_cell_assemblies`, `_node_bladed`) and left out of the index.  The prototype code still has them public and `cell_group` = 0 there; the manual follows CELLS v1.
- **Map rows corrected against the code.** Eq. 5: evaluations use `_cheb_v0` through `_solve`; `power_iteration` is not called by an evaluation.  Eq. 12 and 13: the maximum over s is over s < `n_lim` (noted).  Added `solve_core`, the loading order, the cell rule, rod groups, rod order, sequence mode, critical search, exposure at target, stuck-rod choice and encoding as method rows.
- **Checks run (prototype code).** Every backticked code name resolves on the prototype except `_cell_assemblies` and `_node_bladed` (expected at T2).  The Section 17 example ran on the prototype in under a second.  Per-file test times are from one prototype run.
- **PENDING marks (4).** Opening (check, code at T2); Section 8.1 cell counts (value, CALC-014 v2); Section 17 example output (check, code at T2); Table 2 test times (check, code at T2).

## Draft 2 numbers (D-0035), Technical Writer

- Section 8.1: the cell-count mark removed; 22 cells, 17 bladed, 10 rod groups and 11 unrodded nodes are confirmed by CALC-014 v2 and CALC-015 v1.
- Three PENDING (check, code at T2) marks remain: the opening, the Section 17 example output and the Table 2 test times.

## Draft 2 at T2 (D-0036), Technical Writer

- Checked against an export of `dbafa59` (tag `2.0.0`): every dotted and bare code reference resolves; `cell_group` is −1 on unbladed cells; `_cell_assemblies` and `_node_bladed` are private; signatures of `_cheb_v0`, `_solve`, `critical_search`, `state_solve` and `haling_shape` as written.
- Opening mark replaced by the T2 statement (tag `2.0.0`, commit `dbafa59`, `bwr-toy-2.0.0+data.4b40e548443b`).
- Section 17: the example ran as written from the export root (0.7 s); its output is now printed.
- Table 2: per-file times from the T2 run (406 passed, 8 skipped, about 26 s); new row for `test_control_cells.py` (new at T2); `test_step_baseline_metadata.py` covers the step baselines.  "Which tests to extend" and Section 8.2 name `test_control_cells.py`.
- F-0385 item 4: Section 9.4 states that the shipped ceiling mode converges on every tested loading, and that sequence mode can miss (one case), with `search_converged` reporting it.
- Section 12: the SDM line of the behaviour spec v5.6.
- No PENDING mark left.

## Follow-up docs commit (F-0381, Beta re-walk), Technical Writer

- **Name of the theory manual.**  "User manual" becomes "the manual" throughout: Section 1 names it once as the theory manual, called "the manual" below; the notation paragraph, the section headings, the Table 3 column header ("Manual") and Table 7's caption follow.  Section 16.4 step 5 says "this programmer's manual" to keep the two apart.
- **Section 8.1 step 5.**  New warning: a `cell_group` of −1 is a valid numpy index that picks the last rod group, so mask with `cell_bladed` first.
- **Section 8.4.**  The reference GA uses every cell for its region crossover, bladed or not, and does not read `cell_bladed`.  The CPGA does not use the cells (its blend crossover works on per-position genes, `ssga/cpga.py` at T2); the earlier text said it did.  New paragraph: swapping a cell's assembly ids can duplicate an id, which `evaluate_patterns` rejects, so a crossover needs a repair step; the reference GA avoids it through its genome (batch, fresh-type and shuffle-label genes) and the label swap in `region_crossover`.  Checked against `ssga/reference_ga.py`, `ssga/cpga.py` and `toybwr/checks.py` at `dbafa59`.
- **Section 17 step 1.**  `ToyBWR` is not thread-safe (class docstring at T2): use processes, one instance each.

## Manual restructure (Pete's sign-off edits), Technical Writer

- The manual's Section 13 ("Versions") is now its Appendix H, and the SDM note left the manual's 4.9 for H.2.  References updated: Section 12 ("manual Appendix H.2"), the Section 16 heading ("Manual Section 8.6 and Appendix H"), 16.4 step 1 ("manual Appendix H") and step 5 ("its Appendix H").  Table 3 maps only the manual's Sections 4.1 to 4.10 and is unchanged.


## Source citations (D-0038, T-M4.14-10, decision #22), Technical Writer

- **Basis.**  PROGMAN v2 (sections 5 and 6), F-0399 "Points for the Writer", and the Engineer's `appendices/symbol-table.md` (from the tag `2.0.0`, `dbafa59`).  Every range is copied from the table (`make_listings.citation`); none is counted by hand.  Nothing under `appendices/` was edited.
- **Section 1.**  "How to read it" now names Appendices A to G.  Two new paragraphs: "The source appendices" (what each appendix holds, generated from the tag by `make_listings.py`, exact for 2.0.0, regenerated for a later version, tests and data not listed) and "Citations" (the form, the range rule, `check_citations.py`, and that a bare "Appendix X" always means a listing).
- **Sections 2 to 17.**  Every code description cites its symbol in the form "`symbol` (Appendix X, lines a–b)".  Where the text wrote a call with its arguments in bold (for example **`ToyBWR.decode(keys)`**), it now gives the citation and then "called as `decode(keys)`".  Table 1 names each file's appendix.  The 4.4 table and the 15 "Where" column carry citations.  Result keys are cited at the dictionary that returns them (`_cycle`, lines 922–926; `_finish_diagnostics`, line 546), as the table gives them.
- **Section 19 (Table 3) and Section 20 (Tables 4 to 7).**  New "Appendix, lines" column with full citations only.  The first header words of the Section 20 tables are unchanged.
- **Manual appendices.**  "Appendix G.2" (7.3 step 4), the Section 16 heading, Section 12 and 16.4 steps 1 and 5 now say "the manual's Appendix G.2" or "the manual's Appendix H".  "The manual" is kept, not "the user manual".
- **End of the Markdown.**  New "Source Appendices" list that links the seven generated files (PROGMAN v2 5.4).
- **Checks.**  `check_citations.py`: 316 citations, 0 failures, 0 uncited Section 20 names, exit 0.  `make_listings.py --check`: 8 files, 0 differ.  PDF rebuilt with `build_pdf.py`: 67 pages (60 before), 500,929 bytes.

## Step citations (F-0396 ruling, PROGMAN v2.1 6.3), Technical Writer

- **Result keys.**  The 58 key citations that pointed at the `return` dictionary of `_cycle` (lines 922–926) or of `_finish_diagnostics` (line 546) now cite the step that computes each key, as the symbol table gives it.  `k_stuck`, `R` and `sdm` cite `ToyBWR._cycle:stuck-cell`.
- **Table 7** has one row per key (23 rows), and each row cites its own step.  The `pbpr` and `shortfall` rows, and their Table 3 notes, say that the step computes only part of the key: the peak or the target, with the ratio or the difference taken in the `return` statement.  The text says the same of `cv`.
- **Steps cited in the prose.**
  - 4.2: `loading-order`.
  - 7.5: `boc-shape`, `state-loop` and `rodded-shape`.
  - 8.1: `cells`, `bladed-cells` and `rod-groups`.
  - 9.1 to 9.4: `fixed-point`, `haling-target`, `group-keys`, `rank`, `fraction`, `first-guess`, `search-loop`, `bracket`, `secant`, `search-converged` and `state-loop`.
  - 10.1 and 10.2: `depletion`, `state-loop`, `interpolation` (both), `extrapolation`, `efpd` and `cycle-length`.
  - 11: `counted-states` and `peak-power`.
  - 12: `cold-map`, `importance` and `stuck-cell`.
  - 13: `efpd`, `violations` and `fresh-fuel`.
  - 14.3: `cap-count`, `search-converged` and `version-stamp`.
- **Fix.**  Table 6 now cites the attribute `ToyBWR.data_sha256` (Appendix B, line 456), not the function `data_sha256` (Appendix D).
- **Checks.**  `check_citations.py`: 32 step rows, 0 table failures; 324 citations, 0 failures, 0 uncited Section 20 names; exit 0.  `make_listings.py --check`: 8 files, 0 differ.  PDF rebuilt: 66 pages, 503,448 bytes.

## F-0400 text items (Beta walk), Technical Writer

- **Table 7, `cv` row.**  Now reads "the violations only; the sum is taken in the return statement", like the `pbpr` and `shortfall` rows.
- **16.4 step 1.**  The pointer for the rules of semantic versioning no longer sends the reader to the manual's Appendix H, which gives only the form.  It now says the rules are in the rest of the step, and that the manual's Section 8.6 defines the MAJOR.MINOR.PATCH form.
- **Section 1, "The source appendices".**  One new sentence: the listings print the code's comments as they are, some of which cite the developers' internal design records by identifier, and those records are not part of this document.  This matches the generated note in each appendix header.
- `check_citations.py`: 325 citations, 0 failures, 0 uncited; exit 0.  The PDF rebuild is left to the Engineer.
