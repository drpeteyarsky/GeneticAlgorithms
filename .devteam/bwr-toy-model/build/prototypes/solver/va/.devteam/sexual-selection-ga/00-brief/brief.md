---
id: BRIEF-001
type: brief
author_role: liaison
milestone: M2
version: 1
status: approved
owner: customer
inputs: []
visible_to: [team-lead, liaison, researcher, architect, planner, test-engineer, release-manager]
---
# Goal brief: Sexual-selection genetic algorithms (literature review)

## Purpose
Customer's words: "I would like to explore the idea of improving Genetic Algorithm optimization by including sexes. The idea would be to use fitness to optimize one dimension but then use sexual appeal to optimize a second dimension. Critical parameters can be incorporated into fitness, but the 'nice to haves' can come into sexual appeal. So with fitness an elite individual can be maintained from one generation to the next but they will preferentially breed with sexy individuals during reproduction. Sexiness comes from scoring highly against a different performance indicator."
And: "compile a literature review of examples of GAs that use sexes or sexual attractiveness to optimize problems along two dimensions."

My interpretation: the deliverable right now is a literature review (no code yet). It should find real published examples of genetic/evolutionary algorithms that (a) split the population into sexes/genders, (b) use sexual selection, mate choice or attractiveness as a selection pressure separate from survival fitness, and especially (c) use the two mechanisms to handle two objectives or a primary-criterion/secondary-criterion split. It should also cover the closest neighbouring ideas (lexicographic/prioritised multi-objective EAs, constraint handling with a secondary ranking, mating restriction in MOEAs, assortative mating, elitism interactions) so the customer can see whether the idea is novel and what pitfalls are known.

## Success criteria
A review the customer can use to decide whether and how to prototype the idea.

## Acceptance criteria
- AC-1: Every reference is real and findable (DOI or URL); nothing invented.
- AC-2: Covers gendered/sexed GAs, sexual-selection/mate-choice GAs, and their use for multi-objective or primary/secondary optimisation.
- AC-3: States what results those papers report (better/worse than what baseline, on what problems).
- AC-4: Records pitfalls and negative results.
- AC-5: Notes how close the existing work comes to the customer's specific idea (elite kept by fitness, mates chosen by a second indicator) and what appears novel.
- AC-6: Gives benchmark problems used in this literature.

## Out of scope
Implementation.
