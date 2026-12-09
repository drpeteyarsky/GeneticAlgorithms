"""Proofs 1 and 2 of MC-02, repeated independently by the Test Engineer (TEST-PLAN-MC02, MC2-P1, MC2-P2, MC2-L2).

Usage:
    python -I proofs.py p1    <base_2.1.0> <cand_L>
    python -I proofs.py p2    <base_2.1.0> <cand_L> <cand_X> <dE> <k_target> <lin_slope> <efpd>
    python -I proofs.py same  <a> <b>

Each <...> is a baseline path without extension (``.npz`` and ``.json`` are read).

p1 (LOADINGS v1.1 3.6, proof 1): every array of the 2.1.0 baseline is in the candidate made
    from L, byte-identical (dtype, shape, bytes), and the candidate holds no other array; the CLI
    texts are equal; the metadata fields that differ are listed.
p2 (EXTRAP v1.1 6.2, proof 2): the X candidate against the L candidate and against 2.1.0:
    (1) every array other than ``L_efpd`` byte-identical; (2) the rows where ``L_efpd`` differs
    equal the capped set of 3.3 from the stored ``keff``, and also "the 2.1.0 ``L_efpd`` equals
    the old cap" (both reported); (3) each changed value equals the R4 rule recomputed from
    ``keff`` times ``efpd`` bit for bit; on non-capped "end" rows the 2.1.0 line recomputed from
    ``keff`` gives the stored value bit for bit (a check of the recomputation); (4) the new keys
    are absent from 2.1.0, ``L_extrapolated`` equals ``keff[:, -1] >= k_target`` and
    ``L_extrap_efpd`` its definition to 1e-9 EFPD; (5) the CLI texts differ only in lines whose
    ``L_efpd`` column moved, and only in that column.
same: every array byte-identical and the CLI texts equal (the stored lock pair against a fresh
    generation); metadata differences listed.

Prints findings line by line and ``RESULT PASS`` or ``RESULT FAIL``; exit 0 or 1.
The model parameters are the same on all three cores in the shipped files (dE 2.5 GWd/t,
k_target 1.0, LRM slope 0.008, EFPD per GWd/t 180/4.6); the caller passes them.
"""
import json
import sys

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from extrap_rule import capped, end_rows, old_L_end, rule_L_end  # noqa: E402


def load(p):
    return np.load(p + ".npz"), json.load(open(p + ".json"))


def same(x, y):
    return x.dtype == y.dtype and x.shape == y.shape and x.tobytes() == y.tobytes()


def meta_diff(ja, jb):
    return sorted(k for k in set(ja) | set(jb) if k not in ("cases", "array_names", "cli") and ja.get(k) != jb.get(k))


def cli_diff(ja, jb):
    out = {}
    for core in ja["cli"]:
        a, b = ja["cli"][core], jb["cli"][core]
        la, lb = a["stdout"].splitlines(), b["stdout"].splitlines()
        rows = [(i, x, y) for i, (x, y) in enumerate(zip(la, lb)) if x != y]
        out[core] = dict(argv_equal=a["argv"] == b["argv"], rc=(a["returncode"], b["returncode"]),
                         n_lines=(len(la), len(lb)), rows=rows)
    return out


ok = True


def check(cond, msg):
    global ok
    print(("ok   " if cond else "FAIL ") + msg)
    ok &= bool(cond)


mode = sys.argv[1]
if mode in ("p1", "same"):
    (A, ja), (B, jb) = load(sys.argv[2]), load(sys.argv[3])
    check(sorted(A.files) == sorted(B.files), f"same array names ({len(A.files)} / {len(B.files)})")
    bad = [k for k in A.files if k not in B.files or not same(A[k], B[k])]
    check(not bad, f"{len(A.files) - len(bad)} of {len(A.files)} arrays byte-identical" + (f"; differ: {bad[:10]}" if bad else ""))
    check(ja["cases"] == jb["cases"], "case records equal")
    cd = cli_diff(ja, jb)
    check(all(not v["rows"] and v["argv_equal"] and v["rc"][0] == v["rc"][1] for v in cd.values()), f"CLI texts equal on {sorted(cd)}")
    print("metadata fields that differ:", meta_diff(ja, jb))
    for k in meta_diff(ja, jb):
        print(f"   {k}: {json.dumps(ja.get(k))[:120]} -> {json.dumps(jb.get(k))[:120]}")
