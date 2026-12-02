"""QA window WT-4: re-time the two judged headline readings of CALC-007 v5 with the reviewed timing worker.

Runs, in order, the headline configuration only (240 / P = 75 / 1 cycle) of the D-0013 plans:
  * WT-2's v0 / L4 at the plan's k x n_s (3 x 65);
  * WT-P's v0 / Lv at the plan's k x n_s (4 x 65).
The information series (P = 1, 560 and 764) are dropped; nothing else in the plan is changed. The worker's
own ``run_session`` does the timing, slots and cycle of four. Each raw file is written once, never overwritten.

Usage: python3 -B wt4.py OUT_DIR
"""
import argparse
import importlib.util
import json
import os
import sys
import time

WORKER = "/home/user/ga/.devteam/bwr-toy-model/build/prototypes/solver/timing_worker.py"
spec = importlib.util.spec_from_file_location("timing_worker", WORKER)
tw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tw)

out_dir = sys.argv[1]
args = argparse.Namespace(threads="1", min_pairs=tw.MIN_REPEATS, min_time=tw.MIN_TIME_S, min_time_on="reference",
                          max_pairs=2000, stability_limit=tw.STABILITY_LIMIT, slots=True, slot_root=None)
for src_window, tag in (("WT-2", "L4"), ("WT-P", "Lv")):
    plan = tw.d0013_plan(src_window)
    plan["configurations"] = [c for c in plan["configurations"] if (c["core"], c["P"], c["cycles"]) == (240, 75, 1)]
    plan["window"] = f"WT-4 ({src_window} headline rerun, QA)"
    raw = os.path.join(out_dir, f"WT-4-{tag}.json")
    if os.path.exists(raw):
        raise SystemExit(f"{raw} exists")
    with open("/proc/loadavg") as f:
        print(f"start {tag} {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())} {f.read().strip()}", flush=True)
    t0 = time.time()
    rec = tw.run_session(plan, args, raw_path=raw)
    rec.update(session_end=time.strftime("%Y-%m-%dT%H:%M:%S%z"), wall_s=time.time() - t0)
    tw.write_json_atomic(raw, rec)
    with open("/proc/loadavg") as f:
        print(f"end {tag} {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())} {f.read().strip()} "
              f"wall {rec['wall_s']:.0f} s", flush=True)
