#!/bin/bash
# WT-g on T2 (dbafa59), D-0036 T-M4.9b-5. One core (taskset -c 0), fresh exports, no BWR_* set.
S=$1; L=$2
unset $(env | grep -o '^BWR_[A-Z_]*')
export PYTHONDONTWRITEBYTECODE=1
run() { # name cwd cmd...
  local n=$1 d=$2; shift 2
  { echo "\$ $*"; echo "cwd $d"; echo "start $(date -u +%FT%TZ)"; } > $L/$n.log
  local t0=$(date +%s.%N)
  (cd $d && "$@") >> $L/$n.log 2>&1; local rc=$?
  local t1=$(date +%s.%N)
  { echo "exit $rc"; echo "end $(date -u +%FT%TZ)"; printf "wall %.1f s\n" $(echo "$t1 - $t0" | bc); } >> $L/$n.log
}
{ echo "date $(date -u +%FT%TZ)"; uptime; nproc; python3 -c 'import sys,numpy,scipy,platform,pytest;print(sys.version.split()[0],numpy.__version__,scipy.__version__,pytest.__version__,platform.platform())'; env | grep '^BWR_' || echo "no BWR_* set"; (cd $S/full && python3 -c 'import toybwr;print("MODEL_VERSION",toybwr.MODEL_VERSION, toybwr.ToyBWR().version)'); } > $L/00-env.log 2>&1
run 01-model-suite $S/full taskset -c 0 python3 -m pytest -q -p no:cacheprovider -rs toybwr/tests
run 02-ga-suite $S/full taskset -c 0 python3 -m pytest -q -p no:cacheprovider -rs tests
run 03-lock-model-side $S/full taskset -c 0 python3 -m pytest -q -p no:cacheprovider -rs toybwr/tests/test_regression.py
run 04-lock-ga-side $S/full taskset -c 0 python3 -m pytest -q -p no:cacheprovider -rs tests/test_bwr_toy_regression.py
run 05-isolation $S/full taskset -c 0 python3 -m pytest -v -p no:cacheprovider toybwr/tests/test_isolation.py
run 06-baselines-chosen $S/full taskset -c 0 python3 -c "
import sys, os
sys.path.insert(0, 'tests')
import test_bwr_toy_regression as g
print('GA-side reader BASELINE:', os.path.relpath(g.BASELINE))"
run 07-baseline-model-side $S/full taskset -c 0 python3 -c "
import os, sys, toybwr.tests.test_regression as m
print('model-side reader BASELINE:', os.path.relpath(m.BASELINE))
print('ssga imported:', any(k=='ssga' or k.startswith('ssga.') for k in sys.modules))"
run 08-combined-run-refused $S/full taskset -c 0 python3 -m pytest -q -p no:cacheprovider tests/test_bwr_toy_regression.py toybwr/tests/test_regression.py
run 09-ssga-absent-check $S/modelonly taskset -c 0 python3 -c "import importlib.util as u; print('ssga findable:', u.find_spec('ssga') is not None)"
run 10-model-suite-ssga-absent $S/modelonly taskset -c 0 python3 -m pytest -q -p no:cacheprovider -rs toybwr/tests
