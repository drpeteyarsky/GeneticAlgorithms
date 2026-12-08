# Specification: A Configurable Genetic Algorithm Tool for the Toy BWR Model (gatool)

Status: draft for Pete's review (2026-12-08).  After approval, the tool goes through quick-dev (prototype and independent check) and then the dev-team lean/fast track (hardening, tests and documentation).

## 1. Summary

The purpose of the current work is to specify one tool, called `gatool`, that configures and runs every genetic algorithm (GA) variant the developers have built for the toy boiling water reactor (BWR) core, and that combines the variants where their ideas are compatible.  The five variants are the reference GA after Mueterthies et al., the correlated phenotype GA (CPGA), the asymmetric fitness GA (AFGA), the sexual-selection GA (SSGA) and the slicing with punctuated equilibrium CPGA (SPECPGA).  Today each variant has its own module and its own run script in `ssga/` and `benchmarks/`, and two of the variants (the SSGA and the SPECPGA) copy the generation loop of the variant they build on.  Therefore, a combination such as CP + SS + SPE, which Pete asked for, cannot be run without writing a sixth module.

The tool treats each variant as a choice along one of four independent axes: the genome (reference or CP), the fitness (reference or AF), the mating (roulette or SS) and the schedule (single stage or SPE).  A run is one choice on each axis, so the five existing variants are five of the 16 possible combinations.  Twelve combinations are valid; the four that put the SPE schedule on the reference genome are rejected, because the SPE slice is defined only on the CPGA's gene groups.  Every parameter has a default equal to the value the existing variant uses, so that the tool's five presets reproduce the stored results, and every run records the full resolved configuration, the toy model identifier and whether that combination has been verified.

The tool uses the toy model package `toybwr` and does not change it.  It also leaves the existing GA modules and their stored results in place: the tool imports the genomes, decoders, operators and evaluators from `ssga/`, and replaces only the generation loop.

## 2. Scope

### 2.1 In Scope

1. A Python package `gatool` with a command line (`python -m gatool`) and a Python interface (`gatool.run(config)`).
2. One generation loop that takes four plug-in components (genome, fitness, mating, schedule) and the shared settings (population, generations, crossover and mutation probabilities, elitism, hall of fame, equilibrium cycles).
3. A configuration file (TOML) with every parameter and its default, plus command-line overrides.
4. Validation before any run: incompatible combinations and out-of-range or misplaced parameters are rejected with all errors listed at once.
5. Run outputs with full provenance, a multi-seed summary, and a comparison command that refuses to mix toy model identifiers.
6. Verification: the five presets reproduce the stored results of the existing modules, seed for seed.
7. Documentation: a user guide, a programmer's manual with source-listing appendices, and a verification and performance report that compiles the project's results to date and adds results for the new combinations (Section 9).

### 2.2 Out of Scope

1. Changes to the toy model (`toybwr`), its data files or its released identifier.
2. Changes to the behavior of the existing modules `ssga/reference_ga.py`, `ssga/cpga.py`, `ssga/afga.py`, `ssga/ssga_bwr.py` and `ssga/specpga.py`.  One additive change is allowed: the CPGA evaluator gains an optional fitness argument, as the reference GA evaluator already has, with a default that leaves its results unchanged (Section 5.2).
3. The 560- and 764-bundle cores.  The reference GA's regions (the 4 x 4 central checkerboard and the twice-burned periphery) were built and checked only on the 240-bundle core, so the tool rejects the larger cores in this version (Section 6.2, error E8).
4. New GA ideas.  The one new option in this specification, the worst-state thermal-limit penalty (Section 5.2), is a fitness setting that answers an open question from the AFGA and SPECPGA work, and it is off by default.

## 3. The Four Axes

Table 1 lists the axes and what each choice changes.  Each existing variant changes exactly one axis relative to the reference GA, except the SPECPGA, which changes two (genome and schedule).

**Table 1.** Axes and choices.

