"""Tests of ``class_check.py`` (T-M3.3-8): it must flag what SPEC-TECH-001 v5 7.5 says it must.

Frontmatter (C0)
    id: TEST-M3.3-CLASS-CHECK · type: test-plan (test code) · author_role: test-engineer · milestone: M3
    version: 1 · status: in-review · owner: team
    inputs: [SPEC-TECH-001 v5 (6.4 V-13, 7.4, 7.5), PLAN-TASKS-001 v4 (T-M3.3-8), F-0152, F-0153, D-0009]
    visible_to: [team-lead, architect, test-engineer, engineer, qa-reviewer]

Traceability (test -> spec item; every test is automatic)
    ======================================================  ===============================================
    Test                                                    Traces to
    ======================================================  ===============================================
    test_tracer_reproduces_b0_bit_for_bit                   7.3 (B0), 7.5 (the check must not move numbers)
    test_identity_is_class_n                                7.5 class N; B-8.2
    test_planted_21_pcm_is_outside / _19_pcm_is_class_s     7.5 primary k-eff limit (T-M3.3-8 test 1)
    test_planted_0_6_percent_bundle_power_is_outside        7.5 primary power limit (T-M3.3-8 test 2)
    test_float32_without_four_thread_run_is_class_s         7.5 single precision rule (T-M3.3-8 test 3)
    test_float32_with_full_class_n_evidence_is_class_n      7.5 single precision rule
    test_cycle_length_just_above_box_limit_is_flagged       7.5 box limit, F-0152 (T-M3.3-8 test 4)
    test_box_limit_reproduces_calc008                       7.5 box limit values, F-0152
    test_rod_step_change_modes_a_b_c                        7.5 open item, F-0153, Decision 3 (test 5)
    test_mode_a_incomplete_without_fixed_rerun              7.5 open item (no silent pass)
    test_v13_planted_flux_miss_fails / _clean_passes        6.4 V-13, Decision 1 (T-M3.3-8 test 6)
    test_keff_rod_rule                                      7.5 keff_rod row
    test_cost_must_be_identical                             7.4 (cost exact, F-0150), 7.5 both classes
    test_cap_hit_is_counted_and_fails_both_classes          7.5 both classes (no cap hit)
    test_unconverged_search_fails_both_classes              7.5 both classes (rod search converges)
    test_rank_flag_for_class_s                              7.5 rank agreement
    test_report_files_written                               T-M3.3-8 output (report)
    ======================================================  ===============================================

How to run
    From ``build/prototypes/solver/``: ``PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q test_class_check.py``
    (a few seconds). ``BWR_V0_EXPORT`` overrides the v0 export (default ``../v0``).

Assumptions
    Only the v0 export is available, so the "candidates" here are v0 with a planted change: either a
    synthetic change written into a copy of the saved outputs, or a test-only wrapper around
    ``power_iteration`` for the end-to-end rod-step test. Nothing is written into the export.
"""
import copy
import os
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")     # one BLAS thread, as B0 (set before numpy is imported)

import numpy as np  # noqa: E402
import pytest  # noqa: E402

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import class_check as cc  # noqa: E402

V0 = os.path.abspath(os.environ.get("BWR_V0_EXPORT", os.path.join(HERE, "..", "v0")))
B0 = os.path.join(HERE, "..", "regression", "bwr_toy_regression_baseline_v0.npz")
CASE = "c240_base"


@pytest.fixture(scope="module")
def bt():
    """The v0 model module."""
    return cc.import_model(V0)


@pytest.fixture(scope="module")
def old(bt):
    """The replaced version's run of the 240 base case (v0), as ``(arrays, meta)``."""
    return cc.collect(bt, V0, sets=("regression",), only={CASE})


def planted(run, changes):
    """Return a deep copy of ``run`` with ``changes(arrays, meta)`` applied (the planted candidate)."""
    a, m = copy.deepcopy(run[0]), copy.deepcopy(run[1])
    changes(a, m)
    return a, m


# --- the check itself does not move numbers -------------------------------------------------------

