#!/usr/bin/env python3
"""Build checks for the D-0009 candidate and PL exports (T-M3.3-3 to T-M3.3-7, T-M3.6-2). No timing.

These are the Engineer's build checks, not judged results. Class verdicts belong to ``class_check.py``
(T-M3.3-8) and CALC-007; timing belongs to the M3.3 session (WT-2, WT-P).

Subcommands (run from anywhere; every model run happens in a fresh child process with one BLAS
thread, and ``PYTHONDONTWRITEBYTECODE`` keeps the exports free of ``__pycache__``):

``run --export DIR --out FILE.npz``
    In this process (call it through ``determinism``): build the model of each core from the
    export's own data files, evaluate a fixed batch with ``evaluate_patterns`` (the reference
    loading plus every 10th loading of the stored adversarial set, 38 loadings per core), and the
    headline population (240 core, P = 75, one cycle, the timing worker's seed 2026) with
    ``reference_ga.evaluate_population``. Saves every result array, and a summary of the seam log
    (solves, rows, cap hits, and for an adaptive bound the per-row bounds).
``determinism --export DIR [--out-dir DIR]``
    Runs ``run`` twice in two fresh processes and compares every saved array bit for bit.
``selfcheck --export DIR``
    Method-level checks on each core's hot and cold operators with the export's ``ssga._solvers``:
    (a) with the model's bound, float64, no estimation and batch-wide stopping, ``chebyshev``
    equals the export's ``power_iteration`` bit for bit, flat and warm; (b) for each per-row-stopping
    method (the PL variants and C4), each row solved alone takes the same number of iterations as in
    the batch, and k-eff differs by round-off only; (c) the public ``power_iteration``,
    ``solve_core`` and the importance-solve line are byte-identical to the cheb-v0 export's.

Assumptions: the exports and ``build/prototypes/adversarial/`` sit where the D-0009 build put them
(paths relative to this file). Linux, numpy as installed.
"""
import argparse
import ast
import hashlib
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOLVER_DIR = os.path.dirname(HERE)
ADV = os.path.join(SOLVER_DIR, "..", "adversarial", "bwr_toy_adversarial_set.npz")
CORE_FILES = {240: "bwr_toy_data.json", 560: "bwr_toy_data_560.json", 764: "bwr_toy_data_764.json"}
ENV1 = {"OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1", "MKL_NUM_THREADS": "1", "PYTHONDONTWRITEBYTECODE": "1"}


def _child(args):
    """Run this script in a fresh process with one BLAS thread; return its standard output.

    Args:
        args: list of command-line arguments for this script.

    Raises:
        subprocess.CalledProcessError: if the child fails.
    """
    env = dict(os.environ, **ENV1)
    env.pop("PYTHONPATH", None)
    r = subprocess.run([sys.executable, "-B", os.path.abspath(__file__)] + args, env=env,
                       capture_output=True, text=True, check=True)
    return r.stdout


def _import(export):
    """Import ``ssga`` (and numpy) from ``export`` only; return (np, bwr_toy, reference_ga, solvers or None).

    Raises:
        RuntimeError: if ``ssga`` comes from anywhere else.
    """
    sys.path.insert(0, os.path.abspath(export))
    import numpy as np
    import ssga.bwr_toy as bt
    import ssga.reference_ga as rg
    if os.path.realpath(os.path.dirname(bt.__file__)) != os.path.realpath(os.path.join(export, "ssga")):
        raise RuntimeError(f"ssga imported from {bt.__file__}, not from {export}")
    try:
        import ssga._solvers as sv
    except ImportError:
        sv = None
    return np, bt, rg, sv


