"""Test plan tests T21 to T37 (TEST-PLAN-001 v5, Section 5) and the coverage-gap tests of P-1 step 3.

Written by the Test Engineer at M5 (D-0010), from the outside: the command line (``python -m gatool``), the
Python interface (``gatool.config``, ``gatool.run``), run files, summaries and comparisons.  Where a row of the
plan needs a callable the technical layer names (T§3.4, T§6), the test uses that name and nothing else.

Each test's docstring starts with its test-plan id, so that P-1 step 2 can map ids to pytest node ids:
  T21 to T37   the tests the plan adds (Section 5);
  ED-8, ED-9   the even first-generation draw's checks that no earlier test asserted (P-1 step 3 gaps);
  T5           "batch-map rule 3 never fires with the periphery on" (P-1 step 3 gap; inside T27's test).
Tests marked ``slow`` run only with GATOOL_SLOW=1 (``tests/gatool/conftest.py``).

Run from the repository root:  python3 -m pytest -q tests/gatool/test_plan_m5.py
Assumes: the repository's own ``toybwr/`` is the frozen toybwr 2.2.0; the BLAS thread variables are set by
``import gatool``.  The git checks (T34, T35, T36) skip when the checkout has no git history of the commits
they name.
"""
import ast
import contextlib
import copy
import io
import itertools
import json
import os
import statistics as st
import subprocess
import sys

import numpy as np
import pytest

SRC = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, SRC)
import gatool  # noqa: E402  (before numpy is used: one BLAS thread)
from gatool import cli  # noqa: E402
from gatool.runner import prepare  # noqa: E402
from toybwr import ToyBWR  # noqa: E402
from toybwr.model import core_data_path  # noqa: E402

SHORT = {"pop_size": 10, "n_gen": 3, "n_cycles": 2}        # S§8.3 item 3's short configuration
VALID = ["ref", "cp", "af", "ss", "cp+spe", "cp+af", "cp+ss", "af+ss", "cp+af+ss", "cp+af+spe", "cp+ss+spe",
         "cp+af+ss+spe"]                                      # S-Table 2 rows 1 to 12, in the order `list` gives
REJECTED = ["spe", "af+spe", "ss+spe", "af+ss+spe"]          # rows 13 to 16 (E1)
PRESETS = {"reference": "ref", "cpga": "cp", "afga": "af", "ssga": "ss", "specpga": "cp+spe"}
TOKEN_ORDER = ("cp", "af", "ss", "spe")                      # S§3's order of the variant tokens
REF_COST = {240: 28.8, 560: 67.2, 764: 91.2}                 # M$ per quarter core (T24; B-3.11)
TARGET = 620.0                                               # EFPD (T24, T32)
M45 = "73bf5bc96c2fc9827e382d15fbe3c0326798d35d"            # the M4.5 commit (code under test)
TOYBWR_220 = "576c314"                                       # toybwr 2.2.0 release commit (frozen toybwr)


# ------------------------------------------------------------------------------------------------ helpers
def short(out, variant="ref", seeds=(0,), **sections):
    """The short configuration as a ``gatool.config`` user dict.

    Args:
        out: output folder (path-like).
        variant: combination name.
        seeds: seeds to run.
        **sections: more sections ({"ga": {...}, "spe": {...}, ...}); ``ga`` is merged over SHORT and an
            ``spe`` run gets its debut at generation 2 unless ``spe.debuts`` is given.
    Returns:
        The user configuration (dict).
    """
    sections = copy.deepcopy(sections)
    sections["ga"] = dict(SHORT, **sections.get("ga", {}))
    if "spe" in variant.split("+"):
        sections["spe"] = dict({"debuts": [2]}, **sections.get("spe", {}))
    run = dict({"workers": 1, "out": str(out)}, **sections.pop("run", {}))
    return gatool.config(variant=variant, seeds=list(seeds), run=run, **sections)


def gat(*argv):
    """Run ``python -m gatool <argv>`` in this process.

    Returns:
        (exit code, stdout text, stderr text).
    """
    o, e = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(o), contextlib.redirect_stderr(e):
        code = cli.main([str(a) for a in argv])
    return code, o.getvalue(), e.getvalue()


def checked(*argv):
    """``gatool check <argv>``: exit code, printed warning codes, the printed hash and resolved configuration.

    Returns:
        (code, warning codes (list of str), hash or None, configuration dict or None, stdout + stderr).
    Assumes ``check`` prints "config hash: <h>" and then the configuration as JSON (``gatool check``).
    """
    code, out, err = gat("check", *argv)
    warns = [ln.split()[1].rstrip(":") for ln in (out + err).splitlines() if ln.startswith("warning ")]
    h = cfg = None
    lines = out.splitlines()
    for i, ln in enumerate(lines):
        if ln.startswith("config hash: "):
            h = ln.split(": ", 1)[1].strip()
            cfg = json.loads("\n".join(lines[i + 1:]))
            break
    return code, warns, h, cfg, out + err


def rec(folder, seed=0):
    """The JSON run file of one seed in ``folder``."""
    with open(os.path.join(str(folder), f"run_seed{seed}.json")) as f:
        return json.load(f)


def designs(r):
    """The recorded designs of a run file that carry the figures: (name, dict) for reported and fittest."""
    return [("reported", r["reported"]), ("fittest", r["fittest"])]


def git_ok(*commits):
    """True when SRC is a git work tree that knows every commit given (for T34 to T36)."""
    try:
        for c in commits:
            subprocess.run(["git", "-C", SRC, "cat-file", "-e", c + "^{commit}"], check=True, capture_output=True)
        return True
    except (OSError, subprocess.CalledProcessError):
        return False


def git_diff_empty(base, *paths):
    """True when ``git diff --quiet <base> -- <paths>`` (working tree against base) exits 0."""
    p = subprocess.run(["git", "-C", SRC, "diff", "--quiet", base, "--", *paths], capture_output=True)
    return p.returncode == 0


