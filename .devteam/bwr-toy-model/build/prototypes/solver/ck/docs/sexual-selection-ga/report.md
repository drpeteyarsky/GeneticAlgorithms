# Sexual-Selection Genetic Algorithm: Prototype and Benchmark Results

Prepared 2026-11-29 for the GA Improvement project.  Companion documents: [research-plan.md](research-plan.md), [../literature-review/briefing.md](../literature-review/briefing.md) and the full result tables in [../../results/confirmation/results.md](../../results/confirmation/results.md).

## 1. Summary

The purpose of the current work is to determine whether a sexual-selection genetic algorithm (SSGA) improves a nice-to-have performance indicator without giving up the critical one, when it is compared fairly against the established ways of putting one criterion ahead of another.  In the SSGA, "fitness" scores the critical criterion and alone decides survival and elitism, while "attractiveness" scores the nice-to-have criterion and decides which mate each fitness-selected parent breeds with.

The developers built the SSGA and seven baselines in Python, ran each on four test problems for 31 independent runs, and tested the differences with Mann-Whitney U tests and Holm corrections.  The developers chose the strength of the mating preference on one set of runs (seeds 0 to 30) and report every result in this document from a separate confirmation set (seeds 1000 to 1030), so that the tuning does not flatter the results.

The results show four main findings.

1. When the two criteria do not conflict, the SSGA improves the nice-to-have criterion substantially and at no measurable cost to the critical one.  On T1 the median best nice-to-have value falls from 84.3 for the standard GA to 23.6 for the SSGA, and on T2 it falls from 14.9 to 3.2, with effect sizes of A = 0.97 and 0.93.
2. When the two criteria conflict, the SSGA gives no significant gain on the nice-to-have criterion (T3 and T4).  This is because survival ignores attractiveness, so the offspring that inherit an attractive parent's genes but lose fitness are removed in the next generation.
3. A GA that is told the acceptable tolerance on the critical criterion (feasibility-first or a weighted sum) beats the SSGA on the nice-to-have criterion by one to two orders of magnitude on T1 and T2.  However, when that tolerance is overstated by a factor of 3, the feasibility-first GA meets the critical requirement in only 45% of T1 runs and 32% of T3 runs, while the SSGA, which never uses the tolerance, meets it in 100% and 90% of runs.
4. The strength of the mating preference (i.e., the pool size k, the number of fitness-selected candidates the parent chooses among) must be kept weak.  A pool of k = 2 works on all four problems, while k ≥ 4 breaks the critical criterion on the multimodal T1 and k ≥ 6 breaks it on T3.

Therefore, while the SSGA does not beat a GA that knows the user's tolerance, it is a low-risk addition to a fitness-only GA, and it is most useful when the user cannot state in advance how much of the critical criterion can be traded away.

## 2. The Algorithm

The SSGA is a generational, real-coded GA.  Each generation, the five best individuals by fitness pass unchanged to the next generation, and the remaining 95 places are filled with offspring.  For each pair of offspring, the first parent is chosen by binary tournament on fitness, or, with probability 0.2, drawn directly from the elites, so that the elites breed preferentially as in the original idea.  The mate is the most attractive of k candidates, each of which is itself drawn by binary tournament on fitness.  Drawing the candidates by fitness prevents an unfit individual from being chosen only for its attractiveness, and infeasible candidates are never preferred over feasible ones.

The pool size k sets the strength of the preference.  With k = 1 the mate is an ordinary fitness tournament winner, and the SSGA reduces exactly to the standard GA (a unit test confirms that the two produce identical populations).  The developers use k = 2 as the default, based on the sweep in Section 5.

Two variants were also tested: an explicit two-sex version, in which a "choosy" sex selected by fitness chooses mates from a "display" sex, and an annealed version, in which k falls linearly from 4 to 1 over the run, following the strong-to-weak schedule that Ishibuchi et al. found effective for similarity-based mating.  Neither variant showed a consistent advantage over the single-population SSGA, so the rest of this document reports the default SSGA unless stated otherwise.

The code is in [`ssga/`](../../ssga), and [`ssga/algorithms.py`](../../ssga/algorithms.py) holds the algorithm and every baseline.

