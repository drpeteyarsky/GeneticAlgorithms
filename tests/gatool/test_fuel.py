"""Fuel-data tests (technical spec Section 9, test 9a) and the M4.2a part of the validation test (test 1):
the fresh-type selection's errors E13 to E16, E8, the fuel table's E6, E12 (b), (d), (e), E15, and the
interim E17 (cp with a selection, until M4.2b), on toybwr 2.1.0 and on synthetic data.

Rules checked (Section 3.2): R1 descriptor keys, R2 names, R3 descriptor values and sources, R4 the
cross-check, R5 loadings (table on 2.1.0, data file on a model with ``fuel_loadings``), R8 data-file
order and the ``spe.frozen_design`` default, R11 the record in the run file, R15 (no version test).
Run from the repository root:  python3 -m pytest -q tests/gatool/test_fuel.py
"""
import json
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import gatool  # noqa: E402
from gatool import fuel as FUEL  # noqa: E402
from gatool.settings import DEFAULTS, config_hash, resolve, validate  # noqa: E402
from toybwr import ToyBWR  # noqa: E402
from toybwr.model import core_data_path  # noqa: E402

SHORT = {"pop_size": 10, "n_gen": 3, "n_cycles": 2}


@pytest.fixture(scope="module")
def m240():
    """The 240-bundle model (default problem)."""
    return ToyBWR()


def validated(user, model=None):
    """(cfg, error codes, warning codes, errors) of a user configuration after validate."""
    cfg, info = resolve(user)
    e, w, _ = validate(cfg, info, model)
    return cfg, [c for c, _ in e], [c for c, _ in w], e


def test_descriptor_keys_equal_toybwr():
    """R1: DATA_DESCRIPTORS equals toybwr.checks.DESCRIPTOR_KEYS whenever toybwr has the name."""
    import toybwr.checks as TC
    if not hasattr(TC, "DESCRIPTOR_KEYS"):
        pytest.skip("this toybwr has no DESCRIPTOR_KEYS (2.0.0)")
    assert FUEL.DATA_DESCRIPTORS == tuple(TC.DESCRIPTOR_KEYS)


def test_descriptors_read_and_recorded_for_every_fresh_type():
    """R1, R3, R8, R11: with every type fresh, each fresh type has exactly the three descriptors, read from
    the data file, with nulls recorded as missing (never dropped); no cost or curve key is a descriptor;
    the order of the fresh types is the data file's."""
    cfg, errors, _, _ = validated({"fuel": {"fresh_types": "all"}})
    assert not errors, errors
    ft = json.load(open(core_data_path(240)))["fuel_types"]
    fuel = cfg["fuel"]
    assert fuel["fresh"] == list(ft) and len(fuel["fresh"]) == 42
    for t in fuel["fresh"]:
        assert tuple(fuel["descriptors"][t]) == FUEL.DATA_DESCRIPTORS
        for k in FUEL.DATA_DESCRIPTORS:
            want = ft[t][k]
            assert fuel["descriptors"][t][k] == want
            assert fuel["source"]["descriptors"][t][k] == ("missing" if want is None else "data")
    # toybwr 2.2.0 states A's and B's gd2o3_wt_pct (technical [B7] (a), T5); 2.1.0 has them null
    gd = (5.0, 3.75) if "loading_basis" in json.load(open(core_data_path(240))) else (None, None)
    assert fuel["descriptors"]["A"] == {"enrichment_wt_pct": 4.2, "gd2o3_wt_pct": gd[0], "n_gd_rods": 8}
    assert fuel["descriptors"]["B"] == {"enrichment_wt_pct": 3.6, "gd2o3_wt_pct": gd[1], "n_gd_rods": 5}


