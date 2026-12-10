---
id: DOCS-GEN-001
type: docs
author_role: technical-writer
milestone: M6
version: 9
status: draft
owner: team
inputs: [D-0016 (R1: F-0209), F-0209, docs/gatool/spec.md revision 3 at 50d228f (Table 8), D-0015 (group K: F-0224, F-0249), F-0224, F-0249, D-0015 (F-0242, F-0243, F-0244), F-0242, F-0243, F-0244, D-0014 (M6.1: F-0230, F-0233), CALC-run_matrix v5 (Section 7.3, cell `ratio_s.py`), F-0230, F-0233 (the Architect's D_max sentence and its source, `ssga/cpga.py` at 73bf5bc), D-0011 (D1: delta citations to spec revision 3), docs/gatool/spec.md revision 3 (working tree), BN-M6-spec-rev3 v2, SPEC-REV3-DELTA v10, D-0010 (A3: F-0164, per-seed times, spec Section 9.2 status), F-0164, F-0152 (deferred), REV-M4.6, SPEC-TECH-001 v9 (Sections 7.3, 9.1, 11, 13), CALC run_matrix v2 (Sections 7.1 to 7.3), decision #20, benchmarks/gatool_matrix.py at 73bf5bc, D-0008b (text fixes), F-0141, F-0146, BRIEF-001 version 2, UC-001, SPEC-REV3-DELTA v8 (Section 9.1), SPEC-BEH-001 v8, SPEC-TECH-001 v8 (Sections 3.7, 8, 13), BN-M4.4 (freeze record, with its addendum), BN-M4.5a, F-0123, F-0137, F-0139, F-0140, gatool at 73bf5bc (the M4.5 commit; `--help` of each command and `list` checked there), SPEC-REV3-DELTA v7, SPEC-BEH-001 v7, SPEC-TECH-001 v7, docs/gatool/spec.md rev 2, BN-M3.3, BN-M4.1, BN-M4.1b, BN-M4.1d, BN-M4.2a, BN-M4.2b, BN-M4.3a, BN-M4.3b, NOTE-TOYBWR-220, F-0015, F-0100, F-0105, gatool at 3bee2b0 (M4.3b; CLI help and runs checked at 025f323, whose gatool/, ssga/ and toybwr/ equal 3bee2b0's)]
visible_to: [test-engineer, team-lead, technical-writer, liaison, beta-tester, engineer, qa-reviewer, release-manager]
---
# gatool User Guide (draft)

Draft for milestone M6, version 9 (D-0016).  Version 9 says "CPGA revision 3" and "CPGA revisions 1 and 2" in the `cp.mutation` row of Section 6.7, as spec Table 8 now does (F-0209); it changes no other word, and no number, line or line range.  Version 8 puts two spaces after each sentence-ending full stop in Sections 7.6 and 9.3 (F-0224) and names the D-0015 sources in the frontmatter (F-0249); it changes no other word, and no number, line or line range.  Version 7 names Appendix J in the source of the D_max sentence of Section 6.7, so that the listings check reads it (F-0243, F-0244), and says "one D_max gene per genome" in Section 7.6 (F-0242); it changes no command, option, printed line, line range or number.  Version 6 gives the ratio of the measured per-seed times to spec Table 20's estimates on its stated basis, from CALC-run_matrix version 5 (Section 11.4, F-0230), and says what D_max does in the CP decoder (Section 6.7, F-0233); it changes no command, option, printed line or other number.  Version 5 cites spec revision 3's own sections where version 4 cited the revision 3 delta (Sections 1, 7.6, 9.3 and 10.2), and quotes revision 3's words in Section 9.3; it changes no command, option, printed line or number.  Version 4 narrows the driver's W4 sentence (F-0164), gives the measured per-seed times on the 560 and 764 cores beside spec Table 20's estimates (Section 11.4), and records that the long runs do not meet spec Section 9.2 on those cores (Sections 12 and 15); it changes no command, option or printed line.  The numerics were frozen at commit 88d908d on toybwr 2.2.0 (commit 576c314); Section 12 gives the freeze record.  The long runs of M4.5 run on the M4.5 commit 73bf5bc, which changes no number against 88d908d.  The developers checked every command and every printed line in this guide against the code at commit 3bee2b0 (M4.3b) on toybwr 2.2.0, and checked the command-line help, the `list` output, the hall-of-fame record and the comparison display of Section 8.4 again at 73bf5bc.

## 1. Purpose and Scope

The purpose of the current work is to describe how a user configures, runs, resumes and compares genetic algorithm (GA) studies on the toy boiling water reactor (BWR) model with `gatool`.  `gatool` is one tool that runs every GA variant the developers built for the toy BWR (the reference GA, the correlated phenotype GA (CPGA), the asymmetric fitness GA (AFGA), the sexual-selection GA (SSGA) and the slicing with punctuated equilibrium CPGA (SPECPGA)) and every compatible combination of them, on the 240-, 560- and 764-bundle cores, with any subset of the toy model's fresh fuel types.  Every parameter has a default, and every run records its full configuration and the toy model identifier.

The guide is written for Pete and the developers of the GA Improvement project, who run GA studies from the command line or from Python.  The programmer's manual (`docs/general/programmers-manual.md`) describes the code; the verification and performance report (`docs/general/report.md`) gives the results.

