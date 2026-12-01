---
id: SPEC-TECH-001
type: spec-technical
author_role: architect
milestone: M2
version: 1
status: in-review
owner: team
inputs: [BRIEF-001, UC-001, SPEC-BEH-001, RES-LIT-001, RES-BEN-001, F-0001, F-0002, F-0003, F-0004, F-0005]
visible_to: [team-lead, architect, planner, engineer, test-engineer, qa-reviewer, writer, researcher, release-manager]
---

# Technical specification: toy BWR core model, hardened for GA comparisons

## 1. Scope, sources and terms

### 1.1 What this layer covers
This layer says how the team meets the behaviour layer (SPEC-BEH-001). It covers: the frozen public interface (AC-2), the error rules (AC-6), the version stamp (AC-10), the verification of the diffusion solve (AC-3), the regression lock (AC-1), a physics record taken from the code (AC-4, F-0002, F-0005), the optional GA-neutral alias (Q1), and the test, timing and documentation hooks (AC-5, AC-9, AC-7, AC-8).

### 1.2 What I read
- The brief, use cases, literature review (RES-LIT-001, references cited here as [Rn]), benchmarks (RES-BEN-001, cited as BM-nn) and findings F-0001 to F-0005.
- In the repository (read only): `ssga/bwr_toy.py`, `ssga/data/bwr_toy_data.json`, `bwr_toy_data_560.json`, `bwr_toy_data_764.json`, `ssga/reference_ga.py`, `ssga/__init__.py`, `tests/test_bwr_toy.py`, `tests/test_reference_ga.py`, `benchmarks/run_bwr_benchmark.py`, `benchmarks/run_reference_ga.py`, `docs/bwr-toy/manual/bwr-toy-manual.md` and `README.md`.
- I did not read `ssga/problems.py`, `ssga/algorithms.py`, `benchmarks/run_benchmark.py`, `benchmarks/analyze.py` or any CPGA code. Section 3.9 lists what that leaves open.

### 1.3 Terms of art
- **Coarse-mesh finite-difference diffusion solve (one node per assembly, no nodal correction):** the model's solve. One-group, two-dimensional diffusion; each assembly is one mesh-centred node; neighbours are coupled by the plain finite-difference term D/h²; boundary faces use an albedo condition through a half-node. No coupling correction from a higher-order solution.
- **CMFD:** Pete's shorthand for the solve above, used in the brief. In the literature CMFD names a nonlinear acceleration method in which the coarse-mesh coupling is corrected to reproduce a nodal or transport answer (Smith 1983 [R18]; Sutton [R19]; Zerkle [R20]). The model has no such correction. In team documents I write the full term; where "CMFD" appears it means only the plain solve (F-0003).
- **Power iteration:** repeatedly applying A⁻¹·diag(k-inf) to a flux guess until it stops changing; gives the fundamental mode (k-eff and flux).
- **Dominance ratio (DR):** second-largest over largest eigenvalue of the iteration operator. Plain power iteration reduces its error by about this factor per iteration [R21, R23].
- **Chebyshev acceleration:** a semi-iterative method that combines successive power iterates with Chebyshev-polynomial weights to converge faster, assuming all error modes have ratios in [0, β] [R21 to R24]. The model's β is an assumed upper bound on the DR.
- **Albedo (α):** ratio of the partial current returning into the core to the partial current leaving it, at the outer boundary.
- **Mirror (reflective) boundary:** zero net current through a face; used on the quarter-core symmetry planes.
- **Coarse-mesh error:** the difference between the one-node-per-assembly k-eff (or power) and the exact solution of the same diffusion problem, found by mesh refinement.
- **Regression lock:** a test that compares every output for a fixed set of loadings with a stored baseline and fails if any differs by more than a set tolerance.
- **Hot path:** code that runs many times per evaluation (inside the depletion loop, the critical search or the power iteration). Checks must stay off it to meet AC-9.

## 2. Structure and approach

### 2.1 Where things live
- `ssga/bwr_toy.py` stays the one implementation module. It keeps every existing name (section 3).
- New private module `ssga/bwr_toy_checks.py`: the input-check helpers and the exception class `ToyBWRInputError` (section 4). `ssga.bwr_toy` re-exports the exception.
- New module attributes and methods for the version stamp (section 5) and the core-size helper (section 3.1).
- New test files under `tests/` and a regression baseline under `tests/data/` (sections 7 and 10).
- Calculation notebooks in `build/calcs/` of the workspace (sections 6, 7, 11).
- Optional package `toybwr/` at the repository root (section 9).

### 2.2 Checked public entry points, unchecked internals
Each public entry point that a user calls (the constructor, `decode`, `encode`, `evaluate_patterns`, `evaluate_loading`, `solve_core`, `power_iteration`, `build_operator`, `main`) checks its arguments once and then calls an internal function that does the arithmetic. The model's own calls inside an evaluation (depletion loop, critical search, Haling iteration, SDM solves) go straight to the internal functions. So the checks run once per call, not once per power iteration.

The internal functions must contain the exact arithmetic of today's code, in the same order, so that results stay bit-identical in the same environment. The regression lock (section 7) enforces this.

### 2.3 Alternatives I considered
| Choice | Alternatives | Why I chose it |
|---|---|---|
| Hand-written checks in a private module | JSON Schema (`jsonschema`) or `pydantic` | The brief allows only numpy and scipy (B-0.3). Hand-written checks also give messages in plain words. |
| Checks at public entry points only | Checks inside every function | Checks inside `power_iteration` would run hundreds of times per evaluation and break AC-9 for small batches. |
| New exception class subclassing `ValueError` | Plain `ValueError`; a new class not under `ValueError` | Existing callers (the CLI, `run_reference_ga.py`) catch `ValueError`; a subclass keeps them working (B-2.5) and lets new callers catch model input errors alone. |
| Implementation stays in `ssga.bwr_toy`; neutral package re-exports | Move the code to a neutral package and make `ssga.bwr_toy` a shim | Moving would change module identity, the `_MODEL` singleton, `DATA_PATH` and the relative import of `Problem`; the CPGA may depend on any of these (section 3.9). |
| Data hash of canonical JSON | Hash of raw file bytes | Canonical JSON ignores whitespace and key order, so reformatting a file does not change the identifier, while any value change does. |
| Version line on the error stream in CLI runs | A header line on standard output | Keeps the standard-output table byte-identical for anyone parsing it (AC-1, AC-2). |
| Do not add nodal correction (true CMFD) | Add a nodal correction to cut coarse-mesh error | It would change every output (AC-1) and is new physics (out of scope). The literature [R18 to R20, R28] says the uncorrected solve carries coarse-mesh error; I report that error instead (section 6). |
| Do not use the IAEA 2D benchmark (BM-10) | Run BM-10 | BM-10 needs a two-group solver; the model is one-group. The review [R25 to R27] marks it as not applicable. |

## 3. Frozen public interface (AC-2)

Every item in this section must keep its name, call signature, return type, shape, unit and meaning. "P" is the number of loadings in a batch, "n_pos" the number of fuel positions in the quarter core (60, 140, 191), "n_cand" the number of candidates (78, 182, 247), "S" the number of depletion steps (`cycle.n_steps`, 7 in all shipped files), "n_types" the number of fuel types (2), "n_cells" and "n_groups" the control cells and rod groups. "Used by" names the files that use the item: RG = `ssga/reference_ga.py`, RRG = `benchmarks/run_reference_ga.py`, RBB = `benchmarks/run_bwr_benchmark.py`, TB = `tests/test_bwr_toy.py`, TR = `tests/test_reference_ga.py`, MAN = the manual, RM = `README.md`.