def test_table_fills_and_cross_checks(m240, file_210):
    """R3, R4: the table fills a null of the data file (source "table"); an equal value passes (12 = 12.0);
    a different value is E12 (b).  The null is A's gd2o3_wt_pct in a 2.1.0-format file (toybwr 2.2.0's
    released files have no null descriptor)."""
    cfg, errors, _, _ = validated({"run": {"data": file_210(240)},
                                   "fuel": {"A": {"gd2o3_wt_pct": 5.0, "n_gd_rods": 8.0}}})
    assert not errors, errors
    assert cfg["fuel"]["descriptors"]["A"]["gd2o3_wt_pct"] == 5.0
    assert cfg["fuel"]["source"]["descriptors"]["A"] == {"enrichment_wt_pct": "data", "gd2o3_wt_pct": "table",
                                                         "n_gd_rods": "data"}
    _, errors, _, e = validated({"fuel": {"A": {"enrichment_wt_pct": 4.3}}}, m240)
    assert errors == ["E12"] and "(b)" in e[0][1] and "4.3" in e[0][1]


@pytest.mark.parametrize("row", [{"n_gd_rods": "eight"}, {"n_gd_rods": True}, {"u235_kg_per_m": -0.1},
                                 {"gd2o3_kg_per_m": float("inf")}, {"u235_kg_per_m": "x"}])
def test_e12e_bad_values(m240, row):
    """R3, R5: a descriptor or loading that is not a number, and a negative or infinite loading, are E12 (e)."""
    _, errors, _, e = validated({"fuel": {"A": row}}, m240)
    assert errors == ["E12"] and "(e)" in e[0][1], e


def test_loadings_from_table_on_210(m240, file_210):
    """R5, R15: a 2.1.0-format data file has no loadings (on toybwr 2.1.0, and on 2.2.0, F-0066), so every
    type of the data file is recorded with missing loadings, except those the table gives; a zero loading
    is allowed."""
    cfg, errors, _, _ = validated({"run": {"data": file_210(240)},
                                   "fuel": {"E45G4": {"u235_kg_per_m": 2.1, "gd2o3_kg_per_m": 0.0}}})
    assert not errors, errors
    loads, src = cfg["fuel"]["loadings"], cfg["fuel"]["source"]["loadings"]
    assert list(loads) == list(m240.data["fuel_types"])          # every type of the data file, file order
    assert loads["E45G4"] == {"u235_kg_per_m": 2.1, "gd2o3_kg_per_m": 0.0}
    assert src["E45G4"] == {"u235_kg_per_m": "table", "gd2o3_kg_per_m": "table"}
    assert loads["A"] == {"u235_kg_per_m": None, "gd2o3_kg_per_m": None}
    assert src["A"] == {"u235_kg_per_m": "missing", "gd2o3_kg_per_m": "missing"}


class _WithLoadings(ToyBWR):
    """A toybwr model that gives loadings from its data file, as toybwr 2.2.0 will (synthetic values)."""

    def fuel_loadings(self, types=None):
        """{type: {loading key: value}} for every type of the data file (values made up for the test)."""
        return {t: {"u235_kg_per_m": 1.7 + 0.01 * i, "gd2o3_kg_per_m": 0.0 if t.endswith("G0") else 0.1 * (i % 5)}
                for i, t in enumerate(sorted(self.data["fuel_types"]))}


class _LoadingsRaise(ToyBWR):
    """A toybwr model whose fuel_loadings raises, as toybwr 2.2.0 does on a data file without loadings."""

    def fuel_loadings(self, types=None):
        """Raise ValueError (toybwr's ToyBWRInputError is a ValueError)."""
        raise ValueError("this data file has no loadings")


def test_loadings_from_data_file_model():
    """R4, R5: with a model that has fuel_loadings, the loadings of every type come from the data file
    (source "data"); a table value equal to it passes, a different one is E12 (b).  A model whose
    fuel_loadings raises gives none (F-0067), and the table fills them."""
    m = _WithLoadings()
    want = m.fuel_loadings()
    cfg, info = resolve({"fuel": {"A": {"u235_kg_per_m": want["A"]["u235_kg_per_m"]}}})
    rec, errors, warns = FUEL.resolve_fuel(cfg, m, m)
    assert not errors and not warns
    assert rec["loadings"] == {t: want[t] for t in m.data["fuel_types"]}
    assert all(v == "data" for s in rec["source"]["loadings"].values() for v in s.values())
    cfg, info = resolve({"fuel": {"A": {"u235_kg_per_m": 9.9}}})
    _, errors, _ = FUEL.resolve_fuel(cfg, m, m)
    assert [c for c, _ in errors] == ["E12"] and "(b)" in errors[0][1]
    m = _LoadingsRaise()
    cfg, info = resolve({"fuel": {"A": {"u235_kg_per_m": 1.98}}})
    rec, errors, _ = FUEL.resolve_fuel(cfg, m, m)
    assert not errors and rec["loadings"]["A"]["u235_kg_per_m"] == 1.98 and rec["loadings"]["B"]["u235_kg_per_m"] is None