def library_pair(core):
    """Two library fresh types of the core's released data file (the first two marked library)."""
    with open(core_data_path(core)) as f:
        ft = json.load(f)["fuel_types"]
    return [t for t, v in ft.items() if v.get("library")][:2]


def sdm_min(core):
    """SDM_min of the core's released data file (``limits``)."""
    with open(core_data_path(core)) as f:
        return json.load(f)["limits"]["SDM_min"]


# ------------------------------------------------------------------------------------------------ T21
def test_t21_list():
    """T21 (B-2.1, B-3.2; AC-1; UC-002): ``gatool list`` exits 0 and prints the four axes, the five presets, the
    figures of merit and the 16 combinations of S-Table 2, rows 13 to 16 marked rejected with E1."""
    code, out, _ = gat("list")
    assert code == 0
    for axis in ("genome (ref | cp)", "fitness form (linear | af)", "mating (roulette | ss)",
                 "schedule (single | spe)"):
        assert axis in out
    for p, v in PRESETS.items():
        assert f"{p} = {v}" in out
    for fig in ("k", "pbpr", "sdm", "eoc", "cost", "cost_per_efpd"):
        assert any(ln.split()[:1] == [fig] for ln in out.splitlines()), fig
    rows = {}
    for ln in out.splitlines():
        parts = ln.split()
        if len(parts) >= 3 and parts[0].isdigit():
            rows[int(parts[0])] = (parts[1], " ".join(parts[2:]))
    assert sorted(rows) == list(range(1, 17))
    assert [rows[i][0] for i in range(1, 13)] == VALID
    assert [rows[i][0] for i in range(13, 17)] == REJECTED
    for i in range(1, 13):
        assert "rejected" not in rows[i][1]
    for i in range(13, 17):
        assert "rejected" in rows[i][1] and "E1" in rows[i][1]


# ------------------------------------------------------------------------------------------------ T22
def _drop_out(cfg):
    """Configuration without ``run.out`` (a default output folder may carry the date)."""
    c = copy.deepcopy(cfg)
    c["run"].pop("out", None)
    return c


def test_t22_entry_points_agree(tmp_path):
    """T22 (B-2.1, B-2.2, B-2.3, B-2.7; AC-1; UC-001, UC-003): the same configuration as a TOML file, as keyword
    arguments to ``gatool.config``, as ``--set`` overrides and with ``--fresh-types`` resolves to equal
    configurations and hashes."""
    sel = library_pair(240)
    toml = tmp_path / "cfg.toml"
    toml.write_text('[run]\nvariant = "cp+ss"\n[ga]\nn_gen = 5\n[ss]\ntop_k_elite = 5\n'
                    f'[fuel]\nfresh_types = {json.dumps(sel)}\n')
    a = checked(toml)
    b = checked("--variant", "cp+ss", "--set", "ga.n_gen=5", "--set", "ss.top_k_elite=5", "--fresh-types",
                ",".join(sel))
    c = checked("--variant", "cp+ss", "--set", "ga.n_gen=5", "--set", "ss.top_k_elite=5", "--set",
                f"fuel.fresh_types={json.dumps(sel)}")
    for x in (a, b, c):
        assert x[0] == 0, x[4]
    cfg_py, _, _ = prepare(gatool.config(variant="cp+ss", ga={"n_gen": 5}, ss={"top_k_elite": 5},
                                         fuel={"fresh_types": sel}), check_out=False)
    from gatool.settings import config_hash
    assert a[2] == b[2] == c[2] == config_hash(cfg_py)
    assert _drop_out(a[3]) == _drop_out(b[3]) == _drop_out(c[3]) == _drop_out(json.loads(json.dumps(cfg_py)))


def test_t22_preset_with_override():
    """T22 (B-2.2, B-5.19): ``--preset ssga --set ss.top_k_elite=5`` keeps the preset's other values and warns
    W3; the preset alone gives no W3."""
    code0, w0, _, cfg0, txt0 = checked("--preset", "ssga")
    code1, w1, _, cfg1, txt1 = checked("--preset", "ssga", "--set", "ss.top_k_elite=5")
    assert code0 == 0 and code1 == 0, (txt0, txt1)
    assert "W3" not in w0 and w1.count("W3") == 1
    assert cfg1["ss"]["top_k_elite"] == 5
    c0, c1 = _drop_out(cfg0), _drop_out(cfg1)
    c1["ss"]["top_k_elite"] = c0["ss"]["top_k_elite"]
    assert c0 == c1


def test_t22_token_order():
    """T22 (B-2.1; S§3): every order of the tokens of the 12 valid combinations.  S§3 names the variant in the
    order cp, af, ss, spe but does not say whether another order is accepted or refused, so this test records
    what the tool does and checks only that it never runs a different combination: an accepted order resolves
    to the canonical name with the canonical configuration hash; a refused one exits 2."""
    seen = {}
    for name in VALID:
        toks = name.split("+")
        _, _, h_can, cfg_can, txt = checked("--variant", name)
        assert cfg_can["run"]["variant"] == name, txt
        assert name == "ref" or toks == sorted(toks, key=TOKEN_ORDER.index)
        for perm in itertools.permutations(toks):
            alt = "+".join(perm)
            code, _, h, cfg, txt = checked("--variant", alt)
            if code == 2:
                seen[alt] = "refused"
                continue
            assert code == 0, txt
            assert cfg["run"]["variant"] == name and h == h_can, (alt, txt)
            seen[alt] = f"accepted as {name}"
    print("T22 token order:", json.dumps(seen))


