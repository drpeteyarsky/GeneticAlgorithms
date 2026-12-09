---
title: "Toy Boiling Water Reactor Core-Loading Model"
subtitle: "Programmer's Manual: How the Package toybwr Implements the Theory, Model Version 2.2.0"
date: "December 2026"
---

This manual describes model version 2.2.0 of the package `toybwr`.  Every result of this version carries a version identifier of the form `bwr-toy-2.2.0+data.<first 12 characters of the data hash>`, for example `bwr-toy-2.2.0+data.ad4809074f80` for the 240-assembly data file.  A model built with a choice of fresh types adds a selection part, `.types.<12 hex>`, to its identifier (Section 16.1).  Where this manual and the code differ, the code is the authority.  Please report the difference to the developers so that they can correct the manual.

The developers checked every name, code reference and statement of this manual against the code of version 2.2.0 at commit `576c314`, whose identifier for the 240-assembly data file is `bwr-toy-2.2.0+data.ad4809074f80`.

# 1. Purpose and How to Read This Manual

The purpose of this manual is to describe how the package `toybwr` implements the theory and method of the toy boiling water reactor (BWR) core-loading model, and to show how each part of the code reflects the description in the theory manual (`docs/bwr-toy/manual/bwr-toy-manual.md`), called "the manual" below.  The manual states what the model computes and why.  This manual states where and how the code computes it.

This manual is for you if you want to read, check, change or extend the code: for example, to change the rod search, add an output or connect a new optimizer.  It assumes that you know Python and numpy and that you have the manual beside you.  If you only want to use the model, read the user guide (`docs/bwr-toy/user-guide/bwr-toy-user-guide.md`) instead.

**How to read it.**  Sections 2 and 3 give the package layout and the path from a data file to a result.  Sections 4 to 13 follow the theory of the manual (its Sections 4.1 to 4.10) one part at a time, and for each equation and method name the code that implements it, the data keys that set its parameters, and any point where the code holds a detail that the manual does not state.  Sections 14 to 18 cover the parts that implement no equation but decide what a result means: batches, errors, the version and the regression lock, new optimizers and the tests.  Section 19 maps every equation and method to the code in one table, and Section 20 indexes every public name.  Appendices A to G list the code itself.

**The source appendices.**  Appendices A to G list the six modules of the package at commit `576c314` (version 2.2.0), with the real line numbers of each file.  Appendix A holds lines 1 to 332 of `toybwr/model.py`: the module-level names and the physics functions.  Appendix B holds lines 333 to 1076 of the same file: the class `ToyBWR`.  Appendix C holds `toybwr/checks.py`, D `toybwr/version.py`, E `toybwr/cli.py`, F `toybwr/__init__.py` and G `toybwr/__main__.py`.  The tests and the data files are not listed.  The developers generate the listings with `make_listings.py`, which reads each module at that pinned commit and stops if a module at the current commit differs from it, so each listing is exact for version 2.2.0.  For any later version they pin the new commit and regenerate the listings, and the line numbers can change.  The listings print the comments of the code as they are, and some of these cite the developers' internal design records by identifier; those records are not part of this document.

**Citations.**  Where a section describes code, it cites the code by name and by line, for example `ToyBWR.decode` (Appendix B, lines 589–607).  The range is the whole definition, from its `def` or `class` line (or its first decorator) to its last line.  An attribute of `ToyBWR` is cited at the line that first assigns it, and a key of the result dictionary at the step that computes it.  A step is a named part of a longer function, written with a colon, for example `ToyBWR._cycle:stuck-cell` (Appendix B, lines 988–998) for the choice of the stuck cell inside `ToyBWR._cycle`.  The developers check every citation against the listings with `check_citations.py`.  A bare "Appendix X" in this programmer's manual always means one of these listings; an appendix of the manual is written "the manual's Appendix G".

**Notation.**

- "Eq. n" is equation n of the manual, and "manual Section n" is a section of the manual.  A section number without "manual" is a section of this programmer's manual.
- Code references are written `module.function` for a function of a module (for example `toybwr.model.build_operator`, or `build_operator` where the module is clear), and `ToyBWR.method` or `ToyBWR.attribute` for a member of the class `ToyBWR`.
- **P** is the number of loading patterns in a batch, 1 or more.  `n_pos` is the number of positions in the quarter core (60, 140 or 191), and `n_cand` the number of candidates in the inventory (78, 182 or 247).  S + 1 is the number of depletion states, where S is the problem's depletion window `ToyBWR.n_steps`: 8 states with the shipped data, or 12 on a problem whose choice of fresh types holds a library type (Section 4.4).
- A name that starts with an underscore is private.  You can read it in the code, but it can change in any version, so do not rely on it from outside the package.

# 2. Package Layout

Table: **Table 1.**  Files of the package `toybwr`.

| File | What it holds |
|---|---|
| `toybwr/__init__.py` | The public names, each re-exported from the module that defines it, and the list `toybwr.__all__`.  Importing the package builds no model and reads no data file.  Appendix F. |
| `toybwr/__main__.py` | The entry point of `python -m toybwr`, which calls `toybwr.cli.main`.  Appendix G. |
| `toybwr/cli.py` | The command line, `main`: its options, its table on standard output and its error messages (manual Section 8.5).  Appendix E. |
| `toybwr/checks.py` | Every input check and the error class `ToyBWRInputError`.  The physics code holds no checks of its own, except the three load-time checks of `ToyBWR._validate` (Section 15).  Appendix C. |
| `toybwr/model.py` | `DATA_PATH`, `core_data_path`, the physics functions and the class `ToyBWR`: geometry, control cells, encoding, reactivity, diffusion solve, rod search, depletion, cycle length, limits and the result dictionary.  Appendices A and B. |
| `toybwr/version.py` | `MODEL_VERSION` (also `__version__`), `RELEASED_DATA_SHA256`, `data_sha256` and the private builder of the version identifier.  Appendix D. |
| `toybwr/data/` | The three released data files: `bwr_toy_data.json` (240 assemblies), `bwr_toy_data_560.json` (560) and `bwr_toy_data_764.json` (764). |
| `toybwr/tests/` | The model's own tests, including the regression lock and its tolerances (Section 18). |

**What is public.**  The public names are the 14 names of `toybwr.__all__`: `ToyBWR`, `DATA_PATH`, `core_data_path`, `kinf_two_mode`, `build_operator`, `dominance_estimate`, `power_iteration`, `solve_core`, `main`, `ToyBWRInputError`, `MODEL_VERSION`, `__version__`, `RELEASED_DATA_SHA256` and `data_sha256`.  The public attributes and methods of a built model, and the keys of the result dictionary, are public too (Section 20).  Every public name keeps its signature, shape, unit and meaning from version to version (manual Section 8.3).  To change or instrument the model in a test, patch the name where it is defined, `toybwr.model.<name>`.  The list itself is `__init__.__all__` (Appendix F, lines 28–30).

# 3. Data Flow

## 3.1 From a data file to a built model

`ToyBWR(path)` runs `ToyBWR.__init__` (Appendix B, lines 364–499) once.  It does the following, in this order:

1. It reads the JSON file.  A file that is not valid JSON stops with `checks.json_error` (Appendix C, lines 99–110).
2. It runs `checks.check_data` (Appendix C, lines 603–631), which applies the data-file rules in a fixed order, before it computes anything from the data.  The last of these rules check the assembly loadings (Section 15).  It then checks the argument `fresh_types` with `checks.check_fresh_types` (Appendix C, lines 634–691), which returns `None` for the default problem or the chosen fuel-type names, sorted (Section 4.3).
3. It builds the quarter-core outline `mask`, the hot and cold parameter sets `hot` and `cold`, and, with `build_operator`, the hot and cold loss matrices and the node list `nodes`.  It stores the two inverse matrices and the two Chebyshev bounds (Section 7).
4. It builds the loading order `order` (Section 4) and the control cells and rod groups (Section 8).
5. It solves a uniform cold core once and stores the square of its flux as `importance`, for the stuck-rod choice (Section 12).
6. It reads the fuel types and builds the problem's candidate inventory, which is the data file's own inventory on the default problem and a new one under a choice of fresh types (Section 4.3).  It then reads the cycle, limit and control settings and the reference loading pattern (Section 4).  It sets the depletion window `n_steps` from the choice and the data file, after the problem inventory and before `_validate`, so that the load-time rules of step 7 see the window the problem will use (Section 4.4).
7. It runs `ToyBWR._validate` (Appendix B, lines 501–519), the three load-time rules that need derived values (Section 15).
8. It computes the data hash and the version identifier, and keeps copies of `ctl` and `lim` so that it can mark a result as modified (Section 16).
9. It sets the solve method of the solver seam (Section 7).

## 3.2 From keys to a result

One evaluation passes through these functions:

```
keys (P, n_cand)
  -> ToyBWR.decode            checked: keys -> candidate ids (P, n_pos)
  -> ToyBWR.evaluate_patterns checked: ids -> fuel type t, exposure E0, fresh, cost, n_fresh
  -> ToyBWR._evaluate_loading unchecked: sets up the count of capped solves
  -> ToyBWR._cycle            unchecked: Haling target, S + 1 states, cycle length, SDM, limits
  -> ToyBWR._finish_diagnostics  n_solve_unconverged, search_converged, model_version
  -> result dictionary (manual Table 7)
```

The five steps are `ToyBWR.decode` (Appendix B, lines 589–607), `ToyBWR.evaluate_patterns` (Appendix B, lines 831–848), `ToyBWR._evaluate_loading` (Appendix B, lines 897–921), `ToyBWR._cycle` (Appendix B, lines 923–1011) and `ToyBWR._finish_diagnostics` (Appendix B, lines 559–582).  `ToyBWR.evaluate_loading` (Appendix B, lines 850–895), called as `evaluate_loading(t, E0, fresh, cost, n_fresh)`, enters the same path at `_evaluate_loading`, after its own checks.  Inside `_cycle`, each state calls `kinf_hot` and `state_solve`, which calls `critical_search`, which calls `rod_fraction`; every eigenvalue solve goes through `ToyBWR._solve` (Appendix B, lines 521–557) (Section 7.3).

## 3.3 Which entry points check their inputs, and why

Each public entry point that takes user input first calls one function of `checks.py`, and then calls an unchecked core that holds the arithmetic.  For example, `power_iteration` calls `checks.check_power_iteration` (Appendix C, lines 1073–1112) and then `_power_iteration` (Appendix A, lines 190–228), and `evaluate_loading` calls `checks.as_loading` (Appendix C, lines 875–976) and then `_evaluate_loading`.  Internal callers call the unchecked cores directly, because their inputs are valid by construction.

The checked entry points are `ToyBWR(...)`, `decode`, `encode`, `reference_keys`, `evaluate_patterns`, `evaluate_loading`, `build_operator`, `power_iteration`, `solve_core`, `core_data_path` and `main`.  The functions on the **hot path**, the functions that one evaluation calls many times, check nothing, so that an evaluation spends no time on checks.  They are `kinf_two_mode`, `dominance_estimate`, `ToyBWR.kinf_hot`, `ToyBWR.kinf_cold`, `ToyBWR.rod_fraction`, `ToyBWR.haling_shape`, `ToyBWR.critical_search` and `ToyBWR.state_solve` (manual Section 8.8).  If you call one of them directly, give it arrays of the documented shapes and types.

# 4. Geometry and Data (Manual Sections 4.1 and 7)

## 4.1 The quarter-core outline and the nodes

`ToyBWR.__init__` builds the outline as a two-dimensional Boolean array, `ToyBWR.mask` (Appendix B, line 400), `True` at each fuel node.  When the data file gives `geometry.quarter_row_lengths`, row `i` of the mask holds that many fuel nodes from the symmetry plane outward, which gives the staircase of the manual's Figure 1.  (Without that key, the code uses `geometry.quarter_grid` and `geometry.core_radius_nodes` to cut a circle; no shipped file uses that form.)  `build_operator` (Appendix A, lines 123–159) returns the fuel nodes, which the model keeps as `ToyBWR.nodes` (Appendix B, line 411), an (`n_pos`, 2) array of (row, column) pairs; their number is `ToyBWR.n_pos` (Appendix B, line 417).  Row 0 and column 0 lie on the symmetry planes.  The node width, `ToyBWR.h` (Appendix B, line 407), is `geometry.node_width_cm`.

## 4.2 The loading order

`ToyBWR.order` (Appendix B, line 420) is the fixed center-outward order of the manual's Figure 1, built in `ToyBWR.__init__:loading-order` (Appendix B, lines 419–420).  The code sorts the nodes by the distance of the node center from the core center, $\sqrt{(r + 0.5)^2 + (c + 0.5)^2}$, rounded to six decimals, and breaks ties by row and then by column.

## 4.3 The fuel types and the inventory

