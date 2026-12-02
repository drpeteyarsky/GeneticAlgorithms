"""Input checks of the toy BWR core model (SPEC-TECH-001 section 4, AC-6; SPEC-COMP-M4.3-CHECKS).

M4.3 prototype (T-M4.3-12, workspace export ``build/prototypes/solver/ck``). It holds:

* ``ToyBWRInputError``: the one exception class of the checks, a ``ValueError`` (4.1).
* ``check_data(d, name)``: the load-time rules E-L03 to E-L12 on a loaded data dict (4.2).
* ``as_keys``, ``as_patterns``, ``as_loading``: the evaluation-time rules E-E01 to E-E07 (4.3). Each
  returns its input in batch form, so a one-dimensional loading is a batch of one (F-0022 A).
* ``check_power_iteration``, ``check_solve_core``, ``check_build_operator``: E-E09, E-E08, E-E10.

Message pattern (4.1): ``<context>: <what> must be <rule>; got <value or shape>``, where ``<context>``
is the data file's base name and key path, or the function and argument.

Assumptions: called with the sizes of a model that has already loaded (n_cand, n_pos, n_types); the
checks keep no state. P, wherever it appears, is the number of loadings in the batch, 1 or more.
"""
import math
import numbers

import numpy as np


class ToyBWRInputError(ValueError):
    """Bad input to the toy BWR model: a data file, an argument or a command-line value (SPEC-TECH-001 4.1).

    A subclass of ``ValueError``, so every caller that catches ``ValueError`` still catches it.
    """


EMPTY = "at least one loading is needed"


def _shape(a):
    """Return the shape of ``a`` as text, for messages."""
    return str(tuple(np.shape(a)))


def _is_num(v):
    """True for an int or float that is not a bool (E-L05)."""
    return isinstance(v, numbers.Real) and not isinstance(v, bool)


def _is_int(v):
    """True for an int that is not a bool (E-L05)."""
    return isinstance(v, numbers.Integral) and not isinstance(v, bool)


# ----------------------------------------------------------------------------- load time (4.2)

SECTIONS = ("geometry", "diffusion", "fuel_types", "cycle", "limits", "control", "inventory")
CYCLE_POS = ("assembly_power_MWt", "assembly_mass_tHM", "dE_step_GWd_t", "k_target", "target_EFPD",
             "linear_slope_dk_per_GWd_t")
FUEL_KEYS = ("k0", "E_bo", "k_peak", "b", "cold_swing0", "cold_swing_slope", "cost_Musd")
LIMIT_KEYS = ("bundle_power_limit_MWt", "SDM_min", "rod_worth_dk_inf")
CONTROL_NUM = ("k_crit", "rod_worth_hot_dk_inf", "search_tol_dk", "x_guess", "ceiling_width")


