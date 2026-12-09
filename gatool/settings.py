"""Configuration of gatool: defaults, presets, variant tokens, resolution and validation.

A configuration is a nested dict of sections ([run], [ga], [heuristics], [fom], [fuel], [ref], [cp],
[ss], [spe]).  The user gives only what changes (a TOML file, keyword arguments or --set overrides);
``resolve`` fills in the defaults, the preset and the variant tokens; ``validate`` lists every error
(E1 to E17) and warning (W1 to W7) of the spec, Section 7, at once, builds the models
of the problem (``fuel.build_models``) and writes the resolved fuel data into the configuration
(``fuel.resolve_fuel``; technical Section 3.2).  ``seed_state`` classifies one
seed's files in an output folder (technical spec Section 7.1); E9 and the runner use it.
"""
import copy
import datetime
import glob
import hashlib
import json
import os
import tomllib

from . import fuel as FUEL
from .fuel import DERIVED

TOKENS = ("cp", "af", "ss", "spe")                       # canonical order of the variant tokens
GROUPS = ("move", "fresh", "dmax")                       # CP gene groups for the SPE schedule
FIGURES = ("k", "pbpr", "sdm", "eoc", "cost", "cost_per_efpd")
LIMITED = ("pbpr", "sdm")                                # figures with a limit (may use the asym form)
ROLES = ("fitness", "appeal", "both", "off")
SIGN = dict(k=-1, pbpr=-1, sdm=-1, eoc=+1, cost=-1, cost_per_efpd=-1)   # penalty -1, reward +1 (fixed)

# spec Table 11, with each preset's changes from the variant's defaults: the CP presets keep revision 2's old
# gene (delta Section 3.4 item 10, decision #17), so they stay exact against the stored runs
PRESETS = {
    "reference": dict(variant="ref"),
    "cpga": dict(variant="cp", changes={"cp": {"fresh_gene": "enrichment_gd"}}),
    "afga": dict(variant="af"),
    "ssga": dict(variant="ss"),
    "specpga": dict(variant="cp+spe", changes={"cp": {"fresh_gene": "enrichment_gd"}}),
}
# combinations with stored 240-core results on toy model 2.0.0 (spec Table 2) and their stored seeds
# shortcut: presets are checked against stored runs on the 240 core only, because stored results exist only
# there (spec 9.1, 9.2); the 560 and 764 cores get the internal checks; add entries if stored runs appear
VERIFIED_240 = {"ref": 10, "cp": 10, "af": 5, "ss": 10, "cp+spe": 10}
# model identifier -> the combinations whose stored 240-core results count under it (technical Section 8, item 4;
# F-0020, decision #16).  The stored runs are toybwr 2.0.0's, so its identifier has all five.  The M4.4 freeze
# (.devteam/gatool/build/notes/M4.4-freeze.md; toybwr 2.2.0 at commit 576c314) adds the frozen 240 identifier:
# ref, cp, af and ss gave run files bit-identical to toybwr 2.0.0's (freeze step 3 (a)).
# cp+spe joins on specpga's S§9.1 pass on the frozen toybwr, not on identity (decision #16).
# The entry holds for that toybwr commit only: the identifier does not tell toybwr commits apart.  toybwr
# 2.1.0's identifier and any identifier with a selection part are never added.
VERIFIED_240_IDS = {
    "bwr-toy-2.0.0+data.4b40e548443b": frozenset(VERIFIED_240),
    "bwr-toy-2.2.0+data.ad4809074f80": frozenset({"ref", "cp", "af", "ss", "cp+spe"}),
}


def verified_240(name, model_id, fresh_gene="enrichment_gd"):
    """Whether combination ``name`` on model identifier ``model_id`` has stored 240-core results.

    Args:
        name: canonical combination name (``variant_name``), e.g. ``"cp+spe"``.
        model_id: the model's identifier (``ToyBWR.version``).
        fresh_gene: the run's ``cp.fresh_gene`` (used only when ``name`` has cp): the stored cp and cp+spe
            runs used revision 2's gene, so a cp run with the loading gene has none [D17].

    Returns:
        True when ``name`` has stored results (``VERIFIED_240``), ``VERIFIED_240_IDS`` lists ``name`` under
        ``model_id`` (the entry is per combination, decision #16), ``model_id`` has no selection part
        (``.types.``: a fresh-type selection is a different problem and never qualifies), and a cp run uses
        the old gene (technical Section 8, item 4).  The W3 condition of the ``verified`` flag is applied by
        the caller.

    Raises:
        Nothing; assumes the arguments are ``str``.
    """
    return (name in VERIFIED_240 and name in VERIFIED_240_IDS.get(model_id, ()) and ".types." not in model_id
            and ("cp" not in name.split("+") or fresh_gene == "enrichment_gd"))

