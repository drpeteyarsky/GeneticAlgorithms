#!/bin/bash
# CLI checks for TEST-PLAN-MC01 v1.1 rows MC-5a..MC-5j, MC-5l (both commands) and MC-R4a, MC-R4b (X200 vs XB).
# Usage: cli_checks.sh <XB root> <X200 root> <log dir>. Writes one block per case: argv, exit, stdout sha, stderr.
# Assumes python with numpy/scipy; runs each command in the tree's root as working directory.
XB=$1; X2=$2; L=$3; mkdir -p $L/cli; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
run() { # tag tree module args...
  local tag=$1 tree=$2 mod=$3; shift 3
  ( cd $tree && python -m $mod "$@" > $L/cli/$tag.out 2> $L/cli/$tag.err; echo $? > $L/cli/$tag.rc )
}
python -c "import numpy as np; np.savetxt('/tmp/mc01-K3.csv', np.random.default_rng(1).random((3,78)), delimiter=',')"
python -c "import numpy as np; np.savetxt('/tmp/mc01-K108.csv', np.random.default_rng(2).random((2,108)), delimiter=',')"
python -c "import numpy as np; np.savetxt('/tmp/mc01-Kbad.csv', np.random.default_rng(1).random((3,77)), delimiter=',')"
i=0
case5() { # name args...
  local name=$1; shift
  for mod in toybwr ssga.bwr_toy; do run "5-$name-$mod" $XB $mod "$@"; done
  local a=$L/cli/5-$name-toybwr b=$L/cli/5-$name-ssga.bwr_toy
  local same=SAME; cmp -s $a.out $b.out || same=DIFF-OUT; cmp -s $a.err $b.err || same="$same DIFF-ERR(sans prog)"
  [ "$(cat $a.rc)" = "$(cat $b.rc)" ] || same="$same DIFF-RC"
  echo "== MC-5 $name | args: $* | rc $(cat $a.rc)/$(cat $b.rc) | $same | stdout lines $(wc -l < $a.out)"
  echo "   stderr(toybwr): $(head -c 600 $a.err | tr '\n' '|')"
  [ "$(cat $b.err)" != "$(cat $a.err)" ] && echo "   stderr(ssga):   $(head -c 600 $b.err | tr '\n' '|')"
}
case5 5a --fresh-types E45G4 --random 2 --seed 0
for f in toybwr/data/bwr_toy_data.json toybwr/data/bwr_toy_data_560.json toybwr/data/bwr_toy_data_764.json ssga/data/bwr_toy_data.json ssga/data/bwr_toy_data_560.json ssga/data/bwr_toy_data_764.json; do
  case5 "5b-$(echo $f | tr / _)" --fresh-types all --random 2 --seed 0 --data $f; done
case5 5c-all --fresh-types all --version
case5 5c-order --fresh-types E46G4,E45G4 --version
case5 5c-spaces --fresh-types " E45G4 , E46G4 " --version
case5 5d-ref --reference --fresh-types all
case5 5d-rev --fresh-types all --reference
case5 5e-dbl --fresh-types "E45G4,,E46G4" --random 1
case5 5e-empty --fresh-types "" --random 1
case5 5e-trail --fresh-types "E45G4," --random 1
case5 5f-novalue --random 1 --fresh-types
case5 5f-novalue-opt --fresh-types --random 1
case5 5g-unknown --fresh-types E45G9 --random 1
case5 5g-ALL --fresh-types ALL --version
case5 5g-allplus --fresh-types all,E45G4 --version
case5 5h-twice --fresh-types E45G4,E45G4 --random 1
case5 5i-k108 --fresh-types E45G4,E46G4 --keys /tmp/mc01-K108.csv
case5 5i-k78 --fresh-types E45G4,E46G4 --keys /tmp/mc01-K3.csv
case5 5j-nodata --fresh-types all --random 1 --data /nonexistent.json
case5 sweep-repeat --fresh-types E45G4 --fresh-types E46G4 --version
case5 sweep-ref-empty --reference --fresh-types ""
# MC-5l
( cd $XB && python -X importtime -m toybwr --fresh-types all --random 1 --seed 0 > /dev/null 2> $L/cli/5l-importtime.err; echo "== MC-5l rc $? ssga imports: $(grep -c -E '\| *ssga' $L/cli/5l-importtime.err)" )
# MC-R4a / R4b
r4() { # name args...
  local name=$1; shift
  for mod in toybwr ssga.bwr_toy; do
    run "R4-$name-$mod-x200" $X2 $mod "$@"; run "R4-$name-$mod-xb" $XB $mod "$@"
    local a=$L/cli/R4-$name-$mod-x200 b=$L/cli/R4-$name-$mod-xb
    local s=SAME-OUT; cmp -s $a.out $b.out || s=DIFF-OUT
    local ea=$(sed -E 's/bwr-toy-[^ ]*/<ID>/' $a.err) eb=$(sed -E 's/bwr-toy-[^ ]*/<ID>/' $b.err)
    [ "$ea" = "$eb" ] && s="$s SAME-ERR" || s="$s DIFF-ERR"
    echo "== MC-R4 $name $mod | args: $* | rc $(cat $a.rc)/$(cat $b.rc) | $s | err lines $(wc -l < $b.err) | xb err: $(head -c 300 $b.err | tr '\n' '|')"
    [ "$ea" != "$eb" ] && echo "   x200 err: $(head -c 300 $a.err | tr '\n' '|')"
  done
}
r4 i --random 5 --seed 0
for f in toybwr/data/bwr_toy_data.json toybwr/data/bwr_toy_data_560.json toybwr/data/bwr_toy_data_764.json ssga/data/bwr_toy_data.json ssga/data/bwr_toy_data_560.json ssga/data/bwr_toy_data_764.json; do
  r4 "ii-$(echo $f | tr / _)" --random 5 --seed 0 --data $f; done
r4 iii --reference
for f in toybwr/data/bwr_toy_data.json toybwr/data/bwr_toy_data_560.json toybwr/data/bwr_toy_data_764.json; do r4 "iii-$(echo $f | tr / _)" --reference --data $f; done
r4 iv --keys /tmp/mc01-K3.csv
r4 b-nofile --data /nonexistent.json --random 1
r4 b-width --keys /tmp/mc01-Kbad.csv
r4 b-neg --random -1
r4 b-refrand --reference --random 2
