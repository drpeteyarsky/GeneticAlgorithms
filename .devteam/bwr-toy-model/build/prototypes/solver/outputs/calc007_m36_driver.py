#!/usr/bin/env python3
"""Driver for the CALC-007 M3.6 class check of the per-loading convergence (PL) variants (T-M3.6-3, D-0010).

Frontmatter (C0)
    id: TOOL-CALC007-M36-DRIVER · type: component (calculation driver) · author_role: test-engineer
    milestone: M3 (M3.6) · version: 1 · status: in-review · owner: team
    inputs: [SPEC-TECH-001 v6 (2.5, 6.4 V-13, 7.5, 11.7), build/prototypes/solver/class_check.py (v2),
             build/prototypes/solver/outputs/calc007_driver.py (v1), build-note-D-0009, F-0166]
    visible_to: [team-lead, engineer, test-engineer, qa-reviewer]

What it does
    Runs the class N / class S check of every PL variant of build-note-D-0009 against **its own
    method without PL** (the version it would replace, SPEC-TECH-001 7.5), under all five modes of
    ``class_check.py`` (A, B, C, A2, C2):

    ===============  ======================  =========================================
    PL variant       replaced version        replaced version's run (reused, not rerun)
    ===============  ======================  =========================================
    pl-cheb-v0       v0 (= cheb-v0, bit for  outputs/v0/old.npz (+ sens, ref, old_fixed_ref)
                     bit; CALC-007 check 1)
    pl-c1            c1                      outputs/c1/new.npz
    pl-c1a           c1a                     outputs/c1a/new.npz
    pl-c1b           c1b (float32)           outputs/c1b/new.npz
    pl-c1a+c1b       c1a+c1b (float32)       outputs/c1a+c1b/new.npz
    ===============  ======================  =========================================

    C4 has no PL variant: it already stops each row on its own (build-note-D-0009).

    Per variant it runs, each in a fresh process:

    * the PL collect on the regression cases and the adversarial set, with the seam cap counts of
      ``calc007_driver.py collect`` (``new.npz``, ``new_caps.json``);
    * the optional V-13 check (``calc007_driver.py v13``, with the method's own cap flag);
    * for a replaced version other than v0: ``class_check.py sensitive`` on that version
      (``old_sens.npz``), its converged reference (``old_ref.npz``) and its rerun at the reference's
      rod positions (``old_fixed_ref.npz``). The A2 rule measures sensitivity on the replaced version,
      so v0's files are not reused for these;
    * the PL variant at the reference's rod positions (``new_fixed_ref.npz``);
    * fixed-rod reruns at the replaced version's rod positions, only for cases whose search step
      pattern differs (``new_fixed.npz``, ``old_fixed.npz``);
    * for a float32 variant, the collect at four BLAS threads (``new_t4.npz``) and in reversed batch
      order (``new_rev.npz``), as 7.5 requires for class N;
    * ``class_check.py compare`` (``class_check_report.json`` and ``.md``).

    Every output goes to ``outputs/<variant>/``. A step whose output exists is skipped, and each
    output is written under a temporary name first, so an interrupted step is redone.

Commands
    python calc007_m36_driver.py pipeline [--jobs N] [--only pl-c1 ...]

Assumptions
    * The M3.3 runs of ``calc007_driver.py`` (``outputs/v0/``, ``outputs/<method>/new.npz``) exist and
      were made from the exports whose hashes CALC-007 records.
    * No timing is done; the machine may be shared.

Errors
    ``RuntimeError`` naming the failed step and the end of its stderr.
"""
import argparse
import concurrent.futures
import datetime
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOLVER = os.path.dirname(HERE)
V0 = os.path.abspath(os.path.join(SOLVER, "..", "v0"))
sys.path.insert(0, SOLVER)
import class_check as cc  # noqa: E402  (read-only use: cases_needing_rerun, rows_from_file)

#: PL variant -> (replaced version, float32?)
VARIANTS = {"pl-cheb-v0": ("v0", False), "pl-c1": ("c1", False), "pl-c1a": ("c1a", False),
            "pl-c1b": ("c1b", True), "pl-c1a+c1b": ("c1a+c1b", True)}
SETS = ["regression", "adversarial"]
LOG = os.path.join(HERE, "m36_pipeline.log")


def _export(name):
    """Return the export folder of a version name ("v0" is build/prototypes/v0)."""
    return V0 if name == "v0" else os.path.join(SOLVER, name)


def _out(*p):
    """Return a path under the outputs folder."""
    return os.path.join(HERE, *p)


