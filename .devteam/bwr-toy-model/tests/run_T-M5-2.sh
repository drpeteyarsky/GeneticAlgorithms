#!/usr/bin/env bash
# run_T-M5-2.sh: the T-M5-2 runs on the 2.0.0 build c477d3b (dispatch D-0026, Test Engineer).
#
# What it does
#   Exports commit c477d3b (and, for controls, a few other commits) with `git archive` into a
#   scratch folder, runs every automatic item of TEST-RESULTS-2.0.0 there, and writes one log per
#   item into tests/logs-T-M5-2/ of the workspace. Each log holds the command, the folder, the start
#   and end time (UTC), the output, the exit status and the wall time.
#
# Usage
#   bash tests/run_T-M5-2.sh <team worktree> <scratch folder>
#   e.g. bash tests/run_T-M5-2.sh /home/user/ga-team /tmp/.../d0026te
#
# Parameters
#   $1  the team-branch worktree; read only, through `git archive`, `git diff` and `git rev-parse`.
#   $2  an empty scratch folder outside the repository; every run happens there.
#
# Returns
#   Exit status 0 when the script ran to the end. Each item's own exit status is in its log; the
#   results document judges them. A failing item does not stop the script.
#
# Assumptions
#   Python 3.13 with numpy, scipy and pytest installed; `taskset` available; no BWR_* variable set.
#   The script writes nothing into the worktree or the repository, and runs no git command that
#   changes state. One BLAS thread is set for every process.
set -u
REPO=$(cd "$1" && pwd)
S=$(mkdir -p "$2" && cd "$2" && pwd)
HERE=$(cd "$(dirname "$0")" && pwd)
LOGS="$HERE/logs-T-M5-2"
mkdir -p "$LOGS"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for v in $(env | grep -o '^BWR_[A-Z_]*'); do unset "$v"; done

T=c477d3b769c110826707e58f1c3e891a25f1bb75   # the 2.0.0 build (head of toybwr-hardening)
B=4871a68b0e00143b377750f4d25bb51b07226364   # commit B of the final version
V0=2de313f9fd1ecc6d00c83d6e9f746afc47066b52  # B0, main before hardening
CPGA=8f657667efee7e564e8d437bc19a70f54c65aa90

