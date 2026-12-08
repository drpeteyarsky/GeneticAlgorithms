#!/usr/bin/env python3
"""Independent class N / class S checks for a solver candidate of the toy BWR model (T-M3.3-8).

Frontmatter (C0)
    id: TOOL-CLASS-CHECK · type: component (test tool) · author_role: test-engineer · milestone: M3
    version: 3 · status: in-review · owner: team
    inputs: [SPEC-TECH-001 v6.1 (2.4, 6.4 V-13, 6.6, 7.1, 7.4, 7.5, 7.7), SPEC-BEH-001 v4 (B-8.2, B-10.4),
             PLAN-TASKS-001 v4 (T-M3.3-8), CALC-008 v2, F-0142, F-0143, F-0152, F-0153, F-0167, F-0168,
             F-0175, F-0192, F-0195, D-0009, D-0010, D-0011, D-0012]
    visible_to: [team-lead, architect, test-engineer, engineer, qa-reviewer]
    change note (v2, D-0010): modes A2 and C2 of the revised Decision 3, the sensitive-loading rule
        (``sensitive`` command, converged reference, ``--reference``), uniform-shift runs
        (``--shift``), loading subsets (``--rows-from``), and per-loading "outside" lists.
    change note (v3, D-0012): F-0195 option 1: seam cap hits and per-row iterations are read from
        ``ToyBWR._last_solve_info`` in ``Tracer._solve_wrap`` and ``default_ga_solve`` (new trace
        array ``row_iterations``; new case info ``seam_solves``, ``seam_row_solves``,
        ``seam_unobserved_solves``). F-0192: the five modes as SPEC-TECH-001 v6.1 7.5 defines them:
        the report gives the **final** verdict only when all five modes give the same complete
        verdict, and otherwise says the verdict depends on the mode; the rerun floor (device check)
        is reported for every mode that uses a fixed-rod rerun, with ``keff`` and ``L_efpd`` added,
        and for A2's reruns at the reference's positions (new ``--ref-fixed-ref``). No limit, mode
        rule or judged value changes.

What it does
    Given the saved outputs of a candidate solve method and of the model version it would replace,
    it reports, side by side and without choosing:

    * the accuracy class of every output, per key, case and state: class N (within the B-8.2
      ceiling), class S (within the class S limits of SPEC-TECH-001 v6.1 7.5) or outside;
    * the class S verdict under each of the five modes of the rodded-output rule of 7.5 (v6.1;
      Decision 3 was withdrawn in D-0011, so the tool chooses none). The three D-0009 modes:
        - **A**: where a loading's search step pattern differs between the two versions, that
          loading's rodded outputs are judged from a test-only rerun of the candidate at the replaced
          version's rod positions (the node insertion fractions of every critical search fixed to the
          replaced version's); those loadings are listed with the size of their as-produced change;
        - **B**: strict 0.5% on every output as produced;
        - **C**: only the ARO and Haling powers (``rpf_boc``, ``p_haling``) are judged among the
          powers; the rodded outputs are reported, not judged.
      and the two modes added in D-0010 (F-0175), confirmed in 7.5 v6.1 (F-0192):
        - **A2**: where a loading's step pattern differs, **every** output of that
          loading (ARO ``keff``, ``L_efpd``, ``shortfall``, ``R``, ``sdm`` and the rest, not only the
          rodded outputs) is taken from the fixed-rod rerun (all 15 searches fixed, as in A). On
          **sensitive loadings** (defined below) the candidate is judged against a **converged
          reference** instead of the replaced version, with the same 20 pcm / 0.5% limits; where
          the candidate's step pattern differs from the reference's, the candidate is judged at the
          reference's rod positions. How far the replaced version itself is from the reference is
          reported;
        - **C2**: judged outputs as in C (rodded outputs reported, not judged), with
          A2's fixed positions for every output of a loading whose step pattern differs, and no
          special rule for sensitive loadings.
      ``keff_rod`` and ``rod_x`` keep their 7.5 rows in every mode. Class N is judged against the
      replaced version in every mode. A class S verdict is **final** only when all five modes give
      it (7.5 v6.1); the report's ``final`` entry says so, or says that the verdict depends on the
      mode (then the method is not adopted until Pete chooses the rule). ``--verdict-mode`` only
      names a mode to print as the headline beside the final entry;
    * the **rerun floor** (7.5 "device check"): the same fixed-rod rerun applied to the replaced
      version at its own rod positions (or to the converged reference at its own positions, for
      A2's sensitive loadings), beside every mode that judges values from a rerun (A, A2, C2);
    * the cycle-length limit of 7.5 (F-0152): ``L_efpd`` and ``shortfall`` are judged per loading
      against the **box limit**, the largest change that the replaced version's own
      ``_cycle_length`` gives over the 2^(S+1) corners of the +/-2.0e-4 box around its hot ARO k-eff
      values. The closed form (2.0e-4 x 39.13 / |s|) x (1 + 2e/dE) is reported for explanation only;
    * an optional V-13 check of the candidate on the adversarial set (Decision 1, F-0142, F-0143):
      each GA-setting solve (alone, flat start) against a plain tol 1e-12 solve, with
      |dk| <= 1e-6, max |dphi| <= 1e-4 and no cap hits, per core and solve type. It is reported
      apart from the class verdict and never changes it;
    * for a float32 candidate (``--float32``): class S unless the class N check passes in full at one
      and at four BLAS threads and in reversed batch order (7.5, decision #13);
    * cap hits of the candidate's solves and rod searches that did not converge where the replaced
      version's did (7.5 "both classes must");
    * whether counts and costs are identical (``cost``, BWR-cost ``s``, ``n_fresh``, ``n_lim``
      compared exactly; 7.4, F-0150);
    * Kendall tau and the top-10% overlap of the BWR-cost and BWR-margin orderings per case, with a
      flag when tau < 0.99 or the overlap < 90% and the verdict is class S (7.5).

    Not checked here (other tasks own them): CALC-012 rule R2 (batch dependence), the existing tests,
    and run-to-run determinism.

Terms
    * **Search step pattern** (7.5): for every call of ``critical_search`` in an evaluation, the
      number of search solves each loading took (0 when it did not search). Two versions whose
      patterns differ for a loading made a different discrete decision for it (it stopped one step
      earlier or later, or started or did not start searching).
    * **Rodded outputs** (7.5): ``rpf_states`` and the outputs computed from it: ``rpf_max``,
      ``pbpr``, ``violations[:, 0]``, ``cv``, ``E_states``, ``E_target``.
    * **Box limit** (7.5, F-0152): defined above.
    * **Device check** (mode A): the replaced version rerun at its own rod positions, compared with
      its as-produced outputs. It measures how much the rerun device itself moves the rodded outputs
      (it replaces each search by one solve at the final rod positions, with a different warm start).
    * **Smooth gain**: the change of an output per pcm of a uniform k-eff shift added to every solve
      of the replaced version, on a loading whose step pattern that shift does not change.
    * **Sensitive loading** (mode A2; 7.5 v6.1, confirming F-0192 item 3): a loading of the replaced
      version whose smooth gain, measured with a shift of +/-0.01 pcm (``SENS_DELTA``) on every
      solve, exceeds 2 class S limits per pcm (``SENS_U``) in its rodded bundle power (1% of the
      bundle's value per pcm) or in its hot ARO k-eff (40 pcm per pcm). Such a loading uses up a
      primary limit with a uniform per-solve difference of 0.5 pcm and no step flip. A loading
      whose step pattern flips under both signs counts as sensitive (gain not measurable).
    * **Converged reference** (mode A2): the replaced version's evaluation of the sensitive loadings
      (as one batch per case) with every solve replaced by plain power iteration at tol 1e-12 and a
      cap of 1,000,000 iterations (6.4 V-13, F-0167). A reference that reaches its cap makes the A2
      verdict invalid, not passed.

Commands
    ``collect``  evaluate the cases of one export and save outputs, search traces and box limits::

        python class_check.py collect --export DIR --out FILE.npz [--sets regression adversarial rank300]
                                      [--threads N] [--reverse] [--fix-from OLD.npz] [--cases NAME ...]
                                      [--rows-from SENS_OR_REF.npz] [--reference] [--shift DK]

        ``--rows-from`` evaluates only the listed loadings of each case (the sensitive loadings of a
        ``sensitive`` file, or the rows of a reference file), as one batch per case. ``--reference``
        replaces every solve by the converged reference solve. ``--shift`` adds DK to the k-eff of
        every solve (test and sensitivity runs only).

    ``sensitive``  find the sensitive loadings of the replaced version (two shifted runs)::

        python class_check.py sensitive --export OLD_DIR --old OLD.npz --out SENS.npz [--sets ...]

    ``compare``  judge saved outputs and write ``class_check_report.json`` and ``.md``::

        python class_check.py compare --old OLD.npz --new NEW.npz --report-dir DIR [--new-fixed F]
               [--old-fixed F] [--float32] [--new-threads4 F] [--new-reversed F] [--v13 V13.json]
               [--sens SENS.npz] [--ref REF.npz] [--new-fixed-ref F] [--old-fixed-ref F]
               [--ref-fixed-ref F] [--verdict-mode A|B|C|A2|C2]

        ``--ref-fixed-ref`` is the converged reference rerun at its own rod positions
        (``collect --reference --fix-from REF --rows-from REF`` on the replaced export): the rerun
        floor of A2 on sensitive loadings.

    ``v13``      the optional V-13 check of one export on the adversarial set::

        python class_check.py v13 --export DIR --out V13.json [--cores c240 c560 c764]

    ``check``    all of the above in fresh processes, one export per process::

        python class_check.py check --old-export DIR --new-export DIR --work DIR [--float32] [--v13]
               [--sets ...] [--verdict-mode A|B|C|A2|C2]

    An export is a folder with ``ssga/bwr_toy.py`` (a ``git archive`` export of main, or one with the
    solver seam applied). Two exports both define ``ssga``, so each is evaluated in its own process.

Assumptions
    * The candidate keeps the frozen names of SPEC-TECH-001 3 and the structure of
      ``critical_search`` (2.4: only the solve changes), so the search's ``rows`` local and the
      returned node fractions are observable. The tool raises ``ClassCheckError`` otherwise.
    * Solves go through ``ToyBWR._solve`` when the class has it (2.4), else through the module
      function ``power_iteration`` (v0). In the second case cap hits are counted exactly: the solve
      gets a counting view of ``Ainv`` (one product per iteration plus one), which leaves the
      arithmetic unchanged. With a seam, cap hits come from the result key ``n_solve_unconverged``
      when it exists, else from the method's per-row flags ``ToyBWR._last_solve_info["capped"]``
      (F-0195); a seam solve that sets neither makes them not observable and the verdict incomplete.
    * BLAS threads are pinned to 1 (or ``--threads``) before numpy is imported, as for B0.

Errors
    ``ClassCheckError`` (exit status 2 on the command line) when an export or file is missing or
    malformed, the two files do not hold the same cases and loadings, or the candidate's search is
    not observable.
"""
import os
import sys


def _early_threads(argv):
    """Pin BLAS threads before numpy is imported: ``--threads N`` if given, else 1 unless already set."""
    n = None
    for i, a in enumerate(argv):
        if a == "--threads" and i + 1 < len(argv):
            n = argv[i + 1]
        elif a.startswith("--threads="):
            n = a.split("=", 1)[1]
    for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        if n is not None:
            os.environ[v] = str(n)
        else:
            os.environ.setdefault(v, "1")


if __name__ == "__main__":
    _early_threads(sys.argv[1:])
    sys.dont_write_bytecode = True     # never write __pycache__ into an export

import argparse  # noqa: E402
import datetime  # noqa: E402
import glob  # noqa: E402
import importlib  # noqa: E402
import itertools  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import platform  # noqa: E402
import subprocess  # noqa: E402

import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
#: Default location of the adversarial set (SPEC-TECH-001 6.6) in the workspace.
ADVERSARIAL_DEFAULT = os.path.abspath(os.path.join(HERE, "..", "adversarial", "bwr_toy_adversarial_set.npz"))

# ----------------------------------------------------------------------------------------------
# Limits (SPEC-TECH-001 v6.1 7.4, 7.5; SPEC-BEH-001 B-8.2)
# ----------------------------------------------------------------------------------------------

DK = 2.0e-4          #: class S primary limit on k-eff (20 pcm)
DP = 0.005           #: class S primary limit on bundle power (0.5% of the bundle's value)
TAU_MIN = 0.99       #: rank-agreement flag thresholds for a class S candidate (7.5)
OVERLAP_MIN = 0.90

#: Class N ceiling (B-8.2, 7.5 "Class N"), absolute; 0 means identical.
CEIL_N = {
    "keff": 1e-5, "keff_rod": 1e-5, "k_stuck": 1e-5, "R": 1e-5, "sdm": 1e-5,
    "rpf_boc": 1e-4, "rpf_states": 1e-4, "p_haling": 1e-4, "pbpr": 1e-4, "rpf_max": 1e-4,
    "E_states": 1e-3, "E_target": 1e-3, "rod_x": 1e-3,
    "L_efpd": 0.1, "shortfall": 0.1,
    "violations": 1e-4, "cv": 1e-4,
    "cost": 0.0, "n_fresh": 0.0, "n_lim": 0.0,
}
CEIL_N_SOLVE_CORE = {"keff": 1e-5, "flux_map": 1e-4, "power_map": 1e-4}
CEIL_N_PROBLEM = {"BWR-cost": {"c": 0.1, "s": 0.0, "cv": 1e-4}, "BWR-margin": {"c": 0.1, "s": 1e-4, "cv": 1e-4}}

#: Keys with a state axis (axis 1 of length S + 1).
STATE_KEYS = ("keff", "keff_rod", "rod_x", "rpf_states", "E_states")
#: Rodded outputs of the 7.5 open item (violations: column 0 only).
RODDED_KEYS = ("rpf_states", "rpf_max", "pbpr", "violations", "cv", "E_states", "E_target")
#: Result keys that are diagnostics, not judged outputs (F-0023 B), and keys never stored.
DIAG_KEYS = ("n_solve_unconverged", "search_converged")
EXCLUDED_KEYS = ("model_version",)
SCALAR_KEYS = ("n_lim",)
MODES = ("A", "B", "C", "A2", "C2")
#: Modes that judge the rodded outputs as reported, not judged (option C and revised C).
C_LIKE = ("C", "C2")
#: Sensitive-loading rule (mode A2, D-0010): shift used to measure the smooth gain (0.01 pcm) and the
#: threshold in class S limits per pcm (2 = 1% rodded power or 40 pcm ARO k-eff per pcm).
SENS_DELTA = 1.0e-7
SENS_U = 2.0

#: Regression cases of SPEC-TECH-001 7.1 (same seeds and order as the B0 generator).
CORES = (("c240", "bwr_toy_data.json", 1240, 20, 2240, 3240),
         ("c560", "bwr_toy_data_560.json", 1560, 10, 2560, 3560),
         ("c764", "bwr_toy_data_764.json", 1764, 10, 2764, 3764))
CTL_VARIANTS = (("mode_sequence", "mode", "sequence"), ("rank_power", "rank_by", "power"),
                ("rank_kinf", "rank_by", "kinf"), ("rods_off", "enabled", False), ("pc_off", "pc", False))
PROBLEM_NAMES = ("BWR-cost", "BWR-margin")
#: The problem outputs that equal c240_base outputs (9.11): name -> {output: c240_base key}.
PROBLEM_ALIAS = {"BWR-cost": {"c": "shortfall", "s": "cost", "cv": "cv"},
                 "BWR-margin": {"c": "shortfall", "s": "pbpr", "cv": "cv"}}

