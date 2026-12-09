"""Fuel data of gatool: the fresh-type selection, the fresh types of a problem, descriptors and loadings.

Every fuel-data rule of the technical spec, Section 3.2, lives here (rules R1 to R6, R8, R11, R15 in
M4.2a; the genes of R7, R10, R12 to R14 follow in M4.2b).  Terms:

* **selection**: the list of fresh types the user allows for one problem (``fuel.fresh_types``),
  passed unchanged to ``ToyBWR(path, fresh_types=...)``; ``"all"`` or a list of names.  An explicit
  list is always a selection, even ``["A", "B"]``.
* **fresh types of the problem**: the types the problem may load fresh, in data-file order (R8).
* **descriptor**: one of the three keys of ``DATA_DESCRIPTORS`` in a fuel-type record.  Descriptors
  are read and recorded, never dropped, and set no gene except the presets' old gene (R3).
* **assembly loading**: the U-235 and Gd2O3 mass of one assembly per metre of active height, kg/m
  (``LOADING_KEYS``).  Resolved and recorded for every type of the data file (R5); in M4.2a no gene
  uses them.
* **the table**: the user's ``[fuel.<type>]`` rows (spec Table 13), which fill what the data file
  lacks and never replace it (R4).
* **m0**: the default model ``ToyBWR(path)``; **m**: the model of the problem (``m0`` itself when
  there is no selection).
"""
import inspect
import json
import math

#: The descriptor keys, in this order (R1).  Equal to toybwr's ``toybwr.checks.DESCRIPTOR_KEYS``
#: (a test checks it); the tool keeps its own constant because toybwr's name is not public and does not
#: exist in toybwr 2.0.0.
DATA_DESCRIPTORS = ("enrichment_wt_pct", "gd2o3_wt_pct", "n_gd_rods")
#: The two assembly-loading keys, kg/m (R5).  toybwr 2.2.0's final names, equal to
#: ``toybwr.checks.LOADING_KEYS`` (checked at M4.1d on the released code; test 18 keeps checking it).
LOADING_KEYS = ("u235_kg_per_m", "gd2o3_kg_per_m")
#: The old CP gene (revision 2's enrichment and Gd-rod gene), pinned to these two descriptors (R7).
OLD_GENE = ("enrichment_wt_pct", "n_gd_rods")
#: Revision 2's names of the two descriptors, refused with E6 and a message that gives the new names (R2).
OLD_NAMES = {"u235_wt": "enrichment_wt_pct", "n_gd": "n_gd_rods"}
#: Keys ``validate`` writes into the resolved [fuel] section (R11).  They are derived from the hashed
#: configuration and the data file, so the hash and W3 leave them out.
DERIVED = ("fresh", "descriptors", "loadings", "source", "gene")


def _toybwr():
    """The ToyBWR class (imported here so that a test can replace it, and gatool imports without toybwr)."""
    from toybwr import ToyBWR
    return ToyBWR


def _number(v):
    """True if v is a JSON or TOML number (int or float, not bool)."""
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def file_types(path):
    """Fuel-type names of a data file, in data-file order, read from its JSON without building a model.

    Args:
        path: the data file.

    Returns:
        The list of keys of its ``fuel_types`` object, or None when the file cannot be read or has no
        such object (the model build then reports E8 with toybwr's own message).

    Raises:
        Nothing.
    """
    try:
        with open(path) as f:
            ft = json.load(f).get("fuel_types")
    except (OSError, ValueError, AttributeError):
        return None
    return list(ft) if isinstance(ft, dict) else None


