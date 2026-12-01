"""Checker probe, round 2: settings and output content (C2a, C3a, C4a presence, C4b, C5, C6a, C6b, C7, K5, K6).
Run from the copy's root: python3 check/round-1/probe_outputs.py"""
import csv, json, os, sys
import numpy as np
sys.path.insert(0, "src")
from ssga import cpga as Cg, reference_ga as R
ok = {}
# C2a
same = dict(POP=(Cg.POP_SIZE, R.POP_SIZE, 75), GEN=(Cg.N_GEN, R.N_GEN, 75), HOF=(Cg.N_HOF, R.N_HOF, 5),
            PC=(Cg.P_CROSS, R.P_CROSS, 0.8), PM=(Cg.P_MUT, R.P_MUT, 0.2), F0=(Cg.F0, R.F0, 800), FLOOR=(Cg.F_FLOOR, R.F_FLOOR, None),
            CYC=(Cg.N_CYCLES, R.N_CYCLES, 8))
print("settings (cpga, reference, required):", same)
c2a = all(a == b and (c is None or a == c) for a, b, c in same.values())
for s in range(5):
    r = json.load(open(f"out/run_seed{s}.json"))
    st = r["settings"]
    print(f"seed {s} settings {st}  history rows {len(r['history'])}  hof {len(r['hof'])}")
    c2a &= st["pop"] == 75 and st["gen"] == 75 and st["pc"] == 0.8 and st["pm"] == 0.2 and len(r["history"]) == 76 and len(r["hof"]) == 5
ok["C2a"] = c2a
# C3a
c3a = True
for s in range(5):
    c3a &= os.path.exists(f"out/run_seed{s}.txt") and os.path.exists(f"out/run_seed{s}.json")
    st = json.load(open(f"out/run_seed{s}.json"))["settings"]
    c3a &= st["dmax"] == 2.0 and st["freeze"]
    c3a &= json.load(open(f"out/run_seed{s}.json"))["best"]["resid_max"] == json.load(open(f"out/run_seed{s}.json"))["best"]["resid_max"]
ok["C3a"] = c3a
# C4a presence in comparison.txt
txt = open("out/comparison/comparison.txt").read()
sec = txt.split("(b) BEST AND MEAN")[0]
c4a = all(f"{ga:10s} {s:4d}" in sec for ga in ("CPGA", "reference") for s in range(5))
c4a &= all(f"seed {s}:  CPGA" in sec for s in range(5))
for col in ("EFPD", "PBPR", "SDM", "cost", "fresh(A/B)", "once", "twice"):
    c4a &= col in sec
maps = sec.split("Last-cycle loading maps")[1]
c4a &= all(tok in maps for tok in ("f   A", "f   B", "o", "t"))
print("C4a presence: rows for both GAs x 5 seeds, maps for 5 seeds, columns EFPD/PBPR/SDM/cost/batch counts:", c4a)
# cross-check comparison rows with run JSONs (CPGA and reference)
for s in range(5):
    for ga, p in (("CPGA", f"out/run_seed{s}.json"), ("reference", f"out/reference-ga/run_seed{s}.json")):
        b = json.load(open(p))["best"]
        line = [l for l in sec.splitlines() if l.startswith(f"{ga:10s} {s:4d}")][0]
        v = line.split()
        good = abs(float(v[2]) - b["F"]) < 6e-4 and abs(float(v[3]) - b["L_efpd"]) < 0.06 and int(v[7]) == b["n_fresh"]
        c4a &= good
        if not good:
            print("mismatch", ga, s, line)
ok["C4a_presence"] = c4a
# C4b
rows = list(csv.DictReader(open("out/comparison/fitness_vs_generation.csv")))
c4b = len(rows) == 76 and os.path.getsize("out/comparison/fitness_vs_generation.png") > 10000
for ga, pfx in (("cpga", "out/run_seed{}.json"), ("ref", "out/reference-ga/run_seed{}.json")):
    for s in range(5):
        h = json.load(open(pfx.format(s)))["history"]
        for g in range(76):
            c4b &= abs(float(rows[g][f"{ga}_best_s{s}"]) - h[g]["best_F"]) < 6e-5 and abs(float(rows[g][f"{ga}_mean_s{s}"]) - h[g]["mean_F"]) < 6e-5
print("C4b: csv rows", len(rows), "png bytes", os.path.getsize("out/comparison/fitness_vs_generation.png"), "->", c4b)
ok["C4b"] = c4b
# C5: recompute generation block 61-75, crossed, CPGA and reference medians
c5 = "S5. LOCALITY" in txt and "pairs by generation block" in txt
for name, pat in (("CPGA", "out/pairs_seed{}.json"), ("reference", "out/reference-ga/pairs_seed{}.json")):
    D, DF = [], []
    for s in range(5):
        for r in json.load(open(pat.format(s)))["rows"]:
            gen, cr, mu, F, Fa, Fb, da, db = r[0], r[4], r[5], r[7], r[8], r[9], r[10], r[11]
            if 61 <= gen <= 75 and cr:
                useb = db >= 0 and db < da
                D.append(db if useb else da); DF.append(abs(F - (Fb if useb else Fa)))
    blk = txt.split(f"\n{name}: pairs by generation block")[1]
    line = [l for l in blk.splitlines() if l.strip().startswith("61-75") and "crossed" in l][0].split()
    mine = (len(D), np.median(D), np.median(DF))
    print(f"C5 {name} gens 61-75 crossed: mine n={mine[0]} median dist {mine[1]:.1f} median|dF| {mine[2]:.4f}; reported {line}")
    c5 &= int(line[2]) == mine[0] and abs(float(line[4]) - mine[1]) < 0.06 and abs(float(line[6]) - mine[2]) < 6e-5