#: V-13 thresholds (SPEC-TECH-001 6.4) and settings.
V13_DK, V13_DPHI, GA_TOL, REF_TOL = 1e-6, 1e-4, 1e-6, 1e-12
#: Iteration cap of every plain tol 1e-12 reference solve (F-0167, ruled in D-0010).
REF_CAP = 1_000_000


class ClassCheckError(RuntimeError):
    """Raised when the check cannot be made as SPEC-TECH-001 7.5 requires (see module docstring)."""


# ----------------------------------------------------------------------------------------------
# Small helpers
# ----------------------------------------------------------------------------------------------

class CountingArray(np.ndarray):
    """A view of a matrix that counts how often it is the right operand of ``@``.

    ``power_iteration`` applies its operator as ``(v * kinf) @ Ainv``; a subclass's reflected method
    is called first, so this counts each product and returns exactly ``np.matmul(v, Ainv)``. One
    call makes one product per iteration plus one final product (the same device as the adversarial
    set generator).
    """

    count = 0

    def __rmatmul__(self, other):
        """Count one product and return ``other @ self`` as a plain ndarray."""
        CountingArray.count += 1
        return np.matmul(other, self.view(np.ndarray))


def import_model(export):
    """Import ``ssga.bwr_toy`` from the export folder ``export``.

    Args:
        export: folder holding ``ssga/bwr_toy.py``.

    Returns:
        The module.

    Raises:
        ClassCheckError: if the folder has no ``ssga/bwr_toy.py`` or another ``ssga`` was imported.
    """
    export = os.path.abspath(export)
    if not os.path.isfile(os.path.join(export, "ssga", "bwr_toy.py")):
        raise ClassCheckError(f"{export} has no ssga/bwr_toy.py")
    if export not in sys.path:
        sys.path.insert(0, export)
    bt = importlib.import_module("ssga.bwr_toy")
    where = os.path.dirname(os.path.dirname(os.path.abspath(bt.__file__)))
    if os.path.realpath(where) != os.path.realpath(export):
        raise ClassCheckError(f"ssga was imported from {where}, not from {export}")
    return bt


def find_commit(export):
    """Return the export's commit: ``COMMIT.txt``, or git HEAD when the export is a git top level.

    The top-level test keeps an export inside the workspace repository from taking that
    repository's commit (as in the fixed baseline generator, F-0155).
    """
    try:
        top = subprocess.run(["git", "-C", export, "rev-parse", "--show-toplevel"], capture_output=True,
                             text=True, timeout=30)
        if top.returncode == 0 and os.path.realpath(top.stdout.strip()) == os.path.realpath(export):
            p = subprocess.run(["git", "-C", export, "rev-parse", "HEAD"], capture_output=True, text=True, timeout=30)
            if p.returncode == 0:
                return p.stdout.strip()
    except (OSError, subprocess.SubprocessError):
        pass
    txt = os.path.join(export, "COMMIT.txt")
    if os.path.isfile(txt):
        with open(txt, encoding="utf-8") as f:
            for line in f:
                if line.startswith("commit:"):
                    return line.split(":", 1)[1].strip()
    return None


def blas_info():
    """Return the BLAS thread variables and the thread count OpenBLAS reports (None if not found)."""
    info = {v: os.environ.get(v) for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS")}
    count = None
    for lib in glob.glob(os.path.join(os.path.dirname(np.__file__), "..", "numpy.libs", "*openblas*.so*")):
        try:
            import ctypes
            handle = ctypes.CDLL(lib)
        except OSError:
            continue
        for sym in ("scipy_openblas_get_num_threads64_", "openblas_get_num_threads64_", "openblas_get_num_threads"):
            if hasattr(handle, sym):
                count = int(getattr(handle, sym)())
                break
    info["openblas_threads"] = count
    return info


def abs_diff(old, new):
    """Return |new - old| elementwise as float; NaN on both sides is 0, NaN on one side is inf.

    Raises:
        ClassCheckError: if the shapes differ.
    """
    o = np.asarray(old, dtype=float)
    n = np.asarray(new, dtype=float)
    if o.shape != n.shape:
        raise ClassCheckError(f"shape {n.shape} differs from {o.shape}")
    both = np.isnan(o) & np.isnan(n)
    d = np.where(both, 0.0, np.abs(n - o))
    return np.where(np.isnan(d), np.inf, d)


def ratio(d, lim):
    """Return d / lim elementwise, with 0/0 = 0, x/0 = inf (x > 0) and anything / inf = 0."""
    d = np.asarray(d, float)
    lim = np.broadcast_to(np.asarray(lim, float), d.shape)
    with np.errstate(divide="ignore", invalid="ignore"):
        r = np.where(lim > 0, d / np.where(lim > 0, lim, 1.0), np.where(d > 0, np.inf, 0.0))
    return np.where(np.isinf(lim), 0.0, r)


def _json_default(o):
    """JSON encoder for numpy scalars and arrays."""
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.floating,)):
        return None if not np.isfinite(o) else float(o)
    if isinstance(o, (np.bool_,)):
        return bool(o)
    if isinstance(o, np.ndarray):
        return o.tolist()
    raise TypeError(type(o))


def _finite(x):
    """Return x as a JSON-safe float (inf and NaN become strings)."""
    x = float(x)
    return x if math.isfinite(x) else ("inf" if x > 0 else "nan")


# ----------------------------------------------------------------------------------------------
# Cycle-length box limit (7.5, F-0152)
# ----------------------------------------------------------------------------------------------

def box_limits(m, keff, dk=DK):
    """Return the per-loading box limit of ``L_efpd`` in EFPD (SPEC-TECH-001 v6.1 7.5, F-0152).

    Args:
        m: the replaced version's ``ToyBWR`` (its own ``_cycle_length`` is used).
        keff: (P, S+1) hot ARO k-eff of the replaced version.
        dk: half-width of the box (2.0e-4).

    Returns:
        (P,) largest |delta L_efpd| over the 2^(S+1) corners of the box.

    Assumptions: the corners give the largest change (``_cycle_length`` is monotone in each input
    piece by piece; CALC-008 v1 A3 found no interior point above the corners).
    """
    keff = np.atleast_2d(np.asarray(keff, float))
    P, n = keff.shape
    corners = np.array(list(itertools.product((-1.0, 1.0), repeat=n)))
    L0 = m._cycle_length(keff)
    Lc = m._cycle_length((keff[:, None, :] + dk * corners[None]).reshape(-1, n)).reshape(P, len(corners))
    return np.abs(Lc - L0[:, None]).max(axis=1) * m.efpd_per_gwdt


def closed_form_limits(m, keff, dk=DK):
    """Return (closed-form limit (P,) in EFPD, branch (P,) str): the explanation of 7.5, not judged.

    (dk x EFPD/GWd / |s|) x (1 + 2e/dE) on the "mid" (e = 0) and "end" branches, 0 at the 2-step
    cap, dk x EFPD/GWd / 1e-4 under the slope clamp, and dk x EFPD/GWd / lin_slope when never
    critical.
    """
    keff = np.atleast_2d(np.asarray(keff, float))
    out, br = [], []
    for k in keff:
        n = len(k)
        above = k >= m.k_target
        last = n - 1 - int(np.argmax(above[::-1])) if above.any() else -1
        if 0 <= last < n - 1:
            s = (k[last + 1] - k[last]) / m.dE
            out.append(dk / abs(s)); br.append("mid")
        elif last == n - 1:
            raw = (k[-1] - k[-2]) / m.dE
            s = min(raw, -1e-4)
            e = (k[-1] - m.k_target) / -s
            if e >= 2 * m.dE:
                out.append(0.0); br.append("end-cap")
            elif raw > -1e-4:
                out.append(dk / 1e-4); br.append("end-clamp")
            else:
                out.append(dk / abs(s) * (1 + 2 * e / m.dE)); br.append("end")
        else:
            out.append(dk / m.lin_slope); br.append("none")
    return np.array(out) * m.efpd_per_gwdt, np.array(br)


# ----------------------------------------------------------------------------------------------
# Tracing one evaluation: search step pattern, rod positions, cap hits; and the mode A device
# ----------------------------------------------------------------------------------------------

class Tracer:
    """Observe (and, for mode A, replace) the critical searches of one model during one evaluation.

    Installs instance attributes on ``m`` (``critical_search`` and, with a seam, ``_solve``) and,
    without a seam, replaces the module function ``power_iteration`` by a counting wrapper.
    ``uninstall`` restores everything. Use as a context manager.

    Cap hits and iteration counts (F-0195, D-0012): without a seam they are counted exactly (see
    ``CountingArray``). With a seam, every solve's per-row flags are read from the method's own
    side output ``m._last_solve_info`` (``capped`` and ``iterations`` per row; SPEC-TECH-001 2.4,
    build-note-D-0009). The wrapper clears that attribute before each solve, so a stale flag from an
    earlier solve is never read. A seam solve that sets no flags (the ``cheb-v0`` method) is counted
    in ``seam_unobserved``; one such solve makes the evaluation's cap hits not observable.

    Args:
        bt: the model module.
        m: the ``ToyBWR`` instance being evaluated.
        n_rows: number of loadings in the evaluation (P).
        fixed: optional dict with arrays ``f`` (C, P, n_pos), ``x`` (C, P) and ``act`` (C, P) of the
            replaced version: each search is replaced by one solve at those rod positions (mode A).
        shift: k-eff change added to the result of every solve (0 = none). Used for the smooth-gain
            runs of the sensitive-loading rule and for planted candidates in tests.
        reference: if True, every solve is the converged reference solve (plain power iteration,
            tol ``REF_TOL``, cap ``REF_CAP``) whatever the caller asks for (mode A2).

    Attributes after the evaluation:
        calls: list of dicts per ``critical_search`` call: x, keff, f, steps, act, conv (arrays).
        cap_hits: (P,) solves per loading that hit their iteration cap (None if not observable).
        cap_unattributed: cap hits in solves whose rows could not be matched to loadings.
        max_iterations: largest iteration count seen in one solve, or of one row of a seam solve
            (None if not observable).
        row_iterations: (P,) iterations summed over every solve of each loading (None if not
            observable). For a batch-wide solve every row of the batch is charged the solve's count.
        seam_solves, seam_row_solves, seam_unobserved: seam solves made, rows solved in them, and
            seam solves that set no ``_last_solve_info`` (0 without a seam).
        iter_unattributed: iterations of solves whose rows could not be matched to loadings.
    """

    def __init__(self, bt, m, n_rows, fixed=None, shift=0.0, reference=False):
        """See the class docstring."""
        self.bt, self.m, self.P, self.fixed = bt, m, n_rows, fixed
        self.shift, self.reference = float(shift), bool(reference)
        self.has_seam = callable(getattr(type(m), "_solve", None))
        self.calls = []
        # Without a seam, and for the reference solve (always the counted plain power_iteration), caps
        # are counted; with a seam they come from the method's own flags (F-0195). ``cap_hits`` and
        # friends are None until the evaluation ends if some seam solve set no flags.
        self._cap_hits = np.zeros(n_rows, int)
        self._row_iterations = np.zeros(n_rows, np.int64)
        self.cap_unattributed = 0
        self.iter_unattributed = 0
        self._max_iterations = 0
        self.seam_solves = self.seam_row_solves = self.seam_unobserved = 0
        self._steps = None
        self._orig_pi = None

    @property
    def observable(self):
        """True when every solve's cap flag and iteration count was seen (counted or read from the seam)."""
        return not self.has_seam or self.reference or self.seam_unobserved == 0

    @property
    def cap_hits(self):
        """(P,) cap hits per loading, or None when not observable."""
        return self._cap_hits if self.observable else None

    @property
    def row_iterations(self):
        """(P,) iterations per loading summed over its solves, or None when not observable."""
        return self._row_iterations if self.observable else None

    @property
    def max_iterations(self):
        """Largest iteration count in one solve (one row of a seam solve), or None when not observable."""
        return self._max_iterations if self.observable else None

    # -- install / uninstall -------------------------------------------------------------------
    def __enter__(self):
        """Install the wrappers."""
        m = self.m
        self._orig_cs = m.critical_search
        m.critical_search = self._critical_search
        if self.has_seam:
            self._orig_solve = m._solve
            m._solve = self._solve_wrap
        else:
            self._orig_pi = self.bt.power_iteration
            self.bt.power_iteration = self._pi_wrap
        return self

    def __exit__(self, *exc):
        """Restore the model and the module."""
        for name in ("critical_search", "_solve"):
            self.m.__dict__.pop(name, None)
        if self._orig_pi is not None:
            self.bt.power_iteration = self._orig_pi
        return False

    # -- solve wrappers --------------------------------------------------------------------------
    def _note_rows(self, frame, n_in_call):
        """Return the loading indices of a solve, and count a search step when called from the search."""
        if frame.f_code.co_name == "critical_search" and self._steps is not None:
            rows = frame.f_locals.get("rows")
            if rows is None:
                raise ClassCheckError("critical_search has no 'rows' local: the search step pattern is not "
                                      "observable (SPEC-TECH-001 2.4 keeps critical_search unchanged)")
            rows = np.asarray(rows)
            self._steps[rows] += 1
            return rows
        if n_in_call == self.P:
            return np.arange(self.P)
        return None

    def _pi_wrap(self, Ainv, kinf, phi0=None, tol=1e-7, max_iter=5000, beta=None):
        """Counting wrapper of v0's ``power_iteration`` (same arithmetic; see CountingArray)."""
        rows = self._note_rows(sys._getframe(1), np.atleast_2d(kinf).shape[0])
        if self.reference:           # the converged reference solve, whatever the caller asked for
            tol, max_iter, beta = REF_TOL, REF_CAP, None
        k, phi = self._counted(self._orig_pi, Ainv, kinf, phi0, tol, max_iter, beta, rows)
        return (k + self.shift if self.shift else k), phi

    def _counted(self, pi, Ainv, kinf, phi0, tol, max_iter, beta, rows):
        """Call ``pi`` on a counting view of ``Ainv`` and record the iterations and any cap hit."""
        CountingArray.count = 0
        k, phi = pi(np.asarray(Ainv).view(CountingArray), kinf, phi0=phi0, tol=tol, max_iter=max_iter, beta=beta)
        iters = CountingArray.count - 1
        self._max_iterations = max(self._max_iterations, iters)
        if rows is None:
            self.iter_unattributed += iters
        else:
            self._row_iterations[rows] += iters     # batch-wide test: every row ran every iteration
        if iters >= max_iter:        # the loop ran out (a break at exactly the cap is counted too)
            if rows is None:
                self.cap_unattributed += 1
            else:
                self._cap_hits[rows] += 1
        return k, phi

    def _seam_flags(self, rows, n_in_call):
        """Read the per-row cap flags and iteration counts of the seam solve just made (F-0195).

        Args:
            rows: loading indices of the solve's rows (from ``_note_rows``), or None if unknown.
            n_in_call: number of rows in the solve.

        A missing ``_last_solve_info`` (the ``cheb-v0`` method) counts as an unobserved solve.

        Raises:
            ClassCheckError: if the flags do not have one entry per row of the solve.
        """
        self.seam_solves += 1
        info = getattr(self.m, "_last_solve_info", None)
        if info is None or "capped" not in info:
            self.seam_unobserved += 1
            return
        capped = np.asarray(info["capped"], bool).ravel()
        its = np.asarray(info.get("iterations", np.zeros(len(capped))), np.int64).ravel()
        if len(capped) != n_in_call or len(its) != n_in_call:
            raise ClassCheckError(f"_last_solve_info has {len(capped)} cap flags for a solve of {n_in_call} rows")
        self.seam_row_solves += n_in_call
        if its.size:
            self._max_iterations = max(self._max_iterations, int(its.max()))
        if rows is None or len(rows) != n_in_call:
            self.cap_unattributed += int(capped.sum())
            self.iter_unattributed += int(its.sum())
        else:
            np.add.at(self._cap_hits, rows, capped.astype(int))
            np.add.at(self._row_iterations, rows, its)

    def _solve_wrap(self, which, kin, phi0=None, tol=1e-6):
        """Wrapper of the seam ``_solve``: step pattern, and cap flags and iterations from the method.

        The seam solve's per-row ``capped`` and ``iterations`` are read from ``_last_solve_info``,
        which is cleared first (F-0195). With ``reference``, the seam is bypassed: the module's plain
        ``power_iteration`` solves with the model's ``Ainv_hot`` or ``Ainv_cold`` (counted, so cap
        hits are observable).
        """
        n_in_call = np.atleast_2d(kin).shape[0]
        rows = self._note_rows(sys._getframe(1), n_in_call)
        if self.reference:
            Ainv = self.m.Ainv_hot if which == "hot" else self.m.Ainv_cold
            k, phi = self._counted(self.bt.power_iteration, Ainv, kin, phi0, REF_TOL, REF_CAP, None, rows)
        else:
            self.m._last_solve_info = None        # never read a stale flag from an earlier solve
            k, phi = self._orig_solve(which, kin, phi0=phi0, tol=tol)
            self._seam_flags(rows, n_in_call)
        return (k + self.shift if self.shift else k), phi

    def _hot_solve(self, kin, phi0):
        """One GA-setting hot solve exactly as ``critical_search`` calls it (seam or v0)."""
        if self.has_seam:
            return self.m._solve("hot", kin, phi0=phi0, tol=1e-6)
        return self.bt.power_iteration(self.m.Ainv_hot, kin, phi0=phi0, tol=1e-6, beta=self.m.beta_hot)

    # -- critical search -------------------------------------------------------------------------
    def _critical_search(self, kin, phi_aro, keff_aro, x0, phi0=None, p_target=None):
        """Record one search (or, in mode A, replace it by a solve at fixed rod positions)."""
        m = self.m
        ctl = m.ctl
        kc, tol = ctl["k_crit"], ctl["search_tol_dk"]
        P = len(kin)
        c = len(self.calls)
        self._steps = np.zeros(P, int)
        if self.fixed is None:
            x, keff, phi, f = self._orig_cs(kin, phi_aro, keff_aro, x0, phi0, p_target)
        else:
            if c >= len(self.fixed["x"]):
                raise ClassCheckError("the candidate makes more critical searches than the replaced version")
            f_old, x_old, act_old = self.fixed["f"][c], self.fixed["x"][c], self.fixed["act"][c].astype(bool)
            x = np.zeros(P)
            keff, phi = keff_aro.copy(), phi_aro.copy()
            f = np.zeros_like(kin)
            idx = np.flatnonzero(act_old)
            if idx.size:
                start = (phi0 if phi0 is not None else phi_aro)[idx]
                k_r, phi_r = self._hot_solve(kin[idx] - ctl["rod_worth_hot_dk_inf"] * f_old[idx], start)
                x[idx], keff[idx], phi[idx], f[idx] = x_old[idx], k_r, phi_r, f_old[idx]
            self._steps[idx] = 1
        xmax = float(m.n_groups) if ctl["mode"] == "sequence" else 1.0 + ctl["ceiling_width"]
        act = keff_aro > kc + tol
        conv = ~act | (np.abs(keff - kc) <= tol) | ((keff > kc) & (x >= xmax))
        self.calls.append(dict(x=np.array(x, float), keff=np.array(keff, float), f=np.array(f, float),
                               steps=self._steps.copy(), act=act.copy(), conv=conv.copy()))
        self._steps = None
        return x, keff, phi, f

    def trace_arrays(self, n_pos):
        """Return the trace as arrays: x, keff (C, P); f (C, P, n_pos); steps, act, conv (C, P)."""
        P, C = self.P, len(self.calls)
        out = {}
        for k in ("x", "keff", "steps", "act", "conv"):
            out[k] = np.array([cl[k] for cl in self.calls]) if C else np.zeros((0, P))
        out["f"] = np.array([cl["f"] for cl in self.calls]) if C else np.zeros((0, P, n_pos))
        out["steps"] = out["steps"].astype(int)
        out["act"] = out["act"].astype(bool)
        out["conv"] = out["conv"].astype(bool)
        return out


