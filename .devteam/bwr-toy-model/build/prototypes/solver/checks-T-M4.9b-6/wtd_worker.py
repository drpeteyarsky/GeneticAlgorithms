"""Timing worker of windows WT-d and WT-d2 (CALC-004 v2, T-M4.4-8; SPEC-TECH-001 11.1, 11.2, 11.3).

What it does
    Runs in its own fresh process for one version folder (an export slot, for example
    ``slot-a/v0``). It sets one BLAS thread before numpy is imported (11.1 rule 1), puts the version
    folder first on ``sys.path``, then reads one JSON command per line on standard input and answers
    one JSON line on standard output. The parent (``wtd_run.py``) drives it one call at a time.

Usage
    ``python3 -B wtd_worker.py <version folder>`` (``-B`` so that no ``__pycache__`` is written into
    the slot, which keeps the slot trees byte-identical).

Commands (JSON objects with key ``op``)
    - ``setup``: {"entry": "patterns" | "population" | "checks", "core": 240 | 560 | 764, "P": int}.
      Builds the model (and the GA ``Layout`` for "population") and the inputs. Answers the setup
      time, the BLAS thread count actually in use, the load averages and the model's ``version``
      attribute (None on v0).
    - ``call``: one timed call of the entry point, after ``gc.collect()``; answers {"t": seconds}.
    - ``checks_pair``: {"first": "eval" | "checks"}: one pair of the checks-alone row (8.4); answers
      t_eval, t_checks, t_decode, t_diag and n_cap (version under test only).
    - ``exit``: ends the process.

Inputs (11.2, 11.3)
    - ``patterns`` and ``checks``: X = the first P rows of ``default_rng(2026).random((300, n_cand))``;
      the call is ``m.evaluate_patterns(m.decode(X))``.
    - ``population``: the reference genome plus P - 1 genomes from ``random_genome(lay, rng)`` with
      ``rng = default_rng(2026)``; the call is ``evaluate_population(lay, genomes, n_cycles=1)``.

Errors
    Any exception in a command is answered as {"error": "<type>: <message>"}; the parent stops.

Assumptions
    Both versions expose ``ssga.bwr_toy.ToyBWR`` and ``ssga.reference_ga``; the data files are in
    ``<version>/ssga/data/``. The OpenBLAS thread count is read through ctypes from the OpenBLAS
    library numpy loaded (numpy wheels bundle ``scipy_openblas64_``).
"""
import os
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"          # before numpy is imported (11.1 rule 1)

VERSION_DIR = os.path.abspath(sys.argv[1])
sys.path.insert(0, VERSION_DIR)

import ctypes  # noqa: E402
import gc  # noqa: E402
import json  # noqa: E402
import time  # noqa: E402

import numpy as np  # noqa: E402

DATA = {240: "bwr_toy_data.json", 560: "bwr_toy_data_560.json", 764: "bwr_toy_data_764.json"}


def blas_threads():
    """Return the OpenBLAS thread count in use, or -1 if no OpenBLAS library is found.

    Reads /proc/self/maps for the OpenBLAS shared object numpy loaded and calls its
    ``*openblas_get_num_threads*`` function.
    """
    path = None
    with open("/proc/self/maps") as f:
        for line in f:
            if "openblas" in line.lower() and ".so" in line:
                path = line.split()[-1]
                break
    if path is None:
        return -1
    lib = ctypes.CDLL(path)
    for name in ("scipy_openblas_get_num_threads64_", "openblas_get_num_threads64_", "openblas_get_num_threads"):
        fn = getattr(lib, name, None)
        if fn is not None:
            return int(fn())
    return -1


class State:
    """What ``setup`` built: the model, the inputs and the timed call."""
    m = None
    X = None
    pat = None
    call = None
    entry = None


