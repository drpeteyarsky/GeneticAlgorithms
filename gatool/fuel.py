"""Fuel data of gatool: the fresh-type selection, the fresh types of a problem, descriptors and loadings.

Every fuel-data rule of the technical spec, Section 3.2, lives here: R1 to R8, R11, R14 and R15, and the
gene record that R9, R10, R12 and R13 use in the genomes (``gatool/genomes.py``, ``ssga/cpga.py``).  Terms:

* **selection**: the list of fresh types the user allows for one problem (``fuel.fresh_types``),
  passed unchanged to ``ToyBWR(path, fresh_types=...)``; ``"all"`` or a list of names.  An explicit
  list is always a selection, even ``["A", "B"]``.
* **fresh types of the problem**: the types the problem may load fresh, in data-file order (R8).
* **descriptor**: one of the three keys of ``DATA_DESCRIPTORS`` in a fuel-type record.  Descriptors
  are read and recorded, never dropped, and set no gene except the presets' old gene (R3).
* **assembly loading**: the U-235 and Gd2O3 mass of one assembly per metre of active height, kg/m
  (``LOADING_KEYS``).  Resolved and recorded for every type of the data file (R5); the values of the
  loading gene, the CP genome's default fresh gene (``cp.fresh_gene = "loading"``, decision #17).
* **old gene**: revision 2's CP fresh gene (``cp.fresh_gene = "enrichment_gd"``), pinned to the two
  descriptors of ``OLD_GENE`` (R7); the ``cpga`` and ``specpga`` presets use it.
* **the table**: the user's ``[fuel.<type>]`` rows (spec Table 13).  For descriptors it fills what the
  data file lacks and must agree where both give a value; a loading in it is used, filling or replacing
  the data file's value, with W7 where it replaces a different one (R4, decision #15).
* **pickable**: a fresh type the snap can load.  Of fresh types with the same two gene values, only the
  cheapest (then the first in data-file order) is pickable (R14, W6).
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


def _value(t, key, rec, row, errors, what, loading=False, warns=None):
    """One resolved value and its source by R3 and R4, with E12 (b), (e) and W7.

    Args:
        t, key: fuel type and key; rec: the data file's record of t (dict); row: the table's row for t.
        errors: list the E12 errors are appended to; what: "descriptor" or "loading" (for messages).
        loading: True for a loading (R4, R5): the value must also be non-negative, and the table's value
            is used where both give one (W7 appended to ``warns`` where they differ as floats).
        warns: list the W7 warnings are appended to (loadings only).

    Returns:
        (value or None, "data" | "table" | "missing").  A descriptor comes from the data file, else from
        the table (they must be equal as floats where both give one, else E12 (b)); a loading from the
        table, else from the data file (a table value equal to the data file's keeps source "data").

    Raises:
        Nothing.

    Every value must be a finite number (F-0116: a NaN or infinite descriptor is E12 (e) too).
    """
    vals = {}
    for src, v in (("data", rec.get(key)), ("table", row.get(key))):
        if v is None:
            continue                        # null or absent: a missing value, not an error (R3)
        if not _number(v) or not math.isfinite(v) or (loading and v < 0):
            kind = "a non-negative finite number" if loading else "a finite number"
            where = "the data file" if src == "data" else f"[fuel.{t}]"
            errors.append(("E12", f"(e) {what} {key} of fuel type {t!r} in {where} is {v!r}; it must be {kind} "
                                  "or null"))
            continue
        vals[src] = v
    if "data" in vals and "table" in vals and float(vals["data"]) != float(vals["table"]):
        if loading:                         # R4 [D15]: the table's loading is used, with W7
            warns.append(("W7", f"[fuel.{t}] {key} = {vals['table']!r} differs from the data file's "
                                f"{vals['data']!r} for fuel type {t!r}: the table's value is used"))
            return vals["table"], "table"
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


def pickable(record):
    """The pickable fresh types of a resolved fuel record, in data-file order (R14).

    Args:
        record: the derived [fuel] keys (``resolve_fuel``'s record, or ``cfg["fuel"]`` after validate).

    Returns:
        ``record["fresh"]`` without the keys of ``record["gene"]["unpickable"]`` (every fresh type when
        the record has no gene, that is without cp).

    Raises:
        Nothing.
    """
    hidden = record.get("gene", {}).get("unpickable", {})
    return [t for t in record["fresh"] if t not in hidden]


def resolve_fuel(cfg, m, m0, frozen=None):
    """Resolve the fuel data and, with cp, the CP fresh gene of a problem (R3 to R8, R11, R13, R14, R15).

    Args:
        cfg: the resolved configuration (its [fuel] rows give the table; ``run.variant`` says whether cp is
            on; ``cp.fresh_gene`` names the gene).
        m, m0: the model of the problem and the default model (``build_models``).
        frozen: with spe, a ``spe.frozen_design`` the user named (None otherwise); W6 says so when it is
            unpickable (R14, F-0065).

    Returns:
        (record, errors, warnings).  record holds the derived [fuel] keys of R11: ``fresh`` (fresh types of
        the problem, data-file order); ``descriptors`` ({fresh type: {descriptor: value or None}});
        ``loadings`` ({type of the data file: {loading key: value or None}}); ``source``
        ({"descriptors": {type: {key: source}}, "loadings": the same}), each source "data", "table" or
        "missing"; and, with cp and no E12 (a), ``gene`` = {"kind", "names", "design" {fresh type: [two
        values]}, "bounds" [[lo, hi], [lo, hi]], "unpickable" {type: type picked instead}}.  errors: E12
        (a), (b), (e).  warnings: W6 and W7.

    Raises:
        Nothing for a model toybwr built.

    The data file gives a loading only where its record carries it (R5, F-0066): no toybwr method is
    called and no exception is caught, so a data file of toybwr 2.0.0 or 2.1.0 (also under toybwr 2.2.0)
    gives none, and the table gives them (R15).  toybwr 2.2.0's load check E-L19 makes the keys all or
    nothing, so on its files this equals ``m0.fuel_loadings()`` (test 18 checks it).
    """
    from .settings import parse_variant     # here: settings imports this module
    order = list(m0.data["fuel_types"])
    ft = m0.data["fuel_types"]
    rows = _rows(cfg, order)
    fresh = fresh_types_in_file_order(m)
    errors, warns = [], []
    desc, loads = {}, {}
    src = {"descriptors": {}, "loadings": {}}
    for t in fresh:
        desc[t], src["descriptors"][t] = {}, {}
        for k in DATA_DESCRIPTORS:
            desc[t][k], src["descriptors"][t][k] = _value(t, k, ft[t], rows.get(t, {}), errors, "descriptor")
    for t in order:
        loads[t], src["loadings"][t] = {}, {}
        for k in LOADING_KEYS:
            loads[t][k], src["loadings"][t][k] = _value(t, k, ft[t], rows.get(t, {}), errors, "loading",
                                                        loading=True, warns=warns)
    record = dict(fresh=fresh, descriptors=desc, loadings=loads, source=src)
    if "cp" not in parse_variant(cfg["run"]["variant"]):
        return record, errors, warns
    kind = cfg["cp"]["fresh_gene"]
    if kind == "loading":                   # R6, R7, R13: loadings of every type; library-wide bounds
        names = LOADING_KEYS
        lacking = [t for t in order if any(loads[t][k] is None for k in names)]
        if lacking:
            errors.append(("E12", f"(a) the loading gene (cp.fresh_gene = loading) needs both loadings {names} "
                                  f"for every fuel type of the data file; missing for {lacking}.  toybwr 2.2.0 "
                                  "data files carry them; [fuel.<type>] can give them"))
            return record, errors, warns
        design = {t: [float(loads[t][k]) for k in names] for t in fresh}
        bounds = [[float(min(loads[t][k] for t in order)), float(max(loads[t][k] for t in order))] for k in names]
    else:                                   # R7, R13: the old gene, pinned to OLD_GENE (F-0054)
        names = OLD_GENE
        lacking = [t for t in fresh if any(desc[t][k] is None for k in names)]
        if lacking:
            errors.append(("E12", f"(a) the old gene (cp.fresh_gene = enrichment_gd) needs {names[0]} and "
                                  f"{names[1]} for every fresh type of the problem; missing for {lacking}: add "
                                  "them to [fuel.<type>]"))
            return record, errors, warns
        design = {t: [float(desc[t][k]) for k in names] for t in fresh}
        bounds = [[min(design[t][j] for t in fresh), max(design[t][j] for t in fresh)] for j in (0, 1)]
    groups = {}
    for t in fresh:                         # R14: groups by the exact pair of gene values
        groups.setdefault(tuple(design[t]), []).append(t)
    unpickable = {}
    for ts in groups.values():
        if len(ts) < 2:
            continue
        pick = min(ts, key=lambda t: (float(ft[t]["cost_Musd"]), order.index(t)))   # R10's tie order
        others = [t for t in ts if t != pick]
        unpickable.update({t: pick for t in others})
        text = (f"fresh types {others} have the same {kind} gene values as {pick} "
                f"({dict(zip(names, design[pick]))}): the snap always loads {pick}, so {others} can never be picked")
        if frozen in others:
            text += f"; spe.frozen_design = {frozen!r} is one of them, so the closed fresh genes load {pick} instead"
        warns.append(("W6", text))
    record["gene"] = dict(kind=kind, names=list(names), design=design, bounds=bounds, unpickable=unpickable)
    return record, errors, warns
