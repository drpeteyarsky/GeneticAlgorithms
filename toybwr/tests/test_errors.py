"""Input checks of the model: every rule of SPEC-TECH-001 4.2, 4.3 and 4.4 with its message (AC-6).

Traces to B-2.5, B-4.2, B-4.4, B-9.1 to B-9.11, B-1.10, B-12.11; test plan M4 TP-14, TP-18, TP-25,
TP-26, TP-37, TP-38, TP-39; component note SPEC-COMP-M4.3-CHECKS sections 3 to 7.

How messages are checked
    - Where section 4 gives a full example message for exactly the case built here, the test checks
      it word for word (``exact``).
    - Where section 4 gives only the pattern ``<context>: <what> must be <rule>; got <value>``, the
      test checks that the message names the context (the data file's base name, or the function and
      argument), the key or argument, and the bad value (``parts``).
    - Where a v0 message is kept (4.1, note 3), the test checks that the v0 wording appears in the
      message unchanged (``kept``). The v0 wording was read from the running v0 code on the branch.
    - Every evaluation-time message of a ``ToyBWR`` method (E-E01 to E-E07) has the context form
      ``ToyBWR.<method>(<argument>) [<data file>]: ...`` (SPEC-TECH-001 v7.5 4.1 and 4.3, "Context
      form"; F-0281 item 2). The tests check the 4.3 examples word for word, and every other case's
      context in that exact form (``_context``).

When these tests run
    The checks arrive with ``toybwr/checks.py`` at M4.3. Until ``toybwr.ToyBWRInputError`` exists every
    test that needs it skips, naming M4.3. Tests of inputs that must be **accepted** (B-9.11, 4.7) run
    today too, because v0 accepts them.

Assumptions
    The shipped 240 file passes every rule (4.2). Data-file cases edit a copy of it in ``tmp_path``.
"""
import copy
import json
import os
import pickle

import numpy as np
import pytest

import toybwr
import toybwr.cli
import toybwr.model

DATA_DIR = os.path.dirname(toybwr.DATA_PATH)
NAME = "bwr_toy_data.json"
with open(toybwr.DATA_PATH, encoding="utf-8") as _f:
    BASE = json.load(_f)
M43 = "the input checks (toybwr/checks.py, ToyBWRInputError) arrive at M4.3 (SPEC-TECH-001 4, 9.3 item 3)"


def _error_class():
    """Return ``toybwr.ToyBWRInputError``, or skip the test (naming M4.3) while it does not exist."""
    if not hasattr(toybwr, "ToyBWRInputError"):
        pytest.skip(M43)
    return toybwr.ToyBWRInputError


@pytest.fixture(scope="module")
def m():
    """One 240-core model, shared by the evaluation-time tests (they do not change it)."""
    return toybwr.ToyBWR()


def _write(tmp_path, data, name=NAME):
    """Write ``data`` as JSON to ``tmp_path/name`` and return the path (NaN and inf written as JSON
    extensions, which Python's ``json`` reads back)."""
    p = os.path.join(str(tmp_path), name)
    with open(p, "w", encoding="utf-8") as f:
        json.dump(data, f)
    return p


def _edited(tmp_path, edit, name=NAME):
    """A copy of the shipped 240 file with ``edit(d)`` applied, written to ``tmp_path``; its path."""
    d = copy.deepcopy(BASE)
    edit(d)
    return _write(tmp_path, d, name)


def _set(path, value):
    """An edit that sets the dotted key ``path`` (for example ``"cycle.n_steps"``) to ``value``."""
    def edit(d):
        *head, last = path.split(".")
        for k in head:
            d = d[k]
        d[last] = value
    return edit


def _drop(path):
    """An edit that removes the dotted key ``path``."""
    def edit(d):
        *head, last = path.split(".")
        for k in head:
            d = d[k]
        del d[last]
    return edit


def _load_message(tmp_path, edit, name=NAME):
    """Build a model from an edited copy; assert it raises ``ToyBWRInputError``; return the message."""
    err = _error_class()
    p = _edited(tmp_path, edit, name)
    with pytest.raises(err) as e:
        toybwr.ToyBWR(p)
    assert isinstance(e.value, ValueError) and type(e.value).__module__ == "toybwr.checks"
    return str(e.value)


# =============================================================== 4.1 the exception (TP-18, B-2.5)

def test_exception_class():
    """4.1, B-2.5, TP-18: ``ToyBWRInputError`` is a subclass of ``ValueError`` defined in
    ``toybwr.checks``, exported by ``toybwr``; it pickles back to the same class with its message (9.6)."""
    err = _error_class()
    assert issubclass(err, ValueError) and err.__module__ == "toybwr.checks"
    e2 = pickle.loads(pickle.dumps(err("ctx: x must be > 0; got 0")))
    assert type(e2) is err and str(e2) == "ctx: x must be > 0; got 0"


# =============================================================== 4.2 load-time rules (TP-37)

def test_el01_missing_file_keeps_os_error(tmp_path):
    """E-L01, B-9.1: a missing data file keeps Python's ``OSError``, and its message names the path."""
    p = os.path.join(str(tmp_path), "no_such_file.json")
    with pytest.raises(OSError) as e:
        toybwr.ToyBWR(p)
    assert "no_such_file.json" in str(e.value)


def test_el02_invalid_json(tmp_path):
    """E-L02, B-9.2: invalid JSON gives the file, line, column and parser message (exact 4.2 form)."""
    err = _error_class()
    p = os.path.join(str(tmp_path), NAME)
    with open(p, "w", encoding="utf-8") as f:
        f.write('{"a": 1,\n  "b" 2}')
    with pytest.raises(err) as e:
        toybwr.ToyBWR(p)
    assert str(e.value) == "bwr_toy_data.json: not valid JSON at line 2 column 7 (Expecting ':' delimiter)"


