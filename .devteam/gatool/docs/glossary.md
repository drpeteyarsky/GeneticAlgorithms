---
id: GLOSSARY
type: glossary
author_role: writer
milestone: M5.4
version: 2
status: draft
owner: team
inputs: [D-0010 (A3), DOCS-GEN-001 v4, DOCS-GEN-002 v4, SPEC-TECH-001 v9 Section 13, CALC run_matrix v2, DOCS-GEN-001 v1 (glossary proposals), DOCS-GEN-002 v1 (glossary proposals), SPEC-TECH-001 v8 Section 13, SPEC-REV3-DELTA v8, BN-M4.4 (freeze record, with its addendum), BN-M4.5a]
visible_to: [team-lead, technical-writer, beta-tester, liaison, release-manager, qa-reviewer, test-engineer]
---
# Glossary

The glossary of the GA Improvement project's `gatool`.  It ships as an appendix to the user guide (`docs/general/user-guide.md`) and the programmer's manual (`docs/general/programmers-manual.md`).  "UG" cites the user guide and "PM" the programmer's manual.

| Term | Definition (plain language) | Example |
|---|---|---|
| Absent (seed state) | A seed with no file in the output folder; the run runs it if the command asks for it.  See seed state. | Seed 7 before any run |
| Appeal | The sexual-selection (SS) score that steers mate choice: the sum of the figures of merit with role `appeal` or `both`.  Larger is more appealing. | `cost_per_efpd` with `ss` |
| ARO | All rods out: the control rods fully withdrawn.  The cycle ends when the hot ARO k-eff falls to the critical target. | — |
| Assembly loading | The mass of U-235, and the mass of Gd2O3, in one fuel assembly per meter of its active height, in kg/m.  It describes the assembly as a whole, whatever its enrichment, Gd concentration and number of Gd rods. | Type A: 1.98 kg/m U-235 and 0.25 kg/m Gd2O3 (toybwr 2.2.0) |
| Atomic write | Writing a file under a temporary name and moving it into place, so the real name never holds a half-written file. | `run_seed0.json.tmp`, then `run_seed0.json` |
| Axis | One of the four independent choices that make a GA variant: genome, fitness form, mating and schedule. | Mating: roulette or SS |
| Batch-map repair rule 3 | The tool's rule that moves excess once- or twice-burned locations of a reference-genome map to the next younger batch when the twice-burned periphery is off, so cycle 1 can be loaded (UG Section 10.2). | (25, 25, 10) to (26, 24, 10) on the 240-bundle core |
| Block | One set of configurations that the M4.5 driver runs together and writes under `results/gatool/<block>/`: the 12 valid combinations at the defaults on one core (`240`, `560` or `764`), or the five parameter-set demonstrations on the 240-bundle core (`240-demo`). | `--block 764` |
| Chunk | One launch of the M4.5 driver (`benchmarks/gatool_matrix.py`): the missing seeds of one block, run in waves until the time budget would be passed.  The next chunk is the same command again. | `--block 560 --budget-min 95 --workers 4` |
| Complete (seed state) | A seed whose `run_seed<k>.json` belongs to this run and whose `run_seed<k>.txt` is there; a repeated run skips it with one printed line.  See seed state. | `seed 0: complete in runs/cpssspe-560; skipped` |
| Configuration hash | The first 16 hex digits of the SHA-256 of the resolved configuration, without the seeds, the worker count, the output folder and the derived `[fuel]` keys.  A seed with another hash in the output folder is foreign (E9). | `2443543aa9537cef` |
| CP genome | The correlated phenotype genome of the CPGA: each quarter-core location has a move (Δr, Δθ) and two fresh-fuel values, plus one D_max gene per design.  Token `cp`. | `--variant cp` |
| Data-file order | The order of the fuel types in the data file's `fuel_types` section.  Ties of the snap, and the default frozen SPE design, follow it. | A, B, E42G0, ... |
| Debut | The generation at which a later SPE stage starts and opens more gene groups; newcomers then replace part of the population. | `spe.debuts = [25]` |
| Default model | The toy model built from the data file with no selection.  It supplies the regions, the CP genome's reference state, the per-core normalizations and the data file's loadings. | `ToyBWR(path)` |
| Depletion window | The range of core-average exposure the toy model follows a cycle over, `n_steps × dE`.  toybwr sets it per problem, and each run file records its end as `window_efpd`. | 17.5 GWd/t (684.78 EFPD, 7 steps) on the default problem; 27.5 GWd/t (1076.09 EFPD, 11 steps) on a selection that holds a library type |
| Derived `[fuel]` keys | The fuel record the tool computes from the data file and the fuel table: fresh types, descriptors, loadings, their sources and, with `cp`, the gene.  They are written in the run file and left out of the configuration hash. | `config.fuel.gene.bounds` |
| Descriptor | One of the data file's three numbers that describe a fuel type's design: U-235 enrichment, Gd2O3 concentration and number of Gd rods.  The tool reads and records descriptors; since decision #13 they set no gene, except the presets' old gene. | `enrichment_wt_pct` = 4.2 for type A |
| EFPD | Effective full-power days: the cycle length in days of operation at full power. | 620 EFPD target on every core |
| Even first-generation draw | [D17] Where the loading gene is drawn from scratch (generation 0, the SPE `random` debut), one draw picks a pickable fresh type, each equally likely, and the gene starts on that type's loadings.  It uses the same random numbers as revision 2's uniform draw, so the rest of the run's random stream is unchanged. | Generation 0 on the 240-bundle default problem: about half A, half B (0.507 A in M3.5b) |
| Extrapolated cycle length | A cycle length that the toy model estimates past the end of its depletion window, because the core is still supercritical at the last depletion state.  toybwr 2.2.0 extrapolates linearly with no upper limit.  The value is an estimate, not a depletion result; it tends to be too long the further it reaches, and the tool flags it (`efpd_extrapolated`, from toybwr's `L_extrapolated`). | The 764 reference pattern, 1146.28 EFPD |
| F_ref | The reference GA fitness with the default figures-of-merit table and the per-core normalizations.  Every design carries it, so every run on one core and one model identifier is scored on one scale.  It is not comparable across cores. | 799.236 ± 0.277 for the reference GA on the 240-bundle core |
| Figure of merit | One quantity the model reports (criticality, PBPR, SDM, cycle length, cost, cost per energy), with its role, form and weights in the fitness and the appeal. | `fom.pbpr` |
| First-wave estimate | The time per seed that the M4.5 driver assumes for the first wave of a chunk, before any wave has run; after one wave the driver uses the chunk's measured mean wave time.  At 73bf5bc it is spec Table 20's slowest estimate per core; the technical specification gives the measured slowest seed for any later block (UG Section 11.4; PM Section 3.11). | 8 minutes on the 560 core at 73bf5bc; 12.2 minutes measured |
| Foreign (seed state) | A seed whose `run_seed<k>.json` carries another configuration hash or another model identifier; the run stops with E9 and changes nothing.  See seed state. | A `cp` seed in a folder of `ref` runs |
| Freeze record | Build note M4.4 with its addendum: the frozen gatool commit, the toybwr version and commit, the model identifiers, `VERIFIED_240_IDS` and the presets' results, which the documentation cites (UG Section 12; PM Section 13). | Freeze commit 88d908d on toybwr 2.2.0 (576c314) |
| Fresh type of the problem | A fuel type the GA may load as fresh fuel in the run: the data file's fresh inventory without a selection, else the selected types. | A and B on the default problem |
| `fresh_types` | The setting `fuel.fresh_types` (or `--fresh-types`) that lists the fuel types the GA may load fresh in one problem; passed to toybwr as `ToyBWR(path, fresh_types=...)`. | `fresh_types = ["E45G4", "E46G4"]` |
| Frozen identifier | The model identifier of the 240-bundle core's default problem on the frozen toybwr, under which the stored results also count. | `bwr-toy-2.2.0+data.ad4809074f80` |
| Generation 0 | The first generation of a GA run: random designs made under the same heuristic rules as later generations, before any selection, crossover or mutation.  Burned bundles get their exposures from depleting the common reference state, not an assigned burnup. | Population 75 at the defaults |
| Generation-0 improvement | For one seed, the best F_ref at the last generation minus the best F_ref at generation 0, from the run's history; reported per combination and core as a mean and standard deviation over the seeds. | — |
| Hall of fame | The run's best designs by selection fitness, kept over all generations (`ga.n_hof`, default 5) and recorded in the run file (`hof`). | `hof[0]` equals the fittest design |
| Library-wide scale | The loading gene's bounds and scale: the smallest and largest value of each loading over every fuel type of the data file, never over the selection, so that a gene value means the same assembly loading in every problem built from that file. | U-235 1.70 to 2.31 kg/m in the toybwr 2.2.0 library |
| Linear-reactivity assumption | The assumption that core reactivity falls linearly with exposure near the end of a cycle, so the cycle length past the last computed state can be estimated from a slope.  toybwr 2.2.0 uses its slope past the old cap. | `lin_slope` = 0.008 per GWd/t |
| Loading gene | The CP genome's default fresh gene: two numbers per fresh location, the assembly U-235 and Gd2O3 loadings, on the library-wide scale.  The snap loads the fresh type of the problem with the closest loadings. | `cp.fresh_gene = "loading"` |
| M4.5 commit | The one commit the long runs of M4.5 run on: the freeze commit 88d908d plus record and text changes that cannot change a number, recorded in the freeze record's addendum.  The runs use a detached worktree at that commit, outside the repository's working tree, so every run file records it. | 73bf5bc |
| Model identifier | toybwr's name for a problem: the model version, the data file's hash and any selection part.  The tool never mixes identifiers in one folder, summary or comparison. | `bwr-toy-2.2.0+data.ad4809074f80` |
| Old cap | toybwr 2.1.0's upper limit on the extrapolated cycle length, two depletion steps past the window.  toybwr 2.2.0 has none; a cycle length below the old cap is the same in 2.1.0 and 2.2.0, and one at it changes, which is what the freeze checks test. | 880.43 EFPD (7 steps) at toybwr 2.1.0 |
| Old gene | Revision 2's CP fresh gene, the U-235 enrichment and the number of Gd rods, kept for the `cpga` and `specpga` presets on problems without a selection so that they reproduce the stored results. | `cp.fresh_gene = "enrichment_gd"` |
| Override (of a loading) | [D15] A `[fuel.<type>]` loading used in place of a different value in the data file; W7 shows both values. | `fuel.E45G4.u235_kg_per_m = 2.0` |
| Partial (seed state) | A seed with some of its files but not a complete record: no `run_seed<k>.json` but another file of the seed, or this run's JSON file without its text file.  The run removes its files and runs it from scratch.  See seed state. | A seed with only its text file |
| PBPR | Peak bundle power ratio: the peak bundle power divided by the bundle power limit, per depletion state.  Above 1.0 the design exceeds the thermal limit. | `fom.pbpr` |
| Per-seed time | The run time of one seed, `time_s` in its run file.  Spec Table 20 estimates it per core; the M4.5 long runs measured it with 4 seeds running at once on 4 cores (UG Section 11.4). | 9.14 minutes mean for `ref`, `af` and `ss` on the 560 core, against the spec's about 5 |
| Pickable fresh type | A fresh type of the problem that the snap can load: not an unpickable type.  The even draw and the default frozen design use only pickable types. | A and B on the default problem |
| Plug-in | One of the four parts the generation loop calls: genome, fitness, mating and schedule. | `CPGenome` |
| Preset | One of the five existing GAs, named as a variant with its own changes from the defaults. | `specpga` = `cp+spe` on the old gene |
| Problem | A data file together with the fresh fuel types allowed in a run. | The 240-bundle core with fresh types E45G4 and E46G4 |
| Reference pattern | The data file's own loading pattern of a core.  It sets the per-core normalizations of F_ref, supplies the CP genome's reference state through the default model, and is the bar of the third check of spec Section 9.2.  Its cycle length is extrapolated on all three cores. | 1081.68 EFPD and F_ref 781.90 on the 560 core |
| Resolved configuration | The user configuration merged over the variant's and the preset's defaults, with the derived `[fuel]` keys, as written in every run file. | `config` in `run_seed0.json` |
| Resume | Running the same command into the same output folder after a stop: complete seeds are skipped and unfinished ones are run again from the start. | `python3 -m gatool run cfg.toml --out runs/x`, repeated |
| SDM | Shutdown margin at the beginning of the cycle; the figure of merit divides it by the limit SDM_min. | `fom.sdm` |
| Seed | One independent run of the GA with its own random-number generator; its result depends only on its configuration and its number. | Seeds 0 to 9 by default |
| Seed state | The state of one seed's files in an output folder when a run is repeated: complete, foreign, unreadable, partial or absent. | A seed with only its text file is partial |
| Selection | The set of fresh types chosen with `fresh_types` for one problem.  Without a selection, the problem uses the data file's own fresh types (A and B).  A list given explicitly is always a selection, even `["A", "B"]`. | `--fresh-types all` |
| Settling residual | The largest change in beginning-of-cycle exposure over the core's locations between the last two cycles, in GWd/t; recorded per design, reported with the settling test, with no limit. | 0.15 to 0.34 GWd/t for the CPGA's best designs on the 240-bundle core (CPGA report) |
| Settling test | The CPGA report's check that a design's scored cycle is a settled equilibrium: the same design is evaluated for the run's number of cycles and for 24 cycles, and it is settled when F_ref changes by less than 0.01 and the cycle length by less than 2 EFPD. | 8 cycles against 24, seed by seed |
| `shortcut:` comment | A code comment that marks a kept simplification of the README §4 register, with its limit and when to upgrade it (PM Section 12). | `runner.py:290` |
| Snap | The CP decoder's step that turns a gene into a loading: each moved bundle is placed in a location, and each fresh location gets the fresh type of the problem nearest to its two gene values. | — |
| Snap order | The order in which the CP decoder places the burned bundles of cycle 2 in the snap, taken from their state at the end of cycle 1 (exposures and k-inf). | Fixed by the reference state, whatever the selection |
| Source listing | A programmer's manual appendix (A to K) that prints a module's source at the M4.5 commit with line numbers, generated by `docs/appendices/make_listings.py` from `git show 73bf5bc:<path> \| cat -n`; the manual's line ranges refer to these numbers. | Appendix H, lines 245–337 (`runner.run`) |
| Spawn and fork | Two ways Python's `multiprocessing` starts a worker: fork copies the running process (with any library already loaded); spawn starts a new interpreter.  The tool spawns when numpy was imported before `gatool`. | Spawn after `import numpy` first |
| SPE | Slicing with punctuated equilibrium: the schedule that opens the CP genome's gene groups stage by stage, each later stage starting at a debut.  Token `spe`; it needs `cp` (E1). | `cp+spe`, the SPECPGA |
| Spec Section 9.2 checks | The checks of every valid combination on the 560 and 764 cores: valid loadings in every equilibrium cycle, settled equilibrium cycles by the settling test, and a best F_ref above the core's reference pattern on every seed, with the generation-0 improvement as a report.  The M4.5 long runs pass the first check and do not meet the section for any combination, a result that Pete decided to record as it is (decision #20). | 4 of 120 reported designs settle on the 560 core |
| Statistical match | The verification of a preset against its stored runs (spec Section 9.1): Welch \|t\| < 2.1 on F_ref, EFPD, cost, PBPR and SDM of the reported designs, and the mean best F_ref at generations 10, 25, 50 and 75 within two standard errors of the stored mean. | `specpga` passed on the frozen toybwr |
| Stored results | The 240-bundle core runs of the five presets made with the existing GA modules on toybwr 2.0.0, against which the tool is verified. | `results/cpga` |
| Total compute time | The sum of the seeds' run times over the seeds of a summary (`compute_time_s`). | — |
| Unpickable type | A fresh type of the problem whose two gene values equal another's, so that the snap always loads the other one (the cheaper, then the earlier in data-file order); W6 names it. | E46G4 with E45G4's loadings |
| Unreadable (seed state) | A seed whose `run_seed<k>.json` is there but cannot be read; the run stops with E9 and changes nothing.  See seed state. | A truncated JSON file |
| Variant (combination) | One choice on each axis, named by its tokens joined with "+" in the order `cp`, `af`, `ss`, `spe`, or `ref` for none.  12 of the 16 are valid. | `cp+ss+spe` |
| Verified | A run with stored results (combination, core, identifier and gene) and no W3 change; recorded as `verified` in each run file. | `--preset cpga` on the frozen identifier |
| `VERIFIED_240_IDS` | The tool's constant that maps each model identifier to the combinations whose stored results count under it. | toybwr 2.0.0's and the frozen 2.2.0 identifier, each with all five |
| W3 base | The defaults that W3 compares against: the variant's, plus the preset's changes when the run is named by the preset. | `cpga`'s old gene is not a change |
| Wall time of the last command | The summary's run time of the command that wrote it (`wall_time_last_command_s`); after a resume it covers only that command. | — |
| Wave | A group of up to `--workers` missing seeds that the M4.5 driver runs at once; a wave starts only if it fits in the chunk's budget. | 4 seeds of `ref` on the 240-bundle core |
| Welch t | The t statistic of two samples with unequal variances, used to compare a configuration with the baseline; \|t\| > 2.1 is roughly significant at 5% for 10 against 10 seeds. | `compare`'s Welch t table |
| Worker | One process that runs seeds in parallel with others (`run.workers`); results do not depend on the number of workers. | `--workers 4` |
