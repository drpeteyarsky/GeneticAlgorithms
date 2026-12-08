# The Sexual-Selection Genetic Algorithm on the Toy BWR Model: Design and First Comparison with the Reference GA

## 1. Summary

The purpose of the current work is to build the sexual-selection genetic algorithm (SSGA) for the boiling water reactor (BWR) equilibrium-cycle loading problem and to compare it with the reference GA on the 240-bundle toy core (toy model 2.0.0, identifier `bwr-toy-2.0.0+data.4b40e548443b`).  In the SSGA, the safety terms and the cycle energy stay in the fitness, while the economic term moves into a separate score, the sexual appeal, which only steers mate choice.  Each generation, the fitness elite (the design with the highest fitness) mates preferentially with appealing designs, and the most appealing of the ten fittest designs is kept as a second elite.  The SSGA reports the most appealing of the ten fittest designs of the final generation as its best design, which need not be the design with the highest fitness or the highest appeal.

The developers ran the reference GA and four SSGA variants for 10 seeds each.  The SSGA as specified (appeal = fresh-fuel cost) does not lower the fresh-fuel cost relative to the reference GA (25.07 M$ against 25.03 M$ per quarter core).  When the appeal is made stronger, it lowers the cost only by shortening the cycle (423 EFPD against 471 EFPD), which raises the cost per unit of energy.  This is because, with cycle energy in the fitness and fresh-fuel cost in the appeal, the two scores pull directly against each other.  However, two variants beat the reference GA by a margin larger than the seed-to-seed scatter.  An SSGA in which the elite mates but appeal plays no part raises the mean reference GA fitness from 799.24 to 799.72.  An SSGA whose appeal is the fresh-fuel cost per unit of cycle energy reaches 799.65 and the lowest cost per unit of energy (4.94 M$ per 100 EFPD, against 5.33 M$ for the reference GA).  Therefore, while most of the SSGA's gain in fitness comes from the elite's extra matings, an appeal based on cost per unit of energy adds a modest economic gain without a loss in fitness.  Pete chose the cost-per-energy appeal as the SSGA default on 2026-12-08, and Section 5 lists the remaining choices.

## 2. Design

### 2.1 What Is Kept from the Reference GA

The SSGA is one module, `ssga/ssga_bwr.py`, which imports the genome, decoder, equilibrium evaluation, crossover and mutation from `ssga/reference_ga.py` unchanged.  Therefore, every SSGA design keeps the reference GA's loading heuristics: the central 4 x 4 checkerboard of fresh and once-burned bundles (Regions 0 and 1, 16 quarter-core locations) and the twice-burned periphery (Region 2, 12 quarter-core locations).  The batch-map repair never changes these locations, and a test (`tests/test_ssga_bwr.py`) confirms that every cycle of every design loads fresh fuel in Region 0, once-burned fuel in Region 1 and twice-burned fuel in Region 2.  The SSGA also uses the reference GA's population (75), generation count (75), crossover and mutation probabilities (0.8 and 0.2), eight equilibrium cycles, and scoring on the last cycle.

### 2.2 Fitness and Appeal

The reference GA's fitness is

    F = -100 f_k - 160 f_pbpr - 160 f_sdm + 1 f_eoc - 0.2 f_cost + F0

where f_k is the mean deviation of the rodded k-effective from 1.0, f_pbpr and f_sdm are the peak bundle power ratio (PBPR) and shutdown margin (SDM) penalties, f_eoc is the cycle length normalized by 620 effective full-power days (EFPD), f_cost is the fresh-fuel cost normalized by 28.8 M$, and F0 = 800.  The SSGA fitness (i.e., F_ss) drops the cost term and keeps everything else:

    F_ss = -100 f_k - 160 f_pbpr - 160 f_sdm + 1 f_eoc + F0

The appeal, A, is larger for the more economic design.  The developers built two measures:

1. cost appeal (Pete's original specification): A = -f_cost;
2. cost-per-energy appeal (the default, Pete's choice after the first comparison): A = -f_cost / f_eoc, the normalized fresh-fuel cost per unit of normalized cycle energy.

Every design also carries the reference GA's F (i.e., F_ss - 0.2 f_cost), so that every SSGA design can be scored on the reference GA's own scale.

### 2.3 One Generation

1. The fitness elite is copied unchanged into the next generation.
2. The appeal elite, the most appealing of the 10 fittest designs (ties broken by fitness), is also copied unchanged.  When it is the fitness elite, only one copy is kept.
3. For each remaining pair of children, the fitness elite is one parent with probability 0.2.  Its mate is the most appealing of three candidates drawn by fitness roulette, with the elite itself excluded, so that a mate must be reasonably fit before its appeal counts.
4. Every other pair has two roulette-selected parents, as in the reference GA.
5. Crossover and mutation follow the reference GA.

The SSGA reports, as its best design, the most appealing of the 10 fittest designs of the final generation (the same rule as the appeal elite).  The developers chose these settings as defaults, and Pete chose the appeal measure; they are the module constants `TOP_K`, `P_ELITE`, `K_MATE`, `REST_K` and `APPEAL`, and the command-line options of `benchmarks/run_ssga.py`.

### 2.4 Variants Run

| Variant | Appeal | Elite pairs | Elite's mate | Other pairs' second parent | Appeal elite |
|---|---|---|---|---|---|
| Cost appeal | cost | 20% | best of 3 by appeal | roulette | yes |
| Strong cost appeal | cost | 40% | best of 5 by appeal | best of 2 by appeal | yes |
| Elite mating only | none | 20% | roulette | roulette | no |
| Cost-per-energy appeal (default) | cost per energy | 20% | best of 3 by appeal | roulette | yes |

The elite-mating-only variant is a control: it keeps the elite's extra matings but removes appeal, so that the effect of appeal can be separated from the effect of the elite breeding more often.  The earlier SSGA prototype on analytic test problems (`docs/sexual-selection-ga/report.md`) found that elite breeding drove most of the gains there, so the developers expected this control to matter.

## 3. Results

### 3.1 Reported Designs

Table 1 compares the reported design of each GA, averaged over seeds 0 to 9.  The reference GA reports the best design of its hall of fame; the SSGA reports the design picked by the rule in Section 2.3.  The developers reran the reference GA for these 10 seeds (`results/ssga-bwr/reference-ga/`); seeds 0 to 4 reproduce the earlier runs in `results/cpga/reference-ga/` exactly.

**Table 1.** Reported designs, mean ± standard deviation over 10 seeds, cycle 8, toy model 2.0.0.

| GA | F (reference) | EFPD | Cost (M$) | M$ per 100 EFPD | PBPR | SDM | Fresh (A/B) |
|---|---|---|---|---|---|---|---|
| Reference GA | 799.236 ± 0.277 | 470.5 ± 35.1 | 25.03 ± 1.45 | 5.33 ± 0.26 | 0.998 | 0.039 | 20.7 (11.3/9.4) |
| SSGA, elite mating only | 799.722 ± 0.272 | 510.7 ± 27.7 | 25.54 ± 1.23 | 5.01 ± 0.32 | 0.994 | 0.036 | 20.8 (13.3/7.5) |
| SSGA, cost appeal | 799.403 ± 0.385 | 484.1 ± 37.8 | 25.07 ± 1.38 | 5.20 ± 0.34 | 0.991 | 0.041 | 20.7 (11.5/9.2) |
| SSGA, strong cost appeal | 798.718 ± 0.623 | 423.4 ± 41.5 | 24.24 ± 0.84 | 5.77 ± 0.56 | 0.997 | 0.045 | 20.6 (7.9/12.7) |
| SSGA, cost-per-energy appeal (default) | 799.651 ± 0.267 | 521.7 ± 4.8 | 25.79 ± 1.24 | 4.94 ± 0.23 | 1.007 | 0.034 | 21.1 (12.9/8.2) |

Welch's t statistic for the difference in mean F from the reference GA is +3.96 for elite mating only, +3.41 for the cost-per-energy appeal, +1.11 for the cost appeal and −2.40 for the strong cost appeal.  With 10 seeds per GA, a magnitude above approximately 2.1 is significant at the 5% level.  Therefore, the elite-mating-only and cost-per-energy variants are better than the reference GA, the cost appeal is not distinguishable from it, and the strong cost appeal is worse.  The per-seed values are in `results/ssga-bwr/comparison/comparison.txt`.

Every reported design meets the SDM limit.  As with the reference GA and the CPGA, some reported designs exceed the PBPR limit slightly and pay a fitness penalty for it; the largest is 1.028 (cost-per-energy appeal, seed 2).

### 3.2 Why Cost Appeal Does Not Lower the Cost

Figure 1 shows that cycle length and fresh-fuel cost rise together.  The cheapest designs load the minimum of 20 fresh bundles (the batch-map rule requires at least one third of the quarter core) and favor the cheaper, less reactive fresh design B, which shortens the cycle.  Because F_ss rewards cycle length and A rewards low cost, the fitness elite and the appeal elite are usually different designs, and the elite's appealing mates are short-cycle designs.  Therefore, the cost appeal pulls the population toward shorter cycles, against the fitness.  At the default preference strength the two effects roughly cancel, and the reported cost (25.07 M$) is the same as the reference GA's (25.03 M$).  At the strong setting the appeal wins: the cost falls to 24.24 M$, but the cycle shortens by 47 EFPD, so the cost per unit of energy rises by 8%, and two seeds (7 and 8) end on cycles of 370 and 336 EFPD.

![Figure 1](figures/fig1-cost-vs-cycle-length.png)

**Figure 1.** Equilibrium cycle length against fresh-fuel cost of the reported design of each seed.

The cost-per-energy appeal removes this conflict, because a longer cycle with the same fresh loading is both fitter and more appealing.  Its reported designs cluster tightly at 512 to 528 EFPD (standard deviation 4.8 EFPD, against 35 EFPD for the reference GA) and have the lowest cost per unit of energy of the five GAs.

### 3.3 Fitness Against Generation

Figure 2 shows the reference GA fitness of each GA's fitness elite against generation, averaged over the 10 seeds.  Every SSGA variant climbs faster than the reference GA in the first 10 generations (798.83 to 798.90 at generation 10, against 798.40).  This is because the elite fathers approximately 20% (or 40%) of the children instead of the roughly 1.3% that near-uniform roulette gives it at F0 = 800.  After generation 20, the variants separate: the elite-mating-only and cost-per-energy variants keep climbing to 799.72 and 799.80, the cost appeal reaches 799.48, and the strong cost appeal stalls near 799.0.  The final fitness elite of the cost-appeal variant (799.48) is higher than its reported design (799.40), because the reported design is the appeal pick, which is the fitness elite in only 6 of the 10 seeds.

![Figure 2](figures/fig2-fitness-vs-generation.png)

**Figure 2.** Reference GA fitness of the fitness elite against generation, mean over 10 seeds.

## 4. Limitations

1. Fresh-fuel cost is a coarse appeal on this problem.  With two fresh designs (1.1 and 1.3 M$) and at least 20 fresh bundles, the cost takes only a few dozen values, so many designs tie in appeal and the tie-break falls back to fitness.
2. The toy model has no fuel-cycle economics beyond fresh-fuel cost: there is no discharge burnup credit, no carrying charge and no replacement-energy cost.  Therefore, "economic performance" here is either the fresh-fuel cost or its ratio to the cycle energy, and neither may rank designs as a utility's cost model would.
3. The comparison uses 10 seeds per GA; differences in mean F of less than approximately 0.3 are within the seed-to-seed scatter.
4. The SSGA has not been tuned.  The developers ran one setting of each variant, and the strength settings (20% elite pairs, three candidates) are the prototype's defaults carried over, not values chosen for this problem.

## 5. Open Choices for Pete

1. **Appeal measure (decided).**  Pete chose the cost-per-energy appeal, because the cost appeal works against the energy term in the fitness (Section 3.2).  It is now the default (`APPEAL` in `ssga/ssga_bwr.py`), and the cost appeal stays available as `--appeal cost`.
2. **Strength of the elite's preference.**  The default is 20% of child pairs fathered by the elite, with its mate the most appealing of three fitness-roulette candidates.  The strong setting (40%, five candidates) hurt fitness with the cost appeal.
3. **Mate choice for the rest of the population.**  The default is the reference GA's roulette for both parents, so that appeal acts only through the elite.
4. **Final design rule.**  The default is the most appealing of the 10 fittest designs of the final generation.  Each run file also records the final generation's highest-fitness design and its fitness-appeal Pareto front, so that another rule can be applied after the fact.

## 6. Files

- `ssga/ssga_bwr.py`: the SSGA.
- `benchmarks/run_ssga.py`: command-line runs (`--appeal`, `--p-elite`, `--k-mate`, `--rest-k`, `--top-k`, `--tag`).
- `benchmarks/ssga_compare.py`: Table 1, the t statistics and the figures.
- `tests/test_ssga_bwr.py`: fitness and appeal definitions, the appeal pick, mate choice, both elites surviving, reproducibility, and the checkerboard and twice-burned periphery.
- `results/ssga-bwr/`: run files for every variant (no tag for the default cost-per-energy appeal, `_cost`, `_strong` and `_noappeal`), the reference GA reruns, and `comparison/comparison.txt`.  Every file records the model identifier, and the comparison script stops if the files carry more than one.

Future work will settle the appeal measure and the preference strength with Pete, and then compare the chosen SSGA with the CPGA, whose genome could carry the same mating rules.
