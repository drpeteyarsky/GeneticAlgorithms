---
id: NOTE-T-M4.13-4
type: test-results
author_role: test-engineer
milestone: M4.13
version: 1
status: in-review
owner: team
inputs: [D-0034 (T-M4.13-4), "log/decisions.md row 18 (decision #18, Pete's cell description)", build/prototypes/cells/liaison-cells.py, build/calcs/CALC-006-diffusion-verification.ipynb, build/calcs/CALC-012-batch-dependence.ipynb, "repo head 25ca531 (git archive exports)", "toybwr/tests/test_physics.py V13_MAP_RECORD (via the export)"]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, planner]
---

# T-M4.13-4: independent cell map, V-13 at the corrected cells, batch-effect quick read

**Summary.**
- My independent cell map agrees with `liaison-cells.py` and with decision #18 on all three cores.
- On the corrected cells, the slow 764 map set changes from 8 maps to 5, and every flat and warm value changes. **Escalation trigger 2 fires.** I recorded this as F-0378.
- On the batch-effect quick read, the 764 core comes down sharply, and the 560 core still exceeds only on power shape.

I built everything from Pete's description in decision #18, not from the Engineer's prototype. Every run used `git archive` exports of `25ca531` in my scratchpad. I made no repo writes.

## 1. Independent control-cell map

**Method.**
- I mirror each quarter mask to the full core.
- Blades sit at the corners (2a, 2b), so each cell is centred on the core centre.
- A cell is bladed only when all 4 of its assemblies are fuel.
- Each quarter node belongs to the cell a = (i+1)//2 in each direction.

**Checks.** All of the following pass on all three cores:
- The centre cell has 1 quarter node.
- The symmetry-plane cells have 2 quarter nodes.
- The interior cells have 4 quarter nodes.
- The map is octant symmetric.
- Every node of a cell has the same bladed flag.

| Core | Quarter nodes | Bladed cells | Unrodded nodes | Decision #18 | liaison-cells.py |
|---|---|---|---|---|---|
| 240 | 60 | 17 | 11 | 17 / 11 | 17 / 11, same map |
| 560 | 140 | 39 | 11 | 39 / 11 | 39 / 11, same map |
| 764 | 191 | 52 | 14 | 52 / 14 | 52 / 14, same map |

"Same map" means that the node-by-node partition and the bladed flags are identical.

## 2. V-13 at the corrected cells (escalation trigger 2)

**What I ran.**
- I patched `toybwr/model.py` with my own cell map. Unbladed nodes are never rodded, either hot or cold. Rod groups are formed over bladed cells only.
- I ran a scratch copy of CALC-006. Its set and value asserts print instead of stopping, so I could see every result.

The 764 reference loading gives L 880.43 EFPD, SDM 0.02336 and PBPR 1.557.

**764 maps above 1e-4.**

| Set | Record flat | Record warm | Prototype flat (b) | Prototype warm max |
|---|---|---|---|---|
| 330 | 1.4665e-4 | 2.2234e-4 | 1.1041e-4 | 1.0991e-4 |
| 331 | 4.8611e-5 | 1.2376e-4 | **1.2543e-4** | **1.2594e-4** |
| 332 | 1.5745e-4 | 1.5823e-4 | 9.8649e-5 | 1.0061e-4 |
| 333 | 1.9026e-4 | 1.9158e-4 | 1.1012e-4 | 1.2693e-4 |
| 334 | 1.4542e-4 | 1.4627e-4 | below 1e-4 (dropped) | |
| 335 | 1.0353e-4 | 1.0477e-4 | below 1e-4 (dropped) | |
| 339 | 7.4047e-5 | 1.2336e-4 | below 1e-4 (dropped) | |
| 340 | 1.1289e-4 | 1.1717e-4 | 1.0978e-4 | **1.3416e-4** |

