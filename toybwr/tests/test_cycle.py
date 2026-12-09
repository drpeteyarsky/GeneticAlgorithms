"""Cycle model checks through ``toybwr`` (SPEC-TECH-001 10.1 ``test_cycle.py``; test plan M4 TP-02,
TP-07 to TP-11, TP-14, TP-15, TP-24, TP-35, TP-39, TP-43).

Covers the critical search, depletion, cycle length, thermal limit, SDM, rod symmetry, the encoding,
the result keys and shapes, and determinism. Values are locked by the regression lock (TP-01); these
tests check relations that must hold for any loading. Each test names the B-item or TP row it checks.

Assumptions
    The relations come from the public docstrings of ``ToyBWR`` (``evaluate_loading`` lists the keys)
    and the data-file fields. 1.0.0 items (1D input, F-0022 A, at M4.3; diagnostic keys at M4.4) are
    checked when the model has them and skipped, naming the milestone, until then.
"""
import os

import numpy as np
import pytest

import toybwr

DATA_DIR = os.path.dirname(toybwr.DATA_PATH)
FILES = {240: "bwr_toy_data.json", 560: "bwr_toy_data_560.json", 764: "bwr_toy_data_764.json"}
#: (n_cand, n_pos) per core (B-4.1, TP-24).
SIZES = {240: (78, 60), 560: (182, 140), 764: (247, 191)}
#: Result keys of ``evaluate_loading`` (its docstring; SPEC-TECH-001 3.4), as on v0.
V0_KEYS = {"keff", "keff_rod", "rod_x", "L_efpd", "shortfall", "pbpr", "rpf_max", "sdm", "R", "k_stuck",
           "cost", "n_fresh", "violations", "cv", "p_haling", "rpf_boc", "rpf_states", "n_lim",
           "E_states", "E_target"}


def _model(n=240):
    """A fresh model of the core with ``n`` assemblies, from ``toybwr/data/``."""
    return toybwr.ToyBWR(os.path.join(DATA_DIR, FILES[n]))


@pytest.fixture(scope="module")
def m240():
    """One 240-core model, shared by read-only tests."""
    return _model(240)


@pytest.fixture(scope="module")
def batch(m240):
    """Reference loading plus 7 random loadings on the 240 core, and their results."""
    pat = np.vstack([m240.reference_pattern[None, :], m240.decode(np.random.default_rng(21).random((7, m240.n_cand)))])
    return pat, m240.evaluate_patterns(pat)


# --------------------------------------------------------------- data and encoding

def test_default_model_is_240_core():
    """B-1.1, TP-06: ``ToyBWR()`` with no argument loads the 240-assembly file of ``toybwr/data/``."""
    m = toybwr.ToyBWR()
    assert (m.n_cand, m.n_pos) == SIZES[240] and 4 * m.n_pos == 240


@pytest.mark.parametrize("n", [240, 560, 764])
@pytest.mark.parametrize("P", [1, 21, 75])
def test_decode_shapes_and_distinct_candidates(n, P):
    """B-1.2, B-4.1, TP-07, TP-24: a (P x n_cand) key array decodes to (P x n_pos) candidate ids, each
    loading holding distinct ids in [0, n_cand); 4 n_pos is the core size."""
    m = _model(n) if n != 240 else toybwr.ToyBWR()
    n_cand, n_pos = SIZES[n]
    assert (m.n_cand, m.n_pos) == (n_cand, n_pos) and 4 * n_pos == n
    pat = m.decode(np.random.default_rng(P).random((P, n_cand)))
    assert pat.shape == (P, n_pos)
    assert pat.min() >= 0 and pat.max() < n_cand
    assert all(len(np.unique(row)) == n_pos for row in pat)


def test_encode_decode_round_trip(m240):
    """B-1.2: ``encode`` gives keys that decode to the same loading; ``reference_keys`` decodes to the
    reference loading."""
    pat = m240.decode(np.random.default_rng(3).random((1, m240.n_cand)))[0]
    assert np.array_equal(m240.decode(m240.encode(pat)[None, :])[0], pat)
    assert np.array_equal(m240.decode(m240.reference_keys()[None, :])[0], m240.reference_pattern)


