# Specification: The Correlated Phenotype Genetic Algorithm (CPGA) on the Toy BWR Model

Status: approved by Pete (2026-11-30); revision 2 approved by Pete (2026-12-08) adds the twice-burned periphery (Region 2) to the CPGA decoder and moves both GAs to toy model 2.0.0; revision 3 approved by Pete (2026-12-08) makes every mutation change the loading (Section 5.2).

## 1. Summary

The purpose of the current work is to specify a variant of the reference genetic algorithm (GA), called the correlated phenotype GA (CPGA), and a comparison between the two on the 240-bundle toy boiling water reactor (BWR) core.  The CPGA tests one idea: if the numerical value of a gene is correlated with the physical effect that the gene has on the core (i.e., its phenotype), then small changes to the genes from crossover and mutation give small changes in fitness, and the GA should search more efficiently.  The CPGA does not include sexual selection; the sexual-selection GA (SSGA) is a later step.

In the reference GA, the shuffle genes are labels in a padded permutation, and the value of a label has no physical meaning: labels 3 and 4 may refer to bundles on opposite sides of the core.  In the CPGA, every quarter-core location carries a gene that describes, in polar coordinates, where the bundle in that location at the end of cycle (EOC) moves to, and which fresh design is loaded in that location if it is left empty.  Crossover blends the parents' genes with a weighted average, and the decoder "snaps" the blended values onto the real core locations and the available fresh designs.

The developers propose to keep everything else the same as the reference GA (fitness, weights, F0, selection, elitism, population and generations, fresh designs A and B, equilibrium-only scoring), so that the comparison isolates the genome encoding and the operators that act on it.

## 2. Settings Shared with the Reference GA

The following settings are taken unchanged from `ssga/reference_ga.py` and `docs/reference-optimizer/report.md`:

| Setting | Value |
|---|---|
| Core | 240-bundle toy core, mirror-symmetric quarter core of 60 locations |
| Toy model | Version 2.0.0 (identifier bwr-toy-2.0.0+data.4b40e548443b for the 240 core); every result file records the model identifier, and results from different model versions are never mixed in one comparison |
| Fresh designs | A (4.2 wt% U-235, 8 Gd rods) and B (3.6 wt% U-235, 5 Gd rods) only |
| Fitness | F = −100 f_k − 160 f_pbpr − 160 f_sdm + 1 f_eoc − 0.2 f_cost + F0, F0 = 800, on the last equilibrium cycle only |
| Equilibrium | 8 cycles, each depleted to the 620 EFPD target, EOC exposures carried forward |
| Fixed map | the shuffle is decoded once per genome and used in every cycle (no state-dependent repair) |
| Exposure under-relaxation | available as an option, off by default |
| Selection | fitness-proportional (roulette), one elite, hall of fame of 5 |
| Population and generations | 75 designs per generation for 75 generations (written "75 × 75" elsewhere; this is not a core size), crossover probability 0.8, mutation probability 0.2 |
| Seeds | 0, 1, 2, 3 and 4 |

## 3. Genome

### 3.1 Coordinates

Location k of the quarter core is the node (i, j), and its center is at x = i + 0.5, y = j + 0.5 in units of the node pitch (15.24 cm), with the origin at the core center.  The polar coordinates are r_k = sqrt(x^2 + y^2) and θ_k = atan2(y, x), with θ_k between 0° and 90°.  The outermost location center is at r = 8.63 pitches.

### 3.2 One Gene per Location

The genome holds one gene of four real numbers for each of the 60 locations:

g_k = (Δr_k, Δθ_k, u_k, d_k),

where (Δr_k, Δθ_k) is the move of the bundle that is in location k at EOC, and (u_k, d_k) is the desired uranium loading (wt% U-235) and gadolinia loading (number of Gd rods) of the fresh bundle that is loaded in location k if location k is left empty after the shuffle.  The bounds are Δr in [−9, +9] pitches, Δθ in [−90°, +90°], u in [3.6, 4.2] wt% and d in [5, 8] rods.

The genome also holds one global gene, D_max, in [0.5, 4] pitches, which sets how poor a snap must be before a bundle is discharged (Section 4.3, rule 4).  A larger D_max gives fewer discharges and therefore fewer fresh bundles, so the value of D_max maps monotonically onto the batch fraction.  This gives the CPGA a direct control of the batch size, as the Region 3 batch genes do for the reference GA.

