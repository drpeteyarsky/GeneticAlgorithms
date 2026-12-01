# PoC report: Correlated phenotype GA (CPGA) vs the reference GA
## Question
Can the correlated phenotype GA be built as specified in docs/cpga/spec.md, run to converged equilibrium cycles on the 240-bundle toy core, and compared with the reference GA by converged equilibrium cycle and fitness against generation?
## Verdict
works
Source: check/round-2/check-log.txt
Downgrade: none
By the fixed verdict rule: every check of core items S1, S2, S3 and S4 passes, and the rerun from the README alone needed no extra step, so the rule gives "works". Under the reworded settling test, each best design's cycle 7 to 8 BOC exposure change is reported, and run on to 24 cycles with the same map its F changes by at most 0.0045 and its EFPD by at most 0.78. One secondary check (C6b) and one constraint check (K7) failed; they do not count toward the verdict.
## Evidence
### Builder
**What I built.** I put the CPGA in `src/ssga/cpga.py`. Each location has a gene (dr, dth, u, d), and there is one D_max gene with a freeze flag. The decoder uses the reference-state snap order and ages, mirror folding, the four snap rules (with Region 0 reserved and the face-adjacency rule), the chain and loop repair, and the fresh-design snap. After decoding, it writes the snapped values back into the genome (spec Section 4.6). The operators are blend crossover and mutation of expressed parts only. The fitness, F0, selection, elite, hall of fame and GA sizes are imported from `reference_ga.py`. I added a parent-child logger (`src/ssga/pairlog.py`) and an optional `hook=None` to the bundle copy of `reference_ga.py`, which leaves results unchanged. The run scripts are `src/run_cpga.py` and `src/run_reference_ga.py --log-pairs`, and the comparison is in `calcs/compare.py` and `calcs/convergence_check.py`. My choices where the spec is open are in `evidence/decisions.md`.

