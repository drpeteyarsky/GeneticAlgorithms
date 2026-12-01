# The Correlated Phenotype Genetic Algorithm on the Toy BWR Model: Prototype and Comparison with the Reference GA

## 1. Summary

The purpose of the current work is to build the correlated phenotype genetic algorithm (CPGA) that the specification in [spec.md](spec.md) describes, and to compare it with the reference GA [2] on the 240-bundle toy boiling water reactor (BWR) core by the equilibrium cycle that each GA converges on and by how the fitness changes with generation number.  The CPGA stores, for every quarter-core location, the polar move of the bundle in that location at the end of cycle (EOC) and the uranium and gadolinia loading of the fresh bundle loaded there if the location is left empty.  A decoder snaps these values onto real core locations and onto the two fresh designs (A and B), and writes the snapped values back into the genome, so that the genes of every individual match its phenotype.  Both GAs use the same fitness function, weights and F0, the same roulette selection, one elite, a hall of fame of five, 75 individuals for 75 generations, and the same crossover and mutation probabilities, so that the main difference is how the genome encodes the shuffle and the fresh loading.

The developers built the CPGA with the quick-dev process, and an independent check, run by an agent that did not build the code, reran everything from the instructions alone and found that every core requirement passes (verdict: works).  Over five seeds, the CPGA reaches a higher best fitness than the reference GA in every seed (mean 800.72 against 799.27), and it reaches a fitness of 799 in approximately 180 to 250 evaluations in four of the five seeds, against 1,100 to 4,000 for the reference GA, which does not reach it at all in one seed.  The CPGA's best designs meet the peak bundle power ratio (PBPR) and shutdown margin (SDM) limits and reach 600 to 764 effective full-power days (EFPD), against 438 to 520 EFPD for the reference GA.

However, the CPGA reaches these designs with approximately 28 fresh bundles per quarter core, against 20 for the reference GA, at a fresh-fuel cost of 32.5 to 34.5 M$ against approximately 24 M$.  The reference GA's batch sizes are held near 20/20/20 by its fixed regions and its batch-map repair, while the CPGA's batch sizes are free to float, and the fitness weights of [1] make fresh fuel cheap relative to cycle length and criticality.  Therefore, while the CPGA clearly finds better-scoring designs faster, part of its advantage in fitness comes from the larger batch sizes that its encoding allows, not only from the correlation between gene value and phenotype.  The locality measurements give cleaner evidence for the CPGA idea: for the same number of changed core locations, a CPGA child changes the fitness by roughly half as much as a reference GA child, and the CPGA's crossed children move closer to their parents as the population converges, as Pete expected.

## 2. Implementation

### 2.1 Genome, Decoder and Write-Back

The CPGA is one module, `ssga/cpga.py`, which imports the evaluation and the fitness from `ssga/reference_ga.py`, so that the fitness is identical.  Each of the 60 quarter-core locations carries a gene (Δr, Δθ, u, d), and the genome carries one global gene, D_max, with a freeze flag.  The decoder follows Section 4 of the specification: bundles are placed in order of decreasing EOC k-infinity (k-inf) of the common reference state; targets are folded into the quarter core by mirror reflection; a bundle is discharged after its third cycle, when its target lies off the core, or (for a bundle finishing its second cycle) when the nearest allowed location is more than D_max from its target; the 8 Region 0 locations are reserved for fresh fuel; and inside the periphery a burned bundle may not take a location that shares a face with a once-burned bundle.  Chains longer than three locations and closed loops are then repaired.  Every empty location receives the fresh design (A or B) nearest its (u, d) gene.

After decoding, the expressed genes are written back (Section 4.6 of the specification): each moved bundle's (Δr, Δθ) becomes the exact displacement to its snapped location, and each fresh location's (u, d) becomes the values of the design it received.  Re-decoding a written-back genome gives the same loading; the tests confirm this on 200 random genomes and on the best genome of every run.

### 2.2 Operators

Crossover blends the two parents with one weight per mating, drawn uniformly between 0 and 1, and applies it to every number of every gene.  Mutation perturbs one expressed part of one gene (a move, a fresh design at a fresh location, or D_max when it is unfrozen) by a Gaussian step, and never changes an unexpressed part; the independent check confirmed this on 6,000 mutations.  The initial moves are drawn with Δr between −3 and +3 pitches, as the specification requires.

### 2.3 Details the Specification Left Open

The developers made the following choices where the specification did not fix a detail; the full list is in `evidence/decisions.md` of the quick-dev bundle:

1. The reference pattern is cycle 1 of the 8 cycles, and the fitness uses cycle 8, as in the reference GA.  Bundles from the reference state can reach their third cycle in cycles 2 and 3; such a bundle is discharged regardless of the map, and its location receives fresh fuel.  From cycle 4 onward, every cycle follows the genome's map with no exception.
2. A target lies inside the core if it falls inside the square of a fuel node of the quarter core.
3. The evaluation cache and the hall of fame are keyed by phenotype, so two genomes that differ only in unexpressed genes share one evaluation.  Therefore, an "evaluation" for the CPGA is a distinct phenotype, while for the reference GA it is a distinct genome, as in that GA's own count.
4. The locality of a child is measured as the number of locations whose equilibrium contents (batch, plus the fresh design or the source location) differ from those of the nearer parent, together with the change in fitness relative to that parent.

## 3. Results

### 3.1 Converged Equilibrium Cycles

Table 1 compares the best design of each seed in the last (eighth) cycle.  Every best design of both GAs meets the PBPR limit (PBPR ≤ 1.0, except reference seed 2 at 1.010) and the SDM limit.  The CPGA's best designs hold the rodded k-effective closer to 1.0 through the cycle (the k-eff penalty is −0.01 to −0.33, against −0.90 to −1.61 for the reference GA) and run longer, which is where nearly all of their fitness advantage comes from; their cost penalty is larger by approximately 0.07.

**Table 1.** Best design of each seed, cycle 8 (D_max frozen at 2 pitches for the CPGA).

| Seed | GA | F | EFPD | PBPR | SDM | Cost (M$) | Fresh (A/B) | Once | Twice |
|---|---|---|---|---|---|---|---|---|---|
| 0 | CPGA | 800.686 | 653.9 | 0.998 | +0.0146 | 34.3 | 29 (12/17) | 22 | 9 |
| 0 | Reference | 798.935 | 437.8 | 0.977 | +0.0105 | 23.8 | 20 (9/11) | 20 | 20 |
| 1 | CPGA | 800.985 | 764.2 | 0.963 | +0.0101 | 34.0 | 28 (16/12) | 25 | 7 |
| 1 | Reference | 799.212 | 456.4 | 0.991 | +0.0139 | 24.2 | 20 (11/9) | 20 | 20 |
| 2 | CPGA | 800.920 | 723.7 | 0.984 | +0.0107 | 34.1 | 29 (11/18) | 26 | 5 |
| 2 | Reference | 799.493 | 519.8 | 1.010 | +0.0206 | 25.3 | 21 (11/10) | 21 | 18 |
| 3 | CPGA | 800.590 | 634.9 | 0.991 | +0.0152 | 34.5 | 29 (13/16) | 18 | 13 |
| 3 | Reference | 799.021 | 442.7 | 0.989 | +0.0148 | 24.0 | 20 (10/10) | 20 | 20 |
| 4 | CPGA | 800.411 | 599.6 | 0.979 | +0.0215 | 32.5 | 27 (14/13) | 21 | 12 |
| 4 | Reference | 799.703 | 505.0 | 0.970 | +0.0121 | 24.6 | 20 (13/7) | 20 | 20 |

The CPGA's equilibrium cycles have a different structure from the reference GA's.  The CPGA loads approximately 28 fresh bundles, 18 to 26 once-burned bundles and only 5 to 13 twice-burned bundles, so that many bundles are discharged after two cycles; the reference GA loads 20 of each batch.  The CPGA also places some twice-burned bundles in the interior and some fresh bundles on the periphery, because the CPGA does not enforce the reference GA's twice-burned periphery (Region 2).  The loading maps of every seed are in `results/cpga/comparison/comparison.txt`, and Figure 2 shows the best design's fresh count by generation.

![Figure 2](figures/cpga_fresh_by_generation.png)

**Figure 2.** Fresh count of the CPGA's best design against generation, D_max frozen at 2 pitches.

The CPGA's best designs settle more slowly than the reference GA's, because cycle 1 is the reference pattern and its bundles leave the core only by cycle 4.  The change in beginning-of-cycle (BOC) exposure between cycles 7 and 8 is 0.010 to 0.379 GWd/t for the CPGA, against 0.016 to 0.061 GWd/t for the reference GA.  However, when the best designs are run on to 24 cycles with the same map, their fitness changes by at most 0.0045 and their cycle length by at most 0.8 EFPD, so that the scores are settled.  Pete chose to keep 8 cycles for both GAs and to report this residual.

### 3.2 Fitness Against Generation

Figure 1 shows the best and mean fitness against generation, averaged over the five seeds.  The CPGA starts far lower (best 468 at generation 0, against 797 for the reference GA), because random polar moves give poor loadings, but it passes the reference GA's final best fitness by generation 5 and reaches 800.2 by generation 10.  The reference GA improves slowly from 796.6 to 799.3 over the 75 generations.  Table 2 gives the number of evaluations needed to reach three target fitness values.

