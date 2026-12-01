"""Tests of ``class_check.py`` (T-M3.3-8): it must flag what SPEC-TECH-001 v6.1 7.5 says it must.

Frontmatter (C0)
    id: TEST-M3.3-CLASS-CHECK · type: test-plan (test code) · author_role: test-engineer · milestone: M3
    version: 3 · status: in-review · owner: team
    inputs: [SPEC-TECH-001 v6.1 (6.4 V-13, 7.4, 7.5), PLAN-TASKS-001 v4 (T-M3.3-8), F-0152, F-0153, F-0167,
             F-0168, F-0175, F-0192, F-0195, D-0009, D-0010, D-0011, D-0012]
    change note (v2, D-0010): every verdict check covers modes A2 and C2; new tests for the
        sensitive-loading rule, the converged reference, an ARO k-eff step flip and the check command.
    change note (v3, D-0012): F-0195 regression tests (seam cap flags and iterations read from
        ``_last_solve_info`` by the tracer and by the V-13 solve; never a stale flag; a seam that sets
        none is not observable; a real seam export end to end). F-0192: the final verdict needs all
        five modes (7.5 v6.1); the rerun floor is reported for every rerun mode.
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
    test_aro_keff_step_flip_fails_b_passes_a2               revised Decision 3 (D-0010), F-0175 fact 1, F-0168
    test_sensitivity_none_on_c240_regression                A2 sensitive-loading rule (definition)
    test_sensitivity_flags_high_gain_764_loadings           A2 sensitive-loading rule, F-0175 fact 2
    test_planted_sensitive_loading_judged_against_reference A2 sensitive-loading rule; C2 has no such rule
    test_capped_reference_makes_a2_invalid                  6.4 V-13 reference cap, F-0167
    test_converged_reference_is_computed                    A2 converged reference (tol 1e-12, cap 1e6)
    test_check_command_end_to_end                           T-M3.3-8 output, check pipeline incl. A2
    test_v13_planted_flux_miss_fails / _clean_passes        6.4 V-13, Decision 1 (T-M3.3-8 test 6)
    test_keff_rod_rule                                      7.5 keff_rod row
    test_cost_must_be_identical                             7.4 (cost exact, F-0150), 7.5 both classes
    test_cap_hit_is_counted_and_fails_both_classes          7.5 both classes (no cap hit)
    test_unconverged_search_fails_both_classes              7.5 both classes (rod search converges)
    test_rank_flag_for_class_s                              7.5 rank agreement
    test_report_files_written                               T-M3.3-8 output (report)
    test_seam_cap_flags_are_read                            7.5 both classes (no cap hit); F-0195
    test_seam_flags_attributed_to_search_rows               7.5 both classes; F-0195 (per-loading counts)
    test_seam_without_flags_is_not_observable_never_stale   7.5 both classes (no silent pass); F-0195
    test_v13_seam_solve_reports_cap_flag                    6.4 V-13 "no cap hits"; F-0195
    test_seam_export_cap_hits_observable_end_to_end         7.5 both classes; F-0195 (real seam export)
    test_final_verdict_needs_all_five_modes                 7.5 v6.1 (final only when all five agree); F-0192
    test_rerun_floor_reported_for_every_rerun_mode          7.5 v6.1 fixed-rod rerun, rerun floor; F-0192
    ======================================================  ===============================================

How to run
    From ``build/prototypes/solver/``: ``PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider
    test_class_check.py`` (about two minutes on one core). ``BWR_V0_EXPORT`` overrides the v0 export (default ``../v0``).
    ``BWR_SEAM_EXPORT`` names a seam export for the F-0195 end-to-end test (default ``L1``; skipped if absent).

Assumptions
    Only the v0 export is available, so the "candidates" here are v0 with a planted change: either a
    synthetic change written into a copy of the saved outputs, or a test-only wrapper around
    ``power_iteration`` for the end-to-end rod-step test. Nothing is written into the export.
"""
import copy
import os
import subprocess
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


@pytest.fixture(scope="module")
def sens(bt, old):
    """The sensitive-loading classification of the 240 base case (v0): no loading is sensitive."""
    return cc.sensitivity(bt, V0, old, sets=("regression",), only={CASE})


ALL5 = lambda v: {m: v for m in cc.MODES}           # noqa: E731  same verdict under every mode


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