D_max carries a freeze flag, as the sounding board recommended.  When the flag is set, D_max is held at 2 pitches in every genome and is neither blended nor mutated; when the flag is cleared, D_max evolves like any other gene.  The developers will fix the frozen value of 2 pitches before any CPGA fitness results are available, and will run the CPGA first with D_max frozen.  D_max stays frozen only if both of the following hold: (a) in a sweep of the frozen value from 0.5 to 4 pitches, the fresh count of the best designs changes little, so that D_max is not the main control of the batch size; and (b) in the frozen runs, the fresh count of the best design changes over the generations, ends near the reference GA's value of approximately 20, and differs between seeds.  Otherwise, D_max is unfrozen, and the locality measures of Section 6 are reported both with and without D_max mutations.

Therefore, the gene at a location describes where the bundle at that location goes, not where the bundle in that location comes from.  The developers chose the four-number gene over a three-number gene with a shuffle/fresh flag because a single location must carry both pieces of information: a fresh bundle loaded in location F moves on in the next cycle, so the gene at F must hold a move, and F must also be refilled with a fresh design.

### 3.3 Expressed and Unexpressed Genes

The move (Δr_k, Δθ_k) is expressed at every location whose bundle is moved by the decoder.  However, the fresh design (u_k, d_k) is expressed only at the locations that are left empty and receive a fresh bundle.  At a location that always holds burned fuel, (u_k, d_k) is never seen by selection, so it is free to drift under mutation.  This drift is harmless until a later child leaves that location empty, at which point the drifted values are expressed as an essentially random fresh design, which is the large phenotype jump that the CPGA is meant to avoid.  Therefore, mutation acts only on expressed genes (Section 5.2), and the unexpressed genes change only through blend crossover, which cannot move them outside the range of values that the population already holds.  The developers note this as a known concern of the encoding that the results must be checked against.

## 4. Decoder

