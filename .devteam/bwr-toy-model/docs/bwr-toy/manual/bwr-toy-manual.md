---
title: "Toy Boiling Water Reactor Core-Loading Model"
subtitle: "Theory, Verification and User Guide"
date: "November 30, 2026"
---

# 1. Summary

The purpose of the current work is to document the toy boiling water reactor (BWR) core-loading model in `ssga/bwr_toy.py`.  The model is a computationally cheap surrogate of BWR reload design, built so that methods for loading-pattern design and optimization can be developed and tested without the cost of a production core simulator.  This document gives the physics the model represents, states the assumptions and simplifications behind it, shows how to use it, and states where its answers can and cannot be trusted.  The model gives the flavor of the real problem, with a requirement on cycle length, hard operating limits, and secondary performance measures (fresh-fuel cost and thermal margin) that conflict with the cycle length, at a cost of approximately 2.3 ms per loading pattern for the base core of 240 assemblies.

The developers built the model as a chain of simple physics models.  A two-mode form of the linear reactivity model (Reference 1) gives the hot infinite multiplication factor (i.e., k-inf) of each assembly as a function of exposure, with the gadolinium burnable absorber suppressing reactivity early in life and then burning out.  A two-dimensional (2D), one-group, coarse-mesh nodal diffusion solution (References 2 and 3) gives the core effective multiplication factor (i.e., k-eff) and the radial flux and power.  The model computes a Haling target power distribution for each loading pattern, and at each depletion state a critical search inserts control blades, in octant-symmetric pairs, where the power most exceeds that target, until the hot core is critical, and the rodded power shape drives the depletion and the thermal limit.  The model uses one surrogate thermal limit, the peak bundle power ratio (PBPR), which is the peak bundle power over the cycle divided by an assumed bundle power limit of 9.0 MWt, and one shutdown limit, the cold shutdown margin (SDM) with a stuck rod.  It also reports the radial peaking factor (RPF).

Each core comes with a reference loading pattern that loads 40 percent fresh fuel, places fresh and once-burned assemblies in a checkerboard in the interior, and places twice-burned assemblies on the periphery.  Every assembly carries gadolinium.  In the base core, the reference pattern reaches 701 EFPD against a target of 620 EFPD, and the Haling rod rule holds its peak power near the Haling target up to the target exposure; however, it violates the bundle power limit late in the cycle (PBPR of 1.260) and the SDM limit (SDM of −0.0093 Δk), so it is a starting point for loading-pattern design rather than a finished design.  Appendices B to D describe variants of the model for cores of 560 and 764 assemblies, which keep the same physics, data and reference-pattern rules with larger core outlines.  The larger cores give longer cycles for the same fuel, because they leak less, but without void feedback their power peaking grows with core size.  The Haling rod rule holds much of that peaking down: one search found a feasible pattern within 12 EFPD of the target in the 560-assembly core and came within 2 percent of the bundle power limit in the 764-assembly core.  Therefore, all three cores are usable as constrained loading problems, with the larger cores the harder ones.

The nodal solver matches an independent dense eigenvalue solution to within 6 × 10⁻¹² in k-eff, and every unit test of the model passes.  An earlier version of the model, with a 156-assembly core, passed an independent check of all but one of the requirements set for it (Section 9.2).  Therefore, while the model is a toy whose numbers are not plant numbers, it is a fair test problem with realistic conflicting objectives, with the assumptions and limitations stated in Section 5.

The rest of this document describes the role of the model (Section 2), its structure (Section 3) and theory (Section 4), its assumptions and simplifications (Section 5), its input data (Section 6), its code interface and outputs (Section 7), and its use as an optimization test problem (Section 8).  Section 9 gives the verification results, Section 10 works through the reference loading pattern, and Sections 11 and 12 cover how to reproduce the results and future work.

# 2. Background and Role of the Model

In BWR reload design, the designer chooses which assemblies to load from a candidate inventory and where to place them.  The loading pattern must reach a target cycle length, must meet the thermal limits and the shutdown margin at every point in the cycle, and should do so at low cost or with large thermal margin.  These goals conflict: every additional fresh assembly buys cycle length but costs money, and placing reactive fuel in the high-importance center of the core raises both the cycle length and the power peaking.  The number of possible loading patterns is very large, so designers rely on search and optimization methods, and each candidate pattern needs a core simulation to evaluate it.

A production core simulator is too expensive for the thousands to millions of evaluations that the development of a search method needs.  The toy model keeps the structure of the reload problem and replaces each expensive piece of a real core simulator with the simplest model that still gives the right trend.  The developers built it under four constraints.  The model must be cheap enough to evaluate thousands of loading patterns in seconds, and it must expose a simple interface that any optimizer can call.  Its physics must be grounded in the linear reactivity model and a nodal diffusion solution, rather than in an arbitrary analytic function, and every simplification must be stated.

# 3. Model Overview

One evaluation takes a batch of candidate loading patterns and returns, for each, the cycle length, the bundle power and shutdown-margin results, the fresh-fuel cost and the normalized constraint violation.  The whole calculation is vectorized over the batch, so that one call evaluates many patterns at once.  Table 1 lists the steps.

Table: **Table 1.**  Steps of one evaluation of the toy model.

| Step | What the model does | Code |
|--|--------------|--------|
| 1 | Decode the random keys into a loading pattern (which 60 of the 78 candidates are loaded, and where) | `ToyBWR.decode` |
| 2 | Compute the nodal hot k-inf from the fuel type and exposure (two-mode linear reactivity) | `kinf_two_mode`, `ToyBWR.kinf_hot` |
| 3 | Solve the hot all-rods-out (ARO) core for k-eff and flux (one-group nodal diffusion) | `power_iteration` |
| 4 | Insert octant-symmetric rod groups where the power most exceeds the Haling target, until hot k-eff is 1.000 (critical search) | `ToyBWR.haling_shape`, `ToyBWR.critical_search` |
| 5 | Evaluate the peak bundle power and the RPF on the rodded power shape | `ToyBWR.evaluate_patterns` |
| 6 | Deplete each node by its rodded power (predictor-corrector) and repeat steps 2 to 5 for seven steps | `ToyBWR.evaluate_patterns` |
| 7 | Find the cycle length where the ARO k-eff falls to 1.000 | `ToyBWR._cycle_length` |
| 8 | Solve the cold core with all rods in except a stuck cell for the SDM | `ToyBWR.evaluate_patterns` |
| 9 | Form the cycle-length shortfall, the secondary measures and the normalized constraint violations | `ToyBWR.evaluate_patterns` |

The standalone function `solve_core` exposes the nodal solution of step 3 for any 2D k-inf map, so it can be used and tested on its own.

# 4. Theory

## 4.1 Geometry, Inventory and Reference Loading Pattern

The toy core is a quarter core with mirror symmetry along row 0 and column 0.  Each node represents one assembly, 15.24 cm wide.  The quarter core holds 60 fuel nodes, which corresponds to a full core of 240 assemblies.  The data file gives the outline as a list of row lengths (9, 9, 8, 8, 7, 7, 6, 4 and 2 nodes from the symmetry plane outward), which forms a staircase that is symmetric about the diagonal (i.e., octant symmetry, as in a real core).  Control cells are 2 × 2 blocks of nodes around one cruciform blade, which gives 17 cells in the quarter; cells cut by the symmetry planes or the core edge hold fewer than four nodes.  The left panel of Figure 1 shows the layout, the fixed loading order and the control cells.

![](figures/fig-geometry.png){width=96%}

**Figure 1.**  Quarter-core layout of the base core.  Left: the number in each node is its place in the fixed center-outward loading order (1 = the most central position), and the shading alternates between adjacent 2 × 2 control cells.  Right: the reference loading pattern (A and B = fresh assemblies of types A and B, 1 = once-burned, 2 = twice-burned).

The candidate inventory holds 78 assemblies, more than the 60 positions, so that a loading pattern decides both which assemblies are loaded and where they go (Table 2).  The inventory holds the whole once-burned and twice-burned batches of a core that reloads 40 percent of its assemblies each cycle (24 assemblies each in the quarter), and fresh assemblies for a reload fraction of up to 50 percent.  Every fresh assembly carries gadolinium.  All data are made up.  The developers chose them to lie in a plausible range for a BWR and then tuned the operating point so that the limits bind (Section 5).

