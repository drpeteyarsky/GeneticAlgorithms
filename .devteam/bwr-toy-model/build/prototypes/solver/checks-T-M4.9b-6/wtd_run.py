"""Window driver of CALC-004 v2: the M4 pre-check, WT-d and WT-d2 (T-M4.4-15, T-M4.4-8).

What it does
    Drives ``wtd_worker.py`` processes under SPEC-TECH-001 11.1 and writes every raw time to a JSON
    lines file. Stages:

    - ``slots``: checks that ``slot-a/<v>`` and ``slot-b/<v>`` are byte-identical for v0 and hd and
      writes ``slot-hashes.tsv`` (11.1 rule 2c).
    - ``precheck``: 11.3 "The M4 standing pre-check": 5 fresh processes per version, alternating
      versions, each 1 untimed warm-up and 5 timed calls of the one-cycle ``evaluate_population`` at
      240 / P = 75. Versions alternate slots from process to process.
    - ``wtd``: the judged rows of 11.2 as SPEC-COMP-M4.3-CHECKS 8.2 and 8.4 plan them. First the nine
      paired configurations (k = 3 series of fresh R/C worker pairs; R = v0, C = hd; n_s from the
      plan), then the checks-alone row (k = 3 one-worker series of hd per core and P). Then the
      replacement series of rule 3 (same cell, after all planned series) and, for a configuration
      still unresolved, one rerun of all its series (11.2 pass rule).
    - ``wtd2``: the nine information configurations of 8.3 (one paired series each, rule 2 only),
      then their replacement series.

Usage
    ``python3 -B wtd_run.py --stage <stage> --out <file.jsonl>`` from this folder. An existing raw
    file is never overwritten.

Series design (11.1 rule 2, 2c)
    Each paired series starts two fresh workers in the spawn order of its cell, sets both up and
    warms both up in that order, then runs pairs: R first in odd pairs, C first in even pairs. It
    stops when it has at least max(7, n_s) pairs and R's timed calls add up to at least 10 s. The
    cycle of four cells is (R first, R in slot a), (C first, R in slot b), (C first, R in slot a),
    (R first, R in slot b); series j of a configuration takes cell j mod 4.

Errors
    RuntimeError when a worker answers an error, runs with more than one BLAS thread, or the slot
    trees differ; the window stops.

Assumptions
    The machine is idle (11.1 rule 4): the caller creates ``_runs/WINDOW-OPEN`` first. The judged
    statistics (11.6.1 (1), (3)) are computed here only to decide replacements and reruns; the
    notebook recomputes everything from the raw file.
"""
import argparse
import datetime
import hashlib
import json
import math
import os
import platform
import subprocess
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
WORKER = os.path.join(HERE, "wtd_worker.py")
VERSIONS = ("v0", "hd")
CELLS = (("R", "a"), ("C", "b"), ("C", "a"), ("R", "b"))
SIG_P, STAB, BAR, F_LIMIT = 0.0372, 0.25, 1.10, 0.02

#: The judged paired configurations (SPEC-COMP-M4.3-CHECKS 8.2, recomputed by plan_checks_appendix.py):
#: (entry, core, P, k, n_s).
JUDGED = [("patterns", 240, 75, 3, 54), ("patterns", 240, 100, 3, 43), ("patterns", 560, 75, 3, 7),
          ("patterns", 560, 100, 3, 7), ("patterns", 764, 75, 3, 7), ("patterns", 764, 100, 3, 7),
          ("population", 240, 75, 3, 54), ("population", 560, 75, 3, 7), ("population", 764, 75, 3, 7)]
#: The checks-alone row (8.4): (core, P), k = 3 each.
CHECKS = [(240, 75), (240, 100), (560, 75), (560, 100), (764, 75), (764, 100)]
#: The information configurations (8.3): evaluate_patterns, one series each.
INFO = [(c, p) for c in (240, 560, 764) for p in (1, 10, 300)]


def now():
    """UTC time stamp, ISO format."""
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def tree_digest(root):
    """Return (SHA-256 over the sorted (relative path, file SHA-256) list, {path: sha}) of a folder."""
    files = {}
    for d, _, names in os.walk(root):
        for n in names:
            p = os.path.join(d, n)
            with open(p, "rb") as f:
                files[os.path.relpath(p, root)] = hashlib.sha256(f.read()).hexdigest()
    h = hashlib.sha256()
    for k in sorted(files):
        h.update(f"{k}\t{files[k]}\n".encode())
    return h.hexdigest(), files


