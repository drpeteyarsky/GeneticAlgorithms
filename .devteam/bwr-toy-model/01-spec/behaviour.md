---
id: SPEC-BEH-001
type: spec-behaviour
author_role: architect
milestone: MC-02
version: 5.9
status: in-review
owner: customer
inputs: ["D-0050 (T-MC02-2)", log/feedback/FB-0002.md, log/feedback/FB-0003.md, "log/decisions.md (rows 31, 32, 33)", findings/F-0700, findings/F-0701, findings/F-0780, findings/F-0781, "SPEC-COMP-MC02-LOADINGS (v1, written with this version)", "SPEC-COMP-MC02-EXTRAP (v1, written with this version)", "build/calcs/CALC-021-proto-extrapolation.ipynb", "SPEC-TECH-001 (v7.24)", "D-0040 (T-MC01-2)", "log/decisions.md (rows 24 and 25)", findings/F-0406, findings/F-0407, findings/F-0408, "SPEC-COMP-MC01-FUELLIB (v1, written with this version)", "SPEC-TECH-001 (v7.20)", "D-0035 (T-M4.13-2)", "D-0034 (T-M4.13-2)", "log/decisions.md (rows 18, 19, 20)", "SPEC-COMP-M4.13-CELLS (v1)", "SPEC-TECH-001 (v7.18)", "SPEC-BEH-001 (v5.4)", "D-0031 v1.1 addendum (F-0356 item 5: re-quote decision #17 from the rewritten row 17)", "log/decisions.md (row 17, rewritten into its columns)", "findings/F-0356", "D-0031 (the Team Lead's assignment to the Architect: decision #17 final text; clear the PENDING (decision #17) marks of B-8.0, B-10.4 and 1.2; quote decision #17 as the log records it)", "log/decisions.md (row 17, decision #17)", "findings/F-0337", "SPEC-TECH-001 (v7.15: 6.6.1, 12, 12.1.2)", "SPEC-BEH-001 (v5.2)", "D-0028 (the Team Lead's assignment to the Architect, item 2: the F-0337 ruling, option (A))", "findings/F-0337 (with the Team Lead's D-0028 ruling)", "SPEC-BEH-001 (v5.1)", "D-0027 (the Team Lead's assignment to the Architect, item 2: the F-0334 ruling)", findings/F-0334, "CALC-012 (v4, Part C: the final version 2.0.0)", "docs/bwr-toy/manual/bwr-toy-manual.md (section 12.2, Table 12-2)", "D-0018 (the Team Lead's assignment to the Architect, item 3: the F-0271 ruling)", findings/F-0271, "docs/fragments/M4.8-batch-dependence.md (v2)", "D-0017 (the Team Lead's assignment to the Architect, items 3 and 4: the F-0259 ruling and the F-0262 item 1 check)", findings/F-0259, findings/F-0262, "CALC-005 (v2, Part B)", QA-RERUN-CALC-005, "log/decisions.md (rows 3 and 16)", "D-0016 (the Team Lead's assignment to the Architect, item 6)", "log/decisions.md (rows 13 and 16)", "findings/F-0144 (option 1 text)", "log/decisions.md (rows 14 and 15)", "SPEC-BEH-001 (v4)", "SPEC-TECH-001 (v6.3, v7)", F-0240, "CALC-007 (v5 Conclusions)", "D-0014 (Team Lead's assignment, item 7)", BRIEF-001 (v5), UC-001, SPEC-BEH-001 (v3), SPEC-TECH-001 (v3), PLAN-MS-001 (v3), RCR-001, EXT-CPGA-001, CALC-001 (v2), CALC-002 (v2), F-0020, F-0021, F-0022, F-0023, F-0080, F-0125, F-0126, F-0127, F-0128, F-0132, "decision #12", "decision #13", D-0008]
visible_to: [team-lead, liaison, architect, planner, engineer, test-engineer, qa-reviewer, writer, researcher, beta-tester, release-manager]
---

# Behaviour specification: toy BWR core model, hardened for GA comparisons

## 0. Change notes

### 0.000000000000 Version 5.9 (dispatch D-0050, task T-MC02-2, cycle MC-02, release 2.2.0, 2026-12-09)

Assembly loadings and the uncapped cycle length, a minor release with no separate specification gate (A14.3). Only what the three decisions change is added or replaced; nothing else is narrowed.

| Change | Items | Basis |
|---|---|---|
| Assembly loadings for every fuel type on one stated basis, the load-time check, the method, older files still accepted | B-9.12 (sentence added), B-13.8 (item 4 and a sentence added), B-14.1 to B-14.6 (new section 19) | FB-0002, decision #31 |
| A and B state their Gd2O3 content: 5.0 and 3.75 wt% | B-13.2 (sentence replaced), B-14.2 | FB-0002, decision #32 |
| The cycle length is extrapolated past the depletion window with no upper limit, flagged and sized in the results; numbers move only where the old limit was reached | B-1.5 (sentence added), B-8.4 (change (e) added), B-8.5 (sentence added), B-13.6 (two sentences replaced), B-14.7, B-14.8 | FB-0003, decision #33 |
| Documentation of both | B-14.9 | FB-0002, FB-0003; decisions #31, #33 |
| Traceability | sections 15, 16 | #31 to #33 |

### 0.000000000000 Version 5.8 (decision #26, cycle MC-01, 2026-12-08)

Liaison records the customer's decision #26 (card 2, option 0, "Longer window when types are chosen", 21:07:48Z) in B-13.5 (last sentence replaced) and B-13.6 (sentences added), using the Architect's wording from SPEC-COMP-MC01-FUELLIB v1.4 section 9.2. B-13.8 and B-13.9 unchanged.

### 0.000000000000 Version 5.7 (dispatch D-0040, cycle MC-01, release 2.1.0, 2026-12-08)

This version records decisions #24 and #25. They add the fuel-type library, the per-problem choice of fresh types, and the documentation of both. They lift the "new fuel types" exclusion of B-0.4. They change no existing number: with no choice of fresh types, every result is the same as in 2.0.0, bit for bit, and only the version identifier changes. This is a minor release, so there is no separate specification gate (A14.3); decision #24 is the authority for every changed item.

- **Decision #24** (row 24). The question put: "(Change request) Fuel-type library, per-problem selection, library chapter". The customer's answer, verbatim: "I need a model feature added to the toy bwr - can you have the dev-team work on an urgent change/update request. ... enrichments ranging from 4.2 percent to 4.9 percent in 0.1 percent increments with and without Gd with Gd loadings ranging from 2 to 8 percent in increments of 2 ... include a chapter that describes the full library of fuel types with their respective LRM curves. The documentation should provide the basis for how the curves were approximated or derived." + 18:53Z "These types should be available for selection, but for any problem, the user should be able to specify what types are available for consideration on a problem specific basis". The logged change: "Urgent maintenance cycle MC-01, release 2.1.0 (minor). Items F-0406..F-0408 are "now" (customer asked, urgent). Liaison's readings posted in the thread 18:5xZ; A/B unchanged and default."
- **Decision #25** (row 25). The question put: "Decision card: how to read "Gd loading 2 to 8 percent" (8 Gd rods at wt% Gd2O3 [recommended] / 12 Gd rods / assembly-average)". The customer's answer, verbatim: Chose "Gd2O3 wt% in 12 Gd rods" (decision card, 18:56Z). The logged change: "Library Gd levels = wt% Gd2O3 in each of 12 gadolinia rods per assembly. A (8 rods) and B (5 rods) stay unchanged, outside the library family. D-0040 edited before staging."

| Change | Items | Basis |
|---|---|---|
| "New fuel types" is no longer excluded; the fuel-type library is the one addition, with curves of the existing two-mode form | B-0.4 | #24 |
| I can give the fresh types of a problem when I build the model | B-1.1 | #24; F-0407 |
| Command-line option `--fresh-types` | B-3.9 (new) | #24; F-0407 |
| The version identifier also names the choice of fresh types | B-5.4 | #24; F-0407 |
| Errors of the new inputs | B-9.12 (new) | #24; F-0406, F-0407 |
| Documentation of the library and the choice | B-11.9 (new) | #24; F-0408 |
| New section 18: the library (B-13.1 to B-13.3), the default problem unchanged (B-13.4), the choice of fresh types and what it does to the candidates (B-13.5, B-13.6), the identifier (B-13.7), errors (B-13.8), version 2.1.0 and its check (B-13.9), documentation (B-13.10) | 18 | #24, #25; F-0406 to F-0408 |
| Terms: fuel-type library, descriptors, Gd rod, wt% Gd2O3, single-mode curve, choice of fresh types, default problem | 1.3 | #24, #25 |
| Decisions #24 and #25 in the traceability and decisions tables | 15, 16 | #24, #25 |

**Not changed.** Every existing number, name, default, result key and message; the physics of types A and B; the limits of B-8.2; the existing tests (B-2.3), which keep passing on the default problem. The brief is not changed; a proposed acceptance criterion for the library is in SPEC-COMP-MC01-FUELLIB section 9, for the Liaison to present.

### 0.00000000000 Version 5.6 (CALC-015 Conclusion 8, milestone M4.13, 2026-12-08)

Text only. B-7.6 said that random loadings meet the shutdown margin on the final version. A few do not. It now says that the shutdown margin decides no loading's feasibility on any core, because every loading that violates it also violates the bundle power limit. Decision #20's question, quoted in 5.5's note, stays as logged. SPEC-TECH-001 v7.19 8.7 gives the counts.

### 0.0000000000 Version 5.5 (dispatch D-0035, milestone M4.13, 2026-12-08)

This version records decisions #18, #19 and #20. They add one approved number-moving change, the corrected control cells, and change what this layer says about the control cells, the shutdown margin and the flux-check exception. They change no other requirement.

- **Decision #18** (row 18). The question put: "Pete (2026-12-04): "I found an error in the control cell definitions in Figure 1. There should be a central control blade so the first control cell in the quarter core should have only one node. Along the upper face of the quarter core symmetry plane, the control cells should have two assemblies. The same is true for the westward symmetry plane... the blades have been accidentally shifted by one assembly location in each lateral direction." and "there should not be blades in the edge locations that do not have a full control cell of four assemblies, which can occur near the core periphery." Card: fold the fix into 2.0.0 before the PR? Options: fix in 2.0.0 now / ship 2.0.0, fix in 2.1.0 / keep holding. Liaison recommended fix now." Pete's answer, verbatim: Chose "Fix it in 2.0.0 now" (decision card, 2026-12-08 03:08Z). The logged change: "Control cells are centred on the core centre: cell block = (node+1)//2 in each direction (centre cell 1 quarter node, symmetry-plane cells 2, interior 4). A cell gets a blade only if it has 4 assemblies in the full core; other edge assemblies are never rodded (240: 17 bladed cells, 11 unrodded nodes; 560: 39/11; 764: 52/14). Octant symmetry kept. Number-moving; folded into 2.0.0 (tag is local; re-tag). Earlier sign-off (2026-12-02 20:30Z) covered the docs package; Pete also asked (20:32Z) for a STAND-ALONE programmer's manual mapping theory to code, written after this fix, before the PR. Come back to Pete if the decision #17 map set/values change or if any data retuning (e.g. shutdown margin) seems needed."
- **Decision #19** (row 19). The question put: "F-0376 (trigger 3): the reference GA/CPGA use m.cell / m.n_cells as region-crossover regions; decision #18 changes them (240: 17 -> 22). Options: (1) follow corrected cells, all incl. unbladed (no GA code change); (2) bladed cells only (small GA change); (3) keep old 2x2 blocks (small GA change). Liaison recommended 1." Pete's answer, verbatim: Answered "1" in the thread (2026-12-08 04:20Z), after an explanation of the question. The logged change: "Option (A) of F-0376: `cell`/`n_cells` follow the decision #18 cells, with a new additive `cell_bladed` flag; GA and CPGA cross over on the corrected cells; no GA code change; EXT-CPGA-001 names and calls unchanged, values change (notice to CPGA thread)."
- **Decision #20** (row 20). The question put: "Accept the new measured results and build the corrected blades? (F-0377 trigger 1: SDM stops binding on all cores, ref SDM +0.014/+0.021/+0.023 dk, random SDM violations ~1/3 -> 0%; PBPR still binds. F-0378 trigger 2: 764 slow set becomes {330,331,332,333,340}, worst warm 1.3416e-4 set 340, worst flat 1.2543e-4 set 331.) Options: accept, SDM non-binding / accept maps, retune SDM / hold. Liaison explained "binding" on request. Stuck rod kept as symmetric set (stated default, no objection)." Pete's answer, verbatim: Chose "Accept, SDM non-binding" (decision card, 2026-12-08 04:18Z). The logged change: "Build as prototyped; no data change; SDM computed as today and documented as non-binding; stuck rod = symmetric set among bladed cells; the five 764 maps held to their measured values (2.x V-13 rule), sets 334/335/339 back to 1e-4."

| Change | Items | Basis |
|---|---|---|
| The corrected control cells are an approved change, with its own model version and report | B-0.1, B-8.4 (d) | #18 |
| New item: what the control cells are, which assemblies are never rodded, the shutdown margin's stuck rod, and that the shutdown margin does not bind on the final version; Figure 1 shows the cells | B-7.6 (new) | #18, #20 |
| GA code keeps working unchanged; its crossover regions follow the corrected cells | B-7.6, B-12.4 note | #19 |
| The flux-check exception on the final version: five loadings of the 764-assembly core, up to 1.3416 × 10⁻⁴ | B-8.0 (fifth bullet), B-10.4 | #20; #17 |
| The batch-effect numbers of B-1.9 were measured before decision #18; CALC-012 v5 replaces them | B-1.9 | #18 |
| Terms: control cell, bladed cell | 1.3 | #18 |
| Decisions #18 to #20 in the decisions table and the traceability table | 15, 16 | #18 to #20 |

