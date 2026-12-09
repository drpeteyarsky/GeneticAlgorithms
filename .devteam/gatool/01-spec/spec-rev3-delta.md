---
id: SPEC-REV3-DELTA
type: spec-behaviour
author_role: architect
milestone: M2
version: 6
status: draft
owner: customer
inputs: [BRIEF-001 version 2, UC-001, docs/gatool/spec.md rev 2, .quickdev/gatool/bundle, decisions #6 to #17, PLAN-MS-001 v7, D-0004, D-0005, D-0006, BN-M3.4b, BN-M3.5b, CALC extrapolation_220_build, CALC loading_gene_draw, F-0086, NOTE-TOYBWR-220 (with its 05:10Z update), toybwr 2.2.0 release and tag commit 576c314 (read only; `toybwr/` equal to 433a6d5's; not on main), F-0001, F-0002, F-0003, F-0008, F-0009, F-0014, F-0015, F-0019, F-0023, F-0024, F-0025, F-0026, F-0029, F-0030, F-0038, F-0043, F-0050, F-0051, F-0053, F-0054, F-0055, F-0056, F-0062, F-0064, F-0065, F-0066, F-0073, F-0074, F-0076, F-0081, REV-M2-spec v3, BN-M3.4, BN-M3.5, CALC extrapolation_exposure, CALC loading_gene, toybwr 2.1.0 on main (PR 19, merge b1a28ca; `toybwr/` identical to commit 119ea0c; M3.2 evidence at 2a4b439), NOTE-TOYBWR-220 (with its 2026-12-09 03:41Z update), toybwr 2.2.0 code on branch claude/project-thread-xhmbvl at 0aa00f4 and 433a6d5 (read only; not released)]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, technical-writer, release-manager]
---
# Spec revision 3: changes to `docs/gatool/spec.md` revision 2

## 0. How to read this delta

1. This file lists every change to the approved spec, revision 2. Each change names the section it replaces or adds to, gives the new text, and names its source. I have not edited `docs/gatool/spec.md`. Pete confirmed the delta (decision #15) and answered the two other questions of check-in 1, part 2 (decisions #16 and #17); this version writes those answers in. The Team Lead marks it approved and applies it to the spec after QA's review of this version.
2. Sources are cited as: **AC-n** (brief acceptance criteria, brief version 2), **D6** to **D17** (customer decisions #6 to #17 of the decision log), **D7** (customer decision #7: the brief's readings of open questions 1 to 4 approved), **OQ-n** (the brief's open question n, as approved by D7), **F-n** (a finding), **README §4** (the quick-dev bundle's shortcut register, which AC-9 asks to settle).
3. D6, verbatim: "These types should be available for selection, but for any problem, the user should be able to specify what types are available for consideration on a problem specific basis". Pete's check-in 1 answers (D8 to D17) are quoted where they are used, and listed in Section 1 (spec Section 12, items 8 to 15).
4. Topics (a) to (g) are the ones the M2 dispatch asked for. Topics (h) and (i) are two smaller changes that follow from F-0002 and from README §4; I list them so that nothing reaches the spec without Pete seeing it. Topic (h) now follows Pete's decisions #12 and #14.
5. **Pete's answers. No point is open.** Pete answered every point of check-in 1: part 1 with decisions #8 to #14, part 2 with decisions #15 to #17. Each answer is written into the text and marked with its decision number in square brackets, for example **[D8]** or **[D17]**. The three decision boxes of version 5 are gone: the chosen text stays, cites its decision, and the options he did not choose are listed in the technical specification's alternatives (Section 10), each marked "not chosen". The table at the end of this section lists his part 2 answers.
   - **[D15]** confirms the delta as written, with the loading override and its warning W7 (Section 3.3), the old gene only without a selection (E17, Sections 3.4 and 3.7), extrapolation with no upper limit (Section 9) and the amended AC-4 (brief version 2).
   - **[D16]** settles how `specpga` is verified now that toybwr 2.2.0 changes its runs: by the statistical match on the frozen toybwr only (Section 11, item 4).
   - **[D17]** settles the default CP gene: the loading gene with the even first-generation draw (Section 3.4).
6. **toybwr 2.2.0.** toybwr 2.2.0 adds the assembly loadings and the extrapolation of the cycle length. It has passed the toybwr team's checks; its release and tag commit is 576c314, whose `toybwr/` is the same as at commit 433a6d5, the code I checked in version 5. It is not on main yet: it waits for Pete's sign-off in the toybwr thread. Every name this delta uses is final: the data-file keys `u235_kg_per_m` and `gd2o3_kg_per_m`, the method `ToyBWR.fuel_loadings`, and the per-design outputs `L_extrapolated` (true when the cycle length was extrapolated) and `L_extrap_efpd` (how far past the window). toybwr 2.2.0 has no upper limit on the extrapolation. The developers check the code on main against 576c314 when it is merged (milestone M4.1d); if it differs, they stop and re-plan.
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
   - **Even first-generation draw** [D17]: where the loading gene is drawn from scratch, the tool first draws a fuel type, each pickable fresh type of the problem being equally likely, and then sets the two genes to that type's loadings (Section 6.4, item 2).
   - **Generation 0**: the first generation of a GA run, made of random designs before any selection, crossover or mutation (Section 6.4, item 2).
8. **Changes in version 2.** The descriptor and fresh-gene rules are gathered in one place (Section 3, with the reason in Section 3.0; old Section 4 is merged into it). The resume rules use five named seed states (Section 7, F-0023). Topic (h) follows the toybwr change at commit 119ea0c and toybwr's own wording for a cycle length at the cap (Section 9, F-0038). Every point for Pete is marked, with options (item 5).
9. **Changes in version 3.** Two source lines only; no proposed text and no point for Pete changed. Section 2.3's source line adds AC-1 and revision 2 Section 5.2 for the per-core normalizations of item 2 (c) (F-0043). Section 2.4's source line no longer says that toybwr 2.0.0 may still be on main: toybwr 2.1.0 is on main since 2026-12-09 (PR 19), and E16 stays as a guard for a toybwr older than 2.1.0.
10. **Changes in version 4 (dispatch D-0004).** Pete's check-in 1 answers are written in:
    - **D8** (F-0009, option 1): ties in the never-silent fresh step break as the snap does; the same rule applies to the loading snap (Section 3.4, items 5 and 6).
    - **D9** (F-0014, option 3): a resume after a code change is allowed (Section 7.1, item 8).
    - **D10** (F-0015, option 2): the summary's two times (Section 7.1, item 7).
    - **D11 and D13** (F-0003, with F-0019 and F-0026; option 1 declined): Section 3 is rewritten. Descriptors are read and recorded, never dropped, and set no gene. The CP fresh gene is the assembly loading gene, with a library-wide scale and loadings from the toybwr data file or `[fuel.<type>]`; a one-type problem keeps its genes and skips the fresh mutation; two fresh types with the same loadings give a new warning, W6, in place of the refusal E12 (c); the `cpga` and `specpga` presets keep the old gene, pinned to (`enrichment_wt_pct`, `n_gd_rods`) (F-0054); a new error, E17, keeps the old gene to problems without a selection.
    - **D12 and D14** (F-0025): topic (h) is rewritten for toybwr 2.2.0's linear extrapolation of the cycle length (Section 9).
    - **New open point [F-0050]**: the default CP gene outside the two presets (box after Section 3.4; answered in version 6, [D17]).
    - Section 11 item 4: the F-0001 identity check now compares toybwr 2.0.0 with the frozen toybwr version (2.2.0 or later), on the presets' old gene.
11. **Changes in version 5 (dispatch D-0005).** No answer of Pete's changed. The changes follow the two prototypes (M3.4: `specpga` reaches toybwr 2.1.0's cap; M3.5: the loading gene's first generation leans to fuel A on the default problem) and the toybwr 2.2.0 code:
    - **[F-0055]** (with F-0073; answered in version 6, [D15]): a loading in `[fuel.<type>]` now replaces the data file's value, with a new warning W7, as decision #13 was put to Pete; descriptors keep the cross-check E12 (b). The fill-only reading of version 4 is the alternative in a box (Sections 3.3, 3.6, 3.7).
    - **[F-0050]** (with F-0064; answered in version 6, [D17]): the box after Section 3.4 holds the question as it is put to Pete now (options A, B, C and an add-on). The text is written to option A: the loading gene is the default, with an even first-generation draw (Section 6.4, items 1 and 2).
    - **[F-0053]** (with F-0062; answered in version 6, [D16], which chose option 2): Section 11 item 4 says what the developers check at the freeze, now that toybwr 2.2.0 changes `specpga`'s runs, with a box for `specpga` (options 1, 2, 3; written to option 1).
    - toybwr 2.2.0's names are final and it has no cap (item 6): the provisional marks, the k-eff fallback for the flag (restored in version 6, F-0081) and every cap branch are gone (Sections 3.3, 3.6, 9.3, 9.4, 11). On a toybwr before 2.2.0, which gives no flag, the flag is recorded as not known (Section 9.3; F-0081).
    - Section 9.1 states toybwr's measured accuracy of the extrapolation and what it does to the tool's fitness (F-0056, F-0074).
    - F-0065: the default frozen SPE design is the first *pickable* fresh type, and W6 also names a frozen design that the snap cannot load (Sections 3.4 items 7 and 8, 3.7, 5.1).
    - F-0076: E17 is in the table below and has its source in Section 3's source line.

12. **Changes in version 6 (dispatch D-0006).** Pete's part 2 answers are written in, and the three boxes are gone:
    - **[D15]**: the override with W7 (Sections 3.3, 3.6, 3.7), E17 and the absence of a cap stand as written; the fill-only reading of `[fuel.<type>]` is not chosen.
    - **[D16]** (F-0053): `specpga` is verified by the statistical match of spec Section 9.1 on the frozen toybwr only, with no exact check on toybwr 2.1.0; a failure is reported as toybwr's change and does not stop the freeze; its stored results count on the frozen version only if it passes (Section 11, item 4 (c); Section 3.8).
    - **[D17]** (F-0050 with F-0064 and F-0086): the loading gene is the default of every `cp` configuration, with the even first-generation draw; no fallback to option B (prototype M3.5b passed) and no add-on runs. Section 3.4 item 2 now says where the draw applies, among which types, and that it takes the same random numbers as revision 2's draw; it also says in one plain sentence what generation 0 is.
    - F-0081: on a toybwr before 2.2.0, which gives no `L_extrapolated`, the flag on an extrapolated cycle length comes from toybwr's own condition (the hot all-rods-out k-eff at the last depletion state at or above the critical target), so every toybwr version gives a flag, as version 4 said (Section 9.3).
    - toybwr 2.2.0's release commit (item 6) and its final measured accuracy (Section 9.1, NOTE-TOYBWR-220 update 05:10Z).

### Pete's answers at check-in 1, part 2 (no point is open)

| # | Question as put | Pete's answer (decision log, verbatim) | Where written in |
|---|---|---|---|
| 1 | **D15.** Confirm the spec revision 3 changes (delta v4 with the check-in 1 answers; config loading overrides the data file with a warning; old gene only without a selection, E17; extrapolation with no upper limit) and the new AC-4 wording | Chose "Confirm as written" | Sections 1 to 11 as written; the override and W7 in Sections 3.3, 3.6 and 3.7; E17 in Sections 3.4 item 10 and 3.7; no cap in Section 9; AC-4 in brief version 2 |
| 2 | **D16.** How should SPECPGA be verified now that toybwr 2.2.0 changes its runs? (F-0053) | Chose "Statistical match on 2.2.0 only" | Section 11, item 4 (c); Section 3.8. The decision log records: "no exact SPECPGA check; SPECPGA verified by the AC-3 statistical match on 2.2.0; a failed match is reported as toybwr's change. No AC-3 clause added." |
| 3 | **D17.** Which CP fresh-fuel gene should be the default? (F-0050 with F-0064; options A even first draw, B old gene unless selection, C as is, add-on 560/764 old-gene runs) | "I think in generation 0, the individuals should get random loadings from the available assembly pool, but the solution should be accelerated by using the checkerboard and periphery rules and loading still random assemblies there but giving them a batch average burnup.  In the intermediate region, the individuals can get random batch assignments and assemblies.  I think that would be the fairest way to start things off, and then the gen 0 individuals get the U/Gd genes from the random loads. Or did I misunderstand some part of the question/process?" The log records it as option A ("Liaison explained: even draw of fresh types from the allowed pool with genes set from the drawn type; heuristics already apply in generation 0; burnups come from depleting the common reference state to equilibrium, not assigned"); "M3.5b passed (t +0.40), so no fallback to B. No add-on runs. Card closed on A." | Section 3.4 items 1 and 2 (with the plain sentence on generation 0), Section 3.5 (Table 8), Section 3.8 (Table 11) |

## 1. Status line and Section 12 (Pete's decisions)

**Replace the status line's first sentence with:** "Status: revision 3, confirmed by Pete (2026-12-09, decisions #15 to #17). Revision 2 was approved by Pete (2026-12-08). Revision 3 adds the per-problem choice of fresh fuel types (Section 6.2), fuel data read from the data file and recorded (Section 6.3), the CP genome's assembly loading gene, with revision 2's gene kept for the `cpga` and `specpga` presets (Section 6.4), the default frozen SPE design under a selection (Table 10), the batch-map repair rule used when the twice-burned periphery is off (Section 5.3), resumable runs (Section 8.4), per-type fresh counts in every output (Section 8.2), flags on extrapolated cycle lengths (Section 8.2) and the stated feasibility criterion (Section 8.2)."

**Add to Section 12:**
"6. Fuel types (2026-12-08, decision #6): 'These types should be available for selection, but for any problem, the user should be able to specify what types are available for consideration on a problem specific basis'.
7. Dev-team start (2026-12-08, decision #7): the toy model version for the 10-seed runs is whatever `toybwr` is on main when the runs start; the CP reference state always comes from the default model; `spe.frozen_design` defaults to the first selected type in data-file order; the batch-map repair rule of the prototype is kept and documented. The preset match may compare across model identifiers only after a one-seed check per preset shows bit-identical results on both versions (F-0001, option 2).
8. Ties (2026-12-09, decision #8): the never-silent fresh step breaks ties as the snap does, the cheaper type, then the earlier type in data-file order, and a tie is exact equality of the computed distances. Pete: 'This sounds reasonable to me, approved as recommended.'
9. A resume after a code change (2026-12-09, decision #9) is allowed; each run file records its code version. Pete: 'Yes'.
10. The summary's times (2026-12-09, decision #10): the wall time of the last command, labelled so, and the total compute time. Pete: 'Yes'.
11. The CP fresh gene (2026-12-09, decisions #11 and #13). Pete declined dropping descriptors ('Rather than dropping descriptors can we clarify descriptors?') and described the genes he wants: 'in my mind these U and Gd genes represented a kind of total U235 and total Gd in the assembly' ... 'Perhaps we need an input when we call these libraries that calculates these U and Gd values as the assembly loading or a quantity that is representative of the load (like kg/m of height or something). that way the snapping will be the assembly design that gives the closest masses.' He chose the option put to him: 'OK, let's do Option A'. So the CP fresh gene is the assembly U-235 and Gd2O3 loading in kg/m, scaled over the whole library, with loadings from the toybwr data file and the tool's own table; one-type problems keep their genes; identical loadings warn; the `cpga` and `specpga` presets keep revision 2's gene (Sections 6.3 and 6.4).
12. Extrapolated cycle lengths (2026-12-09, decisions #12 and #14). Pete: 'if the reactor remains supercritical at the end of the depletion steps, a linear extrapolation is used to estimate the cycle energy so that we have differentiation in the fitness evaluation without performing exhaustive depletion calculations for candidates or individuals that we know are far from the desired cycle energy.' He chose 'Flag, and ask for extrapolation'. `toybwr` 2.2.0 provides the extrapolation; the tool uses it and flags each extrapolated cycle length (Section 8.2).
13. Spec revision 3 confirmed (2026-12-09, decision #15). Pete confirmed the revision 3 changes as written ('Confirm as written'): a loading given in the tool's fuel table overrides the data file's, with a warning (W7); the old gene only without a fuel selection (E17); extrapolated cycle lengths with no upper limit; and the amended AC-4 (brief version 2).
14. How `specpga` is verified (2026-12-09, decision #16). Pete chose 'Statistical match on 2.2.0 only': `specpga` is verified by the statistical match of Section 9.1 on the frozen toybwr version, with no exact check; a failed match is reported as toybwr's change (Section 9.1). For `specpga` this takes the place of item 7's one-seed check.
15. The default CP gene (2026-12-09, decision #17). Pete: 'I think in generation 0, the individuals should get random loadings from the available assembly pool, but the solution should be accelerated by using the checkerboard and periphery rules and loading still random assemblies there but giving them a batch average burnup.  In the intermediate region, the individuals can get random batch assignments and assemblies.  I think that would be the fairest way to start things off, and then the gen 0 individuals get the U/Gd genes from the random loads. Or did I misunderstand some part of the question/process?' His answer was read as option A, with the difference explained to him, and he closed the question on A: the loading gene is the default of every `cp` configuration, and where it is drawn from scratch each fresh location's type is drawn evenly from the allowed fresh types and its genes are set from that type (Section 6.4, items 1 and 2). Burned bundles get no assigned burnup: their exposures come from depleting the common reference state, as in revision 2."

Source: D6 to D17, F-0001.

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
3. **Where loadings come from.** [D15] From the data file: a toybwr 2.2.0 data file stores both loadings in every fuel-type record, and the tool reads them through `ToyBWR.fuel_loadings()`. A data file of an earlier version has none. And from `[fuel.<type>]` (Table 13), which may give either loading for any type of the data file. The table's value is used: it fills a loading that the data file lacks, and it replaces the data file's value where both give one. Where it replaces a different value, the tool warns (W7), naming the type, the loading, both values and that the table's value is used. `check` and the run file record the source of each loading ("data file" or "table"). A loading the table gives that equals the data file's value changes nothing and gives no warning. Descriptors keep the stricter rule of item 1: where the data file and the table both give a descriptor, they must be equal (E12 (b)).
4. **Which types need loadings.** With the loading gene, every fuel type of the data file needs both loadings, after item 3, because the gene's scale covers the whole library (Section 6.4, item 3); a type without them is an error (E12 (a)), and the message names every such type. With a data file of toybwr 2.0.0 or 2.1.0 (also when toybwr 2.2.0 reads it), the loading gene therefore runs only if `[fuel.<type>]` gives both loadings for every type of the data file. The old gene and the reference genome need no loadings, so they run on any of these data files.
5. **Values.** A descriptor or loading that is neither a number nor null (for example text, or true or false), and a negative loading, are errors (E12 (e)). A loading of zero is allowed: the library's types without Gd have a Gd2O3 loading of 0.
6. **Shown, never silent.** `python -m gatool check` prints, for each fresh type of the problem, its descriptors and its loadings with the source of each value (data file, table, or missing), and, with `cp`, the gene in use with the names, values and bounds of its two numbers, and any W6 or W7 warning (Section 6.4, item 7; item 3). Every run file records the same in the resolved configuration."

### 3.4 Section 6 (add Section 6.4, "The Fresh Genes")
"**CP genome.**
1. **Two genes per fresh location.** The fresh part of each CP gene is two numbers. `cp.fresh_gene` (Table 8) chooses which:
   - `loading` [D17] (the default for every `cp` configuration): the **loading gene**, the assembly's U-235 loading then its Gd2O3 loading, in kg/m (Section 6.3, item 2) [D13];
   - `enrichment_gd`: the **old gene**, revision 2's (`enrichment_wt_pct`, `n_gd_rods`) (item 10). The `cpga` and `specpga` presets set it (Table 11) [D13].
2. **Random numbers.** Both genes cross and mutate their two values exactly where revision 2 crosses and mutates its U and Gd values, the first value first. The old gene also draws them as revision 2 does, each value uniformly between its bounds. [D17] The loading gene draws differently wherever a gene's fresh values are drawn from scratch: in generation 0 when the fresh genes are open (every run without `spe`, and an SPE schedule whose first stage opens `fresh`), and for the newcomers of the SPE `random` debut. It does not draw from scratch in the `mutated` debut, which adds random steps to an elite's genes, nor where the fresh genes are closed (item 9). Where it draws, it takes for each gene (one per quarter-core location) one of the pickable fresh types of the problem (item 7), each equally likely, and sets the gene's two values exactly to that type's loadings (the even first-generation draw). It uses for this the same random numbers that revision 2's uniform draw uses for that gene's two values, so every later random number of the run is the same as with the uniform draw; this also holds when the problem has a single pickable type. The snap, the scale and the mutation steps are as in items 3 to 6. The run file needs no new entry for the draw: the types it draws among follow from the fresh types of the problem and W6 (item 7). Where the fresh genes are closed (SPE), they hold the frozen design's values (item 9), as before.
   **What generation 0 is** [D17]. Generation 0 is a set of random designs, made under the same rules as every later generation: the checkerboard (Region 0) and twice-burned periphery (Region 2) rules apply from generation 0 when they are on; each fresh location's fuel type is drawn evenly from the fresh types the problem allows, and its two genes are set from that type's loadings; and burned bundles are not given an assigned or average burnup: their exposures come from depleting the common reference state, cycle by cycle, as in revision 2.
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

### 3.5 Section 5.5, Table 8 (add a row; replace the meaning of `cp.sig_fresh`)

| Parameter | Default | Meaning |
|---|---|---|
| `cp.fresh_gene` | `loading` [D17] | The CP fresh gene (Section 6.4, items 1 and 2): `loading` (the assembly U-235 and Gd2O3 loadings, kg/m, with the even first-generation draw) or `enrichment_gd` (revision 2's enrichment and Gd-rod gene; only without a selection, E17) |
| `cp.sig_fresh` | 0.25 | Mutation standard deviation of each of the two fresh-design values, as a share of its range (Section 6.4, items 3 and 4) |

The sentence after Table 8 becomes: "The fresh-design part of each gene, its bounds and its scale follow Section 6.4."

### 3.6 Section 6, Table 13 (replace)
"**Table 13.** `[fuel.<type>]`: the tool's own fuel table. It supplies descriptor values that the data file lacks (Section 6.3, item 1); where both give a descriptor for the same type and key, they must be equal (E12 (b)). [D15] It supplies assembly loadings for any type of the data file (Section 6.3, item 3): a loading in the table is used, and where it replaces a different value of the data file the tool warns (W7). Its keys are the data file's names: `enrichment_wt_pct`, `gd2o3_wt_pct`, `n_gd_rods`, `u235_kg_per_m` and `gd2o3_kg_per_m` (the last two as in toybwr 2.2.0). Any other key is an unknown parameter (E6). Its default rows give revision 2's A and B descriptors and no loadings; the user may add rows and keys.

| Type | `enrichment_wt_pct` | `n_gd_rods` |
|---|---|---|
| A | 4.2 | 8 |
| B | 3.6 | 5 |

Revision 2 called these two descriptors `u235_wt` and `n_gd`; revision 3 uses the data file's names so that the cross-check (and, for loadings, the override) compares like with like. The old names are refused (E6) with a message that gives the new ones. A `[fuel.<type>]` table that the user gives for a type that is not in the data file is an unknown parameter (E6); a default row for such a type is ignored."

Revision 2's paragraph after Table 13 ("The descriptor names are not fixed ... the CP fresh gene then carries one number per descriptor ...") is replaced by: "The CP fresh gene does not depend on the descriptors a library uses: it is the assembly loading (Section 6.4). A later library with other or more descriptors needs no change to the tool; the tool records the three descriptor keys of Section 6.3, item 1."

### 3.7 Section 7.2, Table 14 (replace E12; add E17) and Section 7.3, Table 15 (add W6)

| Code | Condition | Reason |
|---|---|---|
| E12 | (a) With `cp`, a value the gene in use needs is missing after Section 6.3: with the loading gene, a fuel type of the data file without both loadings; with the old gene, a fresh type of the problem without `enrichment_wt_pct` or `n_gd_rods`. The message names the types and, for loadings, says that toybwr 2.2.0 data files carry them and that `[fuel.<type>]` can give them. (b) A `[fuel.<type>]` descriptor differs from the data file's value for the same type and key ([D15]: a loading that differs is W7, not an error). (d) With `spe`, `spe.frozen_design` is not a fuel type of the data file. (e) A descriptor or loading that is neither a number nor null, or a negative loading | The CP genome needs both gene values for every type its scale and its snap use; the two sources of descriptors must agree |
| E17 | `cp.fresh_gene = "enrichment_gd"` with `fuel.fresh_types` set | The old gene is revision 2's gene on the default problem, kept so the presets stay exact (Section 6.4, item 10) |

E17, like E13 to E16, is found before any seed starts and listed with every other error (exit code 2). Letter (c) of E12 is no longer used: fresh types that the gene cannot tell apart now warn (W6) instead of stopping the run [D13].

| Code | Condition |
|---|---|
| W6 | With `cp`: two or more fresh types of the problem have the same two values of the gene in use, so the snap can never load some of them (Section 6.4, item 7). The warning names each type that can never be picked and the type picked in its place, and, with `spe`, a named `spe.frozen_design` that is one of them (F-0065) |
| W7 | [D15] A `[fuel.<type>]` loading differs from the data file's loading for the same type (Section 6.3, item 3). The warning names the type, the loading, both values, and says that the table's value is used |

### 3.8 Section 5.8, Table 11, and W1 (replace two rows; add to W1) [D17]

| Preset | Variant | Changes from the defaults |
|---|---|---|
| `cpga` | `cp` | `cp.fresh_gene = "enrichment_gd"` |
| `specpga` | `cp+spe` | `cp.fresh_gene = "enrichment_gd"` |

W1 (add): "The stored results of `cp` and `cp+spe` were made with revision 2's gene, so a `cp` configuration with the loading gene has no stored results (W1)." [D16] The stored `specpga` results count under the frozen version's identifier only if `specpga` passes the statistical match of Section 9.1 there at the freeze (Section 11, item 4 (c)); if it does not, `specpga` on the frozen version warns W1.

Source for Section 3: D11 and D13 (quoted in Section 1), D8, AC-3, AC-8, AC-2, AC-4 (brief version 2, as amended by F-0051 and confirmed by D15), spec rev 2 Section 6 ("checks that they agree with its own table where both exist", kept for descriptors), D13's "loadings from toybwr data with GA-config override" for the loadings' W7 (F-0055 with F-0073), confirmed by D15, UC-004, toybwr 2.2.0 at 433a6d5 (loading keys, `fuel_loadings`, `loading_basis`, library ranges, A and B's `gd2o3_wt_pct` 5.0 and 3.75; NOTE-TOYBWR-220), toybwr 2.1.0 (the three descriptor keys, `toybwr.checks.DESCRIPTOR_KEYS`), F-0003, F-0008, F-0009, F-0019, F-0024, F-0026, F-0050 and F-0064 (the default gene and the even first-generation draw; M3.5's results), D17 (option A, quoted in Section 1, item 15), F-0086 and prototype M3.5b (where the draw applies, among which types, and its random numbers: `build/calcs/loading_gene_draw.md`), F-0054, F-0065 (the SPE debut's draws on a one-pickable problem; an unpickable frozen design in W6). **E17** rests on D13 ("cpga/specpga presets keep the old gene"): the old gene is kept only so that the presets' default problem stays exact, and on a selection it would need version 3's descriptor rules again (A and B's null `gd2o3_wt_pct` at 2.1.0, and `n_gd_rods` = 12 for every Gd library type, so a range of zero), which decision #11 moved away from (technical alternative 15; F-0076).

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

**How good the estimate is, and what it does to the fitness.** [F-0056] The toybwr team measured the extrapolated cycle lengths against lengths from longer depletion calculations (final figures, 2026-12-09). The estimate is too long, and more so the further it reaches: on the default problem the median overestimate is 14 EFPD up to one depletion step past the window, 92 EFPD at one to two steps, 187 EFPD at two to three, 300 EFPD at three to four and 370 EFPD at four to six steps (one step is 97.83 EFPD on the default problem). The ranking of designs by cycle length holds well: the rank correlation (Spearman) between extrapolated and resolved cycle lengths is 0.970 on the 560 core and 0.962 on the 764 core. The tool's fitness rewards the cycle length through `eoc` (cycle length / target, Section 9.2) with no upper limit, so an extrapolated cycle length raises a design's score, and an overestimate raises it more than the design deserves. On the 240 core, among the stored preset runs only `specpga`'s reach more than two steps past the window, where toybwr 2.2.0 differs from 2.1.0 (prototype M3.4). On the 560 and 764 cores, whose reference patterns are already past the window, many designs will be extrapolated, and some may rank higher partly because of an overestimate. The tool changes nothing here: it flags and counts every extrapolated cycle length (Sections 9.3 and 9.4), and the report states these figures. A limit on the `eoc` reward would be a new decision."

### 9.2 Which figures use the cycle length
"The cycle length enters the tool only as the cycle length in EFPD (`L_efpd`): in the `eoc` figure of Table 4 (cycle length / target EFPD, a reward in the selection fitness and in F_ref), in the `cost_per_efpd` figure (off by default; the appeal with `ss`), and in the reported EFPD and cost per 100 EFPD. No figure of the tool uses the toy model's shortfall (target EFPD minus the cycle length, or zero). So the extrapolation changes `eoc`, F_ref and `cost_per_efpd` of a design that is still supercritical at the end of the window: its cycle length, and its `eoc` reward, can be larger than the longest cycle length toybwr 2.1.0 reports. Its shortfall would not change, because every such design is already past the 620 EFPD target (the 7-step window ends at 684.78 EFPD)."

### 9.3 Section 8.2 (add to item 1, per design)
"... settling residual, and a cycle-length flag. `efpd_extrapolated` is true when the toy model extrapolated the design's cycle length past the end of its depletion window. The tool takes it, unchanged, from the toy model's own per-design flag `L_extrapolated` (toybwr 2.2.0 and later). A toybwr before 2.2.0 gives no such flag; the tool then sets it by the toy model's own condition for extrapolating: true when the hot all-rods-out k-eff at the last depletion state is at or above the critical target (F-0081). toybwr 2.0.0 and 2.1.0 extrapolate under exactly that condition (up to their old cap), and toybwr 2.2.0 sets `L_extrapolated` under it, so the flag means the same on every toybwr version and is counted on every version. The run file records the end of the depletion window in EFPD for the problem, as the model gives it: 684.78 EFPD (7 steps) on the default problem and on a selection of A and B only, and 1076.09 EFPD (11 steps) on a selection that holds a library type. The tool fixes no value, and toybwr 2.2.0 has no upper limit on the extrapolation, so there is no cap to record. How far a cycle length was extrapolated is the recorded cycle length minus the recorded end of the window."

### 9.4 Section 8.2 (add to items 2 and 3)
"The summary and the compare table give, per configuration, how many reported designs have an extrapolated cycle length, and mark each such design in the per-seed lines."

Source: D12, D14 (quoted in Section 1, item 12), F-0002 (Expected: "how the tool reports a design whose EFPD is at the cap (for example a count per run and a flag on the reported design)"), F-0025, toybwr 2.2.0 at 433a6d5 (`L_extrapolated` and `L_extrap_efpd` in every evaluation result; `ToyBWR._cycle_length` with no upper limit; NOTE-TOYBWR-220 and its 03:41Z update; the 05:10Z update gives the final measured accuracy of Section 9.1), toybwr 2.2.0 release commit 576c314 (`toybwr/` equal to 433a6d5's), toybwr 2.0.0 (main before PR 19, dbd6484) and 2.1.0 at commit 119ea0c (the old cap at two steps past the window; `keff` in every evaluation result and the model's `k_target`, the extrapolation condition used by the flag on those versions), F-0038, F-0053, F-0056 and F-0074 (the accuracy paragraph of Section 9.1), F-0081 (the flag on a toybwr before 2.2.0, by toybwr's own condition). Pete accepted the flags as a new output (decision #14, "Flag, and ask for extrapolation"). The fitness is unchanged: it uses whatever cycle length the toy model gives.

## 10. Topic (i): the feasibility count (added; from README §4)

### 10.1 Section 8.2, item 1, history (replace "feasibility count")
"... the feasibility count (the number of designs in the generation with no PBPR excess in any state up to the target and an SDM at or above SDM_min, that is, within both limits of Table 4) ..."

Source: AC-9 (README §4 "Hard-coded values", added by the Checker: the prototype counted f_pbpr = 0, f_sdm = 0 and f_k < 1e-3, a criterion the spec does not state). I dropped the criticality term because Table 4 gives `k` no limit; the count now follows the figures that have one. No stored result uses this count.

## 11. Smaller consequential changes

1. **Section 8.1** (add to the command list): `python -m gatool run --variant cp --fresh-types E45G4,E46G4,E47G4 --core 560` (a selection needs the loading gene, so the example names the variant, not the `cpga` preset, E17) and, in the TOML example, `[fuel]` with `fresh_types = ["E45G4", "E46G4", "E47G4"]`. Source: AC-5.
2. **Section 8.2, item 4** (add): "**Failed seeds:** an error inside one seed's process is written to `run_seed<k>.error.txt` with its traceback; the other seeds go on; the summary covers the complete seeds; the tool ends with exit code 1 and names the failed seeds. A failed seed is partial, so the next run of the same command runs it again (Section 8.4)." Source: AC-9 (README §4 "Error handling": a worker exception ended the run with a traceback).
3. **Section 8.3** (add tests): "8. **Selection:** every valid combination runs the short configuration with a selection of library types on each core, with regions and reference state from the default model and the model's own depletion window; `["A", "B"]` given explicitly carries a selection part in its identifier; E13 to E17 each refused. 9. **Fuel data and genes:** on a toybwr 2.1.0 or later data file the three descriptors are read and recorded for every fresh type, no other key of a record becomes a descriptor, and a missing descriptor is shown, not refused; loadings come from the data file or `[fuel.<type>]`, a table loading that differs from the data file's is used and warns W7 with both values, a descriptor conflict is E12 (b), a type without loadings under the loading gene is E12 (a), and a data file of toybwr 2.1.0 read by toybwr 2.2.0 gives no loadings and runs `ref` and the old gene; the loading gene's bounds are the same under any selection of one data file; generation 0 of the loading gene draws each pickable fresh type equally often (within sampling scatter), never an unpickable one, starts each gene on its type's loadings, and leaves every later random number of the run as the uniform draw leaves it, also on a one-pickable problem; the SPE `random` debut draws the same way; the snap loads the type with the closest loadings, with the tie rule of Section 6.4, item 5 on three-type cases; a one-type problem keeps its genes and never mutates them (both genomes); two fresh types with the same loadings give W6 naming the type that can never be picked, and an unpickable `spe.frozen_design` is named in W6; the old gene is exactly (`enrichment_wt_pct`, `n_gd_rods`) on a data file in which A and B also carry a `gd2o3_wt_pct`. 10. **Resume:** a run stopped part-way and repeated into the same folder gives the same run files as an unbroken run, except the fields of Section 8.4, item 9; each of the five seed states is met (a partial seed includes one whose JSON file belongs to the run but whose text file is missing); E9 refuses a foreign and an unreadable seed and leaves the folder unchanged. 11. **Extrapolation flags:** a design whose cycle length the toy model extrapolated carries `efpd_extrapolated` equal to toybwr's `L_extrapolated`, and the summary counts it; on a toybwr that gives no `L_extrapolated`, the flag equals toybwr's condition (hot all-rods-out k-eff at the last depletion state at or above the critical target); the recorded window follows the model's window (7 and 11 steps); the 560 and 764 reference patterns, past the old cap, are flagged with their full extrapolated length." Source: AC-2, AC-4, AC-5, Section 8.4, D13, D14, D15, D17, F-0050, F-0055, F-0065, F-0081, F-0086.
4. **Section 9.1** (add): "The developers freeze the numbers on the `toybwr` version on main at that time, 2.2.0 or later, whose model identifiers differ from the stored results' `bwr-toy-2.0.0+data.4b40e548443b`. toybwr 2.2.0 changes a cycle length only where toybwr 2.1.0 stopped at its old cap. The stored runs of `reference`, `cpga`, `afga` and `ssga` never reach the old cap; every stored `specpga` run does (prototype M3.4). Before the statistical match, the developers check, with the frozen code:
   (a) that the frozen toybwr gives the same evaluation results as toybwr 2.1.0, bit for bit, for every loading that `cpga` seed 0 and `specpga` seed 0 evaluated on toybwr 2.1.0 (as recorded by prototype M3.4b) whose cycle length there is below the old cap, and, for a loading at the old cap, a cycle length at or above it, flagged as extrapolated; that toybwr's flag is set exactly where the core is still supercritical at the last depletion state, which is where 2.1.0 extrapolated too; and that seed 0 of `reference`, `cpga`, `afga` and `ssga` has no evaluation that reaches the old cap;
   (b) that `reference`, `cpga`, `afga` and `ssga` (`cpga` on its old gene) give bit-identical results on toybwr 2.0.0 and on the frozen version, seed 0 each, the flag on extrapolated cycle lengths included. Only then may the statistical match of these four presets compare across the two identifiers. W1 and the run file's verified flag then treat their stored results as results under the frozen identifier too;
   (c) [D16] `specpga`, by the statistical match only: there is no exact check, on any toybwr version. On the frozen version the developers run `specpga` seeds 0 to 9 and compare them with the 10 stored runs by this section's rule, as a pass or a fail: Welch |t| < 2.1 on each of the five figures, a failing figure rerun with 10 more seeds, and the mean best F_ref at generations 10, 25, 50 and 75 within two standard errors of the stored mean. The report gives the result, with the number of reported designs whose cycle length is extrapolated. A failure is reported as the effect of toybwr's change, not as a fault of the tool, and does not stop the freeze. If `specpga` passes, its stored results count under the frozen identifier too, as for the other four presets; if it fails, they do not, and `specpga` on the frozen version warns W1.
The compare command still refuses mixed identifiers." Source: F-0001 (decision #7, option 2), D16 (quoted in Section 0's table; F-0053, option 2), F-0020, F-0053 with F-0062, M3.4 (`build/calcs/extrapolation_exposure.md`), M3.4b (`build/calcs/extrapolation_220_build.md`: the four presets unchanged and the rows below the old cap bit-identical on the 2.2.0 build; `specpga`'s figures on it), D13, D14, toybwr 2.2.0 (rows below the old cap unchanged; NOTE-TOYBWR-220). AC-3 is unchanged (D16 adds no clause to it).
