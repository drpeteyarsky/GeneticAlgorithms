---
id: CALC-M3.5b-LOADING-GENE-DRAW
type: calc-notebook
author_role: engineer
milestone: M3.5b
version: 1
status: draft
owner: team
inputs: [PLAN-MS-001 v6, F-0050, F-0064, F-0065, BN-M3.5, CALC-M3.5-LOADING-GENE, SPEC-TECH-001 v4, SPEC-REV3-DELTA v4, branch proto/m3.5 (e7f8e9b, a8863f9), stored runs results/cpga and results/specpga]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer]
---
# Calculation notebook: the loading gene with an even first-generation type draw (M3.5b)

Format: Markdown with fenced code blocks (Jupyter is not installed; house standard B0.2 item 4). Each "Code" block is a cell or the command that runs a committed script on branch `proto/m3.5`. Run everything from the worktree root `/home/user/gatool-proto/m3.5` with `PYTHONPATH=.`, `PYTHONDONTWRITEBYTECODE=1` and the four BLAS thread variables set to 1 (F-0063). Each "Output" block is what the cell wrote in my clean rerun (`proto/m35b_rerun_all.sh` at `05c22ab`, 2026-12-09 04:35 to 05:43 UTC). The last step of that rerun (Cell 6b) failed on a wrong stored-run path; I fixed the path in the driver and reran that step alone at 05:49 UTC. The outputs and the fixed driver are committed at `eedf5f4`.

## 1. Header

| Field | Value |
|---|---|
| id | CALC-M3.5b-LOADING-GENE-DRAW (`build/calcs/loading_gene_draw.md`) |
| purpose | Test F-0064 option 4: does drawing each fresh location's first type evenly among the pickable fresh types remove the loading gene's first-generation bias on the 240 default problem? Decide between option A and option B of question 2 to Pete |
| supports | Milestone M3.5b (PLAN-MS-001 v6, dispatch D-0005 group A); F-0064 option 4; F-0050; question 2 of check-in 1 part 2; finding F-0086 |
| toybwr | 2.1.0 as in the repo at `3cfbf1c` (unchanged); provisional loadings through `[fuel.<type>]` (`proto/data/loadings_provisional.toml`, CALC-M3.5-LOADING-GENE Cell 2) |
| code | Worktree `/home/user/gatool-proto/m3.5`, local branch `proto/m3.5` (not pushed). M3.5 at `e7f8e9b` (code) and `a8863f9` (outputs); M3.5b product code and scripts at `05c22ab`; M3.5b outputs and the driver fix at `eedf5f4` |
| author | Engineer (dispatch D-0005) |
| version | 1 |
| change note | First version. A new notebook rather than version 2 of `loading_gene.md`, so that M3.5's notebook stays as QA reruns it. All loadings are **provisional**; no result here may enter the report. |

## 2. Purpose

M3.5 found that the assembly loading gene starts `cp` from a first generation that is 86 % type A on the default problem (CALC-M3.5-LOADING-GENE Cells 5 and 5b; F-0064). The cause is the library-wide scale: A's half of the scaled gene square is 85 % of it. Over 5 seeds `cp` then gave lower F_ref than the old gene (paired difference −0.92, t = −2.53).

F-0064 option 4 keeps the library-wide scale for the snap and the step, and changes only the first draw of the fresh genes. This notebook answers:

1. Does the even draw give every pickable fresh type the same share of first-generation locations, on the default problem, under selections and on a one-type problem, without changing the rest of the random stream?
2. On the 240 default problem, `cp` and `cp+spe` at the defaults, seeds 0 to 9: how do the old gene, the v4 loading gene and the even-draw loading gene compare in F_ref, EFPD, cost, PBPR, SDM and the share of A?
3. The decision rule of plan v6: is the even-draw gene's paired F_ref difference to the old gene for `cp` significantly negative (t at or below −2.26 on 9 degrees of freedom)? If not, option A; otherwise option B.

Terms used below (see also CALC-M3.5-LOADING-GENE Section 2):
- **Old gene:** `cp.fresh_gene = "enrichment_gd"`, revision 2's gene, used by the `cpga` and `specpga` presets.
- **v4 loading gene:** `cp.fresh_gene = "loading"`, technical v4's assembly loading gene. Its first draw is uniform within the library-wide bounds.
- **Even-draw loading gene:** `cp.fresh_gene = "loading_even"` (prototype only). Like the v4 loading gene, but the first draw picks, for each location, one pickable fresh type with equal probability and sets the location's two genes to that type's loadings.
- **Even draw:** that first draw. It is used where the v4 gene draws the fresh genes uniformly: generation 0 when the first stage opens `fresh`, and the newcomers of the SPE `random` debut.
- **Pickable fresh type:** a fresh type the snap can load (not hidden behind an identical, cheaper or earlier type; W6).
- **Paired F_ref difference:** for each seed, the F_ref of one setting minus the F_ref of the other with the same seed. **t value:** mean difference / (standard deviation / √n), here n = 10, so 9 degrees of freedom. The two-sided 5 % point of Student's t with 9 degrees of freedom is 2.262.
- **PBPR:** peak bundle power ratio as a share of its limit (1 = at the limit). **SDM:** shutdown margin (Δk). **EFPD:** cycle length in effective full-power days. **F_ref:** the reference figure of merit (spec Section 5.2).

## 3. Inputs and sources

