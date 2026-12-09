---
title: "Toy Boiling Water Reactor Core-Loading Model"
subtitle: "Theory, Verification and Reference for the Package toybwr, Model Version 2.2.0"
date: "December 2026"
---

# 1. Summary

The purpose of the current work is to document the toy boiling water reactor (BWR) core-loading model, which is the Python package `toybwr`, at model version 2.2.0.  The model is a computationally cheap surrogate of BWR reload design, built so that methods for loading-pattern design and optimization can be developed and tested without the cost of a production core simulator.  It serves any optimizer: a genetic algorithm that scores many loading patterns in each call is one use, and an optimizer that scores one loading pattern at a time, such as simulated annealing, is another.  This document gives the physics the model represents, states the assumptions and simplifications behind it, states where each key input comes from, describes the package and its interface, and states where its answers can and cannot be trusted.  A separate user guide, `docs/bwr-toy/user-guide/bwr-toy-user-guide.md`, shows each task step by step, with code that runs.  The model gives the flavor of the real problem, with a requirement on cycle length, hard operating limits, and secondary performance measures (fresh-fuel cost and thermal margin) that conflict with the cycle length.  It does so at a cost of about 2 to 3 ms per loading pattern for the base core of 240 assemblies, on the developers' machine, when the patterns are scored in batches.

The developers built the model as a chain of simple physics models.  A two-mode form of the linear reactivity model (Reference 1) gives the hot infinite multiplication factor (i.e., k-inf) of each assembly as a function of exposure, with the gadolinium burnable absorber suppressing reactivity early in life and then burning out.  A two-dimensional (2D), one-group, coarse-mesh finite-difference diffusion solve with one node per assembly (References 2 and 3) gives the core effective multiplication factor (i.e., k-eff) and the radial flux and power.  The model computes a Haling target power distribution for each loading pattern, and at each depletion state a critical search inserts control blades, in octant-symmetric pairs, where the power most exceeds that target, until the hot core is critical.  The rodded power shape drives the depletion and the thermal limit.  In version 2.0.0, a fully inserted blade lowers the hot k-inf of each assembly next to it by 0.22, a value taken from published lattice calculations (Section 5).  The model uses one surrogate thermal limit, the peak bundle power ratio (PBPR), which is the peak bundle power over the cycle divided by an assumed bundle power limit of 9.0 MWt, and one shutdown limit, the cold shutdown margin (SDM) with a stuck rod.  It also reports the radial peaking factor (RPF).

Each core comes with a reference loading pattern that loads 40 percent fresh fuel, places fresh and once-burned assemblies in a checkerboard in the interior, and places twice-burned assemblies on the periphery.  Every assembly carries gadolinium.  In the base core, the reference pattern reaches 717 EFPD against a target of 620 EFPD, and the Haling rod rule holds its peak power near the Haling target up to the target exposure.  However, it violates the bundle power limit late in the cycle (PBPR of 1.296), although it meets the SDM limit (SDM of +0.0141 Δk).  Therefore, it is a starting point for loading-pattern design rather than a finished design.  Appendices B to D describe variants of the model for cores of 560 and 764 assemblies, which keep the same physics, data and reference-pattern rules with larger core outlines.  The larger cores give longer cycles for the same fuel, because they leak less, but without void feedback their power peaking grows with core size.  The Haling rod rule holds much of that peaking down: in version 2.0.0, five searches with different random seeds found feasible patterns from 0 to 77 EFPD short of the target in the 560-assembly core, and patterns that miss the bundle power limit by 0.6 to 31 percent in the 764-assembly core.  Therefore, all three cores are usable as constrained loading problems, with the larger cores the harder ones.

The diffusion solve matches an independent dense eigenvalue solution to within 6 × 10⁻¹² in k-eff, and the model's own tests pass.  An earlier version of the model, with a 156-assembly core, passed an independent check of all but one of the requirements set for it (Section 10.2).  Therefore, while the model is a toy whose numbers are not plant numbers, it is a fair test problem with realistic conflicting objectives, with the assumptions and limitations stated in Sections 6 and 12.

The rest of this document describes the role of the model (Section 2), its structure (Section 3) and theory (Section 4), where its key inputs come from (Section 5), its assumptions and simplifications (Section 6), its input data (Section 7), the package, its interface and its outputs (Section 8), and its use as an optimization test problem (Section 9).  Section 10 gives the verification results, Section 11 works through the reference loading pattern, Section 12 states the known limits of the model's calculation, and Sections 13 and 14 cover how to reproduce the results and future work.  Appendices B to D describe the larger cores, Appendices E to G give the diffusion parameters, the CPR-equivalent bundle power and the research rationale, Appendix H states what changed in versions 2.0.0, 2.1.0 and 2.2.0, Appendix I is the glossary, and Appendix J describes the fuel-type library of 40 further fuel types, with the curve of every type, the basis for how the developers derived the curves, and the assembly loadings of every fuel type.  The programmer's manual, `docs/bwr-toy/programmers-manual/bwr-toy-programmers-manual.md`, describes how the code implements the theory and method of this document.

# 2. Background and Role of the Model

In BWR reload design, the designer chooses which assemblies to load from a candidate inventory and where to place them.  The loading pattern must reach a target cycle length, must meet the thermal limits and the shutdown margin at every point in the cycle, and should do so at low cost or with large thermal margin.  These goals conflict: every additional fresh assembly buys cycle length but costs money, and placing reactive fuel in the high-importance center of the core raises both the cycle length and the power peaking.  The number of possible loading patterns is large, so designers rely on search and optimization methods, and each candidate pattern needs a core simulation to evaluate it.

A production core simulator is too expensive for the thousands to millions of evaluations that the development of a search method needs.  Therefore, the toy model keeps the structure of the reload problem and replaces each expensive piece of a real core simulator with the simplest model that still gives the right trend.  The developers built it under four constraints.  The model must be cheap enough to evaluate thousands of loading patterns in seconds, and it must expose a simple interface that any optimizer can call.  Its physics must be grounded in the linear reactivity model and a diffusion solution, rather than in an arbitrary analytic function, and every simplification must be stated.

The model is a package of its own, `toybwr`, with its data files, its tests and its command line.  It holds no optimizer and keeps no state between calls, so any search method can drive it, one loading pattern at a time or many at once (Sections 8 and 9).

# 3. Model Overview

One evaluation takes a batch of P candidate loading patterns, where P is the number of loading patterns in the batch, 1 or more, and returns, for each, the cycle length, the bundle power and shutdown-margin results, the fresh-fuel cost and the normalized constraint violation.  The whole calculation is vectorized over the batch, so that one call evaluates many patterns at once; a batch of one is a normal way of working too.  Table 1 lists the steps.

Table: **Table 1.**  Steps of one evaluation of the toy model.

| Step | What the model does | Code |
|--|--------------|--------|
| 1 | Decode the random keys into a loading pattern (which 60 of the 78 candidates are loaded, and where); skipped when the optimizer passes loading patterns directly | `ToyBWR.decode` |
| 2 | Compute the nodal hot k-inf from the fuel type and exposure (two-mode linear reactivity) | `kinf_two_mode`, `ToyBWR.kinf_hot` |
| 3 | Solve the hot all-rods-out (ARO) core for k-eff and flux (one-group coarse-mesh finite-difference diffusion) | `ToyBWR.state_solve` |
| 4 | Insert octant-symmetric rod groups where the power most exceeds the Haling target, until hot k-eff is 1.000 (critical search) | `ToyBWR.haling_shape`, `ToyBWR.critical_search` |
| 5 | Evaluate the peak bundle power and the RPF on the rodded power shape | `ToyBWR.evaluate_patterns`, `ToyBWR.evaluate_loading` |
| 6 | Deplete each node by its rodded power (predictor-corrector) and repeat steps 2 to 5 for seven steps | `ToyBWR.evaluate_patterns`, `ToyBWR.evaluate_loading` |
| 7 | Find the cycle length where the ARO k-eff falls to 1.000 | `ToyBWR._cycle_length` |
| 8 | Solve the cold core with all rods in except a stuck cell for the SDM | `ToyBWR.evaluate_patterns`, `ToyBWR.evaluate_loading` |
| 9 | Form the cycle-length shortfall, the secondary measures and the normalized constraint violations | `ToyBWR.evaluate_patterns`, `ToyBWR.evaluate_loading` |

`evaluate_patterns` takes loading patterns as candidate ids, one per position; `evaluate_loading` takes them as a fuel type and an exposure per position.  Both run the same steps 2 to 9.  The standalone function `solve_core` exposes the diffusion solve of step 3 for any 2D k-inf map, so it can be used and tested on its own.  Section 8 lists every public name.

# 4. Theory

## 4.1 Geometry, Inventory and Reference Loading Pattern

The toy core is a quarter core with mirror symmetry along row 0 and column 0.  Each node represents one assembly, 15.24 cm wide, and the quarter core holds 60 fuel nodes, which corresponds to a full core of 240 assemblies.  The data file gives the outline as a list of row lengths (9, 9, 8, 8, 7, 7, 6, 4 and 2 nodes from the symmetry plane outward), which forms a staircase that is symmetric about the diagonal (i.e., octant symmetry, as in a real core).  A **control cell** is the group of four assemblies around one cruciform control blade.  The blades are centered on the core: one blade sits at the core center, so the first control cell of the quarter core holds one node, the cells along each symmetry plane hold two nodes, and the interior cells hold four.  In the full core, each of these cells holds four assemblies.  Near the edge of the core, some cells hold fewer than four assemblies in the full core.  These edge cells have no blade, and their assemblies are never rodded.  The base core has 22 control cells in the quarter, of which 17 have a blade, and 11 of its 60 nodes are never rodded.  The left panel of Figure 1 shows the layout, the fixed loading order and the control cells.

![](figures/fig-geometry.png){width=96%}

**Figure 1.**  Quarter-core layout of the base core.  Left: the number in each node is its place in the fixed center-outward loading order (1 = the most central position), and thick lines outline the control cells.  The shaded cells have a blade: the center cell (one node in the quarter core, blue), the cells on a symmetry plane (two nodes, orange) and the interior cells (four nodes, pale blue).  The hatched grey nodes belong to the edge cells without a blade, and they are never rodded.  The base core has 22 cells in the quarter: 1 center cell, 8 plane cells and 8 interior cells with a blade, and 5 edge cells, holding 11 nodes, without one.  Right: the reference loading pattern (A and B = fresh assemblies of types A and B, 1 = once-burned, 2 = twice-burned).

The candidate inventory holds 78 assemblies, more than the 60 positions, so that a loading pattern decides both which assemblies are loaded and where they go (Table 2).  The inventory holds the whole once-burned and twice-burned batches of a core that reloads 40 percent of its assemblies each cycle (24 assemblies each in the quarter), and fresh assemblies for a reload fraction of up to 50 percent.  Every fresh assembly carries gadolinium.  All data are made up; the developers chose them to lie in a plausible range for a BWR and then tuned the operating point so that the limits bind (Section 6).  Section 5 states, for each key input, how far published sources back it.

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

A loading pattern is a permutation problem: it chooses 60 of the 78 candidates and orders them over the positions.  To let optimizers that search a continuous space handle it, the developers encoded the loading pattern with "random keys" (Reference 8) (i.e., an encoding of a loading pattern as a real vector, with one key $x_m \in [0, 1]$ per candidate assembly $m$, decoded by sorting).  The decoder sorts the 78 keys in ascending order, loads the 60 candidates with the smallest keys and places them in the fixed center-outward order of Figure 1: the candidate with the smallest key goes to position 1, the next to position 2, and so on.  The remaining 18 candidates are not loaded.  Positions at the same radius are ordered by row and then by column.

Every key vector therefore decodes to a valid pattern, with no repair step and no duplicate assemblies, so that any optimizer that proposes vectors in a box can search the problem.  The function `encode` inverts the decoding: it returns one key vector that decodes to a given pattern, which is useful for starting a search from a known pattern or testing a hand-built pattern.  An optimizer that works on loading patterns directly, for example one that swaps two assemblies at each move, can skip the keys and call `evaluate_patterns` or `evaluate_loading` (Section 8).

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

with $s_0 = 0.030$ and $s_1 = 0.0003$ per GWd/t for both fuel types.  The developers chose the parameters to be roughly representative of BWR lattices at a void fraction of 45 percent with all rods out, the average condition of the core during operation.  Both fuel types carry gadolinium.  Type A starts lower and burns out later than type B, and it reaches a higher peak because of its higher enrichment (4.2 against 3.6 wt% U-235).  At the same enrichment, more gadolinia gives a later and lower peak (Appendix J, Reference J1).  The values are made up for the toy model and are not taken from any lattice calculation (Section 5, rows 9 to 11).  Table 3 gives the parameters, and the left panel of Figure 2 shows the two lines.  Appendix J gives the curves of the 40 types of the fuel-type library, which a user can choose as fresh fuel (Section 8.1).

Table: **Table 3.**  Two-mode linear reactivity parameters (hot, 45 percent void, rods out).

| Type | $k_0$ | $E_{bo}$ (GWd/t) | $k_{peak}$ | $b$ (per GWd/t) |
|---|---|---|---|---|
| A | 1.04 | 12.0 | 1.21 | 0.0090 |
| B | 1.07 | 9.0 | 1.17 | 0.0095 |

![](figures/fig-kinf-and-power.png){width=96%}

**Figure 2.**  Two-mode linear reactivity model at 45 percent void (left) and the rodded beginning-of-cycle (BOC) radial power distribution of the reference loading pattern of the base core (Section 11) in the quarter core (right; row and column 0 lie on the symmetry planes), in version 2.0.0.

## 4.4 Two-Dimensional One-Group Coarse-Mesh Finite-Difference Diffusion

The core k-eff and the radial flux come from a one-group, 2D, coarse-mesh finite-difference diffusion solve with one node per assembly (References 2 and 3).  It is the older, uncorrected coarse-mesh form, not one of the nodal methods used in production core simulators (Reference 4).  Every node has the same diffusion coefficient $D$ and absorption cross section $\Sigma_a$; only k-inf varies from node to node, so the production term $\nu\Sigma_f$ of node $i$ is $k_{\infty,i}\Sigma_a$.  The neutron balance in node $i$, divided by $\Sigma_a h^2$, is

$$
\phi_i + \frac{L^2}{h^2}\sum_{j \in N(i)} (\phi_i - \phi_j) + \beta_{out}\, n_{out,i}\, \phi_i = \frac{k_{\infty,i}}{k}\,\phi_i
\tag{3}
$$

where $\phi_i$ is the flux in node $i$, $N(i)$ is the set of fuel nodes that share a face with node $i$, $L^2 = D/\Sigma_a$ is the diffusion area and $h$ is the node width.  In the leakage term, $n_{out,i}$ is the number of faces of node $i$ on the outer core boundary and $\beta_{out}$ is the normalized leakage coefficient of one outer face, and $k$ on the right-hand side is the eigenvalue (i.e., k-eff).  Faces on the symmetry planes carry zero net current and add no term.

The outer boundary replaces the reflector with an albedo $\alpha$ (i.e., the ratio of the partial current returning into the core to the partial current leaving it).  The net current through the surface is then $J = \gamma\,\phi_s$, with $\gamma = (1 - \alpha)/[2(1 + \alpha)]$ and $\phi_s$ the surface flux.  The developers coupled this to a half-node diffusion term from the node center to the surface, $J = (2D/h)(\phi_i - \phi_s)$.  Eliminating $\phi_s$ gives

$$
\beta_{out} = \frac{1}{\Sigma_a h}\,\frac{d\,\gamma}{d + \gamma}, \qquad d = \frac{2D}{h}
\tag{4}
$$

An albedo of 1 is a reflective boundary ($\beta_{out} = 0$), and an albedo of 0 is a vacuum (Marshak) boundary (Reference 2).  Table 4 gives the hot and cold parameters, and Appendix E compares them with published two-group values.  With the hot values, $L^2/h^2 = 0.431$ and $\beta_{out} = 0.165$.

Table: **Table 4.**  One-group diffusion parameters.

| Parameter | Hot | Cold |
|---|---|---|
| Diffusion coefficient $D$ | 1.30 cm | 1.10 cm |
| Absorption cross section $\Sigma_a$ | 0.0130 /cm | 0.0156 /cm |
| Diffusion area $L^2 = D/\Sigma_a$ | 100 cm² | 70.5 cm² |
| Outer-boundary albedo $\alpha$ | 0.85 | 0.85 |
| Node width $h$ | 15.24 cm | 15.24 cm |

In matrix form, Equation 3 is a generalized eigenvalue problem (Reference 2), $\mathbf{A}\boldsymbol{\phi} = k^{-1}\,\mathrm{diag}(\mathbf{k}_\infty)\,\boldsymbol{\phi}$, where the loss matrix $\mathbf{A}$ is symmetric and depends only on the geometry and the diffusion parameters.  The model builds $\mathbf{A}$ once for the hot core and once for the cold core and stores its inverse, so that each power iteration is one small matrix product:

$$
\boldsymbol{\phi}^{(n+1)} \propto \mathbf{A}^{-1}\,\mathrm{diag}(\mathbf{k}_\infty)\,\boldsymbol{\phi}^{(n)}, \qquad k = \frac{\sum_i \left[\mathbf{A}^{-1}\mathrm{diag}(\mathbf{k}_\infty)\boldsymbol{\phi}\right]_i}{\sum_i \phi_i}
\tag{5}
$$

The iteration stops when the largest change of the mean-1 flux between two iterations falls below the tolerance.  Inside an evaluation, the model accelerates the power method with Chebyshev semi-iteration (Reference 6), which assumes that the dominance ratio of every loading pattern lies below an upper bound $\beta$.  The model sets $\beta$ to the dominance ratio of a uniform core plus a margin of 0.03 (0.957 hot and 0.975 cold), capped at 0.995, and warm-starts each solve from the flux of the previous one.  The unit tests confirm that the accelerated and plain power methods agree to within 10⁻⁶ in k-eff (Section 10.1).  Some loading patterns, mostly with rods in, have a dominance ratio above $\beta$; Section 12.1 states what that does to their flux.  All the loading patterns of one call share one stopping test, which Section 12.2 discusses.

The relative power in node $i$ is $p_i = k_{\infty,i}\,\phi_i$, normalized to a mean of 1 over the fuel nodes, and the RPF is the largest $p_i$.  This follows from the uniform $\Sigma_a$: the fission rate is proportional to $\nu\Sigma_f\phi$, and $\nu\Sigma_f$ is proportional to k-inf.

**The name of the solve.**  The model computes k-eff and the power shape with a coarse-mesh finite-difference diffusion solve (one node per assembly, no nodal correction).  Each assembly is one node of a one-group, two-dimensional diffusion problem, neighboring nodes are coupled by a plain finite-difference term, and no finer (nodal or transport) solution corrects that coupling.  The brief for this model calls the solve "CMFD", short for coarse-mesh finite difference.  In this document, "CMFD" means only the plain solve described above.  In the reactor physics literature, "CMFD" usually means something else: an acceleration method in which the coupling terms of the coarse-mesh problem are corrected so that its answer matches a more accurate nodal or transport solution, which goes back to Smith (1983) (Appendix G, R18, R19, R20).  The model's solve is not CMFD acceleration in that sense; it is the older, uncorrected coarse-mesh approach.  Early BWR core simulators, such as GE's FLARE (R29), fitted their adjustable parameters to plant measurements (R28); as the developers describe them, they used about one node per assembly.  Therefore, a user who knows the term from the literature should not expect nodal-level accuracy from this model.  Section 12.3 states the coarse-mesh error in plain numbers.

**The solve method in use.**  The solve method is the numerical procedure that finds k-eff and the flux of the coarse-mesh problem; changing it does not change the problem being solved.  Version 2.2.0 uses power iteration with Chebyshev acceleration, the same method as earlier versions.  Power iteration repeats a flux update until the flux stops changing, and Chebyshev acceleration combines successive updates so that the solve converges in far fewer steps.  The developers timed other methods and kept this one; Appendix G explains why.

## 4.5 Control Rods, the Haling Target and the Critical Search

A real BWR holds the core critical during the cycle with control rods and shapes the power with the rod pattern.  A common design goal for the rod pattern is the Haling power distribution (Reference 11): the power shape that, if held constant through the whole cycle, reproduces itself as the all-rods-out (ARO) shape at the end of the cycle.  Haling showed that operating near this shape minimizes the peak power over the cycle for a given loading.  Therefore, the toy model computes a Haling target shape for each loading pattern and, at each depletion state, inserts rods where the power most exceeds that target, by as much as needed to hold the core critical.

The Haling target $p^H$ is the solution of the fixed-point problem

$$
p_i^H = \frac{\left[k_{\infty,i}^{hot}\,\phi_i\right]_{\,E = E^{(0)} + p^H E_{target}}}{\text{mean over } i}
\tag{6}
$$

where $E^{(0)}$ is the BOC exposure of each node, $E_{target} = 15.84$ GWd/t is the target cycle exposure (Section 4.7), and the bracket is the ARO power shape of the core with every node depleted at the constant shape $p^H$ to the end of the cycle.  The model solves Equation 6 by damped fixed-point iteration from a flat shape, with a damping factor of 0.1 and 60 iterations.  The unit tests confirm that the result reproduces itself within 0.01 in relative power (Section 10.1).

The rod pattern keeps octant symmetry.  The model pairs each control cell that has a blade with its mirror image across the core diagonal into one rod group, and both cells of a group always share one insertion fraction; a cell on the diagonal forms a group by itself.  The cells without a blade belong to no group, and the rod search never inserts a rod into their nodes.  The base core has 17 bladed control cells in the quarter and 10 rod groups.  At each depletion state, the model first solves the hot core with all rods out and forms, for each rod group $g$, the ratio $\kappa_g$ of the mean ARO relative power of the bundles in the group to their mean Haling target power.  It then rods every group whose ratio lies within a band of width $w = 0.4$ below the current ceiling, in proportion to its excess:

$$
f_g = \min\!\left[1, \max\!\left(0,\; \frac{\kappa_g/\kappa_{max} - 1 + x}{w}\right)\right]
\tag{7}
$$

where $\kappa_{max}$ is the largest ratio in the core and $x \in [0, 1 + w]$ is the search parameter.  At $x = 0$, no rods are in; as $x$ grows, the group whose power most exceeds the Haling target goes in first and deepest, and groups closer to their target follow.  The fraction is an axial-average stand-in for the rod depth, and the worth is linear in it (Section 5, row 7).  A rodded node loses $W f_g$ in hot k-inf, with a hot blade worth $W = 0.22$ (Section 5, row 5; earlier versions used 0.16, Appendix H):

$$
k_{\infty,i}^{rod} = k_{\infty,i}^{hot} - W f_{g(i)}
\tag{8}
$$

The search finds the $x$ at which the rodded hot k-eff equals the critical eigenvalue $k_{crit} = 1.000$, within 5 × 10⁻⁴, using a bracketed secant method (regula falsi, Illinois variant, Reference 7) with at most 16 iterations.  Before a bracket exists, the search extrapolates along the line through the ARO point and the last iterate.  It starts from the previous state's $x$, and patterns whose ARO k-eff is already at or below $k_{crit}$ get no rods.  The ratios $\kappa_g$ are fixed at the ARO shape of each state, so the same rod order applies throughout one search, and it changes from state to state as the fuel depletes.  The Haling target is computed once per loading pattern.  Each result reports whether the search of each state ended within its tolerance (Section 8.4).

The data file offers alternatives for testing.  The "sequence" mode inserts the rod groups fully, one after another, in the order of $\kappa_g$, so that $f_g = \min[1, \max(0, x - r_g)]$ with $r_g$ the rank of group $g$.  Setting `rank_by` to "power" orders the groups by their mean ARO power instead of the ratio to the Haling target (the highest-power-first rule of the earlier version), and "kinf" by the mean unrodded hot k-inf.  The shipped setting is the "ceiling" mode with `rank_by` "haling".

## 4.6 Depletion

The depletion runs seven steps of $\Delta E = 2.5$ GWd/t of core-average exposure, which gives eight states from 0 to 17.5 GWd/t.  The number of steps is the **depletion window** (i.e., $N$, the data key `cycle.n_steps`, 7 in every released data file).  On a problem whose choice of fresh types holds at least one library type (Section 8.1 and Appendix J), the model sets the window to 11 steps instead, which gives twelve states from 0 to 27.5 GWd/t, so that the longer cycles such fuel can give are resolved.  The default problem, and a choice of types A and B only, keep the data file's 7 steps.  The model sets the window from the choice and the data file; the data file has no key for the longer window, and `m.n_steps` gives the window of a built model.  Each node gains exposure in proportion to its rodded relative power.  To account for the change in the power shape over a step, the model uses a predictor-corrector: it first predicts the end-of-step exposures with the start-of-step shape $p_i^{(s)}$, solves the predicted end-of-step state (including its own critical search) for the shape $\tilde p_i^{(s+1)}$, and then depletes with the mean of the two:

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

If k-eff is still at or above the target at the last state, the cycle ends past the depletion window, and the model extrapolates the cycle length past the last state in two segments, with no upper limit.  The first segment follows the slope of the last step, bounded to be at least 10⁻⁴ per GWd/t downward, for up to two steps past the last state.  If k-eff is still above the target at the end of the first segment, the second segment carries the remaining excess k-eff down to the target at the steeper of the last step's slope and the linear-reactivity slope, $\lambda$ = 0.008 Δk per GWd/t (the data key `cycle.linear_slope_dk_per_GWd_t`).  With $N$ the depletion window, $k^{(N)}$ and $k^{(N-1)}$ the hot ARO k-eff at the last two states, $a$ the decline of k-eff per GWd/t over the last step, $a = \max\{[k^{(N-1)} - k^{(N)}]/\Delta E,\ 10^{-4}\}$, and $d = (k^{(N)} - k_{target})/a$ the distance past the last state on the first segment, the cycle length is

$$
L = N\,\Delta E + \begin{cases} d, & d < 2\,\Delta E \\[4pt] 2\,\Delta E + \dfrac{k^{(N)} - k_{target} - 2\,\Delta E\,a}{\max(a,\ \lambda)}, & d \ge 2\,\Delta E \end{cases}
$$

Where the last step falls at least as steeply as $\lambda$, the two segments form one straight line.  Where it falls more gently, which is the usual case while gadolinia is still burning at the last state, the second segment uses $\lambda$, so the cycle length stays finite and grows with the excess k-eff at the last state.  An extrapolated cycle length is therefore at least the exposure of the last state, $N\,\Delta E$ (684.78 EFPD with the 7-step window and 1076.09 EFPD with the 11-step window of a choice that holds a library type), and one whose first segment reaches two steps is at least $(N + 2)\,\Delta E$ (880.43 and 1271.74 EFPD).  Each result says whether its cycle length was extrapolated past the last state, `L_extrapolated`, and how far, `L_extrap_efpd` in EFPD (Section 8.4).  If k-eff never reaches the target, the model extrapolates back from the peak k-eff with the linear-reactivity slope of 0.008 per GWd/t, which can give a negative length; this keeps a gradient in the critical criterion for poor patterns.  The cycle length in effective full-power days (EFPD) is

$$
L_{EFPD} = L \times \frac{1000\,m_{HM}}{P_{assy}} = 39.13\,L
\tag{11}
$$

with an assembly mass $m_{HM}$ of 0.18 tHM and an assembly power $P_{assy}$ of 4.6 MWt.  The target is 620 EFPD, or 15.84 GWd/t.  One depletion step of 2.5 GWd/t is 97.83 EFPD.

**How far an extrapolated cycle length can be trusted.**  The extrapolation is a straight line in k-eff against exposure.  Past the last state, it knows nothing of gadolinia still to burn out, of changes in the power shape, or of the range over which the accuracy of the k-inf curves is stated (0 to 40 GWd/t, Appendix J.5).  The developers compared each extrapolated cycle length with the cycle length that the model gives when its window is made long enough (25 steps) for every cycle to end inside it, on the reference loading pattern, the regression loading patterns and 300 random loading patterns of each core.  Table 4-1 gives the error by the distance past the last state, for the default problem on all three cores together.  The extrapolation overestimates the cycle length, and it overestimates more the further it reaches: by a median of 14 EFPD within one step of the last state, and by a median of 370 EFPD at 4 to 6 steps.  For random keys with a choice of A and B only, on all three cores together, the median overestimate of the loading patterns that reach 6 steps or more past the last state is 406 EFPD.

Table: **Table 4-1.**  Error of the extrapolated cycle length against the cycle length resolved with a 25-step window: default problem, all three cores together (267 extrapolated loading patterns).  A positive error is an overestimate.

| Distance past the last state (steps) | Loading patterns | Median error (EFPD) | 95th percentile of the absolute error (EFPD) | Largest absolute error (EFPD) |
|---|---|---|---|---|
| 0 to 1 | 145 | +14 | 53 | 64 |
| 1 to 2 | 50 | +92 | 147 | 154 |
| 2 to 3 | 35 | +187 | 232 | 241 |
| 3 to 4 | 20 | +300 | 336 | 341 |
| 4 to 6 | 17 | +370 | 429 | 434 |

The error comes mainly from gadolinia.  A loading pattern that is still critical two steps past the window usually still holds unburned fresh gadolinia at the last state: on the default problem, 100% of such loading patterns on the 560-assembly core and 97% on the 764-assembly core do.  While the gadolinia burns, k-eff falls slowly, and once it has burned out, k-eff falls faster than any straight line from the window predicts.  On the default problem of the 560- and 764-assembly cores, the median decline of k-eff past the window is 0.0233 and 0.0289 Δk per GWd/t, against a median of 0.0040 and 0.0025 Δk per GWd/t over the last step and 0.008 for $\lambda$.  In addition, the largest nodal exposure at the end of a resolved cycle is 55 to 66 GWd/t, past the stated range of the curves.

An optimizer needs the order of loading patterns more than their cycle lengths.  The **Spearman rank correlation** (i.e., a measure of how well two orderings of the same loading patterns agree, 1 for the same order) between the extrapolated and the resolved cycle lengths shows how well the extrapolation ranks loading patterns.  On the default problem, it is 0.970 on the 560-assembly core and 0.962 on the 764-assembly core, over the extrapolated loading patterns, at least as good as the 0.968 and 0.952 that the capped cycle lengths of version 2.1.0 give on the same loading patterns.  On the 240-assembly core, few loading patterns of the default problem reach past the window.  On the 560- and 764-assembly cores, the extrapolation ranks loading patterns packed with fresh gadolinia fuel only coarsely: for random keys with a choice of A and B only, the Spearman rank correlation is 0.692 on the 560-assembly core and 0.526 on the 764-assembly core, against 0.373 and 0.355 for the tied cycle lengths of version 2.1.0.  On the 240-assembly core, the same choice ranks at 0.969.  A choice of all fuel types also gives loading patterns packed with fresh gadolinia fuel, like random keys with A and B, so a similarly coarse ordering should be expected on the larger cores; the developers' final calculation did not measure it.

Therefore, while a flagged cycle length that reaches far past the window says that a loading pattern is very reactive, it is not a predicted cycle length.  A long extrapolation ranks designs; it does not predict their cycle length.

## 4.8 Thermal Limit

A real BWR is operated within thermal limits, chiefly on the minimum critical power ratio and on the linear heat generation rate, that keep the fuel away from boiling transition and from cladding damage (Reference 9).  Each of these limits depends on the bundle design, the axial power shape, the flow and the exposure; the toy model replaces all of them with one surrogate limit on the bundle power.  The model assumes a single bundle power limit, $P_{lim} = 9.0$ MWt, for every bundle at every exposure, and evaluates the peak bundle power ratio:

$$
\mathrm{PBPR} = \max_{s,\,i}\;\frac{p_i^{(s)}\,P_{assy}}{P_{lim}}
\tag{12}
$$

where $p_i^{(s)}$ is the rodded relative power of bundle $i$ at state $s$ and $P_{assy} = 4.6$ MWt is the core-average bundle power.  The limit is PBPR ≤ 1, which is the same as an RPF limit of $P_{lim}/P_{assy} = 1.957$.  The maximum is taken over the depletion states up to and including the first state at or past the target exposure.  With the shipped data, that is the first eight states: all of them with the 7-step window, and eight of twelve with the 11-step window (Section 4.6).  Appendix F compares the 9.0 MWt limit with the bundle power that a typical critical-power limit would allow.

## 4.9 Cold Shutdown Margin

The cold SDM is evaluated at BOC with all rods inserted except the rods of one stuck control cell.  Every node of a bladed cell loses the cold blade worth of 0.16 in cold k-inf; the nodes of the cells without a blade, and the nodes of the stuck cell, keep their unrodded cold k-inf.  Only a cell with a blade can be stuck.  To avoid a cold solve for every cell, the model scores each bladed cell by a first-order worth estimate, the sum over its nodes of $k_\infty^{cold}\,\phi_0^2$, where $\phi_0$ is the flux of a uniform cold core, and solves only the two highest-scoring cells.  The stuck-rod k-eff $k_{stuck}$ is the larger of the two results.

The model then subtracts the reactivity rise over the cycle, $R$, which is the largest rise of the hot ARO k-eff above its BOC value as the gadolinium burns out, over the states counted for the thermal limit (Section 4.8; with the shipped data, the first eight states):

$$
\mathrm{SDM} = 1 - k_{stuck} - R, \qquad R = \max\!\left(0,\; \max_s k^{(s)} - k^{(0)}\right)
\tag{13}
$$

The limit is SDM ≥ 0.010 Δk.  The stuck-rod form follows the usual technical-specification requirement that the core be subcritical by a set margin with the highest-worth control rod withdrawn (Reference 10).  Because the quarter core is mirror-symmetric, one stuck cell represents a symmetric set of stuck blades in the full core: one blade for the center cell, two for a cell on a symmetry plane and four for an interior cell.  The model keeps this symmetric set as its stuck rod, which is conservative.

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

An optimizer may treat $c$ as the main objective and $s$ as a secondary objective, or combine them; the model itself makes no choice between them.  Each of $c$, $s$ and $cv$ is a result key of one evaluation (Section 9).

# 5. Where the model inputs come from

The purpose of this section is to list each key input of the model and to give, for each one, the value in version 2.2.0, where the value comes from, and how strong the evidence is.  The same values are used in all three data files (240, 560 and 764 assemblies), and each data file points here in its `about` text.

**How to read the tables**

- **Data key** is the name of the value in the data files, and "code" means the input is a choice built into the model's code, not a number in the data files.
- **Verdict** says how well published sources back the value:
  - **Supports:** a published source gives the same value or practice.
  - **Roughly supports:** the value lies within or near a published range, or the practice matches with a stated simplification.
  - **Does not support:** sources disagree, or no source was found.
- **Source** gives reference numbers (R1, R2, ...) from the reference list at the end of Appendix G, "Research rationale", and says where a calculation notebook of the developers reproduced the number.  A **calculation notebook** is a rerunnable record of a calculation.  The developers' notebooks are team records and are not shipped with the code; Appendix G.5 lists the ones this manual rests on.  Where no source was found, the cell says "assumed, no published source found".  Where no source is on record and the developers made no search for one, the cell says "assumed; no source on record".  Where only part of an input has a source, the cell says which part each source covers.
- **Evidence** is the strength of that evidence:
  - **Strong:** several independent sources agree.
  - **Moderate:** one good source.
  - **Weak:** indirect or dated sources, or none.

