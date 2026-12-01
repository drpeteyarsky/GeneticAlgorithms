"""Diagnostic (not a check): why C3b failed. Rebuilds the C3b patterns exactly as chk_c3_trends.py did and
reports where and when peak RPF occurs; then repeats with a high-exposure burned background (diagnostic variant).
Run from the copy root: python3 check/round-1/diag_c3b.py"""
import sys
sys.path.insert(0, "src")
import numpy as np
import bwr_toy as b
m = b.model(); nodes = m.nodes; npos = m.n_pos
r = np.hypot(nodes[:, 0] + .5, nodes[:, 1] + .5); pos = {tuple(n): k for k, n in enumerate(nodes)}
co = list(np.argsort(r, kind="stable")); batch = m.cand_batch; typ = np.array(m.types)[m.cand_type]
fresh = np.flatnonzero(batch == "fresh")
def fill(fixed, others):
    p = -np.ones(npos, int)
    for k, c in fixed.items(): p[k] = c
    it = iter(others)
    for k in co:
        if p[k] < 0: p[k] = next(it)
    return p
def peak_info(p):
    """Re-run the depletion like evaluate_patterns and report the max-RPF node and state."""
    t = m.cand_type[p][None]; E = m.cand_E0[p][None].copy(); phi = None; best = (0, None, None)
    nlim = min(m.n_steps, int(np.ceil(m.target_E / m.dE - 1e-9))) + 1
    for s in range(m.n_steps + 1):
        kin = m.kinf_hot(t, E); _, phi = b.power_iteration(m.Ainv_hot, kin, phi0=phi, tol=1e-6, beta=m.beta_hot)
        rpf = phi * kin; rpf /= rpf.mean()
        if s < nlim and rpf.max() > best[0]:
            k = int(rpf.argmax()); best = (float(rpf.max()), s, k)
        E = E + rpf * m.dE
    v, s, k = best; c = p[k]
    return f"peak RPF {v:.3f} at state {s}, node {tuple(int(x) for x in nodes[k])}, holding {batch[c]} {typ[c]} E0={m.cand_E0[c]:.1f}"
def adj(a, b_): return abs(nodes[a][0] - nodes[b_][0]) + abs(nodes[a][1] - nodes[b_][1]) == 1
A = [c for c in fresh if typ[c] == "A"]; B = [c for c in fresh if typ[c] == "B"]; C = [c for c in fresh if typ[c] == "C"]
sets = [[A[0], B[0], A[1], C[0]], [A[2], A[3], B[1], B[2]], [B[3], C[1], A[4], B[4]]]
blocks = [(1, 1), (2, 2), (3, 1)]
bg_low = sorted([c for c in range(64) if batch[c] != "fresh"], key=lambda c: m.cand_E0[c])[:npos - 4]
bg_high = sorted([c for c in range(64) if batch[c] != "fresh"], key=lambda c: -m.cand_E0[c])[:npos - 4]
for name, burned in (("as in C3b (lowest-exposure burned background)", bg_low), ("variant: highest-exposure burned background", bg_high)):
    print("==", name)
    for (i0, j0), fs in zip(blocks, sets):
        cl = [pos[(i0 + a, j0 + c)] for a in (0, 1) for c in (0, 1)]
        cands = [k for k in np.argsort(np.abs(r - r[cl].mean())) if k not in cl]; sc = []
        for k in cands:
            if all(not adj(k, s) for s in sc): sc.append(k)
            if len(sc) == 4: break
        pc = fill(dict(zip(cl, fs)), burned); ps = fill(dict(zip(sc, fs)), burned)
        rc = m.evaluate_patterns(pc[None]); rs = m.evaluate_patterns(ps[None])
        print(f"  block {(i0, j0)}: clustered RPF {rc['rpf_max'][0]:.3f} MFLCPR {rc['mflcpr'][0]:.3f} MAPRAT {rc['maprat'][0]:.3f}; "
              f"scattered RPF {rs['rpf_max'][0]:.3f} MFLCPR {rs['mflcpr'][0]:.3f} MAPRAT {rs['maprat'][0]:.3f}")
        print("     clustered:", peak_info(pc)); print("     scattered:", peak_info(ps))
