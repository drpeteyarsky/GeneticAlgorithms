#!/usr/bin/env python3
"""D-0012 Test Engineer runs for CALC-007 (lean exports; F-0195; T-M3.6-9).

Frontmatter (C0)
    id: TOOL-D0012-TE-RUNS · type: component (calculation driver) · author_role: test-engineer · milestone: M3
    version: 1 · status: in-review · owner: team
    inputs: [class_check.py v3, build-note-D-0012-lean.md, outputs/ (D-0009 runs), SPEC-TECH-001 v6.1 7.5]
    visible_to: [team-lead, engineer, test-engineer, qa-reviewer]

What it does
    Stage 1 collects v0 and the five lean exports (L1, Lb, L4, Lv, Lp) on the regression cases and
    the adversarial set with ``class_check.py`` v3 (seam cap flags read, F-0195). Stage 2 makes the
    fixed-rod reruns at the converged references' rod positions (A2), including the references at
    their own positions (the A2 rerun floor). Stage 3 makes L4's extra M3.3 runs: the 300 random
    loadings per core, V-13 and the 8-cycle GA population (``calc007_driver.py ga8``). Stage 4 runs
    ``class_check.py compare`` for every lean export: L1, Lb, L4 and Lv against v0; Lp against L1
    (its method). Reports go to ``outputs/<export>/``.

Usage
    python d0012_te_runs.py [1] [2] [3] [4]      (default: all stages)

Assumptions
    Each step runs in a fresh process (every export defines ``ssga``), 1 BLAS thread, from /tmp. A
    step whose output exists is skipped; outputs are written under a ``.part`` name first.

Errors
    ``RuntimeError`` naming the failed step and the end of its stderr.
"""
import concurrent.futures, datetime, os, subprocess, sys
WS = "/home/user/ga/.devteam/bwr-toy-model"
SOL = f"{WS}/build/prototypes/solver"
OUT = f"{SOL}/outputs"
V0 = f"{WS}/build/prototypes/v0"
CC = f"{SOL}/class_check.py"
DRV = f"{OUT}/calc007_driver.py"
LOG = f"{OUT}/d0012_te_pipeline.log"
SETS = ["--sets", "regression", "adversarial"]

def run(step):
    """Run one step ``(name, output path, argv)`` in a fresh process; return (name, message, seconds)."""
    name, out, args = step
    if os.path.exists(out):
        return name, "skipped (exists)", 0
    root, ext = os.path.splitext(out)
    tmp = root + ".part" + ext if out in args else None     # compare writes into a folder, not to an argument
    args = [tmp if a == out else a for a in args]
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")
    t0 = datetime.datetime.now()
    p = subprocess.run(["nice", "-n", "5", sys.executable, "-B", *args, "--threads", "1"], env=env, cwd="/tmp",
                       capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"{name} failed: {p.stderr[-3000:]}")
    if tmp is not None:
        os.replace(tmp, out)
    return name, p.stdout.strip()[-160:], (datetime.datetime.now() - t0).total_seconds()

def stage(steps, jobs=3):
    """Run the steps of one stage in parallel (``jobs`` processes) and log each result."""
    with open(LOG, "a") as log, concurrent.futures.ThreadPoolExecutor(jobs) as ex:
        for name, msg, dt in ex.map(run, steps):
            line = f"{datetime.datetime.now().isoformat(timespec='seconds')} load={os.getloadavg()[0]:.2f} {name}: {dt:.0f} s; {msg}"
            print(line, flush=True); log.write(line + "\n"); log.flush()

LEAN = ["L1", "Lb", "L4", "Lv", "Lp"]
def e(n):
    """Export folder of a version name (v0 is build/prototypes/v0)."""
    return V0 if n == "v0" else f"{SOL}/{n}"
for n in LEAN: os.makedirs(f"{OUT}/{n}", exist_ok=True)
s1 = [("v0 collect", f"{OUT}/v0/old-D0012.npz", [CC, "collect", "--export", V0, "--out", f"{OUT}/v0/old-D0012.npz", *SETS])]
s1 += [(f"{n} collect", f"{OUT}/{n}/new.npz", [CC, "collect", "--export", e(n), "--out", f"{OUT}/{n}/new.npz", *SETS]) for n in ["L4", "Lv", "Lp", "L1", "Lb"]]
s2 = []
for n in LEAN:
    ref = f"{OUT}/pl-c1/old_ref.npz" if n == "Lp" else f"{OUT}/v0/ref.npz"
    s2.append((f"{n} new_fixed_ref", f"{OUT}/{n}/new_fixed_ref.npz",
               [CC, "collect", "--export", e(n), "--out", f"{OUT}/{n}/new_fixed_ref.npz", "--fix-from", ref, "--rows-from", ref, *SETS]))