Table: **Table 2.**  Candidate inventory of the base core (quarter core).

| Batch | Count | Fuel type and BOC exposure | Price |
|---|---|---|---|
| Fresh A | 15 | 4.2 wt% U-235, 8 Gd rods | 1.30 M\$ |
| Fresh B | 15 | 3.6 wt% U-235, 5 Gd rods | 1.10 M\$ |
| Once-burned | 24 | 12 of type A and 12 of type B, 15.17 to 18.81 GWd/t | — |
| Twice-burned | 24 | 12 of type A and 12 of type B, 31.01 to 36.72 GWd/t | — |

The data file also holds a reference loading pattern (right panel of Figure 1), which represents a conventional starting loading for the core.  The developers built it by the following rules:

1. **Reload fraction.**  Fresh fuel fills 40 percent of the positions (24 of 60), with type A in the even rows and type B in the odd rows.
2. **Interior checkerboard.**  The interior positions alternate between fresh and once-burned assemblies, so that no two fresh assemblies share a face within the quarter.  The 24 once-burned assemblies fill the remaining interior positions, the most-burned at the core center.
3. **Burned periphery.**  Twice-burned assemblies fill every position with a face on the outer core boundary (12 in the base core).  The core keeps the 12 least-burned twice-burned assemblies and leaves the other 12 out.

The reference pattern costs 28.80 M\$ in fresh fuel.  The function `ToyBWR.reference_keys` returns a key vector that decodes to it (Section 4.2), so that it can serve as a starting point for a search or as a benchmark.

## 4.2 Random-Key Encoding

A loading pattern is a permutation problem: it chooses 60 of the 78 candidates and orders them over the positions.  To let optimizers that work on real numbers handle it, the developers encoded the loading pattern with "random keys" (Reference 8) (i.e., one real key $x_m \in [0, 1]$ per candidate assembly $m$, decoded by sorting).  The decoder sorts the 78 keys in ascending order, loads the 60 candidates with the smallest keys and places them in the fixed center-outward order of Figure 1: the candidate with the smallest key goes to position 1, the next to position 2, and so on.  The remaining 18 candidates are not loaded.  Positions at the same radius are ordered by row and then by column.

Every key vector therefore decodes to a valid pattern, with no repair step and no duplicate assemblies, so that any optimizer that proposes vectors in a box can search the problem.  The function `encode` inverts the decoding: it returns one key vector that decodes to a given pattern, which is useful for starting a search from a known pattern or testing a hand-built pattern.

## 4.3 Two-Mode Linear Reactivity Model

The linear reactivity model represents the hot k-inf of a lattice as a straight line in exposure (Reference 1).  For fuel with gadolinium burnable poison, a single line is a poor fit early in life, because the poison suppresses reactivity at first and k-inf rises as the poison burns out.  Therefore, the developers used a two-mode form, in which k-inf rises linearly from $k_0$ at zero exposure to $k_{peak}$ at the poison burnout exposure $E_{bo}$, and then falls linearly with slope $b$:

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

with $s_0 = 0.030$ and $s_1 = 0.0003$ per GWd/t for both fuel types.  The developers chose the parameters to be roughly representative of BWR lattices at a void fraction of 45 percent with all rods out, the average condition of the core during operation.  Both fuel types carry gadolinium: the type with more gadolinium starts lower, burns out later and reaches a higher peak.  The values are made up for the toy model and are not taken from any lattice calculation.  Table 3 gives the parameters, and the left panel of Figure 2 shows the two lines.

Table: **Table 3.**  Two-mode linear reactivity parameters (hot, 45 percent void, rods out).

| Type | $k_0$ | $E_{bo}$ (GWd/t) | $k_{peak}$ | $b$ (per GWd/t) |
|---|---|---|---|---|
| A | 1.04 | 12.0 | 1.21 | 0.0090 |
| B | 1.07 | 9.0 | 1.17 | 0.0095 |

![](figures/fig-kinf-and-power.png){width=96%}

**Figure 2.**  Two-mode linear reactivity model at 45 percent void (left) and the rodded beginning-of-cycle (BOC) radial power distribution of the reference loading pattern of the base core (Section 10) in the quarter core (right; row and column 0 lie on the symmetry planes).

## 4.4 Two-Dimensional One-Group Nodal Diffusion

The core k-eff and the radial flux come from a one-group, 2D, coarse-mesh finite-difference diffusion solution with one node per assembly (References 2 and 3).  This is the simplest member of the family of nodal methods used in production core simulators (Reference 4).  Every node has the same diffusion coefficient $D$ and absorption cross section $\Sigma_a$; only k-inf varies from node to node, so the production term $\nu\Sigma_f$ of node $i$ is $k_{\infty,i}\Sigma_a$.  The neutron balance in node $i$, divided by $\Sigma_a h^2$, is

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

An albedo of 1 is a reflective boundary ($\beta_{out} = 0$), and an albedo of 0 is a vacuum (Marshak) boundary (Reference 2).  Table 4 gives the hot and cold parameters.  With the hot values, $M^2/h^2 = 0.431$ and $\beta_{out} = 0.165$.

Table: **Table 4.**  One-group diffusion parameters.

| Parameter | Hot | Cold |
|---|---|---|
| Diffusion coefficient $D$ | 1.30 cm | 1.10 cm |
| Absorption cross section $\Sigma_a$ | 0.0130 /cm | 0.0156 /cm |
| Migration area $M^2$ | 100 cm² | 71 cm² |
| Outer-boundary albedo $\alpha$ | 0.85 | 0.85 |
| Node width $h$ | 15.24 cm | 15.24 cm |

In matrix form, Equation 3 is a generalized eigenvalue problem (Reference 2), $\mathbf{A}\boldsymbol{\phi} = k^{-1}\,\mathrm{diag}(\mathbf{k}_\infty)\,\boldsymbol{\phi}$, where the loss matrix $\mathbf{A}$ is symmetric and depends only on the geometry and the diffusion parameters.  The model builds $\mathbf{A}$ once for the hot core and once for the cold core and stores its inverse, so that each power iteration is one small matrix product:

$$
\boldsymbol{\phi}^{(n+1)} \propto \mathbf{A}^{-1}\,\mathrm{diag}(\mathbf{k}_\infty)\,\boldsymbol{\phi}^{(n)}, \qquad k = \frac{\sum_i \left[\mathbf{A}^{-1}\mathrm{diag}(\mathbf{k}_\infty)\boldsymbol{\phi}\right]_i}{\sum_i \phi_i}
\tag{5}
$$

The iteration stops when the largest change of the mean-1 flux between two iterations falls below the tolerance.  Inside `evaluate_patterns`, the model accelerates the power method with Chebyshev semi-iteration (Reference 6), which assumes that the dominance ratio of every loading pattern lies below an upper bound $\beta$.  The model sets $\beta$ to the dominance ratio of a uniform core plus a margin of 0.03 (0.957 hot and 0.975 cold), capped at 0.995, and warm-starts each solve from the flux of the previous one.  The unit tests confirm that the accelerated and plain power methods agree to within 10⁻⁶ in k-eff (Section 9.1).

The relative power in node $i$ is $p_i = k_{\infty,i}\,\phi_i$, normalized to a mean of 1 over the fuel nodes, and the RPF is the largest $p_i$.  This follows from the uniform $\Sigma_a$: the fission rate is proportional to $\nu\Sigma_f\phi$, and $\nu\Sigma_f$ is proportional to k-inf.

## 4.5 Control Rods, the Haling Target and the Critical Search

A real BWR holds the core critical during the cycle with control rods and shapes the power with the rod pattern.  A common design goal for the rod pattern is the Haling power distribution (Reference 11): the power shape that, if held constant through the whole cycle, reproduces itself as the all-rods-out (ARO) shape at the end of the cycle.  Haling showed that operating near this shape minimizes the peak power over the cycle for a given loading.  Therefore, the toy model computes a Haling target shape for each loading pattern and, at each depletion state, inserts rods where the power most exceeds that target, by as much as needed to hold the core critical.