# ------------------------------------------------------------------------------------------------ T23
@pytest.mark.parametrize("how,name", [("variant", v) for v in VALID] + [("preset", p) for p in PRESETS])
def test_t23_defaults(how, name):
    """T23 (B-2.5, B-2.6, B-2.9, B-2.10; AC-1, AC-4; UC-001, UC-003): ``check`` on an empty configuration of each
    variant and preset.  ``run.seeds`` = 0 to 9; ``run.workers`` = 1 (UC-001: forgetting --workers runs on one
    process); ``cp.fresh_gene`` = "loading" in every ``cp`` configuration and "enrichment_gd" in ``cpga`` and
    ``specpga``; ``[fuel.A]`` = (4.2, 8) and ``[fuel.B]`` = (3.6, 5) with no loadings.  The module defaults that
    T§5 row 1a says every default equals (the ``ssga`` modules' constants) are compared too: the GA, the
    reference fitness floor, the CP genome's D_max and initial dr, the SS and SPE settings.  S-Tables 3 to 10
    themselves are not among my inputs (test plan Section 12 item 3)."""
    from ssga import cpga as C
    from ssga import reference_ga as R
    from ssga import specpga as P
    from ssga import ssga_bwr as S
    code, warns, _, cfg, txt = checked(f"--{how}", name)
    assert code == 0, txt
    variant = cfg["run"]["variant"]
    toks = variant.split("+")
    assert cfg["run"]["seeds"] == list(range(10)) and cfg["run"]["workers"] == 1
    assert cfg["fuel"]["A"] == {"enrichment_wt_pct": 4.2, "n_gd_rods": 8}
    assert cfg["fuel"]["B"] == {"enrichment_wt_pct": 3.6, "n_gd_rods": 5}
    ga = cfg["ga"]
    assert (ga["pop_size"], ga["n_gen"], ga["p_cross"], ga["p_mut"], ga["n_hof"], ga["n_cycles"]) == (
        R.POP_SIZE, R.N_GEN, R.P_CROSS, R.P_MUT, R.N_HOF, R.N_CYCLES)
    assert cfg["fom"]["f_floor"] == R.F_FLOOR
    if "cp" in toks:
        expect = "enrichment_gd" if (how == "preset" and name in ("cpga", "specpga")) else "loading"
        assert cfg["cp"]["fresh_gene"] == expect
        assert cfg["cp"]["dmax"] == C.DMAX_FROZEN and cfg["cp"]["dr_init"] == C.DR_INIT
    else:
        assert cfg["ref"]["relax"] == R.RELAX
    if "ss" in toks:
        s = cfg["ss"]
        assert (s["top_k_elite"], s["top_k_final"], s["p_elite"], s["k_mate"], s["rest_k"]) == (
            S.TOP_K, S.TOP_K, S.P_ELITE, S.K_MATE, S.REST_K)
    if "spe" in toks:
        assert [tuple(x) for x in cfg["spe"]["stages"]] == [tuple(x) for x in P.STAGES]
        assert tuple(cfg["spe"]["debuts"]) == tuple(P.DEBUTS)
        assert cfg["spe"]["frozen_design"] == P.DEFAULT_DESIGN
    assert "W3" not in warns


# ------------------------------------------------------------------------------------------------ T24
@pytest.mark.parametrize("core", [240, 560, 764])
@pytest.mark.parametrize("variant", ["ref", "cp"])
def test_t24_per_core_normalizations(tmp_path, core, variant):
    """T24 (B-3.11, B-3.20; AC-1, AC-5; UC-002, UC-004): short runs on each core, with and without a library
    selection.  In every run file the reference cost (cost / f_cost) is 28.8, 67.2 and 91.2 M$ per quarter
    core, and the target (L_efpd / f_eoc) is 620 EFPD, equal with and without the selection."""
    seen = []
    for sel in (None, library_pair(core)):
        sec = {} if sel is None else {"fuel": {"fresh_types": sel}}
        out = tmp_path / ("sel" if sel else "default")
        gatool.run(short(out, variant, run={"core": core}, **sec))
        r = rec(out)
        if sel:
            assert ".types." in r["model_version"]
        for _, d in designs(r):
            ref_cost, tgt = d["cost"] / d["f_cost"], d["L_efpd"] / d["f_eoc"]
            assert ref_cost == pytest.approx(REF_COST[core], rel=1e-12)
            assert tgt == pytest.approx(TARGET, rel=1e-12)
            seen.append((round(ref_cost, 9), round(tgt, 9)))
    assert len(set(seen)) == 1


# ------------------------------------------------------------------------------------------------ T25
def _roles(cfg):
    """Each figure's role in a resolved configuration."""
    return {f: cfg["fom"][f]["role"] for f in ("k", "pbpr", "sdm", "eoc", "cost", "cost_per_efpd")}


@pytest.mark.parametrize("change", [{}, {"sdm": {"role": "appeal"}}, {"pbpr": {"form": "linear"}},
                                    {"eoc": {"role": "both"}}])
def test_t25_table_decides_fitness_and_appeal(tmp_path, change):
    """T25 (B-3.3, B-3.4; AC-1; UC-002): ``af+ss`` with a figure moved by the table.  Whatever the form, the
    figures-of-merit table decides fitness and appeal: for the reported and fittest designs, F = f0 + the sum of
    the terms whose role is fitness or both, and the appeal = the sum of the terms whose role is appeal or both
    (to 1e-9).  W5 itself is T1.c's (B-5.21)."""
    out = tmp_path / "run"
    gatool.run(short(out, "af+ss", seeds=(0, 1), fom=change))
    for k in (0, 1):
        r = rec(out, k)
        cfg = r["config"]
        roles = _roles(cfg)
        for f, ch in change.items():
            for key, val in ch.items():
                assert cfg["fom"][f][key] == val
        if not change:
            assert cfg["fom"]["pbpr"]["form"] == "asym" and cfg["fom"]["sdm"]["form"] == "asym"
            assert roles["cost"] == "off" and roles["cost_per_efpd"] == "appeal"
        for _, d in designs(r):
            t = d["terms"]
            F = cfg["fom"]["f0"] + sum(t[f] for f, ro in roles.items() if ro in ("fitness", "both"))
            A = sum(t[f] for f, ro in roles.items() if ro in ("appeal", "both"))
            assert d["F"] == pytest.approx(F, abs=1e-9)
            assert d["appeal"] == pytest.approx(A, abs=1e-9)


