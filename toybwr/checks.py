"""Input checks of the toy BWR model (SPEC-TECH-001 4; SPEC-COMP-M4.3-CHECKS 3 to 6).

Every rule of SPEC-TECH-001 section 4 that runs in Python lives here, so the model code calls one
function per entry point and keeps its own arithmetic unchanged.

* ``ToyBWRInputError``: the one exception class for bad inputs. It is a ``ValueError``, so every
  caller that catches ``ValueError`` today still catches it (SPEC-TECH-001 3.9, OI-4).
* Load-time rules (4.2): ``json_error`` (E-L02) and ``check_data`` (E-L03 to E-L12, with E-L16 and
  E-L17 after E-L08; SPEC-COMP-MC01-FUELLIB 3.8; and E-L19, E-L20 last, the assembly loadings,
  SPEC-COMP-MC02-LOADINGS 3.4, with their formulas in ``loadings_from_descriptors``). E-L13 to E-L15
  need derived values and stay in ``ToyBWR._validate``. ``check_fresh_types`` (E-L18) checks the
  ``fresh_types`` argument of ``ToyBWR`` (FUELLIB 3.3).
* Evaluation-time rules (4.3): ``as_keys`` (E-E01, E-E02), ``as_pattern`` (E-E03), ``as_patterns``
  (E-E04), ``as_loading`` (E-E05 to E-E07, and E-E12 on a problem with a fresh-type selection), ``check_solve_core`` (E-E08), ``check_power_iteration``
  (E-E09), ``check_operator`` (E-E10) and ``as_fuel_type_names`` (E-E13, the ``types`` argument of
  ``ToyBWR.fuel_loadings``; SPEC-COMP-MC02-LOADINGS 3.5). Each returns the input in the form the model computes with,
  or raises ``ToyBWRInputError``.

Message pattern (4.1): ``<context>: <what> must be <rule>; got <value or shape>``. A data-file context
is the file's base name; a method context names the method, the argument and the data file, for
example ``ToyBWR.decode(keys) [bwr_toy_data.json]``. Messages that existed before 1.0.0 keep their
wording (4.1).

A one-dimensional loading is a batch of one (F-0022 option A; SPEC-COMP-M4.3-CHECKS 5): the
``as_*`` functions of the evaluation entry points return it with a leading axis of length 1.

Assumptions: the functions do not change their arguments. They are cheap element-wise passes (plus
one row-wise sort for E-E04); CALC-004 measures their cost (SPEC-TECH-001 4.6, 11.2).
"""
import math
import numbers

import numpy as np


class ToyBWRInputError(ValueError):
    """A bad input to the toy BWR model: a data file, an argument of a public function or a
    command-line value (SPEC-TECH-001 4.1).

    It is a subclass of ``ValueError``. The message follows the pattern
    ``<context>: <what> must be <rule>; got <value>``, or keeps the wording of a check that existed
    before 1.0.0.
    """


# ----------------------------------------------------------------------------
# Small helpers
# ----------------------------------------------------------------------------

def _is_number(v):
    """Return True when ``v`` is an int or float (Python or numpy), not a bool, and finite (E-L05)."""
    return (isinstance(v, (numbers.Integral, numbers.Real)) and not isinstance(v, (bool, np.bool_))
            and math.isfinite(v))


def _is_int(v):
    """Return True when ``v`` is an integer (Python or numpy), not a bool (E-L05 "integer")."""
    return isinstance(v, numbers.Integral) and not isinstance(v, (bool, np.bool_))


def _fail(ctx, text):
    """Raise ``ToyBWRInputError`` with ``"<ctx>: <text>"``."""
    raise ToyBWRInputError(f"{ctx}: {text}")


def _r(v):
    """``repr`` of a value for a message, with numpy scalars shown as plain Python numbers."""
    return repr(v.item() if isinstance(v, np.generic) else v)


def _shape(a):
    """The shape of ``a`` as Python prints it, for messages."""
    return str(tuple(np.shape(a)))


# ----------------------------------------------------------------------------
# Load-time rules (SPEC-TECH-001 4.2)
# ----------------------------------------------------------------------------

#: Sections of the data file (E-L03): name -> required Python type.
SECTIONS = (("geometry", dict), ("diffusion", dict), ("fuel_types", dict), ("cycle", dict),
            ("limits", dict), ("control", dict), ("inventory", list))
#: Required keys of each fuel type (E-L04; ``label`` is optional).
FUEL_KEYS = ("k0", "E_bo", "k_peak", "b", "cold_swing0", "cold_swing_slope", "cost_Musd")
#: Required keys of ``cycle`` (E-L04).
CYCLE_KEYS = ("assembly_power_MWt", "assembly_mass_tHM", "dE_step_GWd_t", "n_steps", "k_target",
              "target_EFPD", "linear_slope_dk_per_GWd_t")
#: Required keys of ``limits`` (E-L04).
LIMIT_KEYS = ("bundle_power_limit_MWt", "SDM_min", "rod_worth_dk_inf")
#: Required keys of ``control`` (E-L04; ``rank_by`` is optional, default "haling").
CONTROL_KEYS = ("enabled", "mode", "ceiling_width", "k_crit", "rod_worth_hot_dk_inf", "search_tol_dk",
                "max_iter", "x_guess", "pc")
#: Required keys of each inventory entry (E-L04).
INVENTORY_KEYS = ("id", "type", "batch", "exposure")
#: Required keys of ``diffusion.hot`` and ``diffusion.cold`` (E-L04).
DIFFUSION_KEYS = ("D_cm", "sigma_a_per_cm", "albedo")


def json_error(name, err):
    """E-L02: the ``ToyBWRInputError`` for a data file that is not valid JSON.

    Args:
        name: the data file's base name.
        err: the ``json.JSONDecodeError`` raised by the parser.

    Returns:
        The exception to raise, with the 4.2 message
        ``<name>: not valid JSON at line <l> column <c> (<parser message>)``.
    """
    return ToyBWRInputError(f"{name}: not valid JSON at line {err.lineno} column {err.colno} ({err.msg})")


def _check_sections(d, name):
    """E-L03: the top level is an object holding every section, each of the right type.

    Args:
        d: the parsed JSON of the data file.
        name: the file's base name, used as the message context.

    Returns:
        None.

    Raises:
        ToyBWRInputError: the top level is not an object, a section of ``SECTIONS`` is missing, or a
            section is not of its type (object or list).
    """
    if not isinstance(d, dict):
        _fail(name, f"the top level must be an object; got {type(d).__name__}")
    for sec, kind in SECTIONS:
        if sec not in d:
            _fail(name, f"missing section {sec!r}")
        if not isinstance(d[sec], kind):
            what = "an object" if kind is dict else "a list"
            _fail(name, f"section {sec!r} must be {what}; got {type(d[sec]).__name__}")


