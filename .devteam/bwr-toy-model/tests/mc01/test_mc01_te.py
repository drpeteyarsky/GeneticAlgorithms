"""Test Engineer checks for TEST-PLAN-MC01 v1.1 rows marked "auto (TE)" (D-0042, T-MC01-4b).

Run from the root of the build under test (XB), with X200 at ``MC01_X200`` (default /tmp/mc01-x200):
``python -m pytest -v -p no:cacheprovider <this file>``. Each test names its plan row(s) in its docstring.
Assumes the shipped data files of 2.1.0 (42 types: A, B and E42G0..E49G8) and the 2.0.0 export.
Not added to the committed suites.
"""
import copy, hashlib, json, os, pickle, subprocess, sys
import numpy as np
import pytest
import toybwr
import ssga.bwr_toy as sb

X200 = os.environ.get("MC01_X200", "/tmp/mc01-x200")
CORES = (240, 560, 764)
FNAME = {240: "bwr_toy_data.json"}
LIB = [f"E{e}G{g}" for e in range(42, 50) for g in (0, 2, 4, 6, 8)]
ALL = ["A", "B"] + LIB
CTX = "ToyBWR(fresh_types) [bwr_toy_data.json]: "
F = {240: 30, 560: 70, 764: 95}


def _load(n=240):
    """Parsed shipped file of core ``n``."""
    return json.load(open(toybwr.core_data_path(n), encoding="utf-8"))


def _write(tmp_path, d, n=240):
    """Write ``d`` under the core's own base name in ``tmp_path``; return the path."""
    p = os.path.join(str(tmp_path), os.path.basename(toybwr.core_data_path(n)))
    json.dump(d, open(p, "w", encoding="utf-8"), indent=1)
    return p


def _err(fn):
    """Call ``fn``; return the ToyBWRInputError raised (asserting class and ValueError subclass)."""
    with pytest.raises(toybwr.ToyBWRInputError) as e:
        fn()
    assert isinstance(e.value, ValueError)
    return str(e.value)


# ---------------------------------------------------------------- section 1
@pytest.mark.parametrize("n", CORES)
def test_mc1l_1m_1n_library_curves(n):
    """MC-1l (rise), MC-1m (k-inf > 0 over 0..120 GWd/t), MC-1n (trends)."""
    ft = _load(n)["fuel_types"]
    for t, r in ft.items():
        if r["n_gd_rods"] > 0:
            assert r["k_peak"] > r["k0"], t
    m = toybwr.ToyBWR(toybwr.core_data_path(n), fresh_types="all")
    E = np.linspace(0, 120, 1201)
    for i, t in enumerate(m.types):
        assert np.all(m.kinf_hot(i, E) > 0), t
        assert np.all(m.kinf_cold(i, E) > 0), t
    for g in (0, 2, 4, 6, 8):
        k0 = [ft[f"E{e}G{g}"]["k0"] for e in range(42, 50)]
        kp = [ft[f"E{e}G{g}"]["k_peak"] for e in range(42, 50)]
        assert all(np.diff(k0) > 0) and all(np.diff(kp) > 0), g
    for e in range(42, 50):
        k0 = [ft[f"E{e}G{g}"]["k0"] for g in (2, 4, 6, 8)]
        eb = [ft[f"E{e}G{g}"]["E_bo"] for g in (2, 4, 6, 8)]
        assert all(np.diff(k0) < 0) and all(np.diff(eb) > 0), e
        assert ft[f"E{e}G0"]["k0"] > max(k0), e


# ---------------------------------------------------------------- section 2
@pytest.mark.parametrize("n,h", [(240, "4b40e548443b"), (560, "563ac062b072"), (764, "7aee4f6596df")])
def test_mc2e_2_0_0_file_not_released(n, h):
    """MC-2e: X200's data files load on the build as unreleased files."""
    p = os.path.join(X200, "toybwr", "data", os.path.basename(toybwr.core_data_path(n)))
    m = toybwr.ToyBWR(p)
    assert m.types == ["A", "B"] and m.fresh_types == ["A", "B"]
    assert m.data_is_released is False
    assert m.version == f"bwr-toy-2.1.0+data.{h}.local"