def test_t25_cp_ss_runs(tmp_path):
    """T25 (B-3.3): ``cp+ss`` completes; SS selection is recorded in the resolved configuration (the ``ss``
    section) and in the history (the appeal pick of every generation)."""
    out = tmp_path / "run"
    rows = gatool.run(short(out, "cp+ss", seeds=(0, 1)))
    assert all("error" not in x for x in rows)
    for k in (0, 1):
        r = rec(out, k)
        assert r["variant"] == "cp+ss" and set(r["config"]["ss"]) >= {"top_k_elite", "top_k_final", "p_elite",
                                                                      "k_mate", "rest_k"}
        assert all("app_F" in h and "best_appeal" in h for h in r["history"])
        assert r["reported"]["valid"] and r["fittest"]["valid"]


@pytest.mark.parametrize("parent", ["fitness_elite", "both"])
def test_t25_debut_keeps_both_elites(tmp_path, parent):
    """T25 (B-3.5): ``cp+ss+spe`` with ``spe.debut_parent`` at its default and ``both`` (short configuration,
    debut at 2, seeds 0 to 4).  At the debut generation the history's best selection fitness and best appeal
    do not fall below the previous generation's (both elites kept unchanged; the closest outside view the run
    file gives, test plan Section 12 item 3)."""
    out = tmp_path / "run"
    gatool.run(short(out, "cp+ss+spe", seeds=range(5), ga={"n_gen": 4}, spe={"debut_parent": parent}))
    for k in range(5):
        h = rec(out, k)["history"]
        deb = [x["gen"] for x in h if x["debut"]]
        assert deb == [2]
        g = h[2]
        assert g["best_F"] >= h[1]["best_F"], (k, g["best_F"], h[1]["best_F"])
        assert g["best_appeal"] >= h[1]["best_appeal"], (k, g["best_appeal"], h[1]["best_appeal"])


# ------------------------------------------------------------------------------------------------ T26
@pytest.mark.parametrize("spe", [
    {"stages": [["fresh"], ["move", "fresh", "dmax"]]},
    {"stages": [["move"], ["move", "fresh", "dmax"]]},
    {"frozen_move": "shared"},
    {"frozen_move": "zero"},
    {"stages": [["fresh"], ["move", "fresh", "dmax"]], "frozen_move": "zero"},
])
def test_t26_spe_schedule_forms(tmp_path, spe):
    """T26 (B-3.16; AC-1; UC-003): SPE schedules with the fresh slice first and the move slice first, and
    ``spe.frozen_move`` shared and zero, each complete; the history's stage is 0 before the debut and 1 from it,
    and its debut flag is set at the debut generation only; the run file records the schedule."""
    out = tmp_path / "run"
    rows = gatool.run(short(out, "cp+spe", seeds=(0, 1), ga={"n_gen": 4}, spe=spe))
    assert all("error" not in x for x in rows)
    for k in (0, 1):
        r = rec(out, k)
        if "stages" in spe:
            assert r["stages"] == spe["stages"] == r["config"]["spe"]["stages"]
        assert r["config"]["spe"]["frozen_move"] == spe.get("frozen_move", "shared")
        assert r["debuts"] == [2]
        for x in r["history"]:
            assert x["stage"] == (0 if x["gen"] < 2 else 1)
            assert x["debut"] == (x["gen"] == 2)
        assert r["reported"]["valid"]


# ------------------------------------------------------------------------------------------------ T27 (and T5)
@pytest.mark.parametrize("core", [240, 560, 764])
def test_t27_rule3_periphery_off_and_t5_on(core):
    """T27 (B-3.13; AC-1, AC-9; UC-006) and T5's "rule 3 never fires with the periphery on" (P-1 step 3 gap).
    2000 random reference-genome maps per core (``ssga.reference_ga.random_genome`` and ``fixed_batch_map``,
    the batch-map repair, on the layout the twice-burned periphery switch gives).  With the periphery off,
    every repaired map keeps cycle 1 within the burned inventory (once- and twice-burned counts at most the
    cycle-1 supplies), and rule 3 fires on some maps: the repair differs from the one without rule 3 (the same
    layout with no supply caps) on the 240 core, where the bundle's evidence is 106 of 2000 (the count is
    printed, not compared).  On 560 and 764 the count is recorded only: the plan's evidence for "fires on some
    maps" is the 240 core's.  With the periphery on, rule 3 never fires on any core."""
    from ssga import reference_ga as R
    m = ToyBWR(core_data_path(core))
    counts = {}
    for periphery in (False, True):
        lay = R.Layout(m, checkerboard=True, twice_burned_periphery=periphery)
        nocap = copy.copy(lay)
        nocap.cap1 = nocap.cap2 = None
        rng = np.random.default_rng(core)
        fired = 0
        for _ in range(2000):
            g = R.random_genome(lay, rng)
            b, _ = R.fixed_batch_map(lay, g)
            n = np.bincount(b, minlength=3)
            assert n[1] <= lay.cap1 and n[2] <= lay.cap2
            assert n[2] <= n[1] <= n[0]
            assert np.array_equal(b[lay.region < 3], lay.fixed[lay.region < 3])     # Regions 0 to 2 kept
            b0, _ = R.fixed_batch_map(nocap, g)
            fired += not np.array_equal(b, b0)
        counts[periphery] = fired
    print(f"T27 core {core}: rule 3 fired on {counts[False]} of 2000 maps with the periphery off, "
          f"{counts[True]} with it on")
    if core == 240:
        assert counts[False] > 0
    assert counts[True] == 0


