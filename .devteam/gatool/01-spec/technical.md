---
id: SPEC-TECH-001
type: spec-technical
author_role: architect
milestone: M2
version: 1
status: draft
owner: team
inputs: [BRIEF-001, UC-001, SPEC-BEH-001, SPEC-REV3-DELTA, docs/gatool/spec.md rev 2, .quickdev/gatool/bundle, F-0001, F-0002, PLAN-MS-001, toybwr 2.1.0 (commit 2a4b439)]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, technical-writer, release-manager]
---
# Technical specification

## 1. Existing basis

This project hardens a working prototype, so I start from what exists rather than from a literature review (the lean team has no Researcher). I cite these sources as [Bn] in place of [Rn].

| Ref | Source | What it gives the design |
|---|---|---|
| [B1] | `docs/gatool/spec.md` revision 2 (approved) | The behaviour: four axes, 12 valid combinations, every parameter and default, E1 to E12, W1 to W5, outputs, tests (S§8.3), verification (S§9). |
| [B2] | Spec revision 3 delta, `01-spec/spec-rev3-delta.md` (draft) | Selection, descriptors, n-dimensional fresh gene, frozen-design default, batch-map rule 3, resume, per-type counts, cap flags, feasibility criterion. |
| [B3] | Quick-dev bundle `.quickdev/gatool/bundle/` (verdict "works", check round 1) | `README.md` §4 shortcut register; `report.md`; `evidence/` (long-run log: five presets bit-identical to the stored runs, 29 min 54 s on 4 workers; short runs 48 of 48; 169 tests; bad-input log; `batch_map_rule_check.txt`; `ssga_changes.diff`); `check/round-1/` (independent checks C1a to C9a); `calcs/` (preset match, short runs, three-type data, frozen-shuffle repairs). |
| [B4] | Repo code: `gatool/` (9 modules, 1591 lines), `tests/gatool/` (`test_validation.py`, `test_wiring.py`, `data/`), `ssga/` (`reference_ga.py`, `cpga.py`, `specpga.py`, `afga.py`, `ssga_bwr.py`, with the additive changes of [B3]), the repo's GA tests in `tests/` | The code to port and harden. I checked that `gatool/` and `ssga/` in the repo equal the bundle's `src/` copies (no difference besides `__pycache__`). |
| [B5] | toybwr 2.0.0 (repo main, `toybwr/`) and toybwr 2.1.0 (commit 2a4b439 on `claude/project-thread-gibxdl`, read only): `toybwr/model.py`, `checks.py`, `version.py`, `cli.py`, data files, user guide section 2.1, manual Section 4.7, programmer's manual Eq. 10 | The interface: `ToyBWR(path, *, fresh_types=None)`; `m.fresh_types` (sorted); `m.types` (sorted, fresh plus burned types under a selection); `reference_pattern` None under a selection; descriptor keys `enrichment_wt_pct`, `gd2o3_wt_pct`, `n_gd_rods` (E-L16), with `gd2o3_wt_pct` null for A and B; 40 library types E42G0 to E49G8 plus A and B; identifier `bwr-toy-<version>+data.<12 hex>[.types.<12 hex>][.local]`; E-L18 for bad selections; E-E12 for a fresh position with an unselected type; the cycle-length rule (interpolation inside the depletion window, at most two extra steps past it). |
| [B6] | `02-plan/milestones.md` version 2, F-0001 (closed, option 2), F-0002 | M3 prototypes (M3.1 n-dimensional gene, M3.2 selection, M3.3 resume), M4.1 to M4.6, the long-run budget and the freeze rule. |

