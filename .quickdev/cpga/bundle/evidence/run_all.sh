#!/bin/bash
# The Builder's full run sequence (from the bundle root).
# The unfrozen-D_max arm and the two calculations were added for the 2026-12-01 mission change; in that
# relaunch I ran only those three lines (the frozen runs above were not rerun).
set -e
python3 src/run_cpga.py --seeds 0 1 2 3 4 > evidence/run_cpga_seeds.log 2>&1
python3 src/run_reference_ga.py --seeds 0 1 2 3 4 --log-pairs --out out/reference-ga > evidence/run_reference_logged.log 2>&1
for d in 0.5 1 3 4; do echo "--dmax $d"; done | xargs -P 4 -I{} sh -c 'python3 src/run_cpga.py --seed 0 {} --out out/dmax-sweep --no-pairs > /dev/null 2>&1'
python3 src/run_cpga.py --seeds 0 1 2 3 4 --unfreeze --out out/unfrozen > evidence/run_cpga_unfrozen.log 2>&1
python3 calcs/compare.py > evidence/compare.log 2>&1
python3 calcs/convergence_check.py > evidence/convergence_check.log 2>&1
echo done
