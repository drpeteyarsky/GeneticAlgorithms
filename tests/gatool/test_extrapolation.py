"""Extrapolation flags (technical spec Section 9, test 14; M4.3b; Sections 3.3 and 6, delta 9.3 and 9.4).

* ``efpd_extrapolated`` of the reported and fittest designs equals toybwr's ``L_extrapolated`` of the design's
  last scored cycle (560 core, whose reference pattern is past the window, and a synthetic file whose shorter
  window puts many loadings past it); the 560 reference pattern's own evaluation is flagged.
* On a model whose result has no ``L_extrapolated`` (a stub standing for toybwr 2.0.0 or 2.1.0), the flag is
  toybwr's condition ``keff[:, -1] >= m.k_target``: true at or above the target, false below it (F-0081,
  option 2), and a whole run gives the same flags as on toybwr 2.2.0.
* The flag is never null; the summary's ``n_efpd_extrapolated`` counts the reported designs with it.
* toybwr's ``L_extrap_efpd`` equals ``L_efpd - window_efpd`` within 1e-6 EFPD where flagged and is 0
  elsewhere (the tool does not record it, technical alternative 17).
* ``window(m)`` follows ``n_steps`` and ``dE`` (7 and 11 steps; a data file with 6 steps), and every run file
  records it as ``window_efpd``; no cap key or count exists.

The 2.2.0 cases are skipped on a toybwr before 2.2.0 (no ``L_extrapolated``); the stub case runs on any version.
Run from the repository root:  python3 -m pytest -q tests/gatool/test_extrapolation.py
"""
import json
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import gatool  # noqa: E402
from gatool import compare, fom, runner  # noqa: E402
from ssga import reference_ga as R  # noqa: E402
from toybwr import ToyBWR  # noqa: E402
from toybwr.model import core_data_path  # noqa: E402
from toybwr.version import MODEL_VERSION  # noqa: E402

SHORT = {"pop_size": 10, "n_gen": 3, "n_cycles": 2}
#: toybwr 2.2.0 and later give L_extrapolated in every evaluation result ([B7] (f)).
HAS_FLAG = tuple(int(x) for x in MODEL_VERSION.split(".")[:3]) >= (2, 2, 0)
needs_220 = pytest.mark.skipif(not HAS_FLAG, reason="toybwr before 2.2.0: no L_extrapolated in the result")


def short_steps_file(tmp_path, n_steps=6):
    """A synthetic data file: the released 240 file with ``cycle.n_steps`` = n_steps and ``cycle.target_EFPD``
    = 560 (the target must lie inside the window: 586.96 EFPD with 6 steps), so about half of random loadings
    are past the window.  Returns its path (str)."""
    with open(core_data_path(240)) as f:
        d = json.load(f)
    d["cycle"]["n_steps"] = n_steps
    d["cycle"]["target_EFPD"] = 560.0
    p = tmp_path / f"bwr_toy_data_240_{n_steps}steps.json"
    p.write_text(json.dumps(d))
    return str(p)


def run_with_raw(tmp_path, monkeypatch, run, drop_flag=False, seeds=(0, 1), variant="ref"):
    """Run the short configuration of ``variant`` in this process and pair each reported and fittest design with the raw
    ``evaluate_loading`` result of its last scored cycle.

    ``runner._design`` evaluates the design alone (``component.report``); its last ``evaluate_loading`` call
    is the design's last scored cycle, so a wrapper of ``ToyBWR.evaluate_loading`` captures that result.
    With drop_flag, the wrapper removes ``L_extrapolated`` and ``L_extrap_efpd`` from every result, as a
    toybwr before 2.2.0 gives it.

    Returns:
        (pairs, out): pairs is a list of (design record as written, raw result of one row) for every design
        written; out is the run folder.
    """
    calls, pairs = [], []
    real_eval, real_design = ToyBWR.evaluate_loading, runner._design

    def evaluate_loading(self, *a, **k):
        r = real_eval(self, *a, **k)
        if drop_flag:
            r = {x: v for x, v in r.items() if x not in ("L_extrapolated", "L_extrap_efpd")}
        calls.append((self, r))
        return r

    def design(model, comp, g, r_ga, ss):
        d = real_design(model, comp, g, r_ga, ss)
        pairs.append((d, calls[-1]))
        return d
    monkeypatch.setattr(ToyBWR, "evaluate_loading", evaluate_loading)
    monkeypatch.setattr(runner, "_design", design)
    out = tmp_path / ("stub" if drop_flag else "run")
    gatool.run(gatool.config(variant=variant, seeds=list(seeds), ga=SHORT, run=dict(run, workers=1, out=str(out))))
    monkeypatch.setattr(ToyBWR, "evaluate_loading", real_eval)
    monkeypatch.setattr(runner, "_design", real_design)
    return pairs, out