def cmd_run(a):
    """Evaluate the fixed batches in this process and save every output (see module docstring)."""
    np, bt, rg, _ = _import(a.export)
    adv = np.load(ADV)
    out, log_summary = {}, {}
    for core, fname in CORE_FILES.items():
        m = bt.ToyBWR(os.path.join(a.export, "ssga", "data", fname))
        has_log = hasattr(m, "_solve_log")
        if has_log:
            m._solve_log = []
        pat = np.vstack([m.reference_pattern[None], adv[f"c{core}/patterns"][::10]])
        res = m.evaluate_patterns(pat)
        for k, v in res.items():
            if v is not None:
                out[f"c{core}/{k}"] = np.asarray(v)
        if has_log:
            log = m._solve_log
            s = dict(solves=len(log), rows=int(sum(len(e["iterations"]) for e in log)),
                     cap_rows=int(sum(int(np.sum(e["capped"])) for e in log)),
                     it_max=int(max(int(np.max(e["iterations"])) for e in log)),
                     it_sum=int(sum(int(np.sum(e["iterations"])) for e in log)))
            if log and "beta_row" in log[0]:
                for which, beta in (("hot", m.beta_hot), ("cold", m.beta_cold)):
                    ent = [e for e in log if e["which"] == which]
                    b = np.concatenate([e["beta_row"] for e in ent])
                    est = np.concatenate([e["dr_est"] for e in ent])
                    st = np.concatenate([e["settled"] for e in ent])
                    s[f"{which}_beta"] = float(beta)
                    s[f"{which}_rows"] = int(len(b))
                    s[f"{which}_settled"] = int(st.sum())
                    s[f"{which}_below_beta"] = int((b < beta).sum())
                    s[f"{which}_beta_row_min"] = float(b.min())
                    s[f"{which}_est_above_beta"] = int(np.sum(np.nan_to_num(est, nan=-1.0) > beta))
                    s[f"{which}_est_max"] = float(np.nanmax(est)) if np.isfinite(est).any() else None
                out[f"c{core}/beta_row_hot"] = np.concatenate([e["beta_row"] for e in log if e["which"] == "hot"])
            log_summary[core] = s
            m._solve_log = None
    # the headline population of the timing worker (240 core, P = 75, one cycle)
    m = bt.ToyBWR(os.path.join(a.export, "ssga", "data", CORE_FILES[240]))
    lay = rg.Layout(m)
    rng = np.random.default_rng(2026)
    rand = [rg.random_genome(lay, rng) for _ in range(255)]
    genomes = [rg.reference_genome(lay)] + rand[:74]
    r = rg.evaluate_population(lay, genomes, 1)
    flat = r if isinstance(r, (list, tuple)) else [r]
    for i, v in enumerate(flat):
        if isinstance(v, dict):
            for k, x in v.items():
                if x is not None:
                    try:
                        out[f"pop/{i}/{k}"] = np.asarray(x, float)
                    except (TypeError, ValueError):
                        pass
        else:
            try:
                out[f"pop/{i}"] = np.asarray(v, float)
            except (TypeError, ValueError):
                pass
    np.savez(a.out, **out)
    h = hashlib.sha256()
    for k in sorted(out):
        h.update(k.encode())
        h.update(np.ascontiguousarray(out[k]).tobytes())
    solver = getattr(bt, "_SOLVER", None)
    print(json.dumps(dict(export=os.path.abspath(a.export), solver=solver, arrays=len(out),
                          sha256=h.hexdigest(), log=log_summary)))


def cmd_determinism(a):
    """Run ``run`` twice in fresh processes; compare all arrays bit for bit; print a JSON verdict."""
    import numpy as np
    name = os.path.basename(os.path.abspath(a.export).rstrip("/"))
    os.makedirs(a.out_dir, exist_ok=True)
    reps = []
    for i in (1, 2):
        f = os.path.join(a.out_dir, f"{name}-run{i}.npz")
        reps.append((f, json.loads(_child(["run", "--export", a.export, "--out", f]).strip().splitlines()[-1])))
    A, B = np.load(reps[0][0]), np.load(reps[1][0])
    same_keys = sorted(A.files) == sorted(B.files)
    diff = [k for k in A.files if k not in B.files or not np.array_equal(A[k], B[k], equal_nan=True)]
    print(json.dumps(dict(export=name, solver=reps[0][1]["solver"], arrays=len(A.files), same_keys=same_keys,
                          bit_identical=same_keys and not diff, differing=diff,
                          sha256=[r[1]["sha256"] for r in reps], log=reps[0][1]["log"])))
    for f, _ in reps:
        os.remove(f)


def _func_source(path, names):
    """Return {name: source text} of top-level functions ``names`` in the Python file ``path``."""
    src = open(path).read()
    tree = ast.parse(src)
    return {n.name: ast.get_source_segment(src, n) for n in tree.body
            if isinstance(n, ast.FunctionDef) and n.name in names}


