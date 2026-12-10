---
id: BRIEF-001
type: brief
author_role: liaison
milestone: M1
version: 2
status: approved
owner: customer
inputs: [docs/gatool/spec.md rev 2, .quickdev/gatool/bundle (PoC verdict works)]
visible_to: [team-lead, liaison, researcher, architect, planner, engineer, test-engineer, qa-reviewer, writer, technical-writer, release-manager]
---
# Goal brief: gatool, a configurable GA tool for the toy BWR

## Purpose
Pete's words: "I would like to make a tool that allows us to configure and run optimizations on the toy BWR with of these GAs.  I'd like the parameters of the GAs to be configurable (but with defaults) ... I would also like the ability to combine these concepts when they are compatible.  For instance, I'd like to consider a combination of CP, SS, and SPE all together ... I know not all combinations will work, so be cognizant ... Documentation should compile results from our testing for verification purposes and to demonstrate performance at least for specific parameter value sets."  And: "for any problem, the user should be able to specify what types are available for consideration on a problem specific basis."

My interpretation: take the quick-dev prototype of `gatool` (verdict: works; already in the repo as `gatool/`, `tests/gatool/` and additive changes to three `ssga` modules) to a hardened, tested, documented tool that does everything in the approved spec `docs/gatool/spec.md` revision 2, adds the per-problem choice of fresh fuel types from the new toybwr fuel library, and ships a verification and performance report with 10-seed results for every valid combination on every core.

## Audience
Pete and the developers of the GA Improvement project, running GA studies on the toy BWR model from the command line or Python.  Later optimizers (for example simulated annealing) may reuse parts of it.

## Success criteria
A user can pick any valid combination of the five concepts, any core, any parameter set and any subset of fresh fuel types, run it with one command, and get results that are verified against the project's earlier runs and documented in Pete's voice.

## Acceptance criteria
- AC-1: Every behaviour of spec revision 2 Sections 3 to 8 is implemented: the four axes and 12 valid combinations; every parameter of Section 5 with its default; the figures-of-merit table; the heuristic switches; SS pickiness split; SPE stages with either slice first and the shared frozen shuffle; presets; per-core normalizations.
- AC-2: Every error E1 to E12 and warning W1 to W5 of spec Section 7 behaves as specified, before any run starts.
- AC-3: The five presets match the stored 240-core results statistically (Welch |t| < 2.1 on F_ref, EFPD, cost, PBPR and SDM of the reported designs; mean best F_ref by generation within two standard errors at generations 10, 25, 50, 75).
- AC-4: Fuel types are never hard-coded.  The CP fresh-design gene is the assembly's U-235 and Gd2O3 loading (kg per metre of active height), scaled over every fuel type of the data file; loadings come from the toybwr data file, and a per-type entry in the GA configuration overrides them, with a warning.  The `cpga` and `specpga` presets keep the (enrichment, Gd-rod) gene.  Fuel descriptors are read from the data file and recorded.  Result files and tables give one fresh count per type, and flag and count cycle lengths that toybwr extrapolated past its depletion window.  (Version 2, confirmed by Pete 2026-12-09, decision #15; replaces version 1's AC-4.)
- AC-5: The configuration takes a per-problem list of available fresh fuel types (toybwr 2.1.0 `fresh_types`), and both genomes work over the chosen subset.  Regions and the CP reference state come from the default model when a selection is active.
- AC-6: 10 seeds (the configurable default) of all 12 valid combinations on each of the 240, 560 and 764 cores at default parameters, plus the four parameter-set demonstrations of spec Section 10.3 item 4, with comparison tables.
- AC-7: Documentation in Pete's voice (rewrite-in-my-voice skill, active voice, "the developers"): a user guide, a programmer's manual with one source-listing appendix per module (line numbers, cross-referenced by appendix and line range), and a verification and performance report that compiles the results to date (spec Section 10.2) and the new results.
- AC-8: The repo's existing tests still pass, and the variant modules' results at default arguments are unchanged.
- AC-9: Every shortcut in the quick-dev register (README §4 of the bundle) is replaced or explicitly kept with a reason.

## Out of scope
- Changes to `toybwr` (the fuel library is another thread's work).
- SPE on the reference genome (future work, spec Section 11).

## Constraints
- Python 3.13, numpy, scipy, matplotlib, pytest (requirements.txt); no new packages.
- `toybwr` is used, never changed; the tool stays separate from the model.
- Long runs run in the cloud right away (Pete's choice).
- Every result file records the toy model identifier; results from different identifiers are never mixed.
- Delivered as one pull request (PR 18).

## Open questions
1. Which toy model version do the 10-seed runs use?  toybwr 2.1.0 (the fuel library) is being built in another thread and is not on main yet.  My reading: build the fuel-type selection against the 2.1.0 interface, and run the 10-seed matrix on whatever toybwr is on main when the runs start; if 2.1.0 lands first, the runs use it (its default problem gives the same numbers as 2.0.0, but a new identifier).
2. With a fuel selection that leaves out the reference pattern's types, which design does the CP reference state use for its fresh positions?  My reading: the reference state always comes from the default model (A and B), as the fuel-library thread advised, so the snap order does not depend on the selection.
3. spe.frozen_design when A is not selected.  My reading: the first selected type in data-file order unless the user names one.
4. The batch-map repair rule the prototype added for when the twice-burned periphery is off.  My reading: keep it, document it in the spec as revision 3, and show it in the docs.
