---
id: TEST-RESULTS-2.1.0
type: test-results
author_role: test-engineer
milestone: MC-01 (release 2.1.0)
version: 1.4
status: in-review
owner: team
inputs: ["D-0048 (T-MC01-4g)", F-0660, F-0630, F-0677, "repository 8ff8855 (docs/)", "D-0046 (T-MC01-4f)", "TEST-PLAN-MC01 v1.3 (final)", "SPEC-COMP-MC01-FUELLIB v1.4", "build/notes/T-MC01-3 (T-MC01-3g, T-MC01-3i)", "build/logs/T-MC01-3j/docs-commit.txt", F-0636, "D-0046 (T-MC01-4e)", TEST-PLAN-MC01 v1.3, F-0550, F-0551, F-0552, release/release-notes-2.1.0.md, TEST-PLAN-MC01 v1.2, "SPEC-COMP-MC01-FUELLIB v1.3", "SPEC-TECH-001 v7.22", F-0486, F-0490, "D-0043 (T-MC01-4c)", TEST-PLAN-MC01 v1.1, "SPEC-BEH-001", "SPEC-COMP-MC01-FUELLIB v1.2", "SPEC-TECH-001 (3.3, 4, 5, 9)", BUILD-T-MC01-3, F-0439, F-0440, F-0441, F-0442, F-0443, F-0444, TEST-RESULTS-2.0.0, "D-0042 (T-MC01-4b)"]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, release-manager]
---

# Results D-0042: TEST-PLAN-MC01 v1.1 and the MC-01 regression scope on 2.1.0

## Summary

I ran every row of TEST-PLAN-MC01 v1.1 that can run on the build, and regression scope items 1 to 4, on the branch head `5bd114a` (code commit `ea9583a`). Everything I ran passes, apart from one spec-wording point on the argparse usage text (F-0490, polish). The default problem is bit-identical to 2.0.0 on all three cores: 765 arrays by script (MC-2f), 218 baseline arrays (MC-R3c), and the command-line tables (MC-R4a). I confirmed and closed F-0440, F-0442, F-0443 and F-0444. I did not run three rows: MC-3t, MC-R2f and the MC-6 documentation rows. Reasons are in "Not run".

## Build, references and environment

- **XB**: a `git worktree` of `5bd114a` at `/tmp/mc01-xb`. I used a worktree, not `git archive`, because some tests need git.
- **X200, the 2.0.0 reference**: there is no `2.0.0` tag in this clone. As task.md directs, I used commit `dbd6484` (the branch base) wherever the plan says `2.0.0` (X200, MC-R1c, MC-R1d, MC-R2h, MC-R3f). Its `toybwr/` and data files are 2.0.0's (tag commit `dbafa59`), and its `ssga/` and `tests/` hold later GA work. Export: `git archive dbd6484 ':!.devteam' | tar -x -C /tmp/mc01-x200`.
- **Commit A** (MC-R3a): export of `8557ff9` at `/tmp/mc01-xa`.
- **Environment** (`results-MC01/00-env.log`): Python 3.13.18, numpy 2.5.3, scipy 1.18.1 (already installed), pytest 9.1.1, nbconvert 7.17.2, matplotlib 3.11.2, Linux x86_64, 1 CPU. `OMP_NUM_THREADS=OPENBLAS_NUM_THREADS=MKL_NUM_THREADS=1`. No `BWR_*` variable was set.
- **Test scripts** (`tests/mc01/`, not committed): `test_mc01_te.py` (49 TE checks), `dump_default.py` and `compare_default.py` (MC-1h, MC-1i, MC-2a, MC-2b, MC-2f), `compare_baselines.py` (MC-R3b to MC-R3d), `cli_checks.sh` (MC-5, MC-R4), `compare_runs.py` (MC-R2c to MC-R2e).
- **Logs**: `tests/results-MC01/`.

| Command | Log |
|---|---|
| `python -m pytest -v -rs toybwr/tests` (in XB) | `R1a-toybwr-tests.log` |
| `python -m pytest -v -rs tests` (in XB) | `R1b-tests.log` |
| `python -m pytest -v -rs -s tests/mc01/test_mc01_te.py` (cwd XB, `MC01_X200=/tmp/mc01-x200`) | `TE-auto.log` |
| `python -I dump_default.py <tree> …` per tree, then `compare_default.py` | `2f-compare-default.log` |
| `cli_checks.sh /tmp/mc01-xb /tmp/mc01-x200 tests/results-MC01` | `cli-summary.log`, `cli/*` |
| `make_bwr_regression_baseline.py --commit … --decision …` (XB, X200), `compare_baselines.py` | `R3b-*`, `R3c-compare.log`, `R3d-*` |
| `git diff` rows | `git-diffs.log` |

