---
id: TEST-RESULTS-2.2.0
type: test-results
author_role: test-engineer
milestone: MC-02 (release 2.2.0)
version: 1.2
status: in-review
owner: team
inputs: ["D-0050, D-0051, D-0052, D-0053 (T-MC02-4a)", "TEST-PLAN-MC02 v1", "SPEC-BEH-001 v5.9", "SPEC-COMP-MC02-LOADINGS v1.1", "SPEC-COMP-MC02-EXTRAP v1.1", "build/notes/T-MC02-3.md", "repository at 576c314 (M), 51388a4 (L), 56387cb (X), 0aa00f4 (K), b1a28ca (run only)", "v1.1: D-0050, D-0051, D-0054 (T-MC02-4b)", "TEST-PLAN-MC02 v1.1 (section 10)", "SPEC-COMP-MC02-EXTRAP v1.2 (3.5, 4)", "SPEC-COMP-MC02-LOADINGS v1.1", "findings F-0700, F-0780, F-0800", "CALC-021 (b), cell 22", "repository at 433a6d5 (commit D; docs read, CLI run at M and D)", "v1.2: D-0055 (T-MC02-4c)", "repository at 3ab1fdf (commit D2; docs read, CLI run at M and D2)"]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, release-manager]
---

# Results T-MC02-4a: TEST-PLAN-MC02 on 2.2.0 at the code head `576c314`

## Summary

I ran every row of TEST-PLAN-MC02 except one: 72 of 73 rows pass, none fail, and 1 is not run (MC2-B12, the documentation, which the Writer is producing in parallel). I raised one finding, F-0800 (polish, spec wording on the CLI change).

- **Suites at M:** 555 passed, 10 skipped (45 s), and 276 passed, 1 skipped (116 s). Both counts equal the build note's.
- **Lock:** the lock runs against `_2.2.0` and passes. I regenerated `_2.2.0` from clean checkouts of X and M: all 236 arrays are byte-identical to the stored pair.
- **Proof 1, reproduced independently:** the candidate from L equals `_2.1.0` on 218 of 218 arrays, byte for byte.
- **Proof 2, reproduced independently:**
  - `L_efpd` moves on exactly 3 rows: c560_base row 0, and c764_base rows 0 and 1.
  - Those rows are the capped set computed from the stored `keff` by the EXTRAP 3.3 rule. They are also the rows where 2.1.0 sat at the old cap.
  - Each moved value equals my own R4 recomputation, bit for bit.
  - Every other array is byte-identical. The CLI changes only in 764 row 4, from 880.4 to 890.5.
- **Selection identity, on all three cores:**
  - L against b1a28ca: 336 arrays, identical.
  - X against L: 107 `L_efpd` rows move, which is exactly the capped set; all else is identical.
  - M against X: identical.
- **D-0051 guard:** passes on my own rerun. The default-problem cells equal the build note's CALC-021 (c) cells exactly: rows, Spearman R4 and R0, and the error-band table.

## Build, references and environment

- **Worktrees:** `git worktree add --detach` of R `b1a28ca`, L `51388a4`, X `56387cb`, K `0aa00f4` and M `576c314`, under `/tmp/mc02-<name>`. Each was clean before and after (`git status --porcelain` empty). I removed them after the run.
- **Environment** (`results-MC02/00-env.log`): Python 3.13.18, numpy 2.5.3, scipy 1.18.1, pytest 9.1.1, Linux x86_64. `OMP_NUM_THREADS=OPENBLAS_NUM_THREADS=MKL_NUM_THREADS=1`. No `BWR_*` variable was set.
- **Scripts** (`tests/mc02/`, not committed):
  - `extrap_rule.py`: the EXTRAP rule, capped set and keys, written from the spec;
  - `dump_selection.py` and `compare_selection.py`: selection identity;
  - `proofs.py`: proofs 1 and 2, and lock-pair identity;
  - `blackbox.py`: loadings and extrapolation rows;
  - `cli_checks.sh`: command lines;
  - `guard.py`: the D-0051 guard and the error bands.
- **Logs:** `tests/results-MC02/`.

| Command | Log |
|---|---|
| `python -m pytest -v -rs -p no:cacheprovider toybwr/tests` (M) | `R1a-toybwr-tests-M.log`, `R1a-time.log` |
| `python -m pytest -v -rs -p no:cacheprovider tests` (M) | `R1b-tests-M.log`, `R1b-time.log`, `R1-git-status-after.log` |
| `make_bwr_regression_baseline.py --tag 2.2.0 --commit <hash> --decision <stored>` at L, X, M | `P0-generate-{L,X,M}.log` |
| `proofs.py p1`, `p2`, `same` | `P1-proof1.log`, `P2-proof2.log`, `L2-lock-pair.log` |
| `dump_selection.py` at R, L, X, M; `compare_selection.py` | `P3a-…`, `P3b-…`, `P3c-…` |
| `git diff` rows | `G1-git-diffs.log` |
| both suites at L and X, `--continue-on-collection-errors` | `GT-{L,X}-{toybwr,tests}.log`, `GT-rule5-summary.log` |
| `blackbox.py` | `BB-blackbox-M.log` |
| `cli_checks.sh` | `C-cli-summary.log`, `cli/*` |
| `guard.py` | `G-guard.log` |