def test_identity_is_class_n(old, sens):
    """The replaced version against itself is class N under every option, with nothing listed."""
    rep = cc.report(old, old, sens=sens)
    assert rep["verdicts"] == ALL5("N")
    assert rep["modeA"]["listed"] == [] and rep["not_admissible_reasons"] == [] and rep["incomplete"] == []
    assert rep["modeA2"]["sensitive"] == [] and rep["modeA2"]["incomplete"] == []
    assert all(e["identical"] for e in rep["counts_and_costs"])
    assert rep["final"] == dict(final=True, verdict="N", by_mode=ALL5("N"))
    assert rep["headline"]["verdict"] == "N"
    # Without the sensitive file, A2 says it is incomplete instead of passing silently.
    assert "incomplete" in cc.report(old, old)["verdicts"]["A2"]


# --- primary limits -------------------------------------------------------------------------------

def _set_keff(delta):
    def ch(a, m):
        a[f"{CASE}/keff"][3, 2] += delta
    return ch


def test_planted_21_pcm_is_outside(old, sens):
    """A 21 pcm k-eff difference at one state is outside class S under every option."""
    rep = cc.report(old, planted(old, _set_keff(21e-5)), sens=sens)
    assert rep["verdicts"] == ALL5("outside")
    assert all(rep["outside_loadings"][m] == [dict(case=CASE, loadings=[3], keys={"keff": [3]})] for m in cc.MODES)
    rec = [r for r in rep["records"] if r["key"] == "keff"][0]
    assert rec["worst_loading"] == 3 and rec["worst_state"] == 2
    assert rec["per_state"]["B"][2] == "outside" and rec["per_state"]["B"][1] == "N"


def test_planted_19_pcm_is_class_s(old, sens):
    """19 pcm is above the class N ceiling and within the class S limit."""
    rep = cc.report(old, planted(old, _set_keff(19e-5)), sens=sens)
    assert rep["verdicts"] == ALL5("S")


def test_planted_0_6_percent_bundle_power_is_outside(old, sens):
    """A 0.6% difference in one ARO bundle power is outside class S under every option; 0.4% is S."""
    def ch(f):
        def g(a, m):
            a[f"{CASE}/rpf_boc"][2, 10] *= f
        return g
    assert cc.report(old, planted(old, ch(1.006)), sens=sens)["verdicts"] == ALL5("outside")
    assert cc.report(old, planted(old, ch(1.004)), sens=sens)["verdicts"] == ALL5("S")


def test_planted_rodded_power_without_step_change(old, sens):
    """A 0.6% rodded power change with the same step pattern: outside under A, B and A2, reported under C and C2."""
    def g(a, m):
        a[f"{CASE}/rpf_states"][4, 3, 7] *= 1.006
    rep = cc.report(old, planted(old, g), sens=sens)
    assert rep["verdicts"] == {"A": "outside", "B": "outside", "C": "S", "A2": "outside", "C2": "S"}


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

def test_cycle_length_just_above_box_limit_is_flagged(old, sens):
    """L_efpd just above a loading's box limit is outside class S; just below, class S."""
    i = 7                                            # 240 core loading 7: the branch-boundary case of F-0152
    box = old[0][f"aux/{CASE}/box_limit"][i]

    def ch(f):
        def g(a, m):
            a[f"{CASE}/L_efpd"][i] += f * box
        return g
    rep = cc.report(old, planted(old, ch(1.001)), sens=sens)
    assert rep["verdicts"] == ALL5("outside")
    rec = [r for r in rep["records"] if r["key"] == "L_efpd"][0]
    assert rec["box_limit_at_worst"]["loading"] == i
    assert rec["box_limit_at_worst"]["closed_form_explanation"] < rec["box_limit_at_worst"]["box_limit"]
    assert cc.report(old, planted(old, ch(0.999)), sens=sens)["verdicts"] == ALL5("S")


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


