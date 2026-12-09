---
id: CALC-M3.5-LOADING-GENE
type: calc-notebook
author_role: engineer
milestone: M3.5
version: 1
status: draft
owner: team
inputs: [PLAN-MS-001 v5, DECISIONS no. 8 and no. 13, SPEC-TECH-001 v4 (Sections 1, 3.2, 3.10, 9), SPEC-REV3-DELTA v4 (Sections 3.3 to 3.8), F-0050, F-0054, NOTE-TOYBWR-220 (toybwr 2.2.0 interface as the toybwr thread reports it), BN-M3.1, BN-M3.2b, CALC-M3.1-ND-GENE, CALC-M3.2b-WINDOW11, gatool at 3cfbf1c (M4.1c), stored runs results/cpga and results/specpga]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer]
---
# Calculation notebook: the assembly loading gene and the pinned old gene on toybwr 2.1.0 (M3.5)

Format: Markdown with fenced code blocks (Jupyter is not installed; house standard B0.2 item 4). Each "Code" block is a cell or the command that runs a committed script; the scripts are on branch `proto/m3.5` and are named in each cell. Run everything from the worktree root `/home/user/gatool-proto/m3.5` with `PYTHONPATH=.` and `PYTHONDONTWRITEBYTECODE=1`. Each "Output" block is what the cell wrote in my final clean rerun (`proto/m35_rerun_all.sh` at `e7f8e9b`, 2026-12-09 02:50 to 03:21 UTC), committed at `a8863f9`.

## 1. Header

| Field | Value |
|---|---|
| id | CALC-M3.5-LOADING-GENE (`build/calcs/loading_gene.md`) |
| purpose | Test the riskiest assumptions of technical v4's assembly loading gene before toybwr 2.2.0 exists: (a) it runs every combination on the default problem and under selections, with the one-type and identical-loading rules; (b) how it searches against the old gene on the default problem (facts for F-0050); (c) the old gene pinned to (`enrichment_wt_pct`, `n_gd_rods`) keeps `cpga` and `specpga` bit-identical when A and B carry a `gd2o3_wt_pct` (F-0054) |
| supports | Milestone M3.5 (PLAN-MS-001 v5, dispatch D-0004 group D); F-0050 (facts); F-0054 (build confirmation); technical v4 Section 3.2 (R5 to R10, R13 to R15), Section 3.10, Section 12 risks 4 and 6; findings F-0064, F-0065, F-0066 |
| toybwr | 2.1.0 as in the repo at the M4.1c commit `3cfbf1c` (`toybwr/` identical to 119ea0c, technical [B5]); not changed (`git status` clean) |
| code | Worktree `/home/user/gatool-proto/m3.5`, local branch `proto/m3.5` from `3cfbf1c` (not pushed). Product code and scripts at `e7f8e9b`; outputs at `a8863f9`. Unmodified gatool for comparison: detached worktree `/home/user/gatool-proto/m3.5-head` at `3cfbf1c` |
| author | Engineer (dispatch D-0004) |
| version | 1 |
| change note | First version. Every value in Cell 2 is **provisional**: toybwr 2.2.0's stored loadings replace them. |

## 2. Purpose

Pete's decision #13 replaces the CP fresh gene by an **assembly loading gene**: two numbers per fresh location, the assembly's U-235 and Gd2O3 loading in kg per metre of active height, with bounds over every fuel type of the data file (the **library-wide scale**), snapped to the fresh type of the problem with the closest loadings. The `cpga` and `specpga` presets keep the **old gene**, revision 2's (enrichment in wt% U-235, number of Gd rods). toybwr 2.2.0 will store the loadings; it has no code yet. Technical v4 R15 lets the tool take loadings from its own `[fuel.<type>]` table on toybwr 2.1.0, so this prototype can run now. It asks:

1. What are the provisional loadings of every type of the 240 data file from the accepted 2.2.0 basis, and do they match the values the toybwr thread gives (A about 1.98 and 0.25 kg/m; ranges about 1.70 to 2.32 and 0 to 0.61 kg/m)?
2. (a) Does the loading gene run the 12 valid combinations short on the default problem and under selections S1 and S2, with every fresh location of a fresh type of the problem? Do a one-type problem and an identical-loading pair behave as technical v4 says?
3. (b) On the 240 default problem, `cp` and `cp+spe` at the defaults, seeds 0 to 4: how do F_ref, EFPD, cost, PBPR and SDM of the loading gene compare with the old gene, and how often does a never-silent fresh step change the type?
4. (c) Does the old gene give `cpga` and `specpga` seed 0 bit-identical to the stored runs on a copy of the 240 data file in which A and B carry a `gd2o3_wt_pct`?