def test_tracer_reproduces_b0_bit_for_bit(old):
    """With every wrapper installed, the outputs equal the stored B0 byte for byte."""
    with np.load(B0) as z:
        for k in old[1]["cases"][CASE]["keys"]:
            b, n = z[f"{CASE}/{k}"], old[0][f"{CASE}/{k}"]
            assert b.dtype == n.dtype and b.shape == n.shape and b.tobytes() == n.tobytes(), k


def test_identity_is_class_n(old):
    """The replaced version against itself is class N under every option, with nothing listed."""
    rep = cc.report(old, old)
    assert rep["verdicts"] == {"A": "N", "B": "N", "C": "N"}
    assert rep["modeA"]["listed"] == [] and rep["not_admissible_reasons"] == [] and rep["incomplete"] == []
    assert all(e["identical"] for e in rep["counts_and_costs"])
    assert "none chosen" in rep["headline"]["verdict"]


# --- primary limits -------------------------------------------------------------------------------

def _set_keff(delta):
    def ch(a, m):
        a[f"{CASE}/keff"][3, 2] += delta
    return ch


def test_planted_21_pcm_is_outside(old):
    """A 21 pcm k-eff difference at one state is outside class S under every option."""
    rep = cc.report(old, planted(old, _set_keff(21e-5)))
    assert rep["verdicts"] == {"A": "outside", "B": "outside", "C": "outside"}
    rec = [r for r in rep["records"] if r["key"] == "keff"][0]
    assert rec["worst_loading"] == 3 and rec["worst_state"] == 2
    assert rec["per_state"]["B"][2] == "outside" and rec["per_state"]["B"][1] == "N"


def test_planted_19_pcm_is_class_s(old):
    """19 pcm is above the class N ceiling and within the class S limit."""
    rep = cc.report(old, planted(old, _set_keff(19e-5)))
    assert rep["verdicts"] == {"A": "S", "B": "S", "C": "S"}


def test_planted_0_6_percent_bundle_power_is_outside(old):
    """A 0.6% difference in one ARO bundle power is outside class S under A, B and C; 0.4% is S."""
    def ch(f):
        def g(a, m):
            a[f"{CASE}/rpf_boc"][2, 10] *= f
        return g
    assert cc.report(old, planted(old, ch(1.006)))["verdicts"] == {"A": "outside", "B": "outside", "C": "outside"}
    assert cc.report(old, planted(old, ch(1.004)))["verdicts"] == {"A": "S", "B": "S", "C": "S"}


def test_planted_rodded_power_without_step_change(old):
    """A 0.6% rodded power change with the same step pattern: outside under A and B, reported under C."""
    def g(a, m):
        a[f"{CASE}/rpf_states"][4, 3, 7] *= 1.006
    rep = cc.report(old, planted(old, g))
    assert rep["verdicts"] == {"A": "outside", "B": "outside", "C": "S"}


# --- float32 rule -----------------------------------------------------------------------------------

def test_float32_without_four_thread_run_is_class_s(old):
    """A float32 candidate with no four-thread run cannot be class N, even with identical outputs."""
    rep = cc.report(old, old, float32=True, new_reversed=planted(old, lambda a, m: m.update(batch_order="reversed")))
    assert rep["classN"] is False
    assert rep["float32_rule"]["threads4"] == "missing"
    assert rep["verdicts"]["B"] == "S"


def test_float32_with_full_class_n_evidence_is_class_n(old):
    """With class N at one and four threads and in reversed order, a float32 candidate is class N."""
    t4 = planted(old, lambda a, m: m["blas"].update(openblas_threads=4))
    rev = planted(old, lambda a, m: m.update(batch_order="reversed"))
    rep = cc.report(old, old, float32=True, new_threads4=t4, new_reversed=rev)
    assert rep["verdicts"]["B"] == "N" and rep["float32_rule"]["classN_shown"] is True
    # A "four-thread" run whose metadata says one thread does not count.
    t1 = planted(old, lambda a, m: m["blas"].update(openblas_threads=1))
    rep = cc.report(old, old, float32=True, new_threads4=t1, new_reversed=rev)
    assert rep["verdicts"]["B"] == "S" and "not what it claims" in rep["float32_rule"]["threads4"]


