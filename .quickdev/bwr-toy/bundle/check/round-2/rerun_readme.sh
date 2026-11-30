#!/bin/bash
# Checker round 2: run README section 2 and 3 commands in order in the copy, logging each command, its output and exit code.
# Run from the copy root; appends to the log path given as $1.
LOG="$1"
run() { echo "\$ $*" >> "$LOG"; s=$(date +%s); "$@" >> "$LOG" 2>&1; e=$?; echo "(exit $e, $(( $(date +%s) - s )) s)" >> "$LOG"; }
echo "-- Rerun from README alone (section 2, then section 3) --" >> "$LOG"
run python3 -m pip install -r src/requirements.txt
run python3 calcs/make_data.py
run python3 -m pytest -q src/test_bwr_toy.py
run python3 calcs/s3_trends.py
run python3 calcs/s3b_cluster_diagnosis.py
run python3 calcs/s1_timing.py
run python3 calcs/s4_s5_constraints_and_conflict.py
run python3 src/run_bwr_benchmark.py run --seeds 20 --problems BWR-cost BWR-margin --out out/bench/raw.json.gz
run python3 src/run_bwr_benchmark.py analyze --raw out/bench/raw.json.gz --out out/bench
echo "RERUN DONE" >> "$LOG"
