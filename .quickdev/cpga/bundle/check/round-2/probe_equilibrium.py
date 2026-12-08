"""Checker probe, round 2: equilibrium cycles, fitness, best designs and a hooked short GA run
(checks C1b-C1c, C1e-C1i on cycle loadings and GA genomes, C2c, C3b, C4a, C7 adjacency).
C2b is checked in probe_fitness_samebatch.py; the batch-of-25 F comparison below is printed for information only.

Run from the copy's root after the README rerun:  python3 check/round-2/probe_equilibrium.py
Reads out/run_seed<s>.json (the rerun's D_max = 2 runs).
"""
import json
import sys

import numpy as np

sys.path.insert(0, "src")
from ssga import bwr_toy, cpga as C, reference_ga as R  # noqa: E402

m = bwr_toy.ToyBWR("data/bwr_toy_data.json")
cl = C.CLayout(m)
n = m.n_pos
lay = R.Layout(m)
reg0 = np.flatnonzero(lay.region == 0)
x = m.nodes[:, 0] + 0.5
y = m.nodes[:, 1] + 0.5
rr, tt = np.hypot(x, y), np.degrees(np.arctan2(y, x))
types = list(m.types)
UD = {"A": (4.2, 8.0), "B": (3.6, 5.0)}
fails = {k: [] for k in ("C1b", "C1c", "C1e", "C1f", "C1g", "C1h", "C1i", "C2c", "C3b", "C4a", "C7")}


def track(g, res, tag):
    """Follow every bundle through cycles 1..8 from the map and the loadings (C1b, C1c, C1e, C1f)."""
    pred = g.dec["pred"]
    mapfresh = g.dec["fresh"]
    prev = dict(age=cl.ref_age, type=cl.ref_type, E_eoc=cl.ref_E_eoc)
    maxage = int(cl.ref_age.max())
    for c, ld in enumerate(res["loadings"], start=2):
        age, typ, E0, fr = ld["age"], ld["type"], ld["E0"], ld["fresh"]
        maxage = max(maxage, int(age.max()))
        if age.max() > 3:
            fails["C1b"].append((tag, c, "age > 3"))
        if not fr[reg0].all():
            fails["C1c"].append((tag, c))
        if not np.isin(typ[fr], [types.index("A"), types.index("B")]).all():
            fails["C1f"].append((tag, c))
        for j in range(n):
            if not fr[j]:
                s = pred[j]
                if s < 0 or typ[j] != prev["type"][s] or abs(E0[j] - prev["E_eoc"][s]) > 1e-12 or age[j] != prev["age"][s] + 1:
                    fails["C1e"].append((tag, c, j, "burned bundle not from map source"))
            else:
                if c >= 4 and not mapfresh[j]:
                    fails["C1e"].append((tag, c, j, "extra fresh in cycles 4-8"))
                if c < 4 and not mapfresh[j]:
                    s = pred[j]
                    if not (s >= 0 and prev["age"][s] >= 3):
                        fails["C1e"].append((tag, c, j, "extra fresh not forced by 3-cycle limit"))
        if c >= 4 and not np.array_equal(fr, mapfresh):
            fails["C1e"].append((tag, c, "fresh set differs"))
        prev = dict(age=age, type=typ, E_eoc=ld["E_eoc"])
    return maxage


def adj_once_interior(age):
    """My own count of face-adjacent once-burned pairs with both locations outside Region 2."""
    o = (age == 2) & (lay.region != 2)
    cnt = 0
    for a in range(n):
        for b in range(a + 1, n):
            if o[a] and o[b] and abs(m.nodes[a, 0] - m.nodes[b, 0]) + abs(m.nodes[a, 1] - m.nodes[b, 1]) == 1:
                cnt += 1
    return cnt