## Results

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| MC2-R1a | Pass | 555 passed, 10 skipped in 42.9 s (wall 45.0 s). The 10 skips are the build note's: T-6 hash half; 2.0.0 metadata; intermediate version; the two GA-glue cases; five version-1 checks | |
| MC2-R1b | Pass | 276 passed, 1 skipped in 115.4 s (wall 116.0 s); the skip is `test_lock_running_version_uses_v0_at_1_x` (at 2.x) | |
| MC2-R1c | Pass | `git status --porcelain` empty before (`00-env.log`) and after (`R1-git-status-after.log`) | |
| MC2-L1 | Pass | `test_regression.TAG == "2.2.0"`; `test_case_bit_identical` 12 cases pass, plus 2 GA-glue skips that pass on the GA side; `test_cli_text_bit_identical[c240, c560, c764]` pass; `tests/test_bwr_toy_regression.py` 19 passed | |
| MC2-L2 | Pass | stored `_2.2.0` against a fresh generation from X: 236 of 236 arrays byte-identical; cases and CLI equal; metadata differs in `date_utc`, `platform`. From M: the same, plus `commit` | |
| MC2-L3 | Pass | K to M: the two comment lines above `M_U235, M_U238, M_O` in `toybwr/checks.py` only (AME2020 → AME2003); `git diff --stat b1a28ca 576c314 -- 'ssga/*.py'` empty; `dbd59c3` changes nothing outside `docs/` | |
| MC2-L4 | Pass | L: toybwr 25 failed, 1 error, 497 passed, 8 skipped; GA side 9 failed, 19 errors, 248 passed. X: toybwr 26 failed, 1 error, 509 passed, 8 skipped; GA side 9 failed, 19 errors. All 109 failure and error sections carry `no regression baseline for model version …` (`GT-rule5-summary.log`). The counts equal LOADINGS v1.1 3.6 | |
| MC2-P1 | Pass | 218 of 218 arrays byte-identical; cases and CLI texts equal; metadata differs in `commit`, `data_files`, `date_utc`, `decision`, `identifier` (`2.2.0-dev.1`), `model_version`, `platform` | |
| MC2-P2 | Pass | 88 checks ok. Against 2.1.0 and against the L candidate: 209 of 209 arrays other than `L_efpd` byte-identical (`shortfall` and the `problem_*` arrays included); capped set = moved = "at the cap": c560_base [0], c764_base [0, 1], none in any other case; values 880.434783 → 1081.684434 (560 row 0), 1146.276068 and 1056.194933 (764). On 16 non-capped "end" rows over the result cases, the 2.1.0 line and R4 both reproduce the stored value bit for bit. 18 new arrays, absent from 2.1.0: `L_extrapolated` equals the end rows exactly; `L_extrap_efpd` equals its definition to 7.1e-14 EFPD (limit 1e-9). CLI: 764 row 4, 880.4 → 890.5, `L_EFPD` only | |
| MC2-P3a | Pass | 336 arrays on 12 problems byte-identical; only the identifier differs | |
| MC2-P3b | Pass | 336 arrays compared; `L_efpd` moved on 107 rows = the capped set (240 `["A","B"]` 3; 560 default 2, `["A","B"]` 19; 764 default 3, `["A","B"]` 20; `"all"` 20 of 20 on each core; `["E45G4"]` 0); R4 bit for bit; new keys as defined | |
| MC2-P3c | Pass | X and M dumps have the same SHA-256 (`84b4ba59…`) | |
| MC2-B1 | Pass | MC2-BX1 to MC2-BX3, MC2-BX6; X-6 to X-8 pass | |
| MC2-B2 | Pass | MC2-P2, MC2-L1, MC2-L2 | |
| MC2-B3 | Pass | MC2-BL4 (16 cases) | |
| MC2-B4 | Pass | MC2-BL3 | |
| MC2-B5 | Pass | MC2-BX5; P3b: `["E45G4"]` and `"all"` run at S = 11, `["A","B"]` and the default problem at S = 7 | |
| MC2-B6 | Pass | MC2-BL1, MC2-BL2 | |
| MC2-B7 | Pass | MC2-BL5 | |
| MC2-B8 | Pass | MC2-BL6, MC2-BL7; `--help` lists no new option | |
| MC2-B9 | Pass | MC2-P1, MC2-P3a; `test_isolation.py` 9 passed | |
| MC2-B10 | Pass | MC2-P2 (`shortfall` byte-identical), MC2-P3b, MC2-BX1 to MC2-BX5, MC2-C2 | F-0800 (wording only) |
| MC2-B11 | Pass | MC2-R1a, MC2-L1, MC2-L2, MC2-P2 | |
| MC2-B12 | Not run | documentation is the Writer's T-MC02-6, in parallel | |
| MC2-H-LD1 to LD13 (13 rows) | Pass | the named suite tests pass in R1a and R1b; my rows MC2-BL1 to BL7, MC2-P1, MC2-P3a | |
| MC2-H-X1 to X12 (11 rows) | Pass | `test_extrapolation.py`: 15 tests pass (X-3 ×2, X-4 ×3, X-5, X-6/7 ×3, X-8, X-9 ×3, X-11, X-12); my rows MC2-P2, MC2-P3b, MC2-BX4, MC2-BX6 | |
| MC2-T1 | Pass | `test_t12b_physics_on_all_with_the_longer_window[240, 560, 764]` pass | |
| MC2-T2 | Pass | `test_t23_cap_value` passes; MC2-BX5: 100 of 100 distinct on each core | |
| MC2-T3 | Pass | `test_t16_cli_without_option_matches_baseline` and the eight other `test_t16_*` pass at M; stops at X with rule 5 (MC2-L4) | |
| MC2-T4 | Pass | `test_cycle.py::test_diagnostics_cost_nothing_else` passes | |
| MC2-T5 | Pass | `test_in_batch_within_b82_ceiling[built]`, `[reversed]` pass | |
| MC2-T6 | Pass | the lock readers all pass at M; `test_cli_equivalence` 7 cases pass | |
| MC2-T7 | Pass | MC2-G1 | |
| MC2-BL1 | Pass | block, mass, 42 types, keys, decimals, order; three files equal; copies byte-identical (`BB-blackbox-M.log`) | |
| MC2-BL2 | Pass | every value = round(my formula, 6) on all three files; worst unrounded difference within 5e-7; the 3.2 literals | |
| MC2-BL3 | Pass | A 5.0 / 8, B 3.75 / 5; all other A and B keys equal to 2.1.0; 2.1.0 null | |
| MC2-BL4 | Pass | (a) `…B.u235_kg_per_m is 1.700787, but enrichment_wt_pct 3.601, … give 1.70126 (tolerance 1e-06 kg/m)`; (b) `… give 0.113521`; (c) `… n_gd_rods 7 … give 0.214637`; (d) `… give 1.983731`; (e) `…A.gd2o3_kg_per_m is 0.24531, … give 0.245299`; (f) loads; (g) to (p) the exact E-L19 texts. Every error is `ToyBWRInputError` with the context `bwr_toy_data.json: ` | |
| MC2-BL5 | Pass | `bwr-toy-2.2.0+data.2516412fdf24.local`; E-E14 exact; byte-identical results on 21 loadings; the 560 and 764 2.1.0 files load | |
| MC2-BL6 | Pass | all listed cases; the four E-E13 messages equal `ToyBWR.fuel_loadings(types) [bwr_toy_data.json]: ` + the 3.5 text exactly | |
| MC2-BL7 | Pass | `ssga.bwr_toy.ToyBWR is toybwr.ToyBWR`; `fuel_loadings(["B"])` = `{"B": {1.700787, 0.11349}}` | |
| MC2-BX1 | Pass | 240, 560, 764: mid rows unchanged, flag False, distance 0 (for example 764 row 2, 617.96 EFPD) | |
| MC2-BX2 | Pass | for example 240 reference: 717.42 EFPD unchanged, flag True, 32.64 EFPD (0.33 steps); 764 row 1: 715.12, 0.31 steps | |
| MC2-BX3 | Pass | 240 `["A","B"]` row 4: 880.43 → 1013.15, 3.36 steps; 560 reference 880.43 → 1081.68, 4.06 steps; 764 reference 880.43 → 1146.28, 4.72 steps. Every capped row in my samples (2 to 20 per problem) used the LRM fallback (a < 0.008) | |
| MC2-BX4 | Pass | steep: 25.0 GWd/t = Ex + d; gentle: 23.125 = Ex + 2dE + (k_cap − kt)/0.008; k_cap = kt: 22.5 exactly; rising: 28.6875, finite; a = LRM: 27.5 on both branches; strictly increasing in k_last | |
| MC2-BX5 | Pass | `"all"`, 100 keys: 240 min 1405.3, median 1552.4, max 1690.1; 560 1559.1 / 1877.3 / 2010.5; 764 1840.6 / 1942.8 / 2066.6 EFPD; all finite, flagged, ≥ 1271.74; 100 distinct on each core | |
| MC2-BX6 | Pass | bool and float64, shape (P,), P = 1 on both entry points and P = 3 | |
| MC2-C1 | Pass | 24 runs (2 command lines × 3 cores × 2 cases × R, L): stdout of L = R byte for byte; exit 0 | |
| MC2-C2 | Pass, with a note | `--random 5 --seed 0`: only 764 row 4 changes, 880.4 → 890.5, as D-0051 says. `--reference` also changes, as B-14.7 says it should: 560 row 0 880.4 → 1081.7, and 764 row 0 880.4 → 1146.3. The spec's unscoped "only the 764 text" wording can mislead, so I raised F-0800. Both command lines print the same at M | F-0800 |
| MC2-G1 | Pass | the default problem: 240 321 rows, 3 flagged, Spearman 1.000 / 1.000; 560 311 rows, 67 flagged, 7 capped, **0.970** / 0.968; 764 311 rows, 197 flagged, 65 capped, **0.962** / 0.952. These equal the build note's cells. My choice samples, judged only by guard (b): 240 `["A","B"]` 203 flagged, 0.974 / 0.973; 560 `["E45G4","E46G4"]` 8, 1.000 / 1.000; 560 `["A","B"]` 300, 0.652 / 0.355; 764 `["E45G4","E46G4"]` 37, 0.924 / 0.924; 764 `["A","B"]` 300, 0.490 / 0.170. R4 is never below R0. Every row resolves within 25 steps. GUARD PASS | |
| MC2-G2 | Pass | the band table equals the build note's "default problem, all three cores" exactly: 145 / 50 / 35 / 20 / 17 rows; medians +14, +92, +187, +300, +370; 95th percentiles 53, 147, 232, 336, 429; largest 64, 154, 241, 341, 434 | |
| MC2-CALLERS | Pass | table below | |

