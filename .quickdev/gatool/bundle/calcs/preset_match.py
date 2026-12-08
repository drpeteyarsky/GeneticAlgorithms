"""Statistical match of the five gatool presets with the stored 240-core module results (success-test S2).

Purpose: for each preset (reference, cpga, afga, ssga, specpga), compare the reported designs of the
gatool run with the stored results of the module it stands for, by Welch's t on the mean of F_ref,
EFPD, cost, PBPR and SDM; a preset passes when |t| < 2.1 for every figure.  Also counts the seeds
whose reported design is the same as the stored one (|dF_ref| < 1e-9 and |dEFPD| < 1e-6), and checks
the mean best F_ref by generation at 10, 25, 50, 75 within two standard errors (spec Section 9.1, 2).
Inputs: out/long/<preset>/ (gatool runs, written by src/run_long.sh) and data/stored/ (copies of
results/ssga-bwr/reference-ga, results/cpga + results/specpga/cpga-seeds5-9, results/afga,
results/ssga-bwr (untagged files), results/specpga).  A figure that fails may be rerun with seeds 10
to 19 into the same out/long/<preset>/ folder; this script then uses every seed it finds there.
Assumptions: the stored rows' F is F_ref except for the AFGA, whose rows carry F_ref separately; the
SSGA's reported design is its final design.
Run from the bundle root:  PYTHONPATH=src python3 calcs/preset_match.py   (writes out/preset_match.txt)
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from gatool.compare import load, welch  # noqa: E402

PAIRS = {
    "reference": ["data/stored/reference"],
    "cpga": ["data/stored/cpga/seeds0-4", "data/stored/cpga/seeds5-9"],
    "afga": ["data/stored/afga"],
    "ssga": ["data/stored/ssga"],
    "specpga": ["data/stored/specpga"],
}
FIGS = ("F_ref", "L_efpd", "cost", "pbpr", "sdm")


def main():
    """Print and write the match table.  Returns 0 if every preset passes, else 1."""
    lines = ["Preset match: gatool presets vs stored 240-core results (Welch t, pass |t| < 2.1 for each figure)",
             f"{'preset':10s} {'seeds':>12s}" + "".join(f"{f:>9s}" for f in FIGS) + "   same seeds   gens 10/25/50/75 in 2 SE   pass"]
    ok_all = True
    for p, stored in PAIRS.items():
        gd = os.path.join("out", "long", p)
        if not os.path.isdir(gd):
            lines.append(f"{p:10s} (no gatool run in {gd})")
            ok_all = False
            continue
        g, s = load(gd), load(",".join(stored))
        ts = [welch([x[f] for x in g["rows"]], [x[f] for x in s["rows"]]) for f in FIGS]
        srow = {x["seed"]: x for x in s["rows"]}
        same = sum(1 for x in g["rows"] if x["seed"] in srow and abs(x["F_ref"] - srow[x["seed"]]["F_ref"]) < 1e-9
                   and abs(x["L_efpd"] - srow[x["seed"]]["L_efpd"]) < 1e-6)
        gens = []
        for gen in (10, 25, 50, 75):
            a = np.array([h[gen] for h in g["hist"].values() if len(h) > gen])
            b = np.array([h[gen] for h in s["hist"].values() if len(h) > gen])
            se = b.std(ddof=1) / np.sqrt(len(b)) if len(b) > 1 else 0.0
            gens.append(bool(len(a) and len(b) and abs(a.mean() - b.mean()) <= 2 * se + 1e-12))
        ok = all(abs(t) < 2.1 for t in ts)
        ok_all &= ok
        lines.append(f"{p:10s} {len(g['rows']):>4d} vs {len(s['rows']):<4d}" + "".join(f"{t:+9.2f}" for t in ts)
                     + f"   {same:>2d} of {len(g['rows']):<2d}     {'/'.join('y' if x else 'n' for x in gens):>14s}"
                     + f"             {'PASS' if ok else 'FAIL'}")
    lines.append("Overall: " + ("every preset passes" if ok_all else "at least one preset fails"))
    text = "\n".join(lines) + "\n"
    print(text)
    os.makedirs("out", exist_ok=True)
    with open(os.path.join("out", "preset_match.txt"), "w") as f:
        f.write(text)
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
