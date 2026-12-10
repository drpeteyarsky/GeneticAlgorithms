# Specification: A Configurable Genetic Algorithm Tool for the Toy BWR Model (gatool)

Status: revision 3, confirmed by Pete (2026-12-09, decisions #15 to #17). Revision 2 was approved by Pete (2026-12-08). Revision 1 was the first draft.  Revision 2 adds Pete's changes of 2026-12-08: the 560- and 764-bundle cores are in scope and in the tests (Section 8); the fitness and the sexual appeal are built from one table of figures of merit, in which each figure has its own role, weights and form, linear or asymmetric (Section 5.2); the checkerboard and twice-burned periphery heuristics can be switched off (Section 5.3); the SS pickiness parameters are split (Section 5.6); the SPE slice order is configurable (Section 5.7); fuel types are generalized (Section 6); and Pete's answers to the five questions of revision 1 are recorded (Section 12).  After approval, the tool goes through quick-dev (prototype and independent check) and then the dev-team lean/fast track (hardening, tests and documentation).  Revision 3 adds the per-problem choice of fresh fuel types (Section 6.2), fuel data read from the data file and recorded (Section 6.3), the CP genome's assembly loading gene, with revision 2's gene kept for the `cpga` and `specpga` presets (Section 6.4), the default frozen SPE design under a selection (Table 10), the batch-map repair rule used when the twice-burned periphery is off (Section 5.3), resumable runs (Section 8.4), per-type fresh counts in every output (Section 8.2), flags on extrapolated cycle lengths (Section 8.2) and the stated feasibility criterion (Section 8.2).

## 1. Summary

The purpose of the current work is to specify one tool, called `gatool`, that configures and runs every genetic algorithm (GA) variant the developers have built for the toy boiling water reactor (BWR) model, on the 240-, 560- and 764-bundle cores, and that combines the variants where their ideas are compatible.  The five variants are the reference GA after Mueterthies et al., the correlated phenotype GA (CPGA), the asymmetric fitness GA (AFGA), the sexual-selection GA (SSGA) and the slicing with punctuated equilibrium CPGA (SPECPGA).  Today each variant has its own module and its own run script in `ssga/` and `benchmarks/`, and two of the variants (the SSGA and the SPECPGA) copy the generation loop of the variant they build on.  Therefore, a combination such as CP + SS + SPE, which Pete asked for, cannot be run without writing a sixth module.

The tool treats each variant as a choice along one of four independent axes: the genome (reference or CP), the fitness form (linear or AF), the mating (roulette or SS) and the schedule (single stage or SPE).  A run is one choice on each axis, so the five existing variants are five of the 16 possible combinations.  Twelve combinations are valid; the four that put the SPE schedule on the reference genome are rejected in this version, and Section 11 records how the reference genome could be sliced in future work.  Every figure of merit that the model reports (criticality, peak bundle power ratio, shutdown margin, cycle length, fresh-fuel cost and cost per unit of energy) is listed once, with its role (fitness, appeal, both or reported only), its weight and its form, so that the reference fitness, the AF fitness and the SS split between fitness and appeal are all settings of one table.  Every parameter has a default equal to the value the existing variant uses, and every run records the full resolved configuration, the toy model identifier and whether that combination has been verified.

The tool uses the toy model package `toybwr` and does not change it.  The tool reads the fuel types, the core size and the limits from the model's data file, so that a later `toybwr` release with more fuel types needs no change to the tool (Section 6).

## 2. Scope

### 2.1 In Scope

1. A Python package `gatool` with a command line (`python -m gatool`) and a Python interface (`gatool.run(config)`).
2. One generation loop that takes four plug-in components (genome, fitness, mating, schedule) and the shared settings (population, generations, crossover and mutation probabilities, elitism, hall of fame, equilibrium cycles).
3. The 240-, 560- and 764-bundle cores of `toybwr`, any later data file that `toybwr` accepts and whose default model has a reference pattern (Section 5.1), and any choice of fresh fuel types from the data file (Section 6.2).
4. A configuration file (TOML) with every parameter and its default, plus command-line overrides.
5. Validation before any run: incompatible combinations and out-of-range or misplaced parameters are rejected with all errors listed at once.
6. Run outputs with full provenance, a multi-seed summary, and a comparison command that refuses to mix toy model identifiers.
7. Verification: the five presets reproduce the stored 240-core results within the seed-to-seed scatter (Section 9.1).
8. Documentation: a user guide, a programmer's manual with source-listing appendices, and a verification and performance report that compiles the project's results to date and adds results for every valid combination on every core (Section 10).

### 2.2 Out of Scope

1. Changes to the toy model (`toybwr`), its data files or its released identifier.  Where the tool would be simpler with more data in the model's data file (for example, numeric fuel-type descriptors, Section 6), the developers list it as a request for a later `toybwr` release, and the tool works without it.  Status note (2026-12-10): `toybwr` 2.1.0 data files carry numeric fuel-type descriptors, and `toybwr` 2.2.0 data files also carry the assembly loadings (Section 6.3).
2. Changes to the behavior of the existing modules `ssga/reference_ga.py`, `ssga/cpga.py`, `ssga/afga.py`, `ssga/ssga_bwr.py` and `ssga/specpga.py`.  Additive changes are allowed where the tool needs them (an optional fitness argument for the CPGA evaluator, the heuristic switches of Section 5.3, per-core normalizations and fuel-type descriptors), each with a default that leaves the module's stored results unchanged, which the existing tests must still confirm.
3. SPE on the reference genome, which Pete reserved for future work (Section 11).

## 3. The Four Axes

Table 1 lists the axes and what each choice changes.  Each existing variant changes exactly one axis relative to the reference GA, except the SPECPGA, which changes two (genome and schedule).

**Table 1.** Axes and choices.

| Axis | Choice | Token | What it sets | Source |
|---|---|---|---|---|
| Genome | Reference | (none) | Four-part loading-pattern genome (Region 3 batch genes, fresh-type genes, once- and twice-burned permutations), fixed batch map, region crossover with two-point crossover on the fresh types, one of six mutation moves, cycle 1 from the data-file inventory | `ssga/reference_ga.py` |
| Genome | Correlated phenotype | `cp` | One gene per quarter-core location: (Δr, Δθ, two fresh-design values: the assembly U-235 and Gd2O3 loadings, or revision 2's enrichment and Gd-rod count in the `cpga` and `specpga` presets; Section 6.4), plus D_max; snap and write-back decoder, blend crossover, never-silent mutation, cycle 1 from the reference pattern | `ssga/cpga.py`, spec revision 3 |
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

**Table 3.** `[run]`, `[fuel]` and `[ga]`.

| Parameter | Default | Range | Meaning |
|---|---|---|---|
| `run.variant` | `ref` | Table 2 rows 1–12, or a preset name | Combination of concepts |
| `run.seeds` | `[0, 1, ..., 9]` (10 seeds) | non-negative integers | One independent run per seed (Pete's choice: 10 by default, configurable) |
| `run.workers` | 1 | ≥ 1 | Seeds run in parallel processes; results do not depend on the worker count |
| `run.out` | `runs/<variant>-<core>-<date>` | path | Output folder |
| `run.core` | 240 | 240, 560, 764 | Core size; picks `toybwr`'s released data file for that core |
| `run.data` | (from `run.core`) | path | Any other data file that `toybwr` accepts; overrides `run.core`; the model identifier is recorded |
| `fuel.fresh_types` | none (the default problem) | `"all"`, or a non-empty list of fuel-type names of the data file, each named once | The fresh fuel types available for this problem. Passed to `toybwr` as `ToyBWR(path, fresh_types=...)`. With none, the problem is the data file's own (fresh types A and B on the released files) |
| `ga.pop_size` | 75 | ≥ 4 | Designs per generation |
| `ga.n_gen` | 75 | ≥ 1 | Generations after generation 0 (the slices are included with SPE) |
| `ga.p_cross` | 0.8 | [0, 1] | Probability that a pair is crossed (else copied) |
| `ga.p_mut` | 0.2 | [0, 1] | Probability that a child is mutated |
| `ga.n_elite` | 1 | 1 ≤ n_elite < pop_size | Fittest designs copied unchanged (SS adds its appeal elite on top) |
| `ga.n_hof` | 5 | ≥ 1 | Hall-of-fame size |
| `ga.n_cycles` | 8 | ≥ 2 | Equilibrium cycles; the last one is scored |

Command line: `--fresh-types all` or `--fresh-types E45G4,E46G4` (comma-separated names) sets `fuel.fresh_types`.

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

Both genomes take the regions from one layout object (`Layout.region`), so each switch is one change to the region map that the decoders already read.

**The batch-map repair with the periphery off.** The reference genome's fixed batch map is repaired once, against the map's own counts, by these rules in order, until no rule applies (nf, n1, n2 = the map's fresh, once- and twice-burned counts):
1. if n2 > n1: the last Region 3 twice-burned location in scan order becomes once-burned (or, if Region 3 has none, the last Region 3 fresh location becomes once-burned);
2. else if n1 > nf: the last Region 3 once-burned location becomes fresh;
3. else if n1 is larger than the cycle-1 once-burned supply: the last Region 3 once-burned location becomes fresh; else if n2 is larger than the cycle-1 twice-burned supply: the last Region 3 twice-burned location becomes once-burned.

Rules 1 and 2 are the reference GA's. Rule 3 is new in the tool. With the periphery on, it does not fire: the developers' analysis in `ssga/reference_ga.py` is that rules 1 and 2 with the fixed Region 2 already keep n1 and n2 within the supply, and the presets reproduce the stored runs bit for bit with the rule in place. (The test plan adds a direct check: random maps with the periphery on, on every core, never trigger rule 3.) With the periphery off, a random map can ask for more burned bundles than cycle 1 has: on the 240-bundle core, 106 of 2000 random reference-genome maps (5.3%) needed up to 30 once-burned bundles against the 24 in stock, and cycle 1 could not be loaded. Rule 3 moves the excess to the next younger batch, in the same scan order as rules 1 and 2, so the map stays as close as possible to the genome. Without the periphery, the rule of at least 12 once-burned bundles no longer holds, and the map still has once ≤ fresh and twice ≤ once.

The user guide shows the rule with a worked example, and the verification report gives how often it fires in the runs with the periphery off (Section 10.3, item 4d).

### 5.4 Reference Genome

**Table 7.** `[ref]` (with the reference genome).

| Parameter | Default | Meaning |
|---|---|---|
| `ref.relax` | false | Yarsky–Bielen exposure under-relaxation (use only if period doubling is seen) |
| Padding, batch-map repair (rules 1 to 3 of Section 5.3), six mutation moves with equal probability | fixed | As in `ssga/reference_ga.py` |

### 5.5 CP Genome

**Table 8.** `[cp]` (with `cp`).

| Parameter | Default | Meaning |
|---|---|---|
| `cp.mutation` | `never_silent` | `never_silent` (CPGA revision 3) or `gaussian` (CPGA revisions 1 and 2) |
| `cp.sig_dr` | 1.0 pitch | Mutation standard deviation of Δr |
| `cp.sig_dth` | 15° | Mutation standard deviation of Δθ |
| `cp.fresh_gene` | `loading` [D17] | The CP fresh gene (Section 6.4, items 1 and 2): `loading` (the assembly U-235 and Gd2O3 loadings, kg/m, with the even first-generation draw) or `enrichment_gd` (revision 2's enrichment and Gd-rod gene; only without a selection, E17) |
| `cp.sig_fresh` | 0.25 | Mutation standard deviation of each of the two fresh-design values, as a share of its range (Section 6.4, items 3 and 4) |
| `cp.sig_dmax` | 0.5 pitch | Mutation standard deviation of D_max |
| `cp.mut_draws` | 20 | Never-silent mutation: draws per part |
| `cp.mut_parts` | 10 | Never-silent mutation: parts tried |
| `cp.dmax` | 2.0 pitches | Starting (and, when frozen, fixed) D_max |
| `cp.freeze_dmax` | true | Freeze D_max (without `spe`; with `spe` the stage schedule decides, E5) |
| `cp.dr_init` | 3.0 pitches | Initial Δr drawn from [−3, +3] |
| Move bounds, repair guards | fixed | As in `ssga/cpga.py` |

The fresh-design part of each gene, its bounds and its scale follow Section 6.4.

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
| `spe.frozen_design` | the first pickable fresh type of the problem in data-file order (A on the default problem of every released file) | Fresh design the closed fresh genes point at. A named design must be a fresh type of the problem (E12 (d) if it is not in the data file, E15 if it is but is not selected); if it is not pickable (Section 6.4, item 7), W6 says so and names the type loaded instead |
| `spe.frozen_move` | `shared` | Closed move genes: `shared` (one random shuffle drawn per seed, the same for every individual) or `zero` (every bundle targets its own location before the snap) |
| `spe.debut_mode` | `mutated` | `mutated` (the elite with every gene mutated, never silently, Pete's rule) or `random` |
| `spe.debut_parent` | `fitness_elite` | With `ss` only: newcomers built from the fitness elite, or `both` (half from each elite); both elites are always kept |

The default is resolved after the selection and the gene, so a selection without A never fails on the default, and the default is always a design the snap can load. `python -m gatool check` prints the resolved value. The default does not count as a change from the preset (W3).

For example, `stages = [["fresh"], ["move", "fresh"], ["move", "fresh", "dmax"]]` with `debuts = [20, 45]` slices on the fresh designs first, adds the shuffle at generation 20 and frees D_max at generation 45.

The `frozen_move` setting is new, because the SPECPGA never closes the move genes.  When the fresh genes are sliced first, the shuffle must be fixed for the slice to act only on the fresh designs.  Pete chose `shared` (2026-12-08), because a shared shuffle fixes which locations are fresh, so the fresh slice optimizes only which design goes where.  The `zero` option is simpler to describe but loads most bundles back into their own locations, which the decoder then repairs heavily.  The developers will report in quick-dev how many repairs each option triggers.

### 5.8 Presets

**Table 11.** Presets and the configurations they stand for.

| Preset | Variant | Changes from the defaults |
|---|---|---|
| `reference` | `ref` | none |
| `cpga` | `cp` | `cp.fresh_gene = "enrichment_gd"` |
| `afga` | `af` | Table 5, `af` row |
| `ssga` | `ss` | Table 5, `ss` row |
| `specpga` | `cp+spe` | `cp.fresh_gene = "enrichment_gd"` |

A preset may be combined with overrides, for example `--preset ssga --set ss.top_k_elite=5`; the run is then tagged as differing from the verified configuration (W3).

## 6. Fuel Types and Future Model Releases

### 6.1 Generalizing Fuel Types A and B

Pete's next planned `toybwr` update adds fuel types.  Therefore, the tool must not name a fuel type anywhere except as a validated default, and every place in the existing code that assumes the two types A and B must be generalized.  The developers checked this by building the model and both genomes from a copy of the 240-core data file with a third fuel type added: the toy model and the reference genome ran with no change, and the CP genome failed with `KeyError('C')`.

Status note (2026-12-10): the paragraph above describes revision 2's starting point.  Pete's planned update came as `toybwr` 2.1.0, with 42 fuel types and per-problem selections, and `toybwr` 2.2.0 adds the assembly loadings.  Table 12's 'In the tool' column and Sections 6.2 to 6.4 give the rules that replace the assumption of the two types A and B.

**Table 12.** Places that assume fuel types A and B, and the generalization.

| Place | Today | In the tool |
|---|---|---|
| `ssga/cpga.py:59` `DESIGN_UD` | Enrichment and Gd-rod count of A and B, typed in the code (the data file holds them only in the type's label text) (status note, 2026-12-10: `toybwr` 2.1.0 and later data files hold them as numbers, Section 6.3, item 1) | Each fresh type's two gene values: its assembly loadings (Section 6.3, items 2 to 4) or, for the old gene, its enrichment and Gd-rod count (Section 6.4, item 10) |
| `ssga/cpga.py:51–52` `U_B`, `D_B` | Fresh-gene bounds = the B-to-A range of enrichment and Gd | The gene's bounds (Section 6.4, item 3): over every fuel type of the data file for the loading gene; revision 2's bounds for the old gene |
| `ssga/cpga.py:134` `snap_design` | Nearest of A or B in the scaled (U, Gd) plane, ties to the cheaper | The snap of Section 6.4, item 5 |
| `ssga/cpga.py:461` never-silent fresh step | Switches to the nearest other design (A ↔ B) | The step of Section 6.4, item 6 |
| `n_A`, `n_B` in the CPGA, reference GA and SPECPGA results | Two fixed counts | One count per fresh type of the problem (`n_fresh_by_type`), Section 8.2 |
| `ssga/specpga.py:33` `DEFAULT_DESIGN = "A"` | Fixed | `spe.frozen_design` (Table 10, revision 3) |
| Reference genome fresh-type genes and the "change fresh type" move | Integer in [0, number of types), uniform choice among the other types | Section 6.4, items 12 and 13. Without a selection this is unchanged |
| Fresh-fuel cost, cycle-1 inventory types | From the data file | Already general; kept |

**Table 13.** `[fuel.<type>]`: the tool's own fuel table. It supplies descriptor values that the data file lacks (Section 6.3, item 1); where both give a descriptor for the same type and key, they must be equal (E12 (b)). [D15] It supplies assembly loadings for any type of the data file (Section 6.3, item 3): a loading in the table is used, and where it replaces a different value of the data file the tool warns (W7). Its keys are the data file's names: `enrichment_wt_pct`, `gd2o3_wt_pct`, `n_gd_rods`, `u235_kg_per_m` and `gd2o3_kg_per_m` (the last two as in toybwr 2.2.0). Any other key is an unknown parameter (E6). Its default rows give revision 2's A and B descriptors and no loadings; the user may add rows and keys.

| Type | `enrichment_wt_pct` | `n_gd_rods` |
|---|---|---|
| A | 4.2 | 8 |
| B | 3.6 | 5 |

Revision 2 called these two descriptors `u235_wt` and `n_gd`; revision 3 uses the data file's names so that the cross-check (and, for loadings, the override) compares like with like. The old names are refused (E6) with a message that gives the new ones. A `[fuel.<type>]` table that the user gives for a type that is not in the data file is an unknown parameter (E6); a default row for such a type is ignored.

The CP fresh gene does not depend on the descriptors a library uses: it is the assembly loading (Section 6.4). A later library with other or more descriptors needs no change to the tool; the tool records the three descriptor keys of Section 6.3, item 1.

A test with a synthetic three- or four-type data file, made in the test folder from the 240-core file, must show that every valid combination builds, runs a few generations and reports one count per type (Section 8.3).

### 6.2 A Choice of Fresh Fuel Types for One Problem

The user chooses, per problem, which fuel types may be loaded fresh (`fuel.fresh_types`, Table 3). The tool passes the choice to `toybwr` unchanged, so the toy model builds the problem's inventory, its depletion window and its identifier.

1. **What changes with a selection.** Only the fresh fuel. Both genomes load fresh fuel only from the fresh types of the problem (Section 6.4). Burned fuel (the once- and twice-burned inventory) is the data file's, as without a selection.
2. **What comes from the default model.** With a selection, `toybwr` has no reference pattern (2.1.0 sets it to None, because the reference loading names the default problem's candidates). Therefore, the tool builds the default model `ToyBWR(path)` as well and takes from it, unchanged by the selection: (a) the regions (Region 0 to 3, Section 5.3); (b) the CP genome's reference state: cycle 1 is the reference pattern depleted on the default model, and its end-of-cycle exposures and k-inf give the snap order and the burned fuel that enters cycle 2; (c) the per-core normalizations of Section 5.2 (the reference cost is the cost of the default model's reference pattern; the target is the data file's `target_EFPD`). So the snap order, the regions and F_ref's scale do not depend on the selection.
3. **The model identifier.** `toybwr` adds a selection part (`.types.<12 hex>`) to the identifier of a problem with a selection. Each run file records it. Because results from different identifiers are never mixed (Section 8.2, item 3), a run with a selection is never compared with a run of the default problem or of another selection, even on the same core.
4. **Without a selection** the tool builds one model, `ToyBWR(path)`, and behaves exactly as in revision 2. A list given explicitly is a selection, even `["A", "B"]`: `toybwr` then gives each named type the data file's full fresh count (twice the default problem's fresh candidates) and an identifier with a selection part, so such a run is a different problem from the default one, with no stored results (W1).
5. **The verified status.** A run with a selection has no stored results (W1), and `fuel.fresh_types` set is a change from the preset (W3).
6. **The depletion window follows the problem.** `toybwr` sets the depletion window of each problem, and the tool reads it from the model (Section 8.2, item 1). At toybwr 2.1.0, a selection that holds at least one library type depletes 11 steps instead of the data file's 7, so its depletion window ends at 1076.09 EFPD instead of 684.78 EFPD (Section 8.5 covers cycle lengths past the window); the default problem and a selection of A and B only keep 7 steps. Each evaluation under an 11-step window costs up to about 1.5 times as much.

### 6.3 Fuel Data: Descriptors and Assembly Loadings

1. **Descriptors are read and recorded, never dropped.** [D11, D13] The descriptors are exactly the three descriptor keys of a fuel-type record in the data file, `enrichment_wt_pct`, `gd2o3_wt_pct` and `n_gd_rods` (toybwr 2.1.0 and later), in that order. No other key of a record is a descriptor; for example its cost and its k-inf curve parameters are not. For each fresh type of the problem, each descriptor's value comes from the data file when it gives a number, and otherwise from `[fuel.<type>]` (Table 13). A value that neither gives is shown as missing; that is not an error. Descriptors set no gene, except the old gene of the `cpga` and `specpga` presets (Section 6.4, item 10).
2. **Assembly loadings.** [D13] A fuel type's assembly loading is two numbers: the mass of U-235 and the mass of Gd2O3 in one assembly per metre of active height, in kg/m (`u235_kg_per_m` and `gd2o3_kg_per_m`). They describe the assembly as a whole: in Pete's words, 'there might be higher Gd loading in fewer rods that yields a similar Gd amount to an assembly with lower Gd loading but more Gd rods'. In the toybwr 2.2.0 data files, U-235 spans 1.70 to 2.31 kg/m and Gd2O3 0 to 0.61 kg/m over the 42 types; type A has 1.98 and 0.25 kg/m, type B 1.70 and 0.11 kg/m.
3. **Where loadings come from.** [D15] From the data file: a toybwr 2.2.0 data file stores both loadings in every fuel-type record, and the tool reads them through `ToyBWR.fuel_loadings()`. A data file of an earlier version has none. And from `[fuel.<type>]` (Table 13), which may give either loading for any type of the data file. The table's value is used: it fills a loading that the data file lacks, and it replaces the data file's value where both give one. Where it replaces a different value, the tool warns (W7), naming the type, the loading, both values and that the table's value is used. `check` and the run file record the source of each loading ("data file" or "table"). A loading the table gives that equals the data file's value changes nothing and gives no warning. Descriptors keep the stricter rule of item 1: where the data file and the table both give a descriptor, they must be equal (E12 (b)).
4. **Which types need loadings.** With the loading gene, every fuel type of the data file needs both loadings, after item 3, because the gene's scale covers the whole library (Section 6.4, item 3); a type without them is an error (E12 (a)), and the message names every such type. With a data file of toybwr 2.0.0 or 2.1.0 (also when toybwr 2.2.0 reads it), the loading gene therefore runs only if `[fuel.<type>]` gives both loadings for every type of the data file. The old gene and the reference genome need no loadings, so they run on any of these data files.
5. **Values.** A descriptor or loading that is neither a number nor null (for example text, or true or false), and a negative loading, are errors (E12 (e)). A loading of zero is allowed: the library's types without Gd have a Gd2O3 loading of 0.
6. **Shown, never silent.** `python -m gatool check` prints, for each fresh type of the problem, its descriptors and its loadings with the source of each value (data file, table, or missing), and, with `cp`, the gene in use with the names, values and bounds of its two numbers, and any W6 or W7 warning (Section 6.4, item 7; item 3). Every run file records the same in the resolved configuration.

### 6.4 The Fresh Genes

**CP genome.**
1. **Two genes per fresh location.** The fresh part of each CP gene is two numbers. `cp.fresh_gene` (Table 8) chooses which:
   - `loading` [D17] (the default for every `cp` configuration): the **loading gene**, the assembly's U-235 loading then its Gd2O3 loading, in kg/m (Section 6.3, item 2) [D13];
   - `enrichment_gd`: the **old gene**, revision 2's (`enrichment_wt_pct`, `n_gd_rods`) (item 10). The `cpga` and `specpga` presets set it (Table 11) [D13].
2. **Random numbers.** Both genes cross and mutate their two values exactly where revision 2 crosses and mutates its U and Gd values, the first value first. The old gene also draws them as revision 2 does, each value uniformly between its bounds. [D17] The loading gene draws differently wherever a gene's fresh values are drawn from scratch: in generation 0 when the fresh genes are open (every run without `spe`, and an SPE schedule whose first stage opens `fresh`), and for the newcomers of the SPE `random` debut. It does not draw from scratch in the `mutated` debut, which adds random steps to an elite's genes, nor where the fresh genes are closed (item 9). Where it draws, it takes for each gene (one per quarter-core location) one of the pickable fresh types of the problem (item 7), each equally likely, and sets the gene's two values exactly to that type's loadings (the even first-generation draw). It uses for this the same random numbers that revision 2's uniform draw uses for that gene's two values, so every later random number of the run is the same as with the uniform draw; this also holds when the problem has a single pickable type. The snap, the scale and the mutation steps are as in items 3 to 6. The run file needs no new entry for the draw: the types it draws among follow from the fresh types of the problem and W6 (item 7). Where the fresh genes are closed (SPE), they hold the frozen design's values (item 9), as before.
   **What generation 0 is** [D17]. Generation 0 is a set of random designs, made under the same rules as every later generation. The checkerboard (Region 0) and twice-burned periphery (Region 2) rules apply from generation 0 when they are on. The fresh fuel depends on the gene and on SPE:
   - with the loading gene and open fresh genes (every `cp` run without `spe`, and an SPE schedule whose first stage opens `fresh`), each fresh location's fuel type is drawn evenly from the pickable fresh types of the problem (item 7), and its two genes are set from that type's loadings;
   - where the first SPE stage keeps the fresh genes closed (`cp+spe` at the defaults), every fresh location holds `spe.frozen_design` (item 9);
   - the old gene, where the fresh genes are open (the `cpga` preset), draws its two values uniformly, as in revision 2.
   Burned bundles are not given an assigned or average burnup: their exposures come from depleting the common reference state, cycle by cycle, as in revision 2.
3. **Bounds and scale.** Each of the two values is drawn and clipped in [lo, hi], and for the snap and the never-silent step it is scaled to (x − lo) / (hi − lo), so both span [0, 1] whatever their unit. For the loading gene, lo and hi are the minimum and maximum of that loading over every fuel type of the data file, never over the selection [D13]: a selection, or a later type added to a problem, never changes what a gene value means. For the old gene they are revision 2's: the minimum and maximum over the fresh types of the problem (A and B). If every type of that set has the same value, the range is taken as 1, so that value scales nothing and decides no snap.
4. **Mutation.** The Gaussian step of each value has standard deviation `cp.sig_fresh` times its range (hi − lo), unchanged in meaning (Table 8).
5. **Snap.** A fresh location gets the fresh type of the problem nearest to its two gene values in the scaled space (Euclidean distance); for the loading gene this is the fresh type of the problem with the closest loadings [D13]. [D8] Ties go to the cheaper type (cost from the data file), then to the earlier type in data-file order; two distances tie only when the computed numbers are exactly equal, with no tolerance. The type's own two values are written back into the gene, as in revision 2.
6. **Never-silent step.** On a fresh location, the step switches it to the nearest other fresh type of the problem in the scaled space whose two values differ from those of the location's current type, so the loading changes at the first draw. [D8] Ties are broken as for the snap (item 5).
7. **Fresh types with the same values (W6).** [D13] When two or more fresh types of the problem have exactly the same two values of the gene in use, the snap (item 5) always loads the same one of them and can never load the others. The tool warns (W6) and names each type that can never be picked and the type picked in its place. The run goes on. The types the snap can load are the **pickable** fresh types. With `spe`, if the user names a `spe.frozen_design` that is not pickable, W6 also says so and names the type the closed fresh genes load instead (F-0065).
8. **One fresh type.** [D13] With one fresh type of the problem, or when every fresh type of the problem has the same two values (item 7), every fresh location gets that one type. The genes are kept: they are drawn, crossed, written back and recorded as usual. The fresh mutation is skipped: the mutation (never-silent or Gaussian) leaves the fresh gene group out, because it cannot change the loading. An SPE schedule whose first stage opens only `fresh` is therefore refused (E4). The SPE debut makes its random draws for the fresh genes as on a problem with more types (F-0065), so the random numbers stay the same; the drawn values snap to the one pickable type and are written back.
9. **Crossover, the SPE debut and the frozen design** act on the two values as revision 2 acts on (U, Gd), except the loading gene's draws from scratch (item 2). The closed fresh genes hold the two values of `spe.frozen_design`.
10. **The old gene, pinned.** [D13] The `enrichment_gd` gene is exactly revision 2's gene: two values, `enrichment_wt_pct` then `n_gd_rods`, whatever other descriptors the data file has (toybwr 2.2.0 gives A and B a `gd2o3_wt_pct`; the old gene does not use it). Its values come from the data file or from Table 13 (Section 6.3, item 1), so on the default problem A = (4.2, 8) and B = (3.6, 5) on toybwr 2.0.0 (from Table 13) and on 2.1.0 and 2.2.0 (from the data file). Its values, bounds, order and random draws are revision 2's. So the `cpga` preset gives revision 2's numbers wherever the default problem's evaluations are unchanged, and the `specpga` preset does so on toybwr 2.0.0 and 2.1.0. On toybwr 2.2.0, `specpga`'s runs change where they reach the old cap (Section 8.5), and `specpga` is verified by the statistical match of Section 9.1, item (c) [D16]. The developers test `cpga` bit for bit, between toybwr 2.0.0 and the frozen version at the freeze (Section 9.1, item (b)) and against the stored runs (technical specification, Section 9, test 10); their bit-for-bit regression test of `specpga` runs on toybwr 2.1.0 only (F-0111). Any configuration with `cp` may use the old gene, but only without a selection (E17): it is kept for the presets' default problem, and on a selection the questions of missing or one-value descriptors would come back. Each fresh type of the problem needs both of its values (E12 (a)).
11. **The run file** records each gene's two values under their names, and each fresh location's type by name (Section 8.2, item 1).

**Reference genome.** It uses no descriptors and no loadings.

12. **Fresh-type genes.** Each fresh-type gene is an integer in [0, number of fresh types of the problem), naming a fresh type of the problem in data-file order. The 'change fresh type' move chooses uniformly among the other fresh types of the problem. On the default problem this is revision 2's rule, with the same random draws.
13. **One fresh type.** [D13] With a single fresh type of the problem, every fresh-type gene is 0 and is kept. The 'change fresh type' move is skipped: when the mutation draws it, it draws again, uniformly among the other five moves. This changes the random numbers only for problems with one fresh type; the default problem (two types) keeps its draws.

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
| E8 | A data file that `toybwr` cannot load (the message gives `toybwr`'s own text), a default model with no reference pattern, or a default model whose reference pattern has no 4 x 4 central fresh/once-burned checkerboard while `heuristics.checkerboard` is on. | The regions are taken from the reference pattern |
| E9 | The output folder holds a foreign or an unreadable seed result (Section 8.4, item 1): a `run_seed<k>.json` with a different configuration hash or a different model identifier, or one that cannot be read. The tool changes nothing in the folder. | Results from different configurations are never mixed in one folder |
| E10 | `ss` with no figure in the appeal | SS needs an appeal |
| E11 | The asymmetric form on a figure with no limit (`k`, `eoc`, `cost`, `cost_per_efpd`) | The log form is defined on the margin to a limit |
| E12 | (a) With `cp`, a value the gene in use needs is missing after Section 6.3: with the loading gene, a fuel type of the data file without both loadings; with the old gene, a fresh type of the problem without `enrichment_wt_pct` or `n_gd_rods`. The message names the types and, for loadings, says that toybwr 2.2.0 data files carry them and that `[fuel.<type>]` can give them. (b) A `[fuel.<type>]` descriptor differs from the data file's value for the same type and key ([D15]: a loading that differs is W7, not an error). (d) With `spe`, `spe.frozen_design` is not a fuel type of the data file. (e) A descriptor or loading that is neither a number nor null, or a negative loading | The CP genome needs both gene values for every type its scale and its snap use; the two sources of descriptors must agree |
| E13 | `fuel.fresh_types` names a type that is not in the data file, names a type twice, or is neither `"all"` nor a list of names | The selection must name fuel types the model knows; the message lists every type the data file defines |
| E14 | `fuel.fresh_types` is an empty list | A problem needs at least one fresh type |
| E15 | With `spe`: `spe.frozen_design` is in the data file but is not a fresh type of the problem | The closed fresh genes must point at a design the problem may load |
| E16 | `fuel.fresh_types` is set, but the installed `toybwr` has no fresh-type selection (a version before 2.1.0) | The selection needs toybwr 2.1.0 or later |
| E17 | `cp.fresh_gene = "enrichment_gd"` with `fuel.fresh_types` set | The old gene is revision 2's gene on the default problem, kept so the presets stay exact (Section 6.4, item 10) |

Every one of E13 to E16 is found before any seed starts, listed with every other error, and stops the tool with exit code 2 (Section 7.1, unchanged).

E17, like E13 to E16, is found before any seed starts and listed with every other error (exit code 2). Letter (c) of E12 is no longer used: fresh types that the gene cannot tell apart now warn (W6) instead of stopping the run [D13].

### 7.3 Warnings

**Table 15.** Warnings (the run starts; the warning is printed and stored in every run file).

| Code | Condition |
|---|---|
| W1 | The combination has no stored results on this core (Table 2).  The stored results of `cp` and `cp+spe` were made with revision 2's gene, so a `cp` configuration with the loading gene has no stored results (W1). |
| W2 | A figure is in both the fitness and the appeal |
| W3 | Any parameter differs from its preset default, including `fom.pbpr.states = worst` and any heuristic switched off: results are not comparable with the verified baseline without a rerun of that baseline |
| W4 | Fewer than 5 seeds: the seed-to-seed scatter of F_ref (about 0.3 on the 240 core) is as large as most differences between GAs (Section 10.2) |
| W5 | `af` named in `run.variant` but every figure is linear, or the reverse; the tool names the run by the table, not by the token |
| W6 | With `cp`: two or more fresh types of the problem have the same two values of the gene in use, so the snap can never load some of them (Section 6.4, item 7). The warning names each type that can never be picked and the type picked in its place, and, with `spe`, a named `spe.frozen_design` that is one of them (F-0065) |
| W7 | [D15] A `[fuel.<type>]` loading differs from the data file's loading for the same type (Section 6.3, item 3). The warning names the type, the loading, both values, and says that the table's value is used |

No new warning is needed for a selection: W1 already says that the combination has no stored results under the run's identifier, and W3 already says that the configuration differs from the preset.

## 8. Interfaces, Outputs and Tests

### 8.1 Command Line, Configuration and Python

```
python -m gatool list                           # axes, presets, figures of merit, the 16 combinations and their status
python -m gatool check config.toml              # validate and print the resolved configuration
python -m gatool run config.toml                # run every seed of the configuration
python -m gatool run --variant cp+ss+spe --core 560 --seeds 0-4 --workers 4
python -m gatool run --preset ssga --set ss.top_k_elite=5 --seeds 0-9
python -m gatool run --variant cp --fresh-types E45G4,E46G4,E47G4 --core 560
python -m gatool compare runs/a runs/b ...      # comparison table, refuses mixed model identifiers
```

```toml
[run]
variant = "cp+ss+spe"
core = 240
seeds = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
workers = 4

[fuel]
fresh_types = ["E45G4", "E46G4", "E47G4"]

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

1. **Per seed:** `run_seed<k>.json` and `run_seed<k>.txt` with the resolved configuration, its hash, the toy model identifier, the core size, the `gatool` version, the git commit, the warnings, the reported design and the fittest design (genome, loading map, F_ref, selection fitness, appeal with SS, every figure of merit and term, PBPR, SDM, EFPD, cost, fresh count per type, settling residual, and a cycle-length flag), the hall of fame, and the history per generation (best and mean selection fitness, best F_ref, the feasibility count (the number of designs in the generation with no PBPR excess in any state up to the target and an SDM at or above SDM_min, that is, within both limits of Table 4), the stage and debut flag with SPE, the elite-pair count with SS).  `efpd_extrapolated` is true when the toy model extrapolated the design's cycle length past the end of its depletion window. The tool takes it, unchanged, from the toy model's own per-design flag `L_extrapolated` (toybwr 2.2.0 and later). A toybwr before 2.2.0 gives no such flag; the tool then sets it by the toy model's own condition for extrapolating: true when the hot all-rods-out k-eff at the last depletion state is at or above the critical target (F-0081). toybwr 2.0.0 and 2.1.0 extrapolate under exactly that condition (up to their old cap), and toybwr 2.2.0 sets `L_extrapolated` under it, so the flag means the same on every toybwr version and is counted on every version. The run file records the end of the depletion window in EFPD for the problem, as the model gives it: 684.78 EFPD (7 steps) on the default problem and on a selection of A and B only, and 1076.09 EFPD (11 steps) on a selection that holds a library type. The tool fixes no value, and toybwr 2.2.0 has no upper limit on the extrapolation, so there is no cap to record. How far a cycle length was extrapolated is the recorded cycle length minus the recorded end of the window.
2. **Per configuration:** `summary.json` and `summary.txt`, with the mean and standard deviation over seeds of every quantity in item 1, the count of designs over the PBPR limit and the wall time.
3. **Comparison:** `python -m gatool compare` writes a table in the form of `results/specpga/comparison/comparison.txt` (F_ref, EFPD, cost, PBPR, SDM, fresh count per type, cost per 100 EFPD, thermal-limit block, Welch t against the first configuration listed, mean best F_ref by generation) and a fitness-versus-generation figure.  It refuses to compare runs with different model identifiers (and therefore different cores) and marks runs with W3 warnings.  The summary and the compare table give, per configuration, how many reported designs have an extrapolated cycle length, and mark each such design in the per-seed lines.
4. **Failed seeds:** an error inside one seed's process is written to `run_seed<k>.error.txt` with its traceback; the other seeds go on; the summary covers the complete seeds; the tool ends with exit code 1 and names the failed seeds. A failed seed is partial, so the next run of the same command runs it again (Section 8.4).

**Fresh counts per type.**

- **Run files:** the reported and the fittest design each carry `n_fresh_by_type`, one count for every fresh type of the problem, in data-file order, zeros included; the counts sum to the design's fresh count. Burned-only types (for example A and B under a selection without them) are not listed.
- **Summary:** the mean, standard deviation, minimum and maximum over seeds of each type's count (`n_fresh_<type>`), one per fresh type of the problem.
- **Compare:** one column per fresh type, over every type that any listed configuration has, in order of first appearance; a configuration without that type shows 0.
- **Stored module runs** (`multiseed_summary.json` written by `benchmarks/run_*.py`, which give `n_A` and `n_B`): compare reads `n_fresh_by_type` if a row has it; otherwise every key `n_<name>` whose name begins with a capital letter is a per-type count. The counts must sum to the row's `n_fresh`; if they do not, compare stops with exit code 2 and names the folder and seed. So the stored A and B results compare as before, and a later stored run with other types needs no change to the tool.

### 8.3 Tests

1. **Validation:** one test for every error and warning of Section 7.
2. **Wiring:** a test that each parameter reaches the component it names (for example, changing `fom.sdm.w_plus` changes the selection fitness and not F_ref, and moving `sdm` to the appeal changes the appeal and removes the term from the selection fitness).
3. **Every core:** every valid combination (Table 2, rows 1 to 12) runs a short configuration (population 10, 3 generations, 2 cycles, with the SPE debut at generation 2) on the 240-, 560- and 764-bundle cores, and the run file carries that core's model identifier.
4. **Fuel library:** the same short runs on a synthetic three- and four-type data file (Section 6).
5. **Heuristics:** each heuristic switched off on each genome, on each core, gives a valid loading in every equilibrium cycle and changes only the locations it names.
6. **Determinism:** the same seed gives the same result with 1 and 4 workers.
7. **Reported design:** the SS reported design and the fittest design follow the rules of Section 4.2.
8. **Selection:** every valid combination runs the short configuration with a selection of library types on each core, with regions and reference state from the default model and the model's own depletion window; `["A", "B"]` given explicitly carries a selection part in its identifier; E13 to E17 each refused.
9. **Fuel data and genes:** on a toybwr 2.1.0 or later data file the three descriptors are read and recorded for every fresh type, no other key of a record becomes a descriptor, and a missing descriptor is shown, not refused; loadings come from the data file or `[fuel.<type>]`, a table loading that differs from the data file's is used and warns W7 with both values, a descriptor conflict is E12 (b), a type without loadings under the loading gene is E12 (a), and a data file of toybwr 2.1.0 read by toybwr 2.2.0 gives no loadings and runs `ref` and the old gene; the loading gene's bounds are the same under any selection of one data file; generation 0 of the loading gene draws each pickable fresh type equally often (within sampling scatter), never an unpickable one, starts each gene on its type's loadings, and leaves every later random number of the run as the uniform draw leaves it, also on a one-pickable problem; the SPE `random` debut draws the same way; the snap loads the type with the closest loadings, with the tie rule of Section 6.4, item 5 on three-type cases; a one-type problem keeps its genes and never mutates them (both genomes); two fresh types with the same loadings give W6 naming the type that can never be picked, and an unpickable `spe.frozen_design` is named in W6; the old gene is exactly (`enrichment_wt_pct`, `n_gd_rods`) on a data file in which A and B also carry a `gd2o3_wt_pct`.
10. **Resume:** a run stopped part-way and repeated into the same folder gives the same run files as an unbroken run, except the fields of Section 8.4, item 9; each of the five seed states is met (a partial seed includes one whose JSON file belongs to the run but whose text file is missing); E9 refuses a foreign and an unreadable seed and leaves the folder unchanged.
11. **Extrapolation flags:** a design whose cycle length the toy model extrapolated carries `efpd_extrapolated` equal to toybwr's `L_extrapolated`, and the summary counts it; on a toybwr that gives no `L_extrapolated`, the flag equals toybwr's condition (hot all-rods-out k-eff at the last depletion state at or above the critical target); the recorded window follows the model's window (7 and 11 steps); the 560 and 764 reference patterns, past the old cap, are flagged with their full extrapolated length.

### 8.4 Resuming a Run

Long runs may stop part-way (for example when a cloud session ends). The user resumes a run by repeating the same command into the same output folder.

1. **Seed states.** Before any seed starts, the tool gives every seed whose files are in the output folder exactly one of five states. 'This run' means this configuration's hash and this run's model identifier.
   - **complete**: `run_seed<k>.json` can be read, carries this run's hash and identifier, and `run_seed<k>.txt` is in the folder;
   - **foreign**: `run_seed<k>.json` can be read but carries another configuration hash or another model identifier;
   - **unreadable**: `run_seed<k>.json` is in the folder but cannot be read;
   - **partial**: either there is no `run_seed<k>.json` but another file of the seed is there (its text file, a temporary file the tool left while writing, or an error file from a failed worker, Section 8.2 item 4), or `run_seed<k>.json` belongs to this run but `run_seed<k>.txt` is missing;
   - **absent**: the folder holds no file of the seed.
2. **Other runs' results are never touched.** If any seed in the folder is foreign or unreadable, the tool stops with E9 and exit code 2, before any seed starts, and changes nothing in the folder. It checks every `run_seed<k>.json` in the folder, not only the seeds of this command.
3. **A complete seed is skipped.** The tool prints one line per skipped seed and does not run it again.
4. **A partial seed is run again from scratch.** The tool removes that seed's files and runs the seed from its start; the seed's result is the same as in an unbroken run, because each seed depends only on its own number (Section 8.3, item 6).
5. **An absent seed of this command runs.**
6. **More seeds.** Seeds may be added to a folder with the same configuration (the hash leaves out `run.seeds`, `run.workers` and `run.out`, as in revision 2).
7. **[D10] The summary** is rewritten at the end of every run over every complete seed in the folder. It gives the wall time of the last command, labelled 'wall time of the last command', and the total compute time, the sum of the run times `time_s` of the seeds it covers. Each run file keeps its own seed's run time.
8. **[D9] A resume after a code change** is not refused and gives no warning. Each run file records the `gatool` version and the git commit that made it (Section 8.2, item 1), so a folder that mixes code versions can be found from its files. The long runs of Section 10.3 are protected by the developers' numerics freeze and by a check that every run file of a block carries the frozen commit.
9. **What may differ.** A resumed run's files equal an unbroken run's, except the run-time fields (`time_s` per seed and the summary's times) and the git commit, if the code was committed between the two commands.

### 8.5 Extrapolated Cycle Lengths

#### 8.5.1 How the Toy Model Gives a Cycle Length Past Its Window

[D14] When the core is still supercritical at the last depletion state (the hot all-rods-out k-eff is at or above the toy model's critical target), `toybwr` 2.2.0 estimates the cycle energy by linear extrapolation past the end of the depletion window, so that designs far from the target cycle length still differ in fitness without longer depletion calculations. The tool uses the cycle length that `toybwr` gives, unchanged, in every figure of merit; it adds no limit of its own and no correction. An extrapolated cycle length is an estimate from the linear-reactivity assumption, not a depletion result. `toybwr` 2.2.0 keeps 2.1.0's arithmetic up to two depletion steps past the window, and beyond that uses the steeper of the last step's slope and the linear-reactivity slope, with no upper limit.

**How good the estimate is, and what it does to the fitness.** [F-0056] The toybwr team measured the extrapolated cycle lengths against lengths resolved by depleting further (final figures, 2026-12-09). On each core, the designs they measured are the shipped reference and regression loadings plus 300 loadings from random keys; no design found by a GA is among them. Two of their sets matter here, and both stand:
- **The default problem.** The estimate is too long, and more so the further it reaches. Pooled over the three cores, the median overestimate is 14 EFPD up to one depletion step past the window, 92 EFPD at one to two steps, 187 EFPD at two to three, 300 EFPD at three to four and 370 EFPD at four to six steps (one step is 97.83 EFPD on the default problem). The ranking of these designs by cycle length holds well: over the extrapolated designs, the rank correlation (Spearman) between extrapolated and resolved cycle lengths is 0.970 on the 560 core and 0.962 on the 764 core.
- **A selection of A and B** (`["A", "B"]`, a 7-step window). Pooled over the three cores, the median overestimate is 7, 52, 127, 189 and 291 EFPD in the same five step bins, and 406 EFPD beyond six steps. The ranking is much weaker on the larger cores: the rank correlation is 0.692 on the 560 core and 0.526 on the 764 core (0.969 on the 240 core).

The toybwr team's view is that designs a GA finds on the 560 and 764 cores, far past the window, probably behave like the A and B set, because their gadolinia is still burning at the last depletion state. There, the amount past the window is better read as a measure of how reactive a design still is than as a predicted cycle length.

The tool's fitness rewards the cycle length through `eoc` (cycle length / target, Section 8.5.2) with no upper limit, so an extrapolated cycle length raises a design's score, and an overestimate raises it more than the design deserves. On the 240 core, among the stored preset runs only `specpga`'s reach more than two steps past the window, where toybwr 2.2.0 differs from 2.1.0 (prototype M3.4). On the 560 and 764 cores, whose reference patterns are already past the window, many designs will be extrapolated, and some may rank higher partly because of an overestimate. The tool changes nothing here: it flags and counts every extrapolated cycle length (Section 8.2), and the report states these figures. A limit on the `eoc` reward would be a new decision.

#### 8.5.2 Which Figures Use the Cycle Length

The cycle length enters the tool only as the cycle length in EFPD (`L_efpd`): in the `eoc` figure of Table 4 (cycle length / target EFPD, a reward in the selection fitness and in F_ref), in the `cost_per_efpd` figure (off by default; the appeal with `ss`), and in the reported EFPD and cost per 100 EFPD. No figure of the tool uses the toy model's shortfall (target EFPD minus the cycle length, or zero). So the extrapolation changes `eoc`, F_ref and `cost_per_efpd` of a design that is still supercritical at the end of the window: its cycle length, and its `eoc` reward, can be larger than the longest cycle length toybwr 2.1.0 reports. Its shortfall would not change, because every such design is already past the 620 EFPD target (the 7-step window ends at 684.78 EFPD).

## 9. Verification

### 9.1 Statistical Reproduction of the Stored Results

Pete decided (2026-12-08) that a statistical match is the right standard, because the runs depend on random numbers.  For each preset, the tool runs the same seeds as the stored 240-core results (10 seeds for the reference GA, CPGA, SSGA and SPECPGA, 5 for the AFGA), and the developers compare the tool's figures of merit with the stored ones:

1. F_ref, EFPD, cost, PBPR and SDM of the reported designs, by Welch's t-test: a preset passes when |t| < 2.1 for each figure.  Because five tests at the 5% level will sometimes flag a true match, a figure that fails is rerun with 10 more seeds before the developers call it a mismatch.
2. The mean best F_ref by generation (Table 17) at generations 10, 25, 50 and 75, within two standard errors of the stored mean.

The tool may in fact reproduce the stored runs exactly for some presets, because it imports the same code and can draw random numbers in the same order.  If so, the report says so, but exact reproduction is not required.

The developers freeze the numbers on the `toybwr` version on main at that time, 2.2.0 or later, whose model identifiers differ from the stored results' `bwr-toy-2.0.0+data.4b40e548443b`. toybwr 2.2.0 changes a cycle length only where toybwr 2.1.0 stopped at its old cap. The stored runs of `reference`, `cpga`, `afga` and `ssga` never reach the old cap; every stored `specpga` run does (prototype M3.4). Before the statistical match, the developers check, with the frozen code:

(a) that the frozen toybwr gives the same evaluation results as toybwr 2.1.0, bit for bit, for every loading that `cpga` seed 0 and `specpga` seed 0 evaluated on toybwr 2.1.0 (as recorded by prototype M3.4b) whose cycle length there is below the old cap, and, for a loading at the old cap, a cycle length at or above it, flagged as extrapolated; that toybwr's flag is set exactly where the core is still supercritical at the last depletion state, which is where 2.1.0 extrapolated too; and that seed 0 of `reference`, `cpga`, `afga` and `ssga` has no evaluation that reaches the old cap;

(b) that `reference`, `cpga`, `afga` and `ssga` (`cpga` on its old gene) give bit-identical results on toybwr 2.0.0 and on the frozen version, seed 0 each, the flag on extrapolated cycle lengths included. Only then may the statistical match of these four presets compare across the two identifiers. W1 and the run file's verified flag then treat their stored results as results under the frozen identifier too;

(c) [D16] `specpga`, by the statistical match only: there is no exact check at the freeze. On the frozen version the developers run `specpga` seeds 0 to 9 and compare them with the 10 stored runs by this section's rule, as a pass or a fail: Welch |t| < 2.1 on each of the five figures, a failing figure rerun with 10 more seeds, and the mean best F_ref at generations 10, 25, 50 and 75 within two standard errors of the stored mean. The report gives the result, with the number of reported designs whose cycle length is extrapolated. A failure is reported as the effect of toybwr's change, not as a fault of the tool, and does not stop the freeze. If `specpga` passes, its stored results count under the frozen identifier too, as for the other four presets; if it fails, they do not, and `specpga` on the frozen version warns W1.

The compare command still refuses mixed identifiers.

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

Table 19 shows that the AFGA's best design met both limits in all five seeds, against 3 of 5 for the reference GA, but the difference is within the seed scatter.  The CPGA row of Table 19 predates the never-silent mutation (CPGA revision 2); the tool's `cp` preset reproduces CPGA revision 3, and `cp.mutation = gaussian` reproduces CPGA revision 2.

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
3. Every valid combination on the 560- and 764-bundle cores with default parameters, 10 seeds each (Pete's choice, 2026-12-08).  At the estimated run times, this is 240 runs and about 32 hours of computing on one core, or about 8 hours on four.
4. Parameter-set demonstrations on the 240-bundle core, 10 seeds each, for `cp+ss+spe`: (a) `fom.pbpr.states = worst`; (b) the fresh slice first (`stages = [["fresh"], ["move", "fresh", "dmax"]]`); (c) `ss.top_k_elite` = 3; and, for `ref` and `cp`, (d) both heuristics off.

## 11. Future Work: SPE on the Reference Genome

Pete decided (2026-12-08) that SPE is not compatible with the reference genome as built and reserved it for future work.  The developers record their analysis here so that the work can start from it.

The reference genome has four parts: the Region 3 batch genes (which locations get fresh, once- or twice-burned fuel), the fresh-type genes (which design each fresh location gets), and the once- and twice-burned permutations (which burned bundle goes to each burned location).  At first sight, these give natural slices: a shuffle slice (the two permutations), a loading slice (the fresh-type genes) and a batch slice (the batch genes).  However, three features of the reference genome stand in the way:

1. **The batch map is repaired from the genome itself.**  The decoder changes the batch genes once, against the genome's own equilibrium counts, so that once ≤ fresh and twice ≤ once.  Therefore, freezing the batch genes at a default does not freeze the batch map: a change in another part can still change the repaired map.  A slice would need either a frozen repaired map shared by every individual, or a repair that leaves frozen genes alone.
2. **The meaning of the shuffle and fresh-type genes depends on the batch map.**  The permutations are padded to the largest possible supply, and a label larger than the cycle's supply is skipped; the fresh-type genes are read in scan order over whichever locations are fresh.  Therefore, the same permutation gene puts a different bundle in a different location when the batch map changes, so a slice of the permutations has no fixed phenotype unless the batch map is frozen first.  This is the same locality problem that motivated the CPGA.
3. **Crossover mixes all four parts at once.**  Region crossover swaps whole control cells across every part, with a duplicate-label swap in the permutations.  Slicing would need crossover restricted to the open parts, and the duplicate-label swap would have to keep the closed parts valid.

A workable design would therefore slice in the order batch map, then shuffle, then fresh types.  The first stage opens only the batch genes, with one default shuffle and fresh-type assignment (for example, the reference pattern's), and selects a batch map; the first debut freezes the repaired map for the rest of the run and opens the permutations; and the second debut opens the fresh types.  In this order, every later slice acts on a fixed set of locations, which gives each frozen part a fixed meaning.  However, freezing the batch map at the first debut would remove the batch map from the search for the rest of the run, which is a larger change to the GA than the CP slice is.  The developers recommend revisiting this only if SPE on the CP genome keeps its lead once the thermal limit is enforced (Section 10.3, item 4a).

## 12. Pete's Decisions (2026-12-08 to 2026-12-10)

1. SPE on the reference genome: not compatible as built; reserved for future work, with the analysis recorded in Section 11.
2. SS with SPE at the debut: keep both elites.
3. Worst-state PBPR option: include it, off by default (Section 5.2).
4. Verification standard: a statistical match, with figures of merit compared over several seeds within the expected variance (Section 9.1).
5. New-combination runs: every consistent and viable combination is included and tested (Section 10.3).

On revision 2, Pete chose 10 seeds for every combination on every core, with the seed count configurable and 10 by default (Table 3), and the `shared` frozen shuffle when the fresh slice goes first (Table 10).

Pete also asked for the changes listed in the status line at the top of this document.

6. Fuel types (2026-12-08, decision #6): 'These types should be available for selection, but for any problem, the user should be able to specify what types are available for consideration on a problem specific basis'.
7. Dev-team start (2026-12-08, decision #7): the toy model version for the 10-seed runs is whatever `toybwr` is on main when the runs start; the CP reference state always comes from the default model; `spe.frozen_design` defaults to the first selected type in data-file order; the batch-map repair rule of the prototype is kept and documented. The preset match may compare across model identifiers only after a one-seed check per preset shows bit-identical results on both versions (F-0001, option 2).
8. Ties (2026-12-09, decision #8): the never-silent fresh step breaks ties as the snap does, the cheaper type, then the earlier type in data-file order, and a tie is exact equality of the computed distances. Pete: 'This sounds reasonable to me, approved as recommended.'
9. A resume after a code change (2026-12-09, decision #9) is allowed; each run file records its code version. Pete: 'Yes'.
10. The summary's times (2026-12-09, decision #10): the wall time of the last command, labelled so, and the total compute time. Pete: 'Yes'.
11. The CP fresh gene (2026-12-09, decisions #11 and #13). Pete declined dropping descriptors ('Rather than dropping descriptors can we clarify descriptors?') and described the genes he wants: 'in my mind these U and Gd genes represented a kind of total U235 and total Gd in the assembly' ... 'Perhaps we need an input when we call these libraries that calculates these U and Gd values as the assembly loading or a quantity that is representative of the load (like kg/m of height or something). that way the snapping will be the assembly design that gives the closest masses.' He chose the option put to him: 'OK, let's do Option A'. So the CP fresh gene is the assembly U-235 and Gd2O3 loading in kg/m, scaled over the whole library, with loadings from the toybwr data file and the tool's own table; one-type problems keep their genes; identical loadings warn; the `cpga` and `specpga` presets keep revision 2's gene (Sections 6.3 and 6.4).
12. Extrapolated cycle lengths (2026-12-09, decisions #12 and #14). Pete: 'if the reactor remains supercritical at the end of the depletion steps, a linear extrapolation is used to estimate the cycle energy so that we have differentiation in the fitness evaluation without performing exhaustive depletion calculations for candidates or individuals that we know are far from the desired cycle energy.' He chose 'Flag, and ask for extrapolation'. `toybwr` 2.2.0 provides the extrapolation; the tool uses it and flags each extrapolated cycle length (Section 8.2).
13. Spec revision 3 confirmed (2026-12-09, decision #15). Pete confirmed the revision 3 changes as written ('Confirm as written'): a loading given in the tool's fuel table overrides the data file's, with a warning (W7); the old gene only without a fuel selection (E17); extrapolated cycle lengths with no upper limit; and the amended AC-4 (brief version 2).
14. How `specpga` is verified (2026-12-09, decision #16). Pete chose 'Statistical match on 2.2.0 only': `specpga` is verified by the statistical match of Section 9.1 on the frozen toybwr version, with no exact check; a failed match is reported as toybwr's change (Section 9.1). For `specpga` this takes the place of item 7's one-seed check.
15. The default CP gene (2026-12-09, decision #17). Pete: 'I think in generation 0, the individuals should get random loadings from the available assembly pool, but the solution should be accelerated by using the checkerboard and periphery rules and loading still random assemblies there but giving them a batch average burnup.  In the intermediate region, the individuals can get random batch assignments and assemblies.  I think that would be the fairest way to start things off, and then the gen 0 individuals get the U/Gd genes from the random loads. Or did I misunderstand some part of the question/process?' His answer was read as option A, with the difference explained to him, and he closed the question on A: the loading gene is the default of every `cp` configuration, and where it is drawn from scratch each fresh location's type is drawn evenly from the allowed fresh types and its genes are set from that type (Section 6.4, items 1 and 2). Burned bundles get no assigned burnup: their exposures come from depleting the common reference state, as in revision 2.
16. The Section 9.2 results on the 560 and 764 cores (2026-12-10, decision #20, check-in 3).  Pete chose 'A: Record it as it is'.  The report records Section 9.2 as not met on the 560 and 764 cores, with the numbers and the reasons, and reports settling as a measurement, as his CPGA report did.  No more runs are made.  The words of Section 9.2 do not change.

## 13. Plan

1. **Spec approval** (this revision).  Status note (2026-12-10): 'this revision' is revision 2, which Pete approved on 2026-12-08; Pete confirmed revision 3 on 2026-12-09 (Section 12, item 13).
2. **Quick-dev:** build the package, the figures-of-merit table, the heuristic switches, the fuel-type generalization, the validation and the unified loop; reproduce every preset statistically on the 240-bundle core; run the short tests on all three cores; run `cp+ss+spe` for 10 seeds on the 240-bundle core; independent check; short verdict report.
3. **Dev-team, lean/fast track:** harden the code and tests, run Section 10.3, and write the user guide, the programmer's manual (with one source-listing appendix per module, with line numbers, cross-referenced from the sections) and the verification and performance report, all in Pete's voice.  The work is delivered as one pull request.