# shortcut: every default equals the existing module's constant (spec Section 5), the verified baseline, except
# cp.fresh_gene (decision #17; the cpga and specpga presets set the module's gene back); change a default only
# together with a rerun of the presets against the stored results
DEFAULTS = {
    "run": dict(variant="ref", seeds=list(range(10)), workers=1, out=None, core=240, data=None),
    "ga": dict(pop_size=75, n_gen=75, p_cross=0.8, p_mut=0.2, n_elite=1, n_hof=5, n_cycles=8),
    "heuristics": dict(checkerboard=True, twice_burned_periphery=True, no_adjacent_once=True),
    "fom": dict(
        f0=800.0, f_floor=1e-3,
        k=dict(role="fitness", form="linear", w=100.0),
        pbpr=dict(role="fitness", form="linear", w=160.0, w_minus=160.0, w_plus=1.0, x_c=0.5, states="mean"),
        sdm=dict(role="fitness", form="linear", w=160.0, w_minus=160.0, w_plus=0.2, x_c=0.5),
        eoc=dict(role="fitness", form="linear", w=1.0),
        cost=dict(role="fitness", form="linear", w=0.2),
        cost_per_efpd=dict(role="off", form="linear", w=1.0)),
    # [fuel]: the fresh-type selection (None: the data file's own problem) and the tool's fuel table (spec
    # Table 13, the data file's key names, R2); the A and B rows give revision 2's values
    "fuel": {"fresh_types": None, "A": dict(enrichment_wt_pct=4.2, n_gd_rods=8),
             "B": dict(enrichment_wt_pct=3.6, n_gd_rods=5)},
    "ref": dict(relax=False),
    "cp": dict(mutation="never_silent", sig_dr=1.0, sig_dth=15.0, sig_fresh=0.25, sig_dmax=0.5, mut_draws=20,
               mut_parts=10, dmax=2.0, freeze_dmax=True, dr_init=3.0,
               fresh_gene="loading"),        # decision #17: the loading gene with the even first draw
    "ss": dict(top_k_elite=10, top_k_final=10, p_elite=0.2, k_mate=3, rest_k=1),
    "spe": dict(stages=[["move"], ["move", "fresh", "dmax"]], debuts=[25], frozen_design=None,
                frozen_move="shared", debut_mode="mutated", debut_parent="fitness_elite"),
}
ASYM_ONLY = ("w_minus", "w_plus", "x_c")                 # figure keys used only by the asym form
LINEAR_ONLY = ("w",)
SECTION_CONCEPT = {"ref": None, "cp": "cp", "ss": "ss", "spe": "spe"}   # None = reference genome only

# Table 5: what the af and ss tokens change in the figures-of-merit table
TOKEN_FOM = {
    "af": {"pbpr": dict(form="asym", w_minus=160.0, w_plus=1.0, x_c=0.5),
           "sdm": dict(form="asym", w_minus=160.0, w_plus=0.2, x_c=0.5)},
    "ss": {"cost": dict(role="off"), "cost_per_efpd": dict(role="appeal", w=1.0)},
}

