# Toy Boiling Water Reactor Core-Loading Problem for the Sexual-Selection Genetic Algorithm

> **Note.**  This report describes the model as the developers built it for the proof of concept, before version 2.0.0, and its parameters and results are those of that model.  The manual (`docs/bwr-toy/manual/bwr-toy-manual.md`) and the user guide (`docs/bwr-toy/user-guide/bwr-toy-user-guide.md`) describe version 2.0.0.

## 1. Summary

The purpose of the current work is to build a computationally cheap toy model of boiling water reactor (BWR) fuel-loading optimization, with simple surrogate models that give the flavor of the real problem, so that the developers can test the sexual-selection genetic algorithm (SSGA) on a problem with realistic conflicting objectives.  In the SSGA, fitness scores the critical requirements and alone decides survival and elitism, while "attractiveness" scores a nice-to-have indicator and decides which mates the fittest individuals preferentially breed with.  In the toy problem, fitness is the cycle-length shortfall below a target, with the thermal limits and the cold shutdown margin as hard constraints, and attractiveness is either the fresh-fuel cost or the thermal margin.

The developers built the model around a two-mode linear reactivity model for the nodal infinite multiplication factor (i.e., k-inf) as a function of exposure, which feeds a two-dimensional (2D), one-group, coarse-mesh finite-difference diffusion solution for the core effective multiplication factor (i.e., k-eff) and the radial flux distribution.  A simple control-rod critical search, a few depletion steps and simple correlations for the minimum fraction of limiting critical power ratio (MFLCPR), the maximum average planar linear heat generation rate ratio (MAPRAT), the radial peaking factor (RPF) and the cold shutdown margin (SDM) complete the model.  One SSGA run of 100 individuals over 200 generations takes approximately 15 s on one processor core.

An independent check confirmed six of the seven core requirements: the model is cheap, it plugs into the existing harness with no change to the algorithms, it uses the specified reactivity and diffusion models and passes their sanity cases, its constraints bind but can be met, cycle length and fresh-fuel cost conflict, and the benchmark runs all ten algorithms.  However, one expected physics trend is not robust: clustering fresh assemblies does not reliably raise the core-wide peaking in this small toy core, with or without the control-rod treatment.  Therefore, while the model is a toy whose numbers are not plant numbers, it is ready to use as a test bed for the SSGA, with that limitation stated.

On the toy problem, the SSGA performs about as well as the plain genetic algorithm (GA) on the critical criterion, reaches an acceptable loading pattern slightly more often than the other algorithms on the thermal-margin instance, and does not improve the nice-to-have relative to the Pareto-based baseline (NSGA-II).

## 2. The Toy Core

### 2.1 Geometry and Inventory

The toy core is a quarter core with mirror symmetry: 39 assembly positions (one node per assembly, 15.24 cm wide) on a 7 × 7 grid, which corresponds to a full core of 156 assemblies.  Control cells are 2 × 2 blocks of nodes around one cruciform blade, giving 13 cells in the quarter.

The candidate inventory holds 64 assemblies, more than the 39 positions, so that a loading pattern decides both which assemblies are loaded and where they go:

| Batch | Count | Description | Price |
|---|---|---|---|
| Fresh A | 10 | 4.2 wt% U-235, 8 Gd rods | 1.30 M$ |
| Fresh B | 10 | 3.6 wt% U-235, 5 Gd rods | 1.10 M$ |
| Fresh C | 6 | 3.2 wt% U-235, no Gd | 0.85 M$ |
| Once-burned | 14 | 10 to 16 GWd/t | — |
| Twice-burned | 14 | 21 to 29 GWd/t | — |
| Thrice-burned | 10 | 31 to 38 GWd/t | — |

All data are made up.  The developers chose them to be in a plausible range for a BWR and then tuned the operating point and the target so that the constraints bind (Section 5).

### 2.2 Encoding

The existing harness has only real-coded operators (simulated binary crossover and polynomial mutation), so the developers encoded the loading pattern with "random keys" (i.e., one real gene in [0, 1] per candidate assembly, decoded by sorting).  The 39 candidates with the smallest keys are loaded, the smallest into the most central position, in a fixed center-outward order.  Therefore, every algorithm in the harness can run on the problem without change.

### 2.3 Two-Mode Linear Reactivity Model

For fuel with gadolinium burnable poison (types A and B), k-inf rises linearly from k0 at zero exposure to k_peak at the poison burnout exposure (i.e., E_bo), because the poison suppresses reactivity early and then burns away; after burnout, k-inf falls linearly with slope b, as in the usual linear reactivity model.  For fuel without poison (type C), k-inf falls on a single line, k-inf = k0 − b E.  Cold k-inf is the hot value plus 0.030 − 0.0003 E.