ok["C5"] = c5
# C6
c6 = True
for v in ("0.5", "1", "3", "4"):
    c6 &= os.path.exists(f"out/dmax-sweep/run_seed0_dmax{v}.json")
s6 = txt.split("S6. D_MAX FREEZE DATA")[1].split("S7.")[0]
print(s6)
c6 &= all(f"D_max {v:>3}: fresh" in s6 for v in ("0.5", "1", "2", "3", "4"))
for s in range(5):
    h = json.load(open(f"out/run_seed{s}.json"))["history"]
    c6 &= len(h) == 76 and all("n_fresh" in x for x in h)
ok["C6a"] = c6
# C7
s7 = txt.split("S7. EVALUATIONS")[1]
print(s7)
c7 = "Run time per run" in s7 and all(k in s7 for k in ("mean snap", "forced", "off-core", "poor", "repairs", "adjacent once pairs", "unexpressed design expressed"))
c7 &= all(json.load(open(f"out/reference-ga/run_seed{s}.json")).get("time_s") is not None for s in range(5))
ok["C7_presence"] = c7
# K5, K6
ok["K5"] = all(len(json.load(open(f"out/reference-ga/pairs_seed{s}.json"))["rows"]) > 0 for s in range(5))
ts = [json.load(open(f"out/run_seed{s}.json"))["time_s"] for s in range(5)] + \
     [json.load(open(f"out/dmax-sweep/run_seed0_dmax{v}.json"))["time_s"] for v in ("0.5", "1", "3", "4")]
print("CPGA run times (s):", [round(t, 1) for t in ts])
ts += [json.load(open(f"out/unfrozen/run_seed{s}_unfrozen.json"))["time_s"] for s in range(5)]
print("CPGA run times incl. unfrozen (s):", [round(t, 1) for t in ts])
ok["K6"] = max(ts) <= 180
# C6b: unfrozen arm
c6b = True
anydiff = False
ublk = txt.split("UNFROZEN D_MAX ARM")[1] if "UNFROZEN D_MAX ARM" in txt else ""
c6b &= bool(ublk)
for s in range(5):
    r = json.load(open(f"out/unfrozen/run_seed{s}_unfrozen.json"))
    st = r["settings"]
    good = (st["freeze"] is False and st["pop"] == 75 and st["gen"] == 75 and len(r["history"]) == 76)
    good &= all(0.5 <= h["best_dmax"] <= 4 and 0.5 <= h["mean_dmax"] <= 4 for h in r["history"])
    good &= abs(r["best_genome"]["dmax"] - r["history"][-1]["best_dmax"]) < 1e-12
    anydiff |= r["best_genome"]["dmax"] != 2.0
    b = r["best"]
    rows = [l for l in ublk.splitlines() if l.strip().startswith(f"{s} ") or l.startswith(f"   {s} ")]
    if rows:
        v = rows[0].split()
        good &= abs(float(v[1]) - b["F"]) < 6e-4 and abs(float(v[2]) - b["L_efpd"]) < 0.06 and int(v[5]) == b["n_fresh"] \
            and abs(float(v[7]) - r["best_genome"]["dmax"]) < 6e-3
        print(f"C6b seed {s}: table row {rows[0].strip()}  | JSON F {b['F']:.4f} EFPD {b['L_efpd']:.2f} fresh {b['n_fresh']} D_max {r['best_genome']['dmax']:.4f} freeze {st['freeze']}  -> {good}")
    else:
        good = False
        print(f"C6b seed {s}: no table row")
    c6b &= good
c6b &= anydiff
# blend and mutate unfrozen genomes: D_max changes and stays in bounds
from ssga import bwr_toy
m = bwr_toy.ToyBWR("data/bwr_toy_data.json"); cl = Cg.CLayout(m); rng = np.random.default_rng(4242)
G = [Cg.express(cl, Cg.random_genome(cl, rng, dmax=float(rng.uniform(0.5, 4)), freeze=False)) for _ in range(60)]
nchg_b = nchg_m = nout = 0
for _ in range(2000):
    a, bb = rng.choice(len(G), 2, replace=False)
    c1, c2, w = Cg.blend(rng, G[a], G[bb], False)
    h, (kind, k) = Cg.mutate(cl, rng, G[a], False)
    nchg_b += c1.dmax != G[a].dmax
    nchg_m += (kind == "dmax") and h.dmax != G[a].dmax
    nout += sum(not (0.5 <= z.dmax <= 4) for z in (c1, c2, h))
print(f"C6b operators (unfrozen): blends changing D_max {nchg_b}/2000, D_max mutations that changed it {nchg_m}, out of bounds {nout}")
c6b &= nchg_b > 0 and nchg_m > 0 and nout == 0
print("C6b unfrozen best D_max values:", [json.load(open(f"out/unfrozen/run_seed{s}_unfrozen.json"))["best_genome"]["dmax"] for s in range(5)])
ok["C6b"] = c6b
for k, v in ok.items():
    print(f"{k}: {'PASS' if v else 'FAIL'}")