### 3.1 Module `ssga.bwr_toy`: functions and constants
| Name | Signature / type | Returns, shape, units | Used by |
|---|---|---|---|
| `DATA_PATH` | str | absolute path of `ssga/data/bwr_toy_data.json` | TB |
| `kinf_two_mode` | `(E, k0, E_bo, k_peak, b)`; broadcastable arrays; E and E_bo in GWd/t, b in 1/(GWd/t) | ndarray shaped like the broadcast of E; hot k-inf (dimensionless) | TB, MAN |
| `build_operator` | `(mask, params)`; mask 2D bool; params dict with `D` (cm), `sigma_a` (1/cm), `h` (cm), `albedo` (0 to 1), optional `symmetry` ("quarter" default, or "none") | `(A, nodes)`: A (n, n) float, loss matrix divided by Σa·h²; nodes (n, 2) int row/column of each fuel node, in `np.argwhere` (raster) order | MAN |
| `dominance_estimate` | `(Ainv)`; (n, n) symmetric | float, DR of a uniform core | internal, MAN |
| `power_iteration` | `(Ainv, kinf, phi0=None, tol=1e-7, max_iter=5000, beta=None)`; kinf (P, n) or (n,); phi0 (P, n); beta None = plain, else Chebyshev bound | `(keff, phi)`: keff (P,), phi (P, n) normalised to mean 1 | TB, MAN |
| `solve_core` | `(kinf_map, params, tol=1e-10)`; kinf_map (nx, ny) or (P, nx, ny), NaN = no fuel | `(keff, flux_map, power_map)`; keff float for 2D input, (P,) for 3D; maps same shape as input, mean 1 over fuel, NaN outside | TB, MAN |
| `ToyBWR` | class, `ToyBWR(path=DATA_PATH)` | the model (section 3.2) | RG, RRG, TB, TR, MAN |
| `model` | `()` | the shared `ToyBWR` built from `DATA_PATH`, once per process | TB, MAN |
| `make_problems` | `()` | dict {"BWR-cost": Problem, "BWR-margin": Problem} | internal |
| `BWR_PROBLEMS` | dict, built at import | as above; each Problem has `n` = n_cand, `lower` zeros, `upper` ones, `evaluate(X)` → (c, s, cv) each (P,), `c_star` 0, `tol` 5.0, `hv_ref`, `hv_ideal`, `weight` | TB, RBB, MAN, RM |
| `register` | `()` | adds both problems to `ssga.PROBLEMS`; returns that dict | RBB, MAN |
| `main` | `(argv=None)` | int exit code (0 success, 2 bad input); section 3.6 | MAN |
| `_f_cost`, `_f_margin` | `(X)`, X (P, n_cand) | (c, s, cv); c and s in EFPD and M$ / ratio | named in MAN as the problems' `func` |
| `_MODEL` | module global | the cached model or None | internal |
| `Problem` | class imported from `ssga.problems` | attribute of the module by import | incidental |

New, additive (MINOR version items, section 5):
| Name | Signature / type | Returns |
|---|---|---|
| `MODEL_VERSION`, `__version__` | str, e.g. "1.0.0" | code-and-physics version (section 5) |
| `RELEASED_DATA_SHA256` | dict {file name: 64-hex str} | hashes of the three released data files |
| `ToyBWRInputError` | class, subclass of `ValueError` | raised for bad inputs (section 4) |
| `core_data_path` | `(n_assemblies)`, int 240, 560 or 764 | absolute path of that core's data file; other values raise `ToyBWRInputError` listing 240, 560, 764 (B-4.2) |
| `data_sha256` | `(data)`, a loaded data dict | 64-hex str, canonical hash (section 5.3) |

### 3.2 Class `ToyBWR`: attributes set by the constructor
| Attribute | Type, shape | Units / meaning | Used by |
|---|---|---|---|
| `data` | dict | the loaded JSON | TB |
| `mask` | bool (nq, nq) | True where there is fuel; nq = bounding square of the quarter core | RRG, TB |
| `h` | float | node width, cm | internal |
| `hot`, `cold` | dict with `D`, `sigma_a`, `h`, `albedo`, `symmetry`="quarter" | solve parameters (cm, 1/cm) | TB (`m.hot` passed to `solve_core`) |
| `nodes` | int (n_pos, 2) | row, column of each position; raster order; the position order of every per-position array | RG, RRG, TB, TR |
| `Ainv_hot`, `Ainv_cold` | float (n_pos, n_pos) | inverse loss matrices | TB |
| `beta_hot`, `beta_cold` | float | Chebyshev bounds, min(0.995, DR_uniform + 0.03) | TB |
| `n_pos` | int | positions in the quarter core | RG, TB |
| `order` | int (n_pos,) | centre-outward loading order used by `decode` | internal |
| `cell` | int (n_pos,) | control cell of each position | RG, TB |
| `n_cells` | numpy int | number of control cells | RG, TR, TB |
| `cell_onehot` | float (n_pos, n_cells) | position-to-cell map | TB |
| `cell_size` | float (n_cells,) | positions per cell | TB |
| `cell_group` | int (n_cells,) | rod group of each cell (octant pairs) | TB |
| `n_groups` | numpy int | number of rod groups | TB |
| `group_onehot` | float (n_cells, n_groups) | cell-to-group map | TB |
| `importance` | float (n_pos,) | flux² of a uniform cold core (stuck-cell scoring) | internal |
| `types` | list of str, sorted | fuel type names; index = fuel-type index | RG, RRG, TB |
| `tp` | dict of float (n_types,) arrays: `k0`, `E_bo`, `k_peak`, `b`, `cold_swing0`, `cold_swing_slope`, `cost_Musd` | fuel-type tables | internal |
| `n_cand` | int | candidates in the inventory | RG, TB, TR |
| `cand_type` | int (n_cand,) | fuel-type index of each candidate | RG, TB, TR |
| `cand_E0` | float (n_cand,) | BOC exposure, GWd/t | RG, TB, TR |
| `cand_batch` | str (n_cand,) | "fresh", "once" or "twice" in shipped files | RG, TB |
| `cand_fresh` | bool (n_cand,) | batch == "fresh" | TR |
| `cand_cost` | float (n_cand,) | M$, zero for burned fuel | internal |
| `dE` | float | depletion step, GWd/t core average | RG, TR |
| `n_steps` | int | depletion steps S | RG |
| `k_target` | float | cycle-end eigenvalue | internal |
| `p_assy` | float | core-average assembly power, MWt | RG |
| `efpd_per_gwdt` | float | EFPD per GWd/t of core-average exposure | internal |
| `target_E` | float | target cycle exposure, GWd/t | RG, TB, TR |
| `lin_slope` | float | k per GWd/t used to extrapolate cycle length | internal |
| `lim` | dict, **the same object as** `data["limits"]` | `bundle_power_limit_MWt`, `SDM_min`, `rod_worth_dk_inf` | RG |
| `ctl` | dict, a copy of `data["control"]`; tests change it after construction to switch modes | control settings | TB |
| `reference_pattern` | int (n_pos,) or None | candidate id per position | RG, TB, TR |

New attributes (additive): `data_path` (str), `data_sha256` (str), `version` (str, section 5), `data_is_released` (bool).

### 3.3 Class `ToyBWR`: methods
| Method | Arguments | Returns | Used by |
|---|---|---|---|
| `decode(keys)` | (P, n_cand) float | (P, n_pos) int candidate ids | TB, TR, MAN |
| `encode(pattern)` | (n_pos,) int | (n_cand,) float keys | TB, MAN |
| `reference_keys()` | — | (n_cand,) keys; `ValueError` if no reference pattern | TB, MAN |
| `kinf_hot(t, E)` | same-shape int and float arrays | hot k-inf | TB |
| `kinf_cold(t, E)` | as above | cold unrodded k-inf | internal |
| `rod_fraction(x, rank)` | x (P,), rank (P, n_groups) | (P, n_pos) insertion fractions | TB |
| `haling_shape(t, E0, n_iter=60, damp=0.1)` | (P, n_pos) arrays | (P, n_pos), mean 1 | TB |
| `critical_search(kin, phi_aro, keff_aro, x0, phi0=None, p_target=None)` | (P, n_pos), (P, n_pos), (P,), (P,) | `(x, keff, phi, f_node)`: (P,), (P,), (P, n_pos), (P, n_pos) | TB |
| `state_solve(kin, phi0=None, x0=None, phi_r0=None, p_target=None)` | as above | 6-tuple `(keff_aro, phi_aro, x, keff_rod, phi_rod, rpf)` | MAN |
| `evaluate_patterns(pat)` | (P, n_pos) int candidate ids (1D accepted today via `atleast_2d`) | result dict, section 3.4 | TB, TR, MAN |
| `evaluate_loading(t, E0, fresh=None, cost=None, n_fresh=None)` | t (P, n_pos) int; E0 (P, n_pos) GWd/t; fresh (P, n_pos) bool; cost (P,) M$; n_fresh (P,) | result dict, section 3.4 | RG, TR |
| `_cycle_length(keff)`, `_exposure_at_target(E_states)`, `_validate()` | private | — | MAN names `_cycle_length` |

`evaluate_patterns` and `evaluate_loading` must keep giving bit-identical results for the same loading in the same batch (TR asserts `np.array_equal` on `keff`, `keff_rod`, `L_efpd`, `pbpr`, `sdm`, `cost`, `n_fresh`, `rpf_states`).

The low-level methods `kinf_hot`, `kinf_cold`, `rod_fraction`, `haling_shape`, `critical_search` and `state_solve` stay unchecked (section 4.5).

