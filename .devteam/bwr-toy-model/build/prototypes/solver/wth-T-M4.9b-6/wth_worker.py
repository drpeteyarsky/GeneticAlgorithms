"""Timing worker of T-M4.9-12 and WT-h / WT-h2 (CALC-004 v3, dispatch D-0025).

One process of one model version. The driver starts it as
``python -I -B wth_worker.py <version folder> <entry> <core> <P>`` with ``OPENBLAS_NUM_THREADS=1`` (and the
OMP / MKL equivalents) in the environment. The worker builds the model and the call's inputs, makes one
untimed warm-up call, writes one ready line, then answers each ``t`` line on standard input with the
wall time of one call (``time.perf_counter``), and stops on ``q`` or end of input.

Parameters (command line)
    version folder: an export holding ``ssga/`` (and ``toybwr/`` at 2.x). It is put first on
        ``sys.path``; ``-I`` keeps the tooling folder and any ``PYTHON*`` variable out.
    entry: ``patterns`` (``m.evaluate_patterns(pat)``, ``pat = m.decode(X)`` made once, untimed) or
        ``population`` (``reference_ga.evaluate_population(lay, genomes, 1)``, one cycle).
    core: 240, 560 or 764 (the data file ``ssga/data/bwr_toy_data[_<core>].json`` of the export).
    P: rows per call.

Inputs of the calls (SPEC-TECH-001 11.2, 11.3; as CALC-004 v1 and v2)
    patterns: X = first P rows of ``default_rng(2026).random((300, n_cand))``.
    population: the reference genome plus P - 1 ``random_genome(lay, rng)`` draws from one
        ``rng = default_rng(2026)``.

Output (standard output, one JSON object per line)
    ready line: ``{"ready": true, "pid", "blas", "version", "warm", "py"}``; ``blas`` is the thread
        count read from OpenBLAS itself, ``version`` the model's ``version`` attribute (None on v0).
    per ``t``: ``{"t": seconds}``.

Errors
    Any exception goes to standard error and ends the process with a non-zero code; the driver then
    stops the window (a void series is never kept).

Assumptions
    numpy bundles scipy-openblas (``numpy.libs/libscipy_openblas*.so``); if it is not found, ``blas`` is
    reported as -1 and the driver treats the series as void.
"""
import ctypes
import glob
import json
import os
import platform
import sys
import time


def blas_threads():
    """Return OpenBLAS's own thread count, or -1 when the bundled library cannot be found."""
    import numpy
    libs = glob.glob(os.path.join(os.path.dirname(numpy.__file__), "..", "numpy.libs", "libscipy_openblas*.so"))
    for p in libs:
        lib = ctypes.CDLL(p)
        for name in ("scipy_openblas_get_num_threads64_", "scipy_openblas_get_num_threads"):
            if hasattr(lib, name):
                return int(getattr(lib, name)())
    return -1


def build(folder, entry, core, P):
    """Build the model and return (call, model version or None).

    Args:
        folder: the version export (put first on sys.path).
        entry: ``patterns`` or ``population``.
        core: 240, 560 or 764.
        P: rows per call.

    Returns:
        A zero-argument function making one call, and the model's ``version`` attribute (None on v0).
    """
    sys.path.insert(0, folder)
    import numpy as np
    from ssga import bwr_toy
    name = "bwr_toy_data.json" if core == 240 else f"bwr_toy_data_{core}.json"
    m = bwr_toy.ToyBWR(os.path.join(folder, "ssga", "data", name))
    if entry == "patterns":
        X = np.random.default_rng(2026).random((300, m.n_cand))[:P]
        pat = m.decode(X)
        call = lambda: m.evaluate_patterns(pat)  # noqa: E731
    elif entry == "population":
        from ssga import reference_ga as R
        lay = R.Layout(m)
        rng = np.random.default_rng(2026)
        genomes = [R.reference_genome(lay)] + [R.random_genome(lay, rng) for _ in range(P - 1)]
        call = lambda: R.evaluate_population(lay, genomes, 1)  # noqa: E731
    else:
        raise ValueError(f"unknown entry {entry!r}")
    return call, getattr(m, "version", None)


def main():
    """Serve timing requests on standard input (see the module docstring)."""
    folder, entry, core, P = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    call, version = build(folder, entry, core, P)
    t0 = time.perf_counter()
    call()                                   # untimed warm-up (its time is recorded, not used)
    warm = time.perf_counter() - t0
    print(json.dumps(dict(ready=True, pid=os.getpid(), blas=blas_threads(), version=version, warm=warm,
                          py=platform.python_version())), flush=True)
    for line in sys.stdin:
        cmd = line.strip()
        if cmd == "q":
            break
        t0 = time.perf_counter()
        call()
        t = time.perf_counter() - t0
        print(json.dumps(dict(t=t)), flush=True)


if __name__ == "__main__":
    main()
