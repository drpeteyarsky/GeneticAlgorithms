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

## 2.1.0 (D-0042, T-MC01-6b), Technical Writer

- **Basis.**  B-13.10 item 4; SPEC-COMP-MC01-FUELLIB v1.2 (3.3 to 3.8); the listings and symbol table that the Engineer regenerated at commit `5bd114a`, pinned to `ea9583a` (T-MC01-3c); `build/logs/T-MC01-3c/check_citations.txt` (326 citations, 244 failures, 77 uncited names).  I kept the 2.0.0 structure (20 sections, Tables 1 to 7) and voice.
- **Re-citation.**  I re-cited every citation from `appendices/symbol-table.md` with a script that copies each symbol's range from the table; I counted no line by hand.  291 citations changed.  Every old citation was a full range at 2.0.0, so every new one is the full range at 2.1.0.  The Appendix B title in the list of source appendices now reads lines 328–1002.
- **Opening and Section 1.**  Version 2.1.0, the identifier `bwr-toy-2.1.0+data.2516412fdf24` and its selection part.  The code is checked against commit `ea9583a`, not the tag `2.0.0`.  The listings are exact for 2.1.0 and are generated from a pinned commit (F-0476).  The appendix intro before the list says the same.
- **Section 3.1.**  Step 2 adds `check_fresh_types`; step 6 adds the problem's candidate inventory.  **Section 5.**  `reference_keys` also raises under a choice of fresh types.
- **Section 4.3.**  The 42 fuel types, the descriptors (`DESCRIPTOR_KEYS`), the constructor keyword `fresh_types`, the default problem against a problem with a choice (the `types` rule, F fresh candidates per chosen type, the `n_cand` example), the new attribute `fresh_types`, `reference_pattern` `None` under a choice, and the private `_selection`.
- **Section 15.**  Table: the descriptor and inventory checks in the load-time row, and a new row for the `fresh_types` argument.  New paragraph "The checks of version 2.1.0" in words, without error codes: the descriptor rules (E-L16), the single-mode rule (E-L17), the inventory's types and the new undefined-type message (the E-L12 sentence and F-0431 text), the choice of fresh types with the two command-line-only checks (E-L18), and the fresh position under a choice (E-E12, through `as_loading`).
- **Section 16.**  16.1: `MODEL_VERSION` "2.1.0", a minor version; the identifier grammar with `.types.<12 hex>`, its rule and an example (`bwr-toy-2.1.0+data.2516412fdf24.types.0df3d3f8e58a` for `["E45G4"]`, checked on the command line).  16.2: `_2.1.0` and its byte-identity to `_2.0.0`; `<tag>` in the file-name pattern is now `<label>`.  16.3: the lock covers the default problem only; how the developers made the `_2.1.0` lock (spec 3.7: commit A, the check, commit B, the permanent identity test).
- **Section 17.**  The example's output is now that of 2.1.0.  I reran it: the numbers are unchanged and only the identifier line differs.
- **Section 18.**  The whole set: about 45 s, 471 passed and 9 skipped (one run on 2.1.0).  New row for `test_fuel_library.py` (61 tests, about 3 s on 2.1.0); updated rows for `test_errors.py`, `test_isolation.py`, `test_version.py` and `test_final_baseline_metadata.py`; a new "Which tests to extend" row.  I did not re-time the other files; the caption says their times are from 2.0.0.
- **Section 19.**  Two new rows in Table 3: the fuel-type library (the manual's Appendix J) and the choice of fresh types (manual Section 8.1); the intro names them.
- **Section 20.**  Table 6 gains `fresh_types`; a sentence before Table 6 cites the constructor and its new keyword.  Tables 4, 5 and 7 change only in their citations.
- **Scripts (F-0476).**  Docstrings only: `check_citations.py` (lines 11 and 30) and `build_pdf.py` (line 8) now speak of the pinned commit, not the tag.  No behaviour change.
- **F-0480.**  Nothing left to fix here: the manual's Section 8.7 and the user guide already carry the v1.2 E-L12 text and the E-L16 and E-L17 messages (T-MC01-6a).  The programmer's manual quotes the v1.2 text in Section 15.
- **Checks.**  `check_citations.py`: 32 step rows, 0 table failures; 353 citations, 0 failures, 0 uncited Section 20 names; exit 0.  `make_listings.py --check`: 8 files, 0 differ; 0 modules at HEAD differ from `ea9583a`; exit 0.  PDF rebuilt with the workspace `build_pdf.py`: 73 pages, 658,358 bytes, 353 citation links, 28 bookmarks.

## 2.1.0 at commit E (D-0043, T-MC01-6c), Technical Writer

- **Re-citation.**  The listings and the symbol table are now those of commit E (`517b1d2`, regenerated at F `faa1018`).  `toybwr/model.py` lines after 623 moved by 5, and Appendix B now ends at line 1007.  I replaced each of the 56 failing step citations of `build/logs/T-MC01-3d/check_citations.txt` (57 failures less the bare reference below) with the citation that `symbol-table.md` gives in its last column, by script, keeping each symbol name.  That also cites the step of each of the 20 result keys in Section 20.
- **Citations that passed but were stale.**  The checker passes a citation of a function or class whose range holds the anchor line, even if the range is not inside the symbol's range.  So 57 citations of whole methods of `ToyBWR` (for example `ToyBWR._cycle` (Appendix B, lines 871–954)) still passed after the shift, but each one now started 5 lines early and stopped 5 lines short.  Five more (`ToyBWR` itself and `ToyBWR.reference_keys`) stopped at their old last line.  I replaced all 62 with the table's citation, by the same script.  Every citation of a symbol in the table now equals the table's citation or lies inside its range.  The checker gap is finding F-0530.
- **The pin (F-0476).**  The opening line, Section 1 and the appendix introduction now name commit `517b1d2`.  Section 1 gives Appendix B as lines 328 to 1007, and so does the appendix list's link text, which also clears the bare-reference failure on that line.
- **Messages.**  Section 5 already says that `reference_keys` raises on a model built with a choice of fresh types; Section 15 does not quote that message, so no text changes for F-0486.  The E-L12 text that Section 15 quotes matches the code at commit E (F-0470).
- **Checks.**  `check_citations.py`: 32 step rows, 0 table failures; 353 citations, 0 failures, 0 uncited Section 20 names; exit 0.  `make_listings.py --check`: 8 files, 0 differ; 0 modules at HEAD differ from `517b1d2`.  PDF rebuilt with the workspace `build_pdf.py`: 73 pages, 659,280 bytes, 28 bookmarks.


## 2.1.0 docs fixes (D-0044, T-MC01-6d), Technical Writer

- **`check_citations.py` (F-0530).**  The range check now applies to every kind of symbol, not only to steps: a citation fails if its range is not the symbol's range in the symbol table or a sub-range of it.  The failure text names the symbol and its table range.  Docstring item 2 says so.  A citation that a line shift has moved off its symbol's ends now fails even when it still holds the anchor line.  I checked it on a copy of the manual with `ToyBWR._cycle` cited as lines 871–954 (the table gives 876–959): the checker reports that one failure.  The manual text is unchanged.
- **Checks.**  `check_citations.py` on the programmer's manual: 32 step rows, 0 table failures; 353 citations, 0 failures, 0 uncited Section 20 names; exit 0.  PDF rebuilt with the workspace `build_pdf.py`: 73 pages, 659,280 bytes, 28 bookmarks (the text is unchanged, so the size is unchanged).

## 2.1.0 at commit G (D-0046, T-MC01-6e), Technical Writer

- **Re-citation.**  The listings and the symbol table are now those of commit G (`c3b975a`, regenerated at H `b7e5288`; the Engineer copied them byte for byte into this folder).  Appendix A is now lines 1 to 332 and Appendix B lines 333 to 1020 of `toybwr/model.py`; `toybwr/checks.py` grew to 960 lines.  The build note's log (`build/logs/T-MC01-3i/check_citations.txt`) gives 200 failures, from the repository's checker; this folder's checker (the F-0530 version, which also fails a whole-symbol range left behind by a shift) gave 322 failures and 85 uncited Section 20 names on the same text.  I fixed every one mechanically with a script, not by counting lines: a citation whose range was the symbol's whole range in the old symbol table (commit `517b1d2`, from `a440f31`) takes the symbol's whole range in the new table; any other range is the block of old source lines, found again (exactly one match) inside the symbol's new range in the source at G.  All 353 citations resolved this way, none by hand.
- **The pin.**  The opening line, Section 1 and the appendix introduction name commit `c3b975a`; Section 1 and the appendix list give Appendix A as lines 1 to 332 and Appendix B as lines 333 to 1020 (the two bare-reference failures).
- **The depletion window (SPEC-COMP-MC01-FUELLIB v1.4, 3.4.1 and 9.1).**  Section 1 notation: S is `ToyBWR.n_steps`, 8 states or 12.  Section 3.1 step 6: the window is set after the problem inventory and before `_validate`.  Section 4.4: the `n_steps` row and a new paragraph "The depletion window" (`LIBRARY_N_STEPS`, the rule on the `library` marker, no data key, `data["cycle"]["n_steps"]`, E-L15 at the window, not exported, no identifier part), with three new citations (`LIBRARY_N_STEPS`, `ToyBWR.n_steps`, `ToyBWR._validate`).  Section 10.2: the cap (`n_steps` + 2) · `dE` follows the window, 880.43 or 1271.74 EFPD.
- **Section 15 (F-0564).**  The fresh-types bullet names the two hints and when a longer list keeps the list of defined types.
- **Section 18, Table 2.**  The `test_fuel_library.py` row names the window tests and the `"all"` hints; its time is about 7 s (89 tests, one run at H).
- `LIBRARY_N_STEPS` is not added to Section 20: it is not a public name (not in `toybwr.__all__`).
- **Checks.**  `check_citations.py`: 32 step rows, 0 table failures; 356 citations, 0 failures, 0 uncited Section 20 names; exit 0.  `make_listings.py --check`: 8 files, 0 differ; 0 modules at HEAD differ from `c3b975a`.  PDF rebuilt with the workspace `build_pdf.py`: 74 pages, 667,998 bytes, 28 bookmarks, 356 citation links.

## 2.1.0 test count (D-0047, T-MC01-6f), Technical Writer

- **Section 18 (F-0660).**  The sentence before Table 2 now reads 499 passed and 9 skipped (was 471), from the Test Engineer's run at `72096bf` (`tests/results-MC01/D-0046f/R1a-toybwr-tests.log`: 508 collected, 499 passed, 9 skipped, 71.40 s).  The time is given as about a minute and a quarter, from that one measured run on a shared 4-CPU machine with other jobs running; "about 45 seconds" had no measured run behind it.  The per-file times of Table 2 are unchanged.  No other test count is printed in this manual.
- **Cap wording (F-0650).**  Searched: this manual makes no claim that a cycle length at the cap is a lower bound (Section 10 gives the cap formula only).  No change.
- **Checks.**  `check_citations.py`: 32 step rows, 0 table failures; 356 citations, 0 failures, 0 uncited Section 20 names.  PDF rebuilt with the workspace `build_pdf.py`: 74 pages, 668,190 bytes, 28 bookmarks, 356 citation links.

## 2.2.0 at commit M (D-0050 with D-0051 to D-0053, T-MC02-6), Technical Writer

- **Re-citation.**  The listings, `make_listings.py` and the symbol table are now those of the repository at `dbd59c3`, pinned to M `576c314` (version 2.2.0).  Appendix B is lines 333 to 1076.  The checker gave 310 failures on the old text; I re-cited every one mechanically with the D-0046 method (whole-symbol ranges take the new whole range; any other range is the old source block found exactly once inside the symbol's new range): 356 of 356 resolved, none by hand.  The one bare reference (the appendix list, "lines 333–1020") was fixed by hand.
- **The pin.**  Subtitle, opening lines, Section 1 and the appendix introduction name version 2.2.0, commit `576c314` and `bwr-toy-2.2.0+data.ad4809074f80`.
- **Loadings (F-0701).**  3.1 step 2; 4.3 paragraph "The assembly loadings"; 15 the load-time and evaluation-time rows and "The checks of version 2.2.0"; Table 3 J.7 row; Table 5 `fuel_loadings`.
- **Extrapolation (F-0781).**  4.4 `lin_slope` row; 10.2 case 2 and the paragraph on `ToyBWR._cycle:extrapolated`; Table 3 Eq. 10 row and a new 4.7 method row; Table 7 rows for `L_extrapolated` and `L_extrap_efpd`.
- **Version and lock.**  16.1 "2.2.0" and the identifiers, the replaced data hashes; 16.2 and 16.3 the `_2.2.0` baseline, the T-6 skip and "How the developers made the 2.2.0 lock"; 16.4 the approved number-moving MINOR release.
- **Section 17** rerun at `dbd59c3`: same scores, identifier `bwr-toy-2.2.0+data.ad4809074f80`.  **Section 18**: 555 passed and 10 skipped (about 45 s); rows for `test_loadings.py` (under 1 s) and `test_extrapolation.py` (about 6 s), timed once at `dbd59c3`.
- **Checks.**  `check_citations.py`: 33 step rows, 0 table failures; 380 citations, 0 failures, 0 uncited Section 20 names.  `make_listings.py --check`: 8 files, 0 differ; 0 modules at HEAD differ from `576c314`.  PDF rebuilt with the workspace `build_pdf.py`: 81 pages, 719,132 bytes, 28 bookmarks, 380 citation links.
