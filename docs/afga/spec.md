# Asymmetric Fitness Genetic Algorithm (AFGA): Specification

**Status:** Approved by Pete (2026-12-08) with w+_P = 1 and w+_S = 0.2.  The build and the first results are in [report.md](report.md).

## 1. Summary

The purpose of the current work is to specify a third genetic algorithm (GA) variant, the asymmetric fitness GA (AFGA), for comparison with the reference GA and the correlated phenotype GA (CPGA) on the toy boiling water reactor (BWR) core-loading problem.  The AFGA is the reference GA with one change: the two safety terms in the fitness, the peak bundle power ratio (i.e., PBPR, the peak bundle power over the 9.0 MWt bundle power limit) and the cold shutdown margin (SDM), pass through a logarithm of the parameter's ratio to its limit.  Therefore, a design is rewarded, mildly and with diminishing returns, for margin to a limit, and it is penalized stiffly, and increasingly so, for violating a limit.  The genome, operators, selection, elitism, hall of fame, population and generation settings, and every other fitness term stay exactly as in the reference GA, so that any difference between the two comes from the fitness alone.

The developers checked the ratio Pete proposed.  The SDM ratio (SDM / SDM_min) has the right orientation, but the PBPR (peak / limit) is inverted, and simply inverting it to limit / peak gives a penalty that is softer than the reference GA's for large violations.  The ratio that gives the intended shape for the PBPR is shifted by 1: x = 2 − PBPR (i.e., one plus the fractional margin to the limit).  Also, the logarithm has the same slope on both sides of x = 1, so near the limit it rewards margin exactly as strongly as it penalizes a violation.  Therefore, the asymmetry Pete is after must come mostly from separate weights for the reward side (w+) and the penalty side (w−); the logarithm then supplies the shape away from the limit.  Section 3 gives the details, and Section 4 gives the proposed fitness function.

## 2. The Reference GA Safety Terms

The reference GA (`ssga/reference_ga.py`, [docs/reference-optimizer/report.md](../reference-optimizer/report.md)) scores the last equilibrium cycle with the form of Equation (1) of Mueterthies et al. [1]:

F_ref = −100 f_k − 160 f_pbpr − 160 f_sdm + 1 f_eoc − 0.2 f_cost + F0,

where f_k is the mean of |1 − k_eff| (rodded) over the depletion states up to the 620 effective full-power day (EFPD) target, f_pbpr is the mean of max(0, PBPR_s − 1) over the same states s, f_sdm is max(0, SDM_min − SDM) / SDM_min at the beginning of cycle (BOC) with SDM_min = 0.01 Δk, f_eoc is the cycle length divided by 620 EFPD, f_cost is the fresh-fuel cost divided by 28.8 M$, and F0 = 800.  Any genome with F below 10⁻³ gets a selection weight of 10⁻³.

Both safety terms in F_ref are one-sided: they are zero for any design that meets the limit, so a design with a PBPR of 0.80 scores the same as one with a PBPR of 0.999.  This is the property the AFGA changes.

One scale matters for everything that follows.  The cycle-length term has a weight of 1 on L / 620, so one unit of F is worth 620 EFPD of cycle length, and 0.1 units of F is worth 62 EFPD.  The best reference GA designs of the five-seed run (model v0) span only approximately 0.8 units of F (798.9 to 799.7).  Therefore, any reward for margin must be small in absolute terms, or it will swamp the cycle-length and cost terms.

## 3. Checking the Ratio

### 3.1 Orientation

For the log to be positive with margin and negative with a violation, its argument x must exceed 1 when the design has margin and fall below 1 when it violates the limit.

- **SDM.**  The limit is a minimum, so x = SDM / SDM_min is above 1 with margin.  This orientation is correct as Pete proposed it.
- **PBPR.**  The limit is a maximum, and PBPR = peak / limit is below 1 with margin.  Therefore, ln(PBPR) has the wrong sign: it would reward violations and penalize margin.  The ratio must be turned around.

### 3.2 Inverted or Shifted

There are two ways to turn the PBPR around, and they do not behave the same away from the limit.

- **Inverted, x = limit / peak = 1 / PBPR.**  The sign is right, but in terms of the peak power itself the penalty, −ln(1/PBPR) = ln(PBPR), grows more slowly than linearly.  At a PBPR of 1.5 it gives 160 × 0.405 = 64.9, which is softer than the reference GA's linear 160 × 0.5 = 80 (Figure 1a).  The stiffening of the log only appears in the ratio, which is compressed toward zero; it does not appear in the physical quantity.
- **Shifted by 1, x = 2 − PBPR = 1 + (limit − peak) / limit.**  This is one plus the fractional margin to the limit, which is linear in the peak power.  The penalty, −ln(2 − PBPR), grows faster than linearly as the violation grows, which is the stiffening Pete wants (Figure 1a).

