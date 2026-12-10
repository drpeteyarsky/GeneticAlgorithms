"""Preset identity (technical spec Section 9, test 10; M4.2a, old path): the ``reference``, ``ssga``,
``afga``, ``cpga`` and ``specpga`` presets, seeds 0 and 1, at full length on the 240 default problem,
give exactly the stored module results (``results/``), field by field with no tolerance.

Decision #16: the ``specpga`` case holds on toybwr 2.1.0 only.  On any other toybwr it is skipped (and not
run): its evaluations reach toybwr 2.1.0's old cap, which toybwr 2.2.0 removed, so its check there is the
S§9.1 statistical match (technical spec Section 9, test 16, at M4.4).  The other four run on every version.

Slow (about 8 minutes with 2 workers on toybwr 2.1.0): runs only with GATOOL_SLOW=1 (tests/gatool/conftest.py).
Stored results and what is compared (the stored layouts differ per module):
* reference (results/ssga-bwr/reference-ga), afga (results/afga), cpga (results/cpga) and specpga
  (results/specpga, toybwr 2.1.0 only): every key of the
  stored ``best`` design that the gatool ``fittest`` design also holds, ``n_A``/``n_B`` against
  ``n_fresh_by_type``, the best genome (the CP genome's ``u`` and ``d`` read from its ``fresh`` record, R12), ``n_eval``, ``ga_best_F`` against ``F_at_selection``, and the
  hall-of-fame F values, and the history's ``best_F`` and ``mean_F`` per generation;
* ssga (results/ssga-bwr): the stored ``final`` and ``fitness_best`` designs against gatool's reported
  and fittest designs (stored F is F_ref, stored F_ss is the selection F), genomes, ``n_eval``, and per
  generation the history's selection-best F_ref and figures and appeal pick (``SSGA_HISTORY``, exact) and
  its ``best_F_ss``, ``mean_F_ss`` and ``app_F_ss`` against gatool's ``best_F``, ``mean_F`` and ``app_F`` to
  1e-9 (the SSGA forms F_ss in another floating-point order: up to 2 ulp differ, F-0122);
* specpga (results/specpga), in addition: the seed's row of ``multiseed_summary.json`` against the fittest
  design, its repair counts and convergence flag, and ``n_eval_by_gen`` of ``pairs_seed<k>.json`` against
  the history's ``n_eval``.
The history's ``n_feasible`` is not compared: spec rev 3 Delta 10 (M4.3a) changed its definition by design
(F-0109).
Run from the repository root:  GATOOL_SLOW=1 python3 -m pytest -q tests/gatool/test_presets.py
"""
import json
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import gatool  # noqa: E402
from toybwr.version import MODEL_VERSION  # noqa: E402

RESULTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "results")
SEEDS = [0, 1]
pytestmark = pytest.mark.slow
#: True when the specpga identity case applies (toybwr 2.1.0 only, decision #16).
SPECPGA_IDENTITY = MODEL_VERSION == "2.1.0"


def stored(*parts):
    """A stored JSON file under results/."""
    with open(os.path.join(RESULTS, *parts)) as f:
        return json.load(f)


def same_keys(b, r):
    """Keys of stored design b that gatool design r also holds and whose values differ (exact)."""
    return [k for k in b if k in r and b[k] != r[k]]


def genome(r):
    """gatool's genome record of design r in the stored modules' form: the CP genome's ``fresh`` part read
    back as ``u`` = fresh["enrichment_wt_pct"] and ``d`` = fresh["n_gd_rods"] (technical spec R12); the
    reference genome's record unchanged."""
    g = r["genome"]
    if "fresh" not in g:
        return g
    return dict(g, u=g["fresh"]["enrichment_wt_pct"], d=g["fresh"]["n_gd_rods"])


def counts_ab(b, r):
    """True if the stored n_A, n_B equal gatool's per-type counts."""
    return (b["n_A"], b["n_B"]) == (r["n_fresh_by_type"]["A"], r["n_fresh_by_type"]["B"])


@pytest.fixture(scope="module")
def runs(tmp_path_factory):
    """Run files of the presets, seeds 0 and 1 ({preset: [record of seed 0, record of seed 1]}); specpga
    only where its identity case applies (SPECPGA_IDENTITY)."""
    out = {}
    for p in ("reference", "afga", "ssga", "cpga") + (("specpga",) if SPECPGA_IDENTITY else ()):
        od = tmp_path_factory.mktemp(p)
        gatool.run(gatool.config(preset=p, seeds=SEEDS, run={"workers": 2, "out": str(od)}))
        out[p] = [json.loads((od / f"run_seed{k}.json").read_text()) for k in SEEDS]
    return out


SKIP_SPECPGA = pytest.mark.skipif(not SPECPGA_IDENTITY, reason=f"decision #16: specpga's identity case holds on "
                                  f"toybwr 2.1.0 only, this is {MODEL_VERSION}; its check is S§9.1 (test 16, M4.4)")