def _check_keys(d, name):
    """E-L04: every key of SPEC-TECH-001 3.5 is present, except the optional and legacy ones.

    Assumes ``_check_sections`` has passed, so every section exists with its type.

    Args:
        d: the parsed JSON of the data file.
        name: the file's base name, used as the message context.

    Returns:
        None.

    Raises:
        ToyBWRInputError: naming the first missing key by its full path (for example
            ``'cycle.n_steps'``), or a ``diffusion.<state>`` or ``fuel_types.<t>`` that is not an
            object.
    """
    def need(sec, keys, prefix):
        """Raise ``ToyBWRInputError`` for the first of ``keys`` missing from ``sec`` (path ``prefix + key``)."""
        for k in keys:
            if k not in sec:
                _fail(name, f"missing key '{prefix}{k}'")

    g = d["geometry"]
    if "quarter_row_lengths" not in g and not ("quarter_grid" in g and "core_radius_nodes" in g):
        _fail(name, "missing key 'geometry.quarter_row_lengths' (or the legacy pair geometry.quarter_grid and "
                    "geometry.core_radius_nodes)")
    need(g, ("node_width_cm", "control_cell"), "geometry.")
    for state in ("hot", "cold"):
        if state not in d["diffusion"]:
            _fail(name, f"missing key 'diffusion.{state}'")
        p = d["diffusion"][state]
        if not isinstance(p, dict):
            _fail(name, f"diffusion.{state} must be an object; got {type(p).__name__}")
        need(p, DIFFUSION_KEYS, f"diffusion.{state}.")
    for t, rec in d["fuel_types"].items():
        if not isinstance(rec, dict):
            _fail(name, f"fuel_types.{t} must be an object; got {type(rec).__name__}")
        need(rec, FUEL_KEYS, f"fuel_types.{t}.")
    need(d["cycle"], CYCLE_KEYS, "cycle.")
    need(d["limits"], LIMIT_KEYS, "limits.")
    need(d["control"], CONTROL_KEYS, "control.")
    for i, e in enumerate(d["inventory"]):
        if isinstance(e, dict):              # a non-object entry is E-L12's fault
            need(e, INVENTORY_KEYS, f"inventory[{i}].")


def _positive(name, path, v, strict=True, form="must be {rule}; got {v!r}"):
    """E-L05 then a lower bound: ``v`` is a finite number, > 0 (``strict``) or >= 0.

    Args:
        name: the file's base name, used as the message context.
        path: the key path of ``v`` in the file, for example ``diffusion.hot.D_cm``.
        v: the value to check.
        strict: True for > 0, False for >= 0.
        form: the text after ``path`` when the bound fails; ``{rule}`` and ``{v!r}`` are filled in.

    Returns:
        None.

    Raises:
        ToyBWRInputError: ``v`` is not a finite number (E-L05), or it breaks the bound.
    """
    rule = "> 0" if strict else ">= 0"
    if not _is_number(v):
        _fail(name, f"{path} must be a finite number {rule}; got {v!r}")
    if (v <= 0) if strict else (v < 0):
        _fail(name, f"{path} " + form.format(rule=rule, v=v))


def _check_geometry(g, name):
    """E-L06 (with E-L05 on its keys): outline, its octant symmetry, node width and control cell.

    Args:
        g: the ``geometry`` section.
        name: the file's base name, used as the message context.

    Returns:
        None.

    Raises:
        ToyBWRInputError: at the first geometry rule broken; a bad ``quarter_row_lengths`` order keeps
            the v0 wording (4.1).
    """
    if "quarter_row_lengths" in g:
        rows = g["quarter_row_lengths"]
        if not isinstance(rows, list) or not all(_is_int(r) for r in rows):
            _fail(name, f"geometry.quarter_row_lengths must be a list of integers; got {rows!r}")
        if not rows or min(rows) < 1 or any(a < b for a, b in zip(rows, rows[1:])):
            # v0 wording kept (4.1)
            _fail(name, "quarter_row_lengths must be positive and non-increasing")
        n = max(len(rows), rows[0])
        mask = np.zeros((n, n), bool)
        for i, r in enumerate(rows):
            mask[i, :r] = True
        if not np.array_equal(mask, mask.T):
            _fail(name, "geometry.quarter_row_lengths must give an outline symmetric about the diagonal "
                        "(octant symmetry)")
    else:
        qg, rad = g["quarter_grid"], g["core_radius_nodes"]
        if not _is_int(qg) or qg < 1:
            _fail(name, f"geometry.quarter_grid must be an integer >= 1; got {qg!r}")
        _positive(name, "geometry.core_radius_nodes", rad)
        # the legacy circular outline is symmetric about the diagonal by construction
    _positive(name, "geometry.node_width_cm", g["node_width_cm"])
    cc = g["control_cell"]
    if not _is_int(cc) or cc < 1:
        _fail(name, f"geometry.control_cell must be an integer >= 1; got {cc!r}")


def _check_diffusion(diff, name):
    """E-L07: ``D_cm`` > 0, ``sigma_a_per_cm`` > 0 and 0 <= ``albedo`` <= 1 for hot and cold.

    Args:
        diff: the ``diffusion`` section.
        name: the file's base name, used as the message context.

    Returns:
        None.

    Raises:
        ToyBWRInputError: naming the first value that is not a finite number or is out of range.
    """
    for state in ("hot", "cold"):
        p = diff[state]
        _positive(name, f"diffusion.{state}.D_cm", p["D_cm"])
        _positive(name, f"diffusion.{state}.sigma_a_per_cm", p["sigma_a_per_cm"])
        a = p["albedo"]
        if not _is_number(a) or not 0 <= a <= 1:
            _fail(name, f"diffusion.{state}.albedo must be in [0, 1]; got {a!r}")


def _check_fuel_types(ft, name):
    """E-L08: at least one type; the v0 rules with their wording; ``b`` and ``cost_Musd`` >= 0;
    ``label`` a string when present.

    Args:
        ft: the ``fuel_types`` section, {type name: record}.
        name: the file's base name, used as the message context.

    Returns:
        None.

    Raises:
        ToyBWRInputError: at the first rule broken; the two v0 rules keep their v0 wording, without
            a file context (4.1).
    """
    if not ft:
        _fail(name, "fuel_types must define at least one fuel type; got none")
    types = sorted(ft)
    for k in FUEL_KEYS:
        if not all(_is_number(ft[t][k]) for t in types):
            raise ToyBWRInputError(f"fuel-type field {k!r} must be finite numbers")   # v0 wording (4.1)
    if any(ft[t]["k0"] <= 0 or ft[t]["k_peak"] <= 0 or ft[t]["E_bo"] < 0 for t in types):
        raise ToyBWRInputError("fuel types need k0 > 0, k_peak > 0 and E_bo >= 0")    # v0 wording (4.1)
    for t in types:
        for k in ("b", "cost_Musd"):
            _positive(name, f"fuel_types.{t}.{k}", ft[t][k], strict=False,
                      form="must be a finite number {rule}; got {v!r}")
        if "label" in ft[t] and not isinstance(ft[t]["label"], str):
            _fail(name, f"fuel_types.{t}.label must be a string; got {ft[t]['label']!r}")