The Haling target $p^H$ is the solution of the fixed-point problem

$$
p_i^H = \frac{\left[k_{\infty,i}^{hot}\,\phi_i\right]_{\,E = E^{(0)} + p^H E_{target}}}{\text{mean over } i}
\tag{6}
$$

where $E^{(0)}$ is the BOC exposure of each node, $E_{target} = 15.84$ GWd/t is the target cycle exposure (Section 4.7), and the bracket is the ARO power shape of the core with every node depleted at the constant shape $p^H$ to the end of the cycle.  The model solves Equation 6 by damped fixed-point iteration from a flat shape, with a damping factor of 0.1 and 60 iterations.  The unit tests confirm that the result reproduces itself within 0.01 in relative power (Section 9.1).

The rod pattern keeps octant symmetry.  The model pairs each 2 × 2 control cell with its mirror image across the core diagonal into one rod group, and both cells of a group always share one insertion fraction; a cell on the diagonal forms a group by itself.  The base core has 17 control cells in the quarter and 10 rod groups.  At each depletion state, the model first solves the hot core with all rods out and forms, for each rod group $g$, the ratio $\kappa_g$ of the mean ARO relative power of the bundles in the group to their mean Haling target power.  It then rods every group whose ratio lies within a band of width $w = 0.4$ below the current ceiling, in proportion to its excess:

$$
f_g = \min\!\left[1, \max\!\left(0,\; \frac{\kappa_g/\kappa_{max} - 1 + x}{w}\right)\right]
\tag{7}
$$

where $\kappa_{max}$ is the largest ratio in the core and $x \in [0, 1 + w]$ is the search parameter.  At $x = 0$, no rods are in; as $x$ grows, the group whose power most exceeds the Haling target goes in first and deepest, and groups closer to their target follow.  The fraction is an axial-average stand-in for the rod depth.  A rodded node loses $W f_g$ in hot k-inf, with a rod worth $W = 0.16$:

$$
k_{\infty,i}^{rod} = k_{\infty,i}^{hot} - W f_{g(i)}
\tag{8}
$$

The search finds the $x$ at which the rodded hot k-eff equals the critical eigenvalue $k_{crit} = 1.000$, within 5 × 10⁻⁴, using a bracketed secant method (regula falsi, Illinois variant, Reference 7) with at most 16 iterations.  Before a bracket exists, the search extrapolates along the line through the ARO point and the last iterate.  It starts from the previous state's $x$, and patterns whose ARO k-eff is already at or below $k_{crit}$ get no rods.  The ratios $\kappa_g$ are fixed at the ARO shape of each state, so the same rod order applies throughout one search, and it changes from state to state as the fuel depletes.  The Haling target is computed once per loading pattern.

The data file offers alternatives for testing.  The "sequence" mode inserts the rod groups fully, one after another, in the order of $\kappa_g$, so that $f_g = \min[1, \max(0, x - r_g)]$ with $r_g$ the rank of group $g$.  Setting `rank_by` to "power" orders the groups by their mean ARO power instead of the ratio to the Haling target (the highest-power-first rule of the earlier version), and "kinf" by the mean unrodded hot k-inf.  The shipped setting is the "ceiling" mode with `rank_by` "haling".

## 4.6 Depletion

The depletion runs seven steps of $\Delta E = 2.5$ GWd/t of core-average exposure, which gives eight states from 0 to 17.5 GWd/t.  Each node gains exposure in proportion to its rodded relative power.  To account for the change in the power shape over a step, the model uses a predictor-corrector: it first predicts the end-of-step exposures with the start-of-step shape $p_i^{(s)}$, solves the predicted end-of-step state (including its own critical search) for the shape $\tilde p_i^{(s+1)}$, and then depletes with the mean of the two:

$$
E_i^{(s+1)} = E_i^{(s)} + \tfrac{1}{2}\left[p_i^{(s)} + \tilde p_i^{(s+1)}\right]\Delta E
\tag{9}
$$

Because the rodded shape drives the depletion, a node that is rodded early burns slowly and peaks later in the cycle (i.e., a "rod shadow" effect), as in a real core.

## 4.7 Cycle Length

The cycle ends where the hot ARO k-eff falls to the target eigenvalue $k_{target} = 1.000$, because the rods can then no longer hold the core critical.  The model finds the last state $s$ with $k^{(s)} \ge k_{target}$ and interpolates linearly to the next state:

$$
L = s\,\Delta E + \Delta E\,\frac{k^{(s)} - k_{target}}{k^{(s)} - k^{(s+1)}}
\tag{10}
$$

If k-eff is still above the target at the last state, the model extrapolates with the last slope (bounded to be at least 10⁻⁴ per GWd/t downward), by at most two further steps.  If k-eff never reaches the target, the model extrapolates back from the peak k-eff with the linear-reactivity slope of 0.008 per GWd/t, which can give a negative length; this keeps a gradient in the critical criterion for poor patterns.  The cycle length in effective full-power days (EFPD) is

$$
L_{EFPD} = L \times \frac{1000\,m_{HM}}{P_{assy}} = 39.13\,L
\tag{11}
$$

with an assembly mass $m_{HM}$ of 0.18 tHM and an assembly power $P_{assy}$ of 4.6 MWt.  The target is 620 EFPD, or 15.84 GWd/t.

## 4.8 Thermal Limit

A real BWR is operated within thermal limits, chiefly on the minimum critical power ratio and on the linear heat generation rate, that keep the fuel away from boiling transition and from cladding damage (Reference 9).  Each of these limits depends on the bundle design, the axial power shape, the flow and the exposure.  The toy model replaces all of them with one surrogate limit on the bundle power.  The model assumes a single bundle power limit, $P_{lim} = 9.0$ MWt, for every bundle at every exposure, and evaluates the peak bundle power ratio:

$$
\mathrm{PBPR} = \max_{s,\,i}\;\frac{p_i^{(s)}\,P_{assy}}{P_{lim}}
\tag{12}
$$

where $p_i^{(s)}$ is the rodded relative power of bundle $i$ at state $s$ and $P_{assy} = 4.6$ MWt is the core-average bundle power.  The limit is PBPR ≤ 1, which is the same as an RPF limit of $P_{lim}/P_{assy} = 1.957$.  The maximum is taken over the depletion states up to and including the first state at or past the target exposure.  With the shipped data, that is all eight states.

## 4.9 Cold Shutdown Margin

The cold SDM is evaluated at BOC with all rods inserted except the rods of one stuck control cell.  Every rodded node loses 0.16 in cold k-inf, and the stuck cell keeps its unrodded cold k-inf.  To avoid a cold solve for every cell, the model scores each cell by a first-order worth estimate, the sum over its nodes of $k_\infty^{cold}\,\phi_0^2$, where $\phi_0$ is the flux of a uniform cold core, and solves only the two highest-scoring cells.  The stuck-rod k-eff $k_{stuck}$ is the larger of the two results.

The model then subtracts the reactivity rise over the cycle, $R$, which is the rise of the hot ARO k-eff above its BOC value as the gadolinium burns out:

$$
\mathrm{SDM} = 1 - k_{stuck} - R, \qquad R = \max\!\left(0,\; \max_s k^{(s)} - k^{(0)}\right)
\tag{13}
$$

The limit is SDM ≥ 0.010 Δk.  The stuck-rod form follows the usual technical-specification requirement that the core be subcritical by a set margin with the highest-worth control rod withdrawn (Reference 10).  Because the quarter core is mirror-symmetric, one stuck cell represents a symmetric set of up to four stuck rods in the full core, which is conservative.

## 4.10 Criteria, Constraints and Instances

The critical criterion is the cycle-length shortfall below the target,

$$
c = \max(0,\; 620 - L_{EFPD})\ \text{EFPD}
\tag{14}
$$

with a known optimum of $c^\ast = 0$ and a tolerance of 5 EFPD that defines an acceptable pattern.  The constraint violation is the sum of the two normalized violations:

$$
cv = \max(0,\,\mathrm{PBPR} - 1) + \frac{\max(0,\,0.010 - \mathrm{SDM})}{0.010}
\tag{15}
$$

The developers set up two instances that differ only in the nice-to-have $s$:

- **BWR-cost:** $s$ is the fresh-fuel cost in M\$, the sum of the prices of the loaded fresh assemblies (burned fuel is free);
- **BWR-margin:** $s$ is the PBPR, the peak bundle power ratio over the cycle.

An optimizer may treat $c$ as the main objective and $s$ as a secondary objective, or combine them; the model itself makes no choice between them.

# 5. Assumptions and Simplifications

The purpose of this section is to collect in one place every assumption behind the data and every simplification of the physics, so that a user can judge whether the model fits an intended use.  The model is a toy, and its numbers are not plant numbers.

## 5.1 Assumptions in the Data

The developers made the following assumptions in choosing the data:

1. **Made-up fuel.**  The fuel types, k-inf lines, prices and exposures are made up for the toy model and are not taken from any lattice calculation or any plant.
2. **One void condition.**  The hot k-inf lines are roughly representative of BWR lattices at a void fraction of 45 percent with all rods out (Table 3), which the developers took as the average condition of the core during operation.
3. **Burnable absorber in every assembly.**  Both fresh fuel types carry gadolinium (8 and 5 rods), so that every assembly in the core, fresh or burned, follows a two-mode k-inf line.  The developers removed the unpoisoned fuel type of the earlier version of the model.
4. **A 40 percent reload.**  The inventory and the reference loading pattern assume a core that reloads 40 percent of its assemblies each cycle.  The once-burned assemblies have BOC exposures of 15 to 19 GWd/t and the twice-burned assemblies 31 to 37 GWd/t, approximately one and two cycles of the target length (15.84 GWd/t of core-average exposure) at a relative power near 1.
5. **A conventional reference pattern.**  The reference pattern follows the common practice of a checkerboard of fresh and once-burned fuel in the interior and low-reactivity burned fuel on the periphery to limit leakage.  Because the quarter core is mirror-symmetric about planes between assemblies, an assembly on row 0 or column 0 faces its own mirror image, so that the checkerboard holds within the quarter but not across the symmetry planes.
6. **One surrogate thermal limit.**  The model represents every thermal limit with a single limit on the bundle power, 9.0 MWt for every bundle at every exposure.  It does not model the critical power ratio, the linear heat generation rate limits (e.g., MAPLHGR), the axial power shape or the dependence of the limits on bundle design and exposure.
7. **A loose limit.**  A bundle power limit of 9.0 MWt allows a radial peaking of 1.96, while a real large BWR operates with a radial peaking closer to 1.4 to 1.5.  The developers set the limit so that the same share of random patterns (96 percent) violated it as violated the critical power limit of the previous version of the model, with the rod rule of that version, which keeps the problem about as hard; with the Haling rod rule of Section 4.5, 90 percent violate it.  The limit has to be loose because the model has no void feedback to flatten the power (Section 5.2).
8. **Cycle and power.**  The cycle-length target is 620 EFPD, with an assembly power of 4.6 MWt and an assembly mass of 0.18 tHM, and the cycle ends where the hot all-rods-out k-eff falls to 1.000.
9. **Cost.**  Fresh fuel costs a fixed price per assembly (1.30 M\$ for type A and 1.10 M\$ for type B), and burned fuel is free; there is no back-end or carrying cost.
10. **Rod worth.**  A fully inserted rod reduces the nodal k-inf by 0.16, hot and cold.

## 5.2 Simplifications of the Physics

The developers made the following simplifications relative to a real BWR core simulator:

1. One energy group, 2D radial only, with no axial dimension and no thermal-hydraulic feedback; void, Doppler and xenon effects are folded into fixed hot and cold k-inf values.  In particular, there is no void feedback, which in a real BWR lowers the reactivity of a node as its power rises and limits the flux tilt.
2. One node per assembly, plain coarse-mesh finite difference, with no pin-power reconstruction and no assembly discontinuity factors (References 4 and 5).
3. Lattice physics is replaced by a two-mode linear reactivity line per fuel type, with no history effects and no spectral interaction between neighbors.
4. The same $D$ and $\Sigma_a$ in every node; only k-inf varies.
5. The reflector is replaced by a single albedo on each outer face.
6. Quarter-core mirror symmetry, so one stuck rod is a symmetric set of stuck rods, which is conservative.
7. Control rods follow a simple rule toward a Haling target (Section 4.5), applied at each 2.5 GWd/t state with octant symmetry, not a rod pattern designed by search; the rods can only lower the power where it exceeds the target, there are no sequence exchanges and no axial rod depth, and the rod worth is a fixed reduction in k-inf (0.16) at every exposure.
8. Cycle length comes from the ARO k-eff crossing a fixed target eigenvalue, with no eigenvalue bias curve and no coastdown.
9. The bundle power limit stands in for the critical power and linear heat generation rate limits, with no critical-power correlation, no axial shape and no penalty on fresh fuel.
10. The cold SDM is evaluated at BOC only, with a linear cold swing, and the stuck cell is chosen among the two cells with the largest first-order worth estimate (Section 9.4).

## 5.3 Consequences

These assumptions and simplifications have three consequences that a user should know.  First, the fresh-fuel clustering trend is not robust, because the position of the fresh fuel and the rod history matter more to the core-wide peak than the clustering itself (Section 9.3).  Second, without void feedback, power peaking grows with core size, so the larger variants are harder to load within the bundle power limit than the base core, even with the Haling rod rule (Appendix B).  Third, the reference loading pattern is not feasible in any of the three cores; it is a conventional starting point, not a design that meets the limits (Section 10).

# 6. Input Data

All model data live in one JSON file, `ssga/data/bwr_toy_data.json`, with the units in the key names.  The constructor `ToyBWR(path)` reads the file and checks it.  The inventory must hold at least as many candidates as positions; every limit and fuel-type field must be a finite number; $k_0$ and $k_{peak}$ must be positive and $E_{bo}$ non-negative; candidate exposures must lie in 0 to 70 GWd/t; the control fields must be valid; no k-inf line may go non-positive within the exposure range of a cycle; and the reference pattern, if present, must list one distinct candidate for each position.  An inconsistent file raises a `ValueError` with the reason.  Table 5 lists the sections.

Table: **Table 5.**  Sections of the data file.

| Section | Keys (shipped values) |
|----|----------------|
| `geometry` | `quarter_row_lengths` [9, 9, 8, 8, 7, 7, 6, 4, 2], `node_width_cm` 15.24, `control_cell` 2 |
| `diffusion` | `hot` and `cold`, each with `D_cm`, `sigma_a_per_cm` and `albedo` (Table 4) |
| `fuel_types` | `A` and `B`, each with `label`, `k0`, `E_bo`, `k_peak`, `b`, `cold_swing0` 0.03, `cold_swing_slope` 0.0003 and `cost_Musd` (Tables 2 and 3) |
| `cycle` | `assembly_power_MWt` 4.6, `assembly_mass_tHM` 0.18, `dE_step_GWd_t` 2.5, `n_steps` 7, `k_target` 1.0, `target_EFPD` 620.0, `linear_slope_dk_per_GWd_t` 0.008 |
| `limits` | `bundle_power_limit_MWt` 9.0, `SDM_min` 0.01, `rod_worth_dk_inf` 0.16 (cold) |
| `control` | `enabled` true, `mode` "ceiling", `ceiling_width` 0.4, `k_crit` 1.0, `rod_worth_hot_dk_inf` 0.16, `search_tol_dk` 0.0005, `max_iter` 16, `x_guess` 4.0, `rank_by` "haling", `pc` true (predictor-corrector) |
| `inventory` | 78 entries, each with `id`, `type`, `batch` and BOC `exposure` |
| `reference_pattern` | 60 candidate ids, one per position in the order of `ToyBWR.nodes` (optional) |

