# Specification: A Configurable Genetic Algorithm Tool for the Toy BWR Model (gatool)

Status: revision 2 for Pete's review (2026-12-08).  Revision 1 was the first draft.  Revision 2 adds Pete's changes of 2026-12-08: the 560- and 764-bundle cores are in scope and in the tests (Section 8); the fitness and the sexual appeal are built from one table of figures of merit, in which each figure has its own role, weights and form, linear or asymmetric (Section 5.2); the checkerboard and twice-burned periphery heuristics can be switched off (Section 5.3); the SS pickiness parameters are split (Section 5.6); the SPE slice order is configurable (Section 5.7); fuel types are generalized (Section 6); and Pete's answers to the five questions of revision 1 are recorded (Section 12).  After approval, the tool goes through quick-dev (prototype and independent check) and then the dev-team lean/fast track (hardening, tests and documentation).

## 1. Summary

The purpose of the current work is to specify one tool, called `gatool`, that configures and runs every genetic algorithm (GA) variant the developers have built for the toy boiling water reactor (BWR) model, on the 240-, 560- and 764-bundle cores, and that combines the variants where their ideas are compatible.  The five variants are the reference GA after Mueterthies et al., the correlated phenotype GA (CPGA), the asymmetric fitness GA (AFGA), the sexual-selection GA (SSGA) and the slicing with punctuated equilibrium CPGA (SPECPGA).  Today each variant has its own module and its own run script in `ssga/` and `benchmarks/`, and two of the variants (the SSGA and the SPECPGA) copy the generation loop of the variant they build on.  Therefore, a combination such as CP + SS + SPE, which Pete asked for, cannot be run without writing a sixth module.

The tool treats each variant as a choice along one of four independent axes: the genome (reference or CP), the fitness form (linear or AF), the mating (roulette or SS) and the schedule (single stage or SPE).  A run is one choice on each axis, so the five existing variants are five of the 16 possible combinations.  Twelve combinations are valid; the four that put the SPE schedule on the reference genome are rejected in this version, and Section 11 records how the reference genome could be sliced in future work.  Every figure of merit that the model reports (criticality, peak bundle power ratio, shutdown margin, cycle length, fresh-fuel cost and cost per unit of energy) is listed once, with its role (fitness, appeal, both or reported only), its weight and its form, so that the reference fitness, the AF fitness and the SS split between fitness and appeal are all settings of one table.  Every parameter has a default equal to the value the existing variant uses, and every run records the full resolved configuration, the toy model identifier and whether that combination has been verified.

The tool uses the toy model package `toybwr` and does not change it.  The tool reads the fuel types, the core size and the limits from the model's data file, so that a later `toybwr` release with more fuel types needs no change to the tool (Section 6).

## 2. Scope

### 2.1 In Scope

1. A Python package `gatool` with a command line (`python -m gatool`) and a Python interface (`gatool.run(config)`).
2. One generation loop that takes four plug-in components (genome, fitness, mating, schedule) and the shared settings (population, generations, crossover and mutation probabilities, elitism, hall of fame, equilibrium cycles).
3. The 240-, 560- and 764-bundle cores of `toybwr`, and any later data file that `toybwr` accepts and that has a reference pattern (Section 5.1).
4. A configuration file (TOML) with every parameter and its default, plus command-line overrides.
5. Validation before any run: incompatible combinations and out-of-range or misplaced parameters are rejected with all errors listed at once.
6. Run outputs with full provenance, a multi-seed summary, and a comparison command that refuses to mix toy model identifiers.
7. Verification: the five presets reproduce the stored 240-core results within the seed-to-seed scatter (Section 9.1).
8. Documentation: a user guide, a programmer's manual with source-listing appendices, and a verification and performance report that compiles the project's results to date and adds results for every valid combination on every core (Section 10).

### 2.2 Out of Scope

1. Changes to the toy model (`toybwr`), its data files or its released identifier.  Where the tool would be simpler with more data in the model's data file (for example, numeric fuel-type descriptors, Section 6), the developers list it as a request for a later `toybwr` release, and the tool works without it.
2. Changes to the behavior of the existing modules `ssga/reference_ga.py`, `ssga/cpga.py`, `ssga/afga.py`, `ssga/ssga_bwr.py` and `ssga/specpga.py`.  Additive changes are allowed where the tool needs them (an optional fitness argument for the CPGA evaluator, the heuristic switches of Section 5.3, per-core normalizations and fuel-type descriptors), each with a default that leaves the module's stored results unchanged, which the existing tests must still confirm.
3. SPE on the reference genome, which Pete reserved for future work (Section 11).

## 3. The Four Axes

Table 1 lists the axes and what each choice changes.  Each existing variant changes exactly one axis relative to the reference GA, except the SPECPGA, which changes two (genome and schedule).

**Table 1.** Axes and choices.

| Axis | Choice | Token | What it sets | Source |
|---|---|---|---|---|
| Genome | Reference | (none) | Four-part loading-pattern genome (Region 3 batch genes, fresh-type genes, once- and twice-burned permutations), fixed batch map, region crossover with two-point crossover on the fresh types, one of six mutation moves, cycle 1 from the data-file inventory | `ssga/reference_ga.py` |
| Genome | Correlated phenotype | `cp` | One gene (Δr, Δθ, fresh-design descriptors) per quarter-core location plus D_max, snap and write-back decoder, blend crossover, never-silent mutation, cycle 1 from the reference pattern | `ssga/cpga.py`, spec revision 3 |
| Fitness form | Linear | (none) | Every figure of merit enters through its linear term (one-sided penalty for a limit) | `ssga/reference_ga.py` |
| Fitness form | Asymmetric | `af` | At least one limit quantity (PBPR, SDM) enters through the log of its margin to the limit, with separate penalty and reward weights | `ssga/afga.py` |
| Mating | Roulette | (none) | Fitness-proportional selection of both parents, elitism | `ssga/reference_ga.py` |
| Mating | Sexual selection | `ss` | A separate appeal steers mate choice: the fitness elite fathers a share of the pairs with the most appealing of a few roulette candidates; the most appealing of the top-k fittest is kept as a second elite and is the reported design | `ssga/ssga_bwr.py` |
| Schedule | Single stage | (none) | Every gene open in every generation | all modules |
| Schedule | Slicing with punctuated equilibrium | `spe` | Stages in which only some gene groups are open; at each debut the elite is kept and every other individual is the elite with every gene mutated, never silently | `ssga/specpga.py` |