#: Descriptor keys of a fuel type (SPEC-COMP-MC01-FUELLIB 3.2), checked by E-L16.
DESCRIPTOR_KEYS = ("enrichment_wt_pct", "gd2o3_wt_pct", "n_gd_rods")


def _j(v):
    """A value for a message as the data file writes it: ``null``, ``true`` and ``false`` for None
    and the bools, ``repr`` (numpy scalars as plain numbers) otherwise."""
    if v is None or isinstance(v, (bool, np.bool_)):
        return {None: "null", True: "true", False: "false"}[None if v is None else bool(v)]
    return _r(v)


def _check_descriptors(ft, name):
    """E-L16 and E-L17: the descriptor keys of a described fuel type agree with each other and with
    its curve (SPEC-COMP-MC01-FUELLIB 3.8).

    A fuel type is described when it has at least one of ``DESCRIPTOR_KEYS`` or a ``library`` key. A
    2.0.0 data file has no described type, so every file 2.0.0 accepted is still accepted (B-9.11).
    Assumes E-L08 has passed, so the curve keys are finite numbers.

    Args:
        ft: the ``fuel_types`` section, {type name: record}.
        name: the file's base name, used as the message context.

    Returns:
        None.

    Raises:
        ToyBWRInputError: at the first rule broken, types taken in sorted order and rules in the order
            E-L16 (a) to (e), (f1) and (f2), (g1) to (g3) (no Gd and E_bo > 0; Gd and E_bo 0; Gd,
            E_bo > 0 and k_peak <= k0), (h), then E-L17.
    """
    for t in sorted(ft):
        rec = ft[t]
        if "library" not in rec and not any(k in rec for k in DESCRIPTOR_KEYS):
            continue                                   # not described: the 2.0.0 rules only
        p = f"fuel_types.{t}"
        for k in DESCRIPTOR_KEYS:                                                       # (a)
            if k not in rec:
                _fail(name, f"missing key '{p}.{k}'")
        if "library" in rec and not isinstance(rec["library"], (bool, np.bool_)):        # (b)
            _fail(name, f"{p}.library must be true or false; got {_j(rec['library'])}")
        e, g, n = rec["enrichment_wt_pct"], rec["gd2o3_wt_pct"], rec["n_gd_rods"]
        if not _is_number(e) or not 0 < e <= 20:                                          # (c)
            _fail(name, f"{p}.enrichment_wt_pct must be a number in (0, 20]; got {_j(e)}")
        if not _is_int(n) or n < 0:                                                       # (d)
            _fail(name, f"{p}.n_gd_rods must be an integer >= 0; got {_j(n)}")
        if (g is None and n == 0) or (g is not None and (not _is_number(g) or not 0 <= g <= 20)):   # (e)
            _fail(name, f"{p}.gd2o3_wt_pct must be a number in [0, 20] (null only for a type with Gd rods); "
                        f"got {_j(g)}")
        if n == 0 and g != 0:                                                             # (f)
            _fail(name, f"{p} has n_gd_rods 0 but gd2o3_wt_pct {_j(g)}; a type without Gd rods has "
                        f"gd2o3_wt_pct 0")
        if n > 0 and g == 0:
            _fail(name, f"{p} has n_gd_rods {n} but gd2o3_wt_pct 0; a type with Gd rods has gd2o3_wt_pct "
                        f"> 0 (or null when not stated)")
        if n == 0 and rec["E_bo"] > 0:                                                    # (g)
            _fail(name, f"{p} has no Gd rods but E_bo {_j(rec['E_bo'])}; a type without Gd has E_bo 0")
        if n > 0 and rec["E_bo"] == 0:
            _fail(name, f"{p} has {n} Gd rods but E_bo 0; a type with Gd has E_bo > 0 (a two-mode curve)")
        if n > 0 and rec["E_bo"] > 0 and rec["k_peak"] <= rec["k0"]:
            # (g3): a type with Gd has a burnable-absorber rise (B-13.8 item 2; SPEC-COMP-MC01-FUELLIB 3.8)
            _fail(name, f"{p} has {n} Gd rods but k_peak {_j(rec['k_peak'])} is not above k0 "
                        f"{_j(rec['k0'])}; a type with Gd has a burnable-absorber rise (k_peak > k0)")
        if rec["cost_Musd"] <= 0:                                                         # (h)
            _fail(name, f"{p}.cost_Musd must be > 0; got {_j(rec['cost_Musd'])}")
        if rec["E_bo"] == 0 and rec["k_peak"] != rec["k0"]:                               # E-L17
            # exact equality: CALC-017 writes the same number to both keys; anything else makes
            # kinf_two_mode jump at E = 0 (SPEC-TECH-001 8.4)
            _fail(name, f"{p} has E_bo 0, so k_peak must equal k0 (a single-mode curve); got k0 "
                        f"{_j(rec['k0'])}, k_peak {_j(rec['k_peak'])}")


def _check_cycle(c, name):
    """E-L09: every cycle value > 0, ``n_steps`` an integer >= 1.

    Args:
        c: the ``cycle`` section.
        name: the file's base name, used as the message context.

    Returns:
        None.

    Raises:
        ToyBWRInputError: naming the first value that breaks its rule.
    """
    for k in ("assembly_power_MWt", "assembly_mass_tHM", "dE_step_GWd_t"):
        _positive(name, f"cycle.{k}", c[k])
    if not _is_int(c["n_steps"]) or c["n_steps"] < 1:
        _fail(name, f"cycle.n_steps must be an integer >= 1; got {c['n_steps']!r}")
    for k in ("k_target", "target_EFPD", "linear_slope_dk_per_GWd_t"):
        _positive(name, f"cycle.{k}", c[k])


def _check_limits(lim, name):
    """E-L10: every value finite (v0 wording); the power limit and SDM_min > 0 (divisors); the cold
    blade worth >= 0.

    Args:
        lim: the ``limits`` section.
        name: the file's base name, used as the message context.

    Returns:
        None.

    Raises:
        ToyBWRInputError: a value that is not a finite number (v0 wording, 4.1), or a bound broken.
    """
    for k, v in lim.items():
        if not _is_number(v):
            raise ToyBWRInputError(f"limit {k!r} must be a finite number, got {v!r}")   # v0 wording (4.1)
    _positive(name, "limits.bundle_power_limit_MWt", lim["bundle_power_limit_MWt"])
    _positive(name, "limits.SDM_min", lim["SDM_min"])
    _positive(name, "limits.rod_worth_dk_inf", lim["rod_worth_dk_inf"], strict=False)


