# Reference Genetic Algorithm for Reload and Shuffle Design on the Toy BWR Model

## 1. Summary

The purpose of the current work is to build and check the reference (baseline) genetic algorithm (GA) that the proposal in [proposal.md](proposal.md) specifies, so that the developers can later compare the sexual-selection GA (SSGA) against an established method on the same problem.  The reference copies the loading-pattern GA of Mueterthies et al. [1] for the bundle reload and the shuffling sequence, on the 240-bundle toy boiling water reactor (BWR) core, with the toy model in place of PARCS/PATHS and the neural network surrogates and with the toy model's own control rod search in place of the rod genes.

The developers built the reference as one module, `ssga/reference_ga.py`, with a small extension of the toy model that evaluates a core from bundle types and beginning-of-cycle (BOC) exposures per position.  One full run (75 genomes, 75 generations, 8 equilibrium cycles per evaluation) takes approximately 65 s on one processor core.  An independent check, run by an agent that did not build the code, reran everything from the instructions alone and found that every core requirement passes.

The first build showed that the best designs never settled into an equilibrium: their batch sizes flipped with a period of two or three cycles.  The cause was the supply rule, which repaired each cycle against what the previous cycle actually produced.  Therefore, the decoder now repairs each genome's batch map once, against its own equilibrium counts, and uses that one map in every cycle.  With this change, every best design settles to a BOC exposure change of 0.061 GWd/t or less between cycles 7 and 8, and to 0.000 GWd/t by cycle 16.  The exposure under-relaxation of Yarsky and Bielen [3] is available as an option, off by default.

Over five seeds, the best designs meet the peak bundle power ratio (PBPR) limit within 1% and the cold shutdown margin (SDM) limit, but reach only 438 to 520 effective full-power days (EFPD) against the 620 EFPD target.  This is because the fitness weights carried over from [1] give the cycle length a small weight relative to the thermal-limit and SDM penalties.  Also, the constant F0 that keeps the fitness positive leaves the late populations within approximately 2 of each other out of 800, so that the roulette selection is close to random, as the proposal anticipated.

## 2. Implementation

### 2.1 Regions and Genome

The regions follow Section 3.2 of the proposal.  Region 2 is the 12 peripheral positions of the quarter core where the data file's reference pattern loads twice-burned fuel, the 4 × 4 block at the core center holds a checkerboard of 8 fresh (Region 0) and 8 once-burned (Region 1) positions, and the other 32 positions form the mixed Region 3.  The genome has the four parts of [1]: 32 batch genes for Region 3, 52 fresh-type genes (one for every position that could hold fresh fuel, used in scan order), and two shuffle permutations, for the once-burned and the twice-burned bundles, each padded to 52 labels.  Labels larger than the supply are skipped when decoding, as in Figure 2 of [1].

### 2.2 Fixed Batch Map

In equilibrium, the once-burned supply of a cycle equals the fresh count of the same genome, and the twice-burned supply equals its once-burned count.  Therefore, the decoder repairs each genome's batch map once, one position at a time, until neither of two rules is broken.  If the twice-burned count exceeds the once-burned count, the last Region 3 twice-burned position in scan order becomes once-burned (or, if Region 3 holds no twice-burned position, the last Region 3 fresh position becomes once-burned).  Otherwise, if the once-burned count exceeds the fresh count, the last Region 3 once-burned position becomes fresh.  Regions 0 to 2 never change.  Because Region 2 always holds 12 twice-burned bundles, the map always loads at least 12 once-burned bundles, so that Region 2 holds twice-burned fuel in every cycle.  The same rules keep each burned batch at or below 24 bundles, so that cycle 1 always fits the data-file inventory of 24 once-burned and 24 twice-burned bundles; the developers confirmed this on all 561 possible mixes of Region 3 counts.

The genome itself is not rewritten; the repair is applied whenever the genome is decoded.  This choice has one side effect that the independent check found: mutation moves 4 to 6 of [1] ("increase the number of fresh, once-burned or twice-burned bundles by one") change the genome's nominal counts, but the repair often returns the loaded batch sizes to where they were.  On the hall-of-fame genomes, the named batch did not grow in 80% to 100% of such moves.  This may explain why four of the five seeds end with 20 fresh, 20 once-burned and 20 twice-burned bundles.

### 2.3 Equilibrium Evaluation

Each genome is evaluated over 8 cycles.  Cycle 1 loads from the data-file inventory, which represents a core historically operated at a 40% reload fraction, and fresh bundles of type A or B as the fresh-type genes ask.  Each cycle is depleted with the toy model to the 620 EFPD target, and the end-of-cycle (EOC) exposures at the target, interpolated between depletion states, are carried forward: the fresh bundles become the next cycle's once-burned supply and the once-burned bundles become its twice-burned supply, each ordered by position in raster order.  Bundles not picked by the shuffle genes are discharged, and twice-burned bundles are always discharged.  The whole population is evaluated in one batch per cycle.  The developers added one entry point to the toy model, `ToyBWR.evaluate_loading`, for this purpose; `evaluate_patterns` now calls it, and its results are bit-identical to those before the change.

