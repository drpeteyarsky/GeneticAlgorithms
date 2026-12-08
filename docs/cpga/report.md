# The Correlated Phenotype Genetic Algorithm on the Toy BWR Model: Comparison with the Reference GA on Toy Model 2.0.0

## 1. Summary

The purpose of the current work is to compare the correlated phenotype genetic algorithm (CPGA), which the specification in [spec.md](spec.md) describes, with the reference GA [2] on the 240-bundle toy boiling water reactor (BWR) core, by the equilibrium cycle that each GA converges on and by how the fitness changes with generation number.  The CPGA stores, for every quarter-core location, the polar move of the bundle in that location at the end of cycle (EOC) and the uranium and gadolinia loading of the fresh bundle loaded there if the location is left empty.  A decoder snaps these values onto real core locations and onto the two fresh designs (A and B), and writes the snapped values back into the genome, so that the genes of every individual match its phenotype.  Both GAs use the same fitness function, weights and F0, the same roulette selection, one elite, a hall of fame of five, 75 individuals for 75 generations, and the same crossover and mutation probabilities, so that the main difference is how the genome encodes the shuffle and the fresh loading.

This report replaces the first comparison (PR 10), for two reasons.  First, revision 2 of the specification adds the reference GA's twice-burned periphery to the CPGA: the 12 Region 2 locations of the quarter core [1, Section III.C and Fig. 1] are reserved for bundles entering their third cycle, and once-burned bundles are never discharged.  Second, both GAs are rerun on toy model 2.0.0 (identifier `bwr-toy-2.0.0+data.4b40e548443b`), which has a hot blade worth of 0.22 and re-centered control cells.  Every run, parent-child log and summary file records this identifier, and the comparison script stops if the files carry more than one identifier.  The first comparison's results are kept, labeled "v0" (GA commit 8f65766), in `results/v0/cpga/`, and are not combined with the new results.

With the twice-burned periphery enforced, the CPGA and the reference GA converge on equilibrium cycles of the same structure and nearly the same fitness.  Over five seeds, the mean best fitness is 799.11 for the CPGA and 799.17 for the reference GA, and the mean fresh count is 21.2 for both.  Each GA wins in some seeds: the CPGA has the higher best fitness in seeds 0, 1 and 2, and the reference GA in seeds 3 and 4.  The CPGA climbs faster in the first 20 generations (mean best fitness 799.01 at generation 20, against 798.82), but the reference GA catches up by generation 40 and finishes slightly higher.  Therefore, the large fitness advantage of the v0 comparison (800.72 against 799.27) came mostly from the larger fresh batches that the CPGA could load without the Region 2 rule, as the v0 report suspected, and not from the correlated encoding.  The locality result survives: for a child that differs from its nearer parent in one or two locations, the median change in fitness is 0.08 for the CPGA and 0.95 for the reference GA.

Revision 3 of the specification, which Pete chose after these results, makes every mutation change the loading (Section 3.6).  In the revision 2 runs, 59% to 76% of the CPGA's mutation-only children were identical to their parent.  With the never-silent mutation, none are, and the CPGA keeps improving after generation 20: its mean best fitness rises from 799.11 to 799.27, against 799.17 for the reference GA, and it reaches a fitness of 799 in four of the five seeds, against three for the reference GA.  Sections 3.1 to 3.5 describe the revision 2 runs, which are kept in `results/cpga/rev2-gaussian/`; Section 3.6 describes the revision 3 runs in `results/cpga/`.

## 2. Implementation

### 2.1 Genome, Decoder and Write-Back

