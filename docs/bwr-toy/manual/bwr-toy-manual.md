---
title: "Toy Boiling Water Reactor Core-Loading Model"
subtitle: "Theory, Verification and User Guide"
date: "November 30, 2026"
---

# 1. Summary

The purpose of the current work is to document the toy boiling water reactor (BWR) core-loading model in `ssga/bwr_toy.py`.  This document gives the physics the model represents, shows how to use it as a test problem for the sexual-selection genetic algorithm (SSGA) and the other algorithms in the repository, and states where its answers can and cannot be trusted.  The model is a computationally cheap surrogate of BWR reload design.  It gives the flavor of the real problem, with a critical requirement (cycle length), hard operating limits and a nice-to-have (fresh-fuel cost or thermal margin) that conflict, at a cost of approximately 15 s for one complete SSGA run.

The developers built the model as a chain of simple physics models.  A two-mode linear reactivity model gives the hot infinite multiplication factor (i.e., k-inf) of each assembly as a function of exposure, with the burnable poison suppressing reactivity early in life and then burning out.  A two-dimensional (2D), one-group, coarse-mesh nodal diffusion solution gives the core effective multiplication factor (i.e., k-eff) and the radial flux and power.  At each depletion state, a critical search inserts control rods, hottest control cell first, until the hot core is critical, and the rodded power shape drives the depletion and the thermal limits.  Simple correlations then give the minimum fraction of limiting critical power ratio (MFLCPR), the maximum average planar linear heat generation rate ratio (MAPRAT), the radial peaking factor (RPF) and the cold shutdown margin (SDM) with a stuck rod.

The nodal solver matches an independent dense eigenvalue solution to within 6 × 10⁻¹² in k-eff, and all 23 unit tests in the repository pass.  An independent check confirmed six of the seven core requirements of the model.  However, one expected physics trend is not robust: clustering fresh assemblies does not reliably raise the core-wide peaking in this small toy core, because the position of the fresh fuel and the rod history matter more to the core-wide peak than the clustering itself.  The operating limits are also looser than in a real large BWR (a critical power ratio at unit peaking, CPR0, of 2.70; an average linear heat generation rate of 4.65 kW/ft; and an RPF limit of 1.85), because a small core of 156 assemblies has a strongly center-peaked flux.  Therefore, while the model is a toy whose numbers are not plant numbers, it is a fair test bed for the SSGA on a problem with realistic conflicting objectives, with those limitations stated.

The rest of this document describes the role of the model (Section 2), its structure (Section 3) and theory (Section 4), its input data (Section 5), its code interface and outputs (Section 6), and how it plugs into the genetic algorithm (GA) harness (Section 7).  Section 8 gives the verification results, Section 9 works through an example loading pattern, Section 10 summarizes the benchmark results, and Sections 11 to 13 cover the limitations, how to reproduce the results and future work.

# 2. Background and Role of the Model

The SSGA separates two kinds of merit.  Fitness scores the critical requirements and alone decides survival and elitism.  "Attractiveness" scores a nice-to-have performance indicator and decides which mates the fittest individuals preferentially breed with.  The earlier benchmark used analytic test functions, and the developers needed a problem closer to the target application, BWR fuel-loading optimization, in which the objectives conflict in a physically meaningful way.

In BWR reload design, the designer chooses which assemblies to load from a candidate inventory and where to place them.  The loading pattern must reach a target cycle length, must meet the thermal limits and the shutdown margin at every point in the cycle, and should do so at low cost or with large thermal margin.  These goals conflict: every additional fresh assembly buys cycle length but costs money, and placing reactive fuel in the high-importance center of the core raises both the cycle length and the power peaking.  The toy model keeps that structure and replaces each expensive piece of a real core simulator with the simplest model that still gives the right trend.

The developers built the model under four constraints.  The model must be cheap enough to run thousands of evaluations per GA run, and it must plug into the existing harness with no change to the algorithms.  Its physics must be grounded in the linear reactivity model and a nodal diffusion solution, rather than in an arbitrary analytic function, and every simplification must be stated.

# 3. Model Overview

One evaluation takes a population of candidate loading patterns, encoded as random keys, and returns the critical criterion, the nice-to-have and the constraint violation for each.  The whole calculation is vectorized over the population, so that one call evaluates every individual of a generation at once.  Table 1 lists the steps.

Table: **Table 1.**  Steps of one evaluation of the toy model.

| Step | What the model does | Code |
|--|--------------|--------|
| 1 | Decode the random keys into a loading pattern (which 39 of the 64 candidates are loaded, and where) | `ToyBWR.decode` |
| 2 | Compute the nodal hot k-inf from the fuel type and exposure (two-mode linear reactivity) | `kinf_two_mode`, `ToyBWR.kinf_hot` |
| 3 | Solve the hot all-rods-out (ARO) core for k-eff and flux (one-group nodal diffusion) | `power_iteration` |
| 4 | Insert rods, hottest control cell first, until hot k-eff is 1.000 (critical search) | `ToyBWR.critical_search` |
| 5 | Evaluate MFLCPR, MAPRAT and RPF on the rodded power shape | `ToyBWR.evaluate_patterns` |
| 6 | Deplete each node by its rodded power (predictor-corrector) and repeat steps 2 to 5 for seven steps | `ToyBWR.evaluate_patterns` |
| 7 | Find the cycle length where the ARO k-eff falls to 1.000 | `ToyBWR._cycle_length` |
| 8 | Solve the cold core with all rods in except a stuck cell for the SDM | `ToyBWR.evaluate_patterns` |
| 9 | Form the critical criterion, the nice-to-have and the normalized constraint violations | `_f_cost`, `_f_margin` |

