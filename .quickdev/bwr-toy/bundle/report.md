# PoC report: Toy BWR core-loading problem for the sexual-selection GA
## Question
Can a computationally cheap toy model, built from simple surrogates, mimic the BWR core-loading optimization problem (conflicting objectives and trade-offs) well enough to test the sexual-selection GA, with critical constraints in fitness and nice-to-haves in attractiveness? In Pete's words: "construct some surrogate models that are computationally cheap but give at least the flavor we need to see the operation of our new GA approach."
Changed mid-run (confirmed): "I want the surrogate models to rely on the linear reactivity model for the fuel exposure (so there is a linear relationship between a nodal k-inf and the burnup, but maybe over two ranges because burnable poison suppresses reactivity early, but burns away).  I'd like to combine that with a two-dimensional nodal solution to the radial flux distribution in the core, assuming that the flux distribution can be computed in one group using k-inf and other typical values for the diffusion parameters." Also confirmed: the speed test uses a nominal 20,000-evaluation budget, and the clustering trend keeps its wording, with a control-rod repair instead.
## Verdict
partly works
Source: check/round-2/check-log.txt
Downgrade: none
By the fixed rule: six core items pass (S1, S2, S3b, S4, S5, S6) and one fails (S3, the clustering trend), so at least one passes and at least one fails, which gives "partly works". I reran from the README alone.

## Evidence
### Builder
**What I built.** A toy BWR reload problem, `src/bwr_toy.py`, that plugs into the repository's SSGA harness. I copied the `ssga` package and the two benchmark scripts into `src/` unchanged (hashes match the originals before and after my runs: `evidence/vendored-sha256*.txt`). The model follows the physics Pete specified in the mid-run change:
- k-inf vs exposure is a two-mode linear reactivity model: for Gd-bearing fuel (types A and B) a rising early segment up to the poison burnout exposure, then the poison-free linear decline, with the peak at the break; for unpoisoned fuel (type C) a single linear decline.
- k-eff and the radial flux and power come from a one-group, 2D coarse-mesh finite-difference nodal diffusion solve. It uses the nodal k-inf and stated parameters: hot D = 1.30 cm, Sigma_a = 0.0130 /cm, node width 15.24 cm, outer albedo 0.85, and zero current on the symmetry planes. The solver is the standalone function `solve_core(kinf_map, params) -> (keff, flux, power)`. I did not change it.
- New in repair round 2: a simple hot control-rod treatment. One blade per 2 x 2 control cell (13 cells in the quarter). At each depletion state the model first solves all rods out (ARO), then runs a critical search (`ToyBWR.critical_search`) that inserts rods, hottest ARO cell first, one cell after another (the last one partly in), until hot k-eff is 1.000 within 5e-4. A rodded node loses up to 0.16 in hot k-inf. The search is a bracketed secant over the whole population at once. The depletion and the thermal limits (MFLCPR, MAPLHGR, peaking; worst over the cycle) use the rodded shapes. Each step depletes with the mean of the start shape and the rodded shape predicted at the end of the step (predictor-corrector). The cycle ends where the ARO k-eff falls to 1.000, so the rods can no longer hold the core critical.
- Around the solver: a 39-node quarter core; random keys over a 64-assembly inventory; 7 depletion steps of 2.5 GWd/t; cold shutdown margin with a stuck rod (unchanged).
- Two instances: BWR-cost (nice-to-have = fresh-fuel cost) and BWR-margin (nice-to-have = worst thermal-limit ratio). Every simplification is listed in the README, including the new rod rule (simplification 7).

**What I ran** (full output in `evidence/run-log.txt`; the whole README sequence took about 28 minutes on 4 cores, 24 of them for the benchmark):
- Unit tests: 11 passed. The new ones check the rod sequence, that the rodded k-eff is within the search tolerance, that `solve_core` on the rodded k-inf map gives the same k-eff (within 1e-5) and power (within 1e-3), and that with rods off the shapes are the ARO shapes.
- Solver sanity (`calcs/s3_trends.py`, unchanged behavior): uniform k-inf with all-reflective boundaries gives k-eff = k-inf to 4e-16 and a flux flat to 9e-16. With vacuum or albedo 0.85, k-eff falls below k-inf (1.10 gives 1.049 or 1.066) and the flux peaks at the centre node.
- Physics trends on my hand-built patterns: (a), (c) and (d) pass; (b) fails.
  - (a) Thrice-burned for fresh: cycle length goes up by 10 to 16 EFPD, in 3 of 3 cases.
  - (b) 12 fresh clustered in a block vs scattered on a checkerboard: worse in all three of RPF, MFLCPR and MAPRAT in 2 of 3 blocks (RPF 2.072 to 2.177 and 2.270). The block around (2.5, 2.5) is better than scattered (RPF 1.929): the rods go into that block's cells first and hold it down.
  - (c) Fresh fuel to the periphery: cycle length goes down in 5 of 5 cases (all 12 fresh at the edge: 548 to 436 EFPD).
  - (d) The 4 most reactive assemblies in one control cell: SDM gets worse in 2 of 2 cases.