# ----------------------------------------------------------------------------------------------
# Cases (SPEC-TECH-001 7.1, 6.6, 7.7)
# ----------------------------------------------------------------------------------------------

def core_paths(bt):
    """Return {core label: data-file path}, every file next to ``bt.DATA_PATH``."""
    folder = os.path.dirname(bt.DATA_PATH)
    return {c[0]: os.path.join(folder, c[1]) for c in CORES}


def build_cases(bt, sets=("regression", "adversarial"), adversarial=ADVERSARIAL_DEFAULT, only=None):
    """Return the list of cases to evaluate, as dicts.

    Each dict has ``name``, ``kind`` ("result", "solve_core" or "problem"), ``core`` and the inputs:
    for "result", ``model`` (a fresh ``ToyBWR``) and either ``pat`` (patterns, evaluated with
    ``evaluate_patterns``) or ``loading`` (t, E0, fresh for ``evaluate_loading``); for "solve_core",
    ``model`` and ``maps``; for "problem", ``problem`` and ``X``. ``labels`` holds row labels where
    the set has them.

    Args:
        bt: the model module.
        sets: any of "regression" (7.1), "adversarial" (6.6, one batch per core), "rank300" (the 300
            random-key loadings per core of 7.7, ``default_rng(3240 / 3560 / 3764)``).
        adversarial: path of ``bwr_toy_adversarial_set.npz``.
        only: optional collection of case names to keep.

    Raises:
        ClassCheckError: for an unknown set name or a missing adversarial set.
    """
    unknown = set(sets) - {"regression", "adversarial", "rank300"}
    if unknown:
        raise ClassCheckError(f"unknown set(s) {sorted(unknown)}")
    paths = core_paths(bt)
    cases = []

    def keep(name):
        return only is None or name in only

    if "regression" in sets:
        pats = {}
        for label, _, seed, n_rand, _, _ in CORES:
            m = bt.ToyBWR(paths[label])
            keys = np.random.default_rng(seed).random((n_rand, m.n_cand))
            pats[label] = np.vstack([m.reference_pattern[None, :], m.decode(keys)])
            if keep(f"{label}_base"):
                cases.append(dict(name=f"{label}_base", kind="result", core=label, model=m, pat=pats[label]))
        for suffix, field, value in CTL_VARIANTS:
            if keep(f"c240_{suffix}"):
                m = bt.ToyBWR(paths["c240"])
                m.ctl[field] = value
                cases.append(dict(name=f"c240_{suffix}", kind="result", core="c240", model=m, pat=pats["c240"]))
        if keep("c240_fresh_given"):
            m = bt.ToyBWR(paths["c240"])
            ref = m.reference_pattern[None, :]
            cases.append(dict(name="c240_fresh_given", kind="result", core="c240", model=m,
                              loading=(m.cand_type[ref], m.cand_E0[ref], m.cand_fresh[ref])))
        for label, _, _, _, sseed, _ in CORES:
            if keep(f"{label}_solve_core"):
                m = bt.ToyBWR(paths[label])
                maps = np.random.default_rng(sseed).uniform(0.95, 1.20, size=(5,) + m.mask.shape)
                maps[:, ~m.mask] = np.nan
                cases.append(dict(name=f"{label}_solve_core", kind="solve_core", core=label, model=m, maps=maps))
        m = bt.ToyBWR(paths["c240"])
        X = np.vstack([m.reference_keys()[None, :], np.random.default_rng(1240).random((20, m.n_cand))])
        for pname in PROBLEM_NAMES:
            if keep(f"problem_{pname}"):
                cases.append(dict(name=f"problem_{pname}", kind="problem", core="c240",
                                  problem=bt.BWR_PROBLEMS[pname], X=X))
    if "adversarial" in sets:
        if not os.path.isfile(adversarial):
            raise ClassCheckError(f"adversarial set not found: {adversarial}")
        with np.load(adversarial, allow_pickle=False) as z:
            for label, *_ in CORES:
                if keep(f"adv_{label}"):
                    m = bt.ToyBWR(paths[label])
                    cases.append(dict(name=f"adv_{label}", kind="result", core=label, model=m,
                                      pat=z[f"{label}/patterns"].astype(int), labels=z[f"{label}/label"]))
    if "rank300" in sets:
        for label, *_, rseed in CORES:
            if keep(f"r300_{label}"):
                m = bt.ToyBWR(paths[label])
                pat = m.decode(np.random.default_rng(rseed).random((300, m.n_cand)))
                cases.append(dict(name=f"r300_{label}", kind="result", core=label, model=m, pat=pat))
    return cases


def _reverse_rows(r):
    """Reverse the loading axis of every per-loading array of a result dict (in place copy)."""
    out = {}
    for k, v in r.items():
        if v is None or k in SCALAR_KEYS or k in EXCLUDED_KEYS or np.ndim(v) == 0:
            out[k] = v
        else:
            out[k] = np.ascontiguousarray(np.asarray(v)[::-1])
    return out


def subset_case(case, rows):
    """Return a copy of a "result" case that holds only the loadings ``rows`` (in that order).

    Raises:
        ClassCheckError: for a case that is not a "result" case.
    """
    if case["kind"] != "result":
        raise ClassCheckError(f"case {case['name']}: only result cases can be subset")
    rows = np.asarray(rows, int)
    out = dict(case)
    if "pat" in case:
        out["pat"] = np.asarray(case["pat"])[rows]
    else:
        out["loading"] = tuple(np.asarray(a)[rows] for a in case["loading"])
    if "labels" in case:
        out["labels"] = np.asarray(case["labels"])[rows]
    out["rows"] = rows
    return out


def evaluate_case(bt, case, reverse=False, fixed=None, shift=0.0, reference=False):
    """Evaluate one case and return ``(outputs dict, trace dict or None, info dict)``.

    Args:
        bt: the model module.
        case: one dict from ``build_cases`` (or ``subset_case``).
        reverse: evaluate the batch in reversed loading order and return outputs in forward order.
        fixed: for "result" cases, the trace whose rod positions every search is fixed to (modes A,
            A2, C2); rows in forward order, one column per loading of ``case``.
        shift, reference: see ``Tracer`` ("result" cases only).

    Returns:
        outputs: {key: ndarray} (``None`` keys left out; listed in info["none_keys"]);
        trace: for "result" cases, the Tracer arrays plus ``cap_hits``; else None;
        info: kind, core, n_loadings, keys, none_keys, ctl, cap source and other facts.
    """
    kind, info = case["kind"], dict(kind=case["kind"], core=case["core"])
    if kind == "solve_core":
        m, maps = case["model"], case["maps"]
        order = range(len(maps) - 1, -1, -1) if reverse else range(len(maps))
        res = {i: bt.solve_core(maps[i], m.hot) for i in order}
        out = {"keff": np.array([float(res[i][0]) for i in range(len(maps))]),
               "flux_map": np.stack([res[i][1] for i in range(len(maps))]),
               "power_map": np.stack([res[i][2] for i in range(len(maps))])}
        info.update(n_loadings=len(maps), keys=sorted(out), none_keys=[])
        return out, None, info
    if kind == "problem":
        X = case["X"][::-1] if reverse else case["X"]
        c, s, cv = case["problem"].evaluate(X)
        out = {"c": np.asarray(c), "s": np.asarray(s), "cv": np.asarray(cv)}
        if reverse:
            out = {k: np.ascontiguousarray(v[::-1]) for k, v in out.items()}
        info.update(n_loadings=len(X), keys=sorted(out), none_keys=[])
        return out, None, info
    m = case["model"]
    if "pat" in case:
        pat = case["pat"][::-1] if reverse else case["pat"]
        P = len(pat)
        call = lambda: m.evaluate_patterns(pat)            # noqa: E731
    else:
        t, E0, fresh = case["loading"]
        P = len(t)
        sl = slice(None, None, -1) if reverse else slice(None)
        call = lambda: m.evaluate_loading(t[sl], E0[sl], fresh=fresh[sl])   # noqa: E731
    fx = None
    if fixed is not None:
        fx = {k: (np.asarray(fixed[k])[:, ::-1] if reverse else np.asarray(fixed[k])) for k in ("f", "x", "act")}
    with Tracer(bt, m, P, fixed=fx, shift=shift, reference=reference) as tr:
        r = call()
    tra = tr.trace_arrays(m.n_pos)
    if reverse:
        r = _reverse_rows(r)
        tra = {k: (np.ascontiguousarray(v[:, ::-1]) if v.ndim >= 2 else v) for k, v in tra.items()}
    out, none_keys = {}, []
    for k, v in r.items():
        if k in EXCLUDED_KEYS:
            continue
        if v is None:
            none_keys.append(k)
            continue
        out[k] = np.asarray(v)
    flip = (lambda a: a[::-1]) if reverse else (lambda a: a)     # noqa: E731  back to forward order
    if reference:
        cap_hits, cap_source = flip(tr.cap_hits), "counted (reference solves)"
    elif "n_solve_unconverged" in out:
        cap_hits, cap_source = np.asarray(out["n_solve_unconverged"]).astype(int), "result key n_solve_unconverged"
    elif tr.cap_hits is not None and tr.has_seam:
        cap_hits, cap_source = flip(tr.cap_hits), "seam flags (_last_solve_info['capped'], F-0195)"
    elif tr.cap_hits is not None:
        cap_hits, cap_source = flip(tr.cap_hits), "counted (power_iteration products)"
    else:
        cap_hits, cap_source = None, "not observable (seam solves without _last_solve_info, no n_solve_unconverged)"
    trace = dict(tra)
    if cap_hits is not None:
        trace["cap_hits"] = np.asarray(cap_hits, int)
    if tr.row_iterations is not None:
        trace["row_iterations"] = np.ascontiguousarray(flip(tr.row_iterations))
    info.update(n_loadings=P, keys=sorted(k for k in out if k not in DIAG_KEYS), none_keys=sorted(none_keys),
                ctl={k: m.ctl[k] for k in ("mode", "rank_by", "enabled", "pc", "k_crit", "search_tol_dk",
                                            "ceiling_width", "max_iter")},
                n_groups=int(m.n_groups), cap_source=cap_source, cap_unattributed=int(tr.cap_unattributed),
                max_iterations=tr.max_iterations, n_search_calls=len(tr.calls), has_seam=tr.has_seam,
                seam_solves=tr.seam_solves, seam_row_solves=tr.seam_row_solves,
                seam_unobserved_solves=tr.seam_unobserved, iter_unattributed=int(tr.iter_unattributed),
                shift=float(shift), reference=bool(reference),
                rows=np.asarray(case["rows"]).tolist() if case.get("rows") is not None else None)
    return out, trace, info


def case_rows(arrays, case):
    """Return the loading indices a saved file holds for ``case`` (``aux/<case>/rows``), or None if all."""
    r = arrays.get(f"aux/{case}/rows")
    return None if r is None else np.asarray(r, int)


def rows_from_file(path):
    """Return {case: loading indices} from a ``sensitive`` file (its masks) or a subset ``collect`` file.

    Cases with no listed loading are left out.

    Raises:
        ClassCheckError: if the file has neither masks nor row lists.
    """
    arrays, _ = load_run(path)
    out = {}
    for k, v in arrays.items():
        parts = k.split("/")
        if len(parts) == 3 and parts[0] == "sens" and parts[2] == "mask" and np.any(v):
            sub = arrays.get(f"sens/{parts[1]}/rows")       # masks of a subset run refer to these loadings
            out[parts[1]] = np.flatnonzero(v) if sub is None else np.asarray(sub, int)[np.flatnonzero(v)]
        elif len(parts) == 3 and parts[0] == "aux" and parts[2] == "rows" and np.size(v):
            out[parts[1]] = np.asarray(v, int)
    if not out and not any(k.startswith(("sens/", "aux/")) for k in arrays):
        raise ClassCheckError(f"{path} lists no loadings (neither sens/<case>/mask nor aux/<case>/rows)")
    return out


