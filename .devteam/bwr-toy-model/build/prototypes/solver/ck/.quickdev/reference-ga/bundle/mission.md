# Mission note: Reference GA after Mueterthies et al. on the 240-bundle toy BWR
## Mission
"have quick-dev develop the reference GA according to our specifications" (Pete, 2026-11-30).  The specifications are the final proposal, docs/reference-optimizer/proposal.md on branch claude/project-thread-gaztrc (PR #9), with Pete's seven decisions in its Section 5.
## My interpretation
Build the reference (baseline) GA that the proposal describes and run it on the 240-bundle toy core.  The core function is: a GA with the paper's four-part loading-pattern genome (Region 3 batch genes, fresh-type genes, padded once-burned and twice-burned shuffle permutations) that is decoded into equilibrium-cycle loadings by repeating the same genome for 8 cycles, starting from the data-file inventory (a core historically run at a 40% reload), scored on the last cycle only with the proposal's fitness, and evolved with region crossover, the six mutation moves, roulette selection, one elite and a hall of fame.  The core assumption is that this can be built on the existing toy model without changing its physics and run fast enough to be a usable baseline.

Settings fixed by the proposal and Pete's decisions:
- Regions on the quarter core (60 positions): Region 2 = the 12 peripheral positions where the data file's reference_pattern holds twice-burned fuel; a 4 x 4 block at the core center (node rows 0-3, columns 0-3) holds a fresh/once-burned checkerboard (8 Region 0, 8 Region 1); the other 32 positions are Region 3.
- Fresh types A and B (unlimited supply of fresh).  Cycle 1 once-burned and twice-burned supply = the data file's 24 once-burned and 24 twice-burned candidates, ordered by candidate number.  Later cycles: last cycle's fresh bundles become the once-burned supply and last cycle's once-burned become the twice-burned supply, each ordered by position in raster (row-major) order of the quarter core; bundles not picked are discharged; twice-burned are always discharged.  Shuffle genes are permutations padded to the largest supply possible; labels larger than the supply are skipped.
- Supply rule, fixed batch map (Pete, 2026-12-01, replaces the earlier cycle-by-cycle repair): the decoder repairs each genome's batch map once, against the genome's own equilibrium counts, and uses that same map in every cycle.  In equilibrium the once-burned supply equals the map's own fresh count and the twice-burned supply equals its own once-burned count, so the map must satisfy: once-burned count <= fresh count, twice-burned count <= once-burned count, and at least 12 once-burned (the size of Region 2), so that Region 2 always holds twice-burned fuel.  Repairs change only Region 3 positions, last in scan order first, to a younger or older batch as needed; Regions 0-2 never change.  The builder states the exact repair order.  Cycle 1 draws on the data-file inventory (24 once-burned, 24 twice-burned); if the fixed map needs more than that in cycle 1, a cycle-1-only adjustment is allowed and stated.  Reason: the earlier rule checked each cycle against what the previous cycle actually produced, which made the batch sizes flip with period 2 or 3 for the best designs (diagnosed 2026-12-01; with a fixed map all five best designs settled to 0.03 GWd/t or less by cycle 8).
- Exposure under-relaxation option (Pete, 2026-12-01): an option, off by default, that applies the under-relaxation of Yarsky and Bielen (Trans. Am. Nucl. Soc. 120, 847 (2019)): the EOC exposures carried into cycle n+1 are the average, by supply label, of the EOC exposures of cycles 2 to n (cycle 1, the inventory start, is excluded), in place of cycle n's EOC exposures.  It is for use if period doubling is observed in the equilibrium search.
- Each cycle is depleted to the fixed target (620 EFPD); EOC exposures at the target (interpolated between depletion steps) are carried forward.  8 cycles; the BOC exposure change between the last two cycles is recorded.
- Fitness on the last cycle: F = -100 f_k - 160 f_pbpr - 160 f_sdm + 1 f_eoc - 0.2 f_cost + F0.  f_k = mean over states up to the target of |1 - rodded k-eff|; f_pbpr = mean over the same states of max(0, PBPR/1.0 - 1) (PBPR = peak bundle power / 9.0 MWt); f_sdm = max(0, 0.01 - SDM)/0.01 at BOC; f_eoc = cycle length (EFPD)/620; f_cost = fresh cost of one cycle / 28.8 M$.  F0 is a constant chosen so F is positive for nearly all genomes; F below zero gets a small positive floor for selection.
- GA: population 75, generations 75, fitness-proportional (roulette) selection, crossover probability 0.8 (region crossover on one 2 x 2 control cell with duplicate-label swap, plus two-point crossover on fresh-type genes), mutation probability 0.2 per child (one of six moves at random), generational replacement with one elite, hall of fame of 5.
- The toy model's physics stays unchanged; a new evaluation entry point that takes bundle types and BOC exposures per position (instead of candidate ids) is allowed.
## Success test
### Core items
- S1: Decoder.  For any genome, cycles 2-8 all use the same batch map (cycle 1 may differ only by a stated inventory adjustment), each decoded cycle loading has 60 positions, Regions 0-2 hold their fixed batch in every cycle, every cycle loads at least 12 once-burned bundles, the map satisfies once-burned <= fresh and twice-burned <= once-burned, no bundle is loaded twice, once-burned and twice-burned counts never exceed their supply (repair applied), padded shuffle labels above the supply are skipped, and twice-burned bundles never return.  Tested on random genomes and on at least one hand-worked case.
- S2: Equilibrium evaluation.  A genome is evaluated over 8 cycles from the data-file inventory, with EOC exposures carried forward at the 620 EFPD target; the fitness uses only the last cycle and matches the formula, weights and normalizations above (checked by recomputing one genome's terms independently from the toy model outputs).
- S2b: Under-relaxation option.  It is off by default; when it is turned on, the exposures carried into each cycle equal the label-wise average of the EOC exposures of cycles 2 to n (checked on one genome), and with it off the results equal the default.
- S3: Operators.  Region crossover and two-point fresh-type crossover always produce valid genomes (valid permutations, correct lengths, Region 0-2 unchanged); each of the six mutation moves does what the proposal says.
- S4: GA run.  The GA runs end to end on the 240-bundle core with population 75, 75 generations, roulette selection, one elite, hall of fame of 5, crossover 0.8 and mutation 0.2; it is reproducible with a fixed seed; the best fitness never decreases from one generation to the next.
- S5: Cost.  One full run takes at most 5 minutes on one core of this machine.
### Secondary items
- S6: The run reports the best design: fitness and each term, PBPR, SDM, cycle length (EFPD), fresh cost, batch sizes, and the convergence residual, alongside the same quantities for the data file's reference pattern treated as an equilibrium genome where possible.
- S7: A short multi-seed run (at least 5 seeds) summarizes the spread of best fitness, PBPR, SDM and EFPD.
- S8: The existing toy model tests (tests/test_bwr_toy.py) still pass with the copied package, and evaluate_patterns gives identical results before and after any change to bwr_toy.py.
## Inputs and data
- /home/user/GeneticAlgorithms/docs/reference-optimizer/proposal.md — sha256 6a4a407d12173338a7cace1de73e67230811984080de24815b13e7eb5d530b4a
- /home/user/GeneticAlgorithms/ssga/bwr_toy.py — sha256 468175df5fb5b2ee635623bd7467aca46585cbe96f696284f27270bfa751928a
- /home/user/GeneticAlgorithms/ssga/data/bwr_toy_data.json — sha256 5d7719efc8d1a742332575ff06dace82a64c16e73a1a056c43a410cadd996998
- /home/user/GeneticAlgorithms/ssga/problems.py — sha256 3b59366d830c3f7392ea89c6b28734d83c185f03e2764ec7d1059734f8012011
- /home/user/GeneticAlgorithms/ssga/__init__.py — sha256 7bd1c04ee98b126694f95aeda972fecdc570837cacad4f20206e5b2a689ac46c
- /home/user/GeneticAlgorithms/tests/test_bwr_toy.py — sha256 934faeeedeab786ab0cfa0686f1346bfc4a9b82ee8c333b0b45ef5a7b6418c91
The rest of the ssga/ package (algorithms.py, metrics.py, operators.py) may be copied as needed.  The paper is at /root/.claude/uploads/3ecf350c-6c3c-5812-8453-e149a9ac4bd9/afe3123a-BWR-equilibrium-cycle-GA-PARCS-NN.pdf (reading only).
## Constraints
- Python 3.13 with numpy (as in the repo's requirements.txt); no new heavy dependencies.
- 240-bundle core only (Pete's decision).
- No change to the toy model's physics.
- The code will be ported into the repo as a new module (ssga/reference_ga.py) next to the SSGA harness, so keep it as one self-contained module plus tests, inside a copy of the ssga package in src/.
- The SSGA comparison is out of scope.
## Gate check
| # | Condition | Met? | Note |
|---|---|---|---|
| 1 | Success test concrete enough for someone else to check | met | Items S1-S5 are mechanical checks or timings |
| 2 | Needed inputs given, or made-up data does not change the answer | met | Toy model and data file are in the repo |
| 3 | One sensible reading, or all readings give the same prototype | met | Proposal plus Pete's seven decisions fix the method |
| 4 | No real external action whose mock would change the answer | met | None needed |
## Changes
| Date | Change | User's words | Effect |
|---|---|---|---|
| 2026-12-01 | Region 2 shortfall: force at least 12 once-burned bundles per cycle so Region 2 is always twice-burned; S1 adds this condition | Chose "Force enough once-burned" on the card "What should happen when too few twice-burned bundles are left to fill the periphery?" | rebuild: yes; re-check: yes |
| 2026-12-01 | Score the average over the last 3 cycles (6-8) instead of the last cycle only; S2 reworded | Chose "Score the last 3 cycles" on the card "How should the reference GA handle designs that never settle into equilibrium?" | rebuild: yes; re-check: yes |
| 2026-12-01 | Undo the last-3-cycle averaging; score the last cycle only again (as first specified) | "I want to revisit the cases that never settle into an equilibrium, let's undo our decision to average the three cycles." | rebuild: yes (revert the averaging if the stopped relaunch added it); re-check: yes |
| 2026-12-01 | Fixed batch map (supply rule applied once against the genome's own equilibrium counts, includes the at-least-12 once-burned rule); exposure under-relaxation added as an option, off by default; S1 reworded, S2b added | "let's do fixed map with no relaxation, but keep the option to turn on relaxation if period doubling during equilibrium search is observed." | rebuild: yes; re-check: yes |