# --- cycle length (F-0152) ------------------------------------------------------------------------------

def test_cycle_length_just_above_box_limit_is_flagged(old):
    """L_efpd just above a loading's box limit is outside class S; just below, class S."""
    i = 7                                            # 240 core loading 7: the branch-boundary case of F-0152
    box = old[0][f"aux/{CASE}/box_limit"][i]

    def ch(f):
        def g(a, m):
            a[f"{CASE}/L_efpd"][i] += f * box
        return g
    rep = cc.report(old, planted(old, ch(1.001)))
    assert rep["verdicts"] == {"A": "outside", "B": "outside", "C": "outside"}
    rec = [r for r in rep["records"] if r["key"] == "L_efpd"][0]
    assert rec["box_limit_at_worst"]["loading"] == i
    assert rec["box_limit_at_worst"]["closed_form_explanation"] < rec["box_limit_at_worst"]["box_limit"]
    assert cc.report(old, planted(old, ch(0.999)))["verdicts"]["B"] == "S"


def test_box_limit_reproduces_calc008(bt):
    """Box limits equal CALC-008 v1 A3 / F-0152: 764 loading 3 = 4.02 EFPD; 240 loading 7 = 1.12 (closed 0.72)."""
    a, _ = cc.collect(bt, V0, sets=("regression",), only={"c240_base", "c764_base"})
    assert a["aux/c764_base/box_limit"].max() == pytest.approx(4.02, abs=0.005)
    assert int(np.argmax(a["aux/c764_base/box_limit"])) == 3
    assert a["aux/c240_base/box_limit"][7] == pytest.approx(1.12, abs=0.005)
    assert a["aux/c240_base/closed_form"][7] == pytest.approx(0.72, abs=0.005)


# --- rod-search step change (F-0153, Decision 3) -------------------------------------------------------

def _search_frame(depth=4):
    """Return True when a caller within ``depth`` frames is ``critical_search`` (a search solve)."""
    f = sys._getframe(2)
    for _ in range(depth):
        if f is None:
            return False
        if f.f_code.co_name == "critical_search":
            return True
        f = f.f_back
    return False


def _plant_wrapper(orig, log=None, plant=None):
    """Test-only ``power_iteration`` replacement: logs search-solve k-eff, or shifts one search solve.

    Args:
        orig: the function to call.
        log: list that receives the k-eff array of each search solve, in order.
        plant: (solve index, row position in that solve, k shift) to apply.
    """
    count = [0]

    def wrap(Ainv, kinf, phi0=None, tol=1e-7, max_iter=5000, beta=None):
        k, phi = orig(Ainv, kinf, phi0=phi0, tol=tol, max_iter=max_iter, beta=beta)
        if _search_frame():
            i = count[0]
            count[0] += 1
            if log is not None:
                log.append(k.copy())
            if plant is not None and plant[0] == i:
                k = k.copy()
                k[plant[1]] += plant[2]
        return k, phi
    return wrap


@pytest.fixture(scope="module")
def step_change(bt, old, tmp_path_factory):
    """Old, candidate, candidate at fixed rods, and old at fixed rods, for a planted step change.

    The candidate is v0 with one search solve's k-eff shifted just past its stopping threshold: the
    search solve with the smallest stopping margin in the 240 base case (a sub-pcm shift), so that
    loading stops one step earlier or later.
    """
    d = tmp_path_factory.mktemp("cc")
    old_file = str(d / "old.npz")
    cc.save_run(old_file, *old)
    orig = bt.power_iteration
    log = []
    bt.power_iteration = _plant_wrapper(orig, log=log)
    try:
        cc.collect(bt, V0, sets=("regression",), only={CASE})
    finally:
        bt.power_iteration = orig
    kc, tol = 1.0, 5e-4
    best = min(((abs(abs(kk - kc) - tol), i, j) for i, k in enumerate(log) for j, kk in enumerate(k)))
    _, i, j = best
    g = abs(log[i][j] - kc) - tol                    # > 0: still searching; < 0: stops here
    shift = -(g + np.sign(g) * 2e-7) * np.sign(log[i][j] - kc)
    assert abs(shift) < 1e-5                         # a sub-pcm change in one solve
    bt.power_iteration = _plant_wrapper(orig, plant=(i, j, shift))
    try:
        new = cc.collect(bt, V0, sets=("regression",), only={CASE})
        new_fixed = cc.collect(bt, V0, sets=("regression",), only={CASE}, fixed_from=old_file)
    finally:
        bt.power_iteration = orig
    old_fixed = cc.collect(bt, V0, sets=("regression",), only={CASE}, fixed_from=old_file)
    return dict(old=old, new=new, new_fixed=new_fixed, old_fixed=old_fixed, shift=shift)


