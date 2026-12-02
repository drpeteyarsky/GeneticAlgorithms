# Manual change note

This file records the revisions of `bwr-toy-manual.md` in this folder. It is not part of the manual and is not built into the PDF.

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
