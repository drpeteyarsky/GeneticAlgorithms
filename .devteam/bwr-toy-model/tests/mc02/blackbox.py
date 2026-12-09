"""Black-box rows of TEST-PLAN-MC02 (MC2-B*), run against one build tree from the outside.

Usage:
    python -I blackbox.py <tree> <tree_2.1.0> <sel_L.npz> <sel_M.npz>

<tree> is the build under test (commit M); <tree_2.1.0> a worktree of b1a28ca (its data files are
the 2.1.0 files); the two npz files are dumps of ``dump_selection.py`` at L and at <tree>.

Each check prints ``ok`` or ``FAIL``, the row id and the evidence (for messages, the full text the
model gave). The last line is ``RESULT PASS`` or ``RESULT FAIL``; exit 0 or 1.

Expected values come only from SPEC-COMP-MC02-LOADINGS v1.1 (3.2 formulas, 3.4 messages, 3.5
method) and SPEC-COMP-MC02-EXTRAP v1.1 (3.2 rule, 3.5 keys, T-23'), and SPEC-BEH-001 v5.9 B-14.
The loading formula is written here from 3.2, independently of the model's own function.

Assumption: one BLAS thread. The extrapolation rows with synthetic k-eff call
``ToyBWR._cycle_length(keff)``, the internal interface EXTRAP 3.1 names (keff in, L in GWd/t out),
as its test hook X-3 does.
"""
import copy
import json
import os
import sys
import tempfile

import numpy as np

tree, tree210, selL, selM = sys.argv[1:5]
sys.path.insert(0, tree)
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import toybwr  # noqa: E402
from toybwr import ToyBWR, ToyBWRInputError, core_data_path  # noqa: E402
from extrap_rule import capped, end_rows, rule_L_end  # noqa: E402

assert toybwr.__file__.startswith(tree)
ok = True


def check(cond, row, msg):
    global ok
    print(("ok   " if cond else "FAIL ") + f"{row}: {msg}")
    ok &= bool(cond)


# ---------------------------------------------------------------- loadings, my own formula (3.2)
def my_loadings(e, w, n_gd, mass_thm, H, N):
    """U-235 and Gd2O3 loadings, kg/m, unrounded, by LOADINGS 3.2 formulas 1 to 5."""
    A_U = 1.0 / ((e / 100) / 235.0439299 + (1 - e / 100) / 238.0507882)
    M_U = 1000.0 * mass_thm
    m_U = M_U / N
    m_UO2 = m_U * (A_U + 2 * 15.999) / A_U
    m_Gd = m_UO2 * w / (100 - w) if w else 0.0
    return (e / 100) * M_U / H, n_gd * m_Gd / H


def load_json(p):
    return json.load(open(p))


def model_err(d, name="bwr_toy_data.json"):
    """Write ``d`` to a temporary file named ``name`` (indent 1, as the shipped files) and build the model.

    Returns (model or None, exception or None)."""
    tmp = tempfile.mkdtemp(prefix="mc02bb-")
    p = os.path.join(tmp, name)
    with open(p, "w") as f:
        f.write(json.dumps(d, indent=1))
    try:
        return ToyBWR(p), None
    except Exception as ex:  # noqa: BLE001 - we report every kind
        return None, ex


def expect_msg(d, row, tail):
    m, ex = model_err(d)
    good = ex is not None and isinstance(ex, ToyBWRInputError) and isinstance(ex, ValueError) and str(ex).endswith(tail)
    check(good, row, f"expected ...{tail!r}; got {type(ex).__name__ if ex else 'no error'}: {ex}")


FILES = {240: "bwr_toy_data.json", 560: "bwr_toy_data_560.json", 764: "bwr_toy_data_764.json"}
data = {n: load_json(core_data_path(n)) for n in FILES}

# MC2-BL1 keys, block, values, literals, copies
literals = {"A": (1.984252, 0.245299), "B": (1.700787, 0.11349), "E45G0": (2.125984, 0.0),
            "E45G4": (2.125984, 0.291294), "E49G8": (2.314961, 0.607922)}
