---
id: SPEC-BEH-001
type: spec-behaviour
author_role: architect
milestone: M2
version: 8
status: approved
owner: customer
inputs: [D-0008 (text fixes), SPEC-REV3-DELTA v8, REV-M2-spec v5, F-0111 (reopened), F-0134, decision #18, D-0007 (approval of version 6 on decisions #8 to #18), SPEC-REV3-DELTA v7, BRIEF-001 version 2, UC-001, docs/gatool/spec.md rev 2, SPEC-REV3-DELTA v6, decisions #8 to #17, PLAN-MS-001 v7, D-0005, D-0006, BN-M3.4b, BN-M3.5b, F-0086, NOTE-TOYBWR-220 (05:10Z update; release commit 576c314), F-0050, F-0051, F-0053, F-0054, F-0055, F-0056, F-0062, F-0064, F-0065, F-0066, F-0073, F-0074, F-0076, F-0081, NOTE-TOYBWR-220 (with its 03:41Z update), toybwr 2.2.0 code at 433a6d5 (read only; not released), F-0001, F-0002, F-0003, F-0009, F-0014, F-0015, F-0019, F-0020, F-0023, F-0024, F-0025, F-0026, F-0029, F-0030, F-0038, F-0043, decision #6, decision #7, toybwr 2.1.0 on main (merge b1a28ca; `toybwr/` identical to commit 119ea0c)]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, technical-writer, release-manager]
---
# Behaviour specification

## 1. Overview

1. This is the behaviour layer of `gatool`, the configurable GA tool for the toy BWR. It is an index, not a copy. The approved behaviour text is `docs/gatool/spec.md` revision 2 (cited as **S§n**, for example S§5.2 or S-Table 4) plus the revision 3 delta `01-spec/spec-rev3-delta.md` (cited as **Δn**, for example Δ2.3). Where the two differ, the delta wins: Pete confirmed it (decision #15) and answered its last questions (decisions #16 and #17). Until the Team Lead applies it to the spec, items that rest only on the delta stay marked *(rev 3)*, so that the reader knows which text holds them.
2. Each behaviour has an id **B-x.y**, where x is the section of this file. Each is testable, and each names the acceptance criteria (AC-1 to AC-9, brief BRIEF-001) and use cases (UC-001 to UC-006) it serves. Section 8 gives the two traceability tables.
3. I keep implementation out of this file. The technical layer (`01-spec/technical.md`) says how each behaviour is built and tested.
4. Items that rest on one of Pete's check-in 1 answers name it: **[D8]** to **[D17]** (decisions #8 to #17 of the decision log). No point is open: **[D15]** confirms the delta, with the `[fuel.<type>]` loading override and W7, E17, no cap and the amended AC-4 (brief version 2); **[D16]** says how `specpga` is verified; **[D17]** sets the default CP gene and its even first-generation draw. toybwr 2.2.0's names (`u235_kg_per_m`, `gd2o3_kg_per_m`, `ToyBWR.fuel_loadings`, `L_extrapolated`, `L_extrap_efpd`) are final; its release commit is 576c314 (delta Section 0, item 6).
5. **Version 2.** I changed no behaviour that revision 2 approved. The changes follow the M2 review and the dispatch D-0002: the resume and E9 items use the delta's five seed states (F-0023); the descriptor items cite the delta's single place for those rules (Δ3.3, Δ3.4; F-0024); B-4.7 names F-0002 and Δ9 as its source instead of AC-6 (F-0025); the cap wording follows toybwr 2.1.0 at commit 119ea0c (F-0038); new marked items B-3.34 (F-0014) and the summary times in B-4.3 (F-0015); the use-case index is completed (F-0029); terms are added (F-0030). Every item that rests on the delta stays marked *(rev 3)* until Pete confirms it.
6. **Version 3.** Traceability only; no behaviour and no marked item changed (F-0043, dispatch D-0003). The constraint rows B-6.1, B-6.2 and B-6.9 now read "brief constraint" in the AC column, because no acceptance criterion contains them, and table 8.1 lists them in their own row instead of under AC-4, AC-5, AC-7 and AC-8.
7. **Version 4.** Pete's check-in 1 answers are written in, following delta version 4 (dispatch D-0004). [D8] ties (B-3.24); [D9] resume across a code change (B-3.34); [D10] summary times (B-4.3); [D11, D13] descriptors recorded and never dropped, the assembly loading gene, the presets' old gene, one-type problems and identical loadings (B-2.8, B-2.10, B-3.22 to B-3.26, B-3.35 to B-3.37, B-4.1, B-5.4, B-5.6, B-5.12, B-5.17, new B-5.24 (E17) and B-5.25 (W6)); [D12, D14] extrapolated cycle lengths (B-3.38, B-4.7, B-6.5); the F-0001 identity check on the frozen toybwr version (B-3.32). Items that rest on the delta stay marked *(rev 3)* until Pete confirms it. AC-4 no longer describes the CP gene; the rows that follow decisions #13 and #14 cite AC-4 "as amended" (F-0051), which Pete confirms at check-in 1, part 2.
8. **Version 5.** Following delta version 5 (dispatch D-0005): [F-0055] a `[fuel.<type>]` loading overrides the data file's, with the new warning W7 (B-2.8, B-3.23, B-5.12, new B-5.26); [F-0050] the loading gene's even first-generation draw (B-2.10, B-3.24); [F-0053] the freeze checks and `specpga`'s verification (B-3.31, B-3.32, B-3.37, B-5.17); toybwr 2.2.0's final names and no cap (B-4.7, B-6.5, terms); F-0065 (B-3.17, B-3.26, B-5.25); F-0076: B-3.19 to B-3.26 and B-6.5 are marked *(rev 3)*, since they rest only on the delta.
9. **Version 6.** Following delta version 6 (dispatch D-0006), Pete's part 2 answers are written in, and every [F-n] mark of an open point is replaced by its decision: [D15] the loading override with W7 (B-2.8, B-3.23, B-5.26); [D16] `specpga` verified by the statistical match on the frozen toybwr only, with its stored results counting there only if it passes (B-3.25, B-3.31, B-3.32, B-3.37, B-5.17); [D17] the loading gene as default, with the even first-generation draw stated in full and what generation 0 is (B-2.10, B-3.24, terms). F-0081: on a toybwr before 2.2.0 the extrapolation flag comes from toybwr's own condition, not null (B-4.7). AC-4 is now brief version 2's (traceability).
10. **Version 7. Approved D-0007.** The Team Lead approved version 6 (dispatch D-0007, on decisions #8 to #18); this version has `status: approved`. No behaviour changed. Delta version 7 fixes two sentences (F-0111): the plain sentence on generation 0 (Δ3.4 item 2) and the old gene's bit identity for `specpga` (Δ3.4 item 10, Δ11 item 4 (c)). B-3.24 and B-3.25 already say the same, so their text stays; they now cite delta version 7.
11. **Version 8 (dispatch D-0008).** Text fixes only; no behaviour and no decision changed; `status: approved` stays.
    - B-3.31 says that `specpga` has "no exact check at the freeze", the wording of Δ11 item 4 (c) that it cites; "on any toybwr version" clashed with B-3.25 and with the developers' regression case on toybwr 2.1.0 (F-0111).
    - "Decisions #8 to #18" (notes 10 and 11, inputs): decision #18 is Pete's M3 go-ahead, a planning decision that changes no spec text; delta Section 0, item 1 says so (F-0134).
    - Delta version 8 also limits the old gene's uniform generation-0 draw to the `cpga` preset (Δ3.4 item 2), points `cpga`'s bit-for-bit test to both of its places (Δ3.4 item 10) and adds to Δ9.1 which designs toybwr's measured accuracy covers (F-0105). B-3.24, B-3.25 and B-3.38 already agree with these, so their text stays.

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
| B-2.8 | `[fuel.<type>]` gives, under the data file's names (`enrichment_wt_pct`, `gd2o3_wt_pct`, `n_gd_rods`, `u235_kg_per_m`, `gd2o3_kg_per_m`), descriptor values that the data file lacks, and [D15] assembly loadings for any type of the data file, which are used in place of the data file's (W7 where they differ); any other key is refused (E6); its defaults are A = (4.2, 8) and B = (3.6, 5) for `enrichment_wt_pct` and `n_gd_rods`, with no loadings; revision 2's names `u235_wt` and `n_gd` are refused (E6). *(rev 3)* | Δ3.6; Δ3.3 items 1, 3; S-Table 13 | AC-4 (brief version 2) | UC-004 |
| B-2.9 | `run.seeds` defaults to 10 seeds (0 to 9); `run.workers` sets the number of parallel processes. | S-Table 3 | AC-1, AC-6 | UC-001 |
| B-2.10 | `cp.fresh_gene` takes `loading` (the assembly loading gene) or `enrichment_gd` (revision 2's gene); [D17] its default is `loading` for every `cp` configuration, and the `cpga` and `specpga` presets set `enrichment_gd`. [D13] *(rev 3)* | Δ3.5; Δ3.8; Δ3.4 item 1 | AC-4 (brief version 2) | UC-001, UC-004 |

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
| B-3.14 | The reference genome's fresh-type genes and its "change fresh type" move range over the fresh types of the problem, in data-file order. *(rev 3 wording; unchanged on the default problem, with the same random draws)* | Δ2.3 item 1; Δ3.4 item 12 | AC-4, AC-5 | UC-004 |
| B-3.15 | `ss.top_k_elite` and `ss.top_k_final` act separately; with both at 10 the tool reproduces the SSGA. | S§5.6 | AC-1 | UC-003 |
| B-3.16 | The SPE schedule runs any usable stage list, with either `move` or `fresh` first; the closed move genes are a shared per-seed shuffle or zero (`spe.frozen_move`); debuts use the never-silent mutation (or `random`). | S§5.7; S-Table 10 | AC-1 | UC-002, UC-003 |
| B-3.17 | `spe.frozen_design` defaults to the first pickable fresh type of the problem in data-file order (A on the default problem). *(rev 3)* | Δ5.1; Δ3.4 item 7 | AC-1, AC-5 | UC-004 |

### 3.3 Fuel types, selection, fuel data and the fresh genes *(rev 3)*

| Id | Behaviour | Spec text | AC | UC |
|---|---|---|---|---|
| B-3.18 | No fuel type is named in the tool except as a validated default; a library with three or four types runs every valid combination and reports one count per type. | S§6 (opening); S§8.3 item 4 | AC-4 | UC-004 |
| B-3.19 | With a selection, both genomes load fresh fuel only from the selected types; the burned fuel is the data file's. *(rev 3)* | Δ2.3 item 1 | AC-5 | UC-004 |
| B-3.20 | With a selection, the regions, the CP reference state (cycle 1 and snap order) and the per-core normalizations come from the default model, so they do not depend on the selection. *(rev 3)* | Δ2.3 item 2 | AC-5 | UC-004 |
| B-3.21 | With a selection, each run file records `toybwr`'s identifier with the selection part, and such runs are never compared with runs of another identifier. A list given explicitly is a selection, even `["A", "B"]`: it has a selection part and is not the default problem. *(rev 3)* | Δ2.3 items 3, 4; S§8.2 item 3 | AC-5 | UC-004, UC-005 |
| B-3.22 | [D11, D13] The descriptors are exactly the data file's three descriptor keys (`enrichment_wt_pct`, `gd2o3_wt_pct`, `n_gd_rods`, in that order); no other key of a fuel type's record (such as its cost or k-inf parameters) is a descriptor. For each fresh type of the problem each value comes from the data file where it gives a number, else from `[fuel.<type>]`, else it is shown as missing (not an error); where both give a number they must agree (else E12). No descriptor is ever dropped. `check` prints them with their sources and every run file records them; they set no gene except the presets' old gene (B-3.25). *(rev 3)* | Δ3.3 items 1, 5, 6 | AC-4 | UC-004 |
| B-3.23 | [D13] Each fuel type's assembly loading is its U-235 and Gd2O3 mass per metre of active height (kg/m). Loadings come from the data file (toybwr 2.2.0 data files carry them) or from `[fuel.<type>]`; [D15] where both give a number, the table's value is used, and where the two differ the run warns W7 with both values. With the loading gene every fuel type of the data file needs both loadings (else E12 (a), naming the types), so with a data file of toybwr 2.0.0 or 2.1.0 (also under toybwr 2.2.0) the loading gene runs only when `[fuel.<type>]` gives them for every type, while `ref` and the old gene run without them. `check` prints each fresh type's loadings with their sources (data file or table); every run file records them. *(rev 3)* | Δ3.3 items 2 to 6 | AC-4 (brief version 2) | UC-004 |
| B-3.24 | [D13] With the loading gene, each fresh location has two genes, its U-235 and Gd2O3 loadings; their bounds and scale are the minimum and maximum over every fuel type of the data file, so they are the same under any selection of that file; the snap gives each fresh location the fresh type of the problem with the closest loadings in the scaled space, and the never-silent step moves it to the nearest other fresh type with different values. [D8] In both, ties go to the cheaper type, then the earlier in data-file order, and a tie means exactly equal computed distances. [D17] Where the loading gene is drawn from scratch (generation 0 where the fresh genes are open, and the newcomers of the SPE `random` debut; not the `mutated` debut), each gene takes one of the pickable fresh types of the problem, each equally likely, and its two values start exactly on that type's loadings; the draw uses the same random numbers as revision 2's uniform draw, so every later random number of the run is unchanged, also with one pickable type. In generation 0 the checkerboard and periphery rules apply when they are on, and burned bundles get their exposures from depleting the common reference state, not an assigned burnup. *(rev 3)* | Δ3.4 items 1 to 6, 9, 11 | AC-4 (brief version 2) | UC-004 |
| B-3.25 | [D13] The old gene is exactly revision 2's (`enrichment_wt_pct`, `n_gd_rods`) gene, whatever other descriptors the data file has (A and B gain a `gd2o3_wt_pct` in toybwr 2.2.0), with revision 2's values, bounds and random-number order; so the `cpga` and `specpga` presets give the same numbers as revision 2 on toybwr 2.0.0, 2.1.0 and 2.2.0 wherever the default problem is unchanged (on 2.2.0 `specpga` changes for another reason, B-3.31). *(rev 3)* | Δ3.4 item 10 | AC-3, AC-8 | UC-001 |
| B-3.26 | [D13] With one fresh type of the problem, every fresh location gets that type and the genes are kept. CP genome: the fresh genes are drawn, crossed, written back and recorded, but no mutation changes them (an SPE first stage that opens only `fresh` is E4); the SPE debut still makes its random draws for them, as with more types, and they snap back to the one type; the same holds when every fresh type has the same two gene values. Reference genome: every fresh-type gene is 0, and when the mutation draws the "change fresh type" move it draws again among the other five moves. *(rev 3)* | Δ3.4 items 8, 13 | AC-4, AC-5 | UC-004 |

### 3.4 Running, resuming and verification

| Id | Behaviour | Spec text | AC | UC |
|---|---|---|---|---|
| B-3.27 | The tool validates the whole resolved configuration before any seed starts, lists every error and warning at once, and stops with exit code 2 on any error. `check` validates alone and prints the resolved configuration. | S§7.1 | AC-2 | UC-002, UC-003, UC-004 |
| B-3.28 | Repeating a run into the same folder gives each seed in it one of five states (complete, foreign, unreadable, partial, absent; Section 7). It skips every complete seed (one printed line each), runs every partial seed again from scratch (including a seed whose JSON file belongs to this run but whose text file is missing), and runs the absent seeds; the files then equal an unbroken run's, except the run-time fields and the git commit. *(rev 3)* | Δ7.1 items 1, 3 to 5, 9 | AC-6 | UC-001 |
| B-3.29 | Seeds may be added to a folder that holds the same configuration; the summary is rewritten over every complete seed in it. | Δ7.1 items 6, 7; S§8.2 item 2 | AC-6 | UC-001 |
| B-3.30 | An error inside one seed's process is written to that seed's error file, the other seeds finish, the summary covers the complete seeds, and the tool ends with exit code 1 naming the failed seeds; the next run of the same command reruns them. *(rev 3)* | Δ11 item 2 | AC-9 | UC-001 |
| B-3.31 | The presets match the stored 240-core results: Welch \|t\| < 2.1 on F_ref, EFPD, cost, PBPR and SDM of the reported designs, and the mean best F_ref at generations 10, 25, 50 and 75 within two standard errors of the stored mean. A failed figure is rerun with 10 more seeds before it counts as a mismatch. On the frozen toybwr version this holds for `reference`, `cpga`, `afga` and `ssga`. [D16] `specpga` is verified by this match alone, on the frozen version, as a pass or a fail: its seeds 0 to 9 against its 10 stored runs, with no exact check at the freeze; the result is reported with the number of reported designs whose cycle length is extrapolated, a failure is reported as the effect of toybwr's change, and it does not stop the freeze. *(rev 3 for `specpga`)* | S§9.1; Δ11 item 4 (c) | AC-3 | UC-001 |
| B-3.32 | The match crosses model identifiers only after the checks of the freeze: the frozen toybwr (2.2.0 or later) gives evaluation results bit-identical to toybwr 2.1.0 for every loading below the old cap that `cpga` seed 0 and `specpga` seed 0 evaluated on 2.1.0; seed 0 of `reference`, `cpga`, `afga` and `ssga` has no evaluation that reaches toybwr 2.1.0's old cap; and seed 0 of those four presets (`cpga` on the old gene) gives bit-identical results on toybwr 2.0.0 (the stored results' version) and on the frozen version, the extrapolation flag included. [D16] `specpga` has no such identity check (B-3.31). *(rev 3 for the frozen version and the old gene)* | Δ11 item 4; F-0001; F-0053; F-0062 | AC-3 | UC-001 |
| B-3.33 | On the 560- and 764-bundle cores, every valid combination gives loadings that meet the decoder rules in every equilibrium cycle, settled cycles, and a best F_ref above the core's reference pattern through the same fitness. | S§9.2 | AC-6 | UC-002 |
| B-3.34 | [D9] A resume after the code changed is neither refused nor warned about; each run file records the `gatool` version and git commit that made it. *(rev 3)* | Δ7.1 item 8; S§8.2 item 1 | AC-6 | UC-001 |
| B-3.35 | [D13] With `cp`, when two or more fresh types of the problem have exactly the same two gene values, the run goes on and warns (W6), naming each type the snap can never pick and the type picked in its place. *(rev 3)* | Δ3.4 item 7; Δ3.7 W6 | AC-2, AC-4 (brief version 2) | UC-004 |
| B-3.36 | [D13] Any configuration with `cp` may use the old gene, but only without a fresh-type selection (else E17); with it, each fresh type of the problem needs `enrichment_wt_pct` and `n_gd_rods` (else E12 (a)). *(rev 3)* | Δ3.4 item 10; Δ3.7 E17 | AC-3, AC-4 (brief version 2) | UC-001, UC-004 |
| B-3.37 | [D17] A `cp` configuration with the loading gene has no stored results (W1); the stored `cp` and `cp+spe` results count only for the `cpga` and `specpga` presets on the old gene. [D16] On the frozen toybwr version the stored `specpga` results count only if `specpga` passes its statistical match there at the freeze (B-3.31); otherwise `specpga` on the frozen version warns W1. *(rev 3)* | Δ3.8; Δ11 item 4 (c) | AC-2, AC-3 | UC-001, UC-002 |
| B-3.38 | [D12, D14] The figures of merit use the cycle length the toy model gives, unchanged, including a cycle length that toybwr 2.2.0 extrapolates linearly past the depletion window; the tool adds no limit or correction. Only `eoc`, F_ref, `cost_per_efpd` and the reported EFPD and cost per 100 EFPD use the cycle length; no figure uses the toy model's shortfall. *(rev 3)* | Δ9.1; Δ9.2 | D14; AC-4 (brief version 2) | UC-002, UC-005 |

## 4. Outputs

| Id | Behaviour | Spec text | AC | UC |
|---|---|---|---|---|
| B-4.1 | Each seed writes `run_seed<k>.json` and `.txt` with everything S§8.2 item 1 lists: resolved configuration, hash, model identifier, core, gatool version, git commit, warnings, reported and fittest design, hall of fame and per-generation history. The resolved configuration holds the fuel data of each fresh type (descriptors and loadings with their sources) and, with `cp`, the gene in use with its names and bounds; each genome's fresh part is recorded under the gene's two names. *(rev 3 for the fuel-data record)* | S§8.2 item 1; Δ3.3 item 6; Δ3.4 item 11 | AC-1 | UC-001, UC-003 |
| B-4.2 | Each design in a run file carries `n_fresh_by_type`: one count per fresh type of the problem, in data-file order, zeros included, summing to the fresh count. *(rev 3)* | Δ8.1 | AC-4 | UC-004 |
| B-4.3 | Each configuration writes `summary.json` and `.txt` with the mean and standard deviation over seeds of every run-file quantity, one count statistic per fresh type, the count of designs over the PBPR limit, and [D10] the wall time of the last command (labelled so) and the total compute time (the sum of the seeds' run times). | S§8.2 item 2; Δ8.1; Δ7.1 item 7 | AC-1, AC-4 | UC-001, UC-004 |
| B-4.4 | `compare` writes a table in the form of `results/specpga/comparison/comparison.txt`: F_ref, EFPD, cost, PBPR, SDM, one column per fresh type, cost per 100 EFPD, the thermal-limit block, Welch t against the first configuration, and the mean best F_ref by generation; plus a fitness-versus-generation figure when matplotlib is installed. | S§8.2 item 3; Δ8.1 | AC-1, AC-4 | UC-005 |
| B-4.5 | `compare` reads gatool runs and stored module runs, pools folders given as one argument, takes stored per-type counts from `n_fresh_by_type` or from `n_<Name>` keys that sum to `n_fresh`, and marks configurations with W3. *(rev 3 for the stored-count rule)* | S§8.2 item 3; Δ8.1 | AC-4 | UC-005 |
| B-4.6 | Every summary and comparison reports how many reported designs exceed the PBPR limit in any state up to the target, the largest PBPR, and the mean F_ref of the designs within the limit. | S§4.2 rule 6 | AC-1 | UC-002, UC-005 |
| B-4.7 | [D12, D14] Each design carries `efpd_extrapolated`, true when the toy model extrapolated its cycle length past the depletion window: it is toybwr's own per-design flag `L_extrapolated` (toybwr 2.2.0 and later); on a toybwr before 2.2.0, which gives none, it is true when the hot all-rods-out k-eff at the last depletion state is at or above the critical target, the condition under which every toybwr version extrapolates, so every version gives the flag. The run file records the end of the window in EFPD that the model gives for the problem; toybwr 2.2.0 has no cap, so none is recorded. Summaries and comparisons count and mark extrapolated designs. *(rev 3)* | Δ9.3; Δ9.4; F-0002; F-0081 | AC-4 (brief version 2); D14 | UC-002, UC-004, UC-005 |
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
| B-5.4 | E4 | SPE schedule not usable; also a first stage that opens only `fresh` when the fresh genes cannot change the loading (one fresh type, or all with the same gene values) | S-Table 14; Δ3.4 item 8 | AC-2 | UC-003 |
| B-5.5 | E5 | `cp.freeze_dmax` set explicitly with `spe` | S-Table 14 | AC-2 | UC-003 |
| B-5.6 | E6 | A parameter of a concept that is off, an unknown parameter, a user's `[fuel.<type>]` for a type not in the data file, a `[fuel.<type>]` key that is not one of the five fuel-data names, or revision 2's descriptor names `u235_wt`, `n_gd` (the message gives the new names) | S-Table 14; Δ3.6 | AC-2 | UC-003 |
| B-5.7 | E7 | A value out of range | S-Table 14 | AC-2 | UC-003 |
| B-5.8 | E8 | A data file `toybwr` cannot load (with `toybwr`'s message), or a default model with no reference pattern or no checkerboard while the checkerboard is on | Δ2.5 | AC-2 | UC-002 |
| B-5.9 | E9 | The output folder holds a foreign seed (a `run_seed<k>.json` with another configuration hash or another model identifier) or an unreadable one; nothing in the folder is removed or changed | Δ7.2; Δ7.1 items 1, 2 | AC-2 | UC-001 |
| B-5.10 | E10 | `ss` with no figure in the appeal | S-Table 14 | AC-2 | UC-003 |
| B-5.11 | E11 | The asymmetric form on a figure with no limit | S-Table 14 | AC-2 | UC-003 |
| B-5.12 | E12 | (a) With `cp`, a value the gene in use needs is missing (loading gene: a fuel type of the data file without both loadings; old gene: a fresh type without `enrichment_wt_pct` or `n_gd_rods`); (b) a descriptor that differs between the data file and the table (a loading that differs is W7, B-5.26); (d) with `spe`, a frozen design not in the data file; (e) a descriptor or loading that is neither a number nor null, or a negative loading. Identical gene values no longer stop the run (W6) | Δ3.7 | AC-2, AC-4 | UC-004 |
| B-5.13 | E13 | `fuel.fresh_types` names an unknown type, a type twice, or is not `"all"` or a list; the message lists the defined types *(rev 3)* | Δ2.4 | AC-2, AC-5 | UC-004 |
| B-5.14 | E14 | `fuel.fresh_types` is empty *(rev 3)* | Δ2.4 | AC-2, AC-5 | UC-004 |
| B-5.15 | E15 | With `spe`: `spe.frozen_design` is not selected *(rev 3)* | Δ2.4 | AC-2, AC-5 | UC-004 |
| B-5.16 | E16 | `fuel.fresh_types` set, but the installed `toybwr` has no selection *(rev 3)* | Δ2.4 | AC-2, AC-5 | UC-004 |
| B-5.17 | W1 | The combination has no stored results under this model identifier, or [D17] it uses `cp` with the loading gene; the stored 2.0.0 results of a preset count under another identifier only once the freeze checks have shown that preset bit-identical under it (on toybwr 2.2.0 or later); [D16] `specpga`'s count on the frozen version only if it passes its statistical match there at the freeze | S-Table 15; Δ2.6; Δ3.8; Δ11 item 4 | AC-2 | UC-002, UC-004 |
| B-5.18 | W2 | A figure is in both the fitness and the appeal | S-Table 15 | AC-2 | UC-003 |
| B-5.19 | W3 | Any parameter differs from its preset default, including `fom.pbpr.states = worst`, any heuristic off and a fresh-type selection; the default `spe.frozen_design` does not count | S-Table 15; Δ2.3 item 5; Δ5.1 | AC-2 | UC-003, UC-006 |
| B-5.20 | W4 | Fewer than 5 seeds | S-Table 15 | AC-2 | UC-001 |
| B-5.21 | W5 | `af` named but every figure linear, or the reverse; the run is named by the table | S-Table 15 | AC-2 | UC-003 |
| B-5.22 | — | `compare` refuses configurations with different model identifiers (exit code 2, naming them); it stops with exit code 2 when a stored row's per-type counts do not sum to its fresh count | S§8.2 item 3; Δ8.1 | AC-2, AC-4 | UC-005 |
| B-5.23 | — | An unreadable configuration file, TOML file or run folder ends with exit code 2 and a message that names the file and the reason | S§7.1 | AC-2, AC-9 | UC-003, UC-005 |
| B-5.24 | E17 | `cp.fresh_gene = "enrichment_gd"` (the old gene) with `fuel.fresh_types` set *(rev 3)* | Δ3.7 | AC-2, AC-3 | UC-004 |
| B-5.25 | W6 | With `cp`, two or more fresh types of the problem have the same two gene values; the warning names each type that can never be picked and the type picked instead, and, with `spe`, a named `spe.frozen_design` that is one of them *(rev 3)* | Δ3.7; Δ3.4 item 7; Δ5.1 | AC-2, AC-4 (brief version 2) | UC-004 |
| B-5.26 | W7 | [D15] A `[fuel.<type>]` loading differs from the data file's loading for the same type; the warning names the type, the loading and both values, and says the table's value is used *(rev 3)* | Δ3.7; Δ3.3 item 3 | AC-2, AC-4 (brief version 2) | UC-004 |

## 6. Constraints

| Id | Constraint | Source | AC | UC |
|---|---|---|---|---|
| B-6.1 | Python 3.13 with numpy, scipy, matplotlib and pytest (requirements.txt); no new package. | Brief constraints | brief constraint | all |
| B-6.2 | `toybwr` is used and never changed; the tool stays separate from the model. | Brief constraints; S§2.2 item 1 | brief constraint | all |
| B-6.3 | The variant modules' results at default arguments are unchanged, and the repo's existing tests pass. | S§2.2 item 2 | AC-8 | UC-001 |
| B-6.4 | Every result file records the toy model identifier, and results from different identifiers are never mixed in one folder, one summary or one comparison table. | Brief constraints; S§8.2 | AC-3, AC-6 | UC-005 |
| B-6.5 | The depletion window comes from `toybwr`'s model of the problem (7 depletion steps, or 11 on a selection that holds a library type), and the tool fixes no window and no limit on the extrapolated cycle length (toybwr 2.2.0 has none). *(rev 3)* | Δ2.3 item 6; Δ9.3; F-0002 | AC-4, AC-5, AC-6 | UC-004 |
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
| Descriptor | A number that describes a fuel type's design: one of the data file's three descriptor keys (`enrichment_wt_pct`, `gd2o3_wt_pct`, `n_gd_rods`). Descriptors are read and recorded, never dropped, and set no gene except the presets' old gene. |
| Assembly loading | The mass of U-235, and the mass of Gd2O3, in one fuel assembly per metre of its active height (kg/m). |
| Loading gene | The CP genome's fresh gene: two numbers per fresh location, the assembly U-235 and Gd2O3 loadings, scaled over every fuel type of the data file. |
| Old gene | Revision 2's CP fresh gene, (`enrichment_wt_pct`, `n_gd_rods`), kept for the `cpga` and `specpga` presets on problems without a selection. |
| Library-wide scale | The loading gene's bounds and scale, the minimum and maximum of each loading over every fuel type of the data file, never over the selection. |
| Data-file order | The order of the types in the data file's `fuel_types` section. |
| Snap | The CP decoder's step that turns a gene into a loading: each moved bundle is placed in a location, and each fresh location gets the fresh type of the problem nearest to its two gene values (with the loading gene, the type with the closest loadings). |
| Snap order | The order in which the CP decoder places the burned bundles of cycle 2 in the snap, taken from their state at the end of cycle 1 (exposures and k-inf); it follows from the CP reference state. |
| Seed states | For resume, each seed in an output folder is one of: **complete** (its JSON file belongs to this run and its text file is there), **foreign** (its JSON file belongs to another configuration hash or model identifier), **unreadable** (its JSON file cannot be read), **partial** (some of its files but no JSON file, or this run's JSON file without its text file) or **absent** (no file). |
| Resume | Repeating the same command into the same folder: complete seeds are skipped, partial ones rerun from scratch, absent ones run; a foreign or unreadable seed stops the tool (E9). |
| Depletion window | The exposure range the toy model depletes a cycle over, up to its last depletion state; the model sets it per problem (7 or 11 steps of 2.5 GWd/t at toybwr 2.1.0). |
| Extrapolated cycle length | A cycle length the toy model estimates past the end of its depletion window, because the core is still supercritical at the last depletion state; toybwr 2.2.0 extrapolates linearly, with no upper limit. It is an estimate, not a depletion result, and it tends to be too long the further it reaches. |
| Linear-reactivity assumption | The assumption that core reactivity falls linearly with exposure near the end of a cycle, so the cycle length past the last computed state can be estimated from a slope. |
| Old cap | toybwr 2.1.0's upper limit on the extrapolated cycle length, two depletion steps past the end of its window (880.43 EFPD with 7 steps, 1271.74 EFPD with 11). toybwr 2.2.0 has none. A cycle length below the old cap is the same in 2.1.0 and 2.2.0; one at it changes. |
| Pickable fresh type | A fresh type of the problem that the snap can load: not one whose two gene values equal those of a type the tie rule prefers. |
| Even first-generation draw | [D17] Where the loading gene is drawn from scratch, the tool draws a fresh type, each pickable one equally likely, and starts the two genes on that type's loadings, using the same random numbers as revision 2's uniform draw. |
| Generation 0 | The first generation of a run: random designs, made under the same heuristic rules as later generations, before any selection, crossover or mutation. |
| ARO | All rods out: the control rods fully withdrawn. |
| Model identifier | `toybwr`'s identifier of the model version, the data file and any selection, written in every result. |

## 8. Traceability

### 8.1 Acceptance criteria to behaviours

| AC | Behaviours |
|---|---|
| AC-1 | B-2.1 to B-2.6, B-2.9, B-3.1 to B-3.13, B-3.15 to B-3.17, B-4.1, B-4.3, B-4.4, B-4.6, B-4.8, B-6.7 |
| AC-2 | B-3.27, B-3.35, B-3.37, B-4.9, B-5.1 to B-5.26 |
| AC-3 | B-3.25, B-3.31, B-3.32, B-3.36, B-3.37, B-5.24, B-6.4 |
| AC-4 (brief version 2: the wording amended by F-0051 and confirmed by Pete, decision #15) | B-2.8, B-2.10, B-3.14, B-3.18, B-3.22 to B-3.24, B-3.26, B-3.35, B-3.36, B-3.38, B-4.2 to B-4.5, B-4.7, B-5.12, B-5.22, B-5.25, B-5.26, B-6.5 |
| AC-5 | B-2.7, B-3.11, B-3.14, B-3.17, B-3.19 to B-3.21, B-3.26, B-5.13 to B-5.16, B-6.5 |
| AC-6 | B-2.9, B-3.1, B-3.28, B-3.29, B-3.33, B-3.34, B-4.10, B-6.4 to B-6.6 |
| AC-7 | B-4.10, B-4.11 |
| AC-8 | B-3.25, B-6.3 |
| AC-9 | B-3.13, B-3.30, B-4.8, B-4.9, B-5.23, B-6.8 |
| Brief constraints | B-6.1, B-6.2, B-6.9 |
| Decisions also | B-3.38 and B-4.7 rest on Pete's decisions #12 and #14 (extrapolation used, extrapolated cycle lengths flagged), from F-0002 and Δ9; AC-4 (brief version 2) covers the flags and counts. B-3.31, B-3.32 and B-3.37 follow decision #16 for `specpga`, and B-2.10 and B-3.24 decision #17 for the default gene |

### 8.2 Use cases to behaviours

Rows whose UC column reads "all" (B-4.11, B-6.1, B-6.2) apply to every use case and are not repeated below; rows that name no use case (B-6.8, B-6.9) are delivery constraints.

| UC | Behaviours |
|---|---|
| UC-001 Run a preset | B-2.1, B-2.3, B-2.9, B-2.10, B-3.8, B-3.25, B-3.28 to B-3.32, B-3.34, B-3.36, B-3.37, B-4.1, B-4.3, B-5.9, B-5.20, B-6.3, B-6.6 |
| UC-002 Run a combination on a larger core | B-2.1, B-2.3, B-2.4, B-3.1, B-3.2, B-3.4 to B-3.6, B-3.11, B-3.16, B-3.27, B-3.33, B-3.37, B-3.38, B-4.6, B-4.7, B-4.10, B-5.1, B-5.8, B-5.17, B-6.7 |
| UC-003 Change parameters and figures of merit | B-2.2, B-2.5, B-2.6, B-3.3, B-3.7, B-3.9, B-3.10, B-3.15, B-3.16, B-3.27, B-4.1, B-4.8, B-4.9, B-5.2 to B-5.7, B-5.10, B-5.11, B-5.18, B-5.19, B-5.21, B-5.23 |
| UC-004 Choose the available fuel types | B-2.7, B-2.8, B-2.10, B-3.11, B-3.14, B-3.17 to B-3.24, B-3.26, B-3.27, B-3.35, B-3.36, B-4.2, B-4.3, B-4.7, B-5.12 to B-5.17, B-5.24 to B-5.26, B-6.5 |
| UC-005 Compare runs | B-2.1, B-3.6, B-3.7, B-3.21, B-3.38, B-4.4 to B-4.7, B-4.10, B-5.22, B-5.23, B-6.4 |
| UC-006 Switch off a heuristic | B-3.12, B-3.13, B-4.9, B-5.19 |