The data file defines 42 fuel types: A, B and the 40 types of the fuel-type library (the manual's Appendix J).  Every record carries the curve keys of 2.0.0, a `library` key, three descriptors, `enrichment_wt_pct`, `gd2o3_wt_pct` and `n_gd_rods`, which `checks.DESCRIPTOR_KEYS` (Appendix C, line 301) names, and, from version 2.2.0, two assembly loadings, `u235_kg_per_m` and `gd2o3_kg_per_m`, which `checks.LOADING_KEYS` (Appendix C, line 488) names.  The physics computes nothing from the descriptors or the loadings.  The code only checks that the descriptors agree with each other and with the curve, and that the loadings agree with the descriptors (Section 15).  A library type is a menu entry for fresh fuel: the default problem never loads one, and the data file's own inventory may not use one.

**The choice of fresh types.**  `ToyBWR(path, *, fresh_types=None)` takes the choice as a keyword-only argument (manual Section 8.1).  `checks.check_fresh_types` (Appendix C, lines 634–691) accepts `None`, `"all"` or a list or tuple of names and returns `None` or the chosen names, expanded and sorted.  `ToyBWR.__init__` (Appendix B, lines 364–499) then builds the tables below in one of two ways:

- **The default problem** (`fresh_types=None`).  `types` is the sorted list of the non-library types, `["A", "B"]` in the shipped files, and the candidates are the data file's own inventory.  Every table equals its 2.0.0 value, bit for bit.
- **A problem with a choice.**  `types` is the sorted union of the chosen types and the types of the inventory's burned entries, so A and B keep the indexes 0 and 1 in every shipped file.  The candidates are, first, F fresh candidates of each chosen type, in sorted type order, at zero exposure and with batch "fresh", where F is the number of fresh entries of the data file's inventory (30, 70 or 95); then every burned entry of the data file's inventory, unchanged and in file order.  So `n_cand` is the number of burned entries plus F times the number of chosen types, for example 48 + 30 = 78 for one type on the 240-assembly core.  The order of the names and `"all"` against the full list give the same problem.

**The assembly loadings.**  The data file's section `loading_basis` holds the basis of the loadings, `active_height_m` and `n_fuel_rods`, which `checks.BASIS_KEYS` (Appendix C, line 490) names; the uranium mass is `cycle.assembly_mass_tHM`.  `checks.loadings_from_descriptors` (Appendix C, lines 499–526) is the one implementation of the manual's Equations J-1 to J-5, with the molar masses `checks.M_U235` (Appendix C, line 493), `checks.M_U238` (Appendix C, line 493) and `checks.M_O` (Appendix C, line 493).  The load-time check calls it, and so did the developers' generator of the stored values, so the stored values and the check cannot drift apart.  `ToyBWR.fuel_loadings` (Appendix B, lines 640–668) returns the stored values: it checks its argument with `checks.as_fuel_type_names` (Appendix C, lines 698–727), stops if the data file has no `loading_basis`, and builds new dictionaries of Python floats on every call, so a caller cannot change the model through them.  It reads the data file's `fuel_types`, not `ToyBWR.types`, so it gives every fuel type of the file whatever the choice of fresh types.

The arrays:

- `ToyBWR.types` (Appendix B, line 457) is the sorted list of the problem's fuel-type names, and `ToyBWR.tp` (Appendix B, lines 465–466) a dictionary of arrays over the types, built from `fuel_types.<T>.k0`, `.E_bo`, `.k_peak`, `.b`, `.cold_swing0`, `.cold_swing_slope` and `.cost_Musd`.  A fuel-type index `t` always means a position in `types`.
- `ToyBWR.fresh_types` (Appendix B, line 458) is the sorted list of the types that may be loaded fresh: on the default problem the types of the inventory's fresh entries (`["A", "B"]` in the shipped files), and otherwise the choice.
- The inventory `data["inventory"]` becomes arrays over the candidates: `ToyBWR.cand_type` (Appendix B, line 468), the fuel-type index; `ToyBWR.cand_E0` (Appendix B, line 469), the BOC exposure in GWd/t; `ToyBWR.cand_batch` (Appendix B, line 470), the batch name; `ToyBWR.cand_fresh` (Appendix B, line 471), `True` for batch "fresh"; and `ToyBWR.cand_cost` (Appendix B, line 472), the fresh-fuel price in M\$, 0 for burned fuel.  `ToyBWR.n_cand` (Appendix B, line 467) is their number.
- `ToyBWR.reference_pattern` (Appendix B, line 486) holds the data file's reference loading as one candidate id per position, in the order of `nodes`, or `None` if the file has none.  The developers built that pattern by the rules of the manual's Section 4.1; the code only reads it.  The pattern names candidates of the data file's own inventory, so a problem with a choice of fresh types has none.
- The private `ToyBWR._selection` (Appendix B, line 487) keeps the choice, `None` on the default problem.  `evaluate_loading` passes it to its check, so that a position marked fresh must hold a fresh type of the problem (Section 15), and `ToyBWR.__init__` passes it to the builder of the identifier (Section 16.1).

## 4.4 The cycle, limit and control settings

| Attribute | Data key | Meaning | Appendix, lines |
|---|---|---|---|
| `dE`, `n_steps` | `cycle.dE_step_GWd_t`; `cycle.n_steps` or `LIBRARY_N_STEPS` | Depletion step, and the problem's depletion window (the number of steps; see below). | `ToyBWR.dE` (Appendix B, line 474); `ToyBWR.n_steps` (Appendix B, line 476) |
| `k_target` | `cycle.k_target` | End-of-cycle k-eff (Eq. 10). | `ToyBWR.k_target` (Appendix B, line 477) |
| `p_assy` | `cycle.assembly_power_MWt` | Core-average bundle power. | `ToyBWR.p_assy` (Appendix B, line 478) |
| `efpd_per_gwdt` | 1000 × `cycle.assembly_mass_tHM` / `p_assy` | The factor of Eq. 11. | `ToyBWR.efpd_per_gwdt` (Appendix B, line 479) |
| `target_E` | `cycle.target_EFPD` / `efpd_per_gwdt` | Target cycle exposure, GWd/t. | `ToyBWR.target_E` (Appendix B, line 480) |
| `lin_slope` | `cycle.linear_slope_dk_per_GWd_t` | Slope for a pattern that never reaches `k_target`, and the least slope of the second segment of the extrapolation past the window (Section 10.2). | `ToyBWR.lin_slope` (Appendix B, line 481) |
| `lim` | `limits` | The limits, as a dictionary. | `ToyBWR.lim` (Appendix B, line 482) |
| `ctl` | `control` | The rod-search settings, as a dictionary. | `ToyBWR.ctl` (Appendix B, line 483) |

**The depletion window.**  `n_steps` is the problem's depletion window, the number of depletion steps of one evaluation, and it is not always `cycle.n_steps`.  The module constant `LIBRARY_N_STEPS` (Appendix A, line 61) is 11.  `ToyBWR.__init__` sets `ToyBWR.n_steps` (Appendix B, line 476) to `LIBRARY_N_STEPS` when there is a choice of fresh types and at least one chosen type is a library type, that is, its record has `library` set to `true`; otherwise it sets `n_steps` to `cycle.n_steps`.  So the default problem and a choice of A and B only keep the file's 7 steps on the shipped data, and every other shipped choice gets 11.  No data key sets the window, and the data file's own value stays readable as `ToyBWR.data["cycle"]["n_steps"]`.  The window is set after the problem inventory and before `ToyBWR._validate` (Appendix B, lines 501–519), so the rule that k-inf stays above 0 over a cycle (Section 15) is checked at the window the problem uses.  The constant is not exported from `toybwr` and is not part of the frozen interface; tests read it as `toybwr.model.LIBRARY_N_STEPS`.  The identifier needs no part for the window: it follows from the choice, which the selection part names, and from the data file, which the data hash names (Section 16.1).

`ToyBWR.data` (Appendix B, line 393) keeps the whole data dictionary as read.

# 5. Random Keys (Manual Section 4.2)

- `ToyBWR.decode` (Appendix B, lines 589–607), called as `decode(keys)`, checks the keys with `checks.as_keys` (Appendix C, lines 781–804), sorts each row with a stable sort, takes the first `n_pos` candidate indexes and writes them into the positions in the order of `ToyBWR.order`.  The stable sort settles equal keys by candidate index, so every key vector decodes to exactly one pattern.  Values outside [0, 1] are allowed: only their order matters.
- `ToyBWR.encode` (Appendix B, lines 609–622), called as `encode(pattern)`, checks the pattern with `checks.as_pattern` (Appendix C, lines 807–834) and gives the loaded candidates keys spaced evenly from 0.01 to 0.5 in loading order, and the unloaded candidates keys from 0.6 to 0.99.  Any such vector decodes back to the pattern.
- `ToyBWR.reference_keys` (Appendix B, lines 624–638) is `encode(reference_pattern)`.  It raises `ToyBWRInputError` if the model has no reference pattern: the data file has none, or the model was built with a choice of fresh types (Section 4.3).

`ToyBWR.evaluate_patterns` (Appendix B, lines 831–848) does not use the keys.  It checks the ids with `checks.as_patterns` (Appendix C, lines 843–872), maps each candidate id to its fuel type, exposure and fresh flag, sums the cost and the fresh count, and calls `_evaluate_loading`.

# 6. k-inf (Manual Section 4.3; Eq. 1 and 2)

- **Eq. 1** is `kinf_two_mode` (Appendix A, lines 92–107), called as `kinf_two_mode(E, k0, E_bo, k_peak, b)`.  It computes both branches for every node and picks one with `numpy.where(E <= E_bo, ...)`.  For $E_{bo} = 0$ the rising branch is never used, and the code sets the slope of the rise to 0, so that no division by zero occurs.
- `ToyBWR.kinf_hot` (Appendix B, lines 671–676), called as `kinf_hot(t, E)`, looks up the parameters of fuel-type index `t` in `tp` and calls `kinf_two_mode`.
- **Eq. 2** is `ToyBWR.kinf_cold` (Appendix B, lines 678–683), called as `kinf_cold(t, E)`: the hot k-inf plus `cold_swing0` minus `cold_swing_slope` × E, per fuel type.

All three take and return arrays of any shape, element by element, and check nothing.

# 7. The Diffusion Solve (Manual Sections 4.4 and 12.3; Eq. 3 to 5)

## 7.1 The loss matrix

**Eq. 3** is `build_operator` (Appendix A, lines 123–159), called as `build_operator(mask, params)`.  It numbers the fuel nodes, starts from the identity matrix (the term $\phi_i$), and for each face of each node adds:

- for a fuel neighbor: $L^2/h^2 = D/(\Sigma_a h^2)$ on the diagonal and its negative off the diagonal;
- for a face on a symmetry plane, with `symmetry` "quarter": nothing, because the net current is zero;
- for any other face: the outer-face coefficient $\beta_{out}$ on the diagonal.

The matrix is the loss operator of Eq. 3 divided by $\Sigma_a h^2$, so that its diagonal is about 1.

**Eq. 4** is `_albedo_coeff` (Appendix A, lines 110–120), called as `_albedo_coeff(D, sigma_a, h, albedo)`: $\gamma = (1 - \alpha)/[2(1 + \alpha)]$, $d = 2D/h$, and $\beta_{out} = d\gamma/[(d + \gamma)\Sigma_a h]$.  For $\alpha = 1$ the coefficient is 0.

`ToyBWR.__init__` builds the hot and cold matrices once, from the data keys `diffusion.hot` and `diffusion.cold`, and stores their inverses as `ToyBWR.Ainv_hot` (Appendix B, line 413) and `ToyBWR.Ainv_cold` (Appendix B, line 413), with the parameter sets `ToyBWR.hot` (Appendix B, line 409) and `ToyBWR.cold` (Appendix B, line 410).  The matrix depends only on the geometry and the diffusion parameters, never on the loading pattern, so one inverse serves every loading pattern and every state.

## 7.2 Power iteration and Chebyshev acceleration

**Eq. 5** is the update `T(v)`, the nested function `_power_iteration.T` (Appendix A, lines 200–202) of `_power_iteration` and `_cheb_v0.T` (Appendix A, lines 298–300) of `_cheb_v0`: $y = (v \cdot k_\infty)\,\mathbf{A}^{-1}$, normalized to a sum of 1.  Because $\mathbf{A}^{-1}$ is symmetric, the code multiplies from the right, which treats the whole batch in one matrix product.  The eigenvalue is $k = \sum_i y_i / \sum_i \phi_i$ after the last update.

- **The plain method.**  `power_iteration` (Appendix A, lines 171–187), called as `power_iteration(Ainv, kinf, phi0, tol, max_iter, beta)` with `beta=None`, repeats `T` until the stop test holds.  It checks its inputs and calls `_power_iteration` (Appendix A, lines 190–228).  The model's evaluations do not call it; it is a checked solver for your own calls.
- **The Chebyshev method.**  `_cheb_v0` (Appendix A, lines 273–323), the method of every solve in an evaluation, uses the bound $\beta$ to form the weights $g = 2/(2 - \beta)$ and $\rho = \beta/(2 - \beta)$, and updates the weight $\omega$ by the usual three-term recurrence.  It tests for convergence after every fourth update.
- **The bound $\beta$.**  `dominance_estimate` (Appendix A, lines 162–168), called as `dominance_estimate(Ainv)`, gives the dominance ratio of a uniform core from the eigenvalues of the inverse matrix.  `ToyBWR.__init__` sets `ToyBWR.beta_hot` (Appendix B, line 415) and `ToyBWR.beta_cold` (Appendix B, line 416) to that value plus 0.03, capped at 0.995.  A loading pattern whose dominance ratio is above the bound converges more slowly than the bound assumes (manual Section 12.1).
- **The stop test.**  The code keeps the flux at a sum of 1 and tests `abs(x - xold).max() * n < tol`, where $n$ is the number of nodes.  This is the largest change of the mean-1 flux of the manual.  The largest change is taken over the **whole batch**: every loading pattern in the solve keeps iterating until the slowest one meets the tolerance (Section 14).
- **The tolerance and cap.**  Every solve of an evaluation uses a tolerance of 1 × 10⁻⁶ and a cap of 5000 iterations, `_SEAM_MAX_ITER` (Appendix A, line 270).  `_cheb_v0` also returns, for each loading pattern, whether its solve stopped at the cap.
- **Warm starts.**  Each solve can start from an earlier flux (`phi0`).  `_cycle` passes the flux of the same kind of solve at the previous state, and `critical_search` passes the flux of the previous iterate.  The cold solves start from a flat flux.

## 7.3 The solver seam

Every eigenvalue solve of an evaluation goes through one method, the **solver seam**, `ToyBWR._solve` (Appendix B, lines 521–557), called as `_solve(which, kin, phi0=None, tol=1e-6, *, rows=None)`.  `which` is "hot" or "cold" and picks the matrix and the bound.  The seam looks the solve method up by name in the private table `_SOLVERS` (Appendix A, line 328) at each call (today one entry, "cheb-v0", which is `_cheb_v0`), runs it, and adds the capped solves of each loading pattern to the count, `ToyBWR._cap_count` (Appendix B, line 499), that `_finish_diagnostics` returns as `n_solve_unconverged`.  `rows` tells the seam which loading patterns of the batch a solve covers, so that the rod search, which solves only the patterns still searching, adds to the right rows.  `ToyBWR._evaluate_loading` (Appendix B, lines 897–921) sets the count up before `_cycle` and clears it afterwards, also when an error occurs.

**How to add a solve method.**

1. Write the method as a function with the call form of `_cheb_v0`: `(Ainv, kinf, phi0, tol, beta, max_iter=_SEAM_MAX_ITER)`.  It must return k-eff (P,), the flux (P, n) normalized to a mean of 1, and a Boolean (P,) that is `True` where the solve stopped at the cap with its own last change still above the tolerance.
2. Add it to `_SOLVERS` under a new name.  Leave the entry "cheb-v0" as it is.
3. To try it, set the private attribute `ToyBWR._solver` (Appendix B, line 498) of one built model to the new name.  The model's default is `_SOLVER` (Appendix A, line 330).  An unknown name raises `ValueError` with the list of known methods.
4. Run the verification tests and the flux check (`toybwr/tests/test_physics.py`).  A new solve method must pass the flux check on every map of the stored set of difficult loading patterns, with no exception: within 1 × 10⁻⁶ in k-eff and 1 × 10⁻⁴ in flux, with no solve at its cap (manual Section 12.1 and the manual's Appendix G.2).  The exception that the current method holds for five maps of the 764-assembly core does not carry over to a new method.
5. If the new method moves any locked output, follow Section 16.4.

## 7.4 The standalone solve

`solve_core` (Appendix A, lines 231–262), called as `solve_core(kinf_map, params, tol=1e-10)`, builds its own matrix from the fuel layout of a two- or three-dimensional k-inf map (NaN where there is no fuel), inverts it and runs the plain power method.  It uses neither the seam nor Chebyshev acceleration.  It serves the verification tests and any reader who wants to solve a map of their own.

## 7.5 Relative power

The relative power of node $i$ is $p_i = k_{\infty,i}\,\phi_i$, normalized to a mean of 1.  `ToyBWR.state_solve` (Appendix B, lines 810–829) computes it for each state, and returns it as `rpf`; in the rodded state it uses the rodded k-inf of Eq. 8, in `ToyBWR.state_solve:rodded-shape` (Appendix B, lines 828–829).  `_cycle` returns two of these shapes.  `rpf_boc`, the all-rods-out shape at BOC, comes from `ToyBWR._cycle:boc-shape` (Appendix B, lines 965–966).  `rpf_states`, the rodded shape of every state, is stored in the state loop, `ToyBWR._cycle:state-loop` (Appendix B, lines 961–968).

# 8. Control Cells (Manual Sections 4.1 and 4.5, Figure 1)

## 8.1 The cell rule

The manual defines a control cell as the four assemblies around one cruciform blade, with the blades centered on the core.  `ToyBWR.__init__` (Appendix B, lines 364–499) implements it as follows:

1. **Cell blocks.**  The cell construction is `ToyBWR.__init__:cells` (Appendix B, lines 423–426).  Each node at (row $r$, column $c$) belongs to the cell block $(\lfloor (r + 1)/2 \rfloor, \lfloor (c + 1)/2 \rfloor)$.  The offset of one node puts the center cell over node (0, 0) alone, each cell along row 0 or column 0 over two nodes, and each interior cell over four.  The divisor is `geometry.control_cell`, which is 2 in every shipped data file.
2. **`cell` and `n_cells`.**  `ToyBWR.cell` (Appendix B, line 425) gives the cell index of each node, shape (`n_pos`,), and `ToyBWR.n_cells` (Appendix B, line 426) the number of cells in the quarter core.  Every node is in exactly one cell, with or without a blade.
3. **`cell_onehot` and `cell_size`.**  `ToyBWR.cell_onehot` (Appendix B, line 427) is the (`n_pos`, `n_cells`) one-hot matrix of `cell`, and `ToyBWR.cell_size` (Appendix B, line 428) the number of quarter-core nodes in each cell (1, 2 or 4).
4. **Bladed cells.**  A cell on both symmetry planes stands for 4 full-core copies of its quarter nodes, a cell on one plane for 2, and any other cell for 1.  The code multiplies `cell_size` by that multiplicity to count the cell's assemblies in the full core, in `ToyBWR.__init__:bladed-cells` (Appendix B, lines 429–436).  `ToyBWR.cell_bladed` (Appendix B, line 435), a Boolean array over the cells, is `True` for a cell with exactly four assemblies in the full core.  The count per cell and the same flag carried to each node are private: `ToyBWR._cell_assemblies` (Appendix B, line 434) and `ToyBWR._node_bladed` (Appendix B, line 436).
5. **Rod groups.**  In `ToyBWR.__init__:rod-groups` (Appendix B, lines 439–447), the code pairs each cell with its mirror image across the core diagonal and checks with an assertion that the set of bladed cells has octant symmetry.  Each bladed cell and its mirror form one rod group; a bladed cell on the diagonal forms a group by itself.  `ToyBWR.cell_group` (Appendix B, line 445) gives the group of each cell, and is −1 for a cell without a blade.  A `cell_group` of −1 is a valid numpy index that silently picks the last rod group, so mask with `cell_bladed` before you index with `cell_group`.  `ToyBWR.n_groups` (Appendix B, line 446) counts the groups, and `ToyBWR.group_onehot` (Appendix B, line 447) is the (`n_cells`, `n_groups`) one-hot matrix of `cell_group`, with a row of zeros for each cell without a blade.

The base core has 22 cells in the quarter, 17 of them with a blade, 10 rod groups and 11 nodes that are never rodded.

## 8.2 How unrodded nodes stay unrodded

A node of a cell without a blade is an **unrodded node**: it is never rodded, hot or cold, and it is never stuck.  The code keeps it so in four places:

1. **The rod map.**  `ToyBWR.rod_fraction` (Appendix B, lines 685–707) spreads each group's fraction to the nodes of its cells and multiplies by the private node flag, so that an unrodded node gets a fraction of 0 whatever $x$ is (Section 9.3).
2. **The hot search keys.**  `ToyBWR.critical_search` (Appendix B, lines 728–808) forms the group means through `cell_onehot` and `group_onehot`.  The zero rows of `group_onehot` keep the nodes of the cells without a blade out of every group mean (Section 9.2).
3. **The cold rodded map.**  `ToyBWR._cycle` (Appendix B, lines 923–1011) subtracts the cold blade worth from the nodes of bladed cells only (Section 12).
4. **The stuck-rod choice.**  `ToyBWR._cycle:stuck-cell` (Appendix B, lines 988–998) sets the stuck-rod score of every cell without a blade to $-\infty$, so that only a bladed cell can be stuck (Section 12).

If you change the cell rule, keep all four places in step, and extend `toybwr/tests/test_control_cells.py` and `toybwr/tests/test_cycle.py` (Section 18).

## 8.3 Node weighting

A group mean is a mean over the nodes of the group's cells in the quarter core: `(v @ cell_onehot @ group_onehot) / (cell_size @ group_onehot)`, in `ToyBWR.critical_search` (Appendix B, lines 728–808).  The stuck-rod score of a cell is a plain sum over its nodes, in `ToyBWR._cycle` (Appendix B, lines 923–1011).  Neither weights a node by the number of full-core assemblies it stands for.

## 8.4 Use by optimizers

`cell`, `n_cells` and `cell_bladed` are public because optimizers use them.  The reference genetic algorithm (`ssga/reference_ga.py`) uses the cells as the regions of its region crossover: it exchanges the genes of one whole cell between two parent loading patterns.  It uses every cell for this, bladed or not, and does not read `cell_bladed`.  `cell_bladed` lets any code tell the cells with a blade from those without.  The CPGA (`ssga/cpga.py`) does not use the cells: its crossover blends the per-position genes of two parents.

If you write a region crossover of your own, do not simply swap the assembly ids of a cell between two parents.  The swap can put an assembly in the child twice, and `evaluate_patterns` rejects a loading pattern that holds an id twice: see `checks.as_patterns` (Appendix C, lines 843–872) and Section 15.  Your crossover therefore needs a repair step.  The reference genetic algorithm avoids the problem through its own genome: it holds batch, fresh-type and shuffle-label genes rather than assembly ids, and `region_crossover` swaps any shuffle label that the exchange duplicates with the label it replaced, so that each permutation stays valid and the decoder builds a loading pattern with distinct ids.

# 9. The Haling Target and the Critical Search (Manual Section 4.5; Eq. 6 to 8)

## 9.1 The Haling target

**Eq. 6** is `ToyBWR.haling_shape` (Appendix B, lines 709–726), called as `haling_shape(t, E0, n_iter=60, damp=0.1)`.  It starts from a flat shape, and each of its 60 iterations depletes every node to $E^{(0)} + p\,E_{target}$, solves the hot all-rods-out (ARO) core through the seam, and moves the shape one tenth of the way toward the new power shape; the update is `ToyBWR.haling_shape:fixed-point` (Appendix B, lines 721–725).  It runs a fixed number of iterations and has no stop test.  `_cycle` calls it once per evaluation when `control.rank_by` is "haling", and returns the result as `p_haling`; the call is `ToyBWR._cycle:haling-target` (Appendix B, line 960).  Otherwise `p_haling` is `None`.

## 9.2 The rod order

`ToyBWR.critical_search` (Appendix B, lines 728–808), called as `critical_search(kin, phi_aro, keff_aro, x0, phi0=None, p_target=None)`, forms one key per rod group from the group means of Section 8.3:

- with `rank_by` "haling" (shipped): the group mean of the ARO relative power divided by the group mean of the Haling target, which is $\kappa_g$;
- with "power": the group mean of the ARO relative power;
- with "kinf": the group mean of the unrodded hot k-inf.

The keys are `ToyBWR.critical_search:group-keys` (Appendix B, lines 754–761).

In "ceiling" mode (shipped), the code divides each key by the largest key of the loading pattern, which gives $\kappa_g/\kappa_{max}$.  In "sequence" mode, the key becomes the group's rank, from a stable sort.  Both are `ToyBWR.critical_search:rank` (Appendix B, lines 762–768).  The keys stay fixed for the whole search of one state.

## 9.3 The insertion fraction

**Eq. 7** is `ToyBWR.rod_fraction` (Appendix B, lines 685–707), called as `rod_fraction(x, rank)`.  In "ceiling" mode it computes $f_g = \mathrm{clip}[(\kappa_g/\kappa_{max} - 1 + x)/w,\ 0,\ 1]$ with $w$ = `control.ceiling_width`; in "sequence" mode, $f_g = \mathrm{clip}(x - r_g,\ 0,\ 1)$.  The fraction is `ToyBWR.rod_fraction:fraction` (Appendix B, lines 702–707).  It then spreads each group's fraction to the nodes of its cells and multiplies by the private node flag, so that an unrodded node gets 0.  It returns a (P, `n_pos`) array.

**Eq. 8** is the argument of the rodded solve in `critical_search`: `kin - W * rod_fraction(...)`, with $W$ = `control.rod_worth_hot_dk_inf`.

## 9.4 The search

`ToyBWR.critical_search` (Appendix B, lines 728–808) finds $x$ for each loading pattern whose ARO k-eff exceeds `control.k_crit` by more than `control.search_tol_dk`.  The others get $x = 0$ and keep the ARO solution.

1. The first guess, `ToyBWR.critical_search:first-guess` (Appendix B, line 778), is `x0`, the previous state's $x$, limited to the interval from 5 percent of the upper end to the upper end itself.  The upper end is $1 + w$ in "ceiling" mode and `n_groups` in "sequence" mode.  At the first state, `x0` is `control.x_guess`.
2. Each iteration solves all loading patterns still searching in one batched solve.  The loop is `ToyBWR.critical_search:search-loop` (Appendix B, lines 783–806).
3. The code keeps a bracket: the last $x$ with k-eff above `k_crit` and the last below.  With a bracket, the next $x$ is the secant point (regula falsi).  When one end is kept twice in a row, the code halves that end's offset from `k_crit` (the Illinois variant).  The bracket is `ToyBWR.critical_search:bracket` (Appendix B, lines 789–797), and the next $x$ is `ToyBWR.critical_search:secant` (Appendix B, lines 802–806).
4. Before a bracket exists, the code extrapolates along the line through the ARO point and the last iterate, with a factor of 1.1.
5. A loading pattern stops searching when its k-eff is within `search_tol_dk` of `k_crit`, or when it is still above `k_crit` with all rods in.  The search ends after `control.max_iter` iterations at most.

It returns `(x, keff, phi, f_node)`: the search parameter, the rodded k-eff, the rodded flux and the node fractions.

In the shipped "ceiling" mode, every search on the developers' regression, random and test loading patterns of the three cores reaches its tolerance.  The "sequence" mode, which is offered for testing only, can miss it: on one loading pattern of the test set for the base core, the search ends 5.4 × 10⁻⁵ beyond its tolerance after 16 iterations.  The probable cause is that $x$ stops near the point where one group finishes inserting and the next starts, where k-eff changes slope.  `search_converged` reports the miss; `ToyBWR._finish_diagnostics:search-converged` (Appendix B, lines 576–580) sets it.  The developers kept the search and its tolerance as they are.

`ToyBWR.state_solve` (Appendix B, lines 810–829), called as `state_solve(kin, phi0=None, x0=None, phi_r0=None, p_target=None)`, wraps one state: the ARO solve, the search, and the rodded relative power.  It returns `(keff_aro, phi_aro, x, keff_rod, phi_rod, rpf)`.  With `control.enabled` false, it returns the ARO solution as the rodded one.  `_cycle` collects the results of every state as `keff`, `keff_rod` and `rod_x`, in its state loop, `ToyBWR._cycle:state-loop` (Appendix B, lines 961–968).

**If you change the rod search,** keep the signatures of `critical_search` and `state_solve`, which are public; keep every solve on the seam; and keep the four places of Section 8.2.  Then follow Section 16.4, because any change to the search moves locked outputs.

# 10. Depletion and Cycle Length (Manual Sections 4.6 and 4.7; Eq. 9 to 11)

## 10.1 Depletion

**Eq. 9** is the step at the end of each state in `ToyBWR._cycle` (Appendix B, lines 923–1011); the depletion is `ToyBWR._cycle:depletion` (Appendix B, lines 971–978).  With `control.enabled` and `control.pc` set, the code calls `state_solve` a second time on the predicted end-of-step exposures `E + rpf * dE`, including its own rod search, and depletes with the mean of the start-of-step shape and the predicted end-of-step shape.  Otherwise it depletes with the start-of-step shape.  Because each rodded shape has a mean of 1, the core-average exposure grows by exactly $\Delta E$ per step.  `_cycle` returns the exposures of every state as `E_states`, which the state loop stores, `ToyBWR._cycle:state-loop` (Appendix B, lines 961–968).

`ToyBWR._exposure_at_target` (Appendix B, lines 1013–1026) gives the nodal exposures at the target exposure, `E_target`, by linear interpolation between the two states that enclose it: `ToyBWR._exposure_at_target:interpolation` (Appendix B, lines 1023–1026).  `_cycle` calls it in its `return` statement.

## 10.2 Cycle length

**Eq. 10** and the extrapolations are `ToyBWR._cycle_length` (Appendix B, lines 1028–1076), called as `_cycle_length(keff)`.  It finds, for each loading pattern, the last state whose ARO k-eff is at or above `k_target`, and then takes one of three cases:

1. **That state is not the last one.**  The code interpolates linearly to the next state (Eq. 10): `ToyBWR._cycle_length:interpolation` (Appendix B, lines 1061–1064).
2. **It is the last state.**  The code extrapolates past the last state in two segments, with no upper limit (manual Section 4.7).  It computes `slope`, the slope of the last step made at least 10⁻⁴ per GWd/t downward, and `d`, the distance past the last state at which that slope reaches `k_target`.  If `d` is less than two steps, the length is the last state's exposure plus `d`, exactly as in version 2.1.0.  Otherwise, it is two steps plus the excess k-eff left after two steps, `keff[:, -1] - k_target + 2 * dE * slope`, divided by the steeper of `-slope` and `lin_slope`; the `np.maximum(..., 0.0)` in `past` guards against a negative excess from round-off.
3. **k-eff never reaches the target.**  The code extrapolates back from the state with the largest k-eff with `lin_slope`, which can give a negative length.

Case 2 has no upper limit.  Below (`n_steps` + 2) · `dE`, the cap of version 2.1.0 (880.43 EFPD with 7 steps and 1271.74 EFPD with 11), it gives the 2.1.0 value bit for bit, because `slope` and `d` are computed by the same operations; at and above it, the length is at least that value, and it grows with the k-eff of the last state.  The two segments meet at two steps, so the length is continuous in the k-eff of the last state.  Both extrapolations, cases 2 and 3, are `ToyBWR._cycle_length:extrapolation` (Appendix B, lines 1065–1075).

**Whether and how far the length was extrapolated.**  `_cycle` marks case 2 in `ToyBWR._cycle:extrapolated` (Appendix B, line 982): `ext` is `True` where the last state's k-eff is at or above `k_target`, which is the condition of case 2.  It returns `ext` as `L_extrapolated` and `(L - n_steps * dE) * efpd_per_gwdt`, set to 0.0 where `ext` is `False`, as `L_extrap_efpd`, in its `return` statement.  These two keys add to the result; no other key depends on them.

**Eq. 11** is the factor `ToyBWR.efpd_per_gwdt` (Appendix B, line 479), which `_cycle` applies to give `L_efpd`, in `ToyBWR._cycle:efpd` (Appendix B, lines 1003–1004).  `_cycle` calls `_cycle_length` in `ToyBWR._cycle:cycle-length` (Appendix B, line 979).

# 11. Thermal Limit (Manual Section 4.8; Eq. 12)

**Eq. 12** is `pbpr` in `ToyBWR._cycle` (Appendix B, lines 923–1011): the largest rodded relative power over the counted states (`rpf_max`, held in `rpfm` inside `_cycle`), times `p_assy`, divided by `limits.bundle_power_limit_MWt`.  The counted states are the states up to and including the first one at or past the target exposure.  The code computes their number, `n_lim`, from `target_E` and `dE`, in `ToyBWR._cycle:counted-states` (Appendix B, line 956), and returns it as one value for the call.  With the shipped data, the count is all eight states.  The peak is found in `ToyBWR._cycle:peak-power` (Appendix B, lines 969–970), which gives `rpf_max`; `pbpr` is computed only partly there, because the code takes the ratio to the limit in the `return` statement of `_cycle`.

# 12. Cold Shutdown Margin with the Stuck Rod (Manual Section 4.9; Eq. 13)

The SDM part of `ToyBWR._cycle` (Appendix B, lines 923–1011) implements the manual's Section 4.9 in four steps:

1. **The rodded cold map.**  `ToyBWR.kinf_cold` (Appendix B, lines 678–683) gives the unrodded cold k-inf at BOC, and `ToyBWR._cycle:cold-map` (Appendix B, lines 986–987) builds the map.  The rodded map subtracts `limits.rod_worth_dk_inf` from the nodes of bladed cells only.  The unrodded nodes keep their unrodded cold k-inf.
2. **The worth estimate.**  The importance is `ToyBWR.__init__:importance` (Appendix B, lines 449–450).  For each cell, the score is the sum over its nodes of cold k-inf times `ToyBWR.importance` (Appendix B, line 450), which is $\sum k_\infty^{cold}\phi_0^2$.  The code sets the score of every cell without a blade to $-\infty$.
3. **The stuck rod.**  The stuck-rod choice, with steps 2 to 4, is `ToyBWR._cycle:stuck-cell` (Appendix B, lines 988–998).  The code solves the cold core twice, each time with one of the two highest-scoring cells stuck out: the nodes of that cell take their unrodded cold k-inf.  `k_stuck` is the larger of the two k-eff values.  Because the quarter core is mirror-symmetric, a stuck cell is a symmetric set of one, two or four blades in the full core.
4. **Eq. 13.**  `R` is the largest rise of the hot ARO k-eff above its BOC value over the counted states (Section 11), and `sdm` = 1 − `k_stuck` − `R`.

The cold solves use the cold matrix and bound, start from a flat flux, and go through the seam like every other solve.

In version 2.0.0 the SDM limit does not bind (the manual's Appendix H.2).  The code computes and reports the SDM as before, and the reference loading pattern of every core meets the limit.  A few random loading patterns violate the SDM limit, and every one of them also violates the bundle power limit, so the SDM decides the feasibility of no loading pattern.

# 13. Criteria, Constraints and Violations (Manual Section 4.10; Eq. 14 and 15)

- **Eq. 14** is `shortfall` = max(0, target − `L_efpd`), in EFPD, in `_cycle`.  It is computed only partly in `ToyBWR._cycle:efpd` (Appendix B, lines 1003–1004), which sets `L_efpd` and the target in EFPD; the code takes the difference in the `return` statement.
- **Eq. 15** is `violations`, a (P, 2) array of the normalized bundle power violation and the normalized SDM violation, `ToyBWR._cycle:violations` (Appendix B, lines 999–1002), and `cv`, their sum, which the code takes in the `return` statement.  The limits are `limits.bundle_power_limit_MWt` and `limits.SDM_min`.
- `cost` and `n_fresh` come from the inventory through `evaluate_patterns`, or from the caller of `evaluate_loading`.  If the caller gives neither, `_cycle` computes them from `fresh` (no fresh fuel when `fresh` is `None` too), in `ToyBWR._cycle:fresh-fuel` (Appendix B, lines 943–946).

`toybwr` has no objective functions.  The two ready-made problems, BWR-cost and BWR-margin, are built on the GA side, in the adapter module `ssga.bwr_toy`, from three result keys each: (`shortfall`, `cost`, `cv`) and (`shortfall`, `pbpr`, `cv`).  Any other optimizer builds its own objective from the same keys (Section 17).

`_cycle` builds every key of the manual's Table 7 except the three that `_finish_diagnostics` adds: `n_solve_unconverged`, `search_converged` and `model_version`.

# 14. Batches and Diagnostics (Manual Section 12.2)

## 14.1 What is computed over the batch

Every array of an evaluation has the batch as its first axis.  The code computes all P loading patterns together with numpy array operations: the k-inf maps, the matrix products of every solve, the rod search (over the patterns still searching), the depletion and every limit.  A batch of one is a normal case, and a one-dimensional input to `decode`, `evaluate_patterns` or `evaluate_loading` is a batch of one: the checks, for example `checks._batch` (Appendix C, lines 750–773), add the batch axis.  The only loops over loading patterns' values are the loops over states, over search iterations and over the two stuck-rod candidates.

## 14.2 Why a result can depend on its batch

The stop test of Section 7.2, in `_cheb_v0` (Appendix A, lines 273–323), takes the largest change over the whole batch.  A loading pattern that converges quickly therefore keeps iterating while a slower one in the same batch converges, and its flux ends a little closer to the converged answer than it would alone.  The same loading pattern can then give results that differ at the round-off level, and slightly more for the power shapes, in different batches.  The manual's Section 12.2 states the size.  `evaluate_patterns` and `evaluate_loading` give bit-identical results for the same loading pattern in the same batch.

## 14.3 The diagnostics

`ToyBWR._finish_diagnostics` (Appendix B, lines 559–582), called as `_finish_diagnostics(keff, keff_rod, cap_count)`, adds three keys after `_cycle`:

- `n_solve_unconverged`, kept by `ToyBWR._solve:cap-count` (Appendix B, lines 554–556): the count of capped solves per loading pattern that the seam kept during the call, hot and cold, including the solves of the predictor step.
- `search_converged`, from `ToyBWR._finish_diagnostics:search-converged` (Appendix B, lines 576–580): `True` for each state that needed no rods or whose final rodded k-eff is within `search_tol_dk` of `k_crit`, and `True` everywhere when rod control is off.  It covers the main search of each state, not the search of the predictor step.
- `model_version`, from `ToyBWR._finish_diagnostics:version-stamp` (Appendix B, line 581): the model's identifier, with `.modified` added when `ctl` or `lim` differ from their values at load (Section 16.1).

The diagnostics are additions: no other result changes because of them.

# 15. Errors (Manual Section 8.7)

`ToyBWRInputError` (Appendix C, lines 36–43) is the one exception class for bad inputs.  It is a subclass of `ValueError`, so code that catches `ValueError` also catches it.  A message follows the pattern `<context>: <what> must be <rule>; got <value>`, or keeps the wording of a check that existed before 1.0.0.  A data-file context is the file's base name; a method context names the method, the argument and the data file, for example `ToyBWR.decode(keys) [bwr_toy_data.json]`, built by the private `ToyBWR._ctx` (Appendix B, lines 584–586).

The checks live in three places:

| Family | Where | What it checks |
|---|---|---|
| Load-time | `checks.json_error` (Appendix C, lines 99–110); `checks.check_data` (Appendix C, lines 603–631); `checks._check_descriptors` (Appendix C, lines 312–370); `checks._check_inventory` (Appendix C, lines 443–484); `checks._check_loadings` (Appendix C, lines 529–600) | The JSON syntax and the data-file rules, before any derived value, including the fuel-type descriptors, the inventory's types and the assembly loadings. |
| Load-time, argument | `checks.check_fresh_types` (Appendix C, lines 634–691) | The `fresh_types` argument of `ToyBWR`, after the data-file rules and before any table is built. |
| Load-time, derived | `ToyBWR._validate` (Appendix B, lines 501–519) | Enough candidates for the positions, a valid reference pattern, and k-inf that stays positive within a cycle. |
| Evaluation-time | `checks.as_fuel_type_names` (Appendix C, lines 698–727); `checks.as_keys` (Appendix C, lines 781–804); `checks.as_pattern` (Appendix C, lines 807–834); `checks.as_patterns` (Appendix C, lines 843–872); `checks.as_loading` (Appendix C, lines 875–976); `checks.check_operator` (Appendix C, lines 1010–1025); `checks.check_solve_core` (Appendix C, lines 1028–1070); `checks.check_power_iteration` (Appendix C, lines 1073–1112); `core_data_path` (Appendix A, lines 67–85) | The arguments of each checked entry point (Section 3.3). |
| Command line | `main` (Appendix E, lines 16–104), in `toybwr.cli` | It catches the errors of the data file and the key file, prints one line `error: <type>: <message>` on the error stream and returns 2. |

**The checks of version 2.1.0.**  Version 2.1.0 adds four groups of checks and changes one message.  Each one stops with `ToyBWRInputError` before any physics is computed, and the manual's Section 8.7 lists every message.

- **Descriptors.**  `checks._check_descriptors` (Appendix C, lines 312–370) runs inside `check_data`, right after the checks of the fuel-type curve keys.  It applies only to a described fuel type, a type with at least one key of `checks.DESCRIPTOR_KEYS` (Appendix C, line 301) or a `library` key, so a data file of version 2.0.0 is still accepted.  It takes the types in sorted order and stops at the first rule broken: all three descriptors present; `library` true or false; the enrichment in (0, 20]; `n_gd_rods` an integer of 0 or more; the Gd2O3 content in [0, 20], or `null` only for a type with gadolinia rods; no gadolinia in one descriptor means none in the other; a type without gadolinia has `E_bo` 0, and a type with gadolinia has `E_bo` above 0 and `k_peak` above `k0`; a price above 0.  The private helper `checks._j` (Appendix C, lines 304–309) prints a value in a message as the data file writes it (`null`, `true`, `false`).
- **The single-mode curve.**  The last rule of `_check_descriptors` requires `k_peak` to equal `k0` exactly when `E_bo` is 0.  The test is exact because the generator of the library writes the same number to both keys, and any other value would make `kinf_two_mode` jump at zero exposure.
- **The inventory's types.**  `checks._check_inventory` (Appendix C, lines 443–484) refuses an inventory entry whose type is a library type, and its message for an undefined type lists the types the inventory may use, which are the non-library types: `bwr_toy_data.json: inventory[17].type 'C' is not a defined fuel type (the inventory may use: A, B)`.  For a data file without `library` keys, that list holds every defined type, as in version 2.0.0.
- **The choice of fresh types.**  `checks.check_fresh_types` refuses a choice that is not `None`, `"all"` or a list or tuple of names, a single name not in a list, an empty list, an element that is not a string, a name that is not a fuel type of the data file (the message lists every defined type), a name given twice, and a data file whose inventory has no fresh entry.  Where the choice is `"all"` written in other letter case, or a list whose only name is `"all"` in any letter case and is not a defined fuel type, the message gives a hint (`did you mean 'all'?`, or `give 'all' on its own, not in a list`) instead of the hint to put one name in a list or the list of defined types; a longer list keeps the list of defined types.  Its context is `ToyBWR(fresh_types) [<data file>]`.  On the command line, `main` (Appendix E, lines 16–104) first refuses an empty name in `--fresh-types` and the combination with `--reference`, and then leaves the other checks to `check_fresh_types`.
- **A fresh position under a choice.**  `ToyBWR.evaluate_loading` (Appendix B, lines 850–895) passes `ToyBWR._selection` (Appendix B, line 487) to `checks.as_loading` (Appendix C, lines 875–976) as its keyword `fresh_types`.  When that is not `None` and the caller gives `fresh`, every position marked fresh must hold one of the problem's fresh types.  On the default problem this check does not run, so no call of version 2.0.0 is checked differently.

The developers added these checks by the steps below, and each has its tests in `toybwr/tests/test_fuel_library.py` (Section 18).

**The checks of version 2.2.0.**  Version 2.2.0 adds the checks of the assembly loadings, at load time and on the argument of `fuel_loadings`.  The manual's Section 8.7 lists every message.

- **The loadings at load time.**  `checks._check_loadings` (Appendix C, lines 529–600) runs last in `check_data`, so it can rely on valid curve keys, descriptors and `cycle.assembly_mass_tHM`.  A data file with no `loading_basis` and no loading key, such as every data file of versions 2.0.0 and 2.1.0, passes untouched.  Otherwise it checks, in order, that `loading_basis` is an object with both keys, a height above 0 and a whole number of rods above 0; then, for each fuel type in sorted order, that no loading appears without a basis, that both loadings are present, that the type is described, that its `gd2o3_wt_pct` is a number rather than `null`, that it has no more gadolinia rods than the basis has rods, and that each loading is a number of 0 or more.  Only when all of these pass does it compare each stored loading with `checks.loadings_from_descriptors` (Appendix C, lines 499–526) and stop if they differ by more than `checks.LOADING_TOL` (Appendix C, line 496), 1 × 10⁻⁶ kg/m.  The message prints the computed value rounded to six decimals.
- **The argument of `fuel_loadings`.**  `checks.as_fuel_type_names` (Appendix C, lines 698–727) accepts `None` or a list or tuple of names defined in the data file and returns the names sorted and without duplicates.  It refuses a single name not in a list, with a hint to write it in one, another kind, an element that is not a string, and a name the data file does not define, with the list of every defined name.  `ToyBWR.fuel_loadings` (Appendix B, lines 640–668) checks its argument first and the presence of `loading_basis` second.

Their tests are in `toybwr/tests/test_loadings.py` (Section 18).

A missing file raises `OSError`, not `ToyBWRInputError`.  Settings changed in `ctl` or `lim` after the model is built are not checked; the `.modified` suffix of `model_version` shows the change (Section 16.1).

**How to add a check.**

1. Write the check as a function in `checks.py` that takes the input and a context, and returns the input in the form the model computes with, or raises `ToyBWRInputError` with a message in the pattern above.  `checks._fail` (Appendix C, lines 61–63) raises it with the context in front; `checks.as_keys` (Appendix C, lines 781–804) is a short example to copy.
2. Call it once, at the start of the checked entry point, before the unchecked core.  Do not add a check to a function of the hot path (Section 3.3), and do not test one condition in two places.
3. Add a test to `toybwr/tests/test_errors.py` that builds the bad input and checks the message.
4. Add the message to the manual's Section 8.7.

A new check changes no number of a valid input, so the regression lock must still pass (Section 16).

# 16. Version, Identifier, Baseline and Lock (Manual Section 8.6 and the Manual's Appendix H)

## 16.1 The version and the identifier

- `MODEL_VERSION` (Appendix D, line 24) (also `__version__` (Appendix D, line 25), the same object) is the model version, "2.2.0", a minor version: it adds to the interface (the assembly loadings, `fuel_loadings` and two result keys) and, with the project lead's approval, moves the cycle lengths that reached the cap of version 2.1.0 (Section 16.4).
- `data_sha256` (Appendix D, lines 39–58), called as `data_sha256(data)`, hashes the data file's values in a fixed JSON form, leaving out its `about` text.
- `RELEASED_DATA_SHA256` (Appendix D, lines 32–36) maps each released file name to its hash.
- The private `version._identifier` (Appendix D, lines 61–82) builds `bwr-toy-<MODEL_VERSION>+data.<12 hex>[.types.<12 hex>][.local]`.  The selection part `.types.<12 hex>` is present only for a model built with a choice of fresh types: its hex is the first 12 characters of the SHA-256 of the sorted, expanded names joined by commas, so the same set of names always gives the same identifier.  `.local` marks a data file whose hash is not in `RELEASED_DATA_SHA256`.  The default problem has no selection part, so its identifier keeps the 2.0.0 form, for example `bwr-toy-2.2.0+data.ad4809074f80`; with `fresh_types=["E45G4"]` it is `bwr-toy-2.2.0+data.ad4809074f80.types.0df3d3f8e58a`.  Version 2.2.0 replaced every hash of `RELEASED_DATA_SHA256`, because the data files hold the loadings, so a data file of version 2.1.0 is now reported as `.local`.  `ToyBWR.__init__` stores it as `ToyBWR.version` (Appendix B, line 494), with `ToyBWR.data_sha256` (Appendix B, line 492), `ToyBWR.data_path` (Appendix B, line 491) and `ToyBWR.data_is_released` (Appendix B, line 493).
- `ToyBWR._finish_diagnostics` (Appendix B, lines 559–582) adds `.modified` to a result's `model_version` when `ctl` or `lim` differ from their copies at load, `ToyBWR._ctl0` (Appendix B, line 495) and `ToyBWR._lim0` (Appendix B, line 496).

## 16.2 The baselines

The regression baselines are stored per model version in `toybwr/tests/data/`, as pairs `bwr_toy_regression_baseline_<label>.npz` (the outputs) and `.json` (their metadata and the command-line text).  The baselines of earlier versions stay there.  Version 2.2.0 reads `_2.2.0`.  Its arrays equal those of `_2.1.0` byte for byte, except `L_efpd` on the loading patterns whose cycle length reached the cap of version 2.1.0, and it adds the arrays of `L_extrapolated` and `L_extrap_efpd` (Section 16.3).  The folder also holds the stored set of difficult loading patterns (`bwr_toy_adversarial_set.npz`) and the batch set (`bwr_toy_batch_set.json`).  Do not edit these files: the tests fail if they change.

## 16.3 The lock

The **regression lock** re-evaluates every stored case and compares each output with the baseline that the running `MODEL_VERSION` selects.  Two tests read the same baseline:

- the model-side lock, `toybwr/tests/test_regression.py`, which calls `toybwr` only and requires bit-identical outputs; and
- the GA-side lock, `tests/test_bwr_toy_regression.py` in the repository, which calls the model through `ssga.bwr_toy` and also covers the two ready-made problems and the command-line text.

The lock covers the default problem only.  A choice of fresh types makes a new problem with its own identifier, not a new version of an old one, and `toybwr/tests/test_fuel_library.py` holds the physics of a chosen problem to that of the default problem instead (Section 18).

**How the developers made the 2.1.0 lock.**  Version 2.1.0 moves no number, but the readers choose the baseline by `MODEL_VERSION`, so it needs its own baseline.  The developers made it in two commits:

1. The first commit changed the code, the data files and `MODEL_VERSION`.  At that commit the lock stops with the message that there is no regression baseline for model version 2.1.0, by design.
2. From a clean checkout of that commit, the developers generated the `_2.1.0` pair with the unchanged generator script, `tests/make_bwr_regression_baseline.py`, and compared it with `_2.0.0`: every array byte-identical (same names, shapes, data types and bytes), and only the identifier, the model version, the data hashes, the commit, the date, the decision text and the environment fields different.  The seeds, the case list and the command-line text are equal.
3. The second commit added the `_2.1.0` pair only.  From that commit on, both locks pass against `_2.1.0`.

The earlier baselines stay unchanged.  A permanent test, `test_t6_identity_of_the_2_1_0_baseline` in `toybwr/tests/test_fuel_library.py`, keeps checking that the arrays of `_2.1.0` and `_2.0.0` are byte-identical.  Its second half, that the data hashes of `_2.1.0` equal `RELEASED_DATA_SHA256`, holds only while the running version is 2.1.0, so it skips on version 2.2.0.

**How the developers made the 2.2.0 lock.**  Version 2.2.0 moves numbers, so the developers made it in three commits, each of which the suites check:

1. The first commit added the assembly loadings, the data files that hold them and their checks, as an intermediate version, 2.2.0-dev.1.  A candidate baseline generated from it had every array byte-identical to `_2.1.0`, so the loadings move no number.
2. The second commit changed the extrapolation, added the two result keys and their lock tolerances in `lock_limits.py`, and set `MODEL_VERSION` to 2.2.0.  At that commit the lock stops by design, because there is no `_2.2.0` baseline.
3. The third commit added the `_2.2.0` pair, generated from the second commit with `tests/make_bwr_regression_baseline.py`, and the permanent test at the end of `toybwr/tests/test_extrapolation.py`, `test_x12_2_2_0_against_2_1_0`.  That test checks, against `_2.1.0`, that only `L_efpd` of the loading patterns at the old cap moved, that every moved value is at least the old cap and equals the rule of Section 10.2, and that every other array is byte-identical.  `test_x11_cli_text_moves_only_in_capped_lengths` does the same for the command-line text.

`toybwr/tests/lock_limits.py` holds, in one place, the lock tolerances, the reproducibility limit of each locked output and the comparison helper that both locks use to report a difference.  The user guide's section "Check the model is healthy" explains each message.

## 16.4 When a change moves numbers

A change **moves numbers** if any locked output is no longer bit-identical to the baseline of the running version.  If your change does that:

1. Give the model a new version: bump `MODEL_VERSION` in `version.py` by the rules of semantic versioning that the rest of this step gives (the manual's Section 8.6 defines the MAJOR.MINOR.PATCH form).  A change that moves any output beyond its reproducibility limit (`lock_limits.py`) needs a new MAJOR version.  A MINOR version adds to the interface (a new function, option, attribute or result key) and keeps every output within those limits.  A PATCH version moves no number.  If a data file changes, update `RELEASED_DATA_SHA256` too.
2. Make a new baseline for the new version with the repository's generator script, `tests/make_bwr_regression_baseline.py`, and keep the old baselines.
3. Write a before/after report: which outputs moved, by how much, on which cores and loading patterns, and why.
4. Get the project lead's approval, since the project lead owns the model's goals and decides its open questions, before the change is merged.
5. Update the numbers that the manual quotes and the manual's Appendix H, and update this programmer's manual.

Version 2.2.0 is a MINOR version that moves numbers: the project lead approved that its new cycle lengths, which leave every other output byte-identical, go out in a minor release.  Its before/after report is the manual's Appendix H.9.

A change that moves **no** number, such as a refactor, a new check or a faster method with identical arithmetic, keeps the version and the baseline, and must show that the lock passes unchanged, on both sides.

# 17. Adding a New Optimizer

`toybwr` imports no optimizer code, and any optimizer can use it.  Follow these steps.

1. **Build the model** once, for the core you want:

   ```python
   import toybwr
   m = toybwr.ToyBWR(toybwr.core_data_path(240))
   ```

   The class is `ToyBWR` (Appendix B, lines 337–1076), and `core_data_path` (Appendix A, lines 67–85) gives the path of a shipped data file by core size.  `ToyBWR` is not thread-safe: one instance must not evaluate in two threads at once, because it keeps the count of capped solves of an evaluation on the instance.  To evaluate in parallel, use processes, each with its own instance, as the developers' GA harness does.

2. **Choose how your optimizer encodes a loading pattern.**
   - As real vectors: give `m.decode` a (P, `m.n_cand`) array of keys (Section 5; `ToyBWR.decode` (Appendix B, lines 589–607)).
   - As candidate ids: give `m.evaluate_patterns` a (P, `m.n_pos`) array of distinct ids, one per position in the order of `m.nodes` (`ToyBWR.evaluate_patterns` (Appendix B, lines 831–848)).
   - As fuel types and exposures: give `m.evaluate_loading` the (P, `m.n_pos`) arrays `t` and `E0`, and, if you want cost and fresh counts, `fresh`, `cost` and `n_fresh` (`ToyBWR.evaluate_loading` (Appendix B, lines 850–895)).
3. **Evaluate a batch in one call.**  One call with P loading patterns is much faster than P calls with one, because every solve treats the batch in one matrix product (Section 14).
4. **Read the scoring keys** of the result dictionary: `shortfall` (Eq. 14), `cv` (Eq. 15), and for a secondary objective `cost` or `pbpr`.  Check `n_solve_unconverged` and `search_converged` (Section 14.3) if you want to treat a non-converged evaluation differently.
5. **Record `model_version`** with every result you keep, so that results of different models or data files are never mixed.

The following example is a short random search on keys.  It starts from 20 random loading patterns, then tries 20 small changes of the best one per round, and keeps the best healthy loading pattern by its shortfall, with a large penalty on any violation.  Run it from the repository root:

```python
import numpy as np
import toybwr

m = toybwr.ToyBWR(toybwr.core_data_path(240))
rng = np.random.default_rng(1)
best_keys, best_score = None, np.inf

for generation in range(10):
    if best_keys is None:                              # first batch: 20 random loadings
        keys = rng.random((20, m.n_cand))
    else:                                              # later batches: 20 mutants of the best
        keys = best_keys + 0.02 * rng.standard_normal((20, m.n_cand))
    r = m.evaluate_patterns(m.decode(keys))            # one call for the whole batch
    healthy = (r["n_solve_unconverged"] == 0) & r["search_converged"].all(axis=1)
    score = np.where(healthy, r["shortfall"] + 1000.0 * r["cv"], np.inf)
    i = int(np.argmin(score))
    if score[i] < best_score:
        best_keys, best_score = keys[i].copy(), float(score[i])
    print(generation, round(best_score, 1))

print("model:", r["model_version"])
best = m.evaluate_patterns(m.decode(best_keys))
print("L_efpd", round(float(best["L_efpd"][0]), 1), "cv", round(float(best["cv"][0]), 3))
```

It prints the best score of each round, then the identifier and the best loading pattern's cycle length and violation.  It runs in under a second.  On version 2.2.0 it prints:

```
0 82.9
1 82.9
2 82.9
3 82.9
4 82.9
5 82.9
6 79.8
7 79.8
8 78.3
9 74.3
model: bwr-toy-2.2.0+data.ad4809074f80
L_efpd 545.7 cv 0.0
```

The best score holds for six rounds and then falls as the mutants find better loading patterns.  The best loading pattern is feasible but 74.3 EFPD short of the target: a short random search is a test of the interface, not a good optimizer.

**What not to rely on.**

- Private names (any name that starts with an underscore, such as `_solve`, `_SOLVERS`, `_node_bladed` or `_cell_assemblies`).  They can change in any version.
- The batch composition at the round-off level.  The same loading pattern can give slightly different power shapes in different batches (Section 14.2).  If your optimizer compares one loading pattern across calls, compare within a tolerance, or evaluate the loading patterns you compare in one batch.
- The order of the keys of the result dictionary, and any key not in the manual's Table 7.

**Where the GA-side adapter fits.**  The repository's genetic-algorithm harness reaches the model through the adapter module `ssga.bwr_toy`, which re-exports the model's names (the same objects, not copies) and holds the GA glue: a cached model, the two objective functions, the BWR-cost and BWR-margin problems and their registration.  A new optimizer outside that harness does not need the adapter: import `toybwr` directly.  If your optimizer is to run inside the harness, add it there, and leave `toybwr` unchanged.

# 18. The Tests

Run the model's own tests from the repository root:

```
python -m pytest toybwr/tests
```

To run one file, give its path, for example `python -m pytest toybwr/tests/test_cycle.py`.  The tests import only `toybwr`: `conftest.py` stops the run if the GA package is already imported, and blocks its import for the rest of the run, so that a pass shows that the model stands alone.  On version 2.2.0, the whole set gives 555 passed and 10 skipped, and it took about 45 s in one measured run on a shared machine.  The repository's own suite, `python -m pytest tests`, holds the GA-side lock and the adapter tests.

Table: **Table 2.**  The files of `toybwr/tests/`.  The times are from one run of each file on version 2.0.0, on one core of a shared machine, except those of `test_fuel_library.py`, which is from version 2.1.0, and of `test_loadings.py` and `test_extrapolation.py`, which are from version 2.2.0.

| File | What it checks | Time |
|---|---|---|
| `conftest.py` | Not a test: it sets up the path and blocks the GA package. | — |
| `lock_limits.py` | Not a test: the lock tolerances, the reproducibility limits and the comparison helper (Section 16.3). | — |
| `test_physics.py` | The diffusion solve against the benchmark values of the verification, and the flux check on the stored set of difficult loading patterns. | about 17 s |
| `test_cycle.py` | Relations that must hold for any loading pattern: the critical search, depletion, cycle length, thermal limit, SDM, rod symmetry, the control cells, the encoding, the result keys and shapes, and determinism.  It also checks that `search_converged` reports truthfully the one rod search of the test set that misses its tolerance in the "sequence" mode (Section 9.4). | about 5 s |
| `test_regression.py` | The model-side regression lock: every stored case, bit-identical to the baseline of the running version. | about 3 s |
| `test_control_cells.py` | The control cells, rod groups and never-rodded nodes of each core against a map built independently of the model's cell rule. | under 1 s |
| `test_batch_dependence.py` | The batch effect stays within its bound. | about 1 s |
| `test_errors.py` | Every input check of version 2.0.0 and its message, with the version 2.1.0 wording of the message for an undefined inventory type. | about 1 s |
| `test_fuel_library.py` | New in version 2.1.0.  The fuel-type library in each data file (the 42 types, their keys, descriptors and curves, A and B unchanged); the default problem against the 2.0.0 inventory; the identity of the `_2.1.0` and `_2.0.0` baselines; the types, candidates and identifier under a choice of fresh types; the physics of a chosen problem against the default problem; the depletion window of each kind of choice (7 or 11 steps) and the results it lengthens; the new checks and messages, including the hints for `"all"`; and `--fresh-types` on the command line. | about 7 s |
| `test_loadings.py` | New in version 2.2.0.  The assembly loadings in each data file: both keys and the basis present, every value equal to the formulas, A and B with their Gd2O3 content, a hand check of type A; every load-time check and message, values moved by 4 × 10⁻⁷ kg/m still accepted, and a data file of version 2.1.0 still loading; `fuel_loadings` with every choice, its lists, duplicates and copies, and its messages. | under 1 s |
| `test_extrapolation.py` | New in version 2.2.0.  The two-segment rule of the cycle length against hand values, the 2.1.0 line below the old cap, continuity at two steps, no length below the old cap, the flag and the distance, their types and shapes, `shortfall` and the other results unchanged; and, at its end, the permanent comparison of `_2.2.0` with `_2.1.0` and of the command-line text (Section 16.3). | about 6 s |
| `test_cli.py` | The command line: options, table, version line, errors and exit codes. | about 2 s |
| `test_data_files.py` | Every shipped data file loads and meets every load-time rule. | under 1 s |
| `test_isolation.py` | Importing and using `toybwr` loads no GA code, also in a new process, on the command line and, from version 2.1.0, with `fresh_types="all"`. | about 1 s |
| `test_version.py` | The version, the identifier grammar (from version 2.1.0 with the selection part), the data hashes and the choice of baseline by version. | about 1 s |
| `test_final_baseline_metadata.py` | The metadata of the 2.0.0 baseline.  Its one test of the running version skips on versions 2.1.0 and 2.2.0. | under 1 s |
| `test_step_baseline_metadata.py` | The metadata of the baselines of the developers' intermediate steps before 2.0.0, which the folder keeps. | under 1 s |

**Which tests to extend.**

| Kind of change | Extend |
|---|---|
| Physics (an equation, a data key, the depletion, the limits) | `test_cycle.py`, and the lock (Section 16.4) |
| Solve method or solver seam | `test_physics.py` (the flux check on every map) and `test_batch_dependence.py` |
| Control cells or rod search | `test_control_cells.py` and `test_cycle.py` (the four places of Section 8.2) |
| Input checks | `test_errors.py` |
| Command line | `test_cli.py` |
| Version, identifier or data files | `test_version.py` and `test_data_files.py` |
| Fuel-type library, choice of fresh types, their checks or `--fresh-types` | `test_fuel_library.py` |
| Assembly loadings, their basis, their checks or `fuel_loadings` | `test_loadings.py` |
| Cycle length past the depletion window, `L_extrapolated` or `L_extrap_efpd` | `test_extrapolation.py` and `test_cycle.py` |

# 19. Equation and Method Map

Table 3 maps each numbered equation of the manual, and each unnumbered method of its Sections 4.1 to 4.10, to the code.  The last three rows map the fuel-type library and its assembly loadings (the manual's Appendix J) and the choice of fresh types (manual Section 8.1).  "P" is the batch size; all per-position arrays are in the order of `nodes`.

Table: **Table 3.**  Equation and method map.

| Manual | What it states | Code | Appendix, lines | Inputs → outputs (names, shapes) | How the code realises it | Notes |
|---|---|---|---|---|---|---|
| 4.1, method | The quarter-core outline and its nodes | `ToyBWR.__init__` (`mask`); `build_operator` (`nodes`) | `ToyBWR.__init__` (Appendix B, lines 364–499); `ToyBWR.mask` (Appendix B, line 400); `build_operator` (Appendix A, lines 123–159); `ToyBWR.nodes` (Appendix B, line 411) | `geometry.quarter_row_lengths` → `mask` 2D bool, `nodes` (`n_pos`, 2) | Fills each row of `mask` from the symmetry plane outward; numbers the fuel nodes row by row. | Section 4.1. |
| 4.1, method | Loading order, center outward | `ToyBWR.__init__` (`order`) | `ToyBWR.order` (Appendix B, line 420) | `nodes` → `order` (`n_pos`,) | Sorts by the distance of the node center from the core center, then by row, then by column. | The distance is rounded to six decimals before the sort. |
| 4.1, method | Control cells around blades centered on the core; a cell with fewer than four assemblies has no blade | `ToyBWR.__init__` (`cell`, `n_cells`, `cell_onehot`, `cell_size`, `cell_bladed`) | `ToyBWR.cell` (Appendix B, line 425); `ToyBWR.n_cells` (Appendix B, line 426); `ToyBWR.cell_onehot` (Appendix B, line 427); `ToyBWR.cell_size` (Appendix B, line 428); `ToyBWR.cell_bladed` (Appendix B, line 435) | `nodes`, `geometry.control_cell` → `cell` (`n_pos`,), `cell_bladed` (`n_cells`,) | Block $(\lfloor (r+1)/2 \rfloor, \lfloor (c+1)/2 \rfloor)$; bladed if the cell holds four full-core assemblies. | Section 8.1. |
| 4.2, method | Random-key decoding | `ToyBWR.decode` | `ToyBWR.decode` (Appendix B, lines 589–607) | keys (P, `n_cand`) → ids (P, `n_pos`) | Stable sort of each row; the first `n_pos` candidates go to the positions in `order`. | Ties go to the lower candidate index; any real value is allowed. |
| 4.2, method | Encoding a pattern as keys | `ToyBWR.encode`, `ToyBWR.reference_keys` | `ToyBWR.encode` (Appendix B, lines 609–622); `ToyBWR.reference_keys` (Appendix B, lines 624–638) | ids (`n_pos`,) → keys (`n_cand`,) | Loaded candidates get 0.01 to 0.5 in loading order, the others 0.6 to 0.99. | Not in the manual's equations; any such vector decodes back. |
| 4.3, Eq. 1 | Two-mode hot k-inf against exposure | `kinf_two_mode`; `ToyBWR.kinf_hot` | `kinf_two_mode` (Appendix A, lines 92–107); `ToyBWR.kinf_hot` (Appendix B, lines 671–676) | `t`, `E` (any shape) → hot k-inf (same shape) | Both branches computed, one picked with `numpy.where`; parameters looked up in `tp`. | The rising slope is set to 0 when $E_{bo} = 0$. |
| 4.3, Eq. 2 | Cold k-inf | `ToyBWR.kinf_cold` | `ToyBWR.kinf_cold` (Appendix B, lines 678–683) | `t`, `E` → cold k-inf (same shape) | Hot k-inf plus `cold_swing0` minus `cold_swing_slope` × E. | — |
| 4.4, Eq. 3 | One-group finite-difference balance | `build_operator` (`A`); `ToyBWR.__init__` (`Ainv_hot`, `Ainv_cold`) | `build_operator` (Appendix A, lines 123–159); `ToyBWR.Ainv_hot` (Appendix B, line 413); `ToyBWR.Ainv_cold` (Appendix B, line 413) | `mask`, `params` → `A` (n, n), `nodes` (n, 2) | Identity plus $L^2/h^2$ coupling to each fuel neighbor, nothing on a symmetry face, $\beta_{out}$ on an outer face; inverted once at load. | The matrix is the operator divided by $\Sigma_a h^2$; $L^2 = D/\Sigma_a$. |
| 4.4, Eq. 4 | Albedo boundary coefficient | `_albedo_coeff`, used in `build_operator` | `_albedo_coeff` (Appendix A, lines 110–120); `build_operator` (Appendix A, lines 123–159) | `D`, `sigma_a`, `h`, `albedo` → $\beta_{out}$ (number) | $\gamma = (1-\alpha)/[2(1+\alpha)]$, $d = 2D/h$, $\beta_{out} = d\gamma/[(d+\gamma)\Sigma_a h]$. | 0 for $\alpha = 1$. |
| 4.4, Eq. 5 | Eigenvalue by power iteration | `_cheb_v0` through `ToyBWR._solve` (evaluations); `power_iteration` / `_power_iteration` (plain, for your own calls) | `_cheb_v0` (Appendix A, lines 273–323); `ToyBWR._solve` (Appendix B, lines 521–557); `power_iteration` (Appendix A, lines 171–187); `_power_iteration` (Appendix A, lines 190–228) | `Ainv` (n, n), `kin` (P, n), `phi0` → `keff` (P,), `phi` (P, n) | Batched update $y = (v \cdot k_\infty)\mathbf{A}^{-1}$, sum-1 flux, Chebyshev weights from $\beta$; stop when the largest change over the batch, times n, is below the tolerance; warm starts. | The stop test is shared by the batch (Section 14.2); the cap is 5000; evaluations use a tolerance of 1 × 10⁻⁶. |
| 4.4, method | Standalone solve of a k-inf map | `solve_core` | `solve_core` (Appendix A, lines 231–262) | `kinf_map` (nx, ny) or (P, nx, ny) → `keff`, flux map, power map | Builds and inverts its own matrix; plain power iteration with a tolerance of 1 × 10⁻¹⁰. | Uses neither the seam nor Chebyshev acceleration. |
| 4.5, Eq. 6 | Haling target shape | `ToyBWR.haling_shape` (`p_haling`) | `ToyBWR.haling_shape` (Appendix B, lines 709–726); `ToyBWR._cycle:haling-target` (Appendix B, line 960) | `t`, `E0` (P, `n_pos`) → shape (P, `n_pos`), mean 1 | 60 damped fixed-point iterations with a damping factor of 0.1 from a flat shape, each with one batched ARO solve. | No stop test; a fixed number of iterations. |
| 4.5, method | Rod groups with octant symmetry | `ToyBWR.__init__` (`cell_group`, `n_groups`, `group_onehot`) | `ToyBWR.cell_group` (Appendix B, line 445); `ToyBWR.n_groups` (Appendix B, line 446); `ToyBWR.group_onehot` (Appendix B, line 447) | `cell_bladed`, the diagonal mirror → `cell_group` (`n_cells`,) | Each bladed cell is paired with its mirror across the diagonal; an assertion checks the symmetry. | `cell_group` is −1 and the `group_onehot` row is zero for a cell without a blade. |
| 4.5, method | Rod order by $\kappa_g$ (or by power or k-inf) | `ToyBWR.critical_search` | `ToyBWR.critical_search` (Appendix B, lines 728–808) | ARO power (P, `n_pos`), `p_target` → group keys (P, `n_groups`) | Group means over the nodes of each group's cells; divided by the largest key in "ceiling" mode. | Node means, not weighted by full-core multiplicity (Section 8.3). |
| 4.5, Eq. 7 | Insertion fraction per group | `ToyBWR.rod_fraction`; $x$ from `ToyBWR.critical_search` | `ToyBWR.rod_fraction` (Appendix B, lines 685–707); `ToyBWR.critical_search` (Appendix B, lines 728–808) | `x` (P,), `rank` (P, `n_groups`) → fractions (P, `n_pos`) | Clip of $(\kappa_g/\kappa_{max} - 1 + x)/w$; spread to the nodes of each group's cells. | Multiplied by the private node flag, so unrodded nodes get 0. |
| 4.5, method | Sequence mode | `ToyBWR.rod_fraction`, `ToyBWR.critical_search` | `ToyBWR.rod_fraction` (Appendix B, lines 685–707); `ToyBWR.critical_search` (Appendix B, lines 728–808) | `x` (P,), ranks (P, `n_groups`) → fractions (P, `n_pos`) | $f_g = \mathrm{clip}(x - r_g, 0, 1)$; the ranks come from a stable sort of the keys; the upper end of $x$ is `n_groups`. | Not shipped; for testing. |
| 4.5, Eq. 8 | Rodded hot k-inf | `ToyBWR.critical_search` (`kin - W * rod_fraction(...)`) | `ToyBWR.critical_search` (Appendix B, lines 728–808) | `kin`, fractions (P, `n_pos`) → rodded k-inf (P, `n_pos`) | Subtracts `control.rod_worth_hot_dk_inf` times the fraction. | — |
| 4.5, method | Critical search for $x$ | `ToyBWR.critical_search`; `ToyBWR.state_solve` | `ToyBWR.critical_search` (Appendix B, lines 728–808); `ToyBWR.state_solve` (Appendix B, lines 810–829) | `kin`, `phi_aro`, `keff_aro`, `x0` → `x`, `keff`, `phi`, `f_node` | Regula falsi with the Illinois variant on the patterns still searching; extrapolation with a factor of 1.1 before a bracket; first guess clipped to [5% of the upper end, upper end]. | Tolerance `search_tol_dk`, at most `max_iter` iterations; the result is in `search_converged`. |
| 4.6, Eq. 9 | Predictor-corrector depletion | `ToyBWR._cycle` (through `state_solve`) | `ToyBWR._cycle` (Appendix B, lines 923–1011); `ToyBWR.state_solve` (Appendix B, lines 810–829) | `E` (P, `n_pos`), `rpf` → next `E` | A second `state_solve` at `E + rpf * dE`, with its own search; depletes with the mean of the two shapes. | Without `control.pc`, depletes with the start-of-step shape. |
| 4.6, method | Exposures at the target | `ToyBWR._exposure_at_target` (`E_target`) | `ToyBWR._exposure_at_target` (Appendix B, lines 1013–1026); `ToyBWR._exposure_at_target:interpolation` (Appendix B, lines 1023–1026) | `E_states` (P, S+1, `n_pos`) → (P, `n_pos`) | Linear interpolation between the two states that enclose `target_E`. | — |
| 4.7, Eq. 10 | Cycle length by interpolation | `ToyBWR._cycle_length` | `ToyBWR._cycle_length` (Appendix B, lines 1028–1076) | `keff` (P, S+1) → L (P,), GWd/t | Last state at or above `k_target`, linear to the next; at the end, the two-segment extrapolation with no upper limit; or back from the peak with `lin_slope`. | The extrapolations are in the manual's text, not in Eq. 10; the two-segment rule is the unnumbered equation of the manual's Section 4.7. |
| 4.7, method | Whether and how far the cycle length was extrapolated | `ToyBWR._cycle` (`L_extrapolated`, `L_extrap_efpd`) | `ToyBWR._cycle:extrapolated` (Appendix B, line 982) | `keff` (P, S+1), L (P,) → `L_extrapolated` (P,), `L_extrap_efpd` (P,), EFPD | `keff[:, -1] >= k_target`; `(L - n_steps * dE) * efpd_per_gwdt`, 0.0 where not extrapolated. | New in version 2.2.0; set in the `return` statement. |
| 4.7, Eq. 11 | EFPD conversion | `ToyBWR.__init__` (`efpd_per_gwdt`); `ToyBWR._cycle` (`L_efpd`) | `ToyBWR.efpd_per_gwdt` (Appendix B, line 479); `ToyBWR._cycle` (Appendix B, lines 923–1011); `ToyBWR._cycle:efpd` (Appendix B, lines 1003–1004) | L (P,) → `L_efpd` (P,) | Multiplies by 1000 × `assembly_mass_tHM` / `assembly_power_MWt`. | `target_E` is the target in EFPD divided by the same factor. |
| 4.8, Eq. 12 | Peak bundle power ratio | `ToyBWR._cycle` (`rpfm`, `pbpr`, `rpf_max`) | `ToyBWR._cycle` (Appendix B, lines 923–1011); `ToyBWR._cycle:peak-power` (Appendix B, lines 969–970) | `rpf_states` (P, S+1, `n_pos`) → `pbpr` (P,) | Running maximum of the rodded relative power over the counted states, times `p_assy`, over the limit. | The manual's maximum over s is taken over s < `n_lim`; all eight states with the shipped data.  The `peak-power` step finds the peak; the ratio to the limit is taken in the `return` statement of `_cycle`. |
| 4.9, method | Stuck-rod choice | `ToyBWR._cycle` (`importance`, the score) | `ToyBWR._cycle` (Appendix B, lines 923–1011); `ToyBWR.importance` (Appendix B, line 450) | cold k-inf (P, `n_pos`) → two stuck cells per pattern | Score $\sum k_\infty^{cold}\phi_0^2$ per cell; $-\infty$ for a cell without a blade; two highest solved. | A stuck cell is a symmetric set of 1, 2 or 4 blades; plain sum over nodes. |
| 4.9, Eq. 13 | Shutdown margin | `ToyBWR._cycle` (rodded cold map, `k_stuck`, `R`, `sdm`) | `ToyBWR._cycle` (Appendix B, lines 923–1011); `ToyBWR._cycle:stuck-cell` (Appendix B, lines 988–998) | cold k-inf, `keff` → `sdm`, `R`, `k_stuck` (P,) | Cold worth on bladed nodes only; two cold solves through the seam; `R` from the ARO k-eff. | `R` is taken over s < `n_lim`. |
| 4.10, Eq. 14 | Cycle-length shortfall | `ToyBWR._cycle` (`shortfall`) | `ToyBWR._cycle` (Appendix B, lines 923–1011); `ToyBWR._cycle:efpd` (Appendix B, lines 1003–1004) | `L_efpd` (P,) → `shortfall` (P,) | max(0, target − `L_efpd`). | The `efpd` step sets `L_efpd` and the target in EFPD; the difference is taken in the `return` statement of `_cycle`. |
| 4.10, Eq. 15 | Constraint violation | `ToyBWR._cycle` (`violations`, `cv`) | `ToyBWR._cycle` (Appendix B, lines 923–1011); `ToyBWR._cycle:violations` (Appendix B, lines 999–1002) | `pbpr`, `sdm` (P,) → `violations` (P, 2), `cv` (P,) | The two normalized violations and their sum. | The objectives BWR-cost and BWR-margin are built in `ssga.bwr_toy`, not in `toybwr`. |
| J, method | Fuel-type library: descriptors that agree with each other and with the curve | `checks.check_data` through `checks._check_descriptors`; `checks._check_inventory` | `checks._check_descriptors` (Appendix C, lines 312–370); `checks.DESCRIPTOR_KEYS` (Appendix C, line 301); `checks._check_inventory` (Appendix C, lines 443–484) | `fuel_types` records → nothing, or `ToyBWRInputError` | Described types only, in sorted order; the first rule broken stops the load; the inventory may not use a library type. | The descriptors set no number: every type's curve is its `k0`, `E_bo`, `k_peak`, `b` (Eq. 1). |
| J.7, Eq. J-1 to J-5 | Assembly loadings from the descriptors and the basis, and their check | `checks.loadings_from_descriptors`; `checks._check_loadings`; `ToyBWR.fuel_loadings` | `checks.loadings_from_descriptors` (Appendix C, lines 499–526); `checks._check_loadings` (Appendix C, lines 529–600); `checks.LOADING_TOL` (Appendix C, line 496); `ToyBWR.fuel_loadings` (Appendix B, lines 640–668) | `enrichment_wt_pct`, `gd2o3_wt_pct`, `n_gd_rods`, `assembly_mass_tHM`, `loading_basis` → (`u235_kg_per_m`, `gd2o3_kg_per_m`), kg/m | The formulas in double precision in the manual's order; each stored value within 1 × 10⁻⁶ kg/m of the computed one. | The loadings set no number of the physics. |
| 8.1, method | Choice of fresh types and the problem's candidates | `checks.check_fresh_types`; `ToyBWR.__init__` (`types`, `fresh_types`, `cand_*`) | `checks.check_fresh_types` (Appendix C, lines 634–691); `ToyBWR.__init__` (Appendix B, lines 364–499); `ToyBWR.fresh_types` (Appendix B, line 458); `ToyBWR.types` (Appendix B, line 457); `ToyBWR.n_cand` (Appendix B, line 467) | `fresh_types` (`None`, `"all"` or names) → `types`, `fresh_types`, `n_cand`, `cand_type`, `cand_E0`, `cand_batch` | Default: the file's inventory.  Choice: F fresh candidates per chosen type at zero exposure, then the file's burned entries. | F is the file's number of fresh entries; the reference pattern is `None` under a choice. |

# 20. Index of Public Names

Table: **Table 4.**  Names of `toybwr.__all__`.

| Name | Section | Appendix, lines |
|---|---|---|
| `ToyBWR` | 3.1 | `ToyBWR` (Appendix B, lines 337–1076) |
| `DATA_PATH` | 2 | `DATA_PATH` (Appendix A, line 56) |
| `core_data_path` | 2, 15 | `core_data_path` (Appendix A, lines 67–85) |
| `kinf_two_mode` | 6 | `kinf_two_mode` (Appendix A, lines 92–107) |
| `build_operator` | 7.1 | `build_operator` (Appendix A, lines 123–159) |
| `dominance_estimate` | 7.2 | `dominance_estimate` (Appendix A, lines 162–168) |
| `power_iteration` | 7.2 | `power_iteration` (Appendix A, lines 171–187) |
| `solve_core` | 7.4 | `solve_core` (Appendix A, lines 231–262) |
| `main` | 2, 15 | `main` (Appendix E, lines 16–104) |
| `ToyBWRInputError` | 15 | `ToyBWRInputError` (Appendix C, lines 36–43) |
| `MODEL_VERSION`, `__version__` | 16.1 | `MODEL_VERSION` (Appendix D, line 24); `__version__` (Appendix D, line 25) |
| `RELEASED_DATA_SHA256` | 16.1 | `RELEASED_DATA_SHA256` (Appendix D, lines 32–36) |
| `data_sha256` | 16.1 | `data_sha256` (Appendix D, lines 39–58) |

Table: **Table 5.**  Public methods of `ToyBWR`.

| Method | Section | Appendix, lines |
|---|---|---|
| `decode`, `encode`, `reference_keys` | 5 | `ToyBWR.decode` (Appendix B, lines 589–607); `ToyBWR.encode` (Appendix B, lines 609–622); `ToyBWR.reference_keys` (Appendix B, lines 624–638) |
| `evaluate_patterns`, `evaluate_loading` | 3.2, 13, 17 | `ToyBWR.evaluate_patterns` (Appendix B, lines 831–848); `ToyBWR.evaluate_loading` (Appendix B, lines 850–895) |
| `kinf_hot`, `kinf_cold` | 6 | `ToyBWR.kinf_hot` (Appendix B, lines 671–676); `ToyBWR.kinf_cold` (Appendix B, lines 678–683) |
| `rod_fraction` | 9.3 | `ToyBWR.rod_fraction` (Appendix B, lines 685–707) |
| `haling_shape` | 9.1 | `ToyBWR.haling_shape` (Appendix B, lines 709–726) |
| `critical_search`, `state_solve` | 9.2, 9.4 | `ToyBWR.critical_search` (Appendix B, lines 728–808); `ToyBWR.state_solve` (Appendix B, lines 810–829) |
| `fuel_loadings` | 4.3, 15 | `ToyBWR.fuel_loadings` (Appendix B, lines 640–668) |

The constructor, `ToyBWR(path=DATA_PATH, *, fresh_types=None)`, is `ToyBWR.__init__` (Appendix B, lines 364–499); its keyword `fresh_types` is new in version 2.1.0 (Section 4.3).

Table: **Table 6.**  Public attributes of a built `ToyBWR`.

| Attribute | Section | Appendix, lines |
|---|---|---|
| `data`, `lim`, `ctl` | 4.4 | `ToyBWR.data` (Appendix B, line 393); `ToyBWR.lim` (Appendix B, line 482); `ToyBWR.ctl` (Appendix B, line 483) |
| `mask`, `nodes`, `n_pos`, `h` | 4.1 | `ToyBWR.mask` (Appendix B, line 400); `ToyBWR.nodes` (Appendix B, line 411); `ToyBWR.n_pos` (Appendix B, line 417); `ToyBWR.h` (Appendix B, line 407) |
| `order` | 4.2 | `ToyBWR.order` (Appendix B, line 420) |
| `hot`, `cold`, `Ainv_hot`, `Ainv_cold` | 7.1 | `ToyBWR.hot` (Appendix B, line 409); `ToyBWR.cold` (Appendix B, line 410); `ToyBWR.Ainv_hot` (Appendix B, line 413); `ToyBWR.Ainv_cold` (Appendix B, line 413) |
| `beta_hot`, `beta_cold` | 7.2 | `ToyBWR.beta_hot` (Appendix B, line 415); `ToyBWR.beta_cold` (Appendix B, line 416) |
| `cell`, `n_cells`, `cell_onehot`, `cell_size`, `cell_bladed` | 8.1 | `ToyBWR.cell` (Appendix B, line 425); `ToyBWR.n_cells` (Appendix B, line 426); `ToyBWR.cell_onehot` (Appendix B, line 427); `ToyBWR.cell_size` (Appendix B, line 428); `ToyBWR.cell_bladed` (Appendix B, line 435) |
| `cell_group`, `n_groups`, `group_onehot` | 8.1 | `ToyBWR.cell_group` (Appendix B, line 445); `ToyBWR.n_groups` (Appendix B, line 446); `ToyBWR.group_onehot` (Appendix B, line 447) |
| `importance` | 12 | `ToyBWR.importance` (Appendix B, line 450) |
| `types`, `tp` | 4.3 | `ToyBWR.types` (Appendix B, line 457); `ToyBWR.tp` (Appendix B, lines 465–466) |
| `fresh_types` | 4.3 | `ToyBWR.fresh_types` (Appendix B, line 458) |
| `n_cand`, `cand_type`, `cand_E0`, `cand_batch`, `cand_fresh`, `cand_cost`, `reference_pattern` | 4.3 | `ToyBWR.n_cand` (Appendix B, line 467); `ToyBWR.cand_type` (Appendix B, line 468); `ToyBWR.cand_E0` (Appendix B, line 469); `ToyBWR.cand_batch` (Appendix B, line 470); `ToyBWR.cand_fresh` (Appendix B, line 471); `ToyBWR.cand_cost` (Appendix B, line 472); `ToyBWR.reference_pattern` (Appendix B, line 486) |
| `dE`, `n_steps`, `k_target`, `p_assy`, `efpd_per_gwdt`, `target_E`, `lin_slope` | 4.4 | `ToyBWR.dE` (Appendix B, line 474); `ToyBWR.n_steps` (Appendix B, line 476); `ToyBWR.k_target` (Appendix B, line 477); `ToyBWR.p_assy` (Appendix B, line 478); `ToyBWR.efpd_per_gwdt` (Appendix B, line 479); `ToyBWR.target_E` (Appendix B, line 480); `ToyBWR.lin_slope` (Appendix B, line 481) |
| `version`, `data_sha256`, `data_path`, `data_is_released` | 16.1 | `ToyBWR.version` (Appendix B, line 494); `ToyBWR.data_sha256` (Appendix B, line 492); `ToyBWR.data_path` (Appendix B, line 491); `ToyBWR.data_is_released` (Appendix B, line 493) |

Table: **Table 7.**  Keys of the result dictionary (manual Table 7).

| Key | Section | Appendix, lines |
|---|---|---|
| `keff` | 9.4 | `ToyBWR._cycle:state-loop` (Appendix B, lines 961–968) |
| `keff_rod` | 9.4 | `ToyBWR._cycle:state-loop` (Appendix B, lines 961–968) |
| `rod_x` | 9.4 | `ToyBWR._cycle:state-loop` (Appendix B, lines 961–968) |
| `p_haling` | 9.1 | `ToyBWR._cycle:haling-target` (Appendix B, line 960) |
| `rpf_boc` | 7.5, 11 | `ToyBWR._cycle:boc-shape` (Appendix B, lines 965–966) |
| `rpf_states` | 7.5, 11 | `ToyBWR._cycle:state-loop` (Appendix B, lines 961–968) |
| `E_states` | 10.1 | `ToyBWR._cycle:state-loop` (Appendix B, lines 961–968) |
| `E_target` | 10.1 | `ToyBWR._exposure_at_target:interpolation` (Appendix B, lines 1023–1026) |
| `L_efpd` | 10.2 | `ToyBWR._cycle:efpd` (Appendix B, lines 1003–1004) |
| `L_extrapolated` (the flag; it is put into the result in the return statement) | 10.2 | `ToyBWR._cycle:extrapolated` (Appendix B, line 982) |
| `L_extrap_efpd` (from the flag; the distance is taken in the return statement) | 10.2 | `ToyBWR._cycle:extrapolated` (Appendix B, line 982) |
| `pbpr` (the peak only; the ratio to the limit is taken in the return statement) | 11 | `ToyBWR._cycle:peak-power` (Appendix B, lines 969–970) |
| `rpf_max` | 11 | `ToyBWR._cycle:peak-power` (Appendix B, lines 969–970) |
| `n_lim` | 11 | `ToyBWR._cycle:counted-states` (Appendix B, line 956) |
| `sdm` | 12 | `ToyBWR._cycle:stuck-cell` (Appendix B, lines 988–998) |
| `R` | 12 | `ToyBWR._cycle:stuck-cell` (Appendix B, lines 988–998) |
| `k_stuck` | 12 | `ToyBWR._cycle:stuck-cell` (Appendix B, lines 988–998) |
| `shortfall` (the target only; the difference is taken in the return statement) | 13 | `ToyBWR._cycle:efpd` (Appendix B, lines 1003–1004) |
| `violations` | 13 | `ToyBWR._cycle:violations` (Appendix B, lines 999–1002) |
| `cv` (the violations only; the sum is taken in the return statement) | 13 | `ToyBWR._cycle:violations` (Appendix B, lines 999–1002) |
| `cost` | 13 | `ToyBWR._cycle:fresh-fuel` (Appendix B, lines 943–946) |
| `n_fresh` | 13 | `ToyBWR._cycle:fresh-fuel` (Appendix B, lines 943–946) |
| `n_solve_unconverged` | 14.3 | `ToyBWR._solve:cap-count` (Appendix B, lines 554–556) |
| `search_converged` | 14.3 | `ToyBWR._finish_diagnostics:search-converged` (Appendix B, lines 576–580) |
| `model_version` | 14.3 | `ToyBWR._finish_diagnostics:version-stamp` (Appendix B, line 581) |

# Source Appendices

The listings follow in letter order.  Each one is generated by `make_listings.py` from commit `576c314`, the code of version 2.2.0; do not edit them by hand.

- [Appendix A. `toybwr/model.py`, lines 1–332](appendices/appendix-a-model-functions.md): the module-level names and the physics functions.
- [Appendix B. `toybwr/model.py`, lines 333–1076](appendices/appendix-b-model-toybwr.md): the class `ToyBWR`.
- [Appendix C. `toybwr/checks.py`](appendices/appendix-c-checks.md): the error class and every input check.
- [Appendix D. `toybwr/version.py`](appendices/appendix-d-version.md): the model version, the data hashes and the identifier.
- [Appendix E. `toybwr/cli.py`](appendices/appendix-e-cli.md): the command line.
- [Appendix F. `toybwr/__init__.py`](appendices/appendix-f-init.md): the public names.
- [Appendix G. `toybwr/__main__.py`](appendices/appendix-g-main.md): the entry point of `python -m toybwr`.
