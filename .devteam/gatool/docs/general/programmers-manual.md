---
id: DOCS-GEN-002
type: docs
author_role: technical-writer
milestone: M4.6
version: 1
status: draft
owner: team
inputs: [BRIEF-001 version 2, SPEC-REV3-DELTA v7, SPEC-BEH-001 v7, SPEC-TECH-001 v7, docs/gatool/spec.md rev 2, BN-M3.3, BN-M4.1, BN-M4.1b, BN-M4.1d, BN-M4.2a, BN-M4.2b, BN-M4.3a, BN-M4.3b, NOTE-TOYBWR-220, F-0100, gatool/, ssga/ and tests/gatool/ at 3bee2b0 (M4.3b)]
visible_to: [team-lead, technical-writer, liaison, engineer, qa-reviewer, test-engineer, release-manager]
---
# gatool Programmer's Manual (draft)

Draft for milestone M4.6.  Every line range in this manual refers to the code at commit 3bee2b0 (M4.3b), whose `gatool/`, `ssga/` and `toybwr/` equal those of 025f323.  The source-listing appendices, and every line range, are regenerated from the frozen commit at M4.4: **[freeze record]**.  Items that depend on the freeze are marked **[freeze record]**.

## 1. Purpose and Scope

The purpose of the current work is to describe how `gatool` is built, so that a developer can find, check, extend or repair any part of it.  `gatool` runs every GA variant the developers built for the toy BWR model, and every compatible combination of them, through one generation loop with four plug-ins: the genome, the fitness, the mating and the schedule.  The user guide (`docs/general/user-guide.md`) describes the commands, the parameters, the outputs and every error and warning; this manual does not repeat those, and it cites the user guide as "UG Section n".  The spec is cited as "spec Section n" (revision 2) and "revision 3" (the delta, version 7), with Pete's decisions as "decision #n".

The manual covers the ten modules of `gatool/`, the additive changes the tool makes to `ssga/`, the configuration internals, the random-number order, the output files and resume, the workers and BLAS threads, the extrapolation flag, the run-file schema, the tests and the shortcut register.

## 2. Architecture

### 2.1 Layers

`gatool` sits on top of two packages of the repository and changes neither one's behavior:
- **`toybwr/`** (never changed): the toy BWR model.  It loads a data file, builds a problem (`ToyBWR(path)`, or `ToyBWR(path, fresh_types=sel)` for a selection), evaluates loadings in batches (`evaluate_loading`), and names each problem with its model identifier (`ToyBWR.version`).
- **`ssga/`** (additive changes only, spec Section 2.2): the existing GA modules, `reference_ga.py`, `cpga.py`, `afga` code, `ssga_bwr.py` and `specpga.py`.  They own the genomes, the decoders, the operators and the batch evaluators.  Every change the tool made to them is additive, keeps their defaults, and keeps the module run scripts' results (Section 5).
- **`gatool/`**: configuration, validation, the fuel record, the figures of merit, the one generation loop, the run files, resume and the comparison.

### 2.2 Data Flow of One Command

1. `cli.main` (Appendix B, lines 149–171) parses the command and builds the user configuration (`cli.user_config`, lines 37–64): the TOML file first, then the options, then each `--set` in turn.
2. `runner.prepare` (Appendix H, lines 38–48) calls `settings.resolve` (Appendix C, lines 289–323), which merges the user configuration over the variant's and preset's defaults, and then `settings.validate` (lines 374–642), which checks every rule and returns the errors, the warnings and the model of the problem.  Validation builds the models (`fuel.build_models`) and resolves the fuel record (`fuel.resolve_fuel`) into the derived `[fuel]` keys.
3. `runner.run` (Appendix H, lines 242–334) prints the warnings, gives each seed its state (`settings.seed_state`), skips the complete seeds, removes the partial seeds' files, and runs the remaining seeds in one process or in a pool.
4. Each seed runs `runner._seed` (lines 187–223), which builds the models again, calls `loop.run_seed` (Appendix G, lines 39–153), and writes the text file and then the JSON file atomically.
5. `runner.write_summary` (lines 337–412) rewrites `summary.json` and `summary.txt` over every complete seed in the folder.
6. `compare.compare` (Appendix I, lines 189–306) reads folders with `compare.load` (lines 151–172) and writes the table and the figure.

### 2.3 The Two Models