#: Load-time cases: (id, edit, check kind, expected). ``exact``: the whole message; ``parts``: each
#: string must appear; ``kept``: the v0 wording must appear unchanged.
LOAD_CASES = [
    # E-L03 sections
    ("E-L03 missing section", _drop("cycle"), "exact", "bwr_toy_data.json: missing section 'cycle'"),
    ("E-L03 section not an object", _set("limits", [1, 2]), "parts", ["bwr_toy_data.json", "limits"]),
    ("E-L03 inventory not a list", _set("inventory", {"a": 1}), "parts", ["bwr_toy_data.json", "inventory"]),
    # E-L04 keys
    ("E-L04 missing cycle.k_target", _drop("cycle.k_target"), "exact",
     "bwr_toy_data.json: missing key 'cycle.k_target'"),
    ("E-L04 missing diffusion.hot.albedo", _drop("diffusion.hot.albedo"), "parts",
     ["bwr_toy_data.json", "missing key 'diffusion.hot.albedo'"]),
    ("E-L04 missing fuel_types.A.b", _drop("fuel_types.A.b"), "parts",
     ["bwr_toy_data.json", "missing key 'fuel_types.A.b'"]),
    ("E-L04 missing control.search_tol_dk", _drop("control.search_tol_dk"), "parts",
     ["bwr_toy_data.json", "missing key 'control.search_tol_dk'"]),
    ("E-L04 missing limits.SDM_min", _drop("limits.SDM_min"), "parts",
     ["bwr_toy_data.json", "missing key 'limits.SDM_min'"]),
    ("E-L04 missing geometry.node_width_cm", _drop("geometry.node_width_cm"), "parts",
     ["bwr_toy_data.json", "missing key 'geometry.node_width_cm'"]),
    # E-L05 number kinds
    ("E-L05 n_steps 0", _set("cycle.n_steps", 0), "exact",
     "bwr_toy_data.json: cycle.n_steps must be an integer >= 1; got 0"),
    ("E-L05 n_steps not whole", _set("cycle.n_steps", 2.5), "parts", ["bwr_toy_data.json", "cycle.n_steps", "2.5"]),
    ("E-L05 bool for a number", _set("cycle.assembly_power_MWt", True), "parts",
     ["bwr_toy_data.json", "cycle.assembly_power_MWt", "True"]),
    ("E-L05 string for a number", _set("cycle.target_EFPD", "620"), "parts",
     ["bwr_toy_data.json", "cycle.target_EFPD", "620"]),
    ("E-L05 NaN", _set("diffusion.hot.D_cm", float("nan")), "parts", ["bwr_toy_data.json", "diffusion.hot.D_cm", "nan"]),
    ("E-L05 infinity", _set("cycle.dE_step_GWd_t", float("inf")), "parts",
     ["bwr_toy_data.json", "cycle.dE_step_GWd_t", "inf"]),
    # E-L06 geometry
    ("E-L06 outline not symmetric", _set("geometry.quarter_row_lengths", [9, 9, 8, 8, 7, 7, 6, 4, 1]), "exact",
     "bwr_toy_data.json: geometry.quarter_row_lengths must give an outline symmetric about the diagonal "
     "(octant symmetry)"),
    ("E-L06 rows increasing (v0 wording)", _set("geometry.quarter_row_lengths", [9, 9, 8, 8, 7, 7, 6, 4, 5]), "kept",
     "quarter_row_lengths must be positive and non-increasing"),
    ("E-L06 row of zero (v0 wording)", _set("geometry.quarter_row_lengths", [9, 9, 8, 8, 7, 7, 6, 4, 0]), "kept",
     "quarter_row_lengths must be positive and non-increasing"),
    ("E-L06 node width 0", _set("geometry.node_width_cm", 0), "parts",
     ["bwr_toy_data.json", "geometry.node_width_cm", "got 0"]),
    ("E-L06 control cell 0", _set("geometry.control_cell", 0), "parts",
     ["bwr_toy_data.json", "geometry.control_cell", "got 0"]),
    # E-L07 diffusion
    ("E-L07 albedo above 1", _set("diffusion.hot.albedo", 1.2), "exact",
     "bwr_toy_data.json: diffusion.hot.albedo must be in [0, 1]; got 1.2"),
    ("E-L07 albedo below 0", _set("diffusion.cold.albedo", -0.1), "parts",
     ["bwr_toy_data.json", "diffusion.cold.albedo", "-0.1"]),
    ("E-L07 negative D", _set("diffusion.cold.D_cm", -1.1), "parts", ["bwr_toy_data.json", "diffusion.cold.D_cm", "-1.1"]),
    ("E-L07 zero sigma_a", _set("diffusion.hot.sigma_a_per_cm", 0), "parts",
     ["bwr_toy_data.json", "diffusion.hot.sigma_a_per_cm", "got 0"]),
    # E-L08 fuel types
    ("E-L08 negative b", _set("fuel_types.B.b", -0.01), "exact",
     "bwr_toy_data.json: fuel_types.B.b must be a finite number >= 0; got -0.01"),
    ("E-L08 negative k0 (v0 wording)", _set("fuel_types.A.k0", -1.0), "kept",
     "fuel types need k0 > 0, k_peak > 0 and E_bo >= 0"),
    ("E-L08 negative E_bo (v0 wording)", _set("fuel_types.A.E_bo", -1.0), "kept",
     "fuel types need k0 > 0, k_peak > 0 and E_bo >= 0"),
    ("E-L08 NaN k0 (v0 wording)", _set("fuel_types.A.k0", float("nan")), "kept",
     "fuel-type field 'k0' must be finite numbers"),
    ("E-L08 negative cost", _set("fuel_types.A.cost_Musd", -1.0), "parts",
     ["bwr_toy_data.json", "fuel_types.A.cost_Musd", "-1.0"]),
    ("E-L08 label not a string", _set("fuel_types.A.label", 5), "parts", ["bwr_toy_data.json", "fuel_types.A.label"]),
    ("E-L08 no fuel types", _set("fuel_types", {}), "parts", ["bwr_toy_data.json", "fuel_types"]),
    # E-L09 cycle
    ("E-L09 dE 0", _set("cycle.dE_step_GWd_t", 0), "exact", "bwr_toy_data.json: cycle.dE_step_GWd_t must be > 0; got 0"),
    ("E-L09 mass 0", _set("cycle.assembly_mass_tHM", 0), "parts",
     ["bwr_toy_data.json", "cycle.assembly_mass_tHM", "got 0"]),
    ("E-L09 k_target 0", _set("cycle.k_target", 0), "parts", ["bwr_toy_data.json", "cycle.k_target", "got 0"]),
    ("E-L09 target EFPD negative", _set("cycle.target_EFPD", -620.0), "parts",
     ["bwr_toy_data.json", "cycle.target_EFPD", "-620.0"]),
    ("E-L09 slope 0", _set("cycle.linear_slope_dk_per_GWd_t", 0), "parts",
     ["bwr_toy_data.json", "cycle.linear_slope_dk_per_GWd_t", "got 0"]),
    # E-L10 limits
    ("E-L10 SDM_min 0", _set("limits.SDM_min", 0), "exact", "bwr_toy_data.json: limits.SDM_min must be > 0; got 0"),
    ("E-L10 power limit 0", _set("limits.bundle_power_limit_MWt", 0), "parts",
     ["bwr_toy_data.json", "limits.bundle_power_limit_MWt", "got 0"]),
    ("E-L10 cold worth negative", _set("limits.rod_worth_dk_inf", -0.16), "parts",
     ["bwr_toy_data.json", "limits.rod_worth_dk_inf", "-0.16"]),
    ("E-L10 NaN limit (v0 wording)", _set("limits.SDM_min", float("nan")), "kept",
     "limit 'SDM_min' must be a finite number, got nan"),
    # E-L11 control
    ("E-L11 ceiling width 0 in ceiling mode", _set("control.ceiling_width", 0), "exact",
     "bwr_toy_data.json: control.ceiling_width must be > 0 in ceiling mode; got 0"),
    ("E-L11 mode (v0 wording)", _set("control.mode", "bad"), "kept", "control mode must be 'sequence' or 'ceiling'"),
    ("E-L11 rank_by (v0 wording)", _set("control.rank_by", "bad"), "kept",
     "control rank_by must be 'haling', 'kinf' or 'power'"),
    ("E-L11 NaN k_crit (v0 wording)", _set("control.k_crit", float("nan")), "kept",
     "control field 'k_crit' must be a finite number >= 0"),
    ("E-L11 negative hot worth (v0 wording)", _set("control.rod_worth_hot_dk_inf", -0.1), "kept",
     "control field 'rod_worth_hot_dk_inf' must be a finite number >= 0"),
    ("E-L11 max_iter 0 (v0 wording)", _set("control.max_iter", 0), "kept",
     "control needs an integer max_iter >= 1 and booleans enabled and pc"),
    ("E-L11 enabled not bool (v0 wording)", _set("control.enabled", "yes"), "kept",
     "control needs an integer max_iter >= 1 and booleans enabled and pc"),
    # E-L12 inventory
    ("E-L12 undefined type", lambda d: d["inventory"][17].__setitem__("type", "C"), "exact",
     # 2.1.0: the shipped file defines A, B and the 40 library types, and the message lists every one
     "bwr_toy_data.json: inventory[17].type 'C' is not a defined fuel type (defined: "
     + ", ".join(sorted(BASE["fuel_types"])) + ")"),
    ("E-L12 exposure above 70 (v0 wording)", lambda d: d["inventory"][3].__setitem__("exposure", 71.0), "kept",
     "candidate exposures must lie in 0-70 GWd/t"),
    ("E-L12 negative exposure (v0 wording)", lambda d: d["inventory"][3].__setitem__("exposure", -1.0), "kept",
     "candidate exposures must lie in 0-70 GWd/t"),
    ("E-L12 id not its index", lambda d: d["inventory"][5].__setitem__("id", 6), "parts", ["bwr_toy_data.json", "inventory[5].id"]),
    ("E-L12 empty batch name", lambda d: d["inventory"][5].__setitem__("batch", ""), "parts",
     ["bwr_toy_data.json", "inventory[5].batch"]),
    ("E-L12 empty inventory", _set("inventory", []), "parts", ["bwr_toy_data.json", "inventory"]),
    # E-L13 to E-L15 (v0 rules, v0 wording)
    ("E-L13 fewer candidates than positions",
     lambda d: (d.__setitem__("inventory", d["inventory"][:50]), d.pop("reference_pattern", None)), "kept",
     "inventory has 50 candidates, fewer than the 60 core positions"),
    ("E-L14 reference pattern repeats an id", lambda d: d["reference_pattern"].__setitem__(1, d["reference_pattern"][0]),
     "kept", "reference_pattern must list n_pos distinct candidate ids, one per position"),
    ("E-L15 k-inf non-positive in a cycle", _set("fuel_types.A.b", 0.2), "kept",
     "k-inf curves go non-positive within the exposure range of a cycle"),
]