## Results

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| MC-1a | Pass | T-1 in `R1a` (and `ssga/data` in `R1b`) | |
| MC-1b | Pass | T-1 | |
| MC-1c | Pass | T-10; CALC-017 check 2 (MC-1o) | |
| MC-1d | Pass | `tests/test_bwr_toy_data_copies.py` in `R1b`, `R1e`; file unchanged (`git-diffs.log`) | |
| MC-1e, MC-1f, MC-1g | Pass | T-2 | |
| MC-1h | Pass | T-3; TE: A and B values equal X200's in all six files (`2f-compare-default.log`, `AB_*`) | |
| MC-1i | Pass | canonical JSON without `about` and `fuel_types` equals X200's for all six files (`rest_*` in `2f-compare-default.log`). I did this in `compare_default.py`, not a separate `check_rest_unchanged.py` | |
| MC-1j | Pass | `2c-1j.log`: the six texts differ only in the core size; no "every fuel type carries gadolinium" | |
| MC-1k | Pass | T-4 | |
| MC-1l | Pass | `test_mc1l_1m_1n_library_curves`, 3 cores | |
| MC-1m | Pass | same test: hot and cold k-inf > 0 for all 42 types, 0 to 120 GWd/t | |
| MC-1n | Pass | same test: all trend checks hold | |
| MC-1o | Pass | notebook copied into `XB/build/calcs/` and run with `nbconvert --execute` (exit 0); "all 7 checks pass"; `CALC-017-fuel-library.json` and the table have the same SHA-256 after the run; `git status --porcelain` in XB shows only my copied `build/` (no data or figure change) (`1o-*.log`) | |
| MC-2a | Pass | T-5; TE: `types`, `n_cand`, `cand_*`, `reference_pattern` bit-identical to X200 on 3 cores | |
| MC-2b | Pass | every `tp[k]` bit-identical to X200 (`2f-compare-default.log`) | |
| MC-2c | Pass | T-5, T-11; `2c-1j.log`: `bwr-toy-2.1.0+data.2516412fdf24` (240), `…1906666a4259` (560), `…a9f9b90bd3d7` (764), released True; the same from `ToyBWR()`, `ssga.bwr_toy.model()` and both `--version` | |
| MC-2d | Pass | T-6 | |
| MC-2e | Pass | `test_mc2e_2_0_0_file_not_released`: `bwr-toy-2.1.0+data.4b40e548443b.local` (240), `…563ac062b072.local`, `…7aee4f6596df.local` | |
| MC-2f | Pass | 765 arrays bit-identical (3 seeds × 3 sizes, reference pattern, `evaluate_loading` with `fresh`, all 3 cores); `model_version` differs only in the version and data parts | |
| MC-R3a | Pass | commit A: collection stops with `LookupError: no regression baseline for model version 2.1.0 …` (`R3a-commitA.log`) | |
| MC-R3b | Pass | regenerated `_2.1.0` with `--commit 8557ff9…` and the stored decision: 218 arrays byte-identical; only `date_utc` differs (`R3b-compare.log`) | |
| MC-R3c | Pass | T-6; by hand 218 arrays byte-identical; metadata differs only in `commit`, `data_files`, `date_utc`, `decision`, `identifier`, `model_version`; `commit_source` equal (`R3c-compare.log`) | |
| MC-R3d | Pass | `_2.0.0` regenerated in X200: 218 arrays byte-identical to the stored one, so this machine reproduces 2.0.0 and MC-R3c is judged against the stored file (`R3d-compare.log`) | |
| MC-R3e | Pass | `test_regression.py` 18 passed, 2 skipped (GA-glue cases); `tests/test_bwr_toy_regression.py` 19 passed; both choose `…_2.1.0` (`R3e-*.log`); model-side isolation in MC-R5 | |
| MC-R3f | Pass | `git diff --quiet dbd6484 5bd114a -- <the four older pairs>` exit 0 | |
| MC-R4a | Pass | (i) to (iv), both commands: stdout `cmp`-identical X200 vs XB; stderr one `model:` line, differing only in the identifier; exit 0 (`cli-summary.log`) | |
| MC-R4b | Pass with a note | missing file, wrong width, `--random -1`: same stderr, exit 2. `--reference --random 2`: same `error:` line and exit 2, but the argparse usage line now lists `[--fresh-types SPEC]` | F-0490 |
| MC-R4c | Pass | the three CLI baseline tests in `R1a`/`R1b` | |
| MC-3a | Pass | `test_mc3a_keyword_only` | |
| MC-3b, MC-3c, MC-3f | Pass | T-7 | |
| MC-3d, MC-3g | Pass | T-8 | |
| MC-3e | Pass | `test_mc3e_tuple_and_3q_distinct` | |
| MC-3h, MC-3i, MC-3k | Pass | T-9 | |
| MC-3j | Pass | `test_mc3j_a_b_not_default`: `n_cand` 108 / 252 / 342; `.types.` part; E-E01 names `(P, 108)` | |
| MC-3l | Pass | `test_mc3l_end_to_end`: `["E45G4"]` and `"all"`, 3 cores; same result keys and shapes as the default problem; values finite. Build plus 5 evaluations of `"all"` on 764 took under 2 s (information only) | |
| MC-3m | Pass | T-12 | |
| MC-3n | Pass | `test_mc3n_3o_fresh_counts`: `n_fresh` 24 / 56 / 76; `cost` = `n_fresh` × 1 type's `cost_Musd` | |
| MC-3o | Pass | same test: 31 fresh accepted on 240 with two types | |
| MC-3p, MC-3r | Pass | T-11 | |
| MC-3q | Pass | 10 distinct identifiers per core, none the default | |
| MC-3s | Pass | `test_mc3s_identifier_everywhere` | |
| MC-3t | Not run | see "Not run" | |
| MC-3u | Pass | `test_mc3u_pickle` | |
| MC-3v | Pass | T-17 in `R5.log` (9 passed) | |
| MC-3w, MC-3x | Pass | `test_mc3w_3x_user_files` | |
| MC-4a | Pass | T-13 (int); TE: a set and a numpy array give the wrong-kind message | |
| MC-4b, MC-4c, MC-4e | Pass | T-13 | |
| MC-4d | Pass | T-13 (`[]`); TE: `()` gives the same message, ending `got []` | |
| MC-4f | Pass | T-13; TE: `["all"]`, `["e45g4"]`, `["ALL"]`, each with the 42 names in full | |
| MC-4g | Pass | T-13 "no fresh entry" | |
| MC-4h | Pass | E-L07 error first, not E-L18 (`fuel-type field 'k0' must be finite numbers`, the 2.0.0 text) | |
| MC-4i, MC-4j | Pass | T-14 | |
| MC-4k | Pass | exact v1.2 text for t = 42 and t = −1 (F-0444) | |
| MC-4l | Pass | `… gives non-positive k-inf for type E45G4; exposures are in GWd/t (was MWd/t passed?)` | |
| MC-4m | Pass | T-15 (a) to (h), (f1), (f2), (g1), (g2), (g3) exact text; TE adds `enrichment_wt_pct` 0, `n_gd_rods` −1, `gd2o3_wt_pct` 21 | |
| MC-4n, MC-4o | Pass | T-15 | |
| MC-4p | Pass | A with `cost_Musd` 0 → (h); A with `gd2o3_wt_pct` 0 → (f2) | |
| MC-4q | Pass | T-15; TE: 2.0.0 file plus type C with `E_bo` 0 and `k_peak` ≠ `k0`, no descriptors: loads, `.local` | |
| MC-4r | Pass | default build loads; `["E49G8"]` with `b` 0.5 refused: `k-inf curves go non-positive within the exposure range of a cycle` (the 2.0.0 E-L15 text, which names no type or file) | |
| MC-4s | Pass | same class and message through `ssga.bwr_toy.ToyBWR` for MC-4b, MC-4f, MC-4i | |
| MC-4t (v1.1) | Pass | T-15 (g3) on E45G4, A, B; TE on E45G2 (F-0440) | |
| MC-4u (v1.1) | Pass | `test_errors.py` "E-L12 undefined type"; TE same text | |
| MC-5a | Pass | both commands: exit 0, header and 2 rows in the 2.0.0 format; `model: bwr-toy-2.1.0+data.2516412fdf24.types.0df3d3f8e58a` | |
| MC-5b | Pass | six files, both commands, exit 0, `.types.885c52b49288` | |
| MC-5c | Pass | `all` → `….types.885c52b49288`; `E46G4,E45G4` and `" E45G4 , E46G4 "` → `….types.60c2dbcdee2c`, equal to Python's | |
| MC-5d | Pass | both orders: exact text, empty stdout, exit 2 | |
| MC-5e | Pass | three cases: exact text, exit 2 | |
| MC-5f | Pass | argparse form, exit 2, no traceback (F-0442). The two commands' program names differ, as at 2.0.0 | F-0490 (note) |
| MC-5g | Pass | `E45G9`, `ALL`, `all,E45G4` (the last reports `'all'` at index 0): one line, exit 2, empty stdout | |
| MC-5h | Pass | exact text, exit 2 | |
| MC-5i | Pass | 108-wide: exit 0, 2 rows; 78-wide: `each key row needs 108 values; got shape (3, 78)`, exit 2 | |
| MC-5j | Pass | the missing-file line, exit 2 | |
| MC-5k | Pass | `test_mc5k_table_equals_python`: cost and L_EFPD columns equal the Python results to the printed precision | |
| MC-5l | Pass | exit 0; no `ssga` module in the `-X importtime` log | |
| MC-5m (v1.1) | Pass | option twice → identifier of `["E46G4"]` (`….types.64126b8c3265`); `--reference --fresh-types ""` → empty-name line, exit 2 | |
| MC-6a to MC-6f | Not run | documentation run (plan section 6) | |
| MC-R1a | Pass | 471 passed, 9 skipped, 45 s. Against 406 passed, 8 skipped at `dbd6484`. The new skip is `test_final_baseline_metadata.py:145` (version gate); every skip names its gate | |
| MC-R1b | Pass | 275 passed, 1 skipped, 146 s (`test_bwr_toy_adapter.py:694`, "at 2.x the tag is the version's own baseline"). Against 270 passed, 1 skipped at `dbd6484` | |
| MC-R1c | Pass | `git diff --stat dbd6484 5bd114a -- <four frozen files>` empty | |
| MC-R1d | Pass | changed: `test_fuel_library.py` and `tests/test_bwr_toy_fresh_types.py` (new hooks), `test_version.py` (`IDENTIFIER_RE` and its examples only), `test_isolation.py` (T-17), `test_errors.py` (the E-L12 text, F-0431 action 3), the `_2.1.0` pair. No pin of 2.0.0 hashes or versions changed | |
| MC-R1e | Pass | two processes (plan v1.1): 88 passed, 7 skipped; 147 passed, 1 skipped; `test_final_baseline_metadata.py:145` skips at 2.1.0 (F-0443) | |
| MC-R1f | Pass | export of `5bd114a` with `ssga/` removed: 471 passed, 9 skipped, as MC-R1a (`R1f-nossga.log`) | |
| MC-R1g | Pass | 45 s + 146 s = 191 s, under 5 minutes | |
| MC-R2a | Pass | `test_mcr2a_constructor_callers` | |
| MC-R2b | Pass | as MC-R4a, MC-R4b | F-0490 |
| MC-R2c | Pass | `run_reference_ga.py --seed 0 --pop 10 --gen 3 --workers 1` in X200 and XB: both exit 0; saved JSON equal apart from `model_version` (`R2cde-compare.log`) | |
| MC-R2d | Pass | `run_cpga.py --seed 0 --pop 10 --gen 3 --workers 1`: both exit 0; 2 JSON files equal apart from `model_version`. I did not find a rewrite/re-decode line in the text output to check, so that clause rests on the equal results | |
| MC-R2e | Pass, partial | `run_benchmark.py --seeds 1 --gens 2 --pop 10` in both trees, then `analyze.py` in XB: both run, exit 0. The default problems are T1 to T… test problems, not the BWR model, so this run does not exercise the model identifier. The BWR runner is `run_bwr_benchmark.py`, which I did not run | |
| MC-R2f | Partial | `make_bwr_regression_baseline.py` ran (MC-R3b). `make_bwr_adversarial_set.py` not run | |
| MC-R2g | Pass | physics, errors and batch-dependence tests in MC-R1a; MC-2f; MC-3m | |
| MC-R2h | Pass | `git diff --stat dbd6484 5bd114a -- 'ssga/*.py' benchmarks` empty | |
| MC-R3, MC-R4 | Pass | as their rows (MC-R4b with F-0490) | |
| MC-R5 | Pass | `test_isolation.py` 9 passed | |

