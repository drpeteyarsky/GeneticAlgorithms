# Validation Benchmarks: Sexual-Selection Genetic Algorithms for Primary/Secondary Optimization

Prepared 2026-11-29 for the GA Improvement project.

The purpose of this benchmark list is to document the benchmark problems used in the literature reviewed in the companion literature review (literature-review.md).  Reference numbers [Rn] point to Section 11 of that review.

"Expected result" gives the known optimum or front where the problem defines one, together with the results published by the cited papers and their run counts.  Values are exactly as the sources report them, and where the developers could not read a value, the table says so.

In this list, the developers do not choose which benchmarks the project should use.  Therefore, the "Applies to" column only states the kind of algorithm the benchmark was used for.

**Notation**
- x = decision vector, n = number of variables.
- Unless noted, problems are minimized.
- "Front" = Pareto-optimal front.

## A. Multi-objective, continuous

| ID | Description | Source [Rn] | Inputs (units) | Expected result (units, uncertainty) | Applies to |
|---|---|---|---|---|---|
| BM-1 | **ZDT1**: f1 = x1; g = 1 + 9·Σ(i=2..n) xi/(n−1); f2 = g·[1 − √(f1/g)] | R38; definitions read in R37 | n = 30, xi ∈ [0,1] (dimensionless) | Front where xi = 0 for i ≥ 2 (g = 1): f2 = 1 − √f1, f1 ∈ [0,1], convex. Exact analytic front | Two-objective MOEAs; sexed MOEAs (R12 used ZDT1–4 and ZDT6) |
| BM-2 | **ZDT2**: same g; f2 = g·[1 − (f1/g)²] | R38, R37 | n = 30, xi ∈ [0,1] | Front f2 = 1 − f1², non-convex. Exact | As BM-1. Tests concave fronts, where selection of the vector evaluated genetic algorithm (VEGA) fails [R32] |
| BM-3 | **ZDT3**: same g; f2 = g·[1 − √(f1/g) − (f1/g)·sin(10π f1)] | R38, R37 | n = 30, xi ∈ [0,1] | Front where g = 1, made of disconnected pieces (the non-dominated parts of the g = 1 curve). Exact | As BM-1 |
| BM-4 | **ZDT4**: g = 1 + 10(n−1) + Σ(i=2..n)[xi² − 10 cos(4π xi)]; f2 = g·[1 − √(f1/g)] | R38, R37 | n = 10; x1 ∈ [0,1], xi ∈ [−5,5] for i ≥ 2 | Global front f2 = 1 − √f1 at xi = 0. Many local fronts (multimodal) | As BM-1 |
| BM-5 | **ZDT6**: f1 = 1 − exp(−4x1)·sin⁶(4π x1); g = 1 + 9·[Σ(i=2..n) xi/(n−1)]^0.25; f2 = g·[1 − (f1/g)²] | R38, R37 | n = 10, xi ∈ [0,1] | Front f2 = 1 − f1² at xi = 0. Non-convex, solutions non-uniformly spread | As BM-1 |
| BM-6 | **SCH** (Schaffer): f1 = x², f2 = (x−2)² | R37 | n = 1, x ∈ [−10³, 10³] | Pareto set x ∈ [0,2]. Convex front | Two-objective sanity check |
| BM-7 | **FON** (Fonseca–Fleming): f1 = 1 − exp(−Σ(xi − 1/√3)²); f2 = 1 − exp(−Σ(xi + 1/√3)²) | R37 | n = 3, xi ∈ [−4,4] | Pareto set x1 = x2 = x3 ∈ [−1/√3, 1/√3]. Non-convex front | Two-objective |
| BM-8 | **KUR** (Kursawe): f1 = Σ(i=1..n−1) −10 exp(−0.2 √(xi² + xi+1²)); f2 = Σ(i=1..n)(\|xi\|^0.8 + 5 sin(xi³)) | R37 | n = 3, xi ∈ [−5,5] | Non-convex front in three disconnected regions. The source table I read gives no closed-form set | Two-objective |
| BM-9 | **CEC 2009 UF1–UF10** and **DTLZ1–DTLZ7** | R11 | As used in R11: UF7 (2 obj, 30 vars), UF10 (3 obj, 30 vars), DTLZ4/5 (10 obj, 20 vars). Population 120, p_c 0.8, p_m 0.2, 200 generations, 30 runs | Definitions not read in this run. R11 reports: gender approaches not best on UF7/UF10; VGA ≈ NSGA-II; GGA best on maximal GOL for DTLZ6; DTLZ5 runtime ≈ 3 s (GGA/VGA) vs ≈ 7 s (NSGA-II) | Sexed MOEAs vs standard MOEAs, including many objectives |
| BM-10 | **Constrained two-objective problems: CONSTR, SRN, TNK, WATER** (WATER has 5 objectives, 7 constraints) | R37 | Population 100, 500 generations (as used in R37). Definitions not read in this run | Front shapes as described in R37: CONSTR joins the constraint boundary with part of the unconstrained front; TNK front is discontinuous and lies on the constraint boundary | Primary = feasibility, secondary = objectives (constrained-domination) |

