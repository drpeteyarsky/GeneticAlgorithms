---
id: NOTE-T-M4.13-3
type: build-note
author_role: engineer
milestone: M4.13
version: 1
status: in-review
owner: team
inputs: [D-0034 (T-M4.13-3), "log/decisions.md row 18", build/prototypes/cells/liaison-cells.py, CALC-014 v1.1 (Step 12), findings/F-0312.md, log/external/cpga-interface-usage.md (EXT-CPGA-001), commit 25ca531]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, liaison]
---

# Impact note T-M4.13-3: the corrected control cells (decision #18), prototype

## Summary

- The prototype gives the decision #18 counts on all three cores: 240 has 17 bladed cells and 11 unrodded nodes; 560 has 39/11; 764 has 52/14.
- **Escalation trigger 1 fires.** The SDM limit stops binding.
  - On the reference loading of every core, the SDM goes from violated to met: 240 from −0.0083 to +0.0141 Δk; 560 from −0.0025 to +0.0212; 764 from −0.0011 to +0.0234. The bundle power limit still binds on all three.
  - In the F-0312 random sample, the share of loadings that violate the SDM limit falls from 37% / 30% / 31% to **0%** on all three cores.
  - The 560 core's best search pattern is now **77 EFPD short** of the target (10.2 before).
- **Escalation trigger 3: for the Architect to judge.** No result key changes shape or dtype, `rod_x` included. But `cell` and `n_cells`, both listed in EXT-CPGA-001 (through `reference_ga`), change value: `n_cells` goes from 17 to 22 on the 240 core. The reference GA's region crossover draws from these cells.
- The rod search converges on every regression loading with the shipped controls. The exception is one state under the non-shipped sequence-mode variant.
- I raised **F-0377** to carry the escalation.

All numbers come from `build/calcs/CALC-016-cells-prototype-impact.ipynb` v1. I reran it from a clean start before handover, and its deterministic outputs were identical in both runs.

## What I built

The prototype export is `build/prototypes/cells/export/`: a `git archive` of `25ca531` (`toybwr`, `ssga`, `tests`, `benchmarks`, `requirements.txt`) with one file changed, `toybwr/model.py`. The diff is `build/prototypes/cells/cells-prototype.patch` (SHA-256 `59175e04…c487`). The notebook checks that no other file differs. No data file changed, and nothing was written to the repository.

Changes in `toybwr/model.py`:

1. **Cells** (near line 386). Block = `(node + 1) // 2` in each direction. New attributes:
   - `cell_assemblies`: full-core assemblies per cell. The multiplicity is 4 for the centre cell, 2 for a cell on one symmetry plane and 1 otherwise.
   - `cell_bladed`: `cell_assemblies == 4`.
   - `node_bladed`: `cell_bladed` per node.

   Rod groups (a cell and its diagonal mirror) are formed from bladed cells only. An assertion checks that the blade set has octant symmetry.
2. **Hot rodding** (`rod_fraction`, near line 610). The node fractions are multiplied by `node_bladed`, so unbladed nodes are never rodded.
3. **Cold SDM** (near line 876). The cold rodded map subtracts the rod worth on bladed nodes only. The stuck-rod score is `-inf` for unbladed cells.

The new rule's cell sizes in the quarter core, as quarter-node count: number of cells:

| core | sizes |
|---|---|
| 240 | 1: 3, 2: 8, 3: 3, 4: 8 |
| 560 | 1: 2, 2: 14, 3: 2, 4: 26 |
| 764 | 1: 9, 2: 14, 3: 2, 4: 37 |

## 1. Cell counts, old against new

| core | cells | bladed cells | rod groups | unrodded nodes |
|---|---|---|---|---|
| 240 | 17 → 22 | 17 → 17 | 10 → 10 | 0 → 11 |
| 560 | 39 → 44 | 39 → 39 | 22 → 22 | 0 → 11 |
| 764 | 52 → 62 | 52 → 52 | 29 → 29 | 0 → 14 |

These match decision #18 and `liaison-cells.py` (17/11, 39/11, 52/14). The 240 map is in CALC-016, Results 1.

## 2. The reference loading, old → new

