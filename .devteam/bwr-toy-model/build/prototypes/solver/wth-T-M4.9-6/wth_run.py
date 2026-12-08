"""Window driver of T-M4.9-12 (the M4 standing pre-check), WT-h and WT-h2 (CALC-004 v3, dispatch D-0025).

Stages (``python3 -B wth_run.py --stage <stage> [--out <file>]``):

* ``slots``: check the four export slots (``slot-a/v0``, ``slot-b/v0``, ``slot-a/v2``, ``slot-b/v2``) and
  write ``slot-hashes.tsv``. The two slots of each version must hold byte-identical trees.
* ``precheck``: 11.3 "The M4 standing pre-check". Ten fresh processes, five per version, in five rounds
  that alternate which version starts first and which slot each uses. Each makes one untimed warm-up
  and five timed one-cycle ``evaluate_population`` calls at 240 / P = 75. Pass when
  t_ref / t_test >= 0.80 (pooled medians of the 25 timed calls each); exit code 0 on a pass, 3 on a fail.
* ``wth``: the nine judged paired configurations (SPEC-COMP-M4.3-CHECKS 8.2), k series each with the
  designs of ``JUDGED``. Series are run in rounds (series 1 of every configuration, then series 2, ...).
  Then, under 11.1 rule 3, one replacement for each series with IQR / median > 0.25, after all planned
  series; then, for each configuration whose verdict against B_h = 1.10 is unresolved, one rerun of k
  series (and their replacements).
* ``wth2``: the nine information configurations (8.3), one series each, then any replacement.

A series (11.1 rule 2, 2c): one fresh worker process of R (``v0``, main before hardening) and one of C
(``v2``, the 2.0.0 build), from opposite slots, started for that series only; each warms up once; then
pairs: in each pair the worker named ``first`` times one call, then the other worker times one call. A
series stops when it has at least max(7, n_s) pairs and R's timed calls add up to at least 10 s. The
(R slot, first) cycle is (a, R), (b, C), (a, C), (b, R) over the series of a configuration.

Raw files are JSON lines: a header (tree digests, machine, start time, load, WINDOW-OPEN present),
then one record per process (pre-check) or series, then a footer with the end time. A raw file is never
overwritten.

Errors: a worker that fails, or reports more than one BLAS thread, stops the stage with an exception
(the raw file then has no footer and is void).

Assumptions: the window script ``run_window.sh`` has made the machine idle and created WINDOW-OPEN.
Planning numbers (``r_est``) are CALC-002 v2's one-thread medians as SPEC-COMP-M4.3-CHECKS quotes them
(CALC-004 v2, Step 2).
"""
import argparse
import hashlib
import json
import math
import os
import platform
import subprocess
import sys
from datetime import datetime, timezone

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
WORKER = os.path.join(HERE, "wth_worker.py")
WINDOW_FLAG = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", "_runs", "WINDOW-OPEN"))
VERSIONS = {"R": "v0", "C": "v2"}
BAR, STAB, SIG_P = 1.10, 0.25, 0.0372

#: (entry, core, P, k, n_s): SPEC-COMP-M4.3-CHECKS 8.2, as recomputed in CALC-004 v2 Step 2.
JUDGED = [("patterns", 240, 75, 3, 54), ("patterns", 240, 100, 3, 43), ("patterns", 560, 75, 3, 7),
          ("patterns", 560, 100, 3, 7), ("patterns", 764, 75, 3, 7), ("patterns", 764, 100, 3, 7),
          ("population", 240, 75, 3, 54), ("population", 560, 75, 3, 7), ("population", 764, 75, 3, 7)]
#: (core, P): SPEC-COMP-M4.3-CHECKS 8.3; one series each at n_rule pairs.
INFO = [(c, p) for c in (240, 560, 764) for p in (1, 10, 300)]
#: CALC-002 v2 one-thread medians (s), one cycle (SPEC-COMP-M4.3-CHECKS appendix; CALC-004 v2 Step 2).
C2 = {(240, 1): .0270, (240, 16): .0536, (240, 64): .1465, (240, 75): .1879, (240, 256): .5461,
      (560, 1): .0909, (560, 16): .4008, (560, 64): 1.2978, (560, 75): 1.4433, (560, 256): 4.3046,
      (764, 1): .1353, (764, 16): .6387, (764, 64): 2.3921, (764, 75): 2.8366, (764, 256): 8.8421}