def records(out, seeds=(0, 1)):
    """The JSON run files of the seeds in folder out."""
    return [json.loads((out / f"run_seed{s}.json").read_text()) for s in seeds]


# the flag equals toybwr's L_extrapolated ------------------------------------------------------------
@needs_220
def test_reference_pattern_560_flagged():
    """The 560 reference pattern (one cycle of the reference genome) is past the window and flagged: the fitness
    gives toybwr's ``L_extrapolated`` (true), and ``L_extrap_efpd`` = ``L_efpd - window_efpd`` > 0."""
    m = ToyBWR(core_data_path(560))
    lay = R.Layout(m)
    got = {}

    def grab(mm, r):
        got["r"], got["f"] = r, fom.make_fitness(gatool.settings.DEFAULTS["fom"], mm)(mm, r)
        return R.fitness_terms(mm, r)
    R.evaluate_population(lay, [R.reference_genome(lay)], 1, fitness=grab)
    r, f = got["r"], got["f"]
    assert bool(r["L_extrapolated"][0]) and f["efpd_extrapolated"][0] == 1.0
    assert r["L_efpd"][0] > fom.window(m)
    assert r["L_extrap_efpd"][0] == pytest.approx(r["L_efpd"][0] - fom.window(m), abs=1e-6)


@needs_220
@pytest.mark.parametrize("where,variant", [("core560", "ref"), ("core560", "cp"), ("synthetic", "ref"),
                                           ("synthetic", "cp")])
def test_flag_equals_toybwr(tmp_path, monkeypatch, where, variant):
    """Reported and fittest designs: ``efpd_extrapolated`` (a bool, never null) equals toybwr's
    ``L_extrapolated`` of their last scored cycle; ``L_extrap_efpd`` is ``L_efpd - window_efpd`` where flagged
    and 0 elsewhere; the summary counts the flagged reported designs.  The synthetic file (6 steps) gives
    flagged designs (the 560 core's short runs give unflagged ones); both genomes."""
    run = {"core": 560} if where == "core560" else {"data": short_steps_file(tmp_path)}
    pairs, out = run_with_raw(tmp_path, monkeypatch, run, variant=variant)
    assert len(pairs) == 4                                   # reported and fittest of two seeds
    win = records(out)[0]["window_efpd"]
    for d, (m, r) in pairs:
        assert isinstance(d["efpd_extrapolated"], bool)
        assert d["efpd_extrapolated"] == bool(r["L_extrapolated"][0])
        assert d["L_efpd"] == float(r["L_efpd"][0]) and win == fom.window(m)
        want = r["L_efpd"][0] - win if r["L_extrapolated"][0] else 0.0
        assert r["L_extrap_efpd"][0] == pytest.approx(want, abs=1e-6)
    recs = records(out)
    for rec in recs:
        for k in ("reported", "fittest"):
            assert isinstance(rec[k]["efpd_extrapolated"], bool)
    summ = json.loads((out / "summary.json").read_text())
    assert summ["n_efpd_extrapolated"] == sum(rec["reported"]["efpd_extrapolated"] for rec in recs)
    assert [x["efpd_extrapolated"] for x in summ["rows"]] == [rec["reported"]["efpd_extrapolated"] for rec in recs]
    if where == "synthetic":
        assert summ["n_efpd_extrapolated"] >= 1
    text = compare.compare([f"G={out}"])                      # compare's count and marks follow (test 15)
    lines = text.splitlines()
    i = lines.index([x for x in lines if x.startswith("Reported designs with a cycle length extrapolated")][0])
    assert lines[i + 1].split()[-3:] == [str(summ["n_efpd_extrapolated"]), "of", "2"]     # "G *": W3 mark
    for rec in recs:
        line = [x for x in lines if x.startswith(f"  seed {rec['seed']}:")][0]
        assert line.endswith("[x]") == rec["reported"]["efpd_extrapolated"]


