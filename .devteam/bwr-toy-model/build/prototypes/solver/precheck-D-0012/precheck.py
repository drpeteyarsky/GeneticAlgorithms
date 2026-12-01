"""F-0225 pre-check (dispatch D-0013, D-0013 v2 rule from the F-0244 ruling): fresh-process timing of seven versions.

What it does
    Times ``ssga.reference_ga.evaluate_population`` in fresh child processes with one BLAS thread, through
    the unchanged ``timing_worker.Worker`` (as ``investigate-F-0225/fresh_timing.py`` does). Each process is
    started, loads its model and population, makes one untimed warm-up call and then ``N`` timed calls, and
    exits. Versions are interleaved round-robin and the starting version rotates from round to round, so
    slow drift in machine speed does not fall on one version. Every process is written to the raw file as
    one JSON line the moment it ends, in run order (the "recorded order").

Two stages (selected by ``--stage``)
    ``main``   ROUNDS rounds; in each round, configuration 240 / P = 75 / 1 cycle first, then 240 / P = 1 /
               1 cycle; inside a configuration, one process per version in the round's rotated order.
    ``slow``   ROUNDS rounds at 240 / P = 1 / 1 cycle only, same rotation (the 8-process slow-mode runs).

Pass rule (fixed in the D-0013 assignment before any result was read; written here before the run)
    PASS if and only if Lv's ratio t_v0 / t_Lv (v0's pooled median / Lv's pooled median, point value) at
    240 / P = 75 / 1 cycle in the ``main`` stage is at least 0.80. Everything else is reported only.
    The statistics are computed in CALC-007, section "Pre-check (F-0225)", not here.

Usage
    python3 -B precheck.py --stage main --rounds 5 --calls 5 --out RAW.jsonl v0 cheb-v0 L1 Lb L4 Lv Lp
    python3 -B precheck.py --stage slow --rounds 8 --calls 5 --out RAW.jsonl v0 cheb-v0 Lv

Raises
    SystemExit if the raw file exists (a raw file is never overwritten) or a child reports a BLAS thread
    count other than 1 (11.1 rule 1: such a run is void; the script stops rather than continue).

Assumptions
    Linux; the exports sit next to ``timing_worker.py`` (``build/prototypes/solver/<name>``); the machine
    is otherwise idle (the load averages are recorded for every process so that this can be checked).
"""
import argparse
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import timing_worker as tw  # noqa: E402  (unchanged worker; only Worker, prepared, cfg_name, tree_digest used)

CFG_P75 = dict(core=240, P=75, cycles=1)
CFG_P1 = dict(core=240, P=1, cycles=1)


def rotated(versions, r):
    """Return ``versions`` rotated left by ``r`` places (round r starts with version r mod len).

    Args:
        versions: list of version names.
        r: round index, from 0.

    Returns:
        a new list.
    """
    k = r % len(versions)
    return versions[k:] + versions[:k]


def one_process(version, cfg, calls):
    """Run one fresh child: load, one warm-up, ``calls`` timed calls; return its record.

    Args:
        version: export folder name next to ``timing_worker.py``.
        cfg: configuration dict (core, P, cycles).
        calls: number of timed calls.

    Returns:
        dict with the warm-up time, the timed call times (s), the child's BLAS thread count, export
        folder, pid, the parent's wall clock and load averages before and after.

    Raises:
        timing_worker.WorkerError: if the child fails.
    """
    la0 = os.getloadavg()
    t0 = time.time()
    w = tw.prepared(version, "1", cfg)
    try:
        warm = w.send("call", cycles=cfg["cycles"])["t"]
        ts = [w.send("call", cycles=cfg["cycles"])["t"] for _ in range(calls)]
    finally:
        w.close()
    return dict(version=version, cfg=tw.cfg_name(cfg), warm=warm, times=ts, blas=w.env.get("blas_threads"),
                export=w.env.get("export"), pid=w.env.get("pid"), t_start_unix=t0, t_end_unix=time.time(),
                loadavg_before=la0, loadavg_after=os.getloadavg())


def main(argv=None):
    """Parse the options, run the chosen stage and write one JSON line per process. Returns 0."""
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--stage", choices=("main", "slow"), required=True)
    ap.add_argument("--rounds", type=int, required=True)
    ap.add_argument("--calls", type=int, required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("versions", nargs="+")
    a = ap.parse_args(argv)
    if os.path.exists(a.out):
        sys.exit(f"{a.out} exists; a raw file is never overwritten")
    cfgs = [CFG_P75, CFG_P1] if a.stage == "main" else [CFG_P1]
    # Record what was timed: each export's tree digest (same formula as the worker's slot check).
    digests = {v: tw.tree_digest(os.path.join(os.path.dirname(HERE), v))[0] for v in a.versions}
    with open(a.out, "w") as f:
        def put(obj):
            """Write one JSON line and flush, so a stopped run keeps every finished process."""
            f.write(json.dumps(obj) + "\n")
            f.flush()

        put(dict(kind="header", stage=a.stage, rounds=a.rounds, calls=a.calls, versions=a.versions,
                 configs=[tw.cfg_name(c) for c in cfgs], tree_sha256=digests, machine=tw.machine_info(),
                 timing_worker_sha256=tw.file_sha256(tw.__file__),
                 utc_start=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), loadavg_start=os.getloadavg(),
                 pass_rule="PASS iff t_v0/t_Lv (pooled medians, point value) at 240/P75/1cyc, stage main, >= 0.80"))
        seq = 0
        for r in range(a.rounds):
            for cfg in cfgs:
                for v in rotated(a.versions, r):
                    rec = one_process(v, cfg, a.calls)
                    seq += 1
                    rec.update(kind="process", seq=seq, round=r)
                    put(rec)
                    if rec["blas"] != 1:
                        sys.exit(f"void: {v} reported {rec['blas']} BLAS threads (11.1 rule 1)")
        put(dict(kind="footer", utc_end=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                 loadavg_end=os.getloadavg(), processes=seq))
    return 0


if __name__ == "__main__":
    sys.exit(main())