# ------------------------------------------------------------------------------------------------ T28
@pytest.mark.parametrize("variant,core", [("ref", 240), ("cp", 240), ("cp+ss", 560)])
def test_t28_feasibility_count(tmp_path, variant, core):
    """T28 (B-4.8; AC-1, AC-9; UC-003): in a short run, each generation's feasibility count is between 0 and the
    population size; for the recorded designs "within both limits" (no PBPR excess in any state up to the
    target, SDM >= SDM_min) agrees with the run file's PBPR states and SDM and with zero PBPR and SDM terms; and
    when the fittest design (kept as the elite) is within both limits, the last generation counts at least one."""
    out = tmp_path / "run"
    gatool.run(short(out, variant, seeds=(0, 1, 2), ga={"n_gen": 6}, run={"core": core}))
    smin = sdm_min(core)
    n_ok = 0
    for k in (0, 1, 2):
        r = rec(out, k)
        pop = r["config"]["ga"]["pop_size"]
        for h in r["history"]:
            assert 0 <= h["n_feasible"] <= pop
        for _, d in designs(r):
            within = max(d["pbpr_states"]) <= 1.0 and d["sdm"] >= smin
            assert within == (d["f_pbpr"] == 0 and d["f_sdm"] == 0)
            n_ok += within
        if max(r["fittest"]["pbpr_states"]) <= 1.0 and r["fittest"]["sdm"] >= smin:
            assert r["history"][-1]["n_feasible"] >= 1
    print(f"T28 {variant} {core}: {n_ok} of 6 recorded designs within both limits")


COMMITTED = os.path.join(SRC, "results", "gatool", "240")
COMMITTED_SET = ["ref", "cp", "af", "cp+ss+spe"]      # full-length 240 folders with designs within both limits


def _committed(variant):
    """The committed M4.5 folder of ``variant`` on the 240 core; skips the test when the checkout lacks it."""
    od = os.path.join(COMMITTED, variant)
    if not os.path.exists(os.path.join(od, "summary.json")):
        pytest.skip("results/gatool/ is not in this checkout (the results commit holds it)")
    return od


@pytest.mark.parametrize("variant", COMMITTED_SET)
def test_t28_feasibility_count_committed(variant):
    """T28 (B-4.8) on the committed M4.5 run files of the 240 core (read only), where some reported designs are
    within both limits: the same checks as the short-run case, over seeds 0 to 9 and 76 generations."""
    od = _committed(variant)
    smin = sdm_min(240)
    n_ok = 0
    for k in range(10):
        r = rec(od, k)
        pop = r["config"]["ga"]["pop_size"]
        assert all(0 <= h["n_feasible"] <= pop for h in r["history"])
        for _, d in designs(r):
            within = max(d["pbpr_states"]) <= 1.0 and d["sdm"] >= smin
            assert within == (d["f_pbpr"] == 0 and d["f_sdm"] == 0)
            n_ok += within
        if max(r["fittest"]["pbpr_states"]) <= 1.0 and r["fittest"]["sdm"] >= smin:
            assert r["history"][-1]["n_feasible"] >= 1
    print(f"T28 committed 240 {variant}: {n_ok} of 20 recorded designs within both limits")
    assert n_ok > 0


# ------------------------------------------------------------------------------------------------ T29
@pytest.mark.parametrize("variant,core", [("ref", 240), ("cp", 560)])
def test_t29_pbpr_limit_block(tmp_path, variant, core):
    """T29 (B-4.6; AC-1; UC-002, UC-005): a configuration of several seeds.  The summary's and compare's count
    of reported designs over the PBPR limit in any state up to the target, the largest PBPR and the mean F_ref
    of the designs within the limit equal the values recomputed from the run files."""
    out = tmp_path / "run"
    seeds = range(6)
    gatool.run(short(out, variant, seeds=seeds, ga={"n_gen": 5}, run={"core": core}))
    rs = [rec(out, k)["reported"] for k in seeds]
    over = [max(d["pbpr_states"]) > 1.0 for d in rs]
    n_over, mx = sum(over), max(max(d["pbpr_states"]) for d in rs)
    within = [d["F_ref"] for d, o in zip(rs, over) if not o]
    with open(out / "summary.json") as f:
        s = json.load(f)
    assert over == [x["over_limit"] for x in sorted(s["rows"], key=lambda x: x["seed"])]
    assert s["n_over_limit"] == n_over and s["max_pbpr"] == pytest.approx(mx, abs=0)
    if within:
        assert s["mean_F_ref_within_limit"] == pytest.approx(st.mean(within), rel=1e-12)
    else:
        assert s["mean_F_ref_within_limit"] is None
    code, txt, err = gat("compare", out)
    assert code == 0, err
    line = next(ln for ln in txt.splitlines() if "designs over the limit" in ln)
    assert f"designs over the limit {n_over} of {len(rs)}; max PBPR {mx:.3f}" in line
    assert (f"within the limit {st.mean(within):.3f}" if within else "within the limit n/a") in line
    print(f"T29 {variant} {core}: {n_over} of {len(rs)} over the limit")


@pytest.mark.parametrize("variant", COMMITTED_SET)
def test_t29_pbpr_limit_block_committed(variant):
    """T29 (B-4.6) on the committed M4.5 folders of the 240 core (read only; compare prints only), where some
    reported designs are within the limit: the summary's and compare's PBPR-limit figures equal the values
    recomputed from the 10 run files."""
    od = _committed(variant)
    rs = [rec(od, k)["reported"] for k in range(10)]
    over = [max(d["pbpr_states"]) > 1.0 for d in rs]
    within = [d["F_ref"] for d, o in zip(rs, over) if not o]
    mx = max(max(d["pbpr_states"]) for d in rs)
    with open(os.path.join(od, "summary.json")) as f:
        s = json.load(f)
    assert s["n_over_limit"] == sum(over) and s["max_pbpr"] == mx
    assert s["mean_F_ref_within_limit"] == pytest.approx(st.mean(within), rel=1e-12)
    code, txt, err = gat("compare", od)
    assert code == 0, err
    line = next(ln for ln in txt.splitlines() if "designs over the limit" in ln)
    assert f"designs over the limit {sum(over)} of 10; max PBPR {mx:.3f}" in line
    assert f"within the limit {st.mean(within):.3f}" in line
    assert within                                  # the within-limit branch is exercised