def test_rod_step_change_modes_a_b_c(step_change, sens):
    """A planted step change: reported (listed) under A and judged S, outside under B, S under C, A2 and C2."""
    s = step_change
    rep = cc.report(s["old"], s["new"], s["new_fixed"], s["old_fixed"], sens=sens)
    listed = rep["modeA"]["listed"]
    assert len(listed) >= 1 and all(it["case"] == CASE for it in listed)
    assert max(it["as_produced"]["rpf_states_rel"] for it in listed) > cc.DP          # B must fail on it
    assert all(it["at_fixed_rods_rpf_states_rel"] < cc.DP for it in listed)            # A judges it within
    assert rep["verdicts"] == {"A": "S", "B": "outside", "C": "S", "A2": "S", "C2": "S"}
    rec = [r for r in rep["records"] if r["key"] == "rpf_states"][0]
    assert rec["class"] == {"A": "S", "B": "outside", "C": "S (reported, not judged)", "A2": "S",
                            "C2": "S (reported, not judged)"}
    assert rep["outside_loadings"]["B"] and not rep["outside_loadings"]["A2"]
    # The rerun device itself moves the rodded outputs by a small fraction of the limit.
    dev = rep["modeA"]["device_check"][0]["largest_fraction_of_limit"]
    assert max(dev.values()) < 0.1
    # The headline follows the parameter.
    assert cc.report(s["old"], s["new"], s["new_fixed"], s["old_fixed"], verdict_mode="B")["headline"]["verdict"] == "outside"


def test_mode_a_incomplete_without_fixed_rerun(step_change, sens):
    """Without the fixed-rod rerun, modes A, A2 and C2 are marked incomplete rather than passed."""
    rep = cc.report(step_change["old"], step_change["new"], sens=sens)
    assert all("incomplete" in rep["verdicts"][m] for m in ("A", "A2", "C2"))


# --- revised Decision 3 (D-0010): modes A2 and C2, sensitive loadings ------------------------------------

def test_aro_keff_step_flip_fails_b_passes_a2(bt):
    """A step flip that moves the ARO k-eff by more than 20 pcm: outside under A, B and C; S under A2 and C2.

    The candidate is v0 with a uniform -0.1 pcm shift on every solve, on the 300 random loadings of
    the 560 core (7.7). CALC-008 v2 E4b found that loading 58 then flips one search step and moves its
    ARO k-eff by 23.7 pcm (F-0175 fact 1). A and C judge the ARO k-eff as produced; A2 and C2 judge
    every output of that loading at v0's rod positions, where it moves by the shift alone.
    """
    kw = dict(sets=("rank300",), only={"r300_c560"})
    old = cc.collect(bt, V0, **kw)
    sens = cc.sensitivity(bt, V0, old, **kw)
    assert not sens[0]["sens/r300_c560/mask"].any()          # no sensitive loading here: A2 needs no reference
    new = cc.collect(bt, V0, shift=-1e-6, **kw)
    new_fixed = cc.collect(bt, V0, shift=-1e-6, fixed_from=old, **kw)
    rep = cc.report(old, new, new_fixed, sens=sens)
    item = {it["loading"]: it for it in rep["modeA"]["listed"]}[58]
    assert item["as_produced"]["keff_pcm"] > 20                       # B (and A, C) must fail on it
    assert item["at_fixed_rods_keff_pcm"] < 0.2                       # at v0's rod positions: the shift only
    assert rep["verdicts"] == {"A": "outside", "B": "outside", "C": "outside", "A2": "S", "C2": "S"}
    keff = [r for r in rep["records"] if r["key"] == "keff"][0]
    assert keff["class"]["B"] == "outside" and keff["class"]["A2"] == "S" and keff["class"]["C2"] == "S"
    assert 58 in rep["outside_loadings"]["B"][0]["loadings"] and rep["outside_loadings"]["A"][0]["keys"]["keff"] == [58] and rep["outside_loadings"]["A2"] == []


def test_sensitivity_none_on_c240_regression(sens):
    """The rule's measured gains on the 240 base case are far below the threshold: nothing is sensitive."""
    a, m = sens
    g = a[f"sens/{CASE}/gain_u"]
    assert not a[f"sens/{CASE}/mask"].any() and np.isfinite(g).all() and g.max() < 0.2 * cc.SENS_U
    assert m["delta"] == cc.SENS_DELTA and m["threshold_limits_per_pcm"] == cc.SENS_U
    assert m["cases"][CASE]["n_sensitive"] == 0


ADV_ROWS = [0, 290, 335, 336]      # 764 adversarial set: the reference loading and the three F-0175 fact 2 loadings