| output | 240 | 560 | 764 |
|---|---|---|---|
| L_efpd | 728.11 → 717.42 | 880.44 → 880.44 | 880.44 → 880.44 |
| shortfall | 0 → 0 | 0 → 0 | 0 → 0 |
| rpf_max | 2.469 → 2.536 | 2.798 → 2.616 | 3.398 → 3.047 |
| pbpr | 1.262 → 1.296 | 1.430 → 1.337 | 1.737 → 1.557 |
| sdm (Δk) | −0.0083 → **+0.0141** | −0.0025 → **+0.0212** | −0.0011 → **+0.0234** |
| k_stuck | 0.99884 → 0.97534 | 0.99796 → 0.97358 | 0.99724 → 0.97232 |
| R | 0.00950 → 0.01058 | 0.00453 → 0.00527 | 0.00385 → 0.00432 |
| violations (bundle power, SDM) | (0.262, 1.834) → (0.296, 0) | (0.430, 1.249) → (0.337, 0) | (0.737, 1.109) → (0.557, 0) |
| cv | 2.095 → 0.296 | 1.679 → 0.337 | 1.845 → 0.557 |
| cost (M$), n_fresh, n_lim | 28.80, 24, 8 (same) | 67.20, 56, 8 (same) | 91.20, 76, 8 (same) |
| rod_x, BOC → last state | 0.338…0.089 → 0.464…0.175 | 0.496…0.408 → 0.588…0.485 | 0.531…0.450 → 0.616…0.558 |
| keff at BOC / last state | 1.0622 / 1.0122 → 1.0622 / 1.0096 | 1.0754 / 1.0573 → 1.0754 / 1.0574 | 1.0789 / 1.0650 → 1.0789 / 1.0650 |

`rod_x` is larger at every state on all three cores: fewer nodes carry rods, so the search inserts further. The 8-state values are in CALC-016, Results 2.

**Limits that bind (trigger 1).**
- Old: on all three cores, both the bundle power limit and the SDM limit are violated.
- New: only the bundle power limit is violated. The SDM limit is met with a margin of 0.004 Δk (240), 0.011 (560) and 0.013 (764).
- The reference loading stays infeasible on all three cores.
- On 240, PBPR rises (1.262 → 1.296) and the cycle is 10.7 EFPD shorter. On 560 and 764, PBPR falls.

**Why the SDM moves.** The old model stuck cell 0: quarter nodes (0..1, 0..1), a 4 × 4 block of 16 assemblies at the core centre under quarter symmetry. That cell no longer exists. The new worst stuck cell is the interior cell at quarter nodes (1..2, 1..2), whose four symmetric blades also cover 16 assemblies. But the centre row and column around it are now rodded by the centre and plane cells. CALC-016 Results 2b solves the cold core with each bladed cell stuck in turn. The model's choice is the worst case on every core: no other cell gives a higher k_stuck. So **the SDM gain is not an artefact of the stuck-rod score.** Sticking only the centre blade would give a still larger SDM (+0.034 to +0.041 Δk).

## 3. The F-0312 numbers, new (old)

The method is CALC-014 v1.1 Step 12, unchanged. The old export repeats CALC-014's 2.0.0 values exactly, at that notebook's rounding.

| quantity | 240 | 560 | 764 |
|---|---|---|---|
| Random: median cycle length (EFPD) | 527 (528) | 642 (641) | 713 (715) |
| Random: median RPF | 2.47 (2.52) | 4.44 (4.48) | 5.62 (5.71) |
| Random: median SDM (Δk) | 0.0406 (0.0172) | 0.0497 (0.0230) | 0.0497 (0.0201) |
| Random: share violating a limit | 92% (93%) | 100% (100%) | 100% (100%) |
| Random: share violating bundle power | 92% (93%) | 100% (100%) | 100% (100%) |
| Random: share violating SDM | **0% (37%)** | **0% (30%)** | **0% (31%)** |
| Search: best L_efpd (shortfall) | 620 (621), 0 (0) | **543 (610), 77.0 (10.2)** | 622 (616), 0 (4.2) |
| Search: fresh, cost M$ | 26, 31.40 (26, 31.40) | 52, 62.00 (58, 69.60) | 77, 93.10 (73, 87.70) |
| Search: PBPR, RPF | 0.995, 1.95 (0.987, 1.93) | 1.000, 1.96 (0.998, 1.95) | 1.046, 2.05 (1.086, 2.13) |
| Search: SDM (Δk), cv | 0.0281, 0 (0.0122, 0) | 0.0674, 0 (0.0427, 0) | 0.0600, 0.046 (0.0542, 0.086) |
| Cost per pattern, first call (ms) | 2.1 (2.0) | 12.9 (13.7) | 33.7 (32.3) |

What changes in substance:
- **The SDM limit no longer constrains random loadings on any core.** Before, about a third of random loadings violated it. Bundle power is now the only limit that random loadings violate.
- **240:** the best search pattern is still feasible and meets the target, now with 0 EFPD of margin (620.0).
- **560:** the one search still finds a feasible pattern, but it is 77 EFPD short (10.2 before), with 6 fewer fresh assemblies.
  - This is one GA run with one seed. With the SDM no longer active, the search's (shortfall, cost, cv) ranking took a different path.
  - I have not established whether this is a property of the model or of this one run. A second seed would show it. That would be a new run, and I did not make it.
- **764:** the best pattern is closer to feasible: cv 0.046 (0.086), 4.6% over the bundle power limit (8.6% before), and it now meets the target.
- **Cost per pattern:** unchanged within the spread of one call (about 20%, CALC-014).

## 4. Rod search on the regression loadings