def test_keys_outside_unit_interval_accepted_in_python(m240):
    """B-9.11, TP-39: Python calls accept keys slightly outside [0, 1] (the command line keeps its rule)."""
    keys = np.random.default_rng(4).random((2, m240.n_cand))
    keys[0, 0], keys[1, 1] = -0.01, 1.01
    r = m240.evaluate_patterns(m240.decode(keys))
    assert r["L_efpd"].shape == (2,)


# --------------------------------------------------------------- result keys and shapes

def test_result_keys_and_shapes(m240, batch):
    """B-1.4, B-1.5, B-6.1 to B-6.3, TP-09, TP-10: every v0 key is present, one entry per loading, with
    the shapes of the ``evaluate_loading`` docstring."""
    pat, r = batch
    P, S1, n = len(pat), m240.n_steps + 1, m240.n_pos
    assert V0_KEYS <= set(r)
    shapes = {"keff": (P, S1), "keff_rod": (P, S1), "rod_x": (P, S1), "p_haling": (P, n), "rpf_boc": (P, n),
              "rpf_states": (P, S1, n), "E_states": (P, S1, n), "E_target": (P, n), "violations": (P, 2)}
    for k, s in shapes.items():
        assert np.shape(r[k]) == s, k
    for k in ("L_efpd", "shortfall", "pbpr", "rpf_max", "sdm", "R", "k_stuck", "cost", "n_fresh", "cv"):
        assert np.shape(r[k]) == (P,), k


def test_cycle_relations(m240, batch):
    """TP-02, TP-10 (critical search, depletion, cycle length, thermal limit, SDM):

    * each rodded power shape has mean 1, and each depletion step adds dE to the core-average exposure;
    * ``n_lim`` is the number of states up to and including the first at or past the target exposure;
    * ``rpf_max`` is the largest rodded peak over those states; ``pbpr`` = ``rpf_max`` x assembly power
      / bundle power limit (9.0 MWt); the power violation is max(0, pbpr - 1);
    * ``sdm`` = 1 - ``k_stuck`` - ``R``; the SDM violation is max(0, SDM_min - sdm) / SDM_min;
      ``cv`` is the sum of the two violations;
    * ``shortfall`` = max(0, target EFPD - ``L_efpd``);
    * the rods only lower k-eff (``keff_rod`` <= ``keff``), and ``rod_x`` is never negative.
    """
    pat, r = batch
    d = m240.data
    cy, lim = d["cycle"], d["limits"]
    assert lim["bundle_power_limit_MWt"] == 9.0
    target_E = cy["target_EFPD"] * cy["assembly_power_MWt"] / (1000.0 * cy["assembly_mass_tHM"])
    assert np.allclose(r["rpf_states"].mean(axis=2), 1.0, atol=1e-12)
    gain = r["E_states"].mean(axis=2) - r["E_states"][:, :1].mean(axis=2)
    assert np.allclose(gain, np.arange(m240.n_steps + 1) * cy["dE_step_GWd_t"], atol=1e-9)
    first = int(np.argmax(np.arange(m240.n_steps + 1) * cy["dE_step_GWd_t"] >= target_E - 1e-9))
    assert int(r["n_lim"]) == first + 1
    n_lim = int(r["n_lim"])
    assert np.array_equal(r["rpf_max"], r["rpf_states"][:, :n_lim].max(axis=(1, 2)))
    assert np.allclose(r["pbpr"], r["rpf_max"] * cy["assembly_power_MWt"] / 9.0, rtol=1e-14)
    assert np.allclose(r["violations"][:, 0], np.maximum(0.0, r["pbpr"] - 1.0), atol=1e-14)
    assert np.allclose(r["sdm"], 1.0 - r["k_stuck"] - r["R"], atol=1e-14)
    assert np.allclose(r["violations"][:, 1], np.maximum(0.0, lim["SDM_min"] - r["sdm"]) / lim["SDM_min"], atol=1e-12)
    assert np.array_equal(r["cv"], r["violations"].sum(axis=1))
    assert np.allclose(r["shortfall"], np.maximum(0.0, cy["target_EFPD"] - r["L_efpd"]), atol=1e-9)
    assert np.all(r["keff_rod"] <= r["keff"] + 1e-12) and np.all(r["rod_x"] >= 0)