| Type | k0 | E_bo (GWd/t) | k_peak | b (per GWd/t) |
|---|---|---|---|---|
| A | 1.06 | 11.0 | 1.20 | 0.0085 |
| B | 1.09 | 8.0 | 1.165 | 0.009 |
| C | 1.15 | — | — | linear decline only |

### 2.4 Two-Dimensional One-Group Coarse-Mesh Finite-Difference Diffusion Solution

The core k-eff and the radial flux come from a one-group, 2D, coarse-mesh finite-difference diffusion solution that uses the nodal k-inf and typical one-group diffusion parameters.  The node balance, divided by Σa h², is

φ_i + (M²/h²) Σ_j (φ_i − φ_j) + b_out n_out,i φ_i = (k-inf_i / k) φ_i,

where φ_i is the flux in node i, the sum runs over the neighbors j of node i, M² = D/Σa is the migration area, h is the node width, n_out,i is the number of outer faces of node i, b_out is the leakage coefficient from the albedo condition, and k is the eigenvalue (i.e., k-eff).

| Parameter | Hot | Cold |
|---|---|---|
| Diffusion coefficient D | 1.30 cm | 1.10 cm |
| Absorption cross section Σa | 0.0130 /cm | 0.0156 /cm |
| Migration area M² | 100 cm² | 71 cm² |
| Outer-boundary albedo | 0.85 | 0.85 |

The symmetry planes have zero current.  The relative power in each node is k-inf times flux, normalized to a mean of 1, which gives the RPF.  The standalone function `solve_core(kinf_map, params)` returns k-eff, the flux and the power for any 2D k-inf map, so it can be used outside the GA.  Figure 1 shows the k-inf lines of the three fuel types and the rodded beginning-of-cycle power distribution of one loading pattern.

![Figure 1](figures/fig-kinf-and-power.png)

**Figure 1.**  Two-mode linear reactivity model (left) and the rodded beginning-of-cycle radial power distribution of a base loading pattern in the quarter core (right; row and column 0 lie on the symmetry planes).

### 2.5 Control Rods, Depletion and Cycle Length

At each depletion state the model first solves the core with all rods out (ARO).  A critical search then inserts rods, hottest ARO control cell first, one cell after another with the last one partly inserted, until hot k-eff is 1.000 within 5 × 10⁻⁴.  A fully rodded node loses 0.16 in k-inf.  The depletion runs seven steps of 2.5 GWd/t of core-average exposure, and each node gains exposure in proportion to its rodded power, averaged over the step by a predictor-corrector.  The cycle ends where the ARO k-eff falls to 1.000, because the rods can then no longer hold the core critical.  The conversion is 39.1 effective full-power days (EFPD) per GWd/t, and the target cycle length is 620 EFPD.

### 2.6 Constraints and Criteria

The thermal limits are evaluated as the worst value over every state up to the target exposure, on the rodded power shapes:

- MFLCPR = 1.38 × RPF × R / 2.70 ≤ 1.0, where R = 1 + 0.08 max(0, 1 − E/12) is an exposure-dependent R-factor that penalizes fresh fuel;
- MAPRAT = 4.65 kW/ft × 1.40 × RPF / limit(E) ≤ 1.0, where the limit is 12.0 kW/ft up to 15 GWd/t and falls by 0.09 kW/ft per GWd/t beyond;
- RPF ≤ 1.85;
- cold SDM ≥ 0.010 Δk, where the cold SDM is 1 − k-eff (cold, all rods in except a stuck cell) − R, and R is the rise of the hot ARO k-eff above its beginning-of-cycle value as the gadolinium burns out.

The constraint violation passed to the harness is the sum of the normalized violations of these four limits.  The critical criterion is c = max(0, 620 − cycle length) in EFPD, with a known optimum of c = 0 and a tolerance of 5 EFPD.  The developers set up two instances that differ only in the nice-to-have:

- BWR-cost: the nice-to-have is the fresh-fuel cost in M$;
- BWR-margin: the nice-to-have is the worst thermal-limit ratio, max(MFLCPR, MAPRAT), over the cycle.

## 3. Results of the Independent Check

The developers ran the work as a proof of concept, in which one agent built the model and a second agent, which did not build it, planned its checks from the requirements, reran everything from the instructions alone in a fresh copy, and set the verdict by a fixed rule.  The check ran twice; the second round followed a repair that added the control-rod treatment.  Table 1 summarizes the second round, and Figure 2 shows the trade-off between cycle length and fresh-fuel cost among feasible patterns.