def _check_control(c, name):
    """E-L11: the v0 control rules with their wording, then ``ceiling_width`` > 0 in ceiling mode.

    Args:
        c: the ``control`` section.
        name: the file's base name, used as the message context.

    Returns:
        None.

    Raises:
        ToyBWRInputError: at the first rule broken; the v0 rules keep their v0 wording, without a
            file context (4.1).
    """
    if c.get("mode") not in ("sequence", "ceiling"):
        raise ToyBWRInputError("control mode must be 'sequence' or 'ceiling'")
    if c.get("rank_by", "haling") not in ("haling", "kinf", "power"):
        raise ToyBWRInputError("control rank_by must be 'haling', 'kinf' or 'power'")
    for k in ("k_crit", "rod_worth_hot_dk_inf", "search_tol_dk", "x_guess", "ceiling_width"):
        if not _is_number(c[k]) or c[k] < 0:
            raise ToyBWRInputError(f"control field {k!r} must be a finite number >= 0")
    if not _is_int(c["max_iter"]) or c["max_iter"] < 1 or not all(isinstance(c[k], bool) for k in ("enabled", "pc")):
        raise ToyBWRInputError("control needs an integer max_iter >= 1 and booleans enabled and pc")
    if c["mode"] == "ceiling" and c["ceiling_width"] <= 0:
        _fail(name, f"control.ceiling_width must be > 0 in ceiling mode; got {c['ceiling_width']!r}")


def _check_inventory(inv, ft, name):
    """E-L12: a non-empty list of objects; a defined type, a non-empty batch name, an exposure in
    0-70 GWd/t (v0 wording) and an id equal to the entry's index. From 2.1.0 the type must not be a
    library type (SPEC-COMP-MC01-FUELLIB 3.8).

    Args:
        inv: the ``inventory`` section (a list).
        ft: the ``fuel_types`` section, for the defined type names.
        name: the file's base name, used as the message context.

    Returns:
        None.

    Raises:
        ToyBWRInputError: naming the first entry that breaks a rule, by its index.
    """
    if not inv:
        _fail(name, "inventory must be a non-empty list; got 0 entries")
    # E-L12 lists only the types the inventory may use (non-library), not every defined one
    # (SPEC-COMP-MC01-FUELLIB 3.8, v1.2, F-0431)
    allowed = ", ".join(sorted(t for t in ft if ft[t].get("library") is not True))
    for i, e in enumerate(inv):
        if not isinstance(e, dict):
            _fail(name, f"inventory[{i}] must be an object; got {type(e).__name__}")
        t = e["type"]
        if not isinstance(t, str) or t not in ft:
            _fail(name, f"inventory[{i}].type {t!r} is not a defined fuel type (the inventory may use: {allowed})")
        if ft[t].get("library") is True:
            # the library is a menu for fresh fuel; the file's own inventory is the default problem,
            # whose types are the non-library ones (SPEC-COMP-MC01-FUELLIB 3.8)
            _fail(name, f"inventory[{i}].type {t!r} is a library type; the data file's inventory uses "
                        f"non-library types only")
        b = e["batch"]
        if not isinstance(b, str) or not b:
            _fail(name, f"inventory[{i}].batch must be a non-empty string; got {b!r}")
        x = e["exposure"]
        if not _is_number(x):
            _fail(name, f"inventory[{i}].exposure must be a finite number; got {x!r}")
        if x < 0 or x > 70:
            raise ToyBWRInputError("candidate exposures must lie in 0-70 GWd/t")      # v0 wording (4.1)
        if not _is_int(e["id"]) or e["id"] != i:
            _fail(name, f"inventory[{i}].id must equal its index {i}; got {e['id']!r}")


#: Assembly-loading keys of a fuel type, in check order (SPEC-COMP-MC02-LOADINGS 3.1).
LOADING_KEYS = ("u235_kg_per_m", "gd2o3_kg_per_m")
#: Keys of the top-level ``loading_basis`` block, in check order (SPEC-COMP-MC02-LOADINGS 3.2).
BASIS_KEYS = ("active_height_m", "n_fuel_rods")
#: Molar masses, g/mol: U-235 and U-238 from the atomic mass evaluation AME2003 (Audi, Wapstra and
#: Thibault 2003), O the IUPAC conventional atomic weight (SPEC-COMP-MC02-LOADINGS 3.2 formula 1).
M_U235, M_U238, M_O = 235.0439299, 238.0507882, 15.999
#: E-L20 tolerance, kg/m: stored values have 6 decimals, so a correct file is off by at most 5e-7
#: (SPEC-COMP-MC02-LOADINGS 3.4; margins in CALC-020).
LOADING_TOL = 1e-6


def loadings_from_descriptors(e, w, n_gd, mass_thm, height_m, n_rods):
    """Return the unrounded assembly loadings of one fuel type (SPEC-COMP-MC02-LOADINGS 3.2).

    The one implementation of the formulas: E-L20 and the generator notebook CALC-020
    (``build/calcs/CALC-020-assembly-loadings.ipynb``) both call it, so the stored values and the
    check cannot drift apart. Every rod holds the same uranium mass; a gadolinia rod adds Gd2O3 at
    ``w`` wt% of its own oxide; U-234 is neglected. The float64 operations run in the order of 3.2.

    Args:
        e: U-235 enrichment, wt% of uranium (``enrichment_wt_pct``).
        w: Gd2O3, wt% of the oxide of one gadolinia rod (``gd2o3_wt_pct``); 0 for a type without Gd.
        n_gd: number of gadolinia rods (``n_gd_rods``).
        mass_thm: uranium mass per assembly, tHM (``cycle.assembly_mass_tHM``).
        height_m: active fuel height, m (``loading_basis.active_height_m``).
        n_rods: fuel rods per assembly, all full length (``loading_basis.n_fuel_rods``).

    Returns:
        ``(u235_kg_per_m, gd2o3_kg_per_m)`` as floats, kg per metre of active height.

    Raises:
        ZeroDivisionError: ``height_m`` or ``n_rods`` is 0, or ``w`` is 100; E-L19 refuses these
            before E-L20 calls it.
    """
    m_u = 1000.0 * mass_thm                                           # kg U per assembly
    a_u = 1.0 / ((e / 100.0) / M_U235 + (1.0 - e / 100.0) / M_U238)   # 1: g/mol at enrichment e
    m_uo2 = m_u / n_rods * (a_u + 2.0 * M_O) / a_u                    # 2, 3: kg UO2 per rod
    m_gd = m_uo2 * w / (100.0 - w)                                    # 4: kg Gd2O3 per Gd rod
    return (e / 100.0) * m_u / height_m, n_gd * m_gd / height_m       # 5