### 3.4 Result dictionary of `evaluate_patterns` / `evaluate_loading`
| Key | Type, shape | Units / meaning | Used by |
|---|---|---|---|
| `keff` | float (P, S+1) | hot all-rods-out k-eff per state | TR, MAN |
| `keff_rod` | float (P, S+1) | hot rodded k-eff per state | RG, TR, MAN |
| `rod_x` | float (P, S+1) | rod-search parameter x | TB, MAN |
| `L_efpd` | float (P,) | cycle length, EFPD | RG, TB, TR, MAN |
| `shortfall` | float (P,) | max(0, target − L_efpd), EFPD | MAN, `_f_cost`, `_f_margin` |
| `pbpr` | float (P,) | peak bundle power ratio over states 0 … n_lim−1 | RG, TR, MAN |
| `rpf_max` | float (P,) | peak rodded relative power over the same states | MAN, CLI |
| `sdm` | float (P,) | cold SDM, Δk | RG, TR, MAN |
| `R` | float (P,) | reactivity rise over the cycle, Δk | MAN |
| `k_stuck` | float (P,) | cold stuck-rod k-eff | MAN |
| `cost` | float (P,) | fresh-fuel cost, M$ | RG, TR, MAN |
| `n_fresh` | int (P,) | fresh bundles loaded | TR, MAN |
| `violations` | float (P, 2) | normalised violations: [bundle power, SDM] | MAN |
| `cv` | float (P,) | sum of violations | TB, MAN |
| `p_haling` | float (P, n_pos), or None when `rank_by` ≠ "haling" | Haling target shape, mean 1 | MAN |
| `rpf_boc` | float (P, n_pos) | BOC all-rods-out relative power, mean 1 | TB, MAN |
| `rpf_states` | float (P, S+1, n_pos) | rodded relative power per state, mean 1 | RG, TB, TR, MAN |
| `n_lim` | Python int | states that count toward PBPR and R | RG, TR |
| `E_states` | float (P, S+1, n_pos) | exposure per state, GWd/t | TR |
| `E_target` | float (P, n_pos) | exposure at the target exposure, GWd/t | RG, TR |

New key (additive): `model_version`, str (section 5.4). If F-0023 option B is chosen, also `n_solve_unconverged` (int (P,)) and `search_converged` (bool (P, S+1)).

### 3.5 Data files and keys
Files: `ssga/data/bwr_toy_data.json` (240), `bwr_toy_data_560.json`, `bwr_toy_data_764.json`. All keys below are read by `ToyBWR.__init__`; units are in the key names.

| Key | Type | Units / meaning | Shipped value (all three files unless stated) |
|---|---|---|---|
| `about` | str | description (not read by code; excluded from the data hash) | — |
| `geometry.quarter_row_lengths` | list of int, non-increasing | fuel nodes per quarter-core row | 240: [9,9,8,8,7,7,6,4,2]; 560: [13,13,13,13,13,12,12,11,10,10,8,7,5]; 764: [16,16,15,15,15,15,14,14,13,12,11,10,9,8,6,2] |
| `geometry.quarter_grid`, `geometry.core_radius_nodes` | int, float | legacy circular outline, used only when `quarter_row_lengths` is absent | absent |
| `geometry.node_width_cm` | float | node (assembly) width, cm | 15.24 |
| `geometry.control_cell` | int | control-cell size in nodes | 2 |
| `diffusion.hot.D_cm`, `.sigma_a_per_cm`, `.albedo` | float | cm, 1/cm, — | 1.3, 0.013, 0.85 |
| `diffusion.cold.D_cm`, `.sigma_a_per_cm`, `.albedo` | float | cm, 1/cm, — | 1.1, 0.0156, 0.85 |
| `fuel_types.<T>.label` | str | description | A "4.2 wt% U-235, 8 Gd rods"; B "3.6 wt% U-235, 5 Gd rods" |
| `fuel_types.<T>.k0`, `.k_peak` | float | hot k-inf at E = 0 and at E_bo | A 1.04, 1.21; B 1.07, 1.17 |
| `fuel_types.<T>.E_bo` | float | burnable-absorber burnout exposure, GWd/t | A 12.0; B 9.0 |
| `fuel_types.<T>.b` | float | k-inf fall after burnout, per GWd/t | A 0.009; B 0.0095 |
| `fuel_types.<T>.cold_swing0`, `.cold_swing_slope` | float | cold minus hot k-inf at E = 0; its fall per GWd/t | 0.03, 0.0003 |
| `fuel_types.<T>.cost_Musd` | float | M$ per fresh bundle | A 1.3; B 1.1 |
| `cycle.assembly_power_MWt` | float | core-average bundle power, MWt | 4.6 |
| `cycle.assembly_mass_tHM` | float | tHM per bundle | 0.18 |
| `cycle.dE_step_GWd_t` | float | depletion step, GWd/t | 2.5 |
| `cycle.n_steps` | int | depletion steps | 7 |
| `cycle.k_target` | float | cycle-end ARO k-eff | 1.0 |
| `cycle.target_EFPD` | float | target cycle length, EFPD | 620.0 |
| `cycle.linear_slope_dk_per_GWd_t` | float | slope for back-extrapolating cycle length | 0.008 |
| `limits.bundle_power_limit_MWt` | float | bundle power limit, MWt | 9.0 |
| `limits.SDM_min` | float | SDM limit, Δk | 0.01 |
| `limits.rod_worth_dk_inf` | float | cold blade worth, Δk-inf per fully rodded node | 0.16 |
| `control.enabled` | bool | rods on/off | true |
| `control.mode` | "ceiling" or "sequence" | rod rule | "ceiling" |
| `control.ceiling_width` | float | band width w | 0.4 |
| `control.k_crit` | float | critical-search target | 1.0 |
| `control.rod_worth_hot_dk_inf` | float | hot blade worth, Δk-inf per fully rodded node | 0.16 |
| `control.search_tol_dk` | float | search tolerance on k | 0.0005 |
| `control.max_iter` | int | search iterations | 16 |
| `control.x_guess` | float | first guess of x | 4.0 |
| `control.pc` | bool | predictor-corrector depletion | true |
| `control.rank_by` | "haling", "kinf" or "power" (default "haling") | rod-group ranking | "haling" |
| `inventory[i].id` | int | equals i in all shipped files | — |
| `inventory[i].type` | str, a key of `fuel_types` | fuel type | — |
| `inventory[i].batch` | str | "fresh", "once", "twice" (RG depends on these three values) | — |
| `inventory[i].exposure` | float | BOC exposure, GWd/t, 0 to 70 | 240: 0 to 36.72 |
| `reference_pattern` | list of n_pos int (optional) | candidate id per position, `nodes` order | — |

### 3.6 Command-line interfaces
`python -m ssga.bwr_toy` (function `main`):
| Option | Type, default | Meaning |
|---|---|---|
| `--data PATH` | str, `DATA_PATH` | data file |
| `--keys FILE.csv` | str | one key vector per row, n_cand comma-separated values in [0, 1] |
| `--random N` | int | N random key vectors; when absent, or 0, 5 vectors (existing behaviour, kept) |
| `--seed S` | int, 0 | seed for `--random` |
| `--reference` (new) | flag | evaluate the data file's reference pattern (B-3.1); combined with `--keys`/`--random` is an error |
| `--version` (new) | flag | print `ToyBWR.version` for `--data` and exit 0 (B-3.4) |

Standard output, kept byte-identical: the header `pattern  L_EFPD  shortfall  n_fresh  cost_M$  PBPR    RPFmax   SDM     cv` and one line per pattern in the format `{i:7d} {L_efpd:7.1f} {shortfall:9.1f} {n_fresh:8d} {cost:8.2f} {pbpr:7.3f} {rpf_max:7.3f} {sdm:7.4f} {cv:6.3f}`. Errors: `error: <ExceptionType>: <message>` on standard error, exit code 2. New: one line `model: <version>` on standard error before the table.

`benchmarks/run_reference_ga.py` options (frozen, not changed by this work): `--seed`, `--seeds`, `--pop`, `--gen`, `--cycles`, `--pc`, `--pm`, `--data`, `--out`, `--workers`, `--verbose`, `--relax`. It needs `bwr_toy.ToyBWR(path)`, `m.mask`, `m.nodes`, `m.types`, and catches `OSError, ValueError, KeyError, TypeError, IndexError`.

`benchmarks/run_bwr_benchmark.py` (frozen): sub-commands `run` and `analyze`, other arguments passed through; needs `bwr_toy.register()` at import.

