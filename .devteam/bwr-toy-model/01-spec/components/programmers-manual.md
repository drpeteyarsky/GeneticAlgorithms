---
id: SPEC-COMP-M4.14-PROGMAN
type: component
author_role: architect
milestone: M4.14
version: 1
status: in-review
owner: team
inputs: ["D-0034 (T-M4.14-1)", "D-0035", "log/decisions.md (row 18: Pete's request for a stand-alone programmer's manual, 2026-12-02 20:32Z)", "docs/bwr-toy/manual/bwr-toy-manual.md (at 25ca531: sections 3, 4, 8, 10, 12; Equations 1 to 15)", "SPEC-COMP-M4.8-DOCS (v1.1)", "SPEC-TECH-001 (v7.18: 2, 3, 4, 5, 7, 8, 9, 10)", "SPEC-COMP-M4.13-CELLS (v1)", "toybwr/ at 25ca531 (file and function names, read only)"]
visible_to: [team-lead, architect, writer, engineer, test-engineer, qa-reviewer, beta-tester, liaison]
---

# Component note: the programmer's manual (T-M4.14-1)

## 0. Change note

**v1 (D-0035, 2026-12-08).** This is the first version. Pete asked (row 18, 2026-12-02 20:32Z) for a stand-alone programmer's manual that describes how the code implements the theory and methods of the user manual, written after the control-cell fix and before the pull request. This note sets its place, its readers, its outline, the format of the equation map and its done checks. The Writer writes it from the code at T2, the new 2.0.0 tag commit (SPEC-COMP-M4.13-CELLS 7), not from this note.

## 1. What the document is

- **Path:** `docs/bwr-toy/programmers-manual/bwr-toy-programmers-manual.md`, one Markdown file, with any figures in the same folder. **No PDF** in 2.0.0: the Markdown is the deliverable, and T-M4.8b-13 builds no PDF of it.
- **Reader:** a developer who will read or change `toybwr`, for example to change the rod search, add an output or add an optimizer. The reader knows Python and numpy and has the user manual beside them. The reader does not know the project's internal records.
- **Stand-alone.** It needs only itself, the user manual and the code. It cites the user manual by section, equation and table number, and the code by module, class and function name. **No line numbers** (they go stale). No internal ids: no decision numbers, finding ids, spec section numbers, dispatch or task ids. It names the person who decides as the user manual does ("the project lead"). A test may be named by file and test function.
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
19. **Equation and method map** (section 3 of this note): the full table.
20. **Index of public names**: every name in `toybwr.__all__`, every public attribute of `ToyBWR` and every result key, each with the section of this document that explains it.

## 3. Format of the equation and method map

One table, one row per numbered equation of the user manual (Eq. 1 to 15 at `25ca531`; the Writer uses the numbering of the user manual at the docs commit), plus one row per unnumbered method that 4.1 to 4.10 describe (for example the random-key decoding, the loading order, the stuck-rod choice, the sequence mode). Columns:

| User manual | What it states | Code | Inputs → outputs (names, shapes) | How the code realises it | Notes |
|---|---|---|---|---|---|
| section and Eq. n (or "method") | one line, in words | `module.function` or `ToyBWR.method`, and the variable that holds the quantity | e.g. `t, E` (P, n_pos) → hot k-inf (P, n_pos) | one to three sentences: the discretisation, vectorisation, any division by a constant, warm starts, clipping | where the code differs in form but not in value from the equation, say so, e.g. "the manual's max over s is taken over s < n_lim" |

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
7. **Stand-alone.** No internal id, no line number, no spec section number; the Beta Tester can make the two changes of T-M4.14-6 (change the rod search; add an optimizer) from this document, the user manual and the code alone, and reports each place where they had to guess.
8. **Agrees with the user manual** on every fact and number it repeats. It repeats few numbers; where it does, they come from the user manual.

## 5. Riskiest assumption

That the user manual's equations and the code agree closely enough to map one to one. Where they do not (a constant folded in, a maximum taken over a subset, a vectorised form), the map's Notes column says so. A real disagreement in value is a finding for the Writer and the Engineer, not something to paper over in this document.

## 6. Proposed glossary entries

- **Solver seam:** the one method (`ToyBWR._solve`) through which every eigenvalue solve of an evaluation goes, so that a solve method can be swapped in one place.
- **Hot path:** the functions an evaluation calls many times, which check no inputs, so that checks cost nothing per call.
