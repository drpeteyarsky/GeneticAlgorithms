# Proposal: A Reference Genetic Algorithm for Reload and Shuffle Design on the Toy BWR Model

## 1. Summary

The purpose of the current work is to propose a reference (baseline) optimizer for the toy boiling water reactor (BWR) model that copies the genetic algorithm (GA) of Mueterthies et al. [1], so that the developers can later compare the sexual-selection GA (SSGA) against an established method on the same problem.  The scope is limited to the bundle reload (how many fresh, once-burned and twice-burned bundles are loaded, and which fresh bundle type) and the shuffling sequence (where each burned bundle goes in the next cycle).  The toy model already sets the control rod pattern at every depletion state with its Haling-target, octant-symmetric critical search, so the rod and core flow genes of [1] are dropped, and the toy model replaces both PARCS/PATHS and the neural network surrogates.

The developers propose to keep the four-part loading-pattern genome of [1] (a batch assignment for a "mixed" region, fresh-type genes, and padded permutations for the once- and twice-burned bundles), its region-based crossover and six mutation moves, fitness-proportional selection, a hall of fame, one elite per generation, and the population and generation settings of [1] (75 genomes, 75 generations).  The fitness keeps the form of Equation (1) of [1].  However, the three thermal-limit terms are replaced by one term for the peak bundle power ratio (i.e., PBPR, the peak bundle power over the 9.0 MWt bundle power limit), and the fitness adds a term for the cold shutdown margin (SDM), a cycle-length term in effective full-power days (EFPD), and the fresh-fuel cost.

The developers recommend running the reference in an equilibrium-cycle mode, in which the same reload and shuffle genome is applied cycle after cycle until the beginning-of-cycle (BOC) exposures settle, because the shuffle genes of [1] only have meaning across cycles.  A single-cycle mode, which loads the fixed inventory of the data file, falls out of the same code with one cycle and is roughly eight times cheaper.  Based on timings of the current toy model, one equilibrium-mode run on the 240-bundle core takes approximately 2 min on one processor core, and approximately 12 and 18 min on the 560- and 764-bundle cores.

## 2. The Method of Reference [1]

### 2.1 Problem and Workflow

Reference [1] designs the loading pattern, control rod schedule and core flow schedule of a BWR for several cycles at once, starting from the end-of-cycle (EOC) state of Hatch-1 Cycle 3 and converging to an equilibrium cycle with GE8×8 fuel.  Two transition cycles, each with its own genes, remove the 7×7 fuel, and a third set of genes is repeated until the core settles into equilibrium (nine cycles in total).  Each candidate is evaluated with convolutional neural network surrogates for k-eff, the radial peaking factor (RPF), the local peaking factor (LPF) and the critical heat flux ratio (CHFR).  A separate module then uses these to calculate the minimum fraction of limiting critical power ratio (MFLCPR), the maximum fraction of limiting power density (MFLPD) and the maximum average planar linear heat generation rate ratio (MAPRAT).  Every 10 generations, the best 5 genomes are run with PARCS/PATHS and the results are used to correct the surrogate bias, and the final hall of fame is confirmed with PARCS.

### 2.2 Genome

The genome is a tree: it splits first by cycle, then into loading-pattern genes and reactivity-control genes.  Reference [1] assumes quarter-core symmetry (140 of 560 bundles) and lets the user fix parts of the core to one batch using expert knowledge.  Region 0 holds only fresh fuel, Region 1 only once-burned fuel and Region 2 only twice-burned fuel, so that a checkerboard of fresh and once-burned fuel near the center, a control cell core and a low-leakage periphery can all be enforced.  The remaining positions form Region 3, which may hold any batch.  For each cycle, the loading-pattern genes have four parts:

1. Region 3 batch genes: one gene per Region 3 position, with a value in {0, 1, 2} for fresh, once-burned or twice-burned.
2. Fresh-type genes: one gene per fresh position, with a value from the allowed fresh bundle types.  This part changes length with the number of fresh bundles.
3. Once-burned shuffle genes: a permutation of the labels of the bundles that were fresh in the previous cycle, ordered by their previous core location (left to right, top to bottom).  The permutation is padded with extra labels, and labels larger than the number of available bundles are skipped when decoding (Figure 2 of [1]).  The reordered bundles fill the once-burned positions of the new core in scan order.
4. Twice-burned shuffle genes: the same construction for the bundles that were once-burned in the previous cycle.