CYCLE = [("a", "R"), ("b", "C"), ("a", "C"), ("b", "R")]


def r_est(core, P):
    """R's planning median: CALC-002's one-thread median, or linear interpolation (extrapolation above 256) in P."""
    if (core, P) in C2:
        return C2[(core, P)]
    pts = sorted(p for (c, p) in C2 if c == core)
    lo = max([p for p in pts if p < P], default=None)
    hi = min([p for p in pts if p > P], default=None)
    if hi is None:
        lo, hi = pts[-2], pts[-1]
    a, b = C2[(core, lo)], C2[(core, hi)]
    return a + (b - a) * (P - lo) / (hi - lo)


def n_rule(core, P):
    """Rule 2's own pair count: max(7, ceil(10 s / R's planning median))."""
    return max(7, math.ceil(10 / r_est(core, P)))


def now():
    """UTC time stamp, ISO format."""
    return datetime.now(timezone.utc).isoformat()


def tree_digest(folder):
    """SHA-256 over the sorted relative paths and contents of every file under ``folder`` (no __pycache__).

    Returns:
        (hex digest, file count).
    """
    h, n = hashlib.sha256(), 0
    for root, dirs, files in os.walk(folder):
        dirs[:] = sorted(d for d in dirs if d != "__pycache__")
        for f in sorted(files):
            p = os.path.join(root, f)
            h.update(os.path.relpath(p, folder).encode() + b"\0")
            with open(p, "rb") as fh:
                h.update(fh.read())
            n += 1
    return h.hexdigest(), n


def slot_digests():
    """Tree digest of each of the four slots, keyed ``<slot>/<version>``."""
    return {f"{s}/{v}": tree_digest(os.path.join(HERE, f"slot-{s}", v))[0] for s in "ab" for v in ("v0", "v2")}


def env1():
    """The environment for a worker: one BLAS thread, no BWR_* variable."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("BWR_")}
    for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
        env[v] = "1"
    return env


class Worker:
    """One fresh worker process of one version in one slot."""

    def __init__(self, version, slot, entry, core, P):
        """Start the worker and read its ready line (raises RuntimeError on failure or > 1 BLAS thread)."""
        folder = os.path.join(HERE, f"slot-{slot}", version)
        self.p = subprocess.Popen([sys.executable, "-I", "-B", WORKER, folder, entry, str(core), str(P)],
                                  stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, env=env1(), cwd=HERE)
        line = self.p.stdout.readline()
        if not line:
            raise RuntimeError(f"worker {version}/{slot} failed to start")
        self.info = json.loads(line)
        self.info.update(slot=slot, version_folder=version)
        if self.info["blas"] != 1:
            raise RuntimeError(f"worker ran with {self.info['blas']} BLAS threads: void")

    def time(self):
        """Time one call; return seconds."""
        self.p.stdin.write("t\n")
        self.p.stdin.flush()
        line = self.p.stdout.readline()
        if not line:
            raise RuntimeError("worker died")
        return json.loads(line)["t"]

    def close(self):
        """Stop the worker."""
        try:
            self.p.stdin.write("q\n")
            self.p.stdin.flush()
        except BrokenPipeError:
            pass
        self.p.wait(timeout=60)


def sstat(c):
    """Median, Q1, Q3, IQR / median and RSE (11.6.1 (1)) of one series' ratios."""
    q1, m, q3 = np.percentile(c, [25, 50, 75])
    return dict(n=len(c), m=float(m), iqr=float((q3 - q1) / m), rse=float(0.93 * ((q3 - q1) / m) / math.sqrt(len(c))))


