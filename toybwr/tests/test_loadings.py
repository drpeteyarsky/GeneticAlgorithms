"""Assembly loadings of every fuel type (release 2.2.0; SPEC-COMP-MC02-LOADINGS).

Test hooks LD-1 to LD-6, LD-8 and LD-9 of SPEC-COMP-MC02-LOADINGS section 8, model side (B-14.1 to
B-14.6, B-9.12): the keys and the basis block in the three shipped files, their values against the
formulas, A and B's Gd2O3 content, the load-time rules E-L19 and E-L20, a 2.1.0 file, and the method
``ToyBWR.fuel_loadings`` with E-E13 and E-E14. LD-7 is T-15 in ``test_fuel_library.py``; LD-10 is the
regression lock (proof 1 of T-MC02-3, then the lock against the 2.2.0 baseline); LD-11 was checked once
(proof 1); LD-12 is ``tests/test_bwr_toy_data_copies.py``; LD-13 is in
``tests/test_bwr_toy_loadings.py``.

Literals: the A and E45G4 values are those of SPEC-COMP-MC02-LOADINGS 3.2; the recomputed values in the
E-L20 messages and ``DATA_2_1_0_240`` are printed by CALC-020 (``build/calcs/CALC-020-assembly-
loadings.ipynb``, version 1) and by the 2.1.0 ``RELEASED_DATA_SHA256``.

Assumptions: the shipped data files are those of 2.2.0; one BLAS thread (``conftest.py``).
"""
import copy
import json
import os

import pytest

import toybwr
from toybwr import checks
from toybwr.tests.test_fuel_library import AB_2_0_0, LIB_NAMES

DATA_DIR = os.path.dirname(toybwr.DATA_PATH)
FILES = {240: "bwr_toy_data.json", 560: "bwr_toy_data_560.json", 764: "bwr_toy_data_764.json"}
NAMES = ["A", "B"] + LIB_NAMES
BASIS = {"active_height_m": 3.81, "n_fuel_rods": 92}
#: SPEC-COMP-MC02-LOADINGS 3.2 table (U-235, Gd2O3; kg/m).
SPEC_VALUES = {"A": (1.984252, 0.245299), "B": (1.700787, 0.11349), "E45G0": (2.125984, 0.0),
               "E45G4": (2.125984, 0.291294), "E49G8": (2.314961, 0.607922)}
#: The canonical data hash of the 240 file at 2.1.0 (the 2.1.0 ``RELEASED_DATA_SHA256`` value).
DATA_2_1_0_240 = "2516412fdf2489f02c4c91f1e826191acad938f121d356a197ad4b231a9f523e"
F = "bwr_toy_data.json: "
METHOD_CTX = "ToyBWR.fuel_loadings(types) [bwr_toy_data.json]: "


def _load(n):
    """The parsed shipped data file of core ``n``."""
    with open(os.path.join(DATA_DIR, FILES[n]), encoding="utf-8") as f:
        return json.load(f)


def _edited(tmp_path, edit, n=240):
    """Path of a copy of core ``n``'s file with ``edit(data)`` applied (same base name)."""
    d = copy.deepcopy(_load(n))
    edit(d)
    p = os.path.join(str(tmp_path), FILES[n])
    with open(p, "w", encoding="utf-8") as f:
        json.dump(d, f, indent=1)
    return p


def _to_2_1_0(d):
    """Turn 2.2.0 file content into the 2.1.0 content: no basis, no loadings, A and B wt% null."""
    del d["loading_basis"]
    for rec in d["fuel_types"].values():
        for k in checks.LOADING_KEYS:
            del rec[k]
    d["fuel_types"]["A"]["gd2o3_wt_pct"] = d["fuel_types"]["B"]["gd2o3_wt_pct"] = None


def _set(path, value):
    """An edit that sets ``d[path[0]][path[1]]...`` to ``value``."""
    def edit(d):
        obj = d
        for k in path[:-1]:
            obj = obj[k]
        obj[path[-1]] = value
    return edit


def _drop(path):
    """An edit that deletes ``d[path[0]]...[path[-1]]``."""
    def edit(d):
        obj = d
        for k in path[:-1]:
            obj = obj[k]
        del obj[path[-1]]
    return edit


def _strip_described(d):
    """Make A a type without descriptor keys and without the ``library`` key."""
    for k in ("library",) + checks.DESCRIPTOR_KEYS:
        del d["fuel_types"]["A"][k]


# ================================================================ LD-1 to LD-3: the shipped files