def _fixed_for(fixed_arrays, name, rows, P, source):
    """Return the fixed-rod trace (f, x, act) of case ``name`` for the evaluated loadings.

    Args:
        fixed_arrays: arrays of the file whose rod positions are used.
        name: case name.
        rows: evaluated loading indices, or None for the whole case of ``P`` loadings.
        P: number of loadings of the evaluated batch.
        source: path of the file (for messages).

    Raises:
        ClassCheckError: if the file has no trace for the case or lacks some evaluated loading.
    """
    if f"trace/{name}/f" not in fixed_arrays:
        raise ClassCheckError(f"{source} has no trace for case {name}")
    fx = {k: np.asarray(fixed_arrays[f"trace/{name}/{k}"]) for k in ("f", "x", "act")}
    have = case_rows(fixed_arrays, name)
    want = np.arange(P) if rows is None else np.asarray(rows, int)
    if have is None:
        if fx["x"].shape[1] <= want.max(initial=-1):
            raise ClassCheckError(f"{source}: case {name} has fewer loadings than evaluated")
        pos = want
    else:
        where = {int(r): i for i, r in enumerate(have)}
        if rows is None or any(int(r) not in where for r in want):
            raise ClassCheckError(f"{source}: case {name} does not hold every evaluated loading")
        pos = np.array([where[int(r)] for r in want], int)
    return {k: v[:, pos] for k, v in fx.items()}


def collect(bt, export, sets=("regression", "adversarial"), reverse=False, fixed_from=None, only=None,
            adversarial=ADVERSARIAL_DEFAULT, rows_from=None, shift=0.0, reference=False, result_only=False):
    """Evaluate every case of ``sets`` and return ``(arrays, meta)`` ready to save.

    Args:
        bt: the model module (imported from ``export``).
        export: the export folder (for the metadata).
        sets, only, adversarial: see ``build_cases``.
        reverse: evaluate every batch in reversed loading order.
        fixed_from: optional path (or ``(arrays, meta)``) of a ``collect`` file: run every "result"
            case at its rod positions (modes A, A2, C2 device). Only "result" cases are evaluated then.
        rows_from: optional path of a ``sensitive`` or subset ``collect`` file, or a dict {case: rows}:
            evaluate only those loadings of each listed case, as one batch per case; other cases
            are skipped. Only "result" cases are evaluated then. The rows are saved as
            ``aux/<case>/rows``.
        shift: k-eff change added to every solve (``Tracer``).
        reference: every solve is the converged reference solve (``Tracer``).
        result_only: evaluate only the "result" cases.

    Returns:
        arrays: {"<case>/<key>", "trace/<case>/<name>", "aux/<case>/<name>", "inputs/<case>/<name>"};
        meta: dict (stored as ``meta/json``).
    """
    fixed_arrays, fixed_meta, fixed_src = None, None, None
    if fixed_from is not None:
        if isinstance(fixed_from, (tuple, list)):
            fixed_arrays, fixed_meta = fixed_from
            fixed_src = fixed_meta.get("path", "<in memory>")
        else:
            fixed_arrays, fixed_meta = load_run(fixed_from)
            fixed_src = os.path.abspath(fixed_from)
    rows_map = None
    if rows_from is not None:
        rows_map = rows_from_file(rows_from) if isinstance(rows_from, str) else \
            {k: np.asarray(v, int) for k, v in rows_from.items() if np.size(v)}
    cases = build_cases(bt, sets, adversarial, only)
    arrays, infos = {}, {}
    for case in cases:
        name = case["name"]
        if (fixed_arrays is not None or rows_map is not None or result_only) and case["kind"] != "result":
            continue
        if rows_map is not None:
            if name not in rows_map:
                continue
            case = subset_case(case, rows_map[name])
        P = len(case["pat"]) if "pat" in case else len(case["loading"][0]) if case["kind"] == "result" else None
        fx = None
        if fixed_arrays is not None:
            fx = _fixed_for(fixed_arrays, name, case.get("rows"), P, fixed_src)
        out, trace, info = evaluate_case(bt, case, reverse=reverse, fixed=fx, shift=shift, reference=reference)
        if case.get("rows") is not None:
            arrays[f"aux/{name}/rows"] = np.asarray(case["rows"], int)
        for k, v in out.items():
            arrays[f"{name}/{k}"] = v
        if trace is not None:
            for k, v in trace.items():
                arrays[f"trace/{name}/{k}"] = v
            m = case["model"]
            arrays[f"aux/{name}/box_limit"] = box_limits(m, out["keff"])
            cf, br = closed_form_limits(m, out["keff"])
            arrays[f"aux/{name}/closed_form"] = cf
            arrays[f"aux/{name}/branch"] = br.astype("U9")
        if "pat" in case:
            arrays[f"inputs/{name}/patterns"] = np.asarray(case["pat"])
        if "labels" in case:
            arrays[f"inputs/{name}/labels"] = np.asarray(case["labels"]).astype("U40")
        infos[name] = info
    # The problem triples must equal c240_base's outputs (same loadings, one batch; 9.11).
    alias = {}
    for pname, mp in PROBLEM_ALIAS.items():
        if f"problem_{pname}/c" in arrays and "c240_base/shortfall" in arrays:
            alias[pname] = all(np.array_equal(arrays[f"problem_{pname}/{o}"], arrays[f"c240_base/{k}"])
                               for o, k in mp.items())
    meta = dict(tool="class_check.py collect", date_utc=datetime.datetime.now(datetime.timezone.utc)
                .isoformat(timespec="seconds"), export=os.path.abspath(export), commit=find_commit(export),
                model_version=getattr(bt, "MODEL_VERSION", None), has_seam=callable(getattr(bt.ToyBWR, "_solve", None)),
                python=platform.python_version(), numpy=np.__version__, platform=platform.platform(),
                blas=blas_info(), batch_order="reversed" if reverse else "forward", sets=list(sets),
                fixed_from=None if fixed_from is None else dict(path=fixed_src,
                                                                 export=fixed_meta.get("export"),
                                                                 date_utc=fixed_meta.get("date_utc")),
                shift=float(shift), reference=bool(reference),
                reference_settings=dict(tol=REF_TOL, cap=REF_CAP, method="plain power iteration") if reference else None,
                cases=infos, problem_alias_equal=alias)
    return arrays, meta


def save_run(path, arrays, meta):
    """Write a ``collect`` result to ``path`` (.npz with a ``meta/json`` entry)."""
    d = os.path.dirname(os.path.abspath(path))
    os.makedirs(d, exist_ok=True)
    np.savez(path, **arrays, **{"meta/json": np.array(json.dumps(meta, default=_json_default, sort_keys=True))})


def load_run(path):
    """Read a ``collect`` file and return ``(arrays dict, meta dict)``.

    Raises:
        ClassCheckError: if the file is missing or has no ``meta/json``.
    """
    if not os.path.isfile(path):
        raise ClassCheckError(f"file not found: {path}")
    with np.load(path, allow_pickle=False) as z:
        arrays = {k: z[k] for k in z.files}
    if "meta/json" not in arrays:
        raise ClassCheckError(f"{path} is not a class_check collect file (no meta/json)")
    meta = json.loads(str(arrays.pop("meta/json")))
    meta.setdefault("path", os.path.abspath(path))
    return arrays, meta


def _trace(arrays, case):
    """Return the trace arrays of ``case`` in a run, as {name: array}."""
    return {k.split("/")[-1]: v for k, v in arrays.items() if k.startswith(f"trace/{case}/")}


def pattern_differs_cols(tr_a, cols_a, tr_b, cols_b):
    """Compare the search step patterns of loadings ``cols_a`` of trace ``tr_a`` with ``cols_b`` of ``tr_b``.

    Returns:
        (n,) bool, True where the pattern (search solves per call, or whether the loading searched)
        differs. With no trace, or a different number of search calls, every loading counts as
        differing.
    """
    cols_a, cols_b = np.asarray(cols_a, int), np.asarray(cols_b, int)
    sa, sb = tr_a.get("steps"), tr_b.get("steps")
    if sa is None or sb is None or sa.shape[0] != sb.shape[0]:
        return np.ones(len(cols_a), bool)
    return (sa[:, cols_a] != sb[:, cols_b]).any(axis=0) | (tr_a["act"][:, cols_a] != tr_b["act"][:, cols_b]).any(axis=0)


# ----------------------------------------------------------------------------------------------
# Sensitive loadings (mode A2, D-0010)
# ----------------------------------------------------------------------------------------------

def sensitivity_from_runs(old, plus, minus, delta=SENS_DELTA, threshold=SENS_U, adversarial=ADVERSARIAL_DEFAULT):
    """Classify every loading of the replaced version's result cases as sensitive or not.

    Args:
        old: ``(arrays, meta)`` of the replaced version (unshifted).
        plus, minus: the same evaluation with every solve shifted by +delta and -delta in k-eff.
        delta: the shift (Delta k).
        threshold: sensitive when the smooth gain exceeds this many class S limits per pcm.
        adversarial: the adversarial set file; its stored v0 hot rodded dominance ratios and hot
            bound beta are copied for the adversarial cases, for comparison only.

    Returns:
        ``(arrays, meta)`` with, per case: ``sens/<case>/mask`` (P,) bool; ``gain_u`` (P,) largest
        primary utilisation per pcm over the signs that did not flip (NaN when both flipped);
        ``gain_rpf`` (fraction of the bundle's value per pcm) and ``gain_keff`` (pcm per pcm) of the
        same signs; ``flip_plus`` and ``flip_minus``; for adversarial cases ``dr_hot_rod`` and
        ``beta_hot``.

    Assumptions: the step pattern of a loading is compared per loading, so a flip elsewhere in the
    batch does not disqualify a loading (it can still move it slightly through the batch-wide
    stopping test of the solve; that is part of what is measured).
    """
    oa, om = old
    pcm = delta / 1e-5
    out, summary = {}, {}
    adv = None
    if adversarial and os.path.isfile(adversarial):
        with np.load(adversarial, allow_pickle=False) as z:
            adv = {k: z[k] for k in z.files if k.endswith(("/v0_dr", "/v0_beta"))}
    for case, info in sorted(om["cases"].items()):
        if info["kind"] != "result":
            continue
        P = info["n_loadings"]
        cols = np.arange(P)
        o_rpf, o_k = oa[f"{case}/rpf_states"], oa[f"{case}/keff"]
        tr_o = _trace(oa, case)
        g_u, g_p, g_k, flips = [], [], [], []
        for run in (plus, minus):
            ra = run[0]
            if f"{case}/keff" not in ra:
                raise ClassCheckError(f"shifted run lacks case {case}")
            flips.append(pattern_differs_cols(tr_o, cols, _trace(ra, case), cols))
            with np.errstate(divide="ignore", invalid="ignore"):
                dp = (np.abs(ra[f"{case}/rpf_states"] - o_rpf) / np.abs(o_rpf)).reshape(P, -1)
            dp = np.nan_to_num(dp, nan=0.0, posinf=0.0).max(axis=1) / pcm
            dk = np.abs(ra[f"{case}/keff"] - o_k).max(axis=1) / delta
            g_p.append(dp)
            g_k.append(dk)
            g_u.append(np.maximum(dp / DP, dk * 1e-5 / DK))
        g_u, g_p, g_k, flips = (np.array(a) for a in (g_u, g_p, g_k, flips))
        ok = ~flips
        gain_u = np.where(ok.any(axis=0), np.where(ok, g_u, -np.inf).max(axis=0), np.nan)
        gain_p = np.where(ok.any(axis=0), np.where(ok, g_p, -np.inf).max(axis=0), np.nan)
        gain_k = np.where(ok.any(axis=0), np.where(ok, g_k, -np.inf).max(axis=0), np.nan)
        mask = np.isnan(gain_u) | (gain_u > threshold)
        out.update({f"sens/{case}/mask": mask, f"sens/{case}/gain_u": gain_u, f"sens/{case}/gain_rpf": gain_p,
                    f"sens/{case}/gain_keff": gain_k, f"sens/{case}/flip_plus": flips[0],
                    f"sens/{case}/flip_minus": flips[1]})
        rec = dict(core=info["core"], n_loadings=P, n_sensitive=int(mask.sum()),
                   n_not_measurable=int(np.isnan(gain_u).sum()), sensitive=np.flatnonzero(mask).tolist(),
                   max_gain_u=_finite(np.nanmax(gain_u)) if np.isfinite(gain_u).any() else None)
        sub = case_rows(oa, case)              # a subset run: masks refer to these loadings of the case
        if sub is not None:
            out[f"sens/{case}/rows"] = sub
            rec["case_rows"] = sub.tolist()
        if adv is not None and case.startswith("adv_") and f"{info['core']}/v0_dr" in adv:
            dr = adv[f"{info['core']}/v0_dr"][:, 1]
            dr = dr if sub is None else dr[sub]
            beta = float(adv[f"{info['core']}/v0_beta"][0])
            out[f"sens/{case}/dr_hot_rod"] = dr
            out[f"sens/{case}/beta_hot"] = np.array(beta)
            above = dr > beta
            rec.update(n_dr_above_beta=int(above.sum()), n_both=int((above & mask).sum()),
                       dr_above_beta_not_sensitive=np.flatnonzero(above & ~mask).tolist())
        summary[case] = rec
    meta = dict(tool="class_check.py sensitive", date_utc=datetime.datetime.now(datetime.timezone.utc)
                .isoformat(timespec="seconds"), export=om.get("export"), commit=om.get("commit"),
                old_path=om.get("path"), delta=delta, threshold_limits_per_pcm=threshold,
                definition=("sensitive: smooth gain (uniform +/-delta k-eff shift on every solve of the replaced "
                            "version, signs that do not flip the loading's step pattern) above threshold class S "
                            "limits per pcm in rpf_states (0.5% each) or ARO keff (20 pcm each); both signs "
                            "flipping counts as sensitive"),
                cases=summary)
    return out, meta


def sensitivity(bt, export, old, sets=("regression", "adversarial"), only=None, adversarial=ADVERSARIAL_DEFAULT,
                delta=SENS_DELTA, threshold=SENS_U):
    """Run the two shifted evaluations of the replaced version and classify its loadings.

    Args:
        bt, export: the replaced version's module and export folder.
        old: its ``(arrays, meta)`` (unshifted ``collect`` of the same sets).
        sets, only, adversarial: see ``build_cases``.
        delta, threshold: see ``sensitivity_from_runs``.

    Returns:
        ``(arrays, meta)`` as ``sensitivity_from_runs``.
    """
    kw = dict(sets=sets, only=only, adversarial=adversarial, result_only=True)
    plus = collect(bt, export, shift=+delta, **kw)
    minus = collect(bt, export, shift=-delta, **kw)
    return sensitivity_from_runs(old, plus, minus, delta, threshold, adversarial)


# ----------------------------------------------------------------------------------------------
# Judging
# ----------------------------------------------------------------------------------------------

def class_s_limit(key, o, info, aux):
    """Return the elementwise class S limit of one output (7.5), or None when it is not judged.

    Args:
        key: result key.
        o: the replaced version's array.
        info: the case info of the replaced version (for ``ctl``).
        aux: {"box_limit": (P,)} of the replaced version.

    ``keff_rod`` is handled by ``keff_rod_limit``. ``rod_x`` is reported, not judged.
    """
    o = np.asarray(o, float)
    if key in ("keff", "k_stuck"):
        return np.full(o.shape, DK)
    if key in ("rpf_boc", "rpf_states", "p_haling", "rpf_max", "pbpr"):
        return DP * np.abs(o)
    if key == "R":
        return np.full(o.shape, 2 * DK)
    if key == "sdm":
        return np.full(o.shape, 3 * DK)
    if key in ("L_efpd", "shortfall"):
        return np.asarray(aux["box_limit"], float)
    if key in ("cost", "n_fresh", "n_lim"):
        return np.zeros(o.shape)
    if key == "rod_x":
        return None
    raise ClassCheckError(f"no class S limit for key {key!r}")