**What changes.**
- **The set changes.** It goes from {330–335, 339, 340} to {330, 331, 332, 333, 340}, so 334, 335 and 339 drop out.
- **Every value changes.** Most of them get smaller.
- **Three values exceed their recorded bound.** These are 331 flat, 331 warm and 340 warm. CALC-006's checks fail on them against the current record.
- **The other cores are clean.** No other core and no other map misses: 240 and 560 have no map above 1e-4. Outside the per-map bounds, V-13 (a) passes on all cores, and V-14 (a) passes on all cores.

**Also changed.** The fast V-13 set (F-0304, `V13_FAST_SET`) changes on all three cores. The old fast sets were:
- 240: [310, 330, 350, 300, 334]
- 560: [310, 330, 350, 300, 333, 316]
- 764: [310, 330, 350, 300, 333, 313, 331, 332, 334, 335, 339, 340]

At the corrected cells, the fast sets become:
- 240: [310, 330, 350, 300, 334, 311]
- 560: [310, 330, 350, 300, 331]
- 764: [310, 330, 350, 300, 331, 311, 332, 333, 334, 335, 339, 340]

The cold DRs change by up to 0.099 against the stored v0 DRs. This is expected, because cold stuck-rod maps now leave the unbladed nodes unrodded.

**Consequences.**
- `V13_MAP_RECORD` and `V13_FAST_SET` must be re-recorded under the new cells.
- Decision #17's map list and the manual's Table 12-1 change.

## 3. Batch effect: quick read

**Method.**
- I used the stored batch set, with 10 batches × 3 orders per core.
- I took the largest |in-batch − alone| per key.
- I used my own short script rather than the notebook. On base `25ca531` it reproduces CALC-012 v4.1 Part C to the printed digits.

| Core | Key (B-8.2 limit) | Base (= CALC-012 Part C) | Prototype |
|---|---|---|---|
| 560 | rpf_states / rpf_max (1e-4) | 5.7e-4 / 1.1e-4, exceeds | 1.9e-4 / 1.2e-4, exceeds |
| 560 | E_states / E_target (1e-3) | 8.3e-4 / 7.1e-4 | 4.2e-4 / 2.5e-4 |
| 560 | L_efpd (0.1) | 6.5e-3 | 2.6e-3 |
| 764 | rpf_states / rpf_max (1e-4) | 2.7e-3 / 7.4e-4, exceeds | 1.2e-3 / 1.6e-4, exceeds |
| 764 | pbpr / violations / cv (1e-4) | 3.8e-4, exceeds | **8.4e-5, within** |
| 764 | E_states (1e-3) | 3.6e-3, exceeds | 1.3e-3, exceeds |
| 764 | E_target (1e-3) | 1.4e-3, exceeds | **8.2e-4, within** |
| 764 | k-eff / L_efpd | 1.8e-6 / 5.2e-3 | 1.8e-6 / 3.6e-3 |

**Results.**
- **240:** every key is within its limit on both base and prototype. The values are of the order of 1e-5 or smaller.
- **764 keys over their limits:** these drop from 6 (rpf_states, rpf_max, pbpr, violations, cv, E_states, E_target) to 3 (rpf_states, rpf_max, E_states).
- **560 keys over their limits:** the same two keys as before, with smaller values.
- **Option C wording:** the list of keys over their limits and the numbers in the manual (12.2) will change. CALC-012 v5 will set the final values.

I did not compute rank flips in this quick read.

## Scratch files

All scratch files are under `/tmp/claude-0/-home-user/4f352537-14f4-51d6-b396-e27e43b22c3a/scratchpad/m413/`.

| Path | Contents |
|---|---|
| `tools/te_cellmap.py`, `tools/check_cells.py` | Cell map and checks |
| `proto/` | Patched export |
| `nb/CALC-006-proto.ipynb` | V-13 run |
| `tools/batch_quick.py`, `logs/04-batch-*.json` | Batch quick read |
| `logs/` | All other run logs |
