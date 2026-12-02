"""Independent sparse reference solver for the toy BWR diffusion problem (T-M4.2-3 prototype).

What it does
    Builds the one-group, mesh-centred finite-difference loss operator of SPEC-TECH-001 8.2 with
    scipy.sparse, written from the formulas and not from the model's code, and finds the fundamental
    k-eff and flux of K phi = k A phi with a shift-invert Lanczos solve (``scipy.sparse.linalg.eigsh``)
    on the symmetric form K^-1/2 A K^-1/2. A second path (inverse power iteration with a sparse LU)
    checks the first. It then compares k with the model's dense ``toybwr.solve_core`` at m = 4, and
    times the dense solve at m = 8 in a fresh process per case (wall time and peak memory).

    Usage, from the repository root of the team worktree (one BLAS thread, as the lock):
        OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 \
        python <this file> --repo /home/user/ga-team --out <folder>

Assumptions
    SPEC-TECH-001 8.2 and 6.3: node balance divided by Sigma_a h^2; A_ii = 1 + c * (fuel neighbours)
    + beta_out * (outer faces); A_ij = -c; c = D / (Sigma_a h^2); beta_out = d gamma / (d + gamma) /
    (Sigma_a h), d = 2D/h, gamma = (1 - alpha) / (2 (1 + alpha)); symmetry "quarter" puts mirror planes
    on the low-index faces of row 0 and column 0. Refinement by m: every node becomes m x m sub-nodes
    (np.kron of the k-inf map), h becomes h/m. Flux normalised to mean 1 over the fuel.
"""
import argparse
import json
import os
import resource
import subprocess
import sys
import time

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla


def gamma(albedo):
    """Albedo term gamma = (1 - alpha) / (2 (1 + alpha)) (8.2)."""
    return (1.0 - albedo) / (2.0 * (1.0 + albedo))


def assemble(mask, D, sa, h, albedo, symmetry="quarter"):
    """Sparse loss matrix A (CSR) of 8.2 for the fuel nodes of ``mask``, in raster order.

    Args:
        mask: 2D bool, True on fuel. D (cm), sa (1/cm), h (cm). albedo in [0, 1].
        symmetry: "quarter" (mirror planes on the low-index faces) or "none".

    Returns:
        scipy.sparse.csr_matrix (n, n).
    """
    nodes = np.argwhere(mask)
    n = len(nodes)
    idx = -np.ones(mask.shape, np.int64)
    idx[tuple(nodes.T)] = np.arange(n)
    c = D / (sa * h * h)
    g = gamma(albedo)
    d = 2.0 * D / h
    b_out = (d * g / (d + g)) / (sa * h) if g > 0 else 0.0
    diag = np.ones(n)
    rows, cols = [], []
    R, C = nodes[:, 0], nodes[:, 1]
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        rr, cc = R + dr, C + dc
        mirror = ((dr == -1) & (R == 0)) | ((dc == -1) & (C == 0)) if symmetry == "quarter" else np.zeros(n, bool)
        inside = (rr >= 0) & (rr < mask.shape[0]) & (cc >= 0) & (cc < mask.shape[1])
        fuel = np.zeros(n, bool)
        fuel[inside] = mask[rr[inside], cc[inside]]
        fuel &= ~mirror
        diag += np.where(fuel, c, 0.0) + np.where(~fuel & ~mirror, b_out, 0.0)
        i = np.nonzero(fuel)[0]
        rows.append(i)
        cols.append(idx[rr[i], cc[i]])
    r = np.concatenate(rows)
    q = np.concatenate(cols)
    A = sp.coo_matrix((np.full(len(r), -c), (r, q)), shape=(n, n)) + sp.diags(diag)
    return A.tocsr()


