# Research Plan: Sexual-Selection Genetic Algorithm Prototype

Prepared 2026-11-29 for the GA Improvement project.  Companion documents: [../literature-review/briefing.md](../literature-review/briefing.md) and [../literature-review/benchmarks.md](../literature-review/benchmarks.md).

## 1. Purpose

The purpose of the current work is to build a working prototype of a sexual-selection genetic algorithm (SSGA) and to determine, with a fair benchmark, whether it improves a nice-to-have performance indicator without giving up the critical one.  In the SSGA, "fitness" scores the critical requirements and alone decides survival and elitism, while "attractiveness" scores a second, nice-to-have indicator and decides which mates the parents preferentially breed with.

## 2. Research Questions

The developers will answer four questions.

1. Does mate choice by attractiveness improve the nice-to-have indicator relative to a standard GA that sees only fitness, at the same evaluation budget?
2. Does it cost anything on the critical criterion, and if so, how much?
3. How does it compare with the established ways of putting one criterion ahead of another, namely an ε-lexicographic GA, a feasibility-first GA and NSGA-II?
4. How sensitive is the result to the strength of the mating bias, and does a strong-to-weak schedule help, as Ishibuchi et al. found for similarity-based mating?

## 3. The Algorithm

The SSGA is a generational, real-coded GA with five steps per generation.

1. **Survival and elitism by fitness only.**  The best E individuals by fitness pass unchanged to the next generation.  Attractiveness plays no part in this step.
2. **Choosing the first parent by fitness.**  The first parent is drawn by binary tournament on fitness.
3. **Choosing the mate by attractiveness.**  A pool of k candidates is drawn by binary tournament on fitness, and the first parent mates with the most attractive candidate in the pool.  The pool size k sets the strength of the mating bias: k = 1 reduces the SSGA to the standard GA, and a large k makes the choice almost purely on attractiveness.  Drawing the candidates by fitness keeps poor solutions from being chosen only for their looks.
4. **Variation.**  Simulated binary crossover (SBX) and polynomial mutation, with the same settings for every algorithm.
5. **Elites breed preferentially.**  A fixed share of the first parents are the elites themselves, so that, as in the original idea, the elites carry their genes forward by mating with attractive partners.

The developers will also test two variants as ablations: an explicit two-sex version (a "choosy" sex chosen by fitness that picks from a "display" sex by attractiveness), and a version where k decreases linearly over the run.

## 4. Baselines

Every algorithm uses the same population size, evaluation budget, crossover and mutation operators and elitism count, so that only the selection scheme differs.

| Baseline | What it does with the nice-to-have indicator |
|---|---|
| Standard GA | Ignores it (the control) |
| Strict lexicographic GA | Uses it only to break exact ties in fitness |
| ε-lexicographic GA | Treats fitness values within a tolerance ε of each other as tied, then ranks by the nice-to-have indicator |
| Feasibility-first GA (Deb's rules) | Treats "fitness within ε of the best known" as a constraint, then ranks by the nice-to-have indicator |
| NSGA-II | Treats both indicators as equal objectives |
| Weighted sum | Ranks by fitness plus a small weight times the nice-to-have indicator |

The strict lexicographic GA is expected to behave like the standard GA on continuous problems, because exact ties in a continuous fitness are rare.  However, the ε-lexicographic and feasibility-first GAs need a tolerance that the user must choose in advance, while the SSGA does not, and this difference is part of what the benchmark will test.

## 5. Test Problems

No published benchmark separates a critical criterion from a nice-to-have one (Section D of the benchmark list), so the developers will adapt four problems.

| ID | Critical (fitness) | Nice-to-have (attractiveness) | Why it is included |
|---|---|---|---|
| T1 | Rastrigin on the first half of the variables | Sphere on the second half | The two criteria do not conflict, so a GA that ignores the second criterion has no reason to optimize it |
| T2 | A function with a ridge of equally good optima | Position along the ridge | Many solutions meet the critical criterion equally well, and the nice-to-have indicator should pick among them |
| T3 | ZDT1 f1 with a tolerance | ZDT1 f2 | The two criteria conflict, and the question is how much nice-to-have can be gained for a small loss in fitness |
| T4 | Welded-beam cost with its constraints | Beam deflection | An engineering design problem in which constraints and cost are critical and stiffness is a preference |

## 6. Metrics and Statistics

The developers will report, for the final population of each run:

- the best fitness (the critical criterion);
- the best attractiveness among individuals whose fitness is within a tolerance of the best fitness found (the "acceptable" set), which is the answer a user would actually pick;
- hypervolume of the final population on both criteria;
- population diversity (mean pairwise distance in decision space).

Each configuration will run 31 times with independent seeds.  Differences will be tested with the Mann-Whitney U test with a Holm correction, and effect sizes will be reported with the Vargha-Delaney A statistic.

## 7. Limitations

The prototype is limited to real-coded problems and a single attractiveness indicator.  The benchmark problems are adapted by the developers, not taken from an established suite, so they may favor one method by construction, and the developers will state which way each problem leans.  The novelty conclusion of the literature review remains provisional until Ronald (1995) and the other three early sources are read in full.

## 8. Changes Made During the Work

The developers made four changes to this plan once the first runs were in, and [report.md](report.md) describes the results.

1. Elite breeding is now given to every generational baseline, not only to the SSGA.  The first runs showed that elite breeding alone caused most of the SSGA's apparent gain in the critical criterion, so a GA without it is kept only as a reference (GA-plain).
2. The default pool size is k = 2 rather than 4, because k = 4 pushed the critical criterion outside the tolerance on T1.  The pool size was chosen on seeds 0 to 30, and every reported result comes from a separate confirmation set of seeds 1000 to 1030.
3. A sensitivity study was added in which the tolerance given to the feasibility-first and ε-lexicographic baselines is scaled by 0.1, 3 and 10.
4. The weighted-sum weight and the problem tolerances are fixed in [`ssga/problems.py`](../../ssga/problems.py), and the annealed variant runs k from 4 down to 1.

## 9. Deliverables

A Python package (`ssga/`) with the algorithm, the baselines and the test problems; a benchmark script that reproduces every table and figure; unit tests; and a results report written for the project.
