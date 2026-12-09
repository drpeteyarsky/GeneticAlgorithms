"""Every core and the fuel library (technical spec Section 9, tests 3 and 4; M4.2b).

* Test 3: the 12 valid combinations run the short configuration at the defaults (so ``cp`` with the
  loading gene and its even first draw) on each released core, with valid reported and fittest designs and
  one model identifier per core (``bwr-toy-<MODEL_VERSION>+data.<12 hex>``, different for each core).
* Test 4: the 12 combinations run on a three-type and a four-type synthetic library made from the released
  240-core file (A, B and one or two library types, with the records' loadings and the ``loading_basis``
  block, so toybwr 2.2.0's load checks accept them), every type fresh; each design counts its fresh bundles
  per type, one count for every type, summing to its fresh count.
The test 4 files need records with loadings (toybwr 2.2.0 or later); on an older toybwr test 4 skips.
Run from the repository root:  python3 -m pytest -q tests/gatool/test_cores.py   (about 2 minutes)
"""
import json
import os
import re
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from gatool import fuel as FUEL  # noqa: E402
from gatool.fuel import build_models  # noqa: E402
from gatool.loop import run_seed  # noqa: E402
from gatool.settings import all_combinations, resolve, validate  # noqa: E402
from toybwr.model import core_data_path  # noqa: E402
from toybwr.version import MODEL_VERSION  # noqa: E402

SHORT = {"pop_size": 10, "n_gen": 3, "n_cycles": 2}
COMBOS = [n for n, ok, _ in all_combinations() if ok]


def short_run(variant, **sections):
    """Validate a short configuration of ``variant`` (SPE debut at generation 2; the ss elites within the
    population of 10), run seed 0, and return (cfg, model, run output).  Asserts no validation error."""
    user = {"run": {"variant": variant}, "ga": dict(SHORT)}
    if "spe" in variant:
        user["spe"] = {"debuts": [2]}
    if "ss" in variant:
        user["ss"] = {"top_k_elite": 3, "top_k_final": 3}
    for k, v in sections.items():
        user.setdefault(k, {}).update(v)
    cfg, info = resolve(user)
    errors, _, m = validate(cfg, info)
    assert not errors, (variant, errors)
    m, m0 = build_models(cfg)
    return cfg, m, run_seed(cfg, m, 0, model0=m0)


def designs_ok(out, fresh):
    """Reported and fittest designs valid, with one fresh count per fresh type summing to the fresh count."""
    comp = out["component"]
    for g, _ in (out["reported"], out["fittest"]):
        rep, res = comp.report(g)
        assert rep["valid"], rep["invalid_reasons"]
        assert len(res["n_fresh_by_type"]) == len(fresh) and sum(res["n_fresh_by_type"]) == res["n_fresh"]
    assert comp.fresh == fresh


def test_twelve_valid_combinations():
    """The spec's 12 valid combinations (Table 2)."""
    assert len(COMBOS) == 12


@pytest.mark.parametrize("core", [240, 560, 764])
def test_every_core(core):
    """Test 3: the 12 combinations at the defaults on each released core, with the core's identifier."""
    ids = set()
    for variant in COMBOS:
        cfg, m, out = short_run(variant, run={"core": core})
        assert re.fullmatch(rf"bwr-toy-{re.escape(MODEL_VERSION)}\+data\.[0-9a-f]{{12}}", m.version), m.version
        ids.add(m.version)
        if "cp" in variant.split("+"):
            assert cfg["fuel"]["gene"]["kind"] == "loading"
        designs_ok(out, ["A", "B"])
    assert len(ids) == 1
    other = {c: resolve({"run": {"core": c}}) for c in (240, 560, 764) if c != core}
    for c, (cfg, info) in other.items():
        assert validate(cfg, info)[2].version not in ids          # one identifier per core


def library_file(tmp_path, extra):
    """A synthetic data file: the released 240 file with fuel types A, B and ``extra`` only (records, with
    their loadings and the loading basis, unchanged).  Returns its path, or skips when the released records
    carry no loadings (a toybwr before 2.2.0)."""
    with open(core_data_path(240)) as f:
        d = json.load(f)
    if "loading_basis" not in d:
        pytest.skip("the released data file carries no loadings (toybwr before 2.2.0)")
    d["fuel_types"] = {t: r for t, r in d["fuel_types"].items() if t in ["A", "B"] + extra}
    p = tmp_path / f"lib{2 + len(extra)}.json"
    p.write_text(json.dumps(d))
    return str(p)


@pytest.mark.parametrize("extra", [["E45G4"], ["E43G0", "E47G8"]], ids=["three_types", "four_types"])
def test_fuel_library(tmp_path, extra):
    """Test 4: the 12 combinations on a three- and a four-type library, every type fresh ("all"), one count
    per type; the loading gene's bounds are that library's minimum and maximum."""
    path = library_file(tmp_path, extra)
    types = ["A", "B"] + extra
    with open(path) as f:
        ft = json.load(f)["fuel_types"]
    for variant in COMBOS:
        cfg, m, out = short_run(variant, run={"data": path}, fuel={"fresh_types": "all"})
        assert cfg["fuel"]["fresh"] == types
        if "cp" in variant.split("+"):
            assert cfg["fuel"]["gene"]["bounds"] == [[min(ft[t][k] for t in types), max(ft[t][k] for t in types)]
                                                     for k in FUEL.LOADING_KEYS]
        designs_ok(out, types)