# ---------------------------------------------------------------- section 3
def test_mc3a_keyword_only():
    """MC-3a: ``fresh_types`` is keyword-only; ``ToyBWR(path)`` and ``ToyBWR()`` still work."""
    with pytest.raises(TypeError):
        toybwr.ToyBWR(toybwr.core_data_path(240), ["E45G4"])
    toybwr.ToyBWR(toybwr.core_data_path(240)); toybwr.ToyBWR()


@pytest.mark.parametrize("n", CORES)
def test_mc3e_tuple_and_3q_distinct(n):
    """MC-3e (tuple equals list) and MC-3q (10 sets give 10 distinct identifiers, none the default)."""
    p = toybwr.core_data_path(n)
    a, b = toybwr.ToyBWR(p, fresh_types=("E45G4",)), toybwr.ToyBWR(p, fresh_types=["E45G4"])
    assert a.types == b.types and a.version == b.version and a.n_cand == b.n_cand
    for k in ("cand_type", "cand_E0", "cand_batch"):
        assert np.array_equal(getattr(a, k), getattr(b, k))
    sets = [["A", "B"], "all", ["E45G4"], ["E42G0"], ["E49G8"], ["A"], ["B"], ["E45G4", "E46G4"],
            LIB, ["A", "E45G4"]]
    ids = [toybwr.ToyBWR(p, fresh_types=s).version for s in sets]
    assert len(set(ids)) == 10 and toybwr.ToyBWR(p).version not in ids


@pytest.mark.parametrize("n", CORES)
def test_mc3j_a_b_not_default(n):
    """MC-3j: ``["A", "B"]`` gives 2F fresh candidates, a ``.types.`` part, and default-width keys fail E-E01."""
    m0 = toybwr.ToyBWR(toybwr.core_data_path(n))
    m = toybwr.ToyBWR(toybwr.core_data_path(n), fresh_types=["A", "B"])
    assert m.n_cand == {240: 108, 560: 252, 764: 342}[n] and ".types." in m.version
    msg = _err(lambda: m.decode(np.random.default_rng(0).random((1, m0.n_cand))))
    assert f"(P, {m.n_cand})" in msg, msg


@pytest.mark.parametrize("n", CORES)
@pytest.mark.parametrize("sel", [["E45G4"], "all"])
def test_mc3l_end_to_end(n, sel):
    """MC-3l: a selection evaluates 5 random patterns; shapes as the default problem's, finite values, ``.types.`` identifier."""
    m = toybwr.ToyBWR(toybwr.core_data_path(n), fresh_types=sel)
    r = m.evaluate_patterns(m.decode(np.random.default_rng(0).random((5, m.n_cand))))
    assert ".types." in r["model_version"] and "n_solve_unconverged" in r
    m0 = toybwr.ToyBWR(toybwr.core_data_path(n))
    r0 = m0.evaluate_patterns(m0.decode(np.random.default_rng(0).random((5, m0.n_cand))))
    assert set(r) == set(r0)
    for k, v in r.items():
        if k == "model_version" or v is None:
            continue
        v = np.asarray(v)
        assert v.shape == np.asarray(r0[k]).shape, k  # same shapes as the default problem (SPEC-TECH-001 3.4)
        if v.dtype.kind == "f":
            assert np.all(np.isfinite(v)), k


@pytest.mark.parametrize("n", CORES)
def test_mc3n_3o_fresh_counts(n):
    """MC-3n (one type fills the reference's fresh positions, cost = n_fresh x cost) and MC-3o
    (more than F fresh accepted with two types)."""
    m0 = toybwr.ToyBWR(toybwr.core_data_path(n))
    ref = np.asarray(m0.reference_pattern)
    fr = m0.cand_fresh[ref]
    m = toybwr.ToyBWR(toybwr.core_data_path(n), fresh_types=["E45G4"])
    burned = [i for i in range(m.n_cand) if not m.cand_fresh[i]]
    fresh = [i for i in range(m.n_cand) if m.cand_fresh[i]]
    # burned candidates by id: map the reference's burned ids to the same burned entries
    b0 = [i for i in range(m0.n_cand) if not m0.cand_fresh[i]]
    pat = np.empty(m.n_pos, int)
    fi = iter(fresh)
    for j, cid in enumerate(ref):
        pat[j] = next(fi) if fr[j] else burned[b0.index(cid)]
    r = m.evaluate_patterns(pat[None, :])
    nf = {240: 24, 560: 56, 764: 76}[n]
    assert r["n_fresh"][0] == nf
    assert r["cost"][0] == pytest.approx(nf * m.data["fuel_types"]["E45G4"]["cost_Musd"], rel=1e-12)
    if n == 240:
        m2 = toybwr.ToyBWR(toybwr.core_data_path(n), fresh_types=["E45G4", "E46G4"])
        fresh2 = [i for i in range(m2.n_cand) if m2.cand_fresh[i]]
        burned2 = [i for i in range(m2.n_cand) if not m2.cand_fresh[i]]
        pat2 = np.array(fresh2[:31] + burned2[:m2.n_pos - 31])
        r2 = m2.evaluate_patterns(pat2[None, :])
        assert r2["n_fresh"][0] == 31


