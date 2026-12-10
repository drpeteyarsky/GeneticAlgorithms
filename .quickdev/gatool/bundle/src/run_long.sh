#!/usr/bin/env bash
# Long runs of the PoC: the five presets on the 240-bundle core with the stored seeds, then Pete's
# combination cp+ss+spe with 10 seeds, all at default parameters, 4 worker processes each.
# Run from the bundle root:  bash src/run_long.sh   (about 30 minutes on 4 cores)
# Outputs: out/long/<name>/run_seed<k>.json|txt and summary.json|txt; then out/long/compare/ and
# out/preset_match.txt (calcs/preset_match.py).
set -e
cd "$(dirname "$0")/.."
export PYTHONPATH="$PWD/src" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
W=${WORKERS:-4}
python3 -m gatool run --preset specpga   --seeds 0-9 --workers $W --out out/long/specpga
python3 -m gatool run --variant cp+ss+spe --seeds 0-9 --workers $W --out out/long/cp+ss+spe
python3 -m gatool run --preset cpga      --seeds 0-9 --workers $W --out out/long/cpga
python3 -m gatool run --preset reference --seeds 0-9 --workers $W --out out/long/reference
python3 -m gatool run --preset ssga      --seeds 0-9 --workers $W --out out/long/ssga
python3 -m gatool run --preset afga      --seeds 0-4 --workers $W --out out/long/afga
python3 -m gatool compare cp+ss+spe=out/long/cp+ss+spe "Reference GA=data/stored/reference" \
    "CPGA=data/stored/cpga/seeds0-4,data/stored/cpga/seeds5-9" "SSGA=data/stored/ssga" "SPECPGA=data/stored/specpga" \
    --out out/long/compare
python3 calcs/preset_match.py