def keff_rod_limit(o, n, kc, tol):
    """7.5 ``keff_rod`` row: |dk| <= 2.0e-4, or both versions within ``search_tol_dk`` of k_crit."""
    both = (np.abs(np.asarray(o) - kc) <= tol) & (np.abs(np.asarray(n) - kc) <= tol)
    return np.where(both, np.inf, DK)


def step_pattern_differs(tr_old, tr_new, P):
    """Return a (P,) bool: True where a loading's search step pattern differs between the two versions."""
    so, sn = tr_old.get("steps"), tr_new.get("steps")
    if so is None or sn is None:
        return np.zeros(P, bool)
    if so.shape != sn.shape:
        return np.ones(P, bool)
    return (so != sn).any(axis=0) | (tr_old["act"] != tr_new["act"]).any(axis=0)


def _per_key_record(case, key, d, r_n, r_s_by_mode, judged_by_mode, has_state):
    """Summarise one (case, key): worst values, worst loading and state, class per mode and per state."""
    rec = dict(case=case, key=key, max_abs_diff=_finite(d.max()) if d.size else 0.0)
    if d.size:
        flat = int(np.argmax(d))
        idx = np.unravel_index(flat, d.shape)
        rec["worst_loading"] = int(idx[0]) if d.ndim >= 1 else None
        rec["worst_state"] = int(idx[1]) if has_state else None
    rec["ratio_N"] = _finite(r_n.max()) if r_n.size else 0.0
    rec["class"] = {}
    rec["ratio_S"] = {}
    rec["per_state"] = {} if has_state else None
    for mode in MODES:
        rs = r_s_by_mode[mode]
        judged = judged_by_mode[mode]
        rmax = float(rs.max()) if rs.size else 0.0
        rec["ratio_S"][mode] = _finite(rmax) if judged else "not judged"
        if rec["ratio_N"] != "inf" and float(r_n.max() if r_n.size else 0.0) <= 1.0:
            cls = "N"
        elif not judged:
            cls = "S (reported, not judged)"
        elif rmax <= 1.0:
            cls = "S"
        else:
            cls = "outside"
        rec["class"][mode] = cls
        if has_state:
            ax = tuple(i for i in range(d.ndim) if i != 1)
            rn_s = r_n.max(axis=ax)
            rs_s = rs.max(axis=ax) if judged else np.zeros_like(rn_s)
            rec["per_state"][mode] = ["N" if a <= 1 else ("S" if (b <= 1 or not judged) else "outside")
                                      for a, b in zip(rn_s, rs_s)]
    return rec


def _limit(key, o, n, ctx):
    """Return the elementwise class S limit of ``key`` for reference values ``o`` and candidate ``n``.

    Args:
        key: result key.
        o, n: reference and candidate arrays (any rows).
        ctx: dict with ``kc``, ``tol`` (search target and tolerance), ``pbpr`` (reference ``pbpr`` of the
            same rows), ``E0`` (reference BOC exposures (rows, n_pos)), ``box`` (box limits of the same
            rows) and ``info`` (case info).

    Returns:
        The limit array, or None when the key is not judged (``rod_x``).
    """
    if key == "keff_rod":
        return keff_rod_limit(o, n, ctx["kc"], ctx["tol"])
    if key == "violations":
        return np.stack([DP * ctx["pbpr"], np.full(len(o), 3 * DK / 0.01)], axis=1)
    if key == "cv":
        return DP * ctx["pbpr"] + 3 * DK / 0.01
    if key in ("E_states", "E_target"):
        E0 = ctx["E0"]
        return DP * np.abs(np.asarray(o) - (E0[:, None, :] if key == "E_states" else E0))
    return class_s_limit(key, o, ctx["info"], {"box_limit": ctx["box"]})


def _rowmax(a, P):
    """Largest value per loading of an array whose first axis is the loading axis (P,)."""
    a = np.asarray(a, float)
    return a.reshape(P, -1).max(axis=1) if a.size else np.zeros(P)


def judge(old, new, new_fixed=None, old_fixed=None, sens=None, ref=None, new_fixed_ref=None, old_fixed_ref=None,
          ref_fixed_ref=None):
    """Judge one candidate run against the replaced version's run, under modes A, B, C, A2 and C2.

    Args:
        old, new: ``(arrays, meta)`` from ``load_run`` (or ``collect``).
        new_fixed: optional ``(arrays, meta)`` of the candidate rerun at the replaced version's rod
            positions (all searches fixed); needed for every case where some loading's step pattern
            differs (modes A, A2, C2).
        old_fixed: optional ``(arrays, meta)`` of the replaced version rerun at its own rod
            positions (the device check of mode A).
        sens: optional ``(arrays, meta)`` of the ``sensitive`` command (mode A2). Without it, A2 is
            incomplete.
        ref: optional ``(arrays, meta)`` of the converged reference (``collect --reference
            --rows-from SENS``) of the sensitive loadings; needed by A2 wherever a loading is sensitive.
        new_fixed_ref: optional ``(arrays, meta)`` of the candidate rerun at the reference's rod
            positions, on the sensitive loadings (``collect --fix-from REF --rows-from REF``); needed
            where the candidate's step pattern differs from the reference's on a sensitive loading.
        old_fixed_ref: the same for the replaced version (to report how far it is from the reference
            where its own step pattern differs from the reference's).
        ref_fixed_ref: optional ``(arrays, meta)`` of the converged reference rerun at its own rod
            positions (``collect --reference --fix-from REF --rows-from REF``): the rerun floor of
            A2 on the sensitive loadings where the candidate is judged at the reference's positions.

    Returns:
        dict with ``records`` (per case and key), ``classN`` (bool), ``classS`` ({mode: bool}),
        ``modeA`` (listed loadings, missing reruns, device check = the rerun floor of A, C2 and of A2
        on loadings that are not sensitive), ``modeA2`` (sensitive loadings, ``rerun_floor`` at the
        reference's positions,
        candidate and replaced version against the reference, incomplete and invalid reasons),
        ``modeC2`` (incomplete reasons), ``outside_loadings`` ({mode: [{case, loadings}]}),
        ``conditions`` and ``exact``.

    Raises:
        ClassCheckError: when the two runs do not hold the same cases, keys or shapes.
    """
    oa, om = old
    na, nm = new
    fa = new_fixed[0] if new_fixed is not None else {}
    ofa = old_fixed[0] if old_fixed is not None else {}
    sa, smeta = sens if sens is not None else (None, None)
    ra, rmeta = ref if ref is not None else ({}, {})
    nfra = new_fixed_ref[0] if new_fixed_ref is not None else {}
    ofra = old_fixed_ref[0] if old_fixed_ref is not None else {}
    rfra = ref_fixed_ref[0] if ref_fixed_ref is not None else {}
    missing = sorted(set(om["cases"]) - set(nm["cases"]))
    if missing:
        raise ClassCheckError(f"the candidate run lacks cases {missing}")
    records, listed, missing_fixed, device, cond = [], [], [], [], dict(cap=[], search=[], cap_unknown=[], cap_source={},
                                                                         seam_solves=0, seam_row_solves=0)
    exact = []
    a2 = dict(sensitive=[], incomplete=[], invalid=[], per_case={}, rerun_floor=[], rerun_floor_missing=[])
    c2 = dict(incomplete=[])
    if sens is None:
        a2["incomplete"].append("sensitive loadings not determined (no sensitive file)")
    outside = {mode: [] for mode in MODES}
    for case, info in sorted(om["cases"].items()):
        ninfo = nm["cases"][case]
        if sorted(info["none_keys"]) != sorted(ninfo["none_keys"]):
            raise ClassCheckError(f"case {case}: None keys differ ({info['none_keys']} vs {ninfo['none_keys']})")
        kind = info["kind"]
        P = info["n_loadings"]
        if kind == "solve_core":
            for key in info["keys"]:
                o, n = oa[f"{case}/{key}"], na[f"{case}/{key}"]
                d = abs_diff(o, n)
                r_n = ratio(d, CEIL_N_SOLVE_CORE[key])
                lim_s = np.full(d.shape, DK) if key == "keff" else DP * np.abs(np.nan_to_num(o))
                r_s = ratio(d, lim_s)
                records.append(_per_key_record(case, key, d, r_n, {mm: r_s for mm in MODES},
                                               {mm: True for mm in MODES}, False))
            continue
        if kind == "problem":
            pname = case[len("problem_"):]
            alias_ok = om.get("problem_alias_equal", {}).get(pname) and nm.get("problem_alias_equal", {}).get(pname)
            for key in info["keys"]:
                o, n = oa[f"{case}/{key}"], na[f"{case}/{key}"]
                d = abs_diff(o, n)
                r_n = ratio(d, CEIL_N_PROBLEM[pname][key])
                if alias_ok:
                    # Identical to c240_base outputs in both runs: class S is judged there.
                    rec = _per_key_record(case, key, d, r_n, {mm: np.zeros_like(d) for mm in MODES},
                                          {mm: True for mm in MODES}, False)
                    rec["note"] = "class S judged through c240_base (outputs identical in both runs)"
                else:
                    base_key = PROBLEM_ALIAS[pname][key]
                    lim = class_s_limit(base_key, o, info,
                                        {"box_limit": oa.get("aux/c240_base/box_limit", np.zeros(P))})
                    if base_key == "cv":
                        lim = DP * np.abs(oa["c240_base/pbpr"]) + 0.06
                    r_s = ratio(d, lim)
                    rec = _per_key_record(case, key, d, r_n, {mm: r_s for mm in MODES},
                                          {mm: True for mm in MODES}, False)
                    rec["note"] = "not identical to c240_base: judged as produced"
                if key == "s" and pname == "BWR-cost":
                    exact.append(dict(case=case, key=key, identical=bool(np.array_equal(o, n))))
                records.append(rec)
            continue
        # -- result cases ---------------------------------------------------------------------
        tr_o, tr_n = _trace(oa, case), _trace(na, case)
        aux = {"box_limit": oa[f"aux/{case}/box_limit"], "closed_form": oa[f"aux/{case}/closed_form"]}
        differs = step_pattern_differs(tr_o, tr_n, P)
        L = np.flatnonzero(differs)
        have_fixed = all(f"{case}/{k}" in fa for k in RODDED_KEYS)
        have_fixed_all = all(f"{case}/{k}" in fa for k in info["keys"])
        if L.size and not have_fixed:
            missing_fixed.append(case)
        if L.size and not have_fixed_all:
            c2["incomplete"].append(f"no fixed-rod rerun for {case}")
        kc, tol = info["ctl"]["k_crit"], info["ctl"]["search_tol_dk"]
        # -- A2: sensitive loadings and their converged reference -------------------------------
        S = np.zeros(0, int)
        if sa is not None:
            mask = sa.get(f"sens/{case}/mask")
            if mask is None:
                a2["incomplete"].append(f"{case} is not in the sensitive file")
            else:
                if len(mask) != P:
                    raise ClassCheckError(f"sensitive file: case {case} has {len(mask)} loadings, not {P}")
                S = np.flatnonzero(mask)
        S_ok, jpos, dref, jfix = np.zeros(0, int), np.zeros(0, int), np.zeros(0, bool), np.zeros(0, int)
        where = {}
        sub = case_rows(oa, case)                 # loading ids of a subset run (positions otherwise)
        ids = (lambda pos: int(pos)) if sub is None else (lambda pos: int(sub[pos]))   # noqa: E731
        if S.size:
            r_rows = case_rows(ra, case) if f"{case}/keff" in ra else None
            where = {} if r_rows is None else {int(r): i for i, r in enumerate(r_rows)}
            S_ok = np.array([s for s in S if ids(s) in where], int)
            if S_ok.size < S.size:
                a2["incomplete"].append(f"no converged reference for {case} loadings "
                                        f"{sorted(set(ids(x) for x in S) - set(ids(x) for x in S_ok))}")
            jpos = np.array([where[ids(s)] for s in S_ok], int)
            tr_r = _trace(ra, case)
            if S_ok.size:
                hits = tr_r.get("cap_hits")
                unattr = rmeta.get("cases", {}).get(case, {}).get("cap_unattributed", 0)
                if (hits is not None and (hits[jpos] > 0).any()) or unattr:
                    a2["invalid"].append(f"the converged reference of {case} reached its cap of {REF_CAP} iterations")
                dref = pattern_differs_cols(tr_n, S_ok, tr_r, jpos)
                f_rows = case_rows(nfra, case) if f"{case}/keff" in nfra else None
                fwhere = {} if f_rows is None else {int(r): i for i, r in enumerate(f_rows)}
                lack = [ids(s) for s, dd in zip(S_ok, dref) if dd and ids(s) not in fwhere]
                if lack:
                    a2["incomplete"].append(f"no candidate rerun at the reference's rod positions for {case} loadings {lack}")
                jfix = np.array([fwhere.get(ids(s), -1) for s in S_ok], int)
        L_ns = np.setdiff1d(L, S_ok)
        if L_ns.size and not have_fixed_all:
            a2["incomplete"].append(f"no fixed-rod rerun for {case}")
        a2["per_case"][case] = dict(n_sensitive=int(S.size), with_reference=int(S_ok.size),
                                    differ_from_reference=int(dref.sum()), differ_from_replaced=int(L.size))

        def views(key):
            """Return {mode: (reference array, candidate array)} for one key of this case."""
            o, n = oa[f"{case}/{key}"], na[f"{case}/{key}"]
            per_row = np.ndim(o) >= 1 and np.shape(o)[0] == P
            v = {"B": (o, n), "C": (o, n), "A": (o, n), "C2": (o, n), "A2": (o, n)}
            if not per_row:
                return v
            if key in RODDED_KEYS and L.size and have_fixed:
                nA = np.array(n, float, copy=True)
                nf = fa[f"{case}/{key}"]
                if key == "violations":
                    nA[L, 0] = nf[L, 0]
                else:
                    nA[L] = nf[L]
                v["A"] = (o, nA)
            if L.size and have_fixed_all:
                nC = np.array(n, copy=True)
                nC[L] = fa[f"{case}/{key}"][L]
                v["C2"] = (o, nC)
            if (L_ns.size and have_fixed_all) or S_ok.size:
                oA, nA = np.array(o, copy=True), np.array(n, copy=True)
                if L_ns.size and have_fixed_all:
                    nA[L_ns] = fa[f"{case}/{key}"][L_ns]
                if S_ok.size:
                    oA[S_ok] = ra[f"{case}/{key}"][jpos]
                    use = dref & (jfix >= 0)
                    if use.any():
                        nA[S_ok[use]] = nfra[f"{case}/{key}"][jfix[use]]
                v["A2"] = (oA, nA)
            return v

        V_pbpr, V_E = views("pbpr"), views("E_states")
        box = {mode: aux["box_limit"] for mode in MODES}
        if S_ok.size:
            b = np.array(aux["box_limit"], float, copy=True)
            b[S_ok] = ra[f"aux/{case}/box_limit"][jpos]
            box["A2"] = b
        ctx = {mode: dict(kc=kc, tol=tol, pbpr=V_pbpr[mode][0], E0=V_E[mode][0][:, 0], box=box[mode], info=info)
               for mode in MODES}
        # both-class conditions: cap hits and search convergence
        cond["cap_source"][case] = ninfo.get("cap_source")
        cond["seam_solves"] += int(ninfo.get("seam_solves") or 0)
        cond["seam_row_solves"] += int(ninfo.get("seam_row_solves") or 0)
        if "cap_hits" in tr_n:
            hits = np.flatnonzero(tr_n["cap_hits"] > 0)
            if hits.size or ninfo.get("cap_unattributed"):
                cond["cap"].append(dict(case=case, loadings=hits.tolist(), unattributed=ninfo.get("cap_unattributed", 0)))
        else:
            cond["cap_unknown"].append(case)
        if "conv" in tr_o and "conv" in tr_n and tr_o["conv"].shape == tr_n["conv"].shape:
            bad = tr_o["conv"] & ~tr_n["conv"]
            if bad.any():
                calls, rows = np.nonzero(bad)
                cond["search"].append(dict(case=case, pairs=[[int(c), int(r)] for c, r in zip(calls, rows)]))
        elif "conv" in tr_n and not tr_n["conv"].all():
            cond["search"].append(dict(case=case, note="search call structure differs; unconverged in candidate"))
        row_out = {mode: np.zeros(P, bool) for mode in MODES}
        key_out = {mode: {} for mode in MODES}       # mode -> key -> loadings outside on that key
        cand_ref = np.zeros(S_ok.size)                 # A2: worst ratio of each sensitive loading to its limit
        cand_ref_key = [""] * S_ok.size
        for key in info["keys"]:
            o, n = oa[f"{case}/{key}"], na[f"{case}/{key}"]
            d = abs_diff(o, n)
            r_n = ratio(d, CEIL_N[key])
            has_state = key in STATE_KEYS and d.ndim >= 2
            per_row = d.ndim >= 1 and d.shape[0] == P
            V = views(key)
            r_s, judged = {}, {}
            for mode in MODES:
                o_m, n_m = V[mode]
                dm = abs_diff(o_m, n_m)
                if mode in C_LIKE and key in RODDED_KEYS:
                    if key == "violations":      # the SDM column is still judged
                        lim = np.stack([np.full(len(o), np.inf), np.full(len(o), 3 * DK / 0.01)], axis=1)
                        r_s[mode], judged[mode] = ratio(dm, lim), True
                    else:
                        r_s[mode], judged[mode] = np.zeros_like(dm), False
                else:
                    lim = _limit(key, o_m, n_m, ctx[mode])
                    if lim is None:
                        r_s[mode], judged[mode] = np.zeros_like(dm), False
                    else:
                        r_s[mode], judged[mode] = ratio(dm, lim), True
                if per_row and judged[mode]:
                    bad = _rowmax((r_s[mode] > 1.0) & (ratio(dm, CEIL_N[key]) > 1.0), P) > 0
                    row_out[mode] |= bad
                    if bad.any():
                        key_out[mode][key] = np.flatnonzero(bad).tolist()
                if mode == "A2" and per_row and judged[mode] and S_ok.size:
                    rm = _rowmax(r_s[mode], P)[S_ok]
                    for i in np.flatnonzero(rm > cand_ref):
                        cand_ref[i], cand_ref_key[i] = rm[i], key
            rec = _per_key_record(case, key, d, r_n, r_s, judged, has_state)
            if key in ("L_efpd", "shortfall") and d.size:
                i = int(np.argmax(ratio(d, aux["box_limit"])))
                rec["box_limit_at_worst"] = dict(loading=i, change=_finite(d[i]), box_limit=_finite(aux["box_limit"][i]),
                                                 closed_form_explanation=_finite(aux["closed_form"][i]),
                                                 branch=str(oa[f"aux/{case}/branch"][i]))
            records.append(rec)
            if key in ("cost", "n_fresh", "n_lim"):
                exact.append(dict(case=case, key=key, identical=bool(np.array_equal(o, n))))
        for mode in MODES:
            if row_out[mode].any():
                outside[mode].append(dict(case=case, loadings=np.flatnonzero(row_out[mode]).tolist(),
                                          keys=key_out[mode]))
        # mode A listing: loadings whose step pattern differs, with the as-produced change
        labels = oa.get(f"inputs/{case}/labels")
        for i in L:
            o_r, n_r = oa[f"{case}/rpf_states"][i], na[f"{case}/rpf_states"][i]
            item = dict(case=case, loading=int(i), label=None if labels is None else str(labels[i]),
                        as_produced=dict(
                            rpf_states_rel=_finite(np.max(np.abs(n_r - o_r) / np.abs(o_r))),
                            keff_rod_pcm=_finite(np.max(np.abs(na[f"{case}/keff_rod"][i] - oa[f"{case}/keff_rod"][i])) / 1e-5),
                            rod_x=_finite(np.max(np.abs(na[f"{case}/rod_x"][i] - oa[f"{case}/rod_x"][i]))),
                            keff_pcm=_finite(np.max(np.abs(na[f"{case}/keff"][i] - oa[f"{case}/keff"][i])) / 1e-5),
                            L_efpd=_finite(abs(na[f"{case}/L_efpd"][i] - oa[f"{case}/L_efpd"][i]))),
                        calls_differing=np.flatnonzero((tr_o["steps"][:, i] != tr_n["steps"][:, i]) if
                                                       tr_o["steps"].shape == tr_n["steps"].shape else
                                                       np.ones(1, bool)).tolist())
            if have_fixed:
                item["at_fixed_rods_rpf_states_rel"] = _finite(np.max(np.abs(fa[f"{case}/rpf_states"][i] - o_r) / np.abs(o_r)))
            if have_fixed_all:
                item["at_fixed_rods_keff_pcm"] = _finite(np.max(np.abs(fa[f"{case}/keff"][i] - oa[f"{case}/keff"][i])) / 1e-5)
                item["at_fixed_rods_L_efpd"] = _finite(abs(fa[f"{case}/L_efpd"][i] - oa[f"{case}/L_efpd"][i]))
            listed.append(item)
        # mode A2 listing: sensitive loadings, the candidate and the replaced version against the reference
        if S_ok.size:
            v0_ref = _against_reference(case, info, oa, ra, ofra, tr_o, _trace(ra, case), S_ok, jpos, kc, tol,
                                        [ids(s) for s in S_ok])
            for i, s in enumerate(S_ok):
                g = sa.get(f"sens/{case}/gain_u")
                a2["sensitive"].append(dict(
                    case=case, loading=ids(s), label=None if labels is None else str(labels[s]),
                    gain_limits_per_pcm=None if g is None else _finite(g[s]),
                    candidate_pattern_differs_from_reference=bool(dref[i]),
                    candidate_vs_reference=dict(worst_ratio=_finite(cand_ref[i]), worst_key=cand_ref_key[i] or None),
                    replaced_vs_reference=v0_ref[i]))
        if L.size and all(f"{case}/{k}" in ofa for k in RODDED_KEYS):
            device.append(dict(case=case, loadings=L.tolist(), used_by=["A", "C2"] + (["A2"] if L_ns.size else []),
                               largest_fraction_of_limit=_rerun_floor(
                                   {k: oa[f"{case}/{k}"][L] for k in FLOOR_KEYS if f"{case}/{k}" in oa},
                                   {k: ofa[f"{case}/{k}"][L] for k in FLOOR_KEYS if f"{case}/{k}" in ofa},
                                   aux["box_limit"][L])))
        elif L.size:
            device.append(dict(case=case, loadings=L.tolist(), used_by=["A", "C2"] + (["A2"] if L_ns.size else []),
                               largest_fraction_of_limit=None, note="no rerun of the replaced version (no --old-fixed)"))
        # A2's rerun floor where the candidate is judged at the converged reference's positions
        use_ref = S_ok[dref & (jfix >= 0)] if S_ok.size else np.zeros(0, int)
        if use_ref.size:
            r_rows = case_rows(rfra, case) if f"{case}/keff" in rfra else None
            rwhere = {} if r_rows is None else {int(r): i for i, r in enumerate(r_rows)}
            have = [s for s in use_ref if ids(s) in rwhere]
            if len(have) < use_ref.size:
                a2["rerun_floor_missing"].append(dict(case=case, loadings=[ids(s) for s in use_ref if ids(s) not in rwhere]))
            if have:
                jp = np.array([where[ids(s)] for s in have], int)       # positions in the reference run
                jr = np.array([rwhere[ids(s)] for s in have], int)      # positions in its own-position rerun
                a2["rerun_floor"].append(dict(
                    case=case, loadings=[ids(s) for s in have],
                    largest_fraction_of_limit=_rerun_floor(
                        {k: ra[f"{case}/{k}"][jp] for k in FLOOR_KEYS if f"{case}/{k}" in ra},
                        {k: rfra[f"{case}/{k}"][jr] for k in FLOOR_KEYS if f"{case}/{k}" in rfra},
                        ra[f"aux/{case}/box_limit"][jp])))
    classN = all(r["class"]["B"] == "N" for r in records)
    classS = {mode: all(r["class"][mode] != "outside" for r in records) for mode in MODES}
    return dict(records=records, classN=classN, classS=classS,
                modeA=dict(listed=listed, cases_missing_fixed_rerun=missing_fixed, device_check=device),
                modeA2=a2, modeC2=c2, outside_loadings=outside, conditions=cond, exact=exact)


