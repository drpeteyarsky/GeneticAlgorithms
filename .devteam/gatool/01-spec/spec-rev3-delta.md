---
id: SPEC-REV3-DELTA
type: spec-behaviour
author_role: architect
milestone: M2
version: 1
status: draft
owner: customer
inputs: [BRIEF-001, UC-001, docs/gatool/spec.md rev 2, .quickdev/gatool/bundle, F-0001, F-0002, decision #6, decision #7, toybwr 2.1.0 (commit 2a4b439)]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, technical-writer, release-manager]
---
# Spec revision 3: changes to `docs/gatool/spec.md` revision 2

## 0. How to read this delta

1. This file lists every change I propose to the approved spec, revision 2. Each change names the section it replaces or adds to, gives the new text, and names its source. I have not edited `docs/gatool/spec.md`; the Team Lead applies this delta only after Pete confirms it (milestone plan, check-in 1).
2. Sources are cited as: **AC-n** (brief acceptance criteria), **D6** (customer decision #6, below), **D7** (customer decision #7: the brief's readings of open questions 1 to 4 approved), **OQ-n** (the brief's open question n, as approved by D7), **F-n** (a finding), **README §4** (the quick-dev bundle's shortcut register, which AC-9 asks to settle).
3. D6, verbatim: "These types should be available for selection, but for any problem, the user should be able to specify what types are available for consideration on a problem specific basis".
4. Topics (a) to (g) are the ones the M2 dispatch asked for. Topics (h) and (i) are two smaller changes that follow from F-0002 and from README §4; I list them so that nothing reaches the spec without Pete seeing it.
5. Three points inside topic (b) and (c) are not settled by the brief: a descriptor that has one value over the whole selection, a selection of one type, and two selected types that the kept descriptors cannot tell apart. I wrote my recommended text here and raised them as **F-0003** (owner: customer). Text that depends on F-0003 is marked **[F-0003]**.
6. Terms used below:
   - **Fresh type of the problem**: a fuel type that the GA may load as fresh fuel in this run. Without a selection these are the types of the data file's fresh inventory (A and B in every released file); with a selection they are the selected types.
   - **Selection**: the list of fresh types the user allows for one problem (`fuel.fresh_types`). It maps to toybwr 2.1.0's `ToyBWR(path, fresh_types=...)`.
   - **Default model**: `ToyBWR(path)` built with no selection. It always has the data file's reference pattern.
   - **Descriptor**: a number that describes a fuel type's design, such as its U-235 enrichment (`enrichment_wt_pct`), its Gd2O3 concentration (`gd2o3_wt_pct`) or its number of Gd rods (`n_gd_rods`). The CP genome's fresh gene holds one value per kept descriptor.
   - **Data-file order**: the order in which the types appear in the data file's `fuel_types` section.

## 1. Status line and Section 12 (Pete's decisions)

**Replace the status line's first sentence with:** "Status: revision 3, draft for Pete's confirmation. Revision 2 was approved by Pete (2026-12-08). Revision 3 adds the per-problem choice of fresh fuel types (Section 6.2), descriptors read from the data file and an n-dimensional CP fresh gene (Sections 6.3 to 6.5), the default frozen SPE design under a selection (Table 10), the batch-map repair rule used when the twice-burned periphery is off (Section 5.3), resumable runs (Section 8.4), per-type fresh counts in every output (Section 8.2), the EFPD cap flag (Section 8.2) and the stated feasibility criterion (Section 8.2)."

**Add to Section 12:**
"6. Fuel types (2026-12-08, decision #6): 'These types should be available for selection, but for any problem, the user should be able to specify what types are available for consideration on a problem specific basis'.
7. Dev-team start (2026-12-08, decision #7): the toy model version for the 10-seed runs is whatever `toybwr` is on main when the runs start; the CP reference state always comes from the default model; `spe.frozen_design` defaults to the first selected type in data-file order; the batch-map repair rule of the prototype is kept and documented. The preset match may compare across model identifiers only after a one-seed check per preset shows bit-identical results on both versions (F-0001, option 2)."

Source: D6, D7, F-0001.

## 2. Topic (a): per-problem fresh fuel selection

### 2.1 Section 2.1, item 3 (replace)
"3. The 240-, 560- and 764-bundle cores of `toybwr`, any later data file that `toybwr` accepts and whose default model has a reference pattern (Section 5.1), and any choice of fresh fuel types from the data file (Section 6.2)."

Source: AC-5, D6.

### 2.2 Section 5.1, Table 3 (add a row after `run.data`)

| Parameter | Default | Range | Meaning |
|---|---|---|---|
| `fuel.fresh_types` | none (the default problem) | `"all"`, or a non-empty list of fuel-type names of the data file, each named once | The fresh fuel types available for this problem. Passed to `toybwr` as `ToyBWR(path, fresh_types=...)`. With none, the problem is the data file's own (fresh types A and B on the released files) |

Command line: `--fresh-types all` or `--fresh-types E45G4,E46G4` (comma-separated names) sets `fuel.fresh_types`.

Source: AC-5, D6, UC-004.

### 2.3 Section 6 (add Section 6.2, "A Choice of Fresh Fuel Types for One Problem")
"The user chooses, per problem, which fuel types may be loaded fresh (`fuel.fresh_types`, Table 3). The tool passes the choice to `toybwr` unchanged, so the toy model builds the problem's inventory and identifier.

1. **What changes with a selection.** Only the fresh fuel. Both genomes load fresh fuel only from the fresh types of the problem. The reference genome's fresh-type genes are integers in [0, number of fresh types of the problem), each naming a fresh type of the problem, and the 'change fresh type' move chooses uniformly among the other fresh types of the problem. The CP genome's fresh gene snaps only to fresh types of the problem (Section 6.4). Burned fuel (the once- and twice-burned inventory) is the data file's, as without a selection.
2. **What comes from the default model.** With a selection, `toybwr` has no reference pattern (2.1.0 sets it to None, because the reference loading names the default problem's candidates). Therefore, the tool builds the default model `ToyBWR(path)` as well and takes from it, unchanged by the selection: (a) the regions (Region 0 to 3, Section 5.3); (b) the CP genome's reference state: cycle 1 is the reference pattern depleted on the default model, and its end-of-cycle exposures and k-inf give the snap order and the burned fuel that enters cycle 2; (c) the per-core normalizations of Section 5.2 (the reference cost is the cost of the default model's reference pattern; the target is the data file's `target_EFPD`). So the snap order, the regions and F_ref's scale do not depend on the selection.
3. **The model identifier.** `toybwr` adds a selection part (`.types.<12 hex>`) to the identifier of a problem with a selection. Each run file records it. Because results from different identifiers are never mixed (Section 8.2, item 3), a run with a selection is never compared with a run of the default problem or of another selection, even on the same core.
4. **Without a selection** the tool builds one model, `ToyBWR(path)`, and behaves exactly as in revision 2.
5. **The verified status.** A run with a selection has no stored results (W1), and `fuel.fresh_types` set is a change from the preset (W3)."

Source: AC-5, D6, OQ-2 (as approved by D7), toybwr 2.1.0 (`ToyBWR.__init__`, user guide section 2.1).

### 2.4 Section 7.2, Table 14 (add rows)

| Code | Condition | Reason |
|---|---|---|
| E13 | `fuel.fresh_types` names a type that is not in the data file, names a type twice, or is neither `"all"` nor a list of names | The selection must name fuel types the model knows; the message lists every type the data file defines |
| E14 | `fuel.fresh_types` is an empty list | A problem needs at least one fresh type |
| E15 | With `spe`: `spe.frozen_design` is in the data file but is not a fresh type of the problem | The closed fresh genes must point at a design the problem may load |
| E16 | `fuel.fresh_types` is set, but the installed `toybwr` has no fresh-type selection (a version before 2.1.0) | The selection needs toybwr 2.1.0 or later |

Every one of E13 to E16 is found before any seed starts, listed with every other error, and stops the tool with exit code 2 (Section 7.1, unchanged).

Source: AC-2, AC-5, UC-004 (edge cases: a type name not in the library; a selection without the frozen SPE design), OQ-1 (the runs may still use toybwr 2.0.0 on main).

### 2.5 Section 7.2, E8 (replace the condition)
"E8: A data file that `toybwr` cannot load (the message gives `toybwr`'s own text), a default model with no reference pattern, or a default model whose reference pattern has no 4 x 4 central fresh/once-burned checkerboard while `heuristics.checkerboard` is on."

Source: AC-5 (regions from the default model), README §4 "Error handling" (a load failure was reported as E8 for every cause; selection faults now have E13, E14 and E16).

### 2.6 Section 7.3 (no new warning)
"No new warning is needed for a selection: W1 already says that the combination has no stored results under the run's identifier, and W3 already says that the configuration differs from the preset."

Source: AC-2.

## 3. Topic (b): the n-dimensional CP fresh gene

### 3.1 Table 1, CP genome row, "What it sets" (replace the first clause)
"One gene per quarter-core location: (Δr, Δθ, one value per kept fuel descriptor), plus D_max; ..." (rest unchanged).

### 3.2 Section 6, Table 12 (replace the "In the tool" cell of these rows)

| Place | In the tool (revision 3) |
|---|---|
| `ssga/cpga.py:59` `DESIGN_UD` | The descriptor table of Section 6.3: read from the data file where it has values, with the tool's own table `[fuel.<type>]` (Table 13) for values the data file lacks |
| `ssga/cpga.py:51–52` `U_B`, `D_B` | Bounds of each kept descriptor = its minimum and maximum over the fresh types of the problem (Section 6.4) |
| `ssga/cpga.py:134` `snap_design` | Nearest fresh type of the problem in the scaled space of the kept descriptors, of any dimension; ties to the cheaper type, then to the earlier type in data-file order |
| `ssga/cpga.py:461` never-silent fresh step | The nearest other fresh type of the problem in the same scaled space, ties as for the snap |
| `n_A`, `n_B` in results | One count per fresh type of the problem (`n_fresh_by_type`), Section 8.2 |
| `ssga/specpga.py:33` `DEFAULT_DESIGN = "A"` | `spe.frozen_design` (Table 10, revision 3) |
| Reference genome fresh-type genes and the "change fresh type" move | Integers over the fresh types of the problem (Section 6.2, item 1). Without a selection this is unchanged |

### 3.3 Section 6 (add Section 6.4, "The CP Fresh Gene in n Dimensions")
"With D kept descriptors (Section 6.3), the fresh part of each CP gene is D numbers, one per kept descriptor, in the order of Section 6.3, item 4.

1. **Bounds.** Descriptor j is drawn and clipped in [lo_j, hi_j], its minimum and maximum over the fresh types of the problem.
2. **Scaling.** For the snap and the never-silent step, each value is scaled to (x − lo_j) / (hi_j − lo_j), so every descriptor spans [0, 1] whatever its unit.
3. **Snap.** A fresh location gets the fresh type of the problem nearest to its D values in the scaled space (Euclidean distance); ties go to the cheaper type (cost from the data file), then to the earlier type in data-file order. The type's own descriptor values are written back into the gene, as in revision 2.
4. **Mutation.** The Gaussian step of each descriptor has standard deviation `cp.sig_fresh` times its range (hi_j − lo_j), unchanged in meaning (Table 8). The never-silent step on a fresh location switches it to the nearest other fresh type of the problem in the scaled space, so the loading changes at the first draw.
5. **Crossover and the SPE debut** act on each descriptor as revision 2 acts on each of (U, Gd).
6. **Random numbers.** Wherever revision 2 draws the U values and then the Gd values, the tool draws descriptor 1, then descriptor 2, and so on, in the order of Section 6.3, item 4.
7. **The defaults stay exact.** On the default problem the kept descriptors are `enrichment_wt_pct` then `n_gd_rods`, with A = (4.2, 8) and B = (3.6, 5), whether they come from a toybwr 2.1.0 data file (where `gd2o3_wt_pct` is null for A and B and is therefore dropped) or from Table 13 (a toybwr 2.0.0 data file, which has no descriptors). These are revision 2's (U, Gd) values, bounds and order, and item 6 keeps the random draws in revision 2's order. Therefore every preset and every stored-seed comparison gives the same numbers as revision 2. The developers test this bit for bit (Section 9.1)."

Source: AC-4, AC-3, AC-8, spec rev 2 Section 6 ("the CP fresh gene then carries one number per descriptor").

### 3.4 Section 5.5, Table 8, `cp.sig_fresh` (replace the meaning)
"Mutation standard deviation of each kept fresh-design descriptor, as a share of its range over the fresh types of the problem."

Source: AC-4.

### 3.5 [F-0003] Section 6.4 (add items 8 and 9)
"8. **A descriptor with one value.** A descriptor that has the same value for every fresh type of the problem is dropped, because it cannot tell the types apart and has no range to scale by. For example, with only the library types that have Gd, `n_gd_rods` is 12 for every type and is dropped.
9. **One fresh type.** With a single fresh type of the problem, every descriptor is dropped, the CP fresh gene has no values, and every fresh location gets that type. The fresh gene group then has nothing to change: the never-silent mutation and the SPE debut skip it, and an SPE schedule whose first stage opens only `fresh` is refused (E4)."

Source: AC-4 (the gene has one number per descriptor), UC-004 (the Gd-only example), F-0003 (options; recommended option 1).

## 4. Topic (c): descriptor handling and E12

### 4.1 Section 6 (add Section 6.3, "Fuel Descriptors")
"1. **From the data file.** When the data file gives a fuel type numeric descriptors (toybwr 2.1.0 gives every type `enrichment_wt_pct`, `gd2o3_wt_pct` and `n_gd_rods`; `gd2o3_wt_pct` is null for A and B), the tool reads them.
2. **The tool's own table.** `[fuel.<type>]` (Table 13) gives a value for a descriptor that the data file lacks for that type (missing or null). A toybwr 2.0.0 data file has no descriptors, so Table 13 then supplies them all.
3. **Cross-check.** Where the data file and `[fuel.<type>]` both give a value for the same type and descriptor, they must be equal (E12).
4. **Which descriptors are kept.** Only the fresh types of the problem matter; burned fuel needs no descriptors. A descriptor is kept when every fresh type of the problem has a value for it, after item 2; a descriptor that is null or missing for any fresh type of the problem is dropped. The kept descriptors are taken in the data file's key order within a fuel type's record, followed by descriptors that only `[fuel.<type>]` names, in the table's order.
5. **Shown, never silent.** `python -m gatool check` prints the kept and the dropped descriptors, each dropped one with its reason (null for the named types, or one value for every type [F-0003]). Every run file records them in the resolved configuration.
6. Only the CP genome uses descriptors. With the reference genome, the descriptor rules and E12 do not apply."

### 4.2 Section 6, Table 13 (replace)
"**Table 13.** `[fuel.<type>]`: the tool's own descriptor table. It supplies values the data file lacks (Section 6.3, item 2). Its default rows reproduce revision 2's A and B; the user may add types and descriptors.

| Type | `enrichment_wt_pct` | `n_gd_rods` |
|---|---|---|
| A | 4.2 | 8 |
| B | 3.6 | 5 |

Revision 2 called these two descriptors `u235_wt` and `n_gd`; revision 3 uses the data file's names so that the cross-check (Section 6.3, item 3) compares like with like. A `[fuel.<type>]` table for a type that is not in the data file is an unknown parameter (E6)."

### 4.3 Section 7.2, E12 (replace)

| Code | Condition | Reason |
|---|---|---|
| E12 | With `cp`: (a) a fresh type of the problem has no descriptors after Section 6.3, item 2; (b) a `[fuel.<type>]` value differs from the data file's value for the same type and descriptor; (c) [F-0003] two or more fresh types of the problem have the same value in every kept descriptor, so the snap could never load one of them. With `spe`: (d) `spe.frozen_design` is not a fuel type of the data file | The CP genome needs a descriptor point for every fresh type, and each type must be reachable by the snap |

Source for Section 4: AC-4, AC-2, spec rev 2 Section 6 ("checks that they agree with its own table where both exist"), F-0003 (items 4.1.5 and E12 (c)).

## 5. Topic (d): the default frozen SPE design

### 5.1 Section 5.7, Table 10, `spe.frozen_design` (replace the row)

| Parameter | Default | Meaning |
|---|---|---|
| `spe.frozen_design` | the first fresh type of the problem in data-file order (A on the default problem of every released file) | Fresh design the closed fresh genes point at. A named design must be a fresh type of the problem (E12 (d) if it is not in the data file, E15 if it is but is not selected) |

The default is resolved after the selection, so a selection without A never fails on the default. `python -m gatool check` prints the resolved value. The default does not count as a change from the preset (W3).

Source: OQ-3 (as approved by D7), UC-004 (edge case: a selection without the frozen SPE design).

## 6. Topic (e): the batch-map repair rule with the twice-burned periphery off

### 6.1 Section 5.3 (replace the paragraph after Table 6, from "Both genomes take the regions ...")
"Both genomes take the regions from one layout object (`Layout.region`), so each switch is one change to the region map that the decoders already read.

**The batch-map repair with the periphery off.** The reference genome's fixed batch map is repaired once, against the map's own counts, by these rules in order, until no rule applies (nf, n1, n2 = the map's fresh, once- and twice-burned counts):
1. if n2 > n1: the last Region 3 twice-burned location in scan order becomes once-burned (or, if Region 3 has none, the last Region 3 fresh location becomes once-burned);
2. else if n1 > nf: the last Region 3 once-burned location becomes fresh;
3. else if n1 is larger than the cycle-1 once-burned supply: the last Region 3 once-burned location becomes fresh; else if n2 is larger than the cycle-1 twice-burned supply: the last Region 3 twice-burned location becomes once-burned.

Rules 1 and 2 are the reference GA's. Rule 3 is new in the tool. With the periphery on, it does not fire: the developers' analysis in `ssga/reference_ga.py` is that rules 1 and 2 with the fixed Region 2 already keep n1 and n2 within the supply, and the presets reproduce the stored runs bit for bit with the rule in place. (The test plan adds a direct check: random maps with the periphery on, on every core, never trigger rule 3.) With the periphery off, a random map can ask for more burned bundles than cycle 1 has: on the 240-bundle core, 106 of 2000 random reference-genome maps (5.3%) needed up to 30 once-burned bundles against the 24 in stock, and cycle 1 could not be loaded. Rule 3 moves the excess to the next younger batch, in the same scan order as rules 1 and 2, so the map stays as close as possible to the genome. Without the periphery, the rule of at least 12 once-burned bundles no longer holds, and the map still has once ≤ fresh and twice ≤ once.

The user guide shows the rule with a worked example, and the verification report gives how often it fires in the runs with the periphery off (Section 10.3, item 4d)."

**Table 7, second row (replace):** "Padding, batch-map repair (rules 1 to 3 of Section 5.3), six mutation moves with equal probability | fixed | As in `ssga/reference_ga.py`".

Source: OQ-4 (as approved by D7), AC-9 (README §4, "Additive changes to `src/ssga/`": "the new rule is a design choice the spec does not state"), evidence `.quickdev/gatool/bundle/evidence/batch_map_rule_check.txt` and the bundle report (106 of 2000; up to 30 once-burned against 24).

## 7. Topic (f): resumable runs

### 7.1 Section 8 (add Section 8.4, "Resuming a Run")
"Long runs may stop part-way (for example when a cloud session ends). The user resumes a run by repeating the same command into the same output folder.

1. **A complete seed is skipped.** A seed is complete when its `run_seed<k>.json` and `run_seed<k>.txt` are both in the folder and the JSON file carries this configuration's hash and this run's model identifier. The tool prints one line per skipped seed and does not run it again.
2. **A partly written seed is run again from scratch.** A seed is partly written when the folder holds some of its files but the seed is not complete: a temporary file the tool left while writing, a text file without its JSON file, or an error file from a failed worker (Section 8.2, item 4). The tool removes that seed's files and runs the seed from its start; the seed's result is the same as in an unbroken run, because each seed depends only on its own number (Section 8.3, item 6).
3. **Other configurations are still refused.** E9 applies before any seed starts, unchanged in purpose: a folder that holds any complete seed with another configuration hash or another model identifier, or a `run_seed<k>.json` that cannot be read, stops the tool with exit code 2 and changes nothing in the folder.
4. **More seeds.** Seeds may be added to a folder with the same configuration (the hash leaves out `run.seeds`, `run.workers` and `run.out`, as in revision 2).
5. **The summary** is rewritten at the end of every run over every complete seed in the folder. Its wall time is that of the last command; each run file keeps its own seed's run time.
6. **What may differ.** A resumed run's files equal an unbroken run's, except the run-time fields (`time_s` per seed and the summary's wall time) and the git commit, if the code was committed between the two commands."

### 7.2 Section 7.2, E9 (replace the condition)
"E9: The output folder holds a complete seed result (Section 8.4) with a different configuration hash or a different model identifier, or a `run_seed<k>.json` that cannot be read."

Source: brief constraint ("Long runs run in the cloud right away"), milestone plan M3.3, the dispatch topic (f), spec rev 2 E9 (the model identifier was already in E9's condition; the prototype checked only the hash, F-0004).

## 8. Topic (g): per-type fresh counts in run files, summaries and compare

### 8.1 Section 8.2 (replace items 1 to 3 where they name the fresh count; add the rules)
"- **Run files:** the reported and the fittest design each carry `n_fresh_by_type`, one count for every fresh type of the problem, in data-file order, zeros included; the counts sum to the design's fresh count. Burned-only types (for example A and B under a selection without them) are not listed.
- **Summary:** the mean, standard deviation, minimum and maximum over seeds of each type's count (`n_fresh_<type>`), one per fresh type of the problem.
- **Compare:** one column per fresh type, over every type that any listed configuration has, in order of first appearance; a configuration without that type shows 0.
- **Stored module runs** (`multiseed_summary.json` written by `benchmarks/run_*.py`, which give `n_A` and `n_B`): compare reads `n_fresh_by_type` if a row has it; otherwise every key `n_<name>` whose name begins with a capital letter is a per-type count. The counts must sum to the row's `n_fresh`; if they do not, compare stops with exit code 2 and names the folder and seed. So the stored A and B results compare as before, and a later stored run with other types needs no change to the tool."

Source: AC-4 ("result files and tables give one fresh count per type"), UC-004, UC-005, README §4 "Generality" (compare's stored-run reader assumes A and B; added by the Checker).

## 9. Topic (h): designs at the EFPD cap (added; from F-0002)

### 9.1 Section 8.2 (add to item 1, per design)
"... settling residual, and two flags for the cycle length: `efpd_beyond_window`, true when the hot all-rods-out k-eff at the last depletion state is still at or above the toy model's critical target, so that the cycle length is extrapolated past the model's depletion window; and `efpd_at_cap`, true when the cycle length is at the longest cycle the model reports. For such a design, EFPD and cost per EFPD are bounds, not values. The tool takes the depletion window and the cap from `toybwr` and never fixes them itself; the run file records both values in EFPD."

### 9.2 Section 8.2 (add to items 2 and 3)
"The summary and the compare table give, per configuration, how many reported designs have `efpd_beyond_window` and how many have `efpd_at_cap`, and mark each such design in the per-seed lines."

Source: F-0002 (Expected: "how the tool reports a design whose EFPD is at the cap (for example a count per run and a flag on the reported design)"). This is an output that rev 2 does not list, so I put it here for Pete to see. It changes no fitness and no result.

## 10. Topic (i): the feasibility count (added; from README §4)

### 10.1 Section 8.2, item 1, history (replace "feasibility count")
"... the feasibility count (the number of designs in the generation with no PBPR excess in any state up to the target and an SDM at or above SDM_min, that is, within both limits of Table 4) ..."

Source: AC-9 (README §4 "Hard-coded values", added by the Checker: the prototype counted f_pbpr = 0, f_sdm = 0 and f_k < 1e-3, a criterion the spec does not state). I dropped the criticality term because Table 4 gives `k` no limit; the count now follows the figures that have one. No stored result uses this count.

## 11. Smaller consequential changes

1. **Section 8.1** (add to the command list): `python -m gatool run --preset cpga --fresh-types E45G4,E46G4,E47G4 --core 560` and, in the TOML example, `[fuel]` with `fresh_types = ["E45G4", "E46G4", "E47G4"]`. Source: AC-5.
2. **Section 8.2, item 4** (add): "**Failed seeds:** an error inside one seed's process is written to `run_seed<k>.error.txt` with its traceback; the other seeds go on; the summary covers the complete seeds; the tool ends with exit code 1 and names the failed seeds. A failed seed is partly written, so the next run of the same command runs it again (Section 8.4)." Source: AC-9 (README §4 "Error handling": a worker exception ended the run with a traceback).
3. **Section 8.3** (add tests): "8. **Selection:** every valid combination runs the short configuration with a selection of library types on each core, with regions and reference state from the default model; E13 to E16 each refused. 9. **Descriptors:** a synthetic library with three descriptors runs; a null descriptor and [F-0003] a one-value descriptor are dropped and shown; a cross-check conflict is E12. 10. **Resume:** a run stopped part-way and repeated into the same folder gives the same run files as an unbroken run, except the fields of Section 8.4, item 6; E9 refuses another configuration and another model identifier. 11. **Cap flags:** a design whose cycle length reaches the cap carries both flags, and the summary counts it." Source: AC-2, AC-4, AC-5, Section 8.4.
4. **Section 9.1** (add): "Where the tool's runs use a model identifier other than the stored results' `bwr-toy-2.0.0+data.4b40e548443b` (toybwr 2.1.0 on main), the developers first run one seed of each preset on both versions; only if every preset gives bit-identical results may the statistical match compare across the two identifiers. The compare command still refuses mixed identifiers." Source: F-0001 (decision #7, option 2).
