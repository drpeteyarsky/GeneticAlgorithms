# Literature Review: Sexual-Selection Genetic Algorithms for Primary/Secondary Optimization

Prepared 2026-11-29 for the GA Improvement project.

## 1. Summary

The purpose of the current work is to review published genetic algorithms (GAs) and other evolutionary algorithms (EAs) that use sexes, sexual selection or mate choice, with the closest attention given to those that use these mechanisms to handle two objectives or a primary/secondary split.  This review responds to an idea from the customer that has two parts.  First, survival and elitism are decided by fitness, which covers the critical requirements.  Second, mates are chosen preferentially by "sexiness," which is a score on a second, nice-to-have performance indicator.

**Key findings.**

1. A body of work going back to approximately 1992 exists, and the developers sort it into three families:
   - **Sex = objective.**  Each sex is tied to one objective, and mating crosses sexes.  Examples are Lis & Eiben's multi-sexual GA [R1], Kowalczuk & Białaszewski's "genetic gender" [R11], and Dreżewski's agent-based sexual selection [R12, R13].  These methods treat all objectives as equal partners in a Pareto sense, and none of them uses a primary/secondary split.
   - **Sexes with different selection rules on the same fitness.**  Examples are Sánchez-Velazco & Bullinaria [R3, R4], Wagner & Affenzeller's SexualGA [R5], Goh et al. [R2], Drezner & Drezner [R6] and Varnamkhasti & Lee [R10].  The goal of this family is diversity and faster progress on one objective, not a second objective.
   - **Mate choice by a second criterion.**  That criterion is usually genetic distance or an evolved "ideal mate" preference, not a second performance goal.  Examples are the "seduction" work [R17, R18], mate-choice genetic programming (GP) [R19–R24] and assortative mating [R25, R27, R29, R30].
2. The developers found **no paper that does exactly what the customer describes**, that is, elites kept by a primary fitness, with mates chosen by a second, user-defined performance indicator that stands for nice-to-have goals.  The nearest neighbors are covered in Section 9.
3. **The closest ideas without sexes** are lexicographic and priority methods, which rank on a primary criterion first and use a secondary criterion only when the primary does not decide.  Examples are lexicographic parsimony pressure [R33], Deb's feasibility rules [R30], stochastic ranking [R31], Fonseca & Fleming's goals and priorities [R35] and the priority-level non-dominated sorting genetic algorithm II (NSGA-II) [R34].  Therefore, because these methods are well studied, they are the natural baseline for any prototype.
4. **Reported gains are modest and depend on the problem.**  Many sexual-selection and mate-choice papers report better diversity; however, gains in final best fitness are often small, mixed between problems, or not statistically significant [R3, R22, R23, R24], and some papers report losses on some problems [R22, R26, R11, R12].

**Directions the developers recommend building on.**
- Use the lexicographic and priority literature as the main comparison point and baseline [R30, R33, R34].
- Use the gender-GA and mate-choice literature for mechanisms, such as how to pick parent 1 versus parent 2, sex ratios and tournament settings [R3, R5, R22].
- Use the mating-restriction literature for its warnings [R28, R30, R32].

**Dead ends and warnings.**
- **"One sex per objective" without elitism.**  Vector-evaluated selection tends to split the population into specialists in one objective each, and it loses compromise solutions [R32].
- **Recombining dissimilar parents** showed no benefit in a multi-objective evolutionary algorithm (MOEA) study [R28].
- **Self-adaptive evolved preferences** add overhead and can collapse to trivial preferences [R23].  Gains in fitness are mixed [R22, R24, R26].

**Limits of this review.**  Several of the oldest and closest sources were reachable only as metadata or abstracts, namely Lis & Eiben 1997 [R1], Ronald 1995 [R18], Goh et al. 2003 [R2] and Allenson 1992.  Allenson 1992 is cited by others, but the developers could not find the report itself, so it is not in the references.  Where this review describes these works, it relies on how other authors describe them and says so.  Therefore, the descriptions of these four sources have not been checked against their full texts, and they must be read as secondhand.

## 2. Research questions

The developers set the following research questions (RQs) before searching.

- **RQ1.**  Which published GAs/EAs split the population into sexes or genders, and how do they define and use the sexes?
- **RQ2.**  Which GAs/EAs use sexual selection or mate choice (i.e., an attractiveness or preference score) as a selection pressure separate from survival fitness, and what is attractiveness made of?
- **RQ3.**  Which GAs/EAs use sexes or mate choice to handle two or more objectives, and do any use a primary/secondary (i.e., critical vs nice-to-have) split?
- **RQ4.**  How do these methods treat elitism?
- **RQ5.**  What results do these methods report, against which baseline, on which problems, and how large and how significant are the differences?
- **RQ6.**  What pitfalls and negative results are known?  This question includes neighboring areas, namely mating restriction in MOEAs, assortative mating, and vector-evaluated selection.
- **RQ7.**  How do non-sexual methods handle a primary/secondary split?  This question covers lexicographic and priority MOEAs, constraint handling with a secondary ranking, and lexicographic tie-breaking.
- **RQ8.**  Which benchmark problems does this literature use, and what results does it publish for them?

## 3. Search record

All searches were made on 2026-11-29.  The developers used the WebSearch tool (a general web search engine, which also returns academic hits similar to those of Google Scholar) and the Crossref metadata API (api.crossref.org) to confirm DOIs.  Pages were read with a fetch tool.  However, the network proxy blocked direct PDF downloads by shell, so some full texts could not be read.