def _check_loadings(d, name):
    """E-L19 and E-L20: the assembly loadings and their basis (SPEC-COMP-MC02-LOADINGS 3.4).

    E-L19 (presence and shape), in this order: ``loading_basis`` an object; its keys present; their
    values valid; then, types in sorted order, rules (a) to (f) per type. E-L20 (values) runs only
    when the file has a basis and E-L19 passed for every type: each stored loading must be within
    ``LOADING_TOL`` of ``loadings_from_descriptors``. A file with no basis and no loading keys (every
    2.1.0 and 2.0.0 file) passes untouched.

    Assumes E-L08, E-L16, E-L17 and E-L09 have passed, so the curve keys, the descriptors of described
    types and ``cycle.assembly_mass_tHM`` (> 0) are valid.

    Args:
        d: the parsed JSON of the data file.
        name: the file's base name, used as the message context.

    Returns:
        None.

    Raises:
        ToyBWRInputError: at the first rule broken, with the 3.4 message.
    """
    ft = d["fuel_types"]
    has = "loading_basis" in d
    if has:
        lb = d["loading_basis"]
        if not isinstance(lb, dict):                                                      # 1
            _fail(name, f"loading_basis must be an object; got {type(lb).__name__}")
        for k in BASIS_KEYS:                                                              # 2
            if k not in lb:
                _fail(name, f"missing key 'loading_basis.{k}'")
        h, nr = lb["active_height_m"], lb["n_fuel_rods"]                                  # 3
        if not _is_number(h) or h <= 0:
            _fail(name, f"loading_basis.active_height_m must be a number > 0; got {_j(h)}")
        if not _is_int(nr) or nr <= 0:
            _fail(name, f"loading_basis.n_fuel_rods must be an integer > 0; got {_j(nr)}")
    for t in sorted(ft):                                                                  # 4
        rec, p = ft[t], f"fuel_types.{t}"
        if not has:
            for k in LOADING_KEYS:                                                        # (a)
                if k in rec:
                    _fail(name, f"{p} has {k} but the file has no loading_basis; add the block or remove "
                                f"the loadings")
            continue
        for k in LOADING_KEYS:                                                            # (b)
            if k not in rec:
                _fail(name, f"missing key '{p}.{k}' (the file has loading_basis, so every fuel type has both "
                            f"loadings)")
        if not any(k in rec for k in DESCRIPTOR_KEYS):                                    # (c)
            _fail(name, f"{p} has no enrichment_wt_pct, gd2o3_wt_pct or n_gd_rods; a file with loading_basis "
                        f"describes every fuel type")
        if rec["gd2o3_wt_pct"] is None:                                                   # (d)
            _fail(name, f"{p} has gd2o3_wt_pct null, so its Gd2O3 loading cannot be checked; a file with "
                        f"loading_basis states gd2o3_wt_pct")
        if rec["n_gd_rods"] > nr:                                                         # (e)
            _fail(name, f"{p} has n_gd_rods {_j(rec['n_gd_rods'])}, more than loading_basis.n_fuel_rods "
                        f"{_j(nr)}")
        for k in LOADING_KEYS:                                                            # (f)
            v = rec[k]
            if not _is_number(v) or v < 0:
                _fail(name, f"{p}.{k} must be a number >= 0; got {_j(v)}")
    if not has:
        return
    mass = d["cycle"]["assembly_mass_tHM"]
    for t in sorted(ft):                                                                  # E-L20
        rec = ft[t]
        e, w, n = rec["enrichment_wt_pct"], rec["gd2o3_wt_pct"], rec["n_gd_rods"]
        for k, x in zip(LOADING_KEYS, loadings_from_descriptors(e, w, n, mass, h, nr)):
            if abs(rec[k] - x) > LOADING_TOL:
                _fail(name, f"fuel_types.{t}.{k} is {_j(rec[k])}, but enrichment_wt_pct {_j(e)}, gd2o3_wt_pct "
                            f"{_j(w)}, n_gd_rods {_j(n)} and loading_basis give {round(x, 6)!r} (tolerance "
                            f"{LOADING_TOL!r} kg/m)")


def check_data(d, name):
    """Check a loaded data file against E-L03 to E-L12 (SPEC-TECH-001 4.2), in that order, with
    E-L16 and E-L17 right after E-L08 (SPEC-COMP-MC01-FUELLIB 3.8) and E-L19, E-L20 last
    (SPEC-COMP-MC02-LOADINGS 3.4).

    E-L05 (numbers are int or float, not bool, finite, integers where 3.5 says int) is applied by each
    of E-L06 to E-L12 to its own keys, as the first step of that rule (SPEC-COMP-M4.3-CHECKS 3).

    Args:
        d: the parsed JSON of the file. It is not changed.
        name: the file's base name, used as the message context.

    Returns:
        None.

    Raises:
        ToyBWRInputError: at the first rule the file breaks.
    """
    _check_sections(d, name)
    _check_keys(d, name)
    _check_geometry(d["geometry"], name)
    _check_diffusion(d["diffusion"], name)
    _check_fuel_types(d["fuel_types"], name)
    _check_descriptors(d["fuel_types"], name)
    _check_cycle(d["cycle"], name)
    _check_limits(d["limits"], name)
    _check_control(d["control"], name)
    _check_inventory(d["inventory"], d["fuel_types"], name)
    _check_loadings(d, name)


def check_fresh_types(fresh_types, d, name):
    """E-L18: check the ``fresh_types`` argument of ``ToyBWR`` (SPEC-COMP-MC01-FUELLIB 3.3).

    Runs after ``check_data``, so ``d`` is a valid data file.

    Args:
        fresh_types: None, ``"all"``, or a list or tuple of fuel-type names (str).
        d: the checked data file (its ``fuel_types`` and ``inventory`` are read).
        name: the file's base name; the context is ``ToyBWR(fresh_types) [<name>]``.

    Returns:
        None for None (the default problem); otherwise the selected names, expanded ("all" gives
        every fuel type of the file) and sorted.

    Raises:
        ToyBWRInputError: a wrong kind, a str other than "all" (with a hint when it is "all" in
            another letter case), a non-str element, an empty list, a name given twice, an unknown
            name (with a hint when it is the only name and reads "all" in any letter case, F-0564),
            or a file whose inventory has no fresh entry (3.3 table).
    """
    if fresh_types is None:
        return None
    ctx = f"ToyBWR(fresh_types) [{name}]"
    ft = d["fuel_types"]
    kinds = "fresh_types must be None, 'all' or a list of fuel-type names"
    if isinstance(fresh_types, str):
        if fresh_types.casefold() == "all" and fresh_types != "all":   # F-0564: "ALL", "All"
            _fail(ctx, f"{kinds}; got {fresh_types!r} (did you mean 'all'?)")
        if fresh_types != "all":
            _fail(ctx, f"{kinds}; got {fresh_types!r} (put one name in a list: [{fresh_types!r}])")
        sel = sorted(ft)
    elif isinstance(fresh_types, (list, tuple)):
        if not fresh_types:
            _fail(ctx, f"fresh_types must name at least one fuel type; got {list(fresh_types)!r}")
        seen = set()
        for i, t in enumerate(fresh_types):
            if not isinstance(t, str):
                _fail(ctx, f"fresh_types[{i}] must be a fuel-type name (str); got {_r(t)}")
            if t not in ft:
                # F-0564: a lone undefined name that reads "all" (what --fresh-types ALL passes) gets a
                # hint; in a longer list "all" cannot be combined with names, so the full list stays
                if len(fresh_types) == 1 and t.casefold() == "all":
                    if t == "all":
                        _fail(ctx, f"fresh_types[0] {t!r} is not a fuel type of this data file; "
                                   "give 'all' on its own, not in a list")
                    _fail(ctx, f"fresh_types[0] {t!r} is not a fuel type of this data file; did you mean 'all'?")
                _fail(ctx, f"fresh_types[{i}] {t!r} is not a fuel type of this data file "
                           f"(defined: {', '.join(sorted(ft))})")
            if t in seen:
                _fail(ctx, f"fresh_types names {t!r} twice")
            seen.add(t)
        sel = sorted(str(t) for t in fresh_types)
    else:
        _fail(ctx, f"{kinds}; got {_r(fresh_types)}")
    if not any(e["batch"] == "fresh" for e in d["inventory"]):
        _fail(ctx, "fresh_types needs at least one fresh entry in the inventory to set the number of fresh "
                   "candidates per type; this data file has none")
    return sel