- The clustering trend, in depth (`calcs/s3b_cluster_diagnosis.py`, `out/s3b_cluster_diagnosis.txt`):
  - The checker's three round-1 pairs, built exactly the checker's way: clustered is worse in all three measures in 3 of 3 (they failed 0 of 3 without rods). Pair 1 is clear (RPF 2.307 vs 2.215, peak on fresh fuel). Pairs 2 and 3 pass by small margins (2.073 vs 2.053 and 2.275 vs 2.257). In both, the peak sits on the centre once-burned assembly at state 4 or 5, just after its rods come out (rod shadow).
  - My round-1 pairs: 3 of 3. My 12-fresh blocks: 2 of 3.
  - Broader samples: 29 of 60 checker-style pairs (random fresh sets and blocks, the checker's construction), and 91 of 150 in my wide sample. Without rods: 22 of 60 and 90 of 150. So the rods do not make the trend hold in general.
  - Rod settings nearby give the same picture. With hot worth 0.12 the checker's pairs fail 0 of 3; with 0.20 they pass 3 of 3; with the "ceiling" rule 1 of 3. Without predictor-corrector my 12-fresh blocks fail 0 of 3.
  - The user's main point does hold. The cycle peak of 500 random patterns sits at the start of the cycle in 36 % of them without rods (25 % on once-burned fuel), and in 7 % with rods (5 %).
- Timing (`calcs/s1_timing.py`): SSGA on BWR-cost at the defaults (100 x 200, one thread) takes 14.9 to 16.9 s per run (it was 2.3 to 3.1 s without rods).
- Constraints and conflict (`calcs/s4_s5_constraints_and_conflict.py`):
  - Of 2,000 random patterns, 91.7 % violate at least one constraint (MFLCPR 65 %, MAPLHGR 84 %, peaking 80 %, SDM 62 %). None of the 166 feasible random patterns meets the target.
  - 8 of the ten algorithms (seed 0) find a feasible pattern with c = 0 (NSGA-II and SSGA-anneal do not on this seed).
  - The cost-only search finds the cheapest feasible patterns at 7.60 to 11.75 M$ (7 to 10 fresh), with cycles of 218 to 408 EFPD against the 620 EFPD target.
  - The pooled feasible set has 24 distinct non-dominated (cycle length, cost) points (22 for shortfall, cost), from 228 EFPD at 7.60 M$ to 634 EFPD at 23.25 M$.
- Benchmark (`src/run_bwr_benchmark.py`, the unchanged scripts, 10 algorithms x 2 instances x 20 seeds): all 400 runs completed. The table is in `out/bench/results.md`.
- Bad input (`evidence/bad-input/`): 12 malformed inputs (missing, truncated or short data file, wrong type, negative k-inf, an unknown rod mode, a missing control block, and five bad key files). Each exits with code 2 and a one-line message.

**SSGA compared with the plain GA and the baselines** (medians over 20 seeds; significance tests in `out/bench/results.md`):
- BWR-cost, share of runs that reach an acceptable pattern: SSGA 60 %, SSGA-2sex 60 %, SSGA-anneal 40 %. The others: GA 70 %, GA-plain 65 %, Lex 70 %, FeasFirst 70 %, Weighted 65 %, EpsLex 60 %, NSGA-II 10 %.
- BWR-cost, median best c: 0 for most algorithms; SSGA 0.05, SSGA-anneal 10.6, NSGA-II 29.0 EFPD. SSGA and SSGA-2sex are significantly better than NSGA-II, and not different from the others.
- BWR-cost, cheapest acceptable cost: SSGA 23.7 M$, GA 24.0, FeasFirst 23.3, EpsLex 23.3. Only the differences against NSGA-II are significant (SSGA better, because NSGA-II rarely reaches the target).
- BWR-cost, nice-to-have within tolerance of each run's own best and hypervolume: NSGA-II is best (20.75 M$); it is significantly better than all SSGA variants on hypervolume.
- BWR-margin, acceptable runs: SSGA 80 % (the highest), GA 70 %, FeasFirst 70 %, NSGA-II 65 %.
- BWR-margin, best margin ratio among acceptable patterns: SSGA 0.975, GA 0.984, FeasFirst 0.948, NSGA-II 0.941. None of these differences is significant. On the within-tolerance measure NSGA-II and EpsLex are significantly better than some SSGA variants, and NSGA-II is better on hypervolume.
- In short: on this toy, the SSGA is about as good as the plain GA on the critical value, slightly more often acceptable on BWR-margin, and worse than the Pareto baseline on the nice-to-have.

**What I tuned** (`evidence/tuning-notes.txt`, items 6 to 10):
- The rod rule and its worth (sequence, hottest first, 0.16 dk-inf), and predictor-corrector depletion.
- 7 depletion steps instead of 6, so the target lies inside the state range.
- The operating point. The rods did not let me move toward real values. The round-1 point (CPR0 2.56, 4.90 kW/ft, RPF 1.75) leaves 95.8 % of random patterns infeasible, outside the success test's band. I loosened it to CPR0 2.70, 4.65 kW/ft, RPF limit 1.85 (91.7 % infeasible).
- The target cycle length, from 580 to 620 EFPD. At 650 EFPD the full benchmark gave only 0 to 40 % acceptable runs per algorithm, so I lowered it and reran everything.

**Repair round 2: what changed and what it shows.**
- Cause of the round-1 failure: with all rods out, the core peak sat on the once-burned assembly near Gd burnout at the core centre, at the start of the cycle.
- The rods remove that start-of-cycle peak: they hold the centre down while there is excess reactivity. The checker's pairs now pass.
- The core peak then moves to the end of the cycle, onto whichever fuel was rodded longest (rod shadow): often the same centre assembly, sometimes a rodded fresh cluster. In this small, centre-peaked core, where the fresh fuel sits and how long it is rodded matter more for the core maximum than whether the fresh fuel is clustered. The trend holds on about half of broader samples, as before.
- My reading: a designed rod pattern (sequence exchanges, a Haling target), a bigger core and void feedback would be needed for the trend to hold in general. A wording that compares the fresh assemblies' own peak would test the local physics, which goes the right way.
- Files I changed: `src/bwr_toy.py`, `src/test_bwr_toy.py`, `calcs/make_data.py` (and so `data/bwr_toy_data.json`), `calcs/s3_trends.py` (figure shows the rodded BOC shape), `calcs/s3b_cluster_diagnosis.py` (rewritten), `calcs/s1_timing.py` (docstring), `evidence/bad-input/` (new `make_bad_inputs.py`, two new cases), the README and this part.

Core assumption false? no. A model this cheap (about 15 s per harness run with the rod search) still shows three things. The constraints bind (92 % of random patterns infeasible). Cycle length and fresh-fuel cost conflict (24-point front, and the cheapest feasible pattern is 392 EFPD short). And the algorithms separate in the benchmark. The S3 trends go the right way except clustering, which does not reliably raise the core maximum in this toy, with or without rods (above). That is a limit of this small toy core and its simple rod rule, not evidence that a cheap surrogate cannot work. The model is a toy: its numbers are not plant numbers.
### Checker (independent)
I planned my checks before I made the copy, reran the README in a fresh copy (`rerun/round-2/`), and ran my own probe scripts (`check/round-2/chk_*.py`). All numbers below come from my runs. This round I tested S1 as reworded (nominal 20,000 budget, 19,100 actual) and S3 as written. I added new hand-built pairs for the clustering trend.

| Check id | Success-test item or constraint | Core, secondary or constraint | Pass condition | Observed | Pass/fail |
|---|---|---|---|---|---|
| C1 | S1 | core | SSGA on BWR-cost at the `ssga.run` defaults, one core, 3 seeds: defaults are 100 x 200, each run <= 60 s and exactly 19,100 evaluations | Defaults 100 x 200; 13.8 to 17.3 s; 19,100 evaluations each | pass |
| C2a | S2 | core | Both instances are `ssga.Problem`; `evaluate` returns three finite arrays (c, s, cv) with c, cv >= 0 | As stated, for both | pass |
| C2b | S2 | core | All ten `ALGORITHMS` complete a default run on BWR-cost | All ten completed (seed 3) | pass |
| C2c | S2 | core | Vendored algorithms.py, operators.py, metrics.py hash equal to the originals, before and after my probes | Equal | pass |
| C3a | S3 (a) | core | Thrice-burned to fresh swap raises cycle length in all 10 of my cases | 10/10 | pass |
| C3b-1 | S3 (b) | core | My round-1 pairs (2 x 2 fresh block vs the same 4 scattered): clustered higher in RPF, MFLCPR and MAPRAT in all 3 | 3/3; two by small margins (RPF 2.073 vs 2.053, 2.275 vs 2.254) | pass |
| C3b-2 | S3 (b) | core | New 2 x 2 pairs with random fresh sets and random burned backgrounds: clustered worse in all 3 | 3/3 (for example RPF 2.355 vs 1.768) | pass |
| C3b-3 | S3 (b) | core | 8 fresh in a 2 x 4 and a 4 x 2 block vs the same 8 scattered: clustered worse in both | 1/2. The 4 x 2 block (rows 1-4, columns 2-3) is better than scattered: RPF 1.948 vs 2.090, MFLCPR 0.996 vs 1.068, MAPRAT 1.180 vs 1.202 | fail |
| C3c | S3 (c) | core | Fresh fuel on the periphery lowers cycle length in all 5 cases | 5/5 (for example 546 to 361 EFPD) | pass |
| C3d | S3 (d) | core | The 4 most reactive assemblies in one control cell give lower cold SDM than spread, 3 cells | 3/3 | pass |
| C3e | S3 | core | The README's `calcs/s3_trends.py` prints all four PASS | It prints "(a) PASS, (b) FAIL, (c) PASS, (d) PASS" | fail |
| C3b-a | S3b (a) | core | Poisoned types piecewise linear with the peak at E_bo; unpoisoned type one falling line | A, B two segments, peaks at E_bo; C one line | pass |
| C3b-b1 | S3b (b) | core | My own one-group finite-difference eigen-solver matches `solve_core` (dk < 1e-6, dflux < 1e-5), 4 maps | Matches | pass |
| C3b-b2 | S3b (b) | core | GA-path all-rods-out k-eff and RPF match `solve_core` (1e-4, 1e-3) | Match | pass |
| C3b-b4 | S3b (b) | core | GA-path rodded k-eff and RPF match `solve_core` on the rodded k-inf map (1e-4, 1e-3) | Match on all 5 patterns | pass |
| C3b-b3 | S3b (b) | core | README states D, Sigma_a, node width and boundary; they match the data and the model | Stated and matching | pass |
| C3b-c1 | S3b (c) | core | Uniform k-inf, all reflective: k-eff = k-inf and flat flux within 1e-6 (4 cases) | Met | pass |
| C3b-c2 | S3b (c) | core | Vacuum or albedo boundary: k-eff < k-inf, flux peaks at the centre and falls to the edge (3 cases) | Met | pass |
| C4a | S4 | core | Share of 2,000 random patterns violating at least one constraint in 5% to 95% | 91.2% | pass |
| C4b | S4 | core | Some algorithm finds a pattern with cv = 0 and c = 0, confirmed by re-evaluation | 8 patterns from 6 algorithms and GA seeds 10, 11 | pass |
| C5a | S5 | core | At least 5 distinct non-dominated (cycle length, cost) feasible points in my pool | 18 points | pass |
| C5b | S5 | core | The cheapest feasible pattern misses the 620 EFPD target | 11.05 M$, 341.6 EFPD | pass |
| C6 | S6 | core | All ten algorithms, at least 10 seeds, both instances, plus a results table | 400 runs, 20 seeds each; `out/bench/results.md` | pass |
| C7 | S7 | secondary | BWR-margin runs through `ssga.run` and is in the results table | SSGA and GA ran; s 0.92 to 1.23; in the table | pass |
| C8 | S8 | secondary | Every physics simplification I found in the code (now with rods) is written in the README | All listed | pass |
| C9 | S9 | secondary | The report states SSGA vs GA and baselines on the three measures; numbers match my rerun | Stated; they match | pass |
| K1 | Python with numpy, scipy, matplotlib | constraint | Only those packages (and pytest) are required and imported | True | pass |
| K2 | Do not change the SSGA or the baselines | constraint | All 5 `ssga` files and 2 benchmark scripts hash equal to the originals | Equal | pass |
| K3 | Reproducible by seed | constraint | A repeat run is identical; my `results.md` is identical to the Builder's | Both identical | pass |
| K4 | Physics flavor plausible | constraint | Fresh k-inf 1.0 to 1.35, M^2 30 to 150 cm^2, node 14 to 16 cm, BOC k-eff 0.98 to 1.15, rod worth 0.05 to 0.30 | All in range | pass |

**S3 (b) still fails.** The clustering trend now holds on my round-1 pairs and on three new 2 x 2 pairs. It fails on one of my two 8-fresh pairs: a 4 x 2 block of fresh fuel gives a lower core peak than scattering the same 8 assemblies. The Builder's own trend script also prints (b) FAIL. So the trend depends on the pattern, as the Builder's diagnosis says.

**S1 passes** as reworded: each run makes 19,100 evaluations and takes under 18 s on one core.

Reran from README alone? yes; steps I needed that the README does not give: none. The run took about 30 minutes.
Unlisted shortcuts: (1) the cold shutdown margin solves only 2 candidate stuck cells; on 200 random patterns it missed a worse stuck cell in 16, overstated SDM by up to 0.029 dk, and counted 3 patterns as meeting the SDM limit that do not. Added to README section 4. My round-1 rows still apply.
Uncheckable items: none.
User originals unchanged? yes
## Shortcuts and limitations
Copied from README section 4. No secondary item was uncheckable and no constraint check failed.

| What | Why | Effect on verdict | What a full build needs |
|---|---|---|---|
| Hard-coded values: every number in `data/bwr_toy_data.json` (diffusion data, k-inf lines, limits, prices, inventory, control settings) and the tuned values target 620 EFPD, CPR0 2.70, average LHGR 4.65 kW/ft, RPF limit 1.85, hot and cold rod worth 0.16, rod rule "sequence" with predictor-corrector, critical-search tolerance 5e-4 dk and at most 8 iterations, tol 5 EFPD, hv_ref/hv_ideal/weight; the Chebyshev bound (uniform-core dominance + 0.03); 7 depletion steps of 2.5 GWd/t; 2 stuck-rod candidates | Toy model; values chosen to be BWR-like and then tuned so the success test's conditions can hold (`evidence/tuning-notes.txt`) | The conflict, binding and difficulty depend on these values; with "real" operating points (CPR0 2.05, 5.94 kW/ft, RPF 1.42) no random pattern was feasible, and even the round-1 point (2.56, 4.90, 1.75) leaves 95.8 % of random patterns infeasible with the rods | Lattice and core-simulator data for a real plant; limits from the plant's technical specifications |
| Single case: one core size (39-node quarter), one inventory, one target, two instances | Proof of concept | Results hold for this toy only | Several core sizes, inventories and targets |
| Error handling: the command line checks the data file (including the `control` block) and key files and exits with code 2 and a one-line message (`evidence/bad-input/`); the harness path (`Problem.evaluate`) does not check keys (the harness keeps them in [0, 1]); importing `bwr_toy` with the default data file missing or malformed ends in a raw Python error; the critical search gives no warning when it stops after 8 iterations without reaching 5e-4 dk (with all rods in and k-eff still above 1 it stops silently) | Prototype | None seen: in the unit test the rodded k-eff is within the tolerance for every pattern that needs rods | Validation on every entry point; report search failures |
| Made-up data: all reactor data and the inventory (`calcs/make_data.py`, seeded) | The mission asks for a toy with the flavor of the problem | The mission note says made-up data does not change the answer | Real lattice data |
| Mocks: None | No external steps | None | None |
| Generality: physics simplifications 1 to 12 above; the solver assumes uniform D and Sigma_a; `solve_core` accepts any 2D map but the GA model is fixed to the quarter-core layout in the data file; random keys cannot express rotations or which-assembly-is-discharged constraints beyond the inventory | Toy | Trends are plausible (S3 checks), absolute numbers are not | A real nodal code (e.g. two-group NEM with feedback) and a real fuel-management encoding |
| Physics plausibility tuning: the operating point (CPR0 2.70, average LHGR 4.65 kW/ft) and the RPF limit 1.85 are looser than in a real large BWR, and looser than in round 1 (2.56, 4.90, 1.75). A small 156-assembly toy core has a centre-peaked flux shape (uniform-core peaking 1.65), and the simple hottest-first rod rule leaves end-of-cycle peaks where the rodded cells come out (rod shadow), so rodded peaks are not lower than all-rods-out peaks for random patterns (median 2.05 either way) | So that about 8 % of random patterns are feasible, as the success test asks (5 % to 95 % infeasible) | Changes how hard the constraints are | Real core size, a designed rod pattern, void feedback and real limits |
| Generality (repair round 2, replaces the repair-round-1 row): the clustered-vs-scattered fresh-fuel trend for the core maximum is not robust. The rods move the cycle peak off the start of cycle (random patterns with the peak at BOC: 36 % without rods, 7 % with; on once-burned fuel at BOC: 25 % to 5 %), and the checker's three round-1 pairs now pass (clustered worse in all three of RPF, MFLCPR and MAPRAT), but two of them by small margins (RPF 2.073 vs 2.053 and 2.275 vs 2.257), with the peak on the centre once-burned assembly at the end of cycle, after its rods come out. My own 12-fresh block around (2.5, 2.5) fails (RPF 1.929 vs 2.072 scattered; the rods go into the block's cells first). Broader samples: checker-style 29 of 60 pairs, wide sample 91 of 150 (rods out: 22 of 60 and 90 of 150) (`out/s3b_cluster_diagnosis.txt`). | In this small, centre-peaked core the position of the fresh fuel and the rod history outweigh the clustering effect on the core maximum; the hottest-first rod rule rods a fresh cluster first and so hides it, and fuel rodded early peaks late (rod shadow) | `calcs/s3_trends.py` prints (b) FAIL (2 of 3 blocks); the checker's own pairs pass. S3 (b) can fail on other hand-built pairs | A designed rod pattern (sequence exchanges, Haling target), a bigger core, void feedback, and a test wording that names where the peak is compared (for example the fresh assemblies' own peak) |
| Benchmark run size: 20 seeds per algorithm and instance (the repository default is 31) | Keep the README run under half an hour with the rodded model | Fewer runs, wider uncertainty in the tables | 31 or more seeds |
| Error handling (added by the Checker, round 1): `kinf_two_mode` assumes k_peak = k0 for a fuel type with E_bo = 0, and the data check does not test it; a data file with E_bo = 0 and k_peak different from k0 is accepted and gives a k-inf jump just after E = 0 (probe: k0 1.15, k_peak 1.25 gives 1.15 at E = 0 and 1.245 at 0.5 GWd/t) | Not checked in the prototype | None with the shipped data (type C has k_peak = k0) | Check the condition, or define unpoisoned fuel by k0 only |
| Hard-coded values and error handling (added by the Checker, round 1): the GA path's power iteration uses tol 1e-6 and a cap of 5,000 iterations, and the 70 GWd/t exposure cap, the 2-step extrapolation limit and the -1e-4 slope floor in the cycle-length rule are fixed in `src/bwr_toy.py`; `power_iteration` returns without any warning when it hits the cap | Prototype | None seen: on 300 random patterns the GA path agrees with `solve_core` to 1.2e-8 in k-eff | Report non-convergence; move solver settings to the data file |
| Generality (added by the Checker, round 2): the cold shutdown margin solves only the 2 control cells with the largest first-order worth estimate as the stuck rod, so it can miss the worst stuck cell and overstate SDM; the README does not say so. Probe (`check/round-2/audit_probe.py`): on 200 random patterns, solving all 13 cells gives a higher stuck-rod k-eff in 16 patterns, by up to 0.029 dk, and 3 patterns the model counts as meeting the SDM limit do not | Speed | A few patterns are counted feasible that a full stuck-rod search would reject; the S3 (d) and S4 checks still pass | Solve every cell as the stuck rod (13 cold solves), or report the gap |

The one failed core check: clustering fresh fuel does not reliably raise the core-wide peak in this small toy core, with or without the hottest-first rod rule (it holds on about half of broad samples; it fails on one of the Checker's 8-fresh pairs).

## Next step
Use the model now as the test bed for the sexual-selection GA, with the clustering caveat stated, and move it into the repository beside the existing test problems. It already gives what the GA study needs: binding thermal and shutdown-margin constraints (about 91 % of random patterns infeasible), a real cycle-length against fresh-fuel-cost trade-off (18 to 24 front points), a run cost of about 15 s, and clear separation of the algorithms. Promote to dev-team only if the toy needs to become a fuller core model.
What to try instead: for the clustering trend, a designed rod pattern (sequence exchanges toward a Haling target) in place of the hottest-first rule, a larger core with a flatter flux shape, and void feedback; or test the trend on the fresh assemblies' own peak, which goes the right way in every case tried.