The standalone function `solve_core` exposes the nodal solution of step 3 for any 2D k-inf map, so it can be used and tested outside the GA.

# 4. Theory

## 4.1 Geometry and Inventory

The toy core is a quarter core with mirror symmetry along row 0 and column 0.  Each node represents one assembly, 15.24 cm wide.  The 39 fuel nodes are the positions of a 7 × 7 grid whose centers lie within 7 node widths of the core center, which corresponds to a full core of 156 assemblies.  Control cells are 2 × 2 blocks of nodes around one cruciform blade, which gives 13 cells in the quarter; cells cut by the symmetry planes or the core edge hold fewer than four nodes.  Figure 1 shows the layout, the fixed loading order and the control cells.

![](figures/fig-geometry.png){width=52%}

**Figure 1.**  Quarter-core layout.  The number in each node is its place in the fixed center-outward loading order (1 = the most central position), and the shading alternates between adjacent 2 × 2 control cells.

The candidate inventory holds 64 assemblies, more than the 39 positions, so that a loading pattern decides both which assemblies are loaded and where they go (Table 2).  All data are made up.  The developers chose them to lie in a plausible range for a BWR and then tuned the operating point and the cycle-length target so that the constraints bind.

Table: **Table 2.**  Candidate inventory.

| Batch | Count | Fuel type and exposure | Price |
|---|---|---|---|
| Fresh A | 10 | 4.2 wt% U-235, 8 Gd rods | 1.30 M$ |
| Fresh B | 10 | 3.6 wt% U-235, 5 Gd rods | 1.10 M$ |
| Fresh C | 6 | 3.2 wt% U-235, no Gd | 0.85 M$ |
| Once-burned | 14 | 10 to 16 GWd/t | — |
| Twice-burned | 14 | 21 to 29 GWd/t | — |
| Thrice-burned | 10 | 31 to 38 GWd/t | — |

## 4.2 Random-Key Encoding

The harness has only real-coded operators (simulated binary crossover and polynomial mutation), so the developers encoded the loading pattern with "random keys" (i.e., one real gene $x_m \in [0, 1]$ per candidate assembly $m$, decoded by sorting).  The decoder sorts the 64 keys in ascending order, loads the 39 candidates with the smallest keys and places them in the fixed center-outward order of Figure 1: the candidate with the smallest key goes to position 1, the next to position 2, and so on.  The remaining 25 candidates are not loaded.  Positions at the same radius are ordered by row and then by column.

Every key vector therefore decodes to a valid pattern, with no repair step and no duplicate assemblies, and every algorithm in the harness can run on the problem without change.  The function `encode` inverts the decoding: it returns one key vector that decodes to a given pattern, which is useful for seeding a population or testing a hand-built pattern.

## 4.3 Two-Mode Linear Reactivity Model

The linear reactivity model represents the hot k-inf of a lattice as a straight line in exposure.  For fuel with gadolinium burnable poison, a single line is a poor fit early in life, because the poison suppresses reactivity at first and k-inf rises as the poison burns out.  Therefore, the developers used a two-mode form, in which k-inf rises linearly from $k_0$ at zero exposure to $k_{peak}$ at the poison burnout exposure $E_{bo}$, and then falls linearly with slope $b$:

$$
k_\infty^{hot}(E) =
\begin{cases}
k_0 + \dfrac{k_{peak} - k_0}{E_{bo}}\,E, & E \le E_{bo} \\[2ex]
k_{peak} - b\,(E - E_{bo}), & E > E_{bo}
\end{cases}
\tag{1}
$$

where $E$ is the assembly exposure in GWd/t.  For fuel without poison, $E_{bo} = 0$ and $k_{peak} = k_0$, and Equation 1 reduces to the single line $k_\infty^{hot} = k_0 - bE$.  The cold k-inf adds a cold swing that shrinks slowly with exposure:

$$
k_\infty^{cold}(E) = k_\infty^{hot}(E) + s_0 - s_1 E
\tag{2}
$$

with $s_0 = 0.030$ and $s_1 = 0.0003$ per GWd/t for all three fuel types.  Table 3 gives the parameters, and the left panel of Figure 2 shows the three lines.

Table: **Table 3.**  Two-mode linear reactivity parameters.

| Type | $k_0$ | $E_{bo}$ (GWd/t) | $k_{peak}$ | $b$ (per GWd/t) |
|---|---|---|---|---|
| A | 1.06 | 11.0 | 1.20 | 0.0085 |
| B | 1.09 | 8.0 | 1.165 | 0.009 |
| C | 1.15 | 0 (no poison) | 1.15 | 0.0095 |

![](../figures/fig-kinf-and-power.png){width=92%}

**Figure 2.**  Two-mode linear reactivity model (left) and the rodded beginning-of-cycle (BOC) radial power distribution of a base loading pattern in the quarter core (right; row and column 0 lie on the symmetry planes).

## 4.4 Two-Dimensional One-Group Nodal Diffusion

The core k-eff and the radial flux come from a one-group, 2D, coarse-mesh finite-difference diffusion solution with one node per assembly.  Every node has the same diffusion coefficient $D$ and absorption cross section $\Sigma_a$; only k-inf varies from node to node, so the production term $\nu\Sigma_f$ of node $i$ is $k_{\infty,i}\Sigma_a$.  The neutron balance in node $i$, divided by $\Sigma_a h^2$, is