**Counts:** 73 rows; 72 pass (one of them with a note, MC2-C2); 0 fail; 1 not run. The hook rows count as 13 (LD) and 11 (X).

### Callers of the changed functions, and the tests that cover each

| Caller (LOADINGS 3.6; EXTRAP 3.6, 7) | Tests at M that cover it | Result |
|---|---|---|
| `toybwr/version.py` | `test_version.py` (75 pass, 5 skip by design), `test_regression.py::test_baseline_metadata_matches_version` | pass |
| `test_fuel_library.py` T-2, T-10, T-15 | `test_t2_keys_descriptors_and_labels[3]`, `test_t10_fuel_types_hash[3]`, `test_t15_load_time_rules[15]`, `test_t15_2_0_0_file_still_loads` | pass |
| T-6 | `test_t6_identity_of_the_2_1_0_baseline` (hash half skips, as designed) | skip by design |
| T-12b′, T-23′, T-16 | MC2-T1, MC2-T2, MC2-T3 | pass |
| `test_regression.py`, `test_cli.py`, `tests/test_bwr_toy_regression.py`, `tests/test_toybwr_suite.py` | MC2-L1; `test_toybwr_suite_passes_in_own_process` | pass at M; stop at L and X (MC2-L4) |
| `test_version.py` through `test_regression`, adapter CLI equivalence | `test_cli_equivalence[7]`, `test_version.py` | pass at M; stop at L and X |
| `test_cycle.py` key set | `test_diagnostics_cost_nothing_else` | pass |
| `lock_limits.py` | `test_in_batch_within_b82_ceiling[built, reversed]`; lock tolerance used by `test_case_bit_identical` | pass |
| `tests/test_bwr_toy_data_copies.py` | its 6 tests | pass |
| `test_final_baseline_metadata.py`, `test_step_baseline_metadata.py`, `test_physics.py`, `tests/test_saved_results_stamp.py`, `tests/test_cpga_usage_shim.py`, `tests/test_bwr_toy_fresh_types.py` | their tests in R1a and R1b (7, 8, 56, 8, 26, 5) | pass (the metadata tests skip by design) |
| `ssga/bwr_toy.py` (re-exports) | `tests/test_bwr_toy_loadings.py::test_ld13_…`, `tests/test_bwr_toy_adapter.py` (108); MC2-BL7 | pass |
| `ToyBWR._cycle_length` / `_cycle` (all result consumers) | `test_extrapolation.py` (15), `test_cycle.py` (44), `test_physics.py` (56), MC2-P2, MC2-P3b | pass |
| BWR-cost and BWR-margin (read `shortfall`) | `problem_BWR-cost` and `problem_BWR-margin` cases of `tests/test_bwr_toy_regression.py`; MC2-P2 (`problem_*` arrays byte-identical to 2.1.0) | pass, unchanged |
| GA code that reads `L_efpd`: `ssga/reference_ga.py`, CPGA, AFGA, SpecPGA | `tests/test_reference_ga.py` (18), `test_cpga.py` (15), `test_afga.py` (26), `test_specpga.py` (7), `test_ssga_bwr.py` (6), `test_integration_workers.py` (4) | pass. None of them pins an `L_efpd` value on a capped loading, so the expected move in their objectives (EXTRAP 3.6) is not checked by a test. No `ssga` file changed (MC2-L3) |
| BWR benchmark scripts that read `L_efpd` | no test runs them on capped loadings | not covered by a test; no code change; the move is stated in EXTRAP 3.6 |