for n, d in data.items():
    ft, lb, mass = d["fuel_types"], d.get("loading_basis"), d["cycle"]["assembly_mass_tHM"]
    check(lb == {"active_height_m": 3.81, "n_fuel_rods": 92} and mass == 0.18, "MC2-BL1",
          f"{n}: loading_basis {lb}, assembly_mass_tHM {mass}")
    keys_ok = all(isinstance(r.get("u235_kg_per_m"), float) and isinstance(r.get("gd2o3_kg_per_m"), float)
                  and r["u235_kg_per_m"] >= 0 and r["gd2o3_kg_per_m"] >= 0 for r in ft.values())
    six = all(round(r[k], 6) == r[k] for r in ft.values() for k in ("u235_kg_per_m", "gd2o3_kg_per_m"))
    order = all(list(r).index("u235_kg_per_m") == list(r).index("n_gd_rods") + 1 and
                list(r).index("gd2o3_kg_per_m") == list(r).index("n_gd_rods") + 2 for r in ft.values())
    top = list(d)
    check(len(ft) == 42 and keys_ok and six and order and top.index("loading_basis") == top.index("fuel_types") + 1,
          "MC2-BL1", f"{n}: 42 types, both keys floats >= 0 with at most 6 decimals, written after n_gd_rods; block after fuel_types")
    worst, mism = 0.0, []
    for t, r in ft.items():
        u, g = my_loadings(r["enrichment_wt_pct"], r["gd2o3_wt_pct"], r["n_gd_rods"], mass, 3.81, 92)
        worst = max(worst, abs(u - r["u235_kg_per_m"]), abs(g - r["gd2o3_kg_per_m"]))
        if round(u, 6) != r["u235_kg_per_m"] or round(g, 6) != r["gd2o3_kg_per_m"]:
            mism.append(t)
    check(not mism and worst <= 5e-7 + 1e-12, "MC2-BL2",
          f"{n}: every stored value equals round(my 3.2 formula, 6); worst |stored - unrounded| {worst:.3e} (3.4: at most 4.73e-7)")
    check(all((ft[t]["u235_kg_per_m"], ft[t]["gd2o3_kg_per_m"]) == v for t, v in literals.items()), "MC2-BL2",
          f"{n}: 3.2 table literals A, B, E45G0, E45G4, E49G8")
    check((ft["A"]["gd2o3_wt_pct"], ft["A"]["n_gd_rods"], ft["B"]["gd2o3_wt_pct"], ft["B"]["n_gd_rods"]) == (5.0, 8, 3.75, 5),
          "MC2-BL3", f"{n}: A 5.0 wt% 8 rods, B 3.75 wt% 5 rods")
same_types = all(data[n]["fuel_types"] == data[240]["fuel_types"] for n in data)
check(same_types, "MC2-BL1", "the three files hold the same 42 fuel-type records")
for n, f in FILES.items():
    a, b = open(os.path.join(tree, "toybwr", "data", f), "rb").read(), open(os.path.join(tree, "ssga", "data", f), "rb").read()
    check(a == b, "MC2-BL1", f"toybwr/data/{f} and ssga/data/{f} byte-identical")
# A and B: everything but gd2o3_wt_pct and the two new keys equal to 2.1.0
d210 = load_json(os.path.join(tree210, "toybwr", "data", FILES[240]))
for t in ("A", "B"):
    new = {k: v for k, v in data[240]["fuel_types"][t].items() if k not in ("gd2o3_wt_pct", "u235_kg_per_m", "gd2o3_kg_per_m")}
    old = {k: v for k, v in d210["fuel_types"][t].items() if k != "gd2o3_wt_pct"}
    check(new == old and d210["fuel_types"][t]["gd2o3_wt_pct"] is None, "MC2-BL3",
          f"{t}: labels, curves, costs unchanged from 2.1.0; 2.1.0 wt% was null")

# MC2-BL4 data-file edits against the messages (LOADINGS 3.4; B-14.3)
base = data[240]
mass = base["cycle"]["assembly_mass_tHM"]


