#!/usr/bin/env python3
"""Timing worker for the M3.3 solver-speed prototype (T-M3.3-2; SPEC-TECH-001 v6 sections 11.1, 11.3, 11.6, 11.7).

Change note (D-0014, F-0245; SPEC-TECH-001 v6.3 11.1 rule 2c, 11.3 "Under decision #14", 11.4)
    Text and one check; k, n_s, comparisons, order and the series engine are unchanged. The WT-AA
    stop rule (``D0013_AA_STOP``) now says that it gates WT-P's judged series, not WT-2 (v6.3 rule 2c).
    The WT-2 headline (v0 against L4) carries its own label ``D0013_WT2_RULE``, "11.3 (a), class S bar
    1.3x (C4)", in place of the v6 table's "1.1x bar" (L4 is the lean export of C4, class S). Plans may
    carry ``same_tree`` (WT-AA: [["v0", "va"]]); before a session from the slots, ``check_same_tree``
    checks that the two versions' slot trees are identical in each slot, and the record keeps the result.

Change note (D-0013, F-0233 option 1 reduced, F-0210; decision #14)
    ``session`` now runs the three reduced D-0013 window plans of ``d0013_plan``, and only those:
    ``--window WT-AA`` (the name-offset A/A run of 11.1 rule 2c: v0 against its byte copy ``va`` at the
    headline, 4 x 65), ``WT-2`` (v0 against L4: the headline 3 x 65, judged, and P = 1 on each core,
    one series each, information) and ``WT-P`` (v0 against Lv: the headline 4 x 65, judged, and the
    five 11.7 item 3 information series). Each window's comparisons are fixed in the plan;
    ``--compare`` is optional and, if given, must name exactly the plan's comparisons. ``--info`` is
    removed. ``planned_length`` sums the plan's own planned times for a D-0013 plan. ``v6_plan`` (the
    full v6 WT-2 grid and the v6 WT-P) is kept as a library function but no longer reachable from the
    command line. The series engine (``paired_series``, ``run_session``) is unchanged: it passes each
    configuration's n_s, and a series stops when both n_s and rule 2's own floor are met.

Change note (D-0011, F-0186, F-0187; SPEC-TECH-001 v6 11.1 rules 2 to 2c)
    ``paired_series`` takes ``first`` ("R" or "C"): the worker started first is also loaded and
    warmed up first, as CALC-011 v3's ``s3_series``. It takes ``r_slot`` ("a" or "b"): R runs from
    that export slot and C from the other one. Series j of a configuration takes cell j mod 4 of the
    fixed cycle (R first, R in a), (C first, R in b), (C first, R in a), (R first, R in b). Pairs are
    unchanged (R first in odd pairs). Every series records its spawn order, slots, pids and the order
    of its start, load, warm-up, call and close events. ``run_paired`` and the new ``session``
    subcommand share one engine, ``run_session``, which also applies rule 2c's series replacement.
    The new ``slots`` subcommand makes the two slot copies of each export and their hash list.
    Before D-0011 every series started, loaded and warmed up R first, from the exports next to this
    file, and ``paired`` reran a whole configuration under rule 3 instead of replacing one series.

What it does
    Times and profiles ``ssga.reference_ga.evaluate_population`` on workspace exports of the
    repository (the folders next to this file: ``v0/``, ``cheb-v0/`` and one folder per candidate).
    Every measurement runs in a fresh Python process (a *child*) whose BLAS thread variables are set
    in its environment before numpy is imported (11.1 rule 1). The parent process only starts
    children, sends them one command at a time and computes the statistics; it never times model
    code itself.

Subcommands
    ``profile``  Instrumented run of one version (11.3 items 3 and 4): per call site of the solver
                 seam ``ToyBWR._solve`` (SPEC-TECH-001 8.9) the solves, rows per solve, iterations,
                 cap hits and wall time; the dense products with the model's inverse matrices; the
                 setup cost of ``ToyBWR(path)`` and ``reference_ga.Layout`` (median of 7 builds).
                 It instruments the seam, not the module-level ``power_iteration`` (6.10).
    ``time``     Unpaired timing (v3 protocol, kept for information runs and calibration): for each
                 configuration, each version in its own fresh child, versions interleaved
                 configuration by configuration (rule 5). One warm-up, then repeats until at least 7
                 repeats and at least 10 s of timed time (rule 2 as v3 wrote it). Reports n, median,
                 Q1, Q3, IQR / median, min, max and range / median, and applies rule 3 (rerun once,
                 later in the session; flag if still above 0.25). With ``--threads default`` it makes
                 the rule 6 information runs instead (1 warm-up + 7 repeats, no minimum time, no
                 stability rule, never judged).
    ``paired``   Paired timing (11.1 rule 2, decision #13): for each configuration and each
                 candidate, ``--k`` series (default 1). Each series has a fresh reference child R and
                 a fresh candidate child C with the same fixed thread count. The child started first
                 (by the rule 2c cycle) is loaded and warmed up first; then pairs: R first in odd
                 pairs, C first in even pairs. ``--slots`` runs R and C from the export slots. Pair i
                 gives r_i = t_R,i / t_C,i. Pairs continue until at least 7 pairs and at least 10 s of
                 timed time (by default on the reference side, as v4 rule 2 states; ``--min-time-on
                 both`` requires it on each side). Reports the median ratio, Q1, Q3, IQR and IQR /
                 median of the ratios, its RSE estimate (11.6), the cost-ratio view c_i = 1 / r_i, and
                 each side's own statistics. Rule 3 applies to IQR / median of the ratios, per series
                 (rule 2c: a series above the limit is replaced once; a second one above flags it).
    ``session``  One timing window of the D-0013 plan (``--window WT-AA``, ``WT-2`` or ``WT-P``; see
                 ``d0013_plan``), with the k x n_s of 11.1 rule 2b, comparisons interleaved series by
                 series, and always from the export slots. It writes the raw file after every series and never
                 overwrites one. ``--plan-only`` prints the plan and its planned length;
                 ``--dry-run`` runs a tiny copy (``--k``, ``--n-s``, ``--configs``) that is not judged.
                 The worker does not compute M, SE or the slot difference D (11.6.1); the raw file
                 holds what the notebook needs for them.
    ``slots``    Makes ``slot-a/<name>`` and ``slot-b/<name>``, byte copies of each export, and a
                 hash list with every file's SHA-256 in the source and in both copies.
    ``child``    Internal: the measuring process. Not for direct use.

Versions
    A version is ``NAME`` or ``NAME:SOLVER``. ``NAME`` is an export folder next to this file (or a
    path). ``SOLVER`` sets the instance's ``_solver`` after the model is built (seam exports only),
    for example ``cheb-v0:cheb-v0-rowstop``. Without it the export's own ``_SOLVER`` is used; an
    export without the seam (``v0``) runs v0's code and can be timed but not profiled.

Configurations
    One configuration is (core, P, cycles). The population is the reference genome followed by
    P - 1 random genomes from ``numpy.random.default_rng(2026)``; 255 random genomes are always
    drawn and then cut, so populations are nested, as in CALC-002 and SPEC-TECH-001 11.3. Grids:
    ``smoke`` (240 core, P = 1 and 75, one cycle), ``headline`` (240, P = 75, one cycle),
    ``default`` (the 24 judged configurations of 11.3), ``info`` (the 15 one-cycle configurations
    of rule 6), ``long`` (the optional long-run cell), ``calc002`` (CALC-002's 30 profile
    configurations), or ``--cores/--P/--cycles`` for any other grid.

Output
    A summary table on standard output and, with ``--out FILE``, one JSON file holding the machine
    details, every raw time, every worker's environment, the load averages before and after each
    configuration, the statistics and the flags.

Assumptions and limits
    * Linux: the BLAS thread count is read from the OpenBLAS library that numpy loaded (via
      ``/proc/self/maps``); it is ``null`` for another BLAS. A judged run (``--threads 1``) whose
      child reports another count is marked void (11.1 rule 1).
    * Iterations per solve are the dense products with ``Ainv_hot`` / ``Ainv_cold`` made inside the
      solve, minus one (one product per iteration plus the final k-eff product), as in CALC-002. A
      method behind the seam that does its products with other matrices (for example a float32
      copy) must report its own counts by setting ``self._last_solve_info = {"iterations": int,
      "capped": bool}`` before it returns; the profiler then uses that instead.
    * A cap hit is a solve whose iterations reach ``power_iteration``'s default ``max_iter`` (5000,
      SPEC-TECH-001 8.8), unless the method reports ``capped`` itself.
    * This tool does not decide whether the machine is idle (11.1 rule 4); it records the load
      averages so the notebook that uses it can.
"""
import argparse
import ctypes
import gc
import hashlib
import inspect
import json
import linecache
import os
import platform
import subprocess
import sys
import time
import traceback

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
THREAD_VARS = ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS")
CORE_FILES = {240: "bwr_toy_data.json", 560: "bwr_toy_data_560.json", 764: "bwr_toy_data_764.json"}
SEED = 2026              # population seed (CALC-002, SPEC-TECH-001 11.3)
N_RANDOM = 255           # random genomes always drawn, so populations are nested
POPS = (1, 16, 64, 75, 256)
MIN_REPEATS = 7          # 11.1 rule 2 (provisional until CALC-011, rule 2a)
MIN_TIME_S = 10.0        # 11.1 rule 2
STABILITY_LIMIT = 0.25   # 11.1 rule 3
INFO_REPEATS = 7         # 11.1 rule 6
SETUP_REPEATS = 7        # 11.3 item 4
RSE_FACTOR = 0.93        # 11.6: RSE of a median ~ 0.93 * (IQR / median) / sqrt(n)
SITE_NAMES = {"haling_shape": "haling", "state_solve": "state_aro", "critical_search": "crit_search",
              "evaluate_loading": "cold_sdm"}