The SDM ratio already has this form: SDM / SDM_min = 1 + (SDM − SDM_min) / SDM_min, and it is linear in the SDM.  Therefore, the developers propose to use one definition for both parameters: x = 1 + (signed margin to the limit) / (limit), with the margin positive on the safe side.  Pete's suspicion that the ratio needed to be inverted or shifted was correct; for the PBPR, it needs to be shifted.

### 3.3 Where the Log Is Undefined

The log is undefined at x ≤ 0, which happens for a PBPR of 2 or more and for any SDM of zero or below.  The reference loading pattern of the data file, for example, had an SDM of −0.0163 Δk on the v0 model, and random genomes in early generations reach such values.  Therefore, the developers propose a log with a linear continuation, λ(x), that follows ln(x) down to x_c = 0.5 and continues below x_c along the straight line with the same value and slope:

λ(x) = ln(x) for x ≥ 0.5,
λ(x) = ln(0.5) + (x − 0.5) / 0.5 for x < 0.5.

The function is smooth (its first derivative is continuous), defined for every x, and its slope below x_c stays at twice the slope at the limit.  The cutoff of 0.5 corresponds to a PBPR of 1.5 or an SDM of 0.005 Δk, which is beyond the range where a design is close to being acceptable.

### 3.4 The Asymmetry Near the Limit

Near x = 1, ln(x) ≈ (x − 1) − (x − 1)² / 2.  The first-order term has the same slope on both sides, so a pure log, with a single weight, rewards 1% of margin almost exactly as much as it penalizes a 1% violation: with a weight of 160, a PBPR of 0.99 would earn +1.61 and a PBPR of 1.01 would lose −1.61.  The second-order term only separates the two sides when the margin or violation is large (on the order of 10% or more).  Therefore, the log alone does not penalize small violations stiffly relative to the reward for small margins.

There is a second problem with one weight.  With a weight of 160 on the reward, a PBPR of 0.90 would earn approximately 16.9 units of F, which equals approximately 10,000 EFPD of cycle length under the reference weights.  The GA would then minimize the peak power at the expense of everything else.

Therefore, the developers propose separate weights: the reference GA's weight, w− = 160, on the penalty side, and a much smaller weight, w+, on the reward side.  The ratio w− / w+ sets the asymmetry at the limit, and the curvature of the log sets how the reward saturates and how the penalty stiffens away from the limit.

## 4. Proposed AFGA Fitness

### 4.1 Definition

For each depletion state s up to the 620 EFPD target, and at BOC for the SDM, define

x_P,s = 2 − PBPR_s,
x_S = SDM / SDM_min,

and split each log term into its penalty and reward parts:

p_pbpr = mean over s of max(0, −λ(x_P,s)),
r_pbpr = max(0, λ(min over s of x_P,s)),
p_sdm = max(0, −λ(x_S)),
r_sdm = max(0, λ(x_S)).

The AFGA fitness is then

F_AF = −100 f_k − w− p_pbpr − w− p_sdm + w+_P r_pbpr + w+_S r_sdm + 1 f_eoc − 0.2 f_cost + F0,

with w− = 160, w+_P = 1, w+_S = 0.2, x_c = 0.5 and F0 = 800, and the same selection floor of 10⁻³ as the reference GA.  The f_k, f_eoc and f_cost terms are those of the reference GA, unchanged.

Two choices in this definition are deliberate:

1. **The penalty is averaged over states, as in the reference GA.**  Therefore, near the limit, p_pbpr ≈ f_pbpr and p_sdm ≈ f_sdm to first order, and the AFGA penalizes a small violation exactly as the reference GA does.  The only difference on the penalty side is the stiffening for larger violations.
2. **The PBPR reward uses the worst state of the cycle.**  The margin that counts for a design is the smallest margin over the cycle, so the reward is based on the peak PBPR, and a design with any state over the limit earns no reward at all.  Averaging the reward over states would let a design earn credit for low peaking early in the cycle while it violates the limit late.

### 4.2 Choice of the Reward Weights