#: stored ssga history key -> gatool history key, compared exactly (test_ssga_preset).
SSGA_HISTORY = {"fit_F_ref": "F_ref_of_best", "fit_L_efpd": "L_efpd", "fit_cost": "cost", "fit_pbpr": "pbpr",
                "fit_sdm": "sdm", "fit_n_fresh": "n_fresh", "n_elite_pairs": "n_elite_pairs",
                "best_appeal": "best_appeal", "app_F_ref": "app_F_ref", "app_appeal": "app_appeal"}


def same_history(st_hist, g_hist, best="best_F", mean="mean_F"):
    """True if the stored history's per-generation best and mean selection F (keys best, mean) equal gatool's
    ``best_F`` and ``mean_F`` exactly, generation by generation (F-0109; ``n_feasible`` left out)."""
    return ([(h[best], h[mean]) for h in st_hist] == [(h["best_F"], h["mean_F"]) for h in g_hist])


@pytest.mark.parametrize("preset,folder", [("reference", ("ssga-bwr", "reference-ga")), ("afga", ("afga",)),
                                           ("cpga", ("cpga",)),
                                           pytest.param("specpga", ("specpga",), marks=SKIP_SPECPGA)])
def test_best_design_presets(runs, preset, folder):
    """reference, afga, cpga, specpga: the fittest design, its genome, n_eval, the GA's best F, the hall of
    fame and the per-generation best and mean F of the history."""
    for k, g in zip(SEEDS, runs[preset]):
        st = stored(*folder, f"run_seed{k}.json")
        b, r = st["best"], g["fittest"]
        assert len([x for x in b if x in r]) >= 18
        assert same_keys(b, r) == [], (preset, k)
        assert counts_ab(b, r)
        assert st["best_genome"] == {x: genome(r)[x] for x in st["best_genome"]}
        assert st["n_eval"] == g["n_eval"] and st["ga_best_F"] == r["F_at_selection"]
        assert [h["F"] for h in st["hof"]] == [h["F"] for h in g["hof"]]
        assert len(st["history"]) == len(g["history"]) and same_history(st["history"], g["history"]), (preset, k)


def test_ssga_preset(runs):
    """ssga: reported (stored final) and fittest (stored fitness_best) designs and genomes, n_eval."""
    for k, g in zip(SEEDS, runs["ssga"]):
        st = stored("ssga-bwr", f"run_seed{k}.json")
        for sk, gk in (("final", "reported"), ("fitness_best", "fittest")):
            b, r = st[sk], g[gk]
            assert same_keys({x: v for x, v in b.items() if x != "F"}, r) == [], (k, sk)
            assert b["F"] == r["F_ref"] and b["F_ss"] == r["F"] and b["appeal"] == r["appeal"] and counts_ab(b, r)
            assert st[sk + "_genome"] == {x: genome(r)[x] for x in st[sk + "_genome"]}
        assert st["n_eval"] == g["n_eval"]
        sh, gh = st["history"], g["history"]
        assert len(sh) == len(gh)
        # exact: the selection-best design's F_ref and figures, and the appeal pick, per generation
        assert [[h[x] for x in SSGA_HISTORY] for h in sh] == [[h[SSGA_HISTORY[x]] for x in SSGA_HISTORY] for h in gh], k
        # shortcut: the selection F (stored F_ss) is compared to 1e-9, not bit for bit: ssga_bwr.scores forms
        # F_ss = F + W_COST * f_cost (the cost term added and taken off again) while gatool sums the terms without
        # it, so up to 2 ulp (2.3e-13) differ in some generations (F-0122); exact again if fom follows that order
        for a, b in (("best_F_ss", "best_F"), ("mean_F_ss", "mean_F"), ("app_F_ss", "app_F")):
            assert [h[a] for h in sh] == pytest.approx([h[b] for h in gh], rel=0, abs=1e-9), (k, a)


@SKIP_SPECPGA
def test_specpga_preset(runs):
    """specpga: the stored per-seed summary row, repair counts and evaluation counts per generation."""
    rows = {r["seed"]: r for r in stored("specpga", "multiseed_summary.json")}
    for k, g in zip(SEEDS, runs["specpga"]):
        row, r = rows[k], g["fittest"]
        assert len([x for x in row if x in r]) >= 20
        assert same_keys(row, r) == [] and counts_ab(row, r)
        assert all(row[x] == r["repairs"][x] for x in ("n_rep_once", "n_rep_r2", "n_r2_fill", "n_fallback"))
        assert row["converged"] == r["express_converged"] and row["n_eval"] == g["n_eval"]
        assert stored("specpga", f"pairs_seed{k}.json")["n_eval_by_gen"] == [h["n_eval"] for h in g["history"]]
