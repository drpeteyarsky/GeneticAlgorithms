# gatool: one configurable tool for the GA variants on the toy BWR (proof of concept)
## 1. Contents
- `mission.md`: the mission note (the success test).
- `report.md`: the proof-of-concept report.
- `README.md`: this file.
- `src/gatool/`: the new package.  `settings.py` (defaults, presets, variant tokens, resolution, validation E1 to E12 and W1 to W5), `fom.py` (figures-of-merit table: selection fitness, appeal, F_ref, per-core normalizations), `genomes.py` (reference and CP genome plug-ins, heuristic switches, fuel descriptors, SPE slicing), `loop.py` (the one generation loop with the roulette / SS mating and single / SPE schedule plug-ins), `runner.py` (seeds in parallel, run files, summary), `compare.py` (the compare command), `cli.py` and `__main__.py` (command line), `__init__.py` (Python interface `gatool.config`, `gatool.run`).
- `src/gatool_tests/`: pytest tests of gatool: `test_validation.py` (every error and warning, CLI exit code 2) and `test_wiring.py` (parameters reach their components, heuristic switches on every core, SPE fresh slice first, top_k_elite / top_k_final, default seeds, presets reproduce the modules' runs, 1 vs 4 workers).
- `src/ssga/`: copy of the repo's `ssga/` with additive changes whose defaults leave results unchanged (diff in `evidence/ssga_changes.diff`).
- `src/toybwr/`: copy of the repo's `toybwr/`, unchanged (holds the 240-, 560- and 764-bundle data files the tool reads).
- `src/tests/`: copies of the repo's GA tests (`test_reference_ga.py`, `test_cpga.py`, `test_specpga.py`, `test_afga.py`, `test_ssga_bwr.py`, `test_cpga_usage_shim.py`), unchanged, run against the modified `src/ssga/`.
- `src/run_long.sh`: the long runs in one command (five presets with the stored seeds, cp+ss+spe 10 seeds, compare, preset match).
- `calcs/preset_match.py`: Welch t of each preset against the stored results.
- `calcs/short_runs.py`: short runs of every valid combination on every core and on the three-type data file.
- `calcs/make_3type_data.py`: makes `data/bwr_toy_data_3types.json`.
- `calcs/frozen_move_repairs.py`: decoder repairs of the shared and zero frozen shuffles.
- `data/spec.md`: the approved spec (revision 2), copy of `docs/gatool/spec.md`.
- `data/stored/`: copies of the stored 240-core results (`multiseed_summary.json/.txt` and `run_seed<k>.json`): `reference/` (results/ssga-bwr/reference-ga), `cpga/seeds0-4/` (results/cpga), `cpga/seeds5-9/` (results/specpga/cpga-seeds5-9), `afga/` (results/afga), `ssga/` (results/ssga-bwr, untagged files), `specpga/` (results/specpga); `specpga_comparison.txt` (results/specpga/comparison/comparison.txt, the format of the compare command).
- `data/bwr_toy_data_3types.json`: made-up data file with a third fuel type C (made by `calcs/make_3type_data.py`).
- `data/fuel3.toml`: descriptors of fuel type C for the CP genome.
- `evidence/long_run.log`: output of `bash src/run_long.sh`.
- `evidence/tests.log`, `evidence/short_runs.log`, `evidence/frozen_move_repairs.log`, `evidence/cli_examples.log`: outputs of the quick checks.
- `evidence/bad-input/`: malformed inputs (`inputs/`), the script `run_bad_inputs.sh`, its log `log.txt` and outputs `out/`.
- `evidence/ssga_changes.diff`: diff of `src/ssga/` against the repo's `ssga/`.
- `evidence/batch_map_rule_check.txt`: how often the added batch-map rule matters with the periphery off.
- `out/`: outputs of my runs (`long/<name>/`, `long/compare/`, `short/`, `preset_match.txt`, `short_runs.txt`, `frozen_move_repairs.txt`).

`check/` holds the Checker's evidence, one folder per check round, added after the build.
`evidence/` and `out/` are the Builder's logs, notes and outputs; a rerun does not need them.
## 2. Requirements
Python 3.13 with numpy (tested with 2.5.3) and pytest (9.1.1).  No other package.  matplotlib is optional: without it, `compare --out` writes the table but not the fitness-versus-generation figure (it was not installed here).  Run everything from the bundle root; the commands set `PYTHONPATH=src`.  The machine I used has 4 cores.

None to install in this environment.  Elsewhere:
```bash
$ python3 -m pip install numpy pytest
```
## 3. How to run
All commands run from the bundle root (the folder holding this README).  Every run writes into `out/`; delete `out/` first for a clean rerun (an output folder that holds runs of another configuration is refused, error E9).

**Quick checks (about 8 minutes in all).**

1. Tests (about 1.5 minutes): the repo's GA tests against the modified `ssga` copy (98 tests) and the gatool tests (71 tests, 3 skipped).
```bash
$ PYTHONPATH=src python3 -m pytest -q -p no:cacheprovider src/tests src/gatool_tests
```
Expected output (last line):
```text
169 passed, 3 skipped in 88.02s (0:01:28)
```
2. Short runs of all 12 valid combinations through the command line on the 240-, 560- and 764-bundle cores and on the three-type data file, 48 runs on 4 processes (about 30 s).  The first command remakes the made-up data file (same content).
```bash
$ python3 calcs/make_3type_data.py
$ PYTHONPATH=src python3 calcs/short_runs.py --jobs 4
```
Expected output: a table of 48 rows, each ending in `yes`, then:
```text
passed 48 of 48
```
3. Validation from the command line, the combination list and the refusal to compare different cores (seconds).  The second command must exit with code 2 and list E1, E7 (twice) and E11; the last one must exit with code 2 and refuse the mixed model identifiers.
```bash
$ PYTHONPATH=src python3 -m gatool list
$ PYTHONPATH=src python3 -m gatool check --variant ss+spe --set ga.p_mut=2 --set fom.cost.form=asym --set ss.k_mate=80; echo "exit: $?"
$ PYTHONPATH=src python3 -m gatool check --preset ssga --set ss.top_k_elite=5
$ PYTHONPATH=src python3 -m gatool compare out/short/240/cp+ss+spe out/short/560/cp+ss+spe; echo "exit: $?"
```
Expected output: see `evidence/cli_examples.log` (`exit: 2` after the second and the fourth command; the third prints warning W3 and the resolved configuration).
4. Decoder repairs of the frozen shuffles (about 4.5 minutes, one process):
```bash
$ PYTHONPATH=src python3 calcs/frozen_move_repairs.py
```
Expected output: the table in `evidence/frozen_move_repairs.log` (deterministic; same numbers).

**Long runs (one command, about 30 minutes on 4 cores).**  The five presets at default parameters on the 240-bundle core with the stored seeds (10 seeds; 5 for afga), then cp+ss+spe with 10 seeds, each with `--workers 4`; then the comparison with the stored reference GA, CPGA, SSGA and SPECPGA results and the preset match.  Run it in the background and poll the log if your shell has a time limit.
```bash
$ bash src/run_long.sh > long_run.log 2>&1
$ tail -12 long_run.log
```
Expected output (end of the log; measured wall time 29 min 54 s):
```text
Preset match: gatool presets vs stored 240-core results (Welch t, pass |t| < 2.1 for each figure)
preset            seeds    F_ref   L_efpd     cost     pbpr      sdm   same seeds   gens 10/25/50/75 in 2 SE   pass
reference    10 vs 10      +0.00    +0.00    +0.00    +0.00    +0.00   10 of 10            y/y/y/y             PASS
cpga         10 vs 10      +0.00    +0.00    +0.00    +0.00    +0.00   10 of 10            y/y/y/y             PASS
afga          5 vs 5       +0.00    +0.00    +0.00    +0.00    +0.00    5 of 5             y/y/y/y             PASS
ssga         10 vs 10      +0.00    +0.00    +0.00    +0.00    +0.00   10 of 10            y/y/y/y             PASS
specpga      10 vs 10      +0.00    +0.00    +0.00    +0.00    +0.00   10 of 10            y/y/y/y             PASS
Overall: every preset passes
```
The comparison table is in `out/long/compare/comparison.txt`; its first row is cp+ss+spe (F_ref 799.884 +- 2.412, 5 of 10 designs over the PBPR limit, mean F_ref within the limit 801.167).  Per configuration: wall time 267 s (reference), 365 s (cpga), 177 s (afga), 217 s (ssga), 393 s (specpga), 373 s (cp+ss+spe).  If a preset figure ever failed, it may be rerun with ten more seeds into the same folder, for example `PYTHONPATH=src python3 -m gatool run --preset cpga --seeds 10-19 --workers 4 --out out/long/cpga`, and then `PYTHONPATH=src python3 calcs/preset_match.py` uses every seed it finds (the stored side keeps its 10 seeds).

**Other uses.**  `python3 -m gatool run config.toml`, `--preset`, `--variant`, `--core`, `--data`, `--seeds 0-4,7`, `--workers`, `--out`, `--set section.key=value` (TOML value), `--verbose`; `python3 -m gatool compare [LABEL=]DIR[,DIR...] ... [--out DIR]`.  Python: `gatool.run(gatool.config(variant="cp+ss+spe", core=560, seeds=[0], ss={"top_k_elite": 5}))`.
## 4. Shortcuts and limitations
| What | Why | Effect on verdict | What a full build needs |
|---|---|---|---|
| Hard-coded values: every default of spec Section 5 equals the module constant (the mission fixes them) in `src/gatool/settings.py`; the PBPR limit 1.0 (`src/gatool/fom.py`, `PBPR_LIMIT` in `src/gatool/runner.py`, `compare.py`); the appeal's floor 1e-6 on f_eoc (from the SSGA); the reference cost rounded to 1e-9 M$ (`fom.norms`, so the 240 core gives exactly 28.8); the generation columns of the compare table (`GENS` in `compare.py`); the version string `0.1.0-poc` | Reproduce the modules exactly; keep the PoC small | None: the presets reproduce the stored runs bit for bit | Read the limit from the data file; make the table columns follow n_gen |
| Single case: stored results exist only on the 240 core, so only there are presets checked against stored runs; the 560 and 764 cores and the three-type file get short runs (seed 0, population 10, 3 generations, 2 cycles) only; cp+ss+spe ran 10 seeds on the 240 core only; the frozen-shuffle repairs are counted in generation 0 only | Quick-dev scope (spec Section 13, item 2) | None on S1 to S9 as worded; nothing is shown about performance on the larger cores | The 10-seed runs of every combination on every core (spec Section 10.3) |
| Error handling: a data file that toybwr cannot load is reported as E8 with toybwr's message (`settings.py`); file and TOML parse errors print the exception type and text and exit 2 (`cli.py`); compare reports an unreadable run file generically (`cli.py`); E9 reads only `run_seed*.json` (`settings.py`); an exception inside a worker process (not seen) would end the run with a traceback; validity of loadings checks only the batch counts and fixed regions (reference genome) and the age range and Region 0 / Region 2 rules (CP genome) (`genomes.py`) | Lean build | None: every malformed input I tried ends with exit code 2 and a message (`evidence/bad-input/log.txt`) | Specific messages per input; worker error capture; a full decoder-rule checker |
| Made-up data: `data/bwr_toy_data_3types.json` adds a fuel type C halfway between A and B (3.9 wt%, 6 Gd rods, k-inf parameters and cost averaged); `data/fuel3.toml` gives its descriptors | The mission's S5 needs a third type; no real one exists | None: S5 tests only that nothing assumes two types | A real three-type `toybwr` release with numeric descriptors |
| Mocks: None | | | |
| Generality: each fuel type has exactly two descriptors (u235_wt, n_gd), because the CP genome's fresh gene is (u, d) (`settings.py`); the descriptors are not read from the data file (it has none) and not cross-checked against a data-file table; SPE only on the CP genome (spec); with `spe.debut_parent = both` the first half (rounded up) of the newcomers comes from the fitness elite (`loop.py`); `ga.n_elite` > 1, `debut_parent = both`, `debut_mode = random` and `cp.mutation = gaussian` ran only in validation or not at all; the reported design's figures come from the design evaluated alone (as the module run scripts do), which differs from the GA's batch value by up to about 1e-5 in F (`F_at_selection` keeps the GA's); `calcs/frozen_move_repairs.py` records the drawn generation-0 genomes by wrapping `cpga.express` for one call (restored after) | Quick-dev scope | None on the success test | n-dimensional fresh genes; read descriptors from a later toybwr data file; tests of the untried options |
| Additive changes to `src/ssga/` (spec Section 2.2): layout heuristic switches, a third batch-map repair rule that fires only when the twice-burned periphery is off and a map needs more burned bundles than the cycle-1 inventory has (`reference_ga.fixed_batch_map`), per-layout fuel descriptors, bounds and operator settings, an optional fitness for the CPGA evaluator, `n_fresh_by_type` in results | The tool needs them | None: the repo's GA tests pass and the presets reproduce the stored runs exactly | Port to the repo; the new rule is a design choice the spec does not state |
| matplotlib is not installed here, so `compare --out` writes no figure (`compare.py`) | Environment | None: the table holds the mean best F_ref by generation | Install matplotlib |
| Hard-coded values: the per-generation feasibility count in the run history uses a fixed criterion f_pbpr = 0, f_sdm = 0 and f_k < 1e-3 (`src/gatool/loop.py`) (added by the Checker, round 1) | Not stated; not configurable and not in the spec | None: no success-test item uses the feasibility count | State the criterion in the spec, or take it from the figures-of-merit limits |
| Generality: the compare command's reader of stored module runs maps the fresh counts to exactly two types, A and B (`n_A`, `n_B`) (`src/gatool/compare.py`) (added by the Checker, round 1) | Stored runs have only A and B | None: stored results exist only for the two-type 240 core | Read whatever per-type counts a stored run holds |