def machine():
    """Machine details for the raw header (11.1 rule 4)."""
    cpu = ""
    try:
        with open("/proc/cpuinfo") as f:
            cpu = next((l.split(":", 1)[1].strip() for l in f if l.startswith("model name")), "")
    except OSError:
        pass
    import scipy
    return dict(cpu=cpu, logical_cpus=os.cpu_count(), os=platform.platform(), python=platform.python_version(),
                numpy=np.__version__, scipy=scipy.__version__)


class Worker:
    """One fresh timing worker process for one version folder."""

    def __init__(self, version, slot):
        """Start ``wtd_worker.py`` on ``slot-<slot>/<version>`` and wait for its ready line."""
        self.version, self.slot = version, slot
        self.p = subprocess.Popen([sys.executable, "-B", WORKER, os.path.join(HERE, f"slot-{slot}", version)],
                                  stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, cwd=HERE)
        self.ready = json.loads(self.p.stdout.readline())

    def ask(self, **cmd):
        """Send one command and return the answer; raise RuntimeError on a worker error."""
        self.p.stdin.write(json.dumps(cmd) + "\n")
        self.p.stdin.flush()
        ans = json.loads(self.p.stdout.readline())
        if "error" in ans:
            raise RuntimeError(f"{self.version}/{self.slot}: {ans['error']}")
        return ans

    def setup(self, entry, core, P):
        """Set the worker up; check one BLAS thread (11.1 rule 1) and return the setup record."""
        s = self.ask(op="setup", entry=entry, core=core, P=P)
        if s["blas"] != 1:
            raise RuntimeError(f"{self.version}/{self.slot} runs with {s['blas']} BLAS threads: void (11.1 rule 1)")
        return s

    def close(self):
        """End the process."""
        try:
            self.p.stdin.write(json.dumps(dict(op="exit")) + "\n")
            self.p.stdin.close()
        except (BrokenPipeError, ValueError):
            pass
        self.p.wait(timeout=60)


class Raw:
    """Append-only JSON lines raw file."""

    def __init__(self, path):
        """Open ``path``; refuse an existing file (raw files are never overwritten)."""
        if os.path.exists(path):
            raise SystemExit(f"{path} exists: move it first")
        self.f = open(path, "w")

    def write(self, rec):
        """Write one record and flush."""
        self.f.write(json.dumps(rec) + "\n")
        self.f.flush()


def iqr_med(x):
    """IQR / median of x (numpy.percentile default)."""
    q1, m, q3 = np.percentile(x, [25, 50, 75])
    return (q3 - q1) / m


def paired_series(raw, stage, entry, core, P, n_s, cell, series, kind):
    """Run one paired series (11.1 rule 2, 2c) and write its record; return the record."""
    first, r_slot = CELLS[cell]
    c_slot = "b" if r_slot == "a" else "a"
    la0 = list(os.getloadavg())
    t_start = now()
    order = [("R", "v0", r_slot), ("C", "hd", c_slot)]
    if first == "C":
        order.reverse()
    w, setup = {}, {}
    try:
        for side, v, s in order:
            w[side] = Worker(v, s)
        for side, _, _ in order:
            setup[side] = w[side].setup(entry, core, P)
        warm = {side: w[side].ask(op="call")["t"] for side, _, _ in order}
        pairs, sum_r, i = [], 0.0, 0
        while i < max(7, n_s) or sum_r < 10.0:
            i += 1
            seq = ("R", "C") if i % 2 == 1 else ("C", "R")
            t = {s: w[s].ask(op="call")["t"] for s in seq}
            pairs.append([t["R"], t["C"]])
            sum_r += t["R"]
    finally:
        for x in w.values():
            x.close()
    c = np.array([p[1] / p[0] for p in pairs])
    rec = dict(kind=kind, stage=stage, entry=entry, core=core, P=P, n_s=n_s, series=series, cell=cell, first=first,
               r_slot=r_slot, c_slot=c_slot, utc_start=t_start, utc_end=now(), loadavg_before=la0,
               loadavg_after=list(os.getloadavg()), setup=setup, warm=warm, pairs=pairs,
               median_c=float(np.median(c)), iqr_med=float(iqr_med(c)))
    raw.write(rec)
    print(f"{kind:12s} {entry:10s} {core}/{P:<3d} s{series} cell{cell} n={len(pairs)} c={rec['median_c']:.4f} "
          f"iqr/med={rec['iqr_med']:.3f} {rec['utc_end']}", flush=True)
    return rec