# ----------------------------------------------------------------------------
# Evaluation-time rules (SPEC-TECH-001 4.3)
# ----------------------------------------------------------------------------

def as_fuel_type_names(types, ft, ctx):
    """E-E13: check the ``types`` argument of ``ToyBWR.fuel_loadings`` (SPEC-COMP-MC02-LOADINGS 3.5).

    Args:
        types: None, or a list or tuple of fuel-type names (str).
        ft: the data file's ``fuel_types`` section, for the defined names.
        ctx: the message context, ``ToyBWR.fuel_loadings(types) [<file>]``.

    Returns:
        The names as a sorted list without duplicates; every name of ``ft`` for None; ``[]`` for an
        empty list.

    Raises:
        ToyBWRInputError: a str (with a hint to put it in a list), another kind, an element that is
            not a str, or a name the data file does not define (with every defined name, sorted,
            FUELLIB 3.8.1).
    """
    if types is None:
        return sorted(ft)
    kinds = "types must be None or a list of fuel-type names"
    if isinstance(types, str):
        _fail(ctx, f"{kinds}; got the str {types!r} (write [{types!r}])")
    if not isinstance(types, (list, tuple)):
        _fail(ctx, f"{kinds}; got {type(types).__name__}")
    for i, t in enumerate(types):
        if not isinstance(t, str):
            _fail(ctx, f"types[{i}] must be a fuel-type name (str); got {_r(t)}")
        if t not in ft:
            _fail(ctx, f"types[{i}] {t!r} is not a fuel type of this data file (defined: {', '.join(sorted(ft))})")
    return sorted(set(types))


def _numeric(a, ctx, what):
    """Return ``a`` as an array; raise unless its dtype is an int or float type (bool is refused).

    Args:
        a: the argument as given (array-like).
        ctx: the message context.
        what: the argument's name in the message.

    Returns:
        ``np.asarray(a)`` (no copy when ``a`` already is an array).

    Raises:
        ToyBWRInputError: ``<ctx>: <what> must be numbers; got dtype <dtype>``.
    """
    a = np.asarray(a)
    if a.dtype.kind not in "iuf":
        _fail(ctx, f"{what} must be numbers; got dtype {a.dtype}")
    return a


def _batch(a, width, ctx, what):
    """Return ``a`` as a (P, width) batch; a 1D array of length ``width`` is a batch of one (F-0022 A).

    P is the number of loadings (rows) in the batch.

    Args:
        a: an array.
        width: the required length of each row (n_cand or n_pos).
        ctx: the message context.
        what: the argument's name in the message.

    Returns:
        ``a`` itself when it is 2D, else a (1, width) view of it.

    Raises:
        ToyBWRInputError: for any other shape, and for P = 0 ("at least one loading is needed").
    """
    if a.ndim == 1 and a.shape[0] == width:
        return a[None, :]
    if a.ndim != 2 or a.shape[1] != width:
        _fail(ctx, f"{what} must have shape (P, {width}) or ({width},); got {_shape(a)}")
    if a.shape[0] == 0:
        _fail(ctx, f"at least one loading is needed; got shape {_shape(a)}")
    return a


def _first(mask):
    """The index tuple of the first True of a bool array (row-major order)."""
    return np.unravel_index(int(np.argmax(mask)), mask.shape)


def as_keys(keys, n_cand, ctx):
    """E-E01, E-E02: check the keys given to ``decode``.

    Args:
        keys: (P, n_cand) or (n_cand,) numbers; values outside [0, 1] are allowed (E-E02, B-9.11).
        n_cand: the number of candidates.
        ctx: the message context, e.g. ``ToyBWR.decode(keys) [bwr_toy_data.json]``.

    Returns:
        A float (P, n_cand) array (no copy when the input already is one).

    Raises:
        ToyBWRInputError: non-numeric, wrong shape, P = 0, or a value that is not finite.
    """
    a = _numeric(keys, ctx, "keys")
    if a.ndim != 1 and not (a.ndim == 2 and a.shape[1] == n_cand):
        _fail(ctx, f"keys must have shape (P, {n_cand}); got {_shape(a)}")
    a = _batch(a, n_cand, ctx, "keys")
    a = np.asarray(a, float)
    fin = np.isfinite(a)
    if not fin.all():
        i, j = _first(~fin)
        _fail(ctx, f"keys must be finite; got {_r(a[i, j])} at loading {i}, candidate {j}")
    return a


def as_pattern(pattern, n_pos, n_cand, ctx):
    """E-E03: check the loading pattern given to ``encode``.

    Args:
        pattern: (n_pos,) integer candidate ids.
        n_pos, n_cand: core positions and candidates.
        ctx: the message context.

    Returns:
        The pattern as an integer (n_pos,) array.

    Raises:
        ToyBWRInputError: not integer, wrong shape, an id outside 0..n_cand-1, or an id twice.
    """
    p = np.asarray(pattern)
    if p.dtype.kind not in "iu":
        _fail(ctx, f"pattern must be integer candidate ids; got dtype {p.dtype}")
    if p.shape != (n_pos,):
        _fail(ctx, f"pattern must have shape ({n_pos},); got {_shape(p)}")
    bad = (p < 0) | (p >= n_cand)
    if bad.any():
        k = int(np.argmax(bad))
        _fail(ctx, f"candidate ids must be 0..{n_cand - 1}; got {int(p[k])} at position {k}")
    s = np.sort(p)
    dup = s[1:] == s[:-1]
    if dup.any():
        _fail(ctx, f"candidate {int(s[1:][dup][0])} appears twice")
    return p


def _ids_list(pos):
    """'7 and 22', or '7, 22 and 30' for the positions of a repeated candidate."""
    pos = [str(int(x)) for x in pos]
    return pos[0] if len(pos) == 1 else ", ".join(pos[:-1]) + " and " + pos[-1]


