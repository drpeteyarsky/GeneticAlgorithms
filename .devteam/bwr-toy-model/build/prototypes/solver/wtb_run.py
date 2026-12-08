"""Timing window WT-b (T-M4.3-3) and its standing pre-check (T-M4.3-12): raw times for CALC-004 v1.

What it does
    ``--stage precheck``  SPEC-TECH-001 11.3 "The M4 standing pre-check", window WT-b. One short unpaired
        series per version at 240 / P = 75: 5 fresh processes per version, each with 1 untimed warm-up and
        5 timed calls of the headline call ``reference_ga.evaluate_population(lay, genomes, n_cycles=1)``
        (the reference genome plus 74 genomes from ``default_rng(2026)``), through the unchanged
        ``timing_worker.Worker`` with one BLAS thread. The processes run one at a time and alternate
        between the versions; the version that goes first alternates by round; in round r the
        reference runs from slot a when r is even and from slot b when r is odd, and the version under
        test from the other slot (11.1 rule 2c). Reference = ``v0`` (main before hardening), version under
        test = ``ck`` (the team branch at 7038417 with the M4.3 prototype checks).
    ``--stage wtb``  The checks-alone row of CALC-004 (SPEC-COMP-M4.3-CHECKS 8.4) on ``ck`` alone: each of
        240, 560 and 764 at P = 75 and P = 100, k = 3 series per configuration, series-major order (series
        1 of every configuration, then series 2, then 3). A series is one fresh worker process of ``ck``
        from one slot (a, b, a for series 1, 2, 3). It builds ``ToyBWR(<core file>)``, takes X = the first
        P rows of ``default_rng(2026).random((300, n_cand))`` and ``pat = m.decode(X)``, makes one untimed
        warm-up of each timed call, then pairs: in each pair it times one ``m.evaluate_patterns(pat)``
        and one call of the checks a GA evaluation pays, ``checks.as_keys(X, ...)`` followed by
        ``checks.as_patterns(pat, ...)``; the checks go first in odd pairs (1st, 3rd, ...) and second in
        even pairs. After each pair it also times ``m.decode(X)`` alone (information). Each timed call
        runs after ``gc.collect()`` with ``time.perf_counter`` around the call only. A series stops when
        at least 7 pairs are done and its evaluation calls add up to at least 10 s (11.1 rule 2). A
        series whose IQR / median of f_i = t_checks / t_eval is above 0.25 is replaced once, in the same
        slot, after all planned series (11.1 rule 3, 2c).

    Every process is written to the raw file as one JSON line when it ends, with its load averages
    before and after and its BLAS thread count. A raw file is never overwritten. The statistics and the
    verdicts are computed in ``build/calcs/CALC-004-timing-overhead.ipynb``, not here.

Usage
    python3 -B wtb_run.py --stage precheck --out wtb-T-M4.3-12/precheck.jsonl
    python3 -B wtb_run.py --stage wtb --out wtb-T-M4.3-12/wtb.jsonl

Raises
    SystemExit if the raw file exists, or a process reports a BLAS thread count other than 1 (11.1
    rule 1: the run is void and stops).

Assumptions
    Linux; ``timing_worker.py`` and ``slot-a/``, ``slot-b/`` (holding ``v0`` and ``ck``) sit next to this
    file; the machine is otherwise idle (the load averages are recorded so that this can be checked).
"""
import argparse
import gc
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import timing_worker as tw  # noqa: E402  (unchanged worker: Worker, prepared, slot_dir, tree_digest, machine_info)

REF, TEST = "v0", "ck"
CFG_HEAD = dict(core=240, P=75, cycles=1)
CORE_FILES = {240: "bwr_toy_data.json", 560: "bwr_toy_data_560.json", 764: "bwr_toy_data_764.json"}
WTB_CONFIGS = [(240, 75), (240, 100), (560, 75), (560, 100), (764, 75), (764, 100)]
K = 3
SERIES_SLOTS = ("a", "b", "a")
MIN_PAIRS, MIN_TIME_S, STABILITY = 7, 10.0, 0.25
THREAD_VARS = ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS")


def utc():
    """Return the current UTC time as ISO text."""
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def slot_path(slot, name):
    """Return the absolute path of version ``name`` in export slot ``slot``."""
    return os.path.join(tw.slot_dir(slot), name)


# ------------------------------------------------------------------------------------- pre-check