$$
\phi_i + \frac{M^2}{h^2}\sum_{j \in N(i)} (\phi_i - \phi_j) + \beta_{out}\, n_{out,i}\, \phi_i = \frac{k_{\infty,i}}{k}\,\phi_i
\tag{3}
$$

where $\phi_i$ is the flux in node $i$, $N(i)$ is the set of fuel nodes that share a face with node $i$, $M^2 = D/\Sigma_a$ is the migration area and $h$ is the node width.  In the leakage term, $n_{out,i}$ is the number of faces of node $i$ on the outer core boundary and $\beta_{out}$ is the normalized leakage coefficient of one outer face, and $k$ on the right-hand side is the eigenvalue (i.e., k-eff).  Faces on the symmetry planes carry zero net current and add no term.

The outer boundary replaces the reflector with an albedo $\alpha$ (i.e., the ratio of the partial current returning into the core to the partial current leaving it).  The net current through the surface is then $J = \gamma\,\phi_s$, with $\gamma = (1 - \alpha)/[2(1 + \alpha)]$ and $\phi_s$ the surface flux.  The developers coupled this to a half-node diffusion term from the node center to the surface, $J = (2D/h)(\phi_i - \phi_s)$.  Eliminating $\phi_s$ gives

$$
\beta_{out} = \frac{1}{\Sigma_a h}\,\frac{d\,\gamma}{d + \gamma}, \qquad d = \frac{2D}{h}
\tag{4}
$$

An albedo of 1 is a reflective boundary ($\beta_{out} = 0$), and an albedo of 0 is a vacuum (Marshak) boundary.  Table 4 gives the hot and cold parameters.  With the hot values, $M^2/h^2 = 0.431$ and $\beta_{out} = 0.165$.

Table: **Table 4.**  One-group diffusion parameters.

| Parameter | Hot | Cold |
|---|---|---|
| Diffusion coefficient $D$ | 1.30 cm | 1.10 cm |
| Absorption cross section $\Sigma_a$ | 0.0130 /cm | 0.0156 /cm |
| Migration area $M^2$ | 100 cm² | 71 cm² |
| Outer-boundary albedo $\alpha$ | 0.85 | 0.85 |
| Node width $h$ | 15.24 cm | 15.24 cm |

In matrix form, Equation 3 is $\mathbf{A}\boldsymbol{\phi} = k^{-1}\,\mathrm{diag}(\mathbf{k}_\infty)\,\boldsymbol{\phi}$, where the loss matrix $\mathbf{A}$ is symmetric and depends only on the geometry and the diffusion parameters.  The model builds $\mathbf{A}$ once for the hot core and once for the cold core and stores its inverse, so that each power iteration is one small matrix product:

$$
\boldsymbol{\phi}^{(n+1)} \propto \mathbf{A}^{-1}\,\mathrm{diag}(\mathbf{k}_\infty)\,\boldsymbol{\phi}^{(n)}, \qquad k = \frac{\sum_i \left[\mathbf{A}^{-1}\mathrm{diag}(\mathbf{k}_\infty)\boldsymbol{\phi}\right]_i}{\sum_i \phi_i}
\tag{5}
$$

The iteration stops when the largest change of the mean-1 flux between two iterations falls below the tolerance.  Inside the GA, the model accelerates the power method with Chebyshev semi-iteration, which assumes that the dominance ratio of every loading pattern lies below an upper bound $\beta$.  The model sets $\beta$ to the dominance ratio of a uniform core plus a margin of 0.03 (0.934 hot and 0.957 cold), capped at 0.995, and warm-starts each solve from the flux of the previous one.  The unit tests confirm that the accelerated and plain power methods agree to within 10⁻⁶ in k-eff (Section 8.1).

The relative power in node $i$ is $p_i = k_{\infty,i}\,\phi_i$, normalized to a mean of 1 over the fuel nodes, and the RPF is the largest $p_i$.  This follows from the uniform $\Sigma_a$: the fission rate is proportional to $\nu\Sigma_f\phi$, and $\nu\Sigma_f$ is proportional to k-inf.

## 4.5 Control Rods and the Critical Search

A real BWR holds the core critical during the cycle with control rods and shapes the power with the rod pattern.  The toy model represents this with a hottest-first critical search at each depletion state.  The model first solves the hot core with all rods out.  It then ranks the 13 control cells by their mean ARO power, hottest first, and inserts rods in that order.  A single sequence position $x \in [0, 13]$ sets the insertion fraction $f_c$ of every cell $c$:

$$
f_c = \min\!\left[1, \max(0,\; x - r_c)\right]
\tag{6}
$$

where $r_c$ is the rank of cell $c$ (0 for the hottest).  For example, $x = 2.4$ fully inserts the two hottest cells and inserts the third to 40 percent.  The fraction is an axial-average stand-in for the rod depth.  A rodded node loses $W f_c$ in hot k-inf, with a rod worth $W = 0.16$:

$$
k_{\infty,i}^{rod} = k_{\infty,i}^{hot} - W f_{c(i)}
\tag{7}
$$

The search finds the $x$ at which the rodded hot k-eff equals the critical eigenvalue $k_{crit} = 1.000$, within 5 × 10⁻⁴, using a bracketed secant method (regula falsi, Illinois variant) with at most eight iterations.  Before a bracket exists, the search extrapolates along the line through the ARO point and the last iterate.  It starts from the previous state's $x$, and patterns whose ARO k-eff is already at or below $k_{crit}$ get no rods.  The ranking is fixed at the ARO shape of each state, so the same cell order applies throughout one search.

