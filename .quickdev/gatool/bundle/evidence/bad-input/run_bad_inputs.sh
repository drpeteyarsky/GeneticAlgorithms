#!/usr/bin/env bash
# Bad-input runs of gatool (one malformed example of each user input).  Run from the bundle root:
#   bash evidence/bad-input/run_bad_inputs.sh > evidence/bad-input/log.txt 2>&1
# The exit code printed is the shell's $? of the gatool command itself.
cd "$(dirname "$0")/../.."
export PYTHONPATH="$PWD/src"
I=evidence/bad-input/inputs
O=evidence/bad-input/out
rm -rf "$O"; mkdir -p "$O"
S="--set ga.pop_size=10 --set ga.n_gen=2 --set ga.n_cycles=2 --seeds 0"
run() { echo "\$ $*"; "$@"; echo "exit: $?"; echo; }
run python3 -m gatool run $I/missing.toml --out $O/a
run python3 -m gatool run $I/malformed.toml --out $O/b
run python3 -m gatool run $I/unknown_section.toml --out $O/c
run python3 -m gatool run --set ga.pop_size='"ten"' --out $O/d
run python3 -m gatool run --set ga.p_mut=1.5 --set ga.n_cycles=1 --set ss.k_mate=2 --out $O/e
run python3 -m gatool run --seeds 0,-1 --out $O/e2
run python3 -m gatool run --seeds a-b --out $O/f
run python3 -m gatool run --variant cp+zz --out $O/g
run python3 -m gatool run --core 300 --out $O/h
run python3 -m gatool run --data $I/no_such_data.json --out $O/i
run python3 -m gatool run --data $I/empty_data.json --out $O/j
run python3 -m gatool run --variant cp --data $I/data_missing_type_B.json $S --out $O/k
run python3 -m gatool run --variant cp --data data/bwr_toy_data_3types.json $S --out $O/l
run python3 -m gatool run --variant ref --data data/bwr_toy_data_3types.json $S --out $O/l2
run python3 -m gatool run --variant cp $S --set spe.debuts=[2] --out $O/m
run python3 -m gatool compare $I/no_such_folder
run python3 -m gatool compare $I/emptyfolder
run python3 -m gatool compare $I/corrupt_stored
run python3 -m gatool run --variant ref --core 560 $S --out $O/n560
run python3 -m gatool compare data/stored/reference $O/l2
run python3 -m gatool compare $O/n560 $O/l2