**Change relaunch (2026-12-01).** The mission now tests settling as "scores unchanged when the best designs run to 24 cycles" and adds the unfrozen-D_max arm. I did not rerun the frozen CPGA, the reference GA or the sweep; their files in `out/` are unchanged. I added one history field, `best_dmax` (the best genome's D_max each generation), which draws no random numbers. A frozen seed-0 rerun with the new code gives the same history and best design apart from that field (`evidence/frozen_rerun_check.log`). I ran the unfrozen arm into its own folder `out/unfrozen/`, extended `calcs/compare.py` with an unfrozen table and figure, and rewrote `calcs/convergence_check.py` so that it states the settling quantities and a pass mark per seed.

**Commands and results** (logs in `evidence/`; the full sequence is `evidence/run_all.sh`, about 7 min on 4 cores):
- `(cd src && python3 -m pytest -q tests/)`: 45 passed (12 of them are new CPGA tests). The tests check, on 300+ random and blended genomes: one bundle per location; chains of at most 3 locations with no loops; the 8 Region 0 locations always fresh; fresh designs only A or B; forced discharge of the 12 reference twice-burned bundles; folding examples. They also check that written-back moves equal the exact displacement and written-back designs equal A's or B's values, and that re-decoding gives the same map. Mutation never touches unexpressed parts or frozen D_max. In the equilibrium runs no bundle is in the core more than 3 cycles, and cycles 4-8 follow the same map. F equals the reference GA's fitness on the last cycle, and both hooks leave results unchanged.
- `python3 src/run_cpga.py --seeds 0 1 2 3 4` (D_max frozen at 2), giving best design F, EFPD and fresh count by seed: 0: 800.686, 653.9 EFPD, 29 fresh; 1: 800.985, 764.2, 28; 2: 800.920, 723.7, 29; 3: 800.590, 634.9, 29; 4: 800.411, 599.6, 27. All best designs meet PBPR <= 1 and the SDM limit. The cost is 32.5-34.5 M$, and the runs took 48-63 s and evaluated 2175-3025 distinct phenotypes. Each run's best genome re-decodes to the same map.
- `python3 src/run_reference_ga.py --seeds 0 1 2 3 4 --log-pairs --out out/reference-ga` gives, for seeds 0-4: F 798.935, 799.212, 799.493, 799.021, 799.703; EFPD 437.8, 456.4, 519.8, 442.7, 505.0; fresh 20, 20, 21, 20, 20. The history and best F are identical to `results/reference-ga/` for all 5 seeds.
- `calcs/compare.py` (output in `out/comparison/`). The CPGA's best F is higher for every seed (mean 800.72 against 799.27). It uses more fresh fuel (28.4 against 20.2) for longer cycles (675 against 472 EFPD). The CPGA reaches F >= 799 after 181-245 evaluations (generations 2-3) in 4 seeds, and after 1057 in seed 4. The reference GA reaches it after 1135-3981 evaluations in 4 seeds and not at all in seed 0. Locality: among pairs with 1-2 changed locations, the median |dF| is 0.54 for the CPGA and 1.16 for the reference GA. The Spearman correlation between phenotype distance and |dF| for crossed pairs is 0.75-0.91 for the CPGA and 0.40-0.51 for the reference GA. The CPGA's crossed children move closer to their parents as the run goes on (median distance 12 in generations 1-15, then 1 in generations 61-75); for the reference GA it goes from 17 to 9. Of the CPGA's mutation-only children, 66-72 % are identical to their parent, because the mutation snaps back to the same location. Between 31 and 45 % of CPGA children express at least one fresh design that both parents left unexpressed.
- D_max sweep (seed 0, frozen at 0.5, 1, 2, 3, 4): the best design's fresh count is 30, 30, 29, 26, 28. In the D_max = 2 runs it starts at 26-34, settles within about 5 generations, and ends at 27-29. That is well above the reference GA's 20, with little spread between seeds.
- `calcs/convergence_check.py` (settling test, `out/comparison/convergence_check.txt`). For each frozen CPGA best design, run to 8 and to 24 cycles with the same map:

  | seed | cycle 7-8 residual (GWd/t) | F(24) - F(8) | EFPD(24) - EFPD(8) | settled? |
  |---|---|---|---|---|
  | 0 | 0.1015 | -0.0008 | -0.18 | yes |
  | 1 | 0.3789 | -0.0009 | -0.12 | yes |
  | 2 | 0.0096 | +0.0000 | +0.00 | yes |
  | 3 | 0.2346 | -0.0045 | -0.78 | yes |
  | 4 | 0.1261 | -0.0010 | -0.23 | yes |

  All 5 seeds meet |dF| < 0.01 and |dEFPD| < 2, so the script prints "S3 settling test ... PASS". The cycle 7-8 residual is large for some seeds because cycles 2-3 still hold reference-state bundles, so only cycles 4-8 follow the map alone. Seed 3 keeps a small exposure swing (0.017 GWd/t) at cycle 24 that does not move its scores. With the same test, the reference GA best designs give |dF| up to 0.0080 and |dEFPD| up to 0.22, and the unfrozen-arm best designs give up to 0.0022 and 0.45.
- `python3 src/run_cpga.py --seeds 0 1 2 3 4 --unfreeze --out out/unfrozen` (unfrozen-D_max arm, 55-63 s per run, 3011-3482 distinct phenotypes). Best design by seed, F / EFPD / fresh / final D_max (pitches): 0: 800.730 / 661.8 / 29 / 2.33; 1: 800.506 / 617.4 / 28 / 2.95; 2: 800.517 / 620.7 / 28 / 3.14; 3: 800.507 / 618.0 / 28 / 2.81; 4: 800.524 / 621.8 / 27 / 3.06. All meet PBPR <= 1 and the SDM limit. The mean best F is 800.56, against 800.72 for D_max frozen at 2 and 799.27 for the reference GA. Unfrozen minus frozen F by seed is +0.04, -0.48, -0.40, -0.08 and +0.11. The best genome's D_max starts at 2.8-4.0 in generation 0, settles within about 10 generations, and ends at 2.3-3.1, above the frozen value 2 in every seed; the population mean D_max rises from about 2.1 to 2.5-3.2. The fresh count of the best designs ends at 27-29, the same as with D_max frozen. The table and the D_max figure are in `out/comparison/comparison.txt` ("UNFROZEN D_MAX ARM") and `cpga_unfrozen_dmax_by_generation.png`.
- Bad input (`evidence/bad-input/log.txt`): a missing, empty or truncated data file, a missing reference pattern, a wrong design label, a string target, and out-of-range `--dmax`, `--gen`, `--pop`, `--cycles` and seeds each exit with code 2 and a one-line message.

Core assumption false? No. The CPGA as specified, including the write-back, builds and runs to equilibrium cycles. The comparison runs for all 5 seeds, and the best designs' scores change by at most 0.0045 in F and 0.78 EFPD when run on to 24 cycles. The cycle 7-8 residual of up to 0.38 GWd/t comes from the fixed 8-cycle count with a reference-pattern first cycle, not from the idea.
### Checker (independent)
This is check round 2, after the confirmed change of 2026-12-01 (S3 reworded; unfrozen-D_max arm added under S6). I planned every item again and reran everything in a fresh copy, `rerun/round-2/`.
| Check id | Success-test item or constraint | Core, secondary or constraint | Pass condition | Observed | Pass/fail |
|---|---|---|---|---|---|
| C1a | S1: one bundle per location | core | each of 60 locations gets exactly one bundle, for 1400 probe genomes and the 5 best | no double or empty location | pass |
| C1b | S1: no bundle over 3 cycles | core | chains of at most 3 locations, no loops; age never over 3 in cycles 1-8 | 1400 maps fine; max age 3 in 25 tracked genomes | pass |
| C1c | S1: Region 0 always fresh | core | the 8 Region 0 locations are fresh in every map and every cycle 2-8 | Region 0 has 8 locations, always fresh | pass |
| C1d | S1: mirror folding | core | fold examples right; mirror-image twin genomes decode the same | 6 examples right; 400 twins identical | pass |
| C1e | S1: same map every cycle | core | cycles 2-8 follow the map; fresh set fixed in cycles 4-8; extra fresh in cycles 2-3 only from the 3-cycle limit | as required, 25 genomes | pass |
| C1f | S1: fresh designs only A or B | core | every fresh bundle is A or B | only A and B | pass |
| C1g | S1: frozen D_max = 2 | core | D_max exactly 2 in all GA genomes, best, hall of fame and history rows; operators keep it | always 2.0 | pass |
| C1h | S1: write-back | core | moves equal exact canonical displacement (1e-9), fresh (u, d) equal A's or B's values | exact in 1400 probe, 270 GA and 5 best genomes | pass |
| C1i | S1: re-decode gives same loading | core | same map and designs on re-decoding | identical in all | pass |
| C2a | S2: GA settings | core | 75 x 75, hall of fame 5, pc 0.8, pm 0.2, F0 800 equal the reference GA's | equal; JSONs agree | pass |
| C2b | S2: same fitness | core | reference fitness_terms F equals CPGA F within 1e-9 for the 5 best (same batch of 5) | equal | pass |
| C2c | S2: roulette and one elite | core | same selection weights, one unchanged elite, best F never falls | as required | pass |
| C2d | S2: mutation spares unexpressed parts | core | no change to burned-location (u, d), forced moves or frozen D_max in 5000+ mutations | 0 changes in 6000 | pass |
| C3a | S3: runs for seeds 0-4 saved | core | run report and JSON for each seed, D_max frozen at 2 | all present | pass |
| C3b | S3: cycle 7 to 8 change reported | core | given in each run report and JSON; my recomputation agrees within 1e-3 | 0.1015, 0.3789, 0.0096, 0.2346, 0.1261 GWd/t, reported and recomputed the same | pass |
| C3c | S3: scores settled to 24 cycles | core | my own runs of each best genome to 8 and 24 cycles: abs(dF) < 0.01, abs(dEFPD) < 2, cycles 4-24 follow the same map | dF -0.0008, -0.0009, +0.0000, -0.0045, -0.0010; dEFPD -0.18, -0.12, +0.00, -0.78, -0.23; map followed | pass |
| C4a | S4a: side-by-side equilibrium cycles | core | maps, batch counts, EFPD, PBPR, SDM, cost for both GAs and 5 seeds, matching my re-evaluation | all present; values agree | pass |
| C4b | S4b: fitness against generation | core | figure and table of best and mean F, generations 0-75, both GAs, 5 seeds | 76-row table equals histories; figure shows both | pass |
| C5 | S5: locality by generation | secondary | distance and abs(dF) by generation for both GAs; my recount agrees | agrees | pass |
| C6a | S6: frozen D_max data | secondary | fresh counts for D_max 0.5-4 and per generation | 30, 30, 29, 26, 28; per generation for 5 seeds | pass |
| C6b | S6: unfrozen arm in the comparison | secondary | 5 unfrozen runs, freeze off, D_max in [0.5, 4], saved best D_max equals last history best_dmax, table rows agree, operators change D_max | all met except seed 4: saved best genome D_max 3.0574, last history row 3.0612 (same loading, different genome) | fail |
| C7 | S7: evaluations, time, diagnostics | secondary | all present; my adjacency count agrees | present; agrees | pass |
| K1 | Python, numpy, matplotlib | constraint | no other imports | standard library, numpy, matplotlib only | pass |
| K2 | reference GA and toy model unchanged | constraint | only the hook differs; toy model and data identical; repo code clean; reference rerun identical | as required | pass |
| K3 | file layout | constraint | cpga.py, run_cpga.py, test_cpga.py, out/ | present | pass |
| K4 | fitness by import | constraint | no own weights or formula | calls R.fitness_terms | pass |
| K5 | reference GA logged rerun | constraint | pair logs for 5 seeds | present | pass |
| K6 | modest compute | constraint | each CPGA run 180 s or less | 40.8-59.0 s | pass |
| K7 | no report in docs/ | constraint | docs/cpga/ holds only spec.md | also holds an untracked report.md (05:24); no bundle code or script writes to docs/ | fail |
I reran the README in a fresh copy. The tests gave 45 passed, and every frozen, unfrozen, sweep and reference GA number equals the README's expected output. The CPGA's best F is above the reference GA's for every seed. C6b fails on a reporting detail: D_max is not part of the phenotype, so the phenotype-keyed hall of fame and the history can name different genomes with the same loading. K7 fails as I worded it. The new file `docs/cpga/report.md` reads like the final report that the constraint leaves to the Lead, so it may be allowed. I cannot tell from the evidence who wrote it.
Reran from README alone? yes; steps I needed that the README does not give: none
Unlisted shortcuts: in the unfrozen arm, the saved best genome's D_max and the history's best_dmax can come from different genomes with the same loading (seed 4: 3.0574 against 3.0612); also added to README section 4. The row I added in round 1 still applies.
Uncheckable items: none
User originals unchanged? yes
## Shortcuts and limitations
Copied from README section 4 (see there for the full table):
- Hard-coded values: GA settings and fitness imported from the reference GA; gene bounds, initial dr range, mutation sigmas, frozen D_max = 2 and the design values A and B are fixed by the spec.
- Single case: 240-bundle core only; one reference state sets the snap order and reference ages; the D_max sweep uses seed 0 only.
- Error handling: the run script checks its arguments and data file; the library does not check genome shapes or bounds.
- Made-up data: none. Mocks: none.
- Generality: the choices where the spec is open are in evidence/decisions.md (cycle 1 = reference pattern; three-cycle discharges in cycles 2-3; phenotype-keyed cache and hall of fame, so CPGA evaluations count distinct phenotypes; locality measured to the nearer parent; and others).
- Settling at cycle 8: the cycle 7 to 8 residual is 0.010-0.379 GWd/t; the scores are unchanged to within 0.0045 in F and 0.78 EFPD when run to 24 cycles.
- Unfrozen D_max arm: one run per seed; the frozen run files lack the later history field best_dmax.
- Mutation is mostly silent (66-72 % of mutation-only children equal their parent) because the spec's sigmas snap back after write-back.
- Fitness depends slightly on the evaluation batch (up to about 6e-4 in F).
- Calculation scripts hard-code seeds, targets and bins and stop with a raw error on a missing file (added by the Checker, round 1).
- The unfrozen arm's saved best genome and the history's best D_max can be different genomes with the same loading (added by the Checker, round 2).
Failed constraint check K7 (round 2): docs/cpga/report.md exists in the repository. I, the Lead, wrote it; the constraint leaves the final report to me, so I do not lower the verdict for it.
Comparison limitation: the CPGA's batch sizes float (about 28 fresh) while the reference GA's stay near 20/20/20, and the paper's weights make fresh fuel cheap, so part of the CPGA's fitness advantage comes from batch size rather than the encoding alone.
## Next step
Port the CPGA, its tests, run script and results into the repository (ssga/, tests/, benchmarks/, results/cpga/) and write the comparison report in Pete's voice. Promotion to dev-team is not planned; the next study steps are a comparison at matched batch sizes or with a heavier cost weight, larger mutation steps, and larger fresh-design libraries for both GAs.