@pytest.mark.parametrize("case, edit, kind, expected", LOAD_CASES, ids=[c[0] for c in LOAD_CASES])
def test_load_time_rule(tmp_path, case, edit, kind, expected):
    """E-L03 to E-L15 (4.2), B-9.3 to B-9.5, B-9.8, TP-37: each bad data file stops ``ToyBWR(path)`` with
    one ``ToyBWRInputError`` whose message names the file, the key, the fault and the value."""
    msg = _load_message(tmp_path, edit)
    if kind == "exact":
        assert msg == expected
    elif kind == "kept":
        assert expected in msg, msg
    else:
        for part in expected:
            assert part in msg, (part, msg)


def test_load_context_names_the_file_base_name(tmp_path):
    """4.1: a data-file context is the file's base name (whatever its folder), so a copy named
    ``my_core.json`` is named in the message."""
    msg = _load_message(tmp_path, _set("limits.SDM_min", 0), name="my_core.json")
    assert msg == "my_core.json: limits.SDM_min must be > 0; got 0"
    assert str(tmp_path) not in msg


def test_ceiling_width_0_allowed_in_sequence_mode(tmp_path):
    """E-L11: ``ceiling_width`` must be > 0 only in ceiling mode; in sequence mode 0 loads."""
    p = _edited(tmp_path, lambda d: (d["control"].__setitem__("mode", "sequence"),
                                     d["control"].__setitem__("ceiling_width", 0)))
    toybwr.ToyBWR(p)


