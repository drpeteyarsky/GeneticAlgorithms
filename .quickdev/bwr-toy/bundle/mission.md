# Mission note: Toy BWR core-loading problem for the sexual-selection GA

## Mission
"I have a particular application in mind - which is the use Genetic Algorithms to optimize the loading of fuel in boiling water reactor cores.  In such applications there are often conflicting objectives and trade-offs.  I'd like to explore the idea of using this combination of fitness and sexual preference to see if we can optimize for goals along multiple dimensions.  In order to do this kind of testing though, I want to construct a toy model with simple surrogate models that mimic the core loading optimization problem.  Therefore, I'll want to engage the quick-dev tool to construct some surrogate models that are computationally cheap but give at least the flavor we need to see the operation of our new GA approach." (Pete, 2026-11-30)

## My interpretation
The core function is a cheap toy BWR fuel-loading problem that plugs into the existing sexual-selection GA (SSGA) harness in this repository (`ssga/`), so the SSGA and its baselines can run on it unchanged.

How I read the pieces:
- **Core and decision variables.** A small quarter-core with mirror symmetry (a few tens of assembly positions). A fixed inventory of candidate assemblies, larger than the number of positions: fresh assemblies of two enrichment/gadolinium types, plus once-, twice- and thrice-burned assemblies with given exposures. A loading pattern picks which candidates are loaded and where. The existing harness only has real-coded operators (SBX crossover, polynomial mutation), so the pattern is encoded with **random keys** (Bean 1994): one real gene per candidate assembly, decoded by sorting into a placement. This lets every algorithm in `ssga/algorithms.py` run without change.
- **Surrogates.** Computationally cheap, vectorized over the population: a coarse-mesh, one-group nodal (diffusion-like) eigenvalue solve for the radial power shape, a few depletion steps, a linear-reactivity style estimate of cycle length, and simple correlations for MFLCPR, MAPLHGR, radial peaking and cold shutdown margin (with a stuck-rod term). The physics only needs to be plausible in trend, and every simplification must be stated.
- **Fitness (critical).** Cycle-length (cycle energy) shortfall below a target, with the thermal limits (MFLCPR, MAPLHGR), a peaking limit and the shutdown-margin requirement as constraints in the harness's constraint-violation term `cv`. So the GA's survival rule is "feasible and meets cycle length".
- **Attractiveness (nice-to-have).** Fresh-fuel cost (the number and type of fresh assemblies loaded) for the main instance. A second instance uses a different nice-to-have (for example thermal margin beyond the limits, or discharge burnup) so the SSGA can be seen on a less conflicting case.
- **Conflict.** Loading more or richer fresh fuel buys cycle length and costs money and thermal margin, so the two criteria conflict in the way real core designs do.

The core assumption this run tests: a model this cheap can still give the conflicting, constrained, multimodal flavor of BWR loading optimization, enough for the SSGA's behavior to show.

## Success test
### Core items
- S1: Cheap. One SSGA run on the main instance at the harness defaults (population 100, 200 generations; nominal budget 20,000 evaluations, 19,100 actual because 5 elites are kept each generation) finishes in 60 seconds or less on one CPU core.
- S2: Plugs in unchanged. The toy model is an `ssga.Problem` (its `evaluate` returns critical value c, nice-to-have s and constraint violation cv), and all ten algorithms in `ssga/algorithms.py` (`ALGORITHMS`) complete a run on it without any change to `ssga/algorithms.py`, `ssga/operators.py` or `ssga/metrics.py`.
- S3: Plausible physics trends. On hand-built test patterns, the surrogates move in the directions a BWR core designer expects: (a) swapping a thrice-burned assembly for a fresh one raises cycle length; (b) clustering fresh assemblies together raises radial peaking and worsens MFLCPR/MAPLHGR margin compared with scattering them; (c) moving fresh fuel from the interior to the periphery lowers cycle length (leakage); (d) placing the most reactive assemblies in the same control cell worsens cold shutdown margin compared with spreading them.
- S3b (added by confirmed change, 2026-11-30): Physics model as Pete specified. (a) Nodal k-infinity follows a two-mode linear reactivity model in exposure: for fuel with burnable poison, k-inf vs exposure is piecewise linear with two segments (poison-suppressed early segment, then the poison-free linear decline after the poison burns out, with a peak at the break), and for fuel without poison it is a single linear decline. (b) The 2D k-eff and radial flux come from a one-group, two-dimensional nodal (coarse-mesh finite-difference) diffusion solve that uses the nodal k-inf and stated typical one-group diffusion parameters (D, Sigma_a, node width, boundary condition). (c) Sanity: with all nodes at the same k-inf and zero-current (reflective) boundaries everywhere, the solve returns k-eff equal to k-inf within 1e-6 and a flat flux; with a vacuum or albedo outer boundary, k-eff is below k-inf and the flux peaks toward the core center.
- S4: Constraints bind but can be met. Among at least 2,000 random loading patterns, between 5% and 95% violate at least one of the constraints (MFLCPR, MAPLHGR, peaking, shutdown margin), and some algorithm in the harness finds a feasible pattern that meets the target cycle length (c = 0).
- S5: The objectives conflict. Among feasible patterns found (random sample plus the GA runs), the trade-off between cycle length and fresh-fuel cost is real: the non-dominated set of (cycle length shortfall or cycle length, fresh-fuel cost) holds at least 5 distinct points, and the cheapest feasible pattern does not meet the target cycle length.
- S6: Benchmark runs. The existing benchmark scripts (or a thin wrapper around them) run all ten algorithms on the toy instance(s) for at least 10 seeds and produce a results table.