| core | controls | states not converged | solves at cap | largest rod_x |
|---|---|---|---|---|
| 240 | shipped | 0 → 0 of 168 | 0 → 0 | 0.437 → 0.537 |
| 240 | sequence mode | **0 → 1** of 168 | 0 → 0 | 3.250 → 4.635 |
| 240 | rank by power | 0 → 0 | 0 → 0 | 0.452 → 0.553 |
| 240 | rank by k-inf | 0 → 0 | 0 → 0 | 0.201 → 0.218 |
| 240 | no predictor-corrector | 0 → 0 | 0 → 0 | 0.437 → 0.537 |
| 560 | shipped | 0 → 0 of 88 | 0 → 0 | 0.877 → 0.894 |
| 764 | shipped | 0 → 0 of 88 | 0 → 0 | 0.878 → 0.908 |

- With the shipped controls, every rod search converges, and no solve stops at its cap. The same holds over the 300-loading random samples of all three cores.
- In sequence mode, a lock variant that is not shipped, one 240 state misses `search_tol_dk`. In sequence mode `rod_x` can reach `n_groups` (10). The largest value rises to 4.6, so one loading uses nearly half the groups. I did not investigate the state further. The lock records `search_converged`, so this will show at T-M4.13-4 or in the new baseline.

## 5. Public outputs and EXT-CPGA-001 (trigger 3)

- **Result keys.** Every result key keeps its shape and dtype on all three cores (CALC-016 asserts it). `rod_x` stays (P, S+1) float. In the shipped ceiling mode its range stays [0, 1.4]. Only its values change.
- **EXT-CPGA-001 attributes.** I compared all 15 ToyBWR attributes that EXT-CPGA-001 lists. 13 are unchanged. **`cell` changes value** (its shape stays (60,)). **`n_cells` changes from 17 to 22** (560: 39 → 44; 764: 52 → 62).
  - The reference GA uses both. `Layout.cells = m.cell`, and `crossover` draws `rng.integers(m.n_cells)` for its region crossover on "one randomly chosen 2 x 2 control cell".
  - So the reference GA's and the CPGA's results move through the cells as well as the model. Some regions are now 1, 2 or 3 quarter nodes, and some have no blade.
  - Whether this counts as "something EXT-CPGA-001 lists changes" is the Architect's call. I flag it as a likely trigger 3.
- **New attributes** (additive): `cell_assemblies`, `cell_bladed`, `node_bladed`.
- **Not changed by me, but affected.**
  - `toybwr/tests/test_physics.py` (near line 839) rebuilds the V-13 cold maps with the old rule: rod worth on every node, any cell stuck. On the prototype it no longer reproduces the model's cold maps. The Test Engineer needs this for T-M4.13-4.
  - `docs/bwr-toy/manual/make_figures.py` shades Figure 1 by `m.cell`. It shows no blade/no-blade distinction.

## 6. Choices the CELLS spec must settle

The prototype made these choices. The spec should state each one.

1. **Unbladed nodes in the hot search.** Never rodded. Their rod fraction is 0 whatever `x` is. They count in no rod group and in no group key: the group means use bladed cells only.
2. **Rod groups.** A bladed cell and its diagonal mirror. Unbladed cells are in no group. `n_groups` happens to stay 10 / 22 / 29.
3. **The cold map.** The cold rodded map subtracts `rod_worth_dk_inf` on bladed nodes only. Unbladed nodes stay at their unrodded cold k-inf.
4. **The stuck rod.**
   - Only a bladed cell can be stuck.
   - The score is unchanged: the quarter-core sum of cold k-inf × importance over the cell's nodes, top two cells solved.
   - Under quarter symmetry, sticking a cell sticks 1 (centre), 2 (plane) or 4 (interior) full-core blades.
   - The prototype's pick is the worst case on all three reference loadings (Results 2b).
   - The spec should say whether "the stuck rod" means this worst symmetric set, which is the present behaviour, or a single blade. A single blade would raise the SDM further.
5. **`cell` and `n_cells`.** In the prototype these include the unbladed cells: 22 cells on the 240 core, every node in one cell. The spec should say whether `cell` keeps this meaning, and should name `cell_bladed` (or another name) as the public way to tell bladed from unbladed cells.
6. **`geometry.control_cell`.** The rule `(node + 1) // 2` assumes a value of 2, which all three data files have. The spec should say whether other values are allowed and what they mean.

## Finding

**F-0377** (`findings/F-0377.md`) carries the trigger 1 escalation and the trigger 3 flag to the Team Lead. I proposed no data retuning.

## Files

| Path | What |
|---|---|
| `build/prototypes/cells/export/` | Prototype export: `25ca531` with the patched `toybwr/model.py` |
| `build/prototypes/cells/cells-prototype.patch` | The diff, `toybwr/model.py` only |
| `build/calcs/CALC-016-cells-prototype-impact.ipynb` | Every number in this note |
| `findings/F-0377.md` | The escalation |