#: Outputs whose rerun floor is reported: the rodded outputs that every rerun mode takes from the rerun,
#: and the ARO k-eff and cycle length that A2 and C2 also take from it.
FLOOR_KEYS = ("rpf_states", "pbpr", "E_states", "E_target", "keff", "L_efpd")


def _rerun_floor(base, rerun, box):
    """Largest fraction of its class S limit by which a fixed-rod rerun moves each output of a version.

    Args:
        base: {key: array} of the version as produced, on the listed loadings (rows first).
        rerun: {key: array} of the same version rerun at its own rod positions, same loadings.
        box: (n,) box limits of the same loadings (for ``L_efpd``).

    Returns:
        {key: largest |rerun - base| / limit} for each key of ``FLOOR_KEYS`` present in both.
    """
    out = {}
    for key in FLOOR_KEYS:
        if key not in base or key not in rerun:
            continue
        o = np.asarray(base[key], float)
        dd = abs_diff(o, rerun[key])
        if key in ("E_states", "E_target"):
            E0 = np.asarray(base["E_states"], float)[:, 0]
            lim = DP * np.abs(o - (E0[:, None, :] if key == "E_states" else E0))
        elif key == "keff":
            lim = np.full(o.shape, DK)
        elif key == "L_efpd":
            lim = np.asarray(box, float)
        else:
            lim = DP * np.abs(o)
        out[key] = _finite(ratio(dd, lim).max()) if dd.size else 0.0
    return out


def _against_reference(case, info, oa, ra, ofra, tr_o, tr_r, S, jpos, kc, tol, S_ids):
    """How far the replaced version is from the converged reference on the sensitive loadings ``S``.

    ``S`` are positions in the replaced version's run, ``S_ids`` the same loadings' ids in the case
    (they differ for a subset run), ``jpos`` their positions in the reference run.

    The replaced version is taken as produced where its step pattern equals the reference's, else
    from its rerun at the reference's rod positions (``ofra``) when there is one.

    Returns:
        list (one dict per loading of ``S``): ``worst_ratio`` and ``worst_key`` over every judged
        output under the strict class S limits (as mode B), ``keff_pcm``, ``rpf_states_rel``,
        ``L_efpd`` (EFPD), ``pattern_differs`` and ``at`` ("as produced", "reference rod positions"
        or "as produced (no rerun at the reference's rod positions)").
    """
    differs = pattern_differs_cols(tr_o, S, tr_r, jpos)
    f_rows = case_rows(ofra, case) if f"{case}/keff" in ofra else None
    fwhere = {} if f_rows is None else {int(r): i for i, r in enumerate(f_rows)}
    n = len(S)

    def v0(key):
        a = np.array(oa[f"{case}/{key}"][S], copy=True)
        for i, s in enumerate(S_ids):
            if differs[i] and s in fwhere:
                a[i] = ofra[f"{case}/{key}"][fwhere[s]]
        return a

    ref = {k: (ra[f"{case}/{k}"][jpos] if np.ndim(ra[f"{case}/{k}"]) else ra[f"{case}/{k}"]) for k in info["keys"]}
    ctx = dict(kc=kc, tol=tol, pbpr=ref["pbpr"], E0=ref["E_states"][:, 0], box=ra[f"aux/{case}/box_limit"][jpos],
               info=info)
    worst, wkey = np.zeros(n), [""] * n
    for key in info["keys"]:
        o = ref[key]
        if np.ndim(o) == 0 or len(o) != n:
            continue
        x = v0(key)
        lim = _limit(key, o, x, ctx)
        if lim is None:
            continue
        r = _rowmax(ratio(abs_diff(o, x), lim), n)
        for i in np.flatnonzero(r > worst):
            worst[i], wkey[i] = r[i], key
    k0, p0, l0 = v0("keff"), v0("rpf_states"), v0("L_efpd")
    out = []
    for i, s in enumerate(S_ids):
        at = "as produced" if not differs[i] else (
            "reference rod positions" if s in fwhere else "as produced (no rerun at the reference's rod positions)")
        out.append(dict(worst_ratio=_finite(worst[i]), worst_key=wkey[i] or None,
                        keff_pcm=_finite(np.abs(k0[i] - ref["keff"][i]).max() / 1e-5),
                        rpf_states_rel=_finite((np.abs(p0[i] - ref["rpf_states"][i]) / np.abs(ref["rpf_states"][i])).max()),
                        L_efpd=_finite(abs(l0[i] - ref["L_efpd"][i])), pattern_differs=bool(differs[i]), at=at))
    return out


def rank_agreement(old, new):
    """Kendall tau and top-10% overlap of the BWR-cost and BWR-margin orderings, per result case.

    The ordering is lexicographic on cv, then c (the shortfall), then s, then the loading index
    (7.7). Returns a list of dicts; ``flag`` is True when tau < 0.99 or the overlap < 90%.
    """
    oa, om = old
    na, _ = new
    out = []
    for case, info in sorted(om["cases"].items()):
        if info["kind"] != "result" or info["n_loadings"] < 10:
            continue
        for pname, skey in (("BWR-cost", "cost"), ("BWR-margin", "pbpr")):
            def order(a):
                return np.lexsort((np.arange(len(a[f"{case}/cv"])), a[f"{case}/{skey}"], a[f"{case}/shortfall"],
                                   a[f"{case}/cv"]))
            po = np.empty(info["n_loadings"], int)
            pn = np.empty(info["n_loadings"], int)
            po[order(oa)] = np.arange(len(po))
            pn[order(na)] = np.arange(len(pn))
            n = len(po)
            so = np.sign(po[:, None] - po[None, :])
            sn = np.sign(pn[:, None] - pn[None, :])
            tau = float((so * sn).sum() / (n * (n - 1)))
            k = max(1, math.ceil(0.1 * n))
            overlap = len(set(np.argsort(po)[:k]) & set(np.argsort(pn)[:k])) / k
            out.append(dict(case=case, problem=pname, n=n, kendall_tau=tau, top10_overlap=overlap, top_k=k,
                            flag=bool(tau < TAU_MIN or overlap < OVERLAP_MIN)))
    return out


def _run_kind_ok(meta, threads=None, reverse=None):
    """Return True when a run's metadata shows the thread count and batch order asked for."""
    if threads is not None:
        b = meta.get("blas", {})
        n = b.get("openblas_threads")
        if n is None:
            n = int(b.get("OPENBLAS_NUM_THREADS") or b.get("OMP_NUM_THREADS") or 0)
        if int(n) != threads:
            return False
    if reverse is not None and (meta.get("batch_order") == "reversed") != reverse:
        return False
    return True


