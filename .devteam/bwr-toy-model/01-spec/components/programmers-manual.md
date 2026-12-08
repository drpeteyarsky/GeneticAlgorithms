---
id: SPEC-COMP-M4.14-PROGMAN
type: component
author_role: architect
milestone: M4.14
version: 2.1
status: in-review
owner: team
inputs: ["findings/F-0396 (Team Lead ruling)", "D-0038 (T-M4.14-8)", "log/decisions.md (row 22)", "toybwr/ at tag 2.0.0 (dbafa59), read only", "D-0034 (T-M4.14-1)", "D-0035", "log/decisions.md (row 18: Pete's request for a stand-alone programmer's manual, 2026-12-02 20:32Z)", "docs/bwr-toy/manual/bwr-toy-manual.md (at 25ca531: sections 3, 4, 8, 10, 12; Equations 1 to 15)", "SPEC-COMP-M4.8-DOCS (v1.1)", "SPEC-TECH-001 (v7.18: 2, 3, 4, 5, 7, 8, 9, 10)", "SPEC-COMP-M4.13-CELLS (v1)", "toybwr/ at 25ca531 (file and function names, read only)"]
visible_to: [team-lead, architect, writer, engineer, test-engineer, qa-reviewer, beta-tester, liaison]
---

# Component note: the programmer's manual (T-M4.14-1)

## 0. Change note

**v2.1 (F-0396 ruling, 2026-12-08).** Text only.
- New section 6.3 adds step citations, so a section can point at a step inside a long method. It sets the step rows of the symbol table and the checker's rule.
- Section 6.2 now says that a result key cites the step that computes it, not the return dictionary.
- Section 5.3 adds a header line on the internal ids in the source's comments. The listings keep them.
- Check 10 adds the step rule. Check 12 adds two PDF checks: Table 3's smaller font, and the links.