# ranges, spec Tables 3 to 10: key -> (type, check, text)
_RANGES = {
    ("ga", "pop_size"): (int, lambda v: v >= 4, ">= 4"),
    ("ga", "n_gen"): (int, lambda v: v >= 1, ">= 1"),
    ("ga", "p_cross"): (float, lambda v: 0 <= v <= 1, "in [0, 1]"),
    ("ga", "p_mut"): (float, lambda v: 0 <= v <= 1, "in [0, 1]"),
    ("ga", "n_elite"): (int, lambda v: v >= 1, ">= 1 and < pop_size"),
    ("ga", "n_hof"): (int, lambda v: v >= 1, ">= 1"),
    ("ga", "n_cycles"): (int, lambda v: v >= 2, ">= 2"),
    ("run", "workers"): (int, lambda v: v >= 1, ">= 1"),
    ("run", "core"): (int, lambda v: v in (240, 560, 764), "240, 560 or 764"),
    ("fom", "f0"): (float, lambda v: True, "a number"),
    ("fom", "f_floor"): (float, lambda v: v > 0, "> 0"),
    ("ref", "relax"): (bool, lambda v: True, "true or false"),
    ("cp", "mutation"): (str, lambda v: v in ("never_silent", "gaussian"), "never_silent or gaussian"),
    ("cp", "sig_dr"): (float, lambda v: v > 0, "> 0"),
    ("cp", "sig_dth"): (float, lambda v: v > 0, "> 0"),
    ("cp", "sig_fresh"): (float, lambda v: v > 0, "> 0"),
    ("cp", "sig_dmax"): (float, lambda v: v > 0, "> 0"),
    ("cp", "mut_draws"): (int, lambda v: v >= 1, ">= 1"),
    ("cp", "mut_parts"): (int, lambda v: v >= 1, ">= 1"),
    ("cp", "dmax"): (float, lambda v: 0.5 <= v <= 4.0, "in [0.5, 4] pitches"),
    ("cp", "freeze_dmax"): (bool, lambda v: True, "true or false"),
    ("cp", "dr_init"): (float, lambda v: 0 < v <= 9.0, "in (0, 9] pitches"),
    ("cp", "fresh_gene"): (str, lambda v: v in ("loading", "enrichment_gd"), "loading or enrichment_gd"),
    ("ss", "top_k_elite"): (int, lambda v: v >= 1, ">= 1 and <= pop_size"),
    ("ss", "top_k_final"): (int, lambda v: v >= 1, ">= 1 and <= pop_size"),
    ("ss", "p_elite"): (float, lambda v: 0 <= v <= 1, "in [0, 1]"),
    ("ss", "k_mate"): (int, lambda v: v >= 1, ">= 1 and < pop_size"),
    ("ss", "rest_k"): (int, lambda v: v >= 1, ">= 1 and < pop_size"),
    ("spe", "frozen_move"): (str, lambda v: v in ("shared", "zero"), "shared or zero"),
    ("spe", "debut_mode"): (str, lambda v: v in ("mutated", "random"), "mutated or random"),
    ("spe", "debut_parent"): (str, lambda v: v in ("fitness_elite", "both"), "fitness_elite or both"),
}
_FIG_RANGES = {
    "role": (str, lambda v: v in ROLES, "fitness, appeal, both or off"),
    "form": (str, lambda v: v in ("linear", "asym"), "linear or asym"),
    "w": (float, lambda v: v >= 0, ">= 0"),
    "w_minus": (float, lambda v: v >= 0, ">= 0"),
    "w_plus": (float, lambda v: v >= 0, ">= 0"),
    "x_c": (float, lambda v: 0 < v < 1, "in (0, 1)"),
    "states": (str, lambda v: v in ("mean", "worst"), "mean or worst"),
}


class ConfigError(Exception):
    """Validation failed; ``errors`` and ``warnings`` are lists of (code, message)."""

    def __init__(self, errors, warnings=()):
        """Store the error and warning lists."""
        super().__init__("; ".join(f"{c}: {m}" for c, m in errors))
        self.errors, self.warnings = list(errors), list(warnings)


# ---------------------------------------------------------------------------------------------
# Variant names
# ---------------------------------------------------------------------------------------------
def parse_variant(name):
    """Token tuple of a variant name ('ref', 'cp+ss+spe', a preset name).  Raises ValueError."""
    name = str(name).strip()
    if name in PRESETS:
        name = PRESETS[name]["variant"]
    if name == "ref":
        return ()
    toks = name.split("+")
    if any(t not in TOKENS for t in toks) or len(set(toks)) != len(toks):
        raise ValueError(f"unknown variant {name!r}: use 'ref', tokens {TOKENS} joined with '+', or a preset "
                         f"{tuple(PRESETS)}")
    return tuple(t for t in TOKENS if t in toks)


def variant_name(tokens):
    """Canonical name of a token tuple ('ref' for none)."""
    return "+".join(t for t in TOKENS if t in tokens) or "ref"


def all_combinations():
    """The 16 combinations in the order of spec Table 2, as (name, valid, status) rows.

    A combination whose stored results are those of a preset on the old gene (``cpga``, ``specpga``) says so,
    and that it is new with the default loading gene (F-0139; technical Section 8, item 4: a ``cp`` run with
    the loading gene has no stored results)."""
    names = ["ref", "cp", "af", "ss", "cp+spe", "cp+af", "cp+ss", "af+ss", "cp+af+ss", "cp+af+spe", "cp+ss+spe",
             "cp+af+ss+spe", "spe", "af+spe", "ss+spe", "af+ss+spe"]
    old_gene = {p["variant"]: k for k, p in PRESETS.items() if "cp" in p.get("changes", {})}
    rows = []
    for n in names:
        valid = "spe" not in n or "cp" in n
        status = (f"verified on 240 as the {old_gene[n]} preset (old gene, {VERIFIED_240[n]} seeds); "
                  "new with the default loading gene" if n in old_gene else
                  f"verified on 240 ({VERIFIED_240[n]} seeds)" if n in VERIFIED_240 else
                  "new" if valid else "rejected (E1: SPE needs the CP genome)")
        rows.append((n, valid, status))
    return rows


# ---------------------------------------------------------------------------------------------
# User configuration: TOML, keyword arguments, --set overrides
# ---------------------------------------------------------------------------------------------
def load_toml(path):
    """Read a TOML configuration file into a nested dict.

    Raises ValueError with a message that names the file and the reason: the line and column of a
    TOML syntax error (tomllib puts them in its message), or the operating system's reason when the
    file cannot be opened."""
    try:
        with open(path, "rb") as f:
            return tomllib.load(f)
    except tomllib.TOMLDecodeError as e:
        raise ValueError(f"configuration file {path} is not valid TOML: {e}") from None
    except OSError as e:
        raise ValueError(f"configuration file {path} cannot be read: {e.strerror or e}") from None