def as_patterns(pat, n_pos, n_cand, ctx):
    """E-E04: check the loading patterns given to ``evaluate_patterns``.

    Args:
        pat: (P, n_pos) or (n_pos,) integer candidate ids.
        n_pos, n_cand: core positions and candidates.
        ctx: the message context.

    Returns:
        An integer (P, n_pos) array (no copy when the input already is one).

    Raises:
        ToyBWRInputError: not integer, wrong shape, P = 0, an id outside 0..n_cand-1, or a candidate
            loaded twice in one loading (one row-wise sort finds it).
    """
    p = np.asarray(pat)
    if p.dtype.kind not in "iu":
        _fail(ctx, f"pat must be integer candidate ids; got dtype {p.dtype}")
    p = _batch(p, n_pos, ctx, "pat")
    bad = (p < 0) | (p >= n_cand)
    if bad.any():
        i, j = _first(bad)
        _fail(ctx, f"candidate ids must be 0..{n_cand - 1}; got {int(p[i, j])} at loading {i}, position {j}")
    s = np.sort(p, axis=1)
    dup = s[:, 1:] == s[:, :-1]
    if dup.any():
        i = int(np.argmax(dup.any(axis=1)))
        c = int(s[i, 1:][dup[i]][0])
        _fail(ctx, f"loading {i} loads candidate {c} at positions {_ids_list(np.flatnonzero(p[i] == c))}")
    return p


def as_loading(t, E0, fresh, cost, n_fresh, *, n_pos, types, kinf_hot, kinf_cold, ctx, fresh_types=None):
    """E-E05 to E-E07, and E-E12: check the loadings given to ``evaluate_loading``.

    A batch of one (F-0022 A): ``t`` and ``E0`` both of shape (n_pos,), ``fresh`` (n_pos,), and
    ``cost`` and ``n_fresh`` scalars or shape (1,). The rule is all or nothing per call: a 1D
    ``fresh`` with a 2D ``t`` is a shape error.

    Args:
        t: fuel-type indexes, integer (or float with whole values), (P, n_pos) or (n_pos,).
        E0: BOC exposures in GWd/t, the shape of ``t``.
        fresh: None or a bool-like array of the shape of ``t``.
        cost, n_fresh: None or finite values of shape (P,).
        n_pos: core positions.
        types: the fuel-type names, in index order.
        kinf_hot, kinf_cold: the model's k-inf functions ``(t, E) -> k``, for the E-E06 rule.
        ctx: a function ``arg -> context string`` (the context names the argument).
        fresh_types: keyword only; None, or the fresh types of a problem built with a selection.
            When given with ``fresh``, every position marked fresh must hold one of them (E-E12,
            SPEC-COMP-MC01-FUELLIB 3.4). None runs no such check, as before 2.1.0.

    Returns:
        ``(t, E0, fresh, cost, n_fresh)`` in batch form: t int (P, n_pos), E0 float (P, n_pos),
        fresh bool (P, n_pos) or None, cost and n_fresh (P,) arrays or None.

    Raises:
        ToyBWRInputError: at the first rule broken, naming the argument, the loading and position.
    """
    n_types = len(types)
    # E-E05: fuel types
    ta = np.asarray(t)
    if ta.dtype.kind == "f":
        whole = np.isfinite(ta) & (ta == np.floor(ta))
        if whole.all():
            ta = ta.astype(np.int64)            # whole values are accepted (note 4, E-E05)
        else:
            # Batch form first, so the message can name loading and position (4.1 "got <value>");
            # an array of another shape stops here with the shape message instead.
            tb = _batch(ta, n_pos, ctx("t"), "t")
            i, j = _first(~whole.reshape(tb.shape))
            _fail(ctx("t"), f"fuel-type indexes must be whole numbers; got {_r(tb[i, j])} at loading {i}, "
                            f"position {j}")
    elif ta.dtype.kind not in "iu":
        _fail(ctx("t"), f"fuel-type indexes must be integers; got dtype {ta.dtype}")
    one = ta.ndim == 1
    ta = _batch(ta, n_pos, ctx("t"), "t")
    P = ta.shape[0]
    bad = (ta < 0) | (ta >= n_types)
    if bad.any():
        i, j = _first(bad)
        _fail(ctx("t"), f"fuel-type index must be 0..{n_types - 1} ({', '.join(types)}); got {int(ta[i, j])} "
                        f"at loading {i}, position {j}")
    # E-E06: exposures
    Ea = _numeric(E0, ctx("E0"), "E0")
    want = (n_pos,) if one else (P, n_pos)
    if Ea.shape != want:
        _fail(ctx("E0"), f"E0 must have shape {want} (the shape of t); got {_shape(Ea)}")
    Ea = np.asarray(Ea, float).reshape(P, n_pos)
    fin = np.isfinite(Ea)
    if not fin.all():
        i, j = _first(~fin)
        _fail(ctx("E0"), f"exposures must be finite; got {_r(Ea[i, j])} at loading {i}, position {j}")
    neg = Ea < 0
    if neg.any():
        i, j = _first(neg)
        _fail(ctx("E0"), f"exposures must be >= 0 GWd/t; got {Ea[i, j]:g} at loading {i}, position {j}")
    nonpos = (kinf_hot(ta, Ea) <= 0) | (kinf_cold(ta, Ea) <= 0)
    if nonpos.any():
        i, j = _first(nonpos)
        v = Ea[i, j]
        hint = "; exposures are in GWd/t (was MWd/t passed?)" if v > 1000 else ""
        _fail(ctx("E0"), f"exposure {v:g} GWd/t at loading {i}, position {j} gives non-positive k-inf for type "
                         f"{types[ta[i, j]]}{hint}")
    # E-E07: fresh mask, cost and fresh count
    fr = None
    if fresh is not None:
        fa = np.asarray(fresh)
        if fa.shape != want:
            _fail(ctx("fresh"), f"fresh must have shape {want}; got {_shape(fa)}")
        if fa.dtype.kind != "b":
            if fa.dtype.kind not in "iuf" or not np.all((fa == 0) | (fa == 1)):
                _fail(ctx("fresh"), f"fresh must be bool (or 0 and 1); got dtype {fa.dtype}")
        fr = np.asarray(fa, bool).reshape(P, n_pos)
        if fresh_types is not None:
            # E-E12: a fresh position must hold a fresh type of this problem
            allowed = np.array([n in fresh_types for n in types])
            badf = fr & ~allowed[ta]
            if badf.any():
                i, j = _first(badf)
                _fail(ctx("fresh"), f"loading {i}, position {j} is marked fresh with type {types[ta[i, j]]}, which is "
                                    f"not a fresh type of this problem (fresh types: {', '.join(fresh_types)})")
    out = []
    for name, v in (("cost", cost), ("n_fresh", n_fresh)):
        if v is None:
            out.append(None)
            continue
        va = np.asarray(v)
        if not (va.shape == (P,) or (one and va.shape == ())):
            _fail(ctx(name), f"{name} must have shape ({P},); got {_shape(va)}")
        if va.dtype.kind not in "iuf" or not np.all(np.isfinite(va)):
            _fail(ctx(name), f"{name} must be finite numbers; got {_r(va.tolist())}")
        out.append(va.reshape(P))
    return ta, Ea, fr, out[0], out[1]