With the shipped data, 90 percent of 300 random patterns violate at least one limit (90 percent the bundle power limit and 38 percent the SDM limit), and their median cycle length is 522 EFPD.  One optimization run of 19,100 evaluations found a feasible pattern that meets the target: it loads 26 fresh assemblies (31.40 M\$) and reaches 625 EFPD, with a PBPR of 0.997 (an RPF of 1.95) and an SDM of 0.0182 Δk.  Therefore, the limits bind but can be met in the base core.

# 7. Code Interface and Outputs

## 7.1 Functions and Classes

Table 6 lists the public entry points of `ssga/bwr_toy.py`.

Table: **Table 6.**  Public entry points.

| Name | Inputs | Returns |
|--------|--------|--------|
| `BWR_PROBLEMS` | — | `{"BWR-cost": Problem, "BWR-margin": Problem}`, the two ready-made problem instances (Section 8) |
| `register()` | — | adds both instances to `ssga.PROBLEMS` and returns it |
| `solve_core(kinf_map, params, tol=1e-10)` | 2D map (nx, ny) of nodal k-inf, NaN outside the fuel, or a 3D stack (P, nx, ny); `params` with `D`, `sigma_a`, `h`, `albedo`, `symmetry` ("quarter" or "none") | `(keff, flux_map, power_map)`; flux and power have a mean of 1 over the fuel and NaN outside it; `keff` is a float for a 2D input and a (P,) array for a 3D input |
| `kinf_two_mode(E, k0, E_bo, k_peak, b)` | exposure and parameters, broadcastable arrays | hot k-inf from Equation 1 |
| `model()` | — | the shared `ToyBWR` instance, built once per process |
| `ToyBWR(path)` | data file path | the model, with operators and tables precomputed |
| `ToyBWR.decode(keys)` | (P, 78) keys | (P, 60) candidate ids per position |
| `ToyBWR.encode(pattern)` | (60,) candidate ids | (78,) keys that decode to the pattern |
| `ToyBWR.reference_keys()` | — | (78,) keys that decode to the reference pattern of the data file |
| `ToyBWR.evaluate_patterns(pat)` | (P, 60) loading patterns | dictionary of results (Table 7) |
| `main(argv)` | command-line arguments | prints one line per pattern; exit code 0 on success, 2 on bad input |

The lower-level functions `build_operator`, `power_iteration`, `ToyBWR.critical_search` and `ToyBWR.state_solve` are documented in their docstrings.

## 7.2 Results of `evaluate_patterns`

Table 7 lists the keys of the dictionary that `evaluate_patterns` returns, for a population of P patterns and S = 7 depletion steps.

Table: **Table 7.**  Outputs of `evaluate_patterns`.

| Key | Shape | Meaning |
|------|----|------------|
| `keff` | (P, S+1) | hot ARO k-eff at each state |
| `keff_rod` | (P, S+1) | rodded hot k-eff at each state (1.000 within the search tolerance when rods are needed) |
| `rod_x` | (P, S+1) | rod-search parameter $x$ (Equation 7) |
| `p_haling` | (P, 60) | Haling target shape (Equation 6) |
| `L_efpd` | (P,) | cycle length in EFPD |
| `shortfall` | (P,) | critical criterion $c$ (Equation 14) |
| `pbpr`, `rpf_max` | (P,) | peak bundle power ratio and RPF, the worst over the states (Equation 12) |
| `sdm`, `R`, `k_stuck` | (P,) | cold SDM, reactivity rise and stuck-rod k-eff (Equation 13) |
| `cost`, `n_fresh` | (P,) | fresh-fuel cost in M\$ and number of fresh assemblies loaded |
| `violations` | (P, 2) | normalized violations of the bundle power and SDM limits |
| `cv` | (P,) | sum of the violations (Equation 15) |
| `rpf_boc` | (P, 60) | BOC ARO power shape |
| `rpf_states` | (P, S+1, 60) | rodded power shape at each state |

## 7.3 Command Line

The module also runs from the command line and prints one line per pattern, with the cycle length, shortfall, number of fresh assemblies, cost, PBPR, RPF, SDM and constraint violation:

```
python -m ssga.bwr_toy --random 5 [--seed 0]
python -m ssga.bwr_toy --keys patterns.csv [--data ssga/data/bwr_toy_data.json]
```

A key file holds one key vector per row, with 78 comma-separated values in [0, 1].  The program rejects a file with the wrong number of values, values outside [0, 1] or non-numeric entries, and returns exit code 2 with the reason.

# 8. Use as an Optimization Test Problem

Any optimizer can use the model through `ToyBWR.decode` and `ToyBWR.evaluate_patterns`: the optimizer proposes key vectors in $[0, 1]^{78}$, the model decodes them into loading patterns and evaluates them, and the optimizer reads the cycle-length shortfall, the secondary measures and the constraint violation from the results.  The random-key encoding (Section 4.2) turns the permutation problem into a box-bounded real problem, so continuous and discrete optimizers alike can work on it without a repair step.

For convenience, the module also defines the two instances of Section 4.10 as ready-made problem objects in `BWR_PROBLEMS`, in the format of the problem class in `ssga/problems.py`.  Table 8 lists their fields.  Each object's `evaluate` method returns the triple $(c, s, cv)$ for a (P, 78) array of keys.

Table: **Table 8.**  Fields of the two ready-made problem instances.

| Field | BWR-cost | BWR-margin | Meaning |
|---|---|---|---|
| `lower`, `upper` | 0 and 1 for each of the 78 keys | same | bounds of the keys |
| `func` | `_f_cost` | `_f_margin` | returns $(c, s, cv)$ for a (P, 78) array |
| `c_star`, `tol` | 0, 5 EFPD | 0, 5 EFPD | an acceptable pattern has $cv = 0$ and $c \le 5$ |
| `hv_ref`, `hv_ideal` | (150, 50), (0, 0) | (150, 1.0), (0, 0.7) | reference and ideal points in the $(c, s)$ plane |
| `weight` | 0.5 | 10.0 | a suggested weight on $s$ for a weighted sum $c + w\,s$ |

```python
import numpy as np
from ssga.bwr_toy import BWR_PROBLEMS, model

prob = BWR_PROBLEMS["BWR-cost"]
X = np.random.default_rng(0).random((100, prob.n))   # 100 key vectors
c, s, cv = prob.evaluate(X)          # shortfall (EFPD), cost (M$), violation
m = model()
results = m.evaluate_patterns(m.decode(X))   # all results (Table 7)
```

The model is built once per process by `model()`, and `register()` adds the two instances to the registry `ssga.PROBLEMS`, so that worker processes of a parallel study see them too.  On one processor core, an evaluation of 100 patterns at a time costs approximately 2.3 ms per pattern for the base core; Appendix B gives the cost for the larger variants.  To start from the reference pattern, an optimizer can include `model().reference_keys()` among its first key vectors.

# 9. Verification

## 9.1 Unit Tests

The file `tests/test_bwr_toy.py` holds 15 unit tests of the model, and all of them pass (`python -m pytest -q tests/test_bwr_toy.py`).  The tests confirm the following:

1. Poisoned fuel follows two linear segments, rising and then falling, with the peak exactly at $E_{bo}$, and unpoisoned fuel follows one falling line.
2. A uniform core with reflective boundaries gives k-eff equal to k-inf within 10⁻⁶ and a flat flux, for both the quarter core and a full square with no symmetry.
3. An albedo or vacuum boundary gives k-eff below k-inf and a flux that peaks at the core center.
4. A batch of maps gives the same answers as solving each map alone.
5. The Chebyshev-accelerated solver agrees with the plain power method within 10⁻⁶ in k-eff.
6. Decoded patterns load distinct candidates, and `encode` inverts `decode`.
7. Each instance returns finite $(c, s, cv)$ with $c \ge 0$ and $cv \ge 0$.
8. In the sequence mode, $x = 2.4$ fully rods the first two rod groups and 40 percent of the third; every rod pattern is octant symmetric; and the group with the highest key (ARO power over the Haling target by default, or ARO power or k-inf on request) gets the deepest rods, in both modes.
9. The Haling target shape reproduces itself within 0.01 in relative power as the end-of-cycle ARO shape, in the base core and the 764-assembly core.
10. The critical search holds hot k-eff at $k_{crit}$ within the tolerance, and `solve_core` on the rodded k-inf map gives the same k-eff and power.
11. With control disabled, the shapes used for the limits are the ARO shapes.
12. The base core and each larger variant (Appendices C and D) load with the stated number of positions and an outline symmetric about the diagonal, and evaluate to finite results.
13. The reference pattern of each core loads 40 percent fresh fuel and an equal number of once-burned assemblies, places twice-burned fuel on every outer-boundary position, places no two fresh assemblies face to face within the quarter, and decodes back from `ToyBWR.reference_keys`; every fuel type carries gadolinium.