## 5.1 Key inputs

| # | Input | Data key | Value in 2.2.0 | Verdict | Source | Reasoning | Evidence |
|---|---|---|---|---|---|---|---|
| 1 | Diffusion coefficient, hot | `diffusion.hot.D_cm` | 1.3 cm | Roughly supports | R15, R25 (published two-group D1 and D2). No one-group source exists. | No published one-group value exists for a BWR. 1.3 cm lies between published two-group values of about 0.4 cm (thermal) and 1.4 to 1.5 cm (fast), close to the fast value, as expected when fast neutrons dominate leakage. See Appendix E, "Diffusion parameters". | Weak |
| 2 | Absorption cross section, hot | `diffusion.hot.sigma_a_per_cm` | 0.013 /cm (diffusion area 100 cm²) | Roughly supports | R25 (two-group constants used for a migration-area comparison). No direct source. | The diffusion area of 100 cm² is larger than the 55 cm² of a liquid-water core, which is what you expect for a hot core with steam voids. | Weak |
| 3 | Diffusion coefficient and absorption cross section, cold | `diffusion.cold.D_cm`, `diffusion.cold.sigma_a_per_cm` | D = 1.1 cm; Σa = 0.0156 /cm (diffusion area 70.5 cm²) | Roughly supports | R15, R25 (same comparison as rows 1 and 2). No direct source. | The cold diffusion area is shorter than the hot one, which is the right direction, but somewhat larger than the 55 cm² liquid-water comparison. | Weak |
| 4 | Boundary albedo | `diffusion.hot.albedo`, `diffusion.cold.albedo` | 0.85 | Does not support | assumed, no published source found | No published one-group albedo for a BWR core edge was found. Modern core codes model the reflector explicitly instead, with reflector constants from lattice calculations that include the nearby fuel (R16). | Weak |
| 5 | Hot blade worth | `control.rod_worth_hot_dk_inf` | 0.22 Δk on k-inf per fully inserted blade, at about 45% void | Roughly supports | R8, R9 (hot lattice worths at 40, 70 and 80% void, brought to 45% void by the developers' interpolation, Appendix G.1); R46 (trend with burnup only). A calculation notebook of the developers reproduces the value, and an independent rerun checked it (Appendix G.5). | 0.22 is the median (0.2239) of six published lattice worths at 45% void (0.188 to 0.277; Appendix G.1), at the center of the modern 9x9 and 10x10 designs (0.19 to 0.23). The range of about 0.19 to 0.28 has strong evidence; the single value depends on which designs are taken as typical. See Appendix G, "Research rationale". | Moderate |
| 6 | Cold blade worth | `limits.rod_worth_dk_inf` | 0.16 Δk on k-inf per fully inserted blade | Roughly supports | R8 (cold lattice worths, CASMO and VIM) | Published cold lattice worths are 0.149 to 0.152. 0.16 is 5 to 7% above that range. It is used for the shutdown margin. | Moderate |
| 7 | Blade worth linear in insertion | code | Worth proportional to the insertion fraction (0 to 1) | Does not support | assumed, no published source found | No source tests a worth that varies linearly with insertion. Because the model is two-dimensional, the insertion fraction acts as an axial average. For a real rod in a core with an axial flux shape, an S-shaped curve of worth against rod position, not a straight line, follows from R50's description of differential and integral rod worth (R50, given as context only). | Weak |
| 8 | Full worth on each assembly next to a fully inserted blade | code | Each of the four assemblies around a fully inserted blade loses the full worth | Roughly supports | R8, R9 (single-assembly lattice calculations with reflective boundaries and the blade on the wide-gap faces); mapping: the developers' reading of R8 and R9 (Appendix G.1). | The published lattice calculations place one blade at the corner of each assembly. So their worth is the drop each of the four neighboring assemblies sees, which is how the model applies it. This mapping is the researchers' reading of the lattice geometry, not the sources' own words. | Moderate |
| 9 | Two-mode k-inf curve form and its parameters | `fuel_types.<T>.k0`, `.k_peak`, `.E_bo`, `.b`, `.cold_swing0`, `.cold_swing_slope` | Fuel without gadolinia: k-inf falls linearly with exposure. Fuel with gadolinia: k-inf rises linearly to a peak, then falls linearly. The default fresh types A and B both carry gadolinia; the library types without gadolinia (row 10a) use the falling line alone. Type A: `k0` 1.04, `k_peak` 1.21, `E_bo` 12.0 GWd/t, `b` 0.009 per GWd/t. Type B: `k0` 1.07, `k_peak` 1.17, `E_bo` 9.0 GWd/t, `b` 0.0095 per GWd/t. Both: `cold_swing0` 0.03, `cold_swing_slope` 0.0003 per GWd/t (Table 3) | Roughly supports | Form: R1 to R4 (linear fall, stated in reactivity, not k-inf); R11, R13 (single gadolinia peak, then near-linear fall; R12 consistent). Linear rise to the peak: assumed, no published source found. Parameter values (`k0`, `k_peak`, `b`, `cold_swing0`, `cold_swing_slope`): assumed, no published source found. | A linear fall is the standard linear reactivity model, but that model is linear in reactivity, not in k-inf; the model is linear in k-inf. The difference is small over a cycle. Published gadolinia curves rise to a single peak and then fall almost linearly. The rise is curved, not straight, so the linear rise has only weak support. | Moderate |
| 10 | Gadolinium burnout exposure | `fuel_types.<T>.E_bo` | 12.0 GWd/t (type A, 8 Gd rods); 9.0 GWd/t (type B, 5 Gd rods); both assumed | Roughly supports | Peak below about 20 GWd/MTU: R11, R13. The values 12.0 and 9.0 themselves: assumed, no published source found. | Published gadolinia lattices peak below about 20 GWd/t, earlier for light and later for heavy gadolinium loadings. Both values lie below that. No source gives 9 or 12 GWd/t itself. | Moderate |
| 10a | Fuel-type library curves | `fuel_types.<T>` of the 40 library types: `k0`, `k_peak`, `E_bo`, `b`, `cold_swing0`, `cold_swing_slope`, `cost_Musd`, and the descriptors `enrichment_wt_pct`, `gd2o3_wt_pct`, `n_gd_rods` | 40 types, 4.2 to 4.9 wt% U-235, without gadolinia or with 2, 4, 6 or 8 wt% Gd2O3 in each of 12 Gd rods; values in Table J-1 | Roughly supports (trends); values assumed | Trends: Appendix J, References J1 to J3 (single peak, lighter loading peaks earlier and higher, residual below the curve without gadolinia). Scaling rules: the developers' assumption. Coefficients: graded weak or assumed; the cost scaling moderate (unit costs of Reference J8); the size of the residual weak to moderate (Reference J3) (Appendix J.5, Table J-2). A calculation notebook of the developers applies the rules and writes the values. | The rules are anchored on type A and follow the published trends; most coefficients are the developers' assumptions or estimates. See Appendix J, "Fuel-type library", for every type's curve and the basis of each rule. | Weak |
| 10b | Gd2O3 content of types A and B | `fuel_types.A.gd2o3_wt_pct`, `fuel_types.B.gd2o3_wt_pct` | 5.0 wt% Gd2O3 in each of 8 Gd rods (type A); 3.75 wt% in each of 5 Gd rods (type B) | Does not support | No source states these values.  They follow from the library's burnout rule, 2.4 GWd/t of burnout exposure per wt% Gd2O3 (Table J-2), which is itself assumed (Appendix J.2). | The burnout rule applied to the burnout exposures of row 10, 12.0 and 9.0 GWd/t, gives 5.0 and 3.75 wt%.  The values are descriptors: they set the Gd2O3 assembly loadings of A and B (Appendix J.7) and change no curve, cost or result.  See Appendix J.2. | Weak |
| 11 | Void condition | `about` text (not a key) | Hot k-inf curves at about 45% void, rods out | Roughly supports | R8, R9, R12, R17 (40% void as a common mid-range case); R10 (depletion at constant 40% void) | No source names 40% or 45% as a standard depletion void, so 45% is a reasonable mid-range choice, not a documented standard. | Weak |
| 12 | Bundle power limit | `limits.bundle_power_limit_MWt` | 9.0 MWt peak bundle power | Roughly supports | R30 (licensed limits are MCPR, LHGR, MAPLHGR, and no bundle power limit exists; a sample core edit with a highest MFLCPR of 0.874; average bundle power by product line). CPR-equivalent back-calculation (Appendix F): R49 (Table 2-1, average and approximate peak bundle powers of 18 BWRs); R47 (Table 5.2, design margin target MFLCPR 0.93); R48 (Table 2-2, a 10% MCPR design margin, about MFLCPR 0.91, consistent with the middle value 0.90, which is the midpoint of 0.874 and 0.93). A calculation notebook of the developers reproduces the back-calculation (Appendix G.5). | There is no licensed bundle power limit; 9.0 MWt is a surrogate for the licensed thermal limits. A CPR-equivalent peak bundle power is about 8.5 MWt (range 7.4 to 9.8 MWt over the three MFLCPR values assumed); that back-calculated figure has only weak evidence. 9.0 MWt on a 4.6 MWt average is an allowance of 1.96, near the top of the back-calculated range of 1.59 to 2.04 (over the same three MFLCPR values). See Appendix F, "CPR-equivalent bundle power". | Moderate |
| 13a | Shutdown margin criterion: definition | code | Cold, xenon-free core, highest-worth control rod stuck out, all others inserted | Supports | Definition (cold, xenon-free, highest-worth rod stuck out): R31, R32. | This is the definition in BWR technical specifications. | Strong |
| 13b | Shutdown margin criterion: limit | `limits.SDM_min` | 0.01 Δk | Supports | R47 (sec. 5.2.2, p. 62, and Table 5.1 "Core Design Limits", p. 64: "Cold Shutdown Margin - One Stuck Control Rod 1.0% Δk". The caption printed above the table reads "Table 6.1"; that is a misprint, and the list of tables and the text call it Table 5.1.) R48 (sec. 2.2 "Cold Shutdown Margin", p. 6: "it is typical to target a 1.0% CSDM for any time in the cycle"). For comparison: R32, R31. | 0.01 Δk equals the 1.0% Δk cold shutdown margin that a vendor sets as a core design limit (R47) and calls a typical target (R48). These are vendor design limits, not technical-specification limits. A classic technical specification requires at least 0.38% Δk/k by analysis, or 0.28% by test (R32), and current specifications set the value plant by plant (R31), so 0.01 Δk is stricter than the licensed values. R47 gives % Δk, the same kind of quantity as the model's Δk; R48 gives no unit. R47 also lists a design margin target of 1.3% Δk (Table 5.2). R47 and R48 come from the same vendor family, so they count as one source. | Moderate |
| 14 | Assembly power | `cycle.assembly_power_MWt` | 4.6 MWt average per assembly | Roughly supports | R30 (Table 1.8-1, average bundle power 3.49 to 4.78 MWt by BWR product line); R49 (Table 2-1, average bundle power 3.9 to 5.6 MWt for 18 plants, as Appendix F uses it) | 4.6 MWt lies inside both published ranges. Neither source gives 4.6 MWt itself. | Moderate |
| 14a | Linear-reactivity slope ($\lambda$) | `cycle.linear_slope_dk_per_GWd_t` | 0.008 Δk per GWd/t | Does not support | assumed; no source on record | The model has used $\lambda$ since version 1.0.0 to extrapolate the cycle length back from the peak k-eff of a loading pattern that never reaches the target, and in version 2.2.0 also for the part of an extrapolation that reaches more than two steps past the depletion window (Section 4.7).  0.008 lies just below the slopes $b$ of the library types, 0.00853 to 0.009 per GWd/t (Table J-1), and far below the median decline of k-eff past the window measured on the 560- and 764-assembly cores, 0.0233 and 0.0289 Δk per GWd/t (Section 4.7).  Therefore, a cycle length extrapolated far past the window is an overestimate (Table 4-1). | Weak |
| 14b | Active fuel height of the loading basis | `loading_basis.active_height_m` | 3.81 m | Supports | Reference J13 (Table 21: 381 cm, GE14 10x10); Reference J15 (Table 2-1: 3810 mm, typical BWR/4-6 assemblies, vendor information) | Published 10x10 assemblies have a full-length active fuel length of 3.81 m.  The value sets only the assembly loadings, which no calculation of the model reads.  See Appendix J.7. | Moderate |
| 14c | Number of fuel rods of the loading basis | `loading_basis.n_fuel_rods` | 92 rods, all treated as full length | Roughly supports | Reference J13 (Table 21); References J14 and J15 (vendor information) | The published 10x10 designs with two water rods, GE14 and GNF2, have 92 fuel rods, but 14 of them are part length; the model treats all 92 as full length, a stated simplification (Appendix J.7).  The value sets only the Gd2O3 assembly loadings, which no calculation of the model reads. | Moderate |

## 5.2 Model form

These are choices about how the model is built, rather than single input values.

| # | Input | Data key | Value in 2.2.0 | Verdict | Source | Reasoning | Evidence |
|---|---|---|---|---|---|---|---|
| 15 | One-group, two-dimensional diffusion, one node per assembly | code | One energy group, 2D, one node per assembly, no nodal correction | Roughly supports | R4 (an LRM-based optimizer); R28 (an early BWR core simulator, FLARE, with adjustable parameters fitted to plant data); R29 (identifies FLARE); R16, R18, R19 (modern practice differs: two-group nodal with corrections) | Early fuel-management optimizers used this simple form. Early BWR core simulators were coarse and were tuned to plant data (R28); that they used one node per assembly is the developers' description, not the sources' words. Modern core codes use two-group nodal methods with corrections. | Moderate |
| 16 | Assembly pitch | `geometry.node_width_cm` | 15.24 cm | Supports | R16, R9 | Published BWR/4 cores and lattices use a 15.24 cm (6.0 in) pitch. | Strong |
| 17 | Quarter core with mirror symmetry | code | Quarter core, mirror on the two inner faces | Supports | R15, R25 | This is standard for BWR and LWR test problems. | Moderate |
| 18 | νΣf = k-inf × Σa | code | νΣf set from k-inf and Σa | Supports | R33, R34 | This makes the one-group infinite-medium eigenvalue equal k-inf, by definition. | Strong |
| 19 | Cycle length from the linear reactivity model with a k-eff target | code | Cycle length where k-eff falls to the target | Supports | R1 to R4 (one line of work) | Estimating cycle length is a core purpose of the linear reactivity model. The sources are one line of work. | Moderate |
| 20 | Haling target for rod patterns | code | Rod patterns follow a constant-shape (Haling) power target | Supports | R5, R7; caveat in R6 (may not maximize BWR thermal margin) | Using a Haling power shape as the target for BWR rod patterns is established practice. A pure Haling target does not always give the most thermal margin in a BWR (R6). | Moderate |

# 6. Assumptions and Simplifications

The purpose of this section is to collect in one place every assumption behind the data and every simplification of the physics, so that a user can judge whether the model fits an intended use.  The model is a toy, and its numbers are not plant numbers.  Section 5 gives, for each key input, its source and how strong the evidence is, and Section 12 gives the known limits of the model's own calculation.

## 6.1 Assumptions in the Data

The developers made the following assumptions in choosing the data:

1. **Made-up fuel.**  The fuel types, k-inf lines, prices and exposures are made up for the toy model and are not taken from any lattice calculation or any plant.
2. **One void condition.**  The hot k-inf lines are roughly representative of BWR lattices at a void fraction of 45 percent with all rods out (Table 3), which the developers took as the average condition of the core during operation.
3. **Burnable absorber in every assembly.**  Both fresh fuel types carry gadolinium (8 and 5 rods), so that every assembly in the core, fresh or burned, follows a two-mode k-inf line.  The developers removed the unpoisoned fuel type of the earlier version of the model.  The fuel-type library of Appendix J holds types without gadolinia; they enter a problem only when a user chooses them as fresh fuel (Section 8.1).
4. **A 40 percent reload.**  The inventory and the reference loading pattern assume a core that reloads 40 percent of its assemblies each cycle.  The once-burned assemblies have BOC exposures of 15 to 19 GWd/t and the twice-burned assemblies 31 to 37 GWd/t, approximately one and two cycles of the target length (15.84 GWd/t of core-average exposure) at a relative power near 1.
5. **A conventional reference pattern.**  The reference pattern follows the common practice of a checkerboard of fresh and once-burned fuel in the interior and low-reactivity burned fuel on the periphery to limit leakage.  Because the quarter core is mirror-symmetric about planes between assemblies, an assembly on row 0 or column 0 faces its own mirror image, so that the checkerboard holds within the quarter but not across the symmetry planes.
6. **One surrogate thermal limit.**  The model represents every thermal limit with a single limit on the bundle power, 9.0 MWt for every bundle at every exposure.  It does not model the critical power ratio, the linear heat generation rate limits (e.g., MAPLHGR), the axial power shape or the dependence of the limits on bundle design and exposure.
7. **A loose limit.**  A bundle power limit of 9.0 MWt allows a radial peaking of 1.96, while a real large BWR operates with a radial peaking closer to 1.4 to 1.5.  The developers set the limit so that the same share of random patterns (96 percent) violated it as violated the critical power limit of the previous version of the model, with the rod rule of that version, which keeps the problem about as hard.  With the Haling rod rule of Section 4.5, 93 percent of 300 random patterns violate it in version 2.0.0 (90 percent with the earlier hot blade worth of 0.16), and the same 93 percent violate at least one limit (Appendix H.4).  The limit has to be loose because the model has no void feedback to flatten the power (Section 6.2).  Appendix F compares it with a CPR-equivalent bundle power.
8. **Cycle and power.**  The cycle-length target is 620 EFPD, with an assembly power of 4.6 MWt and an assembly mass of 0.18 tHM, and the cycle ends where the hot all-rods-out k-eff falls to 1.000.
9. **Cost.**  Fresh fuel costs a fixed price per assembly (1.30 M\$ for type A and 1.10 M\$ for type B), and burned fuel is free; there is no back-end or carrying cost.
10. **Blade worth.**  A fully inserted blade reduces the nodal k-inf by 0.22 hot and by 0.16 cold (Section 5, rows 5 and 6).

## 6.2 Simplifications of the Physics

The developers made the following simplifications relative to a real BWR core simulator:

1. One energy group, 2D radial only, with no axial dimension and no thermal-hydraulic feedback; void, Doppler and xenon effects are folded into fixed hot and cold k-inf values.  In particular, there is no void feedback, which in a real BWR lowers the reactivity of a node as its power rises and limits the flux tilt.
2. One node per assembly, plain coarse-mesh finite difference, with no pin-power reconstruction and no assembly discontinuity factors (References 4 and 5).  Section 12.3 states the resulting coarse-mesh error.
3. Lattice physics is replaced by a two-mode linear reactivity line per fuel type, with no history effects and no spectral interaction between neighbors.
4. The same $D$ and $\Sigma_a$ in every node; only k-inf varies.
5. The reflector is replaced by a single albedo on each outer face.
6. Quarter-core mirror symmetry, so one stuck rod is a symmetric set of one, two or four stuck blades, which is conservative.
7. Control rods follow a simple rule toward a Haling target (Section 4.5), applied at each 2.5 GWd/t state with octant symmetry, not a rod pattern designed by search.  The rods can only lower the power where it exceeds the target, there are no sequence exchanges and no axial rod depth, and the blade worth is a fixed reduction in k-inf (0.22 hot) at every exposure.
8. Cycle length comes from the ARO k-eff crossing a fixed target eigenvalue, with no eigenvalue bias curve and no coastdown.
9. The bundle power limit stands in for the critical power and linear heat generation rate limits, with no critical-power correlation, no axial shape and no penalty on fresh fuel.
10. The cold SDM is evaluated at BOC only, with a linear cold swing, and the stuck cell is chosen among the two cells with the largest first-order worth estimate (Section 10.4).

## 6.3 Consequences

These assumptions and simplifications have three consequences that a user should know.  First, the fresh-fuel clustering trend is not robust, because the position of the fresh fuel and the rod history matter more to the core-wide peak than the clustering itself (Section 10.3).  Second, without void feedback, power peaking grows with core size, so the larger variants are harder to load within the bundle power limit than the base core, even with the Haling rod rule (Appendix B).  Third, the reference loading pattern is not feasible in any of the three cores; it is a conventional starting point, not a design that meets the limits (Section 11).

# 7. Input Data

All the data of one core live in one JSON file, with the units in the key names.  The base core's file is `toybwr/data/bwr_toy_data.json`, and Section 8.2 lists all three.  The constructor `ToyBWR(path)` reads the file and checks it.  The inventory must hold at least as many candidates as positions, every limit and fuel-type field must be a finite number, $k_0$ and $k_{peak}$ must be positive and $E_{bo}$ non-negative, and candidate exposures must lie in 0 to 70 GWd/t.  In addition, the control fields must be valid, no k-inf line may go non-positive within the exposure range of a cycle, and the reference pattern, if present, must list one distinct candidate for each position.  A fuel type that carries descriptors must describe itself consistently (Appendix J.2), and the data file's own inventory may use only types that are not library types.  A data file that states a loading basis must give both assembly loadings of every fuel type, and each must agree with the type's description on that basis (Appendix J.7).  An inconsistent file raises a `ToyBWRInputError`, which is a kind of `ValueError`, with a message that names the file, the key and the reason (Section 8.7).  Table 5 lists the sections.

Table: **Table 5.**  Sections of the data file.

| Section | Keys (shipped values) |
|----|----------------|
| `about` | a description of the file; the model does not read it, and it is left out of the data hash (Section 8.6) |
| `geometry` | `quarter_row_lengths` [9, 9, 8, 8, 7, 7, 6, 4, 2], `node_width_cm` 15.24, `control_cell` 2 |
| `diffusion` | `hot` and `cold`, each with `D_cm`, `sigma_a_per_cm` and `albedo` (Table 4) |
| `fuel_types` | `A`, `B` and the 40 library types `E42G0` to `E49G8`, each with `label`, `library`, `enrichment_wt_pct`, `gd2o3_wt_pct`, `n_gd_rods`, `u235_kg_per_m`, `gd2o3_kg_per_m`, `k0`, `E_bo`, `k_peak`, `b`, `cold_swing0` 0.03, `cold_swing_slope` 0.0003 and `cost_Musd` (Tables 2 and 3; Appendix J, Tables J-1 and J-4) |
| `loading_basis` | `active_height_m` 3.81, `n_fuel_rods` 92: the assembly basis of the loadings, with the uranium mass of `cycle.assembly_mass_tHM` (Appendix J.7).  A data file without this section has no loadings. |
| `cycle` | `assembly_power_MWt` 4.6, `assembly_mass_tHM` 0.18, `dE_step_GWd_t` 2.5, `n_steps` 7, `k_target` 1.0, `target_EFPD` 620.0, `linear_slope_dk_per_GWd_t` 0.008 |
| `limits` | `bundle_power_limit_MWt` 9.0, `SDM_min` 0.01, `rod_worth_dk_inf` 0.16 (cold blade worth) |
| `control` | `enabled` true, `mode` "ceiling", `ceiling_width` 0.4, `k_crit` 1.0, `rod_worth_hot_dk_inf` 0.22 (hot blade worth), `search_tol_dk` 0.0005, `max_iter` 16, `x_guess` 4.0, `rank_by` "haling", `pc` true (predictor-corrector) |
| `inventory` | 78 entries, each with `id`, `type` (A or B), `batch` and BOC `exposure` |
| `reference_pattern` | 60 candidate ids, one per position in the order of `ToyBWR.nodes` (optional) |

With the shipped data of version 2.0.0, 92 percent of 300 random patterns violate the bundle power limit, and their median cycle length is 527 EFPD.  About one random pattern in ten is feasible (28 of 300 in a second sample), and none of the feasible ones reaches the 620 EFPD target.  The SDM limit decides the feasibility of none of them: 1 of the 300 violates it, which rounds to 0 percent, and that pattern also violates the bundle power limit (Appendix H.2).  One optimization run of 19,100 evaluations found a feasible pattern that meets the target: it loads 26 fresh assemblies (31.40 M\$) and reaches 620 EFPD, with a PBPR of 0.995 (an RPF of 1.95) and an SDM of 0.0281 Δk.  Therefore, the bundle power limit binds but can be met in the base core, with little margin, and the SDM limit does not bind.  Across 300 random patterns, the two changes of version 2.0.0 together made 9 feasible patterns infeasible and 5 infeasible patterns feasible (Appendix H).

# 8. The Package `toybwr`: Interface and Outputs

The toy BWR core model is a Python package named `toybwr`.  It is a folder, `toybwr/`, at the root of the repository, which holds the model's code, its three data files, its tests and its command line.  Any optimizer can use it, whether the optimizer scores many loading patterns per call or one loading pattern at a time.  The purpose of this section is to describe how to import it, where its data live, every public name (Table 6), every result (Table 7), the command line, the version identifier and the errors.  The user guide shows each task step by step, and the programmer's manual (Section 1) shows where and how the code computes each result.

**Terms used in this section**

- **Package:** a folder of Python code that a user imports by name; here the name is `toybwr`.
- **Loading (loading pattern):** one arrangement of fuel bundles in the core.
- **Batch:** the loading patterns passed to the model in one call.  **P** is the number of loading patterns in the batch, 1 or more.
- **Keys:** an encoding of a loading pattern as a real vector, for optimizers that search a continuous space (Section 4.2).  The model's decoder (`decode`) turns a (P × number of candidates) array of keys into a (P × number of positions) array of loading patterns.  An optimizer that works on loading patterns directly can skip the keys and call `evaluate_patterns` or `evaluate_loading`.
- **Data file:** a JSON file that holds every number that describes one core (240, 560 or 764 assemblies).
- **Repository root:** the top folder of the repository, the one that holds `toybwr/`.

## 8.1 Import the Model

The model needs Python 3, numpy and scipy.  Install them with `python -m pip install -r requirements.txt` from the repository root, and run every command of this section from the repository root.

1. Start Python in the repository root.
2. Import the package and build a model:

   ```python
   import toybwr
   m = toybwr.ToyBWR()
   ```

   or

   ```python
   from toybwr import ToyBWR
   m = ToyBWR()
   ```

With no argument, `ToyBWR()` uses the 240-assembly data file, `toybwr/data/bwr_toy_data.json`, whose path is `toybwr.DATA_PATH`.  To use another core, pass the path of its data file:

```python
m = ToyBWR("toybwr/data/bwr_toy_data_560.json")
```

The path of a core's data file can also be obtained from its size (240, 560 or 764) with `toybwr.core_data_path`.  For example, `toybwr.core_data_path(560)` gives the absolute path of `toybwr/data/bwr_toy_data_560.json`.  Any other size, including `560.0` or `True`, stops with a `ToyBWRInputError` whose message lists the sizes available:

```
ToyBWRInputError: core_data_path(n_assemblies): n_assemblies must be 240, 560 or 764; got 300
```

**Choose the fresh fuel types.**  A model can also be built with a choice of the fuel types that may be loaded fresh on the problem, with the keyword argument `fresh_types`:

```python
m = ToyBWR(fresh_types=["E45G4", "E46G4"])     # two library types
m = ToyBWR(fresh_types="all")                  # all 42 fuel types
```

| `fresh_types` | Problem |
|---|---|
| `None` (the default) | The default problem: the data file's own inventory, with the fresh types A and B. |
| `"all"` | Every fuel type of the data file may be loaded fresh: A, B and the 40 library types. |
| a list or tuple of names | Exactly those fuel types, in any order.  A and B may be named or left out. |

A choice changes the candidates of the problem.  For each chosen type, the problem holds as many fresh candidates, at zero exposure, as the data file has fresh entries in all (30, 70 and 95 on the 240-, 560- and 764-assembly cores), followed by the data file's burned candidates, unchanged and in the same order.  Therefore, `n_cand` and the length of a key vector follow from the choice: 78 for one type and 108 for two types on the 240-assembly core, and 1308 for `"all"`.  One chosen type can fill every fresh position that the default problem can fill, and several chosen types together allow more fresh assemblies than the default problem.  Choosing exactly A and B is a different problem from the default problem, with 30 fresh candidates of each type.  The reference loading pattern belongs to the default problem, so a problem with a choice has none: `m.reference_pattern` is `None`.  The attribute `m.fresh_types` gives the fresh types of the problem, sorted, and `m.types` holds them together with the types of the burned fuel (A and B in the shipped files), sorted, so A and B keep the indices 0 and 1.  The order of the names, and `"all"` against the full list written out, make no difference.  A choice does not change any type's physics.  However, when the choice holds at least one library type, the model follows the cycle for 11 depletion steps instead of the data file's 7 (Section 4.6), so cycles up to 1076.09 EFPD instead of 684.78 EFPD end inside the window rather than being extrapolated past it (Section 4.7), and the step-by-step results have 12 states instead of 8.  A loading pattern of A and B evaluated by fuel type and exposure gives the same numbers on such a problem as on the default problem for the first 7 depletion steps, and the same cycle length whenever the cycle ends within those 7 steps.  The default problem, and a choice of A and B only, keep 7 steps.  The 11-step window makes each evaluation cost up to about 1.5 times as much as a 7-step evaluation of the same loading pattern.  The load-time check that k-inf stays above 0 over a cycle is made at the problem's own window; with 11 steps, the lowest hot k-inf it tests on the shipped data files is 0.12, so every shipped problem passes.  Appendix J lists the 40 library types.

What importing and building do:

- `import toybwr` builds no model and opens no data file.  A model is built only when the user calls `ToyBWR(...)`, which reads and checks the data file once.
- The model keeps no state between calls, so two calls with the same loading patterns give the same numbers.
- Importing `toybwr`, building a model, evaluating loading patterns and running `python -m toybwr` load no other code from the repository.

## 8.2 The Data Folders

| Folder | What it holds | Can you edit it? |
|---|---|---|
| `toybwr/data/` | The three released data files: `bwr_toy_data.json` (240 assemblies), `bwr_toy_data_560.json` (560) and `bwr_toy_data_764.json` (764). | No.  These are the released files.  To try other values, copy a file under a new name, outside this folder, and pass its path to `ToyBWR(...)` or to `--data`. |
| `toybwr/tests/data/` | The stored outputs and loading patterns that the model's tests compare against (the regression baseline and test sets). | No.  The tests fail if these files change. |

Each data file names its own content in the model's version identifier, so a result shows which file produced it (Section 8.6).  If a released file is changed, the model's tests fail and name the file; the user guide's section "Check the model is healthy" explains each message.

## 8.3 Public Names (Table 6)

Table 6 lists the public names of the package `toybwr` and the methods of a built model `m`.  Every name here keeps its signature, shape, unit and meaning from version to version.  In the shapes, P is the number of loading patterns in the call, `n_pos` the number of positions in the quarter core (60, 140 or 191) and `n_cand` the number of candidates (78, 182 or 247).

Table: **Table 6.**  Public functions, constants and the class of the package `toybwr`.

| Name | Call or type | Returns, shape, unit |
|---|---|---|
| `toybwr.ToyBWR(path=toybwr.DATA_PATH, *, fresh_types=None)` | class | A built model for the data file at `path`, with the fresh types `fresh_types` (`None`, `"all"` or a list of names; Section 8.1). |
| `toybwr.DATA_PATH` | str | Absolute path of `toybwr/data/bwr_toy_data.json`, the 240-assembly core. |
| `toybwr.core_data_path(n_assemblies)` | 240, 560 or 764 | Absolute path of that core's data file in `toybwr/data/`.  Other values raise `ToyBWRInputError`. |
| `toybwr.MODEL_VERSION`, `toybwr.__version__` | str | The model version, for example `"2.2.0"` (one object, two names; Section 8.6). |
| `toybwr.RELEASED_DATA_SHA256` | dict {file name: 64 hex characters} | Data hashes of the three released data files. |
| `toybwr.data_sha256(data)` | a loaded data dictionary | Its data hash, 64 hexadecimal characters. |
| `toybwr.ToyBWRInputError` | class, a kind of `ValueError` | Raised for every bad input (Section 8.7). |
| `toybwr.kinf_two_mode(E, k0, E_bo, k_peak, b)` | broadcastable arrays; `E`, `E_bo` in GWd/t, `b` per GWd/t | Hot k-inf from Equation 1, shaped like the broadcast of `E`.  No input checks. |
| `toybwr.build_operator(mask, params)` | `mask` 2D bool; `params` with `D` (cm), `sigma_a` (1/cm), `h` (cm), `albedo` (0 to 1), optional `symmetry` (`"quarter"` or `"none"`) | `(A, nodes)`: the loss matrix divided by Σa·h², (n, n), and the row and column of each fuel node, (n, 2). |
| `toybwr.dominance_estimate(Ainv)` | (n, n) symmetric | Dominance ratio of a uniform core.  No input checks. |
| `toybwr.power_iteration(Ainv, kinf, phi0=None, tol=1e-7, max_iter=5000, beta=None)` | `kinf` (P, n) or (n,) | `(keff, phi)`: (P,) and (P, n), flux normalized to a mean of 1.  `beta=None` is plain power iteration; otherwise Chebyshev with that bound.  A checked solver for your own calls; the model's evaluations do not call it. |
| `toybwr.solve_core(kinf_map, params, tol=1e-10)` | `kinf_map` (nx, ny) or (P, nx, ny), NaN where there is no fuel; `params` as for `build_operator` | `(keff, flux_map, power_map)`: `keff` a number for a 2D map, (P,) for 3D; maps of the input's shape, mean 1 over the fuel, NaN outside. |
| `toybwr.main(argv=None)` | command-line arguments | The exit code of `python -m toybwr` (0 or 2; Section 8.5). |

Table: **Table 6 (continued).**  Methods of a built model `m`.

| Method | Arguments | Returns |
|---|---|---|
| `m.decode(keys)` | (P, `n_cand`) or (`n_cand`,) float keys | (P, `n_pos`) int candidate ids per position. |
| `m.encode(pattern)` | (`n_pos`,) int candidate ids | (`n_cand`,) float keys that decode to `pattern`. |
| `m.reference_keys()` | — | (`n_cand`,) keys that decode to the reference loading pattern.  Raises `ToyBWRInputError` if the data file has none or the model was built with a choice of fresh types (Section 8.7). |
| `m.fuel_loadings(types=None)` | `None`, or a list or tuple of fuel-type names | {name: {`"u235_kg_per_m"`: float, `"gd2o3_kg_per_m"`: float}}: the assembly loadings, kg/m, of every fuel type of the data file (all 42 in the shipped files, whatever the choice of fresh types) or of the named types, sorted by name (Appendix J.7).  Raises `ToyBWRInputError` for a bad argument or a data file without loadings (Section 8.7). |
| `m.evaluate_patterns(pat)` | (P, `n_pos`) or (`n_pos`,) int candidate ids | The result dictionary (Table 7). |
| `m.evaluate_loading(t, E0, fresh=None, cost=None, n_fresh=None)` | `t` int fuel-type index and `E0` exposure in GWd/t, each (P, `n_pos`) or (`n_pos`,); `fresh` bool, same shape; `cost` (P,) M\$; `n_fresh` (P,) | The result dictionary (Table 7).  Without `fresh`, `cost` and `n_fresh`, the cost and the fresh count are 0. |
| `m.kinf_hot(t, E)`, `m.kinf_cold(t, E)` | same-shape int and float arrays | Hot k-inf, and cold unrodded k-inf, of the same shape.  No input checks. |
| `m.rod_fraction(x, rank)` | `x` (P,), `rank` (P, number of rod groups) | (P, `n_pos`) rod insertion fractions.  No input checks. |
| `m.haling_shape(t, E0, n_iter=60, damp=0.1)` | (P, `n_pos`) arrays | (P, `n_pos`) Haling target shape, mean 1.  No input checks. |
| `m.critical_search(kin, phi_aro, keff_aro, x0, phi0=None, p_target=None)` | (P, `n_pos`), (P, `n_pos`), (P,), (P,) | `(x, keff, phi, f_node)`.  No input checks. |
| `m.state_solve(kin, phi0=None, x0=None, phi_r0=None, p_target=None)` | as above | `(keff_aro, phi_aro, x, keff_rod, phi_rod, rpf)`.  No input checks. |

A one-dimensional array passed where a batch is expected is a batch of one: `decode`, `evaluate_patterns` and `evaluate_loading` treat it as P = 1, and every result keeps its batch axis.  `evaluate_patterns` and `evaluate_loading` give bit-identical results for the same loading pattern in the same batch.  The attributes of a built model that a user is most likely to need are `m.n_pos`, `m.n_cand`, `m.nodes` and `m.mask` (the row and column of each position, and the map of fuel positions), `m.reference_pattern`, `m.types`, `m.fresh_types` (the fuel types that may be loaded fresh on this problem, sorted), `m.n_steps` (the depletion window of this problem, Section 4.6), `m.cand_type`, `m.cand_E0`, `m.cand_fresh`, and `m.version`, `m.data_is_released` and `m.data_path` (Section 8.6).

**The assembly loadings.**  `m.fuel_loadings()` returns the values that the data file stores, as Python floats, in new dictionaries on every call, so changing them changes nothing in the model.  A name given twice gives one entry, and an empty list gives an empty dictionary.  No calculation of the model reads the loadings.  The method does not return the basis, which is `m.data["loading_basis"]`.

## 8.4 Results (Table 7)

`evaluate_patterns` and `evaluate_loading` return a dictionary.  Table 7 lists every key, with its shape and unit.  In the shapes, S + 1 is the number of depletion states: the beginning of the cycle and each of S depletion steps.  S is the depletion window of the problem, `m.n_steps` (Section 4.6): 7 in every released data file, so S + 1 = 8, except on a problem whose choice of fresh types holds a library type, where S is 11 and S + 1 = 12.  The data file's own value stays readable as `m.data["cycle"]["n_steps"]`.

Table: **Table 7.**  Results of `evaluate_patterns` and `evaluate_loading`.

| Key | Type and shape | Unit | Meaning |
|---|---|---|---|
| `keff` | float (P, S+1) | — | Hot all-rods-out k-eff at each state. |
| `keff_rod` | float (P, S+1) | — | Hot rodded k-eff at each state; 1.000 (`k_crit`) within the search tolerance where rods are needed. |
| `rod_x` | float (P, S+1) | — | Rod-search parameter $x$ at each state (Equation 7). |
| `L_efpd` | float (P,) | EFPD | Cycle length (Equation 11).  A cycle still at or above the target k-eff at the last state is extrapolated past it, with no upper limit (Section 4.7). |
| `L_extrapolated` | bool (P,) | — | `True` where the cycle length was extrapolated past the last depletion state, because k-eff there is at or above the target (Section 4.7); `False` otherwise. |
| `L_extrap_efpd` | float (P,) | EFPD | How far past the last depletion state the extrapolated cycle length reaches: `L_efpd` minus S × 2.5 GWd/t × 39.13 EFPD per GWd/t.  0.0 where `L_extrapolated` is `False`.  Divide by 97.83 EFPD for the distance in steps. |
| `shortfall` | float (P,) | EFPD | Critical criterion $c$: the cycle-length shortfall below the 620 EFPD target, max(0, 620 − `L_efpd`) (Equation 14). |
| `pbpr` | float (P,) | ratio | Peak bundle power ratio over the counted states (Equation 12).  The limit is 1. |
| `rpf_max` | float (P,) | relative | Peak rodded relative power over the counted states (1 is an average bundle). |
| `sdm` | float (P,) | Δk | Cold shutdown margin with the highest-worth rod stuck out (Equation 13).  The limit is 0.01 Δk. |
| `R` | float (P,) | Δk | Reactivity rise over the counted states, used in the SDM. |
| `k_stuck` | float (P,) | — | Cold stuck-rod k-eff, used in the SDM. |
| `cost` | float (P,) | M\$ | Fresh-fuel cost (million US dollars). |
| `n_fresh` | int (P,) | count | Number of fresh bundles loaded. |
| `violations` | float (P, 2) | ratio | Normalized violations: [bundle power, SDM].  Each is 0 when its limit is met. |
| `cv` | float (P,) | ratio | Sum of the two violations (Equation 15).  0 means feasible. |
| `p_haling` | float (P, `n_pos`), or `None` when the rods are not ranked by the Haling target | relative | Haling target power shape, mean 1 (Equation 6). |
| `rpf_boc` | float (P, `n_pos`) | relative | All-rods-out relative power at the beginning of the cycle, mean 1. |
| `rpf_states` | float (P, S+1, `n_pos`) | relative | Rodded relative power at each state, mean 1. |
| `n_lim` | int (one value for the call) | count | Number of states that count toward `pbpr`, `rpf_max` and `R`. |
| `E_states` | float (P, S+1, `n_pos`) | GWd/t | Exposure of each bundle at each state. |
| `E_target` | float (P, `n_pos`) | GWd/t | Exposure of each bundle at the target cycle exposure. |
| `n_solve_unconverged` | int (P,) | count | Eigenvalue solves of this evaluation that stopped at the iteration cap before converging.  0 expected. |
| `search_converged` | bool (P, S+1) | — | Whether the rod search ended within its tolerance at each state.  All `True` expected with the shipped settings (Section 10.4). |
| `model_version` | str (one value for the call) | — | Version identifier of the model and data that produced the results (Section 8.6). |

"Relative" means divided by the core-average bundle power, so 1.0 is an average bundle.  "—" means dimensionless.  Per-position arrays are in the order of `m.nodes`.

**Which states count.**  A cycle runs over S + 1 states, but the thermal limit and the reactivity rise count only the states up to and including the first one at or past the target exposure (Section 4.8).  `n_lim` gives that number, for the whole call.  Therefore, `pbpr` and `rpf_max` are the peak over states 0 to `n_lim` − 1 of `rpf_states`, and `R` is the rise over the same states.  The cycle length uses every state.

**Extrapolated cycle lengths.**  `L_extrapolated` and `L_extrap_efpd` are additions: no other result changes because of them.  A cycle length with `L_extrapolated` set rests on an extrapolation past the window, and the further it reaches, the larger its error (Section 4.7 and Table 4-1).  `shortfall` is 0 for every such loading pattern, because the last state of the shipped windows already lies past the 620 EFPD target.

**Diagnostic keys.**  `n_solve_unconverged` and `search_converged` say whether the model's solves converged for each loading pattern.  They are additions: no other result changes because of them.  An eigenvalue solve is one calculation of k-eff and the flux shape for a loading pattern at one depletion state, and one evaluation makes many of them; the iteration cap is the largest number of iterations one solve may make, 5000.

- `n_solve_unconverged` counts, for each loading pattern, how many of its eigenvalue solves in this evaluation stopped at the iteration cap while their result was still changing by more than the tolerance.  It counts every solve of the evaluation, hot and cold.  0 means every solve converged.
- `search_converged` says, for each loading pattern and each state (the same S + 1 states as `rpf_states`), whether the rod search ended within its tolerance of `k_crit`.  A loading pattern that needs no rods at a state counts as `True`.  If rod control is switched off, every entry is `True`.  It covers the main rod search of each state; the extra search that the model runs to predict the next state (Section 4.6) is not in it, but the solves of that search are counted in `n_solve_unconverged`.

A loading pattern with `n_solve_unconverged` above 0, or any `False` in its row of `search_converged`, has numbers that rest on a solve or a rod search that did not converge.  Therefore, those numbers should be treated with care, because they may not be as accurate as the numbers of other loading patterns.

## 8.5 Command Line

`python -m toybwr` is the model's own command line.  It prints a table on standard output, with one line per loading pattern: pattern number, cycle length (EFPD), shortfall (EFPD), number of fresh bundles, fresh cost (M\$), peak bundle power ratio, peak relative power, SDM (Δk) and constraint violation.  The table does not show whether a cycle length was extrapolated; `L_extrapolated` and `L_extrap_efpd` are read in Python (Section 8.4).  It prints the version identifier on the error stream, in one line of the form `model: <identifier>`, so that the table on standard output stays clean.

| Command | What it does |
|---|---|
| `python -m toybwr --reference` | Evaluates the data file's reference loading pattern. |
| `python -m toybwr --random N --seed S` | Evaluates N random loading patterns, from random-key vectors made with seed S (default 0).  `--random 0`, or no option at all, gives 5 loading patterns. |
| `python -m toybwr --keys FILE.csv` | Evaluates the loading patterns whose keys are in FILE.csv: one loading pattern per row, one comma-separated value per candidate (78 for the base core), each in [0, 1]. |
| `python -m toybwr --version` | Prints the version identifier on standard output and stops. |
| add `--data PATH` | Uses the data file at PATH instead of `toybwr/data/bwr_toy_data.json`. |
| add `--fresh-types SPEC` | Builds the model with a choice of fresh types (Section 8.1).  SPEC is `all` or names separated by commas, for example `--fresh-types E45G4,E46G4`.  It works with `--random`, `--keys` and `--version`, but not with `--reference`, because the reference loading pattern belongs to the default problem.  Key rows must then hold one value per candidate of the chosen problem. |

Only one of `--reference`, `--keys` and `--random` may be used at a time.  For example:

1. Run:

   ```
   python -m toybwr --reference
   ```

2. Check the output.  It should show one table row for the reference loading pattern on standard output and one line with the version identifier on the error stream, and the command exits with code 0.

If the data file or key file is missing or wrong, the command prints one line on the error stream that starts with `error:`, names the file and says what is wrong, prints nothing on standard output, and exits with code 2.  Section 8.7 lists each message.

## 8.6 The Version Identifier

Every result the model gives carries a version identifier, which allows a user to make sure that only results from the same model and the same data are compared.

**Terms used in this section**

- **Model version:** the version number of the model's code and physics, for example `2.2.0`.  It follows semantic versioning: MAJOR.MINOR.PATCH.
- **Version identifier:** a short text string that names the model version and the content of the data file that produced a result.  If the data file changes, even by one value, the identifier changes.
- **Data hash:** a fingerprint of a data file's content.  The model computes it with SHA-256, a standard hash function, from the numbers and settings in the file.  It leaves out the file's `about` text, so editing only that description does not change the hash.
- **Released data file:** a data file whose content is exactly that of one of the three data files shipped with this model version, whatever its name or folder.

**How to read an identifier.**  An identifier has this form:

```
bwr-toy-<model version>+data.<first 12 characters of the data hash>[.types.<12 hex>][.local][.modified]
```

For example, the 240-assembly data file of version 2.2.0 gives `bwr-toy-2.2.0+data.ad4809074f80`.  The 560-assembly file gives `bwr-toy-2.2.0+data.dcbc85aa4eff`, and the 764-assembly file gives `bwr-toy-2.2.0+data.8493e4f321f0`.  The same 240-assembly file with the fresh types E45G4 and E46G4 gives `bwr-toy-2.2.0+data.ad4809074f80.types.60c2dbcdee2c`.

| Part | What it tells you |
|---|---|
| `bwr-toy-` | The model.  It is the same whichever way the model is imported. |
| `2.2.0` | The model version. |
| `+data.` and 12 characters | Which data content was loaded.  Two files with the same content give the same 12 characters. |
| `.types.` and 12 characters (optional) | **The selection part**: which fresh types were chosen (Section 8.1).  The 12 characters are the start of the SHA-256 hash of the sorted names joined by commas.  Two models built with the same set of types give the same part.  The default problem has no selection part. |
| `.local` (optional) | The data file is not a released one: you loaded your own file, or a released file that someone has changed. |
| `.modified` (optional) | The control or limit settings of the model were changed in Python after it was built.  This part appears only in results, not in `m.version`. |

Results with different identifiers come from different models or different data.  Therefore, they must not be mixed in one comparison.

**Where you can read it.**

| Where | How | What you get |
|---|---|---|
| The package | `toybwr.MODEL_VERSION` | The model version alone, for example `"2.2.0"`.  `toybwr.__version__` is the same object. |
| A built model | `m.version` | The full identifier for the data file `m` was built from. |
| A result | `result["model_version"]` | The full identifier, plus `.modified` if the settings were changed.  There is one value per call, not one per loading pattern. |
| The command line | `python -m toybwr --version` | The full identifier for the default 240-assembly data file, on standard output. |
| The command line, another data file | `python -m toybwr --version --data PATH` | The full identifier for the data file at PATH. |

A built model also gives `m.data_is_released` (`True` if the data file loaded is a released one, `False` if not, and then `m.version` ends with `.local`), `m.data_sha256` (the full data hash, 64 hexadecimal characters, computed when the model was built) and `m.data_path` (the absolute path of the data file the model was built from).  The package also gives `toybwr.RELEASED_DATA_SHA256`, the data hashes of the three released data files keyed by file name, and `toybwr.data_sha256(data)`, which computes the data hash of a loaded data dictionary.

**Read the identifier from the command line.**

1. From the repository root, run:

   ```
   python -m toybwr --version
   ```

2. Check the output.  It should be one line, the identifier, for example `bwr-toy-2.2.0+data.<12 hex>`.  The command exits with code 0 and evaluates nothing, and any other option except `--data` and `--fresh-types` is ignored.  With `--fresh-types`, the identifier carries the selection part of that problem.

If the data file cannot be loaded, the command prints one line that starts with `error:` and exits with code 2, as for any other run.  Every table run also prints the identifier on the error stream, in a line that starts with `model:`:

```
model: bwr-toy-2.2.0+data.<12 hex>
```

The table on standard output is unchanged, so a script that reads the table does not see this line.  If only standard output is redirected to a file, the identifier is not in that file.  Therefore, the identifier should be saved separately, for example with `python -m toybwr --version`.

**When the identifier changes.**

- **A new model version.**  `MODEL_VERSION` changes, so every identifier changes.
- **A changed data file.**  If any number or setting in a data file changes, its data hash changes, so the 12 characters change.  If the file is no longer a released one, the identifier also ends with `.local`.  This holds whether a user changes a released file or makes a separate copy.  If a released file in the repository is changed, the test suite also fails and names the file.
- **A choice of fresh types.**  A model built with `fresh_types` adds the selection part, so results scored on different choices, or on a choice and the default problem, carry different identifiers.
- **Settings changed in Python.**  If a user changes `m.ctl` (the control settings) or `m.lim` (the limit settings) of a built model, each result from that model gets `.modified` at the end of `result["model_version"]`.  `m.version` does not change, because it describes the model as built.  Changes to other attributes, such as the fuel tables, are **not** detected; therefore, the identifier cannot be relied on to show a change to those attributes.

Moving or renaming a data file does not change its identifier, because the model recognizes a released file by its content, not by its name or folder.

**Save the identifier with every result.**  The user should save `result["model_version"]` with each saved result, because it is always correct, including when settings were changed.  If `m.ctl` and `m.lim` are never changed, saving `m.version` once per run is enough.  Before saved results are compared, the user should check that they carry the same identifier; if they do not, they should be compared only after rerunning them on the same model version and data.

## 8.7 Errors and What to Do

When the model receives a bad input, it stops the call and raises an error with one message.  The message says where the problem is, what is wrong, what it received and what is allowed.  The model checks its inputs before it computes anything, so a bad call never returns partial or wrong numbers.

**Terms used in this section**

- **Exception:** Python's way of stopping a call with an error.  Each exception has a class (its kind) and a message.
- **`ToyBWRInputError`:** the class of every input error the model raises.  It is a kind of `ValueError`, so code that catches `ValueError` also catches it.
- **Load-time check:** a check that runs once, when a model is built from a data file.
- **Evaluation-time check:** a check that runs each time a checked function is called, such as `decode` or `evaluate_patterns`.
- **Context:** the first part of a message, before the colon.  It names the data file and key, or the function and argument, where the problem is.

### The two kinds of error

| Error | When | What to do |
|---|---|---|
| `OSError` (Python's own, for example `FileNotFoundError`) | The data file is missing or cannot be read.  The message names the path. | Check the path.  Paths are relative to the folder you run from; run from the repository root. |
| `ToyBWRInputError` | Any other bad input: a data file or an argument. | Read the message, fix the input it names, and run again. |

The model's input errors can be caught in other code as follows:

```python
from toybwr import ToyBWR, ToyBWRInputError

try:
    m = ToyBWR("my_core.json")
except ToyBWRInputError as e:
    print("bad data file:", e)
```

### How to read a message

Most messages have this form:

```
<context>: <what> must be <rule>; got <value or shape>
```

For a data file, the context is the file's name and the key, for example `bwr_toy_data_560.json: diffusion.hot.albedo`.  For a function call, it is the function and argument, followed by the data file's name in brackets, for example `ToyBWR.decode(keys) [bwr_toy_data.json]`.  The file name has no folder, so a message reads the same for a file in any folder.

### Data file errors (when you build a model)

These come from `ToyBWR(path)`.  The model checks the file once, in this order: it opens, it is valid JSON, its sections and keys are there, and each value is of the right kind and range.  The check stops at the first problem.

| Problem | Example message | What to do |
|---|---|---|
| Missing or unreadable file | `FileNotFoundError: [Errno 2] No such file or directory: 'my_core.json'` | Check the path. |
| Not valid JSON | `bwr_toy_data.json: not valid JSON at line 12 column 5 (Expecting ',' delimiter)` | Open the file at the line and column given and fix the syntax, often a missing comma or bracket. |
| Missing section | `bwr_toy_data.json: missing section 'cycle'` | Add the section.  The sections are `geometry`, `diffusion`, `fuel_types`, `cycle`, `limits`, `control` and `inventory`.  Other sections are allowed and ignored. |
| Missing key | `bwr_toy_data.json: missing key 'cycle.k_target'` | Add the key.  Compare with a released data file. |
| Wrong kind of value | `bwr_toy_data.json: cycle.n_steps must be an integer >= 1; got 0` | Numbers must be numbers (not `true` or `false`), finite, and whole where the key is a count. |
| Geometry | `bwr_toy_data.json: geometry.quarter_row_lengths must give an outline symmetric about the diagonal (octant symmetry)` | The quarter-core outline must be the same when mirrored about its diagonal.  Row lengths must be at least 1 and must not increase. |
| Diffusion values | `bwr_toy_data_560.json: diffusion.hot.albedo must be in [0, 1]; got 1.2` | D and Σa must be above 0; the albedo must be from 0 to 1. |
| Fuel types | `bwr_toy_data.json: fuel_types.B.b must be a finite number >= 0; got -0.01` | See the rules below this table. |
| Cycle values | `bwr_toy_data.json: cycle.dE_step_GWd_t must be > 0; got 0` | Every cycle value must be above 0; `n_steps` must be a whole number, 1 or more. |
| Limits | `bwr_toy_data.json: limits.SDM_min must be > 0; got 0` | `bundle_power_limit_MWt` and `SDM_min` must be above 0; `rod_worth_dk_inf` must be 0 or more; every limit must be a finite number. |
| Control settings | `bwr_toy_data.json: control.ceiling_width must be > 0 in ceiling mode; got 0` | See the rules below this table. |
| Inventory | `bwr_toy_data.json: inventory[17].type 'C' is not a defined fuel type (the inventory may use: A, B)` | Each bundle's `type` must be a fuel type defined in `fuel_types` and not a library type; the list names the types the inventory may use.  `batch` must be a non-empty text; `exposure` from 0 to 70 GWd/t; `id` equal to its place in the list, counting from 0. |
| Inventory with a library type | `bwr_toy_data.json: inventory[17].type 'E45G4' is a library type; the data file's inventory uses non-library types only` | Use A or B (or another type without `"library": true`) in the inventory.  Library types enter a problem only as fresh types chosen with `fresh_types`. |
| Fuel-type descriptors | `bwr_toy_data.json: missing key 'fuel_types.E45G4.n_gd_rods'` | A fuel type that has any of the keys `library`, `enrichment_wt_pct`, `gd2o3_wt_pct` and `n_gd_rods` must have all three descriptors, and they must agree with each other and with the curve.  The other messages are listed below this table. |
| Assembly loadings | `bwr_toy_data.json: fuel_types.A.gd2o3_kg_per_m is 0.24531, but enrichment_wt_pct 4.2, gd2o3_wt_pct 5.0, n_gd_rods 8 and loading_basis give 0.245299 (tolerance 1e-06 kg/m)` | A data file with `loading_basis` must give both loadings of every fuel type, and each must agree, within 1 × 10⁻⁶ kg/m, with the value computed from the type's enrichment, Gd2O3 content and Gd rod count on the basis (Appendix J.7).  After a change of a descriptor or of `cycle.assembly_mass_tHM`, recompute the loadings by the formulas of Appendix J.7, or remove `loading_basis` and every loading key.  The other messages are listed below this table. |

Some checks keep the wording they had in earlier versions, without the file name in front:

- Fuel types: `fuel-type field 'k0' must be finite numbers` and `fuel types need k0 > 0, k_peak > 0 and E_bo >= 0`.  Each fuel type also needs `b` of 0 or more, finite `cold_swing0` and `cold_swing_slope`, `cost_Musd` of 0 or more, and, if present, a text `label`.
- Limits: `limit 'SDM_min' must be a finite number, got nan`.
- Control settings:
  - `control mode must be 'sequence' or 'ceiling'`
  - `control rank_by must be 'haling', 'kinf' or 'power'`
  - `control needs an integer max_iter >= 1 and booleans enabled and pc`
  - `control field 'k_crit' must be a finite number >= 0`, and the same text for `search_tol_dk` and `x_guess`
- Inventory: `candidate exposures must lie in 0-70 GWd/t`.
- Fuel-type descriptors.  These checks apply to every fuel type that has at least one of the keys `library`, `enrichment_wt_pct`, `gd2o3_wt_pct` and `n_gd_rods`.  A data file whose fuel types have none of these keys is checked as in version 2.0.0.  The examples use the 240-assembly file:
  - `bwr_toy_data.json: fuel_types.E45G4.library must be true or false; got 1`
  - `bwr_toy_data.json: fuel_types.E45G4.enrichment_wt_pct must be a number in (0, 20]; got 45`
  - `bwr_toy_data.json: fuel_types.E45G4.n_gd_rods must be an integer >= 0; got 12.5`
  - `bwr_toy_data.json: fuel_types.E45G0.gd2o3_wt_pct must be a number in [0, 20] (null only for a type with Gd rods); got null`
  - `bwr_toy_data.json: fuel_types.E45G4 has n_gd_rods 0 but gd2o3_wt_pct 4; a type without Gd rods has gd2o3_wt_pct 0`
  - `bwr_toy_data.json: fuel_types.E45G4 has n_gd_rods 12 but gd2o3_wt_pct 0; a type with Gd rods has gd2o3_wt_pct > 0 (or null when not stated)`
  - `bwr_toy_data.json: fuel_types.E45G0 has no Gd rods but E_bo 6.0; a type without Gd has E_bo 0`
  - `bwr_toy_data.json: fuel_types.E45G4 has 12 Gd rods but E_bo 0; a type with Gd has E_bo > 0 (a two-mode curve)`
  - `bwr_toy_data.json: fuel_types.E45G4 has 12 Gd rods but k_peak 1.02 is not above k0 1.03; a type with Gd has a burnable-absorber rise (k_peak > k0)`
  - `bwr_toy_data.json: fuel_types.E45G4.cost_Musd must be > 0; got 0`
  - `bwr_toy_data.json: fuel_types.E45G0 has E_bo 0, so k_peak must equal k0 (a single-mode curve); got k0 1.32, k_peak 1.3`

  A value from the data file is printed as the file's value was read: `null`, `true` and `false` for those JSON words, and otherwise the number as Python reads it, so a file value written `1.30` prints as `1.3`.
- Assembly loadings.  These checks apply to a data file that has the section `loading_basis` or any of the keys `u235_kg_per_m` and `gd2o3_kg_per_m`.  A data file with none of them, such as a data file of version 2.1.0 or 2.0.0, is checked as before and still loads.  The checks take the basis first, then the fuel types in sorted order, and stop at the first rule broken:
  - `bwr_toy_data.json: loading_basis must be an object; got list`
  - `bwr_toy_data.json: missing key 'loading_basis.n_fuel_rods'`
  - `bwr_toy_data.json: loading_basis.active_height_m must be a number > 0; got 0`
  - `bwr_toy_data.json: loading_basis.n_fuel_rods must be an integer > 0; got 92.5`
  - `bwr_toy_data.json: fuel_types.A has u235_kg_per_m but the file has no loading_basis; add the block or remove the loadings`
  - `bwr_toy_data.json: missing key 'fuel_types.A.gd2o3_kg_per_m' (the file has loading_basis, so every fuel type has both loadings)`
  - `bwr_toy_data.json: fuel_types.A has no enrichment_wt_pct, gd2o3_wt_pct or n_gd_rods; a file with loading_basis describes every fuel type`
  - `bwr_toy_data.json: fuel_types.A has gd2o3_wt_pct null, so its Gd2O3 loading cannot be checked; a file with loading_basis states gd2o3_wt_pct`
  - `bwr_toy_data.json: fuel_types.E42G2 has n_gd_rods 12, more than loading_basis.n_fuel_rods 10`
  - `bwr_toy_data.json: fuel_types.A.u235_kg_per_m must be a number >= 0; got null`
  - `bwr_toy_data.json: fuel_types.E45G4.u235_kg_per_m is 2.125984, but enrichment_wt_pct 4.6, gd2o3_wt_pct 4, n_gd_rods 12 and loading_basis give 2.173228 (tolerance 1e-06 kg/m)`

  The recomputed value is printed rounded to six decimals.
- Three checks run after the model has worked out the core layout:
  - there must be at least as many candidate bundles as core positions: `inventory has 59 candidates, fewer than the 60 core positions`;
  - the reference loading pattern, if the file has one, must list one different candidate for each position: `reference_pattern must list n_pos distinct candidate ids, one per position`;
  - k-inf must stay above 0 over a cycle: `k-inf curves go non-positive within the exposure range of a cycle`.

### Argument errors (when you call a function)

These come from the model's public functions, and the checks run on every call, before any physics.

| Function and problem | Example message | What to do |
|---|---|---|
| `decode(keys)`: wrong shape, or values that are not finite numbers | `ToyBWR.decode(keys) [bwr_toy_data.json]: keys must have shape (P, 78); got (5, 247)` | Give one row of keys per loading pattern, with one value per candidate of the loaded core: 78 for 240 assemblies, 182 for 560, 247 for 764.  Here the keys were made for the 764-assembly core. |
| `encode(pattern)`: a candidate used twice, out of range, or the wrong shape | `ToyBWR.encode(pattern) [bwr_toy_data.json]: candidate 12 appears twice` | Give one candidate id per core position, each from 0 to (number of candidates − 1), with no repeats. |
| `evaluate_patterns(pat)`: a candidate loaded twice | `ToyBWR.evaluate_patterns(pat) [bwr_toy_data.json]: loading 3 loads candidate 41 at positions 7 and 22` | Each loading pattern must use each candidate at most once.  Loading patterns and positions are counted from 0.  The same function also checks the shape, that the ids are whole numbers and that each is in range. |
| `ToyBWR(fresh_types=...)`: not `None`, `"all"` or a list of names | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types must be None, 'all' or a list of fuel-type names; got 3` | Give `None`, `"all"`, or a list or tuple of names. |
| `ToyBWR(fresh_types=...)`: `"all"` written with other letter case, for example `"ALL"` or `"All"` | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types must be None, 'all' or a list of fuel-type names; got 'ALL' (did you mean 'all'?)` | Write `"all"` in lower case. |
| `ToyBWR(fresh_types=...)`: one name not in a list | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types must be None, 'all' or a list of fuel-type names; got 'E45G4' (put one name in a list: ['E45G4'])` | Put the name in a list, as the message shows. |
| `ToyBWR(fresh_types=...)`: an element that is not a name | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types[2] must be a fuel-type name (str); got 7` | Give each fuel type by its name, as text. |
| `ToyBWR(fresh_types=...)`: an empty list | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types must name at least one fuel type; got []` | Name at least one type, or leave `fresh_types` out for the default problem. |
| `ToyBWR(fresh_types=...)`: a name twice | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types names 'E45G4' twice` | Name each type once. |
| `ToyBWR(fresh_types=...)`: a name that is not a fuel type of the data file | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types[1] 'E45G9' is not a fuel type of this data file (defined: A, B, E42G0, ..., E49G8)` | Use a name from the list.  The message lists every defined type in full, sorted; the "..." here only shortens the example. |
| `ToyBWR(fresh_types=...)`: a list whose only name is `"all"` in other letter case, for example `["ALL"]` (this is also what `--fresh-types ALL` gives) | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types[0] 'ALL' is not a fuel type of this data file; did you mean 'all'?` | Give `"all"` in lower case and not in a list, or `--fresh-types all` on the command line. |
| `ToyBWR(fresh_types=...)`: `"all"` inside a list, `["all"]` | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types[0] 'all' is not a fuel type of this data file; give 'all' on its own, not in a list` | Give `"all"` on its own, not in a list. |
| `ToyBWR(fresh_types=...)`: a data file whose inventory has no fresh entry | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types needs at least one fresh entry in the inventory to set the number of fresh candidates per type; this data file has none` | Use a data file whose inventory has at least one entry with the batch `"fresh"`. |
| `evaluate_loading(t, ...)`: a fuel-type index that is not allowed | `ToyBWR.evaluate_loading(t) [bwr_toy_data.json]: fuel-type index must be 0..1 (A, B); got -1 at loading 0, position 5` | Use whole numbers from 0 to (number of fuel types − 1).  A negative index is an error.  A float array of whole numbers is accepted.  The message lists every fuel type in index order, so it also maps each index to its name; with `fresh_types="all"` it lists all 42 names, with the range `0..41`. |
| `evaluate_loading(E0)`: an exposure that is negative, not finite, or so large that k-inf is not above 0 | `ToyBWR.evaluate_loading(E0) [bwr_toy_data.json]: exposure 15000 GWd/t at loading 2, position 0 gives non-positive k-inf for type A; exposures are in GWd/t (was MWd/t passed?)` | Give exposures in GWd/t.  The hint about MWd/t appears when the value is above 1000: divide by 1000. |
| `evaluate_loading(fresh)` on a problem with a choice of fresh types: a fresh position with a type that is not a fresh type of the problem | `ToyBWR.evaluate_loading(fresh) [bwr_toy_data.json]: loading 0, position 5 is marked fresh with type A, which is not a fresh type of this problem (fresh types: E45G4, E46G4)` | Load fresh only the types in `m.fresh_types`.  This check runs only on a problem with a choice, and only when `fresh` is given. |
| `evaluate_loading(fresh, cost, n_fresh)`: wrong shape or not finite | `ToyBWR.evaluate_loading(fresh) [bwr_toy_data.json]: fresh must have shape (4, 60); got (60,)` | `fresh` must have the same shape as `t`; `cost` and `n_fresh` one value per loading pattern. |
| No loading patterns at all (an empty batch) | `ToyBWR.evaluate_patterns(pat) [bwr_toy_data.json]: at least one loading is needed; got shape (0, 60)` | Pass at least one loading pattern.  Each function gives its own context.  The last number is the number of core positions (60 for 240 assemblies), or, for `decode`, the number of candidates (78 for 240 assemblies). |
| `reference_keys()` when the data file has no reference loading pattern | `the data file has no reference_pattern` | Use a data file with a `reference_pattern`, or make your own keys. |
| `reference_keys()` on a problem with a choice of fresh types | `this model was built with fresh_types and has no reference_pattern; the reference loading belongs to the default problem` | Call `reference_keys()` on a model of the default problem, or make your own keys. |
| `fuel_loadings(types)`: not `None`, a list or a tuple | `ToyBWR.fuel_loadings(types) [bwr_toy_data.json]: types must be None or a list of fuel-type names; got int` | Give `None`, or a list or tuple of names. |
| `fuel_loadings(types)`: one name not in a list | `ToyBWR.fuel_loadings(types) [bwr_toy_data.json]: types must be None or a list of fuel-type names; got the str 'E45G4' (write ['E45G4'])` | Put the name in a list, as the message shows. |
| `fuel_loadings(types)`: an element that is not a name | `ToyBWR.fuel_loadings(types) [bwr_toy_data.json]: types[0] must be a fuel-type name (str); got 3` | Give each fuel type by its name, as text. |
| `fuel_loadings(types)`: a name that is not a fuel type of the data file | `ToyBWR.fuel_loadings(types) [bwr_toy_data.json]: types[1] 'E45G9' is not a fuel type of this data file (defined: A, B, E42G0, ..., E49G8)` | Use a name from the list.  The message lists every defined type in full, sorted; the "..." here only shortens the example. |
| `fuel_loadings()` on a data file without loadings, such as a data file of version 2.1.0 or earlier | `ToyBWR.fuel_loadings(types) [my_core.json]: the data file has no assembly loadings (no loading_basis); data files before 2.2.0 have none` | Use a data file with `loading_basis` and loadings, or compute the loadings by the formulas of Appendix J.7. |
| `solve_core(kinf_map, params, tol)`: a bad map | `solve_core(kinf_map): map 2 has NaN at fuel position (3, 4) of map 0` | The map must be 2D or 3D, with k-inf above 0 at every fuel position, NaN only outside the core, the same NaN layout in every map, and no infinities; `tol` must be above 0. |
| `power_iteration(...)`: sizes that do not match | `power_iteration(kinf): last dimension must be 60 to match Ainv; got 140` | Give k-inf with one value per node of the operator, finite and above 0. |
| `build_operator(mask, params)`: a bad setting | `build_operator(params): symmetry must be 'quarter' or 'none'; got 'half'` | `D`, `sigma_a` and `h` must be above 0, `albedo` from 0 to 1, and `mask` must mark at least one node. |

Keys and loading patterns sized for another core give the same shape message, with the shape the loaded core expects and the shape that was passed, and the data file's name in the message shows which core is loaded.  A one-dimensional array of the wrong length gives the same shape message, with the expected length; `t` and `E0` must both be one-dimensional or both two-dimensional.

**Inputs that are allowed.**  These are not errors and keep working:

- keys a little outside 0 to 1 in Python calls (`decode` only sorts them);
- exposures above 70 GWd/t carried from earlier cycles, in `evaluate_loading`, as long as k-inf stays above 0;
- the same fuel type and exposure repeated at many positions, for example many fresh bundles at 0.0 GWd/t.

### Command-line errors

`python -m toybwr` prints errors as one line on the error stream and exits with code 2; on success it exits with code 0.  The line has this form:

```
error: <error class>: <message>
```

| Problem | What you see | What to do |
|---|---|---|
| Missing data file | `error: FileNotFoundError: [Errno 2] No such file or directory: 'nosuch.json'` | Check the path after `--data`.  It is printed as you typed it. |
| Missing key file | `error: FileNotFoundError: nosuch.csv not found.` | Check the path after `--keys`. |
| A bad data file | `error: ToyBWRInputError: ` followed by one of the data-file messages above, for example `error: ToyBWRInputError: bad_nsteps.json: cycle.n_steps must be an integer >= 1; got 0` | Fix the data file as described above. |
| A bad key file | `error: ToyBWRInputError: ` followed by a message about the shape, a value that is not finite, or a value outside [0, 1] | Each row needs one value per candidate, each from 0 to 1.  The messages are `each key row needs 78 values; got shape (2, 77)` (the number is the number of candidates of the loaded core; the shape is that of your file) and `keys must be finite numbers in [0, 1]` (for a value that is not a finite number and for a value outside [0, 1]). |
| A negative `--random` | `error: ToyBWRInputError: --random must not be negative` | Give 0 or more.  `--random 0` gives 5 loading patterns. |
| `--reference` with a data file that has no reference loading pattern | `error: ToyBWRInputError: my_core.json has no reference_pattern` | Use `--keys` or `--random` instead. |
| `--reference` together with `--keys` or `--random`, or an unknown option | the command line's own usage message and `python -m toybwr: error: ...` | Use one of `--reference`, `--keys` and `--random` at a time. |
| `--fresh-types` together with `--reference` | `error: ToyBWRInputError: --reference evaluates the data file's own inventory; it cannot be combined with --fresh-types` | Use `--random` or `--keys` on a problem with a choice, or leave out `--fresh-types` to evaluate the reference loading pattern. |
| `--fresh-types` with an empty name, for example `E45G4,,E46G4` or `""` | `error: ToyBWRInputError: --fresh-types has an empty name; give 'all' or names separated by commas` | Give `all`, or names separated by single commas. |
| `--fresh-types` with no value | the command line's own usage message and `python -m toybwr: error: argument --fresh-types: expected one argument` | Give `all` or a list of names after the option. |
| `--fresh-types` with a bad name | `error: ToyBWRInputError: ` followed by one of the `fresh_types` messages above, for example `error: ToyBWRInputError: ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types[0] 'E45G9' is not a fuel type of this data file (defined: A, B, E42G0, ..., E49G8)` | Use a name from the list. |
| `--fresh-types` with `all` in other letter case, for example `ALL` or `All` | `error: ToyBWRInputError: ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types[0] 'ALL' is not a fuel type of this data file; did you mean 'all'?` | Write `--fresh-types all`. |

The command line checks an empty name first, then `--reference`, then the names.  If `--fresh-types` is given twice, the last value is used, as for every other option.

`--version` reports a data file that cannot be loaded in the same way.

## 8.8 Functions without Input Checks

These functions do not check their inputs, because the model calls them many times in every evaluation and a check there would slow every evaluation down.  Their docstrings say "no input checks; called on the hot path".

`kinf_two_mode`, `dominance_estimate`, `ToyBWR.kinf_hot`, `ToyBWR.kinf_cold`, `rod_fraction`, `haling_shape`, `critical_search`, `state_solve`, `_cycle_length` and `_exposure_at_target`.

A user who calls one of them directly must give it valid inputs, because a bad input there can raise a numpy error, or return numbers without meaning, instead of a clear message.  The model also does not check:

- control settings changed in `m.ctl` after the model is built (the version identifier in each result shows the change; Section 8.6);
- results that become unphysical during depletion.  A check there would stop a whole batch because of one extreme loading pattern.

## 8.9 The Model's Own Tests

1. Run:

   ```
   python -m pytest toybwr/tests
   ```

2. Read the last line, which should show only passed and skipped tests, and no failures or errors.

These tests import only `toybwr`, so they pass on a checkout where no other code of the repository can be imported.  They also run as part of the repository's whole suite, `python -m pytest tests`.  The suite should be run before loading patterns or optimizers are compared, or new results are compared with old ones.  The user guide's section "Check the model is healthy" explains each message of the regression lock, the test that compares the model's outputs with the stored outputs of the released version.

# 9. Use as an Optimization Test Problem

Any optimizer can use the model through `ToyBWR.decode` and `ToyBWR.evaluate_patterns`: the optimizer proposes key vectors in $[0, 1]^{78}$, the model decodes them into loading patterns and evaluates them, and the optimizer reads the cycle-length shortfall, the secondary measures and the constraint violation from the results.  The random-key encoding (Section 4.2) turns the permutation problem into a box-bounded real problem, so continuous and discrete optimizers alike can work on it without a repair step.  An optimizer that moves between loading patterns directly, for example by swapping two assemblies, can call `evaluate_patterns` or `evaluate_loading` without the keys.

The two instances of Section 4.10 are three result keys each of one evaluation:

| Instance | $c$ | $s$ | $cv$ |
|---|---|---|---|
| BWR-cost | `shortfall` (EFPD) | `cost` (M\$) | `cv` |
| BWR-margin | `shortfall` (EFPD) | `pbpr` (ratio) | `cv` |

An acceptable pattern has $cv = 0$ and $c \le 5$ EFPD.  For example, for 100 random key vectors of the base core:

```python
import numpy as np
import toybwr

m = toybwr.ToyBWR()                                       # base core, 240 assemblies
X = np.random.default_rng(0).random((100, m.n_cand))      # 100 key vectors
r = m.evaluate_patterns(m.decode(X))                      # all results (Table 7)
bwr_cost = (r["shortfall"], r["cost"], r["cv"])           # c (EFPD), s (M$), cv
bwr_margin = (r["shortfall"], r["pbpr"], r["cv"])         # c (EFPD), s (ratio), cv
acceptable = (r["cv"] <= 0) & (r["shortfall"] <= 5.0)
```

The model does not decide how an optimizer combines $c$, $s$ and $cv$.  An optimizer that needs one number per loading pattern, such as simulated annealing, needs a scalar: a weighted sum, a penalty on $cv$, or a lexicographic order (first $cv$, then $c$, then $s$) are all reasonable, and the choice is the optimizer's own.  The repository's optimization code also defines the two instances as ready-made problem objects on the base core; the user guide describes them.

Three points matter when an optimizer uses the model:

1. **Batch size.**  An evaluation of 300 loading patterns at a time costs about 2 to 3 ms per pattern for the base core on one processor core of the developers' machine; Appendix B gives the cost for the larger variants.  Scoring one loading pattern per call is a normal way of working, but it costs several times more per loading pattern, because the calculation is vectorized over the batch.
2. **Batch effect.**  A loading pattern's power-shape results can differ slightly with the other loading patterns in its batch, and on the 560- and 764-assembly cores this goes beyond the model's reproducibility limits (Section 12.2).  Its PBPR and $cv$ stay within their limits.
3. **Checks on each result.**  The diagnostic keys should be checked after each evaluation, and `result["model_version"]` should be saved with every saved result (Sections 8.4 and 8.6).

To start from the reference pattern, an optimizer can include `m.reference_keys()` among its first key vectors.

# 10. Verification

## 10.1 Unit Tests

The repository's test suite, which also runs the model's own tests (Section 8.9), holds unit tests of the model's physics, and all of them pass (`python -m pytest tests`).  The tests confirm the following:

1. Poisoned fuel follows two linear segments, rising and then falling, with the peak exactly at $E_{bo}$, and unpoisoned fuel follows one falling line.
2. A uniform core with reflective boundaries gives k-eff equal to k-inf within 10⁻⁶ and a flat flux, for both the quarter core and the same outline with no symmetry (reflective on every side).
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

Beyond these unit tests, the suite holds the regression lock, which compares every output of a fixed set of loading patterns with the stored outputs of the released version, and the checks of the error messages, the version identifier and the package's independence from other code.

## 10.2 Independent Check

The independent check described in this section and in Sections 10.3 and 10.4 ran on an earlier version of the model.  That version had a core of 156 assemblies (39 in the quarter) with an inventory that included an unpoisoned fuel type, and k-inf lines of lower reactivity.  It also had three thermal limits (MFLCPR with an OLMCPR of 1.38, a planar linear heat generation rate limit and an RPF limit) and a rod rule that inserted the blades between the highest-power bundles first, without octant symmetry.  The diffusion solve, the reactivity-model form, the critical-search method and the interface have not changed since, and the unit tests of Section 10.1 pass on the current version.  However, the developers have not rerun the physics-trend checks on the current data, which since include the hot blade worth of 0.22 (Appendix H).

The developers built the base model as a proof of concept, in which one agent built the model and a second agent, which did not build it, planned its checks from the requirements, reran everything from the instructions alone in a fresh copy and set the verdict by a fixed rule (Reference 12).  The check ran twice; the second round followed a repair that added the control-rod treatment.  Table 8 summarizes the second round for the requirements on the model itself.

Table: **Table 8.**  Results of the independent check (round 2).

| Requirement | Result | Outcome |
|----------|----------|---|
| Cheap: 19,100 evaluations in 60 s or less on one core | 13.8 to 17.3 s | pass |
| Interface: the instances run inside an existing optimization harness with no change to the optimizers | all ten optimizers in the harness ran; their files unchanged | pass |
| Physics trends: fresh fuel in place of thrice-burned fuel raises cycle length; fresh fuel on the periphery lowers it; reactive fuel in one control cell worsens the cold SDM | 10 of 10, 5 of 5 and 3 of 3 cases | pass |
| Physics trend: clustering fresh assemblies raises peaking and worsens MFLCPR and the planar linear heat generation rate ratio | 6 of 6 cases with four fresh assemblies; 1 of 2 cases with eight | fail |
| Two-mode reactivity model and diffusion solution | see below | pass |
| Constraints bind but can be met | 91.2% of 2,000 random patterns infeasible; feasible patterns that meet the target found | pass |
| Objectives conflict | 18 non-dominated (cycle length, cost) points; the cheapest feasible pattern (11.05 M\$) reaches only 341.6 EFPD | pass |

The physics checks of the reactivity model and the diffusion solution were the most direct.  The checker wrote its own one-group, five-point finite-difference eigenvalue solver (a dense generalized eigenproblem), from the node balance and parameters stated in the instructions alone, and compared it with `solve_core` on three random k-inf maps on the quarter core and one on a 9 × 9 square with vacuum boundaries.  The k-eff values agree to between 6 × 10⁻¹³ and 5.9 × 10⁻¹², and the fluxes to within 10⁻⁹.  The k-eff and power shapes that the evaluation uses internally agree with `solve_core` on the same maps to within 7 × 10⁻⁹ and 6 × 10⁻⁷ with all rods out, and to within the check tolerances of 10⁻⁴ and 10⁻³ with the rods found by the critical search.  The reactivity lines are linear on each segment to within 5 × 10⁻¹⁶ in the second difference, with the peak at $E_{bo}$.

## 10.3 The Clustering Trend

The one failed requirement is that clustering fresh assemblies should raise the core-wide peaking.  The developers traced the failure to the small size of the 156-assembly core and the rod treatment, not to an error in the solution.  The mechanism is as follows.  In a small core with a center-peaked flux, the position of the fresh fuel matters more to the core-wide peak than whether the fresh fuel is clustered.  Without rods, the core peak sits at BOC on a once-burned assembly at the core center, right at its gadolinium burnout peak, and moving four fresh assemblies changes that peak by less than 2 percent.  The control-rod critical search removes that BOC peak (the share of random patterns with the cycle peak at BOC falls from 36 percent to 7 percent), and the cases from the first check round now pass.  However, the hottest-first rule rods a fresh cluster first and so holds it down, and fuel that is rodded early peaks late.  Therefore, in broad samples, clustering raises the core-wide peak only about half the time.

Clustering does raise the peak among the fresh assemblies themselves in every case tried, so the local physics goes the right way.  The developers also tried a lower and a higher rod worth, depletion without the predictor-corrector and the ceiling rod mode; none made the trend robust.  Therefore, while the model reproduces the other expected trends, a user should not rely on it to penalize fresh-fuel clustering.

## 10.4 Other Known Shortcuts

The independent check also found that the first-order choice of the stuck cell (Section 4.9) misses a worse stuck cell in 16 of 200 random patterns, overstates the SDM by up to 0.029 Δk, and wrongly counts 3 of 200 patterns as meeting the SDM limit.  In that version, the power iteration used a fixed tolerance and iteration cap and gave no warning if it stopped early, and the critical search gave no warning if it failed to converge.  However, the check found no search failure in 2,000 random patterns (16,000 states) with the earlier data.  The current version still uses a fixed tolerance and cap, but each result now reports, for each loading pattern, how many of its solves stopped at the cap and whether each rod search converged (the diagnostic keys of Section 8.4).  With the data of version 2.0.0 and the limit of 16 iterations, no solve stops at its iteration cap and every rod search reaches its tolerance, on 300 random patterns of each of the three cores and on the three reference patterns.  This holds for the shipped "ceiling" rod mode.  The "sequence" mode, which the data file offers for testing only (Section 4.5), can end a search outside its tolerance: on one loading pattern of the developers' test set for the base core, the search ends 5.4 × 10⁻⁵ beyond its tolerance after 16 iterations.  `search_converged` reports such a miss as `False`.

# 11. Reference Loading Pattern

To show the model at work, the developers evaluated the reference loading pattern of the base core (Section 4.1).  The pattern loads 24 fresh assemblies at a cost of 28.80 M\$ and reaches 717 EFPD, 97 EFPD past the 620 EFPD target.  However, it is not feasible: the PBPR reaches 1.296 (an RPF of 2.54), above the bundle power limit.  Its cold SDM, +0.0141 Δk, meets the limit of 0.010 Δk.  The right panel of Figure 2 shows its rodded BOC power, and Figure 3 shows its cycle history.

![](figures/fig-cycle-history.png){width=92%}

**Figure 3.**  Cycle history of the reference loading pattern of the base core, in version 2.0.0.  Left: hot ARO k-eff at the eight computed depletion states.  The cycle ends past the last state, where the last step's slope, extended in a straight line, reaches 1.000 (the dark solid line labeled k-eff = 1.000); the dashed line marks that end, at 717 EFPD.  Right: the peak rodded relative power at each computed state, with the peak of the Haling target and the bundle power limit.

The results show the expected behavior of a core in which every assembly carries gadolinium.  The ARO k-eff rises from 1.062 at BOC as the gadolinium burns out in the fresh fuel, because the burnout more than offsets the depletion of the burned fuel; that rise of 0.0106 is the $R$ in the SDM.  Once the poison is gone, k-eff falls.  It is still above 1.000 at the last computed state, and the model extends the last step in a straight line to find where it reaches 1.000, at approximately 18.3 GWd/t.

The Haling rod rule works as intended up to the target exposure.  The Haling target of the reference pattern has a peak relative power of 1.52.  The rodded peak stays between about 1.5 and 1.8 from BOC to 15 GWd/t, inside the bundle power limit (a relative power of 1.96; Figure 3).  In version 2.0.0, a single blade sits at the core center and is fully inserted at BOC, and the rodded BOC peak is 1.54 (Figure 2; Appendix H).  The limit is evaluated up to and including the first state at or past the target exposure, which is the state at 17.5 GWd/t.  By then the core has passed the end of the Haling cycle (15.84 GWd/t), the rods are nearly all out, and the power shape has drifted from the target, so the peak rises to 2.54 and the bundle power limit fails.  This is the excess reactivity of the reference pattern at work: a pattern that reaches the target with less excess would end its cycle closer to the Haling shape.  The SDM meets its limit.  Therefore, the reference pattern is a conventional starting point that a designer or a search must improve, for example by trading the excess cycle length for margin.

# 12. Known Limits

The model is a toy, and its numbers are not plant numbers (Section 6).  This section states the known limits of the model's own calculation, each with its measured size, and the developers keep each measurement as a standing check.

## 12.1 Flux Error on Slow-Converging Loading Patterns

The model finds k-eff and the flux with power iteration and Chebyshev acceleration (Section 4.4).  Chebyshev acceleration needs an upper bound $\beta$ on the dominance ratio, a number between 0 and 1 that measures how quickly the flux iteration settles; the closer it is to 1, the more iterations a solve needs.  The model uses one fixed bound for each core, hot and cold.

Some loading patterns, mostly with control rods in, have a dominance ratio above that bound, on all three cores.  The developers searched for such loading patterns and keep the hardest they found as a stored set of 370 difficult loading patterns per core.  In version 2.0.0 the largest dominance ratios found are 0.979 to 0.994 on the 240-assembly core and up to 0.9995 on the 764-assembly core.  On these loading patterns the solve converges more slowly than the bound assumes:

- **k-eff is not affected** beyond its limit: it stays within 1 × 10⁻⁶ of the converged value on every map (largest difference 1.1 × 10⁻⁷).
- **On the 240- and 560-assembly cores, the flux meets the check's limit of 1 × 10⁻⁴** on every loading pattern of the stored set (largest error 2.35 × 10⁻⁵ and 3.06 × 10⁻⁵).
- **On the 764-assembly core, the flux of five maps is not converged as tightly as the check requires.**  A map is one loading pattern at one depletion state and rod position, as one solve sees it.  The solve stops at a tolerance of 1 × 10⁻⁶, and on these maps it stops before the flux has fully settled.  Each is the hot rodded map at the beginning of the cycle of one of the most deeply rodded loading patterns that the deliberate search for difficult loading patterns found (stored-set indexes 330, 331, 332, 333 and 340).  On these maps the flux differs from the fully converged flux by more than the verification limit of 1 × 10⁻⁴.  Table 12-1 gives each map's flux difference for a solve that starts from the previous step's flux, as the rod search does (a warm start), and for a solve from a flat start.  The largest difference is 1.3416 × 10⁻⁴, about 1.3 times the limit, on set 340 with a warm start.  From a flat start the largest is 1.2543 × 10⁻⁴, on set 331.  Every other map and solve of the 764-assembly core in the stored difficult-loading and regression sets meets 1 × 10⁻⁴ (largest 9.9964 × 10⁻⁵, on set 334).
- The error grows with how far the dominance ratio is above the bound, so a loading pattern that an optimizer reaches by chance could be somewhat worse.

Table: **Table 12-1.**  The five maps of the 764-assembly core whose flux error exceeds 1 × 10⁻⁴ in version 2.0.0 (hot, rods in, beginning of cycle).  The project lead, who owns the model's goals and decides its open questions, accepted these measured values, and the verification holds each of these maps to its own measured flux error.

| Loading pattern of the stored set | Dominance ratio (flat-started map) | Flux error, flat start | Largest flux error, warm started (dominance ratio of that solve) |
|---|---|---|---|
| 330 | 0.99938 | 1.1041 × 10⁻⁴ | 1.0991 × 10⁻⁴ (0.99938) |
| 331 | 0.99946 | 1.2543 × 10⁻⁴ | 1.2594 × 10⁻⁴ (0.99946) |
| 332 | 0.99933 | 9.8649 × 10⁻⁵ | 1.0061 × 10⁻⁴ (0.99933) |
| 333 | 0.99939 | 1.1012 × 10⁻⁴ | 1.2693 × 10⁻⁴ (0.99946) |
| 340 | 0.99939 | 1.0978 × 10⁻⁴ | 1.3416 × 10⁻⁴ (0.99950) |

Four of the five maps have the larger error warm started; set 330 has the larger error from a flat start.  Set 332 meets the limit from a flat start, at 9.8649 × 10⁻⁵, and misses it only warm started.  The Chebyshev bound on the 764-assembly core is 0.995.

The model keeps these numbers, because the project lead decided to document the error rather than change the solve.  The project lead accepted the measured values of the five maps, and the verification holds each of them to its own measured flux error (Table 12-1).  The stored set of difficult loading patterns checks it on every change, and any new solve method must still pass the flux check on every map, with no exception (Appendix G.2).

For comparing loading patterns and optimizers on this model, the error needs no action: every loading pattern is scored by the same solve, and the same loading pattern always gets the same numbers.  However, the bundle powers of a slow-converging loading pattern should not be read as closer than about 1.4 × 10⁻⁴ to the fully converged solution of the model's own equation.  The measured cases are deeply rodded hot maps at the beginning of the cycle, with a dominance ratio above the Chebyshev bound, and the five that miss 1 × 10⁻⁴ are on the 764-assembly core.  The model gives no per-loading signal of this error: each of these solves meets its own stopping test, so the diagnostic keys do not flag it.

## 12.2 Batch Dependence: Results Can Shift Slightly with the Other Loading Patterns in a Batch

A loading pattern can be scored alone, or with others in a single batch call, which is one call to `evaluate_patterns` or `evaluate_loading` that scores several loading patterns together.  A loading pattern's results can differ slightly depending on which other loading patterns are in the same batch call, and this is the **batch effect** (also called batch dependence).  The same loading pattern, scored alone and scored in a batch, can give slightly different numbers.

In version 2.0.0, the batch effect stays within the model's reproducibility limits (listed below) for most results.  The exceptions are on the two larger cores:

- **764-assembly core.**  The **power-shape outputs**, the results that describe how power is spread across the core, go beyond the limits.  They reach up to 1.2 × 10⁻³ on relative powers (`rpf_states`) and 1.6 × 10⁻⁴ on the peak relative power (`rpf_max`).  The exposures at each state (`E_states`) also go beyond their limit, up to 1.3 × 10⁻³ GWd/t.  The peak bundle power ratio (`pbpr`), the violation sum (`violations`), the constraint violation (`cv`) and the exposures at the target (`E_target`) stay within their limits.  Before version 2.0.0 they did not.
- **560-assembly core.**  The relative powers (`rpf_states`) go beyond the limit, up to 1.9 × 10⁻⁴.  The peak relative power (`rpf_max`) reaches 1.2 × 10⁻⁴, just over its limit of 1 × 10⁻⁴.  Before version 2.0.0 it stayed within the limit on this core (6.1 × 10⁻⁵).  In version 2.0.0, the slowest loading patterns of this core need more iterations (361 in one solve, against 297 before), and the effect on `rpf_max` grows with them.  This is part of the documented batch effect.  `pbpr`, `violations` and `cv` stay within their limits.
- **240-assembly core.**  Every result stays within its limit.

The batch effect does not change k-eff, cycle length, costs or rankings at the measured level.

**How it was measured.**  For each core, the developers built 10 batches of 75 loading patterns.  Each batch holds the 8 slowest-converging loading patterns found for that core and 67 random loading patterns, and each batch was scored in three orders.  Every loading pattern was also scored alone.  The table shows, for each core, the largest difference between a loading pattern's result in a batch and the same loading pattern scored alone, over all 75 loading patterns, 10 batches and 3 orders.  The reproducibility limits for these results are 1 × 10⁻⁴ each for `rpf_states`, `rpf_max`, `pbpr`, `violations` and `cv`, and 1 × 10⁻³ GWd/t for the exposures `E_states` and `E_target`.  Values in **bold** are over the limit.

Table: **Table 12-2.**  Largest batch effect in version 2.0.0.

| Core | `rpf_states` | `rpf_max` | `pbpr` | `violations` | `cv` | `E_states` (GWd/t) | `E_target` (GWd/t) |
|---|---|---|---|---|---|---|---|
| 240 | 1.1e-5 | 8.5e-6 | 4.4e-6 | 4.4e-6 | 4.4e-6 | 2.2e-5 | 2.0e-5 |
| 560 | **1.9e-4** | **1.2e-4** | 5.9e-5 | 5.9e-5 | 5.9e-5 | 4.1e-4 | 2.5e-4 |
| 764 | **1.2e-3** | **1.6e-4** | 8.4e-5 | 8.4e-5 | 8.4e-5 | **1.3e-3** | 8.2e-4 |

The typical effect is much smaller: over the 67 random loading patterns of each batch, the median difference is at most 8.0 × 10⁻⁶ on `rpf_states` and 1.4 × 10⁻⁵ GWd/t on `E_states`, on the 764-assembly core.

**What does not change beyond the limits.**  On all three cores, these results stay within the limits:

- **k-eff**, rodded k-eff and stuck-rod k-eff change by at most 1.8 × 10⁻⁶.
- **Cycle length** and **shortfall** change by at most 3.6 × 10⁻³ EFPD.
- **SDM**, **R** and `rod_x` stay within the limits.
- **Cost** and **fresh-bundle count** are identical.

No ranking of loading patterns changed in any of the 30 batch evaluations of any core.  The order of the loading patterns inside a batch makes no difference: only which loading patterns share the batch matters.  An objective built from these results, for example from `shortfall`, `cost`, `pbpr` and `cv`, moves only as much as those results do.

**Why it happens.**  The largest changes come from loading patterns that converge slowly, whose rodded dominance ratio is near 1 (Section 12.1).  All loading patterns in a batch share one stopping test.  That test converges the rodded flux of these slow loading patterns only to about 1 × 10⁻⁴, so their power-shape results depend on what else is in the batch.  **Per-loading convergence**, in which each loading pattern's solve stops on its own test, would remove the effect.  It was tested and met its rule, but the project lead chose not to put it into version 2.0.0.  Therefore, version 2.0.0 keeps the batch effect, and this section documents it.  The developers repeat the measurement as a standing check.

**What to do.**

1. Compare loading patterns only with other loading patterns scored the same way.  For example, compare results from batches of the same kind with each other, or compare results scored one loading pattern at a time with each other.
2. If exact power-shape values matter, for example for the final candidates, rescore those loading patterns one at a time, with one loading pattern per call, and use those results.  Their power-shape values then do not depend on any other loading pattern.

## 12.3 How Close the Solve Is to an Exact Diffusion Answer

The model solves its diffusion equation with one node per assembly: each fuel assembly is one cell of the calculation, with one flux value.  A **coarse-mesh error** is the difference between that answer and the exact answer to the same equation.  Here, "the same equation" means the model's own one-group diffusion equation, with the same constants and the same boundary; the exact answer is what an infinitely fine mesh would give.  The error in k-eff is given in **pcm**: one pcm is one hundred-thousandth (0.00001) of k-eff, so 81 pcm is a k-eff difference of 0.00081.

The coarse-mesh error is not the model's error against a real reactor; that error comes mostly from the model's simplified inputs and form, which Section 5 describes.  The coarse-mesh error only tells how well the solve handles its own equation.

**On test cores.**  The developers measured the error on five small test cores whose exact answer is known.  Each is a square core, modeled as one quarter with mirror boundaries on the two inner faces, with the model's boundary albedo of 0.85 and an assembly width of 15.24 cm.  "Hot" and "cold" use the model's hot and cold diffusion constants.

| Test core | Layout | Exact k-eff | Model's k-eff (one node per assembly) | Error |
|---|---|---|---|---|
| Uniform, hot | 16 × 16 assemblies (8 × 8 in the quarter), every k-inf 1.10 | 1.07726 | 1.07732 | +6.3 pcm |
| Uniform, cold | same layout, cold constants | 1.08288 | 1.08293 | +4.9 pcm |
| Uniform, larger, hot | 32 × 32 assemblies (16 × 16 in the quarter), every k-inf 1.10 | 1.09290 | 1.09290 | +0.5 pcm |
| Uniform, larger, cold | same layout, cold constants | 1.09480 | 1.09481 | +0.4 pcm |
| Two-zone, hot | 16 × 16 assemblies: a central strip 8 assemblies wide with k-inf 1.15, and a strip 4 assemblies wide with k-inf 1.00 on each side | 1.10415 | 1.10497 | **+81.3 pcm** |

The k-eff values are rounded to five decimals; the errors are computed from the unrounded values.  The table shows three things:

- **The error is small on a uniform core,** under 7 pcm, and smaller on the larger core.  On a uniform core the flux changes slowly from one assembly to the next, so one value per assembly describes it well.
- **The error grows where k-inf changes sharply between neighboring assemblies.**  The two-zone core has one such step, from 1.15 to 1.00, and its error is about 81 pcm.
- **In every case the model's k-eff is slightly higher than the exact value.**

The developers also split each assembly of the two-zone core into 2 × 2, 4 × 4 and 8 × 8 nodes.  Each time the node size halves, the error falls to about a quarter, and extrapolating from the two finest meshes gives the exact value to within 0.002 pcm.  This shows that the solve is correctly built: the error at one node per assembly is the expected error of the mesh, not a fault in the code.

**On the model's cores.**  The developers also measured the error on the three released cores.  For each core they took its reference loading pattern at the beginning of the cycle, with all control rods out and hot conditions.  There is no exact answer for these cores, so they solved each one again with every assembly split into smaller nodes and extrapolated to an infinitely fine mesh.  This extrapolated value is called the **Richardson value**.  They then compared the normal one-node-per-assembly answer with it.

| Core | k-eff error | Largest error in one assembly's power | Largest error relative to that assembly's own power |
|---|---|---|---|
| 240 assemblies | +84 pcm | 0.036 | 4.7% |
| 560 assemblies | +60 pcm | 0.036 | 5.9% |
| 764 assemblies | +57 pcm | 0.038 | 4.5% |

Assembly powers are relative: 1.0 is the core-average assembly power, so an error of 0.036 is 3.6% of an average assembly's power.  In short, at one node per assembly, on these loading patterns, k-eff is +57 to +84 pcm too high, and the assembly-power error is up to 0.036 to 0.038 of the core-average assembly power, or 4.5 to 5.9% of the assembly's own power.  These values are good to about two significant figures.  The extrapolation has some error of its own, because the core's stepped outline does not change as the nodes get smaller in exactly the way the extrapolation assumes.  The hot blade worth does not enter these all-rods-out solves, so the values hold for version 2.0.0.

**What it means.**

- **A real loading pattern has many k-inf steps.**  Fresh assemblies sit next to burned ones, so k-inf changes from one assembly to the next across the whole core.  That is why the error on the real cores (57 to 84 pcm) is much larger than on the uniform test cores (under 7 pcm).
- **The real-core figures are for one loading pattern per core,** the reference loading pattern, at the beginning of the cycle with all rods out.  Other loading patterns, other depletion states and rodded states may give somewhat different errors.
- **The error is built into the model.**  It is not random: the same loading pattern always gets the same answer.  Every result the model gives uses the same one-node-per-assembly solve, so a comparison between loading patterns or optimizers scored on this model is a comparison on the model's own numbers, and the error does not blur it.  The error matters when the model's numbers are compared with those of a finer-mesh or nodal code.

**How this relates to the estimate in Appendix G.**  Appendix G, "Research rationale", quotes a larger figure: about 200 to 400 pcm in k-eff and up to about 8% in node power for one node per assembly.  That figure is not a published result; it is the developers' own estimate, with weak evidence, on a small square test core with the model's one-group hot constants.  It holds only for strongly mixed loading patterns: a checkerboard of two k-inf values, and random loading patterns with some rodded assemblies.  On a uniform loading the same estimate gave about 6 pcm.  Therefore, the figures agree with each other: the error is small on a uniform core, and it grows as the loading pattern gets more mixed.  The model's own measured errors, under 7 pcm on uniform test cores, about 81 pcm on the two-zone core and 57 to 84 pcm on the reference loading patterns, fall within that span.

Sources: the developers' verification of the diffusion solve on the uniform test cores, on the two-zone core with mesh refinement and on the three released cores, and their exact k-eff values for the uniform test cores.  These are the developers' own calculations on the model's equation; no published source gives these numbers.  The estimate of 200 to 400 pcm is also the developers' own (Appendix G.2), and the developers' researcher reviewed it.  Appendix G.5 lists the team records behind these figures.

## 12.4 Other Limits Stated Elsewhere

- The model has no void feedback, so power peaking grows with core size (Section 6.2 and Appendix B).
- The fresh-fuel clustering trend is not robust (Section 10.3).
- The first-order choice of the stuck cell can overstate the SDM (Section 10.4).
- The reference loading pattern is not feasible in any of the three cores (Section 11).
- An extrapolated cycle length overestimates the cycle length, more the further it reaches past the window, and on the 560- and 764-assembly cores it ranks loading patterns packed with fresh gadolinia fuel only coarsely; a far-reaching extrapolated cycle length says that a loading pattern is very reactive, not how long its cycle is (Section 4.7).
- Under the choice `"all"`, loading patterns made from random keys hold nearly all fresh fuel, and every one of their cycle lengths is extrapolated past the 11-step window; whatever generates the loading patterns must control the number of fresh bundles (Appendix J.1).
- A choice of A and B only keeps the 7-step window but offers twice the fresh candidates of the default problem, so loading patterns made from random keys hold more fresh fuel, and most of their cycle lengths are extrapolated past the window, most of all on the 560- and 764-assembly cores; the same advice applies (user guide, section 2.2).
- Nodal exposures in a cycle reach 52 to 68 GWd/t, past the 0 to 40 GWd/t over which the accuracy of the curves is stated, so the late part of each cycle rests on the curves beyond that range; k-inf stays positive there (Appendix J.5).

# 13. Reproducing the Results

From the repository root:

```
python -m pip install -r requirements.txt
python -m pytest toybwr/tests
python -m toybwr --reference
python -m toybwr --random 5
python -m toybwr --random 5 --data toybwr/data/bwr_toy_data_764.json
python docs/bwr-toy/manual/make_figures.py
python docs/bwr-toy/manual/make_variants.py characterize
python docs/bwr-toy/manual/build_pdf.py
```

The first four commands install the packages, run the model's own tests and evaluate the reference loading pattern and five random loading patterns of the base core; the fifth does the same for the 764-assembly core.  The `make_figures.py` script draws the figures of the base core, and the `make_variants.py` script computes the results quoted for each core in Appendices B to D, including one optimization run per core, for which it also needs the repository's optimization code.  The characterization of the three cores takes approximately 20 minutes on one core.  The data files are released files and are not regenerated: they change only with a new model version (Section 8.6).  The last command rebuilds this document as a PDF; it needs pandoc, and Node.js with Playwright (Chromium) and KaTeX.  The proof-of-concept record of the earlier 156-assembly version, with the calculations behind every check, both check rounds and the shortcuts register, is in `.quickdev/bwr-toy/bundle/` (Reference 12), and its `README.md` gives the commands that rerun it.

# 14. Future Work

Future work will build on the current model in five directions.  First, a power (void) feedback on the nodal k-inf would limit the flux tilt in the larger cores (Appendix B) and would allow a move toward a realistic operating point.  Second, a rod pattern designed by search toward the Haling target (sequence exchanges and rod depths, Reference 11), in place of the one-pass rule of Section 4.5, would follow the target more closely, including where the power falls below it.  Third, the developers plan to rerun the independent check on the current data and on the larger cores.  Fourth, a pin-power reconstruction or a two-group solution would allow local peaking to be represented directly rather than through a correlation.  Fifth, per-loading convergence, which was tested but not adopted in 2.0.0, would remove the batch effect of Section 12.2.

# References

References 1 to 12 below are cited in the body of this document by number.  The table of Section 5 and Appendices E to G cite the developers' literature reviews by R-number (R1, R2, ...); that list is at the end of Appendix G.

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
| $\beta$ | upper bound on the dominance ratio used by the Chebyshev acceleration | — |
| $\beta_{out}$ | normalized leakage coefficient of one outer face | — |
| $c$, $s$, $cv$ | critical criterion, nice-to-have, constraint violation | EFPD, M\$ or ratio, — |
| $D$, $\Sigma_a$ | one-group diffusion coefficient and absorption cross section | cm, 1/cm |
| $E$, $E_{bo}$ | assembly exposure, poison burnout exposure | GWd/t |
| $h$ | node width | cm |
| $k$ | eigenvalue (k-eff) | — |
| $k_0$, $k_{peak}$ | hot k-inf at zero exposure and at poison burnout | — |
| $k_{crit}$, $k_{target}$ | critical-search eigenvalue and cycle-end eigenvalue | — |
| $L$ | cycle length (core-average exposure) | GWd/t |
| $L^2$ | diffusion area, $D/\Sigma_a$ | cm² |
| $p_i$ | relative power of node $i$ (mean 1) | — |
| $R$ | reactivity rise over the cycle (Equation 13) | Δk |
| $P_{assy}$, $P_{lim}$ | core-average bundle power, bundle power limit (Equation 12) | MWt |
| $f_g$, $\kappa_g$ | rod insertion fraction of rod group $g$; ratio of its ARO power to its Haling target power | — |
| $p^H$ | Haling target power shape (Equation 6) | — |
| $w$ | width of the rod band below the ceiling (Equation 7) | — |
| $W$ | hot blade worth, 0.22 | Δk-inf |
| $x$ | rod-search parameter (Equation 7) | — |

# Appendix B. Larger Cores: Approach and Comparison

The purpose of Appendices B to D is to describe two variants of the toy model for BWR cores of 560 and 764 assemblies, to compare them with the base core of 240 assemblies, and to state how far each one can be used.  The developers built the variants to test whether a larger core, with the same physics and data, gives a usable test problem of a realistic size.

## B.1 How the Variants Are Built

Each variant keeps every physics model and every fuel, diffusion, cycle, limit and control-rod parameter of the base core (Sections 4 to 7), including the hot blade worth of 0.22, and changes only three things:

1. **The core outline.**  Each variant gives its outline as a list of row lengths, `quarter_row_lengths`, in the `geometry` section of its data file.  The developers built every outline, including the base outline, by adding nodes in order of distance from the core center, while keeping the outline a staircase that is symmetric about the diagonal.
2. **The candidate inventory.**  Each batch holds the same share of the positions as in the base core: fresh fuel for 50 percent of the positions (types A and B in equal numbers), and once-burned and twice-burned batches of 40 percent of the positions each.  The exposures of the burned assemblies are drawn uniformly over the base ranges (15 to 19 and 31 to 37 GWd/t) with a fixed seed for each size.
3. **The reference loading pattern.**  The rules of Section 4.1 apply unchanged: 40 percent fresh fuel in a checkerboard with once-burned fuel in the interior, and twice-burned fuel on the periphery.  In the larger cores, the outer-boundary positions are fewer than the twice-burned assemblies that a 40 percent reload leaves room for (19 of 28 in the 560-assembly core and 21 of 39 in the 764-assembly core).  Therefore, the twice-burned assemblies also fill the outermost positions of the next ring inward.  Where the checkerboard does not give exactly 40 percent fresh fuel, the outermost interior positions change from fresh to once-burned, or the reverse, until it does.

The data files of the three cores are `toybwr/data/bwr_toy_data.json`, `bwr_toy_data_560.json` and `bwr_toy_data_764.json`.  The developers first wrote them with the script `docs/bwr-toy/manual/make_variants.py`, which also computes every result quoted in these appendices (Section 13).  The model reads a variant through its data file:

```python
import toybwr
m = toybwr.ToyBWR(toybwr.core_data_path(764))
results = m.evaluate_patterns(m.decode(keys))     # keys: (P, 247)
reference = m.evaluate_patterns(m.reference_pattern[None])
```

The command line takes the same file through `--data`.  The two instances of Section 4.10 apply to any core through the result keys (Section 9); the ready-made problem objects of the repository's optimization code use the base core only.

![](figures/fig-variants.png){width=90%}

**Figure 4.**  Quarter-core outlines of the base core and the two variants, drawn to the same scale (rows and columns from the symmetry planes).  Thick lines outline the control cells, and the shading follows Figure 1: the center cell, the cells on a symmetry plane and the interior cells have a blade, and the hatched grey nodes of the edge cells without a blade are never rodded.  The quarter cores hold 22, 44 and 62 cells, of which 17, 39 and 52 have a blade.

## B.2 How the Cores Were Characterized

For each core size, the developers computed five sets of results: the geometry; the k-eff, RPF and dominance ratio of a uniform core with a hot k-inf of 1.10 (i.e., the flux shape that leakage alone gives); the results of the reference loading pattern; the cycle length and constraint violations of 300 random loading patterns; and the best pattern from one optimization run of 19,100 evaluations.  The optimization run only shows whether patterns that meet the target and every limit can be found with a modest search; it does not bound what a longer or better search could find.

## B.3 Comparison

Table B-1 compares the three core sizes.

Every row gives the value of version 2.0.0, except the cycle length of the reference patterns, which gives the value of version 2.2.0 (Appendix H.9).  The geometry and uniform-core rows do not depend on the blade worth or the control cells, and the cost per pattern depends on the machine.  The cost row gives only the order of magnitude on the developers' machine: it was measured on a shared machine, where two runs of the same code differed by up to about a third.  The developers' controlled timing of the model is the calculation CALC-004 (Appendix G.5).  The SDM share is rounded to whole percent: on the 240-assembly core, 1 of the 300 random patterns violates the SDM limit, and it also violates the bundle power limit.  The search rows of one search are for seed 1; the last row gives the spread over five seeds, because one search depends strongly on its seed.

Table: **Table B-1.**  Comparison of the base core and the two variants.

| Property | 240 (base) | 560 | 764 |
|------------|----|----|----|
| Positions in the quarter core | 60 | 140 | 191 |
| Control cells in the quarter core (with a blade) | 22 (17) | 44 (39) | 62 (52) |
| Candidate assemblies (fresh) | 78 (30) | 182 (70) | 247 (95) |
| Equivalent core diameter | 2.66 m | 4.07 m | 4.75 m |
| Uniform core: hot k-eff at k-inf 1.10 | 1.0753 | 1.0882 | 1.0909 |
| Uniform core: RPF | 1.75 | 1.87 | 1.94 |
| Hot dominance ratio (uniform core) | 0.927 | 0.963 | 0.972 |
| Cost per pattern (batch of 300, one core; order of magnitude) | about 2 to 3 ms | about 15 ms | about 35 to 40 ms |
| Reference pattern: cycle length | 717 EFPD (extrapolated) | 1082 EFPD (extrapolated) | 1146 EFPD (extrapolated) |
| Reference pattern: PBPR; RPF; SDM (Δk) | 1.296; 2.54; +0.0141 | 1.337; 2.62; +0.0212 | 1.557; 3.05; +0.0234 |
| Random patterns: median cycle length | 527 EFPD | 642 EFPD | 713 EFPD |
| Random patterns: median RPF | 2.47 | 4.44 | 5.62 |
| Random patterns violating a limit | 92% | 100% | 100% |
| Random patterns violating the SDM limit | 0% (1 of 300) | 0% | 0% |
| Best pattern of one search: cycle length; fresh assemblies | 620 EFPD; 26 | 543 EFPD; 52 | 622 EFPD; 77 |
| Best pattern of one search: PBPR; RPF; $cv$ | 0.995; 1.95; 0 | 1.000; 1.96; 0 | 1.046; 2.05; 0.046 |
| Best pattern of five searches (seeds 1 to 5): shortfall, smallest / median / largest | 0 / 0 / 18.9 EFPD | 0 / 45.8 / 77.0 EFPD | 0 / 8.4 / 47.6 EFPD |

The results show two opposing trends.  First, leakage falls as the core grows, so the same fuel gives a longer cycle: the median cycle length of random patterns rises from 527 EFPD in the base core to 642 EFPD in the 560-assembly core and 713 EFPD in the 764-assembly core.  The reference patterns of both larger cores are still critical at the end of the 7-step window, so their cycle lengths are extrapolated about four and five steps past it, and they carry the accuracy limits of Section 4.7.  Second, the power peaking grows with core size.  The uniform-core RPF rises from 1.75 to 1.94, because the flux shape of a larger core with the same reflector albedo approaches the shape of a bare core, and the median RPF of random patterns rises from 2.47 to 5.62.  This is because the dominance ratio rises toward 1 as the core grows (i.e., the core becomes loosely coupled), so a local excess of reactivity produces a large tilt in the flux.  In a real BWR, the strong negative void feedback lowers the reactivity of a node as its power rises and limits that tilt; the toy model does not represent void feedback (Section 6.2).

The Haling rod rule (Section 4.5) limits that tilt where the loading allows it.  The reference patterns, which are balanced checkerboards, stay much closer to their Haling targets than random patterns do: their PBPR is 1.296, 1.337 and 1.557 in the three cores.  With the earlier hot worth, the peak in each core was set late in the cycle, after the target exposure, when the rods are nearly out.  Version 2.0.0 raises the PBPR of the reference patterns by 0.02 to 0.04 (Appendix H).  The reference patterns of all three cores meet the SDM limit, with margins of +0.0141, +0.0212 and +0.0234 Δk, and fail only the bundle power limit.  One search of 19,100 evaluations found a feasible pattern that meets the target in the base core.  In the 560-assembly core, the best pattern of every one of five searches with different random seeds is feasible, but its shortfall ranges from 0 to 77 EFPD (median 45.8 EFPD), so one search says little about how close to the target the core can be loaded.  In the 764-assembly core, no search found a feasible pattern: the best patterns of the five searches miss the bundle power limit by 0.6 to 31 percent ($cv$ = 0.006 to 0.308), and the search with seed 1 found a pattern that meets the target but misses that limit by about 5 percent ($cv$ = 0.046).  With the earlier hot worth of 0.16 and the earlier control cells, the same search came within 2 percent of that limit in the 764-assembly core ($cv$ = 0.023).  With the earlier rule that rodded the highest-power cells first, without octant symmetry, the best patterns of the same search missed the limits by much more in the larger cores (a constraint violation of 0.024 and 0.394).

Therefore, all three cores are usable as constrained problems with the Haling rod rule.  The base core is the easiest; in the 560-assembly core every search finds feasible patterns, and whether it meets the target depends on the search; and the 764-assembly core, where no search of five found a feasible pattern, is the hardest.  The larger cores are also usable as test cases for the diffusion solve on larger, more loosely coupled cores.  However, the missing void feedback still matters most in the 764-assembly core.

# Appendix C. 560-Assembly Variant

The 560-assembly variant has 140 positions in the quarter core, with row lengths of 13, 13, 13, 13, 13, 12, 12, 11, 10, 10, 8, 7 and 5, and 44 control cells, 39 of them with a blade.  Its data file is `toybwr/data/bwr_toy_data_560.json`, and Table C-1 gives its inventory.

Table: **Table C-1.**  Candidate inventory of the 560-assembly variant (quarter core).

| Batch | Count | Fuel types | BOC exposure (GWd/t) | In the reference pattern |
|---|---|---|---|---|
| Fresh | 70 | 35 A, 35 B | 0 | 56 (28 A, 28 B) |
| Once-burned | 56 | 28 A, 28 B | 15.02 to 18.99 | 56 |
| Twice-burned | 56 | 28 A, 28 B | 31.01 to 36.95 | 28 (19 on the outer boundary, 9 in the next ring) |

A uniform core has a hot k-eff of 1.0882 at a k-inf of 1.10 and an RPF of 1.87, and the hot dominance ratio is 0.963.  The octant rule gives 22 rod groups, and 11 nodes of the quarter core are never rodded.  The reference pattern costs 67.20 M\$ and is still critical at the end of the 7-step window, with an extrapolated cycle length of 1082 EFPD (Section 4.7); its PBPR is 1.337, its RPF 2.62 and its SDM +0.0212 Δk.  Random patterns reach a median of 642 EFPD, and every one violates the bundle power limit, with a median RPF of 4.44.  The best pattern of one optimization run (seed 1) loads 52 fresh assemblies (62.00 M\$) and reaches 543 EFPD, 77 EFPD short of the target, with a PBPR of 1.000 (an RPF of 1.96) and an SDM of 0.0674 Δk, meeting every limit.  Over five runs with different random seeds, the best pattern of every run meets every limit, and its shortfall is 0, 25.7, 45.8, 53.7 and 77.0 EFPD; seed 1 is the worst of the five, and one run meets the target.  The critical search reaches its tolerance in every rodded state of the random sample.  One evaluation costs about 15 ms per pattern, so a search of 20,000 evaluations takes approximately 5 minutes on one core.  Therefore, the 560-assembly variant is usable as a constrained problem.

# Appendix D. 764-Assembly Variant

The 764-assembly variant has 191 positions in the quarter core, with row lengths of 16, 16, 15, 15, 15, 15, 14, 14, 13, 12, 11, 10, 9, 8, 6 and 2, and 62 control cells, 52 of them with a blade.  Its data file is `toybwr/data/bwr_toy_data_764.json`, and Table D-1 gives its inventory.

Table: **Table D-1.**  Candidate inventory of the 764-assembly variant (quarter core).

| Batch | Count | Fuel types | BOC exposure (GWd/t) | In the reference pattern |
|---|---|---|---|---|
| Fresh | 95 | 48 A, 47 B | 0 | 76 (38 A, 38 B) |
| Once-burned | 76 | 38 A, 38 B | 15.01 to 18.99 | 76 |
| Twice-burned | 76 | 38 A, 38 B | 31.02 to 36.67 | 39 (21 on the outer boundary, 18 in the next ring) |

A uniform core has a hot k-eff of 1.0909 at a k-inf of 1.10 and an RPF of 1.94, and the hot dominance ratio is 0.972, the highest of the three sizes.  Because the uniform-core dominance ratio plus the usual margin exceeds the cap of 0.995 on the Chebyshev bound (Section 4.4), the accelerated solver runs at the cap; the developers confirmed on the earlier data that it still agrees with the plain power method within 10⁻⁸ in k-eff on 20 random patterns.  The core has 29 rod groups, and 14 nodes of the quarter core are never rodded.  The reference pattern costs 91.20 M\$ and is still critical at the end of the 7-step window, with an extrapolated cycle length of 1146 EFPD (Section 4.7); its PBPR is 1.557, its RPF 3.05 and its SDM +0.0234 Δk.  Random patterns reach a median of 713 EFPD, and every one violates the bundle power limit, with a median RPF of 5.62.  The best pattern of one optimization run (seed 1) loads 77 fresh assemblies (93.10 M\$) and reaches 622 EFPD, meeting the target, with a PBPR of 1.046 (an RPF of 2.05) and an SDM of 0.0600 Δk ($cv$ = 0.046).  Over five runs with different random seeds, no best pattern meets every limit ($cv$ = 0.006 to 0.308), and the shortfall of the best pattern is 0 to 47.6 EFPD (median 8.4 EFPD).  Every rod search of the random sample reaches its tolerance.  One evaluation costs about 35 to 40 ms per pattern, so a search of 20,000 evaluations takes about 12 to 13 minutes on one core.  Therefore, the 764-assembly variant is the hardest of the three, and it is the variant in which the missing void feedback matters most: the best pattern of one search misses the bundle power limit by about 5 percent, against 2 percent with the earlier hot worth of 0.16 and the earlier control cells.

# Appendix E. Diffusion Parameters

## E.1 What this appendix covers

The model uses one energy group, and each assembly is described by a diffusion coefficient D and an absorption cross section Σa, one pair for hot conditions and one for cold.  The core edge uses an albedo.  The purpose of this appendix is to compare these one-group values with published two-group BWR values and to explain why they are reasonable for this model.

**Terms.**
- **Diffusion coefficient (D):** sets how easily neutrons spread through the core, in cm.
- **Absorption cross section (Σa):** the chance per cm of travel that a neutron is absorbed, in /cm.
- **Diffusion area (L²):** D divided by Σa, in cm².  It measures how far a neutron spreads before it is absorbed; a larger value means more leakage.  This manual uses "diffusion area" for D/Σa.
- **Migration area (M²):** the two-group counterpart of the diffusion area.  It also counts the distance a neutron travels while it slows down.
- **Albedo (α):** the fraction of the neutrons leaving the core at its edge that are sent back in.  α = 1 is a perfect mirror; α = 0 sends nothing back.
- **Two-group values:** constants given separately for fast neutrons (group 1) and slowed-down, thermal neutrons (group 2).  Production core codes use two or more groups.

## E.2 The model's one-group values

| Quantity | Hot | Cold |
|---|---|---|
| D | 1.3 cm | 1.1 cm |
| Σa | 0.013 /cm | 0.0156 /cm |
| Diffusion area L² = D / Σa | 100 cm² | 70.5 cm² |
| Albedo α | 0.85 | 0.85 |
| Boundary coefficient γ = (1 − α) / (2 (1 + α)) | 0.040541 | 0.040541 |

At the core edge the model sets the outward neutron current to γ times the flux at the edge (−D dφ/dn = γ φ).  The formula for γ follows from diffusion theory, with the albedo taken as the ratio of the neutron current coming back in to the current going out (R33, R34).  For α = 0.85, γ = 0.040541.

## E.3 Published two-group values

No published source gives one-group, assembly-averaged D and Σa values for a BWR, hot or cold.  The nearest published data are two-group values:

| Source | Fuel | D1 (fast), cm | D2 (thermal), cm | Other values |
|---|---|---|---|---|
| R15, BWR quarter-core test problem, Tables 2.1 and 3.4 | Assembly A | 1.388 to 1.409 | 0.381 to 0.384 | Two-group "albedo" matrix: a11 = 0.876, a22 = 0.398 (Table 3.1). The source does not make clear how this albedo is defined. |
| R15, same problem, Table 2.1 | Assembly B | 1.442 to 1.447 | 0.375 to 0.392 | — |
| R25, the IAEA 2D LWR benchmark | Fuel | 1.5 | 0.4 | Σa1 = 0.010 /cm; Σa2 = 0.080 to 0.130 /cm; fast-to-thermal transfer 0.02 /cm |
| R25, same problem | Water reflector | 2.0 | 0.3 | — |

In each R15 range, the two ends are two ways of averaging the same assembly.  R15 prints no units; cm is the usual unit.  R25 represents a pressurized water reactor with liquid water, not a BWR.

## E.4 Why the one-group values are reasonable

- **D.**  The hot value of 1.3 cm lies between the published thermal D2 (about 0.4 cm) and fast D1 (about 1.4 to 1.5 cm), close to D1.  On the developers' reading, this is expected when most leakage is by fast neutrons.  The cold value of 1.1 cm is in the same range (R15, R25; Section E.3).
- **Diffusion area, hot.**  The migration area of the R25 fuel is M² = D1 / (Σa1 + transfer) + D2 / Σa2 = 1.5 / 0.03 + 0.4 / 0.08 = 55 cm², from the R25 values of Section E.3.  That is a core with liquid water, and a hot BWR at about 45% void has less water to slow neutrons, so a larger value is expected.  Therefore, the model's 100 cm² is plausible.
- **Diffusion area, cold.**  A cold core has liquid water throughout, so its value should be near the 55 cm² comparison.  The model's 70.5 cm² is shorter than its hot value, which is the right direction, but it is somewhat larger than 55 cm².
- **Albedo.**  No published one-group albedo for a BWR core edge was found.  Modern core codes do not use one: they model the reflector explicitly.  For example, the Peach Bottom 2 benchmark core has 124 explicit radial reflector nodes, and its reflector cross-sections are generated by lattice transport calculations that include the nearby fuel (R16).  Early BWR core simulators, such as FLARE (R29), fitted their adjustable parameters to plant measurements instead (R28).  Therefore, 0.85 is an assumption.

**Strength of the evidence.**  Weak for the one-group values and the albedo: the comparison is indirect, from two-group data.  Moderate for the two-group magnitudes, which two independent sources (R15, R25) give.

## E.5 Why these values are good enough here

These one-group values are estimates.  The developers' intention is to study the optimization algorithms on a toy problem; therefore, the values do not have to be perfect.  They need to be of the right size and to behave in the right direction, and the comparisons above show that they do.

# Appendix F. CPR-Equivalent Bundle Power

## F.1 What this appendix covers

The model limits the peak bundle power to 9.0 MWt.  However, real BWRs have no bundle power limit; their licensed thermal limits are MCPR, LHGR and MAPLHGR (R30).  The purpose of this appendix is to work out, from published typical values, what peak bundle power a typical critical-power limit would allow.  The model keeps 9.0 MWt, as the project lead decided.

## F.2 Terms

- **Critical power:** the bundle power at which boiling transition starts on the fuel rods, for the bundle's flow, pressure, inlet subcooling and power shapes.  **Boiling transition** is the point where the water film on a rod breaks down and heat transfer drops.
- **CPR (critical power ratio):** critical power divided by the bundle's actual power.  A CPR above 1 means the bundle is below its critical power.
- **MCPR (minimum critical power ratio):** the smallest CPR of any bundle in the core.
- **SLMCPR (safety limit MCPR):** the lowest MCPR that the safety analysis allows.
- **OLMCPR (operating limit MCPR):** the lowest MCPR the plant may operate at.  It sits above the SLMCPR.
- **MFLCPR (maximum fraction of limiting CPR):** OLMCPR divided by the CPR, at the most limiting bundle.  MFLCPR = 1 means that bundle is at its operating limit.
- **Peaking allowance:** a bundle power limit divided by the core-average bundle power.

## F.3 Sources

| Ref. | Source | Type of source | What it gives |
|---|---|---|---|
| R30 | U.S. NRC, *General Electric Systems Technology Manual*, Chapter 1.8 "Thermal Limits" | NRC training manual | Licensed thermal limits; OLMCPR typically 1.2 to 1.5, about 1.44 for GE-14-class fuel; SLMCPR about 1.07; average bundle power 3.49 to 4.78 MWt by BWR product line (4.31 MWt for a BWR/4); a sample core edit at 99.6% power with a highest MFLCPR of 0.874 (top ten 0.833 to 0.874) |
| R47 | Global Nuclear Fuel, *Mixed Core Analysis Report* for Hope Creek Reload 12 Cycle 13 | Docketed vendor licensing document (non-proprietary version) | SLMCPR 1.06 (two-loop) and 1.08 (single-loop); design margin target MFLCPR 0.93. No OLMCPR. |
| R48 | GE Nuclear Energy, *Hypothetical ESBWR Core Design* | Docketed vendor licensing document | A 10% MCPR design margin (Table 2-2), which corresponds to an MFLCPR of about 0.91 |
| R49 | AREVA NP, *Applicability of AREVA NP BWR Methods to Monticello*, Table 2-1 | Docketed vendor licensing document (non-proprietary version) | Average and approximate peak bundle powers for 18 BWRs: 17 plants of AREVA's operating-experience database plus Monticello, listed for comparison. 444 to 840 assemblies; average 3.9 to 5.6 MWt; peak 6.9 to 8.6 MWt (median 7.65 MWt); peak over average 1.48 to 1.78 (median 1.64). |

A **docketed vendor licensing document** is a report that a fuel or reactor vendor files with the NRC for a licensing action, and its non-proprietary version is public.  It is a primary source for design data, but it is not peer reviewed, and filing it does not mean the NRC endorses each value.  R47 and R48 come from the same vendor family.

Monticello is kept in the statistics because it is a U.S. BWR, reported in the same table on the same basis.  Without it, the results change only as noted in F.5.

## F.4 Method and assumptions

If the bundle that limits CPR is the peak-power bundle, and its critical power stays fixed as its power rises, then its MFLCPR rises in proportion to its power.  It reaches its operating limit (MFLCPR = 1) at

  P_lim = P_peak / MFLCPR

where P_peak is the bundle's actual peak power.  Equivalently, P_lim = P_critical / OLMCPR.  The peaking allowance is P_lim divided by the average bundle power.

The calculation pairs the peak bundle powers of R49 with MFLCPR values of 0.874 (R30's sample edit), 0.90 and 0.93 (R47's design target).  0.90 is the midpoint of 0.874 and 0.93 (0.902), rounded.  R48's 10% MCPR design margin corresponds to an MFLCPR of about 1 / 1.1 = 0.91, which is consistent with it.

Assumptions and their effect:
- **The peak-power bundle is the CPR-limiting one.**  In a real core the limiting bundle also depends on the axial power shape, local peaking inside the bundle and flow, so it is often near the peak-power bundle rather than at it.
- **Critical power stays fixed as bundle power rises.**  In a real hot bundle, more power means more two-phase pressure drop and less flow, so critical power falls a little.  Therefore, P_lim is slightly high.
- **Typical values from different plants can be paired.**  The peak powers in R49 are approximate design values, and the MFLCPR values come from other plants.
- No published critical power for a GE14 or GNF2 bundle at rated conditions was found, so the P_critical / OLMCPR form could not be checked on its own.

## F.5 Result

| MFLCPR assumed | P_lim range (MWt) | P_lim at the median peak of 7.65 MWt | Peaking allowance at the median |
|---|---|---|---|
| 0.874 (R30 sample edit) | 7.9 to 9.8 | 8.75 | 1.88 |
| 0.90 (midpoint) | 7.7 to 9.6 | 8.50 | 1.83 |
| 0.93 (R47 design target) | 7.4 to 9.2 | 8.23 | 1.77 |

Sources: R30, R47, R48 and R49, as Sections F.3 and F.4 use them.  A calculation notebook of the developers reproduces the table (Appendix G.5).

- A typical CPR-equivalent peak bundle power is **about 8.5 MWt** (at MFLCPR 0.90).  Over all three MFLCPR values the range is **7.42 to 9.84 MWt**.  At MFLCPR 0.90 alone it is 7.67 to 9.56 MWt.
- The median peaking allowance is **1.83** (at MFLCPR 0.90).  Over all three MFLCPR values the range is **1.59 to 2.04**.  At MFLCPR 0.90 alone it is 1.65 to 1.98.
- Without Monticello, the median at MFLCPR 0.90 is 8.56 MWt instead of 8.50 MWt.  The ranges do not change.

**Strength of the evidence.**  Moderate for OLMCPR (R30 alone; R47 agrees through its SLMCPR only).  Moderate for MFLCPR at full power (one sample edit and one design target).  Moderate for peak and average bundle powers (one table, R49).  Weak for the back-calculated 8.5 MWt, which pairs typical values from different plants.

## F.6 What the model uses

The model keeps its limit of **9.0 MWt**, as the project lead decided, and it treats 9.0 MWt as a surrogate for the licensed thermal limits, not as a real limit.

With an average of 4.6 MWt per assembly, 9.0 MWt allows a peak bundle of 9.0 / 4.6 = 1.96 times the average.  This holds on all three core sizes.  1.96 is near the top of the back-calculated range of 1.59 to 2.04 (over the three MFLCPR values).  At the model's 4.6 MWt average, the median allowance of 1.83 would give about 8.4 MWt.  Therefore, the model's limit is somewhat looser than a typical CPR limit, but within the published range.

# Appendix G. Research Rationale

The purpose of this appendix is to record why the developers chose the hot blade worth and the solve method of version 2.0.0, and to point to the bundle power note of Appendix F.  The R-numbered references cited in Section 5 and in Appendices E to G are listed at the end, in G.4.  The project lead's decisions that this manual cites are recorded in the project's decision log, a team record.

## G.1 Hot blade worth

**Value.**  The hot blade worth is **0.22 Δk on k-inf per fully inserted blade, at about 45% void, hot operating conditions** (`control.rod_worth_hot_dk_inf`).  The published range is about 0.19 to 0.28.  The cold worth, used only for the shutdown margin, stays at 0.16.

**Terms.**
- **Blade worth:** how much a fully inserted control blade lowers the k-inf of the assemblies next to it, as a Δk on k-inf.
- **Lattice calculation:** a calculation of one fuel assembly with mirror (reflective) boundaries, which stands for an infinite array of identical assemblies.
- **Void fraction:** the share of the coolant volume that is steam.
- **Control cell:** the four assemblies around one cross-shaped control blade.

**Sources.**  Two independent sources give hot blade worths for 2D BWR lattices, as uncontrolled minus controlled k-inf:
- R8: two 9x9 lattices with gadolinia at beginning of life, computed with CASMO-3G and with VIM Monte Carlo, at 0, 40 and 70% void.
- R9: four lattices computed with Serpent 2, at 0, 40 and 80% void.

R10 gives a worth for an older 8x8 bundle, but it is a reactivity (Δk/k) from a 1977 diffusion model of an absorber slab, not a Δk from a lattice code.  Therefore, it is not used.

**How the worths were brought to 45% void.**  For each lattice, the worth at 45% void is a straight-line interpolation between the 40% value and the next published void (70% or 80%):

  w45 = w40 + (w_high − w40) × 5 / (high − 40)

For R8, a curve through 0, 40 and 70% instead of a straight line changes the result by at most 0.0004, so the shape of the curve does not matter at this precision.

| Lattice | Source | Worth at 40% void | Worth at 70% or 80% void | Worth at 45% void |
|---|---|---|---|---|
| GE11 9x9 (mean of CASMO 0.2195 and VIM 0.2223 at 45%) | R8 | 0.2153 / 0.2183 | 0.2408 / 0.2426 (70%) | 0.221 |
| SPC 9x9 (CASMO = VIM) | R8 | 0.2221 | 0.2505 (70%) | 0.227 |
| Peach Bottom Type 6 (8x8) | R9 | 0.266058 | 0.321319 (80%) | 0.273 |
| GE-9 | R9 | 0.272450 | 0.306183 (80%) | 0.277 |
| GE-14 (10x10) | R9 | 0.186399 | 0.198988 (80%) | 0.188 |
| GE-14 with vanished rods (10x10) | R9 | 0.214752 | 0.228592 (80%) | 0.216 |

The R8 worths are as R8 prints them.  The R9 worths are differences of R9's six-figure eigenvalues (uncontrolled minus controlled k-inf).  For GE-14 with vanished rods the worth at 45% void is 0.21648, which rounds to 0.216.  R9 gives its eigenvalues with an uncertainty of about 1 pcm; on the developers' estimate, that makes the third decimal of this one value (0.216 rather than 0.217) not firm.  No value at two figures, and not the median, depends on it.

Sources: R8 and R9, as the table gives them.  A calculation notebook of the developers reproduces the median of 0.2239, and an independent rerun checked it (G.5).

**Why 0.22.**
- The six worths at 45% void range from 0.188 to 0.277 (table above).  Their median is 0.2239 and their mean is 0.234.  0.22 is the median, rounded to two figures.
- Modern 9x9 and 10x10 designs (GE11, SPC 9x9, GE-14) give 0.19 to 0.23.  Older 8x8-era designs (Peach Bottom Type 6, GE-9) give 0.27 to 0.28.  Therefore, a single value cannot match both eras.
- The model's data files describe two made-up fuel types and name no lattice array (8x8, 9x9 or 10x10), so the data do not narrow the range.  0.22 is central to the whole set and sits at the center of the modern group.
- 0.22 is about 1.4 times the cold worth of 0.16.  Both R8 and R9 show that blade worth rises with void; R8 also shows that it is lowest cold.

**How the lattice worth maps to the model.**  The published lattice calculations place the blade along two faces of the assembly, at the corner of a control cell, with mirror boundaries.  Mirrored, that is an infinite array in which every assembly sits next to one fully inserted blade.  That matches the model's fully rodded control cell, in which each of the four assemblies takes the full worth.  Therefore, the published Δk maps directly to the model's hot worth, with no conversion.  This mapping is the developers' reading of the lattice geometry of R8 and R9, not the sources' own words.  The model lowers only k-inf; it does not change D or Σa of a rodded assembly.  A worth that varies linearly with insertion has no source and is an assumption (Section 5, row 7).

**Worth across a cycle.**  R8's lattices are at beginning of life, with gadolinia.  R46 reports that blade worth grows with burnup in 10x10 lattices at 40% void.  While gadolinia is present, it competes with the blade for neutrons.  Therefore, beginning-of-life worths are likely toward the low end of a cycle average, and 0.22 is not biased high.  R46's figure does not give values that could be read, so the size of this effect is not known.

**Strength of the evidence.**  Strong for the range of about 0.19 to 0.28: two independent sources, three codes, six lattices.  Moderate for the single value 0.22, because it depends on which designs are taken as typical.  Moderate for the burnup trend (one source, R46).

## G.2 Solve-method choice

**Result.**  Version 2.0.0 keeps the solve method of earlier versions: power iteration with Chebyshev acceleration, on the coarse-mesh finite-difference problem (Section 4.4).  No faster method was adopted, and per-loading convergence was not adopted either (see below).

**The goal.**  The developers looked for a faster way to evaluate a batch of loadings, at acceptable accuracy, at the project lead's request.  A **batch** is several loadings evaluated in one call.

**The accuracy allowance (the project lead's decision).**  Compared with the current method, a faster method may change k-eff by up to about 20 pcm and each bundle's power by up to about 0.5% of its value, on every regression loading and on a set of deliberately difficult loadings, at every depletion state.  **pcm** is one hundred-thousandth (0.00001) of k-eff.  A method that changes the numbers by more than this is not adopted unless the project lead decides otherwise.

**Why nodal and CMFD methods were not adopted.**
- A **nodal method** represents the flux shape inside each assembly-size node with polynomials or analytic functions.  It is much more accurate than finite differences at the same node size (R20, R40, R41, R42).  A **CMFD-accelerated nodal method** uses a corrected coarse-mesh problem to reach the same nodal answer faster (R18, R19, R36).
- Both change the discretization, so they change the answers.  Published studies agree that finite differences with one node per assembly are much less accurate than nodal methods (R20, R40, R41), but the developers found no published table of the error's size.  They estimated it themselves on a small square test core with the model's one-group hot constants and edge albedo (an estimate, with weak evidence, not a published result).  On strongly mixed loadings (a checkerboard, and random loadings with some rodded assemblies), one node per assembly gave a k-eff about 200 to 400 pcm higher than a fine-mesh answer, and node powers up to about 8% off.  On a uniform loading the difference was only about 6 pcm.  A nodal method comes much closer to the fine-mesh answer, so on mixed loadings it would move the model's numbers by about that much: far beyond the accuracy allowance, which every loading must meet.  The model's own coarse-mesh error on its test cores and its reference loading patterns is stated in Section 12.3.
- They are not faster at the same mesh.  As the developers read them, the published speed-ups of nodal methods compare them with fine-mesh finite differences of similar accuracy, not with a one-node-per-assembly solve (R20, R40).  At the same mesh, a nodal method does more work per step.
- They lose a shortcut the model relies on.  In the model, the coupling between nodes is the same for every loading, so one inverted matrix serves the whole batch.  Nodal and CMFD coupling depend on each loading's flux, so each loading would need its own matrix (the developers' reading of R19 and R36).

**Which methods were timed, and how.**
- The shortlist kept the current discretization, so that the numbers would change only within the solve's own tolerance.  It came from the developers' review of faster solve methods: Chebyshev acceleration with a bound adapted to each loading, single-precision arithmetic, a batched Krylov (Lanczos) solver, and warm starts.  A **Krylov solver** builds its answer from a growing set of repeated operator products.  A **warm start** begins a solve from an earlier flux instead of a flat guess.  Methods that were slower in every early test (dense eigensolvers, Wielandt and Rayleigh-quotient iteration, sparse solves) were dropped before timing.
- The candidates were timed in the model's own code, against the current method, as **paired timings**: the old and new methods are timed one right after the other, many times, alternating which goes first.  Each pair gives one ratio, and the median ratio is reported, with its spread.  The headline case is the 240-assembly core with 75 loadings per batch.
- To be adopted, a method had to pass a speed bar.  A method that changes no output beyond the model's reproducibility limits must be at least 1.1 times faster on the headline case.  A method that changes outputs beyond those limits, but within the accuracy allowance, must be at least 1.3 times faster.  Neither may be slower on the 560- and 764-assembly cores.

**The flux check (the project lead's decision).**  A new solve method must also pass the flux check outright.  On every loading of a stored set of difficult loadings, and in every solve, its answer must match a fully converged answer within 1 × 10⁻⁶ in k-eff and 1 × 10⁻⁴ in flux, and no solve may stop at its iteration limit.  Being no worse than the current method is not enough.  (The current method has one known exception, stated in Section 12.1.)

**The speed-up measured** (the developers' timing calculation, checked by an independent rerun; G.5):
- The two fast candidates did not pass the flux check: the current Chebyshev power iteration with added warm starts, and batched operator products in single precision (float32) with a final step in double precision (float64).  They could not be adopted, whatever their speed.  **Single precision** stores numbers with about 7 significant digits instead of about 16, which is faster but less exact.
- The candidate that passed the flux check, a batched Lanczos (Krylov) solver on the symmetrized operator, was about 6 to 7 times **slower** than the current method.  (The **symmetrized operator** is the model's diffusion matrix rewritten in an equivalent symmetric form, which the Lanczos method needs.)  Its measured speed ratio was 0.15 (interval 0.11 to 0.20), against a bar of 1.3 times faster.
- Therefore, no candidate met both the flux check and its speed bar, and the current method stays; no speed-up was gained.

**Per-loading convergence.**  In the current method, all loadings in a batch share one stopping test.  **Per-loading convergence** would stop each loading's solve on its own test, so that its results would not depend on the other loadings in the batch.  It was tested and met its own rule, which includes a cost of at most 5% on the headline case.  The project lead chose not to put it into version 2.0.0.  Therefore, version 2.0.0 keeps a small batch effect on power-shape results, and, in one measured case on the 764-assembly core, on exposures.  Section 12.2 states its size.

## G.3 CPR-equivalent bundle power

The bundle power limit of 9.0 MWt is a surrogate for the licensed thermal limits.  A back-calculation from typical published CPR limits and bundle powers gives about 8.5 MWt at MFLCPR 0.90, with a range of 7.42 to 9.84 MWt over the three MFLCPR values assumed.  The model keeps 9.0 MWt: the project lead decided that the limit stays unless the project lead changes it, and 9.0 MWt lies inside the back-calculated range, with an allowance of 1.96 near the top of the back-calculated range of 1.59 to 2.04.  Appendix F gives the sources, the method, the assumptions and every number.

## G.4 References

R1 to R34 were first listed in the developers' literature review, and R35 to R50 in its addendum (G.5).  Numbers not listed here are not cited in this document.

- **[R1]** M. J. Driscoll, T. J. Downar, E. E. Pilat, *The Linear Reactivity Model for Nuclear Fuel Management*, American Nuclear Society, La Grange Park, IL, 1990. ISBN 0-89448-035-9. https://libcat.library.tamu.edu/Record/in00001207162/Description
- **[R2]** M. J. Driscoll, *Final report on improved uranium utilization in PWRs*, MIT Energy Laboratory report MIT-EL 82-032 (MITNE-252), 1982. https://dspace.mit.edu/handle/1721.1/89572
- **[R3]** W. T. Loh, M. J. Driscoll, D. D. Lanning, *The use of burnable poison to improve uranium utilization in PWRs*, MIT-EL 82-014 (MITNE-250), 1982. https://dspace.mit.edu/handle/1721.1/60592
- **[R4]** I. L. Sauer, M. J. Driscoll, *A core reload pattern and composition optimization methodology for pressurized water reactors*, MITNE-266, 1985 (from a PhD thesis). https://dspace.mit.edu/handle/1721.1/89680
- **[R5]** R. K. Haling, "Operating strategy for maintaining an optimum power distribution throughout life," ANS Topical Meeting on Nuclear Performance of Power-Reactor Cores, San Francisco, 26 to 27 Sept. 1963; report conf-360-6, U.S. AEC, 1964. OSTI ID 4106975. https://searchworks.stanford.edu/view/11803930
- **[R6]** K. Ivanov, L. Zhian, S. H. Levine, "Haling principle - an effective tool for designing PWR reload patterns," *Transactions of the American Nuclear Society* 70 (CONF-940602), 1994. OSTI ID 76089. https://www.osti.gov/biblio/76089
- **[R7]** M. S. Taner, S. H. Levine, M.-Y. Hsiao, "A two-step method for developing a control rod program for boiling water reactors," *Nuclear Technology* 97(1), 27-38, January 1992. doi:10.13182/NT92-A34623. OSTI ID 5860693. https://www.ans.org/pubs/journals/nt/article-34623/
- **[R8]** A. S. Pallotta, R. N. Blomquist, "VIM Monte Carlo versus CASMO comparisons for BWR advanced fuel designs," conference paper, Argonne National Laboratory, ANL/RA/CP--81715, CONF-940407--11 (c. 1994). OSTI ID 10129674. https://www.osti.gov/servlets/purl/10129674
- **[R9]** C. Lawing, S. Palmtag, M. Asgari, *BWR Progression Problems*, ORNL/TM-2020/1792, Oak Ridge National Laboratory, September 2021. https://info.ornl.gov/sites/publications/Files/Pub148107.pdf
- **[R10]** D. Morales, D. D. Lanning, E. E. Pilat, *Reactor Physics Calculation of BWR Fuel Bundles Containing Gadolinia*, MIT report MITNE-194, January 1977 (from an SM thesis). https://core.ac.uk/download/78054985.pdf
- **[R11]** W. J. Marshall, B. J. Ade, S. M. Bowman, I. C. Gauld, G. Ilas, U. Mertyurek, G. Radulescu, *Technical Basis for Peak Reactivity Burnup Credit for BWR Spent Nuclear Fuel in Storage and Transportation Systems*, NUREG/CR-7194, U.S. NRC, April 2015. ADAMS ML15097A186. https://www.nrc.gov/docs/ML1509/ML15097A186.pdf
- **[R12]** H. Okuno, Y. Naito, K. Suyama, *OECD/NEA Burnup Credit Criticality Benchmarks Phase IIIB: Burnup Calculations of BWR Fuel Assemblies for Storage and Transport*, NEA/NSC/DOC(2002)2 (JAERI-Research 2002-001), February 2002. https://cms.oecd-nea.org/upload/docs/application/pdf/2020-01/nsc-doc2002-2.pdf
- **[R13]** L. Koszuk, "On the depletion of gadolinium-bearing fuel rods in BWR assemblies: a study within the NEA/OECD benchmark," *Biuletyn Informacyjny Panstwowej Agencji Atomistyki* 4(138)/2025. https://www.gov.pl/attachment/3cce4864-e4bd-42d5-a280-a003497d7871 Not peer reviewed.
- **[R15]** B. A. Worley, A. F. Henry, *Spatial Homogenization of Diffusion Theory Parameters*, MIT report COO-2262-10 / MITNE-210, September 1977. https://core.ac.uk/download/78054774.pdf
- **[R16]** J. Solis, K. N. Ivanov, B. Sarikaya, A. M. Olson, K. W. Hunt, *Boiling Water Reactor Turbine Trip (TT) Benchmark, Volume I: Final Specifications*, NEA/NSC/DOC(2001)1, OECD/NEA, 2001. https://cms.oecd-nea.org/upload/docs/application/pdf/2019-12/nsc-doc2001-1.pdf
- **[R17]** D. Wang, B. J. Ade, A. M. Ward, *Cross Section Generation Guidelines for TRACE/PARCS*, NUREG/CR-7164 (ORNL/TM-2012/518), U.S. NRC, June 2013. ADAMS ML13204A296. https://www.nrc.gov/docs/ML1320/ML13204A296.pdf
- **[R18]** K. S. Smith, "Nodal method storage reduction by nonlinear iteration," *Transactions of the American Nuclear Society* 44, 265 (1983).
- **[R19]** T. M. Sutton, *NODEX: A High Order NEM-Based Multigroup Nodal Code*, KAPL-4708, Knolls Atomic Power Laboratory, February 1989. https://www.osti.gov/servlets/purl/6358592
- **[R20]** M. L. Zerkle, *Development of a Polynomial Nodal Method with Flux and Current Discontinuity Factors*, PhD thesis, MIT Department of Nuclear Engineering, 1992. https://dspace.mit.edu/bitstream/1721.1/70657/2/26848738-MIT.pdf
- **[R25]** Argonne Code Center, *Benchmark Problem Book*, ANL-7416, Supplement 2 (1977), problem 11-A2 ("Two-dimensional LWR problem", the IAEA 2D benchmark). Later revision: ANL-7416 Supplement 3, OSTI ID 6926543.
- **[R28]** T. Kiguchi, T. Kawai, "A method for optimum determination of adjustable parameters in the boiling water reactor core simulator using operating data on flux distribution," *Nuclear Technology* 27(3), 315-326 (1975). doi:10.13182/NT75-A24307
- **[R29]** *FLARE: three-dimensional reactivity and power distribution* (General Electric), code package report ANL/NESC-167. OSTI ID 6489057. https://www.osti.gov/biblio/6489057
- **[R30]** U.S. NRC HRTD, *General Electric Systems Technology Manual*, Chapter 1.8 "Thermal Limits," Rev. 09/11. ADAMS ML11258A297. https://www.nrc.gov/docs/ML1125/ML11258A297.pdf
- **[R31]** U.S. NRC, *Standard Technical Specifications, General Electric BWR/4 Plants*, NUREG-1433 Rev. 5, Vol. 1 Specifications (ML21272A357) and Vol. 2 Bases (ML21272A358), September 2021. https://www.nrc.gov/docs/ML2127/ML21272A358.pdf
- **[R32]** Oyster Creek Nuclear Generating Station, Technical Specifications Sections 1.0, 3.2 and 4.2 (various amendments). ADAMS ML20070A023. https://www.nrc.gov/docs/ML2007/ML20070A023.pdf
- **[R33]** J. J. Duderstadt, L. J. Hamilton, *Nuclear Reactor Analysis*, John Wiley & Sons, 1976. ISBN 978-0-471-22363-4.
- **[R34]** W. M. Stacey, *Nuclear Reactor Physics*, 3rd ed., Wiley-VCH, 2018. ISBN 978-3-527-41366-9.
- **[R36]** T. Downar, Y. Xu, V. Seker, N. Hudson, *Theory Manual for the PARCS Kinetics Core Simulator Module*, PARCS v3.0, University of Michigan and U.S. NRC, draft 12/1/09. ADAMS ML101610117. https://www.nrc.gov/docs/ML1016/ML101610117.pdf
- **[R40]** A. F. Henry, R. N. Sims, *A Coarse-Mesh Nodal Diffusion Method Based on Response Matrix Considerations*, MIT Department of Nuclear Engineering, March 1977 (report based on R. N. Sims's doctoral thesis; thesis supervisor A. F. Henry). https://core.ac.uk/download/78054937.pdf
- **[R41]** C. H. Adams, "Current trends in methods for neutron diffusion calculations," Argonne National Laboratory, prepared for the ANS Topical Meeting on Improved Methods for Analysis of Nuclear Systems, Tucson, AZ, March 28-30, 1977. https://scispace.com/pdf/current-trends-in-methods-for-neutron-diffusion-calculations-gzzkreks8r.pdf
- **[R42]** S. B. Paixão, F. C. Silva, "Extending the nodal expansion method basis functions," International Nuclear Atlantic Conference (INAC 2021), virtual, 2021. https://inac2021.aben.com.br/resumos/R0051-1.pdf
- **[R46]** R. Cumberland, R. Sweet, U. Mertyurek, R. Hall, W. A. Wieselquist, *Isotopic and Fuel Lattice Parameter Trends in Extended Enrichment and Higher Burnup LWR Fuel, Volume II: BWR Fuel*, ORNL/TM-2020/1835, Oak Ridge National Laboratory, March 2021. https://info.ornl.gov/sites/publications/Files/Pub149874.pdf
- **[R47]** Global Nuclear Fuel - Americas, *Mixed Core Analysis Report (MCAR) for Hope Creek Reload 12 Cycle 13*, 0000-0029-7705-MCAR Rev. 0, April 2005 (attachment to PSEG letter LR-N05-0330). ADAMS ML053190242. https://www.nrc.gov/docs/ML0531/ML053190242.pdf Docketed vendor licensing document.
- **[R48]** GE Nuclear Energy, *Hypothetical ESBWR Core Design*, Rev. 1, Enclosure 2 to MFN 04-063, June 6, 2004. ADAMS ML041740135. https://www.nrc.gov/docs/ML0417/ML041740135.pdf Docketed vendor licensing document.
- **[R49]** AREVA NP Inc., *Applicability of AREVA NP BWR Methods to Monticello*, ANP-3224NP Rev. 2, June 2013. ADAMS ML13200A190. https://www.nrc.gov/docs/ML1320/ML13200A190.pdf Docketed vendor licensing document.
- **[R50]** U.S. Department of Energy, *DOE Fundamentals Handbook: Nuclear Physics and Reactor Theory, Volume 2*, DOE-HDBK-1019/2-93, January 1993, Module 3 "Reactor Theory (Nuclear Parameters)", "Integral and Differential Control Rod Worth", pp. 51 to 53. OSTI ID 10144945. https://www.osti.gov/biblio/10144945 Training handbook, not peer reviewed; cited as context only.

## G.5 Provenance: team records

The developers kept the records below while they built version 2.0.0.  They are **team records**: they are not shipped with the code, and a reader of this manual cannot open them.  This manual states every figure that rests on them with its method, and the published sources are the R-numbered references of G.4.  This list records only where each figure came from.

| Record | What it is | Where this manual uses it |
|---|---|---|
| RES-LIT-001 | The developers' literature review; first list of R1 to R34 | Section 5, row 8 (blade mapping); E.4 (two-group comparison) |
| RES-LIT-002 (v4.3) | Addendum to the literature review; lists R35 to R50 (R50 added in v4.1) | Sec. 1.2, coarse-mesh error estimate (12.3, G.2); sec. 1.4 and 1.5, review of solve methods (G.2); sec. 2.1 to 2.5 and Appendix B, hot blade worths at 45% void, their mapping and the burnup trend (Section 5, rows 5 and 8; G.1); sec. 3, CPR-equivalent back-calculation (Section 5, rows 12 and 14; Appendix F) |
| RES-REV-M4.7-001, addendum 01 | The developers' researcher's review of the coarse-mesh error estimate | 12.3 |
| RES-BEN-001 | The developers' record of benchmark definitions | E.2 (boundary coefficient γ) |
| CALC-001 | Calculation notebook: exact k-eff values of the uniform test cores | 12.3 |
| CALC-005 (v2, Part B) | Calculation notebook: reproduces the median hot blade worth of 0.2239 and the CPR-equivalent back-calculation; independently rerun | Section 5, rows 5 and 12; F.5; G.1 |
| CALC-006 (version 4; the values of version 3 repeat) | Calculation notebook "Diffusion solve verification": V-02 (uniform cores), V-05 (two-zone core and mesh refinement), V-15 (the three released cores) | 12.3 |
| CALC-007 (v5) | Calculation notebook: paired timings of the candidate solve methods; independently rerun | G.2 |
| CALC-004 (v4) | Calculation notebook: the developers' controlled timing of the model on the final 2.0.0 | Appendix B (cost per pattern) |
| CALC-006 (v5) | Calculation notebook "Diffusion solve verification" on the corrected control cells: the flux check on the stored difficult loading patterns | 12.1, Table 12-1 |
| CALC-012 (v5) | Calculation notebook: the batch effect on the corrected control cells | 12.2, Table 12-2 |
| CALC-014 (v2.1) | Calculation notebook: the cumulative comparison of the versions before 2.0.0 with 2.0.0, and the characterization numbers of the three cores | 1, 4.1, 4.5, 7, 11, Appendices B to D, H.2 to H.5 |
| CALC-015 (v1.1) | Calculation notebook: the effect of the corrected control cells alone, the SDM violations of the random samples and the searches with five seeds | Appendices B to D, H.2, H.6 |


# Appendix H. Versions

This document describes model version 2.2.0.  Version 2.1.0 gives the numbers of version 2.0.0 on the default problem, bit for bit (Appendix H.8).  Version 2.2.0 gives the numbers of version 2.1.0, bit for bit, except the cycle length of a loading pattern that is still critical two steps past the depletion window (Appendix H.9).  Therefore, every number this document quotes for version 2.0.0 also holds for version 2.2.0, except such a cycle length.  The model version follows semantic versioning, MAJOR.MINOR.PATCH, and every result carries it in its version identifier (Section 8.6).  The developers' internal steps between released versions are not described here.  Results scored before 2.0.0 carry no identifier, or the identifier of an earlier model version, such as 1.0.0; they differ from the results of 2.0.0 by the change below.

## H.1 What Changed in 2.0.0

Version 2.0.0 makes two changes that move numbers.  Appendix H.8 states the changes of version 2.1.0, which move no number of the default problem, and Appendix H.9 those of version 2.2.0.  Appendices H.2 to H.6 give the effect of both changes together, against the versions before 2.0.0.

**The control cells.**  In earlier versions, the control blades were shifted by one assembly in each direction from the core center, and a blade sat in every cell at the core edge.  In version 2.0.0, the blades are centered on the core, and a cell that holds fewer than four assemblies has no blade (Section 4.1).  This change is in the code; no data value changes.

**The hot blade worth.**  Version 2.0.0 also changes one input, the **hot blade worth**, which is the drop in k-inf that a fully inserted control blade causes in each assembly next to it, at operating conditions (about 45% void).  It goes from 0.16 to **0.22 Δk on k-inf**.  The data key is `control.rod_worth_hot_dk_inf`, and the change is the same in all three data files (240, 560 and 764 assemblies).  No other input changes:

- The **cold blade worth** (`limits.rod_worth_dk_inf`, used for the shutdown margin) stays 0.16.
- Every other data value stays the same.
- The solve method stays the same: power iteration with Chebyshev acceleration.

**Why.**  Earlier versions used the cold worth, 0.16, at hot conditions too, but published hot lattice worths are higher.  The developers brought six published lattice worths to 45% void; their median is 0.2239, which is 0.22 at two figures, and they range from 0.188 to 0.277.  Section 5 (row 5) and Appendix G give the sources.

**How to tell the versions apart.**  The data hash of each data file changes, so the version identifier of every result changes.  The model version also changes, to `2.0.0`.  Therefore, results scored on the two versions must not be mixed in one comparison.  The 2.0.0 identifiers are `bwr-toy-2.0.0+data.4b40e548443b` (240 assemblies), `bwr-toy-2.0.0+data.563ac062b072` (560) and `bwr-toy-2.0.0+data.7aee4f6596df` (764).

## H.2 What Happens Physically

The two changes move the rods in opposite directions.  A heavier hot blade removes more reactivity for the same insertion, so on its own it lets the rods sit less deep.  The corrected control cells take the blades out of the edge cells and put a single blade at the core center, so fewer blades hold the core critical, and they sit deeper.  Together, on the 240-assembly reference loading pattern:

- the rod-search parameter rises by 0.02 to 0.12 at every state except state 5, where it falls by 0.01;
- at the beginning of the cycle, the number of rodded assemblies in the quarter core falls from 56 to 37, and 11 assemblies at the core edge are never rodded;
- the insertion at the core center rises from 0.96 to 1.00, a fully inserted blade.

The results change as follows:

- **The shutdown margin (`sdm`) rises, and the stuck-rod k-eff (`k_stuck`) falls by about the same amount.**  In earlier versions, the stuck cell with the largest worth was the cell at the core center, which held 16 assemblies of the full core.  With the blades centered on the core, no such cell exists, and the cold core with one rod stuck out is further below critical.  On the reference loading patterns, `k_stuck` falls by 0.023 to 0.025.  Across the random loading patterns, the median rise in `sdm` is 0.024 to 0.029 Δk.
- **The SDM limit no longer binds.**  The reference loading pattern of every core meets it.  A few random loading patterns still violate it, and every one of them also violates the bundle power limit, so the SDM limit no longer decides the feasibility of any loading pattern.
- **Peaking changes in both directions.**  The peak bundle power ratio of the reference loading patterns rises by 0.02 to 0.04.  Across the random loading patterns, the largest change is 0.28, 1.03 and 1.62 on the 240-, 560- and 764-assembly cores.
- **Cycle length changes in both directions.**  The 240-assembly reference loading pattern gains 17 EFPD, and a few random loading patterns cross the 620 EFPD target, mostly upward (Appendix H.4).
- **The reactivity rise over the cycle (`R`) changes little,** by at most 0.008 Δk on any loading pattern compared.

These results do not change: `cost`, `n_fresh`, and the beginning-of-cycle all-rods-out k-eff (`keff` at state 0).  With rod control switched off, only `sdm` and `k_stuck` change, because the cold rodded map and the stuck-rod choice still follow the control cells.

## H.3 The Reference Loading Patterns

| Result | 240 assemblies, before → 2.0.0 | 560 assemblies, before → 2.0.0 | 764 assemblies, before → 2.0.0 |
|---|---|---|---|
| Cycle length `L_efpd` (EFPD) | 700.69 → 717.42 | 880.43 → 880.43 | 880.43 → 880.43 |
| Shortfall (EFPD) | 0 → 0 | 0 → 0 | 0 → 0 |
| Peak bundle power ratio `pbpr` | 1.2598 → 1.2964 | 1.3163 → 1.3368 | 1.5359 → 1.5573 |
| Peak relative power `rpf_max` | 2.4648 → 2.5365 | 2.5754 → 2.6155 | 3.0051 → 3.0469 |
| Shutdown margin `sdm` (Δk) | −0.00933 → +0.01408 | −0.00432 → +0.02115 | −0.00181 → +0.02336 |
| Stuck-rod k-eff `k_stuck` | 0.99884 → 0.97534 | 0.99796 → 0.97358 | 0.99724 → 0.97232 |
| Reactivity rise `R` (Δk) | 0.01049 → 0.01058 | 0.00636 → 0.00527 | 0.00458 → 0.00432 |
| Constraint violation `cv` | 2.193 → 0.296 | 1.748 → 0.337 | 1.717 → 0.557 |
| Fresh cost `cost` (M\$), fresh bundles `n_fresh` | 28.8, 24 (unchanged) | 67.2, 56 (unchanged) | 91.2, 76 (unchanged) |

All three reference loading patterns are infeasible on both versions.  Before 2.0.0, each broke both the bundle power limit and the shutdown margin limit.  On 2.0.0, each breaks the bundle power limit only.  On every core, no solve stops at its iteration cap and every rod search converges, on both versions.  In version 2.2.0, the cycle length of the 560- and 764-assembly reference loading patterns is 1081.68 and 1146.28 EFPD (Appendix H.9).

## H.4 How Much Results Move across Many Loading Patterns

The developers compared both versions on 300 random loading patterns per core, and on the 149 loading patterns of the regression lock.

| Set | Largest change in `L_efpd` (median) | Largest change in `pbpr` (median) | Feasible → infeasible | Infeasible → feasible | Crossed the 620 EFPD target (up, down) |
|---|---|---|---|---|---|
| 240 assemblies, 300 random loading patterns | 21.8 EFPD (5.0) | 0.28 (0.056) | 9 | 5 | 2, 0 |
| 560 assemblies, 300 random loading patterns | 120 EFPD (7.9) | 1.03 (0.13) | 0 | 0 | 14, 0 |
| 764 assemblies, 300 random loading patterns | 114 EFPD (14.5) | 1.62 (0.27) | 0 | 0 | 2, 1 |
| Regression loading patterns, all cores | 67 EFPD (5.3) | 1.66 (0.049) | 4 | 3 | 3, 0 |

On the 240-assembly core, the share of feasible random loading patterns falls from 10.7% to 9.3%.  On the 560- and 764-assembly cores, no random loading pattern is feasible on either version.  The effects of the two changes do not simply add: on the 764-assembly core, for example, the median change in `L_efpd` of both changes together (14.5 EFPD) is smaller than that of the heavier hot blade alone (17.4 EFPD), because the two changes partly cancel.

## H.5 How the Order of Loading Patterns Changes

The developers ordered the 300 random loading patterns of each core by constraint violation (`cv`), then by `shortfall`, then by fresh-fuel cost or by peak bundle power ratio.  The two orderings came out the same: they differ only in the third key, and no two loading patterns tie on both `cv` and `shortfall`, so the third key never decides.  On the 560- and 764-assembly cores no random loading pattern is feasible, and all 300 `cv` values differ, so `cv` decides every pair.  On the 240-assembly core the feasible loading patterns tie at `cv` = 0, and `shortfall` decides among them, because none of them reaches the target.  They then compared the order before 2.0.0 with the order on 2.0.0:

| Core | Kendall tau | Best 30 loading patterns that stay in the best 30 |
|---|---|---|
| 240 assemblies | 0.58 | 24 |
| 560 assemblies | 0.54 | 24 |
| 764 assemblies | 0.40 | 13 |

**Kendall tau** measures how well two orderings of the same loading patterns agree: 1 means the same order, and 0 means no relation.  The order changes on every core, because the shutdown margin part of `cv` drops out for almost every loading pattern, and it changes most on the 764-assembly core, where the change moves the peaking most.

## H.6 Evaluation Work

An evaluation still makes the same number of all-rods-out, Haling-target and cold solves, while the rod searches take a few more or a few fewer steps.  The developers measured the work of each change separately.  The heavier hot blade changed the total solve work of an evaluation of 75 or 100 loading patterns by +0.4% to +2.9% on the 240-assembly core, by +3.3% to +4.5% on the 560-assembly core, and by +1.6% to +7.8% on the 764-assembly core.  The corrected control cells then changed the total iterations of the same evaluations by −0.4% to +10.7%.  The flux error of Section 12.1 depends on the rod pattern, so it changed with both changes; Section 12.1 gives the 2.0.0 figures.

## H.7 What to Do with Earlier Results

1. Rerun any results scored before version 2.0.0, once, on 2.0.0, before comparing them with new results.
2. Check the identifier of each result (`result["model_version"]`), and compare only results that carry the same identifier.
3. Expect a different best loading pattern on the larger cores, because a loading pattern that was best before 2.0.0 is not necessarily best on 2.0.0.

## H.8 What Changed in 2.1.0

Version 2.1.0 is a minor release.  It adds the fuel-type library and the choice of fresh types, and it moves no number of the default problem.

**What changed.**

- **The fuel-type library.**  Each of the three data files now holds 40 further fuel types besides A and B: 4.2 to 4.9 wt% U-235, without gadolinia or with 2, 4, 6 or 8 wt% Gd2O3 in each of 12 gadolinia rods (Appendix J).  Every fuel-type record, A and B included, now carries a `library` key and three descriptors (`enrichment_wt_pct`, `gd2o3_wt_pct`, `n_gd_rods`).  The values of A and B do not change.  The `about` text of each data file now describes the library, and it no longer says that every fuel type carries gadolinium.
- **The choice of fresh types.**  `ToyBWR(path, fresh_types=...)` and `--fresh-types` build a problem whose fresh fuel is the chosen types, with its own candidate inventory (Section 8.1).  The new attribute `m.fresh_types` gives the fresh types of any problem.
- **The identifier.**  A model built with a choice adds a selection part, `.types.<12 hex>`, to its identifier (Section 8.6).  The data hash of each data file changes, because the library is in the files, so the `+data.` part of every identifier changes.  A data file of version 2.0.0, loaded by version 2.1.0, is reported as not released (`.local`).
- **A longer depletion window on a choice that holds a library type.**  Such a problem depletes over 11 steps instead of the data file's 7, so cycles up to 1076.09 EFPD instead of 684.78 EFPD end inside the window, its cap on the cycle length in version 2.1.0 was 1271.74 EFPD instead of 880.43 EFPD, and its step-by-step results have 12 states instead of 8 (Sections 4.6 and 4.7).  `m.n_steps` gives the window; no data key sets it, and the data files do not change for it.  The default problem and a choice of A and B only keep 7 steps and their results.  A loading pattern at either cap is still above the target k-eff at the last depletion state, so its cycle length is at least the exposure of that state (684.78 EFPD at 7 steps, 1076.09 EFPD at 11) and can be below or above the cap; version 2.2.0 removes the cap (Appendix H.9).  The project lead chose this rule.  The developers' calculation showed that 11 steps resolve the cycle length of every one- and two-type choice they measured, that the load-time check that k-inf stays above 0 passes at 11 steps with a margin of 0.12 and fails from 13 steps on every problem, and that the default problem stays bit-identical to version 2.0.0.  The 11-step window makes each evaluation cost up to about 1.5 times as much as a 7-step evaluation of the same loading pattern.  The identifier needs no new part, because the window follows from the choice, which the selection part already names, and from the data file, which the data part names.
- **New checks and messages.**  A fuel type that carries descriptors must describe itself consistently, the data file's own inventory may not use a library type, and a bad choice of fresh types, or a fresh position loaded with a type that is not a fresh type of the problem, stops with a message (Section 8.7).  The message for an undefined inventory type now lists the types the inventory may use.  The word `"all"` written in other letter case, or put inside a list, gets a hint that shows how to write it.  A data file whose fuel types carry none of the new keys is accepted as in version 2.0.0.

**What did not change.**  On the default problem, which is the model built without a choice of fresh types, every result on all three cores is the same as in version 2.0.0, bit for bit on the same machine.  Only the identifier differs: `bwr-toy-2.1.0+data.2516412fdf24` (240 assemblies), `bwr-toy-2.1.0+data.1906666a4259` (560) and `bwr-toy-2.1.0+data.a9f9b90bd3d7` (764).  The model's own lock tests compare the default problem with the stored outputs of version 2.0.0 and keep showing this identity.  The physics, the solve method, the control cells and every value of types A and B are unchanged.

**What to do with earlier results.**

1. Keep results scored on version 2.0.0.  They stay tied to version 2.0.0 by their identifier, and the default problem of version 2.1.0 gives the same numbers.
2. Do not mix results that carry different identifiers in one comparison, even where the numbers agree: compare a 2.0.0 result with a 2.1.0 result only after rerunning it on version 2.1.0, which gives the same numbers under the new identifier.
3. Treat a problem with a choice of fresh types as a new problem.  Its candidates differ from those of the default problem, so its results are not comparable with results of the default problem, and its identifier says so.

## H.9 What Changed in 2.2.0

Version 2.2.0 is a minor release.  It adds the assembly loadings of every fuel type, and it removes the upper limit on an extrapolated cycle length.  The second change moves numbers, but only the cycle length of loading patterns whose cycle length reached that limit in version 2.1.0; the project lead approved it as part of this minor release.

**What changed.**

- **Assembly loadings.**  Every fuel-type record of the three data files now carries two assembly loadings, `u235_kg_per_m` and `gd2o3_kg_per_m`: the U-235 and the Gd2O3 in one assembly per meter of active fuel height, in kg/m.  A new section of the data file, `loading_basis`, gives the active height (3.81 m) and the number of fuel rods (92) of the basis, and the uranium mass is the existing `cycle.assembly_mass_tHM` (Appendix J.7).  Types A and B now state their Gd2O3 content, 5.0 wt% in 8 rods and 3.75 wt% in 5 rods, from the library's burnout rule of 2.4 GWd/t per wt% Gd2O3; `gd2o3_wt_pct` was `null` for both in version 2.1.0.  Their curves, costs and labels do not change.  The new method `m.fuel_loadings(types=None)` returns the loadings (Section 8.3).  The load-time check holds every loading to its type's description within 1 × 10⁻⁶ kg/m, and new messages report a broken basis, a missing loading, a mismatch and a bad argument (Section 8.7).  The `about` text of each data file adds one sentence on the loadings.  The loadings move no number, because no calculation reads them.
- **The cycle length past the depletion window.**  In version 2.1.0, a cycle still above the target k-eff at the last depletion state was extrapolated by at most two steps, so its cycle length stopped at a cap of 880.43 EFPD with the 7-step window and 1271.74 EFPD with the 11-step window, and every loading pattern that reached the cap had the same cycle length.  Version 2.2.0 removes the cap: past two steps, the remaining excess k-eff is carried down to the target at the steeper of the last step's slope and the linear-reactivity slope (Section 4.7).  Each result now says whether its cycle length was extrapolated, `L_extrapolated`, and how far past the last state it reaches, `L_extrap_efpd` (Section 8.4).  The command-line table keeps its columns.
- **The identifier.**  The version part becomes `2.2.0`, and the `+data.` part changes on every core, because the data files now hold the loadings: `bwr-toy-2.2.0+data.ad4809074f80` (240 assemblies), `bwr-toy-2.2.0+data.dcbc85aa4eff` (560) and `bwr-toy-2.2.0+data.8493e4f321f0` (764).  A data file of version 2.1.0 or 2.0.0, loaded by version 2.2.0, still loads and gives the same results, but it is reported as not released (`.local`), and `m.fuel_loadings()` on it stops with a message that the file has no loadings.

**What moved and what did not.**  Every cycle length below the old cap is the same as in version 2.1.0, bit for bit, and so is every other result of every problem.  A cycle length that reached the old cap is now at least the cap, and it differs from one loading pattern to the next.  The developers compared version 2.2.0 with version 2.1.0 on the default problem, on the reference loading pattern, the regression loading patterns and 300 random loading patterns of each core:

Table: **Table H-1.**  Cycle lengths that moved from version 2.1.0 to version 2.2.0, default problem.  Every other result is unchanged.

| Core | Loading patterns whose cycle length moved | New cycle length of those, smallest / median / largest (EFPD) | Largest increase (EFPD) |
|---|---|---|---|
| 240 assemblies | 0 of 321 | — | — |
| 560 assemblies | 7 of 311 | 887.6 / 939.1 / 1081.7 | 201.2 |
| 764 assemblies | 65 of 311 | 882.8 / 1013.3 / 1176.6 | 296.1 |

- The reference loading pattern of the 560-assembly core goes from 880.43 to 1081.68 EFPD, 396.90 EFPD past the last state, and that of the 764-assembly core from 880.43 to 1146.28 EFPD, 461.49 EFPD past the last state.  The 240-assembly reference loading pattern keeps 717.42 EFPD; its cycle length is extrapolated 32.64 EFPD past the last state, below the old cap.
- On the command line, `python -m toybwr --random 5 --seed 0` on the 764-assembly core changes one number, the cycle length of loading pattern 4, from 880.4 to 890.5 EFPD; the same command on the 240- and 560-assembly cores prints the same table as before.  `--reference` on the 560- and 764-assembly cores shows the new cycle length of the reference loading pattern.
- `shortfall` does not move, because every extrapolated cycle already ends past the 620 EFPD target.  Therefore, no loading pattern changes feasibility or crosses the target, and an ordering of loading patterns that uses `shortfall` rather than `L_efpd` does not change.  An ordering that uses `L_efpd` now separates loading patterns that tied at the cap.
- The same rule applies on a problem with a choice of fresh types.  Under `"all"`, the cycle lengths of loading patterns made from random keys are now flagged, at least 1271.74 EFPD, and different from one loading pattern to the next.

**The accuracy of the new cycle lengths.**  Section 4.7 states how far an extrapolated cycle length can be trusted.  In short, it overestimates the cycle length, more the further it reaches, and on the 560- and 764-assembly cores it ranks loading patterns packed with fresh gadolinia fuel only coarsely.

**What to do with earlier results.**

1. Do not mix results of version 2.1.0 and version 2.2.0 in one comparison, even where the numbers agree; the identifier tells them apart.  Rerun results scored on version 2.1.0 on version 2.2.0 before comparing them with new results.
2. Where an objective uses `L_efpd`, expect a different order among loading patterns that reached the old cap, and the same numbers elsewhere.  Where it uses `shortfall`, expect the same numbers.
3. Treat a flagged cycle length that reaches far past the window as a sign of a very reactive loading pattern, not as a predicted cycle length (Section 4.7).

# Appendix I. Glossary

This glossary defines the terms of art used in this document and in the user guide, in plain language.  Terms that concern only the way in to the model from one particular optimizer's code are left out here; the user guide's glossary holds them.

| Term | Definition (plain language) | Example |
|---|---|---|
| Active fuel height (active height) | The length of a fuel rod that holds fuel, without the end plugs and the plenum. It is the length over which the assembly loadings are given per meter. | 3.81 m, `loading_basis.active_height_m`. |
| Albedo (α) | The fraction of neutrons leaving the core at its edge that are sent back in. 1 is a perfect mirror; 0 sends nothing back. | The model uses 0.85. |
| All-rods-out (ARO) | The state of the core with every control blade withdrawn. | The hot ARO k-eff decides the cycle length. |
| Assembly loading | The mass of U-235, or of Gd2O3, in one fuel assembly per meter of active fuel height, in kg/m. Data keys `u235_kg_per_m` and `gd2o3_kg_per_m` of each fuel type; `m.fuel_loadings()` returns them. The model does not use them in any calculation. | Type A: 1.984252 kg/m U-235 and 0.245299 kg/m Gd2O3. |
| B0 | The baseline of the original model, before version 2.0.0, stored as the `_v0` baseline files. Version 2.0.0 does not compare its results with it, but its tests check that the files stay as released; their names and descriptions still say B0. | `test_b0_kept_unchanged` |
| Baseline (`_2.2.0`, `_2.0.0`) | The regression baseline of a model version: the stored outputs that the model's own lock tests compare with. Version 2.2.0 compares with `_2.2.0`. `_2.0.0`, the baseline of version 2.0.0, is kept unchanged as its record. The messages name the baseline by its tag. | `c240_base/keff: not bit-identical to the baseline _2.2.0` |
| Batch dependence (batch effect) | A loading's results changing slightly with the other loadings evaluated in the same call. It is judged against the same limits as the reproducibility limits, but it is a different check: it compares a loading's results in different batches, not a result with the released baseline. | Up to about 1 × 10⁻³ on relative powers on the 764-assembly core (see "Known limits"). |
| Batch of one | A single loading passed as a one-dimensional array and treated as a batch with one row. Results keep the batch axis. | `m.decode(keys[0])` gives shape (1, 60). |
| Batch (P) | The loadings you pass to the model in one call. P is the number of loadings in a batch, 1 or more. | P = 1 for an optimizer that scores one loading at a time. |
| Before/after report | The comparison of old and new model outputs that the customer receives for each approved change that moves numbers. | |
| Beginning of cycle (BOC) | The first depletion state of a cycle, before any fuel is burned in that cycle. | State 0 of `rpf_states`. |
| Bit-identical | The same data type, shape and raw bytes. No tolerance is allowed. | The model's own lock tests check each stored output for this. |
| Blade worth (hot, cold) | How much a fully inserted control blade lowers the k-inf of the assemblies next to it, as a Δk on k-inf. "Hot" is at operating conditions (about 45% void); "cold" is at shutdown. | Hot 0.22; cold 0.16. |
| Bladed cell | A control cell that has a control blade. Only the nodes of bladed cells are ever rodded, and only a bladed cell can be the stuck rod. | `m.cell_bladed` |
| BLAS thread | A worker thread of the linear-algebra library that numpy and scipy use. With more than one thread, the order of additions can change, and so can the last bits of a result. | The model's own tests pin one BLAS thread. |
| Burnout exposure (`E_bo`) | The exposure at which the gadolinia in the gadolinia rods is essentially used up, so that the bundle's k-inf reaches its peak. | 2.4 GWd/t per wt% Gd2O3 in the library: 9.6 GWd/t for `E45G4`. |
| Calculation notebook | A rerunnable record of a calculation, from which the same numbers can be obtained again. The developers' notebooks are team records and are not shipped with the code; Appendix G.5 of the manual lists the ones the manual rests on. | The developers' notebook that reproduces the hot blade worth of 0.22. |
| Candidate | One bundle of the inventory that the model can load into the core. | The 240-assembly core has 78 candidates for 60 positions. |
| Chebyshev acceleration | A way of combining successive power-iteration results so that the solve converges in far fewer steps. It needs an upper bound on the dominance ratio. | |
| CMFD (in this project) | Short for coarse-mesh finite difference. Here it means only the model's plain coarse-mesh finite-difference diffusion solve. It is not the CMFD acceleration method of Smith (1983). | |
| Coarse-mesh error | The difference between the model's answer with one node per assembly and the exact answer to the same diffusion equation. | About 81 pcm in k-eff on a two-zone test core; +57 to +84 pcm on the released cores' reference loadings. |
| Coarse-mesh finite-difference diffusion solve | The model's way of finding k-eff and the power shape: one node per assembly, one energy group, two dimensions, neighbors coupled by a plain finite-difference term, no nodal correction. | |
| Constraint violation (cv) | The sum of the two normalized violations, of the bundle power limit and of the shutdown margin limit. 0 means both limits are met. | The result key `cv`. |
| Context (of a message) | The first part of an error message, before the colon: the data file and key, or the function and argument, where the problem is. | `ToyBWR.decode(keys) [bwr_toy_data.json]` |
| Control cell | The group of four assemblies around one cross-shaped control blade. The blades are centered on the core, so in the quarter core the center cell holds one node, a cell on a symmetry plane two, and an interior cell four. Near the core edge, a cell with fewer than four assemblies in the full core has no blade. In the model, each assembly of a rodded control cell takes the full blade worth. | 22 cells in the base core's quarter, 17 with a blade. |
| CPR, MCPR, OLMCPR, SLMCPR | Critical power ratio (critical power over actual power); its minimum over the core; the operating limit on that minimum; the safety limit. | OLMCPR about 1.44 for GE-14-class fuel. |
| Critical power | The bundle power at which boiling transition begins on the fuel rods, for the bundle's flow and conditions. | |
| Data file | A JSON file that holds every number that describes one core (240, 560 or 764 assemblies). | `toybwr/data/bwr_toy_data.json` |
| Data hash | A fingerprint (SHA-256) of a data file's numbers and settings, leaving out its `about` text. Any change of a value gives a different hash. | The 12 characters after `+data.` in a version identifier. |
| Default problem | The model built with no choice of fresh types: the data file's own inventory, with the fresh types A and B. Its identifier has no selection part. | `ToyBWR()` |
| Depletion window | The number of depletion steps that one evaluation follows, each 2.5 GWd/t of core-average exposure. It is the data file's `cycle.n_steps`, 7 in the shipped files, except on a problem whose choice of fresh types holds a library type, where it is 11. A cycle that has not ended at the last state of the window has its cycle length extrapolated past it. | `m.n_steps`; the last state is at 684.78 EFPD with 7 steps and 1076.09 EFPD with 11. |
| Descriptors | The three numeric keys of a fuel-type record that say what the fuel type is made of: `enrichment_wt_pct`, `gd2o3_wt_pct` and `n_gd_rods`. The model uses them only to check the assembly loadings. | E45G4: 4.5, 4, 12. |
| Diagnostic keys | The two result keys that say whether each loading's solves and rod searches converged. | `n_solve_unconverged`, `search_converged` |
| Differential rod worth | The reactivity a control rod removes per unit length of insertion at a given position. | |
| Diffusion area (L²) | D divided by Σa in one-group theory. It measures how far a neutron spreads before it is absorbed; larger means more leakage. | Hot: 1.3 / 0.013 = 100 cm². |
| Docketed vendor licensing document | A report a fuel or reactor vendor files with the NRC for a licensing action. A primary source for design data, but not peer reviewed and not an NRC endorsement of each value. | R47, R48, R49 |
| Dominance ratio | A number between 0 and 1 that measures how quickly the flux iteration of a solve settles. The closer it is to 1, the more iterations the solve needs. | Up to about 0.999 on some rodded loadings of the 764-assembly core. |
| EFPD | Effective full-power days: the length of a cycle counted as days at full power. | The target cycle length is 620 EFPD. |
| Eigenvalue solve | One calculation of k-eff and the flux shape for a loading at one depletion state. One evaluation makes many of them. | |
| Enrichment (wt% U-235) | The weight percent of the fissile isotope U-235 in the uranium of a fuel type. Data key `enrichment_wt_pct`. | 4.2 for type A; 4.2 to 4.9 for the library. |
| Evaluation-time check | A check that runs each time you call a checked function. | The shape check of `decode`. |
| Evidence grade | How strong the evidence for a model input is: Strong (several independent sources agree), Moderate (one good source) or Weak (indirect or dated sources, or none). | The boundary albedo: Weak. |
| Exception | Python's way of stopping a call with an error. Each exception has a class (its kind) and a message. | `ToyBWRInputError` |
| Extrapolated cycle length | A cycle length found past the last state of the depletion window, because k-eff there is still at or above the target. It is a straight-line estimate that overestimates the cycle length, more the further it reaches. Result keys `L_extrapolated` (whether) and `L_extrap_efpd` (how far past the last state, in EFPD). | The 560-assembly reference loading: 1081.68 EFPD, 396.90 EFPD past the last state. |
| Feasible | A loading with a constraint violation (`cv`) of 0: it meets both the bundle power limit and the shutdown margin limit. | |
| Final version | The one model version released to users, on the numbers of the last internal step. | 2.0.0 |
| Fine-mesh answer | The result of the same diffusion problem solved with each assembly split into many small nodes, used as the accurate reference when measuring the error of one node per assembly. | 8 × 8 sub-nodes per assembly, extrapolated. |
| Fresh-type choice (`fresh_types`) | The fuel types that a user allows to be loaded fresh on one problem, given when the model is built: `None` (the default problem), `"all"` or a list of names. Also called the fresh-type selection. | `ToyBWR(fresh_types=["E45G4"])`; `--fresh-types E45G4,E46G4` |
| Fuel-type library | The 40 fuel types, 4.2 to 4.9 wt% U-235, without gadolinia or with 2, 4, 6 or 8 wt% Gd2O3 in each of 12 gadolinia rods, that each data file defines besides A and B and marks `"library": true`. | `E42G0` to `E49G8` (manual Appendix J). |
| Gadolinia rod (Gd rod) | A fuel rod that holds gadolinium oxide (Gd2O3) as a burnable absorber. Data key `n_gd_rods` counts them per assembly. | 12 in each library type with gadolinia; 8 in type A. |
| Gd2O3 loading (wt% Gd2O3) | The weight percent of gadolinium oxide in the fuel of each gadolinia rod. Data key `gd2o3_wt_pct`: 0 for a type without gadolinia, 5.0 for A and 3.75 for B (`null`, not stated, for A and B in data files of version 2.1.0). Not to be confused with the assembly loading of Gd2O3, in kg/m. | `E45G4` has 4 wt% Gd2O3. |
| Haling target | A power shape that stays constant over the cycle. The model inserts control rods where the power most exceeds it. | The result key `p_haling`. |
| Hold-down | How much k-inf the gadolinia takes away from a fresh bundle, compared with the same bundle without gadolinia. | About 0.30 for the 12 gadolinia rods of a library type, plus 0.002 per wt% Gd2O3. |
| Hot path | The functions that one evaluation calls many times. They check no inputs, so that checks cost nothing per call; the checks run once, at the entry points that take user input. | `ToyBWR.critical_search` and `ToyBWR.rod_fraction` are on the hot path. |
| Import isolation | The rule, checked by a test, that the model package never loads any GA code. | |
| Integral rod worth | The total reactivity a control rod removes when inserted to a given position. | |
| Internal version (step) | A model version on the developers' branch that brings in one approved change, with its own identifier, baseline and report. It is not released to users. | `2.0.0-dev.1` |
| Iteration cap | The largest number of iterations one eigenvalue solve may make. | 5000 |
| k-eff | The neutron multiplication of the whole core, with leakage. | |
| Kendall tau | A measure of how well two orderings of the same items agree: 1 is the same order, 0 no relation, −1 the reverse order. | 0.94 between the 1.0.0 and 2.0.0 orders of 300 loadings on the 240-assembly core. |
| Keys (random keys) | An encoding of a loading as a real vector, one number per candidate, for optimizers that search a continuous space. Sorting the keys decides which candidates are loaded and where. | A (P × 78) array for the 240-assembly core. |
| k-inf | The neutron multiplication of one assembly type in an infinite lattice, with no leakage. | |
| Krylov solver | An eigenvalue solver that builds its answer from a growing set of repeated operator products. | The batched Lanczos solver the developers timed. |
| Lattice calculation | A calculation of one fuel assembly with mirror boundaries, standing for an infinite array of identical assemblies. | R8, R9 |
| Library type | One fuel type of the fuel-type library. Its name says what it is: `E`, the enrichment in tenths of a percent, `G` and the Gd2O3 content in wt%. It enters a problem only as a chosen fresh type. | `E45G4`: 4.5 wt% U-235, 4 wt% Gd2O3. |
| Linear reactivity model | A model of fuel reactivity as a straight line in exposure, used to estimate cycle length. The model uses a two-mode form for fuel with gadolinium. | Equation 1 (Section 4.3). |
| Loading basis | The assembly dimensions on which the assembly loadings are derived: the active height and the number of fuel rods, in the data file's section `loading_basis`, with the uranium mass of `cycle.assembly_mass_tHM`. | 3.81 m, 92 rods, 180 kg of uranium. |
| Loading (loading pattern) | One arrangement of fuel bundles in the core: which candidate sits in each position. Not the same as an assembly loading, which is the U-235 or Gd2O3 of one fuel assembly per meter (see "Assembly loading"). | The data file's `reference_pattern`. |
| Load-time check | A check that runs once, when you build a model from a data file. | The JSON and missing-key checks. |
| Lock tolerance | The largest difference the regression lock accepts for one output. It is much tighter than the reproducibility limit. | 1 × 10⁻⁷ on k-eff. |
| Manual | The reference description of the model package `toybwr`, for any optimizer. | `docs/bwr-toy/manual/bwr-toy-manual.md` |
| Map | One loading at one depletion state and rod position, as one solve sees it. Also the two-dimensional array of node values, such as flux or power, that the solve gives for it. | The five maps of the 764-assembly core in the manual's Table 12-1. |
| Mesh refinement | Splitting each node into smaller ones to see how the answer changes as the mesh gets finer. | Halving the node size cuts the model's error to about a quarter. |
| MFLCPR | Maximum fraction of limiting CPR: the operating limit divided by the bundle's CPR, at the most limiting bundle. 1.0 means at the limit. | 0.874 in a sample core edit. |
| Migration area (M²) | The two-group counterpart of the diffusion area. It also counts the distance a neutron travels while slowing down. | 55 cm² for the IAEA benchmark fuel. |
| Model version | The version number of the model's code and physics, in MAJOR.MINOR.PATCH form. | `toybwr.MODEL_VERSION` gives `"2.2.0"`. |
| Nodal method | A solver that represents the flux shape inside each assembly-size node with polynomials or analytic functions, giving near-fine-mesh accuracy with one node per assembly. | NEM, ANM |
| Node | One cell of the diffusion calculation, with one flux value. The model uses one node per assembly. | |
| Node-average (bundle) power | The relative power of one assembly, averaged over the assembly. The model computes only this, not pin powers. | |
| Onion-skin depletion | The way a strong absorber such as gadolinia burns from the surface of the pellet inward, leaving a shrinking black core. | Why the burnout exposure depends mainly on how much gadolinia each rod holds. |
| Optimizer-neutral | Describing and building the model so that any search method can use it, with no GA terms or GA state. | |
| Package | A folder of Python code that you import by name. | `import toybwr` |
| Paired timing | Timing the old and new methods one right after the other, many times, alternating which goes first; the median of the ratios is reported. | |
| Part-length rod | A fuel rod shorter than the full active height, used in some 10x10 BWR assemblies. The model's loading basis treats every rod as full length. | GE14 and GNF2 have 14 part-length rods of 92. |
| pcm | One hundred-thousandth (0.00001) of k-eff. | 81 pcm is 0.00081 in k-eff. |
| Peak bundle power ratio (PBPR) | The peak bundle power over the counted states of the cycle, divided by the 9.0 MWt bundle power limit. Above 1 breaks the limit. | The result key `pbpr`. |
| Peaking allowance | A bundle power limit divided by the core-average bundle power. | 9.0 / 4.6 = 1.96. |
| Per-loading convergence | Each loading's solves stop on that loading's own convergence test, so its numbers do not depend on the rest of the batch. Not in version 2.0.0. | |
| Power iteration | A solve that repeats a flux update until the flux stops changing. | |
| Predictor-corrector depletion | Depleting each step with the mean of the power shapes at the start of the step and at a predicted end of the step. | The data key `control.pc`. |
| Pre-release identifier | A version such as `2.0.0-dev.1` that sorts before `2.0.0` and is marked as not final. | |
| Problem inventory | The candidates a built model offers: the data file's inventory on the default problem, or, with a choice of fresh types, the fresh candidates of each chosen type followed by the data file's burned candidates. | 78 candidates for one chosen type on the 240-assembly core; 1308 for `"all"`. |
| Project lead | The person who owns the model's goals and decides its open questions, for example how the flux error of the five maps of the manual's Table 12-1 is treated. The project's decision log records each decision. | The project lead accepted the measured flux errors of the five maps. |
| Provenance table | The manual's table that gives, for each key model input, its value, its source and how strong the evidence is. | "Where the model inputs come from" |
| Radial peaking factor (RPF) | The largest relative assembly power in the core. | The result key `rpf_max`. |
| Rank flip | Two loadings whose order under an objective changes when they are scored in a batch instead of alone. | |
| Rebinding (monkeypatching) | Assigning a new object to a name in a module, or to an entry of a table in a module, while a program runs. | `toybwr.model._SOLVERS["cheb-v0"] = my_wrapper` |
| Reference loading | The conventional starting loading stored in each data file: 40% fresh fuel in a checkerboard, burned fuel on the edge. | `python -m toybwr --reference` |
| Regression baseline | The stored outputs of one model version for a fixed set of loadings. Later runs are compared with it. | |
| Regression lock | The test that evaluates every stored loading again and compares each output with the regression baseline. It fails if any output differs by more than its tolerance. | |
| Relative assembly power | An assembly's power divided by the core-average assembly power. | 1.0 is an average assembly; an error of 0.036 is 3.6% of an average assembly's power. |
| Relative cost (cost index) | The fresh-fuel cost `cost_Musd` of a fuel type, read as an index for comparing types, not as a market price. It scales with enrichment through the front-end plus fabrication cost, and gadolinia adds no cost. | Every 4.5 wt% library type costs 1.39 M$. |
| Released data file | A data file whose content is exactly that of one of the data files shipped with the model version, whatever its name or folder. | `m.data_is_released` is `True`. |
| Repository root | The top folder of the repository, the one that holds `toybwr/`. Run every command from there. | |
| Reproducibility limit | The largest difference the model allows between a result and the released baseline for one output, for example on another installation. | 1 × 10⁻⁵ on k-eff. |
| Residual penalty | The small amount of k-inf a bundle loses for good because of the gadolinia, even after the gadolinia has burned out. | 0.0006 per wt% Gd2O3 in the library: about 0.005 at 8 wt%. |
| Richardson value | An estimate of the infinitely-fine-mesh answer, made by extrapolating from the answers on two meshes, one with nodes half the size of the other. | R(4, 8): from 4 × 4 and 8 × 8 nodes per assembly. |
| Rod group | One bladed control cell on the core diagonal, or two bladed cells that are mirror images across it. The rod search always inserts the cells of a group together. | 10 rod groups in the 240-assembly core. |
| Rod search | The search, at each depletion state, for the control-rod insertion that makes k-eff equal the critical value. | The result key `rod_x`. |
| Round-off level | Differences no larger than the regression lock's tolerance, the size of floating-point rounding. | |
| Selection part | The part `.types.<12 hex>` of the version identifier of a model built with a choice of fresh types. It names the set of chosen types, whatever their order. | `bwr-toy-2.2.0+data.ad4809074f80.types.0df3d3f8e58a` for `["E45G4"]` on the 240-assembly core. |
| Separative work (SWU) | The measure of the effort needed to enrich uranium; its cost is quoted per SWU. | A reference unit cost is 125 dollars per SWU (2017 dollars). |
| Shortfall | How far a loading's cycle length falls short of the 620 EFPD target; 0 if it reaches it. | The result key `shortfall`. |
| Shutdown margin (SDM) | How far below critical the cold core is with the highest-worth control rod stuck out, in Δk. | The limit is 0.01 Δk. |
| Single precision | Storing numbers with about 7 significant digits instead of about 16. Faster but less exact. | |
| Single-mode curve | A k-inf curve with no burnable-absorber rise, which only falls with exposure: `E_bo` = 0 and `k_peak` = `k0`. Every fuel type without gadolinia has one. | `E45G0` |
| Solve method | The numerical procedure that finds k-eff and the flux of the coarse-mesh problem. Changing it does not change the problem being solved. | Power iteration with Chebyshev acceleration. |
| Solver seam | The one method of the model through which every eigenvalue solve of an evaluation goes, so that a solve method can be replaced or wrapped in one place. It also counts the solves that stop at their iteration cap. | `ToyBWR._solve` (private). |
| Spearman rank correlation | A measure of how well two orderings of the same items agree: 1 is the same order, 0 no relation, −1 the reverse order. It is the correlation of the ranks. | 0.970 between the extrapolated and the resolved cycle lengths of the default problem on the 560-assembly core. |
| Speed-up | Old median time divided by new median time for the same batch on the same machine. | 1.5× means the new method takes two thirds of the time. |
| Stuck rod (symmetric set) | The control rod assumed stuck out in the shutdown margin. The model sticks one bladed cell of the quarter core, which stands for a mirror-symmetric set of blades in the full core. | One blade for the center cell, two for a cell on a symmetry plane, four for an interior cell. |
| Tails assay | The U-235 content left in the depleted uranium from enrichment. | The developers assume 0.25 wt% U-235 for the library cost (manual Appendix J.5). |
| Test suite | The set of automatic tests that comes with the repository. You run it with `pytest`. | `python -m pytest tests` |
| Top-10% overlap | The share of the best tenth of the items under one ordering that is also in the best tenth under another. | 26 of 30. |
| `toybwr` | The Python package that holds the toy BWR model, its data files, its tests and its command line, separate from the GA code. | `python -m toybwr --reference` |
| `ToyBWRInputError` | The class of every input error the model raises. It is a kind of `ValueError`, so code that catches `ValueError` also catches it. | `except ToyBWRInputError as e:` |
| Unchecked function | A function that does not check its inputs, because it runs many times in each evaluation. | `haling_shape` |
| Unconverged solve | A solve that reached the iteration cap while its result was still changing by more than its tolerance. | Counted in `n_solve_unconverged`. |
| Unrodded node | A node of a control cell without a blade. It is never rodded, hot or cold, and it is never part of the stuck rod. | 11 unrodded nodes in the base core's quarter. |
| User guide | The how-to document for the model, with code that runs. It is the one document that shows the GA code's way in. | `docs/bwr-toy/user-guide/bwr-toy-user-guide.md` |
| Verdict | How well published sources back a model input: Supports, Roughly supports or Does not support. | The hot diffusion coefficient: Roughly supports. |
| Version identifier (version stamp) | A short text string that names the model version and the content of the data file behind a result, with `.types.` and 12 characters for a choice of fresh types, `.local` for a data file that is not released and `.modified` for settings changed after the model was built. | `bwr-toy-2.2.0+data.<12 hex>` |
| Void fraction | The share of the coolant volume that is steam. | The hot k-inf curves are for about 45% void. |
| Warm start | Beginning a solve from an earlier flux instead of a flat guess. | |
| Wrapper | A function that you put in place of another one. It does something extra, such as counting its calls, and then calls the original function and returns its result unchanged. | A function that counts the model's eigenvalue solves. |

# Appendix J. Fuel-Type Library

## J.1 What This Appendix Covers

The purpose of this appendix is to describe the fuel-type library: the 40 fuel types that each data file holds besides types A and B, the k-inf curve of every type, the values of every type, the basis for how the developers derived the curves, and the assembly loadings of every fuel type (Appendix J.7).  The main body of this document uses types A and B as its examples, and everything it says about them holds unchanged.  A **fuel-type library** (i.e., the library) is the set of 40 fuel types, 4.2 to 4.9 wt% U-235 in steps of 0.1 wt%, each without gadolinia or with 2, 4, 6 or 8 wt% Gd2O3 in each of 12 gadolinia rods.  A **gadolinia rod** (i.e., Gd rod) is a fuel rod that holds gadolinium oxide (Gd2O3) as a burnable absorber, and **wt% Gd2O3** is the weight percent of Gd2O3 in the fuel of each Gd rod.  A library type is never loaded unless a user chooses it as a fresh fuel type of a problem (Section 8.1).  Without such a choice, the model is the **default problem**: the data file's own inventory, with the fresh types A and B.

**A choice that holds a library type.**  When a user's choice of fresh types holds at least one library type, the model depletes over 11 steps instead of the data file's 7 (Section 4.6), so cycles up to 1076.09 EFPD instead of 684.78 EFPD end inside the window rather than being extrapolated past it (Section 4.7).  The default problem and a choice of A and B only keep 7 steps and their results.  With the choice `"all"`, loading patterns made from random keys load nearly all fresh fuel: the median is 58 of 60 positions on the base core, 135 of 140 on the 560-assembly core and 184 of 191 on the 764-assembly core.  Such cores are still above the target k-eff at the end of the 11-step window, so every one of their cycle lengths is extrapolated past it, and `L_extrapolated` is `True`.  The cycle lengths differ from one loading pattern to the next, but a cycle length that reaches far past the window says that a loading pattern is very reactive, not how long its cycle is.  Such loading patterns are packed with fresh gadolinia fuel, like random keys with a choice of A and B only, so a similarly coarse ordering should be expected on the larger cores; the developers did not measure it for this choice (Section 4.7).  The model does not limit the number of fresh bundles.  Therefore, whatever generates the loading patterns must control the number of fresh bundles.  The window stops at 11 steps because the load-time check that k-inf stays above 0 over a cycle (Section 8.7) fails from 13 steps on every problem, the default problem included: burned type B bundles near 37 GWd/t reach a hot k-inf of −0.02 at 13 steps, against 0.12 at 11 steps.

## J.2 Names, Descriptors and the Data File

Each of the three data files holds the same 42 fuel types with the same values: A, B and the 40 library types.  Each library type has a short name of the form `E<ee>G<g>`, where `<ee>` is the enrichment in tenths of a percent and `<g>` is the Gd2O3 content in wt%.  For example, `E45G4` is 4.5 wt% U-235 with 4 wt% Gd2O3 in each of 12 Gd rods, and `E45G0` is 4.5 wt% U-235 without gadolinia.  The names sort by enrichment and then by gadolinia, and they sort after A and B, so A and B keep the fuel-type indices 0 and 1 in every problem that holds them.

Every fuel-type record carries the same keys.  Besides the curve values of Section 4.3 and the cost, each record holds:

- `label`, a description in words.  A library type with gadolinia has a label of the form "4.5 wt% U-235, 12 Gd rods at 4 wt% Gd2O3", and one without gadolinia a label of the form "4.5 wt% U-235, no Gd".  The labels of A and B are unchanged.
- `library`, `true` for a library type and `false` for A and B.
- three **descriptors**, the numeric keys that say what a fuel type is made of: `enrichment_wt_pct` (the U-235 enrichment, wt%), `gd2o3_wt_pct` (the Gd2O3 content, wt% in each Gd rod, 0 for a type without gadolinia) and `n_gd_rods` (the number of Gd rods per assembly, 0 or 12 for a library type, 8 for A and 5 for B).

**The Gd2O3 content of A and B.**  Types A and B state their Gd2O3 content: 5.0 wt% in each of 8 Gd rods for A, and 3.75 wt% in each of 5 Gd rods for B.  No source states it, so the values follow from the library's burnout rule, 2.4 GWd/t of burnout exposure per wt% Gd2O3 (Table J-2): A burns out at 12 GWd/t and B at 9 GWd/t, which gives 5.0 and 3.75 wt%.  The project lead chose these values so that A and B have assembly loadings on the same basis as the library (Appendix J.7).  They change no curve, cost or label.  In version 2.1.0, `gd2o3_wt_pct` was JSON `null` ("not stated") for A and B.  A data file of that version still loads, and a reader of such a file must treat `null` as unknown: an equality test against a number is safe, because `null` never equals a number, but an ordering comparison (less than, greater than) needs a test for `null` first.

The model does not use the descriptors in any calculation, except to check the assembly loadings (Appendix J.7).  They describe each type, they let a program outside the model select types from the data file alone, and the load-time checks hold them consistent with the curve values (Section 8.7).

**The `about` text.**  Each data file's `about` text reads, apart from the core size: "Made-up toy BWR data, 240-assembly core (quarter core, mirror symmetry).  Not a real plant.  Units in keys.  Hot lattice k-inf curves are for about 45% void, rods out.  Fuel types A and B carry gadolinium and are the default fresh types.  The 40 types marked library are 4.2 to 4.9 wt% U-235 with 0, 2, 4, 6 or 8 wt% Gd2O3 in each of 12 gadolinia rods.  Sources for every input: see the manual, 'Where the model inputs come from'.  Each fuel type also gives its assembly loadings, U-235 and Gd2O3 in kg per metre of active height (u235_kg_per_m, gd2o3_kg_per_m), on the basis in loading_basis with the uranium mass of cycle.assembly_mass_tHM."  The `about` text is outside the data hash (Section 8.6).

## J.3 The Curves

Each library type has the same two-mode k-inf curve as types A and B (Equation 1): hot k-inf at about 45% void with the control rods out.  With gadolinia, k-inf rises in a straight line from its beginning-of-life value $k_0$ to a peak $k_{peak}$ at the burnout exposure $E_{bo}$, then falls with slope $b$.  The cold k-inf follows Equation 2, with the cold swing $s_0$ = 0.03 and $s_1$ = 0.0003 per GWd/t for every type.

**The single-mode rule.**  A type without gadolinia has a **single-mode curve** (i.e., a k-inf curve with no burnable-absorber rise, which only falls with exposure): $E_{bo} = 0$ and $k_{peak} = k_0$ exactly, and Equation 1 reduces to the single line $k_\infty^{hot} = k_0 - bE$.  The data file holds the same number in both keys.  If the two values differed, the curve would jump at zero exposure, so the model refuses such a file (Section 8.7).  In the same way, a type with gadolinia must have $E_{bo} > 0$ and $k_{peak} > k_0$, a burnable-absorber rise.

Figures J-1 to J-8 show the hot k-inf curves of the library, one figure per enrichment.  In each figure, the five types share one post-burnout line, less a small residual that grows with the Gd2O3 content (Section J.5).  More gadolinia gives a lower start, a later burnout and a lower peak.

![](figures/fig-library-e42.png){width=80%}

**Figure J-1.**  Hot k-inf (about 45% void, rods out) of the five library types at 4.2 wt% U-235: E42G0 (no gadolinia, a single falling line) and E42G2, E42G4, E42G6 and E42G8 (12 Gd rods at 2, 4, 6 and 8 wt% Gd2O3), against exposure from 0 to 60 GWd/t.

![](figures/fig-library-e43.png){width=80%}

**Figure J-2.**  Hot k-inf (about 45% void, rods out) of the five library types at 4.3 wt% U-235: E43G0 (no gadolinia) and E43G2 to E43G8 (12 Gd rods at 2, 4, 6 and 8 wt% Gd2O3).

![](figures/fig-library-e44.png){width=80%}

**Figure J-3.**  Hot k-inf (about 45% void, rods out) of the five library types at 4.4 wt% U-235: E44G0 (no gadolinia) and E44G2 to E44G8 (12 Gd rods at 2, 4, 6 and 8 wt% Gd2O3).

![](figures/fig-library-e45.png){width=80%}

**Figure J-4.**  Hot k-inf (about 45% void, rods out) of the five library types at 4.5 wt% U-235: E45G0 (no gadolinia) and E45G2 to E45G8 (12 Gd rods at 2, 4, 6 and 8 wt% Gd2O3).

![](figures/fig-library-e46.png){width=80%}

**Figure J-5.**  Hot k-inf (about 45% void, rods out) of the five library types at 4.6 wt% U-235: E46G0 (no gadolinia) and E46G2 to E46G8 (12 Gd rods at 2, 4, 6 and 8 wt% Gd2O3).

![](figures/fig-library-e47.png){width=80%}

**Figure J-6.**  Hot k-inf (about 45% void, rods out) of the five library types at 4.7 wt% U-235: E47G0 (no gadolinia) and E47G2 to E47G8 (12 Gd rods at 2, 4, 6 and 8 wt% Gd2O3).

![](figures/fig-library-e48.png){width=80%}

**Figure J-7.**  Hot k-inf (about 45% void, rods out) of the five library types at 4.8 wt% U-235: E48G0 (no gadolinia) and E48G2 to E48G8 (12 Gd rods at 2, 4, 6 and 8 wt% Gd2O3).

![](figures/fig-library-e49.png){width=80%}

**Figure J-8.**  Hot k-inf (about 45% void, rods out) of the five library types at 4.9 wt% U-235: E49G0 (no gadolinia) and E49G2 to E49G8 (12 Gd rods at 2, 4, 6 and 8 wt% Gd2O3).

## J.4 Values of Every Fuel Type

Table J-1 gives the values of all 42 fuel types, as the data files hold them.  Types A and B are listed first for comparison; they are not library types, and their Gd2O3 content follows from the library's burnout rule (Section J.2).  Table J-4 gives the assembly loadings of every type (Appendix J.7).  $s_0$ and $s_1$ are the data keys `cold_swing0` and `cold_swing_slope`, and the cost is the data key `cost_Musd`.

Table: **Table J-1.**  Descriptors and curve values of the 42 fuel types (hot, about 45% void, rods out).

| Name | `library` | Enrichment (wt% U-235) | Gd2O3 (wt% per Gd rod) | Gd rods | $k_0$ | $E_{bo}$ (GWd/t) | $k_{peak}$ | $b$ (per GWd/t) | $s_0$ | $s_1$ (per GWd/t) | Cost (M\$) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A | false | 4.2 | 5.0 | 8 | 1.04 | 12 | 1.21 | 0.009 | 0.03 | 0.0003 | 1.3 |
| B | false | 3.6 | 3.75 | 5 | 1.07 | 9 | 1.17 | 0.0095 | 0.03 | 0.0003 | 1.1 |
| E42G0 | true | 4.2 | 0 | 0 | 1.318 | 0 | 1.318 | 0.009 | 0.03 | 0.0003 | 1.3 |
| E42G2 | true | 4.2 | 2 | 12 | 1.014 | 4.8 | 1.2736 | 0.009 | 0.03 | 0.0003 | 1.3 |
| E42G4 | true | 4.2 | 4 | 12 | 1.01 | 9.6 | 1.2292 | 0.009 | 0.03 | 0.0003 | 1.3 |
| E42G6 | true | 4.2 | 6 | 12 | 1.006 | 14.4 | 1.1848 | 0.009 | 0.03 | 0.0003 | 1.3 |
| E42G8 | true | 4.2 | 8 | 12 | 1.002 | 19.2 | 1.1404 | 0.009 | 0.03 | 0.0003 | 1.3 |
| E43G0 | true | 4.3 | 0 | 0 | 1.323 | 0 | 1.323 | 0.00893 | 0.03 | 0.0003 | 1.33 |
| E43G2 | true | 4.3 | 2 | 12 | 1.019 | 4.8 | 1.279 | 0.00893 | 0.03 | 0.0003 | 1.33 |
| E43G4 | true | 4.3 | 4 | 12 | 1.015 | 9.6 | 1.2349 | 0.00893 | 0.03 | 0.0003 | 1.33 |
| E43G6 | true | 4.3 | 6 | 12 | 1.011 | 14.4 | 1.1909 | 0.00893 | 0.03 | 0.0003 | 1.33 |
| E43G8 | true | 4.3 | 8 | 12 | 1.007 | 19.2 | 1.1468 | 0.00893 | 0.03 | 0.0003 | 1.33 |
| E44G0 | true | 4.4 | 0 | 0 | 1.328 | 0 | 1.328 | 0.00885 | 0.03 | 0.0003 | 1.36 |
| E44G2 | true | 4.4 | 2 | 12 | 1.024 | 4.8 | 1.2843 | 0.00885 | 0.03 | 0.0003 | 1.36 |
| E44G4 | true | 4.4 | 4 | 12 | 1.02 | 9.6 | 1.2406 | 0.00885 | 0.03 | 0.0003 | 1.36 |
| E44G6 | true | 4.4 | 6 | 12 | 1.016 | 14.4 | 1.1969 | 0.00885 | 0.03 | 0.0003 | 1.36 |
| E44G8 | true | 4.4 | 8 | 12 | 1.012 | 19.2 | 1.1532 | 0.00885 | 0.03 | 0.0003 | 1.36 |
| E45G0 | true | 4.5 | 0 | 0 | 1.333 | 0 | 1.333 | 0.00879 | 0.03 | 0.0003 | 1.39 |
| E45G2 | true | 4.5 | 2 | 12 | 1.029 | 4.8 | 1.2896 | 0.00879 | 0.03 | 0.0003 | 1.39 |
| E45G4 | true | 4.5 | 4 | 12 | 1.025 | 9.6 | 1.2463 | 0.00879 | 0.03 | 0.0003 | 1.39 |
| E45G6 | true | 4.5 | 6 | 12 | 1.021 | 14.4 | 1.2029 | 0.00879 | 0.03 | 0.0003 | 1.39 |
| E45G8 | true | 4.5 | 8 | 12 | 1.017 | 19.2 | 1.1595 | 0.00879 | 0.03 | 0.0003 | 1.39 |
| E46G0 | true | 4.6 | 0 | 0 | 1.338 | 0 | 1.338 | 0.00872 | 0.03 | 0.0003 | 1.42 |
| E46G2 | true | 4.6 | 2 | 12 | 1.034 | 4.8 | 1.295 | 0.00872 | 0.03 | 0.0003 | 1.42 |
| E46G4 | true | 4.6 | 4 | 12 | 1.03 | 9.6 | 1.2519 | 0.00872 | 0.03 | 0.0003 | 1.42 |
| E46G6 | true | 4.6 | 6 | 12 | 1.026 | 14.4 | 1.2089 | 0.00872 | 0.03 | 0.0003 | 1.42 |
| E46G8 | true | 4.6 | 8 | 12 | 1.022 | 19.2 | 1.1658 | 0.00872 | 0.03 | 0.0003 | 1.42 |
| E47G0 | true | 4.7 | 0 | 0 | 1.343 | 0 | 1.343 | 0.00865 | 0.03 | 0.0003 | 1.45 |
| E47G2 | true | 4.7 | 2 | 12 | 1.039 | 4.8 | 1.3003 | 0.00865 | 0.03 | 0.0003 | 1.45 |
| E47G4 | true | 4.7 | 4 | 12 | 1.035 | 9.6 | 1.2575 | 0.00865 | 0.03 | 0.0003 | 1.45 |
| E47G6 | true | 4.7 | 6 | 12 | 1.031 | 14.4 | 1.2148 | 0.00865 | 0.03 | 0.0003 | 1.45 |
| E47G8 | true | 4.7 | 8 | 12 | 1.027 | 19.2 | 1.1721 | 0.00865 | 0.03 | 0.0003 | 1.45 |
| E48G0 | true | 4.8 | 0 | 0 | 1.348 | 0 | 1.348 | 0.00859 | 0.03 | 0.0003 | 1.48 |
| E48G2 | true | 4.8 | 2 | 12 | 1.044 | 4.8 | 1.3056 | 0.00859 | 0.03 | 0.0003 | 1.48 |
| E48G4 | true | 4.8 | 4 | 12 | 1.04 | 9.6 | 1.2631 | 0.00859 | 0.03 | 0.0003 | 1.48 |
| E48G6 | true | 4.8 | 6 | 12 | 1.036 | 14.4 | 1.2207 | 0.00859 | 0.03 | 0.0003 | 1.48 |
| E48G8 | true | 4.8 | 8 | 12 | 1.032 | 19.2 | 1.1783 | 0.00859 | 0.03 | 0.0003 | 1.48 |
| E49G0 | true | 4.9 | 0 | 0 | 1.353 | 0 | 1.353 | 0.00853 | 0.03 | 0.0003 | 1.51 |
| E49G2 | true | 4.9 | 2 | 12 | 1.049 | 4.8 | 1.3109 | 0.00853 | 0.03 | 0.0003 | 1.51 |
| E49G4 | true | 4.9 | 4 | 12 | 1.045 | 9.6 | 1.2687 | 0.00853 | 0.03 | 0.0003 | 1.51 |
| E49G6 | true | 4.9 | 6 | 12 | 1.041 | 14.4 | 1.2266 | 0.00853 | 0.03 | 0.0003 | 1.51 |
| E49G8 | true | 4.9 | 8 | 12 | 1.037 | 19.2 | 1.1845 | 0.00853 | 0.03 | 0.0003 | 1.51 |

The values of $k_0$ for the 32 types with gadolinia lie from 1.002 (E42G8) to 1.049 (E49G2), and $E_{bo}$ lies from 4.8 to 19.2 GWd/t.  Every type of one enrichment has the same cost (Section J.6).

## J.5 How the Curves Were Derived

All values of the library are assumed.  The developers derived them from a few rules, set out below, anchored on fuel type A (4.2 wt% U-235).  A calculation notebook of the developers applies the rules, writes the values into the three data files and checks that the files hold exactly its output.  This section first states what the published sources show and then what the developers assumed.  The evidence grades follow Section 5: strong, moderate or weak; "assumed, no published source found" marks a value that no source gives.

**What the published sources show.**

- Gadolinia lowers a fresh bundle's k-inf.  Reactivity then rises to a single peak, below about 20 GWd/t in modern designs, and afterwards follows the curve of the same fuel without gadolinia (Reference J1).
- A lighter gadolinia loading peaks earlier and higher; a heavier loading peaks later and lower (Reference J1).  In Reference J1, a heavier loading means more gadolinia rods at a higher gadolinia concentration; the source does not separate the two.
- Gadolinia burns from the outside of the pellet inward (Reference J2).  This is why the burnout exposure depends mainly on how much gadolinia each rod holds, and the drop in fresh-fuel k-inf depends mainly on how many rods there are.  That reading is the developers' own, not a statement of the sources.
- In one study of PWR assemblies, the reactivity with gadolinia was always lower than without, by up to about 0.5% Δk, more so at higher gadolinia loadings, throughout burnup (Reference J3).  The developers found no BWR source for the size of this residual.  Evidence grade: weak to moderate (one PWR report).
- Modern 10x10 assemblies carry about 12 to 14 gadolinia rods (Reference J4).  Design studies use about 3 to 8 wt% Gd2O3 (Reference J5); a criticality scoping study steps the loading through 2, 4, 6 and 8 wt% (Reference J6), with the unit printed as "wt % Gd".  Gd2O3 is typically kept to about 10 wt% or less (Reference J2).  The library's 12 rods is therefore typical.  Its 4 to 8 wt% types lie inside the design-study range; its 2 wt% types are lighter than any published design loading the developers found.
- Lattice optimization studies for higher-enrichment fuel (5 to 10 wt% U-235) from one laboratory keep lattices whose beginning-of-cycle (BOC) k-inf is between about 1.03 and 1.05 (Reference J5).  The same body of work also uses other targets: 1.05 to 1.15 for the first cycle (Reference J5), and about 1.1 at BOC (Reference J9).  Evidence grade: weak to moderate as a reference for this library, whose enrichments are lower.
- Xenon settles within about 2 days and samarium within about 20 days of operation (Reference J7).  At the model's bundle power, that is less than 0.6 GWd/t, inside the first depletion step.
- Fresh-fuel cost follows the uranium feed, the conversion, the separative work and the fabrication.  Reference unit costs are \$86/kgU, \$13/kgU, \$125/SWU and \$400/kgU (2017 dollars) (Reference J8).

**What the developers assumed.**  Table J-2 gives each rule, with $e$ the enrichment in wt% U-235 and $w$ the Gd2O3 content in wt%.  No published source gives these values.

Table: **Table J-2.**  The rules that give the library values.

| Quantity | Rule | Basis | Evidence | Range and grade |
|---|---|---|---|---|
| k-inf of fuel without gadolinia, $k_{U0}(e)$ | $1.318 + 0.05\,(e - 4.2)$; 1.318 is type A's post-burnout line at zero exposure ($1.21 + 0.009 \times 12.0$) | k-inf rises with enrichment by about 0.05 per wt% U-235.  This is the developers' estimate from simple reactor physics. | Assumed, no published source found | Coefficient 0.05 per wt% U-235: range 0.04 to 0.06; weak (estimated) |
| Post-burnout slope $b(e)$ | $0.009\,(4.2/e)^{0.35}$ per GWd/t | The slope falls slightly as enrichment rises.  It is fitted through types A and B. | Assumed, no published source found | Exponent 0.35: range 0 to 0.5; weak, the exponent assumed |
| Beginning-of-life k-inf $k_0$ | $k_{U0}(e)$ without gadolinia; $k_{U0}(e) - 0.30 - 0.002\,w$ with gadolinia | Twelve gadolinia rods lower fresh-fuel k-inf by about 0.30, plus a further 0.002 per wt% Gd2O3.  In particular, no published source gives how $k_0$ changes with the concentration at a fixed number of rods. | Assumed, no published source found, for both values | Hold-down 0.30: range 0.27 to 0.33; assumed.  Further term $-0.002\,w$: range 0 to −0.005 per wt% Gd2O3; assumed |
| Burnout exposure $E_{bo}$ | $2.4\,w$ GWd/t (0 without gadolinia) | Proportional to the Gd2O3 concentration.  This value is consistent with published peaks of about 10 to 14 GWd/t in 10x10 designs (References J4, J9 and J10).  Only Reference J10 states the loading with the peak: 12 rods at 5 wt% Gd2O3. | Assumed; consistent with References J4, J9 and J10 | 2.4 GWd/t per wt% Gd2O3: range 1.8 to 2.9 (below 2.5 keeps the 8 wt% types below 20 GWd/t; 2.5 gives exactly 20.0); weak |
| Peak k-inf $k_{peak}$ | $k_{U0}(e) - b(e)\,E_{bo} - 0.0006\,w$ with gadolinia; $k_0$ without | The peak lies on the post-burnout line, less a residual penalty of up to about 0.005 at 8 wt%. | Assumed, no published source found, for the linear form; the size is guided by Reference J3 | Residual penalty 0.0006 per wt% Gd2O3: range 0 to 0.001; weak to moderate for the size (one PWR report, Reference J3), weak for the form |
| Cold swing $s_0$, $s_1$ | 0.03 and 0.0003 per GWd/t for every type | The values of types A and B.  Published fresh-fuel values for two older lattices are larger, about 0.05 to 0.06 (Reference J12).  The developers kept the A and B values so that all types are treated alike.  The difference matters only for the shutdown margin. | Assumed, no published source found | No range given; assumed |
| Cost `cost_Musd` | $1.3 \times C(e)/C(4.2) + G$, with $C(e)$ the front-end plus fabrication cost at enrichment $e$, and $G = 0$ | Type A's cost, 1.3 M\$, scaled by the ratio of the front-end plus fabrication cost at each enrichment to that at 4.2 wt% (unit costs of Reference J8).  Gadolinia adds no cost. | Unit costs: Reference J8; the scaling and $G = 0$: assumed, no published source found | Cost scaling $C$: follows from the unit costs of Reference J8 (see "The cost basis" below), no range given; moderate.  $G$: range 0 to 0.01 M\$; assumed |

The library uses the central values; the last column gives the range the developers consider for each coefficient and its evidence grade.  The values are rounded after the rules are applied.  With these rules, $k_0$ of the 32 gadolinia types is 1.002 to 1.049, and 19 of them are below 1.03.  The library therefore sits near the low end of, or below, the published BOC targets (References J5 and J9), which are for higher-enrichment lattices.

**The cost basis.**  $C(e)$ is the front-end plus fabrication cost of 1 kg of uranium enriched to $e$ wt% U-235, in 2017 dollars per kgU, from the unit costs of Reference J8:

$$
C(e) = F(e)\,(86 + 13) + S(e) \times 125 + 400
$$

- $F(e)$ is the feed: the kilograms of natural uranium needed for 1 kg of product, $F(e) = (e - 0.25)/(0.711 - 0.25)$, with $e$ in wt% U-235.  Here 0.711 wt% is the U-235 content of natural uranium, and 0.25 wt% is the tails assay, the U-235 content left in the depleted uranium.  The tails assay of 0.25 wt% is the developers' assumption.
- $S(e)$ is the separative work per kg of product, in SWU: $S(e) = V(x_p) + (F - 1)\,V(x_t) - F\,V(x_f)$, with the value function $V(x) = (2x - 1)\ln\big(x/(1 - x)\big)$.  This is the standard value-function form.  In $V$, each assay is a mass fraction, not a percentage: $x_p = e/100$ for the product, $x_t = 0.0025$ for the tails and $x_f = 0.00711$ for natural uranium.
- A bundle holds 180 kgU (0.18 tHM), so the cost per bundle is $180\,C(e)$.

Table J-3 gives the developers' values at four enrichments.

Table: **Table J-3.**  Feed, separative work and front-end plus fabrication cost at four enrichments.

| Enrichment (wt% U-235) | Feed (kgU per kgU of product) | Separative work (SWU per kgU) | $C(e)$ (\$/kgU) | $C(e)$ per bundle (M\$) |
|---|---|---|---|---|
| 3.6 (type B) | 7.267 | 5.014 | 1746.1 | 0.3143 |
| 4.2 (type A) | 8.568 | 6.246 | 2029.0 | 0.3652 |
| 4.5 | 9.219 | 6.871 | 2171.6 | 0.3909 |
| 4.9 | 10.087 | 7.712 | 2362.6 | 0.4253 |

The ratio $C(3.6)/C(4.2)$ is 0.861; the model's ratio of type B's cost to type A's, 1.1/1.3, is 0.846.  The rule gives 1.119 M\$ at 3.6 wt% and 1.514 M\$ at 4.9 wt%.  The other library enrichments (4.3, 4.4, 4.6, 4.7 and 4.8 wt%) follow from the same formulas.

**The single line for fuel without gadolinia.**  For fuel without gadolinia, $k_0$ is the value after xenon and samarium have settled.  A single straight line in k-inf then stays within about 0.02 of a straight line in reactivity, the standard linear reactivity model (Reference J11), over 0 to 40 GWd/t.  The 0.02 is the developers' own calculation.

**The range of exposures over which the curves are used.**  The basis above states the accuracy of the linear-reactivity description over 0 to 40 GWd/t.  However, nodal exposures in a cycle pass 40 GWd/t on every problem, because burned bundles start near 37 GWd/t: they reach 52 to 65 GWd/t with the 7-step window, the default problems included, and 58 to 68 GWd/t with the 11-step window of a choice that holds a library type.  Therefore, the late part of each cycle, and more of it on a choice with a library type, rests on the curves beyond their stated accuracy range.  k-inf stays positive there: the lowest nodal hot k-inf reached is 0.42.  Figures J-1 to J-8 show the curves to 60 GWd/t, and the developers checked that k-inf stays positive from 0 to 120 GWd/t.  This is a property of the toy model's curves, not a check that the model makes.

**What the library is not.**  In design studies, the gadolinia loading rises with enrichment to hold reactivity down early in the cycle (Reference J5).  In the library the rod count is fixed, so fresh-fuel k-inf rises with enrichment.  Types A and B (8 and 5 rods) are not members of the library family.

## J.6 Types A and B, the Gadolinia Trend and the Cost

**How A and B relate to the library.**  Type A has 8 Gd rods and the library types 12, so no library type equals A, although the rules are anchored on A's post-burnout line, slope and cost.  Type B, at 3.6 wt% U-235, lies outside the library's range of 4.2 to 4.9 wt%.  The library continues neither type exactly.  At 3.6 wt%, the rules give a post-burnout line of $1.2880 - 0.00950\,E$, while B's own line is $1.2555 - 0.00950\,E$, so the rule line lies 0.0325 above B's at every exposure.  The rule cost at 3.6 wt% is 1.119 M\$, against B's 1.1 M\$.

**The gadolinia trend.**  At the same enrichment, more gadolinia gives a later and lower peak (Reference J1), and the library follows that trend (Figures J-1 to J-8).  Types A and B differ in enrichment as well as in gadolinia, so they do not show this trend directly: A reaches the higher peak because of its higher enrichment (4.2 against 3.6 wt% U-235).

**The cost.**  `cost_Musd` is an assumed relative cost, scaled with enrichment through the front-end plus fabrication cost.  Its absolute level is not a market price: the model's costs are about 3.6 times the reference front-end plus fabrication cost (Reference J8), so they are best read as a relative cost index.  The scaling reproduces type B's cost within 2%.  The model does not price gadolinia (G = 0, assumed, no published source found).  Types of the same enrichment have the same cost.

## J.7 Assembly Loadings

The purpose of this section is to give the assembly loadings of every fuel type, the basis and formulas from which they follow, and the check that holds them to the fuel-type descriptions.  An **assembly loading** is the mass of U-235, or of Gd2O3, in one fuel assembly per meter of active fuel height, in kg/m.  The **active fuel height** (i.e., active height) is the length of a fuel rod that holds fuel, without the end plugs and the plenum.  Each fuel-type record carries two loadings, `u235_kg_per_m` and `gd2o3_kg_per_m` (0 for a type without gadolinia), and the data file states the **loading basis**, the assembly dimensions on which the loadings are derived, in its section `loading_basis`.  The loadings let an optimizer describe fresh fuel by what it holds rather than by its name.  No calculation of the model reads them, so they change no result.

**The basis.**  The loadings are computed for one assembly with:

- 180 kg of uranium, the existing `cycle.assembly_mass_tHM` (0.18 tHM), which also converts exposure to EFPD (Equation 11).  The section `loading_basis` does not repeat it, so the two can never disagree;
- an active height $H$ of 3.81 m (150 in), `loading_basis.active_height_m`: the full-length active fuel length of the GE14 10x10 assembly (Reference J13, Table 21: 381 cm) and of typical BWR/4-6 assemblies (Reference J15, Table 2-1: 3810 mm, vendor information);
- $N$ = 92 fuel rods, `loading_basis.n_fuel_rods`: the rod count of the published 10x10 designs with two water rods, GE14 and GNF2 (Reference J13, Table 21; References J14 and J15, vendor information);
- the same uranium mass in every rod; and
- a gadolinia rod that adds Gd2O3 at its stated wt% of the rod's oxide, at the type's enrichment.

The evidence grade of the height and of the rod count is moderate: one national-laboratory report, with consistent vendor reports.

**A stated simplification: all 92 rods are treated as full length.**  The published 92-rod 10x10 designs, GE14 and GNF2, have 78 full-length and 14 part-length rods (Reference J13, sec. 2.2.1.1; References J14 to J16).  The model treats all 92 rods as full length.  If the gadolinia rods of such an assembly are full length, the assembly holds about 7% more Gd2O3 per meter than the basis gives (for type A, about 0.263 against 0.2453 kg/m).  The developers found no public source that says whether those gadolinia rods are full length.  The U-235 loading does not depend on the rod count, because every rod holds the same uranium (Equation J-5).

**The formulas.**  With $e$ the enrichment in wt% U-235, $w$ the Gd2O3 content in wt% of a gadolinia rod's oxide, $n_{gd}$ the number of gadolinia rods, $M_U$ = 180 kg the uranium mass of one assembly, $H$ the active height and $N$ the number of fuel rods, the model computes, in double precision and in this order:

$$
A_U(e) = \left[\frac{e/100}{235.0439299} + \frac{1 - e/100}{238.0507882}\right]^{-1}\ \text{g/mol}
\tag{J-1}
$$

$$
m_U = \frac{M_U}{N}
\tag{J-2}
$$

$$
m_{UO_2} = m_U\,\frac{A_U(e) + 2 \times 15.999}{A_U(e)}
\tag{J-3}
$$

$$
m_{Gd} = m_{UO_2}\,\frac{w}{100 - w}
\tag{J-4}
$$

$$
u_{235} = \frac{(e/100)\,M_U}{H}, \qquad g = \frac{n_{gd}\,m_{Gd}}{H}
\tag{J-5}
$$

Equation J-1 is the molar mass of uranium at enrichment $e$, with U-234 neglected; Equation J-2 is the uranium per rod, Equation J-3 the UO2 per rod, and Equation J-4 the Gd2O3 per gadolinia rod ($w$ = 0 gives 0).  Equation J-5 gives the two loadings, `u235_kg_per_m` ($u_{235}$) and `gd2o3_kg_per_m` ($g$), in kg/m.  The data file stores each loading rounded to six decimals.  The molar mass follows the enrichment, because the ratio of UO2 to uranium in Equation J-3 changes by about 2 × 10⁻⁵ of its value between 3.6 and 4.9 wt% U-235, which moves the largest Gd2O3 loading by about 1 × 10⁻⁵ kg/m, ten times the tolerance of the check below.

**The molar masses.**  The U-235 and U-238 masses, 235.0439299 and 238.0507882 g/mol, are those of the 2003 atomic mass evaluation, AME2003 (Reference J17), rounded to seven decimals.  The later evaluation AME2020 (Reference J18) differs by at most 1.8 × 10⁻⁶ g/mol, and no stored loading changes with it: the largest unrounded difference is 3.9 × 10⁻¹⁰ kg/m, against the rounding step of 1 × 10⁻⁶ kg/m.  The oxygen mass, 15.999 g/mol, is the IUPAC conventional atomic weight of oxygen (Reference J19, Table 3); the 2021 IUPAC report gives the same value as the abridged standard atomic weight, which replaces the conventional one (Reference J20).  The evidence grade of the molar masses is moderate.

**A worked example: type A.**  Type A has $e$ = 4.2, $w$ = 5.0 and $n_{gd}$ = 8.  Equation J-1 gives $A_U$ = 237.9230 g/mol, Equation J-2 gives $m_U$ = 180/92 = 1.956522 kg, Equation J-3 gives $m_{UO_2}$ = 2.219652 kg, and Equation J-4 gives $m_{Gd}$ = 2.219652 × 5.0/95.0 = 0.116824 kg.  Therefore, `gd2o3_kg_per_m` = 8 × 0.116824 / 3.81 = 0.245299 kg/m, and `u235_kg_per_m` = 0.042 × 180 / 3.81 = 1.984252 kg/m.

**The loadings of every fuel type.**  Table J-4 gives the loadings of all 42 fuel types, as the data files hold them; the three data files hold the same values.  The U-235 loading lies from 1.700787 kg/m (B) to 2.314961 kg/m (the 4.9 wt% types), and every type of one enrichment has the same U-235 loading.  The Gd2O3 loading lies from 0 to 0.607922 kg/m (E49G8).

Table: **Table J-4.**  Assembly loadings of the 42 fuel types, per meter of active height of one assembly.

| Type | Enrichment (wt% U-235) | Gd2O3 (wt% per Gd rod) | Gd rods | U-235 (kg/m) | Gd2O3 (kg/m) |
|---|---|---|---|---|---|
| A | 4.2 | 5.0 | 8 | 1.984252 | 0.245299 |
| B | 3.6 | 3.75 | 5 | 1.700787 | 0.113490 |
| E42G0 | 4.2 | 0 | 0 | 1.984252 | 0.000000 |
| E42G2 | 4.2 | 2 | 12 | 1.984252 | 0.142674 |
| E42G4 | 4.2 | 4 | 12 | 1.984252 | 0.291293 |
| E42G6 | 4.2 | 6 | 12 | 1.984252 | 0.446236 |
| E42G8 | 4.2 | 8 | 12 | 1.984252 | 0.607916 |
| E43G0 | 4.3 | 0 | 0 | 2.031496 | 0.000000 |
| E43G2 | 4.3 | 2 | 12 | 2.031496 | 0.142674 |
| E43G4 | 4.3 | 4 | 12 | 2.031496 | 0.291293 |
| E43G6 | 4.3 | 6 | 12 | 2.031496 | 0.446237 |
| E43G8 | 4.3 | 8 | 12 | 2.031496 | 0.607917 |
| E44G0 | 4.4 | 0 | 0 | 2.078740 | 0.000000 |
| E44G2 | 4.4 | 2 | 12 | 2.078740 | 0.142675 |
| E44G4 | 4.4 | 4 | 12 | 2.078740 | 0.291294 |
| E44G6 | 4.4 | 6 | 12 | 2.078740 | 0.446237 |
| E44G8 | 4.4 | 8 | 12 | 2.078740 | 0.607918 |
| E45G0 | 4.5 | 0 | 0 | 2.125984 | 0.000000 |
| E45G2 | 4.5 | 2 | 12 | 2.125984 | 0.142675 |
| E45G4 | 4.5 | 4 | 12 | 2.125984 | 0.291294 |
| E45G6 | 4.5 | 6 | 12 | 2.125984 | 0.446238 |
| E45G8 | 4.5 | 8 | 12 | 2.125984 | 0.607918 |
| E46G0 | 4.6 | 0 | 0 | 2.173228 | 0.000000 |
| E46G2 | 4.6 | 2 | 12 | 2.173228 | 0.142675 |
| E46G4 | 4.6 | 4 | 12 | 2.173228 | 0.291295 |
| E46G6 | 4.6 | 6 | 12 | 2.173228 | 0.446239 |
| E46G8 | 4.6 | 8 | 12 | 2.173228 | 0.607919 |
| E47G0 | 4.7 | 0 | 0 | 2.220472 | 0.000000 |
| E47G2 | 4.7 | 2 | 12 | 2.220472 | 0.142675 |
| E47G4 | 4.7 | 4 | 12 | 2.220472 | 0.291295 |
| E47G6 | 4.7 | 6 | 12 | 2.220472 | 0.446239 |
| E47G8 | 4.7 | 8 | 12 | 2.220472 | 0.607920 |
| E48G0 | 4.8 | 0 | 0 | 2.267717 | 0.000000 |
| E48G2 | 4.8 | 2 | 12 | 2.267717 | 0.142675 |
| E48G4 | 4.8 | 4 | 12 | 2.267717 | 0.291296 |
| E48G6 | 4.8 | 6 | 12 | 2.267717 | 0.446240 |
| E48G8 | 4.8 | 8 | 12 | 2.267717 | 0.607921 |
| E49G0 | 4.9 | 0 | 0 | 2.314961 | 0.000000 |
| E49G2 | 4.9 | 2 | 12 | 2.314961 | 0.142676 |
| E49G4 | 4.9 | 4 | 12 | 2.314961 | 0.291296 |
| E49G6 | 4.9 | 6 | 12 | 2.314961 | 0.446241 |
| E49G8 | 4.9 | 8 | 12 | 2.314961 | 0.607922 |

**The load-time check.**  When a data file has `loading_basis`, the model recomputes both loadings of every fuel type from the type's descriptors and the basis, by Equations J-1 to J-5 without rounding, and stops if a stored value differs by more than 1 × 10⁻⁶ kg/m (Section 8.7).  A correct file differs by at most half the rounding step, 5 × 10⁻⁷ kg/m, plus round-off: the largest difference over the 42 types is 4.73 × 10⁻⁷ kg/m, 2.1 times below the tolerance.  Table J-5 shows that the smallest change of a description that the check must catch moves a loading by far more than the tolerance.

Table: **Table J-5.**  The smallest change of a loading, over the 42 types, for the smallest change of each input.

| Change | Smallest change of a loading (kg/m) | Type | Margin over the tolerance of 1 × 10⁻⁶ kg/m |
|---|---|---|---|
| Enrichment ± 0.001 wt% | 4.72 × 10⁻⁴ | B | 472 times |
| Gd2O3 ± 0.001 wt% | 3.14 × 10⁻⁵ | B | 31 times |
| One Gd rod more or fewer | 1.19 × 10⁻² | E42G2 | 11,890 times |
| Active height ± 1 mm | 4.46 × 10⁻⁴ | B | 446 times |
| Uranium mass ± 1 kg | 9.45 × 10⁻³ | B | 9,449 times |

Therefore, a changed enrichment, Gd2O3 content, Gd rod count, active height or uranium mass fails the check, unless the loadings are recomputed with it.  A data file without `loading_basis` and without loading keys, such as a data file of version 2.1.0 or 2.0.0, is not checked for loadings and loads as before.

## J.8 References

References J1 to J20 are cited in this appendix only.  Reference J11 is the same work as Reference 1 of the main body.

- **[J1]** W. J. Marshall et al., *Technical Basis for Peak Reactivity Burnup Credit for BWR Spent Nuclear Fuel in Storage and Transportation Systems*, NUREG/CR-7194, U.S. NRC, April 2015, sec. 2.1.  ADAMS ML15097A186.
- **[J2]** J. A. Evans, D. D. Keiser Jr., M. D. DeHart, K. D. Weaver, *Burnable Absorbers in Nuclear Reactors – A Review*, INL/JOU-21-61443, Idaho National Laboratory, 2022.  OSTI ID 1908247.
- **[J3]** C. E. Sanders, J. C. Wagner, *Study of the Effect of Integral Burnable Absorbers for PWR Burnup Credit*, NUREG/CR-6760, U.S. NRC, March 2002, sec. 4.  ADAMS ML020770436.
- **[J4]** H. Hernandez-Lopez, G. Alonso, "Fuel assembly design symmetry implications for a boiling water reactor," *Journal of Nuclear Engineering* 7(2), 29 (2026).  doi:10.3390/jne7020029.
- **[J5]** J. W. Bae, U. Mertyurek, M. Asgari, *Light Water Reactor LEU+ Lattice Optimization*, ORNL/TM-2021/2366, Oak Ridge National Laboratory, 2022; and U. Mertyurek, W. A. Wieselquist, *Assessment of Core Physics Characteristics of Extended Enrichment and Higher Burnup LWR Fuels using the Polaris/PARCS Two-Step Approach, Vol. 2: BWR Fuel*, ORNL/TM-2022/2444, 2023, ADAMS ML23279A041.
- **[J6]** A. M. Shaw, W. A. Metwally, W. J. Marshall, *Scoping Studies on the Impacts of Increased Enrichment on Nuclear Criticality Safety*, ORNL/TM-2024/3350, Oak Ridge National Laboratory, 2024.
- **[J7]** U.S. Department of Energy, *DOE Fundamentals Handbook: Nuclear Physics and Reactor Theory*, Vol. 2, DOE-HDBK-1019/2-93, Module 3 (xenon and samarium).  OSTI ID 10144945.
- **[J8]** *Advanced Fuel Cycle Cost Basis – 2017 Edition*, INL/EXT-17-43826, Idaho National Laboratory, 2017 (OSTI ID 1423891), Table S-1, as reproduced in *EPJ Nuclear Sciences & Technologies* 7, 26 (2021), doi:10.1051/epjn/2021024.
- **[J9]** R. Cumberland et al., *Isotopic and Fuel Lattice Parameter Trends in Extended Enrichment and Higher Burnup LWR Fuel, Vol. II: BWR Fuel*, ORNL/TM-2020/1835, Oak Ridge National Laboratory, 2021.
- **[J10]** C. Casado, J. Sabater, J. F. Serrano, "Peak reactivity characterization and isotopic inventory calculations for BWR criticality applications," OECD/NEA burnup credit workshop, Córdoba, 2009 (presentation; not peer reviewed).
- **[J11]** M. J. Driscoll, T. J. Downar, E. E. Pilat, *The Linear Reactivity Model for Nuclear Fuel Management*, American Nuclear Society, 1990.
- **[J12]** A. S. Pallotta, R. N. Blomquist, "VIM Monte Carlo versus CASMO comparisons for BWR advanced fuel designs," Argonne National Laboratory, ANL/RA/CP--81715, c. 1994, Tables 1 and 2.  OSTI ID 10129674.
- **[J13]** G. Radulescu, B. R. Grogan, K. Banerjee, *Fuel Assembly Reference Information for SNF Radiation Source Term Calculations*, ORNL/SPR-2021/2093, Oak Ridge National Laboratory, September 2021, Table 21 and sec. 2.2.1.1.
- **[J14]** Global Nuclear Fuel – Americas, *GNF2 Advantage Generic Compliance with NEDE-24011-P-A (GESTAR II)*, NEDO-33270 Revision 2 (non-proprietary), June 2009, sec. 2.0, sec. 2.2.1 and Table 2-1.  ADAMS ML091830618.  Vendor licensing report.
- **[J15]** GE Hitachi Nuclear Energy, *BWRX-300 Darlington New Nuclear Project (DNNP) GNF2 Fuel Design, Qualification, and BWR Fuel Licensing*, NEDO-33977 Revision 1 (non-proprietary), May 2023, sec. 2.0 and Table 2-1.  Canadian Nuclear Safety Commission reference document CMD24-H3.  Vendor licensing report.
- **[J16]** H. J. Smith, I. C. Gauld, U. Mertyurek, *Analysis of Experimental Data for High Burnup BWR Spent Fuel Isotopic Validation – SVEA-96 and GE14 Assembly Designs*, NUREG/CR-7162, U.S. NRC, March 2013, sec. 3.3.1.  ADAMS ML13086A160.
- **[J17]** G. Audi, A. H. Wapstra, C. Thibault, "The AME2003 atomic mass evaluation (II). Tables, graphs and references," *Nuclear Physics A* 729, 337–676 (2003).
- **[J18]** M. Wang, W. J. Huang, F. G. Kondev, G. Audi, S. Naimi, "The AME 2020 atomic mass evaluation (II). Tables, graphs and references," *Chinese Physics C* 45, 030003 (2021).
- **[J19]** J. Meija et al., "Atomic weights of the elements 2013 (IUPAC Technical Report)," *Pure and Applied Chemistry* 88(3), 265–291 (2016), sec. 7 and Table 3.  doi:10.1515/pac-2015-0305.
- **[J20]** T. Prohaska et al., "Standard atomic weights of the elements 2021 (IUPAC Technical Report)," *Pure and Applied Chemistry* 94(5), 573–600 (2022), Table 1.  doi:10.1515/pac-2019-0603.
