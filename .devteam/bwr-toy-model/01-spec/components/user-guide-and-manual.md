---
id: SPEC-COMP-M4.8-DOCS
type: component
author_role: architect
milestone: M4.8
version: 1.1
status: in-review
owner: team
inputs: ["D-0024 (the Team Lead's acceptance of F-0307 item 6)", "findings/F-0307 (with the D-0024 triage note)", "PLAN-TASKS-001 (v6.1: 6.11, T-M4.8-2 to T-M4.8-8)", "SPEC-BEH-001 (v4: sections 14 and 17; B-0.2, B-1.9, B-5.9, B-6.5, B-8.8)", "SPEC-TECH-001 (v7.1: 3, 5.7, 9.2, 9.5, 9.11, 12, 13)", "log/decisions.md (rows 12, 13, 14, 16)", "findings/F-0144 (option 1 text)", SPEC-COMP-M4.7-PROV]
visible_to: [team-lead, liaison, architect, researcher, writer, engineer, test-engineer, qa-reviewer]
---

# User guide, manual and README: structure (T-M4.8-2)

## 0. Change note

**v1.1 (dispatch D-0024, 2026-12-02).** I recorded the Team Lead's acceptance of F-0307 item 6: the manual keeps Pete's own section structure instead of the seven-section outline of section 4, with every outline item present. No other outline, rule or check changes.

| Section | Change | Basis |
|---|---|---|
| 4 | New subsection 4.1: the accepted structure, and where each outline item sits in it | F-0307 item 6; the Team Lead's D-0024 ruling |
| 7 | QA checks the outline items against 4.1's map, not against section 4's numbering | as 4 |

## 1. Scope

This note sets the outline of three documents the Technical Writer writes in M4.8 (T-M4.8-5):

1. the **user guide** (B-11.1, B-11.8);
2. the **manual** (B-11.2 to B-11.7, B-12.8);
3. the **README rows** and Quick Start (SPEC-TECH-001 12).

It also fixes where the M4.7 appendices (SPEC-COMP-M4.7-PROV) and the glossary appendix (B-11.4) sit.

**Terms.**
- **User guide:** the how-to document. It shows each task with code that runs, and it is the one document that shows the GA's way in (`ssga.bwr_toy`).
- **Manual:** the reference document for the package `toybwr`. It describes what the model is and does, for any optimizer, and never names the GA code (B-11.3).
- **GA words:** population, genome, fitness, generation (9.11). New text uses none of them, except in the user guide's part "From GA code".

## 2. Choices

| Choice | What I chose | Alternatives and why not |
|---|---|---|
| Where the user guide lives | A separate file, `docs/bwr-toy/user-guide/bwr-toy-user-guide.md` | Inside the manual: the manual may not name `ssga` (B-11.3), but the user guide must show `ssga.bwr_toy` (B-11.3, B-12.8). Inside the README: too long, and the README is not versioned with the model's numbers. |
| Manual file | Kept at `docs/bwr-toy/manual/bwr-toy-manual.md`, revised in place | Moving it into `toybwr/` belongs to F-0125 options B or C, which Pete did not choose (12). |
| Batch-dependence statement | In the manual's "Known limits" section, with a one-line pointer from the user guide | Decision #16 (option C). The manual is where 12 puts it. |
| Glossary appendix | One appendix, at the end of the manual, built from `docs/glossary.md`. Entries that need the GA code (adapter, GA glue) appear only in the user guide's "From GA code" part, so the manual stays GA-agnostic | Two full copies would drift. |
| Use-case appendices | At the end of the user guide | UC-001 is about scoring inside a GA, so it cannot sit in the manual. |

## 3. User guide outline

`docs/bwr-toy/user-guide/bwr-toy-user-guide.md`. Every code example runs on the team branch as written (T-M4.8-3).

