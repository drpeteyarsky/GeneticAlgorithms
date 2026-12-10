---
id: TEST-RESULTS-M5
type: test-results
author_role: test-engineer
milestone: M5.2
version: 1
status: draft
owner: team
inputs: [TEST-PLAN-001 v5 (Sections 13 and 14), D-0010, decision #20, SPEC-TECH-001 v9, SPEC-BEH-001 v8, BRIEF-001 version 2, BN-M4.4 (with its addendum), BN-M4.5, BN-M4.5a, CALC-run_matrix v2, CALC-loading_gene_gaussian, CALC-preset_match, CALC-toybwr_identity, DOCS-GEN-001 v4 (user guide), DOCS-GEN-002 v4 (programmer's manual, Appendices A to K), P-1 map (M5.1), F-0155 to F-0158]
visible_to: [team-lead, test-engineer, engineer, qa-reviewer, liaison, technical-writer, release-manager]
---
# Results M5 (M5.2): test plan v5 executed at the M5 commit

## Header

| Item | Value |
|---|---|
| M4.5 commit (code under test) | `73bf5bc96c2fc9827e382d15fbe3c0326798d35d` |
| Results commit (`results/gatool/`, 410 seeds) | `981212c074f6a4f9a29159e92c67b335362b3a14` (an ancestor of the M5 commit) |
| M5 commit (worktree of every procedure) | `531e477a57667139881f7905d07e4aa9bddda007` (test-only; `git diff --quiet 73bf5bc 531e477 -- gatool ssga toybwr requirements.txt` exits 0) |
| Docs commit (P-9; the user guide for P-11) | `fab0dbff1b7ee2107d3e303a9fa10dd1825d3d84` ("D-0010 group A returns": appendices A to K, user guide and programmer's manual version 4, glossary v2) |
| User guide walked | **version 4** (DOCS-GEN-001 v4, committed in fab0dbf before I started) |
| `toybwr.version.MODEL_VERSION` | `2.2.0` (toybwr at 576c314; `git diff --stat 576c314 531e477 -- toybwr` is empty) |
| 240 identifier | `bwr-toy-2.2.0+data.ad4809074f80` |
| 560 identifier | `bwr-toy-2.2.0+data.dcbc85aa4eff` |
| 764 identifier | `bwr-toy-2.2.0+data.8493e4f321f0` |
| Worktree | `/home/user/gatool-proto/m5/wt`, detached at 531e477; `gatool` and `toybwr` imported from it |
| Environment | Python 3.13.18; numpy 2.5.3, scipy 1.18.1, matplotlib 3.11.2, pytest 9.1.1; `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS` = 1; 4 cores. I was the only computing agent, so I used 4 worker processes at most (`GATOOL_SLOW_WORKERS` 3 for P-1 beside UW-1's one process; 4 for P-2) |
| Logs and new run folders | logs: `/home/user/gatool-proto/m5/logs/te-b/`; run folders: `/home/user/gatool-proto/m5/out/te-b/`; my scripts outside the repo: `/home/user/gatool-proto/m5/scripts/` (`import_scan.py`, `p6_demo.py`, `p9_supplement.py`) |
| Date | 2026-12-10 |

I committed, pushed and edited nothing in the repo or in `results/`. P-4's two worktrees (`w20` with dbd6484's `toybwr/`, `w73` at 73bf5bc) were removed after use. The docs worktree `/home/user/gatool-proto/m5/wt-docs` (fab0dbf) and the M5 worktree stay for reruns.

**Summary.** Every test and check id that test plan v5 Section 14 assigns to me at M5 has a row below. All pass except **C-5 (P-9)**, which fails on one documentation point: the three `ssga` modules have excerpts only, not whole listings (F-0188, docs-gap, minor). S§9.2 on the 560 and 764 cores is **not met; recorded as Pete decided, decision 20** in all 24 cells. That is a result, not a test failure (test plan v5 Section 8.1, pass rule item 2), so I raised no finding for it. P-10, P-12, P-13 and P-14 are not mine here.

# Results M5

## P-0 Setup and environment record (Setup; FZ-1 confirmed)

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| Setup (P-0) | Pass | Step 1: `rev-parse` gives the three hashes in the header. Step 2: `git diff --quiet 73bf5bc 531e477 -- gatool ssga toybwr requirements.txt` gives exit 0. Step 3: `worktree add --detach /home/user/gatool-proto/m5/wt 531e477`; `status --porcelain -- gatool ssga toybwr` is empty. Step 4: `git diff --stat 576c314 531e477 -- toybwr` is empty. Step 5: Python 3.13.18; `gatool` from `/home/user/gatool-proto/m5/wt/gatool/__init__.py`, `toybwr` from `/home/user/gatool-proto/m5/wt/toybwr/__init__.py`, `MODEL_VERSION` 2.2.0. `check --variant ref --core <c>` prints the three identifiers in the header. Pass conditions (a) to (d) hold, so M5 goes on | — |

## P-1 Automated suite

Step 1: `pytest --collect-only` collects 667 tests (`logs/te-b/collect.txt`): 580 before the M5 commit plus 87 nodes of `test_plan_m5.py`.

Step 2: the map of every id to its pytest nodes is the M5.1 map (`_runs/D-0010-test-engineer-b/inputs/p1-map.md`, made in the dev worktree before the M5 commit). I checked it again against my own collection (`logs/te-b/p1-mapcheck.log`). All 52 ids are mapped (T1.a to T1.d, T2 to T20 with 8a, 8b, 9a, 9b, ED-1 to ED-10, T21 to T37). Every mapped function has the node count the map gives. No id has no node. There are 277 nodes outside `tests/gatool/` (T17, T36).

Step 3: was done at M5.1 (the map's step 3). It found three items with no asserting test (T5's periphery-on rule 3, ED-8, ED-9) and added tests for them to `test_plan_m5.py`, which is in the M5 commit.

Step 4: `GATOOL_SLOW=1 GATOOL_SLOW_WORKERS=3 nohup python3 -m pytest -q -rs -p no:cacheprovider tests --deselect tests/gatool/test_preset_match.py`. Result: **656 passed, 6 skipped, 5 deselected in 1084.25 s** (`logs/te-b/p1.log`). That is 0 failed and 0 errors; 656 = 569 (BN-M4.5a) + 87 (the M5 commit's new nodes). The six skips are exactly BN-M4.5a's: `test_presets.py:99` and `:138` (specpga identity, with a reason naming decision #16), `test_wiring.py:136` ×3 (`no_adjacent_once` is a CP-genome rule), and `test_bwr_toy_adapter.py:694` (toybwr adapter tag). The 5 deselected nodes are `test_preset_match.py` (P-2).

Step 5: `python3 -m pytest -q -p no:cacheprovider toybwr/tests` gives **555 passed, 10 skipped in 42.82 s** (`logs/te-b/p1-toybwr.log`), as BN-M4.4 gives.

Each row below passes because every node mapped to it passed (no node failed; the only skipped nodes are the six above).

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| T1.a Validation, fuel and selection codes | Pass | 26 nodes (`test_fuel.py`, `test_validation.py`) passed; `p1.log` | — |
| T1.b Validation, gene codes | Pass | 7 nodes passed | — |
| T1.c Validation, every other code | Pass | 56 nodes passed (`test_validation.py`, `test_hardening.py`, warnings once by CLI and Python) | — |
| T1.d Validation after the freeze | Pass | 8 nodes passed (`test_freeze_entry`, the five presets on the frozen identifier, the `specpga` guard branch, loading gene never verified) | — |
| T2 Wiring | Pass | 52 nodes passed | — |
| T3 Every core | Pass | 4 nodes passed (12 combinations × 240, 560, 764, short configuration) | — |
| T4 Fuel library | Pass | 4 nodes passed | — |
| T5 Heuristics | Pass | 23 nodes passed, including `test_t27_rule3_periphery_off_and_t5_on` (rule 3 never fires with the periphery on) | — |
| T6 Determinism | Pass | `test_workers_same_result` passed with `GATOOL_SLOW=1` | — |
| T7 Reported design | Pass | 7 nodes passed | — |
| T8a Selection, reference genome | Pass | 9 nodes passed | — |
| T8b Selection, CP genome | Pass | 6 nodes passed (all eight `cp` combinations) | — |
| T9a Fuel data | Pass | 23 nodes passed | — |
| T9b Fresh genes | Pass | 16 nodes passed | — |
| T10 Preset identity | Pass | 7 nodes: 5 passed, and the 2 `specpga` identity cases skipped with a reason naming decision #16 (the expected result at M5) | — |
| T11 Resume | Pass | 15 nodes passed | — |
| T12 Untried options | Pass | 6 nodes passed | — |
| T13 Worker failure | Pass | `test_worker_error` passed | — |
| T14 Extrapolation flags | Pass | 10 nodes passed | — |
| T15 Compare | Pass | 11 nodes passed | — |
| T17 Repo tests (run) | Pass | 277 nodes outside `tests/gatool/`: 276 passed and 1 skipped (the toybwr adapter tag case, one of BN-M4.5a's six expected skips) | — |
| T18 toybwr 2.2.0 interface | Pass | 16 nodes passed (default `cpga` seed 0 equals the stored run) | — |
| T19 Folders and the dirty flag | Pass | 6 nodes passed | — |
| T20 BLAS threads and start method | Pass | 4 nodes passed | — |
| ED-1 Equal shares | Pass | `test_even_draw_counts_and_values` passed | — |
| ED-2 Start on the type's loadings | Pass | same node passed | — |
| ED-3 Unpickable never drawn | Pass | 2 nodes passed | — |
| ED-4 Where it applies | Pass | `test_even_draw_where_it_applies` passed | — |
| ED-5 Same random stream | Pass | 3 nodes passed | — |
| ED-6 No extra state | Pass | 2 nodes passed | — |
| ED-7 Old gene untouched | Pass | 5 nodes passed | — |
| ED-8 Heuristics in generation 0 | Pass | 6 nodes passed (`test_ed8_generation0_meets_heuristics`, rules on and off, 3 cores) | — |
| ED-9 Prototype reproduced | Pass | 2 nodes passed (the committed run file and the slow rerun) | — |
| ED-10 One pickable type | Pass | 2 nodes passed | — |
| T21 `list` | Pass | `test_t21_list` passed | — |
| T22 Entry points agree | Pass | 3 nodes passed | — |
| T23 Defaults | Pass | 17 nodes passed | — |
| T24 Per-core normalizations | Pass | 6 nodes passed | — |
| T25 Combination rules of S§4.2 | Pass | 7 nodes passed | — |
| T26 SPE schedule forms | Pass | 5 nodes passed | — |
| T27 Batch-map rule 3, periphery off | Pass | 3 nodes passed | — |
| T28 Feasibility count | Pass | 7 nodes passed | — |
| T29 PBPR-limit block | Pass | 6 nodes passed | — |
| T30 Summary | Pass | `test_t30_summary` passed | — |
| T31 Run-file content | Pass | 5 nodes passed | — |
| T32 Fitness uses the cycle length unchanged | Pass | 2 nodes passed | — |
| T33 No hard-coded type names | Pass | 12 nodes passed | — |
| T36 Variant modules unchanged | Pass | `test_t36_variant_modules_unchanged`, T10's nodes and T17's nodes passed (the 2 `specpga` identity skips are T10's expected skips) | — |
| Regression tests | Pass (none due) | No finding was assigned to me for a fix at M5; F-0097 and F-0136 need none (test plan v5 Section 13.2) | — |

## P-2 T16, the preset match

`GATOOL_SLOW=1 GATOOL_SLOW_WORKERS=4 nohup python3 -m pytest -q -s -p no:cacheprovider tests/gatool/test_preset_match.py`: **5 passed in 1300.47 s** (`logs/te-b/p2.log`). The printed preset lines:

```
test 16 reference: pass; F_ref t +0.00, L_efpd t +0.00, cost t +0.00, pbpr t +0.00, sdm t +0.00; g10 +0.00 SE, g25 +0.00 SE, g50 +0.00 SE, g75 +0.00 SE; rerun seeds none; reported designs with efpd_extrapolated true: 0; models ['bwr-toy-2.2.0+data.ad4809074f80']
test 16 cpga: pass; F_ref t +0.00, L_efpd t +0.00, cost t +0.00, pbpr t +0.00, sdm t +0.00; g10 +0.00 SE, g25 +0.00 SE, g50 +0.00 SE, g75 +0.00 SE; rerun seeds none; reported designs with efpd_extrapolated true: 0; models ['bwr-toy-2.2.0+data.ad4809074f80']
test 16 afga: pass; F_ref t +0.00, L_efpd t +0.00, cost t +0.00, pbpr t +0.00, sdm t +0.00; g10 +0.00 SE, g25 +0.00 SE, g50 +0.00 SE, g75 +0.00 SE; rerun seeds none; reported designs with efpd_extrapolated true: 0; models ['bwr-toy-2.2.0+data.ad4809074f80']
test 16 ssga: pass; F_ref t +0.00, L_efpd t +0.00, cost t +0.00, pbpr t +0.00, sdm t +0.00; g10 +0.00 SE, g25 +0.00 SE, g50 +0.00 SE, g75 +0.00 SE; rerun seeds none; reported designs with efpd_extrapolated true: 0; models ['bwr-toy-2.2.0+data.ad4809074f80']
test 16 specpga: pass; F_ref t -0.90, L_efpd t +0.78, cost t +0.85, pbpr t +0.68, sdm t -0.63; g10 +0.10 SE, g25 -0.23 SE, g50 -0.37 SE, g75 -1.43 SE; rerun seeds none; reported designs with efpd_extrapolated true: 9; models ['bwr-toy-2.2.0+data.ad4809074f80']
```

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| T16 Presets, S§9.1 (with FZ-3b and FZ-4 repeated) | Pass | (a) 5 passed. (b) Every preset line says pass. (c) Every printed figure equals BN-M4.4's at the printed digits: the four module presets give t +0.00 and +0.00 SE throughout; `specpga` gives t −0.90, +0.78, +0.85, +0.68, −0.63 and generations +0.10, −0.23, −0.37, −1.43 SE, with no rerun and 9 extrapolated reported designs. (d) AC-3 is met for all five presets (F-0097 closed). The test also checks that `VERIFIED_240_IDS` lists `cp+spe` for the frozen identifier | — |

## P-3 Repository checks

Log: `logs/te-b/p3.log`. B = `git merge-base 73bf5bc origin/main` = `c705670740c6e7504f85ab5ae6aeee61051ffdda`.

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| T17 Repo tests (diff part) | Pass | `git diff --stat $B 531e477 -- tests ':(exclude)tests/gatool'` prints nothing | — |
| T34 Packages | Pass | `git diff --stat $B 531e477 -- requirements.txt` prints nothing. `import_scan.py` on `gatool/` lists only standard-library modules, numpy, matplotlib and the repo's own packages: "OTHER: 0", exit 0. The pytest node `test_t34_packages` also passed (P-1) | — |
| T35 toybwr untouched | Pass | `git diff --stat 576c314 73bf5bc -- toybwr` and `git diff --stat 576c314 531e477 -- toybwr` print nothing; `test_t35_toybwr_untouched` passed (P-1) | — |
| FZ-1 Record the toybwr version (confirmed) | Pass | The toybwr diff is empty, `MODEL_VERSION` 2.2.0, toybwr imported from the worktree's own `toybwr/`, and the three identifiers equal BN-M4.4's (P-0) | — |
| FZ-5 Freeze commit (confirmed) | Pass | `git diff --stat 88d908d 73bf5bc -- gatool ssga toybwr` gives `gatool/cli.py` (22), `gatool/runner.py` (5), `gatool/settings.py` (11): 3 files, 25 insertions, 13 deletions, as BN-M4.5a records. In `git show 73bf5bc:gatool/settings.py` (lines 41 and 49 to 52), `VERIFIED_240` = {ref, cp, af, ss, cp+spe}; the 2.0.0 identifier `bwr-toy-2.0.0+data.4b40e548443b` maps to all five, and `bwr-toy-2.2.0+data.ad4809074f80` maps to `ref`, `cp`, `af`, `ss` and `cp+spe`. No identifier has a selection part | — |

## P-4 FZ-3a again: four presets on toybwr 2.0.0 and on the frozen toybwr

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| FZ-3a Identity, four presets | Pass | Step 1: worktree `/home/user/gatool-proto/m5/w20` at 73bf5bc, then `git checkout dbd6484 -- toybwr` inside it only; the other side is a worktree at 73bf5bc (`w73`). Step 2: in w20, `toybwr` comes from `w20/toybwr/__init__.py` with `MODEL_VERSION` 2.0.0. Step 3: `run --preset <p> --seeds 0 --workers 1` for `reference`, `cpga`, `afga` and `ssga` on both sides; all exit 0, about 1.2 to 1.7 minutes each (`logs/te-b/p4-w20.log`, `p4-w73.log`; folders `out/te-b/fz3a/{w20,w73}/<p>`). Step 4: `cmp_identity.py` prints "identical: True" and exits 0 for all four (`logs/te-b/p4-cmp.log`; 2,904 to 4,036 compared leaves). The only differing fields are those allowed: `model_version`, `config.fuel.descriptors`, `config.fuel.loadings`, `config.fuel.source`, `git_commit` (w20 is `-dirty`), `time_s` and `config.run.out`. `verified` is True on both sides, with no W1 on either, and `warnings` is W4 on both. `gene_equal` is True; `efpd_extrapolated` (reported and fittest) is false on both sides; the summaries' `n_efpd_extrapolated` are 0 and 0. Step 5: both worktrees were removed with `git worktree remove --force` | — |

## P-5 C-1, the run matrix and S§9.2

Command: `nohup python3 tests/gatool/check_s92.py /home/user/gatool-proto/m5/wt/results/gatool /home/user/gatool-proto/m5/out/te-b/p5/s92.json --notebook /home/user/gatool-proto/m5/wt/.devteam/gatool/build/calcs/run_matrix.md --workers 2`. It took about 5 minutes. Log: `logs/te-b/p5.log`; tables: `out/te-b/p5/s92.json.md`. The script prints `gatool` and `toybwr` from the M5 worktree. The notebook is `run_matrix` version 2 (identical to the copy in my inputs).

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| C-1.0 Matrix complete and frozen | Pass | 360 complete run files: seeds 0 to 9 for the 12 combinations on 240, 560 and 764. Every file carries 73bf5bc with no `-dirty`, its core's frozen identifier, and a stored hash equal to its configuration's hash. There is one identifier per table on each core. Every compare table's extrapolation count equals the run files' count: on 240, `cp+spe` 7, `cp+af+ss` 1, `cp+af+spe` 9, `cp+ss+spe` 9, `cp+af+ss+spe` 10, others 0; on 560, `cp` 1, `cp+af` 2, each `spe` combination 10, others 0; on 764, each `spe` combination 10, others 0. Per-seed times are printed, and chunk times are in `run_matrix` Section 7.3 | — |
| C-1.1 Decoder rules in every cycle (part 1) | Pass | All 240 reported designs on 560 and 764 are valid with `invalid_reasons` empty, and their checker records equal the stored `valid` and `invalid_reasons`. Every genome record round trip holds, and every design is also valid over 24 cycles. Part 1 is a plain "pass" in all 24 cells. "Invalid designs: none" on both cores | — |
| C-1.2 Settling test (part 2) | Pass (lines present and equal to the notebook) | Consistency: 120 of 120 designs per core have F_ref and EFPD equal to the run file's exactly (largest difference 0.0e+00); none is left out. Settled seeds per combination: 560 has `ref` 1, `ss` 2, `cp+af+spe` 1, the others 0; 764 has 0 in all 12. So part 2 does not pass in any of the 24 cells. Each of the 24 cells is recorded under Section 8.1 item 2 as "not met; recorded as Pete decided (decision 20; F-0155 to F-0158, closed)": F-0155 covers 560 and F-0156 covers 764 | — (decision #20) |
| C-1.3 Best F_ref above the reference pattern (part 3) | Pass (lines present and equal to the notebook) | Bars: 560 reference pattern F_ref 781.9015; 764 743.9366. On 560, part 3 does not pass in any of the 12 cells (seeds above the bar: 3, 0, 5, 8, 2, 0, 2, 3, 1, 4, 7 and 6 of 10, in Table 2 order). On 764 it passes in 10 cells; it does not pass for `af` (9 of 10; lowest margin −1.5538) or `cp+af` (5 of 10; −6.8723). Each cell that does not pass is recorded as "not met; recorded as Pete decided (decision 20; F-0155 to F-0158, closed)": F-0157 covers 560 and F-0158 covers 764 | — (decision #20) |
| C-1.4 Reference-pattern extrapolation lines (part 4) | Pass | 560: `L_efpd` 1081.68, `L_extrapolated` True, 396.90 EFPD past the window (4.06 steps, bin 4 to 6), equal to toybwr's `L_extrap_efpd` within 6e-14. 764: 1146.28, True, 461.49 EFPD past (4.72 steps, bin 4 to 6). Both equal M3.4b Cell R1 within 0.01 EFPD. The window-end line (560: 781.2613; 764: 743.1922) appears for every cell that fails part 3, and it never turns a fail into a pass. Its "clears" statements agree with their numbers. The stored extrapolated counts equal the recounts at 8 and 24 cycles | — |
| C-1.5 Generation-0 improvement (part 5) | Pass | Every history has a generation-0 entry. All 24 cells are reported; the mean improvement is +14.09 to +52.20. Only one seed has a non-positive improvement: 764 `cp+af` seed 0, listed under "negative (seeds)" as the notebook lists it. This is a report, not a pass criterion | — |
| C-1 Run matrix and S§9.2 (overall) | Pass | Section 8.1 pass rule item 1: C-1.0 passes; C-1.1 passes; every seed passes C-1.2's consistency step; every line of C-1.2 to C-1.5 is present for all 24 cells. Notebook comparison: **374 lines** of `run_matrix` v2 Section 7.5 compared number by number, **0 differences** (part 1: 24; part 2: 24; unsettled seeds: 236; part 3: 24; part 4: 24 + 2 reference-pattern lines; part 5: 24; verdict: 12; summary lines: 4). Script exit: "C-1 pass rule item 1: pass"; "Findings to raise: none" | — |
| FZ-6 After the freeze | Pass | As C-1.0: every M4.5 run file carries 73bf5bc with no `-dirty` and the frozen identifier, with one identifier per table. P-6 gives the same for the 50 demonstration files | — |

**S§9.2 verdict per combination and core (B-3.33; AC-6's S§9.2 part).** No cell is *met*, and no cell is not met through part 1 or a consistency failure.

| Combination | 560: part 1 | part 2 | part 3 | S§9.2 | 764: part 1 | part 2 | part 3 | S§9.2 |
|---|---|---|---|---|---|---|---|---|
| `ref` | pass | FAIL | FAIL | not met | pass | FAIL | pass | not met |
| `cp` | pass | FAIL | FAIL | not met | pass | FAIL | pass | not met |
| `af` | pass | FAIL | FAIL | not met | pass | FAIL | FAIL | not met |
| `ss` | pass | FAIL | FAIL | not met | pass | FAIL | pass | not met |
| `cp+spe` | pass | FAIL | FAIL | not met | pass | FAIL | pass | not met |
| `cp+af` | pass | FAIL | FAIL | not met | pass | FAIL | FAIL | not met |
| `cp+ss` | pass | FAIL | FAIL | not met | pass | FAIL | pass | not met |
| `af+ss` | pass | FAIL | FAIL | not met | pass | FAIL | pass | not met |
| `cp+af+ss` | pass | FAIL | FAIL | not met | pass | FAIL | pass | not met |
| `cp+af+spe` | pass | FAIL | FAIL | not met | pass | FAIL | pass | not met |
| `cp+ss+spe` | pass | FAIL | FAIL | not met | pass | FAIL | pass | not met |
| `cp+af+ss+spe` | pass | FAIL | FAIL | not met | pass | FAIL | pass | not met |

Every *not met* cell is "not met; recorded as Pete decided (decision 20; F-0155 to F-0158, closed)". The finding for each part is:
- 560 part 2: F-0155 (all 12 combinations).
- 560 part 3: F-0157 (all 12).
- 764 part 2: F-0156 (all 12).
- 764 part 3: F-0158 (`af`, `cp+af`).

`run_matrix` v2 reports each of these cells as T§9.1 says (0 differences with my lines), and one of F-0155 to F-0158 covers each one. So I raise no finding (Section 8.1, pass rule item 2).

## P-6 C-2, the parameter-set demonstrations

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| C-2 Parameter-set demonstrations | Pass | `p6_demo.py` on `results/gatool/240-demo` (`logs/te-b/p6.log`). (a) Each of the five folders holds `run_seed0` to `run_seed9` (`.json` and `.txt`) and a summary: 50 complete run files. Each file's `seed` field equals its name, and its history starts at generation 0. (b) Every file carries `git_commit` 73bf5bc with no `-dirty` and `bwr-toy-2.2.0+data.ad4809074f80`. (c) Each folder has one stored hash, and it equals the hash that `check --variant <v> --set <change>` gives in the worktree: `cp+ss+spe_pbpr-worst` 62047d2380659f91 (`fom.pbpr.states = "worst"`); `cp+ss+spe_fresh-first` 7f751c08ddb2b85d (`spe.stages = [["fresh"], ["move", "fresh", "dmax"]]`); `cp+ss+spe_top-k-elite-3` 66cfee8212ca349c (`ss.top_k_elite = 3`); `ref_heuristics-off` 38bf1547569eb12b and `cp_heuristics-off` a9c729bd52eb7b83 (both heuristics false). W3 names only that parameter. (d) W3 is in every file's warnings. The files also carry W4 and their waves' `config.run.seeds` ((0,1), (2,3,4,5), (6,7,8,9) or (0,1,2,3), (4,5,6,7), (8,9)), which do not count against a file (F-0141, closed). (e) Every reported design is valid with `invalid_reasons` empty, including the 20 seeds with the heuristics off (UC-006). (f) `240-demo/comparison/comparison.txt` names each parameter set (folder name and "= <variant>") and shows one identifier, `bwr-toy-2.2.0+data.ad4809074f80`; the figure `fitness_vs_generation.png` is there | — |

## P-7 GI-1 recomputed (information)

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| GI-1 Gaussian mutation and the A share | Pass (information) | `run --variant cp --set 'cp.mutation="gaussian"' --seeds 0-4 --workers 2 --out out/te-b/gi1` exits 0 in 5.1 minutes and warns W1 and W3 (`logs/te-b/p7.log`). Every file carries 531e477 and the 240 frozen identifier. Reported designs' A counts: seeds 0 to 4 give {A 10, B 12}, {12, 9}, {11, 10}, {8, 14}, {9, 11}. **A share = 50/106 = 0.472** (`logs/te-b/p7-share.log`). This equals the notebook's 0.472 (`loading_gene_gaussian.md`, the same per-seed counts). It is not above 0.7, so no finding; and since it equals the notebook's share, no rerun at eb8ba5c is needed | — |

## P-8 C-3, the shortcut register (grep part)

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| C-3 Shortcut register (grep part) | Pass | `git grep -n "shortcut:" 73bf5bc -- gatool ssga benchmarks tests` finds 11 markers (`logs/te-b/p8-grep.txt`). **Keep rows:** 1a `settings.py:77`; 1c `fom.py:92`; 1d `fom.py:67`; 2a `settings.py:39`; 3d `settings.py:641`; 4 `tests/gatool/data/fuel3.toml:2`; 6c `settings.py:493`; 6d `loop.py:119`; 6f `runner.py:131`. Each marker names its limit, and the reason is in BN-M4.1's T§5 disposition table. Rows 2c and 6g have no product code, so no marker is possible; BN-M4.1 records "none possible" with the reason (quick-dev script, not ported). **Replace rows:** each has a test of this plan that passed in P-1, and no marker claims the old shortcut: 1b (T15 `test_one_pbpr_limit`), 1e (T15 generation columns), 1f (T19 `test_version_and_git_flag`), 2b (C-1.0), 3a (T1.a E13, E14, E16), 3b (T1.c TOML file, line and column), 3c (T15 `test_compare_names_unreadable_file`), 3e (T13), 3f (T5 `test_check_ref`, `test_check_cp`), 6a (T9b), 6b (T9a), 6e (T12), 7 (T27; the user guide's rule-3 example), 8 (T15 figure), 9 (T28), 10 (T15 stored A and B reader), 11 (T1.c warnings once). Rows 5 and 6g need nothing. **Markers not in T§5:** `runner.py:290` (no lock against two runs into one folder) maps to the "Known limitations" of BN-M3.3, BN-M4.1 and BN-M4.3a, and to the user guide's Section 11.4 and Limitation 7. `tests/gatool/test_presets.py:131` maps to F-0122. Every row holds, and every marker maps. I read the build notes M3.3, M4.1 and M4.3a at the M5 commit, the build notes that P-8 names as inputs | — |

## P-9 C-5, the source listings

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| C-5 Source listings | **Fail** | In the docs worktree (fab0dbf), I ran `python3 tests/gatool/check_listings.py /home/user/gatool-proto/m5/wt-docs --manual <wt-docs>/.devteam/gatool/docs/general/programmers-manual.md --docs <wt-docs>/.devteam/gatool/docs/appendices/PM-*.md <wt-docs>/.devteam/gatool/docs/general/user-guide.md`. The docs are under `.devteam/gatool/docs/`, not the script's default `docs/general/`. It exits 1 with 9 failures (`logs/te-b/p9.log`). The 10 modules of `gatool/` and `benchmarks/gatool_matrix.py` are listed whole and equal their files line for line, numbered from 1. My supplement `p9_supplement.py` (`logs/te-b/p9-supp.log`) checks each sub-listing, including Appendix A's two modules, and 27 line references; all 27 resolve, and each one that names a function lies inside that function's span. **The failure:** `ssga/reference_ga.py`, `ssga/cpga.py` and `ssga/specpga.py` have only excerpts in Appendix J (11 excerpts, each equal to the file over its range with the module's line numbers), not a whole listing. So "every module has exactly one appendix … every listing equals its file line for line with numbers from 1" does not hold for them. The other four script failures are limits of my script (one module per heading; the name inside the range), not documentation gaps; F-0188 gives the details | **F-0188** (docs-gap, minor, to the Technical Writer) |

## P-11 Use-case walks UW-1 to UW-6 (C-4, M5 part)

I followed the user guide **version 4** (fab0dbf) for each task and changed only the output folder. Each new run file below carries the M5 commit `531e477…` with no `-dirty`, and its core's frozen identifier (with a selection part where a selection is used).

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| UW-1 Run a preset (UC-001) | Pass | Step 1: `check --preset ssga` exits 0 and shows `run.workers = 1` and seeds 0 to 9 (`logs/te-b/uw1-check.log`). Step 2: `run --preset ssga --out out/te-b/uw1/a`, with no `--workers`, exits 0 in 648 s on one process (`uw1.log`), and prints no warning. Step 3: the folder holds `run_seed0` to `run_seed9` (`.json` and `.txt`), `summary.json` and `summary.txt`. Every run file has `bwr-toy-2.2.0+data.ad4809074f80`, `verified` true, no W1 and no W3 (`warnings` empty), `config.run.workers` 1 and a valid reported design. The summary gives the wall time and the total compute time. Step 4: the same command again exits 0 and prints 10 lines "seed k: complete in …; skipped"; the `sha256sum` of every file but `summary.*` is unchanged (`uw1-hash-before.txt` equals `uw1-hash-after.txt`). Step 5: into `uw1/b`, which holds a copy of `results/gatool/240/ref/run_seed0.json`, the command exits 2 with "error E9: … (run_seed0.json; this run: hash 5390c0cba426cb3e, …)", and the folder's hash is unchanged. The guide's Sections 4, 11.1 and 14.1 work as written | — |
| UW-2 Combination on a larger core (UC-002) | Pass | Step 1: `run --variant cp+ss+spe --core 560 --seeds 0 --out out/te-b/uw2/a` exits 0 in about 11 minutes (`uw2.log`). It prints W1 once and W4 once, and stores both. The run file has `verified` false and `bwr-toy-2.2.0+data.dcbc85aa4eff`, and the reported design is valid. Step 2: `run --variant spe --core 560 --out out/te-b/uw2/b` exits 2 with E1, and the folder is not created (`uw2-s2.log`). The guide's Section 14.2 and its "common mistake" (E1) hold | — |
| UW-3 Parameters and figures of merit (UC-003) | Pass | Step 1: `out/te-b/uw3/cfg.toml` sets variant `ss`, `ga.n_gen = 5`, `fom.sdm.role = "appeal"`, `fom.pbpr.form = "asym"` (the form the guide's Section 6.4 names) and `ss.top_k_elite = 3`. Step 2: `check <cfg>` exits 0. It prints the four values, W3 once (naming the four parameters), and also W1 and W5 ("the run is named by the table: af+ss", S-Table 15); hash 9b064669b49749d9 (`uw3-s2.log`). Step 3: `run <cfg> --seeds 0 --out …/uw3/a` exits 0 in 6.6 s; its run file's configuration holds the four values, and its warnings hold W1, W3, W4 and W5. Step 4: `check --variant ss --set ga.n_gen=5 --set fom.sdm.role="appeal" --set fom.pbpr.form="asym" --set ss.top_k_elite=3` gives the same hash, 9b064669b49749d9. Step 5: `check --variant ref --set ss.k_mate=3` exits 2 with E6. Step 6: `check --variant ss --set fom.cost.form="asym"` exits 2 with E11 (`uw3-s456.log`). The guide's Section 14.3 example works as written (unquoted values are read as strings): exit 0 with W3 and W5 "cp+af+ss", and its "common mistake" `--variant cp --set ss.p_elite=0.4` gives E6 (`uw3-ug.log`) | — |
| UW-4 Choose the fuel types (UC-004) | Pass | Step 1: `check --variant cp --fresh-types all` lists 42 types. S = the 20 types with enrichment 4.5 to 4.9 wt% and Gd rods > 0: E45G2 to E49G8 without the G0 types (`out/te-b/uw4-S.txt`). Step 2: `run --variant cp` and `--variant ref` with `--fresh-types <S> --seeds 0` both exit 0 (`uw4.log`). The identifier is `bwr-toy-2.2.0+data.ad4809074f80.types.6a352d9af89a`. Each reported design's `n_fresh_by_type` has the 20 types in S's order, zeros included, and sums to `n_fresh` (20 for `cp`, 22 for `ref`). Each summary has 20 per-type counts. W3 (and W1, W4) are given. Step 3: S plus `E50G9` exits 2 with E13, listing the 42 defined types. Step 4: `--variant cp+spe --fresh-types <S> --set spe.frozen_design="A"` exits 2 with E15 (`uw4-s34.log`). The guide's Section 14.4 example and its E17 mistake (`--preset cpga` with a selection) behave as the guide says | — |
| UW-5 Compare runs (UC-005) | Pass | Step 1: `compare results/gatool/240/ref results/gatool/240/cp+ss+spe --out out/te-b/uw5/a` exits 0 (`uw5-s1.log`) and writes `comparison.txt` and `fitness_vs_generation.png`. The table holds F_ref, L_efpd, cost, PBPR, SDM, `n_A` and `n_B`, M$/100 EFPD, the thermal-limit block, the Welch t against `ref`, the mean best F_ref by generation (0 to 75, with the SPE debut columns) and the extrapolation counts with per-seed marks. Step 2: recomputed from the run files (`uw5-s2.log`): mean F_ref 799.565 (SD 2.014); Welch t on F_ref +0.51; over the PBPR limit 7 of 10, max 1.204, mean F_ref within the limit 801.174; extrapolated 9 of 10. All equal the table's. Step 3: the plan's path `results/ssga` does not exist; the stored SSGA runs are in `results/ssga-bwr`, so I used that path (a path error in my test plan, not in the guide). `compare results/ssga-bwr results/afga --out …/uw5/b` exits 0 with `n_A` and `n_B` read from the stored keys, under `bwr-toy-2.0.0+data.4b40e548443b`, with "n/a" extrapolation counts (stored module runs). Step 4: `compare results/gatool/240/ref results/gatool/560/ref --out …/uw5/c` exits 2 with an error naming both identifiers, and writes no folder (`uw5-s34.log`). The guide's labelled form `compare REF=… CP=… SS=… --out …` works as written (`uw5-ug.log`) | — |
| UW-6 Switch off a heuristic (UC-006) | Pass | `run --variant ref` and `run --variant cp`, each with `--set heuristics.checkerboard=false --set heuristics.twice_burned_periphery=false --seeds 0 --out out/te-b/uw6/<v>`, exit 0 (`uw6-ref.log`, `uw6-cp.log`). Each prints W3 once and stores it; `verified` is false; the reported design has `valid` true and `invalid_reasons` empty. P-6 (e) covers the 20 demonstration seeds with the heuristics off. The guide's Section 10.1 steps hold | — |
| C-4 General docs (M5 part: the walks) | Pass | Every command the guide gives for UC-001 to UC-006 worked as written, and so did the Quick Start's short configuration (`run --variant cp+ss+spe --seeds 0-1 … --set spe.debuts=[2]`, exit 0, `ug-quick.log`) and `list` (exit 0). Every good outcome of UC-001 to UC-006 can be reached by following the guide. No docs-gap found. The full C-4 review is M6's (P-13) | — |

## Not run by me at M5

P-10 (C-6, M6), P-12 (QA's notebook reruns: FZ-2a, FZ-2b, FZ-2c, FZ-3b, FZ-4, C-1 one cell per core), P-13 (C-4 review, M6) and P-14 (C-7, M7) are not mine in this dispatch.

## Acceptance criteria verdict (brief version 2)

| AC | Verdict at M5 | Basis |
|---|---|---|
| AC-1 | Met | P-1: T2, T3, T5, T6, T7, T12, T15, T20, T21 to T31 and T1.c pass |
| AC-2 | Met | P-1: T1.a to T1.d, T11, T15, T19 pass; the walks give E1, E6, E9, E11, E13, E15 and E17 and W1, W3, W4 and W5 as specified |
| AC-3 | Met for all five presets | P-2 (T16 with FZ-3b and FZ-4; figures equal BN-M4.4's), P-1 (T10, T1.d), P-3 (FZ-1, FZ-5), P-4 (FZ-3a). QA's P-12 reruns are reported by QA |
| AC-4 | Met | P-1: T4, T9a, T9b with ED-1 to ED-10, T14, T15, T18, T31 to T33, T1.b pass; P-7: A share 0.472 under Gaussian mutation, equal to the notebook |
| AC-5 | Met | P-1: T8a, T8b, T1.a (E13 to E16), T24, T37 pass; UW-4 |
| AC-6 | **The runs and tables are met. S§9.2 on 560 and 764: not met; recorded as Pete decided, decision 20** | C-1.0: 360 complete, frozen run files, with compare tables. C-2: 50 demonstration files and their table. T3, T11 and T30 pass. Part 1 passes in all 24 cells. Parts 2 and 3 are recorded as measured: part 2 is not met in all 24 cells (F-0155, F-0156), and part 3 is not met in the 12 cells of 560 and in 764's `af` and `cp+af` (F-0157, F-0158). `run_matrix` v2 is reproduced with 0 differences |
| AC-7 | Not met at M5 (open) | C-5 (P-9) fails: the three `ssga` modules have excerpts, not whole listings (F-0188, minor). The M5 part of C-4 (the walks) passes. C-4's full review and C-6 are M6's |
| AC-8 | Met | P-1: T17 (run), T10, T36; P-3: T17 (diff); P-4: FZ-3a |
| AC-9 | Met (grep part) | P-8: every T§5 row and every marker maps; P-1: T12, T13, T27, T28 and T1.c pass. QA reviews the register |

## Findings raised

- **F-0188** (docs-gap, minor, to the Technical Writer): the `ssga` modules have excerpts only in Appendix J (C-5, AC-7).

F-0189 to F-0197 are unused. I raised no finding for the S§9.2 cells (decision #20; F-0155 to F-0158, closed).

## Notes for the Team Lead

1. **My test plan's UW-5 step 3 path.** `results/ssga` should read `results/ssga-bwr`; I used the latter. This is a test-plan text fix and needs no finding.
2. **`check_listings.py` is too narrow** for the appendix layout the Technical Writer chose: it assumes one module per appendix heading, and it requires the named function to appear inside the cited range. Four of its nine failures come from that, not from the documents. I checked those four by hand and with `p9_supplement.py`. The script also needs `--manual` and `--docs`, because the docs are under `.devteam/gatool/docs/`. Both points are recorded in F-0188 so that the script is widened before C-5 runs at M6 (a test-only change).
3. **Run times:** the UW-2 seed on 560 took 11.0 minutes, against the plan's "about 8" (cf. F-0153). The UW-1 preset took 10.8 minutes on one process, against the plan's "about 21".