def test_mc3s_identifier_everywhere():
    """MC-3s: ``version``, ``model_version``, ``--version`` and the CLI ``model:`` line carry one ``.types.`` part."""
    m = toybwr.ToyBWR(fresh_types=["E45G4"])
    r = m.evaluate_patterns(m.decode(np.random.default_rng(0).random((1, m.n_cand))))
    v = subprocess.run([sys.executable, "-m", "toybwr", "--fresh-types", "E45G4", "--version"],
                       capture_output=True, text=True).stdout.strip()
    e = subprocess.run([sys.executable, "-m", "toybwr", "--fresh-types", "E45G4", "--random", "1"],
                       capture_output=True, text=True).stderr.strip()
    assert r["model_version"] == m.version == v and e == "model: " + m.version


def test_mc3u_pickle():
    """MC-3u: a pickled selected model keeps its attributes and evaluates bit-identically."""
    m = toybwr.ToyBWR(fresh_types=["E45G4"])
    q = pickle.loads(pickle.dumps(m))
    assert (q.types, q.fresh_types, q.n_cand, q.version) == (m.types, m.fresh_types, m.n_cand, m.version)
    k = m.decode(np.random.default_rng(3).random((2, m.n_cand)))
    a, b = m.evaluate_patterns(k), q.evaluate_patterns(k)
    for key in a:
        if a[key] is not None and key != "model_version":
            assert np.asarray(a[key]).tobytes() == np.asarray(b[key]).tobytes(), key


def test_mc3w_3x_user_files(tmp_path):
    """MC-3w (a non-library type C is in default ``types``) and MC-3x (a ``library: true`` type is not)."""
    d = _load()
    d["fuel_types"]["C"] = {k: v for k, v in d["fuel_types"]["B"].items()
                            if k not in ("library", "enrichment_wt_pct", "gd2o3_wt_pct", "n_gd_rods")}
    assert toybwr.ToyBWR(_write(tmp_path, d)).types == ["A", "B", "C"]
    d = _load()
    d["fuel_types"] = {"A": d["fuel_types"]["A"], "B": d["fuel_types"]["B"],
                       "D": dict(d["fuel_types"]["E45G4"], library=False),
                       "E45G4": d["fuel_types"]["E45G4"]}
    assert toybwr.ToyBWR(_write(tmp_path, d)).types == ["A", "B", "D"]


# ---------------------------------------------------------------- section 4
@pytest.mark.parametrize("sel,shown", [({"E45G4"}, "{'E45G4'}"), (np.array(["E45G4"]), None)])
def test_mc4a_other_kinds(sel, shown):
    """MC-4a: a set and a numpy array are refused with the wrong-kind message."""
    msg = _err(lambda: toybwr.ToyBWR(fresh_types=sel))
    assert msg.startswith(CTX + "fresh_types must be None, 'all' or a list of fuel-type names; got "), msg
    if shown:
        assert msg.endswith("got " + shown), msg


def test_mc4d_empty_tuple():
    """MC-4d: ``()`` gives the empty message (the plan's text shows ``[]``; I record what prints)."""
    msg = _err(lambda: toybwr.ToyBWR(fresh_types=()))
    assert msg.startswith(CTX + "fresh_types must name at least one fuel type; got "), msg
    print("MC-4d () ->", msg)