def checks_series(raw, stage, core, P, series, slot, kind):
    """Run one checks-alone series (SPEC-COMP-M4.3-CHECKS 8.4) and write its record; return it."""
    la0 = list(os.getloadavg())
    t_start = now()
    w = Worker("hd", slot)
    try:
        setup = w.setup("checks", core, P)
        warm = w.ask(op="checks_pair", first="eval")
        pairs, sum_e, i = [], 0.0, 0
        while i < 7 or sum_e < 10.0:
            i += 1
            p = w.ask(op="checks_pair", first="eval" if i % 2 == 1 else "checks")
            pairs.append(p)
            sum_e += p["t_eval"]
    finally:
        w.close()
    f = np.array([p["t_checks"] / p["t_eval"] for p in pairs])
    rec = dict(kind=kind, stage=stage, entry="checks", core=core, P=P, series=series, slot=slot, utc_start=t_start,
               utc_end=now(), loadavg_before=la0, loadavg_after=list(os.getloadavg()), setup=setup, warm=warm,
               pairs=pairs, median_f=float(np.median(f)), iqr_med=float(iqr_med(f)))
    raw.write(rec)
    print(f"{kind:12s} checks     {core}/{P:<3d} s{series} slot {slot} n={len(pairs)} F={rec['median_f']:.6f} "
          f"iqr/med={rec['iqr_med']:.3f} {rec['utc_end']}", flush=True)
    return rec


def rse(x):
    """(median, RSE) of a series by 11.6.1 (1)."""
    q1, m, q3 = np.percentile(x, [25, 50, 75])
    return m, 0.93 * ((q3 - q1) / m) / math.sqrt(len(x))


def verdict_paired(recs):
    """M, SE and the 11.2 verdict of one paired configuration from its series records."""
    ms = [rse(np.array([p[1] / p[0] for p in r["pairs"]])) for r in recs]
    k = len(ms)
    M = sum(m for m, _ in ms) / k
    w2 = sum((s * m) ** 2 for m, s in ms) / k
    se = math.sqrt((SIG_P ** 2 + w2) / k)
    return M, se, "pass" if M <= BAR else ("fail" if M - 2 * se > BAR else "unresolved")


def verdict_checks(recs):
    """F, SE and the 8.4 verdict of one checks-alone configuration from its series records."""
    ms = [rse(np.array([p["t_checks"] / p["t_eval"] for p in r["pairs"]])) for r in recs]
    k = len(ms)
    F = sum(m for m, _ in ms) / k
    w2 = sum((s * m) ** 2 for m, s in ms) / k
    se = math.sqrt(((SIG_P * F) ** 2 + w2) / k)
    return F, se, "pass" if F <= F_LIMIT else ("fail" if F - 2 * se > F_LIMIT else "unresolved")


def stage_slots():
    """Check that the two slots of each version are byte-identical; write slot-hashes.tsv."""
    lines, ok = [], True
    for v in VERSIONS:
        da, fa = tree_digest(os.path.join(HERE, "slot-a", v))
        db, fb = tree_digest(os.path.join(HERE, "slot-b", v))
        ok &= (da == db)
        for k in sorted(fa):
            lines.append(f"{v}\t{k}\t{fa[k]}\t{fb.get(k, '')}\t{'ok' if fa[k] == fb.get(k) else 'MISMATCH'}")
        print(v, da[:16], db[:16], "identical" if da == db else "DIFFERENT", len(fa), "files")
    with open(os.path.join(HERE, "slot-hashes.tsv"), "w") as f:
        f.write("version\tpath\tsha256 slot-a\tsha256 slot-b\tcheck\n" + "\n".join(lines) + "\n")
    if not ok:
        raise RuntimeError("slot trees differ")


def header(raw, stage):
    """Write the raw file's header: stage, time, machine, tree digests of the slots."""
    dig = {f"{s}/{v}": tree_digest(os.path.join(HERE, f"slot-{s}", v))[0] for s in "ab" for v in VERSIONS}
    for v in VERSIONS:
        if dig[f"a/{v}"] != dig[f"b/{v}"]:
            raise RuntimeError(f"slot trees of {v} differ")
    with open(os.path.join(HERE, "EXPORTS.txt")) as f:
        exports = f.read()
    raw.write(dict(kind="header", stage=stage, utc_start=now(), loadavg_start=list(os.getloadavg()),
                   machine=machine(), tree_sha256=dig, exports=exports,
                   window_open=os.path.exists(os.path.join(HERE, "..", "..", "..", "..", "_runs", "WINDOW-OPEN"))))