def old_files(variant):
    """Return the replaced version's run files for ``variant``.

    Returns:
        dict with ``old`` (its regression/adversarial run), ``sens``, ``ref`` and ``old_fixed_ref``.
        For v0 these are the shared M3.3 files; otherwise ``old`` is the M3.3 run of the method and
        the A2 files live in the variant's own folder.
    """
    base = VARIANTS[variant][0]
    if base == "v0":
        return dict(old=_out("v0", "old.npz"), sens=_out("v0", "sens.npz"), ref=_out("v0", "ref.npz"),
                    old_fixed_ref=_out("v0", "old_fixed_ref.npz"))
    return dict(old=_out(base, "new.npz"), sens=_out(variant, "old_sens.npz"), ref=_out(variant, "old_ref.npz"),
                old_fixed_ref=_out(variant, "old_fixed_ref.npz"))


def _run(step):
    """Run one step (dict: name, args, out, threads) in a fresh process; skip it if ``out`` exists."""
    if os.path.exists(step["out"]):
        return step["name"], "skipped (exists)", 0.0
    threads = str(step.get("threads", 1))
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", OMP_NUM_THREADS=threads, OPENBLAS_NUM_THREADS=threads,
               MKL_NUM_THREADS=threads)
    root, ext = os.path.splitext(step["out"])
    # np.savez appends .npz to a name without it, so the suffix goes before the extension; a step
    # whose output path is not an argument (compare writes into --report-dir) is not renamed
    tmp = root + ".part" + ext if step["out"] in step["args"] else None
    args = [tmp if a == step["out"] else a for a in step["args"]]
    t0 = datetime.datetime.now()
    p = subprocess.run(["nice", "-n", "5", sys.executable, "-B", *args, "--threads", threads], env=env,
                       capture_output=True, text=True, cwd="/tmp")
    if p.returncode != 0:
        raise RuntimeError(f"step {step['name']} failed:\n{p.stderr[-3000:]}")
    if tmp is not None:
        os.replace(tmp, step["out"])
    return step["name"], p.stdout.strip()[-160:], (datetime.datetime.now() - t0).total_seconds()


def _drv(*args):
    """Arguments that run the Engineer's CALC-007 driver (collect / v13 with seam cap counts)."""
    return [os.path.join(HERE, "calc007_driver.py"), *args]


def _cc(*args):
    """Arguments that run class_check.py."""
    return [os.path.join(SOLVER, "class_check.py"), *args]


def stage1(names):
    """PL collects, V-13 and the replaced versions' sensitive-loading runs (independent)."""
    steps = []
    for n in names:
        os.makedirs(_out(n), exist_ok=True)
        base, _ = VARIANTS[n]
        e = _export(n)
        steps.append(dict(name=f"{n} collect", out=_out(n, "new.npz"),
                          args=_drv("collect", "--export", e, "--out", _out(n, "new.npz"), "--caps-out",
                                    _out(n, "new_caps.json"), "--sets", *SETS)))
        steps.append(dict(name=f"{n} v13", out=_out(n, "v13.json"), args=_drv("v13", "--export", e, "--out", _out(n, "v13.json"))))
        if base != "v0":
            f = old_files(n)
            steps.append(dict(name=f"{n} sensitive ({base})", out=f["sens"],
                              args=_cc("sensitive", "--export", _export(base), "--old", f["old"], "--out", f["sens"],
                                       "--sets", *SETS)))
    return steps


def stage2(names):
    """Converged references of the replaced versions' sensitive loadings."""
    steps = []
    for n in names:
        base, _ = VARIANTS[n]
        f = old_files(n)
        if base == "v0" or not cc.rows_from_file(f["sens"]):
            continue
        steps.append(dict(name=f"{n} reference ({base})", out=f["ref"],
                          args=_drv("collect", "--export", _export(base), "--out", f["ref"], "--reference",
                                    "--rows-from", f["sens"], "--sets", *SETS)))
    return steps