elif mode == "p2":
    (B0, j0), (BL, jL), (BX, jX) = load(sys.argv[2]), load(sys.argv[3]), load(sys.argv[4])
    dE, kt, lin, efpd = map(float, sys.argv[5:9])
    for name, (R, jr) in (("2.1.0", (B0, j0)), ("L candidate", (BL, jL))):
        print(f"--- X candidate against {name}")
        extra = sorted(set(BX.files) - set(R.files))
        check(sorted(set(R.files) - set(BX.files)) == [], "every reference array present in X")
        check(all(k.endswith(("/L_extrapolated", "/L_extrap_efpd")) for k in extra) and len(extra) == 2 * sum(
            1 for c in jr["cases"] if f"{c}/keff" in R.files and jr["cases"][c]["kind"] == "result"),
            f"extra arrays are exactly the two new keys of each result case ({len(extra)})")
        others = [k for k in R.files if not k.endswith("/L_efpd")]
        bad = [k for k in others if not same(R[k], BX[k])]
        check(not bad, f"(1) {len(others) - len(bad)} of {len(others)} arrays other than L_efpd byte-identical" + (f"; differ {bad}" if bad else ""))
        tot_moved = tot_cap = 0
        for k in sorted(R.files):
            if not k.endswith("/L_efpd"):
                continue
            c = k.rsplit("/", 1)[0]
            keff = R[f"{c}/keff"]
            S = keff.shape[1] - 1
            La, Lx = R[k], BX[k]
            moved = La != Lx
            cap = capped(keff, dE, kt)
            at_cap = La == (S + 2) * dE * efpd
            # The 2.1.0 value at the cap, computed as the model computes L_efpd: L in GWd/t times efpd
            at_cap2 = La == (S * dE + 2 * dE) * efpd
            tot_moved += int(moved.sum()); tot_cap += int(cap.sum())
            line = f"{c}: S={S} rows={La.size} end={int(end_rows(keff, kt).sum())} capped(3.3)={np.flatnonzero(cap).tolist()} moved={np.flatnonzero(moved).tolist()} L_efpd==cap={np.flatnonzero(at_cap | at_cap2).tolist()}"
            check(np.array_equal(moved, cap) and np.array_equal(cap, at_cap | at_cap2), "(2) " + line)
            Lr = rule_L_end(keff, dE, kt, lin) * efpd
            if cap.any():
                check(Lx[cap].tobytes() == Lr[cap].tobytes(),
                      f"(3) {c}: moved values equal R4 bit for bit: {[f'{a:.6f}->{b:.6f}' for a, b in zip(La[cap], Lx[cap])]}")
                check(np.all(np.isfinite(Lx[cap])) and np.all(Lx[cap] > La[cap]), f"(3) {c}: moved values finite and above the old cap")
            nc_end = end_rows(keff, kt) & ~cap
            if nc_end.any():
                Lo = old_L_end(keff, dE, kt) * efpd
                check(La[nc_end].tobytes() == Lo[nc_end].tobytes() == Lr[nc_end].tobytes(),
                      f"(3) {c}: non-capped end rows {np.flatnonzero(nc_end).tolist()}: 2.1.0 line and R4 recomputed equal the stored value bit for bit")
            fl, di = BX[f"{c}/L_extrapolated"], BX[f"{c}/L_extrap_efpd"]
            check(f"{c}/L_extrapolated" not in R.files and f"{c}/L_extrap_efpd" not in R.files, f"(4) {c}: new keys absent from {name}")
            expect = np.where(fl, Lx - S * dE * efpd, 0.0)
            check(fl.dtype == np.bool_ and di.dtype == np.float64 and fl.shape == di.shape == La.shape
                  and np.array_equal(fl, end_rows(keff, kt)) and np.all(di[~fl] == 0.0)
                  and np.allclose(di, expect, rtol=0, atol=1e-9),
                  f"(4) {c}: L_extrapolated = end rows ({int(fl.sum())}); L_extrap_efpd = definition (max dev {np.max(np.abs(di - expect)):.2e})")
        print(f"total L_efpd rows moved {tot_moved}; capped set {tot_cap}")
        cd = cli_diff(jr, jX)
        for core, v in cd.items():
            cols_ok = True
            for i, x, y in v["rows"]:
                fx, fy = x.split(), y.split()
                cols_ok &= len(fx) == len(fy) and [a for a, b in zip(fx, fy) if a != b] == [fx[1]] and fx[1] == "880.4"
            check(v["argv_equal"] and v["rc"] == (0, 0) and cols_ok,
                  f"(5) CLI {core}: changed lines {[(i - 1, x.split()[1], y.split()[1]) for i, x, y in v['rows']]} (pattern, old, new); only the L_EFPD column, old value at the cap")
        print("metadata fields that differ:", meta_diff(jr, jX))
print("RESULT", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