The data file also offers a "ceiling" mode, in which every cell whose ARO power exceeds a power ceiling is rodded in proportion to its excess.  The shipped setting is the sequence mode described above.

## 4.6 Depletion

The depletion runs seven steps of $\Delta E = 2.5$ GWd/t of core-average exposure, which gives eight states from 0 to 17.5 GWd/t.  Each node gains exposure in proportion to its rodded relative power.  To account for the change in the power shape over a step, the model uses a predictor-corrector: it first predicts the end-of-step exposures with the start-of-step shape $p_i^{(s)}$, solves the predicted end-of-step state (including its own critical search) for the shape $\tilde p_i^{(s+1)}$, and then depletes with the mean of the two:

$$
E_i^{(s+1)} = E_i^{(s)} + \tfrac{1}{2}\left[p_i^{(s)} + \tilde p_i^{(s+1)}\right]\Delta E
\tag{8}
$$

Because the rodded shape drives the depletion, a node that is rodded early burns slowly and peaks later in the cycle (i.e., a "rod shadow" effect), as in a real core.

## 4.7 Cycle Length

The cycle ends where the hot ARO k-eff falls to the target eigenvalue $k_{target} = 1.000$, because the rods can then no longer hold the core critical.  The model finds the last state $s$ with $k^{(s)} \ge k_{target}$ and interpolates linearly to the next state:

$$
L = s\,\Delta E + \Delta E\,\frac{k^{(s)} - k_{target}}{k^{(s)} - k^{(s+1)}}
\tag{9}
$$

If k-eff is still above the target at the last state, the model extrapolates with the last slope (bounded to be at least 10⁻⁴ per GWd/t downward), by at most two further steps.  If k-eff never reaches the target, the model extrapolates back from the peak k-eff with the linear-reactivity slope of 0.008 per GWd/t, which can give a negative length; this keeps a gradient in the critical criterion for poor patterns.  The cycle length in effective full-power days (EFPD) is

$$
L_{EFPD} = L \times \frac{1000\,m_{HM}}{P_{assy}} = 39.13\,L
\tag{10}
$$

with an assembly mass $m_{HM}$ of 0.18 tHM and an assembly power $P_{assy}$ of 4.6 MWt.  The target is 620 EFPD, or 15.84 GWd/t.

## 4.8 Thermal Limits

The model evaluates each thermal limit as the worst value over the depletion states up to and including the first state at or past the target exposure, on the rodded power shapes.  With the shipped data, that is all eight states.

The MFLCPR uses a constant critical power ratio at unit peaking, scaled by the nodal power and by an exposure-dependent R-factor that penalizes fresh fuel:

$$
\mathrm{MFLCPR} = \max_{s,\,i}\;\frac{\mathrm{OLMCPR}\; p_i^{(s)}\, R_i^{(s)}}{\mathrm{CPR}_0}, \qquad R_i = 1 + 0.08\,\max\!\left(0,\; 1 - \frac{E_i}{12}\right)
\tag{11}
$$

with an operating limit minimum critical power ratio (OLMCPR) of 1.38 and $\mathrm{CPR}_0 = 2.70$.  The MAPRAT compares the nodal average planar linear heat generation rate (APLHGR), formed from the core-average linear heat generation rate (LHGR) and a fixed axial peak, with a limit curve that is flat to 15 GWd/t and then falls:

$$
\begin{aligned}
\mathrm{MAPRAT} &= \max_{s,\,i}\;\frac{4.65 \times 1.40 \times p_i^{(s)}}{\mathrm{MAPLHGR}(E_i^{(s)})} \\
\mathrm{MAPLHGR}(E) &= 12.0 - 0.09\,\max(0,\; E - 15)\ \text{kW/ft}
\end{aligned}
\tag{12}
$$

The RPF limit is $\max_{s,i} p_i^{(s)} \le 1.85$.

## 4.9 Cold Shutdown Margin

The cold SDM is evaluated at BOC with all rods inserted except the rods of one stuck control cell.  Every rodded node loses 0.16 in cold k-inf, and the stuck cell keeps its unrodded cold k-inf.  To avoid a cold solve for every cell, the model scores each cell by a first-order worth estimate, the sum over its nodes of $k_\infty^{cold}\,\phi_0^2$, where $\phi_0$ is the flux of a uniform cold core, and solves only the two highest-scoring cells.  The stuck-rod k-eff $k_{stuck}$ is the larger of the two results.

The model then subtracts the reactivity rise over the cycle, $R$, which is the rise of the hot ARO k-eff above its BOC value as the gadolinium burns out:

$$
\mathrm{SDM} = 1 - k_{stuck} - R, \qquad R = \max\!\left(0,\; \max_s k^{(s)} - k^{(0)}\right)
\tag{13}
$$

The limit is SDM ≥ 0.010 Δk.  Because the quarter core is mirror-symmetric, one stuck cell represents a symmetric set of up to four stuck rods in the full core, which is conservative.

## 4.10 Criteria, Constraints and Instances

The critical criterion is the cycle-length shortfall below the target,

$$
c = \max(0,\; 620 - L_{EFPD})\ \text{EFPD}
\tag{14}
$$

with a known optimum of $c^\ast = 0$ and a tolerance of 5 EFPD that defines an acceptable pattern.  The constraint violation passed to the harness is the sum of the four normalized violations:

$$
\begin{aligned}
cv = {} & \max(0,\,\mathrm{MFLCPR} - 1) + \max(0,\,\mathrm{MAPRAT} - 1) \\
& + \frac{\max(0,\,\mathrm{RPF}_{\max} - 1.85)}{1.85} + \frac{\max(0,\,0.010 - \mathrm{SDM})}{0.010}
\end{aligned}
\tag{15}
$$