def test_rod_step_change_modes_a_b_c(step_change):
    """A planted step change: reported (listed) under A and judged S, outside under B, S under C."""
    s = step_change
    rep = cc.report(s["old"], s["new"], s["new_fixed"], s["old_fixed"])
    listed = rep["modeA"]["listed"]
    assert len(listed) >= 1 and all(it["case"] == CASE for it in listed)
    assert max(it["as_produced"]["rpf_states_rel"] for it in listed) > cc.DP          # B must fail on it
    assert all(it["at_fixed_rods_rpf_states_rel"] < cc.DP for it in listed)            # A judges it within
    assert rep["verdicts"] == {"A": "S", "B": "outside", "C": "S"}
    rec = [r for r in rep["records"] if r["key"] == "rpf_states"][0]
    assert rec["class"] == {"A": "S", "B": "outside", "C": "S (reported, not judged)"}
    # The rerun device itself moves the rodded outputs by a small fraction of the limit.
    dev = rep["modeA"]["device_check"][0]["largest_fraction_of_limit"]
    assert max(dev.values()) < 0.1
    # The headline follows the parameter.
    assert cc.report(s["old"], s["new"], s["new_fixed"], s["old_fixed"], verdict_mode="B")["headline"]["verdict"] == "outside"


def test_mode_a_incomplete_without_fixed_rerun(step_change):
    """Without the fixed-rod rerun, mode A is marked incomplete rather than passed."""
    rep = cc.report(step_change["old"], step_change["new"])
    assert "incomplete" in rep["verdicts"]["A"]


# --- V-13 (Decision 1) ------------------------------------------------------------------------------

V13_LOADINGS = np.arange(300, 304)        # reference, first decoupled designs of the 240 core


def test_v13_clean_passes(bt):
    """v0's own GA-setting solves pass V-13 on these adversarial loadings (a clean control)."""
    res = cc.v13_check(bt, V0, cores=("c240",), loadings=V13_LOADINGS)
    assert res["pass"] is True, res["results"]


def test_v13_planted_flux_miss_fails(bt):
    """A planted 1.5e-4 flux miss in one map fails V-13 for that solve type; 0.5e-4 does not."""
    def factory(miss, target="hot_rod"):
        def make(bt_, m):
            base = cc.default_ga_solve(bt_, m)
            calls = {"hot": 0}

            def solve(which, kin):
                k, phi, cap = base(which, kin)
                if which == "hot":
                    calls["hot"] += 1
                    # hot maps come in the order hot_aro (n), then hot_rod (n): plant on hot_rod map 1
                    if calls["hot"] == len(V13_LOADINGS) + 2:
                        phi = phi.copy()
                        phi[0, 5] += miss
                return k, phi, cap
            return solve
        return make
    res = cc.v13_check(bt, V0, cores=("c240",), ga_solve=factory(1.5e-4), loadings=V13_LOADINGS)
    by = {r["solve_type"]: r for r in res["results"]}
    assert res["pass"] is False and by["hot_rod"]["pass"] is False and by["hot_rod"]["worst_map"] == 1
    assert by["hot_aro"]["pass"] is True and by["cold"]["pass"] is True
    assert cc.v13_check(bt, V0, cores=("c240",), ga_solve=factory(0.5e-4), loadings=V13_LOADINGS)["pass"] is True


