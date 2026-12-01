"""F-0225: fresh-process repeated timing of several versions, via timing_worker.Worker (unchanged).

Each round starts a fresh child per (version, config), loads, warms up once, times N calls.
Versions are interleaved round-robin; round order rotates. Output: JSON lines + a summary table.
Usage: python3 -B fresh_timing.py OUT.jsonl ROUNDS N VERSION [VERSION ...]
"""
import json, os, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import timing_worker as tw

out, rounds, n = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
versions = sys.argv[4:]
cfgs = [dict(core=240, P=75, cycles=1), dict(core=240, P=1, cycles=1)]
res = {}
with open(out, "w") as f:
    f.write(json.dumps(dict(loadavg_start=os.getloadavg())) + "\n")
    for r in range(rounds):
        vs = versions[r % len(versions):] + versions[:r % len(versions)]
        for cfg in cfgs:
            for v in vs:
                w = tw.prepared(v, "1", cfg)
                try:
                    warm = w.send("call", cycles=1)["t"]
                    ts = [w.send("call", cycles=1)["t"] for _ in range(n)]
                finally:
                    w.close()
                rec = dict(round=r, version=v, cfg=tw.cfg_name(cfg), warm=warm, times=ts,
                           blas=w.env["blas_threads"], export=w.env["export"],
                           module_solver=w.env["module_solver"], loadavg=os.getloadavg())
                f.write(json.dumps(rec) + "\n"); f.flush()
                res.setdefault((tw.cfg_name(cfg), v), []).extend(ts)
    f.write(json.dumps(dict(loadavg_end=os.getloadavg())) + "\n")
for cfg in cfgs:
    c = tw.cfg_name(cfg)
    base = np.median(res[(c, versions[0])])
    print(f"{c}")
    for v in versions:
        m = np.median(res[(c, v)])
        q1, q3 = np.percentile(res[(c, v)], [25, 75])
        print(f"  {v:24s} median {m:.4f} s  IQR [{q1:.4f},{q3:.4f}]  t_{versions[0]}/t = {base/m:.3f}  (n={len(res[(c,v)])})")