Terms used below:
- **Assembly loading:** mass of U-235, or of Gd2O3, in one assembly per metre of active height (kg/m). Keys `u235_kg_per_m`, `gd2o3_kg_per_m` (toybwr 2.2.0's names, as reported).
- **Loading gene, old gene:** `cp.fresh_gene = "loading"` (the default in this prototype, F-0050 option 1) and `"enrichment_gd"` (set by the `cpga` and `specpga` presets).
- **Default problem:** the data file's own fresh types, A and B (`ToyBWR(path)`). **Selection:** `fuel.fresh_types = [...]`, built as `ToyBWR(path, fresh_types=[...])`. **S1** = the 20 Gd types of 4.5 to 4.9 wt% (`E45G2` to `E49G8`); **S2** = the 12 Gd types of 4.2 to 4.4 wt% (as in M3.2 and M3.2b).
- **Snap:** the decoder gives a fresh location the fresh type of the problem nearest to its two gene values in the scaled space ((x − lo) / (hi − lo) per value), ties to the cheaper type, then the earlier in data-file order (decision #8). **Never-silent fresh step:** the mutation that moves a fresh location to the nearest other fresh type of the problem whose two values differ.
- **Pickable type:** a fresh type the snap can load. Two types with exactly the same two gene values form a group in which only one is pickable (W6). **One-pickable problem:** one fresh type, or all fresh types with the same values (R9).
- **Short configuration:** population 10, 3 generations, 2 cycles, SPE debut at generation 2 (spec S§8.3).
- **Reported design:** the design a run reports (for SS combinations the best by appeal, else the fittest). **F_ref:** the reference figure of merit (spec Section 5.2), the same scale as the stored runs.
- **Bit-identical:** equal with `==` for every compared number of the run file (no tolerance).

## 3. Inputs and sources

| Name | Value | Units | Source | Why chosen |
|---|---|---|---|---|
| Active height H | 3.81 | m | toybwr 2.2.0 `loading_basis.active_height_m` (NOTE-TOYBWR-220; technical [B7] (b)) | The accepted 2.2.0 basis |
| Fuel rods per assembly N | 92 | — | 2.2.0 `loading_basis.n_fuel_rods` | Same |
| Uranium per assembly m_U | 180 | kg | 240 data file `cycle.assembly_mass_tHM` = 0.18 t (2.2.0 reuses it) | Same |
| A, B `gd2o3_wt_pct` | 5.0 (8 rods), 3.75 (5 rods) | wt% | NOTE-TOYBWR-220 ("A and B now state ..."); null in the 2.1.0 file | Final values from the toybwr thread, preferred over the task's "as recommended" |
| Library types | `enrichment_wt_pct`, `n_gd_rods`, `gd2o3_wt_pct`, `cost_Musd` of the 42 types | wt%, —, wt%, M$ | `toybwr/data/bwr_toy_data.json` (2.1.0) | The 240 data file |
| Atomic masses | U-235 235.0439, U-238 238.0508, O 15.999 | g/mol | standard values; chosen because they reproduce the toybwr thread's three example loadings to 6 decimals (Cell 2) | The basis does not state the oxide convention (see Section 4) |
| Example loadings | A 1.984252 / 0.245299; B 1.700787 / 0.11349; E45G4 2.125984 / 0.291294 | kg/m | NOTE-TOYBWR-220 | Check values |
| Library ranges | U-235 1.70 to 2.32; Gd2O3 0 to 0.61 | kg/m | NOTE-TOYBWR-220, technical [B7] (d) | Check values |
| Stored runs | `results/cpga`, `results/specpga`, seeds 0 to 4 | — | repo, toybwr 2.0.0 identifier `bwr-toy-2.0.0+data.4b40e548443b` | The verified baseline (F-0054) |
| GA settings | defaults (75 × 75, 8 cycles); short configuration for (a) | — | `gatool/settings.py` DEFAULTS; S§8.3 | As the milestone asks |
| Seeds | (a) 0 (matrix), 0 and 1 (special cases); (b) 0 to 4; (c) 0 | — | dispatch D-0004 | As the milestone asks |

No benchmark of `research/benchmarks.md` applies (I did not open it; it is not among my inputs). No literature reference is used.

## 4. Assumptions and limitations

1. **Provisional loadings.** The formula of Cell 2 is my reading of the 2.2.0 basis. It reproduces the toybwr thread's three example values exactly, so I take it to be toybwr's, but toybwr's code is not landed. Every result of (a) and (b) uses these values and will move slightly when 2.2.0's stored numbers replace them; the gene's behaviour (A's share of the gene space, Cell 5b) depends only on the A, B positions relative to the library range, which a change in the 6th decimal does not move.
2. **The Gd2O3 convention.** I take `gd2o3_wt_pct` as the Gd2O3 weight share of a gadolinia rod's oxide (UO2 plus Gd2O3), each rod holding m_U / N of uranium, and the UO2 mass from the uranium mass with an enrichment-dependent uranium atomic mass (U-234 neglected). Simpler conventions (Gd2O3 as a share of the uranium mass, or a fixed atomic mass 238.03) miss the examples in the 5th decimal.
3. **toybwr 2.1.0, not 2.2.0.** No extrapolation of cycle length, and 2.1.0's identifiers. The (c) check runs on 2.1.0 with a local copy of the data file; M4.2b repeats it on 2.2.0 (technical test 10, 9b).
4. **Five seeds** for (b). The seed-to-seed scatter of F_ref is 0.3 to 1.0 (Cell 5), as large as the differences; Cell 5 gives a paired t statistic, not a significance claim.
5. **The prototype is the smallest form of technical v4 Section 3.2.** Not built: E13 to E16 as separate codes (a failed selection is one E8), E6 for a `[fuel.<type>]` row of a type not in the data file, the run-file `fresh` genome record of R12, `check`'s printed fuel table, the `fuel.*` keys in summaries. None of them is under test here.
6. **Mutation counts** come from `proto/m35_instrument.py`, which wraps `CPGenome.mutate`, `CPGenome.init_population` and `loop.run_seed` in the run processes and writes `mutstats_seed<k>.json`. It draws no random number and calls the originals with the same arguments, so the run files are those of an uninstrumented run (the old-gene runs of Cell 5 are bit-identical to the stored runs, Cell 6b, which shows it).

## 5. Method

1. **Cell 2:** compute both loadings for the 42 types, compare with the examples and ranges, and write them as `[fuel.<type>]` rows in `proto/data/loadings_provisional.toml` (technical R5, R15: on a toybwr without `fuel_loadings`, the table gives every loading). Also write the (c) data-file copy.
2. **Prototype (product code, commit `e7f8e9b`).** Technical v4 Section 3.2 in its smallest form:
   - `gatool/fuel.py` (new, 150 lines): `build_models` (m with the selection, m0 the default problem), `fresh_types_in_file_order` (R8), `resolve_fuel` (R3 descriptors recorded; R4 cross-check; R5 loadings from `m0.fuel_loadings()` if the model has it, else the table; R6 and R7 the gene in use and E12 (a); R13 bounds: loading gene over all 42 types, old gene over the fresh types; R14 groups, W6; the `one_pickable` flag of R9).
   - `gatool/settings.py`: `cp.fresh_gene` (default `loading`), presets `cpga` and `specpga` set `enrichment_gd` (and W3 compares a preset run with its preset), `[fuel.<type>]` keys are the data file's names, `fuel.fresh_types`, E17, E4 for a one-pickable SPE first stage of `fresh` only, the W1 gene condition, the derived `fuel.*` keys left out of the configuration hash and of W3.
   - `ssga/cpga.py`: `CLayout(..., design, bounds, fresh_types, one_pickable, ref_model)`; the snap over the fresh types with the key (squared scaled distance, cost, data-file index); the never-silent step over the types whose values differ from the current type's, with the same key; a zero range taken as 1; `mutable_parts` without fresh parts when one-pickable. With every new argument left out, `CLayout` builds revision 2's table, so the module scripts and tests run unchanged.
   - `ssga/reference_ga.py`: regions from `ref_model`, fresh-type genes over the fresh types of the problem (from M3.2), and move 0 redrawn among moves 1 to 5 on a one-type problem (R9). `ssga/specpga.py`: frozen design by fresh-type index; no fresh parts and no fresh-gene debut draws when one-pickable.
   - `gatool/genomes.py`, `loop.py`, `runner.py`: pass m0 and the derived `fuel.gene` to the layouts.
3. **Cell 3, check (a):** run the 12 combinations short on the default problem, S1 and S2 with the provisional table, and check each run file (validity of every cycle, fresh types, gene bounds, write-back, window).
4. **Cell 4, special cases:** one-type problem (`["E45G4"]`) for `ref`, `cp`, `cp+spe`, `cp+ss`; an SPE schedule whose first stage opens only `fresh` there (E4 expected); the pair `["E45G2", "E45G4"]` with E45G4's loadings set equal to E45G2's (W6, one-pickable); the same pair inside the triple `["E45G2", "E45G4", "E46G4"]` (W6, two pickable). **Cell 4b:** unit checks of the reference one-type rule and of exact ties in the snap and the step.
5. **Cell 5, check (b):** four configurations × seeds 0 to 4 at the defaults on the default problem; the reported design's figures, the mutation counts and generation 0's fresh mix. **Cell 5b:** the share of uniformly drawn gene values that snap to A under each gene (Monte Carlo, 10^6 draws), which explains the generation-0 mix.
6. **Cell 6, check (c):** `cpga` and `specpga` seed 0 on the copy of the 240 file with A and B's `gd2o3_wt_pct`, and on the released file, compared field by field with the stored runs (M3.1's `compare_stored.py`, adapted) and with the unmodified gatool at `3cfbf1c`. **Cell 6b:** the old-gene runs of Cell 5 (seeds 0 to 4) against the stored runs.