def test_optional_keys_may_be_absent(tmp_path):
    """E-L04 (note 3): ``about``, ``fuel_types.<T>.label``, ``reference_pattern`` and ``control.rank_by``
    are optional; a file without them loads, and a missing ``rank_by`` means "haling"."""
    def edit(d):
        d.pop("about", None)
        d.pop("reference_pattern", None)
        d["control"].pop("rank_by", None)
        for rec in d["fuel_types"].values():
            rec.pop("label", None)
    m2 = toybwr.ToyBWR(_edited(tmp_path, edit))
    assert m2.reference_pattern is None
    assert m2.ctl.get("rank_by", "haling") == "haling"


def test_reference_keys_without_pattern(tmp_path):
    """3.3, note 4: ``reference_keys()`` with no reference pattern keeps its v0 wording and is a
    ``ToyBWRInputError`` (so still a ``ValueError``)."""
    err = _error_class()
    m2 = toybwr.ToyBWR(_edited(tmp_path, _drop("reference_pattern")))
    with pytest.raises(err) as e:
        m2.reference_keys()
    assert "the data file has no reference_pattern" in str(e.value)


# =============================================================== 4.3 evaluation-time rules

def _raises(call, *args, **kw):
    """Call ``call`` and assert it raises ``ToyBWRInputError``; return the message."""
    err = _error_class()
    with pytest.raises(err) as e:
        call(*args, **kw)
    return str(e.value)


def _context_and_tail(msg, context, tail):
    """Assert ``msg`` starts with ``context`` and ends with ``tail`` (module-level functions, E-E08 to
    E-E10, whose context has no data file)."""
    assert msg.startswith(context), msg
    assert msg.endswith(tail), msg


#: The data file of the shared 240-core model, as it appears in the context (4.1).
CTX_FILE = "[bwr_toy_data.json]"


def _context(msg, method, *arguments):
    """Assert ``msg`` starts with the v7.5 4.3 context form ``ToyBWR.<method>(<argument>) [<data
    file>]: `` for one of ``arguments`` (SPEC-TECH-001 v7.5 4.3, "Context form"; F-0281 item 2)."""
    heads = [f"ToyBWR.{method}({a}) {CTX_FILE}: " for a in arguments]
    assert any(msg.startswith(h) for h in heads), (heads, msg)


# --------------------------------------------------------------- E-E01, E-E02: decode

def test_ee01_decode_wrong_width(m):
    """E-E01, B-4.4, TP-26: 240-core keys of the 764 width stop with the exact 4.3 message."""
    msg = _raises(m.decode, np.random.default_rng(0).random((5, 247)))
    assert msg == "ToyBWR.decode(keys) [bwr_toy_data.json]: keys must have shape (P, 78); got (5, 247)"


@pytest.mark.parametrize("bad", ["nan", "inf", "3d", "text", "empty"])
def test_ee01_decode_bad_keys(m, bad):
    """E-E01, B-9.6, TP-26: non-finite, 3D, non-numeric and empty key arrays stop with a message in the
    ``decode`` context; the empty batch says ``at least one loading is needed``."""
    X = np.random.default_rng(0).random((2, 78))
    arg = {"nan": np.where(np.arange(78) == 3, np.nan, X), "inf": np.where(np.arange(78) == 3, np.inf, X),
           "3d": X[None], "text": np.array([["a"] * 78]), "empty": np.zeros((0, 78))}[bad]
    msg = _raises(m.decode, arg)
    assert msg.startswith("ToyBWR.decode(keys) [bwr_toy_data.json]"), msg
    if bad == "empty":
        assert "at least one loading is needed" in msg


def test_ee01_decode_1d_wrong_length_states_length(m):
    """E-E01, B-1.10, TP-14: a 1D key array of the wrong length stops with a message that gives the
    expected length (78) and the length received."""
    msg = _raises(m.decode, np.full(77, 0.5))
    assert "78" in msg and "77" in msg, msg