Regression scope: item 1 (both suites, unchanged tests) passes (MC-R1a to MC-R1f). Item 2 (callers) passes on what I ran (MC-R2a to MC-R2e, MC-R2g, MC-R2h). Item 3 (bit identity) passes (MC-2f, MC-R3a to MC-R3f). Item 4 (command-line text) passes for every standard-output byte and every `error:` line. The argparse usage text is F-0490.

## Findings

- **F-0490** (new; spec-gap-technical, polish): the argparse usage text changes with the new option, which FUELLIB 3.5 "every output byte" does not allow for, and the two commands' program names differ, which predates 2.1.0.
- **Confirmed and closed:** F-0440 (MC-4t), F-0442 (MC-5f), F-0443 (MC-R1e), F-0444 (MC-4k).
- **Tested as built, left with the customer:** F-0439: `--fresh-types` with `--reference` is refused with the 3.5 message (MC-5d). F-0441: files with none of the four trigger keys load (MC-4q). I did not test a 2.0.0 file holding a stray trigger key.

## Not run, and risks

- **MC-3t** (analyze.py refuses mixed identifiers). Not run within the time I had. The `analyze.py` refusal is 2.0.0 code that did not change (`git diff` of `benchmarks` is empty), so the risk is low, but the row has no result yet.
- **MC-R2f**, the adversarial-set generator: not run.
- **MC-R2e** ran the default problems, which do not use the model. `run_bwr_benchmark.py` with the 2.1.0 identifier is not tested here.
- **MC-6a to MC-6f**: the documentation run, after the docs land.
- The plan's MC-R1e command does not work in one process (the model-side conftest blocks `ssga`); I fixed the plan in v1.1. This is not a product problem.
- MC-1o ran in a worktree copy, because the notebook finds the repository from its own folder. I did not run it in the main checkout, so that nothing there could be written.

# Results D-0043: the docs-commit head, the remaining rows and the documentation (v1.1)

## Summary

I reran the regression rows at the docs-commit head `2a4b439` (code as commit E `517b1d2`; the docs commit changes no code, `git diff --stat 517b1d2 2a4b439 -- toybwr ssga` is empty), ran the rows D-0042 left open, and ran the documentation rows on the committed docs. Both suites pass. The default problem is still bit-identical to 2.0.0 (765 arrays, 218 baseline arrays, the command-line tables). MC-3t and MC-R2e (BWR runner) pass. MC-R2f fails: the adversarial-set generator stops on its own self-check, at 2.0.0 (`dbd6484`) as at 2.1.0, so it is not a 2.1.0 regression (F-0550). MC-6a to MC-6c and MC-6f pass. MC-6d passes on the listings, but the programmer's manual has no cross-references to the B-13 items (F-0551). MC-6e passes on the manual's H.8, but the docs commit has no separate release notes or changelog for 2.1.0 (F-0552). I confirmed and closed F-0490.

## Build, references and environment

