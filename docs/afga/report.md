# Asymmetric Fitness Genetic Algorithm (AFGA) on the Toy BWR Model: First Results

## 1. Summary

The purpose of the current work is to build the asymmetric fitness genetic algorithm (AFGA) that [spec.md](spec.md) specifies, and to compare it with the reference GA and the correlated phenotype GA (CPGA) on toy model 2.0.0 (`bwr-toy-2.0.0+data.4b40e548443b`, 240-bundle core).  The AFGA is the reference GA with the peak bundle power ratio (PBPR) and cold shutdown margin (SDM) terms of the fitness passed through a log of one plus the fractional margin to the limit, with the weights Pete approved on 2026-12-08 (w− = 160, w+_P = 1, w+_S = 0.2, x_c = 0.5).

The best design of all five AFGA seeds meets both limits (PBPR 0.986 to 0.999), while the reference GA meets them in three of five seeds and the CPGA in two of five.  However, the developers do not attribute this difference to the asymmetric fitness, for three reasons.  First, under the AFGA fitness itself, the reference GA's two designs that violate the PBPR limit by approximately 1% score as high as or higher than the AFGA's best designs.  Second, the PBPR reward is very small (at most 0.014 in F, or approximately 9 effective full-power days (EFPD)), so it cannot pull the search toward margin.  Third, the SDM on model 2.0.0 is three to five times its limit for every design the GAs keep, so the SDM reward is nearly the same offset (0.22 to 0.34 in F) for every good design.  Therefore, with five seeds, the AFGA's 5/5 result is consistent with chance.

The main finding is that, as specified, the AFGA does not penalize a small violation stiffly.  The penalty matches the reference GA's to first order at the limit and is averaged over the 8 depletion states, so a 1% PBPR violation in one or two states costs only 0.16 to 0.32 in F (100 to 200 EFPD), which is about the size of the SDM reward.  Section 5 lists the changes that would make the penalty stiff near the limit, for Pete to decide.

## 2. Implementation

The AFGA is one module, `ssga/afga.py`, that reuses the reference GA's code for everything except the fitness.  The reference GA (`ssga/reference_ga.py`) gained an optional `fitness` argument in `evaluate_population`, `Evaluator` and `run`, with its own fitness as the default; with the default, its results are unchanged, and its 18 tests still pass.  When a fitness returns more values than the reference one, they are copied into each design's result, and the history records the F_ref of the best design and the best F_ref of each generation.

The AFGA fitness (`afga.fitness_terms`) returns the reference GA's terms with F replaced by F_AF, and adds F_ref, the four safety parts (p_pbpr, r_pbpr, p_sdm, r_sdm) and F_AF − F_ref.  Selection, the elite and the hall of fame use F_AF.  The function `afga.score_result` computes F_AF from a stored reference GA or CPGA result, which is possible because the number of depletion states up to the target is fixed by the model (8 states on the 240 core).

The run script `benchmarks/run_afga.py` writes, for each seed, the run file and report (best design, hall of fame under both rankings, history) and `designs_seed<s>.json`, which holds one row for every design in every generation, generation 0 included, with F_AF, F_ref, every term and part, and the core quantities.  Every file carries the toy-model identifier.

The developers added 26 tests in `tests/test_afga.py`.  They cover hand values of λ(x) on both sides of x_c and at x ≤ 0, the continuity of its slope at x_c, every value of Table 1 of the spec, the first-order match with the reference penalty, the loss of the PBPR reward when any state violates, an independent recomputation of F_AF on random genomes over three cycles, F_ref equal to the reference GA's F for the same design, `score_result` against the live value, and a short run in which generation 0 is identical to the reference GA's for the same seed.

## 3. Comparison Runs

The AFGA was run with five seeds (0 to 4) at the reference GA's settings (75 genomes, 75 generations, 8 equilibrium cycles), at approximately 75 s per run.  The reference GA and CPGA results are the committed toy model 2.0.0 runs in `results/cpga/`.  To score their designs with F_AF in every generation, the developers re-ran them with a hook that only reads the results (`benchmarks/afga_rescore_runs.py`); the best F of every generation of all ten re-runs matches the committed history exactly, so the re-scored runs are the committed runs.  `benchmarks/afga_compare.py` builds the comparison in `results/afga/comparison/`.

### 3.1 Converged Equilibrium Cycle

Table 1 gives the best design of each run, selected by each GA's own fitness.

**Table 1.** Best designs on toy model 2.0.0 (quarter-core batch sizes, last equilibrium cycle).  "Meets" means PBPR ≤ 1 and SDM ≥ 0.01 Δk.