def check_data(d, name):
    """Run the load-time rules E-L03 to E-L12 on a loaded data dict (SPEC-COMP-M4.3-CHECKS 3).

    Args:
        d: the dict that ``json.load`` returned.
        name: the data file's base name, for message contexts.

    Returns:
        None.

    Raises:
        ToyBWRInputError: at the first rule that fails, naming the key.

    Assumes E-L13 to E-L15 run later in ``ToyBWR._validate`` (they need derived values). Existing
    messages keep their wording where 4.2 says so.
    """
    def err(msg):
        """Raise the error with this file's context."""
        raise ToyBWRInputError(f"{name}: {msg}")

    def num(sec, key, v, rule="a finite number"):
        """E-L05 for one value: a finite int or float, not a bool."""
        if not _is_num(v) or not math.isfinite(v):
            err(f"{sec}.{key} must be {rule}; got {v!r}")

    # E-L03 sections
    if not isinstance(d, dict):
        err(f"the top level must be an object; got {type(d).__name__}")
    for s in SECTIONS:
        if s not in d:
            err(f"missing section {s!r}")
        want = list if s == "inventory" else dict
        if not isinstance(d[s], want):
            err(f"section {s!r} must be {'a list' if want is list else 'an object'}; got {type(d[s]).__name__}")

    # E-L04 and E-L06: geometry
    g = d["geometry"]
    for k in ("node_width_cm", "control_cell"):
        if k not in g:
            err(f"missing key 'geometry.{k}'")
    if "quarter_row_lengths" in g:
        rows = g["quarter_row_lengths"]
        if (not isinstance(rows, list) or not rows or not all(_is_int(r) for r in rows) or min(rows) < 1
                or any(a < b for a, b in zip(rows, rows[1:]))):
            raise ToyBWRInputError("quarter_row_lengths must be positive and non-increasing")  # existing wording
        n = max(len(rows), rows[0])
        mask = np.zeros((n, n), bool)
        for i, r in enumerate(rows):
            mask[i, :r] = True
    else:
        for k in ("quarter_grid", "core_radius_nodes"):
            if k not in g:
                err(f"missing key 'geometry.{k}' (or give geometry.quarter_row_lengths)")
        if not _is_int(g["quarter_grid"]) or g["quarter_grid"] < 1:
            err(f"geometry.quarter_grid must be an integer >= 1; got {g['quarter_grid']!r}")
        num("geometry", "core_radius_nodes", g["core_radius_nodes"], "a finite number > 0")
        if g["core_radius_nodes"] <= 0:
            err(f"geometry.core_radius_nodes must be > 0; got {g['core_radius_nodes']!r}")
        n, R = g["quarter_grid"], g["core_radius_nodes"]
        ii, jj = np.meshgrid(np.arange(n), np.arange(n), indexing="ij")
        mask = (ii + 0.5) ** 2 + (jj + 0.5) ** 2 <= R * R
    if not mask.any():
        err("geometry gives no fuel node")
    if not np.array_equal(mask, mask.T):
        err("geometry.quarter_row_lengths must give an outline symmetric about the diagonal (octant symmetry)")
    num("geometry", "node_width_cm", g["node_width_cm"], "a finite number > 0")
    if g["node_width_cm"] <= 0:
        err(f"geometry.node_width_cm must be > 0; got {g['node_width_cm']!r}")
    if not _is_int(g["control_cell"]) or g["control_cell"] < 1:
        err(f"geometry.control_cell must be an integer >= 1; got {g['control_cell']!r}")

    # E-L07 diffusion
    for side in ("hot", "cold"):
        if side not in d["diffusion"] or not isinstance(d["diffusion"][side], dict):
            err(f"missing key 'diffusion.{side}'")
        sd = d["diffusion"][side]
        for k in ("D_cm", "sigma_a_per_cm", "albedo"):
            if k not in sd:
                err(f"missing key 'diffusion.{side}.{k}'")
            num(f"diffusion.{side}", k, sd[k])
        for k in ("D_cm", "sigma_a_per_cm"):
            if sd[k] <= 0:
                err(f"diffusion.{side}.{k} must be > 0; got {sd[k]!r}")
        if not 0 <= sd["albedo"] <= 1:
            err(f"diffusion.{side}.albedo must be in [0, 1]; got {sd['albedo']!r}")

    # E-L08 fuel types
    ft = d["fuel_types"]
    if not ft:
        err("fuel_types must define at least one fuel type; got none")
    for t, p in ft.items():
        if not isinstance(p, dict):
            err(f"fuel_types.{t} must be an object; got {type(p).__name__}")
        for k in FUEL_KEYS:
            if k not in p:
                err(f"missing key 'fuel_types.{t}.{k}'")
            if not _is_num(p[k]) or not math.isfinite(p[k]):
                raise ToyBWRInputError(f"fuel-type field {k!r} must be finite numbers")  # existing wording
        if p["k0"] <= 0 or p["k_peak"] <= 0 or p["E_bo"] < 0:
            raise ToyBWRInputError("fuel types need k0 > 0, k_peak > 0 and E_bo >= 0")  # existing wording
        for k in ("b", "cost_Musd"):
            if p[k] < 0:
                err(f"fuel_types.{t}.{k} must be a finite number >= 0; got {p[k]!r}")
        if "label" in p and not isinstance(p["label"], str):
            err(f"fuel_types.{t}.label must be a string; got {p['label']!r}")

    # E-L09 cycle
    cy = d["cycle"]
    for k in CYCLE_POS + ("n_steps",):
        if k not in cy:
            err(f"missing key 'cycle.{k}'")
    if not _is_int(cy["n_steps"]) or cy["n_steps"] < 1:
        err(f"cycle.n_steps must be an integer >= 1; got {cy['n_steps']!r}")
    for k in CYCLE_POS:
        num("cycle", k, cy[k], "a finite number > 0")
        if cy[k] <= 0:
            err(f"cycle.{k} must be > 0; got {cy[k]!r}")

    # E-L10 limits
    lim = d["limits"]
    for k in LIMIT_KEYS:
        if k not in lim:
            err(f"missing key 'limits.{k}'")
    for k, v in lim.items():
        if not _is_num(v) or not math.isfinite(v):
            raise ToyBWRInputError(f"limit {k!r} must be a finite number, got {v!r}")  # existing wording
    for k in ("bundle_power_limit_MWt", "SDM_min"):
        if lim[k] <= 0:
            err(f"limits.{k} must be > 0; got {lim[k]!r}")
    if lim["rod_worth_dk_inf"] < 0:
        err(f"limits.rod_worth_dk_inf must be >= 0; got {lim['rod_worth_dk_inf']!r}")

    # E-L11 control (existing checks stay in _validate; the new divisor rule here)
    c = d["control"]
    for k in CONTROL_NUM + ("mode", "max_iter", "enabled", "pc"):
        if k not in c:
            err(f"missing key 'control.{k}'")
    if c.get("mode") == "ceiling" and _is_num(c["ceiling_width"]) and c["ceiling_width"] <= 0:
        err(f"control.ceiling_width must be > 0 in ceiling mode; got {c['ceiling_width']!r}")

    # E-L12 inventory
    inv = d["inventory"]
    if not inv:
        err("inventory must list at least one candidate; got none")
    for i, a in enumerate(inv):
        if not isinstance(a, dict):
            err(f"inventory[{i}] must be an object; got {type(a).__name__}")
        for k in ("id", "type", "batch", "exposure"):
            if k not in a:
                err(f"missing key 'inventory[{i}].{k}'")
        if a["type"] not in ft:
            err(f"inventory[{i}].type {a['type']!r} is not a defined fuel type (defined: {', '.join(sorted(ft))})")
        if not isinstance(a["batch"], str) or not a["batch"]:
            err(f"inventory[{i}].batch must be a non-empty string; got {a['batch']!r}")
        num(f"inventory[{i}]", "exposure", a["exposure"])
        if not 0 <= a["exposure"] <= 70:
            raise ToyBWRInputError("candidate exposures must lie in 0-70 GWd/t")  # existing wording
        if not _is_int(a["id"]) or a["id"] != i:
            err(f"inventory[{i}].id must equal its index {i}; got {a['id']!r}")