def verdict(series):
    """Verdict of one configuration from its series records: pass (M <= 1.10), fail (M - 2 SE > 1.10) or unresolved.

    SE = sqrt((sig_p^2 + mean of (RSE m)^2) / k) (11.6.1 (3), sigma_c = 0). The window uses it only to decide
    a rerun; the notebook judges (with the chi-square check as well).
    """
    ss = [sstat(np.array([b / a for a, b in s["pairs"]])) for s in series]
    ms = np.array([s["m"] for s in ss])
    w2 = np.mean([(s["rse"] * s["m"]) ** 2 for s in ss])
    M, se = ms.mean(), math.sqrt((SIG_P ** 2 + w2) / len(ss))
    return "pass" if M <= BAR else ("fail" if M - 2 * se > BAR else "unresolved")


def loadavg():
    """The 1, 5 and 15-minute load averages."""
    return list(os.getloadavg())


def run_series(entry, core, P, n_s, r_slot, first, kind, j):
    """Run one paired series and return its record (see the module docstring)."""
    c_slot = "b" if r_slot == "a" else "a"
    rec = dict(kind=kind, entry=entry, core=core, P=P, series=j, n_s=n_s, r_slot=r_slot, first=first,
               utc_start=now(), loadavg_before=loadavg())
    order = ("R", "C") if first == "R" else ("C", "R")
    w = {}
    for role in order:   # spawn order follows ``first``
        w[role] = Worker(VERSIONS[role], r_slot if role == "R" else c_slot, entry, core, P)
    pairs, need = [], max(7, n_s)
    try:
        while len(pairs) < need or sum(p[0] for p in pairs) < 10.0:
            t = {}
            for role in order:
                t[role] = w[role].time()
            pairs.append((t["R"], t["C"]))
            if len(pairs) > 5000:
                raise RuntimeError("stopping rule not reached in 5000 pairs")
    finally:
        for x in w.values():
            x.close()
    rec.update(setup={k: x.info for k, x in w.items()}, pairs=pairs, utc_end=now(), loadavg_after=loadavg())
    return rec


def header(stage):
    """The raw file's header record."""
    return dict(kind="header", stage=stage, utc_start=now(), loadavg_start=loadavg(), tree_sha256=slot_digests(),
                window_open=os.path.exists(WINDOW_FLAG),
                machine=dict(platform=platform.platform(), cpus=os.cpu_count(), python=platform.python_version(),
                             numpy=np.__version__))


def writer(path):
    """Open a new raw file (refuses to overwrite) and return a function that appends one record."""
    if os.path.exists(path):
        raise SystemExit(f"{path} exists: move it first (a raw file is never overwritten)")
    f = open(path, "w")

    def put(rec):
        f.write(json.dumps(rec) + "\n")
        f.flush()
        if rec.get("kind") in ("series", "replacement", "rerun", "process"):
            m = ""
            if "pairs" in rec:
                s = sstat(np.array([b / a for a, b in rec["pairs"]]))
                m = f" n {s['n']} median c {s['m']:.4f} IQR/med {s['iqr']:.3f}"
            print(rec["kind"], rec.get("entry", ""), rec.get("core", ""), rec.get("P", ""), rec.get("series", ""),
                  rec.get("version", ""), m, flush=True)
    return put


def stage_slots():
    """Check the slots and write slot-hashes.tsv."""
    rows = []
    for s in "ab":
        for v in ("v0", "v2"):
            d, n = tree_digest(os.path.join(HERE, f"slot-{s}", v))
            rows.append((f"slot-{s}/{v}", d, n))
    for v in ("v0", "v2"):
        a = [r for r in rows if r[0] == f"slot-a/{v}"][0]
        b = [r for r in rows if r[0] == f"slot-b/{v}"][0]
        assert a[1:] == b[1:], f"slots of {v} differ"
    with open(os.path.join(HERE, "slot-hashes.tsv"), "w") as f:
        for r in rows:
            f.write("\t".join(map(str, r)) + "\n")
    print(open(os.path.join(HERE, "slot-hashes.tsv")).read())


