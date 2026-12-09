#!/usr/bin/env bash
# CLI rows of TEST-PLAN-MC02 (MC2-C1, MC2-C2): run both command lines at b1a28ca (R), L and M,
# on each core, and compare stdout byte for byte.
# Usage: cli_checks.sh <out_dir>   (worktrees at /tmp/mc02-R, /tmp/mc02-L, /tmp/mc02-M)
# Writes <out_dir>/cli/<tree>-<cmd>-<core>-<case>.{out,err,rc} and prints a summary.
# Expected (EXTRAP v1.1 3.5, B-14.7): L stdout == R stdout everywhere (loadings move nothing);
# M stdout == L stdout except the 764 `--random 5 --seed 0` table, row 4, L_EFPD 880.4 -> 890.5.
set -u
out=$1/cli; mkdir -p "$out"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
for t in R L M; do
  for cmd in toybwr ssga.bwr_toy; do
    for core in bwr_toy_data.json bwr_toy_data_560.json bwr_toy_data_764.json; do
      for case in random5 reference; do
        if [ $case = random5 ]; then args="--random 5 --seed 0"; else args="--reference"; fi
        f="$out/$t-$cmd-${core%.json}-$case"
        (cd /tmp/mc02-$t && python -m $cmd $args --data toybwr/data/$core > $f.out 2> $f.err; echo $? > $f.rc)
      done
    done
  done
done
for cmd in toybwr ssga.bwr_toy; do
  for core in bwr_toy_data bwr_toy_data_560 bwr_toy_data_764; do
    for case in random5 reference; do
      a=$out/R-$cmd-$core-$case; b=$out/L-$cmd-$core-$case; c=$out/M-$cmd-$core-$case
      rl=$(cmp -s $a.out $b.out && echo same || echo DIFF)
      lm=$(cmp -s $b.out $c.out && echo same || echo DIFF)
      echo "$cmd $core $case: rc R/L/M $(cat $a.rc)/$(cat $b.rc)/$(cat $c.rc); stdout R-L $rl; L-M $lm; stderr M: $(cat $c.err)"
      [ $lm = DIFF ] && diff $b.out $c.out | sed 's/^/    /'
    done
  done
done
for core in bwr_toy_data bwr_toy_data_560 bwr_toy_data_764; do
  for case in random5 reference; do
    cmp -s $out/M-toybwr-$core-$case.out $out/M-ssga.bwr_toy-$core-$case.out && echo "M both command lines equal: $core $case" || echo "M command lines DIFFER: $core $case"
  done
done