@needs_220
def test_extrap_efpd_over_population(tmp_path):
    """Over 40 random reference genomes on the synthetic 6-step file (flagged and unflagged loadings):
    the fitness flag equals ``L_extrapolated`` and toybwr's condition, and ``L_extrap_efpd`` is
    ``L_efpd - window_efpd`` within 1e-6 EFPD where flagged and exactly 0 elsewhere."""
    m = ToyBWR(short_steps_file(tmp_path))
    lay = R.Layout(m)
    rng = np.random.default_rng(5)
    got = {}

    def grab(mm, r):
        got["r"], got["f"] = r, fom.make_fitness(gatool.settings.DEFAULTS["fom"], mm)(mm, r)
        return R.fitness_terms(mm, r)
    R.evaluate_population(lay, [R.random_genome(lay, rng) for _ in range(40)], 2, fitness=grab)
    r, f = got["r"], got["f"]
    flag = np.asarray(r["L_extrapolated"], bool)
    assert 0 < flag.sum() < len(flag)
    assert np.array_equal(f["efpd_extrapolated"], flag.astype(float))
    assert np.array_equal(flag, r["keff"][:, -1] >= m.k_target)
    win = fom.window(m)
    assert np.allclose(r["L_extrap_efpd"][flag], r["L_efpd"][flag] - win, rtol=0, atol=1e-6)
    assert np.all(r["L_extrap_efpd"][~flag] == 0.0)


# the k-eff fallback on a toybwr before 2.2.0 (F-0081, option 2) -------------------------------------
def test_fallback_stub_rows():
    """A result with no ``L_extrapolated`` (toybwr 2.0.0 or 2.1.0) is flagged by ``keff[:, -1] >= k_target``:
    true at and above the target, false below it; never None."""
    class Stub:
        k_target = 1.0
    keff = np.array([[1.2, 1.1, 1.0005], [1.2, 1.05, 1.0], [1.2, 1.0, 0.9995]])
    got = fom.extrapolated(Stub(), {"keff": keff})
    assert got.dtype == bool and got.tolist() == [True, True, False]
    # toybwr's own flag wins where the result has it
    assert fom.extrapolated(Stub(), {"keff": keff, fom.EXTRAPOLATED_KEY: np.array([False, False, True])}).tolist() \
        == [False, False, True]
    assert fom.EXTRAPOLATED_KEY == "L_extrapolated"


def test_fallback_run_matches(tmp_path, monkeypatch):
    """A whole run on a model whose results lack ``L_extrapolated`` (the stub of a toybwr before 2.2.0) flags
    each reported and fittest design by toybwr's condition on its last scored cycle; on toybwr 2.2.0 the flags
    equal those of the same run with the real flag, and so does every other number of the run files."""
    run = {"data": short_steps_file(tmp_path)}
    pairs, out = run_with_raw(tmp_path, monkeypatch, run, drop_flag=True)
    for d, (m, r) in pairs:
        assert "L_extrapolated" not in r
        assert d["efpd_extrapolated"] is bool(r["keff"][0, -1] >= m.k_target)
    if not HAS_FLAG:
        return
    _, out2 = run_with_raw(tmp_path, monkeypatch, run)
    for a, b in zip(records(out), records(out2)):
        for x in (a, b):
            x.pop("time_s")
            x["config"]["run"].pop("out")
        assert a == b


# the window and no cap --------------------------------------------------------------------------------
def test_window_follows_steps(tmp_path):
    """``window(m)`` = n_steps * dE * efpd_per_gwdt: 684.78 EFPD with the released file's 7 steps, 11 steps on
    a selection with a library type, 6 steps on a modified file."""
    m = ToyBWR()
    assert m.n_steps == 7 and fom.window(m) == pytest.approx(684.7826, abs=1e-4)
    lib = ToyBWR(core_data_path(240), fresh_types=["E45G4"]) if hasattr(m, "fresh_types") else None
    if lib is not None:
        assert lib.n_steps == 11 and fom.window(lib) == pytest.approx(1076.0870, abs=1e-4)
    m6 = ToyBWR(short_steps_file(tmp_path))
    assert m6.n_steps == 6 and fom.window(m6) == 6 * m6.dE * m6.efpd_per_gwdt


def test_window_in_run_file_and_no_cap(tmp_path):
    """Every run file records ``window_efpd`` of the problem's model, the text report names it, and no key of
    the run file or the summary mentions a cap."""
    out = tmp_path / "run"
    p = short_steps_file(tmp_path)
    gatool.run(gatool.config(variant="cp", seeds=[0], ga=SHORT, run={"workers": 1, "out": str(out), "data": p}))
    rec = records(out, (0,))[0]
    assert rec["window_efpd"] == fom.window(ToyBWR(p))
    assert "depletion window ends at 586.96 EFPD" in (out / "run_seed0.txt").read_text()

    def keys(x):
        if isinstance(x, dict):
            return set(x) | set().union(*(keys(v) for v in x.values()))
        if isinstance(x, list):
            return set().union(*(keys(v) for v in x)) if x else set()
        return set()
    summ = json.loads((out / "summary.json").read_text())
    assert not [k for k in keys(rec) | keys(summ) if "cap" in k.lower()]
    assert "L_extrap_efpd" not in keys(rec)