@pytest.mark.parametrize("n", sorted(FILES))
def test_ld1_keys_and_block_present(n):
    """LD-1 (B-14.1): every type has both loadings, floats >= 0 with at most 6 decimals; the block is
    ``{"active_height_m": 3.81, "n_fuel_rods": 92}``, right after ``fuel_types``."""
    d = _load(n)
    assert list(d["fuel_types"]) == NAMES
    for t, rec in d["fuel_types"].items():
        for k in checks.LOADING_KEYS:
            v = rec[k]
            assert isinstance(v, float) and v >= 0 and round(v, 6) == v, (t, k)
    assert d["loading_basis"] == BASIS
    keys = list(d)
    assert keys[keys.index("fuel_types") + 1] == "loading_basis"


@pytest.mark.parametrize("n", sorted(FILES))
def test_ld2_values_follow_the_formulas(n):
    """LD-2 (B-14.1): each stored value equals ``round(loadings_from_descriptors(...), 6)``; the spec's
    table values hold."""
    d = _load(n)
    mass = d["cycle"]["assembly_mass_tHM"]
    for t, rec in d["fuel_types"].items():
        want = checks.loadings_from_descriptors(rec["enrichment_wt_pct"], rec["gd2o3_wt_pct"], rec["n_gd_rods"],
                                                mass, BASIS["active_height_m"], BASIS["n_fuel_rods"])
        assert (rec["u235_kg_per_m"], rec["gd2o3_kg_per_m"]) == tuple(round(x, 6) for x in want), t
    for t, want in SPEC_VALUES.items():
        assert (d["fuel_types"][t]["u235_kg_per_m"], d["fuel_types"][t]["gd2o3_kg_per_m"]) == want, t


@pytest.mark.parametrize("n", sorted(FILES))
def test_ld3_a_and_b_state_their_gd2o3(n):
    """LD-3 (B-14.2; decision #32): A 5.0 wt% with 8 rods, B 3.75 wt% with 5 rods; labels, curves and
    costs equal the 2.0.0 literals."""
    ft = _load(n)["fuel_types"]
    assert (ft["A"]["gd2o3_wt_pct"], ft["A"]["n_gd_rods"]) == (5.0, 8)
    assert (ft["B"]["gd2o3_wt_pct"], ft["B"]["n_gd_rods"]) == (3.75, 5)
    for t, want in AB_2_0_0.items():
        assert {k: ft[t][k] for k in want} == want


def test_ld2_formula_hand_check():
    """LD-2: ``loadings_from_descriptors`` gives the spec's A values unrounded within the rounding
    half-unit, and 0 Gd2O3 for a type without Gd."""
    u, g = checks.loadings_from_descriptors(4.2, 5.0, 8, 0.18, 3.81, 92)
    assert abs(u - 1.984252) <= 5e-7 and abs(g - 0.245299) <= 5e-7
    assert checks.loadings_from_descriptors(4.5, 0, 0, 0.18, 3.81, 92)[1] == 0.0


# ================================================================ LD-4, LD-5: E-L19 and E-L20

E_L19_CASES = [
    ("1 not an object", _set(["loading_basis"], []), "loading_basis must be an object; got list"),
    ("2 missing height", _drop(["loading_basis", "active_height_m"]), "missing key 'loading_basis.active_height_m'"),
    ("2 missing rods", _drop(["loading_basis", "n_fuel_rods"]), "missing key 'loading_basis.n_fuel_rods'"),
    ("3 height 0", _set(["loading_basis", "active_height_m"], 0),
     "loading_basis.active_height_m must be a number > 0; got 0"),
    ("3 height true", _set(["loading_basis", "active_height_m"], True),
     "loading_basis.active_height_m must be a number > 0; got true"),
    ("3 rods 92.5", _set(["loading_basis", "n_fuel_rods"], 92.5),
     "loading_basis.n_fuel_rods must be an integer > 0; got 92.5"),
    ("3 rods 0", _set(["loading_basis", "n_fuel_rods"], 0), "loading_basis.n_fuel_rods must be an integer > 0; got 0"),
    ("4a no block", _drop(["loading_basis"]),
     "fuel_types.A has u235_kg_per_m but the file has no loading_basis; add the block or remove the loadings"),
    ("4b missing loading", _drop(["fuel_types", "A", "gd2o3_kg_per_m"]),
     "missing key 'fuel_types.A.gd2o3_kg_per_m' (the file has loading_basis, so every fuel type has both loadings)"),
    ("4c not described", _strip_described,
     "fuel_types.A has no enrichment_wt_pct, gd2o3_wt_pct or n_gd_rods; a file with loading_basis describes "
     "every fuel type"),
    ("4d wt% null", _set(["fuel_types", "A", "gd2o3_wt_pct"], None),
     "fuel_types.A has gd2o3_wt_pct null, so its Gd2O3 loading cannot be checked; a file with loading_basis "
     "states gd2o3_wt_pct"),
    ("4e more Gd rods than rods", _set(["loading_basis", "n_fuel_rods"], 10),
     "fuel_types.E42G2 has n_gd_rods 12, more than loading_basis.n_fuel_rods 10"),
    ("4f null", _set(["fuel_types", "A", "u235_kg_per_m"], None),
     "fuel_types.A.u235_kg_per_m must be a number >= 0; got null"),
    ("4f negative", _set(["fuel_types", "B", "gd2o3_kg_per_m"], -0.1),
     "fuel_types.B.gd2o3_kg_per_m must be a number >= 0; got -0.1"),
    ("4f string", _set(["fuel_types", "A", "gd2o3_kg_per_m"], "0.245299"),
     "fuel_types.A.gd2o3_kg_per_m must be a number >= 0; got '0.245299'"),
]