def final_verdict(verdicts):
    """The final class verdict of SPEC-TECH-001 v6.1 7.5: final only when all five modes give it.

    Args:
        verdicts: {mode: verdict string} for every mode of ``MODES``.

    Returns:
        dict with ``final`` (True/False), ``verdict`` ("N", "S" or "outside" when final; otherwise a
        sentence saying why not) and ``by_mode`` (the short verdict per mode). A verdict that is
        incomplete or invalid in any mode is never final.
    """
    short = {m: verdicts[m].split(" (")[0] for m in MODES}
    flawed = [m for m in MODES if "incomplete" in verdicts[m] or verdicts[m].startswith("invalid")]
    if flawed:
        return dict(final=False, by_mode=short,
                    verdict="not final: incomplete or invalid under mode(s) " + ", ".join(flawed))
    if len(set(short.values())) == 1:
        return dict(final=True, by_mode=short, verdict=short[MODES[0]])
    groups = {}
    for m in MODES:
        groups.setdefault(short[m], []).append(m)
    return dict(final=False, by_mode=short,
                verdict="not final: depends on the mode (" + "; ".join(f"{v} under {', '.join(ms)}" for v, ms in groups.items())
                        + "); not adopted until Pete chooses the rule (7.5)")


def report(old, new, new_fixed=None, old_fixed=None, float32=False, new_threads4=None, new_reversed=None,
           v13=None, verdict_mode=None, sens=None, ref=None, new_fixed_ref=None, old_fixed_ref=None,
           ref_fixed_ref=None):
    """Make the full class-check report (a dict) for one candidate.

    Args:
        old, new, new_fixed, old_fixed, sens, ref, new_fixed_ref, old_fixed_ref, ref_fixed_ref: see ``judge``.
        float32: the candidate computes part of a solve in float32 (7.5 single-precision rule).
        new_threads4, new_reversed: ``(arrays, meta)`` of the candidate at four BLAS threads, and in
            reversed batch order (both at one thread unless stated); needed for class N of a float32
            candidate.
        v13: optional V-13 result dict (``v13_check``); reported apart, never changes the verdict.
        verdict_mode: one of ``MODES`` or None; a mode to print as the headline beside the final
            verdict (7.5 v6.1 makes no mode the rule; the final verdict needs all five).

    Returns:
        The report dict (see ``write_report`` for the Markdown form).
    """
    j = judge(old, new, new_fixed, old_fixed, sens, ref, new_fixed_ref, old_fixed_ref, ref_fixed_ref)
    cond = j["conditions"]
    reasons = []
    if cond["cap"]:
        reasons.append("cap hits in the candidate's solves")
    if cond["search"]:
        reasons.append("rod searches that did not converge where the replaced version's did")
    if not all(e["identical"] for e in j["exact"]):
        reasons.append("counts or costs not identical")
    incomplete = []
    if cond["cap_unknown"]:
        incomplete.append("cap hits not observable for cases " + ", ".join(cond["cap_unknown"]))
    f32 = None
    classN = j["classN"]
    if float32:
        f32 = dict(threads1=classN)
        for label, run, kw in (("threads4", new_threads4, dict(threads=4)),
                               ("reversed", new_reversed, dict(reverse=True))):
            if run is None or not _run_kind_ok(run[1], **kw):
                f32[label] = "missing" if run is None else "run is not what it claims (threads / order)"
            else:
                f32[label] = judge(old, run)["classN"]
        f32["classN_shown"] = all(v is True for v in f32.values())
        if not f32["classN_shown"]:
            classN = False
    verdicts = {}
    for mode in MODES:
        if reasons:
            v = "outside"
        elif classN:
            v = "N"
        elif j["classS"][mode]:
            v = "S"
        else:
            v = "outside"
        if mode == "A" and j["modeA"]["cases_missing_fixed_rerun"]:
            v += " (incomplete: no fixed-rod rerun for " + ", ".join(j["modeA"]["cases_missing_fixed_rerun"]) + ")"
        if mode == "A2" and v != "N" and j["modeA2"]["invalid"]:
            v = "invalid (" + "; ".join(j["modeA2"]["invalid"]) + ")"     # F-0167: a capped reference proves nothing
        elif mode == "A2" and j["modeA2"]["incomplete"]:
            v += " (incomplete: " + "; ".join(j["modeA2"]["incomplete"]) + ")"
        if mode == "C2" and j["modeC2"]["incomplete"]:
            v += " (incomplete: " + "; ".join(j["modeC2"]["incomplete"]) + ")"
        verdicts[mode] = v
    fin = final_verdict(verdicts)
    ranks = rank_agreement(old, new)
    rank_flags = {mode: [r for r in ranks if r["flag"]] if verdicts[mode].startswith("S") else []
                  for mode in MODES}
    om, nm = old[1], new[1]
    return dict(
        tool="class_check.py v3", spec="SPEC-TECH-001 v6.1 7.4, 7.5 (five modes; a class S verdict is final only "
                                        "when all five give it), 6.4 V-13",
        date_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        replaced=dict(export=om.get("export"), commit=om.get("commit"), model_version=om.get("model_version")),
        candidate=dict(export=nm.get("export"), commit=nm.get("commit"), model_version=nm.get("model_version"),
                       float32=float32),
        verdicts=verdicts, final=fin,
        headline=dict(mode=verdict_mode, verdict=verdicts[verdict_mode] if verdict_mode else fin["verdict"]),
        not_admissible_reasons=reasons, incomplete=incomplete,
        classN=classN, classS=j["classS"], float32_rule=f32,
        conditions=cond, counts_and_costs=j["exact"],
        modeA=j["modeA"], modeA2=j["modeA2"], modeC2=j["modeC2"], outside_loadings=j["outside_loadings"],
        sensitive_rule=None if sens is None else dict(definition=sens[1].get("definition"), delta=sens[1].get("delta"),
                                                      threshold_limits_per_pcm=sens[1].get("threshold_limits_per_pcm"),
                                                      per_case=sens[1].get("cases")),
        rank_agreement=ranks, rank_flags=rank_flags,
        v13=v13, records=j["records"],
        notes=["7.5 v6.1: the class S limits are confirmed; Decision 3 was withdrawn (D-0011). A class S verdict is "
               "final only when all five modes give it; otherwise the method is not adopted until Pete chooses the rule.",
               "Not checked here: CALC-012 rule R2, the existing tests, determinism.",
               "The V-13 result is reported apart and never changes the class verdict."])


