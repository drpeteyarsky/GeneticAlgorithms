---
id: SPEC-REV3-DELTA
type: spec-behaviour
author_role: architect
milestone: M2
version: 3
status: draft
owner: customer
inputs: [BRIEF-001, UC-001, docs/gatool/spec.md rev 2, .quickdev/gatool/bundle, F-0001, F-0002, F-0003, F-0008, F-0009, F-0014, F-0015, F-0019, F-0023, F-0024, F-0025, F-0026, F-0029, F-0030, F-0038, F-0043, decision #6, decision #7, REV-M2-spec, toybwr 2.1.0 on main (PR 19, merge b1a28ca; `toybwr/` identical to commit 119ea0c; M3.2 evidence at 2a4b439)]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, technical-writer, release-manager]
---
# Spec revision 3: changes to `docs/gatool/spec.md` revision 2

## 0. How to read this delta

1. This file lists every change I propose to the approved spec, revision 2. Each change names the section it replaces or adds to, gives the new text, and names its source. I have not edited `docs/gatool/spec.md`; the Team Lead applies this delta only after Pete confirms it (milestone plan, check-in 1).
2. Sources are cited as: **AC-n** (brief acceptance criteria), **D6** (customer decision #6, below), **D7** (customer decision #7: the brief's readings of open questions 1 to 4 approved), **OQ-n** (the brief's open question n, as approved by D7), **F-n** (a finding), **README §4** (the quick-dev bundle's shortcut register, which AC-9 asks to settle).
3. D6, verbatim: "These types should be available for selection, but for any problem, the user should be able to specify what types are available for consideration on a problem specific basis".
4. Topics (a) to (g) are the ones the M2 dispatch asked for. Topics (h) and (i) are two smaller changes that follow from F-0002 and from README §4; I list them so that nothing reaches the spec without Pete seeing it.
5. **Points for Pete to decide.** Five points are not settled by the brief or by Pete's decisions so far. For each, I wrote my recommended option into the text, marked it with its finding number in square brackets (for example **[F-0003]**), and listed the other options in a box headed "For Pete to decide" right after it. The table below lists them.
6. Terms used below:
   - **Fresh type of the problem**: a fuel type that the GA may load as fresh fuel in this run. Without a selection these are the types of the data file's fresh inventory (A and B in every released file); with a selection they are the selected types.
   - **Selection**: the list of fresh types the user allows for one problem (`fuel.fresh_types`). It maps to toybwr 2.1.0's `ToyBWR(path, fresh_types=...)`. A list given explicitly is always a selection, even `["A", "B"]` (Section 6.2, item 4).
   - **Default model**: `ToyBWR(path)` built with no selection. It always has the data file's reference pattern.
   - **Descriptor**: a number that describes a fuel type's design, such as its U-235 enrichment (`enrichment_wt_pct`), its Gd2O3 concentration (`gd2o3_wt_pct`) or its number of Gd rods (`n_gd_rods`). Section 6.3, item 1 says exactly which keys of a fuel type's record are descriptors. The CP genome's fresh gene holds one value per kept descriptor.
   - **Data-file order**: the order in which the types appear in the data file's `fuel_types` section.
   - **Snap**: the CP decoder's step that turns a gene into a loading: each moved bundle is placed ("snapped") in a location, and each fresh location gets the fresh type nearest to its descriptor values.
   - **Snap order**: the order in which the CP decoder places the burned bundles of cycle 2 in the snap. The decoder takes it from those bundles' state at the end of cycle 1 (their exposures and k-inf), so it follows from the CP reference state (Section 6.2, item 2).
   - **Depletion window**: the exposure range over which the toy model follows a cycle, `n_steps` steps of `dE` GWd/t. The toy model sets it for each problem (Section 6.2, item 6).
   - **Cap**: the longest cycle length the toy model reports, two depletion steps past the end of its window.
7. **Changes in version 2.** The descriptor and fresh-gene rules are gathered in one place (Section 3, with the reason in Section 3.0; old Section 4 is merged into it). The resume rules use five named seed states (Section 7, F-0023). Topic (h) follows the toybwr change at commit 119ea0c and toybwr's own wording for a cycle length at the cap (Section 9, F-0038). Every point for Pete is marked, with options (item 5).
8. **Changes in version 3.** Two source lines only; no proposed text and no point for Pete changed. Section 2.3's source line adds AC-1 and revision 2 Section 5.2 for the per-core normalizations of item 2 (c) (F-0043). Section 2.4's source line no longer says that toybwr 2.0.0 may still be on main: toybwr 2.1.0 is on main since 2026-12-09 (PR 19), and E16 stays as a guard for a toybwr older than 2.1.0.

### What Pete is asked to confirm

| # | Item | Where | Options | My recommendation |
|---|---|---|---|---|
| 1 | The delta as a whole: topics (a) to (i) | Sections 1 to 11 | Confirm, or change named items | Confirm |
| 2 | [F-0003], with F-0019 and F-0026: a descriptor with one value over the fresh types, a problem with one fresh type (both genomes), and two fresh types the descriptors cannot tell apart | Δ3.3 items 5 and 7; Δ3.4 items 2 and 10; Δ3.7 E12 (a), (c) | 1: drop the one-value descriptor; allow one fresh type (CP: empty fresh gene group; reference genome: the "change fresh type" move is drawn again among the other five); refuse indistinguishable types (E12). 2: as 1, but refuse a problem with fewer than two fresh types for every genome. 3: keep a one-value descriptor with a range of 1; otherwise as 1 | Option 1 |
| 3 | [F-0009]: ties in the never-silent fresh step, and what counts as a tie | Δ3.4 items 6 and 7 | 1: the step breaks ties as the snap does (cheaper, then data-file order); a tie is exact equality of the computed distances. 2: the step breaks ties by data-file order only (the prototype). 3: a tolerance for both the snap and the step | Option 1 |
| 4 | [F-0014]: a resume after the code changed | Δ7.1 item 8 | 1: refuse (E9 also compares the code version). 2: warn and go on. 3: allow; each run file records its own code version | Option 3 |
| 5 | [F-0015]: which time the summary reports after a resume | Δ7.1 item 7 | 1: the sum of the wall times of every command. 2: the wall time of the last command, labelled so, plus the total compute time (sum of the per-seed run times). 3: a wall time only for configurations run in one command | Option 2 |
| 6 | [F-0025]: topic (h), the cap flags, as a new output that revision 2 does not list | Δ9 | 1: accept as written. 2: decline (no flags; the report text discusses the cap). 3: flags in the run files only, no counts in summaries and comparisons | Option 1 |

## 1. Status line and Section 12 (Pete's decisions)

**Replace the status line's first sentence with:** "Status: revision 3, draft for Pete's confirmation. Revision 2 was approved by Pete (2026-12-08). Revision 3 adds the per-problem choice of fresh fuel types (Section 6.2), descriptors read from the data file, the descriptor rules and the fresh genes of both genomes in one place (Sections 6.3 and 6.4), the default frozen SPE design under a selection (Table 10), the batch-map repair rule used when the twice-burned periphery is off (Section 5.3), resumable runs (Section 8.4), per-type fresh counts in every output (Section 8.2), the EFPD cap flags (Section 8.2) and the stated feasibility criterion (Section 8.2)."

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
"The user chooses, per problem, which fuel types may be loaded fresh (`fuel.fresh_types`, Table 3). The tool passes the choice to `toybwr` unchanged, so the toy model builds the problem's inventory, its depletion window and its identifier.

1. **What changes with a selection.** Only the fresh fuel. Both genomes load fresh fuel only from the fresh types of the problem (Section 6.4). Burned fuel (the once- and twice-burned inventory) is the data file's, as without a selection.
2. **What comes from the default model.** With a selection, `toybwr` has no reference pattern (2.1.0 sets it to None, because the reference loading names the default problem's candidates). Therefore, the tool builds the default model `ToyBWR(path)` as well and takes from it, unchanged by the selection: (a) the regions (Region 0 to 3, Section 5.3); (b) the CP genome's reference state: cycle 1 is the reference pattern depleted on the default model, and its end-of-cycle exposures and k-inf give the snap order and the burned fuel that enters cycle 2; (c) the per-core normalizations of Section 5.2 (the reference cost is the cost of the default model's reference pattern; the target is the data file's `target_EFPD`). So the snap order, the regions and F_ref's scale do not depend on the selection.
3. **The model identifier.** `toybwr` adds a selection part (`.types.<12 hex>`) to the identifier of a problem with a selection. Each run file records it. Because results from different identifiers are never mixed (Section 8.2, item 3), a run with a selection is never compared with a run of the default problem or of another selection, even on the same core.
4. **Without a selection** the tool builds one model, `ToyBWR(path)`, and behaves exactly as in revision 2. A list given explicitly is a selection, even `["A", "B"]`: `toybwr` then gives each named type the data file's full fresh count (twice the default problem's fresh candidates) and an identifier with a selection part, so such a run is a different problem from the default one, with no stored results (W1).
5. **The verified status.** A run with a selection has no stored results (W1), and `fuel.fresh_types` set is a change from the preset (W3).
6. **The depletion window follows the problem.** `toybwr` sets the depletion window of each problem, and the tool reads it from the model (Section 8.2, item 1). At toybwr 2.1.0, a selection that holds at least one library type depletes 11 steps instead of the data file's 7, so its cycle lengths are resolved up to 1271.74 EFPD instead of 880.43 EFPD; the default problem and a selection of A and B only keep 7 steps. Each evaluation under an 11-step window costs up to about 1.5 times as much."

Source: AC-5, D6, OQ-2 (as approved by D7), AC-1 (per-core normalizations) and spec rev 2 Section 5.2 for item 2 (c), toybwr 2.1.0 (`ToyBWR.__init__`, user guide sections 2.1 and 2.2, manual Section 4.6, release notes at commit 119ea0c, the toybwr now on main), F-0038.

### 2.4 Section 7.2, Table 14 (add rows)

| Code | Condition | Reason |
|---|---|---|
| E13 | `fuel.fresh_types` names a type that is not in the data file, names a type twice, or is neither `"all"` nor a list of names | The selection must name fuel types the model knows; the message lists every type the data file defines |
| E14 | `fuel.fresh_types` is an empty list | A problem needs at least one fresh type |
| E15 | With `spe`: `spe.frozen_design` is in the data file but is not a fresh type of the problem | The closed fresh genes must point at a design the problem may load |
| E16 | `fuel.fresh_types` is set, but the installed `toybwr` has no fresh-type selection (a version before 2.1.0) | The selection needs toybwr 2.1.0 or later |

Every one of E13 to E16 is found before any seed starts, listed with every other error, and stops the tool with exit code 2 (Section 7.1, unchanged).

Source: AC-2, AC-5, UC-004 (edge cases: a type name not in the library; a selection without the frozen SPE design), OQ-1 (the runs use the toybwr on main, which is 2.1.0 since PR 19; E16 guards against a toybwr older than 2.1.0, such as 2.0.0).

### 2.5 Section 7.2, E8 (replace the condition)
"E8: A data file that `toybwr` cannot load (the message gives `toybwr`'s own text), a default model with no reference pattern, or a default model whose reference pattern has no 4 x 4 central fresh/once-burned checkerboard while `heuristics.checkerboard` is on."

Source: AC-5 (regions from the default model), README §4 "Error handling" (a load failure was reported as E8 for every cause; selection faults now have E13, E14 and E16).

### 2.6 Section 7.3 (no new warning)
"No new warning is needed for a selection: W1 already says that the combination has no stored results under the run's identifier, and W3 already says that the configuration differs from the preset."

Source: AC-2.

## 3. Topics (b) and (c): fuel descriptors and the fresh genes, in one place

### 3.0 Why these rules are gathered here
Revision 2's Section 6 was written when the toy model had two fuel types and the CP genome two descriptors. With two types and two descriptors, several questions never arise: which numbers of a fuel type's record are descriptors, in what order they enter the gene, under what names, what happens when a descriptor has one value or a problem has one fresh type, how ties among three or more types are broken, and how a genome of any size is recorded. toybwr 2.1.0 has 42 types, three descriptor keys, a null value and per-problem selections, so every one of these questions arose at once. In version 1 of this delta I answered them in four places, and six findings (F-0003, F-0008, F-0009, F-0019, F-0024, F-0026) followed from that one cause. In this version every descriptor rule is in the new Section 6.3 and every fresh-gene rule of both genomes is in the new Section 6.4 (Sections 3.3 and 3.4 below); Tables 1, 8, 12, 13 and E12 only point to them.

### 3.1 Table 1, CP genome row, "What it sets" (replace the first clause)
"One gene per quarter-core location: (Δr, Δθ, one value per kept fuel descriptor), plus D_max; ..." (rest unchanged).

### 3.2 Section 6, Table 12 (replace the "In the tool" cell of these rows)

| Place | In the tool (revision 3) |
|---|---|
| `ssga/cpga.py:59` `DESIGN_UD` | The descriptor table of Section 6.3 |
| `ssga/cpga.py:51–52` `U_B`, `D_B` | Bounds of each kept descriptor over the fresh types of the problem (Section 6.4, item 4) |
| `ssga/cpga.py:134` `snap_design` | The snap of Section 6.4, item 6 |
| `ssga/cpga.py:461` never-silent fresh step | The step of Section 6.4, item 7 |
| `n_A`, `n_B` in results | One count per fresh type of the problem (`n_fresh_by_type`), Section 8.2 |
| `ssga/specpga.py:33` `DEFAULT_DESIGN = "A"` | `spe.frozen_design` (Table 10, revision 3) |
| Reference genome fresh-type genes and the "change fresh type" move | Section 6.4, items 1 and 2. Without a selection this is unchanged |

### 3.3 Section 6 (add Section 6.3, "Fuel Descriptors")
"1. **Which keys are descriptors.** A fuel type's record in the data file holds other numbers besides its descriptors (for example its k-inf curve parameters and its cost). The tool treats as descriptors exactly these keys: (a) the three descriptor keys of toybwr 2.1.0, `enrichment_wt_pct`, `gd2o3_wt_pct` and `n_gd_rods`, in that order; and (b) any other key that `[fuel.<type>]` (Table 13) names for any type, after them, in the order in which the table first names them. No other key of a record is a descriptor. So a later library with a fourth descriptor needs one `[fuel.<type>]` entry that names the new key, and no change to the tool.
2. **One set of names.** The tool uses the data file's names for descriptors; `[fuel.<type>]` uses the same names (Table 13), so no name map is needed.
3. **Values.** For each fresh type of the problem and each descriptor, the value comes from the data file when the data file gives a number, and otherwise from `[fuel.<type>]`. A value that is null or absent in both is missing. A toybwr 2.0.0 data file has no descriptors, so Table 13 then supplies them all. A value that is neither a number nor null (for example text, or true or false) is an error (E12 (e)).
4. **Cross-check.** Where the data file and `[fuel.<type>]` both give a number for the same fresh type of the problem and the same descriptor, they must be equal (E12 (b)).
5. **Which descriptors are kept.** Only the fresh types of the problem matter; burned fuel needs no descriptors. A descriptor is kept when every fresh type of the problem has a value for it, after item 3. It is dropped when it is missing for any of them, and [F-0003] when it has the same value for every one of them, because it then cannot tell the types apart and has no range to scale by. For example, with only the library types that have Gd, `n_gd_rods` is 12 for every type and is dropped.
6. **Order.** The kept descriptors keep the order of item 1. On the default problem the kept descriptors are therefore `enrichment_wt_pct` then `n_gd_rods` (`gd2o3_wt_pct` is null for A and B, so it is dropped), which is revision 2's (U, Gd) order.
7. **[F-0003] Every fresh type must be reachable.** With two or more fresh types of the problem, no two of them may have the same value in every kept descriptor, because the snap could then never load one of them (E12 (c)). The message names the types and suggests giving the missing values in `[fuel.<type>]`.
8. **Shown, never silent.** `python -m gatool check` prints the kept descriptors with each fresh type's values and where each value came from (data file or table), and the dropped descriptors with their reasons (missing for the named types, or [F-0003] one value for every type). Every run file records the same table in the resolved configuration.
9. Only the CP genome uses descriptors. With the reference genome, items 3 to 7 and E12 (a), (b), (c) and (e) do not apply."

> **For Pete to decide: [F-0003]**, with F-0019 and F-0026 (one question). It concerns Section 6.3 items 5 and 7, Section 6.4 items 2 and 10, and E12 (a) and (c).
> - **Option 1 (my recommendation, written in above).** Drop a descriptor that has one value over the fresh types of the problem. Allow a problem with one fresh type for both genomes: the CP fresh gene has no values and every fresh location gets that type; the reference genome draws the "change fresh type" move again among the other five moves. E12 (a) applies only with two or more fresh types (one type needs no descriptor). Refuse two or more fresh types that the kept descriptors cannot tell apart (E12 (c)).
> - **Option 2.** As option 1, but a problem with fewer than two fresh types is refused for every genome (E14 is extended to say so). Section 6.4 items 2 and 10 are then not needed.
> - **Option 3.** Keep a one-value descriptor, with a range of 1 (no scaling): it carries no information but changes nothing. Otherwise as option 1.
> - **Effect on the default problem:** none under any option (two types, two descriptors with two values each).

### 3.4 Section 6 (add Section 6.4, "The Fresh Genes")
"**Reference genome.**
1. **Fresh-type genes.** Each fresh-type gene is an integer in [0, number of fresh types of the problem), naming a fresh type of the problem in data-file order. The 'change fresh type' move chooses uniformly among the other fresh types of the problem. On the default problem this is revision 2's rule, with the same random draws.
2. **[F-0003] One fresh type.** With a single fresh type of the problem, every fresh-type gene is 0. When the mutation draws the 'change fresh type' move, it draws again, uniformly among the other five moves. This changes the random numbers only for problems with one fresh type; the default problem (two types) keeps its draws.

**CP genome.** With D kept descriptors (Section 6.3), the fresh part of each CP gene is D numbers, one per kept descriptor, in the order of Section 6.3, item 6.

3. **Random numbers.** Wherever revision 2 draws the U values and then the Gd values, the tool draws descriptor 1, then descriptor 2, and so on.
4. **Bounds.** Descriptor j is drawn and clipped in [lo_j, hi_j], its minimum and maximum over the fresh types of the problem.
5. **Scaling.** For the snap and the never-silent step, each value is scaled to (x − lo_j) / (hi_j − lo_j), so every descriptor spans [0, 1] whatever its unit.
6. **Snap.** A fresh location gets the fresh type of the problem nearest to its D values in the scaled space (Euclidean distance). [F-0009] Ties go to the cheaper type (cost from the data file), then to the earlier type in data-file order. Two distances tie only when the computed numbers are exactly equal; there is no tolerance. The type's own descriptor values are written back into the gene, as in revision 2.
7. **Mutation.** The Gaussian step of each descriptor has standard deviation `cp.sig_fresh` times its range (hi_j − lo_j), unchanged in meaning (Table 8). The never-silent step on a fresh location switches it to the nearest other fresh type of the problem in the scaled space, so the loading changes at the first draw; [F-0009] ties are broken as for the snap (item 6).
8. **Crossover and the SPE debut** act on each descriptor as revision 2 acts on each of (U, Gd).
9. **The run file** records the fresh part of each gene under the descriptor names, and each fresh location's type by name (Section 8.2, item 1).
10. **[F-0003] One fresh type.** With a single fresh type of the problem, every descriptor is dropped (Section 6.3, item 5), the CP fresh gene has no values, and every fresh location gets that type. The fresh gene group then has nothing to change: the never-silent mutation and the SPE debut skip it, and an SPE schedule whose first stage opens only `fresh` is refused (E4).
11. **The defaults stay exact.** On the default problem the kept descriptors are `enrichment_wt_pct` then `n_gd_rods`, with A = (4.2, 8) and B = (3.6, 5), whether they come from a toybwr 2.1.0 data file or from Table 13 (a toybwr 2.0.0 data file, which has no descriptors). These are revision 2's (U, Gd) values, bounds and order, and item 3 keeps the random draws in revision 2's order. With two types, ties (items 6 and 7) are decided exactly as in revision 2. Therefore every preset and every stored-seed comparison gives the same numbers as revision 2. The developers test this bit for bit (Section 9.1)."

> **For Pete to decide: [F-0009]**, ties in Section 6.4 items 6 and 7. Revision 2 gives a tie rule for the snap ("ties to the cheaper") but none for the never-silent step, which needs one once there are three or more types.
> - **Option 1 (my recommendation, written in above).** The step breaks ties as the snap does: the cheaper type, then the earlier type in data-file order. A tie means exact equality of the computed distances. Consequence: a point that lies exactly midway in plain arithmetic can go to either type, decided by the last digit of the computer's arithmetic (in one check, the midpoint of two types went to the dearer one). This keeps the presets exact.
> - **Option 2.** The step breaks ties by data-file order only (the prototype's rule); the snap keeps "cheaper, then data-file order". Exact equality as in option 1.
> - **Option 3.** A small tolerance (for example a relative 10⁻¹²) for both the snap and the step, so that near-ties also go to the cheaper type. It must not change the A and B presets; the developers would have to show that.

### 3.5 Section 5.5, Table 8, `cp.sig_fresh` (replace the meaning)
"Mutation standard deviation of each kept fresh-design descriptor, as a share of its range over the fresh types of the problem (Section 6.4, item 7)."

### 3.6 Section 6, Table 13 (replace)
"**Table 13.** `[fuel.<type>]`: the tool's own descriptor table. It supplies values the data file lacks (Section 6.3, item 3) and can name further descriptors (Section 6.3, item 1). Its default rows reproduce revision 2's A and B; the user may add types and descriptors.

| Type | `enrichment_wt_pct` | `n_gd_rods` |
|---|---|---|
| A | 4.2 | 8 |
| B | 3.6 | 5 |

Revision 2 called these two descriptors `u235_wt` and `n_gd`; revision 3 uses the data file's names so that the cross-check (Section 6.3, item 4) compares like with like. The old names are refused (E6) with a message that gives the new ones, so that an old file cannot add them as two extra descriptors. A `[fuel.<type>]` table that the user gives for a type that is not in the data file is an unknown parameter (E6); a default row for such a type is ignored."

### 3.7 Section 7.2, E12 (replace)

| Code | Condition | Reason |
|---|---|---|
| E12 | With `cp`: (a) [F-0003] with two or more fresh types of the problem, a fresh type has no descriptor value after Section 6.3, item 3; (b) a `[fuel.<type>]` value differs from the data file's value for the same type and descriptor; (c) [F-0003] two or more fresh types of the problem have the same value in every kept descriptor; (e) a descriptor value that is neither a number nor null. With `spe`: (d) `spe.frozen_design` is not a fuel type of the data file | The CP genome needs a descriptor point for every fresh type, and each type must be reachable by the snap |

Source for Section 3: AC-4, AC-3, AC-8, AC-2, spec rev 2 Section 6 ("the CP fresh gene then carries one number per descriptor"; "checks that they agree with its own table where both exist"), UC-004 (the Gd-only example), toybwr 2.1.0 (the three descriptor keys and their order, `toybwr.checks.DESCRIPTOR_KEYS`), F-0003, F-0008, F-0009, F-0019, F-0024, F-0026.

## 4. Topic (c): merged into Section 3 (version 2)

Version 1's Sections 4.1, 4.2 and 4.3 are now Sections 3.3, 3.6 and 3.7; version 1's Sections 3.3, 3.4 and 3.5 are now Sections 3.4, 3.5 and 3.3 item 5 with 3.4 item 10. I keep this heading so that the later section numbers do not move.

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

1. **Seed states.** Before any seed starts, the tool gives every seed whose files are in the output folder exactly one of five states. 'This run' means this configuration's hash and this run's model identifier.
   - **complete**: `run_seed<k>.json` can be read, carries this run's hash and identifier, and `run_seed<k>.txt` is in the folder;
   - **foreign**: `run_seed<k>.json` can be read but carries another configuration hash or another model identifier;
   - **unreadable**: `run_seed<k>.json` is in the folder but cannot be read;
   - **partial**: either there is no `run_seed<k>.json` but another file of the seed is there (its text file, a temporary file the tool left while writing, or an error file from a failed worker, Section 8.2 item 4), or `run_seed<k>.json` belongs to this run but `run_seed<k>.txt` is missing;
   - **absent**: the folder holds no file of the seed.
2. **Other runs' results are never touched.** If any seed in the folder is foreign or unreadable, the tool stops with E9 and exit code 2, before any seed starts, and changes nothing in the folder. It checks every `run_seed<k>.json` in the folder, not only the seeds of this command.
3. **A complete seed is skipped.** The tool prints one line per skipped seed and does not run it again.
4. **A partial seed is run again from scratch.** The tool removes that seed's files and runs the seed from its start; the seed's result is the same as in an unbroken run, because each seed depends only on its own number (Section 8.3, item 6).
5. **An absent seed of this command runs.**
6. **More seeds.** Seeds may be added to a folder with the same configuration (the hash leaves out `run.seeds`, `run.workers` and `run.out`, as in revision 2).
7. **[F-0015] The summary** is rewritten at the end of every run over every complete seed in the folder. It gives the wall time of the last command, labelled 'wall time of the last command', and the total compute time, the sum of the run times `time_s` of the seeds it covers. Each run file keeps its own seed's run time.
8. **[F-0014] A resume after a code change** is not refused and gives no warning. Each run file records the `gatool` version and the git commit that made it (Section 8.2, item 1), so a folder that mixes code versions can be found from its files. The long runs of Section 10.3 are protected by the developers' numerics freeze and by a check that every run file of a block carries the frozen commit.
9. **What may differ.** A resumed run's files equal an unbroken run's, except the run-time fields (`time_s` per seed and the summary's times) and the git commit, if the code was committed between the two commands."

> **For Pete to decide: [F-0015]**, Section 8.4 item 7 (and Section 8.2 item 2, which names "the wall time"). After a resume, "the wall time" of a configuration has no single meaning.
> - **Option 1.** The sum of the wall times of every command that ran seeds into the folder (the tool keeps a small record of each command in the folder).
> - **Option 2 (my recommendation, written in above).** The wall time of the last command, labelled so, and the total compute time as the sum of the per-seed run times. No new file is needed, and the performance report quotes the total compute time.
> - **Option 3.** A wall time only for a configuration run in one command; a resumed configuration is marked and shows none.

> **For Pete to decide: [F-0014]**, Section 8.4 item 8. If the code changes between two commands into one folder, the folder holds seeds made by two code versions.
> - **Option 1.** Refuse: E9 also compares the `gatool` version or git commit.
> - **Option 2.** Warn (a new warning) and go on.
> - **Option 3 (my recommendation, written in above).** Allow; each run file records its commit. Refusing would also stop a resume after a fix to documentation or tests, which cannot change a number; the long runs are covered by the freeze and the per-file commit check.

### 7.2 Section 7.2, E9 (replace the condition)
"E9: The output folder holds a foreign or an unreadable seed result (Section 8.4, item 1): a `run_seed<k>.json` with a different configuration hash or a different model identifier, or one that cannot be read. The tool changes nothing in the folder."

Source: brief constraint ("Long runs run in the cloud right away"), milestone plan M3.3, the dispatch topic (f), spec rev 2 E9 (the model identifier was already in E9's condition; the prototype checked only the hash, F-0004), F-0023 (one set of seed states), F-0014, F-0015.

## 8. Topic (g): per-type fresh counts in run files, summaries and compare

### 8.1 Section 8.2 (replace items 1 to 3 where they name the fresh count; add the rules)
"- **Run files:** the reported and the fittest design each carry `n_fresh_by_type`, one count for every fresh type of the problem, in data-file order, zeros included; the counts sum to the design's fresh count. Burned-only types (for example A and B under a selection without them) are not listed.
- **Summary:** the mean, standard deviation, minimum and maximum over seeds of each type's count (`n_fresh_<type>`), one per fresh type of the problem.
- **Compare:** one column per fresh type, over every type that any listed configuration has, in order of first appearance; a configuration without that type shows 0.
- **Stored module runs** (`multiseed_summary.json` written by `benchmarks/run_*.py`, which give `n_A` and `n_B`): compare reads `n_fresh_by_type` if a row has it; otherwise every key `n_<name>` whose name begins with a capital letter is a per-type count. The counts must sum to the row's `n_fresh`; if they do not, compare stops with exit code 2 and names the folder and seed. So the stored A and B results compare as before, and a later stored run with other types needs no change to the tool."

Source: AC-4 ("result files and tables give one fresh count per type"), UC-004, UC-005, README §4 "Generality" (compare's stored-run reader assumes A and B; added by the Checker).

## 9. Topic (h): designs at the EFPD cap (added; from F-0002) [F-0025]

### 9.1 Section 8.2 (add to item 1, per design)
"... settling residual, and two flags for the cycle length. `efpd_beyond_window` is true when the hot all-rods-out (ARO) k-eff at the last depletion state is still at or above the toy model's critical target, so that the model extrapolated the cycle length past the end of its depletion window. `efpd_at_cap` is true when the cycle length equals the cap, the longest cycle the model reports (the end of the window plus two depletion steps). At the cap, the EFPD and the cost per EFPD are neither values nor bounds: as `toybwr` states, the design is still above the target k-eff at the last depletion state, so its true cycle length is at least the exposure of that state and can be below or above the cap; designs at the cap must not be ranked by cycle length. The toy model sets the window per problem: at toybwr 2.1.0, 7 steps (window 684.78 EFPD, cap 880.43 EFPD) on the default problem and on a selection of A and B only, and 11 steps (window 1076.09 EFPD, cap 1271.74 EFPD) on a selection that holds a library type. The tool takes the window and the cap from the model it built and fixes neither; the run file records both values in EFPD."

### 9.2 Section 8.2 (add to items 2 and 3)
"The summary and the compare table give, per configuration, how many reported designs have `efpd_beyond_window` and how many have `efpd_at_cap`, and mark each such design in the per-seed lines."

Source: F-0002 (Expected: "how the tool reports a design whose EFPD is at the cap (for example a count per run and a flag on the reported design)"), toybwr 2.1.0 at commit 119ea0c (release notes, "Known limitations": a cycle length at the cap is not a lower bound; manual Sections 4.6 and 4.7), F-0038. This is an output that rev 2 does not list, so I put it here for Pete to see. It changes no fitness and no result.

> **For Pete to decide: [F-0025]**, topic (h) as a new output. No acceptance criterion asks for it; its source is F-0002, a team finding.
> - **Option 1 (my recommendation, written above).** Accept Sections 9.1 and 9.2 as written. The 560- and 764-bundle reference patterns are at the cap on the default problem, so designs in the 10-seed runs may be too, and without the flags the report could rank them by a cycle length that toybwr says not to rank by.
> - **Option 2.** Decline: no flags or counts; the verification report discusses the cap in its text.
> - **Option 3.** The flags and the window and cap values in the run files only, without counts or marks in the summary and the compare table.

## 10. Topic (i): the feasibility count (added; from README §4)

### 10.1 Section 8.2, item 1, history (replace "feasibility count")
"... the feasibility count (the number of designs in the generation with no PBPR excess in any state up to the target and an SDM at or above SDM_min, that is, within both limits of Table 4) ..."

Source: AC-9 (README §4 "Hard-coded values", added by the Checker: the prototype counted f_pbpr = 0, f_sdm = 0 and f_k < 1e-3, a criterion the spec does not state). I dropped the criticality term because Table 4 gives `k` no limit; the count now follows the figures that have one. No stored result uses this count.

## 11. Smaller consequential changes

1. **Section 8.1** (add to the command list): `python -m gatool run --preset cpga --fresh-types E45G4,E46G4,E47G4 --core 560` and, in the TOML example, `[fuel]` with `fresh_types = ["E45G4", "E46G4", "E47G4"]`. Source: AC-5.
2. **Section 8.2, item 4** (add): "**Failed seeds:** an error inside one seed's process is written to `run_seed<k>.error.txt` with its traceback; the other seeds go on; the summary covers the complete seeds; the tool ends with exit code 1 and names the failed seeds. A failed seed is partial, so the next run of the same command runs it again (Section 8.4)." Source: AC-9 (README §4 "Error handling": a worker exception ended the run with a traceback).
3. **Section 8.3** (add tests): "8. **Selection:** every valid combination runs the short configuration with a selection of library types on each core, with regions and reference state from the default model and the model's own depletion window; `["A", "B"]` given explicitly carries a selection part in its identifier; E13 to E16 each refused. 9. **Descriptors:** a synthetic library with three descriptors runs; on a toybwr 2.1.0 data file the default problem keeps exactly `enrichment_wt_pct` and `n_gd_rods`, and no other key of a record becomes a descriptor; a key named only in `[fuel.<type>]` is added; a missing descriptor and [F-0003] a one-value descriptor are dropped and shown; a cross-check conflict is E12. 10. **Resume:** a run stopped part-way and repeated into the same folder gives the same run files as an unbroken run, except the fields of Section 8.4, item 9; each of the five seed states is met (a partial seed includes one whose JSON file belongs to the run but whose text file is missing); E9 refuses a foreign and an unreadable seed and leaves the folder unchanged. 11. **Cap flags:** a design whose cycle length reaches the cap carries both flags, and the summary counts it; the recorded window and cap follow the model's window (7 and 11 steps)." Source: AC-2, AC-4, AC-5, Section 8.4.
4. **Section 9.1** (add): "Where the tool's runs use a model identifier other than the stored results' `bwr-toy-2.0.0+data.4b40e548443b` (toybwr 2.1.0 on main), the developers first run one seed of each preset on both versions; only if every preset gives bit-identical results may the statistical match compare across the two identifiers. W1 and the run file's verified flag then treat the stored results as results under that identifier too. The compare command still refuses mixed identifiers." Source: F-0001 (decision #7, option 2), F-0020.