## B. Multi-objective, combinatorial

| ID | Description | Source [Rn] | Inputs (units) | Expected result (units, uncertainty) | Applies to |
|---|---|---|---|---|---|
| BM-11 | **Multi-objective 0/1 knapsack (Zitzler–Thiele)**. k knapsacks, each a profit objective and a capacity constraint. Capacity = ½ of total item weight for that knapsack. Infeasible solutions repaired greedily by lowest max profit/weight ratio | R40; used by R28 | k = 2, 3, 4; items = 250, 500, 750. Profits and weights are uncorrelated random integers (interval not legible in the copy the developers read) | Instance-specific. R28, NSGA-II, 2-500 instance, 50 runs: GD 104.67 → 94.67 and hypervolume 3.81 → 3.84 ×10⁸ when similar-parent mating is used (β = 5 vs 1), significant at 99.9% | Mating-restriction / mate-choice MOEAs |
| BM-12 | **Kumar–Banerjee 2-500 knapsack** (maximize profit, minimize weight, one knapsack), **onemax–zeromax (500 bits)**, **2-80 flowshop** (makespan, maximum tardiness, 20 machines) | R28 | As stated | Fronts unknown, except onemax–zeromax, where every feasible solution is Pareto-optimal. R28: range 829.56 → 873.46 at β = 5 on onemax–zeromax | Mating-restriction MOEAs |

## C. Single-objective benchmarks used by sexed / mate-choice GAs