**Status in the dev-team build** (technical spec v8 Section 5; checked at 3bee2b0, confirmed at the M4.5 commit 73bf5bc):

| Row and item | Status | Settled by |
|---|---|---|
| 1e. Hard-coded values: compare's generation columns (`GENS`) | Settled: the columns follow the runs (every 10th generation, the last one, each SPE debut −1, 0, +1) | M4.3a, 0b4b57b |
| 6e. Generality: `n_elite > 1`, `debut_parent = both`, `debut_mode = random`, `cp.mutation = gaussian` | Settled in part: each has a short-run wiring test (test 12); none is run at length (spec Section 10.3) | M4.3a, 0b4b57b |
| 8. matplotlib not installed, so no figure | Settled: `compare --out` writes `fitness_vs_generation.png` when matplotlib imports | M4.3a, 0b4b57b |
| 9. Feasibility count criterion f_pbpr = 0, f_sdm = 0, f_k < 1e-3 | Settled: `n_feasible` counts designs with f_pbpr = 0 and f_sdm = 0 (spec rev 3 Δ10) | M4.3a, 0b4b57b |
| 10. compare's stored-run reader maps counts to A and B | Settled: per-type counts from `n_fresh_by_type`, else every `n_<Capital>` key, which must sum to `n_fresh` (Δ8.1); one column per type | M4.3a, 0b4b57b |