# ----------------------------------------------------------------------------- evaluation time (4.3)

def as_keys(keys, n_cand, ctx):
    """E-E01 and E-E02 for ``ToyBWR.decode(keys)``: return the keys as a float (P, n_cand) array.

    Args:
        keys: (P, n_cand) or, for a batch of one, (n_cand,) numbers. Values outside [0, 1] are
            allowed (E-E02).
        n_cand: number of candidates of the model.
        ctx: message context, for example ``ToyBWR.decode(keys) [bwr_toy_data.json]``.

    Returns:
        float (P, n_cand) array. A float64 input of the right shape is returned as the same array.

    Raises:
        ToyBWRInputError: not numeric, wrong shape, P = 0 or a value not finite.
    """
    a = np.asarray(keys)
    if a.dtype.kind not in "iuf":
        raise ToyBWRInputError(f"{ctx}: keys must be numbers; got dtype {a.dtype}")
    if a.ndim == 1:
        if a.shape[0] != n_cand:
            raise ToyBWRInputError(f"{ctx}: keys must have shape (P, {n_cand}) or ({n_cand},); got {_shape(a)}")
        a = a[None, :]
    if a.ndim != 2 or a.shape[1] != n_cand:
        if a.ndim == 2 and a.shape[0] == 0:
            raise ToyBWRInputError(f"{ctx}: {EMPTY}")
        raise ToyBWRInputError(f"{ctx}: keys must have shape (P, {n_cand}); got {_shape(a)}")
    if a.shape[0] == 0:
        raise ToyBWRInputError(f"{ctx}: {EMPTY}")
    a = a.astype(float, copy=False)
    if not np.isfinite(a).all():
        i, j = np.argwhere(~np.isfinite(a))[0]
        raise ToyBWRInputError(f"{ctx}: keys must be finite numbers; got {a[i, j]} at loading {i}, candidate {j}")
    return a