![Figure 1](figures/fitness_vs_generation.png)

**Figure 1.** Best and mean fitness against generation, CPGA and reference GA (mean over seeds 0 to 4).

**Table 2.** Evaluations (generation in brackets) to reach a target fitness; "–" means not reached in 75 generations.

| Seed | CPGA F ≥ 799 | Reference F ≥ 799 | CPGA F ≥ 799.27 | Reference F ≥ 799.27 | CPGA F ≥ 800 | Reference F ≥ 800 |
|---|---|---|---|---|---|---|
| 0 | 181 (2) | – | 181 (2) | – | 181 (2) | – |
| 1 | 185 (2) | 2356 (38) | 185 (2) | – | 185 (2) | – |
| 2 | 237 (3) | 1135 (17) | 237 (3) | 1390 (21) | 237 (3) | – |
| 3 | 245 (3) | 3981 (65) | 245 (3) | – | 300 (4) | – |
| 4 | 1057 (25) | 1295 (20) | 1317 (35) | 2213 (35) | 1942 (62) | – |

One CPGA run takes 48 to 63 s, against 64 to 67 s for the reference GA, on one processor core.

### 3.3 Locality

Table 3 compares how much the fitness changes for a given change in the core.  For children that differ from the nearer parent in one or two locations, the median change in fitness is 0.54 for the CPGA and 1.16 for the reference GA, and the CPGA has the smaller median change at every distance up to 10 locations.  The rank correlation between the number of changed locations and the change in fitness, for crossed children, is 0.75 to 0.91 for the CPGA and 0.40 to 0.51 for the reference GA.  Therefore, the CPGA's encoding has the higher locality that the idea relies on.

**Table 3.** Median |ΔF| of a child relative to its nearer parent, by the number of locations whose contents changed (all generations and seeds).

| Locations changed | CPGA median \|ΔF\| | Reference median \|ΔF\| |
|---|---|---|
| 1–2 | 0.54 | 1.16 |
| 3–5 | 1.26 | 1.72 |
| 6–10 | 2.12 | 2.55 |
| 11–20 | 5.48 | 3.46 |
| 21–60 | 77.9 | 6.70 |

The sounding board was concerned that the sequential snap would cascade, so that a small change in one gene moves many bundles.  The results show cascades early in the run and show them fading as the population converges, as Pete expected.  The median number of changed locations for a CPGA crossed child falls from 12 in generations 1 to 15 to 1 in generations 61 to 75, and the rank correlation rises from 0.75 to 0.91 over the same generations.  The reference GA's crossed children fall from 17 to 9 changed locations, and its rank correlation stays between 0.40 and 0.51.

### 3.4 D_max

With D_max frozen at 2 pitches, the best designs end with 27 to 29 fresh bundles, with little spread between seeds and not near the reference GA's 20.  By the freeze rule of the specification, this calls for unfreezing D_max.  Therefore, the developers also ran the CPGA with D_max evolving between 0.5 and 4 pitches (Table 4).  The best genome's D_max settles within approximately 10 generations at 2.3 to 3.1 pitches, but the best designs still end with 27 to 29 fresh bundles, and the mean best fitness is 800.56, against 800.72 with D_max frozen.  A sweep of the frozen value on seed 0 gives 30, 30, 29, 26 and 28 fresh bundles for D_max of 0.5, 1, 2, 3 and 4 pitches.  Therefore, D_max is not the main control of the batch size: the three-cycle limit, the off-core discharges and the Region 0 reservation set the fresh count near 28 whatever D_max is.

**Table 4.** Unfrozen D_max arm, best design of each seed.

| Seed | F | EFPD | Fresh | Final D_max (pitches) | F, D_max frozen at 2 |
|---|---|---|---|---|---|
| 0 | 800.730 | 661.8 | 29 | 2.33 | 800.686 |
| 1 | 800.506 | 617.4 | 28 | 2.95 | 800.985 |
| 2 | 800.517 | 620.7 | 28 | 3.14 | 800.920 |
| 3 | 800.507 | 618.0 | 28 | 2.81 | 800.590 |
| 4 | 800.524 | 621.8 | 27 | 3.06 | 800.411 |

### 3.5 Other Observations

