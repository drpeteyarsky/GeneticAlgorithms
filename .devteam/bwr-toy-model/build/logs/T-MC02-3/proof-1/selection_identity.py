"""Selection identity (proofs 1 and 2 of T-MC02-3; SPEC-COMP-MC02-LOADINGS 3.6, LD-11; EXTRAP 6.2, X-2).

Usage: python -I selection_identity.py <repo checkout> <out.npz>

In a fresh interpreter with one BLAS thread, imports ``toybwr`` from the checkout and evaluates, on the
240, 560 and 764 cores:
  * the default problem: the reference keys, then 20 seeded random key vectors;
  * fresh_types ["A", "B"], ["E45G4", "E46G4"] (a library-only choice) and "all": the default reference
    loading given by type name and exposure (as test T-12; on the library-only choice its fresh A and B
    become E45G4 and E46G4, since E-E12 refuses A and B fresh there), and 20 seeded random key vectors.
Seeds: numpy.random.default_rng(31000 + core) for the default problem and default_rng(32000 + core + i)
for the i-th choice. Every result array (``model_version`` aside) and the loadings are saved under
``<core>/<case>/<key>``; the identifiers under ``<core>/<case>/model_version`` as a str array.
"""
import os
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
REPO, OUT = sys.argv[1], sys.argv[2]
sys.path.insert(0, REPO)
import numpy as np  # noqa: E402
import toybwr  # noqa: E402

assert os.path.realpath(os.path.dirname(toybwr.__file__)) == os.path.realpath(os.path.join(REPO, "toybwr"))
CHOICES = (("AB", ["A", "B"]), ("lib", ["E45G4", "E46G4"]), ("all", "all"))
NK = 20
out = {}


def save(prefix, r):
    """Store every array of result dict ``r`` under ``prefix``."""
    for k, v in r.items():
        if v is None:
            continue
        out[f"{prefix}/{k}"] = np.asarray(v) if k != "model_version" else np.array(str(v))


for core in (240, 560, 764):
    m0 = toybwr.ToyBWR(toybwr.core_data_path(core))
    keys = np.vstack([m0.reference_keys()[None, :], np.random.default_rng(31000 + core).random((NK, m0.n_cand))])
    out[f"{core}/default/keys"] = keys
    save(f"{core}/default", m0.evaluate_patterns(m0.decode(keys)))
    ref = m0.reference_pattern
    t0, E0, fr = m0.cand_type[ref], m0.cand_E0[ref], m0.cand_fresh[ref]
    for i, (lab, sel) in enumerate(CHOICES):
        m = toybwr.ToyBWR(toybwr.core_data_path(core), fresh_types=sel)
        # a library-only choice may not load A or B fresh (E-E12): its fresh A and B become E45G4, E46G4
        swap = {"A": "E45G4", "B": "E46G4"} if lab == "lib" else {}
        t1 = np.array([m.types.index(swap.get(m0.types[j], m0.types[j]) if f else m0.types[j])
                       for j, f in zip(t0, fr)])
        save(f"{core}/{lab}_ref", m.evaluate_loading(t1, E0, fr))
        k = np.random.default_rng(32000 + core + i).random((NK, m.n_cand))
        out[f"{core}/{lab}_rand/keys"] = k
        save(f"{core}/{lab}_rand", m.evaluate_patterns(m.decode(k)))
np.savez(OUT, **out)
print(f"{toybwr.MODEL_VERSION} from {REPO}: {len(out)} arrays written to {OUT}")