![Figure 2](figures/s5_front.png)

**Figure 2.**  Cycle length against fresh-fuel cost for feasible loading patterns from a random sample and the GA runs, with the non-dominated set (the pool from the build; the independent check found 18 non-dominated points in its own pool).

**Table 1.**  Results of the independent check (round 2).

| Requirement | Result | Outcome |
|---|---|---|
| Cheap: one SSGA run at 100 × 200 (nominal budget of 20,000 evaluations; 19,100 actual because 5 elites are kept each generation) in 60 s or less on one core | 13.8 to 17.3 s | pass |
| Plugs in: all ten algorithms run, with no change to the algorithms | all ten ran; algorithm files unchanged | pass |
| Physics trends (a): a fresh assembly in place of a thrice-burned one raises cycle length | 10 of 10 cases | pass |
| Physics trends (b): clustering fresh assemblies raises peaking and worsens MFLCPR and MAPRAT | 6 of 6 cases with four fresh assemblies; 1 of 2 cases with eight | fail |
| Physics trends (c): fresh fuel on the periphery lowers cycle length | 5 of 5 cases (for example, 546 to 361 EFPD) | pass |
| Physics trends (d): the most reactive assemblies in one control cell worsen the cold SDM | 3 of 3 cases | pass |
| Two-mode linear reactivity model and 2D one-group coarse-mesh finite-difference diffusion solution | k-eff matches an independent dense eigenvalue solution; a uniform core with reflective boundaries gives k-eff = k-inf within 10⁻⁶ and a flat flux; an albedo or vacuum boundary gives k-eff below k-inf and a center-peaked flux | pass |
| Constraints bind but can be met | 91.2% of 2,000 random patterns violate at least one constraint; feasible patterns that meet the target were found | pass |
| Objectives conflict | 18 non-dominated (cycle length, cost) points; the cheapest feasible pattern (11.05 M$) reaches only 341.6 EFPD against the 620 EFPD target | pass |
| Benchmark runs | 400 runs (10 algorithms × 2 instances × 20 seeds) and a results table | pass |

The clustering trend fails because, in a small core with a center-peaked flux shape, the position of the fresh fuel and the rod history matter more to the core-wide peak than whether the fresh fuel is clustered.  Without rods, the core peak sits on a once-burned assembly at the core center at the beginning of the cycle, right at its gadolinium burnout peak, and moving four fresh assemblies changes that peak by less than 2%.  The control-rod critical search removes that beginning-of-cycle peak (the share of random patterns with the cycle peak at the beginning of the cycle falls from 36% to 7%), and the cases from the first check round now pass.  However, the hottest-first rod rule rods a fresh cluster first and so holds it down, and fuel that is rodded early peaks late (i.e., a "rod shadow" effect).  Therefore, in broad samples, clustering raises the core-wide peak only about half the time.  Clustering does raise the peak among the fresh assemblies themselves in every case tried, so the local physics goes the right way.

## 4. Performance of the Sexual-Selection Genetic Algorithm

The developers ran all ten algorithms in the harness on both instances, 20 seeds each.  Table 2 gives the medians; "acceptable" means a feasible pattern with c ≤ 5 EFPD.

**Table 2.**  Benchmark results on the toy BWR problem (medians over 20 seeds).

| Algorithm | BWR-cost acceptable runs | BWR-cost best cost among acceptable (M$) | BWR-margin acceptable runs | BWR-margin best ratio among acceptable |
|---|---|---|---|---|
| GA-plain | 65% | 23.800 | 65% | 0.9790 |
| GA | 70% | 24.025 | 70% | 0.9843 |
| Lex | 70% | 23.925 | 70% | 0.9802 |
| EpsLex | 60% | 23.275 | 60% | 0.9574 |
| FeasFirst | 70% | 23.250 | 70% | 0.9480 |
| Weighted | 65% | 23.900 | 55% | 0.9955 |
| NSGA-II | 10% | — | 65% | 0.9408 |
| SSGA | 60% | 23.700 | 80% | 0.9749 |
| SSGA-anneal | 40% | — | 65% | 0.9793 |
| SSGA-2sex | 60% | 23.575 | 70% | 0.9800 |