s3 = [("L4 r300", f"{OUT}/L4/r300.npz", [CC, "collect", "--export", e("L4"), "--out", f"{OUT}/L4/r300.npz", "--sets", "rank300"]),
      ("L4 v13", f"{OUT}/L4/v13.json", [CC, "v13", "--export", e("L4"), "--out", f"{OUT}/L4/v13.json"]),
      ("L4 ga8", f"{OUT}/L4/ga8.json", [DRV, "ga8", "--export", e("L4"), "--out", f"{OUT}/L4/ga8.json"])]
s2 += [("v0 ref_fixed_ref", f"{OUT}/v0/ref_fixed_ref-D0012.npz",
        [CC, "collect", "--export", V0, "--out", f"{OUT}/v0/ref_fixed_ref-D0012.npz", "--reference",
         "--fix-from", f"{OUT}/v0/ref.npz", "--rows-from", f"{OUT}/v0/ref.npz", *SETS]),
       ("Lp old_ref_fixed_ref (L1)", f"{OUT}/Lp/old_ref_fixed_ref.npz",
        [CC, "collect", "--export", e("L1"), "--out", f"{OUT}/Lp/old_ref_fixed_ref.npz", "--reference",
         "--fix-from", f"{OUT}/pl-c1/old_ref.npz", "--rows-from", f"{OUT}/pl-c1/old_ref.npz", *SETS]),
       ("Lp old_fixed_ref (L1)", f"{OUT}/Lp/old_fixed_ref.npz",
        [CC, "collect", "--export", e("L1"), "--out", f"{OUT}/Lp/old_fixed_ref.npz",
         "--fix-from", f"{OUT}/pl-c1/old_ref.npz", "--rows-from", f"{OUT}/pl-c1/old_ref.npz", *SETS])]
def s4():
    """``compare`` per lean export (built when stage 4 starts, after the collects exist)."""
    sys.path.insert(0, SOL)
    import class_check as cc
    steps = []
    for n in LEAN:
        if n == "Lp":
            old, sens, ref = f"{OUT}/L1/new.npz", f"{OUT}/pl-c1/old_sens.npz", f"{OUT}/pl-c1/old_ref.npz"
            ofr, rfr = f"{OUT}/Lp/old_fixed_ref.npz", f"{OUT}/Lp/old_ref_fixed_ref.npz"
        else:
            old, sens, ref = f"{OUT}/v0/old-D0012.npz", f"{OUT}/v0/sens.npz", f"{OUT}/v0/ref.npz"
            ofr, rfr = f"{OUT}/v0/old_fixed_ref.npz", f"{OUT}/v0/ref_fixed_ref-D0012.npz"
        rerun = cc.cases_needing_rerun(old, f"{OUT}/{n}/new.npz")
        if rerun:
            raise RuntimeError(f"{n}: step patterns differ in {rerun}; fixed-rod reruns are needed first")
        args = [CC, "compare", "--old", old, "--new", f"{OUT}/{n}/new.npz", "--report-dir", f"{OUT}/{n}",
                "--sens", sens, "--ref", ref, "--new-fixed-ref", f"{OUT}/{n}/new_fixed_ref.npz",
                "--old-fixed-ref", ofr, "--ref-fixed-ref", rfr]
        if n == "L4":
            args += ["--v13", f"{OUT}/L4/v13.json"]
        if n == "Lb":
            args += ["--float32"]       # no 4-thread or reversed run: the float32 rule reports them missing
        steps.append((f"{n} compare", f"{OUT}/{n}/class_check_report.json", args))
    return steps


which = sys.argv[1:] or ["1", "2", "3", "4"]
for k, s in (("1", s1), ("2", s2), ("3", s3), ("4", None)):
    if k == "4" and k in which:
        stage(s4())
        continue
    if k in which:
        stage(s)