The CPGA is one module, `ssga/cpga.py`, which imports the evaluation and the fitness from `ssga/reference_ga.py`, so that the fitness is identical.  Each of the 60 quarter-core locations carries a gene (Δr, Δθ, u, d), and the genome carries one global gene, D_max, with a freeze flag.  The decoder follows Section 4 of the specification.  Bundles are placed in order of decreasing EOC k-infinity (k-inf) of the common reference state, and targets are folded into the quarter core by mirror reflection.  A bundle is discharged after its third cycle; a bundle finishing its second cycle is also discharged when its target lies off the core, or when the nearest allowed location is more than D_max from its target.  A once-burned bundle is never discharged.  The 8 Region 0 locations are reserved for fresh fuel, the 12 Region 2 locations accept only bundles finishing their second cycle, and inside the periphery a burned bundle may not take a location that shares a face with a once-burned bundle.  A Region 2 location left empty after the snap takes the nearest bundle that is due for discharge after its second cycle.  Chains longer than three locations and closed loops are then repaired, and two further repairs keep the equilibrium map consistent with the Region 2 rule (spec Section 4.4).  Every empty location receives the fresh design (A or B) nearest its (u, d) gene.

Because once-burned bundles are never discharged, the number of once-burned bundles equals the number of fresh bundles, which is at least 20 (one third of the quarter core).  Therefore, there are always enough twice-burned bundles to fill Region 2.  The tests confirm the Region 2 and supply rules on the 560- and 764-bundle cores as well, where Region 2 holds 28 and 39 quarter-core locations.

After decoding, the expressed genes are written back (Section 4.6 of the specification).  Each moved bundle's (Δr, Δθ) becomes the exact displacement to its snapped location, and each fresh location's (u, d) becomes the values of the design it received.  A move placed by the Region 2 fill or by a repair is written back in the same way, so that the decode and write-back repeat until the map no longer changes, up to 10 passes.  The stored phenotype is always the decode of the genome's own genes.  For approximately 2% of random genomes, a repair places a once-burned bundle where the snap rules would not place it, and the 10 passes end before the genes reach a fixed point.  The developers record the pass count and a converged flag for every evaluation; the best design of every run converged, within one to four passes.

### 2.2 Operators

Crossover blends the two parents with one weight per mating, drawn uniformly between 0 and 1, and applies it to every number of every gene.  Mutation perturbs one expressed part of one gene (a move, a fresh design at a fresh location, or D_max when it is unfrozen) by a Gaussian step, and never changes an unexpressed part.  The initial moves are drawn with Δr between −3 and +3 pitches, as the specification requires.

### 2.3 Details the Specification Left Open

1. The reference pattern is cycle 1 of the 8 cycles, and the fitness uses cycle 8, as in the reference GA.  Bundles from the reference state can reach their third cycle in cycles 2 and 3; such a bundle is discharged regardless of the map, and its location receives fresh fuel, even in Region 2.  From cycle 4 onward, every cycle follows the genome's map with no exception, and the tests confirm that Region 2 then holds only third-cycle bundles.
2. A target lies inside the core if it falls inside the square of a fuel node of the quarter core.
3. The evaluation cache and the hall of fame are keyed by phenotype, so two genomes that differ only in unexpressed genes share one evaluation.  Therefore, an "evaluation" for the CPGA is a distinct phenotype, while for the reference GA it is a distinct genome, as in that GA's own count.
4. The locality of a child is measured as the number of locations whose equilibrium contents (batch, plus the fresh design or the source location) differ from those of the nearer parent, together with the change in fitness relative to that parent.

## 3. Results

### 3.1 Converged Equilibrium Cycles

Table 1 compares the best design of each seed in the last (eighth) cycle.  Both GAs now load 20 to 24 fresh bundles, and every best design meets the shutdown margin (SDM) limit.  Three CPGA best designs (seeds 2, 3 and 4) and two reference GA best designs (seeds 3 and 4) exceed the peak bundle power ratio (PBPR) limit and pay a penalty for it; the CPGA's seed 3 design pays the largest (−1.38), which is why it has the lowest fitness of all ten designs.  Where the CPGA wins, it does so by holding the rodded k-effective closer to 1.0 through the cycle and by running longer (510 to 514 EFPD in seeds 1 and 2, against 432 to 455 for the reference GA).

**Table 1.** Best design of each seed, cycle 8 (D_max frozen at 2 pitches for the CPGA), toy model 2.0.0.

