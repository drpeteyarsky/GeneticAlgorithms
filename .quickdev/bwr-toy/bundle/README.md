# Toy BWR core-loading problem for the SSGA harness
## 1. Contents
- `mission.md`: the mission note (Lead).
- `report.md`: the proof-of-concept report (Lead, Builder and Checker parts).
- `README.md`: this file.
- `src/bwr_toy.py`: the toy model. Two-mode linear reactivity k-inf model (`kinf_two_mode`), the standalone 2D one-group nodal diffusion solver (`solve_core(kinf_map, params) -> keff, flux, power`), the core model class `ToyBWR` (random-key decoding, the control-rod critical search `critical_search`, rodded depletion, cycle length, thermal limits, shutdown margin), the two harness instances `BWR-cost` and `BWR-margin` (`BWR_PROBLEMS`, `register()`), and a small command line (`python3 src/bwr_toy.py --random N` or `--keys FILE.csv`).
- `src/test_bwr_toy.py`: unit tests (k-inf model shape, solver sanity cases, batched and accelerated solver agreement, rod sequence, critical search against `solve_core`, rods-off case, decoding, harness interface).
- `src/run_bwr_benchmark.py`: thin wrapper that adds the toy instances to `ssga.PROBLEMS` and calls the unchanged benchmark scripts.
- `src/ssga/`: the repository's SSGA package, copied unchanged (SHA-256 in `evidence/vendored-sha256.txt`).
- `src/benchmarks/run_benchmark.py`, `src/benchmarks/analyze.py`: the repository's benchmark scripts, copied unchanged.
- `src/requirements.txt`: pinned Python packages.
- `calcs/make_data.py`: writes the made-up data file, with the reason for each value.
- `calcs/s1_timing.py`: times SSGA runs on BWR-cost on one thread.
- `calcs/s3_trends.py`: solver sanity cases, k-inf model table and the four physics-trend checks on hand-built patterns.
- `calcs/s3b_cluster_diagnosis.py`: the clustered-vs-scattered fresh-fuel trend on several pattern families (the checker's round-1 pairs built its way, my own pairs and blocks, a 60-pair checker-style sample, a 150-pair wide sample), for the shipped rodded model and nearby settings, and where the cycle peak sits.
- `calcs/s4_s5_constraints_and_conflict.py`: random-sample constraint statistics, all ten algorithms once, cheapest-feasible search and the cost/cycle-length front.
- `data/bwr_toy_data.json`: made-up toy BWR data (geometry, diffusion parameters, fuel types, cycle, limits, control-rod settings, 64-assembly inventory).
- `evidence/run-log.txt`: the full README section 3 run with outputs, exit codes and times.
- `evidence/bad-input/`: malformed inputs, the script that writes the malformed data files (`make_bad_inputs.py`), the script that runs them, and its log.
- `evidence/tuning-notes.txt`: what I tuned and why.
- `evidence/vendored-sha256.txt`, `evidence/vendored-sha256-after-run.txt`: hashes of the vendored files against the repository originals, before and after the runs.
- `out/`: outputs of the calculations and of the benchmark (`out/bench/results.md` is the results table).
`check/` holds the Checker's evidence, one folder per check round, added after the build.
`evidence/` and `out/` are the Builder's logs, notes and outputs; a rerun does not need them.
## 2. Requirements
Python 3.13 (tested with 3.13.18) on Linux, 4 cores. Packages: numpy 2.5.3, scipy 1.18.1, matplotlib 3.11.2, pytest 9.1.1.
```bash
$ python3 -m pip install -r src/requirements.txt
```
## 3. How to run
Run from the bundle root, in this order. The whole sequence took about 28 minutes on 4 cores (the benchmark step about 24 minutes).
```bash
$ python3 calcs/make_data.py
$ python3 -m pytest -q src/test_bwr_toy.py
$ python3 calcs/s3_trends.py
$ python3 calcs/s3b_cluster_diagnosis.py
$ python3 calcs/s1_timing.py
$ python3 calcs/s4_s5_constraints_and_conflict.py
$ python3 src/run_bwr_benchmark.py run --seeds 20 --problems BWR-cost BWR-margin --out out/bench/raw.json.gz
$ python3 src/run_bwr_benchmark.py analyze --raw out/bench/raw.json.gz --out out/bench
```
Expected output (shortened; the full output is in `evidence/run-log.txt`; times vary by machine):
```text
wrote .../data/bwr_toy_data.json with 64 candidate assemblies
11 passed
  case=uniform kinf=1.1, all reflective, keff=1.1, err=4.44e-16, flux_dev=8.88e-16
  case=uniform kinf=1.1, outer albedo=0.85, keff=1.07, err=0.0343, flux_centre=1.65, flux_edge_min=0.473, peak_at_centre=True
Summary: (a) PASS, (b) FAIL, (c) PASS, (d) PASS
  clustered worse in all three: [True, True, True]
  shipped (sequence, W 0.16, pred.-corr.)   3/3 YYY    3/3       2/3 nYY          29/60              91/150 (26/29/36)
max 16.94 s; limit 60 s; pass: True
(1) 2000 random patterns: share violating MFLCPR 65.2%, MAPLHGR 83.5%, peaking 80.4%, cold SDM 61.6%; at least one: 91.7%
    GA-plain     best c = 0.0 EFPD, feasible with c = 0: True, cheapest acceptable cost = 21.10 M$
    (... one line per algorithm, all ten ...)
    seed 0: cheapest feasible cost 10.00 M$ (9 fresh), cycle length 331.1 EFPD (target 620)
    non-dominated (cycle length max, cost min): 24 distinct points
    cheapest feasible pattern: cost 7.60 M$, cycle length 227.7 EFPD, meets the target: False
wrote 400 runs to out/bench/raw.json.gz
# Benchmark results
## BWR-cost
| Algorithm | best c | acceptable runs | best s (acceptable) | ...
```
The analyze step also writes `out/bench/results.md`, `significance.json` and `fig2-convergence.png`; it may print a matplotlib "cannot be log-scaled" warning, because many median best-c values are 0.

### The model in brief
- **Core.** Quarter core with mirror symmetry: 39 nodes (one node = one assembly, 15.24 cm) on a 7 x 7 grid, nodes whose centre lies within 7 node widths of the core centre (full core 156 assemblies). Control cells are 2 x 2 node blocks (13 in the quarter).
- **Decision variables.** Random keys, one per candidate assembly (64 genes in [0, 1]). The 39 candidates with the smallest keys are loaded, the smallest into the most central position, in a fixed centre-outward position order. The other 25 are not loaded.
- **Inventory.** 10 fresh A (4.2 wt%, 8 Gd rods, 1.30 M$), 10 fresh B (3.6 wt%, 5 Gd rods, 1.10 M$), 6 fresh C (3.2 wt%, no Gd, 0.85 M$), 14 once-burned (10 to 16 GWd/t), 14 twice-burned (21 to 29 GWd/t), 10 thrice-burned (31 to 38 GWd/t); burned assemblies alternate A and B curves.
- **k-inf vs exposure (two-mode linear reactivity).** Poisoned fuel: k-inf rises linearly from k0 to k_peak at the poison burnout exposure E_bo, then falls linearly with slope b. Unpoisoned fuel (C): k-inf = k0 - b E. Cold k-inf = hot k-inf + 0.030 - 0.0003 E.
- **Nodal solve.** One group, 2D coarse-mesh finite difference. Node balance divided by Sigma_a h^2: phi_i + (M^2/h^2) sum_j (phi_i - phi_j) + b_out n_out,i phi_i = (k-inf_i / k) phi_i, with M^2 = D / Sigma_a. Hot: D = 1.30 cm, Sigma_a = 0.0130 /cm (M^2 = 100 cm^2); cold: D = 1.10 cm, Sigma_a = 0.0156 /cm (M^2 = 71 cm^2). Outer boundary: albedo 0.85 through the partial-current condition with a half-node diffusion term (albedo 1 = reflective, 0 = vacuum, Marshak). Symmetry planes: zero current. Power = k-inf x flux, normalized to mean 1 (radial peaking factor, RPF). Solved by the power method (Chebyshev-accelerated in the GA; plain to 1e-10 in `solve_core`).
- **Control rods (hot, critical search).** One cruciform blade per 2 x 2 control cell (13 cells in the quarter; the central cell stands for 4 full-core cells). At each depletion state an all-rods-out (ARO) hot solve gives k-eff ARO; then a critical search finds the rod pattern that holds hot k-eff at k_crit = 1.000 (within 5e-4 dk). Rod sequence: cells ranked by their ARO cell-mean power, hottest first; a sequence position x (0 to 13) rods the floor(x) hottest cells fully and the next one by the fraction x - floor(x). A rodded node's hot k-inf drops by f x 0.16 (f = insertion fraction, standing in for the axial rod depth). The search is a bracketed secant (Illinois regula falsi) on x, at most 8 solves per state, vectorized over the population, warm-started from the previous state. Set in the data file under `control` (a "ceiling" rule is also there, used only in the diagnosis).
- **Depletion.** 7 steps of 2.5 GWd/t core-average exposure (states 0 to 17.5 GWd/t). Each node gains RPF x 2.5 GWd/t per step. RPF is the rodded power shape, and it is the mean of the start-of-step shape and the rodded shape predicted at the end of the step (predictor-corrector).
- **Cycle length.** Core-average exposure where hot ARO k-eff falls to 1.000: the point where the rods can no longer hold the core critical. It is linearly interpolated between states (extrapolated at most 2 steps past the last state; if k-eff never reaches 1.000, extrapolated back from its peak with slope 0.008 per GWd/t). EFPD = exposure x 1000 x 0.18 tHM / 4.6 MWt = 39.1 EFPD per GWd/t. Target 620 EFPD (15.8 GWd/t).
- **Constraints** (worst over every state up to the first state at or past the target exposure, on the rodded power shapes). MFLCPR = 1.38 x RPF x R / 2.70, with R = 1 + 0.08 max(0, 1 - E/12) <= 1.0. MAPRAT = 4.65 kW/ft x 1.40 x RPF / limit(E) <= 1.0, limit 12.0 kW/ft up to 15 GWd/t, then minus 0.09 per GWd/t. Radial peaking RPF <= 1.85. Cold SDM = 1 - k-eff(cold, all rods in except the stuck cell) - R_reac >= 0.010, where rodded nodes have cold k-inf minus 0.16, the stuck cell is the worse of the two cells with the largest first-order worth estimate, and R_reac = max(0, peak hot ARO k-eff within the cycle - BOC hot ARO k-eff).
- **Harness values.** c = max(0, 620 - cycle length) EFPD, c_star = 0, tol = 5 EFPD. cv = (MFLCPR - 1)+ + (MAPRAT - 1)+ + (RPF - 1.85)+/1.85 + (0.010 - SDM)+/0.010. BWR-cost: s = fresh-fuel cost in M$, hv_ref (150 EFPD, 30 M$), hv_ideal (0, 0), weight 0.5 EFPD per M$. BWR-margin: s = max(MFLCPR, MAPRAT) over the cycle, hv_ref (150, 1.0), hv_ideal (0, 0.7), weight 10. s_best_acceptable = NaN for both (not known).

### Simplifications compared with a real BWR core simulator
1. One energy group, 2D radial only; no axial dimension, no axial power or void shape, no thermal-hydraulic feedback (void, Doppler, xenon are folded into fixed hot and cold k-inf values).
2. One node per assembly; no pin-power reconstruction, no assembly discontinuity factors, no nodal expansion method (plain coarse-mesh finite difference).
3. Lattice physics replaced by a two-mode linear reactivity line per fuel type; no history effects (void, control), no spectral interaction between neighbours, no isotopic depletion.
4. The same Sigma_a and D in every node; only k-inf (so nu-Sigma_f) varies.
5. Reflector replaced by a single albedo on each outer face; corner nodes leak through two faces.
6. Quarter-core mirror symmetry; one stuck rod is therefore a symmetric set of four stuck rods (conservative), and the central 2 x 2 cell of the quarter is four cells of the full core.
7. Control rods by a simple rule, not a designed rod pattern: hot rods in 2 x 2 cells, hottest ARO cell first, inserted until k-eff = 1.000 at each state; the rule is re-applied at each 2.5 GWd/t state (no notch-by-notch moves, no sequence exchanges, no Haling target, no operator or thermal-margin-driven rod choices). Rod depth is a fraction of one node's k-inf worth (0.16 dk-inf, the same hot and cold); no axial shape, no rod-history (spectral) effect on the rodded fuel, no blade depletion. Rodded depletion is a two-point predictor-corrector per step. The rods do not change the cycle length rule (ARO k-eff), and the cold shutdown margin still uses its own all-rods-in calculation.
8. Cycle length from the all-rods-out k-eff crossing a fixed target eigenvalue; no eigenvalue bias curve or coastdown. Thermal limits are counted up to the target exposure even when a pattern's cycle ends earlier (its later states are subcritical ARO states).
9. MFLCPR from a constant critical power at unit RPF times an exposure-dependent R-factor; no critical-power correlation, no flow or axial shape dependence; MAPLHGR from RPF times a fixed axial peak; one limit curve for all fuel types.
10. Shutdown margin at BOC only, with R taken from the hot all-rods-out k-eff rise (Gd burnout, on the rodded depletion); stuck rod chosen from a first-order worth estimate (two candidates solved).
11. Fresh-fuel cost is a per-assembly price; no back-end, carrying or discharge costs; burned fuel is free.
12. All data are made up (see `calcs/make_data.py`); the operating point was tuned so that limits bind (section 4).

## 4. Shortcuts and limitations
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

## 5. Calculations index
- `calcs/make_data.py`: what made-up data does the toy use, and why each value.
- `calcs/s1_timing.py`: does one SSGA run on BWR-cost at the harness defaults (population 100, 200 generations) finish in 60 s on one core?
- `calcs/s3_trends.py`: does the solver pass the sanity cases (uniform reflective k-eff = k-inf, flat flux; albedo or vacuum boundary gives lower k-eff and centre-peaked flux), and do the surrogates move in the expected directions on hand-built patterns (fresh for thrice-burned, clustering, periphery, reactive assemblies in one control cell)?
- `calcs/s3b_cluster_diagnosis.py`: with the control rods, does clustering four fresh assemblies raise the core's peak RPF, MFLCPR and MAPRAT on the checker's round-1 pairs (built its way), my own pairs and blocks, and broader samples; how do nearby rod settings compare; and does the cycle peak still sit at the start of the cycle?
- `calcs/s4_s5_constraints_and_conflict.py`: what share of 2,000 random patterns violates each constraint; does each algorithm find a feasible pattern with c = 0; how many distinct non-dominated (cycle length, cost) points are there; does the cheapest feasible pattern meet the target?
- `src/run_bwr_benchmark.py` (run, then analyze): how do the ten algorithms compare on both instances over 20 seeds (`out/bench/results.md`)?
## 6. dev-team seed
### Purpose
Pete's mission: "construct some surrogate models that are computationally cheap but give at least the flavor we need to see the operation of our new GA approach" for BWR fuel-loading optimization, using a two-mode linear reactivity model feeding a 2D one-group nodal diffusion solve. PoC verdict: partly works (six of seven core items pass; the fresh-fuel clustering trend is not robust).
### Success criteria
The success test in `mission.md`: S1 cheap (one SSGA run at 100 x 200 in 60 s or less), S2 plugs into the unchanged harness, S3 plausible physics trends (a to d), S3b the specified two-mode linear reactivity model and one-group 2D nodal solve with its sanity cases, S4 constraints bind but can be met, S5 cycle length and fresh-fuel cost conflict, S6 the benchmark runs; secondary S7 to S9.
### Candidate acceptance criteria
- One per core check in `check/round-2/plan.txt` (C1 to C6, including C3b-1 to C3b-3 and C3e for the clustering trend).
- Replace the hottest-first rod rule with a designed rod pattern, and make the clustering trend hold on the Checker's pairs and on at least 90 % of broad samples.
- Solve every control cell as the stuck rod in the shutdown-margin calculation.
- Check k_peak = k0 for unpoisoned fuel types in the data check.
- Warn when the power iteration or the critical search hits its cap.
- Run the benchmark at 31 or more seeds.
- Move toward real operating points (CPR0 near 2.05, about 5.9 kW/ft, a tighter peaking limit) once the core is larger and flatter.
### Out of scope
Nothing was dropped by the user.
### Constraints
Python with numpy, scipy and matplotlib (`src/requirements.txt`); the SSGA and baselines stay unchanged; results reproducible by seed; physics flavor plausible to a BWR core designer, with simplifications stated.
### Open questions
- Is the clustering trend better judged on the fresh assemblies' own peak in a core this small?
- Is the loosened operating point (CPR0 2.70, 4.65 kW/ft, RPF limit 1.85) acceptable for the GA study, or should the core grow first?
- The SSGA did not beat the plain GA or the Pareto baseline on the nice-to-have here; which instance settings (target, tolerance, nice-to-have) would show its intended behavior best?