Formula of Cell 2 (per assembly, per metre of active height; e = `enrichment_wt_pct`, g = `gd2o3_wt_pct`, n = `n_gd_rods`, w = e / 100):

- U-235 = m_U · w / H
- M_U = 1 / (w / 235.0439 + (1 − w) / 238.0508); M_UO2 = M_U + 2 × 15.999
- Gd2O3 = n · (m_U / N) · (M_UO2 / M_U) · g / (100 − g) / H (0 for types without Gd rods)
- Both rounded to 6 decimals, as 2.2.0 stores them.

## 6. Cells

### Cell 2: provisional loadings (all values PROVISIONAL)

The calculation itself (`proto/m35_loadings.py`, function `loadings`; the script also writes the TOML table, the text table and the (c) copy, and asserts that the copy differs from the released file only in A's and B's `gd2o3_wt_pct`):

```python
H, N_RODS = 3.81, 92                      # m, rods per assembly (2.2.0 loading_basis)
M235, M238, M_O = 235.0439, 238.0508, 15.999   # g/mol
AB_GD = {"A": 5.0, "B": 3.75}             # gd2o3_wt_pct of A and B in 2.2.0 (null in 2.1.0)

def loadings(rec, m_u, g=None):
    """(U-235 kg/m, Gd2O3 kg/m) of one fuel-type record, m_u kg of uranium per assembly;
    g overrides the record's gd2o3_wt_pct (for A and B)."""
    e, n = float(rec["enrichment_wt_pct"]), int(rec["n_gd_rods"])
    g = rec["gd2o3_wt_pct"] if g is None else g
    if n and g is None:
        raise ValueError(f"no gd2o3_wt_pct for a type with {n} Gd rods")
    w = e / 100.0
    m_u_mol = 1.0 / (w / M235 + (1.0 - w) / M238)          # uranium atomic mass at this enrichment
    uo2_per_rod = (m_u / N_RODS) * (m_u_mol + 2 * M_O) / m_u_mol
    gd = n * uo2_per_rod * g / (100.0 - g) / H if n else 0.0
    return round(m_u * w / H, 6), round(gd, 6)
```
```bash
$ python3 proto/m35_loadings.py
```
Output (`proto_out35/loadings.txt`, abridged to the checks and selected rows; the full 42-row table is in the file and in `proto/data/loadings_provisional.toml`):
```
type     enr  n_gd  gd2o3_wt   U235_kg_per_m  Gd2O3_kg_per_m  cost
A       4.20     8      5.0       1.984252        0.245299  1.3
B       3.60     5     3.75       1.700787        0.113490  1.1
E42G0   4.20     0        0       1.984252        0.000000  1.3
E42G2   4.20    12        2       1.984252        0.142674  1.3
E42G4   4.20    12        4       1.984252        0.291293  1.3
E42G8   4.20    12        8       1.984252        0.607916  1.3
E45G2   4.50    12        2       2.125984        0.142675  1.39
E45G4   4.50    12        4       2.125984        0.291294  1.39
E46G4   4.60    12        4       2.173228        0.291295  1.42
E49G8   4.90    12        8       2.314961        0.607922  1.51
range U-235 1.700787 .. 2.314961 kg/m; Gd2O3 0.000000 .. 0.607922 kg/m
check A: computed (1.984252, 0.245299), toybwr thread (1.984252, 0.245299), equal True
check B: computed (1.700787, 0.11349), toybwr thread (1.700787, 0.11349), equal True
check E45G4: computed (2.125984, 0.291294), toybwr thread (2.125984, 0.291294), equal True
types sharing a loading pair: []
```
Sanity checks: A = 1.98 and 0.245 kg/m (task: about 1.98 and 0.25); ranges 1.70 to 2.31 and 0 to 0.61 kg/m (task: about 1.70 to 2.32 and 0 to 0.61; the U-235 maximum is 180 × 0.049 / 3.81 = 2.315, so "2.32" is a rounding of it). No two types share a loading pair. Note: the Gd2O3 loading of the same Gd level differs across enrichments only in the 6th decimal (for example G4: 0.291293 to 0.291296), so library types of one enrichment are told apart by Gd2O3 and types of one Gd level by U-235 only.