| # | Where | Query | Kept |
|---|---|---|---|
| S1 | Web | Lis Eiben multi-sexual genetic algorithm multi-criteria optimization | R1 (then via Crossref) |
| S2 | Web | Allenson 1992 genetic algorithms with gender for multi-function optimisation | R3, R4, R8, R11, R44 (leads) |
| S3 | Web | Sánchez-Velazco Bullinaria gendered selection strategies genetic algorithms | R3, R4, R5, R23 |
| S4 | Web | Goh Lim Rodrigues sexual selection for genetic algorithms Artificial Intelligence Review 2003 | R2, R21 |
| S5 | Web | Vrajitoru 2002 natural selection and mating constraints with genetic algorithms gender | R8, R24 |
| S6 | Web | Ratford Tuson Thompson seduction operator genetic algorithm 1997 | R17, R18 |
| S7 | Crossref | multi-sexual genetic algorithm multiobjective optimization Lis Eiben | R1 DOI |
| S8 | Crossref | Miller Todd role of mate choice in biocomputation | R16 DOI |
| S9 | Crossref | Drezner gender-specific genetic algorithms INFOR | R6 DOI |
| S10 | Crossref | Rejeb AbuElhaija new gender genetic algorithm graph partitioning | confirmed, not kept (metadata only, marginal) |
| S11 | Crossref | Cheng Yao bisexual evolution Fisher runaway | confirmed, not kept (metadata only) |
| S12 | Crossref | Fry Smith Tyrrell self-adaptive mate selection GP | R19 DOI |
| S13 | Web | Ishibuchi mating restriction similarity-based mating scheme EMO | R28 |
| S14 | Web | Fernandes Rosa self-regulated assortative mating GA | R29 |
| S15 | Web | Deb 2000 efficient constraint handling method for GAs | R30 |
| S16 | Web | lexicographic optimization evolutionary algorithm priority objectives survey | R34 |
| S17 | Web | Wagner Affenzeller SexualGA gender-specific selection | R5 |
| S18 | Web | Varnamkhasti Lee GA based on sexual selection multidimensional knapsack | R10 |
| S19 | Web | Kowalczuk Białaszewski genetic gender multi-objective doi | R11 |
| S20 | Web | Dreżewski Siwik co-evolutionary multi-agent system sexual selection multi-objective | R12, R13 |
| S21 | Web | Ronald When selection meets seduction (standard + extended) | R18 metadata, R25 lead |
| S22 | Crossref | Galán Mengshoel Pinter novel mating approach | R25 DOI |
| S23 | Web | Schaffer 1985 VEGA | R32, R36 |
| S24 | Web | NSGA-II DOI; ZDT comparison DOI; stochastic ranking DOI; Chu & Beasley MKP DOI | R27, R31, R37, R38, R39 |
| S25 | Web | Leitão Neves Machado self-adaptive mate choice symbolic regression | R20, R22 |
| S26 | Web | Smorodkina Tauritz parent selection stage | R26 |
| S27 | Web | Zitzler Thiele 1999 strength Pareto knapsack | R40 |
| S28 | Web | GA mate selection based on secondary objective attractiveness (extended) | nothing new matching the customer's idea |
| S29 | Web | Raghuwanshi Kakde GA sexual selection | confirmed, not kept (abstract only, single-objective niching) |
| S30 | Web | "sexual selection" NSGA-II gender MOEA | R44 (Bull, preprint) |
| S31 | Web | gender GA constrained optimization male feasibility female objective | nothing matching |
| S32 | Web | Luke Panait lexicographic parsimony pressure | R33 |
| S33 | Web | Fonseca Fleming 1998 multiple constraint handling unified formulation | R35 |
| S34 | Web | Mitchell Forrest Holland royal road | R41 |
| S35 | Web | Drezner gender-specific GA results; Holdener Tauritz mate selection | R7, R42 |
| S36 | Web | "multi-sexual" Lis Eiben each sex one objective multi-parent crossover | R13 (describes R1) |

**Negative searches.**  Searches S28 and S31 looked directly for the customer's pattern, which is either survival by a primary criterion and mates by a secondary one, or a feasibility sex and an objective sex.  Neither search found a matching paper.

## 4. Findings

### LR-4.1 Gendered GAs are old, varied and mostly aimed at diversity on one objective

**What the literature shows.**  Most gendered GAs split the population into two sexes and only allow male × female crossover, and then give the sexes different selection rules or different mutation rates.

- **Sánchez-Velazco & Bullinaria [R3, R4].**
  - Males are picked by direct fitness.
  - Females are picked by a weighted "co-operative fitness" made of three terms: own fitness, how much her offspring improved on the father, and an age-based fertility term.
  - Males mutate more.
  - Elitism of 7% was used.
  - On circle-TSP (i.e., the traveling salesman problem with cities on a circle), the gendered GA beat a standard GA on De Jong's off-line measure at every size tested.  For example, at 50 cities it scored 0.719 against 0.237 and found the optimum in 44 of 100 runs against 0.
  - On two small 2-D functions the differences were slight, with some measures significant and some not.
  - Sánchez-Velazco & Bullinaria call their results preliminary and problem-dependent.
- **Wagner & Affenzeller [R5]** ("male vigor and female choice") run two different selection operators at once, one for each parent role, and present this approach as a way to tune selection pressure.  The developers saw only the abstract.
- **Goh et al. [R2]** propose selection modeled on female choice and test it against standard selection on Royal Road, open-shop and job-shop scheduling.  The developers saw only the abstract.  A secondary source [R20] states that all females are selected and each reproduces once.
- **Drezner & Drezner [R6]** report that gender-specific versions beat gender-neutral GAs on four problems at 99.5% confidence (abstract only).  A later paper [R7] reports new best-known solutions on p-median and quadratic assignment problems (abstract only).
- **Varnamkhasti & Lee [R10]**, on the multidimensional knapsack:
  - Females are picked by tournament.
  - Males are picked by Hamming distance to the female, by fitness or by "active genes."
  - Sexual selection was better than or comparable to roulette, tournament, ranking, stochastic universal sampling (SUS) and truncation selection.
  - The full fuzzy GA reached an average 0.07% deviation from best-known values.
- **Vrajitoru [R8]** compared self-fertilizing, hermaphrodite and separate-sex populations.  Separate sexes helped somewhat at larger population sizes; however, population size and mating restrictions mattered more than reproduction mode.

**Evidence grade.**  The evidence is moderate that gendered selection can improve diversity and sometimes final results, and weak that it reliably improves final fitness.  This is because most studies are small, come from a single author group, and compare against an untuned standard GA.

**References:** R2–R8, R10.

### LR-4.2 When sexes are used for multiple objectives, each sex is usually one objective, treated as an equal

**What the literature shows.**

- **Lis & Eiben's multi-sexual GA (MSGA, 1997) [R1].**  As described by Dreżewski & Doroz [R13]:
  - It uses one sex per criterion.
  - It picks one partner from each sex by ranking and combines them with multi-parent crossover.
  - A child takes the sex of the parent that gave it most genes.
  - It keeps an archive of Pareto-optimal individuals.