def test_ee02_keys_outside_unit_interval_are_allowed(m):
    """E-E02, B-9.11, TP-39: keys slightly outside [0, 1] (-0.01, 1.01) are accepted in Python and
    decode to valid loadings (also on v0)."""
    X = np.random.default_rng(1).random((3, 78))
    X[0, 0], X[1, 5] = -0.01, 1.01
    pat = m.decode(X)
    assert pat.shape == (3, 60)
    assert all(len(set(row)) == 60 for row in pat.tolist())


# --------------------------------------------------------------- E-E03: encode

def test_ee03_encode_duplicate(m):
    """E-E03: a pattern with candidate 12 twice gives the 4.3 example message word for word (v7.5)."""
    pat = m.reference_pattern.copy()
    i, j = 0, 1
    pat[i], pat[j] = 12, 12
    assert _raises(m.encode, pat) == "ToyBWR.encode(pattern) [bwr_toy_data.json]: candidate 12 appears twice"


@pytest.mark.parametrize("bad", ["short", "out_of_range", "negative", "float"])
def test_ee03_encode_bad_pattern(m, bad):
    """E-E03: wrong shape, an id out of range or negative, and a non-integer pattern stop in the
    ``encode`` context."""
    pat = m.reference_pattern.copy()
    arg = {"short": pat[:-1], "out_of_range": np.where(np.arange(60) == 4, 78, pat),
           "negative": np.where(np.arange(60) == 4, -1, pat), "float": pat.astype(float) + 0.5}[bad]
    _context(_raises(m.encode, arg), "encode", "pattern")


# --------------------------------------------------------------- E-E04: evaluate_patterns

def test_ee04_duplicate_candidate_in_a_loading(m):
    """E-E04, B-9.7, TP-26: loading 3 that loads one candidate at positions 7 and 22 gives the 4.3
    example form, naming the loading, the candidate and both positions."""
    pat = np.tile(m.reference_pattern, (4, 1))
    c = int(next(i for i in range(78) if i not in set(m.reference_pattern.tolist())))
    pat[3, 7] = pat[3, 22] = c
    msg = _raises(m.evaluate_patterns, pat)
    assert msg == (f"ToyBWR.evaluate_patterns(pat) [bwr_toy_data.json]: loading 3 loads candidate {c} at "
                   "positions 7 and 22"), msg


@pytest.mark.parametrize("bad", ["float", "short", "out_of_range", "negative", "empty", "3d"])
def test_ee04_bad_patterns(m, bad):
    """E-E04, B-9.6, TP-26: a float array, the wrong width, an id out of range or negative, the empty
    batch and a 3D array stop in the ``evaluate_patterns`` context."""
    pat = np.tile(m.reference_pattern, (2, 1))
    arg = {"float": pat.astype(float), "short": pat[:, :-1], "out_of_range": np.where(pat == pat[0, 0], 78, pat),
           "negative": np.where(pat == pat[0, 0], -1, pat), "empty": pat[:0], "3d": pat[None]}[bad]
    msg = _raises(m.evaluate_patterns, arg)
    _context(msg, "evaluate_patterns", "pat")
    if bad == "empty":
        assert "at least one loading is needed" in msg


# --------------------------------------------------------------- E-E05 to E-E07: evaluate_loading

def _loading(m, P=1):
    """Fuel types and BOC exposures (P, 60) of the reference loading, repeated P times."""
    ref = m.reference_pattern
    return np.tile(m.cand_type[ref], (P, 1)), np.tile(m.cand_E0[ref], (P, 1))


def test_ee05_negative_fuel_type(m):
    """E-E05, B-9.8: a fuel type of -1 at loading 0, position 5 gives the 4.3 example message word for word (v7.5)."""
    t, E0 = _loading(m, 2)
    t[0, 5] = -1
    assert _raises(m.evaluate_loading, t, E0) == ("ToyBWR.evaluate_loading(t) [bwr_toy_data.json]: fuel-type "
                                                  "index must be 0..1 (A, B); got -1 at loading 0, position 5")


@pytest.mark.parametrize("value, shown", [(0.5, "0.5"), (np.nan, "nan")])
def test_ee05_float_type_not_whole_names_value_and_place(m, value, shown):
    """E-E05, 4.1 (F-0289 item 4): a float type index that is not whole (or NaN) at loading 1,
    position 7 gives the 4.1 context and names the value and its place."""
    t, E0 = _loading(m, 2)
    t = t.astype(float)
    t[1, 7] = value
    assert _raises(m.evaluate_loading, t, E0) == (
        "ToyBWR.evaluate_loading(t) [bwr_toy_data.json]: fuel-type indexes must be whole numbers; "
        f"got {shown} at loading 1, position 7")


@pytest.mark.parametrize("bad", ["too_large", "not_whole", "shape", "empty"])
def test_ee05_bad_fuel_types(m, bad):
    """E-E05: a type index of 2, a float that is not whole, a shape that is not (P, 60), and the empty
    batch stop in the ``evaluate_loading`` context."""
    t, E0 = _loading(m, 2)
    if bad == "too_large":
        t[1, 0] = 2
    elif bad == "not_whole":
        t = t.astype(float)
        t[1, 0] = 0.5
    elif bad == "shape":
        t, E0 = t[:, :-1], E0[:, :-1]
    else:
        t, E0 = t[:0], E0[:0]
    msg = _raises(m.evaluate_loading, t, E0)
    _context(msg, "evaluate_loading", *(("t", "E0") if bad == "shape" else ("t",)))
    if bad == "empty":
        assert "at least one loading is needed" in msg


