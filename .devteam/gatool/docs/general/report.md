---
id: DOCS-GEN-003
type: docs
author_role: technical-writer
milestone: M6.1
version: 5
status: in-review
owner: team
inputs: [D-0014 (M6.1: F-0230), CALC-run_matrix v5 (Section 7.3, cell `ratio_s.py`; Section 3), F-0230, D-0013 (M6.1 and M5.5), D-0011 (M6.1), BRIEF-001 v2, SPEC-BEH-001 v8 (B-4.10), docs/gatool/spec.md revision 3 (working tree; Sections 3 to 6, 8.2, 8.5, 9 to 12), BN-M6-spec-rev3 v2, CALC-run_matrix v4 (Sections 3, 4, 7.1 to 7.7, 8; new in version 4: the Section 7.3 cell `times_s.py` and Section 7.7 cell (c)), CALC-PRESET-MATCH v1 (Cells R1 to R3), CALC-TOYBWR-IDENTITY v1, BN-M4.4 with its addendum, BN-M4.5, REV-M4.5 (as cited in version 1), results/gatool/ at the results commit 981212c (four compare tables and the run files), docs/cpga/report.md, docs/specpga/report.md, GLOSSARY v4, UG Section 8.4, F-0184, F-0185, F-0204, F-0205, F-0219, F-0220, F-0222, F-0223, F-0229]
visible_to: [team-lead, technical-writer, beta-tester, liaison, release-manager, qa-reviewer, test-engineer]
---
# The Configurable GA Tool (gatool) on the Toy BWR Model: Verification and Performance Report

Version 5 (D-0015) names the glossary in Appendix A without a version (F-0241 item 2); it changes no number.

## 1. Summary

The purpose of the current work is to verify the configurable genetic algorithm (GA) tool `gatool` against the results the developers already hold, and to show how its 12 valid combinations of concepts perform on the 240-, 560- and 764-bundle cores of the toy boiling water reactor (BWR) model.  The tool runs every GA variant the developers have built for the toy model: the reference GA, the correlated phenotype GA (CPGA, token `cp`), the asymmetric fitness GA (AFGA, `af`), the sexual-selection GA (SSGA, `ss`) and slicing with punctuated equilibrium (SPE, `spe`), alone and combined.  This report compiles the 2.0.0 results to date (spec Section 10.2), the freeze of the toy model and the statistical reproduction of the five presets (spec Section 9.1), 10 seeds of all 12 combinations on each core at the default parameters, five parameter-set demonstrations on the 240-bundle core (spec Section 10.3), and the internal verification on the larger cores (spec Section 9.2).  Every spec citation in this report is to revision 3 of the specification, `docs/gatool/spec.md`, which holds the whole revision 3 delta (build note BN-M6-spec-rev3, version 2); "S§" abbreviates a spec section.

The developers froze the numbers on toybwr 2.2.0 (gatool freeze commit 88d908d) and ran all new results on one commit, 73bf5bc.  On the frozen toy model, all five presets pass the statistical match of spec Section 9.1.  The `reference`, `cpga`, `afga` and `ssga` presets reproduce their stored runs exactly (every Welch t 0.00), and `specpga` passes with Welch t between −0.90 and +0.85, with 9 of its 10 reported designs extrapolated past the depletion window.  The matrix of 410 run files is complete, each table carries one model identifier, and an independent rerun of one cell per core reproduced the committed run files exactly.

On the 240-bundle core, the combinations with SPE reach the highest mean F_ref, the reference GA fitness on which every combination is ranked (800.398 for `cp+af+spe` against 799.236 for the reference GA).  However, most of their reported designs have cycle lengths extrapolated past the depletion window, and 6 to 8 of 10 exceed the peak bundle power ratio (PBPR) limit.  On the 560- and 764-bundle cores, spec Section 9.2 is not met for any combination.  Every reported design meets the decoder rules in every cycle, but almost no design settles between 8 and 24 equilibrium cycles (4 of 120 on the 560 core and 0 of 120 on the 764 core), and on the 560 core no combination places all 10 seeds above the reference pattern's F_ref.  Pete decided to record this result as it is (decision #20, option A).  The 8 equilibrium cycles of the defaults were set on the 240-bundle core, and they do not reach equilibrium on the larger cores; the CP designs settle by cycle 24.  Every combination improves on its random generation 0 on the larger cores, by a mean of +14 to +52 in F_ref.  On the 240-bundle core, every seed of every combination and demonstration improves on its generation 0, by a mean of +1.39 to +5.34.

Of the five parameter-set demonstrations on the 240-bundle core, the two with the heuristics off differ from their default configurations by more than the seed scatter on F_ref, cycle length, cost and shutdown margin (and, for `ref`, on PBPR), and the fresh slice first differs on cycle length, cost and shutdown margin but not on F_ref.  With the PBPR penalty taken in the worst state, the mean F_ref of `cp+ss+spe` rises from 799.565 to 800.886 and its mean PBPR falls from 1.049 to 0.997, and 2 of its 10 reported designs exceed the PBPR limit, against 7 of 10.  However, neither change exceeds the seed scatter (Welch t of +1.96 and −2.04).  Therefore, on this one combination, the stricter thermal rule costs SPE on the CP genome no F_ref.  Against the reference GA, the worst-state demonstration leads in mean F_ref by more than the seed scatter (800.886 against 799.236, Welch t of +6.94), and its mean PBPR is within the scatter of the reference GA's (0.997 against 0.998, t = −0.10).  This is the case that spec Section 11 names for revisiting SPE on the reference genome, and for this one demonstration SPE on the CP genome keeps a lead beyond the seed scatter.  However, the result covers one combination, the worst-state rule is a penalty rather than a hard limit, and all 10 of its reported designs have extrapolated cycle lengths (Section 6).

## 2. What Was Run

### 2.1 The Tool and Its Combinations

The tool treats each GA concept as a choice on one of four axes: the genome (reference or `cp`), the fitness form (linear or `af`), the mating (roulette or `ss`) and the schedule (single stage or `spe`).  A combination is named by its tokens joined with "+", and the empty set is `ref`.  SPE needs the CP genome, so 12 of the 16 combinations are valid (spec Table 2, rows 1 to 12).  The five presets `reference`, `cpga`, `afga`, `ssga` and `specpga` stand for the five variants that have stored results on the 240-bundle core.

Every evaluated design carries F_ref, the reference GA fitness with the default figures of merit and the per-core normalizations, whatever fitness the GA selected on.  F_ref is comparable within one core and one model identifier, but not across cores (spec Section 4.2, rule 5).  The other figures in the tables are the cycle length in effective full-power days (EFPD), the fresh-fuel cost per quarter core, the PBPR (peak bundle power divided by the bundle power limit, limit 1.0) and the shutdown margin (SDM).  The reported design is the best design of the hall of fame or, with `ss`, the most appealing of the 10 fittest designs of the final generation (spec Section 4.2, rule 4).

### 2.2 The Frozen Toy Model and the Run Commit

A model identifier names the toy model version and the data file of one problem.  The developers never mix results from different identifiers in one table.  The developers froze the numbers on toybwr 2.2.0 (toybwr commit 576c314), which adds the assembly loadings and extrapolates a cycle length past the depletion window (Section 9).  Table 1 lists the record.

**Table 1.** The freeze record.  The table lists the identifiers of every new table; it holds no results, so it has no parameter set and no extrapolated count.

| Item | Value |
|---|---|
| gatool freeze commit | 88d908d1f53c41f0323dc8028d7ab900e3aa4850 |
| M4.5 commit (all new runs) | 73bf5bc96c2fc9827e382d15fbe3c0326798d35d (changes no number of 88d908d) |
| toybwr | 2.2.0, commit 576c314f2d1a644bb950e01d6f88c56221a1fa87 |
| 240-bundle core identifier | `bwr-toy-2.2.0+data.ad4809074f80` |
| 560-bundle core identifier | `bwr-toy-2.2.0+data.dcbc85aa4eff` |
| 764-bundle core identifier | `bwr-toy-2.2.0+data.8493e4f321f0` |
| Depletion window (7 steps, all three cores) | 684.78 EFPD |
| One depletion step | 97.83 EFPD |
| Stored results' identifier (toybwr 2.0.0) | `bwr-toy-2.0.0+data.4b40e548443b` |

Source: BN-M4.4 (step 1 and the addendum); CALC-run_matrix v5, Sections 3 and 7.1.

The addendum to BN-M4.4 records that the M4.5 commit changes only the run-file record of the hall of fame, status and help text, and tests.  The developers reran seed 0 of the five presets and three other configurations on both commits and found 0 differences outside the commit, run-time and output-folder fields and the new genome record.

### 2.3 The Parameter Set of Every New Table

All new results in Sections 5 to 9 use the parameter set of Table 2, unless a table says otherwise.  It is the default configuration of spec Section 5 with revision 3, as each run file records it.

**Table 2.** Parameter set of the M4.5 runs (defaults).  The runs carry the identifiers of Table 1; the table holds no results, so it gives no extrapolated count.