| Seed | GA | F | EFPD | PBPR | SDM | Cost (M$) | Fresh (A/B) | Once | Twice |
|---|---|---|---|---|---|---|---|---|---|
| 0 | CPGA | 798.894 | 430.4 | 0.997 | +0.0545 | 24.0 | 20 (10/10) | 20 | 20 |
| 0 | Reference | 798.835 | 429.2 | 0.989 | +0.0484 | 24.0 | 20 (10/10) | 20 | 20 |
| 1 | CPGA | 799.683 | 510.5 | 1.000 | +0.0368 | 26.0 | 22 (9/13) | 22 | 16 |
| 1 | Reference | 799.175 | 454.8 | 0.988 | +0.0305 | 24.2 | 20 (11/9) | 20 | 20 |
| 2 | CPGA | 799.583 | 513.7 | 1.007 | +0.0430 | 25.3 | 21 (11/10) | 21 | 18 |
| 2 | Reference | 798.944 | 431.7 | 0.989 | +0.0451 | 24.0 | 20 (10/10) | 20 | 20 |
| 3 | CPGA | 798.445 | 525.0 | 1.069 | +0.0381 | 26.2 | 22 (10/12) | 22 | 16 |
| 3 | Reference | 799.444 | 501.6 | 1.008 | +0.0371 | 28.4 | 24 (10/14) | 18 | 18 |
| 4 | CPGA | 798.924 | 524.7 | 1.045 | +0.0359 | 25.5 | 21 (12/9) | 21 | 18 |
| 4 | Reference | 799.453 | 518.0 | 1.010 | +0.0325 | 26.6 | 22 (12/10) | 19 | 19 |
| Mean | CPGA | 799.106 | 500.8 | 1.024 | +0.0416 | 25.4 | 21.2 | | |
| Mean | Reference | 799.170 | 467.0 | 0.997 | +0.0387 | 25.4 | 21.2 | | |

The equilibrium cycles of the two GAs now have the same structure.  Both place twice-burned bundles on the periphery and a mix of fresh and once-burned bundles in the interior, and both load nearly equal batches.  The CPGA, because it never discharges a once-burned bundle, always loads as many once-burned bundles as fresh ones, and loads 16 to 20 twice-burned bundles.  The loading maps of every seed are in `results/cpga/comparison/comparison.txt`, and Figure 2 shows the best design's fresh count by generation, which stays at 20 to 22 in every seed.

![Figure 2](figures/cpga_fresh_by_generation.png)

**Figure 2.** Fresh count of the CPGA's best design against generation, D_max frozen at 2 pitches.

The CPGA's best designs settle more slowly than the reference GA's, because cycle 1 is the reference pattern and its bundles leave the core only by cycle 4.  The change in beginning-of-cycle (BOC) exposure between cycles 7 and 8 is 0.15 to 0.34 GWd/t for the CPGA, against 0.01 to 0.11 GWd/t for the reference GA.  When the best designs are run on to 24 cycles with the same map, three of the five CPGA designs change their fitness by less than 0.01, and seeds 0 and 2 change it by −0.012 and +0.028.  Every design changes its cycle length by less than 1.3 EFPD, and every reference GA design settles.  Pete chose to keep 8 cycles for both GAs and to report this residual; a change of 0.03 in fitness is small against the differences between seeds, but it is larger than in the v0 comparison (at most 0.0045), because the Region 2 rule now moves more bundles in cycles 2 to 4.

### 3.2 Fitness Against Generation

Figure 1 shows the best and mean fitness against generation, averaged over the five seeds.  Both GAs now start from similar populations (mean best fitness 797.6 for the CPGA and 796.8 for the reference GA at generation 0), because the Region 2 rule and the protection of once-burned bundles turn a random CPGA genome into a reasonable loading.  The CPGA climbs faster in the first 20 generations and reaches a mean best fitness of 799.01 by generation 20, while the reference GA reaches 798.82.  The CPGA then improves little, and the reference GA catches up by generation 40 and finishes at 799.17, against 799.11 for the CPGA.  Table 2 gives the number of evaluations needed to reach two target fitness values; neither GA reaches 800 in any seed.

![Figure 1](figures/fitness_vs_generation.png)

**Figure 1.** Best and mean fitness against generation and against distinct evaluations, CPGA and reference GA (mean over seeds 0 to 4).