def test_ee05_whole_float_types_are_accepted(m):
    """E-E05 (note 4): a float type array with whole values is accepted and gives the integer result
    bit for bit."""
    _error_class()
    t, E0 = _loading(m)
    r1 = m.evaluate_loading(t, E0)
    r2 = m.evaluate_loading(t.astype(float), E0)
    assert np.array_equal(r1["keff"], r2["keff"]) and np.array_equal(r1["L_efpd"], r2["L_efpd"])


def test_ee06_mwd_hint(m):
    """E-E06, B-9.8, TP-37: an exposure of 15000 (MWd/t by mistake) at loading 2, position 0, type A,
    names the value, the place and the type, and adds the MWd/t hint (value above 1000)."""
    t, E0 = _loading(m, 3)
    t[2, 0] = 0                                      # type A
    E0[2, 0] = 15000.0
    msg = _raises(m.evaluate_loading, t, E0)
    assert msg == ("ToyBWR.evaluate_loading(E0) [bwr_toy_data.json]: exposure 15000 GWd/t at loading 2, "
                   "position 0 gives non-positive k-inf for type A; exposures are in GWd/t (was MWd/t passed?)"), msg


def test_ee06_no_hint_below_1000(m):
    """E-E06: an exposure of 200 GWd/t gives non-positive k-inf for type A (positive only below about
    146 GWd/t, 4.7) and is refused, without the MWd/t hint."""
    t, E0 = _loading(m)
    t[0, 0], E0[0, 0] = 0, 200.0
    msg = _raises(m.evaluate_loading, t, E0)
    _context(msg, "evaluate_loading", "E0")
    assert "at loading 0, position 0" in msg and "MWd/t" not in msg, msg


@pytest.mark.parametrize("bad", ["negative", "nan", "inf", "shape"])
def test_ee06_bad_exposures(m, bad):
    """E-E06: a negative, NaN or infinite exposure, or exposures of another shape than ``t``, stop in
    the ``evaluate_loading(E0)`` context."""
    t, E0 = _loading(m, 2)
    if bad == "shape":
        E0 = E0[:1]
    else:
        E0[1, 3] = {"negative": -1.0, "nan": np.nan, "inf": np.inf}[bad]
    _context(_raises(m.evaluate_loading, t, E0), "evaluate_loading", "E0")


def test_ee07_fresh_shape(m):
    """E-E07: a 1D ``fresh`` with a (4, 60) ``t`` gives the 4.3 example message word for word (note 5: still an
    error, the batch-of-one rule is all or nothing per call)."""
    t, E0 = _loading(m, 4)
    fresh = np.zeros(60, bool)
    msg = _raises(m.evaluate_loading, t, E0, fresh=fresh)
    assert msg == "ToyBWR.evaluate_loading(fresh) [bwr_toy_data.json]: fresh must have shape (4, 60); got (60,)", msg


@pytest.mark.parametrize("bad", ["cost_shape", "cost_nan", "n_fresh_shape", "n_fresh_inf"])
def test_ee07_bad_cost_and_count(m, bad):
    """E-E07: ``cost`` and ``n_fresh`` must have shape (P,) and be finite."""
    t, E0 = _loading(m, 2)
    kw = {"cost_shape": dict(cost=np.zeros(3)), "cost_nan": dict(cost=np.array([1.0, np.nan])),
          "n_fresh_shape": dict(n_fresh=np.zeros((2, 1))), "n_fresh_inf": dict(n_fresh=np.array([1.0, np.inf]))}[bad]
    _context(_raises(m.evaluate_loading, t, E0, **kw), "evaluate_loading", bad.split("_shape")[0].split("_nan")[0].split("_inf")[0])


# --------------------------------------------------------------- E-E08: solve_core

def test_ee08_nan_layout_differs(m):
    """E-E08: in a 3D batch, map 2 with NaN at a fuel position of map 0 ends with the 4.3 example form."""
    maps = np.full((3,) + m.mask.shape, 1.1)
    maps[:, ~m.mask] = np.nan
    assert m.mask[3, 4]
    maps[2, 3, 4] = np.nan
    _context_and_tail(_raises(toybwr.solve_core, maps, m.hot), "solve_core(kinf_map)",
                      "map 2 has NaN at fuel position (3, 4) of map 0")


@pytest.mark.parametrize("bad", ["1d", "4d", "all_nan", "inf", "zero_kinf", "tol", "params"])
def test_ee08_bad_solve_core_input(m, bad):
    """E-E08: 1D or 4D input, a map with no fuel, an infinity, k-inf <= 0, tol <= 0, and bad params
    (E-E10) stop with ``ToyBWRInputError``."""
    kmap = np.where(m.mask, 1.1, np.nan)
    params, tol = dict(m.hot), 1e-10
    if bad == "1d":
        kmap = kmap[0]
    elif bad == "4d":
        kmap = kmap[None, None]
    elif bad == "all_nan":
        kmap = np.full(kmap.shape, np.nan)
    elif bad == "inf":
        kmap[0, 0] = np.inf
    elif bad == "zero_kinf":
        kmap[0, 0] = 0.0
    elif bad == "tol":
        tol = 0.0
    else:
        params["albedo"] = 1.5
    _raises(toybwr.solve_core, kmap, params, tol)


# --------------------------------------------------------------- E-E09: power_iteration

def test_ee09_dimension_mismatch(m):
    """E-E09: a k-inf of 140 nodes against a 60-node ``Ainv`` ends with the 4.3 example form."""
    _context_and_tail(_raises(toybwr.power_iteration, m.Ainv_hot, np.full((1, 140), 1.1)),
                      "power_iteration(kinf)", "last dimension must be 60 to match Ainv; got 140")