def e20(t, key, stored, e, w, n_gd, H=3.81, N=92):
    u, g = my_loadings(e, w, n_gd, mass, H, N)
    x = u if key == "u235_kg_per_m" else g
    return (f"fuel_types.{t}.{key} is {stored!r}, but enrichment_wt_pct {e!r}, gd2o3_wt_pct {w!r}, "
            f"n_gd_rods {n_gd!r} and loading_basis give {round(x, 6)!r} (tolerance 1e-06 kg/m)")


d = copy.deepcopy(base); d["fuel_types"]["B"]["enrichment_wt_pct"] = 3.601
expect_msg(d, "MC2-BL4a enrichment B 3.6 -> 3.601", e20("B", "u235_kg_per_m", 1.700787, 3.601, 3.75, 5))
d = copy.deepcopy(base); d["fuel_types"]["B"]["gd2o3_wt_pct"] = 3.751
expect_msg(d, "MC2-BL4b wt% B 3.75 -> 3.751", e20("B", "gd2o3_kg_per_m", 0.11349, 3.6, 3.751, 5))
d = copy.deepcopy(base); d["fuel_types"]["A"]["n_gd_rods"] = 7
expect_msg(d, "MC2-BL4c rod count A 8 -> 7", e20("A", "gd2o3_kg_per_m", 0.245299, 4.2, 5.0, 7))
d = copy.deepcopy(base); d["loading_basis"]["active_height_m"] = 3.811
expect_msg(d, "MC2-BL4d height 3.81 -> 3.811", e20("A", "u235_kg_per_m", 1.984252, 4.2, 5.0, 8, H=3.811))
d = copy.deepcopy(base); d["fuel_types"]["A"]["gd2o3_kg_per_m"] = 0.24531
expect_msg(d, "MC2-BL4e stored A Gd2O3 0.24531 (3.4 example)", e20("A", "gd2o3_kg_per_m", 0.24531, 4.2, 5.0, 8))
d = copy.deepcopy(base); d["fuel_types"]["E45G4"]["gd2o3_kg_per_m"] = round(0.291294 + 4e-7, 7)
m, ex = model_err(d)
check(ex is None, "MC2-BL4f a value moved by 4e-7 passes", f"error: {ex}")
d = copy.deepcopy(base); del d["fuel_types"]["A"]["gd2o3_kg_per_m"]
expect_msg(d, "MC2-BL4g drop a key (A gd2o3_kg_per_m)",
           "missing key 'fuel_types.A.gd2o3_kg_per_m' (the file has loading_basis, so every fuel type has both loadings)")
d = copy.deepcopy(base); del d["loading_basis"]
expect_msg(d, "MC2-BL4h drop the block, keep the loadings",
           "fuel_types.A has u235_kg_per_m but the file has no loading_basis; add the block or remove the loadings")
d = copy.deepcopy(base); d["loading_basis"] = [3.81, 92]
expect_msg(d, "MC2-BL4i block not an object", "loading_basis must be an object; got list")
d = copy.deepcopy(base); del d["loading_basis"]["n_fuel_rods"]
expect_msg(d, "MC2-BL4j block key missing", "missing key 'loading_basis.n_fuel_rods'")
d = copy.deepcopy(base); d["loading_basis"]["active_height_m"] = 0
expect_msg(d, "MC2-BL4k height 0", "loading_basis.active_height_m must be a number > 0; got 0")
d = copy.deepcopy(base); d["loading_basis"]["n_fuel_rods"] = 92.5
expect_msg(d, "MC2-BL4l rods 92.5", "loading_basis.n_fuel_rods must be an integer > 0; got 92.5")
d = copy.deepcopy(base); d["fuel_types"]["A"]["gd2o3_wt_pct"] = None
expect_msg(d, "MC2-BL4m A wt% null with the block",
           "fuel_types.A has gd2o3_wt_pct null, so its Gd2O3 loading cannot be checked; a file with loading_basis states gd2o3_wt_pct")
d = copy.deepcopy(base); d["loading_basis"]["n_fuel_rods"] = 10
expect_msg(d, "MC2-BL4n n_fuel_rods 10 (first type in sorted order with 12 rods: E42G2)",
           "fuel_types.E42G2 has n_gd_rods 12, more than loading_basis.n_fuel_rods 10")