**Table 2.** Evaluations (generation in brackets) to reach a target fitness; "–" means not reached in 75 generations.

| Seed | CPGA F ≥ 799 | Reference F ≥ 799 | CPGA F ≥ 799.27 | Reference F ≥ 799.27 |
|---|---|---|---|---|
| 0 | – | – | – | – |
| 1 | 361 (5) | 2292 (37) | 361 (5) | – |
| 2 | 556 (8) | – | 556 (8) | – |
| 3 | – | 2081 (33) | – | 3916 (64) |
| 4 | – | 1232 (19) | – | 2388 (38) |

When the CPGA reaches a target, it reaches it quickly, within 8 generations; when it does not, it stalls.  The reference GA reaches the targets later but more often.  One CPGA run takes 87 to 93 s, against 72 to 78 s for the reference GA, on four processor cores.

### 3.3 Locality

Table 3 compares how much the fitness changes for a given change in the core.  For children that differ from the nearer parent in one or two locations, the median change in fitness is 0.08 for the CPGA and 0.95 for the reference GA, and 58% of such CPGA children change the fitness by less than 0.1, against 10% for the reference GA.  The CPGA has the smaller median change at every distance up to 10 locations.  Therefore, a small change to a CPGA genome is a small change to its fitness, which is the locality that the idea relies on.

**Table 3.** Median |ΔF| of a child relative to its nearer parent, by the number of locations whose contents changed (all generations and seeds).

| Locations changed | CPGA median \|ΔF\| | Reference median \|ΔF\| |
|---|---|---|
| 1–2 | 0.08 | 0.95 |
| 3–5 | 0.54 | 1.52 |
| 6–10 | 1.58 | 1.96 |
| 11–20 | 2.79 | 2.34 |
| 21–60 | 4.44 | 3.25 |

However, crossover gives the CPGA few such small changes.  The median CPGA crossed child differs from its nearer parent in 30 locations in generations 1 to 15 and still in 25 locations in generations 61 to 75, while the reference GA's crossed children fall from 18 to 9 locations.  In the v0 comparison, the CPGA's crossed children fell from 12 changed locations to 1 as the population converged, as Pete expected.  On model 2.0.0 with the Region 2 rule, the population does not converge in this way: a blend of two parents' moves cascades through the snap, the Region 2 fill and the repairs, and changes most of the core.  The rank correlation between the number of changed locations and the change in fitness for crossed children is 0.32 to 0.40 for the CPGA and 0.40 to 0.56 for the reference GA.  This cascading is the most likely reason why the CPGA stalls after its fast start.

### 3.4 D_max

With D_max frozen at 2 pitches, the best designs end with 20 to 22 fresh bundles, which is the reference GA's batch size, so that the freeze rule of the specification does not call for unfreezing D_max.  For comparison with v0, the developers still ran the CPGA with D_max evolving between 0.5 and 4 pitches (Table 4).  The best genome's D_max ends between 1.6 and 2.9 pitches, the fresh count stays at 20 to 22, and the mean best fitness is 799.17, against 799.11 with D_max frozen; the difference between the arms varies in sign from seed to seed.  A sweep of the frozen value on seed 0 gives 22, 21, 20, 20 and 21 fresh bundles for D_max of 0.5, 1, 2, 3 and 4 pitches.  Therefore, as in v0, D_max is not the main control of the batch size; with Region 2 enforced, the batch size is set near 20 by the rule that once-burned bundles stay for a second cycle.

**Table 4.** Unfrozen D_max arm, best design of each seed.

| Seed | F | EFPD | Fresh | Final D_max (pitches) | F, D_max frozen at 2 |
|---|---|---|---|---|---|
| 0 | 799.153 | 452.8 | 20 | 2.86 | 798.894 |
| 1 | 799.171 | 503.8 | 21 | 1.59 | 799.683 |
| 2 | 798.830 | 513.5 | 22 | 1.71 | 799.583 |
| 3 | 798.918 | 437.0 | 20 | 1.70 | 798.445 |
| 4 | 799.770 | 519.8 | 21 | 1.85 | 798.924 |