@pytest.mark.parametrize("name", ["all", "e45g4", "ALL"])
def test_mc4f_variants(name):
    """MC-4f: ``["all"]``, lower case and ``["ALL"]`` are unknown names; the list holds all 42 names."""
    msg = _err(lambda: toybwr.ToyBWR(fresh_types=[name]))
    assert msg == CTX + f"fresh_types[0] {name!r} is not a fuel type of this data file (defined: {', '.join(ALL)})"


def test_mc4h_order_of_checks(tmp_path):
    """MC-4h: a file failing E-L07 plus an unknown name gives the data-file error, not E-L18."""
    d = _load()
    d["fuel_types"]["A"]["k0"] = "x"
    msg = _err(lambda: toybwr.ToyBWR(_write(tmp_path, d), fresh_types=["E45G9"]))
    assert "fresh_types" not in msg, msg
    print("MC-4h ->", msg)


@pytest.mark.parametrize("bad", [42, -1])
def test_mc4k_e_e05_exact(bad):
    """MC-4k (F-0444): exact E-E05 text under ``"all"``, the list built from ``m.types``."""
    m = toybwr.ToyBWR(fresh_types="all")
    t = np.zeros(m.n_pos, int); t[5] = bad
    msg = _err(lambda: m.evaluate_loading(t, np.zeros(m.n_pos)))
    assert msg == (f"ToyBWR.evaluate_loading(t) [bwr_toy_data.json]: fuel-type index must be 0..41 "
                   f"({', '.join(m.types)}); got {bad} at loading 0, position 5"), msg


def test_mc4l_exposure_library_type():
    """MC-4l: E-E06 on a library type names the type and gives the MWd/t hint."""
    m = toybwr.ToyBWR(fresh_types="all")
    t = np.zeros(m.n_pos, int); t[3] = m.types.index("E45G4")
    E = np.zeros(m.n_pos); E[3] = 15000.0
    msg = _err(lambda: m.evaluate_loading(t, E))
    assert "E45G4" in msg and "MWd/t" in msg, msg
    print("MC-4l ->", msg)


EXTRA_4M = [
    ("c enrichment 0", lambda d: d["fuel_types"]["E45G4"].__setitem__("enrichment_wt_pct", 0),
     "fuel_types.E45G4.enrichment_wt_pct must be a number in (0, 20]; got 0"),
    ("d n_gd_rods -1", lambda d: d["fuel_types"]["E45G4"].__setitem__("n_gd_rods", -1),
     "fuel_types.E45G4.n_gd_rods must be an integer >= 0; got -1"),
    ("e gd 21", lambda d: d["fuel_types"]["E45G4"].__setitem__("gd2o3_wt_pct", 21),
     "fuel_types.E45G4.gd2o3_wt_pct must be a number in [0, 20] (null only for a type with Gd rods); got 21"),
    ("4p A cost 0", lambda d: d["fuel_types"]["A"].__setitem__("cost_Musd", 0),
     "fuel_types.A.cost_Musd must be > 0; got 0"),
    ("4p A gd 0", lambda d: d["fuel_types"]["A"].__setitem__("gd2o3_wt_pct", 0),
     "fuel_types.A has n_gd_rods 8 but gd2o3_wt_pct 0; a type with Gd rods has gd2o3_wt_pct > 0 "
     "(or null when not stated)"),
    ("F-0431 E-L12 undefined", lambda d: d["inventory"][17].__setitem__("type", "C"),
     "inventory[17].type 'C' is not a defined fuel type (the inventory may use: A, B)"),
    ("g3 k_peak below k0 on E45G2", lambda d: d["fuel_types"]["E45G2"].update(k_peak=d["fuel_types"]["E45G2"]["k0"] - 0.01),
     None),
]


@pytest.mark.parametrize("case,edit,msg", EXTRA_4M, ids=[c[0] for c in EXTRA_4M])
def test_mc4m_4p_extra(tmp_path, case, edit, msg):
    """MC-4m values the hook does not use, MC-4p (rules bind A), E-L12 list (F-0431), and (g3) on a second type."""
    d = _load(); edit(d)
    got = _err(lambda: toybwr.ToyBWR(_write(tmp_path, d)))
    if msg is None:
        assert "E45G2 has 12 Gd rods but k_peak" in got and "is not above k0" in got, got
    else:
        assert got == "bwr_toy_data.json: " + msg, got