The (c) copy: `proto/data/bwr_toy_data_240_gd.json` differs from `toybwr/data/bwr_toy_data.json` in two lines (`diff`: lines 35 and 49, `"gd2o3_wt_pct": null` to `5.0` and `3.75`). toybwr 2.1.0 accepts it (its E-L16 rules allow a number in [0, 20] for a type with Gd rods); its identifier is `bwr-toy-2.1.0+data.434b98e4a134.local`. I gave it to gatool as `run.data`; no table was needed.

### Cell 3: check (a), the 12 combinations short on the default problem, S1 and S2

`proto/m35_short_runs.py matrix` runs each valid combination (`settings.all_combinations`) with the short configuration, `seeds = [0]`, the provisional table as `[fuel.<type>]`, and `fuel.fresh_types` = none, S1 or S2, two runs at a time. Every `cp` combination uses the loading gene (the prototype's default). Per run file it checks, on the reported and the fittest design: **valid** (the full loading-validity checker of every cycle, `genomes.check_ref` / `check_cp`, which includes "every fresh bundle is of a fresh type of the problem"); **fresh_types** (the last cycle's fresh locations hold only fresh types of the problem, and `n_fresh_by_type` is zero for all others); for `cp` also **gene** (kind `loading`, bounds equal to the minimum and maximum over all 42 types, 42 loadings recorded) and **write_back** (the fittest genome's two values at every fresh location equal the loadings of the type loaded there); and **states** (the model's window: 7 steps on the default problem, 11 under S1 and S2).
```bash
$ python3 proto/m35_short_runs.py matrix
```
Output (`proto_out35/short_matrix.txt`, abridged: 6 of 36 lines and the result line):
```
ok   default cp            n_steps  7 checks 7 failed [] fresh(reported) {'A': 18, 'B': 4} warnings ['W1', 'W3', 'W4'] bounds [[1.700787, 2.314961], [0.0, 0.607922]]
ok   default cp+af+ss+spe  n_steps  7 checks 7 failed [] fresh(reported) {'A': 23} warnings ['W1', 'W3', 'W4'] bounds [[1.700787, 2.314961], [0.0, 0.607922]]
ok   S1      ref           n_steps 11 checks 5 failed [] fresh(reported) {'E45G4': 2, 'E45G8': 2, 'E46G4': 2, 'E46G8': 2, 'E47G2': 1, ...} warnings ['W1', 'W3', 'W4']
ok   S1      cp            n_steps 11 checks 7 failed [] fresh(reported) {'E45G2': 4, 'E45G4': 7, 'E45G6': 4, 'E45G8': 2, 'E46G6': 1, 'E47G6': 1, 'E48G4': 1} warnings ['W1', 'W3', 'W4'] bounds [[1.700787, 2.314961], [0.0, 0.607922]]
ok   S2      cp+spe        n_steps 11 checks 7 failed [] fresh(reported) {'E42G2': 6, 'E42G4': 1, 'E42G6': 1, 'E43G2': 1, ...} warnings ['W1', 'W3', 'W4'] bounds [[1.700787, 2.314961], [0.0, 0.607922]]
ok   S2      cp+af+ss+spe  n_steps 11 checks 7 failed [] fresh(reported) {'E42G2': 5, 'E42G4': 5, 'E44G2': 9, 'E44G4': 2} warnings ['W1', 'W3', 'W4'] bounds [[1.700787, 2.314961], [0.0, 0.607922]]
RESULT matrix: 36 runs, 0 with a failed check
```
All 36 runs pass every check (5 checks for the reference genome, 7 for `cp`). The loading gene's bounds are the same on the default problem, S1 and S2 (R13: a selection never changes a gene value's meaning). W3 lists the 84 `[fuel.<type>]` loading rows, because on 2.1.0 the table supplies them (on 2.2.0 they come from the data file, with no W3).

### Cell 4: one-type problem and identical loadings (R9, R14)

`proto/m35_short_runs.py special` runs the cases of Method item 4 with the short configuration, seeds 0 and 1, with the checks of Cell 3 and the mutation counters. For the identical cases, `--set`-style user rows give E45G4 the loadings of E45G2 (2.125984, 0.142675); E45G2 and E45G4 both cost 1.39 M$, so the snap picks E45G2, the earlier in data-file order.
```bash
$ python3 proto/m35_short_runs.py special
```
Output (`proto_out35/short_special.txt`, abridged to seed 0 of each case; seed 1 gives the same pattern):
```
ok   one type, ref seed 0: failed [] fresh(reported) {'E45G4': 20} fresh(fittest) {'E45G4': 20} warnings []
ok   one type, cp seed 0: ... fresh(reported) {'E45G4': 21} ... mutations {'calls': 5, 'kind_move': 5, 'loading_changed': 5} gen0 {'E45G4': 210} one_pickable True unpickable {} genes at fresh locations [(2.125984, 0.291294)]
ok   one type, cp+spe seed 0: ... fresh(reported) {'E45G4': 21} ... mutations {'calls': 3, 'kind_move': 3, 'loading_changed': 3} ... one_pickable True
ok   one type, cp+ss seed 0: ... fresh(reported) {'E45G4': 20} ... mutations {'calls': 8, 'kind_move': 8, 'loading_changed': 8} ... one_pickable True
one type, cp+spe, first stage fresh only (E4 expected): refused [['E4', "SPE schedule not usable: one pickable fresh type, so a first stage that opens only 'fresh' has nothing to change (R9)"]]
ok   identical pair E45G2 = E45G4, cp seed 0: ... fresh(reported) {'E45G2': 21} ... W6 "fresh types ['E45G4'] have the same loading gene values as E45G2 {...}: the snap always loads E45G2, so ['E45G4'] can never be picked" ... mutations {'calls': 6, 'kind_move': 6, ...} one_pickable True unpickable {'E45G4': 'E45G2'}
ok   identical pair E45G2 = E45G4, cp+spe seed 0: ... fresh(reported) {'E45G2': 21} ... W6 (as above) ... one_pickable True
ok   identical pair inside a triple E45G2, E45G4, E46G4, cp seed 0: ... fresh(reported) {'E45G2': 10, 'E46G4': 11} ... W6 (as above) ... mutations {'calls': 7, 'fresh_E45G2->E46G4': 1, 'fresh_E46G4->E45G2': 1, 'fresh_type_changed': 2, 'kind_fresh': 2, 'kind_move': 5, 'loading_changed': 7} one_pickable False unpickable {'E45G4': 'E45G2'} genes at fresh locations [(2.125984, 0.142675), (2.173228, 0.291295)]
```
Every run completes and passes the checks. One type: every fresh location holds E45G4; the CP genes are drawn (generation 0 has about 210 fresh locations, all E45G4) and written back to E45G4's loadings; no mutation picks a fresh part (all mutations are `move` or `dmax`); the reference genome runs (before the R9 rule, a one-type reference mutation drawing move 0 would raise, because `rng.integers(0)` has no value). Identical pair: W6 names E45G4 and E45G2; E45G4 is never loaded, alone or in the triple; in the triple the fresh steps go only between E45G2 and E46G4.

