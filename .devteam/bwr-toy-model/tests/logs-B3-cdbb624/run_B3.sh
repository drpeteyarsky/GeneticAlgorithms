#!/bin/bash
# B3 runs on a fresh export of cdbb624 (D-0031 B3). One log per run; exit code at the end of each log.
B=$1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for v in $(env | grep -o '^BWR_[A-Z_]*'); do unset "$v"; done
run() { log=$B/logs/$1; dir=$2; shift 2; { echo "# cwd: $dir"; echo "# cmd: $*"; date -u +"# start %FT%TZ"; } > $log; (cd $dir && "$@") >> $log 2>&1; echo "exit $?" >> $log; date -u +"# end %FT%TZ" >> $log; }
python3 -c "import sys,numpy,scipy,pytest,platform;print(sys.version.split()[0],numpy.__version__,scipy.__version__,pytest.__version__,platform.platform())" > $B/logs/00-env.log
git -C /home/user/ga-team rev-parse HEAD >> $B/logs/00-env.log
run 01-model-suite.log $B/full python3 -m pytest -q -p no:cacheprovider -rs toybwr/tests
run 02-ga-suite-I-2.log $B/full python3 -m pytest -q -p no:cacheprovider -rs tests
run 03-lock-model-side.log $B/full python3 -m pytest -q -p no:cacheprovider -rs toybwr/tests/test_regression.py
run 04-lock-ga-side.log $B/full python3 -m pytest -q -p no:cacheprovider -rs tests/test_bwr_toy_regression.py
run 05-I-1-shim.log $B/full python3 -m pytest -q -p no:cacheprovider -rs tests/test_cpga_usage_shim.py
run 06-model-only-suite.log $B/mo python3 -m pytest -q -p no:cacheprovider -rs toybwr/tests
run 07-model-only-ssga-findable.log $B/mo python3 -c "import importlib.util;print('ssga findable:', importlib.util.find_spec('ssga') is not None)"