### 3.7 Names the reference GA depends on (summary)
`ToyBWR()`; `n_pos`, `n_cand`, `n_cells`, `nodes`, `cell`, `types`, `cand_type`, `cand_E0`, `cand_batch` (values "fresh", "once", "twice"), `reference_pattern`, `target_E`, `n_steps`, `dE`, `p_assy`, `lim["bundle_power_limit_MWt"]`, `lim["SDM_min"]`; `evaluate_loading(T, E0, fresh=FR)` with T int (P, n_pos), E0 float (P, n_pos), FR bool (P, n_pos); result keys `n_lim`, `keff_rod`, `rpf_states`, `sdm`, `L_efpd`, `cost`, `E_target`, `pbpr`. RG passes exposures carried from earlier cycles, which can exceed 70 GWd/t on the larger cores; section 4.3 keeps those valid.

### 3.8 Behaviour quirks I freeze rather than fix
- `--random 0` gives 5 patterns.
- `ctl` can be changed after construction with no re-check (tests do this). `lim` is the same object as `data["limits"]`.
- `evaluate_loading` without `fresh`, `cost` or `n_fresh` gives zero cost and zero fresh count (B-1.6).
- `power_iteration` and the critical search stop silently at their iteration caps (see F-0023).
- The model is built at import time of `ssga.bwr_toy` (for `BWR_PROBLEMS`).

### 3.9 Open items (cannot be seen from the repository files I was given)
- **OI-1** What the CPGA thread uses: names, keys, data files, how it catches errors, and whether it passes 1D loadings, keys outside [0, 1], NaN keys, or out-of-range fuel types. Needed before the checks in section 4 are released (F-0025).
- **OI-2** The `Problem` class in `ssga/problems.py`: constructor and attributes (`n`, `lower`, `upper`, `evaluate`, `name`, …). I inferred `n`, `lower`, `upper` and `evaluate` from TB and the manual.
- **OI-3** What `benchmarks/run_benchmark.py` and `benchmarks/analyze.py` read from the BWR problems.
- **OI-4** Whether any caller catches `KeyError` alone for a missing data key; section 4.2 turns that into `ToyBWRInputError` (a `ValueError`).

## 4. Error rules (AC-6)

### 4.1 Exception and message
- Class `ToyBWRInputError(ValueError)` in `ssga/bwr_toy_checks.py`, re-exported by `ssga.bwr_toy`.
- Message pattern: `<context>: <what> must be <rule>; got <value or shape>` and, where useful, a hint. `<context>` is the data file's base name and key path (for example `bwr_toy_data_560.json: diffusion.hot.albedo`) or the function and argument (for example `ToyBWR.decode(keys) [bwr_toy_data.json]`).
- Existing messages from `_validate` and the CLI keep their wording; their exception type becomes `ToyBWRInputError`.
- Missing or unreadable files keep Python's `OSError` (its message names the path).

### 4.2 Load-time checks (`ToyBWR.__init__`)
All run once per model build. Order: E-L01 to E-L15.

| Rule | Check | Message example |
|---|---|---|
| E-L01 | file opens | OSError from Python |
| E-L02 | valid JSON | `bwr_toy_data.json: not valid JSON at line 12 column 5 (Expecting ',' delimiter)` |
| E-L03 | top level is an object with sections `geometry`, `diffusion`, `fuel_types`, `cycle`, `limits`, `control`, `inventory` (others allowed and ignored) | `bwr_toy_data.json: missing section 'cycle'` |
| E-L04 | every key of section 3.5 present (except the legacy and optional ones) | `bwr_toy_data.json: missing key 'cycle.k_target'` |
| E-L05 | numbers are int or float (not bool), finite; integers where the table says int | `...: cycle.n_steps must be an integer >= 1; got 0` |
| E-L06 | geometry: `quarter_row_lengths` non-empty, each ≥ 1, non-increasing (existing); or `quarter_grid` ≥ 1 and `core_radius_nodes` > 0; resulting outline symmetric about the diagonal (`mask == mask.T`); `node_width_cm` > 0; `control_cell` integer ≥ 1 | `...: geometry.quarter_row_lengths must give an outline symmetric about the diagonal (octant symmetry)` (today this fails later with a bare KeyError) |
| E-L07 | `diffusion.hot|cold`: `D_cm` > 0, `sigma_a_per_cm` > 0, 0 ≤ `albedo` ≤ 1 | `...: diffusion.hot.albedo must be in [0, 1]; got 1.2` |
| E-L08 | `fuel_types` non-empty; per type `k0` > 0, `k_peak` > 0, `E_bo` ≥ 0 (existing), `b` ≥ 0, `cold_swing0` and `cold_swing_slope` finite, `cost_Musd` ≥ 0; `label` a string if present | `...: fuel_types.B.b must be a finite number >= 0; got -0.01` |
| E-L09 | `cycle`: `assembly_power_MWt` > 0, `assembly_mass_tHM` > 0, `dE_step_GWd_t` > 0, `n_steps` integer ≥ 1, `k_target` > 0, `target_EFPD` > 0, `linear_slope_dk_per_GWd_t` > 0 | `...: cycle.dE_step_GWd_t must be > 0; got 0` |
| E-L10 | `limits`: every value finite (existing); `bundle_power_limit_MWt` > 0, `SDM_min` > 0 (both are divisors), `rod_worth_dk_inf` ≥ 0 | `...: limits.SDM_min must be > 0; got 0` |
| E-L11 | `control`: existing checks kept; plus `ceiling_width` > 0 when `mode` is "ceiling" (divisor) | `...: control.ceiling_width must be > 0 in ceiling mode; got 0` |
| E-L12 | `inventory`: non-empty list of objects; `type` a key of `fuel_types`; `batch` a non-empty string; `exposure` in [0, 70] GWd/t (existing); `id` equal to the entry's index | `...: inventory[17].type 'C' is not a defined fuel type (defined: A, B)` |
| E-L13 | n_cand ≥ n_pos (existing) | existing |
| E-L14 | `reference_pattern` (existing rule) | existing |
| E-L15 | k-inf positive over a cycle (existing rule) | existing |

Shipped files pass every rule (I checked the values listed in section 3.5 against the rules; the Test Engineer confirms with a test).

### 4.3 Evaluation-time checks (public entry points)
| Rule | Where | Check | Exception message example |
|---|---|---|---|
| E-E01 | `decode(keys)` | numeric; 2D (P ≥ 1) or, per F-0022, 1D of length n_cand treated as P = 1; `shape[1] == n_cand`; all finite | `ToyBWR.decode(keys) [bwr_toy_data.json]: keys must have shape (P, 78); got (5, 247)` |
| E-E02 | `decode` | values outside [0, 1] are **allowed** (B-9.11) | — |
| E-E03 | `encode(pattern)` | shape (n_pos,); integer; 0 ≤ id < n_cand; distinct | `ToyBWR.encode(pattern): candidate 12 appears twice` |
| E-E04 | `evaluate_patterns(pat)` | integer dtype; 2D (or 1D per F-0022); `shape[1] == n_pos`; 0 ≤ id < n_cand; no id twice in a row | `ToyBWR.evaluate_patterns(pat): loading 3 loads candidate 41 at positions 7 and 22` |
| E-E05 | `evaluate_loading(t, …)` | t integer dtype (or float with whole values); shape (P, n_pos); 0 ≤ t < n_types (negative values rejected) | `ToyBWR.evaluate_loading(t): fuel-type index must be 0..1 (A, B); got -1 at loading 0, position 5` |
| E-E06 | `evaluate_loading(E0)` | same shape as t; finite; ≥ 0; hot and cold k-inf at E0 > 0 for that position's type (`kinf_hot(t, E0) > 0` and `kinf_cold(t, E0) > 0`) | `ToyBWR.evaluate_loading(E0): exposure 15000 GWd/t at loading 2, position 0 gives non-positive k-inf for type A; exposures are in GWd/t (was MWd/t passed?)`. The hint is added when the value exceeds 1000. |
| E-E07 | `evaluate_loading(fresh, cost, n_fresh)` | fresh bool-like, same shape as t; cost and n_fresh shape (P,), finite | `...: fresh must have shape (4, 60); got (60,)` |
| E-E08 | `solve_core(kinf_map, params, tol)` | 2D or 3D; at least one finite node; no ±inf; fuel k-inf > 0; for 3D all maps share the same NaN layout; params as E-E10; tol > 0 | `solve_core(kinf_map): map 2 has NaN at fuel position (3, 4) of map 0` |
| E-E09 | `power_iteration(...)` | Ainv square 2D; kinf (P, n) or (n,) with n matching; kinf finite, > 0; phi0 shape (P, n) with positive row sums; tol > 0; max_iter integer ≥ 1; beta None or 0 ≤ beta < 1 | `power_iteration(kinf): last dimension must be 60 to match Ainv; got 140` |
| E-E10 | `build_operator(mask, params)` | mask 2D bool with at least one True; params has `D` > 0, `sigma_a` > 0, `h` > 0, 0 ≤ `albedo` ≤ 1; `symmetry` in {"quarter", "none"} | `build_operator(params): symmetry must be 'quarter' or 'none'; got 'half'` |
| E-E11 | `BWR_PROBLEMS[...].evaluate(X)` | via `decode` (E-E01) | as E-E01 |