def as_patterns(pat, n_pos, n_cand, ctx):
    """E-E04 for ``ToyBWR.evaluate_patterns(pat)``: return the patterns as an integer (P, n_pos) array.

    Args:
        pat: (P, n_pos) or, for a batch of one, (n_pos,) candidate ids, integer dtype.
        n_pos, n_cand: positions and candidates of the model.
        ctx: message context.

    Returns:
        integer (P, n_pos) array (a view of the input where possible).

    Raises:
        ToyBWRInputError: not integer, wrong shape, P = 0, an id outside 0..n_cand-1, or one id twice
        in one loading.
    """
    a = np.asarray(pat)
    if a.dtype.kind not in "iu":
        raise ToyBWRInputError(f"{ctx}: pat must be integer candidate ids; got dtype {a.dtype}")
    if a.ndim == 1 and a.shape[0] == n_pos:
        a = a[None, :]
    if a.ndim != 2 or a.shape[1] != n_pos:
        raise ToyBWRInputError(f"{ctx}: pat must have shape (P, {n_pos}) or ({n_pos},); got {_shape(a)}")
    if a.shape[0] == 0:
        raise ToyBWRInputError(f"{ctx}: {EMPTY}")
    lo, hi = a.min(), a.max()
    if lo < 0 or hi >= n_cand:
        i, j = np.argwhere((a < 0) | (a >= n_cand))[0]
        raise ToyBWRInputError(f"{ctx}: candidate ids must be 0..{n_cand - 1}; got {a[i, j]} at loading {i}, position {j}")
    s = np.sort(a, axis=1)
    dup = s[:, 1:] == s[:, :-1]
    if dup.any():
        i, j = np.argwhere(dup)[0]
        c = s[i, j]
        p1, p2 = np.flatnonzero(a[i] == c)[:2]
        raise ToyBWRInputError(f"{ctx}: loading {i} loads candidate {c} at positions {p1} and {p2}")
    return a


