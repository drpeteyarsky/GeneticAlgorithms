---
id: TEST-PLAN-001
type: test-plan
author_role: test-engineer
milestone: M4
version: 2
status: draft
owner: team
inputs: [BRIEF-001 version 2, UC-001, SPEC-REV3-DELTA v7, SPEC-BEH-001 v7, SPEC-TECH-001 v7, PLAN-MS-001 v8, docs/gatool/spec.md rev 2, docs/cpga/report.md, TEST-PLAN-001 v1, D-0007, F-0097, F-0098, F-0099, F-0107, F-0117]
visible_to: [team-lead, test-engineer, engineer, qa-reviewer, liaison, technical-writer, release-manager]
---
# Test plan: gatool, full scope (version 2, D-0007)

## 0. Changes in version 2

I checked version 1 against the approved version 7 of the three spec layers (SPEC-TECH-001 v7, SPEC-BEH-001 v7, SPEC-REV3-DELTA v7) and plan v8. The behaviour rows are the same as in version 6 (B-2.1 to B-6.9), so every mapping of Sections 9 to 11 stands. The changes are:
1. **F-0098 closed.** Technical v7 test 8b names all eight `cp` combinations. T8b already tested all eight; its note now says that the technical layer agrees.
2. **F-0099 closed; C-1 in full.** Technical v7 Section 9.1 gives a procedure and a pass rule for every part of S§9.2. Check C-1 is now a full procedure, in the new Section 8.1 (C-1.0 to C-1.5), with F-0117's report lines and an overall pass rule.
3. **F-0107, option 1 (the Team Lead's ruling in D-0007).** The 10-more-seeds rerun covers S§9.1's Welch figures only; the 10 more seeds join the first 10; a generation outside two standard errors fails the preset, with no rerun. T16, FZ-3b and FZ-4 state this rule; FZ-4 is no longer "pending".
4. **F-0097 unchanged.** It is escalated and is put to Pete only if `specpga` fails at the freeze. Until it is settled, T16 keeps `specpga` on its own line, and the results file reports AC-3 for the four presets and for `specpga` separately.
5. **Other v7 text.** The history's `n_feasible` is never compared with the stored runs (T§8 item 6): T10, T16, T18 and FZ-4 say so. FZ-2b starts with the check of M3.4b's recordings (T§8 step 2 (b), F-0106).
6. **New finding F-0136.** T§9.1 part 1 cites "the validity record of the run file", which nothing else defines. C-1.1 checks the decoder rules independently until it is answered.

## 1. How to read this plan

1. This plan maps every acceptance criterion of the brief (BRIEF-001 version 2, AC-1 to AC-9), every behaviour row of the behaviour layer (SPEC-BEH-001 v7, B-2.1 to B-6.9) and every use case (UC-001 to UC-006) to at least one test or check, with the milestone of plan v8 (PLAN-MS-001) in which it is written or run, and the role that runs it. Sections 8, 9 and 10 give the three traceability tables.
2. I verify from the outside: each test states what goes in (a configuration, a command, a data file) and what must come out (exit code, message, run file, summary, comparison, notebook cell). Where a test needs a named internal function, I take the name from the technical layer (SPEC-TECH-001 v7, cited as **T§n**) and do not assume anything else about the code.
3. Spec citations: **S§n** is `docs/gatool/spec.md` revision 2; **Δn** is the revision 3 delta, version 7; **B-x.y** is a behaviour row; **[Dn]** is Pete's decision #n as written into those documents; **Tn** in the technical layer's Section 9 table is "technical test n".
4. **Test ids.** `T1` to `T20` are the technical layer's tests (T§9), kept with their numbers so that build notes and this plan use the same names; I split T1 by milestone (T1.a to T1.d). `T21` to `T37` are tests I add to close behaviour rows that T§9 does not reach. `FZ-n` are the M4.4 freeze checks (T§8). `ED-n` are the even first-generation draw's checks inside T9b. `GI-1` is M4.2b's Gaussian information check. `C-n` are review or notebook checks that are not pytest tests.
5. **Terms of art used here.**
   - *Short configuration*: S§8.3 item 3's run: population 10, 3 generations, 2 cycles, SPE debut at generation 2.
   - *Frozen toybwr*: the toybwr version and git commit that the M4.4 freeze records (2.2.0 or later; expected 576c314's `toybwr/`).
   - *Stored results*: the 240-core runs of the five presets on toybwr 2.0.0 (identifier `bwr-toy-2.0.0+data.4b40e548443b`), 10 seeds each (5 for `afga`).
   - *Bit-identical*: equal byte for byte after JSON parsing, number for number, with no tolerance.
   - *Old cap*: toybwr 2.1.0's upper limit on the extrapolated cycle length, `(n_steps + 2) * dE * efpd_per_gwdt` (880.43 EFPD on the 240 default problem); toybwr 2.2.0 has none.
   - *Welch's t*: the two-sample t statistic with unequal variances, `(mean1 − mean2) / sqrt(s1²/n1 + s2²/n2)`.
   - *Pickable fresh type*, *even first-generation draw*, *generation 0*, *loading gene*, *old gene*: as in B§7.
   - *Reported design*: the design a run file reports for a seed (S§8.2 item 1); with `ss` it is the most appealing of the `top_k_final` fittest, otherwise the hall-of-fame best.
   - *Settling test*: T§9.1 part 2's check that a reported design gives the same F_ref and EFPD when it is evaluated alone for 24 cycles as for the run's `ga.n_cycles` (8). A design is *settled* when \|ΔF\| < 0.01 and \|ΔEFPD\| < 2 EFPD.
   - *Settling residual*: the largest change in beginning-of-cycle exposure over the core's locations between the last two cycles, in GWd/t (S§8.2 item 1).
   - *Generation-0 improvement*: for one seed, the history's best F_ref at the last generation minus its best F_ref at generation 0 (T§9.1 part 5).

## 2. Who runs what

| Role | What it does under this plan |
|---|---|
| Engineer | Writes and runs each automated test in the milestone named (T§9 assigns them); runs the freeze checks FZ-1 to FZ-6 and the Gaussian check GI-1; writes the notebooks named. Every later milestone reruns the whole suite (T17 rule). |
| Test Engineer (me) | Writes T21 to T37 at M5 (the ones marked "TE") and the S§9.2 check script of C-1 (Section 8.1); executes the whole plan at M5 against the frozen commit and records `tests/results-M5.md` (C11); raises a defect finding for each failure; confirms or reopens findings I am assigned; adds a regression test for each fixed finding assigned to me. |
| QA Reviewer | Reruns notebooks (preset match, run matrix, one cell per core), reviews the shortcut register and documents (C-checks). |
| Team Lead | Declares the freeze after FZ-1 to FZ-5; puts F-0097 to Pete if `specpga` fails at the freeze; rules on F-0128 (how strictly C-1.2 and C-1.3 read "every seed") and on any S§9.2 failure that M4.5 reports. |
| Technical Writer | Writes the user guide and programmer's manual (M4.6); listings at M5. |
| Liaison | Confirms the documents are in Pete's voice and walks the report through with Pete (M6); logs sign-off (M7). |
| Release Manager | Opens PR 18 with code, tests, results and docs; release notes (M7). |

Unless a row says otherwise, an automated test is "Engineer (its milestone); Test Engineer (M5)".

## 3. Environment and data

1. Python 3.13 with numpy, scipy, matplotlib and pytest from `requirements.txt` only (B-6.1).
2. Short tests run on the repo's toybwr. Tests marked `slow` run at M4.4 and M5 with `GATOOL_SLOW=1`.
3. Data: the three released data files (240, 560, 764); the synthetic three- and four-type files in `tests/gatool/data/` (with descriptors and loadings that pass toybwr's own load checks, T§5 row 4); a toybwr 2.1.0-format data file read by toybwr 2.2.0 (T18); a stub model whose result has no `L_extrapolated` (T14); the stored results under `results/` for the five presets.
4. Toybwr versions: 2.0.0 (dbd6484's `toybwr/`) only inside the read-only worktree W-2.0 of T§8 step 2; 2.1.0 only for T10's `specpga` case before M4.1d and through M3.4b's recordings (FZ-2b); the frozen toybwr for everything else from M4.4 on.
5. Every run of this plan at M5 uses the frozen commit with a clean `git status` of `gatool/`, `ssga/` and `toybwr/`; I record the commit, `toybwr.version.MODEL_VERSION` and the three default-problem identifiers in the results file.

## 4. Automated tests from the technical layer (T1 to T20)

| Test | Traces to | Kind (auto/manual) | Steps / file | Expected | Milestone | Run by |
|---|---|---|---|---|---|---|
| T1.a Validation, fuel and selection codes | B-3.27, B-4.9, B-5.6 (fuel keys, `u235_wt`, `n_gd`), B-5.8, B-5.12 (b), (d), (e), B-5.13 to B-5.16; AC-2, AC-5 | auto | `tests/gatool/`; one case per code, each through `python -m gatool check` and through `gatool.run`: `[fuel.<type>]` with an unknown key, with revision 2's names, for a type not in the data file (E6); a data file toybwr cannot load, one with no reference pattern, one with no checkerboard while the checkerboard is on (E8); a descriptor that differs from the data file's (E12 (b)); with `spe`, a frozen design not in the data file (E12 (d)); a descriptor or loading that is a string, or a negative loading (E12 (e)); `fresh_types` with an unknown type, a type twice, a number (E13), `[]` (E14), `spe.frozen_design` not selected (E15), a selection under a toybwr without selection support (E16, stub) | Each: exit code 2, the code named, E6 names the new keys, E13 lists the defined types, E8 carries toybwr's message; two faults in one configuration are both listed; no seed starts and no file is written | M4.2a | Engineer; TE (M5) |
| T1.b Validation, gene codes | B-3.23, B-3.35 to B-3.37, B-5.4 (one type), B-5.12 (a), B-5.17 (gene clause), B-5.24 to B-5.26; AC-2, AC-4 | auto | loading gene with a data-file type lacking a loading (E12 (a), types named); old gene with a fresh type lacking `enrichment_wt_pct` or `n_gd_rods` (E12 (a)); `cp.fresh_gene = "enrichment_gd"` with `fuel.fresh_types` set (E17); two fresh types with the same two gene values (W6, naming the type never picked and the pick; with `spe`, a named unpickable `spe.frozen_design` named too); a `[fuel.<type>]` loading that differs from the data file's (W7: type, key, both values, "table value used"); a `cp` run with the loading gene on the 240 default problem (W1); one fresh type with an SPE first stage that opens only `fresh` (E4) | Errors: exit code 2, all listed; warnings: the run completes, each warning printed once on the console and stored in every run file; W6 and W7 text holds the named items | M4.2b | Engineer; TE (M5) |
| T1.c Validation, every other code | B-3.27, B-3.37, B-4.9, B-5.1 to B-5.3, B-5.4, B-5.5, B-5.6 (concept off, unknown parameter), B-5.7, B-5.9, B-5.10, B-5.11, B-5.17 to B-5.21, B-5.23, B-6.7; AC-2, AC-9 | auto | One case per code: `spe`, `af+spe`, `ss+spe`, `af+ss+spe` (E1 each); `ref.relax = true` with `cp` (E2); gaussian with `spe` (E3); unusable stage list (E4); explicit `cp.freeze_dmax` with `spe` (E5); `ss.k_mate` with `ss` off and an unknown key (E6); a value out of range per range-checked parameter (E7); a foreign seed by hash, by identifier, and an unreadable seed in the output folder (E9; folder hashed byte for byte before and after); `ss` with no appeal figure (E10); asymmetric form on a figure with no limit (E11); W1 on 560; W2; W3 for a changed parameter, `fom.pbpr.states = worst`, a heuristic off and a selection, but not for the default `spe.frozen_design`; W4 with 4 seeds; W5 both ways; an unreadable config file, a TOML syntax error, an unreadable run folder (exit 2, file named, TOML line and column); W1 and `verified` by T§8 item 4: a W3 change alone gives W3, no W1, `verified` false (F-0048 case); a preset on an identifier in `VERIFIED_240_IDS` is verified, on another identifier warns W1; `check` prints the resolved configuration | As T1.a; for E9 the folder hash is unchanged; each warning appears exactly once on the console through the CLI and through `gatool.run` (F-0027) and in every run file | M4.3a | Engineer; TE (M5) |
| T1.d Validation after the freeze | B-3.37, B-5.17; AC-2, AC-3 | auto | With `VERIFIED_240_IDS` as the freeze commit sets it: `reference`, `cpga`, `afga`, `ssga` on the frozen 240 identifier; `specpga` on it; `--preset cpga --set cp.fresh_gene=loading`; `cp` on any identifier | The four presets: no W1, `verified` true. `specpga`: if FZ-3b passed and `cp+spe` was added, no W1 and verified; if it failed, W1 and not verified (the test asserts whichever the freeze record states). `cpga` with the loading gene: W3 and W1. `cp` with the loading gene: W1 on every identifier | M4.4 | Engineer; TE (M5) |
| T2 Wiring | B-2.2, B-2.6, B-3.3, B-3.7, B-3.9, B-3.10, B-3.15, B-4.8; AC-1 | auto | Each parameter changed alone reaches its component (with `cp.fresh_gene` from M4.2b); S§8.3 item 2's examples (`fom.sdm.w_plus` changes the selection fitness, not F_ref; `fom.sdm.role = "appeal"` moves the term); asymmetric form on PBPR, SDM, both, neither; `fom.pbpr.states = worst`; `ss.top_k_elite` and `ss.top_k_final` each changed alone; feasibility count by Δ10 | F_ref unchanged by every `[fom]` setting; only the named term moves; the feasibility count equals the number of designs within both S-Table 4 limits | M4.3a | Engineer; TE (M5) |
| T3 Every core | B-2.4, B-3.1, B-3.16; AC-1, AC-6 | auto | The 12 valid combinations (S-Table 2 rows 1 to 12) × 240, 560, 764 at defaults, short configuration | Each completes, exit 0; each run file carries that core's identifier; `cp` combinations use the loading gene | M4.2b (2.2.0 part at M4.1d if merged later) | Engineer; TE (M5) |
| T4 Fuel library | B-3.18, B-4.2; AC-4 | auto | The 12 combinations on the three- and four-type synthetic files with loadings, short configuration | Each completes; `n_fresh_by_type` has one entry per fresh type, in data-file order, zeros included, summing to the fresh count | M4.2b | Engineer; TE (M5) |
| T5 Heuristics | B-3.12, B-3.13 (periphery on); AC-1 | auto (built) | Each switch off, each genome, each core; full checker of T§3.4; `no_adjacent_once`; batch-map rule 3 on 2000 random maps per core with the periphery on | Valid loading in every equilibrium cycle; only the named locations change; rule 3 never fires with the periphery on | M4.1 | Engineer (built); TE (M5) |
| T6 Determinism | B-2.9, B-3.8; AC-1 | auto (built) | Same seed, 1 and 4 workers | Run files equal except run-time fields | M4.1 | Engineer (built); TE (M5) |
| T7 Reported design | B-3.6; AC-1 | auto | `ss` and non-`ss` short runs | With `ss`: reported = most appealing of the `top_k_final` fittest of the final generation, fittest = hall-of-fame best, both written; without: both = hall-of-fame best | M4.3a | Engineer; TE (M5) |
| T8a Selection, reference genome | B-2.7, B-3.14, B-3.19 to B-3.21, B-3.26 (ref genome), B-6.5; AC-5 | auto | `ref`, `af`, `ss`, `af+ss` under a Gd-only and a mixed selection, each core; explicit `["A", "B"]`; a one-type selection | Regions equal the default model's; fresh types within the selection; identifier has a selection part (also `["A", "B"]`); window 11 steps on a library selection; one type: every fresh-type gene 0, move 0 redrawn among moves 1 to 5; default problem's draws unchanged | M4.2a | Engineer; TE (M5) |
| T8b Selection, CP genome | B-2.7, B-3.17, B-3.19, B-3.20, B-3.21; AC-5 | auto | **All eight** `cp` combinations (rows 2, 5, 6, 7, 9, 10, 11, 12 of S-Table 2: `cp`, `cp+spe`, `cp+af`, `cp+ss`, `cp+af+ss`, `cp+af+spe`, `cp+ss+spe`, `cp+af+ss+spe`; T§9 v7 names the same eight, F-0098 closed) under the same selections, loading gene | Reference state (cycle 1, snap order) equals the default model's; fresh types within the selection; CP cycle-1 state arrays (8 states on `m0`) and later cycles (12 states on `m`) handled; with `spe` the default frozen design is the first pickable selected type; T8a and T8b together run all 12 valid combinations | M4.2b | Engineer; TE (M5) |
| T9a Fuel data | B-2.8, B-3.22, B-3.23, B-4.1 (fuel record), B-5.6, B-5.12, B-5.26; AC-4 | auto | T§9 row 9a's cases: three descriptors read on a 2.1.0 file, no cost or curve key a descriptor; missing descriptor recorded as null; loadings from records (R5), none on a 2.1.0 file, from the table where given; E12 (b); [D15] a differing table loading used with W7 and source `"table"`, an equal one with no W7 and source `"data"`, bounds follow the override; E12 (e); E6; the `fuel.*` record in the run file | As stated; nothing dropped; `check` prints each descriptor and loading with its source | M4.2a, M4.2b | Engineer; TE (M5) |
| T9b Fresh genes | B-2.10, B-3.17, B-3.24 to B-3.26, B-3.35, B-3.36, B-5.4, B-5.25; AC-4 | auto | T§9 row 9b's cases, with the even draw's checks ED-1 to ED-10 of Section 6 | As stated there | M4.2b | Engineer; TE (M5) |
| T10 Preset identity | B-3.14 (default draws), B-3.25, B-6.3; AC-3, AC-8 | auto (slow) | `ref`, `ss`, `af`, `cpga`, `specpga` seeds 0 and 1 against the stored seeds (`cpga`, `specpga` on the old gene) | Bit-identical in every compared field, the history's `n_feasible` left out (T§8 item 6); [D16] the `specpga` case runs on toybwr 2.1.0 only and is skipped on any other version with a reason naming decision #16 | M4.2a, M4.2b, M4.1d | Engineer; TE (M5) |
| T11 Resume | B-3.28, B-3.34, B-4.3 (times), B-5.9, B-6.4, B-6.6; AC-6, AC-2 | auto | Stop after k seeds and rerun; each of the five seed states, including partial (a) and (b); E9 foreign (hash; identifier) and unreadable; a resume after a commit | Files equal an unbroken run's except Δ7.1 item 9's fields; complete seeds skipped with one printed line each; partial rerun; E9 leaves the folder byte-for-byte unchanged; summary carries the wall time of the last command (labelled) and the total compute time; each run file carries its own commit; no warning on the code change | M4.3a | Engineer; TE (M5) |
| T12 Untried options | B-3.5, B-3.16; AC-1, AC-9 | auto | `n_elite = 3`, `debut_parent = both`, `debut_mode = random`, `cp.mutation = gaussian`, each the short configuration | Each completes, exit 0 | M4.3a | Engineer; TE (M5) |
| T13 Worker failure | B-3.30; AC-9 | auto | A seed made to raise (from M4.3b with `gatool._NUMPY_FIRST = False` to force fork) | Its `run_seed<k>.error.txt` holds the traceback; other seeds complete; summary over complete seeds; exit code 1 naming the failed seed; the same command reruns and completes it | M4.1, M4.3b | Engineer; TE (M5) |
| T14 Extrapolation flags | B-3.38, B-4.7, B-6.5; AC-4 | auto | 560 reference pattern, loadings past the window, a stub with no `L_extrapolated`, a modified data file with other `n_steps` | Flag equals `L_extrapolated`; on the stub equals `keff[:, -1] >= k_target` (true at or above, false below); never null; summary and compare counts follow; `L_extrap_efpd` = `L_efpd − window_efpd` within 1e-6 EFPD where flagged, 0 elsewhere; `window_efpd` follows `n_steps` and `dE` (7, 11, other); no cap key or count | M4.3b | Engineer; TE (M5) |
| T15 Compare | B-2.1, B-3.21, B-4.4, B-4.5, B-4.7 (counts), B-5.22, B-6.4; AC-1, AC-2, AC-4 | auto | Per-type columns; stored A and B reader (`n_fresh_by_type` or `n_<Name>` summing to `n_fresh`); a stored row whose counts do not sum; mixed identifiers; figure; W3 marks; extrapolation counts and marks (M4.3b) | Table in the form of `results/specpga/comparison/comparison.txt`; bad sums and mixed identifiers: exit 2 naming them; figure written (skipped with a message only without matplotlib) | M4.3a, M4.3b | Engineer; TE (M5) |
| T16 Presets, S§9.1 | B-3.31, B-3.37; AC-3 | auto (slow) | The five presets on the frozen toybwr against the stored seeds, by T§8 step 4 as decided (D-0007, F-0107 option 1; FZ-4) and step 3 (b) (FZ-3b): Welch \|t\| < 2.1 on F_ref, EFPD, cost, PBPR and SDM of the reported designs; a failing figure is rerun with seeds 10 to 19 (5 to 14 for `afga`), which join the first 10, and its t is computed again over all the tool's seeds; the mean best F_ref at generations 10, 25, 50 and 75 within two standard errors of the stored mean (stored SD / sqrt(number of stored seeds)), with no rerun; the history's `n_feasible` is not used | `reference`, `cpga`, `afga`, `ssga` each pass every figure and every generation; a generation outside the band fails that preset. `specpga` is reported on **its own line** (F-0097, until it is settled): pass or fail, the rerun seeds used if any, and the number of reported designs with `efpd_extrapolated` true; a `specpga` fail does not fail the test or the freeze; `VERIFIED_240_IDS` agrees with the line (T1.d). `tests/results-M5.md` reports AC-3 for the four presets and for `specpga` separately | M4.4 | Engineer; QA (rerun, M5); TE (M5) |
| T17 Repo tests | B-6.3; AC-8 | auto | `pytest tests/` excluding `tests/gatool/`; `git diff <base> -- tests/` outside `tests/gatool/` | Every existing test passes; existing tests unchanged | every milestone | Engineer; TE (M5) |
| T18 toybwr 2.2.0 interface | B-3.23, B-4.7; AC-4 | auto | T§9 row 18's touchpoints; a 2.1.0-format data file under 2.2.0 | `fuel_loadings()` gives both loading keys for every type of each released file, with and without a selection, equal to the records; `L_extrapolated`, `L_extrap_efpd` present; no cap; the 2.1.0-format file gives no loadings and runs `ref` and `cp` on the old gene, and `cp` with the loading gene only with a full table; default `cpga` seed 0 equals the stored run, the history's `n_feasible` left out (T§8 item 6) | M4.1d | Engineer; TE (M5) |
| T19 Folders and the dirty flag | B-5.9, B-6.2; AC-2 | auto (built) | A folder name with `[`; a change under `toybwr/` in a temporary copy | E9, summary and compare work; folder unchanged byte for byte; `git_commit` marked `-dirty` | M4.1c | Engineer (built); TE (M5) |
| T20 BLAS threads and start method | B-3.8; AC-1 | auto | Subprocess importing numpy first, two seeds, 2 workers | Spawn used; three thread variables = 1 in workers; run files equal the fork and 1-worker runs except run-time fields | M4.3b | Engineer; TE (M5) |

## 5. Tests I add (T21 to T37)

I write these at M5 in `tests/gatool/test_plan_m5.py` (automated) unless marked otherwise, from the outside: CLI, `gatool.config`, `gatool.run`, run files, summaries and comparisons only. Where an existing T§9 test already asserts the same thing when I come to write it, I record that and do not duplicate it.

| Test | Traces to | Kind (auto/manual) | Steps / file | Expected | Milestone | Run by |
|---|---|---|---|---|---|---|
| T21 `list` | B-2.1, B-3.2; AC-1; UC-002 | auto | `python -m gatool list` | Exit 0; prints the four axes, the five presets, the figures of merit and the 16 combinations of S-Table 2, rows 13 to 16 marked rejected (E1) | M5 | TE |
| T22 Entry points agree | B-2.1, B-2.2, B-2.3, B-2.7; AC-1; UC-001, UC-003 | auto | The same configuration as a TOML file, as keyword arguments to `gatool.config`, as `--set` overrides and as `--fresh-types`; `--preset ssga --set ss.top_k_elite=5`; tokens in every order (`ss+cp` against `cp+ss`) | Equal resolved configurations and hashes; a preset with overrides keeps the preset's other values and warns W3; the variant is named in the order `cp`, `af`, `ss`, `spe` (S§3); S§3 does not say whether another order is accepted or refused, so the test records what the tool does and checks only that it never runs a different combination | M5 | TE |
| T23 Defaults | B-2.5, B-2.6, B-2.9, B-2.10; AC-1, AC-4; UC-001, UC-003 | auto | `check` on an empty configuration per variant and per preset; compare every resolved parameter with S-Tables 3 to 10, Table 11 and Δ3.5, Δ3.8 | Every parameter exists with its table default; `run.seeds` = 0 to 9; `run.workers` = 1 (S-Table 3; UC-001 "forgetting --workers" runs on one process); `cp.fresh_gene = "loading"` in every `cp` configuration, `enrichment_gd` in `cpga` and `specpga`; `[fuel.A]`, `[fuel.B]` defaults (4.2, 8), (3.6, 5), no loadings | M5 | TE |
| T24 Per-core normalizations | B-3.11, B-3.20; AC-1, AC-5; UC-002, UC-004 | auto | Short runs on 240, 560, 764, with and without a library selection | Reference cost 28.8, 67.2 and 91.2 M$ per quarter core and target 620 EFPD in every run file, equal with and without the selection | M5 | TE |
| T25 Combination rules of S§4.2 | B-3.3, B-3.4, B-3.5; AC-1; UC-002 | auto | `af+ss` with a figure moved by the table; `cp+ss`; `cp+ss+spe` with `debut_parent` default and `both` (short configuration, debut at 2) | The table decides fitness and appeal whatever the form (W5 only by S-Table 15); `cp+ss` completes with SS selection recorded in the resolved configuration; at the debut generation the best selection fitness and the best appeal in the history do not fall below the previous generation's (both elites kept unchanged) | M5 | TE |
| T26 SPE schedule forms | B-3.16; AC-1; UC-003 | auto | `stages = [["fresh"], ["move", "fresh", "dmax"]]`; `move` first; `spe.frozen_move` shuffle and zero | Each completes; the history's stage and debut flags follow the schedule | M5 | TE |
| T27 Batch-map rule 3, periphery off | B-3.13; AC-1, AC-9; UC-006 | auto | 2000 random maps per core with the twice-burned periphery off | Every repaired map keeps cycle 1 within the burned inventory; rule 3 fires on some maps (the bundle's evidence: 106 of 2000 on 240) | M5 | TE |
| T28 Feasibility count | B-4.8; AC-1, AC-9; UC-003 | auto | A short run; recompute from the run file's designs where it records PBPR excess and SDM | Each generation's count is between 0 and the population size, and for the recorded designs agrees with "no PBPR excess up to the target and SDM ≥ SDM_min" | M5 | TE |
| T29 PBPR-limit block | B-4.6; AC-1; UC-002, UC-005 | auto | A configuration of several seeds; summary and compare | Count of reported designs over the PBPR limit in any state up to the target, the largest PBPR and the mean F_ref of those within the limit equal values recomputed from the run files | M5 | TE |
| T30 Summary | B-3.29, B-4.3; AC-1, AC-4, AC-6; UC-001 | auto | Seeds 0 to 2, then seeds 3 to 4 added to the same folder | `summary.json` and `.txt` give mean and standard deviation over all five complete seeds of every run-file quantity, one count statistic per fresh type, the PBPR count, the two times labelled | M5 | TE |
| T31 Run-file content | B-3.7, B-4.1, B-4.2; AC-1, AC-4; UC-001, UC-004 | auto | One short run per genome, one with a selection | Every S§8.2 item 1 key present; F_ref on every recorded design; fuel data with sources; with `cp` the gene in use with names and bounds, the genome's fresh part under the gene's two names; `n_fresh_by_type` as T4 | M5 | TE |
| T32 Fitness uses the cycle length unchanged | B-3.38; AC-4; UC-002, UC-005 | auto | 560 reference pattern on the frozen toybwr | `eoc` = `L_efpd` / target, the reported EFPD equals `L_efpd`, F_ref recomputed with the extrapolated `L_efpd`; no figure varies with toybwr's shortfall | M5 | TE |
| T33 No hard-coded type names | B-3.18; AC-4; UC-004 | auto | A synthetic data file whose fresh types have names other than A and B, with loadings; the 12 combinations short | Every combination runs; counts per type use the file's names; the default frozen design is the file's first pickable type | M5 | TE |
| T34 Packages | B-6.1; brief constraint | auto | `git diff <base> -- requirements.txt`; import scan of `gatool/` | No change; nothing imported outside the standard library and the four packages | M5 | TE |
| T35 toybwr untouched | B-6.2; brief constraint | auto | `git diff 576c314 <frozen commit> -- toybwr` (read-only) | Empty (also recorded by M4.1d and FZ-1) | M4.1d, M4.4, M5 | Engineer; TE (M5) |
| T36 Variant modules unchanged | B-6.3; AC-8 | auto | T10 and T17 at the frozen commit | As T10, T17 | M5 | TE |
| T37 Selection identifier kept apart | B-3.21, B-6.4; AC-5; UC-005 | auto | A run with `["A", "B"]` and a default run, compared | Compare refuses them (different identifiers) | M5 | TE |

## 6. The even first-generation draw (T9b, ED-1 to ED-10)

Source: B-3.24, B-2.10, B-3.26, Δ3.4 items 1, 2; T§9 row 9b; [D17]; F-0086. Written and run by the Engineer at M4.2b; rerun by me at M5.

| Test | Traces to | Kind | Steps / file | Expected | Milestone | Run by |
|---|---|---|---|---|---|---|
| ED-1 Equal shares | B-3.24 | auto | With fixed seeds, draw at least 10,000 fresh-location genes by the loading gene's draw on (i) the 240 default problem (A, B), (ii) a three-type selection, (iii) the four-type synthetic file | For k pickable types and N draws, each type's share is within 4·sqrt((1/k)(1 − 1/k)/N) of 1/k. This is my tolerance for "within sampling scatter"; with fixed seeds the test is deterministic | M4.2b | Engineer; TE (M5) |
| ED-2 Start on the type's loadings | B-3.24 | auto | Same draws | Each gene's two values equal exactly its drawn type's loadings (after any `[fuel.<type>]` override) | M4.2b | Engineer; TE (M5) |
| ED-3 Unpickable never drawn | B-3.24, B-3.35 | auto | Two types with equal loadings | The unpickable type's count is 0; W6 names it and the pick | M4.2b | Engineer; TE (M5) |
| ED-4 Where it applies | B-3.24 | auto | `random_genome`; `CPGenome.init_population` with an SPE first stage that opens `fresh`; the SPE `random` debut; the `mutated` debut | The first three use the even draw (ED-2 holds); the `mutated` debut does not (its genes come from mutation) | M4.2b | Engineer; TE (M5) |
| ED-5 Same random stream | B-3.24 | auto | After the draw, compare the generator's next numbers with those after revision 2's two uniform draws: default problem, a selection, one pickable type (M3.5b Cell 3's check) | Equal | M4.2b | Engineer; TE (M5) |
| ED-6 No extra state | B-3.24 | auto | Run file of a `cp` run | No `draw_types` key, no third gene value | M4.2b | Engineer; TE (M5) |
| ED-7 Old gene untouched | B-3.25 | auto | `cpga` and `specpga` presets | Revision 2's uniform draws; T10 bit identity | M4.2b | Engineer; TE (M5) |
| ED-8 Heuristics in generation 0 | B-3.24 (generation 0 sentence) | auto | Generation-0 designs of `cp` with the checkerboard and periphery on and off, every core | With the rules on, every generation-0 loading meets them (full checker of T§3.4); burned bundles' exposures equal those of the depleted common reference state (no assigned burnup) | M4.2b | Engineer; TE (M5) |
| ED-9 Prototype reproduced | B-3.24 | auto (slow) | `cp` seed 0, 240 default problem | Reported design F_ref 799.425, EFPD 479.6, A 10, B 11 where the product's loadings equal M3.5b's provisional ones; otherwise the build note gives the reason | M4.2b | Engineer; QA reviews the build note |
| ED-10 One pickable type | B-3.26 | auto | One-type selection, `cp` and `cp+spe` | Genes drawn, crossed, written back and recorded; never mutated; the `mutated` debut's draws kept (random stream after the debut equals a two-pickable run's, F-0065); E4 for a first stage that opens only `fresh` | M4.2b | Engineer; TE (M5) |

## 7. M4.2b Gaussian information check (GI-1) and the M4.4 freeze checks (FZ-1 to FZ-6)

### 7.1 GI-1

| Test | Traces to | Kind | Steps / file | Expected | Milestone | Run by |
|---|---|---|---|---|---|---|
| GI-1 Gaussian mutation and the A share | B-3.24 (bias removed), plan v8 risk 3a (closed: 0.472 A at M4.2b), F-0086 item 5; AC-4 | notebook (information, not pass/fail) | `cp` with `cp.mutation = gaussian`, seeds 0 to 4, 240 default problem; share of A among the fresh locations of the reported designs, from `n_fresh_by_type`; `build/calcs/loading_gene_gaussian.md` (C13) | The share is reported. Above 0.7: the Engineer raises a finding to the Team Lead. At M5 I recompute the share from the run files and compare it with the notebook | M4.2b | Engineer; TE (M5 recompute); QA may audit |

### 7.2 Freeze checks (T§8, decision #16)

All run on the frozen toybwr except W-2.0's side of FZ-3a. Nothing runs on toybwr 2.1.0; FZ-2b uses M3.4b's recordings. Records go to `build/notes/M4.4-freeze.md`, `build/calcs/toybwr_identity.md` and `build/calcs/preset_match.md`.

| Test | Traces to | Kind | Steps / file | Expected | Milestone | Run by |
|---|---|---|---|---|---|---|
| FZ-1 Record the toybwr version | B-3.32, B-6.2, B-6.4; AC-3 | manual record | T§8 step 1: `MODEL_VERSION`, `RELEASED_DATA_SHA256`, the three identifiers, toybwr commit, `git diff 576c314 <frozen> -- toybwr`, `fuel.LOADING_KEYS`, `EXTRAPOLATED_KEY`, `toybwr.__file__` | Diff empty; no cap; toybwr imported from the repo's own `toybwr/` | M4.4 | Engineer; QA reviews |
| FZ-2a Extrapolation check | B-4.7, B-3.32, B-6.5; AC-3, AC-4 | auto / notebook | 560 and 764 reference patterns; 20 random-key loadings on 240 under `fresh_types="all"` | Tool flag = `L_extrapolated` = `keff[:, -1] >= k_target`; flagged: `L_efpd >= window_efpd`, `L_extrap_efpd` = `L_efpd − window_efpd` within 1e-6; others `L_extrap_efpd` = 0; `window_efpd` = `n_steps·dE·efpd_per_gwdt` (7 and 11); every loading at or above `cap_2.1` − 1e-6, the 560 and 764 reference patterns above it | M4.4 | Engineer; QA reruns (M5) |
| FZ-2b Row-level check | B-3.32; AC-3 | notebook | First (F-0106): M3.4b's two recordings (`rows210/cpga/`, `rows210/specpga/`) exist and `cmp_rerun220.py` prints "differences: 0" as in Cell R7, with Cell R2's counts (547 calls per preset; 32,110 and 32,250 rows); otherwise both are remade by M3.4b's notebook and the record says which. Then replay M3.4b's 64,360 recorded rows of `cpga` seed 0 and `specpga` seed 0 with `replay_rows_220.py` on the frozen toybwr | Below `cap_2.1` − 1e-6: every 2.1.0 output key bit-identical (digests equal; `model_version` excepted) and `L_extrapolated` = `keff[:, -1] >= k_target`; at the cap: frozen `L_efpd` ≥ `cap_2.1` − 1e-6, flagged; no exception | M4.4 | Engineer; QA reruns one case (M5) |
| FZ-2c At-cap count | B-3.32; AC-3 | notebook | Counting wrapper, seed 0 of `reference`, `cpga`, `afga`, `ssga`, 240 default problem | No evaluation with `L_efpd` ≥ `cap_2.1` − 1e-6; evaluations past the window counted and recorded | M4.4 | Engineer; QA reruns (M5) |
| FZ-3a Identity, four presets | B-3.25, B-3.32, B-4.7, B-6.3; AC-3, AC-8 | auto / notebook | `reference`, `cpga` (old gene), `afga`, `ssga` seed 0 in W-2.0 and on the frozen toybwr | Run files bit-identical except the identifier and fields derived from it (W1, `verified`), `fuel.descriptors`, `fuel.loadings`, `fuel.source` and run-time fields; `fuel.gene` equal; `efpd_extrapolated` and its counts equal (fallback in W-2.0, `L_extrapolated` on the frozen side) | M4.4 | Engineer; TE (M5 rerun) |
| FZ-3b `specpga` by S§9.1 only [D16] | B-3.31, B-3.37, B-5.17; AC-3 | notebook (slow) | `specpga` seeds 0 to 9 on the frozen toybwr against its 10 stored runs by FZ-4's rule (F-0107 option 1) | Recorded as pass or fail, with the number of reported designs with `efpd_extrapolated` true; a fail is reported as toybwr's change and does not stop the freeze; the result decides whether `cp+spe` joins the frozen identifier in `VERIFIED_240_IDS` (then T1.d) | M4.4 | Engineer; QA reruns (M5) |
| FZ-4 Preset match (S§9.1) | B-3.31; AC-3 | notebook (slow) | `reference`, `cpga`, `afga`, `ssga` (after FZ-3a) against stored seeds (10, or 5 for `afga`): Welch t on F_ref, EFPD, cost, PBPR, SDM of the reported designs; a failing figure rerun with seeds 10 to 19 (5 to 14 for `afga`), joined to the first 10, and t recomputed over all the tool's seeds; mean best F_ref at generations 10, 25, 50, 75 within two standard errors (stored SD / sqrt(n)) of the stored mean; the history's `n_feasible` not compared; then T16 | Each preset passes every figure and every generation. As decided (D-0007, F-0107 option 1): the rerun covers the Welch figures only; a generation outside two standard errors fails the preset, with no rerun; the rule applies to all five presets | M4.4 | Engineer; QA reruns (M5); TE (T16 at M5) |
| FZ-5 Freeze commit | B-3.37, B-5.17; AC-3 | manual record | `VERIFIED_240_IDS` updated (four presets after FZ-3a; `cp+spe` only after an FZ-3b pass; never 2.1.0's identifier or one with a selection part); commit hash; clean `git status` of `gatool/`, `ssga/`, `toybwr/` | Recorded; then T1.d; the Team Lead declares the freeze | M4.4 | Engineer; Team Lead |
| FZ-6 After the freeze | B-6.4, B-3.34; AC-6 | notebook | `build/calcs/run_matrix.md` checks every M4.5 run file | Every file carries the frozen commit (no `-dirty`) and the frozen identifier; one identifier per table | M4.5 | Engineer; QA reruns one cell per core |

## 8. Review and notebook checks (C-1 to C-7)

| Check | Traces to | Kind | Steps | Expected | Milestone | Run by |
|---|---|---|---|---|---|---|
| C-1 Run matrix and S§9.2 | B-3.1, B-3.33, B-4.10, B-6.4, B-6.6; AC-6; UC-002 | notebook; TE script at M5 | `build/calcs/run_matrix.md` (C13): 12 × 10 seeds on 240, 560, 764 at defaults (loading gene, even draw); chunk times; extrapolation counts; the S§9.2 checks of T§9.1 on 560 and 764. Full procedure: Section 8.1, C-1.0 to C-1.5 | Section 8.1's pass rule | M4.5 | Engineer; QA reruns one cell per core; TE recomputes every part at M5 |
| C-2 Parameter-set demonstrations | B-3.10, B-3.12, B-3.15, B-3.16, B-4.10; AC-6 | notebook | S§10.3 item 4: `cp+ss+spe` with (a) `fom.pbpr.states = worst`, (b) fresh slice first, (c) `ss.top_k_elite = 3`; (d) both heuristics off for `ref` and `cp`; 10 seeds each, 240 core | Five configurations × 10 seeds complete; each table names its parameter set; W3 on each | M4.5 | Engineer; TE (M5 completeness) |
| C-3 Shortcut register | B-6.8; AC-9 | review | Every row of T§5 against the build notes and `shortcut:` comments in the code (grep) | Each "replace" item is built; each "keep" item has its reason in a build note and a `shortcut:` comment | M5 | QA Reviewer; TE (grep) |
| C-4 General docs | B-4.11; AC-7; all UCs | review | `docs/general/user-guide.md`, `programmers-manual.md` against M4.6's list (every command, option, parameter, error, warning, module; rule 3 worked example; resume; selection; loading gene and generation 0; W7; old gene; W6; extrapolation and accuracy; `specpga`'s verification; import-order rule; F-0100's items); each UC's good outcome can be followed from the user guide | Every item present; Pete's voice, "the developers" | M4.6 (write), M6 (review) | Technical Writer; QA Reviewer; Liaison (voice) |
| C-5 Source listings | B-4.11; AC-7 | auto (script) | One appendix per module, generated from the final code; each cross-reference (appendix, line range) resolved against the listing | Every module has an appendix with line numbers; every cross-reference points at the line range it names | M5, M6 | Technical Writer (generate); TE (check script) |
| C-6 Verification and performance report | B-4.10; AC-6, AC-7; UC-002, UC-005 | review | Report compiles S§10.2 (Tables 16 to 20), the preset match (FZ-3b, FZ-4), the matrix (C-1), the demonstrations (C-2), each table with its parameter set and one identifier; `specpga` with its extrapolated count; glossary appendix | All present; numbers equal the notebooks' | M6 | QA Reviewer; Liaison (walk-through with Pete); TE spot-checks numbers |
| C-7 Delivery | B-6.9; brief constraint | review | PR 18 | One PR with code, tests, results, docs and release notes | M7 | Release Manager; Liaison (sign-off) |

### 8.1 C-1 in full: the run matrix and the S§9.2 checks (T§9.1; F-0099, F-0117)

**Source.** S§9.2 and B-3.33 (pass conditions), T§9.1 (procedure, as approved in v7), T§8 item 3 (after the freeze), F-0117's report lines. The CPGA report's Section 3.1 is the origin of the settling test: there, 3 of 5 CPGA best designs on the 240 core changed F_ref by less than 0.01 over 24 cycles, and every design changed its cycle length by less than 1.3 EFPD.

**Designs checked.** C-1.0 covers all three cores. C-1.1 to C-1.5 cover the 560 and 764 cores only (S§9.2 is "Larger Cores"): 12 valid combinations × seeds 0 to 9 × 2 cores = 240 reported designs, from M4.5's run files on the frozen code and toybwr, with the default `[fom]`.

**Who runs it.** The M4.5 Engineer runs every part in `build/calcs/run_matrix.md`. QA reruns one cell per core. At M5 I recompute every part for all 24 combination-core cells with `tests/gatool/check_s92.py` (slow; written at M5, with docstrings; it reads the run folders and never writes to them), and compare my figures with the notebook's. Where the script needs a callable that T§ does not name, I take the name from the M4.5 notebook or build note and record it in the results file. The re-evaluations are 240 designs at 8 and at 24 cycles, a few minutes per core (T§9.1).

| Check | Traces to | Kind | Steps | Expected (pass rule) | Milestone | Run by |
|---|---|---|---|---|---|---|
| C-1.0 Matrix complete and frozen | B-3.1, B-3.34, B-6.4, B-6.6; AC-6 | notebook; TE script | Count the run files under `results/gatool/<block>/<variant>/` for the 12 combinations on 240, 560 and 764; for each file read `git_commit`, the identifier, the seed and the seed state; read the compare table of each core and the chunk times | 360 complete run files, seeds 0 to 9 for every combination and core; every file carries the frozen commit with no `-dirty` and its core's frozen identifier; one identifier per table (FZ-6); each core's compare table shows the extrapolation counts; chunk times recorded. A missing, partial or dirty file is a defect | M4.5 | Engineer; QA; TE (M5) |
| C-1.1 Decoder rules in every cycle (part 1) | B-3.33, B-3.12, B-3.13; AC-6 | notebook; TE script | For each of the 240 reported designs: (a) read the run file's validity result for every cycle (T§9.1 part 1; see F-0136); (b) independently, apply the full loading-validity checker of T§3.4 to the loading of every cycle (1 to `ga.n_cycles`) of the re-evaluation that C-1.2 step 3 makes | All 240 designs valid in every cycle, by (a) and by (b). Any invalid design, or (a) and (b) disagreeing, is a defect finding citing S§9.2 and B-3.33. The `n_adj_once` pairs are not a validity condition (T§3.4, F-0042) | M4.5 | Engineer; QA; TE (M5) |
| C-1.2 Settling test (part 2) | B-3.33; AC-6 | notebook; TE script | For each of the 240 reported designs: 1. read the reported genome and the resolved configuration from the run file; 2. build the genome plug-in (`RefGenome`, or `CPGenome` with `spe` as in the run; T§3.4) on the core's frozen default model from that configuration, with only `ga.n_cycles` changed; 3. evaluate the genome alone at the run's `ga.n_cycles` (8): **consistency** — its F_ref and EFPD must equal the run file's reported-design values; 4. evaluate it alone at 24 cycles; 5. ΔF = F_ref(24) − F_ref(8), ΔEFPD = EFPD(24) − EFPD(8); 6. record the settling residual at 8 and at 24 cycles and `efpd_extrapolated` at each count | A design is settled when \|ΔF\| < 0.01 and \|ΔEFPD\| < 2 EFPD (strict). **Pass per combination and core:** all 10 seeds consistent and settled. Report per core: one row per combination (settled n of 10, largest \|ΔF\|, largest \|ΔEFPD\|, largest residual at 8 and at 24, pass or fail), then each unsettled seed with ΔF, ΔEFPD, residuals, and a mark where a cycle length is extrapolated. Residuals have no limit. A consistency failure is a defect finding (wrong genome or configuration); that seed is left out and the combination cannot pass until it is resolved | M4.5 | Engineer; QA; TE (M5) |
| C-1.3 Best F_ref above the reference pattern (part 3) | B-3.33; AC-6 | notebook; TE script | 1. Evaluate the core's default-model reference pattern on the frozen toybwr through the same fitness (default `[fom]`, T§6 item 5) and take its F_ref; 2. for each seed, take the history's best F_ref at the last generation (S-Table 17's quantity; with `ss`, the fitness elite's); 3. per combination: mean and SD of the 10 best F_ref, mean margin over the reference pattern, lowest seed's margin, seeds above | **Pass per combination and core:** every seed's best F_ref is strictly above the reference pattern's F_ref | M4.5 | Engineer; QA; TE (M5) |
| C-1.4 Reference-pattern extrapolation lines (part 4, F-0117) | B-3.33, B-3.38, B-4.7; AC-4, AC-6 | notebook; TE script | Per core, beside the reference pattern's F_ref: `L_efpd`, `L_extrapolated`, `window_efpd`, the amount past the window `L_efpd − window_efpd` (equal to `L_extrap_efpd` within 1e-6 EFPD), the same in steps (divided by `m.dE * m.efpd_per_gwdt`, 97.83 EFPD) and its step bin (0–1, 1–2, 2–3, 3–4, 4–6). Per combination: the number of seeds whose reported design has `efpd_extrapolated` true, recounted from the run files. For each combination that fails C-1.3: the reference pattern's F_ref with `L_efpd` replaced by `window_efpd`, and whether the combination's mean and lowest best F_ref clear it | All lines present. Expected on 576c314's toybwr (FZ-1 diff empty), from M3.4b Cell R1: 560 `L_efpd` 1081.68, 396.90 EFPD past (4.06 steps), bin 4–6, `L_extrapolated` true; 764 `L_efpd` 1146.28, 461.49 EFPD past (4.72 steps), bin 4–6, `L_extrapolated` true; a difference above 0.01 EFPD is a calc-notebook finding. The window-end line appears for every C-1.3 failure and nowhere is it used to turn a fail into a pass; its "clears" statement agrees with its numbers. **Information only:** it is not a pass criterion of S§9.2 | M4.5 | Engineer; QA; TE (M5) |
| C-1.5 Generation-0 improvement (part 5) | B-3.33 (S§9.2 last sentence); AC-6, AC-7 | notebook; TE script | Per seed: history's best F_ref at the last generation minus that at generation 0. Per combination and core: mean and SD over the 10 seeds, beside the mean best F_ref at generation 0 and at the last generation | Every history has a generation-0 entry (a missing one is a defect); the 24 cells are reported; a negative improvement is listed by seed. **Report, not a pass criterion** | M4.5 | Engineer; QA; TE (M5) |

**Pass rule for C-1.**
1. **C-1 passes** when: C-1.0 passes; C-1.1 passes; every seed passes C-1.2's consistency step; the lines of C-1.2 to C-1.5 are present for every combination and core; and every figure I recompute at M5 equals the notebook's to the digits the notebook prints. A disagreement between my figures and the notebook's is a calc-notebook finding.
2. **S§9.2 verdict per combination and core** (B-3.33; AC-6's S§9.2 part). *Met* when C-1.1, C-1.2 and C-1.3 pass. *Not met* otherwise. A C-1.1 failure is a defect. A C-1.2 or C-1.3 failure is a result, not a tool defect (T§9.1, "What a failure does"): I check that `run_matrix` reports it as T§9.1 says and that the M4.5 Engineer raised a finding to the Team Lead; if either is missing, I raise a defect finding. `tests/results-M5.md` lists every *not met* cell with that finding and the Team Lead's decision.
3. **F-0128.** C-1.2 and C-1.3 use T§9.1's "every seed" reading. If the Team Lead rules otherwise, the pass rules of C-1.2 and C-1.3 follow the ruling, and I recompute the verdicts from the same figures.

## 9. Traceability: acceptance criteria (brief version 2)

| AC | Tests and checks | Milestones | Run by |
|---|---|---|---|
| AC-1 | T2, T3, T5, T6, T7, T12, T15, T20, T21 to T31, T1.c (E1 for B-6.7) | M4.1, M4.2b, M4.3a, M4.3b, M5 | Engineer; TE |
| AC-2 | T1.a, T1.b, T1.c, T1.d, T11 (E9), T15 (B-5.22), T19 | M4.1c, M4.2a, M4.2b, M4.3a, M4.4, M5 | Engineer; TE |
| AC-3 | FZ-1 to FZ-5, T16 (`specpga` on its own line, F-0097), T10, T1.d | M4.2a, M4.2b, M4.1d, M4.4, M5 | Engineer; QA; Team Lead; TE |
| AC-4 (version 2) | T4, T9a, T9b with ED-1 to ED-10, T14, T15, T18, T31, T32, T33, T1.b, FZ-2a, GI-1 | M4.2a, M4.2b, M4.1d, M4.3a, M4.3b, M4.4, M5 | Engineer; TE |
| AC-5 | T8a, T8b, T1.a (E13 to E16), T24, T37 | M4.2a, M4.2b, M5 | Engineer; TE |
| AC-6 | C-1 (C-1.0 to C-1.5), C-2, FZ-6, T3, T11, T30 | M4.2b, M4.3a, M4.5, M5 | Engineer; QA; TE |
| AC-7 | C-4, C-5, C-6 | M4.6, M5, M6 | Technical Writer; QA; Liaison; TE |
| AC-8 | T17, T10, T36, FZ-3a | every milestone; M4.4; M5 | Engineer; TE |
| AC-9 | C-3, T13, T27, T28, T1.c (B-5.23), T12 | M4.1, M4.3a, M4.3b, M5 | Engineer; QA; TE |

## 10. Traceability: behaviour rows (SPEC-BEH-001 v7)

| Row | Tests and checks | Milestones | Run by |
|---|---|---|---|
| B-2.1 | T21, T22, T15, T1.c (`check`) | M4.3a, M5 | Engineer; TE |
| B-2.2 | T22, T2 | M4.3a, M5 | Engineer; TE |
| B-2.3 | T22 | M5 | TE |
| B-2.4 | T3, T1.a (E8), T24 | M4.2a, M4.2b, M5 | Engineer; TE |
| B-2.5 | T23 | M5 | TE |
| B-2.6 | T23, T2 | M4.3a, M5 | Engineer; TE |
| B-2.7 | T8a, T8b, T22, T1.a | M4.2a, M4.2b, M5 | Engineer; TE |
| B-2.8 | T9a, T1.a (E6), T1.b (W7) | M4.2a, M4.2b | Engineer; TE (M5) |
| B-2.9 | T23, T6 | M4.1, M5 | Engineer; TE |
| B-2.10 | T23, T9b, ED-1 to ED-10 | M4.2b, M5 | Engineer; TE |
| B-3.1 | T3, C-1.0 | M4.2b, M4.5 | Engineer; QA; TE |
| B-3.2 | T21 | M5 | TE |
| B-3.3 | T2, T25 | M4.3a, M5 | Engineer; TE |
| B-3.4 | T25 | M5 | TE |
| B-3.5 | T25, T12 | M4.3a, M5 | Engineer; TE |
| B-3.6 | T7 | M4.3a | Engineer; TE (M5) |
| B-3.7 | T2, T31 | M4.3a, M5 | Engineer; TE |
| B-3.8 | T6, T20 | M4.1, M4.3b | Engineer; TE (M5) |
| B-3.9 | T2 | M4.3a | Engineer; TE (M5) |
| B-3.10 | T2, C-2 (a) | M4.3a, M4.5 | Engineer; TE |
| B-3.11 | T24 | M5 | TE |
| B-3.12 | T5, C-2 (d) | M4.1, M4.5 | Engineer; TE |
| B-3.13 | T5, T27 | M4.1, M5 | Engineer; TE |
| B-3.14 | T8a, T10 | M4.2a | Engineer; TE (M5) |
| B-3.15 | T2, T10, C-2 (c) | M4.2a, M4.3a, M4.5 | Engineer; TE |
| B-3.16 | T3, T12, T26, T1.c (E4), C-2 (b) | M4.2b, M4.3a, M4.5, M5 | Engineer; TE |
| B-3.17 | T9b, T8b, T33 | M4.2b, M5 | Engineer; TE |
| B-3.18 | T4, T33 | M4.2b, M5 | Engineer; TE |
| B-3.19 | T8a, T8b | M4.2a, M4.2b | Engineer; TE (M5) |
| B-3.20 | T8a, T8b, T24 | M4.2a, M4.2b, M5 | Engineer; TE |
| B-3.21 | T8a, T15, T37 | M4.2a, M4.3a, M5 | Engineer; TE |
| B-3.22 | T9a | M4.2a | Engineer; TE (M5) |
| B-3.23 | T9a, T18, T1.b | M4.2a, M4.2b, M4.1d | Engineer; TE (M5) |
| B-3.24 | T9b, ED-1 to ED-9, GI-1 | M4.2b | Engineer; TE (M5) |
| B-3.25 | T9b (ED-7), T10, FZ-3a | M4.2a, M4.2b, M4.4 | Engineer; TE (M5) |
| B-3.26 | T9b (ED-10), T8a | M4.2a, M4.2b | Engineer; TE (M5) |
| B-3.27 | T1.a, T1.b, T1.c | M4.2a, M4.2b, M4.3a | Engineer; TE (M5) |
| B-3.28 | T11 | M4.3a | Engineer; TE (M5) |
| B-3.29 | T30 | M5 | TE |
| B-3.30 | T13 | M4.1, M4.3b | Engineer; TE (M5) |
| B-3.31 | T16, FZ-3b, FZ-4 | M4.4 | Engineer; QA; TE (M5) |
| B-3.32 | FZ-1, FZ-2a, FZ-2b, FZ-2c, FZ-3a | M4.4 | Engineer; QA |
| B-3.33 | C-1.1, C-1.2, C-1.3 (pass conditions); C-1.4, C-1.5 (reported) | M4.5, M5 | Engineer; QA; TE |
| B-3.34 | T11, FZ-6 | M4.3a, M4.5 | Engineer; TE (M5) |
| B-3.35 | T9b (ED-3), T1.b | M4.2b | Engineer; TE (M5) |
| B-3.36 | T1.b (E17, E12 (a)), T9b | M4.2b | Engineer; TE (M5) |
| B-3.37 | T1.b (W1, loading gene), T1.c, T1.d, FZ-3b, FZ-5 | M4.2b, M4.3a, M4.4 | Engineer; Team Lead; TE (M5) |
| B-3.38 | T32, T14 | M4.3b, M5 | Engineer; TE |
| B-4.1 | T31, T9a, T9b | M4.2a, M4.2b, M5 | Engineer; TE |
| B-4.2 | T4, T31 | M4.2b, M5 | Engineer; TE |
| B-4.3 | T30, T11 | M4.3a, M5 | Engineer; TE |
| B-4.4 | T15 | M4.3a, M4.3b | Engineer; TE (M5) |
| B-4.5 | T15 | M4.3a | Engineer; TE (M5) |
| B-4.6 | T29 | M5 | TE |
| B-4.7 | T14, T15, FZ-2a, FZ-3a, FZ-3b (count) | M4.3b, M4.4 | Engineer; TE (M5) |
| B-4.8 | T2, T28 | M4.3a, M5 | Engineer; TE |
| B-4.9 | T1.a, T1.b, T1.c | M4.2a, M4.2b, M4.3a | Engineer; TE (M5) |
| B-4.10 | C-1, C-2, C-6 | M4.5, M6 | Engineer; QA; Liaison; TE |
| B-4.11 | C-4, C-5 | M4.6, M5, M6 | Technical Writer; QA; Liaison; TE |
| B-5.1 E1 | T1.c | M4.3a | Engineer; TE (M5) |
| B-5.2 E2 | T1.c | M4.3a | Engineer; TE (M5) |
| B-5.3 E3 | T1.c | M4.3a | Engineer; TE (M5) |
| B-5.4 E4 | T1.c, T1.b, ED-10 | M4.2b, M4.3a | Engineer; TE (M5) |
| B-5.5 E5 | T1.c | M4.3a | Engineer; TE (M5) |
| B-5.6 E6 | T1.a, T1.c, T9a | M4.2a, M4.3a | Engineer; TE (M5) |
| B-5.7 E7 | T1.c | M4.3a | Engineer; TE (M5) |
| B-5.8 E8 | T1.a | M4.2a | Engineer; TE (M5) |
| B-5.9 E9 | T1.c, T11, T19 | M4.1c, M4.3a | Engineer; TE (M5) |
| B-5.10 E10 | T1.c | M4.3a | Engineer; TE (M5) |
| B-5.11 E11 | T1.c | M4.3a | Engineer; TE (M5) |
| B-5.12 E12 | T1.a ((b), (d), (e)), T1.b ((a)), T9a | M4.2a, M4.2b | Engineer; TE (M5) |
| B-5.13 E13 | T1.a | M4.2a | Engineer; TE (M5) |
| B-5.14 E14 | T1.a | M4.2a | Engineer; TE (M5) |
| B-5.15 E15 | T1.a | M4.2a | Engineer; TE (M5) |
| B-5.16 E16 | T1.a | M4.2a | Engineer; TE (M5) |
| B-5.17 W1 | T1.b, T1.c, T1.d, FZ-5 | M4.2b, M4.3a, M4.4 | Engineer; TE (M5) |
| B-5.18 W2 | T1.c | M4.3a | Engineer; TE (M5) |
| B-5.19 W3 | T1.c, T22, C-2 | M4.3a, M4.5, M5 | Engineer; TE |
| B-5.20 W4 | T1.c | M4.3a | Engineer; TE (M5) |
| B-5.21 W5 | T1.c, T25 | M4.3a, M5 | Engineer; TE |
| B-5.22 compare refusals | T15, T37 | M4.3a, M5 | Engineer; TE |
| B-5.23 unreadable files | T1.c | M4.3a | Engineer; TE (M5) |
| B-5.24 E17 | T1.b, T9b | M4.2b | Engineer; TE (M5) |
| B-5.25 W6 | T1.b, T9b (ED-3) | M4.2b | Engineer; TE (M5) |
| B-5.26 W7 | T1.b, T9a | M4.2b | Engineer; TE (M5) |
| B-6.1 | T34 | M5 | TE |
| B-6.2 | T35, T19, FZ-1 | M4.1c, M4.1d, M4.4, M5 | Engineer; TE |
| B-6.3 | T17, T10, T36, FZ-3a | every milestone; M4.4; M5 | Engineer; TE |
| B-6.4 | T11, T15, T37, FZ-1, FZ-6, C-6 | M4.3a, M4.4, M4.5, M5, M6 | Engineer; QA; TE |
| B-6.5 | T14, T8a, FZ-2a | M4.2a, M4.3b, M4.4 | Engineer; TE (M5) |
| B-6.6 | T11, C-1.0 (chunk times, resume) | M4.3a, M4.5 | Engineer; TE (M5) |
| B-6.7 | T1.c (E1), T21 | M4.3a, M5 | Engineer; TE |
| B-6.8 | C-3 | M5 | QA Reviewer; TE |
| B-6.9 | C-7 | M7 | Release Manager; Liaison |

## 11. Traceability: use cases

| UC | Good outcome and edge cases | Tests and checks | Milestones | Run by |
|---|---|---|---|---|
| UC-001 Run a preset | One command runs 10 seeds, writes run files and a summary with the identifier; forgetting `--workers` (T23 default); a folder with other results (E9) | T10, T16, FZ-3a, FZ-4, T22, T23, T30, T31, T11, T13, T1.c (E9, W4) | M4.2a, M4.3a, M4.4, M5 | Engineer; QA; TE |
| UC-002 Combination on a larger core | Starts, warns W1 (no stored results there), finishes; `spe` without `cp` (E1) | T3, T21, T24, T25, C-1, T1.c (W1 on 560, E1) | M4.2b, M4.3a, M4.5, M5 | Engineer; QA; TE |
| UC-003 Parameters and figures of merit | Uses, records and warns W3; parameter of a concept that is off (E6); asymmetric form on a figure with no limit (E11) | T2, T22, T23, T26, T28, T1.c (E6, E11, W3) | M4.3a, M5 | Engineer; TE |
| UC-004 Choose fuel types | Both genomes load only the chosen types; one count per type; unknown type (E13); selection without the frozen SPE design (E15) | T8a, T8b, T9a, T9b, T31, T33, T1.a (E13, E15), T1.b (E17) | M4.2a, M4.2b, M5 | Engineer; TE |
| UC-005 Compare runs | Table with F_ref, EFPD, cost, PBPR, SDM, per-type counts, thermal-limit block, Welch t, fitness by generation, figure; different identifiers refused | T15, T29, T37, C-6 | M4.3a, M4.3b, M5, M6 | Engineer; QA; TE |
| UC-006 Switch off a heuristic | Valid loadings; W3 (unverified configuration) | T5, T27, T1.c (W3, heuristic off), C-2 (d) | M4.1, M4.5, M5 | Engineer; TE |

## 12. Findings, limits and glossary proposals

1. **Findings.**
   - F-0097 (spec-gap-behaviour, owner customer, minor; **escalated**): how AC-3 is recorded if `specpga` fails S§9.1 on the frozen toybwr. The Team Lead puts it to Pete only if `specpga` fails at the freeze. Until it is settled, T16 records `specpga` on its own line and does not count a fail against the test, and `tests/results-M5.md` reports AC-3 for the four presets and for `specpga` separately. If `specpga` passes, I confirm at M5 that the question is moot and close it.
   - F-0098 (spec-gap-technical, owner team, minor): **closed 2026-12-09.** Technical v7 test 8b names all eight `cp` combinations, and with 8a covers all 12. T8b is unchanged.
   - F-0099 (spec-gap-technical, owner team, minor): **closed 2026-12-09.** Technical v7 Section 9.1 gives the settling procedure and its pass rule, the other two S§9.2 conditions and the generation-0 improvement. C-1 now executes it (Section 8.1).
   - F-0107 (closed by its finder): the Team Lead chose option 1 in D-0007. T16, FZ-3b and FZ-4 state the rule.
   - F-0117 (fixed-pending-confirmation; the Team Lead confirms): its report lines are checked by C-1.4.
   - F-0128 (cited by T§9.1; not among my inputs, so not read): the Team Lead's ruling on "every seed" sets the pass rules of C-1.2 and C-1.3 (Section 8.1, pass rule item 3).
   - **F-0136** (spec-gap-technical, owner team, minor, new): T§9.1 part 1 checks the decoder rules through "the validity record of the run file". No other section of the three layers defines that record, and S§8.2 item 1's run-file contents do not list one. C-1.1 (b) checks the decoder rules independently, so C-1 can run either way; F-0136 asks the Architect to name the run-file key, or to say that part 1 re-applies the checker.
2. **Tolerances and readings I chose.** The Team Lead may change any of them.
   - ED-1's "within sampling scatter" is not quantified in the spec; I set a 4-sigma band per type at N ≥ 10,000 seeded draws.
   - C-1.2's consistency step: T§9.1 says the re-evaluation "must give" the run file's F_ref and EFPD and that both evaluate the design alone, so I require exact equality of the JSON numbers, with no tolerance.
   - C-1.2 and C-1.3 use strict inequalities, as T§9.1 writes them ("< 0.01", "< 2 EFPD", "above").
   - My recomputed C-1 figures must equal the notebook's to the digits it prints.
3. **What I could not check from my inputs.** S§3 fixes the token order but not what happens to another order (T22 records it; not raised as a finding, since no use case depends on it). T25's "both elites kept" is checked through the history's best selection fitness and best appeal, the closest outside view the run file gives. `benchmarks/cpga_convergence_check.py` is not among my inputs: I take `TOL_F` (0.01) and `TOL_EFPD` (2 EFPD) from T§9.1 and T§11; the CPGA report's Section 3.1 agrees on 0.01 in F and shows every 240 design within 1.3 EFPD. I read only the findings given to me, so F-0136 may overlap one I could not see. I ran nothing; no results file exists yet.
4. **Glossary proposals** (for the Writer): *bit-identical*, *Welch's t*, *short configuration*, *frozen toybwr*, *stored results*, *reported design*, as defined in Section 1 item 5. T§13 already proposes *settling test*, *settling residual* and *generation-0 improvement*; my Section 1 definitions follow T§9.1 and should match the Writer's entries.
