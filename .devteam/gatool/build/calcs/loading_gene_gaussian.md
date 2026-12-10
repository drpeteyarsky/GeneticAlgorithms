---
id: CALC-M4.2b-LOADING-GENE-GAUSSIAN
type: calc-notebook
author_role: engineer
milestone: M4.2b
version: 1
status: draft
owner: team
inputs: [PLAN-MS-001 v7, SPEC-TECH-001 v6 (Section 3.2 R13, Section 4 row M4.2b), SPEC-REV3-DELTA v6 (Section 3.4 items 2 to 4), F-0086, CALC-M3.5b-LOADING-GENE-DRAW, CALC-M3.5-LOADING-GENE (Cell 5b), gatool at eb8ba5c, toybwr 2.2.0 (repo, toybwr commit 576c314)]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer]
---
# Calculation notebook: does the Gaussian mutation bring back the loading gene's A bias? (M4.2b information check)

Format: Markdown with fenced code blocks (Jupyter is not installed; house standard B0.2 item 4). Each "Code" block is a cell; each "Output" block is what it printed in my clean run from commit `eb8ba5c` (no uncommitted change under `gatool/`, `ssga/`, `toybwr/`), 2026-12-09.

## 1. Header

| Field | Value |
|---|---|
| id | CALC-M4.2b-LOADING-GENE-GAUSSIAN (`build/calcs/loading_gene_gaussian.md`) |
| purpose | Information check of F-0086 item 5: with `cp.mutation = gaussian`, do `cp`'s reported designs lean to fuel type A on the 240 default problem? |
| supports | Milestone M4.2b (PLAN-MS-001 v7; technical v6 Section 4, row M4.2b); F-0086 item 5; plan v7 risk 3a |
| toybwr | 2.2.0 in the repository (`toybwr/` of release commit 576c314); the data file's own loadings |
| code | gatool at `eb8ba5c` on `claude/project-thread-7dl3lh` |
| author | Engineer (dispatch D-0006 F) |
| version | 1 |
| change note | First version. |

## 2. Purpose

Decision #17 made the loading gene the CP default, with an even first-generation draw: generation 0 picks each fresh location's type evenly among the pickable fresh types. That draw removed the bias that the library-wide scale gave the first generation (0.857 A with the v4 draw, 0.507 with the even draw; CALC-M3.5b-LOADING-GENE-DRAW). The draw fixes only generation 0. With the non-default Gaussian mutation (`cp.mutation = gaussian`), each fresh step has a standard deviation of `cp.sig_fresh` = 0.25 times the library-wide range of each loading. F-0086 item 5 asked whether these steps bring the bias back.

The question: with `cp` at the defaults except `cp.mutation = gaussian`, seeds 0 to 4, on the 240 default problem, what share of the fresh locations of the reported designs hold type A? Plan v7 (risk 3a) and the M4.2b row ask for a finding to the Team Lead if the share is above 0.7.

Terms:
- **Loading gene:** the CP fresh gene whose two values per location are the assembly's U-235 and Gd2O3 loadings, kg per metre of active height (`cp.fresh_gene = "loading"`, the default).
- **Library-wide scale:** each loading is scaled by its minimum and maximum over every fuel type of the data file (technical R13), here U-235 1.700787 to 2.314961 kg/m and Gd2O3 0 to 0.607922 kg/m.
- **Snap:** the decoder gives each fresh location the fresh type nearest to its two gene values in the scaled space (technical R10).
- **Gaussian fresh step:** `cpga.mutate` on a fresh part adds Normal(0, `sig_fresh` × (hi − lo)) to each value and clips it to [lo, hi].
- **Share of A:** the number of fresh locations of type A in the reported designs divided by the number of fresh locations, pooled over the seeds.
- **F_ref, EFPD, PBPR, SDM:** the reference figure of merit, the cycle length in effective full-power days, the peak bundle power ratio as a share of its limit, and the shutdown margin (Δk).

## 3. Inputs and sources