- **Kowalczuk & Białaszewski [R11].**
  - Kowalczuk & Białaszewski split the objective vector into subsets, each a "genetic gender," and an individual's gender is the subset where it ranks best.
  - Only different genders may mate.
  - Kowalczuk & Białaszewski test on UF1–UF10 and DTLZ1–7 against NSGA-II, SMS-EMOA, MOEA/D-DE, GDE3 and MSGA.
  - Gender approaches gave tighter fronts and short run times on some many-objective problems.
  - On the simpler UF7 and UF10, the gender approaches were *not* the best, and their VGA variant was about as good as NSGA-II.
  - Kowalczuk & Białaszewski used elitism within each gender subpopulation in some experiments.
- **Dreżewski & Siwik [R12].**
  - The method is agent-based, with the number of sexes equal to the number of objectives.
  - Each agent carries preference weights used to choose mates.
  - On ZDT1–4 and ZDT6, the method progressed faster early in the run.
  - However, NSGA-II had the best final hypervolume ratio, and the differences were "not very distinct."
- **Dreżewski & Doroz [R13]** use two sexes in a portfolio problem, where one sex seeks low risk and the other seeks high return.  The developers could not read their results.
- **Allenson (1992).**  This technical report, titled "Genetic algorithms with gender for multi-function optimisation," is cited in R3 and reportedly in R8.  It appears to be the earliest work that uses gender for multiple objectives.  The developers could not find the report itself.

**Evidence grade.**  The evidence is strong that this family exists and is the main way sexes have been used for multiple objectives.  It is moderate that this family is competitive with standard MOEAs, and weak that it is better than them.

**References:** R1, R11, R12, R13.

### LR-4.3 Mate choice by a second criterion is mostly about genetic distance or evolved preferences, not a second goal

**What the literature shows.**

- **Ratford et al.'s "seduction" function [R17].**  As described in [R20, R22], the function combines a candidate's fitness with its Hamming distance to the first parent.  The bias changes over the run, with dissimilar mates favored early and similar ones later.
- **Ronald's "When selection meets seduction" (ICGA 1995) [R18].**  The title suggests a separate seduction criterion for mate choice.  However, the developers could only confirm its existence and bibliographic details, not its content.
- **Fry et al. [R19]** penalize similar mates in GP and self-adapt how often mate choice is used.
- **Galán et al. [R25]** introduce a "mating index," and higher values of this index help as the function becomes more multimodal.
- **Leitão, Machado and colleagues [R20–R24]** give each individual an evolved preference (i.e., an "ideal mate").  Parent 1 is chosen by tournament on fitness, and parent 2 is the candidate that best matches parent 1's preference.  This is the same two-step pattern the customer describes, except that attractiveness is an evolved preference, not a fixed second objective.
  - In symbolic regression, the 2013 model [R22] beat standard tournament selection on five of six problems and lost on Koza-1.
  - Later work reports fitness results that are mixed and problem-dependent.  R23 reports significant differences in mean best fitness in both directions: PIMP was significantly better on Nguyen-6 (subtree and no-mutation settings), while standard tournament selection was significantly better on Koza-1 (node replacement) and on the Diabetes dataset, so that no consistent gain results [R23].  R24 found no significant difference in mean best fitness [R24].  Both studies found significantly more unique solutions [R23, R24].
  - Without growth mutation, preferences collapse to single-node trees [R23].
- **Smorodkina & Tauritz [R26]** evolved mate-selection functions with GP, and performance was slightly lower than a hand-configured EA (described in [R20, R22]; the developers saw only the abstract).
- **Guntly & Tauritz [R27]** learned mating preferences from offspring success.  This approach beat a traditional GA and was mixed against a dissortative-mating GA.

**Evidence grade.**
- The evidence is strong that the "parent 1 by fitness, parent 2 by a different criterion" pattern is established.
- The evidence is moderate that this pattern increases diversity.
- The evidence is weak to moderate that it improves fitness, because the results are mixed.

**References:** R17–R27.

### LR-4.4 Mating restriction and assortative mating in MOEAs: mixed evidence, with clear negative results

**What the literature shows.**

- **Ishibuchi et al. [R28]** tested similarity-based mating in NSGA-II and in the strength Pareto evolutionary algorithm (SPEA) on multi-objective knapsack and flowshop problems.
  - Mating *similar* parents improved diversity without hurting convergence.  For example, on the 2-500 knapsack the generational distance fell from 104.7 to 94.7 and hypervolume rose from 3.81 to 3.84 ×10⁸ (50 runs, significant).
  - Mating *dissimilar* parents gave no benefit on any problem.
  - A strong bias toward extreme parents slowed convergence and left the center of the front poorly covered.
  - In SPEA, this bias backfired in about 40 of 100 runs until a dominance check was added.
- **Ishibuchi's literature summary [R28]** states that earlier evidence on mating restriction in MOEAs is mixed:
  - Some studies report no improvement (Zitzler & Thiele 1998; Schaffer 1985).
  - Others state that it is necessary.
- **Fonseca & Fleming [R32]** note that restricting mating in objective space requires a distance that mixes objectives.  This can conflict with the Pareto approach, and it reduces exploration.
- **Fernandes & Rosa [R29]** found that *dissortative* (i.e., negative assortative) mating with self-adjusted intensity helps escape local optima on single-objective problems.  Their abstract describes gains on hard functions and smaller required populations.

**Evidence grade.**  The evidence is strong that the effect of mating rules depends on direction (similar vs dissimilar), strength and the algorithm the rules sit in.  It is also strong that a badly tuned mating bias can hurt convergence.

**References:** R28, R29, R32.

### LR-4.5 Primary/secondary splits are well handled without sexes, by lexicographic or priority ranking

**What the literature shows.**

- **Deb's feasibility rules [R30]** are a strict lexicographic order, with feasibility first and the objective second.  They are applied in tournament selection with no penalty parameter.  NSGA-II uses the same idea as "constrained-domination" [R37].
- **Stochastic ranking [R31]** compares candidates on the objective or on the penalty with a set probability.  This lets a lower-priority criterion influence selection without fully overriding the primary.  Runarsson & Yao show that changing only the ranking used in selection improved results on 13 benchmark problems.
- **Lexicographic parsimony pressure [R33]** prefers smaller GP trees only when fitness ties (or ties in rank), and it reduced tree size while keeping fitness.  This is a primary (fitness) / secondary (size) split built into selection.
- **Fonseca & Fleming [R35]** build goals and priorities into the preference relation of a multi-objective GA.
- **Lai et al. [R34]** survey "priority-level" mixed Pareto-lexicographic problems and present PL-NSGA-II.  They note that no established benchmark set exists for priority-levelled problems.  They also state that the hypervolume indicator has no agreed form for priorities and that a naive priority-dominance relation is not transitive.