The reward weights are set by what margin should be worth in cycle length, using the exchange rate of Section 2 (one unit of F = 620 EFPD).  The developers chose them so that a typical margin earns the equivalent of a few tens of EFPD: a PBPR of 0.95 earns 0.049 (30 EFPD) with w+_P = 1, and an SDM of 0.015 Δk earns 0.081 (50 EFPD) with w+_S = 0.2.  The SDM needs the smaller weight because it is normalized by a small limit (0.01 Δk): 50% margin in SDM is common, while 50% margin in PBPR does not occur, so equal weights would make the SDM reward approximately five times larger than the PBPR reward over the range the GA explores.

Table 1 gives the contribution of each safety term to F for the reference GA and the proposed AFGA, and Figure 1 plots them.

**Table 1.** Contribution of the safety terms to the fitness, reference GA and proposed AFGA (w− = 160, w+_P = 1, w+_S = 0.2, x_c = 0.5).  For the PBPR, all states are taken at the value shown.  The EFPD equivalent is the contribution × 620.

| PBPR | Reference GA | Pure log, 160 ln(limit / peak) | AFGA | AFGA, EFPD equivalent |
|---|---|---|---|---|
| 0.80 | 0 | +35.70 | +0.182 | +113 |
| 0.90 | 0 | +16.86 | +0.095 | +59 |
| 0.95 | 0 | +8.21 | +0.049 | +30 |
| 0.99 | 0 | +1.61 | +0.010 | +6 |
| 1.00 | 0 | 0 | 0 | 0 |
| 1.01 | −1.60 | −1.59 | −1.61 | −997 |
| 1.05 | −8.00 | −7.81 | −8.21 | −5,088 |
| 1.10 | −16.00 | −15.25 | −16.86 | −10,452 |
| 1.30 | −48.00 | −41.98 | −57.07 | −35,382 |
| 1.50 | −80.00 | −64.87 | −110.90 | −68,761 |

| SDM (Δk) | Reference GA | AFGA | AFGA, EFPD equivalent |
|---|---|---|---|
| 0.0300 | 0 | +0.220 | +136 |
| 0.0200 | 0 | +0.139 | +86 |
| 0.0150 | 0 | +0.081 | +50 |
| 0.0110 | 0 | +0.019 | +12 |
| 0.0100 | 0 | 0 | 0 |
| 0.0090 | −16.00 | −16.86 | −10,452 |
| 0.0075 | −40.00 | −46.03 | −28,538 |
| 0.0050 | −80.00 | −110.90 | −68,761 |
| 0.0000 | −160.00 | −270.90 | −167,961 |
| −0.0163 | −420.80 | −792.50 | (below the selection floor) |

![Figure 1](figures/fig1-safety-terms.png)

**Figure 1.** Contribution of the PBPR and SDM terms to the fitness: (a, b) over the full range, where the penalty side dominates; (c, d) zoomed onto the margin side, where the AFGA reward is visible.  The dotted line in (a, c) is the pure log of the inverted ratio, limit / peak, with one weight of 160 on both sides.  Script: `docs/afga/calcs/plot_safety_terms.py`.

The results show the intended asymmetry.  At the limit, the penalty slope is 160 per unit of x and the reward slope is 1 (PBPR) or 0.2 (SDM), so a violation costs 160 to 800 times as much as the same margin earns.  Away from the limit, the reward saturates (doubling the SDM margin from 0.015 to 0.020 Δk adds less than doubling the reward), while the penalty grows faster than linearly, up to twice the reference GA's slope below x_c.

### 4.3 Effect on the Selection Pressure

The rewards add at most a few tenths of a unit to F, and the penalties have the same scale as in the reference GA, so the AFGA keeps the reference GA's constant F0 = 800 and its weak roulette-selection pressure among feasible designs.  However, among feasible designs the rewards are comparable to the spread of F between the best reference GA designs (approximately 0.8 units), so they will change which feasible designs are selected and kept as elites, which is the point of the variant.  Because cycle length is cheap under the weights of [1], the developers expect the AFGA to trade some cycle length for margin; the comparison should show how much.

## 5. Everything Else Is the Reference GA

The AFGA uses, without change, the reference GA's regions, four-part genome, fixed batch map, equilibrium evaluation (8 cycles, last cycle scored), region and two-point crossover, six mutation moves, fitness-proportional selection with the 10⁻³ floor, one elite per generation, five-member hall of fame, 75 genomes, 75 generations, crossover probability 0.8 and mutation probability 0.2.  The elite and the hall of fame are ranked by F_AF.  The AFGA runs on toy model 2.0.0 (240-bundle core) with the same seeds as the reference GA and the CPGA.