| Axis | Choice | Token | What it sets | Source |
|---|---|---|---|---|
| Genome | Reference | (none) | Four-part loading-pattern genome (Region 3 batch genes, fresh-type genes, once- and twice-burned permutations), fixed batch map, region crossover with two-point crossover on the fresh types, one of six mutation moves, cycle 1 from the data-file inventory | `ssga/reference_ga.py` |
| Genome | Correlated phenotype | `cp` | One gene (Δr, Δθ, U, Gd) per quarter-core location plus D_max, snap and write-back decoder with the Region 2 periphery, blend crossover, never-silent mutation, cycle 1 from the reference pattern | `ssga/cpga.py`, spec revision 3 |
| Fitness | Reference | (none) | F = −100 f_k − 160 f_pbpr − 160 f_sdm + 1 f_eoc − 0.2 f_cost + F0 on the last equilibrium cycle | `ssga/reference_ga.py` |
| Fitness | Asymmetric | `af` | Peak bundle power ratio (PBPR) and shutdown margin (SDM) terms through the log of the margin to the limit: penalty weight 160, reward weights 1 (PBPR) and 0.2 (SDM) | `ssga/afga.py` |
| Mating | Roulette | (none) | Fitness-proportional selection of both parents, one elite | `ssga/reference_ga.py` |
| Mating | Sexual selection | `ss` | The cost term moves out of the fitness into the appeal (default: fresh-fuel cost per unit of cycle energy); the fitness elite fathers 20% of pairs with the most appealing of 3 roulette candidates; the most appealing of the 10 fittest is kept as a second elite and is the reported design | `ssga/ssga_bwr.py` |
| Schedule | Single stage | (none) | Every gene open in every generation | all modules |
| Schedule | Slicing with punctuated equilibrium | `spe` | Slice on (Δr, Δθ) with U, Gd frozen at design A and D_max at 2 pitches; debut at generation 25, where the elite is kept and every other individual is the elite with every gene mutated, never silently | `ssga/specpga.py` |

A variant is named by its tokens joined with "+", in the order `cp`, `af`, `ss`, `spe`; the empty set is `ref`.  For example, Pete's combination is `cp+ss+spe`, the SPECPGA is `cp+spe` and the AFGA is `af`.  The tool also accepts the five existing names as presets: `reference`, `cpga`, `afga`, `ssga` and `specpga`.

## 4. Compatibility of the Combinations

### 4.1 Which Combinations Work

The four axes are independent except for one rule: the SPE schedule needs gene groups that can be frozen and restored, and only the CP genome defines them (move, fresh and D_max groups).  Therefore, the developers propose to reject every combination that has `spe` without `cp`.  The reference genome could, in principle, be sliced (for example, slice on the two shuffle permutations with the batch map and fresh types frozen), but the frozen values would need new defaults, and the batch map is repaired from the genome itself, so a frozen batch gene does not fix the loading.  That design has not been specified, and the tool does not guess it.

Table 2 lists the 16 combinations.  "Verified" means the combination has stored results on toy model 2.0.0 that the tool must reproduce; "new" means the combination is valid but has never been run, so its first results become part of the verification and performance report (Section 9.3).

**Table 2.** The 16 combinations.

| # | Variant | Status | Note |
|---|---|---|---|
| 1 | `ref` (reference GA) | Verified, 10 seeds | |
| 2 | `cp` (CPGA) | Verified, 10 seeds | |
| 3 | `af` (AFGA) | Verified, 5 seeds | |
| 4 | `ss` (SSGA) | Verified, 10 seeds | |
| 5 | `cp+spe` (SPECPGA) | Verified, 10 seeds | |
| 6 | `cp+af` | New | Needs the CPGA evaluator to accept a fitness function (Section 5.2) |
| 7 | `cp+ss` | New | |
| 8 | `af+ss` | New | The cost term leaves the AF fitness, as it leaves the reference fitness |
| 9 | `cp+af+ss` | New | |
| 10 | `cp+af+spe` | New | |
| 11 | `cp+ss+spe` | New | Pete's example; debut rule with two elites (Section 4.2) |
| 12 | `cp+af+ss+spe` | New | |
| 13 | `spe` | Rejected (E1) | SPE needs the CP genome |
| 14 | `af+spe` | Rejected (E1) | |
| 15 | `ss+spe` | Rejected (E1) | |
| 16 | `af+ss+spe` | Rejected (E1) | |