The decoder turns a genome into a fixed shuffle map (each location's bundle goes to one location or is discharged) and a fresh design for every empty location.  The decoder runs once per genome, and the same map is used in every equilibrium cycle, following the fixed batch map of the reference GA, because a map that depends on the state of each cycle can flip from cycle to cycle and produce the period-doubling behavior that the developers found in the reference GA.

### 4.1 Reference State and Snap Order

Cycle 1 of every genome loads the data file's reference pattern (40% fresh, fresh/once-burned checkerboard interior, twice-burned periphery), which is the same for every genome, so it is depleted only once per run.  The k-infinity (k-inf) of each location's bundle at the EOC of that cycle sets the snap order: bundles are placed from the highest k-inf to the lowest, and each bundle takes its location before the next bundle is placed.  The batch of each bundle at that EOC (once-burned if it was loaded fresh, twice-burned if it was loaded once-burned, and so on) is the "reference age" used by the rules below.

Because the reference state is common to all genomes, the snap order is a fixed ordering of the 60 locations.  This is a simplification: in the equilibrium cycles, the bundle in a location is not the bundle of the reference state, so its k-inf rank may differ.  The developers recommend this simplification for the prototype because it keeps the map fixed and the decoder cheap; a later version could decode once more from the EOC state of an equilibrium cycle and then freeze the map.

### 4.2 Target Location

For the bundle in location k, the target point is r* = r_k + Δr_k, θ* = θ_k + Δθ_k.  The target is folded back into the quarter core using the mirror symmetry of the core: a negative r* is replaced by |r*| (the point opposite the center is the mirror image in both planes), and θ* is reflected at the symmetry planes (e.g., −10° becomes 10° and 100° becomes 80°) rather than wrapped by 90°, because the toy core has mirror symmetry rather than rotational symmetry.

### 4.3 Snapping Rules

Bundles are taken in snap order, and each bundle is placed as follows:

1. **Forced discharge after three cycles.**  A bundle whose reference age is three cycles (twice-burned at the start of the reference cycle) is discharged regardless of its gene.
2. **Discharge off the core.**  If the target point lies outside the fuel outline of the core, a bundle of reference age two is discharged.  Therefore, a peripheral bundle that is pushed slightly further out simply leaves, and discharge is the end of a continuous range of the gene rather than a separate switch.  A bundle of reference age one (once-burned) is never discharged off the core; it takes the nearest allowed location to its target point instead (rule 3).
3. **Nearest allowed location.**  Otherwise, the bundle goes to the nearest location (by distance from the target point) that is not already taken and is allowed:
   * The twice-burned periphery (the reference GA's Region 2: every peripheral location where the data file's reference pattern loads twice-burned fuel, which is 12 of the 60 quarter-core locations of the 240 core, 28 of 140 for the 560 core and 39 of 191 for the 764 core) is reserved for bundles of reference age two, which enter their third cycle.  No bundle of reference age one may take a Region 2 location, and Region 2 never receives fresh fuel.  This follows the low-leakage expert-knowledge region of the reference paper of Mueterthies et al. (Section III.C and Fig. 1), which the reference GA also enforces.
   * The 8 quarter-core locations of the reference GA's Region 0 (the fresh half of the central 4 × 4 checkerboard, which follows the expert-knowledge regions of the reference paper) are reserved for fresh fuel, so no burned bundle may take them.
   * Inside the twice-burned periphery (i.e., outside the reference GA's Region 2), a burned bundle may not take a location that shares a face with a location already taken by a bundle of reference age one (once-burned).  This keeps once-burned bundles from being placed next to each other in the interior and leaves those locations open for fresh fuel, which extends the checkerboard outward.  If no allowed location remains, the bundle takes the nearest location that is not taken.
4. **Discharge on a poor match.**  If the nearest allowed location is more than D_max (the global gene of Section 3.2) from the target point, and the bundle has a reference age of two cycles (once-burned at the start of the reference cycle), the bundle is discharged instead.  Because high-k-inf bundles are placed first and claim the locations they ask for, the poor matches fall to the low-k-inf bundles at the end of the order, which are the bundles that should be discharged.  A bundle of reference age one is never discharged on a poor match, so once-burned fuel is not thrown away; it takes the nearest allowed location.

5. **Filling Region 2.**  After all bundles are placed, each Region 2 location that is still empty, taken in location order, receives the bundle of reference age two that was not placed (discharged off the core or on a poor match) and whose target point is nearest that location.  The move of that bundle is written back into its gene (Section 4.6), so that the placement is inherited.

Every location that is left empty after all bundles are placed receives a fresh bundle.  Therefore, the number of fresh bundles equals the number of discharged bundles, and the batch fraction floats with the genome, as it does in the reference GA.

### 4.4 Equilibrium Consistency

The map from Section 4.3 is built on the reference ages, but in the equilibrium cycles the age of the bundle in each location follows from the map itself: a fresh location starts a chain, the bundle moves along the chain one step per cycle, and it leaves at a discharge.  The decoder therefore checks the map once more and repairs two cases, repeating until neither occurs:

* A chain longer than three locations: the bundle in the third location of the chain is discharged, and the location it would have moved to becomes empty and therefore fresh.
* A closed loop of moves (e.g., L→M→L), which no fresh bundle ever enters: the bundle with the lowest reference k-inf in the loop is discharged, and its destination becomes fresh.
* A once-burned bundle that would be discharged: in equilibrium, every bundle in its first cycle (the head of a chain) must move on.  If the bundle in a chain head is discharged, it is moved to the location nearest its target point that is fresh in equilibrium, outside Regions 0 and 2, and whose own chain is at most two locations long, so that the move does not create a chain longer than three locations.  If every other chain is already three locations long, the bundle takes instead the third location of the nearest such chain outside Region 2, and the second bundle of that chain is discharged, which leaves two chains of two locations.
* A Region 2 location that does not hold a bundle in its third cycle: the location takes the bundle of a location in the second position of a chain (outside Region 2), preferring one whose bundle is discharged, and otherwise one whose bundle moves to a location outside Region 2; among these, the bundle whose target point is nearest the Region 2 location is chosen.  A bundle that loses its Region 2 destination this way is a once-burned bundle and is moved again by the previous rule.

Because no once-burned bundle is ever discharged, every cycle loads as many once-burned bundles as fresh bundles, and the twice-burned bundles can be no more than the once-burned bundles.  With n_f + n_1 + n_2 = N quarter-core locations and n_2 ≤ n_1 = n_f, every cycle loads at least N/3 once-burned bundles (20 for the 240 core, 47 for the 560 core and 64 for the 764 core), which is always more than the Region 2 locations need.  Therefore, the twice-burned supply for the periphery cannot run short.

The repairs repeat until none applies, and every repaired move is written back into the genome (Section 4.6).

This guarantees that no bundle is in the core for more than three cycles, which Pete required, and that every Region 2 location holds a twice-burned bundle in every equilibrium cycle.  In cycles 2 and 3, bundles left over from the reference pattern can still reach their third cycle early; such a bundle is discharged and its destination receives fresh fuel, so a Region 2 location may hold fresh fuel in those two transition cycles only.  The fitness is scored on cycle 8, after the transition.

### 4.5 Fresh Design Snap

Each fresh location takes the available design closest to its desired (u_k, d_k), with both numbers scaled to the range between designs B and A (u from 3.6 to 4.2 wt%, d from 5 to 8 rods) so that neither dominates the distance.  With designs A and B only, the scaled point (0, 0) is B and (1, 1) is A, and the snap picks the nearer of the two.

### 4.6 Writing the Snapped Values Back into the Genome

After a genome is decoded, the decoder writes the snapped values back into the genome, so that each gene holds what was actually expressed rather than the off-grid value that crossover or mutation produced:

* For a bundle that is moved, including a bundle placed by the Region 2 fill or by a repair, (Δr_k, Δθ_k) is replaced by the exact polar displacement from location k to the location the bundle was snapped to, in canonical form (the destination taken in the quarter core, so that the folded and unfolded forms of the same move give the same gene).
* For a fresh location, (u_k, d_k) is replaced by the values of the design it was snapped to (4.2 wt% and 8 rods for A; 3.6 wt% and 5 rods for B).
* Gene parts that were not expressed are left unchanged: the move of a bundle that is discharged (off the core, on a poor match, after its third cycle, or by the repair of Section 4.4), and the fresh design at a location that holds burned fuel.  D_max is not snapped.

If decoding the written-back genome gives a different map (which can happen after a repair), the decoder repeats the decode and write-back until the map no longer changes, up to 10 passes.  The stored phenotype is always the decode of the genome's own genes.  In a small fraction of random genomes (about 2% on the 240 core), a repair moves a once-burned bundle into a spot that the snap rules would not give it, and the 10 passes end before the genes reach a fixed point; the developers record the pass count and a converged flag for every evaluation so that the rate can be checked in the results.  This applies to every genome when it is first decoded, including the initial population, so the genes of every genome in the population always match its phenotype.  Therefore, a child's genes start from real core locations and real fresh designs, and blend crossover and mutation act on those values in the next generation.

## 5. Operators

### 5.1 Blend Crossover

For two parents a and b, a weight w is drawn uniformly from 0 to 1, and the two children are

child 1 = w a + (1 − w) b,  child 2 = (1 − w) a + w b,

applied to all four numbers of every gene and to D_max.  Because every gene has the same four-number form, there is no flag to disagree on, and every gene can be blended.  The children are then decoded by Section 4, which snaps their moves onto the grid and their fresh designs onto A or B and writes the snapped values back into their genes (Section 4.6).

### 5.2 Mutation with Drift Protection

Mutation perturbs one randomly chosen expressed part of one gene of the decoded child:

* a move of a bundle that is not force-discharged: Δr += N(0, 1 pitch) and Δθ += N(0, 15°);
* a fresh design at a fresh location: u and d each += N(0, 0.25 of the B-to-A range);
* the global gene: D_max += N(0, 0.5 pitch).

Because D_max is global, a small change can move several marginal bundles from kept to discharged at once, so its effect on fitness is expected to be steppier than that of a single move, although it remains monotone.

Values are clipped to their bounds.  Unexpressed parts (the fresh design at a location that holds burned fuel, and the move of a force-discharged bundle) are never mutated.  These standard deviations are starting values; small perturbations keep the correlation between gene change and phenotype change, which is the point of the CPGA.

Revision 3 (approved by Pete, 2026-12-08) makes every mutation meaningful.  In the revision 2 runs, 59% to 76% of the mutation-only children were identical to their parent, because the written-back genes sit exactly on a core location or a fresh design, and a small step usually snaps back to the same loading.  A fresh-design mutation was silent in every trial: designs A and B sit at opposite corners of the (u, d) box, so a step of 0.25 of the range almost never crosses the midpoint, and a step outward is clipped.  Raising the steps did not help much (a move was still silent in 41% of trials with a step of 3 pitches and 45°).  Therefore, the CPGA now uses a never-silent mutation:

* a move keeps the Gaussian step above, but the step is redrawn until the decoded loading differs from the parent's, up to 20 draws;
* a fresh design switches to the nearest other design (with designs A and B, the other one);
* D_max (when unfrozen) keeps its Gaussian step, redrawn in the same way;
* if a part cannot change the loading in 20 draws, another expressed part is chosen at random, up to 10 parts.

The step stays small, so a move still sends the bundle to a nearby location, but every mutation now changes the core.  The original single-step mutation is kept as an option (`--mutation gaussian`) for comparison.

### 5.3 Initial Population

The initial genes are drawn uniformly within their bounds, except that the initial Δr is drawn from [−3, +3] pitches, because a uniform draw over [−9, +9] pitches sends most targets off the core and would make most initial designs nearly all fresh.  The prototype will report the batch fraction of the initial population.

## 6. Comparison and Measures

The CPGA and the reference GA are run with the same five seeds, the same population, generations, hall of fame, elitism, and crossover and mutation probabilities, so that the key difference between them is how the genome encodes the shuffle and the fresh loading.  The two primary results are (a) the equilibrium cycle that each GA converges on (the loading map of the best design by batch and fresh design, the batch fractions, the cycle length, PBPR, SDM and fresh-fuel cost, and the settled BOC exposures), shown side by side for each seed, and (b) the best and mean fitness against generation number for both GAs.  The comparison also reports:

1. the number of evaluations needed to reach a target fitness, and the best fitness and its five terms, the cycle length (EFPD), the peak bundle power ratio (PBPR), the shutdown margin (SDM), the fresh count and the fresh-fuel cost of the best design of each run;
2. convergence of the best and mean fitness against generation and against the number of fitness evaluations;
3. run time per run;
4. a direct test of the CPGA idea: for every parent-child pair, the phenotype distance (the number of locations whose contents changed) and the change in fitness, for both GAs, recorded by generation.  If the CPGA works as intended, a small change should give a small fitness change more often in the CPGA than in the reference GA.  The sounding board was concerned that the sequential snap may cascade, so that one small gene change moves many bundles.  Pete expects such cascades early in the search, while the GA explores, and expects them to fade as the gene pool converges toward an optimum.  Therefore, the locality measures are reported by generation, so that the results show whether the cascades fade as the population converges.  No separate decoder-only check is run before the GA;
5. CPGA diagnostics: the mean snap distance, the number of poor-match, off-core and forced discharges, the number of repairs in Section 4.4, the number of face-adjacent once-burned pairs in the interior of the best designs, and how often an unexpressed fresh design becomes expressed in a child.

## 7. Limitations and Later Work

The CPGA has the following known limitations in this specification:

1. The snap order and the reference ages come from a single reference state (Section 4.1), not from the equilibrium state of each genome.
2. Unexpressed fresh-design genes may still carry poorly adapted values that are expressed when a child's shuffle changes (Section 3.3).
3. With only two fresh designs, the fresh-design snap is coarse, so the CPGA can only show its benefit through the shuffle genes.  Later stages will repeat the comparison with larger libraries of fresh designs, given equally to both GAs, so that the developers can see how the comparison changes as the choice of fresh design grows.
4. D_max is one global gene, so it cannot set a different discharge threshold for different parts of the core, and a change in D_max can discharge several bundles at once.
5. The CPGA changes the encoding, the crossover, the mutation and the expert-knowledge rules (the face-adjacency rule and the protection of once-burned bundles, in addition to the Regions 0 and 2 that both GAs share) together, so a difference in performance cannot be credited to locality alone.  An ablation arm that keeps the CPGA genome but uses operators closer to those of the reference GA would separate these effects, and is left for later work.
6. A single blend weight per mating pulls children toward the line between the parents, which may reduce the diversity of the population, and averaging an inward move with an outward move gives a move that neither parent asked for.
7. The closest prior art is the heuristic tie-breaking crossover of Poon and Parks, which also blends parents in a real-valued space and then assigns locations by rank; the report will compare the CPGA with it.

## 8. Implementation Plan

After approval, the developers will build the CPGA with the quick-dev process: `ssga/cpga.py` (genome, decoder, operators and the GA, reusing the evaluation and fitness of `ssga/reference_ga.py`), `benchmarks/run_cpga.py`, tests in `tests/test_cpga.py`, results in `results/cpga/`, and a report in `docs/cpga/report.md` that compares the CPGA with the reference GA results already in `results/reference-ga/`.