@pytest.fixture(scope="module")
def adv764(bt):
    """v0 on four adversarial 764-core loadings (one batch), its sensitivity and converged reference."""
    kw = dict(sets=("adversarial",), only={"adv_c764"})
    rows = {"adv_c764": ADV_ROWS}
    old = cc.collect(bt, V0, rows_from=rows, **kw)
    plus = cc.collect(bt, V0, rows_from=rows, shift=cc.SENS_DELTA, **kw)
    minus = cc.collect(bt, V0, rows_from=rows, shift=-cc.SENS_DELTA, **kw)
    sens = cc.sensitivity_from_runs(old, plus, minus)
    S = {"adv_c764": np.asarray(ADV_ROWS)[np.flatnonzero(sens[0]["sens/adv_c764/mask"])]}
    ref = cc.collect(bt, V0, rows_from=S, reference=True, **kw)
    old_fixed_ref = cc.collect(bt, V0, rows_from=S, fixed_from=ref, **kw)
    return dict(kw=kw, rows=rows, old=old, sens=sens, S=S, ref=ref, old_fixed_ref=old_fixed_ref)


def test_sensitivity_flags_high_gain_764_loadings(adv764):
    """The rule flags 764 loadings 290, 335 and 336 (F-0175 fact 2) and not the reference loading.

    335 and 336 have a v0 hot rodded DR above beta; 290 (DR 0.991) is caught by the measured gain.
    """
    a, m = adv764["sens"]
    assert a["sens/adv_c764/rows"].tolist() == ADV_ROWS
    assert a["sens/adv_c764/mask"].tolist() == [False, True, True, True]
    assert (a["sens/adv_c764/dr_hot_rod"] > a["sens/adv_c764/beta_hot"]).tolist() == [False, False, True, True]
    assert m["cases"]["adv_c764"]["sensitive"] == [1, 2, 3]


def test_converged_reference_is_computed(adv764):
    """The converged reference runs plain power iteration at tol 1e-12 within its cap, and v0 is reported against it."""
    ref_a, ref_m = adv764["ref"]
    info = ref_m["cases"]["adv_c764"]
    assert ref_m["reference"] is True and ref_m["reference_settings"]["cap"] == cc.REF_CAP
    assert info["rows"] == [290, 335, 336] and info["cap_source"] == "counted (reference solves)"
    assert ref_a["trace/adv_c764/cap_hits"].sum() == 0 and info["cap_unattributed"] == 0
    assert 5000 < info["max_iterations"] < cc.REF_CAP          # far more than a GA-setting solve's 5000 cap
    rep = cc.report(adv764["old"], adv764["old"], sens=adv764["sens"], ref=adv764["ref"],
                    old_fixed_ref=adv764["old_fixed_ref"])
    assert rep["verdicts"]["A2"] == "N" and rep["modeA2"]["invalid"] == []
    got = {it["loading"]: it["replaced_vs_reference"] for it in rep["modeA2"]["sensitive"]}
    assert sorted(got) == [290, 335, 336]
    assert all(v["worst_ratio"] < 1 and v["keff_pcm"] < 1 for v in got.values())   # v0 is within S of the reference


def test_planted_sensitive_loading_judged_against_reference(old, sens):
    """A planted sensitive loading where v0 is 30 pcm and 2% off the converged reference.

    The candidate agrees with the reference. A2 judges it against the reference: S. Every other mode
    judges it against v0: outside (C and C2 through the ARO k-eff). v0's own distance is reported.
    """
    i = 4
    conv = planted(old, lambda a, m: (a[f"{CASE}/keff"].__setitem__(i, a[f"{CASE}/keff"][i] + 30e-5),
                                      a[f"{CASE}/rpf_states"].__setitem__(i, a[f"{CASE}/rpf_states"][i] * 1.02)))
    ref = _subset_run(conv, CASE, [i])
    s = planted(sens, lambda a, m: a[f"sens/{CASE}/mask"].__setitem__(i, True))
    rep = cc.report(old, conv, sens=s, ref=ref)
    assert rep["verdicts"] == {"A": "outside", "B": "outside", "C": "outside", "A2": "S", "C2": "outside"}
    (it,) = rep["modeA2"]["sensitive"]
    assert it["loading"] == i and it["candidate_vs_reference"]["worst_ratio"] == 0.0
    assert it["replaced_vs_reference"]["keff_pcm"] == pytest.approx(30, rel=1e-6)
    assert it["replaced_vs_reference"]["worst_ratio"] > 1
    # A candidate equal to v0 is class N, whatever the reference says (class N is judged against v0).
    assert cc.report(old, old, sens=s, ref=ref)["verdicts"]["A2"] == "N"
    # Without the reference, A2 is incomplete, not passed.
    assert "no converged reference" in cc.report(old, conv, sens=s)["verdicts"]["A2"]