def stage_precheck(out):
    """The M4 standing pre-check (11.3); returns the exit code (0 pass, 3 fail)."""
    put = writer(out)
    put(header("precheck"))
    pooled, seq = {"v0": [], "v2": []}, 0
    for rnd in range(1, 6):
        order = ("v0", "v2") if rnd % 2 else ("v2", "v0")
        for i, v in enumerate(order):
            # v0 uses slot a in odd rounds and b in even rounds; v2 the other slot
            slot = ("a" if rnd % 2 else "b") if v == "v0" else ("b" if rnd % 2 else "a")
            seq += 1
            lb = loadavg()
            w = Worker(v, slot, "population", 240, 75)
            times = [w.time() for _ in range(5)]
            w.close()
            pooled[v] += times
            put(dict(kind="process", seq=seq, round=rnd, version=v, slot=slot, times=times, warm=w.info["warm"],
                     blas=w.info["blas"], model_version=w.info["version"], loadavg_before=lb, loadavg_after=loadavg()))
    t_ref, t_test = float(np.median(pooled["v0"])), float(np.median(pooled["v2"]))
    ok = t_ref / t_test >= 0.80
    put(dict(kind="footer", utc_end=now(), loadavg_end=loadavg(), t_ref=t_ref, t_test=t_test, ratio=t_ref / t_test,
             verdict="pass" if ok else "fail"))
    print(f"t_ref {t_ref:.5f} t_test {t_test:.5f} ratio {t_ref / t_test:.4f} -> {'PASS' if ok else 'FAIL'}")
    return 0 if ok else 3


def stage_wth(out):
    """WT-h: the judged rows, replacements (rule 3), then reruns of unresolved configurations."""
    put = writer(out)
    put(header("wth"))
    planned = {}
    kmax = max(k for *_, k, _ in JUDGED)
    for j in range(1, kmax + 1):
        for e, core, P, k, n_s in JUDGED:
            if j <= k:
                r_slot, first = CYCLE[(j - 1) % 4]
                rec = run_series(e, core, P, n_s, r_slot, first, "series", j)
                put(rec)
                planned.setdefault((e, core, P), {})[j] = rec
    # rule 3: one replacement per unstable series, in its own cell, after all planned series
    for (e, core, P), d in planned.items():
        n_s = [x for x in JUDGED if x[:3] == (e, core, P)][0][4]
        for j, rec in sorted(d.items()):
            if sstat(np.array([b / a for a, b in rec["pairs"]]))["iqr"] > STAB:
                rep = run_series(e, core, P, n_s, rec["r_slot"], rec["first"], "replacement", j)
                put(rep)
                d[j] = rep
    # unresolved configurations: one rerun of k series (rule 3; 11.2)
    for (e, core, P), d in planned.items():
        if verdict(list(d.values())) == "unresolved":
            k, n_s = [x for x in JUDGED if x[:3] == (e, core, P)][0][3:]
            for j in range(1, k + 1):
                r_slot, first = CYCLE[(j - 1) % 4]
                rec = run_series(e, core, P, n_s, r_slot, first, "rerun", j)
                put(rec)
                if sstat(np.array([b / a for a, b in rec["pairs"]]))["iqr"] > STAB:
                    rep = run_series(e, core, P, n_s, r_slot, first, "rerun-replacement", j)
                    put(rep)
    put(dict(kind="footer", utc_end=now(), loadavg_end=loadavg()))


def stage_wth2(out):
    """WT-h2: the information rows, one series each, then any replacement (rule 3)."""
    put = writer(out)
    put(header("wth2"))
    done = {}
    for i, (core, P) in enumerate(INFO):
        r_slot, first = CYCLE[i % 4]
        rec = run_series("patterns", core, P, n_rule(core, P), r_slot, first, "series", 1)
        put(rec)
        done[(core, P)] = rec
    for (core, P), rec in done.items():
        if sstat(np.array([b / a for a, b in rec["pairs"]]))["iqr"] > STAB:
            put(run_series("patterns", core, P, rec["n_s"], rec["r_slot"], rec["first"], "replacement", 1))
    put(dict(kind="footer", utc_end=now(), loadavg_end=loadavg()))


def main():
    """Command line (see the module docstring)."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", required=True, choices=["slots", "precheck", "wth", "wth2"])
    ap.add_argument("--out")
    a = ap.parse_args()
    if a.stage == "slots":
        stage_slots()
    elif a.stage == "precheck":
        sys.exit(stage_precheck(a.out))
    elif a.stage == "wth":
        stage_wth(a.out)
    else:
        stage_wth2(a.out)


if __name__ == "__main__":
    main()