Without a selection, the run has one model, `m0 = ToyBWR(path)`.  With a selection, `fuel.build_models` (Appendix D, lines 112–133) returns `(m, m0)`: `m` is the problem, built with `fresh_types=sel`, and `m0` is the default model.  The regions, the CP genome's reference state (cycle 1 and the snap order), the per-core normalizations of F_ref and the data file's loadings come from `m0`; the evaluations, the depletion window and the model identifier come from `m`.  This is why toybwr's `reference_pattern = None` under a selection does not stop the CP genome.  The loop receives `model0=None` when `m0 is m`.

## 3. Modules

### 3.1 `gatool/__init__.py` (Appendix A, 32 lines)

The package's public interface: `config`, `run`, `ConfigError` and `__version__` (`"1.0.0.dev0"`, `1.0.0` at release, M7).  On import it records `_NUMPY_FIRST` (whether numpy was loaded before `gatool`) before anything imports numpy, and it sets `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS` and `MKL_NUM_THREADS` to 1 unless they are set already.  Section 8 explains why.

### 3.2 `gatool/__main__.py` (6 lines)

Calls `cli.main` and exits with its code, so `python3 -m gatool` works.

### 3.3 `gatool/cli.py` (Appendix B, 171 lines)

| Function | Lines | Role |
|---|---|---|
| `parse_seeds` | 21–34 | `--seeds` text to a list; a bad value is the `--seeds` error |
| `user_config` | 37–64 | TOML file, options and `--set` values into one user dict (file read and TOML parse errors name the file, line and column) |
| `print_errors` | 67–72 | Prints every error and warning of a `ConfigError` to stderr |
| `cmd_list` | 75–85 | The `list` command |
| `cmd_check` | 88–118 | The `check` command: `prepare(check_out=bool(--out))`, then the fuel and gene report, the hash and the JSON |
| `cmd_run` | 121–132 | The `run` command; exit 1 when any row has an error |
| `cmd_compare` | 135–146 | The `compare` command; a `CompareError` gives exit 2 |
| `main` | 149–171 | The argument parser and dispatch |

The options of `check` and `run` have no help strings except `--fresh-types`; UG Section 5.4 describes them.

### 3.4 `gatool/settings.py` (Appendix C, 693 lines)

The configuration: defaults, presets, parsing, merging, validation, the hash and the seed states.

| Name | Lines | Role |
|---|---|---|
| `PRESETS`, `VERIFIED_240`, `VERIFIED_240_IDS` | about 30–46 | Presets with their changes; combinations with stored results and their seed counts; identifiers under which the stored results count |
| `verified_240` | 48–67 | Whether a combination on an identifier has stored results (not on a selection, and for `cp` only on the old gene) |
| `FIGURES`, `SIGN`, `DEFAULTS`, `TOKEN_FOM`, `_RANGES` | 24–150 | Every default of spec Section 5 (equal to the module constants, except `cp.fresh_gene`), the ranges of E7, the `af` and `ss` token changes of spec Table 5 |
| `ConfigError` | 152–158 | Exception with `errors` and `warnings` lists of (code, message) |
| `parse_variant`, `variant_name`, `all_combinations` | 164–193 | Token parsing (E7 on an unknown token), the canonical name, the 16 combinations with E1 status |
| `load_toml`, `parse_set`, `set_path`, `merge`, `flatten` | 199–253 | TOML loading, `--set` values (TOML, else text), dotted paths, recursive merge |
| `config` | 256–268 | `gatool.config` |
| `variant_defaults` | 274–286 | DEFAULTS with the token changes and, when the run is named by a preset that keeps its variant, the preset's changes; this is the W3 base |
| `resolve` | 289–323 | User configuration to the full configuration and the `info` dict (tokens, user paths, preset, named and table `af`, parse errors, base) |
| `effective_tokens` | 326–331 | The `af` token follows the figures-of-merit table (W5) |
| `config_hash` | 334–343 | Section 4.1 |
| `data_path`, `default_out` | 346–357 | The data file of the run; `runs/<variant>-<core>-<date>` |
| `_typed` | 363–371 | Type check helper for E7 |
| `validate` | 374–642 | Every check of spec Section 7 and revision 3: E1 to E17 (no E12 (c)) and W1 to W7; builds the models and the fuel record; sets the default `spe.frozen_design`; checks E9 over the output folder |
| `_json_state`, `seed_state` | 645–681 | Section 7.1 |
| `_get` | 687–693 | Nested lookup helper |

`resolve` puts `"A"` in `spe.frozen_design` when it is None; `validate` replaces it by the first pickable fresh type of the problem (R8), after the selection and the gene are resolved, and does not count the default as a W3 change.

### 3.5 `gatool/fuel.py` (Appendix D, 307 lines)

The fuel record and the CP fresh gene: technical rules R1 to R8, R11, R13 to R15 (the genomes apply R9, R10 and R12).