The developers set up two instances that differ only in the nice-to-have $s$:

- **BWR-cost:** $s$ is the fresh-fuel cost in M$, the sum of the prices of the loaded fresh assemblies (burned fuel is free);
- **BWR-margin:** $s$ is the worst thermal-limit ratio over the cycle, $\max(\mathrm{MFLCPR}, \mathrm{MAPRAT})$.

In the SSGA, $c$ and $cv$ set fitness and $s$ sets attractiveness.

# 5. Input Data

All model data live in one JSON file, `ssga/data/bwr_toy_data.json`, with the units in the key names.  The constructor `ToyBWR(path)` reads the file and checks it.  The inventory must hold at least as many candidates as positions; every limit and fuel-type field must be a finite number; $k_0$ and $k_{peak}$ must be positive and $E_{bo}$ non-negative; candidate exposures must lie in 0 to 70 GWd/t; the control fields must be valid; and no k-inf line may go non-positive within the exposure range of a cycle.  An inconsistent file raises a `ValueError` with the reason.  Table 5 lists the sections.

Table: **Table 5.**  Sections of the data file.

| Section | Keys (shipped values) |
|----|----------------|
| `geometry` | `quarter_grid` 7, `core_radius_nodes` 7.0, `node_width_cm` 15.24, `control_cell` 2 |
| `diffusion` | `hot` and `cold`, each with `D_cm`, `sigma_a_per_cm` and `albedo` (Table 4) |
| `fuel_types` | `A`, `B`, `C`, each with `label`, `k0`, `E_bo`, `k_peak`, `b`, `cold_swing0` 0.03, `cold_swing_slope` 0.0003 and `cost_Musd` (Tables 2 and 3) |
| `cycle` | `assembly_power_MWt` 4.6, `assembly_mass_tHM` 0.18, `dE_step_GWd_t` 2.5, `n_steps` 7, `k_target` 1.0, `target_EFPD` 620.0, `linear_slope_dk_per_GWd_t` 0.008 |
| `limits` | `OLMCPR` 1.38, `CPR0` 2.7, `Rfac_fresh_extra` 0.08, `Rfac_E_scale` 12.0, `avg_LHGR_kW_ft` 4.65, `axial_peak` 1.4, `MAPLHGR_flat_kW_ft` 12.0, `MAPLHGR_knee_GWd_t` 15.0, `MAPLHGR_slope` 0.09, `RPF_max` 1.85, `SDM_min` 0.01, `rod_worth_dk_inf` 0.16 (cold) |
| `control` | `enabled` true, `mode` "sequence", `ceiling_width` 0.4, `k_crit` 1.0, `rod_worth_hot_dk_inf` 0.16, `search_tol_dk` 0.0005, `max_iter` 8, `x_guess` 1.5, `pc` true (predictor-corrector) |
| `inventory` | 64 entries, each with `id`, `type`, `batch` and BOC `exposure` |

The operating point in `limits` is looser than in a real large BWR.  With realistic values (a CPR0 of 2.05, 5.94 kW/ft and an RPF limit of 1.42), no random pattern was feasible, because the RPF of a uniform core of this size is already 1.65.  Therefore, the developers loosened the limits to CPR0 = 2.70, 4.65 kW/ft and an RPF limit of 1.85, so that the constraints bind but can be met.  With these limits, 91.2 percent of 2,000 random patterns violate at least one constraint, and the GA finds feasible patterns that meet the target.

# 6. Code Interface and Outputs

## 6.1 Functions and Classes

Table 6 lists the public entry points of `ssga/bwr_toy.py`.

Table: **Table 6.**  Public entry points.

| Name | Inputs | Returns |
|--------|--------|--------|
| `BWR_PROBLEMS` | — | `{"BWR-cost": Problem, "BWR-margin": Problem}`, the two harness instances |
| `register()` | — | adds both instances to `ssga.PROBLEMS` and returns it |
| `solve_core(kinf_map, params, tol=1e-10)` | 2D map (nx, ny) of nodal k-inf, NaN outside the fuel, or a 3D stack (P, nx, ny); `params` with `D`, `sigma_a`, `h`, `albedo`, `symmetry` ("quarter" or "none") | `(keff, flux_map, power_map)`; flux and power have a mean of 1 over the fuel and NaN outside it; `keff` is a float for a 2D input and a (P,) array for a 3D input |
| `kinf_two_mode(E, k0, E_bo, k_peak, b)` | exposure and parameters, broadcastable arrays | hot k-inf from Equation 1 |
| `model()` | — | the shared `ToyBWR` instance, built once per process |
| `ToyBWR(path)` | data file path | the model, with operators and tables precomputed |
| `ToyBWR.decode(keys)` | (P, 64) keys | (P, 39) candidate ids per position |
| `ToyBWR.encode(pattern)` | (39,) candidate ids | (64,) keys that decode to the pattern |
| `ToyBWR.evaluate_patterns(pat)` | (P, 39) loading patterns | dictionary of results (Table 7) |
| `main(argv)` | command-line arguments | prints one line per pattern; exit code 0 on success, 2 on bad input |

The lower-level functions `build_operator`, `power_iteration`, `ToyBWR.critical_search` and `ToyBWR.state_solve` are documented in their docstrings.

## 6.2 Results of `evaluate_patterns`

Table 7 lists the keys of the dictionary that `evaluate_patterns` returns, for a population of P patterns and S = 7 depletion steps.