def solve_sparse(kmap, D, sa, h, albedo, symmetry="quarter"):
    """Fundamental mode of K phi = k A phi with shift-invert Lanczos on B = K^-1/2 A K^-1/2.

    Returns:
        (k, flux over the fuel nodes in raster order with mean 1, n).
    """
    mask = np.isfinite(kmap)
    A = assemble(mask, D, sa, h, albedo, symmetry)
    kv = kmap[mask]
    s = 1.0 / np.sqrt(kv)
    B = (sp.diags(s) @ A @ sp.diags(s)).tocsc()
    mu, y = spla.eigsh(B, k=1, sigma=0.0, which="LM", tol=0.0)
    phi = np.abs(y[:, 0] * s)
    return 1.0 / mu[0], phi / phi.mean(), len(kv)


def solve_sparse_inverse_power(kmap, D, sa, h, albedo, symmetry="quarter", tol=1e-14, max_iter=200000):
    """Second path: inverse power iteration phi <- A^-1 K phi with a sparse LU; Rayleigh-type k."""
    mask = np.isfinite(kmap)
    A = assemble(mask, D, sa, h, albedo, symmetry).tocsc()
    lu = spla.splu(A)
    kv = kmap[mask]
    phi = np.ones(len(kv))
    k = 1.0
    for it in range(max_iter):
        new = lu.solve(kv * phi)
        k_new = (kv * phi) @ new / ((kv * phi) @ phi)       # = <K phi, A^-1 K phi> / <K phi, phi>
        new /= new.mean()
        done = abs(k_new - k) < tol * k_new and np.abs(new - phi).max() < 1e-12
        phi, k = new, k_new
        if done:
            break
    return k, phi, it + 1


def refine(kmap, m):
    """np.kron refinement of a k-inf map (NaN outside the fuel stays NaN)."""
    return np.kron(kmap, np.ones((m, m)))


CONSTS = {"hot": (1.3, 0.013), "cold": (1.1, 0.0156)}
H = 15.24
ALBEDO = 0.85


def cases(repo):
    """The comparison cases: name -> (k-inf map at assembly level, D, Sigma_a, h, albedo)."""
    sys.path.insert(0, repo)
    import toybwr
    out = {}
    for st in ("hot", "cold"):
        D, sa = CONSTS[st]
        out[f"BM-0{2 if st == 'hot' else 3} N=8 uniform {st}"] = (np.full((8, 8), 1.1), D, sa, H, ALBEDO)
    D, sa = CONSTS["hot"]
    out["two-zone N=8 hot (k-inf 1.25 | 1.05, made up)"] = (np.tile(np.array([1.25] * 4 + [1.05] * 4), (8, 1)), D, sa, H, ALBEDO)
    for size, name in ((240, "bwr_toy_data.json"), (560, "bwr_toy_data_560.json"), (764, "bwr_toy_data_764.json")):
        mdl = toybwr.ToyBWR(os.path.join(repo, "toybwr", "data", name))
        pat = mdl.reference_pattern
        kin = mdl.kinf_hot(mdl.cand_type[pat], mdl.cand_E0[pat])
        kmap = np.full(mdl.mask.shape, np.nan)
        kmap[tuple(np.argwhere(mdl.mask).T)] = kin
        p = mdl.hot
        out[f"c{size} reference loading BOC hot"] = (kmap, p["D"], p["sigma_a"], p["h"], p["albedo"])
    return out


def code_k(repo, kmap, D, sa, h, albedo, m):
    """The model's dense ``solve_core`` k at refinement m."""
    sys.path.insert(0, repo)
    import toybwr
    k, flux, power = toybwr.solve_core(refine(kmap, m), dict(D=D, sigma_a=sa, h=h / m, albedo=albedo,
                                                               symmetry="quarter"))
    return float(np.asarray(k).ravel()[0]), np.asarray(flux)


def timed_child(repo, case, m):
    """Child-process body: one dense solve_core at refinement m; print JSON with time and memory."""
    import tracemalloc
    kmap, D, sa, h, albedo = cases(repo)[case]
    import toybwr
    base_rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    tracemalloc.start()
    t0 = time.perf_counter()
    k, _, _ = toybwr.solve_core(refine(kmap, m), dict(D=D, sigma_a=sa, h=h / m, albedo=albedo, symmetry="quarter"))
    wall = time.perf_counter() - t0
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(json.dumps(dict(case=case, m=m, n=int(np.isfinite(refine(kmap, m)).sum()), k=float(np.ravel(k)[0]),
                          wall_s=wall, tracemalloc_peak_MiB=peak / 2**20, maxrss_MiB=rss / 1024,
                          maxrss_before_solve_MiB=base_rss / 1024)))