# =====================================================================================================
# Shared helpers
# =====================================================================================================

def describe(values):
    """Return the summary statistics of a list of timed values (11.1 rules 2 and 3).

    Args:
        values: sequence of floats (seconds or ratios), at least one.

    Returns:
        dict with n, median, q1, q3 (``numpy.percentile`` default linear interpolation), iqr,
        iqr_over_median, min, max, range_over_median, sum and rse (0.93 * (IQR / median) / sqrt(n),
        SPEC-TECH-001 11.6).

    Raises:
        ValueError: if ``values`` is empty.
    """
    a = np.asarray(values, float)
    if a.size == 0:
        raise ValueError("no values to describe")
    q1, q3 = np.percentile(a, [25, 75])
    med = float(np.median(a))
    iqr = float(q3 - q1)
    return dict(n=int(a.size), median=med, q1=float(q1), q3=float(q3), iqr=iqr,
                iqr_over_median=iqr / med, min=float(a.min()), max=float(a.max()),
                range_over_median=float(a.max() - a.min()) / med, sum=float(a.sum()),
                rse=RSE_FACTOR * (iqr / med) / np.sqrt(a.size))


def blas_threads():
    """Return the number of threads the loaded OpenBLAS uses in this process, or None.

    Reads the library path from ``/proc/self/maps`` (Linux) and calls the OpenBLAS query function
    by ctypes. Returns None when no OpenBLAS library is loaded or the query is not found.
    """
    try:
        with open("/proc/self/maps") as f:
            libs = sorted({ln.split()[-1] for ln in f if "openblas" in ln.lower()})
        lib = ctypes.CDLL(libs[0])
        for name in ("scipy_openblas_get_num_threads64_", "openblas_get_num_threads64_", "openblas_get_num_threads"):
            if hasattr(lib, name):
                return int(getattr(lib, name)())
    except (OSError, IndexError):
        pass
    return None


def cpu_model():
    """Return the CPU model name from /proc/cpuinfo, or ``platform.processor()``."""
    try:
        with open("/proc/cpuinfo") as f:
            for ln in f:
                if ln.startswith("model name"):
                    return ln.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor()


def machine_info():
    """Return the machine and software details that 11.1 rule 4 asks a timing notebook to record."""
    import scipy
    try:
        cfg = np.__config__.CONFIG["Build Dependencies"]["blas"]
        blas = f"{cfg.get('name', '')} {cfg.get('version', '')}".strip()
    except (AttributeError, KeyError, TypeError):
        blas = "unknown"
    return dict(cpu=cpu_model(), logical_cpus=os.cpu_count(), platform=platform.platform(),
                python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__, blas=blas)