def test_critical_search_holds_k_crit_for_reference(m240, batch):
    """TP-02 (critical search): for the reference loading, every rodded state is held at k_crit within
    the search tolerance."""
    _, r = batch
    rodded = r["rod_x"][0] > 0
    assert rodded.any()
    tol = m240.ctl["search_tol_dk"]
    assert np.all(np.abs(r["keff_rod"][0, rodded] - m240.ctl["k_crit"]) <= tol + 1e-12)


def test_rods_off_gives_no_rods():
    """TP-02: with control disabled the rodded results equal the all-rods-out ones."""
    m = _model()
    m.ctl["enabled"] = False
    r = m.evaluate_patterns(m.reference_pattern[None, :])
    assert np.all(r["rod_x"] == 0) and np.array_equal(r["keff_rod"], r["keff"])


def test_rod_insertion_is_octant_symmetric(m240):
    """TP-02 (symmetry): a node and its mirror image across the core diagonal always get the same rod
    fraction, in both control modes."""
    nodes = [tuple(x) for x in m240.nodes]
    where = {n: i for i, n in enumerate(nodes)}
    pairs = [(i, where[(b, a)]) for i, (a, b) in enumerate(nodes) if (b, a) in where]
    rng = np.random.default_rng(5)
    for mode in ("ceiling", "sequence"):
        m = _model()
        m.ctl["mode"] = mode
        rank = rng.random((3, m.n_groups)) if mode == "ceiling" else np.argsort(rng.random((3, m.n_groups)), axis=1)
        f = m.rod_fraction(np.array([0.3, 2.5, 6.0]), rank)
        for i, j in pairs:
            assert np.array_equal(f[:, i], f[:, j])


# --------------------------------------------------------------- loading forms and costs

def test_evaluate_loading_equals_evaluate_patterns(m240, batch):
    """B-1.3, TP-08: ``evaluate_loading`` with the candidates' fuel types and exposures, and their
    fresh mask, gives the same results as ``evaluate_patterns``, bit for bit."""
    pat, r = batch
    r2 = m240.evaluate_loading(m240.cand_type[pat], m240.cand_E0[pat], fresh=m240.cand_fresh[pat])
    for k in V0_KEYS:
        assert np.asarray(r[k]).tobytes() == np.asarray(r2[k]).tobytes(), k


def test_no_fresh_mask_means_no_cost(m240, batch):
    """B-1.6, TP-11: without a ``fresh`` mask, ``cost`` and ``n_fresh`` are zero for every loading."""
    pat, _ = batch
    r = m240.evaluate_loading(m240.cand_type[pat], m240.cand_E0[pat])
    assert np.all(r["cost"] == 0) and np.all(r["n_fresh"] == 0)


def test_one_dimensional_input_is_a_batch_of_one(m240):
    """B-1.10, B-12.11, TP-14 (F-0022 A, from M4.3): 1D keys, candidate ids, fuel types and exposures
    each give a leading dimension of 1."""
    if not hasattr(toybwr, "ToyBWRInputError"):
        pytest.skip("1D input (F-0022 A) arrives with toybwr/checks.py at M4.3 (SPEC-TECH-001 9.3 item 3)")
    keys = m240.reference_keys()
    pat = m240.decode(keys)
    assert np.shape(pat) == (1, m240.n_pos)
    r = m240.evaluate_patterns(m240.reference_pattern)
    assert r["L_efpd"].shape == (1,)
    r = m240.evaluate_loading(m240.cand_type[m240.reference_pattern], m240.cand_E0[m240.reference_pattern])
    assert r["L_efpd"].shape == (1,)