Table: **Table 7.**  Outputs of `evaluate_patterns`.

| Key | Shape | Meaning |
|------|----|------------|
| `keff` | (P, S+1) | hot ARO k-eff at each state |
| `keff_rod` | (P, S+1) | rodded hot k-eff at each state (1.000 within the search tolerance when rods are needed) |
| `rod_x` | (P, S+1) | rod-sequence position $x$ (number of fully rodded cells, fractional) |
| `L_efpd` | (P,) | cycle length in EFPD |
| `shortfall` | (P,) | critical criterion $c$ (Equation 14) |
| `mflcpr`, `maprat`, `rpf_max` | (P,) | worst MFLCPR, MAPRAT and RPF over the states (Equations 11 and 12) |
| `sdm`, `R`, `k_stuck` | (P,) | cold SDM, reactivity rise and stuck-rod k-eff (Equation 13) |
| `cost`, `n_fresh` | (P,) | fresh-fuel cost in M$ and number of fresh assemblies loaded |
| `violations` | (P, 4) | normalized violations of MFLCPR, MAPRAT, RPF and SDM |
| `cv` | (P,) | sum of the violations (Equation 15) |
| `rpf_boc` | (P, 39) | BOC ARO power shape |
| `rpf_states` | (P, S+1, 39) | rodded power shape at each state |

## 6.3 Command Line

The module also runs from the command line and prints one line per pattern, with the cycle length, shortfall, number of fresh assemblies, cost, MFLCPR, MAPRAT, RPF, SDM and constraint violation:

```
python -m ssga.bwr_toy --random 5 [--seed 0]
python -m ssga.bwr_toy --keys patterns.csv [--data ssga/data/bwr_toy_data.json]
```

A key file holds one key vector per row, with 64 comma-separated values in [0, 1].  The program rejects a file with the wrong number of values, values outside [0, 1] or non-numeric entries, and returns exit code 2 with the reason.

# 7. Integration with the Genetic Algorithm Harness

Each instance is an `ssga.Problem`, the same class that the analytic test problems use, so the toy model needs no change to the algorithms.  Table 8 lists the fields the developers set.

Table: **Table 8.**  Problem fields of the two instances.

| Field | BWR-cost | BWR-margin | Role in the harness |
|---|---|---|---|
| `lower`, `upper` | 0 and 1 for each of the 64 genes | same | bounds of the real-coded genes (random keys) |
| `func` | `_f_cost` | `_f_margin` | returns $(c, s, cv)$ for a (P, 64) array |
| `c_star`, `tol` | 0, 5 EFPD | 0, 5 EFPD | an acceptable pattern has $cv = 0$ and $c \le 5$ |
| `hv_ref`, `hv_ideal` | (150, 30), (0, 0) | (150, 1.0), (0, 0.7) | hypervolume reference and ideal points |
| `weight` | 0.5 | 10.0 | weight on $s$ in the weighted-sum baseline |

The developers made the model fit the harness in three ways.  First, the random-key encoding turns a permutation problem into a box-bounded real problem.  Second, `evaluate_patterns` is vectorized over the population, so that one call evaluates a generation.  Third, the model is built once per process by `model()`, and `register()` adds the instances to the harness registry at import time, so that the worker processes of the parallel benchmark see them too.

A single run uses the harness's `run` function:

```python
from ssga.bwr_toy import BWR_PROBLEMS
from ssga.algorithms import run

summary, trace, (X, c, s, cv) = run(BWR_PROBLEMS["BWR-cost"], "SSGA", seed=0)
```

The full benchmark uses the unchanged benchmark scripts through the wrapper `benchmarks/run_bwr_benchmark.py` (Section 12).  With the harness defaults (a population of 100 over 200 generations, with 5 elites kept, which gives 19,100 evaluations), one SSGA run takes 13.8 to 17.3 s on one processor core.

# 8. Verification

## 8.1 Unit Tests

The file `tests/test_bwr_toy.py` holds 11 unit tests of the model, and `tests/test_ssga.py` holds 12 tests of the algorithms.  All 23 pass (`python -m pytest -q tests`, 3.5 s).  The model tests confirm the following:

1. Poisoned fuel follows two linear segments, rising and then falling, with the peak exactly at $E_{bo}$, and unpoisoned fuel follows one falling line.
2. A uniform core with reflective boundaries gives k-eff equal to k-inf within 10⁻⁶ and a flat flux, for both the quarter core and a full square with no symmetry.
3. An albedo or vacuum boundary gives k-eff below k-inf and a flux that peaks at the core center.
4. A batch of maps gives the same answers as solving each map alone.
5. The Chebyshev-accelerated solver agrees with the plain power method within 10⁻⁶ in k-eff.
6. Decoded patterns load distinct candidates, and `encode` inverts `decode`.
7. Each instance returns finite $(c, s, cv)$ with $c \ge 0$ and $cv \ge 0$.
8. The rod fraction of Equation 6 fully rods the two hottest cells and 40 percent of the third at $x = 2.4$.
9. The critical search holds hot k-eff at $k_{crit}$ within the tolerance, and `solve_core` on the rodded k-inf map gives the same k-eff and power.
10. With control disabled, the shapes used for the limits are the ARO shapes.

## 8.2 Independent Check

The developers ran the model build as a proof of concept, in which one agent built the model and a second agent, which did not build it, planned its checks from the requirements, reran everything from the instructions alone in a fresh copy and set the verdict by a fixed rule.  The check ran twice; the second round followed a repair that added the control-rod treatment.  Table 9 summarizes the second round.