With the under-relaxation option on, the exposures carried into cycle n+1 are the position-by-position average of the EOC exposures of cycles 2 to n, after Equation (2) of [3]; cycle 1, the inventory start, is excluded from the average.  This average is well defined only because the batch map, and therefore the meaning of each supply label, is the same in every cycle.

### 2.4 Fitness

The fitness scores the last (eighth) cycle only:

F = −100 f_k − 160 f_pbpr − 160 f_sdm + 1 f_eoc − 0.2 f_cost + F0,

where f_k is the mean of |1 − k_eff| (rodded) over the depletion states, f_pbpr is the mean of max(0, PBPR − 1) over the same states, f_sdm is max(0, 0.01 − SDM)/0.01 at BOC, f_eoc is the cycle length divided by 620 EFPD, and f_cost is the fresh-fuel cost of the cycle divided by 28.8 M$.  The developers set F0 = 800, so that 99.5% of random genomes score above zero; any genome below zero gets a small positive floor for selection.  The states averaged in f_k and f_pbpr are those the toy model uses for its worst-state PBPR, which include the first state past the target (685 EFPD).  This choice differs slightly from the proposal's "states up to the target" and changes the size of these two penalties, but not any pass or fail.

### 2.5 Operators and Selection

Region crossover follows Chen et al. [2]: one 2 × 2 control cell is chosen at random, the child takes the partner's batch gene, fresh type and shuffle label at each of those positions, and any label that is then duplicated elsewhere in the child is swapped with the label it replaced.  The crossover works on the genome's own labels, not on the decoded bundles.  The fresh-type genes also undergo two-point crossover.  Mutation picks one of the six moves of [1] at random.  Parents are drawn by fitness-proportional (roulette) selection, the most fit genome is carried over unchanged in every generation, and a hall of fame keeps the 5 best genomes.  The crossover probability is 0.8 and the mutation probability is 0.2, which are assumptions because [1] does not state them.  Results are cached by genome, so that the elite keeps its fitness exactly; without the cache, a genome's fitness would shift by up to approximately 6 × 10⁻⁴ depending on which other genomes share its evaluation batch, because the toy model's iterative solvers stop on a whole-batch tolerance.

## 3. Verification

The developers added 18 tests in `tests/test_reference_ga.py`, and the 15 existing toy-model tests still pass.  The new tests cover hand-worked batch maps, the map rules on all 561 Region 3 count mixes, random and skewed genomes over 8 cycles, an independent recomputation of every fitness term, the under-relaxation option on and off, each operator and mutation move, and a short reproducible GA run.

An independent check was run twice.  In the first round, four of the five core requirements passed, but the decoder failed: when a genome loaded fewer than 12 once-burned bundles, the next cycle could not fill Region 2 with twice-burned fuel.  Pete chose to require at least 12 once-burned bundles in every cycle, and the fixed batch map, which came out of the period-doubling diagnosis described in Section 4.2, now guarantees this.  In the second round, every core requirement passed.  These include the decoder on 360 genomes over 8 cycles with no violation, the fitness terms against an independent recomputation, the under-relaxation option, the operators, a reproducible 75 × 75 run in which the best fitness never decreases, and a run time of 60 s against a 5-minute limit.  The full record, including both check logs and the register of shortcuts, is in [.quickdev/reference-ga/bundle/](../../.quickdev/reference-ga/bundle/).

## 4. Results

### 4.1 Five Seeds

Table 1 summarizes the best design of each of five seeds, with the data file's reference pattern, repeated as an equilibrium genome, for comparison.

**Table 1.** Best designs of the reference GA (240-bundle core, quarter-core batch sizes, last cycle).

| Case | F | PBPR | SDM (Δk) | Cycle length (EFPD) | Fresh cost (M$) | Fresh / once / twice | BOC change, cycle 7 to 8 (GWd/t) |
|---|---|---|---|---|---|---|---|
| Seed 0 | 798.935 | 0.977 | +0.0105 | 437.8 | 23.8 | 20 / 20 / 20 | 0.061 |
| Seed 1 | 799.212 | 0.991 | +0.0139 | 456.4 | 24.2 | 20 / 20 / 20 | 0.036 |
| Seed 2 | 799.493 | 1.010 | +0.0206 | 519.8 | 25.3 | 21 / 21 / 18 | 0.016 |
| Seed 3 | 799.021 | 0.989 | +0.0148 | 442.7 | 24.0 | 20 / 20 / 20 | 0.049 |
| Seed 4 | 799.703 | 0.970 | +0.0121 | 505.0 | 24.6 | 20 / 20 / 20 | 0.018 |
| Reference pattern | 372.884 | 1.381 | −0.0163 | 652.5 | 28.8 | 24 / 24 / 12 | 0.021 |