- **XE**: `git worktree add --detach /tmp/mc01-xe 2a4b439`. Branch `claude/project-thread-gibxdl` head `2a4b439`. I did not touch the main checkout's branch.
- **X200**: the same export of `dbd6484` as in D-0042 (`/tmp/mc01-x200`, unchanged). MC-2f compares XE with the X200 dump made in D-0042 (`/tmp/mc01-d200.npz`, from the same unchanged tree).
- **Environment**: as D-0042 (`results-MC01/00-env.log`): Python 3.13.18, numpy 2.5.3, scipy 1.18.1, pytest 9.1.1, Linux x86_64; `OMP_NUM_THREADS=OPENBLAS_NUM_THREADS=MKL_NUM_THREADS=1`; no `BWR_*` variable set (checked).
- **New script**: `tests/mc01/f0490_stderr.py` (the F-0490 comparison rule, with docstring).
- **Logs**: `tests/results-MC01/D-0043/`.

| Command (cwd `/tmp/mc01-xe` unless stated) | Log |
|---|---|
| `python -m pytest -v -rs -p no:cacheprovider toybwr/tests` | `R1a-toybwr-tests.log`, `R1a-time.log` |
| `python -m pytest -v -rs -p no:cacheprovider tests` | `R1b-tests.log`, `R1b-time.log` |
| `python -I tests/mc01/dump_default.py /tmp/mc01-xe …`, then `compare_default.py /tmp/mc01-d200.* /tmp/mc01-dxe.*` | `2f-compare-default.log` |
| `compare_baselines.py <_2.0.0.npz> <_2.1.0.npz>` | `R3c-compare.log` |
| `cli_checks.sh /tmp/mc01-xe /tmp/mc01-x200 tests/results-MC01/D-0043` | `cli-summary.log`, `cli/*` |
| `f0490_stderr.py [--id] <a.err> <b.err>` on every MC-R4b and MC-5 capture | `f0490-stderr.log` |
| F-0486 calls (Python, see MC-3y) | `F0486-row.log` |
| `run_bwr_benchmark.py run --seeds 1 --gens 3 --pop 10 --problems BWR-cost BWR-margin --out /tmp/mc01-r2e-xe/raw.json.gz`; identifier read from the file | `R2e-bwr-run.log`, `R2e-bwr-identifier.log` |
| `run_bwr_benchmark.py analyze --raw /tmp/mc01-r2e-xe/raw.json.gz --out /tmp/mc01-r2e-xe/an` | `R2e-bwr-analyze.log` |
| `run_bwr_benchmark.py analyze --raw /tmp/mc01-r2e-xe/mixed.json.gz --out …` | `3t-mixed.log` |
| `make_bwr_adversarial_set.py --out /tmp/mc01-r2f --commit 2a4b439` (XE); the same in X200 with `--commit dbd6484` | `R2f-adversarial.log`, `R2f-adversarial-x200.log`, `R2f-time.log` |
| Table J-1 against the six data files (script in the log's header row) | `6a-tableJ1.log` |
| user-guide 2.1 to 2.5 examples | `6c-userguide.log` |
| `make_listings.py --check`; listing lines against the files | `6d-listings.log` |
| GA-term grep on the added doc lines | `6f-ga-terms.log` |

## Results at `2a4b439`

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| MC-R1a | Pass | 474 passed, 9 skipped, 39 s. Against 471 passed, 9 skipped at `5bd114a`: the 3 new cases are `test_reference_keys_under_a_selection` (F-0486). Skips as in D-0042, each with its gate | |
| MC-R1b | Pass | 275 passed, 1 skipped, 116 s (`test_bwr_toy_adapter.py:694`, the known gate). As at `5bd114a` | |
| MC-R1g | Pass | 39 s + 116 s = 155 s, under 5 minutes | |
| MC-2f | Pass | 765 arrays bit-identical to X200; `model_version` differs only in version and data parts; "ALL PASS" | |
| MC-R3c | Pass | T-6 passed in MC-R1a; by hand 218 / 218 arrays byte-identical; metadata differs only in `commit`, `data_files`, `date_utc`, `decision`, `identifier`, `model_version`. `git diff dbd6484 2a4b439` of the older pairs: empty | |
| MC-R4a | Pass | (i) to (iv), both commands: 24 of 24 `SAME-OUT SAME-ERR`, exit 0 | |
| MC-R4b *(v1.2)* | Pass | missing file, wrong width, `--random -1`: one `error:` line, equal, exit 2. `--reference --random 2`: exit 2; after the F-0490 rule both sides leave `error: argument --random: not allowed with argument --reference`. 8 of 8 equal (`f0490-stderr.log`) | F-0490 closed |
| MC-5a to MC-5e, MC-5g to MC-5j, MC-5m | Pass | both commands, same exit codes, stdout `cmp`-equal; identifiers as D-0042 (`….types.0df3d3f8e58a` for E45G4, `….types.885c52b49288` for all, `….types.60c2dbcdee2c` for E45G4,E46G4); 26 of 26 stderr pairs equal under the F-0490 rule | |
| MC-5f *(v1.2)* | Pass | both positions: exit 2, no traceback, empty stdout; after the `<prog>: ` prefix both commands give `error: argument --fresh-types: expected one argument` | F-0490 closed |
| MC-5l | Pass | exit 0; 0 `ssga` modules in the import log | |
| MC-3y *(v1.2, F-0486)* | Pass | `["E45G4"]`, `["A", "B"]`, `"all"`: `ToyBWRInputError` (a `ValueError`: True) `this model was built with fresh_types and has no reference_pattern; the reference loading belongs to the default problem`. Default problem: keys of length 78. Copy of the 240 file without `reference_pattern`: `the data file has no reference_pattern`. Hook passes 3 cases in MC-R1a | |
| MC-3t | Pass | mixed file (see the note below the table): stderr `error: results for BWR-cost come from more than one model version: bwr-toy-2.1.0+data.2516412fdf24 (9 runs), bwr-toy-2.1.0+data.2516412fdf24.types.0df3d3f8e58a (1 runs); analyse them separately, or pass --allow-mixed-models to combine them`, empty stdout, exit 2 | |
| MC-R2e *(v1.2)* | Pass | BWR runner, 1 seed, 3 generations, population 10: 20 runs, exit 0, 1.7 s. Every row and `model_versions` carry `bwr-toy-2.1.0+data.2516412fdf24`, equal to `ToyBWR().version`. `analyze` exit 0, no mixed-identifier error; its `model_versions.json` lists that one identifier for both problems | |
| MC-R2f | **Fail** (not new in 2.1.0) | `make_bwr_regression_baseline.py`: pass (D-0042, MC-R3b). `make_bwr_adversarial_set.py`: exit 2 after the 240-core searches, `error: rebuilt maps do not reproduce the model's k-eff for pattern 0`, no file written. Same failure and same log at `dbd6484`. The committed set was made at `2de313f`, under an earlier model | F-0550 |
| MC-6a | Pass | Appendix J: Table J-1 has the 42 types with descriptors and curve values; scripted compare against all six data files: 462 cells each, 0 mismatches, names equal (`label` is not in the table). Figures J-1 to J-8, one per enrichment, files present. J.5 gives the basis with references, strength words, and "assumed, no published source found" (9 times in the manual) | |
| MC-6b | Pass | main-body examples keep A and B (the new `fresh_types` example is in 8.1, as the chapter's way in); Table 5 `fuel_types` row and Section 5 rows 9 and 10a point to Appendix J | |
| MC-6c | Pass | user guide 2.1 to 2.5: all four Python blocks run and print what the guide shows (`['E45G4', 'E46G4'] ['A', 'B', 'E45G4', 'E46G4'] 108`; `42 1308`; two costs per call and `….types.60c2dbcdee2c`; `40 ['E42G4', 'E43G4', 'E44G4'] ['E42G0', 'E42G2', 'E43G0', 'E43G2']`). Block 2 continues block 1 (step 2 after step 1), so I ran it with block 1's import. Both commands of 2.1 run (table; identifier). The 2.4 identifier and all four 2.5 messages match the guide; 78-wide keys on `["A", "B"]` give the shape message. The guide covers `fresh_types`, `--fresh-types`, the inventory rule with "`["A", "B"]` … is not the default problem", the null rule with a safe filter, the new messages and the `.types.` part | |
| MC-6d | Pass with a gap | `make_listings.py --check`: 8 files, 0 differ, no module at HEAD differs from `517b1d2`. My own compare of the 7 appendices: every listed line equals the file at the head, whole-file SHA-256 equal. No cross-reference to any B-13 item | F-0551 |
| MC-6e | Pass with a gap | manual H.8 "What Changed in 2.1.0" names the additions, states the default problem is the same as 2.0.0 bit for bit on the same machine, and that the `+data.` part changes. No separate release notes or changelog for 2.1.0 in the docs commit | F-0552 |
| MC-6f | Pass | no GA term in any added line of the manual, user guide or glossary. One hit in the programmer's manual is an existing sentence (region crossover) whose only change is a listing line number. No "we"/"our" in the manual's added lines; "the developers" is used | |

Note on MC-3t: I set the `model_version` of one algorithm's BWR-cost rows (EpsLex) to the `.types.` identifier of `["E45G4"]`. That gave 9 runs with the default identifier and 1 with the `.types.` identifier (one seed, so one EpsLex run); the analysis counts runs per identifier.

Regression scope at `2a4b439`: items 1 to 4 pass. Item 2 (callers) passes except the adversarial-set generator, which fails at 2.0.0 too (F-0550).

## Findings (D-0043)

- **F-0490** confirmed and closed (MC-R4b, MC-5f under the v1.3 / v7.22 wording).
- **F-0486**: the call behaves as SPEC-COMP-MC01-FUELLIB v1.3 3.3 says (MC-3y). The Writer, its finder, closed it.
- **F-0550** (new; defect, minor): `make_bwr_adversarial_set.py` stops on its self-check at 2.0.0 and 2.1.0 (MC-R2f).
- **F-0551** (new; docs-gap, polish): no B-13 cross-references in the programmer's manual (MC-6d).
- **F-0552** (new; docs-gap, minor): no 2.1.0 release notes or changelog in the docs commit (MC-6e).

## Not run, and risks (D-0043)

- I did not rerun the rows that the code change of commit E cannot reach and that the assignment did not list (for example MC-1, MC-4, MC-R3b, MC-R3d, MC-R2c, MC-R2d). Their D-0042 results stand; both full suites, which hold their hooks, pass at the head.
- MC-6c: I ran the examples of the new sections 2.1 to 2.5. I did not run every example of the edited sections 6, 7 and 8; their messages and commands are those of MC-5 and MC-3y, which pass.
- MC-6e is judged on committed docs only. If release notes for 2.1.0 exist outside the docs commit, MC-6e should be rerun on them.
- MC-R2f: until F-0550 is settled, the committed adversarial set cannot be regenerated; the set itself and the tests that read it pass (MC-R1a).

# Results D-0046 (4e): confirmations at `a440f31` (v1.2)

## Summary

I ran the three rows that need no new code, at `a440f31` (the F-0550 fix, T-MC01-3h). All three pass. I closed F-0550 and F-0551, recorded MC-6e in F-0552 (still deferred to S8), and raised F-0630 (polish) on one missing clause in the release notes. The rows for the depletion window are in TEST-PLAN-MC01 v1.3, sections 10 and 11; they wait for commit G.

## Build, references and environment

- Build: `a440f31ad1cc17c7e91b07697e7bf3c565d70d77` (branch `claude/project-thread-gibxdl`), as a detached worktree `/tmp/mc01-4e`. The main checkout was not changed.
- One BLAS thread (`OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1`), no `BWR_*` variable; same machine as D-0042 and D-0043.
- Docs: the workspace programmer's manual (`docs/bwr-toy/programmers-manual/`, with uncommitted workspace edits) and the workspace release notes `release/release-notes-2.1.0.md` (version 3, draft).
- Logs: `tests/results-MC01/D-0046/`.

## Results at `a440f31`

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| MC-R2f (v1.3) adversarial-set generator | Pass | `python tests/make_bwr_adversarial_set.py --out /tmp/mc01-4e-r2f --commit a440f31`: all three cores built, the self-check no longer stops the run, "three searches, all cores: 6.05 min (within budget)", 46 arrays written, exit 0, 423 s; worktree clean afterwards (`R2f-adversarial.log`). `tests/mc01/compare_adversarial.py`: on every core `patterns`, `label`, `kind` (0 to 329), `random_keys`, hot ARO `v0_dr` (0 to 329) and the hot ARO search keys and sample DRs are bit-identical to the committed set; the 40 loadings at 330 to 369 and the v0 hot rodded and cold DR columns differ, as expected (`R2f-compare.log`). The regression-baseline generator half of the row was run in D-0042 (MC-R3b) and is not reached by `a440f31` (one file under `tests/` changed) | F-0550 closed |
| MC-6d (v1.3) programmer's manual | Pass | `make_listings.py --check`: 8 files, 0 differ, 0 modules at HEAD differ from `517b1d2`; `git diff --stat 517b1d2 a440f31 -- toybwr ssga` empty; `tests/mc01/listings_compare.py`: 7 listings (Appendices A to G), every line, stated range and SHA-256 equal; the main text refers to the appendices 207 times and to manual sections, and names no B-13.x id, as the D-0044 ruling expects (`6d-listings.log`) | F-0551 closed |
| MC-6e release notes | Pass, with a polish gap | workspace `release/release-notes-2.1.0.md`: present; names the additions; says the default problem is the same as 2.0.0 bit for bit on the same machine; lists the three new default identifiers, which equal `ToyBWR(...).version` at `a440f31`. It says the data part of the identifier changes only by implication ("Only the identifier differs"; "the data hash names the library"). No 2.1.0 changelog in `release/` (S8 step) (`6e-release-notes.log`) | F-0552 note (stays deferred); F-0630 new |

Prepared for MC-7b (not a test result): `window_rule.py dump` of `a440f31` (default problem, `["A", "B"]`, `["A"]`, `["B"]` on all three cores), 369 arrays, kept at `/tmp/mc01-4e-ref-a440f31.npz` with its SHA-256 in `7b-reference-dump-a440f31.log`. It is outside the workspace because of its size (73 MB); the same command remakes it in about a minute.

## Findings (D-0046)

- **F-0550** confirmed and closed (MC-R2f, v1.3 wording).
- **F-0551** confirmed and closed under the D-0044 ruling (MC-6d).
- **F-0552** MC-6e result recorded; status stays `deferred` (S8).
- **F-0630** (new; docs-gap, polish, to the Writer): the release notes do not say in words that the `+data.` part of the identifier changes.

## Not run, and risks (D-0046)

- I ran nothing against the window rule: commit G does not exist yet. The new rows MC-7a to MC-7h and the rerun list (plan v1.3, sections 10 and 11) wait for it. The MC-7 scripts in `tests/mc01/window_rule.py` are untested against the new code; their `rule` and `share` subcommands may need small fixes when it exists.
- MC-7f: v1.4 T-24 names "CALC-019's seven cases", but the T-MC01-3g table I was given has nine rows (three defaults, three one- or two-type choices, three `"all"`). The script covers all nine; at the run I take the list from CALC-019 itself.
- MC-6e is judged on the workspace draft (version 3). If the Writer changes the notes for decision #26 (v1.4 9.1 lists the release notes as a doc place), MC-6e is rerun with MC-6 on the docs commit (plan v1.3 section 11).


# Results D-0046 (4f): plan v1.3 at the docs-commit head `72096bf`

## Summary

I ran every new row of TEST-PLAN-MC01 v1.3 (section 10, MC-7a to MC-7h, and the new by-hand row MC-7i for F-0636) and every row section 11 marks for rerun, at the docs commit `72096bf`. Both full suites pass: 499 passed, 9 skipped (model side) and 275 passed, 1 skipped (GA side). The default problem is still bit-identical to 2.0.0 (765 arrays, MC-2f; 218 baseline arrays, MC-R3c; command-line text, MC-R4). The N = 7 problems are bit-identical to `a440f31` (369 of 369 arrays, MC-7b; the two dump files even have the same SHA-256). The window rule, the output lengths, the cap, E-L15 at N = 11, the F-0564 messages and the command line all behave as SPEC-COMP-MC01-FUELLIB v1.4 says. The share at the cap equals the T-MC01-3i figures on all nine cases. The user guide prints the right test counts. The programmer's manual does not: it says 471 passed and 9 skipped (F-0660, minor, to the Writer). Before the run I brought plan v1.3 into line with v1.4 (its "Final changes" table).

## Build, references and environment

- **Build**: `72096bffa80eb4b5146aa8e741108ca2abd69c63` (docs commit T-MC01-3j; code as commit G `c3b975a`), as a detached worktree `/tmp/mc01-4f`. The main checkout was not changed. I made no commits.
- **References**: `a440f31` as the worktree `/tmp/mc01-4e` and its dump `/tmp/mc01-4e-ref-a440f31.npz` (SHA-256 `f321c0b9…a746f`, the value recorded in D-0046 4e). 2.0.0 stays `dbd6484`: the export `/tmp/mc01-x200` and its MC-2f dump `/tmp/mc01-d200.npz` from D-0042 (unchanged).
- **Environment** (`D-0046f/00-env.log`): Python 3.13.18, numpy 2.5.3, scipy 1.18.1, pytest 9.1.1, Linux x86_64, 4 CPUs shared with other agents' jobs. One BLAS thread; no `BWR_*` variable.
- **Scripts** (`tests/mc01/`): `window_rule.py` (fixed at this run: the share extrapolated now reads the data key `cycle.k_target`, and the line prints min / median / max), new `window_extra.py` (MC-7a, MC-7e, MC-7g clauses `rule` does not cover), and the earlier `cli_checks.sh`, `f0490_stderr.py`, `dump_default.py`, `compare_default.py`, `compare_baselines.py`, `compare_adversarial.py`, `listings_compare.py`.
- **Logs**: `tests/results-MC01/D-0046f/`.

## Results at `72096bf`

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| MC-R1a model-side suite | Pass | `python -m pytest -v -rs toybwr/tests`: **499 passed, 9 skipped**, 72 s, exit 0. The 9 skips are the version-gated and GA-glue skips of D-0042. New hooks pass: T-12a (3), T-12b (3), T-19 (4), T-20 (3), T-22 (3), T-23 (1), T-25 (4), T-26 rows in `test_t13_e_l18` and `test_t26_defined_type_named_all` (`R1a-toybwr-tests.log`, `hooks.log`) | |
| MC-R1b GA-side suite | Pass | `python -m pytest -v -rs tests`: **275 passed, 1 skipped** (the known `test_bwr_toy_adapter.py` skip), 222 s, exit 0 (`R1b-tests.log`) | |
| MC-R1c frozen files | Pass | `git diff --stat dbd6484 72096bf -- tests/test_bwr_toy.py tests/test_reference_ga.py tests/test_ssga.py tests/test_cpga.py`: empty (`R1d-git-diffs.log`) | |
| MC-R1d test changes | Pass | since `a440f31` only `toybwr/tests/test_fuel_library.py` changed (+160, −9), the file FUELLIB v1.4 section 7 names (`R1d-git-diffs.log`) | |
| MC-R1e pinned tests | Pass | model side 88 passed, 7 skipped (version gates; `test_final_baseline_metadata.py` running-version test skips at 2.1.0); GA side 147 passed, 1 skipped (`R1e.log`) | |
| MC-R1f model suite without `ssga` | Pass | `git archive 72096bf toybwr` into `/tmp/mc01-4f-nossga` (no `ssga/`): 499 passed, 9 skipped, the same as MC-R1a (`R1f-nossga.log`) | |
| MC-R1g suite time | Pass, narrow | 72 s + 222 s = 294 s, within 5 minutes. The two suites ran at the same time as my other jobs and other agents' test runs on 4 shared CPUs, so this is an upper figure, not a one-core figure | |
| MC-R2e short BWR runner | Pass | `run_bwr_benchmark.py run --seeds 1 --gens 3 --pop 10 --problems BWR-cost BWR-margin` exit 0 (7 s); `analyze` exit 0, no mixed-identifier error; every row's `model_version` and the file's `model_versions` are `bwr-toy-2.1.0+data.2516412fdf24` = `ToyBWR().version`; worktree clean afterwards (`R2e-bwr.log`) | |
| MC-R2f generator scripts | Pass | `make_bwr_adversarial_set.py --out /tmp/mc01-4f-r2f --commit 72096bf`: all three cores built, self-check passed, "three searches, all cores: 7.28 min (within budget)", 46 arrays written, exit 0, 505 s (`R2f-adversarial.log`). `compare_adversarial.py`: on every core `patterns`, `label`, `kind` (0 to 329), `random_keys`, hot ARO `v0_dr` (0 to 329) and the hot ARO search keys and sample DRs equal the committed set; indexes 330 to 369 and the v0 hot rodded and cold DR columns differ, as expected (`R2f-compare.log`). `make_bwr_regression_baseline.py --out /tmp/mc01-4f-r3b --commit 8557ff9… --decision <stored>`: exit 0, 218 arrays byte-identical to the committed `_2.1.0`, only `date_utc` differs (also MC-R3b) (`R3b-R2f-baseline.log`). Worktree clean after both | |
| MC-R2h `ssga` code unchanged | Pass | `git diff --stat dbd6484 72096bf -- 'ssga/*.py' benchmarks`: empty (`R1d-git-diffs.log`) | |
| MC-2f default evaluation vs 2.0.0 | Pass | `dump_default.py` on the build against the D-0042 X200 dump: 765 arrays compared, every key bit-identical; only the identifier differs (`2.0.0+data.4b40e548443b` → `2.1.0+data.2516412fdf24`, and so on per core) (`2f-compare-default.log`) | |
| MC-R3c (with MC-R3e) `_2.1.0` against `_2.0.0` | Pass | `compare_baselines.py`: 218 / 218 arrays byte-identical; metadata differs only in `commit`, `data_files`, `date_utc`, `decision`, `identifier`, `model_version` (`R3c-compare.log`). Data files and baselines unchanged since `a440f31`. Both lock tests pass in the suites: `toybwr/tests/test_regression.py` (every case) and `tests/test_bwr_toy_regression.py` | |
| MC-R4a, MC-R4b CLI text vs 2.0.0 | Pass | both command lines, X200 against the build: stdout byte-identical in all 13 cases × 2 commands; stderr equal apart from the identifier; exit codes equal. `--reference --random 2` differs only in argparse's usage lines, and is equal under `f0490_stderr.py --id` (`cli-summary.log`, `f0490-stderr.log`) | |
| MC-R4c CLI against the baseline | Pass | `test_random_table_equals_version_baseline`, `test_module_entry_point`, `test_cli_baseline_follows_running_version` pass in MC-R1a | |
| MC-5a to MC-5j, MC-5m | Pass | 26 cases on both command lines: stdout, stderr and exit code the same on both (5f equal under the F-0490 rule); messages as in D-0042; `--fresh-types ALL --version` now gives the F-0564 hint line (`cli-summary.log`) | |
| MC-5k table equals Python | Pass | MC-5a's table (`L_EFPD` 656.7 and 474.5, shortfall, `n_fresh`, cost) equals `ToyBWR(fresh_types=["E45G4"])` on `default_rng(0)` keys, `n_steps` 11 (`5k-python.log`) | |
| MC-5l no `ssga` import | Pass | `python -X importtime -m toybwr --fresh-types all --random 1 --seed 0`: exit 0, 0 `ssga` modules (`cli-summary.log`) | |
| MC-3l, MC-3m shapes | Pass | covered by MC-7c: state arrays have N + 1 states under every choice | |
| MC-7a who gets which N | Pass | `window_rule.py rule`: `m.n_steps` 7 for the default problem, `["A","B"]`, `["A"]`, `["B"]`; 11 for `["E45G4"]`, `["A","E45G4"]`, `["B","E42G0"]`, `["E45G4","E46G4"]`, `"all"`, on all three cores (`7acde-rule.log`). `window_extra.py`: `LIBRARY_N_STEPS == 11`; `m.data["cycle"]["n_steps"] == 7` in every row; the copied 240 file with `"library": false` on E45G4 gives 7 (`7aeg-extra.log`). T-19 passes | |
| MC-7b N = 7 identity with `a440f31` | Pass | `window_rule.py dump` on the build, then `compare` with the `a440f31` dump: 369 / 369 arrays bit-identical, including `n_steps` and the identifier; the two `.npz` files have the same SHA-256 (`7b-dump-72096bf.log`, `7b-compare.log`). T-20 and both lock tests pass | |
| MC-7c output lengths | Pass | 5 loadings per row: `keff`, `keff_rod`, `rod_x` (5, 12) and `rpf_states`, `E_states` (5, 12, n_pos) on library choices; (5, 8) and (5, 8, n_pos) on the N = 7 problems; all cores. T-22 passes | |
| MC-7d the cap | Pass | every `L_efpd` at most 880.43 (N = 7) or 1271.74 (N = 11); under `"all"` all 50 loadings at 1271.74 on every core. T-23 passes | |
| MC-7e E-L15 at N = 11 | Pass | `"all"` builds on all cores; lowest hot k-inf at `cand_E0 + 3·N·dE`: 0.1229, 0.1207, 0.1234 (240, 560, 764), > 0.1, as CALC-019's 0.12; with `LIBRARY_N_STEPS` = 13, `"all"` on 240 raises `ToyBWRInputError` with the E-L15 message (`7aeg-extra.log`). T-25 passes | |
| MC-7f share at the cap (slow) | Pass | `window_rule.py share`, 300 loadings per case, seed 20261208, 104 s: all nine cases equal the T-MC01-3i table (CALC-019 cell 14) in share at the cap, share extrapolated and `L_efpd` min / median / max (IQR), e.g. 240 E45G4+E46G4 0.0 % / 0.7 %, 704 / 891 / 1085 (101); 764 E45G4+E46G4 0.3 % / 11.0 %, 903 / 1027 / 1272 (48); every `"all"` 100 % at 1272 (0); 764 default 15.0 % / 63.7 %, 578 / 715 / 880 (129) (`7f-share.log`) | |
| MC-7g F-0564 messages | Pass | Python: `"ALL"`, `"All"`, `["ALL"]`, `["all"]`, `["E45G4", "ALL"]` (the unknown-name message with all 42 names) give the v1.4 3.3 text exactly; a copied file defining `All` accepts `["All"]` (`7aeg-extra.log`). Command line: `--fresh-types ALL --random 1` and `--fresh-types " All " --random 1` print one `error:` line with the `["ALL"]` (`["All"]`) message, nothing on stdout, exit 2, byte-identical on both command lines (`7g-7h-F0636-cli.log`). T-26 passes | |
| MC-7h command line under a choice | Pass | both command lines: exit 0; table, `model:` line unchanged in form; no line about the window or the cap; under `all` the `L_EFPD` column shows `1271.7` on every core (one decimal); with no option and with `A,B`, stdout and stderr byte-identical to `a440f31`; the two command lines give the same stdout and stderr in every case (`7g-7h-F0636-cli.log`) | |
| MC-7i F-0636, GA-side half of T-26 (by hand) | Pass | `python -m ssga.bwr_toy --fresh-types ALL --random 1` from the build root: `error: ToyBWRInputError: ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types[0] 'ALL' is not a fuel type of this data file; did you mean 'all'?`, one line, empty stdout, exit 2; byte-identical to `python -m toybwr` (`7g-7h-F0636-cli.log`). The row stays by hand: there is still no GA-side test in `tests/` | F-0636 (Engineer's; result recorded) |
| MC-6a library chapter | Pass | the doc places of v1.4 9.1 are present: Appendix J states the 0 to 40 GWd/t accuracy range and the exposures reached, and that a library choice depletes 11 steps; H.8 has the window entry (11 steps, cap 1271.74 against 880.43 EFPD, 12 states). Table J-1's values were compared in D-0043; the data files have not changed since (`6-docs-places.log`) | |
| MC-6b main body | Pass | manual 4.7 and 8.x: the window, the cap formula, E-L15 at the effective window with margin 0.12; examples still use A and B (`6-docs-places.log`) | |
| MC-6c user guide | Pass | test counts (line 844): 275 passed, 1 skipped and 499 passed, 9 skipped, equal to my runs; Table 7 `m.n_steps` row; 2.2 window table with `n_steps + 1` states; `--reference` example row equals the build's output; the 2.4 identifier `…types.60c2dbcdee2c` equals `ToyBWR(fresh_types=["E45G4","E46G4"]).version`; the F-0564 hint appears 5 times. I spot-checked these examples; I did not rerun every example of the guide (`6-docs-places.log`) | |
| MC-6d programmer's manual | Fail (minor, one sentence) | listings: `make_listings.py --check` 8 files, 0 differ, 0 modules differ from `c3b975a`; `listings_compare.py` 7 appendices, every line and SHA-256 equal; `check_citations.py` 356 citations, 0 failures; no B-13.x id in user docs; the constructor section names `LIBRARY_N_STEPS` and the cap follows the window (`6d-listings.log`). **But line 500 says the model suite gives "471 passed and 9 skipped" in "about 45 seconds"; my run gives 499 passed, 9 skipped** | F-0660 |
| MC-6e release notes | Not rerun | the release notes are not in the docs commit (S8 step) and were not among my inputs; D-0046 (4e) result and F-0552, F-0630 stand | |
| MC-6f voice and GA terms | Pass | the docs lines changed since `2a4b439` add no GA term; the one match (programmer's manual, "region crossover … genome") is earlier text with re-cited line numbers, in the GA-glue part; no "we"/"our"/"I" in added lines (`6-docs-places.log`) | |

## Findings (D-0046 4f)

- **F-0660** (new; defect, documentation, minor, to the Writer): the programmer's manual (line 500) gives the model suite as 471 passed and 9 skipped, about 45 s; the run gives 499 passed, 9 skipped. Plan row MC-6d (section 11: counts in the docs). Command: `grep -n "471 passed" docs/bwr-toy/programmers-manual/bwr-toy-programmers-manual.md` and `python -m pytest -q toybwr/tests | tail -1`.
- **F-0636** (Engineer's): GA-side half of T-26 checked by hand as MC-7i, pass. I did not change its status: it is not my finding, and its open point (no GA-side test in `tests/`) remains.
- F-0661 to F-0664: not used.

## Not run, and risks (D-0046 4f)

- **MC-7f** is judged against the T-MC01-3i build note's table, which states it equals CALC-019 cell 14. I was not given CALC-019 itself.
- **MC-R1g** was measured with other jobs running on the shared machine; 294 s is close to the 5-minute bar. A quiet one-core run was not possible in the time.
- **MC-6c** was spot-checked, not a full rerun of every guide example. **MC-6e** was not rerun (release notes not committed).
- The test hook of T-26 for the GA command line (F-0636) is still missing; MC-7i is the only check of it.

# Results D-0048 (4g): confirmations at the 8c head `8ff8855` (v1.4)

## Summary

I confirmed and closed F-0660, F-0630 and F-0552 on the committed docs at `8ff8855` (branch `claude/project-thread-gibxdl`, not pushed). Every check passes. Only `docs/` changed since `72096bf`, so I did not rerun the suites, as the dispatch says. I raised no new finding.

## Build, references and environment

- Repository head `8ff88558c2d085109f6bda92d341fe6101df2bc3`, read in a detached worktree; commits since `72096bf`: `cf839e9` (3k), `66ecb11` (8a), `8ff8855` (8c).
- Counts reference: plan v1.3 section 11 (MC-R1a 499 passed, 9 skipped; MC-R1b 275 passed, 1 skipped) and my log `tests/results-MC01/D-0046f/R1a-toybwr-tests.log` (499 passed, 9 skipped in 71.40 s).

## Results at `8ff8855`

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| 1. MC-6 count rows (F-0660) | Pass | Programmer's manual line 500: 499 passed and 9 skipped, "about a minute and a quarter in one measured run" (matches 71.40 s); same sentence in the PDF. User guide line 846: 276 tests (275/1) and 508 tests (499/9); line 1029: 9 skips. The manual prints no count. No `471`, `474` or "45 seconds" left in the `.md` docs. | F-0660 closed |
| 2. MC-6e release notes (F-0630, F-0552), B-13.10 item 5 | Pass | `docs/bwr-toy/release-notes-2.1.0.md` and `docs/bwr-toy/CHANGELOG.md` committed, no frontmatter, no `PENDING`. Additions named (library, `fresh_types`, `--fresh-types`, descriptors, `.types.` part). Default bit-identical: notes line 10, changelog line 23. Both identifier parts change: notes line 10, changelog line 19. Changelog `## 2.1.0` entry with Added, Changed, Not changed, Known limitations. | F-0630 closed; F-0552 closed |
| 2a. 2.0.0 notes and pointers (added in D-0048) | Pass | `docs/bwr-toy/release-notes-2.0.0.md` is tracked. Changelog lines 7, 43, 47 and notes line 64 name `release-notes-2.1.0.md` / `release-notes-2.0.0.md` beside them; notes lines 17 and 18 name the manual and user guide under `docs/bwr-toy/`. All are tracked files; neither file holds `release/`. The 2.0.0 notes have the "Known limitations" heading that notes line 64 cites (line 126). | none |
| 3. Scope of change | Pass | `git diff 72096bf..HEAD --stat`: 10 files, 384 insertions, 12 deletions, all under `docs/`. | none |

F-0677 (finder: Release Manager) is not mine to confirm. Its Confirmation, D-0048 (T-MC01-8c), closes it: the fixed text is committed at `8ff8855` and every file pointer in the changelog and the 2.1.0 notes names a tracked file. My row 2a agrees with it. That Confirmation also names a new finding, F-0692 (presentation `CHANGES.md`), which I did not have and did not check.

## Findings (D-0048 4g)

- Closed: F-0660, F-0630, F-0552.
- New: none (F-0686 and F-0687 unused).

## Not run, and risks (D-0048 4g)

- I did not rerun the model-side or GA-side suites (docs-only change, by the dispatch). The GA-side count 275/1 is checked against plan v1.3, not a fresh run.
- I did not rebuild the PDFs; I checked the programmer's manual PDF text for the changed sentence only.