def main():
    """Run the equilibrium checks."""
    runs = [json.load(open(f"out/run_seed{s}.json")) for s in range(5)]
    best = []
    for r in runs:
        bg = r["best_genome"]
        g = C.Genome(bg["dr"], bg["dth"], bg["u"], bg["d"], bg["dmax"])
        if g.dmax != 2.0 or r["settings"]["dmax"] != 2.0 or not r["settings"]["freeze"] or any(h["best_dmax"] != 2.0 for h in r["history"]):
            fails["C1g"].append(("best", r["seed"]))
        for h in r["hof"]:
            if h["genome"]["dmax"] != 2.0:
                fails["C1g"].append(("hof", r["seed"]))
        e = C.express(cl, g)
        # C1h on the saved best genome: saved genome must already be written back
        mv = e.dec["dest"] >= 0
        j = e.dec["dest"][mv]
        okm = np.allclose(g.dr[mv], rr[j] - rr[mv], atol=1e-9, rtol=0) and np.allclose(g.dth[mv], tt[j] - tt[mv], atol=1e-9, rtol=0)
        f = e.dec["fresh"]
        okf = all(abs(g.u[k] - UD[types[e.dec["design"][k]]][0]) < 1e-12 and abs(g.d[k] - UD[types[e.dec["design"][k]]][1]) < 1e-12
                  for k in np.flatnonzero(f))
        if not (okm and okf):
            fails["C1h"].append(("best", r["seed"], okm, okf))
        # C1i: saved best re-decodes to the saved map
        if not (np.array_equal(e.dec["dest"], np.array(r["best_map"]["dest"])) and
                np.array_equal(e.dec["design"], np.array(r["best_map"]["design"]))):
            fails["C1i"].append(("best", r["seed"]))
        best.append(e)

    rng = np.random.default_rng(777)
    probes = [C.express(cl, C.random_genome(cl, rng)) for _ in range(20)]
    allg = best + probes
    res = C.evaluate_population(cl, allg, keep_loadings=True)
    for i, (g, rs) in enumerate(zip(allg, res)):
        tag = f"best{i}" if i < 5 else f"probe{i - 5}"
        mx = track(g, rs, tag)
        if i < 5:
            print(f"{tag}: max age over cycles 1-8 = {mx}")

    # C2b: refeed the cycle-8 loadings of the 5 best designs to the model in one batch, then the reference fitness
    T = np.array([rs["loadings"][-1]["type"] for rs in res[:5]])
    E0 = np.array([rs["loadings"][-1]["E0"] for rs in res[:5]])
    FR = np.array([rs["loadings"][-1]["fresh"] for rs in res[:5]])
    rmod = m.evaluate_loading(T, E0, fresh=FR)
    ft = R.fitness_terms(m, rmod)
    for i in range(5):
        dF = abs(float(ft["F"][i]) - res[i]["F"])
        print(f"C2b seed {i}: reference fitness_terms F {float(ft['F'][i]):.9f}  CPGA F {res[i]['F']:.9f}  diff {dF:.2e}")
        pass  # C2b judged in probe_fitness_samebatch.py (same batch of 5)

    # C3b and C4a: my own residual and re-evaluation vs run JSON
    for i, r in enumerate(runs):
        lds = res[i]["loadings"]
        my_res = float(np.abs(lds[-1]["E0"] - lds[-2]["E0"]).max())
        rep = r["best"]["resid_max"]
        txt = open(f"out/run_seed{i}.txt").read()
        line = [l for l in txt.splitlines() if "BOC exposure change, cycle 7 -> 8" in l]
        print(f"C3b seed {i}: JSON resid_max {rep:.4f}  report line: {line[0].strip() if line else 'MISSING'}  my max |BOC8 - BOC7| {my_res:.4f}")
        txt_val = float(line[0].split("max")[1].split()[0]) if line else float("nan")
        if not line or abs(my_res - rep) > 1e-3 or abs(txt_val - my_res) > 1e-3:
            fails["C3b"].append((i, rep, my_res))
        dF = abs(res[i]["F"] - r["best"]["F"])
        dL = abs(res[i]["L_efpd"] - r["best"]["L_efpd"])
        print(f"C4a seed {i}: my F {res[i]['F']:.6f} vs JSON {r['best']['F']:.6f} (diff {dF:.1e}); "
              f"EFPD {res[i]['L_efpd']:.2f} vs {r['best']['L_efpd']:.2f}; PBPR {res[i]['pbpr']:.4f} vs {r['best']['pbpr']:.4f}; "
              f"SDM {res[i]['sdm']:+.5f} vs {r['best']['sdm']:+.5f}; cost {res[i]['cost']:.2f} vs {r['best']['cost']:.2f}; "
              f"fresh {res[i]['n_fresh']} vs {r['best']['n_fresh']}")
        if dF > 1e-3 or dL > 0.5:
            fails["C4a"].append((i, dF, dL))
        # C7: adjacency count
        mine = adj_once_interior(lds[-1]["age"])
        print(f"C7 seed {i}: my interior once-burned face pairs {mine}  reported {r['best']['n_adj_once']}")
        if mine != r["best"]["n_adj_once"]:
            fails["C7"].append((i, mine, r["best"]["n_adj_once"]))

    # C2c: best F never decreases in the rerun histories
    for r in runs:
        bF = [h["best_F"] for h in r["history"]]
        dec = [k for k in range(1, len(bF)) if bF[k] < bF[k - 1] - 1e-9]
        print(f"C2c seed {r['seed']}: history rows {len(bF)}, best F decreases at gens {dec}")
        if dec:
            fails["C2c"].append((r["seed"], dec))

    # hooked short GA run: every genome in every generation (C1g, C1h, C1i) and the elite (C2c)
    stats = dict(n=0)

    def hook(gen, parents, pres, children, cres, lineage):
        """Check every parent and child genome of the generation."""
        groups = (("parent", parents), ("child", children)) if gen == 1 else (("child", children),)
        for nm, grp in groups:
            for i, g in enumerate(grp):
                stats["n"] += 1
                if g.dmax != 2.0:
                    fails["C1g"].append(("ga", gen, i))
                dec = g.dec
                mv = dec["dest"] >= 0
                j = dec["dest"][mv]
                if not (np.allclose(g.dr[mv], rr[j] - rr[mv], atol=1e-9, rtol=0) and np.allclose(g.dth[mv], tt[j] - tt[mv], atol=1e-9, rtol=0)):
                    fails["C1h"].append(("ga move", gen, nm, i))
                for k in np.flatnonzero(dec["fresh"]):
                    t = types[dec["design"][k]]
                    if abs(g.u[k] - UD[t][0]) > 1e-12 or abs(g.d[k] - UD[t][1]) > 1e-12:
                        fails["C1h"].append(("ga fresh", gen, nm, i))
                        break
                d2 = C.decode(cl, C.Genome(g.dr, g.dth, g.u, g.d, g.dmax))
                if not (np.array_equal(d2["dest"], dec["dest"]) and np.array_equal(d2["design"], dec["design"])):
                    fails["C1i"].append(("ga", gen, nm, i))
        # elite: child 0 is the best parent, unchanged
        e = int(np.argmax([r["F"] for r in pres]))
        if lineage[0][0] != e or children[0].key() != parents[e].key():
            fails["C2c"].append(("elite", gen))

    C.run(seed=3, pop_size=30, n_gen=8, cl=cl, hook=hook)
    print("hooked GA genomes checked:", stats["n"])
    for k, v in fails.items():
        print(f"{k}: {'PASS' if not v else 'FAIL'}  failures={len(v)}  first={v[:3]}")


if __name__ == "__main__":
    main()