DIAG_SKIP = ("the diagnostic keys n_solve_unconverged and search_converged are 1.0.0 items "
             "(SPEC-TECH-001 3.4) that arrive at M4.4")
#: The loadings of SPEC-TECH-001 7.1 (the lock's cases): core, loading seed, random loadings.
LOCK_LOADINGS = ((240, 1240, 20), (560, 1560, 10), (764, 1764, 10))
#: The control variants of 7.1 on the 240 core.
LOCK_CTL = (("mode", "sequence"), ("rank_by", "power"), ("rank_by", "kinf"), ("enabled", False), ("pc", False))


def _diag(r):
    """Skip (naming M4.4) when the result has no diagnostic keys; else return them as arrays."""
    if "n_solve_unconverged" not in r:
        pytest.skip(DIAG_SKIP)
    return r["n_solve_unconverged"], r["search_converged"]


def test_diagnostic_keys_when_present(batch):
    """B-6.5, B-10.5, TP-35 (from 1.0.0): the diagnostic keys report no unconverged solve or search on
    ordinary loadings."""
    _, r = batch
    n, sc = _diag(r)
    assert np.all(np.asarray(n) == 0)
    assert np.all(np.asarray(sc))


def test_diagnostic_dtypes_and_shapes(m240, batch):
    """3.4, SPEC-COMP-M4.4-STAMP 5: ``n_solve_unconverged`` is int64 of shape (P,); ``search_converged``
    is bool of shape (P, S+1), S+1 = ``cycle.n_steps`` + 1 states (the shape of ``keff``)."""
    pat, r = batch
    n, sc = _diag(r)
    assert isinstance(n, np.ndarray) and n.dtype == np.int64 and n.shape == (len(pat),)
    assert isinstance(sc, np.ndarray) and sc.dtype == np.bool_ and sc.shape == r["keff"].shape
    assert sc.shape == (len(pat), m240.data["cycle"]["n_steps"] + 1)


@pytest.mark.parametrize("size, seed, n_rand", LOCK_LOADINGS)
def test_diagnostics_on_lock_loadings(size, seed, n_rand):
    """SPEC-COMP-M4.4-STAMP 9 item 4: on the 7.1 loadings of each core (reference pattern, then the
    lock's random loadings), ``n_solve_unconverged`` is all 0 and ``search_converged`` all True. The
    counts are printed for the record."""
    m = _model(size)
    pat = np.vstack([m.reference_pattern[None], m.decode(np.random.default_rng(seed).random((n_rand, m.n_cand)))])
    n, sc = _diag(m.evaluate_patterns(pat))
    print(f"c{size}: n_solve_unconverged sum {int(np.sum(n))}; search_converged False {int(np.sum(~sc))}")
    assert np.all(n == 0) and np.all(sc)


SOLVER_TABLE_SKIP = ("the solver table toybwr.model._SOLVERS arrives with the seam at M4.4 "
                     "(SPEC-COMP-M4.4-STAMP 4.1, 4.5; commit 2)")


