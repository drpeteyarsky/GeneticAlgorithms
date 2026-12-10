---
id: REV-M3-prototypes
type: review
author_role: qa-reviewer
milestone: M3
version: 4
status: in-review
owner: team
inputs: [PLAN-MS-001 v3, CALC-M3.2b-WINDOW11, BN-M3.2b, CALC-M3.1-ND-GENE v2, CALC-M3.2-FUEL-SELECTION v2, CALC-M3.3-resume-identity v2, F-0018, F-0031, F-0032, F-0033, REV-M3-prototypes v1, worktrees m3.2b a3bea73 / m3.1 4ecda21 / m3.3 99e8e1e / toybwr-2.1.0-119ea0c / toybwr-2.1.0 2a4b439, D-0006: CALC-EXTRAP-EXPOSURE v1, CALC-EXTRAP-220-BUILD v2, CALC-M3.5-LOADING-GENE v1, CALC-M3.5b-LOADING-GENE-DRAW v1, CALC-M3.2b-WINDOW11 v3, BN-M3.4, BN-M3.4b, BN-M3.5, BN-M3.5b, BN-M3.2b v3, F-0061, worktrees m3.4 3cfbf1c / m3.4b 436fc20 with toybwr of 433a6d5 / proto/m3.5 a8863f9 and eedf5f4]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, release-manager]
---
# QA review REV-M3-prototypes of the M3 prototypes (M3.1, M3.2, M3.2b, M3.3, M3.4, M3.4b, M3.5, M3.5b)
Verdict: **pass** (version 4; versions 2 and 3: pass with fixes)