@pytest.mark.parametrize("path,text", [(("A", "u235_wt"), "fuel.A.enrichment_wt_pct"),
                                       (("A", "n_gd"), "fuel.A.n_gd_rods"),
                                       (("A", "cost_Musd"), "unknown parameter"),
                                       (("A", "k0"), "unknown parameter"),
                                       (("Z", "n_gd_rods"), "not in the data file")])
def test_e6_fuel_keys(m240, path, text):
    """R1, R2, R4: only the descriptor and loading keys may be given; revision 2's names are refused with
    the new names; a user row for a type not in the data file is E6."""
    _, errors, _, e = validated({"fuel": {path[0]: {path[1]: 1.0}}}, m240)
    assert "E6" in errors and any(text in m for c, m in e if c == "E6"), e


def test_default_rows_of_absent_types_ignored(tmp_path):
    """R4: the default rows A and B are ignored for a data file without A and B (no E6)."""
    d = json.load(open(core_data_path(240)))
    d["fuel_types"] = {"C" if t == "A" else "D" if t == "B" else t: v for t, v in d["fuel_types"].items()}
    for a in d["inventory"]:
        a["type"] = {"A": "C", "B": "D"}.get(a["type"], a["type"])
    p = tmp_path / "cd.json"
    p.write_text(json.dumps(d))
    cfg, errors, _, _ = validated({"run": {"data": str(p)}})
    assert not errors, errors
    assert cfg["fuel"]["fresh"] == ["C", "D"] and cfg["spe"]["frozen_design"] == "C"


@pytest.mark.parametrize("sel,code", [(["E45G4", "Z9"], "E13"), (["E45G4", "E45G4"], "E13"), ("E45G4", "E13"),
                                      (3, "E13"), (["A", 1], "E13"), ([], "E14")])
def test_selection_errors(sel, code):
    """E13 (unknown name, a name twice, not "all" nor a list of names) and E14 (an empty list), found
    before any model is built, with the data file's types in the E13 message."""
    _, errors, _, e = validated({"fuel": {"fresh_types": sel}})
    assert errors == [code], e
    if code == "E13" and isinstance(sel, list) and "Z9" in sel:
        assert "E49G8" in e[0][1]


def test_e16_toybwr_without_selection(monkeypatch):
    """E16: a toybwr whose ToyBWR takes no fresh_types (before 2.1.0); without a selection it is used as
    before."""
    class Old(ToyBWR):
        """ToyBWR with a 2.0.0-style constructor (no fresh_types)."""

        def __init__(self, path=core_data_path(240)):
            """Build the default problem only."""
            super().__init__(path)
    monkeypatch.setattr(FUEL, "_toybwr", lambda: Old)
    _, errors, _, _ = validated({"fuel": {"fresh_types": ["E45G4", "A"]}})
    assert errors == ["E16"]
    _, errors, _, _ = validated({})
    assert errors == []


def test_e8_data_file_and_selection(tmp_path):
    """E8: a data file toybwr cannot load, with or without a selection, gives toybwr's message."""
    p = tmp_path / "bad.json"
    p.write_text("{not json")
    for user in ({"run": {"data": str(p)}}, {"run": {"data": str(p)}, "fuel": {"fresh_types": ["A"]}}):
        _, errors, _, e = validated(user)
        assert errors == ["E8"], e