def cmd_selfcheck(a):
    """Method-level checks (a), (b), (c) of the module docstring; print a JSON report."""
    np, bt, _, sv = _import(a.export)
    rep = {}
    # (c) public functions and the importance solve unchanged against cheb-v0
    ref = os.path.join(SOLVER_DIR, "cheb-v0", "ssga", "bwr_toy.py")
    mine = os.path.join(a.export, "ssga", "bwr_toy.py")
    names = ("power_iteration", "solve_core", "build_operator", "dominance_estimate")
    rep["public_unchanged"] = _func_source(ref, names) == _func_source(mine, names)
    imp = "_, phi0 = power_iteration(self.Ainv_cold, np.ones((1, self.n_pos)), tol=1e-12, max_iter=20000)"
    rep["importance_line_unchanged"] = open(mine).read().count(imp) == 1
    if sv is None:
        print(json.dumps(rep))
        return
    rng = np.random.default_rng(9009)
    adv = np.load(ADV)
    rep["cores"] = {}
    for core, fname in CORE_FILES.items():
        m = bt.ToyBWR(os.path.join(a.export, "ssga", "data", fname))
        pat = adv[f"c{core}/patterns"][::25]
        kin_h = m.kinf_hot(m.cand_type[pat], m.cand_E0[pat])
        kin_c = m.kinf_cold(m.cand_type[pat], m.cand_E0[pat]) - m.lim["rod_worth_dk_inf"] * (rng.random(kin_h.shape) < 0.5)
        r = {}
        for which, kin, A, beta in (("hot", kin_h, m.Ainv_hot, m.beta_hot), ("cold", kin_c, m.Ainv_cold, m.beta_cold)):
            # (a) bit-identity with power_iteration, flat and warm
            k0, p0 = bt.power_iteration(A, kin, tol=1e-6, beta=beta)
            k1, p1, _ = sv.chebyshev(A, kin, tol=1e-6, beta=beta)
            warm = p0 * (1.0 + 0.01 * np.sin(np.arange(kin.shape[1])))
            k2, p2 = bt.power_iteration(A, kin, phi0=warm, tol=1e-6, beta=beta)
            k3, p3, _ = sv.chebyshev(A, kin, phi0=warm, tol=1e-6, beta=beta)
            r[f"{which}_bitid_flat"] = bool(np.array_equal(k0, k1) and np.array_equal(p0, p1))
            r[f"{which}_bitid_warm"] = bool(np.array_equal(k2, k3) and np.array_equal(p2, p3))
            # (b) per-row stopping: alone vs in the batch
            A32 = A.astype(np.float32)
            methods = {"cheb-v0-rowstop": dict(rowstop=True), "c1a-rowstop": dict(rowstop=True, adaptive=True),
                       "c1b-rowstop": dict(rowstop=True, Ainv32=A32),
                       "c1a+c1b-rowstop": dict(rowstop=True, adaptive=True, Ainv32=A32)}
            for name, kw in list(methods.items()) + [("c4", None)]:
                for start in ("flat", "warm"):
                    ph = None if start == "flat" else warm
                    if kw is None:
                        kb, pb, ib = sv.lanczos(A, kin, phi0=ph, tol=1e-6)
                    else:
                        kb, pb, ib = sv.chebyshev(A, kin, phi0=ph, tol=1e-6, beta=beta, **kw)
                    its, dk, dp = [], 0.0, 0.0
                    for i in range(len(kin)):
                        pi = None if ph is None else ph[i:i + 1]
                        if kw is None:
                            ka, pa, ia = sv.lanczos(A, kin[i:i + 1], phi0=pi, tol=1e-6)
                        else:
                            ka, pa, ia = sv.chebyshev(A, kin[i:i + 1], phi0=pi, tol=1e-6, beta=beta, **kw)
                        its.append(int(ia["iterations"][0]) == int(ib["iterations"][i]))
                        dk = max(dk, float(abs(ka[0] - kb[i])))
                        dp = max(dp, float(np.abs(pa[0] - pb[i]).max()))
                    r[f"{which}_{name}_{start}"] = dict(same_iterations=f"{sum(its)}/{len(its)}", max_dk=dk, max_dphi=dp,
                                                        cap_rows=int(ib["capped"].sum()))
        rep["cores"][core] = r
    print(json.dumps(rep))


def main(argv=None):
    """Parse the command line and run one subcommand."""
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("run")
    p.add_argument("--export", required=True)
    p.add_argument("--out", required=True)
    p = sub.add_parser("determinism")
    p.add_argument("--export", required=True)
    p.add_argument("--out-dir", default=os.path.join(HERE, "d0009-tmp"))
    p = sub.add_parser("selfcheck")
    p.add_argument("--export", required=True)
    a = ap.parse_args(argv)
    {"run": cmd_run, "determinism": cmd_determinism, "selfcheck": cmd_selfcheck}[a.cmd](a)


if __name__ == "__main__":
    main()