### Cell 4b: unit checks of the one-type move rule and of exact ties

`proto/m35_unit_checks.py` checks 1 and 2 (module docstring). The ties use gene values on a binary grid with bounds (1.5, 2.5) and (0, 1), so the scaled squared distances are exactly equal in floating point.
```bash
$ python3 proto/m35_unit_checks.py
```
Output (`proto_out35/unit_checks.txt`, first five lines):
```
ok   one-type reference mutate: move counts [0, 1025, 968, 1030, 959, 1018] (move 0 never)
ok   snap tie E45G2 / E45G4 (same cost 1.39, distance 0.0625 each): E45G2, the earlier in data-file order
ok   snap tie E45G2 / E46G4 (cost 1.39 / 1.42, E45G4 farther): E45G2, the cheaper
ok   step tie from E45G2 to E45G4 / E46G4 (0.25 each; cost 1.39 / 1.42): E45G4
ok   step from E45G2 skips E45G4 (same values, distance 0) and goes to E46G4
```

### Cell 5: check (b), loading gene against old gene, `cp` and `cp+spe`, seeds 0 to 4

`proto/m35_gene_compare.py run` runs four configurations at the defaults (75 × 75, 8 cycles) on the 240 default problem, seeds 0 to 4, 2 workers: `cp_loading` (variant `cp`, loading gene, provisional table), `cp_old` (preset `cpga`), `cpspe_loading` (variant `cp+spe`, loading gene), `cpspe_old` (preset `specpga`). `table` prints the reported design of each seed, the mutation counts of `m35_instrument.py` (never-silent mutations of the GA loop; the SPE debut is not a mutation call), and the fresh types of generation 0 (75 genomes).
```bash
$ nohup python3 proto/m35_gene_compare.py run > /tmp/m35_genecmp.log 2>&1 &     # about 25 min
$ python3 proto/m35_gene_compare.py table
```
Output (`proto_out35/genecmp.txt`, complete):
```
config         seed    F_ref     EFPD    cost    PBPR      SDM  n_fresh  fresh by type    mutations: all  fresh  fresh->type changed  loading changed   gen0 fresh by type
cp_loading        0  797.590    528.0   25.00  1.1040 +0.03135     20  {'A': 15, 'B': 5}     1138    356      356             1138   {'A': 1366, 'B': 212}  valid True
cp_loading        1  798.936    755.4   28.20  1.1028 +0.01203     22  {'A': 20, 'B': 2}     1130    379      379             1130   {'A': 1341, 'B': 243}  valid True
cp_loading        2  799.763    513.4   24.80  0.9884 +0.03944     20  {'A': 14, 'B': 6}     1086    367      367             1086   {'A': 1345, 'B': 230}  valid True
cp_loading        3  797.400    639.8   26.70  1.1233 +0.01950     21  {'A': 18, 'B': 3}     1097    373      373             1097   {'A': 1382, 'B': 214}  valid True
cp_loading        4  798.059    785.0   28.40  1.1491 +0.01005     22  {'A': 21, 'B': 1}     1111    343      343             1111   {'A': 1346, 'B': 231}  valid True
cp_loading     mean F_ref 798.3496 (sd 0.9880) L_efpd 644.3232 (sd 125.3173) cost 26.6200 (sd 1.7035) pbpr 1.0935 (sd 0.0617) sdm 0.0225 (sd 0.0126) n_fresh 21.0000 (sd 1.0000); fresh steps 0.327 of all mutations; type changed in 1.000 of fresh steps; generation 0 share of A among fresh locations 0.857
cp_old            0  799.164    511.4   25.30  1.0271 +0.04114     21  {'A': 11, 'B': 10}     1182    385      385             1182   {'A': 806, 'B': 772}  valid True
cp_old            1  799.751    517.1   26.20  0.9973 +0.04165     22  {'A': 10, 'B': 12}     1074    355      355             1074   {'A': 801, 'B': 783}  valid True
cp_old            2  799.361    498.9   25.60  1.0055 +0.04089     22  {'A': 7, 'B': 15}     1091    336      336             1091   {'A': 804, 'B': 771}  valid True
cp_old            3  798.976    443.5   24.20  1.0031 +0.04642     20  {'A': 11, 'B': 9}     1160    380      380             1160   {'A': 786, 'B': 810}  valid True
cp_old            4  799.083    465.7   24.20  1.0097 +0.05276     20  {'A': 11, 'B': 9}     1117    385      385             1117   {'A': 792, 'B': 785}  valid True
cp_old         mean F_ref 799.2668 (sd 0.3049) L_efpd 487.3292 (sd 31.5769) cost 25.1000 (sd 0.8832) pbpr 1.0085 (sd 0.0113) sdm 0.0446 (sd 0.0051) n_fresh 21.0000 (sd 1.0000); fresh steps 0.327 of all mutations; type changed in 1.000 of fresh steps; generation 0 share of A among fresh locations 0.504
cpspe_loading     0  798.986    828.5   28.60  1.1067 +0.01095     22  {'A': 22}            1141    265      265             1141   {'A': 1574}  valid True
cpspe_loading     1  799.660    771.8   28.60  1.0685 +0.01064     22  {'A': 22}            1055    239      239             1055   {'A': 1568}  valid True
cpspe_loading     2  799.683    781.2   28.60  1.0369 +0.01690     22  {'A': 22}            1079    247      247             1079   {'A': 1580}  valid True
cpspe_loading     3  799.923    534.1   25.00  0.9995 +0.03735     20  {'A': 15, 'B': 5}     1137    259      259             1137   {'A': 1583}  valid True
cpspe_loading     4  801.033    788.9   29.30  1.0011 +0.01253     23  {'A': 20, 'B': 3}     1059    232      232             1059   {'A': 1573}  valid True
cpspe_loading  mean F_ref 799.8571 (sd 0.7442) L_efpd 740.8967 (sd 117.6019) cost 28.0200 (sd 1.7152) pbpr 1.0425 (sd 0.0458) sdm 0.0177 (sd 0.0113) n_fresh 21.8000 (sd 1.0954); fresh steps 0.227 of all mutations; type changed in 1.000 of fresh steps; generation 0 share of A among fresh locations 1.000
cpspe_old         0  800.108    824.7   28.60  1.0507 +0.01092     22  {'A': 22}            1117    254      254             1117   {'A': 1574}  valid True
cpspe_old         1  799.947    787.0   28.60  1.0532 +0.01051     22  {'A': 22}            1043    230      230             1043   {'A': 1568}  valid True
cpspe_old         2  800.441    595.3   25.80  0.9796 +0.02943     20  {'A': 19, 'B': 1}     1087    221      221             1087   {'A': 1580}  valid True
cpspe_old         3  799.054    824.1   28.60  1.1029 +0.01210     22  {'A': 22}            1119    261      261             1119   {'A': 1583}  valid True
cpspe_old         4  800.536    613.5   26.00  0.9898 +0.02292     20  {'A': 20}            1102    249      249             1102   {'A': 1573}  valid True
cpspe_old      mean F_ref 800.0172 (sd 0.5894) L_efpd 728.9265 (sd 114.8496) cost 27.5200 (sd 1.4805) pbpr 1.0352 (sd 0.0507) sdm 0.0172 (sd 0.0086) n_fresh 21.2000 (sd 1.0954); fresh steps 0.222 of all mutations; type changed in 1.000 of fresh steps; generation 0 share of A among fresh locations 1.000
paired F_ref difference cp_loading - cp_old by seed: [-1.573, -0.815, 0.402, -1.576, -1.024], mean -0.917, sd 0.811
paired F_ref difference cpspe_loading - cpspe_old by seed: [-1.122, -0.287, -0.758, 0.868, 0.497], mean -0.160, sd 0.835
```
Paired t statistic (mean / (sd / √5)), by hand from the last two lines: `cp` −2.53 (4 degrees of freedom), `cp+spe` −0.43.

