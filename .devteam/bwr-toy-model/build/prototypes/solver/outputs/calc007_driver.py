#!/usr/bin/env python3
"""Driver for the CALC-007 accuracy, robustness and rank-agreement runs (T-M3.3-9, D-0010).

Frontmatter (C0)
    id: TOOL-CALC007-DRIVER · type: component (calculation driver) · author_role: engineer · milestone: M3
    version: 1 · status: in-review · owner: team
    inputs: [PLAN-TASKS-001 v5 (T-M3.3-9), SPEC-TECH-001 v6 (7.5, 7.7, 11.3 items 5 to 7, 11.4),
             build/prototypes/solver/class_check.py (v2), build-note-D-0009]
    visible_to: [team-lead, engineer, test-engineer, qa-reviewer]

What it does
    It runs the Test Engineer's ``class_check.py`` (imported as a module, unchanged) on every M3.3
    candidate export against the v0 export, plus three things ``class_check.py`` does not do for a
    seam candidate:

    * **cap hits of seam solves.** ``class_check.py`` reads cap hits from the result key
      ``n_solve_unconverged``, which the D-0009 exports do not have. Every candidate method except
      ``cheb-v0`` sets ``ToyBWR._last_solve_info["capped"]`` per row (build-note-D-0009). This driver
      wraps ``ToyBWR._solve`` at class level, reads that flag after every solve and counts capped
      row-solves per case. It also records the largest per-row iteration count per case;
    * **V-13 cap hits.** The same flag is passed to ``class_check.v13_check`` through its
      ``ga_solve`` argument, so V-13's "no cap hits" part is observable;
    * **GA fitness rank agreement.** ``ga8`` evaluates the P = 75 headline population (reference
      genome plus random genomes from ``default_rng(2026)``) over 8 cycles on the 240 core with
      ``ssga.reference_ga.evaluate_population`` and saves F per genome (SPEC-TECH-001 7.7 item 4 (b),
      11.3 item 7).

    ``pipeline`` runs every step in fresh processes (one export per process), skipping a step whose
    output file exists.

Commands
    python calc007_driver.py collect --export DIR --out F.npz --caps-out F.json [class_check collect options]
    python calc007_driver.py v13 --export DIR --out F.json
    python calc007_driver.py ga8 --export DIR --out F.json
    python calc007_driver.py pipeline [--jobs N] [--only NAME ...]

Assumptions
    * Each export is a D-0009 export (seam with ``_last_solve_info``) or the v0 export (no seam;
      class_check.py counts its cap hits itself).
    * BLAS threads are pinned before numpy is imported (``--threads``, default 1).

Errors
    ``class_check.ClassCheckError`` propagates (exit status 2); a failed pipeline step raises
    ``RuntimeError`` naming the step and its stderr.
"""
import os
import sys


def _early_threads(argv):
    """Pin BLAS threads to ``--threads N`` (default 1) before numpy is imported."""
    n = "1"
    for i, a in enumerate(argv):
        if a == "--threads" and i + 1 < len(argv):
            n = argv[i + 1]
    for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[v] = str(n)


if __name__ == "__main__":
    _early_threads(sys.argv[1:])
    sys.dont_write_bytecode = True     # never write __pycache__ into an export

import argparse  # noqa: E402
import concurrent.futures  # noqa: E402
import datetime  # noqa: E402
import json  # noqa: E402
import subprocess  # noqa: E402
import time  # noqa: E402

import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
SOLVER = os.path.dirname(HERE)
V0 = os.path.abspath(os.path.join(SOLVER, "..", "v0"))
sys.path.insert(0, SOLVER)
import class_check as cc  # noqa: E402