def precheck_process(version, slot, calls):
    """Run one fresh pre-check process of ``version`` from ``slot``: 1 warm-up and ``calls`` timed calls.

    Returns:
        dict with the warm-up time, the timed times (s), BLAS threads, export, pid, wall clock and
        load averages before and after.

    Raises:
        timing_worker.WorkerError: if the child fails.
    """
    la0 = os.getloadavg()
    t0 = time.time()
    w = tw.prepared(slot_path(slot, version), "1", CFG_HEAD)
    try:
        warm = w.send("call", cycles=1)["t"]
        ts = [w.send("call", cycles=1)["t"] for _ in range(calls)]
    finally:
        w.close()
    return dict(version=version, slot=slot, warm=warm, times=ts, blas=w.env.get("blas_threads"),
                export=w.env.get("export"), pid=w.env.get("pid"), t_start_unix=t0, t_end_unix=time.time(),
                loadavg_before=la0, loadavg_after=os.getloadavg())


def run_precheck(out, rounds, calls):
    """The pre-check stage: ``rounds`` rounds of one process per version; returns 0."""
    digests = {f"{s}/{v}": tw.tree_digest(slot_path(s, v))[0] for s in "ab" for v in (REF, TEST)}
    with open(out, "x") as f:
        def put(obj):
            """Write one JSON line and flush, so a stopped run keeps every finished process."""
            f.write(json.dumps(obj) + "\n")
            f.flush()
        put(dict(kind="header", stage="precheck", window="WT-b", rounds=rounds, calls=calls, ref=REF, test=TEST,
                 config="240/P75/1cyc", tree_sha256=digests, machine=tw.machine_info(),
                 timing_worker_sha256=tw.file_sha256(tw.__file__), utc_start=utc(), loadavg_start=os.getloadavg(),
                 pass_rule="PASS iff t_ref / t_test >= 0.80 (pooled medians of all timed calls, point values)"))
        seq = 0
        for r in range(rounds):
            ref_slot = "a" if r % 2 == 0 else "b"
            order = [(REF, ref_slot), (TEST, tw.other_slot(ref_slot))]
            if r % 2 == 1:
                order.reverse()
            for v, s in order:
                rec = precheck_process(v, s, calls)
                seq += 1
                rec.update(kind="process", seq=seq, round=r)
                put(rec)
                if rec["blas"] != 1:
                    sys.exit(f"void: {v} reported {rec['blas']} BLAS threads (11.1 rule 1)")
        put(dict(kind="footer", utc_end=utc(), loadavg_end=os.getloadavg(), processes=seq))
    return 0


# ------------------------------------------------------------------------------------- WT-b child

def child(export, core, P):
    """Run one WT-b series in this (fresh) process and print its record as one JSON line.

    Args:
        export: the slot copy of the version under test.
        core, P: configuration.

    Returns:
        0. The record holds per pair the evaluation, checks and decode times and which went first.
    """
    sys.path.insert(0, export)
    import numpy as np
    import toybwr
    from toybwr import checks
    where = os.path.dirname(os.path.dirname(os.path.abspath(toybwr.__file__)))
    if os.path.realpath(where) != os.path.realpath(export):
        raise RuntimeError(f"toybwr imported from {where}, not {export}")
    t_load0 = time.perf_counter()
    m = toybwr.ToyBWR(os.path.join(export, "toybwr", "data", CORE_FILES[core]))
    t_load = time.perf_counter() - t_load0
    X = np.random.default_rng(2026).random((300, m.n_cand))[:P]
    pat = m.decode(X)
    ctx_k = f"ToyBWR.decode(keys) [{m._data_name}]"
    ctx_p = f"ToyBWR.evaluate_patterns(pat) [{m._data_name}]"

    def ev():
        """The evaluation call."""
        m.evaluate_patterns(pat)

    def ck():
        """The checks a GA evaluation pays: decode's key check, then evaluate_patterns' pattern check."""
        checks.as_keys(X, m.n_cand, ctx_k)
        checks.as_patterns(pat, m.n_pos, m.n_cand, ctx_p)

    def dec():
        """The decode step (information)."""
        m.decode(X)

    def timed(fn):
        """Time one call after gc.collect(); return seconds."""
        gc.collect()
        t0 = time.perf_counter()
        fn()
        return time.perf_counter() - t0

    warm = dict(eval=timed(ev), checks=timed(ck), decode=timed(dec))
    pairs = []
    tot = 0.0
    while len(pairs) < MIN_PAIRS or tot < MIN_TIME_S:
        i = len(pairs) + 1
        checks_first = i % 2 == 1
        if checks_first:
            tc, te = timed(ck), timed(ev)
        else:
            te, tc = timed(ev), timed(ck)
        td = timed(dec)
        tot += te
        pairs.append(dict(i=i, checks_first=checks_first, t_eval=te, t_checks=tc, t_decode=td))
    print(json.dumps(dict(ok=True, pid=os.getpid(), blas=tw.blas_threads(), numpy=np.__version__,
                          env={v: os.environ.get(v) for v in THREAD_VARS}, export=export, t_load=t_load,
                          n_pos=int(m.n_pos), n_cand=int(m.n_cand), warm=warm, pairs=pairs)))
    return 0