## 3. Benchmark Design

### 3.1 Baselines

Every algorithm uses a population of 100, a budget of 20,000 evaluations, simulated binary crossover (distribution index 15, probability 0.9) and polynomial mutation (distribution index 20, probability 1/n per variable).  Every generational algorithm also uses the same elitism and the same elite breeding, so that the GA and the SSGA differ only in how the mate is chosen.

| Name | Ranking used for selection |
|---|---|
| GA-plain | Critical criterion only, without elite breeding |
| GA | Critical criterion only, with elite breeding (the direct control for the SSGA) |
| Lex | Strict lexicographic: the nice-to-have criterion breaks exact ties only |
| EpsLex | ε-lexicographic: individuals within the tolerance of the population's best critical value are tied, then ranked by the nice-to-have criterion |
| FeasFirst | Feasibility-first (Deb's rules): "critical value ≤ optimum + tolerance" is a hard requirement, then the nice-to-have criterion is minimized |
| Weighted | Critical value plus a small weight times the nice-to-have value |
| NSGA-II | Both criteria as equal objectives, with constrained domination |
| SSGA | Critical criterion only for survival; mate chosen by attractiveness, k = 2 |

The FeasFirst and EpsLex baselines are given the same tolerance that the measures use to define an acceptable solution, and FeasFirst is also given the known optimum.  This is a conservative choice for the comparison, because it gives those baselines information that a user may not have.  Section 6 relaxes it.

### 3.2 Test Problems

No published benchmark separates a critical criterion from a nice-to-have one, so the developers adapted four problems.  All criteria are minimized, and a solution is "acceptable" when it is feasible and its critical value is within a tolerance of the known optimum.

| ID | Critical criterion | Nice-to-have criterion | Tolerance | Relationship |
|---|---|---|---|---|
| T1 | Rastrigin function on variables 1 to 10 (multimodal) | Sphere function on variables 11 to 20 | 1.0 | Independent |
| T2 | (‖x‖ − 3)², zero everywhere on a 10-dimensional sphere of radius 3 | Squared distance to the point (3, 0, …, 0) on that sphere | 0.001 | Many equally fit solutions; the nice-to-have picks one |
| T3 | ZDT1 f2, 30 variables | ZDT1 f1 | 0.05 | Conflicting; best acceptable nice-to-have value is 0.9025 |
| T4 | Welded-beam fabrication cost with seven constraints | End deflection of the beam | 5% of 1.724852 | Conflicting engineering design |

### 3.3 Measures

The developers report five measures for the final population of each run: the best critical value; the share of runs that find an acceptable solution; the best nice-to-have value among acceptable solutions (the answer a user would pick); the best nice-to-have value among solutions within the tolerance of that run's own best critical value; and the normalized hypervolume (i.e., the share of a reference box in the two-criterion space that the population dominates).  Each SSGA variant is compared with each baseline by a two-sided Mann-Whitney U test, Holm-corrected within each problem and measure, and the effect size is reported as the Vargha-Delaney A (i.e., the probability that an SSGA run beats a baseline run, where 0.5 means no difference).

## 4. Results

Table 1 summarizes the confirmation runs.  Each cell gives the median best critical value, and then the median best nice-to-have value within the tolerance of the run's own best critical value.

**Table 1.**  Median best critical value / median best nice-to-have value, 31 confirmation runs

| Algorithm | T1 | T2 | T3 | T4 |
|---|---|---|---|---|
| GA-plain | 0.0681 / 70.5 | 2.2e-16 / 12.8 | 0.146 / 0.991 | 1.743 / 0.0133 |
| GA | 0.0040 / 84.3 | 2.2e-21 / 14.9 | 0.0034 / 0.964 | 1.745 / 0.0134 |
| Lex | 0.0040 / 82.2 | 2.2e-21 / 14.9 | 0.0034 / 0.964 | 1.745 / 0.0134 |
| EpsLex | 0.310 / 0.115 | 1.2e-11 / 0.0041 | 0.171 / 0.921 | 1.738 / 0.0113 |
| FeasFirst | 0.0392 / 0.920 | 8.5e-12 / 0.0039 | 0.0172 / 0.953 | 1.746 / 0.0119 |
| Weighted | 0.0206 / 1.08 | 3.6e-13 / 0.00011 | 0.0030 / 0.964 | 1.741 / 0.0132 |
| NSGA-II | 7.01 / 0.788 | 1.4e-16 / 0.00066 | 0.459 / 0.933 | 1.758 / 0.0109 |
| **SSGA** | **0.0044 / 23.6** | **9.4e-16 / 3.20** | **0.0086 / 0.973** | **1.733 / 0.0132** |

### 4.1 Against the standard GA

The SSGA improves the nice-to-have criterion on both problems where the criteria do not conflict.  On T1, the nice-to-have value falls from 84.3 to 23.6 (A = 0.97, significant), while the critical value is unchanged (0.0040 versus 0.0044, not significant), and every SSGA run finds an acceptable solution.  On T2, the nice-to-have value falls from 14.9 to 3.2 (A = 0.93, significant).  The SSGA's critical value on T2 is significantly worse in a statistical sense (on the order of 10⁻¹⁵ versus 10⁻²¹), but both are some twelve orders of magnitude inside the tolerance, so the difference has no practical effect.

On the conflicting problems, the SSGA shows no significant change in the nice-to-have criterion relative to the GA (A = 0.43 on T3 and 0.64 on T4 for the acceptable-set measure).  However, on T4 the SSGA finds an acceptable design in 100% of runs, compared with 81% for the GA, and its hypervolume is significantly larger (A = 0.77).  The SSGA also keeps a more diverse population than the GA on all four problems (median normalized pairwise distance 0.19 versus 0.15 on T1 and 0.22 versus 0.10 on T2), which is consistent with the diversity gains reported in the literature.

### 4.2 Against the priority-ranking baselines

The baselines that are told the tolerance perform best on the nice-to-have criterion.  On T1, FeasFirst reaches a nice-to-have value of 0.92 and the weighted sum reaches 1.08, compared with 23.6 for the SSGA, and on T2 both reach values below 0.004, compared with 3.2.  These methods trade some of the critical criterion for this gain (on T1, FeasFirst stops at a critical value of 0.039 and EpsLex at 0.31, against 0.0044 for the SSGA), but by construction any critical value inside the tolerance is acceptable to the user.

EpsLex is unreliable on the harder problems.  This is because its tolerance window is measured from the population's current best critical value, so the window can drift upward when the population chases the nice-to-have criterion, which results in only 74% acceptable runs on T1 and 3% on T3.  NSGA-II, which treats the two criteria as equals, finds no acceptable solution in any run of T1 or T3, which confirms that a pure Pareto approach is not suited to a strict critical-first priority.

### 4.3 Where the gains come from

The comparison of GA-plain and GA shows that elite breeding alone, not mate choice, causes the largest improvement in the critical criterion.  On T3, giving 20% of the first-parent slots to the elites reduces the median critical value from 0.146 to 0.0034 and raises the acceptable runs from 6% to 97%.  The developers note this because an SSGA compared only with GA-plain would appear to improve the critical criterion substantially, when in fact the improvement belongs to elite breeding.

## 5. Strength of the Mating Preference

Figure 1 shows the effect of the pool size k on both criteria for the tuning runs.  The critical criterion is robust at k = 2 on every problem.  However, at k = 4 the median critical value on T1 rises above the tolerance (2.03 against a tolerance of 1.0), and at k = 6 the same happens on T3.  This is because strong mate choice draws the mates from a narrow, attractive part of the population, which pulls the offspring away from the regions where the critical criterion improves, and the effect is strongest where the critical criterion is multimodal (T1).

On T2, in contrast, a stronger preference keeps improving the nice-to-have criterion without harming the critical one, down to 2.8 × 10⁻⁶ at k = 12.  Therefore, the best k depends on the problem, and k = 2 is a cautious default that kept the critical criterion within the tolerance in at least 90% of runs on every problem, rather than the best value for each.

![Figure 1](../../results/tuning/fig1-mating-bias.png)

**Figure 1.**  Median best critical value (top; T4 shows the distance from the optimum) and median best nice-to-have value within the tolerance (bottom) against pool size k, tuning runs (seeds 0 to 30).

Figure 2 shows the convergence of the standard GA, FeasFirst and the SSGA in the confirmation runs.  The SSGA tracks the GA closely on the critical criterion while moving steadily down on the nice-to-have criterion on T1 and T2.

![Figure 2](../../results/confirmation/fig2-convergence.png)

**Figure 2.**  Median best critical value (top) and median best nice-to-have value within the tolerance (bottom) against evaluations, confirmation runs.

## 6. Sensitivity to a Misstated Tolerance

The FeasFirst and EpsLex baselines depend on a tolerance that the user must state in advance, and FeasFirst also needs the optimum of the critical criterion.  The developers therefore repeated the confirmation runs with the tolerance given to those baselines scaled by 0.1, 3 and 10, while the measures kept the true tolerance.  Table 2 gives the share of runs that find an acceptable solution.

**Table 2.**  Share of runs with an acceptable solution when the tolerance given to the baseline is scaled

| Problem | FeasFirst ×0.1 | FeasFirst ×1 | FeasFirst ×3 | FeasFirst ×10 | EpsLex ×3 | SSGA (no tolerance) |
|---|---|---|---|---|---|---|
| T1 | 100% | 100% | 45% | 6% | 3% | 100% |
| T2 | 100% | 100% | 100% | 100% | 100% | 100% |
| T3 | 97% | 97% | 32% | 0% | 0% | 90% |
| T4 | 81% | 81% | 87% | 74% | 84% | 100% |

The results show that overstating the tolerance makes the priority-ranking baselines give up the critical criterion on T1 and T3, which is the failure the user most needs to avoid.  However, understating the tolerance by a factor of 10 costs those baselines only part of their advantage: on T1, FeasFirst then reaches a nice-to-have value of 7.6, which is still better than the SSGA's 23.6.  Therefore, while the SSGA is not the best choice when the tolerance is known, it is the safer choice when the tolerance is uncertain and an error would be on the loose side.

## 7. Limitations

The current work has five limitations that the developers want to state plainly.

1. The four test problems were adapted by the developers, not taken from an established suite, and two of them (T1 and T2) have criteria that do not conflict, which is the case where the SSGA works best.
2. The pool size was tuned on the same four problems, although on separate seeds, so k = 2 may not transfer to other problems.
3. The budget of 20,000 evaluations and the population of 100 are fixed.  The ranking of the algorithms may change at larger budgets, where the tolerance-aware baselines have more time to use their advantage.
4. Only real-coded problems with one nice-to-have criterion were tested.
5. The novelty conclusion of the literature review remains provisional until Ronald (1995) and the other three early sources are read in full.

## 8. Recommendations and Future Work

Based on the current results, the developers recommend the SSGA as an addition to a fitness-only GA when the nice-to-have criterion matters but no acceptable tolerance on the critical criterion can be stated.  When the tolerance is known, a feasibility-first or weighted-sum GA must be preferred.

Future work will build on the current results in three directions.  First, an adaptive pool size could raise k while the critical criterion is not improving and lower it when progress resumes, which may capture the T2 gains without the T1 losses.  Second, the SSGA could be combined with a small survival tie window, so that attractive offspring that are nearly as fit as their parents are not removed, which addresses the weak pressure found on the conflicting problems.  Third, the developers will test the SSGA on an application problem from the project, where the split between critical and nice-to-have criteria comes from a real design need rather than from a constructed benchmark.

## 9. Reproducing the Results

```
pip install -r requirements.txt
python -m pytest tests
python benchmarks/run_benchmark.py --seeds 31 --seed-offset 0 --sweep-k 1 3 4 6 8 12 --out results/tuning/raw.json.gz
python benchmarks/analyze.py --raw results/tuning/raw.json.gz --out results/tuning
python benchmarks/run_benchmark.py --seeds 31 --seed-offset 1000 --sweep-k 1 4 8 --sweep-tol 0.1 3 10 --out results/confirmation/raw.json.gz
python benchmarks/analyze.py --raw results/confirmation/raw.json.gz --out results/confirmation
```

Each benchmark command takes about one minute on four cores.