1. **Mutation is mostly silent.**  66% to 72% of the CPGA's mutation-only children are identical to their parent, because a step of 1 pitch or 15° usually snaps back to the same location once the genes are written back.  Therefore, the CPGA's search is driven mostly by crossover.  Larger mutation steps, or a mutation that moves a bundle to a neighboring location directly, would make mutation useful.
2. **Unexpressed genes are expressed often.**  31% to 45% of CPGA children express, in at least one location, a fresh design that neither parent expressed.  With only designs A and B, the effect of a stale design is limited, but this drift concern, which Pete asked to be noted, will matter more with a larger library of fresh designs.
3. **Checkerboard.**  The best designs have 0 to 4 face-adjacent pairs of once-burned bundles in the interior, and the decoder fell back to the nearest free location (ignoring the adjacency rule) up to 10 times per best design.

## 4. Independent Check

The checking agent planned its checks from the success test before it reran anything, reran the whole prototype from the instructions alone in a fresh copy, and ran every check itself.  In the first round, it found that the CPGA follows the specification's genome, decoder and write-back rules (S1), uses the reference GA's fitness and settings (S2), and produces the comparisons Pete asked for (S4), but that 4 of the 5 best designs missed the original settling test of 0.1 GWd/t between cycles 7 and 8 (S3).  Pete chose to keep 8 cycles for both GAs and to judge settling by whether the scores change when the designs are run on to 24 cycles.  In the second round, after this change and the addition of the unfrozen D_max arm, every core requirement passed and the verdict was "works."  Each best design changes its fitness by at most 0.0045 and its cycle length by at most 0.78 EFPD between 8 and 24 cycles.  The second round also found that, in the unfrozen arm, the saved best genome and the history's best D_max can be different genomes with the same loading (D_max 3.057 and 3.061 for seed 4), because D_max is not part of the phenotype; this does not affect any result.

## 5. Limitations

1. **The comparison does not isolate the encoding.**  The CPGA changes the encoding, the crossover, the mutation and the expert-knowledge rules together, and its batch sizes float freely while the reference GA's stay near 20/20/20.  Under the paper's weights, fresh fuel is cheap relative to cycle length and criticality, so part of the CPGA's fitness advantage comes from loading more fresh fuel.  A comparison at matched batch sizes, or with a cost weight that makes the extra fresh fuel expensive, would separate the effect of the encoding from the effect of the batch sizes.
2. **Different counting of evaluations.**  The CPGA counts distinct phenotypes, and the reference GA counts distinct genomes, which may include genomes with the same loading.  This favors the CPGA in Table 2 to an unknown degree.
3. **Single reference state.**  The snap order and the reference ages come from one common reference state, not from the equilibrium state of each genome.
4. **Two fresh designs.**  With only A and B, the fresh-design genes have little room to show the benefit of the correlated encoding.
5. **Five seeds.**  The differences in best fitness between the GAs are consistent across all five seeds, but five seeds are too few for a statistical claim about the size of the difference.
6. **Prototype quality.**  The code is a proof of concept; its shortcuts (hard-coded seeds and target levels in the comparison scripts, raw errors on missing files, and others) are listed in the quick-dev bundle's README.

## 6. Conclusions and Future Work

The CPGA works as specified, converges on settled equilibrium cycles, and finds designs that score higher than the reference GA's in every seed, with far fewer evaluations.  Its encoding also shows the higher locality that motivated it, and that locality improves as the population converges.  However, the CPGA's best designs load approximately 40% more fresh fuel than the reference GA's, and the paper's fitness weights reward this, so the fitness comparison alone overstates what the encoding contributes.  Future work will compare the two GAs at matched batch sizes or with a heavier cost weight, give mutation steps large enough to change the loading, repeat the comparison with larger libraries of fresh designs given equally to both GAs, and then carry the better encoding into the sexual-selection GA.

## 7. Files

| Path | Content |
|---|---|
| `ssga/cpga.py` | The CPGA: genome, decoder, write-back, operators and GA |
| `ssga/pairlog.py` | Parent-child logger used for the locality measures |
| `ssga/reference_ga.py` | Reference GA, with an optional `hook` argument for the logger (default results unchanged) |
| `benchmarks/run_cpga.py` | Command-line runs of the CPGA (`--unfreeze`, `--dmax`, `--seeds`) |
| `tests/test_cpga.py` | Tests of the decoder rules, write-back, mutation and hooks |
| `results/cpga/` | Run reports and parent-child logs (frozen D_max), `unfrozen/`, `dmax-sweep/`, `reference-ga/` (the reference GA rerun with the logger; identical results) and `comparison/` |
| `docs/cpga/figures/` | Figures of this report |
| `.quickdev/cpga/bundle/` | The quick-dev bundle: mission note, PoC report, README, evidence and check logs |

## References

1. Mueterthies et al., "Design of BWR Equilibrium Cycles Using GAs with PARCS and Neural Network Surrogates," Nuclear Technology (2026).
2. [Reference GA report](../reference-optimizer/report.md).
3. [CPGA specification](spec.md).
