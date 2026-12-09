---
id: SPEC-BEH-001
type: spec-behaviour
author_role: architect
milestone: M2
version: 3
status: draft
owner: customer
inputs: [BRIEF-001, UC-001, docs/gatool/spec.md rev 2, SPEC-REV3-DELTA v3, F-0001, F-0002, F-0003, F-0009, F-0014, F-0015, F-0019, F-0020, F-0023, F-0024, F-0025, F-0026, F-0029, F-0030, F-0038, F-0043, decision #6, decision #7, toybwr 2.1.0 on main (merge b1a28ca; `toybwr/` identical to commit 119ea0c)]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, technical-writer, release-manager]
---
# Behaviour specification

## 1. Overview

1. This is the behaviour layer of `gatool`, the configurable GA tool for the toy BWR. It is an index, not a copy. The approved behaviour text is `docs/gatool/spec.md` revision 2 (cited as **S§n**, for example S§5.2 or S-Table 4) plus the revision 3 delta `01-spec/spec-rev3-delta.md` (cited as **Δn**, for example Δ2.3). Where the two differ, the delta wins once Pete confirms it. Until then, items that rest only on the delta are marked *(rev 3)*.
2. Each behaviour has an id **B-x.y**, where x is the section of this file. Each is testable, and each names the acceptance criteria (AC-1 to AC-9, brief BRIEF-001) and use cases (UC-001 to UC-006) it serves. Section 8 gives the two traceability tables.
3. I keep implementation out of this file. The technical layer (`01-spec/technical.md`) says how each behaviour is built and tested.
4. Items that depend on a point Pete has not yet decided are marked with its finding number: **[F-0003]** (with F-0019 and F-0026), **[F-0009]**, **[F-0014]**, **[F-0015]** and **[F-0025]**. The delta's Section 0 lists these points with their options and my recommendation; each marked item here states the recommended option.
5. **Version 2.** I changed no behaviour that revision 2 approved. The changes follow the M2 review and the dispatch D-0002: the resume and E9 items use the delta's five seed states (F-0023); the descriptor items cite the delta's single place for those rules (Δ3.3, Δ3.4; F-0024); B-4.7 names F-0002 and Δ9 as its source instead of AC-6 (F-0025); the cap wording follows toybwr 2.1.0 at commit 119ea0c (F-0038); new marked items B-3.34 (F-0014) and the summary times in B-4.3 (F-0015); the use-case index is completed (F-0029); terms are added (F-0030). Every item that rests on the delta stays marked *(rev 3)* until Pete confirms it.
6. **Version 3.** Traceability only; no behaviour and no marked item changed (F-0043, dispatch D-0003). The constraint rows B-6.1, B-6.2 and B-6.9 now read "brief constraint" in the AC column, because no acceptance criterion contains them, and table 8.1 lists them in their own row instead of under AC-4, AC-5, AC-7 and AC-8.

## 2. Inputs

| Id | Behaviour (what the tool accepts) | Spec text | AC | UC |
|---|---|---|---|---|
| B-2.1 | The tool runs from the command line (`python -m gatool list / check / run / compare`) and from Python (`gatool.config`, `gatool.run`). | S§2.1 items 1, 6; S§8.1 | AC-1 | UC-001, UC-002, UC-005 |
| B-2.2 | A configuration is a TOML file, keyword arguments, or `--set section.key=value` overrides; the user gives only what changes, and every other parameter takes its default. | S§2.1 item 4; S§5 opening; S§8.1 | AC-1 | UC-003 |
| B-2.3 | The variant is named by its tokens `cp`, `af`, `ss`, `spe` joined with "+" in that order, `ref` for none, or by one of the five preset names; overrides may follow a preset. | S§3 (last paragraph); S-Table 11 | AC-1 | UC-001, UC-002 |
| B-2.4 | The core is 240, 560 or 764 (`run.core`), or any data file `toybwr` accepts (`run.data`) whose default model has a reference pattern. | S-Table 3; Δ2.1 | AC-1 | UC-002 |
| B-2.5 | Every parameter of S-Tables 3 to 10 exists with the default given there. | S§5.1 to S§5.7 | AC-1 | UC-003 |
| B-2.6 | The figures-of-merit table `[fom.<name>]` gives each figure a role, a form and weights, with the defaults of S-Table 4 and the token changes of S-Table 5. | S§5.2 | AC-1 | UC-003 |
| B-2.7 | `fuel.fresh_types` (or `--fresh-types`) takes `"all"` or a list of fuel-type names, per problem; with none, the problem is the data file's own. *(rev 3)* | Δ2.2 | AC-5 | UC-004 |
| B-2.8 | `[fuel.<type>]` gives descriptor values that the data file lacks and may name further descriptors; its defaults are A = (4.2, 8) and B = (3.6, 5) under the data file's descriptor names (`enrichment_wt_pct`, `n_gd_rods`); revision 2's names `u235_wt` and `n_gd` are refused (E6). *(rev 3)* | Δ3.6; Δ3.3 items 1, 2; S-Table 13 | AC-4 | UC-004 |
| B-2.9 | `run.seeds` defaults to 10 seeds (0 to 9); `run.workers` sets the number of parallel processes. | S-Table 3 | AC-1, AC-6 | UC-001 |

## 3. Behaviours

### 3.1 Combinations and the generation loop

| Id | Behaviour | Spec text | AC | UC |
|---|---|---|---|---|
| B-3.1 | The tool runs each of the 12 valid combinations (S-Table 2 rows 1 to 12) on the 240-, 560- and 764-bundle cores. | S§3; S§4.1; S§8.3 item 3 | AC-1, AC-6 | UC-002 |
| B-3.2 | `python -m gatool list` prints the axes, presets, figures of merit and the 16 combinations with their status. | S§8.1 | AC-1 | UC-002 |
| B-3.3 | With `ss` and `af`, the figures-of-merit table decides which figures go to the fitness and which to the appeal, whatever their form. | S§4.2 rule 1 | AC-1 | UC-003 |
| B-3.4 | With `cp+ss`, SS picks the parents and the CP operators make the children. | S§4.2 rule 2 | AC-1 | UC-002 |
| B-3.5 | With `ss+spe`, both elites are kept unchanged at each debut; newcomers come from the fitness elite, or half from each elite with `spe.debut_parent = "both"`. | S§4.2 rule 3; S-Table 10 | AC-1 | UC-002 |
| B-3.6 | With `ss`, the reported design is the most appealing of the `top_k_final` fittest of the final generation, and the fittest design is the hall-of-fame best; both are written. Without `ss`, both are the hall-of-fame best. | S§4.2 rule 4; S§8.3 item 7 | AC-1 | UC-002, UC-005 |
| B-3.7 | Every evaluated design carries F_ref (S-Table 4 defaults, per-core normalizations), whatever the selection fitness. | S§4.2 rule 5; S§5.2 "F_ref" | AC-1 | UC-003, UC-005 |
| B-3.8 | The same seed gives the same result with 1 and with 4 workers. | S§8.3 item 6 | AC-1 | UC-001 |

### 3.2 Figures of merit, heuristics and the genomes

| Id | Behaviour | Spec text | AC | UC |
|---|---|---|---|---|
| B-3.9 | The selection fitness is F0 plus the fitness terms; the appeal is the sum of the appeal terms; a figure's role, form and weights move only the term they name, and F_ref is unchanged by any `[fom]` setting. | S§5.2; S§8.3 item 2 | AC-1 | UC-003 |
| B-3.10 | The asymmetric form applies to PBPR, SDM, both or neither, each with its own weights; `fom.pbpr.states = worst` takes the worst state on the penalty side. | S§5.2; S-Table 5 | AC-1 | UC-003 |
| B-3.11 | The reference cost and the target cycle length come from the core's data file through the default model (28.8, 67.2 and 91.2 M$ per quarter core; 620 EFPD), also under a fresh-type selection. | S§5.2 "Per-core normalizations"; Δ2.3 item 2(c) | AC-1, AC-5 | UC-002, UC-004 |
| B-3.12 | Each heuristic switch (checkerboard, twice-burned periphery, no adjacent once-burned) can be turned off; the loadings stay valid in every equilibrium cycle, and only the locations the switch names change. | S§5.3; S-Table 6; S§8.3 item 5 | AC-1 | UC-006 |
| B-3.13 | With the twice-burned periphery off, the reference genome's batch map is repaired by rules 1 to 3, and rule 3 keeps cycle 1 within the burned inventory; it never fires with the periphery on. *(rev 3)* | Δ6.1 | AC-1, AC-9 | UC-006 |
| B-3.14 | The reference genome's fresh-type genes and its "change fresh type" move range over the fresh types of the problem, in data-file order. *(rev 3 wording; unchanged on the default problem, with the same random draws)* | Δ2.3 item 1; Δ3.4 item 1 | AC-4, AC-5 | UC-004 |
| B-3.15 | `ss.top_k_elite` and `ss.top_k_final` act separately; with both at 10 the tool reproduces the SSGA. | S§5.6 | AC-1 | UC-003 |
| B-3.16 | The SPE schedule runs any usable stage list, with either `move` or `fresh` first; the closed move genes are a shared per-seed shuffle or zero (`spe.frozen_move`); debuts use the never-silent mutation (or `random`). | S§5.7; S-Table 10 | AC-1 | UC-002, UC-003 |
| B-3.17 | `spe.frozen_design` defaults to the first fresh type of the problem in data-file order (A on the default problem). *(rev 3)* | Δ5.1 | AC-1, AC-5 | UC-004 |

### 3.3 Fuel types, selection and descriptors *(rev 3)*

| Id | Behaviour | Spec text | AC | UC |
|---|---|---|---|---|
| B-3.18 | No fuel type is named in the tool except as a validated default; a library with three or four types runs every valid combination and reports one count per type. | S§6 (opening); S§8.3 item 4 | AC-4 | UC-004 |
| B-3.19 | With a selection, both genomes load fresh fuel only from the selected types; the burned fuel is the data file's. | Δ2.3 item 1 | AC-5 | UC-004 |
| B-3.20 | With a selection, the regions, the CP reference state (cycle 1 and snap order) and the per-core normalizations come from the default model, so they do not depend on the selection. | Δ2.3 item 2 | AC-5 | UC-004 |
| B-3.21 | With a selection, each run file records `toybwr`'s identifier with the selection part, and such runs are never compared with runs of another identifier. A list given explicitly is a selection, even `["A", "B"]`: it has a selection part and is not the default problem. | Δ2.3 items 3, 4; S§8.2 item 3 | AC-5 | UC-004, UC-005 |
| B-3.22 | The descriptors are exactly toybwr 2.1.0's three descriptor keys (`enrichment_wt_pct`, `gd2o3_wt_pct`, `n_gd_rods`, in that order) plus any key that `[fuel.<type>]` names; no other key of a fuel type's record (such as its cost or k-inf parameters) is a descriptor. Values come from the data file where it gives a number, with `[fuel.<type>]` filling the values it lacks; where both give a number they must agree (else E12). | Δ3.3 items 1 to 4 | AC-4 | UC-004 |
| B-3.23 | A descriptor that is null or missing for any fresh type of the problem is dropped; [F-0003] so is a descriptor with one value over all of them. The kept descriptors keep the order of B-3.22, which gives (`enrichment_wt_pct`, `n_gd_rods`) on the default problem. Kept descriptors (with each type's values and their source) and dropped descriptors (with reasons) are printed by `check` and stored in the run file. | Δ3.3 items 5, 6, 8 | AC-4 | UC-004 |
| B-3.24 | The CP fresh gene has one value per kept descriptor; bounds are each descriptor's minimum and maximum over the fresh types of the problem; values are scaled to [0, 1] for the snap and the never-silent step; in both, ties go to the cheaper type, then the earlier in data-file order, and [F-0009] a tie means exactly equal computed distances. | Δ3.4 items 3 to 8 | AC-4 | UC-004 |
| B-3.25 | On the default problem, the CP genome's fresh gene equals revision 2's (U, Gd) gene in values, bounds and random-number order, so the presets give the same numbers as revision 2, whether toybwr is 2.0.0 or 2.1.0. | Δ3.4 items 3, 11 | AC-3, AC-4, AC-8 | UC-001 |
| B-3.26 | [F-0003] With one fresh type of the problem, every fresh location gets that type. CP genome: the fresh gene group is empty, and no descriptor is needed. Reference genome: when the mutation draws the "change fresh type" move, it draws again among the other five moves. | Δ3.4 items 2, 10; Δ3.7 E12 (a) | AC-4, AC-5 | UC-004 |

### 3.4 Running, resuming and verification

| Id | Behaviour | Spec text | AC | UC |
|---|---|---|---|---|
| B-3.27 | The tool validates the whole resolved configuration before any seed starts, lists every error and warning at once, and stops with exit code 2 on any error. `check` validates alone and prints the resolved configuration. | S§7.1 | AC-2 | UC-002, UC-003, UC-004 |
| B-3.28 | Repeating a run into the same folder gives each seed in it one of five states (complete, foreign, unreadable, partial, absent; Section 7). It skips every complete seed (one printed line each), runs every partial seed again from scratch (including a seed whose JSON file belongs to this run but whose text file is missing), and runs the absent seeds; the files then equal an unbroken run's, except the run-time fields and the git commit. *(rev 3)* | Δ7.1 items 1, 3 to 5, 9 | AC-6 | UC-001 |
| B-3.29 | Seeds may be added to a folder that holds the same configuration; the summary is rewritten over every complete seed in it. | Δ7.1 items 6, 7; S§8.2 item 2 | AC-6 | UC-001 |
| B-3.30 | An error inside one seed's process is written to that seed's error file, the other seeds finish, the summary covers the complete seeds, and the tool ends with exit code 1 naming the failed seeds; the next run of the same command reruns them. *(rev 3)* | Δ11 item 2 | AC-9 | UC-001 |
| B-3.31 | The five presets match the stored 240-core results: Welch \|t\| < 2.1 on F_ref, EFPD, cost, PBPR and SDM of the reported designs, and the mean best F_ref at generations 10, 25, 50 and 75 within two standard errors of the stored mean. A failed figure may be rerun with 10 more seeds. | S§9.1 | AC-3 | UC-001 |
| B-3.32 | If the runs use a model identifier other than the stored results', the match crosses identifiers only after one seed per preset gives bit-identical results on both versions. | Δ11 item 4; F-0001 | AC-3 | UC-001 |
| B-3.33 | On the 560- and 764-bundle cores, every valid combination gives loadings that meet the decoder rules in every equilibrium cycle, settled cycles, and a best F_ref above the core's reference pattern through the same fitness. | S§9.2 | AC-6 | UC-002 |
| B-3.34 | [F-0014] A resume after the code changed is neither refused nor warned about; each run file records the `gatool` version and git commit that made it. *(rev 3)* | Δ7.1 item 8; S§8.2 item 1 | AC-6 | UC-001 |

## 4. Outputs

| Id | Behaviour | Spec text | AC | UC |
|---|---|---|---|---|
| B-4.1 | Each seed writes `run_seed<k>.json` and `.txt` with everything S§8.2 item 1 lists: resolved configuration, hash, model identifier, core, gatool version, git commit, warnings, reported and fittest design, hall of fame and per-generation history. With `cp`, the resolved configuration holds the descriptor table, and each genome's fresh part is recorded under the descriptor names. *(rev 3 for the descriptor record)* | S§8.2 item 1; Δ3.3 item 8; Δ3.4 item 9 | AC-1 | UC-001, UC-003 |
| B-4.2 | Each design in a run file carries `n_fresh_by_type`: one count per fresh type of the problem, in data-file order, zeros included, summing to the fresh count. *(rev 3)* | Δ8.1 | AC-4 | UC-004 |
| B-4.3 | Each configuration writes `summary.json` and `.txt` with the mean and standard deviation over seeds of every run-file quantity, one count statistic per fresh type, the count of designs over the PBPR limit, and [F-0015] the wall time of the last command (labelled so) and the total compute time (the sum of the seeds' run times). | S§8.2 item 2; Δ8.1; Δ7.1 item 7 | AC-1, AC-4 | UC-001, UC-004 |
| B-4.4 | `compare` writes a table in the form of `results/specpga/comparison/comparison.txt`: F_ref, EFPD, cost, PBPR, SDM, one column per fresh type, cost per 100 EFPD, the thermal-limit block, Welch t against the first configuration, and the mean best F_ref by generation; plus a fitness-versus-generation figure when matplotlib is installed. | S§8.2 item 3; Δ8.1 | AC-1, AC-4 | UC-005 |
| B-4.5 | `compare` reads gatool runs and stored module runs, pools folders given as one argument, takes stored per-type counts from `n_fresh_by_type` or from `n_<Name>` keys that sum to `n_fresh`, and marks configurations with W3. *(rev 3 for the stored-count rule)* | S§8.2 item 3; Δ8.1 | AC-4 | UC-005 |
| B-4.6 | Every summary and comparison reports how many reported designs exceed the PBPR limit in any state up to the target, the largest PBPR, and the mean F_ref of the designs within the limit. | S§4.2 rule 6 | AC-1 | UC-002, UC-005 |
| B-4.7 | [F-0025] Each design carries `efpd_beyond_window` (cycle length extrapolated past the model's depletion window) and `efpd_at_cap` (cycle length at the cap); at the cap, EFPD and cost per EFPD are neither values nor bounds. The run file records the window and the cap that `toybwr`'s model gives for the problem (7 or 11 depletion steps at toybwr 2.1.0); summaries and comparisons count and mark such designs. *(rev 3; a new output that rests on F-0002 and the delta only, not on an acceptance criterion)* | Δ9; F-0002 | — | UC-002, UC-004, UC-005 |
| B-4.8 | The history's feasibility count is the number of designs within both limits of S-Table 4 (no PBPR excess up to the target, SDM ≥ SDM_min). *(rev 3)* | Δ10 | AC-1, AC-9 | UC-003 |
| B-4.9 | Warnings are printed once per run and stored in every run file. | S-Table 15 caption | AC-2, AC-9 | UC-003, UC-006 |
| B-4.10 | The verification and performance report compiles S§10.2, the preset match of S§9.1, every valid combination with 10 seeds on each core at default parameters, and the four parameter-set demonstrations of S§10.3 item 4, each table with its parameter set and one model identifier. | S§10.1 to S§10.3 | AC-6, AC-7 | UC-002, UC-005 |
| B-4.11 | A user guide and a programmer's manual (one source-listing appendix per module, with line numbers, cross-referenced by appendix and line range) are written in Pete's voice, with "the developers". The user guide shows the batch-map repair rule 3 with a worked example. | S§2.1 item 8; S§13 item 3; Δ6.1 | AC-7 | all |

## 5. Errors and warnings as the user sees them

Every error below is found before any seed starts, listed together with all others, and ends the tool with exit code 2 (B-3.27). Every warning is printed once and stored in every run file (B-4.9).

| Id | Code | Condition (summary; the spec text governs) | Spec text | AC | UC |
|---|---|---|---|---|---|
| B-5.1 | E1 | `spe` without `cp` | S-Table 14 | AC-2 | UC-002 |
| B-5.2 | E2 | `ref.relax = true` with `cp` | S-Table 14 | AC-2 | UC-003 |
| B-5.3 | E3 | `cp.mutation = gaussian` with `spe` | S-Table 14 | AC-2 | UC-003 |
| B-5.4 | E4 | SPE schedule not usable; [F-0003] also a first stage that opens only an empty `fresh` group | S-Table 14; Δ3.4 item 10 | AC-2 | UC-003 |
| B-5.5 | E5 | `cp.freeze_dmax` set explicitly with `spe` | S-Table 14 | AC-2 | UC-003 |
| B-5.6 | E6 | A parameter of a concept that is off, an unknown parameter, a user's `[fuel.<type>]` for a type not in the data file, or revision 2's descriptor names `u235_wt`, `n_gd` (the message gives the new names) | S-Table 14; Δ3.6 | AC-2 | UC-003 |
| B-5.7 | E7 | A value out of range | S-Table 14 | AC-2 | UC-003 |
| B-5.8 | E8 | A data file `toybwr` cannot load (with `toybwr`'s message), or a default model with no reference pattern or no checkerboard while the checkerboard is on | Δ2.5 | AC-2 | UC-002 |
| B-5.9 | E9 | The output folder holds a foreign seed (a `run_seed<k>.json` with another configuration hash or another model identifier) or an unreadable one; nothing in the folder is removed or changed | Δ7.2; Δ7.1 items 1, 2 | AC-2 | UC-001 |
| B-5.10 | E10 | `ss` with no figure in the appeal | S-Table 14 | AC-2 | UC-003 |
| B-5.11 | E11 | The asymmetric form on a figure with no limit | S-Table 14 | AC-2 | UC-003 |
| B-5.12 | E12 | With `cp`: [F-0003] with two or more fresh types, a fresh type with no descriptor value; a data-file / table conflict; [F-0003] fresh types the kept descriptors cannot tell apart; a descriptor value that is neither a number nor null. With `spe`: a frozen design not in the data file | Δ3.7 | AC-2, AC-4 | UC-004 |
| B-5.13 | E13 | `fuel.fresh_types` names an unknown type, a type twice, or is not `"all"` or a list; the message lists the defined types *(rev 3)* | Δ2.4 | AC-2, AC-5 | UC-004 |
| B-5.14 | E14 | `fuel.fresh_types` is empty *(rev 3)* | Δ2.4 | AC-2, AC-5 | UC-004 |
| B-5.15 | E15 | With `spe`: `spe.frozen_design` is not selected *(rev 3)* | Δ2.4 | AC-2, AC-5 | UC-004 |
| B-5.16 | E16 | `fuel.fresh_types` set, but the installed `toybwr` has no selection *(rev 3)* | Δ2.4 | AC-2, AC-5 | UC-004 |
| B-5.17 | W1 | The combination has no stored results under this model identifier; the stored 2.0.0 results count under another identifier only once the one-seed check has shown every preset bit-identical under it | S-Table 15; Δ2.6; Δ11 item 4 | AC-2 | UC-002, UC-004 |
| B-5.18 | W2 | A figure is in both the fitness and the appeal | S-Table 15 | AC-2 | UC-003 |
| B-5.19 | W3 | Any parameter differs from its preset default, including `fom.pbpr.states = worst`, any heuristic off and a fresh-type selection; the default `spe.frozen_design` does not count | S-Table 15; Δ2.3 item 5; Δ5.1 | AC-2 | UC-003, UC-006 |
| B-5.20 | W4 | Fewer than 5 seeds | S-Table 15 | AC-2 | UC-001 |
| B-5.21 | W5 | `af` named but every figure linear, or the reverse; the run is named by the table | S-Table 15 | AC-2 | UC-003 |
| B-5.22 | — | `compare` refuses configurations with different model identifiers (exit code 2, naming them); it stops with exit code 2 when a stored row's per-type counts do not sum to its fresh count | S§8.2 item 3; Δ8.1 | AC-2, AC-4 | UC-005 |
| B-5.23 | — | An unreadable configuration file, TOML file or run folder ends with exit code 2 and a message that names the file and the reason | S§7.1 | AC-2, AC-9 | UC-003, UC-005 |

## 6. Constraints

| Id | Constraint | Source | AC | UC |
|---|---|---|---|---|
| B-6.1 | Python 3.13 with numpy, scipy, matplotlib and pytest (requirements.txt); no new package. | Brief constraints | brief constraint | all |
| B-6.2 | `toybwr` is used and never changed; the tool stays separate from the model. | Brief constraints; S§2.2 item 1 | brief constraint | all |
| B-6.3 | The variant modules' results at default arguments are unchanged, and the repo's existing tests pass. | S§2.2 item 2 | AC-8 | UC-001 |
| B-6.4 | Every result file records the toy model identifier, and results from different identifiers are never mixed in one folder, one summary or one comparison table. | Brief constraints; S§8.2 | AC-3, AC-6 | UC-005 |
| B-6.5 | The depletion window and the EFPD cap come from `toybwr`'s model of the problem (at toybwr 2.1.0, 7 depletion steps, or 11 on a selection that holds a library type); the tool fixes neither. | Δ2.3 item 6; Δ9; F-0002 | AC-4, AC-5, AC-6 | UC-004 |
| B-6.6 | Long runs run in the cloud and can be resumed (B-3.28). | Brief constraints | AC-6 | UC-001 |
| B-6.7 | SPE on the reference genome stays out of scope (E1). | S§2.2 item 3; S§11 | AC-1 | UC-002 |
| B-6.8 | Every README §4 shortcut of the quick-dev bundle is replaced or kept with a written reason. | Brief AC-9 | AC-9 | — |
| B-6.9 | The work is delivered as one pull request (PR 18). | Brief constraints | brief constraint | — |

## 7. Terms defined

| Term | Meaning |
|---|---|
| Fresh type of the problem | A fuel type the GA may load fresh in this run: the data file's fresh inventory types without a selection, the selected types with one. |
| Selection (fresh-type selection) | The per-problem list of fresh types the user allows (`fuel.fresh_types`). A list given explicitly is always a selection, even `["A", "B"]`. |
| Default model | `ToyBWR(path)` with no selection; it holds the data file's reference pattern. |
| Descriptor | A number that describes a fuel type's design: one of toybwr 2.1.0's three descriptor keys (`enrichment_wt_pct`, `gd2o3_wt_pct`, `n_gd_rods`) or a key named in `[fuel.<type>]`. The CP fresh gene has one value per kept descriptor. |
| Kept / dropped descriptor | A descriptor every fresh type has a value for is kept; one that is null or missing for any of them (or, [F-0003], has one value for all) is dropped. |
| Data-file order | The order of the types in the data file's `fuel_types` section. |
| Snap | The CP decoder's step that turns a gene into a loading: each moved bundle is placed in a location, and each fresh location gets the fresh type nearest to its descriptor values. |
| Snap order | The order in which the CP decoder places the burned bundles of cycle 2 in the snap, taken from their state at the end of cycle 1 (exposures and k-inf); it follows from the CP reference state. |
| Seed states | For resume, each seed in an output folder is one of: **complete** (its JSON file belongs to this run and its text file is there), **foreign** (its JSON file belongs to another configuration hash or model identifier), **unreadable** (its JSON file cannot be read), **partial** (some of its files but no JSON file, or this run's JSON file without its text file) or **absent** (no file). |
| Resume | Repeating the same command into the same folder: complete seeds are skipped, partial ones rerun from scratch, absent ones run; a foreign or unreadable seed stops the tool (E9). |
| Depletion window | The exposure range the toy model depletes a cycle over, up to its last depletion state; the model sets it per problem (7 or 11 steps of 2.5 GWd/t at toybwr 2.1.0). |
| Cap; cap hit | The cap is the longest cycle length the toy model reports, two depletion steps past the end of its window (880.43 EFPD with 7 steps, 1271.74 EFPD with 11). A design at the cap has an EFPD and a cost per EFPD that are neither values nor bounds: its true cycle length is at least the window's end and may be below or above the cap. |
| ARO | All rods out: the control rods fully withdrawn. |
| Model identifier | `toybwr`'s identifier of the model version, the data file and any selection, written in every result. |

## 8. Traceability

### 8.1 Acceptance criteria to behaviours

| AC | Behaviours |
|---|---|
| AC-1 | B-2.1 to B-2.6, B-2.9, B-3.1 to B-3.13, B-3.15 to B-3.17, B-4.1, B-4.3, B-4.4, B-4.6, B-4.8, B-6.7 |
| AC-2 | B-3.27, B-4.9, B-5.1 to B-5.23 |
| AC-3 | B-3.25, B-3.31, B-3.32, B-6.4 |
| AC-4 | B-2.8, B-3.14, B-3.18, B-3.22 to B-3.26, B-4.2 to B-4.5, B-5.12, B-5.22, B-6.5 |
| AC-5 | B-2.7, B-3.11, B-3.14, B-3.17, B-3.19 to B-3.21, B-3.26, B-5.13 to B-5.16, B-6.5 |
| AC-6 | B-2.9, B-3.1, B-3.28, B-3.29, B-3.33, B-3.34, B-4.10, B-6.4 to B-6.6 |
| AC-7 | B-4.10, B-4.11 |
| AC-8 | B-3.25, B-6.3 |
| AC-9 | B-3.13, B-3.30, B-4.8, B-4.9, B-5.23, B-6.8 |
| Brief constraints | B-6.1, B-6.2, B-6.9 |
| No AC | B-4.7: a new output from F-0002 and Δ9, for Pete to confirm or decline at check-in 1 ([F-0025]) |

### 8.2 Use cases to behaviours

Rows whose UC column reads "all" (B-4.11, B-6.1, B-6.2) apply to every use case and are not repeated below; rows that name no use case (B-6.8, B-6.9) are delivery constraints.

| UC | Behaviours |
|---|---|
| UC-001 Run a preset | B-2.1, B-2.3, B-2.9, B-3.8, B-3.25, B-3.28 to B-3.32, B-3.34, B-4.1, B-4.3, B-5.9, B-5.20, B-6.3, B-6.6 |
| UC-002 Run a combination on a larger core | B-2.1, B-2.3, B-2.4, B-3.1, B-3.2, B-3.4 to B-3.6, B-3.11, B-3.16, B-3.27, B-3.33, B-4.6, B-4.7, B-4.10, B-5.1, B-5.8, B-5.17, B-6.7 |
| UC-003 Change parameters and figures of merit | B-2.2, B-2.5, B-2.6, B-3.3, B-3.7, B-3.9, B-3.10, B-3.15, B-3.16, B-3.27, B-4.1, B-4.8, B-4.9, B-5.2 to B-5.7, B-5.10, B-5.11, B-5.18, B-5.19, B-5.21, B-5.23 |
| UC-004 Choose the available fuel types | B-2.7, B-2.8, B-3.11, B-3.14, B-3.17 to B-3.24, B-3.26, B-3.27, B-4.2, B-4.3, B-4.7, B-5.12 to B-5.17, B-6.5 |
| UC-005 Compare runs | B-2.1, B-3.6, B-3.7, B-3.21, B-4.4 to B-4.7, B-4.10, B-5.22, B-5.23, B-6.4 |
| UC-006 Switch off a heuristic | B-3.12, B-3.13, B-4.9, B-5.19 |
