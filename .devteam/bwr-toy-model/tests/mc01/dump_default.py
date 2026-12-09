"""Dump the default problem of a code tree (MC-2a, MC-2b, MC-2f, MC-1h, MC-1i; TEST-PLAN-MC01 v1.1).

Usage: ``python -I dump_default.py <tree> <out.npz> <out.json>``

Parameters (argv):
    tree: root of an export (X200 or XB); put first on ``sys.path`` so its ``toybwr`` is imported.
    out.npz: every array (attributes, ``tp`` tables, evaluation results) keyed ``<core>/<what>/<key>``.
    out.json: identifiers, ``types``, A and B records and the canonical JSON of each file without
        ``about`` and ``fuel_types``.

Returns: nothing; exit 0 on success. Raises whatever the model raises.
Assumes: each tree is run in its own process, with one BLAS thread and no ``BWR_*`` variable.
"""
import json, os, sys
tree, out_npz, out_json = sys.argv[1:4]
sys.path.insert(0, tree)
import numpy as np
import toybwr

arrs, meta = {}, {}
for n in (240, 560, 764):
    p = toybwr.core_data_path(n)
    m = toybwr.ToyBWR(p)
    c = str(n)
    meta[c] = {"types": list(m.types), "n_cand": int(m.n_cand), "version": m.version,
               "fresh_types": list(getattr(m, "fresh_types", [])) or None}
    for a in ("cand_type", "cand_E0", "cand_batch", "cand_fresh", "cand_cost", "reference_pattern"):
        arrs[f"{c}/attr/{a}"] = np.asarray(getattr(m, a))
    for k, v in m.tp.items():
        arrs[f"{c}/tp/{k}"] = np.asarray(v)
    def put(tag, r):
        for k, v in r.items():
            if k == "model_version":
                meta[c][tag + "/model_version"] = v
            elif v is not None:
                arrs[f"{c}/{tag}/{k}"] = np.asarray(v)
    for s in (0, 1, 2):
        for P in (1, 7, 50):
            put(f"pat_s{s}_P{P}", m.evaluate_patterns(m.decode(np.random.default_rng(s).random((P, m.n_cand)))))
    ref = np.asarray(m.reference_pattern)[None, :]
    put("ref_pattern", m.evaluate_patterns(ref))
    put("ref_loading", m.evaluate_loading(m.cand_type[m.reference_pattern], m.cand_E0[m.reference_pattern],
                                          m.cand_fresh[m.reference_pattern]))
    d = json.load(open(p, encoding="utf-8"))
    meta[c]["AB"] = {t: {k: d["fuel_types"][t][k] for k in ("k0", "k_peak", "E_bo", "b", "cost_Musd",
                     "cold_swing0", "cold_swing_slope", "label")} for t in ("A", "B")}
    rest = {k: v for k, v in d.items() if k not in ("about", "fuel_types")}
    meta[c]["rest"] = json.dumps(rest, sort_keys=True, separators=(",", ":"), ensure_ascii=True, allow_nan=False)
    for sub in ("toybwr", "ssga"):
        q = os.path.join(tree, sub, "data", os.path.basename(p))
        dq = json.load(open(q, encoding="utf-8"))
        meta[c]["rest_" + sub] = json.dumps({k: v for k, v in dq.items() if k not in ("about", "fuel_types")},
                                            sort_keys=True, separators=(",", ":"))
        meta[c]["AB_" + sub] = {t: {k: v for k, v in dq["fuel_types"][t].items()
                                    if k in ("k0", "k_peak", "E_bo", "b", "cost_Musd", "cold_swing0",
                                             "cold_swing_slope")} for t in ("A", "B")}
np.savez(out_npz, **arrs)
json.dump(meta, open(out_json, "w"), indent=1, sort_keys=True)
print("dumped", len(arrs), "arrays")