def check_selection(sel, names):
    """Errors E13, E14 and E16 of a selection, found before any model is built (spec Table 14).

    Args:
        sel: the value of ``fuel.fresh_types`` (None for no selection).
        names: the fuel-type names of the data file (``file_types``), or None if the file cannot be
            read (the names are then not checked; E8 follows from the model build).

    Returns:
        A list of (code, message); empty when the selection is usable or absent.

    Raises:
        Nothing.
    """
    if sel is None:
        return []
    errors = []
    if not (sel == "all" or (isinstance(sel, list) and all(isinstance(t, str) for t in sel))):
        errors.append(("E13", f"fuel.fresh_types = {sel!r} must be \"all\" or a list of fuel-type names"
                              + (f"; the data file defines {names}" if names else "")))
    elif sel == []:
        errors.append(("E14", "fuel.fresh_types is an empty list: a problem needs at least one fresh type"))
    elif isinstance(sel, list):
        twice = sorted({t for t in sel if sel.count(t) > 1})
        unknown = [t for t in sel if names is not None and t not in names]
        if twice:
            errors.append(("E13", f"fuel.fresh_types names {twice} more than once"))
        if unknown:
            errors.append(("E13", f"fuel.fresh_types names {unknown}, not in the data file; it defines {names}"))
    if "fresh_types" not in inspect.signature(_toybwr().__init__).parameters:
        errors.append(("E16", "fuel.fresh_types is set, but the installed toybwr has no fresh-type selection "
                              "(it needs toybwr 2.1.0 or later)"))
    return errors


def build_models(cfg, selection=True):
    """The models of a run: (m, m0) (technical Section 2, item 2).

    Args:
        cfg: the resolved configuration (``run.core`` or ``run.data``, ``fuel.fresh_types``).
        selection: False builds the default model only (used after a selection error, so the other
            checks still run).

    Returns:
        (m, m0): m0 = ToyBWR(path), the default model (regions, CP reference state, normalizations,
        the data file's loadings); m = ToyBWR(path, fresh_types=sel) under a selection, else m0 itself,
        so the default problem builds one model.

    Raises:
        Whatever toybwr raises for a data file or a selection it cannot load (the caller reports E8 with
        toybwr's message).
    """
    from .settings import data_path
    T, path = _toybwr(), data_path(cfg)
    m0 = T(path)
    sel = cfg["fuel"].get("fresh_types") if selection else None
    return (m0 if sel is None else T(path, fresh_types=sel)), m0


def fresh_types_in_file_order(m):
    """The fresh types of the problem of model m, in data-file order (R8).

    Args:
        m: a ToyBWR.  toybwr 2.1.0 and later give ``m.fresh_types`` (sorted by name); toybwr 2.0.0 has
            none, so the types of its fresh candidates are taken.

    Returns:
        List of type names, ordered as the keys of the data file's ``fuel_types``.

    Raises:
        Nothing for a model toybwr built.
    """
    names = getattr(m, "fresh_types", None)
    if names is None:
        names = {m.types[i] for i in m.cand_type[m.cand_batch == "fresh"]}
    order = list(m.data["fuel_types"])
    return [t for t in order if t in set(names)]


def _value(t, key, rec, row, errors, what, loading=False):
    """One resolved value and its source by R3 (data file, then table, else missing), with E12 (b), (e).

    Args:
        t, key: fuel type and key; rec: the data file's values for t (dict); row: the table's row for t.
        errors: list the E12 errors are appended to; what: "descriptor" or "loading" (for messages).
        loading: True adds the loading checks (finite and not negative).

    Returns:
        (value or None, "data" | "table" | "missing").

    Raises:
        Nothing.
    """
    vals = {}
    for src, v in (("data", rec.get(key)), ("table", row.get(key))):
        if v is None:
            continue                        # null or absent: a missing value, not an error (R3)
        if not _number(v) or (loading and (not math.isfinite(v) or v < 0)):
            kind = "a non-negative finite number" if loading else "a number"
            where = "the data file" if src == "data" else f"[fuel.{t}]"
            errors.append(("E12", f"(e) {what} {key} of fuel type {t!r} in {where} is {v!r}; it must be {kind} "
                                  "or null"))
            continue
        vals[src] = v
    if "data" in vals and "table" in vals and float(vals["data"]) != float(vals["table"]):
        errors.append(("E12", f"(b) [fuel.{t}] {key} = {vals['table']!r} differs from the data file's "
                              f"{vals['data']!r}; the table fills what the data file lacks and never replaces it"))
    for src in ("data", "table"):
        if src in vals:
            return vals[src], src
    return None, "missing"