| Function | Lines | Role |
|---|---|---|
| `_toybwr`, `_number` | 45–53 | Import of `toybwr.ToyBWR`; the number test of E12 (e) (int or float, not bool) |
| `file_types` | 56–74 | The data file's fuel types in data-file order |
| `check_selection` | 77–109 | E13, E14 and E16 before toybwr loads the selection; the E13 message lists every type |
| `build_models` | 112–133 | `(m, m0)` (Section 2.3) |
| `fresh_types_in_file_order` | 136–153 | The fresh types of the problem in data-file order |
| `_value` | 156–197 | One descriptor or loading and its source (`data`, `table`, `missing`): E12 (b) for a differing descriptor, the table's loading with W7 for a differing loading (decision #15), E12 (e) for a value that is not a finite number or null, or a negative loading |
| `_rows` | 200–203 | The `[fuel.<type>]` rows of the configuration |
| `pickable` | 206–220 | The fresh types without the unpickable ones (R14) |
| `resolve_fuel` | 223–307 | The derived `[fuel]` keys: `fresh`, `descriptors`, `loadings`, `source` and, with `cp`, `gene` (`kind`, `names`, per-type `design`, `bounds`, `unpickable`); E12 (a), E17, W6 |

The loading gene's bounds are the minimum and maximum of each loading over every type of the data file (`m0`'s file, after the table override), never over the selection.  The old gene's bounds are the minimum and maximum over the fresh types of the problem, as in revision 2.  The unpickable types follow from the snap's tie rule: among types with exactly equal gene values, the cheaper wins, then the earlier in data-file order.

### 3.6 `gatool/fom.py` (Appendix E, 183 lines)

The figures of merit, the fitness, the appeal and F_ref.