# --- other rows and conditions -------------------------------------------------------------------------

def test_keff_rod_rule(old):
    """keff_rod: a change above 20 pcm is allowed only when both versions are within search_tol of k_crit."""
    k = old[0][f"{CASE}/keff_rod"]
    kc, tol = 1.0, 5e-4
    i, s = np.argwhere(np.abs(k - kc) <= tol)[0]
    mirror = kc - np.sign(k[i, s] - kc) * (tol - 1e-6)      # still within tol, but more than 20 pcm away
    assert abs(mirror - k[i, s]) > cc.DK
    inside = planted(old, lambda a, m: a[f"{CASE}/keff_rod"].__setitem__((i, s), mirror))
    assert cc.report(old, inside)["verdicts"] == {"A": "S", "B": "S", "C": "S"}
    outside = planted(old, lambda a, m: a[f"{CASE}/keff_rod"].__setitem__((i, s), kc + 2 * tol))
    assert cc.report(old, outside)["verdicts"] == {"A": "outside", "B": "outside", "C": "outside"}


def test_cost_must_be_identical(old):
    """cost is compared exactly (7.4 v5): a 1e-12 change makes the candidate not admissible."""
    rep = cc.report(old, planted(old, lambda a, m: a[f"{CASE}/cost"].__setitem__(0, a[f"{CASE}/cost"][0] + 1e-12)))
    assert "counts or costs not identical" in rep["not_admissible_reasons"]
    assert rep["verdicts"] == {"A": "outside", "B": "outside", "C": "outside"}


def test_cap_hit_is_counted_and_fails_both_classes(bt, old):
    """The counting wrapper flags a solve that runs out of iterations; a cap hit fails both classes."""
    m = bt.ToyBWR(bt.DATA_PATH)
    tr = cc.Tracer(bt, m, n_rows=2)
    with tr:
        bt.power_iteration(m.Ainv_hot, np.ones((2, m.n_pos)) * 1.1, tol=1e-12, max_iter=3, beta=m.beta_hot)
    assert tr.cap_hits.tolist() == [1, 1]
    assert bt.power_iteration is not tr._pi_wrap      # restored
    rep = cc.report(old, planted(old, lambda a, m_: a[f"trace/{CASE}/cap_hits"].__setitem__(4, 1)))
    assert "cap hits in the candidate's solves" in rep["not_admissible_reasons"]
    assert rep["conditions"]["cap"][0]["loadings"] == [4]


def test_unconverged_search_fails_both_classes(old):
    """A search that does not converge where the replaced version's did fails both classes."""
    rep = cc.report(old, planted(old, lambda a, m: a[f"trace/{CASE}/conv"].__setitem__((2, 6), False)))
    assert "rod searches that did not converge where the replaced version's did" in rep["not_admissible_reasons"]


def test_rank_flag_for_class_s(old):
    """A rank change within the class S limits is flagged for a class S candidate (tau < 0.99, overlap < 90%)."""
    cv = old[0][f"{CASE}/cv"]
    best = int(np.lexsort((old[0][f"{CASE}/cost"], old[0][f"{CASE}/shortfall"], cv))[0])

    def g(a, m):
        a[f"{CASE}/cv"][best] += 0.05                # within the cv limit (0.005 x pbpr + 0.06), drops the best loading
    rep = cc.report(old, planted(old, g))
    assert rep["verdicts"] == {"A": "S", "B": "S", "C": "S"}
    flagged = [r for r in rep["rank_agreement"] if r["flag"]]
    assert flagged and all(r["case"] == CASE for r in flagged)
    assert all(rep["rank_flags"][mode] for mode in cc.MODES)
    assert cc.report(old, old)["rank_flags"] == {"A": [], "B": [], "C": []}


def test_report_files_written(old, tmp_path):
    """The report is written as JSON and Markdown."""
    jp, mp = cc.write_report(cc.report(old, old), str(tmp_path))
    assert os.path.getsize(jp) > 0 and "Verdict under each rodded-output option" in open(mp, encoding="utf-8").read()