def _rows(cfg, order):
    """The table's rows for types of the data file ({type: row dict}); rows of other types are ignored
    here (validate reports a user row of such a type as E6, R4)."""
    return {t: r for t, r in cfg["fuel"].items() if t in order and isinstance(r, dict)}


def resolve_fuel(cfg, m, m0):
    """Resolve the fuel data of a problem (R3 to R5, R8, R11, R15).

    Args:
        cfg: the resolved configuration (its [fuel] rows give the table).
        m, m0: the model of the problem and the default model (``build_models``).

    Returns:
        (record, errors, warnings).  record holds the derived [fuel] keys of R11 that M4.2a writes:
        ``fresh`` (fresh types of the problem, data-file order); ``descriptors`` ({fresh type:
        {descriptor: value or None}}); ``loadings`` ({type of the data file: {loading key: value or
        None}}); ``source`` ({"descriptors": {type: {key: source}}, "loadings": the same}), each source
        "data", "table" or "missing".  errors: E12 (b) and (e).  warnings: none in M4.2a (W6 is M4.2b).

    Raises:
        Nothing for a model toybwr built.

    The data file's loadings come from ``m0.fuel_loadings()`` (provisional, toybwr 2.2.0), called with
    no argument so that it gives every type of the data file.  A toybwr without the method (2.0.0,
    2.1.0) gives none, and so does a model whose data file has no loadings (2.2.0 raises on a 2.1.0
    file): the table then gives them (R15; finding F-0067).
    """
    order = list(m0.data["fuel_types"])
    ft = m0.data["fuel_types"]
    rows = _rows(cfg, order)
    fresh = fresh_types_in_file_order(m)
    errors = []
    data_loads = {}
    if hasattr(m0, "fuel_loadings"):
        try:
            data_loads = m0.fuel_loadings() or {}
        except ValueError:          # toybwr 2.2.0 code on a data file without loadings (F-0067)
            data_loads = {}
    desc, loads = {}, {}
    src = {"descriptors": {}, "loadings": {}}
    for t in fresh:
        desc[t], src["descriptors"][t] = {}, {}
        for k in DATA_DESCRIPTORS:
            desc[t][k], src["descriptors"][t][k] = _value(t, k, ft[t], rows.get(t, {}), errors, "descriptor")
    for t in order:
        loads[t], src["loadings"][t] = {}, {}
        for k in LOADING_KEYS:
            loads[t][k], src["loadings"][t][k] = _value(t, k, data_loads.get(t, {}), rows.get(t, {}), errors,
                                                        "loading", loading=True)
    return dict(fresh=fresh, descriptors=desc, loadings=loads, source=src), errors, []


def old_gene_values(cfg, m):
    """The old CP gene's values ({type: (enrichment_wt_pct, n_gd_rods)}) for every type of ``m.types``.

    Args:
        cfg: the resolved configuration (its [fuel] rows give the table).
        m: the model of the problem (no selection: the old gene is kept to problems without one).

    Returns:
        {type: (value, value)}, with None in place of the pair when either value is missing (E12 (a)).
        Values follow R3 (data file, then table); the errors of R3 are reported by ``resolve_fuel``.

    Raises:
        Nothing.
    """
    # shortcut: in M4.2a the CP genome still sets its fresh genes over m.types with the old gene (revision 2's
    # CLayout); M4.2b replaces this by gene_table over the fresh types of the problem (R7, R10, R13)
    ft = m.data["fuel_types"]
    rows = _rows(cfg, list(ft))
    out = {}
    for t in m.types:
        v = [_value(t, k, ft.get(t, {}), rows.get(t, {}), [], "descriptor")[0] for k in OLD_GENE]
        out[t] = None if None in v else (float(v[0]), float(v[1]))
    return out