## 9.2 Independent Check

The independent check described in this section and in Sections 9.3 and 9.4 ran on an earlier version of the model.  That version had a core of 156 assemblies (39 in the quarter) with an inventory that included an unpoisoned fuel type, k-inf lines of lower reactivity, three thermal limits (MFLCPR with an OLMCPR of 1.38, a planar linear heat generation rate limit and an RPF limit) and a rod rule that inserted the blades between the highest-power bundles first, without octant symmetry.  The nodal solver, the reactivity-model form, the critical-search method and the interface have not changed since, and the unit tests of Section 9.1 pass on the current version.  However, the developers have not rerun the physics-trend checks on the current data.

The developers built the base model as a proof of concept, in which one agent built the model and a second agent, which did not build it, planned its checks from the requirements, reran everything from the instructions alone in a fresh copy and set the verdict by a fixed rule (Reference 12).  The check ran twice; the second round followed a repair that added the control-rod treatment.  Table 9 summarizes the second round for the requirements on the model itself.

Table: **Table 9.**  Results of the independent check (round 2).

| Requirement | Result | Outcome |
|----------|----------|---|
| Cheap: 19,100 evaluations in 60 s or less on one core | 13.8 to 17.3 s | pass |
| Interface: the instances run inside an existing optimization harness with no change to the optimizers | all ten optimizers in the harness ran; their files unchanged | pass |
| Physics trends: fresh fuel in place of thrice-burned fuel raises cycle length; fresh fuel on the periphery lowers it; reactive fuel in one control cell worsens the cold SDM | 10 of 10, 5 of 5 and 3 of 3 cases | pass |
| Physics trend: clustering fresh assemblies raises peaking and worsens MFLCPR and the planar linear heat generation rate ratio | 6 of 6 cases with four fresh assemblies; 1 of 2 cases with eight | fail |
| Two-mode reactivity model and nodal solution | see below | pass |
| Constraints bind but can be met | 91.2% of 2,000 random patterns infeasible; feasible patterns that meet the target found | pass |
| Objectives conflict | 18 non-dominated (cycle length, cost) points; the cheapest feasible pattern (11.05 M\$) reaches only 341.6 EFPD | pass |

The physics checks of the reactivity model and the nodal solution were the most direct.  The checker wrote its own one-group, five-point finite-difference eigenvalue solver (a dense generalized eigenproblem), from the node balance and parameters stated in the instructions alone, and compared it with `solve_core` on three random k-inf maps on the quarter core and one on a 9 × 9 square with vacuum boundaries.  The k-eff values agree to between 6 × 10⁻¹³ and 5.9 × 10⁻¹², and the fluxes to within 10⁻⁹.  The k-eff and power shapes that `evaluate_patterns` uses internally agree with `solve_core` on the same maps to within 7 × 10⁻⁹ and 6 × 10⁻⁷ with all rods out, and to within the check tolerances of 10⁻⁴ and 10⁻³ with the rods found by the critical search.  The reactivity lines are linear on each segment to within 5 × 10⁻¹⁶ in the second difference, with the peak at $E_{bo}$.

## 9.3 The Clustering Trend

The one failed requirement is that clustering fresh assemblies should raise the core-wide peaking.  The developers traced the failure to the small size of the 156-assembly core and the rod treatment, not to an error in the solution.  The mechanism is as follows.  In a small core with a center-peaked flux, the position of the fresh fuel matters more to the core-wide peak than whether the fresh fuel is clustered.  Without rods, the core peak sits at BOC on a once-burned assembly at the core center, right at its gadolinium burnout peak, and moving four fresh assemblies changes that peak by less than 2 percent.  The control-rod critical search removes that BOC peak (the share of random patterns with the cycle peak at BOC falls from 36 percent to 7 percent), and the cases from the first check round now pass.  However, the hottest-first rule rods a fresh cluster first and so holds it down, and fuel that is rodded early peaks late.  Therefore, in broad samples, clustering raises the core-wide peak only about half the time.

Clustering does raise the peak among the fresh assemblies themselves in every case tried, so the local physics goes the right way.  The developers also tried a lower and a higher rod worth, depletion without the predictor-corrector and the ceiling rod mode; none made the trend robust.  Therefore, while the model reproduces the other expected trends, a user should not rely on it to penalize fresh-fuel clustering.

## 9.4 Other Known Shortcuts

The independent check also found that the first-order choice of the stuck cell (Section 4.9) misses a worse stuck cell in 16 of 200 random patterns, overstates the SDM by up to 0.029 Δk, and wrongly counts 3 of 200 patterns as meeting the SDM limit.  The power iteration uses a fixed tolerance and iteration cap and gives no warning if it stops early, and the critical search gives no warning if it fails to converge; the check found no search failure in 2,000 random patterns (16,000 states) with the earlier data.  With the current data and the limit of 16 iterations, the search reached its tolerance in every rodded state of 300 random patterns in the base core.

# 10. Reference Loading Pattern

To show the model at work, the developers evaluated the reference loading pattern of the base core (Section 4.1).  The pattern loads 24 fresh assemblies at a cost of 28.80 M\$ and reaches 701 EFPD, 81 EFPD past the 620 EFPD target.  However, it is not feasible: the PBPR reaches 1.260 (an RPF of 2.46) and the cold SDM is −0.0093 Δk, below the limit of 0.010 Δk.  The right panel of Figure 2 shows its rodded BOC power, and Figure 3 shows its cycle history.

![](figures/fig-cycle-history.png){width=92%}

**Figure 3.**  Cycle history of the reference loading pattern of the base core: hot ARO k-eff (left), with the cycle end where it crosses 1.000, and the peak rodded relative power at each state with the peak of the Haling target and the bundle power limit (right).

The results show the expected behavior of a core in which every assembly carries gadolinium.  The ARO k-eff rises from 1.062 at BOC to 1.073 at 7.5 GWd/t, because the gadolinium burnout in the fresh fuel more than offsets the depletion of the burned fuel; that rise of 0.0105 is the $R$ in the SDM.  Once the poison is gone, k-eff falls and crosses 1.000 at approximately 17.9 GWd/t.

The Haling rod rule works as intended up to the target exposure.  The Haling target of the reference pattern has a peak relative power of 1.52, and the rodded peak stays between 1.47 and 1.66 from BOC to 15 GWd/t, well inside the bundle power limit (a relative power of 1.96).  The BOC power is flat across the interior (Figure 2), with a peak of 1.58.  However, the limit is evaluated up to and including the first state at or past the target exposure, which is the state at 17.5 GWd/t.  By then the core has passed the end of the Haling cycle (15.84 GWd/t), the rods are nearly all out, and the power shape has drifted from the target, so the peak rises to 2.46 and the bundle power limit fails.  This is the excess reactivity of the reference pattern at work: a pattern that reaches the target with less excess would end its cycle closer to the Haling shape.  The SDM fails because the once-burned assemblies sit near their gadolinium burnout peak, with high cold k-inf, throughout the interior.  Therefore, the reference pattern is a conventional starting point that a designer or a search must improve, for example by trading the excess cycle length for margin.

# 11. Reproducing the Results

From the repository root:

```
pip install -r requirements.txt
python -m pytest -q tests/test_bwr_toy.py
python -m ssga.bwr_toy --random 5
python -m ssga.bwr_toy --random 5 --data ssga/data/bwr_toy_data_764.json
python docs/bwr-toy/manual/make_variants.py write
python docs/bwr-toy/manual/make_figures.py
python docs/bwr-toy/manual/make_variants.py characterize
python docs/bwr-toy/manual/build_pdf.py
```