def parse_set(item):
    """Parse one --set override 'a.b.c=value' into (['a','b','c'], value); the value is read as TOML,
    else kept as a string."""
    if "=" not in item:
        raise ValueError(f"--set needs key=value, got {item!r}")
    key, val = item.split("=", 1)
    try:
        v = tomllib.loads(f"x = {val}")["x"]
    except tomllib.TOMLDecodeError:
        v = val
    return key.strip().split("."), v


def set_path(d, path, value):
    """Set d[path[0]][path[1]]... = value, creating dicts on the way."""
    for p in path[:-1]:
        d = d.setdefault(p, {})
    d[path[-1]] = value


def merge(a, b):
    """Deep-merge dict b into a copy of a (b wins)."""
    out = copy.deepcopy(a)
    for k, v in b.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = merge(out[k], v)
        else:
            out[k] = copy.deepcopy(v)
    return out


def flatten(d, prefix=()):
    """List of (path tuple, value) for every leaf of a nested dict."""
    out = []
    for k, v in d.items():
        if isinstance(v, dict):
            out += flatten(v, prefix + (k,))
        else:
            out.append((prefix + (k,), v))
    return out


def config(variant=None, preset=None, core=None, seeds=None, **sections):
    """Build a user configuration dict for ``gatool.run`` (Python interface).

    variant / preset / core / seeds go to [run]; every other keyword is a section dict, e.g.
    ss={"top_k_elite": 5}, run={"workers": 4, "out": "out/x"}.  Returns the user dict (unresolved)."""
    user = {k: copy.deepcopy(v) for k, v in sections.items()}
    run = user.setdefault("run", {})
    if preset is not None:
        user["preset"] = preset
    for k, v in (("variant", variant), ("core", core), ("seeds", seeds)):
        if v is not None:
            run[k] = v
    return user


# ---------------------------------------------------------------------------------------------
# Resolution
# ---------------------------------------------------------------------------------------------
def variant_defaults(tokens, preset=None):
    """Defaults for a variant: DEFAULTS with the token changes of spec Table 5, plus the preset's changes
    (``PRESETS[preset]["changes"]``) when the run is named by that preset and keeps its variant (the base
    of the configuration and of W3, technical Section 3.1).  Raises nothing for a known preset or None."""
    base = copy.deepcopy(DEFAULTS)
    for t in ("af", "ss"):
        if t in tokens:
            base["fom"] = merge(base["fom"], TOKEN_FOM[t])
    base["run"]["variant"] = variant_name(tokens)
    pre = PRESETS.get(preset or "")
    if pre and parse_variant(pre["variant"]) == tuple(tokens):
        base = merge(base, pre.get("changes", {}))
    return base


def resolve(user):
    """Resolve a user configuration into the full configuration.

    Returns (cfg, info): cfg is the full nested dict; info holds tokens, the user-set paths, the
    preset name, the named-af flag, the table-af flag and the parse errors (code, message)."""
    user = copy.deepcopy(user)
    errors = []
    preset = user.pop("preset", None)
    run_u = user.get("run", {}) if isinstance(user.get("run"), dict) else {}
    vname = run_u.get("variant")
    if preset is not None:
        if preset not in PRESETS:
            errors.append(("E7", f"unknown preset {preset!r}; presets are {tuple(PRESETS)}"))
            preset = None
        elif vname is None:
            vname = PRESETS[preset]["variant"]
    if vname is None:
        vname = "ref"
    try:
        tokens = parse_variant(vname)
    except ValueError as e:
        errors.append(("E7", f"run.variant: {e}"))
        tokens = ()
    if vname in PRESETS and preset is None:
        preset = vname
    base = variant_defaults(tokens, preset)
    cfg = merge(base, {k: v for k, v in user.items()})
    cfg["run"]["variant"] = variant_name(tokens)
    if cfg["spe"]["frozen_design"] is None:
        cfg["spe"]["frozen_design"] = "A"     # replaced by the first fresh type of the problem in validate (R8)
    paths = [p for p, _ in flatten(user)]
    table_af = any(cfg["fom"][f].get("form") == "asym" for f in FIGURES if isinstance(cfg["fom"].get(f), dict))
    info = dict(tokens=tokens, user_paths=paths, preset=preset, named_af="af" in tokens, table_af=table_af,
                parse_errors=errors, base=base)
    return cfg, info


def effective_tokens(cfg, info):
    """Tokens the run actually uses: the af token follows the figures-of-merit table (spec Section 3)."""
    t = set(info["tokens"]) - {"af"}
    if info["table_af"]:
        t.add("af")
    return tuple(x for x in TOKENS if x in t)


