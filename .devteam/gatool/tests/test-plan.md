---
id: TEST-PLAN-001
type: test-plan
author_role: test-engineer
milestone: M5.5
version: 8
status: approved
owner: team
inputs: [TEST-PLAN-001 v7, D-0014, F-0236, F-0232, REV-M6-docs v2, TEST-RESULTS-M6 v2, TEST-PLAN-001 v6, D-0013 (with the Team Lead's ruling on my P-10 note), F-0214, F-0215, TEST-RESULTS-M5 v2, TEST-RESULTS-M6 v1, TEST-PLAN-001 v5, D-0012, D-0011 (ruling on F-0177), F-0173, F-0174, F-0177, F-0182, F-0188 (ruling), F-0201 (ruling), F-0213, TEST-RESULTS-M5 v1 (notes 1 and 3), REV-M5, SPEC-TECH-001 v11 (Section 5), SPEC-BEH-001 v8 (B-3.29, B-4.3), docs/gatool/spec.md revision 3 (Section 8.2), TEST-PLAN-001 v4, D-0010, decision #20 (check-in 3), CALC-run_matrix v2, F-0148, F-0167, TEST-PLAN-001 v3, SPEC-TECH-001 v9, D-0009, F-0141, F-0154, F-0155, F-0156, F-0157, F-0158, BRIEF-001 version 2, UC-001, SPEC-REV3-DELTA v8, SPEC-BEH-001 v8, SPEC-TECH-001 v8, PLAN-MS-001 v9, docs/gatool/spec.md rev 2, docs/cpga/report.md, TEST-PLAN-001 v2, BN-M4.4 (with its addendum), BN-M4.5a, D-0008, F-0097, F-0122, F-0128, F-0136]
visible_to: [team-lead, test-engineer, engineer, qa-reviewer, liaison, technical-writer, release-manager]
---
# Test plan: gatool, full scope (version 8, D-0014)

## 0. Changes

### Version 8 (D-0014)

A text change only.  The test engineer changed only the items the dispatch names.  Every other row and procedure is as in version 7.
1. **F-0236.**  P-9 names the backquoted `<path>.py:<n>` form among the references `tests/gatool/check_listings.py` checks.  A reference into a module with a listing resolves inside that listing; a reference into a file of the checkout with no listing (the `tests/gatool/` markers) passes when the line lies within the file, and the script prints the line it read; a missing file or a line past the end is a failure.
2. **F-0232.**  P-9's steps add `python3 .devteam/gatool/docs/appendices/make_listings.py --check`, and the pass rule adds that it exits 0.
3. **Section 12.**  Lines for F-0229, F-0230, F-0232, F-0233, F-0236 and F-0237.

### Version 7 (D-0013)

A text change only. I changed only the items the dispatch names. Every other row and procedure is as in version 6.
1. **F-0215.** P-9's pass rule adds "and the script reports no table or reference as not checked". `tests/gatool/check_listings.py` now reads a table whose line column heading starts with "Lines" (for example "Lines (Appendix J)"), lists every table or reference it cannot read as "not checked", and exits non-zero on any "not checked" entry.
2. **P-10 inputs (the Team Lead's ruling on my P-10 note in results-M6 v1).** P-10 also reads, read only, the stored module folders `results/specpga/`, `results/ssga-bwr/` and `results/afga/` at 981212c, and spec revision 3 at 1673cee (Section 8.5.1 and Table 20).
3. **Section 12.** Lines for F-0214, F-0215, F-0218 to F-0220, F-0222 and F-0223.

### Version 6 (D-0012)

The Team Lead accepts this version as the basis of M5.5 (`status: approved`). It is a text change only. I changed only the items the dispatch names. Every other row and procedure is as in version 5.
1. **F-0177 (T30, the Team Lead's ruling in D-0011).** T30's Expected names the quantities of spec revision 3 Section 8.2 item 1's per-design list that the summary gives, and names the six it does not cover (`F_at_selection`, `mean_snap`, `n_offcore`, `n_poor`, `n_rep_chain`, `n_rep_loop`) as outside B-4.3. T30's test is unchanged: it passes on this reading.
2. **F-0174.** T29 names `test_hardening.py::test_one_pbpr_limit` (register row 1b). T19 names the version assertion of `test_hardening.py::test_version_and_git_flag` (register row 1f). C-3 lists both.
3. **F-0173 (technical v11 Section 5).** P-8 step 2 accepts a "keep" row whose Reason reads "not in product code: no marker".
4. **F-0182.** P-8 step 3 maps register row 4 to the `shortcut:` marker in `tests/gatool/test_validation.py`.
5. **F-0201 (the Team Lead's ruling in D-0012).** The check for `fuel3` names the delivered paths: `git grep -n fuel3 -- gatool ssga toybwr tests benchmarks` finds nothing. The quick-dev bundle `.quickdev/` is the prototype's record and is out of scope (P-8 step 3).
6. **F-0188 (the Team Lead's ruling).** P-9: the module list is unchanged; step 2 gives the full command with the doc paths; the pass rule allows an appendix to hold more than one module, each under its own sub-heading, says that an excerpt is not a listing, and checks a cross-reference that names a function or class against that symbol's span.
7. **Results M5 v1, notes 1 and 3.** UW-5 step 3 reads `results/ssga-bwr`. UW-1 and UW-2 give the times measured at M5 beside the old estimates.
8. **F-0213.** The decision #20 line has one form in this plan, "not met; recorded as Pete decided (decision 20; F-0155 to F-0158, closed)", in every place it appears (Section 0, version 5 item 1; Section 8.1, pass rule item 2; P-5 step 5). Version 5 already used that form everywhere, so no line changed.
9. **Section 12.** Lines for F-0171, F-0173, F-0174, F-0177, F-0182 to F-0188, F-0198, F-0199, F-0201 and F-0210 to F-0213.

### Version 5 (D-0010)

The Team Lead accepts this version as the basis of M5 (`status: approved`). I changed only the three items the dispatch names, and the citation of the technical layer. Every other row and procedure is as in version 4.
1. **Decision #20.** Pete answered check-in 3 with "A: Record it as it is". S§9.2 is recorded as not met on the 560 and 764 cores, with the numbers and the reasons; settling is reported as a measurement, as his CPGA report did; there are no more runs. Section 8.1's pass rule item 2 and P-5 step 5 follow: a cell that C-1.2 or C-1.3 does not pass is recorded as "not met; recorded as Pete decided (decision 20; F-0155 to F-0158, closed)". It is not a test failure, and I raise no finding for it. C-1.1 stays a pass/fail check (a failure is a defect), and C-1.2's consistency step stays a defect check.
2. **Expected C-1 figures.** The notebook I compare with at M5 is `run_matrix` version 2 (Section 8.1, pass rule item 1): all 240 designs consistent, and part 1 a plain "pass" in all 24 cells.
3. **Section 12.** F-0141 is closed (option 1, D-0008b). New lines for F-0148, F-0154, F-0155 to F-0158 and F-0167. Section 1 item 2 cites technical v9 (T§ is SPEC-TECH-001 v9).

### Version 4 (D-0009)

### Version 4 (D-0009)

I changed only the three items the dispatch names. Every other row and procedure is as in version 3.
1. **F-0154 (technical v9 Section 9.1 part 1).** C-1.1 step 1, C-1.2 step 2 and the `check_s92.py` procedure (Section 8.1 "Who runs it"; P-5 step 1) rebuild the CP genome as T§9.1 v9 says: g = `ssga.cpga.Genome(dr, dth, fresh[a], fresh[b], dmax)`, then `g.dec = ssga.cpga.decode(comp.cl, g)`, then `g.dec["converged"]` = the reported design's `express_converged`. The stored genome is not expressed again. The list of callables names `ssga.cpga.decode` in place of `ssga.cpga.express`. F-0154 is closed by its finder, the Engineer, not by me.
2. **F-0141 closed (option 1, D-0008b).** C-1.0 and P-6 (d) drop the word "pending": W4 and the wave's `config.run.seeds` never count against a run file.
3. **Check-in 3 (F-0155 to F-0158, escalated; decision #20 pending).** Section 8.1's pass rule item 2: part 1 (C-1.1) stays a pass/fail check, and a failure is a defect. Until Pete answers check-in 3, M5 reports parts 2 and 3 (C-1.2, C-1.3) as measured and records each cell they do not pass as "escalated to the customer (F-0155 to F-0158)", not as a test failure. P-5 step 5 follows. The pass rule for parts 2 and 3 follows decision #20 when it exists.
4. **No new finding.** F-0175 and F-0176 are not used.

### Version 3 (D-0008)

I checked version 2 against version 8 of the three spec layers (SPEC-TECH-001 v8, SPEC-BEH-001 v8, SPEC-REV3-DELTA v8), plan v9, the freeze record BN-M4.4 with its addendum, and BN-M4.5a. Version 8 makes text fixes only, and the behaviour rows are unchanged (B-2.1 to B-6.9), so every mapping of Sections 9 to 11 stands. The changes are:
1. **F-0097 closed (moot).** `specpga` passed S§9.1 at the freeze (BN-M4.4 step 3 (b): t −0.90 to +0.85; generations +0.10 to −1.43 standard errors; no rerun), and `cp+spe` is listed under the frozen 240 identifier. AC-3 is met for all five presets. T16 now requires all five to pass and gives one AC-3 verdict; T1.d, FZ-3b, FZ-5 and Section 9's AC-3 row follow.
2. **F-0136 closed.** Technical v8 Section 9.1 part 1 gives option 2 as ruled: the checker is applied again through the genome plug-in's `report(g)` (`check_ref` or `check_cp`), and no run-file key is added. v8 also says the run file already stores the checker's result (`valid`, `invalid_reasons` in the reported design), and requires the two to agree. So C-1.1 keeps both branches: (b) re-applies the checker; (a) now compares the re-applied record with the stored fields. C-1.1 and C-1.2 share one `report(g)` call, and the genome is rebuilt as v8 says.
3. **F-0128, option 1 (the Team Lead's ruling).** C-1.2 and C-1.3 require every seed to pass; the conditional in Section 8.1 is gone.
4. **F-0122, option 1.** T10 states that `ssga`'s history selection F (`best_F`, `mean_F`, `app_F`) is compared with the stored `*_F_ss` within 1e-9 absolute, and every other field exactly.
5. **M5 procedures (new Sections 13 and 14).** Every test and check that M5 executes, and every use-case walk (UW-1 to UW-6, new), has numbered steps, its inputs (the M4.5 commit 73bf5bc; `results/gatool/` once committed) and a pass rule. Sections 9 to 11 gain a column naming each row's procedures.
6. **Other v8 and v9 text.** M5 tests the M4.5 commit's code in a detached worktree (Section 3, T35); ED-7 follows delta v8 (the old gene's uniform draw is in `cpga` only; `specpga`'s generation 0 holds the frozen design); C-1 follows M4.5's split (M4.5b runs, M4.5c notebook); T16's run time is BN-M4.4's addendum's; F-0141 (every M4.5 run file carries W4) is noted in C-1.0 and P-6.
7. **No new finding.** F-0150 and F-0151 are not used.

### Version 2 (D-0007)

I checked version 1 against the approved version 7 of the three spec layers (SPEC-TECH-001 v7, SPEC-BEH-001 v7, SPEC-REV3-DELTA v7) and plan v8. The behaviour rows are the same as in version 6 (B-2.1 to B-6.9), so every mapping of Sections 9 to 11 stands. The changes are:
1. **F-0098 closed.** Technical v7 test 8b names all eight `cp` combinations. T8b already tested all eight; its note now says that the technical layer agrees.
2. **F-0099 closed; C-1 in full.** Technical v7 Section 9.1 gives a procedure and a pass rule for every part of S§9.2. Check C-1 is now a full procedure, in the new Section 8.1 (C-1.0 to C-1.5), with F-0117's report lines and an overall pass rule.
3. **F-0107, option 1 (the Team Lead's ruling in D-0007).** The 10-more-seeds rerun covers S§9.1's Welch figures only; the 10 more seeds join the first 10; a generation outside two standard errors fails the preset, with no rerun. T16, FZ-3b and FZ-4 state this rule; FZ-4 is no longer "pending".
4. **F-0097 unchanged.** It is escalated and is put to Pete only if `specpga` fails at the freeze. Until it is settled, T16 keeps `specpga` on its own line, and the results file reports AC-3 for the four presets and for `specpga` separately.
5. **Other v7 text.** The history's `n_feasible` is never compared with the stored runs (T§8 item 6): T10, T16, T18 and FZ-4 say so. FZ-2b starts with the check of M3.4b's recordings (T§8 step 2 (b), F-0106).
6. **New finding F-0136.** T§9.1 part 1 cites "the validity record of the run file", which nothing else defines. C-1.1 checks the decoder rules independently until it is answered.

## 1. How to read this plan

1. This plan maps every acceptance criterion of the brief (BRIEF-001 version 2, AC-1 to AC-9), every behaviour row of the behaviour layer (SPEC-BEH-001 v8, B-2.1 to B-6.9) and every use case (UC-001 to UC-006) to at least one test or check, with the milestone of plan v9 (PLAN-MS-001) in which it is written or run, the role that runs it, and its M5 procedure. Sections 9, 10 and 11 give the three traceability tables; Section 13 gives the M5 procedures.
2. I verify from the outside: each test states what goes in (a configuration, a command, a data file) and what must come out (exit code, message, run file, summary, comparison, notebook cell). Where a test needs a named internal function, I take the name from the technical layer (SPEC-TECH-001 v9, cited as **T§n**) and do not assume anything else about the code.
3. Spec citations: **S§n** is `docs/gatool/spec.md` revision 2; **Δn** is the revision 3 delta, version 8; **B-x.y** is a behaviour row; **[Dn]** is Pete's decision #n as written into those documents; **Tn** in the technical layer's Section 9 table is "technical test n".
4. **Test ids.** `T1` to `T20` are the technical layer's tests (T§9), kept with their numbers so that build notes and this plan use the same names; I split T1 by milestone (T1.a to T1.d). `T21` to `T37` are tests I add to close behaviour rows that T§9 does not reach. `FZ-n` are the M4.4 freeze checks (T§8). `ED-n` are the even first-generation draw's checks inside T9b. `GI-1` is M4.2b's Gaussian information check. `C-n` are review or notebook checks that are not pytest tests. `UW-n` are the use-case walks of M5, and `P-n` the M5 procedures (Section 13).
5. **Terms of art used here.**
   - *Short configuration*: S§8.3 item 3's run: population 10, 3 generations, 2 cycles, SPE debut at generation 2.
   - *Frozen toybwr*: toybwr 2.2.0 at git commit 576c314, as the M4.4 freeze records it (BN-M4.4), imported from the `toybwr/` of the checkout that runs.
   - *M4.5 commit*: 73bf5bc, the freeze commit 88d908d plus record and text changes that move no number (BN-M4.4 addendum, BN-M4.5a); every M4.5 run file carries it, and M5 tests its code.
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
| Test Engineer (me) | Writes T21 to T37 at M5 (the ones marked "TE") and the scripts of C-1 (Section 8.1) and C-5; executes the whole plan at M5 by the procedures of Section 13, against the M4.5 commit's code and the committed `results/gatool/`, and records `tests/results-M5.md` (C11); raises a defect finding for each failure; confirms or reopens findings I am assigned; adds a regression test for each fixed finding assigned to me. |
| QA Reviewer | Reruns notebooks (preset match, run matrix, one cell per core), reviews the shortcut register and documents (C-checks). |
| Team Lead | Declared the freeze (88d908d, D-0008); rules on each S§9.2 failure that M4.5c reports (F-0128 option 1: a failure is a result, and the Team Lead decides whether it goes to Pete) and on F-0141. |
| Technical Writer | Writes the user guide and programmer's manual (M4.6); listings at M5. |
| Liaison | Confirms the documents are in Pete's voice and walks the report through with Pete (M6); logs sign-off (M7). |
| Release Manager | Opens PR 18 with code, tests, results and docs; release notes (M7). |

Unless a row says otherwise, an automated test is "Engineer (its milestone); Test Engineer (M5)".

## 3. Environment and data

1. Python 3.13 with numpy, scipy, matplotlib and pytest from `requirements.txt` only (B-6.1).
2. Short tests run on the repo's toybwr. Tests marked `slow` run at M4.4 and M5 with `GATOOL_SLOW=1`.
3. Data: the three released data files (240, 560, 764); the synthetic three- and four-type files in `tests/gatool/data/` (with descriptors and loadings that pass toybwr's own load checks, T§5 row 4); a toybwr 2.1.0-format data file read by toybwr 2.2.0 (T18); a stub model whose result has no `L_extrapolated` (T14); the stored results under `results/` for the five presets.
4. Toybwr versions: 2.0.0 (dbd6484's `toybwr/`) only inside the worktree W-2.0 (FZ-3a; at M5, P-4); the frozen toybwr 2.2.0 (576c314) for everything else. Nothing at M5 runs on toybwr 2.1.0: T10's `specpga` case is skipped (decision #16), and FZ-2b's 2.1.0 side is M3.4b's recordings.
5. Every run of this plan at M5 uses the M4.5 commit's code (73bf5bc) in a detached worktree at the M5 commit, outside the repo tree, with `toybwr` imported from that worktree (Section 13.1); I record the commits, `toybwr.version.MODEL_VERSION` and the three default-problem identifiers in the results file.

## 4. Automated tests from the technical layer (T1 to T20)

| Test | Traces to | Kind (auto/manual) | Steps / file | Expected | Milestone | Run by |
|---|---|---|---|---|---|---|
| T1.a Validation, fuel and selection codes | B-3.27, B-4.9, B-5.6 (fuel keys, `u235_wt`, `n_gd`), B-5.8, B-5.12 (b), (d), (e), B-5.13 to B-5.16; AC-2, AC-5 | auto | `tests/gatool/`; one case per code, each through `python -m gatool check` and through `gatool.run`: `[fuel.<type>]` with an unknown key, with revision 2's names, for a type not in the data file (E6); a data file toybwr cannot load, one with no reference pattern, one with no checkerboard while the checkerboard is on (E8); a descriptor that differs from the data file's (E12 (b)); with `spe`, a frozen design not in the data file (E12 (d)); a descriptor or loading that is a string, or a negative loading (E12 (e)); `fresh_types` with an unknown type, a type twice, a number (E13), `[]` (E14), `spe.frozen_design` not selected (E15), a selection under a toybwr without selection support (E16, stub) | Each: exit code 2, the code named, E6 names the new keys, E13 lists the defined types, E8 carries toybwr's message; two faults in one configuration are both listed; no seed starts and no file is written | M4.2a | Engineer; TE (M5) |
| T1.b Validation, gene codes | B-3.23, B-3.35 to B-3.37, B-5.4 (one type), B-5.12 (a), B-5.17 (gene clause), B-5.24 to B-5.26; AC-2, AC-4 | auto | loading gene with a data-file type lacking a loading (E12 (a), types named); old gene with a fresh type lacking `enrichment_wt_pct` or `n_gd_rods` (E12 (a)); `cp.fresh_gene = "enrichment_gd"` with `fuel.fresh_types` set (E17); two fresh types with the same two gene values (W6, naming the type never picked and the pick; with `spe`, a named unpickable `spe.frozen_design` named too); a `[fuel.<type>]` loading that differs from the data file's (W7: type, key, both values, "table value used"); a `cp` run with the loading gene on the 240 default problem (W1); one fresh type with an SPE first stage that opens only `fresh` (E4) | Errors: exit code 2, all listed; warnings: the run completes, each warning printed once on the console and stored in every run file; W6 and W7 text holds the named items | M4.2b | Engineer; TE (M5) |
| T1.c Validation, every other code | B-3.27, B-3.37, B-4.9, B-5.1 to B-5.3, B-5.4, B-5.5, B-5.6 (concept off, unknown parameter), B-5.7, B-5.9, B-5.10, B-5.11, B-5.17 to B-5.21, B-5.23, B-6.7; AC-2, AC-9 | auto | One case per code: `spe`, `af+spe`, `ss+spe`, `af+ss+spe` (E1 each); `ref.relax = true` with `cp` (E2); gaussian with `spe` (E3); unusable stage list (E4); explicit `cp.freeze_dmax` with `spe` (E5); `ss.k_mate` with `ss` off and an unknown key (E6); a value out of range per range-checked parameter (E7); a foreign seed by hash, by identifier, and an unreadable seed in the output folder (E9; folder hashed byte for byte before and after); `ss` with no appeal figure (E10); asymmetric form on a figure with no limit (E11); W1 on 560; W2; W3 for a changed parameter, `fom.pbpr.states = worst`, a heuristic off and a selection, but not for the default `spe.frozen_design`; W4 with 4 seeds; W5 both ways; an unreadable config file, a TOML syntax error, an unreadable run folder (exit 2, file named, TOML line and column); W1 and `verified` by T§8 item 4: a W3 change alone gives W3, no W1, `verified` false (F-0048 case); a preset on an identifier in `VERIFIED_240_IDS` is verified, on another identifier warns W1; `check` prints the resolved configuration | As T1.a; for E9 the folder hash is unchanged; each warning appears exactly once on the console through the CLI and through `gatool.run` (F-0027) and in every run file | M4.3a | Engineer; TE (M5) |
| T1.d Validation after the freeze | B-3.37, B-5.17; AC-2, AC-3 | auto | With `VERIFIED_240_IDS` as the freeze commit 88d908d sets it (unchanged in 73bf5bc): `reference`, `cpga`, `afga`, `ssga` and `specpga` on the frozen 240 identifier; `--preset cpga --set cp.fresh_gene=loading`; `cp` with the loading gene on any identifier | The five presets: no W1, `verified` true (FZ-3b passed, so `cp+spe` is listed for the frozen identifier; BN-M4.4 step 5). `cpga` with the loading gene: W3 and W1. `cp` with the loading gene: W1 on every identifier. The built test also keeps decision #16's other branch as a guard, with a patched entry without `cp+spe` (`specpga` warns W1; `cpga` still verified) | M4.4 | Engineer; TE (M5) |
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
| T10 Preset identity | B-3.14 (default draws), B-3.25, B-6.3; AC-3, AC-8 | auto (slow) | `ref`, `ss`, `af`, `cpga` (old gene) seeds 0 and 1 against the stored seeds; `specpga`'s case (old gene) | Bit-identical in every compared field, the history's `n_feasible` left out (T§8 item 6). The history is compared generation by generation: every paired field exactly, **except `ssga`'s selection F**: gatool's `best_F`, `mean_F` and `app_F` against the stored `best_F_ss`, `mean_F_ss` and `app_F_ss` within 1e-9 absolute (F-0122 option 1, D-0008; T§9 test 10, v8: the SSGA module's order of terms, up to 2 ulp near F = 800, changes no selection; the test's `shortcut:` comment names F-0122). The reported and fittest designs, their genomes and `F_ss`, and `n_eval` exactly. [D16] The `specpga` case is skipped on toybwr 2.2.0 with a reason naming decision #16 (it holds on 2.1.0 only); at M5 that skip is the expected result | M4.2a, M4.2b, M4.1d, M4.3b | Engineer; TE (M5) |
| T11 Resume | B-3.28, B-3.34, B-4.3 (times), B-5.9, B-6.4, B-6.6; AC-6, AC-2 | auto | Stop after k seeds and rerun; each of the five seed states, including partial (a) and (b); E9 foreign (hash; identifier) and unreadable; a resume after a commit | Files equal an unbroken run's except Δ7.1 item 9's fields; complete seeds skipped with one printed line each; partial rerun; E9 leaves the folder byte-for-byte unchanged; summary carries the wall time of the last command (labelled) and the total compute time; each run file carries its own commit; no warning on the code change | M4.3a | Engineer; TE (M5) |
| T12 Untried options | B-3.5, B-3.16; AC-1, AC-9 | auto | `n_elite = 3`, `debut_parent = both`, `debut_mode = random`, `cp.mutation = gaussian`, each the short configuration | Each completes, exit 0 | M4.3a | Engineer; TE (M5) |
| T13 Worker failure | B-3.30; AC-9 | auto | A seed made to raise (from M4.3b with `gatool._NUMPY_FIRST = False` to force fork) | Its `run_seed<k>.error.txt` holds the traceback; other seeds complete; summary over complete seeds; exit code 1 naming the failed seed; the same command reruns and completes it | M4.1, M4.3b | Engineer; TE (M5) |
| T14 Extrapolation flags | B-3.38, B-4.7, B-6.5; AC-4 | auto | 560 reference pattern, loadings past the window, a stub with no `L_extrapolated`, a modified data file with other `n_steps` | Flag equals `L_extrapolated`; on the stub equals `keff[:, -1] >= k_target` (true at or above, false below); never null; summary and compare counts follow; `L_extrap_efpd` = `L_efpd − window_efpd` within 1e-6 EFPD where flagged, 0 elsewhere; `window_efpd` follows `n_steps` and `dE` (7, 11, other); no cap key or count | M4.3b | Engineer; TE (M5) |
| T15 Compare | B-2.1, B-3.21, B-4.4, B-4.5, B-4.7 (counts), B-5.22, B-6.4; AC-1, AC-2, AC-4 | auto | Per-type columns; stored A and B reader (`n_fresh_by_type` or `n_<Name>` summing to `n_fresh`); a stored row whose counts do not sum; mixed identifiers; figure; W3 marks; extrapolation counts and marks (M4.3b) | Table in the form of `results/specpga/comparison/comparison.txt`; bad sums and mixed identifiers: exit 2 naming them; figure written (skipped with a message only without matplotlib) | M4.3a, M4.3b | Engineer; TE (M5) |
| T16 Presets, S§9.1 | B-3.31, B-3.37; AC-3 | auto (slow) | `tests/gatool/test_preset_match.py`: the five presets on the frozen toybwr against the stored seeds by T§8 step 4 as decided (D-0007, F-0107 option 1; FZ-4) and step 3 (b) (FZ-3b): Welch \|t\| < 2.1 on F_ref, EFPD, cost, PBPR and SDM of the reported designs; a failing figure is rerun with seeds 10 to 19 (5 to 14 for `afga`), which join the first 10, and its t is computed again over all the tool's seeds; the mean best F_ref at generations 10, 25, 50 and 75 within two standard errors of the stored mean (stored SD / sqrt(number of stored seeds)), with no rerun; the history's `n_feasible` is not used | All five presets pass every figure and every generation; a generation outside the band fails that preset. `specpga` passed at the freeze (BN-M4.4 step 3 (b)), so F-0097 is closed: `tests/results-M5.md` gives one AC-3 verdict for all five presets, and the test checks that `VERIFIED_240_IDS` lists `cp+spe` for the frozen identifier. `specpga`'s line still gives the rerun seeds used, if any, and the number of reported designs with `efpd_extrapolated` true (decision #16). At M5 the code and toybwr are the freeze's, so the printed figures must also equal BN-M4.4's (P-2) | M4.4 | Engineer; QA (rerun, M5); TE (M5) |
| T17 Repo tests | B-6.3; AC-8 | auto | `pytest tests/` excluding `tests/gatool/`; `git diff <base> -- tests/` outside `tests/gatool/` | Every existing test passes; existing tests unchanged | every milestone | Engineer; TE (M5) |
| T18 toybwr 2.2.0 interface | B-3.23, B-4.7; AC-4 | auto | T§9 row 18's touchpoints; a 2.1.0-format data file under 2.2.0 | `fuel_loadings()` gives both loading keys for every type of each released file, with and without a selection, equal to the records; `L_extrapolated`, `L_extrap_efpd` present; no cap; the 2.1.0-format file gives no loadings and runs `ref` and `cp` on the old gene, and `cp` with the loading gene only with a full table; default `cpga` seed 0 equals the stored run, the history's `n_feasible` left out (T§8 item 6) | M4.1d | Engineer; TE (M5) |
| T19 Folders and the dirty flag | B-5.9, B-6.2; AC-2 | auto (built) | A folder name with `[`; a change under `toybwr/` in a temporary copy; the version assertion of `test_hardening.py::test_version_and_git_flag` (register row 1f, T§5; F-0174) | E9, summary and compare work; folder unchanged byte for byte; `git_commit` marked `-dirty`; `gatool.__version__` is `1.0.0.dev0` | M4.1c | Engineer (built); TE (M5) |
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
| T29 PBPR-limit block | B-4.6; AC-1; UC-002, UC-005 | auto | A configuration of several seeds; summary and compare; `test_hardening.py::test_one_pbpr_limit` (one PBPR limit, `fom.PBPR_LIMIT`, used by the runner and compare: register row 1b, T§5; F-0174) | `runner.PBPR_LIMIT`, `fom.PBPR_LIMIT` and `compare.PBPR_LIMIT` are one constant, equal to 1.0. Count of reported designs over the PBPR limit in any state up to the target, the largest PBPR and the mean F_ref of those within the limit equal values recomputed from the run files | M5 | TE |
| T30 Summary | B-3.29, B-4.3; AC-1, AC-4, AC-6; UC-001 | auto | Seeds 0 to 2, then seeds 3 to 4 added to the same folder | `summary.json` and `.txt` give mean and standard deviation over all five complete seeds of each quantity of the per-design list of spec revision 3, Section 8.2 item 1, that the summary gives: the selection fitness `F` (with `ss`, also the appeal), F_ref (also the fittest design's), the figures of merit and terms (`f_eoc`, `f_cost`, `f_k`, `f_pbpr`, `f_sdm`), PBPR, SDM, EFPD (`L_efpd`), cost, the fresh count and one count statistic per fresh type (`n_fresh_<type>`), the once- and twice-burned counts, and the settling residual (`resid_max`, `resid_mean`); the cycle-length flag as the count of extrapolated designs; the PBPR count; the two times labelled. Every statistic the summary gives equals the value recomputed from the run files. The six other numbers of the reported design (`F_at_selection`, `mean_snap`, `n_offcore`, `n_poor`, `n_rep_chain`, `n_rep_loop`: the GA's batch fitness and the CP decoder's diagnostics) are outside B-4.3, and the summary need not give them (the Team Lead's ruling in D-0011; F-0177) | M5 | TE |
| T31 Run-file content | B-3.7, B-4.1, B-4.2; AC-1, AC-4; UC-001, UC-004 | auto | One short run per genome, one with a selection | Every S§8.2 item 1 key present; F_ref on every recorded design; fuel data with sources; with `cp` the gene in use with names and bounds, the genome's fresh part under the gene's two names; `n_fresh_by_type` as T4 | M5 | TE |
| T32 Fitness uses the cycle length unchanged | B-3.38; AC-4; UC-002, UC-005 | auto | 560 reference pattern on the frozen toybwr | `eoc` = `L_efpd` / target, the reported EFPD equals `L_efpd`, F_ref recomputed with the extrapolated `L_efpd`; no figure varies with toybwr's shortfall | M5 | TE |
| T33 No hard-coded type names | B-3.18; AC-4; UC-004 | auto | A synthetic data file whose fresh types have names other than A and B, with loadings; the 12 combinations short | Every combination runs; counts per type use the file's names; the default frozen design is the file's first pickable type | M5 | TE |
| T34 Packages | B-6.1; brief constraint | auto | `git diff <base> -- requirements.txt`; import scan of `gatool/` | No change; nothing imported outside the standard library and the four packages | M5 | TE |
| T35 toybwr untouched | B-6.2; brief constraint | auto | `git diff 576c314 73bf5bc -- toybwr` and `git diff 576c314 <M5 commit> -- toybwr` (read-only; P-3) | Empty (also recorded by M4.1d and FZ-1) | M4.1d, M4.4, M5 | Engineer; TE (M5) |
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
| ED-7 Old gene untouched | B-3.25 | auto | `cpga` and `specpga` presets | `cpga` (fresh genes open) draws its two old-gene values uniformly in generation 0, as revision 2 does; `specpga`'s generation 0 holds the frozen design, as for `cp+spe` (Δ3.4 item 2, delta v8; F-0111); neither uses the even draw; T10 bit identity for `cpga` | M4.2b | Engineer; TE (M5) |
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
| FZ-3b `specpga` by S§9.1 only [D16] | B-3.31, B-3.37, B-5.17; AC-3 | notebook (slow) | `specpga` seeds 0 to 9 on the frozen toybwr against its 10 stored runs by FZ-4's rule (F-0107 option 1) | Recorded as pass or fail, with the number of reported designs with `efpd_extrapolated` true; a fail is reported as toybwr's change and does not stop the freeze; the result decides whether `cp+spe` joins the frozen identifier in `VERIFIED_240_IDS` (then T1.d). **Recorded at M4.4: pass** (t −0.90 to +0.85; generations +0.10 to −1.43 SE; no rerun; 9 of 10 reported designs extrapolated; BN-M4.4), so `cp+spe` joined | M4.4 | Engineer; QA reruns (M5) |
| FZ-4 Preset match (S§9.1) | B-3.31; AC-3 | notebook (slow) | `reference`, `cpga`, `afga`, `ssga` (after FZ-3a) against stored seeds (10, or 5 for `afga`): Welch t on F_ref, EFPD, cost, PBPR, SDM of the reported designs; a failing figure rerun with seeds 10 to 19 (5 to 14 for `afga`), joined to the first 10, and t recomputed over all the tool's seeds; mean best F_ref at generations 10, 25, 50, 75 within two standard errors (stored SD / sqrt(n)) of the stored mean; the history's `n_feasible` not compared; then T16 | Each preset passes every figure and every generation. As decided (D-0007, F-0107 option 1): the rerun covers the Welch figures only; a generation outside two standard errors fails the preset, with no rerun; the rule applies to all five presets | M4.4 | Engineer; QA reruns (M5); TE (T16 at M5) |
| FZ-5 Freeze commit | B-3.37, B-5.17; AC-3 | manual record | `VERIFIED_240_IDS` updated (four presets after FZ-3a; `cp+spe` only after an FZ-3b pass; never 2.1.0's identifier or one with a selection part); commit hash; clean `git status` of `gatool/`, `ssga/`, `toybwr/` | Recorded; then T1.d; the Team Lead declares the freeze. **Recorded:** 88d908d; the frozen 240 identifier with `ref`, `cp`, `af`, `ss`, `cp+spe`; clean status; the freeze stands (D-0008). The M4.5 commit 73bf5bc moves no number (BN-M4.4 addendum) | M4.4 | Engineer; Team Lead |
| FZ-6 After the freeze | B-6.4, B-3.34; AC-6 | notebook | `build/calcs/run_matrix.md` checks every M4.5 run file | Every file carries the M4.5 commit 73bf5bc (no `-dirty`; T§8 item 3) and the frozen identifier; one identifier per table | M4.5 | Engineer; QA reruns one cell per core |

## 8. Review and notebook checks (C-1 to C-7)

| Check | Traces to | Kind | Steps | Expected | Milestone | Run by |
|---|---|---|---|---|---|---|
| C-1 Run matrix and S§9.2 | B-3.1, B-3.33, B-4.10, B-6.4, B-6.6; AC-6; UC-002 | notebook; TE script at M5 | `build/calcs/run_matrix.md` (C13): 12 × 10 seeds on 240, 560, 764 at defaults (loading gene, even draw); chunk times; extrapolation counts; the S§9.2 checks of T§9.1 on 560 and 764. Full procedure: Section 8.1, C-1.0 to C-1.5; at M5, P-5 | Section 8.1's pass rule | M4.5b (runs), M4.5c (notebook) | Engineer; QA reruns one cell per core; TE recomputes every part at M5 |
| C-2 Parameter-set demonstrations | B-3.10, B-3.12, B-3.15, B-3.16, B-4.10; AC-6 | notebook | S§10.3 item 4: `cp+ss+spe` with (a) `fom.pbpr.states = worst`, (b) fresh slice first, (c) `ss.top_k_elite = 3`; (d) both heuristics off for `ref` and `cp`; 10 seeds each, 240 core | Five configurations × 10 seeds complete; each table names its parameter set; W3 on each | M4.5 | Engineer; TE (M5 completeness) |
| C-3 Shortcut register | B-6.8; AC-9 | review | Every row of T§5 against the build notes and `shortcut:` comments in the code (grep); the "replace" rows 1b and 1f are checked by `test_hardening.py::test_one_pbpr_limit` (T29) and the version assertion of `test_hardening.py::test_version_and_git_flag` (T19) (F-0174) | Each "replace" item is built; each "keep" item has its reason in a build note and a `shortcut:` comment | M5 | QA Reviewer; TE (grep) |
| C-4 General docs | B-4.11; AC-7; all UCs | review | `docs/general/user-guide.md`, `programmers-manual.md` against M4.6's list (every command, option, parameter, error, warning, module; rule 3 worked example; resume; selection; loading gene and generation 0; W7; old gene; W6; extrapolation and accuracy; `specpga`'s verification; import-order rule; F-0100's items); each UC's good outcome can be followed from the user guide | Every item present; Pete's voice, "the developers" | M4.6 (write), M6 (review) | Technical Writer; QA Reviewer; Liaison (voice) |
| C-5 Source listings | B-4.11; AC-7 | auto (script) | One appendix per module, generated from the final code; each cross-reference (appendix, line range) resolved against the listing | Every module has an appendix with line numbers; every cross-reference points at the line range it names | M5, M6 | Technical Writer (generate); TE (check script) |
| C-6 Verification and performance report | B-4.10; AC-6, AC-7; UC-002, UC-005 | review | Report compiles S§10.2 (Tables 16 to 20), the preset match (FZ-3b, FZ-4), the matrix (C-1), the demonstrations (C-2), each table with its parameter set and one identifier; `specpga` with its extrapolated count; glossary appendix | All present; numbers equal the notebooks' | M6 | QA Reviewer; Liaison (walk-through with Pete); TE spot-checks numbers |
| C-7 Delivery | B-6.9; brief constraint | review | PR 18 | One PR with code, tests, results, docs and release notes | M7 | Release Manager; Liaison (sign-off) |

### 8.1 C-1 in full: the run matrix and the S§9.2 checks (T§9.1; F-0099, F-0117)

**Source.** S§9.2 and B-3.33 (pass conditions), T§9.1 (procedure, v9, with the Team Lead's rulings on F-0128 and F-0136, the genome rebuild of F-0154 and the check-in 3 line), T§8 item 3 (after the freeze), F-0117's report lines. The CPGA report's Section 3.1 is the origin of the settling test: there, 3 of 5 CPGA best designs on the 240 core changed F_ref by less than 0.01 over 24 cycles, and every design changed its cycle length by less than 1.3 EFPD.

**Designs checked.** C-1.0 covers all three cores. C-1.1 to C-1.5 cover the 560 and 764 cores only (S§9.2 is "Larger Cores"): 12 valid combinations × seeds 0 to 9 × 2 cores = 240 reported designs, from M4.5's run files on the frozen code and toybwr, with the default `[fom]`.

**Who runs it.** M4.5b runs the matrix in the M4.5 worktree; the M4.5c Engineer runs every part in `build/calcs/run_matrix.md` and commits `results/gatool/`. QA reruns one cell per core (REV-M4.5). At M5 I recompute every part for all 24 combination-core cells with `tests/gatool/check_s92.py` (procedure P-5; slow; with docstrings; it reads the run folders and never writes to them), and compare my figures with the notebook's. T§9.1 v9 names every callable I need (`report(g)` of `RefGenome` or `CPGenome`, `check_ref`, `check_cp`, `ssga.reference_ga.Genome`, `ssga.cpga.Genome`, `ssga.cpga.decode`). The script rebuilds every genome as C-1.1 step 1 says (F-0154). The re-evaluations are 120 designs per core at 8 and at 24 cycles, a few minutes per core (T§9.1).

| Check | Traces to | Kind | Steps | Expected (pass rule) | Milestone | Run by |
|---|---|---|---|---|---|---|
| C-1.0 Matrix complete and frozen | B-3.1, B-3.34, B-6.4, B-6.6; AC-6 | notebook; TE script | Count the run files under `results/gatool/<block>/<variant>/` for the 12 combinations on 240, 560 and 764; for each file read `git_commit`, the identifier, the seed and the seed state; read the compare table of each core and the chunk times | 360 complete run files, seeds 0 to 9 for every combination and core; every file carries the frozen commit with no `-dirty` and its core's frozen identifier; one identifier per table (FZ-6); each core's compare table shows the extrapolation counts; chunk times recorded. A file's seed is read from the file name and its history, not from `config.run.seeds`, which holds its wave's seeds; W4 does not count against a file (F-0141, closed: the Team Lead's ruling, option 1, D-0008b). A missing, partial or dirty file is a defect | M4.5c | Engineer; QA; TE (M5) |
| C-1.1 Decoder rules in every cycle (part 1; F-0136 option 2) | B-3.33, B-3.12, B-3.13; AC-6 | notebook; TE script | For each of the 240 reported designs: 1. rebuild g from the run file's `reported.genome` as T§9.1 says: `ssga.reference_ga.Genome(batch3, ftype, perm1, perm2)`, or, for the CP genome, g = `ssga.cpga.Genome(dr, dth, fresh[a], fresh[b], dmax)`, then `g.dec = ssga.cpga.decode(comp.cl, g)`, then `g.dec["converged"]` = the reported design's `express_converged` (T§9.1 v9, F-0154: the stored genome is not expressed again), with a and b the two names of `fuel.gene["names"]` and `comp` C-1.2's `CPGenome`; 2. call `report(g)` on C-1.2's plug-in at the run's `ga.n_cycles` (`RefGenome.report` or `CPGenome.report`): it evaluates g alone with `keep_loadings=True` and applies `check_ref` to every cycle, or `check_cp` to the decoded map and to cycles 2 to `ga.n_cycles` (cycle 1 is the reference state, Δ2.3 item 2); 3. (b) read the record's `invalid_reasons`; (a) compare the record's `valid` and `invalid_reasons` with the two fields stored in the run file's reported design. The same call gives C-1.2 step 3's result | All 240 designs: (b) `invalid_reasons` empty and `valid` true, and (a) equal to the stored fields. An invalid design is a defect finding citing S§9.2 and B-3.33 (T§9.1: a failure of part 1 is a defect). A difference in (a) is handled like C-1.2's consistency failure: a defect finding, and the seed is left out until it is resolved. The `n_adj_once` pairs are not a validity condition (T§3.4, F-0042) | M4.5c | Engineer; QA; TE (M5) |
| C-1.2 Settling test (part 2) | B-3.33; AC-6 | notebook; TE script | For each of the 240 reported designs: 1. read the reported genome and the resolved configuration from the run file; 2. build the genome plug-in (`RefGenome`, or `CPGenome` with `spe` as in the run; T§3.4) on the core's frozen default model from that configuration, with the run's `ga.n_cycles` (8), and rebuild g as in C-1.1 step 1 (T§9.1 v9, F-0154); 3. evaluate g alone at 8 cycles through C-1.1's `report(g)` call: **consistency** — its F_ref and EFPD must equal the run file's reported-design values; 4. build a second plug-in with only `ga.n_cycles` changed to 24 and evaluate g alone on it (as `benchmarks/cpga_convergence_check.py` does with `evaluate_population(..., n)`); 5. ΔF = F_ref(24) − F_ref(8), ΔEFPD = EFPD(24) − EFPD(8); 6. record the settling residual at 8 and at 24 cycles and `efpd_extrapolated` at each count | A design is settled when \|ΔF\| < 0.01 and \|ΔEFPD\| < 2 EFPD (strict). **Pass per combination and core:** all 10 seeds consistent and settled (F-0128 option 1). Report per core: one row per combination (settled n of 10, largest \|ΔF\|, largest \|ΔEFPD\|, largest residual at 8 and at 24, pass or fail), then each unsettled seed with ΔF, ΔEFPD, residuals, and a mark where a cycle length is extrapolated. Residuals have no limit. A consistency failure is a defect finding (wrong genome or configuration); that seed is left out and the combination cannot pass until it is resolved | M4.5c | Engineer; QA; TE (M5) |
| C-1.3 Best F_ref above the reference pattern (part 3) | B-3.33; AC-6 | notebook; TE script | 1. Evaluate the core's default-model reference pattern on the frozen toybwr through the same fitness (default `[fom]`, T§6 item 5) and take its F_ref; 2. for each seed, take the history's best F_ref at the last generation (S-Table 17's quantity; with `ss`, the fitness elite's); 3. per combination: mean and SD of the 10 best F_ref, mean margin over the reference pattern, lowest seed's margin, seeds above | **Pass per combination and core:** every seed's best F_ref is strictly above the reference pattern's F_ref (F-0128 option 1) | M4.5c | Engineer; QA; TE (M5) |
| C-1.4 Reference-pattern extrapolation lines (part 4, F-0117) | B-3.33, B-3.38, B-4.7; AC-4, AC-6 | notebook; TE script | Per core, beside the reference pattern's F_ref: `L_efpd`, `L_extrapolated`, `window_efpd`, the amount past the window `L_efpd − window_efpd` (equal to `L_extrap_efpd` within 1e-6 EFPD), the same in steps (divided by `m.dE * m.efpd_per_gwdt`, 97.83 EFPD) and its step bin (0–1, 1–2, 2–3, 3–4, 4–6). Per combination: the number of seeds whose reported design has `efpd_extrapolated` true, recounted from the run files. For each combination that fails C-1.3: the reference pattern's F_ref with `L_efpd` replaced by `window_efpd`, and whether the combination's mean and lowest best F_ref clear it | All lines present. Expected on 576c314's toybwr (FZ-1 diff empty), from M3.4b Cell R1: 560 `L_efpd` 1081.68, 396.90 EFPD past (4.06 steps), bin 4–6, `L_extrapolated` true; 764 `L_efpd` 1146.28, 461.49 EFPD past (4.72 steps), bin 4–6, `L_extrapolated` true; a difference above 0.01 EFPD is a calc-notebook finding. The window-end line appears for every C-1.3 failure and nowhere is it used to turn a fail into a pass; its "clears" statement agrees with its numbers. **Information only:** it is not a pass criterion of S§9.2 | M4.5c | Engineer; QA; TE (M5) |
| C-1.5 Generation-0 improvement (part 5) | B-3.33 (S§9.2 last sentence); AC-6, AC-7 | notebook; TE script | Per seed: history's best F_ref at the last generation minus that at generation 0. Per combination and core: mean and SD over the 10 seeds, beside the mean best F_ref at generation 0 and at the last generation | Every history has a generation-0 entry (a missing one is a defect); the 24 cells are reported; a negative improvement is listed by seed. **Report, not a pass criterion** | M4.5c | Engineer; QA; TE (M5) |

**Pass rule for C-1.**
1. **C-1 passes** when: C-1.0 passes; C-1.1 passes; every seed passes C-1.2's consistency step; the lines of C-1.2 to C-1.5 are present for every combination and core; and every figure I recompute at M5 equals the notebook's to the digits the notebook prints. A disagreement between my figures and the notebook's is a calc-notebook finding. The notebook is `run_matrix` version 2, so the expected C-1 figures are its figures: all 240 designs consistent, and part 1 a plain "pass" in all 24 cells.
2. **S§9.2 verdict per combination and core** (B-3.33; AC-6's S§9.2 part).
   - **Part 1 (C-1.1) is a pass/fail check.** A failure is a defect finding citing S§9.2 and B-3.33, and the cell is *not met*.
   - **Parts 2 and 3 (C-1.2, C-1.3): decision #20.** The M4.5 results of parts 2 and 3 on 560 and 764 went to Pete at check-in 3 (F-0155 to F-0158). He chose "A: Record it as it is" (decision #20): S§9.2 is recorded as not met on the 560 and 764 cores, with the numbers and the reasons; settling is reported as a measurement, as his CPGA report did; there are no more runs. So M5 reports parts 2 and 3 as measured, with every line of C-1.2 and C-1.3 and each combination's result under item 3's reading. A cell that C-1.2 or C-1.3 does not pass is recorded as "not met; recorded as Pete decided (decision 20; F-0155 to F-0158, closed)". It is not a test failure, and I raise no finding for it. I still check that `run_matrix` reports it as T§9.1 says and that one of F-0155 to F-0158 covers it; if either is missing, I raise a defect finding. A C-1.2 consistency failure stays a defect (item 1).
   - *Met* when C-1.1, C-1.2 and C-1.3 pass. `tests/results-M5.md` lists every *not met* cell: with its defect finding where C-1.1 or C-1.2's consistency step fails, and otherwise with the decision #20 line above and the finding of F-0155 to F-0158 that covers it.
3. **F-0128 (closed; option 1, the Team Lead's ruling in D-0008, cited in T§9.1 v8).** C-1.2 and C-1.3 pass a combination on a core only when every one of its 10 seeds passes. The other readings (a mean over the seeds; settling as a reported measurement) are Pete's, and would change these pass rules only through a new decision.

## 9. Traceability: acceptance criteria (brief version 2)

| AC | Tests and checks | Milestones | Run by | M5 procedure (Section 13) |
|---|---|---|---|---|
| AC-1 | T2, T3, T5, T6, T7, T12, T15, T20, T21 to T31, T1.c (E1 for B-6.7) | M4.1, M4.2b, M4.3a, M4.3b, M5 | Engineer; TE | P-1 |
| AC-2 | T1.a, T1.b, T1.c, T1.d, T11 (E9), T15 (B-5.22), T19 | M4.1c, M4.2a, M4.2b, M4.3a, M4.4, M5 | Engineer; TE | P-1 |
| AC-3 | FZ-1 to FZ-5, T16 (all five presets; F-0097 closed), T10, T1.d | M4.2a, M4.2b, M4.1d, M4.4, M5 | Engineer; QA; Team Lead; TE | P-1, P-2, P-3, P-4, P-12 |
| AC-4 (version 2) | T4, T9a, T9b with ED-1 to ED-10, T14, T15, T18, T31, T32, T33, T1.b, FZ-2a, GI-1 | M4.2a, M4.2b, M4.1d, M4.3a, M4.3b, M4.4, M5 | Engineer; TE | P-1, P-7, P-12 |
| AC-5 | T8a, T8b, T1.a (E13 to E16), T24, T37 | M4.2a, M4.2b, M5 | Engineer; TE | P-1 |
| AC-6 | C-1 (C-1.0 to C-1.5), C-2, FZ-6, T3, T11, T30 | M4.2b, M4.3a, M4.5, M5 | Engineer; QA; TE | P-1, P-5, P-6 |
| AC-7 | C-4, C-5, C-6 | M4.6, M5, M6 | Technical Writer; QA; Liaison; TE | P-9, P-10 (M6), P-11, P-13 (M6) |
| AC-8 | T17, T10, T36, FZ-3a | every milestone; M4.4; M5 | Engineer; TE | P-1, P-3, P-4 |
| AC-9 | C-3, T13, T27, T28, T1.c (B-5.23), T12 | M4.1, M4.3a, M4.3b, M5 | Engineer; QA; TE | P-1, P-8 |

## 10. Traceability: behaviour rows (SPEC-BEH-001 v8)

| Row | Tests and checks | Milestones | Run by | M5 procedure (Section 13) |
|---|---|---|---|---|
| B-2.1 | T21, T22, T15, T1.c (`check`) | M4.3a, M5 | Engineer; TE | P-1 |
| B-2.2 | T22, T2 | M4.3a, M5 | Engineer; TE | P-1 |
| B-2.3 | T22 | M5 | TE | P-1 |
| B-2.4 | T3, T1.a (E8), T24 | M4.2a, M4.2b, M5 | Engineer; TE | P-1 |
| B-2.5 | T23 | M5 | TE | P-1 |
| B-2.6 | T23, T2 | M4.3a, M5 | Engineer; TE | P-1 |
| B-2.7 | T8a, T8b, T22, T1.a | M4.2a, M4.2b, M5 | Engineer; TE | P-1 |
| B-2.8 | T9a, T1.a (E6), T1.b (W7) | M4.2a, M4.2b | Engineer; TE (M5) | P-1 |
| B-2.9 | T23, T6 | M4.1, M5 | Engineer; TE | P-1 |
| B-2.10 | T23, T9b, ED-1 to ED-10 | M4.2b, M5 | Engineer; TE | P-1 |
| B-3.1 | T3, C-1.0 | M4.2b, M4.5 | Engineer; QA; TE | P-1, P-5 |
| B-3.2 | T21 | M5 | TE | P-1 |
| B-3.3 | T2, T25 | M4.3a, M5 | Engineer; TE | P-1 |
| B-3.4 | T25 | M5 | TE | P-1 |
| B-3.5 | T25, T12 | M4.3a, M5 | Engineer; TE | P-1 |
| B-3.6 | T7 | M4.3a | Engineer; TE (M5) | P-1 |
| B-3.7 | T2, T31 | M4.3a, M5 | Engineer; TE | P-1 |
| B-3.8 | T6, T20 | M4.1, M4.3b | Engineer; TE (M5) | P-1 |
| B-3.9 | T2 | M4.3a | Engineer; TE (M5) | P-1 |
| B-3.10 | T2, C-2 (a) | M4.3a, M4.5 | Engineer; TE | P-1, P-6 |
| B-3.11 | T24 | M5 | TE | P-1 |
| B-3.12 | T5, C-2 (d) | M4.1, M4.5 | Engineer; TE | P-1, P-6 |
| B-3.13 | T5, T27 | M4.1, M5 | Engineer; TE | P-1 |
| B-3.14 | T8a, T10 | M4.2a | Engineer; TE (M5) | P-1 |
| B-3.15 | T2, T10, C-2 (c) | M4.2a, M4.3a, M4.5 | Engineer; TE | P-1, P-6 |
| B-3.16 | T3, T12, T26, T1.c (E4), C-2 (b) | M4.2b, M4.3a, M4.5, M5 | Engineer; TE | P-1, P-6 |
| B-3.17 | T9b, T8b, T33 | M4.2b, M5 | Engineer; TE | P-1 |
| B-3.18 | T4, T33 | M4.2b, M5 | Engineer; TE | P-1 |
| B-3.19 | T8a, T8b | M4.2a, M4.2b | Engineer; TE (M5) | P-1 |
| B-3.20 | T8a, T8b, T24 | M4.2a, M4.2b, M5 | Engineer; TE | P-1 |
| B-3.21 | T8a, T15, T37 | M4.2a, M4.3a, M5 | Engineer; TE | P-1 |
| B-3.22 | T9a | M4.2a | Engineer; TE (M5) | P-1 |
| B-3.23 | T9a, T18, T1.b | M4.2a, M4.2b, M4.1d | Engineer; TE (M5) | P-1 |
| B-3.24 | T9b, ED-1 to ED-9, GI-1 | M4.2b | Engineer; TE (M5) | P-1, P-7 |
| B-3.25 | T9b (ED-7), T10, FZ-3a | M4.2a, M4.2b, M4.4 | Engineer; TE (M5) | P-1, P-4 |
| B-3.26 | T9b (ED-10), T8a | M4.2a, M4.2b | Engineer; TE (M5) | P-1 |
| B-3.27 | T1.a, T1.b, T1.c | M4.2a, M4.2b, M4.3a | Engineer; TE (M5) | P-1 |
| B-3.28 | T11 | M4.3a | Engineer; TE (M5) | P-1 |
| B-3.29 | T30 | M5 | TE | P-1 |
| B-3.30 | T13 | M4.1, M4.3b | Engineer; TE (M5) | P-1 |
| B-3.31 | T16, FZ-3b, FZ-4 | M4.4 | Engineer; QA; TE (M5) | P-2, P-12 |
| B-3.32 | FZ-1, FZ-2a, FZ-2b, FZ-2c, FZ-3a | M4.4 | Engineer; QA | P-3, P-4, P-12 |
| B-3.33 | C-1.1, C-1.2, C-1.3 (pass conditions); C-1.4, C-1.5 (reported) | M4.5, M5 | Engineer; QA; TE | P-5 |
| B-3.34 | T11, FZ-6 | M4.3a, M4.5 | Engineer; TE (M5) | P-1, P-5 |
| B-3.35 | T9b (ED-3), T1.b | M4.2b | Engineer; TE (M5) | P-1 |
| B-3.36 | T1.b (E17, E12 (a)), T9b | M4.2b | Engineer; TE (M5) | P-1 |
| B-3.37 | T1.b (W1, loading gene), T1.c, T1.d, FZ-3b, FZ-5 | M4.2b, M4.3a, M4.4 | Engineer; Team Lead; TE (M5) | P-1, P-2, P-3, P-12 |
| B-3.38 | T32, T14 | M4.3b, M5 | Engineer; TE | P-1 |
| B-4.1 | T31, T9a, T9b | M4.2a, M4.2b, M5 | Engineer; TE | P-1 |
| B-4.2 | T4, T31 | M4.2b, M5 | Engineer; TE | P-1 |
| B-4.3 | T30, T11 | M4.3a, M5 | Engineer; TE | P-1 |
| B-4.4 | T15 | M4.3a, M4.3b | Engineer; TE (M5) | P-1 |
| B-4.5 | T15 | M4.3a | Engineer; TE (M5) | P-1 |
| B-4.6 | T29 | M5 | TE | P-1 |
| B-4.7 | T14, T15, FZ-2a, FZ-3a, FZ-3b (count) | M4.3b, M4.4 | Engineer; TE (M5) | P-1, P-2, P-4, P-12 |
| B-4.8 | T2, T28 | M4.3a, M5 | Engineer; TE | P-1 |
| B-4.9 | T1.a, T1.b, T1.c | M4.2a, M4.2b, M4.3a | Engineer; TE (M5) | P-1 |
| B-4.10 | C-1, C-2, C-6 | M4.5, M6 | Engineer; QA; Liaison; TE | P-5, P-6, P-10 (M6) |
| B-4.11 | C-4, C-5 | M4.6, M5, M6 | Technical Writer; QA; Liaison; TE | P-9, P-11, P-13 (M6) |
| B-5.1 E1 | T1.c | M4.3a | Engineer; TE (M5) | P-1 |
| B-5.2 E2 | T1.c | M4.3a | Engineer; TE (M5) | P-1 |
| B-5.3 E3 | T1.c | M4.3a | Engineer; TE (M5) | P-1 |
| B-5.4 E4 | T1.c, T1.b, ED-10 | M4.2b, M4.3a | Engineer; TE (M5) | P-1 |
| B-5.5 E5 | T1.c | M4.3a | Engineer; TE (M5) | P-1 |
| B-5.6 E6 | T1.a, T1.c, T9a | M4.2a, M4.3a | Engineer; TE (M5) | P-1 |
| B-5.7 E7 | T1.c | M4.3a | Engineer; TE (M5) | P-1 |
| B-5.8 E8 | T1.a | M4.2a | Engineer; TE (M5) | P-1 |
| B-5.9 E9 | T1.c, T11, T19 | M4.1c, M4.3a | Engineer; TE (M5) | P-1 |
| B-5.10 E10 | T1.c | M4.3a | Engineer; TE (M5) | P-1 |
| B-5.11 E11 | T1.c | M4.3a | Engineer; TE (M5) | P-1 |
| B-5.12 E12 | T1.a ((b), (d), (e)), T1.b ((a)), T9a | M4.2a, M4.2b | Engineer; TE (M5) | P-1 |
| B-5.13 E13 | T1.a | M4.2a | Engineer; TE (M5) | P-1 |
| B-5.14 E14 | T1.a | M4.2a | Engineer; TE (M5) | P-1 |
| B-5.15 E15 | T1.a | M4.2a | Engineer; TE (M5) | P-1 |
| B-5.16 E16 | T1.a | M4.2a | Engineer; TE (M5) | P-1 |
| B-5.17 W1 | T1.b, T1.c, T1.d, FZ-5 | M4.2b, M4.3a, M4.4 | Engineer; TE (M5) | P-1, P-3 |
| B-5.18 W2 | T1.c | M4.3a | Engineer; TE (M5) | P-1 |
| B-5.19 W3 | T1.c, T22, C-2 | M4.3a, M4.5, M5 | Engineer; TE | P-1, P-6 |
| B-5.20 W4 | T1.c | M4.3a | Engineer; TE (M5) | P-1 |
| B-5.21 W5 | T1.c, T25 | M4.3a, M5 | Engineer; TE | P-1 |
| B-5.22 compare refusals | T15, T37 | M4.3a, M5 | Engineer; TE | P-1 |
| B-5.23 unreadable files | T1.c | M4.3a | Engineer; TE (M5) | P-1 |
| B-5.24 E17 | T1.b, T9b | M4.2b | Engineer; TE (M5) | P-1 |
| B-5.25 W6 | T1.b, T9b (ED-3) | M4.2b | Engineer; TE (M5) | P-1 |
| B-5.26 W7 | T1.b, T9a | M4.2b | Engineer; TE (M5) | P-1 |
| B-6.1 | T34 | M5 | TE | P-3 |
| B-6.2 | T35, T19, FZ-1 | M4.1c, M4.1d, M4.4, M5 | Engineer; TE | P-1, P-3 |
| B-6.3 | T17, T10, T36, FZ-3a | every milestone; M4.4; M5 | Engineer; TE | P-1, P-3, P-4 |
| B-6.4 | T11, T15, T37, FZ-1, FZ-6, C-6 | M4.3a, M4.4, M4.5, M5, M6 | Engineer; QA; TE | P-1, P-3, P-5, P-10 (M6) |
| B-6.5 | T14, T8a, FZ-2a | M4.2a, M4.3b, M4.4 | Engineer; TE (M5) | P-1, P-12 |
| B-6.6 | T11, C-1.0 (chunk times, resume) | M4.3a, M4.5 | Engineer; TE (M5) | P-1, P-5 |
| B-6.7 | T1.c (E1), T21 | M4.3a, M5 | Engineer; TE | P-1 |
| B-6.8 | C-3 | M5 | QA Reviewer; TE | P-8 |
| B-6.9 | C-7 | M7 | Release Manager; Liaison | P-14 (M7) |

## 11. Traceability: use cases

| UC | Good outcome and edge cases | Tests and checks | Milestones | Run by | M5 procedure (Section 13) |
|---|---|---|---|---|---|
| UC-001 Run a preset | One command runs 10 seeds, writes run files and a summary with the identifier; forgetting `--workers` (T23 default); a folder with other results (E9) | T10, T16, FZ-3a, FZ-4, T22, T23, T30, T31, T11, T13, T1.c (E9, W4) | M4.2a, M4.3a, M4.4, M5 | Engineer; QA; TE | UW-1 (P-11), P-1, P-2, P-4, P-12 |
| UC-002 Combination on a larger core | Starts, warns W1 (no stored results there), finishes; `spe` without `cp` (E1) | T3, T21, T24, T25, C-1, T1.c (W1 on 560, E1) | M4.2b, M4.3a, M4.5, M5 | Engineer; QA; TE | UW-2 (P-11), P-1, P-5 |
| UC-003 Parameters and figures of merit | Uses, records and warns W3; parameter of a concept that is off (E6); asymmetric form on a figure with no limit (E11) | T2, T22, T23, T26, T28, T1.c (E6, E11, W3) | M4.3a, M5 | Engineer; TE | UW-3 (P-11), P-1 |
| UC-004 Choose fuel types | Both genomes load only the chosen types; one count per type; unknown type (E13); selection without the frozen SPE design (E15) | T8a, T8b, T9a, T9b, T31, T33, T1.a (E13, E15), T1.b (E17) | M4.2a, M4.2b, M5 | Engineer; TE | UW-4 (P-11), P-1 |
| UC-005 Compare runs | Table with F_ref, EFPD, cost, PBPR, SDM, per-type counts, thermal-limit block, Welch t, fitness by generation, figure; different identifiers refused | T15, T29, T37, C-6 | M4.3a, M4.3b, M5, M6 | Engineer; QA; TE | UW-5 (P-11), P-1, P-10 (M6) |
| UC-006 Switch off a heuristic | Valid loadings; W3 (unverified configuration) | T5, T27, T1.c (W3, heuristic off), C-2 (d) | M4.1, M4.5, M5 | Engineer; TE | UW-6 (P-11), P-1, P-6 |

## 12. Findings, limits and glossary proposals

1. **Findings.**
   - **F-0097** (spec-gap-behaviour, minor): **closed 2026-12-09 (moot).** `specpga` passed S§9.1 at the freeze (BN-M4.4 step 3 (b)), and test 16 passed on 88d908d with `VERIFIED_240_IDS` listing `cp+spe`. AC-3 is met for all five presets, as D-0007's triage set for this case. T16 folds it in (Section 4).
   - F-0098 (spec-gap-technical, owner team, minor): **closed 2026-12-09.** Technical v7 test 8b names all eight `cp` combinations, and with 8a covers all 12. T8b is unchanged.
   - F-0099 (spec-gap-technical, owner team, minor): **closed 2026-12-09.** Technical v7 Section 9.1 gives the settling procedure and its pass rule, the other two S§9.2 conditions and the generation-0 improvement. C-1 executes it (Section 8.1).
   - F-0107 (closed by its finder): the Team Lead chose option 1 in D-0007. T16, FZ-3b and FZ-4 state the rule.
   - F-0117 (fixed-pending-confirmation; the Team Lead confirms): its report lines are checked by C-1.4.
   - F-0122 (closed by its finder, the Engineer, at 73bf5bc): T10 states option 1, the 1e-9 reading for `ssga`'s selection F, as T§9 v8 test 10 does.
   - F-0128 (closed by its finder, the Architect): option 1. C-1.2 and C-1.3 require every seed (Section 8.1, pass rule item 3).
   - **F-0136** (spec-gap-technical, minor): **closed 2026-12-09.** T§9.1 v8 part 1 gives option 2 as ruled, names the callable (`report(g)` with `check_ref` or `check_cp`) and the cycles it checks, and says the run file stores `valid` and `invalid_reasons`. C-1.1 keeps (b) and redefines (a) as the comparison with the stored fields.
   - **F-0141** (design-concern, minor): **closed (option 1, D-0008b).** Every M4.5 run file carries W4 and its wave's `config.run.seeds`; C-1.0 and P-6 count neither against a file, and `run_matrix` states why.
   - **F-0148** (calc-notebook, polish): open (fixed-pending-confirmation); QA, its finder, confirms it. It is moot in `run_matrix` version 2: part 1 is a plain "pass" in all 24 cells, so the verdict table agrees with the part 1 tables.
   - **F-0154** (spec-gap-technical, minor): **closed (technical v9).** T§9.1 v9 part 1 rebuilds the CP genome with `decode`, not `express`; C-1.1 step 1 and `check_s92.py` follow.
   - **F-0155 to F-0158** (requirement-mismatch, major, owner customer): **closed on decision #20** ("A: Record it as it is"). Section 8.1's pass rule item 2 and P-5 step 5 follow.
   - **F-0167** (spec-gap-technical, minor): the third line of the CP rebuild, `g.dec["converged"]` = the reported design's `express_converged`, confirmed in D-0010; the Architect, its finder, closes it. C-1.1 step 1 and `check_s92.py` use it.
   - **F-0171** (docs-gap, minor, Technical Writer): **closed (D-0011).** Glossary version 3 holds this plan's Section 12 item 4 proposals, one entry per term.
   - **F-0173** (spec-gap-technical, minor): **closed (technical v11).** Rows 2c and 6g read "not in product code: no marker"; P-8 step 2 accepts such a row (version 6).
   - **F-0174** (docs-gap, polish; mine to fix): **fixed-pending-confirmation (version 6).** T29 names `test_one_pbpr_limit` (row 1b), T19 the version assertion of `test_version_and_git_flag` (row 1f), and C-3 lists both. QA, its finder, confirms.
   - **F-0177** (spec-gap-behaviour, minor; my finding): **closed (version 6).** The Team Lead ruled in D-0011 that B-4.3's "every run-file quantity" means the design figures the summary gives. T30's Expected names them and names the six numbers outside B-4.3. T30 passes on this reading at 37af2ca; its test is unchanged.
   - **F-0182** (defect, minor): **closed (37af2ca).** Row 4's marker is in `tests/gatool/test_validation.py`, and `fuel3.toml` is deleted. P-8 step 3 maps row 4 to that marker (version 6).
   - **F-0183** (calc-notebook, minor): **closed.** `run_matrix` version 3, Section 9, names a worktree at the results commit 981212c. P-5 and P-12 are unchanged.
   - **F-0184** (calc-notebook, major): **closed.** `run_matrix` version 3, Section 7.7, gives part 5 for the 240 and 240-demo blocks and each demonstration's Welch t against its default. C-6 (P-10) spot-checks the report's numbers against it at M6.
   - **F-0185** (docs-gap, major): **closed.** The report version 2 takes the preset match from `preset_match.md`. C-6 (P-10) covers it at M6.
   - **F-0186** and **F-0187** (spec revision 3 placements and references; Architect): **closed** (delta version 10, spec revision 3). The dispatch names no change to this plan for them.
   - **F-0188** (docs-gap, major, Technical Writer; my finding): **open (queued).** At fab0dbf the three `ssga` modules have excerpts only. P-9's pass rule follows the Team Lead's ruling (version 6), and `check_listings.py` is widened to it. P-9 runs again at stage 2 of M5.5 on the docs commit with the new Appendix J; I close or reopen F-0188 then.
   - **F-0198** (defect, polish, Engineer): **deferred** with F-0152. The marker at `gatool/loop.py:119` (row 6d) gets its trigger in the next product-code commit; technical v11 records the trigger. P-8 maps the marker to row 6d either way.
   - **F-0199** (docs-gap, minor, Architect): **open (queued).** Two delta numbers in spec revision 3 Section 6.4 item 10. No row of this plan depends on it.
   - **F-0201** (spec-gap-technical, polish): **closed (the Team Lead's ruling in D-0012).** The `fuel3` check names the delivered paths (P-8 step 3, version 6).
   - **F-0210** to **F-0213** (QA's REV-M5 findings on `tests/results-M5.md` v1; mine to fix): **fixed-pending-confirmation** in `tests/results-M5.md` version 2 ("M5.5 corrections"). QA confirms at F1. F-0213's plan part needs no change: the decision #20 line has one form here (Section 0, version 6 item 8).
   - No new finding in version 6 (F-0214 to F-0217 unused by this plan).
   - **F-0214** (docs-gap, minor, Technical Writer; my finding): **open (queued).** The manual version 6 still names `tests/gatool/data/fuel3.toml` in Section 11 and in its table of `shortcut:` markers, though the M5.5 tests commit 37af2ca deleted the file and moved row 4's marker to `tests/gatool/test_validation.py`. P-8 already maps row 4 to that marker (version 6); no row of this plan changes.
   - **F-0215** (defect, minor; mine to fix): **fixed-pending-confirmation (version 7).** `check_listings.py` skipped the manual's Section 5 table, headed "Lines (Appendix J)", without saying so. The fixed script reads it and lists any table or reference it cannot read as "not checked"; P-9's pass rule requires none (Section 0, version 7 item 1). I confirm it by P-9 in group J. At 28baf1f the script still lists two prose references with no module (manual lines 250 and 347) as "not checked"; F-0231 raises them to the Technical Writer.
   - **F-0218** to **F-0220**: not among my inputs for version 7, so I record no status for them here. No row of this plan changes for them.
   - **F-0222** (calc-notebook, polish; my finding in results-M6 v1): **open.** Two 240-core lower bounds of report Table 7 and `run_matrix` version 3, Section 7.3. P-10's pass rule is not met until it is resolved; P-10's procedure is unchanged.
   - **F-0223** (docs-gap, minor; my finding in results-M6 v1): **open.** Report Tables 7 and 19 to 23 name neither their parameter set nor a model identifier. P-10's pass rule is not met until it is resolved; P-10's procedure is unchanged.
   - No new finding in version 3 (F-0150 and F-0151 unused).
   - **F-0229** (Engineer to confirm): not among the test engineer's inputs for version 8, so no status is recorded here.  Results M6 v2 and REV-M6-docs v2 record that its Resolution leaves the "CALC-run_matrix v3" citation of report v3 Section 3.2 to the Team Lead's ruling under F-0230.  No row of this plan changes for it.
   - **F-0230**: not among the test engineer's inputs for version 8, so no status is recorded here.  No row of this plan changes for it.
   - **F-0232** (defect, minor, Technical Writer): **queued (D-0014).**  `make_listings.py --check` showed the test-tree references at 73bf5bc.  The Writer fixes the script in D-0014 and, as finder, closes it.  P-9 step 3 runs `make_listings.py --check`, and its pass rule requires exit 0 (Section 0, version 8 item 2).
   - **F-0233**: not among the test engineer's inputs for version 8, so no status is recorded here.  No row of this plan changes for it.
   - **F-0236** (defect, minor; the test engineer's to fix): **fixed-pending-confirmation (version 8).**  `check_listings.py` did not read the `<path>.py:<n>` form, so the 12 such references of manual v7 (Section 4.4 and the 11 rows of the Section 12 register) were neither checked nor listed as "not checked".  The fixed script reads them (Section 0, version 8 item 1).  QA, its finder, confirms.
   - **F-0237** (docs-gap, polish, Technical Writer): **open.**  Manual v7's opening paragraph repeats "Version 6 lists".  No row of this plan changes for it.
   - No new finding in version 8 (F-0239 unused).
2. **Tolerances and readings I chose.** The Team Lead may change any of them.
   - ED-1's "within sampling scatter" is not quantified in the spec; I set a 4-sigma band per type at N ≥ 10,000 seeded draws.
   - C-1.2's consistency step: T§9.1 says the re-evaluation "must give" the run file's F_ref and EFPD and that both evaluate the design alone, so I require exact equality of the JSON numbers, with no tolerance. C-1.1 (a) is exact in the same way.
   - C-1.2 and C-1.3 use strict inequalities, as T§9.1 writes them ("< 0.01", "< 2 EFPD", "above").
   - My recomputed C-1 figures must equal the notebook's to the digits it prints.
   - P-2: at M5, T16's printed figures must equal BN-M4.4's. The code and toybwr are the freeze's and the runs are deterministic, so any difference means a frozen number moved, even where the preset still passes.
   - P-1: the expected skips are BN-M4.5a's six. A new skip counts as a failure of the test it skips.
3. **What I could not check from my inputs.** S§3 fixes the token order but not what happens to another order (T22 records it; not raised as a finding, since no use case depends on it). T25's "both elites kept" is checked through the history's best selection fitness and best appeal, the closest outside view the run file gives. `benchmarks/cpga_convergence_check.py` is not among my inputs: I take `TOL_F` (0.01) and `TOL_EFPD` (2 EFPD) from T§9.1 and T§11. The pytest node ids of T1 to T20 are not in my inputs; P-1 step 2 maps them at M5. Where my inputs do not give a value's written form for a command (a seed range, the `[fom]` form key), the procedure says where to take it from (Section 13.1 item 6). B-6.9 (one pull request) can be checked only at M7 (P-14); C-4 and C-6 run at M6 (P-13, P-10), and at M5 the use-case walks exercise the user guide. I ran nothing: group C may be computing, and no results file exists yet.
4. **Glossary proposals** (for the Writer): *bit-identical*, *Welch's t*, *short configuration*, *frozen toybwr*, *stored results*, *reported design*, *M4.5 commit*, as defined in Section 1 item 5. T§13 already proposes *settling test*, *settling residual*, *generation-0 improvement* and *M4.5 commit*; my definitions follow T§9.1 and T§8 item 3 and should match the Writer's entries.

## 13. M5 procedures

Every test and check that M5 executes, and every use-case walk, has a procedure here: numbered steps, its inputs and a pass rule. Section 14 maps each test and check id to its procedure, and the traceability tables of Sections 9 to 11 name the procedures in their last column. For the automated tests, the procedure is P-1 or P-2 and the pass rule of each test is its Expected column in Sections 4 to 6.

### 13.1 Inputs and rules for every procedure

1. **Code under test: the M4.5 commit, 73bf5bc** (`73bf5bc96c2fc9827e382d15fbe3c0326798d35d`, BN-M4.4 addendum). Its `gatool/`, `ssga/` and `toybwr/` are the freeze commit 88d908d's plus record and text changes that move no number (BN-M4.5a item 7; `git diff --stat 88d908d 73bf5bc -- gatool ssga toybwr`: `gatool/cli.py`, `gatool/runner.py`, `gatool/settings.py`, 25 insertions, 13 deletions). toybwr is 2.2.0 at 576c314. The frozen identifiers are 240 `bwr-toy-2.2.0+data.ad4809074f80`, 560 `bwr-toy-2.2.0+data.dcbc85aa4eff` and 764 `bwr-toy-2.2.0+data.8493e4f321f0` (BN-M4.4).
2. **Results under test: `results/gatool/`** (blocks `240`, `240-demo`, `560`, `764`; 410 seeds) at the commit in which M4.5c commits them (the **results commit**), with the notebooks `build/calcs/run_matrix.md`, `preset_match.md`, `toybwr_identity.md` and `loading_gene_gaussian.md`. A procedure that reads them (P-5, P-6, P-11's UW-5) starts only once the results commit exists. I record its hash.
3. **The M5 commit.** My own files (`tests/gatool/test_plan_m5.py` with T21 to T37, `tests/gatool/check_s92.py`, `tests/gatool/check_listings.py`, and any regression test) are committed by the Liaison after the results commit; I call that commit the **M5 commit**. It may change no product code: `git diff --quiet 73bf5bc <M5 commit> -- gatool ssga toybwr requirements.txt` must exit 0 (P-0 step 2). Then T§8 item 3 applies: test-only changes force no rerun of the M4.5 cells.
4. **Where.** Every procedure runs in a detached worktree at the M5 commit outside the repo tree, `/home/user/gatool-proto/m5/wt`, for T§7.3 item 6's reason (workspace commits move HEAD, and run files record HEAD). New run folders go under `/home/user/gatool-proto/m5/out/`, never into a worktree's `results/` or the repo. Nothing in a procedure commits, pushes or edits the repo.
5. **Environment.** Python 3.13 with `requirements.txt`; the BLAS thread variables of T§3.6 set to 1, as BN-M4.4 and BN-M4.5a ran; at most the number of worker processes that the M5 dispatch allows (`GATOOL_SLOW_WORKERS`, and `--workers` for my own runs). A command that may take more than 10 minutes runs under `nohup` with its output in a log file under `/home/user/gatool-proto/m5/logs/`, and I poll the log.
6. **Option values.** I use the option and key names that BN-M4.5a, T§ and the behaviour layer give (`--preset`, `--variant`, `--core`, `--seeds`, `--workers`, `--out`, `--set`, `--fresh-types`; `ga.n_gen`, `heuristics.checkerboard`, `heuristics.twice_burned_periphery`). Where my inputs do not give a value's written form (for example a seed range for `--seeds`, or the `[fom]` form key), the step says "as `--help` gives" or "as S-Table n names it", and I record the form I used.
7. **Record.** Each procedure writes its rows to `tests/results-M5.md` (C11): one row per test, check or walk id, Pass or Fail, the evidence (commands, exit codes, counts, log paths) and the finding, if any. The header records the M4.5 commit, the results commit, the M5 commit, `toybwr.version.MODEL_VERSION` and the three identifiers.
8. **Failures.** A failed pass condition gets a defect finding that cites the spec section (or a spec-gap finding where the spec is ambiguous), except where a procedure names another kind (C-1.2 and C-1.3 failures are results; a notebook disagreement is a calc-notebook finding; a user-guide step that does not work as written is a docs-gap finding).

### 13.2 Procedures

**P-0 Setup and environment record** (Section 3; B-6.1, B-6.2, B-6.4; confirms FZ-1 for M5).
Inputs: the repo at the M5 commit; 73bf5bc; 576c314.
1. `git -C /home/user/GeneticAlgorithms rev-parse 73bf5bc <results commit> <M5 commit>`; record the three hashes.
2. `git -C /home/user/GeneticAlgorithms diff --quiet 73bf5bc <M5 commit> -- gatool ssga toybwr requirements.txt; echo $?`.
3. `git -C /home/user/GeneticAlgorithms worktree add --detach /home/user/gatool-proto/m5/wt <M5 commit>`; then `git -C /home/user/gatool-proto/m5/wt status --porcelain -- gatool ssga toybwr`.
4. `git -C /home/user/GeneticAlgorithms diff --stat 576c314 <M5 commit> -- toybwr`.
5. From `/home/user/gatool-proto/m5/wt`: `python3 --version`; `python3 -c "import gatool, toybwr, toybwr.version as v; print(gatool.__file__, toybwr.__file__, v.MODEL_VERSION)"`; `python3 -c "import numpy, scipy, matplotlib, pytest; print(numpy.__version__, scipy.__version__, matplotlib.__version__, pytest.__version__)"`.
Pass: (a) step 2 prints 0; (b) step 3's status is empty; (c) step 4 is empty, so the identifiers are FZ-1's; (d) Python is 3.13, and `gatool` and `toybwr` are imported from the worktree, with `MODEL_VERSION` 2.2.0. A fail stops M5: the setup is not the frozen one (T§8 item 1), and I raise a finding to the Team Lead.

**P-1 Automated suite** (T1.a to T1.d, T2 to T15, T17's run, T18 to T20, ED-1 to ED-10, T21 to T33, T36, T37 and the regression tests; not T16, T34, T35).
Inputs: the worktree of P-0; for steps 1 to 3, a worktree at 73bf5bc before the M5 commit exists.
1. `python3 -m pytest --collect-only -q tests > /home/user/gatool-proto/m5/logs/collect.txt`.
2. Map each test id of Sections 4 to 6 to its pytest node ids: T1 to T20 and ED-n by the T§9 test number and the subject in the node names and docstrings (for example `grep -n '"""' -A2 tests/gatool/test_*.py`; known files from the build notes: `test_validation.py` (T1), `test_genes.py`, `test_wiring.py` (T2, T6), `test_presets.py` (T10), `test_preset_match.py` (T16), `test_matrix_driver.py`); T21 to T37 by my docstrings, each of which starts with its id. I record the map in the results file.
3. For each id, read the mapped tests' assertions against the Expected column. An expected item that no test asserts is a gap in my coverage: I add a test for it to `test_plan_m5.py` before the M5 commit.
4. From the P-0 worktree: `GATOOL_SLOW=1 GATOOL_SLOW_WORKERS=<n> nohup python3 -m pytest -q -rs -p no:cacheprovider tests --deselect tests/gatool/test_preset_match.py > /home/user/gatool-proto/m5/logs/p1.log 2>&1` (about 18 to 20 minutes with 4 workers: BN-M4.5a, 1048 s).
5. `python3 -m pytest -q -p no:cacheprovider toybwr/tests > /home/user/gatool-proto/m5/logs/p1-toybwr.log 2>&1` (44 s).
Pass: (a) step 2 maps every id to at least one node id; an id with none is a defect finding (the T§9 test, or my test, is missing). (b) Step 4 ends with 0 failed and 0 errors. (c) The skips are exactly BN-M4.5a's six: the two `specpga` identity cases of T10, with a reason naming decision #16; three `no_adjacent_once` cases for the reference genome; one toybwr adapter tag case. Any other skip fails the test it skips. (d) Passed = 569 (BN-M4.5a) + the tests the M5 commit adds. (e) Every node mapped to an id passes, so that id passes. (f) Step 5 gives 555 passed and 10 skipped (BN-M4.4); a difference means toybwr is not the frozen one, a finding to the Team Lead.

**P-2 T16, the preset match** (T16; repeats FZ-3b and FZ-4 on the code under test; AC-3).
Inputs: the P-0 worktree; the stored results under `results/` for the five presets; BN-M4.4's printed lines.
1. `GATOOL_SLOW=1 GATOOL_SLOW_WORKERS=<n> nohup python3 -m pytest -q -s -p no:cacheprovider tests/gatool/test_preset_match.py > /home/user/gatool-proto/m5/logs/p2.log 2>&1` (about 31 minutes with 4 workers, about an hour with 2; BN-M4.4 addendum).
2. Copy the five printed preset lines into the results file.
Pass: (a) 5 passed. (b) Every preset line says pass. (c) The printed figures equal BN-M4.4's at the printed digits: `reference`, `cpga`, `afga`, `ssga` every t +0.00 and every generation +0.00 SE; `specpga` t −0.90, +0.78, +0.85, +0.68, −0.63, generations +0.10, −0.23, −0.37, −1.43 SE, no rerun, 9 reported designs extrapolated. A difference fails T16 even if the preset still passes: the code and toybwr are the freeze's and the runs are deterministic (T6, T20), so a frozen number has moved (T§8 item 3). (d) AC-3 is recorded as met for all five presets (F-0097 closed).

**P-3 Repository checks** (T17's diff part, T34, T35; confirms FZ-1 and FZ-5; B-6.1, B-6.2, B-6.3).
Inputs: the repo (read only); 73bf5bc; 88d908d; 576c314; `origin/main`.
1. `B=$(git merge-base 73bf5bc origin/main)`; `git diff --stat $B <M5 commit> -- tests ':(exclude)tests/gatool'` (T17: existing tests unchanged).
2. `git diff --stat $B <M5 commit> -- requirements.txt` (T34).
3. `python3 -I /home/user/gatool-proto/m5/scripts/import_scan.py /home/user/gatool-proto/m5/wt/gatool`: a short script of mine, kept outside the repo, that lists every top-level module each `gatool/*.py` imports (with `ast`) and marks each as standard library (`sys.stdlib_module_names`), one of numpy, scipy, matplotlib, or one of the repo's own packages (`gatool`, `ssga`, `toybwr`) (T34).
4. `git diff --stat 576c314 73bf5bc -- toybwr` and `git diff --stat 576c314 <M5 commit> -- toybwr` (T35).
5. `git diff --stat 88d908d 73bf5bc -- gatool ssga toybwr` (T§8 item 3).
6. `git show 73bf5bc:gatool/settings.py` and read `VERIFIED_240_IDS` (FZ-5).
Pass: (a) steps 1, 2 and 4 print nothing; (b) step 3 lists no other module; (c) step 5 lists only `gatool/cli.py`, `gatool/runner.py` and `gatool/settings.py`, 25 insertions and 13 deletions, as BN-M4.5a records; (d) step 6 maps `bwr-toy-2.0.0+data.4b40e548443b` to all five combinations and `bwr-toy-2.2.0+data.ad4809074f80` to `ref`, `cp`, `af`, `ss` and `cp+spe`, and to no identifier with a selection part.

**P-4 FZ-3a again: the four presets on toybwr 2.0.0 and on the frozen toybwr** (FZ-3a; B-3.25, B-3.32, B-4.7, B-6.3; AC-3, AC-8).
Inputs: 73bf5bc; dbd6484's `toybwr/`; BN-M4.4's comparison script `cmp_identity.py` in `.devteam/gatool/_runs/D-0007-engineer-m4.4/scripts/`.
1. `git -C /home/user/GeneticAlgorithms worktree add --detach /home/user/gatool-proto/m5/w20 73bf5bc`; in it, `git checkout dbd6484 -- toybwr` (inside that worktree only).
2. In w20: `python3 -c "import toybwr, toybwr.version as v; print(toybwr.__file__, v.MODEL_VERSION)"`.
3. For p in `reference`, `cpga`, `afga`, `ssga`, in w20 and in a worktree at 73bf5bc: `python3 -m gatool run --preset <p> --seeds 0 --workers 1 --out /home/user/gatool-proto/m5/out/fz3a/<side>/<p>` (about 2 minutes each).
4. `python3 -I <cmp_identity.py> <the two run_seed0.json of each preset>`, as BN-M4.4's Cells R5 and R6 ran it.
5. Remove the w20 worktree afterwards (`git worktree remove --force`), so that no 2.0.0 tree stays beside the repo.
Pass: (a) step 2 gives 2.0.0 from w20's own `toybwr/`; (b) each pair is bit-identical except the identifier and the fields derived from it (W1, `verified`), `fuel.descriptors`, `fuel.loadings`, `fuel.source`, `git_commit` (w20 is `-dirty` by design) and the run-time fields (`time_s`, `config.run.out`); (c) `fuel.gene`, `efpd_extrapolated` and its counts are equal.

**P-5 C-1, the run matrix and S§9.2** (C-1, C-1.0 to C-1.5; FZ-6; B-3.1, B-3.33, B-3.34, B-4.10, B-6.4, B-6.6; AC-6).
Inputs: `results/gatool/` and `build/calcs/run_matrix.md` at the results commit; the P-0 worktree (frozen default models of 560 and 764).
1. Before the M5 commit, I write `tests/gatool/check_s92.py` (docstrings; it reads the run folders and never writes to them; it puts its worktree's root first on `sys.path` and prints `gatool.__file__` and `toybwr.__file__`). It implements Section 8.1 with the callables T§9.1 v9 names, and rebuilds each genome as C-1.1 step 1 says (F-0154).
2. `nohup python3 tests/gatool/check_s92.py /home/user/gatool-proto/m5/wt/results/gatool /home/user/gatool-proto/m5/out/s92.json > /home/user/gatool-proto/m5/logs/p5.log 2>&1` (a few minutes per core: 120 designs at 8 and at 24 cycles per core, T§9.1).
3. The script prints C-1.0's counts, then per core and combination C-1.1 to C-1.5's lines in `run_matrix`'s layout.
4. I compare every figure of step 3 with `run_matrix.md`, number by number, to the digits the notebook prints.
5. For each cell that C-1.2 or C-1.3 does not pass, I check that `run_matrix` reports it as T§9.1 says and that one of F-0155 to F-0158 covers it; I record the cell as "not met; recorded as Pete decided (decision 20; F-0155 to F-0158, closed)". It is not a test failure, and I raise no finding for it (Section 8.1, pass rule item 2).
Pass: Section 8.1's pass rule.

**P-6 C-2, the parameter-set demonstrations** (C-2; B-3.10, B-3.12, B-3.15, B-3.16, B-4.10, B-5.19; AC-6; UC-003, UC-006).
Inputs: `results/gatool/240-demo/` at the results commit (BN-M4.5a's five folders `cp+ss+spe_pbpr-worst`, `cp+ss+spe_fresh-first`, `cp+ss+spe_top-k-elite-3`, `ref_heuristics-off`, `cp_heuristics-off`); their compare tables; the P-0 worktree.
1. For each folder, list the run files and read each file's seed, seed state, `git_commit`, `model_version`, warnings, resolved configuration and the reported design's `valid` and `invalid_reasons`.
2. For each folder, resolve the variant's defaults plus the one named change through `gatool.config` in the worktree and compare its configuration hash with the run files'.
3. Read the block's compare tables.
Pass: (a) 50 complete run files, seeds 0 to 9 in each folder; (b) every file carries `git_commit` 73bf5bc with no `-dirty` and `bwr-toy-2.2.0+data.ad4809074f80`; (c) the hashes of step 2 are equal, so each folder differs from its variant's defaults only by S§10.3 item 4's parameter (`fom.pbpr.states = worst`; `spe.stages = [["fresh"], ["move", "fresh", "dmax"]]`; `ss.top_k_elite = 3`; both heuristics off); (d) W3 is in every file's warnings; W4 and the wave's `config.run.seeds` do not count against a file (F-0141, closed: option 1, D-0008b); (e) every reported design is valid with `invalid_reasons` empty, also with the heuristics off (UC-006); (f) each table names its parameter set and shows one identifier.

**P-7 GI-1 recomputed** (GI-1; B-3.24; AC-4; information, not pass or fail).
Inputs: the P-0 worktree; `build/calcs/loading_gene_gaussian.md` (0.472 at eb8ba5c).
1. `nohup python3 -m gatool run --variant cp --set cp.mutation=gaussian --seeds <0 to 4, as --help gives> --workers <n> --out /home/user/gatool-proto/m5/out/gi1 > /home/user/gatool-proto/m5/logs/p7.log 2>&1` (about 2 minutes per seed).
2. Share of A = the sum of `n_fresh_by_type["A"]` over the five reported designs divided by the sum of their fresh counts.
Pass: the share is recorded beside the notebook's. Above 0.7, I raise a finding to the Team Lead (F-0086 item 5). If it differs from 0.472, I rerun step 1 in a worktree at eb8ba5c: equal there means the code changed the numbers after M4.2b, which I record for the Team Lead; different there is a calc-notebook finding.

**P-8 C-3, the shortcut register, grep part** (C-3; B-6.8; AC-9).
Inputs: 73bf5bc; T§5; the build notes.
1. `git -C /home/user/GeneticAlgorithms grep -n "shortcut:" 73bf5bc -- gatool ssga benchmarks tests`.
2. For each T§5 row: a "keep" row needs at least one marker that names its limit and a reason in a build note's "Known limitations", except a "keep" row whose Reason reads "not in product code: no marker", which needs neither (technical v11 Section 5; F-0173); a "replace" row needs a test id of this plan that checks the replacement, and no marker claiming the old shortcut.
3. Map each marker of step 1 to a T§5 row, a finding (for example F-0122 in `tests/gatool/test_presets.py`) or a build note's "Known limitations". Row 4 maps to the marker in `tests/gatool/test_validation.py`, where `bwr_toy_data_3types.json` is loaded (F-0182). `git -C /home/user/GeneticAlgorithms grep -n fuel3 <commit> -- gatool ssga toybwr tests benchmarks` finds nothing; the quick-dev bundle `.quickdev/` is the prototype's record and is out of scope (F-0201).
Pass: every row of step 2 holds and every marker of step 3 maps. A row or marker that does not is a finding to the Team Lead (AC-9).

**P-9 C-5, the source listings** (C-5; B-4.11; AC-7). Runs after the Technical Writer generates the listings at M5.
Inputs: the programmer's manual and its appendices at the commit that holds them (the **docs commit**); the code at that commit.
1. Before the M5 commit, I write `tests/gatool/check_listings.py` (docstrings; read only).
2. From the root of a detached worktree `<W>` at the docs commit: `python3 tests/gatool/check_listings.py <W> --manual <W>/.devteam/gatool/docs/general/programmers-manual.md --docs <W>/.devteam/gatool/docs/appendices/PM-*.md <W>/.devteam/gatool/docs/general/user-guide.md` (these doc paths are also the script's defaults). It lists the modules (every `gatool/*.py`, the three `ssga` modules the tool changed, T§3.9 and T§3.10, `benchmarks/gatool_matrix.py`, and any other module the manual lists), finds each module's listing, strips the line numbers and compares each listing with the file at the docs commit, then resolves every cross-reference (appendix and line range, and the backquoted `<path>.py:<n>` form) against the listing and, where the reference names a function or class, against that symbol's span.  A `<path>.py:<n>` reference into a file of the checkout with no listing (the `tests/gatool/` markers) resolves when line n lies within the file at the docs commit; the script prints the line it read, for the record.
3. From the root of `<W>`: `python3 .devteam/gatool/docs/appendices/make_listings.py --check`.
Pass: every listed module has exactly one whole listing, under its own heading that names the module (an appendix may hold more than one module, each under its own sub-heading; an excerpt is not a listing); every listing equals its file line for line with numbers from 1; every cross-reference resolves: its range lies inside the listing and, where it names a function or class, inside that symbol's span; the script reports zero failures, and the script reports no table or reference as not checked; and `make_listings.py --check` (step 3) exits 0. A failure is a docs-gap finding to the Technical Writer.

**P-10 C-6, report numbers spot-checked** (C-6; B-4.10; AC-6, AC-7). Runs at M6, when the report exists.
Inputs: the verification and performance report; the notebooks; `results/gatool/`; and, read only, the stored module folders `results/specpga/`, `results/ssga-bwr/` and `results/afga/` at 981212c, and spec revision 3 (`docs/gatool/spec.md`) at 1673cee, Section 8.5.1 and Table 20.
1. For each table of the report, take the first row, the last row and one row picked with `random.Random(<table number>)`, and every number in them.
2. Recompute each from the notebook outputs or the run files.
Pass: every number equals its source at the printed digits, and each table names its parameter set and one identifier. A difference is a docs-gap finding (or a calc-notebook finding if the notebook is wrong).

**P-11 Use-case walks UW-1 to UW-6** (UC-001 to UC-006; the M5 part of C-4).
Inputs: the P-0 worktree; the user guide at the docs commit; `results/gatool/` for UW-5 and UW-6. For each walk I follow the user guide's section for that task and type its commands, adapted only by the output folder. Common pass conditions: each command the guide gives works as written (else a docs-gap finding); exit codes, warnings and files are as stated (else a defect finding citing the behaviour row); every new run file carries the M5 commit with no `-dirty` and its core's frozen identifier.
- **UW-1 Run a preset (UC-001; B-2.1, B-2.3, B-2.9, B-3.28, B-4.1, B-4.3, B-5.9).**
  1. `python3 -m gatool check --preset ssga`.
  2. `nohup python3 -m gatool run --preset ssga --out /home/user/gatool-proto/m5/out/uw1/a > /home/user/gatool-proto/m5/logs/uw1.log 2>&1`, with no `--workers` (one process; estimated about 21 minutes; measured 10.8 minutes at M5).
  3. List the folder; read the run files and the summary.
  4. `sha256sum` every file but `summary.*`; run step 2's command again; `sha256sum` again.
  5. Make `/home/user/gatool-proto/m5/out/uw1/b`, copy into it `/home/user/gatool-proto/m5/wt/results/gatool/240/ref/run_seed0.json`, record `sha256sum` of the folder's files, and run `python3 -m gatool run --preset ssga --out /home/user/gatool-proto/m5/out/uw1/b`; `sha256sum` again.
  Pass: step 1 shows `run.workers = 1` and seeds 0 to 9; step 2 exits 0; step 3 finds `run_seed0` to `run_seed9` (`.json` and `.txt`), `summary.json` and `summary.txt`, each run file with `bwr-toy-2.2.0+data.ad4809074f80`, `verified` true, no W1 and no W3; step 4 exits 0, prints one skip line per seed, and every hash is unchanged; step 5 exits 2 with E9 naming the file, and every hash is unchanged.
- **UW-2 Combination on a larger core (UC-002; B-2.4, B-3.1, B-5.1, B-5.17, B-5.20).**
  1. `nohup python3 -m gatool run --variant cp+ss+spe --core 560 --seeds 0 --out /home/user/gatool-proto/m5/out/uw2/a > /home/user/gatool-proto/m5/logs/uw2.log 2>&1` (estimated about 8 minutes; measured 11.0 minutes for the 560 seed at M5).
  2. `python3 -m gatool run --variant spe --core 560 --out /home/user/gatool-proto/m5/out/uw2/b`.
  Pass: step 1 exits 0, prints W1 once (no stored results for this combination on this core) and W4 once (one seed), stores both in the run file, with `verified` false and `bwr-toy-2.2.0+data.dcbc85aa4eff`; step 2 exits 2 with E1 and writes no file.
- **UW-3 Parameters and figures of merit (UC-003; B-2.2, B-2.5, B-2.6, B-3.3, B-3.10, B-5.6, B-5.11, B-5.19).**
  1. Write `/home/user/gatool-proto/m5/out/uw3/cfg.toml` for variant `ss` with `ga.n_gen = 5`, `fom.sdm.role = "appeal"`, the asymmetric form on `fom.pbpr` (key and value as S-Table 4 names them) and `ss.top_k_elite = 3`.
  2. `python3 -m gatool check /home/user/gatool-proto/m5/out/uw3/cfg.toml`.
  3. `python3 -m gatool run /home/user/gatool-proto/m5/out/uw3/cfg.toml --seeds 0 --out /home/user/gatool-proto/m5/out/uw3/a`.
  4. `python3 -m gatool check --variant ss --set ga.n_gen=5 --set fom.sdm.role=appeal --set <the PBPR form> --set ss.top_k_elite=3`.
  5. `python3 -m gatool check --variant ref --set ss.k_mate=<any in-range value>`.
  6. `python3 -m gatool check --variant ss --set <the asymmetric form on a figure that S-Table 4 gives no limit>`.
  Pass: step 2 exits 0 and prints the four values and W3 once; step 3 exits 0 and the run file's configuration holds the four values and W3; step 4 gives the configuration hash of step 2; step 5 exits 2 with E6; step 6 exits 2 with E11.
- **UW-4 Choose the fuel types (UC-004; B-2.7, B-3.17 to B-3.21, B-4.2, B-5.13, B-5.15).**
  1. From the 240 data file (as `check` prints it), list the fresh-type records with `enrichment_wt_pct` 4.5 to 4.9 and `n_gd_rods` above 0; call the list S, in data-file order.
  2. `python3 -m gatool run --variant cp --fresh-types <S> --seeds 0 --out /home/user/gatool-proto/m5/out/uw4/cp`, and the same with `--variant ref` into `uw4/ref`.
  3. `python3 -m gatool check --variant cp --fresh-types <S plus a name not in the file>`.
  4. `python3 -m gatool check --variant cp+spe --fresh-types <S> --set spe.frozen_design=A` (A is not in S).
  Pass: step 2 exits 0 for both; each identifier has a selection part; each reported design's `n_fresh_by_type` has one entry per type of S, in S's order, zeros included, summing to `n_fresh`; the summary has one count per type; W3 is given (a selection); step 3 exits 2 with E13, listing the defined types; step 4 exits 2 with E15.
- **UW-5 Compare runs (UC-005; B-4.4 to B-4.7, B-5.22).**
  1. `python3 -m gatool compare /home/user/gatool-proto/m5/wt/results/gatool/240/ref /home/user/gatool-proto/m5/wt/results/gatool/240/cp+ss+spe` with an output folder under `/home/user/gatool-proto/m5/out/uw5/a` (option as `compare --help` gives).
  2. From the run files, recompute the second configuration's mean F_ref, its Welch t on F_ref against the first, its PBPR-limit count and its count of extrapolated reported designs.
  3. `python3 -m gatool compare /home/user/gatool-proto/m5/wt/results/ssga-bwr /home/user/gatool-proto/m5/wt/results/afga` (stored module runs, both on toybwr 2.0.0's identifier), output under `uw5/b`.
  4. `python3 -m gatool compare <240/ref> <560/ref>` (two identifiers), output under `uw5/c`.
  Pass: step 1 exits 0 and writes a table with F_ref, EFPD, cost, PBPR, SDM, one column per fresh type, cost per 100 EFPD, the thermal-limit block, Welch t against the first configuration, the mean best F_ref by generation and the extrapolation counts, and a figure; step 2's figures equal the table's at its printed digits; step 3 exits 0 with per-type counts read from the stored keys; step 4 exits 2 naming both identifiers and writes no table.
- **UW-6 Switch off a heuristic (UC-006; B-3.12, B-3.13, B-5.19).**
  1. `python3 -m gatool run --variant ref --set heuristics.checkerboard=false --set heuristics.twice_burned_periphery=false --seeds 0 --out /home/user/gatool-proto/m5/out/uw6/ref`.
  2. The same with `--variant cp` into `uw6/cp`.
  Pass: both exit 0; W3 printed once and stored; `verified` false; the reported design has `valid` true and `invalid_reasons` empty. P-6 (e) covers the 20 seeds of the demonstrations with the heuristics off.

**P-12 QA's notebook reruns at M5** (FZ-2a, FZ-2b one case, FZ-2c, FZ-3b, FZ-4; C-1 one cell per core). Run by the QA Reviewer, listed so that every M5 check has a procedure.
Inputs: `build/calcs/toybwr_identity.md` and `preset_match.md` (Section 9 of each and BN-M4.4's "How to run it"), `run_matrix.md`; the commits they name.
1. Follow each notebook's Section 9 for the cells named.
2. Compare every printed figure with the notebook's.
Pass: every figure equal at the printed digits; else a calc-notebook finding.

**P-13 C-4, the general docs review** (C-4; B-4.11; AC-7). Run at M6 by the QA Reviewer and the Liaison; at M5, P-11's walks exercise the user guide. Steps and pass rule: Section 8's C-4 row, item by item against M4.6's list.

**P-14 C-7, delivery** (C-7; B-6.9). Run at M7 by the Release Manager and the Liaison.
1. Open PR 18's file list. 2. Check that it holds the code, `tests/`, `results/gatool/`, the docs and the release notes, and that no other PR carries this work.
Pass: one PR with all five; this cannot be checked before M7.

**Regression tests for my findings.** F-0097 and F-0136 asked for spec text, not a product change, so neither needs a regression test. Any finding assigned to me at M5 gets one in `test_plan_m5.py`, run by P-1.

## 14. Test and check ids by M5 procedure

| Procedure | Ids | When | Run by |
|---|---|---|---|
| P-0 | Setup; FZ-1 (confirmed) | M5, first | TE |
| P-1 | T1.a, T1.b, T1.c, T1.d, T2 to T15, T17 (run), T18, T19, T20, ED-1 to ED-10, T21 to T33, T36, T37, regression tests | M5 | TE |
| P-2 | T16 (with FZ-3b and FZ-4 repeated) | M5 | TE |
| P-3 | T17 (diff), T34, T35, FZ-1, FZ-5 (confirmed) | M5 | TE |
| P-4 | FZ-3a | M5 | TE |
| P-5 | C-1, C-1.0 to C-1.5, FZ-6 | M5, after the results commit | TE |
| P-6 | C-2 | M5, after the results commit | TE |
| P-7 | GI-1 | M5 | TE |
| P-8 | C-3 (grep part) | M5 | TE (QA reviews the register) |
| P-9 | C-5 | M5, after the listings | TE |
| P-10 | C-6 | M6 | TE (spot-check); QA |
| P-11 | UW-1 to UW-6; C-4 (M5 part) | M5, after the results commit and the user guide v2 | TE |
| P-12 | FZ-2a, FZ-2b, FZ-2c, FZ-3b, FZ-4; C-1 (one cell per core) | M5 | QA |
| P-13 | C-4 | M6 | QA; Liaison |
| P-14 | C-7 | M7 | Release Manager; Liaison |