d = copy.deepcopy(base); d["fuel_types"]["A"]["u235_kg_per_m"] = None
expect_msg(d, "MC2-BL4o A u235 null", "fuel_types.A.u235_kg_per_m must be a number >= 0; got null")
d = copy.deepcopy(base); d["fuel_types"]["A"]["u235_kg_per_m"] = -1.0
expect_msg(d, "MC2-BL4p A u235 negative", "fuel_types.A.u235_kg_per_m must be a number >= 0; got -1.0")

# MC2-BL5 keep a 2.1.0 file (B-14.4; LOADINGS 3.4 last paragraph, LD-6)
p210 = os.path.join(tree210, "toybwr", "data", FILES[240])
m_old = ToyBWR(p210)
m_new = ToyBWR(core_data_path(240))
check(str(m_old.version).endswith(".local") and not m_old.data_is_released, "MC2-BL5",
      f"2.1.0 240 file loads at the build; identifier {m_old.version}")
try:
    m_old.fuel_loadings(); ex = None
except Exception as e:  # noqa: BLE001
    ex = e
tail14 = "ToyBWR.fuel_loadings(types) [bwr_toy_data.json]: the data file has no assembly loadings (no loading_basis); data files before 2.2.0 have none"
check(isinstance(ex, ToyBWRInputError) and str(ex).endswith(tail14), "MC2-BL5 E-E14", f"{type(ex).__name__}: {ex}")
rng = np.random.default_rng(20261209)
keys = np.vstack([m_new.reference_keys()[None, :], rng.random((20, m_new.n_cand))])
ra, rb = m_old.evaluate_patterns(m_old.decode(keys)), m_new.evaluate_patterns(m_new.decode(keys))
diff = [k for k in ra if k != "model_version" and ra[k] is not None and np.asarray(ra[k]).tobytes() != np.asarray(rb[k]).tobytes()]
check(not diff and set(ra) == set(rb), "MC2-BL5", f"2.1.0 file and shipped file give byte-identical results on the reference and 20 random loadings (differ: {diff})")
for n in (560, 764):
    try:
        ToyBWR(os.path.join(tree210, "toybwr", "data", FILES[n])); ex = None
    except Exception as e:  # noqa: BLE001
        ex = e
    check(ex is None, "MC2-BL5", f"2.1.0 {n} file loads: {ex}")

# MC2-BL6 fuel_loadings (LOADINGS 3.5; B-14.5; LD-8)
names42 = sorted(base["fuel_types"])
for label, kw in (("default", {}), ("['E45G4']", {"fresh_types": ["E45G4"]}), ("'all'", {"fresh_types": "all"})):
    m = ToyBWR(core_data_path(240), **kw)
    r = m.fuel_loadings()
    vals = all(type(v[k]) is float and v[k] == base["fuel_types"][t][k] for t, v in r.items() for k in ("u235_kg_per_m", "gd2o3_kg_per_m"))
    check(list(r) == names42 and vals and all(list(v) == ["u235_kg_per_m", "gd2o3_kg_per_m"] for v in r.values()), "MC2-BL6 no argument",
          f"{label}: 42 sorted names, Python floats equal to the file")
m = ToyBWR(core_data_path(764))
check(list(m.fuel_loadings()) == names42, "MC2-BL6 no argument", "764 core: 42 sorted names")
m = ToyBWR(core_data_path(240))
r = m.fuel_loadings(["E45G4", "A"])
check(list(r) == ["A", "E45G4"] and r["A"] == {"u235_kg_per_m": 1.984252, "gd2o3_kg_per_m": 0.245299}, "MC2-BL6 list", f"{r}")
check(list(m.fuel_loadings(("B", "B"))) == ["B"], "MC2-BL6 tuple with a duplicate", "one entry")
check(m.fuel_loadings([]) == {}, "MC2-BL6 empty list", "{}")
r = m.fuel_loadings(); r["A"]["u235_kg_per_m"] = 99.0; del r["B"]
r2 = m.fuel_loadings()
check(r2["A"]["u235_kg_per_m"] == 1.984252 and "B" in r2, "MC2-BL6 copies", "changing a result changes nothing in the next call")
ctx = "ToyBWR.fuel_loadings(types) [bwr_toy_data.json]: "
for arg, tail in ((["A", "E45G9"], f"types[1] 'E45G9' is not a fuel type of this data file (defined: {', '.join(names42)})"),
                  ("E45G4", "types must be None or a list of fuel-type names; got the str 'E45G4' (write ['E45G4'])"),
                  (3, "types must be None or a list of fuel-type names; got int"),
                  ([3], "types[0] must be a fuel-type name (str); got 3")):
    try:
        m.fuel_loadings(arg); ex = None
    except Exception as e:  # noqa: BLE001
        ex = e
    check(isinstance(ex, ToyBWRInputError) and isinstance(ex, ValueError) and str(ex) == ctx + tail,
          f"MC2-BL6 E-E13 {arg!r}", f"{type(ex).__name__}: {ex}")