def test_capped_reference_makes_a2_invalid(old, sens):
    """A reference solve that reached its cap makes the A2 verdict invalid, not passed (F-0167)."""
    i = 4
    ref = _subset_run(old, CASE, [i])
    ref[0][f"trace/{CASE}/cap_hits"][0] = 1
    s = planted(sens, lambda a, m: a[f"sens/{CASE}/mask"].__setitem__(i, True))
    rep = cc.report(old, planted(old, _set_keff(5e-5)), sens=s, ref=ref)
    assert rep["verdicts"]["A2"].startswith("invalid") and rep["verdicts"]["B"] == "S"


def _subset_run(run, case, rows):
    """A copy of ``run`` holding only loadings ``rows`` of the result case ``case`` (a synthetic reference file)."""
    a, m = run
    P = m["cases"][case]["n_loadings"]
    rows = np.asarray(rows)
    out = {}
    for k, v in a.items():
        if k.startswith(f"{case}/") or k.startswith(f"aux/{case}/"):
            out[k] = np.array(v[rows]) if np.ndim(v) and len(v) == P else np.array(v)
        elif k.startswith(f"trace/{case}/"):
            out[k] = np.array(v[..., rows]) if np.ndim(v) == 1 else np.array(v[:, rows])
    out[f"aux/{case}/rows"] = rows
    meta = copy.deepcopy(m)
    meta["cases"] = {case: dict(meta["cases"][case], n_loadings=len(rows), rows=rows.tolist())}
    return out, meta


def test_check_command_end_to_end(tmp_path):
    """``check`` runs every step in fresh processes (incl. the sensitive file) and writes the report; v0 vs v0 is N."""
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    p = subprocess.run([sys.executable, os.path.join(HERE, "class_check.py"), "check", "--old-export", V0,
                        "--new-export", V0, "--work", str(tmp_path), "--sets", "regression", "--verdict-mode", "A2"],
                       env=env, capture_output=True, text=True, timeout=600)
    assert p.returncode == 0, p.stderr
    assert (tmp_path / "sens.npz").exists() and (tmp_path / "class_check_report.md").exists()
    import json
    rep = json.loads((tmp_path / "class_check_report.json").read_text())
    assert rep["verdicts"] == ALL5("N") and rep["headline"]["verdict"] == "N"
    assert not os.path.exists(os.path.join(V0, "ssga", "__pycache__"))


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

def test_keff_rod_rule(old, sens):
    """keff_rod: a change above 20 pcm is allowed only when both versions are within search_tol of k_crit."""
    k = old[0][f"{CASE}/keff_rod"]
    kc, tol = 1.0, 5e-4
    i, s = np.argwhere(np.abs(k - kc) <= tol)[0]
    mirror = kc - np.sign(k[i, s] - kc) * (tol - 1e-6)      # still within tol, but more than 20 pcm away
    assert abs(mirror - k[i, s]) > cc.DK
    inside = planted(old, lambda a, m: a[f"{CASE}/keff_rod"].__setitem__((i, s), mirror))
    assert cc.report(old, inside, sens=sens)["verdicts"] == ALL5("S")
    outside = planted(old, lambda a, m: a[f"{CASE}/keff_rod"].__setitem__((i, s), kc + 2 * tol))
    assert cc.report(old, outside, sens=sens)["verdicts"] == ALL5("outside")


def test_cost_must_be_identical(old):
    """cost is compared exactly (7.4 v5): a 1e-12 change makes the candidate not admissible."""
    rep = cc.report(old, planted(old, lambda a, m: a[f"{CASE}/cost"].__setitem__(0, a[f"{CASE}/cost"][0] + 1e-12)))
    assert "counts or costs not identical" in rep["not_admissible_reasons"]
    assert rep["verdicts"] == {m: v for m, v in ALL5("outside").items() if m != "A2"} | {
        "A2": "outside (incomplete: sensitive loadings not determined (no sensitive file))"}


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


