---
id: SPEC-COMP-M4.13-CELLS
type: component
author_role: architect
milestone: M4.13
version: 1.2
status: in-review
owner: team
inputs: ["D-0035 (T-M4.13-2, on Pete's answers)", "D-0034 (T-M4.13-2 items 1 to 6)", "log/decisions.md (rows 18, 19 and 20)", "findings/F-0376", "findings/F-0377", "findings/F-0378", "findings/F-0385", build/prototypes/cells/liaison-cells.py, build/prototypes/cells/cells-prototype.patch, build/prototypes/cells/NOTE-T-M4.13-3.md, build/prototypes/cells/NOTE-T-M4.13-4.md, "SPEC-TECH-001 (v7.17)", "SPEC-BEH-001 (v5.4)", "SPEC-COMP-M4.5-HOTWORTH (v1.3, the pattern for a number-moving step)", "SPEC-COMP-M4.12-FINAL (v1.5)", "SPEC-COMP-M4.9-INTEG (v2)", EXT-CPGA-001, "toybwr/model.py and ssga/reference_ga.py at 25ca531 (read only)"]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, writer, release-manager, liaison]
---

# Component note: the control-cell correction, `2.0.0-dev.2` (T-M4.13-2)

## 0. Change note

**v1.2 (CALC-015 Conclusion 8, 2026-12-08).** Text only. Section 6 and section 13: v1 said that no random loading violates SDM on 2.0.0. That is not quite true. It now says that SDM decides no loading's feasibility on any core, because every loading that violates SDM also violates bundle power, and it gives CALC-015's counts. Decision #20's row stays as logged.

**v1.1 (F-0385 ruling, 2026-12-08).** Text only. Section 7, commit B: the sequence-mode case of `test_cycle.py::test_diagnostics_on_lock_control_variants` is added to the list of tests that change. No other change.

**v1 (D-0035, 2026-12-08).** This is the first version. It writes in decision #18 (the corrected control cells), decision #19 (option (A) of F-0376: the GA follows the corrected cells) and decision #20 (accept the results; SDM no longer binds; the stuck rod keeps its symmetric-set definition; the five-map 764 set at its measured values). It covers items 1 to 6 of D-0034 T-M4.13-2 and items 1 to 4 of D-0035 T-M4.13-2.

**What I read.** The inputs above. The code facts come from `toybwr/model.py` and `ssga/reference_ga.py` at `25ca531`, read only. The measured values come from the Engineer's NOTE-T-M4.13-3 (CALC-016) and the Test Engineer's NOTE-T-M4.13-4. I ran the Liaison's rule on a scratch export for the counts in section 3.

## 1. What this note is

This note is the design of the second number-moving change in 2.0.0, and the steps that bring it in. It follows the pattern of the hot worth step (SPEC-COMP-M4.5-HOTWORTH): an internal step with its own version, baseline, tag and before/after report, and then the final version again.