| Name | Lines | Role |
|---|---|---|
| `PBPR_LIMIT`, `EXTRAPOLATED_KEY` | about 15–22 | The one PBPR limit (1.0 by definition: PBPR is divided by the data file's bundle power limit); toybwr's flag key `L_extrapolated` |
| `extrapolated` | 25–41 | Section 9 |
| `window` | 44–58 | `m.n_steps * m.dE * m.efpd_per_gwdt`, the problem's window end in EFPD |
| `norms` | 61–70 | Per-core normalizations from `m0`: the reference pattern's fresh cost (rounded to 1e-9 M$, a `shortcut:`) and `target_EFPD` |
| `lam` | 73–76 | The AFGA's λ(x): ln x above x_c, its tangent below |
| `figure_values` | 79–94 | Each figure's normalized value per design; the appeal's floor 1e-6 on f_eoc (a `shortcut:`, the SSGA's own guard) |
| `term` | 97–122 | One figure's term in the linear or asymmetric form |
| `_sum` | 125–133 | Sum of the terms of one role |
| `make_fitness` | 136–183 | The callable `fitness(m, r)` the `ssga` evaluators call per cycle; returns F, F_raw, the reference-normalized f_ terms, F_ref, appeal, `efpd_extrapolated` (1.0 or 0.0) and each figure's `v_` and `t_` arrays |

F_ref always uses the default table (spec Section 5.2) with the normalizations of `m0`, whatever table the run selects on.  `eoc` has no upper limit, so an extrapolated cycle length raises F and F_ref (UG Section 9.3, F-0056).

### 3.7 `gatool/genomes.py` (Appendix F, 330 lines)

The genome plug-ins.  Both classes offer the same methods to the loop: `open_groups`, `init_population`, `crossover`, `mutate`, `copy`, `key` (the hall-of-fame key), `evaluate`, `n_eval` and `report`; `CPGenome` adds `debut` and `genome_record`.

| Name | Lines | Role |
|---|---|---|
| `RefGenome` | 30–100 | Wraps `reference_ga.Layout` with the heuristic switches, the fresh-type table of the problem and `m0`; `report` gives the genome (`Genome.as_dict`), the last cycle's loading, the regions and the validity |
| `CPGenome` | 103–243 | Wraps `cpga.CLayout` with the gene of `fuel.gene` and the pickable types; `_frozen_design` (about 150) resolves the frozen design through the snap; `init_population` (about 154) applies the SPE first stage; `debut` (about 196) calls `specpga.debut_genome`; `genome_record` (217–225) writes R12's `fresh` form; `report` (226–243) |
| `_fresh_type_ids` | 246–249 | Fresh-type indices of the problem |
| `check_ref` | 252–278 | Full loading-validity checker for the reference genome: batch counts, fixed regions, each bundle once, cycle-1 supplies, fresh types within the problem's |
| `check_cp` | 281–320 | Full checker for the CP genome: age range, Region 0 and Region 2 rules when on, each bundle once, burned bundles from their source location one cycle older, fresh bundles unexposed and of a fresh type of the problem |
| `repair_counts` | 323–330 | The decoder's repair counts for the run file |

The checkers run over every equilibrium cycle of each reported and fittest design and fill `valid` and `invalid_reasons`.  The face-adjacent once-burned pairs are counted, not checked (F-0042).

### 3.8 `gatool/loop.py` (Appendix G, 153 lines)

The one generation loop (spec Sections 3 and 4).

| Function | Lines | Role |
|---|---|---|
| `roulette_pick` | 21–24 | Two roulette parents, as `reference_ga.run` draws them |
| `ss_pick` | 27–36 | The SSGA's mate choice: the fitness elite with the most appealing of `k_mate` roulette candidates (probability `p_elite`), else a roulette parent and the most appealing of `rest_k` candidates |
| `run_seed` | 39–153 | One seed |

`run_seed` builds the fitness, the genome plug-in and the stage schedule (`stage_of[gen]`, from `spe.debuts`), then:
1. draws generation 0 with `init_population` and evaluates it;
2. for each generation: keeps the `n_elite` fittest designs (stable sort) and, with `ss`, the appeal elite; at an SPE debut fills the rest with newcomers from `debut` (with `debut_parent = both`, the first `(n_new + 1) // 2` from the fitness elite; a `shortcut:` at line 119); otherwise picks pairs, crosses them with probability `p_cross`, mutates each child with probability `p_mut`, and appends children until the population is full;
3. updates the hall of fame (by selection fitness) and the history after each evaluation;
4. returns the reported design (with `ss`, `ssga_bwr.appeal_pick` over the `top_k_final` fittest of the last generation; else the hall-of-fame best), the fittest design, the hall of fame, the history, `n_eval`, `time_s`, the plug-in, the stages, the debuts and the debut draw counts.

The history's `n_feasible` counts designs with `f_pbpr == 0` and `f_sdm == 0` (revision 3, Δ10); `k` has no limit, so it has no term in the count.

### 3.9 `gatool/runner.py` (Appendix H, 412 lines)

| Function | Lines | Role |
|---|---|---|
| `prepare` | 38–48 | Resolve and validate; `check_out=False` skips E9 |
| `git_commit` | 51–75 | HEAD, with `-dirty` when `gatool/`, `ssga/` or `toybwr/` has uncommitted changes; `unknown` outside a checkout or after 10 s |
| `_finite`, `_json` | 78–105 | Strict JSON: NaN and infinities become null; `allow_nan=False` guards the promise |
| `_write_atomic` | 108–122 | `<name>.tmp`, `fsync`, `os.replace`; the temporary file is removed on any failure |
| `_design` | 125–150 | The record of one design (Section 10.2); the figures come from the design evaluated alone (a `shortcut:` at line 131, register row 6f) |
| `_text` | 153–171 | The seed's text report |
| `_one` | 174–184 | One seed in a worker: any exception becomes `run_seed<k>.error.txt` and an error row |
| `_seed` | 187–223 | Builds the models, runs the loop, writes the text file and then the JSON file |
| `_row` | 226–233 | The summary row of a run record; `efpd_extrapolated` is None only for a run file older than the flag |
| `out_tokens` | 236–239 | Tokens of a validated configuration |
| `run` | 242–334 | `gatool.run`: seed states, skip and clean-up, the pool, the summary, the failed-seed messages (no folder lock: a `shortcut:` at line 287) |
| `write_summary` | 337–412 | `summary.json` and `summary.txt` over every complete seed; the two times (decision #10); `n_efpd_extrapolated` |

### 3.10 `gatool/compare.py` (Appendix I, 306 lines)

| Function | Lines | Role |
|---|---|---|
| `generation_columns` | 23–38 | Every 10th generation, the last, and each debut −1, 0, +1 (replaces `GENS`, register row 1e) |
| `by_type_counts` | 41–64 | Per-type counts of a row: `n_fresh_by_type` if present, else every `n_<Capital>` key; the counts must sum to `n_fresh` (revision 3, Δ8.1; register row 10) |
| `CompareError` | 67–68 | Exit-2 refusals |
| `_read`, `_field_error`, `_debuts` | 71–93 | Strict reading with messages that name the file and the field |
| `_load_folder` | 96–148 | One folder: `gatool` (`summary.json`) or a stored module run (`multiseed_summary.json`) |
| `load` | 151–172 | One configuration, pooling folders joined by commas |
| `welch` | 175–179 | Welch's t of two samples |
| `_col` | 182–186 | Column helper |
| `compare` | 189–306 | The refusal of mixed identifiers, the six tables, `comparison.txt` and, when matplotlib imports, `fitness_vs_generation.png` |

### 3.11 `benchmarks/gatool_matrix.py` (planned, M4.5)

The matrix runner of the 12 valid combinations on the three cores (spec Section 10.3, AC-6) is built at M4.5 and is not in the repository at 3bee2b0.  This section is filled from its build note.

## 4. Configuration Internals

### 4.1 The Configuration Hash

`config_hash` (Appendix C, lines 334–343) is the first 16 hex digits of the SHA-256 of the resolved configuration as sorted JSON, without `run.seeds`, `run.workers` and `run.out`, and without the derived `[fuel]` keys (`fuel.DERIVED`: the fuel record follows from the hashed configuration and the data file, which the model identifier names).  Therefore, seeds can be added to a folder and the worker count can change, while any other change makes a foreign seed (E9).  The hash alone does not tell two problems apart; E9 also compares the model identifier.

### 4.2 The W3 Base

W3 compares each user-set path with `variant_defaults(tokens, preset)`.  When the run is named by a preset that keeps its variant (`--preset cpga`, or `--variant cpga`), the preset's changes are part of the base, so `cp.fresh_gene = "enrichment_gd"` is not a change there.  When the run is named by its tokens (`--variant cp`), the base has the loading gene, so the old gene is a change.  The default `spe.frozen_design` is never a change.

### 4.3 The `verified` Flag and `VERIFIED_240_IDS`

`verified_240` (Appendix C, lines 48–67) is true when the combination has stored results (`VERIFIED_240`), the identifier is in `VERIFIED_240_IDS` and has no `.types.` part, and a `cp` run uses the old gene.  `runner.run` adds the W3 condition: `verified` is true only with no W3.  W1 is given when `verified_240` is false; W3 alone does not give W1 (F-0048).  `VERIFIED_240_IDS` holds only `bwr-toy-2.0.0+data.4b40e548443b` at 3bee2b0.  The M4.4 freeze commit adds the frozen 240 identifier, with a comment citing the freeze record, for `ref`, `cp`, `af` and `ss`, and for `cp+spe` only if `specpga` passes spec Section 9.1 on the frozen toybwr (decision #16): **[freeze record]**.

### 4.4 Validation Order

`validate` collects every error and warning before returning, so the user sees all of them at once.  A selection error (E13, E14, E16) is found by `fuel.check_selection` before toybwr loads the selection; the default model is then still built (`build_models(selection=False)`) so the other checks run.  E9 runs last, only when `run.out` is set, and reads every `run_seed*.json` in the folder (a `shortcut:` at line 626: other files carry no configuration).

## 5. Additive Changes to `ssga`

Every change keeps the module's defaults and its run scripts' results (spec Section 2.2).

| Module | Name | Lines | Change |
|---|---|---|---|
| `reference_ga.py` | `Layout` | 67–131 | Heuristic switches (checkerboard, periphery), the region model from `m0`, the fresh-type table of the problem; `cap1`, `cap2` (cycle-1 once- and twice-burned supply) |
| `reference_ga.py` | `fixed_batch_map` | 242–278 | Batch-map repair rules 1 to 3; rule 3 is new and fires only when the periphery is off (UG Section 10.2) |
| `reference_ga.py` | `mutate` | 488–523 | With one fresh type, the "change fresh type" move draws again among the other five |
| `cpga.py` | `CLayout` | 72–180 | Heuristic switches; the gene's names, per-type design values, bounds and pickable types; the reference state from `m0` |
| `cpga.py` | `_scaled`, `snap_design` | 196–210 | The scaled plane and the snap with the cost-then-order tie rule, exact equality |
| `cpga.py` | `Genome` | 216–241 | Gene arrays `dr`, `dth`, `u`, `d`, `dmax`; `as_dict` keeps the `u`, `d` form for the module scripts |
| `cpga.py` | `fresh_draw`, `random_genome` | 244–269 | First draw of the fresh genes: uniform (old gene) or the even draw (Section 6.2) |
| `cpga.py` | `decode`, `express` | 291–485 | Region 0 and Region 2 rules under the switches; the face-adjacent rule over the whole core when the periphery is off |
| `cpga.py` | `mutable_parts`, `mutate`, `_step`, `mutate_never_silent` | 519–586 | The never-silent fresh step to the nearest other type with different values; no fresh mutation with one pickable type |
| `cpga.py` | `evaluate_population`, `Evaluator` | 592–700 | Optional fitness callable; `n_fresh_by_type` |
| `specpga.py` | `check_schedule` … `debut_genome` | 37–138 | Stage checks, the frozen genome, open-group crossover and mutation, debuts (`mutated` keeps the module's draws; `random` uses the even draw) |

## 6. Random-Number Order

### 6.1 One Generator per Seed

`run_seed` makes one generator, `np.random.default_rng(seed)`, and every draw of the seed comes from it in this order: generation 0 (`init_population`, including the SPE frozen shuffle when `spe.frozen_move = "shared"`), then per generation the parent picks, the crossover test and crossover draws, the mutation test and mutation draws, or the debut draws.  The order equals the existing modules' order, which is why each preset reproduces its module's runs.  A seed's result does not depend on the number of workers, the start method, or the order in which seeds run.

### 6.2 The Even First-Generation Draw in Revision 2's Form

`cpga.fresh_draw` (lines 244–259) keeps revision 2's two draws, `rng.random(n)` for each of the two genes.  With the loading gene, the first array `v` gives the type: index `min(floor(v·k), k−1)` over the k pickable types, and both genes are set to that type's loadings; the second array is drawn and not used.  Therefore, the generator's state after the draw equals revision 2's, and every later number of the run is unchanged (technical rule R13, F-0086).  No third gene value and no run-file key is added.  The even draw applies in `random_genome`, in `CPGenome.init_population` when the SPE first stage opens `fresh`, and in the `random` debut; it does not apply in the `mutated` debut.  M3.5b measured a share of 0.507 A in generation 0 on the 240 default problem.

## 7. Files and Resume Internals

### 7.1 Seed States

`seed_state` (Appendix C, lines 661–681) gives a seed one of five states from its files, with `_json_state` (lines 645–658) reading `run_seed<k>.json`: `unreadable` if it is not a JSON object, `foreign` if its `config_hash` or `model_version` differs, else own.  Own with the text file is `complete`; own without it, or no JSON file but the text file, a `.tmp` file or the error file, is `partial`; no file is `absent`.  `validate` turns foreign and unreadable into E9 before any seed starts; `runner.run` skips complete seeds and removes partial seeds' files (Appendix H, lines 287–303).  Only this run's own files are ever removed.

### 7.2 Write Order

`_seed` writes `run_seed<k>.txt` first and `run_seed<k>.json` last, each through `_write_atomic`.  Therefore, the JSON file marks a complete seed, and a stop at any instant leaves each seed complete, partial or absent.  `write_summary` writes the summary the same way.  `os.replace` is atomic on a local POSIX file system; network file systems were not tested.

### 7.3 The Summary's Times

`write_summary` takes the command's start time from `runner.run`: `wall_time_last_command_s` is the time since that start, and `compute_time_s` is the sum of every summarized seed's `time_s` (decision #10).  A seed skipped as complete keeps the `time_s` of the command that ran it.

### 7.4 Resume after a Code Change

A resume after a code change is allowed and not warned about (decision #9).  Each run file carries `git_commit` (with `-dirty`), and a summary row of a run file older than the extrapolation flag has `efpd_extrapolated = None`, shown as `n/a`.

## 8. Workers and BLAS Threads

Seeds run in parallel processes, and each process should use one BLAS thread, or the processes compete for cores.  `gatool/__init__.py` sets the three thread variables before numpy loads, which works when `gatool` is imported first.  If numpy was imported first, its BLAS has already read its thread count.  Therefore, `runner.run` (Appendix H, about lines 306–318) picks the start method from `_NUMPY_FIRST`: `fork` when `gatool` came first (each forked worker inherits one thread), `spawn` when numpy came first (each spawned worker is a new interpreter whose numpy reads the variables `gatool` set).  A spawned worker re-imports the main script, so a numpy-first script must guard its run with `if __name__ == "__main__":` (technical Section 3.6, F-0063; UG Section 5.6).  With one worker the seeds run in the calling process.  The numbers do not depend on the start method; test 13 (`test_start_method.py`) checks both paths.

## 9. The Extrapolation Flag

`fom.extrapolated` (Appendix E, lines 25–41) returns toybwr's own `L_extrapolated` where the evaluation result has it (toybwr 2.2.0 and later), else toybwr's extrapolation condition `keff[:, -1] >= m.k_target`, under which toybwr 2.0.0 and 2.1.0 extrapolate too (F-0081).  The flag is never None in a new run file.  `make_fitness` carries it as 1.0 or 0.0 for the last scored cycle, and `runner._design` writes it as `efpd_extrapolated`.  `fom.window` gives `window_efpd`; the tool fixes no window of its own and adds no cap.  UG Section 9 gives toybwr's measured accuracy and the effect on the fitness.

## 10. Run-File Schema

### 10.1 Top Level of `run_seed<k>.json`

`gatool_version`, `git_commit`, `variant`, `config`, `config_hash`, `model_version`, `core`, `window_efpd`, `data_file`, `verified`, `seed`, `time_s`, `n_eval`, `warnings` (list of [code, message]), `reported`, `fittest`, `hof`, `history`, `stages`, `debuts`, `debut_draws` (`{mean, max}` or null).

### 10.2 A Design Record (`reported`, `fittest`)

`F`, `F_ref`, `appeal` (with `ss`), `pbpr`, `sdm`, `L_efpd`, `cost`, `n_fresh`, `n_once`, `n_twice`, `f_k`, `f_pbpr`, `f_sdm`, `f_eoc`, `f_cost`, `resid_max`, `resid_mean`, `F_at_selection`, `efpd_extrapolated`, `terms` and `values` (per figure), `n_fresh_by_type` (fresh types of the problem in data-file order, zeros included), `pbpr_states`, `cyc_L_efpd`, then the plug-in's report: `genome`, `loading`, `map` (with `design_type` for the CP genome), `region`, `valid`, `invalid_reasons`, `express_converged` (CP), and the CP decoder's repair counts (`n_repair`, `n_rep_chain`, `n_rep_loop`, `n_poor`, `n_offcore`, `mean_snap`) where present.

The CP genome in a design record is R12's form: `{dr, dth, fresh: {<name 1>: [...], <name 2>: [...]}, dmax}`, with the gene's two names (`u235_kg_per_m`, `gd2o3_kg_per_m`, or `enrichment_wt_pct`, `n_gd_rods`).  The reference genome is `{batch3, ftype, perm1, perm2}`.

**Known difference (F-0137).**  The hall of fame (`hof[i].genome`) is written with `Genome.as_dict()` (Appendix H, line 216), which gives the CP genome's fresh part as `u` and `d`, not R12's `fresh` form.  Until F-0137 is settled, a reader of the hall of fame maps `u` and `d` to the gene's first and second names (`config.fuel.gene.names`).

### 10.3 History Rows

`gen`, `best_F`, `mean_F`, `best_F_ref`, `F_ref_of_best`, `n_feasible`, `pbpr`, `sdm`, `L_efpd`, `cost`, `n_fresh`, `n_eval`; with `spe` also `stage` and `debut`; with `ss` also `n_elite_pairs`, `best_appeal`, `app_F`, `app_F_ref`, `app_appeal`.

### 10.4 `summary.json`

`variant`, `config_hash`, `model_version`, `core`, `gatool_version`, `config`, `warnings`, `seeds`, `rows` (one per complete seed, from `_row`), `stats` (mean, SD, minimum and maximum per quantity, including `n_fresh_<type>`), `n_over_limit`, `max_pbpr`, `mean_F_ref_within_limit`, `all_valid`, `wall_time_last_command_s`, `n_efpd_extrapolated`, `compute_time_s`.

## 11. Tests

The tests are in `tests/gatool/` and run with `python3 -m pytest -q tests/gatool` from the repository root (about 9 minutes; the M4.2b suite had 531 passing tests including the `ssga` and `toybwr` tests).  `conftest.py` defines the `slow` marker; slow tests run only with `GATOOL_SLOW=1`.

| File | Covers |
|---|---|
| `test_validation.py` | Every error and warning code and its message; the fuel-table cases of E12 and W7 |
| `test_presets.py` | Preset identity against the stored runs (slow; `cpga`, `reference`, `afga`, `ssga`; `specpga` skipped on toybwr 2.2.0, decision #16) |
| `test_wiring.py` | Each parameter reaches the code; the untried options' short-run wiring (test 12) |
| `test_fuel.py`, `test_selection.py` | The fuel record (R1 to R8, R11, R15) and selections on both genomes |
| `test_genes.py` | The loading gene: bounds, the even draw and its random stream, snap and step ties, one-type rules, W6, the old gene (test 9b) |
| `test_cores.py` | Every combination on every core in a short configuration |
| `test_outputs.py` | Run files, summary, strict JSON, compare tables and figure |
| `test_resume.py` | The five seed states, skip line, partial rerun, added seeds, E9, failed seeds |
| `test_start_method.py` | Fork and spawn paths (test 13) |
| `test_extrapolation.py`, `test_toybwr220.py` | The flag on toybwr 2.2.0 and its fallback; toybwr 2.2.0's interface |
| `test_hardening.py` | Malformed inputs and messages |
| `data/` | `bwr_toy_data_3types.json` (synthetic type C) and `fuel3.toml` (made-up data for generality tests; a `shortcut:` on line 2) |

Test 16, the presets' statistical match on the frozen toybwr (`test_preset_match.py`), belongs to the M4.4 freeze: **[freeze record]**.

## 12. Shortcut Register

Each kept shortcut carries a `shortcut:` comment in the code.  At 3bee2b0 they are:

| Where | What | Register row |
|---|---|---|
| `settings.py:39` | Presets checked against stored runs on the 240 core only | 2a |
| `settings.py:69` | Every default equals the module constant, except `cp.fresh_gene` | 1a |
| `settings.py:478` | SPE only on the CP genome | 6c |
| `settings.py:626` | E9 reads `run_seed*.json` only | 3d |
| `fom.py:67` | Reference cost rounded to 1e-9 M$ | 1d |
| `fom.py:92` | The appeal's floor 1e-6 on f_eoc | 1c |
| `loop.py:119` | `debut_parent = both`: first half rounded up from the fitness elite | 6d |
| `runner.py:131` | Reported figures from the design evaluated alone | 6f |
| `runner.py:287` | No lock against two runs into one folder | (resume) |
| `tests/gatool/data/fuel3.toml:2` | Made-up fuel data for tests | 4 |

The register rows settled by the code (technical Section 5) are 1b, 1e, 1f, 2b (M4.5), 3a, 3b, 3c, 3e, 3f, 6a, 6b, 6e (in part), 7, 8, 9, 10 and 11.  F-0100's Resolution gives the README §4 status table.

## 13. Freeze Placeholders

| Item | Value |
|---|---|
| Frozen gatool commit | [freeze record] |
| Frozen toybwr version and model identifiers (240, 560, 764) | [freeze record] |
| `VERIFIED_240_IDS` at the freeze | [freeze record] |
| `specpga` result of spec Section 9.1 on the frozen toybwr (decision #16) | [freeze record] |
| Line ranges and source listings (Appendices A to I) | [freeze record] |

## Appendices: Source Listings

The appendices hold the full source of each module, with line numbers, from the frozen commit.  They are generated, not typed, with:
```bash
git show <frozen commit>:gatool/<module>.py | cat -n
```
and each appendix states its commit.  Until the freeze they are stubs; the line ranges above are at 3bee2b0.

| Appendix | Module | Lines at 3bee2b0 |
|---|---|---|
| A | `gatool/__init__.py` (with `__main__.py`, 6 lines) | 32 |
| B | `gatool/cli.py` | 171 |
| C | `gatool/settings.py` | 693 |
| D | `gatool/fuel.py` | 307 |
| E | `gatool/fom.py` | 183 |
| F | `gatool/genomes.py` | 330 |
| G | `gatool/loop.py` | 153 |
| H | `gatool/runner.py` | 412 |
| I | `gatool/compare.py` | 306 |
| J | `ssga/` changes (Section 5): `reference_ga.py`, `cpga.py`, `specpga.py` excerpts | [freeze record] |
| K | `benchmarks/gatool_matrix.py` | M4.5 |

## Glossary Proposals

| Term | Definition (plain language) | Example |
|---|---|---|
| Plug-in | One of the four parts the generation loop calls: genome, fitness, mating and schedule. | `CPGenome` |
| Resolved configuration | The user configuration merged over the variant's and preset's defaults, with the derived `[fuel]` keys, as written in every run file. | `config` in `run_seed0.json` |
| Configuration hash | The first 16 hex digits of the SHA-256 of the resolved configuration without the seeds, workers, output folder and derived keys. | `2443543aa9537cef` |
| W3 base | The defaults that W3 compares against: the variant's, plus the preset's changes when the run is named by the preset. | `cpga`'s old gene is not a change |
| Derived `[fuel]` keys | The fuel record the tool computes from the data file and the table: fresh types, descriptors, loadings, sources and the gene. | `config.fuel.gene.bounds` |
| Atomic write | Writing a file to a temporary name and moving it into place, so the real name never holds a half-written file. | `run_seed0.json.tmp` |
| Start method | How the worker pool starts its processes: fork (a copy of the parent) or spawn (a new interpreter). | spawn after `import numpy` first |
| `shortcut:` comment | A code comment that marks a kept simplification of the README §4 register, with its reason and what would replace it. | `runner.py:287` |
| Freeze record | The M4.4 record of the frozen commit, identifiers and preset results that the documentation cites. | — |