def run_series(core, P, slot):
    """Start one fresh WT-b child of ``ck`` from ``slot`` with one BLAS thread; return its record."""
    env = dict(os.environ)
    for v in THREAD_VARS:
        env[v] = "1"
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env.pop("PYTHONPATH", None)
    export = slot_path(slot, TEST)
    la0 = os.getloadavg()
    t0 = time.time()
    p = subprocess.run([sys.executable, "-B", os.path.abspath(__file__), "--stage", "child", "--export", export,
                        "--core", str(core), "--P", str(P)], env=env, cwd=export, capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"child failed ({core}/{P}, slot {slot}):\n{p.stderr}")
    rec = json.loads(p.stdout.strip().splitlines()[-1])
    rec.update(core=core, P=P, slot=slot, t_start_unix=t0, t_end_unix=time.time(), loadavg_before=la0,
               loadavg_after=os.getloadavg())
    return rec


def iqr_over_median(f):
    """IQR / median of the list f (numpy.percentile default interpolation)."""
    import numpy as np
    q1, med, q3 = np.percentile(f, [25, 50, 75])
    return float((q3 - q1) / med)


def run_wtb(out):
    """The WT-b stage: k = 3 series per configuration, series-major, then any replacement series; returns 0."""
    digests = {f"{s}/{TEST}": tw.tree_digest(slot_path(s, TEST))[0] for s in "ab"}
    with open(out, "x") as f:
        def put(obj):
            """Write one JSON line and flush."""
            f.write(json.dumps(obj) + "\n")
            f.flush()
        put(dict(kind="header", stage="wtb", window="WT-b", version=TEST, configs=WTB_CONFIGS, k=K,
                 series_slots=SERIES_SLOTS, min_pairs=MIN_PAIRS, min_eval_time_s=MIN_TIME_S, stability_limit=STABILITY,
                 tree_sha256=digests, machine=tw.machine_info(), utc_start=utc(), loadavg_start=os.getloadavg(),
                 rule="pass when F <= 0.02; clear fail when F - 2 SE > 0.02; else unresolved (SPEC-COMP-M4.3-CHECKS 8.4)"))
        seq = 0
        unstable = []
        for j in range(K):
            for core, P in WTB_CONFIGS:
                rec = run_series(core, P, SERIES_SLOTS[j])
                seq += 1
                f_i = [p["t_checks"] / p["t_eval"] for p in rec["pairs"]]
                rec.update(kind="series", seq=seq, series=j + 1, replacement=False, iqr_over_median_f=iqr_over_median(f_i))
                put(rec)
                if rec["blas"] != 1:
                    sys.exit(f"void: series {seq} reported {rec['blas']} BLAS threads (11.1 rule 1)")
                if rec["iqr_over_median_f"] > STABILITY:
                    unstable.append((core, P, j))
        for core, P, j in unstable:                     # rule 3 / 2c: one replacement, same cell, after the plan
            rec = run_series(core, P, SERIES_SLOTS[j])
            seq += 1
            f_i = [p["t_checks"] / p["t_eval"] for p in rec["pairs"]]
            rec.update(kind="series", seq=seq, series=j + 1, replacement=True, iqr_over_median_f=iqr_over_median(f_i))
            put(rec)
        put(dict(kind="footer", utc_end=utc(), loadavg_end=os.getloadavg(), series=seq, replaced=len(unstable)))
    return 0


def main(argv=None):
    """Parse the options and run one stage. Returns the stage's exit code."""
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--stage", choices=("precheck", "wtb", "child"), required=True)
    ap.add_argument("--out")
    ap.add_argument("--rounds", type=int, default=5)
    ap.add_argument("--calls", type=int, default=5)
    ap.add_argument("--export")
    ap.add_argument("--core", type=int)
    ap.add_argument("--P", type=int)
    a = ap.parse_args(argv)
    if a.stage == "child":
        return child(a.export, a.core, a.P)
    if os.path.exists(a.out):
        sys.exit(f"{a.out} exists; a raw file is never overwritten")
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    return run_precheck(a.out, a.rounds, a.calls) if a.stage == "precheck" else run_wtb(a.out)


if __name__ == "__main__":
    sys.exit(main())