def stage_precheck(raw):
    """11.3 M4 standing pre-check: 5 + 5 alternating fresh processes at 240 / P = 75, one cycle."""
    seq = 0
    for rnd in range(5):
        vs = VERSIONS if rnd % 2 == 0 else VERSIONS[::-1]
        for v in vs:
            slot = "a" if (rnd % 2 == 0) == (v == "v0") else "b"
            seq += 1
            la0 = list(os.getloadavg())
            w = Worker(v, slot)
            try:
                s = w.setup("population", 240, 75)
                warm = w.ask(op="call")["t"]
                times = [w.ask(op="call")["t"] for _ in range(5)]
            finally:
                w.close()
            raw.write(dict(kind="process", seq=seq, round=rnd, version=v, slot=slot, blas=s["blas"], setup=s,
                           warm=warm, times=times, loadavg_before=la0, loadavg_after=list(os.getloadavg()),
                           utc_end=now()))
            print(f"pre {seq:2d} {v} slot {slot} median {np.median(times):.4f} s", flush=True)
    t = {v: [] for v in VERSIONS}
    with open(raw.f.name) as f:
        for line in f:
            r = json.loads(line)
            if r.get("kind") == "process":
                t[r["version"]] += r["times"]
    ratio = float(np.median(t["v0"]) / np.median(t["hd"]))
    raw.write(dict(kind="footer", utc_end=now(), loadavg_end=list(os.getloadavg()), ratio=ratio,
                   passed=ratio >= 0.80))
    print(f"pre-check t_ref / t_test = {ratio:.4f} -> {'PASS' if ratio >= 0.80 else 'FAIL'}")


def stage_wtd(raw):
    """WT-d: judged paired series, then checks-alone series, then replacements, then reruns."""
    recs = {}
    for entry, core, P, k, n_s in JUDGED:
        recs[(entry, core, P)] = [paired_series(raw, "wtd", entry, core, P, n_s, j % 4, j + 1, "series")
                                  for j in range(k)]
    for core, P in CHECKS:
        recs[("checks", core, P)] = [checks_series(raw, "wtd", core, P, j + 1, "ab"[j % 2], "series")
                                     for j in range(3)]
    # rule 3: a series above the stability limit is replaced once, in its own cell, after the planned series
    for key, rs in recs.items():
        for j, r in enumerate(list(rs)):
            if r["iqr_med"] > STAB:
                if key[0] == "checks":
                    new = checks_series(raw, "wtd", key[1], key[2], r["series"], r["slot"], "replacement")
                else:
                    n_s = next(x[4] for x in JUDGED if x[:3] == key)
                    new = paired_series(raw, "wtd", *key, n_s, r["cell"], r["series"], "replacement")
                rs[j] = new
    # 11.2: an unresolved configuration is rerun once (all its series, fresh), then goes to the Team Lead
    for key, rs in recs.items():
        v = verdict_checks(rs) if key[0] == "checks" else verdict_paired(rs)
        raw.write(dict(kind="verdict", key=list(key), value=v[0], se=v[1], verdict=v[2], round=1))
        if v[2] == "unresolved":
            if key[0] == "checks":
                rr = [checks_series(raw, "wtd", key[1], key[2], j + 1, "ab"[j % 2], "rerun") for j in range(3)]
                v2 = verdict_checks(rr)
            else:
                n_s = next(x[4] for x in JUDGED if x[:3] == key)
                rr = [paired_series(raw, "wtd", *key, n_s, j % 4, j + 1, "rerun") for j in range(3)]
                v2 = verdict_paired(rr)
            raw.write(dict(kind="verdict", key=list(key), value=v2[0], se=v2[1], verdict=v2[2], round=2))
    raw.write(dict(kind="footer", utc_end=now(), loadavg_end=list(os.getloadavg())))


def stage_wtd2(raw):
    """WT-d2: one paired series per information configuration, then replacements (rule 3)."""
    recs = []
    for j, (core, P) in enumerate(INFO):
        recs.append(paired_series(raw, "wtd2", "patterns", core, P, 0, j % 4, 1, "series"))
    for r in recs:
        if r["iqr_med"] > STAB:
            paired_series(raw, "wtd2", "patterns", r["core"], r["P"], 0, r["cell"], 1, "replacement")
    raw.write(dict(kind="footer", utc_end=now(), loadavg_end=list(os.getloadavg())))


def main(argv=None):
    """Parse the stage and output path and run the stage."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", required=True, choices=("slots", "precheck", "wtd", "wtd2"))
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    if a.stage == "slots":
        stage_slots()
        return 0
    raw = Raw(a.out)
    header(raw, a.stage)
    {"precheck": stage_precheck, "wtd": stage_wtd, "wtd2": stage_wtd2}[a.stage](raw)
    return 0


if __name__ == "__main__":
    sys.exit(main())