### 4.2 How the Concepts Interact When Combined

The combinations need four interaction rules that no single existing variant defines.  The developers propose the following, and Section 11 lists the ones that need Pete's decision.

1. **SS with AF (fitness composition).**  SS removes the cost term from whichever fitness is chosen and moves the cost into the appeal.  With `af+ss`, the selection fitness is F_AF + 0.2 f_cost (i.e., the AF fitness without the cost term), in the same way that the SSGA's F_ss is F + 0.2 f_cost.  Therefore, a term is never counted in both the fitness and the appeal unless the user sets the cost weight back on, which the tool allows with a warning (W2).
2. **SS with CP (operators).**  SS chooses parents; it does not care how they are crossed or mutated.  With `cp+ss`, the SS mate choice picks the parent indices, and the CP blend crossover and never-silent mutation make the children.  Nothing else changes.
3. **SS with SPE (the debut).**  At the debut, the SPECPGA keeps one elite and builds every other individual from it.  With SS, there are two elites: the fitness elite and the appeal elite (the most appealing of the 10 fittest).  The developers propose to keep both unchanged at the debut and to build the newcomers from the fitness elite only, so that the debut keeps Pete's rule for the SPECPGA and the SS rule that the appeal elite is never lost.  An option (`spe.debut_parent = "both"`) builds half the newcomers from each elite instead.  During the slice, the SS mate choice works as it does in the SSGA; only the open genes change.
4. **SS with SPE and CP (the reported design).**  The SSGA reports the most appealing of the 10 fittest designs of the final generation, while the other GAs report the best design of the hall of fame.  The tool always keeps the hall of fame by selection fitness and, with SS, reports the SS final design as the "reported design" and the hall-of-fame best as the "fittest design".  Both are written to every run file.

Two further rules hold for every combination:

5. **One common scale.**  Every evaluated design carries F_ref, the reference GA fitness with the default weights and the cost term, whatever fitness the GA selected on.  Every comparison table ranks on F_ref and lists the selection fitness beside it, as the AFGA and SSGA comparisons do today.
6. **Thermal limit shown, never hidden.**  Every summary reports how many reported designs exceed the PBPR limit of 1.0 in any state up to the target, the largest PBPR, and the mean F_ref of the designs within the limit.  This is because 7 of the 10 SPECPGA designs exceed the limit while scoring highest on F_ref (Section 9.2).

## 5. Parameters and Defaults

Every parameter has a default equal to the value in the existing module, so a configuration file needs to list only what it changes.  A parameter belongs to one section, and a section other than `[run]`, `[ga]` and `[fitness]` is allowed only when its concept is switched on (error E6).  Parameters marked "fixed" are listed for completeness but are not configurable in this version, because changing them would change the meaning of the genome or the decoder.

### 5.1 Run and GA Settings (Every Variant)

**Table 3.** `[run]` and `[ga]`.

| Parameter | Default | Range | Meaning |
|---|---|---|---|
| `run.variant` | `ref` | Table 2 rows 1–12, or a preset name | Combination of concepts |
| `run.seeds` | `[0]` | non-negative integers | One independent run per seed |
| `run.workers` | 1 | ≥ 1 | Seeds run in parallel processes; results do not depend on the worker count |
| `run.out` | `runs/<variant>-<date>` | path | Output folder |
| `run.core` | 240 | 240 only (E8) | Core size |
| `run.data` | toybwr's released 240-core data file | path | Toy model data file; the model identifier is recorded |
| `ga.pop_size` | 75 | ≥ 4 | Designs per generation |
| `ga.n_gen` | 75 | ≥ 1 | Generations after generation 0 (the slice is included with SPE) |
| `ga.p_cross` | 0.8 | [0, 1] | Probability that a pair is crossed (else copied) |
| `ga.p_mut` | 0.2 | [0, 1] | Probability that a child is mutated |
| `ga.n_elite` | 1 | 1 ≤ n_elite < pop_size | Fittest designs copied unchanged (SS adds its appeal elite on top) |
| `ga.n_hof` | 5 | ≥ 1 | Hall-of-fame size |
| `ga.n_cycles` | 8 | ≥ 2 | Equilibrium cycles; the last one is scored |

