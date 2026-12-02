# Briefing: Literature Review of Sexual-Selection Genetic Algorithms

Prepared 2026-11-29 for the GA Improvement project.  Supporting files: [literature-review.md](literature-review.md) (41 references) and [benchmarks.md](benchmarks.md) (23 benchmark problems).

## 1. Purpose

The purpose of the current work is to determine whether published genetic algorithms (GAs) already use sexes or sexual attractiveness to optimize a problem along two dimensions, and what that literature implies for the proposed approach.  In the proposed approach, fitness scores the critical requirements and decides survival and elitism, while "sexual attractiveness" scores a second, nice-to-have performance indicator and decides which individuals the elites preferentially breed with.  The developers searched the peer-reviewed literature, technical reports, theses and preprints, and an independent reviewer then checked the key citations against their sources.

## 2. Bottom Line

The developers found no published GA that combines the two features of the proposed approach.  Each of the nearest neighbors shares one part of the idea, but none uses a critical criterion for survival and elitism together with a separate, user-defined nice-to-have criterion for mate choice.  However, four of the oldest and closest sources (Ronald 1995, Lis and Eiben 1997, Goh et al. 2003 and Allenson 1992) could not be read in full, so the novelty conclusion is provisional until those texts are obtained.

The reported benefits of sexes and mate choice are modest and problem-dependent.  Most studies report improved population diversity, while gains in final fitness are often small or not statistically significant.  Therefore, while the literature supports the mechanism, it does not promise large performance gains, and any prototype must be compared against strong baselines.

## 3. What the Literature Contains

The literature falls into three families, plus a fourth body of work that handles priorities without sexes.

**Sexes tied to objectives.**  Lis and Eiben's multi-sexual GA (1997) assigns one sex to each objective and draws one parent from each sex, and Kowalczuk and Białaszewski (2017) and Dreżewski and Siwik (2008) extend that idea with "genetic genders" and agent-based mate preferences.  These methods treat all objectives as equal partners in a Pareto sense (i.e., no objective outranks another).  On the standard ZDT and UF test problems, the non-dominated sorting genetic algorithm II (NSGA-II) matched or beat the sexed algorithms at the end of the run, although the sexed algorithms progressed faster early and ran quickly on some many-objective problems.

**Sexes with different selection rules on the same fitness.**  Sánchez-Velazco and Bullinaria (2003) select males on fitness and females on a weighted score built from fitness, offspring improvement and age, with 7% elitism.  On a circular traveling salesman problem, their gendered GA beat a standard GA at every size tested, but on two small test functions the differences were slight.  Drezner and Drezner (2006) and Varnamkhasti and Lee (2012) report similar gains on combinatorial problems.  The goal in this family is diversity and faster progress on one objective, not a second objective.

**Mate choice by a second criterion.**  The mate-choice genetic programming work of Leitão, Machado and colleagues (2013 to 2025) and Ratford's "seduction" function choose the first parent by fitness and the second parent by a different score.  This is the same two-step pattern as the proposed approach, except that the second score is an evolved "ideal mate" preference or a genetic distance, not a fixed second objective.  The 2013 model beat standard tournament selection on five of six symbolic regression problems and lost on Koza-1, and later work found mixed fitness results (significant wins on some problems and losses on others) but significantly more unique solutions.

**Priority ranking without sexes.**  Lexicographic methods (i.e., methods that use a lower-priority criterion only to separate solutions that tie on the higher one), Deb's feasibility-first rules, stochastic ranking and priority-level NSGA-II already put a critical criterion ahead of a nice-to-have one.  These methods are mature and effective, and they are the natural baselines for the proposed approach.

## 4. How Close Existing Work Comes

Table 1 summarizes how each nearest neighbor relates to the proposed approach.

| Closest work | What matches | What differs |
|---|---|---|
| Sánchez-Velazco and Bullinaria (2003) | Two parent-selection criteria plus elitism | The second criterion is built from the same fitness plus age |
| Mate-choice GP (2013 to 2025); Ratford seduction | Parent 1 by fitness, parent 2 by a different attractiveness score | Attractiveness is evolved or a genetic distance, not a user-given goal |
| Multi-sexual GA; genetic gender; agent-based sexes | Sexes used to handle more than one objective | All objectives are equal partners; one sex per objective |
| Lexicographic and feasibility-first ranking | Strict precedence of the critical criterion | The secondary acts inside the same selection step, not through mating |

Therefore, the combination that appears novel is survival and elitism decided by the critical criterion alone, mate preference driven by a separate nice-to-have criterion, and that criterion applied to every individual rather than to one sex that owns an objective.

## 5. Warnings From the Literature

The literature records five pitfalls that bear directly on the proposed approach.

1. Tying one sex to one objective tends to split the population into specialists, which loses the compromise solutions (Fonseca and Fleming 1995, describing Schaffer's VEGA).
2. In a multi-objective study by Ishibuchi et al. (2008), mating dissimilar parents never helped, and too strong a mating bias slowed convergence and left the center of the trade-off front poorly covered.
3. Preferences that evolve on their own can collapse to trivial forms without growth mutation (Simões et al. 2025).
4. Benefits often disappear on easy problems because of overhead, and most positive results come from a single author group on a few small problems against an untuned baseline.
5. No study isolates how elitism on one criterion interacts with mate choice on another, so the developers expect the secondary criterion may receive relatively weak pressure, since it influences only which genes are combined and not which individuals survive.  This last point is the developers' inference, not a published result.

## 6. Implications for the Project

The literature points to four practical steps for a prototype.  First, the prototype must be compared against a lexicographic tie-break GA, a feasibility-first or stochastic-ranking GA and NSGA-II on both criteria, with the same evaluation budget and matched mutation rates.  Second, the mating bias must be kept moderate or reduced over the run, because Ishibuchi et al. found that a strong-to-weak schedule beat either fixed setting.  Third, results must report diversity and multi-objective metrics (e.g., hypervolume and generational distance) as well as best fitness, over 30 to 100 runs with non-parametric significance tests.  Fourth, no published benchmark exists for a critical versus nice-to-have split, so the developers must adapt existing problems, most likely the ZDT suite with one objective treated as primary and the constrained problems where feasibility acts as the critical criterion.

## 7. Limitations and Future Work

The novelty conclusion rests partly on second-hand descriptions of four early sources that the developers could not read in full.  Ronald's "When selection meets seduction" (1995) may describe a separate seduction criterion for mate choice and could be the closest prior work.  Future work will obtain those texts through library access, recheck the novelty conclusion, and then define a prototype and an adapted benchmark set for the critical versus nice-to-have split.