def main(argv=None):
    """Run the m = 4 agreement table, the sparse self-check, and the m = 8 dense timings."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--child", nargs=2)
    a = ap.parse_args(argv)
    if a.child:
        timed_child(a.repo, a.child[0], int(a.child[1]))
        return 0
    os.makedirs(a.out, exist_ok=True)
    res = {"m4": [], "m8_dense": [], "sparse_only": []}
    for name, (kmap, D, sa, h, albedo) in cases(a.repo).items():
        km = refine(kmap, 4)
        t0 = time.perf_counter()
        ks, phis, n = solve_sparse(km, D, sa, h / 4, albedo)
        ts = time.perf_counter() - t0
        ki, phii, its = solve_sparse_inverse_power(km, D, sa, h / 4, albedo)
        kc, flux = code_k(a.repo, kmap, D, sa, h, albedo, 4)
        fl = np.asarray(flux)[np.isfinite(km)]
        fl = fl / fl.mean()
        row = dict(case=name, n=n, k_sparse=ks, k_inverse_power=ki, inverse_power_iterations=its,
                   k_code=kc, dk_code_sparse=kc - ks, dk_paths=ki - ks,
                   max_dphi_code_sparse=float(np.abs(fl - phis).max()), sparse_s=ts)
        res["m4"].append(row)
        print(f"m=4 {name}: n {n}; k code {kc:.12f}; sparse {ks:.12f}; dk {kc - ks:+.2e}; "
              f"paths {ki - ks:+.1e}; max dphi {row['max_dphi_code_sparse']:.1e}", flush=True)
    for name in ("BM-02 N=8 uniform hot", "c240 reference loading BOC hot"):
        p = subprocess.run([sys.executable, os.path.abspath(__file__), "--repo", a.repo, "--out", a.out,
                            "--child", name, "8"], capture_output=True, text=True, timeout=3600)
        rec = json.loads(p.stdout.strip().splitlines()[-1])
        kmap, D, sa, h, albedo = cases(a.repo)[name]
        ks, _, _ = solve_sparse(refine(kmap, 8), D, sa, h / 8, albedo)
        rec["k_sparse"], rec["dk_code_sparse"] = ks, rec["k"] - ks
        res["m8_dense"].append(rec)
        print(f"m=8 dense {name}: n {rec['n']}; {rec['wall_s']:.2f} s; tracemalloc peak "
              f"{rec['tracemalloc_peak_MiB']:.0f} MiB; max RSS {rec['maxrss_MiB']:.0f} MiB; dk vs sparse "
              f"{rec['dk_code_sparse']:+.1e}", flush=True)
    for name, m in (("BM-02 N=8 uniform hot", 16), ("c764 reference loading BOC hot", 8)):
        kmap, D, sa, h, albedo = cases(a.repo)[name]
        t0 = time.perf_counter()
        ks, _, n = solve_sparse(refine(kmap, m), D, sa, h / m, albedo)
        res["sparse_only"].append(dict(case=name, m=m, n=n, k_sparse=ks, sparse_s=time.perf_counter() - t0))
        print(f"sparse only m={m} {name}: n {n}; k {ks:.12f}; {res['sparse_only'][-1]['sparse_s']:.2f} s", flush=True)
    import numpy, scipy
    res["env"] = dict(python=sys.version.split()[0], numpy=numpy.__version__, scipy=scipy.__version__,
                      blas_threads={v: os.environ.get(v) for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS",
                                                                     "MKL_NUM_THREADS")})
    with open(os.path.join(a.out, "results.json"), "w") as f:
        json.dump(res, f, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