Units: F_ref dimensionless (spec scale, F0 = 800), EFPD days, cost M$ per quarter core, PBPR as a share of the limit (1 = at the limit), SDM in Δk. All 20 reported designs are valid. The `*_old` rows are the presets (Cell 6b shows them bit-identical to the stored runs).

### Cell 5b: why the loading gene loads A on the default problem

`proto/m35_unit_checks.py` check 3: 10^6 gene pairs drawn uniformly within the bounds, as `cpga.random_genome` draws them, snapped with each gene's table.
Output (`proto_out35/unit_checks.txt`, last two lines):
```
     loading gene: bounds (1.700787, 2.314961), (0.0, 0.607922); scaled A [0.4615, 0.4035], B [0.0, 0.1867]; share of uniform draws that snap to A 0.8542
     old gene: bounds (3.6, 4.2), (5.0, 8.0); scaled A [1.0, 1.0], B [0.0, 0.0]; share of uniform draws that snap to A 0.4997
```
With the old gene, A and B sit at opposite corners of the scaled square, and the snap splits it in half. With the library-wide scale, A and B sit in the lower-left part of the square (B at the U-235 minimum), and A's half-plane covers 85 % of it. Cell 5's generation-0 shares, 0.857 (loading) and 0.504 (old), match. After generation 0 the write-back puts every fresh gene exactly on A's or B's values, so crossover blends and the never-silent step act between the two types as with the old gene; the bias enters through the first generation (and, with `cp.mutation = gaussian`, through mutation steps of 0.25 times the library range, about half the A-to-B distance in scaled space, 0.51, against 1.41 for the old gene).

### Cell 6: check (c), the old gene on a data file in which A and B carry a `gd2o3_wt_pct` (F-0054)