**Not changed.** Decision #14's rule for a new solve method; the B-8.2 limits; the data; the hot worth.

### 0.000000000 Version 5.4 (D-0031 v1.1 addendum, milestone M5, 2026-12-02)

Text only. The Liaison rewrote row 17 of `log/decisions.md` into its proper columns (F-0356 item 5). The v5.3 quote in change note 0.00000000 came from the old single cell, so section 16 no longer matched the log. I re-quoted decision #17 from the new columns. No requirement, number or wording of B-8.0, B-10.4 or 1.2 changes: the new row gives the same facts B-8.0 states (eight 764 loadings; worst 2.2234 × 10⁻⁴ warm started; k-eff within the limit; every other loading at 1 × 10⁻⁴; the manual and the guide state the numbers; decision #14 still applies to a new method).

- **Decision #17** (row 17 of `log/decisions.md`, as rewritten). The question put: "How should the flux check treat the 764 core's slow maps at hot worth 0.22? (decision card; options (0) accept measured, document it; (2) and (3) as in SPEC-TECH-001 v7.11 12.1)" Pete's answer, verbatim: Chose "Accept measured, document it" (decision card, 2026-12-02 12:32Z). The logged change: "Option (0) final: the eight 764 maps (sets 330-335, 339, 340) are held to their own measured per-map values (V13_MAP_RECORD; worst 2.2234e-4 warm start, set 330; worst flat start 1.9026e-4, set 333); every other map stays at 1e-4; k-eff within 1e-6 on all; the manual and guide state the numbers (SPEC-TECH-001 v7.15 12.1.2). Decision #14 still applies to any new solve method. Check-in summary: no objection raised after two nudges; accepted as no objection (TL ruling D-0031); the tag is local and movable."

| Change | Items | Basis |
|---|---|---|
| The #17 row quotes the answer and the change from the rewritten log columns | 16 | #17 (row 17); F-0356 item 5 |

**Not changed.** The v5.3 change note keeps its quote of the old cell, as the record of what v5.3 read.

### 0.00000000 Version 5.3 (dispatch D-0031, milestone M5, 2026-12-02)

This version records decision #17 and removes the three "PENDING (decision #17)" marks of v5.2. It changes the stated exception to the flux check, as Pete decided. It changes no other requirement.

- **Decision #17** (row 17 of `log/decisions.md`). Row 17 holds the question, Pete's answer and the change in one cell. Verbatim: "How should the flux check treat the 764 core's slow maps at hot worth 0.22? Pete chose option (0) "Accept measured, document it" (decision card, 12:32Z): the eight 764 maps (sets 330-335, 339, 340) are held to their measured per-map bounds (V13_MAP_RECORD, worst warm 2.2234e-4, flat 1.4665e-4); every other map stays at 1e-4; the manual and guide state the measured numbers. Provisional option (0) text becomes final. Check-in summary: no objection raised by Pete after two nudges; treated as no objection (Liaison note), tag is local and movable."

| Change | Items | Basis |
|---|---|---|
| The exception to the flux check is now stated as measured on the final version 2.0.0: eight strongly uneven, deeply rodded loadings of the 764-assembly core, with flux differences up to 2.2234 × 10⁻⁴ against the limit of 1 × 10⁻⁴; k-eff within the limit; each of the eight held to its own measured difference; every other loading at 1 × 10⁻⁴; the manual and the user guide state the measured numbers. The earlier figure (one loading, 1.008 × 10⁻⁴ from a flat start and up to 1.0296 × 10⁻⁴ warm started) is kept as the figure for the versions before the hot worth change. The PENDING mark goes | B-8.0 (fifth bullet) | #17 (row 17); #14 (row 14) |
| "which has one exception (B-8.0)" becomes "which has a documented exception on eight loadings of the 764-assembly core (B-8.0)". The PENDING mark goes. The rule for a new method is unchanged | B-10.4 (second paragraph) | #17 (row 17); #14 |
| No item is pending; the PENDING bullet of v5.2 goes | 1.2 | #17 (row 17) |
| Decision #17 is added to the decisions table, and its heading names M4 | 16 | #17 (row 17) |
| Traceability row for decision #17 | 15 | #17 (row 17) |