@pytest.mark.parametrize("bad", ["ainv_not_square", "kinf_negative", "kinf_nan", "phi0_shape", "phi0_zero_row",
                                 "tol_zero", "max_iter_zero", "max_iter_float", "beta_one", "beta_negative"])
def test_ee09_bad_power_iteration_input(m, bad):
    """E-E09: each listed condition of 4.3 stops with ``ToyBWRInputError``."""
    Ainv, kin = m.Ainv_hot, np.full((2, 60), 1.1)
    kw = {}
    if bad == "ainv_not_square":
        Ainv = Ainv[:, :-1]
    elif bad == "kinf_negative":
        kin[0, 0] = -1.0
    elif bad == "kinf_nan":
        kin[0, 0] = np.nan
    elif bad == "phi0_shape":
        kw["phi0"] = np.ones((1, 60))
    elif bad == "phi0_zero_row":
        kw["phi0"] = np.vstack([np.ones(60), np.zeros(60)])
    elif bad == "tol_zero":
        kw["tol"] = 0.0
    elif bad == "max_iter_zero":
        kw["max_iter"] = 0
    elif bad == "max_iter_float":
        kw["max_iter"] = 2.5
    elif bad == "beta_one":
        kw["beta"] = 1.0
    else:
        kw["beta"] = -0.1
    _raises(toybwr.power_iteration, Ainv, kin, **kw)


def test_ee09_accepts_1d_kinf(m):
    """E-E09: k-inf of shape (n,) is accepted (as on v0)."""
    k, phi = toybwr.power_iteration(m.Ainv_hot, np.full(60, 1.1))
    assert np.shape(phi)[-1] == 60


# --------------------------------------------------------------- E-E10: build_operator

def test_ee10_symmetry(m):
    """E-E10: ``symmetry`` 'half' gives the exact 4.3 example message."""
    msg = _raises(toybwr.build_operator, m.mask, dict(m.hot, symmetry="half"))
    assert msg == "build_operator(params): symmetry must be 'quarter' or 'none'; got 'half'"


@pytest.mark.parametrize("bad", ["mask_1d", "mask_empty", "D", "sigma_a", "h", "albedo"])
def test_ee10_bad_operator_input(m, bad):
    """E-E10: a 1D mask, a mask with no fuel, D <= 0, sigma_a <= 0, h <= 0 and an albedo above 1 stop
    in the ``build_operator`` context."""
    mask, params = m.mask, dict(m.hot)
    if bad == "mask_1d":
        mask = mask[0]
    elif bad == "mask_empty":
        mask = np.zeros_like(mask)
    else:
        params[bad] = {"D": 0.0, "sigma_a": -0.013, "h": 0.0, "albedo": 1.01}[bad]
    assert _raises(toybwr.build_operator, mask, params).startswith("build_operator"), bad


# =============================================================== B-9.10, TP-38: no physics before the check

def test_bad_calls_run_no_physics(m, monkeypatch):
    """B-9.10, TP-38: with every eigenvalue solver of the model replaced by one that raises a sentinel
    error, each bad call still raises ``ToyBWRInputError``, so the check ran before any physics."""
    err = _error_class()

    class Sentinel(Exception):
        """Raised if a solve runs."""

    def boom(*a, **k):
        """Stand-in solver: any call is a failure of the test."""
        raise Sentinel()

    for name in ("_power_iteration", "power_iteration"):
        if hasattr(toybwr.model, name):
            monkeypatch.setattr(toybwr.model, name, boom)
    if hasattr(toybwr.ToyBWR, "_solve"):
        monkeypatch.setattr(m, "_solve", boom)
    t, E0 = _loading(m, 2)
    t_bad = t.copy()
    t_bad[0, 0] = -1
    E_bad = E0.copy()
    E_bad[1, 1] = np.nan
    pat = np.tile(m.reference_pattern, (2, 1))
    pat[1, 1] = pat[1, 0]
    calls = [(m.decode, (np.zeros((2, 77)),)), (m.evaluate_patterns, (pat,)), (m.evaluate_loading, (t_bad, E0)),
             (m.evaluate_loading, (t, E_bad)), (toybwr.solve_core, (np.full((3, 3), -1.0), m.hot))]
    for f, args in calls:
        with pytest.raises(err):
            f(*args)


# =============================================================== B-9.11, 4.7: inputs that stay valid

def test_b911_inputs_that_stay_valid(m):
    """B-9.11, TP-39 and 4.7: exposures above 70 GWd/t (here 100, k-inf still positive), repeated
    (type, exposure) pairs, fresh exposures of 0.0, ``fresh`` as a bool mask, and the CPGA and RG shapes
    (1, 60) and (P, 60) are accepted (also on v0)."""
    t, E0 = _loading(m, 3)
    E0[0, :5] = 100.0
    t[1, :] = 0
    E0[1, :] = 0.0
    fresh = np.zeros(t.shape, bool)
    fresh[1, :] = True
    r = m.evaluate_loading(t, E0, fresh=fresh)
    assert r["L_efpd"].shape == (3,) and np.all(np.isfinite(r["L_efpd"]))
    r1 = m.evaluate_loading(t[:1], E0[:1], fresh=fresh[:1])
    assert r1["L_efpd"].shape == (1,)
    k = m.kinf_hot(m.cand_type[m.reference_pattern], m.cand_E0[m.reference_pattern])
    assert k.shape == (60,)


# =============================================================== F-0022 A: a batch of one (note 5)