def config_hash(cfg):
    """SHA-256 (first 16 hex digits) of the resolved configuration without run.seeds, run.workers and
    run.out, so seeds may be added to one output folder, and without the derived [fuel] keys (they follow
    from the hashed configuration and the data file, which the model identifier names; technical 3.1)."""
    c = copy.deepcopy(cfg)
    for k in ("seeds", "workers", "out"):
        c["run"].pop(k, None)
    for k in DERIVED:
        c.get("fuel", {}).pop(k, None)
    return hashlib.sha256(json.dumps(c, sort_keys=True).encode()).hexdigest()[:16]


def data_path(cfg):
    """Data file of the run: run.data if given, else toybwr's released file for run.core."""
    if cfg["run"].get("data"):
        return os.path.abspath(cfg["run"]["data"])
    from toybwr.model import core_data_path
    return core_data_path(int(cfg["run"]["core"]))


def default_out(cfg):
    """Default output folder runs/<variant>-<core>-<date>."""
    core = cfg["run"]["core"] if not cfg["run"].get("data") else os.path.splitext(os.path.basename(cfg["run"]["data"]))[0]
    return os.path.join("runs", f"{cfg['run']['variant']}-{core}-{datetime.date.today().isoformat()}")


# ---------------------------------------------------------------------------------------------
# Validation
# ---------------------------------------------------------------------------------------------
def _typed(v, typ):
    """True if v has the type typ (int accepts no bool; float accepts int)."""
    if typ is bool:
        return isinstance(v, bool)
    if typ is int:
        return isinstance(v, int) and not isinstance(v, bool)
    if typ is float:
        return isinstance(v, (int, float)) and not isinstance(v, bool)
    return isinstance(v, typ)