| GA | Seed | F_ref | F_AF | PBPR | SDM (Δk) | EFPD | Fresh cost (M$) | Fresh / once / twice | Meets |
|---|---|---|---|---|---|---|---|---|---|
| Reference GA | 0 | 798.835 | 799.162 | 0.9886 | +0.0484 | 429.2 | 24.0 | 20 / 20 / 20 | yes |
| Reference GA | 1 | 799.175 | 799.410 | 0.9876 | +0.0305 | 454.8 | 24.2 | 20 / 20 / 20 | yes |
| Reference GA | 2 | 798.944 | 799.256 | 0.9894 | +0.0451 | 431.7 | 24.0 | 20 / 20 / 20 | yes |
| Reference GA | 3 | 799.444 | 799.705 | 1.0081 | +0.0371 | 501.6 | 28.4 | 24 / 18 / 18 | no |
| Reference GA | 4 | 799.453 | 799.687 | 1.0097 | +0.0325 | 518.0 | 26.6 | 22 / 19 / 19 | no |
| CPGA | 0 | 798.894 | 799.236 | 0.9973 | +0.0545 | 430.4 | 24.0 | 20 / 20 / 20 | yes |
| CPGA | 1 | 799.683 | 799.944 | 0.9997 | +0.0368 | 510.5 | 26.0 | 22 / 22 / 16 | yes |
| CPGA | 2 | 799.583 | 799.874 | 1.0067 | +0.0430 | 513.7 | 25.3 | 21 / 21 / 18 | no |
| CPGA | 3 | 798.445 | 798.662 | 1.0691 | +0.0381 | 525.0 | 26.2 | 22 / 22 / 16 | no |
| CPGA | 4 | 798.924 | 799.158 | 1.0453 | +0.0359 | 524.7 | 25.5 | 21 / 21 / 18 | no |
| AFGA | 0 | 798.835 | 799.159 | 0.9857 | +0.0472 | 431.2 | 23.8 | 20 / 20 / 20 | yes |
| AFGA | 1 | 799.781 | 800.008 | 0.9989 | +0.0310 | 516.2 | 24.8 | 20 / 20 / 20 | yes |
| AFGA | 2 | 798.855 | 799.170 | 0.9875 | +0.0453 | 428.8 | 24.7 | 21 / 20 / 19 | yes |
| AFGA | 3 | 799.052 | 799.377 | 0.9946 | +0.0494 | 442.0 | 24.0 | 20 / 20 / 20 | yes |
| AFGA | 4 | 798.720 | 799.049 | 0.9962 | +0.0510 | 421.0 | 25.8 | 22 / 19 / 19 | yes |

Table 2 gives the means over the five seeds.

**Table 2.** Means (standard deviations) of the best designs over five seeds.

| GA | F_ref | F_AF | PBPR | SDM (Δk) | EFPD | Fresh cost (M$) | Meets |
|---|---|---|---|---|---|---|---|
| Reference GA | 799.170 (0.282) | 799.444 (0.247) | 0.9967 (0.0112) | 0.0387 (0.0078) | 467.0 (40.7) | 25.4 (2.0) | 3/5 |
| CPGA | 799.106 (0.519) | 799.375 (0.536) | 1.0236 (0.0320) | 0.0416 (0.0077) | 500.8 (39.9) | 25.4 (0.9) | 2/5 |
| AFGA | 799.048 (0.426) | 799.353 (0.385) | 0.9926 (0.0057) | 0.0448 (0.0080) | 447.9 (38.9) | 24.6 (0.8) | 5/5 |

The results show that the AFGA's best designs all meet the limits, with a smaller spread in PBPR, a slightly higher SDM and approximately 19 EFPD less cycle length than the reference GA, on average.  However, every difference in the means is smaller than the spread between seeds, and the AFGA does not find better designs by its own measure: the reference GA's best designs average 799.444 in F_AF, against 799.353 for the AFGA's.

### 3.2 Fitness Against Generation

Figure 1 shows the best fitness in the population against generation, by both fitness functions.

![Figure 1](figures/fig2-fitness-vs-generation.png)

**Figure 1.** Best fitness in the population against generation, mean over five seeds (line) and range (band): (a) by the reference GA fitness, F_ref; (b) by the AFGA fitness, F_AF.  Data: `results/afga/comparison/fitness_vs_generation.csv`.

The AFGA and the reference GA start from the same generation 0 for each seed (both draw the same random numbers), and their curves stay close to each other in both panels, by either fitness.  The CPGA rises fastest, as in the CPGA comparison.  Because the AFGA reward adds approximately 0.25 to 0.35 to every good design, panel (b) is shifted up from panel (a) by about that amount for all three GAs, and the ranking of the three GAs is the same in both panels.