**Terms.**
- **Control cell:** the group of assemblies around one cruciform control blade. Under decision #18 the cells are centred on the core centre. In the quarter core, the centre cell holds 1 node, each cell on a symmetry plane holds 2, and each interior cell holds 4.
- **Bladed cell:** a cell that holds 4 assemblies in the full core, and so has a blade (decision #18).
- **Unbladed cell, unrodded node:** a cell near the periphery with fewer than 4 assemblies in the full core, and its nodes. They are never rodded, hot or cold, and never stuck.
- **Rod group:** a bladed cell and its mirror image across the core diagonal. Both always share one insertion fraction (octant symmetry).
- **Stuck rod (symmetric set):** the blades of one bladed quarter-core cell, together with all their mirror-symmetric copies in the full core, left out while every other blade is in. This is the model's definition today, kept by decision #20.

## 2. The decisions this note carries out

| Decision | What it fixes |
|---|---|
| #18 (row 18) | Cells are centred on the core centre: block = (node + 1) // 2 in each direction. A cell has a blade only if it holds 4 assemblies in the full core. Octant symmetry is kept. `control_cell` stays 2, with no data change. The fix is folded into 2.0.0 |
| #19 (row 19) | Option (A) of F-0376. `cell` and `n_cells` follow the corrected cells, every cell bladed or not. A new additive attribute `cell_bladed` marks the bladed cells. The GA and the CPGA cross over on the corrected cells, with no GA code change. The names and calls of EXT-CPGA-001 are unchanged, and only their values change |
| #20 (row 20) | Build as prototyped, with no data change. SDM is computed as today and documented as non-binding on 2.0.0. The stuck rod is the symmetric set, among bladed cells only. On 2.x the five 764 maps {330, 331, 332, 333, 340} are held to their measured values; sets 334, 335 and 339 return to 1e-4 |

## 3. The cell map (item 1)

**Rule.** With cs = `geometry.control_cell` (2 in every shipped file), node (i, j) of the quarter core (0-based) is in the cell with block (bi, bj) = ((i + cs // 2) // cs, (j + cs // 2) // cs). For cs = 2 this is ((i + 1) // 2, (j + 1) // 2), as decision #18 states. A cell's full-core assembly count is its quarter-node count times 4 if bi = bj = 0 (the centre cell), times 2 if exactly one of bi, bj is 0 (a symmetry-plane cell), and times 1 otherwise. The cell is bladed when that count equals cs² (4).

**What `control_cell` means.** The data value stays 2 and keeps its meaning: a cell is cs × cs assemblies around one blade. What changes is how the code reads it: the blocks are offset by cs // 2 so that a blade sits on the core centre. For any value other than 2 the rule above is defined, but no shipped file uses one and no test verifies one. The data check E-L06 (`control_cell` ≥ 1) is unchanged.

**Counts** (shipped data; NOTE-T-M4.13-4 1 checked them independently, node by node):

| Core | Positions | Cells (`n_cells`), old → new | Bladed cells | Unbladed cells | Rod groups (`n_groups`) | Unrodded nodes |
|---|---|---|---|---|---|---|
| 240 | 60 | 17 → 22 | 17 | 5 | 10 → 10 | 11 |
| 560 | 140 | 39 → 44 | 39 | 5 | 22 → 22 | 11 |
| 764 | 191 | 52 → 62 | 52 | 10 | 29 → 29 | 14 |

The equal counts of bladed cells and rod groups to the old cells and groups are a coincidence of the outlines; the cells themselves differ.

## 4. How unrodded nodes are represented (item 1)

The constructor builds these attributes (names in **bold** are public):

| Attribute | Type, shape | Meaning |
|---|---|---|
| **`cell`** | int (n_pos,) | the decision #18 cell of each position, every cell bladed or not (decision #19). Cell ids are 0 … n_cells − 1, in the order of `np.unique` of the block key (bi × 1000 + bj), as today's code orders them |
| **`n_cells`** | numpy int | number of cells, bladed or not |
| **`cell_onehot`** | float (n_pos, n_cells) | position-to-cell map, as today |
| **`cell_size`** | float (n_cells,) | quarter-core positions per cell, as today |
| **`cell_bladed`** (new, additive) | bool (n_cells,) | True where the cell has a blade |
| **`cell_group`** | int (n_cells,) | rod group of each bladed cell; **−1 for an unbladed cell** |
| **`n_groups`** | numpy int | number of rod groups, formed from bladed cells only |
| **`group_onehot`** | float (n_cells, n_groups) | cell-to-group map; the row of an unbladed cell is all zeros |
| `_node_bladed` | bool (n_pos,) | `cell_bladed[cell]`; private |
| `_cell_assemblies` | int (n_cells,) | full-core assemblies per cell; private |

`cell_group` is −1, not 0, for an unbladed cell, so that no expression of the form `cell_group[cell] == g` counts an unbladed node in a group. (The prototype used 0, which would let `tests/test_bwr_toy.py`'s octant check take an unbladed node as group 0's first node.) The constructor asserts that `cell_bladed` is equal on a cell and its diagonal mirror. It is, by the symmetry of the outlines (E-L06 requires a symmetric outline).

**The four places that must treat unrodded nodes as never rodded:**

1. **Rod-insertion map (`rod_fraction`).** The node fraction is the group fraction for a bladed node and 0 for an unrodded node, whatever x and rank are. The code multiplies by `_node_bladed`; an index of −1 must not leak a group's fraction into an unbladed node.
2. **Hot rod search (`critical_search`).** Rod groups are bladed only, so `rank` has n_groups columns as today. The group keys (`gmean`) use `cell_onehot @ group_onehot`, whose zero rows leave unrodded nodes out of every key. Sequence mode inserts groups in key order, so x ∈ [0, n_groups]; ceiling mode keeps x ∈ [0, 1 + `ceiling_width`].
3. **Cold rodded map (SDM).** The cold rodded k-inf is k∞_cold − W_cold on bladed nodes and k∞_cold on unrodded nodes. (Today the code subtracts W_cold on every node.)
4. **Stuck-rod choice.** The score `(kc * importance) @ cell_onehot` is −∞ on unbladed cells, so the top two candidates are bladed cells. The stuck cell keeps k∞_cold on its nodes. A stuck cell is the symmetric set of section 1 (decision #20): sticking a quarter-core cell sticks all its symmetric copies, which is how a quarter-core model represents it and how the code works today. k_stuck is the larger cold k-eff of the two candidates, as today.

## 5. Node weighting is unchanged (item 3)

Every weighting stays as it is today. Group means stay node means over the quarter core: (v @ `cell_onehot` @ `group_onehot`) / (`cell_size` @ `group_onehot`), so a centre-cell node and a plane-cell node weigh the same as an interior node, as before. The stuck-cell score stays a plain sum over the cell's quarter nodes. Relative power stays normalised to mean 1 over all fuel nodes, unrodded nodes included. No full-core multiplicity enters any weight; `_cell_assemblies` is used only to decide which cells are bladed. Introducing a new weighting would be a second physics change, which D-0034 does not allow.

## 6. Public outputs: what changes (item 2; decision #19)

**No result key changes shape, dtype or meaning.** CALC-016 asserts shape and dtype for every key on all three cores (NOTE-T-M4.13-3). The values move, as for any number-moving step.
- `rod_x` stays float (P, S+1). In the shipped ceiling mode its range stays [0, 1.4]. Its values rise at every state, because fewer nodes carry rods.
- `model_version` is `2.0.0-dev.2` in the step, then `2.0.0`.
- `n_solve_unconverged` and `search_converged` keep their meaning. With the shipped controls every search converges and no solve stops at its cap (NOTE-T-M4.13-3).
- The CLI text keeps its lines and format; only numbers change.

**Attributes (SPEC-TECH-001 3.2).** Names, dtypes and meanings are kept. Values change, and the shapes that depend on n_cells change: `cell`, `n_cells`, `cell_onehot`, `cell_size`, `cell_group` (and −1 on unbladed cells), `group_onehot`. `cell_bladed` is new and additive. `importance` is unchanged.

**EXT-CPGA-001 (decision #19).** Of the names the CPGA uses, `cell` and `n_cells` change value; every other name and every call is unchanged. The reference GA's `Layout.cells` and `crossover` draw regions from the new cells, so a seeded GA run follows a different path even apart from the model's numbers. No GA code changes. **The CPGA notice** (T-M4.12b-13) must say: the 2.0.0 numbers changed before release (control cells, decision #18); the identifier and every name and call are unchanged; `cell` and `n_cells` now give the corrected cells (240 core: 22 cells, of which 17 have a blade); region crossover therefore uses those cells; and the rerun is on the pushed 2.0.0.

**Saved results.** No new key. Results scored by the old 2.0.0 build (`c477d3b`) carry the same identifier string as the new 2.0.0 (section 7). None was released, and the CPGA's result files carry no identifier (F-0317), so this is a team-internal hazard: team records made on `c477d3b` are superseded and are not compared with new 2.0.0 results.

**SDM (decision #20).** SDM is computed as today. On 2.0.0 it no longer binds on any core, in this sense: **SDM decides no loading's feasibility on any core, because every loading that violates SDM also violates bundle power.** The reference loading's SDM is about +0.014 (240), +0.021 (560) and +0.023 Δk (764), against the 0.01 Δk limit's violation before (NOTE-T-M4.13-3, F-0377). On the 240 core, 5 of the 300 random loadings (`default_rng(3240)`) and 1 of the 300 loadings of the F-0312 sample violate SDM, the smallest SDM being −0.0007 Δk; on the 560 core, 1 of 300 does; every one of these also violates bundle power. No regression loading violates SDM, and the best searches have SDM of at least +0.019 Δk (CALC-015 Conclusion 8). The reason: the old model's worst stuck cell was cell 0, a 4 × 4 block of 16 assemblies at the core centre; that cell no longer exists, and the centre and plane cells now rod the centre row and column. The bundle power limit still binds on all three cores. No data changes. The docs say plainly that SDM does not bind on 2.0.0, and why.

## 7. The version steps (item 4)

**Step `2.0.0-dev.2` (M4.13), the D-0019/D-0024 pattern.**
- **Commit A** (Engineer): the code of sections 3 and 4 in `toybwr/model.py`, the public `cell_bladed`, and `MODEL_VERSION` `2.0.0-dev.2`. No data file, no other product file. The lock fails on purpose for want of the step baseline; the Engineer records which tests fail and why. Docstrings of the changed functions and of the module say what section 4 says.
- **Commit B** (Test Engineer; test files and baseline only): the baseline `_2.0.0-dev.2` (`.npz`, `.json`), selected by both lock readers; in `toybwr/tests/test_physics.py`, the cold-map rebuild takes the cell map and `cell_bladed` from the model (no copy of either rule in the test), `V13_MAP_RECORD` for 2.x holds the five maps of section 8, and `V13_FAST_SET` is re-stored per core; the independent cell-map test (T-M4.13-4 item 1) as a regression test, including `cell_bladed` and the counts of section 3; any test that pins `n_cells` or cell counts, updated and listed; and `toybwr/tests/test_cycle.py::test_diagnostics_on_lock_control_variants[mode-sequence]`, which on the corrected cells meets one sequence-mode search that ends 5.4e-5 beyond `search_tol_dk` after its 16 iterations (240 core, loading 17, state 2), so the test now checks that the diagnostics are truthful (`search_converged` False exactly where the final residual exceeds the tolerance, `n_solve_unconverged` consistent) and records that case as expected, with no change to the tolerance, the iteration cap or the variant (F-0385). Tagged `2.0.0-dev.2` (annotated, local).
- **The exception for tests.** As SPEC-COMP-M4.5-HOTWORTH 7.1, the step's tests change only as listed here. B-2.3: `tests/test_bwr_toy.py` (TB) must pass unchanged. Within my reading, TB's cell assertions (`n_groups < n_cells`, the octant check by `cell_group[cell]`, the group-mean formula) hold with section 4's values, given `cell_group = −1` on unbladed cells; the Test Engineer confirms at commit A. If TB fails, that is a finding to the Team Lead, not a TB change.
- Identifier `bwr-toy-2.0.0-dev.2+data.<h>`, with the data hash unchanged.

**The final 2.0.0 (M4.12b).**
- **Commit A:** `MODEL_VERSION` `2.0.0`, nothing else.
- **Commit B (T2):** regenerate `_2.0.0`, bit-identical in every array to `_2.0.0-dev.2` (the check of SPEC-COMP-M4.12-FINAL 3); update the metadata pin test (F-0311 item 2).
- **The local tag `2.0.0` moves** to T2 (annotated; the message cites decisions #17, #18, #19 and #20). `release/team-branch.md` records the old tag's commit `c477d3b` and why the tag moved.
- **The released identifier stays `2.0.0`** (decision #18, "fix it in 2.0.0"; the Team Lead's ruling, D-0034 notes 3).
- **Validity rule after T2:** only `toybwr/tests/`, `tests/`, `benchmarks/analyze.py` and docs may change after T2 (D-0034 T-M4.12b-14). It replaces the `c477d3b` rule of SPEC-TECH-001 11.2 and SPEC-COMP-M4.9-INTEG 7.2 item 1 for the new tag.

## 8. Decision #17 under decision #18 (D-0035 item 3; decision #20)

The 2.x rule of SPEC-TECH-001 6.4 V-13 and 6.6.1 keeps its form and changes its set. On 2.x, from `2.0.0-dev.2`, the 764 maps with their own bounds are {330, 331, 332, 333, 340}. Each is held to its measured flat and warm value. Sets 334, 335 and 339 return to 1e-4. Every other map, on every core, stays at 1e-4; |Δk| ≤ 1e-6 everywhere. The 1.x rule (6.6.1 rule 6) is unchanged. `2.0.0-dev.1`'s eight-map record is history.

Measured on the prototype (NOTE-T-M4.13-4 2):

| Set | Flat (V-13 (b)) | Warm, largest |
|---|---|---|
| 330 | 1.1041e-4 | 1.0991e-4 |
| 331 | 1.2543e-4 | 1.2594e-4 |
| 332 | 9.8649e-5 (within 1e-4) | 1.0061e-4 |
| 333 | 1.1012e-4 | 1.2693e-4 |
| 340 | 1.0978e-4 | 1.3416e-4 |

Worst warm 1.3416e-4 (set 340); worst flat 1.2543e-4 (set 331), as row 20 records. Where a start type measured within 1e-4 (set 332 flat), its bound is 1e-4. **CALC-006 v5 on the tag `2.0.0-dev.2` is the record**, at five significant figures, with the DRs; the bounds are its values compared at half a unit of the last digit (6.6.1 rule 2). If CALC-006 v5 differs from this table in the set or in any value, that is a finding to the Team Lead before commit B is tagged, because Pete accepted these values (decision #20). The fast V-13 sets per core are those CALC-006 v5 records (NOTE-T-M4.13-4 gives the prototype's).

## 9. Reports (item 5)

- **CALC-015**, `2.0.0-dev.1` against `2.0.0-dev.2`, with the item list of CALC-009 (SPEC-COMP-M4.5-HOTWORTH 5 and 6): change and versions (decisions #18 to #20); the reference-loading table; regression and 300 random loadings (`default_rng(3240)`, `3560`, `3764`); rank agreement; core maps of the 240 reference loading, with the rod fractions and the unrodded nodes marked; "no solver change" in one line; the comparability statement; solves and iterations per call site. Added for this step: which limits bind on each core (SDM not binding); the F-0312 four numbers; the 5-seed search per core, for information (D-0035 T-M4.13-8). It cites CALC-016 as the prototype record and does not repeat it.
- **CALC-014 v2**, v0 against the new 2.0.0, with the item list of CALC-014 v1 (SPEC-COMP-M4.12-FINAL 5). Item 1 adds decisions #18 to #20. Item 8's step table has **two** steps: the hot worth (CALC-009) and the control cells (CALC-015). Item 9 quotes CALC-012 v5. Attached: CALC-009 and CALC-015.

## 10. What runs again (item 6)

Product paths change, so the 2.0.0 results that depend on them run again on T2:
- **Integration** (SPEC-COMP-M4.9-INTEG): I-1 to I-4 and I-6 to I-7. I-1 (the shim) and I-4 (real CPGA calls) must pass unchanged with the new cell counts; I-4's values are recorded as information.
- **WT-g** on T2.
- **The pre-check, WT-h (judged, B_h = 1.10) and WT-h2** (CALC-004 v4), with c / (1 + work change) per row from CALC-015's counts.
- **CALC-006 v5** (V-13, decision #17's map set, section 8) and **CALC-012 v5** (batch effect; the manual's 12.2 and B-1.9's numbers).
- **CALC-008** (the class check of 7.5) **does not apply**: it judges a solver change, and no solve method changes here.

## 11. What the build must show (done when)

1. `git diff --name-only 25ca531 <commit B>` lists `toybwr/model.py` and `toybwr/version.py` (commit A) and the test and baseline files of section 7 (commit B), and nothing else. No data file.
2. The cell map equals decision #18's on all three cores (section 3), checked by a test independent of the model's code.
3. Unrodded nodes have rod fraction 0 for every x, in both modes; the cold rodded map leaves them unrodded; the stuck candidates are bladed (unit tests on the four places of section 4).
4. At B, both suites pass, the lock passes against `_2.0.0-dev.2` through both readers, and TB passes unchanged.
5. CALC-006 v5's set and values agree with section 8, or a finding is raised.
6. CALC-015 and CALC-014 v2 are run end to end.

## 12. Riskiest assumption

That the only numbers that move are those of the rod pattern, the cold rodded map and the stuck-rod choice, and that no discrete choice (the rod-search stopping point, the stuck cell) sits so near a tie that one machine's rounding flips it. The test is the lock at B, run twice in separate processes, and CALC-015's counts of loadings that change feasibility.

## 13. For the Writer

- Describe the control cells as section 3 does: blades centred on the core centre; the centre cell has 1 assembly in the quarter core (4 in the full core), cells on a symmetry plane 2, interior cells 4; edge cells without four assemblies have no blade, and their assemblies are never rodded. Figure 1 marks bladed cells and never-rodded assemblies distinctly.
- SDM: computed as before; on 2.0.0 it decides no loading's feasibility on any core (every loading that violates it also violates bundle power), and why (section 6). Do not write that no loading violates SDM: a few random loadings do (section 6).
- Decision #17's table: five maps (section 8, values from CALC-006 v5), in the form of SPEC-TECH-001 12.1.2.
- Every number from CALC-014 v2, CALC-015, CALC-012 v5 and CALC-006 v5. No internal decision ids in public text.

## 14. Proposed glossary entries

- **Bladed cell; unrodded node; stuck rod (symmetric set):** as section 1.