# ------------------------------------------------------------------------------------------------ T30
def test_t30_summary(tmp_path):
    """T30 (B-3.29, B-4.3; AC-1, AC-4, AC-6; UC-001): seeds 0 to 2, then seeds 3 and 4 added to the same
    folder.  ``summary.json`` and ``summary.txt`` give the mean and sample standard deviation over all five
    complete seeds of every run-file quantity, one count statistic per fresh type, the PBPR count, and the
    two times, labelled (the wall time of the last command; the total compute time = the sum of the seeds'
    ``time_s``).  Every statistic the summary gives is checked against the run files; the reported-design
    numbers it gives none for (the CP decoder counts and ``F_at_selection``) are printed, not failed: whether
    "every run-file quantity" covers them is F-0177's question."""
    out = tmp_path / "run"
    gatool.run(short(out, "cp", seeds=(0, 1, 2)))
    gatool.run(short(out, "cp", seeds=(3, 4)))
    with open(out / "summary.json") as f:
        s = json.load(f)
    txt = (out / "summary.txt").read_text()
    assert s["seeds"] == [0, 1, 2, 3, 4]
    rs = [rec(out, k) for k in range(5)]
    rows = [r["reported"] for r in rs]
    numeric = [k for k, v in rows[0].items() if isinstance(v, (int, float)) and not isinstance(v, bool)
               and all(isinstance(x.get(k), (int, float)) for x in rows)]
    for key in ("F_ref", "F", "pbpr", "sdm", "L_efpd", "cost", "n_fresh"):
        assert key in numeric and key in s["stats"], key
    for key in numeric:
        if key not in s["stats"]:
            continue
        x = [d[key] for d in rows]
        assert s["stats"][key]["mean"] == pytest.approx(st.mean(x), rel=1e-12, abs=1e-12), key
        assert s["stats"][key]["std"] == pytest.approx(st.stdev(x), rel=1e-9, abs=1e-12), key
        assert s["stats"][key]["min"] == min(x) and s["stats"][key]["max"] == max(x), key
    missing = sorted(set(numeric) - set(s["stats"]) - {"seed", "time_s", "n_eval"})
    print("T30 run-file quantities without a summary statistic:", missing)
    for t in rs[0]["config"]["fuel"]["fresh"]:
        x = [d["n_fresh_by_type"][t] for d in rows]
        assert s["stats"][f"n_fresh_{t}"]["mean"] == pytest.approx(st.mean(x))
        assert f"n_fresh_{t}" in txt
    assert s["n_over_limit"] == sum(max(d["pbpr_states"]) > 1.0 for d in rows)
    assert s["compute_time_s"] == pytest.approx(sum(r["time_s"] for r in rs), rel=1e-12)
    assert s["wall_time_last_command_s"] > 0
    assert "wall time of the last command" in txt and "total compute time" in txt
    assert "designs over the PBPR limit" in txt


# ------------------------------------------------------------------------------------------------ T31
TOP_KEYS = {"gatool_version", "git_commit", "variant", "config_hash", "model_version", "core", "window_efpd",
            "data_file", "verified", "seed", "time_s", "n_eval", "warnings", "config", "reported", "fittest",
            "hof", "history"}
DESIGN_KEYS = {"F", "F_ref", "pbpr", "sdm", "L_efpd", "cost", "n_fresh", "n_fresh_by_type",
               "efpd_extrapolated", "resid_max", "valid", "invalid_reasons", "genome", "pbpr_states"}


@pytest.mark.parametrize("variant,sel", [("ref", False), ("cp", False), ("cp+ss+spe", False), ("ref", True),
                                         ("cp", True)])
def test_t31_run_file_content(tmp_path, variant, sel):
    """T31 (B-3.7, B-4.1, B-4.2; AC-1, AC-4; UC-001, UC-004): one short run per genome, and with a selection.
    The run file carries the keys my inputs name for S§8.2 item 1 (S§8.2 itself is not among my inputs:
    Section 12 item 3); F_ref on every recorded design (reported, fittest, every hall-of-fame member, the
    history's best); the fuel data with their sources; with ``cp`` the gene in use with its names and bounds
    and the genome's fresh part under the gene's two names; ``n_fresh_by_type`` with one count per fresh type
    of the problem, in data-file order, summing to ``n_fresh``."""
    out = tmp_path / "run"
    sec = {"fuel": {"fresh_types": library_pair(240)}} if sel else {}
    gatool.run(short(out, variant, ga={"n_cycles": 3}, **sec))
    r = rec(out)
    assert TOP_KEYS <= set(r), TOP_KEYS - set(r)
    fuel = r["config"]["fuel"]
    for _, d in designs(r):
        assert DESIGN_KEYS <= set(d), DESIGN_KEYS - set(d)
        assert ("appeal" in d) == ("ss" in variant.split("+"))
        assert isinstance(d["F_ref"], float) and isinstance(d["efpd_extrapolated"], bool)
        assert d["resid_max"] is not None                      # settling residual (3 cycles)
        assert list(d["n_fresh_by_type"]) == fuel["fresh"]
        assert sum(d["n_fresh_by_type"].values()) == d["n_fresh"]
    assert all(isinstance(h["F_ref"], float) for h in r["hof"])
    assert all(isinstance(h["best_F_ref"], float) and isinstance(h["F_ref_of_best"], float) for h in r["history"])
    for t in fuel["fresh"]:
        assert set(fuel["descriptors"][t]) == {"enrichment_wt_pct", "gd2o3_wt_pct", "n_gd_rods"}
        assert set(fuel["source"]["descriptors"][t].values()) <= {"data", "table", "missing"}
    for t, v in fuel["loadings"].items():
        assert set(v) == {"u235_kg_per_m", "gd2o3_kg_per_m"}
        assert set(fuel["source"]["loadings"][t].values()) <= {"data", "table", "missing"}
    if sel:
        assert fuel["fresh"] == library_pair(240) and ".types." in r["model_version"]
    if "cp" in variant.split("+"):
        gene = fuel["gene"]
        assert gene["kind"] == "loading" and gene["names"] == ["u235_kg_per_m", "gd2o3_kg_per_m"]
        assert len(gene["bounds"]) == 2 and all(lo <= hi for lo, hi in gene["bounds"])
        for _, d in designs(r):
            assert set(d["genome"]["fresh"]) == set(gene["names"])
            assert "u" not in d["genome"] and "d" not in d["genome"]
    else:
        assert "gene" not in fuel


