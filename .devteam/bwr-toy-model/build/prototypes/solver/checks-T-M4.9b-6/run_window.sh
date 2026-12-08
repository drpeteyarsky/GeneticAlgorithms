#!/bin/bash
# Window of the checks-alone re-time on T2 (CALC-004 v4 part C, D-0036): WINDOW-OPEN, idle wait
# (load below 0.3, at least 60 s, at most 900 s), the pre-check straight before, and only on a pass
# the checks-alone row. Removes WINDOW-OPEN at the end in every case.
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
log "pre-check start"; python3 -B wtd_run.py --stage precheck --out precheck.jsonl; log "pre-check end, exit $?"
tail -1 precheck.jsonl | grep -q '"passed": true' || { log "pre-check did not pass: the checks-alone row is not timed"; exit 1; }
log "checks-alone start"; python3 -B checks_run.py --out checks.jsonl; log "checks-alone end, exit $?"