### 3.5 Other Observations

1. **Mutation is mostly silent (fixed in revision 3, Section 3.6).**  59% to 76% of the CPGA's mutation-only children are identical to their parent, because a step of 1 pitch or 15° usually snaps back to the same location once the genes are written back.  Therefore, the CPGA's search is driven mostly by crossover, which, as Section 3.3 shows, changes most of the core.  Larger mutation steps, or a mutation that moves a bundle to a neighboring location directly, would give the CPGA the small steps that its locality rewards.
2. **Unexpressed genes are expressed often.**  71% to 75% of CPGA children express, in at least one location, a fresh design that neither parent expressed (31% to 45% in v0), because the Region 2 rule and the repairs move more bundles between generations.  With only designs A and B, the effect of a stale design is limited, but this drift concern, which Pete asked to be noted, will matter more with a larger library of fresh designs.
3. **Checkerboard.**  The CPGA's best designs have 4 to 12 face-adjacent pairs of once-burned bundles, more than in v0 (0 to 4), because the repairs that keep Region 2 for third-cycle bundles may place a once-burned bundle without checking its neighbors.

### 3.6 Never-Silent Mutation (Revision 3)

The developers traced the silent mutations to the write-back.  Because every written-back gene sits exactly on a core location or a fresh design, a small step usually snaps back to the same loading.  In a test of 2,000 mutations of 25 genomes, a fresh-design mutation was silent in every trial, because designs A and B sit at opposite corners of the (u, d) box and a step of 0.25 of the range almost never crosses the midpoint between them.  A move was silent in 55% of trials, and still in 41% with a step of 3 pitches and 45°.  Therefore, larger steps alone would not make mutation meaningful.  Pete chose the never-silent mutation of revision 3: a move keeps its small Gaussian step but redraws it until the decoded loading changes (up to 20 draws, then another part), and a fresh-design mutation switches to the other design.

The developers reran the CPGA (D_max frozen at 2 pitches, seeds 0 to 4) on toy model 2.0.0 with this mutation, and compared it with the same reference GA runs as above.  No mutation-only child is now identical to its parent, in any block of generations.  A mutation-only child differs from its parent in a median of 2 to 3 locations (mean 4.8 to 5.5), with a median change in fitness of 0.85 to 1.32; therefore, the mutation is a small but real step.

**Table 5.** Best design of each seed, CPGA with never-silent mutation (revision 3) and the reference GA, toy model 2.0.0.

| Seed | CPGA rev. 3 F | CPGA rev. 2 F | Reference F | CPGA rev. 3 EFPD | CPGA rev. 3 fresh |
|---|---|---|---|---|---|
| 0 | 799.164 | 798.894 | 798.835 | 511.4 | 21 |
| 1 | 799.751 | 799.683 | 799.175 | 517.1 | 22 |
| 2 | 799.361 | 799.583 | 798.944 | 498.9 | 22 |
| 3 | 798.976 | 798.445 | 799.444 | 443.5 | 20 |
| 4 | 799.083 | 798.924 | 799.453 | 465.7 | 20 |
| Mean | 799.267 | 799.106 | 799.170 | 487.3 | 21.0 |

The mean best fitness rises from 799.11 to 799.27, with four of the five seeds improving, and the CPGA now beats the reference GA in three seeds and on the mean.  More importantly, the shape of the fitness curve changes (Figure 3).  With the revision 2 mutation, the CPGA stalled after generation 20; with the never-silent mutation, it climbs a little more slowly at first (798.88 at generation 20) but keeps improving through generation 75, passing the reference GA at generation 40.  The CPGA reaches a fitness of 799 in four of the five seeds (in 511 to 2,381 evaluations) and the reference GA in three.  The difference in mean fitness (0.10) is still smaller than the spread between seeds, so five seeds cannot show that either GA is better at the end of the run.

![Figure 3](figures/fitness_vs_generation_rev3.png)

**Figure 3.** Best and mean fitness against generation and against distinct evaluations, CPGA with never-silent mutation and reference GA (mean over seeds 0 to 4).