What is not checked at evaluation time: values inside the internal functions; settings changed in `m.ctl` after construction; results that become unphysical during depletion (a check there would stop a whole GA batch for one extreme design). The empty batch (P = 0) is rejected by E-E01, E-E04 and E-E05 with `at least one loading is needed`.

### 4.4 Command-line checks
Existing checks kept (key shape, finite, [0, 1]). New: `--reference` with no reference pattern in the data file gives `error: ToyBWRInputError: <file> has no reference_pattern`; `--reference` with `--keys` or `--random` gives an argparse error (exit code 2); negative `--random` gives `--random must not be negative` instead of numpy's message (0 keeps giving 5 patterns, section 3.8). Exit codes stay 0 and 2.

### 4.5 Unchecked functions
`kinf_two_mode`, `dominance_estimate`, `ToyBWR.kinf_hot`, `kinf_cold`, `rod_fraction`, `haling_shape`, `critical_search`, `state_solve`, `_cycle_length`, `_exposure_at_target`. Their docstrings say "no input checks; called on the hot path".

### 4.6 Evidence that checks fit in the AC-9 budget
- Load-time checks run once per model build and are not part of population evaluation.
- Evaluation-time checks are element-wise passes over (P, n_pos) or (P, n_cand) arrays plus, for E-E04, one row-wise sort. An evaluation runs, per state, an all-rods-out solve, up to 16 critical-search solves, and a predictor solve with its own search, each made of many (P × n)·(n × n) matrix products. So I expect the checks to cost a small fraction of an evaluation. That is reasoning, not a measurement.
- The measurement is in notebook `build/calcs/CALC-004-timing-overhead.ipynb` (section 11). Pass rule: checks alone ≤ 2% and the whole hardened `evaluate_patterns` ≤ 10% over pre-hardening main, at P = 75 and P = 100 on each core.

## 5. Version stamp (AC-10)

### 5.1 Identifier format
`bwr-toy-<MODEL_VERSION>+data.<first 12 hex of data hash>`, for example `bwr-toy-1.0.0+data.0123456789ab` (illustrative). `MODEL_VERSION` follows semantic versioning `MAJOR.MINOR.PATCH`. If the loaded data file is not a released one, the string ends with `.local` (for example `bwr-toy-1.0.0+data.89abcdef0123.local`).

### 5.2 Where it is exposed
| Place | Name | Content |
|---|---|---|
| Module | `ssga.bwr_toy.MODEL_VERSION`, `__version__` | "1.0.0" |
| Module | `RELEASED_DATA_SHA256` | {"bwr_toy_data.json": …, "bwr_toy_data_560.json": …, "bwr_toy_data_764.json": …} |
| Model | `ToyBWR.version` | full identifier (5.1) |
| Model | `ToyBWR.data_sha256`, `ToyBWR.data_is_released`, `ToyBWR.data_path` | hash, bool, path |
| Result | `model_version` | `ToyBWR.version`, plus `+modified` if `ctl` or `lim` differ from the loaded file (5.4) |
| CLI | `--version` | the identifier on standard output, exit 0 |
| CLI | table runs | `model: <identifier>` on standard error |
| Alias | `toybwr.MODEL_VERSION` | same object (section 9) |

### 5.3 Data hash
SHA-256 of `json.dumps(d, sort_keys=True, separators=(",", ":"), ensure_ascii=True, allow_nan=False)` encoded as UTF-8, where `d` is the loaded data with the top-level `about` key removed. The hash is computed once at load, before any later change to `ctl` or `lim`.

### 5.4 Modified settings at run time
At load the model stores deep copies of `data["control"]` and `data["limits"]`. In each evaluation it compares `self.ctl` and `self.lim` with those copies (a small dict comparison, microseconds). If either differs, `model_version` in the result gets the suffix `+modified`. Fuel tables and other attributes changed by hand are not tracked; the docstring says so.

### 5.5 What increments it
| Part | Increment when | Needs |
|---|---|---|
| MAJOR | any regression-locked output moves beyond the lock tolerance: a physics change, a change to a shipped data value, a default change, or a numerical-method change | Pete's decision in `log/decisions.md`; new baseline; new `RELEASED_DATA_SHA256` if data changed |
| MINOR | an additive interface change (new function, option, attribute or result key) with the regression lock passing unchanged | Team Lead |
| PATCH | docs, messages, tests or internal refactoring with the regression lock passing unchanged | Team Lead |

The first hardened release is `1.0.0`. Main before hardening has no stamp; the baseline metadata records its commit so `1.0.0` is tied to it. A data-file change is always visible in the `+data.<hash>` part, whether or not anyone bumps `MODEL_VERSION`.

## 6. Diffusion solve verification (AC-3)

### 6.1 What I verify and where
The verification covers the coarse-mesh finite-difference diffusion solve (one node per assembly, no nodal correction) as the code implements it: `build_operator`, `_albedo_coeff`, `power_iteration` (plain and Chebyshev), `solve_core`, `dominance_estimate`, and the batched solves inside `evaluate_patterns`.

- Expected values come from the F-0004 notebook that the Test Engineer is writing (suggested name `build/calcs/CALC-002-benchmark-expected-values.ipynb`), after the Researcher confirms it reproduces RES-BEN-001.
- The checks against the code run in `build/calcs/CALC-001-diffusion-verification.ipynb` (template C13). It imports `ssga.bwr_toy` from the repository, uses the expected values from CALC-002, and contains an independent sparse reference solver (scipy.sparse, written from the formulas of section 8.2, not from the code) for meshes too large for the code's dense inverse.
- A fast subset (meshes with m ≤ 4) also goes into the pytest suite (section 10).

### 6.2 Facts from the code that shape the plan
- The code's boundary condition is exactly the one the benchmarks assume: γ = (1 − α)/(2(1 + α)) with a half-node term (section 8.2). Its node coupling and half-node elimination are the same as RES-BEN-001's "FD reference scheme". So at one node per assembly the code should reproduce the FD-reference-scheme numbers to round-off, and under refinement it should converge to the analytic values. This answers the "information needed" in RES-BEN-001 and RES-LIT-001 section 13.
- Mirror boundaries exist only on the two low-index faces (symmetry "quarter"). A mirror on an outer face can be had only by setting albedo = 1 on all outer faces. So BM-01 runs as specified, but BM-07 cannot run as a 1D strip with mirrors on both y faces. I use a 2D variant (BM-07-2D, 6.4) and request its expected values (F-0020).
- `solve_core` builds a dense matrix and its inverse. A quarter core of N × N nodes refined m × m has (Nm)² nodes; m = 8 on N = 8 gives 4096 nodes (about 130 MB per dense matrix), which is practical; m = 16 is not. So code runs use m ∈ {1, 2, 4, 8}; m = 16 appears only in the independent sparse solver.
- `solve_core` uses plain power iteration with tol = 1e-10. The GA path uses Chebyshev iteration with tol = 1e-6 and warm starts. Both paths are verified.
- The stopping test is on the largest change of the mean-1 flux between iterations, over the whole batch. There is no separate eigenvalue test. With a DR near 1, the true error can be larger than the change per iteration. 6.8 measures it.

### 6.3 Mesh refinement method
To refine by m, the notebook builds a mask with `np.kron(mask, ones((m, m)))`, sets h → h/m, gives each sub-node its assembly's k-inf, calls `solve_core`, and sums sub-node powers back to assemblies. Symmetry "quarter" keeps the mirror planes on the low-index faces at every m. Observed order p = log₂(|k_m − k_{2m}| / |k_{2m} − k_{4m}|). Richardson extrapolation k_∞ ≈ k_{2m} + (k_{2m} − k_m)/3 (second order).