## Not run, and limits

- **MC2-B12 (B-14.9, documentation):** not run. The Writer's task runs in parallel, and the docs at M are the 2.1.0 docs, apart from the listings in `dbd59c3`.
- **F-0636:** T-MC02-3b did not run (the build note has no section T-MC02-3b), so there is no test to include.
- **Choice cells of the guard:** my `["E45G4", "E46G4"]` and `["A", "B"]` samples are my own (seed `3000 + n + 1000·j`). My inputs do not hold the build's key vectors for the choices, so those cells differ from the build note's. Guard (b) holds on mine. The default-problem cells, which guard (a) uses, are reproduced exactly.
- **MC2-BX4** calls `ToyBWR._cycle_length`, the internal interface EXTRAP 3.1 names, because a synthetic `keff` cannot be made through the public API. No other row reads code internals.
- **Listings and citations** (`make_listings.py --check`, `check_citations.py`): not in this task.

## Findings

- **F-0800** (spec-gap-technical, polish, to the architect; `owner: team`). Three texts state the CLI change without naming the command: EXTRAP v1.1 section 4, the sentence in 3.5, and the D-0051 task text. `--reference` on the 560 and 764 cores also changes. That is correct by B-14.7. Text only; no code change.

# D-0050 (4b): docs rows at commit D `433a6d5` (v1.1)

## Summary

I ran the docs rows of TEST-PLAN-MC02 v1.1 (section 10, MC2-D1 to MC2-D9) at commit D, and with them MC2-B12, the one row I could not run in 4a. **All 9 docs rows pass, and MC2-B12 passes.** With 4a, the plan now stands at 73 of 73 rows passing (MC2-C2 with its note, now answered by F-0800). I raised no new finding. I confirm and close F-0700, F-0780 and F-0800.

- **Only `docs/` changed since the code head.** D's parent is S2 `dbd59c3`. From M to D, nothing outside `docs/` changes, and the trees of `toybwr`, `tests` and `ssga` are the same objects. S and S2 touch only `docs/bwr-toy/programmers-manual/`. So I did not rerun the suites. I did run `toybwr/tests` once at D without the GA code, to check a count the guide prints.
- **Every printed number I checked equals a run at the code head:** the test counts, the identifiers, the CLI texts, the reference cycle lengths, Table H-1, Table J-4, the quoted messages and the guide's example output.

## Method

- Worktrees `git worktree add --detach`: D `433a6d5` at `/tmp/mc02-D`, M `576c314` at `/tmp/mc02-M`, R `b1a28ca` at `/tmp/mc02-R` (for a 2.1.0 data file). `git status --porcelain` was empty after every run. I removed them afterwards. One BLAS thread; Python 3.13.18, numpy 2.5.3, scipy 1.18.1, as in 4a.
- New scripts in `tests/mc02/` (not committed): `moved.py` (Table H-1 and the reference rows), `tablej4.py` (Table J-4 against the data files and the formulas), `messages.py` (every quoted loadings message).
- Logs in `tests/results-MC02/4b/`:

| Check | Log |
|---|---|
| git rows, `make_listings.py --check`, `check_citations.py` | `D-git-and-listings.log` |
| both command lines × 3 cores × 2 cases at M and D, against the 4a logs | `D-cli-summary.log`, `cli/*` |
| Table H-1 and the reference rows | `D-moved.log` |
| Table J-4 | `B12-tableJ4.log` |
| quoted messages | `B12-messages.log` |
| guide 2.6 code | `B12-guide26.log` |
| `toybwr/tests` at D without the GA code | `D-toybwr-noGA.log` |

## Results

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| MC2-D1 | Pass | `git diff --stat 576c314 433a6d5 -- . ':!docs'` is empty; 18 files under `docs/` change (no `variants*.json`, no slide, narration or video file; the presentation's `README.md` only). D's parent is `dbd59c3`. S changes 9 files, S2 changes 9 files, all under `docs/bwr-toy/programmers-manual/`. Tree hashes at M and D: `toybwr` `690f7930…`, `tests` `7ab3dfdb…`, `ssga` `90a470bc…`, identical | |
| MC2-D2 | Pass | Guide section 9, "Run the whole test suite", step 2: `python -m pytest tests` 277 tests (276 passed, 1 skipped) and `toybwr/tests` 565 tests (555 passed, 10 skipped); programmer's manual section 18: 555 passed, 10 skipped. These equal MC2-R1a and MC2-R1b. The guide's skip table lists the same 10 reasons, with the same counts, as the `-rs` summary of MC2-R1a. At D, without the GA code (`ssga` not importable): 555 passed, 10 skipped, the same 10 reasons, so "with or without the GA code" holds. The release notes of 2.2.0 print no test count | |
| MC2-D3 | Pass | The release notes and the CHANGELOG 2.2.0 entry say what moved (only cycle lengths that reached the 2.1.0 cap; the 560 and 764 references give 1081.68 and 1146.28 EFPD), what did not (every cycle length below the old cap, `shortfall`, every other result, bit for bit), and that the identifier changes in both parts. The three identifiers in the release notes table and manual H.9 equal the `model:` lines of my runs: `bwr-toy-2.2.0+data.ad4809074f80`, `…dcbc85aa4eff`, `…8493e4f321f0` | |
| MC2-D4 | Pass | All 12 CLI runs exit 0. At M and D the stdout is byte-identical, and equal to 4a's M logs. `--random 5 --seed 0`: the 240 and 560 texts equal both `_2.1.0`'s and `_2.2.0`'s stored texts; the 764 text equals `_2.2.0`'s and differs from 2.1.0 only in row 4, 880.4 → 890.5 (manual H.9, release notes). `--reference`: 560 row 0 880.4 → 1081.7, 764 row 0 880.4 → 1146.3, 240 unchanged at 717.4 (the guide's two example tables equal my 240 output). Stored `_2.2.0`: `c560_base` row 0 1081.684434, `c764_base` rows 0 and 1 1146.276068 and 1056.194933; the docs quote 1081.68 and 1146.28 (manual H.3, H.9, glossary; release notes; CHANGELOG; presentation README) and 1082 / 1146 in Table B-1. They also equal CALC-021 (b) cell 22, with the distances 396.90, 461.49 and 32.64 EFPD (my run: 396.902, 461.494, 32.638). No doc quotes the 764 row 1 value. Table H-1 and the release notes' "What moved" table, rerun on the same sample (stored regression loadings plus 300 keys of `default_rng(3240/3560/3764)`): 240 0 of 321; 560 7 of 311, 887.6 / 939.1 / 1081.7, largest increase 201.2; 764 65 of 311, 882.8 / 1013.3 / 1176.6, largest increase 296.1, all equal | F-0800 confirmed |
| MC2-D5 | Pass | Table J-4: 42 rows, 42 distinct types, the same set as the data files; enrichment, Gd2O3 wt%, rod count and both loadings equal all three data files and `round(formula, 6)`: 0 mismatches. Basis 3.81 m, 92 rods, 0.18 tHM in all three files. Worked example: A_U 237.9230 g/mol, m_U 1.956522, m_UO2 2.219652, m_Gd 0.116824 kg, loadings 0.245299 and 1.984252 kg/m, as printed | |
| MC2-D6 | Pass | 12 load-time messages (basis as a list, a missing basis key, height 0, rods 92.5, loadings without a basis, a missing loading, A without descriptors, A wt% null, rods 10, A U-235 null, the E45G4 mismatch, the A 0.24531 mismatch) and 5 `fuel_loadings` messages: each text quoted in manual 8.7 and guide 7.3 and 7.4 is the end of the model's `ToyBWRInputError` message, exactly. The unknown-name message lists 42 names; both docs shorten it with "..." and say so. The 2.1.0-file message is quoted with `my_core.json` (manual) and `old.json` (guide); both match the model for a file of that name | |
| MC2-D7 | Pass | Guide 2.6 code at M prints exactly the two lines the guide shows. `fuel_loadings()` gives 42 sorted names, also under `fresh_types=["E45G4"]`; a duplicate gives one entry; `[]` gives `{}`, as the guide says | |
| MC2-D8 | Pass | Manual 4.7 gives the two-segment rule (its formula agrees with MC2-BX4), the trust paragraph (straight line in k-eff against exposure; no knowledge of gadolinia still to burn out, of power-shape changes or of the curves' 0 to 40 GWd/t range; overestimates, more the further it reaches) and Table 4-1. Table 4-1 and the guide's 5.1 bands equal MC2-G2 (145 / 50 / 35 / 20 / 17 rows, 267 in all; medians +14, +92, +187, +300, +370; 95th percentiles and largest values). The default-problem Spearman numbers (0.970 / 0.962 against 0.968 / 0.952) equal MC2-G1. The `["A", "B"]` numbers (0.692 / 0.526 against 0.373 / 0.355; 0.969 on 240) equal F-0780's Resolution; my own `["A", "B"]` sample differs (4a, "Not run, and limits"), so I cannot reproduce those cells. `"all"` is described in words with no number. Every place in EXTRAP 11's list now describes the extrapolation: manual Table 7, 12.4, Table B-1, Appendix I and the glossary's "Depletion window"; the guide's window table, `"all"` and A/B notes, result table and 5.1; the programmer's manual Eq. 10 text; the presentation README. The remaining "880.43" and "1271.74" passages are history (H.3's 2.0.0 table, with a 2.2.0 sentence after it; H.8; H.9) or the old cap where the second segment starts. `variants*.json`, slide 12 and the narration are deferred (F-0820, F-0821) | |
| MC2-D9 | Pass | `make_listings.py --check` at D: 8 files, 0 differ; 0 modules at HEAD differ from `576c314`. `check_citations.py`: 33 step rows, 0 table failures; 380 citations, 0 failures. The programmer's manual covers `_check_loadings`, `loadings_from_descriptors`, `as_fuel_type_names`, `fuel_loadings`, `_cycle_length` and the two keys, in its body and its listings. Every row of `docs/glossary.md` is in the guide's Appendix G; the manual's Appendix I has all but the four rows marked "(GA code)", as B-11.3 asks. The new terms (assembly loading, loading basis, active fuel height, part-length rod, extrapolated cycle length, Spearman rank correlation) are present. The manual's new text names no GA code ("a genetic algorithm" appears only as one kind of optimizer); the docs use "the developers". The manual and programmer's manual PDFs contain the new sections (Table J-4, H.9, 890.5, `_check_loadings`) | |
| MC2-B12 | Pass | MC2-D2 to MC2-D9 cover each clause of B-14.9: library chapter (basis, formulas, sources J13 to J20, worked example, Table J-4); data keys, method, messages and older files in manual 7, 8.3, 8.7, J.7 and guide 2.6, 7.3, 7.4; extrapolation and its accuracy limits; programmer's manual with listings; release notes and changelog; GA-agnostic manual | |

**Counts (4a plus 4b):** 73 plan rows; 73 pass (MC2-C2 with its note); 0 fail; 0 not run. Docs rows MC2-D1 to MC2-D9: 9 pass.

## Confirmations

- **F-0700: closed.** My 4a rows confirm each part of the Resolution that changes the product: the keys, the basis block and A/B 5.0 and 3.75 wt% (MC2-BL1 to BL3), the E-L19 and E-L20 checks (MC2-BL4), `fuel_loadings` with E-E13 and E-E14 (MC2-BL5 to BL7), proof 1 repeated on my own (MC2-P1: 218 of 218 arrays), selection identity (MC2-P3a), the lock `_2.2.0` and both suites at M (MC2-L1, MC2-L2, MC2-R1a, MC2-R1b). In 4b, the documentation of the loadings passes (MC2-D5 to MC2-D7). The Resolution's "474 arrays" counts the Engineer's own selection set; my set has 336 arrays and is also identical, so the two do not conflict. I did not check CALC-020's reproducibility (not in my inputs; QA's task).
- **F-0780: closed.** My 4a rows confirm the rule (MC2-BX1 to BX5, MC2-P2: R4 bit for bit on the capped rows), the keys (MC2-P2 (4), MC2-BX6), proof 2 (only `L_efpd` on c560_base row 0 and c764_base rows 0 and 1), the CLI change (MC2-C2), the guard (MC2-G1, MC2-G2) and the lock at K and M. The reference numbers of the Resolution equal my runs and the docs (MC2-D4). Two notes, neither of which reopens it: (1) "112 rows moved" in the Resolution is the Engineer's sample; mine moved 107 rows, each in the capped set. (2) The Resolution's "+8 EFPD within one step" is the all-sets pooling, not the default problem's +14; that is the pooling issue F-0810 handles in CALC-021, and the docs use the default-problem numbers.
- **F-0800: closed.** SPEC-COMP-MC02-EXTRAP is at v1.2. Its 3.5 and section 4 name each command: `--random 5 --seed 0` changes only the 764 row 4 (880.4 to 890.5), the 240 and 560 texts of that command do not change, and `--reference` on the 560 and 764 cores prints 1081.7 and 1146.3 in place of 880.4, with the 240 reference unchanged. Every value equals my MC2-C2 log and my 4b runs at M and D. Manual H.9 names the command, scopes "the same table as before" to that command, and says `--reference` on the 560 and 764 cores shows the new reference cycle length. The release notes name the command and its core, and give the new reference cycle lengths 1081.68 and 1146.28 EFPD in the sentence before. They do not name `--reference`, but nothing in them says that the 560 command-line output never changes, which was the risk F-0800 named. No committed doc states "only the 764 table changes" without a command.

## Not run, and limits

- I did not rerun the suites at D: the code trees of M and D are the same objects (MC2-D1).
- I did not reproduce the docs' `["A", "B"]` ranking cells (0.692, 0.526, 0.969) or the gadolinia and exposure figures of manual 4.7 (100% and 97%; 0.0233 and 0.0289 Δk per GWd/t; 55 to 66 GWd/t). They come from CALC-021 (c), whose key vectors for the choices are not in my inputs. QA reviews CALC-021.
- The Team Lead's D-0054 cites the release notes at "line 51" for the CLI sentence. In the committed `docs/bwr-toy/release-notes-2.2.0.md` that sentence is line 39, and line 51 is the first known limitation. The workspace copy under `release/` is not among my inputs, so I checked the committed file only.
- I read the docs for the B-14.9 clauses and for every number they quote about 2.2.0. I did not proofread the docs in full.

## Proposed glossary entries

See TEST-PLAN-MC02 ("capped row", "selection identity").

# D-0055 (4c): docs rows at commit D2 `3ab1fdf` (v1.2)

## Summary

I reran the docs rows of TEST-PLAN-MC02 section 10 (MC2-D1 to MC2-D9) and MC2-B12 against the committed docs at commit D2 `3ab1fdf`. **8 of the 9 docs rows pass. MC2-D7 fails at polish level only, and MC2-B12 passes with that note.** I raised one finding, F-0882 (docs-gap, polish, to the Writer). I did not need F-0883.

- **Only `docs/` changed since the code head M `576c314`.** `git diff --stat 576c314 3ab1fdf -- . ':!docs'` is empty. D2's parent is D `433a6d5`. The trees of `toybwr`, `tests` and `ssga` are the same objects at M and D2. So, as D-0055 allows, I did not rerun the suites or the lock.
- **Every printed test count and quoted command-line number still equals my 4a logs.** All 12 command-line runs at M and at D2 are byte-identical to each other, to my 4a logs at M and to my 4b logs at D.
- **Every new number that D-0055 put in the docs equals a run at M.** That covers the guide 2.2 and 15.4 figures, Table 7, the manual's section 5 rows, the new message quotes and the new glossary pointer. There is one exception, below.
- **The one exception (F-0882).** Guide section 10, step 2 quotes the 560 reference values to the last digit: `1081.684187385527 True` and `4.057053855564497`. My run uses one BLAS thread, as the plan's method and the guide's own advice for reproducing numbers both require. With one thread, the last three digits differ: `1081.6841873855292` and `4.05705385556452`. With 2 or 4 threads, or with the thread variables unset, the output equals the guide's. The difference is about 2 × 10⁻¹² EFPD and changes no result.

## Method

- **Worktrees** (`git worktree add --detach`): D2 `3ab1fdf` at `/tmp/mc02-D2` (docs read, command line run); M `576c314` at `/tmp/mc02-M` (all model runs); R `b1a28ca` at `/tmp/mc02-R` (the 2.1.0 data file for the message check). `git status --porcelain` was empty in each after the runs. I removed all three afterwards.
- **Environment:** as in 4a: Python 3.13.18, numpy 2.5.3, scipy 1.18.1. One BLAS thread (`OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS` and `MKL_NUM_THREADS` all 1), except where the thread log says otherwise.
- **Scripts:** my 4b scripts `moved.py`, `tablej4.py` and `messages.py`, unchanged. One new script, `tests/mc02/d0055.py` (not committed). It runs each new code block and checks each new number that D-0055 added, with the expected values taken from the docs text.
- **Logs** in `tests/results-MC02/4c/`:

| Check | Log |
|---|---|
| git rows, `make_listings.py --check`, `check_citations.py` | `D-git-and-listings.log` |
| both command lines × 3 cores × 2 cases at M and D2, against 4a and 4b | `D-cli-summary.log`, `cli/*` |
| Table H-1 and the reference rows | `D-moved.log` |
| Table J-4 | `B12-tableJ4.log` |
| quoted loadings messages | `B12-messages.log` |
| the numbers and code that D-0055 added | `D0055-new-numbers.log` |
| guide 10 step 2 under different BLAS thread settings | `D7-guide10-threads.log` |
| the two PDFs at D2 | `D9-pdfs.log` |

## What D2 changes

Compared with D, D2 changes six files, all under `docs/`:
- the manual and its PDF;
- the programmer's manual PDF;
- the release notes of 2.2.0;
- the user guide;
- `docs/glossary.md`.

The programmer's manual PDF has the same extracted text as at D. Only its creation date differs (8 bytes). No `variants*.json`, slide, narration or video file changes from M to D2. `CHANGELOG.md` is unchanged from D.

## Results

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| MC2-D1 | Pass | `git diff --stat 576c314 3ab1fdf -- . ':!docs'` is empty. D2's parent is `433a6d5`, and D's parent is `dbd59c3`. The tree hashes at M and D2 are identical: `toybwr` `690f7930…`, `tests` `7ab3dfdb…`, `ssga` `90a470bc…`. From M to D2, 18 files change, all under `docs/`; D2 itself changes 6 of them. So I did not rerun the suites or the lock. | |
| MC2-D2 | Pass | D2 changes no printed count. The guide (section 9) still prints 276 passed and 1 skipped, and 555 passed and 10 skipped, with its skip table. The programmer's manual still prints 555 passed and 10 skipped. These equal MC2-R1a and MC2-R1b and my 4b run without the GA code. The release notes and the changelog print no count. | |
| MC2-D3 | Pass | The release notes' 2.2.0 entry is unchanged except for one new Known-limitations bullet (F-0867). Its quotes hold. `m.fuel_loadings("all")` ends `(write ['all'])`, `["all"]` is refused (an unknown-name message), and `m.fuel_loadings()` gives all 42 types. The lock message text "regenerate the baseline only with an approved MAJOR version change" is in `toybwr/tests/test_regression.py` at M. The sections it points to (guide 2.6, 7.4, and "Read the lock messages" in section 9) exist. The three identifiers equal the `model:` lines of my D2 runs. The changelog keeps a shorter limitations list and does not repeat this bullet; it did not repeat every release-notes bullet before either. | |
| MC2-D4 | Pass | All 12 command-line runs exit 0. Stdout at M equals D2, my 4a M logs and my 4b D logs, byte for byte: the 764 `--random` row 4 is 890.5, and the 560 and 764 references are 1081.7 and 1146.3. `moved.py` output equals 4b's (Table H-1: 0 of 321, 7 of 311, 65 of 311, with the same statistics). **New in D2, all equal to my runs at M:** **Guide 2.2, reference loadings on the 7- and 11-step windows:** 240: 717.42 and 711.51 EFPD, 0.33 steps past. 560: 1081.68 and 839.32, 4.06 steps. 764: 1146.28 and 870.01, 4.72 steps. For the 11-step value I evaluated the reference loading by fuel type and exposure on two different choices, `["E45G4"]` and `["E42G0", "E49G8"]`; both give the same value. **Guide 2.2 and 15.4, `["A", "B"]` with `default_rng(0)` keys:** fresh bundles 27 to 42 (default problem 18 to 28), 76 to 84 (52 to 61), 98 to 109 (68 to 81). On 240, 39 of 300 have `L_efpd` ≥ 880.43, which is 13%; on 560 and 764, 10 of 10. **Guide Table 7:** type A at 40 GWd/t in every position on 240 gives `L_efpd` −310.61 with `L_extrapolated` False and `L_extrap_efpd` 0.0. The constants are 39.1304 EFPD per GWd/t and 97.826 EFPD per step, giving 684.78 and 1076.09, from `dE_step_GWd_t` 2.5, 0.18 tHM and 4.6 MWt in all three files. **Manual section 5:** row 14a has λ 0.008 in all three files; the library `b` runs from 0.00853 to 0.009 over 40 types; 0.0233 and 0.0289 equal the manual's 4.7. Rows 14b and 14c have 3.81 m and 92 rods. Row 10b has A 5.0 wt% in 8 rods and B 3.75 wt% in 5, which equal 12.0 and 9.0 GWd/t divided by 2.4. | |
| MC2-D5 | Pass | Table J-4: 42 rows, 0 mismatches against the three data files and `round(formula, 6)`. The worked example is unchanged (0.245299 and 1.984252 kg/m). | |
| MC2-D6 | Pass | All 15 load-time and `fuel_loadings` messages, the unknown-name form (42 names) and the 2.1.0-file message are each quoted exactly as the model prints them, in the manual and the guide at D2 (`messages.py`: ALL OK). The new guide 7.4 and release-notes quotes are covered under MC2-D3. | |
| MC2-D7 | **Fail (polish)** | Guide 2.6, step 3 (new) prints exactly `(78,) (60,) [0.11349  0.245299 0.11349  0.245299]`, as quoted. Its claim that the same lines work on a choice also holds: on `["E45G4", "A"]`, `gd_cand[pat]` has shape (P, `m.n_pos`). Guide 10, step 2 (new), on the loading of step 1, prints `542.951274577777 False` and `0.0`, as quoted, under every thread setting. On the 560 reference with one BLAS thread, it prints `1081.6841873855292 True` and `4.05705385556452`. The guide quotes `1081.684187385527 True` and `4.057053855564497`, which is what 2 or 4 threads, or the default setting, give (`D7-guide10-threads.log`). The first four decimals and the meaning agree. | F-0882 |
| MC2-D8 | Pass | The new text describes the extrapolation and its limits consistently with my MC2-G2 bands. Guide 10 and Appendix E cite "+370 EFPD" for the 4 to 6 step band, and 4.06 steps falls in it (Table 4-1: 17 rows, +370). Guide 2.2 says "hundreds of EFPD shorter" for the 11-step window, and the actual drops are 242 and 276 EFPD. Table 7 says `L_extrapolated` is `False` for a never-critical loading, which my run confirms. The 15.4 heading is now scoped to the larger cores and loadings packed with fresh gadolinia (F-0873). The guide has no contents list to update. Its `["A", "B"]` figures now name their generator and seed and reproduce (F-0845). | |
| MC2-D9 | Pass | At D2, `make_listings.py --check` reports 8 files, 0 differ, and 0 modules differ from `576c314`. `check_citations.py` reports 33 step rows with 0 failures and 380 citations with 0 failures. Every row of `docs/glossary.md` is still in the guide's Appendix G. The changed "Loading (loading pattern)" row is identical in the glossary, the guide and the manual's Appendix I, and it points to an existing "Assembly loading" row. The manual PDF holds rows 10b, 14a, 14b and 14c, "assumed; no source on record", and the new glossary sentence. The added lines name no GA code and use no first person ("the developers"). | |
| MC2-B12 | Pass, with the MC2-D7 note | MC2-D2 to MC2-D9 cover each clause of B-14.9 at D2. The one miss is the last digits of one quoted printout (F-0882, polish), which changes no documented result. | F-0882 |

**Counts (4a, 4b and 4c):** 73 plan rows. At D2, the docs rows MC2-D1 to MC2-D9: 8 pass and 1 fails at polish level (MC2-D7, F-0882). MC2-B12 passes with that note. Every row of 4a stands, because the code is unchanged.

## Not run, and limits

- **The suites and the lock:** not rerun, because the code trees of M and D2 are the same objects (MC2-D1).
- **`["A", "B"]` ranking cells and the decline figures:** I still cannot reproduce the docs' Spearman cells (0.692, 0.526) or the 100% and 97% gadolinia figures, as in 4b. I did check the decline figures (0.0233 and 0.0289) only as equal to the manual's 4.7, not by a run.
- **Choice of library type in guide 2.2:** the guide does not name which choice of a library type it used for the 11-step values. I used two choices, and both give the same values, so I take the numbers as independent of the choice.
- **Proofreading:** I checked every number and code line that D-0055 added, and each quote's section pointer. I did not proofread the docs in full.
- **Workspace copies:** I did not check the workspace copies under `release/`. They are not among my inputs.

## Findings

- **F-0882** (docs-gap, polish, to the Writer; `owner: team`). Guide section 10, step 2 quotes the 560 reference printout to the last digit. Those digits hold only with more than one BLAS thread. With the one thread the guide recommends for reproducing numbers, the last three digits differ. Fix: round the quote, or say the last digits depend on the BLAS threads. Text only.