@pytest.mark.parametrize("case, edit, msg", E_L19_CASES, ids=[c[0] for c in E_L19_CASES])
def test_ld4_e_l19(tmp_path, case, edit, msg):
    """LD-4 (B-14.3, B-13.8): each E-L19 message of SPEC-COMP-MC02-LOADINGS 3.4, exactly; a
    ``ToyBWRInputError``, so a ``ValueError``."""
    with pytest.raises(toybwr.ToyBWRInputError) as e:
        toybwr.ToyBWR(_edited(tmp_path, edit))
    assert isinstance(e.value, ValueError)
    assert str(e.value) == F + msg


def test_ld4_e_l19_a_on_a_2_1_0_file(tmp_path):
    """LD-4 (a): a 2.1.0 file (no block) with one loading key added fails (a), naming that key."""
    def edit(d):
        _to_2_1_0(d)
        d["fuel_types"]["E45G4"]["gd2o3_kg_per_m"] = 0.291294
    with pytest.raises(toybwr.ToyBWRInputError) as e:
        toybwr.ToyBWR(_edited(tmp_path, edit))
    assert str(e.value) == F + ("fuel_types.E45G4 has gd2o3_kg_per_m but the file has no loading_basis; add the "
                                "block or remove the loadings")


def _tol(key, t, got, e, w, n, want):
    """The E-L20 message of 3.4."""
    return (F + f"fuel_types.{t}.{key} is {got}, but enrichment_wt_pct {e}, gd2o3_wt_pct {w}, n_gd_rods {n} and "
            f"loading_basis give {want} (tolerance 1e-06 kg/m)")


E_L20_CASES = [
    ("enrichment +0.001", _set(["fuel_types", "A", "enrichment_wt_pct"], 4.201),
     _tol("u235_kg_per_m", "A", 1.984252, 4.201, 5.0, 8, 1.984724)),
    ("wt% +0.001 on B", _set(["fuel_types", "B", "gd2o3_wt_pct"], 3.751),
     _tol("gd2o3_kg_per_m", "B", 0.11349, 3.6, 3.751, 5, 0.113521)),
    ("one Gd rod fewer", _set(["fuel_types", "E45G4", "n_gd_rods"], 11),
     _tol("gd2o3_kg_per_m", "E45G4", 0.291294, 4.5, 4, 11, 0.26702)),
    ("height +1 mm", _set(["loading_basis", "active_height_m"], 3.811),
     _tol("u235_kg_per_m", "A", 1.984252, 4.2, 5.0, 8, 1.983731)),
    ("stored value off", _set(["fuel_types", "A", "gd2o3_kg_per_m"], 0.24531),
     _tol("gd2o3_kg_per_m", "A", 0.24531, 4.2, 5.0, 8, 0.245299)),
]


@pytest.mark.parametrize("case, edit, msg", E_L20_CASES, ids=[c[0] for c in E_L20_CASES])
def test_ld5_e_l20(tmp_path, case, edit, msg):
    """LD-5 (B-14.3): a changed enrichment, Gd2O3 wt%, Gd rod count or active height, or a stored value
    off by 1e-6 or more, fails E-L20 with the exact message."""
    with pytest.raises(toybwr.ToyBWRInputError) as e:
        toybwr.ToyBWR(_edited(tmp_path, edit))
    assert str(e.value) == msg