| # | Section | Content | Basis |
|---|---|---|---|
| 1 | Quick start | Import `toybwr`, evaluate the reference loading, run `python -m toybwr --reference` and `python -m pytest toybwr/tests`. The one sentence telling the user to check `n_solve_unconverged` (all zeros expected) and `search_converged` (all True expected) | B-11.8; 12 |
| 2 | Build a model | `toybwr.ToyBWR()`, `ToyBWR(path)`, `toybwr.DATA_PATH`, `core_data_path(n)` | B-11.1; 3.1, 9.2 |
| 3 | Evaluate loadings | By keys (`decode`; described as "an encoding of a loading as a real vector, for optimizers that search a continuous space"), by candidate ids (`evaluate_patterns`), by fuel type and exposure (`evaluate_loading`); single and batched. P is "the number of loadings in the batch, 1 or more". One loading at a time is a normal way of working | B-11.1, B-12.11; 3.3, 9.11 |
| 4 | Switch core size | 240, 560 and 764 cores | UC-003 |
| 5 | Read the results | A table of every result key of 3.4 with its unit, including `model_version`, `n_solve_unconverged` and `search_converged` | B-11.1; 3.4 |
| 6 | Record the version | Save `result["model_version"]` with every saved result; do not compare results with different identifiers; `analyze.py` refuses a mix unless told otherwise | B-5.9; 5.7, 12 |
| 7 | Handle errors | Each error the model raises, with its message and what to do | B-11.1; section 4 |
| 8 | Run from the command line | `python -m toybwr` options and exit codes | UC-002; 3.6, 9.7 |
| 9 | Check the model is healthy | Running the suite and reading the lock messages (from `docs/fragments/M4.1-health-check.md`) | UC-004 |
| 10 | Inspect one design | | UC-005 |
| 11 | Find where an input comes from | Points to the manual's provenance table | UC-006 |
| 12 | **Using the results in an optimizer** | BWR-cost is (`shortfall`, `cost`, `cv`) and BWR-margin is (`shortfall`, `pbpr`, `cv`) of `evaluate_patterns(decode(X))`; a scalar or weighted form is the optimizer's own choice. One line pointing to the manual's batch-dependence statement | B-12.10; 9.11, 12 |
| 13 | **From GA code** | `ssga.bwr_toy` is the GA's way in and gives the same objects; the two ready-made problems, `register` and `model()` live there; the old `ssga/data/` paths work and hold the same files; the rebinding rule of 9.5: patch `toybwr.model.<name>`, a class attribute or an instance attribute, never a name on `ssga.bwr_toy` | B-11.3, B-12.4, B-12.8; 9.2, 9.3, 9.5 |
| App. | Use-case appendices | UC-001 to UC-006 | T-M4.8-5 |

Sections 1 to 12 use no GA words. Section 13 may.

## 4. Manual outline

`docs/bwr-toy/manual/bwr-toy-manual.md`. Pete's voice; "the developers" for self-reference; never names `ssga` (B-11.3).

| # | Section | Content | Basis |
|---|---|---|---|
| 1 | What the model is | The package `toybwr`, for any optimizer: a GA is one use, an optimizer that scores one loading at a time (for example simulated annealing) is another | B-11.3, B-12.10 |
| 2 | The package | Import, data files in `toybwr/data/`, `python -m toybwr`, `core_data_path`, the version identifier, the errors | B-12.1 to B-12.3; 12 |
| 3 | Physics | From SPEC-TECH-001 8, for version 2.0.0: hot worth 0.22, cold worth 0.16. The solve name of B-7.4 (SPEC-COMP-M4.7-PROV 3.4). "Diffusion area" for D/Σa | B-7.4, B-11.2; 8 |
| 4 | Interface tables | Table 6 (functions and constants, 3.1) and Table 7 (result keys, 3.4) as `toybwr` names, including `evaluate_loading`, `n_lim`, `E_states`, `E_target` and the new keys | 12; F-0024 |
| 5 | Where the model inputs come from | The provenance table (M4.7) | B-7.1 to B-7.3; UC-006 |
| 6 | Known limits | (a) The flux-error statement of decision #14 (12). (b) The batch-dependence statement (section 5 of this note). (c) The coarse-mesh error (from `docs/fragments/M4.2-coarse-mesh-error.md`) | B-8.0, B-1.9; 12 |
| 7 | Versions | The numbers quoted are those of 2.0.0. Internal steps are not described | B-8.8, B-11.2 |
| App. | 560-assembly core; 764-assembly core | Kept | B-0.2 |
| App. | Diffusion parameters | M4.7 | B-11.5 |
| App. | CPR-equivalent bundle power | M4.7 | B-11.6 |
| App. | Research rationale | M4.7 | B-11.7 |
| App. | Glossary | From `docs/glossary.md`, GA-specific entries left out (section 2) | B-11.4 |

