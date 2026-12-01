#!/usr/bin/env python3
"""Timing worker for the M3.3 solver-speed prototype (T-M3.3-2; SPEC-TECH-001 v4 sections 11.1, 11.3, 11.6).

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
    ``paired``   Paired timing (11.1 rule 2 of v4, decision #13): for each configuration and each
                 candidate, a fresh reference child R and a fresh candidate child C with the same
                 fixed thread count, held open for the configuration. One untimed warm-up in each
                 (R first, then C); then pairs: R first in odd pairs, C first in even pairs. Pair i
                 gives r_i = t_R,i / t_C,i. Pairs continue until at least 7 pairs and at least 10 s of
                 timed time (by default on the reference side, as v4 rule 2 states; ``--min-time-on
                 both`` requires it on each side). Reports the median ratio, Q1, Q3, IQR and IQR /
                 median of the ratios, its RSE estimate (11.6), the cost-ratio view c_i = 1 / r_i, and
                 each side's own statistics. Rule 3 applies to IQR / median of the ratios.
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

    The environment is fixed when the process starts, so numpy in the child sees it before import.
    ``PYTHONDONTWRITEBYTECODE`` keeps the exports free of ``__pycache__`` folders.
    """

    def __init__(self, version, threads):
        self.label, self.export, self.solver = resolve_version(version)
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

def paired_series(ref, cand, cfg, args):
    """One paired series (11.1 rule 2 of v4): fresh R and C children, warm-ups, then alternating pairs.

    R goes first in odd pairs (1, 3, ...) and C first in even pairs. The series stops when at least
    ``args.min_pairs`` pairs are done and the timed time reaches ``args.min_time`` on the reference
    side (``--min-time-on reference``, v4) or on each side (``--min-time-on both``).

    Returns:
        dict with both children's environments, warm-ups, raw times per side, the per-pair order,
        the ratios r_i = t_R,i / t_C,i, ratio statistics, cost-ratio statistics (1 / r_i) and
        each side's own statistics.
    """
    la0 = os.getloadavg()
    wr = prepared(ref, args.threads, cfg)
    try:
        wc = prepared(cand, args.threads, cfg)
        try:
            warm_r = wr.send("call", cycles=cfg["cycles"])["t"]      # R first, then C
            warm_c = wc.send("call", cycles=cfg["cycles"])["t"]
            tr, tc, first = [], [], []
            while True:
                i = len(tr) + 1
                order = (wr, wc) if i % 2 == 1 else (wc, wr)
                t = {}
                for w in order:
                    t[w] = w.send("call", cycles=cfg["cycles"])["t"]
                tr.append(t[wr])
                tc.append(t[wc])
                first.append("R" if order[0] is wr else "C")
                enough_time = sum(tr) >= args.min_time and (args.min_time_on == "reference" or sum(tc) >= args.min_time)
                if (i >= args.min_pairs and enough_time) or i >= args.max_pairs:
                    break
            ratios = [a / b for a, b in zip(tr, tc)]
            return dict(reference=wr.label, candidate=wc.label, env_reference=wr.env, env_candidate=wc.env,
                        void=wr.void() or wc.void(), warmup_s=dict(reference=warm_r, candidate=warm_c),
                        times_reference=tr, times_candidate=tc, first_in_pair=first, ratios=ratios,
                        ratio=describe(ratios), cost_ratio=describe([1.0 / r for r in ratios]),
                        reference_stats=describe(tr), candidate_stats=describe(tc),
                        hit_max_pairs=len(tr) >= args.max_pairs and not (sum(tr) >= args.min_time),
                        loadavg_before=la0, loadavg_after=os.getloadavg())
        finally:
            wc.close()
    finally:
        wr.close()


def run_paired(args):
    """Paired timing over a grid: each candidate its own series against its own fresh R, same order everywhere."""
    out = []
    for cfg in grid(args):
        rec = dict(cfg, series=[])
        for cand in args.cand:
            rec["series"].append(dict(candidate=cand, first=paired_series(args.ref, cand, cfg, args)))
            print(f"  paired {cfg_name(cfg)}: {args.ref} vs {cand}", file=sys.stderr)
        out.append(rec)
    for rec in out:                                       # rule 3 on the ratios: one rerun, later in the session
        for s in rec["series"]:
            if s["first"]["ratio"]["iqr_over_median"] > args.stability_limit:
                s["rerun"] = paired_series(args.ref, s["candidate"], rec, args)
                print(f"  reran {cfg_name(rec)}: {args.ref} vs {s['candidate']}", file=sys.stderr)
            judged = s.get("rerun", s["first"])
            s["judged_pass"] = "rerun" if "rerun" in s else "first"
            s["flagged"] = judged["ratio"]["iqr_over_median"] > args.stability_limit
            s["void"] = judged["void"]
    return dict(mode="paired", threads=args.threads, reference=args.ref, candidates=args.cand,
                min_time_on=args.min_time_on, configurations=out)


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
    elif res["mode"] == "paired":
        rows = []
        for rec in res["configurations"]:
            for s in rec["series"]:
                for name in ("first", "rerun"):
                    if name not in s:
                        continue
                    d = s[name]
                    r = d["ratio"]
                    mark = ("VOID " if d["void"] else "") + ("FLAG" if s["flagged"] and name == s["judged_pass"] else "")
                    rows.append([cfg_name(rec), name, f"{d['reference']} / {d['candidate']}", r["n"], f"{r['median']:.4f}",
                                 f"{r['q1']:.4f}", f"{r['q3']:.4f}", f"{r['iqr']:.4f}", f"{100 * r['iqr_over_median']:.1f}%",
                                 f"{100 * r['rse']:.1f}%", f"{d['reference_stats']['median']:.4f}",
                                 f"{100 * d['reference_stats']['iqr_over_median']:.1f}%", f"{d['candidate_stats']['median']:.4f}",
                                 f"{100 * d['candidate_stats']['iqr_over_median']:.1f}%", mark])
        table(["config", "pass", "R / C", "pairs", "ratio med", "Q1", "Q3", "IQR", "IQR/med", "RSE",
               "R med s", "R IQR/med", "C med s", "C IQR/med", "flag"], rows)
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
    p = sub.add_parser("paired", help="paired timing of candidates against a reference")
    common(p)
    timing(p)
    p.add_argument("--ref", required=True)
    p.add_argument("--cand", nargs="+", required=True)
    p.add_argument("--min-pairs", type=int, default=MIN_REPEATS)
    p.add_argument("--max-pairs", type=int, default=2000)
    p.add_argument("--min-time-on", choices=("reference", "both"), default="reference",
                   help="side whose timed time must reach --min-time (v4 rule 2: reference)")
    p = sub.add_parser("profile", help="instrumented call-site profile of one seam export")
    common(p)
    p.add_argument("--version", default="cheb-v0")
    a = ap.parse_args(argv)
    if a.mode == "profile" and a.threads != "1":
        ap.error("profile runs at one BLAS thread")

    t0 = time.time()
    try:
        res = {"time": run_time, "paired": run_paired, "profile": run_profile}[a.mode](a)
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