# ------------------------------------------------------------------------------------------------ T32
def test_t32_fitness_uses_cycle_length_unchanged():
    """T32 (B-3.38; AC-4; UC-002, UC-005): the 560 reference pattern on the frozen toybwr, through the default
    fitness (T§6 item 5).  Its cycle length is extrapolated past the window; ``eoc`` = L_efpd / target; F_ref
    recomputed from the terms with the extrapolated L_efpd equals the fitness's F_ref; no figure moves when
    toybwr's ``shortfall`` is changed."""
    from gatool.fom import make_fitness, window
    from gatool.settings import DEFAULTS
    m = ToyBWR(core_data_path(560))
    r = m.evaluate_patterns(m.reference_pattern)
    fit = make_fitness(DEFAULTS["fom"], m)
    o = fit(m, r)
    L = float(r["L_efpd"][0])
    assert bool(r["L_extrapolated"][0]) and L > window(m)
    assert float(o["f_eoc"][0]) == pytest.approx(L / TARGET, rel=1e-15)
    fo = DEFAULTS["fom"]
    F = (fo["f0"] - fo["k"]["w"] * o["f_k"][0] - fo["pbpr"]["w"] * o["f_pbpr"][0] - fo["sdm"]["w"] * o["f_sdm"][0]
         + fo["eoc"]["w"] * L / TARGET - fo["cost"]["w"] * o["f_cost"][0])
    assert float(o["F_ref"][0]) == pytest.approx(F, abs=1e-9)
    r2 = dict(r, shortfall=np.full_like(np.asarray(r["shortfall"], float), 123.0))
    o2 = fit(m, r2)
    for k in o:
        assert np.array_equal(np.asarray(o[k]), np.asarray(o2[k])), k


def test_t32_run_file_eoc(tmp_path):
    """T32 (B-3.38): in a short ``cp+spe`` run on the 560 core, every recorded design's ``eoc`` value is its
    reported EFPD (``L_efpd``) / 620, and a design past the window is flagged ``efpd_extrapolated``."""
    out = tmp_path / "run"
    gatool.run(short(out, "cp+spe", seeds=(0, 1), run={"core": 560}))
    for k in (0, 1):
        r = rec(out, k)
        for _, d in designs(r):
            assert d["values"]["eoc"] == pytest.approx(d["L_efpd"] / TARGET, rel=1e-15)
            assert d["f_eoc"] == pytest.approx(d["L_efpd"] / TARGET, rel=1e-15)
            if d["L_efpd"] > r["window_efpd"] + 1e-6:
                assert d["efpd_extrapolated"]


# ------------------------------------------------------------------------------------------------ T33
@pytest.fixture(scope="module")
def renamed_file(tmp_path_factory):
    """The 240 data file with its fresh types A and B renamed "Zed" and "Alpha" (so data-file order differs
    from sorted order), loadings kept; written to a temporary folder.  Returns its path."""
    with open(core_data_path(240)) as f:
        d = json.load(f)
    names = {"A": "Zed", "B": "Alpha"}
    d["fuel_types"] = {names.get(k, k): v for k, v in d["fuel_types"].items()}
    for x in d["inventory"]:
        x["type"] = names.get(x["type"], x["type"])
    p = tmp_path_factory.mktemp("t33") / "bwr_toy_data_renamed.json"
    p.write_text(json.dumps(d))
    return str(p)


@pytest.mark.parametrize("variant", VALID)
def test_t33_no_hard_coded_type_names(tmp_path, renamed_file, variant):
    """T33 (B-3.18; AC-4; UC-004): a data file whose fresh types have other names than A and B, with loadings;
    each of the 12 combinations runs the short configuration; the counts per type use the file's names in
    data-file order; with ``spe`` the default frozen design is the file's first pickable type ("Zed")."""
    out = tmp_path / "run"
    rows = gatool.run(short(out, variant, run={"data": renamed_file}))
    assert all("error" not in x for x in rows)
    r = rec(out)
    fuel = r["config"]["fuel"]
    assert fuel["fresh"] == ["Zed", "Alpha"]
    for _, d in designs(r):
        assert list(d["n_fresh_by_type"]) == ["Zed", "Alpha"] and d["valid"]
    if "spe" in variant.split("+"):
        assert r["config"]["spe"]["frozen_design"] == "Zed"


# ------------------------------------------------------------------------------------------------ T34 to T36
def test_t34_packages():
    """T34 (B-6.1; brief constraint): ``requirements.txt`` is unchanged against the M4.5 commit, and every
    ``gatool/*.py`` imports only the standard library, numpy, scipy, matplotlib or the repo's own packages."""
    allowed = set(sys.stdlib_module_names) | {"numpy", "scipy", "matplotlib", "gatool", "ssga", "toybwr"}
    bad = []
    for fn in sorted(os.listdir(os.path.join(SRC, "gatool"))):
        if not fn.endswith(".py"):
            continue
        tree = ast.parse(open(os.path.join(SRC, "gatool", fn)).read())
        for n in ast.walk(tree):
            mods = []
            if isinstance(n, ast.Import):
                mods = [a.name for a in n.names]
            elif isinstance(n, ast.ImportFrom) and n.level == 0:
                mods = [n.module]
            bad += [(fn, x) for x in mods if x.split(".")[0] not in allowed]
    assert not bad, bad
    if not git_ok(M45):
        pytest.skip("no git history with the M4.5 commit: the requirements diff is P-3's")
    assert git_diff_empty(M45, "requirements.txt")