## Reruns of M3.4, M3.4b, M3.5 and M3.5b, and F-0061, 2026-12-09 (dispatch D-0006)
**Every rerun matches. F-0061 is closed. Nothing here holds up the M3 go-ahead.** I ran everything outside the repo working tree, with at most 2 processes and `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS` and `NUMEXPR_NUM_THREADS` set to 1 before numpy loaded. Outputs went to my folder `/home/user/gatool-proto/qa-d0006/out/`. I ran M3.4 and M3.4b from the existing worktrees `m3.4` (3cfbf1c) and `m3.4b` (436fc20 with the `toybwr/` of 433a6d5), as their notebooks' Section 9 says, with `python3 -I -B`. `git status` of both worktrees and of `m3.5` was the same before and after, and no new `__pycache__` folder appeared. For M3.5 and M3.5b I made my own detached worktrees, at `a8863f9` (M3.5's outputs) and `eedf5f4` (M3.5b's outputs), and removed them afterwards; my outputs and the small comparison script `tools/leafdiff.py` stay in `/home/user/gatool-proto/qa-d0006/`. "Leaf diff" below means a comparison of every JSON leaf of two files.

| Rerun (dispatch item) | Command (notebook) | Result |
|---|---|---|
| M3.4, `specpga` seed 0 (BN-M3.4, "One preset seed alone") | `count_extrap.py ... specpga 240 0` from `m3.4` | **Matches.** `count_seed0.json` equals both the first run's and the clean rerun's in every field except `wall_s`: 32,250 evaluations, 14,261 past the window, 1,052 at the cap, 126 of them in the last cycle, 0 disagreeing, reported design at the cap in cycle 3. These are the R1 row's numbers. `cmp.py` against `results/specpga/run_seed0.json`: 22 fields compared, none differ; F_ref 800.1082492489759. |
| M3.5 (c), `cpga` seed 0 on the gd2o3 copy (Cell 6) | `gatool run --preset cpga --seeds 0 --set run.data=proto/data/bwr_toy_data_240_gd.json`, then `compare_stored.py --reeval --head` | **Matches.** 74 of 74 paired fields are identical; 40 re-evaluated keys are identical; against the unmodified gatool, 23 values differ, all 23 expected by design; `RESULT: identical in every compared field`. The run file differs from the committed `proto_out35/identity/cpga_gd/run_seed0.json` only in `config.run.out`, `git_commit` and `time_s`. |
| M3.5 (a), one case (Cell 3) | `m35_short_runs`' own `user_cfg` and `check`, one process: S1 `cp`, and default `cp` | **Matches.** Both pass all 7 checks; the lines equal `short_matrix.txt`'s (S1: 11 steps; default: 7 steps; bounds [[1.700787, 2.314961], [0.0, 0.607922]]). Each run file differs from the committed one only in `config.run.out`, `git_commit` and `time_s`. |
| M3.4b (2), row-level check, `cpga` seed 0 (Cell R2) | `record_rows_210.py` on `m3.4` into my folder, then `replay_rows_220.py` on `m3.4b`, once on my recording and once on the Engineer's | **Matches.** My 2.1.0 recording is byte-identical to the Engineer's (`rows_seed0.npz`, `rows_seed0.json`). Both replays equal `runs/replay_cpga_seed0.json` in every field except the recording path: 547 calls, 32,110 rows, all below the old cap, 0 rows with any key different, 0 disagreements between `L_extrapolated` and the 2.1.0 k-eff test, 250 extrapolated. |
| M3.4b (3), `specpga` seed 8 (Section 9 step 6) | `count_extrap_220.py ... specpga 240 8` from `m3.4b` | **Matches.** `count220_seed8.json` equals the Engineer's except `wall_s` (12,361 extrapolated, 840 at or past the old cap, 107 of them in the last cycle, 0 disagreeing). `run_seed8.json`: the leaf diff shows only `config.run.out` and `time_s`. |
| M3.4b Cell R4b, S§9.1's rule | `s91b.py` (and `s91.py`) on `m3.4b-work/runs/specpga_240` | **Matches.** Both outputs are byte-identical to the committed `s91b_out.txt` and `s91_out.txt`. I also recomputed part 2 with my own few lines straight from the 20 run files: generations 10, 25, 50, 75 at +0.10, −0.23, −0.37, −1.43 SE, all within 2 SE. Part 1 (all five \|t\| < 2.1) is Cell R4's, reproduced by `s91.py`. The rule applied is technical v6 Section 8 step 4, as stated. |
| M3.5b, even-draw `cp` seed 0 (Section 9) | the notebook's command in my `eedf5f4` worktree | **Matches.** Reported design F_ref 799.4245, EFPD 479.6, cost 25.10, PBPR 0.9963, SDM +0.04677, 21 fresh (A 10, B 11). The leaf diff against `proto_out35b/genecmp/cp_even/run_seed0.json` shows only the run fields (`out`, `seeds`, `workers`), `git_commit`, `time_s` and the extra W4 of a one-seed run. The history and hall of fame are equal. |

**Notebook sections and decision links.** Each of the four notebooks has the nine sections the earlier notebooks share (1 Header to 9 How to reproduce). Their inputs tables give units and sources, and their assumptions state the limits that matter (pre-release build or toybwr 2.1.0, provisional loadings, one core, 10 seeds).
- `extrapolation_220_build.md` v2 (M3.4b) names decision #16 and F-0062 (the rewritten freeze check: at-cap count and row-level check) under "supports". Its Conclusions 3 and 6 state the result for each.
- `loading_gene_draw.md` v1 (M3.5b) names, under "supports", question 2 of check-in 1 part 2 (the question decision #17 answers), F-0064 option 4 and F-0050. Its Conclusion 2 states option A. The decision side points back: plan v7's M3.5b row ("proceed with option A ... decision #17") and technical v6 R13 [D17] both cite this notebook. The notebook predates the decision, so it does not name #17 itself. A dated header line would make the link visible from the notebook, but nothing is missing, so I raise no finding.
- `extrapolation_exposure.md` (M3.4) and `loading_gene.md` (M3.5) are linked to F-0053 and M3.4, and to F-0050, F-0054 and M3.5, in the same way.

**F-0061: closed.** `fuel_selection_window11.md` v3 states the single-run scatter from all eleven quiet runs (about 0.9 to 2.0) in Sections 4, 7, 8 and 9 and in the change note. It keeps the headline as the median over several runs (about 1.2), and gives my six runs' medians (1.13 to 1.27) and AB against the default problem (0.74 to 1.02) as I measured them. BN-M3.2b v3 says the same in its outcome line and its limitations table. "1.1 to 1.4" now appears only in the v2 change note, as a history of what changed. No code, output, cap, window or decision changed, as the Resolution says. The verdict for M3.2b becomes **pass**.

**Verdict for M3.4, M3.4b, M3.5 and M3.5b: pass.** Every result I reran reproduces, and I found no new problem in them. The figures I did not rerun were not part of the dispatch: the other 48 M3.4 jobs, the rest of M3.4b's 24 jobs, M3.5 (b) and M3.5b's other runs. They rest on the clean reruns the notebooks record. The overall verdict of this review becomes **pass**: F-0061 was its last open fix.

## Confirmation, 2026-12-09 (dispatch D-0004): F-0044 and F-0045
I reran the corrected Cell 2 of `fuel_selection_window11.md` (`proto/m32b_window.py` at `271a380`, byte-identical to the notebook) six times in `/home/user/gatool-proto/m3.2b`, with no other agent computing (outputs in `_runs/D-0004-qa-groupb/out/`). The window part and `0 failed checks` are identical in all six runs, and the engineer's spread table reproduces from the committed run files. The rounds are interleaved and the ratios against AB are printed, so no ratio hangs on one first-timed baseline any more. The headline "about 1.2 times" reproduces (medians over my runs 1.13 to 1.27). **F-0044 is closed.** The stated single-run range "1.1 to 1.4" does not reproduce: my single runs give 0.93 to 2.00, outside it in 11 of 24 values. I raise this as **F-0061** (calc-notebook, minor, engineer): restate the scatter; no number or decision changes. I checked the three text fixes of F-0045: F-0018's dated correction line is present and the original sentence is unchanged; Section 8 names the 16 non-SPE designs; `m32b_step_search.sh` names Cell 4 and equals the notebook's Cell 4. **F-0045 is closed.** The verdict stays **pass with fixes**, the fix being F-0061; M3.2b's plan criteria remain met.

Version 2 (dispatch D-0002) adds the confirmation of M3.2b and of the fixes for F-0031, F-0032 and F-0033. The version 1 text (dispatch D-0001) is kept under each heading, marked "Version 1".

## Summary (first person)
### Version 2: M3.2b and the three fixes
I reran `build/calcs/fuel_selection_window11.md` (CALC-M3.2b-WINDOW11) in full from its own text, in a clone of `proto/m3.2b` at `a3bea73`. I ran both chunks of the driver, then Cell 8 from the notebook text. Every result reproduces. Only wall times, the timing columns and `git_commit` differ. The one exception is the evaluation-time ratio of Cell 2 (F-0044, minor).

| M3.2b headline (plan v3 criterion) | Notebook | My rerun |
|---|---|---|
| `m.n_steps` 7 for default and `["A", "B"]` (cap 880.4348 EFPD), 11 for S1 and S2 (cap 1271.7391 EFPD); `n_steps + 1` states | Cell 2, 12 checks pass | **reproduced**: same table, `0 failed checks` |
| Computed cap equals toybwr's own cap | Cell 3 | **reproduced**, `cap_check.txt` byte for byte |
| Generation-0 cap shares, S1 and S2: 0 of 1200 at the cap or beyond the window; default rows as at 2a4b439 | Cell 6 | **reproduced**: every count, mean and max equal; only the `eval s` column differs |
| 12 short S1 combinations pass every check, including 12 depletion states | Cells 7 and 8 | **reproduced**: `passed 12 of 12`; Cell 8 output byte-identical, `0 failed checks` |
| Full-length reported designs, S1 and S2: 0 of 24 at the cap or beyond the window | Cells 7 and 9 | **reproduced**: every F_ref, EFPD and fresh count equal; `cap_share_reported.txt` and `compare_7_11.txt` byte for byte |
| Five presets, seed 0, bit-identical on 2.0.0 and 119ea0c apart from the identifier fields | Cell 10 | **reproduced**: `RESULT: every preset bit-identical across versions apart from the expected fields`; only the run wall-time lines differ |
| No fixed step or state count in `gatool/` or the ssga modules it calls | Cell 4 | **reproduced**: `step_search.txt` byte for byte; I agree with the review of the hits |
| Cost: about 1.25 times in toybwr per evaluation under S1 | Cell 2 | **not reproduced as worded**: my driver run gave 0.62 to 0.91, because the default baseline (timed first) was an outlier; three standalone runs gave 1.07 to 1.34 for S1 and S2 (F-0044) |

F-0031, F-0032 and F-0033 are **closed**. I reran the cells they touch, and the text now says what the output shows (details under Notebook audit).

New findings: F-0044 (calc-notebook, minor: the cost ratio hangs on one first-timed baseline) and F-0045 (calc-notebook, polish: three wordings, one of them in F-0018's Resolution). Neither changes a cap share, a count or the proceed decision. M3.2b's criteria in PLAN-MS-001 v3 are met.

### Version 1
I reran each of the three M3 calculation notebooks from its own text and compared my results with the stated ones. Every headline result reproduces:

| Notebook | Decision supported | Headline result | Reproduced? |
|---|---|---|---|
| `nd_gene_identity.md` (CALC-M3.1-ND-GENE) | M3.1: proceed | `cpga` and `specpga`, seeds 0 and 1, identical to the stored 240-core runs in every compared field (75/75, 79/79; 40/40 re-evaluated keys); 22 of 22 three-descriptor short runs pass; 341 passed, 4 skipped | **yes, full rerun** |
| `fuel_selection_smoke.md` (CALC-M3.2-FUEL-SELECTION) | M3.2: proceed with conditions (F-0018, F-0019, F-0020, F-0003) | 12 of 12 combinations on Gd-only S1 (and S2); EFPD cap shares (generation 0: S1 92.0 % ref, 99.3 % CP; reported full: S1 9 of 12, S2 8 of 12); five presets bit-identical on 2.0.0 and 2.1.0 apart from identifier-derived fields; tests 341/4 on 2.0.0 and 20 failed, 18 errors on 2.1.0 | **yes, rerun of a subset**: everything except the S2 full-length runs, which I confirmed by reading the committed outputs |
| `resume_identity.md` (CALC-M3.3-resume-identity) | M3.3: proceed | SIGKILL mid-run plus a rerun gives files identical to an unbroken run apart from the named timing fields; E9 exits 2 on a changed parameter; the negative control catches 1e-12 | **yes, full rerun** |

I raised three minor `calc-notebook` findings: F-0031, F-0032 and F-0033. None changes a number or a decision. Each is a statement in a notebook that a reader would misread, or a reproduction step that will stop working. I found no defect in the prototype code within this review's scope.

The C13 template text was not among my inputs. I checked each notebook against the nine sections all three share, and against the audit items in my role: every section present, inputs with sources and units, assumptions stated, code explained.

## Spec compliance
### Version 2: M3.2b
I checked against the M3.2b row of PLAN-MS-001 v3. The criteria are met:
- **Read-only checkout of 119ea0c.** `/home/user/gatool-proto/toybwr-2.1.0-119ea0c` is at `119ea0ce2b52ed735d0668416a888fe7e8ec86c7`, and its `git status --porcelain` is empty before and after my rerun. My clone's `toybwr` link points at that checkout's package, as the notebook says. Step 0 printed the same commit and the same 2.0.0 identifier, `bwr-toy-2.0.0+data.4b40e548443b`.
- **`m.n_steps`.** 7 (default, AB) and 11 (S1, S2). Window 684.7826 and 1076.0870 EFPD; cap 880.4348 and 1271.7391 EFPD. `keff`, `E_states` and `rpf_states` have 8 and 12 states. 12 of 12 window checks pass.
- **Generation-0 and reported cap shares, S1 and S2.** Measured again, and equal to the notebook (table above).
- **Five presets.** Bit-identical apart from `model_version`, `verified`, `warnings` (W1), `time_s` and `config.run.out`. The seed-0 fittest values are the same to the last digit: for example cpga F_ref 799.1636670308743, EFPD 511.376316605284, A 11 and B 10.
- **No fixed step count, and one short run of each of the 12 combinations under S1 passes.** I reread the Cell 4 hits. Every window-related line reads `n_steps`, `dE` or `n_lim` from the model or its result. The literal hits are about other things: seed lists, figure sizes, `N_CYCLES = 8` (cycles), region counts and the 8 move codes. Search 3 has no hit. The 48 selection runs (12 short and 12 full on each of S1 and S2) all pass with 12 states.

Code and outputs:
- **Product code.** No product change: `git diff c2f3d14 a3bea73 -- gatool ssga` is empty.
- **Code cells against the committed scripts.** Cells 2, 3, 4, 9 (`m32b_compare.py`) and 11 (the driver) are byte-identical to the scripts at `a3bea73`. The Cell 5 diff is byte-identical to `git diff c2f3d14 759549b` of the three M3.2 scripts. `proto/` has no change between `759549b` and `a3bea73`, so the outputs come from the scripts shown.
- **JSON outputs.** Across all 120 JSON files under `proto_out32b/` (the 48 selection run folders, the 10 cross-version folders and the four `sel_*.json` tables), the only leaves that differ from `a3bea73` are `time_s`, `wall_time_s`, `rows[].time_s`, the `stats.time_s` fields and `git_commit` (`759549b` in theirs, `a3bea73` in mine).
- **Wall times.** Full S1 took 678 s for the 12 runs, and full S2 678 s (notebook 647 s and 649 s; 2a4b439 692 s and 685 s). The claim of no measurable change in full-run wall time holds.

What the M3.2b measurements do not cover is stated in the notebook: one seed, the 240 core, S1 and S2 only. I add nothing to that.

### Version 1
I checked against the M3 rows of PLAN-MS-001 (milestone table and single-task table). I did not have the spec.

- **M3.1** ("`cp` and `specpga` presets bit-identical to the stored 240-core runs for seeds 0 and 1 with the n-dimensional gene; a 3-descriptor library runs"): met.
  - In a clone of `proto/m3.1` at `4ecda21`, `proto/rerun_all.sh` gave `RESULT: identical in every compared field` for both presets. It also gave the same comparison for the unmodified gatool (`d82af71`) against the stored runs.
  - The stored files in the clone are byte-identical to `/home/user/GeneticAlgorithms/results/{cpga,specpga}/run_seed{0,1}.json`.
  - My new run files differ from the committed `proto_out` only in `git_commit` and `time_s`. That holds for all 4 preset files and all 22 short-run files. (`resid_max` and `resid_mean` are NaN in the short runs on both sides; NaN != NaN, so they are not a difference.)
  - Fittest F_ref, EFPD and A/B counts match the Section 7 table: 799.1637/511.38/11,10; 799.7506/517.13/10,12; 800.1082/824.71/22,0; 799.9470/787.00/22,0.
  - The Cell 1 diff is byte-identical to `git diff d82af71 29c6462 -- ssga gatool`. The code cells 2 to 6 are byte-identical to the committed `proto/` scripts.
- **M3.2** ("12 combinations on a Gd-only subset; per-type counts, cap-hit shares and the one-seed cross-version identity per preset"): met.
  - The toybwr checkout is at `2a4b439ff3c9555a0ef32616fb3c300f0b7ad314`, and `git status` is clean before and after my runs.
  - Interface checks: 0 failed, output identical to the notebook's apart from the clone path.
  - Short S1 and S2 tables: identical apart from wall times.
  - Generation-0 cap shares: identical, `cap_share.txt` byte for byte.
  - Full S1: identical apart from wall times, including 9 of 12 at the cap and every per-type count.
  - Cross-version: `cross_version.txt` identical apart from the wall-time lines, `RESULT: every preset bit-identical across versions apart from the expected fields`.
  - Reported cap shares: identical.
  - Across 46 rerun run files (all short, full S1 and the 10 cross-version files), the only leaves that differ from commit `b90d6fa` are `git_commit` and `time_s`.
  - Tests: the same counts, and the same list of failing and erroring tests, on both versions.
  - Every code cell is byte-identical to its committed script. The Cell 2 diff equals `git diff 4ecda21 c2f3d14 -- ssga gatool`.
- **M3.3** ("interrupted-and-resumed run equals the unbroken run, file by file, except wall-time fields named in the notebook; E9 still refuses another configuration"): met.
  - I extracted the three files from the notebook text, as Section 9 says, and ran them. Exit codes: 0, 137, 0, 2, 0 for the compare and 1 for the negative control, as stated.
  - E9 line identical, with hash `4dbd8d9e50099301 vs 3a854dbf076133b8`.
  - `config_hash`, `model_version`, `git_commit`, the seed-0 F_ref 732.4947347086021 and the summary mean F_ref 647.8769981043691 are identical.
  - The rerun ran seeds 3, 2, 4, 5 (the notebook says 2, 3, 4, 5). Order is set by the scheduler; the notebook allows this.
  - Section 7.5 (F-0013) reproduces, with the old code taken from `git archive d82af71` (see F-0033).
  - `tests/gatool`: 74 passed, 3 skipped.
  - The chunked-launch check (build note driver, Section 7.4 settings) reached `ALL DONE` after 4 launches; the notebook reported 7, and the count depends on machine speed. An extra launch skipped both configurations. Folder `a` differs from U only in `config.run.out` and the timing fields, as stated. No temporary files were left.

Each notebook's header names the milestone it supports. Each Conclusions section states a proceed decision with its conditions. Each build note lists its notebook under "Supporting calculation notebooks". So every notebook is linked to its decision.

## Quality and security
### Version 2
- No secrets. I ran everything in clones under my run folder: `proto/m3.2b` at `a3bea73`, `proto/m3.1` at `4ecda21` and `proto/m3.3` at `99e8e1e`. For F-0033, the old code came from `git archive d82af71`. Every Python call ran with `PYTHONDONTWRITEBYTECODE=1`.
- The worktrees `m3.1`, `m3.2`, `m3.2b` and `m3.3` are at their recorded commits with a clean status. The 119ea0c checkout's status is clean.
- The M3.2b driver writes only inside the worktree's `proto_out32b/`, and its logs go where the caller sends them. It starts with `rm -rf proto_out32b`, which is relative to the worktree root. A rerun therefore replaces the committed outputs, which `git` restores. The build note says so.
- F-0033's Section 7.5 still writes to a fixed `/tmp/m33f13`, which it first removes with `rm -rf`. That is acceptable for one person running a notebook cell.

### Version 1
- No secrets. The prototypes never write to the toybwr 2.1.0 checkout: it is read-only, every call uses `PYTHONDONTWRITEBYTECODE=1`, and its status was clean after the M3.2 tests too.
- Every worktree (`m3.1`, `m3.2`, `m3.3`, `toybwr-2.1.0`) was at its recorded commit with a clean status when I finished. I ran everything in clones or extracted copies under my run folder, never in the worktrees.
- Side effects outside the run folder: the notebooks' own scripts write `/tmp/m31_head` (M3.1 driver) and `/tmp/m32_t200` (M3.2 tests). These are fixed shared paths, which is acceptable for one person running a script. I left them in place.
- Note, not a finding: the short-run run files contain JSON `NaN` in `resid_max` and `resid_mean`. Python reads this back, but strict JSON readers do not. I did not trace whether this predates M3, and it does not affect any M3 result. M4.3 (outputs) may want to look at it.

## House standards (docstrings, voice, terms)
### Version 2
- **Voice and terms.** `fuel_selection_window11.md` and BN-M3.2b are in the first person, with short sentences. The notebook defines its terms in Section 2: default problem, selection, depletion step, depletion window, EFPD cap, at the cap, beyond the window, S1, S2, reported design, F_ref, SPE combinations and bit-identical.
- **Docstrings.** The new scripts (`m32b_window.py`, `m32b_cap_check.py`, `m32b_compare.py`, the Cell 8 code) have module docstrings with purpose, inputs, run command, exit code and errors raised. Their functions have one-line docstrings. That is enough for prototype scripts that M4 will port, not merge.
- **Wording.** Three statements say more than their numbers (F-0045, polish): F-0018's "no random loading", the Section 8 EFPD range, and the step-search script's own cell number.

### Version 1
- **Voice:** all three notebooks and build notes are in the first person, with plain, short sentences.
- **Terms:** each notebook defines its terms of art in Section 2, for example descriptor, snap, never-silent step, menu, depletion window, EFPD cap, atomic write and finished seed.
- **Docstrings:** every prototype script I ran has a module docstring with purpose, inputs, run command and exit code, and its functions have one-line docstrings.
- **Readability:** Cell 5 of `nd_gene_identity.md` has check labels and a comment that contradict the output (F-0031). `fuel_selection_smoke.md` Section 7 overstates the F_ref range of the capped designs (F-0032).

## Notebook audit (reproduced: yes)
### Version 2: CALC-M3.2b-WINDOW11 (reproduced: yes, full rerun) and the three fixes
**Sections.** All nine are present: 1 Header, 2 Purpose (with terms), 3 Inputs and sources (value, units, source, why), 4 Assumptions and limitations, 5 Method, 6 Code (11 cells), 7 Results, 8 Conclusions, 9 How to reproduce. Inputs have sources and units. The assumptions state what matters: one seed, the 240 core, regions and CP reference state from the default model (so CP cycle 1 has 8 states), the 2a4b439 numbers read rather than rerun, and timing as wall time.

**What I ran.** I followed Section 9 in a clone of `proto/m3.2b` at `a3bea73`, under `_runs/D-0002-qa-m3c/scratch/m32b`:
- `bash proto/m32b_rerun_all.sh A`, then `B`, run one after the other under `nohup`. Chunk A took about 12 minutes and chunk B about 19. Both exited 0, ended with `== chunk A done` and `== chunk B done`, and printed no `cross-version: exit` line. The driver used at most 2 worker processes.
- Cell 8, extracted from the notebook text, run as Section 9 says.
- `m32b_window.py` three more times on its own, to look at the timing.

**What reproduced.** Everything listed in the Summary table, byte for byte where the file holds no timing:
- `cap_check.txt`, `step_search.txt`, `cap_share_reported.txt` and `compare_7_11.txt`;
- the window table in `window.txt`, apart from the data-file path;
- the Cell 8 output.

Where a file holds timing, it differs only in the timing columns: `cap_share.txt`, `sel_*.txt` and `cross_version.txt`. Generation-0 evaluation (`eval s`, default / S1 / S2): ref 4.3 / 6.9 / 5.3 s, CP 3.9 / 5.4 / 4.9 s. That gives ratios of 1.38 to 1.60 for S1 and 1.23 to 1.26 for S2, against the notebook's 1.52 and 1.53, and 1.33. This is within what Section 4 allows for gatool's generation 0.

**What did not reproduce (F-0044).** The Cell 2 toybwr timing ratio. In my driver run, the default problem, which is timed first, gave 38.00 ms against 23.62 ms for AB, a problem of the same size. So S1 and S2 came out at 0.62 to 0.91 times the default. Three standalone runs gave S1/default 1.07 to 1.20 (batch 1) and 1.08 to 1.22 (batch 75). The S1 and S2 times themselves were steady. The notebook's "vary by a few hundredths" and "about 1.25" do not hold as worded. No cap share, count or decision depends on this.

**Fix confirmations.**
- **F-0031, closed.**
  - `nd_gene_identity.md` v2 Cell 5 is byte-identical to `proto/snap_checks.py` on `proto/m3.2b`. Against the `proto/m3.1` copy it differs only in the five comment lines.
  - Docstring, comments and text use one numbering, (1) to (5). Sections 4 and 7 call the tie check 4.
  - The script, run on a clone of `proto/m3.1` at `4ecda21`, gives output byte-identical to the notebook and to `proto_out_fixes/snap_checks.txt`, including `-> snap D`.
- **F-0032, closed.** `fuel_selection_smoke.md` v2 Section 7 now says: 17 capped designs; the 16 non-SPE ones have F_ref 801.1767 (S2 `af`) to 801.2195 (S1 `ref`); S1 `cp+spe` is at the cap with F_ref 357.07. I read all 17 again from M3.2's committed `sel_full_S1.json` and `sel_full_S2.json`. Each has EFPD 880.4347826086956. The range and the count are right.
- **F-0033, closed.**
  - `resume_identity.md` v2 Section 7.5 takes the old code from `git archive d82af71`, makes the renamed data file with that copy, and sets `PYTHONDONTWRITEBYTECODE=1`.
  - Run as written, with my scratch folder for `/tmp/m33f13` and a clone of `proto/m3.3` at `99e8e1e`, it gives: old code exit 0 then exit 2, `hash e40805b385235bef vs 4828b592e2782d1a`; prototype exit 0 twice. That matches the notebook.
- **Change notes.** Each of the three v2 notebooks has a change note naming its finding and stating that no number changed. I checked the changed parts against the outputs, as above.

**Not rerun in version 2:**
- the rest of `nd_gene_identity.md` v2, `fuel_selection_smoke.md` v2 and `resume_identity.md` v2. Only comments and text changed outside the cells I reran, and version 1 reran them in full or in part.
- the repo test suites. M3.2b changes no product code; the build note's rung 1 says the same.

My rerun outputs are under `_runs/D-0002-qa-m3c/scratch/`:
- `m32b/proto_out32b/` (driver outputs) and `rerun_A.log`, `rerun_B.log`;
- `cell8_out.txt`, `window_timing_reruns.txt`, `snap_checks_rerun.txt` and `f13_out.txt`;
- `tools/leafdiff.py`, the JSON leaf comparison against `a3bea73`.

### Version 1
Sections present in all three notebooks: 1 Header (id, purpose, supports, author, version, change note), 2 Purpose (with terms), 3 Inputs and sources (value, units, source, why), 4 Assumptions and limitations, 5 Method, 6 Code, 7 Results, 8 Conclusions, 9 How to reproduce. None is missing.

- Inputs have sources; units are given, or "—" for counts and names.
- Assumptions state the limits that matter:
  - two seeds (M3.1) or one seed (M3.2) per preset;
  - F-0003 option 1 is used before the customer has decided;
  - the kill lands between writes (M3.3);
  - local file system only.
- The code is explained before each cell.

What I reran:
- **M3.1:** full rerun. `proto/rerun_all.sh` took about 13 minutes on 2 workers; then the repo tests.
- **M3.2:** representative subset, because a full rerun takes about 60 minutes plus about 5 minutes of tests.
  - Rerun: driver steps 0 to 3, step 4 for S1 only, steps 5 and 6, and `proto/m32_tests.sh`.
  - Not rerun: the 12 full-length S2 runs (about 11.5 minutes). Their committed outputs fed step 6. I confirmed their table by reading `sel_full_S2.txt`.
  - My driver was `proto/m32_rerun_all.sh` with only those two lines changed: `_runs/D-0001-qa-m3/scratch/qa_m32_subset.sh`.
- **M3.3:** full rerun, including Section 7.5, the unit tests and the chunked launch.

Rerun outputs are under `_runs/D-0001-qa-m3/scratch/`: `out_m31/`, `out_m32/`, `m33/`, `m33chunk/` and `m33f13/`.

## Test coverage
### Version 2
M3.2b adds no pytest tests and changes no product code. The evidence is the script checks:
- 12 window checks;
- the cap check;
- 48 selection runs with per-file checks, now including the state count;
- the Cell 8 table, which shows each check separately.

The plan's M4.2 row already asks for a test with a selection ("the window follows the selection"), and the build note lists it as the upgrade trigger for the text search. I raise no coverage finding.

### Version 1
The prototypes add no pytest tests apart from `tests/gatool/test_resume.py` (3 tests, M3.3). The build notes record this as deliberate: M4.2 writes the tests and the notebooks hold the evidence.

- `test_resume.py` covers skip-and-redo with a leftover temporary file and a lone `.txt`, a finished folder, and E9 for both the hash and the model identifier. That is the M3.3 claim.
- M3.1 and M3.2 rely on script checks: 22 short runs with per-file checks, 23 interface checks, and 24 selection runs with checks. BN-M3.1 "What M4.2 must port" items 4 and 5 list the tests to write.

I raise no coverage finding at M3, because these are prototypes. M4.2 must turn those checks into tests.

## Load and lean (the load I assumed; lean findings)
### Version 2
I assumed the same load: one person running a script or a long batch, at most 2 worker processes, on a local file system.
- The M3.2b scripts reuse M3.2's scripts through one output-root variable (`M32_OUT`) and one extra check, rather than copying them. `m32b_compare.py`, `m32b_window.py` and `m32b_cap_check.py` are new measurements that the dispatch asks for.
- The build note's limitations name their trigger.

No lean findings.

### Version 1
I assumed the load is one person running a script or a long batch, with at most 2 to 4 worker processes on one machine and a local file system (PLAN-MS-001 long-run budget).

- M3.3's `shortcut:` markers (no folder lock; summary wall time after a resume) name their limit and upgrade trigger. Neither limit is crossed at this load.
- The M3.1 and M3.2 shortcut markers listed in the build notes all name their trigger.

No lean findings. The prototype code is to be ported in M4, not merged, so I did not review it line by line for lean issues.

## Findings raised
### Version 2
- **F-0031, F-0032, F-0033:** closed (confirmed by rerun; see Notebook audit).
- **F-0044** (calc-notebook, minor, engineer): `fuel_selection_window11.md` Cell 2. The toybwr evaluation-time ratio depends on one median for the default problem, which is timed first. My clean driver rerun gave 0.62 to 0.91 instead of 1.24 to 1.29. Fix: interleaved rounds, or a ratio against AB as well, and restate the spread.
- **F-0045** (calc-notebook, polish, engineer): three wordings. F-0018's Resolution says "no random loading" is at the cap, but Cell 3's random-key loadings reach it. Section 8 gives the non-SPE EFPD range as if it covered all reported designs. `m32b_step_search.sh` calls itself Cell 3.
- **Note for F-0018 (not a finding):** the M3.2b measurements that F-0018's Resolution relies on reproduce. Only the wording in F-0045 item 1 needs a fix before F-0018 is closed.

### Version 1
- **F-0031** (calc-notebook, minor, engineer): `nd_gene_identity.md` Cell 5. The check numbering and a code comment ("goes to the cheaper (C)") contradict the output (snap D) and Section 7.
- **F-0032** (calc-notebook, minor, engineer): `fuel_selection_smoke.md` Section 7 says all capped designs have F_ref 801.18 to 801.22. S1 `cp+spe` is at the cap with F_ref 357.07, and S2 `af` with 801.1767.
- **F-0033** (calc-notebook, minor, engineer): `resume_identity.md` Section 7.5 runs the "old" code from the repository working tree, not from commit `d82af71`. The F-0013 demonstration will stop reproducing once the repo moves on.
