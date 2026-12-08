"""The CPGA's use of ``ssga.bwr_toy``, as a shim test (T-M4.9-3 draft, adopted in T-M4.9-4, D-0025).

It is a GA-side test: it imports ``ssga`` and so lives under ``tests/``, never under
``toybwr/tests`` (SPEC-TECH-001 9.8: the model-side conftest blocks ``ssga``).

What it checks
    Every name, shape and value that EXT-CPGA-001 (the CPGA thread's report of 2026-12-01 06:02Z,
    answering F-0025) says the CPGA uses, through the shim ``ssga.bwr_toy`` that the CPGA imports:

    * the ToyBWR attributes used directly in ``ssga/cpga.py``, and those used through
      ``ssga/reference_ga.py`` (``Layout``, ``fitness_terms``);
    * the data file ``ssga/data/bwr_toy_data.json`` (the only one the CPGA reads);
    * ``evaluate_loading`` on 2D (P, 60) arrays, P = 1 and P = 75, with repeated (type, exposure)
      pairs and fresh bundles at 0.0, and the eight result keys the CPGA reads;
    * ``kinf_hot`` on 1D (60,) arrays;
    * that the shim's names are the model's own objects, and that the model runs with a released
      identifier of the running version.

    It checks the interface only: no number is compared with the CPGA branch's own results,
    because the CPGA branch ran on v0 and later versions move the numbers (decision #3).

Changes from the draft (SPEC-COMP-M4.9-INTEG 8.2)
    1. No hard-coded version. A GA-side test must pass in every later version (SPEC-TECH-001 10.2),
       so the check is ``ssga.bwr_toy.MODEL_VERSION is toybwr.MODEL_VERSION`` and a released
       identifier of that version (no ``.local``). The "2.0.0" check stays in the run record (S-5).
    2. ``test_cpga_attribute_values`` asserts ``reference_pattern is not None`` before its shape.

Assumptions
    The CPGA calls the model exactly as EXT-CPGA-001 lists. Type indexes are 0 or 1; no NaN is
    passed. Run with ``python -m pytest tests`` from the repository root, with no ``BWR_*``
    variable set (a modified data file would give a ``.local`` identifier).
"""
import os

import numpy as np
import pytest

import ssga.bwr_toy as shim
import toybwr

#: EXT-CPGA-001: the population size the CPGA passes at most.
P_MAX = 75
#: EXT-CPGA-001: result keys of ``evaluate_loading`` that the CPGA reads.
CPGA_RESULT_KEYS = ("E_target", "L_efpd", "pbpr", "sdm", "cost", "keff_rod", "n_lim", "rpf_states")
#: EXT-CPGA-001: attributes read directly in ssga/cpga.py and through ssga/reference_ga.py.
CPGA_ATTRS = ("n_pos", "nodes", "mask", "types", "data", "tp", "reference_pattern", "cand_type", "cand_E0",
              "cand_batch", "cell", "n_cells", "n_cand", "dE", "n_steps", "target_E", "p_assy", "lim")


@pytest.fixture(scope="module")
def m():
    """The model as the CPGA builds it: ``ssga.bwr_toy.ToyBWR()`` with no argument (cpga.py, reference_ga.py)."""
    return shim.ToyBWR()


def _reference(m):
    """Return the reference loading as the CPGA passes it: (type, E0, fresh) of shape (60,)."""
    ref = m.reference_pattern
    return m.cand_type[ref].copy(), m.cand_E0[ref].astype(float), m.cand_batch[ref] == "fresh"


def test_shim_names_are_the_model_objects():
    """SPEC-TECH-001 9.3: the shim re-exports the model's own class, so the CPGA meets the model itself."""
    assert shim.ToyBWR is toybwr.ToyBWR


def test_running_version_and_identifier(m):
    """SPEC-COMP-M4.9-INTEG 8.2 item 1: the shim's version is the model's own object, and the model the
    CPGA builds carries a released identifier of that version (``bwr-toy-<MODEL_VERSION>+data.``, no
    ``.local``). No version literal, so the test holds in every later version (SPEC-TECH-001 10.2)."""
    assert shim.MODEL_VERSION is toybwr.MODEL_VERSION
    assert m.version.startswith(f"bwr-toy-{toybwr.MODEL_VERSION}+data."), m.version
    assert not m.version.endswith(".local"), m.version


def test_cpga_data_file():
    """EXT-CPGA-001 "Data file": ssga/data/bwr_toy_data.json is present, loads, and gives the same
    identifier as the model's own copy (SPEC-TECH-001 9.2: byte-identical copies)."""
    assert shim.DATA_PATH.replace(os.sep, "/").endswith("ssga/data/bwr_toy_data.json")
    assert shim.ToyBWR(shim.DATA_PATH).version == shim.ToyBWR().version