A variant is named by its tokens joined with "+", in the order `cp`, `af`, `ss`, `spe`; the empty set is `ref`.  For example, Pete's combination is `cp+ss+spe`, the SPECPGA is `cp+spe` and the AFGA is `af`.  The `af` token follows the figures-of-merit table (Section 5.2): a run is `af` when any figure uses the asymmetric form, and naming `af` in `run.variant` sets the AFGA's asymmetric terms as the starting point.  The tool also accepts the five existing names as presets: `reference`, `cpga`, `afga`, `ssga` and `specpga`.

## 4. Compatibility of the Combinations

### 4.1 Which Combinations Work

The four axes are independent except for one rule: the SPE schedule needs gene groups that can be frozen and restored, and only the CP genome defines them (move, fresh and D_max groups).  Therefore, every combination that has `spe` without `cp` is rejected in this version, and Section 11 records the developers' analysis of SPE on the reference genome for future work.

Table 2 lists the 16 combinations.  "Verified" means the combination has stored 240-core results on toy model 2.0.0 that the tool must reproduce; "new" means the combination is valid but has never been run, so its first results become part of the verification and performance report (Section 10.3).  No combination has stored results on the 560- and 764-bundle cores, so every combination is new there.

**Table 2.** The 16 combinations.

| # | Variant | Status (240 core) | Note |
|---|---|---|---|
| 1 | `ref` (reference GA) | Verified, 10 seeds | |
| 2 | `cp` (CPGA) | Verified, 10 seeds | |
| 3 | `af` (AFGA) | Verified, 5 seeds | |
| 4 | `ss` (SSGA) | Verified, 10 seeds | |
| 5 | `cp+spe` (SPECPGA) | Verified, 10 seeds | |
| 6 | `cp+af` | New | Needs the CPGA evaluator to accept a fitness function |
| 7 | `cp+ss` | New | |
| 8 | `af+ss` | New | |
| 9 | `cp+af+ss` | New | |
| 10 | `cp+af+spe` | New | |
| 11 | `cp+ss+spe` | New | Pete's example; debut rule with two elites (Section 4.2) |
| 12 | `cp+af+ss+spe` | New | |
| 13 | `spe` | Rejected (E1) | SPE needs the CP genome; future work (Section 11) |
| 14 | `af+spe` | Rejected (E1) | |
| 15 | `ss+spe` | Rejected (E1) | |
| 16 | `af+ss+spe` | Rejected (E1) | |

### 4.2 How the Concepts Interact When Combined

The combinations need four interaction rules that no single existing variant defines.

1. **SS with AF (fitness composition).**  The figures-of-merit table decides which figures go to the fitness and which to the appeal, whatever form each figure has.  With `af+ss` and the defaults, the fitness holds the asymmetric PBPR and SDM terms, the criticality term and the cycle length, and the appeal holds the cost per unit of energy.  A figure may be put in both the fitness and the appeal, but the tool warns (W2) that it is then counted twice.
2. **SS with CP (operators).**  SS chooses parents; it does not care how they are crossed or mutated.  With `cp+ss`, the SS mate choice picks the parent indices, and the CP blend crossover and never-silent mutation make the children.
3. **SS with SPE (the debut).**  At the debut, the SPECPGA keeps one elite and builds every other individual from it.  With SS there are two elites, the fitness elite and the appeal elite.  Pete chose (2026-12-08) to keep both unchanged at the debut.  The newcomers are built from the fitness elite by default; the option `spe.debut_parent = "both"` builds half of them from each elite.  During a slice, the SS mate choice works as it does in the SSGA, and only the open genes change.
4. **SS and the reported design.**  The SSGA reports the most appealing of the top-k fittest designs of the final generation, while the other GAs report the best design of the hall of fame.  The tool always keeps the hall of fame by selection fitness and, with SS, reports the SS final design as the "reported design" and the hall-of-fame best as the "fittest design".  Both are written to every run file.

Two further rules hold for every combination:

5. **One common scale.**  Every evaluated design carries F_ref, the reference GA fitness with the default weights and linear terms, whatever fitness the GA selected on.  Every comparison table ranks on F_ref and lists the selection fitness beside it, as the AFGA and SSGA comparisons do today.  F_ref uses the per-core normalizations of Section 5.2, so F_ref is comparable within one core and one model identifier, but not across cores.
6. **Thermal limit shown, never hidden.**  Every summary reports how many reported designs exceed the PBPR limit of 1.0 in any state up to the target, the largest PBPR, and the mean F_ref of the designs within the limit.  This is because 7 of the 10 SPECPGA designs exceed the limit while scoring highest on F_ref (Section 10.2).

## 5. Parameters and Defaults

Every parameter has a default equal to the value in the existing module, so a configuration file needs to list only what it changes.  A parameter belongs to one section, and a section other than `[run]`, `[ga]`, `[heuristics]`, `[fom]` and `[fuel]` is allowed only when its concept is switched on (error E6).  Parameters marked "fixed" are listed for completeness but are not configurable in this version, because changing them would change the meaning of the genome or the decoder.

### 5.1 Run and GA Settings (Every Variant)

**Table 3.** `[run]` and `[ga]`.