| Name | Value | Units | Source | Why chosen |
|---|---|---|---|---|
| Provisional loadings | U-235, Gd2O3 for the 42 types; A 1.984252 / 0.245299; B 1.700787 / 0.113490 | kg/m | `proto/data/loadings_provisional.toml` (CALC-M3.5-LOADING-GENE Cell 2) | The same values as M3.5, as the task asks |
| Gene bounds (loading genes) | U-235 1.700787 to 2.314961; Gd2O3 0 to 0.607922 | kg/m | library-wide (technical v4 R13) | Unchanged: option 4 keeps the scale |
| Problems | 240 default (A, B); S1 (20 Gd types of 4.5 to 4.9 wt%); S2 (12 Gd types of 4.2 to 4.4 wt%); one type `["E45G4"]` | — | M3.2, M3.5 | As the task asks |
| GA settings | defaults (population 75, 75 generations, 8 cycles); short runs population 10, 3 generations, 2 cycles, SPE debut at 2 | — | `gatool/settings.py` DEFAULTS; S§8.3 | As the task asks |
| Seeds | 0 to 9 (default problem); 0 (short runs) | — | dispatch D-0005 | As the task asks |
| Reused runs | M3.5's seeds 0 to 4 of `cp_old`, `cp_loading`, `cpspe_old`, `cpspe_loading` | — | `proto_out35/genecmp/` at `a8863f9` | The task allows reuse where the code path is unchanged; Cell 5 checks it |
| Stored runs | `results/cpga` (seeds 0 to 4), `results/specpga/cpga-seeds5-9`, `results/specpga` (seeds 0 to 9) | — | repo, read only | The old-gene runs must equal them |
| Decision threshold | t > −2.26 | — | plan v6, M3.5b row | Two-sided 5 % point, 9 degrees of freedom (2.262) |

No benchmark of `research/benchmarks.md` applies, and no literature reference is used (neither is among my inputs).

## 4. Assumptions and limitations

1. **Provisional loadings** (as M3.5). The A and B positions in the scaled square, which cause the bias, do not depend on the sixth decimal.
2. **toybwr 2.1.0, not 2.2.0.** No extrapolation of cycle length. Results are for the decision only.
3. **Ten seeds on one core.** The t test assumes the paired differences are roughly normal; with 10 seeds this is a screening test, not proof of equality. A t above −2.26 means "not significantly worse", not "the same".
4. **The even draw is a prototype** of F-0064 option 4. Technical v4 does not describe it; delta v4 Section 3.4 item 2 says both genes draw "exactly where revision 2 draws". My prototype draws in the same places and takes the same random numbers (Cell 3, check 1). How the product names and records it is for the Architect (F-0086).
5. **Only the first draw changes.** The snap, the never-silent step, crossover and the write-back are M3.5's. `cp.mutation = gaussian` still steps on the library-wide scale (CALC-M3.5-LOADING-GENE Cell 5b); I did not test it (F-0086).
6. **`cp+spe` at the defaults never uses the even draw.** Its first stage holds the fresh genes at the frozen design A, and the default debut is `mutated`, so the even and v4 loading genes give the same runs (Cell 5 checks this). The even draw reaches `cp+spe` only with `spe.debut_mode = random` (Cell 4).
7. **Mutation counts and generation 0's mix** come from `proto/m35_instrument.py` (M3.5). It draws no random number; the old-gene runs equal the stored runs (Cell 6b).

## 5. Method

1. **Code (commit `05c22ab`).** One new value of `cp.fresh_gene`, `loading_even`:
   - `gatool/fuel.py` (`resolve_fuel`): the loading gene's checks and bounds, plus `gene.draw_types`, the pickable fresh types in data-file order. Only this kind gets the key, so other run files are unchanged.
   - `gatool/settings.py`: `loading_even` accepted.
   - `ssga/cpga.py`: `CLayout(..., draw_types)` keeps the index list `draw_idx`; new `fresh_draw(cl, rng, n)` gives the first fresh-gene values; `random_genome` calls it.
   - `gatool/genomes.py`: passes `draw_types`; `CPGenome.init_population` calls `fresh_draw` where it drew the fresh genes uniformly.
   - The SPE `random` debut calls `random_genome` (`ssga/specpga.py`), so it uses the even draw too.
2. **The even draw.** For n locations, draw two arrays of n uniform numbers v and w in [0, 1), as the uniform draw does (`Generator.uniform(lo, hi, n)` is lo + (hi − lo) · `random(n)`). With k pickable types, location i gets type index j = min(⌊v_i · k⌋, k − 1), so each type has probability 1/k. Its genes are that type's design row. w is not used; it only keeps the random stream in step, so every later draw of the run is the same as with the v4 gene.
3. **Cell 3:** unit checks of the draw (stream, shares, snap, pickable types).
4. **Cell 4:** short runs under S1, S2 and the one-type problem.
5. **Cell 5:** the six configurations at the defaults, seeds 0 to 9, with the reuse and identity checks.
6. **Cell 6:** the summary, the paired F_ref differences, the t values and the decision rule. **Cell 6b:** the old-gene runs against the stored runs.

## 6. Cells

### Cell 2: the even draw (code under test)

