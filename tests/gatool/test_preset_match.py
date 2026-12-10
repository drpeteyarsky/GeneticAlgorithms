"""Test 16 (technical spec Section 9; Section 8, steps 3 (b) and 4; spec S§9.1; M4.4): the five presets on the
repo's (frozen) toybwr against their stored seeds by S§9.1, as decided in D-0007 (F-0107 option 1).

For each preset the tool runs seeds 0 to 9 (``afga``: 0 to 4) on the 240 default problem, and the reported
designs are compared with the stored runs under ``results/``:

* part 1: Welch's t (``gatool.compare.welch``, tool minus stored) on F_ref, EFPD, cost, PBPR and SDM of the
  reported designs; a figure passes when |t| < 2.1.  A figure that fails is rerun with 10 more seeds
  (10 to 19; ``afga``: 5 to 14), which join the first ones, and its t is computed again over all the tool's
  seeds against the same stored seeds; it is a mismatch only if it still fails;
* part 2: the mean best F_ref at generations 10, 25, 50 and 75 of the tool's first seeds lies within two
  standard errors of the stored mean, the standard error being the stored seeds' SD (ddof=1) over the square
  root of their number.  No rerun: a generation outside the band fails the preset.

``reference``, ``cpga``, ``afga`` and ``ssga`` must pass.  ``specpga`` is reported on its own line (decision #16;
F-0097 until it is settled): pass or fail, the rerun seeds if any, and the number of reported designs with
``efpd_extrapolated`` true.  Its fail does not fail the test; ``VERIFIED_240_IDS`` must agree with its line
(``cp+spe`` under the repo's 240 identifier exactly when it passes; technical Section 8, item 4).
Both sides are read with the tool's own loader (``gatool.compare.load``); the history's ``n_feasible`` is not
used (technical Section 8, item 6).  The same computation, with every number, is in
``.devteam/gatool/build/calcs/preset_match.md`` (M4.4).

Slow (about 31 minutes with 4 workers, about an hour with 2; measured in M4.4, F-0138): runs only with
GATOOL_SLOW=1.  The worker count is GATOOL_SLOW_WORKERS (default 2), so a reviewer on a 2-worker budget can run it.
Run from the repository root:  GATOOL_SLOW=1 python3 -m pytest -q -s tests/gatool/test_preset_match.py
"""
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import gatool  # noqa: E402
from gatool.compare import load, welch  # noqa: E402
from gatool.settings import VERIFIED_240_IDS  # noqa: E402
from toybwr import ToyBWR  # noqa: E402

RESULTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "results")
pytestmark = pytest.mark.slow
WORKERS = int(os.environ.get("GATOOL_SLOW_WORKERS", "2"))
#: stored folders of each preset (cpga's seeds 5 to 9 are stored beside the specpga runs)
STORED = {"reference": ["ssga-bwr/reference-ga"], "cpga": ["cpga", "specpga/cpga-seeds5-9"], "afga": ["afga"],
          "ssga": ["ssga-bwr"], "specpga": ["specpga"]}
FIGURES = ("F_ref", "L_efpd", "cost", "pbpr", "sdm")
GENERATIONS = (10, 25, 50, 75)
T_MAX = 2.1


def seeds(preset, more=False):
    """The tool's seeds of a preset: the first ones (as many as stored), or the 10 more of the rerun."""
    n = 5 if preset == "afga" else 10
    return list(range(n, n + 10)) if more else list(range(n))


def run_preset(preset, ss, od):
    """Run seeds ss of a preset at its defaults into folder od; return the folder (str)."""
    gatool.run(gatool.config(preset=preset, seeds=ss, run={"workers": WORKERS, "out": str(od)}))
    return str(od)


def s91(preset, tmp):
    """S§9.1 for one preset (module docstring).

    Args:
        preset: the preset name.  tmp: a pathlib folder for the runs.

    Returns:
        dict: ``part1`` {figure: (t of the first seeds, t after the rerun or None, passed)}, ``part2``
        {generation: (difference / SE, passed)}, ``rerun`` (True if the 10 more seeds ran), ``n_extrapolated``
        (reported designs with ``efpd_extrapolated`` true, first seeds; plus the more seeds if they ran),
        ``models`` (the tool's identifiers) and ``passed``.

    Raises:
        gatool.compare.CompareError if a stored or tool folder cannot be read.
    """
    st = load(",".join(os.path.join(RESULTS, d) for d in STORED[preset]))
    tl = load(run_preset(preset, seeds(preset), tmp / "first"))
    assert [x["seed"] for x in tl["rows"]] == seeds(preset) and len(st["rows"]) == len(tl["rows"])
    col = lambda c, k: np.array([x[k] for x in c["rows"]], float)     # noqa: E731
    part1, more = {}, None
    for k in FIGURES:
        t = welch(col(tl, k), col(st, k))
        t2 = None
        if abs(t) >= T_MAX:
            more = more or load(run_preset(preset, seeds(preset, more=True), tmp / "more"))
            t2 = welch(np.concatenate([col(tl, k), col(more, k)]), col(st, k))
        part1[k] = (t, t2, abs(t) < T_MAX or (t2 is not None and abs(t2) < T_MAX))
    Hs = np.array([st["hist"][s] for s in sorted(st["hist"])], float)
    Ht = np.array([tl["hist"][s] for s in sorted(tl["hist"])], float)
    part2 = {}
    for g in GENERATIONS:
        se = Hs[:, g].std(ddof=1) / np.sqrt(len(Hs))
        d = Ht[:, g].mean() - Hs[:, g].mean()
        part2[g] = (d / se, abs(d) <= 2 * se)
    n_ext = sum(bool(x["extrap"]) for x in tl["rows"] + (more["rows"] if more else []))
    return dict(part1=part1, part2=part2, rerun=more is not None, n_extrapolated=n_ext, models=tl["models"],
                passed=all(v[2] for v in part1.values()) and all(v[1] for v in part2.values()))


def line(preset, r):
    """One printed line of a preset's result (test 16 records it with ``-s``)."""
    p1 = ", ".join(f"{k} t {t:+.2f}" + (f" (rerun {t2:+.2f})" if t2 is not None else "")
                   for k, (t, t2, _) in r["part1"].items())
    p2 = ", ".join(f"g{g} {z:+.2f} SE" for g, (z, _) in r["part2"].items())
    return (f"test 16 {preset}: {'pass' if r['passed'] else 'FAIL'}; {p1}; {p2}; rerun seeds "
            f"{seeds(preset, True) if r['rerun'] else 'none'}; reported designs with efpd_extrapolated true: "
            f"{r['n_extrapolated']}; models {sorted(r['models'])}")


@pytest.mark.parametrize("preset", ["reference", "cpga", "afga", "ssga"])
def test_preset_match(preset, tmp_path):
    """reference, cpga, afga and ssga pass S§9.1 on the repo's toybwr (technical Section 8, step 4)."""
    r = s91(preset, tmp_path)
    print("\n" + line(preset, r))
    assert r["passed"], line(preset, r)


def test_specpga_match_and_verified_ids(tmp_path):
    """specpga on its own line [D16]: pass or fail by S§9.1 (a fail does not fail this test), and
    ``VERIFIED_240_IDS`` agrees with it: ``cp+spe`` is listed under the repo's 240 identifier exactly when it
    passed (technical Section 8, step 3 (b) and item 4)."""
    r = s91("specpga", tmp_path)
    print("\n" + line("specpga", r))
    vid = ToyBWR().version
    assert ("cp+spe" in VERIFIED_240_IDS.get(vid, ())) == r["passed"], (vid, line("specpga", r))