### 3.3 Final Population

In the last generation, only 1% to 2% of each population meets the PBPR limit, and the median PBPR is approximately 1.21 for all three GAs.  This is because the constant F0 = 800 makes the roulette selection nearly random (reference GA report, limitation 2), so only the elite and the hall of fame reflect the fitness.  Therefore, a change to the fitness can only show up in the few designs that the elite and the hall of fame keep, which is also why five seeds give a noisy comparison.

## 4. Why the Asymmetry Is Weak in Practice

The breakdown of the safety parts of the best designs explains the results.

1. **The violations are small and in few states.**  The infeasible best designs of the reference GA and the CPGA exceed the PBPR limit in one or two of the 8 states, by 1% to 7%.  Because the penalty is averaged over states, the reference GA charges 0.16 (reference GA seed 3) to 1.38 (CPGA seed 3) in F for them, and the AFGA charges almost the same (0.16 to 1.43), because the log only steepens the penalty for large violations.  In cycle length, 0.16 to 0.32 in F is only 100 to 200 EFPD, and these designs gain more than that in cycle length, which is why both GAs keep them.
2. **The PBPR reward is too small to matter.**  The PBPR of the best designs lies between 0.986 and 1.0, so the reward ln(2 − PBPR) is at most 0.014 in F (approximately 9 EFPD).
3. **The SDM reward is large but nearly constant.**  On model 2.0.0, the SDM is not binding (approximately 0.03 to 0.055 Δk, against 0.01 Δk), so the SDM reward of every good design is 0.22 to 0.34 in F.  The spec chose w+_S = 0.2 for an SDM of approximately 0.015 Δk, which was typical of the v0 model; on model 2.0.0, the same weight gives a reward approximately three to four times larger.  However, because it differs little between good designs, it mostly shifts F rather than changing which design wins, and it slightly favors designs with more SDM over designs with more cycle length.

Therefore, while the AFGA's best designs all met the limits in this run, the developers cannot conclude from five seeds that the asymmetric fitness caused it.  The fitness as specified is, near the limit, essentially the reference GA's fitness plus a near-constant SDM bonus.

## 5. Options for a Stiffer Penalty

Pete asked for a fitness that penalizes a violation stiffly and rewards margin mildly.  The weights of the reward side do what was intended (mild and saturating), but the penalty side is not stiff near the limit.  The developers see three changes, any of which Pete may choose; each keeps F_ref as an output for every design.

1. **Penalize the worst state, not the mean over states.**  With the penalty on the worst state, a 1% violation in any one state costs 1.6 in F (approximately 1,000 EFPD) instead of 0.16 to 0.32.  This is the most direct way to make small violations stiff, and it uses the same quantity as the reward.  It departs from the first-order match with the reference GA, so the AFGA would then differ from it in the penalty as well as the reward.
2. **Raise w−.**  A larger weight on the mean-over-states penalty also stiffens it, but a short violation still counts for only its share of the states.
3. **Cap or retune the SDM reward for model 2.0.0.**  For example, w+_S = 0.05 would put the SDM reward of a typical 2.0.0 design back to approximately 40 EFPD, close to what the spec intended.

Also, five seeds are too few to separate the three GAs, because the seed-to-seed spread of the best F (0.25 to 0.54) is larger than the differences between the GAs.  The developers recommend option 1, with ten seeds per GA, as the next run.

## 6. Limitations

1. Five seeds per GA; the differences in Table 2 are within the seed-to-seed spread.
2. The constant F0 = 800 keeps the roulette selection nearly random for all three GAs, so the fitness acts mostly through the elite and the hall of fame.
3. The reward weights were chosen on the v0 model's SDM values (spec Section 4.2); on model 2.0.0 the SDM reward is approximately three to four times larger than intended.
4. The toy model has no void feedback, so the PBPR and SDM margins are margins in the toy model only.

## 7. Files

- Code: `ssga/afga.py`; `ssga/reference_ga.py` (optional `fitness` argument only).
- Tests: `tests/test_afga.py`.
- Runs: `benchmarks/run_afga.py` → `results/afga/run_seed<s>.{json,txt}`, `designs_seed<s>.json`, `multiseed_summary.{txt,json}`.
- Re-scoring of the reference GA and CPGA runs: `benchmarks/afga_rescore_runs.py` → `results/afga/rescore/`.
- Comparison: `benchmarks/afga_compare.py` → `results/afga/comparison/`.