#: The M3.3 candidates of SPEC-TECH-001 11.4 built in D-0009, and whether each is float32 (7.5).
CANDIDATES = {"c1": False, "c1a": False, "c1b": True, "c4": False, "c1a+c1b": True}
#: Control: the seam export with v0's method, expected bit-identical to v0.
CONTROL = "cheb-v0"
SETS = ["regression", "adversarial"]
GA_SEED, GA_P, GA_CYCLES = 2026, 75, 8

#: Cap-hit counters per case name, filled by the ``_solve`` wrapper.
CAPS = {}
_CURRENT = ["(outside a case)"]


def install_cap_counter(bt):
    """Wrap ``bt.ToyBWR._solve`` so every solve's per-row cap flags are counted under the current case.

    Does nothing when the class has no ``_solve`` (v0). Solves that set no ``_last_solve_info``
    (``cheb-v0``) count as solves with unobserved caps.
    """
    if not callable(getattr(bt.ToyBWR, "_solve", None)):
        return False
    orig = bt.ToyBWR._solve

    def _solve(self, which, kin, phi0=None, tol=1e-6):
        """Call the seam solve and count its capped rows (see ``install_cap_counter``)."""
        self._last_solve_info = None           # never read a stale flag from an earlier solve
        k, phi = orig(self, which, kin, phi0=phi0, tol=tol)
        rec = CAPS.setdefault(_CURRENT[0], dict(solves=0, row_solves=0, capped_row_solves=0, capped_solves=0,
                                                unobserved_solves=0, max_row_iterations=0))
        rec["solves"] += 1
        info = self._last_solve_info
        if info is None:
            rec["unobserved_solves"] += 1
            return k, phi
        capped = np.asarray(info["capped"], bool)
        rec["row_solves"] += int(capped.size)
        rec["capped_row_solves"] += int(capped.sum())
        rec["capped_solves"] += int(capped.any())
        rec["max_row_iterations"] = max(rec["max_row_iterations"], int(np.max(info["iterations"])))
        return k, phi

    bt.ToyBWR._solve = _solve
    orig_eval = cc.evaluate_case

    def evaluate_case(bt_, case, *a, **kw):
        """Set the current case name, then call ``class_check.evaluate_case``."""
        _CURRENT[0] = case["name"]
        try:
            return orig_eval(bt_, case, *a, **kw)
        finally:
            _CURRENT[0] = "(outside a case)"

    cc.evaluate_case = evaluate_case
    return True


def cmd_collect(a):
    """``class_check.collect`` with seam cap counting; writes the .npz and the caps JSON."""
    bt = cc.import_model(a.export)
    seam = install_cap_counter(bt)
    t0 = time.time()
    arrays, meta = cc.collect(bt, a.export, a.sets, a.reverse, a.fix_from, a.cases, cc.ADVERSARIAL_DEFAULT,
                              rows_from=a.rows_from, shift=0.0, reference=a.reference)
    cc.save_run(a.out, arrays, meta)
    if a.caps_out:
        with open(a.caps_out, "w", encoding="utf-8") as f:
            json.dump(dict(export=os.path.abspath(a.export), seam_counted=seam, wall_s=time.time() - t0,
                           blas=cc.blas_info(), caps=CAPS), f, indent=1)
    print(f"wrote {a.out}")


def seam_ga_solve(bt, m):
    """V-13 GA-setting solve through the seam that also returns the method's own cap flag."""
    if not callable(getattr(type(m), "_solve", None)):
        return cc.default_ga_solve(bt, m)

    def solve(which, kin):
        m._last_solve_info = None
        k, phi = m._solve(which, kin, phi0=None, tol=cc.GA_TOL)
        info = m._last_solve_info
        return k, phi, (None if info is None else bool(np.asarray(info["capped"]).any()))
    return solve


def cmd_v13(a):
    """The optional V-13 check of one export (reference cap 1,000,000), with seam cap flags."""
    bt = cc.import_model(a.export)
    t0 = time.time()
    res = cc.v13_check(bt, a.export, ga_solve=seam_ga_solve)
    res["reference_cap"] = cc.REF_CAP
    res["wall_s"] = time.time() - t0
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1, default=cc._json_default)
    print(f"V-13 pass {res['pass']}; wrote {a.out}")