### Secondary items
- S7: A second instance with a different nice-to-have runs through the same harness.
- S8: Every physics simplification relative to a real BWR core simulator is written down in the README.
- S9: The report states how the SSGA compared with the plain GA and the baselines on the toy problem (best cycle-length shortfall, acceptable-solution rate, nice-to-have among acceptable solutions).

## Inputs and data
The existing repository code is the input; the Builder copies it into `data/` (or vendors it into `src/`) and works on the copy:
- /home/user/ga/ssga/__init__.py — sha256 7bd1c04ee98b126694f95aeda972fecdc570837cacad4f20206e5b2a689ac46c
- /home/user/ga/ssga/algorithms.py — sha256 af75403681ce4032f29ff0436786be15791fa0363220899243172fe745cf2d9e
- /home/user/ga/ssga/metrics.py — sha256 8f5f48b47c82d3b08518e837206dc5c97361aac6f3125d83e80c24cf389e44c0
- /home/user/ga/ssga/operators.py — sha256 79a3648505b9614b41e0e076840d0d4959cb509532c701003849632bfd701934
- /home/user/ga/ssga/problems.py — sha256 3b59366d830c3f7392ea89c6b28734d83c185f03e2764ec7d1059734f8012011

Also: /home/user/ga/benchmarks/run_benchmark.py and /home/user/ga/benchmarks/analyze.py (read-only reference; copy if reused).

All reactor data (assembly k-infinity curves, exposures, limits, costs) are made up but chosen to be in a plausible range for a BWR. Made-up data does not change the answer, because the mission asks for a toy with the flavor of the problem, not a model of a real plant.

## Constraints
- Python with numpy (and scipy/matplotlib if useful), as in the repository's `requirements.txt`.
- Do not change the SSGA or baseline algorithms; reuse them.
- Results reproducible by seed.
- Physics flavor plausible to a nuclear-domain expert; state simplifications plainly.

## Gate check
| # | Condition | Met? | Note |
|---|---|---|---|
| 1 | Success test concrete enough for someone else to check | met | Each item has a numeric or directional pass condition |
| 2 | Needed inputs given, or made-up data does not change the answer | met | Repo code is given; reactor data are made up by design |
| 3 | One sensible reading, or all readings give the same prototype | met | Choice of nice-to-have stated as my interpretation |
| 4 | No real external action whose mock would change the answer | met | None needed |

## Changes
| Date | Change | User's words | Effect |
|---|---|---|---|
| 2026-11-30 | Pete specified the surrogate physics: two-mode linear reactivity model for nodal k-inf vs exposure, feeding a 2D one-group nodal diffusion solve for k-eff and radial flux. Added core item S3b. | "I want the surrogate models to rely on the linear reactivity model for the fuel exposure (so there is a linear relationship between a nodal k-inf and the burnup, but maybe over two ranges because burnable poison suppresses reactivity early, but burns away).  I'd like to combine that with a two-dimensional nodal solution to the radial flux distribution in the core, assuming that the flux distribution can be computed in one group using k-inf and other typical values for the diffusion parameters.  Can you construct a model that would allow us to compute the 2D k-eff and the flux distribution given that the fuel has a two-mode linear reactivity behavior?" | rebuild: yes (passed to the running Builder before its first return, so no extra launch); re-check: no (no check round has run yet) |
| 2026-11-30 | Answer to a mission question on the fresh-fuel clustering trend (S3 b): keep the wording and do a second repair that adds a simple control-rod pattern or Haling treatment so burned-fuel start-of-cycle peaks are suppressed. | Chose "Add rod pattern / Haling repair" on the decision card asking "How should the fresh-fuel clustering trend be judged in the toy core?" | rebuild: yes (done as repair round 2); re-check: yes |
| 2026-11-30 | S1 reworded to a nominal 20,000-evaluation budget (19,100 actual with 5 elites kept). | Chose "Nominal budget (recommended)" on the decision card asking "Reword the speed test to a nominal 20,000-evaluation budget?" | rebuild: no; re-check: yes (covered by the check after repair round 2) |
