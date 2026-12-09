"""Compare two dumps of ``dump_selection.py`` (TEST-PLAN-MC02, MC2-P3).

Usage:
    python -I compare_selection.py identical <old.npz> <new.npz>
    python -I compare_selection.py extrap    <old.npz> <new.npz>

``identical``: every array of ``old`` is in ``new`` and byte-identical (dtype, shape, bytes);
``new`` holds no extra key. Only the identifier (``_model/version`` and the result key
``model_version``) may differ; it is reported, not compared.

``extrap`` (EXTRAP v1.1 6.2, selection identity at X): every array of ``old`` other than
``L_efpd`` byte-identical; ``L_efpd`` differs exactly on the capped set of 3.3 computed from
``old``'s ``keff``; each changed value equals the R4 rule of 3.2 recomputed from ``keff``,
times ``efpd_per_gwdt``, bit for bit; every moved value is at least the old cap; ``new`` has
exactly two extra keys per problem, ``L_extrapolated`` (bool, equal to ``keff[:, -1] >=
k_target``) and ``L_extrap_efpd`` (float64, 0.0 where not flagged, ``(L_efpd - S dE EFPD)``
on flagged rows to 1e-9 EFPD).

Prints one line per problem and a final verdict line ``RESULT PASS`` or ``RESULT FAIL``.
Exit code 0 on PASS, 1 on FAIL.
"""
import sys
from collections import defaultdict

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from extrap_rule import capped, end_rows, rule_L_end  # noqa: E402

mode, fa, fb = sys.argv[1:4]
A, B = np.load(fa), np.load(fb)
ok = True


def same(x, y):
    return x.dtype == y.dtype and x.shape == y.shape and x.tobytes() == y.tobytes()


probs = defaultdict(list)
for k in A.files:
    p, key = k.rsplit("/", 1)
    probs[p.replace("/_model", "").replace("/_inputs", "")].append(k)

n_arrays = n_moved = n_capped_total = 0
for p in sorted(probs):
    if p.endswith("_model") or p.endswith("_inputs"):
        continue
    keys = probs[p]
    bad, notes = [], []
    for k in keys:
        if k.endswith("_model/version") or k.endswith("/model_version"):
            # the identifier: expected to differ between versions (reported, not compared)
            notes.append(f"version {A[k]} -> {B[k]}")
            continue
        n_arrays += 1
        if k not in B.files:
            bad.append(f"missing {k}")
            continue
        if mode == "extrap" and k.endswith("/L_efpd"):
            continue
        if not same(A[k], B[k]):
            bad.append(f"differs {k}")
    extra = sorted(set(k for k in B.files if k.startswith(p + "/") and k.count("/") == p.count("/") + 1)
                   - set(keys))
    if mode == "identical":
        if extra:
            bad.append(f"extra keys {extra}")
    else:
        want = {f"{p}/L_extrapolated", f"{p}/L_extrap_efpd"}
        if set(extra) != want:
            bad.append(f"extra keys {extra}, expected {sorted(want)}")
        g = lambda n: float(A[f"{p}/_model/{n}"])  # noqa: E731
        dE, kt, lin, efpd = g("dE"), g("k_target"), g("lin_slope"), g("efpd_per_gwdt")
        keff = A[f"{p}/keff"]
        S = keff.shape[1] - 1
        La, Lb = A[f"{p}/L_efpd"], B[f"{p}/L_efpd"]
        moved = La != Lb
        cap = capped(keff, dE, kt)
        n_moved += int(moved.sum())
        n_capped_total += int(cap.sum())
        if not np.array_equal(moved, cap):
            bad.append(f"moved rows {np.flatnonzero(moved).tolist()} != capped {np.flatnonzero(cap).tolist()}")
        Lr = rule_L_end(keff, dE, kt, lin) * efpd
        if cap.any() and not (Lb[cap].tobytes() == Lr[cap].tobytes()):
            bad.append(f"moved values != rule: {Lb[cap]} vs {Lr[cap]}")
        if cap.any() and not np.all(Lb[cap] >= (S + 2) * dE * efpd - 1e-9):
            bad.append("moved value below the old cap")
        if cap.any() and not np.all(np.isfinite(Lb[cap])):
            bad.append("moved value not finite")
        fl, di = B[f"{p}/L_extrapolated"], B[f"{p}/L_extrap_efpd"]
        if fl.dtype != np.bool_ or fl.shape != La.shape or di.dtype != np.float64 or di.shape != La.shape:
            bad.append(f"new keys dtype/shape {fl.dtype}{fl.shape} {di.dtype}{di.shape}")
        if not np.array_equal(fl, end_rows(keff, kt)):
            bad.append("L_extrapolated != keff[:, -1] >= k_target")
        expect = np.where(fl, Lb - S * dE * efpd, 0.0)
        if not (np.all(di[~fl] == 0.0) and np.allclose(di[fl], expect[fl], rtol=0, atol=1e-9) and np.all(di >= 0)):
            bad.append(f"L_extrap_efpd != definition (max dev {np.max(np.abs(di - expect)) if di.size else 0})")
        notes.append(f"S={S} rows={La.size} flagged={int(fl.sum())} capped={int(cap.sum())} moved={int(moved.sum())}")
    status = "ok" if not bad else "FAIL"
    ok &= not bad
    print(f"{p}: {status}; {'; '.join(notes)}" + ("" if not bad else " | " + " | ".join(bad)))

print(f"arrays compared: {n_arrays}" + (f"; L_efpd rows moved {n_moved}, capped {n_capped_total}" if mode == "extrap" else ""))
print("RESULT", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
