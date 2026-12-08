# Correlated phenotype GA (CPGA) vs the reference GA on the 240-bundle toy BWR
## 1. Contents
- `mission.md`: mission note (Lead).
- `report.md`: PoC report (Lead, Builder and Checker parts).
- `README.md`: this file.
- `src/ssga/cpga.py`: the CPGA. It holds the genome (four numbers per location plus D_max with a freeze flag), the reference state and snap order, folding, the snap rules, the equilibrium repair, the fresh-design snap, the write-back of snapped values, blend crossover, mutation of expressed parts only, the equilibrium evaluation (fitness by import from `reference_ga.py`), a phenotype-keyed evaluation cache and `run()`.
- `src/ssga/pairlog.py`: the parent-child logger used as the `hook` of both GAs (phenotype distance, dF, evaluations by generation, unexpressed designs that become expressed).
- `src/ssga/reference_ga.py`: copy of the repo's reference GA with one optional argument, `hook=None` (diff in `evidence/reference_ga_hook.diff`). The results are unchanged.
- `src/ssga/__init__.py`, `algorithms.py`, `bwr_toy.py`, `metrics.py`, `operators.py`, `problems.py`, `data/*.json`: unchanged copies of the repo's `ssga` package (hashes in `evidence/source_hashes_at_copy.txt`).
- `src/run_cpga.py`: command-line run of the CPGA: one seed or several in parallel; `--dmax`, `--unfreeze`; writes the run reports and pair logs.
- `src/run_reference_ga.py`: command-line run of the reference GA (bundle copy of `benchmarks/run_reference_ga.py`), with a new `--log-pairs` option.
- `src/tests/test_cpga.py`: tests of the decoder rules, write-back, operators, shared settings, equilibrium, fitness and hooks.
- `src/tests/test_reference_ga.py`, `src/tests/test_bwr_toy.py`: unchanged copies of the repo's tests.
- `calcs/compare.py`: the side-by-side comparison (equilibrium cycles, fitness against generation, locality, D_max data including the unfrozen-D_max arm, evaluations to target, diagnostics).
- `calcs/convergence_check.py`: the settling test. It runs the best designs of both GAs (and of the unfrozen arm) for 8, 12, 16 and 24 cycles and gives, per seed, the cycle 7-8 residual, F(24) - F(8) and EFPD(24) - EFPD(8) with pass marks.
- `data/bwr_toy_data.json`: copy of the toy data file. The run scripts read it.
- `data/spec.md`: copy of the approved spec (docs/cpga/spec.md, same SHA-256).
- `data/reference-ga-results/`: copy of the repo's `results/reference-ga/`. `calcs/compare.py` uses it to confirm that the logged rerun is identical.
`check/` holds the Checker's evidence, one folder per check round, added after the build.
`evidence/` and `out/` are the Builder's logs, notes and outputs; a rerun does not need them.
## 2. Requirements
Python 3.13 with numpy 2.x (I used 2.5.3), matplotlib (3.11.2, for the two figures) and pytest (9.1.1). The run scripts set numpy to one thread per process and use 4 worker processes.
```bash
$ python3 -m pip install numpy matplotlib pytest
```
## 3. How to run
Run everything from the bundle root. Total time is about 8 minutes on 4 cores.

Tests (about 12 s):
```bash
$ (cd src && python3 -m pytest -q tests/)
```
Expected output: `45 passed`.