The function added to `ssga/cpga.py` at `05c22ab`. Without `draw_idx` it is revision 2's uniform draw. With it, it picks a type index evenly and returns that type's two gene values.
```python
def fresh_draw(cl, rng, n):
    """First draw of the two fresh gene values at n locations: (u, d), two (n,) float arrays.
    (full docstring in ssga/cpga.py)"""
    if cl.draw_idx is None:
        return rng.uniform(*cl.u_b, n), rng.uniform(*cl.d_b, n)
    v, _ = rng.random(n), rng.random(n)        # the second array only keeps the stream in step
    k = len(cl.draw_idx)
    j = cl.draw_idx[np.minimum((v * k).astype(int), k - 1)]
    return cl.design_ud[j, 0].copy(), cl.design_ud[j, 1].copy()
```
`gatool/fuel.py` (`resolve_fuel`) sets the pickable types the draw uses. `unpickable` is the W6 map of M3.5:
```python
    if kind == "loading_even":       # added only for this kind, so the other genes' run files are unchanged
        record["gene"]["draw_types"] = [t for t in fresh if t not in unpickable]
```

### Cell 3: unit checks of the draw

`proto/m35b_unit_checks.py` checks:
1. after the even draw, a generator's next draws equal those after the uniform draw (default problem, S1, S2, one type);
2. without `draw_types`, `random_genome` equals revision 2's formula, so the old and v4 genes keep their draws;
3. over 10^6 locations, each pickable type's share is 1/k within 5 standard errors, and every drawn pair is a design row;
4. with E45G4 given E45G2's loadings in the triple (E45G2, E45G4, E46G4), E45G4 is never drawn;
5. 20,000 drawn pairs snap to the type they were drawn as.
```bash
$ python3 proto/m35b_unit_checks.py
```
Output (`proto_out35b/unit_checks.txt`, complete):
```
ok   stream default: next draws after the even draw equal those after the uniform draw
ok   stream S1: next draws after the even draw equal those after the uniform draw
ok   stream S2: next draws after the even draw equal those after the uniform draw
ok   stream one type: next draws after the even draw equal those after the uniform draw
ok   uniform draw: random_genome without draw_types equals revision 2's formula
ok   even default: k = 2, shares [0.4998, 0.5002], largest deviation from 1/k 0.00018 (5 se 0.00250)
ok   snap default: 20000 drawn pairs snap to the type they were drawn as
ok   even S1: k = 20, shares [0.0497, 0.0502, 0.0505, 0.0499, 0.05, 0.0501] ..., largest deviation from 1/k 0.00051 (5 se 0.00109)
ok   snap S1: 20000 drawn pairs snap to the type they were drawn as
ok   even S2: k = 12, shares [0.0831, 0.0841, 0.0831, 0.0832, 0.0834, 0.0829] ..., largest deviation from 1/k 0.00078 (5 se 0.00138)
ok   snap S2: 20000 drawn pairs snap to the type they were drawn as
ok   even one type: k = 1, shares [1.0], largest deviation from 1/k 0.00000 (5 se 0.00000)
ok   snap one type: 20000 drawn pairs snap to the type they were drawn as
ok   pickable: triple E45G2, E45G4 (= E45G2's loadings), E46G4: drawn {'E45G2': 49940, 'E45G4': 0, 'E46G4': 50060}
```

### Cell 4: short runs under S1, S2 and the one-type problem

`proto/m35b_short_runs.py` runs, seed 0, short configuration, `cp.fresh_gene = loading_even`:
- `cp` and `cp+spe` with `spe.debut_mode = random` on S1, S2 and `["E45G4"]`;
- `cp` with the v4 loading gene on `["E45G4"]`, which must give the same design (one type: the draws all snap to E45G4, and the stream is the same).