### 5.2 Fitness

**Table 4.** `[fitness]` (every variant) and `[af]` (with `af`).

| Parameter | Default | Meaning |
|---|---|---|
| `fitness.w_k` | 100 | Weight on the mean \|1 − rodded k-eff\| over the states up to the target |
| `fitness.w_pbpr` | 160 | Weight on the PBPR excess (reference fitness) |
| `fitness.w_sdm` | 160 | Weight on the SDM shortfall (reference fitness) |
| `fitness.w_eoc` | 1 | Weight on the cycle length / 620 EFPD |
| `fitness.w_cost` | 0.2 (0 with `ss`) | Weight on the fresh-fuel cost / 28.8 M$ |
| `fitness.f0` | 800 | Constant offset |
| `fitness.f_floor` | 0.001 | Selection weight floor for roulette |
| `fitness.pbpr_states` | `mean` | `mean`: the PBPR penalty is averaged over the states up to the target (as built); `worst`: it is taken on the worst state.  New option, off by default |
| `af.w_minus` | 160 | AF penalty weight on both safety terms |
| `af.w_plus_pbpr` | 1.0 | AF reward weight on the PBPR margin |
| `af.w_plus_sdm` | 0.2 | AF reward weight on the SDM margin |
| `af.x_c` | 0.5 | Point below which the log continues as a straight line |

The normalizations (PBPR reference 1.0, cost reference 28.8 M$, target 620 EFPD) are fixed, because F_ref must stay on one scale across every run.  For the same reason, F_ref is always computed with the default weights, whatever the `[fitness]` section says.

The `worst` setting of `fitness.pbpr_states` applies to f_pbpr in the reference fitness and to the AF penalty p_pbpr.  It is included because both the AFGA report and the SPECPGA report traced their thermal-limit results to the state averaging: a 1% violation in one or two of eight states costs only 0.16 to 0.32 in F, which a long cycle or near-perfect criticality more than repays.  It is a new setting with no stored results, so a run that uses it is tagged as unverified (W3).

To support `cp+af`, the CPGA evaluator gains an optional `fitness` argument, which the reference GA evaluator already has.  With the argument left out, the CPGA's results are unchanged, and the CPGA tests and the stored CPGA results must still pass and reproduce.

### 5.3 Reference Genome

**Table 5.** `[ref]` (with the reference genome).

| Parameter | Default | Meaning |
|---|---|---|
| `ref.relax` | false | Yarsky–Bielen exposure under-relaxation (use only if period doubling is seen) |
| Regions, padding, batch-map repair, six mutation moves with equal probability | fixed | As in `ssga/reference_ga.py` |

### 5.4 CP Genome

**Table 6.** `[cp]` (with `cp`).

| Parameter | Default | Meaning |
|---|---|---|
| `cp.mutation` | `never_silent` | `never_silent` (revision 3) or `gaussian` (revisions 1 and 2) |
| `cp.sig_dr` | 1.0 pitch | Mutation standard deviation of Δr |
| `cp.sig_dth` | 15° | Mutation standard deviation of Δθ |
| `cp.sig_fresh` | 0.25 | Mutation standard deviation of (U, Gd), as a share of the B-to-A range |
| `cp.sig_dmax` | 0.5 pitch | Mutation standard deviation of D_max |
| `cp.mut_draws` | 20 | Never-silent mutation: draws per part |
| `cp.mut_parts` | 10 | Never-silent mutation: parts tried |
| `cp.dmax` | 2.0 pitches | Starting (and, when frozen, fixed) D_max |
| `cp.freeze_dmax` | true | Freeze D_max (without `spe`; with `spe` the stage schedule decides, E5) |
| `cp.dr_init` | 3.0 pitches | Initial Δr drawn from [−3, +3] |
| Gene bounds, fresh designs A and B, Region 0 and Region 2 rules, repair guards | fixed | As in `ssga/cpga.py` |

### 5.5 Sexual Selection

**Table 7.** `[ss]` (with `ss`).