import ssga.bwr_toy as sb  # noqa: E402
check(sb.ToyBWR is ToyBWR and sb.ToyBWR(core_data_path(240)).fuel_loadings(["B"]) == {"B": {"u235_kg_per_m": 1.700787, "gd2o3_kg_per_m": 0.11349}},
      "MC2-BL7 ssga (LD-13)", "ssga.bwr_toy.ToyBWR is toybwr.ToyBWR; fuel_loadings reached through it")

# ---------------------------------------------------------------- extrapolation (EXTRAP 3.2, 3.5; B-14.7)
SL, SM = np.load(selL), np.load(selM)
for n in (240, 560, 764):
    for prob in ("default", "AB"):
        p = f"c{n}/{prob}"
        keff = SL[f"{p}/keff"]; S = keff.shape[1] - 1
        dE, kt, lin, efpd = (float(SL[f"{p}/_model/{a}"]) for a in ("dE", "k_target", "lin_slope", "efpd_per_gwdt"))
        La, Lb, fl, di = SL[f"{p}/L_efpd"], SM[f"{p}/L_efpd"], SM[f"{p}/L_extrapolated"], SM[f"{p}/L_extrap_efpd"]
        cap, end = capped(keff, dE, kt), end_rows(keff, kt)
        oldcap = (S + 2) * dE * efpd
        step = dE * efpd
        mid = np.flatnonzero(~end)
        if mid.size:
            i = mid[0]
            check(La[i] == Lb[i] and not fl[i] and di[i] == 0.0 and Lb[i] < S * step, f"MC2-BX1 {p} below the last state",
                  f"row {i}: L_efpd {Lb[i]:.4f} unchanged from L, flag False, distance 0.0")
        en = np.flatnonzero(end & ~cap)
        if en.size:
            i = en[0]
            check(La[i] == Lb[i] and fl[i] and 0 <= di[i] < 2 * step and Lb[i] < oldcap, f"MC2-BX2 {p} extrapolated below the old cap",
                  f"row {i}: L_efpd {Lb[i]:.4f} unchanged from L, flag True, distance {di[i]:.4f} EFPD ({di[i] / step:.3f} steps)")
        cp = np.flatnonzero(cap)
        if cp.size:
            i = cp[0]
            check(La[i] == oldcap and Lb[i] > oldcap and fl[i] and di[i] > 2 * step and np.isfinite(Lb[i]),
                  f"MC2-BX3 {p} at the old cap",
                  f"row {i}: L_efpd {La[i]:.4f} (L) -> {Lb[i]:.4f} (M), flag True, distance {di[i]:.4f} EFPD ({di[i] / step:.3f} steps)")
            a = -np.minimum((keff[:, -1] - keff[:, -2]) / dE, -1e-4)
            fb = cap & (a < lin)
            print(f"     {p}: capped rows {cp.size}, of which with the LRM fallback (a < {lin}) {int(fb.sum())}")
        elif prob == "default":
            print(f"     {p}: no capped row in this sample")

# MC2-BX4 synthetic k-eff through _cycle_length (EXTRAP 3.1, X-3, X-5)
m = ToyBWR(core_data_path(240))
S, dE, kt, lin = m.n_steps, m.dE, m.k_target, m.lin_slope
Ex = S * dE


