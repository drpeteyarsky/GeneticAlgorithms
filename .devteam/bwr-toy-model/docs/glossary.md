---
id: DOCS-GLOSSARY
type: glossary
author_role: writer
milestone: MC-02
version: 14
status: draft
owner: team
inputs: ["D-0055 (T-MC02-6b): F-0869", "D-0050 (T-MC02-6)", "D-0051", "D-0052", "D-0053", "SPEC-BEH-001 (v5.9)", "SPEC-COMP assembly-loadings (v1.1)", "SPEC-COMP cycle-extrapolation (v1.1: For the Writer, 11)", "CALC-020 (results)", "CALC-021 (results)", "research/literature-addendum-03.md", "SPEC-COMP-MC01-FUELLIB (v1.4: 3.4.1, 9.1)", "D-0046 (T-MC01-6e)", "DOCS-FRAG-MC01-LIB (v1.3: Terms for the glossary, Tails assay)", "D-0044 (T-MC01-6d)", "DOCS-FRAG-MC01-LIB (v1.2: Terms for the glossary)", "D-0043 (T-MC01-6c)", "SPEC-COMP-MC01-FUELLIB (v1.2: 2, 10)", "D-0042 (T-MC01-6a: glossary entries for 2.1.0)", "CALC-014 (v2)", "CALC-012 (v5)", "SPEC-COMP-M4.13-CELLS (v1: 14)", "SPEC-COMP-M4.14-PROGMAN (v1: 6)", "D-0035 (T-M4.8b-7: control cells, bladed cell)", "log/decisions.md (rows 18 to 20)", "build/prototypes/cells/NOTE-T-M4.13-3.md", "D-0032 (F-0362 items a1 and b; F-0360 item 3)", "D-0029 (Writer task item 2: Reproducibility limit, Batch dependence)", "D-0028 (Writer task item 1: F-0339)", "findings/F-0339 (Team Lead ruling)", "findings/F-0335 (Team Lead ruling: lock messages name the `_2.0.0` baseline, not B0)", "build/notes/F-0335.md (NOTE-F-0335 v1: message texts)", "SPEC-COMP-M4.8-DOCS (v1.1: section 2)", "docs/bwr-toy/user-guide/bwr-toy-user-guide.md (v3: section 9, Appendix G)", "D-0024 (Writer task items 1 and 3: F-0307 item 3; T-M4.8-7)", "CALC-014 (v1, Step 9)", "findings/F-0307 (item 3)", "docs/bwr-toy/manual/bwr-toy-manual.md (Appendix I, workspace copy of D-0023)", "D-0022 (Writer task item 3: glossary curation)", "SPEC-BEH-001 (v5 draft: 1.3)", "SPEC-TECH-001 (v7.6: 9.5, 13)", "SPEC-COMP-M4.8-DOCS (v1: 9)", "DOCS-FRAG-M4.1-health-check (v5)", "DOCS-FRAG-M4.2-coarse-mesh-error (v2)", "DOCS-FRAG-M4.3-errors (v3)", "DOCS-FRAG-M4.4-version (v2)", "DOCS-FRAG-M4.7-provenance-and-rationale (v5)", "DOCS-FRAG-M4.8-batch-dependence (v3)", "DOCS-FRAG-M4.10-package (v4)", "DOCS-FRAG-M4.5-hot-worth (v1)", F-0291]
visible_to: [team-lead, liaison, architect, planner, engineer, test-engineer, qa-reviewer, writer, researcher, beta-tester, release-manager]
---

# Glossary

Terms marked **(GA code)** concern only the GA code's way in to the model.  They appear in the user guide's glossary appendix and are left out of the manual's, so that the manual stays independent of any one optimizer.