The never-silent mutation does not change the crossover cascades of Section 3.3: the median crossed child still differs from its nearer parent in 26 to 31 locations.  Three of the five best designs settle to within 0.01 in fitness between 8 and 24 cycles in revision 2, and two in revision 3 (largest change 0.028).  One run takes 93 to 95 s, about the same as before, because a mutation needs few redraws.

## 4. Limitations

1. **Region 2 is the reference GA's, not the CPGA's own.**  The CPGA borrows the reference GA's twice-burned periphery as a fixed rule.  This makes the two GAs comparable, but it also removes the CPGA's freedom to load fresh fuel at the edge, which the v0 designs used.
2. **Repairs act outside the genes' control.**  The Region 2 fill and the repairs place bundles that the genes did not ask for, and write the result back.  This keeps the genes and the phenotype matched for 98% of genomes, but it also adds cascades to crossover (Section 3.3) and adjacent once-burned pairs (Section 3.5).
3. **Different counting of evaluations.**  The CPGA counts distinct phenotypes, and the reference GA counts distinct genomes, which may include genomes with the same loading.  This favors the CPGA in Table 2 to an unknown degree.
4. **Single reference state.**  The snap order and the reference ages come from one common reference state, not from the equilibrium state of each genome.
5. **Two fresh designs.**  With only A and B, the fresh-design genes have little room to show the benefit of the correlated encoding.
6. **Five seeds.**  The difference in mean best fitness between the GAs (0.06) is smaller than the spread between seeds, so five seeds cannot tell which GA is better at the end of the run.
7. **Settling.**  Two CPGA best designs change their fitness by more than 0.01 between 8 and 24 cycles (Section 3.1).

## 5. Conclusions and Future Work

With the twice-burned periphery enforced on toy model 2.0.0, the CPGA converges on equilibrium cycles of the same structure, batch sizes and fitness as the reference GA.  It climbs faster in the first 20 generations and has much better locality for small changes, but its crossover cascades through the decoder and its mutation is mostly silent, so that it stalls and the reference GA catches up.  Therefore, the v0 advantage was mostly the larger batch, and the encoding's benefit is now limited to faster early progress.  With the never-silent mutation of revision 3, every mutation changes the loading, the CPGA no longer stalls, and it finishes slightly ahead of the reference GA on the mean.  Future work will give the CPGA a crossover that changes fewer locations (for example, a per-gene blend weight or a blend restricted to one region), repeat the comparison with larger libraries of fresh designs given equally to both GAs, and then carry the better encoding into the sexual-selection GA.

## 6. Files

| Path | Content |
|---|---|
| `ssga/cpga.py` | The CPGA: genome, decoder (with Region 2), write-back, operators and GA |
| `ssga/pairlog.py` | Parent-child logger used for the locality measures |
| `benchmarks/run_cpga.py` | Command-line runs of the CPGA (`--unfreeze`, `--dmax`, `--seeds`); records the toy-model identifier |
| `benchmarks/cpga_compare.py`, `benchmarks/cpga_convergence_check.py` | Comparison tables and figures, and the 24-cycle settling check |
| `tests/test_cpga.py` | Tests of the decoder rules (including Region 2 on all three cores), write-back, mutation and hooks |
| `results/cpga/` | Toy model 2.0.0, revision 3 (never-silent mutation): run reports and parent-child logs (frozen D_max), `reference-ga/` and `comparison/` |
| `results/cpga/rev2-gaussian/` | Toy model 2.0.0, revision 2 (single Gaussian mutation step): the runs of Sections 3.1 to 3.5, with `unfrozen/`, `dmax-sweep/` and `comparison/` |
| `results/v0/cpga/` | The first comparison (PR 10), before Region 2 and toy model 2.0.0; not to be combined with the above |
| `docs/cpga/figures/` | Figures of this report |

## References

1. Mueterthies et al., "Design of BWR Equilibrium Cycles Using GAs with PARCS and Neural Network Surrogates," Nuclear Technology (2026).
2. [Reference GA report](../reference-optimizer/report.md).
3. [CPGA specification](spec.md).