| ID | Description | Source [Rn] | Inputs (units) | Expected result (units, uncertainty) | Applies to |
|---|---|---|---|---|---|
| BM-13 | **Circle TSP**: cities placed on a circle. Fitness = (minimum tour length) / (actual tour length) | R3, R4 | 20, 50, 200, 500 cities. Population 200, p_c 0.75, elitism 0.07, roulette selection, swap mutation; 100 runs | Optimum tour = the circumference (fitness 1.0). R3 off-line measure (standard vs gendered): 20: 0.7382 vs 0.9828 (optimum found in 96 vs 100 runs); 50: 0.2370 vs 0.7189 (0 vs 44); 200: 0.0350 vs 0.1009; 500: 0.0121 vs 0.0265 | Gendered GA vs standard GA |
| BM-14 | **De Jong F2 (Rosenbrock, 2-D)**: f = 100(x² − y)² + (1 − x)² | R3 | x, y ∈ [−2.048, 2.048]; Gray code; population 80; 14 generations | Minimum 0 at (1,1). Note: R3 *maximizes* this function. It reports best values 3905.89 (standard) vs 3905.93 (gendered). Mean population fitness 3515.99 vs 3529.40 (p < 0.01). Best-individual difference not significant (p = 0.7) | Gendered GA |
| BM-15 | **Multimodal F3** (from Rejeb & AbuElhaija): f = x^(1/3)·sin x + y^(1/3)·sin y + c | R3 | x, y ∈ [0,32]; c an arbitrary integer (value used not stated) | Maximized in R3: best 14.977 (standard) vs 14.978 (gendered); mean best individual 14.712 vs 14.736 (p < 0.01). The value depends on c, so it is not portable | Gendered GA |
| BM-16 | **Royal Road (hierarchical)**: 64-bit string; 8 order-8 blocks, 4 order-16, 2 order-32, 1 order-64; coefficient = order | R41; used by R2 (variant not confirmed) | l = 64 bits | Max fitness 256 at the all-ones string. A flat variant (8 order-8 blocks + order-64) has max 128 | Sexual-selection GA (R2) |
| BM-17 | **Multidimensional 0/1 knapsack (Chu–Beasley / OR-Library)** | R39; used by R10 | 270 instances: n = 100, 250, 500 items × m = 5, 10, 30 constraints × tightness 0.25, 0.5, 0.75; 10 instances per set; 30 runs per instance in R10 | Best-known values from the OR-Library (not read here). R10 reports a mean deviation of 0.07% (range 0.00–0.14%) for its sexual-selection fuzzy GA vs 0.54% for the GA of Chu & Beasley | Sexual-selection GA |
| BM-18 | **Deb (2000) constrained single-objective set**: welded beam plus test problems 1–8 | R30 | Definitions not copied here | Best-known objective values as given in R30: welded beam 2.38116; TP1 13.59085; TP2 −1.90513 (R30 later finds −1.91460); TP3 −15; TP4 7049.330923; TP5 680.6300573; TP6 −30665.5; TP7 0.053950; TP8 24.3062091 | Primary = feasibility, secondary = objective |
| BM-19 | **Symbolic regression: Keijzer-1..4, Koza-1, Nguyen-5** | R22 | Keijzer: population 100; Koza and Nguyen: population 500; 100 generations; tournament size 5; 5 mating candidates; 90% crossover; elitism; 50 runs | Mean best fitness (lower is better), standard / mate choice / random: K-1 0.00801 / 0.00595 / 0.00724; K-2 0.00638 / 0.00521 / 0.00621; K-3 0.00715 / 0.00560 / 0.00674; K-4 0.08904 / 0.08339 / 0.08408; Koza-1 0.00064 / 0.00144 / 0.00065; Nguyen-5 0.00149 / 0.00048 / 0.00258 | Mate-choice GP |
| BM-20 | **Symbolic regression: Koza-1, Nguyen-6, Pagie-1** (+ SciPy Diabetes in R23) | R23, R24 | Population 100; 1500 generations; p_c 0.9; p_m 0.05 or 0.10; max depth 17; tournament size 5; 30 runs; no elitism | No significant mean-best-fitness differences between PIMP and the baselines in R24. Unique solutions: PIMP about 84–88%, standard about 62–68% | Mate-choice GP |
| BM-21 | **Deceptive trap (4-bit, L = 100/300/500), NK landscapes (n = 50, k = 2–5), MAX-3-SAT (200 variables, ratio r = 2–5)** | R27 | 60 runs per configuration | R27: D-LIMP was the only method to reach the optimum at L = 500 (79.4% success). VDMGA was best on NK at larger k. All methods were poor on the split-trap variant | Learned mate preference GA |
| BM-22 | **Ten standard functions (sphere, Rosenbrock, Rastrigin, Shekel-type, …), 3-bit deceptive (100 blocks, max 3000), Hamiltonian circuit instances (9–150 vertices)** | R8 | Population 50 and 100 | Deceptive max 3000. R8 reports relative rankings by reproduction mode, not absolute targets | Gender-separation GA |

## D. Primary / secondary (priority) benchmarks

| ID | Description | Source [Rn] | Inputs (units) | Expected result (units, uncertainty) | Applies to |
|---|---|---|---|---|---|
| BM-23 | **Priority-level mixed Pareto-lexicographic test problems**: two modified standard benchmarks, one engineering problem, one hand-crafted problem | R34 | Not read in detail | R34 states that no established priority-level benchmark suite exists. It used GD/IGD-type metrics and the Δ metric, because hypervolume has no agreed form for priority levels | Lexicographic / priority MOEAs. The nearest existing test family for a critical vs nice-to-have split |

**Gap.** The developers found no published benchmark designed for the customer's exact setting, that is, a critical criterion that decides survival and a nice-to-have criterion that drives mating.  This gap remains open.
