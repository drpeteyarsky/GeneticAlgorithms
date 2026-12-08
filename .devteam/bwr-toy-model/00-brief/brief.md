---
id: BRIEF-001
type: brief
author_role: liaison
milestone: M1
version: 5
status: approved
owner: customer
inputs: []
visible_to: [team-lead, liaison, researcher, architect, planner, test-engineer, release-manager]
---
# Goal brief: toy BWR core model, hardened for GA comparisons

## Purpose
Pete's words (2026-12-01): "Since we will be using the boy BWR model for all our GA performance comparisons, can you send the quick-dev bundle on that over to dev-team and have them polish it up, so we have a reliable, well checked and documented toy model for all our downstream GA tests?" ("boy" means toy.)

And: "One thing I want the dev-team to verify is that our CMFD solution is correctly implemented and for the researcher to see about finding citations to support our diffusion parameters, control blade worth, and k-inf curve approximations."

My interpretation: the toy BWR core model (Python module `ssga/bwr_toy.py`, its data files `ssga/data/bwr_toy_data*.json`, its manual `docs/bwr-toy/manual/`) started as a quick-dev prototype and has been extended several times. Every GA comparison in this project (the reference GA, the correlated-phenotype GA, and later the sexual-selection GA) scores its designs with it. The team's job is to make it trustworthy as a shared measuring instrument: verify that it computes what it says it computes (above all the coarse-mesh finite-difference diffusion solve, which Pete calls the CMFD solution), find published support for its key inputs, test it thoroughly, make its interface and outputs clear, and document it. The team does not change what the model computes unless Pete approves the change.

## Audience
- Developers (people and Claude sessions) writing GA optimizers that score BWR core loadings with the model.
- Pete, as the reviewer of GA comparison results who needs to trust and explain the model.

## Success criteria
A GA developer can pick up the model, evaluate loadings, understand every output, and trust that the numbers are right and the same as everyone else's. Pete can cite where the model's inputs come from.

## Acceptance criteria
- AC-1 Physics unchanged except where Pete approved a change (decision log #3 hot blade worth, #4 solver method). For the reference loading and a fixed set of seeded loadings on the 240, 560 and 764 bundle cores, every output of the cycle evaluation matches the current main branch within a tight numerical tolerance, apart from the effects of the approved changes, which are introduced one at a time, each with its own new baseline and model version, and each with a before/after comparison reported to Pete. If the team finds a physics error, it is reported to Pete with options, not fixed silently.
- AC-2 Existing users keep working. Every name, data file, command-line option and result key that the reference GA, the CPGA work and the benchmark scripts use keeps working the same way, and the existing tests pass.
- AC-3 Diffusion solve verified. The coarse-mesh finite-difference diffusion solve is shown to be correctly implemented: comparison with analytic or published reference solutions, mesh refinement behaviour, boundary conditions, eigenvalue convergence, and agreement between the vectorised and single-case paths. The verification is reproducible from a calculation notebook.
- AC-4 Inputs supported by literature. Published sources are found and cited for the diffusion parameters, the control blade worth, and the k-inf versus exposure curve approximation (two-mode linear reactivity). Where no source supports a value, the docs say so plainly and give the reasoning.
- AC-5 Automated test suite. Tests cover the physics pieces, the critical rod search, depletion, cycle length, thermal limit and shutdown margin, symmetry, determinism, and bad inputs, and include a regression lock that fails if any physics output drifts. The whole suite runs in a few minutes on a laptop.
- AC-6 Clear errors. Malformed data files, wrong-size loadings, and out-of-range values stop with a message that says what is wrong.
- AC-7 Documented interface. A user guide tells a GA developer how to build the model, evaluate loadings (single and vectorised), switch core size, and read every result, with units. The manual matches the code, stays GA-agnostic, and is written in Pete's voice with "the developers" as self-reference.
- AC-8 Glossary appendix included in the documentation.
- AC-9 Faster solve. Pete's words: "I would like to adopt the method that will give us the faster solve so we can run more generations or a larger population at the same wall-clock cost." The team picks the coarse-mesh solve method that the literature and timing show gives the fastest population evaluation at acceptable accuracy, and reports the speed-up. Other hardening work adds no more than about 10% to evaluation time.
- AC-11 Hot blade worth consistent with the literature (decision #3).
- AC-12 Diffusion parameter appendix: the manual compares the one-group values with published two-group values, explains why the estimates are reasonable, and says the aim is to study optimization algorithms on a toy problem, so they need not be perfect (decision #6).
- AC-13 CPR-equivalent bundle power: a short literature look at typical MFLCPR, OLMCPR and bundle powers, to back out a typical critical-power-limited equivalent bundle power limit for Pete to consider (decision #5). The 9.0 MWt limit stays unless Pete changes it.
- AC-14 Research rationale documented (decision #10): the manual records the rationale and sources behind the hot blade worth value, the solver-method choice and its accuracy allowance (decision #9), and the CPR-equivalent bundle power back-calculation.
- AC-15 Separate model (decision #11): the toy model lives in its own package that imports nothing from the GA code and can be used and tested on its own; the GA harness reaches it through a thin adapter.
- AC-10 Version stamp. The model reports a version identifier so that each GA result can say which model version scored it.

## Out of scope
- New physics (void feedback, CPR/R-factor, new fuel types, 3D), unless Pete asks.
- Changes to any GA (reference GA, CPGA, SSGA).
- Tuning the model to give different answers.

## Constraints
- Python 3 with numpy and scipy (the project's requirements.txt).
- All work in the GitHub repository drpeteyarsky/GeneticAlgorithms, delivered by pull request.
- Documentation in Pete's voice (rewrite-in-my-voice skill), "the developers" as self-reference.
- Physics choices Pete set (must stay): 240 core primary, 560/764 in appendices; k-inf at about 45% void with no void feedback; Haling-target, octant-symmetric rod insertion; blade worth on k-inf of -0.16 x insertion fraction cold and, per decision #3, a literature-consistent hot value (proposed 0.22) x insertion fraction; thermal limit = peak bundle power / 9.0 MWt; starting loading with 40% reload, fresh/once-burned interior checkerboard, burnable absorber in all bundles, twice-burned periphery.
- A CPGA thread is working against the model now, so the team must not break its interface.

## Open questions
- Q1 (answered, decision #11). The toy model moves into its own GA-independent package with no imports from the GA code; GA-specific glue stays on the GA side; `ssga.bwr_toy` keeps working as a compatibility layer.