def cmd_ga8(a):
    """Evaluate the P = 75 headline population over 8 cycles (240 core); save F and cap counts."""
    bt = cc.import_model(a.export)
    seam = install_cap_counter(bt)
    import ssga.reference_ga as R
    m = bt.ToyBWR(bt.DATA_PATH)
    lay = R.Layout(m)
    rng = np.random.default_rng(GA_SEED)
    genomes = [R.reference_genome(lay)] + [R.random_genome(lay, rng) for _ in range(GA_P - 1)]
    _CURRENT[0] = "ga8"
    t0 = time.time()
    res = R.evaluate_population(lay, genomes, GA_CYCLES)
    out = dict(export=os.path.abspath(a.export), commit=cc.find_commit(a.export), P=GA_P, cycles=GA_CYCLES,
               seed=GA_SEED, wall_s=time.time() - t0, seam_counted=seam, caps=CAPS,
               F=[r["F"] for r in res], F_raw=[r["F_raw"] for r in res], L_efpd=[r["L_efpd"] for r in res],
               pbpr=[r["pbpr"] for r in res], sdm=[r["sdm"] for r in res], cost=[r["cost"] for r in res])
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print(f"wrote {a.out}")


# ----------------------------------------------------------------------------------------------
# Pipeline
# ----------------------------------------------------------------------------------------------

def _export(name):
    """Return the export folder of a version name ("v0" is build/prototypes/v0)."""
    return V0 if name == "v0" else os.path.join(SOLVER, name)


def _out(*p):
    """Return a path under this outputs folder."""
    return os.path.join(HERE, *p)


def _run(step):
    """Run one pipeline step (a dict with ``name``, ``args``, ``out``, ``threads``) in a fresh process."""
    if os.path.exists(step["out"]):
        return step["name"], "skipped (exists)", 0.0
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        env[v] = str(step.get("threads", 1))
    t0 = time.time()
    # write to a temporary name first, so an interrupted step is not taken as done
    # (np.savez appends ".npz" to a name without it, so the suffix goes before the extension)
    root, ext = os.path.splitext(step["out"])
    tmp = root + ".part" + ext if step["out"] in step["args"] else None
    args = [a if a != step["out"] else tmp for a in step["args"]]
    p = subprocess.run(["nice", "-n", "5", sys.executable, "-B", *args, "--threads", str(step.get("threads", 1))],
                       env=env, capture_output=True, text=True, cwd="/tmp")
    if p.returncode != 0:
        raise RuntimeError(f"step {step['name']} failed:\n{p.stderr[-3000:]}")
    if tmp is not None:
        os.replace(tmp, step["out"])
    return step["name"], p.stdout.strip()[-200:], time.time() - t0


def _cc(*args):
    """Arguments that run class_check.py itself."""
    return [os.path.join(SOLVER, "class_check.py"), *args]


def _me(*args):
    """Arguments that run this driver."""
    return [os.path.abspath(__file__), *args]