The results show that the GA finds designs that meet the SDM limit and, except for seed 2 at 1.010, the PBPR limit, starting from a reference pattern that violates both.  However, the GA gets there by loading fewer fresh bundles (20 instead of 24) and giving up cycle length: the best designs run 438 to 520 EFPD against the 620 EFPD target.  With the weights of [1], a design 180 EFPD short loses only approximately 1.6 in f_k and 0.3 in f_eoc, while a 1% PBPR excess over the whole cycle costs 1.6 and an SDM shortfall of 0.001 Δk costs 16.  Therefore, while the reference reproduces the method of [1], it inherits that method's tendency, which [1] also reports, to fall short of the cycle-length target.

### 4.2 Period Doubling and the Fixed Batch Map

In the first build, the supply rule repaired each cycle against the supply the previous cycle actually produced.  For the best designs, a shortage of once-burned bundles in one cycle turned some positions fresh, which gave a surplus in the next cycle, which removed the repair, which gave a shortage again.  The batch sizes then repeated with a period of two cycles (seeds 0 and 1, for example 21, 22, 21, 22 fresh bundles) or three cycles (seeds 2 to 4), and the BOC exposures changed by 20 to 44 GWd/t from cycle 7 to cycle 8.  Because the fitness scored cycle 8 only, some of these designs were scored on a favorable phase of their cycle: run to cycle 16, seeds 2 to 4 gave 447 to 471 EFPD instead of the 510 to 542 EFPD they were scored at.

Pete pointed the developers to the equilibrium-cycle period doubling that Yarsky and Bielen [3] observed with PARCS/PATHS, which they removed by under-relaxing the BOC exposures.  In [3], the shuffle map is fixed and the bifurcation arises through the exposure feedback.  However, the toy GA's cycling arose in the shuffle map itself, so under-relaxing the exposures alone would not have removed it.  The developers applied the property that [3] relies on (in equilibrium, every cycle is the same) to the supply rule instead: the once-burned supply of an equilibrium cycle is the same genome's own fresh count.  With the batch map fixed in this way, every best design settles within 8 cycles without under-relaxation, and the under-relaxation, when it is turned on, slows the convergence (a cycle 15 to 16 change of 0.016 to 0.049 GWd/t instead of 0.000) because its average keeps the early, transient cycles.  The toy model's k-inf curves have the gadolinium-driven rise and fall that [3] identifies as a possible source of bifurcation, so the option is kept for cases where period doubling appears with the fixed map.

## 5. Limitations

1. The fitness weights of [1] make cycle length cheap relative to the PBPR and SDM penalties, so the best designs fall well short of the 620 EFPD target (Section 4.1).
2. With F0 = 800, the late populations all score between approximately 798 and 800, so the roulette selection is close to random.  Reference [1] does not say how it set F0, and the proposal names this weakness.
3. Mutation moves 4 to 6 mostly do not change the loaded batch sizes, because the batch-map repair is applied after them (Section 2.2), so the GA's search over batch sizes is weaker than the genome suggests.  Also, approximately one third of the swap mutations change nothing in the decoded loading, and roulette can select the same genome as both parents.
4. The repair order of the batch map is one choice among several; another order would give different maps, and so different designs, for some genomes.
5. The fitness of a genome depends on its evaluation batch by up to approximately 6 × 10⁻⁴, which is below the spread between the seeds' best designs (0.3 in F) but comparable to the gaps within one hall of fame.
6. The reference is developed on the 240-bundle core only, and the library functions do not check their inputs.

## 6. How to Run

From the repository root:

```
pip install -r requirements.txt
python -m pytest tests/test_reference_ga.py
python benchmarks/run_reference_ga.py --seed 0
python benchmarks/run_reference_ga.py --seeds 0 1 2 3 4
python benchmarks/run_reference_ga.py --seed 0 --relax
```

The run script writes its reports to `results/reference-ga/` (`run_seed<N>.txt` and `.json`, and `multiseed_summary.txt` and `.json` for a multi-seed run); `--relax` turns on the exposure under-relaxation and adds `_relax` to the file names.  Other options set the population, generations, cycles, crossover and mutation probabilities, data file, output folder and number of worker processes.

## 7. Future Work

Future work will use the reference as the baseline for the SSGA comparison.  Pete decided (2026-12-01) that the reference must represent the method of [1] faithfully, so the weights of [1] and the constant F0 are kept even though they make cycle length cheap and leave little selection pressure late in the run (Limitations 1 and 2); these are properties of the benchmark, not defects to be fixed.  Pete also decided that once a genome's batch map is fixed it is not altered, so mutation moves 4 to 6 continue to act on the genome and the repair continues to set the loaded map (Limitation 3).

## References

[1] M. J. Mueterthies et al., "Design of Boiling Water Reactor Equilibrium Cycles Using Genetic Algorithms with PARCS and Neural Network Surrogates," Nucl. Technol. (2026); https://doi.org/10.1080/00295450.2026.2633663.

[2] C.-H. Chen, P.-F. Lin, and Y.-N. Huang, "Playgo: Program for BWR LP-CRP Automatic Yielding by Using GA Optimization," Nucl. Eng. Des., 322, 427 (2017).

[3] P. Yarsky and A. Bielen, "Equilibrium Cycle Convergence during Predicted Bifurcation using PARCS/PATHS for BWRs," Trans. Am. Nucl. Soc., 120, 847 (2019).