The `make_variants.py` script writes the data files of the three cores, with their inventories and reference patterns, and computes the results quoted for each core; the `make_figures.py` script draws the figures of the base core.  The characterization of the three cores takes approximately 20 minutes on one core.  The last command rebuilds this document as a PDF.  The proof-of-concept record of the earlier 156-assembly version, with the calculations behind every check, both check rounds and the shortcuts register, is in `.quickdev/bwr-toy/bundle/` (Reference 12), and its `README.md` gives the commands that rerun it.

# 12. Future Work

Future work will build on the current model in four directions.  First, a power (void) feedback on the nodal k-inf would limit the flux tilt in the larger cores (Appendix B) and would allow a move toward a realistic operating point.  Second, a rod pattern designed by search toward the Haling target (sequence exchanges and rod depths, Reference 11), in place of the one-pass rule of Section 4.5, would follow the target more closely, including where the power falls below it.  Third, the developers plan to rerun the independent check on the current data and on the larger cores.  Fourth, a pin-power reconstruction or a two-group solution would allow local peaking to be represented directly rather than through a correlation.

# References

1. M. J. Driscoll, T. J. Downar and E. E. Pilat, *The Linear Reactivity Model for Nuclear Fuel Management*, American Nuclear Society, La Grange Park, IL, 1990.
2. J. J. Duderstadt and L. J. Hamilton, *Nuclear Reactor Analysis*, John Wiley & Sons, New York, 1976.
3. W. M. Stacey, *Nuclear Reactor Physics*, 2nd ed., Wiley-VCH, Weinheim, 2007.
4. R. D. Lawrence, "Progress in Nodal Methods for the Solution of the Neutron Diffusion and Transport Equations," *Progress in Nuclear Energy*, 17(3), 271–301, 1986.
5. K. S. Smith, "Assembly Homogenization Techniques for Light Water Reactor Analysis," *Progress in Nuclear Energy*, 17(3), 303–335, 1986.
6. L. A. Hageman and D. M. Young, *Applied Iterative Methods*, Academic Press, New York, 1981.
7. M. Dowell and P. Jarratt, "A Modified Regula Falsi Method for Computing the Root of an Equation," *BIT Numerical Mathematics*, 11, 168–174, 1971.
8. J. C. Bean, "Genetic Algorithms and Random Keys for Sequencing and Optimization," *ORSA Journal on Computing*, 6(2), 154–160, 1994.
9. N. E. Todreas and M. S. Kazimi, *Nuclear Systems, Volume I: Thermal Hydraulic Fundamentals*, 2nd ed., CRC Press, Boca Raton, FL, 2012.
10. U.S. Nuclear Regulatory Commission, *Standard Technical Specifications, General Electric BWR/4 Plants*, NUREG-1433, Volume 1, Revision 5, 2021.
11. R. K. Haling, "Operating Strategy for Maintaining an Optimum Power Distribution Throughout Life," *Proceedings of the ANS Topical Meeting on Nuclear Performance of Power-Reactor Cores*, TID-7672, U.S. Atomic Energy Commission, 1963.
12. Toy BWR core-loading model, proof-of-concept record with the independent check (rounds 1 and 2), repository `drpeteyarsky/GeneticAlgorithms`, folder `.quickdev/bwr-toy/bundle/`, November 2026.

# Appendix A. Nomenclature

| Symbol | Meaning | Units |
|----|------------|-----|
| $\alpha$ | outer-boundary albedo | — |
| $b$ | k-inf slope after poison burnout | per GWd/t |
| $\beta_{out}$ | normalized leakage coefficient of one outer face | — |
| $c$, $s$, $cv$ | critical criterion, nice-to-have, constraint violation | EFPD, M\$ or ratio, — |
| $D$, $\Sigma_a$ | one-group diffusion coefficient and absorption cross section | cm, 1/cm |
| $E$, $E_{bo}$ | assembly exposure, poison burnout exposure | GWd/t |
| $h$ | node width | cm |
| $k$ | eigenvalue (k-eff) | — |
| $k_0$, $k_{peak}$ | hot k-inf at zero exposure and at poison burnout | — |
| $k_{crit}$, $k_{target}$ | critical-search eigenvalue and cycle-end eigenvalue | — |
| $L$ | cycle length (core-average exposure) | GWd/t |
| $M^2$ | migration area, $D/\Sigma_a$ | cm² |
| $p_i$ | relative power of node $i$ (mean 1) | — |
| $R$ | reactivity rise over the cycle (Equation 13) | Δk |
| $P_{assy}$, $P_{lim}$ | core-average bundle power, bundle power limit (Equation 12) | MWt |
| $f_g$, $\kappa_g$ | rod insertion fraction of rod group $g$; ratio of its ARO power to its Haling target power | — |
| $p^H$ | Haling target power shape (Equation 6) | — |
| $w$ | width of the rod band below the ceiling (Equation 7) | — |
| $W$ | hot rod worth | Δk-inf |
| $x$ | rod-search parameter (Equation 7) | — |

# Appendix B. Larger Cores: Approach and Comparison

The purpose of Appendices B to D is to describe two variants of the toy model for BWR cores of 560 and 764 assemblies, to compare them with the base core of 240 assemblies, and to state how far each one can be used.  The developers built the variants to test whether a larger core, with the same physics and data, gives a usable test problem of a realistic size.

## B.1 How the Variants Are Built

Each variant keeps every physics model and every fuel, diffusion, cycle, limit and control-rod parameter of the base core (Sections 4 to 6), and changes only three things:

1. **The core outline.**  Each variant gives its outline as a list of row lengths, `quarter_row_lengths`, in the `geometry` section of its data file.  The developers built every outline, including the base outline, by adding nodes in order of distance from the core center, while keeping the outline a staircase that is symmetric about the diagonal.
2. **The candidate inventory.**  Each batch holds the same share of the positions as in the base core: fresh fuel for 50 percent of the positions (types A and B in equal numbers), and once-burned and twice-burned batches of 40 percent of the positions each.  The exposures of the burned assemblies are drawn uniformly over the base ranges (15 to 19 and 31 to 37 GWd/t) with a fixed seed for each size.
3. **The reference loading pattern.**  The rules of Section 4.1 apply unchanged: 40 percent fresh fuel in a checkerboard with once-burned fuel in the interior, and twice-burned fuel on the periphery.  In the larger cores, the outer-boundary positions are fewer than the twice-burned assemblies that a 40 percent reload leaves room for (19 of 28 in the 560-assembly core and 21 of 39 in the 764-assembly core), so the twice-burned assemblies also fill the outermost positions of the next ring inward.  Where the checkerboard does not give exactly 40 percent fresh fuel, the outermost interior positions change from fresh to once-burned, or the reverse, until it does.

The script `docs/bwr-toy/manual/make_variants.py` writes the data files of all three cores (`ssga/data/bwr_toy_data.json`, `bwr_toy_data_560.json` and `bwr_toy_data_764.json`) and computes every result quoted in these appendices.  The model reads a variant through its data file:

```python
from ssga.bwr_toy import ToyBWR
m = ToyBWR("ssga/data/bwr_toy_data_764.json")
results = m.evaluate_patterns(m.decode(keys))     # keys: (P, 247) array in [0, 1]
reference = m.evaluate_patterns(m.reference_pattern[None])
```

The command line takes the same file through `--data`.  The ready-made problem instances of Section 8 use the base core only.

![](figures/fig-variants.png){width=90%}

**Figure 4.**  Quarter-core outlines of the base core and the two variants, drawn to the same scale (rows and columns from the symmetry planes; shading alternates between 2 × 2 control cells).

## B.2 How the Cores Were Characterized

For each core size, the developers computed five sets of results: the geometry; the k-eff, RPF and dominance ratio of a uniform core with a hot k-inf of 1.10 (i.e., the flux shape that leakage alone gives); the results of the reference loading pattern; the cycle length and constraint violations of 300 random loading patterns; and the best pattern from one optimization run of 19,100 evaluations.  The optimization run only shows whether patterns that meet the target and every limit can be found with a modest search; it does not bound what a longer or better search could find.

