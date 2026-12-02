# Reference GA (Mueterthies et al.) on the 240-bundle toy BWR
## 1. Contents
- `mission.md` — mission note (Lead).
- `report.md` — PoC report (Lead, Builder and Checker parts).
- `README.md` — this file.
- `src/ssga/reference_ga.py` — the reference GA in one self-contained module: regions, four-part genome, the fixed batch map (repaired once against the genome's own equilibrium counts), the equilibrium decoder, the exposure under-relaxation option (off by default), fitness, region and two-point crossover, six mutation moves, roulette selection, one elite, hall of fame, `run()`.
- `src/ssga/bwr_toy.py` — copy of the toy model with one change: `evaluate_patterns` is now a thin wrapper around a new entry point `evaluate_loading(t, E0, fresh)` (types and BOC exposures per position), which also returns the state exposures and the EOC exposures interpolated at the 620 EFPD target. Physics unchanged.
- `src/ssga/__init__.py`, `algorithms.py`, `metrics.py`, `operators.py`, `problems.py` — unchanged copies of the repo's ssga package.
- `src/ssga/data/bwr_toy_data.json`, `bwr_toy_data_560.json`, `bwr_toy_data_764.json` — unchanged copies of the repo's data files (the 560 and 764 files are only needed by the existing toy-model tests).
- `src/tests/test_bwr_toy.py` — unchanged copy of the repo's toy-model tests.
- `src/tests/test_reference_ga.py` — my tests of the fixed map, decoder, evaluation, fitness, under-relaxation option, operators and GA.
- `src/run_reference_ga.py` — command-line run: one seed or several seeds in parallel; writes reports to `out/` (`--relax` switches the under-relaxation on and tags the files `_relax`).
- `calcs/check_evaluate_identical.py` — shows `evaluate_patterns` is bit-identical before and after my change to the toy model.
- `calcs/choose_f0.py` — sets F0 from the spread of F over random genomes.
- `calcs/batch_dependence.py` — measures how much a genome's F depends on the other genomes in its evaluation batch.
- `calcs/convergence_check.py` — runs the best designs for 16 cycles, under-relaxation off and on, to see whether they settle.
- `calcs/round1_genomes_fixed_map.py` — runs the round-1 best genomes (read from `check/round-1/rerun-out/`) with the fixed map for 24 cycles.
- `data/` — copies of the user originals named in the mission (`bwr_toy.py`, `bwr_toy_data.json`, `problems.py`, `__init__.py`, `test_bwr_toy.py`, `proposal.md`). The run script reads `data/bwr_toy_data.json`; the bit-identity check reads the original `bwr_toy.py` and `problems.py` from here.
`check/` holds the Checker's evidence, one folder per check round, added after the build.
`evidence/` and `out/` are the Builder's logs, notes and outputs; a rerun does not need them.
## 2. Requirements
Python 3.13 with numpy 2.x (I used numpy 2.5.3) and pytest (I used 9.1.1) for the tests. No other packages. The run script sets numpy to one thread per process.
```bash
$ python3 -m pip install numpy pytest
```
## 3. How to run
Run from the bundle root.

Tests (toy model and reference GA, about 5 s), then the bit-identity check:
```bash
$ (cd src && python3 -m pytest -q tests/)
$ python3 calcs/check_evaluate_identical.py
```
Expected output: `33 passed`, then one line per result key and `ALL IDENTICAL`.

One full run (population 75, 75 generations, 8 cycles, under-relaxation off; about 60-65 s on one core):
```bash
$ python3 src/run_reference_ga.py --seed 0
```
Expected output (also written to `out/run_seed0.txt` and `out/run_seed0.json`):
```text
Reference GA, seed 0: population 75, generations 75, cycles 8, pc 0.8, pm 0.2, exposure under-relaxation off
run time 61.0 s, distinct genomes evaluated 4666

BEST DESIGN (equilibrium, last cycle)
  F = 798.9352  (F_raw = -1.0648, F0 = 800.0)
  terms: f_k = 0.01606  f_pbpr = 0.00000  f_sdm = 0.0000  f_eoc = 0.7061  f_cost = 0.8264
  ...
  PBPR (worst state to target) = 0.9765   SDM = +0.01054 dk   cycle length = 437.8 EFPD   fresh cost = 23.80 M$
  batch sizes (quarter core, last cycle): fresh 20 (A 9, B 11), once 20, twice 20  -> reload fraction 33.3%
  fixed batch map (used in every cycle): positions changed by the map repair 5
  convergence residual (BOC exposure change, cycle 7 -> 8): max 0.0610 GWd/t, mean 0.0118 GWd/t
  ...
DATA-FILE REFERENCE PATTERN as an equilibrium genome (same labels every cycle)
  F = 372.8838  (F_raw = -427.1162, F0 = 800.0)
  ...
```
The run time differs from machine to machine; the numbers do not (same seed, same results).

Multi-seed run (5 seeds on 4 worker processes, about 2 min), then the calculations that read its outputs or the model:
```bash
$ python3 src/run_reference_ga.py --seeds 0 1 2 3 4
$ python3 calcs/convergence_check.py
$ python3 calcs/round1_genomes_fixed_map.py
$ python3 calcs/batch_dependence.py
$ python3 calcs/choose_f0.py
```
Expected output: `out/multiseed_summary.txt` with best F 798.935-799.703, PBPR 0.970-1.010, SDM 0.0105-0.0206, EFPD 437.8-519.8, fresh 20-21; `out/convergence_check.txt` with the map the same in all cycles and a cycle 15 -> 16 residual of 0.000 for every case with the under-relaxation off; `out/round1_genomes_fixed_map.txt` (five lines per setting); `max |dF| = 6.05e-04` from the batch-dependence check; `out/choose_f0.json` with `F0_rule` 800.

The under-relaxation option (off by default) is switched on with `--relax`, for example `python3 src/run_reference_ga.py --seed 0 --relax` (writes `out/run_seed0_relax.txt`; best F 799.2010, 455.8 EFPD). Other options: `--pop`, `--gen`, `--cycles`, `--pc`, `--pm`, `--data`, `--out`, `--workers`, `--verbose` (prints the best F per generation).
## 4. Shortcuts and limitations
| What | Why | Effect on verdict | What a full build needs |
|---|---|---|---|
| Hard-coded values: weights 100/160/160/1/0.2, PBPR ref 1.0, SDM_min from the data file, cost ref 28.8 M$, 620 EFPD, 8 cycles, population 75, 75 generations, pc 0.8, pm 0.2, one elite, hall of fame 5, under-relaxation off by default (all fixed by the mission); F0 = 800 (from `calcs/choose_f0.py`, 99.5 % of random genomes positive); floor 1e-3; centre block 4 x 4 | Mission settings; F0 by my rule "at least 99 % of random genomes positive, rounded up to 100" | F0 = 800 makes selection close to random once the population has F_raw near 0 (all late populations lie in 798-800); this is the weakness the proposal names | Settings in a config; maybe F0 rescaling per generation if the comparison wants it |
| Single case: 240-bundle core only; regions taken from the data file's reference pattern (12 periphery + 4 x 4 centre) | Mission (Pete's decision 7) | None for this mission | Region rules for the 560 and 764 cores |
| Error handling: the run script checks arguments and that the data file loads and has a reference pattern and a target within the depletion states (exit 2 with a one-line message). The library functions (`decode_cycle`, `mutate`, etc.) do not check their inputs; a malformed genome gives a raw numpy error or a wrong loading. A wrongly typed data field (e.g. target as a string) gives a one-line message that names a Python TypeError, not the field. `decode_cycle` raises a RuntimeError if a map needs more bundles than the supply (cannot happen with the fixed map; it guards the rule) | Prototype | None | Input validation in the library |
| Made-up data: None (the toy data file is the user's; two tests use cut-down or padded supplies to test the supply check and label skipping) | | None | |
| Mocks: None | | | |
| Generality: (1) Fixed-map repair order (my choice where the mission says "the builder states the exact repair order"): one position at a time, until neither rule is broken: if twice > once, the last Region 3 twice position in scan order becomes once-burned (or, if Region 3 has no twice position, the last Region 3 fresh position becomes once-burned); else if once > fresh, the last Region 3 once position becomes fresh. "At least 12 once-burned" follows from twice <= once because Region 2 always holds 12 twice-burned. Another order would give other maps for some genomes (for 4 of the 5 round-1 best genomes, Pete's diagnosis sketch gave 23-24 fresh, my order 20-21). The genome itself is not rewritten; the repair is applied at every decoding. (2) Fresh-type genes are a fixed-length vector of 52 (largest possible fresh count) used in scan order; the two-point crossover works on the whole 52. (3) The shuffle permutations are padded to 52 (largest possible supply). (4) Region crossover works on the genome's own labels per position (the i-th once position carries the i-th label of the permutation), not on the decoded bundles; mutation moves 4-6 keep every other position's gene. (5) Swap mutations pick one gene at a loaded place of the permutation and the other anywhere in the padded permutation. (6) The fitness of a genome depends on which other genomes share its evaluation batch (the toy model's iterative solvers stop on a whole-batch tolerance): up to 6e-4 in F between a batch of 1 and a batch of 75, median 9e-5 (`calcs/batch_dependence.py`; I had wrongly stated 1e-6 in round 1); I cache results by genome so the elite keeps its fitness exactly. (7) Fresh bundles get new ids per evaluation batch; ids only serve the checks. (8) No cycle-1 adjustment is needed: once <= fresh and twice >= 12 give once <= 24, and twice <= once <= 24, so cycle 1 always fits the 24/24 inventory (tested on all 561 count mixes). (9) The hall of fame is keyed by genome, so it can hold several genomes that decode to the same loading (seed 0: three with F = 798.9352) | My reading where the mission or proposal leaves a choice | (1)-(5) are choices inside the method; (6) moves F by at most about 6e-4, below the spread between the seeds' best designs (0.3) but comparable to the gaps inside one hall of fame | A decision on (1) and (4) for the SSGA comparison; per-genome solver tolerance for (6) |
| Equilibrium: with the fixed map every best design settles. Cycle 7 -> 8 residual 0.016-0.061 GWd/t at the worst position, 0.000 from cycle 15 -> 16; EFPD and F at cycle 16 differ from cycle 8 by at most 0.2 EFPD and 0.008 (`out/convergence_check.txt`). The residual is not part of the fitness, so a genome that settles slowly is still scored on cycle 8 | Fitness scores cycle 8 only (mission) | None now; the period-2/3 cycles of round 1 are gone. The best designs are shorter than in round 1 (438-520 EFPD instead of 510-542), because the round-1 designs gained from a favourable phase of their cycle | A residual limit or penalty if slowly settling designs appear |
| Under-relaxation option: averaging over cycles 2..n keeps the early-cycle transient in the average, so with the option on the best designs settle more slowly (cycle 15 -> 16 residual 0.016-0.049 GWd/t instead of 0.000; F at cycle 8 can be off by up to 10 from cycle 16, seed 0: 788.5 vs 797.4). It is off by default and the GA runs above used it off | Option as specified by the mission (Yarsky and Bielen) | None (off by default) | If it is ever used: more cycles, or average only the last few cycles |
| Data copies: the tests and `ToyBWR()` default read `src/ssga/data/bwr_toy_data.json`, the run script reads `data/bwr_toy_data.json`; both are byte-identical copies of the original | Package layout kept as in the repo | None | One data path when ported |
| Generality: f_k and f_pbpr average over the toy model's `n_lim` states, which include the first state past the target (state 7, 17.5 GWd/t, about 685 EFPD; the target is 15.84 GWd/t). The mission says "states up to the target". For the seed-0 best design f_k is 0.0089 with that state and 0.0032 without it (added by the Checker, round 1) | Reuses the toy model's convention for its worst-state PBPR | Changes the size of the f_k and f_pbpr penalties; did not change any pass or fail | A decision on which states count, then the same rule for f_k, f_pbpr and the reported PBPR |
| Generality: the batch dependence of the fitness (item 6 above) is larger than "about 1e-6": a random genome's F moved by 8.7e-5 between a batch of 1 and a batch of 2 (f_sdm by 6e-7, times 160) (added by the Checker, round 1) | The toy model's iterative solvers stop on a whole-batch tolerance | None; still far below the spread between designs | Per-genome solver tolerance, or a tighter tolerance |
| Generality: the swap moves (the proposal's moves 2 and 3; 1 and 2 in the code) pick the first gene among the nominal (before repair) count of positions, and labels above the supply are skipped, so about 31-32 % of swap moves leave the decoded cycle-1 loading unchanged (added by the Checker, round 1) | Simple index choice on the padded permutation | Wastes some mutations; the moves still do what the proposal says | Pick the first gene among the labels the decoder actually loads |
| Generality: roulette selection draws the two parents with replacement, so a genome can be crossed with itself (added by the Checker, round 1) | Simple `rng.choice` call | Small loss of crossover effect | Draw parents without replacement if wanted |
| Generality: mutation moves 4-6 ("increase the number of fresh / once / twice bundles by one") raise the genome's nominal count, but the fixed-map repair runs after them, so the batch sizes actually loaded often do not rise: the repaired count of the named batch does not rise in 63 %, 90 % and 85 % of moves on random genomes, and in 95 %, 100 % and 80 % of moves on the hall-of-fame genomes of seeds 0-4 (nominal 16/22-23/21-22, repaired to 20/20/20); the moves then mostly shift batches between positions (`check/round-2/audit_probe.py`, `audit_probe2.py`) (added by the Checker, round 2) | The genome is not rewritten after the repair; mutation acts on the nominal genes | The moves still do what the proposal says on the genome; the GA's search over batch sizes is weaker than it looks, which may be why every seed ends at 20/20/20 or 21/21/18; no pass or fail changed | Apply moves 4-6 to the repaired map (or write the repaired map back into the genome) if the batch-size search matters |
## 5. Calculations index
- `calcs/check_evaluate_identical.py` — Does `evaluate_patterns` give bit-identical results after I added `evaluate_loading`? (Yes, all keys, on 75 random patterns and the reference pattern.)
- `calcs/choose_f0.py` — What F0 keeps F positive for nearly all genomes? (F0 = 800: 99.5 % of 375 random genomes.)
- `calcs/batch_dependence.py` — How much does a genome's F depend on its evaluation batch? (Up to 6e-4, median 9e-5, between a batch of 1 and a batch of 75.)
- `calcs/convergence_check.py` — Do the GA's best designs settle with the fixed map, and what does the under-relaxation do? (All settle: 0.000 GWd/t from cycle 15 to 16 with it off; with it on they settle more slowly.)
- `calcs/round1_genomes_fixed_map.py` — Does the fixed map, with my repair order, make the round-1 best genomes settle, as Pete's diagnosis showed? (Yes: 0.015-0.138 GWd/t from cycle 7 to 8, 0.000 from cycle 15 to 16.)
## 6. dev-team seed
### Purpose
"have quick-dev develop the reference GA according to our specifications" (Pete, 2026-11-30): a baseline GA after Mueterthies et al. on the 240-bundle toy BWR, per docs/reference-optimizer/proposal.md and Pete's decisions.  PoC verdict: works (check round 2).
### Success criteria
S1 decoder with the fixed batch map; S2 equilibrium evaluation and last-cycle fitness; S2b under-relaxation option (off by default); S3 operators; S4 75 x 75 GA run, reproducible, best F never falls; S5 at most 5 minutes per run.  Secondary: S6 best-design report, S7 5-seed summary, S8 toy model unchanged.
### Candidate acceptance criteria
One per core check in check/round-2/plan.txt; plus: input validation in the library; one data path; a decision on which depletion states count in f_k and f_pbpr; moves 4-6 acting on the repaired map if the batch-size search matters.
### Out of scope
The SSGA comparison; the 560- and 764-bundle cores; rod and flow genes; transition cycles.
### Constraints
Python 3.13 with numpy; no change to the toy model's physics; one self-contained module next to the SSGA harness.
### Open questions
Selection pressure with a constant F0; the low weight on cycle length; repair order alternatives; per-genome solver tolerance.