def row(k_last, a):
    k = np.linspace(1.3, 1.1, S + 1)
    k[-1] = k_last
    k[-2] = k_last + a * dE
    return k


cases = {"steep a=0.02 >= LRM": row(1.0 + 0.02 * 3 * dE, 0.02),
         "gentle a=0.002 < LRM": row(1.0 + 0.002 * 3 * dE, 0.002),
         "k_cap = k_target (a=0.004)": row(1.0 + 2 * dE * 0.004, 0.004),
         "rising last step (a=-1e-4)": row(1.05, -1e-4),
         "a = LRM slope": row(1.0 + 0.008 * 4 * dE, 0.008)}
K = np.vstack(list(cases.values()))
Lm = m._cycle_length(K)
a = -np.minimum((K[:, -1] - K[:, -2]) / dE, -1e-4)
d = (K[:, -1] - kt) / a
exp = [Ex + d[0],
       Ex + 2 * dE + (K[1, -1] - kt - 2 * dE * a[1]) / lin,
       Ex + 2 * dE,
       None,
       Ex + d[4]]
for i, name in enumerate(cases):
    if exp[i] is None:
        check(np.isfinite(Lm[i]) and Lm[i] >= Ex + 2 * dE, "MC2-BX4", f"{name}: L {Lm[i]:.6f} GWd/t finite, >= old cap {Ex + 2 * dE}")
    else:
        check(abs(Lm[i] - exp[i]) <= 1e-12 * max(1, abs(exp[i])), "MC2-BX4",
              f"{name}: L {Lm[i]!r} GWd/t; expected {exp[i]!r} (rule recomputed {rule_L_end(K[i:i + 1], dE, kt, lin)[0]!r})")
check(Lm[2] == Ex + 2 * dE, "MC2-BX4", f"k_cap = k_target gives the old cap exactly: {Lm[2]!r} == {Ex + 2 * dE!r}")
ks = np.vstack([row(1.0 + x, 0.002) for x in np.linspace(0.01, 0.2, 20)])
Ls = m._cycle_length(ks)
check(np.all(np.diff(Ls) > 0), "MC2-BX4 (X-5)", "L increases with k_last at a fixed gentle slope (20 rows)")

# MC2-BX5 "all": random keys give distinct, finite lengths (B-13.6, B-14.7; T-23')
for n in (240, 560, 764):
    m = ToyBWR(core_data_path(n), fresh_types="all")
    keys = np.random.default_rng(20261209 + n).random((100, m.n_cand))
    r = m.evaluate_patterns(m.decode(keys))
    L, fl, di = r["L_efpd"], r["L_extrapolated"], r["L_extrap_efpd"]
    cap = (m.n_steps + 2) * m.dE * m.efpd_per_gwdt
    nd = np.unique(L).size
    check(np.all(np.isfinite(L)) and np.all(L >= cap) and fl.all() and np.all(di > 0) and nd >= 90 and m.n_steps == 11,
          "MC2-BX5", f"{n} 'all', 100 random keys: finite, >= {cap:.2f}, all flagged, distance > 0; distinct values {nd}; "
          f"L_efpd min {L.min():.1f} median {np.median(L):.1f} max {L.max():.1f}")

# MC2-BX6 dtype and shape, both entry points (X-8)
m = ToyBWR(core_data_path(240))
k1 = m.reference_keys()
r1 = m.evaluate_patterns(m.decode(k1))
t, E0 = m.cand_type[m.decode(k1)], m.cand_E0[m.decode(k1)]
r2 = m.evaluate_loading(t, E0)
rP = m.evaluate_patterns(m.decode(np.random.default_rng(1).random((3, m.n_cand))))
good = all(r["L_extrapolated"].dtype == np.bool_ and r["L_extrap_efpd"].dtype == np.float64 and r["L_extrapolated"].shape == r["L_efpd"].shape == r["L_extrap_efpd"].shape
           for r in (r1, r2, rP))
check(good and r1["L_efpd"].shape == (1,) and rP["L_efpd"].shape == (3,), "MC2-BX6",
      f"bool and float64, shape (P,) for P = 1 (evaluate_patterns, evaluate_loading) and P = 3")

print("RESULT", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