def _check_params(params, ctx):
    """E-E10 on a parameter dict: ``D``, ``sigma_a``, ``h`` > 0, 0 <= ``albedo`` <= 1, ``symmetry``.

    Args:
        params: the dict given to ``build_operator`` or ``solve_core``; ``symmetry`` is optional
            (default "quarter").
        ctx: the message context, for example ``build_operator(params)``.

    Returns:
        None.

    Raises:
        ToyBWRInputError: ``params`` is not a dict, a key is missing, or a value breaks its rule.
    """
    if not isinstance(params, dict):
        _fail(ctx, f"params must be a dict; got {type(params).__name__}")
    for k in ("D", "sigma_a", "h"):
        if k not in params:
            _fail(ctx, f"params must have the key {_r(k)}")
        if not _is_number(params[k]) or params[k] <= 0:
            _fail(ctx, f"{k} must be a finite number > 0; got {_r(params[k])}")
    if "albedo" not in params:
        _fail(ctx, "params must have the key 'albedo'")
    a = params["albedo"]
    if not _is_number(a) or not 0 <= a <= 1:
        _fail(ctx, f"albedo must be in [0, 1]; got {_r(a)}")
    sym = params.get("symmetry", "quarter")
    if sym not in ("quarter", "none"):
        _fail(ctx, f"symmetry must be 'quarter' or 'none'; got {_r(sym)}")


def check_operator(mask, params):
    """E-E10: check the inputs of ``build_operator``.

    Args:
        mask: 2D bool array with at least one True.
        params: dict with ``D``, ``sigma_a``, ``h`` (> 0), ``albedo`` (0 to 1), optional ``symmetry``.

    Raises:
        ToyBWRInputError: naming ``build_operator(mask)`` or ``build_operator(params)``.
    """
    m = np.asarray(mask)
    if m.dtype.kind != "b" or m.ndim != 2:
        _fail("build_operator(mask)", f"mask must be a 2D bool array; got dtype {m.dtype}, shape {_shape(m)}")
    if not m.any():
        _fail("build_operator(mask)", "mask must hold at least one fuel node (True); got none")
    _check_params(params, "build_operator(params)")


def check_solve_core(kinf_map, params, tol):
    """E-E08: check the inputs of ``solve_core``.

    Args:
        kinf_map: (nx, ny) or (P, nx, ny) nodal k-inf, NaN where there is no fuel.
        params: as for ``build_operator`` (E-E10).
        tol: the stop tolerance, > 0.

    Returns:
        The maps as a float array of the given shape.

    Raises:
        ToyBWRInputError: wrong dimensions, no fuel, an infinity, k-inf <= 0, NaN layouts that differ
            between maps, bad params, or tol <= 0.
    """
    K = _numeric(kinf_map, "solve_core(kinf_map)", "kinf_map")
    if K.ndim not in (2, 3):
        _fail("solve_core(kinf_map)", f"kinf_map must be 2D (nx, ny) or 3D (P, nx, ny); got shape {_shape(K)}")
    K = np.asarray(K, float)
    K3 = K[None] if K.ndim == 2 else K
    if K3.shape[0] == 0:
        _fail("solve_core(kinf_map)", f"at least one map is needed; got shape {_shape(K)}")
    if np.isinf(K3).any():
        p, i, j = _first(np.isinf(K3))
        _fail("solve_core(kinf_map)", f"k-inf must not be infinite; got {_r(K3[p, i, j])} in map {p} at ({i}, {j})")
    fuel = ~np.isnan(K3[0])
    if not fuel.any():
        _fail("solve_core(kinf_map)", "kinf_map must hold at least one fuel node (a finite value); got none")
    for p in range(1, K3.shape[0]):
        diff = np.isnan(K3[p]) != ~fuel
        if diff.any():
            i, j = _first(diff)
            if fuel[i, j]:
                _fail("solve_core(kinf_map)", f"map {p} has NaN at fuel position ({i}, {j}) of map 0")
            _fail("solve_core(kinf_map)", f"map {p} has a value at ({i}, {j}), where map 0 has no fuel")
    low = fuel[None] & (K3 <= 0)
    if low.any():
        p, i, j = _first(low)
        _fail("solve_core(kinf_map)", f"fuel k-inf must be > 0; got {_r(K3[p, i, j])} in map {p} at ({i}, {j})")
    _check_params(params, "solve_core(params)")
    if not _is_number(tol) or tol <= 0:
        _fail("solve_core(tol)", f"tol must be a finite number > 0; got {_r(tol)}")
    return K


def check_power_iteration(Ainv, kinf, phi0, tol, max_iter, beta):
    """E-E09: check the inputs of ``power_iteration``.

    Args:
        Ainv: square 2D numeric array (n, n).
        kinf: (P, n) or (n,) k-inf, finite and > 0.
        phi0: None, or (P, n) with positive row sums (P = 1 for a 1D ``kinf``).
        tol: > 0.  max_iter: an integer >= 1.  beta: None or 0 <= beta < 1.

    Raises:
        ToyBWRInputError: naming ``power_iteration(<argument>)``.
    """
    A = _numeric(Ainv, "power_iteration(Ainv)", "Ainv")
    if A.ndim != 2 or A.shape[0] != A.shape[1] or A.shape[0] == 0:
        _fail("power_iteration(Ainv)", f"Ainv must be a square 2D array; got shape {_shape(A)}")
    n = A.shape[0]
    k = _numeric(kinf, "power_iteration(kinf)", "kinf")
    if k.ndim not in (1, 2):
        _fail("power_iteration(kinf)", f"kinf must have shape (P, {n}) or ({n},); got {_shape(k)}")
    if k.shape[-1] != n:
        _fail("power_iteration(kinf)", f"last dimension must be {n} to match Ainv; got {k.shape[-1]}")
    k2 = k.reshape(-1, n)
    if k2.shape[0] == 0:
        _fail("power_iteration(kinf)", f"at least one row is needed; got shape {_shape(k)}")
    if not np.all(np.isfinite(k2)) or not np.all(k2 > 0):
        i, j = _first(~(np.isfinite(k2) & (k2 > 0)))
        _fail("power_iteration(kinf)", f"kinf must be finite and > 0; got {_r(k2[i, j])} at row {i}, node {j}")
    if phi0 is not None:
        p = _numeric(phi0, "power_iteration(phi0)", "phi0")
        if p.shape != k2.shape:
            _fail("power_iteration(phi0)", f"phi0 must have shape {k2.shape}; got {_shape(p)}")
        s = p.sum(axis=1)
        if not np.all(np.isfinite(p)) or not np.all(s > 0):
            _fail("power_iteration(phi0)", "phi0 must be finite with a positive sum in every row")
    if not _is_number(tol) or tol <= 0:
        _fail("power_iteration(tol)", f"tol must be a finite number > 0; got {_r(tol)}")
    if not _is_int(max_iter) or max_iter < 1:
        _fail("power_iteration(max_iter)", f"max_iter must be an integer >= 1; got {_r(max_iter)}")
    if beta is not None and (not _is_number(beta) or not 0 <= beta < 1):
        _fail("power_iteration(beta)", f"beta must be None or in [0, 1); got {_r(beta)}")