### 6.4 Benchmark-to-property map
| ID | Property | Benchmark and how it runs on the code | Tolerance / pass rule |
|---|---|---|---|
| V-01 | Infinite-medium eigenvalue; flux flatness; νΣf = k-inf·Σa construction | BM-01: N = 8 square and the three real outlines, albedo = 1, symmetry "quarter" and "none", k-inf 1.10, hot and cold constants | \|k − 1.10\| ≤ 1e-9; max \|φ − 1\| ≤ 1e-8 |
| V-02 | Analytic eigenvalue with albedo boundary; code equals the FD reference scheme | BM-02, BM-03, BM-04 at m = 1 (N × N square of k-inf 1.10) | code vs FD-reference value ≤ 1e-6 (the printed precision); error vs analytic reported (expected +6.3e-5 for BM-02) |
| V-03 | Albedo formula over its full range | BM-05 (α = 0, Marshak vacuum), plus α ∈ {0, 0.25, 0.5, 0.85, 1} | refined (Richardson m = 4, 8) vs analytic ≤ 2e-6; k rises monotonically with α; α = 1 equals V-01 |
| V-04 | Mesh refinement, uniform core (second order) | BM-06: BM-02 refined m = 1, 2, 4, 8 on the code; m = 16 on the sparse reference | observed order in [1.8, 2.2]; m = 8 and the Richardson value within 2e-6 of 1.077260 |
| V-05 | Heterogeneous coarse-mesh error and material interfaces | BM-07-2D: N = 8 square, k-inf 1.15 in columns 0 to 3 and 1.00 in columns 4 to 7 for every row, hot constants, α = 0.85 on both outer faces; refined m = 1 to 8 (F-0020) | converges to the CALC-002 analytic value within 5e-6 (Richardson m = 4, 8); observed order in [1.8, 2.2]; m = 1 coarse-mesh error reported (expected of the same order as BM-07's 79 pcm) |
| V-06 | Flux and power shape, normalisation | BM-08: BM-02 and BM-03 power maps | m = 1: 1D shape vs analytic node averages within 5e-4, centre/average within 2e-3; m = 8 (sub-nodes summed): within 2e-5 and 1e-4 |
| V-07 | Reflective symmetry boundary | Quarter vs full core: for each real outline and 20 random k-inf maps, unfold the quarter map to the full core (symmetry "none"), solve both | \|Δk\| ≤ 1e-10; flux of each full-core quadrant equals the quarter flux within 1e-8 |
| V-08 | Octant symmetry | Diagonal-symmetric k-inf maps on each outline | flux symmetric about the diagonal within 1e-10 |
| V-09 | Operator assembly | `build_operator` vs an independent assembly from section 8.2, on BM squares, the three outlines, both symmetries, α ∈ {0, 0.85, 1} | max \|ΔA\| ≤ 1e-14 × max\|A\|; A symmetric; ‖A·Ainv − I‖ ≤ 1e-10 |
| V-10 | Eigenvalue and flux correctness on real cores | `solve_core` vs dense generalised eigensolver (`scipy.linalg.eigh(A, diag(k-inf))`) on 20 random k-inf maps per core and the reference loading at each state | \|Δk\| ≤ 1e-9; max \|Δφ\| ≤ 1e-7 |
| V-11 | Convergence rate of plain power iteration | BM-09: run plain iteration on BM-02 and BM-03 one step at a time (`max_iter` = j, tol = 0) and fit the asymptotic error ratio | fitted ratio within 0.005 of `dominance_estimate`; `dominance_estimate` within 0.01 of the analytic 0.9170 (hot) and 0.9377 (cold), difference reported |
| V-12 | Converged answer vs stopping tolerance | k and φ at tol ∈ {1e-4 … 1e-12} vs the dense eigensolution, for BM-02, uniform real cores and 50 random loadings per core, plain and Chebyshev | at the GA tol 1e-6: \|Δk\| ≤ 1e-5 and max \|Δφ\| ≤ 1e-4; curves reported |
| V-13 | Chebyshev vs plain, including adversarial loadings (6.6) | GA-path solve (Chebyshev, β_hot or β_cold, tol 1e-6) vs plain tol 1e-12 | \|Δk\| ≤ 1e-6 and max \|Δφ\| ≤ 1e-4 (the existing TB thresholds); every case's true DR reported against β |
| V-14 | Vectorised vs single-case agreement (6.9) | `solve_core` 3D vs 2D; `evaluate_patterns` on a batch vs one loading at a time vs shuffled batch order | `solve_core`: \|Δk\| ≤ 1e-9, \|Δφ\| ≤ 1e-7; `evaluate_patterns`: within the B-8.2 limits; measured spread reported for F-0021 |
| V-15 | Coarse-mesh error on the real cores (report, not pass/fail) | reference loading of each core at BOC, all rods out, refined m = 1, 2, 4 (m = 8 for 240 only) | Δk and assembly-power error at m = 1 vs the Richardson value, reported for the manual (B-8.1) |

BM-10 (IAEA 2D) is not applicable (two-group). BM-11 to BM-15 are input-data checks; they belong to the AC-4 documentation, not to the solver verification.

### 6.5 Boundary-condition checks in one place
- Albedo: V-02, V-03, V-06, V-09. The code's γ and half-node term are checked directly in V-09 against the formula, and indirectly through the eigenvalues.
- Mirror: V-01 (all faces), V-07 (symmetry planes), V-08 (diagonal).
- Staircase edges (fuel faces next to non-fuel cells inside the bounding square get the albedo term): V-07 and V-09 on the three real outlines.

### 6.6 Chebyshev bound and adversarial loadings
The model assumes every loading's DR is below β = min(0.995, DR_uniform + 0.03). The manual states that the 764-assembly core already runs at the cap. A loading with a DR above β is where Chebyshev may converge slowly or wrongly. The notebook:
1. computes the true DR of each solve as the ratio of the two largest eigenvalues of the symmetric matrix K^½·Ainv·K^½ (K = diag(k-inf)), for hot ARO, hot rodded (the maps the critical search produces) and cold stuck-rod solves;
2. uses these loading sets on each core: 300 random-key loadings; the reference loading at every state; decoupled designs (fresh fuel in two clusters far apart, for example the core centre and the outer corner on the diagonal, with twice-burned fuel between); a strong checkerboard (alternating the most and least reactive candidates); all-fresh-in-the-periphery designs; and the 20 loadings with the largest DR found by a simple random search over keys (keep the top DRs of 5,000 random loadings, then 200 single-swap steps uphill);
3. reports the largest DR found against β for each core and solve type, and runs V-13 on every loading.

Pass rule: V-13 holds for every case. If any case fails, or any DR exceeds β, I want a finding raised with `owner: customer` that says so, since changing β or the iteration would change outputs (AC-1).

### 6.7 Coarse-mesh error reporting (F-0003)
CALC-001 reports, in plain numbers for the manual: BM-06 m = 1 error (expected +6.3 pcm), BM-07-2D m = 1 error (expected tens of pcm), and V-15 for each real core. The manual uses the precise term and states that these errors are what "no nodal correction" costs.

### 6.8 Eigenvalue and flux convergence
V-11 (rate), V-12 (answer vs tolerance) and V-13 (accelerated vs plain) together show that the iteration converges to the right answer, how fast, and how close the GA-path stopping rule gets. V-12 also tests the review's point that convergence should be judged on both eigenvalue and source shape [RES-LIT-001 §7.2].

### 6.9 Vectorised versus single case
The code stops the power iteration when the largest flux change over the **whole batch** is below tol, and the critical search passes a shrinking subset of the batch to each solve. So a loading's numbers can depend slightly on the other loadings in its batch. V-14 measures this: for 100 random loadings per core, evaluate (a) as one batch, (b) one at a time, (c) as the batch in reversed and shuffled orders, and (d) inside batches with 10 extreme loadings added. It reports the largest difference in every result key. F-0021 asks Pete what to do if the difference matters; the spec makes no change to the iteration now.

### 6.10 Notebooks
| Notebook | Holds | Owner (by dispatch) |
|---|---|---|
| `build/calcs/CALC-001-diffusion-verification.ipynb` | V-01 to V-15 | Test Engineer (suggested) |
| `build/calcs/CALC-002-benchmark-expected-values.ipynb` | BM-02 to BM-09 expected values and BM-07-2D (F-0004, F-0020) | Test Engineer, confirmed by Researcher |
| `build/calcs/CALC-003-regression-noise-floor.ipynb` | lock tolerances (section 7.4) | Test Engineer |
| `build/calcs/CALC-004-timing-overhead.ipynb` | AC-9 timing (section 11) | Engineer or Test Engineer |

## 7. Regression lock (AC-1)

### 7.1 Loadings
| Core | Data file | Loadings |
|---|---|---|
| 240 | `bwr_toy_data.json` | reference pattern; 20 random-key loadings from `np.random.default_rng(1240).random((20, 78))`, decoded |
| 560 | `bwr_toy_data_560.json` | reference pattern; 10 from `default_rng(1560)` |
| 764 | `bwr_toy_data_764.json` | reference pattern; 10 from `default_rng(1764)` |

Each core's loadings are evaluated as one batch in the order: reference first, then the random ones. The batch composition is part of the baseline (6.9). Extra cases on the 240 core, to lock the code paths that the shipped settings do not use: the same 21 loadings with `ctl["mode"] = "sequence"`; with `rank_by` "power" and "kinf"; with `enabled` False; with `pc` False. Plus `evaluate_loading` on the reference loading with `fresh` given, and `solve_core` on 5 seeded k-inf maps per core (`default_rng(2240)`, `2560`, `2764`; k-inf uniform in [0.95, 1.20]). Plus the `BWR-cost` and `BWR-margin` (c, s, cv) triples for the 21 base-core key vectors, and the CLI standard output for `--random 5 --seed 0` on each core.

### 7.2 Outputs captured
Every key of the result dictionary (section 3.4) except the new `model_version`, for every case; the `solve_core` triple; the problem triples; and the CLI text.

### 7.3 Storage and regeneration
- Baseline file: `tests/data/bwr_toy_regression_baseline.npz` (arrays named `<case>/<key>`), plus `tests/data/bwr_toy_regression_baseline.json` with metadata: git commit of main used, date, Python, numpy and scipy versions, platform, `MODEL_VERSION`, data hashes (section 5.3), seeds and case list. The CLI text goes in the JSON.
- Generated by `tests/make_bwr_regression_baseline.py` from **main before any hardening change** (run in a separate worktree at the recorded commit). The script needs only public names that exist on main, so it runs unchanged on main and on the hardened branch.
- Test: `tests/test_bwr_toy_regression.py`. It first compares the current data hashes with the baseline's; on a mismatch it fails with `<file> differs from the released data file used for the baseline; regenerate the baseline only with an approved MAJOR version change` (B-5.6). Then it compares every output and, on failure, names the case, key, loading index, largest difference and both numpy versions (B-5.7).
- Regeneration is allowed only for a MAJOR version change approved by Pete (section 5.5), recorded in `log/decisions.md`; the regenerated metadata cites the decision.

### 7.4 Tolerances
Two levels:
- **Lock tolerance (what the test applies), starting values:** k-eff, `keff_rod`, `k_stuck`, `R`, `sdm` 1e-7; relative powers (`rpf_*`, `p_haling`, `pbpr`, `rpf_max`) 1e-6; `rod_x` 1e-5; exposures 1e-5 GWd/t; `L_efpd`, `shortfall` 1e-3 EFPD; `violations`, `cv` 1e-5; `cost` 1e-9; `n_fresh`, `n_lim` exact; `solve_core` k 1e-9 and maps 1e-8; CLI text: same lines, numbers equal at their printed precision.
- **Ceiling (B-8.2):** k-type 1e-5, powers 1e-4, exposures and `rod_x` 1e-3, cycle length 0.1 EFPD, violations 1e-4.

CALC-003 measures the noise floor: rerun the baseline cases with batch order reversed, with BLAS threads 1 and 4, and (where available) with a second numpy minor version. The lock tolerance for each key becomes max(starting value, 10 × measured spread), and must stay at or below the ceiling. If it cannot, that is a finding to the Team Lead (the lock would not be tight enough to meet AC-1).

## 8. Physics record (from the code, for the Writer and Researcher)

Everything here is read from `ssga/bwr_toy.py` and the three data files. All physics values are identical in the three data files; only the outline, inventory and reference pattern differ.

### 8.1 Geometry
- One node per assembly; node width h = `geometry.node_width_cm` = 15.24 cm.
- Quarter core; symmetry "quarter" puts a mirror (zero net current) on the low-index face of row 0 and of column 0, so the symmetry planes run between assemblies and a node on row 0 faces its own mirror image.
- Positions: 60 (240 core), 140 (560), 191 (764).
- Control cells: `control_cell` × `control_cell` = 2 × 2 blocks of nodes; each cell is one cruciform blade with up to four neighbouring assemblies; cells cut by the symmetry planes or the edge have fewer. A rod group is a cell and its mirror image across the diagonal.

### 8.2 Diffusion operator and boundary
Node balance of node i, divided by Σa·h² (`build_operator`):

  φ_i + (D/(Σa·h²)) · Σ_{j ∈ fuel neighbours} (φ_i − φ_j) + β_out · n_out,i · φ_i = (k∞,i / k) · φ_i

- n_out,i = number of faces of node i that touch neither a fuel node nor a symmetry plane. This includes the staircase faces next to non-fuel cells inside the bounding square.
- Albedo coefficient (`_albedo_coeff`): γ = (1 − α) / (2(1 + α)); d = 2D/h; J/φ_i = d·γ/(d + γ) if γ > 0, else 0; β_out = (J/φ_i)/(Σa·h). This is the P1 partial-current albedo condition −D·dφ/dn = γ·φ_s, joined to a half-node diffusion term J = (2D/h)(φ_i − φ_s), with φ_s eliminated. α = 1 gives a mirror; α = 0 gives the Marshak vacuum condition (γ = 0.5).
- Eigenproblem: A·φ = (1/k)·diag(k∞)·φ. This is the mesh-centred finite-difference form of −∇·(D∇φ) + Σa·φ = (1/k)·νΣf·φ with **νΣf,i = k∞,i · Σa** and uniform D and Σa. In an infinite uniform medium k = k∞.
- Relative power: p_i = k∞,i·φ_i, normalised to mean 1 over fuel nodes (fission rate ∝ νΣf·φ because Σa is uniform; this assumes the same energy per fission and ν in every node).
- k-eff estimate: k = Σ_i [A⁻¹·diag(k∞)·φ]_i / Σ_i φ_i.

### 8.3 Diffusion parameters
| | D (cm) | Σa (1/cm) | D/Σa (cm²) | α | Data keys |
|---|---|---|---|---|---|
| Hot | 1.3 | 0.013 | 100 | 0.85 | `diffusion.hot.D_cm`, `.sigma_a_per_cm`, `.albedo` |
| Cold | 1.1 | 0.0156 | 70.5 | 0.85 | `diffusion.cold.*` |

The code docstring and manual call D/Σa the "migration area M²". In one-group theory it is the diffusion area L², as RES-LIT-001 uses (F-0024). For α = 0.85, γ = 0.040541 (RES-BEN-001).

### 8.4 k-inf versus exposure (two-mode linear form)
`kinf_two_mode`: for E ≤ E_bo, k∞_hot = k0 + (k_peak − k0)/E_bo · E (no rise term when E_bo = 0); for E > E_bo, k∞_hot = k_peak − b·(E − E_bo). E in GWd/t. The form is linear in **k-inf**, not in reactivity ρ = 1 − 1/k (RES-LIT-001 §10). Cold unrodded: k∞_cold = k∞_hot + s0 − s1·E (`kinf_cold`).

| Type | k0 | E_bo (GWd/t) | k_peak | b (1/(GWd/t)) | s0 | s1 (1/(GWd/t)) | Cost (M$) |
|---|---|---|---|---|---|---|---|
| A (4.2 wt% U-235, 8 Gd rods) | 1.04 | 12.0 | 1.21 | 0.009 | 0.03 | 0.0003 | 1.3 |
| B (3.6 wt% U-235, 5 Gd rods) | 1.07 | 9.0 | 1.17 | 0.0095 | 0.03 | 0.0003 | 1.1 |

The data `about` text says the hot curves are "roughly representative of 45% void, rods out". Every fuel type carries gadolinium; there is no unpoisoned type and no third type, despite the module docstring (F-0024).

### 8.5 Control blade worth
- **Hot** (critical search, `state_solve`): rodded node k∞ = k∞_hot − W_hot·f, with W_hot = `control.rod_worth_hot_dk_inf` = 0.16 and f ∈ [0, 1] the insertion fraction of the node's rod group (`rod_fraction`). Every node of a rodded cell (up to the four assemblies around a blade) gets the same reduction. The reduction is linear in f; f is an axial-average stand-in for rod depth. Ceiling mode: f_g = clip((κ_g/κ_max − 1 + x)/w, 0, 1), w = `ceiling_width` = 0.4.
- **Cold** (SDM): every node k∞ = k∞_cold − W_cold, with W_cold = `limits.rod_worth_dk_inf` = 0.16, except the nodes of the stuck cell, which keep k∞_cold. Rods are fully inserted (f = 1).
- Both 0.16 in all three files. Literature comparison: F-0001, BM-11.

### 8.6 Critical search, depletion and cycle length
- k_crit = 1.0, tolerance 5e-4, at most 16 iterations, `x_guess` 4.0, rank by the ratio of ARO power to the Haling target (60 damped iterations, damping 0.1), predictor-corrector depletion on.
- Depletion: 7 steps of 2.5 GWd/t core average; node gain = rodded relative power × ΔE (predictor-corrector mean of start and predicted end shapes).
- Cycle length: where hot ARO k-eff falls to k_target = 1.0 (linear interpolation; extrapolation rules in `_cycle_length`); EFPD = GWd/t × 1000·m_HM/P_assy, m_HM = 0.18 tHM.

### 8.7 Thermal limit, assembly power and SDM
- P_assy = `cycle.assembly_power_MWt` = 4.6 MWt in all three cores; P_lim = `limits.bundle_power_limit_MWt` = 9.0 MWt. PBPR = max over states s < n_lim and nodes i of p_i^(s)·P_assy/P_lim. The limit PBPR ≤ 1 allows a peak relative power of P_lim/P_assy (1.957, as the manual states) on every core size.
- SDM = 1 − k_stuck − R, in Δk (not Δk/k). k_stuck = the larger cold k-eff of the two cells with the highest first-order score Σ k∞_cold·φ₀² (φ₀ = uniform cold-core flux), evaluated at BOC exposures. R = max(0, max_{s < n_lim} k_ARO^(s) − k_ARO^(0)). Limit: SDM ≥ `limits.SDM_min` = 0.01 Δk in all three cores. For comparison, plant technical specifications use 0.38% Δk/k (R32), so the model's limit is stricter (F-0024).
- Normalised violations: [max(0, PBPR − 1), max(0, SDM_min − SDM)/SDM_min].

### 8.8 Solver settings
| Solve | Method | tol | max_iter | β |
|---|---|---|---|---|
| `solve_core` | plain | 1e-10 | 20000 | — |
| Haling iteration, ARO, rodded, predictor, cold SDM | Chebyshev, warm start | 1e-6 | 5000 | β_hot / β_cold = min(0.995, DR_uniform + 0.03) |
| Importance flux at load | plain | 1e-12 | 20000 | — |

## 9. Optional GA-neutral alias (Q1)

- New package `toybwr/` at the repository root with `__init__.py` that imports and re-exports, by name, every public item of section 3.1 (including `ToyBWR`, `model`, `solve_core`, `power_iteration`, `build_operator`, `kinf_two_mode`, `DATA_PATH`, `BWR_PROBLEMS`, `register`, `main`, `MODEL_VERSION`, `ToyBWRInputError`, `core_data_path`). Re-export, not copy: `toybwr.ToyBWR is ssga.bwr_toy.ToyBWR` and `toybwr.model() is ssga.bwr_toy.model()`.
- `toybwr/__main__.py` calls `ssga.bwr_toy.main()`, so `python -m toybwr` works like `python -m ssga.bwr_toy`.
- `ssga/bwr_toy.py`, `ssga/__init__.py` and the data file locations do not change.
- Importing `toybwr` still imports the `ssga` package (and so `ssga.algorithms`). That is acceptable for an alias; a full move is a later decision for Pete.
- A test asserts the identity of every re-exported name.
- Alternative rejected: moving the implementation (section 2.3).

## 10. Test suite outline (AC-5)

The Test Engineer owns the test plan; this is the structure the spec needs.
- `tests/test_bwr_toy.py`, `tests/test_reference_ga.py`: unchanged, must pass.
- New: `tests/test_bwr_toy_physics.py` (V-01 to V-09 at m ≤ 4, V-11, a fast V-13 and V-14), `tests/test_bwr_toy_cycle.py` (critical search, depletion, cycle length, thermal limit, SDM, symmetry, determinism), `tests/test_bwr_toy_errors.py` (every rule of section 4 with its message), `tests/test_bwr_toy_version.py` (section 5), `tests/test_bwr_toy_regression.py` (section 7), `tests/test_toybwr_alias.py` (section 9, if built).
- Runtime: whole suite ≤ 5 minutes on one laptop core, target 3. Long checks (m = 8, adversarial search, timing) stay in the notebooks.

## 11. Performance evidence (AC-9)

`build/calcs/CALC-004-timing-overhead.ipynb`: main before hardening and the hardened branch in two worktrees on the same machine; one BLAS thread (as the benchmark scripts set); `evaluate_patterns(decode(X))` for P ∈ {1, 10, 75, 100, 300} on each core; 7 repeats after one warm-up; median and spread. Also the check functions alone, and the decode step. Pass: P = 75 and P = 100, each core, hardened ≤ 1.10 × main; checks alone ≤ 2% of the evaluation. P = 1 and P = 10 are reported but are not the AC-9 measure (AC-9 speaks of a population).

## 12. Documentation hooks and literature (AC-4, AC-7)

- The Writer uses section 8 as the record of what the code does. Provenance per input follows RES-LIT-001 section 9, with F-0001 and F-0005 wording set by Pete's decisions and F-0002 wording as triaged.
- The manual's Table 6 and Table 7 must match sections 3.1 and 3.4 (they omit `evaluate_loading`, `n_lim`, `E_states`, `E_target`, and the new items; F-0024).
- Literature use in this spec: CMFD terminology [R18, R19, R20]; uncorrected coarse-mesh solves carry discretisation error and early simulators tuned it away [R28, R29] (I report it, section 6.7); power iteration rate and Chebyshev acceleration [R21, R22, R23, R24] (sections 6.6, 6.8); analytic one-group references [R33, R34] (section 6.4); IAEA 2D not applicable [R25 to R27]. I depart from no practice the review recommends. The review's suggestion to judge convergence on both eigenvalue and source shape is covered by V-12 without changing the code's stopping rule, which would change outputs.

## 13. Proposed glossary entries
For the Writer's `docs/glossary.md`, in addition to RES-LIT-001 section 11:
- **Coarse-mesh finite-difference diffusion solve:** the model's way of finding k-eff and the power shape: one node per assembly, one energy group, neighbours coupled by a plain finite-difference term, no nodal correction.
- **CMFD (in this project):** Pete's shorthand for the solve above. Not the CMFD acceleration method of Smith (1983).
- **Coarse-mesh error:** how far the one-node-per-assembly answer is from the exact diffusion answer, found by mesh refinement.
- **Dominance ratio:** see RES-LIT-001.
- **Chebyshev acceleration:** a way to speed up power iteration by combining iterates with fixed weights; needs an upper bound on the dominance ratio.
- **Regression lock:** a test that fails if any model output moves from its stored baseline.
- **Version identifier:** the string `bwr-toy-<version>+data.<hash>` that names the code version and data content behind a result.
- **Data hash:** a fingerprint of a data file's values; any value change gives a different hash.
- **Diffusion area (L²):** D/Σa in one-group theory (the code calls it migration area).
- **Peak bundle power ratio (PBPR):** peak bundle power over the cycle divided by the 9.0 MWt surrogate limit.

## 14. Findings raised and open items
| ID | Type | Owner | Severity | Subject |
|---|---|---|---|---|
| F-0020 | research-request | team | minor | BM-07 cannot run as specified on the code; request BM-07-2D values; answers to the benchmark "information needed" |
| F-0021 | design-concern | customer | major | a loading's results can depend on the rest of its batch |
| F-0022 | spec-gap-behaviour | customer | minor | what a single 1D loading does |
| F-0023 | spec-gap-behaviour | customer | minor | silent non-convergence of solves and rod search |
| F-0024 | docs-gap | team | minor | code and manual wording that does not match the code or the literature |
| F-0025 | spec-gap-technical | team | major | CPGA and other interfaces not visible from the repository files given (OI-1 to OI-4) |

## 15. Traceability to the brief
| Brief item | Sections |
|---|---|
| AC-1 | 2.2, 7, 8 |
| AC-2 | 2.3, 3, 4.1, 9 |
| AC-3 | 6 |
| AC-4 | 8, 12 |
| AC-5 | 7, 10 |
| AC-6 | 4 |
| AC-7 | 3, 12 |
| AC-8 | 13 |
| AC-9 | 2.2, 4.6, 11 |
| AC-10 | 5 |
| UC-001 | 3.3, 3.4, 4.3, 6.9 |
| UC-002 | 3.6, 4.4, 5.2 |
| UC-003 | 3.1 (`core_data_path`), 3.5, 4.3 |
| UC-004 | 5, 7, 10 |
| UC-005 | 3.4, 8 |
| UC-006 | 8, 12 |
| Q1 | 9 |