def stages(only=None):
    """Return the pipeline as a list of stages; each stage is a list of steps that may run in parallel."""
    v0 = _export("v0")
    os.makedirs(_out("v0"), exist_ok=True)
    s1 = [dict(name="v0 collect", out=_out("v0", "old.npz"),
               args=_me("collect", "--export", v0, "--out", _out("v0", "old.npz"), "--sets", *SETS)),
          dict(name="v0 r300", out=_out("v0", "r300.npz"),
               args=_me("collect", "--export", v0, "--out", _out("v0", "r300.npz"), "--sets", "rank300")),
          dict(name="v0 ga8", out=_out("v0", "ga8.json"), args=_me("ga8", "--export", v0, "--out", _out("v0", "ga8.json"))),
          dict(name="v0 v13", out=_out("v0", "v13.json"), args=_me("v13", "--export", v0, "--out", _out("v0", "v13.json")))]
    names = [CONTROL] + list(CANDIDATES) if only is None else list(only)
    s2 = [dict(name="v0 sensitive", out=_out("v0", "sens.npz"),
               args=_cc("sensitive", "--export", v0, "--old", _out("v0", "old.npz"), "--out", _out("v0", "sens.npz"),
                        "--sets", *SETS))]
    s3 = [dict(name="v0 reference", out=_out("v0", "ref.npz"),
               args=_me("collect", "--export", v0, "--out", _out("v0", "ref.npz"), "--reference",
                        "--rows-from", _out("v0", "sens.npz"), "--sets", *SETS))]
    s4 = [dict(name="v0 fixed_ref", out=_out("v0", "old_fixed_ref.npz"),
               args=_me("collect", "--export", v0, "--out", _out("v0", "old_fixed_ref.npz"), "--fix-from",
                        _out("v0", "ref.npz"), "--rows-from", _out("v0", "ref.npz"), "--sets", *SETS))]
    for n in names:
        os.makedirs(_out(n), exist_ok=True)
        e = _export(n)
        s1.append(dict(name=f"{n} collect", out=_out(n, "new.npz"),
                       args=_me("collect", "--export", e, "--out", _out(n, "new.npz"), "--caps-out",
                                _out(n, "new_caps.json"), "--sets", *SETS)))
        if n == CONTROL:
            continue
        s1 += [dict(name=f"{n} r300", out=_out(n, "r300.npz"),
                    args=_me("collect", "--export", e, "--out", _out(n, "r300.npz"), "--caps-out",
                             _out(n, "r300_caps.json"), "--sets", "rank300")),
               dict(name=f"{n} ga8", out=_out(n, "ga8.json"), args=_me("ga8", "--export", e, "--out", _out(n, "ga8.json"))),
               dict(name=f"{n} v13", out=_out(n, "v13.json"), args=_me("v13", "--export", e, "--out", _out(n, "v13.json")))]
        s4.append(dict(name=f"{n} fixed_ref", out=_out(n, "new_fixed_ref.npz"),
                       args=_me("collect", "--export", e, "--out", _out(n, "new_fixed_ref.npz"), "--caps-out",
                                _out(n, "new_fixed_ref_caps.json"), "--fix-from", _out("v0", "ref.npz"),
                                "--rows-from", _out("v0", "ref.npz"), "--sets", *SETS)))
        if CANDIDATES.get(n):
            s1 += [dict(name=f"{n} threads4", out=_out(n, "new_t4.npz"), threads=4,
                        args=_me("collect", "--export", e, "--out", _out(n, "new_t4.npz"), "--caps-out",
                                 _out(n, "new_t4_caps.json"), "--sets", *SETS)),
                   dict(name=f"{n} reversed", out=_out(n, "new_rev.npz"),
                        args=_me("collect", "--export", e, "--out", _out(n, "new_rev.npz"), "--caps-out",
                                 _out(n, "new_rev_caps.json"), "--reverse", "--sets", *SETS))]
    return [s1, s2, s3, s4]


def fixed_steps(names):
    """Fixed-rod reruns (mode A, A2, C2 device) for the cases whose step pattern differs, per candidate."""
    steps = []
    for n in names:
        if n == CONTROL:
            continue
        rerun = cc.cases_needing_rerun(_out("v0", "old.npz"), _out(n, "new.npz"))
        with open(_out(n, "rerun_cases.json"), "w", encoding="utf-8") as f:
            json.dump(rerun, f)
        if not rerun:
            continue
        e = _export(n)
        steps += [dict(name=f"{n} new_fixed", out=_out(n, "new_fixed.npz"),
                       args=_me("collect", "--export", e, "--out", _out(n, "new_fixed.npz"), "--caps-out",
                                _out(n, "new_fixed_caps.json"), "--fix-from", _out("v0", "old.npz"),
                                "--cases", *rerun, "--sets", *SETS)),
                  dict(name=f"{n} old_fixed", out=_out(n, "old_fixed.npz"),
                       args=_me("collect", "--export", V0, "--out", _out(n, "old_fixed.npz"), "--fix-from",
                                _out("v0", "old.npz"), "--cases", *rerun, "--sets", *SETS))]
    return steps