The reactivity-control genes form a padded matrix of rod patterns, each with an active time, rod insertions drawn from the A2-B1-A1-B2 groups and three core flow values.

### 2.3 Operators and Selection

Parents are selected with a probability weighted by their numerical fitness (i.e., fitness-proportional or "roulette" selection).  For the loading pattern, crossover follows Chen et al. [2]: the core is divided into regions centered on the control rods, one region is chosen at random, and the bundles in that region of the child are made to match the crossover partner by swapping bundles in from other parts of the core.  Mutation picks one of six moves at random: (1) change the type of one fresh bundle, (2) swap two once-burned shuffle genes, (3) swap two twice-burned shuffle genes, (4) increase the number of fresh bundles by one, (5) increase the number of once-burned bundles by one, or (6) increase the number of twice-burned bundles by one.  Rod insertions use two-point crossover, and times and flows use uniform crossover with polynomial mutation.  Reference [1] does not state the crossover and mutation probabilities, whether elites are carried over, or how a generation is replaced; it does keep a hall of fame of the best genomes found.

### 2.4 Fitness

Equation (1) of [1] is

F = −w1 f_keff − w2 f_mflcpr − w3 f_mflpd − w4 f_maprat + w5 f_eoc − w6 f_rods − w7 f_cost + F0,

where each f_i for k-eff and the thermal limits is the average over the N cycles and the M_n depletion steps of cycle n of a per-step penalty g_i,mn.  The k-eff penalty is |1 − k_eff,mn / k_eff,ref| with k_eff,ref = 1.0, and each thermal-limit penalty is the relative excess over its reference value (e.g., MFLCPR_mn / MFLCPR_ref − 1 when MFLCPR_mn exceeds MFLCPR_ref, and zero otherwise).  The f_eoc term is the EOC k-eff averaged over cycles, f_rods is the average number of rod patterns per cycle, f_cost is the average fuel cost per cycle, and F0 is a constant that keeps F positive.  The cycle length is fixed (540 days), so that a short core shows up as k-eff below 1.0 late in the cycle rather than as a shorter cycle.

Table 4 of [1] gives the settings: 75 genomes, 75 generations, w1 = 100, w2 = 80, w3 = 160, w4 = 160, w5 = 1, w6 = 1 and w7 = 0.2.  The thermal-limit references were set to 0.85 rather than 1.0 because the surrogates under-predicted the limits, in the hope that the PARCS values would stay below a more realistic 0.95.

### 2.5 Outcome Reported in [1]

The GA reached an equilibrium cycle, but it struggled to hold criticality and to meet the thermal limits: k-eff fell below 1.0 late in each cycle, MFLPD was violated for the first 100 days, fresh bundles were placed in large clusters, and rods were still deeply inserted at EOC.  The authors of [1] attributed this to too many variables and too many fitness terms for the GA to map the design space, and to the equal weighting of all nine cycles in the fitness.  Therefore, these are useful points for the comparison: the reference is expected to be a fair but not a strong baseline, and the comparison should show whether the SSGA helps on the same genome.

## 3. Mapping to the Toy Model

### 3.1 What Is Kept, Changed or Dropped

| Element of [1] | Treatment in the reference | Reason |
|---|---|---|
| Quarter-core symmetry | Kept; the toy model is already a mirror-symmetric quarter core (60 positions for 240 bundles) | Same simplification |
| Regions 0 to 3 (expert knowledge) | Kept; default layout in Section 3.2 | Core of the method |
| Region 3 batch genes | Kept | Sets the batch sizes |
| Fresh-type genes | Kept; types A (4.2 wt%) and B (3.6 wt%) | Sets the enrichment mix and the cost |
| Once- and twice-burned shuffle genes, padded | Kept | This is the shuffling sequence |
| Transition cycles with their own genes | Dropped | There is no legacy fuel to remove; the data-file inventory stands in for the starting EOC state |
| Equilibrium convergence loop | Kept (equilibrium mode) or set to one cycle (single-cycle mode) | Section 3.3 |
| Region crossover [2] and six mutations | Kept; a region is one 2 × 2 control cell | Same operators |
| Rod pattern and core flow genes, their operators | Dropped | The toy model's critical search sets the rods; the toy model has no flow |
| f_rods term | Dropped | No rod genes |
| MFLCPR, MFLPD and MAPRAT terms | Replaced by one PBPR term | The toy model's only thermal limit is the bundle power limit |
| SDM | Added as a new penalty term | Pete's constraint set; [1] has no SDM term |
| f_keff and f_eoc | Kept in form, evaluated on the toy model's k-eff | Section 3.4 |
| f_cost | Kept, as fresh-fuel cost | Pete's objective |
| Neural network surrogates, PARCS checks and bias correction | Dropped; every genome is evaluated with the toy model | The toy model is fast and has no bias relative to itself |
| Thermal-limit references of 0.85 | Set to 1.0 | The 0.85 setting only compensated for surrogate bias |
| Fitness-proportional selection, F0, hall of fame | Kept | Core of the method |
| Elitism (not stated in [1]) | One elite per generation | Pete's decision; matches the SSGA |
| 75 genomes, 75 generations | Kept | Table 4 of [1] |