def as_loading(t, E0, fresh, cost, n_fresh, n_pos, types, kinf_hot, kinf_cold, ctx):
    """E-E05 to E-E07 for ``ToyBWR.evaluate_loading``: return (t, E0, fresh, cost, n_fresh) in batch form.

    Args:
        t: (P, n_pos) fuel-type indexes (integer, or float with whole values), or (n_pos,) for a
            batch of one.
        E0: BOC exposures (GWd/t), the same shape as t.
        fresh: None, or bool-like of the same shape as t.
        cost, n_fresh: None, or shape (P,) (a scalar or (1,) for a batch of one), finite.
        n_pos: positions of the model. types: the model's fuel-type names (sorted).
        kinf_hot, kinf_cold: the model's k-inf functions of (t, E).
        ctx: message context with one ``{}`` for the argument name, for example
            ``ToyBWR.evaluate_loading({}) [bwr_toy_data.json]``.

    Returns:
        (t (P, n_pos) integer, E0 (P, n_pos) float, fresh (P, n_pos) bool or None, cost, n_fresh).
        cost and n_fresh are returned as given for a batch input, and as (1,) arrays for a batch
        of one, so the result holds them as they are (3.4).

    Raises:
        ToyBWRInputError: at the first rule that fails.
    """
    ta = np.asarray(t)
    Ea = np.asarray(E0)
    one = ta.ndim == 1
    if ta.ndim != Ea.ndim:
        raise ToyBWRInputError(f"{ctx.format('E0')}: E0 must have the same shape as t {_shape(ta)}; got {_shape(Ea)}")
    if one:
        ta, Ea = ta[None, :], Ea[None, :]
    if ta.ndim != 2 or ta.shape[1] != n_pos:
        raise ToyBWRInputError(f"{ctx.format('t')}: t must have shape (P, {n_pos}) or ({n_pos},); got {_shape(t)}")
    if ta.shape[0] == 0:
        raise ToyBWRInputError(f"{ctx.format('t')}: {EMPTY}")
    if Ea.shape != ta.shape:
        raise ToyBWRInputError(f"{ctx.format('E0')}: E0 must have the same shape as t {_shape(ta)}; got {_shape(Ea)}")
    # E-E05: integer type index (a float array of whole values is converted, 4.3)
    if ta.dtype.kind == "f":
        if not (np.isfinite(ta).all() and (ta == np.floor(ta)).all()):
            raise ToyBWRInputError(f"{ctx.format('t')}: fuel-type index must be whole numbers; got dtype {ta.dtype} with fractions")
        ta = ta.astype(np.int64)
    elif ta.dtype.kind not in "iu":
        raise ToyBWRInputError(f"{ctx.format('t')}: fuel-type index must be integers; got dtype {ta.dtype}")
    nt = len(types)
    if ta.min() < 0 or ta.max() >= nt:
        i, j = np.argwhere((ta < 0) | (ta >= nt))[0]
        raise ToyBWRInputError(f"{ctx.format('t')}: fuel-type index must be 0..{nt - 1} ({', '.join(types)}); "
                               f"got {ta[i, j]} at loading {i}, position {j}")
    # E-E06: exposures
    if Ea.dtype.kind not in "iuf":
        raise ToyBWRInputError(f"{ctx.format('E0')}: exposures must be numbers; got dtype {Ea.dtype}")
    Ea = Ea.astype(float, copy=False)
    bad = ~np.isfinite(Ea) | (Ea < 0)
    if bad.any():
        i, j = np.argwhere(bad)[0]
        raise ToyBWRInputError(f"{ctx.format('E0')}: exposure must be a finite number >= 0 GWd/t; got {Ea[i, j]} "
                               f"at loading {i}, position {j}")
    kneg = (kinf_hot(ta, Ea) <= 0) | (kinf_cold(ta, Ea) <= 0)
    if kneg.any():
        i, j = np.argwhere(kneg)[0]
        hint = "; exposures are in GWd/t (was MWd/t passed?)" if Ea[i, j] > 1000 else ""
        raise ToyBWRInputError(f"{ctx.format('E0')}: exposure {Ea[i, j]:g} GWd/t at loading {i}, position {j} gives "
                               f"non-positive k-inf for type {types[ta[i, j]]}{hint}")
    # E-E07: fresh, cost, n_fresh
    P = ta.shape[0]
    fr = None
    if fresh is not None:
        fa = np.asarray(fresh)
        if one:
            fa = fa[None, :] if fa.ndim == 1 else fa
        if fa.shape != ta.shape:
            raise ToyBWRInputError(f"{ctx.format('fresh')}: fresh must have shape {_shape(t)}; got {_shape(fresh)}")
        if fa.dtype.kind != "b":
            if fa.dtype.kind not in "iuf" or not np.isin(fa, (0, 1)).all():
                raise ToyBWRInputError(f"{ctx.format('fresh')}: fresh must be bool (or 0 and 1); got dtype {fa.dtype}")
        fr = fa.astype(bool, copy=False)
    out = []
    for nm, v in (("cost", cost), ("n_fresh", n_fresh)):
        if v is None:
            out.append(None)
            continue
        va = np.asarray(v)
        if one and va.ndim == 0:
            va = va[None]
        if va.shape != (P,):
            raise ToyBWRInputError(f"{ctx.format(nm)}: {nm} must have shape ({P},); got {_shape(v)}")
        if va.dtype.kind not in "iuf" or not np.isfinite(va).all():
            raise ToyBWRInputError(f"{ctx.format(nm)}: {nm} must be finite numbers")
        out.append(va if one else v)
    return ta, Ea, fr, out[0], out[1]


# ----------------------------------------------------------------------------- physics functions