| Parameter | Default | Meaning |
|---|---|---|
| `ss.appeal` | `cost_per_efpd` | `cost_per_efpd` (A = −f_cost / f_eoc, Pete's choice) or `cost` (A = −f_cost) |
| `ss.top_k` | 10 | Pool of fittest designs for the appeal elite and the reported design |
| `ss.p_elite` | 0.2 | Share of child pairs fathered by the fitness elite |
| `ss.k_mate` | 3 | Roulette candidates the elite chooses its mate from |
| `ss.rest_k` | 1 | Candidates for the second parent of other pairs (1 = plain roulette) |

### 5.6 Slicing with Punctuated Equilibrium

**Table 8.** `[spe]` (with `spe`).

| Parameter | Default | Meaning |
|---|---|---|
| `spe.stages` | `[["move"], ["move", "fresh", "dmax"]]` | Gene groups open in each stage; each stage adds to the previous one and the last opens every group |
| `spe.debuts` | `[25]` | Generation at which each later stage starts |
| `spe.design` | `A` | Fresh design the frozen (U, Gd) genes point at during the slice |
| `spe.debut_mode` | `mutated` | `mutated` (the elite with every gene mutated, never silently, Pete's rule) or `random` |
| `spe.debut_parent` | `fitness_elite` | With `ss` only: newcomers built from the fitness elite, or `both` (half from each elite) |

### 5.7 Presets

**Table 9.** Presets and the configurations they stand for.

| Preset | Variant | Changes from the defaults |
|---|---|---|
| `reference` | `ref` | none |
| `cpga` | `cp` | none |
| `afga` | `af` | none |
| `ssga` | `ss` | none |
| `specpga` | `cp+spe` | none |

Because every default equals the existing module's value, each preset is the plain variant.  A preset may still be combined with overrides, for example `--preset ssga --set ss.p_elite=0.3`; the run is then tagged as differing from the verified configuration (W3).

## 6. Validation

### 6.1 When and How

The tool validates the whole resolved configuration before it builds the model or starts any seed.  It lists every error and warning at once, and an error stops the tool with exit code 2.  `python -m gatool check <config>` runs the validation alone and prints the resolved configuration.

### 6.2 Errors

**Table 10.** Errors (the run does not start).

| Code | Condition | Message names |
|---|---|---|
| E1 | `spe` without `cp` | The SPE slice is defined only on the CP genome's gene groups |
| E2 | `ref.relax = true` with `cp` | Under-relaxation exists only for the reference genome; the CP genome's cycle 1 is the reference pattern |
| E3 | `cp.mutation = gaussian` with `spe` | The SPE slice and debut use the never-silent mutation only |
| E4 | SPE schedule not usable | The rules of `specpga.check_schedule`: one debut per later stage, debuts increasing within 1 .. n_gen, nested stages, the first stage opens the move genes, the last opens every group |
| E5 | `cp.freeze_dmax` set explicitly with `spe` | With SPE, the stage schedule decides when D_max is free |
| E6 | A parameter of a concept that is switched off (for example `ss.p_elite` without `ss`), or an unknown parameter | Silent no-op settings are the most common way to misread a result |
| E7 | A value out of range (Tables 3 to 8), or `ss.top_k` > pop_size, `ss.k_mate` ≥ pop_size, or n_elite + 1 (+ 1 with SS) > pop_size | |
| E8 | `run.core` other than 240, or a data file whose reference pattern has no 4 x 4 central checkerboard | The regions are defined and checked only on the 240-bundle core |
| E9 | An output folder that already holds results with a different configuration hash or model identifier | Results from different configurations are never mixed in one folder |

### 6.3 Warnings

**Table 11.** Warnings (the run starts; the warning is printed and stored in every run file).

| Code | Condition |
|---|---|
| W1 | The combination is new (Table 2): no stored results to compare against |
| W2 | `fitness.w_cost` > 0 with `ss`: the cost is counted in both the fitness and the appeal |
| W3 | Any parameter differs from its default, or `fitness.pbpr_states = worst`: results are not comparable with the verified baseline without a rerun of that baseline |
| W4 | Fewer than 5 seeds: the seed-to-seed scatter of F (about 0.3) is as large as most differences between GAs (Section 9.2) |

## 7. Interfaces

### 7.1 Command Line

```
python -m gatool list                           # axes, presets, the 16 combinations and their status
python -m gatool check config.toml              # validate and print the resolved configuration
python -m gatool run config.toml                # run every seed of the configuration
python -m gatool run --variant cp+ss+spe --seeds 0-9 --workers 4
python -m gatool run --preset ssga --set ss.p_elite=0.3 --seeds 0-9
python -m gatool compare runs/a runs/b ...      # comparison table, refuses mixed model identifiers
```

### 7.2 Configuration File

```toml
[run]
variant = "cp+ss+spe"
seeds = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
workers = 4

[ga]
n_gen = 75

[ss]
p_elite = 0.2

[spe]
debuts = [25]
```

### 7.3 Python

```python
import gatool
cfg = gatool.config(variant="cp+ss+spe", seeds=[0], ss={"p_elite": 0.2})
result = gatool.run(cfg)          # validates first; returns one result per seed
```

## 8. Outputs

1. **Per seed:** `run_seed<k>.json` and `run_seed<k>.txt` with the resolved configuration, its hash, the toy model identifier, the `gatool` version, the git commit, the warnings, the reported design and the fittest design (genome, loading map, F_ref, selection fitness, appeal with SS, every fitness term, PBPR, SDM, EFPD, cost, fresh count by design, settling residual), the hall of fame, and the history per generation (best and mean selection fitness, best F_ref, feasibility count, the stage and debut flag with SPE, the elite-pair count with SS).
2. **Per configuration:** `summary.json` and `summary.txt`, with the mean and standard deviation over seeds of every quantity in item 1, the count of designs over the PBPR limit and the wall time.
3. **Comparison:** `python -m gatool compare` writes a table in the form of `results/specpga/comparison/comparison.txt` (F_ref, EFPD, cost, PBPR, SDM, fresh count, cost per 100 EFPD, thermal-limit block, Welch t against the first configuration listed, mean best F_ref by generation) and a fitness-versus-generation figure.  It refuses to compare runs with different model identifiers and marks runs with W3 warnings.

## 9. Verification and Performance

### 9.1 Verification Approach

The tool is verified against the stored results of the existing modules, in two steps:

1. **Exact reproduction.**  For each preset, the tool must reproduce the stored run seed for seed: the same reported design and the same best F per generation, to 10^−9.  This requires the tool's loop to draw random numbers in the same order as each existing loop, which the developers checked is possible: the reference, CPGA and AFGA loops draw identically, the SSGA loop adds one elite-pairing draw per pair, and the SPECPGA loop numbers its generations from 1 and replaces crossover with the debut draws in the debut generation.  Quick-dev checks seeds 0 and 1 of every preset; the dev-team checks every stored seed (10 for the reference GA, CPGA, SSGA and SPECPGA and 5 for the AFGA).  If a preset cannot be made exact, the developers report why and fall back to a statistical match (Welch |t| < 2.1 over 10 seeds on F_ref, EFPD and cost), and Pete decides whether that is acceptable.
2. **Component tests.**  Validation tests for every error and warning in Section 6, a test that a parameter change reaches the component it names, a test that the results do not depend on the worker count, and a test that the reported and fittest designs follow the rules of Section 4.2.

### 9.2 Results to Date (the Verified Baseline)

All results in this section are on the 240-bundle toy core, toy model 2.0.0 (identifier `bwr-toy-2.0.0+data.4b40e548443b`), with 75 designs, 75 generations, crossover probability 0.8, mutation probability 0.2, one elite, a hall of fame of 5 and eight equilibrium cycles, and with every other parameter at the default of Section 5.  F is the reference GA fitness (F_ref) of the reported design, given as the mean ± the standard deviation over seeds.  Table 12 compiles `results/specpga/comparison/comparison.txt` (10 seeds each).

**Table 12.** Ten-seed comparison of the four GAs with 10 seeds.

| GA (variant) | F_ref | EFPD | Cost (M$) | PBPR | SDM | Fresh | M$ per 100 EFPD | Over PBPR limit | Max PBPR | Mean F_ref within limit |
|---|---|---|---|---|---|---|---|---|---|---|
| Reference GA (`ref`) | 799.236 ± 0.277 | 470.5 ± 35.1 | 25.03 ± 1.45 | 0.998 ± 0.010 | 0.039 ± 0.007 | 20.7 | 5.331 ± 0.261 | 4 of 10 | 1.010 | 799.159 |
| CPGA (`cp`) | 799.234 ± 0.310 | 486.4 ± 33.3 | 24.94 ± 0.68 | 1.005 ± 0.018 | 0.045 ± 0.006 | 20.8 | 5.143 ± 0.271 | 6 of 10 | 1.027 | 799.377 |
| SSGA (`ss`) | 799.651 ± 0.267 | 521.7 ± 4.8 | 25.79 ± 1.24 | 1.007 ± 0.013 | 0.034 ± 0.003 | 21.1 | 4.944 ± 0.231 | 5 of 10 | 1.029 | 799.841 |
| SPECPGA (`cp+spe`) | 800.053 ± 0.587 | 765.8 ± 90.2 | 28.02 ± 1.12 | 1.041 ± 0.043 | 0.014 ± 0.007 | 21.6 | 3.694 ± 0.335 | 7 of 10 | 1.103 | 800.685 |

Table 12 shows that the SPECPGA leads the reference GA and the CPGA by more than the seed scatter (Welch t of +3.98 and +3.90) and the SSGA by about the scatter (t = +1.97).  However, the SPECPGA's lead comes from all-A designs with long cycles that are nearly exactly critical in every state, and 7 of its 10 designs exceed the PBPR limit, by up to 10.3%, because the fitness averages the PBPR penalty over the states.  The three SPECPGA designs within the limit still average 800.685.  The SSGA leads the reference GA by t = +3.41 with the tightest cycle-length scatter of any GA (4.8 EFPD), and the CPGA and the reference GA are tied.

Table 13 compiles the mean best F_ref of the four GAs by generation, which the tool's fitness-versus-generation output must reproduce.

**Table 13.** Mean best F_ref by generation (10 seeds).

| GA | 0 | 10 | 20 | 25 | 30 | 40 | 50 | 60 | 75 |
|---|---|---|---|---|---|---|---|---|---|
| Reference GA | 796.965 | 798.403 | 798.774 | 798.794 | 798.828 | 798.944 | 798.970 | 799.134 | 799.236 |
| CPGA | 797.940 | 798.769 | 798.889 | 798.946 | 798.954 | 799.124 | 799.137 | 799.152 | 799.234 |
| SSGA | 796.965 | 798.883 | 799.205 | 799.305 | 799.352 | 799.579 | 799.690 | 799.782 | 799.796 |
| SPECPGA | 797.057 | 798.501 | 798.824 | 799.054 | 799.498 | 799.688 | 799.702 | 799.886 | 800.053 |

The SSGA row of Table 13 is the fitness elite's F_ref; its reported design (the most appealing of the 10 fittest) averages 799.651.  The reference GA and the SSGA start from the same generation 0 because they share the genome and the seeds.

Table 14 compiles the SSGA parameter study (`results/ssga-bwr/comparison/comparison.txt`), which demonstrates the effect of the SS parameters at specific values.

**Table 14.** SSGA parameter sets (10 seeds; Welch t of F_ref against the reference GA).

| SS setting | Parameters changed from Table 7 | F_ref | EFPD | Cost (M$) | M$ per 100 EFPD | t |
|---|---|---|---|---|---|---|
| Elite mating only | `k_mate = 1`, `top_k = 1` (no appeal effect) | 799.722 ± 0.272 | 510.7 ± 27.7 | 25.54 | 5.011 | +3.96 |
| Cost appeal | `appeal = cost` | 799.403 ± 0.385 | 484.1 ± 37.8 | 25.07 | 5.196 | +1.11 |
| Strong cost appeal | `appeal = cost`, `p_elite = 0.4`, `k_mate = 5`, `rest_k = 2` | 798.718 ± 0.623 | 423.4 ± 41.5 | 24.24 | 5.771 | −2.40 |
| Cost-per-energy appeal (default) | none | 799.651 ± 0.267 | 521.7 ± 4.8 | 25.79 | 4.944 | +3.41 |

Every row of Table 14 is a parameter set of Table 7 (the settings come from `benchmarks/run_ssga.py`), so the tool can reproduce each of them.  Table 14 shows that the appeal measure matters more than the strength of the preference: a stronger preference for cheap fuel shortens the cycles and lowers F_ref, while the cost-per-energy appeal keeps the cycle length and gives the lowest cost per unit of energy.

Table 15 compiles the AFGA comparison (`results/afga/comparison/comparison.txt`, 5 seeds).  The AFGA was compared on 5 seeds only, because Pete stopped the AFGA work after the first results.

**Table 15.** Five-seed AFGA comparison (seeds 0 to 4).

| GA | F_ref | F_AF | PBPR | SDM | EFPD | Cost (M$) | Designs meeting PBPR ≤ 1 and SDM ≥ 0.01 |
|---|---|---|---|---|---|---|---|
| Reference GA | 799.170 ± 0.282 | 799.444 | 0.9967 | 0.0387 | 467.0 | 25.4 | 3 of 5 |
| CPGA (revision 2) | 799.106 ± 0.519 | 799.375 | 1.0236 | 0.0416 | 500.8 | 25.4 | 2 of 5 |
| AFGA (`af`) | 799.048 ± 0.426 | 799.353 | 0.9926 | 0.0448 | 447.9 | 24.6 | 5 of 5 |

Table 15 shows that the AFGA's best design met both limits in all five seeds, against 3 of 5 for the reference GA, but the difference is within the seed scatter.  The CPGA row of Table 15 predates the never-silent mutation (revision 2); the tool's `cp` preset reproduces revision 3, and `cp.mutation = gaussian` reproduces revision 2.

Table 16 lists the run time of one seed, which sets the cost of the new runs in Section 9.3.

**Table 16.** Wall time of one 75 x 75 seed on one core.

| GA | Time per seed (s) | Distinct designs evaluated |
|---|---|---|
| Reference GA | 63–67 | |
| AFGA | 73–81 | |
| SSGA | 68–78 | |
| CPGA | 93–95 | about 4,600 |
| SPECPGA | 118–127 | 4,500–4,700 |

### 9.3 New Results the Documentation Must Add

The verification and performance report must add:

1. The reproduction results of Section 9.1 for every preset and every stored seed.
2. Ten-seed results with default parameters for the seven new combinations (Table 2, rows 6 to 12), in the form of Table 12, with every combination flagged as first results.  At about 100 to 130 s per seed, this is about 70 runs and 2 to 2.5 hours of computing on one core, or about 40 minutes on four.
3. One parameter-set demonstration for Pete's combination `cp+ss+spe`: the defaults against `fitness.pbpr_states = worst`, 10 seeds each, which shows whether the worst-state penalty keeps the designs within the thermal limit and what it costs in F_ref.

## 10. Plan

1. **Spec approval** (this document): Pete's answers to Section 11.
2. **Quick-dev:** build the package, the validation and the unified loop; reproduce seeds 0 and 1 of every preset exactly; run `cp+ss+spe` for 10 seeds; independent check; short verdict report.
3. **Dev-team, lean/fast track:** harden the code and tests, reproduce every stored seed, run Section 9.3, and write the user guide, the programmer's manual (with one source-listing appendix per module, with line numbers, cross-referenced from the sections) and the verification and performance report, all in Pete's voice.  The work is delivered as one pull request.

## 11. Questions for Pete

The developers propose the defaults in brackets; the tool can be built on them while Pete decides.

1. **SPE on the reference genome** [reject in this version (E1)]: or should the developers specify a slice for the reference genome (for example, slicing on the shuffle permutations)?
2. **SS with SPE at the debut** [keep both elites unchanged; build the newcomers from the fitness elite]: or build half from each elite (`spe.debut_parent = "both"`)?
3. **Worst-state PBPR option** [include it, off by default, with the `cp+ss+spe` demonstration of Section 9.3, item 3]: or leave the fitness exactly as built?
4. **Verification standard** [exact seed-for-seed reproduction of every preset, with a statistical fallback only by Pete's decision]: or is a statistical match enough from the start?
5. **New-combination runs** [all seven new combinations, 10 seeds each]: or only `cp+ss+spe`?