@pytest.mark.parametrize("size, seed, n_rand", LOCK_LOADINGS)
def test_n_solve_unconverged_counts_solves_at_the_cap(monkeypatch, size, seed, n_rand):
    """TP-35, SPEC-COMP-M4.4-STAMP 4.4, 4.5 and 9 item 10 (v1.1; F-0281 item 3): the positive test of
    ``n_solve_unconverged``, through the private test lever.

    A test-only entry of ``toybwr.model._SOLVERS`` runs the ``"cheb-v0"`` arithmetic with a cap of one
    iteration, and one fresh instance's ``_solver`` is set to it. One iteration from a flat start cannot
    meet tol 1e-6, so on the 7.1 loadings every loading has at least one solve at its cap: the count is
    above 0 for every loading, int64 of shape (P,). No other output is asserted (it rests on unconverged
    solves, which is the point). A second fresh instance on ``"cheb-v0"`` gives 0 on the same loadings.
    The lever is private, as 4.5 says; it is not a user interface."""
    import functools

    import toybwr.model as tm
    if not hasattr(tm, "_SOLVERS"):
        pytest.skip(SOLVER_TABLE_SKIP)
    monkeypatch.setitem(tm._SOLVERS, "test-cap-1", functools.partial(tm._SOLVERS["cheb-v0"], max_iter=1))
    m = _model(size)
    pat = np.vstack([m.reference_pattern[None], m.decode(np.random.default_rng(seed).random((n_rand, m.n_cand)))])
    m._solver = "test-cap-1"
    n, _ = _diag(m.evaluate_patterns(pat))
    print(f"c{size}, cap 1: n_solve_unconverged per loading min {int(n.min())}, max {int(n.max())}")
    assert isinstance(n, np.ndarray) and n.dtype == np.int64 and n.shape == (len(pat),)
    assert np.all(n > 0), n
    n0, _ = _diag(_model(size).evaluate_patterns(pat))
    assert np.all(n0 == 0)


def _cap_rule_batch(m):
    """Two hot rows for the cap-rule tests (F-0289 item 1): the reference loading's BOC map, warm
    started at its own converged flux (plain iteration, tol 1e-13), and one random loading's map,
    flat started.

    Args:
        m: a 240-core ``ToyBWR``.

    Returns:
        (kin (2, n_pos), phi0 (2, n_pos)). After 5 Chebyshev steps the first row's own flux change is
        far below tol 1e-6 (it starts at the fixed point), and the second row's is not.
    """
    pat = np.vstack([m.reference_pattern[None], m.decode(np.random.default_rng(3).random((1, m.n_cand)))])
    kin = m.kinf_hot(m.cand_type[pat], m.cand_E0[pat])
    _, phi = toybwr.power_iteration(m.Ainv_hot, kin, tol=1e-13, max_iter=10 ** 6)
    return kin, np.vstack([phi[0], np.ones(m.n_pos)])


def test_cap_rule_is_per_row(m240):
    """F-0289 item 1, SPEC-COMP-M4.4-STAMP 4.4 (first rule): a row that met its own stop test is not
    at its cap, even when the batch's loop ended at the cap.

    ``"cheb-v0"`` with a cap of 5 iterations (the 4.5 lever form, ``functools.partial``) on a batch of
    a converged warm-started row and a flat row: the loop ends at the cap because of the flat row, and
    ``at_cap`` is ``[False, True]``. Two controls: the converged row alone gives ``[False]`` (the stop
    test held, so all False), and the batch from a flat start gives ``[True, True]``. Marking every row
    of a capped batch (QA's mutation check) fails the first assertion."""
    import functools

    import toybwr.model as tm
    if not hasattr(tm, "_SOLVERS"):
        pytest.skip(SOLVER_TABLE_SKIP)
    cap5 = functools.partial(tm._SOLVERS["cheb-v0"], max_iter=5)
    kin, phi0 = _cap_rule_batch(m240)
    _, _, at_cap = cap5(m240.Ainv_hot, kin, phi0, 1e-6, m240.beta_hot)
    assert at_cap.dtype == bool and at_cap.shape == (2,)
    assert at_cap.tolist() == [False, True], at_cap
    _, _, alone = cap5(m240.Ainv_hot, kin[:1], phi0[:1], 1e-6, m240.beta_hot)
    assert alone.tolist() == [False], alone
    _, _, flat = cap5(m240.Ainv_hot, kin, None, 1e-6, m240.beta_hot)
    assert flat.tolist() == [True, True], flat


