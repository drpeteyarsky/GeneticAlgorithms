# Toy BWR 2.0.0: what changed from today's model

Check-in summary (T-M4.5-10). Sources: CALC-014 v1 (today's model v0 against 2.0.0) and CALC-009 v1.1 (the hot-worth step alone). QA reran CALC-014 and reproduced it exactly.

## The one change

Hot blade worth goes from 0.16 to 0.22 Δk-inf, in all six data files. Nothing else that touches a number changes: the cold worth stays 0.16, the solve method is unchanged, and so are the costs, the inventory and the 9.0 MWt limit. The hardening work (1.0.0) gives exactly today's numbers. So the whole difference between v0 and 2.0.0 comes from the hot worth, and the two reports agree in 72 of 72 values.

## Reference loadings

| Core | Cycle length (EFPD) | PBPR |
|---|---|---|
| 240 | 700.7 → 728.1 (+27.4) | 1.260 → 1.262 |
| 560 | 880.4 (unchanged) | 1.316 → 1.430 |
| 764 | 880.4 (unchanged) | 1.536 → 1.737 |

On the 240 core the blades sit shallower, so cycle length goes up and shutdown margin rises a little. On the bigger cores, with the stronger blades, power peaks harder. All three reference loadings stay infeasible, as before.

## Over 300 random loadings per core

| Core | Largest cycle-length change (median) | Largest PBPR change (median) | Kendall tau (ranking agreement) |
|---|---|---|---|
| 240 | 24.5 EFPD (6.0) | 0.27 (0.07) | 0.94 |
| 560 | 139 EFPD (8.7) | 1.04 (0.15) | 0.84 |
| 764 | 144 EFPD (17.4) | 1.70 (0.25) | **0.73** |

- Cycle length rises or stays the same for every loading. Every feasibility change goes toward infeasible: on the 240 core the feasible share drops from 10.7% to 7.0%.
- BWR-cost and BWR-margin still rank loadings the same way.
- On the 764 core only 17 of the best 30 loadings stay in the best 30, so expect a different best loading there. The reference GA's seeded population on the 240 core keeps its order well (tau 0.98, same best genome).

## Things that got slightly worse

- **Flux check on slow-converging maps (your open card).** Eight deliberately hard rodded maps on the 764 core miss the 1e-4 flux check. The worst flux error is 2.2e-4 against the 1e-4 limit. k-eff is within 1e-7 on every map, and every solve converges. The 240 and 560 cores pass.
- **Batch effect (documented per your M3 decision).** The 240 core stays within every limit. On the 560 core, peak relative bundle power (`rpf_max`) now varies by 1.09e-4 with batch makeup, just over its 1e-4 limit (it was 6.1e-5 before). The 764 core is over on the same keys as before, mostly by less. No ranking of whole batches changes in any of the 30 test cases per core.
- **Solve work** is up by 0.4% to 7.8% in total, which is inside the timing budget.

## What a GA user does

Rerun once on 2.0.0. Every 2.0.0 result carries `bwr-toy-2.0.0+data.<hash>`, and the analysis script refuses to mix versions unless told to. The manual's Known limits section states both effects above, the flux miss and the batch effect, with their measured numbers.