@pytest.mark.parametrize("delta", [4e-7, -4e-7])
def test_ld5_values_moved_by_4e_7_pass(tmp_path, delta):
    """LD-5: every stored loading moved by 4e-7 kg/m still passes (within the 1e-6 tolerance)."""
    def edit(d):
        for rec in d["fuel_types"].values():
            for k in checks.LOADING_KEYS:
                rec[k] = abs(rec[k] + delta)
    m = toybwr.ToyBWR(_edited(tmp_path, edit))
    assert len(m.fuel_loadings()) == 42


# ================================================================ LD-6: a 2.1.0 file

def test_ld6_2_1_0_file_loads_without_loadings(tmp_path):
    """LD-6 (B-14.4, B-9.12): the 240 file of 2.1.0 loads; its identifier ends ``.local``; asking it for
    loadings raises E-E14, after E-E13."""
    m = toybwr.ToyBWR(_edited(tmp_path, _to_2_1_0))
    assert m.data_sha256 == DATA_2_1_0_240
    assert m.version.endswith(".local") and m.types == ["A", "B"]
    e14 = METHOD_CTX + ("the data file has no assembly loadings (no loading_basis); data files before 2.2.0 "
                        "have none")
    for types in (None, ["A"], []):
        with pytest.raises(toybwr.ToyBWRInputError) as e:
            m.fuel_loadings(types)
        assert str(e.value) == e14
    with pytest.raises(toybwr.ToyBWRInputError) as e:
        m.fuel_loadings("A")
    assert "write ['A']" in str(e.value)


# ================================================================ LD-8, LD-9: fuel_loadings

@pytest.mark.parametrize("sel", [None, ["E45G4"]])
def test_ld8_all_types_whatever_the_choice(sel):
    """LD-8 (B-14.5): ``types=None`` gives all 42 names, sorted, on the default problem and on a choice;
    values are Python floats equal to the file."""
    m = toybwr.ToyBWR(fresh_types=sel)
    out = m.fuel_loadings()
    ft = _load(240)["fuel_types"]
    assert list(out) == sorted(NAMES)
    for t, v in out.items():
        assert list(v) == list(checks.LOADING_KEYS)
        assert all(type(x) is float for x in v.values())
        assert v == {k: ft[t][k] for k in checks.LOADING_KEYS}


def test_ld8_lists_duplicates_and_copies():
    """LD-8: a list or tuple gives those names, sorted; duplicates one entry; ``[]`` gives ``{}``; the
    result is a new dict each call, so changing it changes nothing."""
    m = toybwr.ToyBWR()
    assert list(m.fuel_loadings(["E45G4", "A"])) == ["A", "E45G4"]
    assert list(m.fuel_loadings(("B",))) == ["B"]
    assert list(m.fuel_loadings(["A", "A"])) == ["A"]
    assert m.fuel_loadings([]) == {}
    first = m.fuel_loadings(["A"])
    first["A"]["u235_kg_per_m"] = -1.0
    first["Z"] = {}
    assert m.fuel_loadings(["A"]) == {"A": {"u235_kg_per_m": 1.984252, "gd2o3_kg_per_m": 0.245299}}
    assert m.data["fuel_types"]["A"]["u235_kg_per_m"] == 1.984252


E_E13_CASES = [
    ("str", "E45G4", "types must be None or a list of fuel-type names; got the str 'E45G4' (write ['E45G4'])"),
    ("int", 3, "types must be None or a list of fuel-type names; got int"),
    ("set", {"A"}, "types must be None or a list of fuel-type names; got set"),
    ("non-str element", [3], "types[0] must be a fuel-type name (str); got 3"),
    ("unknown name", ["A", "E45G9"],
     "types[1] 'E45G9' is not a fuel type of this data file (defined: " + ", ".join(sorted(NAMES)) + ")"),
]


@pytest.mark.parametrize("case, types, msg", E_E13_CASES, ids=[c[0] for c in E_E13_CASES])
def test_ld9_e_e13(case, types, msg):
    """LD-9 (B-14.5): E-E13 messages exactly; a ``ToyBWRInputError`` (a ``ValueError``)."""
    with pytest.raises(toybwr.ToyBWRInputError) as e:
        toybwr.ToyBWR().fuel_loadings(types)
    assert isinstance(e.value, ValueError)
    assert str(e.value) == METHOD_CTX + msg