| Parameter | Default | Range | Meaning |
|---|---|---|---|
| `run.variant` | `ref` | Table 2 rows 1–12, or a preset name | Combination of concepts |
| `run.seeds` | `[0]` | non-negative integers | One independent run per seed |
| `run.workers` | 1 | ≥ 1 | Seeds run in parallel processes; results do not depend on the worker count |
| `run.out` | `runs/<variant>-<core>-<date>` | path | Output folder |
| `run.core` | 240 | 240, 560, 764 | Core size; picks `toybwr`'s released data file for that core |
| `run.data` | (from `run.core`) | path | Any other data file that `toybwr` accepts; overrides `run.core`; the model identifier is recorded |
| `ga.pop_size` | 75 | ≥ 4 | Designs per generation |
| `ga.n_gen` | 75 | ≥ 1 | Generations after generation 0 (the slices are included with SPE) |
| `ga.p_cross` | 0.8 | [0, 1] | Probability that a pair is crossed (else copied) |
| `ga.p_mut` | 0.2 | [0, 1] | Probability that a child is mutated |
| `ga.n_elite` | 1 | 1 ≤ n_elite < pop_size | Fittest designs copied unchanged (SS adds its appeal elite on top) |
| `ga.n_hof` | 5 | ≥ 1 | Hall-of-fame size |
| `ga.n_cycles` | 8 | ≥ 2 | Equilibrium cycles; the last one is scored |

The developers checked that the existing reference GA and CPGA build and evaluate on all three released cores with no code change: the quarter cores have 60, 140 and 191 locations, the central 4 x 4 checkerboard is present in all three reference patterns, and the twice-burned periphery holds 12, 28 and 39 locations.  One evaluation of a population costs about 4 times as much on the 560-bundle core and about 6 times as much on the 764-bundle core as on the 240-bundle core.

### 5.2 Figures of Merit: Fitness and Appeal

The fitness and the appeal are both built from one table of figures of merit.  Each figure has a normalized value from the last equilibrium cycle, a role, a form and weights:

- **Role:** `fitness` (enters the selection fitness), `appeal` (enters the SS appeal), `both`, or `off` (reported only).  A figure in the appeal is allowed only with `ss` (E6), and `ss` needs at least one figure in the appeal (E10).
- **Form:** `linear` or `asym`.  The linear form is the reference GA's term: a one-sided penalty for a limit quantity and a signed term for the others.  The asymmetric form is the AFGA's: for a limit quantity with margin variable x (x_P = 2 − PBPR for each state, x_S = SDM / SDM_min), the term is −w_minus · max(0, −λ(x)) + w_plus · max(0, λ(x)), where λ(x) = ln x above x_c and its tangent line below x_c.  Only a figure with a limit may use the asymmetric form (E11).
- **States:** for PBPR, which has one value per depletion state up to the target, `mean` averages the penalty over the states (as built) and `worst` takes the worst state.  In the AF form as built, the penalty uses `mean` and the reward the worst state; `states` sets the penalty side only.

The selection fitness is F0 plus the sum of the fitness terms, and the appeal is the sum of the appeal terms (larger is better for both).  Table 4 lists the figures and the defaults that reproduce the reference GA.

**Table 4.** `[fom.<name>]`: figures of merit with the reference GA defaults.

| Figure | Normalized value | Limit | Role | Form | Weight(s) | Sign |
|---|---|---|---|---|---|---|
| `k` | mean over the states up to the target of \|1 − rodded k-eff\| | none | fitness | linear | w = 100 | penalty |
| `pbpr` | PBPR per state (peak bundle power / bundle power limit) | 1.0 | fitness | linear, `states = mean` | w = 160 | penalty |
| `sdm` | BOC SDM / SDM_min | SDM_min | fitness | linear | w = 160 | penalty |
| `eoc` | cycle length / target EFPD | none | fitness | linear | w = 1 | reward |
| `cost` | fresh-fuel cost / reference cost | none | fitness | linear | w = 0.2 | penalty |
| `cost_per_efpd` | (cost / reference cost) / (cycle length / target EFPD) | none | off | linear | w = 1 | penalty |

**Table 5.** How the presets and tokens set Table 4 (changes only).