The results show three things.  First, the problem is hard enough to separate the algorithms: no algorithm reaches an acceptable pattern in every run, and NSGA-II, which spreads its population along the whole trade-off, rarely reaches the 620 EFPD target on BWR-cost.  Second, the SSGA performs about as well as the plain GA on the critical criterion, and on BWR-margin it reaches an acceptable pattern in 80% of runs, the highest of any algorithm, although the developers did not test this difference for significance and 20 seeds may be too few to separate it from chance.  Third, the SSGA does not improve the nice-to-have among acceptable patterns relative to the GA or the tolerance-aware baselines; the only significant differences on that measure are against NSGA-II on BWR-cost, where the SSGA is better because NSGA-II rarely reaches the target.  On BWR-cost, NSGA-II is significantly better than all SSGA variants on hypervolume.  These findings are consistent with the earlier benchmark, in which the SSGA showed no gain on conflicting problems, and BWR-cost is a strongly conflicting problem because every additional fresh assembly buys cycle length.

Therefore, the toy problem is a fair test of the SSGA on a strongly conflicting nice-to-have, and BWR-margin may be the more promising instance for showing a benefit from mate choice.  The full tables and significance tests are in `results/bwr-toy/results.md`.

## 5. Simplifications and Limitations

The model is a toy, and its numbers are not plant numbers.  The developers made the following simplifications relative to a real BWR core simulator:

1. One energy group, 2D radial only, with no axial dimension and no thermal-hydraulic feedback; void, Doppler and xenon effects are folded into fixed hot and cold k-inf values.
2. One node per assembly, plain coarse-mesh finite difference, with no pin-power reconstruction and no assembly discontinuity factors.
3. Lattice physics is replaced by a two-mode linear reactivity line per fuel type, with no history effects and no spectral interaction between neighbors.
4. The same D and Σa in every node; only k-inf varies.
5. The reflector is replaced by a single albedo on each outer face.
6. Quarter-core mirror symmetry, so one stuck rod is a symmetric set of four stuck rods, which is conservative.
7. Control rods follow a simple hottest-first rule applied at each 2.5 GWd/t state, not a designed rod pattern; there are no sequence exchanges, no Haling target and no axial rod depth.
8. Cycle length comes from the ARO k-eff crossing a fixed target eigenvalue, with no eigenvalue bias curve and no coastdown.
9. MFLCPR uses a constant critical power at unit RPF times an R-factor, with no critical-power correlation; MAPLHGR uses RPF times a fixed axial peak and one limit curve for all fuel types.
10. The cold SDM is evaluated at the beginning of the cycle only, and the stuck rod is chosen among the two cells with the largest first-order worth estimate.  The independent check found that this misses a worse stuck cell in 16 of 200 random patterns and overstates the SDM by up to 0.029 Δk.
11. Fresh-fuel cost is a per-assembly price, with no back-end or carrying cost; burned fuel is free.
12. The operating point (CPR0 of 2.70, an average linear heat generation rate of 4.65 kW/ft and an RPF limit of 1.85) is looser than in a real large BWR.  With realistic values (CPR0 of 2.05, 5.94 kW/ft and an RPF limit of 1.42), no random pattern was feasible, because a small core of 156 assemblies has a center-peaked flux shape (the RPF of a uniform core is already 1.65).

The benchmark uses 20 seeds rather than the 31 of the earlier benchmark, to keep a full run under half an hour, so the uncertainty in Table 2 is relatively wide.

## 6. Reproducing the Results

From the repository root:

```
pip install -r requirements.txt
python -m pytest tests
python -m ssga.bwr_toy --random 5
python benchmarks/run_bwr_benchmark.py run --seeds 20 --problems BWR-cost BWR-margin --out results/bwr-toy/raw.json.gz
python benchmarks/run_bwr_benchmark.py analyze --raw results/bwr-toy/raw.json.gz --out results/bwr-toy
```

The benchmark takes approximately 27 minutes on four cores.  In Python, `from ssga.bwr_toy import BWR_PROBLEMS, solve_core` gives the two instances and the standalone coarse-mesh finite-difference diffusion solver.  The proof-of-concept record, with the calculations behind every check, both check rounds and the shortcuts register, is in `.quickdev/bwr-toy/bundle/`; its `README.md` gives the commands that rerun it.  The bundle is the proof-of-concept record made with the original model, so its numbers are those of the model version before 2.0.0, not those of version 2.0.0.

## 7. Future Work

Future work will build on the current results in two directions.  For the model, a designed rod pattern (sequence exchanges toward a Haling target) in place of the hottest-first rule, a larger core with a flatter flux shape, and void feedback would likely make the clustering trend hold and would allow a move toward realistic operating limits.  For the SSGA, the toy problem gives a test bed on which the instance settings (the target, the tolerance and the choice of nice-to-have) can be varied to find where mate choice by attractiveness helps, and where a strongly conflicting nice-to-have such as fresh-fuel cost leaves little room for it to help.