### 3.2 Regions on the 240-Bundle Core

The data file's reference pattern already encodes the low-leakage and checkerboard rules: twice-burned fuel on the 12 peripheral positions of the quarter and a fresh/once-burned checkerboard on the other 48.  If all 60 positions were fixed in this way, Region 3 would be empty and only the shuffle and fresh-type genes would be left to optimize.  Therefore, the developers propose a layout closer to Figure 1 of [1]: Region 2 is the 12 peripheral positions, a 4 × 4 block at the core center holds the checkerboard (8 positions in Region 0 and 8 in Region 1), and the other 32 positions form Region 3.  The 560- and 764-bundle cores would use the same rule (one peripheral ring, a central checkerboard of about a quarter of the positions, and the rest mixed).

### 3.3 Cycles, Inventory and the Shuffle

In equilibrium mode, cycle 1 loads from the data-file inventory, which represents a core historically operated at a 40% reload fraction (24 once-burned bundles at 15 to 19 GWd/t and 24 twice-burned bundles at 31 to 37 GWd/t per quarter core).  Its once-burned and twice-burned candidates are ordered by candidate number in place of a previous core location, and fresh bundles are drawn by type as the fresh-type genes ask.  Each cycle is then depleted to the fixed target exposure (620 EFPD, the toy model's target, in place of the 540 days of [1]).  The EOC exposures are carried forward: the bundles that were fresh become the once-burned supply of the next cycle, ordered by their positions in raster order, and the once-burned bundles become the twice-burned supply.  Bundles not picked by the shuffle genes are discharged, and twice-burned bundles are always discharged, as in a three-batch core.  The same genome is applied for a fixed number of cycles (eight is proposed, close to the nine of [1]), and the BOC exposure change between the last two cycles is recorded as a convergence check.

In single-cycle mode, the same decoding runs once with the data-file inventory, so that the shuffle genes become a permutation of the 24 once-burned and 24 twice-burned candidates.  This mode is cheap and close to the existing BWR-cost problem, but it does not exercise the shuffle in the sense of [1].

A batch-size rule arises in equilibrium that [1] does not discuss: a cycle cannot load more once-burned bundles than the previous cycle loaded fresh ones, or more twice-burned bundles than the previous cycle loaded once-burned ones.  The developers first applied a repair cycle by cycle, against what the previous cycle actually produced.  However, the first build showed that this rule makes the batch sizes of the best designs flip with a period of two or three cycles, because a repair in one cycle changes the supply of the next.  Therefore, the decoder now repairs each genome's batch map once, against the genome's own equilibrium counts (once-burned count no larger than the fresh count, twice-burned count no larger than the once-burned count), and uses that one map in every cycle.  The repair changes only Region 3 positions, last in scan order first, and because Region 2 always holds 12 twice-burned bundles, the map always loads at least 12 once-burned bundles, so that Region 2 holds twice-burned fuel in every cycle.  The same rule keeps both burned batches at or below 24, so that cycle 1 always fits the data-file inventory.  An exposure under-relaxation after Yarsky and Bielen [3], in which the exposures carried into the next cycle are the average of the end-of-cycle exposures of the previous cycles, is available as an option, off by default, for use if period doubling appears in the equilibrium search.

The toy model needs one change for this: an evaluation entry point that takes bundle types and BOC exposures per position (rather than candidate numbers from the data file) and returns the EOC exposures at the target, interpolated between depletion steps.  The physics is unchanged.

### 3.4 Fitness on the Toy Model

The developers propose

F = −w1 f_k − w2 f_pbpr − w3 f_sdm + w5 f_eoc − w7 f_cost + F0,

with each term taken from the equilibrium (last) cycle and averaged over the depletion states up to the target exposure:

- f_k is the average of |1 − k_eff,m|, where k_eff,m is the rodded k-eff at state m.  The critical search holds the rodded k-eff at 1.0 whenever the all-rods-out k-eff is above 1.0.  Therefore, this term is nonzero only when the core cannot be held critical before the target, which is the same signal it gives in [1].
- f_pbpr is the average of max(0, PBPR_m / PBPR_ref − 1), with PBPR_ref = 1.0 (i.e., 9.0 MWt).  Reference [1] averages its thermal-limit penalties over the steps rather than taking the worst step, and the reference keeps that choice even though the toy model's harness reports the worst state.
- f_sdm is max(0, SDM_min − SDM) / SDM_min at BOC, with SDM_min = 0.01 Δk.
- f_eoc is the cycle length in EFPD divided by the 620 EFPD target, so that it is about 1, as the EOC k-eff of [1] is, and rewards excess reactivity in the same way.
- f_cost is the fresh-fuel cost of one cycle divided by the cost of the data file's reference pattern (28.8 M$ per quarter core), so that it is also about 1.

The proposed weights keep those of Table 4 of [1] where a term has a counterpart: w1 = 100, w2 = 160 (the weight of MFLPD and MAPRAT, the two power-based limits that PBPR most resembles), w5 = 1 and w7 = 0.2.  The SDM has no counterpart, so the developers propose w3 = 160 to treat it like a thermal limit.  F0 is a constant chosen so that F stays positive for nearly all genomes, and any genome with F below zero gets a small positive floor for selection.

The developers note one limitation of carrying the weights over: the units of f_cost in [1] are not stated, so the relative pull of cost against the penalties is a guess, and [1] reports that the GA nearly maxed out the fresh fuel in the transition cycles.  Also, with fitness-proportional selection, the size of F0 relative to the spread of F sets the selection pressure, so a large F0 makes the search close to random.

### 3.5 Operators on the Toy Model

The region crossover works on the decoded core: one 2 × 2 control cell is chosen at random, the child takes the partner's batch, fresh type or shuffle label in each of those positions, and any label that is then duplicated elsewhere in the child is swapped with the label it replaced, so that the shuffle part stays a valid permutation.  The child is then encoded back into the four gene parts.  Positions in Regions 0 to 2 keep their batch.  The fresh-type part uses two-point crossover, as [1] describes, when the two parents have different numbers of fresh positions.  The six mutation moves carry over directly; moves (4) to (6) change one Region 3 gene to the named batch.

In equilibrium mode, a shuffle label refers to a bundle by its order in the previous cycle, which depends on that genome's own fresh and once-burned positions.  Therefore, the same label can mean a different physical bundle in two parents, and crossover passes on less information than it appears to.  This weakness is part of the method of [1] and the reference keeps it; it is one place where an improved shuffle genome could help later.

### 3.6 Proposed Run Settings

| Setting | Value | Source |
|---|---|---|
| Population | 75 | [1] |
| Generations | 75 (5,700 evaluations) | [1] |
| Selection | Fitness-proportional | [1] |
| Crossover probability | 0.8 (assumed) | Not stated in [1] |
| Mutation probability | 0.2 per child, one of six moves at random (assumed) | Not stated in [1] |
| Replacement | Generational, with the most fit genome kept as one elite | Pete's decision; not stated in [1] |
| Hall of fame | 5 best genomes | [1] uses a hall of fame; the size is assumed to match the 5 genomes checked with PARCS |
| Cycles in equilibrium mode | 8 | Close to the 9 cycles of [1] |
| Random seeds per comparison | 20 | Developers' choice |

## 4. Rough Cost per Run

The developers timed the current toy model on one processor core of the development container.  One call to evaluate 75 loading patterns at once takes approximately 0.17 s for the 240-bundle core, 1.2 s for the 560-bundle core and 1.8 s for the 764-bundle core.  A run evaluates 76 such populations (the initial one and 75 generations), and equilibrium mode depletes 8 cycles per evaluation.

| Core | Single-cycle mode | Equilibrium mode (8 cycles) | 20 seeds, equilibrium mode, 4 cores |
|---|---|---|---|
| 240 bundles | ~13 s | ~2 min | ~10 min |
| 560 bundles | ~1.5 min | ~12 min | ~1 h |
| 764 bundles | ~2.3 min | ~18 min | ~1.5 h |

These estimates exclude the decoding and operator overhead, which the developers expect to be small, and they may change by about 50% once the code exists.  For context, the surrogates of [1] were trained on approximately 28,000 PARCS cycles on two computing clusters.

## 5. Decisions

### 5.1 Decisions (Pete, 2026-11-30)

1. **Scoring.**  The fitness scores only the equilibrium (last) cycle, as Section 3.4 describes, rather than averaging over all cycles as [1] does.
2. **Batch sizes.**  The batch sizes float as part of the genome (through the Region 3 batch genes and mutation moves 4 to 6), as in [1].  The starting exposures, from which the convergence cycles begin, assume that the core was historically operated at a 40% reload fraction; this is the data-file inventory described in Section 3.3.
3. **Elitism.**  The most fit genome is carried into the next generation unchanged in every generation (one elite).  Reference [1] does not state its elitism, so this is a stated departure from a purely generational scheme, and it also matches the elitism of the SSGA, so that the comparison isolates parent selection and mate choice.

4. **Regions.**  The proposed layout of Section 3.2 is accepted: 12 peripheral twice-burned positions (Region 2), a 4 × 4 central checkerboard of 8 fresh (Region 0) and 8 once-burned (Region 1) positions, and 32 mixed positions (Region 3).
5. **Supply rule.**  A genome that asks for more once- or twice-burned bundles than the previous cycle supplies is repaired in the decoder, as Section 3.3 describes, rather than penalized.
6. **Weights.**  The weights of [1] are carried over where a term has a counterpart (w1 = 100, w2 = 160, w5 = 1, w7 = 0.2), and the SDM weight equals the thermal-limit weight (w3 = 160).
7. **Core size.**  The reference is developed on the 240-bundle core only for now.  The cost estimates for the 560- and 764-bundle cores in Section 4 are kept for later use.
8. **Minimum once-burned bundles (2026-12-01).**  Every cycle loads at least 12 once-burned bundles, so that Region 2 always holds twice-burned fuel.
9. **Fixed batch map (2026-12-01).**  The supply rule is applied once per genome against its own equilibrium counts, and the resulting batch map is used in every cycle, as Section 3.3 describes.  The fitness still scores the last cycle only.  The exposure under-relaxation of [3] is kept as an option, off by default, for cases where period doubling is observed during the equilibrium search.

10. **Faithful benchmark (2026-12-01).**  The reference represents the method of [1] faithfully, including its weights and a constant F0, so that it serves as the benchmark for the comparison.
11. **Batch map not altered (2026-12-01).**  Once a genome's batch map is fixed by the supply rule, it is not altered; mutation moves 4 to 6 act on the genome, not on the repaired map.

### 5.2 Remaining Items

The crossover and mutation probabilities (0.8 and 0.2) remain assumptions because [1] does not state them.  The comparison with the SSGA (in particular, whether it runs on the same genome, operators, fitness and evaluation budget) is deferred until the reference GA is settled.

## 6. Next Steps

The developers have built the reference GA as specified here; docs/reference-optimizer/report.md describes the implementation and the first results on the 240-bundle core.

## References

[1] M. J. Mueterthies et al., "Design of Boiling Water Reactor Equilibrium Cycles Using Genetic Algorithms with PARCS and Neural Network Surrogates," Nucl. Technol. (2026); https://doi.org/10.1080/00295450.2026.2633663.

[2] C.-H. Chen, P.-F. Lin, and Y.-N. Huang, "Playgo: Program for BWR LP-CRP Automatic Yielding by Using GA Optimization," Nucl. Eng. Des., 322, 427 (2017).

[3] P. Yarsky and A. Bielen, "Equilibrium Cycle Convergence during Predicted Bifurcation using PARCS/PATHS for BWRs," Trans. Am. Nucl. Soc., 120, 847 (2019).