def stage3(names):
    """Reruns at the reference's rod positions and at the replaced version's rod positions."""
    steps = []
    for n in names:
        base, _ = VARIANTS[n]
        f = old_files(n)
        e = _export(n)
        if os.path.exists(f["ref"]):
            steps.append(dict(name=f"{n} new_fixed_ref", out=_out(n, "new_fixed_ref.npz"),
                              args=_drv("collect", "--export", e, "--out", _out(n, "new_fixed_ref.npz"), "--caps-out",
                                        _out(n, "new_fixed_ref_caps.json"), "--fix-from", f["ref"],
                                        "--rows-from", f["ref"], "--sets", *SETS)))
            if base != "v0":
                steps.append(dict(name=f"{n} old_fixed_ref ({base})", out=f["old_fixed_ref"],
                                  args=_drv("collect", "--export", _export(base), "--out", f["old_fixed_ref"],
                                            "--fix-from", f["ref"], "--rows-from", f["ref"], "--sets", *SETS)))
        rerun = cc.cases_needing_rerun(f["old"], _out(n, "new.npz"))
        with open(_out(n, "rerun_cases.json"), "w", encoding="utf-8") as fh:
            json.dump(rerun, fh)
        if rerun:
            steps += [dict(name=f"{n} new_fixed", out=_out(n, "new_fixed.npz"),
                           args=_drv("collect", "--export", e, "--out", _out(n, "new_fixed.npz"), "--caps-out",
                                     _out(n, "new_fixed_caps.json"), "--fix-from", f["old"], "--cases", *rerun,
                                     "--sets", *SETS)),
                      dict(name=f"{n} old_fixed ({base})", out=_out(n, "old_fixed.npz"),
                           args=_drv("collect", "--export", _export(base), "--out", _out(n, "old_fixed.npz"),
                                     "--fix-from", f["old"], "--cases", *rerun, "--sets", *SETS))]
    return steps


def stage4(names):
    """Float32 variants: four BLAS threads, and reversed batch order (7.5 single-precision rule)."""
    steps = []
    for n in names:
        if not VARIANTS[n][1]:
            continue
        e = _export(n)
        steps += [dict(name=f"{n} threads4", out=_out(n, "new_t4.npz"), threads=4,
                       args=_drv("collect", "--export", e, "--out", _out(n, "new_t4.npz"), "--caps-out",
                                 _out(n, "new_t4_caps.json"), "--sets", *SETS)),
                  dict(name=f"{n} reversed", out=_out(n, "new_rev.npz"),
                       args=_drv("collect", "--export", e, "--out", _out(n, "new_rev.npz"), "--caps-out",
                                 _out(n, "new_rev_caps.json"), "--reverse", "--sets", *SETS))]
    return steps


def stage5(names):
    """``class_check.py compare`` per variant, against its own method without PL (no headline mode)."""
    steps = []
    for n in names:
        f = old_files(n)
        args = ["compare", "--old", f["old"], "--new", _out(n, "new.npz"), "--report-dir", _out(n),
                "--sens", f["sens"], "--v13", _out(n, "v13.json")]
        if os.path.exists(f["ref"]):
            args += ["--ref", f["ref"], "--new-fixed-ref", _out(n, "new_fixed_ref.npz"),
                     "--old-fixed-ref", f["old_fixed_ref"]]
        if os.path.exists(_out(n, "new_fixed.npz")):
            args += ["--new-fixed", _out(n, "new_fixed.npz"), "--old-fixed", _out(n, "old_fixed.npz")]
        if VARIANTS[n][1]:
            args += ["--float32", "--new-threads4", _out(n, "new_t4.npz"), "--new-reversed", _out(n, "new_rev.npz")]
        steps.append(dict(name=f"{n} compare", out=_out(n, "class_check_report.json"), args=_cc(*args)))
    return steps


def cmd_pipeline(a):
    """Run the five stages; the steps of one stage run in parallel up to ``--jobs`` processes."""
    names = a.only or list(VARIANTS)
    log = open(LOG, "a", encoding="utf-8")

    def note(msg):
        line = f"{datetime.datetime.now().isoformat(timespec='seconds')} load={os.getloadavg()[0]:.2f} {msg}"
        print(line, flush=True)
        log.write(line + "\n")
        log.flush()

    note(f"pipeline start, variants {names}, jobs {a.jobs}")
    for make, jobs in ((stage1, a.jobs), (stage2, a.jobs), (stage3, a.jobs), (stage4, 2), (stage5, a.jobs)):
        steps = make(names)
        with concurrent.futures.ThreadPoolExecutor(max_workers=jobs) as ex:
            for name, msg, dt in ex.map(_run, steps):
                note(f"{name}: {dt:.0f} s; {msg}")
    note("pipeline done")


def main(argv=None):
    """Command-line entry point."""
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("pipeline")
    p.add_argument("--jobs", type=int, default=3)
    p.add_argument("--only", nargs="+", default=None, choices=list(VARIANTS))
    a = ap.parse_args(argv)
    cmd_pipeline(a)
    return 0


if __name__ == "__main__":
    sys.exit(main())
