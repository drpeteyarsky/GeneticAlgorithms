"""Re-run the reference GA and the CPGA (toy model 2.0.0, seeds 0-4, default settings) with a read-only
hook that scores every design with the AFGA fitness as well (docs/afga/spec.md Section 6).

The hook draws no random numbers, so each run repeats the committed run in results/cpga/ exactly; the
script checks that the best F of every generation matches the committed history and stops if not.
Writes results/afga/rescore/<ga>_designs_seed<s>.json (one row per design per generation, generation 0
included: F_ref, F_AF, the AFGA parts, pbpr, sdm, L_efpd, cost, n_fresh).
Run from the repository root:  python3 benchmarks/afga_rescore_runs.py   (about 6 minutes on 4 workers)
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import json  # noqa: E402
import sys  # noqa: E402
from multiprocessing import Pool  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from ssga import afga as A, bwr_toy, cpga as C, reference_ga as R  # noqa: E402

OUT = os.path.join(ROOT, "results", "afga", "rescore")
COLS = ("F_ref", "F_AF", "p_pbpr", "r_pbpr", "p_sdm", "r_sdm", "pbpr", "sdm", "L_efpd", "cost", "n_fresh")
COMMITTED = {"reference": os.path.join(ROOT, "results", "cpga", "reference-ga"), "cpga": os.path.join(ROOT, "results", "cpga")}


def job(arg):
    ga, seed = arg
    m = bwr_toy.ToyBWR()
    rows = []

    def add(gen, res):
        for i, r in enumerate(res):
            s = A.score_result(m, r)
            d = dict(r, F_ref=r["F"], **s)
            rows.append([gen, i] + [round(float(d[k]), 6) for k in COLS])

    def hook(gen, parents, parent_results, children, child_results, lineage):
        if gen == 1:
            add(0, parent_results)
        add(gen, child_results)

    out = (R.run(seed=seed, model=m, hook=hook) if ga == "reference" else C.run(seed=seed, model=m, hook=hook))
    with open(os.path.join(COMMITTED[ga], f"run_seed{seed}.json")) as f:
        old = json.load(f)
    same = [h["best_F"] for h in out["history"]] == [h["best_F"] for h in old["history"]]
    if not same or old["model_version"] != m.version:
        raise RuntimeError(f"{ga} seed {seed} does not repeat the committed run")
    with open(os.path.join(OUT, f"{ga}_designs_seed{seed}.json"), "w") as f:
        json.dump(dict(columns=["gen", "index"] + list(COLS), rows=rows, model_version=m.version), f, separators=(",", ":"))
    return ga, seed, len(rows)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    with Pool(4) as p:
        for r in p.map(job, [(g, s) for g in ("reference", "cpga") for s in range(5)]):
            print(*r)