| Preset or token | Changes to Table 4 |
|---|---|
| `af` | `pbpr`: form asym, w_minus = 160, w_plus = 1.0, x_c = 0.5; `sdm`: form asym, w_minus = 160, w_plus = 0.2, x_c = 0.5 |
| `ss` | `cost`: role off; `cost_per_efpd`: role appeal, w = 1 (Pete's choice of appeal) |
| SSGA "cost appeal" study setting | `cost`: role appeal, w = 1 |

With these settings, the asymmetric form can be applied to PBPR alone, to SDM alone, to both or to neither, each with its own weights, and the SS split can move any figure, safety terms included, between the fitness and the appeal.  The remaining constants, `fom.f0` = 800 and `fom.f_floor` = 0.001 (the roulette weight floor), are also configurable.

**Per-core normalizations.**  The reference cost and the target cycle length come from the core's data file, not from constants: the reference cost is the fresh-fuel cost of the data file's reference pattern (28.8 M$ per quarter core on the 240-bundle core, 67.2 M$ on the 560 and 91.2 M$ on the 764), and the target is the data file's `target_EFPD` (620 EFPD on all three cores).  On the 240-bundle core, these are the constants the existing modules use, so the stored results are unchanged.  On the larger cores, the existing modules' fixed 28.8 M$ would make the cost term 2.3 and 3.2 times larger than on the 240 core, which is a scaling error, not a design choice.

**F_ref.**  F_ref always uses Table 4's defaults with the per-core normalizations, whatever the `[fom]` section says, so that every run on one core is scored on one scale.

**The worst-state option.**  The `worst` setting of `fom.pbpr.states` is included because both the AFGA report and the SPECPGA report traced their thermal-limit results to the state averaging: a 1% PBPR violation in one or two of eight states costs only 0.16 to 0.32 in F, which a long cycle or near-perfect criticality more than repays.  With `worst`, the same violation costs its full value, so a design over the limit in any one state pays as if it were over in all of them.  The option is off by default, and a run that uses it is tagged as differing from the verified configuration (W3).

### 5.3 Heuristics

The reference GA borrows two expert-knowledge heuristics from Mueterthies et al., and the CPGA keeps them: the central fresh/once-burned checkerboard (Regions 0 and 1) and the twice-burned periphery (Region 2).  Pete asked that both can be switched off.  Both are on by default, and they apply to every genome.

**Table 6.** `[heuristics]` (every variant).

| Parameter | Default | Effect when off |
|---|---|---|
| `heuristics.checkerboard` | true | Reference genome: the 16 central locations join Region 3 (any batch), so the batch genes cover them.  CP genome: the 8 Region 0 locations are no longer reserved for fresh fuel |
| `heuristics.twice_burned_periphery` | true | Reference genome: the peripheral locations join Region 3.  CP genome: the Region 2 rules (reserved for third-cycle bundles, the Region 2 fill and the Region 2 repair) are dropped, and the no-adjacent-once-burned rule then covers the whole core |
| `heuristics.no_adjacent_once` | true | CP genome only: the decoder no longer avoids face-adjacent once-burned pairs inside the periphery |

Both genomes take the regions from one layout object (`Layout.region`), so each switch is one change to the region map that the decoders already read.  The reference GA's fixed batch map still enforces once ≤ fresh and twice ≤ once without the periphery; only the rule of at least 12 once-burned bundles, which followed from the 12 Region 2 locations, no longer holds.  Turning any heuristic off is a new configuration with no stored results (W3).

### 5.4 Reference Genome

**Table 7.** `[ref]` (with the reference genome).

| Parameter | Default | Meaning |
|---|---|---|
| `ref.relax` | false | Yarsky–Bielen exposure under-relaxation (use only if period doubling is seen) |
| Padding, batch-map repair, six mutation moves with equal probability | fixed | As in `ssga/reference_ga.py` |

### 5.5 CP Genome

**Table 8.** `[cp]` (with `cp`).

| Parameter | Default | Meaning |
|---|---|---|
| `cp.mutation` | `never_silent` | `never_silent` (revision 3) or `gaussian` (revisions 1 and 2) |
| `cp.sig_dr` | 1.0 pitch | Mutation standard deviation of Δr |
| `cp.sig_dth` | 15° | Mutation standard deviation of Δθ |
| `cp.sig_fresh` | 0.25 | Mutation standard deviation of each fresh-design descriptor, as a share of its range over the fuel library |
| `cp.sig_dmax` | 0.5 pitch | Mutation standard deviation of D_max |
| `cp.mut_draws` | 20 | Never-silent mutation: draws per part |
| `cp.mut_parts` | 10 | Never-silent mutation: parts tried |
| `cp.dmax` | 2.0 pitches | Starting (and, when frozen, fixed) D_max |
| `cp.freeze_dmax` | true | Freeze D_max (without `spe`; with `spe` the stage schedule decides, E5) |
| `cp.dr_init` | 3.0 pitches | Initial Δr drawn from [−3, +3] |
| Move bounds, repair guards | fixed | As in `ssga/cpga.py` |

The fresh-design part of each gene and its bounds follow the fuel library (Section 6).

### 5.6 Sexual Selection

**Table 9.** `[ss]` (with `ss`).  The appeal itself is set in Table 4.

| Parameter | Default | Meaning |
|---|---|---|
| `ss.top_k_elite` | 10 | Pickiness of the appeal elite: it is the most appealing of the top_k_elite fittest designs |
| `ss.top_k_final` | 10 | The reported design is the most appealing of the top_k_final fittest designs of the final generation |
| `ss.p_elite` | 0.2 | Share of child pairs fathered by the fitness elite |
| `ss.k_mate` | 3 | Roulette candidates the elite chooses its mate from (most appealing wins) |
| `ss.rest_k` | 1 | Candidates for the second parent of other pairs (1 = plain roulette) |

The SSGA uses one `top_k` for both the appeal elite and the reported design.  The tool splits it so that the pickiness of the sexual elite can be studied without changing how the final design is picked; with both at 10, the tool reproduces the SSGA.  A smaller `top_k_elite` makes the appeal elite fitter and less appealing, and `top_k_elite` = 1 makes the appeal elite the fitness elite.

### 5.7 Slicing with Punctuated Equilibrium

**Table 10.** `[spe]` (with `spe`).

| Parameter | Default | Meaning |
|---|---|---|
| `spe.stages` | `[["move"], ["move", "fresh", "dmax"]]` | Gene groups open in each stage.  Each stage adds at least one group to the previous one, and the last opens every group.  The first stage may open `move` (the (Δr, Δθ) slice first, as built) or `fresh` (the fresh-design slice first) |
| `spe.debuts` | `[25]` | Generation at which each later stage starts |
| `spe.frozen_design` | the first fuel type in the data file (A) | Fresh design the closed fresh genes point at |
| `spe.frozen_move` | `shared` | Closed move genes: `shared` (one random shuffle drawn per seed, the same for every individual) or `zero` (every bundle targets its own location before the snap) |
| `spe.debut_mode` | `mutated` | `mutated` (the elite with every gene mutated, never silently, Pete's rule) or `random` |
| `spe.debut_parent` | `fitness_elite` | With `ss` only: newcomers built from the fitness elite, or `both` (half from each elite); both elites are always kept |

For example, `stages = [["fresh"], ["move", "fresh"], ["move", "fresh", "dmax"]]` with `debuts = [20, 45]` slices on the fresh designs first, adds the shuffle at generation 20 and frees D_max at generation 45.

The `frozen_move` setting is new, because the SPECPGA never closes the move genes.  When the fresh genes are sliced first, the shuffle must be fixed for the slice to act only on the fresh designs.  The developers propose `shared`, because a shared shuffle fixes which locations are fresh, so the fresh slice optimizes only which design goes where.  The `zero` option is simpler to describe but loads most bundles back into their own locations, which the decoder then repairs heavily.  The developers will report in quick-dev how many repairs each option triggers.

### 5.8 Presets

**Table 11.** Presets and the configurations they stand for.

| Preset | Variant | Changes from the defaults |
|---|---|---|
| `reference` | `ref` | none |
| `cpga` | `cp` | none |
| `afga` | `af` | Table 5, `af` row |
| `ssga` | `ss` | Table 5, `ss` row |
| `specpga` | `cp+spe` | none |

A preset may be combined with overrides, for example `--preset ssga --set ss.top_k_elite=5`; the run is then tagged as differing from the verified configuration (W3).

## 6. Fuel Types and Future Model Releases

Pete's next planned `toybwr` update adds fuel types.  Therefore, the tool must not name a fuel type anywhere except as a validated default, and every place in the existing code that assumes the two types A and B must be generalized.  The developers checked this by building the model and both genomes from a copy of the 240-core data file with a third fuel type added: the toy model and the reference genome ran with no change, and the CP genome failed with `KeyError('C')`.

**Table 12.** Places that assume fuel types A and B, and the generalization.

| Place | Today | In the tool |
|---|---|---|
| `ssga/cpga.py:59` `DESIGN_UD` | Enrichment and Gd-rod count of A and B, typed in the code (the data file holds them only in the type's label text) | A fuel-type descriptor table, read from the data file when a later `toybwr` release provides numeric descriptors, and otherwise from the tool's own table `[fuel.<type>]` (Table 13).  A type in the data file with no descriptors is an error (E12) |
| `ssga/cpga.py:51–52` `U_B`, `D_B` | Fresh-gene bounds = the B-to-A range of enrichment and Gd | Bounds = the minimum and maximum of each descriptor over the library |
| `ssga/cpga.py:134` `snap_design` | Nearest of A or B in the scaled (U, Gd) plane, ties to the cheaper | Nearest type in the scaled descriptor space of any dimension, ties to the cheaper (cost from the data file, as now) |
| `ssga/cpga.py:461` never-silent fresh step | Switches to the nearest other design (A ↔ B) | The nearest other type in descriptor space |
| `n_A`, `n_B` in the CPGA, reference GA and SPECPGA results | Two fixed counts | One count per type (`n_fresh_by_type`), and one column per type in summaries and comparisons |
| `ssga/specpga.py:33` `DEFAULT_DESIGN = "A"` | Fixed | `spe.frozen_design`, any type in the library |
| Reference genome fresh-type genes and the "change fresh type" move | Integer in [0, number of types), uniform choice among the other types | Already general; kept |
| Fresh-fuel cost, cycle-1 inventory types | From the data file | Already general; kept |

**Table 13.** `[fuel.<type>]`: the tool's own descriptor table, used only where the data file has no numeric descriptors.

| Type | `u235_wt` | `n_gd` |
|---|---|---|
| A | 4.2 | 8 |
| B | 3.6 | 5 |

The descriptor names are not fixed: a later library may describe its types with other or more numbers (for example, Gd concentration or an axial zoning index), and the CP fresh gene then carries one number per descriptor.  The developers request that a later `toybwr` release put numeric descriptors in the data file, so that the tool's table becomes unnecessary; the tool reads them when they are present and checks that they agree with its own table where both exist.

A test with a synthetic three- or four-type data file, made in the test folder from the 240-core file, must show that every valid combination builds, runs a few generations and reports one count per type (Section 8.3).

## 7. Validation

### 7.1 When and How

The tool validates the whole resolved configuration before it starts any seed.  It lists every error and warning at once, and an error stops the tool with exit code 2.  `python -m gatool check <config>` runs the validation alone and prints the resolved configuration.

### 7.2 Errors

**Table 14.** Errors (the run does not start).

| Code | Condition | Reason |
|---|---|---|
| E1 | `spe` without `cp` | The SPE slice is defined only on the CP genome's gene groups (future work, Section 11) |
| E2 | `ref.relax = true` with `cp` | Under-relaxation exists only for the reference genome; the CP genome's cycle 1 is the reference pattern |
| E3 | `cp.mutation = gaussian` with `spe` | The SPE slice and debut use the never-silent mutation only |
| E4 | SPE schedule not usable | One debut per later stage, debuts increasing within 1 .. n_gen, each stage adds a group, the first stage opens `move` or `fresh`, the last opens every group |
| E5 | `cp.freeze_dmax` set explicitly with `spe` | With SPE, the stage schedule decides when D_max is free |
| E6 | A parameter of a concept that is switched off (for example `ss.p_elite` without `ss`, or a figure with role `appeal` without `ss`), or an unknown parameter | Silent no-op settings are the most common way to misread a result |
| E7 | A value out of range (Tables 3 to 10), or `ss.top_k_*` > pop_size, `ss.k_mate` ≥ pop_size, or more elites than pop_size − 1 | |
| E8 | A data file with no reference pattern, or one whose reference pattern has no 4 x 4 central fresh/once-burned checkerboard while `heuristics.checkerboard` is on | The regions are taken from the reference pattern |
| E9 | An output folder that already holds results with a different configuration hash or model identifier | Results from different configurations are never mixed in one folder |
| E10 | `ss` with no figure in the appeal | SS needs an appeal |
| E11 | The asymmetric form on a figure with no limit (`k`, `eoc`, `cost`, `cost_per_efpd`) | The log form is defined on the margin to a limit |
| E12 | A fuel type in the data file with no descriptors, or `spe.frozen_design` not in the library | The CP genome needs descriptors for every type |

### 7.3 Warnings

**Table 15.** Warnings (the run starts; the warning is printed and stored in every run file).

| Code | Condition |
|---|---|
| W1 | The combination has no stored results on this core (Table 2) |
| W2 | A figure is in both the fitness and the appeal |
| W3 | Any parameter differs from its preset default, including `fom.pbpr.states = worst` and any heuristic switched off: results are not comparable with the verified baseline without a rerun of that baseline |
| W4 | Fewer than 5 seeds: the seed-to-seed scatter of F_ref (about 0.3 on the 240 core) is as large as most differences between GAs (Section 10.2) |
| W5 | `af` named in `run.variant` but every figure is linear, or the reverse; the tool names the run by the table, not by the token |

## 8. Interfaces, Outputs and Tests

### 8.1 Command Line, Configuration and Python

```
python -m gatool list                           # axes, presets, figures of merit, the 16 combinations and their status
python -m gatool check config.toml              # validate and print the resolved configuration
python -m gatool run config.toml                # run every seed of the configuration
python -m gatool run --variant cp+ss+spe --core 560 --seeds 0-4 --workers 4
python -m gatool run --preset ssga --set ss.top_k_elite=5 --seeds 0-9
python -m gatool compare runs/a runs/b ...      # comparison table, refuses mixed model identifiers
```

```toml
[run]
variant = "cp+ss+spe"
core = 240
seeds = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
workers = 4

[fom.pbpr]
form = "asym"
w_minus = 160
w_plus = 1.0

[fom.sdm]
role = "appeal"        # move the SDM term from the fitness to the appeal

[ss]
top_k_elite = 5

[spe]
stages = [["fresh"], ["move", "fresh", "dmax"]]
debuts = [25]
```

```python
import gatool
cfg = gatool.config(variant="cp+ss+spe", core=560, seeds=[0], ss={"top_k_elite": 5})
result = gatool.run(cfg)          # validates first; returns one result per seed
```

### 8.2 Outputs

1. **Per seed:** `run_seed<k>.json` and `run_seed<k>.txt` with the resolved configuration, its hash, the toy model identifier, the core size, the `gatool` version, the git commit, the warnings, the reported design and the fittest design (genome, loading map, F_ref, selection fitness, appeal with SS, every figure of merit and term, PBPR, SDM, EFPD, cost, fresh count per type, settling residual), the hall of fame, and the history per generation (best and mean selection fitness, best F_ref, feasibility count, the stage and debut flag with SPE, the elite-pair count with SS).
2. **Per configuration:** `summary.json` and `summary.txt`, with the mean and standard deviation over seeds of every quantity in item 1, the count of designs over the PBPR limit and the wall time.
3. **Comparison:** `python -m gatool compare` writes a table in the form of `results/specpga/comparison/comparison.txt` (F_ref, EFPD, cost, PBPR, SDM, fresh count per type, cost per 100 EFPD, thermal-limit block, Welch t against the first configuration listed, mean best F_ref by generation) and a fitness-versus-generation figure.  It refuses to compare runs with different model identifiers (and therefore different cores) and marks runs with W3 warnings.

### 8.3 Tests

1. **Validation:** one test for every error and warning of Section 7.
2. **Wiring:** a test that each parameter reaches the component it names (for example, changing `fom.sdm.w_plus` changes the selection fitness and not F_ref, and moving `sdm` to the appeal changes the appeal and removes the term from the selection fitness).
3. **Every core:** every valid combination (Table 2, rows 1 to 12) runs a short configuration (population 10, 3 generations, 2 cycles, with the SPE debut at generation 2) on the 240-, 560- and 764-bundle cores, and the run file carries that core's model identifier.
4. **Fuel library:** the same short runs on a synthetic three- and four-type data file (Section 6).
5. **Heuristics:** each heuristic switched off on each genome, on each core, gives a valid loading in every equilibrium cycle and changes only the locations it names.
6. **Determinism:** the same seed gives the same result with 1 and 4 workers.
7. **Reported design:** the SS reported design and the fittest design follow the rules of Section 4.2.

## 9. Verification

### 9.1 Statistical Reproduction of the Stored Results

Pete decided (2026-12-08) that a statistical match is the right standard, because the runs depend on random numbers.  For each preset, the tool runs the same seeds as the stored 240-core results (10 seeds for the reference GA, CPGA, SSGA and SPECPGA, 5 for the AFGA), and the developers compare the tool's figures of merit with the stored ones:

1. F_ref, EFPD, cost, PBPR and SDM of the reported designs, by Welch's t-test: a preset passes when |t| < 2.1 for each figure.  Because five tests at the 5% level will sometimes flag a true match, a figure that fails is rerun with 10 more seeds before the developers call it a mismatch.
2. The mean best F_ref by generation (Table 17) at generations 10, 25, 50 and 75, within two standard errors of the stored mean.

The tool may in fact reproduce the stored runs exactly for some presets, because it imports the same code and can draw random numbers in the same order.  If so, the report says so, but exact reproduction is not required.

### 9.2 Larger Cores

No stored results exist on the 560- and 764-bundle cores.  Therefore, the verification there is internal: every valid combination must give loadings that meet the decoder rules in every equilibrium cycle, settled equilibrium cycles (the 24-cycle settling test of the CPGA report), and a best F_ref that improves on the core's reference pattern evaluated through the same fitness.  The developers will also report, for each core, how far each combination improves on its random generation 0.

## 10. Results

### 10.1 What the Report Compiles

The verification and performance report compiles every 2.0.0 result the project holds (Section 10.2), the statistical reproduction (Section 9.1) and the new results (Section 10.3).  Each table states the full parameter set it used.

### 10.2 Results to Date (the Verified Baseline)

All results in this section are on the 240-bundle toy core, toy model 2.0.0 (identifier `bwr-toy-2.0.0+data.4b40e548443b`), with 75 designs, 75 generations, crossover probability 0.8, mutation probability 0.2, one elite, a hall of fame of 5, eight equilibrium cycles, both heuristics on, and every other parameter at the default of Section 5.  F_ref is given as the mean ± the standard deviation over seeds.  Table 16 compiles `results/specpga/comparison/comparison.txt` (10 seeds each).

**Table 16.** Ten-seed comparison of the four GAs with 10 seeds.

| GA (variant) | F_ref | EFPD | Cost (M$) | PBPR | SDM | Fresh | M$ per 100 EFPD | Over PBPR limit | Max PBPR | Mean F_ref within limit |
|---|---|---|---|---|---|---|---|---|---|---|
| Reference GA (`ref`) | 799.236 ± 0.277 | 470.5 ± 35.1 | 25.03 ± 1.45 | 0.998 ± 0.010 | 0.039 ± 0.007 | 20.7 | 5.331 ± 0.261 | 4 of 10 | 1.010 | 799.159 |
| CPGA (`cp`) | 799.234 ± 0.310 | 486.4 ± 33.3 | 24.94 ± 0.68 | 1.005 ± 0.018 | 0.045 ± 0.006 | 20.8 | 5.143 ± 0.271 | 6 of 10 | 1.027 | 799.377 |
| SSGA (`ss`) | 799.651 ± 0.267 | 521.7 ± 4.8 | 25.79 ± 1.24 | 1.007 ± 0.013 | 0.034 ± 0.003 | 21.1 | 4.944 ± 0.231 | 5 of 10 | 1.029 | 799.841 |
| SPECPGA (`cp+spe`) | 800.053 ± 0.587 | 765.8 ± 90.2 | 28.02 ± 1.12 | 1.041 ± 0.043 | 0.014 ± 0.007 | 21.6 | 3.694 ± 0.335 | 7 of 10 | 1.103 | 800.685 |

Table 16 shows that the SPECPGA leads the reference GA and the CPGA by more than the seed scatter (Welch t of +3.98 and +3.90) and the SSGA by about the scatter (t = +1.97).  However, the SPECPGA's lead comes from all-A designs with long cycles that are nearly exactly critical in every state, and 7 of its 10 designs exceed the PBPR limit, by up to 10.3%, because the fitness averages the PBPR penalty over the states.  The three SPECPGA designs within the limit still average 800.685.  The SSGA leads the reference GA by t = +3.41 with the tightest cycle-length scatter of any GA (4.8 EFPD), and the CPGA and the reference GA are tied.

Table 17 compiles the mean best F_ref of the four GAs by generation, which the tool's fitness-versus-generation output must match within the scatter.

**Table 17.** Mean best F_ref by generation (10 seeds).

| GA | 0 | 10 | 20 | 25 | 30 | 40 | 50 | 60 | 75 |
|---|---|---|---|---|---|---|---|---|---|
| Reference GA | 796.965 | 798.403 | 798.774 | 798.794 | 798.828 | 798.944 | 798.970 | 799.134 | 799.236 |
| CPGA | 797.940 | 798.769 | 798.889 | 798.946 | 798.954 | 799.124 | 799.137 | 799.152 | 799.234 |
| SSGA | 796.965 | 798.883 | 799.205 | 799.305 | 799.352 | 799.579 | 799.690 | 799.782 | 799.796 |
| SPECPGA | 797.057 | 798.501 | 798.824 | 799.054 | 799.498 | 799.688 | 799.702 | 799.886 | 800.053 |

The SSGA row of Table 17 is the fitness elite's F_ref; its reported design (the most appealing of the 10 fittest) averages 799.651.  The reference GA and the SSGA start from the same generation 0 because they share the genome and the seeds.

Table 18 compiles the SSGA parameter study (`results/ssga-bwr/comparison/comparison.txt`), which demonstrates the effect of the SS parameters at specific values.

**Table 18.** SSGA parameter sets (10 seeds; Welch t of F_ref against the reference GA).

| SS setting | Parameters changed from Tables 5 and 9 | F_ref | EFPD | Cost (M$) | M$ per 100 EFPD | t |
|---|---|---|---|---|---|---|
| Elite mating only | `k_mate = 1`, `top_k_elite = top_k_final = 1` (no appeal effect) | 799.722 ± 0.272 | 510.7 ± 27.7 | 25.54 | 5.011 | +3.96 |
| Cost appeal | `cost` in the appeal instead of `cost_per_efpd` | 799.403 ± 0.385 | 484.1 ± 37.8 | 25.07 | 5.196 | +1.11 |
| Strong cost appeal | as cost appeal, with `p_elite = 0.4`, `k_mate = 5`, `rest_k = 2` | 798.718 ± 0.623 | 423.4 ± 41.5 | 24.24 | 5.771 | −2.40 |
| Cost-per-energy appeal (default) | none | 799.651 ± 0.267 | 521.7 ± 4.8 | 25.79 | 4.944 | +3.41 |

Every row of Table 18 is a parameter set of the tool (the settings come from `benchmarks/run_ssga.py`), so the tool can reproduce each of them.  Table 18 shows that the appeal measure matters more than the strength of the preference: a stronger preference for cheap fuel shortens the cycles and lowers F_ref, while the cost-per-energy appeal keeps the cycle length and gives the lowest cost per unit of energy.

Table 19 compiles the AFGA comparison (`results/afga/comparison/comparison.txt`, 5 seeds).  The AFGA was compared on 5 seeds only, because Pete stopped the AFGA work after the first results.

**Table 19.** Five-seed AFGA comparison (seeds 0 to 4).

| GA | F_ref | F_AF | PBPR | SDM | EFPD | Cost (M$) | Designs meeting PBPR ≤ 1 and SDM ≥ 0.01 |
|---|---|---|---|---|---|---|---|
| Reference GA | 799.170 ± 0.282 | 799.444 | 0.9967 | 0.0387 | 467.0 | 25.4 | 3 of 5 |
| CPGA (revision 2) | 799.106 ± 0.519 | 799.375 | 1.0236 | 0.0416 | 500.8 | 25.4 | 2 of 5 |
| AFGA (`af`) | 799.048 ± 0.426 | 799.353 | 0.9926 | 0.0448 | 447.9 | 24.6 | 5 of 5 |

Table 19 shows that the AFGA's best design met both limits in all five seeds, against 3 of 5 for the reference GA, but the difference is within the seed scatter.  The CPGA row of Table 19 predates the never-silent mutation (revision 2); the tool's `cp` preset reproduces revision 3, and `cp.mutation = gaussian` reproduces revision 2.

Table 20 lists the run time of one seed, which sets the cost of the new runs.

**Table 20.** Wall time of one 75 x 75 seed on one core (240-bundle core, measured), and the estimate for the larger cores from the cost of one population evaluation.

| GA | 240 core, measured (s) | 560 core, estimated (min) | 764 core, estimated (min) |
|---|---|---|---|
| Reference GA, AFGA, SSGA | 63–81 | about 5 | about 7 to 8 |
| CPGA | 93–95 | about 6 | about 9 to 10 |
| SPECPGA | 118–127 | about 8 | about 12 to 13 |

### 10.3 New Results the Report Must Add

Pete asked (2026-12-08) that every consistent and viable combination be included and tested.  The report must add:

1. The statistical reproduction of Section 9.1 for every preset.
2. Every valid combination (Table 2, rows 1 to 12) with default parameters on the 240-bundle core, 10 seeds each (the five verified ones come from item 1), in the form of Table 16, with the seven new combinations flagged as first results.
3. Every valid combination on the 560- and 764-bundle cores with default parameters.  At the estimated run times, 10 seeds of all 12 combinations on both cores would take about 32 hours of computing on one core.  The developers propose 5 seeds per combination on the larger cores (about 21 hours on one core with the extra seeds below, or about 5 to 6 hours on four), with 10 seeds for `ref`, `cp+spe` and `cp+ss+spe`, so that each larger core has a 10-seed comparison of the baseline, the strongest variant to date and Pete's combination.
4. Parameter-set demonstrations on the 240-bundle core, 10 seeds each, for `cp+ss+spe`: (a) `fom.pbpr.states = worst`; (b) the fresh slice first (`stages = [["fresh"], ["move", "fresh", "dmax"]]`); (c) `ss.top_k_elite` = 3; and, for `ref` and `cp`, (d) both heuristics off.

## 11. Future Work: SPE on the Reference Genome

Pete decided (2026-12-08) that SPE is not compatible with the reference genome as built and reserved it for future work.  The developers record their analysis here so that the work can start from it.

The reference genome has four parts: the Region 3 batch genes (which locations get fresh, once- or twice-burned fuel), the fresh-type genes (which design each fresh location gets), and the once- and twice-burned permutations (which burned bundle goes to each burned location).  At first sight, these give natural slices: a shuffle slice (the two permutations), a loading slice (the fresh-type genes) and a batch slice (the batch genes).  However, three features of the reference genome stand in the way:

1. **The batch map is repaired from the genome itself.**  The decoder changes the batch genes once, against the genome's own equilibrium counts, so that once ≤ fresh and twice ≤ once.  Therefore, freezing the batch genes at a default does not freeze the batch map: a change in another part can still change the repaired map.  A slice would need either a frozen repaired map shared by every individual, or a repair that leaves frozen genes alone.
2. **The meaning of the shuffle and fresh-type genes depends on the batch map.**  The permutations are padded to the largest possible supply, and a label larger than the cycle's supply is skipped; the fresh-type genes are read in scan order over whichever locations are fresh.  Therefore, the same permutation gene puts a different bundle in a different location when the batch map changes, so a slice of the permutations has no fixed phenotype unless the batch map is frozen first.  This is the same locality problem that motivated the CPGA.
3. **Crossover mixes all four parts at once.**  Region crossover swaps whole control cells across every part, with a duplicate-label swap in the permutations.  Slicing would need crossover restricted to the open parts, and the duplicate-label swap would have to keep the closed parts valid.

A workable design would therefore slice in the order batch map, then shuffle, then fresh types.  The first stage opens only the batch genes, with one default shuffle and fresh-type assignment (for example, the reference pattern's), and selects a batch map; the first debut freezes the repaired map for the rest of the run and opens the permutations; and the second debut opens the fresh types.  In this order, every later slice acts on a fixed set of locations, which gives each frozen part a fixed meaning.  However, freezing the batch map at the first debut would remove the batch map from the search for the rest of the run, which is a larger change to the GA than the CP slice is.  The developers recommend revisiting this only if SPE on the CP genome keeps its lead once the thermal limit is enforced (Section 10.3, item 4a).

## 12. Pete's Decisions on Revision 1 (2026-12-08)

1. SPE on the reference genome: not compatible as built; reserved for future work, with the analysis recorded in Section 11.
2. SS with SPE at the debut: keep both elites.
3. Worst-state PBPR option: include it, off by default (Section 5.2).
4. Verification standard: a statistical match, with figures of merit compared over several seeds within the expected variance (Section 9.1).
5. New-combination runs: every consistent and viable combination is included and tested (Section 10.3).

Pete also asked for the changes listed in the status line at the top of this document.

## 13. Plan

1. **Spec approval** (this revision).
2. **Quick-dev:** build the package, the figures-of-merit table, the heuristic switches, the fuel-type generalization, the validation and the unified loop; reproduce every preset statistically on the 240-bundle core; run the short tests on all three cores; run `cp+ss+spe` for 10 seeds on the 240-bundle core; independent check; short verdict report.
3. **Dev-team, lean/fast track:** harden the code and tests, run Section 10.3, and write the user guide, the programmer's manual (with one source-listing appendix per module, with line numbers, cross-referenced from the sections) and the verification and performance report, all in Pete's voice.  The work is delivered as one pull request.

## 14. Questions for Pete

The developers propose the answers in brackets and can build on them while Pete decides.

1. **Seeds on the larger cores** [5 seeds per combination, 10 for `ref`, `cp+spe` and `cp+ss+spe`]: or 10 seeds for every combination (about 32 hours of computing on one core, or about 8 hours on four)?
2. **Frozen shuffle when the fresh slice goes first** [`shared`: one random shuffle per seed, the same for every individual]: or `zero`?
