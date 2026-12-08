#!/bin/bash
# Window run of CALC-004 v2 (T-M4.4-15 pre-check, T-M4.4-8 WT-d, then WT-d2), from this folder.
# Creates _runs/WINDOW-OPEN (the Test Engineer pauses heavy compute), waits for an idle machine
# (1-minute load below 0.3, at least 60 s, at most 900 s), runs the pre-check; only if it passes,
# runs WT-d and straight after WT-d2; removes WINDOW-OPEN at the end in every case.
cd "$(dirname "$0")"
FLAG=../../../../_runs/WINDOW-OPEN
LOG=window.log
echo "WINDOW-OPEN created $(date -u +%FT%TZ) by the Engineer (D-0020, T-M4.4-15 / T-M4.4-8)" > $FLAG
trap 'rm -f $FLAG; echo "WINDOW-OPEN removed $(date -u +%FT%TZ)" >> $LOG' EXIT
echo "window opened $(date -u +%FT%TZ); load $(cat /proc/loadavg)" >> $LOG
sleep 60
for i in $(seq 1 84); do
  l=$(cut -d' ' -f1 /proc/loadavg)
  if awk "BEGIN{exit !($l < 0.3)}"; then break; fi
  sleep 10
done
echo "idle check done $(date -u +%FT%TZ); load $(cat /proc/loadavg)" >> $LOG
python3 -B wtd_run.py --stage precheck --out precheck.jsonl >> $LOG 2>&1 || exit 1
tail -1 precheck.jsonl | grep -q '"passed": true' || { echo "pre-check FAILED: WT-d does not open" >> $LOG; exit 1; }
echo "WT-d start $(date -u +%FT%TZ); load $(cat /proc/loadavg)" >> $LOG
python3 -B wtd_run.py --stage wtd --out wtd.jsonl >> $LOG 2>&1 || exit 1
echo "WT-d end / WT-d2 start $(date -u +%FT%TZ); load $(cat /proc/loadavg)" >> $LOG
python3 -B wtd_run.py --stage wtd2 --out wtd2.jsonl >> $LOG 2>&1 || exit 1
echo "WT-d2 end $(date -u +%FT%TZ); load $(cat /proc/loadavg)" >> $LOG
