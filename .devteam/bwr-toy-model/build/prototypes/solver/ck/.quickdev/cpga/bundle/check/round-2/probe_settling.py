"""Checker probe, round 2, check C3c: are the best designs' scores settled when run on to 24 cycles with the same map?

Run from the copy's root after the README rerun:  python3 check/round-2/probe_settling.py
Reads out/run_seed<s>.json (the rerun's D_max = 2 runs). Each best genome is evaluated alone (batch of 1) for 8 and for
24 cycles with the prototype's evaluate_population. My own code then tracks the 24-cycle run cycle by cycle against the
decoded map, and applies the mission's limits |F(24) - F(8)| < 0.01 and |EFPD(24) - EFPD(8)| < 2.
"""
import json
import sys

import numpy as np

sys.path.insert(0, "src")
from ssga import bwr_toy, cpga as C  # noqa: E402

m = bwr_toy.ToyBWR("data/bwr_toy_data.json")
cl = C.CLayout(m)
n = m.n_pos


def follows_map(g, loadings):
    """Return the list of cycles (numbered from 2) in which the loading does not follow g's map, for cycles 4 onward."""
    pred, mapfresh = g.dec["pred"], g.dec["fresh"]
    bad = []
    prev = None
    for c, ld in enumerate(loadings, start=2):
        if prev is not None and c >= 4:
            ok = np.array_equal(ld["fresh"], mapfresh)
            for j in np.flatnonzero(~ld["fresh"]):
                s = pred[j]
                if s < 0 or ld["type"][j] != prev["type"][s] or abs(ld["E0"][j] - prev["E_eoc"][s]) > 1e-12 \
                        or ld["age"][j] != prev["age"][s] + 1:
                    ok = False
                    break
            if not ok:
                bad.append(c)
        prev = ld
    return bad


def main():
    """Evaluate each seed's best genome for 8 and 24 cycles and apply the settling test."""
    allok = True
    print("seed  F(8)        F(24)       dF        EFPD(8)  EFPD(24)  dEFPD   resid7-8  resid23-24  JSON F      map-breaks  pass")
    for s in range(5):
        r = json.load(open(f"out/run_seed{s}.json"))
        b = r["best_genome"]
        g = C.express(cl, C.Genome(b["dr"], b["dth"], b["u"], b["d"], b["dmax"]))
        a8 = C.evaluate_population(cl, [g], 8, keep_loadings=True)[0]
        a24 = C.evaluate_population(cl, [g], 24, keep_loadings=True)[0]
        my_resid = float(np.abs(a8["loadings"][-1]["E0"] - a8["loadings"][-2]["E0"]).max())
        my_resid24 = float(np.abs(a24["loadings"][-1]["E0"] - a24["loadings"][-2]["E0"]).max())
        same8 = all(np.array_equal(x["type"], y["type"]) and np.allclose(x["E0"], y["E0"], atol=1e-6)
                    for x, y in zip(a8["loadings"], a24["loadings"][:7]))
        bad = follows_map(g, a24["loadings"])
        dF, dL = a24["F"] - a8["F"], a24["L_efpd"] - a8["L_efpd"]
        ok = abs(dF) < 0.01 and abs(dL) < 2 and not bad and len(a24["loadings"]) == 23
        allok &= ok
        print(f"{s:4d}  {a8['F']:.6f}  {a24['F']:.6f}  {dF:+.5f}  {a8['L_efpd']:7.2f}  {a24['L_efpd']:7.2f}  {dL:+6.2f}  "
              f"{my_resid:8.4f}  {my_resid24:10.4f}  {r['best']['F']:.6f}  {bad}  {'yes' if ok else 'NO'}"
              f"   (loadings kept: {len(a24['loadings'])}; first 7 cycles same as the 8-cycle run: {same8})")
    print("C3c:", "PASS" if allok else "FAIL")


if __name__ == "__main__":
    main()