def test_batch_of_one_equals_batch(m):
    """F-0022 A, B-1.10, B-12.11, TP-14 (note 5): 1D input to ``decode``, ``evaluate_patterns`` and
    ``evaluate_loading`` gives, bit for bit, the result of the same loading as a (1, ...) batch; no
    result is squeezed."""
    _error_class()
    keys = m.reference_keys()
    assert np.array_equal(m.decode(keys), m.decode(keys[None]))
    pat = m.reference_pattern
    r1, r2 = m.evaluate_patterns(pat), m.evaluate_patterns(pat[None])
    t, E0 = m.cand_type[pat], m.cand_E0[pat]
    fr = m.cand_fresh[pat]
    r3 = m.evaluate_loading(t, E0, fresh=fr, cost=1.5, n_fresh=3)
    r4 = m.evaluate_loading(t[None], E0[None], fresh=fr[None], cost=np.array([1.5]), n_fresh=np.array([3]))
    for a, b in ((r1, r2), (r3, r4)):
        for k, v in b.items():
            if isinstance(v, np.ndarray):
                assert np.array_equal(a[k], v) and np.shape(a[k]) == np.shape(v), k
    assert r1["L_efpd"].shape == (1,) and r1["rpf_states"].shape[0] == 1


# =============================================================== 4.4 command line

def _cli(argv, capsys):
    """Run ``toybwr.cli.main(argv)``; return (exit code, standard output, standard error)."""
    try:
        rc = toybwr.cli.main(argv)
    except SystemExit as e:          # argparse errors
        rc = e.code
    out, err = capsys.readouterr()
    return rc, out, err


def _keys_file(tmp_path, text):
    """Write a key file and return its path."""
    p = os.path.join(str(tmp_path), "keys.csv")
    with open(p, "w") as f:
        f.write(text)
    return p


@pytest.mark.parametrize("case, line", [
    ("above_one", "error: ToyBWRInputError: keys must be finite numbers in [0, 1]"),
    ("below_zero", "error: ToyBWRInputError: keys must be finite numbers in [0, 1]"),
    ("not_finite", "error: ToyBWRInputError: keys must be finite numbers in [0, 1]"),
    ("wrong_columns", "error: ToyBWRInputError: each key row needs 78 values; got shape (1, 2)"),
])
def test_cli_key_checks_keep_wording(tmp_path, capsys, case, line):
    """4.4, B-3.6, B-9.11, TP-39 (note 6): the v0 key-file checks keep their wording, with the type
    ``ToyBWRInputError``; no table; exit code 2. Keys outside [0, 1] stay refused on the command line."""
    _error_class()
    row = ",".join(["0.5"] * 78)
    text = {"above_one": row.replace("0.5", "1.01", 1), "below_zero": row.replace("0.5", "-0.01", 1),
            "not_finite": row.replace("0.5", "nan", 1), "wrong_columns": "0.1,0.2"}[case] + "\n"
    rc, out, err = _cli(["--keys", _keys_file(tmp_path, text)], capsys)
    assert rc == 2 and out == ""
    assert [ln for ln in err.splitlines() if ln.startswith("error:")] == [line]


def test_cli_negative_random(capsys):
    """4.4: a negative ``--random`` gives ``--random must not be negative`` and exit code 2."""
    _error_class()
    rc, out, err = _cli(["--random", "-3"], capsys)
    assert rc == 2 and out == "" and "--random must not be negative" in err, err


def test_cli_random_zero_gives_five(capsys):
    """3.8, 4.4: ``--random 0`` keeps giving 5 patterns (frozen quirk; also on v0)."""
    rc, out, _ = _cli(["--random", "0"], capsys)
    assert rc == 0 and len(out.splitlines()) == 6


def test_cli_invalid_json_data(tmp_path, capsys):
    """4.4, E-L02: an invalid data file gives one ``error: ToyBWRInputError:`` line with the 4.2 message."""
    _error_class()
    p = os.path.join(str(tmp_path), NAME)
    with open(p, "w") as f:
        f.write('{"a": 1,\n  "b" 2}')
    rc, out, err = _cli(["--data", p], capsys)
    assert rc == 2 and out == ""
    assert [ln for ln in err.splitlines() if ln.startswith("error:")] == \
        ["error: ToyBWRInputError: bwr_toy_data.json: not valid JSON at line 2 column 7 (Expecting ':' delimiter)"]


def test_cli_missing_data_file_keeps_os_error(tmp_path, capsys):
    """4.1, 4.4, B-3.6: a missing data file still gives an ``OSError`` subclass in the error line
    (``FileNotFoundError``), naming the file; exit code 2 (also on v0)."""
    p = os.path.join(str(tmp_path), "missing.json")
    rc, out, err = _cli(["--data", p], capsys)
    assert rc == 2 and out == ""
    assert [ln for ln in err.splitlines() if ln.startswith("error:")][0].startswith("error: FileNotFoundError:")
    assert "missing.json" in err


# =============================================================== core_data_path (B-4.2, TP-25)

@pytest.mark.parametrize("bad", [300, 0, -240, 240.0, True, "240"])
def test_core_data_path_unknown_size(bad):
    """B-4.2, TP-25, note 6: any size other than the ints 240, 560 and 764 (also a float or a bool)
    raises ``ToyBWRInputError`` whose message lists 240, 560 and 764."""
    _error_class()
    if not hasattr(toybwr, "core_data_path"):
        pytest.skip("core_data_path arrives at M4.3 (SPEC-TECH-001 3.1, 9.3 item 3)")
    msg = _raises(toybwr.core_data_path, bad)
    for size in ("240", "560", "764"):
        assert size in msg, msg
