"""TE independent reference-loading table (T-M4.13-9): evaluate the reference loading alone, in a fresh
process, through the ssga adapter's data files; also read row 0 of the version's own regression baseline
(c<core>_base, batch of 21). Usage: python -I ref_check.py EXPORT OUT.json"""
import os, sys, json
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[v] = "1"
sys.dont_write_bytecode = True
root, out = sys.argv[1], sys.argv[2]
sys.path.insert(0, root)
import numpy as np
import toybwr
from ssga import bwr_toy as bt
assert os.path.dirname(os.path.dirname(toybwr.__file__)) == os.path.abspath(root)
F = {240: "bwr_toy_data.json", 560: "bwr_toy_data_560.json", 764: "bwr_toy_data_764.json"}
KEYS = ("L_efpd", "shortfall", "pbpr", "rpf_max", "sdm", "k_stuck", "R", "cost", "n_fresh", "cv",
        "violations", "keff", "keff_rod", "rod_x", "n_solve_unconverged", "search_converged")
v = toybwr.MODEL_VERSION
z = np.load(os.path.join(root, f"toybwr/tests/data/bwr_toy_regression_baseline_{v}.npz"))
res = {"version": v}
for n, f in F.items():
    m = bt.ToyBWR(os.path.join(os.path.dirname(bt.DATA_PATH), f))
    r = m.evaluate_patterns(np.asarray(m.reference_pattern)[None])
    alone = {k: np.asarray(r[k])[0].tolist() for k in KEYS}
    base = {k: np.asarray(z[f"c{n}_base/{k}"])[0].tolist() for k in KEYS if f"c{n}_base/{k}" in z.files}
    assert np.array_equal(z["inputs/c%d_patterns" % n][0], m.reference_pattern) if "inputs/c%d_patterns" % n in z.files else True
    res[n] = {"alone": alone, "baseline_row0": base, "identifier": m.version}
json.dump(res, open(out, "w"), indent=1)
print(v, "ok")
