---
id: NOTE-TOYBWR-220
type: build-note
author_role: liaison
milestone: M4
version: 1
status: draft
owner: team
inputs: [messages from the toybwr thread "Add assembly loadings to toy BWR fuel types", 2026-12-09 01:54Z and 02:28Z]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, technical-writer]
---
# toybwr 2.2.0 interface, as the toybwr thread reports it (code not landed yet)

Branch: claude/project-thread-xhmbvl. The commit comes when the code lands. Their Architect's spec is final, with no renames.

## Loadings
- Keys `u235_kg_per_m` and `gd2o3_kg_per_m` sit on every `fuel_types` record (floats to 6 decimals; 0.0 Gd2O3 for types without Gd rods).
- Basis block: top-level `loading_basis` = {"active_height_m": 3.81, "n_fuel_rods": 92}. Uranium per assembly is the existing `cycle.assembly_mass_tHM` (0.18), not repeated. The model checks the stored loadings against this basis at load. The basis is read as `model.data["loading_basis"]`.
- A and B now state `gd2o3_wt_pct` 5.0 (8 rods) and 3.75 (5 rods).
- `ToyBWR.fuel_loadings(types=None)` -> {name: {"u235_kg_per_m", "gd2o3_kg_per_m"}} for all 42 types in the file, sorted by name, whatever `fresh_types` the problem was built with. A list gives a subset. An unknown name, or a bare string, raises ToyBWRInputError. A 2.1.0 file still loads, but `fuel_loadings` on it raises.
- Example values (U-235 / Gd2O3 kg/m): A 1.984252 / 0.245299; B 1.700787 / 0.11349; E45G4 2.125984 / 0.291294. Library ranges (proposal): U-235 1.70 to 2.32, Gd2O3 0 to 0.61.

## Extrapolation (Pete's decision #14)
- New evaluate keys: `L_extrapolated` (bool, shape (P,)) and `L_extrap_efpd` (EFPD past the last state, 0.0 if none; one step = 97.83 EFPD).
- `L_efpd` is uncapped. Rows below the old cap stay bit-identical. The default 240 A/B problem stays bit-identical.
- In toybwr's 2.1.0 locked baselines exactly three rows reach the cap: the 560 reference (row 0) and the 764 rows 0 and 1. Those move.
- `shortfall` does not change (every capped design is already past the 620 EFPD target); the new differentiation is in `L_efpd` itself.
- The slope rule past the old cap is still under review. Early accuracy: good for default A/B designs (rank correlation 0.96 to 0.99), coarse for designs packed with fresh gadolinia fuel (0.3 to 0.9, overestimating by 150 to 400 EFPD, because the gadolinia is still burning at the end of the window). Final numbers come with the commit.
- The data hash and model identifier change in 2.2.0.

## Update 2026-12-09 03:41Z (code pushed, not released)
- Code head 0aa00f4 on claude/project-thread-xhmbvl (b2be786 on top only regenerates manual listings). Tests, QA and docs still to run there: a build to code against, not a release.
- Keys as above: `fuel_loadings()`, `loading_basis`, `L_extrapolated`, `L_extrap_efpd`.
- Slope rule (final): 2.1.0 arithmetic up to the old cap, then the steeper of the last-step and LRM slopes, with no upper limit.
- Default 240 problem: bit-identical. 560 reference L_efpd 880.43 -> 1081.68; 764 reference 880.43 -> 1146.28.
- `shortfall`, feasibility and the cost and margin orderings unchanged.
- Measured accuracy: Spearman against resolved lengths 0.96 to 1.00 for the default problem; 0.53 to 0.69 for ["A","B"] random loadings on 560 and 764. Median overestimate +8 EFPD within 1 step past the window, +145 at 2 to 3 steps, +406 beyond 6.

## Update 2026-12-09 05:10Z
- 2.2.0 passed the toybwr team's checks; awaiting Pete's sign-off; not on main yet. Branch at 758a31e; code unchanged since 576c314 (release and tag commit), later commits are docs only.
- Final accuracy on the default problem: median overestimate +14, +92, +187, +300, +370 EFPD for 0-1, 1-2, 2-3, 3-4, 4-6 steps past the window; Spearman 0.970 (560), 0.962 (764).

## Update 2026-12-09 06:20Z
- Pete signed off 2.2.0. PR 20 merged: toybwr 2.2.0 is on main (merge c705670); release commit 576c314.

## Update 2026-12-09 08:18Z (answer to F-0105; source toybwr CALC-021 (c), cells 31, 33, 35)
- Coverage: on each core, each design set = shipped reference and regression loadings + 300 random-key loadings (321 on 240, 311 on 560 and 764). No GA-evolved designs. Three sets: default problem (no fresh_types); ["E45G4","E46G4"] (11-step window); ["A","B"] (7-step window). Compared against lengths resolved by depleting further. Spearman over extrapolated rows only.
- Default problem: Spearman 0.970 on 560 (67 rows), 0.962 on 764 (197 rows).
- ["A","B"]: 0.692 on 560 (306 rows), 0.526 on 764 (307 rows), 0.969 on 240 (216 rows).
- Library pair: 0.980 on 764 (29 rows); too few rows on 240 and 560.
- Medians +14/+92/+187/+300/+370 EFPD (0-1, 1-2, 2-3, 3-4, 4-6 steps) are the default problem pooled over all three cores (267 rows).
- Both sets stand. Correction to 03:41Z: "+145 at 2-3 steps" was pooled over all sets. For ["A","B"] alone, pooled over three cores: +7, +52, +127, +189, +291 EFPD (0-1 to 4-6 steps), +406 beyond 6.
- toybwr thread's view: GA designs on 560 and 764 far past the window probably behave like the ["A","B"] set (gadolinia still burning at the last state); treat L_extrap_efpd there as a measure of "how reactive", not a predicted length.