# run LOG DIR CMD...: run CMD in DIR on core 0 and log it.
run() {
  local log="$LOGS/$1" dir="$2"; shift 2
  local t0 t1 rc
  t0=$(date +%s.%N)
  {
    echo "\$ $*"
    echo "cwd $dir"
    echo "start $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  } > "$log"
  (cd "$dir" && taskset -c 0 "$@") >> "$log" 2>&1
  rc=$?
  t1=$(date +%s.%N)
  {
    echo "exit $rc"
    echo "end $(date -u +%Y-%m-%dT%H:%M:%SZ)"
    printf 'wall %.1f s\n' "$(echo "$t1 - $t0" | bc)"
  } >> "$log"
}

export_to() {  # export_to COMMIT DIR [PATHS...]
  local c=$1 d=$2; shift 2
  rm -rf "$d"; mkdir -p "$d"
  git -C "$REPO" archive "$c" "$@" | tar -x -C "$d"
}

# --- 00: environment and git state (read only) ---
{
  echo "date $(date -u +%Y-%m-%dT%H:%M:%SZ)"; uptime; echo "logical processors $(nproc)"
  python -c 'import sys,platform,numpy,scipy,pytest; print("python", sys.version.split()[0]); print("numpy", numpy.__version__, "scipy", scipy.__version__, "pytest", pytest.__version__); print(platform.platform())'
  echo "worktree HEAD $(git -C "$REPO" rev-parse HEAD)"
  echo "worktree status (empty = clean):"; git -C "$REPO" status --short
  echo "tags: $(git -C "$REPO" tag -l | tr '\n' ' ')"
  echo "BWR_* variables: $(env | grep -c '^BWR_')"
} > "$LOGS/00-env.log" 2>&1

export_to $T "$S/full"
export_to $T "$S/modelonly" toybwr

# --- 01, 02: full suites, each in its own process ---
run 01-model-suite.log "$S/full" python -m pytest -v -p no:cacheprovider -rs toybwr/tests
run 02-ga-suite.log "$S/full" python -m pytest -v -p no:cacheprovider -rs tests

# --- 03 to 06: the lock through both readers, the baselines chosen, the combined run refused ---
run 03-lock-model-side.log "$S/full" python -m pytest -v -p no:cacheprovider -rs toybwr/tests/test_regression.py
run 04-lock-ga-side.log "$S/full" python -m pytest -v -p no:cacheprovider -rs tests/test_bwr_toy_regression.py
run 05-baselines-chosen.log "$S/full" python -c '
import os, sys
import toybwr.tests.test_regression as m
print("model-side reader BASELINE:", os.path.relpath(m.BASELINE))
print("ssga imported after the model-side reader:", any(k == "ssga" or k.startswith("ssga.") for k in sys.modules))
'
run 05b-baseline-ga-side.log "$S/full" python -c '
import os, sys
sys.path.insert(0, "tests")
import test_bwr_toy_regression as g
print("GA-side reader BASELINE:", os.path.relpath(g.BASELINE))
'
run 06-combined-run-refused.log "$S/full" python -m pytest -q -p no:cacheprovider tests/test_bwr_toy_regression.py toybwr/tests/test_regression.py

# --- 07, 08: import isolation; toybwr alone with ssga absent from disk ---
run 07-isolation.log "$S/full" python -m pytest -v -p no:cacheprovider -rs toybwr/tests/test_isolation.py
run 08a-ssga-absent-check.log "$S/modelonly" python -c 'import importlib.util as u; print("ssga findable:", u.find_spec("ssga") is not None)'
run 08b-model-suite-ssga-absent.log "$S/modelonly" python -m pytest -q -p no:cacheprovider -rs toybwr/tests

# --- 09: the stored fast V-13 set and the per-map record (test_physics.py alone, with durations) ---
run 09-physics-v13.log "$S/full" python -m pytest -v -p no:cacheprovider -rs --durations=0 toybwr/tests/test_physics.py

# --- 10: the identifier four ways ---
run 10-identifier.log "$S/full" bash -c '
python -c "import toybwr; print(\"toybwr.ToyBWR().version:\", toybwr.ToyBWR().version, \"MODEL_VERSION:\", toybwr.MODEL_VERSION)"
python -c "import ssga.bwr_toy as b; print(\"ssga.bwr_toy.model().version:\", b.model().version)"
echo "python -m toybwr --version: $(python -m toybwr --version)"
echo "python -m ssga.bwr_toy --version: $(python -m ssga.bwr_toy --version)"'

# --- 11: byte-identity and branch checks (read-only git) ---
{
  echo "\$ git diff --name-only $B $T  (all paths)"; git -C "$REPO" diff --name-only $B $T
  echo "\$ git diff --name-only $B $T -- toybwr ssga benchmarks requirements.txt ':(exclude)toybwr/tests'"
  git -C "$REPO" diff --name-only $B $T -- toybwr ssga benchmarks requirements.txt ':(exclude)toybwr/tests'; echo "(end; empty = product paths byte-identical)"
  echo "\$ git diff --name-only 2.0.0-dev.1 $T -- toybwr ssga benchmarks ':(exclude)toybwr/tests'"
  git -C "$REPO" diff --name-only 2.0.0-dev.1 $T -- toybwr ssga benchmarks ':(exclude)toybwr/tests'; echo "(end)"
  echo "\$ git diff --quiet $V0 $T -- tests/test_bwr_toy.py tests/test_cpga.py tests/test_reference_ga.py tests/test_ssga.py"
  git -C "$REPO" diff --quiet $V0 $T -- tests/test_bwr_toy.py tests/test_cpga.py tests/test_reference_ga.py tests/test_ssga.py; echo "exit $?"
  D=toybwr/tests/data/bwr_toy_regression_baseline
  echo "\$ git diff --quiet 1.0.0 $T -- ${D}_v0.npz ${D}_v0.json"; git -C "$REPO" diff --quiet 1.0.0 $T -- ${D}_v0.npz ${D}_v0.json; echo "exit $?"
  echo "\$ git diff --quiet 74505f6 $T -- ${D}_2.0.0-dev.1.npz ${D}_2.0.0-dev.1.json"; git -C "$REPO" diff --quiet 74505f6 $T -- ${D}_2.0.0-dev.1.npz ${D}_2.0.0-dev.1.json; echo "exit $?"
  echo "\$ git diff --quiet $B $T -- ${D}_2.0.0.npz ${D}_2.0.0.json"; git -C "$REPO" diff --quiet $B $T -- ${D}_2.0.0.npz ${D}_2.0.0.json; echo "exit $?"
  echo "\$ git diff --quiet $V0 $T -- .devteam/bwr-toy-model .devteam/sexual-selection-ga"; git -C "$REPO" diff --quiet $V0 $T -- .devteam/bwr-toy-model .devteam/sexual-selection-ga; echo "exit $?"
} > "$LOGS/11-git-identity.log" 2>&1

# --- 12: the six CPGA overlay files are already in c477d3b (F-0327 Q-2) ---
export_to $CPGA "$S/cpga"
{
  echo "compare the six overlay files: export of $CPGA against export of $T"
  for f in ssga/cpga.py ssga/pairlog.py ssga/reference_ga.py tests/test_cpga.py tests/test_reference_ga.py benchmarks/run_cpga.py; do
    if cmp -s "$S/cpga/$f" "$S/full/$f"; then echo "identical  $f  $(sha256sum < "$S/full/$f" | cut -c1-16)"; else echo "DIFFERENT  $f"; fi
  done
} > "$LOGS/12-overlay-identity.log" 2>&1

# --- 13: regenerate the final baseline at c477d3b and compare (FINAL 3; D-0024 T10) ---
rm -rf "$S/regen"; mkdir -p "$S/regen"
DEC=$(python -c "import json; print(json.load(open('$S/full/toybwr/tests/data/bwr_toy_regression_baseline_2.0.0.json'))['decision'])")
run 13a-regenerate-final-baseline.log "$S/full" python tests/make_bwr_regression_baseline.py --repo "$S/full" --out "$S/regen" --commit $T --decision "$DEC"
run 13b-check-final-baseline.log "$S/full" python "$HERE/check_final_baseline.py" "$S/regen" "$S/full/toybwr/tests/data"
run 13c-regen-equals-stored.log "$S/full" python -c '
import json, sys
import numpy as np
new = sys.argv[1] + "/bwr_toy_regression_baseline_2.0.0"
old = "toybwr/tests/data/bwr_toy_regression_baseline_2.0.0"
a, b = np.load(new + ".npz"), np.load(old + ".npz")
same = [k for k in b.files if k in a.files and a[k].dtype == b[k].dtype and a[k].shape == b[k].shape and a[k].tobytes() == b[k].tobytes()]
print("arrays: regenerated", len(a.files), "stored", len(b.files), "byte-identical", len(same))
ma, mb = json.load(open(new + ".json")), json.load(open(old + ".json"))
print("metadata fields that differ (regenerated at c477d3b vs stored):", sorted(k for k in set(ma) | set(mb) if ma.get(k) != mb.get(k)))
sys.exit(0 if len(same) == len(b.files) == len(a.files) else 1)
' "$S/regen"

# --- 14: diagnostics of the stored final baseline (D-0022 T6) ---
run 14-baseline-diagnostics.log "$S/full" python -c '
import numpy as np
z = np.load("toybwr/tests/data/bwr_toy_regression_baseline_2.0.0.npz")
n_u = [k for k in z.files if k.endswith("/n_solve_unconverged")]
s_c = [k for k in z.files if k.endswith("/search_converged")]
print("n_solve_unconverged arrays:", len(n_u), "sum of all:", int(sum(z[k].sum() for k in n_u)), "entries:", int(sum(z[k].size for k in n_u)))
print("search_converged arrays:", len(s_c), "all True:", bool(all(z[k].all() for k in s_c)), "entries:", int(sum(z[k].size for k in s_c)))
'

# --- 15: mutation of the generator (D-0022 T12; F-0296 item 4) ---
export_to $T "$S/mut"
echo '# SPEC-TECH-001 v5' >> "$S/mut/tests/make_bwr_regression_baseline.py"
run 15a-lock-cites-no-v5.log "$S/full" python -m pytest -q -p no:cacheprovider -rs "tests/test_bwr_toy_adapter.py::test_lock_cites_no_v5" "tests/test_bwr_toy_adapter.py::test_lock_metadata_check_names_both"
run 15b-mutation-v5.log "$S/mut" python -m pytest -q -p no:cacheprovider -rs "tests/test_bwr_toy_adapter.py::test_lock_cites_no_v5"

# --- 16: tampered final-baseline metadata (D-0025 D25-1i) ---
export_to $T "$S/tamper"
python - "$S/tamper/toybwr/tests/data/bwr_toy_regression_baseline_2.0.0.json" <<'EOF'
import json, sys
p = sys.argv[1]; d = json.load(open(p))
d["decision"] = "#3 hot worth"; d["commit"] = "0" * 40; d["seeds"] = {}
json.dump(d, open(p, "w"), indent=1, sort_keys=True)
EOF
run 16-tampered-metadata.log "$S/tamper" python -m pytest -q -p no:cacheprovider -rs toybwr/tests/test_final_baseline_metadata.py

# --- 17: the T-M4.9-3 shim draft on c477d3b, with no overlay (D-0025 D25-3a, 3c, 3f) ---
export_to $T "$S/shim"
cp "$HERE/draft-T-M4.9-3/test_cpga_usage_shim.py" "$S/shim/tests/"
run 17a-shim-draft.log "$S/shim" python -m pytest -q -p no:cacheprovider -rs tests/test_cpga_usage_shim.py
run 17b-cpga-own-tests.log "$S/shim" python -m pytest -q -p no:cacheprovider -rs tests/test_cpga.py tests/test_reference_ga.py
run 17c-ga-suite-with-draft.log "$S/shim" python -m pytest -q -p no:cacheprovider -rs tests

# --- 18: CPGA real runs on c477d3b (D-0025 D25-3d) ---
export_to $T "$S/cpgarun"
run 18a-cpga-short.log "$S/cpgarun" python benchmarks/run_cpga.py --seed 0 --pop 10 --gen 3
run 18b-cpga-seed0.log "$S/cpgarun" python benchmarks/run_cpga.py --seed 0
# five seeds on two workers: taskset would pin both workers to one core, so this one runs on cores 0-1
t0=$(date +%s.%N)
{ echo "\$ taskset -c 0,1 python benchmarks/run_cpga.py --seeds 0 1 2 3 4 --workers 2"; echo "cwd $S/cpgarun"; echo "start $(date -u +%Y-%m-%dT%H:%M:%SZ)"; } > "$LOGS/18c-cpga-five-seeds.log"
(cd "$S/cpgarun" && taskset -c 0,1 python benchmarks/run_cpga.py --seeds 0 1 2 3 4 --workers 2) >> "$LOGS/18c-cpga-five-seeds.log" 2>&1
rc=$?; t1=$(date +%s.%N)
{ echo "exit $rc"; echo "end $(date -u +%Y-%m-%dT%H:%M:%SZ)"; printf 'wall %.1f s\n' "$(echo "$t1 - $t0" | bc)"; } >> "$LOGS/18c-cpga-five-seeds.log"

# --- 19: CALC-009 recount on c477d3b against 2.0.0-dev.1 (D-0022 T9; CALC-004 v3 Step 7) ---
export_to 2.0.0-dev.1 "$S/dev1"
run 19a-calc009-recount-c477d3b.log "$S" python -I "$HERE/calc009_recount.py" "$S/full"
run 19b-calc009-recount-2.0.0-dev.1.log "$S" python -I "$HERE/calc009_recount.py" "$S/dev1"

# --- 20: CALC-014 check with the 2.0.0 side at c477d3b, against CALC-014 v1.1 (D-0024 T16) ---
sed "s/^B = \"$B\"/B = \"$T\"/" "$HERE/check_calc014.py" > "$S/check_calc014_c477d3b.py"
grep -n '^B = ' "$S/check_calc014_c477d3b.py" > "$LOGS/20-check-calc014-c477d3b.cmd"
run 20-check-calc014-c477d3b.log "$S" python -I "$S/check_calc014_c477d3b.py" "$REPO" "$HERE/../build/calcs/CALC-014-final-version-report.ipynb"

echo "done $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$LOGS/00-env.log"