def test_cap_count_uses_rows_mapping(monkeypatch):
    """F-0289 item 1, SPEC-COMP-M4.4-STAMP 4.1 and 4.4 (second rule), unit level: the seam adds 1 to
    the count of the evaluation row that ``rows=`` names, not to the row's place in the call.

    With a test entry at a cap of 5 and ``_cap_count`` set to zeros of length 8 (as during an
    evaluation), ``m._solve("hot", kin, phi0, rows=[5, 2])`` on the batch of
    ``test_cap_rule_is_per_row`` (row 0 converged, row 1 at its cap) adds 1 at index 2 only. With
    ``rows`` left out, the rows are 0..P-1, so the same call adds 1 at index 1 only. Ignoring ``rows``
    (QA's mutation check) fails the first assertion."""
    import functools

    import toybwr.model as tm
    if not hasattr(tm, "_SOLVERS"):
        pytest.skip(SOLVER_TABLE_SKIP)
    monkeypatch.setitem(tm._SOLVERS, "test-cap-5", functools.partial(tm._SOLVERS["cheb-v0"], max_iter=5))
    m = _model(240)
    m._solver = "test-cap-5"
    kin, phi0 = _cap_rule_batch(m)
    m._cap_count = np.zeros(8, np.int64)
    m._solve("hot", kin, phi0, rows=np.array([5, 2]))
    assert m._cap_count.tolist() == [0, 0, 1, 0, 0, 0, 0, 0], m._cap_count
    m._cap_count = np.zeros(8, np.int64)
    m._solve("hot", kin, phi0)
    assert m._cap_count.tolist() == [0, 1, 0, 0, 0, 0, 0, 0], m._cap_count
    m._cap_count = None
    k, phi = m._solve("hot", kin, phi0, rows=np.array([5, 2]))   # outside an evaluation: nothing counted
    assert k.shape == (2,) and phi.shape == kin.shape


def test_cap_count_of_a_search_solve_goes_to_its_loading(monkeypatch):
    """F-0289 item 1, SPEC-COMP-M4.4-STAMP 4.3 and 4.4, through an evaluation: a solve inside
    ``critical_search`` that covers only some loadings counts against those loadings, through ``rows=``.

    A test entry runs ``"cheb-v0"`` unchanged and reports every row at its cap only in calls that hold
    fewer rows than the batch (the search's calls on the loadings still searching). A pass-through
    recorder on the instance's ``_solve`` keeps the ``rows=`` of each such call. On the reference
    loading plus 7 random loadings of the 240 core, ``n_solve_unconverged`` must equal, per loading,
    the number of those calls that name it; at least one call must name a subset that is not 0..k-1,
    so that ignoring ``rows`` would move counts (QA's mutation check fails this test)."""
    import toybwr.model as tm
    if not hasattr(tm, "_SOLVERS"):
        pytest.skip(SOLVER_TABLE_SKIP)
    m = _model(240)
    pat = np.vstack([m.reference_pattern[None], m.decode(np.random.default_rng(21).random((7, m.n_cand)))])
    P = len(pat)
    base = tm._SOLVERS["cheb-v0"]

    def subset_at_cap(Ainv, kin, phi0, tol, beta):
        """``"cheb-v0"`` unchanged, with every row reported at its cap when the call is a subset."""
        keff, phi, at_cap = base(Ainv, kin, phi0, tol, beta)
        return keff, phi, np.full(len(kin), len(kin) < P)

    monkeypatch.setitem(tm._SOLVERS, "test-subset-cap", subset_at_cap)
    m._solver = "test-subset-cap"
    subsets, real = [], m._solve

    def recorder(which, kin, phi0=None, tol=1e-6, **kw):
        """Keep the ``rows=`` of each call on fewer rows than the batch; pass the call on unchanged."""
        if len(kin) < P:
            rows = kw.get("rows")
            subsets.append(np.arange(len(kin)) if rows is None else np.asarray(rows))
        return real(which, kin, phi0, tol, **kw)

    m._solve = recorder
    n, _ = _diag(m.evaluate_patterns(pat))
    expect = np.zeros(P, np.int64)
    for rows in subsets:
        np.add.at(expect, rows, 1)
    assert any(not np.array_equal(r, np.arange(len(r))) for r in subsets), "no subset call names other rows"
    assert n.tolist() == expect.tolist(), (n, expect)


