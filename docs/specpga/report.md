# Slicing with Punctuated Equilibrium on the Correlated Phenotype GA (SPECPGA): Design and Comparison on the Toy BWR Model

## 1. Summary

The purpose of the current work is to build the slicing with punctuated equilibrium variant of the correlated phenotype genetic algorithm (CPGA), called the SPECPGA, and to compare it with the reference GA, the CPGA and the sexual-selection GA (SSGA) on the 240-bundle toy boiling water reactor (BWR) core (toy model 2.0.0, identifier `bwr-toy-2.0.0+data.4b40e548443b`).  The SPECPGA adapts the genome slicing of Yarsky (2021), Section 2.7, to the CPGA.  For the first 25 generations, only the shuffle genes (Δr, Δθ) may change, while the fresh-fuel genes (U, Gd) and the snapping distance (D_max) stay frozen at default values.  At generation 25, the full genome is restored, which creates a new species: the elite is kept with its default genes, and every other individual is the elite with every gene mutated.

The developers ran each GA for 10 seeds with the same population (75), generation count (75) and equilibrium evaluation.  The SPECPGA reaches a mean best fitness of 800.05, against 799.24 for the reference GA, 799.23 for the CPGA and 799.65 for the SSGA, and its lead over the reference GA and the CPGA is larger than the seed-to-seed scatter (Welch t of about +4).  However, the gain comes from a different kind of design.  The SPECPGA designs load nearly all fresh fuel as the more reactive design A and run cycles of 766 effective full-power days (EFPD) on average, against 471 to 522 EFPD for the other GAs.  They also hold the rodded k-effective almost exactly at 1.0, and they cost more fresh fuel per reload but less per unit of energy.  Seven of the 10 SPECPGA designs exceed the peak bundle power ratio (PBPR) limit, by up to 10.3 percent, because the reference GA fitness averages the PBPR penalty over the rod states and the near-perfect criticality term more than pays for it.  Therefore, while the slice steers the search into a region that the other GAs do not reach, the size of the gain says as much about the reference GA fitness weights as about the slicing itself.  The three SPECPGA designs that stay within the PBPR limit still average 800.69, which is higher than any design from the other three GAs.

## 2. Design

### 2.1 What Is Kept from the CPGA

The SPECPGA is one module, `ssga/specpga.py`, which imports the CPGA's genome, decoder, write-back, equilibrium evaluation, never-silent mutation step, roulette selection, single elite and hall of fame from `ssga/cpga.py` (spec revision 3).  Therefore, the SPECPGA keeps every CPGA rule, including the reserved Region 0 fresh locations, the twice-burned periphery (Region 2) and the limit of three cycles in the core.  The GA sizes (75 designs, 75 generations, crossover probability 0.8, mutation probability 0.2, eight equilibrium cycles) are the reference GA's, as for the CPGA.  The generation budget of 75 includes the slice, so the SPECPGA evaluates about the same number of designs as the CPGA (4,500 to 4,700 distinct phenotypes per run).

### 2.2 The Slice

Pete specified that the GA initially operates only on the shuffle part of the genome, so that it optimizes the shuffle without considering the loading.  In the SPECPGA, generations 0 to 24 form the slice:

1. The initial population draws (Δr, Δθ) as the CPGA does.  Every location's (U, Gd) is set to design A (4.2 wt% U-235, 8 Gd rods), and D_max is frozen at 2 pitches.  Therefore, every fresh bundle in the slice is design A.
2. Blend crossover acts only on (Δr, Δθ), and each child copies its first parent's frozen genes, which every individual shares.
3. Mutation picks only a move part (a bundle's (Δr, Δθ)), with the CPGA's never-silent rule.
4. Selection uses the full equilibrium fitness of the design with the frozen genes.  Therefore, selection acts only on the slice.

The developers chose design A as the default after trial runs with 4 seeds over a full 75-generation slice: an all-A slice reached a best fitness of about 799.5, while an all-B slice stalled near 797.5 with cycles of about 430 EFPD.

### 2.3 The Debut

At generation 25, the debut generation, the full genome is restored, and every gene group (shuffle, fresh fuel and D_max) is open from then on:

1. The elite (i.e., the design with the highest fitness in generation 24) enters the debut generation unchanged, with its default (U, Gd) and D_max.  Because the elite is always kept, it is also the best design found during the slice.
2. Every other individual is the elite with every gene mutated (Pete's rule, 2026-12-08, following the 2021 paper).  Each gene gets one CPGA mutation step: Gaussian steps of 1 pitch on Δr, 15 degrees on Δθ, one quarter of the B-to-A range on U and Gd, and 0.5 pitch on D_max, clipped to the bounds.
3. The mutation is never silent: a draw whose decoded loading equals the elite's, or that of a newcomer already made, is redrawn, up to 20 times.  In the 10 runs, no redraw was ever needed, because a step on every gene always changed the loading.
4. Generations 26 to 75 are the CPGA on the full genome.

Pete chose a single debut at generation 25 from three options (debut at 25, debut at 40, or two debuts with the loading genes at 25 and D_max at 50).  The schedule is a set of module constants (`STAGES`, `DEBUTS`) and command-line options of `benchmarks/run_specpga.py`, so that repeated debuts can be run without code changes.  The developers kept Pete's first rule (newcomers drawn completely at random) as an option (`--debut-mode random`).

## 3. Results

### 3.1 Best Designs

Table 1 summarizes the reported design of each GA over seeds 0 to 9 (mean ± standard deviation).  F is the reference GA fitness for every GA.  The reference GA and SSGA rows are the 10-seed runs in `results/ssga-bwr/`.  The CPGA row joins the five CPGA revision 3 runs in `results/cpga/` with five new runs for seeds 5 to 9 (`results/specpga/cpga-seeds5-9/`), made with the same code and settings.

Table 1. Reported designs, 10 seeds, toy model 2.0.0.

| GA | F | Cycle length (EFPD) | Fresh cost (M$) | PBPR | Fresh (design A) | M$ per 100 EFPD |
| --- | --- | --- | --- | --- | --- | --- |
| Reference GA | 799.236 ± 0.277 | 470.5 ± 35.1 | 25.03 ± 1.45 | 0.998 ± 0.010 | 20.7 (11.3) | 5.33 ± 0.26 |
| CPGA | 799.234 ± 0.310 | 486.4 ± 33.3 | 24.94 ± 0.68 | 1.005 ± 0.018 | 20.8 (10.3) | 5.14 ± 0.27 |
| SSGA | 799.651 ± 0.267 | 521.7 ± 4.8 | 25.79 ± 1.24 | 1.007 ± 0.013 | 21.1 (12.9) | 4.94 ± 0.23 |
| SPECPGA | 800.053 ± 0.587 | 765.8 ± 90.2 | 28.02 ± 1.12 | 1.041 ± 0.043 | 21.6 (21.3) | 3.69 ± 0.34 |

The Welch t of the SPECPGA's mean F is +3.98 against the reference GA, +3.90 against the CPGA and +1.97 against the SSGA.  Therefore, the SPECPGA beats the reference GA and the CPGA by more than the scatter between seeds, but its lead over the SSGA is not significant at 5 percent with 10 seeds.

The SPECPGA designs differ in kind from the others.  Eight of the 10 load 22 fresh bundles per quarter core, almost all design A, with cycles of 777 to 876 EFPD, well past the 620 EFPD target that normalizes the energy term.  The remaining two (seeds 2 and 4) load 20 fresh bundles, keep about a third of them as design B and run about 600 EFPD.  This is because the all-A slice starts the search among highly reactive loadings, which the reference GA fitness rewards on two counts.  The energy term grows with cycle length, and the criticality term (i.e., f_k, the mean deviation of the rodded k-effective from 1.0) almost vanishes, since the rod search can hold the core critical in every state.  The mean f_k penalty is 0.07 for the SPECPGA against 0.85 to 1.26 for the other GAs, which is most of the difference in F.

### 3.2 Thermal Limit

Seven of the 10 SPECPGA designs exceed the PBPR limit of 1.0 in at least one rod state, with a maximum PBPR of 1.103, against a maximum of 1.010 to 1.029 for the other GAs.  The fitness penalizes the PBPR excess averaged over the rod states, with a weight of 160, so a 5 percent excess in one state costs about 1 unit of F, which the criticality and energy terms of an all-A core more than repay.  Therefore, the SPECPGA's higher fitness should not be read as a better design in the engineering sense until the fitness enforces the thermal limit more strictly.  The three SPECPGA designs within the limit (seeds 2, 4 and 8) average F = 800.69, and seed 8 reaches 801.08 at 795 EFPD with a PBPR of 0.981, so the slice also finds feasible designs that none of the other GAs reached.

### 3.3 Fitness by Generation and the Debut

Figure 1 shows the mean best fitness by generation.  During the slice, the SPECPGA trails the SSGA and the CPGA and ends the slice at 798.97, close to the CPGA (798.92) and above the reference GA (798.79).  After the debut, the SPECPGA climbs to 799.33 at generation 26 and 799.69 at generation 40, and overtakes the SSGA after about generation 55.

![Figure 1](figures/fig1-fitness-vs-generation.png)

Figure 1. Best fitness F by generation, mean of 10 seeds with a band of one standard error; the dotted line marks the SPECPGA debut at generation 25.

The debut behaves as a burst, in the sense of the 2021 paper.  The debut generation is far less fit on the whole (its median F is 784.2, against about 799 for the elite), because mutating every gene of a shuffle map moves many bundles at once.  However, a newcomer beat the elite in the debut generation itself in 3 of 10 seeds, 9 of 10 seeds improved after the debut (mean gain +1.09), and the reported design was found after the debut in 9 of 10 seeds (generations 25 to 75).  The fresh-fuel genes contribute little: after the debut the best designs remain nearly all design A, and most of the post-debut gain comes from better shuffles of the same all-A loading, not from introducing design B.

## 4. Limitations

1. The comparison uses the reference GA fitness, which tolerates PBPR excesses of several percent when the criticality and energy terms gain more (Section 3.2).  A comparison under a strict thermal limit (e.g., a feasibility-first rule, or the AFGA's log-based safety terms) may rank the GAs differently.
2. The default frozen design (design A) was chosen from 4-seed trials and is a strong choice in itself: an all-A slice alone reaches a fitness near 799.5.  It is not clear how much of the SPECPGA's gain comes from the slicing and how much from starting the search with an all-A loading.  A CPGA run whose initial population is all design A would separate the two effects.
3. The debut generation is a single schedule (25 of 75 generations), chosen by Pete from three options after 4-seed trials; the developers did not tune it further.
4. The CPGA row mixes five earlier runs (seeds 0 to 4) with five new runs (seeds 5 to 9).  Both sets use the same code (CPGA revision 3) and model identifier, and their means (799.27 and 799.20) agree within the scatter.
5. Ten seeds per GA resolve differences of about 0.3 in mean F; the SPECPGA's scatter (0.59) is about twice the others', so its lead over the SSGA is not resolved.

## 5. Files

| File | Content |
| --- | --- |
| `ssga/specpga.py` | the SPECPGA (slice, debut, stage schedule) |
| `benchmarks/run_specpga.py` | command-line runs (one or several seeds) |
| `benchmarks/specpga_compare.py` | comparison table and Figure 1 |
| `tests/test_specpga.py` | tests (schedule checks, frozen genes, debut rules, reproducibility) |
| `results/specpga/` | 10-seed runs, summaries, parent-child logs |
| `results/specpga/cpga-seeds5-9/` | CPGA revision 3 runs for seeds 5 to 9 |
| `results/specpga/comparison/` | `comparison.txt` and the figure |

Every run and summary file records the toy model identifier `bwr-toy-2.0.0+data.4b40e548443b`.

## 6. Reference

P. Yarsky, "Using a genetic algorithm to fit parameters of a COVID-19 SEIR model for US states," Mathematics and Computers in Simulation 185 (2021) 687–695, Section 2.7.