**Evidence grade.**  The evidence is strong that lexicographic and priority ranking is a mature, effective way to put a critical criterion ahead of a nice-to-have one.  It is moderate for priority-level MOEAs, which are young and lack shared benchmarks.

**References:** R30, R31, R33, R34, R35, R37.

### LR-4.6 Selecting separate sub-populations on separate objectives produces specialists and loses compromises

**What the literature shows.**  Schaffer's vector evaluated genetic algorithm (VEGA) selects a share of parents on each objective in turn and then mixes them; it is described in [R32] and tested in [R36].  Fonseca & Fleming [R32] explain two weaknesses:

- The mixing works like a weighted sum whose weights shift with the population.  Therefore, VEGA cannot find concave parts of the trade-off front.
- The population tends to "speciate" into groups, each strong in one objective.

Therefore, Dreżewski & Siwik [R12] and Kowalczuk & Białaszewski [R11] add Pareto ranking, preferences or elitism partly to avoid this weakness.

**Evidence grade.**  The evidence is strong, because this is a foundational, widely repeated result.

**References:** R32, R36, R11, R12.

### LR-4.7 Elitism is common but not universal, and rarely discussed as an interaction

**What the literature shows.**

- Elitism is used in [R3, R4] (7%), [R22], [R10] (merge-and-truncate), [R11] (per-gender or overall, depending on the experiment) and in the MOEA baselines (NSGA-II [R37], with archives in SPEA [R40]).
- Elitism is not used in [R23, R24].
- The SCoEMAS description [R12] mentions no elitism.
- The developers found no study that isolates how elitism on one criterion interacts with mate choice on another.

**Evidence grade.**  The evidence is moderate on how common elitism is.  The developers found no direct evidence on the interaction.

**References:** R3, R4, R10, R11, R12, R22, R23, R24, R37, R40.

### LR-4.8 Theory and biology inspiration: mate choice as search, with runaway and collapse risks

**What the literature shows.**

- **Miller & Todd [R16]** set out the theory that mate choice can act as a search, optimization and diversification process.  The developers saw metadata only.  A student-written secondary source summarizes their claim as faster evolution, more diversification and more complexity, but the developers do not cite it as evidence.
- **Leitão's thesis [R21]** reviews the biology.  "Fisherian runaway" (i.e., preferences and traits reinforce each other) and the handicap idea show that attractiveness can drift away from survival value.
- **Bull [R44]** (preprint, not peer-reviewed) found that adding a female-preference term to male fitness helped only in some regimes of a tunable landscape model, and hurt in others.

**Evidence grade.**  The evidence is weak to moderate for claims relevant to optimization, because most of the support is theory or toy models.

**References:** R16, R21, R44.

### Comparison table of key papers