**v2 (D-0038, decision #22, 2026-12-08).** Text only. Pete asked (row 22) for source appendices with line numbers, and for the sections to cross-reference them by line number. This replaces v1's "no line numbers" rule (sections 1 and 4 item 7).
- New section 5 sets out the appendices: the split, the letters, the headers and the listing format.
- New section 6 sets the citation form and which symbol line a range must contain.
- Sections 1 to 4 change to match. Section 1 now ships a PDF (v1 said no PDF). Section 2 adds the appendices to the outline. Section 3 adds an "Appendix, lines" column to the map. Section 4 adds done checks 9 to 12.
- The old sections 5 and 6 are now 7 and 8.

The other v1 rules stay: no internal ids, and stand-alone. All line numbers and hashes below are from `git show 2.0.0:toybwr/<file>` at `dbafa59`.

**v1 (D-0035, 2026-12-08).** This is the first version. Pete asked (row 18, 2026-12-02 20:32Z) for a stand-alone programmer's manual that describes how the code implements the theory and methods of the user manual, written after the control-cell fix and before the pull request. This note sets its place, its readers, its outline, the format of the equation map and its done checks. The Writer writes it from the code at T2, the new 2.0.0 tag commit (SPEC-COMP-M4.13-CELLS 7), not from this note.

## 1. What the document is

- **Path:** `docs/bwr-toy/programmers-manual/bwr-toy-programmers-manual.md`, one Markdown file, with any figures in the same folder, plus the generated appendices in `appendices/` (section 5.4). **A PDF ships too** (v2, D-0038): `bwr-toy-programmers-manual.pdf`, built by reusing the user manual's `build_pdf.py` (check 12).
- **Reader:** a developer who will read or change `toybwr`, for example to change the rod search, add an output or add an optimizer. The reader knows Python and numpy and has the user manual beside them. The reader does not know the project's internal records.
- **Stand-alone.** It needs only itself, the user manual and the code. It cites the user manual by section, equation and table number, and the code by module, class and function name. **Line numbers only through the appendix citations of section 6** (v2, decision #22). Those citations are exact for 2.0.0, because the code is frozen at the tag. Each citation also names the symbol, so that a reader can still find the code in a later version. No internal ids: no decision numbers, finding ids, spec section numbers, dispatch or task ids. It names the person who decides as the user manual does ("the project lead"). A test may be named by file and test function.
- **Voice.** User documentation: it addresses the reader as "you", steps are imperatives, and the developers are "the developers". The Liaison's voice pass applies (D-0034, section D).
- **Version.** It describes 2.0.0 at T2. Its first lines give the model version and the identifier form, and say that the code is the authority where the two differ.

## 2. Outline (required sections, in this order)

1. **Purpose and how to read this document.** What it maps, the notation (user manual equation numbers as "Eq. n"), and how code references are written (`module.function`, `ToyBWR.method`).
2. **Package layout.** Every file in `toybwr/` (not `toybwr/tests/data/`): `__init__.py`, `__main__.py`, `cli.py`, `checks.py`, `model.py`, `version.py`, `data/`, `tests/`. One line each on what it holds, and what is public (`toybwr.__all__`).
3. **Data flow.** From a data file to a result dictionary: `ToyBWR.__init__` (load, `_validate`, build the operator and the cells, the stamp), then `decode` → `evaluate_patterns` → `_evaluate_loading` → `_cycle` → the result dictionary. A diagram in text or Mermaid is optional. Name which entry points check their inputs (`checks.py`) and which do not, and why (the hot path).
4. **Geometry and data** (user manual 4.1, 7): the mask and `nodes`, the loading order, the inventory and the reference pattern, the data keys each attribute comes from.
5. **Random keys** (4.2): `decode`, `encode`, `reference_keys`.
6. **k-inf** (4.3; Eq. 1, 2): `kinf_two_mode`, `ToyBWR.kinf_hot`, `ToyBWR.kinf_cold`.
7. **The diffusion solve** (4.4, 12.3; Eq. 3 to 5): `_albedo_coeff`, `build_operator`, the precomputed inverses, `dominance_estimate` and the Chebyshev bound, `power_iteration` / `_power_iteration`, the solver seam `ToyBWR._solve` and its table `_SOLVERS` (`_cheb_v0`), warm starts, the stopping test, the iteration cap and `n_solve_unconverged`; `solve_core` (standalone). Say how a new solve method would be added at the seam, and that it must pass the verification and the flux check on every map (user manual 12.1, Appendix G).
8. **Control cells** (4.5 and the user manual's control-cell text and Figure 1, as corrected): the cell rule, `cell`, `cell_bladed`, `cell_size`, `cell_onehot`, the rod groups (`cell_group`, `group_onehot`, `n_groups`) and octant symmetry; how unrodded nodes are kept unrodded in each of the four places (the rod map, the hot search keys, the cold rodded map, the stuck-rod choice); the node weighting of group means. Source: SPEC-COMP-M4.13-CELLS 3 to 5, checked against the code.
9. **The Haling target and the critical search** (4.5; Eq. 6 to 8): `haling_shape`, `ToyBWR.critical_search` (the keys, sequence and ceiling modes, the bracketed secant, the tolerance and `search_converged`), `rod_fraction`, `state_solve`.
10. **Depletion and cycle length** (4.6, 4.7; Eq. 9 to 11): the predictor-corrector in `_cycle`, `_cycle_length` and its extrapolation rules, `_exposure_at_target`, the EFPD conversion.
11. **Thermal limit** (4.8; Eq. 12): PBPR and `rpf_max` over the counted states (`n_lim`).
12. **Cold shutdown margin with the stuck rod** (4.9; Eq. 13): the cold rodded map, the importance weights, the two stuck candidates among bladed cells (the symmetric set), k_stuck, R and SDM; that SDM does not bind on 2.0.0.
13. **Criteria, constraints and violations** (4.10; Eq. 14, 15): `shortfall`, `violations`, `cv`, `cost`, `n_fresh`; where the two ready-made objectives are built (GA side, `ssga.bwr_toy`), and that `toybwr` has none.
14. **Batches and diagnostics** (12.2): what is vectorised over P, why a loading's numbers can depend on its batch (the shared stopping test), `_finish_diagnostics`, `n_solve_unconverged`, `search_converged`.
15. **Errors** (8.7): `ToyBWRInputError`, where each family of checks lives (`checks.py`, `_validate`, `cli.py`), how to add a check without touching the hot path.
16. **Version, identifier, baseline and lock** (8.6, 13): `version.py` (`MODEL_VERSION`, `RELEASED_DATA_SHA256`, the identifier), `data_sha256`; the regression baselines per version in `toybwr/tests/data/`, the lock (`toybwr/tests/test_regression.py`, `lock_limits.py`) and the GA-side reader; **what a developer must do when a change moves numbers**: a new model version, a new baseline, a before/after report, and the project lead's approval; and what a change that moves no number must show (the lock passes).
17. **Adding a new optimizer.** Step by step, with a short, runnable example: build `ToyBWR`, encode candidates (keys, ids, or types and exposures), call `evaluate_patterns` or `evaluate_loading` on a batch, read the scoring keys, record `model_version`. What not to rely on (private names, batch composition at the round-off level). Where the GA-side adapter fits.
18. **The tests.** Each file of `toybwr/tests/`, what it checks, how long it takes, and how to run it; which tests to extend for each kind of change (physics, solve, cells, errors, CLI, version).
19. **Equation and method map** (section 3 of this note): the full table, with its "Appendix, lines" column.
20. **Index of public names**: every name in `toybwr.__all__`, every public attribute of `ToyBWR` and every result key. Each has the section of this document that explains it, and an "Appendix, lines" column (section 6).
21. **Appendices A to G: the source listings** (section 5 of this note). They are generated, never written by hand.

Sections 4 to 17 cite the code they describe in the form of section 6: every function, method, class, constant or attribute that a section describes is cited at least once in that section. Sections 1 to 3 and 18 may cite. Section 18 names tests by file and test function only, because the tests are not listed.

## 3. Format of the equation and method map

One table, one row per numbered equation of the user manual (Eq. 1 to 15 at `25ca531`; the Writer uses the numbering of the user manual at the docs commit), plus one row per unnumbered method that 4.1 to 4.10 describe (for example the random-key decoding, the loading order, the stuck-rod choice, the sequence mode). Columns:

| User manual | What it states | Code | Appendix, lines | Inputs → outputs (names, shapes) | How the code realises it | Notes |
|---|---|---|---|---|---|---|
| section and Eq. n (or "method") | one line, in words | `module.function` or `ToyBWR.method`, and the variable that holds the quantity | the section 6 citation of each symbol in "Code", e.g. `ToyBWR.haling_shape` (Appendix B, lines a–b) | e.g. `t, E` (P, n_pos) → hot k-inf (P, n_pos) | one to three sentences: the discretisation, vectorisation, any division by a constant, warm starts, clipping | where the code differs in form but not in value from the equation, say so, e.g. "the manual's max over s is taken over s < n_lim" |

The rows the Writer starts from (to be checked against the code at T2; the Writer corrects any that the code contradicts and tells the Architect):

| Eq. | Code |
|---|---|
| 1 | `kinf_two_mode`; `ToyBWR.kinf_hot` |
| 2 | `ToyBWR.kinf_cold` |
| 3 | `build_operator` (A, with L² = D/Σa) |
| 4 | `_albedo_coeff`, used in `build_operator` |
| 5 | `_power_iteration` / `power_iteration`, and `_cheb_v0` through `ToyBWR._solve` |
| 6 | `ToyBWR.haling_shape` |
| 7 | `ToyBWR.rod_fraction` (ceiling mode); the search for x in `ToyBWR.critical_search` |
| 8 | `ToyBWR.critical_search` (`kin − W · rod_fraction`) |
| 9 | `ToyBWR._cycle` (predictor-corrector through `state_solve`) |
| 10 | `ToyBWR._cycle_length` |
| 11 | `ToyBWR.__init__` (`efpd_per_gwdt`) and `_cycle` (`L_efpd`) |
| 12 | `ToyBWR._cycle` (`rpfm`, `pbpr`) |
| 13 | `ToyBWR._cycle` (cold rodded map, stuck candidates, `k_stuck`, `R`, `sdm`) |
| 14 | `ToyBWR._cycle` (`shortfall`) |
| 15 | `ToyBWR._cycle` (`violations`, `cv`) |

## 4. Done checks (QA, T-M4.14-5; the Beta Tester, T-M4.14-6)

1. **Every equation mapped.** Every numbered equation of the user manual at the docs commit has a row in the map, and every row names a function that exists at the docs commit.
2. **Every method mapped.** Every method of user manual 4.1 to 4.10 and the control-cell text has a row or a section.
3. **Every public name named.** Every name in `toybwr.__all__`, every public `ToyBWR` attribute and method of the interface, and every result key appears in the index (section 20) and in the section that explains it.
4. **Every code reference resolves** at the docs commit: each `module.function` or `ToyBWR.method` named exists (QA checks with a script that imports `toybwr` and resolves each name).
5. **Correct.** For each map row, QA reads the function and confirms that it computes what the row says.
6. **The example runs.** The new-optimizer example of section 17 runs as written on T2 from the repository root.
7. **Stand-alone.** No internal id and no spec section number. No line number except in a section 6 citation or a listing. The Beta Tester can make the two changes of T-M4.14-6 (change the rod search; add an optimizer) from this document, the user manual and the code alone, and reports each place where they had to guess.
8. **Agrees with the user manual** on every fact and number it repeats. It repeats few numbers; where it does, they come from the user manual.
9. **Listings exact.** `make_listings.py` reads only from the tag and stops unless `2.0.0` points at `dbafa59`. A second run is byte-identical to the first. For each listing:
   - it has the header of section 5.3;
   - with the prefix of section 5.4 stripped, it is byte-identical, line for line, to the named line range of `git show 2.0.0:<path>`;
   - the ranges of the split listings of one file, taken together, cover the file once, with no gap and no overlap;
   - the stated SHA-256 matches the file at the tag.
10. **Citations resolve.** `check_citations.py` checks every citation of the section 6 form, in the body, the section 19 column and the section 20 column. It exits non-zero and lists the failures if any citation fails one of these:
    - the appendix letter exists;
    - a ≤ b;
    - both a and b lie within that appendix's range;
    - the range contains the symbol's anchor line (section 6.2);
    - for a step citation, the rule of section 6.3 holds;
    - every line range in the text carries a symbol or a step name; a bare "lines c–d" is a failure.
11. **Coverage.**
    - `check_citations.py` lists every section 20 name with no citation; the list must be empty.
    - Every section from 4 to 17 that describes code has at least one citation (QA checks by eye).
    - QA follows about 20 citations in the PDF, and the Beta Tester at least 10.
12. **The PDF.**
    - `bwr-toy-programmers-manual.pdf` is built from the Markdown and the generated appendices, by reusing the user manual's `build_pdf.py`.
    - The listings are in a monospace font, and no source line is lost.
    - A line too long for the page wraps with a visible continuation mark and no new line number. At the tag, 51 lines of `model.py` and 36 of `checks.py` are longer than 100 characters; the longest has 159.
    - The line numbers stay aligned.
    - The PDF ships in the repository.
    - **Table 3** (the programmer's manual's Table 3) is set in a smaller font, through a CSS rule that applies to that table only. No other table changes.
    - **Links.** The PDF has no link that points at a `.md` file; `build_pdf.py` rewrites each such link into an in-document anchor. Every internal link in the PDF resolves to an anchor that exists (the Engineer checks the build; QA checks again in T-M4.14-11).

## 5. The source appendices (decision #22)

### 5.1 What is listed

The six modules of `toybwr` at the tag `2.0.0` (`dbafa59`):
- `model.py`, `checks.py`, `version.py`, `cli.py`, `__init__.py` and `__main__.py`;
- not the tests, not the data files.

### 5.2 The split and the letters

I chose to split `model.py` once, at the class boundary, and to give each small module its own letter. The four small modules could share one appendix, but I chose not to. A shared appendix would hold four files that each start at line 1, and the citation form names no file, so "Appendix D, lines 16–20" would be ambiguous. One letter per file keeps every citation unique and the checker simple.

| Appendix | File | Lines (of the file) | Holds |
|---|---|---|---|
| A | `toybwr/model.py` | 1–327 | the module text, `DATA_PATH`, `core_data_path`, the physics functions (`kinf_two_mode`, `_albedo_coeff`, `build_operator`, `dominance_estimate`, `power_iteration`, `_power_iteration`, `solve_core`), the solver seam's `_SEAM_MAX_ITER`, `_cheb_v0`, `_SOLVERS`, `_SOLVER` |
| B | `toybwr/model.py` | 328–974 | the banner comment and `class ToyBWR` (line 332) to the end of the file |
| C | `toybwr/checks.py` | 1–804 | `ToyBWRInputError` and every check |
| D | `toybwr/version.py` | 1–67 | `MODEL_VERSION`, `RELEASED_DATA_SHA256`, `data_sha256`, `_identifier` |
| E | `toybwr/cli.py` | 1–90 | `main` |
| F | `toybwr/__init__.py` | 1–30 | the public names, `__all__` |
| G | `toybwr/__main__.py` | 1–6 | `python -m toybwr` |

- **The split rule.** Appendix B starts at the first line of the comment block that comes right before `class ToyBWR`, with at most one blank line between the block and the class. Appendix A ends on the line before. At the tag, the block is lines 328 to 330 and line 331 is blank, so A is 1–327 and B is 328–974. Nothing is at module level after the class.
- **The generator derives the split** from the file, using `ast` and the rule above. It asserts the numbers in the table, and stops if any of them differs.
- **No class or function is cut.** B holds all of `ToyBWR`.
- **The order** is A to G as in the table. It follows the reader's path: the physics functions, the model, the checks, the version, then the entry points.
- The appendices come after section 20. These letters belong to the programmer's manual only. Whenever the programmer's manual cites one of the user manual's appendices, it writes "the user manual's Appendix G" (or similar), never a bare "Appendix G". A bare "Appendix X" always means a listing.

### 5.3 Each appendix's header

Each appendix gives, in this order:
1. its title, "Appendix X. `toybwr/<file>`", followed, for A and B, by "lines a–b" and one line on what that part holds;
2. the tag and its commit: `2.0.0`, `dbafa59`;
3. the full SHA-256 of the whole file at the tag. A and B both give the hash of `model.py`;
4. the range listed and the file's total line count, e.g. "lines 328 to 974 of 974";
5. one sentence: "This listing is exact for version 2.0.0. It is generated from the tag by `make_listings.py` and is regenerated for any later version; do not edit it by hand."
6. one line on the ids (F-0396 ruling), written by the generator and never added by hand: "Comments in the source cite the developers' internal design records by identifier; those records are not part of this document." The listings keep those ids, because a listing is byte-identical to the tag. This is the one place where internal ids appear, and check 7 does not apply inside a listing or to this line. The Liaison may adjust the wording of this line to Pete's voice once, in the generator's source; the meaning stays.

The hashes at the tag, for the generator to assert:

| File | SHA-256 |
|---|---|
| `model.py` | `70d0b28cf546132fa367368c10370dee286cea1e5ca94ee53c33ee0a66dd0f4e` |
| `checks.py` | `3277555d40d2f4c0b7fd28cc83df219d501efbdddf38e43dfb6dbe4674bad4fc` |
| `version.py` | `e97019f15a62d4aaef75d7f33a92fc05a1403c200b08aff73ace72327db288d4` |
| `cli.py` | `e5c30b043d6fb294ebc72d20300942a6104fcc0c15be756e65c42251392ee36d` |
| `__init__.py` | `a0e59fa481f8b86a50aace530b0635979520512220007cd591d5c4324a5c2c90` |
| `__main__.py` | `7be559b8d49076f66297526f8b53672a5d5e1e489fb9cccb1f360c35b1a5921f` |

### 5.4 The listing format

- **Files.** One generated Markdown file per appendix, at `docs/bwr-toy/programmers-manual/appendices/appendix-<letter>-<name>.md` (for example `appendix-b-model-toybwr.md`).
  - The Writer's Markdown ends with a short "Appendices" list that links them.
  - The PDF build appends them in letter order.
  - Nobody edits them by hand, and the Liaison's voice and two-space pass does not touch them.
- **Lines.** The listing sits in one fenced code block, opened and closed with four backticks. At the tag, no source line contains a backtick fence or a tab, and every line is ASCII. Each source line becomes `f"{n:>{w}}  {line}"`:
  - `n` is the real file line number;
  - `w` is the digit count of the file's last line number (3 for `model.py` and `checks.py`, 2 for the others, 1 for `__main__.py`);
  - two spaces follow, and the line is kept exactly as it is, trailing spaces included. A blank source line keeps its number.
  - Every file ends with a newline at the tag.
- **Checking.** Stripping the first `w + 2` characters of each listing line gives the source back, byte for byte (check 9).

## 6. The citation form

### 6.1 Form

"`symbol` (Appendix X, lines a–b)", with an en dash. A single line is written "line a".
- The symbol is written as the reader would call it:
  - `ToyBWR.critical_search` for a method;
  - `ToyBWR.cell_bladed` for an attribute;
  - `kinf_two_mode` or `checks.as_keys` for a module-level name.
- A name re-exported by `__init__.py` is cited where it is defined, not in Appendix F.
- The range is the whole definition, taken from the Engineer's symbol table: from the `def` or `class` line (or its first decorator) to its last line. To point at one step inside a long function or method, use a step citation (section 6.3), not a narrower symbol range.
- The Writer takes every range from the table and never counts lines by hand.

### 6.2 The anchor line the range must contain

| Kind of symbol | Anchor line |
|---|---|
| function, method, class | its `def` or `class` line |
| module-level constant (`DATA_PATH`, `_SOLVERS`, `MODEL_VERSION`, `SECTIONS`, …) | its top-level assignment line |
| `ToyBWR` attribute (`cell`, `cell_bladed`, `n_groups`, …) | the first line in `ToyBWR` that assigns `self.<name>`. If it is first assigned in a method other than `__init__`, the table says which |
| result key (`keff`, `sdm`, `cv`, …) | **not cited as a symbol.** A result key cites the step that computes it (section 6.3), never the line of the return dictionary. Its row in the symbol table names that step |

The Engineer's symbol table gives, for each symbol: the appendix, the anchor line, the full range and the kind. `check_citations.py` reads the anchors from that table, which is regenerated from the tag with the listings. The checker treats a symbol missing from the table as a failure.

### 6.3 Step citations (F-0396 ruling)

**Form.** "`symbol:step` (Appendix X, lines c–d)". For example: "`ToyBWR._cycle:stuck-cell` (Appendix B, lines c–d)".
- `step` is a short name in lower case, with words joined by hyphens.
- The form is the 6.1 form with ":step" added inside the backticks, so the checker reads both forms with one pattern.
- In running text, a step citation may follow the symbol's own citation: "`ToyBWR._cycle` (Appendix B, lines a–b); the stuck-rod choice is `ToyBWR._cycle:stuck-cell` (Appendix B, lines c–d)". A bare "lines c–d" with no step name is not a citation, and the checker reports it as a failure. That keeps every line number checkable.

**Step rows in the symbol table.** Each step row has five fields:

| Field | What it holds |
|---|---|
| name | `symbol:step`, e.g. `ToyBWR._cycle:stuck-cell` |
| symbol | the enclosing function or method, which is itself a row of the table |
| anchor | **a source line held as text**: the line's exact content with leading and trailing spaces removed. It must occur exactly once within the symbol's range. Never a line number |
| range | c–d, the lines of the step, produced by the generator from the tag |
| kind | `step` |

**Checker rule.** For each step row, the checker:
1. finds the anchor text within the enclosing symbol's range, and fails if it occurs there zero times or more than once;
2. fails unless c ≤ anchor line ≤ d;
3. fails unless c–d lies inside the symbol's range.

A step citation in the text must match a step row's range exactly, or be a sub-range of it that still contains the anchor.

**Required steps.** At least these:
- `ToyBWR._cycle`: `stuck-cell` (the choice among bladed cells, k_stuck, R and SDM), `cold-map` (the cold rodded map) and `depletion` (the predictor-corrector update);
- `ToyBWR.rod_fraction`: `fraction`;
- `ToyBWR.critical_search`: `search-loop`;
- `ToyBWR._cycle_length`: `extrapolation`.

The Engineer adds a step for each result key that has none (see below), and may add others where a section describes a step.

**Result keys.** Every result key in section 20 and in the manual's result table cites the step that computes it. Several keys may share one step, e.g. `k_stuck`, `R` and `sdm` → `ToyBWR._cycle:stuck-cell`. A key that is only copied from an argument or a constant cites the step that copies it. No key cites the return dictionary.

## 7. Riskiest assumption

That the user manual's equations and the code agree closely enough to map one to one. Where they do not (a constant folded in, a maximum taken over a subset, a vectorised form), the map's Notes column says so. A real disagreement in value is a finding for the Writer and the Engineer, not something to paper over in this document.

## 8. Proposed glossary entries

- **Solver seam:** the one method (`ToyBWR._solve`) through which every eigenvalue solve of an evaluation goes, so that a solve method can be swapped in one place.
- **Hot path:** the functions an evaluation calls many times, which check no inputs, so that checks cost nothing per call.
- **Listing:** an appendix that reproduces a source file of the tag exactly, with its real line numbers.
- **Citation:** a symbol name with its appendix and line range, which points from the text into a listing.