| Group | Settings |
|---|---|
| Run | seeds 0 to 9 (10 seeds); core 240, 560 or 764; the core's released data file; no fuel selection (fresh types A and B) |
| GA | 75 designs, 75 generations, crossover probability 0.8, mutation probability 0.2, one elite, hall of fame of 5, 8 equilibrium cycles |
| Heuristics | checkerboard, twice-burned periphery and no-adjacent-once-burned rule all on |
| Figures of merit (linear defaults) | `k` w = 100; `pbpr` w = 160, states `mean`; `sdm` w = 160; `eoc` w = 1; `cost` w = 0.2; `cost_per_efpd` off; F0 = 800, roulette floor 0.001 |
| With `af` | `pbpr` asym, w_minus = 160, w_plus = 1.0, x_c = 0.5; `sdm` asym, w_minus = 160, w_plus = 0.2, x_c = 0.5 |
| With `ss` | `cost` off, `cost_per_efpd` in the appeal (w = 1); `top_k_elite` = 10, `top_k_final` = 10, `p_elite` = 0.2, `k_mate` = 3, `rest_k` = 1 |
| With `cp` | loading gene (U-235 and Gd2O3 kg per metre, decision #17), never-silent mutation, `sig_dr` 1.0, `sig_dth` 15°, `sig_fresh` 0.25, `sig_dmax` 0.5, 20 draws, 10 parts, D_max 2.0 pitches frozen, `dr_init` 3.0 |
| With `spe` | stages `[["move"], ["move", "fresh", "dmax"]]`, debut at generation 25, frozen design A, `shared` frozen shuffle, `mutated` debut, newcomers from the fitness elite |

Source: spec Tables 3 to 10 and Table 5; spec Section 6.4, items 1 and 2, and Section 12, item 15 (decision #17); the `config` record of `results/gatool/240/cp+ss+spe/run_seed0.json` and `results/gatool/560/cp/run_seed0.json`; REV-M4.5 item 2 (each run file's configuration equals the driver's).

Because every `cp` combination uses the loading gene, the matrix's `cp` and `cp+spe` are not the `cpga` and `specpga` presets, which keep revision 2's (enrichment, Gd-rod) gene (spec Section 6.4 and spec Table 11).  Their 240-core results are therefore first results, and their run files carry warning W1 and `verified` false (Section 5.1).

### 2.4 Completeness of the Matrix

The developers checked the matrix before any table was made (test plan C-1.0).  There are 410 run files: 41 configurations of seeds 0 to 9, in the blocks 240 (120 files), 240-demo (50), 560 (120) and 764 (120).  Every file is complete, carries the M4.5 commit with no uncommitted change, its core's frozen identifier, the expected configuration hash and a depletion window of 684.7826 EFPD.  Each compare table therefore has one identifier.  The QA Reviewer independently checked all 410 files with 0 problems, and reran one cell per core (240 `cp+spe` seed 9, 560 `cp` seed 5, 764 `cp+spe` seed 2), which reproduced the committed run files leaf by leaf apart from the run time and the output folder.

Source: CALC-run_matrix v4, Sections 7.1 and 7.2; REV-M4.5, items 1 and 2.

## 3. Results to Date: the Verified Baseline on Toy Model 2.0.0

### 3.1 The Stored Comparisons

Tables 3 to 6 compile spec Section 10.2, Tables 16 to 19.  All of them are on the 240-bundle core, toy model 2.0.0 (identifier `bwr-toy-2.0.0+data.4b40e548443b`), with 75 designs, 75 generations, crossover probability 0.8, mutation probability 0.2, one elite, a hall of fame of 5, eight equilibrium cycles, both heuristics on, and every other parameter at the default of spec Section 5.  F_ref is the mean ± the standard deviation over seeds.  These tables predate the tool, and their identifier differs from the frozen one, so they are not mixed with the tables of Sections 5 and 6.  The stored module runs carry no extrapolation flag, so Tables 3 to 6 give no extrapolated count (`compare` prints "n/a" for such runs; UG Section 8.4, item 3).

**Table 3.** Ten-seed comparison of the four GAs (spec Table 16).

| GA (variant) | F_ref | EFPD | Cost (M$) | PBPR | SDM | Fresh | M$ per 100 EFPD | Over PBPR limit | Max PBPR | Mean F_ref within limit |
|---|---|---|---|---|---|---|---|---|---|---|
| Reference GA (`ref`) | 799.236 ± 0.277 | 470.5 ± 35.1 | 25.03 ± 1.45 | 0.998 ± 0.010 | 0.039 ± 0.007 | 20.7 | 5.331 ± 0.261 | 4 of 10 | 1.010 | 799.159 |
| CPGA (`cp`) | 799.234 ± 0.310 | 486.4 ± 33.3 | 24.94 ± 0.68 | 1.005 ± 0.018 | 0.045 ± 0.006 | 20.8 | 5.143 ± 0.271 | 6 of 10 | 1.027 | 799.377 |
| SSGA (`ss`) | 799.651 ± 0.267 | 521.7 ± 4.8 | 25.79 ± 1.24 | 1.007 ± 0.013 | 0.034 ± 0.003 | 21.1 | 4.944 ± 0.231 | 5 of 10 | 1.029 | 799.841 |
| SPECPGA (`cp+spe`) | 800.053 ± 0.587 | 765.8 ± 90.2 | 28.02 ± 1.12 | 1.041 ± 0.043 | 0.014 ± 0.007 | 21.6 | 3.694 ± 0.335 | 7 of 10 | 1.103 | 800.685 |

Source: spec Section 10.2, Table 16 (`results/specpga/comparison/comparison.txt`).

The SPECPGA leads the reference GA and the CPGA by more than the seed scatter (Welch t of +3.98 and +3.90) and the SSGA by about the scatter (t = +1.97).  The Welch t is the t statistic of two samples with unequal variances; for 10 seeds against 10, a value above about 2.1 is roughly significant at 5%.  However, 7 of the 10 SPECPGA designs exceed the PBPR limit, by up to 10.3%, because the fitness averages the PBPR penalty over the states (spec Section 10.2; SPECPGA report, Section 3.2).

**Table 4.** Mean best F_ref by generation, 10 seeds (spec Table 17).

| GA | 0 | 10 | 20 | 25 | 30 | 40 | 50 | 60 | 75 |
|---|---|---|---|---|---|---|---|---|---|
| Reference GA | 796.965 | 798.403 | 798.774 | 798.794 | 798.828 | 798.944 | 798.970 | 799.134 | 799.236 |
| CPGA | 797.940 | 798.769 | 798.889 | 798.946 | 798.954 | 799.124 | 799.137 | 799.152 | 799.234 |
| SSGA | 796.965 | 798.883 | 799.205 | 799.305 | 799.352 | 799.579 | 799.690 | 799.782 | 799.796 |
| SPECPGA | 797.057 | 798.501 | 798.824 | 799.054 | 799.498 | 799.688 | 799.702 | 799.886 | 800.053 |

Source: spec Section 10.2, Table 17.  The SSGA row is the fitness elite's F_ref; its reported design averages 799.651.

**Table 5.** SSGA parameter sets, 10 seeds, Welch t of F_ref against the reference GA (spec Table 18).

| SS setting | Parameters changed from the defaults | F_ref | EFPD | Cost (M$) | M$ per 100 EFPD | t |
|---|---|---|---|---|---|---|
| Elite mating only | `k_mate = 1`, `top_k_elite = top_k_final = 1` (no appeal effect) | 799.722 ± 0.272 | 510.7 ± 27.7 | 25.54 | 5.011 | +3.96 |
| Cost appeal | `cost` in the appeal instead of `cost_per_efpd` | 799.403 ± 0.385 | 484.1 ± 37.8 | 25.07 | 5.196 | +1.11 |
| Strong cost appeal | as cost appeal, with `p_elite = 0.4`, `k_mate = 5`, `rest_k = 2` | 798.718 ± 0.623 | 423.4 ± 41.5 | 24.24 | 5.771 | −2.40 |
| Cost-per-energy appeal (default) | none | 799.651 ± 0.267 | 521.7 ± 4.8 | 25.79 | 4.944 | +3.41 |

Source: spec Section 10.2, Table 18 (`results/ssga-bwr/comparison/comparison.txt`).

**Table 6.** Five-seed AFGA comparison, seeds 0 to 4 (spec Table 19).

| GA | F_ref | F_AF | PBPR | SDM | EFPD | Cost (M$) | Designs meeting PBPR ≤ 1 and SDM ≥ 0.01 |
|---|---|---|---|---|---|---|---|
| Reference GA | 799.170 ± 0.282 | 799.444 | 0.9967 | 0.0387 | 467.0 | 25.4 | 3 of 5 |
| CPGA (revision 2) | 799.106 ± 0.519 | 799.375 | 1.0236 | 0.0416 | 500.8 | 25.4 | 2 of 5 |
| AFGA (`af`) | 799.048 ± 0.426 | 799.353 | 0.9926 | 0.0448 | 447.9 | 24.6 | 5 of 5 |

Source: spec Section 10.2, Table 19 (`results/afga/comparison/comparison.txt`).

### 3.2 Run Time and Computing Cost

Spec Table 20 gave the run time of one seed measured on the 240-bundle core, and estimated the time on the larger cores from the cost of one population evaluation.  Table 7 keeps the spec's figures and gives beside them the per-seed mean and range that the M4.5 runs measured, from each run file's run time, with 4 seeds running at once on 4 cores.

**Table 7.** Wall time of one 75 x 75 seed: spec Table 20 and the M4.5 measurement.  Parameter set: Table 2 (M4.5 columns); the spec Table 20 columns are the spec's figures as it gives them.  Identifiers of the M4.5 columns: as Table 1 (240 `bwr-toy-2.2.0+data.ad4809074f80`, 560 `bwr-toy-2.2.0+data.dcbc85aa4eff`, 764 `bwr-toy-2.2.0+data.8493e4f321f0`).  Extrapolated reported designs: not a quantity of a run time; the counts of the same runs are in Tables 11, 14 and 16.

| GA (configurations) | 240: spec Table 20 (measured) | 240: M4.5 mean (range) | 560: spec Table 20 estimate | 560: M4.5 mean (range) | 764: spec Table 20 estimate | 764: M4.5 mean (range) |
|---|---|---|---|---|---|---|
| Reference GA, AFGA, SSGA (`ref`, `af`, `ss`) | 63–81 s | 67 s (57–73 s) | about 5 min | 9.14 min (7.03–10.26) | about 7 to 8 min | 16.78 min (13.34–18.70) |
| CPGA (`cp`) | 93–95 s | 95 s (90–100 s) | about 6 min | 10.16 min (10.06–10.31) | about 9 to 10 min | 18.12 min (17.81–18.55) |
| SPECPGA (`cp+spe`) | 118–127 s | 111 s (107–116 s) | about 8 min | 11.79 min (11.29–12.17) | about 12 to 13 min | 20.16 min (19.38–20.72) |

Source: spec Table 20; CALC-run_matrix v5, Section 7.3 (cell `times_s.py`: each run file's `time_s`, pooled per row and rounded once).

On the 560- and 764-bundle cores, each spec Table 20 row's measured mean per-seed time is 1.5 to 2.2 times the midpoint of that row's estimate (CALC-run_matrix v5, Section 7.3).  Spec Section 10.3, item 3, estimated the 240 runs on the 560 and 764 cores at "about 32 hours of computing on one core, or about 8 hours on four".  As measured, they took about 56 seed-hours (19.7 on the 560 core and 36.5 on the 764 core), and about 14.6 hours of 4-worker wall time (307 minutes on the 560 core and 567 minutes on the 764 core).  The whole matrix of 410 seeds took about 15.8 hours of wall time.

Source: CALC-run_matrix v5, Section 7.3.

## 4. The Freeze and the Statistical Reproduction of the Presets

### 4.1 The Checks at the Freeze

toybwr 2.2.0 changes a cycle length only where toybwr 2.1.0 stopped at its old cap, two depletion steps past the window (880.43 EFPD on the default problem).  Before the statistical match, the developers checked the frozen toybwr against the earlier versions (spec Section 9.1, checks (a) and (b)).  Table 8 gives the results.

**Table 8.** Checks at the freeze.  Each check names its runs, toybwr versions and cores; the table gives check results, not reported designs of Table 2's parameter set, so it gives no extrapolated count of reported designs (steps 2 (a) and (b) give their extrapolation results in the Result column).

| Step | Check | Result |
|---|---|---|
| 2 (a) | The 560 and 764 reference patterns and 20 random loadings: the extrapolation flag equals toybwr's condition (hot all-rods-out k-eff at the last depletion state at or above the critical target) | pass; reference patterns at 1081.68 and 1146.28 EFPD, no cap |
| 2 (b) | All 64,360 recorded rows of `cpga` and `specpga` seed 0 on toybwr 2.1.0, replayed on the frozen toybwr | pass; the 63,308 rows below the old cap are bit-identical; the 1,052 `specpga` rows at the old cap are at or above it (880.49 to 1194.48 EFPD) and flagged |
| 2 (c) | Seed 0 of `reference`, `cpga`, `afga` and `ssga` reaches the old cap | pass; no evaluation at or above the old cap |
| 3 (a) | Seed 0 of `reference`, `cpga`, `afga` and `ssga` on toybwr 2.0.0 and on the frozen toybwr | pass; bit-identical apart from the fields that name the version |

Source: BN-M4.4, steps 2 and 3 (a); CALC-TOYBWR-IDENTITY, Cells R2, R3a, R3b, R4 and R5.

### 4.2 The Statistical Match

Spec Section 9.1 requires a statistical match of each preset with its stored 240-core runs: Welch |t| < 2.1 on F_ref, EFPD, cost, PBPR and SDM of the reported designs, and the mean best F_ref at generations 10, 25, 50 and 75 within two standard errors of the stored mean.  The standard error (SE) of a generation is the stored standard deviation divided by the square root of the number of stored seeds, and the generation offset is the tool's mean minus the stored mean, in standard errors (CALC-PRESET-MATCH, Section 3).  Pete decided that `specpga` is verified by this match on the frozen toybwr only, with no exact check, and that a failure would be reported as toybwr's change (decision #16; spec Section 9.1, item (c), and Section 12, item 14).  Table 9 gives the results.

**Table 9.** The statistical match of the five presets on the frozen toybwr (240-bundle core): Welch t of each figure (tool minus stored) and generation offset of the mean best F_ref.  Parameter set: each preset at its defaults (spec Table 11; `cpga` and `specpga` on revision 2's gene), 240-bundle core default problem.  Tool runs: identifier `bwr-toy-2.2.0+data.ad4809074f80`; stored runs: `bwr-toy-2.0.0+data.4b40e548443b` (the cross-identifier comparison that spec Section 9.1 sets).

| Preset | Seeds (tool / stored) | t: F_ref | t: EFPD | t: cost | t: PBPR | t: SDM | Offset at gen 10 (SE) | Gen 25 | Gen 50 | Gen 75 | Rerun needed | Reported designs extrapolated | S§9.1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `reference` | 10 / 10 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | no | 0 of 10 | pass |
| `cpga` | 10 / 10 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | no | 0 of 10 | pass |
| `afga` | 5 / 5 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | no | 0 of 5 | pass |
| `ssga` | 10 / 10 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | +0.00 | no | 0 of 10 | pass |
| `specpga` | 10 / 10 | −0.90 | +0.78 | +0.85 | +0.68 | −0.63 | +0.10 | −0.23 | −0.37 | −1.43 | no | 9 of 10 | pass |

Source: CALC-PRESET-MATCH, Cell R1 (the per-preset tables and the summary table); Cell R3, test 16 on the freeze commit 88d908d, prints the same t values and offsets; BN-M4.4, steps 3 (b) and 4.

**Table 9a.** `specpga` on the frozen toybwr against its stored runs, reported designs (mean ± standard deviation over seeds 0 to 9), in the form of the first five figure columns of spec Table 16 (Table 3).  Parameter set and identifiers: as Table 9.  Extrapolated reported designs: 9 of 10 for the tool runs (Table 9); the stored runs carry no flag (Section 3.1).

| Runs | F_ref | EFPD | Cost (M$) | PBPR | SDM |
|---|---|---|---|---|---|
| `specpga`, tool on the frozen toybwr | 799.7874 ± 0.7234 | 795.2625 ± 78.8197 | 28.4100 ± 0.9243 | 1.0539 ± 0.0446 | 0.0130 ± 0.0040 |
| SPECPGA, stored runs (toybwr 2.0.0) | 800.0533 ± 0.5872 | 765.7899 ± 90.2324 | 28.0200 ± 1.1213 | 1.0405 ± 0.0435 | 0.0145 ± 0.0065 |
| Welch t (tool minus stored) | −0.90 | +0.78 | +0.85 | +0.68 | −0.63 |

Source: CALC-PRESET-MATCH, Cell R1 (`specpga`).  Table 3 gives the stored SPECPGA row at the precision of the spec's table.  The four other presets have tool means equal to their stored means in every figure (Cell R1).

The four presets other than `specpga` reproduce each stored seed exactly: in every seed, all five figures of the reported design and the whole history of best F_ref equal the stored ones (CALC-PRESET-MATCH, Cell R2).  Therefore, every Welch t is 0.00 and every generation mean equals the stored one.  This holds because the tool imports the same GA code and draws random numbers in the same order, and because none of their runs reaches the old cap (Table 8, step 2 (c)).

`specpga` passes with no rerun.  Its figure furthest from the stored mean is F_ref (t = −0.90), and its generation furthest from the stored mean is generation 75 (−1.43 standard errors: a mean best F_ref of 799.7874 against the stored 800.0533).  Per seed, `specpga` gives the stored reported design in seeds 1, 3, 4, 5 and 7, and other designs in seeds 0, 2, 6, 8 and 9.  All its reported designs except seed 4's have cycle lengths extrapolated past the window, where toybwr 2.2.0 differs from 2.1.0, and seed 8's (926.47 EFPD) lies past the old cap (CALC-PRESET-MATCH, Cell R2).  Therefore, by decision #16, the stored results of all five presets also count under the frozen 240 identifier, and `VERIFIED_240_IDS` lists `ref`, `cp`, `af`, `ss` and `cp+spe` under `bwr-toy-2.2.0+data.ad4809074f80`, with the presets' old gene (BN-M4.4, step 5).  On the freeze commit, the full test suite passed (561 passed, 6 skipped), and so did test 16, the preset match (5 passed).

## 5. The 12 Combinations on the 240-, 560- and 764-Bundle Cores

Each core has one compare table, made by `python3 -m gatool compare` from the committed run folders.  Every table uses the parameter set of Table 2, seeds 0 to 9, the M4.5 commit and one model identifier.  "Over the PBPR limit" counts reported designs with a PBPR above 1.0 in some state up to the target.  "Extrapolated" counts reported designs whose cycle length the toy model estimated past the end of its 684.78 EFPD depletion window (Section 9).  A Welch t is against `ref` on the same core.

### 5.1 240-Bundle Core

**Table 10.** The 12 combinations on the 240-bundle core, reported designs (mean ± standard deviation over 10 seeds).  Parameter set: Table 2.  Identifier `bwr-toy-2.2.0+data.ad4809074f80`.  Extrapolated reported designs: Table 11.

| Combination | F_ref | EFPD | Cost (M$) | PBPR | SDM | Fresh | A | B | M$ per 100 EFPD |
|---|---|---|---|---|---|---|---|---|---|
| `ref` | 799.236 ± 0.277 | 470.523 ± 35.126 | 25.030 ± 1.447 | 0.998 ± 0.010 | 0.039 ± 0.007 | 20.700 | 11.300 | 9.400 | 5.331 ± 0.261 |
| `cp` | 799.291 ± 0.354 | 488.682 ± 46.784 | 25.080 ± 0.885 | 1.003 ± 0.019 | 0.046 ± 0.008 | 21.000 | 9.900 | 11.100 | 5.161 ± 0.343 |
| `af` | 799.077 ± 0.309 | 446.313 ± 27.718 | 24.410 ± 0.578 | 0.989 ± 0.010 | 0.045 ± 0.006 | 20.300 | 10.400 | 9.900 | 5.487 ± 0.342 |
| `ss` | 799.651 ± 0.267 | 521.661 ± 4.805 | 25.790 ± 1.241 | 1.007 ± 0.013 | 0.034 ± 0.003 | 21.100 | 12.900 | 8.200 | 4.944 ± 0.231 |
| `cp+spe` | 799.838 ± 0.677 | 741.073 ± 154.622 | 27.590 ± 1.758 | 1.045 ± 0.045 | 0.019 ± 0.013 | 21.500 | 19.700 | 1.800 | 3.840 ± 0.624 |
| `cp+af` | 799.226 ± 0.352 | 472.365 ± 37.510 | 24.580 ± 0.611 | 0.989 ± 0.021 | 0.047 ± 0.008 | 20.400 | 10.700 | 9.700 | 5.224 ± 0.292 |
| `cp+ss` | 798.643 ± 1.495 | 532.545 ± 31.416 | 25.380 ± 0.565 | 1.053 ± 0.057 | 0.038 ± 0.006 | 20.800 | 12.500 | 8.300 | 4.777 ± 0.216 |
| `af+ss` | 799.548 ± 0.430 | 512.754 ± 26.578 | 25.620 ± 1.286 | 1.003 ± 0.022 | 0.037 ± 0.006 | 21.000 | 12.600 | 8.400 | 5.004 ± 0.264 |
| `cp+af+ss` | 798.593 ± 2.012 | 588.792 ± 65.990 | 26.590 ± 1.303 | 1.072 ± 0.093 | 0.031 ± 0.010 | 21.700 | 13.600 | 8.100 | 4.545 ± 0.303 |
| `cp+af+spe` | 800.398 ± 0.789 | 785.394 ± 94.949 | 28.420 ± 1.328 | 1.016 ± 0.055 | 0.014 ± 0.009 | 22.000 | 21.100 | 0.900 | 3.662 ± 0.402 |
| `cp+ss+spe` | 799.565 ± 2.014 | 801.617 ± 93.966 | 28.180 ± 1.197 | 1.049 ± 0.076 | 0.013 ± 0.007 | 21.800 | 21.000 | 0.800 | 3.552 ± 0.354 |
| `cp+af+ss+spe` | 799.565 ± 2.800 | 829.523 ± 50.681 | 28.580 ± 0.567 | 1.060 ± 0.110 | 0.013 ± 0.004 | 22.000 | 21.900 | 0.100 | 3.453 ± 0.149 |

Source: `results/gatool/240/comparison/comparison.txt`.  Fresh, A and B are mean counts per quarter core.

**Table 11.** The 12 combinations on the 240-bundle core: thermal limit, extrapolation, Welch t and verification status.  Parameter set: Table 2.  Identifier `bwr-toy-2.2.0+data.ad4809074f80`.

| Combination | Over PBPR limit | Max PBPR | Mean F_ref within limit | Extrapolated | Welch t of F_ref against `ref` | Verified (run file) |
|---|---|---|---|---|---|---|
| `ref` | 4 of 10 | 1.010 | 799.159 | 0 of 10 | – | yes |
| `cp` | 5 of 10 | 1.037 | 799.162 | 0 of 10 | +0.38 | no, first result (loading gene) |
| `af` | 0 of 10 | 0.999 | 799.077 | 0 of 10 | −1.21 | yes |
| `ss` | 5 of 10 | 1.029 | 799.841 | 0 of 10 | +3.41 | yes |
| `cp+spe` | 8 of 10 | 1.111 | 799.961 | 7 of 10 | +2.60 | no, first result (loading gene) |
| `cp+af` | 4 of 10 | 1.019 | 799.145 | 0 of 10 | −0.07 | no, first result |
| `cp+ss` | 10 of 10 | 1.147 | n/a | 0 of 10 | −1.23 | no, first result |
| `af+ss` | 3 of 10 | 1.055 | 799.708 | 0 of 10 | +1.93 | no, first result |
| `cp+af+ss` | 5 of 10 | 1.240 | 800.249 | 1 of 10 | −1.00 | no, first result |
| `cp+af+spe` | 6 of 10 | 1.114 | 800.795 | 9 of 10 | +4.39 | no, first result |
| `cp+ss+spe` | 7 of 10 | 1.204 | 801.174 | 9 of 10 | +0.51 | no, first result |
| `cp+af+ss+spe` | 8 of 10 | 1.354 | 801.211 | 10 of 10 | +0.37 | no, first result |

Source: `results/gatool/240/comparison/comparison.txt`; the `verified` field and warnings of each folder's `run_seed0.json`.  "n/a" means no design is within the limit.

The `ref` and `ss` rows of Table 10 equal the stored rows of Table 3 to every printed digit, as the statistical match of Section 4 predicts.  `af` is verified on its 5 stored seeds and adds seeds 5 to 9 here.  The `cp` and `cp+spe` rows differ from Table 3, because the matrix runs them on the loading gene (decision #17), whereas Table 3's CPGA and SPECPGA use revision 2's gene.  These two combinations, and the seven that spec Table 2 calls new, are first results.

The SPE combinations lead in mean F_ref.  `cp+af+spe` has the highest mean F_ref (800.398) and the largest Welch t against the reference GA (+4.39), followed by `cp+spe` (+2.60).  However, the SPE designs are of the kind the SPECPGA report describes: almost all fresh fuel is design A (19.700 to 21.900 A bundles of 21.500 to 22.000 fresh bundles), the mean cycle length is 741.073 to 829.523 EFPD against the 620 EFPD target, 7 to 10 of the 10 reported designs are extrapolated past the window, and 6 to 8 of 10 exceed the PBPR limit.  The SS combinations on the CP genome (`cp+ss`, `cp+af+ss`, `cp+ss+spe`, `cp+af+ss+spe`) have the widest scatter in F_ref (1.495 to 2.800) and the largest PBPR (up to 1.354).  `af` is the only combination with no reported design over the PBPR limit.  With 10 seeds, a difference in mean F_ref of about 0.3 is within the seed scatter of the 240-bundle core, so most differences between combinations without SPE are not resolved.

**Table 12.** Mean best F_ref by generation on the 240-bundle core (10 seeds).  Parameter set: Table 2.  Identifier `bwr-toy-2.2.0+data.ad4809074f80`.  Extrapolated reported designs: Table 11.

| Combination | 0 | 10 | 25 | 50 | 75 |
|---|---|---|---|---|---|
| `ref` | 796.965 | 798.403 | 798.794 | 798.970 | 799.236 |
| `cp` | 797.854 | 798.572 | 798.936 | 799.068 | 799.291 |
| `af` | 796.965 | 798.425 | 798.741 | 798.929 | 799.077 |
| `ss` | 796.965 | 798.883 | 799.305 | 799.690 | 799.796 |
| `cp+spe` | 797.057 | 798.538 | 798.982 | 799.494 | 799.838 |
| `cp+af` | 797.840 | 798.497 | 799.069 | 799.168 | 799.226 |
| `cp+ss` | 797.854 | 799.342 | 799.613 | 799.703 | 799.745 |
| `af+ss` | 796.965 | 798.856 | 799.279 | 799.581 | 799.715 |
| `cp+af+ss` | 797.840 | 799.209 | 799.489 | 799.779 | 799.979 |
| `cp+af+spe` | 797.057 | 798.749 | 799.937 | 800.269 | 800.398 |
| `cp+ss+spe` | 797.057 | 798.827 | 799.660 | 800.064 | 800.200 |
| `cp+af+ss+spe` | 797.057 | 799.403 | 800.006 | 800.738 | 800.836 |

Source: `results/gatool/240/comparison/comparison.txt` ("Mean best F_ref by generation"; the table there also gives generations 20, 24, 26, 30, 40, 60 and 70).  With `ss`, this is the fitness elite's F_ref, as in Table 4.

### 5.2 560-Bundle Core

**Table 13.** The 12 combinations on the 560-bundle core, reported designs (mean ± standard deviation over 10 seeds).  Parameter set: Table 2.  Identifier `bwr-toy-2.2.0+data.dcbc85aa4eff`.  Extrapolated reported designs: Table 14.

| Combination | F_ref | EFPD | Cost (M$) | PBPR | SDM | Fresh | A | B | M$ per 100 EFPD |
|---|---|---|---|---|---|---|---|---|---|
| `ref` | 779.626 ± 4.767 | 458.510 ± 24.851 | 55.880 ± 0.973 | 1.314 ± 0.109 | 0.049 ± 0.012 | 47.000 | 20.900 | 26.100 | 12.209 ± 0.447 |
| `cp` | 764.876 ± 4.482 | 544.033 ± 123.756 | 56.590 ± 2.568 | 1.736 ± 0.130 | 0.053 ± 0.017 | 47.700 | 20.600 | 27.100 | 10.682 ± 1.405 |
| `af` | 779.890 ± 7.155 | 463.155 ± 33.620 | 56.000 ± 0.891 | 1.298 ± 0.115 | 0.054 ± 0.009 | 47.000 | 21.500 | 25.500 | 12.133 ± 0.652 |
| `ss` | 782.684 ± 13.582 | 472.505 ± 32.473 | 56.120 ± 0.791 | 1.250 ± 0.131 | 0.051 ± 0.012 | 47.000 | 22.100 | 24.900 | 11.916 ± 0.633 |
| `cp+spe` | 779.798 ± 3.143 | 1147.563 ± 75.837 | 61.990 ± 1.351 | 1.472 ± 0.099 | 0.015 ± 0.005 | 47.700 | 47.600 | 0.100 | 5.422 ± 0.363 |
| `cp+af` | 765.256 ± 5.903 | 591.672 ± 219.789 | 57.250 ± 3.843 | 1.677 ± 0.103 | 0.047 ± 0.020 | 48.300 | 20.600 | 27.700 | 10.391 ± 2.180 |
| `cp+ss` | 747.135 ± 12.233 | 596.789 ± 49.949 | 57.020 ± 0.761 | 2.162 ± 0.276 | 0.047 ± 0.011 | 47.000 | 26.600 | 20.400 | 9.604 ± 0.657 |
| `af+ss` | 779.494 ± 6.448 | 470.091 ± 27.300 | 56.320 ± 0.950 | 1.302 ± 0.083 | 0.049 ± 0.009 | 47.000 | 23.100 | 23.900 | 12.007 ± 0.510 |
| `cp+af+ss` | 748.720 ± 10.014 | 583.175 ± 63.069 | 57.120 ± 1.610 | 2.008 ± 0.204 | 0.044 ± 0.015 | 47.600 | 23.800 | 23.800 | 9.882 ± 0.915 |
| `cp+af+spe` | 780.809 ± 3.070 | 1182.113 ± 57.916 | 62.280 ± 1.275 | 1.420 ± 0.080 | 0.017 ± 0.006 | 48.000 | 47.400 | 0.600 | 5.282 ± 0.319 |
| `cp+ss+spe` | 765.879 ± 14.033 | 1286.981 ± 43.064 | 61.040 ± 0.097 | 1.579 ± 0.150 | 0.013 ± 0.004 | 47.000 | 46.700 | 0.300 | 4.748 ± 0.162 |
| `cp+af+ss+spe` | 773.299 ± 8.276 | 1284.048 ± 38.148 | 61.260 ± 0.883 | 1.535 ± 0.120 | 0.012 ± 0.003 | 47.200 | 46.700 | 0.500 | 4.776 ± 0.188 |

Source: `results/gatool/560/comparison/comparison.txt`.

**Table 14.** The 12 combinations on the 560-bundle core: thermal limit, extrapolation and Welch t.  Parameter set: Table 2.  Identifier `bwr-toy-2.2.0+data.dcbc85aa4eff`.  No combination has stored results on this core, so every row is a first result.

| Combination | Over PBPR limit | Max PBPR | Mean 160 f_pbpr (F penalty) | Extrapolated | Welch t of F_ref against `ref` |
|---|---|---|---|---|---|
| `ref` | 10 of 10 | 1.473 | 19.50 | 0 of 10 | – |
| `cp` | 10 of 10 | 1.874 | 34.68 | 1 of 10 | −7.13 |
| `af` | 10 of 10 | 1.496 | 19.30 | 0 of 10 | +0.10 |
| `ss` | 10 of 10 | 1.561 | 16.62 | 0 of 10 | +0.67 |
| `cp+spe` | 10 of 10 | 1.636 | 21.85 | 10 of 10 | +0.10 |
| `cp+af` | 10 of 10 | 1.861 | 34.40 | 2 of 10 | −5.99 |
| `cp+ss` | 10 of 10 | 2.683 | 53.07 | 0 of 10 | −7.83 |
| `af+ss` | 10 of 10 | 1.442 | 19.79 | 0 of 10 | −0.05 |
| `cp+af+ss` | 10 of 10 | 2.272 | 51.31 | 0 of 10 | −8.81 |
| `cp+af+spe` | 10 of 10 | 1.549 | 20.90 | 10 of 10 | +0.66 |
| `cp+ss+spe` | 10 of 10 | 1.916 | 35.80 | 10 of 10 | −2.93 |
| `cp+af+ss+spe` | 10 of 10 | 1.822 | 28.02 | 10 of 10 | −2.09 |

Source: `results/gatool/560/comparison/comparison.txt`.

### 5.3 764-Bundle Core

**Table 15.** The 12 combinations on the 764-bundle core, reported designs (mean ± standard deviation over 10 seeds).  Parameter set: Table 2.  Identifier `bwr-toy-2.2.0+data.8493e4f321f0`.  Extrapolated reported designs: Table 16.

| Combination | F_ref | EFPD | Cost (M$) | PBPR | SDM | Fresh | A | B | M$ per 100 EFPD |
|---|---|---|---|---|---|---|---|---|---|
| `ref` | 757.785 ± 5.673 | 463.416 ± 46.233 | 75.520 ± 0.999 | 1.525 ± 0.177 | 0.053 ± 0.007 | 64.000 | 25.600 | 38.400 | 16.415 ± 1.330 |
| `cp` | 753.453 ± 5.824 | 514.507 ± 33.350 | 75.960 ± 1.006 | 1.657 ± 0.165 | 0.061 ± 0.005 | 64.000 | 27.800 | 36.200 | 14.813 ± 0.854 |
| `af` | 760.666 ± 9.004 | 458.989 ± 26.368 | 75.420 ± 0.643 | 1.545 ± 0.134 | 0.052 ± 0.007 | 64.000 | 25.100 | 38.900 | 16.474 ± 0.825 |
| `ss` | 759.937 ± 10.677 | 487.811 ± 40.576 | 76.160 ± 0.672 | 1.578 ± 0.155 | 0.052 ± 0.008 | 64.000 | 28.800 | 35.200 | 15.697 ± 1.129 |
| `cp+spe` | 756.275 ± 5.801 | 1184.561 ± 74.481 | 82.960 ± 0.280 | 1.699 ± 0.079 | 0.023 ± 0.008 | 64.000 | 62.800 | 1.200 | 7.029 ± 0.457 |
| `cp+af` | 752.213 ± 14.893 | 508.424 ± 33.551 | 75.760 ± 0.883 | 1.636 ± 0.203 | 0.058 ± 0.013 | 64.000 | 26.800 | 37.200 | 14.952 ± 0.859 |
| `cp+ss` | 719.863 ± 9.032 | 589.414 ± 36.707 | 76.900 ± 0.732 | 2.312 ± 0.140 | 0.056 ± 0.006 | 64.000 | 32.500 | 31.500 | 13.086 ± 0.700 |
| `af+ss` | 767.179 ± 13.931 | 471.274 ± 19.664 | 76.060 ± 0.849 | 1.424 ± 0.170 | 0.052 ± 0.013 | 64.000 | 28.300 | 35.700 | 16.158 ± 0.507 |
| `cp+af+ss` | 730.033 ± 15.033 | 551.167 ± 6.636 | 76.280 ± 0.464 | 2.105 ± 0.263 | 0.061 ± 0.007 | 64.000 | 29.400 | 34.600 | 13.841 ± 0.145 |
| `cp+af+spe` | 756.220 ± 3.891 | 1184.397 ± 107.228 | 82.970 ± 0.476 | 1.681 ± 0.081 | 0.022 ± 0.005 | 64.100 | 62.300 | 1.800 | 7.059 ± 0.658 |
| `cp+ss+spe` | 737.805 ± 6.062 | 1341.558 ± 24.751 | 82.980 ± 0.290 | 1.815 ± 0.150 | 0.013 ± 0.002 | 64.000 | 62.900 | 1.100 | 6.187 ± 0.107 |
| `cp+af+ss+spe` | 739.108 ± 12.907 | 1326.816 ± 48.332 | 83.060 ± 0.135 | 1.759 ± 0.079 | 0.014 ± 0.007 | 64.000 | 63.300 | 0.700 | 6.268 ± 0.231 |

Source: `results/gatool/764/comparison/comparison.txt`.

**Table 16.** The 12 combinations on the 764-bundle core: thermal limit, extrapolation and Welch t.  Parameter set: Table 2.  Identifier `bwr-toy-2.2.0+data.8493e4f321f0`.  Every row is a first result.

| Combination | Over PBPR limit | Max PBPR | Mean 160 f_pbpr (F penalty) | Extrapolated | Welch t of F_ref against `ref` |
|---|---|---|---|---|---|
| `ref` | 10 of 10 | 1.970 | 41.28 | 0 of 10 | – |
| `cp` | 10 of 10 | 1.854 | 46.02 | 0 of 10 | −1.68 |
| `af` | 10 of 10 | 1.841 | 38.36 | 0 of 10 | +0.86 |
| `ss` | 10 of 10 | 1.803 | 39.41 | 0 of 10 | +0.56 |
| `cp+spe` | 10 of 10 | 1.845 | 45.44 | 10 of 10 | −0.59 |
| `cp+af` | 10 of 10 | 1.954 | 47.21 | 0 of 10 | −1.11 |
| `cp+ss` | 10 of 10 | 2.528 | 80.19 | 0 of 10 | −11.24 |
| `af+ss` | 10 of 10 | 1.718 | 32.11 | 0 of 10 | +1.97 |
| `cp+af+ss` | 10 of 10 | 2.450 | 69.70 | 0 of 10 | −5.46 |
| `cp+af+spe` | 10 of 10 | 1.831 | 45.49 | 10 of 10 | −0.72 |
| `cp+ss+spe` | 10 of 10 | 2.108 | 63.39 | 10 of 10 | −7.61 |
| `cp+af+ss+spe` | 10 of 10 | 1.930 | 58.71 | 10 of 10 | −4.19 |

Source: `results/gatool/764/comparison/comparison.txt`.

### 5.4 What the Larger Cores Show

On the 560- and 764-bundle cores, every reported design of every combination exceeds the PBPR limit (10 of 10 in every row of Tables 14 and 16), with a largest PBPR of 1.442 to 2.683.  The PBPR penalty in F is large (16.62 to 80.19 on average), and the GAs still trade it for criticality and cycle length.  This is a result for the report, not a criterion of spec Section 9.2 (CALC-run_matrix v4, Section 7.4).  F_ref is not comparable across cores, because the normalizations differ by core (spec Section 4.2, rule 5).

No combination leads `ref` by more than the scatter on the larger cores: the largest Welch t of F_ref against `ref` is +0.67 (`ss`) on the 560 core and +1.97 (`af+ss`) on the 764 core.  The combinations of the CP genome with `ss` but without `spe` (`cp+ss`, `cp+af+ss`) fall well below `ref` on both cores (t −7.83 and −8.81 on the 560 core, −11.24 and −5.46 on the 764 core), with the largest PBPR of any combination.  As on the 240 core, the SPE combinations load almost only design A and run the longest cycles (1147.563 to 1341.558 EFPD on average), and all 10 of their reported designs are extrapolated on both cores.  Their F_ref therefore rests partly on extrapolated cycle lengths, whose accuracy Section 9 discusses.  The scatter between seeds is much larger than on the 240 core (standard deviations of F_ref of 3.070 to 15.033), so 10 seeds resolve only large differences.

## 6. Parameter-Set Demonstrations on the 240-Bundle Core

Spec Section 10.3, item 4, asks for four parameter-set demonstrations on the 240-bundle core, 10 seeds each.  Item (d) applies to two combinations, so there are five configurations.  Each changes one setting from Table 2, and each therefore carries warning W3 (the configuration differs from the verified one).

**Table 17.** The parameter sets of the five demonstrations.  Identifier of every demonstration: `bwr-toy-2.2.0+data.ad4809074f80`.  The table holds no results; the extrapolated counts are in Table 18.

| Demonstration (folder) | Combination | Change from Table 2 | Spec Section 10.3, item 4 |
|---|---|---|---|
| `cp+ss+spe_pbpr-worst` | `cp+ss+spe` | `fom.pbpr.states = "worst"` | (a) |
| `cp+ss+spe_fresh-first` | `cp+ss+spe` | `spe.stages = [["fresh"], ["move", "fresh", "dmax"]]` | (b) |
| `cp+ss+spe_top-k-elite-3` | `cp+ss+spe` | `ss.top_k_elite = 3` | (c) |
| `ref_heuristics-off` | `ref` | `heuristics.checkerboard = false`, `heuristics.twice_burned_periphery = false` | (d) |
| `cp_heuristics-off` | `cp` | `heuristics.checkerboard = false`, `heuristics.twice_burned_periphery = false` | (d) |

Source: spec Section 10.3, item 4; the `config` record of each folder's `run_seed0.json` against the same combination's folder in `results/gatool/240/` (the only other differences are the wave's seeds, workers and output folder, which no number depends on; CALC-run_matrix v4, Section 4, assumption 1).

**Table 18.** The five demonstrations, reported designs (mean ± standard deviation over 10 seeds), with the default rows of Tables 10 and 11 for reference.  Parameter set: Table 2 with the change of Table 17 (default rows: Table 2).  Identifier `bwr-toy-2.2.0+data.ad4809074f80`.  Extrapolated reported designs: the last column.

| Configuration | F_ref | EFPD | Cost (M$) | PBPR | SDM | Fresh (A / B) | M$ per 100 EFPD | Over PBPR limit | Max PBPR | Mean F_ref within limit | Extrapolated |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `cp+ss+spe` (default) | 799.565 ± 2.014 | 801.617 ± 93.966 | 28.180 ± 1.197 | 1.049 ± 0.076 | 0.013 ± 0.007 | 21.800 (21.000 / 0.800) | 3.552 ± 0.354 | 7 of 10 | 1.204 | 801.174 | 9 of 10 |
| `cp+ss+spe_pbpr-worst` | 800.886 ± 0.699 | 849.922 ± 52.696 | 28.820 ± 0.473 | 0.997 ± 0.031 | 0.013 ± 0.003 | 22.200 (22.000 / 0.200) | 3.400 ± 0.167 | 2 of 10 | 1.058 | 801.157 | 10 of 10 |
| `cp+ss+spe_fresh-first` | 798.345 ± 1.158 | 529.593 ± 16.873 | 25.340 ± 0.493 | 1.070 ± 0.060 | 0.034 ± 0.007 | 20.800 (12.300 / 8.500) | 4.788 ± 0.135 | 8 of 10 | 1.148 | 799.872 | 0 of 10 |
| `cp+ss+spe_top-k-elite-3` | 800.083 ± 1.821 | 817.787 ± 76.482 | 28.500 ± 0.950 | 1.040 ± 0.079 | 0.013 ± 0.002 | 22.000 (21.500 / 0.500) | 3.506 ± 0.252 | 5 of 10 | 1.243 | 801.166 | 9 of 10 |
| `ref` (default) | 799.236 ± 0.277 | 470.523 ± 35.126 | 25.030 ± 1.447 | 0.998 ± 0.010 | 0.039 ± 0.007 | 20.700 (11.300 / 9.400) | 5.331 ± 0.261 | 4 of 10 | 1.010 | 799.159 | 0 of 10 |
| `ref_heuristics-off` | 801.105 ± 0.167 | 857.088 ± 100.997 | 38.070 ± 2.694 | 0.962 ± 0.031 | 0.013 ± 0.002 | 30.500 (22.600 / 7.900) | 4.500 ± 0.626 | 0 of 10 | 0.995 | 801.105 | 10 of 10 |
| `cp` (default) | 799.291 ± 0.354 | 488.682 ± 46.784 | 25.080 ± 0.885 | 1.003 ± 0.019 | 0.046 ± 0.008 | 21.000 (9.900 / 11.100) | 5.161 ± 0.343 | 5 of 10 | 1.037 | 799.162 | 0 of 10 |
| `cp_heuristics-off` | 800.916 ± 0.480 | 817.785 ± 192.436 | 31.600 ± 1.351 | 0.980 ± 0.029 | 0.016 ± 0.006 | 26.000 (15.000 / 11.000) | 4.035 ± 0.809 | 1 of 10 | 1.032 | 800.992 | 6 of 10 |

Source: `results/gatool/240-demo/comparison/comparison.txt`; default rows from `results/gatool/240/comparison/comparison.txt`.  Both tables have the same identifier, the same seeds and the same commit.

Table 18a gives the Welch t of each demonstration against its default configuration: the three `cp+ss+spe` demonstrations against `cp+ss+spe`, and each heuristics-off demonstration against its own combination, all from the same commit, seeds and identifier.  As in Section 3.1, a |t| above about 2.1 is roughly significant at 5% for 10 seeds against 10, and the developers call a difference with |t| below 2.1 within the seed scatter.  The committed compare table of the demonstrations gives the Welch t against its first folder, `cp+ss+spe_pbpr-worst`, which is not a default; CALC-run_matrix v4 reproduces its four Welch lines exactly with the same code (its Section 7.7, cell (b)).

**Table 18a.** Welch t of each demonstration against its default configuration (demonstration minus default), reported designs, 10 seeds each.  Parameter set: Table 2 with the change of Table 17.  Identifier `bwr-toy-2.2.0+data.ad4809074f80`.  Extrapolated reported designs: Table 18.

| Demonstration | Default | t: F_ref | t: EFPD | t: cost | t: PBPR | t: SDM |
|---|---|---|---|---|---|---|
| `cp+ss+spe_pbpr-worst` (a) | `cp+ss+spe` | +1.96 | +1.42 | +1.57 | −2.04 | −0.18 |
| `cp+ss+spe_fresh-first` (b) | `cp+ss+spe` | −1.66 | −9.01 | −6.94 | +0.67 | +6.98 |
| `cp+ss+spe_top-k-elite-3` (c) | `cp+ss+spe` | +0.60 | +0.42 | +0.66 | −0.26 | −0.34 |
| `ref_heuristics-off` (d) | `ref` | +18.25 | +11.43 | +13.48 | −3.46 | −11.09 |
| `cp_heuristics-off` (d) | `cp` | +8.62 | +5.26 | +12.77 | −2.08 | −9.22 |

Source: CALC-run_matrix v4, Section 7.7, cell (b) (`welch_demo.py`, `gatool.compare.welch` on the committed run files at the results commit 981212c).  The means and standard deviations beside each t in that cell equal the rows of Table 18.

Table 18b gives the Welch t of the worst-state demonstration against the reference GA, `ref`, the comparison that spec Section 11's condition asks about (item 1 below).

**Table 18b.** Welch t of the worst-state demonstration against the reference GA (demonstration minus `ref`), reported designs, mean ± standard deviation over seeds 0 to 9.  Parameter set: Table 2 with `fom.pbpr.states = "worst"` (Table 17) for the demonstration, and Table 2 for `ref`.  Identifier `bwr-toy-2.2.0+data.ad4809074f80`.  Extrapolated reported designs: 10 of 10 for the demonstration and 0 of 10 for `ref` (Table 18).

| Figure | `cp+ss+spe_pbpr-worst` | `ref` | Welch t |
|---|---|---|---|
| F_ref | 800.886 ± 0.699 | 799.236 ± 0.277 | +6.94 |
| EFPD | 849.922 ± 52.696 | 470.523 ± 35.126 | +18.94 |
| Cost (M$) | 28.820 ± 0.473 | 25.030 ± 1.447 | +7.87 |
| PBPR | 0.997 ± 0.031 | 0.998 ± 0.010 | −0.10 |
| SDM | 0.013 ± 0.003 | 0.039 ± 0.007 | −10.74 |

Source: CALC-run_matrix v4, Section 7.7, cell (c) (`welch_ref.py`, `gatool.compare.welch` on the committed run files at the results commit 981212c).  The cell's own check reproduces the committed Welch line of `cp+ss+spe` against `ref` (F_ref +0.51, Table 11) exactly.

1. **Worst-state PBPR (a).**  With the PBPR penalty taken in the worst state, 2 of 10 reported designs exceed the limit (largest PBPR 1.058), against 7 of 10 (1.204) with the default averaging.  The mean PBPR falls from 1.049 to 0.997 (t = −2.04), and the mean F_ref rises from 799.565 to 800.886 (t = +1.96), above every default combination of Table 10.  However, both differences lie just within the seed scatter, and no figure differs from the default by more than it.  The designs remain nearly all design A (22.000 of 22.200 fresh bundles), with every cycle length extrapolated (10 of 10).

   Spec Section 11 recommends revisiting SPE on the reference genome only if SPE on the CP genome keeps its lead once the thermal limit is enforced (spec Section 10.3, item 4a).  On this demonstration, taking the PBPR penalty in the worst state brings most `cp+ss+spe` designs within the PBPR limit, and the mean F_ref does not fall.  Therefore, the developers find that, within the seed scatter, the SPE combination loses no F_ref to the stricter thermal rule.  Against the reference GA (Table 18b), the worst-state demonstration leads in F_ref by more than the seed scatter (t = +6.94), with longer cycles (t = +18.94), a higher cost (t = +7.87) and a lower SDM (t = −10.74); its PBPR is within the scatter of the reference GA's (t = −0.10).  With the default averaging, `cp+ss+spe` leads `ref` by less than the seed scatter (t = +0.51, Table 11).  Therefore, for this one demonstration, SPE on the CP genome keeps a lead over the reference GA beyond the seed scatter under the stricter thermal rule, which is the case that spec Section 11 names.  However, three qualifiers apply.  First, the worst-state rule is a penalty in the fitness, not a hard limit, so 2 of 10 designs still exceed the limit.  Second, all 10 reported designs are extrapolated past the window, so their F_ref rests partly on extrapolated cycle lengths (Section 9).  Third, the result covers `cp+ss+spe` only: spec Section 10.3, item 4 (a), names this one demonstration, and no other SPE combination was run under the worst-state rule (CALC-run_matrix v4, Section 8, item 8).
2. **Fresh slice first (b).**  With the fresh designs sliced first under the shared frozen shuffle, the GA loads a mix of A and B (12.300 / 8.500), runs 529.593 EFPD with no extrapolated design, and reaches a mean F_ref of 798.345, the lowest of the five.  The cycle is shorter, the cost lower and the SDM higher than with the default slice order, each by more than the seed scatter (t = −9.01, −6.94 and +6.98).  The lower F_ref (t = −1.66) and the higher PBPR (t = +0.67) are within the scatter.
3. **Picky appeal elite (c).**  With `ss.top_k_elite` = 3, the mean F_ref is 800.083 against 799.565, and 5 of 10 designs exceed the PBPR limit against 7 of 10.  No figure differs from the default by more than the seed scatter (the largest |t| is 0.66, on cost).
4. **Heuristics off (d).**  Without the checkerboard and the twice-burned periphery, both genomes load more fresh fuel (30.500 and 26.000 bundles, against 20.700 and 21.000), cost more (38.070 and 31.600 M$), run longer cycles, and reach higher F_ref (801.105 and 800.916) with fewer designs over the PBPR limit (0 and 1 of 10).  `ref` with the heuristics off has the smallest scatter of any 240-core configuration (0.167), and all 10 of its reported designs are extrapolated.  The heuristics therefore limit the batch size, and the fitness as defined rewards the larger batches, as the CPGA report found for its first (v0) comparison.  For `ref`, every figure differs from the default by more than the seed scatter (t = +18.25 on F_ref, +11.43 on EFPD, +13.48 on cost, −3.46 on PBPR and −11.09 on SDM).  For `cp`, F_ref, EFPD, cost and SDM do too (t = +8.62, +5.26, +12.77 and −9.22), and the lower PBPR (t = −2.08) lies just within the scatter.

## 7. Verification on the Larger Cores (Spec Section 9.2)

### 7.1 The Criteria and the Decision

No stored results exist on the 560- and 764-bundle cores.  Therefore, spec Section 9.2 sets an internal verification there, in three parts:

1. **Decoder rules.**  Every reported design meets the decoder rules in every equilibrium cycle.
2. **Settled equilibrium cycles.**  Each reported design passes the settling test of the CPGA report: the design is evaluated for the run's 8 cycles and for 24 cycles, and it is settled when F_ref changes by less than 0.01 and the cycle length by less than 2 EFPD.  The settling residual is the largest change in beginning-of-cycle exposure between the last two cycles, in GWd/t.
3. **Improvement on the reference pattern.**  The best F_ref at generation 75 lies above the core's reference pattern evaluated through the same fitness (the bar).

A combination meets S§9.2 on a core when parts 1, 2 and 3 pass, and parts 2 and 3 pass only when all 10 seeds pass (F-0128, option 1).  Pete decided to record the result as it is (decision #20, option A, "Record it as it is"; spec Section 12, item 16).  **S§9.2 is not met on the 560- and 764-bundle cores, for any of the 12 combinations.**  Part 1 passes everywhere.  Part 2 fails for every combination on both cores.  Part 3 fails for every combination on the 560 core and for `af` and `cp+af` on the 764 core.  The developers report settling as a measurement, as the CPGA report did, and the figures follow.

**Table 19.** S§9.2 verdict per combination and core.  Parameter set: Table 2.  Identifiers: 560 `bwr-toy-2.2.0+data.dcbc85aa4eff`; 764 `bwr-toy-2.2.0+data.8493e4f321f0`.  Extrapolated reported designs: Tables 14 and 16, the same at 8 and at 24 cycles (CALC-run_matrix v4, Section 7.5, part 4).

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

Source: CALC-run_matrix v4, Section 7.5 ("S§9.2 verdict per combination and core"); findings F-0155 and F-0156 (part 2) and F-0157 and F-0158 (part 3).

### 7.2 Part 1: Decoder Rules

On both cores, the developers applied the decoder checker again to each of the 120 reported designs at the run's 8 cycles.  All 240 designs are valid, and every re-applied record equals the stored one.  Each design was first rebuilt from its stored genome, and its 8-cycle evaluation gave the run file's F_ref and cycle length exactly (the consistency check; largest difference 0.0).  All 240 designs are also valid over 24 cycles.  Part 1 is the only criterion that would show a defect in the tool, and it passes on all 10 seeds of every combination.

Source: CALC-run_matrix v4, Sections 7.1, 7.5 (part 1 tables) and 7.6, item 2.

### 7.3 Part 2: Settling

**Table 20.** Settling test on the 560-bundle core (10 seeds per combination; 8 against 24 cycles).  Parameter set: Table 2.  Identifier `bwr-toy-2.2.0+data.dcbc85aa4eff`.  Extrapolated reported designs: Table 14, the same at 8 and at 24 cycles (CALC-run_matrix v4, Section 7.5, part 4).

| Combination | Settled | Largest \|ΔF\| | Largest \|ΔEFPD\| | Largest residual at 8 cycles (GWd/t) | Largest residual at 24 cycles (GWd/t) | Part 2 |
|---|---|---|---|---|---|---|
| `ref` | 1 of 10 | 5.3883 | 1.59 | 2.8096 | 3.6518 | FAIL |
| `cp` | 0 of 10 | 1.4230 | 4.29 | 2.9330 | 0.0000 | FAIL |
| `af` | 0 of 10 | 13.7843 | 11.19 | 3.6487 | 3.8641 | FAIL |
| `ss` | 2 of 10 | 52.2443 | 23.24 | 5.9482 | 5.9341 | FAIL |
| `cp+spe` | 0 of 10 | 1.6437 | 18.53 | 1.0308 | 0.0003 | FAIL |
| `cp+af` | 0 of 10 | 2.3807 | 3.02 | 2.7140 | 0.0000 | FAIL |
| `cp+ss` | 0 of 10 | 6.9232 | 13.60 | 2.3367 | 0.0005 | FAIL |
| `af+ss` | 0 of 10 | 13.5585 | 3.82 | 5.4600 | 3.8081 | FAIL |
| `cp+af+ss` | 0 of 10 | 8.2186 | 17.24 | 3.5404 | 0.0001 | FAIL |
| `cp+af+spe` | 1 of 10 | 1.2499 | 14.08 | 1.3357 | 0.0002 | FAIL |
| `cp+ss+spe` | 0 of 10 | 3.5653 | 11.80 | 1.3914 | 0.0001 | FAIL |
| `cp+af+ss+spe` | 0 of 10 | 1.8982 | 6.47 | 1.2577 | 0.0001 | FAIL |

Source: CALC-run_matrix v4, Section 7.5, core 560, part 2.  ΔF = F_ref(24) − F_ref(8); ΔEFPD = EFPD(24) − EFPD(8).  The per-seed figures of every unsettled design are in the same section.

**Table 21.** Settling test on the 764-bundle core (10 seeds per combination; 8 against 24 cycles).  Parameter set: Table 2.  Identifier `bwr-toy-2.2.0+data.8493e4f321f0`.  Extrapolated reported designs: Table 16, the same at 8 and at 24 cycles (CALC-run_matrix v4, Section 7.5, part 4).

| Combination | Settled | Largest \|ΔF\| | Largest \|ΔEFPD\| | Largest residual at 8 cycles (GWd/t) | Largest residual at 24 cycles (GWd/t) | Part 2 |
|---|---|---|---|---|---|---|
| `ref` | 0 of 10 | 66.5268 | 30.41 | 8.1819 | 11.2711 | FAIL |
| `cp` | 0 of 10 | 29.0338 | 9.77 | 7.4130 | 0.0007 | FAIL |
| `af` | 0 of 10 | 15.2626 | 1.20 | 2.0020 | 0.1253 | FAIL |
| `ss` | 0 of 10 | 40.7450 | 10.47 | 6.5396 | 6.4975 | FAIL |
| `cp+spe` | 0 of 10 | 1.8352 | 15.63 | 2.4567 | 0.0081 | FAIL |
| `cp+af` | 0 of 10 | 86.4865 | 10.12 | 5.3068 | 0.0007 | FAIL |
| `cp+ss` | 0 of 10 | 37.7268 | 10.97 | 4.2441 | 0.0001 | FAIL |
| `af+ss` | 0 of 10 | 61.7643 | 22.25 | 6.2682 | 5.5368 | FAIL |
| `cp+af+ss` | 0 of 10 | 16.2554 | 13.68 | 5.5427 | 0.0482 | FAIL |
| `cp+af+spe` | 0 of 10 | 1.8929 | 17.92 | 1.5315 | 0.0004 | FAIL |
| `cp+ss+spe` | 0 of 10 | 4.0861 | 23.29 | 2.7838 | 0.0014 | FAIL |
| `cp+af+ss+spe` | 0 of 10 | 17.9554 | 12.35 | 2.4033 | 0.0220 | FAIL |

Source: CALC-run_matrix v4, Section 7.5, core 764, part 2.

Settling is the broad failure.  Of the 240 designs, 4 settle on the 560 core and none on the 764 core.  Most failures are in F_ref: 235 of the 236 unsettled designs fail \|ΔF\| < 0.01, and 130 fail \|ΔEFPD\| < 2.  The developers see three reasons in the figures.

1. **The 8 equilibrium cycles of the defaults come from the 240-bundle core.**  The default of `ga.n_cycles` = 8 is the value of the existing modules (spec Table 3), and Pete chose to keep 8 cycles on the 240-bundle core after the CPGA report's settling test (CPGA report, Section 3.1).  On the larger cores, 8 cycles do not reach equilibrium: the residual at cycle 8 is 0.08 to 8.2 GWd/t, against 0.01 to 0.56 on the 240-bundle core, and over 24 cycles F_ref moves by up to 86 and the cycle length by up to 30 EFPD.
2. **The CP designs settle by cycle 24.**  The residual at 24 cycles of every CP-genome design is at most 0.05 GWd/t, so the CP designs reach a settled cycle between cycle 8 and cycle 24.  Several reference-genome designs (`ref`, `af`, `ss`, `af+ss`) still have residuals of 1 to 11 GWd/t at 24 cycles.
3. **The same test on the 240-bundle core reproduces the CPGA report.**  Applied to the 240 core's `ref` and `cp` folders, the procedure settles 10 of 10 `ref` designs (largest \|ΔF\| 0.0079, residual at 8 cycles 0.014 to 0.109 GWd/t) and 9 of 10 `cp` designs (largest \|ΔF\| 0.0298, largest \|ΔEFPD\| 1.33).  The CPGA report found every reference GA design settled (residual 0.01 to 0.11) and 3 of 5 CPGA designs settled.  Therefore, the failures on the larger cores are not an artifact of the procedure.

Source: CALC-run_matrix v4, Sections 7.6 (item 1) and 8 (item 3); CPGA report, Section 3.1.

The settling test is a measurement here, as it was in the CPGA report: the scored cycle of a design on the larger cores is cycle 8 of a sequence that has not yet settled, and its F_ref can differ from that of its settled cycle by more than the differences between combinations.

### 7.4 Part 3: Improvement on the Reference Pattern

**Table 22.** Best F_ref at generation 75 against the reference pattern (bar), 560- and 764-bundle cores.  Parameter set: Table 2.  Identifiers: 560 `bwr-toy-2.2.0+data.dcbc85aa4eff`; 764 `bwr-toy-2.2.0+data.8493e4f321f0`.  Extrapolated reported designs: Tables 14 and 16, the same at 8 and at 24 cycles (CALC-run_matrix v4, Section 7.5, part 4).

| Combination | 560: mean best F_ref | SD | Mean margin | Lowest seed's margin | Seeds above | Part 3 | 764: mean best F_ref | SD | Mean margin | Lowest seed's margin | Seeds above | Part 3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `ref` | 779.6298 | 4.7617 | −2.2717 | −6.6088 | 3 | FAIL | 757.7851 | 5.6730 | +13.8485 | +6.3058 | 10 | pass |
| `cp` | 764.8763 | 4.4820 | −17.0252 | −24.6544 | 0 | FAIL | 753.4537 | 5.8242 | +9.5171 | +1.5782 | 10 | pass |
| `af` | 780.2328 | 7.5281 | −1.6687 | −14.6617 | 5 | FAIL | 760.6760 | 9.0072 | +16.7394 | −1.5538 | 9 | FAIL |
| `ss` | 784.8019 | 7.5062 | +2.9004 | −16.3065 | 8 | FAIL | 762.1498 | 10.7647 | +18.2133 | +5.2318 | 10 | pass |
| `cp+spe` | 779.7980 | 3.1427 | −2.1035 | −8.7939 | 2 | FAIL | 756.2750 | 5.8011 | +12.3385 | +4.4423 | 10 | pass |
| `cp+af` | 765.2555 | 5.9028 | −16.6459 | −26.5999 | 0 | FAIL | 752.2145 | 14.8947 | +8.2779 | −6.8723 | 5 | FAIL |
| `cp+ss` | 774.7215 | 10.6051 | −7.1800 | −19.6707 | 2 | FAIL | 763.6977 | 11.6179 | +19.7611 | +2.4214 | 10 | pass |
| `af+ss` | 780.4249 | 5.3234 | −1.4766 | −7.4664 | 3 | FAIL | 768.1551 | 14.4959 | +24.2185 | +4.7061 | 10 | pass |
| `cp+af+ss` | 773.3224 | 5.7045 | −8.5791 | −17.1609 | 1 | FAIL | 766.3303 | 7.6874 | +22.3937 | +7.1632 | 10 | pass |
| `cp+af+spe` | 780.8093 | 3.0697 | −1.0922 | −7.9541 | 4 | FAIL | 756.2201 | 3.8906 | +12.2835 | +7.1732 | 10 | pass |
| `cp+ss+spe` | 783.1524 | 1.7360 | +1.2509 | −1.3142 | 7 | FAIL | 757.9752 | 4.6492 | +14.0386 | +4.3757 | 10 | pass |
| `cp+af+ss+spe` | 782.6790 | 3.1823 | +0.7775 | −3.4560 | 6 | FAIL | 762.9904 | 4.4540 | +19.0539 | +13.2273 | 10 | pass |

Source: CALC-run_matrix v4, Section 7.5, part 3 tables.  Bar: 781.9015 on the 560 core and 743.9366 on the 764 core.  Best F_ref is the history's best F_ref at generation 75 (the quantity of Table 4); with `ss` it is the fitness elite's, so it can differ from the reported design's F_ref in Tables 13 and 15.  Margin = best F_ref − bar.

The bar is high on the 560-bundle core.  The reference pattern scores an F_ref of 781.9015 with a cycle length of 1081.68 EFPD, extrapolated 396.90 EFPD (4.06 steps) past the window.  On the 764-bundle core, the reference pattern scores 743.9366 with 1146.28 EFPD, extrapolated 461.49 EFPD (4.72 steps) past the window.  Both are evaluated as one cycle with the data file's exposures, not as an equilibrium cycle, and both F_ref values include the `eoc` reward of the extrapolated cycle length (CALC-run_matrix v4, Section 4, assumption 6).

The extrapolation explains only part of the gap on the 560 core.  The window-end line replaces the reference pattern's cycle length by the end of the window (684.78 EFPD) and evaluates its F_ref again; it explains a failure but never turns it into a pass.  At the window end, the bar would be 781.2613 on the 560 core and 743.1922 on the 764 core.  Table 23 shows that, even at the window end, the lowest seed of every combination stays below the 560 bar, and only `ss`, `cp+ss+spe` and `cp+af+ss+spe` have a mean above it.

**Table 23.** The window-end line for the combinations that fail part 3 (difference of the mean and of the lowest seed's best F_ref from the reference pattern's F_ref at the window end).  Parameter set: Table 2.  Identifiers: 560 `bwr-toy-2.2.0+data.dcbc85aa4eff`; 764 `bwr-toy-2.2.0+data.8493e4f321f0`.  Extrapolated reported designs: the third column.

| Core | Combination | Reported designs extrapolated | Mean against window-end F_ref | Lowest seed against it |
|---|---|---|---|---|
| 560 | `ref` | 0 of 10 | below (−1.6315) | below (−5.9686) |
| 560 | `cp` | 1 of 10 | below (−16.3850) | below (−24.0142) |
| 560 | `af` | 0 of 10 | below (−1.0285) | below (−14.0215) |
| 560 | `ss` | 0 of 10 | above (+3.5406) | below (−15.6663) |
| 560 | `cp+spe` | 10 of 10 | below (−1.4633) | below (−8.1538) |
| 560 | `cp+af` | 2 of 10 | below (−16.0058) | below (−25.9597) |
| 560 | `cp+ss` | 0 of 10 | below (−6.5398) | below (−19.0305) |
| 560 | `af+ss` | 0 of 10 | below (−0.8364) | below (−6.8262) |
| 560 | `cp+af+ss` | 0 of 10 | below (−7.9389) | below (−16.5208) |
| 560 | `cp+af+spe` | 10 of 10 | below (−0.4520) | below (−7.3139) |
| 560 | `cp+ss+spe` | 10 of 10 | above (+1.8911) | below (−0.6740) |
| 560 | `cp+af+ss+spe` | 10 of 10 | above (+1.4177) | below (−2.8158) |
| 764 | `af` | 0 of 10 | above (+17.4838) | below (−0.8095) |
| 764 | `cp+af` | 0 of 10 | above (+9.0223) | below (−6.1280) |

Source: CALC-run_matrix v4, Section 7.5, part 4 tables (window-end F_ref 781.2613 on the 560 core and 743.1922 on the 764 core; f_eoc 1.1045 in place of 1.7447 and 1.8488).

On the 764-bundle core, 10 of the 12 combinations place all 10 seeds above the bar; `af` fails by one seed (−1.5538) and `cp+af` by five.  The QA Reviewer recomputed parts 3, 4 and 5 for all 24 combination-core cells and part 2 for two cells, and matched all 511 printed cells of the notebook (REV-M4.5, item 3).

## 8. Improvement on Generation 0

Generation 0 is the first generation of a run, made of random designs before any selection, crossover or mutation.  The generation-0 improvement of one seed is the best F_ref at generation 75 minus the best F_ref at generation 0, from the run's history.  Spec Section 9.2 asks the developers to report it per combination and core; it is a report, not a pass criterion.

**Table 24.** Improvement on generation 0 per combination and core (mean over 10 seeds of the best F_ref).  Parameter set: Table 2.  Identifiers: those of Tables 10, 13 and 15, one per core.  Extrapolated reported designs: Tables 11, 14 and 16.

| Combination | 240: gen 0 | 240: gen 75 | 240: mean improvement (SD) | 560: gen 0 | 560: gen 75 | 560: mean improvement (SD) | 764: gen 0 | 764: gen 75 | 764: mean improvement (SD) |
|---|---|---|---|---|---|---|---|---|---|
| `ref` | 796.9654 | 799.2361 | +2.2708 (0.9824) | 744.7253 | 779.6298 | +34.9045 (15.7499) | 715.9519 | 757.7851 | +41.8332 (9.7563) |
| `cp` | 797.8540 | 799.2906 | +1.4366 (1.0229) | 750.7836 | 764.8763 | +14.0927 (7.1517) | 737.4092 | 753.4537 | +16.0445 (7.8504) |
| `af` | 796.9654 | 799.0768 | +2.1114 (1.0953) | 744.6034 | 780.2328 | +35.6294 (13.1957) | 715.9519 | 760.6760 | +44.7241 (10.3777) |
| `ss` | 796.9654 | 799.7964 | +2.8310 (1.0274) | 744.7253 | 784.8019 | +40.0766 (14.2294) | 715.9519 | 762.1498 | +46.1979 (14.0586) |
| `cp+spe` | 797.0569 | 799.8378 | +2.7808 (2.0057) | 764.6466 | 779.7980 | +15.1514 (6.9541) | 730.7185 | 756.2750 | +25.5565 (13.3896) |
| `cp+af` | 797.8397 | 799.2256 | +1.3859 (0.9980) | 750.6207 | 765.2555 | +14.6348 (8.1003) | 737.1936 | 752.2145 | +15.0209 (14.3925) |
| `cp+ss` | 797.8540 | 799.7454 | +1.8914 (1.0874) | 750.7836 | 774.7215 | +23.9380 (9.7785) | 737.4092 | 763.6977 | +26.2885 (12.7818) |
| `af+ss` | 796.9654 | 799.7145 | +2.7492 (0.9685) | 744.6034 | 780.4249 | +35.8215 (13.8496) | 715.9519 | 768.1551 | +52.2031 (18.9286) |
| `cp+af+ss` | 797.8397 | 799.9787 | +2.1390 (1.0592) | 750.6207 | 773.3224 | +22.7017 (9.8773) | 737.1936 | 766.3303 | +29.1367 (9.8751) |
| `cp+af+spe` | 797.0569 | 800.3984 | +3.3415 (2.3328) | 764.3129 | 780.8093 | +16.4964 (6.9509) | 730.0268 | 756.2201 | +26.1932 (11.0344) |
| `cp+ss+spe` | 797.0569 | 800.1998 | +3.1429 (1.5574) | 764.6466 | 783.1524 | +18.5058 (7.9667) | 730.7185 | 757.9752 | +27.2567 (10.8454) |
| `cp+af+ss+spe` | 797.0569 | 800.8358 | +3.7789 (2.0182) | 764.3129 | 782.6790 | +18.3661 (7.1894) | 730.0268 | 762.9904 | +32.9636 (10.3968) |

Source: 240: CALC-run_matrix v4, Section 7.7, cell (a) (`part5_240.py`, block 240).  560 and 764: CALC-run_matrix v4, Section 7.5, part 5 tables.  On all three cores, the generation 0 and 75 means equal the compare tables' "Mean best F_ref by generation" (CALC-run_matrix v4, Section 7.6, item 5, and Section 7.7, sanity check 1), which Table 12 gives for the 240 core at three decimals.  With `ss`, the best F_ref is the fitness elite's, as in Table 4.

**Table 25.** Improvement on generation 0 of the five demonstrations (240-bundle core, mean over 10 seeds of the best F_ref).  Parameter set: Table 2 with the change of Table 17.  Identifier `bwr-toy-2.2.0+data.ad4809074f80`.  Extrapolated reported designs: Table 18.

| Configuration | Mean best F_ref, gen 0 | Mean best F_ref, gen 75 | Mean improvement (SD) | Seeds with a negative improvement |
|---|---|---|---|---|
| `cp+ss+spe_pbpr-worst` | 795.7719 | 801.1124 | +5.3405 (3.5180) | none |
| `cp+ss+spe_fresh-first` | 796.7751 | 799.5173 | +2.7422 (1.0711) | none |
| `cp+ss+spe_top-k-elite-3` | 797.0569 | 800.6896 | +3.6326 (1.8930) | none |
| `ref_heuristics-off` | 799.9702 | 801.1051 | +1.1349 (0.3080) | none |
| `cp_heuristics-off` | 799.7675 | 800.9161 | +1.1486 (0.5334) | none |

Source: CALC-run_matrix v4, Section 7.7, cell (a) (`part5_240.py`, block 240-demo).  The generation 0 and 75 means equal the "Mean best F_ref by generation" of `results/gatool/240-demo/comparison/comparison.txt` at its three decimals (Section 7.7, sanity check 1).

On the 560- and 764-bundle cores, every combination improves on its generation 0, with mean improvements of +14 to +52.  One of the 240 seeds on these two cores is negative: 764 `cp+af` seed 0 (CALC-run_matrix v4, Section 8, item 6).  The CP genome starts higher than the reference genome, because its cycle 1 is the reference pattern, and improves less: on the 560 core, `cp` starts at 750.7836 and gains +14.0927, against 744.7253 and +34.9045 for `ref`.  The SPE combinations start higher still on the 560 core (764.3129 to 764.6466), because their generation 0 loads the frozen design A.  The reference genome with `ss` improves the most on both cores (`ss` +40.0766 on the 560 core; `af+ss` +52.2031 on the 764 core).  The combinations that share a genome and seeds start from the same generation 0 (for example, `ref` and `ss`, and `af` and `af+ss` on the 560 core), so their improvements differ only through the search.

On the 240-bundle core, every one of the 170 seeds of the 12 combinations and the five demonstrations improves on its generation 0; no seed is negative (CALC-run_matrix v4, Section 7.7, cell (a)).  The mean improvement is +1.39 to +3.78 for the combinations and +1.13 to +5.34 for the demonstrations.  These gains are much smaller than on the larger cores, because the 240 core's random generation 0 already scores 795.7719 to 799.9702 (CALC-run_matrix v4, Section 7.7).  The SPE combinations have the widest scatter of improvement between seeds (standard deviations of 1.5574 to 2.3328, against 0.9685 to 1.0953 without SPE).  With the heuristics off, generation 0 already scores 799.9702 (`ref`) and 799.7675 (`cp`), above the generation-75 means of the default `ref` and `cp` (799.2361 and 799.2906).  Therefore, these two demonstrations improve the least of any 240-core configuration (+1.1349 and +1.1486), which suggests that the heuristics constrain generation 0 as well as the search.

## 9. Extrapolated Cycle Lengths: Accuracy and What They Mean

### 9.1 How the Toy Model Extrapolates

The depletion window is the exposure range over which the toy model follows a cycle: 7 steps of 97.83 EFPD, ending at 684.78 EFPD on all three cores.  When the core is still supercritical at the last depletion state (the hot all-rods-out k-eff is at or above the critical target), toybwr 2.2.0 estimates the cycle length by linear extrapolation past the end of the window, with no upper limit.  An extrapolated cycle length is an estimate from the assumption that reactivity falls linearly with exposure, not a depletion result.  The tool uses it unchanged in every figure of merit and flags it on each design (`efpd_extrapolated`, from toybwr's `L_extrapolated`), as Pete decided (decisions #12 and #14; spec Sections 8.2, item 1, 8.5.1 and 12, item 12).

### 9.2 Measured Accuracy

The toybwr team measured the extrapolated cycle lengths against lengths resolved by depleting further.  On each core, the designs they measured are the shipped reference and regression loadings plus 300 loadings from random keys; no design found by a GA is among them.  Table 26 gives their figures.

**Table 26.** Measured accuracy of toybwr 2.2.0's extrapolated cycle length (median overestimate, EFPD, pooled over the three cores, by distance past the window).  The measured designs are the toybwr team's shipped and random loadings, not runs of the tool, so Table 2 does not apply; spec Section 8.5.1 names the two problems (rows) but no identifier, and the figures are over extrapolated designs only, so the table gives no extrapolated count.

| Problem | Up to 1 step | 1 to 2 steps | 2 to 3 steps | 3 to 4 steps | 4 to 6 steps | Beyond 6 steps | Rank correlation, 240 | Rank correlation, 560 | Rank correlation, 764 |
|---|---|---|---|---|---|---|---|---|---|
| Default problem | 14 | 92 | 187 | 300 | 370 | – | – | 0.970 | 0.962 |
| Selection of A and B (`["A", "B"]`, 7-step window) | 7 | 52 | 127 | 189 | 291 | 406 | 0.969 | 0.692 | 0.526 |

Source: spec Section 8.5.1 (toybwr's final figures of 2026-12-09).  The rank correlation is Spearman's, between the extrapolated and the resolved cycle lengths over the extrapolated designs.  The spec gives no 240 value for the default problem.

The estimate is too long, and more so the further it reaches.  On the default problem, the ranking of designs by cycle length holds well on the larger cores (0.970 and 0.962).  On the A and B set, the ranking is much weaker on the larger cores (0.692 and 0.526).  The toybwr team's view is that designs a GA finds on the 560 and 764 cores, far past the window, probably behave like the A and B set, because their gadolinia is still burning at the last depletion state.  There, the amount past the window is better read as a measure of how reactive a design still is than as a predicted cycle length (spec Section 8.5.1).

### 9.3 What It Means for These Results

The fitness rewards the cycle length through `eoc` (cycle length / target) with no upper limit.  An extrapolated cycle length therefore raises a design's score, and an overestimate raises it more than the design deserves.  The developers draw four consequences from the figures above.

1. **The SPE combinations depend most on the extrapolation.**  All 10 reported designs of every SPE combination are extrapolated on the 560 and 764 cores, and 7 to 10 of 10 on the 240 core (Tables 11, 14 and 16).  Without SPE, at most 2 of 10 are (`cp+af` on the 560 core).  Their mean cycle lengths (741.073 to 829.523 EFPD on the 240 core, 1147.563 to 1341.558 EFPD on the larger cores) lie well past the 684.78 EFPD window end.  Their F_ref, and their rank against the combinations without SPE, are therefore less certain than the table values suggest, by an amount the measured accuracy does not settle for GA designs.
2. **The demonstrations are affected too.**  `ref` with the heuristics off has 10 of 10 reported designs extrapolated, `cp+ss+spe` with the worst-state PBPR 10 of 10, and `cp` with the heuristics off 6 of 10 (Table 18).  Their higher F_ref rests partly on extrapolated cycle lengths.
3. **The reference patterns of the larger cores are in the 4 to 6 step bin.**  The 560 and 764 reference patterns are extrapolated 4.06 and 4.72 steps past the window, where the median overestimate on the default problem is 370 EFPD.  Their F_ref, the bar of part 3, includes this reward.  The window-end line (Table 23) bounds the effect: at the window end the bar is 781.2613 in place of 781.9015 on the 560 core, and 743.1922 in place of 743.9366 on the 764 core, which explains only part of the 560 gap.
4. **Extrapolation is stable between 8 and 24 cycles.**  The extrapolation flag of each reported design on the larger cores is the same at 8 and at 24 cycles (CALC-run_matrix v4, Section 7.5, part 4).

The tool changes nothing here: it flags and counts every extrapolated cycle length, and this report states the figures.  A limit on the `eoc` reward would be a new decision (spec Section 8.5.1).

## 10. Limitations

1. **One frozen toy model.**  Every new result is on toybwr 2.2.0 and the frozen identifiers.  The 2.0.0 results of Section 3 count under the frozen 240 identifier only for the five presets that passed the statistical match (Section 4); the other tables are not mixed across identifiers.
2. **The presets' gene and the default gene differ.**  The matrix's `cp` and `cp+spe` use the loading gene, and the verified `cpga` and `specpga` presets use revision 2's gene.  Table 9a (`specpga`, old gene) and Table 10 (`cp+spe`, loading gene) give both on the frozen 240 identifier with seeds 0 to 9, but no notebook or committed table compares the two genes by a Welch t.
3. **Unsettled cycles on the larger cores.**  With the default 8 equilibrium cycles, the scored cycle of almost every design on the 560 and 764 cores has not settled (Section 7.3), and F_ref can move by more than the differences between combinations.
4. **Extrapolated cycle lengths.**  The SPE combinations and several demonstrations rest on cycle lengths estimated past the window, whose accuracy for GA designs is not measured (Section 9).
5. **The thermal limit.**  The default fitness averages the PBPR penalty over the states.  On the 560 and 764 cores, every reported design exceeds the PBPR limit, and on the 240 core most SPE designs do.  Only the worst-state demonstration (Section 6) tested a stricter rule, on one combination and one core.  Under that rule it leads the reference GA in F_ref by more than the seed scatter (t = +6.94, Table 18b), but no other SPE combination was run under it.
6. **Ten seeds.**  Ten seeds resolve differences of about 0.3 in mean F_ref on the 240 core.  On the larger cores the standard deviation of F_ref is 3 to 15, so only large differences are resolved.
7. **Two fresh types.**  The matrix uses the default problem with fresh types A and B; no run uses a fuel selection from the toybwr 2.2.0 library.
8. **Run times** were measured with 4 seeds running at once on a 4-core machine (Section 3.2).
9. **Open placeholders.**  None.  Version 2 fills the places that version 1 left open (F-0184 and F-0185), and version 3 adds the Welch t of the worst-state demonstration against `ref` that F-0204 asked for (Table 18b; Section 6, item 1).  No request is open.

## 11. Files

| Path | Content |
|---|---|
| `gatool/` | The tool (M4.5 commit 73bf5bc) |
| `benchmarks/gatool_matrix.py` | The M4.5 driver: the 41 configurations of the four blocks, run in chunks and waves |
| `results/gatool/240/`, `results/gatool/560/`, `results/gatool/764/` | 12 combinations x 10 seeds per core: `run_seed<k>.json` and `.txt`, `summary.json` and `.txt` per configuration |
| `results/gatool/240-demo/` | The five parameter-set demonstrations, 10 seeds each |
| `results/gatool/<block>/comparison/` | `comparison.txt` and `fitness_vs_generation.png` for each block (results commit 981212c) |
| `tests/gatool/test_preset_match.py` | Test 16: the statistical match of the five presets |
| `build/calcs/run_matrix.md` | CALC-run_matrix v5: completeness, extrapolation counts, run times and S§9.2 parts 1 to 5; in version 3 (Section 7.7), part 5 on the 240 and 240-demo blocks and the Welch t of each demonstration against its default; in version 4, the Welch t of the worst-state demonstration against `ref` (Section 7.7, cell (c)) and the measured times from `time_s` (Section 7.3); in version 5, the measured times over spec Table 20's estimates (Section 7.3, cell `ratio_s.py`) |
| `build/calcs/preset_match.md` | CALC-PRESET-MATCH: the S§9.1 preset match per preset (Cell R1), per seed (Cell R2) and test 16 (Cell R3) |
| `build/calcs/toybwr_identity.md` | CALC-TOYBWR-IDENTITY: the toybwr freeze checks (BN-M4.4, steps 1 to 3) |
| `docs/gatool/spec.md` | The specification, revision 3 |
| `docs/glossary.md` | The glossary (Appendix A) |

Every run file and compare table records its toy model identifier, and `gatool compare` refuses to mix identifiers.

## 12. References

1. Mueterthies et al., "Design of BWR Equilibrium Cycles Using GAs with PARCS and Neural Network Surrogates," Nuclear Technology (2026).
2. `docs/gatool/spec.md`, revision 3 (confirmed by Pete on 2026-12-09, decision #15), built from the revision 3 delta, version 10; build note BN-M6-spec-rev3, version 2, records where each delta item lands, and Pete confirms its placements at the M6 walk-through.
3. CPGA report, `docs/cpga/report.md`.
4. SPECPGA report, `docs/specpga/report.md`.
5. Build note M4.4, the numerics and toybwr freeze record, with its addendum (BN-M4.4).
6. Calculation notebook `run_matrix`, version 5 (CALC-run_matrix).  A citation of version 4 refers to a section that version 5 does not change.
7. QA review of the M4.5 run matrix (REV-M4.5).
8. Calculation notebook `preset_match`, the S§9.1 preset match at the M4.4 freeze (CALC-PRESET-MATCH).
9. Calculation notebook `toybwr_identity`, toybwr identity at the M4.4 freeze (CALC-TOYBWR-IDENTITY).

## Appendix A. Glossary

The glossary of `gatool` is `docs/glossary.md`.  It ships as an appendix to this report, the user guide and the programmer's manual, and the terms this report uses are defined there, among them F_ref, extrapolated cycle length, depletion window, settling test, settling residual, generation 0, generation-0 improvement, statistical match, frozen identifier, freeze record, M4.5 commit, stored results, verified, Welch t, chunk and wave.  The glossary also holds every term that version 2 of this report proposed in its Appendix B, among them the bar, the margin, the window-end line, seed scatter, standard error (SE) and generation offset.  Therefore, this report no longer has an Appendix B.