### 4.1 The manual keeps Pete's structure (v1.1; F-0307 item 6, accepted in D-0024)

The Writer revised the manual in place and kept its existing structure: Pete's sections, now 1 to 15, and Appendices A to H. The Team Lead accepted this. The outline of section 4 is a list of what the manual must hold, not a required order or numbering. Every item of it is present, as F-0307 item 6 maps it:

| Outline item (section 4) | Where it is in the manual |
|---|---|
| 1 What the model is | sections 1 to 3 |
| 2 The package | section 8 |
| 3 Physics | section 4 |
| 4 Interface tables (Tables 6 and 7) | sections 8.3 and 8.4 |
| 5 Where the model inputs come from (the provenance table) | section 5 (where the user guide expects it) |
| 6 Known limits | section 12 |
| 7 Versions | section 13 |
| Appendices (560 and 764 cores, diffusion parameters, CPR-equivalent bundle power, research rationale, glossary) | Appendices A to H |

The rules of section 4 still apply to the content wherever it sits: Pete's voice, "the developers" for self-reference, no `ssga` (B-11.3), no GA words in new text. This map is the Writer's, from F-0307. I have not read the manual; QA checks the map at T-M4.8-8 (section 7).

## 5. Batch-dependence statement (decision #16)

Per-loading convergence is not in 2.0.0 (decision #16). So the manual states the batch effect, in F-0144's option 1 ("document") wording:
- the final version's numbers for a loading can depend slightly on the other loadings in its batch;
- on the 560 and 764 cores this goes beyond the B-8.2 limits on power-shape outputs, up to about 1e-3, and on PBPR and the violation sum up to about 5e-4;
- it does not change k-eff, cycle length, costs or rankings at the measured level.

The Writer takes the numbers from the M4.12 CALC-012 rerun on the final version (T-M4.12-7), not from the v0 numbers above, and writes them without GA words ("rankings", not "GA rankings").

SPEC-TECH-001 v7.1 12 still describes the per-loading convergence case. Decision #16 overrides it, and SPEC-TECH-001 v7.2 corrects it.

## 6. README rows

`README.md`, in the repository root (it may name `ssga`):

| Where | Change |
|---|---|
| Contents table, new row | `toybwr/`: "the toy BWR core model, separate from the GA code" |
| Contents table, `ssga/` row | Adds that the BWR problems reach the model through `ssga.bwr_toy` |
| Contents table, `docs/` row (if present) | Names the manual and the user guide |
| Quick Start | Adds `python -m pytest toybwr/tests` and `python -m toybwr --reference` |

The v2 alias text (an optional `toybwr` that imports `ssga`) is removed everywhere (12).

## 7. Checks

- QA (T-M4.8-8): every outline item of section 4 is present in the manual where 4.1 maps it (v1.1); every name, key, default and number matches the code of 2.0.0 (B-11.2); Tables 6 and 7 match 3.1 and 3.4; every result key has its unit; the manual does not name `ssga`; no GA words in new text outside the user guide's section 13.
- T-M4.8-7: numbers from the `2.0.0-dev.1` baseline, which is bit-identical to `_2.0.0` (7.6; P3 under option C).

## 8. Riskiest assumption

That the user guide's code examples run as written through `toybwr` and, where shown, through `ssga.bwr_toy`. T-M4.8-3 tests it.

## 9. Proposed glossary entries
- **User guide:** the how-to document for the model, with code that runs.
- **Manual:** the reference description of the package `toybwr`, for any optimizer.
