---
id: TEST-PLAN-MC01
type: test-plan
author_role: test-engineer
milestone: MC-01
version: 1.3
status: in-review
owner: team
inputs: ["D-0046 (T-MC01-4f)", "SPEC-COMP-MC01-FUELLIB v1.4 (3.3, 3.4.1 to 3.4.3, 7, 9.1)", "build/notes/T-MC01-3 (T-MC01-3g, T-MC01-3i)", F-0636, "D-0046 (T-MC01-4e)", "D-0046 header (rule (a), decision #26)", "SPEC-COMP-MC01-FUELLIB v1.4 (3.4.1 to 3.4.3, 7: T-19 to T-26)", "build/notes/T-MC01-3 (T-MC01-3g results, T-MC01-3h)", F-0550, F-0551, F-0552, "D-0043 (T-MC01-4c)", "SPEC-COMP-MC01-FUELLIB v1.3 (3.3, 3.5)", "SPEC-TECH-001 v7.22 (4.4, 9.7)", F-0486, F-0490, "D-0041 (T-MC01-4a)", "D-0042 (T-MC01-4b)", "SPEC-COMP-MC01-FUELLIB v1.2", "SPEC-TECH-001 v7.21 (4.2 to 4.4)", F-0431, F-0433, F-0440, F-0442, F-0443, F-0444, "SPEC-BEH-001 v5.7 (B-1.1, B-3.1 to B-3.9, B-5.4, B-9.1, B-9.10 to B-9.12, B-13.1 to B-13.10)", "SPEC-COMP-MC01-FUELLIB v1 (3.1 to 3.9, 4, 5, 7)", "SPEC-TECH-001 v7.20 (3.3 to 3.5, 4, 5, 9)", BRIEF-001 v5, F-0406, F-0407, TEST-RESULTS-2.0.0 v3, "TEST-PLAN-D-0025 (format reference)"]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, release-manager]
---

# Test plan MC01: the fuel-type library and the choice of fresh types (release 2.1.0)

## Final changes to version 1.3 (D-0046, T-MC01-4f)

At the run on the docs commit `72096bf` I matched the rows I wrote before commit G to SPEC-COMP-MC01-FUELLIB v1.4 and to the T-MC01-3i build note. Each change is marked *(v1.3 final)*.

| Source | Row | Change |
|---|---|---|
| FUELLIB v1.4 T-24; build note T-MC01-3i | MC-7f | "CALC-019's seven cases" is the nine-row table of T-MC01-3g and T-MC01-3i (three default problems, six choices). The row checks all nine. The expected figures are the T-MC01-3i table (CALC-019 cell 14, N = 11 on a choice and N = 7 on a default): share at the cap, share extrapolated (k-eff at the last state at or above the data key `cycle.k_target`), and `L_efpd` min / median / max (IQR). |
| FUELLIB v1.4 3.4.1 item 1 and T-19, T-25 | MC-7a, MC-7e | The clauses `window_rule.py rule` does not cover (`LIBRARY_N_STEPS`, `m.data["cycle"]["n_steps"]`, the copied file with `"library": false`, the lowest hot k-inf, `LIBRARY_N_STEPS` set to 13) run in `tests/mc01/window_extra.py`. |
| FUELLIB v1.4 3.3 (v1.4 rows) | MC-7g | The Python half also runs in `window_extra.py`; the command-line half also tries `--fresh-types " All "` (spaces stripped, 3.3 note). |
| table format of B-3.1 | MC-7h | The `L_EFPD` column prints one decimal, so the cap shows as `1271.7`. |
| F-0636 (GA-side half of T-26) | new MC-7i | By hand: `python -m ssga.bwr_toy --fresh-types ALL --random 1`. |
| T-MC01-3i results | section 11, MC-R1a, MC-R1b, MC-6 | Counts at commit G: 499 passed, 9 skipped (model side) and 275 passed, 1 skipped (GA side). The docs must print these. |

## Changes since version 1.2 (D-0046, T-MC01-4e)