def validate(cfg, info, model=None):
    """Check a resolved configuration and complete it with the resolved fuel data.

    Args:
        cfg: a configuration from ``resolve``; validate writes into it the derived [fuel] keys
            (``fuel.resolve_fuel``) and the final ``spe.frozen_design`` and run name.
        info: the info dict from ``resolve``.
        model: a ToyBWR of the default problem already built from the data file, or None to build the
            models here (``fuel.build_models``).  It is used only without a selection; with one, both
            models are built here.

    Returns:
        (errors, warnings, model): lists of (code, text) and the model of the problem (with the
        selection part in its identifier under a selection), or None if it could not be built, so the
        caller need not build it again.

    Raises:
        Nothing: every fault is an error code (E8 for a data file or selection toybwr refuses).
    """
    errors = list(info["parse_errors"])
    warns = []
    tokens = effective_tokens(cfg, info)
    cp, ss, spe = "cp" in tokens, "ss" in tokens, "spe" in tokens
    user = set(info["user_paths"])
    base = info["base"]          # the variant's defaults plus the naming preset's changes (W3, technical 3.1)

    # E6: unknown sections and parameters, parameters of switched-off concepts
    for path in sorted(user):
        sec = path[0]
        if sec not in DEFAULTS:
            errors.append(("E6", f"unknown section or parameter {'.'.join(path)}"))
            continue
        if sec == "fuel":
            # R1, R2: fuel.fresh_types, or fuel.<type>.<key> with a descriptor or loading key of the data file
            keys = FUEL.DATA_DESCRIPTORS + FUEL.LOADING_KEYS
            if path == ("fuel", "fresh_types"):
                pass
            elif len(path) == 3 and path[2] in FUEL.OLD_NAMES:
                errors.append(("E6", f"{'.'.join(path)}: revision 2's name; the fuel table uses the data file's "
                                     f"names, here fuel.{path[1]}.{FUEL.OLD_NAMES[path[2]]}"))
            elif len(path) != 3 or path[2] not in keys:
                errors.append(("E6", f"unknown parameter {'.'.join(path)} (fuel.fresh_types, or fuel.<type>.<key> "
                                     f"with a key of {keys})"))
            continue
        if sec == "fom" and len(path) >= 2 and path[1] in FIGURES:
            if len(path) != 3 or path[2] not in DEFAULTS["fom"][path[1]]:
                errors.append(("E6", f"unknown parameter {'.'.join(path)}"))
            continue
        if len(path) != 2 or path[1] not in DEFAULTS[sec]:
            errors.append(("E6", f"unknown parameter {'.'.join(path)}"))
            continue
        if sec == "ref" and cp:
            if path[1] == "relax":
                if cfg["ref"]["relax"]:
                    errors.append(("E2", "ref.relax = true with cp: under-relaxation exists only for the reference genome"))
                else:
                    errors.append(("E6", "ref.relax set with cp (the CP genome has no relaxation)"))
            continue
        concept = SECTION_CONCEPT.get(sec)
        if concept and concept not in tokens:
            errors.append(("E6", f"{'.'.join(path)} is a parameter of '{concept}', which this variant "
                                 f"({variant_name(tokens)}) does not use"))
        if sec == "cp" and path[1] == "freeze_dmax" and spe:
            errors.append(("E5", "cp.freeze_dmax set with spe: the stage schedule decides when D_max is free"))

    # E7: types and ranges
    def chk(sec, key, val, rng):
        typ, ok, text = rng
        if not _typed(val, typ) or not ok(val):
            errors.append(("E7", f"{sec}.{key} = {val!r} is out of range ({text})"))
            return False
        return True

    for (sec, key), rng in _RANGES.items():
        if sec in cfg and key in cfg[sec]:
            chk(sec, key, cfg[sec][key], rng)
    seeds = cfg["run"]["seeds"]
    if not isinstance(seeds, list) or not seeds or not all(_typed(s, int) and s >= 0 for s in seeds):
        errors.append(("E7", f"run.seeds = {seeds!r} must be a non-empty list of integers >= 0"))
        seeds = [0]
    ga = cfg["ga"]
    pop = ga["pop_size"] if _typed(ga["pop_size"], int) else 0
    if _typed(ga["n_elite"], int) and pop and ga["n_elite"] >= pop:
        errors.append(("E7", f"ga.n_elite = {ga['n_elite']} must be < pop_size ({pop})"))
    for f in FIGURES:
        fig = cfg["fom"].get(f)
        if not isinstance(fig, dict):
            errors.append(("E6", f"fom.{f} must be a table"))
            continue
        for k, v in fig.items():
            if k in _FIG_RANGES:
                chk(f"fom.{f}", k, v, _FIG_RANGES[k])
    if ss and pop:
        sc = cfg["ss"]
        for k in ("top_k_elite", "top_k_final"):
            if _typed(sc[k], int) and sc[k] > pop:
                errors.append(("E7", f"ss.{k} = {sc[k]} must be <= pop_size ({pop})"))
        for k in ("k_mate", "rest_k"):
            if _typed(sc[k], int) and sc[k] >= pop:
                errors.append(("E7", f"ss.{k} = {sc[k]} must be < pop_size ({pop})"))
        if _typed(ga["n_elite"], int) and ga["n_elite"] + 1 > pop - 1:
            errors.append(("E7", f"ga.n_elite + the appeal elite ({ga['n_elite'] + 1}) must be <= pop_size - 1"))

    # E1, E3, E4
    # shortcut: SPE exists only on the CP genome (E1); the spec reserves SPE on the reference genome for
    # future work (spec Section 11); lift E1 when that genome gets gene groups
    if "spe" in info["tokens"] and "cp" not in info["tokens"]:
        errors.append(("E1", f"spe without cp ({variant_name(info['tokens'])}): the SPE slice is defined only on "
                             "the CP genome's gene groups (future work, spec Section 11)"))
    if spe and cp and cfg["cp"]["mutation"] == "gaussian":
        errors.append(("E3", "cp.mutation = gaussian with spe: the SPE slice and debut use the never-silent mutation"))
    if spe:
        st, db = cfg["spe"]["stages"], cfg["spe"]["debuts"]
        msg = None
        n_gen = ga["n_gen"] if _typed(ga["n_gen"], int) else 0
        if not isinstance(st, list) or not st or not all(isinstance(s, list) and s for s in st):
            msg = "spe.stages must be a list of non-empty lists of gene groups"
        elif not isinstance(db, list) or not all(_typed(d, int) for d in db):
            msg = "spe.debuts must be a list of integers"
        elif len(st) != len(db) + 1:
            msg = f"need one debut per later stage ({len(st)} stages, {len(db)} debuts)"
        elif any(g not in GROUPS for s in st for g in s):
            msg = f"gene groups must be from {GROUPS}"
        elif not ({"move", "fresh"} & set(st[0])):
            msg = "the first stage must open 'move' or 'fresh'"
        elif set(st[-1]) != set(GROUPS):
            msg = "the last stage must open every gene group"
        elif any(not set(a) < set(b) for a, b in zip(st, st[1:])):
            msg = "each stage must add at least one group to the previous one"
        elif db != sorted(set(db)) or (db and (db[0] < 1 or db[-1] > n_gen)):
            msg = f"debuts must increase and lie in 1 .. n_gen ({n_gen})"
        if msg:
            errors.append(("E4", f"SPE schedule not usable: {msg}"))

    # fom: E6 (appeal without ss, asym-only keys with the linear form), E10, E11
    for f in FIGURES:
        fig = cfg["fom"].get(f)
        if not isinstance(fig, dict):
            continue
        if fig.get("role") in ("appeal", "both") and not ss:
            errors.append(("E6", f"fom.{f}.role = {fig['role']} without ss (an appeal needs sexual selection)"))
        if fig.get("form") == "asym" and f not in LIMITED:
            errors.append(("E11", f"fom.{f}.form = asym: the log form needs a limit; only {LIMITED} have one"))
        for k in ASYM_ONLY:
            if ("fom", f, k) in user and fig.get("form") != "asym":
                errors.append(("E6", f"fom.{f}.{k} is used only by the asym form, but fom.{f}.form = {fig.get('form')}"))
        if ("fom", f, "w") in user and fig.get("form") == "asym":
            errors.append(("E6", f"fom.{f}.w is used only by the linear form, but fom.{f}.form = asym"))
        if ("fom", f, "states") in user and f != "pbpr":
            errors.append(("E6", f"fom.{f}.states exists only for pbpr"))
    if ss and not any(cfg["fom"][f].get("role") in ("appeal", "both") for f in FIGURES
                      if isinstance(cfg["fom"].get(f), dict)):
        errors.append(("E10", "ss with no figure in the appeal"))

    # E13, E14, E16 and E17: the selection, before any model is built (technical Section 3.2)
    sel = cfg["fuel"].get("fresh_types")
    names = None
    if sel is not None:
        try:
            names = FUEL.file_types(data_path(cfg))
        except Exception:           # run.data or run.core unusable: E8 below reports it with toybwr's message
            names = None
        sel_errors = FUEL.check_selection(sel, names)
        errors += sel_errors
        if cp and cfg["cp"]["fresh_gene"] == "enrichment_gd":
            errors.append(("E17", "cp.fresh_gene = enrichment_gd with fuel.fresh_types set: the old gene "
                                  "(enrichment_wt_pct, n_gd_rods) is kept for the presets' default problem; remove "
                                  "fuel.fresh_types or use the loading gene (cp.fresh_gene = loading)"))
    else:
        sel_errors = []

    # E8, E12, E15 and the models: m (the problem) and m0 (the default model; m0 is m without a selection)
    m = m0 = None
    if model is not None and sel is None:
        m = m0 = model
    else:
        path = None
        try:
            path = data_path(cfg)
            m, m0 = FUEL.build_models(cfg, selection=not sel_errors)
        except Exception as e:      # any load failure other than E13, E14, E16 is E8, with toybwr's message
            if path is not None:    # no path: run.core is out of range, already E7
                errors.append(("E8", f"data file {path} cannot be loaded" + (" with fuel.fresh_types "
                                     f"{sel!r}" if sel is not None and not sel_errors else "")
                                     + f": {type(e).__name__}: {e}"))
            m = m0 = None
    if m0 is not None:
        from ssga import reference_ga as R
        h = cfg["heuristics"]
        if m0.reference_pattern is None:
            errors.append(("E8", "the data file has no reference pattern (the regions are taken from it)"))
        else:
            try:
                R.Layout(m0, bool(h["checkerboard"]), bool(h["twice_burned_periphery"]))
            except ValueError as e:
                errors.append(("E8", f"data file: {e}"))
        order = list(m0.data["fuel_types"])
        for p in sorted(user):
            if p[0] == "fuel" and len(p) == 3 and p[1] not in order:
                errors.append(("E6", f"{'.'.join(p)}: fuel type {p[1]!r} is not in the data file (it defines "
                                     f"{order})"))
        named = ("spe", "frozen_design") in user
        rec, fe, fw = FUEL.resolve_fuel(cfg, m, m0, frozen=cfg["spe"]["frozen_design"] if spe and named else None)
        errors += fe
        warns += fw
        cfg["fuel"].update(rec)
        fresh = rec["fresh"]
        pick = FUEL.pickable(rec)
        if not named and pick:
            cfg["spe"]["frozen_design"] = pick[0]     # the first pickable fresh type, data-file order (R8, F-0065)
        fd = cfg["spe"]["frozen_design"]
        if spe and fd not in order:
            errors.append(("E12", f"(d) spe.frozen_design = {fd!r} is not a fuel type of the data file {order}"))
        elif spe and fd not in fresh and not sel_errors:
            errors.append(("E15", f"spe.frozen_design = {fd!r} is not a fresh type of the problem {fresh}"))
        st = cfg["spe"]["stages"]
        if spe and "gene" in rec and len(pick) == 1 and isinstance(st, list) and st and st[0] == ["fresh"]:
            errors.append(("E4", f"SPE schedule not usable: the problem has one pickable fresh type ({pick[0]}), so "
                                 "a first stage that opens only 'fresh' has nothing to change (R9)"))
    if m is not None:
        # W1: no stored results for this combination, identifier and gene (technical Section 8, item 4)
        name = variant_name(tokens)
        gene = cfg["cp"]["fresh_gene"]
        if not verified_240(name, m.version, gene):
            warns.append(("W1", f"{name} has no stored results on this core ({m.version}"
                                + (f", cp.fresh_gene = {gene}" if cp else "") + ")"))
    model = m

    # warnings W2 to W5
    for f in FIGURES:
        fig = cfg["fom"].get(f)
        if isinstance(fig, dict) and fig.get("role") == "both":
            warns.append(("W2", f"fom.{f} is in both the fitness and the appeal: it is counted twice"))
    diff = [".".join(p) for p, v in flatten({k: v for k, v in cfg.items() if k != "run"})
            if _get(base, p, _MISSING) != v and p[:2] != ("spe", "frozen_design")
            and not (p[0] == "fuel" and p[1] in DERIVED)]
    if diff:
        warns.append(("W3", "differs from the verified/preset configuration in " + ", ".join(sorted(diff))
                      + ": results are not comparable with the verified baseline without a rerun of it"))
    if len(seeds) < 5:
        warns.append(("W4", f"{len(seeds)} seed(s): the seed-to-seed scatter of F_ref (about 0.3 on the 240 core) is "
                            "as large as most differences between GAs"))
    if info["named_af"] != info["table_af"]:
        warns.append(("W5", ("af named in run.variant but every figure is linear" if info["named_af"] else
                             "a figure uses the asym form but af is not named") +
                      f"; the run is named by the table: {variant_name(tokens)}"))
    cfg["run"]["variant"] = variant_name(tokens)

    # E9: output folder.  Last, so the hash is taken from the final configuration (spe.frozen_design and the
    # run name set above), the one the run files store (F-0013).  The folder is only read, never changed.
    out = cfg["run"].get("out")
    if out and os.path.isdir(out):
        # shortcut: E9 reads run_seed*.json only, because only seed results carry a configuration; other files
        # are rewritten (summary) or are not results; extend if another result file is ever added
        h, mv = config_hash(cfg), (model.version if model is not None else None)
        bad = {"foreign": [], "unreadable": []}
        # the folder is escaped so a '[', ']', '*' or '?' in its path is not read as a pattern (F-0046)
        for fn in sorted(glob.glob(os.path.join(glob.escape(out), "run_seed*.json"))):
            state = _json_state(fn, h, mv)
            if state in bad:
                bad[state].append(os.path.basename(fn))
        if bad["foreign"]:
            errors.append(("E9", f"output folder {out} holds results of another configuration or toy model "
                                 f"({', '.join(bad['foreign'])}; this run: hash {h}, model {mv}); "
                                 "use another --out folder"))
        if bad["unreadable"]:
            errors.append(("E9", f"output folder {out} holds run files that cannot be read "
                                 f"({', '.join(bad['unreadable'])}); move them away or use another --out folder"))
    return errors, warns, model