The approved behavior is spec revision 3 (`docs/gatool/spec.md`), which Pete confirmed (decisions #15 to #17).  This guide cites the spec as "spec Section n", in revision 3's numbering.

## 2. Setup

### 2.1 Requirements

`gatool` needs Python 3.13 with the packages of the repository's `requirements.txt`: numpy, scipy, matplotlib and pytest.  matplotlib is needed only for the figure of the `compare` command; without it, `compare` writes the table and prints a note.  `gatool` uses the repository's own `toybwr/` package, which it never changes.  The loading gene (Section 7.6), which is the default of every configuration with the CP genome, needs toybwr 2.2.0 or later data files, or a fuel table that supplies the loadings (Section 7.5).  A fresh-type selection needs toybwr 2.1.0 or later (error E16).

### 2.2 Installation

`gatool` is a package in the repository root, not an installed package.  Therefore, every command runs from the repository root.

1. Clone the repository and change to its root folder.
2. Install the packages, if they are not installed already:
   ```bash
   python3 -m pip install -r requirements.txt
   ```
3. Check the installation:
   ```bash
   python3 -m gatool list
   ```
   The command prints the four axes, the five presets, the figures-of-merit table and the 16 combinations, and ends with exit code 0.  The first lines read:
   ```text
   Axes: genome (ref | cp), fitness form (linear | af), mating (roulette | ss), schedule (single | spe)
   Presets: reference = ref, cpga = cp, afga = af, ssga = ss, specpga = cp+spe
   ```
4. Optionally, run the tool's tests (about 9 minutes):
   ```bash
   python3 -m pytest -q tests/gatool
   ```
   Long tests (the preset identity checks) are skipped unless the environment variable `GATOOL_SLOW=1` is set.

## 3. Core Concepts

### 3.1 The Four Axes and the Combinations

`gatool` treats each GA concept as one choice on one of four independent axes (spec Section 3):

| Axis | Choices | Token |
|---|---|---|
| Genome | reference genome (Mueterthies et al.), or the correlated phenotype (CP) genome | `cp` |
| Fitness form | linear terms, or asymmetric (log-margin) terms on the limited figures | `af` |
| Mating | roulette, or sexual selection (SS) with a separate appeal | `ss` |
| Schedule | one stage, or slicing with punctuated equilibrium (SPE) | `spe` |

A variant is named by its tokens joined with "+" in the order `cp`, `af`, `ss`, `spe`; `ref` names the variant with no token.  For example, Pete's combination is `cp+ss+spe` and the SPECPGA is `cp+spe`.  Of the 16 combinations, 12 are valid.  The four that use `spe` without `cp` are refused (error E1), because the SPE slice is defined only on the CP genome's gene groups; the spec reserves SPE on the reference genome for future work (spec Section 11).  `python3 -m gatool list` prints the 16 combinations with their status.

The `af` token follows the figures-of-merit table.  A run is `af` when any figure uses the asymmetric form, whatever the variant name says, and naming `af` sets the AFGA's asymmetric terms as the starting point.  When the name and the table disagree, the tool names the run by the table and warns (W5).

### 3.2 Presets

The five existing GAs are presets:

| Preset | Variant | Changes from the variant's defaults |
|---|---|---|
| `reference` | `ref` | none |
| `cpga` | `cp` | `cp.fresh_gene = "enrichment_gd"` (the old gene, Section 7.7) |
| `afga` | `af` | none beyond the `af` token's terms |
| `ssga` | `ss` | none beyond the `ss` token's terms |
| `specpga` | `cp+spe` | `cp.fresh_gene = "enrichment_gd"` (the old gene) |

A preset may be combined with overrides, for example `--preset ssga --set ss.top_k_elite=5`.  The run then differs from the verified configuration, and the tool warns (W3).

### 3.3 Figures of Merit, Fitness, Appeal and F_ref

The selection fitness and the SS appeal are both built from one table of figures of merit, `[fom.<name>]` (spec Section 5.2).  Each figure has a role (`fitness`, `appeal`, `both` or `off`), a form (`linear` or `asym`) and weights.  The selection fitness is `fom.f0` plus the sum of the fitness terms, and the appeal is the sum of the appeal terms; larger is better for both.

Every evaluated design also carries **F_ref**, the reference GA fitness with the default table and the per-core normalizations, whatever fitness the GA selected on.  Therefore, F_ref puts every run on one core and one model identifier on one scale, and every comparison table ranks on it.  F_ref is not comparable across cores.  The per-core normalizations come from the data file: the reference cost is the fresh-fuel cost of the data file's reference pattern (28.8 M$ per quarter core on the 240-bundle core, 67.2 M$ on the 560 and 91.2 M$ on the 764), and the target cycle length is the data file's `target_EFPD` (620 EFPD on all three cores).

### 3.4 The Toy Model, the Problem and the Model Identifier

`gatool` reads the core, the fuel types and the limits from a `toybwr` data file (`run.core` picks the released file of the 240-, 560- or 764-bundle core; `run.data` names any other file).  A **problem** is a data file together with the fresh fuel types allowed in the run (Section 6).  `toybwr` gives each problem a **model identifier**, for example `bwr-toy-2.2.0+data.ad4809074f80` for the default problem of the 240-bundle core on toybwr 2.2.0.  A problem with a fresh-type selection gets a selection part, for example `bwr-toy-2.2.0+data.ad4809074f80.types.60c2dbcdee2c`.  Every run file records the identifier, and the tool never mixes results from different identifiers in one output folder (E9), one summary or one comparison (Section 9.4).

### 3.5 Verified Combinations and Stored Results

"Verified" means that a combination has stored 240-core results that the tool reproduces: `ref`, `cp`, `ss` and `cp+spe` with 10 seeds, and `af` with 5 seeds, all made on toybwr 2.0.0 (identifier `bwr-toy-2.0.0+data.4b40e548443b`).  A run has stored results only when it uses the 240-bundle core's default problem, under an identifier that the developers have verified for its combination, with one of these combinations and, with `cp`, the old gene.  Any other run warns W1 ("no stored results").

The tool keeps the verified identifiers in one constant, `VERIFIED_240_IDS`, which maps each identifier to the combinations whose stored results count under it.  At the M4.4 freeze (commit 88d908d) the developers added the frozen toybwr 2.2.0 identifier of the 240-bundle core, `bwr-toy-2.2.0+data.ad4809074f80`, with all five combinations: `ref`, `cp`, `af` and `ss` because their runs on toybwr 2.2.0 are bit-identical to their runs on toybwr 2.0.0 and pass the statistical match, and `cp+spe` because `specpga` passes the statistical match (decision #16; Section 12).  Therefore, the five presets on the 240-bundle core's default problem on toybwr 2.2.0 have stored results and do not warn W1.  The entry holds only for the toybwr commit that the freeze recorded (576c314), because the identifier does not tell toybwr commits apart.  Each run file carries a flag `verified`, which is true only when the run has stored results and no W3 warning.

### 3.6 Seeds and Workers

Each seed is one independent run of the GA; the default is 10 seeds (0 to 9).  A seed's result depends only on its configuration and its number, not on the number of worker processes (`run.workers`) or on the order in which seeds run.  With fewer than 5 seeds, the tool warns (W4), because the seed-to-seed scatter of F_ref (about 0.3 on the 240-bundle core) is as large as most differences between GAs.

## 4. Quick Start

1. Run the `reference` preset with its 10 default seeds on 4 workers:
   ```bash
   python3 -m gatool run --preset reference --workers 4 --out runs/ref-240
   ```
   The `reference` preset has stored results under the frozen identifier (Section 3.5), so the tool prints no warning; it prints one line per complete seed it skips, if any, and then the summary.  Each seed takes about 1 to 1.5 minutes on the 240-bundle core (spec Table 20).
2. Look at the results in `runs/ref-240/`: one `run_seed<k>.json` and `run_seed<k>.txt` per seed, and `summary.json` and `summary.txt` (Section 8).
3. Run Pete's combination on the 560-bundle core with 5 seeds:
   ```bash
   python3 -m gatool run --variant cp+ss+spe --core 560 --seeds 0-4 --workers 4 --out runs/cpssspe-560
   ```
   The tool warns W1 (no stored results on the 560 core) and W3 is not given, because every parameter is at its default.
4. Compare two folders of the same core and model identifier:
   ```bash
   python3 -m gatool compare REF=runs/ref-240 SS=runs/ss-240 --out runs/compare-240
   ```
   The table is printed and written to `runs/compare-240/comparison.txt`, with the figure `fitness_vs_generation.png`.

For a quick try, the developers use a short configuration that runs in about a second per seed on the 240-bundle core:
```bash
python3 -m gatool run --variant cp+ss+spe --seeds 0-1 --out /tmp/try \
    --set ga.pop_size=10 --set ga.n_gen=3 --set ga.n_cycles=2 --set spe.debuts=[2]
```

## 5. Commands

The command line is `python3 -m gatool <command>`.  Every command ends with one of three exit codes:

| Exit code | Meaning |
|---|---|
| 0 | Done |
| 1 | `run` only: some seeds failed; each failed seed has `run_seed<k>.error.txt`, and the summary covers the complete seeds (Section 11.3) |
| 2 | A configuration error (every error listed at once), an unreadable file, a bad option value, or a refusal of `compare` |

### 5.1 `list`

`python3 -m gatool list` prints the axes, the presets, each figure of merit with its default role, form and weights, and the 16 combinations of spec Table 2 with their status, and ends with exit code 0.  The status is one of four kinds:
- "verified on 240 (n seeds)": the combination has n stored seeds on the 240-bundle core (`ref`, `af`, `ss`);
- "verified on 240 as the P preset (old gene, n seeds); new with the default loading gene": the stored seeds are those of preset P, which uses the old gene (Section 7.7), so the combination at its defaults, on the loading gene, has no stored results (`cp` and `cp+spe`);
- "new": no stored results;
- "rejected (E1: SPE needs the CP genome)".

The combinations part reads, at the M4.5 commit:
```text
Combinations (spec Table 2):
   1  ref            verified on 240 (10 seeds)
   2  cp             verified on 240 as the cpga preset (old gene, 10 seeds); new with the default loading gene
   3  af             verified on 240 (5 seeds)
   4  ss             verified on 240 (10 seeds)
   5  cp+spe         verified on 240 as the specpga preset (old gene, 10 seeds); new with the default loading gene
   6  cp+af          new
   7  cp+ss          new
   8  af+ss          new
   9  cp+af+ss       new
  10  cp+af+spe      new
  11  cp+ss+spe      new
  12  cp+af+ss+spe   new
  13  spe            rejected (E1: SPE needs the CP genome)
  14  af+spe         rejected (E1: SPE needs the CP genome)
  15  ss+spe         rejected (E1: SPE needs the CP genome)
  16  af+ss+spe      rejected (E1: SPE needs the CP genome)
```
The status describes stored results; whether a given run has them also depends on the core, the identifier and the gene (Section 3.5).  For example, `--variant cp` at its defaults warns W1, while `--preset cpga` does not.

### 5.2 `check`

```text
python3 -m gatool check [config.toml] [options]
```
`check` validates a configuration and prints it, without running any seed.  On success it prints each warning, the model identifier, the fresh types of the problem with each type's descriptors and loadings and the source of each value (`data`, `table` or `missing`), and, with `cp`, the CP fresh gene in use with its names, bounds and per-type values, marking any type the snap can never pick.  It then prints the configuration hash and the full resolved configuration as JSON.  On failure it prints every error and warning to the error stream and ends with exit code 2.

`check` without `--out` does not check the output folder (E9), because the default folder name holds the date.  `check --out DIR` also checks the folder.

### 5.3 `run`

```text
python3 -m gatool run [config.toml] [options]
```
`run` validates the configuration exactly as `check` does, prints each warning once, runs every seed of `run.seeds` that is not already complete in the output folder, writes the run files and the summary, and prints the summary.  Section 7 describes the output folder and resume.

### 5.4 Options of `check` and `run`

| Option | Sets | Value |
|---|---|---|
| `config` (positional, optional) | the whole user configuration | a TOML file (Section 5.6) |
| `--preset P` | the preset | `reference`, `cpga`, `afga`, `ssga` or `specpga` |
| `--variant V` | `run.variant` | `ref`, tokens joined with "+", or a preset name |
| `--core N` | `run.core` | 240, 560 or 764 |
| `--data PATH` | `run.data` | any data file that `toybwr` accepts; overrides `--core` |
| `--fresh-types SPEC` | `fuel.fresh_types` | `all`, or fuel-type names separated by commas, for example `E45G4,E46G4` |
| `--seeds S` | `run.seeds` | integers and ranges separated by commas, for example `0-4,7` |
| `--workers N` | `run.workers` | the number of parallel worker processes |
| `--out DIR` | `run.out` | the output folder |
| `--set KEY=VALUE` | any parameter | repeatable; `KEY` is `section.key` (for example `ss.top_k_elite`), and `VALUE` is read as a TOML value, else kept as text |
| `--verbose` | — | prints one line per generation of each seed (best F, F_ref of the best design, EFPD) |

The values combine in this order: the configuration file first, then the options, then each `--set` in turn, so a later value wins.  A `--set` value follows TOML: `--set ga.p_mut=0.3`, `--set ref.relax=true`, `--set spe.debuts=[20,45]`, `--set 'spe.stages=[["fresh"],["move","fresh","dmax"]]'`.  A value that is not valid TOML is kept as text, so `--set spe.frozen_design=E45G4` sets the text `E45G4`.

**Command-line help.**  `python3 -m gatool --help` lists the four commands, and `python3 -m gatool <command> --help` lists a command's options.  `check --help` and `run --help` print the same options; at the M4.5 commit `run --help` prints:
```text
usage: python -m gatool run [-h] [--preset PRESET] [--variant VARIANT]
                            [--core CORE] [--data DATA]
                            [--fresh-types FRESH_TYPES] [--seeds SEEDS]
                            [--workers WORKERS] [--out OUT] [--set KEY=VALUE]
                            [--verbose]
                            [config]

positional arguments:
  config                TOML configuration file (optional)

options:
  -h, --help            show this help message and exit
  --preset PRESET       start from a preset: reference, cpga, afga, ssga or
                        specpga
  --variant VARIANT     combination of options, for example cp or cp+ss+spe
                        (see list)
  --core CORE           core size: 240 (default), 560 or 764
  --data DATA           toy model data file to use instead of the core's
                        released file
  --fresh-types FRESH_TYPES
                        fresh fuel types of the problem: "all" or names
                        separated by commas
  --seeds SEEDS         seeds to run: a range such as 0-9, or numbers
                        separated by commas (default 0-9)
  --workers WORKERS     number of seeds run at once (default 1)
  --out OUT             output folder (default runs/<variant>-<core>-<date>)
  --set KEY=VALUE       set one parameter, for example ga.n_gen=20; the value
                        is read as TOML; repeatable
  --verbose             print the log of every generation
```
The help is a reminder; the table above gives each option's full description.  `--seeds` also takes ranges and numbers together, for example `0-4,7`.  `compare --help` describes `--out` ("folder for comparison.txt and the figure (default: print only)") and names the folder argument `[LABEL=]DIR[,DIR...]` without a description (Section 5.5 describes it).  The top-level help describes only `list` (Section 15, item 14).

### 5.5 `compare`

```text
python3 -m gatool compare [LABEL=]DIR[,DIR...] [[LABEL=]DIR[,DIR...] ...] [--out DIR]
```
Each argument is one configuration.  `LABEL=` names it in the table; without a label, the folder's name is used.  Several folders joined with commas are pooled into one configuration, for example the stored CPGA seeds 0 to 4 and 5 to 9: `CPGA=results/cpga,results/specpga/cpga-seeds5-9`.  A folder holds either `gatool` run files (`summary.json` and `run_seed<k>.json`) or a stored module run (`multiseed_summary.json` and `run_seed<k>.json`, written by `benchmarks/run_*.py`).  The first configuration is the baseline of the Welch t-test.  With `--out DIR`, the table goes to `DIR/comparison.txt` and the figure to `DIR/fitness_vs_generation.png`; without it, the table is only printed.  Section 8.4 describes the table.

`compare` refuses, with exit code 2 and a message that names the configurations and their identifiers, any set of folders that holds more than one model identifier.  Therefore, runs on different cores, on different selections or on different toybwr versions are never compared.  The stored results (toybwr 2.0.0) can be compared only with runs that carry the same identifier.

### 5.6 Configuration Files and Python

A configuration file is TOML, with one table per section.  The user lists only what changes; every other parameter takes its default.  For example:

```toml
[run]
variant = "cp+ss+spe"
core = 240
seeds = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
workers = 4
out = "runs/cpssspe-worst"

[fom.pbpr]
states = "worst"

[ss]
top_k_elite = 3

[spe]
stages = [["fresh"], ["move", "fresh", "dmax"]]
debuts = [25]
```

The Python interface takes the same sections as keyword arguments:

```python
import gatool
cfg = gatool.config(variant="cp+ss+spe", core=560, seeds=[0], ss={"top_k_elite": 5},
                    run={"workers": 2, "out": "runs/x"})
rows = gatool.run(cfg)        # validates first; returns one summary row per seed
```

`gatool.config(variant=None, preset=None, core=None, seeds=None, **sections)` builds the user configuration; `gatool.run(user, verbose=False)` validates it, runs it and returns one row per seed, in the order of `run.seeds` (a failed seed's row is `{"seed": k, "error": ...}`).  A validation failure raises `gatool.ConfigError`, whose `errors` and `warnings` attributes are lists of (code, message).  `gatool.run` prints each warning once.

**Import order and workers.**  `gatool` sets one BLAS thread per process when it is imported.  A Python script that imports numpy (or `toybwr`) before `gatool` and runs with more than one worker gets its workers started with the "spawn" method, so that each worker still has one BLAS thread.  Such a script must guard its run with `if __name__ == "__main__":`, which is Python's rule for spawned processes:

```python
import numpy as np        # numpy first
import gatool

if __name__ == "__main__":
    gatool.run(gatool.config(preset="cpga", run={"workers": 4, "out": "runs/cpga"}))
```

A script that imports `gatool` first, and the command line, need no guard.  The numbers do not depend on the start method.

## 6. Parameters

### 6.1 How Parameters Are Checked

A parameter belongs to one section.  The sections `[run]`, `[ga]`, `[heuristics]`, `[fom]` and `[fuel]` apply to every variant; `[ref]` applies only to the reference genome, and `[cp]`, `[ss]` and `[spe]` only when their token is on.  A parameter of a switched-off concept, or an unknown parameter, is an error (E6), because a silent no-op setting is the most common way to misread a result.  A value of the wrong type or out of its range is an error (E7).  Every parameter that differs from the preset's (or the variant's) default warns W3.

### 6.2 `[run]` and `[ga]`

| Parameter | Default | Range | Meaning |
|---|---|---|---|
| `run.variant` | `ref` | a valid combination or a preset name | The combination of concepts |
| `run.seeds` | `[0, 1, ..., 9]` | non-empty list of integers ≥ 0 | One independent run per seed |
| `run.workers` | 1 | ≥ 1 | Seeds run in parallel processes; results do not depend on it |
| `run.out` | `runs/<variant>-<core>-<date>` | path | Output folder, relative to the current folder; with `run.data` the data file's name replaces the core |
| `run.core` | 240 | 240, 560, 764 | Core size; picks `toybwr`'s released data file |
| `run.data` | none | path | Any other data file that `toybwr` accepts; overrides `run.core` |
| `ga.pop_size` | 75 | ≥ 4 | Designs per generation |
| `ga.n_gen` | 75 | ≥ 1 | Generations after generation 0 (the SPE slices included) |
| `ga.p_cross` | 0.8 | [0, 1] | Probability that a pair is crossed (else copied) |
| `ga.p_mut` | 0.2 | [0, 1] | Probability that a child is mutated |
| `ga.n_elite` | 1 | 1 ≤ n_elite < pop_size | Fittest designs copied unchanged (SS adds its appeal elite) |
| `ga.n_hof` | 5 | ≥ 1 | Hall-of-fame size |
| `ga.n_cycles` | 8 | ≥ 2 | Equilibrium cycles; the last one is scored |

The configuration hash leaves out `run.seeds`, `run.workers` and `run.out`, so seeds may be added to a folder, and the worker count may change, without E9.

### 6.3 `[heuristics]`

| Parameter | Default | Effect when off |
|---|---|---|
| `heuristics.checkerboard` | true | Reference genome: the 16 central locations join Region 3 (any batch).  CP genome: the 8 Region 0 locations are no longer reserved for fresh fuel |
| `heuristics.twice_burned_periphery` | true | Reference genome: the peripheral locations join Region 3, and the batch map is repaired by rules 1 to 3 (Section 10.2).  CP genome: the Region 2 rules are dropped, and the no-adjacent-once-burned rule covers the whole core |
| `heuristics.no_adjacent_once` | true | CP genome only: the decoder no longer avoids face-adjacent once-burned pairs inside the periphery |

Turning a heuristic off is a new configuration with no stored results (W3).

### 6.4 `[fom]`: Figures of Merit

| Figure | Normalized value | Limit | Default role | Default form | Default weight | Sign |
|---|---|---|---|---|---|---|
| `k` | mean over the states up to the target of \|1 − rodded k-eff\| | none | fitness | linear | w = 100 | penalty |
| `pbpr` | peak bundle power ratio (PBPR) per state: peak bundle power divided by the bundle power limit | 1.0 | fitness | linear, `states = "mean"` | w = 160 | penalty |
| `sdm` | beginning-of-cycle shutdown margin (SDM) divided by SDM_min | SDM_min | fitness | linear | w = 160 | penalty |
| `eoc` | cycle length / target EFPD | none | fitness | linear | w = 1 | reward |
| `cost` | fresh-fuel cost / reference cost | none | fitness | linear | w = 0.2 | penalty |
| `cost_per_efpd` | (cost / reference cost) / (cycle length / target EFPD) | none | off | linear | w = 1 | penalty |

Keys of each `[fom.<name>]` table: `role` (`fitness`, `appeal`, `both`, `off`), `form` (`linear`, `asym`), `w` (≥ 0; linear form only), `w_minus`, `w_plus` (≥ 0) and `x_c` (in (0, 1)) (asymmetric form only), and, for `pbpr` only, `states` (`mean` or `worst`).  A key of the other form is an error (E6).  `fom.f0` (default 800, any number) and `fom.f_floor` (default 0.001, > 0; the smallest roulette weight) complete the section.

The asymmetric form is the AFGA's.  For a limited figure with margin variable x (x = 2 − PBPR for each state, x = SDM / SDM_min), the term is −w_minus · max(0, −λ(x)) + w_plus · max(0, λ(x)), where λ(x) = ln x above x_c and its tangent line below x_c.  Only `pbpr` and `sdm` have a limit, so only they may use it (E11).  With `states = "worst"`, the PBPR penalty takes the worst state instead of the mean over the states, so a design over the limit in one state pays as if it were over in all of them; the option is off by default.

The tokens change the table: `af` sets `pbpr` to the asymmetric form with w_minus = 160, w_plus = 1.0, x_c = 0.5, and `sdm` with w_minus = 160, w_plus = 0.2, x_c = 0.5; `ss` turns `cost` off and puts `cost_per_efpd` in the appeal with w = 1 (Pete's choice of appeal).  A figure in the appeal needs `ss` (E6), and `ss` needs at least one figure in the appeal (E10).  A figure with role `both` is counted twice and warns W2.

### 6.5 `[fuel]`: Fresh Types and the Fuel Table

| Parameter | Default | Meaning |
|---|---|---|
| `fuel.fresh_types` | none (the data file's own problem) | `"all"`, or a non-empty list of fuel-type names of the data file, each named once: the fresh types the GA may load (Section 7 of this guide, "Choosing the Fresh Fuel Types") |
| `fuel.<type>.<key>` | A: `enrichment_wt_pct` 4.2, `n_gd_rods` 8; B: 3.6, 5 | The tool's own fuel table (spec Table 13): descriptors and assembly loadings for a type of the data file |

The keys of `[fuel.<type>]` are exactly the data file's names: the three descriptors `enrichment_wt_pct`, `gd2o3_wt_pct`, `n_gd_rods`, and the two loadings `u235_kg_per_m`, `gd2o3_kg_per_m`.  Any other key is E6.  Revision 2's names `u235_wt` and `n_gd` are refused (E6), and the message gives the new name.  A row for a type that is not in the data file is E6.

### 6.6 `[ref]`: Reference Genome

| Parameter | Default | Meaning |
|---|---|---|
| `ref.relax` | false | Yarsky–Bielen exposure under-relaxation; use only if period doubling is seen.  With `cp`, `relax = true` is E2 and any setting is E6 |

The padding, the batch-map repair (rules 1 to 3, Section 10.2) and the six mutation moves with equal probability are fixed.

### 6.7 `[cp]`: CP Genome

| Parameter | Default | Range | Meaning |
|---|---|---|---|
| `cp.fresh_gene` | `loading` | `loading`, `enrichment_gd` | The CP fresh gene (Section 7.6): the assembly loading gene, or the old gene of revision 2 (only without a selection, E17).  The `cpga` and `specpga` presets set `enrichment_gd` |
| `cp.mutation` | `never_silent` | `never_silent`, `gaussian` | Never-silent mutation (CPGA revision 3), or the Gaussian step of CPGA revisions 1 and 2; `gaussian` with `spe` is E3 |
| `cp.sig_dr` | 1.0 pitch | > 0 | Mutation standard deviation of Δr |
| `cp.sig_dth` | 15° | > 0 | Mutation standard deviation of Δθ |
| `cp.sig_fresh` | 0.25 | > 0 | Mutation standard deviation of each of the two fresh-gene values, as a share of its range (hi − lo) |
| `cp.sig_dmax` | 0.5 pitch | > 0 | Mutation standard deviation of D_max |
| `cp.mut_draws` | 20 | ≥ 1 | Never-silent mutation: draws per part |
| `cp.mut_parts` | 10 | ≥ 1 | Never-silent mutation: parts tried |
| `cp.dmax` | 2.0 pitches | [0.5, 4] | Starting (and, when frozen, fixed) D_max |
| `cp.freeze_dmax` | true | true, false | Freeze D_max.  With `spe` the stage schedule decides, and setting it is E5 |
| `cp.dr_init` | 3.0 pitches | (0, 9] | Initial Δr drawn from [−dr_init, +dr_init] |

D_max is the CP genome's one global gene, a distance in pitches (one pitch is the center-to-center spacing of two neighboring core locations).  In the decoder it bounds how far from its target a bundle finishing its second cycle may be placed: if the nearest allowed free location is more than D_max from the bundle's target point, the bundle is discharged instead (`ssga/cpga.py` at 73bf5bc, function `decode`, Appendix J, lines 336 to 338; F-0233).

### 6.8 `[ss]`: Sexual Selection

| Parameter | Default | Range | Meaning |
|---|---|---|---|
| `ss.top_k_elite` | 10 | 1 to pop_size | Pickiness of the appeal elite: it is the most appealing of the `top_k_elite` fittest designs |
| `ss.top_k_final` | 10 | 1 to pop_size | The reported design is the most appealing of the `top_k_final` fittest designs of the final generation |
| `ss.p_elite` | 0.2 | [0, 1] | Share of child pairs fathered by the fitness elite |
| `ss.k_mate` | 3 | 1 to pop_size − 1 | Roulette candidates the elite chooses its mate from (most appealing wins) |
| `ss.rest_k` | 1 | 1 to pop_size − 1 | Candidates for the second parent of other pairs (1 = plain roulette) |

With both `top_k` values at 10 the tool reproduces the SSGA.  `top_k_elite = 1` makes the appeal elite the fitness elite.  With `ss`, `ga.n_elite` plus the appeal elite must leave at least one other design (E7).

### 6.9 `[spe]`: Slicing with Punctuated Equilibrium

| Parameter | Default | Meaning |
|---|---|---|
| `spe.stages` | `[["move"], ["move", "fresh", "dmax"]]` | Gene groups open in each stage.  Each stage adds at least one group, the first opens `move` or `fresh`, and the last opens every group (else E4) |
| `spe.debuts` | `[25]` | Generation at which each later stage starts: one per later stage, increasing, within 1 to `ga.n_gen` (else E4) |
| `spe.frozen_design` | the first pickable fresh type of the problem in data-file order (A on the default problem) | Fresh design the closed fresh genes hold (Section 7.9) |
| `spe.frozen_move` | `shared` | Closed move genes: `shared` (one random shuffle per seed, the same for every design) or `zero` (every bundle targets its own location before the snap) |
| `spe.debut_mode` | `mutated` | At a debut, each newcomer is the elite with every gene mutated, never silently (`mutated`), or drawn at random (`random`) |
| `spe.debut_parent` | `fitness_elite` | With `ss` only: newcomers built from the fitness elite, or `both` (half from each elite; both elites are always kept).  With an odd number of newcomers, the first half rounded up comes from the fitness elite |

For example, `stages = [["fresh"], ["move", "fresh"], ["move", "fresh", "dmax"]]` with `debuts = [20, 45]` slices on the fresh designs first, adds the shuffle at generation 20 and frees D_max at generation 45.

## 7. Choosing the Fresh Fuel Types

### 7.1 Terms

- A **fresh type of the problem** is a fuel type that the GA may load as fresh fuel in the run.  Without a selection these are the types of the data file's fresh inventory (A and B in every released file); with a selection they are the selected types.
- A **selection** is the list of fresh types the user allows for one problem (`fuel.fresh_types`, or `--fresh-types`).  The tool passes it unchanged to `toybwr`.
- The **default model** is the toy model built from the data file with no selection.  It holds the data file's reference pattern.
- **Data-file order** is the order of the types in the data file's `fuel_types` section.

### 7.2 Making a Selection

1. Name the types on the command line or in the configuration file:
   ```bash
   python3 -m gatool check --variant cp --fresh-types E45G4,E46G4
   ```
   ```toml
   [fuel]
   fresh_types = ["E45G4", "E46G4"]
   ```
   `"all"` allows every type of the data file (42 types in the toybwr 2.2.0 files: A, B and the 40 library types E42G0 to E49G8).
2. Read the `check` output.  It shows the identifier with its selection part, the fresh types of the problem in data-file order, and each type's descriptors and loadings with their sources:
   ```text
   model: bwr-toy-2.2.0+data.ad4809074f80.types.60c2dbcdee2c
   fresh types of the problem: E45G4, E46G4
     E45G4: enrichment_wt_pct 4.5 (data), gd2o3_wt_pct 4 (data), n_gd_rods 12 (data), u235_kg_per_m 2.125984 (data), gd2o3_kg_per_m 0.291294 (data)
   ```
3. Run with the same options.  The run warns W1 (a selection has no stored results) and W3 (`fuel.fresh_types` differs from the preset).

A type name that is not in the data file, a type named twice, or a value that is neither `"all"` nor a list of names is E13, and the message lists every type the data file defines.  An empty list is E14.  A toybwr older than 2.1.0 cannot select (E16).

### 7.3 A Selection Is a Different Problem

With a selection, only the fresh fuel changes: both genomes load fresh fuel only from the selected types, and the burned fuel (the once- and twice-burned inventory) is the data file's.  The regions, the CP genome's reference state (cycle 1 and the snap order) and the per-core normalizations come from the default model, so they do not depend on the selection.

However, a selection is a different problem from the default one, in three ways:
1. **Its own identifier.**  `toybwr` adds a selection part (`.types.<12 hex digits>`) to the identifier.  Therefore, a run with a selection is never compared with a run of the default problem or of another selection, even on the same core.
2. **Its own depletion window.**  `toybwr` sets the depletion window of each problem.  A selection that holds at least one library type depletes 11 steps, so its window ends at 1076.09 EFPD instead of 684.78 EFPD, and each evaluation costs up to about 1.5 times as much.  The default problem and a selection of A and B only keep 7 steps.
3. **An explicit `["A", "B"]` is a selection too.**  `toybwr` then gives each named type the data file's full fresh count (twice the default problem's fresh candidates) and an identifier with a selection part.  Such a run is a different problem from the default one, with no stored results (W1), although it uses the same two types and the 7-step window.

### 7.4 Descriptors and Assembly Loadings

A fuel type's **descriptors** are the three numbers that describe its design in the data file: its U-235 enrichment (`enrichment_wt_pct`), its Gd2O3 concentration (`gd2o3_wt_pct`) and its number of Gd rods (`n_gd_rods`).  The tool reads and records the descriptors of every fresh type of the problem and never drops one; a missing descriptor is shown as `missing`, which is not an error.  Descriptors set no gene, except the presets' old gene (Section 7.7).

A fuel type's **assembly loading** is two numbers: the mass of U-235 and the mass of Gd2O3 in one assembly per meter of active height, in kg/m (`u235_kg_per_m` and `gd2o3_kg_per_m`).  The loading describes the assembly as a whole, whatever its enrichment, Gd concentration and Gd rod count.  In the toybwr 2.2.0 data files, U-235 spans 1.70 to 2.31 kg/m and Gd2O3 0 to 0.61 kg/m over the 42 types; type A has 1.98 and 0.25 kg/m, and type B 1.70 and 0.11 kg/m.  A toybwr 2.2.0 data file carries both loadings for every type; a data file of toybwr 2.0.0 or 2.1.0 carries none, also when toybwr 2.2.0 reads it.

### 7.5 The Fuel Table `[fuel.<type>]` and Warning W7

The fuel table supplies values that the data file lacks, and loadings that replace the data file's:
- **Descriptors:** a table value fills a descriptor the data file lacks.  Where both give a value for the same type and key, they must be equal (as numbers, so 12 and 12.0 agree); otherwise the run stops with E12 (b).
- **Loadings** (decision #15): a table value is used.  It fills a loading the data file lacks, and it replaces the data file's value where both give one.  Where it replaces a different value, the tool warns W7, naming the type, the loading, both values, and that the table's value is used.  A table value equal to the data file's changes nothing and gives no warning.

For example:
```bash
python3 -m gatool check --variant cp --set fuel.E45G4.u235_kg_per_m=2.0
```
prints
```text
warning W7: [fuel.E45G4] u235_kg_per_m = 2.0 differs from the data file's 2.125984 for fuel type 'E45G4': the table's value is used
```
and `check` shows that loading's source as `table`.  A table loading can widen the loading gene's scale (Section 7.6), because the scale is taken after the table is applied; W7 makes that visible.

Every value, from either source, must be a finite number or null; a loading must also be non-negative.  Anything else (text, true or false, a negative loading, an infinite value) is E12 (e).  A loading of zero is allowed: the library's types without Gd have a Gd2O3 loading of 0.

### 7.6 The CP Fresh Gene: the Loading Gene and Its Even First-Generation Draw

With the CP genome, each quarter-core location has one gene: a move (Δr, Δθ) and two fresh-design values, plus one D_max gene per genome.  `cp.fresh_gene` chooses the two fresh values.  The default for every `cp` configuration is the **loading gene** (decision #17): the assembly's U-235 loading, then its Gd2O3 loading, in kg/m.

- **Library-wide scale.**  Each loading's bounds are its minimum and maximum over every fuel type of the data file, never over the selection.  So a gene value means the same assembly loading in every problem built from that data file, and a selection, or a later type added to a problem, never changes it.  On the toybwr 2.2.0 files the bounds are 1.700787 to 2.314961 kg/m for U-235 and 0 to 0.607922 kg/m for Gd2O3.  For the snap, each value is scaled to (x − lo) / (hi − lo).
- **Snap.**  Each fresh location gets the fresh type of the problem with the closest loadings, by the Euclidean distance in the scaled plane, and that type's two loadings are written back into the gene.  Ties go to the cheaper type, then to the earlier type in data-file order; two distances tie only when they are exactly equal (decision #8).
- **Never-silent fresh step.**  A fresh mutation moves the location to the nearest other fresh type whose loadings differ, so the loading changes at the first draw.  Ties are broken as for the snap.
- **Even first-generation draw.**  Wherever the loading gene is drawn from scratch, the tool first draws a fuel type, each pickable fresh type of the problem (Section 7.8) being equally likely, and then sets the two genes exactly to that type's loadings.  This happens in generation 0 when the fresh genes are open (every `cp` run without `spe`, and an SPE schedule whose first stage opens `fresh`), and for the newcomers of the SPE `random` debut.  It does not happen in the `mutated` debut, which adds random steps to the elite's genes, nor where the fresh genes are closed.  The draw takes the same random numbers as revision 2's uniform draw, so every later random number of the run is unchanged.  On the 240-bundle default problem, generation 0 is therefore about half A and half B.

The spec states what generation 0 is in these words (spec Section 6.4 item 2):

> **What generation 0 is** [D17].  Generation 0 is a set of random designs, made under the same rules as every later generation.  The checkerboard (Region 0) and twice-burned periphery (Region 2) rules apply from generation 0 when they are on.  The fresh fuel depends on the gene and on SPE:
> - with the loading gene and open fresh genes (every `cp` run without `spe`, and an SPE schedule whose first stage opens `fresh`), each fresh location's fuel type is drawn evenly from the pickable fresh types of the problem (item 7), and its two genes are set from that type's loadings;
> - where the first SPE stage keeps the fresh genes closed (`cp+spe` at the defaults), every fresh location holds `spe.frozen_design` (item 9);
> - the old gene, where the fresh genes are open (the `cpga` preset), draws its two values uniformly, as in revision 2.
>
> Burned bundles are not given an assigned or average burnup: their exposures come from depleting the common reference state, cycle by cycle, as in revision 2.

With the loading gene, every fuel type of the data file needs both loadings, because the scale covers the whole library.  A type without them is E12 (a), and the message names every such type.  Therefore, the loading gene runs on a toybwr 2.0.0 or 2.1.0 data file only when `[fuel.<type>]` gives both loadings for every type of the file.

A `cp` configuration on the loading gene has no stored results, because the stored `cp` and `cp+spe` runs used revision 2's gene; it warns W1 on every core.

### 7.7 The Old Gene of the `cpga` and `specpga` Presets

The **old gene** (`cp.fresh_gene = "enrichment_gd"`) is revision 2's gene, kept so that the `cpga` and `specpga` presets reproduce the stored runs.  Its two values are exactly `enrichment_wt_pct` then `n_gd_rods`, whatever other descriptors the data file has (toybwr 2.2.0 gives A and B a `gd2o3_wt_pct`; the old gene does not use it).  On the default problem it is A = (4.2, 8) and B = (3.6, 5), with revision 2's bounds (the minimum and maximum over the fresh types of the problem), revision 2's uniform random draw and revision 2's random-number order.

Any `cp` configuration may use the old gene, but only without a selection: the old gene with `fuel.fresh_types` set is E17.  With the old gene, each fresh type of the problem needs both of its values, else E12 (a).  A `cp` configuration named by its tokens that sets the old gene (`--variant cp --set cp.fresh_gene=enrichment_gd`) warns W3, while `--preset cpga` does not.  `--preset cpga --set cp.fresh_gene=loading` warns both W3 and W1.

### 7.8 Pickable Types, Warning W6 and One-Type Problems

When two or more fresh types of the problem have exactly the same two gene values, the snap always loads the same one of them (the cheaper, then the earlier in data-file order) and can never load the others.  The tool warns W6, naming each type that can never be picked and the type picked in its place; the run goes on.  The types the snap can load are the **pickable** fresh types, and the even draw draws only among them.  The released data files have no two types with the same loadings, so W6 arises only from a fuel-table override or a user data file.  For example, setting E46G4's loadings equal to E45G4's gives:

```text
warning W6: fresh types ['E46G4'] have the same loading gene values as E45G4 ({'u235_kg_per_m': 2.125984, 'gd2o3_kg_per_m': 0.291294}): the snap always loads E45G4, so ['E46G4'] can never be picked; spe.frozen_design = 'E46G4' is one of them, so the closed fresh genes load E45G4 instead
```

The last clause appears only with `spe` and a named `spe.frozen_design` that is not pickable.  `check` marks such a type "(never picked: the snap loads E45G4)".

**One pickable type.**  With one fresh type, or when every fresh type has the same two gene values, every fresh location gets that type.  CP genome: the fresh genes are still drawn, crossed, written back and recorded, but no mutation changes them, so an SPE first stage that opens only `fresh` is E4.  Reference genome: every fresh-type gene is 0, and when the mutation draws the "change fresh type" move it draws again among the other five moves.

### 7.9 The Frozen SPE Design

With `spe`, the closed fresh genes hold `spe.frozen_design`.  Its default is the first pickable fresh type of the problem in data-file order, which is A on the default problem of every released file.  The default is resolved after the selection and the gene, so a selection without A never fails on the default; `check` prints the resolved value, and the default never counts as a change (W3).  A named design that is not a fuel type of the data file is E12 (d); one that is in the data file but not among the fresh types of the problem is E15.

### 7.10 Reference Genome under a Selection

The reference genome uses no descriptors and no loadings.  Each fresh-type gene is an integer naming a fresh type of the problem in data-file order, and the "change fresh type" move picks uniformly among the other fresh types.  On the default problem this is revision 2's rule, with the same random draws.

## 8. Outputs

### 8.1 The Output Folder

`run` writes into `run.out` (default `runs/<variant>-<core>-<date>`).  One folder holds one configuration on one model identifier.  The folder holds:

| File | Content |
|---|---|
| `run_seed<k>.json` | The full run record of seed k (Section 8.2).  Written last; its presence with the text file marks a complete seed |
| `run_seed<k>.txt` | A short text report of seed k |
| `summary.json`, `summary.txt` | Statistics over every complete seed in the folder (Section 8.3) |
| `run_seed<k>.error.txt` | Only when seed k failed: the traceback (Section 11.3) |

Every file is written under a temporary name ending in `.tmp` and moved into place, so a stop at any instant never leaves a half-written file under its real name.  JSON files are strict JSON: a quantity with no value is `null`, never `NaN`.

### 8.2 The Run File of One Seed

Each `run_seed<k>.json` records:
- **Provenance:** `gatool_version`, `git_commit` (with `-dirty` when `gatool/`, `ssga/` or `toybwr/` has uncommitted changes), `variant`, `config` (the full resolved configuration), `config_hash`, `model_version` (the model identifier), `core` (240, 560 or 764 bundles), `window_efpd` (the end of the problem's depletion window, in EFPD), `data_file`, `verified`, `seed`, `time_s` (the seed's run time), `n_eval` (distinct designs evaluated) and `warnings`.
- **The fuel record** in `config.fuel`: `fresh` (fresh types of the problem), `descriptors`, `loadings` (every type of the data file), `source` (`data`, `table` or `missing` for each value) and, with `cp`, `gene` (the gene's `kind`, `names`, per-type `design` values, `bounds` and `unpickable` types).
- **The reported and the fittest design** (`reported`, `fittest`): F_ref, the selection fitness `F` (and `F_at_selection`, the value the GA saw), `appeal` with `ss`, every figure's value and term, PBPR (and per state), SDM, EFPD (`L_efpd`), cost, the fresh, once- and twice-burned counts, `n_fresh_by_type` (one count per fresh type of the problem, in data-file order, zeros included, summing to `n_fresh`), the settling residual, `efpd_extrapolated` (Section 9), the genome, the last cycle's loading map, the regions, `valid` and `invalid_reasons` (the loading-validity check over every equilibrium cycle), and, with `cp`, the decoder's repair counts.  With `ss`, the reported design is the most appealing of the `top_k_final` fittest designs of the final generation, and the fittest design is the hall-of-fame best; without `ss`, both are the hall-of-fame best.
- **The CP genome** under the gene's names: `fresh` = {`u235_kg_per_m`: [...], `gd2o3_kg_per_m`: [...]} for the loading gene, or {`enrichment_wt_pct`, `n_gd_rods`} for the old gene, beside `dr`, `dth` and `dmax`; the loading map names each fresh location's type (`map.design_type`).
- **The hall of fame** (`hof`): F, F_ref and genome of each member.  A CP genome is recorded in the same form as in the reported and fittest designs (`dr`, `dth`, `fresh`, `dmax`), since the M4.5 commit 73bf5bc; a run file written before it records the hall of fame's CP genomes as `dr`, `dth`, `u`, `d`, `dmax`, where `u` and `d` are the gene's first and second names (`config.fuel.gene.names`).
- **The history** per generation: `best_F`, `mean_F`, `best_F_ref`, `F_ref_of_best`, `n_feasible` (designs with no PBPR excess in any state up to the target and an SDM at or above SDM_min), and the best design's PBPR, SDM, EFPD, cost and fresh count; with `spe` the `stage` and the `debut` flag; with `ss` the elite-pair count and the appeal elite's figures.
- **SPE:** `stages`, `debuts` and `debut_draws` (mean and largest number of draws a debut newcomer needed).

The reported design's figures come from the design evaluated alone, as the module run scripts report their best design; they can differ from the GA's batch value by up to about 1e-5 in F, and `F_at_selection` keeps the batch value.

`run_seed<k>.txt` gives the same provenance in short form, each warning, the reported and the fittest design (marking an extrapolated EFPD "(extrapolated)"), and the F_ref of the selection-best design every 5th generation.

### 8.3 The Summary

`summary.json` and `summary.txt` are rewritten at the end of every `run` command, over every complete seed in the folder.  They give:
- one line per seed: F_ref, F, PBPR, SDM, EFPD, cost, the fresh count by type, the validity, whether the cycle length was extrapolated (`yes`, `no`, or `n/a` for a run file older than the flag) and the run time;
- the mean, standard deviation, minimum and maximum over seeds of every quantity, including one statistic per fresh type (`n_fresh_<type>`);
- the thermal-limit block: how many reported designs exceed the PBPR limit of 1.0 in any state up to the target, the largest PBPR, and the mean F_ref of the designs within the limit;
- `n_efpd_extrapolated`: how many reported designs have an extrapolated cycle length; a seed whose run file is older than the flag (`n/a`) is not counted;
- **two times** (decision #10): the wall time of the last command, labeled "wall time of the last command" (`wall_time_last_command_s`), and the total compute time, the sum of the seeds' run times (`compute_time_s`).  After a resume, the wall time covers only the last command; the compute time covers every seed in the summary.

For example:
```text
wall time of the last command 1.2 s; total compute time 1.5 s (sum of the seeds' run times)
designs over the PBPR limit 2 of 3; max PBPR 1.5455; mean F_ref within the limit 790.8663
designs with a cycle length extrapolated past the depletion window 1 of 3
```

### 8.4 The Comparison Table

`compare` writes a table in the form of `results/specpga/comparison/comparison.txt`:
1. **The main table:** per configuration, the mean ± standard deviation of F_ref, EFPD, cost, PBPR, SDM, the fresh count, one column per fresh type (`n_<type>`) and the cost per 100 EFPD.  The type columns cover every type that any listed configuration has, in order of first appearance; a configuration without a type shows 0.
2. **Thermal limit and criticality:** the designs over the limit, the largest PBPR, the mean criticality penalty, the mean PBPR penalty and the mean F_ref within the limit.
3. **Extrapolated cycle lengths:** per configuration, "k of n" reported designs with `efpd_extrapolated`.  **Runs without a flag.**  A stored module run (`multiseed_summary.json`) carries no flag and no k-eff, and a `gatool` run file written before M4.3b (a folder resumed across that code change, Section 11.1) carries no flag.  Such a seed cannot be counted either way, and the tool does not guess the flag from the cycle length, because the file lacks the window and the k-eff.  Therefore, for a configuration in which at least one seed has no flag, `compare` prints, in place of "k of n":
   ```text
   n/a: <k> of <n> seeds carry no flag (stored module run or a run file older than the flag)
   ```
   where k is the number of seeds without a flag and n the number of seeds.  `compare` meets a stored module run only on toybwr 2.0.0's identifier, because it refuses mixed identifiers (Section 5.5).
4. **Welch t** of F_ref, EFPD, cost, PBPR, SDM and cost per 100 EFPD of each configuration against the first one (|t| > 2.1 is roughly significant at 5% for 10 against 10 seeds).
5. **Mean best F_ref by generation.**  The columns follow the runs: every 10th generation, the last one, and each SPE debut minus one, the debut and the debut plus one.  With 75 generations and a debut at 25 this is the stored table's columns (0, 10, 20, 24, 25, 26, 30, 40, 50, 60, 75) plus 70.
6. **Per seed:** F_ref, EFPD and cost of each configuration, with `[x]` on a design whose cycle length was extrapolated.  A seed is marked `[x]` only when its flag is true, so a seed without a flag is never marked; in a configuration that holds both kinds of seed, the seeds whose flag is true are still marked.

A configuration with a W3 warning is marked `*`.  The figure `fitness_vs_generation.png` plots the mean best F_ref over seeds by generation when matplotlib imports.

For stored module runs, `compare` reads the per-type counts from `n_fresh_by_type` if a row has it, and otherwise from every key `n_<Name>` whose name begins with a capital letter (`n_A`, `n_B` in the stored results).  The counts must sum to the row's `n_fresh`; if they do not, `compare` stops with exit code 2 and names the file and seed.

## 9. Extrapolated Cycle Lengths

### 9.1 What the Toy Model Does

The toy model follows each cycle over a **depletion window** of `n_steps` steps of 2.5 GWd/t: 7 steps (window end 684.78 EFPD) on the default problem, and 11 steps (1076.09 EFPD) on a selection that holds a library type.  When the core is still supercritical at the last depletion state (the hot all-rods-out k-eff is at or above the critical target), toybwr 2.2.0 estimates the cycle length by linear extrapolation past the window (decision #14), so that designs far from the target still differ in fitness without longer depletion calculations.  Up to two steps past the window it keeps toybwr 2.1.0's arithmetic; beyond that it uses the steeper of the last step's slope and the linear-reactivity slope, with no upper limit.  toybwr 2.1.0 stopped at two steps past the window (the "old cap", 880.43 EFPD with 7 steps).

The tool uses the cycle length that `toybwr` gives, unchanged, in every figure of merit; it adds no limit and no correction.  The reference patterns are themselves extrapolated: 717.42 EFPD on the 240-bundle core, 1081.68 EFPD on the 560 and 1146.28 EFPD on the 764.

### 9.2 The Flag

Every design in a run file carries `efpd_extrapolated`, true when the toy model extrapolated its cycle length past the depletion window.  The flag is toybwr's own per-design flag `L_extrapolated` on toybwr 2.2.0 and later.  A toybwr before 2.2.0 gives no such flag; the tool then sets it by toybwr's own condition for extrapolating, true when the hot all-rods-out k-eff at the last depletion state is at or above the critical target, which is where toybwr 2.0.0 and 2.1.0 extrapolate too.  So every toybwr version gives the flag, and it means the same on each.  The flag is never null in a new run file.  How far a cycle length was extrapolated is the recorded EFPD minus `window_efpd`.

The summary counts the flagged reported designs and marks each seed; `compare` counts them per configuration and marks each seed `[x]`.

### 9.3 How Good the Estimate Is, and What It Does to the Fitness

An extrapolated cycle length is an estimate from the linear-reactivity assumption, not a depletion result.  The toybwr team measured it against lengths resolved by depleting further, and answered at 08:18Z on 2026-12-09 which designs their figures cover (F-0105).  The spec states the result in these words (spec Section 8.5.1):

> **How good the estimate is, and what it does to the fitness.**  [F-0056] The toybwr team measured the extrapolated cycle lengths against lengths resolved by depleting further (final figures, 2026-12-09).  On each core, the designs they measured are the shipped reference and regression loadings plus 300 loadings from random keys; no design found by a GA is among them.  Two of their sets matter here, and both stand:
> - **The default problem.**  The estimate is too long, and more so the further it reaches.  Pooled over the three cores, the median overestimate is 14 EFPD up to one depletion step past the window, 92 EFPD at one to two steps, 187 EFPD at two to three, 300 EFPD at three to four and 370 EFPD at four to six steps (one step is 97.83 EFPD on the default problem).  The ranking of these designs by cycle length holds well: over the extrapolated designs, the rank correlation (Spearman) between extrapolated and resolved cycle lengths is 0.970 on the 560 core and 0.962 on the 764 core.
> - **A selection of A and B** (`["A", "B"]`, a 7-step window).  Pooled over the three cores, the median overestimate is 7, 52, 127, 189 and 291 EFPD in the same five step bins, and 406 EFPD beyond six steps.  The ranking is much weaker on the larger cores: the rank correlation is 0.692 on the 560 core and 0.526 on the 764 core (0.969 on the 240 core).
>
> The toybwr team's view is that designs a GA finds on the 560 and 764 cores, far past the window, probably behave like the A and B set, because their gadolinia is still burning at the last depletion state.  There, the amount past the window is better read as a measure of how reactive a design still is than as a predicted cycle length.
>
> The tool's fitness rewards the cycle length through `eoc` (cycle length / target, Section 8.5.2) with no upper limit, so an extrapolated cycle length raises a design's score, and an overestimate raises it more than the design deserves.  On the 240 core, among the stored preset runs only `specpga`'s reach more than two steps past the window, where toybwr 2.2.0 differs from 2.1.0 (prototype M3.4).  On the 560 and 764 cores, whose reference patterns are already past the window, many designs will be extrapolated, and some may rank higher partly because of an overestimate.  The tool changes nothing here: it flags and counts every extrapolated cycle length (Section 8.2), and the report states these figures.  A limit on the `eoc` reward would be a new decision.

The quote's Sections 8.2 and 8.5.2 are the spec's; in this guide the flag and its counts are in Sections 8.2 to 8.4 and 9.2.  `cost_per_efpd` (off by default; the appeal with `ss`) falls as the cycle length grows, and no figure uses the toy model's shortfall.  The user should read the extrapolated count beside every result on the 560 and 764 cores, and read the amount past the window (the EFPD minus `window_efpd`) there as how reactive a design still is.

## 10. Heuristics and the Batch-Map Repair

### 10.1 Switching a Heuristic Off (UC-006)

1. Run the variant with the switch off, for example:
   ```bash
   python3 -m gatool run --variant ref --set heuristics.twice_burned_periphery=false --out runs/ref-noperiph
   ```
2. Check the warning: W3 names `heuristics.twice_burned_periphery`.
3. Check `valid` in the run files: every design must have valid loadings in every equilibrium cycle (`invalid_reasons` empty).

### 10.2 The Batch-Map Repair Rule 3 (Periphery Off)

The reference genome repairs its batch map once, against the map's own counts, by these rules in order, until no rule applies (nf, n1 and n2 are the map's fresh, once- and twice-burned counts):
1. if n2 > n1: the last Region 3 twice-burned location in scan order becomes once-burned (or, if Region 3 has none, the last Region 3 fresh location becomes once-burned);
2. else if n1 > nf: the last Region 3 once-burned location becomes fresh;
3. else if n1 is larger than the cycle-1 once-burned supply: the last Region 3 once-burned location becomes fresh; else if n2 is larger than the cycle-1 twice-burned supply: the last Region 3 twice-burned location becomes once-burned.

Rules 1 and 2 are the reference GA's.  Rule 3 is new in the tool (spec Section 5.3).  With the periphery on, the fixed Region 2 keeps n1 and n2 within the supply, so rule 3 never fires.  With the periphery off, a random map can ask for more burned bundles than cycle 1 has, and cycle 1 could not be loaded; rule 3 moves the excess to the next younger batch, in the same scan order, so the map stays as close as possible to the genome.  Without the periphery, the rule of at least 12 once-burned bundles no longer holds, and the map still has once ≤ fresh and twice ≤ once.

**Worked example (240-bundle core, checkerboard on, periphery off).**  The quarter core has 60 locations: 8 in Region 0, 8 in Region 1, none in Region 2 and 44 in Region 3.  The cycle-1 supply is 24 once-burned and 24 twice-burned bundles.
1. A random reference genome gives the map (nf, n1, n2) = (25, 25, 10).
2. Rule 1 does not apply (10 ≤ 25), and neither does rule 2 (25 ≤ 25).
3. Rule 3 applies: n1 = 25 is larger than the once-burned supply of 24.  The last Region 3 once-burned location in scan order (location 58) becomes fresh, which gives (26, 24, 10).
4. No rule applies, so the repaired map is (26, 24, 10), and cycle 1 can be loaded.

A map that starts further off uses rule 2 first.  For example, (16, 34, 10) passes through rule 2 nine times, (17, 33, 10) to (25, 25, 10), and then through rule 3 once, to (26, 24, 10).  In 2000 random reference-genome maps on the 240-bundle core with the periphery off, rule 3 fired in 106 (5.3%); in the quick-dev check, these maps needed up to 30 once-burned bundles against the 24 in stock.

## 11. Running, Resuming and Long Runs

### 11.1 Resuming a Run (UC-001)

Long runs may stop part-way, for example when a cloud session ends.  The user resumes a run by repeating the same command into the same output folder.

1. Repeat the command exactly, with the same configuration and the same `--out` folder.  The seed list may grow (Section 11.2).
2. Read the printed lines.  Each complete seed is skipped with one line:
   ```text
   seed 0: complete in runs/cpssspe-560; skipped
   ```
   Seeds that were partial or absent run.  A partial seed is run again from scratch, with no printed line of its own.
3. Read the summary.  It covers every complete seed in the folder, with the wall time of this command and the total compute time.

Before any seed starts, the tool gives every seed whose files are in the folder one of five **seed states** ("this run" means this configuration's hash and this run's model identifier):

| State | Files | What the tool does |
|---|---|---|
| complete | `run_seed<k>.json` belongs to this run, and `run_seed<k>.txt` is there | Skips it, with one printed line; removes a leftover temporary or error file of it |
| foreign | `run_seed<k>.json` carries another configuration hash or another model identifier | Stops with E9 before any seed starts; changes nothing in the folder |
| unreadable | `run_seed<k>.json` is there but cannot be read | Stops with E9 before any seed starts; changes nothing |
| partial | no `run_seed<k>.json` but another file of the seed (its text file, a `.tmp` file or an error file); or this run's `run_seed<k>.json` without its text file | Removes the seed's files and runs it from scratch |
| absent | no file of the seed | Runs it, if the command asks for it |

E9 checks every `run_seed<k>.json` in the folder, not only the seeds of this command.  A partial seed's result is the same as in an unbroken run, because each seed depends only on its own number.  A resumed run's files equal an unbroken run's, except the run-time fields (`time_s` and the summary's times) and the git commit if the code was committed between the two commands.

**A resume after a code change** (decision #9) is neither refused nor warned about.  Each run file records the `gatool` version and the git commit that made it, so a folder that mixes code versions can be found from its files.  For a block of long runs whose results are reported together, the user keeps the code unchanged between commands and checks afterwards that every run file carries the same `git_commit`.

### 11.2 Adding Seeds

Seeds may be added to a folder with the same configuration, because the configuration hash leaves out `run.seeds`, `run.workers` and `run.out`.  For example, `--seeds 10-19` into a folder that holds seeds 0 to 9 runs the ten new seeds, and the summary then covers all 20.

### 11.3 Failed Seeds

An error inside one seed's process is written to `run_seed<k>.error.txt` with its traceback.  The other seeds go on, the summary covers the complete seeds, and the command ends with exit code 1, printing:
```text
error: seeds [3] failed; the summary covers the complete seeds only; run the same command again to rerun them
```
A failed seed is partial, so the next run of the same command runs it again.  If every seed fails and the folder holds no complete seed, no summary is written.

### 11.4 Long Runs in the Cloud

The cloud session stops background work after 2 hours.  The developers run long blocks in chunks that end well within that limit:
1. Give each configuration its own output folder.
2. Launch one chunk detached, with a time budget under 2 hours, and poll its log with foreground commands of under 10 minutes.
3. When a chunk ends (its budget spent, or the session stopped it), launch the same command again: complete seeds are skipped and interrupted seeds rerun from scratch.
4. Do not change or commit the code between chunks of one block, and check afterwards that every run file of the block carries the same `git_commit`.

On the 560- and 764-bundle cores a seed takes several times longer than on the 240.  Spec Table 20 estimates the time per seed; the M4.5 long runs measured it, from each run file's `time_s`, with 4 seeds running at once on 4 cores:

| Spec Table 20 row (configurations) | 560: spec Table 20 estimate | 560: measured mean (range) | 764: spec Table 20 estimate | 764: measured mean (range) |
|---|---|---|---|---|
| Reference GA, AFGA, SSGA (`ref`, `af`, `ss`) | about 5 min | 9.14 min (7.03–10.26) | about 7 to 8 min | 16.78 min (13.34–18.70) |
| CPGA (`cp`) | about 6 min | 10.16 min (10.06–10.31) | about 9 to 10 min | 18.12 min (17.81–18.55) |
| SPECPGA (`cp+spe`) | about 8 min | 11.79 min (11.29–12.17) | about 12 to 13 min | 20.16 min (19.38–20.72) |

Over all 12 combinations the measured mean is 7.55 to 11.79 minutes per seed on the 560 core and 13.90 to 21.65 minutes on the 764 core.  Per spec Table 20 row, the measured mean per-seed time is 1.5 to 2.2 times the midpoint of the row's estimate (CALC-run_matrix v5, Section 7.3).  The user should plan long runs on the measured times.  Because the unit of work is one seed, an interruption costs at most the seeds in progress.

The developers' driver for the M4.5 long runs, `benchmarks/gatool_matrix.py`, follows these rules for a whole block of runs: `python3 benchmarks/gatool_matrix.py --block {240,240-demo,560,764} --budget-min 95 --workers 4` runs the missing seeds of a block in waves of 4 seeds, starts a wave only while it fits in the budget, writes each configuration into `results/gatool/<block>/<name>/` under its checkout, and ends with exit code 0 (the block is complete), 3 (seeds still missing: launch the same command again) or 2 (a configuration error).  The programmer's manual (Section 3.11) describes it.  The driver estimates the first wave of a chunk from spec Table 20's slowest time per seed, as built at 73bf5bc: 8 minutes on the 560 core and 13 on the 764, below the measured times above.  After one wave it uses the measured mean instead, so every M4.5 chunk that ended on its own still ended within 91 minutes.  For any later block, the technical specification (Section 7.3) gives the measured slowest seed as the first-wave estimate: 12.2 minutes on the 560 core and 22.7 on the 764.

Because the driver runs each configuration's seeds of a wave as its own call, a run file it writes carries that call's seed list and, when the call has fewer than 5 seeds (always so at `--workers 4`), warning W4; the configuration's seed count is the number of complete run files in its folder.

**Do not run two commands into one folder at the same time.**  The tool has no lock, and two runs into one folder at once could remove each other's files.

## 12. Verification Status of the Presets

The developers verify the five presets against the stored 240-core results by a statistical match (spec Section 9.1): Welch |t| < 2.1 on F_ref, EFPD, cost, PBPR and SDM of the reported designs, with a failing figure rerun with 10 more seeds (which join the first 10), and the mean best F_ref at generations 10, 25, 50 and 75 within two standard errors of the stored mean.

- **`reference`, `cpga`, `afga` and `ssga`.**  These four never reach toybwr 2.1.0's old cap, so toybwr 2.2.0 changes none of their evaluations.  At the freeze the developers checked that seed 0 of each gives bit-identical run files on toybwr 2.0.0 and on the frozen version (apart from the identifier, the fuel record of the data file and the run times), and then ran the statistical match.  `cpga` runs on its old gene.  **Result: all four pass**, with every Welch t 0.00 and every generation mean equal to the stored one, because each seed equals its stored run; no rerun was needed.
- **`specpga`** (decision #16).  Every stored `specpga` run reaches the old cap, so toybwr 2.2.0 changes its runs.  It is verified by the statistical match alone, on the frozen toybwr version, as a pass or a fail: seeds 0 to 9 against the 10 stored runs, with the number of reported designs whose cycle length is extrapolated.  There is no exact check at the freeze.  A failure would have been reported as the effect of toybwr's change, not as a fault of the tool, and would have left `specpga` on the frozen version with W1.  **Result: `specpga` passes.**  The Welch t of the five figures lies between −0.90 and +0.85, and the mean best F_ref at generations 10, 25, 50 and 75 lies between +0.10 and −1.43 standard errors of the stored mean, with no rerun.  The cycle length of 9 of the 10 reported designs is extrapolated.  Therefore, `cp+spe` joins the frozen identifier, and `specpga` on the frozen version has stored results.

The developers ran the statistical match again as test 16 on the freeze commit, with the same result.  The freeze record (build note M4.4, `build/notes/M4.4-freeze.md`, with its addendum) gives:

| Item | Value |
|---|---|
| Frozen gatool commit | 88d908d (`88d908d1f53c41f0323dc8028d7ab900e3aa4850`) |
| M4.5 commit (the long runs) | 73bf5bc (`73bf5bc96c2fc9827e382d15fbe3c0326798d35d`): the hall-of-fame record, the `list` status text and the option help change; no number changes against 88d908d |
| Frozen toybwr | toybwr 2.2.0, commit 576c314, the repository's own `toybwr/` (unchanged at 88d908d and 73bf5bc) |
| Model identifiers (default problems) | 240: `bwr-toy-2.2.0+data.ad4809074f80`; 560: `bwr-toy-2.2.0+data.dcbc85aa4eff`; 764: `bwr-toy-2.2.0+data.8493e4f321f0` |
| `VERIFIED_240_IDS` | `bwr-toy-2.0.0+data.4b40e548443b`: `ref`, `cp`, `af`, `ss`, `cp+spe`; `bwr-toy-2.2.0+data.ad4809074f80`: `ref`, `cp`, `af`, `ss`, `cp+spe` (`cp+spe` by `specpga`'s pass, decision #16) |
| Statistical match on the frozen toybwr (spec Section 9.1) | `reference`, `cpga`, `afga`, `ssga`: pass; `specpga`: pass (9 of 10 reported designs extrapolated) |

The long runs of M4.5 do not meet spec Section 9.2 on the 560 and 764 cores for any combination, a result that Pete decided to record as it is (decision #20); the verification and performance report (`docs/general/report.md`) gives the figures.

Every run file records `git_commit` and `model_version`, so a user can check that a result was made on the frozen setup: a run file of the M4.5 matrix carries 73bf5bc (without `-dirty`) and its core's identifier above.

## 13. Errors and Warnings

The tool validates the whole configuration before any seed starts, lists every error and warning at once, and stops with exit code 2 on any error.  Nothing in the output folder is changed by a refused run.  Each warning is printed once and stored in every run file.

### 13.1 Errors

| Code | Condition | What to do |
|---|---|---|
| E1 | `spe` without `cp` | Add `cp`, or drop `spe`.  SPE on the reference genome is future work |
| E2 | `ref.relax = true` with `cp` | Remove `ref.relax`; the CP genome's cycle 1 is the reference pattern |
| E3 | `cp.mutation = "gaussian"` with `spe` | Use the never-silent mutation with SPE |
| E4 | The SPE schedule is not usable: not one debut per later stage; debuts not increasing or outside 1 to `ga.n_gen`; a stage that adds no group; a first stage that opens neither `move` nor `fresh`; a last stage that does not open every group; or a first stage that opens only `fresh` when the problem has one pickable fresh type | Correct `spe.stages` and `spe.debuts`; the message names the rule broken |
| E5 | `cp.freeze_dmax` set with `spe` | Remove it; with SPE the stage schedule decides when D_max is free |
| E6 | An unknown section or parameter; a parameter of a concept the variant does not use (for example `ss.p_elite` without `ss`, or a figure in the appeal without `ss`); a key of the other form in `[fom.<name>]`; `states` on a figure other than `pbpr`; an unknown `[fuel.<type>]` key; revision 2's names `u235_wt`, `n_gd`; a `[fuel.<type>]` row for a type not in the data file | Remove or rename the parameter; the message gives the new name for revision 2's names and the defined types for an unknown type |
| E7 | A value of the wrong type or out of range (Section 6); `ga.n_elite` ≥ `ga.pop_size`; `ss.top_k_*` > `ga.pop_size`; `ss.k_mate` or `ss.rest_k` ≥ `ga.pop_size`; the elites plus the appeal elite more than `ga.pop_size` − 1; an unknown preset or variant name; `run.seeds` not a non-empty list of integers ≥ 0 | Correct the value; the message gives the allowed range |
| E8 | A data file that `toybwr` cannot load (the message gives `toybwr`'s own text), a default model with no reference pattern, or a reference pattern with no 4 x 4 central fresh/once-burned checkerboard while `heuristics.checkerboard` is on | Check `run.data`; turn the checkerboard off for a data file without one |
| E9 | The output folder holds a foreign seed (another configuration hash or another model identifier) or an unreadable `run_seed<k>.json` | Use another `--out` folder, or move the named files away.  The tool changes nothing in the folder |
| E10 | `ss` with no figure in the appeal | Give at least one figure the role `appeal` or `both` |
| E11 | The asymmetric form on a figure with no limit (`k`, `eoc`, `cost`, `cost_per_efpd`) | Use the linear form there |
| E12 | (a) With `cp`, a value the gene in use needs is missing: with the loading gene, a fuel type of the data file without both loadings; with the old gene, a fresh type without `enrichment_wt_pct` or `n_gd_rods`.  (b) A `[fuel.<type>]` descriptor differs from the data file's value.  (d) With `spe`, `spe.frozen_design` is not a fuel type of the data file.  (e) A descriptor or loading that is not a finite number or null, or a negative loading | (a) Use a toybwr 2.2.0 data file, or give the values in `[fuel.<type>]`; (b) remove or correct the table value (a differing loading is W7, not an error); (d) name a type of the data file; (e) correct the value |
| E13 | `fuel.fresh_types` names a type that is not in the data file, names a type twice, or is neither `"all"` nor a list of names | Correct the list; the message lists every type the data file defines |
| E14 | `fuel.fresh_types` is an empty list | Name at least one type, or remove the setting |
| E15 | With `spe`, `spe.frozen_design` is in the data file but is not a fresh type of the problem | Name a selected type, or leave the default |
| E16 | `fuel.fresh_types` is set, but the installed `toybwr` has no fresh-type selection (before 2.1.0) | Use toybwr 2.1.0 or later |
| E17 | `cp.fresh_gene = "enrichment_gd"` (the old gene) with `fuel.fresh_types` set (for example `--preset cpga --fresh-types ...`) | Use the loading gene (`--variant cp`), or remove the selection |

Letter (c) of E12 is no longer used: fresh types that the gene cannot tell apart now warn (W6).

### 13.2 Warnings

| Code | Condition | What it means |
|---|---|---|
| W1 | The run has no stored results: another combination, core or identifier, a selection, or `cp` on the loading gene | Its results are new; they cannot be checked against the stored runs |
| W2 | A figure has the role `both` | It is counted twice, in the fitness and in the appeal |
| W3 | Any parameter differs from its preset (or variant) default, including `fom.pbpr.states = "worst"`, any heuristic off and a fresh-type selection (the default `spe.frozen_design` does not count) | The results are not comparable with the verified baseline without a rerun of it; `compare` marks the configuration `*` |
| W4 | Fewer than 5 seeds | The seed scatter of F_ref is as large as most differences between GAs |
| W5 | `af` named but every figure linear, or a figure asymmetric but `af` not named | The run is named by the table |
| W6 | With `cp`, two or more fresh types of the problem have the same two gene values | The named types can never be picked; the run goes on (Section 7.8) |
| W7 | A `[fuel.<type>]` loading differs from the data file's | The table's value is used (Section 7.5) |

### 13.3 Other Messages

| Message | Cause | What to do |
|---|---|---|
| `error: configuration file F cannot be read: ...` | The TOML file cannot be opened | Check the path |
| `error: configuration file F is not valid TOML: ... (at line L, column C)` | A TOML syntax error | Correct the file at that line and column |
| `error: --seeds '...': give integers >= 0 and ranges, for example 0-4,7` | A bad `--seeds` value | Correct the option |
| `error: refusing to compare runs with different toy model identifiers: ...` | `compare` was given more than one identifier | Compare only runs of one core, one selection and one toybwr version |
| `error: ... the per-type counts ... sum to ..., not to n_fresh = ...` | A stored row whose capitalized `n_` keys are not exactly the fresh counts | Check the stored file |
| `error: D holds neither summary.json (gatool) nor multiseed_summary.json (stored run)`, `... is not a folder`, `... is not valid JSON`, `... is not a gatool or stored run file this version can read (missing or bad field ...)` | A `compare` argument that is not a run folder, or a damaged run file | Check the folder and the named file |
| `no complete seed in D: no summary written` | Every seed of the folder failed | Read the error files and rerun |
| `note: matplotlib is not installed; fitness_vs_generation.png not written` | matplotlib is missing | Install it, or use the table |

## 14. Use Cases

### 14.1 UC-001: Run a Preset

1. Run the preset with 10 seeds and a worker count that fits the machine:
   ```bash
   python3 -m gatool run --preset specpga --workers 4 --out runs/specpga-240
   ```
   On toybwr 2.2.0 the preset has stored results under the frozen identifier (Sections 3.5 and 12), so the tool prints no W1; it prints the summary.
2. If the run stops, repeat the same command (Section 11.1).

Common mistakes: forgetting `--workers` runs the 10 seeds one after another (about 20 minutes for `specpga` instead of about 5 on four workers); an output folder that already holds other results is refused (E9), with the names of the foreign files.

### 14.2 UC-002: Run a Combination on a Larger Core

1. Run it:
   ```bash
   python3 -m gatool run --variant cp+ss+spe --core 764 --workers 4 --out runs/cpssspe-764
   ```
   The tool warns W1, runs and writes the results.  Expect the extrapolated count to be large on this core (Section 9.3).

Common mistake: `--variant ss+spe` is refused (E1).

### 14.3 UC-003: Change Parameters and Figures of Merit

1. Put the changes in a TOML file or in `--set` options, for example move SDM to the appeal and make PBPR asymmetric:
   ```bash
   python3 -m gatool check --variant cp+ss --set fom.sdm.role=appeal --set fom.pbpr.form=asym
   ```
2. Read the warnings: W3 names every changed parameter, and W5 says that the run is named `cp+af+ss` by the table.
3. Run with the same options and an `--out` folder.

Common mistakes: a parameter of a concept that is off (`--variant cp --set ss.p_elite=0.4`) is E6; the asymmetric form on `cost` is E11.

### 14.4 UC-004: Choose the Available Fuel Types

1. Check the selection with the loading gene:
   ```bash
   python3 -m gatool check --variant cp --fresh-types E45G4,E46G4,E47G4,E48G4,E49G4
   ```
2. Run it with an `--out` folder.  The run files and the summary give one count per selected type.

Common mistakes: a type name not in the library is E13 (the message lists the library); `--preset cpga` with a selection is E17; `spe.frozen_design = "A"` with a selection without A is E15 (leave the default, which is the first pickable selected type).

### 14.5 UC-005: Compare Runs

1. List the folders, the baseline first:
   ```bash
   python3 -m gatool compare REF=runs/ref-240 CP=runs/cp-240 SS=runs/ss-240 --out runs/compare-240
   ```
2. Read the table, the Welch t against the baseline, the extrapolated counts and the figure.

Common mistake: folders from different identifiers (another core, another selection, another toybwr version) are refused.

### 14.6 UC-006: Switch Off a Heuristic

See Section 10.1.

## 15. Limitations

1. SPE runs only on the CP genome (E1).
2. Stored results exist only on the 240-bundle core, for the five presets, made on toybwr 2.0.0; they also count under the frozen toybwr 2.2.0 identifier (Section 12).  The larger cores, the selections, the seven new combinations and `cp` on the loading gene have no stored results; the 560 and 764 cores are checked by spec Section 9.2, which the long runs of M4.5 do not meet for any combination; Pete decided to record this result as it is (decision #20), and the verification and performance report (`docs/general/report.md`) gives the figures.
3. `compare` refuses mixed identifiers.  Therefore, runs on toybwr 2.2.0 cannot be put in one table with the stored 2.0.0 results; the developers' preset match does that comparison in a notebook.
4. An extrapolated cycle length is an estimate that tends to be too long, and the fitness rewards it with no limit (Section 9.3).
5. A selection is a different problem from the default one, with its own identifier and window; it cannot be compared with the default problem.
6. The old gene runs only without a selection (E17).
7. The resume has no lock: two commands into one folder at once can remove each other's files.
8. A resume after a code change is allowed without a warning; a mixed folder is found only from the run files' `git_commit`.
9. The atomic file writes rely on `os.replace`, which is atomic on a local POSIX file system and was not tested on network file systems.
10. With `spe.debut_parent = "both"` and an odd number of newcomers, the fitness elite builds one more newcomer than the appeal elite.
11. The reported design's figures come from the design evaluated alone and can differ from the GA's batch value by up to about 1e-5 in F.
12. `ga.n_elite` > 1, `spe.debut_parent = "both"`, `spe.debut_mode = "random"` and `cp.mutation = "gaussian"` have short-run tests only; they are not part of the long runs of spec Section 10.3.
13. With one worker and numpy imported before `gatool`, a run may use several BLAS threads; the numbers do not change.
14. The command-line help describes every option of `check` and `run`, but the top-level help describes only the `list` command, and `compare`'s folder argument has no description; Sections 5.4 and 5.5 describe them.

## Appendix: Glossary

The glossary of the GA Improvement project, `docs/glossary.md`, defines the terms of this guide and ships with it as an appendix.
