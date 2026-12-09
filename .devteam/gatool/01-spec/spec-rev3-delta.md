---
id: SPEC-REV3-DELTA
type: spec-behaviour
author_role: architect
milestone: M2
version: 5
status: draft
owner: customer
inputs: [BRIEF-001, UC-001, docs/gatool/spec.md rev 2, .quickdev/gatool/bundle, decisions #6 to #14, PLAN-MS-001 v6, D-0004, D-0005, F-0001, F-0002, F-0003, F-0008, F-0009, F-0014, F-0015, F-0019, F-0023, F-0024, F-0025, F-0026, F-0029, F-0030, F-0038, F-0043, F-0050, F-0051, F-0053, F-0054, F-0055, F-0056, F-0062, F-0064, F-0065, F-0066, F-0073, F-0074, F-0076, F-0081, REV-M2-spec v3, BN-M3.4, BN-M3.5, CALC extrapolation_exposure, CALC loading_gene, toybwr 2.1.0 on main (PR 19, merge b1a28ca; `toybwr/` identical to commit 119ea0c; M3.2 evidence at 2a4b439), NOTE-TOYBWR-220 (with its 2026-12-09 03:41Z update), toybwr 2.2.0 code on branch claude/project-thread-xhmbvl at 0aa00f4 and 433a6d5 (read only; not released)]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, technical-writer, release-manager]
---
# Spec revision 3: changes to `docs/gatool/spec.md` revision 2

## 0. How to read this delta

1. This file lists every change I propose to the approved spec, revision 2. Each change names the section it replaces or adds to, gives the new text, and names its source. I have not edited `docs/gatool/spec.md`; the Team Lead applies this delta only after Pete confirms it (check-in 1, part 2).
2. Sources are cited as: **AC-n** (brief acceptance criteria), **D6** to **D14** (customer decisions #6 to #14 of the decision log), **D7** (customer decision #7: the brief's readings of open questions 1 to 4 approved), **OQ-n** (the brief's open question n, as approved by D7), **F-n** (a finding), **README §4** (the quick-dev bundle's shortcut register, which AC-9 asks to settle).
3. D6, verbatim: "These types should be available for selection, but for any problem, the user should be able to specify what types are available for consideration on a problem specific basis". Pete's check-in 1 answers (D8 to D14) are quoted where they are used, and listed in Section 1 (spec Section 12, items 8 to 12).
4. Topics (a) to (g) are the ones the M2 dispatch asked for. Topics (h) and (i) are two smaller changes that follow from F-0002 and from README §4; I list them so that nothing reaches the spec without Pete seeing it. Topic (h) now follows Pete's decisions #12 and #14.
5. **Pete's answers and the three open points.** Version 3 had five points for Pete. He answered all of them at check-in 1, part 1 (decisions #8 to #14), and I wrote each answer into the text, marked with its decision number in square brackets, for example **[D8]**. Three points are open now, at check-in 1, part 2. For each, I wrote the recommended option into the text, marked with its finding number, and put the options in a box headed "For Pete to decide":
   - **[F-0055]** whether a loading in the GA configuration overrides the data file's (box after Section 3.3);
   - **[F-0050]** which CP gene is the default, and how its first generation is drawn (box after Section 3.4);
   - **[F-0053]** how the `specpga` preset is verified now that toybwr 2.2.0 changes its runs (box after Section 11).
   The table below lists what Pete is asked now.
6. **toybwr 2.2.0 names.** toybwr 2.2.0 adds the assembly loadings and the extrapolation of the cycle length. Its code is written and pushed on its own branch (commit 0aa00f4, with documentation on top at 433a6d5), but it is not released on main yet. I checked every name this delta uses against that code. They are final, as proposed: the data-file keys `u235_kg_per_m` and `gd2o3_kg_per_m`, the method `ToyBWR.fuel_loadings`, and the per-design outputs `L_extrapolated` (true when the cycle length was extrapolated) and `L_extrap_efpd` (how far past the window). toybwr 2.2.0 has no upper limit on the extrapolation. The developers check the released code again when it reaches main (milestone M4.1d); if it differs, they stop and re-plan.
7. Terms used below:
   - **Fresh type of the problem**: a fuel type that the GA may load as fresh fuel in this run. Without a selection these are the types of the data file's fresh inventory (A and B in every released file); with a selection they are the selected types.
   - **Selection**: the list of fresh types the user allows for one problem (`fuel.fresh_types`). It maps to toybwr 2.1.0's `ToyBWR(path, fresh_types=...)`. A list given explicitly is always a selection, even `["A", "B"]` (Section 6.2, item 4).
   - **Default model**: `ToyBWR(path)` built with no selection. It always has the data file's reference pattern.
   - **Descriptor**: a number that describes a fuel type's design: its U-235 enrichment (`enrichment_wt_pct`), its Gd2O3 concentration (`gd2o3_wt_pct`) or its number of Gd rods (`n_gd_rods`). The tool reads and records descriptors (Section 6.3, item 1); since decision #13 they set no gene, except the presets' old gene.
   - **Assembly loading**: the mass of U-235, and the mass of Gd2O3, in one fuel assembly per metre of its active height, in kg/m (Section 6.3, item 2). It describes the assembly as a whole, whatever its enrichment, Gd concentration and Gd rod count.
   - **Loading gene**: the CP genome's fresh gene since decision #13: two numbers per fresh location, the assembly's U-235 and Gd2O3 loadings (Section 6.4).
   - **Old gene**: revision 2's CP fresh gene, (`enrichment_wt_pct`, `n_gd_rods`), kept for the `cpga` and `specpga` presets (Section 6.4, item 10).
   - **Library-wide scale**: the loading gene's bounds and scale, taken over every fuel type of the data file, never over the selection, so that a gene value means the same assembly loading in every problem built from that data file.
   - **Data-file order**: the order in which the types appear in the data file's `fuel_types` section.
   - **Snap**: the CP decoder's step that turns a gene into a loading: each moved bundle is placed ("snapped") in a location, and each fresh location gets the fresh type of the problem nearest to its two gene values (for the loading gene, the type with the closest loadings).
   - **Snap order**: the order in which the CP decoder places the burned bundles of cycle 2 in the snap. The decoder takes it from those bundles' state at the end of cycle 1 (their exposures and k-inf), so it follows from the CP reference state (Section 6.2, item 2).
   - **Depletion window**: the exposure range over which the toy model follows a cycle, `n_steps` steps of `dE` GWd/t. The toy model sets it for each problem (Section 6.2, item 6).
   - **Extrapolated cycle length**: a cycle length that the toy model estimates past the end of its depletion window, because the core is still supercritical (hot all-rods-out k-eff at or above the critical target) at the last depletion state (Section 9).
   - **Linear-reactivity assumption**: the assumption that core reactivity falls linearly with exposure near the end of a cycle, so the cycle length past the last computed state can be estimated from a slope.
   - **Old cap**: toybwr 2.1.0's upper limit on the extrapolated cycle length, two depletion steps past the end of the window (880.43 EFPD on the default problem). toybwr 2.2.0 has no cap. The old cap still matters for one reason: a cycle length below it is the same in 2.1.0 and 2.2.0, and one at it changes (Sections 9 and 11).
   - **Pickable fresh type**: a fresh type of the problem that the snap can load. A fresh type is not pickable when another fresh type of the problem has exactly the same two gene values and is preferred by the tie rule (Section 6.4, item 7).
   - **Even first-generation draw** [F-0050]: where the loading gene is drawn from scratch, the tool first draws a fuel type, each pickable fresh type of the problem being equally likely, and then sets the two genes to that type's loadings (Section 6.4, item 2).
8. **Changes in version 2.** The descriptor and fresh-gene rules are gathered in one place (Section 3, with the reason in Section 3.0; old Section 4 is merged into it). The resume rules use five named seed states (Section 7, F-0023). Topic (h) follows the toybwr change at commit 119ea0c and toybwr's own wording for a cycle length at the cap (Section 9, F-0038). Every point for Pete is marked, with options (item 5).
9. **Changes in version 3.** Two source lines only; no proposed text and no point for Pete changed. Section 2.3's source line adds AC-1 and revision 2 Section 5.2 for the per-core normalizations of item 2 (c) (F-0043). Section 2.4's source line no longer says that toybwr 2.0.0 may still be on main: toybwr 2.1.0 is on main since 2026-12-09 (PR 19), and E16 stays as a guard for a toybwr older than 2.1.0.
10. **Changes in version 4 (dispatch D-0004).** Pete's check-in 1 answers are written in:
    - **D8** (F-0009, option 1): ties in the never-silent fresh step break as the snap does; the same rule applies to the loading snap (Section 3.4, items 5 and 6).
    - **D9** (F-0014, option 3): a resume after a code change is allowed (Section 7.1, item 8).
    - **D10** (F-0015, option 2): the summary's two times (Section 7.1, item 7).
    - **D11 and D13** (F-0003, with F-0019 and F-0026; option 1 declined): Section 3 is rewritten. Descriptors are read and recorded, never dropped, and set no gene. The CP fresh gene is the assembly loading gene, with a library-wide scale and loadings from the toybwr data file or `[fuel.<type>]`; a one-type problem keeps its genes and skips the fresh mutation; two fresh types with the same loadings give a new warning, W6, in place of the refusal E12 (c); the `cpga` and `specpga` presets keep the old gene, pinned to (`enrichment_wt_pct`, `n_gd_rods`) (F-0054); a new error, E17, keeps the old gene to problems without a selection.
    - **D12 and D14** (F-0025): topic (h) is rewritten for toybwr 2.2.0's linear extrapolation of the cycle length (Section 9).
    - **New open point [F-0050]**: the default CP gene outside the two presets (box after Section 3.4).
    - Section 11 item 4: the F-0001 identity check now compares toybwr 2.0.0 with the frozen toybwr version (2.2.0 or later), on the presets' old gene.
11. **Changes in version 5 (dispatch D-0005).** No answer of Pete's changed. The changes follow the two prototypes (M3.4: `specpga` reaches toybwr 2.1.0's cap; M3.5: the loading gene's first generation leans to fuel A on the default problem) and the toybwr 2.2.0 code:
    - **[F-0055]** (with F-0073): a loading in `[fuel.<type>]` now replaces the data file's value, with a new warning W7, as decision #13 was put to Pete; descriptors keep the cross-check E12 (b). The fill-only reading of version 4 is the alternative in a box (Sections 3.3, 3.6, 3.7).
    - **[F-0050]** (with F-0064): the box after Section 3.4 holds the question as it is put to Pete now (options A, B, C and an add-on). The text is written to option A: the loading gene is the default, with an even first-generation draw (Section 6.4, items 1 and 2).
    - **[F-0053]** (with F-0062): Section 11 item 4 says what the developers check at the freeze, now that toybwr 2.2.0 changes `specpga`'s runs, with a box for `specpga` (options 1, 2, 3; written to option 1).
    - toybwr 2.2.0's names are final and it has no cap (item 6): the provisional marks, the k-eff fallback for the flag and every cap branch are gone (Sections 3.3, 3.6, 9.3, 9.4, 11). On a toybwr before 2.2.0, which gives no flag, the flag is recorded as not known (Section 9.3; F-0081).
    - Section 9.1 states toybwr's measured accuracy of the extrapolation and what it does to the tool's fitness (F-0056, F-0074).
    - F-0065: the default frozen SPE design is the first *pickable* fresh type, and W6 also names a frozen design that the snap cannot load (Sections 3.4 items 7 and 8, 3.7, 5.1).
    - F-0076: E17 is in the table below and has its source in Section 3's source line.

### What Pete is asked now (check-in 1, part 2)

| # | Item | Where | Options | My recommendation |
|---|---|---|---|---|
| 1 | **Confirm the delta as a whole, and the new wording of AC-4** (F-0051). Topics (a) to (i), with his check-in 1 answers written in: **[D8]** never-silent step ties as the snap, exact equality, also for the loading snap; **[D9]** a resume after a code change is allowed, each run file records its code version; **[D10]** the summary gives the last command's wall time, labelled, and the total compute time; **[D11, D13]** the assembly loading gene (U-235 and Gd2O3 in kg/m, library-wide scale, snap to the closest loadings, loadings from the toybwr data file, one-type problems keep their genes, identical loadings warn), descriptors recorded and never dropped, the presets keep the old gene; **[D12, D14]** toybwr's linear extrapolation of the cycle length used unchanged, and every extrapolated cycle length flagged and counted. Four points to confirm with it: **(a) [F-0055]** a loading in the GA configuration (`[fuel.<type>]`) replaces the data file's value for that type, with a warning (W7) that shows both values, and the run file records the source "table"; **(b)** the old gene is allowed only without a fuel selection (new error **E17**; for example `--preset cpga --fresh-types A,B` is refused); **(c)** toybwr 2.2.0's extrapolation has no upper limit: every extrapolated cycle length is flagged and counted, and there is no cap; **(d)** the amended AC-4, in the wording of check-in 1 part 2, which goes into brief version 2 | Sections 1 to 11; the answers in Sections 3, 7.1 and 9; (a) Sections 3.3 and 3.6 and the box after 3.3; (b) Sections 3.4 item 10 and 3.7; (c) Section 9 | Confirm, or change named items. For (a), the alternative is version 4's narrower rule: the table only fills what the data file lacks, and a different value stops the run (box after Section 3.3) | Confirm, with (a) as written |
| 2 | **[F-0050]** (with F-0064): which CP gene is the default, and so what the AC-6 matrix runs | Section 3.4 (spec Section 6.4, items 1 and 2), Section 3.5 (Table 8, `cp.fresh_gene`), Section 3.8 (Table 11); box after Section 3.4 | **A**: the loading gene is the default for every `cp` run, with an even first-generation draw over the problem's fresh types; the `cpga` and `specpga` presets keep the old gene. If the prototype test of the draw (10 seeds) does not bring `cp` level with the old gene on the 240 core, B applies instead, and he is told at the M3 go-ahead. **B**: the old gene is the default without a fuel selection, the loading gene with one. **C**: the loading gene is the default as in version 4, without the even draw; the report states the gap. **Add-on** (yes or no, with any option): also run `cp` and `cp+spe` with the old gene on the 560 and 764 cores (40 more seeds, about 2 hours) | A ("A if the test passes, otherwise B"); add-on: no |
| 3 | **[F-0053]**: how the `specpga` preset is verified, now that toybwr 2.2.0 changes its runs | Section 11 item 4 and the box after it | **1**: the final tool reproduces all 10 stored `specpga` runs bit for bit on toybwr 2.1.0 (which still has the cap); on the frozen version its 10 seeds are reported as the new `specpga` baseline, with the comparison against the stored results shown and the extrapolated designs counted; brief version 2 adds a clause to AC-3. **2**: run `specpga`'s statistical match (AC-3) on the frozen version with no exact check, and report a failure as toybwr's change. **3**: ask the toybwr team for a switch that turns the extrapolation off, and verify `specpga` with it off | 1 |

## 1. Status line and Section 12 (Pete's decisions)

**Replace the status line's first sentence with:** "Status: revision 3, draft for Pete's confirmation. Revision 2 was approved by Pete (2026-12-08). Revision 3 adds the per-problem choice of fresh fuel types (Section 6.2), fuel data read from the data file and recorded (Section 6.3), the CP genome's assembly loading gene, with revision 2's gene kept for the `cpga` and `specpga` presets (Section 6.4), the default frozen SPE design under a selection (Table 10), the batch-map repair rule used when the twice-burned periphery is off (Section 5.3), resumable runs (Section 8.4), per-type fresh counts in every output (Section 8.2), flags on extrapolated cycle lengths (Section 8.2) and the stated feasibility criterion (Section 8.2)."

**Add to Section 12:**
"6. Fuel types (2026-12-08, decision #6): 'These types should be available for selection, but for any problem, the user should be able to specify what types are available for consideration on a problem specific basis'.
7. Dev-team start (2026-12-08, decision #7): the toy model version for the 10-seed runs is whatever `toybwr` is on main when the runs start; the CP reference state always comes from the default model; `spe.frozen_design` defaults to the first selected type in data-file order; the batch-map repair rule of the prototype is kept and documented. The preset match may compare across model identifiers only after a one-seed check per preset shows bit-identical results on both versions (F-0001, option 2).
8. Ties (2026-12-09, decision #8): the never-silent fresh step breaks ties as the snap does, the cheaper type, then the earlier type in data-file order, and a tie is exact equality of the computed distances. Pete: 'This sounds reasonable to me, approved as recommended.'
9. A resume after a code change (2026-12-09, decision #9) is allowed; each run file records its code version. Pete: 'Yes'.
10. The summary's times (2026-12-09, decision #10): the wall time of the last command, labelled so, and the total compute time. Pete: 'Yes'.
11. The CP fresh gene (2026-12-09, decisions #11 and #13). Pete declined dropping descriptors ('Rather than dropping descriptors can we clarify descriptors?') and described the genes he wants: 'in my mind these U and Gd genes represented a kind of total U235 and total Gd in the assembly' ... 'Perhaps we need an input when we call these libraries that calculates these U and Gd values as the assembly loading or a quantity that is representative of the load (like kg/m of height or something). that way the snapping will be the assembly design that gives the closest masses.' He chose the option put to him: 'OK, let's do Option A'. So the CP fresh gene is the assembly U-235 and Gd2O3 loading in kg/m, scaled over the whole library, with loadings from the toybwr data file and the tool's own table; one-type problems keep their genes; identical loadings warn; the `cpga` and `specpga` presets keep revision 2's gene (Sections 6.3 and 6.4).
12. Extrapolated cycle lengths (2026-12-09, decisions #12 and #14). Pete: 'if the reactor remains supercritical at the end of the depletion steps, a linear extrapolation is used to estimate the cycle energy so that we have differentiation in the fitness evaluation without performing exhaustive depletion calculations for candidates or individuals that we know are far from the desired cycle energy.' He chose 'Flag, and ask for extrapolation'. `toybwr` 2.2.0 provides the extrapolation; the tool uses it and flags each extrapolated cycle length (Section 8.2)."

Source: D6 to D14, F-0001.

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
6. **The depletion window follows the problem.** `toybwr` sets the depletion window of each problem, and the tool reads it from the model (Section 8.2, item 1). At toybwr 2.1.0, a selection that holds at least one library type depletes 11 steps instead of the data file's 7, so its depletion window ends at 1076.09 EFPD instead of 684.78 EFPD (Section 9 covers cycle lengths past the window); the default problem and a selection of A and B only keep 7 steps. Each evaluation under an 11-step window costs up to about 1.5 times as much."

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

## 3. Topics (b) and (c): fuel data and the fresh genes, in one place

### 3.0 Why these rules are gathered here
Revision 2's Section 6 was written when the toy model had two fuel types and the CP genome two descriptors. toybwr 2.1.0 has 42 types, three descriptor keys, null values and per-problem selections, and versions 2 and 3 of this delta answered the questions that followed (which keys are descriptors, which are kept, one value, one type, ties) in one place, Sections 6.3 and 6.4. Pete answered the open ones at check-in 1 (decisions #11 and #13) with a different gene. He declined dropping descriptors and described the CP genes as "a kind of total U235 and total Gd in the assembly, which could correspond to different fuel types", so that "the snapping will be the assembly design that gives the closest masses". Version 4 therefore:
- keeps descriptors as recorded data that set no gene (Section 6.3, item 1), so nothing is dropped;
- makes the CP fresh gene two assembly loadings with a scale over the whole library (Sections 6.3 and 6.4), so a selection or a later type never changes a gene's meaning;
- keeps revision 2's gene, pinned, for the two presets whose stored results it reproduces (Section 6.4, item 10).
The rules stay in one place: new spec Section 6.3 (fuel data) and Section 6.4 (fresh genes), below. Tables 1, 8, 11, 12, 13 and the errors and warnings only point to them.

### 3.1 Table 1, CP genome row, "What it sets" (replace the first clause)
"One gene per quarter-core location: (Δr, Δθ, two fresh-design values: the assembly U-235 and Gd2O3 loadings, or revision 2's enrichment and Gd-rod count in the `cpga` and `specpga` presets; Section 6.4), plus D_max; ..." (rest unchanged).

### 3.2 Section 6, Table 12 (replace the "In the tool" cell of these rows)

| Place | In the tool (revision 3) |
|---|---|
| `ssga/cpga.py:59` `DESIGN_UD` | Each fresh type's two gene values: its assembly loadings (Section 6.3, items 2 to 4) or, for the old gene, its enrichment and Gd-rod count (Section 6.4, item 10) |
| `ssga/cpga.py:51–52` `U_B`, `D_B` | The gene's bounds (Section 6.4, item 3): over every fuel type of the data file for the loading gene; revision 2's bounds for the old gene |
| `ssga/cpga.py:134` `snap_design` | The snap of Section 6.4, item 5 |
| `ssga/cpga.py:461` never-silent fresh step | The step of Section 6.4, item 6 |
| `n_A`, `n_B` in results | One count per fresh type of the problem (`n_fresh_by_type`), Section 8.2 |
| `ssga/specpga.py:33` `DEFAULT_DESIGN = "A"` | `spe.frozen_design` (Table 10, revision 3) |
| Reference genome fresh-type genes and the "change fresh type" move | Section 6.4, items 12 and 13. Without a selection this is unchanged |

### 3.3 Section 6 (add Section 6.3, "Fuel Data: Descriptors and Assembly Loadings")
"1. **Descriptors are read and recorded, never dropped.** [D11, D13] The descriptors are exactly the three descriptor keys of a fuel-type record in the data file, `enrichment_wt_pct`, `gd2o3_wt_pct` and `n_gd_rods` (toybwr 2.1.0 and later), in that order. No other key of a record is a descriptor; for example its cost and its k-inf curve parameters are not. For each fresh type of the problem, each descriptor's value comes from the data file when it gives a number, and otherwise from `[fuel.<type>]` (Table 13). A value that neither gives is shown as missing; that is not an error. Descriptors set no gene, except the old gene of the `cpga` and `specpga` presets (Section 6.4, item 10).
2. **Assembly loadings.** [D13] A fuel type's assembly loading is two numbers: the mass of U-235 and the mass of Gd2O3 in one assembly per metre of active height, in kg/m (`u235_kg_per_m` and `gd2o3_kg_per_m`). They describe the assembly as a whole: in Pete's words, 'there might be higher Gd loading in fewer rods that yields a similar Gd amount to an assembly with lower Gd loading but more Gd rods'. In the toybwr 2.2.0 data files, U-235 spans 1.70 to 2.31 kg/m and Gd2O3 0 to 0.61 kg/m over the 42 types; type A has 1.98 and 0.25 kg/m, type B 1.70 and 0.11 kg/m.
3. **Where loadings come from.** [F-0055] From the data file: a toybwr 2.2.0 data file stores both loadings in every fuel-type record, and the tool reads them through `ToyBWR.fuel_loadings()`. A data file of an earlier version has none. And from `[fuel.<type>]` (Table 13), which may give either loading for any type of the data file. The table's value is used: it fills a loading that the data file lacks, and it replaces the data file's value where both give one. Where it replaces a different value, the tool warns (W7), naming the type, the loading, both values and that the table's value is used. `check` and the run file record the source of each loading ("data file" or "table"). A loading the table gives that equals the data file's value changes nothing and gives no warning. Descriptors keep the stricter rule of item 1: where the data file and the table both give a descriptor, they must be equal (E12 (b)).
4. **Which types need loadings.** With the loading gene, every fuel type of the data file needs both loadings, after item 3, because the gene's scale covers the whole library (Section 6.4, item 3); a type without them is an error (E12 (a)), and the message names every such type. With a data file of toybwr 2.0.0 or 2.1.0 (also when toybwr 2.2.0 reads it), the loading gene therefore runs only if `[fuel.<type>]` gives both loadings for every type of the data file. The old gene and the reference genome need no loadings, so they run on any of these data files.
5. **Values.** A descriptor or loading that is neither a number nor null (for example text, or true or false), and a negative loading, are errors (E12 (e)). A loading of zero is allowed: the library's types without Gd have a Gd2O3 loading of 0.
6. **Shown, never silent.** `python -m gatool check` prints, for each fresh type of the problem, its descriptors and its loadings with the source of each value (data file, table, or missing), and, with `cp`, the gene in use with the names, values and bounds of its two numbers, and any W6 or W7 warning (Section 6.4, item 7; item 3). Every run file records the same in the resolved configuration."

> **For Pete to decide: [F-0055]** (with F-0073; check-in 1 part 2, question 1 (a)). Decision #13 was put as "loadings from toybwr data with GA-config override", and item 3 is written that way: the table's value replaces the data file's, with W7. **Alternative (version 4's reading, fill-only):** the table only fills a loading the data file lacks; where both give a number they must be equal, else E12 (b), as for descriptors, so a gene value always means toybwr's stored loading.

### 3.4 Section 6 (add Section 6.4, "The Fresh Genes")
"**CP genome.**
1. **Two genes per fresh location.** The fresh part of each CP gene is two numbers. `cp.fresh_gene` (Table 8) chooses which:
   - `loading` [F-0050] (the default for every `cp` configuration): the **loading gene**, the assembly's U-235 loading then its Gd2O3 loading, in kg/m (Section 6.3, item 2) [D13];
   - `enrichment_gd`: the **old gene**, revision 2's (`enrichment_wt_pct`, `n_gd_rods`) (item 10). The `cpga` and `specpga` presets set it (Table 11) [D13].
2. **Random numbers.** Both genes cross and mutate their two values exactly where revision 2 crosses and mutates its U and Gd values, the first value first. The old gene also draws them as revision 2 does. [F-0050] The loading gene draws differently wherever it draws a gene's fresh values from scratch: in generation 0, and in the SPE `random` debut, wherever the fresh genes are open. There it first draws a fuel type, each pickable fresh type of the problem (item 7) being equally likely, and then sets the two values to that type's loadings (the even first-generation draw). It makes this one draw for each gene, also when the problem has a single pickable type, so the random numbers do not depend on the number of types. The snap, the scale and the mutation steps are as in items 3 to 6. Where the fresh genes are closed (SPE), they hold the frozen design's values (item 9), as before.
3. **Bounds and scale.** Each of the two values is drawn and clipped in [lo, hi], and for the snap and the never-silent step it is scaled to (x − lo) / (hi − lo), so both span [0, 1] whatever their unit. For the loading gene, lo and hi are the minimum and maximum of that loading over every fuel type of the data file, never over the selection [D13]: a selection, or a later type added to a problem, never changes what a gene value means. For the old gene they are revision 2's: the minimum and maximum over the fresh types of the problem (A and B). If every type of that set has the same value, the range is taken as 1, so that value scales nothing and decides no snap.
4. **Mutation.** The Gaussian step of each value has standard deviation `cp.sig_fresh` times its range (hi − lo), unchanged in meaning (Table 8).
5. **Snap.** A fresh location gets the fresh type of the problem nearest to its two gene values in the scaled space (Euclidean distance); for the loading gene this is the fresh type of the problem with the closest loadings [D13]. [D8] Ties go to the cheaper type (cost from the data file), then to the earlier type in data-file order; two distances tie only when the computed numbers are exactly equal, with no tolerance. The type's own two values are written back into the gene, as in revision 2.
6. **Never-silent step.** On a fresh location, the step switches it to the nearest other fresh type of the problem in the scaled space whose two values differ from those of the location's current type, so the loading changes at the first draw. [D8] Ties are broken as for the snap (item 5).
7. **Fresh types with the same values (W6).** [D13] When two or more fresh types of the problem have exactly the same two values of the gene in use, the snap (item 5) always loads the same one of them and can never load the others. The tool warns (W6) and names each type that can never be picked and the type picked in its place. The run goes on. The types the snap can load are the **pickable** fresh types. With `spe`, if the user names a `spe.frozen_design` that is not pickable, W6 also says so and names the type the closed fresh genes load instead (F-0065).
8. **One fresh type.** [D13] With one fresh type of the problem, or when every fresh type of the problem has the same two values (item 7), every fresh location gets that one type. The genes are kept: they are drawn, crossed, written back and recorded as usual. The fresh mutation is skipped: the mutation (never-silent or Gaussian) leaves the fresh gene group out, because it cannot change the loading. An SPE schedule whose first stage opens only `fresh` is therefore refused (E4). The SPE debut makes its random draws for the fresh genes as on a problem with more types (F-0065), so the random numbers stay the same; the drawn values snap to the one pickable type and are written back.
9. **Crossover, the SPE debut and the frozen design** act on the two values as revision 2 acts on (U, Gd), except the loading gene's draws from scratch (item 2). The closed fresh genes hold the two values of `spe.frozen_design`.
10. **The old gene, pinned.** [D13] The `enrichment_gd` gene is exactly revision 2's gene: two values, `enrichment_wt_pct` then `n_gd_rods`, whatever other descriptors the data file has (toybwr 2.2.0 gives A and B a `gd2o3_wt_pct`; the old gene does not use it). Its values come from the data file or from Table 13 (Section 6.3, item 1), so on the default problem A = (4.2, 8) and B = (3.6, 5) on toybwr 2.0.0 (from Table 13) and on 2.1.0 and 2.2.0 (from the data file). Its values, bounds, order and random draws are revision 2's, so the `cpga` and `specpga` presets give revision 2's numbers on any toybwr version that leaves the default problem unchanged. The developers test this bit for bit (Section 9.1). Any configuration with `cp` may use the old gene, but only without a selection (E17): it is kept for the presets' default problem, and on a selection the questions of missing or one-value descriptors would come back. Each fresh type of the problem needs both of its values (E12 (a)).
11. **The run file** records each gene's two values under their names, and each fresh location's type by name (Section 8.2, item 1).

**Reference genome.** It uses no descriptors and no loadings.
12. **Fresh-type genes.** Each fresh-type gene is an integer in [0, number of fresh types of the problem), naming a fresh type of the problem in data-file order. The 'change fresh type' move chooses uniformly among the other fresh types of the problem. On the default problem this is revision 2's rule, with the same random draws.
13. **One fresh type.** [D13] With a single fresh type of the problem, every fresh-type gene is 0 and is kept. The 'change fresh type' move is skipped: when the mutation draws it, it draws again, uniformly among the other five moves. This changes the random numbers only for problems with one fresh type; the default problem (two types) keeps its draws."

> **For Pete to decide: [F-0050]** (with F-0064; check-in 1 part 2, question 2): which CP gene is the default, and so what the AC-6 matrix runs. Decision #13 keeps the old gene for the `cpga` and `specpga` presets, so that their stored verification holds, and does not say which gene the other `cp` configurations use. AC-6 asks for the 12 combinations "at default parameters", six of which use `cp`.
>
> What the prototype found (M3.5, toybwr 2.1.0, 240 default problem, 5 seeds): with the loading gene as version 4 wrote it, `cp` found slightly worse designs than with the old gene (mean F_ref 798.35 against 799.27, lower in 4 of 5 seeds), with longer cycles (644 against 487 EFPD) and more peaking (PBPR 1.09 against 1.01). The reason is the library-wide scale: on it, A sits near the middle and B at a corner, so 85 % of the gene space is nearest to A, and generation 0 is 86 % A instead of 50 %. With the SPE schedule (`cp+spe`) the difference is small (−0.16, within the scatter).
> - **Option A (the Team Lead's recommendation and mine; written in above).** The loading gene is the default for every `cp` configuration, with the even first-generation draw (Section 6.4, item 2): wherever the gene is drawn from scratch, each pickable fresh type of the problem is equally likely, and the genes take that type's loadings. This removes the bias without changing what a gene value means. The `cpga` and `specpga` presets keep the old gene (Table 11). The AC-6 matrix runs the 12 combinations at these defaults; the report says that the matrix's `cp` cells use the loading gene and the presets the old gene. The draw is being tested now (prototype M3.5b, 10 seeds). If the even-draw gene's F_ref for `cp` on the 240 problem is significantly below the old gene's (paired t below −2.26 over 10 seeds), option B applies instead, and Pete is told at the M3 go-ahead. So the answer A means "A if the test passes, otherwise B".
> - **Option B (text to switch in).** The old gene is the default when no fuel selection is given, and the loading gene whenever a selection is given. Item 1 then reads: "`cp.fresh_gene` (Table 8) chooses which; its default is `enrichment_gd` (the old gene) on a problem without a fuel selection and `loading` (the loading gene) on a problem with one." Item 2 reads as in version 4: "Both genes draw, cross and mutate their two values exactly where revision 2 draws, crosses and mutates its U and Gd values, the first value first." Table 8's default of `cp.fresh_gene` reads "`enrichment_gd` without `fuel.fresh_types`, `loading` with it"; Table 11's `cpga` and `specpga` rows read "none"; the W1 addition of Section 3.8 stays, and applies only to a `cp` run on a selection or with `cp.fresh_gene = "loading"` set. E17 is unchanged. The standard problems and the whole AC-6 matrix (which uses no selection) then run the old gene, and the loading gene is used, and reported, only in selection runs.
> - **Option C.** The loading gene is the default as version 4 wrote it, without the even draw (item 2 as quoted under option B, with Table 8 and Table 11 as written above). The report states the gap.
> - **Add-on, with any option (yes or no).** The M4.5 matrix also runs `cp` and `cp+spe` with the old gene on the 560 and 764 cores, so that the report can compare the two genes there: 40 more seeds, about 2 more hours of computing on 4 workers. On the 240 core the presets already give this comparison at no cost. Under option B the add-on is not needed. Recommendation: no.
> - **Under every option** the `cpga` and `specpga` presets use the old gene.

### 3.5 Section 5.5, Table 8 (add a row; replace the meaning of `cp.sig_fresh`)

| Parameter | Default | Meaning |
|---|---|---|
| `cp.fresh_gene` | `loading` [F-0050] | The CP fresh gene (Section 6.4, items 1 and 2): `loading` (the assembly U-235 and Gd2O3 loadings, kg/m, with the even first-generation draw) or `enrichment_gd` (revision 2's enrichment and Gd-rod gene; only without a selection, E17) |
| `cp.sig_fresh` | 0.25 | Mutation standard deviation of each of the two fresh-design values, as a share of its range (Section 6.4, items 3 and 4) |

The sentence after Table 8 becomes: "The fresh-design part of each gene, its bounds and its scale follow Section 6.4."

### 3.6 Section 6, Table 13 (replace)
"**Table 13.** `[fuel.<type>]`: the tool's own fuel table. It supplies descriptor values that the data file lacks (Section 6.3, item 1); where both give a descriptor for the same type and key, they must be equal (E12 (b)). [F-0055] It supplies assembly loadings for any type of the data file (Section 6.3, item 3): a loading in the table is used, and where it replaces a different value of the data file the tool warns (W7). Its keys are the data file's names: `enrichment_wt_pct`, `gd2o3_wt_pct`, `n_gd_rods`, `u235_kg_per_m` and `gd2o3_kg_per_m` (the last two as in toybwr 2.2.0). Any other key is an unknown parameter (E6). Its default rows give revision 2's A and B descriptors and no loadings; the user may add rows and keys.

| Type | `enrichment_wt_pct` | `n_gd_rods` |
|---|---|---|
| A | 4.2 | 8 |
| B | 3.6 | 5 |

Revision 2 called these two descriptors `u235_wt` and `n_gd`; revision 3 uses the data file's names so that the cross-check (and, for loadings, the override) compares like with like. The old names are refused (E6) with a message that gives the new ones. A `[fuel.<type>]` table that the user gives for a type that is not in the data file is an unknown parameter (E6); a default row for such a type is ignored."

Revision 2's paragraph after Table 13 ("The descriptor names are not fixed ... the CP fresh gene then carries one number per descriptor ...") is replaced by: "The CP fresh gene does not depend on the descriptors a library uses: it is the assembly loading (Section 6.4). A later library with other or more descriptors needs no change to the tool; the tool records the three descriptor keys of Section 6.3, item 1."

### 3.7 Section 7.2, Table 14 (replace E12; add E17) and Section 7.3, Table 15 (add W6)

| Code | Condition | Reason |
|---|---|---|
| E12 | (a) With `cp`, a value the gene in use needs is missing after Section 6.3: with the loading gene, a fuel type of the data file without both loadings; with the old gene, a fresh type of the problem without `enrichment_wt_pct` or `n_gd_rods`. The message names the types and, for loadings, says that toybwr 2.2.0 data files carry them and that `[fuel.<type>]` can give them. (b) A `[fuel.<type>]` descriptor differs from the data file's value for the same type and key ([F-0055]: a loading that differs is W7, not an error). (d) With `spe`, `spe.frozen_design` is not a fuel type of the data file. (e) A descriptor or loading that is neither a number nor null, or a negative loading | The CP genome needs both gene values for every type its scale and its snap use; the two sources of descriptors must agree |
| E17 | `cp.fresh_gene = "enrichment_gd"` with `fuel.fresh_types` set | The old gene is revision 2's gene on the default problem, kept so the presets stay exact (Section 6.4, item 10) |

E17, like E13 to E16, is found before any seed starts and listed with every other error (exit code 2). Letter (c) of E12 is no longer used: fresh types that the gene cannot tell apart now warn (W6) instead of stopping the run [D13].

| Code | Condition |
|---|---|
| W6 | With `cp`: two or more fresh types of the problem have the same two values of the gene in use, so the snap can never load some of them (Section 6.4, item 7). The warning names each type that can never be picked and the type picked in its place, and, with `spe`, a named `spe.frozen_design` that is one of them (F-0065) |
| W7 | [F-0055] A `[fuel.<type>]` loading differs from the data file's loading for the same type (Section 6.3, item 3). The warning names the type, the loading, both values, and says that the table's value is used |

### 3.8 Section 5.8, Table 11, and W1 (replace two rows; add to W1) [F-0050]

| Preset | Variant | Changes from the defaults |
|---|---|---|
| `cpga` | `cp` | `cp.fresh_gene = "enrichment_gd"` |
| `specpga` | `cp+spe` | `cp.fresh_gene = "enrichment_gd"` |

W1 (add): "The stored results of `cp` and `cp+spe` were made with revision 2's gene, so a `cp` configuration with the loading gene has no stored results (W1)." Under option B of F-0050 the two rows stay "none". [F-0053] Under option 1 of question 3, the stored `specpga` results count only on toybwr 2.0.0's identifier, not on the frozen version's (Section 11, item 4), so `specpga` on the frozen version warns W1.

Source for Section 3: D11 and D13 (quoted in Section 1), D8, AC-3, AC-8, AC-2, AC-4 (to be amended, F-0051), spec rev 2 Section 6 ("checks that they agree with its own table where both exist", kept for descriptors), D13's "loadings from toybwr data with GA-config override" for the loadings' W7 (F-0055 with F-0073), UC-004, toybwr 2.2.0 at 433a6d5 (loading keys, `fuel_loadings`, `loading_basis`, library ranges, A and B's `gd2o3_wt_pct` 5.0 and 3.75; NOTE-TOYBWR-220), toybwr 2.1.0 (the three descriptor keys, `toybwr.checks.DESCRIPTOR_KEYS`), F-0003, F-0008, F-0009, F-0019, F-0024, F-0026, F-0050 and F-0064 (the default gene and the even first-generation draw; M3.5's results), F-0054, F-0065 (the SPE debut's draws on a one-pickable problem; an unpickable frozen design in W6). **E17** rests on D13 ("cpga/specpga presets keep the old gene"): the old gene is kept only so that the presets' default problem stays exact, and on a selection it would need version 3's descriptor rules again (A and B's null `gd2o3_wt_pct` at 2.1.0, and `n_gd_rods` = 12 for every Gd library type, so a range of zero), which decision #11 moved away from (technical alternative 15; F-0076).

## 4. Topic (c): merged into Section 3 (version 2)

Version 1's Sections 4.1, 4.2 and 4.3 are now Sections 3.3, 3.6 and 3.7; version 1's Sections 3.3, 3.4 and 3.5 are now Sections 3.4, 3.5 and 3.3 item 5 with 3.4 item 10. I keep this heading so that the later section numbers do not move. Version 4 rewrote Section 3 for decisions #11 and #13; it keeps the same section numbers and adds Section 3.8.

## 5. Topic (d): the default frozen SPE design

### 5.1 Section 5.7, Table 10, `spe.frozen_design` (replace the row)

| Parameter | Default | Meaning |
|---|---|---|
| `spe.frozen_design` | the first pickable fresh type of the problem in data-file order (A on the default problem of every released file) | Fresh design the closed fresh genes point at. A named design must be a fresh type of the problem (E12 (d) if it is not in the data file, E15 if it is but is not selected); if it is not pickable (Section 6.4, item 7), W6 says so and names the type loaded instead |

The default is resolved after the selection and the gene, so a selection without A never fails on the default, and the default is always a design the snap can load. `python -m gatool check` prints the resolved value. The default does not count as a change from the preset (W3).

Source: OQ-3 (as approved by D7), UC-004 (edge case: a selection without the frozen SPE design), F-0065 ("pickable": on the default problem A is pickable, so nothing changes there).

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
7. **[D10] The summary** is rewritten at the end of every run over every complete seed in the folder. It gives the wall time of the last command, labelled 'wall time of the last command', and the total compute time, the sum of the run times `time_s` of the seeds it covers. Each run file keeps its own seed's run time.
8. **[D9] A resume after a code change** is not refused and gives no warning. Each run file records the `gatool` version and the git commit that made it (Section 8.2, item 1), so a folder that mixes code versions can be found from its files. The long runs of Section 10.3 are protected by the developers' numerics freeze and by a check that every run file of a block carries the frozen commit.
9. **What may differ.** A resumed run's files equal an unbroken run's, except the run-time fields (`time_s` per seed and the summary's times) and the git commit, if the code was committed between the two commands."

### 7.2 Section 7.2, E9 (replace the condition)
"E9: The output folder holds a foreign or an unreadable seed result (Section 8.4, item 1): a `run_seed<k>.json` with a different configuration hash or a different model identifier, or one that cannot be read. The tool changes nothing in the folder."

Source: brief constraint ("Long runs run in the cloud right away"), milestone plan M3.3, the dispatch topic (f), spec rev 2 E9 (the model identifier was already in E9's condition; the prototype checked only the hash, F-0004), F-0023 (one set of seed states), F-0014 and F-0015 as Pete decided them (D9, D10).

## 8. Topic (g): per-type fresh counts in run files, summaries and compare

### 8.1 Section 8.2 (replace items 1 to 3 where they name the fresh count; add the rules)
"- **Run files:** the reported and the fittest design each carry `n_fresh_by_type`, one count for every fresh type of the problem, in data-file order, zeros included; the counts sum to the design's fresh count. Burned-only types (for example A and B under a selection without them) are not listed.
- **Summary:** the mean, standard deviation, minimum and maximum over seeds of each type's count (`n_fresh_<type>`), one per fresh type of the problem.
- **Compare:** one column per fresh type, over every type that any listed configuration has, in order of first appearance; a configuration without that type shows 0.
- **Stored module runs** (`multiseed_summary.json` written by `benchmarks/run_*.py`, which give `n_A` and `n_B`): compare reads `n_fresh_by_type` if a row has it; otherwise every key `n_<name>` whose name begins with a capital letter is a per-type count. The counts must sum to the row's `n_fresh`; if they do not, compare stops with exit code 2 and names the folder and seed. So the stored A and B results compare as before, and a later stored run with other types needs no change to the tool."

Source: AC-4 ("result files and tables give one fresh count per type"), UC-004, UC-005, README §4 "Generality" (compare's stored-run reader assumes A and B; added by the Checker).

## 9. Topic (h): extrapolated cycle lengths (added; from F-0002; decisions #12 and #14)

### 9.1 How the toy model gives a cycle length past its window
"[D14] When the core is still supercritical at the last depletion state (the hot all-rods-out k-eff is at or above the toy model's critical target), `toybwr` 2.2.0 estimates the cycle energy by linear extrapolation past the end of the depletion window, so that designs far from the target cycle length still differ in fitness without longer depletion calculations. The tool uses the cycle length that `toybwr` gives, unchanged, in every figure of merit; it adds no limit of its own and no correction. An extrapolated cycle length is an estimate from the linear-reactivity assumption, not a depletion result. `toybwr` 2.2.0 keeps 2.1.0's arithmetic up to two depletion steps past the window, and beyond that uses the steeper of the last step's slope and the linear-reactivity slope, with no upper limit.

**How good the estimate is, and what it does to the fitness.** [F-0056] The toybwr team measured the extrapolated cycle lengths against lengths from longer depletion calculations. For the designs of the default problem (fresh types A and B on the 240 core), the ranking of designs by cycle length is almost the same (rank correlation 0.96 to 1.00). For random loadings of A and B on the 560 and 764 cores, it is much weaker (0.53 to 0.69). The estimate is too long, and more so the further it reaches: the median overestimate is 8 EFPD within one depletion step past the window, 145 EFPD at two to three steps, and 406 EFPD beyond six steps. The tool's fitness rewards the cycle length through `eoc` (cycle length / target, Section 9.2) with no upper limit, so an extrapolated cycle length raises a design's score, and an overestimate raises it more than the design deserves. On the 240 core, among the stored preset runs only `specpga`'s reach more than two steps past the window, where toybwr 2.2.0 differs from 2.1.0 (prototype M3.4). On the 560 and 764 cores, whose reference patterns are already past the window, many designs will be extrapolated, and some may rank higher partly because of an overestimate. The tool changes nothing here: it flags and counts every extrapolated cycle length (Sections 9.3 and 9.4), and the report states these figures. A limit on the `eoc` reward would be a new decision."

### 9.2 Which figures use the cycle length
"The cycle length enters the tool only as the cycle length in EFPD (`L_efpd`): in the `eoc` figure of Table 4 (cycle length / target EFPD, a reward in the selection fitness and in F_ref), in the `cost_per_efpd` figure (off by default; the appeal with `ss`), and in the reported EFPD and cost per 100 EFPD. No figure of the tool uses the toy model's shortfall (target EFPD minus the cycle length, or zero). So the extrapolation changes `eoc`, F_ref and `cost_per_efpd` of a design that is still supercritical at the end of the window: its cycle length, and its `eoc` reward, can be larger than the longest cycle length toybwr 2.1.0 reports. Its shortfall would not change, because every such design is already past the 620 EFPD target (the 7-step window ends at 684.78 EFPD)."

### 9.3 Section 8.2 (add to item 1, per design)
"... settling residual, and a cycle-length flag. `efpd_extrapolated` is true when the toy model extrapolated the design's cycle length past the end of its depletion window. The tool takes it, unchanged, from the toy model's own per-design flag `L_extrapolated` (toybwr 2.2.0 and later). A toybwr before 2.2.0 gives no such flag; the tool then records the flag as null (not known) and counts nothing (F-0081). The run file records the end of the depletion window in EFPD for the problem, as the model gives it: 684.78 EFPD (7 steps) on the default problem and on a selection of A and B only, and 1076.09 EFPD (11 steps) on a selection that holds a library type. The tool fixes no value, and toybwr 2.2.0 has no upper limit on the extrapolation, so there is no cap to record. How far a cycle length was extrapolated is the recorded cycle length minus the recorded end of the window."

### 9.4 Section 8.2 (add to items 2 and 3)
"The summary and the compare table give, per configuration, how many reported designs have an extrapolated cycle length, and mark each such design in the per-seed lines."

Source: D12, D14 (quoted in Section 1, item 12), F-0002 (Expected: "how the tool reports a design whose EFPD is at the cap (for example a count per run and a flag on the reported design)"), F-0025, toybwr 2.2.0 at 433a6d5 (`L_extrapolated` and `L_extrap_efpd` in every evaluation result; `ToyBWR._cycle_length` with no upper limit; NOTE-TOYBWR-220 and its 03:41Z update, which gives the measured accuracy), toybwr 2.1.0 at commit 119ea0c (the old cap at two steps past the window), F-0038, F-0053, F-0056 and F-0074 (the accuracy paragraph of Section 9.1), F-0081 (no flag on a toybwr before 2.2.0). Pete accepted the flags as a new output (decision #14, "Flag, and ask for extrapolation"). The fitness is unchanged: it uses whatever cycle length the toy model gives.

## 10. Topic (i): the feasibility count (added; from README §4)

### 10.1 Section 8.2, item 1, history (replace "feasibility count")
"... the feasibility count (the number of designs in the generation with no PBPR excess in any state up to the target and an SDM at or above SDM_min, that is, within both limits of Table 4) ..."

Source: AC-9 (README §4 "Hard-coded values", added by the Checker: the prototype counted f_pbpr = 0, f_sdm = 0 and f_k < 1e-3, a criterion the spec does not state). I dropped the criticality term because Table 4 gives `k` no limit; the count now follows the figures that have one. No stored result uses this count.

## 11. Smaller consequential changes

1. **Section 8.1** (add to the command list): `python -m gatool run --variant cp --fresh-types E45G4,E46G4,E47G4 --core 560` (a selection needs the loading gene, so the example names the variant, not the `cpga` preset, E17) and, in the TOML example, `[fuel]` with `fresh_types = ["E45G4", "E46G4", "E47G4"]`. Source: AC-5.
2. **Section 8.2, item 4** (add): "**Failed seeds:** an error inside one seed's process is written to `run_seed<k>.error.txt` with its traceback; the other seeds go on; the summary covers the complete seeds; the tool ends with exit code 1 and names the failed seeds. A failed seed is partial, so the next run of the same command runs it again (Section 8.4)." Source: AC-9 (README §4 "Error handling": a worker exception ended the run with a traceback).
3. **Section 8.3** (add tests): "8. **Selection:** every valid combination runs the short configuration with a selection of library types on each core, with regions and reference state from the default model and the model's own depletion window; `["A", "B"]` given explicitly carries a selection part in its identifier; E13 to E17 each refused. 9. **Fuel data and genes:** on a toybwr 2.1.0 or later data file the three descriptors are read and recorded for every fresh type, no other key of a record becomes a descriptor, and a missing descriptor is shown, not refused; loadings come from the data file or `[fuel.<type>]`, a table loading that differs from the data file's is used and warns W7 with both values, a descriptor conflict is E12 (b), a type without loadings under the loading gene is E12 (a), and a data file of toybwr 2.1.0 read by toybwr 2.2.0 gives no loadings and runs `ref` and the old gene; the loading gene's bounds are the same under any selection of one data file; generation 0 of the loading gene draws each pickable fresh type equally often (within sampling scatter) and starts each gene on its type's loadings; the snap loads the type with the closest loadings, with the tie rule of Section 6.4, item 5 on three-type cases; a one-type problem keeps its genes and never mutates them (both genomes); two fresh types with the same loadings give W6 naming the type that can never be picked, and an unpickable `spe.frozen_design` is named in W6; the old gene is exactly (`enrichment_wt_pct`, `n_gd_rods`) on a data file in which A and B also carry a `gd2o3_wt_pct`. 10. **Resume:** a run stopped part-way and repeated into the same folder gives the same run files as an unbroken run, except the fields of Section 8.4, item 9; each of the five seed states is met (a partial seed includes one whose JSON file belongs to the run but whose text file is missing); E9 refuses a foreign and an unreadable seed and leaves the folder unchanged. 11. **Extrapolation flags:** a design whose cycle length the toy model extrapolated carries `efpd_extrapolated` equal to toybwr's `L_extrapolated`, and the summary counts it; the recorded window follows the model's window (7 and 11 steps); the 560 and 764 reference patterns, past the old cap, are flagged with their full extrapolated length." Source: AC-2, AC-4, AC-5, Section 8.4, D13, D14, F-0050, F-0055, F-0065.
4. **Section 9.1** (add): "The developers freeze the numbers on the `toybwr` version on main at that time, 2.2.0 or later, whose model identifiers differ from the stored results' `bwr-toy-2.0.0+data.4b40e548443b`. toybwr 2.2.0 changes a cycle length only where toybwr 2.1.0 stopped at its old cap. The stored runs of `reference`, `cpga`, `afga` and `ssga` never reach the old cap; every stored `specpga` run does (prototype M3.4). Before the statistical match, the developers check, with the frozen code:
   (a) that seed 0 of `reference`, `cpga`, `afga` and `ssga` has no evaluation at the old cap on toybwr 2.1.0, and that the frozen toybwr gives the same evaluation results as 2.1.0, bit for bit, for every loading evaluated in `cpga` seed 0 and `specpga` seed 0 whose cycle length on 2.1.0 is below the old cap (and, at the old cap, a cycle length at or above it, flagged as extrapolated), and that toybwr's flag is set exactly where the core is still supercritical at the last depletion state, which is where 2.1.0 extrapolated too;
   (b) that `reference`, `cpga`, `afga` and `ssga` (`cpga` on its old gene) give bit-identical results on toybwr 2.0.0 and on the frozen version, seed 0 each. Only then may the statistical match of these four presets compare across the two identifiers. W1 and the run file's verified flag then treat their stored results as results under the frozen identifier too;
   (c) [F-0053] `specpga`: the frozen code reproduces all 10 stored `specpga` runs bit for bit on toybwr 2.1.0, which still has the old cap. On the frozen version, `specpga`'s 10 seeds are reported as the new `specpga` baseline, with the comparison of this section against the stored runs shown for information, and the number of reported designs whose cycle length is extrapolated. The stored `specpga` results do not count under the frozen identifier, so `specpga` on the frozen version warns W1.
The compare command still refuses mixed identifiers." Source: F-0001 (decision #7, option 2), F-0020, F-0053 with F-0062, M3.4 (`build/calcs/extrapolation_exposure.md`), D13, D14, toybwr 2.2.0 (rows below the old cap unchanged; NOTE-TOYBWR-220).

> **For Pete to decide: [F-0053]** (check-in 1 part 2, question 3): how the `specpga` preset is verified, now that toybwr 2.2.0 changes its runs. Decision #7 lets the preset match compare across toybwr versions only after a bit-identical check. Every stored `specpga` run reaches toybwr 2.1.0's old cap (7,269 evaluations, 840 of them in the cycle that sets the fitness; the reported design in 5 of 10 seeds), where 2.2.0 gives a longer cycle length (Pete's decision #14). So `specpga` takes other paths on 2.2.0 and cannot pass the check on any stored seed. The other four presets never reach the old cap, and their check stands (item 4 (a) and (b)).
> - **Option 1 (the Team Lead's recommendation and mine; written in above as (c)).** Exact where it can be exact, then a new baseline: bit for bit on toybwr 2.1.0 for all 10 stored seeds; on the frozen version, the 10 seeds are the new `specpga` baseline, with the comparison shown and the differences put down to the extrapolation (with the count of extrapolated designs). About 10 more minutes of computing. Brief version 2 adds to AC-3: "SPECPGA is matched on toybwr 2.1.0 and re-baselined on the frozen version".
> - **Option 2 (text to switch in for (c)).** "`specpga`: its statistical match (this section) runs on the frozen version against the stored runs with no exact check. If a figure fails, the report gives it as toybwr's change, with the number of extrapolated designs. The stored `specpga` results do not count under the frozen identifier for W1."
> - **Option 3 (text to switch in for (c)).** "`specpga`: the toybwr team adds a switch that turns the extrapolation off; with it off, `specpga` is checked as in (b) on the frozen version, and its statistical match follows." This adds work for another team, a new toybwr release and a re-plan; the freeze waits for it.
