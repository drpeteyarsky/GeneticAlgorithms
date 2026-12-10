---
id: TEST-RESULTS-M6
type: test-results
author_role: test-engineer
milestone: M6.3
version: 4
status: draft
owner: team
inputs: [D-0015 (M5.5 confirmation, P1), fourth docs commit 5255b47 (user guide v7, manual v9, report v5), DOCS-GEN-001 v7, F-0243, F-0244, D-0014 (M5.5 and M6.3 confirmations, N1), TEST-PLAN-001 v8 (P-9, P-10), DOCS-GEN-003 v4, DOCS-GEN-002 v8, docs/appendices/ (make_listings.py), CALC-run_matrix v5 (Section 7.3), F-0230, F-0232, F-0236, M5.5d tests commit db54290, third docs commit 1a02008, D-0013 (M5.5 and M6.3 confirmations), TEST-PLAN-001 v7 (P-9, P-10), DOCS-GEN-003 v3, DOCS-GEN-002 v7, CALC-run_matrix v4, F-0214, F-0215, F-0222, F-0223, F-0231, tests commit e8460ad, docs commit b3da7a8, results/specpga/, results/ssga-bwr/ and results/afga/ at 981212c, docs/gatool/spec.md at 1673cee (Section 8.5.1, Table 20), D-0012 (M6.3 part 2), TEST-PLAN-001 v6 (Section 13, P-10), DOCS-GEN-003 v2 (docs/general/report.md), CALC-run_matrix v3, CALC-PRESET-MATCH, CALC-TOYBWR-IDENTITY, results/gatool/ at 981212c]
visible_to: [team-lead, test-engineer, engineer, qa-reviewer, liaison, technical-writer, release-manager]
---
# Results M6

This file holds the M6 test rows. Each procedure has its own section. Version 1 (D-0012) holds P-10 on report version 2. Version 2 (D-0013) adds, at the end, the dated section "D-0013 confirmation": P-9 at the second docs commit and P-10 on report version 3, under test plan version 7. Version 3 (D-0014) adds, at the end, the dated section "D-0014 confirmation": P-9 at the third docs commit and the P-10 rows for the numbers report version 4 changed, under test plan version 8. Version 4 (D-0015) adds, at the end, the dated section "D-0015 confirmation": P-9 at the fourth docs commit, under test plan version 8. Earlier sections are unchanged; where a later section differs, the later one governs.

## P-10 C-6: report numbers spot-checked (B-4.10; AC-6, AC-7)

### Record

| Item | Value |
|---|---|
| Report under test | DOCS-GEN-003 version 2, `docs/general/report.md` (the workspace file equals my dispatch copy byte for byte) |
| Results under test | `results/gatool/` at the results commit 981212c, read in my own detached worktree `/home/user/gatool-proto/m6-te-f2/wt` (outside the repo tree; read only) |
| Notebooks | CALC-run_matrix v3, CALC-PRESET-MATCH, CALC-TOYBWR-IDENTITY (the dispatch copies) |
| Environment | Python 3.13.18, standard library only (`json`, `statistics`, `math`, `random`); no model run |
| Scripts | `pick_rows.py`, `recompute.py`, `welch18a.py`, `misc.py`, `r2_check.py`, with the output `recompute.out`; kept in my run folder `_runs/D-0012-test-engineer-f2/scripts/`. Each has a docstring. Run each as `python3 -I <script> <worktree>/results/gatool` (`pick_rows.py` and `r2_check.py` take the report and `preset_match.md` instead). |

### How I picked and checked the rows

1. **Tables.** Every numbered table of the report: Tables 1 to 26, with 9a and 18a (28 tables). The Section 11 file list and the Appendix B term list have no table number and hold no result, so I left them out.
2. **Rows.** For each table I took the first body row, the last body row and one row picked by `random.Random(<table number>)`. The test plan does not give the draw. I used `random.Random(n).randrange(1, rows - 1)`, which picks from the rows between the first and the last, so I get three different rows. The seed is the table number as an integer, or the string `"9a"` or `"18a"`. Table 26 has two rows, so I checked both.
3. **Recomputation.** I recomputed each number from the run files where they hold it: the reported design (`reported`), the history (`F_ref_of_best`, the key CALC-run_matrix uses), `time_s`, `config`, `model_version`, `window_efpd`, `verified` and `warnings`. I used the sample SD (n − 1) and the Welch t with unequal variances. Where a number needs a model evaluation that the run files do not hold (settling, the reference-pattern bar, the freeze checks, the preset match), I took it from the notebook's printed output. Then I compared it with the report at the report's printed digits.
4. **Over the PBPR limit.** I took a design to be over the limit when the largest entry of its `pbpr_states` is above 1.0. In every 240, 560, 764 and 240-demo folder, this count equals the compare table's.
5. **Naming.** P-10 also requires each table to name its parameter set and one identifier. I applied this to the result tables. Tables 1, 2, 8 and 17 are records or definitions, and Table 26 is toybwr's own measurement, so the rule is N/A for them.
6. **Outside my inputs.** Some numbers come only from sources outside P-10's inputs (the report, the notebooks and `results/gatool/`). These are spec Section 8.5.1, spec Table 20, and the stored folders `results/specpga/`, `results/ssga-bwr/` and `results/afga/`. Where a row holds such a number, the row is marked "Not checkable" for that number, and I list the number in the Evidence column. I raise no finding for these numbers.