def compare_steps(names):
    """``class_check.py compare`` per candidate (no headline mode: Decision 3 is open)."""
    steps = []
    for n in names:
        if n == CONTROL:
            continue
        args = ["compare", "--old", _out("v0", "old.npz"), "--new", _out(n, "new.npz"), "--report-dir", _out(n),
                "--sens", _out("v0", "sens.npz"), "--ref", _out("v0", "ref.npz"),
                "--new-fixed-ref", _out(n, "new_fixed_ref.npz"), "--old-fixed-ref", _out("v0", "old_fixed_ref.npz"),
                "--v13", _out(n, "v13.json")]
        if os.path.exists(_out(n, "new_fixed.npz")):
            args += ["--new-fixed", _out(n, "new_fixed.npz"), "--old-fixed", _out(n, "old_fixed.npz")]
        if CANDIDATES.get(n):
            args += ["--float32", "--new-threads4", _out(n, "new_t4.npz"), "--new-reversed", _out(n, "new_rev.npz")]
        steps.append(dict(name=f"{n} compare", out=_out(n, "class_check_report.json"), args=_cc(*args)))
    return steps


def cmd_pipeline(a):
    """Run every stage; steps of one stage run in parallel up to ``--jobs`` processes."""
    names = [CONTROL] + list(CANDIDATES) if not a.only else a.only
    log = open(_out("pipeline.log"), "a", encoding="utf-8")

    def note(msg):
        line = f"{datetime.datetime.now().isoformat(timespec='seconds')} load={os.getloadavg()[0]:.2f} {msg}"
        print(line, flush=True)
        log.write(line + "\n")
        log.flush()

    def run_stage(steps):
        with concurrent.futures.ThreadPoolExecutor(max_workers=a.jobs) as ex:
            for name, msg, dt in ex.map(_run, steps):
                note(f"{name}: {dt:.0f} s; {msg}")

    note(f"pipeline start, versions {names}, jobs {a.jobs}")
    st = stages(names)
    for s in st[:3]:
        run_stage(s)
    run_stage(st[3] + fixed_steps(names))
    run_stage(compare_steps(names))
    note("pipeline done")


def main(argv=None):
    """Command-line entry point."""
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sp = ap.add_subparsers(dest="cmd", required=True)
    c = sp.add_parser("collect")
    c.add_argument("--export", required=True)
    c.add_argument("--out", required=True)
    c.add_argument("--caps-out", default=None)
    c.add_argument("--sets", nargs="+", default=SETS)
    c.add_argument("--reverse", action="store_true")
    c.add_argument("--fix-from", default=None)
    c.add_argument("--rows-from", default=None)
    c.add_argument("--reference", action="store_true")
    c.add_argument("--cases", nargs="+", default=None)
    for name in ("v13", "ga8"):
        p = sp.add_parser(name)
        p.add_argument("--export", required=True)
        p.add_argument("--out", required=True)
    pl = sp.add_parser("pipeline")
    pl.add_argument("--jobs", type=int, default=2)
    pl.add_argument("--only", nargs="+", default=None)
    for p in sp.choices.values():
        p.add_argument("--threads", type=int, default=1)
    a = ap.parse_args(argv)
    {"collect": cmd_collect, "v13": cmd_v13, "ga8": cmd_ga8, "pipeline": cmd_pipeline}[a.cmd](a)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except cc.ClassCheckError as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(2)
