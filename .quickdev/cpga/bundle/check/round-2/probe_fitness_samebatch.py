"""Checker probe, round 2, check C2b adapted: evaluate the 5 best CPGA genomes alone (batch of 5) with the CPGA,
then refeed their cycle-8 loadings to the toy model in one batch of 5 and score them with reference_ga.fitness_terms.
Run from the copy's root: python3 check/round-2/probe_fitness_samebatch.py"""
import json, sys
import numpy as np
sys.path.insert(0, "src")
from ssga import bwr_toy, cpga as C, reference_ga as R
m = bwr_toy.ToyBWR("data/bwr_toy_data.json"); cl = C.CLayout(m)
gs = []
for s in range(5):
    b = json.load(open(f"out/run_seed{s}.json"))["best_genome"]
    gs.append(C.express(cl, C.Genome(b["dr"], b["dth"], b["u"], b["d"], b["dmax"])))
res = C.evaluate_population(cl, gs, keep_loadings=True)
T = np.array([r["loadings"][-1]["type"] for r in res]); E0 = np.array([r["loadings"][-1]["E0"] for r in res])
FR = np.array([r["loadings"][-1]["fresh"] for r in res])
ft = R.fitness_terms(m, m.evaluate_loading(T, E0, fresh=FR))
ok = True
for i in range(5):
    d = abs(float(ft["F"][i]) - res[i]["F"]); ok &= d <= 1e-9
    print(f"seed {i}: reference fitness_terms F {float(ft['F'][i]):.9f}  CPGA F {res[i]['F']:.9f}  diff {d:.2e}")
print("weights in cpga.py source:", [w for w in ("100", "160", "0.2") if w in open("src/ssga/cpga.py").read()])
print("C2b:", "PASS" if ok else "FAIL")