#: Rod searches of the 7.1 control variants that are known not to reach ``search_tol_dk`` (F-0385, the
#: Team Lead's ruling before commit B of 2.0.0-dev.2): (key, value) -> {(loading, state): (miss beyond
#: the tolerance, rod-search iterations)}. With the corrected control cells (decision #18), sequence
#: mode on loading 17 of this test, state 2, ends near x = 3, where one rod group finishes and the next
#: starts; the secant stops at ``max_iter`` 16 with keff_rod 5.4e-5 beyond the tolerance. Sequence mode
#: is a lock variant, not shipped; the shipped ceiling mode converges everywhere (CALC-016).
LOCK_CTL_UNCONVERGED = {("mode", "sequence"): {(17, 2): (5.4e-5, 16)}}


@pytest.mark.parametrize("key, value", LOCK_CTL)
def test_diagnostics_on_lock_control_variants(key, value):
    """SPEC-COMP-M4.4-STAMP 9 item 4 on the 7.1 control variants of the 240 core, as F-0385's ruling
    reads it: the diagnostics are truthful, rather than every search converging.

    - ``search_converged`` is False exactly where neither rule of STAMP 5 holds (keff above
      ``k_crit + search_tol_dk`` and |keff_rod - k_crit| above ``search_tol_dk``), computed here; with
      control disabled no search runs and it is True everywhere;
    - the False states are exactly the known ones of ``LOCK_CTL_UNCONVERGED`` (none for the other
      variants), each with its recorded miss (to 2 significant figures) after its recorded iterations
      (``ctl["max_iter"]``);
    - ``n_solve_unconverged`` agrees: no diffusion solve hits its cap, so a False comes from the rod
      search alone.
    ``search_tol_dk`` and ``max_iter`` are the file's; the test changes neither."""
    m = _model(240)
    m.ctl[key] = value
    pat = np.vstack([m.reference_pattern[None], m.decode(np.random.default_rng(1240).random((20, m.n_cand)))])
    r = m.evaluate_patterns(pat)
    n, sc = _diag(r)
    kc, tol = m.ctl["k_crit"], m.ctl["search_tol_dk"]
    miss = np.abs(np.asarray(r["keff_rod"]) - kc) - tol
    expect = (np.asarray(r["keff"]) <= kc + tol) | (miss <= 0)
    if not m.ctl.get("enabled", True):
        expect[:] = True        # no search runs, so every search counts as converged (STAMP 5)
    print(f"c240 {key}={value}: n_solve_unconverged sum {int(np.sum(n))}; "
          f"search_converged False {int(np.sum(~sc))} at {[tuple(map(int, x)) for x in np.argwhere(~sc)]}")
    assert np.array_equal(sc, expect), "search_converged does not match the residual rule"
    known = LOCK_CTL_UNCONVERGED.get((key, value), {})
    assert {tuple(map(int, x)) for x in np.argwhere(~sc)} == set(known), (key, value)
    for (i, s), (dk, iters) in known.items():
        assert float(f"{miss[i, s]:.1e}") == dk and m.ctl["max_iter"] == iters, (i, s, miss[i, s], m.ctl["max_iter"])
    assert np.all(n == 0), "a diffusion solve reached its cap"


def test_search_converged_false_when_search_is_cut_short():
    """3.4, SPEC-COMP-M4.4-STAMP 5: with the rod search limited to one iteration (``ctl["max_iter"]`` =
    1), some state of the reference loading needs rods and ends outside ``search_tol_dk`` of
    ``k_crit``, so ``search_converged`` has a False there; and it is False exactly where neither rule
    of 5 holds, computed here from ``keff`` and ``keff_rod``."""
    m = _model(240)
    m.ctl["max_iter"] = 1
    pat = np.vstack([m.reference_pattern[None], m.decode(np.random.default_rng(21).random((7, m.n_cand)))])
    r = m.evaluate_patterns(pat)
    _, sc = _diag(r)
    kc, tol = m.ctl["k_crit"], m.ctl["search_tol_dk"]
    expect = (r["keff"] <= kc + tol) | (np.abs(r["keff_rod"] - kc) <= tol)
    assert np.array_equal(sc, expect)
    assert not np.all(sc), "max_iter 1 left every search converged; the test does not reach the False case"