Because the AFGA draws the same random numbers as the reference GA, generation 0 of each seed is identical in the two GAs, and F_ref of each generation-0 genome must match the reference GA's value exactly.  The developers will use this as a check that only the fitness differs.

## 6. Outputs

For every design evaluated, in every generation, the AFGA writes both fitness values and all of their parts:

- F_AF (used for selection), F_ref (the reference GA fitness of the same design, kept for comparison), and F_AF − F_ref;
- the reference GA terms f_k, f_pbpr, f_sdm, f_eoc and f_cost;
- the AFGA safety parts p_pbpr, r_pbpr, p_sdm and r_sdm;
- the peak PBPR, SDM, cycle length, fresh cost and batch sizes of the last cycle, as the reference GA already reports them;
- the toy-model identifier (for model 2.0.0 on the 240 core, `bwr-toy-2.0.0+data.4b40e548443b`), as the CPGA rerun rules require.

The per-generation history adds the best F_AF, the mean F_AF, the F_ref of the best F_AF design, and the best F_ref in the population.  The hall of fame is reported under both rankings.

The reference GA already keeps the per-state PBPR (`pbpr_states`) and the SDM of every design, so F_AF can be computed afterward for any reference GA or CPGA design.  Therefore, the comparison can score all three GAs with both fitness functions.

## 7. Comparison

The comparison uses the outputs Pete asked for in the CPGA work: the converged equilibrium cycle and fitness versus generation.

1. Run the AFGA, the reference GA and the CPGA on toy model 2.0.0 with five seeds each (the reference GA and CPGA runs come from the CPGA rerun thread, so that no model identifiers are mixed).
2. For the best design of each run, report the PBPR, the SDM, the cycle length, the fresh cost, the batch sizes, the equilibrium residual, F_ref and F_AF.
3. Plot F_ref and F_AF of the best design against generation for all three GAs (two panels), and the number of feasible designs against generation.
4. Report the distribution of PBPR and SDM margins over the final population and the hall of fame of each GA, to show whether the AFGA moves the population away from the limits, and at what cost in cycle length.

## 8. Implementation Plan

After Pete approves Section 4, the developers will build:

- `ssga/afga.py`: an `afga_terms(m, r)` function for the safety parts, a `fitness_terms` that returns both F_AF and F_ref, and a `run` that reuses the reference GA's code with the AFGA fitness used for selection.  The reference GA's results do not change; it only gains an optional `fitness` argument (default: its own fitness) so that the AFGA can pass its fitness in.
- `benchmarks/run_afga.py`: the five-seed driver, writing the model identifier into every output file.
- `tests/test_afga.py`: hand-worked values of λ(x) on both sides of x_c and at x ≤ 0; Table 1 values; continuity of λ and its slope at x_c; p ≈ f to first order at the limit; F_ref identical to the reference GA for the same design; identical generation 0 for the same seed; and no reward when any state violates the PBPR limit.
- `docs/afga/report.md`: results and the comparison of Section 7.

## 9. Decisions for Pete

1. **The fitness function of Section 4.1**, with the shifted PBPR ratio, the linear continuation below x_c = 0.5, the penalty averaged over states, and the reward on the worst state.
2. **The reward weights.**  The developers recommend w+_P = 1 and w+_S = 0.2 (a typical margin is worth a few tens of EFPD).  The alternatives are equal weights (w+_P = w+_S = 1, which makes the SDM reward dominate) or a single weight of 160 on both sides as in a pure log (which makes margin worth thousands of EFPD).
3. **The penalty weight.**  The developers recommend keeping w− = 160, so that the AFGA and the reference GA agree on small violations and differ only in the reward and the stiffening.  A larger w− would make the AFGA stiffer than the reference GA even at the limit, but then the comparison would mix two changes.

## 10. Limitations

1. The reward weights are a judgment about how much margin is worth in cycle length; they are not derived from an operating or economic basis.  The comparison will show how sensitive the results are only if the developers also run a second set of weights.
2. Under the weights of [1], cycle length is cheap, so even a small margin reward will compete mostly with cycle length and fresh cost rather than with the penalties.
3. The cutoff x_c = 0.5 sets where the stiffening stops growing.  It affects only designs far from acceptable, which already sit at or near the selection floor.
4. The toy model has no void feedback, and the PBPR and SDM it predicts are surrogate values, so the margins the AFGA finds are margins in the toy model only.

## References

[1] Mueterthies et al., "Design of BWR Equilibrium Cycles Using GAs with PARCS and Neural Network Surrogates," Nucl. Technol. (2026).