def setup(entry, core, P):
    """Build the model and inputs for one configuration and return the setup record.

    Args:
        entry: "patterns", "population" or "checks".
        core: 240, 560 or 764.
        P: population size.

    Returns:
        dict with setup_s, blas, loadavg, version (``m.version`` or None) and the shapes.
    """
    from ssga.bwr_toy import ToyBWR
    t0 = time.perf_counter()
    m = ToyBWR(os.path.join(VERSION_DIR, "ssga", "data", DATA[core]))
    State.m, State.entry = m, entry
    if entry in ("patterns", "checks"):
        X = np.random.default_rng(2026).random((300, m.n_cand))[:P]
        State.X = X
        State.pat = m.decode(X)
        State.call = lambda: m.evaluate_patterns(m.decode(X))
    elif entry == "population":
        from ssga import reference_ga as R
        lay = R.Layout(m)
        rng = np.random.default_rng(2026)
        genomes = [R.reference_genome(lay)] + [R.random_genome(lay, rng) for _ in range(P - 1)]
        State.call = lambda: R.evaluate_population(lay, genomes, n_cycles=1)
    else:
        raise ValueError(f"unknown entry {entry!r}")
    setup_s = time.perf_counter() - t0
    return dict(setup_s=setup_s, blas=blas_threads(), loadavg=list(os.getloadavg()),
                version=getattr(m, "version", None), n_cand=int(m.n_cand), n_pos=int(m.n_pos))


def timed(fn):
    """Run ``fn`` once after ``gc.collect()`` and return (seconds, result)."""
    gc.collect()
    t0 = time.perf_counter()
    out = fn()
    return time.perf_counter() - t0, out


def checks_pair(first):
    """One pair of the checks-alone row (SPEC-COMP-M4.3-CHECKS 8.4) on the version under test.

    Times ``m.evaluate_patterns(pat)`` and the checks a GA evaluation pays
    (``checks.as_keys(X, ...)`` then ``checks.as_patterns(pat, ...)``), in the order ``first`` gives.
    Then, for information, ``m.decode(X)`` alone and ``m._finish_diagnostics(...)`` alone, on the
    evaluation's own arrays.

    Returns:
        dict t_eval, t_checks, t_decode, t_diag (seconds), n_cap (seam solves at their cap, summed).
    """
    from toybwr import checks
    m, X, pat = State.m, State.X, State.pat
    ck = m._ctx("decode(keys)"), m._ctx("evaluate_patterns(pat)")

    def run_checks():
        checks.as_keys(X, m.n_cand, ck[0])
        checks.as_patterns(pat, m.n_pos, m.n_cand, ck[1])

    res = None
    if first == "eval":
        t_eval, res = timed(lambda: m.evaluate_patterns(pat))
        t_checks, _ = timed(run_checks)
    else:
        t_checks, _ = timed(run_checks)
        t_eval, res = timed(lambda: m.evaluate_patterns(pat))
    t_decode, _ = timed(lambda: m.decode(X))
    cap = np.asarray(res["n_solve_unconverged"])
    t_diag, _ = timed(lambda: m._finish_diagnostics(res["keff"], res["keff_rod"], cap))
    return dict(t_eval=t_eval, t_checks=t_checks, t_decode=t_decode, t_diag=t_diag, n_cap=int(cap.sum()))


def main():
    """Answer commands until ``exit`` or end of input."""
    out = sys.stdout
    print(json.dumps(dict(ready=True, pid=os.getpid(), version_dir=VERSION_DIR)), file=out, flush=True)
    for line in sys.stdin:
        cmd = json.loads(line)
        op = cmd["op"]
        try:
            if op == "exit":
                break
            if op == "setup":
                ans = setup(cmd["entry"], cmd["core"], cmd["P"])
            elif op == "call":
                ans = dict(t=timed(State.call)[0])
            elif op == "checks_pair":
                ans = checks_pair(cmd["first"])
            else:
                raise ValueError(f"unknown op {op!r}")
        except Exception as e:  # reported to the parent, which stops
            ans = dict(error=f"{type(e).__name__}: {e}")
        print(json.dumps(ans), file=out, flush=True)


if __name__ == "__main__":
    main()
