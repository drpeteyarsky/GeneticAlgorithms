#!/usr/bin/env python3
"""Identity check of a lean D-0012 export against its D-0009 export (F-0225, Team Lead's identity rule).

What it does
    For one export, ``run`` evaluates every case of the class check's ``regression`` set
    (SPEC-TECH-001 7.1) and the whole ``adversarial`` set (6.6, 370 loadings per core, one batch per
    core), with the case builder and evaluator of ``../class_check.py`` (``build_cases``,
    ``evaluate_case``), plus the timing worker's headline population (240 core, P = 75, one cycle,
    seed 2026) through ``reference_ga.evaluate_population``. It saves every output array, every
    search trace and, for every seam solve (``ToyBWR._solve``), its per-row ``iterations`` and
    ``capped`` (and ``it_f32``, ``restarts`` where the method reports them). ``compare`` reads two
    such files and reports, key by key, whether they are bit-identical (same dtype, shape and bytes,
    NaN equal to NaN), and for keys that differ the largest absolute difference. ``pair`` runs
    ``run`` for both exports, each in its own fresh process with one BLAS thread, then ``compare``.

Usage
    python3 -B identity_check.py pair --old ../c1 --new ../L1 --work DIR [--json OUT.json]
    python3 -B identity_check.py run --export DIR --out FILE.npz       (normally called by ``pair``)
    python3 -B identity_check.py compare --old A.npz --new B.npz [--json OUT.json]

Assumptions
    Linux; numpy as installed; ``../class_check.py`` and ``../../adversarial/`` where D-0010 put them.
    The exports have the solver seam and ``_solve_log`` (D-0009). No timing is made.

Errors
    ``SystemExit`` with status 1 from ``pair`` and ``compare`` when the files are not bit-identical;
    ``subprocess.CalledProcessError`` when a child run fails.
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOLVER_DIR = os.path.dirname(HERE)
ENV1 = {"OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1", "MKL_NUM_THREADS": "1", "PYTHONDONTWRITEBYTECODE": "1"}
LOG_FIELDS = ("iterations", "capped", "it_f32", "restarts")


def _flatten_log(log):
    """Turn a ``_solve_log`` list into flat arrays.

    Args:
        log: list of the info dicts ``ToyBWR._solve`` appended (each with ``which`` and ``method``).

    Returns:
        dict of numpy arrays: ``which`` (1 = hot, 0 = cold) and ``rows`` per solve, and each field
        of ``LOG_FIELDS`` that the method reports, concatenated over the solves in call order.
    """
    import numpy as np
    out = {"which": np.array([e["which"] == "hot" for e in log], np.int8),
           "rows": np.array([len(e["iterations"]) for e in log], np.int64)}
    for f in LOG_FIELDS:
        if log and f in log[0]:
            out[f] = np.concatenate([np.asarray(e[f]) for e in log])
    return out


def cmd_run(a):
    """Evaluate every case of one export in this process and save outputs, traces and solve logs."""
    sys.path.insert(0, os.path.abspath(a.export))
    sys.path.insert(1, SOLVER_DIR)
    import numpy as np
    import ssga.bwr_toy as bt
    import ssga.reference_ga as rg
    import class_check as cc
    if os.path.realpath(os.path.dirname(bt.__file__)) != os.path.realpath(os.path.join(a.export, "ssga")):
        raise RuntimeError(f"ssga imported from {bt.__file__}, not from {a.export}")
    arrays = {}
    for case in cc.build_cases(bt, ("regression", "adversarial")):
        name = case["name"]
        m = case.get("model")
        if case["kind"] == "result":
            m._solve_log = []
        out, trace, _ = cc.evaluate_case(bt, case)
        for k, v in out.items():
            arrays[f"{name}/{k}"] = np.asarray(v)
        for k, v in (trace or {}).items():
            arrays[f"trace/{name}/{k}"] = np.asarray(v)
        if case["kind"] == "result":
            for k, v in _flatten_log(m._solve_log).items():
                arrays[f"log/{name}/{k}"] = v
            m._solve_log = None
    # the headline population of the timing worker (240 core, P = 75, one cycle, seed 2026)
    m = bt.ToyBWR(os.path.join(a.export, "ssga", "data", "bwr_toy_data.json"))
    lay = rg.Layout(m)
    rng = np.random.default_rng(2026)
    rand = [rg.random_genome(lay, rng) for _ in range(255)]
    genomes = [rg.reference_genome(lay)] + rand[:74]
    m._solve_log = []
    r = rg.evaluate_population(lay, genomes, 1)
    for i, v in enumerate(r if isinstance(r, (list, tuple)) else [r]):
        items = v.items() if isinstance(v, dict) else [("value", v)]
        for k, x in items:
            if x is None:
                continue
            try:
                arrays[f"pop/{i}/{k}"] = np.asarray(x, float)
            except (TypeError, ValueError):
                pass
    for k, v in _flatten_log(m._solve_log).items():
        arrays[f"log/pop/{k}"] = v
    np.savez(a.out, **arrays)
    h = hashlib.sha256()
    for k in sorted(arrays):
        h.update(k.encode())
        h.update(np.ascontiguousarray(arrays[k]).tobytes())
    print(json.dumps(dict(export=os.path.abspath(a.export), solver=getattr(bt, "_SOLVER", None),
                          arrays=len(arrays), sha256=h.hexdigest())))


def compare(old, new):
    """Compare two ``run`` files key by key.

    Args:
        old, new: paths of the two .npz files.

    Returns:
        dict with ``bit_identical`` (bool), key counts, ``only_old`` / ``only_new`` key lists,
        ``differing`` {key: largest |difference| or a reason}, ``log_identical`` (every
        ``log/`` array equal, i.e. the same iteration counts and cap flags in every solve) and
        ``outputs_identical`` (every key outside ``log/``).
    """
    import numpy as np
    A, B = np.load(old), np.load(new)
    ka, kb = set(A.files), set(B.files)
    diff = {}
    for k in sorted(ka & kb):
        x, y = A[k], B[k]
        if x.dtype != y.dtype or x.shape != y.shape:
            diff[k] = f"dtype/shape {x.dtype}{x.shape} vs {y.dtype}{y.shape}"
        elif not np.array_equal(x, y, equal_nan=x.dtype.kind == "f"):
            if x.dtype.kind in "fiub":
                diff[k] = float(np.nanmax(np.abs(x.astype(float) - y.astype(float))))
            else:
                diff[k] = "differs"
    only_old, only_new = sorted(ka - kb), sorted(kb - ka)
    log_diff = [k for k in diff if k.startswith("log/")]
    out_diff = [k for k in diff if not k.startswith("log/")]
    return dict(old=os.path.abspath(old), new=os.path.abspath(new), keys=len(ka | kb),
                log_keys=sum(k.startswith("log/") for k in ka | kb),
                bit_identical=not diff and not only_old and not only_new,
                log_identical=not log_diff and not any(k.startswith("log/") for k in only_old + only_new),
                outputs_identical=not out_diff and not any(not k.startswith("log/") for k in only_old + only_new),
                only_old=only_old, only_new=only_new, differing=diff)


def cmd_compare(a):
    """Print (and optionally save) the comparison of two ``run`` files; exit 1 unless bit-identical."""
    rep = compare(a.old, a.new)
    txt = json.dumps(rep, indent=1)
    if a.json:
        with open(a.json, "w") as f:
            f.write(txt + "\n")
    print(txt)
    sys.exit(0 if rep["bit_identical"] else 1)


def cmd_pair(a):
    """Run both exports in fresh one-thread processes, then compare (see module docstring)."""
    env = dict(os.environ, **ENV1)
    env.pop("PYTHONPATH", None)
    os.makedirs(a.work, exist_ok=True)
    files = []
    for exp in (os.path.abspath(a.old), os.path.abspath(a.new)):
        f = os.path.join(os.path.abspath(a.work), os.path.basename(exp) + ".npz")
        r = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), "run", "--export", exp, "--out", f],
                           env=env, capture_output=True, text=True, cwd=a.work)
        if r.returncode:
            sys.stderr.write(r.stderr)
            r.check_returncode()
        print(r.stdout.strip().splitlines()[-1])
        files.append(f)
    cmd_compare(argparse.Namespace(old=files[0], new=files[1], json=a.json))


def main(argv=None):
    """Parse the command line and run one subcommand."""
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("run")
    p.add_argument("--export", required=True)
    p.add_argument("--out", required=True)
    p = sub.add_parser("compare")
    p.add_argument("--old", required=True)
    p.add_argument("--new", required=True)
    p.add_argument("--json")
    p = sub.add_parser("pair")
    p.add_argument("--old", required=True)
    p.add_argument("--new", required=True)
    p.add_argument("--work", required=True)
    p.add_argument("--json")
    a = ap.parse_args(argv)
    {"run": cmd_run, "compare": cmd_compare, "pair": cmd_pair}[a.cmd](a)


if __name__ == "__main__":
    main()