def test_rank_flag_for_class_s(old, sens):
    """A rank change within the class S limits is flagged for a class S candidate (tau < 0.99, overlap < 90%)."""
    cv = old[0][f"{CASE}/cv"]
    best = int(np.lexsort((old[0][f"{CASE}/cost"], old[0][f"{CASE}/shortfall"], cv))[0])

    def g(a, m):
        a[f"{CASE}/cv"][best] += 0.05                # within the cv limit (0.005 x pbpr + 0.06), drops the best loading
    rep = cc.report(old, planted(old, g), sens=sens)
    assert rep["verdicts"] == ALL5("S")
    flagged = [r for r in rep["rank_agreement"] if r["flag"]]
    assert flagged and all(r["case"] == CASE for r in flagged)
    assert all(rep["rank_flags"][mode] for mode in cc.MODES)
    assert cc.report(old, old)["rank_flags"] == {m: [] for m in cc.MODES}


def test_report_files_written(old, sens, tmp_path):
    """The report is written as JSON and Markdown, with the final verdict first."""
    jp, mp = cc.write_report(cc.report(old, old, sens=sens), str(tmp_path))
    md = open(mp, encoding="utf-8").read()
    assert os.path.getsize(jp) > 0 and "Verdict under each mode of the rodded-output rule" in md
    assert "Final verdict (7.5 v6.1, all five modes): N" in md


# --- F-0195: cap hits of seam solves come from the method's own flags --------------------------------

class _SeamStub:
    """A minimal model with the solver seam: ``_solve`` sets ``_last_solve_info`` from a script.

    Args:
        script: list, one entry per solve: (capped list, iterations list), or None for a solve that
            sets no flags (as the ``cheb-v0`` method does).
    """

    n_pos = 4

    def __init__(self, script):
        """See the class docstring."""
        self.script = list(script)

    def critical_search(self, *a, **k):
        """Not used by these tests (the tracer wraps it)."""
        raise AssertionError("not called")

    def _solve(self, which, kin, phi0=None, tol=1e-6):
        """Return flat results and set the scripted flags (or leave ``_last_solve_info`` alone)."""
        step = self.script.pop(0)
        if step is not None:
            self._last_solve_info = dict(capped=np.array(step[0], bool), iterations=np.array(step[1], np.int64))
        n = np.atleast_2d(kin).shape[0]
        return np.ones(n), np.ones((n, self.n_pos))


def test_seam_cap_flags_are_read(bt):
    """A full-batch seam solve's per-row cap flags and iterations reach ``cap_hits`` and ``row_iterations``."""
    m = _SeamStub([([True, False, True], [5000, 12, 5000]), ([False, False, True], [3, 4, 5000])])
    tr = cc.Tracer(bt, m, n_rows=3)
    with tr:
        m._solve("hot", np.ones((3, 4)))
        m._solve("cold", np.ones((3, 4)))
    assert tr.cap_hits.tolist() == [1, 0, 2] and tr.row_iterations.tolist() == [5003, 16, 10000]
    assert tr.max_iterations == 5000 and tr.seam_solves == 2 and tr.seam_row_solves == 6
    assert tr.seam_unobserved == 0 and tr.cap_unattributed == 0
    assert "_solve" not in m.__dict__                         # restored


def test_seam_flags_attributed_to_search_rows(bt):
    """A search solve of a subset of loadings charges its flags to those loadings (the search's ``rows``)."""
    m = _SeamStub([([True], [5000]), ([False, True], [7, 9])])
    tr = cc.Tracer(bt, m, n_rows=5)

    def critical_search(rows):          # the tracer finds the loadings in a caller frame of this name
        return m._solve("hot", np.ones((len(rows), 4)))
    with tr:
        tr._steps = np.zeros(5, int)    # as inside Tracer._critical_search
        critical_search(np.array([3]))
        tr._steps = None
        m._solve("hot", np.ones((2, 4)))    # 2 rows of 5, outside a search: not attributable
    assert tr.cap_hits.tolist() == [0, 0, 0, 1, 0] and tr.row_iterations.tolist() == [0, 0, 0, 5000, 0]
    assert tr.cap_unattributed == 1 and tr.iter_unattributed == 16


def test_seam_without_flags_is_not_observable_never_stale(bt):
    """A seam solve that sets no flags makes caps not observable; a flag from an earlier solve is never reused."""
    m = _SeamStub([([True, True], [5000, 5000]), None])
    tr = cc.Tracer(bt, m, n_rows=2)
    with tr:
        m._solve("hot", np.ones((2, 4)))
        m._solve("hot", np.ones((2, 4)))                     # leaves no flags: the capped ones must not be read again
    assert tr.seam_unobserved == 1 and tr.cap_hits is None and tr.row_iterations is None and tr.max_iterations is None
    assert tr._cap_hits.tolist() == [1, 1]                   # only the first solve was counted