I amended MC-R2f after the F-0550 fix and added the rows for the longer depletion window of rule (a) (decision #26). I first wrote the new rows from the rule in the D-0046 header; SPEC-COMP-MC01-FUELLIB v1.4 appeared during my task, and I then matched every row to its test rows T-19 to T-26 (section 7) and its 3.4.1 table. Each of T-19 to T-26 has a row here (section 10). Each change is marked *(v1.3)*.

| Finding or source | Row | Change |
|---|---|---|
| F-0550 | MC-R2f | The generator runs into a scratch folder, passes its self-check on all three cores and exits 0. "Equals the committed one" becomes "equals the committed set on set indexes 0 to 329 of every core" (the committed set is the v0 record of `2de313f`, not regenerated). Script: `tests/mc01/compare_adversarial.py`. |
| F-0551 | MC-6d | The second clause now reads as the D-0044 ruling (decision #22): cross-references to the listings and to the manual's sections. B-13.x ids are not expected in user docs. |
| Decision #26, rule (a) | new section 10, MC-7a to MC-7h | The window rule on all three cores, identity with `a440f31`, output lengths N + 1, the cap 1271.74 EFPD, share at the cap against CALC-019, E-L15 under `"all"`, the F-0564 messages, the command line under a choice. Script: `tests/mc01/window_rule.py`. |
| Decision #26 | new section 11 | The existing rows to rerun on commit G, because `ToyBWR.__init__` and the evaluation change. |

## Changes since version 1.1 (D-0043, T-MC01-4c)

I brought the plan up to SPEC-COMP-MC01-FUELLIB v1.3 and SPEC-TECH-001 v7.22. Each change is marked *(v1.2)* in its row.

| Finding | Row | Change |
|---|---|---|
| F-0486 | new MC-3y | Under a selection, `reference_keys()` raises `ToyBWRInputError` with the exact FUELLIB v1.3 3.3 text; the default problem keeps `the data file has no reference_pattern`. |
| F-0490 | MC-R4b, MC-5 preamble, MC-5f | Argparse's usage text and program name are outside the byte promise (FUELLIB v1.3 3.5; SPEC-TECH-001 v7.22 4.4, 9.7). Usage lines are not compared; argparse's error line is compared after its `<prog>: ` prefix; the `model:` line, every `error:` line and the exit code are compared byte for byte. Script: `tests/mc01/f0490_stderr.py`. |
| (run) | MC-R2e | The default problems of `run_benchmark.py` do not use the model. The row now runs the BWR runner `run_bwr_benchmark.py` on short settings and checks the identifier in its output. |
| (run) | MC-3t | The mixed file is made from the MC-R2e output (one algorithm's BWR-cost rows given a `.types.` identifier); `analyze.py` runs through `run_bwr_benchmark.py analyze`, which calls `analyze.main()`. |

## Changes since version 1 (D-0042, T-MC01-4b)

I brought the plan up to SPEC-COMP-MC01-FUELLIB v1.2 before the run. Each change is marked *(v1.1)* in its row.

| Finding | Row | Change |
|---|---|---|
| F-0440 | MC-1l, new MC-4t | E-L16 (g) case (g3) now refuses a Gd type with `k_peak` <= `k0`. MC-1l keeps the data check. MC-4t is the new load-time error test: (g3) exact text on E45G4 (hook T-15), on A and B with `k_peak` = `k0` (hook), and on E45G2 with `k_peak` = `k0` − 0.01 (TE). |
| F-0442 | MC-5f | The missing-value form is argparse's: usage line, then `<prog>: error: argument --fresh-types: expected one argument`, exit 2, no traceback. Two positions: last on the line, and followed by another option. |
| F-0444 | MC-4k | Exact E-E05 text: `fuel-type index must be 0..41 (<the 42 names of m.types joined by ", ">); got <t> at loading 0, position 5`. |
| F-0433 | MC-4m | Both directions of (f) and (g) with exact text: (f1), (f2), (g1), (g2), plus (g3). |
| F-0431 | new MC-4u | E-L12 undefined type lists only the types the inventory may use: `inventory[17].type 'C' is not a defined fuel type (the inventory may use: A, B)`. |
| (run) | MC-R1e | The model-side conftest blocks `ssga` in its process, so the one-process command of v1 cannot collect the GA-side files. I run the three model-side files and the four GA-side files in two processes. |
| (run) | all | There is no `2.0.0` tag in this clone. `X200` is an export of commit `dbd6484` (the branch base, whose `toybwr/` and data files are 2.0.0's; its `ssga/` and `tests/` hold later GA work). The GA-side count at `dbd6484` is 270 passed, 1 skipped, not 228. `XB` is a `git worktree` of `5bd114a` (git is needed by some tests). |
| (sweep) | MC-5 | Added two cases the v1.2 sweep states: the option given twice (last value used) and `--reference --fresh-types ""` (empty name reported first). |

## How to read this plan

I wrote this plan before the build. I ran nothing. The run is D-0042, on the Engineer's build.

- **Hook T-n** is a test hook of SPEC-COMP-MC01-FUELLIB section 7. The Engineer writes those tests. I check that each one exists, passes, and asserts what the row says. "auto" rows name the hook or the test file.
- **"manual"** rows are run by hand in D-0042, with the exact command given. I keep their logs in `tests/results-MC01/`.
- **"auto (TE)"** rows are small scripts I write in D-0042 under `tests/mc01/`, because no hook covers them. Each script gets a docstring. They are not added to the committed suites unless the Team Lead asks.
- **Build points.** Commit A is the code and data; commit B adds the `_2.1.0` baseline pair (FUELLIB 3.7). Everything runs on commit B or later, except MC-R3a, which runs on commit A on purpose.
- **Exports.** `X200` is a clean export of tag `2.0.0` (T2 `dbafa59`, TEST-RESULTS-2.0.0 v3): `git archive 2.0.0 | tar -x -C /tmp/mc01-x200`. `XB` is a clean export of the build under test. Both use the same machine, Python, numpy and scipy, with one BLAS thread (`OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1`) and no `BWR_*` variable set. I record the environment in `00-env.log`.
- **"Bit-identical"** means `np.array_equal` and equal `tobytes()` (same dtype and shape). "Same message" means the exact text that SPEC-COMP-MC01-FUELLIB 3.3, 3.5 or 3.8, or SPEC-TECH-001 4.2 or 4.3, gives. Where a spec writes `...` in an example, I check the prefix (context) and the rest of the text separately.
- **Terms.** A *selection* is the `fresh_types` argument or the `--fresh-types` option. The *default problem* is the model built with no selection. *F* is the number of fresh entries in a data file's inventory (30, 70, 95). *Burned entries* are the non-fresh inventory entries (48, 112, 152).

## 1. The library in the data files (B-13.1, B-13.2, B-13.3)

| Test | Traces to | Kind (auto/manual) | Steps / file | Expected |
|---|---|---|---|---|
| MC-1a 42 types per file | B-13.1; FUELLIB 3.1, 3.2 | auto (T-1) | each of the six files (`toybwr/data/`, `ssga/data/`) | exactly A, B and the 40 names `E42G0, E42G2, …, E49G8` (8 enrichments × Gd 0, 2, 4, 6, 8); the 40 have `library` true, A and B false; `fuel_types` key order A, B, then the 40 sorted |
| MC-1b names sort | B-13.1 | auto (T-1) | `sorted(names)` | A, B first; then by enrichment, then by Gd |
| MC-1c same values in all files | B-13.1 | auto (T-10) | canonical hash of each file's `fuel_types` (`json.dumps(…, sort_keys=True, separators=(",", ":"), ensure_ascii=True, allow_nan=False)`) | all six equal the literal `fuel_types_sha256` from `build/calcs/CALC-017-fuel-library.json` |
| MC-1d copies byte-identical | B-12.6; SPEC-TECH-001 9.2 | auto | `tests/test_bwr_toy_data_copies.py`, unchanged | pass; each `ssga/data/` file byte-identical to its `toybwr/data/` file |
| MC-1e keys and descriptors | B-13.2; FUELLIB 3.2 | auto (T-2) | every record of every file | keys exactly `label, library, enrichment_wt_pct, gd2o3_wt_pct, n_gd_rods, k0, E_bo, k_peak, b, cold_swing0, cold_swing_slope, cost_Musd`; for each library name `E<ee>G<g>`: `enrichment_wt_pct` = ee/10, `gd2o3_wt_pct` = g, `n_gd_rods` = 12 if g > 0 else 0 |
| MC-1f labels | B-13.2; FUELLIB 3.2 | auto (T-2) | every record | with Gd: `"<e> wt% U-235, 12 Gd rods at <g> wt% Gd2O3"`; without: `"<e> wt% U-235, no Gd"`; A `"4.2 wt% U-235, 8 Gd rods"`, B `"3.6 wt% U-235, 5 Gd rods"` |
| MC-1g A and B: null and descriptors | B-13.2 | auto (T-2) | A, B records | `gd2o3_wt_pct` is JSON `null` (Python `None`); A 4.2 / 8 rods; B 3.6 / 5 rods; `library` false |
| MC-1h A and B physics unchanged | B-13.2, B-13.4; SPEC-TECH-001 3.5 | auto (T-3) | A, B in all six files | A: k0 1.04, k_peak 1.21, E_bo 12.0, b 0.009, cost 1.3; B: 1.07, 1.17, 9.0, 0.0095, 1.1; both cold_swing0 0.03, cold_swing_slope 0.0003. Also (TE) equal to the A, B records of `X200`'s files, value for value |
| MC-1i rest of each file unchanged | B-13.4; FUELLIB 3.9 check 3 | auto (TE) | `tests/mc01/check_rest_unchanged.py`: for each core, canonical JSON of the file without `about` and `fuel_types`, build against `X200` | equal |
| MC-1j `about` text | FUELLIB 3.1 | manual | read `about` in the six files | the 3.1 text, differing only in the core size; no "every fuel type carries gadolinium" |
| MC-1k single-mode rule | B-13.3; FUELLIB 3.2, 3.8 | auto (T-4) | every library record | Gd-free (G0): `E_bo` = 0 and `k_peak` == `k0` exactly; with Gd: `E_bo` > 0 |
| MC-1l two-mode rise | B-13.3, B-13.8 item 2 | auto (TE) | `tests/mc01/check_library_curves.py` | every Gd type has `k_peak` > `k0` (a burnable-absorber rise). *(v1.1)* E-L16 (g3) now enforces this at load time; MC-4t tests the rule |
| MC-1m k-inf positive | B-13.3; FUELLIB 3.9 check 6 | auto (TE) | same script: `m = ToyBWR(path, fresh_types="all")`; for each type index t and `E = np.linspace(0, 120, 1201)`: `m.kinf_hot(t, E)`, `m.kinf_cold(t, E)` | all > 0 on all three cores |
| MC-1n trends | FUELLIB 3.9 check 5 | auto (TE) | same script | at fixed Gd, `k0` and `k_peak` rise with enrichment; at fixed enrichment and g > 0, `k0` falls and `E_bo` rises with g; at each enrichment, G0's `k0` is above every Gd type's `k0`. A break is a finding against CALC-017, not against the code |
| MC-1o notebook reruns | B-13.3; FUELLIB 3.9 | manual | `jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=-1 --output /tmp/mc01-calc017.ipynb build/calcs/CALC-017-fuel-library.ipynb` in `XB`; then `git status --porcelain` in `XB` | runs to the end; prints a pass verdict for each of its checks 1 to 7; the regenerated data files and `CALC-017-fuel-library.json` equal the committed ones (no diff) |

## 2. The default problem is unchanged (B-13.4, B-13.9; regression scope 3 and 4)

| Test | Traces to | Kind (auto/manual) | Steps / file | Expected |
|---|---|---|---|---|
| MC-2a default attributes | B-13.4; FUELLIB 3.3, 4 | auto (T-5) | `ToyBWR(core_data_path(n))` for 240, 560, 764; also `ssga.bwr_toy.ToyBWR()`, `ssga.bwr_toy.model()` | `types == ["A", "B"]`; `fresh_types == ["A", "B"]`; `n_cand` 78 / 182 / 247; `cand_type`, `cand_E0`, `cand_batch` equal those of `X200` (bit-identical); `reference_pattern` equal to `X200`'s |
| MC-2b default `tp` | B-13.4; FUELLIB 3.3 | auto (TE) | `tests/mc01/check_default_tables.py`: every `tp[k]` against `X200` (run `X200` in its own process and save `np.save`) | bit-identical arrays, length 2 |
| MC-2c default identifier form | B-5.4, B-13.7, B-13.9; SPEC-TECH-001 5.1 | auto (T-5, T-11) | `.version` on each core | `bwr-toy-2.1.0+data.<12 hex>`; no `.types.` part; `data_is_released` True; `MODEL_VERSION == "2.1.0"`; the same identifier through `toybwr.ToyBWR()`, `ssga.bwr_toy.model()`, `python -m toybwr --version`, `python -m ssga.bwr_toy --version` |
| MC-2d released hashes | B-13.9; FUELLIB 3.6 | auto (T-6) | `RELEASED_DATA_SHA256` | three new hashes, each equal to `data_sha256(path)` of the shipped file; none equals a 2.0.0 hash |
| MC-2e 2.0.0 data file not released | B-13.9 | auto (TE) | `ToyBWR(<X200>/toybwr/data/bwr_toy_data.json)` (and 560, 764) on the build | loads with no error (types A, B; `fresh_types` A, B); `data_is_released` False; identifier `bwr-toy-2.1.0+data.4b40e548443b.local` for the 240 file (the 2.0.0 data part, TEST-RESULTS-2.0.0 D-3) |
| MC-2f evaluation bit-identical to 2.0.0, scripted | B-13.4; regression scope 3 | auto (TE) | `tests/mc01/compare_default_eval.py`: in `X200` and in `XB`, each in its own process, on each core: `evaluate_patterns(decode(default_rng(s).random((P, n_cand))))` for s = 0, 1, 2 and P = 1, 7, 50; plus the reference loading; plus `evaluate_loading` on the reference loading's types and exposures with `fresh`; `np.savez` every result key | every key bit-identical, except `model_version`, which differs only in its version and data parts |
| MC-R3a lock at commit A | FUELLIB 3.7 item 1 | manual | at commit A: `python -m pytest -q toybwr/tests/test_regression.py` | stops with "no regression baseline for model version 2.1.0" (rule 5), by design |
| MC-R3b `_2.1.0` regenerated equals stored | FUELLIB 3.7 items 2, 3 | manual | in `XB` (commit B): regenerate the pair with `tests/make_bwr_regression_baseline.py`, unchanged, into a scratch folder (arguments as the Engineer's build note gives them) | every array byte-identical to the committed `_2.1.0`; only `commit` and `date_utc` differ |
| MC-R3c `_2.1.0` against `_2.0.0` | B-13.4, B-13.9; FUELLIB 3.7 item 2; regression scope 3 | auto (T-6) and manual | T-6 identity test; and by hand `tests/mc01/compare_baselines.py <_2.0.0> <_2.1.0>` (loads every array and the metadata of both pairs) | same array names, shapes, dtypes and `tobytes()` for every array (218 in 2.0.0); metadata differs only in `identifier`, `model_version`, `data_files`, `commit`, `date_utc`, `decision`, environment fields; seeds, case list and CLI text equal |
| MC-R3d same-machine control | B-13.4 ("on the same machine") | manual | in `X200`, regenerate `_2.0.0` with the same generator into a scratch folder; compare with the stored `_2.0.0` | byte-identical arrays. If this fails, the machine differs from the one that made `_2.0.0`, and MC-R3c is judged against the regenerated `_2.0.0` instead; I record which |
| MC-R3e lock readers | B-13.9; SPEC-TECH-001 7.6 | auto | `python -m pytest -v -rs toybwr/tests/test_regression.py` and `python -m pytest -v -rs tests/test_bwr_toy_regression.py`, each in its own process; print the baseline chosen | both pass; both choose `_2.1.0`; the model-side reader imports no `ssga` |
| MC-R3f earlier baselines kept | FUELLIB 3.7 item 4 | manual | `git diff --quiet 2.0.0 <commit B> -- toybwr/tests/data/*_v0* *_2.0.0-dev.1* *_2.0.0-dev.2* *_2.0.0.*` | exit 0 |
| MC-R4a CLI text equals 2.0.0 | B-3.9 last sentence, B-13.4; regression scope 4 | manual | in `X200` and `XB`, for both `python -m toybwr` and `python -m ssga.bwr_toy`: (i) `--random 5 --seed 0` with no `--data`; (ii) the same with `--data` on each of the six files; (iii) `--reference` with no `--data` and on each core; (iv) `--keys K.csv`, K = 3 rows from `default_rng(1).random((3, 78))`; capture stdout and stderr separately; `cmp` stdout | stdout byte-identical between `X200` and `XB` in every case; stderr is the single `model: <identifier>` line, differing only in the identifier; exit 0 |
| MC-R4b CLI errors equal 2.0.0 | B-3.6, B-3.9 last sentence | manual | same two exports: `--data /nonexistent.json --random 1`; `--keys` with a wrong-width file; `--random -1`; `--reference --random 2` | same exit code 2 in both; *(v1.2, F-0490)* standard error equal after dropping argparse's usage lines and the `<prog>: ` prefix of argparse's error line (`f0490_stderr.py --id`); every `error:` line equal apart from any identifier |
| MC-R4c CLI text against the baseline | FUELLIB 3.7; T-16 last clause | auto | the CLI tests that compare with the running version's baseline (`test_random_table_equals_version_baseline`, `test_module_entry_point`, `test_cli_baseline_follows_running_version`) | pass against `_2.1.0` |

## 3. Choosing fresh types (B-1.1, B-13.5, B-13.6, B-13.7)

All rows run on each of the three cores unless the row says otherwise. Counts use F = 30 / 70 / 95 and burned = 48 / 112 / 152.

| Test | Traces to | Kind (auto/manual) | Steps / file | Expected |
|---|---|---|---|---|
| MC-3a keyword only | B-1.1; FUELLIB 3.3 | auto (TE) | `ToyBWR(path, ["E45G4"])` (positional) | `TypeError` (the argument is keyword-only); `ToyBWR(path)` and `ToyBWR()` still work |
| MC-3b `"all"` | B-13.5 | auto (T-7) | `ToyBWR(path, fresh_types="all")` | `fresh_types` = the 42 names sorted; `types` = the same 42; A at 0, B at 1 |
| MC-3c a list | B-13.5 | auto (T-7) | `fresh_types=["E46G4", "E45G4"]` | `fresh_types == ["E45G4", "E46G4"]`; `types == ["A", "B", "E45G4", "E46G4"]` |
| MC-3d A and B left out | B-13.5; FUELLIB 3.3 | auto (T-8) | `fresh_types=["E45G4"]` | `fresh_types == ["E45G4"]`; `types == ["A", "B", "E45G4"]` (A and B kept because burned fuel uses them) |
| MC-3e tuple accepted | FUELLIB 3.3 | auto (TE) | `fresh_types=("E45G4",)` | same model as the list form (same `types`, inventory and identifier) |
| MC-3f order does not matter | B-13.5, B-13.7 | auto (T-7) | `["E46G4", "E45G4"]` vs `["E45G4", "E46G4"]`; `"all"` vs the 42 names written out in reverse order | same `types`, `fresh_types`, `cand_*` arrays (bit-identical) and the same `version` |
| MC-3g `tp` under a selection | B-13.5; FUELLIB 3.3 | auto (T-8) | `fresh_types="all"` | `len(tp[k]) == 42` for every k; `tp[k][i]` equals `data["fuel_types"][types[i]][k]`; `tp[k][0:2]` bit-identical to the default model's `tp[k]` |
| MC-3h problem inventory | B-13.6; FUELLIB 3.4 | auto (T-9) | `fresh_types=["E45G4", "E46G4"]` | `n_cand` = burned + 2F (108 / 252 / 342); ids 0..F−1 are E45G4, F..2F−1 E46G4, each at `cand_E0` 0.0, `cand_batch` "fresh"; then the file's burned entries in file order with their type, exposure and batch unchanged |
| MC-3i counts | B-13.6 | auto (T-9) | one type; two types; `"all"`; `["A", "B"]` on the 240 core | `n_cand` 78, 108, 1308, 108; on 560: 182, 252, 3052, 252; on 764: 247, 342, 4142, 342 |
| MC-3j `["A", "B"]` is not the default | B-13.6; FUELLIB 3.4 | auto (TE) | `ToyBWR(path, fresh_types=["A", "B"])` | `n_cand` 108 on 240; identifier has `.types.` part; `decode` of a (1, 78) key array raises `ToyBWRInputError` naming shape `(P, 108)` (E-E01) |
| MC-3k no reference | B-13.6; FUELLIB 3.3 | auto (T-9) | any selection | `reference_pattern is None`; `reference_keys()` raises `ValueError` |
| MC-3l a selection works end to end | B-13.5, B-13.6 | auto (TE) | `fresh_types=["E45G4"]` and `"all"`: `evaluate_patterns(decode(default_rng(0).random((5, n_cand))))` | runs; every result key has the shapes of SPEC-TECH-001 3.4; values finite; `n_solve_unconverged` reported; `model_version` carries the `.types.` part |
| MC-3m physics unchanged by a selection | B-13.5; FUELLIB 6 | auto (T-12) | per core: the reference loading's types and exposures (by name), evaluated by `evaluate_loading` on the default model and on `"all"` (indices mapped by name), same batch, with the same `fresh` mask | every result key bit-identical, apart from `model_version` |
| MC-3n one type fills every fresh position | B-13.6 | auto (TE) | `fresh_types=["E45G4"]`: a pattern that puts fresh candidates in all positions the reference loading loads fresh (24 / 56 / 76), burned candidates elsewhere, via `evaluate_patterns` | accepted; `n_fresh` equals 24 / 56 / 76; `cost` equals `n_fresh × cost_Musd(E45G4)` |
| MC-3o more fresh than default | B-13.6; FUELLIB 3.4 | auto (TE) | 240 core, `["E45G4", "E46G4"]`: a pattern with 31 or more fresh candidates | accepted (the default problem caps fresh at 30) |
| MC-3p identifier part | B-5.4, B-13.7; FUELLIB 3.6; SPEC-TECH-001 5.1 | auto (T-11) | `fresh_types=["E46G4", "E45G4"]` | `version == base + ".types." + sha256("E45G4,E46G4".encode("utf-8")).hexdigest()[:12]`, where base is the default identifier; matches `^bwr-toy-\d+\.\d+\.\d+(-dev\.\d+)?\+data\.[0-9a-f]{12}(\.types\.[0-9a-f]{12})?(\.local)?(\.modified)?$` |
| MC-3q identifier distinct per set | B-13.7 | auto (TE) | 10 different sets, including `["A", "B"]`, `"all"`, single names | 10 distinct identifiers, all distinct from the default |
| MC-3r suffix order | SPEC-TECH-001 5.1, 5.4 | auto (T-11) | selection on an `X200` data file (`.local`); then change `m.ctl` and evaluate (`.modified`) | `…+data.<h>.types.<s>.local` and `….types.<s>.local.modified` in that order |
| MC-3s identifier everywhere | B-13.7; FUELLIB 3.6 | auto (TE) | selection: `m.version`, `result["model_version"]`, `--version`, the CLI `model:` line | all carry the same `.types.` part |
| MC-3t mixing refused | B-13.7; SPEC-TECH-001 5.7 | manual | *(v1.2)* a raw results file of one problem in which some runs carry the default identifier and some a `.types.` identifier (made from the MC-R2e output by editing the `model_version` of one algorithm's BWR-cost rows); `python benchmarks/run_bwr_benchmark.py analyze --raw <mixed> --out <scratch>` | `error: results for <problem> come from more than one model version: …` on stderr, exit 2 |
| MC-3y *(v1.2, F-0486)* reference keys under a selection | B-13.6; FUELLIB v1.3 3.3 | auto (hook `test_reference_keys_under_a_selection`) and manual | `ToyBWR(fresh_types=["E45G4"]).reference_keys()`; the same with `["A", "B"]` and `"all"`; default problem `ToyBWR().reference_keys()`; default problem on a copy of the 240 file without `reference_pattern` | under a selection: `ToyBWRInputError` (a `ValueError`) `this model was built with fresh_types and has no reference_pattern; the reference loading belongs to the default problem`; default problem: keys of length 78; file without the pattern: the existing `the data file has no reference_pattern` |
| MC-3u pickle | SPEC-TECH-001 9.6 | auto (TE) | `pickle.loads(pickle.dumps(ToyBWR(fresh_types=["E45G4"])))` | same `types`, `fresh_types`, `n_cand`, `version`; one evaluation bit-identical |
| MC-3v no `ssga` import with a selection | B-2.6; SPEC-TECH-001 9.8 | auto (T-17) | the isolation fresh-process check, run once with `fresh_types="all"` | no `ssga` module in `sys.modules` |
| MC-3w user file: default rule | FUELLIB 3.1; B-9.12 | auto (TE) | a copy of the 240 file with a third non-library type C (no descriptor keys) added to `fuel_types` and used nowhere | default `types == ["A", "B", "C"]` (every non-library type, as in 2.0.0) |
| MC-3x user file: library types excluded by default | FUELLIB 3.1 | auto (TE) | a copy of the 240 file with A, B and two described types, one with `library: true` | default `types` holds A, B and the non-library described type, not the library one |

## 4. Errors (B-9.12, B-13.8)

Every row also checks: the exception is `toybwr.ToyBWRInputError`, `isinstance(e, ValueError)` is True (B-2.5), and, where an evaluation is involved, no result is returned (B-9.10). Context `C` = `ToyBWR(fresh_types) [bwr_toy_data.json]`.

| Test | Traces to | Kind (auto/manual) | Steps / file | Expected |
|---|---|---|---|---|
| MC-4a wrong kind | B-13.8 item 1; FUELLIB 3.3 | auto (T-13) | `fresh_types=3`; also `{"E45G4"}` (a set) and `np.array(["E45G4"])` | `C: fresh_types must be None, 'all' or a list of fuel-type names; got 3` (and the same form for the others) |
| MC-4b a bare name | B-13.8 item 1 | auto (T-13) | `fresh_types="E45G4"` | `C: fresh_types must be None, 'all' or a list of fuel-type names; got 'E45G4' (put one name in a list: ['E45G4'])` |
| MC-4c not a string element | FUELLIB 3.3 | auto (T-13) | `["E45G4", "E46G4", 7]` | `C: fresh_types[2] must be a fuel-type name (str); got 7` |
| MC-4d empty | B-13.8 item 1 | auto (T-13) | `[]`; `()` | `C: fresh_types must name at least one fuel type; got []` |
| MC-4e twice | B-13.8 item 1 | auto (T-13) | `["E45G4", "E45G4"]` | `C: fresh_types names 'E45G4' twice` |
| MC-4f unknown | B-13.8 item 1 | auto (T-13) | `["E45G4", "E45G9"]`; also `["all"]`, `["e45g4"]`, `["ALL"]` | `C: fresh_types[1] 'E45G9' is not a fuel type of this data file (defined: …)`; the list holds all 42 names in sorted order, none elided |
| MC-4g no fresh entry | FUELLIB 3.3 | auto (TE) | a copy of the 240 file with every inventory batch set to a non-fresh value and no `reference_pattern`, with `fresh_types=["A"]` | `C [<copy name>]: fresh_types needs at least one fresh entry in the inventory to set the number of fresh candidates per type; this data file has none` |
| MC-4h order of checks | SPEC-TECH-001 4.2 (E-L18 after `check_data`) | auto (TE) | a file that fails E-L07 and an unknown name | the E-L07 message, not E-L18 |
| MC-4i E-E12 | B-13.6, B-13.8 item 3; SPEC-TECH-001 4.3 | auto (T-14) | `fresh_types=["E45G4", "E46G4"]`; `evaluate_loading(t, E0, fresh=FR)` with position 5 of loading 0 type A and `FR[0, 5]` True | `ToyBWR.evaluate_loading(fresh) [bwr_toy_data.json]: loading 0, position 5 is marked fresh with type A, which is not a fresh type of this problem (fresh types: E45G4, E46G4)` |
| MC-4j E-E12 not run | FUELLIB 3.4 | auto (T-14) | the same call without `fresh`; the same `fresh` on the default problem | both evaluate with no error |
| MC-4k type index range | B-9.8; SPEC-TECH-001 4.3 E-E05 | auto (TE) | `"all"`: t = 42 and t = −1 | *(v1.1, F-0444)* exactly `ToyBWR.evaluate_loading(t) [bwr_toy_data.json]: fuel-type index must be 0..41 (<', '.join(m.types)>); got <t> at loading 0, position 5`, for t = 42 and t = −1 |
| MC-4l exposure on a library type | B-9.9; E-E06 | auto (TE) | `"all"`: a library type at E0 = 15000 | message names the type (for example `type E45G4`) and adds the MWd/t hint |
| MC-4m E-L16 (a) to (h) | B-13.8 item 2; FUELLIB 3.8 | auto (T-15) | for each rule, a copy of the 240 file with one value broken in `E45G4` or `E45G0`: drop `n_gd_rods`; `library` 1; `enrichment_wt_pct` 45 and 0; `n_gd_rods` 12.5 and −1; `gd2o3_wt_pct` null on `E45G0` and 21; `n_gd_rods` 0 with `gd2o3_wt_pct` 4; `n_gd_rods` 12 with `gd2o3_wt_pct` 0; `E_bo` 6.0 on `E45G0`; `E_bo` 0 on `E45G4`; `cost_Musd` 0 | each gives the 3.8 message for its rule, naming the file's base name and the key path. *(v1.1, F-0433)* exact text for both directions: (f1) `n_gd_rods 0 but gd2o3_wt_pct 4`, (f2) `n_gd_rods 12 but gd2o3_wt_pct 0; a type with Gd rods has gd2o3_wt_pct > 0 (or null when not stated)`, (g1) `no Gd rods but E_bo 6.0`, (g2) `12 Gd rods but E_bo 0; a type with Gd has E_bo > 0 (a two-mode curve)` |
| MC-4n E-L17 | B-13.8 item 2 | auto (T-15) | `E45G0` with `k_peak` 1.30 and `k0` 1.32 | `bwr_toy_data.json: fuel_types.E45G0 has E_bo 0, so k_peak must equal k0 (a single-mode curve); got k0 1.32, k_peak 1.30` |
| MC-4o E-L12 sentence | B-13.8 item 2 | auto (T-15) | inventory entry 17 set to type `E45G4` | `bwr_toy_data.json: inventory[17].type 'E45G4' is a library type; the data file's inventory uses non-library types only` |
| MC-4p descriptor rules also bind A and B | FUELLIB 3.8 | auto (TE) | A with `cost_Musd` 0; A with `gd2o3_wt_pct` 0 (8 rods) | refused (E-L16 (h), (f)) |
| MC-4q 2.0.0 files still accepted | B-9.12, B-13.8 last sentence | auto (T-15) | the three `X200` data files; a 2.0.0-style user file with A, B and type C, `E_bo` 0 and `k_peak` ≠ `k0`, no descriptor keys | all load; identifiers end `.local`. See F-0441 for files with a stray descriptor key |
| MC-4r E-L15 over a selection | FUELLIB 3.8 | auto (TE) | a copy of the 240 file where `E49G8`'s `b` makes hot k-inf ≤ 0 within one cycle; build with no selection, then with `["E49G8"]` | the default build loads; the selection build is refused with the E-L15 message |
| MC-4t *(v1.1, F-0440)* E-L16 (g3) rise | B-13.8 item 2; FUELLIB 3.8 (g3) | auto (T-15) and auto (TE) | E45G4 with `k0` 1.03, `k_peak` 1.02; A with `k_peak` 1.04; B with `k_peak` 1.07; E45G2 with `k_peak` = `k0` − 0.01 | `bwr_toy_data.json: fuel_types.<T> has <n> Gd rods but k_peak <kp> is not above k0 <k0>; a type with Gd has a burnable-absorber rise (k_peak > k0)` |
| MC-4u *(v1.1, F-0431)* E-L12 list | FUELLIB 3.8 E-L12 | auto (`test_errors.py`) and auto (TE) | inventory entry 17 set to type `C` (undefined) | `bwr_toy_data.json: inventory[17].type 'C' is not a defined fuel type (the inventory may use: A, B)` |
| MC-4s same messages through `ssga` | B-2.2; SPEC-TECH-001 4.1 | auto (TE) | MC-4b, MC-4f and MC-4i through `ssga.bwr_toy.ToyBWR` | identical messages; same class |

## 5. The command line (B-3.9)

Each row runs on both `python -m toybwr` and `python -m ssga.bwr_toy`, from the repository root of `XB`, and checks that the two give byte-identical stdout, the same stderr and the same exit code (SPEC-TECH-001 9.7). *(v1.2, F-0490)* "The same stderr" is judged as SPEC-TECH-001 v7.22 9.7 says: argparse's usage lines are not compared, argparse's error line is compared after its `<prog>: ` prefix, and the `model:` line and the model's `error:` line are compared byte for byte (`tests/mc01/f0490_stderr.py`). Hook T-16 covers MC-5a to MC-5e on the model side; I run every row by hand as well, since the GA-side command has no hook of its own.

| Test | Traces to | Kind (auto/manual) | Steps / file | Expected |
|---|---|---|---|---|
| MC-5a random | B-3.2, B-3.9 | auto (T-16) and manual | `--fresh-types E45G4 --random 2 --seed 0` | exit 0; stdout: the B-3.1 header and 2 rows, 9 columns, same format as without the option; stderr: one line `model: bwr-toy-2.1.0+data.<h>.types.<s>` |
| MC-5b all, on each core | B-3.3, B-3.9 | manual | `--fresh-types all --random 2 --seed 0 --data <each of the six files>` | exit 0; table; `model:` line with the `.types.` part of the 42 names |
| MC-5c version | B-3.4, B-3.9, B-13.7 | auto (T-16) and manual | `--fresh-types all --version`; `--fresh-types E46G4,E45G4 --version`; `--fresh-types " E45G4 , E46G4 " --version` | stdout: the identifier equal to `ToyBWR(fresh_types=…).version` for that set; the last two print the same identifier (order and spaces ignored); exit 0 |
| MC-5d with `--reference` | B-3.9; FUELLIB 3.5 | auto (T-16) and manual | `--reference --fresh-types all`; also the option order reversed | stderr exactly `error: ToyBWRInputError: --reference evaluates the data file's own inventory; it cannot be combined with --fresh-types`; empty stdout; exit 2 |
| MC-5e empty name | B-3.9; FUELLIB 3.5 | auto (T-16) and manual | `--fresh-types "E45G4,,E46G4" --random 1`; `--fresh-types "" --random 1`; `--fresh-types "E45G4," --random 1` | stderr exactly `error: ToyBWRInputError: --fresh-types has an empty name; give 'all' or names separated by commas`; exit 2 |
| MC-5f option with no value | B-3.9 | manual | `--fresh-types` as the last argument | *(v1.1, F-0442)* also with `--fresh-types --random 1`: exit 2, no traceback, nothing on stdout; stderr is argparse's usage line(s) then `<prog>: error: argument --fresh-types: expected one argument`; *(v1.2, F-0490)* the two commands compared after the `<prog>: ` prefix, usage lines not compared |
| MC-5m *(v1.1, sweep)* option twice; empty name with `--reference` | FUELLIB 3.5 | manual | `--fresh-types E45G4 --fresh-types E46G4 --version`; `--reference --fresh-types ""` | first: the identifier of `["E46G4"]`, exit 0; second: the empty-name line, exit 2 |
| MC-5g unknown name | B-3.6, B-3.9 | auto (T-16) and manual | `--fresh-types E45G9 --random 1`; `--fresh-types ALL --version`; `--fresh-types all,E45G4 --version` | one stderr line `error: ToyBWRInputError: ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types[0] 'E45G9' is not a fuel type of this data file (defined: …)` (index and name per case); exit 2; nothing on stdout |
| MC-5h repeated name | B-3.9, B-13.8 | manual | `--fresh-types E45G4,E45G4 --random 1` | `error: ToyBWRInputError: ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types names 'E45G4' twice`; exit 2 |
| MC-5i keys file | B-3.2, B-3.9; FUELLIB 3.5 | manual | `--fresh-types E45G4,E46G4 --keys K108.csv` (2 rows of 108 values in [0, 1]); then the same option with a 78-wide file | first: exit 0, 2 table rows; second: the existing key-shape `error:` line naming 108; exit 2 |
| MC-5j data error first | B-3.6 | manual | `--fresh-types all --random 1 --data /nonexistent.json` | the existing missing-file `error:` line; exit 2 |
| MC-5k table equals Python | B-3.9 | auto (TE) | stdout of MC-5a against a table built in Python from `ToyBWR(fresh_types=["E45G4"])` and the same keys (`default_rng(0)`, as the CLI draws them per the build note) | same numbers |
| MC-5l no `ssga` import | SPEC-TECH-001 9.8 item 2 | manual | `python -X importtime -m toybwr --fresh-types all --random 1 --seed 0` | exit 0; no `ssga` module in the import log |

## 6. Documentation (B-11.9, B-13.10)

The docs land after the build (F-0408). I plan these checks for the docs run; the Writer's own check is T-18.

| Test | Traces to | Kind (auto/manual) | Steps / file | Expected |
|---|---|---|---|---|
| MC-6a library chapter | B-13.10 item 1 | manual | read the manual chapter | all 42 types in a table with their curve values and descriptors; a k-inf figure per enrichment (8) or per type; the basis with sources and evidence strength, or "assumed, no published source found"; table values equal the data file (spot-check 6 types, scripted compare of the whole table if it is Markdown) |
| MC-6b main body | B-13.10 item 2 | manual | manual main body and its input table (B-7.1) | examples still use A and B; the input table points to the chapter |
| MC-6c user guide | B-13.10 item 3 | manual | run every code and command example of the new user-guide sections in `XB` | each runs and prints what the guide shows; the guide covers `fresh_types`, `--fresh-types`, the inventory rule (including "`["A", "B"]` is not the default problem"), the null rule with a safe filter, the new messages, and the `.types.` part |
| MC-6d programmer's manual | B-13.10 item 4 | manual | listings of the changed files: `make_listings.py --check`, and `python -I tests/mc01/listings_compare.py <manual folder> <build>` *(v1.3)* | line-numbered listings match the build's files (every line, the stated line range and SHA-256); *(v1.3, F-0551, decision #22)* the manual cross-references the listings (Appendices A to G) and its own sections where it covers the changed code; spec ids such as B-13.x stay out of user docs |
| MC-6e release notes | B-13.10 item 5 | manual | release notes and changelog for 2.1.0 | present; name the additions; state that the default problem is bit-identical to 2.0.0 and that the data-file part of the identifier changes |
| MC-6f voice and GA-agnostic | B-13.10 item 6; B-12.10 | manual | `grep -n -i -E 'population|genome|fitness|generation' <new doc sections>` and read | no GA terms in new text; "the developers" voice |

## 7. Regression scope (MC-01, A14.6)

| Test | Traces to | Kind (auto/manual) | Steps / file | Expected |
|---|---|---|---|---|
| MC-R1a model-side suite | regression scope 1; SPEC-TECH-001 10.1 | auto | in `XB`, own process: `python -m pytest -v -rs toybwr/tests` | all pass; every skip named and gated on the version or on GA glue; record the count against 2.0.0's 406 passed, 8 skipped |
| MC-R1b GA-side suite | regression scope 1; B-2.3 | auto | in `XB`, own process: `python -m pytest -v -rs tests` | all pass; the one known skip (`test_bwr_toy_adapter.py`, "at 2.x the tag is the version's own baseline") and no new skip without a stated gate; record against 270 passed, 1 skipped at `dbd6484` (v1.1; 228 was the count at tag 2.0.0) |
| MC-R1c frozen files unchanged | B-2.3 | manual | `git diff --stat 2.0.0 <build> -- tests/test_bwr_toy.py tests/test_reference_ga.py tests/test_ssga.py tests/test_cpga.py` | empty |
| MC-R1d only expected test changes | FUELLIB 3.7, 7 | manual | `git diff --stat 2.0.0 <build> -- toybwr/tests tests` | changed or new files are only those section 7 names (new hook tests, `IDENTIFIER_RE` in `test_version.py`, the `_2.1.0` pair); each pin test of 2.0.0 hashes or versions is unchanged |
| MC-R1e pinned 2.0.0 tests still pass | FUELLIB 7 (last bullet) | auto | *(v1.1: two processes)* `python -m pytest -v -rs toybwr/tests/test_version.py toybwr/tests/test_step_baseline_metadata.py toybwr/tests/test_final_baseline_metadata.py`; then `python -m pytest -v -rs tests/test_bwr_toy_data_copies.py tests/test_saved_results_stamp.py tests/test_cpga_usage_shim.py tests/test_bwr_toy_adapter.py` | all pass or skip with a version gate; the running-version test of `test_final_baseline_metadata.py` skips at 2.1.0 (see F-0443) |
| MC-R1f model suite with `ssga` blocked and absent | B-2.6; SPEC-TECH-001 9.8 item 4 | manual | run MC-R1a in an export with `ssga/` removed | same counts as MC-R1a |
| MC-R1g suite time | AC-5 | manual | wall time of MC-R1a + MC-R1b, one core | within 5 minutes |
| MC-R2a constructor callers | FUELLIB 7 callers; B-2.1, B-2.2 | auto (TE) | `toybwr.ToyBWR is ssga.bwr_toy.ToyBWR`; `ssga.bwr_toy.model()` and `BWR_PROBLEMS[...]` build and evaluate a (3, 78) key array; `Problem.model_version` equals the default identifier | pass; no `.types.` part anywhere on the GA side |
| MC-R2b CLI callers | FUELLIB 7 | manual | MC-R4a and MC-R4b (both commands) | as there |
| MC-R2c reference GA | FUELLIB 7; B-2.1 | manual | `python benchmarks/run_reference_ga.py` with its smallest documented run (seed 0; short generation count per its `--help`), in `X200` and `XB` | runs to the end; saved numbers equal between `X200` and `XB` (only `model_version` differs) |
| MC-R2d CPGA | FUELLIB 7; EXT-CPGA-001 | manual | `benchmarks/run_cpga.py --seed 0 --pop 10 --gen 3` in `X200` and `XB` (as D25-3d) | runs to the end; same results apart from `model_version`; rewrite/re-decode True |
| MC-R2e benchmark runner and analysis | FUELLIB 7; SPEC-TECH-001 5.7 | manual | *(v1.2)* `python benchmarks/run_bwr_benchmark.py run --seeds 1 --gens 3 --pop 10 --problems BWR-cost BWR-margin --out <scratch>/raw.json.gz`, then `run_bwr_benchmark.py analyze --raw <that file> --out <scratch>/an` | runs; every row's `model_version` and the file's `model_versions` equal the 2.1.0 default identifier `ToyBWR().version`; analysis runs with no mixed-identifier error |
| MC-R2f generator scripts | FUELLIB 7; SPEC-TECH-001 6.6 | manual | `tests/make_bwr_regression_baseline.py` (MC-R3b) into a scratch folder; *(v1.3, F-0550)* `tests/make_bwr_adversarial_set.py --out <scratch> --commit <build>` with its default arguments, one BLAS thread; then `python -I tests/mc01/compare_adversarial.py <scratch>/bwr_toy_adversarial_set.npz toybwr/tests/data/bwr_toy_adversarial_set.npz` | both run and exit 0; the adversarial generator passes its own self-check (`check_maps`) on all three cores and writes nothing outside the scratch folder. *(v1.3, F-0550)* The committed set is the v0 record made at `2de313f` and is not regenerated (the fast-set records `V13_FAST_SET`, `V13_MAP_RECORD` and CALC-006 index it by position). So the scratch set must equal the committed set on set indexes 0 to 329 of every core, bit for bit: `patterns`, `label`, `kind`, `random_keys`, hot all-rods-out `v0_dr` (column 0), and the hot ARO search keys and sample DRs. Indexes 330 to 369 (hot rodded and cold search loadings) and the v0 hot rodded and cold DR columns are expected to differ and are reported only |
| MC-R2g evaluation paths | FUELLIB 7 (`check_data`, `as_loading`) | auto | the existing physics, errors and batch-dependence tests in MC-R1a; plus MC-2f and MC-3m | pass |
| MC-R2h `ssga` code unchanged | FUELLIB 1 constraint 3, 5 | manual | `git diff --stat 2.0.0 <build> -- 'ssga/*.py' benchmarks` | empty |
| MC-R3 bit identity | regression scope 3 | auto and manual | MC-2f, MC-R3a to MC-R3f | as there |
| MC-R4 CLI text | regression scope 4 | manual | MC-R4a to MC-R4c | as there |
| MC-R5 isolation | B-2.6; SPEC-TECH-001 9.8 | auto | `python -m pytest -v -rs toybwr/tests/test_isolation.py` | pass |

## 8. Coverage of the assignment's items

| Item | Rows |
|---|---|
| B-1.1 (changed) | MC-3a to MC-3d |
| v1.1 findings | F-0440 MC-1l, MC-4t; F-0442 MC-5f; F-0444 MC-4k; F-0433 MC-4m; F-0431 MC-4u; F-0443 MC-R1e |
| B-3.9 (new) | MC-5a to MC-5l, MC-R4a, MC-R4b |
| B-5.4 (changed) | MC-2c, MC-3p to MC-3s |
| B-9.12 (new) | MC-4a to MC-4s |
| B-13.1 | MC-1a to MC-1d |
| B-13.2 | MC-1e to MC-1h |
| B-13.3 | MC-1k to MC-1o |
| B-13.4 | MC-2a to MC-2f, MC-R3a to MC-R4c |
| B-13.5 | MC-3b to MC-3g, MC-3l, MC-3m |
| B-13.6 | MC-3h to MC-3o, MC-4i, MC-4j |
| B-13.7 | MC-3p to MC-3t |
| F-0486 (v1.2) | MC-3y |
| F-0490 (v1.2) | MC-R4b, MC-5 preamble, MC-5f |
| B-13.8 | MC-4a to MC-4s, MC-5d to MC-5h |
| B-13.9 | MC-2c to MC-2e, MC-R3a to MC-R3f |
| B-13.10, B-11.9 | MC-6a to MC-6f |
| Decision #26, rule (a) (v1.3); FUELLIB v1.4 T-19 to T-26 | F-0636 MC-7i; T-19 MC-7a; T-20, T-21 MC-7b; T-22 MC-7c; T-23 MC-7d; T-24 MC-7f; T-25 MC-7e; T-26 MC-7g; 3.4.1 item 5 MC-7h; rerun list section 11 |
| F-0550 (v1.3) | MC-R2f |
| F-0551 (v1.3) | MC-6d |
| Hooks T-1 to T-18 | T-1 MC-1a; T-2 MC-1e to 1g; T-3 MC-1h; T-4 MC-1k; T-5 MC-2a, 2c; T-6 MC-2d, R3c; T-7 MC-3b, 3c, 3f; T-8 MC-3d, 3g; T-9 MC-3h, 3i, 3k; T-10 MC-1c; T-11 MC-2c, 3p, 3r; T-12 MC-3m; T-13 MC-4a to 4f; T-14 MC-4i, 4j; T-15 MC-4m to 4o, 4q; T-16 MC-5a, 5c to 5e, 5g, R4c; T-17 MC-3v; T-18 MC-6 |

## 9. Gaps, risks and what I could not settle

- **Findings.** F-0439 to F-0444 record the gaps I found. None blocks the run. Where a row depends on one, it says so.
- **Arguments not given to me.** I don't have the documented arguments of `run_reference_ga.py`, `run_benchmark.py`, `analyze.py` and the two generator scripts. MC-R2c, MC-R2e and MC-R2f use each script's smallest documented run, read from its `--help` or the build note in D-0042.
- **Same machine.** B-13.4 promises bit identity on the same machine. MC-R3d checks that the D-0042 machine reproduces the stored `_2.0.0`; if it doesn't, I judge MC-R3c against a regenerated `_2.0.0` and say so in the results.
- **Batch composition.** Results depend on the batch a loading is in (B-1.9). MC-2f, MC-3m and MC-5k compare the same loadings in the same batches on both sides.
- **Cost of `"all"`.** With `"all"`, `n_cand` is 1308 / 3052 / 4142. No spec item sets a time bar for a selection. I record the build and evaluation time of MC-3l and MC-5b for information only.

## 10. The depletion window, rule (a) (decision #26) *(v1.3)*

The rule (D-0046 header): N = 11 when any chosen fresh type is a library type; otherwise the data file's `cycle.n_steps` (7). It is derived in the constructor, with no data key; the data files and their hashes do not change; the version stays 2.1.0; E-L15 is checked at the effective N. SPEC-COMP-MC01-FUELLIB v1.4 states it in 3.4.1 (constant `toybwr.model.LIBRARY_N_STEPS = 11`; a library type is one whose record has `"library": true`; N is set after the problem inventory and before `_validate()`). These rows run on commit G (T-MC01-3i) or later, in a `/tmp` worktree, with one BLAS thread. `A440` is a worktree of `a440f31`, the reference for identity. "M" rows are v1.4 suite tests that I check exist, pass and assert what the row says; "TE" rows are mine.

| Test | Traces to | Kind (auto/manual) | Steps / file | Expected |
|---|---|---|---|---|
| MC-7a who gets which N | Decision #26 rule (a); FUELLIB v1.4 3.4.1 table, T-19; B-13.6 (proposed) | auto (T-19) and auto (TE) | T-19 in the suite; and `python -I tests/mc01/window_rule.py rule <build>`: every row of `RULE_TABLE` on 240, 560 and 764 | `LIBRARY_N_STEPS == 11`; `m.n_steps` is 7 for the default problem, `["A", "B"]`, `["A"]` and `["B"]`; 11 for `["E45G4"]`, `["A", "E45G4"]`, `["B", "E42G0"]`, `["E45G4", "E46G4"]` and `"all"`, on every core; `m.data["cycle"]["n_steps"] == 7` in every case; a copied 240 file with `"library": false` on E45G4 and `["E45G4"]` gives 7 (T-19; dropped only if the build note says a load rule refuses the file) |
| MC-7b N = 7 problems bit-identical to `a440f31` | Decision #26 (identity); B-13.4; FUELLIB v1.4 3.4.1 "Identity", T-20, T-21 | auto (T-20) and auto (TE, T-21) | T-20 in the suite; and (T-21) `window_rule.py dump` in `A440` and in the build, each in its own process, then `window_rule.py compare <a440>.npz <build>.npz`. Each core: default problem (300 random loadings, seed 20261208, and the reference loading), `["A", "B"]`, `["A"]`, `["B"]` (300 random loadings each) | every array bit-identical, including `n_steps` and the identifier; the `_2.1.0` lock (T-6, both lock tests) passes unchanged. The `A440` dump was made in D-0046 (log `7b-reference-dump-a440f31.log`, SHA-256 recorded there) |
| MC-7c output lengths N + 1 | FUELLIB v1.4 3.4.1 item 3, T-22 | auto (T-22) and auto (TE) | T-22; and `window_rule.py rule` (5 random loadings per row, all three cores) | `keff`, `keff_rod`, `rod_x` shape (P, N + 1); `rpf_states`, `E_states` shape (P, N + 1, n_pos): 12 states on a library choice, 8 on `["A", "B"]` and the default problem; `n_lim` 8 |
| MC-7d the cap | FUELLIB v1.4 3.4.1 item 3, T-23; F-0561, F-0595 | auto (T-23) and auto (TE) | T-23; and `window_rule.py rule` | every `L_efpd` at most (N + 2) · dE · EFPD per GWd/t: 880.43 EFPD at N = 7, 1271.74 EFPD at N = 11 (T-23: `13 * m.dE * m.efpd_per_gwdt`, `round(.., 2) == 1271.74`); under `"all"` every `L_efpd` of 50 random loadings is 1271.74 to 0.01 EFPD, on every core (T-23 on 240, 20 vectors) |
| MC-7e E-L15 at N = 11 under `"all"` | FUELLIB v1.4 3.4.1 item 3 and order, T-25; E-L15 unchanged (decision #26) | auto (T-25) and auto (TE) | T-25; and `window_rule.py rule`: `ToyBWR(core_data_path(n), fresh_types="all")` on each core | builds with no error on all three cores; lowest `kinf_hot(cand_type, cand_E0 + 3 * n_steps * dE)` > 0.1 (CALC-019: 0.12); with `LIBRARY_N_STEPS` patched to 13, `"all"` on 240 raises `ToyBWRInputError` with the E-L15 message |
| MC-7f share at the cap against CALC-019 (slow; not in the suites) *(v1.3 final: nine cases, see the change table)* | Decision #26 evidence; FUELLIB v1.4 T-24; CALC-019 | manual (TE) | `python -I tests/mc01/window_rule.py share <build>` (300 random key vectors per case, seed 20261208), on CALC-019's seven cases as the notebook lists them; the script also covers the other cases of the T-MC01-3g table | share at the cap, share extrapolated and `L_efpd` median (IQR) equal CALC-019's figures to its printed digits: at N = 11 on each choice, at N = 7 on each default problem (T-MC01-3g, for example: 240 E45G4+E46G4 0 % / 0.7 %, 891 (101); 764 E45G4+E46G4 0.3 % / 11 %, 1027 (48); every `"all"` 100 % at 1272; 764 default at N = 7 15.0 % / 64 %, 715 (129)) |
| MC-7g F-0564 messages | F-0564; FUELLIB v1.4 3.3 (v1.4 rows), T-26; B-13.8 | auto (T-26) and manual | T-26; and by hand in Python and with `--fresh-types` on both command lines: `fresh_types="ALL"` and `"All"` (str); `["ALL"]`; `["all"]`; `["E45G4", "ALL"]`; a copied data file defining a type named `All` with `["All"]`; `--fresh-types ALL --random 1` | each message exactly as v1.4 3.3 gives it; `["E45G4", "ALL"]` keeps the unknown-name message with the full list; the file with a type `All` accepts `["All"]`; on the command line one `error:` line, exit 2, the same on both command lines |
| MC-7h command line under a choice *(v1.3 final: the column prints `1271.7`)* | B-3.9; FUELLIB v1.4 3.4.1 item 5 | manual | both command lines, from the build root: `--fresh-types E45G4 --random 2 --seed 0`; `--fresh-types all --random 2 --seed 0` on each core; `--random 2 --seed 0` with no option; `--fresh-types A,B --random 2 --seed 0` | exit 0; the table, the `model:` line and every error line keep their form; no line about the window or the cap (v1.4 item 5: the command line prints none); under `all` the `L_EFPD` column shows 1271.74; with no option and with `A,B` stdout is byte-identical to the same command at `a440f31`; both command lines give the same stdout |
| MC-7i *(v1.3 final)* F-0636: GA-side half of T-26 | F-0636; FUELLIB v1.4 T-26 (G side) | manual | from the build root: `python -m ssga.bwr_toy --fresh-types ALL --random 1`, and the same with `python -m toybwr` | one stderr line `error: ToyBWRInputError: ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types[0] 'ALL' is not a fuel type of this data file; did you mean 'all'?`; nothing on stdout; exit 2; both command lines byte-identical |

## 11. Rows to rerun on commit G *(v1.3)*

`ToyBWR.__init__` and the evaluation change in commit G, so these existing rows run again on commit G (and the docs commit, for MC-6). Rows not listed keep their D-0042 to D-0046 results.

| Row | Why | What changes in the expected result |
|---|---|---|
| MC-R1a, MC-R1b (with MC-R1d, MC-R1e, MC-R1f, MC-R1g) | the suites gain T-19, T-20, T-22, T-23, T-25, T-26 and T-12 changes (v1.4 3.4.1 item 3: the only test whose expected values move) | new counts; record against 474 passed, 9 skipped and 275 passed, 1 skipped at `a440f31` (T-MC01-3h); *(v1.3 final)* expected 499 passed, 9 skipped and 275 passed, 1 skipped (T-MC01-3i); the only changed existing test is T-12 (`test_t12_physics_unchanged_by_a_selection`) |
| MC-2f | default evaluation must stay bit-identical | unchanged: bit-identical to `X200` |
| MC-R3c (with MC-R3e) | `_2.1.0` must hold unchanged | unchanged: both lock tests pass, `_2.1.0` against `_2.0.0` as before |
| MC-R4a to MC-R4c | CLI text of the default problem | unchanged: byte-identical to 2.0.0 |
| MC-5a to MC-5m | the CLI under a choice evaluates at N = 11 | same form; values under a library choice move; MC-5k still equals Python |
| MC-R2e (short BWR runner) | runs the default problems through the GA glue | unchanged identifier; runs to the end |
| MC-R2f | the generator builds models through `ToyBWR.__init__` | unchanged: as the v1.3 row |
| MC-3l, MC-3m | evaluation under a selection | shapes now N + 1 for the time-dependent outputs (MC-7c) |
| MC-6a to MC-6f | the docs describe the window, the cap and the test counts | the new counts of MC-R1a and MC-R1b wherever the guide or manual prints them; the doc places of v1.4 item 7 state the window and the cap; MC-6d listings regenerated for the changed modules and still exact |

## Proposed glossary entries

- **Default problem:** the model built with no choice of fresh types; bit-identical to 2.0.0 apart from the identifier.
- **Selection part (of the identifier):** the `.types.<12 hex>` part that a model built with a choice of fresh types adds after the data part.
- **Burned entries:** the inventory entries that are not fresh; a choice of fresh types keeps them unchanged.