@pytest.mark.parametrize("name", CPGA_ATTRS)
def test_cpga_attributes_present(m, name):
    """EXT-CPGA-001 "Directly in cpga.py" and "Via reference_ga": every attribute the CPGA reads exists."""
    assert hasattr(m, name), name


def test_cpga_attribute_values(m):
    """EXT-CPGA-001: the values the CPGA relies on: 60 positions, labels and costs per type, the batch
    names, lim keys, and an exposure target inside the depletion states (reference_ga.Layout checks it)."""
    assert m.n_pos == 60
    assert m.nodes.shape == (m.n_pos, 2) and int(m.mask.sum()) == m.n_pos
    assert len(m.types) == 2
    for t in m.types:
        assert "label" in m.data["fuel_types"][t]
    assert np.shape(m.tp["cost_Musd"]) == (len(m.types),)
    assert set(np.unique(m.cand_batch)) <= {"fresh", "once", "twice"}
    assert len(m.cand_type) == len(m.cand_E0) == len(m.cand_batch) == m.n_cand
    # 8.2 item 2: check for None first, so a missing pattern fails with this message, not in np.shape
    assert m.reference_pattern is not None
    assert np.shape(m.reference_pattern) == (m.n_pos,)   # candidate index per position
    assert "SDM_min" in m.lim and "bundle_power_limit_MWt" in m.lim
    assert 0 < m.target_E <= m.n_steps * m.dE
    assert np.shape(m.cell) == (m.n_pos,) and int(np.max(m.cell)) < m.n_cells


def _check_result(r, P, m):
    """Assert the CPGA's eight keys are present, carry the batch axis P, and are finite."""
    for k in CPGA_RESULT_KEYS:
        assert k in r, k
    assert r["E_target"].shape == (P, m.n_pos)
    assert r["rpf_states"].shape == (P, m.n_steps + 1, m.n_pos)
    assert r["keff_rod"].shape == (P, m.n_steps + 1)
    for k in ("L_efpd", "pbpr", "sdm", "cost"):
        assert np.shape(r[k]) == (P,), k
        assert np.all(np.isfinite(r[k])), k
    nl = r["n_lim"]
    assert int(nl) == nl and 1 <= int(nl) <= m.n_steps + 1   # reference_ga slices [:, :n_lim]


def test_evaluate_loading_one_loading_as_1_by_60(m):
    """EXT-CPGA-001: one loading is passed as (1, 60), never 1D (cpga.CLayout, the reference state)."""
    t, e, fr = _reference(m)
    r = m.evaluate_loading(t[None], e[None], fresh=fr[None])
    _check_result(r, 1, m)


def test_evaluate_loading_population_with_repeats(m):
    """EXT-CPGA-001: (P, 60) with P = 75, repeated (type, exposure) pairs and many fresh at 0.0, type
    indexes 0 or 1 only; the model must not reject repeated values."""
    rng = np.random.default_rng(49311)
    t0, e0, fr0 = _reference(m)
    T = np.tile(t0, (P_MAX, 1))
    E = np.tile(e0, (P_MAX, 1))
    FR = np.tile(fr0, (P_MAX, 1))
    # Make about a third of each loading fresh: type 0 or 1, exposure exactly 0.0 (repeated pairs).
    newf = rng.random((P_MAX, m.n_pos)) < 0.33
    T = np.where(newf, rng.integers(0, 2, (P_MAX, m.n_pos)), T)
    E = np.where(newf, 0.0, E)
    FR = FR | newf
    assert set(np.unique(T)) <= {0, 1} and not np.isnan(E).any()
    r = m.evaluate_loading(T, E, fresh=FR)
    _check_result(r, P_MAX, m)


def test_kinf_hot_accepts_1d(m):
    """EXT-CPGA-001: kinf_hot is called once with 1D (60,) types and EOC exposures; no check may reject it."""
    t, e, fr = _reference(m)
    eoc = m.evaluate_loading(t[None], e[None], fresh=fr[None])["E_target"][0]
    k = m.kinf_hot(t, eoc)
    assert np.shape(k) == (m.n_pos,) and np.all(np.isfinite(k))


def test_reference_ga_and_cpga_build_on_the_shim(m):
    """EXT-CPGA-001 "Via reference_ga": Layout and fitness_terms run on the model, and the CPGA's own
    layout (cpga.CLayout, which calls evaluate_loading (1, 60) and kinf_hot (60,)) builds."""
    from ssga import cpga as C
    from ssga import reference_ga as R
    lay = R.Layout(m)
    assert lay.m is m
    t, e, fr = _reference(m)
    terms = R.fitness_terms(m, m.evaluate_loading(t[None], e[None], fresh=fr[None]))
    assert np.all(np.isfinite(terms["F"]))
    cl = C.CLayout(m)
    assert cl.ref_kinf.shape == (m.n_pos,)