def test_e15_and_e12d_frozen_design(m240):
    """E15: with spe, a frozen design in the data file but not a fresh type of the problem; E12 (d): not in
    the data file."""
    _, errors, _, _ = validated({"run": {"variant": "cp+spe"}, "spe": {"frozen_design": "E45G4"}}, m240)
    assert errors == ["E15"]
    _, errors, _, e = validated({"run": {"variant": "cp+spe"}, "spe": {"frozen_design": "Z"}}, m240)
    assert errors == ["E12"] and "(d)" in e[0][1]


def test_e17_cp_with_selection():
    """E17 (interim, M4.2a): the CP genome has only the old gene until M4.2b, which is kept to problems
    without a selection."""
    for v in ("cp", "cp+ss+spe"):
        _, errors, _, _ = validated({"run": {"variant": v}, "fuel": {"fresh_types": ["E45G4", "E46G4"]}})
        assert errors == ["E17"], (v, errors)


def test_frozen_design_default_is_first_fresh_type_in_file_order(tmp_path):
    """R8: spe.frozen_design defaults to the first fresh type of the problem in data-file order, which is
    not toybwr's sorted order when the data file lists B before A."""
    d = json.load(open(core_data_path(240)))
    d["fuel_types"] = {"B": d["fuel_types"]["B"], **{t: v for t, v in d["fuel_types"].items() if t != "B"}}
    p = tmp_path / "ba.json"
    p.write_text(json.dumps(d))
    cfg, errors, _, _ = validated({"run": {"data": str(p)}})
    assert not errors, errors
    assert cfg["fuel"]["fresh"] == ["B", "A"] and cfg["spe"]["frozen_design"] == "B"
    cfg, errors, _, _ = validated({"fuel": {"fresh_types": ["E46G4", "E45G2"]}})
    assert not errors and cfg["fuel"]["fresh"] == ["E45G2", "E46G4"] and cfg["spe"]["frozen_design"] == "E45G2"


def test_derived_keys_left_out_of_hash_and_w3(m240):
    """R11 with technical 3.1: the derived [fuel] keys do not enter the configuration hash or W3; a user
    cannot set them (E6)."""
    cfg, errors, warns, _ = validated({"preset": "reference"}, m240)
    assert not errors and "W3" not in warns
    plain = json.loads(json.dumps(cfg))
    for k in FUEL.DERIVED:
        plain["fuel"].pop(k, None)
    assert config_hash(cfg) == config_hash(plain)
    _, errors, _, _ = validated({"fuel": {"fresh": ["A"]}}, m240)
    assert errors == ["E6"]
    assert set(DEFAULTS["fuel"]) == {"fresh_types", "A", "B"}


def test_fuel_record_in_run_file(tmp_path):
    """R11: every run file records the fresh types, descriptors, loadings and sources, and its reported
    design counts fresh bundles per fresh type of the problem (CLI with --fresh-types)."""
    import subprocess
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
    out = tmp_path / "o"
    p = subprocess.run([sys.executable, "-m", "gatool", "run", "--variant", "ref", "--seeds", "0", "--out", str(out),
                        "--fresh-types", "E46G4,E45G2", "--set", "ga.pop_size=6", "--set", "ga.n_gen=1",
                        "--set", "ga.n_cycles=2"], cwd=src, capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    rec = json.loads((out / "run_seed0.json").read_text())
    fuel = rec["config"]["fuel"]
    assert fuel["fresh_types"] == ["E46G4", "E45G2"] and fuel["fresh"] == ["E45G2", "E46G4"]
    assert set(fuel["descriptors"]) == {"E45G2", "E46G4"} and len(fuel["loadings"]) == 42
    assert fuel["source"]["descriptors"]["E45G2"]["n_gd_rods"] == "data"
    assert ".types." in rec["model_version"]
    for d in (rec["reported"], rec["fittest"]):
        assert list(d["n_fresh_by_type"]) == ["E45G2", "E46G4"]
        assert sum(d["n_fresh_by_type"].values()) == d["n_fresh"] and d["valid"]
    assert gatool.__version__