def _json_state(path, chash, model_version):
    """State of one run_seed*.json file: 'unreadable' if it cannot be read or is not a JSON object,
    'foreign' if it has another configuration hash or (when model_version is not None) another model
    identifier, else 'own'.  Raises nothing."""
    try:
        with open(path) as f:
            rec = json.load(f)
    except (OSError, ValueError):          # ValueError covers JSON and text-decoding errors
        return "unreadable"
    if not isinstance(rec, dict):
        return "unreadable"
    if rec.get("config_hash") != chash or (model_version is not None and rec.get("model_version") != model_version):
        return "foreign"
    return "own"


def seed_state(od, seed, chash, model_version):
    """State of seed ``seed`` in output folder od (technical spec Section 7.1, with F-0023's case).

    chash: this run's configuration hash; model_version: this run's toy model identifier.
    Returns one of
      'complete'   run_seed<k>.json belongs to this run and run_seed<k>.txt exists;
      'foreign'    run_seed<k>.json has another hash or model identifier (E9; never deleted);
      'unreadable' run_seed<k>.json exists but cannot be read as a JSON object (E9; never deleted);
      'partial'    run_seed<k>.json belongs to this run but run_seed<k>.txt is missing, or there is no
                   run_seed<k>.json but run_seed<k>.txt, a run_seed<k>.*.tmp or run_seed<k>.error.txt exists;
      'absent'     none of these files.
    Raises nothing."""
    base = os.path.join(od, f"run_seed{seed}")
    if os.path.exists(base + ".json"):
        state = _json_state(base + ".json", chash, model_version)
        if state != "own":
            return state
        return "complete" if os.path.isfile(base + ".txt") else "partial"
    if os.path.exists(base + ".txt") or os.path.exists(base + ".error.txt") or glob.glob(glob.escape(base) + ".*.tmp"):
        return "partial"
    return "absent"


_MISSING = object()


def _get(d, path, default):
    """d[path[0]][path[1]]... or default."""
    for p in path:
        if not isinstance(d, dict) or p not in d:
            return default
        d = d[p]
    return d