### Rows

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| P-10 T1 r1 (gatool freeze commit) | Pass | `git rev-parse 88d908d` = 88d908d1f53c41f0323dc8028d7ab900e3aa4850 (CALC-TOYBWR-IDENTITY R1, HEAD at the freeze commit). | – |
| P-10 T1 r3 (toybwr) | Pass | 2.2.0 and 576c314f2d1a644bb950e01d6f88c56221a1fa87 (TOYBWR-IDENTITY R1: MODEL_VERSION 2.2.0; last commit touching `toybwr/`). | – |
| P-10 T1 r9 (stored identifier) | Pass | `bwr-toy-2.0.0+data.4b40e548443b` (PRESET-MATCH R1, stored seeds of every preset). | – |
| P-10 T2 r1 (Run) | Pass | All 410 run files: seeds 0 to 9 per folder; cores 240, 560, 764; `run.data` None (released file); `fuel.fresh_types` None, `fuel.fresh` [A, B]. | – |
| P-10 T2 r2 (GA) | Pass | One `ga` record in all 410 files: pop_size 75, n_gen 75, p_cross 0.8, p_mut 0.2, n_elite 1, n_hof 5, n_cycles 8. | – |
| P-10 T2 r8 (With `spe`) | Pass | `spe` record: stages [["move"], ["move","fresh","dmax"]] (the only other form is `fresh-first`'s, Table 17), debuts [25], frozen_design A, frozen_move shared, debut_mode mutated, debut_parent fitness_elite. | – |
| P-10 T3 r1 (Reference GA) | Pass | 240 `ref` run files (equal to the stored seeds: PRESET-MATCH R2, 10 of 10): 799.236 ± 0.277, 470.5 ± 35.1, 25.03 ± 1.45, 0.998 ± 0.010, 0.039 ± 0.007, Fresh 20.7, 5.331 ± 0.261, 4 of 10, 1.010, 799.159. Identifier and parameter set are named in Section 3.1. | – |
| P-10 T3 r2 (CPGA) | Pass on 13 of 14 numbers; 1 not checkable | PRESET-MATCH R1 (stored `cpga`): 799.2342 ± 0.3103, 486.4485 ± 33.3051, 24.9400 ± 0.6769, 1.0052 ± 0.0177, 0.0454 ± 0.0057; from R2's stored seeds: M$ per 100 EFPD 5.1427 ± 0.2709, 6 of 10 over, max 1.0271, mean F_ref within the limit 799.37735 (4-decimal inputs). Not checkable: Fresh 20.8 (stored run files only). | – |
| P-10 T3 r4 (SPECPGA) | Pass on 13 of 14 numbers; 1 not checkable | R1 stored: 800.0533 ± 0.5872, 765.7899 ± 90.2324, 28.0200 ± 1.1213, 1.0405 ± 0.0435, 0.0145 ± 0.0065; from R2's stored seeds: PBPR mean 1.04054, SDM mean 0.01447, 3.6945 ± 0.3354, 7 of 10, max 1.1029, 800.68513 (4-decimal inputs, so the last digit of 1.041 and 3.694 agrees within the inputs' precision). Not checkable: Fresh 21.6. | – |
| P-10 T4 r1 (Reference GA) | Pass | 240 `ref` histories (`F_ref_of_best`), gens 0 to 75: 796.9654, 798.4035, 798.7744, 798.7935, 798.8282, 798.9436, 798.9704, 799.1342, 799.2361. | – |
| P-10 T4 r2 (CPGA) | Pass on 4 of 9 numbers; 5 not checkable | R1 stored gens 10, 25, 50, 75: 798.7692, 798.9458, 799.1370, 799.2342. Not checkable: gens 0, 20, 30, 40, 60 (797.940, 798.889, 798.954, 799.124, 799.152). | – |
| P-10 T4 r4 (SPECPGA) | Pass on 4 of 9 numbers; 5 not checkable | R1 stored gens 10, 25, 50, 75: 798.5013, 799.0545, 799.7022, 800.0533. Not checkable: gens 0, 20, 30, 40, 60. | – |
| P-10 T5 r1 (Elite mating only) | Not checkable | Every number comes from `results/ssga-bwr/` (spec Table 18), which is outside P-10's inputs. | – |
| P-10 T5 r3 (Strong cost appeal) | Not checkable | As r1. | – |
| P-10 T5 r4 (default) | Pass | 240 `ss` run files (equal to the stored `ssga` seeds, R2): 799.651 ± 0.267, 521.7 ± 4.8, 25.79, 4.944; Welch t against 240 `ref` +3.408. | – |
| P-10 T6 r1 (Reference GA, seeds 0 to 4) | Pass on 7 of 8 numbers; 1 not checkable | 240 `ref` seeds 0 to 4: 799.1703 ± 0.2819, PBPR 0.99668, SDM 0.03870, 467.047 EFPD, 25.44 M$, 3 of 5 meeting PBPR ≤ 1 and SDM ≥ 0.01. Not checkable: F_AF 799.444 (the `ref` run files hold no AF fitness). | – |
| P-10 T6 r2 (CPGA revision 2) | Not checkable | Not the stored `cpga` seeds 0 to 4 of PRESET-MATCH R2 (their F_ref mean is 799.2668, not 799.106), so its source is `results/afga/` only, which is outside P-10's inputs. | – |
| P-10 T6 r3 (AFGA) | Pass | 240 `af` seeds 0 to 4 (equal to the stored `afga` seeds, R2): 799.0485 ± 0.4264, F 799.3526, 0.99258, 0.04476, 447.871, 24.62, 5 of 5. | – |
| P-10 T7 r1 (`ref`, `af`, `ss`) | **Fail** | `time_s` of the 30 seeds per core: 240 mean 66.92 s ✓, max 73.12 s ✓, **min 56.667 s (prints as 57 s; report and notebook give 56 s)**; 560: 9.1428 min (7.0264 to 10.2557) ✓; 764: 16.7797 min (13.3382 to 18.7043) ✓. The spec Table 20 columns equal CALC-run_matrix v3 Section 7.3 (the spec itself is outside my inputs). | F-0222 |
| P-10 T7 r2 (`cp`) | **Fail** | 240 mean 95.30 s ✓, max 99.79 s ✓, **min 89.603 s (prints as 90 s; report and notebook give 89 s)**; 560: 10.1592 (10.0570 to 10.3094) ✓; 764: 18.1216 (17.8149 to 18.5521) ✓. | F-0222 |
| P-10 T7 r3 (`cp+spe`) | Pass | 240: 110.52 s (106.85 to 116.4965) ✓; 560: 11.7950 (11.2858 to 12.1747) ✓; 764: 20.1557 (19.3787 to 20.7243) ✓. | – |
| P-10 T7 naming | **Fail** | The caption and source name no model identifier, and the parameter set only as "75 x 75". | F-0223 |
| P-10 T8 r1 (2 (a)) | Pass | TOYBWR-IDENTITY R2: 560 reference pattern 1081.68, 764 reference pattern 1146.28; 20 of 20 random keys flagged; no length held at the old cap. | – |
| P-10 T8 r2 (2 (b)) | Pass | R3a and R3b: rows 32,110 + 32,250 = 64,360; below the cap 32,110 + 31,198 = 63,308, all bit-identical; 1,052 at the cap, all flagged, `L_efpd` 880.4873 to 1194.4838. | – |
| P-10 T8 r4 (3 (a)) | Pass | R5: `identical: True` for all four presets; differing leaves only in the excepted version fields. | – |
| P-10 T9 r1 (`reference`) | Pass | PRESET-MATCH R1 and R3: 10 / 10, five t +0.00, four offsets +0.00, no rerun, 0 of 10, pass. Names parameter set and both identifiers (the S§9.1 cross-identifier comparison). | – |
| P-10 T9 r3 (`afga`) | Pass | R1: 5 / 5, all +0.00, no rerun, 0 of 5, pass. | – |
| P-10 T9 r5 (`specpga`) | Pass | R1: t −0.90, +0.78, +0.85, +0.68, −0.63; offsets +0.10, −0.23, −0.37, −1.43; no rerun; 9 of 10; pass. Recomputed from R2's per-seed table: t −0.902, +0.778, +0.849, +0.681, −0.629. | – |
| P-10 T9a r1, r2, r3 | Pass | R1 `specpga`: tool 799.7874 ± 0.7234, 795.2625 ± 78.8197, 28.4100 ± 0.9243, 1.0539 ± 0.0446, 0.0130 ± 0.0040; stored as T3 r4; t as T9 r5. | – |
| P-10 T10 r1 (`ref`) | Pass | 240 run files: 799.236 ± 0.277, 470.523 ± 35.126, 25.030 ± 1.447, 0.998 ± 0.010, 0.039 ± 0.007, 20.700, 11.300, 9.400, 5.331 ± 0.261. Identifier `…ad4809074f80` in all 120 files. | – |
| P-10 T10 r11 (`cp+ss+spe`) | Pass | 799.565 ± 2.014, 801.617 ± 93.966, 28.180 ± 1.197, 1.049 ± 0.076, 0.013 ± 0.007, 21.800, 21.000, 0.800, 3.552 ± 0.354. | – |
| P-10 T10 r12 (`cp+af+ss+spe`) | Pass | 799.565 ± 2.800, 829.523 ± 50.681, 28.580 ± 0.567, 1.060 ± 0.110, 0.013 ± 0.004, 22.000, 21.900, 0.100, 3.453 ± 0.149. | – |
| P-10 T11 r1 (`ref`) | Pass | 4 of 10, 1.0097, 799.1592, 0 of 10, `verified` true (W4 only). | – |
| P-10 T11 r9 (`cp+af+ss`) | Pass | 5 of 10, 1.2396, 800.2490, 1 of 10, t −1.001, `verified` false with W1. | – |
| P-10 T11 r12 (`cp+af+ss+spe`) | Pass | 8 of 10, 1.3541, 801.21148, 10 of 10, t +0.370, `verified` false with W1. | – |
| P-10 T12 r1 (`ref`) | Pass | 796.9654, 798.4035, 798.7935, 798.9704, 799.2361. | – |
| P-10 T12 r9 (`cp+af+ss`) | Pass | 797.8397, 799.2091, 799.4893, 799.7787, 799.9787. | – |
| P-10 T12 r12 (`cp+af+ss+spe`) | Pass | 797.0569, 799.4032, 800.0060, 800.7380, 800.8358. | – |
| P-10 T13 r1 (`ref`) | Pass | 560 run files: 779.626 ± 4.767, 458.510 ± 24.851, 55.880 ± 0.973, 1.314 ± 0.109, 0.049 ± 0.012, 47.000, 20.900, 26.100, 12.209 ± 0.447. Identifier `…dcbc85aa4eff` in all 120 files. | – |
| P-10 T13 r6 (`cp+af`) | Pass | 765.256 ± 5.903, 591.672 ± 219.789, 57.250 ± 3.843, 1.677 ± 0.103, 0.047 ± 0.020, 48.300, 20.600, 27.700, 10.391 ± 2.180. | – |
| P-10 T13 r12 (`cp+af+ss+spe`) | Pass | 773.299 ± 8.276, 1284.048 ± 38.148, 61.260 ± 0.883, 1.535 ± 0.120, 0.012 ± 0.003, 47.200, 46.700, 0.500, 4.776 ± 0.188. | – |
| P-10 T14 r1 (`ref`) | Pass | 10 of 10, 1.4731, 160 f_pbpr 19.497, 0 of 10. | – |
| P-10 T14 r3 (`af`) | Pass | 10 of 10, 1.4960, 19.302, 0 of 10, t +0.097. | – |
| P-10 T14 r12 (`cp+af+ss+spe`) | Pass | 10 of 10, 1.8220, 28.017, 10 of 10, t −2.0949 (prints −2.09). | – |
| P-10 T15 r1 (`ref`) | Pass | 764 run files: 757.785 ± 5.673, 463.416 ± 46.233, 75.520 ± 0.999, 1.525 ± 0.177, 0.053 ± 0.007, 64.000, 25.600, 38.400, 16.415 ± 1.330. Identifier `…8493e4f321f0` in all 120 files. | – |
| P-10 T15 r5 (`cp+spe`) | Pass | 756.275 ± 5.801, 1184.561 ± 74.481, 82.960 ± 0.280, 1.699 ± 0.079, 0.023 ± 0.008, 64.000, 62.800, 1.200, 7.029 ± 0.457. | – |
| P-10 T15 r12 (`cp+af+ss+spe`) | Pass | 739.108 ± 12.907, 1326.816 ± 48.332, 83.060 ± 0.135, 1.759 ± 0.079, 0.014 ± 0.007, 64.000, 63.300, 0.700, 6.268 ± 0.231. | – |
| P-10 T16 r1 (`ref`) | Pass | 10 of 10, 1.9696, 41.282, 0 of 10. | – |
| P-10 T16 r7 (`cp+ss`) | Pass | 10 of 10, 2.5284, 80.190, 0 of 10, t −11.243. | – |
| P-10 T16 r12 (`cp+af+ss+spe`) | Pass | 10 of 10, 1.9303, 58.714, 10 of 10, t −4.189. | – |
| P-10 T17 r1 (`pbpr-worst`) | Pass | Config diff against 240 `cp+ss+spe` seed 0: `fom.pbpr.states` mean → worst (and `run.out` only). | – |
| P-10 T17 r4 (`ref_heuristics-off`) | Pass | Diff against 240 `ref`: checkerboard and twice_burned_periphery true → false; otherwise only `run.out`, `run.workers`, `run.seeds`. | – |
| P-10 T17 r5 (`cp_heuristics-off`) | Pass | As r4, against 240 `cp`. | – |
| P-10 T18 r1 (`cp+ss+spe` default) | Pass | As T10 r11, and 7 of 10, 1.2039, 801.1736, 9 of 10. | – |
| P-10 T18 r3 (`fresh-first`) | Pass | 240-demo run files: 798.345 ± 1.158, 529.593 ± 16.873, 25.340 ± 0.493, 1.070 ± 0.060, 0.034 ± 0.007, 20.800 (12.300 / 8.500), 4.788 ± 0.135, 8 of 10, 1.1484, 799.8716, 0 of 10. | – |
| P-10 T18 r8 (`cp_heuristics-off`) | Pass | 800.916 ± 0.480, 817.785 ± 192.436, 31.600 ± 1.351, 0.980 ± 0.029, 0.016 ± 0.006, 26.000 (15.000 / 11.000), 4.035 ± 0.809, 1 of 10, 1.0324, 800.9918, 6 of 10. | – |
| P-10 T18a r1 (`pbpr-worst`) | Pass | Welch t (demo minus default) from run files: +1.9591, +1.4179, +1.5723, −2.0417, −0.1825; equal to CALC-run_matrix v3 7.7 cell (b). | – |
| P-10 T18a r4 (`ref_heuristics-off`) | Pass | +18.2469, +11.4319, +13.4847, −3.4570, −11.0940. | – |
| P-10 T18a r5 (`cp_heuristics-off`) | Pass | +8.6232, +5.2550, +12.7661, −2.0846, −9.2151. | – |
| P-10 T19 r1, r2, r12 (`ref`, `cp`, `cp+af+ss+spe`) | Pass | Equal to CALC-run_matrix v3 7.5 verdict table. Part 3 cross-check from run files: 560 seeds above the bar 3, 0, 6 (FAIL); 764: 10, 10, 10 (pass). | – |
| P-10 T19 naming | **Fail** | Caption and source name neither the parameter set nor the identifiers. | F-0223 |
| P-10 T20 r1, r4, r12 | Pass | Equal to run_matrix 7.5, core 560, part 2: `ref` 1 of 10, 5.3883, 1.59, 2.8096, 3.6518; `ss` 2, 52.2443, 23.24, 5.9482, 5.9341; `cp+af+ss+spe` 0, 1.8982, 6.47, 1.2577, 0.0001; all FAIL. (A 24-cycle re-evaluation, so the notebook output is the source.) | – |
| P-10 T20 naming | **Fail** | As T19. | F-0223 |
| P-10 T21 r1, r4, r12 | Pass | Equal to run_matrix 7.5, core 764, part 2: `ref` 0, 66.5268, 30.41, 8.1819, 11.2711; `ss` 0, 40.7450, 10.47, 6.5396, 6.4975; `cp+af+ss+spe` 0, 17.9554, 12.35, 2.4033, 0.0220. | – |
| P-10 T21 naming | **Fail** | As T19. | F-0223 |
| P-10 T22 r1 (`ref`) | Pass | Run files (`F_ref_of_best` at gen 75), bars 781.9015 / 743.9366 from run_matrix 7.5 part 4: 560 779.6298, 4.7617, −2.2717, −6.6088, 3, FAIL; 764 757.7851, 5.6730, +13.8485, +6.3058, 10, pass. | – |
| P-10 T22 r4 (`ss`) | Pass | 560 784.8019, 7.5062, +2.9004, −16.3065, 8, FAIL; 764 762.1498, 10.7647, +18.2133, +5.2318, 10, pass. | – |
| P-10 T22 r12 (`cp+af+ss+spe`) | Pass | 560 782.6790, 3.1823, +0.7775, −3.4560, 6, FAIL; 764 762.9904, 4.4540, +19.0539, +13.2273, 10, pass. | – |
| P-10 T22 naming | **Fail** | As T19. | F-0223 |
| P-10 T23 r1 (560 `ref`) | Pass | 0 of 10 extrapolated (run files); 779.6298 − 781.2613 = −1.6315; lowest 775.2927 − 781.2613 = −5.9686; equal to run_matrix 7.5 part 4. | – |
| P-10 T23 r6 (560 `cp+af`) | Pass | 2 of 10; −16.0058; −25.9597. | – |
| P-10 T23 r14 (764 `cp+af`) | Pass | 0 of 10; 752.2145 − 743.1922 = +9.0223; −6.1280. | – |
| P-10 T23 naming | **Fail** | As T19. | F-0223 |
| P-10 T24 r1 (`ref`) | Pass | Run files: 240 796.9654, 799.2361, +2.2708 (0.9824); 560 744.7253, 779.6298, +34.9045 (15.7499); 764 715.9519, 757.7851, +41.8332 (9.7563). | – |
| P-10 T24 r8 (`af+ss`) | Pass | 240 796.9654, 799.7145, +2.7492 (0.9685); 560 744.6034, 780.4249, +35.8215 (13.8496); 764 715.9519, 768.1551, +52.2031 (18.9286). | – |
| P-10 T24 r12 (`cp+af+ss+spe`) | Pass | 240 797.0569, 800.8358, +3.7789 (2.0182); 560 764.3129, 782.6790, +18.3661 (7.1894); 764 730.0268, 762.9904, +32.9636 (10.3968). | – |
| P-10 T25 r1 (`pbpr-worst`) | Pass | 795.7719, 801.1124, +5.3405 (3.5180), no negative seed. | – |
| P-10 T25 r3 (`top-k-elite-3`) | Pass | 797.0569, 800.6896, +3.6326 (1.8930), none. | – |
| P-10 T25 r5 (`cp_heuristics-off`) | Pass | 799.7675, 800.9161, +1.1486 (0.5334), none. | – |
| P-10 T26 r1, r2 | Not checkable | Source is spec Section 8.5.1 (toybwr's figures), outside P-10's inputs. | – |

### Summary

- **Rows:** 28 tables, 83 rows. 71 rows pass in every number. 5 rows pass on the numbers I could check, with some numbers not checkable (T3 r2, r4; T4 r2, r4; T6 r1). 2 rows fail (T7 r1, r2). 5 rows are not checkable at all (T5 r1, r3; T6 r2; T26 r1, r2). The 71 include the merged lines of T9a, T19, T20 and T21, which I count as three rows each.
- **Naming:** Tables 7 and 19 to 23 do not name their parameter set or model identifier (F-0223). Every other result table does, in its caption or, for Tables 3 to 6, in the opening of Section 3.1. Table 18 names its parameter sets by configuration name, and Table 17 gives them.
- **Findings:** F-0222 (calc-notebook, polish; Table 7 and CALC-run_matrix v3 Section 7.3, two 240-core lower bounds). F-0223 (docs-gap, minor; parameter set and identifier missing at Tables 7 and 19 to 23).
- **Pass rule of P-10:** not met until F-0222 and F-0223 are resolved. Every other number I could check equals its source at the printed digits.

## D-0013 confirmation (2026-12-10)

Under TEST-PLAN-001 version 7. I ran P-9 at the second docs commit and P-10 on report version 3, to confirm F-0214, F-0215, F-0222, F-0223 and F-0231 (all mine as finder). I changed no product, test or document file, and committed nothing.

### Record

| Item | Value |
|---|---|
| Commits | M5.5c tests commit e8460ad (`check_listings.py`, F-0215); second docs commit b3da7a8 (report v3, manual v7, glossary v4). b3da7a8 is the later: e8460ad is its ancestor, and `git diff --stat e8460ad b3da7a8 -- tests gatool ssga benchmarks toybwr` prints nothing. |
| Worktrees (detached, outside the repo tree, read only) | `/home/user/gatool-proto/d0013-te-j1/wt-b3d` at b3da7a8 (P-9; `git status --porcelain` empty); `/home/user/gatool-proto/d0013-te-j1/wt-981` at 981212c (P-10; `git status --porcelain` empty before and after). |
| Spec | `docs/gatool/spec.md` at 1673cee, read with `git show 1673cee:docs/gatool/spec.md` (Section 8.5.1 and Table 20 only). |
| Report and manual | DOCS-GEN-003 v3 and DOCS-GEN-002 v7. The workspace files equal my dispatch copies, and the manual in the b3da7a8 worktree equals the workspace manual (`cmp`). |
| Environment | Python 3.13.18, standard library only; no model run. |
| Scripts and logs | In `/home/user/gatool-proto/d0013-te-j1/`: `scripts/p10_widened.py` (output `logs/p10_widened.out`) and `scripts/p10_v3.py` (output `logs/p10_v3.out`), each with a docstring, run as `python3 -I <script> <wt-981>/results` and `python3 -I <script> <wt-981>/results/gatool`; P-9 log `logs/p9-b3d.log`; F-0215 negative checks `logs/f0215-negative-b3d.log` (modified manual copies in `out/`). |

### P-9 C-5: the source listings (B-4.11; AC-7)

Command, from the root of `wt-b3d` (`W`): `python3 -I tests/gatool/check_listings.py $W --manual $W/.devteam/gatool/docs/general/programmers-manual.md --docs $W/.devteam/gatool/docs/appendices/PM-*.md $W/.devteam/gatool/docs/general/user-guide.md`. This is the fixed script of e8460ad, with no supplement.

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| P-9 listings | Pass | 14 modules, 11 appendices: each module has one whole listing, equal to its file line for line (`OK` for all 14, including `ssga/cpga.py`, `ssga/reference_ga.py` and `ssga/specpga.py` in Appendix J). | – |
| P-9 cross-references | Pass | Manual: 118 cross-references read and resolved, and 11 line-count rows of the appendix index checked. The 118 include the 11 rows of Section 5's table headed "Lines (Appendix J)" (manual lines 258 to 268): with that heading changed to "Line no." the script reads 107 (negative check 2 below). The other documents hold no reference. Two notes (manual lines 157 and 174: `debut` and `genome_record` are not symbols of their module, so the range alone is checked) are notes, not failures. | – |
| P-9 result | Pass | `failures: 0; not checked: 0`; exit 0. | – |
| P-9 regression for F-0215 (negative checks) | Pass | Each on a copy of the v7 manual with one change, same command with `--manual <copy>`; all exit 1: (1) Section 5 row `Layout` 67–132, one line past the symbol: "FAIL … lie outside Layout (lines 67 to 131 of ssga/reference_ga.py)"; (2) heading "Line no.": "NOT CHECKED … table not read"; (3) heading "Span": "NOT CHECKED … column 'Span' holds line ranges but its heading does not start with 'Lines'"; (4) line 250 back to "at line 641": "NOT CHECKED … no module or appendix named or implied". | – |
| P-9 manual Sections 11 and 12 against the test tree at b3da7a8 (F-0214) | Pass | `tests/gatool/data/` holds only `bwr_toy_data_3types.json`, as Section 11 says. Every test file and script Section 11 names exists, and no other file is in `tests/gatool/`. The `shortcut:` marker of `tests/gatool/test_validation.py` is at line 123, where `bwr_toy_data_3types.json` is loaded, as Section 12 says for register row 4; `tests/gatool/test_presets.py:131` also matches. The 9 product-code markers of Section 12 equal `git grep -n "shortcut:" 73bf5bc -- gatool` line for line, and are the same at b3da7a8. `git grep -n fuel3 b3da7a8 -- gatool ssga toybwr tests benchmarks` finds nothing. The manual names `fuel3.toml` only in the two historical sentences (line 14, the version note, and line 374, "At 73bf5bc it was on `fuel3.toml`, which 37af2ca deletes"). | – |

### P-10 C-6: report version 3 (B-4.10; AC-6, AC-7)

The inputs are now widened (test plan v7, Section 0, item 2), so I rechecked every number that version 1 could not check. I picked the rows as in version 1. Report v3 changes the numbers of Table 7, and adds Table 18b. I took these from the report's own notes (Section 10 item 9, the Files table, the Source lines), the notebook v4 change note ("No other figure, table or verdict changes") and the Resolutions of F-0222, F-0223 and F-0229. Report v2 is not among my inputs, so I did not diff v2 against v3. As a partial check, I searched report v3 for 21 numbers of version 1's checked rows, from Tables 10, 13 to 16, 18, 18a and 22 to 25; each is still there.

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| P-10 T3 r2 (CPGA), Fresh | Pass | `results/specpga/comparison/comparison.txt` (the Source of Table 3), CPGA `n_fresh` 20.800 ± 0.789. The CPGA run files of seeds 5 to 9 (`results/specpga/cpga-seeds5-9/`) agree: `best.F` 798.936, 799.402, 798.754, 799.603, 799.313 (the comparison's per-seed lines), `n_fresh` 20, 20, 21, 21, 21. Seeds 0 to 4 of the stored CPGA are not in the listed folders, so I took the mean from the comparison file and did not recompute it from run files. The other 13 numbers passed in version 1. | – |
| P-10 T3 r4 (SPECPGA), Fresh | Pass | `results/specpga/run_seed0..9.json`, mean `best.n_fresh` 21.6. Cross-check: F 800.0533 ± 0.5872. | – |
| P-10 T4 r2 (CPGA), gens 0, 20, 30, 40, 60 | Pass | The comparison file's CPGA row: 797.940, 798.889, 798.954, 799.124, 799.152, the report's values. Its gens 10, 25, 50 and 75 equal version 1's values from R1 (798.769, 798.946, 799.137, 799.234). Run files exist only for seeds 5 to 9, as for T3 r2. | – |
| P-10 T4 r4 (SPECPGA), gens 0, 20, 30, 40, 60 | Pass | Mean of `history[g].best_F` over `results/specpga/run_seed0..9.json`: 797.0569, 798.8236, 799.4976, 799.6876, 799.8861. Gens 10, 25, 50 and 75 (798.5013, 799.0545, 799.7022, 800.0533) also equal version 1's values. | – |
| P-10 T5 r1 (Elite mating only) | Pass | `results/ssga-bwr/run_seed0..9_noappeal.json`, `final` design: F 799.7221 ± 0.2717; EFPD 510.724 ± 27.693; cost 25.540; M$ per 100 EFPD (mean of 100 × cost / EFPD per seed) 5.01149; Welch t against `ssga-bwr/reference-ga/run_seed0..9.json` (F 799.2361 ± 0.2774) +3.958. `settings`: `top_k` 1, `k_mate` 1, others as the default. Identifier `bwr-toy-2.0.0+data.4b40e548443b`. The stored comparison file gives the same line. | – |
| P-10 T5 r3 (Strong cost appeal) | Pass | `run_seed0..9_strong.json`: F 798.7181 ± 0.6227; EFPD 423.421 ± 41.473; cost 24.240; 5.77143; t −2.403. `settings`: `p_elite` 0.4, `k_mate` 5, `rest_k` 2. The run files' `settings` do not record which appeal was used. "`cost` in the appeal" matches the stored comparison file's label for this run ("SSGA, strong cost appeal"). | – |
| P-10 T6 r1 (Reference GA), F_AF | Pass | `results/afga/rescore/reference_designs_seed0..4.json`, generation-75 elite (the largest F_ref of each file): F_AF mean 799.4442. The other numbers of the row equal version 1's (F_ref 799.1703 ± 0.2819, 0.99668, 0.03870, 467.047, 25.44, 3 of 5). The afga comparison file gives 799.444 (0.247). | – |
| P-10 T6 r2 (CPGA revision 2) | Pass | `results/afga/rescore/cpga_designs_seed0..4.json`, generation-75 elite: F_ref 799.1055 ± 0.5186; F_AF 799.3746; PBPR 1.02359; SDM 0.04164; EFPD 500.836; cost 25.400; 2 of 5 meeting PBPR ≤ 1 and SDM ≥ 0.01. The afga comparison file gives the same line. | – |
| P-10 T5 r1, r3 and T6 r2 naming | Pass (N/A as in version 1) | Section 3.1 names the parameter set and the identifier of Tables 3 to 6. The run files carry `bwr-toy-2.0.0+data.4b40e548443b`. | – |
| P-10 T7 r1 (`ref`, `af`, `ss`) | Pass | Pooled `time_s` of 30 run files per core (`results/gatool/<core>/{ref,af,ss}`): 240 mean 66.92 s, min 56.667, max 73.121 → 67 s (57–73 s) ✓; 560 9.1428 min (7.0264–10.2557) → 9.14 (7.03–10.26) ✓; 764 16.7797 (13.3382–18.7043) → 16.78 (13.34–18.70) ✓. Spec Table 20 at 1673cee: 63–81, about 5, about 7 to 8 ✓. | – (F-0222 confirmed) |
| P-10 T7 r2 (`cp`), the `random.Random(7)` row | Pass | 240: 95.298 s (89.603–99.787) → 95 s (90–100 s) ✓; 560: 10.1592 (10.0570–10.3094) ✓; 764: 18.1216 (17.8149–18.5521) ✓. Spec Table 20: 93–95, about 6, about 9 to 10 ✓. | – (F-0222 confirmed) |
| P-10 T7 r3 (`cp+spe`) | Pass | 240: 110.524 s (106.850–116.496) → 111 s (107–116 s) ✓; 560: 11.79496 (11.2858–12.1747) → 11.79 (11.29–12.17) ✓; 764: 20.1557 (19.3787–20.7243) ✓. Spec Table 20: 118–127, about 8, about 12 to 13 ✓. | – |
| P-10 T7 naming | Pass | Caption: "Parameter set: Table 2 (M4.5 columns)", and the three identifiers of Table 1. The run files carry those identifiers (version 1, T10, T13, T15). | – (F-0223 confirmed) |
| P-10 T18b r1 (F_ref) | Pass | `results/gatool/240-demo/cp+ss+spe_pbpr-worst` against `results/gatool/240/ref`, `reported.F_ref`: 800.8859 ± 0.6986; 799.2361 ± 0.2774; Welch t +6.941. | – |
| P-10 T18b r4 (PBPR), the `random.Random("18b")` row | Pass | 0.99664 ± 0.03090; 0.99764 ± 0.01038; t −0.097 (prints −0.10). | – |
| P-10 T18b r5 (SDM) | Pass | 0.01291 ± 0.00280; 0.03895 ± 0.00714; t −10.743. The two rows not drawn also equal their sources: EFPD 849.922 ± 52.696, 470.523 ± 35.126, +18.945; cost 28.820 ± 0.473, 25.030 ± 1.447, +7.873. | – |
| P-10 T18b naming and caption | Pass | The caption names the parameter sets (Table 2 with `fom.pbpr.states = "worst"`; Table 2) and `bwr-toy-2.2.0+data.ad4809074f80`, which all 20 run files carry. Extrapolated: 10 of 10 and 0 of 10, as the run files give (`reported.efpd_extrapolated`). The Source's check line, `cp+ss+spe` against `ref` F_ref +0.51, recomputes to +0.512. | – |
| P-10 T19 naming | Pass | Caption: "Parameter set: Table 2. Identifiers: 560 `bwr-toy-2.2.0+data.dcbc85aa4eff`; 764 `bwr-toy-2.2.0+data.8493e4f321f0`." | – (F-0223 confirmed) |
| P-10 T20 naming | Pass | Caption: Table 2; `bwr-toy-2.2.0+data.dcbc85aa4eff`. | – (F-0223 confirmed) |
| P-10 T21 naming | Pass | Caption: Table 2; `bwr-toy-2.2.0+data.8493e4f321f0`. | – (F-0223 confirmed) |
| P-10 T22 naming | Pass | Caption: Table 2 and both identifiers, as T19. | – (F-0223 confirmed) |
| P-10 T23 naming | Pass | Caption: Table 2 and both identifiers, as T19. | – (F-0223 confirmed) |
| P-10 T26 r1 (Default problem) | Pass | Spec Section 8.5.1 at 1673cee: 14, 92, 187, 300, 370 EFPD in the five step bins; no value beyond six steps; rank correlation 0.970 (560) and 0.962 (764); none for 240. The report's "–" cells match the spec, which gives no such values. | – |
| P-10 T26 r2 (Selection of A and B) | Pass | Spec Section 8.5.1: 7, 52, 127, 189, 291 and 406 EFPD; 0.969 (240), 0.692 (560), 0.526 (764); a 7-step window. | – |

### Summary (version 2)

- **P-9:** pass at b3da7a8, using the fixed script of e8460ad with no supplement: 14 modules, 118 cross-references and 11 line-count rows, `failures: 0; not checked: 0`.
- **P-10 rows:** report v3 has 29 tables (Table 18b is new) and I checked 86 rows. Every number of every row equals its source at the printed digits. That is version 1's 83 rows, with T3 r2, T3 r4, T4 r2, T4 r4, T5 r1, T5 r3, T6 r1, T6 r2, T7 r1 to r3 and T26 r1, r2 rechecked here, plus T18b r1, r4 and r5. No row fails, and no number is left not checkable.
- **Numbers taken from a stored file, not recomputed from run files:** T3 r2 Fresh (20.8) and T4 r2's generations 0, 20, 30, 40 and 60. Seeds 0 to 4 of the stored CPGA run files are not in the listed folders, so I took these numbers from `results/specpga/comparison/comparison.txt`, the file the report cites as their Source, and they equal it. T5 r3's appeal setting likewise rests on the stored comparison file's label, because the run files' `settings` do not record it.
- **Naming:** every result table now names its parameter set and its identifier or identifiers. That includes Tables 7 and 19 to 23 (fixed by F-0223) and the new Table 18b.
- **Pass rule of P-10:** met on report v3.
- **Findings:** F-0215, F-0214 and F-0231 closed by P-9; F-0222 and F-0223 closed by P-10. No new finding (F-0234 and F-0235 not used).
- **Outside P-10's scope, noted only:** report v3 Section 3.2 still cites "CALC-run_matrix v3" for "1.5 to 2.3 times the spec's estimates". This is prose, not a table, and F-0229's Resolution leaves it to the Team Lead's ruling under F-0230.

## D-0014 confirmation (2026-12-10)

Under TEST-PLAN-001 version 8. I ran P-9 at the third docs commit and the P-10 rows for the numbers report version 4 changed. These confirm the P-9 side of F-0232 (`make_listings.py --check`) and F-0236 (`<path>.py:<n>` references), and the report side of F-0230. I changed no product, test or document file, and committed nothing.

### Record

| Item | Value |
|---|---|
| Commits | M5.5d tests commit db54290 (`check_listings.py`, F-0236); third docs commit 1a02008 (report v4, user guide v6, manual v8, `make_listings.py` fix, F-0232). 1a02008 is the later: db54290 is its ancestor (`git merge-base --is-ancestor`). `git diff --stat db54290 1a02008 -- tests gatool ssga benchmarks toybwr` and `git diff --stat 73bf5bc 1a02008 -- gatool ssga toybwr benchmarks` print nothing, so the tests and the product code at 1a02008 are those of db54290 and 73bf5bc. |
| Worktrees (detached, outside the repo tree, read only) | `/home/user/gatool-proto/d0014-te-n1/wt-1a0` at 1a02008 (P-9); `/home/user/gatool-proto/d0014-te-n1/wt-981` at 981212c (P-10). `git status --porcelain` was empty in both before and after every run. |
| Documents | At 1a02008, the manual, the report, CALC-run_matrix and the test plan equal the workspace files (`cmp`), and the workspace report equals my dispatch copy. `check_listings.py` at 1a02008 equals the repo working tree's (sha256 ea78db5b…). `make_listings.py` at 1a02008 has sha256 c8f22801…, the "after" hash of F-0232's Resolution. |
| Spec | `docs/gatool/spec.md` at 1673cee, Table 20 only, read with `git show`. |
| Environment | Python 3.13.18, standard library only; no model run. |
| Scripts and logs | In `/home/user/gatool-proto/d0014-te-n1/`: `logs/p9-1a0.log` (P-9 step 2), `logs/make_listings-check-1a0.log` (P-9 step 3), `logs/p9-probe-*.log` and `logs/p9-neg-f0236.log` (probes and negative check, on copies in `out/`, with diffs), `scripts/p10_ratio.py` (docstring; run as `python3 -I scripts/p10_ratio.py wt-981 /home/user/GeneticAlgorithms`) with its output `logs/p10_ratio.out`. |

### P-9 C-5: the source listings (B-4.11; AC-7)

Step 2, from the root of `wt-1a0` (`W`): `python3 -I tests/gatool/check_listings.py $W --manual $W/.devteam/gatool/docs/general/programmers-manual.md --docs $W/.devteam/gatool/docs/appendices/PM-*.md $W/.devteam/gatool/docs/general/user-guide.md`. This is the fixed script of db54290, with no supplement. Step 3, from the same root: `python3 -I .devteam/gatool/docs/appendices/make_listings.py --check` (I added `-I` only; the script imports the standard library alone).

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| P-9 listings | Pass | 14 modules, 11 appendices: each module has one whole listing, equal to its file line for line (`OK` for all 14). | – |
| P-9 cross-references, manual v8 | Pass | 130 cross-references read and resolved (version 2's 118 plus the 12 `<path>.py:<n>` references of Section 4.4 and the Section 12 register), and 11 line-count rows checked. The two `READ` lines show `tests/gatool/test_validation.py` line 123 of 325 and `tests/gatool/test_presets.py` line 131 of 148, each a `# shortcut:` comment. Two notes (manual lines 157 and 174, `debut` and `genome_record`) are notes, as in version 2. | – |
| P-9 cross-references, user guide v6 | **Fail** | One "not checked": `user-guide.md:379: lines 336 to 338: no module or appendix named or implied`. The sentence, new in user guide v6 Section 6.7 (F-0233), reads "(`ssga/cpga.py` at 73bf5bc, function `decode`, lines 336 to 338; F-0233)". The nearest backquoted name before the range is `decode`, so rule 4 (b) finds no module. The reference itself is right: `ssga/cpga.py` is unchanged from 73bf5bc, `decode` runs from line 291 past line 338, and lines 336 to 338 are the D_max discharge rule the sentence describes. On scratch copies, three rewordings (`ssga/cpga.py:336-338`; `cpga.decode` … lines 336 to 338; "Appendix J, lines 336 to 338") each give `failures: 0; not checked: 0`, and lines 9336 to 9338 in the current wording still give only "not checked", so a wrong range there would not be caught. | F-0243 |
| P-9 step 2 result | **Fail** | `failures: 0; not checked: 1`; exit 1. The pass rule needs no "not checked" entry. | F-0243 |
| P-9 step 3 (`make_listings.py --check`, F-0232) | Pass | Exit 0. The review list holds no `tests/` reference; it prints "note: 2 test-tree reference(s) (`tests/...:N`) left out; they are checked by tests/gatool/check_listings.py at P-9", and "== 0 table row(s) do not match". The script rewrites `PM-A.md` to `PM-K.md` at the default commit 73bf5bc; `git status --porcelain` stays empty afterwards, so they are byte-identical to the committed appendices. | – |
| P-9 regression for F-0236 (negative check) | Pass | A copy of manual v8 with `settings.py:641` → `9641` (Section 4.4, line 250, and register row 3d, line 368), `settings.py:39` → `9039` (row 2a) and `tests/gatool/test_presets.py:131` → `:149` (`out/pm-neg-f0236.md`): four FAIL lines, "lie outside the listing of gatool/settings.py (1 to 708)" three times and "past the end of tests/gatool/test_presets.py (148 lines)"; exit 1. The fix holds at db54290. QA, the finder, confirms F-0236. | – |

### P-10 C-6: the numbers report version 4 changed (B-4.10; AC-6, AC-7)

Report v4 changes one number: Section 3.2's ratio of measured time to spec Table 20's estimate, now "1.5 to 2.2 times the midpoint of that row's estimate (CALC-run_matrix v5, Section 7.3)", in place of v3's "1.5 to 2.3 times the spec's estimates". The rest of v4's changes are citation versions (Table 1's and Table 7's Source lines, the Files table, reference 6). I took this from F-0230's Resolution (the Writer's part) and the report's own Files table and reference 6. As a cross-check, a word diff of `docs/general/report.md` between the second docs commit b3da7a8 (version 2's report commit) and 1a02008 shows only those changes and the frontmatter. Report v4 states the ratio in prose, not in a table, so these rows apply P-10's recompute rule to one sentence, as the dispatch asks.

I recomputed the ratio on my own, from my inputs: the `time_s` of every run file in `results/gatool/560/` and `764/` at 981212c, pooled per spec Table 20 row (`ref`, `af`, `ss`: 30 seeds; `cp`: 10; `cp+spe`: 10), as minutes and unrounded, divided by the midpoint of the row's estimate as spec Table 20 at 1673cee prints it ("about 5" counts as 5, "about 7 to 8" as 7.5). This is the basis the Team Lead ruled under F-0230. My script parses Table 20 from the spec text, not from the notebook.

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| P-10 S3.2 ratio, `ref`/`af`/`ss` | Pass | 560: 9.1428 / 5 = 1.8286 → 1.8; 764: 16.7797 / 7.5 = 2.2373 → 2.2. Equal to CALC-run_matrix v5 Section 7.3, cell `ratio_s.py`, at its printed and unrounded digits. | – (F-0230) |
| P-10 S3.2 ratio, `cp` | Pass | 560: 10.1592 / 6 = 1.6932 → 1.7; 764: 18.1216 / 9.5 = 1.9075 → 1.9. Equal to the cell. | – (F-0230) |
| P-10 S3.2 ratio, `cp+spe` | Pass | 560: 11.7950 / 8 = 1.4744 → 1.5; 764: 20.1557 / 12.5 = 1.6125 → 1.6. Equal to the cell. | – (F-0230) |
| P-10 S3.2 range "1.5 to 2.2" | Pass | Minimum 1.4744 (`cp+spe`, 560), maximum 2.2373 (`ref`/`af`/`ss`, 764); "1.5 to 2.2" at two significant digits, as the report and the notebook print it. Neither end is near a rounding boundary. The report's basis words ("each spec Table 20 row's measured mean per-seed time … the midpoint of that row's estimate") match the cell's basis. The six measured means at 0.01 min (9.14, 16.78, 10.16, 18.12, 11.79, 20.16) equal report Table 7 and notebook v5 Section 7.3. | – (F-0230) |
| P-10 T7 Source (now v5) | Pass | Report Table 7's body equals CALC-run_matrix v5 Section 7.3's S-Table 20 table cell for cell (only the column heading wording differs: "spec Table 20" for "S-Table 20"). v5's change note says no other figure changes; Table 7's numbers were confirmed in version 2 of this file. | – |

### Summary (version 3)

- **P-9 at 1a02008: not met.** Step 2 gives `failures: 0; not checked: 1`, exit 1. The listings and all 130 manual references pass, including the 12 `<path>.py:<n>` references (F-0236). The one "not checked" entry is a new reference in user guide v6 Section 6.7, in a wording the script cannot tie to a module. The reference is right by hand, but P-9's rule needs it checked. Step 3, `make_listings.py --check`, exits 0 with its `tests/` note (F-0232's P-9 part met).
- **P-10 on report v4: met for the changed numbers.** Section 3.2's "1.5 to 2.2" and the six ratios behind it equal my own recomputation and CALC-run_matrix v5 Section 7.3. Table 7 is unchanged and equals its new v5 source. Every other P-10 row stands as in version 2.
- **Findings:** new F-0243 (docs-gap, minor, Technical Writer): user guide v6 line 379's line reference is "not checked" by P-9. F-0236: the regression check passes; I leave its confirmation to QA, the finder. F-0230: the report part matches the notebook; the Engineer, the finder, confirms it. F-0232 is closed by its finder; P-9 step 3 passes. I did not look at F-0241 or F-0242; they are for the Team Lead.
- **Not checked by me:** user guide v6 Section 11.4 and lessons v2 also quote "1.5 to 2.2" (F-0230's Resolution). They are outside P-10, which covers the report.
- **To close P-9:** after F-0243 is fixed (user guide wording, or a script change if the Team Lead rules so), I rerun step 2 at the new docs commit.

## D-0015 confirmation (2026-12-10)

Under TEST-PLAN-001 version 8. I ran P-9 at the fourth docs commit, to confirm F-0243 (mine as finder) and the P-9 side of its duplicate F-0244. I ran no P-10 rows: report version 5 changes no number (see the Record). I changed no product, test or document file, and committed nothing.

### Record

| Item | Value |
|---|---|
| Commits | Fourth docs commit 5255b47 (report v5, user guide v7, manual v9, glossary v6, lessons v3). db54290 and 1a02008 are its ancestors (`git merge-base --is-ancestor`). `git diff --stat 1a02008 5255b47 -- tests gatool ssga benchmarks toybwr` and `git diff --stat 73bf5bc 5255b47 -- gatool ssga toybwr benchmarks` print nothing, so the tests are those of db54290 and the product code is that of 73bf5bc. Between 1a02008 and 5255b47 no file of `docs/appendices/` changes. |
| Worktree (detached, outside the repo tree, read only) | `/home/user/gatool-proto/d0015-te-p1/wt-525` at 5255b47. `git status --porcelain` was empty before and after every run. |
| Documents | At 5255b47, the user guide, the manual, the test plan, results-M6 (version 3) and F-0243 and F-0244 equal the workspace files (`cmp`); the workspace user guide and manual equal my dispatch copies. User guide frontmatter: version 7. |
| Scripts | `tests/gatool/check_listings.py` at 5255b47 has sha256 ea78db5b…, the file of db54290, used as committed with no supplement. `make_listings.py` at 5255b47 has sha256 c8f22801…, as at 1a02008. |
| No P-10 rows | A word diff of `docs/general/report.md` between 1a02008 and 5255b47 shows only the version field, the version note and Appendix A's glossary sentence (no glossary version). No number changes. |
| Environment | Python 3.13.18, standard library only; no model run. |
| Logs | In `/home/user/gatool-proto/d0015-te-p1/`: `logs/p9-525.log` (step 2), `logs/make_listings-check-525.log` (step 3), `logs/p9-neg-badline.log` and `logs/p9-neg-outside-decode.log` (negative checks, on copies in `out/`, with their diffs). |

### P-9 C-5: the source listings (B-4.11; AC-7)

Step 2, from the root of `wt-525` (`W`): `python3 -I tests/gatool/check_listings.py $W --manual $W/.devteam/gatool/docs/general/programmers-manual.md --docs $W/.devteam/gatool/docs/appendices/PM-*.md $W/.devteam/gatool/docs/general/user-guide.md`. Step 3, from the same root: `python3 -I .devteam/gatool/docs/appendices/make_listings.py --check` (I added `-I` only).

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| P-9 listings | Pass | 14 modules, 11 appendices: each module has one whole listing, equal to its file line for line (`OK` for all 14). | – |
| P-9 cross-references, manual v9 | Pass | 130 cross-references read and resolved, and 11 line-count rows checked, as at 1a02008. The two `READ` lines show `tests/gatool/test_validation.py` line 123 of 325 and `tests/gatool/test_presets.py` line 131 of 148 (manual lines 374 and 375), each a `# shortcut:` comment. The two notes (manual lines 157 and 174, `debut` and `genome_record`) are notes, as before. | – |
| P-9 cross-references, user guide v7 (F-0243) | Pass | The script reads 1 cross-reference in the user guide: line 379, Section 6.7, now "(`ssga/cpga.py` at 73bf5bc, function `decode`, Appendix J, lines 336 to 338; F-0233)". No "not checked" entry. Lines 336 to 338 of `ssga/cpga.py` are `if age == 2 and dist[j] > g.dmax:`, `reason[k] = POOR`, `continue`, the D_max discharge rule; Appendix J's listing shows the same line 336. | – (F-0243 closed) |
| P-9 step 2 result | Pass | `cross-references read: 131; line-count rows checked: 11; not checked: 0` and `failures: 0; not checked: 0`; exit 0. | – |
| P-9 regression for F-0243 (negative checks) | Pass | Each on a copy of user guide v7 with one change at line 379, same command with the copy in place of the user guide: (1) lines 9336 to 9338: "FAIL … Appendix J, lines 9336 to 9338: lines 9336 to 9338 lie outside the listing of ssga/cpga.py (1 to 793)"; (2) lines 200 to 202: "FAIL … lie outside decode (lines 291 to 439 of ssga/cpga.py)". Both `failures: 1; not checked: 0`, exit 1. So the reference is checked against both the Appendix J listing and the span of `decode`, and a wrong range is now a failure, not a "not checked" entry. | – |
| P-9 step 3 (`make_listings.py --check`) | Pass | Exit 0. It prints "note: 2 test-tree reference(s) (`tests/...:N`) left out; they are checked by tests/gatool/check_listings.py at P-9" and "== 0 table row(s) do not match". `git status --porcelain` stays empty afterwards, so the rewritten appendices are byte-identical to the committed ones. | – |

### Summary (version 4)

- **P-9 at 5255b47: met.** Step 2 gives `failures: 0; not checked: 0`, exit 0, with 131 cross-references read (130 in the manual, 1 in the user guide) and all 14 listings equal to their files. Step 3 exits 0 with its `tests/` note. This replaces version 3's "not met" for P-9.
- **P-10:** no rows run; report v5 changes no number. Every P-10 row stands as in versions 2 and 3.
- **Findings:** F-0243 closed (2026-12-10): user guide v7 line 379 is read and checked, and the negative checks show a wrong range fails. F-0244 is its duplicate; I leave its confirmation to QA, the finder. No Fail, so no new finding.