The CPGA for 5 seeds (D_max frozen at 2), the reference GA rerun with the parent-child logger, the frozen D_max sweep (seed 0), the unfrozen-D_max arm (5 seeds, in its own folder `out/unfrozen/`), then the two calculations:
```bash
$ python3 src/run_cpga.py --seeds 0 1 2 3 4
$ python3 src/run_reference_ga.py --seeds 0 1 2 3 4 --log-pairs --out out/reference-ga
$ python3 src/run_cpga.py --seed 0 --dmax 0.5 --out out/dmax-sweep --no-pairs
$ python3 src/run_cpga.py --seed 0 --dmax 1 --out out/dmax-sweep --no-pairs
$ python3 src/run_cpga.py --seed 0 --dmax 3 --out out/dmax-sweep --no-pairs
$ python3 src/run_cpga.py --seed 0 --dmax 4 --out out/dmax-sweep --no-pairs
$ python3 src/run_cpga.py --seeds 0 1 2 3 4 --unfreeze --out out/unfrozen
$ python3 calcs/compare.py
$ python3 calcs/convergence_check.py
```
Expected output: the CPGA prints one report per seed and then `out/multiseed_summary.txt`:
```text
seed      F    PBPR      SDM    EFPD  cost  fresh once twice  resid_max  n_eval  time_s
   0  800.686  0.9980 +0.01461   653.9  34.3    29   22     9     0.1015    2925    62.5
   1  800.985  0.9630 +0.01014   764.2  34.0    28   25     7     0.3789    2478    54.9
   2  800.920  0.9843 +0.01069   723.7  34.1    29   26     5     0.0096    2546    52.3
   3  800.590  0.9909 +0.01523   634.9  34.5    29   18    13     0.2346    3025    60.2
   4  800.411  0.9792 +0.02153   599.6  32.5    27   21    12     0.1261    2175    48.5
```
The unfrozen arm (about 2 min) writes `out/unfrozen/run_seed<s>_unfrozen.txt` / `.json`, `pairs_seed<s>_unfrozen.json` and `multiseed_summary_unfrozen.txt`:
```text
seed      F    PBPR      SDM    EFPD  cost  fresh once twice  resid_max  n_eval  time_s
   0  800.730  0.9852 +0.01273   661.8  33.9    29   23     8     0.0212    3410    62.1
   1  800.506  0.9945 +0.01214   617.4  32.8    28   23     9     0.1453    3482    62.7
   2  800.517  0.9954 +0.01410   620.7  33.0    28   23     9     0.1218    3478    63.3
   3  800.507  0.9919 +0.01514   618.0  32.8    28   22    10     0.2272    3011    55.2
   4  800.524  0.9863 +0.01102   621.8  31.7    27   24     9     0.1241    3367    59.1
```
The best genome's final D_max is 2.33, 2.95, 3.14, 2.81 and 3.06 pitches for seeds 0-4.
The reference GA gives `out/reference-ga/multiseed_summary.txt` with best F 798.935, 799.212, 799.493, 799.021 and 799.703 (the same as `results/reference-ga/`). The sweep gives a best-design fresh count of 30, 30, 26 and 28 for D_max 0.5, 1, 3 and 4. `calcs/compare.py` writes `out/comparison/comparison.txt`, `comparison.json`, `fitness_vs_generation.png` / `.csv`, `cpga_fresh_by_generation.png` and `cpga_unfrozen_dmax_by_generation.png`; its first line says the history and best F are identical for all 5 seeds, and its "UNFROZEN D_MAX ARM" table sets the unfrozen arm beside the frozen runs and the reference GA. `calcs/convergence_check.py` writes `out/comparison/convergence_check.txt` / `.json`. For the frozen CPGA it gives a cycle 7-8 residual of 0.1015, 0.3789, 0.0096, 0.2346 and 0.1261 GWd/t, F(24) - F(8) of -0.0008, -0.0009, +0.0000, -0.0045 and -0.0010, EFPD(24) - EFPD(8) of -0.18, -0.12, +0.00, -0.78 and -0.23, and ends with `S3 settling test (CPGA, D_max frozen at 2, seeds 0-4): PASS`. Run times differ from machine to machine; the numbers do not.