Facts I checked in [B5] that the design rests on:
1. On all three 2.1.0 data files the fresh inventory is A and B, and the once- and twice-burned inventory holds both A and B (240: 12 + 12 each; 560: 28 + 28; 764: 38 + 38). So under any selection, `m.types` still contains A and B.
2. A and B have `enrichment_wt_pct` 4.2 / 3.6, `n_gd_rods` 8 / 5 and `gd2o3_wt_pct` null; these equal the CPGA's `DESIGN_UD`. Library types with Gd all have `n_gd_rods` = 12; the G0 types have 0.
3. The cycle length is `L_efpd = L * m.efpd_per_gwdt`, with L interpolated inside the window `[0, m.n_steps * m.dE]` GWd/t and extrapolated at most `2 * m.dE` past it (2.1.0 `model.py` lines 976 to 1007; manual Section 4.7). With `n_steps` = 7, `dE` = 2.5 GWd/t and `efpd_per_gwdt` = 1000 × 0.18 / 4.6, the cap is 880.43 EFPD, which the toybwr manual reports for the 560 and 764 reference patterns.
4. `m.n_steps`, `m.dE`, `m.efpd_per_gwdt` and `m.k_target` are public attributes in both 2.0.0 and 2.1.0, and the result of `evaluate_loading` carries `keff` (P, S + 1).
5. matplotlib 3.11.2 is now importable in this environment (the plan's risk 6 assumed it was not).

## 2. Approach and structure

1. **Port in place, change little.** The prototype already lives in the repo and reproduces the five presets bit for bit [B3]. I keep its structure: one generation loop with four plug-ins, one figures-of-merit table, one settings module. Every change below is one of: a README §4 shortcut replaced (AC-9), a revision 3 behaviour [B2], or a test the spec asks for.
2. **Two models when a selection is active.** The tool builds `m = ToyBWR(path, fresh_types=sel)` for every evaluation and `m0 = ToyBWR(path)` for the regions, the CP reference state and the normalizations. Without a selection, `m0 is m` and the code path is the prototype's.
3. **Fresh types by name, indices local.** Each genome holds a table of the fresh types of the problem, in data-file order, and maps each to its index in `m.types` once, at build time. On the default problem the two orders are the same (A, B), so every index and every random draw is unchanged.
4. **Descriptor table resolved once, before any seed.** Validation resolves the kept descriptors and their values for the fresh types of the problem and stores them in the resolved configuration (`fuel.descriptors`, `fuel.design`), so `check` prints them, the configuration hash covers them, and the genome reads them without touching the data file again.
5. **Files written atomically, seeds resumable.** Each seed writes to temporary names and renames them into place, the JSON file last. The JSON file is the mark of a complete seed.
6. **Nothing about the depletion window is fixed in the tool.** It reads the window from the model's attributes and flags designs past it (Section 6).

## 3. Components

For each component I give the interface, responsibilities, riskiest assumption, and the reuse-ladder rung (B0.2 rule 6). File paths are in the repo. "New" means code that does not exist in [B4].

### 3.1 `gatool/settings.py` (changed)
- **Interface:** unchanged public functions `resolve(user)`, `validate(cfg, info, model=None)`, `config(...)`, `config_hash(cfg)`, `parse_set`, `load_toml`; `DEFAULTS["fuel"]` gains `fresh_types=None` and the A and B rows renamed to `enrichment_wt_pct`, `n_gd_rods`.
- **Responsibilities:** defaults and presets; E1 to E16 and W1 to W5; `validate` calls `fuel.build_models` and `fuel.resolve_descriptors` (3.2) and writes the resolved `fuel.descriptors`, `fuel.dropped`, `fuel.design` and `spe.frozen_design` into `cfg`; E9 extended to the model identifier and to readable-but-foreign seeds (Section 7).
- **Riskiest assumption:** that the derived keys (`fuel.descriptors`, `fuel.dropped`, `fuel.design`, the default `spe.frozen_design`) can live in `cfg` without side effects. Two effects must be handled: W3 must ignore them, as the prototype already ignores the default `spe.frozen_design`; and the configuration hash changes against folders written by the prototype, so E9 refuses those folders, which is correct (another tool version wrote them). Stored module results have no hash and are not affected.
- **Rung:** 2 (extend the existing module).

### 3.2 `gatool/fuel.py` (new, small)
- **Interface:** `build_models(cfg) -> (m, m0)`; `resolve_descriptors(cfg, m) -> (names, design, dropped, errors)`; `fresh_types_in_file_order(m) -> list[str]`.
- **Responsibilities:** E13, E14 and E16 before any model is built (check the names against the data file's `fuel_types` and check that `ToyBWR.__init__` accepts `fresh_types`, by `inspect.signature`); build `m` and `m0`; E8 for any other load failure, with toybwr's message; the descriptor rules of Δ4.1 (data file first, `[fuel.<type>]` for missing or null values, cross-check, drop null and [F-0003] one-value descriptors, order by the data file's record key order then the table's); E12 (a) to (c); the default `spe.frozen_design`.
- **Riskiest assumption:** that reading `m.data["fuel_types"]` key order gives the data-file order (Python's `json` keeps key order; toybwr keeps `data` as loaded [B5]).
- **Rung:** 6. Settings is already 534 lines and both validation and the genomes need these functions; one small module is simpler than threading them through `settings.py`. Alternative considered: inside `settings.py` (rejected for the reason above).

### 3.3 `gatool/fom.py` (changed)
- **Interface:** `make_fitness(fom_cfg, model, model0)`; `norms(model0)`; new `PBPR_LIMIT = 1.0` (the one place); `window(model) -> (window_efpd, cap_efpd)`.
- **Responsibilities:** as now, plus: normalizations from `m0`; per design `efpd_beyond_window = keff[:, -1] >= m.k_target` and `efpd_at_cap = L_efpd >= cap_efpd - 1e-6` (Section 6).
- **Riskiest assumption:** that `keff` of the last scored cycle reaches the fitness callable unchanged in both evaluators (it is in `evaluate_loading`'s result, which both pass on [B4]).
- **Rung:** 2.

### 3.4 `gatool/genomes.py` (changed)
- **Interface:** `RefGenome(model, model0, cfg, fitness)`, `CPGenome(model, model0, cfg, fitness, spe=None)`; same plug-in methods as now.
- **Responsibilities:** pass `m0` and the fresh-type table to the `ssga` layouts; full loading-validity checker (replaces the partial one, Section 5 item 3f): reference genome: batch counts, fixed regions, each bundle loaded once, cycle-1 supplies respected, fresh types within the problem's; CP genome: age range, Region 0 and Region 2 rules when on, no face-adjacent once-burned pair in the adjacency zone when on, each bundle once, fresh types within the problem's.
- **Riskiest assumption:** that the CP cycle 1 computed on `m0` (fresh A and B) can be carried into cycles 2 to N on `m`: the once-burned A and B bundles must map to indices of `m.types` by name. Fact 1 of Section 1 makes this true for the released files; for another data file whose reference pattern uses a type absent from its burned inventory, the mapping fails, and the tool must report E8 with a clear message rather than crash. M3.2 tests the released case; M4.2 adds the E8 case.
- **Rung:** 2.

### 3.5 `gatool/loop.py` (changed)
- **Interface:** unchanged `run_seed(cfg, model, seed, verbose)`; takes `model0` as well.
- **Responsibilities:** history feasibility count by the Δ10 criterion (f_pbpr = 0 and f_sdm = 0); empty fresh group handling [F-0003].
- **Riskiest assumption:** none new; the loop's draw order is what keeps the presets exact, and the M4.4 preset tests guard it.
- **Rung:** 2.

### 3.6 `gatool/runner.py` (changed)
- **Interface:** `run(user, verbose=False) -> rows`; `write_summary(od, wall=None)`; new private `_seed_state(od, k, hash, model_id) -> "complete" | "partial" | "absent" | "foreign"`.
- **Responsibilities:** resume (Section 7); atomic writes; worker error capture (each worker catches every exception, writes `run_seed<k>.error.txt`, returns a failure row; `run` ends with exit code 1 through the CLI); warnings printed once (the CLI prints, `run` does not); per-type statistics over the fresh types of the problem; cap counts; `git_commit` plus `-dirty` when `git status --porcelain -- gatool ssga` is not empty.
- **Riskiest assumption:** that `os.replace` is atomic on the cloud file system, so a stopped run never leaves a half-written `run_seed<k>.json` (true on a local POSIX file system; M3.3 shows the stop-and-resume identity on this machine).
- **Rung:** 2 and 3 (`os.replace`, `tempfile`).

### 3.7 `gatool/compare.py` (changed)
- **Interface:** unchanged `compare(specs, out=None)`, `load(spec)`.
- **Responsibilities:** per-type columns over the union of types in order of first appearance; the stored-run reader rule of Δ8.1 (`n_fresh_by_type`, else `n_<Name>` keys starting with a capital letter, checked against `n_fresh`); generation columns follow the runs: every 10th generation, the last one, and each SPE debut minus one, debut and debut plus one (this gives the stored table's columns at 75 generations with a debut at 25, plus 70); cap counts and marks; figure when matplotlib imports.
- **Riskiest assumption:** that no stored module result has a capitalised `n_` key that is not a fuel type. I checked the five stored summaries: their `n_` keys are `n_A`, `n_B` and lower-case counts only. The sum check catches any later exception.
- **Rung:** 2.

### 3.8 `gatool/cli.py`, `gatool/__init__.py` (changed)
- **Interface:** `--fresh-types SPEC` on `check` and `run`; exit codes 0 (done), 1 (some seeds failed), 2 (validation, input or compare refusal).
- **Responsibilities:** file-specific messages: TOML errors with file, line and column (`tomllib.TOMLDecodeError` carries them); unreadable run folders with the file name and reason; `__version__` from `0.1.0-poc` to `1.0.0` at M7 (`1.0.0.dev0` until then).
- **Riskiest assumption:** none.
- **Rung:** 2.

### 3.9 `ssga/reference_ga.py` (additive, defaults unchanged)
- **Interface:** `Layout(m, checkerboard=True, twice_burned_periphery=True, region_model=None, fresh_types=None)`; `fixed_batch_map` unchanged (rule 3 kept).
- **Responsibilities:** regions from `region_model` (`m0`) when given; fresh-type genes over `len(fresh_types)` with an index map to `m.types`; `n_fresh_by_type` over the fresh types; `cap1`, `cap2` from `m`'s burned inventory (unchanged by a selection).
- **Riskiest assumption:** that `random_genome`'s draw `rng.integers(0, n, Lf)` with n = number of fresh types gives the same draws as today when n = `len(m.types)` = 2 (it does, by construction, on the default problem).
- **Rung:** 2.

### 3.10 `ssga/cpga.py` and `ssga/specpga.py` (additive, defaults unchanged)
- **Interface:** `CLayout(m, ..., design=None, descriptors=None, ref_model=None)` where `design` maps fresh type to a tuple of D values and `descriptors` names them; `cl.design` (n_fresh, D), `cl.bounds` (D, 2); `Genome(dr, dth, u, d, dmax)` keeps its five-argument form and its `u`, `d` attributes for D = 2 (the repo's `tests/test_cpga.py` and `tests/test_specpga.py` use them and must pass unchanged, AC-8), plus a D-row `fresh` array for any D.
- **Responsibilities:** n-dimensional draw, clip, scale, snap (ties: cost, then data-file order), never-silent fresh step, blend crossover and debut, each looping over descriptors in order so that D = 2 repeats today's draws; reference state from `ref_model`; drop the label-text check of `CLayout` (it compares `f"{u:.1f} wt%"` and `f"{int(d)} Gd"` with the label, which fails for the library's "no Gd" labels; the data-file descriptors and the E12 cross-check replace it); [F-0003] D = 0 removes the fresh parts from `mutable_parts`.
- **Riskiest assumption:** that the n-dimensional code keeps every random draw and every floating-point sum of the two-descriptor code (for example the snap distance as a sum of two squares). M3.1 tests it bit for bit on seeds 0 and 1 of `cp` and `specpga`.
- **Rung:** 2.

### 3.11 `benchmarks/gatool_matrix.py` (new, M4.5 only)
- **Interface:** `python benchmarks/gatool_matrix.py --block {240,240-demo,560,764} --budget-min 95 --workers 4`.
- **Responsibilities:** list the configurations of a block (S§10.3 items 2 to 4), and run their missing seeds through `gatool.run` in waves of `workers` seeds, stopping before a wave whose estimated time would pass the budget (Section 7.3).
- **Riskiest assumption:** that per-seed times stay within Table 20's estimates (the budget uses the slowest estimate per core).
- **Rung:** 6; the repo's `benchmarks/run_*.py` are the pattern. Alternative: a shell loop of `gatool run` commands (rejected: it cannot stop between waves).

### 3.12 Tests (`tests/gatool/`)
Section 9.

## 4. Minor milestones M4.1 to M4.6: one instrumental goal each

| Id | Instrumental goal | Input | Output | Done when |
|---|---|---|---|---|
| M4.1 | The ported code is hardened and the shortcut register is settled. | This spec Sections 3 and 5; bundle README §4; `gatool/`, `ssga/`, `tests/` | Code changes in `gatool/` (warnings once, worker error capture with exit code 1, atomic writes, specific file and TOML messages, full loading-validity checker, `PBPR_LIMIT` in one place, Δ10 feasibility count, E9 on model identifier (F-0004), git dirty flag, version string); `build/notes/M4.1.md` with each README §4 item's disposition and the rung taken | Every row of Section 5 marked "replace" for M4.1 is done and tested; every "keep" row has its reason in the build note and a `shortcut:` comment in the code; the repo's tests and `tests/gatool/` pass (AC-8). |
| M4.2 | Fuel types are never hard-coded and the user picks them per problem. | Sections 3.2, 3.4, 3.9, 3.10; M3.1 and M3.2 prototypes and notebooks; toybwr 2.1.0 (main, or the read-only branch checkout); F-0003 answer | `gatool/fuel.py`; n-dimensional gene in `ssga/cpga.py`, `ssga/specpga.py`; selection in `ssga/reference_ga.py`; synthetic three- and four-type data files with three descriptors in `tests/gatool/data/`; tests; `build/notes/M4.2.md` | AC-4 and AC-5 tests pass on the synthetic libraries and on the 2.1.0 library (Section 9 items 8, 9); `cp` and `specpga` stay bit-identical to the stored runs on seeds 0 and 1; E12 to E16 each refused with its message. |
| M4.3 | Validation, outputs, resume and compare are complete. | Spec S§7, S§8, Δ7 to Δ9; M3.3 prototype and notebook; Sections 3.6, 3.7, 6, 7 | Resume, cap flags and counts, per-type summary and compare columns, stored-run reader, generation columns, figure; tests; `build/notes/M4.3.md` | One test per error and warning passes (AC-2); resume identity test passes; compare tests pass (per-type counts, stored A and B, mixed identifiers refused, figure written); cap-flag test passes. |
| M4.4 | The integrated tool reproduces the presets, and the numbers are frozen. | Built code; test plan; stored 240-core results; F-0001 answer; the toybwr version on main | `build/calcs/preset_match.md` (C13, Markdown per the plan); `build/calcs/toybwr_identity.md`; integration test results; `build/notes/M4.4-freeze.md` (the freeze record, Section 8) | Every preset passes S§9.1 under F-0001 option 2; the freeze record names the gatool commit, the toybwr version, the three model identifiers and the cap check; the Team Lead declares the freeze. |
| M4.5 | The 10-seed results exist for the report. | Frozen code and toybwr (M4.4 freeze record); `benchmarks/gatool_matrix.py` | `results/gatool/<block>/<variant>/` run folders; compare tables per core; `build/calcs/run_matrix.md` | 12 × 10 seeds on each of 240, 560 and 764, plus the five configurations × 10 seeds of S§10.3 item 4 (410 seeds) present; every run file carries the frozen commit and one model identifier per core; S§9.2 checks pass; QA reran one cell per core. |
| M4.6 | The general docs exist. | This spec, the behaviour layer, CLI help, use cases, Δ6.1 | `docs/general/user-guide.md`, `docs/general/programmers-manual.md` drafts | Every command, option, parameter, error, warning and module is covered, in Pete's voice with "the developers"; the user guide shows batch-map rule 3 with a worked example and the resume procedure. |

## 5. Disposition of the README §4 shortcuts (AC-9)

I list every row of the bundle's register, split into its items. "Replace" items are built in the milestone named; "keep" items stay, with the reason written in the build note and a `shortcut:` comment.

| # | Register row and item | Disposition | Reason or replacement | When |
|---|---|---|---|---|
| 1a | Hard-coded values: every default equals the module constant | Keep | The spec requires defaults equal to the existing modules (S§5); that is the verified baseline. | M4.1 |
| 1b | Hard-coded values: PBPR limit 1.0 in `fom.py`, `runner.py`, `compare.py` | Replace (one constant) and keep its value | PBPR is the peak bundle power divided by the data file's `bundle_power_limit_MWt`, so the limit is 1 by definition and already follows the data file. I replace the three copies by `fom.PBPR_LIMIT` with that reason in its comment. Reading a second number from the data file would add nothing. | M4.1 |
| 1c | Hard-coded values: appeal floor 1e-6 on f_eoc | Keep | It is the SSGA's own guard against division by zero; changing it would break the `ssga` preset's identity. | M4.1 |
| 1d | Hard-coded values: reference cost rounded to 1e-9 M$ | Keep | It makes the 240 core give exactly 28.8 M$ (the float sum is 28.799999999999997), which keeps the presets bit-identical; it is far below any real cost difference. | M4.1 |
| 1e | Hard-coded values: compare's generation columns (`GENS`) | Replace | Columns follow the runs' generations and debuts (Section 3.7). | M4.3 |
| 1f | Hard-coded values: version string `0.1.0-poc` | Replace | `1.0.0.dev0` now, `1.0.0` at release. | M4.1, M7 |
| 2a | Single case: presets checked against stored runs on the 240 core only | Keep | Stored results exist only there (S§9.1, S§9.2); the larger cores get the internal checks of S§9.2. | M4.4, M4.5 |
| 2b | Single case: 560, 764 and three-type file got short runs only; cp+ss+spe 10 seeds on 240 only | Replace | The M4.5 matrix runs every valid combination 10 seeds on every core (AC-6). | M4.5 |
| 2c | Single case: frozen-shuffle repairs counted in generation 0 only | Keep | It answered S§5.7's question (S9); the report states it is a generation-0 count. | M6 |
| 3a | Error handling: any data-file load failure reported as E8 | Replace | E13, E14, E16 for selection faults before loading; E8 keeps toybwr's message for the rest (Δ2.5). | M4.2 |
| 3b | Error handling: file and TOML parse errors print the exception type and text | Replace | Messages name the file and, for TOML, the line and column. | M4.1 |
| 3c | Error handling: compare reports an unreadable run file generically | Replace | The message names the file and the reason. | M4.1 |
| 3d | Error handling: E9 reads only `run_seed*.json` | Keep, extended | Only seed results carry a configuration; other files are rewritten (summary) or not results. E9 now also checks the model identifier (F-0004), and resume adds the partly-written rules (Section 7). | M4.3 |
| 3e | Error handling: an exception in a worker ends the run with a traceback | Replace | Per-seed capture, error file, exit code 1, rerun on resume (Δ11 item 2). | M4.1 |
| 3f | Error handling: validity checks only batch counts and fixed regions (reference) and age range and Region 0/2 rules (CP) | Replace | Full decoder-rule checker (Section 3.4), needed by S§8.3 item 5 and S§9.2. | M4.1 |
| 4 | Made-up data: three-type file with type C, `fuel3.toml` | Keep for tests, extend | Synthetic files test generality only (S§6 asks for them). I add a four-type file and a three-descriptor file; the 2.1.0 library is the real case. The `[fuel.C]` keys move to the data file's descriptor names. | M4.2 |
| 5 | Mocks: none | Nothing to do | — | — |
| 6a | Generality: exactly two descriptors per type | Replace | n-dimensional gene (Δ3.3). | M4.2 |
| 6b | Generality: descriptors not read from the data file, not cross-checked | Replace | Δ4.1. | M4.2 |
| 6c | Generality: SPE only on the CP genome | Keep | The spec reserves SPE on the reference genome for future work (S§11). | — |
| 6d | Generality: with `debut_parent = both` the first half rounded up comes from the fitness elite | Keep, documented | The spec says "half"; an odd count needs a rule, and this one is stated in the user guide. | M4.6 |
| 6e | Generality: `n_elite > 1`, `debut_parent = both`, `debut_mode = random`, `cp.mutation = gaussian` ran only in validation or not at all | Replace in part | Each gets a short-run wiring test (Section 9 item 12). Long runs of them are not in S§10.3, so the report states they were not run at length. | M4.3 |
| 6f | Generality: the reported design's figures come from the design evaluated alone (differs by up to 1e-5 in F from the batch value) | Keep | It matches the module run scripts, so the stored-result comparison is like for like; `F_at_selection` keeps the GA's value. Stated in the programmer's manual. | M4.6 |
| 6g | Generality: `frozen_move_repairs.py` wraps `cpga.express` for one call | Keep | A quick-dev calculation script, not product code; not ported. | — |
| 7 | Additive changes to `ssga`: port to the repo; batch-map rule 3 not in the spec | Replace (statement) | Already in the repo [B4]; rule 3 stated in spec rev 3 (Δ6.1, OQ-4) and shown in the user guide. | M2 (done here), M4.6 |
| 8 | matplotlib not installed, so no figure | Replace | matplotlib 3.11.2 now imports here; compare writes the figure, and its test skips with a message only where matplotlib is missing. | M4.3 |
| 9 | Hard-coded values: feasibility count criterion f_pbpr = 0, f_sdm = 0, f_k < 1e-3 (Checker) | Replace | Stated in spec rev 3 from Table 4's limits (Δ10). | M4.1 |
| 10 | Generality: compare's stored-run reader maps counts to A and B (Checker) | Replace | Δ8.1 rule (Section 3.7). | M4.3 |
| 11 | Report "other things noticed": `gatool run` prints each warning twice (Checker) | Replace | Printed once (B-4.9). | M4.1 |

## 6. Depletion window, EFPD cap and cap hits (answers F-0002)

1. **Nothing fixed in the tool.** The tool takes every cycle quantity from the model it built: the target from the data file through `m0` (as now), the states counted for PBPR from the result's `n_lim` (as now), the window as `window_efpd = m.n_steps * m.dE * m.efpd_per_gwdt`, and the cap as `cap_efpd = window_efpd + 2 * m.dE * m.efpd_per_gwdt`. The factor 2 is toybwr's documented extrapolation limit ("by at most two further steps", toybwr manual Section 4.7; `ToyBWR._cycle_length`), not a choice of the tool. toybwr does not expose it as an attribute, so the tool reads the attributes and applies toybwr's documented rule, and the toybwr freeze (Section 8) checks the result against toybwr itself. I also note, for the toybwr thread, that a public attribute for the longest reported cycle would remove this step; this project does not change toybwr.
2. **Two flags per design.** `efpd_beyond_window` is true when the hot ARO k-eff at the last depletion state is at or above `m.k_target`; it needs no constant at all and is the primary flag (the cycle length is then an extrapolation). `efpd_at_cap` is true when `L_efpd >= cap_efpd - 1e-6`; such a design's EFPD and cost per EFPD are lower bounds. Both go into each design record; the run file records `window_efpd` and `cap_efpd`; the summary counts both for the reported designs; compare prints the counts per configuration and marks each such seed.
3. **No change to the fitness.** The GA sees no gradient on cycle length at the cap; I report it and do not change the search (F-0002 asks for reporting, and a change would alter the verified fitness).
4. **If toybwr lengthens the window** (the toybwr thread's F-0561), `n_steps` or `dE` change in the data file or code; the tool follows without change, and the new identifier keeps such runs apart.
5. **Measurement.** M3.2 measures the share of random and GA loadings at the cap per tested selection on the toybwr commit it records. M4.5 reports the counts for the default problem matrix (the 560 and 764 reference patterns are at the cap, so cap hits are likely there).

## 7. Resume design and long-run chunking

### 7.1 Seed states
For seed k in folder `od`, with this configuration's hash h and model identifier v:
- **complete**: `run_seed<k>.json` parses, has `config_hash == h` and `model_version == v`, and `run_seed<k>.txt` exists → skipped, one printed line.
- **foreign**: `run_seed<k>.json` parses but has another hash or identifier → E9 (checked for every `run_seed*.json` in the folder, before any seed starts).
- **unreadable**: `run_seed<k>.json` exists but does not parse → E9 (never overwritten; with atomic writes only an outside hand can make one).
- **partial**: no `run_seed<k>.json`, but `run_seed<k>.txt`, `run_seed<k>.*.tmp` or `run_seed<k>.error.txt` exists → those files are removed, and the seed runs from scratch.
- **absent**: no file → runs.

### 7.2 Writing
Each worker writes `run_seed<k>.txt.tmp` then `os.replace` to `run_seed<k>.txt`, then `run_seed<k>.json.tmp` then `os.replace` to `run_seed<k>.json`. The summary is written the same way at the end of `run`, over every complete seed. A stop at any instant leaves each seed complete, partial or absent. I rejected a folder lock file: it adds stale-lock handling after a killed session for a case (two commands into one folder at once) that the user guide can simply forbid.

### 7.3 Chunking the long runs
1. The cloud session stops background work after 2 hours. The unit of work is one seed; the chunk is one invocation of `benchmarks/gatool_matrix.py --budget-min 95 --workers 4`, which runs the missing seeds of a block in waves of 4 seeds and starts a wave only if `elapsed + wave estimate <= budget`. The wave estimate is the slowest per-seed time for that core from S-Table 20 (240: 2.1 min; 560: 8 min; 764: 13 min), replaced by the measured mean once a wave has run. When the estimates hold, a chunk ends within 95 minutes; even a last wave that runs a full 13 minutes over its estimate ends by about 108 minutes, under 2 hours.
2. If a chunk is killed anyway, the next invocation resumes: complete seeds are skipped, partial ones rerun.
3. Each configuration's seeds go to its own folder `results/gatool/<block>/<variant>/`, so E9 protects every folder.
4. Expected chunks (from the plan's budget [B6], 4 workers): the 240 block of 120 seeds and the 50 demonstration seeds fit in one or two chunks; the 560 block (120 seeds, 30 waves of up to 8 minutes, about 4 hours) takes 3 chunks; the 764 block (120 seeds, about 5 to 6.5 hours) takes 4 to 5 chunks. The `run_matrix` notebook records the actual times. Total about 9 to 11 hours, as planned.

## 8. Numerics freeze and toybwr freeze at M4.4

1. **What freezes.** The numeric code: `ssga/` and `gatool/` (`fom.py`, `genomes.py`, `loop.py`, `fuel.py`, `settings.py` defaults); and the toybwr version on main when M4.4 exits (OQ-1).
2. **Procedure.**
   1. Record the toybwr version: `toybwr.version.MODEL_VERSION`, `RELEASED_DATA_SHA256`, and the model identifier of each core's default problem, in `build/notes/M4.4-freeze.md`.
   2. Cap check: compute `cap_efpd` (Section 6) for each core and compare it with `L_efpd` of the 560 and 764 reference patterns evaluated by toybwr; they must agree to 1e-6 EFPD (toybwr's manual reports both at the cap). If they do not, toybwr changed its extrapolation rule; stop and re-plan.
   3. F-0001 option 2: if the identifier is not `bwr-toy-2.0.0+data.4b40e548443b`, run seed 0 of each preset with this commit on both toybwr 2.0.0 (a read-only `git worktree` of main at dbd6484, never the working tree) and the frozen toybwr, and require bit-identical run files except the identifier and run-time fields (`build/calcs/toybwr_identity.md`). Only then may `preset_match` compare against the stored results.
   4. Run the preset match (`build/calcs/preset_match.md`) and the integration tests.
   5. Commit; record the commit hash and the `git status` of `gatool/` and `ssga/` (must be clean) in the freeze record. The Team Lead declares the freeze.
3. **After the freeze.** Every M4.5 run file must carry the frozen commit (no `-dirty`) and the frozen identifier; the `run_matrix` notebook checks this for every file. Any later change to the frozen code that can change a number forces a rerun of the affected cells, and the freeze record gets a dated addendum. Documentation and test-only changes do not.
4. **If toybwr 2.1.0 changes materially before the freeze** (for example F-0561), the plan returns to the standard track and M4.2 is re-planned (milestone plan).

## 9. Test strategy (S§8.3 and revision 3)

Tests go in `tests/gatool/`. Short runs use the S§8.3 short configuration (population 10, 3 generations, 2 cycles, SPE debut at 2). Long tests are marked `slow` and run at M4.4 and M5.

| # | Test (S§8.3 item, or new) | What it checks | Data |
|---|---|---|---|
| 1 | Validation (S§8.3.1) | One test per E1 to E16 and W1 to W5, exit code 2, all errors listed at once, folder unchanged for E9 | 240 core; synthetic files |
| 2 | Wiring (S§8.3.2) | Each parameter reaches its component; F_ref unchanged by `[fom]` | 240 core |
| 3 | Every core (S§8.3.3) | 12 combinations × 3 cores, model identifier per core | released files |
| 4 | Fuel library (S§8.3.4) | 12 combinations on three- and four-type synthetic files; one count per type | `tests/gatool/data/` |
| 5 | Heuristics (S§8.3.5) | Each switch, each genome, each core: valid loading every cycle (full checker), only the named locations change; rule 3 never fires with the periphery on (2000 random maps per core) | released files |
| 6 | Determinism (S§8.3.6) | 1 vs 4 workers identical | 240 core |
| 7 | Reported design (S§8.3.7) | SS reported vs fittest rules | 240 core |
| 8 | Selection (new, Δ11.3 item 8) | 12 combinations with a Gd-only selection and with a mixed selection on each core; regions and reference state equal the default model's; fresh types within the selection; identifier has the selection part | toybwr 2.1.0 (skipped with a message on 2.0.0) |
| 9 | Descriptors (new, item 9) | Three-descriptor synthetic library; null descriptor dropped and shown; [F-0003] one-value descriptor dropped, single type, indistinguishable types (E12); cross-check conflict (E12); default problem gives `enrichment_wt_pct`, `n_gd_rods` | synthetic; 2.1.0 |
| 10 | n-dimensional identity (new) | `cp` and `specpga` presets bit-identical to stored seeds 0 and 1 | stored results |
| 11 | Resume (new, item 10) | Stop after k seeds (and a seed with only its `.tmp` and `.txt`), rerun: files equal an unbroken run except Δ7.1 item 6 fields; E9 for another hash, another identifier, an unreadable file | 240 core |
| 12 | Untried options (new) | `n_elite = 3`, `debut_parent = both`, `debut_mode = random`, `cp.mutation = gaussian` each run the short configuration | 240 core |
| 13 | Worker failure (new) | A seed made to raise writes its error file, other seeds complete, exit code 1, rerun completes it | 240 core |
| 14 | Cap flags (new, item 11) | A loading past the window carries `efpd_beyond_window`; one at the cap carries `efpd_at_cap`; `window(m)` follows `n_steps` and `dE` in a modified data file | 560 reference pattern; synthetic file with other `n_steps` |
| 15 | Compare (new) | Per-type columns; stored A and B reader; bad sums refused; mixed identifiers refused; figure written | stored results; runs from test 3 |
| 16 | Presets (slow, S§9.1) | Five presets, stored seeds, Welch and generation checks | stored results |
| 17 | Repo tests (AC-8) | `tests/` unchanged, pass | — |

## 10. Alternatives considered

1. **Selection by filtering inside the tool instead of `ToyBWR(fresh_types=...)`.** Rejected: toybwr 2.1.0 builds the inventory, prices the fuel and stamps the identifier; doing it in the tool would duplicate toybwr and lose the identifier part [B5].
2. **CP reference state from the selected model (for example its cheapest or first type).** Rejected by OQ-2 as approved: it would make the snap order depend on the selection.
3. **Drop the tool's descriptor table once toybwr gives descriptors.** Rejected: a 2.0.0 data file has none, and OQ-1 allows the runs to use 2.0.0 [B2].
4. **Rename the old descriptor keys with aliases (`u235_wt`, `n_gd`).** Rejected as speculative code; only the test file `fuel3.toml` used them.
5. **One JSON file per run with a "done" flag instead of atomic renames.** Rejected: a flag inside a half-written file is not readable; the rename is the standard way.
6. **Cap from a constant 880 EFPD.** Rejected: that is the hard-coding F-0002 warns against.

## 11. Supporting calculations

| Notebook | Status | Use |
|---|---|---|
| `.quickdev/gatool/bundle/calcs/preset_match.py`, `short_runs.py`, `frozen_move_repairs.py`; `evidence/batch_map_rule_check.txt` | Existing [B3] | Baseline identity; rule 3 frequency (106 of 2000) cited in Δ6.1 |
| `build/calcs/nd_gene_identity.md` (M3.1) | Planned | Bit identity of the n-dimensional gene |
| `build/calcs/fuel_selection_smoke.md` (M3.2) | Planned | Selection runs; cap-hit shares; 2.0.0 vs 2.1.0 one-seed identity |
| `build/calcs/resume_identity.md` (M3.3) | Planned | Stop-and-resume identity |
| `build/calcs/preset_match.md`, `build/calcs/toybwr_identity.md` (M4.4) | Requested | Freeze evidence (Section 8) |
| `build/calcs/run_matrix.md` (M4.5) | Requested | Matrix completeness, chunk times, cap counts, S§9.2 checks; must also compute the cap value of Section 1, fact 3, from the data file |

I make no new engineering claim in this document without one of these: the cap value and chunk estimates above are arithmetic on toybwr's data and the plan's measured times, and M3.2 and M4.5 record them in notebooks.

## 12. Risks (ranked)

| Rank | Risk | Effect | Mitigation | Trigger |
|---|---|---|---|---|
| 1 | toybwr 2.1.0 changes before the freeze (F-0561 may lengthen the window; interface changes) | M4.2 rework; numbers change | Nothing in the tool fixes the window (Section 6); cap check at the freeze; standard track if material | toybwr branch head moves past 2a4b439 |
| 2 | The n-dimensional gene changes a random draw or a float sum | Presets no longer bit-identical; AC-3 by statistics only | Loop per descriptor in order; M3.1 identity on seeds 0 and 1; test 10 | M3.1 notebook |
| 3 | F-0003 answered differently from my recommendation | E4/E12 rules and tests change | Text marked [F-0003]; the rules sit in one function (`fuel.resolve_descriptors`) | Pete's answer at check-in 1 |
| 4 | Long runs stopped by the 2-hour limit | Lost time | Resume (Section 7), chunks of at most about 108 minutes | Any chunk killed |
| 5 | Late numeric fix after the freeze | Reruns of up to 10 hours | Freeze procedure; reruns only of affected cells | Any change to frozen code |
| 6 | CP cycle 1 on `m0` carried into `m` fails for a data file whose reference types are not in its burned inventory | Crash on such a file | E8 with a clear message (Section 3.4) | Test with a modified file |
| 7 | Prototype output folders refused by E9 after the hash gains keys | Confusion | Release notes say old folders are from another tool version | First M4 run into an old folder |
| 8 | Documentation volume (listings, report) | Late M6 | Listings generated by script at M5 end (plan) | — |

## 13. Glossary proposals

| Term | Definition (plain language) | Example |
|---|---|---|
| Descriptor | A number that describes a fuel type's design, read from the data file or the tool's `[fuel.<type>]` table. The CP genome's fresh gene holds one value per kept descriptor. | `enrichment_wt_pct` = 4.2 for type A |
| fresh_types | The setting `fuel.fresh_types` (or `--fresh-types`) that lists the fuel types the GA may load fresh in one problem; passed to `toybwr` as `ToyBWR(path, fresh_types=...)`. | `fresh_types = ["E45G4", "E46G4"]` |
| Selection | The set of fresh types chosen with `fresh_types` for one problem. Without a selection, the problem uses the data file's own fresh types (A and B). | A Gd-only selection of the 4.5 to 4.9 wt% types |
| Resume | Running the same command into the same output folder after a stop: finished seeds are skipped and unfinished ones are run again from the start. | `python -m gatool run cfg.toml --out runs/x` repeated |
| Cap hit | A design whose cycle length is at the longest cycle the toy model reports (the end of its depletion window plus two extrapolation steps, 880.43 EFPD on the released files), so its EFPD and cost per EFPD are lower bounds. | The 560-core reference pattern |
| Default model | The toy model built from the data file with no selection; it supplies the regions, the CP reference state and the normalizations. | `ToyBWR(path)` |
| Depletion window | The range of core-average exposure the toy model depletes a cycle over, `n_steps × dE`. | 17.5 GWd/t (684.8 EFPD) on the released files |