def file_sha256(path):
    """Return the SHA-256 hex digest of a file's bytes, or None if it cannot be read."""
    try:
        with open(path, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()
    except OSError:
        return None


# =====================================================================================================
# Child: the measuring process
# =====================================================================================================

class Counter:
    """Running totals of the dense products with a counted matrix (one per child process)."""
    calls = 0
    time = 0.0


class CountedMatrix(np.ndarray):
    """An ndarray view that counts and times every matrix product it takes part in (as CALC-002).

    numpy routes ``a @ b`` through the ``np.matmul`` ufunc, which calls this hook when either
    operand is a CountedMatrix. The hook strips the subclass before calling the ufunc, so results
    are plain ndarrays and the arithmetic is the uninstrumented arithmetic.
    """

    def __array_ufunc__(self, ufunc, method, *inputs, **kwargs):
        """Run the ufunc on plain arrays; count and time it when it is a matrix product."""
        args = [x.view(np.ndarray) if isinstance(x, CountedMatrix) else x for x in inputs]
        if ufunc is np.matmul and method == "__call__":
            t0 = time.perf_counter()
            out = ufunc(*args, **kwargs)
            Counter.time += time.perf_counter() - t0
            Counter.calls += 1
            return out
        return getattr(ufunc, method)(*args, **kwargs)


def call_site(frame):
    """Classify one seam call by the model function that made it.

    Args:
        frame: the frame of the function that called ``_solve``.

    Returns:
        "haling", "state_aro", "crit_search" or "cold_sdm", with the suffix "/pred" for solves made
        inside the predictor step of the predictor-corrector depletion (found from the source line
        of the ``state_solve`` call, which assigns ``rpf_end``), or the caller's own name otherwise.
        These are CALC-002's site names, so its counts can be compared directly.
    """
    name = frame.f_code.co_name
    site = SITE_NAMES.get(name, name)
    if site in ("state_aro", "crit_search"):
        g = frame
        while g is not None and g.f_code.co_name != "state_solve":
            g = g.f_back
        if g is not None and g.f_back is not None:
            line = linecache.getline(g.f_back.f_code.co_filename, g.f_back.f_lineno)
            if "rpf_end" in line:
                site += "/pred"
    return site


class Child:
    """State and commands of one measuring process: one export, one model, one population.

    Args:
        export: path of the workspace export whose ``ssga`` package is measured.
        solver: optional solve-method name to set on the model instance (seam exports only).

    Raises:
        RuntimeError: if ``ssga`` is imported from somewhere other than ``export``.
    """

    def __init__(self, export, solver=None):
        self.export = os.path.abspath(export)
        sys.path.insert(0, self.export)
        from ssga import bwr_toy, reference_ga        # imported after the parent fixed the threads
        where = os.path.dirname(os.path.dirname(os.path.abspath(bwr_toy.__file__)))
        if os.path.realpath(where) != os.path.realpath(self.export):
            raise RuntimeError(f"ssga imported from {where}, not from {self.export}")
        self.bt, self.R = bwr_toy, reference_ga
        self.solver_override = solver
        self.m = self.lay = self.genomes = None
        self.records = []
        self.cap = inspect.signature(bwr_toy.power_iteration).parameters["max_iter"].default

    # -- commands ------------------------------------------------------------------------------
    def cmd_env(self, _):
        """Return this process's software details, BLAS thread count and the export's identity."""
        commit = None
        txt = os.path.join(self.export, "COMMIT.txt")
        if os.path.isfile(txt):
            with open(txt) as f:
                commit = next((ln.split(":", 1)[1].strip() for ln in f if ln.startswith("commit:")), None)
        return dict(pid=os.getpid(), python=platform.python_version(), numpy=np.__version__,
                    blas_threads=blas_threads(), env={v: os.environ.get(v) for v in THREAD_VARS},
                    export=self.export, commit=commit,
                    bwr_toy_sha256=file_sha256(os.path.join(self.export, "ssga", "bwr_toy.py")),
                    has_seam=hasattr(self.bt.ToyBWR, "_solve"), module_solver=getattr(self.bt, "_SOLVER", None))

    def _data(self, core):
        """Return the data-file path of a core inside the export."""
        return os.path.join(self.export, "ssga", "data", CORE_FILES[int(core)])

    def _build(self, core):
        """Build one model for ``core`` and apply the solver override; return it."""
        m = self.bt.ToyBWR(self._data(core))
        if self.solver_override is not None:
            if not hasattr(m, "_solver"):
                raise RuntimeError(f"{self.export} has no solver seam; cannot select {self.solver_override!r}")
            m._solver = self.solver_override
        return m

    def cmd_load(self, c):
        """Build the model and the reference-GA layout for ``c["core"]``; return n_pos and the solver."""
        self.m = self._build(c["core"])
        self.lay = self.R.Layout(self.m)
        return dict(n_pos=int(self.m.n_pos), solver=getattr(self.m, "_solver", None))

    def cmd_pop(self, c):
        """Make the population of size ``c["P"]``: the reference genome, then P - 1 seeded random genomes."""
        rng = np.random.default_rng(SEED)
        rand = [self.R.random_genome(self.lay, rng) for _ in range(N_RANDOM)]
        self.genomes = [self.R.reference_genome(self.lay)] + rand[:int(c["P"]) - 1]
        return dict(P=len(self.genomes))

    def cmd_call(self, c):
        """Run one ``evaluate_population`` call after ``gc.collect()``; return its wall time in s.

        Only the call itself is inside ``time.perf_counter`` (model and layout builds are setup).
        """
        gc.collect()
        t0 = time.perf_counter()
        self.R.evaluate_population(self.lay, self.genomes, int(c["cycles"]))
        return dict(t=time.perf_counter() - t0)

    def cmd_setup(self, c):
        """Time ``ToyBWR(path)`` and ``reference_ga.Layout`` builds: one warm-up, then ``repeats`` timed.

        Returns:
            dict with the lists of build and layout times (s) and their medians.
        """
        build, layout = [], []
        for rep in range(int(c.get("repeats", SETUP_REPEATS)) + 1):
            gc.collect()
            t0 = time.perf_counter()
            m = self._build(c["core"])
            t1 = time.perf_counter()
            self.R.Layout(m)
            t2 = time.perf_counter()
            if rep > 0:                                  # rep 0 is the warm-up
                build.append(t1 - t0)
                layout.append(t2 - t1)
        return dict(build_s=build, layout_s=layout, build_median_s=float(np.median(build)),
                    layout_median_s=float(np.median(layout)))

    def _instrument(self):
        """Wrap the instance's seam and swap its inverse matrices for counting views.

        The wrapper is bound on the instance, so the class and every other instance are untouched.
        Raises RuntimeError if the export has no seam: v0's own code is profiled through the
        bit-identical ``cheb-v0`` export instead (SPEC-TECH-001 6.10: instrument the seam).
        """
        m = self.m
        if not hasattr(m, "_solve"):
            raise RuntimeError(f"{self.export} has no solver seam ToyBWR._solve; profile a seam export")
        m.Ainv_hot = m.Ainv_hot.view(CountedMatrix)
        m.Ainv_cold = m.Ainv_cold.view(CountedMatrix)
        orig = type(m)._solve
        records, cap = self.records, self.cap

        def seam(which, kin, phi0=None, tol=1e-6):
            """Instrumented ``ToyBWR._solve``: same arguments and result, plus one record per call."""
            site = call_site(sys._getframe(1))
            m.__dict__.pop("_last_solve_info", None)
            c0 = Counter.calls
            t0 = time.perf_counter()
            out = orig(m, which, kin, phi0=phi0, tol=tol)
            dt = time.perf_counter() - t0
            info = m.__dict__.pop("_last_solve_info", None)
            if info is not None:                         # the method counted its own iterations
                its = int(np.max(info["iterations"]))
                capped = bool(np.any(info.get("capped", its >= cap)))
            else:                                        # one product per iteration + the k-eff product
                its = Counter.calls - c0 - 1
                capped = its >= cap
            records.append((site, which, int(np.atleast_2d(kin).shape[0]), its, capped, dt))
            return out

        m._solve = seam

    def cmd_profile(self, c):
        """Run the profile jobs of ``c["jobs"]`` (each P, cycles, optional warmup) with the seam instrumented.

        Returns:
            dict with ``setup`` (see cmd_setup), the solver used, and per job: total_s, seam_s,
            prod_s, prod_calls and ``sites`` (per call site: calls, rows_mean, it_mean, it_max,
            it_sum, cap_hits, time_s, time_mean_s, time_max_s).
        """
        setup = self.cmd_setup(dict(core=c["core"], repeats=c.get("setup_repeats", SETUP_REPEATS)))
        self.cmd_load(c)
        self._instrument()
        out = []
        for job in c["jobs"]:
            self.cmd_pop(job)
            if job.get("warmup"):
                self.R.evaluate_population(self.lay, self.genomes, 1)
            self.records.clear()
            Counter.calls, Counter.time = 0, 0.0
            gc.collect()
            t0 = time.perf_counter()
            self.R.evaluate_population(self.lay, self.genomes, int(job["cycles"]))
            total = time.perf_counter() - t0
            out.append(dict(job, total_s=total, seam_s=float(sum(r[5] for r in self.records)),
                            prod_s=Counter.time, prod_calls=Counter.calls, sites=summarise(self.records)))
        return dict(setup=setup, solver=getattr(self.m, "_solver", None), cap=self.cap, jobs=out)


def summarise(records):
    """Group seam records (site, which, rows, iterations, capped, seconds) by call site.

    Returns:
        dict: site -> calls, which (hot/cold), rows_mean, it_mean, it_max, it_sum, cap_hits,
        time_s, time_mean_s, time_max_s.
    """
    out = {}
    for site in sorted({r[0] for r in records}):
        rr = [r for r in records if r[0] == site]
        its = np.array([r[3] for r in rr])
        ts = np.array([r[5] for r in rr])
        out[site] = dict(calls=len(rr), which=sorted({r[1] for r in rr}),
                         rows_mean=float(np.mean([r[2] for r in rr])), it_mean=float(its.mean()),
                         it_max=int(its.max()), it_sum=int(its.sum()), cap_hits=int(sum(r[4] for r in rr)),
                         time_s=float(ts.sum()), time_mean_s=float(ts.mean()), time_max_s=float(ts.max()))
    return out


def child_main(argv):
    """Run the child loop: read one JSON command per line on stdin, answer one JSON line on stdout.

    Anything the model or numpy prints goes to standard error, so the reply channel stays clean.
    A command that raises gets ``{"error": <traceback>}`` and the loop continues.
    """
    ap = argparse.ArgumentParser(prog="timing_worker.py child")
    ap.add_argument("--export", required=True)
    ap.add_argument("--solver", default=None)
    a = ap.parse_args(argv)
    reply = sys.stdout
    sys.stdout = sys.stderr
    try:
        ch = Child(a.export, a.solver)
    except Exception:                                   # report import problems to the parent
        reply.write(json.dumps(dict(error=traceback.format_exc())) + "\n")
        reply.flush()
        return 1
    reply.write(json.dumps(dict(ready=True)) + "\n")
    reply.flush()
    for line in sys.stdin:
        c = json.loads(line)
        if c["cmd"] == "quit":
            break
        try:
            res = getattr(ch, "cmd_" + c["cmd"])(c)
        except Exception:
            res = dict(error=traceback.format_exc())
        reply.write(json.dumps(res) + "\n")
        reply.flush()
    return 0


# =====================================================================================================
# Parent: starting children and driving them
# =====================================================================================================

class WorkerError(RuntimeError):
    """Raised when a child fails to start or a command fails inside it."""


def resolve_version(spec):
    """Split a version ``NAME[:SOLVER]`` into (label, export path, solver or None).

    Raises:
        WorkerError: if the export has no ``ssga/bwr_toy.py``.
    """
    name, _, solver = spec.partition(":")
    path = name if os.path.isabs(name) else os.path.join(HERE, name)
    if not os.path.isfile(os.path.join(path, "ssga", "bwr_toy.py")):
        raise WorkerError(f"version {spec!r}: {path} is not an export with ssga/bwr_toy.py")
    return spec, os.path.abspath(path), (solver or None)


def discover_versions():
    """Return the export folders next to this file, ``v0`` first and the rest sorted (rule 5 order)."""
    names = sorted(d for d in os.listdir(HERE) if os.path.isfile(os.path.join(HERE, d, "ssga", "bwr_toy.py")))
    return sorted(names, key=lambda n: (n != "v0", n))


class Worker:
    """One child process, held open while the parent sends it commands.

    Args:
        version: a version string (see ``resolve_version``).
        threads: "1" sets the three BLAS thread variables to 1 (judged runs, 11.1 rule 1);
            "default" removes them (rule 6 information runs).
        label: the name reported for this worker (default: the version string). A slot copy is
            reported under its version's own name, with its folder in ``export``.

    The environment is fixed when the process starts, so numpy in the child sees it before import.
    ``PYTHONDONTWRITEBYTECODE`` keeps the exports free of ``__pycache__`` folders.
    """

    def __init__(self, version, threads, label=None):
        self.label, self.export, self.solver = resolve_version(version)
        self.label = label or self.label
        self.threads = threads
        env = dict(os.environ)
        for v in THREAD_VARS:
            env.pop(v, None)
            if threads == "1":
                env[v] = "1"
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        env.pop("PYTHONPATH", None)                      # only the export may provide ssga
        cmd = [sys.executable, "-B", os.path.abspath(__file__), "child", "--export", self.export]
        if self.solver:
            cmd += ["--solver", self.solver]
        self.p = subprocess.Popen(cmd, env=env, cwd=self.export, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  text=True, bufsize=1)
        hello = self._read()
        if not hello.get("ready"):
            raise WorkerError(f"{self.label}: child did not start: {hello.get('error')}")
        self.env = self.send("env")

    def _read(self):
        """Read one JSON reply line; raise WorkerError if the child has exited."""
        line = self.p.stdout.readline()
        if not line:
            raise WorkerError(f"{self.label}: child exited with status {self.p.wait()}")
        return json.loads(line)

    def send(self, cmd, **kw):
        """Send one command and return its reply; raise WorkerError if the command failed."""
        self.p.stdin.write(json.dumps(dict(kw, cmd=cmd)) + "\n")
        self.p.stdin.flush()
        r = self._read()
        if "error" in r:
            raise WorkerError(f"{self.label}: {cmd} failed:\n{r['error']}")
        return r

    def close(self):
        """Ask the child to quit and wait for it."""
        try:
            self.p.stdin.write(json.dumps(dict(cmd="quit")) + "\n")
            self.p.stdin.close()
        except (BrokenPipeError, OSError):
            pass
        self.p.wait(timeout=60)

    def void(self):
        """Return True when a judged run's child uses a BLAS thread count other than 1 (rule 1)."""
        return self.threads == "1" and self.env.get("blas_threads") not in (1,)


def prepared(version, threads, cfg):
    """Start a worker and load the model and population of configuration ``cfg``."""
    w = Worker(version, threads)
    w.send("load", core=cfg["core"])
    w.send("pop", P=cfg["P"])
    return w


def grid(args):
    """Return the list of configurations {core, P, cycles} named by the command-line options."""
    g = args.grid
    if g == "smoke":
        return [dict(core=240, P=P, cycles=1) for P in (1, 75)]
    if g == "headline":
        return [dict(core=240, P=75, cycles=1)]
    if g == "default":           # SPEC-TECH-001 11.3, the 24 judged configurations
        out = [dict(core=c, P=P, cycles=1) for c in (240, 560, 764) for P in POPS]
        out += [dict(core=240, P=P, cycles=8) for P in POPS]
        out += [dict(core=c, P=P, cycles=8) for c in (560, 764) for P in (1, 16)]
        return out
    if g == "info":              # rule 6: the one-cycle grid
        return [dict(core=c, P=P, cycles=1) for c in (240, 560, 764) for P in POPS]
    if g == "long":              # the optional long-run cell of 11.3
        return [dict(core=c, P=P, cycles=8) for c in (560, 764) for P in (64, 75, 256)]
    if g == "calc002":           # CALC-002's profile grid
        return [dict(core=c, P=P, cycles=cy) for c in (240, 560, 764) for cy in (1, 8) for P in POPS]
    return [dict(core=c, P=P, cycles=cy) for c in args.cores for cy in args.cycles for P in args.P]


def cfg_name(cfg):
    """Return a short label such as ``240/P75/1cyc`` for a configuration."""
    return f"{cfg['core']}/P{cfg['P']}/{cfg['cycles']}cyc"


# -- unpaired timing -------------------------------------------------------------------------------

def time_one(version, cfg, args):
    """Time one version on one configuration in a fresh child (unpaired; 11.1 rules 1 and 2 as v3).

    Judged runs repeat until at least ``args.min_repeats`` repeats and ``args.min_time`` seconds of
    timed time; information runs (default threads) make exactly 7 repeats.

    Returns:
        dict with the version, the child's environment, setup-free raw times, void flag and stats.
    """
    info = args.threads == "default"
    w = prepared(version, args.threads, cfg)
    try:
        warm = w.send("call", cycles=cfg["cycles"])["t"]
        ts = []
        while True:
            ts.append(w.send("call", cycles=cfg["cycles"])["t"])
            if info:
                if len(ts) >= INFO_REPEATS:
                    break
            elif (len(ts) >= args.min_repeats and sum(ts) >= args.min_time) or len(ts) >= args.max_repeats:
                break
        return dict(version=w.label, env=w.env, void=w.void(), warmup_s=warm, times=ts, stats=describe(ts),
                    hit_max_repeats=(not info and len(ts) >= args.max_repeats and sum(ts) < args.min_time))
    finally:
        w.close()


def run_time(args):
    """Unpaired timing over a grid, versions interleaved per configuration, with the rule 3 rerun."""
    versions = args.versions or discover_versions()
    info = args.threads == "default"

    def one_pass(cfg):
        """Time every version once on ``cfg``, in order, and record the load averages around it."""
        la0 = os.getloadavg()
        res = [time_one(v, cfg, args) for v in versions]
        return dict(loadavg_before=la0, loadavg_after=os.getloadavg(), versions=res)

    out = []
    for cfg in grid(args):
        out.append(dict(cfg, first=one_pass(cfg)))
        print(f"  timed {cfg_name(cfg)}", file=sys.stderr)
    if not info:                                          # rule 3: one rerun, later in the session
        for rec in out:
            if any(v["stats"]["iqr_over_median"] > args.stability_limit for v in rec["first"]["versions"]):
                rec["rerun"] = one_pass(rec)
                print(f"  reran {cfg_name(rec)}", file=sys.stderr)
    for rec in out:
        judged = rec.get("rerun", rec["first"])
        rec["judged_pass"] = "rerun" if "rerun" in rec else "first"
        rec["flagged_versions"] = [] if info else [v["version"] for v in judged["versions"]
                                                   if v["stats"]["iqr_over_median"] > args.stability_limit]
        rec["void_versions"] = [v["version"] for v in judged["versions"] if v["void"]]
    return dict(mode="time", threads=args.threads, information_only=info, versions=versions, configurations=out)


# -- paired timing ---------------------------------------------------------------------------------

# 11.1 rule 2c (v6): the fixed cycle of four series that crosses spawn order with R's export slot.
# Entry j % 4 is (the worker started, loaded and warmed up first, the slot R runs from); C runs from the
# other slot. The order of the four entries is the spec's, word for word.
SERIES_CYCLE = (("R", "a"), ("C", "b"), ("C", "a"), ("R", "b"))
SLOTS = ("a", "b")
RAW_LAYOUT = "timing_worker session raw file, layout 1 (D-0011)"


def series_cell(j):
    """Return (first, r_slot) of the j-th series (0-based) of a configuration, by the cycle of 11.1 rule 2c.

    Args:
        j: the series' index within its configuration and comparison, from 0. A replacement series
            takes the cell of the series it replaces, not a new index (see ``run_session``).

    Returns:
        tuple ("R" or "C", "a" or "b").

    Raises:
        ValueError: if ``j`` is negative.
    """
    if j < 0:
        raise ValueError("series index must be 0 or more")
    return SERIES_CYCLE[j % len(SERIES_CYCLE)]


def other_slot(slot):
    """Return the slot that is not ``slot`` ("a" <-> "b"). Raises ValueError for any other value."""
    if slot not in SLOTS:
        raise ValueError(f"slot must be 'a' or 'b', not {slot!r}")
    return "b" if slot == "a" else "a"


def slot_dir(slot, root=None):
    """Return the folder of export slot ``slot`` ("a" or "b"): ``<root>/slot-a`` or ``<root>/slot-b``.

    ``root`` defaults to the folder of this file, so the slots sit at equal depth next to the exports.
    """
    return os.path.join(root or HERE, "slot-" + slot)


def slot_version(spec, slot, root=None):
    """Return the version string that runs version ``spec`` (``NAME[:SOLVER]``) from export slot ``slot``.

    The result is ``<slot folder>/NAME[:SOLVER]``, an absolute path that ``resolve_version`` accepts.
    With ``slot`` None the spec is returned unchanged (the export next to this file).

    Raises:
        ValueError: if ``NAME`` is a path (slots hold copies named after the export folder).
    """
    if slot is None:
        return spec
    name, sep, solver = spec.partition(":")
    if os.sep in name or os.path.isabs(name):
        raise ValueError(f"version {spec!r}: give the export's folder name, not a path, when slots are used")
    return os.path.join(slot_dir(slot, root), name) + (sep + solver if sep else "")


def tree_digest(path):
    """Return (SHA-256 over the sorted (relative path, file SHA-256) list, file count) of a folder.

    Two folders with the same digest hold the same relative paths with the same bytes. Symbolic
    links are hashed by their target text, so a link and a file never compare equal.
    """
    h = hashlib.sha256()
    n = 0
    for rel, digest in sorted(walk_hashes(path)):
        h.update(f"{rel}\0{digest}\n".encode())
        n += 1
    return h.hexdigest(), n


def walk_hashes(path):
    """Yield (relative path, SHA-256) for every file and symbolic link under ``path``, without following links."""
    for top, dirs, files in os.walk(path):
        dirs.sort()
        for f in sorted(files) + sorted(d for d in dirs if os.path.islink(os.path.join(top, d))):
            full = os.path.join(top, f)
            rel = os.path.relpath(full, path)
            if os.path.islink(full):
                yield rel, "link:" + hashlib.sha256(os.readlink(full).encode()).hexdigest()
            else:
                yield rel, file_sha256(full)


def paired_series(ref, cand, cfg, args, first="R", r_slot=None, n_s=None, slot_root=None):
    """One paired series (11.1 rules 2 and 2c of v6): a fresh R and C worker, warm-ups, then alternating pairs.

    Args:
        ref: the reference version R (``NAME[:SOLVER]``).
        cand: the candidate version C.
        cfg: configuration dict (core, P, cycles).
        args: options with ``threads``, ``min_pairs``, ``min_time``, ``min_time_on`` and ``max_pairs``.
        first: "R" or "C", the worker that is started first. It is also loaded and warmed up first
            (11.1 rule 2, F-0186; the meaning of CALC-011 v3's ``s3_series``).
        r_slot: None (both run from the exports next to this file, as before v6), or "a" or "b": R runs
            from that export slot and C from the other one (rule 2c, F-0187).
        n_s: the configuration's pairs per series (rule 2b), or None. The series stops when both n_s and
            rule 2's own stopping rule are met (v6).
        slot_root: folder that holds ``slot-a`` and ``slot-b`` (default: this file's folder).

    Returns:
        dict with both children's environments, warm-ups, raw times per side, the per-pair order, the
        ratios r_i = t_R,i / t_C,i, ratio statistics, cost-ratio statistics (1 / r_i), each side's own
        statistics, and the rule 2c record: ``spawn_first``, ``r_slot``, ``c_slot``, the two export
        folders, the two child pids and ``events``, the order in which the parent started, loaded,
        warmed up, timed and closed the two workers.

    Raises:
        ValueError: if ``first`` is not "R" or "C", or a slot is not "a" or "b".
        WorkerError: if a child fails. Any worker already started is closed first.

    Pairs: R goes first in odd pairs (1, 3, ...) and C first in even pairs, whatever ``first`` is, so
    only the start, load and warm-up order changes between "R first" and "C first" series.
    """
    if first not in ("R", "C"):
        raise ValueError(f"first must be 'R' or 'C', not {first!r}")
    c_slot = None if r_slot is None else other_slot(r_slot)
    spec = dict(R=slot_version(ref, r_slot, slot_root), C=slot_version(cand, c_slot, slot_root))
    label = dict(R=ref, C=cand)
    events = []
    la0 = os.getloadavg()
    t_start = time.perf_counter()
    made = []                                             # (side, worker), in start order
    try:
        # Start and load in spawn order: the first worker is fully prepared before the second starts,
        # as in CALC-011 v3's s3_series (start, load, population; then the other worker).
        for side in (("R", "C") if first == "R" else ("C", "R")):
            w = Worker(spec[side], args.threads, label=label[side])
            made.append((side, w))
            events.append(("start", side))
            w.send("load", core=cfg["core"])
            events.append(("load", side))
            w.send("pop", P=cfg["P"])
            events.append(("pop", side))
        wk = dict(made)
        wr, wc = wk["R"], wk["C"]
        warm = {}
        for side, w in made:                              # warm-ups in start order (11.1 rule 2, v6)
            warm[side] = w.send("call", cycles=cfg["cycles"])["t"]
            events.append(("warmup", side))
        tr, tc, order_log = [], [], []
        floor = max(args.min_pairs, int(n_s or 0))
        while True:
            i = len(tr) + 1
            order = (wr, wc) if i % 2 == 1 else (wc, wr)
            t = {}
            for w in order:
                t[w] = w.send("call", cycles=cfg["cycles"])["t"]
                events.append(("call", "R" if w is wr else "C", i))
            tr.append(t[wr])
            tc.append(t[wc])
            order_log.append("R" if order[0] is wr else "C")
            enough_time = sum(tr) >= args.min_time and (args.min_time_on == "reference" or sum(tc) >= args.min_time)
            if (i >= floor and enough_time) or i >= args.max_pairs:
                break
        ratios = [a / b for a, b in zip(tr, tc)]
        rec = dict(reference=wr.label, candidate=wc.label, env_reference=wr.env, env_candidate=wc.env,
                   void=wr.void() or wc.void(), warmup_s=dict(reference=warm["R"], candidate=warm["C"]),
                   times_reference=tr, times_candidate=tc, first_in_pair=order_log, ratios=ratios,
                   ratio=describe(ratios), cost_ratio=describe([1.0 / r for r in ratios]),
                   reference_stats=describe(tr), candidate_stats=describe(tc),
                   hit_max_pairs=len(tr) >= args.max_pairs and not (sum(tr) >= args.min_time),
                   loadavg_before=la0, spawn_first=first, r_slot=r_slot, c_slot=c_slot, n_s=n_s,
                   export_reference=wr.export, export_candidate=wc.export,
                   pid_reference=wr.env.get("pid"), pid_candidate=wc.env.get("pid"))
    finally:
        for side, w in reversed(made):                    # close in reverse start order, as s3_series
            w.close()
            events.append(("close", side))
    rec.update(loadavg_after=os.getloadavg(), wall_s=time.perf_counter() - t_start, events=[list(e) for e in events])
    return rec


def write_json_atomic(path, obj):
    """Write ``obj`` as indented JSON to ``path`` through a temporary file and a rename.

    A reader never sees a half-written raw file, even if the session stops during a write.
    """
    tmp = path + ".part"
    with open(tmp, "w") as f:
        json.dump(obj, f, indent=1)
        f.write("\n")
    os.replace(tmp, path)


def check_slots(versions, root=None):
    """Check that each version's two slot copies exist and are byte-identical (rule 2c).

    Args:
        versions: version strings ``NAME[:SOLVER]``; the solver part is ignored here.
        root: folder that holds ``slot-a`` and ``slot-b`` (default: this file's folder).

    Returns:
        dict NAME -> {"slot_a": path, "slot_b": path, "tree_sha256": digest, "files": count}.

    Raises:
        WorkerError: if a slot copy is missing or the two copies differ.
    """
    out = {}
    for v in versions:
        name = v.partition(":")[0]
        if name in out:
            continue
        pa, pb = (os.path.join(slot_dir(s, root), name) for s in SLOTS)
        for p in (pa, pb):
            if not os.path.isfile(os.path.join(p, "ssga", "bwr_toy.py")):
                raise WorkerError(f"slot copy {p} is missing (make it with the 'slots' subcommand)")
        da, db = tree_digest(pa), tree_digest(pb)
        if da != db:
            raise WorkerError(f"{name}: slot-a and slot-b copies differ ({da[0]} / {db[0]})")
        out[name] = dict(slot_a=pa, slot_b=pb, tree_sha256=da[0], files=da[1])
    return out


def run_session(plan, args, raw_path=None, slot_root=None):
    """Run one timing window's plan under 11.1 rules 2, 2b and 2c (v6) and return the raw record.

    Args:
        plan: dict with ``window`` (label), ``comparisons`` (list of [ref, cand]) and ``configurations``
            (list of dicts: core, P, cycles, k, n_s or None, ``comparisons`` (indices into the list;
            default: all), optional ``stability_limit`` (overrides ``args.stability_limit`` there),
            optional ``judged`` and ``planned_s`` (copied to the record)).
        args: options with ``threads``, ``min_pairs``, ``min_time``, ``min_time_on``, ``max_pairs``,
            ``stability_limit`` and ``slots`` (True: run from the export slots).
            A plan may also carry ``same_tree``: pairs of version names whose slot trees must be
            identical (checked by ``check_same_tree`` when ``slots`` is True).
        raw_path: if given, the raw record is written there after every series (never overwritten:
            the caller checks that it does not exist).
        slot_root: folder that holds ``slot-a`` and ``slot-b`` (default: this file's folder).

    Returns:
        dict in the layout ``RAW_LAYOUT``: ``series`` (one record per series, planned and replacement,
        in run order, each a ``paired_series`` record plus its id, window, configuration, comparison,
        index, cycle position and role) and ``configurations`` (one summary per configuration and
        comparison: the planned and the judged series ids, replacements, flag and void).

    Raises:
        WorkerError: if a child fails, a slot copy is missing or differs, or (plans with ``same_tree``)
            two versions that must be byte copies of each other differ in a slot.

    Order (rule 2c): configuration by configuration; inside one, series 1 of every comparison in the
    plan's order, then series 2 of every comparison, and so on. Series j of a configuration takes
    cell j mod 4 of ``SERIES_CYCLE``. Every series has its own two fresh worker processes.
    Replacement (rule 2c, stability per series): after every planned series of the window has run,
    each series whose IQR / median of the ratios is above the limit is replaced once by one more fresh
    series with the same spawn order and slots; if that one is also above the limit, the configuration
    is flagged for that comparison (rule 3). Every series stays in the record.
    """
    comps = [list(c) for c in plan["comparisons"]]
    slots_used = bool(getattr(args, "slots", False))
    slot_info = check_slots([v for c in comps for v in c], slot_root) if slots_used else None
    # WT-AA (F-0245): C must be a byte copy of R, or the run bounds something other than a name offset.
    same_tree = check_same_tree(plan["same_tree"], slot_root) if slots_used and plan.get("same_tree") else None
    rec = dict(layout=RAW_LAYOUT, mode="session", tool_sha256=file_sha256(os.path.abspath(__file__)),
               machine=machine_info(), session_start=time.strftime("%Y-%m-%dT%H:%M:%S%z"),
               window=plan["window"], comparisons=comps,
               series_cycle=[list(c) for c in SERIES_CYCLE], slots=slot_info, same_tree=same_tree,
               threads=args.threads,
               plan=plan, series=[], configurations=[])

    def save():
        """Write the record so far to the raw file, if one was named."""
        if raw_path:
            write_json_atomic(raw_path, rec)

    def one(cfg, ci, j, role, replaces=None):
        """Run series j (0-based) of comparison ``ci`` on ``cfg``; append its record; return it."""
        first, r_slot = series_cell(j)
        ref, cand = comps[ci]
        s = paired_series(ref, cand, cfg, args, first=first, r_slot=r_slot if slots_used else None,
                          n_s=cfg.get("n_s"), slot_root=slot_root)
        s.update(id=len(rec["series"]) + 1, window=plan["window"], cfg=cfg_key(cfg), comparison=ci,
                 series_index=j + 1, cycle_position=j % len(SERIES_CYCLE), role=role, replaces=replaces,
                 utc_end=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
        rec["series"].append(s)
        save()
        print(f"  {plan['window']} {cfg_name(cfg)} {ref} / {cand}: series {j + 1} ({role}), "
              f"{first} first, R slot {r_slot if slots_used else '-'}, {len(s['ratios'])} pairs", file=sys.stderr)
        return s

    planned = []                                          # (cfg, ci, j, series record)
    for cfg in plan["configurations"]:
        cis = cfg.get("comparisons", list(range(len(comps))))
        for j in range(int(cfg["k"])):
            for ci in cis:
                planned.append((cfg, ci, j, one(cfg, ci, j, "planned")))
    replacement = {}
    for cfg, ci, j, s in planned:                         # rule 2c: replace once, later in the window
        limit = cfg.get("stability_limit", args.stability_limit)
        if s["ratio"]["iqr_over_median"] > limit:
            replacement[s["id"]] = one(cfg, ci, j, "replacement", replaces=s["id"])
    for cfg in plan["configurations"]:
        limit = cfg.get("stability_limit", args.stability_limit)
        for ci in cfg.get("comparisons", list(range(len(comps)))):
            mine = [s for c, i, _, s in planned if c is cfg and i == ci]
            judged = [replacement.get(s["id"], s) for s in mine]
            rec["configurations"].append(dict(
                cfg=cfg_key(cfg), comparison=ci, reference=comps[ci][0], candidate=comps[ci][1], k=int(cfg["k"]),
                n_s=cfg.get("n_s"), judged_rule=cfg.get("judged"), planned_s=cfg.get("planned_s"),
                stability_limit=limit, planned_series=[s["id"] for s in mine],
                replaced_series=[s["id"] for s in mine if s["id"] in replacement],
                judged_series=[s["id"] for s in judged],
                flagged=any(s["role"] == "replacement" and s["ratio"]["iqr_over_median"] > limit for s in judged),
                void=any(s["void"] for s in judged),
                cells=[[s["spawn_first"], s["r_slot"]] for s in judged]))
    save()
    return rec


def cfg_key(cfg):
    """Return the plain configuration dict {core, P, cycles} of a plan entry."""
    return dict(core=int(cfg["core"]), P=int(cfg["P"]), cycles=int(cfg["cycles"]))


def run_paired(args):
    """Paired timing over a grid: k series per configuration and candidate, each against its own fresh R.

    Series j of a configuration starts R first or C first by ``SERIES_CYCLE`` (11.1 rule 2c, F-0186);
    with ``--slots`` R and C also run from alternating export slots (F-0187). With ``--k 1`` (the
    default) every configuration runs one series, R first, as before v6, plus the rule 2c replacement.
    """
    plan = dict(window=args.window, comparisons=[[args.ref, c] for c in args.cand],
                configurations=[dict(cfg, k=args.k, n_s=None) for cfg in grid(args)])
    res = run_session(plan, args, raw_path=None, slot_root=args.slot_root)
    res.update(mode="paired", reference=args.ref, candidates=args.cand, min_time_on=args.min_time_on)
    return res

def check_same_tree(pairs, root=None):
    """Check that each pair of versions has identical slot trees in both slots (11.1 rule 2c A/A run; F-0245).

    The name-offset A/A run times v0 against ``va``, which must be a byte copy of v0 under another
    folder name. ``check_slots`` only compares slot a with slot b of one version; this compares two
    versions with each other, in slot a and in slot b, with ``tree_digest`` (relative paths and bytes).

    Args:
        pairs: list of [name, name] (export folder names; a ``:SOLVER`` part is ignored).
        root: folder that holds ``slot-a`` and ``slot-b`` (default: this file's folder).

    Returns:
        list of dicts, one per pair: ``versions``, ``tree_sha256`` (the common digest), ``files``.

    Raises:
        WorkerError: if a slot copy is missing or the two versions' trees differ in either slot.
    """
    out = []
    for pair in pairs:
        names = [v.partition(":")[0] for v in pair]
        digests = set()
        for s in SLOTS:
            ds = []
            for name in names:
                p = os.path.join(slot_dir(s, root), name)
                if not os.path.isdir(p):
                    raise WorkerError(f"slot copy {p} is missing (make it with the 'slots' subcommand)")
                ds.append(tree_digest(p))
            if ds[0] != ds[1]:
                raise WorkerError(f"slot-{s}: {names[0]} and {names[1]} are not byte copies "
                                  f"({ds[0][0]} / {ds[1][0]})")
            digests.add(ds[0])
        if len(digests) != 1:                             # same within each slot, different across slots
            raise WorkerError(f"{names[0]} / {names[1]}: slot-a and slot-b trees differ")
        (digest, n), = digests
        out.append(dict(versions=names, tree_sha256=digest, files=n))
    return out


# -- the v6 session plan (11.1 rule 2b, 11.3, 11.7) -----------------------------------------------

# SPEC-TECH-001 v6, 11.1 rule 2b table: (core, P, cycles) -> (k, n_s, planned s for all k series, rule).
# These counts are the spec's, computed in CALC-011 v3 (S3 step 5); the worker only copies them.
V6_RULE_2B = {
    (240, 75, 1): (3, 65, 65, "11.3 (a), 1.1x bar"),
    (560, 16, 1): (5, 34, 109, "11.3 (b), 0.95"),
    (560, 64, 1): (5, 13, 140, "11.3 (b), 0.95"),
    (560, 75, 1): (4, 9, 98, "11.3 (b), 1.0"),
    (560, 256, 1): (3, 7, 171, "11.3 (b), 0.95"),
    (764, 16, 1): (4, 21, 103, "11.3 (b), 0.95"),
    (764, 64, 1): (4, 9, 155, "11.3 (b), 0.95"),
    (764, 75, 1): (3, 9, 136, "11.3 (b), 1.0"),
    (764, 256, 1): (3, 9, 418, "11.3 (b), 0.95"),
    (560, 16, 8): (5, 8, 211, "11.3 (b), 0.95"),
    (764, 16, 8): (4, 7, 278, "11.3 (b), 0.95"),
}
V6_HEADLINE_117 = (4, 65, 86, "11.7, 1.05")          # the 11.7 headline series (items 1 and 2)
V6_GRID_S = 2206     # 11.3 Budget: the judged grid per candidate (k series where judged, one elsewhere), s
V6_INFO_117 = [(560, 75, 1), (764, 75, 1), (240, 1, 1), (560, 1, 1), (764, 1, 1)]   # 11.7 item 3


def v6_plan(window, comparisons, info=None):
    """Return the v6 plan of one timing window (a ``run_session`` plan).

    Args:
        window: "WT-2" (11.3: each comparison runs the 24 configurations of the default grid; the 11
            threshold-judged ones take k x n_s from 11.1 rule 2b, the other 13 one series under rule 2's
            own stopping rule) or "WT-P" (11.7: every comparison runs the headline 4 x 65; the
            comparisons named in ``info`` also run the five information configurations of item 3,
            one series each).
        comparisons: list of [ref, cand].
        info: indices of the WT-P comparisons that run the information series (default: the first,
            item 1, PL on v0's method against v0).

    Returns:
        the plan dict. Each configuration carries ``planned_s``: the spec's planned time for all its k
        series of one comparison, or None where v6 gives none per configuration.

    Raises:
        ValueError: for another window name.
    """
    cfgs = []
    if window == "WT-2":
        for c in grid(argparse.Namespace(grid="default")):
            k, n_s, t, rule = V6_RULE_2B.get((c["core"], c["P"], c["cycles"]), (1, None, None, None))
            cfgs.append(dict(c, k=k, n_s=n_s, planned_s=t, judged=rule))
    elif window == "WT-P":
        k, n_s, t, rule = V6_HEADLINE_117
        cfgs.append(dict(core=240, P=75, cycles=1, k=k, n_s=n_s, planned_s=t, judged=rule))
        info = [0] if info is None else info
        for core, P, cy in V6_INFO_117:
            row = V6_RULE_2B.get((core, P, cy))
            # A one-series information run: the spec's per-series time where its table has the row.
            per = None if row is None else row[2] / row[0]
            cfgs.append(dict(core=core, P=P, cycles=cy, k=1, n_s=None, planned_s=per, judged=None,
                             comparisons=list(info)))
    else:
        raise ValueError(f"unknown window {window!r} (WT-2 or WT-P)")
    return dict(window=window, comparisons=[list(c) for c in comparisons], configurations=cfgs)


# -- the D-0013 plans (decision #14; F-0233 option 1 reduced; F-0210) -----------------------------

# SPEC-TECH-001 v6.2, 11.7 item 3: planned time per information series, at A/A call times, s. The
# spec states them as "about 25 s", "about 45 s" and "about 22 s at each P = 1 configuration" (F-0229).
V62_INFO_117_S = {(560, 75, 1): 25.0, (764, 75, 1): 45.0, (240, 1, 1): 22.0, (560, 1, 1): 22.0, (764, 1, 1): 22.0}
D0013_P1 = [(240, 1, 1), (560, 1, 1), (764, 1, 1)]      # "P = 1 on each core", one series each
D0013_AA_RULE = "11.1 rule 2c name-offset A/A (F-0210): bound g, |M - 1| vs 2 x SE"
# v6.3 11.1 rule 2c: WT-AA runs before WT-P's judged series and gates those only, not WT-2 (F-0245).
D0013_AA_STOP = ("Apply before WT-P's judged series start: compute M and M +/- 2 x SE from this raw file "
                 "(11.6.1). If the interval contains 1, record |g| <= |M - 1| + 2 x SE; WT-P's judged series "
                 "go on, and the bound is stated beside the 11.7 item 1 reading. If it excludes 1, WT-P's "
                 "judged series do not start; report to the Team Lead and the Liaison. This rule does not "
                 "gate WT-2.")
# v6.3 11.3 "Under decision #14" and 11.4: C4 (lean export L4) is class S, so its bar is 1.3x. The
# v6 table's label "1.1x bar" is the class N bar and is kept for ``v6_plan`` only (F-0245).
D0013_WT2_RULE = "11.3 (a), class S bar 1.3x (C4)"
D0013_AA_SAME_TREE = [["v0", "va"]]                      # va must be a byte copy of v0 (11.1 rule 2c)
D0013_COMPARISONS = {"WT-AA": [["v0", "va"]], "WT-2": [["v0", "L4"]], "WT-P": [["v0", "Lv"]]}


def d0013_plan(window):
    """Return the reduced D-0013 plan of one timing window (a ``run_session`` plan).

    The three plans are those of dispatch D-0013 (decision #14; F-0233 option 1, reduced; F-0210):

    * ``WT-AA``: the name-offset A/A run of 11.1 rule 2c. R = ``v0``, C = ``va`` (a byte copy of v0 under
      a different two-character name). The headline (240 / P = 75 / 1 cycle) only, k = 4, n_s = 65: the
      rule 2b headline n_s, with k raised from 3 to 4 so that the four-series cycle completes ("at least
      4 series"); this is the rule 2b row 4 x 65, planned 86 s. 560 / P = 16 is not run (D-0013). It runs
      as its own raw file; the plan carries the stop rule, which the notebook applies.
    * ``WT-2``: R = ``v0``, C = ``L4``. The headline with the rule 2b row for 11.3 (a), 3 x 65, judged
      against the class S bar 1.3x (``D0013_WT2_RULE``; C4 is class S);
      then P = 1 on each core (240, 560, 764), one series each, under rule 2's own stopping rule
      (n_s None), information only. Nothing else.
    * ``WT-P``: R = ``v0``, C = ``Lv``. The headline 4 x 65, judged (11.7 item 1); then the 11.7 item 3
      information series (560 and 764 at P = 75, and P = 1 on each core), one series each.

    Judged configurations come first in each window, as in the v6 WT-P plan.

    Args:
        window: "WT-AA", "WT-2" or "WT-P".

    Returns:
        the plan dict, with ``basis`` "D-0013", ``comparisons`` (fixed per window) and
        ``configurations``; each configuration carries ``k``, ``n_s``, ``planned_s`` (the spec's planned
        time for all its k series, or None where the spec gives none) and ``judged`` (the rule it is
        judged under, or None for information). WT-AA's plan also carries ``stop_rule`` (it gates
        WT-P's judged series) and ``same_tree`` (v0 and va, checked by ``check_same_tree``).

    Raises:
        ValueError: for another window name.
    """
    if window not in D0013_COMPARISONS:
        raise ValueError(f"unknown window {window!r} (WT-AA, WT-2 or WT-P)")
    hl = dict(core=240, P=75, cycles=1)
    k3, n3, t3, _ = V6_RULE_2B[(240, 75, 1)]             # 3 x 65, 65 s, 11.3 (a); label: D0013_WT2_RULE
    k4, n4, t4, rule4 = V6_HEADLINE_117                  # 4 x 65, 86 s, 11.7
    plan = dict(window=window, basis="D-0013", comparisons=[list(c) for c in D0013_COMPARISONS[window]])
    if window == "WT-AA":
        # "At least 4 series" with the headline n_s: 4 x 65 is also the rule 2b row whose time (86 s)
        # the spec gives at A/A call times, which is what this run is.
        k, n_s = max(k3, 4), n3
        assert (k, n_s) == (k4, n4)
        cfgs = [dict(hl, k=k, n_s=n_s, planned_s=t4, judged=D0013_AA_RULE)]
        plan["stop_rule"] = D0013_AA_STOP
        plan["same_tree"] = [list(p) for p in D0013_AA_SAME_TREE]
    elif window == "WT-2":
        # Counts from the rule 2b headline row (3 x 65 holds for either bar); the label is L4's own.
        cfgs = [dict(hl, k=k3, n_s=n3, planned_s=t3, judged=D0013_WT2_RULE)]
        # No planned time: the spec's 22 s per P = 1 series is for 11.7 item 3 (PL on v0's method).
        cfgs += [dict(core=c, P=P, cycles=cy, k=1, n_s=None, planned_s=None, judged=None) for c, P, cy in D0013_P1]
    else:
        cfgs = [dict(hl, k=k4, n_s=n4, planned_s=t4, judged=rule4)]
        cfgs += [dict(core=c, P=P, cycles=cy, k=1, n_s=None, planned_s=V62_INFO_117_S[(c, P, cy)], judged=None)
                 for c, P, cy in V6_INFO_117]
    plan["configurations"] = cfgs
    return plan


def planned_length(plan):
    """Return the planned length of a window from the v6 numbers, in seconds.

    Returns:
        dict with ``known_s`` (sum of the spec's planned times that exist), ``unknown`` (configurations
        and comparisons with no planned time in v6) and, for the v6 WT-2 plan, ``per_comparison_s`` = the
        11.3 judged-grid figure (2206 s), which already includes the 13 one-series configurations that
        the rule 2b table does not list. A D-0013 plan (``basis`` "D-0013") is always summed from its own
        configurations' planned times.
    """
    known, unknown = 0.0, []
    ncomp = len(plan["comparisons"])
    if plan["window"] == "WT-2" and plan.get("basis", "v6") == "v6":
        return dict(known_s=V6_GRID_S * ncomp, per_comparison_s=V6_GRID_S, unknown=[],
                    judged_table_s=sum(c["planned_s"] for c in plan["configurations"] if c["planned_s"]) * ncomp)
    for c in plan["configurations"]:
        for ci in c.get("comparisons", range(ncomp)):
            if c["planned_s"] is None:
                unknown.append(f"{cfg_name(c)} {plan['comparisons'][ci][0]} / {plan['comparisons'][ci][1]}")
            else:
                known += c["planned_s"]
    return dict(known_s=known, unknown=unknown)


def dry_run_plan(plan, k, n_s, keep=None, limit_at=None):
    """Return a tiny copy of ``plan`` for an untimed dry run: k series of n_s pairs, chosen configurations only.

    Args:
        plan: a ``run_session`` plan.
        k, n_s: series per configuration and pairs per series for every kept configuration.
        keep: list of "core/P/cycles" strings to keep (default: all).
        limit_at: {"core/P/cycles": limit} stability limits that override the session's, used to make
            the replacement rule run.
    """
    out = dict(plan, dry_run=True, configurations=[])
    for c in plan["configurations"]:
        key = f"{c['core']}/{c['P']}/{c['cycles']}"
        if keep and key not in keep:
            continue
        d = dict(c, k=k, n_s=n_s)
        if limit_at and key in limit_at:
            d["stability_limit"] = limit_at[key]
        out["configurations"].append(d)
    return out


def run_session_cmd(args):
    """The ``session`` subcommand: build the D-0013 plan of one window, print its planned length, and run it.

    Raises:
        WorkerError: if ``--compare`` is given and does not name exactly the plan's comparisons, in order,
            or if the raw file exists.
    """
    plan = d0013_plan(args.window)
    if args.compare is not None:
        comps = [c.split("=", 1) for c in args.compare]
        if any(len(c) != 2 for c in comps):
            raise WorkerError("--compare takes REF=CAND")
        if comps != plan["comparisons"]:
            want = " ".join("=".join(c) for c in plan["comparisons"])
            raise WorkerError(f"{args.window} compares {want} (D-0013 plan); --compare named {' '.join(args.compare)}")
    length = planned_length(plan)
    if args.dry_run:
        limit_at = dict(x.split("=", 1) for x in args.limit_at or [])
        plan = dry_run_plan(plan, args.k, args.n_s, args.configs, {k: float(v) for k, v in limit_at.items()})
    print(f"planned length of {args.window} (D-0013 plan, spec numbers): {length['known_s']:.0f} s"
          + (f"; no planned time for {', '.join(length['unknown'])}" if length["unknown"] else ""))
    if args.plan_only:
        return dict(mode="plan", window=args.window, plan=plan, planned_length=length)
    if os.path.exists(args.out):
        raise WorkerError(f"{args.out} exists; a raw file is never overwritten")
    args.slots = True                                     # v6: a session always runs from the slots
    res = run_session(plan, args, raw_path=args.out, slot_root=args.slot_root)
    res.update(planned_length=length, dry_run=bool(args.dry_run))
    return res


def make_slots(args):
    """The ``slots`` subcommand: copy each version's export into ``slot-a/`` and ``slot-b/`` and hash every file.

    The copies are byte copies of the workspace exports (``shutil.copytree``, symbolic links kept as
    links), at equal depth and with the same folder name in both slots. A slot copy that exists is
    never replaced. The hash list holds one line per file: version, relative path, the source
    export's SHA-256, slot a's and slot b's, and "ok" when all three agree.

    Returns:
        dict with mode "slots", per version the file count, the tree digest of each copy and the
        number of mismatches, and the hash-list path.

    Raises:
        WorkerError: if a source export is missing or a slot copy exists already.
    """
    import shutil
    root = args.slot_root or HERE
    lines = ["version\trelative_path\tsha256_source\tsha256_slot_a\tsha256_slot_b\tmatch"]
    out = {}
    for name in args.versions:
        src = os.path.join(HERE, name)
        if not os.path.isfile(os.path.join(src, "ssga", "bwr_toy.py")):
            raise WorkerError(f"{src} is not an export")
        for s in SLOTS:
            dst = os.path.join(slot_dir(s, root), name)
            if os.path.exists(dst):
                raise WorkerError(f"{dst} exists; slot copies are never replaced")
        for s in SLOTS:
            os.makedirs(slot_dir(s, root), exist_ok=True)
            shutil.copytree(src, os.path.join(slot_dir(s, root), name), symlinks=True)
        hs = dict(walk_hashes(src))
        ha = dict(walk_hashes(os.path.join(slot_dir("a", root), name)))
        hb = dict(walk_hashes(os.path.join(slot_dir("b", root), name)))
        bad = 0
        for rel in sorted(set(hs) | set(ha) | set(hb)):
            ok = hs.get(rel) is not None and hs.get(rel) == ha.get(rel) == hb.get(rel)
            bad += not ok
            lines.append(f"{name}\t{rel}\t{hs.get(rel)}\t{ha.get(rel)}\t{hb.get(rel)}\t{'ok' if ok else 'MISMATCH'}")
        out[name] = dict(files=len(hs), mismatches=bad, tree_source=tree_digest(src)[0],
                         tree_slot_a=tree_digest(os.path.join(slot_dir("a", root), name))[0],
                         tree_slot_b=tree_digest(os.path.join(slot_dir("b", root), name))[0])
        print(f"  {name}: {len(hs)} files, {bad} mismatches", file=sys.stderr)
    with open(args.hash_list, "x") as f:                  # "x": never overwrite a hash list
        f.write("\n".join(lines) + "\n")
    return dict(mode="slots", versions=out, hash_list=os.path.abspath(args.hash_list))


# -- profile ---------------------------------------------------------------------------------------

def run_profile(args):
    """Instrumented profile of one version: one fresh child per core, all its jobs in that child.

    The jobs of a core run in CALC-002's order: one-cycle jobs first (each after a one-cycle
    warm-up), then the multi-cycle jobs. Counts do not depend on the order or the machine load.
    """
    cfgs = grid(args)
    out = []
    for core in sorted({c["core"] for c in cfgs}):
        jobs = [dict(P=c["P"], cycles=c["cycles"], warmup=c["cycles"] == 1)
                for c in sorted((c for c in cfgs if c["core"] == core), key=lambda c: (c["cycles"], c["P"]))]
        la0 = os.getloadavg()
        w = Worker(args.version, args.threads)
        try:
            res = w.send("profile", core=core, jobs=jobs)
        finally:
            w.close()
        out.append(dict(core=core, env=w.env, void=w.void(), loadavg_before=la0, loadavg_after=os.getloadavg(), **res))
        print(f"  profiled core {core}", file=sys.stderr)
    return dict(mode="profile", version=args.version, threads=args.threads, cores=out)


# -- printing --------------------------------------------------------------------------------------

def table(headers, rows):
    """Print rows as a right-aligned fixed-width text table."""
    rows = [[str(c) for c in r] for r in rows]
    w = [max(len(h), *(len(r[i]) for r in rows)) if rows else len(h) for i, h in enumerate(headers)]
    print("  ".join(h.rjust(w[i]) for i, h in enumerate(headers)))
    print("  ".join("-" * x for x in w))
    for r in rows:
        print("  ".join(c.rjust(w[i]) for i, c in enumerate(r)))


def stat_cells(s):
    """Format n, median, Q1, Q3, IQR / median, min, max and range / median of a stats dict."""
    return [s["n"], f"{s['median']:.4f}", f"{s['q1']:.4f}", f"{s['q3']:.4f}", f"{100 * s['iqr_over_median']:.1f}%",
            f"{s['min']:.4f}", f"{s['max']:.4f}", f"{100 * s['range_over_median']:.1f}%"]


STAT_HEAD = ["n", "median", "Q1", "Q3", "IQR/med", "min", "max", "range/med"]


def print_summary(res):
    """Print the summary table of a ``time``, ``paired`` or ``profile`` result."""
    if res["mode"] == "time":
        rows = []
        for rec in res["configurations"]:
            for name in ("first", "rerun"):
                if name not in rec:
                    continue
                for v in rec[name]["versions"]:
                    mark = ("VOID " if v["void"] else "") + ("FLAG" if v["version"] in rec["flagged_versions"] and name == rec["judged_pass"] else "")
                    rows.append([cfg_name(rec), name, v["version"], v["env"]["blas_threads"], *stat_cells(v["stats"]), mark])
        table(["config", "pass", "version", "BLAS", *STAT_HEAD, "flag"], rows)
    elif res["mode"] in ("paired", "session"):
        rows = []
        for x in res["series"]:
            r = x["ratio"]
            lim = next(c["stability_limit"] for c in res["configurations"]
                       if c["cfg"] == x["cfg"] and c["comparison"] == x["comparison"])
            mark = ("VOID " if x["void"] else "") + ("ABOVE" if r["iqr_over_median"] > lim else "")
            rows.append([x["id"], cfg_name(x["cfg"]), f"{x['reference']} / {x['candidate']}", x["series_index"],
                         x["role"][:4], x["spawn_first"], x["r_slot"] or "-", r["n"], f"{r['median']:.4f}",
                         f"{r['q1']:.4f}", f"{r['q3']:.4f}", f"{100 * r['iqr_over_median']:.1f}%",
                         f"{100 * r['rse']:.1f}%", f"{x['reference_stats']['median']:.4f}",
                         f"{x['candidate_stats']['median']:.4f}", mark])
        table(["id", "config", "R / C", "series", "role", "first", "R slot", "pairs", "ratio med", "Q1", "Q3",
               "IQR/med", "RSE", "R med s", "C med s", "flag"], rows)
        print()
        table(["config", "R / C", "k", "n_s", "planned", "replaced", "judged", "flagged", "void"],
              [[cfg_name(c["cfg"]), f"{c['reference']} / {c['candidate']}", c["k"], c["n_s"] or "-",
                ",".join(map(str, c["planned_series"])), ",".join(map(str, c["replaced_series"])) or "-",
                ",".join(map(str, c["judged_series"])), "FLAG" if c["flagged"] else "", "VOID" if c["void"] else ""]
               for c in res["configurations"]])
    elif res["mode"] == "plan":
        table(["config", "comparisons", "k", "n_s", "planned s", "judged rule"],
              [[cfg_name(c), ",".join(map(str, c.get("comparisons", range(len(res["plan"]["comparisons"]))))),
                c["k"], c["n_s"] or "-", "-" if c["planned_s"] is None else f"{c['planned_s']:.1f}",
                c["judged"] or "-"] for c in res["plan"]["configurations"]])
        print(f"comparisons: {', '.join(f'{i}: {r} / {c}' for i, (r, c) in enumerate(res['plan']['comparisons']))}; "
              f"planned length {res['planned_length']['known_s']:.0f} s"
              + (f"; no planned time for {', '.join(res['planned_length']['unknown'])}"
                 if res["planned_length"]["unknown"] else ""))
        if res["plan"].get("stop_rule"):
            print(f"stop rule: {res['plan']['stop_rule']}")
    elif res["mode"] == "slots":
        table(["version", "files", "mismatches", "tree SHA-256 (source = slot a = slot b)"],
              [[n, v["files"], v["mismatches"],
                v["tree_source"] if v["tree_source"] == v["tree_slot_a"] == v["tree_slot_b"] else "DIFFER"]
               for n, v in res["versions"].items()])
    else:
        rows = []
        for c in res["cores"]:
            for j in c["jobs"]:
                s = j["sites"]

                def g(*names, f="calls"):
                    """Sum field ``f`` over the named call sites of this job (0 for a site with no calls)."""
                    return sum(s.get(n, {}).get(f, 0) for n in names)
                rows.append([c["core"], j["cycles"], j["P"], g("haling"), f"{g('state_aro')}+{g('state_aro/pred')}",
                             f"{g('crit_search')}+{g('crit_search/pred')}", g("cold_sdm"),
                             sum(v["calls"] for v in s.values()), j["prod_calls"],
                             sum(v["cap_hits"] for v in s.values()), f"{j['total_s']:.4f}",
                             f"{100 * j['seam_s'] / j['total_s']:.1f}%"])
        table(["core", "cycles", "P", "Haling", "state", "crit", "SDM", "total calls", "dense products",
               "cap hits", "instr. s", "seam %"], rows)
        print()
        table(["core", "build ms (median of 7)", "Layout ms", "BLAS threads", "solver"],
              [[c["core"], f"{1000 * c['setup']['build_median_s']:.2f}", f"{1000 * c['setup']['layout_median_s']:.3f}",
                c["env"]["blas_threads"], c["solver"]] for c in res["cores"]])


# =====================================================================================================
# Command line
# =====================================================================================================

def main(argv=None):
    """Parse the command line, run the subcommand, print the summary and write ``--out``.

    Returns:
        0 on success; 1 if any judged run is void (wrong BLAS thread count); 2 on a worker error.
    """
    argv = sys.argv[1:] if argv is None else argv
    if argv[:1] == ["child"]:
        return child_main(argv[1:])
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="mode", required=True)

    def common(p):
        """Add the options every subcommand shares (grid, threads, output) to parser ``p``."""
        p.add_argument("--grid", default="smoke", choices=("smoke", "headline", "default", "info", "long", "calc002", "custom"))
        p.add_argument("--cores", type=int, nargs="+", default=[240], choices=sorted(CORE_FILES))
        p.add_argument("--P", type=int, nargs="+", default=[75])
        p.add_argument("--cycles", type=int, nargs="+", default=[1])
        p.add_argument("--threads", default="1", choices=("1", "default"))
        p.add_argument("--out", default=None, help="write the full result as JSON to this file")

    def timing(p):
        """Add the rule 2 and rule 3 options of the timing subcommands to parser ``p``."""
        p.add_argument("--min-time", type=float, default=MIN_TIME_S)
        p.add_argument("--stability-limit", type=float, default=STABILITY_LIMIT)

    p = sub.add_parser("time", help="unpaired timing, versions interleaved per configuration")
    common(p)
    timing(p)
    p.add_argument("--versions", nargs="+", default=None, help="default: every export next to this file")
    p.add_argument("--min-repeats", type=int, default=MIN_REPEATS)
    p.add_argument("--max-repeats", type=int, default=1000)
    def pairing(p):
        """Add the options of the paired subcommands (rule 2 stopping rule, rule 2c slots) to parser ``p``."""
        p.add_argument("--min-pairs", type=int, default=MIN_REPEATS)
        p.add_argument("--max-pairs", type=int, default=2000)
        p.add_argument("--min-time-on", choices=("reference", "both"), default="reference",
                       help="side whose timed time must reach --min-time (v4 rule 2: reference)")
        p.add_argument("--slots", action="store_true",
                       help="run R and C from the export slots slot-a/ and slot-b/ (11.1 rule 2c, v6; "
                            "always on for session)")
        p.add_argument("--slot-root", default=None, help="folder holding slot-a/ and slot-b/ (default: here)")

    p = sub.add_parser("paired", help="paired timing of candidates against a reference")
    common(p)
    timing(p)
    pairing(p)
    p.add_argument("--ref", required=True)
    p.add_argument("--cand", nargs="+", required=True)
    p.add_argument("--k", type=int, default=1, help="series per configuration and candidate (rule 2c cycle)")
    p.add_argument("--window", default="paired", help="label of the timing window in the record")
    p = sub.add_parser("session", help="one timing window of the D-0013 session plan (11.1 rules 2 to 2c, 11.3, 11.7)")
    p.add_argument("--threads", default="1", choices=("1",))
    p.add_argument("--out", required=True, help="raw file, written after every series; never overwritten")
    timing(p)
    pairing(p)
    p.add_argument("--window", required=True, choices=tuple(D0013_COMPARISONS))
    p.add_argument("--compare", nargs="+", default=None, metavar="REF=CAND",
                   help="optional check: must name the window's fixed comparisons "
                        "(WT-AA v0=va, WT-2 v0=L4, WT-P v0=Lv)")
    p.add_argument("--plan-only", action="store_true", help="print the plan and its planned length; run nothing")
    p.add_argument("--dry-run", action="store_true", help="untimed dry run: --k series of --n-s pairs, --configs only")
    p.add_argument("--k", type=int, default=2)
    p.add_argument("--n-s", type=int, default=2)
    p.add_argument("--configs", nargs="+", default=None, metavar="CORE/P/CYCLES")
    p.add_argument("--limit-at", nargs="+", default=None, metavar="CORE/P/CYCLES=LIMIT",
                   help="dry run: stability limit at these configurations (to make the replacement rule run)")
    p = sub.add_parser("slots", help="make the two export slot copies of each version and the hash list (rule 2c)")
    p.add_argument("--versions", nargs="+", required=True)
    p.add_argument("--hash-list", required=True)
    p.add_argument("--slot-root", default=None)
    p.add_argument("--out", default=None)
    p = sub.add_parser("profile", help="instrumented call-site profile of one seam export")
    common(p)
    p.add_argument("--version", default="cheb-v0")
    a = ap.parse_args(argv)
    if a.mode == "profile" and a.threads != "1":
        ap.error("profile runs at one BLAS thread")

    t0 = time.time()
    try:
        res = {"time": run_time, "paired": run_paired, "profile": run_profile, "session": run_session_cmd,
               "slots": make_slots}[a.mode](a)
    except WorkerError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    res.update(tool="timing_worker.py", tool_sha256=file_sha256(os.path.abspath(__file__)), args=vars(a),
               machine=machine_info(), session_start=time.strftime("%Y-%m-%dT%H:%M:%S%z", time.localtime(t0)),
               session_end=time.strftime("%Y-%m-%dT%H:%M:%S%z"), wall_s=time.time() - t0)
    print_summary(res)
    if a.out:
        with open(a.out, "w") as f:
            json.dump(res, f, indent=1)
            f.write("\n")
    voids = json.dumps(res).count('"void": true')
    if voids:
        print(f"warning: {voids} void run(s): the BLAS thread count was not 1 (SPEC-TECH-001 11.1 rule 1)", file=sys.stderr)
    return 1 if voids else 0


if __name__ == "__main__":
    sys.exit(main())