def test_t35_toybwr_untouched():
    """T35 (B-6.2; brief constraint): ``toybwr/`` equals toybwr 2.2.0's release commit 576c314 (read only)."""
    if not git_ok(TOYBWR_220):
        pytest.skip("no git history with 576c314: T35 runs in P-3")
    assert git_diff_empty(TOYBWR_220, "toybwr")


def test_t36_variant_modules_unchanged():
    """T36 (B-6.3; AC-8): the variant modules (``ssga/``) and ``gatool/`` equal the M4.5 commit's, apart from the
    1.0.0 version line of ``gatool/__init__.py`` (F-0252), so T10 (preset identity) and
    T17 (the repo's tests) run at the frozen numbers; T10 and T17 themselves run in P-1."""
    if not git_ok(M45):
        pytest.skip("no git history with the M4.5 commit: T36's diff part runs in P-3")
    assert git_diff_empty(M45, "ssga", "gatool", ":(exclude)gatool/__init__.py")
    # Release 1.0.0 (F-0252) changes only the version line of gatool/__init__.py.
    d = subprocess.run(["git", "-C", SRC, "diff", "-U0", M45, "--", "gatool/__init__.py"],
                       capture_output=True, text=True).stdout
    changed = [ln for ln in d.splitlines() if ln[:1] in "+-" and not ln.startswith(("+++", "---"))]
    assert all(ln[1:].startswith("__version__ = ") for ln in changed) and len(changed) <= 2, changed


# ------------------------------------------------------------------------------------------------ T37
def test_t37_selection_identifier_kept_apart(tmp_path):
    """T37 (B-3.21, B-6.4, B-5.22; AC-5; UC-005): a run with the explicit selection ["A", "B"] and a default run
    have different identifiers; compare refuses them with exit code 2, names both and writes no table."""
    a, b, cmp_out = tmp_path / "default", tmp_path / "ab", tmp_path / "cmp"
    gatool.run(short(a, "ref"))
    gatool.run(short(b, "ref", fuel={"fresh_types": ["A", "B"]}))
    ia, ib = rec(a)["model_version"], rec(b)["model_version"]
    assert ia != ib and ".types." in ib and ".types." not in ia
    code, out, err = gat("compare", a, b, "--out", cmp_out)
    assert code == 2
    assert ia in err and ib in err
    assert not (cmp_out / "comparison.txt").exists()


# ------------------------------------------------------------------------------------------------ gaps: ED-8, ED-9
@pytest.mark.parametrize("core", [240, 560, 764])
@pytest.mark.parametrize("heur", [True, False])
def test_ed8_generation0_meets_heuristics(core, heur):
    """ED-8 (B-3.24, generation-0 sentence; P-1 step 3 gap): generation 0 of ``cp`` (``CPGenome.init_population``
    with every group open) on each core, with the checkerboard and the twice-burned periphery on and off.  With
    the rules on, every generation-0 loading passes the full checker of T§3.4 (``report(g)``: ``check_cp`` on the
    decoded map and cycles 2 to n); with them off the loadings are valid too.  In every generation-0 design,
    cycle 1 loads bundles of the depleted common reference state (``cl.ref_E_eoc``, as test 8b reads it): each
    burned bundle's exposure is one of that state's end-of-cycle exposures, each used at most once (no burnup is
    assigned), and every fresh bundle starts at zero exposure."""
    from collections import Counter
    from gatool.fom import make_fitness
    from gatool.genomes import CPGenome
    user = gatool.config(variant="cp", core=core, ga={"n_cycles": 3},
                         heuristics={"checkerboard": heur, "twice_burned_periphery": heur})
    cfg, _, m = prepare(user, check_out=False)
    comp = CPGenome(m, cfg, make_fitness(cfg["fom"], m), None, None)
    pop = comp.init_population(np.random.default_rng(core), 12, ("move", "fresh", "dmax"))
    state = Counter(np.asarray(comp.cl.ref_E_eoc).tolist())        # the depleted common reference state
    for g in pop:
        rep, res = comp.report(g)
        assert rep["valid"], rep["invalid_reasons"]
        cyc1 = res["loadings"][0]
        e0, fresh = np.asarray(cyc1["E0"]), np.asarray(cyc1["fresh"], bool)
        assert np.all(e0[fresh] == 0)
        used = Counter(e0[~fresh].tolist())
        assert all(used[e] <= state[e] for e in used), "a burned exposure not in the reference state"


ED9 = os.path.join(SRC, "results", "gatool", "240", "cp", "run_seed0.json")


def test_ed9_prototype_reproduced_in_results():
    """ED-9 (B-3.24; P-1 step 3 gap): ``cp`` seed 0 on the 240 default problem reports F_ref 799.425, EFPD 479.6
    and 10 A and 11 B fresh bundles (M3.5b's prototype), in the committed M4.5 run file."""
    if not os.path.exists(ED9):
        pytest.skip("results/gatool/ is not in this checkout (the results commit holds it)")
    d = rec(os.path.dirname(ED9))["reported"]
    assert round(d["F_ref"], 3) == 799.425 and round(d["L_efpd"], 1) == 479.6
    assert d["n_fresh_by_type"] == {"A": 10, "B": 11}


@pytest.mark.slow
def test_ed9_prototype_reproduced_by_a_rerun(tmp_path):
    """ED-9 (slow): a fresh run of ``cp`` seed 0 at the defaults on the 240 core gives the prototype's figures,
    and the reported design equals the committed M4.5 run file's in F_ref, EFPD and the counts per type."""
    out = tmp_path / "run"
    gatool.run(gatool.config(variant="cp", seeds=[0], run={"workers": 1, "out": str(out)}))
    d = rec(out)["reported"]
    assert round(d["F_ref"], 3) == 799.425 and round(d["L_efpd"], 1) == 479.6
    assert d["n_fresh_by_type"] == {"A": 10, "B": 11}
    if os.path.exists(ED9):
        s = rec(os.path.dirname(ED9))["reported"]
        assert (d["F_ref"], d["L_efpd"], d["n_fresh_by_type"]) == (s["F_ref"], s["L_efpd"], s["n_fresh_by_type"])