| Ref | Algorithm | How sexes / attractiveness are defined | What each dimension optimizes | Elitism | Problems tested | Reported result (vs baseline) |
|---|---|---|---|---|---|---|
| R1 | MSGA (Lis & Eiben 1997) | One sex per objective. One parent drawn from each sex by rank. Multi-parent crossover. Child takes the sex of its main contributor (per R13) | Each sex = one objective, equal weight (Pareto) | Pareto archive kept (per R13) | Not confirmed (full text not read) | Not confirmed. Used as a baseline by R11 |
| R2 | Goh et al. 2003 | Female choice. All females reproduce once (per R20) | Single objective. Selection scheme only | Not stated in abstract | Royal Road, open-shop, job-shop | Compared with standard selection. Abstract gives no figures |
| R3, R4 | Sánchez-Velazco & Bullinaria 2003 | Male = direct fitness. Female = weighted mix of fitness, offspring improvement and age. Males mutate more | Single objective. Second indicator built from the same fitness plus age | Yes, 7% | Circle-TSP 20/50/200/500; De Jong F2; multimodal F3 | TSP: better at all sizes (e.g., 50 cities 0.719 vs 0.237 off-line measure). F2/F3: tiny gains, mixed significance |
| R5 | SexualGA (Wagner & Affenzeller 2005) | Two different selection operators, one per parent role ("male vigor, female choice") | Single objective | Not stated in abstract | Not stated in abstract | Claims more flexible control of selection pressure |
| R6 | Drezner & Drezner 2006 | Gender-specific version of any GA (details not read) | Single objective | Not read | Four optimization problems | Better than gender-neutral at 99.5% confidence (abstract) |
| R10 | Varnamkhasti & Lee 2012 | Female by tournament. Male by Hamming distance, fitness or active genes. Roles reassigned each generation | Single objective (MKP); a fuzzy controller sets operators | Yes, merge parents + offspring, keep the best half | 270 Chu–Beasley MKP instances | Sexual selection ≥ other selection schemes. Full FGA mean deviation 0.07% vs 0.54% for the GA of Chu & Beasley |
| R8 | Vrajitoru 2005 | Self-fertilizing, hermaphrodite and male/female types, inherited | Single objective | Not stated | 10 standard functions, deceptive traps, Hamiltonian circuit | Separate sexes and hermaphrodites often best. Population size matters more |
| R11 | GGA / VGA (Kowalczuk & Białaszewski 2017) | Gender = subset of objectives where the individual ranks best. Cross-gender mating only (GGA) | Each gender = a group of objectives, Pareto within | Per-gender or overall in some experiments | UF1–10, DTLZ1–7 (2, 3 and 10 objectives) | Tighter fronts and fast run times on some many-objective problems. Not best on UF7/UF10. VGA ≈ NSGA-II |
| R12 | SCoEMAS (Dreżewski & Siwik 2008) | Number of sexes = number of objectives. Agents carry preference weights for choosing mates | Each sex = one objective | None described | ZDT1–4, ZDT6 | Faster early progress. NSGA-II best at the end. Differences small |
| R17 | Seduction (Ratford et al.) | Mate score = fitness + Hamming distance to first parent, bias changes over the run (per R20, R22) | Diversity / multiple distinct solutions | Not read | "Wide range" of literature problems (abstract) | Called "robust" in the abstract. No figures seen |
| R22 | Mate choice GP (Leitão et al. 2013) | Parent 1 by tournament. Parent 2 = best match to parent 1's evolved ideal-mate tree | Fitness + evolved preference (not a second objective) | Yes | Keijzer-1..4, Koza-1, Nguyen-5 | Better on 5 of 6 (significant on Keijzer and Nguyen-5). Worse on Koza-1 |
| R23, R24 | PIMP (Simões et al.) | Same pattern as R22 | Fitness + evolved preference | None | Koza-1, Nguyen-6, Pagie-1, Diabetes | R23: mixed fitness results, significantly better on Nguyen-6 and significantly worse on Koza-1 and Diabetes, no consistent gain. R24: no significant fitness difference. More unique solutions. Preferences collapse without growth mutation |
| R28 | Similarity-based mating (Ishibuchi et al. 2008) | No sexes. Parent 2 = the most similar (or dissimilar) of β candidates | Diversity in an MOEA | NSGA-II elitism | ZT knapsack 2/3/4-500, Kumar–Banerjee knapsack, onemax-zeromax, flowshop | Similar mates help. Dissimilar mates never helped. Strong bias hurts convergence |
| R33 | Lexicographic parsimony (Luke & Panait 2002) | No sexes. Secondary (size) used only on ties | Primary fitness, secondary tree size | Not stated in abstract | GP problems (abstract) | Smaller trees, fitness kept (abstract) |
| R34 | PL-NSGA-II (Lai et al. 2023) | No sexes. Priority levels of Pareto objectives | Primary level first, lower levels refine | NSGA-II elitism | 4 problems, two of them modified benchmarks | Beat NSGA-II, NSGA-III and MOEA/D on the Δ metric (authors' claim) |

## 5. Best practices

The following practices are what the sources recommend or show; they are not a design proposed by the developers.

1. **Compare against a tuned standard baseline with the same evaluation budget and matched mutation rate.**  Sánchez-Velazco & Bullinaria set the baseline mutation rate equal to the weighted mean of the two sex rates [R3].  Kowalczuk & Białaszewski used a shared initial population and 30 runs [R11].
2. **Report diversity as well as best fitness, and test significance.**  Mate-choice gains often appear only in diversity [R22–R24].  Therefore, use 30–100 runs and non-parametric tests [R3, R22, R23, R28].
3. **For primary/secondary goals, start from lexicographic or feasibility-first ranking.**  Use the secondary criterion only on ties or with a controlled probability [R30, R31, R33].
4. **Keep mate-choice bias moderate, or reduce it over the run.**  Ishibuchi found that a schedule from strong to weak bias beat either fixed setting [R28].  However, this schedule result rests on a single run in the source (Fig. 25 of R28), so it must be treated as indicative rather than established.  Ratford et al. vary their bias over generations [R17, as described in R20].
5. **Use multi-objective metrics** if the second dimension is to be judged as a trade-off, such as hypervolume, generational distance and spread [R11, R28, R37].

## 6. Lessons learned

- Gains claimed for gendered or sexual selection often come from one author group, on a few small problems, against an untuned GA [R3, R6, R10].  Therefore, independent replication is rare, and these claims must be weighed accordingly.
- Benefits are problem-dependent, and they often fail on easy problems because of overhead [R22 on Koza-1; R11 on UF7/UF10].
- Adding sexes adds parameters, such as the sex ratio, per-sex mutation rates, weights and ages [R3].  Therefore, tuning these parameters carries a cost that must be accounted for.
- Evolved preferences can collapse or drift without selective pressure on them [R23].
- Selecting on separate objectives separately gives specialists unless compromises are protected [R32].

## 7. Directions not expected to be fruitful

| Direction | What was tried | Why it failed or was dropped | Refs |
|---|---|---|---|
| Pure vector-evaluated selection (a share of parents per objective) | VEGA | Population speciates. Misses concave fronts. Acts like a drifting weighted sum | R32, R36 |
| Recombining dissimilar parents in MOEAs | Dissimilar-parent mating in NSGA-II | No benefit on any test problem | R28 |
| Strong fixed bias toward extreme parents | (α, β) = (10, 10) in NSGA-II | Hurt convergence and coverage of the front center | R28 |
| Fully evolved (GP-encoded) mate-selection functions | Smorodkina & Tauritz; PIMP | Slightly worse than a hand-set EA; preferences collapse | R26, R23 |
| Expecting sexes alone to beat modern MOEAs | SCoEMAS, GGA/VGA | NSGA-II as good or better at the end on standard suites | R11, R12 |

## 8. Disagreements and open problems

- **Does mating restriction help MOEAs?**  Some sources state that it is necessary, and others found no gain [summarized in R28].  Ishibuchi's own data indicate that similar-parent mating helps and dissimilar mating does not [R28].  For single-objective GAs, Fernandes & Rosa report that *dissortative* mating helps [R29].  Therefore, the answer depends on the algorithm and on the goal, which may be diversity along a front or escape from local optima.
- **Do gendered GAs improve final results or only diversity?**  R3, R6 and R10 state that they improve results.  However, R23 found mixed, problem-dependent fitness results with significant differences in both directions and no consistent gain, and R24 found no significant fitness difference.  R8 found that reproduction mode matters less than population size.
- **How to measure success when objectives have priorities.**  No agreed hypervolume form or benchmark suite exists for priority-levelled problems [R34].
- **Open.**  The developers found no study of elitism by one criterion combined with mate choice by another.

## 9. Implications for this project (the developers' interpretation)

*Everything in this section is the developers' interpretation, not a claim made by the sources.*

**How close existing work comes to the customer's exact idea.**  The idea is that elite survivors are chosen by fitness, and mates are preferentially chosen by a second "attractiveness" indicator that scores nice-to-have goals.

- **Closest structurally: Sánchez-Velazco & Bullinaria [R3, R4].**
  - What matches is the use of two different selection criteria for the two parents, plus elitism.
  - What differs is that the second criterion is built from the *same* fitness (plus age and offspring improvement), so it is not an independent nice-to-have objective.
- **Closest in mechanism: the mate-choice GP line [R22–R24] and seduction [R17, R18].**
  - What matches is that parent 1 is chosen by fitness and parent 2 by a different attractiveness score, which is the same two-step pattern as the customer's.
  - What differs is that attractiveness is an evolved preference or a genetic distance, not a user-given second goal.
  - Ronald [R18] may be closer than the developers can tell, because they could not read it.
- **Closest in purpose (two objectives through sexes): MSGA [R1], GGA/VGA [R11], SCoEMAS [R12, R13] and probably Allenson.**
  - What differs is that all of these methods treat the objectives as *equal* Pareto partners, with one sex per objective.
  - None of them makes one objective decide survival and elitism while the other only shapes mating.
- **Closest in priority structure (no sexes): lexicographic and feasibility-first ranking [R30, R31, R33, R34].**
  - What matches is that these methods give the primary criterion strict precedence.
  - What differs is that the secondary criterion acts inside the same selection step (as a tie-break or a probability), not through a separate mating channel.

**What appears novel.**  In the developers' reading, the following asymmetric combination does not appear in the sources found:

1. Survival and elitism are decided by the critical criterion only.
2. Mate preference is driven by a separate, user-specified nice-to-have criterion.
3. That criterion is applied to all individuals, not to one "sex" that owns an objective.

The nearest prior pieces are R3/R4 (two criteria plus elitism), R22 (fitness-then-preference parent choice) and R33/R30 (primary/secondary precedence).  However, the developers cannot rule out that Ronald 1995 [R18], Goh et al. [R2], Allenson 1992 or Lis & Eiben [R1] come closer, because their full texts were not read.

**Pitfalls the developers expect, based on the literature.**

- **The secondary criterion may get little pressure.**  With survival on fitness only, the secondary indicator affects only which genes are combined, so its pull may be weak compared with lexicographic tie-breaking.  This is the developers' inference from R33 and R30, where the secondary criterion acts directly in selection.
- **Bias strength will matter.**  Strong mating bias can harm convergence of the primary criterion [R28].
- **Specialist split.**  Splitting the population by criterion risks the specialist split seen with VEGA [R32].
- **Weak fitness gains.**  Gains may show up as diversity rather than better fitness [R23, R24].
- **Baselines the team should be ready to compare against:**
  - a lexicographic tie-break GA [R33];
  - a feasibility-first or stochastic-ranking GA [R30, R31], if nice-to-haves are framed as soft constraints;
  - NSGA-II on both criteria [R37], to show where the method sits relative to the full trade-off.

## 10. Terms defined (glossary proposals)

- **Sexual selection (in evolutionary computation, EC).**  Any selection step where the chance of being chosen as a mate depends on something other than, or in addition to, survival fitness.
- **Mate choice.**  A form of sexual selection where a chosen individual (the chooser) picks its partner from candidates using a preference or attractiveness score.
- **Attractiveness / sexiness.**  The score a chooser uses to rank candidate mates.  In the customer's idea, this is a second performance indicator.
- **Sex / gender (in a GA).**  A label that splits the population into groups with different selection rules, operators or objectives.  Mating is often allowed only between different labels.
- **Elitism.**  Copying the best individual(s) unchanged into the next generation.
- **Primary / secondary criterion.**  A criterion that must be satisfied or optimized first (primary), and one that matters only after or below it (secondary).
- **Lexicographic optimization.**  Optimizing objectives in strict priority order.  A lower-priority objective only separates solutions that tie on all higher ones.
- **Pareto dominance.**  Solution A dominates B if A is no worse on every objective and better on at least one.
- **Pareto front.**  The set of objective vectors that no feasible solution dominates.
- **MOEA (multi-objective evolutionary algorithm).**  An EA that searches for a set of trade-off solutions, usually an approximation of the Pareto front.
- **Mating restriction.**  Rules that limit which pairs may mate, for example only similar ones.
- **Assortative / dissortative mating.**  Mating that favors similar (assortative) or dissimilar (dissortative, or negative assortative) partners.
- **Constrained-domination / feasibility rules.**  Comparison rules that rank feasible solutions above infeasible ones, then compare on the objective or on constraint violation [R30, R37].
- **Speciation (VEGA sense).**  When a population splits into groups that are each good at only one objective [R32].
- **Hypervolume.**  The size of objective space dominated by a solution set, measured from a reference point.  Larger is better.
- **De Jong off-line measure.**  The running average of the best fitness found so far, used as a performance measure [R3].
- **Fisherian runaway.**  A biological process where a preference and the trait it prefers reinforce each other, so the trait can grow beyond its survival value [R21].

## 11. References

Status key:
- **Full** = the developers read the full text (or a full preprint or manuscript version).
- **Abstract** = the developers saw only the abstract or a publisher summary.
- **Metadata** = the developers confirmed only the bibliographic record, and any description comes from the secondary sources named.

| Ref | Citation | DOI / URL | Source type | Read |
|---|---|---|---|---|
| R1 | Lis, J. & Eiben, A.E. (1997). A multi-sexual genetic algorithm for multiobjective optimization. *Proc. 1997 IEEE Int. Conf. on Evolutionary Computation (ICEC '97)*, 59–64. | https://doi.org/10.1109/ICEC.1997.592269 | Conference (peer-reviewed); foundational | Metadata. Mechanism via R13 and R11 |
| R2 | Goh, K.S., Lim, A. & Rodrigues, B. (2003). Sexual selection for genetic algorithms. *Artificial Intelligence Review* 19(2), 123–152. | https://doi.org/10.1023/A:1022692631328 | Journal; foundational | Abstract |
| R3 | Sánchez-Velazco, J. & Bullinaria, J.A. (2003). Gendered selection strategies in genetic algorithms for optimization. *Proc. UK Workshop on Computational Intelligence (UKCI 2003)*, Bristol, 217–223. (Venue as cited by R11.) | https://johnbullinaria.github.io/PUBS/UKCI03JGS.pdf | Workshop paper | Full |
| R4 | Sánchez-Velazco, J. & Bullinaria, J.A. (2003). Sexual selection with competitive/co-operative operators for genetic algorithms. *Proc. IASTED Int. Conf. on Neural Networks and Computational Intelligence (NCI 2003)*, ACTA Press, 191–196. (Venue as cited by R11 and R8.) | https://johnbullinaria.github.io/PUBS/NCI.pdf | Conference | Full |
| R5 | Wagner, S. & Affenzeller, M. (2005). SexualGA: Gender-specific selection for genetic algorithms. *Proc. 9th World Multi-Conference on Systemics, Cybernetics and Informatics (WMSCI 2005)*, Vol. 4, 76–81. | https://pure.fh-ooe.at/en/publications/sexualga-gender-specific-selection-for-genetic-algorithms/ | Conference | Abstract |
| R6 | Drezner, T. & Drezner, Z. (2006). Gender-specific genetic algorithms. *INFOR: Information Systems and Operational Research* 44(2), 117–127. | https://doi.org/10.1080/03155986.2006.11732744 | Journal | Abstract |
| R7 | Drezner, Z. & Drezner, T.D. (2020). Biologically inspired parent selection in genetic algorithms. *Annals of Operations Research* 287(1), 161–183. | https://doi.org/10.1007/s10479-019-03343-7 | Journal; recent | Abstract |
| R8 | Vrajitoru, D. (2005). *Simulating Gender Separation and Mating Constraints for Genetic Algorithms*. Tech. Report TR-20050520-1, Indiana University South Bend. Continues Vrajitoru (2002), "Simulating gender separation with genetic algorithms", *Proc. GECCO 2002*, 634–641, which the developers did not locate directly. | https://www.cs.iusb.edu/~danav/papers/tr-20050520-1.pdf | Technical report (institutional) | Full |
| R10 | Jalali Varnamkhasti, M. & Lee, L.S. (2012). A fuzzy genetic algorithm based on binary encoding for solving multidimensional knapsack problems. *Journal of Applied Mathematics* 2012, Art. 703601. | https://doi.org/10.1155/2012/703601 | Journal | Full |
| R11 | Kowalczuk, Z. & Białaszewski, T. (2018; online 2017). Gender approaches to evolutionary multi-objective optimization using pre-selection of criteria. *Engineering Optimization* 50(1), 120–144. | https://doi.org/10.1080/0305215X.2017.1305374 (manuscript: https://pub.pg.edu.pl/en/download/143766-gender-approaches-to-evolutionary-multi-objective-optimization-using-pre-selection-of-criteria) | Journal; recent | Full (accepted manuscript) |
| R12 | Dreżewski, R. & Siwik, L. (2008). Agent-based co-evolutionary techniques for solving multi-objective optimization problems. In *Advances in Evolutionary Algorithms* (editor not confirmed), I-Tech Education and Publishing, 232–260. ISBN 978-953-7619-11-4. | https://core.ac.uk/download/322387002.pdf | Book chapter | Full |
| R13 | Dreżewski, R. & Doroz, K. (2017). An agent-based co-evolutionary multi-objective algorithm for portfolio optimization. *Symmetry* 9(9), 168. | https://doi.org/10.3390/sym9090168 | Journal | Partly (methods and related work; results not reached) |
| R16 | Miller, G.F. & Todd, P.M. (1995). The role of mate choice in biocomputation: Sexual selection as a process of search, optimization, and diversification. In Banzhaf, W. & Eeckman, F.H. (eds) *Evolution and Biocomputation*, LNCS 899, Springer, 169–204. | https://doi.org/10.1007/3-540-59046-3_10 | Book chapter; foundational | Metadata |
| R17 | Ratford, M., Tuson, A. & Thompson, H. (1998). The single chromosome's guide to dating. In *Artificial Neural Nets and Genetic Algorithms (ICANNGA '97)*, Springer, Vienna, 171–174. | https://doi.org/10.1007/978-3-7091-6492-1_37 (also Edinburgh DAI Research Paper 842: https://www.dai.ed.ac.uk/daidb/papers/documents/rp842.html) | Conference; foundational | Abstract. Mechanism via R20 and R22 |
| R18 | Ronald, E.M.A. (1995). When selection meets seduction. In Eshelman, L.J. (ed.) *Proc. 6th Int. Conf. on Genetic Algorithms (ICGA '95)*, Morgan Kaufmann, 167–173. | https://researchr.org/publication/Ronald95 | Conference; foundational | Metadata only. Content not verified |
| R19 | Fry, R., Smith, S.L. & Tyrrell, A.M. (2005). A self-adaptive mate selection model for genetic programming. *Proc. 2005 IEEE Congress on Evolutionary Computation*, Vol. 3, 2707–2714. | https://doi.org/10.1109/CEC.2005.1555034 | Conference | Metadata. Mechanism via R20 and R22 |
| R20 | Leitão, A. & Machado, P. Mate choice in evolutionary computation. Book chapter, pp. 1–22 (book title and year not shown in the copy the developers read). | https://cdv.dei.uc.pt/wp-content/uploads/2017/11/LM15.pdf | Book chapter (review) | Full |
| R21 | Leitão, A.P. de A. (2019). *Sexual Selection Through Mate Choice in Evolutionary Computation*. PhD thesis, University of Coimbra. | https://estudogeral.uc.pt/bitstream/10316/94987/3/Sexual%20selection%20through%20mate%20choice%20in%20evolutionary%20computation.pdf | Thesis | Partly (abstract, contents, biology chapters) |
| R22 | Leitão, A., Neves, J.C. & Machado, P. (2013). A self-adaptive mate choice model for symbolic regression. *Proc. 2013 IEEE Congress on Evolutionary Computation*, 8–15. | https://doi.org/10.1109/CEC.2013.6557547 (PDF: https://cdv.dei.uc.pt/wp-content/uploads/2014/03/lnm13.pdf) | Conference | Full |
| R23 | Simões, J.M., Lourenço, N. & Machado, P. (2025). On the dynamics of mating preferences in genetic programming. *Memetic Computing* 17(2), 30. | https://doi.org/10.1007/s12293-025-00466-2 (arXiv: https://arxiv.org/html/2504.06110v1) | Journal; recent | Full |
| R24 | Simões, J.M., Lourenço, N. & Machado, P. (2023). All you need is sex for diversity. In *Proc. 26th European Conference on Genetic Programming (EuroGP 2023)*, LNCS 13986, Springer, 276–291. (arXiv version read: arXiv:2303.17441.) | https://doi.org/10.1007/978-3-031-29573-7_18 (arXiv: https://arxiv.org/pdf/2303.17441) | Conference (peer-reviewed) | Full (arXiv version) |
| R25 | Galán, S.F., Mengshoel, O.J. & Pinter, R. (2013). A novel mating approach for genetic algorithms. *Evolutionary Computation* 21(2), 197–229. | https://doi.org/10.1162/EVCO_a_00067 | Journal | Abstract |
| R26 | Smorodkina, E. & Tauritz, D. (2007). Toward automating EA configuration: The parent selection stage. *Proc. 2007 IEEE Congress on Evolutionary Computation*, 63–70. | https://doi.org/10.1109/CEC.2007.4424455 | Conference | Abstract. Result via R20 and R22 |
| R27 | Guntly, L.M. & Tauritz, D.R. (2011). Learning individual mating preferences. *Proc. GECCO '11*, Dublin, 1069–1076. | https://groups.csail.mit.edu/EVO-DesignOpt/gecco2011Proceedings/proceedings/p1069.pdf | Conference | Full |
| R28 | Ishibuchi, H., Narukawa, K., Tsukamoto, N. & Nojima, Y. (2008). An empirical study on similarity-based mating for evolutionary multiobjective combinatorial optimization. *European Journal of Operational Research* 188(1), 57–75. | https://doi.org/10.1016/j.ejor.2007.04.007 | Journal | Full (revised manuscript) |
| R29 | Fernandes, C. & Rosa, A.C. (2008). Self-adjusting the intensity of assortative mating in genetic algorithms. *Soft Computing* 12, 955–979. | https://doi.org/10.1007/s00500-007-0265-9 | Journal | Abstract |
| R30 | Deb, K. (2000). An efficient constraint handling method for genetic algorithms. *Computer Methods in Applied Mechanics and Engineering* 186(2–4), 311–338. | https://doi.org/10.1016/S0045-7825(99)00389-8 | Journal; foundational | Full (preprint) |
| R31 | Runarsson, T.P. & Yao, X. (2000). Stochastic ranking for constrained evolutionary optimization. *IEEE Transactions on Evolutionary Computation* 4(3), 284–294. | https://doi.org/10.1109/4235.873238 | Journal; foundational | Abstract |
| R32 | Fonseca, C.M. & Fleming, P.J. (1995). An overview of evolutionary algorithms in multiobjective optimization. *Evolutionary Computation* 3(1), 1–16. | https://doi.org/10.1162/evco.1995.3.1.1 | Journal; foundational | Full (preprint) |
| R33 | Luke, S. & Panait, L. (2002). Lexicographic parsimony pressure. *Proc. GECCO 2002*, Morgan Kaufmann, 829–836. | https://gpbib.cs.ucl.ac.uk/gp-html/luke2_2002_gecco.html | Conference | Abstract |
| R34 | Lai, L., Fiaschi, L., Cococcioni, M. & Deb, K. (2023). Pure and mixed lexicographic-Paretian many-objective optimization: state of the art. *Natural Computing* 22(2), 227–242. (Author list as shown on the publisher page.) | https://doi.org/10.1007/s11047-022-09911-4 | Journal (review); recent | Abstract and publisher summary |
| R35 | Fonseca, C.M. & Fleming, P.J. (1995). *Multiobjective optimization and multiple constraint handling with evolutionary algorithms I: A unified formulation*. Research Report 564, Dept. of Automatic Control and Systems Engineering, University of Sheffield. | https://eprints.whiterose.ac.uk/79975 | Technical report (institutional); foundational | Abstract |
| R36 | Schaffer, J.D. & Grefenstette, J.J. (1985). Multi-objective learning via genetic algorithms. *Proc. 9th Int. Joint Conf. on Artificial Intelligence (IJCAI)*, 593–594. (VEGA; the fuller ICGA 1985 paper is cited by R32.) | https://ijcai.org/proceedings/1985/113 | Conference; foundational | Abstract |
| R37 | Deb, K., Pratap, A., Agarwal, S. & Meyarivan, T. (2002). A fast and elitist multiobjective genetic algorithm: NSGA-II. *IEEE Transactions on Evolutionary Computation* 6(2), 182–197. | https://doi.org/10.1109/4235.996017 (KanGAL report version read: https://troja.uksw.edu.pl/wp-content/uploads/2016/01/NSGA-II-tech2000001.pdf) | Journal; foundational | Full (report version) |
| R38 | Zitzler, E., Deb, K. & Thiele, L. (2000). Comparison of multiobjective evolutionary algorithms: Empirical results. *Evolutionary Computation* 8(2), 173–195. | https://doi.org/10.1162/106365600568202 | Journal; foundational | Abstract (function definitions read via R37) |
| R39 | Chu, P.C. & Beasley, J.E. (1998). A genetic algorithm for the multidimensional knapsack problem. *Journal of Heuristics* 4, 63–86. | https://doi.org/10.1023/A:1009642405419 | Journal; foundational | Abstract |
| R40 | Zitzler, E. & Thiele, L. (1999). Multiobjective evolutionary algorithms: A comparative case study and the strength Pareto approach. *IEEE Transactions on Evolutionary Computation* 3(4), 257–271. (Publisher item S 1089-778X(99)08067-4; the developers did not confirm the DOI.) | https://www.cse.unr.edu/~sushil/class/gas/papers/StrengthParetoEA.pdf | Journal; foundational | Full (partly legible) |
| R41 | Mitchell, M., Forrest, S. & Holland, J.H. (1992). The royal road for genetic algorithms: Fitness landscapes and GA performance. *Proc. First European Conference on Artificial Life*, MIT Press. | https://www.melaniemitchell.me/PapersContent/ecal92.pdf | Conference; foundational | Full |
| R42 | Holdener, E.A. & Tauritz, D.R. (2008). Learning offspring optimizing mate selection. *Proc. GECCO 2008* (poster). | https://doi.org/10.1145/1389095.1389302 | Conference (poster) | Abstract |
| R43 | Golovinski, P.A. & Kolodyazhnyi, S.A. *Gender genetic algorithm in the dynamic optimization problem.* arXiv:2002.05882. **Preprint, not peer-reviewed.** | https://arxiv.org/pdf/2002.05882 | Preprint | Full |
| R44 | Bull, L. *On sexual selection.* arXiv:2102.11667. **Preprint, not peer-reviewed.** | https://arxiv.org/pdf/2102.11667 | Preprint | Full |

**Notes on the reference list.**
- Numbers R9, R14 and R15 are unused.  The developers dropped sources whose relevance could not be established beyond metadata: Rejeb & AbuElhaija 2000, https://doi.org/10.1109/MWSCAS.2000.951679; Miller 1994, LNCS 865; and Dreżewski & Cetnarowicz 2007, https://doi.org/10.1007/978-3-540-72586-2_128.  All three exist.
- R42 and R43 are not cited in Section 4.  They are kept as leads: R42 on self-organized mate pairing, and R43 as another sexed GA (random sex labels, male fitness selection, dynamic Rastrigin).
- **Not included because the developers could not confirm it as a source.**  Allenson, R. (1992), *Genetic algorithms with gender for multi-function optimisation*, EPCC-SS92-01, Edinburgh Parallel Computing Centre.  It is cited by R3 (reference [2]) and reportedly by R8, but the developers could not find the report itself.
- **Implementation lead only, not evidence.**  HeuristicLab contains a `GenderSpecificSelector` class (https://dev.heuristiclab.com/trac.fcgi/browser/trunk/HeuristicLab.Selection/3.3/GenderSpecificSelector.cs?rev=17550), which apparently implements R5.
- Of the references above, R43 and R44 are preprints that have not been peer-reviewed; R24, which was first read as an arXiv preprint, was published after peer review at EuroGP 2023.