def test_search_converged_all_true_when_control_disabled():
    """3.4, SPEC-COMP-M4.4-STAMP 5: with control disabled no search runs, and ``search_converged`` is all
    True, even with keff above ``k_crit``."""
    m = _model(240)
    m.ctl["enabled"] = False
    pat = np.vstack([m.reference_pattern[None], m.decode(np.random.default_rng(22).random((5, m.n_cand)))])
    r = m.evaluate_patterns(pat)
    n, sc = _diag(r)
    assert np.all(sc) and np.all(n == 0)


def test_diagnostics_cost_nothing_else(batch, m240):
    """SPEC-COMP-M4.4-STAMP 5: the two keys change no other key: every other key of the batch result is
    the v0 key set plus ``model_version``, and the evaluation repeats bit for bit."""
    pat, r = batch
    _diag(r)
    # 2.2.0 adds the two extrapolation keys (SPEC-COMP-MC02-EXTRAP 3.5, 7)
    assert set(r) - V0_KEYS == {"n_solve_unconverged", "search_converged", "model_version", "L_extrapolated",
                                "L_extrap_efpd"}
    r2 = m240.evaluate_patterns(pat)
    for k in V0_KEYS:
        assert np.asarray(r[k]).tobytes() == np.asarray(r2[k]).tobytes(), k   # n_lim is a Python int (3.4)


# --------------------------------------------------------------- batch, determinism, no state

def test_permuted_batch_permutes_results(m240, batch):
    """B-1.4, TP-09: the same batch in another order gives the results in that order, within the B-8.2
    ceiling (batch dependence, TP-13): k 1e-5, powers 1e-4, cycle length 0.1 EFPD; costs identical."""
    pat, r = batch
    perm = np.random.default_rng(6).permutation(len(pat))
    rp = m240.evaluate_patterns(pat[perm])
    for k, tol in (("keff", 1e-5), ("pbpr", 1e-4), ("L_efpd", 0.1), ("sdm", 1e-5), ("cost", 0.0)):
        assert np.max(np.abs(rp[k] - r[k][perm])) <= tol, k


def test_deterministic_repeat(m240, batch):
    """B-1.8, B-10.6, TP-15: the same batch twice, and P = 1 twice, give identical numbers bit for bit."""
    pat, r = batch
    r2 = m240.evaluate_patterns(pat)
    for k in V0_KEYS:
        assert np.asarray(r[k]).tobytes() == np.asarray(r2[k]).tobytes(), k
    one = [m240.evaluate_patterns(pat[:1]) for _ in range(2)]
    for k in V0_KEYS:
        assert np.asarray(one[0][k]).tobytes() == np.asarray(one[1][k]).tobytes(), k


def test_no_state_between_calls(m240):
    """B-12.10, TP-43: evaluate A, then B, then A again; the second A equals the first bit for bit."""
    rng = np.random.default_rng(8)
    A, B = (m240.decode(rng.random((2, m240.n_cand))) for _ in range(2))
    r1 = m240.evaluate_patterns(A)
    m240.evaluate_patterns(B)
    r2 = m240.evaluate_patterns(A)
    for k in V0_KEYS:
        assert np.asarray(r1[k]).tobytes() == np.asarray(r2[k]).tobytes(), k


@pytest.mark.parametrize("n", [560, 764])
def test_larger_cores_evaluate(n):
    """B-4.1, B-4.3, TP-24: results on the 560 and 764 cores are sized by their n_pos."""
    m = _model(n)
    r = m.evaluate_patterns(m.decode(np.random.default_rng(9).random((2, m.n_cand))))
    assert r["rpf_states"].shape == (2, m.n_steps + 1, SIZES[n][1])
    assert np.all(np.isfinite(r["L_efpd"]))
