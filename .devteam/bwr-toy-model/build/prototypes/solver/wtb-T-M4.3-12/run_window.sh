#!/bin/bash
# T-M4.3-12 pre-check, then WT-b (T-M4.3-3), with the WINDOW-OPEN coordination file of D-0019.
# The file exists from just before the pre-check until WT-b ends (or the pre-check fails); the Test
# Engineer pauses heavy compute while it exists. Waits about 60 s, then until the 1-minute load is
# below 0.3 (at most 20 minutes), records it, and runs the two stages back to back with nothing between.
W=/home/user/ga/.devteam/bwr-toy-model/build/prototypes/solver
FLAG=/home/user/ga/.devteam/bwr-toy-model/_runs/WINDOW-OPEN
OUT=$W/wtb-T-M4.3-12
LOG=$OUT/window.log
trap 'rm -f "$FLAG"; echo "$(date -u +%FT%TZ) WINDOW-OPEN removed" >> "$LOG"' EXIT
: > "$FLAG"
echo "$(date -u +%FT%TZ) WINDOW-OPEN created; load $(cat /proc/loadavg)" >> "$LOG"
sleep 60
for i in $(seq 1 120); do
  l1=$(cut -d' ' -f1 /proc/loadavg)
  if python3 -c "import sys; sys.exit(0 if float('$l1') < 0.3 else 1)"; then break; fi
  sleep 10
done
echo "$(date -u +%FT%TZ) idle check: load $(cat /proc/loadavg) ($(( 60 + (i-1)*10 )) s after creation)" >> "$LOG"
l1=$(cut -d' ' -f1 /proc/loadavg)
if ! python3 -c "import sys; sys.exit(0 if float('$l1') < 0.3 else 1)"; then
  echo "$(date -u +%FT%TZ) ABORT: load did not fall below 0.3 within 20 minutes; nothing timed" >> "$LOG"; exit 3
fi
cd $W
echo "$(date -u +%FT%TZ) pre-check start" >> "$LOG"
python3 -B wtb_run.py --stage precheck --out $OUT/precheck.jsonl >> "$LOG" 2>&1 || { echo "pre-check script error" >> "$LOG"; exit 4; }
python3 -B - "$OUT/precheck.jsonl" >> "$LOG" 2>&1 <<'PY'
import json, sys, numpy as np
recs = [r for r in map(json.loads, open(sys.argv[1])) if r.get("kind") == "process"]
t = {v: np.median([x for r in recs if r["version"] == v for x in r["times"]]) for v in ("v0", "ck")}
ratio = t["v0"] / t["ck"]
print(f"pre-check t_ref {t['v0']:.6f} s, t_test {t['ck']:.6f} s, ratio {ratio:.4f}: {'PASS' if ratio >= 0.80 else 'FAIL'}")
sys.exit(0 if ratio >= 0.80 else 1)
PY
if [ $? -ne 0 ]; then echo "$(date -u +%FT%TZ) pre-check FAILED: WT-b does not open" >> "$LOG"; exit 5; fi
echo "$(date -u +%FT%TZ) WT-b start; load $(cat /proc/loadavg)" >> "$LOG"
python3 -B wtb_run.py --stage wtb --out $OUT/wtb.jsonl >> "$LOG" 2>&1 || { echo "WT-b script error" >> "$LOG"; exit 6; }
echo "$(date -u +%FT%TZ) WT-b end; load $(cat /proc/loadavg)" >> "$LOG"
