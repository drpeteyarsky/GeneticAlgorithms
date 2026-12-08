#!/bin/bash
# Window script of T-M4.9b-12, WT-h and WT-h2 on T2 dbafa59 (CALC-004 v4, D-0036); copied unchanged from wth-T-M4.9-6 except this line.
# Creates _runs/WINDOW-OPEN (heavy compute pauses while it exists), waits at least 60 s and until the
# 1-minute load is below 0.3 (900 s at most), runs the pre-check, and only on a pass runs WT-h and,
# straight after, WT-h2. Removes WINDOW-OPEN at the end. All times and loads go to window.log.
set -u
cd "$(dirname "$0")"
FLAG=../../../../_runs/WINDOW-OPEN
log() { echo "$(date -u +%FT%TZ) load $(cut -d' ' -f1-3 /proc/loadavg) $*" | tee -a window.log; }
touch "$FLAG"; log "WINDOW-OPEN created"
trap 'rm -f "$FLAG"; log "WINDOW-OPEN removed"' EXIT
start=$(date +%s); sleep 60
while :; do
  l=$(cut -d' ' -f1 /proc/loadavg); now=$(date +%s)
  awk -v l="$l" 'BEGIN{exit !(l < 0.3)}' && break
  [ $((now - start)) -ge 900 ] && { log "idle wait ended at 900 s (load not below 0.3)"; break; }
  sleep 5
done
log "idle wait done after $(( $(date +%s) - start )) s"
log "pre-check start"
python3 -B wth_run.py --stage precheck --out precheck.jsonl; rc=$?
log "pre-check end, exit $rc"
if [ $rc -ne 0 ]; then log "pre-check did not pass: WT-h not opened"; exit $rc; fi
log "WT-h start"; python3 -B wth_run.py --stage wth --out wth.jsonl; log "WT-h end, exit $?"
log "WT-h2 start"; python3 -B wth_run.py --stage wth2 --out wth2.jsonl; log "WT-h2 end, exit $?"