def test_v13_seam_solve_reports_cap_flag(bt):
    """``default_ga_solve`` returns the seam method's own cap flag (F-0195), None when it sets none."""
    m = _SeamStub([([True], [5000]), ([False], [10]), None])
    solve = cc.default_ga_solve(bt, m)
    assert solve("hot", np.ones((1, 4)))[2] is True
    assert solve("hot", np.ones((1, 4)))[2] is False
    assert solve("cold", np.ones((1, 4)))[2] is None


SEAM = os.path.abspath(os.environ.get("BWR_SEAM_EXPORT", os.path.join(HERE, "L1")))


@pytest.mark.skipif(not os.path.isfile(os.path.join(SEAM, "ssga", "bwr_toy.py")), reason="no seam export")
def test_seam_export_cap_hits_observable_end_to_end(tmp_path, old):
    """``collect`` on a real seam export records cap hits and iterations from the seam flags (no 'not observable').

    The seam export runs in its own process (each export defines ``ssga``). Every seam solve must set
    its flags; the report then has no case whose cap hits are not observable.
    """
    out = str(tmp_path / "seam.npz")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    p = subprocess.run([sys.executable, os.path.join(HERE, "class_check.py"), "collect", "--export", SEAM, "--out", out,
                        "--sets", "regression", "--cases", CASE], env=env, capture_output=True, text=True, timeout=600)
    assert p.returncode == 0, p.stderr
    a, meta = cc.load_run(out)
    info = meta["cases"][CASE]
    assert info["has_seam"] and info["cap_source"].startswith("seam flags")
    assert info["seam_solves"] > 0 and info["seam_unobserved_solves"] == 0 and info["max_iterations"] > 0
    assert a[f"trace/{CASE}/cap_hits"].shape == (info["n_loadings"],)
    assert a[f"trace/{CASE}/row_iterations"].min() > 0
    rep = cc.report(old, (a, meta))
    assert rep["conditions"]["cap_unknown"] == [] and not any("not observable" in s for s in rep["incomplete"])
    assert not os.path.exists(os.path.join(SEAM, "ssga", "__pycache__"))


# --- F-0192: the five modes as 7.5 v6.1 defines them ------------------------------------------------

def test_final_verdict_needs_all_five_modes(step_change, sens):
    """A class S verdict is final only when all five modes give it (7.5 v6.1); otherwise it says it depends on the mode."""
    s = step_change
    rep = cc.report(s["old"], s["new"], s["new_fixed"], s["old_fixed"], sens=sens)
    assert rep["final"]["final"] is False and "depends on the mode" in rep["final"]["verdict"]
    assert "outside under B" in rep["final"]["verdict"] and "Pete" in rep["final"]["verdict"]
    assert rep["headline"]["verdict"] == rep["final"]["verdict"]
    assert cc.final_verdict(ALL5("S")) == dict(final=True, verdict="S", by_mode=ALL5("S"))
    inc = dict(ALL5("S"), A2="S (incomplete: sensitive loadings not determined (no sensitive file))")
    assert cc.final_verdict(inc)["final"] is False and "incomplete" in cc.final_verdict(inc)["verdict"]
    assert cc.final_verdict(dict(ALL5("S"), A2="invalid (cap)"))["final"] is False


def test_rerun_floor_reported_for_every_rerun_mode(step_change, sens, tmp_path):
    """The device check (rerun floor) is reported beside A, A2 and C2, and covers keff and L_efpd too."""
    s = step_change
    rep = cc.report(s["old"], s["new"], s["new_fixed"], s["old_fixed"], sens=sens)
    (dev,) = rep["modeA"]["device_check"]
    assert sorted(dev["used_by"]) == ["A", "A2", "C2"]
    assert set(dev["largest_fraction_of_limit"]) == set(cc.FLOOR_KEYS)
    _, mp = cc.write_report(rep, str(tmp_path))
    assert "Rerun floor (device check)" in open(mp, encoding="utf-8").read()
    # Without the replaced version's rerun the floor is said to be missing, not left out.
    (dev2,) = cc.report(s["old"], s["new"], s["new_fixed"], sens=sens)["modeA"]["device_check"]
    assert dev2["largest_fraction_of_limit"] is None and "no rerun" in dev2["note"]