| Term | Definition (plain language) | Example |
|---|---|---|
| Active fuel height (active height) | The length of a fuel rod that holds fuel, without the end plugs and the plenum. It is the length over which the assembly loadings are given per meter. | 3.81 m, `loading_basis.active_height_m`. |
| Adapter (`ssga.bwr_toy`) (GA code) | The GA-side module through which GA code reaches the model. It holds no model code of its own: it hands GA code the model's objects under their old names, and it holds the GA glue. | `ssga.bwr_toy.ToyBWR is toybwr.ToyBWR` gives `True`. |
| Albedo (α) | The fraction of neutrons leaving the core at its edge that are sent back in. 1 is a perfect mirror; 0 sends nothing back. | The model uses 0.85. |
| All-rods-out (ARO) | The state of the core with every control blade withdrawn. | The hot ARO k-eff decides the cycle length. |
| Assembly loading | The mass of U-235, or of Gd2O3, in one fuel assembly per meter of active fuel height, in kg/m. Data keys `u235_kg_per_m` and `gd2o3_kg_per_m` of each fuel type; `m.fuel_loadings()` returns them. The model does not use them in any calculation. | Type A: 1.984252 kg/m U-235 and 0.245299 kg/m Gd2O3. |
| B0 | The baseline of the original model, before version 2.0.0, stored as the `_v0` baseline files. Version 2.0.0 does not compare its results with it, but its tests check that the files stay as released; their names and descriptions still say B0. | `test_b0_kept_unchanged` |
| Baseline (`_2.2.0`, `_2.0.0`) | The regression baseline of a model version: the stored outputs that the model's own lock tests compare with. Version 2.2.0 compares with `_2.2.0`. `_2.0.0`, the baseline of version 2.0.0, is kept unchanged as its record. The messages name the baseline by its tag. | `c240_base/keff: not bit-identical to the baseline _2.2.0` |
| Batch dependence (batch effect) | A loading's results changing slightly with the other loadings evaluated in the same call. It is judged against the same limits as the reproducibility limits, but it is a different check: it compares a loading's results in different batches, not a result with the released baseline. | Up to about 1 × 10⁻³ on relative powers on the 764-assembly core (see "Known limits"). |
| Batch of one | A single loading passed as a one-dimensional array and treated as a batch with one row. Results keep the batch axis. | `m.decode(keys[0])` gives shape (1, 60). |
| Batch (P) | The loadings you pass to the model in one call. P is the number of loadings in a batch, 1 or more. | P = 1 for an optimizer that scores one loading at a time. |
| Before/after report | The comparison of old and new model outputs that the customer receives for each approved change that moves numbers. | |
| Beginning of cycle (BOC) | The first depletion state of a cycle, before any fuel is burned in that cycle. | State 0 of `rpf_states`. |
| Bit-identical | The same data type, shape and raw bytes. No tolerance is allowed. | The model's own lock tests check each stored output for this. |
| Blade worth (hot, cold) | How much a fully inserted control blade lowers the k-inf of the assemblies next to it, as a Δk on k-inf. "Hot" is at operating conditions (about 45% void); "cold" is at shutdown. | Hot 0.22; cold 0.16. |
| Bladed cell | A control cell that has a control blade. Only the nodes of bladed cells are ever rodded, and only a bladed cell can be the stuck rod. | `m.cell_bladed` |
| BLAS thread | A worker thread of the linear-algebra library that numpy and scipy use. With more than one thread, the order of additions can change, and so can the last bits of a result. | The model's own tests pin one BLAS thread. |
| Burnout exposure (`E_bo`) | The exposure at which the gadolinia in the gadolinia rods is essentially used up, so that the bundle's k-inf reaches its peak. | 2.4 GWd/t per wt% Gd2O3 in the library: 9.6 GWd/t for `E45G4`. |
| Calculation notebook | A rerunnable record of a calculation, from which the same numbers can be obtained again. The developers' notebooks are team records and are not shipped with the code; Appendix G.5 of the manual lists the ones the manual rests on. | The developers' notebook that reproduces the hot blade worth of 0.22. |
| Candidate | One bundle of the inventory that the model can load into the core. | The 240-assembly core has 78 candidates for 60 positions. |
| Chebyshev acceleration | A way of combining successive power-iteration results so that the solve converges in far fewer steps. It needs an upper bound on the dominance ratio. | |
| CMFD (in this project) | Short for coarse-mesh finite difference. Here it means only the model's plain coarse-mesh finite-difference diffusion solve. It is not the CMFD acceleration method of Smith (1983). | |
| Coarse-mesh error | The difference between the model's answer with one node per assembly and the exact answer to the same diffusion equation. | About 81 pcm in k-eff on a two-zone test core; +57 to +84 pcm on the released cores' reference loadings. |
| Coarse-mesh finite-difference diffusion solve | The model's way of finding k-eff and the power shape: one node per assembly, one energy group, two dimensions, neighbors coupled by a plain finite-difference term, no nodal correction. | |
| Constraint violation (cv) | The sum of the two normalized violations, of the bundle power limit and of the shutdown margin limit. 0 means both limits are met. | The result key `cv`. |
| Context (of a message) | The first part of an error message, before the colon: the data file and key, or the function and argument, where the problem is. | `ToyBWR.decode(keys) [bwr_toy_data.json]` |
| Control cell | The group of four assemblies around one cross-shaped control blade. The blades are centered on the core, so in the quarter core the center cell holds one node, a cell on a symmetry plane two, and an interior cell four. Near the core edge, a cell with fewer than four assemblies in the full core has no blade. In the model, each assembly of a rodded control cell takes the full blade worth. | 22 cells in the base core's quarter, 17 with a blade. |
| CPR, MCPR, OLMCPR, SLMCPR | Critical power ratio (critical power over actual power); its minimum over the core; the operating limit on that minimum; the safety limit. | OLMCPR about 1.44 for GE-14-class fuel. |
| Critical power | The bundle power at which boiling transition begins on the fuel rods, for the bundle's flow and conditions. | |
| Data file | A JSON file that holds every number that describes one core (240, 560 or 764 assemblies). | `toybwr/data/bwr_toy_data.json` |
| Data hash | A fingerprint (SHA-256) of a data file's numbers and settings, leaving out its `about` text. Any change of a value gives a different hash. | The 12 characters after `+data.` in a version identifier. |
| Default problem | The model built with no choice of fresh types: the data file's own inventory, with the fresh types A and B. Its identifier has no selection part. | `ToyBWR()` |
| Depletion window | The number of depletion steps that one evaluation follows, each 2.5 GWd/t of core-average exposure. It is the data file's `cycle.n_steps`, 7 in the shipped files, except on a problem whose choice of fresh types holds a library type, where it is 11. A cycle that has not ended at the last state of the window has its cycle length extrapolated past it. | `m.n_steps`; the last state is at 684.78 EFPD with 7 steps and 1076.09 EFPD with 11. |
| Descriptors | The three numeric keys of a fuel-type record that say what the fuel type is made of: `enrichment_wt_pct`, `gd2o3_wt_pct` and `n_gd_rods`. The model uses them only to check the assembly loadings. | E45G4: 4.5, 4, 12. |
| Diagnostic keys | The two result keys that say whether each loading's solves and rod searches converged. | `n_solve_unconverged`, `search_converged` |
| Differential rod worth | The reactivity a control rod removes per unit length of insertion at a given position. | |
| Diffusion area (L²) | D divided by Σa in one-group theory. It measures how far a neutron spreads before it is absorbed; larger means more leakage. | Hot: 1.3 / 0.013 = 100 cm². |
| Docketed vendor licensing document | A report a fuel or reactor vendor files with the NRC for a licensing action. A primary source for design data, but not peer reviewed and not an NRC endorsement of each value. | R47, R48, R49 |
| Dominance ratio | A number between 0 and 1 that measures how quickly the flux iteration of a solve settles. The closer it is to 1, the more iterations the solve needs. | Up to about 0.999 on some rodded loadings of the 764-assembly core. |
| EFPD | Effective full-power days: the length of a cycle counted as days at full power. | The target cycle length is 620 EFPD. |
| Eigenvalue solve | One calculation of k-eff and the flux shape for a loading at one depletion state. One evaluation makes many of them. | |
| Enrichment (wt% U-235) | The weight percent of the fissile isotope U-235 in the uranium of a fuel type. Data key `enrichment_wt_pct`. | 4.2 for type A; 4.2 to 4.9 for the library. |
| Evaluation-time check | A check that runs each time you call a checked function. | The shape check of `decode`. |
| Evidence grade | How strong the evidence for a model input is: Strong (several independent sources agree), Moderate (one good source) or Weak (indirect or dated sources, or none). | The boundary albedo: Weak. |
| Exception | Python's way of stopping a call with an error. Each exception has a class (its kind) and a message. | `ToyBWRInputError` |
| Extrapolated cycle length | A cycle length found past the last state of the depletion window, because k-eff there is still at or above the target. It is a straight-line estimate that overestimates the cycle length, more the further it reaches. Result keys `L_extrapolated` (whether) and `L_extrap_efpd` (how far past the last state, in EFPD). | The 560-assembly reference loading: 1081.68 EFPD, 396.90 EFPD past the last state. |
| Feasible | A loading with a constraint violation (`cv`) of 0: it meets both the bundle power limit and the shutdown margin limit. | |
| Final version | The one model version released to users, on the numbers of the last internal step. | 2.0.0 |
| Fine-mesh answer | The result of the same diffusion problem solved with each assembly split into many small nodes, used as the accurate reference when measuring the error of one node per assembly. | 8 × 8 sub-nodes per assembly, extrapolated. |
| Fresh-type choice (`fresh_types`) | The fuel types that a user allows to be loaded fresh on one problem, given when the model is built: `None` (the default problem), `"all"` or a list of names. Also called the fresh-type selection. | `ToyBWR(fresh_types=["E45G4"])`; `--fresh-types E45G4,E46G4` |
| Fuel-type library | The 40 fuel types, 4.2 to 4.9 wt% U-235, without gadolinia or with 2, 4, 6 or 8 wt% Gd2O3 in each of 12 gadolinia rods, that each data file defines besides A and B and marks `"library": true`. | `E42G0` to `E49G8` (manual Appendix J). |
| GA glue (GA code) | The parts that exist only to serve the GA harness: the shared model `model()`, the ready-made problems BWR-cost and BWR-margin, and `register`. They stay with the GA code. | |
| Gadolinia rod (Gd rod) | A fuel rod that holds gadolinium oxide (Gd2O3) as a burnable absorber. Data key `n_gd_rods` counts them per assembly. | 12 in each library type with gadolinia; 8 in type A. |
| Gd2O3 loading (wt% Gd2O3) | The weight percent of gadolinium oxide in the fuel of each gadolinia rod. Data key `gd2o3_wt_pct`: 0 for a type without gadolinia, 5.0 for A and 3.75 for B (`null`, not stated, for A and B in data files of version 2.1.0). Not to be confused with the assembly loading of Gd2O3, in kg/m. | `E45G4` has 4 wt% Gd2O3. |
| Guarded copy (GA code) | A data file kept in two places, the model's folder `toybwr/data/` and the GA code's folder `ssga/data/`, with a test that fails if the two ever differ by one byte. | `ssga/data/bwr_toy_data.json` and `toybwr/data/bwr_toy_data.json` |
| Haling target | A power shape that stays constant over the cycle. The model inserts control rods where the power most exceeds it. | The result key `p_haling`. |
| Hold-down | How much k-inf the gadolinia takes away from a fresh bundle, compared with the same bundle without gadolinia. | About 0.30 for the 12 gadolinia rods of a library type, plus 0.002 per wt% Gd2O3. |
| Hot path | The functions that one evaluation calls many times. They check no inputs, so that checks cost nothing per call; the checks run once, at the entry points that take user input. | `ToyBWR.critical_search` and `ToyBWR.rod_fraction` are on the hot path. |
| Import isolation | The rule, checked by a test, that the model package never loads any GA code. | |
| Integral rod worth | The total reactivity a control rod removes when inserted to a given position. | |
| Internal version (step) | A model version on the developers' branch that brings in one approved change, with its own identifier, baseline and report. It is not released to users. | `2.0.0-dev.1` |
| Iteration cap | The largest number of iterations one eigenvalue solve may make. | 5000 |
| k-eff | The neutron multiplication of the whole core, with leakage. | |
| Kendall tau | A measure of how well two orderings of the same items agree: 1 is the same order, 0 no relation, −1 the reverse order. | 0.94 between the 1.0.0 and 2.0.0 orders of 300 loadings on the 240-assembly core. |
| Keys (random keys) | An encoding of a loading as a real vector, one number per candidate, for optimizers that search a continuous space. Sorting the keys decides which candidates are loaded and where. | A (P × 78) array for the 240-assembly core. |
| k-inf | The neutron multiplication of one assembly type in an infinite lattice, with no leakage. | |
| Krylov solver | An eigenvalue solver that builds its answer from a growing set of repeated operator products. | The batched Lanczos solver the developers timed. |
| Lattice calculation | A calculation of one fuel assembly with mirror boundaries, standing for an infinite array of identical assemblies. | R8, R9 |
| Library type | One fuel type of the fuel-type library. Its name says what it is: `E`, the enrichment in tenths of a percent, `G` and the Gd2O3 content in wt%. It enters a problem only as a chosen fresh type. | `E45G4`: 4.5 wt% U-235, 4 wt% Gd2O3. |
| Linear reactivity model | A model of fuel reactivity as a straight line in exposure, used to estimate cycle length. The model uses a two-mode form for fuel with gadolinium. | Equation 1 (Section 4.3). |
| Loading basis | The assembly dimensions on which the assembly loadings are derived: the active height and the number of fuel rods, in the data file's section `loading_basis`, with the uranium mass of `cycle.assembly_mass_tHM`. | 3.81 m, 92 rods, 180 kg of uranium. |
| Loading (loading pattern) | One arrangement of fuel bundles in the core: which candidate sits in each position. Not the same as an assembly loading, which is the U-235 or Gd2O3 of one fuel assembly per meter (see "Assembly loading"). | The data file's `reference_pattern`. |
| Load-time check | A check that runs once, when you build a model from a data file. | The JSON and missing-key checks. |
| Lock tolerance | The largest difference the regression lock accepts for one output. It is much tighter than the reproducibility limit. | 1 × 10⁻⁷ on k-eff. |
| Manual | The reference description of the model package `toybwr`, for any optimizer. | `docs/bwr-toy/manual/bwr-toy-manual.md` |
| Map | One loading at one depletion state and rod position, as one solve sees it. Also the two-dimensional array of node values, such as flux or power, that the solve gives for it. | The five maps of the 764-assembly core in the manual's Table 12-1. |
| Mesh refinement | Splitting each node into smaller ones to see how the answer changes as the mesh gets finer. | Halving the node size cuts the model's error to about a quarter. |
| MFLCPR | Maximum fraction of limiting CPR: the operating limit divided by the bundle's CPR, at the most limiting bundle. 1.0 means at the limit. | 0.874 in a sample core edit. |
| Migration area (M²) | The two-group counterpart of the diffusion area. It also counts the distance a neutron travels while slowing down. | 55 cm² for the IAEA benchmark fuel. |
| Model version | The version number of the model's code and physics, in MAJOR.MINOR.PATCH form. | `toybwr.MODEL_VERSION` gives `"2.2.0"`. |
| Nodal method | A solver that represents the flux shape inside each assembly-size node with polynomials or analytic functions, giving near-fine-mesh accuracy with one node per assembly. | NEM, ANM |
| Node | One cell of the diffusion calculation, with one flux value. The model uses one node per assembly. | |
| Node-average (bundle) power | The relative power of one assembly, averaged over the assembly. The model computes only this, not pin powers. | |
| Onion-skin depletion | The way a strong absorber such as gadolinia burns from the surface of the pellet inward, leaving a shrinking black core. | Why the burnout exposure depends mainly on how much gadolinia each rod holds. |
| Optimizer-neutral | Describing and building the model so that any search method can use it, with no GA terms or GA state. | |
| Package | A folder of Python code that you import by name. | `import toybwr` |
| Paired timing | Timing the old and new methods one right after the other, many times, alternating which goes first; the median of the ratios is reported. | |
| Part-length rod | A fuel rod shorter than the full active height, used in some 10x10 BWR assemblies. The model's loading basis treats every rod as full length. | GE14 and GNF2 have 14 part-length rods of 92. |
| pcm | One hundred-thousandth (0.00001) of k-eff. | 81 pcm is 0.00081 in k-eff. |
| Peak bundle power ratio (PBPR) | The peak bundle power over the counted states of the cycle, divided by the 9.0 MWt bundle power limit. Above 1 breaks the limit. | The result key `pbpr`. |
| Peaking allowance | A bundle power limit divided by the core-average bundle power. | 9.0 / 4.6 = 1.96. |
| Per-loading convergence | Each loading's solves stop on that loading's own convergence test, so its numbers do not depend on the rest of the batch. Not in version 2.0.0. | |
| Power iteration | A solve that repeats a flux update until the flux stops changing. | |
| Predictor-corrector depletion | Depleting each step with the mean of the power shapes at the start of the step and at a predicted end of the step. | The data key `control.pc`. |
| Pre-release identifier | A version such as `2.0.0-dev.1` that sorts before `2.0.0` and is marked as not final. | |
| Problem inventory | The candidates a built model offers: the data file's inventory on the default problem, or, with a choice of fresh types, the fresh candidates of each chosen type followed by the data file's burned candidates. | 78 candidates for one chosen type on the 240-assembly core; 1308 for `"all"`. |
| Project lead | The person who owns the model's goals and decides its open questions, for example how the flux error of the five maps of the manual's Table 12-1 is treated. The project's decision log records each decision. | The project lead accepted the measured flux errors of the five maps. |
| Provenance table | The manual's table that gives, for each key model input, its value, its source and how strong the evidence is. | "Where the model inputs come from" |
| Radial peaking factor (RPF) | The largest relative assembly power in the core. | The result key `rpf_max`. |
| Rank flip | Two loadings whose order under an objective changes when they are scored in a batch instead of alone. | |
| Rebinding (monkeypatching) | Assigning a new object to a name in a module, or to an entry of a table in a module, while a program runs. | `toybwr.model._SOLVERS["cheb-v0"] = my_wrapper` |
| Re-export (GA code) | A name in one module that is the very same object as a name defined in another module. | `ssga.bwr_toy.ToyBWR is toybwr.ToyBWR` |
| Reference loading | The conventional starting loading stored in each data file: 40% fresh fuel in a checkerboard, burned fuel on the edge. | `python -m toybwr --reference` |
| Regression baseline | The stored outputs of one model version for a fixed set of loadings. Later runs are compared with it. | |
| Regression lock | The test that evaluates every stored loading again and compares each output with the regression baseline. It fails if any output differs by more than its tolerance. | |
| Relative assembly power | An assembly's power divided by the core-average assembly power. | 1.0 is an average assembly; an error of 0.036 is 3.6% of an average assembly's power. |
| Relative cost (cost index) | The fresh-fuel cost `cost_Musd` of a fuel type, read as an index for comparing types, not as a market price. It scales with enrichment through the front-end plus fabrication cost, and gadolinia adds no cost. | Every 4.5 wt% library type costs 1.39 M$. |
| Released data file | A data file whose content is exactly that of one of the data files shipped with the model version, whatever its name or folder. | `m.data_is_released` is `True`. |
| Repository root | The top folder of the repository, the one that holds `toybwr/`. Run every command from there. | |
| Reproducibility limit | The largest difference the model allows between a result and the released baseline for one output, for example on another installation. | 1 × 10⁻⁵ on k-eff. |
| Residual penalty | The small amount of k-inf a bundle loses for good because of the gadolinia, even after the gadolinia has burned out. | 0.0006 per wt% Gd2O3 in the library: about 0.005 at 8 wt%. |
| Richardson value | An estimate of the infinitely-fine-mesh answer, made by extrapolating from the answers on two meshes, one with nodes half the size of the other. | R(4, 8): from 4 × 4 and 8 × 8 nodes per assembly. |
| Rod group | One bladed control cell on the core diagonal, or two bladed cells that are mirror images across it. The rod search always inserts the cells of a group together. | 10 rod groups in the 240-assembly core. |
| Rod search | The search, at each depletion state, for the control-rod insertion that makes k-eff equal the critical value. | The result key `rod_x`. |
| Round-off level | Differences no larger than the regression lock's tolerance, the size of floating-point rounding. | |
| Selection part | The part `.types.<12 hex>` of the version identifier of a model built with a choice of fresh types. It names the set of chosen types, whatever their order. | `bwr-toy-2.2.0+data.ad4809074f80.types.0df3d3f8e58a` for `["E45G4"]` on the 240-assembly core. |
| Separative work (SWU) | The measure of the effort needed to enrich uranium; its cost is quoted per SWU. | A reference unit cost is 125 dollars per SWU (2017 dollars). |
| Shortfall | How far a loading's cycle length falls short of the 620 EFPD target; 0 if it reaches it. | The result key `shortfall`. |
| Shutdown margin (SDM) | How far below critical the cold core is with the highest-worth control rod stuck out, in Δk. | The limit is 0.01 Δk. |
| Single precision | Storing numbers with about 7 significant digits instead of about 16. Faster but less exact. | |
| Single-mode curve | A k-inf curve with no burnable-absorber rise, which only falls with exposure: `E_bo` = 0 and `k_peak` = `k0`. Every fuel type without gadolinia has one. | `E45G0` |
| Solve method | The numerical procedure that finds k-eff and the flux of the coarse-mesh problem. Changing it does not change the problem being solved. | Power iteration with Chebyshev acceleration. |
| Solver seam | The one method of the model through which every eigenvalue solve of an evaluation goes, so that a solve method can be replaced or wrapped in one place. It also counts the solves that stop at their iteration cap. | `ToyBWR._solve` (private). |
| Spearman rank correlation | A measure of how well two orderings of the same items agree: 1 is the same order, 0 no relation, −1 the reverse order. It is the correlation of the ranks. | 0.970 between the extrapolated and the resolved cycle lengths of the default problem on the 560-assembly core. |
| Speed-up | Old median time divided by new median time for the same batch on the same machine. | 1.5× means the new method takes two thirds of the time. |
| Stuck rod (symmetric set) | The control rod assumed stuck out in the shutdown margin. The model sticks one bladed cell of the quarter core, which stands for a mirror-symmetric set of blades in the full core. | One blade for the center cell, two for a cell on a symmetry plane, four for an interior cell. |
| Tails assay | The U-235 content left in the depleted uranium from enrichment. | The developers assume 0.25 wt% U-235 for the library cost (manual Appendix J.5). |
| Test suite | The set of automatic tests that comes with the repository. You run it with `pytest`. | `python -m pytest tests` |
| Top-10% overlap | The share of the best tenth of the items under one ordering that is also in the best tenth under another. | 26 of 30. |
| `toybwr` | The Python package that holds the toy BWR model, its data files, its tests and its command line, separate from the GA code. | `python -m toybwr --reference` |
| `ToyBWRInputError` | The class of every input error the model raises. It is a kind of `ValueError`, so code that catches `ValueError` also catches it. | `except ToyBWRInputError as e:` |
| Unchecked function | A function that does not check its inputs, because it runs many times in each evaluation. | `haling_shape` |
| Unconverged solve | A solve that reached the iteration cap while its result was still changing by more than its tolerance. | Counted in `n_solve_unconverged`. |
| Unrodded node | A node of a control cell without a blade. It is never rodded, hot or cold, and it is never part of the stuck rod. | 11 unrodded nodes in the base core's quarter. |
| User guide | The how-to document for the model, with code that runs. It is the one document that shows the GA code's way in. | `docs/bwr-toy/user-guide/bwr-toy-user-guide.md` |
| Verdict | How well published sources back a model input: Supports, Roughly supports or Does not support. | The hot diffusion coefficient: Roughly supports. |
| Version identifier (version stamp) | A short text string that names the model version and the content of the data file behind a result, with `.types.` and 12 characters for a choice of fresh types, `.local` for a data file that is not released and `.modified` for settings changed after the model was built. | `bwr-toy-2.2.0+data.<12 hex>` |
| Void fraction | The share of the coolant volume that is steam. | The hot k-inf curves are for about 45% void. |
| Warm start | Beginning a solve from an earlier flux instead of a flat guess. | |
| Wrapper | A function that you put in place of another one. It does something extra, such as counting its calls, and then calls the original function and returns its result unchanged. | A function that counts the model's eigenvalue solves. |