**Not changed.**
- Decision #14's requirement: a new solve method passes the flux check outright, on every loading, with no exception.
- B-8.3 keeps its example (decision #14).
- The numbers in B-8.0 come from SPEC-TECH-001 v7.15 6.6.1 (CALC-006 v4.3), which gives the same values the decision row quotes. The row's "flat 1.4665e-4" is the flat-start value of the worst loading (set 330). The largest flat-start value of the eight is 1.9026 × 10⁻⁴ (set 333). B-8.0 states only the largest difference.
- F-0337 is closed with this version.

### 0.0000000 Version 5.2 (dispatch D-0028, milestone M5, 2026-12-02)

This version adds three marks and changes no requirement. In F-0337 I found that B-8.0 and B-10.4 state the flux-check exception of decision #14 as one loading at 1.008 × 10⁻⁴, while the manual's section 12.1 (Table 12-1) gives eight maps of the 764-assembly core on version 2.0.0, the worst at 2.2234 × 10⁻⁴, and marks that section "PENDING (decision #17)". This layer had no such mark. The Team Lead ruled option (A) of F-0337 (D-0028): mark the three places now, and reword them after Pete decides #17.

| Change | Items | Basis |
|---|---|---|
| A "PENDING (decision #17)" mark on the sentences that state the exception, with one sentence saying that their count and number wait for decision #17 and differ from the 2.0.0 measurement in the manual's section 12.1 | B-8.0 (fifth bullet) | F-0337 option (A), Team Lead's ruling (D-0028) |
| A "PENDING (decision #17)" mark on "which has one exception (B-8.0)" | B-10.4 (second paragraph) | F-0337 option (A) (D-0028) |
| "No item ... is pending" now names the two marked items and says decision #17 is open with Pete | 1.2 (fifth bullet) | F-0337 option (A) (D-0028) |

**Not changed.**
- The requirement itself (decision #14): a new solve method passes the flux check outright, with no exception. B-10.4's first sentences keep their wording.
- The wording of the exception: the count ("one known exception"), the loading, and the number 1.008 × 10⁻⁴ stay as v5.1 has them. When Pete decides #17, I rewrite B-8.0, B-10.4 and 1.2 to match his decision and the manual's section 12.1.
- Section 16 records decisions up to #16. Decision #17 is not yet a recorded decision, so I did not add it there.
- F-0337 is closed with this version: the marks are in. The rewording is part of the decision #17 text.

### 0.000000 Version 5.1 (dispatch D-0027, milestone M5, 2026-12-02)

This version is a factual update. It adds no new choice and changes no requirement. The Team Lead ruled on finding F-0334 (D-0027) that B-1.9 and B-8.0 must state the batch effect as it was measured on the final version 2.0.0, with the result names the manual uses. I read CALC-012 v4, Part C (the rerun on 2.0.0, T-M4.12-7), and the manual's section 12.2 (Table 12-2). The numbers below are CALC-012's, rounded to two figures, and they equal the manual's.

| Change | Items | Basis |
|---|---|---|
| The known exception now gives the measured values on 2.0.0, by core and by result name. On the 764-assembly core: `rpf_states` 2.7 × 10⁻³, `rpf_max` 7.4 × 10⁻⁴, `pbpr`, `violations` and `cv` 3.8 × 10⁻⁴, `E_states` 3.6 × 10⁻³ GWd/t and `E_target` 1.4 × 10⁻³ GWd/t. On the 560-assembly core: `rpf_states` 5.7 × 10⁻⁴ and `rpf_max` 1.1 × 10⁻⁴. On the 240-assembly core: none. These replace the earlier figures ("up to about 1 × 10⁻³", "up to about 5 × 10⁻⁴", and 2.1 × 10⁻³ GWd/t in one case of 20 slowest-converging loadings), which came from the measurement on today's model (CALC-012 v3 and earlier) | B-1.9 (opening) | F-0334, Team Lead's ruling (D-0027); #16 (row 16) |
| The case of the 20 slowest-converging loadings in one batch is no longer named. On 2.0.0 the exposures go over their limit in the standing measurement itself (batches that each hold the 8 slowest-converging loadings of the core), so the exception no longer rests on one special case | B-1.9 (opening), B-8.0 (last bullet) | F-0334 (D-0027); CALC-012 v4, Part C |
| Two outputs that were not named before now are: `rpf_max` on the 560-assembly core (within its limit on today's model, at 6.1 × 10⁻⁵, and just over it on 2.0.0, because the higher hot worth slows the slowest loadings) and `cv` on the 764-assembly core | B-1.9 (opening), B-8.0 (last bullet) | CALC-012 v4, Part C; manual 12.2 |
| Item 4 now says where the manual states the effect (section 12.2) and which measurement it quotes | B-1.9 item 4 | F-0334 (D-0027) |

**Not changed.**
- B-8.2 keeps its scope and limits. B-1.9 items 1 to 3 keep their wording.
- The quoted text of decision #16 in this section (0.000) and in section 16 stays as Pete's log records it ("the manual documents the batch effect on power shapes").
- The statement that the effect does not change k-eff, cycle length, costs or GA rankings at the measured level still holds on 2.0.0 (k-eff at most 1.8 × 10⁻⁶, cycle length at most 6.5 × 10⁻³ EFPD, costs identical, no ranking change in any of the 30 batch evaluations per core).
- Nothing that depends on decision #17 is changed. In particular, the flux-check exception in B-8.0 (fifth bullet) and in B-10.4 keeps its wording. I raised the gap between that wording and the manual's section 12.1 as F-0337.
- Pete sees this wording in the M7 package (F-0334 ruling).

### 0.00000 Version 5 draft, D-0018 addition (milestone M4, 2026-12-02)

This addition completes the wording of decision #16. It adds no new choice. I read row 16 of `log/decisions.md` as the D-0016 addition below quotes it, finding F-0271 with the Team Lead's D-0018 ruling, and the measured numbers as `docs/fragments/M4.8-batch-dependence.md` (v2) carries them from CALC-012 v3.

Decision #16 says the manual documents the batch effect. The D-0016 wording named only power-shape outputs. The measurements also show exposures (`E_states`) over their B-8.2 limit in one case: 2.1 × 10⁻³ GWd/t against 1 × 10⁻³ GWd/t, for the 20 slowest-converging loadings in one batch on the 764-assembly core. The Team Lead ruled (D-0018, F-0271) that this is a factual correction under decision #16, with no decision card. The Liaison tells Pete as information, and he sees the wording in the M7 package.

| Change | Items | Basis |
|---|---|---|
| The known exception now also names exposures on the 764-assembly core in that one measured case, with the measured value and the limit | B-1.9 (opening), B-8.0 (last bullet) | #16 (row 16); F-0271, Team Lead's ruling (D-0018) |

**Not changed.** B-8.2 keeps its scope and limits. B-1.9 items 1 to 4 keep their wording. The number 2.1 × 10⁻³ is the CALC-012 v3 value; like the other numbers in B-1.9, the manual quotes the rerun on the final version (T-M4.12-7), and if that rerun changes which outputs go over a limit, the wording follows the measurement. The quoted text of decision #16 in sections 0 and 16 stays as Pete's log records it.

### 0.0000 Version 5 draft, D-0017 addition (milestone M4, 2026-12-01)

This addition only records two things Pete already decided. It changes no requirement. I read rows 3 and 16 of `log/decisions.md`.

- **Decision #16** (row 16). Pete chose "Proceed without per-loading conv." (decision card, 23:15Z). The logged change says, in part: "per-loading convergence NOT adopted" and "Hot worth 0.22 lands as the only number-moving change in 2.0.0."
- **Decision #3** (row 3). Pete's answer: "Let's update the hot worth to be consistent with literature". B-7.5 made 0.22 final once the calculation notebook of F-0040 reproduces it. That condition is now met.

| Change | Items | Basis |
|---|---|---|
| Three items that still offered per-loading convergence as a possible change are marked "(not adopted, decision #16)". The wording is otherwise unchanged | B-0.1, B-8.4 (c), B-8.6 item 6 | #16 (row 16); F-0259 option 1, Team Lead's ruling (D-0017) |
| The hot blade worth 0.22 is marked final. CALC-005 v2, Part B (`worth_cpr.py`), reproduces it: the six lattice worths at 45% void have a median of 0.2239, which is 0.22 at two figures. QA's rerun (QA-RERUN-CALC-005) repeats every number behind it, and F-0040 is closed. The value and its range are unchanged | B-7.5 | #3 (row 3), with B-7.5's own condition; F-0040; F-0262 item 1, Team Lead's check (D-0017) |
| Decision #16's rows in the traceability and decisions tables name the three annotated items | 15, 16 | #16 |

**Not changed.** B-2.3 keeps its wording. The Team Lead reads "All existing tests" as covering `tests/test_cpga.py` (F-0260, D-0017), so that is a technical-layer change only (SPEC-TECH-001 v7.3, 10.2).

### 0.000 Version 5 draft, D-0016 addition (milestone M4, 2026-12-01)

I added the option C wording for batch dependence, under decision #16. I read both decisions in `log/decisions.md`.

- **Decision #13** (row 13), as it bears here: the committee recommendation on F-0021 was to measure batch dependence now, fold per-loading convergence into the final version if it met its rule, and otherwise use option C (document the measured effect).
- **Decision #16** (row 16). The question put: "Authorise the full build of the hardened toy model as proposed?" Pete's answer, verbatim: Chose "Proceed without per-loading conv." (decision card, 23:15Z). The logged change, in part: "Today's (v0) solver stays; per-loading convergence NOT adopted (M4.11 dropped; option C table is the plan; B_h = 1.10, no WT-m). Hot worth 0.22 lands as the only number-moving change in 2.0.0. The manual documents the batch effect on power shapes (F-0144 option C wording). One PR."

| Change | Items | Basis |
|---|---|---|
| The final version keeps today's batch dependence. On the 560- and 764-assembly cores it goes beyond the B-8.2 limits on power-shape outputs (up to about 1 × 10⁻³; peak bundle power ratio and the violation sum up to about 5 × 10⁻⁴). It does not change k-eff, cycle length, costs or GA rankings at the measured level. The manual documents it. This is F-0144's option C text (its option 1, "document") | B-1.9 (opening and item 4), B-8.0 (last bullet) | #16 (row 16); #13 (row 13) |
| Per-loading convergence met its rule but was not chosen | B-1.9 item 3, B-10.4 | #16 (row 16) |
| Decision #16 recorded; Decision 2 shown as answered | 16, 15 | #16 |

**Not changed.** B-8.2 keeps its scope and limits. Narrowing it to k-type outputs, cycle length and costs is F-0144's option 3, which Pete has not chosen. B-8.3 and B-10.7 do not mention per-loading convergence, so I left them as they are.

**For Pete or the Team Lead (not changed here).** Three items still describe per-loading convergence as a possible change: B-0.1 ("and, if it meets its rule, per-loading convergence"), B-8.4 (c) and B-8.6 item 6 ("for per-loading convergence, ..."). Under decision #16 none of them can apply to the final version. I left them because my assignment named only B-1.9, B-8.0, B-8.3, B-10.4 and B-10.7. Whether to strike them is the Team Lead's call; it changes no requirement Pete has not already decided. I raised this as F-0259.

### 0.00 Version 5, draft for review (dispatch D-0014, milestone M3, 2026-12-01)

This draft only records two decisions Pete made at M3. It changes no requirement that Pete has not decided. I read both decisions in `log/decisions.md`.

- **Decision #14** (row 14). The question put: "Decision 1 (F-0143 / V-13 flux miss on slow-converging loadings): what must a faster method show?" Pete's answer, verbatim: Chose "Must pass the flux check outright" (decision card, 20:54Z). The logged change: "Today's numbers kept; the V-13 miss documented. A faster method is admissible only if it passes the V-13 flux check outright. C1 and C1b are not admissible; C4 is the only admissible candidate so far; PL variants must also pass V-13 outright. TL to re-plan WT-2 accordingly." Decision #15 then narrowed the last sentence about PL variants (next item).
- **Decision #15** (row 15). The question put: "F-0240: Should the outright flux-check rule also apply to per-loading convergence?" Pete's answer, verbatim: Chose "No, use its own rule" (decision card, 21:32Z). The logged change: "Decision #14 applies to faster methods only. Per-loading convergence (PL on v0's method, Lv) is judged by its own rule: adopted if its cost is at most 5% (decision #13). F-0240 resolved."

| Change | Items | Basis |
|---|---|---|
| A new solve method must pass the flux check on every difficult loading with no exception. Being no worse than today's method is not enough | B-10.4 | #14 (row 14) |
| Today's method misses the flux check on one difficult loading. The miss is documented and kept, not fixed, and the manual states it | B-8.0 | #14 (row 14) |
| The flux miss was reported to Pete with options, and he decided it. This is recorded as an example of the rule | B-8.3 | #14 (row 14) |
| Per-loading convergence is judged by its own rule, not by the flux-check rule for new methods. Once it is in the final version, B-1.9 holds for that version | B-1.9 item 3 | #15 (row 15); #13 |
| Decisions #14 and #15 are shown as made, and the open questions are listed | 1.2, 16 | #14, #15 |
| Traceability: decisions #14 and #15 | 15 | — |

**Checked and not changed.**
- **B-10.7** (no new method may make batch dependence worse). Neither decision changes it. Decision #14 makes the near-miss question for two candidates moot, because they fail the flux check anyway; that is a team matter.
- **B-1.9 items 1, 2 and 4, and B-8.2.** Not changed. Whether today's model meets B-1.9's B-8.2 limit is an open question with Pete (section 16).
- **B-10.1.** It already says that the current method stays if no method passes. That is the M3 outcome (SPEC-TECH-001 v7, 11.5), so no wording is needed.

**For Pete (not changed here).**
- **Decision 2 (F-0144):** batch dependence above the B-8.2 limits on power-shape outputs in today's model. It bears on B-1.9's opening sentence and on the last bullet of B-8.0. Once per-loading convergence is in the final version, that version meets B-1.9. Whether this closes Decision 2 is Pete's call.
- **B-11.7 item 2** lists what the manual records about the solve-method choice. It does not name decision #14's rule or the documented miss. B-8.0 now says the manual states the miss, as decision #14 logs ("the V-13 miss documented"). If Pete wants it named in B-11.7 too, that is his call.

### 0.0 Version 4 (dispatch D-0008, milestone M2.8, 2026-12-01)

I revised this layer to record two decisions Pete made at the M2 gate. I did not read `log/decisions.md`; I took the decision texts, in Pete's words and as logged, from the Team Lead's D-0008 assignment.

- **Decision #12** (Pete's words: "1. once for final 2. all in one PR 3. lets anticipate future use though I don't know what it is. I imagine comparing other optimization algorithms in the future (e.g., annealing)"). Logged meaning: (1) every number-moving change reaches GA users together, so GA work reruns once, against the final model; the versions in between are internal. (2) One pull request, at the end. (3) The model is for any optimizer, not only GAs.
- **Decision #13**: spec v3 and the plan approved with the sounding-board committee's recommendations: F-0021 (measure batch dependence now; fold per-loading convergence into the final version under a cost rule, otherwise option C); F-0022 A; F-0023 B, with a quick-start sentence; F-0080 B, judged on medians of repeated paired timings; F-0125 A; F-0126 A; and a version stamp in every saved GA result.

| Change | Items | Basis |
|---|---|---|
| Approved number-moving changes still come in one at a time, each with its own model version, baseline and before/after report; the versions in between are internal; only the final version reaches GA users, with one cumulative report | 1.3, B-0.1, B-8.4, B-8.5, B-8.8, B-8.9, B-8.10 (new) | #12 (1), (2); AC-1 as written |
| Per-loading convergence: measured now, adopted into the final version under a cost rule, otherwise documented | 1.3, B-1.9, B-8.4, B-8.6, B-10.7 | #13 (F-0021) |
| A single 1D loading is a batch of one | B-1.10 (pending mark removed) | #13 (F-0022 A) |
| Diagnostic keys, and a quick-start sentence telling me to check them | B-6.5 (pending mark removed), B-11.8 (new) | #13 (F-0023 B) |
| Bars for adopting a faster method; paired timings; single precision counts as a number change unless shown otherwise; the report states the class S outlook openly | B-10.1 to B-10.4 | #13 (F-0080 B) |
| Every saved GA result names the model version that scored it | B-5.9 (new) | #13 |
| The model is for any optimizer; one-loading evaluation is a first-class path | 1.3, B-11.3, B-12.10, B-12.11 (new) | #12 (3) |
| Package place and name, and the permanent silent adapter | 1.2, B-2.6, B-12.4, B-12.7, B-12.8 (pending marks removed) | #13 (F-0125 A, F-0126 A) |
| Section 16 shows every gate decision as made | 16 | #11, #12, #13 |
| Traceability: decisions #12 and #13; technical sections of SPEC-TECH-001 v4 | 15 | — |

No item in this version changes a number the model computes, beyond the approved changes the earlier versions already named and per-loading convergence, which decision #13 adds under its rule.

### 0.1 Version 3 (dispatch D-0007, milestone M2.7, 2026-12-01)

I revised this layer for brief v5 and Pete's decision #11: "I'd like to keep the toy model separate from the GA in our development stream." Brief v5 records it as AC-15 and answers Q1. I did not read `log/decisions.md`; I took the decision text from brief v5 (AC-15 and Q1) and the Team Lead's D-0007 assignment.

| Change | Items | Basis |
|---|---|---|
| The model is its own package, `toybwr`, usable and testable without the GA code; `ssga.bwr_toy` stays as a thin way in for GA code | B-2.6 rewritten; new section 17 (B-12.1 to B-12.9) | decision #11, AC-15 |
| "The model" now means the `toybwr` package, its data files and its manual | 1.1, 1.2, 1.3 | decision #11 |
| The model's own command line, `python -m toybwr` | B-3.8 (new) | decision #11 ("used on its own") |
| The whole suite still runs with one command; the model's tests also run alone | B-5.1 | AC-15 ("tested on its own"), AC-5 |
| The version can be read through either name | B-5.3 | AC-10, AC-15 |
| The data files are at the model's own location and at the old `ssga/data/` paths | B-4.1, B-5.6, B-12.6 | AC-2, AC-15 |
| The two ready-made problems are GA code and stay in `ssga.bwr_toy` | B-1.7, B-4.5 | decision #11 (GA glue stays on the GA side) |
| Section 16: Q1 shown as decided; F-0081 removed (closed: brief v5's constraint line now carries the decision #3 hot worth); F-0125 and F-0126 added | 16 | decision #11; brief v5 |
| B-0.2: the note on brief v3's constraint line is removed, because brief v5 has the decision #3 wording | B-0.2 | brief v5 |
| Traceability: AC-15 added; Q1 now points to the package items | 15 | AC-15 |

Two of the new items depend on choices only Pete can make. F-0125 asks where the separate model lives and what it is called; F-0126 asks whether `ssga.bwr_toy` stays as a permanent, silent way in. I wrote both with the recommended option (A) and marked them pending. No item in this version changes a number the model computes.

### 0.2 Version 2 (dispatch D-0005, 2026-12-01)

I revised this layer for brief v3. Every behaviour change below rests on a decision Pete made, as recorded in `log/decisions.md` and carried into brief v3 and the D-0005 assignment. I did not read the decision log itself; I took the decision texts from brief v3, the triage notes of F-0001, F-0002, F-0003, F-0005 and F-0041, and the Team Lead's assignment.

| Change | Items | Decision |
|---|---|---|
| Physics may change only through approved changes, one at a time, each with its own model version, baseline and before/after report for Pete | B-0.1, B-8.2, B-8.4 to B-8.9 (new section 11) | #3, #4, #9 (AC-1 as amended in brief v3) |
| Hot blade worth raised to a literature value; cold worth unchanged | B-0.2, B-7.2, B-7.5 (new) | #3 (AC-11) |
| Bundle power limit: 9.0 MWt stays; the docs call it a surrogate and add a CPR-equivalent note | B-7.3, B-11.6 (new) | #5 (AC-13) |
| AC-9 is a speed-up goal, not a "no slowdown" rule; the 10% budget applies to the other hardening work; accuracy allowance for a faster solve | B-10.1 rewritten; B-10.2 to B-10.8 (new) | #4, #8, #9 (AC-9) |
| Diffusion-parameter appendix | B-11.5 (new) | #6 (AC-12) |
| Research rationale in the manual | B-11.7 (new) | #10 (AC-14) |
| The pending marks for F-0001 and F-0005 removed | B-7.2, B-7.3 | #3, #5 |
| [pending F-0021], [pending F-0022], [pending F-0023] kept, with my recommended option written in | B-1.9, B-1.10, B-6.5 (new) | still open for Pete at the M2 gate |

Two smaller edits align the layer with the brief's existing words, not with a new decision: B-2.3 now names every existing test file, including `tests/test_ssga.py` (AC-2 says "the existing tests pass"); and the traceability table now covers AC-11 to AC-14.

## 1. About this layer

### 1.1 Purpose
This layer says what a GA developer, or Pete, can do with the hardened toy BWR model and what they will see. It covers use cases UC-001 to UC-006 and acceptance criteria AC-1 to AC-15 of the brief (BRIEF-001 v5). Every item has a tag B-x.y so that tests and reviews can point to it. The customer (Pete) owns this layer; the team changes it only on a decision recorded in `log/decisions.md`.

### 1.2 How to read it
- "I" in an item is the GA developer (or Pete, where the item says so).
- "The model" is the toy BWR core model: the Python package `toybwr` (a folder `toybwr/` in this repository; F-0125 A, decision #13), its three data files and its manual. GA code reaches the same model through `ssga.bwr_toy` (section 17).
- "An optimizer" is any program that searches for good loadings with the model: a GA, simulated annealing or another method (decision #12 (3)).
- "The GA code" is the package `ssga`: the reference GA, the CPGA, the SSGA, the test problems and the benchmark harness.
- No item in this layer is pending. Every decision this layer depends on, decision #17 included, is recorded in section 16, with the questions still open. *(v5.2 marked B-8.0 and B-10.4 "PENDING (decision #17)"; decision #17 is recorded, and v5.3 removes the marks.)*
- The technical layer (SPEC-TECH-001) says how each item is met. The traceability table in section 15 links each item to the brief and to that layer.

### 1.3 Terms
- **Loading (loading pattern):** which fuel assembly sits in each core position.
- **Batch (population):** several loadings evaluated in one call. A GA calls its batch a population; other optimizers may pass one loading at a time (a batch of one).
- **Random keys:** one number per candidate assembly; sorting them decides which candidates are loaded and where (Bean 1994, cited in the manual).
- **k-inf:** the neutron multiplication of one assembly type in an infinite lattice, with no leakage.
- **k-eff:** the neutron multiplication of the whole core, with leakage.
- **pcm:** one hundred-thousandth (0.00001) of k-eff. 20 pcm is 0.0002 in k-eff.
- **Coarse-mesh finite-difference diffusion solve (one node per assembly, no nodal correction):** the way the model computes k-eff and the power shape. Each assembly is one node of a one-group, two-dimensional diffusion problem, and neighbouring nodes are coupled by a plain finite-difference term. There is no correction from a finer (nodal or transport) solution.
- **CMFD:** Pete's shorthand for the solve above. In the reactor physics literature, "CMFD" usually means something else: an acceleration method whose coupling terms are corrected to match a nodal or transport solution (Smith 1983; literature review RES-LIT-001, section 7.1). In this project, "CMFD" means only the plain solve defined above (F-0003).
- **Solve method:** the numerical procedure that finds k-eff and the flux of the coarse-mesh problem (today: power iteration with Chebyshev acceleration). Changing the solve method does not change the problem being solved; changing the discretisation (for example to a nodal method or a finer mesh) does.
- **Node-average (bundle) power:** the relative power of one assembly, averaged over the assembly. The model computes only this; it does not reconstruct pin powers or powers inside an assembly.
- **Blade worth:** how much a fully inserted control blade lowers the k-inf of the assemblies next to it, in Δk on k-inf. "Hot" is at operating conditions (about 45% void); "cold" is at shutdown.
- **Control cell; bladed cell (v5.5):** a control blade and the 2 × 2 assemblies around it; a cell is bladed only if all four assemblies are in the core (B-7.6).
- **Shutdown margin (SDM):** how far below critical the cold core is with the highest-worth control rod stuck out.
- **Version identifier:** a short text string that names the model version and the data file that produced a result.
- **Model version:** the version number inside the version identifier.
- **Internal version (step):** a model version made on the team's branch for one approved number-moving change, with its own identifier, baseline and before/after report. It is not released to GA users (decision #12).
- **Final version:** the one model version released to GA users, on the numbers of the last internal step. Because it changes numbers against today's model, it has a new major version number (decision #12).
- **Per-loading convergence:** each loading's solves stop on that loading's own convergence test, so its numbers do not depend on the rest of the batch (F-0021 option B).
- **Batch dependence:** a loading's results changing with the other loadings evaluated alongside it.
- **Paired timing:** the old and new methods are timed one right after the other, many times, alternating which goes first; each pair gives one ratio, and the median ratio is reported with its spread.
- **Regression baseline:** the stored outputs of one model version for a fixed set of loadings, which later runs are compared with.
- **Before/after report:** the comparison Pete receives for each approved change, showing old and new outputs side by side (B-8.6).
- **Speed-up:** the time to evaluate a population with the old solve method divided by the time with the new one, as the median of paired timings. 1.5x means the new method takes two thirds of the time.
- **Package:** a folder of Python code that is imported by one name, here `toybwr` (the model) or `ssga` (the GA code).
- **Fuel-type library (v5.7):** the 40 fuel types of decision #24, 4.2 to 4.9 wt% U-235 in steps of 0.1, each without gadolinium or with 2, 4, 6 or 8 wt% Gd2O3 in each of 12 gadolinia rods (decision #25). Types A and B are not part of it (section 18).
- **Descriptors (v5.7):** the numbers that say what a fuel type is made of: its U-235 enrichment (wt%), its Gd2O3 content (wt% in each Gd rod) and its number of Gd rods.
- **Gadolinia rod (Gd rod); wt% Gd2O3 (v5.7):** a fuel rod that holds gadolinium oxide as a burnable absorber; the weight percent of gadolinium oxide in its fuel.
- **Single-mode curve (v5.7):** a k-inf curve that only falls with exposure, with no rise while a burnable absorber burns out. A fuel type without Gd has one.
- **Choice of fresh types (selection) (v5.7):** the fuel types I allow to be loaded fresh on one problem.
- **Default problem (v5.7):** the model built without a choice of fresh types: the data file's own candidates, with types A and B fresh. It is the 2.0.0 problem.
- **Adapter (compatibility layer):** the module `ssga.bwr_toy`. It holds no model code of its own; it hands GA code the model's objects under the old names, and it holds the GA-specific parts (the ready-made problems and the shared model the GA harness uses).

## 2. Constraints I must respect (from the brief)

- **B-0.1** The model computes the same physics as today, except for the changes Pete has approved: the hot blade worth (decision #3), the corrected control cells (decision #18), the solve method (decisions #4, #8, #9) and, if it meets its rule, per-loading convergence (decision #13) (not adopted, decision #16). Each approved change comes in on its own (section 11), and only the final version reaches GA users (decision #12). The team changes no other number the model produces unless Pete approves it (AC-1, Out of scope).
- **B-0.2** These physics choices stay: the 240-assembly core is primary and the 560- and 764-assembly cores are in appendices; hot k-inf at about 45% void with no void feedback; Haling-target, octant-symmetric rod insertion; blade worth applied on k-inf in proportion to the insertion fraction, with a cold worth of 0.16 and the hot worth of B-7.5 (decision #3); thermal limit of peak bundle power over 9.0 MWt; and the reference loading with a 40% reload, a fresh/once-burned interior checkerboard, burnable absorber in all bundles and twice-burned fuel on the periphery (brief v5 constraints).
- **B-0.3** The model runs with Python 3, numpy and scipy only (the project's `requirements.txt`).
- **B-0.4** No new physics (void feedback, CPR or R-factor, 3D), no pin-power or subnodal reconstruction (decision #8), and no change to any GA. *(v5.7, decision #24:)* New fuel types are no longer excluded. The fuel-type library of section 18 is the one addition: its k-inf curves have the existing two-mode form (or its single-mode case), so it adds fuel types, not physics. No other new fuel type comes in unless Pete asks.
- **B-0.5** The CPGA thread is using the model now. Nothing it uses may stop working (see B-2.x and B-12.4).
- **B-0.6** The model imports nothing from the GA code (AC-15). The GA code reaches the model through `ssga.bwr_toy` (section 17).

## 3. Scoring a population inside a GA (UC-001)

- **B-1.1** I can build the model with one call, as `toybwr.ToyBWR()` or, in GA code, `ssga.bwr_toy.ToyBWR()`; both are the same model. With no argument it uses the 240-assembly data file. With a path it uses that data file. *(v5.7, decision #24:)* I can also give the fuel types that may be loaded fresh on this problem (B-13.5); without them the model is the default problem (B-13.4).
- **B-1.2** I can evaluate loadings given as random keys: I turn a (P × number of candidates) array of keys into a (P × number of positions) array of loadings with the model's decoder, then evaluate them. For the 240-assembly core that is 78 candidates and 60 positions.
- **B-1.3** I can also evaluate loadings given as a fuel-type index and a beginning-of-cycle exposure (GWd/t) for each position, each a (P × number of positions) array, with an optional (P × number of positions) true/false array that marks fresh bundles.
- **B-1.4** One call evaluates the whole population and returns a set of named results. Every per-loading result has one entry per loading, in the order I passed them.
- **B-1.5** The results I need for scoring are, per loading: cycle length (EFPD), cycle-length shortfall below the 620 EFPD target (EFPD), peak bundle power ratio (dimensionless; the limit is 1), cold shutdown margin (Δk), fresh-fuel cost (million US dollars), number of fresh bundles, the two normalised constraint violations (bundle power and SDM, dimensionless) and their sum. The user guide lists each with its meaning and unit. *(v5.9, FB-0003, decision #33)* With each cycle length the results also say whether it was extrapolated past the last depletion step, and how far (EFPD) (B-14.7).
- **B-1.6** If I evaluate by fuel type and exposure and do not mark any bundle as fresh, the fresh-fuel cost and fresh-bundle count are zero. The user guide warns about this.
- **B-1.7** In GA code I can use the two ready-made problems, "BWR-cost" and "BWR-margin", from `ssga.bwr_toy` as today. They are part of the GA code, not of the model package. Each takes a (P × 78) array of keys and returns three arrays of length P: the shortfall (EFPD), the nice-to-have (fresh-fuel cost in M$ for BWR-cost, peak bundle power ratio for BWR-margin) and the constraint violation.
- **B-1.8** If I evaluate the same loadings twice, in the same batch, on the same machine, I get identical numbers.
- **B-1.9** A loading's results do not depend on which other loadings share its batch, beyond the limits in B-8.2 (decision #13, F-0021). **Known exception in the final version (decision #16):** the final version keeps today's batch dependence. Measured on the final version (2.0.0), on batches of 75 loadings that each hold the 8 slowest-converging loadings found for the core, as the largest difference between a loading's result in a batch and the same loading evaluated alone, it goes beyond the B-8.2 limits on these outputs:
  - **764-assembly core.** The power-shape outputs: up to 2.7 × 10⁻³ on the relative powers (`rpf_states`), 7.4 × 10⁻⁴ on the peak relative power (`rpf_max`), and 3.8 × 10⁻⁴ on the peak bundle power ratio (`pbpr`), the violation sum (`violations`) and the constraint violation (`cv`), against the limit of 1 × 10⁻⁴. The exposures: up to 3.6 × 10⁻³ GWd/t on `E_states` and 1.4 × 10⁻³ GWd/t on `E_target`, against the limit of 1 × 10⁻³ GWd/t.
  - **560-assembly core.** The relative powers (`rpf_states`), up to 5.7 × 10⁻⁴, and the peak relative power (`rpf_max`), up to 1.1 × 10⁻⁴, against the limit of 1 × 10⁻⁴.
  - **240-assembly core.** None: every output stays within its limit.

  It does not change k-eff, cycle length, costs or GA rankings at the measured level. The manual documents it (item 4). *(v5.5: the numbers above were measured before the control-cell correction of B-7.6. The rerun on the corrected final version, CALC-012 v5, replaces them in the next revision of this item; a prototype reading shows the 764 core's list getting shorter.)*
  1. The team measures the effect now, on batches that include the slowest-converging loadings it can find, and reports the largest change in k-eff, cycle length and the two ready-made objectives, and how often the order of two loadings flips.
  2. The team repeats that measurement with every change of solve method, and no faster method may make the effect larger (B-10.7).
  3. Per-loading convergence goes into the final version if it keeps the class S limits of a solve-method change, brings the effect down to round-off, costs at most 5% on the headline case (B-10.2), and does not delay the final version. Each loading's numbers then depend only on the loading, apart from round-off. Per-loading convergence is judged by this rule only. The flux-check rule for new solve methods in B-10.4 does not apply to it (decision #15). It met this rule, but I chose not to put it in the final version (decision #16), so item 4 applies.
  4. Otherwise (option C), the manual states the measured size of the effect for the final version, and the measurement stays a standing check. This is the case for the final version (decision #16). The manual states it in its section 12.2, by core and by output name, with the values of the measurement on the final version 2.0.0 that the opening of B-1.9 gives.
- **B-1.10** If I pass one loading where a batch is expected (a 1D array of the right length), the model treats it as a batch of one and returns results with a leading dimension of 1. This applies to the decoder, to evaluation by candidate ids and to evaluation by fuel type and exposure. A 1D array of the wrong length stops with a message that gives the expected length (decision #13, F-0022 A).

## 4. Existing users keep working (AC-2)

- **B-2.1** Every name, data file, data key, command-line option and result key that the reference GA, the CPGA, the benchmark scripts, the manual and the existing tests use keeps working the same way. The full list is the frozen interface list in SPEC-TECH-001 section 3.
- **B-2.2** `import ssga.bwr_toy` and `from ssga.bwr_toy import ...` keep working with the same names.
- **B-2.3** All existing tests (`tests/test_bwr_toy.py`, `tests/test_reference_ga.py` and `tests/test_ssga.py`) pass without change, in every model version.
- **B-2.4** New results and functions are additions only. No existing result key changes its meaning, shape or unit.
- **B-2.5** Every new error the model raises is a kind of `ValueError`, so code that already catches `ValueError` keeps catching it.
- **B-2.6** The model lives in its own package, `toybwr`, which I can import and test without the GA code (section 17). My GA code that imports `ssga.bwr_toy` keeps working exactly as before, with no change and no new warning: every model name I use there gives me the same object as the same name in `toybwr`, and the GA parts (the ready-made problems, `register`, the shared model) stay in `ssga.bwr_toy` (decision #11, AC-15; decision #13, F-0125 A and F-0126 A).
- **B-2.7** A change of solve method (section 13) changes no name, argument, default or result key that I use. I do not have to change my code to get the faster solve.

## 5. Running the reference loading from the command line (UC-002)

- **B-3.1** From the repository root, `python -m ssga.bwr_toy --reference` evaluates the data file's reference loading and prints a short table: pattern number, cycle length (EFPD), shortfall (EFPD), number of fresh bundles, fresh cost (M$), peak bundle power ratio, peak relative power, SDM (Δk) and constraint violation. The numbers match those quoted in the manual for the same model version.
- **B-3.2** `python -m ssga.bwr_toy --random N [--seed S]` and `python -m ssga.bwr_toy --keys FILE.csv` keep working as today, with the same table on standard output.
- **B-3.3** `--data PATH` picks the data file for any of the above.
- **B-3.4** `python -m ssga.bwr_toy --version [--data PATH]` prints the version identifier and stops.
- **B-3.5** Every table run also prints the version identifier, on the error stream, so the table on standard output is unchanged.
- **B-3.6** If the data file or key file is missing or wrong, the program prints one line starting `error:` that names the file and what is wrong, and exits with code 2. On success it exits with code 0.
- **B-3.7** The user guide tells me to run from the repository root and to install `requirements.txt` first, and shows the message I will see if I do not.
- **B-3.8** `python -m toybwr` is the model's own command line. It takes the same options as `python -m ssga.bwr_toy` (B-3.1 to B-3.4), prints the same table on standard output, the same version line on the error stream and the same error lines, and exits with the same codes. Without `--data` it uses the model's own 240-assembly data file; `python -m ssga.bwr_toy` without `--data` keeps using `ssga/data/bwr_toy_data.json`. The two files have the same content (B-12.6), so the two commands print the same numbers and the same version identifier. It does not load any GA code.
- **B-3.9** *(v5.7, decision #24; F-0407; wording per decision #28, F-0439)* `--fresh-types all` or `--fresh-types NAME,NAME,...` builds the model with that choice of fresh types (B-13.5) for any of B-3.2 to B-3.4, on both command lines. With `--version` it prints the identifier of that problem (B-13.7). It cannot be combined with `--reference`, because the reference loading belongs to the default problem (B-13.6); that, an empty name or an unknown name prints one `error:` line and exits with code 2 (B-3.6). The table on standard output and the version line on the error stream keep their form. Without the option, everything is as in B-3.1 to B-3.8.

## 6. Switching to the 560- or 764-assembly core (UC-003)

- **B-4.1** I can build the model for the 560- or 764-assembly core by giving the path of its data file, in Python or with `--data` on the command line. The user guide gives the three paths in the model's own folder and the three existing paths under `ssga/data/`; either set works (B-12.6).
- **B-4.2** I can also get the path of a core's data file by its size (240, 560 or 764). Any other size stops with a message that lists the sizes available.
- **B-4.3** After switching, the model expects keys and loadings sized for that core (182 candidates and 140 positions for 560; 247 and 191 for 764) and returns results sized for that core.
- **B-4.4** If I pass keys or loadings sized for a different core, the model stops with a message that names the data file, the shape it expected and the shape it received.
- **B-4.5** The two ready-made problems (B-1.7) use the 240-assembly core only, as today, built from `ssga/data/bwr_toy_data.json`.

## 7. Confirming the model is healthy before a comparison (UC-004, AC-5, AC-10)

- **B-5.1** On a fresh checkout, `python -m pytest tests` runs the whole test suite, including the model's own tests. It passes in a few minutes on a laptop (target three minutes, never more than five on one processor core). `python -m pytest toybwr/tests` runs only the model's own tests, and they pass even where the GA code cannot be imported (B-12.3).
- **B-5.2** The suite covers the physics pieces, the critical rod search, depletion, cycle length, thermal limit and shutdown margin, symmetry, determinism, bad inputs, and a regression lock (B-8.x).
- **B-5.3** The model has a version identifier. I can read it in Python (from the module, as `toybwr.MODEL_VERSION` or `ssga.bwr_toy.MODEL_VERSION`, which are the same, and from a built model), from each result set, and from either command line (B-3.4, B-3.8).
- **B-5.4** The version identifier names both the model version and the data file content. If the data file has been changed, even by one value, the identifier changes. *(v5.7, decision #24:)* When the model is built with a choice of fresh types, the identifier also names that choice (B-13.7); the default problem's identifier has no such part.
- **B-5.5** The model tells me whether the data file I loaded is one of the released, unmodified data files of its model version.
- **B-5.6** If someone changes a released data file, in the model's own folder or under `ssga/data/`, the regression lock fails with a message that names the data file and says it differs from the released one. If the two copies of a data file ever differ, a test fails and names both files.
- **B-5.7** If my numpy version gives numbers that differ from the released ones by more than the tolerances in B-8.2, the regression lock fails and names the output, the core and the loading that differ, with the numpy versions used for the baseline and for my run.
- **B-5.8** If I change the control or limit settings of a built model in Python, the version identifier in each result shows that the settings were modified.
- **B-5.9** Every result file that the repository's GA scripts save (the benchmark runs, the reference GA runs and their summaries, and the analysis of benchmark runs) records the version identifier of the model that scored the results (decision #13). Files saved before this change keep loading and analysing as before. The analysis says which identifier its results came from, and it does not put results scored by different identifiers into one comparison without telling me: it stops and names the identifiers, unless I ask it to go on, in which case its report says so at the top.

## 8. Inspecting one design in detail (UC-005)

- **B-6.1** For any loading I can get, besides the scoring results of B-1.5: hot all-rods-out k-eff at each depletion state; hot rodded k-eff at each state; the rod-search parameter at each state; the rodded relative power of every bundle at each state; the all-rods-out relative power at beginning of cycle; the Haling target power shape; every bundle's exposure at each state and at the target exposure; the peak relative power; and the parts of the SDM (stuck-rod k-eff and the reactivity rise over the cycle).
- **B-6.2** The results tell me how many depletion states count toward the thermal limit and the reactivity rise (the states up to and including the first one at or past the target exposure). The user guide explains which states count toward each limit.
- **B-6.3** I can map each bundle result to its core position (row and column in the quarter core), so I can draw core maps.
- **B-6.4** The user guide gives the meaning, shape and unit of every result key.
- **B-6.5** For each loading, the results tell me how many eigenvalue solves stopped at their iteration limit before converging, and, for each depletion state, whether the rod search reached its tolerance. These are additions; no existing number changes (decision #13, F-0023 B).

## 9. Finding where a model input comes from (UC-006, AC-4, AC-11)

- **B-7.1** The manual has one table that lists each key input: diffusion coefficient and absorption cross section (hot and cold), boundary albedo, hot and cold blade worth, the linear-in-insertion blade worth, the two-mode k-inf curve form and its parameters, the gadolinium burnout exposure, the void condition, the bundle power limit, the SDM criterion and the assembly power. For each it gives the value, a published source or the plain words "assumed, no published source found", the reasoning, and the strength of the evidence.
- **B-7.2** For blade worth, the manual says: the cold worth (0.16 Δk on k-inf, used for the shutdown margin) matches published cold lattice worths; the hot worth is the value of B-7.5, taken from published hot lattice worths at about 40% to 80% void and brought to 45% void; a worth that varies linearly with insertion has no source found and is an assumption; and the model applies the full worth to each assembly next to a fully inserted blade, which is the convention of the published lattice calculations (decision #3; RES-LIT-002 sections 2.1 to 2.4).
- **B-7.3** For the bundle power limit, the manual calls 9.0 MWt a surrogate for the licensed thermal limits (MCPR, LHGR and MAPLHGR), states that it allows a peak bundle of 9.0 / 4.6 = 1.96 times the average bundle on every core size, and points to the CPR-equivalent note of B-11.6. The limit stays 9.0 MWt unless Pete changes it (decision #5).
- **B-7.4** The manual names the diffusion solve "coarse-mesh finite-difference diffusion solve (one node per assembly, no nodal correction)", defines Pete's shorthand "CMFD" as that solve, and notes that it is not CMFD acceleration in the sense of Smith (1983). It also names the solve method in use (B-10.1).
- **B-7.5** The hot blade worth is **0.22 Δk on k-inf per fully inserted blade, at about 45% void, hot operating conditions**, with a published range of about 0.19 to 0.28 (RES-LIT-002 section 2.3). This value is **final**. It was proposed until the calculation notebook of F-0040 reproduced it, and that condition is met: CALC-005 v2, Part B (`worth_cpr.py`), reproduces it as the median (0.2239) of the six published lattice worths at 45% void, QA's rerun (QA-RERUN-CALC-005) repeats it, and F-0040 is closed. The cold worth (0.16) is unchanged. The new hot worth comes in as its own model version (section 11) (decision #3, AC-11).
- **B-7.6** The control cells (decision #18). Each control blade sits at the centre of a cell of 2 × 2 assemblies, and the blades are centred on the core centre: a blade sits at the centre of the core. In the quarter core, the centre cell holds 1 assembly, each cell along a symmetry plane holds 2, and every other cell holds 4. A cell has a blade only if it holds 4 assemblies in the full core, so near the periphery some assemblies are in a cell with no blade and are **never rodded**, hot or cold (240-assembly core: 17 bladed cells, 11 such assemblies in the quarter core; 560: 39 and 11; 764: 52 and 14). The rod pattern stays octant-symmetric. For the shutdown margin, the stuck rod is one bladed cell with its symmetric copies, as before (decision #20). On the final version the shutdown margin does not limit any core: it is computed as before and the limit stays 0.01 Δk, the reference loading meets it on every core, and every loading that violates it also violates the bundle power limit, so it decides no loading's feasibility (a few random loadings on the 240- and 560-assembly cores violate both); the manual says so, and why (decision #20). The manual's Figure 1 shows the bladed cells and the never-rodded assemblies distinctly. GA code that uses the model's control cells, such as the reference GA's crossover regions, gets the corrected cells, with no change to its code (decision #19).

## 10. The diffusion solve is verified (AC-3)

- **B-8.0** A calculation notebook in `build/calcs/` shows that the coarse-mesh finite-difference diffusion solve is correctly implemented. Anyone can rerun it on a fresh checkout and get the same numbers. It shows:
  - agreement with analytic one-group solutions (uniform cores with mirror, albedo and vacuum boundaries);
  - mesh refinement: k-eff converges to the analytic value at second order as each assembly is split into finer nodes;
  - the coarse-mesh error at one node per assembly, for a uniform core and for a two-zone core;
  - that the mirror (symmetry) and albedo boundaries behave as stated;
  - that k-eff and flux converge, and that the accelerated solve gives the same answer as the plain one, including for unusual, strongly uneven loadings; this holds for the solve method in use in each model version. Today's method has a documented exception, which Pete accepted (decisions #14, #17 and #20). In the final version 2.0.0, with the corrected control cells, on five strongly uneven, deeply rodded loadings of the 764-assembly core, its flux differs from the fully converged flux by more than the check's limit of 1 × 10⁻⁴, by up to 1.3416 × 10⁻⁴ (about 1.3 times the limit). Its k-eff is within the limit on every loading. Each of these five loadings is held to its own measured flux difference, and every other loading meets 1 × 10⁻⁴. Today's numbers are kept, the exception is documented, and the manual and the user guide state the measured numbers in plain words. (Before the hot worth change of B-7.5, the exception was one of these loadings, at up to 1.0296 × 10⁻⁴; with the hot worth but before the control-cell correction it was eight loadings, at up to 2.2234 × 10⁻⁴.) A new solve method has no such exception (B-10.4) (decision #14);
  - that evaluating a population at once gives the same answer as evaluating each loading alone, within the limits of B-8.2. The final version has one documented exception, the batch effect that B-1.9 states: on the 560-assembly core its relative powers and peak relative power (`rpf_states`, `rpf_max`); on the 764-assembly core its power-shape outputs (`rpf_states`, `rpf_max`, `pbpr`, `violations`, `cv`) and its exposures (`E_states`, `E_target`) (decision #16).
- **B-8.1** The manual reports the coarse-mesh error at one node per assembly in plain numbers, so a reader knows how close the solve is to an exact diffusion solution.

## 11. Physics unchanged except approved changes, one at a time (AC-1)

- **B-8.2** For the reference loading and a fixed set of seeded loadings on each of the 240-, 560- and 764-assembly cores, every output of the cycle evaluation matches the output of the model version it replaces. The first comparison is with the current main branch before any hardening change. The largest allowed difference is: k-eff, stuck-rod k-eff, reactivity rise and SDM, 1 × 10⁻⁵; relative powers and the peak bundle power ratio, 1 × 10⁻⁴; exposures, 1 × 10⁻³ GWd/t; rod-search parameter, 1 × 10⁻³; cycle length and shortfall, 0.1 EFPD; normalised violations, 1 × 10⁻⁴. Counts, costs and the number of limit states are identical. On the machine that made the baseline, the team aims for much tighter agreement (SPEC-TECH-001 section 7). The only exceptions are the approved changes of B-8.4, each judged by its own rule.
- **B-8.3** If the team finds an error in the physics, it reports it to Pete with options. It does not fix it silently. (Example: the flux exception of B-8.0 was reported this way. Pete chose to keep today's numbers and document it; decision #14.)
- **B-8.4** The approved changes are: (a) the hot blade worth of B-7.5; (b) a faster solve method (section 13), when it changes any output by more than the B-8.2 limits; (c) per-loading convergence, if it meets the rule of B-1.9 (decision #13) (not adopted, decision #16); (d) the corrected control cells of B-7.6 (decision #18), which come in after the hot worth; and (e) *(v5.9, decision #33)* the uncapped cycle-length extrapolation of B-14.7, in maintenance release 2.2.0, which moves only cycle lengths that reached the old limit of two steps past the depletion window. Each comes in on its own, never together with another number-changing change. The hot worth comes first; the technical layer sets the order of the others. A solve-method change that stays within the B-8.2 limits is not a physics change and may come in at any time after the regression lock exists.
- **B-8.5** Each approved change that moves numbers gets its own model version, its own regression baseline, and its own before/after report for Pete. These versions are internal steps on the team's branch: their identifiers are marked as steps toward the final version, so none can be mistaken for it. The final version, on the numbers of the last step, is the only one released to GA users, and it has a new major version number (decision #12 (1)). *(v5.9, decision #33)* A number-moving change that Pete approves for a maintenance release also gets its own model version, its own regression baseline and its own before/after report, plus a proof that only the results it names moved; when every other result stays the same bit for bit, it is released as a minor version.
- **B-8.6** The before/after report Pete receives for each approved change shows:
  1. what changed and why, with the decision number, and the old and new version identifiers;
  2. for the reference loading of each core, the scoring results of B-1.5 plus the stuck-rod k-eff, the reactivity rise, the hot all-rods-out k-eff and the rod-search parameter at each state, old and new side by side with their differences;
  3. for the regression loadings and 300 random loadings per core, the largest and the typical (median) change of each scoring result, and how many loadings changed from feasible to infeasible or back;
  4. whether GA rankings move: how closely the order of loadings by GA score agrees before and after, and how many of the best tenth stay in the best tenth;
  5. core maps of the reference loading on the 240-assembly core: rodded bundle power at beginning of cycle and at the state with the highest peak bundle power ratio, and the rod pattern, old and new;
  6. for a solve-method change, the speed-up (B-10.3) and the largest k-eff and bundle-power differences found, against the allowance of B-10.4; for per-loading convergence, the batch-dependence measurement of B-1.9 before and after, and its cost (not adopted, decision #16);
  7. a plain statement that results from the two versions must not be mixed in one comparison, and how to tell them apart (the version identifier).
- **B-8.7** The report is a calculation notebook in `build/calcs/` that anyone can rerun, plus a one-page summary in plain words that the Liaison gives Pete.
- **B-8.8** On the team's branch, each step's regression lock checks against that step's own baseline. From the final version on, the lock checks against the final baseline, and the manual quotes the numbers of the final version (B-11.2).
- **B-8.9** Running GA work is not stopped by a model change (decision #3). Nothing reaches the main branch before the single pull request at the end of the work (decision #12 (2)), so GA work keeps running on today's model until then; every result carries the version identifier that scored it (B-5.9); and the team tells GA developers, including the CPGA thread, once, before the pull request, what the final version changes. Pete receives every step's report; he may receive them together at one check-in before the pull request.
- **B-8.10** With the final version, Pete and GA developers get one cumulative report from today's model to the final version, in the form of B-8.6, with each step's report attached. It shows what one rerun of GA work changes (decision #12 (1)).

## 12. Clear errors (AC-6)

- **B-9.1** Every error the model raises for a bad input stops the call and gives one message that names: where the problem is (the data file and key, or the function and argument), what is wrong, the value or shape received, and what is allowed.
- **B-9.2** A data file that is missing or unreadable stops with the operating system's message, which names the path.
- **B-9.3** A data file that is not valid JSON stops with a message that names the file and the line and column of the problem.
- **B-9.4** A data file with a missing section or key stops with a message that names the file and the missing key (for example `cycle.k_target`).
- **B-9.5** A data file value of the wrong kind or out of range stops with a message that names the key, the value and the allowed range. Examples: a negative diffusion coefficient; an albedo above 1; a zero bundle power limit; an inventory entry whose fuel type is not defined; a core outline that is not symmetric about the diagonal.
- **B-9.6** Keys of the wrong shape, or keys that are not finite numbers, stop with a message that gives the expected shape for the loaded core and the shape received.
- **B-9.7** Loadings of the wrong shape, candidate ids out of range, or the same candidate loaded twice in one loading stop with a message that names the loading and position.
- **B-9.8** Fuel-type indexes that are not whole numbers or are out of range stop with a message that gives the allowed indexes and type names. A negative index is an error (today it silently picks another fuel type).
- **B-9.9** Exposures that are negative, not finite, or so large that k-inf would not be positive stop with a message that gives the unit (GWd/t) and suggests a unit mix-up when the value looks like MWd/t.
- **B-9.10** Errors are found before any physics is computed, so a bad call never returns partial or wrong numbers.
- **B-9.11** Valid but unusual inputs that work today keep working: for example, exposures above 70 GWd/t carried from earlier cycles, repeated fuel-type and exposure values across positions, and keys slightly outside [0, 1] in Python calls. (The command line keeps its existing rule that key files hold values in [0, 1].)
- **B-9.12** *(v5.7, decision #24; wording per decision #29, F-0441)* A bad choice of fresh types, a fuel-type description that contradicts itself, and a fresh position loaded with a type the problem does not allow stop with a message in the form of B-9.1 (B-13.8). A data file that 2.0.0 accepted, and whose fuel types use none of the keys `library`, `enrichment_wt_pct`, `gd2o3_wt_pct` and `n_gd_rods`, is still accepted. *(v5.9, decision #31)* Assembly loadings that are incomplete or do not match the fuel type's description also stop with such a message (B-14.3); a data file that 2.1.0 accepted, and that has no assembly loadings, is still accepted (B-14.4).

## 13. Faster solve (AC-9)

- **B-10.1** The goal is a faster population evaluation, so that a GA can run more generations or a larger population at the same wall-clock cost (decisions #4, #8). The team times candidate solve methods for the coarse-mesh finite-difference problem and adopts the one that gives the fastest population evaluation at acceptable accuracy (B-10.4), subject to these bars (decision #13, F-0080 B):
  1. a method that changes no output beyond the B-8.2 limits is adopted if it is clearly faster on the headline case, by at least 1.1x, and not slower on the 560- and 764-assembly cores;
  2. a method that changes outputs beyond the B-8.2 limits (within B-10.4) is adopted only if it is at least 1.3x faster on the headline case, and not slower on the larger cores.

  The manual names the method in use. The team does not choose the method in this specification; it chooses it from the measurements of B-10.2. If no method passes, the current method stays and the timings are reported.
- **B-10.2** What is measured: the wall-clock time to evaluate one population through the reference GA's evaluation of one cycle. The headline case is the 240-assembly core with 75 loadings (the reference GA's default population). The team also measures 1, 16, 64, 75 and 256 loadings on all three cores, and eight cycles on the 240-assembly core. Old and new methods are timed on the same machine, with the same settings and a fixed, recorded number of processor threads, as repeated paired timings (1.3); the judged number is the median ratio, and its spread is stated (decision #13).
- **B-10.3** How the speed-up is reported: as the median of the paired ratios of old time over new time, with its spread, for the headline case first, then as a table for every core and population size. The report also gives the time per eigenvalue solve, the number of iterations, and any one-time setup cost the new method adds when a model is built. It says openly that a method that changes outputs beyond the B-8.2 limits is unlikely to reach 1.3x on the 240-assembly core (decision #13).
- **B-10.4** Acceptable accuracy (decision #9), in plain words: compared with the current solve method, a faster method may change k-eff by up to about 20 pcm and each bundle's power by up to about 0.5% of its value, on every regression loading and on a set of deliberately difficult loadings, at every depletion state. Accuracy is judged on k-eff and bundle power only (decision #8). A method that changes numbers by more than the B-8.2 limits but stays within this allowance gets its own model version (B-8.5). A method that computes in single precision is treated as changing numbers beyond the B-8.2 limits (bar 2 of B-10.1) unless the checks show that it stays within them (decision #13). A method that changes numbers by more than this allowance (for example a nodal method, a CMFD-accelerated nodal method or a finer mesh, which move k-eff by hundreds of pcm) is not adopted under AC-9 unless Pete makes a new decision.

  A new solve method must also pass the flux check outright (decision #14). On every loading of the stored set of difficult loadings, and in every solve, its answer must match a fully converged answer within the check's limits: k-eff within 1 × 10⁻⁶ and flux within 1 × 10⁻⁴. No solve may stop at its iteration limit, and there is no exception. Being no worse than today's method, which has a documented exception on five loadings of the 764-assembly core (B-8.0; decisions #17 and #20), is not enough. Per-loading convergence is not a new solve method. It is judged by its own rule (B-1.9 item 3; decision #15). It is not in the final version (decision #16).
- **B-10.5** Whatever method is adopted converges on every seeded and difficult loading within its iteration limit, and keeps every existing test passing (B-2.3).
- **B-10.6** Evaluating the same loadings twice in the same batch on the same machine still gives identical numbers (B-1.8).
- **B-10.7** No new method may make a loading's results depend on the other loadings in its batch more than today (F-0021). A method may adapt to each loading on its own. The batch-dependence measurement of B-1.9 is repeated for every candidate method and for every solve-method change that comes in.
- **B-10.8** The other hardening work (input checks, version stamp, diagnostics) adds no more than about 10% to the time to evaluate a population of 75 or 100 loadings, on each of the three cores, measured with the same solve method before and after that work.

## 14. Documentation and glossary (AC-7, AC-8, AC-12, AC-13, AC-14)

- **B-11.1** A user guide tells a GA developer how to build the model, evaluate loadings (by keys, by candidate ids, and by fuel type and exposure; single and batched), switch core size, read every result with its unit, read the version identifier, and handle errors.
- **B-11.2** The manual matches the code of the model version it describes: every name, key, default and number it quotes is the one that version uses.
- **B-11.3** The manual stays GA-agnostic, is written in Pete's voice, and uses "the developers" for self-reference. It describes the model as the package `toybwr`, for use by any optimizer, with a GA as one use and an optimizer that scores one loading at a time (for example simulated annealing) as another (decision #12 (3)), and does not name the GA code. The user guide for GA developers (B-11.1) shows `ssga.bwr_toy` as the GA's way in (B-12.8).
- **B-11.4** The documentation includes a glossary as an appendix.
- **B-11.5** The manual has an appendix on the diffusion parameters. It compares the model's one-group values (D and Σa, hot and cold, and the 0.85 albedo) with published two-group BWR values, explains why the one-group estimates are reasonable, and says that the aim is to study optimization algorithms on a toy problem, so the values need not be perfect (decision #6, AC-12).
- **B-11.6** The documentation has a short CPR-equivalent bundle power note for Pete to consider: typical operating limits on the minimum critical power ratio (OLMCPR), typical maximum fractions of that limit at full power (MFLCPR), typical average and peak bundle powers, and the typical CPR-limited equivalent peak bundle power and peaking allowance backed out from them, with sources and the assumptions behind the back-calculation. It states that the model keeps 9.0 MWt (decision #5, AC-13). Its numbers become final once the notebook of F-0040 reproduces them.
- **B-11.7** The manual records the research rationale and sources (decision #10, AC-14) for:
  1. the hot blade worth: the value 0.22, its published range, the lattices and sources behind it, and how they were brought to 45% void;
  2. the solve-method choice: why nodal and CMFD methods were not adopted, which methods were timed and how, the speed-up measured, and the decision #9 accuracy allowance;
  3. the CPR-equivalent bundle power back-calculation, and why 9.0 MWt stays.
- **B-11.8** The quick start of the user guide tells me to check the two diagnostic keys of B-6.5 (unconverged solves and rod searches) in my results (decision #13, F-0023 B).
- **B-11.9** *(v5.7, decision #24; F-0408)* The documentation covers the fuel-type library and the choice of fresh types as B-13.10 says.

## 15. Traceability

| Brief item | Behaviour items | Technical sections (SPEC-TECH-001 v4) |
|---|---|---|
| AC-1 Physics unchanged except approved changes | B-0.1, B-8.2 to B-8.10, B-12.5 | 2.4, 5.5, 5.6, 6.9, 7, 8, 9.8 |
| AC-2 Existing users keep working | B-0.5, B-2.1 to B-2.7, B-3.2, B-9.11, B-12.4, B-12.6 | 2.4, 3, 4.7, 9 |
| AC-3 Diffusion solve verified | B-8.0, B-8.1, B-1.8, B-1.9 | 6 (6.9 batch dependence) |
| AC-4 Inputs supported by literature | B-7.1 to B-7.4 | 8, 12 |
| AC-5 Automated test suite | B-5.1, B-5.2, B-5.6, B-5.7, B-12.3 | 7, 10 |
| AC-6 Clear errors | B-4.4, B-9.1 to B-9.11, B-3.6 | 4 |
| AC-7 Documented interface | B-1.5, B-6.4, B-11.1 to B-11.3, B-11.8, B-3.7, B-7.4, B-12.8, B-12.10 | 3, 9.11, 12 |
| AC-8 Glossary appendix | B-11.4 | 13 |
| AC-9 Faster solve | B-10.1 to B-10.8, B-2.7 | 2.4, 4.6, 6.9, 7.5, 11 |
| AC-10 Version stamp | B-5.3 to B-5.5, B-5.8, B-5.9, B-3.4, B-3.5, B-12.5 | 5 (5.7 saved GA results) |
| AC-11 Hot blade worth | B-0.2, B-7.2, B-7.5, B-8.4 | 5.6, 8.5, 12 |
| AC-12 Diffusion parameter appendix | B-11.5 | 8.3, 12 |
| AC-13 CPR-equivalent bundle power | B-7.3, B-11.6 | 8.7, 12 |
| AC-14 Research rationale documented | B-11.7 | 12 |
| AC-15 Separate model | B-0.6, B-2.6, B-3.8, B-5.1, B-12.1 to B-12.11 | 2.1, 2.3, 3, 5.2, 9, 10 |
| UC-001 Score a population | B-1.1 to B-1.10, B-12.11 | 3, 4, 6.9 |
| UC-002 Reference loading from the command line | B-3.1 to B-3.8 | 3.6, 4.4, 5, 9.7 |
| UC-003 Switch core size | B-4.1 to B-4.5 | 3.1, 4.3 |
| UC-004 Confirm the model is healthy | B-5.1 to B-5.8, B-12.3 | 5, 7, 10 |
| UC-005 Inspect one design | B-6.1 to B-6.5 | 3.4, 8 |
| UC-006 Where an input comes from | B-7.1 to B-7.5 | 8, 12 |
| Q1 GA-neutral home (answered, decision #11) | B-2.6, B-12.1 to B-12.9 | 9 |
| Decision #12 (1) one rerun, on the final version | B-0.1, B-8.5, B-8.8 to B-8.10 | 5.5, 5.6, 7.6, 7.7 |
| Decision #12 (2) one pull request | B-8.9, B-12.7 | 5.6 |
| Decision #12 (3) any optimizer | B-11.3, B-12.10, B-12.11 | 9.11, 9.12, 11.3 |
| Decision #13 committee recommendations | B-1.9, B-1.10, B-5.9, B-6.5, B-8.4, B-10.1 to B-10.4, B-10.7, B-11.8, B-2.6, B-12.4, B-12.7, B-12.8 | 5.7, 6.9, 7.5, 7.7, 9, 11 |
| Decision #14 a new solve method passes the flux check outright; today's exception documented | B-8.0, B-8.3, B-10.4 | SPEC-TECH-001 v7: 2.4, 6.4 V-13, 6.6, 11.3 (d), 11.4, 12 |
| Decision #15 per-loading convergence judged by its own rule | B-1.9 item 3, B-10.4 | SPEC-TECH-001 v7: 2.4, 2.5, 11.7, 12 |
| Decision #16 build without per-loading convergence; batch effect documented (option C) | B-0.1, B-1.9, B-8.0, B-8.4, B-8.6, B-10.4 | SPEC-TECH-001 v7.2: 2.5, 5.6, 6.9, 12 |
| Decision #17 the exception on eight 764 loadings accepted at their measured flux differences; documented | B-8.0, B-10.4 | SPEC-TECH-001 v7.15: 6.4 V-13, 6.6, 6.6.1, 12, 12.1.2 |
| Decisions #18 to #20 the corrected control cells; GA regions follow them; SDM non-binding; five-map exception | B-0.1, B-7.6, B-8.0, B-8.4, B-10.4 | SPEC-TECH-001 v7.18: 3.2, 3.10, 5.6, 6.6.1, 8.1, 8.5, 8.7, 12; SPEC-COMP-M4.13-CELLS |
| Decision #24 (F-0406) fuel-type library | B-0.4, B-13.1 to B-13.3, B-13.9 | SPEC-TECH-001 v7.20: 3.5, 4.2, 5.6, 7.6, 8.4, 16; SPEC-COMP-MC01-FUELLIB 3.1, 3.2, 3.7 to 3.9 |
| Decision #24 (F-0407) choice of fresh types per problem | B-1.1, B-3.9, B-5.4, B-9.12, B-13.4 to B-13.8 | SPEC-TECH-001 v7.20: 3.1, 3.2, 3.6, 4.2, 4.3, 5.1, 16; SPEC-COMP-MC01-FUELLIB 3.3 to 3.6 |
| Decision #24 (F-0408) library documentation | B-11.9, B-13.10 | SPEC-TECH-001 v7.20: 12, 16; SPEC-COMP-MC01-FUELLIB 9 |
| Decision #25 Gd levels are wt% Gd2O3 in 12 Gd rods; A and B outside the library | B-13.1, B-13.2 | SPEC-COMP-MC01-FUELLIB 1, 3.2, 3.9 |
| Decision #31 (F-0700, F-0701) assembly loadings | B-9.12, B-13.8, B-14.1, B-14.3 to B-14.6, B-14.8, B-14.9 | SPEC-TECH-001 v7.24: 3.3, 3.5, 4.2, 4.3, 5.5, 5.6, 9.2, 17; SPEC-COMP-MC02-LOADINGS |
| Decision #32 A and B Gd2O3 5.0 and 3.75 wt% | B-13.2, B-14.2 | SPEC-TECH-001 v7.24: 3.5; SPEC-COMP-MC02-LOADINGS 3.3 |
| Decision #33 (F-0780, F-0781) uncapped cycle-length extrapolation | B-1.5, B-8.4, B-8.5, B-13.6, B-14.7 to B-14.9 | SPEC-TECH-001 v7.24: 3.4, 5.5, 5.6, 7.4, 7.6, 7.7, 8.6, 17; SPEC-COMP-MC02-EXTRAP |

## 16. Decisions made at the M2 gate (decision #13), before it, at M3 (decisions #14 to #16), at M4 (decision #17), after sign-off (decisions #18 to #20) and in maintenance cycles MC-01 (decisions #24 and #25) and MC-02 (decisions #31 to #33)

Every decision that the items above depend on is made. The questions still open with Pete are listed at the end of this section; none of them changes an item until he answers.

| Item | Question | Decision | Written into |
|---|---|---|---|
| Q1 | Where the toy model lives relative to the GA code | Own package, no imports from the GA code; GA parts stay with the GA code; `ssga.bwr_toy` keeps working (decision #11) | B-2.6, section 17 |
| F-0021 | Whether a loading's numbers may depend slightly on the rest of its batch | Committee recommendation (decision #13): measure now with the slowest-converging loadings, rank flips included, and keep the measurement as a standing check; per-loading convergence goes into the final version if it keeps the class S limits, reaches round-off, costs at most 5% on the headline case and does not delay the final version; otherwise option C (document the measured effect) | B-1.9, B-8.4, B-8.6, B-10.7 |
| F-0022 | What a single loading passed as a 1D array does | Option A: a batch of one everywhere | B-1.10 |
| F-0023 | Whether the model reports solves that stop before converging | Option B: diagnostic keys; the quick start tells users to check them | B-6.5, B-11.8 |
| F-0080 | Whether a faster method with a small headline speed-up is adopted | Option B: 1.1x for a method that moves no number beyond B-8.2, 1.3x for one that does; judged on medians of repeated paired timings at a fixed thread count, spread stated; single precision counts as number-moving unless shown otherwise; the report states openly that a number-moving method is unlikely to reach 1.3x on the 240-assembly core | B-10.1 to B-10.4 |
| F-0125 | Where the separate model lives and its name | Option A: a folder `toybwr/` in this repository, delivered in the same pull request | 1.2, B-12.7 |
| F-0126 | The future of `ssga.bwr_toy` | Option A: a permanent thin way in, with no warnings | B-2.6, B-12.4, B-12.8 |
| #12 (1) | How GA users meet number-moving changes | One rerun, on the final version; the steps in between are internal | B-8.5, B-8.8 to B-8.10 |
| #12 (2) | How the work is delivered | One pull request at the end | B-8.9, B-12.7 |
| #12 (3) | Who the model is for | Any optimizer, not only GAs | B-11.3, B-12.10, B-12.11 |
| #13 | Version stamp in saved GA results | Every saved GA result records the identifier that scored it | B-5.9 |
| #14 | What a faster solve method must show on the difficult loadings where today's method misses the flux check (F-0142, F-0143) | "Must pass the flux check outright": today's numbers kept and the miss documented; a new solve method must pass the flux check on every difficult loading, with no exception | B-8.0, B-8.3, B-10.4 |
| #15 | Whether that rule also applies to per-loading convergence (F-0240) | "No, use its own rule": per-loading convergence is judged by the rule of B-1.9 item 3 (decision #13) | B-1.9, B-10.4 |
| #16 | Whether to authorise the full build as proposed, with per-loading convergence (M3 gate; answers Decision 2, F-0144) | "Proceed without per-loading conv.": the build goes ahead without per-loading convergence, and the manual documents the batch effect on power shapes (F-0144 option C wording) | B-0.1, B-1.9, B-8.0, B-8.4, B-8.6, B-10.4 |
| #17 | How the flux check treats the 764-assembly core's slow loadings at the hot worth of B-7.5 (F-0299, F-0300; F-0287) | Chose "Accept measured, document it" (decision card, 2026-12-02 12:32Z). Logged change: "Option (0) final: the eight 764 maps (sets 330-335, 339, 340) are held to their own measured per-map values (V13_MAP_RECORD; worst 2.2234e-4 warm start, set 330; worst flat start 1.9026e-4, set 333); every other map stays at 1e-4; k-eff within 1e-6 on all; the manual and guide state the numbers (SPEC-TECH-001 v7.15 12.1.2). Decision #14 still applies to any new solve method. Check-in summary: no objection raised after two nudges; accepted as no objection (TL ruling D-0031); the tag is local and movable." (row 17, as rewritten; v5.4) | B-8.0, B-10.4 |
| #18 | The control cells were shifted by one assembly, and edge cells without four assemblies had blades (Pete's own finding) | "Fix it in 2.0.0 now": blades centred on the core centre; only full cells have a blade (change note 0.0000000000) | B-0.1, B-7.6, B-8.4 |
| #19 | Whether the GA's crossover regions follow the corrected cells | Option 1: they follow the corrected cells, with no GA code change | B-7.6, B-12.4 |
| #20 | Accept the new results: the shutdown margin no longer binds; the five-map 764 set | "Accept, SDM non-binding": no data change; stuck rod as the symmetric set; the five maps held to their measured values | B-7.6, B-8.0, B-10.4 |
| #24 | (Change request, FB-0001) a fuel-type library, a per-problem choice of the available types, and a library chapter | "now": urgent maintenance cycle MC-01, release 2.1.0 (minor); A and B unchanged and default (change note 0.000000000000) | B-0.4, B-1.1, B-3.9, B-5.4, B-9.12, B-11.9, section 18 |
| #25 | How to read "Gd loading 2 to 8 percent" | Chose "Gd2O3 wt% in 12 Gd rods": wt% Gd2O3 in each of 12 gadolinia rods; A (8 rods) and B (5 rods) stay unchanged, outside the library | B-13.1, B-13.2 |
| #31 | (Change request, FB-0002) assembly loadings for every fuel type, as a minor update | "OK, let's do Option A ..." (project thread, 01:37Z): maintenance cycle MC-02, release 2.2.0 (minor); the Liaison's reading (180 kgU, 3.81 m, 92 rods, same uranium per rod, Gd2O3 at wt% of the rod's oxide) (change note 0.000000000000, v5.9) | B-9.12, B-13.8, section 19 |
| #32 | Which Gd2O3 wt% A and B carry for their loadings | Chose "From the burnout rule: 5.0 / 3.75" (decision card, 01:41:36Z) | B-13.2, B-14.2 |
| #33 | (Change request, FB-0003) uncapped linear extrapolation of cycle energy when the core is still critical at the end of the depletion window | "now", folded into MC-02 / 2.2.0: on by default, cap removed, linear-reactivity-slope fallback, extrapolation flagged and sized in the results, numbers moving only where today's limit is reached | B-1.5, B-8.4, B-8.5, B-13.6, B-14.7, B-14.8 |

Questions open with Pete. None changes an item above until he answers:
- **F-0135** Whether a faster solve method must also show no clear slowdown when loadings are scored one at a time (a batch of one), as an annealing-type optimizer would score them. Today the bars of B-10.1 look at the headline case and the larger cores only; B-12.11 only reports the one-at-a-time speed. Recommended: add the no-clear-slowdown test at one loading (option B of the finding).

## 17. A separate model package (AC-15, decision #11)

What I can do, in my terms: I can import and test the model without the GA, and my GA code keeps working unchanged.

- **B-12.1** I can import the model as `toybwr` (`import toybwr`, `from toybwr import ToyBWR`). Importing it, building a model, evaluating loadings and running `python -m toybwr` load no part of the GA code (`ssga`), even when the GA code is present in the same checkout.
- **B-12.2** `toybwr` holds everything that belongs to the model: the model class, the physics functions, the three data files, the input errors (B-2.5), the version identifier (B-5.3) and the command line (B-3.8). It holds nothing that belongs to a GA: no ready-made GA problems, no registry of problems and no shared model built at import.
- **B-12.3** I can test the model on its own: `python -m pytest toybwr/tests` runs the model's own tests, and they pass on a checkout where the GA code cannot be imported. The same tests also run as part of `python -m pytest tests` (B-5.1).
- **B-12.4** My GA code keeps working unchanged. Everything in B-2.1 to B-2.3 holds: `ssga.bwr_toy` keeps every name, data path, command-line option and result key that the reference GA, the CPGA, the benchmark scripts and the existing tests use. Each model name there gives me the same object as the same name in `toybwr`, so a model built through either name is the same kind of object and gives the same numbers. The ready-made problems, `register` and the shared model stay in `ssga.bwr_toy`. Nothing in my GA code shows a new warning (F-0126 A, decision #13). *(v5.5, decision #19: the GA's code is unchanged, but the model's control cells, which the reference GA uses as crossover regions, are the corrected cells of B-7.6, so a seeded GA run follows a different path.)*
- **B-12.5** Moving the model into its own package changes no number. Every result through either name is the same as before the move, bit for bit on the same machine; the regression lock shows this against the baseline of the current main branch (B-8.2). The version identifier is the same through either name.
- **B-12.6** The three data files are in the model's own folder, and the existing paths `ssga/data/bwr_toy_data.json`, `bwr_toy_data_560.json` and `bwr_toy_data_764.json` keep working with the same content. A model built from either copy gives the same numbers and the same version identifier, because the identifier names the content (B-5.4). If the two copies of a file ever differ, a test fails and names both files (B-5.6).
- **B-12.7** The model package is a folder `toybwr/` in this repository, with its own data files, tests and command line, delivered in the same single pull request as the rest of the work (F-0125 A, decision #13; decision #12 (2)).
- **B-12.8** The manual describes the model as the package `toybwr` and stays GA-agnostic (B-11.3). The user guide for GA developers shows `ssga.bwr_toy` as the GA's way in to the same model (F-0126 A, decision #13).
- **B-12.9** Results scored through `ssga.bwr_toy` and through `toybwr` that carry the same version identifier are comparable and may be mixed in one comparison (compare B-8.6 item 7).
- **B-12.10** The model makes no assumption about how I search (decision #12 (3)). Its names, results, messages, documentation and command line use no GA terms such as population, genome or fitness in anything new, it keeps no state between my calls, and it does not assume that loadings come in generations. Names that GA code already uses stay as they are (B-2.1). The two ready-made objectives (B-1.7) stay with the GA code; the user guide shows which result keys make them up, so any optimizer can build the same numbers from one evaluation.
- **B-12.11** I can evaluate one loading at a time as a normal way of working, as an optimizer that scores one candidate at a time does: a batch of one (B-1.10) gives the full result set, evaluating it twice gives identical numbers (B-1.8), and its numbers differ from the same loading's numbers inside a batch by no more than B-1.9 allows. The speed of one-loading evaluation is measured and reported with every solve-method change (B-10.2).

## 18. The fuel-type library and the choice of fresh types per problem (decision #24, decision #25; F-0406, F-0407, F-0408; release 2.1.0)

What I can do, in my terms: I can choose, for each problem, which fuel types may be loaded fresh, from a library of 40 new types plus A and B. If I choose nothing, the model is exactly the 2.0.0 model.

- **B-13.1** *(F-0406; #24, #25)* Each of the three data files defines 42 fuel types: A and B, unchanged, and the fuel-type library of 40 types, 4.2, 4.3, ..., 4.9 wt% U-235, each without gadolinium or with 2, 4, 6 or 8 wt% Gd2O3 in each of 12 gadolinia rods. Library types have short names that say what they are and sort by enrichment and then by Gd: `E<ee>G<g>`, for example `E45G4` for 4.5 wt% U-235 with 4 wt% Gd2O3 and `E45G0` for 4.5 wt% U-235 without Gd. Each library type is marked as a library member in the data file. The three files hold the same 42 types with the same values.
- **B-13.2** *(F-0406; #24, #25)* An outside program can read every fuel type from the data file alone, with the same keys for all 42: a label in words, whether it is a library member, and three numeric descriptors: the U-235 enrichment (wt%), the Gd2O3 content (wt% in each Gd rod, 0 for a type without Gd) and the number of Gd rods (0 or 12 for library types; 8 for A and 5 for B). *(v5.9, decision #32; replaces the 2.1.0 sentence on A and B)* A and B state their Gd2O3 content: 5.0 wt% (A, 8 rods) and 3.75 wt% (B, 5 rods), from the library's own burnout rule (B-14.2). A user data file may still say "not stated" (JSON null) for a type with Gd rods when it has no assembly loadings; the user guide shows how to read it safely. The labels of A and B are unchanged.
- **B-13.3** *(F-0406; #24)* Each library type's hot k-inf curve has the model's two-mode form, and a type without Gd has the single-mode case (no rise; it only falls with exposure), as the customer asked. The curve values come from a calculation notebook that anyone can rerun, from a documented basis of how such curves change with enrichment and Gd content; the notebook also checks that the data files hold exactly its output. k-inf stays positive at every exposure a cycle can reach.
- **B-13.4** *(F-0407; #24)* **The default problem is unchanged.** If I build the model without choosing fresh types, in Python or on either command line, its fuel types are A and B (in that order), its candidates are the data file's own (78, 182 or 247, in the same order), and every result on all three cores is the same as in 2.0.0, bit for bit on the same machine. Only the version identifier differs (B-13.9). My GA code, the reference GA, the CPGA and the ready-made problems keep working unchanged on the default problem (B-2.1 to B-2.3).
- **B-13.5** *(F-0407; #24)* I can choose the fresh types of a problem when I build the model: no choice (the default problem), "all" (all 42 types), or a list of type names in any order. I may leave A and B out. The model then tells me its fresh types, sorted. Its list of fuel types holds my chosen types and also any type its burned fuel uses (A and B in the shipped files), in sorted order, so A and B keep the indexes 0 and 1. The order of my list, and "all" against the full list written out, make no difference. *(v5.8, decision #26:)* Choosing types does not change any type's physics: a loading of A and B evaluated by fuel type and exposure gives the same numbers with a choice of A and B as on the default problem; with a choice that holds a library type it gives the same numbers for the first 7 depletion steps, and its cycle length is the same whenever the cycle ends within those 7 steps (B-13.6).
- **B-13.6** *(F-0407; #24)* When I choose fresh types, the candidates of the problem are: for each chosen type, as many fresh candidates as the data file has fresh candidates in all (30, 70 and 95 on the 240-, 560- and 764-assembly cores), at zero exposure, then the data file's burned candidates, unchanged and in the same order. So one chosen type can fill every fresh position the default problem can fill, and several chosen types together allow more fresh bundles than the default problem. The number of candidates, and so the length of a key vector, follows from my choice (for example 78 for one type and 108 for two on the 240-assembly core). Choosing exactly A and B is therefore a different problem from the default problem. The reference loading belongs to the default problem, so a problem with a choice has none. If I evaluate by fuel type and exposure and mark a position fresh, its type must be one of the problem's fresh types. *(v5.8, decision #26:)* When my choice holds at least one library type, the model follows the cycle for 11 depletion steps instead of the data file's 7, so a cycle longer than the default window is resolved: *(v5.9, decision #33; replaces "the longest cycle length it can report is 1271.74 EFPD instead of 880.43 EFPD")* cycles up to 1076.09 EFPD instead of 684.78 EFPD end inside the window rather than being extrapolated past it (B-14.7), and the step-by-step results have 12 states instead of 8. A choice of A and B only, and the default problem, keep 7 steps and give exactly the 2.1.0 numbers. The window is set by the model from my choice and the data file; there is no data key for it. Evaluating a loading on such a problem takes up to about 1.5 times as long as the same loading evaluated with 7 steps (F-0640, Liaison wording fix under decision #26). With "all", a loading made from random keys holds nearly every position fresh and every such loading is still critical at the end of the 11-step window. *(v5.9, decision #33; replaces "so its cycle length shows 1271.74 EFPD and does not tell loadings apart")* Its cycle length is therefore extrapolated (B-14.7): the lengths differ from loading to loading, but they rank such loadings only coarsely; whatever makes the loadings should control how many fresh bundles they hold. The documentation says that the fuel curves are stated to be accurate up to 40 GWd/t, while bundles in a cycle reach 52 to 68 GWd/t (more on a choice with library types), so late-cycle results rest on the curves beyond that range; k-inf stays positive there.
- **B-13.7** *(F-0407; #24)* The version identifier of a model built with a choice of fresh types names that choice, so results scored on different choices cannot be mixed by mistake: every saved GA result records it and the analysis refuses to mix identifiers (B-5.9). Two models built with the same set of types have the same identifier. The default problem's identifier has no such part.
- **B-13.8** *(F-0406, F-0407; #24)* These stop with one message in the form of B-9.1, as a kind of `ValueError` (B-2.5), before any physics is computed (B-9.10):
  1. a choice that is not "all" or a list of names; a single name not in a list (the message shows how to write it); an empty list; a name given twice; a name that is not a fuel type of the data file (the message lists every defined type);
  2. a data file whose fuel-type description contradicts itself: a missing descriptor; an enrichment or Gd2O3 content out of range; a type without Gd rods that has Gd2O3, or the other way round; a type without Gd whose curve has a burnable-absorber rise, or a type with Gd whose curve has none; a single-mode curve whose start and peak values differ; a described type with no price; or an inventory entry of the data file that uses a library type;
  3. a fresh position, on a problem with a choice, loaded with a type that is not one of its fresh types;
  4. *(v5.9, decision #31)* a data file whose assembly loadings are incomplete, or do not match a fuel type's enrichment, Gd2O3 content and Gd rod count on the file's loading basis (B-14.3).
  A data file that 2.0.0 accepted, and whose fuel types use none of the keys `library`, `enrichment_wt_pct`, `gd2o3_wt_pct` and `n_gd_rods`, is still accepted (B-9.11). *(v5.9, decision #31)* A data file that 2.1.0 accepted, and that has no assembly loadings, is still accepted (B-14.4).
- **B-13.9** *(F-0406, F-0407; #24)* The model version is 2.1.0, a minor release. The regression lock shows that the default problem gives the 2.0.0 numbers on all three cores, bit for bit, and keeps showing it. The data files change (the library is in them), so their part of the identifier changes too, and a 2.0.0 data file loaded by 2.1.0 is reported as not released.
- **B-13.10** *(F-0408; #24)* The documentation:
  1. the manual has a chapter on the fuel-type library: every type's k-inf (LRM) curve (one figure per enrichment is acceptable), a table of every type's values and descriptors, and the basis for how the curves were approximated or derived, with sources and the strength of the evidence, or the plain words "assumed, no published source found";
  2. the main body of the manual keeps its examples with A and B; its table of inputs (B-7.1) points to the chapter for the library curves;
  3. the user guide shows how to choose fresh types in Python and on the command line, what a choice does to the candidates (B-13.6), how to read the descriptors, the new messages, and the identifier's new part;
  4. the programmer's manual covers the changed code, with line-numbered listings and cross-references to these items;
  5. release notes and a changelog for 2.1.0;
  6. everything stays GA-agnostic (B-11.3) and in Pete's voice, with "the developers" for self-reference.

## 19. Assembly loadings and the uncapped cycle length (decisions #31 to #33; F-0700, F-0701, F-0780, F-0781; release 2.2.0)

What I can do, in my terms: an optimizer can describe fresh fuel by its physical loadings, kilograms of U-235 and of Gd2O3 per metre, read from the data file; and designs that are still critical at the end of the depletion window get distinct cycle lengths instead of tying at a limit.

- **B-14.1** *(F-0700; FB-0002, #31)* Every fuel type in the three data files (A, B and the 40 library types) gives two assembly loadings: U-235 and Gd2O3, each in kg per metre of active fuel height of one assembly (Gd2O3 0 for a type without Gd rods). They follow from the type's enrichment, Gd2O3 content and Gd rod count on one assembly basis that the data file states: 180 kg of uranium per assembly (the model's existing uranium mass), 3.81 m of active height, 92 fuel rods, all full length and holding the same uranium, and a gadolinia rod adding Gd2O3 at its stated wt% of the rod's oxide. The formulas and the molar masses are documented, so anyone can recompute every value.
- **B-14.2** *(F-0700; #32)* A and B carry 5.0 wt% Gd2O3 (8 rods) and 3.75 wt% Gd2O3 (5 rods), from the library's burnout rule of 2.4 GWd/t per wt% (A burns out at 12 GWd/t, B at 9). Their curves, costs and labels do not change.
- **B-14.3** *(F-0700; #31)* When the model loads a data file that has the loading basis, it checks that every fuel type has both loadings and that each agrees with the value computed from the type's description, to within 1 × 10⁻⁶ kg/m; a changed enrichment, Gd2O3 content or Gd rod count therefore fails. Loadings without the basis, a basis without loadings, loadings on some types only, a malformed basis, or a Gd2O3 content left "not stated" in such a file stop with one message in the form of B-9.1 that names the fuel type and the key (B-13.8 item 4).
- **B-14.4** *(F-0700; #31, #29)* A data file without assembly loadings (any file 2.1.0 or 2.0.0 accepted) still loads and gives the same results as before; asking it for loadings gives a message saying the file has none.
- **B-14.5** *(F-0700; #31)* An outside program can ask the model for the loadings of every fuel type in the data file, or of the types it names, whatever fresh types the problem was built with: a mapping from type name to its two loadings, as plain numbers, which it may change without affecting the model. An unknown name, or a single name not in a list, stops with a message in the form of B-9.1. There is no new command-line option.
- **B-14.6** *(F-0700; #31)* The loadings change no result: every number of every problem is the same as in 2.1.0, bit for bit; only the data files, and so the version identifier, change. The model imports nothing from any optimizer's code (B-12.1).
- **B-14.7** *(F-0780; FB-0003, #33)* When a loading is still critical (hot k-eff at or above 1.0) at the last depletion step, its cycle length is extrapolated past the window with no upper limit: up to two steps past the window with the last step's slope, as in 2.1.0, and beyond that with the steeper of the last step's slope and the model's linear-reactivity slope, so the estimate stays finite and grows with the loading's excess reactivity. Every cycle length that did not reach the 2.1.0 limit (two steps past the window: 880.43 EFPD, or 1271.74 EFPD with library types chosen) is the same as in 2.1.0, bit for bit; one that reached it is now at least that limit. Each result says whether its cycle length was extrapolated past the last step and how far (EFPD). The cycle-length shortfall below 620 EFPD does not change, because every extrapolated cycle already ends past the target. This is on by default. The command-line table keeps its columns; only cycle lengths that reached the old limit change in it.
- **B-14.8** *(F-0700, F-0780; #31, #33)* The model version is 2.2.0, a minor release. It has its own regression baseline and a before/after report for Pete (B-8.6) of the one change that moves numbers, with a proof that only the cycle lengths that reached the old limit moved, and by the rule of B-14.7. The regression lock keeps showing it.
- **B-14.9** *(F-0701, F-0781; #31, #33)* The documentation: the manual's fuel-type library chapter gives the loading basis, the formulas with their sources, a worked example and a table of every type's loadings; the manual and user guide describe the new data keys, the method, the new messages and how older files behave; every place that stated the cycle-length limit or the tie now describes the extrapolation and states its accuracy limits in plain words (straight-line in k-eff against exposure; it knows nothing of gadolinia still to burn out, of power-shape changes, or of the fuel curves' stated range past the window; it overestimates, more the further it reaches; how well it ranks loadings, from the report); the programmer's manual covers the changed code with listings; release notes and a changelog for 2.2.0. Everything stays GA-agnostic (B-11.3), in Pete's voice, with "the developers" for self-reference.