`proto/m35_identity.sh`: `python3 -m gatool run --preset cpga --seeds 0 --set run.data=proto/data/bwr_toy_data_240_gd.json` (and `specpga`), the same on the released file, and the same preset with the unmodified gatool at `3cfbf1c`; then `proto/compare_stored.py` (M3.1's script; M3.5 changes listed in its docstring) with `--head` and `--reeval`. It pairs 74 (`cpga`) and 78 (`specpga`) fields of the stored run file with the gatool run file (every scalar of the best design, its genome, decoded map, last-cycle loading, the hall of fame, the history per generation, the settings, `n_eval`) and compares them with `==`; `--reeval` decodes the fittest genome again and compares the 40 keys of the stored best result; `--head` compares the whole run file with the unmodified gatool's.
```bash
$ nohup bash proto/m35_identity.sh > /tmp/m35_identity.log 2>&1 &     # about 6 min
```
Output (`proto_out35/identity/compare_stored.txt`, the "stored fields with no gatool counterpart" lines omitted; they list the same fields as M3.1 plus `model_version`):
```
== cpga on the gd file
cpga seed 0: 74 paired fields compared (36639 characters of stored JSON), 74 identical, 0 differ
  re-evaluated fittest genome vs stored best: 40 keys, all identical (n_pass not compared: stored 1, re-evaluated 1)
  vs unmodified gatool run file: 23 differing value(s), 23 expected by design: .config.cp.fresh_gene, .config.fuel.A, .config.fuel.B, .config.fuel.descriptors, .config.fuel.fresh, .config.fuel.fresh_types, .config.fuel.gene, .config.fuel.loadings, .config.fuel.source, .config.run.data, .config.run.out, .config_hash, .data_file, .git_commit, .model_version, .time_s, .warnings
RESULT: identical in every compared field
== cpga on the rel file
cpga seed 0: 74 paired fields compared (36639 characters of stored JSON), 74 identical, 0 differ
  re-evaluated fittest genome vs stored best: 40 keys, all identical (n_pass not compared: stored 1, re-evaluated 1)
  vs unmodified gatool run file: 20 differing value(s), 20 expected by design: .config.cp.fresh_gene, .config.fuel.A, .config.fuel.B, .config.fuel.descriptors, .config.fuel.fresh, .config.fuel.fresh_types, .config.fuel.gene, .config.fuel.loadings, .config.fuel.source, .config.run.out, .config_hash, .git_commit, .time_s, .warnings
RESULT: identical in every compared field
== specpga on the gd file
specpga seed 0: 78 paired fields compared (34511 characters of stored JSON), 78 identical, 0 differ
  re-evaluated fittest genome vs stored best: 40 keys, all identical (n_pass not compared: stored 3, re-evaluated 1)
  vs unmodified gatool run file: 23 differing value(s), 23 expected by design: (the same 17 paths as cpga on the gd file)
RESULT: identical in every compared field
== specpga on the rel file
specpga seed 0: 78 paired fields compared (34511 characters of stored JSON), 78 identical, 0 differ
  re-evaluated fittest genome vs stored best: 40 keys, all identical (n_pass not compared: stored 3, re-evaluated 1)
  vs unmodified gatool run file: 20 differing value(s), 20 expected by design: (the same 14 paths as cpga on the rel file)
RESULT: identical in every compared field
```
The differences from the unmodified gatool are all in the configuration record, the hash over it, the warnings' text, the run's own folder, time, commit and (with `run.data`) the data file and its identifier; no number of any design or of the history differs. In the gd-file runs the resolved record holds `fuel.descriptors.A.gd2o3_wt_pct = 5.0` and `B = 3.75` (source `data`), and `fuel.gene = {kind: enrichment_gd, names: [enrichment_wt_pct, n_gd_rods], design: {A: [4.2, 8.0], B: [3.6, 5.0]}, bounds: [[3.6, 4.2], [5.0, 8.0]]}`: the gene ignores the new descriptor. The warnings are W1 (2.1.0's identifier is not a verified one) and W4 (one seed); no W3, so the preset's `cp.fresh_gene` is taken as the preset's own setting.

### Cell 6b: the old-gene runs of Cell 5 against the stored runs, seeds 0 to 4
```bash
$ python3 proto/compare_stored.py --preset cpga --run proto_out35/genecmp/cp_old --stored results/cpga --seeds 0,1,2,3,4
$ python3 proto/compare_stored.py --preset specpga --run proto_out35/genecmp/cpspe_old --stored results/specpga --seeds 0,1,2,3,4
```
Output (`proto_out35/genecmp_old_vs_stored.txt`, without the "no counterpart" lines):
```
cpga seed 0: 74 paired fields compared (36639 characters of stored JSON), 74 identical, 0 differ
cpga seed 1: 74 paired fields compared (36812 characters of stored JSON), 74 identical, 0 differ
cpga seed 2: 74 paired fields compared (36996 characters of stored JSON), 74 identical, 0 differ
cpga seed 3: 74 paired fields compared (35775 characters of stored JSON), 74 identical, 0 differ
cpga seed 4: 74 paired fields compared (37458 characters of stored JSON), 74 identical, 0 differ
RESULT: identical in every compared field
specpga seed 0: 78 paired fields compared (34511 characters of stored JSON), 78 identical, 0 differ
specpga seed 1: 78 paired fields compared (33832 characters of stored JSON), 78 identical, 0 differ
specpga seed 2: 78 paired fields compared (37017 characters of stored JSON), 78 identical, 0 differ
specpga seed 3: 78 paired fields compared (31818 characters of stored JSON), 78 identical, 0 differ
specpga seed 4: 78 paired fields compared (36873 characters of stored JSON), 78 identical, 0 differ
RESULT: identical in every compared field
```
I ran this cell by hand on the rerun's outputs, at the same code (`e7f8e9b`); it is now the last step of `proto/m35_rerun_all.sh`.

## 7. Results

| Question | Result |
|---|---|
| Provisional loadings (Cell 2) | A 1.984252 / 0.245299 kg/m, B 1.700787 / 0.113490 kg/m; library U-235 1.700787 to 2.314961 kg/m, Gd2O3 0 to 0.607922 kg/m; the three toybwr examples reproduced to 6 decimals; no two types share a loading pair. All **provisional**. |
| (a) 12 combinations short, default, S1, S2 (Cell 3) | 36 of 36 runs pass every check: valid in every cycle, fresh locations only of fresh types of the problem, loading-gene bounds the library's minimum and maximum (the same under every problem), write-back exact, window 7 / 11 steps |
| (a) one-type problem (Cell 4, 4b) | `ref`, `cp`, `cp+spe`, `cp+ss` run; genes kept and written back; no fresh mutation; reference move 0 never drawn (0 of 5000); SPE first stage `fresh` only refused with E4 |
| (a) identical loadings (Cell 4) | W6 names E45G4 and E45G2; E45G4 never loaded (pair and triple, 2 seeds each); the pair is one-pickable; in the triple the step goes only to E45G2 or E46G4 |
| (a) ties (Cell 4b) | Snap and step ties go to the cheaper, then the earlier type; the step never targets a type with the same values |
| (b) `cp`, 5 seeds (Cell 5) | Loading gene against old gene, means: F_ref 798.35 against 799.27 (paired difference −0.92, sd 0.81, 4 of 5 seeds lower, t = −2.53); EFPD 644 against 487; cost 26.6 against 25.1 M$; PBPR 1.094 against 1.009 (max 1.149 against 1.027); SDM 0.023 against 0.045; fresh locations of the reported designs 84 % A against 48 % A (88 and 50 of 105) |
| (b) `cp+spe`, 5 seeds (Cell 5) | F_ref 799.86 against 800.02 (paired difference −0.16, sd 0.84, t = −0.43); EFPD 741 against 729; cost 28.0 against 27.5 M$; PBPR 1.043 against 1.035; SDM 0.018 against 0.017 |
| (b) never-silent fresh step (Cell 5) | Fresh steps are 33 % (`cp`) and 23 % (`cp+spe`) of the GA loop's never-silent mutations with either gene; each one changes the type at its location (100 %: 6,116 of 6,116 over the 20 runs); with the loading gene the steps are mostly A to B (`cp`: 1,571 A to B, 247 B to A) because most fresh locations hold A |
| (b) generation 0 (Cell 5, 5b) | Share of A among fresh locations: loading gene 0.857, old gene 0.504 (`cp`); 85 % of the scaled gene space snaps to A with the library-wide scale |
| (c) old gene, A and B with `gd2o3_wt_pct` (Cell 6) | `cpga` and `specpga` seed 0 bit-identical to the stored runs in every compared field (74 and 78 fields, plus 40 re-evaluated keys), on the copy and on the released file; no number differs from the unmodified gatool |
| (c) extended (Cell 6b) | `cpga` and `specpga` seeds 0 to 4 bit-identical to the stored runs on the released file (toybwr 2.1.0) |

The A to B counts in the "never-silent fresh step" row are the sums of `fresh_A->B` and `fresh_B->A` over the five `cp_loading` mutation files (`proto_out35/genecmp/cp_loading/mutstats_seed*.json`; 303 + 321 + 304 + 329 + 314 and 53 + 58 + 63 + 44 + 29).

Sanity checks: the old-gene runs reproduce the stored runs, so the harness and the instrumentation change nothing; the loading gene's generation-0 share of A (0.857) matches the geometric share of the scaled square (0.854); every reported design is valid; fresh counts per design (20 to 23) are in the range of the stored runs.

## 8. Conclusions

1. **The loading gene works as technical v4 specifies** (a): every combination, on the default problem and under two library selections, loads only fresh types of the problem, with library-wide bounds that do not depend on the selection; the one-type rule, W6 and the tie rule behave as written. The 2.1.0 route through `[fuel.<type>]` (R15) is enough to build and test it before toybwr 2.2.0.
2. **The old gene stays exact** (c): pinned to (`enrichment_wt_pct`, `n_gd_rods`), it ignores A's and B's new `gd2o3_wt_pct`, and `cpga` and `specpga` reproduce the stored runs bit for bit (seed 0 on the copy, seeds 0 to 4 on the released file). This confirms the build part of F-0054 on 2.1.0; M4.2b repeats it on 2.2.0.
3. **On the default problem the loading gene searches differently, and for `cp` worse** (b). With the library-wide scale, A takes 85 % of the gene space, so the first generation is 86 % A and the reported `cp` designs are mostly A: longer cycles (644 against 487 EFPD; target 620), higher cost and PBPR (4 of 5 designs at 1.10 to 1.15 of the limit, against at most 1.03), and F_ref lower by 0.92 on average (4 of 5 seeds; t = −2.53 on 5 seeds, suggestive, not conclusive). For `cp+spe` the difference is small (−0.16, t = −0.43), because SPE starts every fresh location at the frozen design A either way. This is the risk 4 of technical Section 12 ("the loading gene searches worse than the old gene on the default problem"), seen for `cp` only; I raise it as F-0064 for F-0050.
4. **The never-silent fresh step always changes the type** with either gene (6,116 of 6,116 fresh steps); it is a third (`cp`) or a fifth (`cp+spe`) of the mutations. The gene changes which way the steps go (mostly A to B with the loading gene, because the population is mostly A), not how often.
5. For the product: M4.2b can build technical v4 Section 3.2 and 3.10 as written; the prototype's code is a usable start (build note M3.5). The provisional loadings must not enter any result of the report (they are 2.1.0-route values). Two specification gaps (F-0065: the SPE debut's draws and an unpickable frozen design; F-0066: R5 on a 2.2.0 model whose data file has no loadings) need the Architect before M4.2b.

## 9. How to reproduce

- Environment: Python 3.13.18, numpy 2.5.3, Linux, the cloud session's machine (4 cores; 2 worker processes used). No other dependency.
- Code: `git -C /home/user/GeneticAlgorithms worktree add /home/user/gatool-proto/m3.5 proto/m3.5` (branch local, not pushed; product code and scripts at `e7f8e9b`, outputs at `a8863f9`), and a detached worktree of `3cfbf1c` at `/home/user/gatool-proto/m3.5-head` for the `--head` comparison (`proto/m35_identity.sh` expects that path).
- Run all cells in order, from the worktree root:
  ```bash
  $ nohup bash proto/m35_rerun_all.sh > /tmp/m35_rerun.log 2>&1 &      # about 35 min, 2 worker processes
  ```
  It rewrites `proto_out35/` (except `proto_out35/logs/`). Expected: every output above equal, apart from run times, the run files' `git_commit` and `time_s`, and the configuration hash of runs whose folder or data path changes.
- Cell by cell: the commands in each cell, with `PYTHONPATH=.` and `PYTHONDONTWRITEBYTECODE=1`.
- Tests (logs in `proto_out35/logs/`): `python3 -m pytest -q -p no:cacheprovider --ignore=tests/gatool tests` (275 passed, 1 skipped); `python3 -m pytest -q -p no:cacheprovider --deselect tests/gatool/test_wiring.py::test_workers_same_result tests/gatool` (68 passed, 3 skipped, 24 failed: build note M3.5 lists why).