The other rows' dispositions are in technical spec v8 Section 5; the kept shortcuts carry `shortcut:` comments in the code (programmer's manual Section 12).
## 5. Calculations index
- `calcs/preset_match.py`: does each preset reproduce the stored 240-core results (Welch t of F_ref, EFPD, cost, PBPR, SDM; same seeds; mean best F_ref at generations 10, 25, 50, 75)?  (S2)
- `calcs/short_runs.py`: does every valid combination run the short configuration through the command line on every core and on a three-type library, with the resolved configuration, the model identifier, valid loadings and one fresh count per type in the run file?  (S1, S5)
- `calcs/make_3type_data.py`: makes the three-type data file for S5.
- `calcs/frozen_move_repairs.py`: how many decoder repairs do the shared and zero frozen shuffles trigger when the fresh slice goes first?  (S9)
## 6. dev-team seed
### Purpose
Pete (2026-12-08): "I would like to make a tool that allows us to configure and run optimizations on the toy BWR with of these GAs ... I'd like parameters to be configurable.  I'd like defaults for those parameters ... the ability to combine these concepts when they are compatible ... Documentation should compile results from our testing for verification purposes and to demonstrate performance at least for specific parameter value sets."  Approved spec: docs/gatool/spec.md, revision 2.  PoC verdict: works (check round 1).
### Success criteria
S1 to S9 of mission.md, extended to the full spec: every valid combination on the 240, 560 and 764 cores; presets match the stored results statistically; every error and warning of spec Section 7; configuration wiring; fuel-type generality; 10-seed results of every valid combination on every core (spec Section 10.3); user guide, programmer's manual with source-listing appendices, and verification and performance report in Pete's voice.
### Candidate acceptance criteria
- One per core check of check/round-1/plan.txt (S1 to S6), rerun on the ported repo code.
- The five presets match the stored 240-core results (Welch |t| < 2.1 on F_ref, EFPD, cost, PBPR, SDM).
- 10 seeds of all 12 valid combinations on each of the three cores, with the comparison tables (spec Section 10.3 items 2 and 3) and the four parameter-set demonstrations (item 4).
- Fuel descriptors read from the data file (toybwr 2.1.0: enrichment_wt_pct, gd2o3_wt_pct, n_gd_rods; null values allowed for A and B), using only descriptors non-null for every selected type; a per-problem list of available fresh types in the config (Pete, 2026-12-08); the CP fresh gene n-dimensional.
- Regions and the CP reference state built from the default model m0 = ToyBWR(path) when a fresh-type selection is active (toybwr 2.1.0 sets reference_pattern to None under a selection).
- Each shortcut in README §4 marked for replacement is replaced: PBPR limit from the data file; feasibility criterion stated or taken from the figures-of-merit limits; compare reads any per-type counts; warnings printed once; worker errors captured.
- The new batch-map repair rule (periphery off) stated in the spec and documented, or replaced by Pete's choice.
### Out of scope
Changes to toybwr; SPE on the reference genome (future work, spec Section 11).
### Constraints
Python 3.13, numpy, pytest; matplotlib only if installed (figures optional); toybwr unchanged; ssga module defaults unchanged; long runs in the cloud now (Pete's choice); documentation in Pete's voice with "the developers".
### Open questions
- The batch-map repair rule needed when the twice-burned periphery is off: keep it, or another rule?
- With a fresh-type selection that does not include the reference pattern's types, which design does the CP reference state use for its fresh positions (toybwr leaves this to the GA side)?
- spe.frozen_design default when A is not selected (first selected type?).
- Untried options at length: ga.n_elite > 1, spe.debut_parent = both, spe.debut_mode = random, cp.mutation = gaussian.
- cp+ss+spe scatter: seeds 4 and 5 stalled near 797.4 (F_ref 799.884 ± 2.412); worth a look in the larger runs.