Other options of `src/run_cpga.py`: `--pop`, `--gen`, `--cycles`, `--pc`, `--pm`, `--unfreeze` (D_max evolves), `--data`, `--out`, `--workers`, `--verbose`, `--no-pairs`.
## 4. Shortcuts and limitations
| What | Why | Effect on verdict | What a full build needs |
|---|---|---|---|
| Hard-coded values: the GA sizes, probabilities, hall of fame, cycles, F0, floor and fitness weights are imported from `reference_ga.py`. These are fixed by the spec: gene bounds (dr ±9, dth ±90°, u 3.6-4.2, d 5-8, D_max 0.5-4), initial dr ±3, mutation sigmas (1 pitch, 15°, 0.25 of the B-to-A range, 0.5 pitch), frozen D_max = 2, design values A = (4.2, 8) and B = (3.6, 5). The design values are checked against the data file's labels. | Spec | None | Settings in a config |
| Single case: 240-bundle core only; one reference state (the data file's reference pattern) sets the snap order and the reference ages; the D_max sweep uses seed 0 only | Spec Section 4.1; compute | The snap order is not the equilibrium order (spec limitation 1) | Equilibrium-based snap order; sweep on more seeds |
| Error handling: the run script checks its arguments, the data file and the design labels, and exits with code 2 and a one-line message (`evidence/bad-input/log.txt`). A string where a number belongs (e.g. target_EFPD "620") gives a message that names a Python TypeError, not the field. The library functions do not check genome shapes or bounds. | Prototype | None | Input validation in the library |
| Made-up data: None | | | |
| Mocks: None | | | |
| Generality: choices where the spec is open are listed in `evidence/decisions.md`: cycle 1 = reference pattern, so the map applies in cycles 2-8; a bundle reaching 3 cycles in cycles 2-3 is discharged and replaced by fresh fuel; off-core discharge applies to age-1 bundles too; quarter-core face neighbours; fallback never takes Region 0; repair order; tie rules; mutation may change the moves of off-core, poor-match and repair-discharged bundles; phenotype-keyed cache and hall of fame (so "evaluations" means distinct phenotypes for the CPGA and distinct genomes for the reference GA); no exposure under-relaxation in the CPGA; locality measured to the nearer parent | My reading | Each one is a choice inside the method. None of them decides whether the CPGA can be built and run. | Pete's decision where it matters |
| Equilibrium settling at cycle 8: because cycles 2-3 still hold reference-state bundles, only cycles 4-8 follow the map alone. The BOC exposure change from cycle 7 to 8 of the frozen CPGA best designs is 0.010-0.379 GWd/t (the reference GA gives 0.016-0.061; the unfrozen arm 0.021-0.227). The fitness scores cycle 8 anyway, as in the reference GA. Run on to 24 cycles, the same designs change F by at most 0.0045 and EFPD by at most 0.78 (`out/comparison/convergence_check.txt`). Seed 3's best design keeps a small exposure swing of 0.017 GWd/t at cycle 24 that does not move its scores. | 8 cycles is a shared setting; cycle 1 is the reference pattern by the spec | None under the reworded settling test (scores unchanged to 24 cycles); the fitness of some designs may still carry a small cycle-8 transient during the search | More cycles for the CPGA, or a residual check in the fitness |
| Unfrozen D_max arm: seeds 0-4 only, one run each, the spec's D_max range [0.5, 4] and mutation sigma 0.5 pitch. The frozen run files in `out/` were made before the history field `best_dmax` was added, so they lack it (a rerun adds `best_dmax = 2.0` per generation and is otherwise identical) | Mission; compute | None; it is a secondary item | More seeds, longer runs |
| Mutation often does nothing to the phenotype: after write-back, a move mutation of N(0, 1 pitch), N(0, 15°) often snaps back to the same location (66-72 % of mutation-only children are identical to their parent), and a fresh-design mutation of 0.25 of the range almost never crosses from A to B | Spec sigmas together with the write-back | The CPGA searches mostly through crossover | Larger sigmas, or mutation in snapped-location steps |
| Fitness depends slightly on the evaluation batch (toy model solver tolerance, up to about 6e-4 in F, as in the reference GA) | Toy model | Far below the CPGA vs reference gap (about 1.4 in F) | Per-genome solver tolerance |
| Calculations single case: `calcs/compare.py` and `calcs/convergence_check.py` hard-code seeds 0-4, target levels 799 / 799.27 / 800, generation blocks, distance bins and cycle counts 8/12/16/24, and stop with a raw FileNotFoundError traceback if any expected run or pair file is missing (added by the Checker, round 1) | Prototype | None; the README runs make every file they need | Read the seeds and settings from the run files; check inputs |
| Generality: in the unfrozen-D_max arm, the saved best genome and the history's `best_dmax` can be different genomes with the same loading. The hall of fame is keyed by phenotype and keeps the latest genome seen, while the history takes the population's first best genome, and D_max is not part of the phenotype. For seed 4 the saved best genome has D_max 3.0574 and the last history row 3.0612 (added by the Checker, round 2) | Phenotype-keyed hall of fame | None on the verdict; the reported final D_max of a best design is uncertain by a few thousandths of a pitch | Report the D_max of the same genome everywhere, or the range over the genomes that share the best loading |
## 5. Calculations index
- `calcs/compare.py`: How do the two GAs compare? It gives each seed's converged equilibrium cycle side by side (loading maps, batch counts, EFPD, PBPR, SDM, cost, fitness terms), best and mean F against generation and against evaluations (figure and table), locality by generation and by phenotype distance, the D_max sweep, the best design's fresh count by generation, the unfrozen-D_max arm (best F, EFPD, fresh count and the best genome's D_max by generation per seed, beside the frozen run and the reference GA), evaluations to reach F 799 / 799.27 / 800, run times and the CPGA decoder diagnostics. It also confirms that the logged reference rerun is identical to the repository's results.
- `calcs/convergence_check.py`: Are the cycle-8 scores of the best designs settled values (mission item S3)? It runs them for 8, 12, 16 and 24 cycles and, per seed, reports the cycle 7-8 residual and tests |F(24) - F(8)| < 0.01 and |EFPD(24) - EFPD(8)| < 2.
## 6. dev-team seed
### Purpose
Pete's mission: implement the correlated phenotype GA as described in docs/cpga/spec.md and compare it with the reference GA on the 240-bundle toy core by converged equilibrium cycle and fitness against generation. PoC verdict: works (check round 2).
### Success criteria
S1-S4 of mission.md (decoder and write-back rules; reference fitness and GA settings; settled equilibrium cycles for seeds 0-4; side-by-side equilibrium cycles and fitness against generation), with S5-S7 secondary.
### Candidate acceptance criteria
- One criterion per core check in check/round-2/plan.txt (C1* decoder rules and write-back, C2* settings and fitness identity, C3* settling, C4* comparison outputs).
- Replace the hard-coded calculation settings with values read from the run files, and fail cleanly on a missing file.
- Validate genome shapes and bounds in the library.
- Report one consistent best genome (D_max) in the unfrozen arm.
### Out of scope
Sexual selection (comes later); cores other than 240 bundles; fresh-design libraries beyond A and B.
### Constraints
Python 3 with numpy (README section 2); the reference GA's behaviour and the toy model must not change; fitness and GA settings shared with the reference GA.
### Open questions
- Comparison at matched batch sizes, or with a heavier cost weight, to separate the encoding from the batch-size effect.
- Mutation steps that actually change the loading after write-back.
- Snap order from each genome's equilibrium state instead of the reference state.
- More seeds for a statistical claim; larger fresh-design libraries for both GAs.