Table: **Table 9.**  Results of the independent check (round 2).

| Requirement | Result | Outcome |
|----------|----------|---|
| Cheap: one SSGA run at 100 × 200 in 60 s or less on one core | 13.8 to 17.3 s | pass |
| Plugs in: all ten algorithms run, with no change to the algorithms | all ten ran; algorithm files unchanged | pass |
| Physics trends: fresh fuel in place of thrice-burned fuel raises cycle length; fresh fuel on the periphery lowers it; reactive fuel in one control cell worsens the cold SDM | 10 of 10, 5 of 5 and 3 of 3 cases | pass |
| Physics trend: clustering fresh assemblies raises peaking and worsens MFLCPR and MAPRAT | 6 of 6 cases with four fresh assemblies; 1 of 2 cases with eight | fail |
| Two-mode reactivity model and nodal solution | see below | pass |
| Constraints bind but can be met | 91.2% of 2,000 random patterns infeasible; feasible patterns that meet the target found | pass |
| Objectives conflict | 18 non-dominated (cycle length, cost) points; the cheapest feasible pattern (11.05 M$) reaches only 341.6 EFPD | pass |
| Benchmark runs | 400 runs (10 algorithms × 2 instances × 20 seeds) and a results table | pass |

The physics checks of the reactivity model and the nodal solution were the most direct.  The checker wrote its own one-group, five-point finite-difference eigenvalue solver (a dense generalized eigenproblem), from the node balance and parameters stated in the instructions alone, and compared it with `solve_core` on three random k-inf maps on the quarter core and one on a 9 × 9 square with vacuum boundaries.  The k-eff values agree to between 6 × 10⁻¹³ and 5.9 × 10⁻¹², and the fluxes to within 10⁻⁹.  The k-eff and power shapes that `evaluate_patterns` uses inside the GA agree with `solve_core` on the same maps to within 7 × 10⁻⁹ and 6 × 10⁻⁷ with all rods out, and to within the check tolerances of 10⁻⁴ and 10⁻³ with the rods found by the critical search.  The reactivity lines are linear on each segment to within 5 × 10⁻¹⁶ in the second difference, with the peak at $E_{bo}$.

## 8.3 The Clustering Trend

The one failed requirement is that clustering fresh assemblies should raise the core-wide peaking.  The developers traced the failure to the small size of the toy core and the rod treatment, not to an error in the solution.  The mechanism is as follows.  In a small core with a center-peaked flux, the position of the fresh fuel matters more to the core-wide peak than whether the fresh fuel is clustered.  Without rods, the core peak sits at BOC on a once-burned assembly at the core center, right at its gadolinium burnout peak, and moving four fresh assemblies changes that peak by less than 2 percent.  The control-rod critical search removes that BOC peak (the share of random patterns with the cycle peak at BOC falls from 36 percent to 7 percent), and the cases from the first check round now pass.  However, the hottest-first rule rods a fresh cluster first and so holds it down, and fuel that is rodded early peaks late.  Therefore, in broad samples, clustering raises the core-wide peak only about half the time.

Clustering does raise the peak among the fresh assemblies themselves in every case tried, so the local physics goes the right way.  The developers also tried a lower and a higher rod worth, depletion without the predictor-corrector and the ceiling rod mode; none made the trend robust.  Therefore, while the model reproduces the other expected trends, a user should not rely on it to penalize fresh-fuel clustering.

## 8.4 Other Known Shortcuts

The independent check also found that the first-order choice of the stuck cell (Section 4.9) misses a worse stuck cell in 16 of 200 random patterns, overstates the SDM by up to 0.029 Δk, and wrongly counts 3 of 200 patterns as meeting the SDM limit.  The power iteration uses a fixed tolerance and iteration cap and gives no warning if it stops early, and the critical search gives no warning if it fails to converge; the check found no search failure in 2,000 random patterns (16,000 states).

# 9. Example Loading Pattern

To show the model at work, the developers took the cheapest acceptable pattern from the final population of one GA run on BWR-cost (seed 0).  The pattern loads 20 fresh assemblies at a cost of 23.50 M$ and reaches 621.9 EFPD, which meets the 620 EFPD target.  It is feasible, with an MFLCPR of 0.893, a MAPRAT of 0.973 (the binding limit), a maximum RPF of 1.747 and a cold SDM of 0.0183 Δk.  Figure 3 shows its cycle history.

![](figures/fig-cycle-history.png){width=92%}

**Figure 3.**  Cycle history of the example pattern: hot ARO k-eff (left), with the cycle end where it crosses 1.000, and the rod-sequence position found by the critical search (right).

The results show the expected behavior of a gadolinium-loaded core.  The ARO k-eff stays nearly flat near 1.047 for the first 10 GWd/t, because the gadolinium burnout in the fresh fuel offsets the depletion of the burned fuel, and it rises by 0.0019 above its BOC value; that rise is the $R$ in the SDM.  Once the poison is gone, k-eff falls steadily and crosses 1.000 at 15.9 GWd/t.  The critical search holds the core at 1.000 with between two and three rodded cells early in the cycle and withdraws the rods as the excess reactivity falls; by the last state, the core is subcritical with all rods out.

# 10. Benchmark Results on the Toy Problem

The developers ran all ten algorithms in the harness on both instances, 20 seeds each.  Table 10 gives the medians, where "acceptable" means a feasible pattern with $c \le 5$ EFPD.

Table: **Table 10.**  Benchmark results on the toy BWR problem (medians over 20 seeds).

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