def check_power_iteration(Ainv, kinf, phi0, tol, max_iter, beta):
    """E-E09 for ``power_iteration``; returns nothing.

    Args: the arguments of ``power_iteration``.

    Raises:
        ToyBWRInputError: Ainv not square 2D; kinf not (P, n) or (n,) with n matching, not finite or
        not > 0; phi0 not (P, n) with positive row sums; tol not > 0; max_iter not an integer >= 1;
        beta not None and not in [0, 1).
    """
    A = np.asarray(Ainv)
    if A.ndim != 2 or A.shape[0] != A.shape[1]:
        raise ToyBWRInputError(f"power_iteration(Ainv): Ainv must be a square 2D array; got {_shape(A)}")
    n = A.shape[0]
    k = np.asarray(kinf)
    if k.ndim not in (1, 2) or k.shape[-1] != n:
        raise ToyBWRInputError(f"power_iteration(kinf): last dimension must be {n} to match Ainv; got {_shape(k)}")
    if k.dtype.kind not in "iuf" or not np.isfinite(k).all() or (k <= 0).any():
        raise ToyBWRInputError("power_iteration(kinf): kinf must be finite numbers > 0")
    if phi0 is not None:
        p = np.asarray(phi0)
        if p.shape != np.atleast_2d(k).shape:
            raise ToyBWRInputError(f"power_iteration(phi0): phi0 must have shape {_shape(np.atleast_2d(k))}; got {_shape(p)}")
        if not (p.sum(axis=1) > 0).all():
            raise ToyBWRInputError("power_iteration(phi0): every row of phi0 must have a positive sum")
    if not _is_num(tol) or not tol > 0:
        raise ToyBWRInputError(f"power_iteration(tol): tol must be > 0; got {tol!r}")
    if not _is_int(max_iter) or max_iter < 1:
        raise ToyBWRInputError(f"power_iteration(max_iter): max_iter must be an integer >= 1; got {max_iter!r}")
    if beta is not None and (not _is_num(beta) or not 0 <= beta < 1):
        raise ToyBWRInputError(f"power_iteration(beta): beta must be None or in [0, 1); got {beta!r}")


def check_build_operator(mask, params, fn="build_operator"):
    """E-E10 for ``build_operator(mask, params)``; returns nothing.

    Raises:
        ToyBWRInputError: mask not 2D bool with a True; params without D > 0, sigma_a > 0, h > 0,
        0 <= albedo <= 1, or a symmetry other than "quarter" or "none".
    """
    m = np.asarray(mask)
    if m.ndim != 2 or m.dtype.kind != "b" or not m.any():
        raise ToyBWRInputError(f"{fn}(mask): mask must be a 2D bool array with at least one True; got {_shape(m)} {m.dtype}")
    for k in ("D", "sigma_a", "h"):
        v = params.get(k)
        if not _is_num(v) or not v > 0 or not math.isfinite(v):
            raise ToyBWRInputError(f"{fn}(params): {k} must be > 0; got {v!r}")
    a = params.get("albedo")
    if not _is_num(a) or not 0 <= a <= 1:
        raise ToyBWRInputError(f"{fn}(params): albedo must be in [0, 1]; got {a!r}")
    if params.get("symmetry", "quarter") not in ("quarter", "none"):
        raise ToyBWRInputError(f"{fn}(params): symmetry must be 'quarter' or 'none'; got {params.get('symmetry')!r}")


def check_solve_core(kinf_map, params, tol):
    """E-E08 for ``solve_core(kinf_map, params, tol)``; returns nothing.

    Raises:
        ToyBWRInputError: map not 2D or 3D; no finite node; an infinity; fuel k-inf not > 0; 3D maps
        with different NaN layouts; params as E-E10; tol not > 0.
    """
    K = np.asarray(kinf_map, float)
    if K.ndim not in (2, 3):
        raise ToyBWRInputError(f"solve_core(kinf_map): kinf_map must be 2D or 3D; got {_shape(K)}")
    K3 = K[None] if K.ndim == 2 else K
    if K3.shape[0] == 0:
        raise ToyBWRInputError(f"solve_core(kinf_map): {EMPTY}")
    if np.isinf(K3).any():
        raise ToyBWRInputError("solve_core(kinf_map): kinf_map must not hold +-inf")
    fuel = np.isfinite(K3[0])
    if not fuel.any():
        raise ToyBWRInputError("solve_core(kinf_map): kinf_map must have at least one finite node")
    for i in range(1, K3.shape[0]):
        diff = np.isfinite(K3[i]) != fuel
        if diff.any():
            a, b = np.argwhere(diff)[0]
            raise ToyBWRInputError(f"solve_core(kinf_map): map {i} has NaN at fuel position ({a}, {b}) of map 0"
                                   if fuel[a, b] else
                                   f"solve_core(kinf_map): map {i} has fuel at ({a}, {b}), where map 0 has NaN")
    if (K3[:, fuel] <= 0).any():
        raise ToyBWRInputError("solve_core(kinf_map): fuel k-inf must be > 0")
    check_build_operator(fuel, params, "solve_core")
    if not _is_num(tol) or not tol > 0:
        raise ToyBWRInputError(f"solve_core(tol): tol must be > 0; got {tol!r}")