| Name | Value | Units | Source | Why chosen |
|---|---|---|---|---|
| Problem | 240 default problem (fresh types A, B) | — | toybwr 2.2.0 released data file | As the task asks |
| A loadings | 1.984252 U-235, 0.245299 Gd2O3 | kg/m | data file records (technical [B7] (d)) | The gene's values |
| B loadings | 1.700787 U-235, 0.11349 Gd2O3 | kg/m | data file records | The gene's values |
| Bounds | U-235 1.700787 to 2.314961; Gd2O3 0 to 0.607922 | kg/m | library-wide minimum and maximum (R13) | The gene's scale |
| `cp.mutation` | gaussian | — | F-0086 item 5 | The setting under test |
| `cp.sig_fresh` | 0.25 | of the range | default (spec Table 8) | Default |
| Other settings | defaults; the Gaussian step replaces the default never-silent step | — | `gatool/settings.py` DEFAULTS | As the task asks |
| Seeds | 0 to 4 | — | F-0086 item 5, M4.2b row | As the task asks |
| Threshold | 0.7 | share | plan v7 risk 3a, M4.2b row | Given |
| Reference shares | old gene 0.495; v4 loading gene 0.867; even-draw loading gene 0.471 (never-silent mutation, seeds 0 to 9, reported designs) | share | CALC-M3.5b-LOADING-GENE-DRAW, summary table | For comparison only (toybwr 2.1.0 with provisional loadings; M4.2b's default `cp` seed 0 on 2.2.0 reproduces its `cp_even` seed 0, build note M4.2b) |

## 4. Assumptions and limitations

1. **Five seeds.** The share per seed scatters (0.36 to 0.57 below), so the pooled share has a sampling error of a few hundredths; it is an information check against a threshold of 0.7, not a test of equality with 0.5.
2. **The 240 default problem only** (two fresh types). Selections with more types are not covered.
3. **Reported designs only.** The share in later generations' populations is not measured; the Monte Carlo of Cell 3 describes one step, not the GA's selection.
4. **Cell 3's step model** reproduces `cpga.mutate`'s fresh step (same standard deviations and clipping) and the product's snap; it does not include the decoder's choice of which locations are fresh.

## 5. Method

1. **Cell 1:** run `cp` with `cp.mutation = gaussian`, seeds 0 to 4, 2 workers, with the product's command line.
2. **Cell 2:** read the five run files; for each seed list the reported design's F_ref, EFPD, cost, PBPR, SDM and fresh counts by type; pool the A counts and the fresh counts; compare the pooled share with 0.7.
3. **Cell 3:** explain the result: from A's and from B's loadings, draw 10^6 Gaussian fresh steps as `cpga.mutate` does and snap them with the product's layout; the share of steps that change the type, from each side. If the steps from B to A were much more likely than from A to B, mutation alone would push the population toward A.

## 6. Cells

### Cell 1: the runs

Code (from the repository root, `/home/user/GeneticAlgorithms`, at `eb8ba5c`):
```bash
python3 -m gatool run --variant cp --set cp.mutation=gaussian --seeds 0,1,2,3,4 --workers 2 --out /tmp/m42b/clean/gauss
```
Output (the two warnings of `summary.txt`; wall time 362 s):
```
warning W1: cp has no stored results on this core (bwr-toy-2.2.0+data.ad4809074f80, cp.fresh_gene = loading)
warning W3: differs from the verified/preset configuration in cp.mutation: results are not comparable with the verified baseline without a rerun of it
```
W1 is expected (the loading gene has no stored results; technical Section 8, item 4) and W3 names the one change from the defaults.

### Cell 2: the share of A in the reported designs

The script reads the run files and pools the counts. It checks that the per-type counts add up to each design's fresh count.

Code (`gauss_share.py`; run as `python3 -I gauss_share.py /tmp/m42b/clean/gauss 0 1 2 3 4`):
```python
"""Share of type A among the fresh locations of the reported designs of a gatool run folder.

Usage: python3 -I gauss_share.py <run folder> <seed> [<seed> ...]
Prints one row per seed (F_ref, EFPD, cost, PBPR, SDM, fresh counts by type, A share) and the pooled share
over the seeds (sum of A counts / sum of fresh counts), with the 0.7 threshold of F-0086 item 5.
Raises SystemExit if a run file is missing or its counts do not add up."""
import json
import sys

folder, seeds = sys.argv[1], [int(s) for s in sys.argv[2:]]
n_a = n_f = 0
print("seed   F_ref     EFPD   cost   PBPR    SDM      fresh by type        A share  valid")
for k in seeds:
    with open(f"{folder}/run_seed{k}.json") as f:
        rec = json.load(f)
    d = rec["reported"]
    by = d["n_fresh_by_type"]
    if sum(by.values()) != d["n_fresh"]:
        sys.exit(f"seed {k}: per-type counts {by} do not add up to n_fresh {d['n_fresh']}")
    n_a += by["A"]
    n_f += d["n_fresh"]
    print(f"{k:4d}  {d['F_ref']:8.3f}  {d['L_efpd']:6.1f}  {d['cost']:5.2f}  {d['pbpr']:.4f}  {d['sdm']:+.4f}  "
          f"{str(by):20s}  {by['A'] / d['n_fresh']:.3f}    {d['valid']}")
cfg = rec["config"]
print(f"pooled A share {n_a}/{n_f} = {n_a / n_f:.3f}; threshold 0.7: {'above' if n_a / n_f > 0.7 else 'not above'}")
print(f"gene {cfg['fuel']['gene']['kind']}, mutation {cfg['cp']['mutation']}, model {rec['model_version']}, "
      f"git {rec['git_commit']}")
```
Output:
```
seed   F_ref     EFPD   cost   PBPR    SDM      fresh by type        A share  valid
   0   799.453   529.3  26.20  1.0197  +0.0359  {'A': 10, 'B': 12}    0.455    True
   1   799.725   513.1  25.50  0.9994  +0.0503  {'A': 12, 'B': 9}     0.571    True
   2   799.798   523.0  25.30  0.9928  +0.0413  {'A': 11, 'B': 10}    0.524    True
   3   799.583   503.8  25.80  0.9971  +0.0367  {'A': 8, 'B': 14}     0.364    True
   4   798.821   424.7  23.80  0.9784  +0.0531  {'A': 9, 'B': 11}     0.450    True
pooled A share 50/106 = 0.472; threshold 0.7: not above
gene loading, mutation gaussian, model bwr-toy-2.2.0+data.ad4809074f80, git eb8ba5caaf57091b4dfdb20bfc250a25364619dc
```
The same five seeds run earlier from the identical code before the commit gave run files equal to these in every field except `git_commit`, `time_s` and the output folder.

### Cell 3: one Gaussian step from A and from B

The script builds the product's CP layout for this configuration and draws 10^6 steps from each type's loadings, as `cpga.mutate` does for a fresh part, then snaps them.

Code (`gauss_step.py`; run from the repository root as `PYTHONPATH=. python3 gauss_step.py`):
```python
"""Where one Gaussian fresh step lands (cp.mutation = gaussian, the loading gene, 240 default problem).

For a fresh location on type A, and one on type B, draw N steps as ``cpga.mutate`` does for a fresh part
(each value + Normal(0, cp.sig_fresh * (hi - lo)), clipped to [lo, hi]) and snap them with the product's
``cpga.snap_design``.  Prints the share of steps that land on the other type.  Uses gatool's own
configuration and layout, so the bounds, scale and snap are the product's.  Raises AssertionError if the
configuration does not validate."""
import numpy as np

from gatool.fom import make_fitness
from gatool.fuel import build_models
from gatool.genomes import CPGenome
from gatool.settings import resolve, validate
from ssga import cpga as C

N = 1_000_000
cfg, info = resolve({"run": {"variant": "cp"}, "cp": {"mutation": "gaussian"}})
errors, _, _ = validate(cfg, info)
assert not errors, errors
m, m0 = build_models(cfg)
cl = CPGenome(m, cfg, make_fitness(cfg["fom"], m, m0), None, m0).cl
rng = np.random.default_rng(2026)
su, sd = cl.sig_fresh * (cl.u_b[1] - cl.u_b[0]), cl.sig_fresh * (cl.d_b[1] - cl.d_b[0])
print(f"bounds {cl.u_b} {cl.d_b}; step sd {su:.6f} kg/m U-235, {sd:.6f} kg/m Gd2O3 (sig_fresh {cl.sig_fresh})")
for j, t in enumerate(cl.fresh_types):
    u0, d0 = cl.design_ud[j]
    u = np.clip(u0 + rng.normal(0, su, N), *cl.u_b)
    d = np.clip(d0 + rng.normal(0, sd, N), *cl.d_b)
    snapped = C.snap_design(cl, u, d)
    print(f"from {t}: share of steps that change the type {np.mean(snapped != j):.4f}")
```
Output:
```
bounds (1.700787, 2.314961) (0.0, 0.607922); step sd 0.153543 kg/m U-235, 0.151980 kg/m Gd2O3 (sig_fresh 0.25)
from A: share of steps that change the type 0.1480
from B: share of steps that change the type 0.1635
```

## 7. Results

| Quantity | Value | Units |
|---|---|---|
| Share of A in the reported designs, seeds 0 to 4, pooled | **0.472** (50 of 106) | share |
| Share of A per seed | 0.455, 0.571, 0.524, 0.364, 0.450 | share |
| F_ref of the reported designs, mean (sd) | 799.476 (0.390) | — |
| EFPD, mean | 498.8 | EFPD |
| Cost, mean | 25.32 | M$ |
| PBPR, mean and max; designs above 1.0 | 0.9975, 1.0197; 1 of 5 | share of limit |
| SDM, mean | 0.0435 | Δk |
| One Gaussian step changes the type: from A / from B | 0.148 / 0.164 | probability |

Sanity checks:
- Every reported design is valid, and each design's per-type counts add up to its fresh count (Cell 2 checks it).
- The pooled share 0.472 lies with the never-silent even-draw gene's 0.471 and the old gene's 0.495 (CALC-M3.5b-LOADING-GENE-DRAW), and far from the v4 loading gene's 0.867.
- Cell 3's step sizes equal 0.25 × the two library ranges (0.614174 × 0.25 = 0.153543; 0.607922 × 0.25 = 0.151980).
- Cell 3: if mutation alone moved the types, its balance would be 0.164 / (0.148 + 0.164) = 0.52 A. A Gaussian step from B reaches A slightly more often than the reverse, but the difference is small; the bias of the v4 gene came from uniform draws over the whole scaled square (85 % of it snaps to A, CALC-M3.5-LOADING-GENE Cell 5b), not from steps around a type's own values.

## 8. Conclusions

1. **No bias.** With `cp.mutation = gaussian`, A's share of the fresh locations of `cp`'s reported designs is 0.472 over seeds 0 to 4, well below the 0.7 of plan v7's risk 3a. So no finding goes to the Team Lead, and risk 3a does not occur on the 240 default problem.
2. **Why.** After generation 0 every fresh gene sits on a type's own loadings (write-back), and a Gaussian step from there changes the type about as often from A as from B (0.148 against 0.164). The steps do not reproduce the uniform draw that made generation 0 86 % A with the v4 gene.
3. **The designs are like the never-silent ones.** EFPD 499, cost 25.3 M$, PBPR at most 1.02, against 489, 25.1 M$ and 1.04 for the never-silent even-draw gene in M3.5b (10 seeds, toybwr 2.1.0).

## 9. How to reproduce

- Environment: Python 3.13.18, numpy 2.5.3; repository `/home/user/GeneticAlgorithms` at commit `eb8ba5c` (branch `claude/project-thread-7dl3lh`), toybwr 2.2.0 in the repository (`toybwr/` of release commit 576c314). No other dependency.
- Steps, from the repository root:
  1. Cell 1's command (about 6 minutes with 2 workers).
  2. Save Cell 2's code as `gauss_share.py` and run `python3 -I gauss_share.py <out folder> 0 1 2 3 4`.
  3. Save Cell 3's code as `gauss_step.py` and run `PYTHONPATH=. python3 gauss_step.py` (a few seconds).
- The results do not depend on the number of workers (each seed depends only on its configuration and number, S§8.3 item 6).