The results show that the problem is hard enough to separate the algorithms: no algorithm reaches an acceptable pattern in every run, and NSGA-II, which spreads its population along the whole trade-off, rarely reaches the target on BWR-cost.  The SSGA performs about as well as the plain GA on the critical criterion and reaches an acceptable pattern in 80 percent of runs on BWR-margin, the highest of any algorithm, although 20 seeds may be too few to separate that difference from chance.  The SSGA does not improve the nice-to-have among acceptable patterns relative to the GA or the tolerance-aware baselines.  This is consistent with the earlier benchmark, in which the SSGA showed no gain on conflicting problems; BWR-cost is strongly conflicting, because every additional fresh assembly buys cycle length.  The full tables and significance tests are in `results/bwr-toy/results.md`.

# 11. Simplifications and Limitations

The model is a toy, and its numbers are not plant numbers.  The developers made the following simplifications relative to a real BWR core simulator:

1. One energy group, 2D radial only, with no axial dimension and no thermal-hydraulic feedback; void, Doppler and xenon effects are folded into fixed hot and cold k-inf values.
2. One node per assembly, plain coarse-mesh finite difference, with no pin-power reconstruction and no assembly discontinuity factors.
3. Lattice physics is replaced by a two-mode linear reactivity line per fuel type, with no history effects and no spectral interaction between neighbors.
4. The same $D$ and $\Sigma_a$ in every node; only k-inf varies.
5. The reflector is replaced by a single albedo on each outer face.
6. Quarter-core mirror symmetry, so one stuck rod is a symmetric set of stuck rods, which is conservative.
7. Control rods follow a simple hottest-first rule applied at each 2.5 GWd/t state, not a designed rod pattern; there are no sequence exchanges, no Haling target and no axial rod depth, and the rod worth is a fixed reduction in k-inf.
8. Cycle length comes from the ARO k-eff crossing a fixed target eigenvalue, with no eigenvalue bias curve and no coastdown.
9. MFLCPR uses a constant critical power ratio at unit peaking times an R-factor that depends on exposure only, with no critical-power correlation; MAPLHGR uses the RPF times a fixed axial peak and one limit curve for all fuel types.
10. The cold SDM is evaluated at BOC only, with a linear cold swing, and the stuck cell is chosen among the two cells with the largest first-order worth estimate (Section 8.4).
11. Fresh-fuel cost is a per-assembly price, with no back-end or carrying cost; burned fuel is free.
12. The operating limits are looser than in a real large BWR (Section 5), and the fresh-fuel clustering trend is not robust (Section 8.3).

The benchmark uses 20 seeds rather than the 31 of the earlier benchmark, to keep a full run under half an hour, so the uncertainty in Table 10 is relatively wide.

# 12. Reproducing the Results

From the repository root:

```
pip install -r requirements.txt
python -m pytest -q tests
python -m ssga.bwr_toy --random 5
python benchmarks/run_bwr_benchmark.py run --seeds 20 --problems BWR-cost BWR-margin --out results/bwr-toy/raw.json.gz
python benchmarks/run_bwr_benchmark.py analyze --raw results/bwr-toy/raw.json.gz --out results/bwr-toy
python docs/bwr-toy/manual/make_figures.py
python docs/bwr-toy/manual/build_pdf.py
```

The benchmark takes approximately 27 minutes on four cores.  The last two commands rebuild the figures of this document and the PDF.  The proof-of-concept record, with the calculations behind every check, both check rounds and the shortcuts register, is in `.quickdev/bwr-toy/bundle/`, and its `README.md` gives the commands that rerun it.

# 13. Future Work

Future work will build on the current model in two directions.  For the model, a designed rod pattern (sequence exchanges toward a Haling target) in place of the hottest-first rule, a larger core with a flatter flux shape, and void feedback would likely make the clustering trend hold and would allow a move toward realistic operating limits.  For the SSGA, the toy problem gives a test bed on which the target, the tolerance and the choice of nice-to-have can be varied to find where mate choice by attractiveness helps, and where a strongly conflicting nice-to-have such as fresh-fuel cost leaves little room for it to help.

# Appendix A. Nomenclature

| Symbol | Meaning | Units |
|----|------------|-----|
| $\alpha$ | outer-boundary albedo | — |
| $b$ | k-inf slope after poison burnout | per GWd/t |
| $\beta_{out}$ | normalized leakage coefficient of one outer face | — |
| $c$, $s$, $cv$ | critical criterion, nice-to-have, constraint violation | EFPD, M$ or ratio, — |
| $D$, $\Sigma_a$ | one-group diffusion coefficient and absorption cross section | cm, 1/cm |
| $E$, $E_{bo}$ | assembly exposure, poison burnout exposure | GWd/t |
| $f_c$ | rod insertion fraction of control cell $c$ | — |
| $h$ | node width | cm |
| $k$ | eigenvalue (k-eff) | — |
| $k_0$, $k_{peak}$ | hot k-inf at zero exposure and at poison burnout | — |
| $k_{crit}$, $k_{target}$ | critical-search eigenvalue and cycle-end eigenvalue | — |
| $L$ | cycle length (core-average exposure) | GWd/t |
| $M^2$ | migration area, $D/\Sigma_a$ | cm² |
| $p_i$ | relative power of node $i$ (mean 1) | — |
| $R$ | reactivity rise over the cycle (Equation 13) | Δk |
| $R_i$ | exposure-dependent R-factor (Equation 11) | — |
| $r_c$ | hottest-first rank of control cell $c$ | — |
| $W$ | hot rod worth | Δk-inf |
| $x$ | rod-sequence position | rodded cells |