Each run is checked as in M3.5 (`proto/m35_short_runs.py`: valid, fresh types, write-back), plus the gene record (`loading_even`, library-wide bounds, `draw_types` = the pickable fresh types) and the types of generation 0 and of the `random` debut's newcomers (all of the problem). A wrapper around `CPGenome.debut` counts the newcomers' types; it draws no random number.
```bash
$ python3 proto/m35b_short_runs.py
```
Output (`proto_out35b/short_even.txt`; the reported designs' type lists are cut to "...", the file has them in full):
```
ok   S1       cp                   checks 7 failed [] gen0: 20 of 20 types, 210 fresh locations, counts min 5 max 20 {...}; reported F_ref 799.6144 fresh {...}
ok   S1       cp+spe random        checks 8 failed [] gen0: 1 of 20 types, 208 fresh locations, counts min 208 max 208 {'E45G2': 208}; debut newcomers: 20 types, 188 fresh locations, counts min 2 max 16; reported F_ref 787.3793 fresh {...}
ok   S2       cp                   checks 7 failed [] gen0: 12 of 12 types, 210 fresh locations, counts min 9 max 23 {...}; reported F_ref 792.8424 fresh {...}
ok   S2       cp+spe random        checks 8 failed [] gen0: 1 of 12 types, 208 fresh locations, counts min 208 max 208 {'E42G2': 208}; debut newcomers: 12 types, 188 fresh locations, counts min 8 max 26; reported F_ref 792.4250 fresh {...}
ok   one type cp                   checks 7 failed [] gen0: 1 of 1 types, 210 fresh locations, counts min 210 max 210 {'E45G4': 210}; reported F_ref 628.5261 fresh {'E45G4': 21}
ok   one type cp+spe random        checks 8 failed [] gen0: 1 of 1 types, 208 fresh locations, counts min 208 max 208 {'E45G4': 208}; debut newcomers: 1 types, 188 fresh locations, counts min 188 max 188; reported F_ref 593.9097 fresh {'E45G4': 21}
ok   one type cp, v4 loading gene  checks 7 failed [] gen0: 1 of 1 types, 210 fresh locations, counts min 210 max 210 {'E45G4': 210}; reported F_ref 628.5261 fresh {'E45G4': 21}
ok   one type: even draw and v4 loading gene give the same reported design (F 628.526060728386, F_ref 628.526060728386, L_efpd 721.9255424816948, cost 29.189999999999998, pbpr 1.3593691211059091, sdm -0.00013439725233754807, n_fresh 21, cyc_L_efpd [717.4203028204184, 721.9255424816948])
RESULT short even-draw runs: 7 runs, 0 failed
```
Reading: in generation 0 of `cp`, every type of S1 (20) and S2 (12) appears. With about 210 fresh locations the expected count is 10.5 (S1) and 17.5 (S2) per type; the counts (5 to 20, 9 to 23) scatter by about the square root of that, as an even draw should. In `cp+spe` generation 0 is the frozen design (E45G2 or E42G2, the first fresh type), and the `random` debut's newcomers cover every type. The one-type F_ref values are low because one type cannot meet the constraints in a short run (PBPR 1.36); this is the problem, not the draw.

### Cell 5: the six configurations at the defaults, seeds 0 to 9

`proto/m35b_gene_compare.py run` runs, at the defaults on the 240 default problem, 2 workers:

| Configuration | Setting | Seeds run here | Seeds reused from M3.5 |
|---|---|---|---|
| `cp_old` | preset `cpga` (old gene) | 0, 5 to 9 | 1 to 4 (0 rerun as the reuse check) |
| `cp_loading` | `cp`, v4 loading gene | 0, 5 to 9 | 1 to 4 (0 rerun as the reuse check) |
| `cp_even` | `cp`, even-draw loading gene | 0 to 9 | — |
| `cpspe_old` | preset `specpga` (old gene) | 5 to 9 | 0 to 4 |
| `cpspe_loading` | `cp+spe`, v4 loading gene | 5 to 9 | 0 to 4 |
| `cpspe_even` | `cp+spe`, even-draw loading gene | 0 to 9 | — |

Seeds 0 to 4 of the four reused configurations are read from `proto_out35/genecmp/`. `reuse` checks two things:
- seed 0 of `cp_old` and `cp_loading` made at `05c22ab` equals M3.5's file in every field apart from the output folder, the seed list, the commit and the time;
- `cpspe_even` equals `cpspe_loading` in every seed apart from the gene's name and record, the configuration hash and the warning text that names the gene.
```bash
$ nohup python3 proto/m35b_gene_compare.py run > /tmp/m35b_genecmp.log 2>&1 &     # about 55 min
$ python3 proto/m35b_gene_compare.py reuse
```
Output (`proto_out35b/reuse_check.txt`; the `cp+spe` lines for seeds 1 to 9 are the same as seed 0's, with 9 differing paths from seed 5 on, where the commit is equal because both runs are from `05c22ab`):
```
ok   reuse cp_old seed 0 run file, M3.5 (e7f8e9b) against M3.5b: 4 differing path(s), ['.config.run.out', '.config.run.seeds', '.git_commit', '.time_s']; unexpected []
ok   reuse cp_old seed 0 mutstats file, M3.5 (e7f8e9b) against M3.5b: 0 differing path(s), []; unexpected []
ok   reuse cp_loading seed 0 run file, M3.5 (e7f8e9b) against M3.5b: 4 differing path(s), ['.config.run.out', '.config.run.seeds', '.git_commit', '.time_s']; unexpected []
ok   reuse cp_loading seed 0 mutstats file, M3.5 (e7f8e9b) against M3.5b: 0 differing path(s), []; unexpected []
ok   cp+spe seed 0: even against loading, 10 differing path(s) ['.config.cp.fresh_gene', '.config.fuel.gene.draw_types', '.config.fuel.gene.kind', '.config.run.out', '.config.run.seeds', '.config_hash', '.git_commit', '.time_s', '.warnings[0][1]', '.warnings[1][1]']; unexpected []
...
ok   cp+spe seed 9: even against loading, 9 differing path(s) ['.config.cp.fresh_gene', '.config.fuel.gene.draw_types', '.config.fuel.gene.kind', '.config.run.out', '.config.run.seeds', '.config_hash', '.time_s', '.warnings[0][1]', '.warnings[1][1]']; unexpected []
```
So M3.5's seeds 0 to 4 are valid for M3.5b: the old and v4 genes' code path gives the same numbers at `05c22ab` as at `e7f8e9b`.

### Cell 6: per-seed table, summary and paired differences

`table` prints the reported design of each seed (F_ref, EFPD, cost, PBPR, SDM, number of fresh locations, fresh locations by type) and generation 0's fresh locations by type (75 genomes, from `mutstats_seed<k>.json`). It then prints the summary over seeds 0 to 9 and the paired F_ref differences with their t values (function `paired`: d = x − y per seed; t = mean(d) / (sd(d) / √10)).
```bash
$ python3 proto/m35b_gene_compare.py table
```
Output (`proto_out35b/genecmp.txt`, complete):
```
config         seed    F_ref     EFPD    cost    PBPR      SDM  n_fresh  fresh by type (reported)   gen0 fresh by type
cp_old            0  799.164    511.4   25.30  1.0271 +0.04114     21  {'A': 11, 'B': 10}         {'A': 806, 'B': 772}  valid True
cp_old            1  799.751    517.1   26.20  0.9973 +0.04165     22  {'A': 10, 'B': 12}         {'A': 801, 'B': 783}  valid True
cp_old            2  799.361    498.9   25.60  1.0055 +0.04089     22  {'A': 7, 'B': 15}          {'A': 804, 'B': 771}  valid True
cp_old            3  798.976    443.5   24.20  1.0031 +0.04642     20  {'A': 11, 'B': 9}          {'A': 786, 'B': 810}  valid True
cp_old            4  799.083    465.7   24.20  1.0097 +0.05276     20  {'A': 11, 'B': 9}          {'A': 792, 'B': 785}  valid True
cp_old            5  798.936    517.5   24.80  1.0252 +0.04021     20  {'A': 14, 'B': 6}          {'A': 766, 'B': 807}  valid True
cp_old            6  799.402    469.3   24.40  0.9674 +0.05299     20  {'A': 12, 'B': 8}          {'A': 774, 'B': 819}  valid True
cp_old            7  798.754    426.0   24.30  0.9985 +0.05404     21  {'A': 6, 'B': 15}          {'A': 803, 'B': 761}  valid True
cp_old            8  799.603    497.9   25.10  0.9956 +0.04263     21  {'A': 10, 'B': 11}         {'A': 806, 'B': 778}  valid True
cp_old            9  799.313    517.1   25.30  1.0224 +0.04118     21  {'A': 11, 'B': 10}         {'A': 782, 'B': 804}  valid True
cp_loading        0  797.590    528.0   25.00  1.1040 +0.03135     20  {'A': 15, 'B': 5}          {'A': 1366, 'B': 212}  valid True
cp_loading        1  798.936    755.4   28.20  1.1028 +0.01203     22  {'A': 20, 'B': 2}          {'A': 1341, 'B': 243}  valid True
cp_loading        2  799.763    513.4   24.80  0.9884 +0.03944     20  {'A': 14, 'B': 6}          {'A': 1345, 'B': 230}  valid True
cp_loading        3  797.400    639.8   26.70  1.1233 +0.01950     21  {'A': 18, 'B': 3}          {'A': 1382, 'B': 214}  valid True
cp_loading        4  798.059    785.0   28.40  1.1491 +0.01005     22  {'A': 21, 'B': 1}          {'A': 1346, 'B': 231}  valid True
cp_loading        5  799.838    581.8   25.60  1.0245 +0.02461     20  {'A': 18, 'B': 2}          {'A': 1341, 'B': 232}  valid True
cp_loading        6  799.797    518.6   25.00  0.9434 +0.03657     20  {'A': 15, 'B': 5}          {'A': 1381, 'B': 212}  valid True
cp_loading        7  797.230    782.1   28.40  1.1907 +0.01063     22  {'A': 21, 'B': 1}          {'A': 1332, 'B': 232}  valid True
cp_loading        8  799.875    765.7   28.40  1.0573 +0.01299     22  {'A': 21, 'B': 1}          {'A': 1367, 'B': 217}  valid True
cp_loading        9  798.150    750.8   28.20  1.1422 +0.01409     22  {'A': 20, 'B': 2}          {'A': 1347, 'B': 239}  valid True
cp_even           0  799.425    479.6   25.10  0.9963 +0.04677     21  {'A': 10, 'B': 11}         {'A': 779, 'B': 799}  valid True
cp_even           1  799.361    551.7   26.40  1.0347 +0.03594     22  {'A': 11, 'B': 11}         {'A': 827, 'B': 757}  valid True
cp_even           2  799.680    506.1   25.10  0.9928 +0.05161     21  {'A': 10, 'B': 11}         {'A': 800, 'B': 775}  valid True
cp_even           3  799.745    525.3   26.00  1.0036 +0.03833     22  {'A': 9, 'B': 13}          {'A': 807, 'B': 789}  valid True
cp_even           4  799.177    537.1   25.50  1.0365 +0.03819     21  {'A': 12, 'B': 9}          {'A': 783, 'B': 794}  valid True
cp_even           5  799.067    460.8   24.20  1.0041 +0.04484     20  {'A': 11, 'B': 9}          {'A': 779, 'B': 794}  valid True
cp_even           6  799.011    446.2   24.00  0.9834 +0.05524     20  {'A': 10, 'B': 10}         {'A': 820, 'B': 773}  valid True
cp_even           7  798.849    427.0   24.00  0.9826 +0.05589     20  {'A': 10, 'B': 10}         {'A': 807, 'B': 757}  valid True
cp_even           8  798.844    426.7   24.50  0.9919 +0.05313     21  {'A': 7, 'B': 14}          {'A': 808, 'B': 776}  valid True
cp_even           9  799.747    526.4   26.00  1.0031 +0.03684     22  {'A': 9, 'B': 13}          {'A': 813, 'B': 773}  valid True
cpspe_old         0  800.108    824.7   28.60  1.0507 +0.01092     22  {'A': 22}                  {'A': 1574}  valid True
cpspe_old         1  799.947    787.0   28.60  1.0532 +0.01051     22  {'A': 22}                  {'A': 1568}  valid True
cpspe_old         2  800.441    595.3   25.80  0.9796 +0.02943     20  {'A': 19, 'B': 1}          {'A': 1580}  valid True
cpspe_old         3  799.054    824.1   28.60  1.1029 +0.01210     22  {'A': 22}                  {'A': 1583}  valid True
cpspe_old         4  800.536    613.5   26.00  0.9898 +0.02292     20  {'A': 20}                  {'A': 1573}  valid True
cpspe_old         5  799.270    787.3   28.40  1.0893 +0.01016     22  {'A': 21, 'B': 1}          {'A': 1584}  valid True
cpspe_old         6  800.042    875.9   28.60  1.0577 +0.01061     22  {'A': 22}                  {'A': 1585}  valid True
cpspe_old         7  799.885    776.8   28.60  1.0575 +0.01514     22  {'A': 22}                  {'A': 1564}  valid True
cpspe_old         8  801.079    794.9   28.60  0.9806 +0.01234     22  {'A': 22}                  {'A': 1591}  valid True
cpspe_old         9  800.171    778.3   28.40  1.0441 +0.01075     22  {'A': 21, 'B': 1}          {'A': 1571}  valid True
cpspe_loading     0  798.986    828.5   28.60  1.1067 +0.01095     22  {'A': 22}                  {'A': 1574}  valid True
cpspe_loading     1  799.660    771.8   28.60  1.0685 +0.01064     22  {'A': 22}                  {'A': 1568}  valid True
cpspe_loading     2  799.683    781.2   28.60  1.0369 +0.01690     22  {'A': 22}                  {'A': 1580}  valid True
cpspe_loading     3  799.923    534.1   25.00  0.9995 +0.03735     20  {'A': 15, 'B': 5}          {'A': 1583}  valid True
cpspe_loading     4  801.033    788.9   29.30  1.0011 +0.01253     23  {'A': 20, 'B': 3}          {'A': 1573}  valid True
cpspe_loading     5  801.045    880.4   29.30  1.0073 +0.01085     23  {'A': 20, 'B': 3}          {'A': 1584}  valid True
cpspe_loading     6  800.144    873.7   28.60  1.0524 +0.01045     22  {'A': 22}                  {'A': 1585}  valid True
cpspe_loading     7  799.741    530.5   25.00  1.0073 +0.03859     20  {'A': 15, 'B': 5}          {'A': 1564}  valid True
cpspe_loading     8  801.169    855.7   29.30  0.9996 +0.01046     23  {'A': 20, 'B': 3}          {'A': 1591}  valid True
cpspe_loading     9  798.921    832.0   28.60  1.1105 +0.01034     22  {'A': 22}                  {'A': 1571}  valid True
cpspe_even        0  798.986    828.5   28.60  1.1067 +0.01095     22  {'A': 22}                  {'A': 1574}  valid True
cpspe_even        1  799.660    771.8   28.60  1.0685 +0.01064     22  {'A': 22}                  {'A': 1568}  valid True
cpspe_even        2  799.683    781.2   28.60  1.0369 +0.01690     22  {'A': 22}                  {'A': 1580}  valid True
cpspe_even        3  799.923    534.1   25.00  0.9995 +0.03735     20  {'A': 15, 'B': 5}          {'A': 1583}  valid True
cpspe_even        4  801.033    788.9   29.30  1.0011 +0.01253     23  {'A': 20, 'B': 3}          {'A': 1573}  valid True
cpspe_even        5  801.045    880.4   29.30  1.0073 +0.01085     23  {'A': 20, 'B': 3}          {'A': 1584}  valid True
cpspe_even        6  800.144    873.7   28.60  1.0524 +0.01045     22  {'A': 22}                  {'A': 1585}  valid True
cpspe_even        7  799.741    530.5   25.00  1.0073 +0.03859     20  {'A': 15, 'B': 5}          {'A': 1564}  valid True
cpspe_even        8  801.169    855.7   29.30  0.9996 +0.01046     23  {'A': 20, 'B': 3}          {'A': 1591}  valid True
cpspe_even        9  798.921    832.0   28.60  1.1105 +0.01034     22  {'A': 22}                  {'A': 1571}  valid True

summary over seeds 0 to 9 (reported designs)
config          F_ref mean (sd)    EFPD  cost  PBPR mean  max   >1.0   SDM     A share gen0  A share reported
cp_old           799.234 (0.310)   486.4 24.94  1.0052  1.0271   6   0.0454         0.501        0.495   all valid True
cp_loading       798.664 (1.098)   662.1 26.87  1.0826  1.1907   8   0.0211         0.857        0.867   all valid True
cp_even          799.291 (0.354)   488.7 25.08  1.0029  1.0365   5   0.0457         0.507        0.471   all valid True
cpspe_old        800.053 (0.587)   765.8 28.02  1.0405  1.1029   7   0.0145         1.000        0.986   all valid True
cpspe_loading    800.030 (0.818)   767.7 28.09  1.0390  1.1105   8   0.0169         1.000        0.913   all valid True
cpspe_even       800.030 (0.818)   767.7 28.09  1.0390  1.1105   8   0.0169         1.000        0.913   all valid True

paired F_ref differences by seed 0..9 (t on 9 degrees of freedom; 5 % two-sided point 2.262)
cp_even - cp_old: [0.261, -0.389, 0.319, 0.769, 0.094, 0.131, -0.39, 0.094, -0.759, 0.434], mean +0.056, sd 0.451, t +0.40, 3 of 10 lower
  M3.5b rule (t above -2.262): holds: proceed with option A
cp_loading - cp_old: [-1.573, -0.815, 0.402, -1.576, -1.024, 0.902, 0.395, -1.525, 0.272, -1.163], mean -0.570, sd 0.960, t -1.88, 6 of 10 lower
cp_even - cp_loading: [1.834, 0.425, -0.083, 2.346, 1.117, -0.771, -0.786, 1.619, -1.031, 1.598], mean +0.627, sd 1.239, t +1.60, 4 of 10 lower
cpspe_even - cpspe_old: [-1.122, -0.287, -0.758, 0.868, 0.497, 1.775, 0.102, -0.144, 0.09, -1.25], mean -0.023, sd 0.923, t -0.08, 5 of 10 lower
cpspe_loading - cpspe_old: [-1.122, -0.287, -0.758, 0.868, 0.497, 1.775, 0.102, -0.144, 0.09, -1.25], mean -0.023, sd 0.923, t -0.08, 5 of 10 lower
cpspe_even - cpspe_loading: identical in every seed (difference 0)
```
Columns of the summary: "PBPR mean, max, >1.0" are the mean and maximum PBPR of the 10 reported designs and how many of them are above 1.0. "A share gen0" is A's share of the fresh locations of generation 0, over the 10 seeds. "A share reported" is A's share of the fresh locations of the 10 reported designs.

Units: F_ref dimensionless (F0 = 800), EFPD days, cost M$ per quarter core, PBPR as a share of the limit, SDM in Δk.

### Cell 6b: the old-gene runs against the stored runs

The `cp_old` and `cpspe_old` runs are the presets, so the new seeds must equal the stored runs. The stored `cpga` seeds 5 to 9 are in `results/specpga/cpga-seeds5-9`. The driver at `05c22ab` pointed at `results/cpga` for them and stopped; the fixed driver step is:
```bash
$ (python3 proto/compare_stored.py --preset cpga --run proto_out35b/genecmp/cp_old --stored results/cpga --seeds 0
   python3 proto/compare_stored.py --preset cpga --run proto_out35b/genecmp/cp_old --stored results/specpga/cpga-seeds5-9 --seeds 5,6,7,8,9
   python3 proto/compare_stored.py --preset specpga --run proto_out35b/genecmp/cpspe_old --stored results/specpga --seeds 5,6,7,8,9
  ) > proto_out35b/genecmp_old_vs_stored.txt
```
Output (`proto_out35b/genecmp_old_vs_stored.txt`, without the "no counterpart" lines):
```
cpga seed 0: 74 paired fields compared (36639 characters of stored JSON), 74 identical, 0 differ
RESULT: identical in every compared field
cpga seed 5: 74 paired fields compared (36550 characters of stored JSON), 74 identical, 0 differ
cpga seed 6: 74 paired fields compared (37802 characters of stored JSON), 74 identical, 0 differ
cpga seed 7: 74 paired fields compared (36536 characters of stored JSON), 74 identical, 0 differ
cpga seed 8: 74 paired fields compared (36748 characters of stored JSON), 74 identical, 0 differ
cpga seed 9: 74 paired fields compared (36643 characters of stored JSON), 74 identical, 0 differ
RESULT: identical in every compared field
specpga seed 5: 78 paired fields compared (32947 characters of stored JSON), 78 identical, 0 differ
specpga seed 6: 78 paired fields compared (33338 characters of stored JSON), 78 identical, 0 differ
specpga seed 7: 78 paired fields compared (36830 characters of stored JSON), 78 identical, 0 differ
specpga seed 8: 78 paired fields compared (37185 characters of stored JSON), 78 identical, 0 differ
specpga seed 9: 78 paired fields compared (37383 characters of stored JSON), 78 identical, 0 differ
RESULT: identical in every compared field
```
With M3.5's Cell 6b (seeds 0 to 4), all 10 old-gene seeds of both presets equal the stored runs.

## 7. Results

Means over seeds 0 to 9 of the reported designs, 240 default problem, defaults, toybwr 2.1.0, provisional loadings:

| Setting | F_ref mean (sd) | EFPD | cost (M$) | PBPR mean | PBPR max | PBPR > 1.0 | SDM (Δk) | A share, gen 0 | A share, reported | Paired F_ref difference to the old gene: mean (sd), t, seeds lower |
|---|---|---|---|---|---|---|---|---|---|---|
| `cp`, old gene (`cpga`) | 799.234 (0.310) | 486 | 24.94 | 1.005 | 1.027 | 6 of 10 | 0.045 | 0.501 | 0.495 | — |
| `cp`, v4 loading gene | 798.664 (1.098) | 662 | 26.87 | 1.083 | 1.191 | 8 of 10 | 0.021 | 0.857 | 0.867 | −0.570 (0.960), t = −1.88, 6 of 10 |
| `cp`, even-draw loading gene | 799.291 (0.354) | 489 | 25.08 | 1.003 | 1.037 | 5 of 10 | 0.046 | 0.507 | 0.471 | +0.056 (0.451), **t = +0.40**, 3 of 10 |
| `cp+spe`, old gene (`specpga`) | 800.053 (0.587) | 766 | 28.02 | 1.041 | 1.103 | 7 of 10 | 0.015 | 1.000 | 0.986 | — |
| `cp+spe`, v4 loading gene | 800.030 (0.818) | 768 | 28.09 | 1.039 | 1.111 | 8 of 10 | 0.017 | 1.000 | 0.913 | −0.023 (0.923), t = −0.08, 5 of 10 |
| `cp+spe`, even-draw loading gene | 800.030 (0.818) | 768 | 28.09 | 1.039 | 1.111 | 8 of 10 | 0.017 | 1.000 | 0.913 | −0.023 (0.923), t = −0.08, 5 of 10 (identical to the v4 loading gene) |

Other results:

| Question | Result |
|---|---|
| Even draw, shares and stream (Cell 3) | Every pickable type gets 1/k of the locations within 5 standard errors (k = 2, 20, 12, 1); the random stream after the draw is the same as after the uniform draw; an unpickable type is never drawn; every drawn pair snaps to its own type |
| Short runs (Cell 4) | 7 of 7 pass. `cp` generation 0 holds all 20 (S1) and 12 (S2) types; the `random` debut's newcomers hold all of them; on `["E45G4"]` the even draw and the v4 loading gene give the same design |
| Reuse (Cell 5) | M3.5's seed 0 of `cp_old` and `cp_loading` reproduced at `05c22ab` (only folder, seed list, commit, time differ), so M3.5's seeds 0 to 4 are reused |
| `cp+spe` at the defaults (Cell 5) | Even and v4 loading genes give identical runs (all 10 seeds), as expected: generation 0 is the frozen A and the default debut is `mutated` |
| Old gene against stored runs (Cell 6b) | `cpga` seeds 0 and 5 to 9, `specpga` seeds 5 to 9 identical in every compared field |
| **Decision rule** | Even-draw `cp` minus old-gene `cp`: t = +0.40 on 9 degrees of freedom, above −2.26. **Option A holds** |

Sanity checks:
- The even draw's generation-0 share of A (0.507) matches the old gene's (0.501) and the expected 0.5.
- The v4 loading gene's share (0.857) matches M3.5 (0.857) and the geometric share of 0.854 (CALC-M3.5-LOADING-GENE Cell 5b).
- The old-gene runs equal the stored runs.
- All 60 reported designs are valid.
- With 10 seeds the v4 loading gene's gap to the old gene for `cp` is −0.57 (t = −1.88), smaller than M3.5's 5-seed estimate (−0.92, t = −2.53): seeds 5 to 9 add two lower and three higher.

## 8. Conclusions

1. **The even first-generation draw removes the loading gene's bias on the default problem.** Generation 0 is half A (0.507), as with the old gene (0.501), against 0.857 for the v4 loading gene. The reported `cp` designs then look like the old gene's: EFPD 489 against 486, cost 25.1 against 24.9 M$, PBPR at most 1.04 against 1.03, SDM 0.046 against 0.045, A share 47 % against 50 %.
2. **Decision rule: proceed with option A.** For `cp`, the even-draw gene's paired F_ref difference to the old gene is +0.06 (sd 0.45; t = +0.40 on 9 degrees of freedom), well above −2.26. It is lower in 3 of 10 seeds. Option B (the old gene without a selection) is not needed on this evidence.
3. **`cp+spe` at the defaults does not change.** It starts every fresh location at the frozen design A and the default debut is `mutated`, so the first draw is never used. Its runs are identical to the v4 loading gene's, and within noise of the old gene (−0.02, t = −0.08).
4. **The draw works on selections** (S1, S2, one type) and in the SPE `random` debut. It uses the same random numbers as the uniform draw, so the rest of a run's random stream is the same.
5. **For the product (M4.2b, option A):** the change is small and local: one function in `ssga/cpga.py` and the list of pickable types in `gatool/fuel.py`. The Architect must write it into technical v5 and delta Section 3.4 item 2, and decide how it is named and recorded (F-0086). The presets keep the old gene and are unaffected.
6. **Limits:** one core (240), toybwr 2.1.0, provisional loadings, 10 seeds. `cp.mutation = gaussian` still steps on the library-wide scale and was not tested (F-0086). No result here enters the report.

## 9. How to reproduce

- Environment: Python 3.13.18, numpy 2.5.3, Linux, the cloud session's machine (4 cores; 2 worker processes used). No other dependency.
- Code: the worktree `/home/user/gatool-proto/m3.5` on local branch `proto/m3.5` (not pushed): product code and scripts at `05c22ab`, outputs and the driver fix at `eedf5f4`. M3.5's outputs in `proto_out35/genecmp/` (committed at `a8863f9`) must be present, because seeds 0 to 4 of four configurations are read from there.
- Run all cells in order, from the worktree root:
  ```bash
  $ nohup bash proto/m35b_rerun_all.sh > /tmp/m35b_rerun.log 2>&1 &      # about 70 min, 2 worker processes
  ```
  It removes and rewrites `proto_out35b/` (keep a copy of `proto_out35b/logs/` if needed). Expected: every output above equal, apart from run times, the run files' `git_commit` and `time_s`.
- Cell by cell: the commands in each cell, with `PYTHONPATH=.`, `PYTHONDONTWRITEBYTECODE=1` and `OMP_NUM_THREADS=OPENBLAS_NUM_THREADS=MKL_NUM_THREADS=NUMEXPR_NUM_THREADS=1`.
- QA's rerun of `cp` seed 0 (plan v6), about 2 minutes on one process:
  ```bash
  $ PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -m gatool run \
      proto/data/loadings_provisional.toml --variant cp --set cp.fresh_gene=loading_even --seeds 0 --out /tmp/m35b_qa
  ```
  Expected: the reported design of `proto_out35b/genecmp/cp_even/run_seed0.json` (F_ref 799.425, EFPD 479.6, cost 25.10, PBPR 0.9963, SDM +0.04677, 21 fresh: A 10, B 11).
- Tests (logs in `proto_out35b/logs/`): `python3 -m pytest -q -p no:cacheprovider --ignore=tests/gatool tests` (275 passed, 1 skipped); `python3 -m pytest -q -p no:cacheprovider --deselect tests/gatool/test_wiring.py::test_workers_same_result tests/gatool` (68 passed, 3 skipped, 24 failed: the same 24 tests as at M3.5, for the reasons build note M3.5 gives). I checked the QA command above on 2026-12-09: its reported design and history equal the rerun's.