def test_mc4q_user_file_two_mode_c(tmp_path):
    """MC-4q: a 2.0.0-style file with A, B and C (E_bo 0 and k_peak != k0, no descriptors) loads, ``.local``."""
    d = json.load(open(os.path.join(X200, "toybwr", "data", "bwr_toy_data.json")))
    d["fuel_types"]["C"] = dict(d["fuel_types"]["B"], E_bo=0.0, k_peak=d["fuel_types"]["B"]["k0"] + 0.05)
    m = toybwr.ToyBWR(_write(tmp_path, d))
    assert "C" in m.types and m.version.endswith(".local")


def test_mc4r_e_l15_over_selection(tmp_path):
    """MC-4r: a library type whose hot k-inf goes non-positive in a cycle is refused only when selected."""
    d = _load()
    d["fuel_types"]["E49G8"]["b"] = 0.5
    p = _write(tmp_path, d)
    toybwr.ToyBWR(p)
    msg = _err(lambda: toybwr.ToyBWR(p, fresh_types=["E49G8"]))
    print("MC-4r ->", msg)


@pytest.mark.parametrize("sel", ["E45G4", ["E45G9"]])
def test_mc4s_same_through_ssga(sel):
    """MC-4s: ``ssga.bwr_toy.ToyBWR`` gives the same class and message as ``toybwr.ToyBWR``."""
    a = _err(lambda: toybwr.ToyBWR(fresh_types=sel))
    with pytest.raises(toybwr.ToyBWRInputError) as e:
        sb.ToyBWR(fresh_types=sel)
    assert str(e.value) == a and sb.ToyBWR is toybwr.ToyBWR


def test_mc4s_e_e12_through_ssga():
    """MC-4s: E-E12 through ``ssga.bwr_toy.ToyBWR``."""
    m = sb.ToyBWR(fresh_types=["E45G4", "E46G4"])
    t = np.full(m.n_pos, m.types.index("E45G4")); t[5] = 0
    msg = _err(lambda: m.evaluate_loading(t, np.zeros(m.n_pos), np.ones(m.n_pos, bool)))
    assert msg == ("ToyBWR.evaluate_loading(fresh) [bwr_toy_data.json]: loading 0, position 5 is marked fresh "
                   "with type A, which is not a fresh type of this problem (fresh types: E45G4, E46G4)")


# ---------------------------------------------------------------- section 5 and regression
def test_mc5k_table_equals_python():
    """MC-5k: the CLI table of ``--fresh-types E45G4 --random 2 --seed 0`` equals the Python evaluation."""
    out = subprocess.run([sys.executable, "-m", "toybwr", "--fresh-types", "E45G4", "--random", "2", "--seed", "0"],
                         capture_output=True, text=True).stdout.strip().splitlines()
    m = toybwr.ToyBWR(fresh_types=["E45G4"])
    r = m.evaluate_patterns(m.decode(np.random.default_rng(0).random((2, m.n_cand))))
    rows = [ln.split() for ln in out[1:]]
    assert len(rows) == 2
    for i, row in enumerate(rows):
        nums = [float(x) for x in row if x.replace(".", "", 1).replace("-", "", 1).replace("e", "", 1).replace("+", "", 1).isdigit()]
        assert any(abs(v - float(r["cost"][i])) < 1e-3 for v in nums), (row, r["cost"][i])
        assert any(abs(v - float(r["L_efpd"][i])) < 0.5 for v in nums), (row, r["L_efpd"][i])


def test_mcr2a_constructor_callers():
    """MC-R2a: one class; ``model()`` and ``BWR_PROBLEMS`` evaluate a (3, 78) key array; default identifier."""
    assert toybwr.ToyBWR is sb.ToyBWR
    m = sb.model()
    assert m.version == toybwr.ToyBWR().version and ".types." not in m.version
    X = np.random.default_rng(1).random((3, 78))
    for p in sb.BWR_PROBLEMS.values():
        p.evaluate(X)
        mv = getattr(p, "model_version", None)
        assert mv is None or (mv == m.version and ".types." not in mv)