def write_report(rep, out_dir):
    """Write ``class_check_report.json`` and a Markdown summary ``class_check_report.md`` to ``out_dir``.

    Returns:
        (json path, md path).
    """
    os.makedirs(out_dir, exist_ok=True)
    jp = os.path.join(out_dir, "class_check_report.json")
    with open(jp, "w", encoding="utf-8") as f:
        json.dump(rep, f, indent=1, default=_json_default)
        f.write("\n")
    lines = ["# Class check report", "",
             f"- Replaced version: `{rep['replaced']['export']}` (commit {rep['replaced']['commit']}, "
             f"MODEL_VERSION {rep['replaced']['model_version']})",
             f"- Candidate: `{rep['candidate']['export']}` (commit {rep['candidate']['commit']}, "
             f"MODEL_VERSION {rep['candidate']['model_version']}, float32: {rep['candidate']['float32']})",
             f"- **Final verdict (7.5 v6.1, all five modes): {rep['final']['verdict']}**",
             f"- Headline: {rep['headline']['verdict']}" + (f" (mode {rep['headline']['mode']})" if rep['headline']['mode'] else ""),
             "", "## Verdict under each mode of the rodded-output rule (SPEC-TECH-001 v6.1 7.5)", "",
             "| Mode | Verdict |", "|---|---|"]
    desc = {"A": "A: rodded outputs from the fixed-rod rerun at the replaced version's positions where the step "
                 "pattern differs; every other output as produced; all judged",
            "B": "B: every output as produced; all judged (strict 0.5% on every bundle power)",
            "C": "C: every output as produced; rodded outputs reported, not judged (ARO and Haling powers judged)",
            "A2": "A2: every output from the fixed-rod rerun where the step pattern differs from the reference's; "
                  "reference = the replaced version, or the converged reference on a sensitive loading; all judged",
            "C2": "C2: every output from the fixed-rod rerun at the replaced version's positions where the step "
                  "pattern differs; no sensitive-loading rule; judged as C"}
    for mode in MODES:
        lines.append(f"| {desc[mode]} | {rep['verdicts'][mode]} |")
    lines += ["", f"Class N: {rep['classN']}. Not admissible because: {rep['not_admissible_reasons'] or 'nothing'}. "
              f"Incomplete: {rep['incomplete'] or 'no'}.", ""]
    if rep["float32_rule"]:
        lines += [f"Float32 rule (7.5): {rep['float32_rule']}", ""]
    lines += ["## Loadings whose search step pattern differs (mode A list)", ""]
    if rep["modeA"]["listed"]:
        lines += ["| Case | Loading | Label | rpf_states as produced (rel.) | at fixed rods (rel.) | keff_rod (pcm) | rod_x | keff (pcm) | L_efpd (EFPD) |",
                  "|---|---|---|---|---|---|---|---|---|"]
        for it in rep["modeA"]["listed"]:
            a = it["as_produced"]
            lines.append(f"| {it['case']} | {it['loading']} | {it['label'] or ''} | {a['rpf_states_rel']:.4g} | "
                         f"{it.get('at_fixed_rods_rpf_states_rel', 'n/a')} | {a['keff_rod_pcm']:.3g} | {a['rod_x']:.3g} | "
                         f"{a['keff_pcm']:.3g} | {a['L_efpd']:.3g} |")
    else:
        lines.append("None.")
    lines += ["", "## Rerun floor (device check), beside every mode that uses a fixed-rod rerun (7.5)", ""]
    floors = [("replaced version at its own rod positions", x) for x in rep["modeA"]["device_check"]]
    floors += [("converged reference at its own rod positions (A2)", dict(x, used_by=["A2"]))
               for x in (rep.get("modeA2") or {}).get("rerun_floor", [])]
    if floors:
        lines += ["| Rerun | Case | Loadings | Used by | Largest fraction of the class S limit |", "|---|---|---|---|---|"]
        for what, x in floors:
            lines.append(f"| {what} | {x['case']} | {x['loadings']} | {', '.join(x.get('used_by', []))} | "
                         f"{x.get('largest_fraction_of_limit') or x.get('note')} |")
    else:
        lines.append("No mode judged any value from a rerun (no step pattern differs), so there is no floor to report.")
    if (rep.get("modeA2") or {}).get("rerun_floor_missing"):
        lines += ["", f"A2 rerun floor missing (no --ref-fixed-ref) for: {rep['modeA2']['rerun_floor_missing']}"]
    lines += ["", "## Sensitive loadings against the converged reference (mode A2)", ""]
    if rep.get("sensitive_rule"):
        lines += [f"Definition: {rep['sensitive_rule']['definition']} (delta {rep['sensitive_rule']['delta']}, "
                  f"threshold {rep['sensitive_rule']['threshold_limits_per_pcm']} limits per pcm).", ""]
    a2 = rep.get("modeA2") or {}
    if a2.get("sensitive"):
        lines += ["| Case | Loading | Label | gain (limits/pcm) | candidate vs reference (worst ratio, key) | "
                  "pattern differs from reference | replaced vs reference (worst ratio, key) | replaced: keff (pcm), "
                  "rpf_states (rel.), L_efpd (EFPD) |", "|---|---|---|---|---|---|---|---|"]
        for it in a2["sensitive"]:
            c, v = it["candidate_vs_reference"], it["replaced_vs_reference"]
            lines.append(f"| {it['case']} | {it['loading']} | {it['label'] or ''} | {it['gain_limits_per_pcm']} | "
                         f"{c['worst_ratio']:.3g}, {c['worst_key']} | {it['candidate_pattern_differs_from_reference']} | "
                         f"{v['worst_ratio']:.3g}, {v['worst_key']} | {v['keff_pcm']:.3g}, {v['rpf_states_rel']:.3g}, "
                         f"{v['L_efpd']:.3g} ({v['at']}) |")
    else:
        lines.append("None." if rep.get("sensitive_rule") else "Not determined (no sensitive file).")
    if a2.get("incomplete") or a2.get("invalid"):
        lines += ["", f"A2 incomplete: {a2.get('incomplete') or 'no'}; invalid: {a2.get('invalid') or 'no'}"]
    lines += ["", "## Loadings outside class S, per mode", ""]
    for mode in MODES:
        lst = rep.get("outside_loadings", {}).get(mode) or []
        lines.append(f"- {mode}: " + ("; ".join(f"{x['case']} {x['loadings']}" for x in lst) if lst else "none"))
    lines += ["", "## Worst output per case and key", "",
              "| Case | Key | max abs diff | /N ceiling | /S limit (" + ", ".join(MODES) + ") | class ("
              + ", ".join(MODES) + ") | worst loading, state |",
              "|---|---|---|---|---|---|---|"]
    for r in rep["records"]:
        rs = ", ".join(str(r["ratio_S"][m] if isinstance(r["ratio_S"][m], str) else f"{r['ratio_S'][m]:.3g}") for m in MODES)
        cl = ", ".join(r["class"][m] for m in MODES)
        rn = r["ratio_N"] if isinstance(r["ratio_N"], str) else f"{r['ratio_N']:.3g}"
        md = r["max_abs_diff"] if isinstance(r["max_abs_diff"], str) else f"{r['max_abs_diff']:.3g}"
        lines.append(f"| {r['case']} | {r['key']} | {md} | {rn} | {rs} | {cl} | {r.get('worst_loading')}, {r.get('worst_state')} |")
    lines += ["", "## Conditions for both classes", "",
              f"- Cap hits: {rep['conditions']['cap'] or 'none'}; not observable: {rep['conditions']['cap_unknown'] or 'none'}; "
              f"source: {rep['conditions'].get('cap_source') or 'n/a'}",
              f"- Searches unconverged where the replaced version converged: {rep['conditions']['search'] or 'none'}",
              f"- Counts and costs identical: {all(e['identical'] for e in rep['counts_and_costs'])}",
              "", "## Rank agreement (7.5, 7.7)", "", "| Case | Problem | n | Kendall tau | top-10% overlap | flag |", "|---|---|---|---|---|---|"]
    for r in rep["rank_agreement"]:
        lines.append(f"| {r['case']} | {r['problem']} | {r['n']} | {r['kendall_tau']:.4f} | {r['top10_overlap']:.2f} | {r['flag']} |")
    if rep["v13"] is not None:
        lines += ["", "## V-13 on the adversarial set (reported apart; Decision 1)", "",
                  "| Core | Solve type | maps | pass | worst dk | worst max dphi | cap hits |", "|---|---|---|---|---|---|---|"]
        for r in rep["v13"]["results"]:
            lines.append(f"| {r['core']} | {r['solve_type']} | {r['n_maps']} | {r['pass']} | {r['worst_dk']:.3g} | "
                         f"{r['worst_dphi']:.3g} | {r['cap_hits']} |")
    lines += ["", "## Notes", ""] + [f"- {n}" for n in rep["notes"]]
    mp = os.path.join(out_dir, "class_check_report.md")
    with open(mp, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return jp, mp


# ----------------------------------------------------------------------------------------------
# V-13 on the adversarial set (6.4 V-13 (a) as Decision 1 option A would apply it)
# ----------------------------------------------------------------------------------------------

def v13_maps(bt, m, pat):
    """Return {solve type: (which, maps (N, n_pos))} for the state-0 solves of patterns ``pat``.

    Solve types (6.6): ``hot_aro`` (BOC hot unrodded k-inf), ``hot_rod`` (after the state-0
    critical search of the model under test, as one batch), ``cold`` (both stuck-cell maps of the
    SDM evaluation, stacked).
    """
    t, E0 = m.cand_type[pat], m.cand_E0[pat]
    kin = m.kinf_hot(t, E0)
    has_seam = callable(getattr(type(m), "_solve", None))
    if has_seam:
        k_aro, phi = m._solve("hot", kin, phi0=None, tol=GA_TOL)
    else:
        k_aro, phi = bt.power_iteration(m.Ainv_hot, kin, phi0=None, tol=GA_TOL, beta=m.beta_hot)
    if m.ctl["enabled"]:
        p_hal = m.haling_shape(t, E0) if m.ctl.get("rank_by", "haling") == "haling" else None
        _, _, _, f = m.critical_search(kin, phi, k_aro, np.full(len(kin), m.ctl["x_guess"]), None, p_hal)
        krod = kin - m.ctl["rod_worth_hot_dk_inf"] * f
    else:
        krod = kin
    kc = m.kinf_cold(t, E0)
    rodded = kc - m.lim["rod_worth_dk_inf"]
    top = np.argsort(-((kc * m.importance) @ m.cell_onehot), axis=1)[:, :2]
    cold = np.concatenate([np.where(m.cell[None, :] == top[:, j:j + 1], kc, rodded) for j in range(2)])
    return {"hot_aro": ("hot", kin), "hot_rod": ("hot", krod), "cold": ("cold", cold)}


def default_ga_solve(bt, m):
    """Return ``solve(which, kin (1, n)) -> (k (1,), phi (1, n), cap_hit or None)`` at GA settings.

    With a seam: ``m._solve(which, kin, None, tol=1e-6)``; the cap hit is the method's own flag,
    ``m._last_solve_info["capped"]`` (any row), cleared before the solve (F-0195). It is None (not
    observable) when the method sets no flags (``cheb-v0``). Without a seam:
    ``power_iteration(Ainv, kin, tol=1e-6, beta=beta)``, flat start, with the exact cap count of
    ``CountingArray``.
    """
    if callable(getattr(type(m), "_solve", None)):
        def solve(which, kin):
            m._last_solve_info = None              # never read a stale flag from an earlier solve
            k, phi = m._solve(which, kin, phi0=None, tol=GA_TOL)
            info = getattr(m, "_last_solve_info", None)
            cap = None if info is None or "capped" not in info else bool(np.asarray(info["capped"]).any())
            return k, phi, cap
        return solve

    def solve(which, kin):
        Ainv, beta = (m.Ainv_hot, m.beta_hot) if which == "hot" else (m.Ainv_cold, m.beta_cold)
        CountingArray.count = 0
        k, phi = bt.power_iteration(np.asarray(Ainv).view(CountingArray), kin, tol=GA_TOL, beta=beta)
        return k, phi, (CountingArray.count - 1) >= 5000
    return solve


def plain_reference(bt, Ainv, maps, max_iter=1_000_000):
    """Plain power iteration at tol 1e-12 on all maps as one batch (the V-13 reference).

    The batch-wide stopping test only makes every row at least as converged as alone. Returns
    (k (N,), phi (N, n), iterations, cap hit).
    """
    CountingArray.count = 0
    k, phi = bt.power_iteration(np.asarray(Ainv).view(CountingArray), maps, tol=REF_TOL, max_iter=max_iter)
    iters = CountingArray.count - 1
    return k, phi, iters, iters >= max_iter


def v13_check(bt, export, adversarial=ADVERSARIAL_DEFAULT, cores=("c240", "c560", "c764"), ga_solve=None,
              loadings=None):
    """Run the optional V-13 check of one model version on the adversarial set.

    Each GA-setting solve (alone, flat start) is compared with a plain tol 1e-12 solve of the same
    map: |dk| <= 1e-6, max |dphi| <= 1e-4 (phi mean 1), no cap hit. Reported per core and solve type.

    Args:
        bt: the model module of the version under test.
        export: its export folder (metadata only).
        adversarial: the adversarial set file.
        cores: core labels to check.
        ga_solve: optional factory ``ga_solve(bt, m)`` returning the GA-setting solve (tests use it to
            plant a miss); default ``default_ga_solve``.
        loadings: optional index array to check a subset of each core's loadings (tests).

    Returns:
        dict with ``results`` (list per core and solve type) and ``pass`` (bool).
    """
    paths = core_paths(bt)
    factory = ga_solve or default_ga_solve
    results = []
    with np.load(adversarial, allow_pickle=False) as z:
        for core in cores:
            m = bt.ToyBWR(paths[core])
            pat = z[f"{core}/patterns"].astype(int)
            if loadings is not None:
                pat = pat[loadings]
            solve = factory(bt, m)
            for stype, (which, maps) in v13_maps(bt, m, pat).items():
                Ainv = m.Ainv_hot if which == "hot" else m.Ainv_cold
                k_ref, phi_ref, ref_iters, ref_cap = plain_reference(bt, Ainv, maps)
                dk, dphi, caps, unknown = [], [], 0, 0
                for i in range(len(maps)):
                    k, phi, cap = solve(which, maps[i:i + 1])
                    dk.append(abs(float(k[0]) - float(k_ref[i])))
                    dphi.append(float(np.max(np.abs(phi[0] - phi_ref[i]))))
                    if cap is None:
                        unknown += 1
                    elif cap:
                        caps += 1
                dk, dphi = np.array(dk), np.array(dphi)
                ok = bool((dk <= V13_DK).all() and (dphi <= V13_DPHI).all() and caps == 0 and not ref_cap)
                results.append(dict(core=core, solve_type=stype, n_maps=len(maps), pass_=ok, worst_dk=float(dk.max()),
                                    worst_dphi=float(dphi.max()), worst_map=int(np.argmax(np.maximum(dk / V13_DK, dphi / V13_DPHI))),
                                    n_fail=int(((dk > V13_DK) | (dphi > V13_DPHI)).sum()), cap_hits=caps,
                                    cap_not_observable=unknown, reference_iterations=ref_iters, reference_cap_hit=bool(ref_cap)))
    for r in results:
        r["pass"] = r.pop("pass_")
    return dict(tool="class_check.py v13", export=os.path.abspath(export), commit=find_commit(export),
                thresholds=dict(dk=V13_DK, dphi=V13_DPHI, ga_tol=GA_TOL, reference_tol=REF_TOL),
                results=results, **{"pass": all(r["pass"] for r in results)})


# ----------------------------------------------------------------------------------------------
# Command line
# ----------------------------------------------------------------------------------------------

def _sub(args, threads=1):
    """Run this script with ``args`` in a fresh process (one export per process)."""
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        env[v] = str(threads)
    p = subprocess.run([sys.executable, os.path.abspath(__file__), *args, "--threads", str(threads)], env=env,
                       capture_output=True, text=True)
    if p.returncode != 0:
        raise ClassCheckError(f"{' '.join(args[:1])} failed: {p.stderr.strip()}")
    return p.stdout


def cases_needing_rerun(old_path, new_path):
    """Return the result cases where some loading's search step pattern differs (fixed-rod reruns)."""
    oa, om = load_run(old_path)
    na, _ = load_run(new_path)
    out = []
    for case, info in om["cases"].items():
        if info["kind"] != "result":
            continue
        if step_pattern_differs(_trace(oa, case), _trace(na, case), info["n_loadings"]).any():
            out.append(case)
    return out


def main(argv=None):
    """Command-line entry point; returns the exit status (0 done, 2 error)."""
    ap = argparse.ArgumentParser(description="Independent class N / S checks (SPEC-TECH-001 v6.1 7.5; T-M3.3-8)")
    sp = ap.add_subparsers(dest="cmd", required=True)
    c = sp.add_parser("collect", help="evaluate one export and save outputs and traces")
    c.add_argument("--export", required=True)
    c.add_argument("--out", required=True)
    c.add_argument("--sets", nargs="+", default=["regression", "adversarial"])
    c.add_argument("--reverse", action="store_true")
    c.add_argument("--fix-from", default=None, help="collect file whose rod positions every search is fixed to")
    c.add_argument("--rows-from", default=None, help="sensitive or subset collect file: evaluate only its loadings")
    c.add_argument("--reference", action="store_true", help="every solve is the converged reference solve")
    c.add_argument("--shift", type=float, default=0.0, help="k-eff change added to every solve (tests only)")
    c.add_argument("--cases", nargs="+", default=None)
    c.add_argument("--adversarial", default=ADVERSARIAL_DEFAULT)
    c.add_argument("--threads", type=int, default=None)
    e = sp.add_parser("sensitive", help="find the sensitive loadings of the replaced version (mode A2)")
    e.add_argument("--export", required=True)
    e.add_argument("--old", required=True, help="the replaced version's collect file (same sets)")
    e.add_argument("--out", required=True)
    e.add_argument("--sets", nargs="+", default=["regression", "adversarial"])
    e.add_argument("--cases", nargs="+", default=None)
    e.add_argument("--adversarial", default=ADVERSARIAL_DEFAULT)
    e.add_argument("--threads", type=int, default=None)
    k = sp.add_parser("compare", help="judge saved outputs and write the report")
    k.add_argument("--old", required=True)
    k.add_argument("--new", required=True)
    k.add_argument("--new-fixed", default=None)
    k.add_argument("--old-fixed", default=None)
    k.add_argument("--float32", action="store_true")
    k.add_argument("--new-threads4", default=None)
    k.add_argument("--new-reversed", default=None)
    k.add_argument("--v13", default=None, help="V-13 JSON from the v13 command")
    k.add_argument("--sens", default=None, help="sensitive file (mode A2)")
    k.add_argument("--ref", default=None, help="converged reference of the sensitive loadings (mode A2)")
    k.add_argument("--new-fixed-ref", default=None, help="candidate at the reference's rod positions (mode A2)")
    k.add_argument("--old-fixed-ref", default=None, help="replaced version at the reference's rod positions")
    k.add_argument("--ref-fixed-ref", default=None, help="converged reference at its own rod positions (A2 rerun floor)")
    k.add_argument("--verdict-mode", choices=MODES, default=None)
    k.add_argument("--report-dir", required=True)
    k.add_argument("--threads", type=int, default=None)
    v = sp.add_parser("v13", help="V-13 of one export on the adversarial set")
    v.add_argument("--export", required=True)
    v.add_argument("--out", required=True)
    v.add_argument("--cores", nargs="+", default=["c240", "c560", "c764"])
    v.add_argument("--adversarial", default=ADVERSARIAL_DEFAULT)
    v.add_argument("--threads", type=int, default=None)
    h = sp.add_parser("check", help="collect both versions, rerun where needed, and compare")
    h.add_argument("--old-export", required=True)
    h.add_argument("--new-export", required=True)
    h.add_argument("--work", required=True)
    h.add_argument("--sets", nargs="+", default=["regression", "adversarial"])
    h.add_argument("--float32", action="store_true")
    h.add_argument("--v13", action="store_true")
    h.add_argument("--verdict-mode", choices=MODES, default=None)
    h.add_argument("--adversarial", default=ADVERSARIAL_DEFAULT)
    h.add_argument("--threads", type=int, default=None)
    a = ap.parse_args(argv)
    try:
        if a.cmd == "collect":
            bt = import_model(a.export)
            arrays, meta = collect(bt, a.export, a.sets, a.reverse, a.fix_from, a.cases, a.adversarial,
                                   rows_from=a.rows_from, shift=a.shift, reference=a.reference)
            save_run(a.out, arrays, meta)
            print(f"wrote {a.out}: {len(meta['cases'])} cases")
        elif a.cmd == "sensitive":
            bt = import_model(a.export)
            arrays, meta = sensitivity(bt, a.export, load_run(a.old), a.sets, a.cases, a.adversarial)
            save_run(a.out, arrays, meta)
            print(f"wrote {a.out}: sensitive loadings per case "
                  f"{ {c: r['n_sensitive'] for c, r in meta['cases'].items()} }")
        elif a.cmd == "compare":
            ld = lambda p: None if p is None else load_run(p)        # noqa: E731
            v13 = None
            if a.v13:
                with open(a.v13, encoding="utf-8") as f:
                    v13 = json.load(f)
            rep = report(load_run(a.old), load_run(a.new), ld(a.new_fixed), ld(a.old_fixed), a.float32,
                         ld(a.new_threads4), ld(a.new_reversed), v13, a.verdict_mode,
                         ld(a.sens), ld(a.ref), ld(a.new_fixed_ref), ld(a.old_fixed_ref), ld(a.ref_fixed_ref))
            jp, mp = write_report(rep, a.report_dir)
            print(f"verdicts {rep['verdicts']}; final: {rep['final']['verdict']}; wrote {jp} and {mp}")
        elif a.cmd == "v13":
            bt = import_model(a.export)
            res = v13_check(bt, a.export, a.adversarial, a.cores)
            os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
            with open(a.out, "w", encoding="utf-8") as f:
                json.dump(res, f, indent=1, default=_json_default)
            print(f"V-13 pass: {res['pass']}; wrote {a.out}")
        else:
            w = os.path.abspath(a.work)
            os.makedirs(w, exist_ok=True)
            p = lambda name: os.path.join(w, name)                    # noqa: E731
            common = ["--sets", *a.sets, "--adversarial", a.adversarial]
            _sub(["collect", "--export", a.old_export, "--out", p("old.npz"), *common])
            _sub(["collect", "--export", a.new_export, "--out", p("new.npz"), *common])
            cmp = ["compare", "--old", p("old.npz"), "--new", p("new.npz"), "--report-dir", w]
            rerun = cases_needing_rerun(p("old.npz"), p("new.npz"))
            if rerun:
                _sub(["collect", "--export", a.new_export, "--out", p("new_fixed.npz"), "--fix-from", p("old.npz"),
                      "--cases", *rerun, *common])
                _sub(["collect", "--export", a.old_export, "--out", p("old_fixed.npz"), "--fix-from", p("old.npz"),
                      "--cases", *rerun, *common])
                cmp += ["--new-fixed", p("new_fixed.npz"), "--old-fixed", p("old_fixed.npz")]
            # mode A2: sensitive loadings of the replaced version, their converged reference, and both
            # versions at the reference's rod positions
            _sub(["sensitive", "--export", a.old_export, "--old", p("old.npz"), "--out", p("sens.npz"), *common])
            cmp += ["--sens", p("sens.npz")]
            if rows_from_file(p("sens.npz")):
                _sub(["collect", "--export", a.old_export, "--out", p("ref.npz"), "--reference",
                      "--rows-from", p("sens.npz"), *common])
                for tag, exp in (("new", a.new_export), ("old", a.old_export)):
                    _sub(["collect", "--export", exp, "--out", p(f"{tag}_fixed_ref.npz"), "--fix-from", p("ref.npz"),
                          "--rows-from", p("ref.npz"), *common])
                _sub(["collect", "--export", a.old_export, "--out", p("ref_fixed_ref.npz"), "--reference",
                      "--fix-from", p("ref.npz"), "--rows-from", p("ref.npz"), *common])
                cmp += ["--ref", p("ref.npz"), "--new-fixed-ref", p("new_fixed_ref.npz"),
                        "--old-fixed-ref", p("old_fixed_ref.npz"), "--ref-fixed-ref", p("ref_fixed_ref.npz")]
            if a.float32:
                _sub(["collect", "--export", a.new_export, "--out", p("new_t4.npz"), *common], threads=4)
                _sub(["collect", "--export", a.new_export, "--out", p("new_rev.npz"), "--reverse", *common])
                cmp += ["--float32", "--new-threads4", p("new_t4.npz"), "--new-reversed", p("new_rev.npz")]
            if a.v13:
                _sub(["v13", "--export", a.new_export, "--out", p("v13.json"), "--adversarial", a.adversarial])
                cmp += ["--v13", p("v13.json")]
            if a.verdict_mode:
                cmp += ["--verdict-mode", a.verdict_mode]
            print(_sub(cmp).strip())
    except (ClassCheckError, OSError, ValueError, KeyError) as e:
        print(f"error: {type(e).__name__}: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