## B.3 Comparison

Table B-1 compares the three core sizes.

Table: **Table B-1.**  Comparison of the base core and the two variants.

| Property | 240 (base) | 560 | 764 |
|------------|----|----|----|
| Positions in the quarter core | 60 | 140 | 191 |
| Control cells in the quarter core | 17 | 39 | 52 |
| Candidate assemblies (fresh) | 78 (30) | 182 (70) | 247 (95) |
| Equivalent core diameter | 2.66 m | 4.07 m | 4.75 m |
| Uniform core: hot k-eff at k-inf 1.10 | 1.0753 | 1.0882 | 1.0909 |
| Uniform core: RPF | 1.75 | 1.87 | 1.94 |
| Hot dominance ratio (uniform core) | 0.927 | 0.963 | 0.972 |
| Cost per pattern (batch of 300, one core) | 2.3 ms | 12 ms | 31 ms |
| Reference pattern: cycle length | 701 EFPD | ≥ 880 EFPD | ≥ 880 EFPD |
| Reference pattern: PBPR; RPF; SDM (Δk) | 1.260; 2.46; −0.0093 | 1.316; 2.58; −0.0043 | 1.536; 3.01; −0.0018 |
| Random patterns: median cycle length | 522 EFPD | 637 EFPD | 686 EFPD |
| Random patterns: median RPF | 2.38 | 4.19 | 5.49 |
| Random patterns violating a limit | 90% | 100% | 100% |
| Best pattern of one search: cycle length; fresh assemblies | 625 EFPD; 26 | 608 EFPD; 59 | 594 EFPD; 72 |
| Best pattern of one search: PBPR; RPF; $cv$ | 0.997; 1.95; 0 | 0.999; 1.95; 0 | 1.023; 2.00; 0.023 |

The results show two opposing trends.  First, leakage falls as the core grows, so the same fuel gives a longer cycle: the median cycle length of random patterns rises from 522 EFPD in the base core to 637 EFPD in the 560-assembly core and 686 EFPD in the 764-assembly core.  The reference patterns of both larger cores reach 880 EFPD, the longest cycle the model reports (two steps past the last depletion state, Section 4.7), so their true cycle length is longer still.  Second, the power peaking grows with core size.  The uniform-core RPF rises from 1.75 to 1.94, because the flux shape of a larger core with the same reflector albedo approaches the shape of a bare core, and the median RPF of random patterns rises from 2.38 to 5.49.  This is because the dominance ratio rises toward 1 as the core grows (i.e., the core becomes loosely coupled), so a local excess of reactivity produces a large tilt in the flux.  In a real BWR, the strong negative void feedback lowers the reactivity of a node as its power rises and limits that tilt; the toy model does not represent void feedback (Section 5.2).

The Haling rod rule (Section 4.5) limits that tilt where the loading allows it.  The reference patterns, which are balanced checkerboards, stay much closer to their Haling targets than random patterns do: their PBPR is 1.260, 1.316 and 1.536 in the three cores, and in each core the peak is set late in the cycle, after the target exposure, when the rods are nearly out.  The reference patterns of all three cores also fail the SDM limit, by less in the larger cores.  One search of 19,100 evaluations found a feasible pattern that meets the target in the base core, a feasible pattern 12 EFPD short of the target in the 560-assembly core, and a pattern 26 EFPD short of the target in the 764-assembly core that misses the bundle power limit by 2 percent ($cv$ = 0.023).  With the earlier rule that rodded the highest-power cells first, without octant symmetry, the best patterns of the same search missed the limits by much more in the larger cores (a constraint violation of 0.024 and 0.394).

Therefore, all three cores are usable as constrained problems with the Haling rod rule: the base core is the easiest, and the 560- and 764-assembly cores are close enough to feasibility that a longer search would likely meet the target and every limit.  The larger cores are also usable as test cases for the nodal solver on larger, more loosely coupled cores.  The missing void feedback still matters most in the 764-assembly core.

# Appendix C. 560-Assembly Variant

The 560-assembly variant has 140 positions in the quarter core, with row lengths of 13, 13, 13, 13, 13, 12, 12, 11, 10, 10, 8, 7 and 5, and 39 control cells.  Its data file is `ssga/data/bwr_toy_data_560.json`, and Table C-1 gives its inventory.

Table: **Table C-1.**  Candidate inventory of the 560-assembly variant (quarter core).

| Batch | Count | Fuel types | BOC exposure (GWd/t) | In the reference pattern |
|---|---|---|---|---|
| Fresh | 70 | 35 A, 35 B | 0 | 56 (28 A, 28 B) |
| Once-burned | 56 | 28 A, 28 B | 15.02 to 18.99 | 56 |
| Twice-burned | 56 | 28 A, 28 B | 31.01 to 36.95 | 28 (19 on the outer boundary, 9 in the next ring) |

A uniform core has a hot k-eff of 1.0882 at a k-inf of 1.10 and an RPF of 1.87, and the hot dominance ratio is 0.963.  The octant rule gives 22 rod groups.  The reference pattern costs 67.20 M\$ and reaches at least 880 EFPD; its PBPR is 1.316, its RPF 2.58 and its SDM −0.0043 Δk.  Random patterns reach a median of 637 EFPD, and every one violates the bundle power limit, with a median RPF of 4.19.  The best pattern of one optimization run loads 59 fresh assemblies (70.70 M\$) and reaches 608 EFPD, 12 EFPD short of the target, with a PBPR of 0.999 (an RPF of 1.95) and an SDM of 0.0481 Δk; it meets every limit.  The critical search reached its tolerance in every rodded state of the random sample.  One evaluation costs approximately 12 ms per pattern, so a search of 20,000 evaluations takes approximately 4 minutes on one core.  Therefore, the 560-assembly variant is usable as a constrained problem.

# Appendix D. 764-Assembly Variant

The 764-assembly variant has 191 positions in the quarter core, with row lengths of 16, 16, 15, 15, 15, 15, 14, 14, 13, 12, 11, 10, 9, 8, 6 and 2, and 52 control cells.  Its data file is `ssga/data/bwr_toy_data_764.json`, and Table D-1 gives its inventory.

Table: **Table D-1.**  Candidate inventory of the 764-assembly variant (quarter core).

| Batch | Count | Fuel types | BOC exposure (GWd/t) | In the reference pattern |
|---|---|---|---|---|
| Fresh | 95 | 48 A, 47 B | 0 | 76 (38 A, 38 B) |
| Once-burned | 76 | 38 A, 38 B | 15.01 to 18.99 | 76 |
| Twice-burned | 76 | 38 A, 38 B | 31.02 to 36.67 | 39 (21 on the outer boundary, 18 in the next ring) |

A uniform core has a hot k-eff of 1.0909 at a k-inf of 1.10 and an RPF of 1.94, and the hot dominance ratio is 0.972, the highest of the three sizes.  Because the uniform-core dominance ratio plus the usual margin exceeds the cap of 0.995 on the Chebyshev bound (Section 4.4), the accelerated solver runs at the cap; the developers confirmed on the earlier data that it still agrees with the plain power method within 10⁻⁸ in k-eff on 20 random patterns.  The core has 29 rod groups.  The reference pattern costs 91.20 M\$ and reaches at least 880 EFPD; its PBPR is 1.536, its RPF 3.01 and its SDM −0.0018 Δk.  Random patterns reach a median of 686 EFPD, and every one violates the bundle power limit, with a median RPF of 5.49.  The best pattern of one optimization run loads 72 fresh assemblies (86.60 M\$) and reaches 594 EFPD, with a PBPR of 1.023 (an RPF of 2.00) and an SDM of 0.0464 Δk ($cv$ = 0.023).  One evaluation costs approximately 31 ms per pattern, so a search of 20,000 evaluations takes approximately 10 minutes on one core.  Therefore, the 764-assembly variant is the hardest of the three, and it is the variant in which the missing void feedback matters most, but one search came within 2 percent of the bundle power limit.
