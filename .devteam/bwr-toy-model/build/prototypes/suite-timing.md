---
id: CALC-SUITE-TIMING-M4.1
type: calc-notebook
author_role: test-engineer
milestone: M4.1
version: 1
status: in-review
owner: team
inputs: ["SPEC-COMP-M4.1-LOCK (T-M4.1-2 note, v1: sections 3 and 4)", "SPEC-TECH-001 (v7.1: 6.4, 6.6, 6.9, 7.1 to 7.4, 9.8, 10)", "SPEC-BEH-001 (B-5.1, B-12.3)", "build/prototypes/regression/ (lock prototype and generator)", "build/prototypes/split/ (M3.5 split export, its tests and the draft model-side tests)"]
visible_to: [team-lead, liaison, architect, planner, engineer, test-engineer, qa-reviewer]
---

# Suite timing on one core (T-M4.1-3, window WT-a0)

This is a calculation record in Markdown form (template C13 sections). I used Markdown, not Jupyter, because the measurement had to run as pinned shell processes in a machine-exclusive window, and a notebook kernel would have shared the timed core. The full scripts are in "How to reproduce", so anyone can rerun the work from this file alone.

## 1. Header

| Field | Value |
|---|---|
| id | CALC-SUITE-TIMING-M4.1 |
| purpose | Estimate whether the planned test suite (SPEC-TECH-001 10.1 and 10.2, with the T-M4.1-2 budgets) runs in 5 minutes on one core, target 3 (B-5.1, 10.4) |
| supports | T-M4.1-3; T-M4.1-4 (proceed, or move tests to the notebooks); B-5.1; SPEC-TECH-001 10.4; SPEC-COMP-M4.1-LOCK 4.3 |
| author | Test Engineer |
| version | 1 |
| change note | First version. Window WT-a0, 2026-12-01, 23:22Z to about 23:27Z. |

## 2. Purpose

**Question.** Does `python -m pytest tests`, with the model suite in its own subprocess (10.4), fit in 300 s on one processor core? Does it meet the 180 s target?

**Answer.** Yes, with a wide margin. I estimate **about 55 s** on the measuring core, with an upper bound of **about 105 s**. Even with a 1.5x allowance for a slower laptop core, that is about 80 s (upper bound about 155 s). Both figures are under the 180 s target and the 300 s limit. The suite as it exists today (the M3.5 split tests plus the lock) runs in **23 s**.

## 3. Inputs and sources

| Name | Value | Units | Source | Why chosen |
|---|---|---|---|---|
| Suite limit | 300 | s, one core | B-5.1; SPEC-TECH-001 10.4 | The customer's limit |
| Suite target | 180 | s, one core | B-5.1; 10.4 | The customer's target |
| Runtime budgets per file | model side 120, GA side 57, total 177 | s | T-M4.1-2 note 4.1, 4.2 | The allocation each estimate is checked against |
| Existing tests | `build/prototypes/split/tests/` (`test_bwr_toy.py`, `test_reference_ga.py`, `test_ssga.py`, `test_cpga.py`) | – | Split export of B0 commit `2de313f9` | Unchanged files of B-2.3; these are measured |
| M3.5 split tests | `split/tests/test_bwr_toy_adapter.py`, `test_bwr_toy_data_copies.py`, `test_toybwr_suite.py` | – | T-M3.5 | They become the M4.10 files; measured |
| Draft model-side tests | `split/toybwr/tests/conftest.py`, `test_isolation.py`, `test_regression.py` (M3.5 bit-identity form) | – | T-M3.5 | Run inside `test_toybwr_suite.py`'s subprocess; measured |
| Lock prototype | `regression/test_bwr_toy_regression.py` and `make_bwr_regression_baseline.py`, placed in `tests/` as the note's file list (items 5 and 7) says | – | T-M3.1-5, T-M4.1-2 note 3 | The M4.1 lock; measured |
| B0 | `bwr_toy_regression_baseline_v0.npz` and `.json`, sha256 `16462e6a…` and `1526c534…` | – | `build/prototypes/regression/` | The split copy is byte-equal to the regression copy (checked) |
| Machine | 4 vCPU Intel Xeon @ 2.10 GHz, 15 GB; Python 3.13.18, numpy 2.5.3, scipy 1.18.1, pytest 9.1.1 | – | This run | The machine the team times on |
| Threads | One core (`taskset -c 0`); `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS` = 1 | – | B-5.1 "one processor core"; B0 convention | Matches the limit's wording |
| Laptop allowance | 1.5x | – | My judgement | B-5.1 says "a laptop". I have no laptop measurement. |

### Machine state during WT-a0

| When (UTC) | 1-min load | What was running |
|---|---|---|
| Before dispatch (Team Lead's note) | 0.20 | Only reading and writing agents (Architect, Planner); no compute |
| 23:22:07, just before the first timed run | 0.35 | `ps`: the agent process at 5.7% CPU; nothing else above 0% |
| Before full runs 1, 2, 3 | 0.35, 0.57, 0.78 | The rise is my own pinned run (one busy core gives a load near 1) |
| Before the primitive-cost runs | 0.85, then 0.51 | The tail of my own runs |

Nothing else of mine ran during the window. The machine has 4 cores, and each timed process was pinned to core 0, so the other agents' light I/O ran on other cores.

## 4. Assumptions and limitations

- **The split export stands in for the team branch at M4.10.** I ran the M3.5 split export (`build/prototypes/split/`), copied to a scratch folder, with the lock and generator added in `tests/`. It has `toybwr/data/`, so the lock checks six data hashes, as it will after M4.10. I did not write to the repository or to the workspace prototype folders.
- **Files not yet written are estimated, not measured.** For each one, I timed the operations it must repeat (section 6.2). Then I built an estimate and an upper bound from the spec's description of what the file covers (10.1, 10.2, 6.4, 6.9 item 6). The upper bounds are roughly double the estimates, plus a worst case for the fast V-13 subset.
- **The fast V-13 subset (`test_physics.py`) is the largest unknown.** Its size is not fixed in my inputs ("a fast subset of the stored adversarial set"). I could not open the adversarial set (`build/prototypes/adversarial/` was not in my inputs). I assumed up to 20 stored maps per core for each solve type, with a plain tol-1e-12 reference at a dominance ratio (DR) up to 0.9993. The DR is the ratio of the second to the first eigenvalue; near 1, plain iteration is slow.
- **Wall clock, not CPU time.** B-5.1 is about the wait a user sees.
- **A cold start is included.** Run 1 started with no `__pycache__`, as on a fresh checkout. It was not slower than the warm runs, because the code is small.
- **Laptop speed is not measured.** The 1.5x allowance covers a slower core. A faster laptop only adds margin.
- `pytest --durations` hides phases under 5 ms. Their time sits in the "process overhead" line.

## 5. Method

1. Assemble the suite in a scratch copy, as SPEC-TECH-001 10.1 and 10.2 and the note's file list place it.
2. Run `python -m pytest tests -q -p no:cacheprovider --durations=0` three times on core 0 with one BLAS thread. Record the wall time with `date` and the load before and after each run. Sum each file's setup, call and teardown durations.
3. Run `python -m pytest toybwr/tests` alone twice in the same way, to split the subprocess time between its files.
4. Time the primitive operations the unwritten files will repeat (section 6.2). Median of 3 to 5 repeats, on the same core and thread settings.
5. For each file in the note's tables, give an estimate and an upper bound. A measured file gets its measurement plus a margin for what lands by M4.10. An unwritten file gets (number of operations its spec text needs) x (measured primitive cost). Add the process overhead.
6. Compare the totals with 180 s and 300 s, and each file with its budget.

## 6. Results

### 6.1 Measured: the suite as it exists today

| Run | Start state | 1-min load before | Wall (s) | pytest's own figure (s) | Tests |
|---|---|---|---|---|---|
| 1 | No `__pycache__` (fresh checkout) | 0.35 | 23.39 | 22.87 | 140 passed, 8 skipped |
| 2 | Warm | 0.57 | 23.88 | 23.41 | 140 passed, 8 skipped |
| 3 | Warm | 0.78 | 21.94 | 21.44 | 140 passed, 8 skipped |
| Model suite alone, 1 | Warm | 0.93 | 2.79 | 2.50 | 22 passed, 3 skipped |
| Model suite alone, 2 | Warm | 0.93 | 2.85 | – | 22 passed, 3 skipped |

**Median wall time of the whole suite: 23.4 s.**

Each file's time (setup + call + teardown) in runs 1, 2 and 3:

| File | Run 1 (s) | Run 2 (s) | Run 3 (s) |
|---|---|---|---|
| `tests/test_bwr_toy.py` | 0.96 | 1.20 | 0.96 |
| `tests/test_reference_ga.py` | 3.91 | 5.26 | 4.02 |
| `tests/test_ssga.py` | 0.38 | 0.47 | 0.30 |
| `tests/test_cpga.py` | 5.69 | 5.33 | 4.58 |
| `tests/test_bwr_toy_regression.py` (the lock) | 2.38 | 2.11 | 2.08 |
| `tests/test_bwr_toy_adapter.py` | 4.66 | 4.96 | 5.47 |
| `tests/test_bwr_toy_data_copies.py` | < 0.02 | < 0.02 | < 0.02 |
| `tests/test_toybwr_suite.py` (model suite subprocess) | 3.22 | 2.90 | 2.91 |
| Process overhead (start, collection, phases under 5 ms) | 2.19 | 1.65 | 1.62 |

Inside the subprocess (model suite alone): `test_isolation.py` 0.56 and 0.55 s; `test_regression.py` 1.91 and 1.98 s; process overhead about 0.3 s.

The 8 skips are 1.0.0 items that arrive at M4.3 and M4.4 (five adapter rows, the `--version` and `--reference` command-line pairs, and the released-hash test). Their cost is in the estimates below.

### 6.2 Measured: primitive costs (one core, one BLAS thread)

| Operation | Median (s) |
|---|---|
| Subprocess `python -c pass` | 0.012 |
| Subprocess `python -c "import toybwr"` | 0.080 |
| Subprocess `python -c "import ssga.bwr_toy"` | 0.092 |
| Subprocess `python -m toybwr --random 5 --seed 0`, cores 240 / 560 / 764 | 0.19 / 0.29 / 0.42 |
| Subprocess `python -m toybwr --random 1`, cores 240 / 560 / 764 | 0.15 / 0.24 / 0.25 |
| `ToyBWR(path)`, cores 240 / 560 / 764 | 0.004 / 0.010 / 0.019 |
| `evaluate_patterns`, 240 core, P = 1 / 21 / 75 | 0.024 / 0.059 / 0.141 |
| `evaluate_patterns`, 560 core, P = 1 / 11 | 0.083 / 0.217 |
| `evaluate_patterns`, 764 core, P = 1 / 11 | 0.123 / 0.424 |
| `solve_core`, N = 8 square, one map, m = 1 / 2 / 4 | 0.002 / 0.008 / 0.181 |
| `solve_core`, BM-07-2D-style two-zone map, m = 4, symmetry "none" | 0.144 |
| `solve_core`, 20 random maps, quarter, cores 240 / 560 / 764 | 0.004 / 0.023 / 0.050 |
| `solve_core`, 20 random maps unfolded to the full core (V-07 style), 240 / 560 / 764 nodes | 0.03 / 0.35 / 0.85 |
| V-11 step runs, `max_iter` = 1 … 200, tol 0, N = 8 square | 0.107 |
| `dominance_estimate`, N = 8 square at m = 4 (1,024 nodes) | 0.189 |
| `power_iteration` Chebyshev tol 1e-6, 20 random maps, 240 / 560 / 764 | 0.001 / 0.005 / 0.006 |
| `power_iteration` plain tol 1e-12, 20 random maps (DR about 0.93 to 0.97), 240 / 560 / 764 | 0.006 / 0.035 / 0.062 |
| One plain power-iteration step, 764 core, P = 1 | 1.1e-5 |

**Sanity checks.**
- The model suite alone (2.8 s) matches its time inside `test_toybwr_suite.py` (2.9 to 3.2 s), plus about 0.3 s to start the subprocess.
- The 240 core's P = 75 evaluation (0.14 s) matches CALC-002's 0.19 s per P = 75 call and 0.027 s per P = 1 call (SPEC-TECH-001 6.9 item 6), to within machine differences.
- One plain step on the 764 core costs 1.1e-5 s. At DR 0.9993, a tol-1e-12 reference needs about ln(1e-12) / ln(0.9993), or about 39,000 steps. That is about 0.43 s per map, which is the worst-case unit cost I use for the fast V-13 subset.

### 6.3 Estimate per file against its budget

"Est." is my estimate and "Upper" is my upper bound, both on the measuring core. "M" marks a measured file.

**Model side (`toybwr/tests/`, one subprocess)**

| File | Budget (s) | Est. (s) | Upper (s) | Basis |
|---|---|---|---|---|
| `conftest.py`, `__init__.py`, process start | 5 | 0.5 | 1 | M: 0.3 s overhead plus 0.08 s interpreter start |
| `test_physics.py` | 45 | 11 | 25 | V-01 about 1; V-02 under 0.1; V-03 (5 albedos, m ≤ 4) about 1; V-04, V-05 about 0.4; V-06 about 0.4; V-07 (3 outlines, 20 maps, full and quarter) about 1.3; V-08 about 0.1; V-09 (about 18 operators, with full-core inverses) about 1; V-11 (hot and cold) about 0.8; fast V-13 about 5, worst case 15 (section 4); V-14 (a) about 0.1 |
| `test_cycle.py` | 15 | 3 | 6 | About 30 evaluations, mostly 240 core P ≤ 21 (0.06 s), a few on 560 and 764 (0.2 to 0.4 s); determinism runs twice |
| `test_errors.py` | 10 | 2 | 5 | About 60 to 80 bad-input cases, each a model build (≤ 0.02 s) or a call that stops before physics (B-9.10); edited data files in `tmp_path` |
| `test_version.py` | 5 | 0.5 | 2 | Hashes of 3 small files, grammar checks, a few builds, one small evaluation |
| `test_data_files.py` | 5 | 0.3 | 1 | Load and check 3 files |
| `test_regression.py` | 10 | 2 | 3 | M: 1.9 to 2.0 s (bit-identity form; the tolerance form evaluates the same cases) |
| `test_batch_dependence.py` | 5 | 0.5 | 1 | 240 core: one batch of 75 as built and reversed (2 x 0.14) plus up to 8 seeds alone (8 x 0.024) |
| `test_isolation.py` | 10 | 0.6 | 1.5 | M: 0.55 s; the `--version` case adds one subprocess at M4.4 |
| `test_cli.py` | 10 | 5 | 10 | About 20 subprocess runs (options, errors, exit codes; 3.6, 4.4) at 0.15 to 0.42 s each |
| **Model side** | **120** | **25** | **56** | |

**GA side (`tests/`)**

| File | Budget (s) | Est. (s) | Upper (s) | Basis |
|---|---|---|---|---|
| `test_bwr_toy.py`, `test_reference_ga.py`, `test_ssga.py` | 25 | 6 | 8 | M: 5.3 to 6.9 s together; unchanged files (B-2.3) |
| `test_cpga.py` (no budget; F-0260) | – | 5.5 | 7 | M: 4.6 to 5.7 s; an unchanged existing file the note does not list |
| `test_bwr_toy_regression.py` (the lock) | 10 | 2.5 | 4 | M: 2.1 to 2.4 s |
| `test_bwr_toy_adapter.py` | 10 | 6.5 | 9 | M: 4.7 to 5.5 s with 7 items skipped; the `--version` and `--reference` pairs add about 6 subprocess runs |
| `test_saved_results_stamp.py` | 5 | 2 | 5 | Assumes short saved runs (1 or 2 generations of P = 75 on the 240 core at 0.14 s per evaluation) plus file reads |
| `test_bwr_toy_data_copies.py` | 2 | 0.1 | 0.5 | M: under 0.02 s; the released-hash test adds 6 small hashes |
| `test_toybwr_suite.py` | 120 (model side) | 25.5 | 56.5 | Model side plus about 0.3 s subprocess start |
| Integration shim test (M4.9) | 5 | 4 | 10 | Assumes short runs of the reference GA, the benchmark scripts and the CPGA usage, perhaps as subprocesses of 0.5 to 2 s each |
| GA process overhead | – | 2 | 3 | M: 1.6 to 2.2 s |
| **Whole suite** | **177** | **54** | **103** | |

### 6.4 Against the limit

| Figure | Measuring core (s) | With 1.5x laptop allowance (s) | Target 180 s | Limit 300 s |
|---|---|---|---|---|
| Measured today (existing, split and lock tests) | 23.4 | 35 | Met | Met |
| Estimate, full planned suite | 54 | 81 | Met | Met |
| Upper bound, full planned suite | 103 | 155 | Met | Met |

## 7. Conclusions

1. **The planned suite fits.** My estimate is about 55 s on one core, and my upper bound is about 105 s. With a 1.5x allowance for a slower laptop core, the upper bound is about 155 s. That is under the 180 s target and well under the 300 s limit. For T-M4.1-4, I see no need to move tests to the notebooks.
2. **Every file is within its budget at my estimate.** At my upper bound, two files reach their budgets:
   - `test_cli.py` reaches 10 s (its budget is 10). It has about 20 subprocess runs.
   - The integration shim test reaches 10 s against its 5 s budget, if it runs the scripts as subprocesses.
   
   Neither threatens the total. I suggest moving 5 s to the shim from the 25 s of the three existing files, which measure 5 to 7 s together. This is within the note's rule (4.3): the total stays at or under 180 s.
3. **`test_cpga.py` is missing from the budget.** It is an existing test (about 5 s) that the note and SPEC-TECH-001 10.2 do not list. I raised F-0260. Its time is in my totals. I suggest a 10 s budget taken from the 25 s of the other three existing files, so the total stays at 177 s.
4. **The lock is cheap.** The M4.1 lock measured 2.1 to 2.4 s against a 10 s budget. T-M4.1-8 measures it again on the team branch.
5. **The main uncertainty is the fast V-13 subset in `test_physics.py`.** At the worst unit cost (DR 0.9993 on the 764 core, about 0.43 s per map for the plain reference), 30 maps cost about 13 s. The 45 s budget still holds. When the subset is chosen, I recommend keeping it under about 60 maps of the 764 core.
6. **B0's real size (7.6).** I report it here, as the note asks: `bwr_toy_regression_baseline_v0.npz` is 1,903,084 bytes (1.8 MiB), and `.json` is 15,757 bytes. Together they are 1,918,841 bytes.

## 8. How to reproduce

**Environment.** Linux, Python 3.13.18, numpy 2.5.3, scipy 1.18.1, pytest 9.1.1, `taskset` (util-linux) and `bc`. Run in a window when nothing else computes on the machine. Record `cat /proc/loadavg` before you start.

**Steps.**
1. Make a scratch copy of the split export, then add the lock and generator, as the note's file list places them:
   ```
   W=<scratch folder>; mkdir -p $W/repo
   cd .devteam/bwr-toy-model/build/prototypes
   cp -a split/ssga split/tests split/toybwr split/benchmarks split/requirements.txt $W/repo/
   cp regression/make_bwr_regression_baseline.py regression/test_bwr_toy_regression.py $W/repo/tests/
   find $W/repo -name __pycache__ -prune -exec rm -rf {} +
   ```
2. Save the three scripts below as `$W/run_suite.sh`, `$W/micro.py` and `$W/micro2.py`.
3. Run them:
   ```
   cat /proc/loadavg
   bash $W/run_suite.sh $W/repo $W/logs
   OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 taskset -c 0 python -I $W/micro.py $W/repo
   OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 taskset -c 0 python -I $W/micro2.py $W/repo
   ```
4. Sum the per-file durations from `$W/logs/full-run*.log`:
   ```
   python3 -c "
   import re,sys,collections
   for f in sys.argv[1:]:
       d=collections.defaultdict(float)
       for l in open(f):
           m=re.match(r'\s*([\d.]+)s (call|setup|teardown)\s+(\S+?)::',l)
           if m: d[m.group(3)]+=float(m.group(1))
       print(f,{k:round(v,2) for k,v in sorted(d.items())})" $W/logs/full-run*.log $W/logs/model-run*.log
   ```

**Expected run time.** The whole window takes about 5 minutes. The suite takes about 23 s per run, and the primitive-cost scripts take about 1 minute together.

**Script 1: `run_suite.sh`** (the timed suite runs)
```bash
#!/bin/bash
# WT-a0 suite timing harness (T-M4.1-3). Runs the assembled suite on ONE core (CPU 0) with one BLAS
# thread, three times: run 1 on a tree with no __pycache__ (a fresh checkout), runs 2 and 3 warm.
# Usage: run_suite.sh <repo copy> <log dir>
set -u
REPO=$1; LOG=$2; mkdir -p "$LOG"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd "$REPO"
find "$REPO" -name __pycache__ -prune -exec rm -rf {} +
for r in 1 2 3; do
  echo "run $r loadavg-before: $(cat /proc/loadavg)" | tee -a "$LOG/summary.txt"
  t0=$(date +%s.%N)
  taskset -c 0 python -m pytest tests -q -p no:cacheprovider --durations=0 > "$LOG/full-run$r.log" 2>&1
  rc=$?
  t1=$(date +%s.%N)
  echo "run $r rc=$rc wall=$(echo "$t1 - $t0" | bc) s; loadavg-after: $(cat /proc/loadavg)" | tee -a "$LOG/summary.txt"
done
# The model suite alone, with per-test durations (it is one test inside the GA-side run).
for r in 1 2; do
  t0=$(date +%s.%N)
  taskset -c 0 python -m pytest toybwr/tests -q -p no:cacheprovider --durations=0 > "$LOG/model-run$r.log" 2>&1
  rc=$?
  t1=$(date +%s.%N)
  echo "model-only run $r rc=$rc wall=$(echo "$t1 - $t0" | bc) s; loadavg-after: $(cat /proc/loadavg)" | tee -a "$LOG/summary.txt"
done
```

**Script 2: `micro.py`** (primitive costs)
```python
"""Primitive costs for the not-yet-written test files (T-M4.1-3, WT-a0).

What it does: times, on the current process (pin it to one core and set one BLAS thread before
starting it), the operations the planned model-side and GA-side tests will repeat: interpreter
start, model builds, population evaluations, refined ``solve_core`` meshes, plain power iteration
step runs, and command-line subprocesses. Prints one line per measurement: name, median seconds,
min, max, repeats.

Args (command line): the path of the repository copy (it must hold ``toybwr/`` and ``ssga/``).

Assumptions: the ``toybwr`` M3.5 prototype API (``ToyBWR``, ``solve_core``, ``power_iteration``,
``dominance_estimate``). Timings are wall clock (``time.perf_counter``).
"""
import os
import statistics
import subprocess
import sys
import time

import numpy as np

REPO = os.path.abspath(sys.argv[1])
sys.path.insert(0, REPO)
sys.dont_write_bytecode = True
import toybwr  # noqa: E402
from toybwr import ToyBWR, solve_core, power_iteration, dominance_estimate  # noqa: E402

DATA = {c: os.path.join(REPO, "toybwr", "data", f) for c, f in
        ((240, "bwr_toy_data.json"), (560, "bwr_toy_data_560.json"), (764, "bwr_toy_data_764.json"))}


def timeit(name, fn, n=5):
    """Run ``fn`` ``n`` times and print the median, min and max wall time in seconds.

    Args:
        name: label printed with the result.
        fn: a callable with no arguments.
        n: number of repeats.

    Returns:
        The median time (s).
    """
    ts = []
    for _ in range(n):
        t0 = time.perf_counter()
        fn()
        ts.append(time.perf_counter() - t0)
    med = statistics.median(ts)
    print(f"{name:55s} median {med:8.4f} s  min {min(ts):8.4f}  max {max(ts):8.4f}  n={n}", flush=True)
    return med


def sub(args):
    """Return a callable that runs ``python <args>`` from the repository root and checks exit 0."""
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")

    def run():
        p = subprocess.run([sys.executable, *args], cwd=REPO, env=env, capture_output=True)
        assert p.returncode == 0, p.stderr[-500:]
    return run


# 1. Interpreter and import costs (each command-line or isolation test pays these).
timeit("subprocess: python -c pass", sub(["-c", "pass"]))
timeit("subprocess: python -c 'import numpy'", sub(["-c", "import numpy"]))
timeit("subprocess: python -c 'import toybwr'", sub(["-c", "import toybwr"]))
timeit("subprocess: python -c 'import ssga.bwr_toy'", sub(["-c", "import ssga.bwr_toy"]))
timeit("subprocess: python -c 'import pytest'", sub(["-c", "import pytest"]))
for c, p in DATA.items():
    timeit(f"subprocess: python -m toybwr --random 5 --seed 0 ({c})",
           sub(["-m", "toybwr", "--random", "5", "--seed", "0", "--data", p]), n=3)
    timeit(f"subprocess: python -m toybwr --random 1 ({c})",
           sub(["-m", "toybwr", "--random", "1", "--data", p]), n=3)

# 2. Model builds and population evaluations.
models = {}
for c, p in DATA.items():
    timeit(f"ToyBWR build ({c})", lambda p=p: ToyBWR(p), n=3)
    models[c] = ToyBWR(p)
for c, m in models.items():
    rng = np.random.default_rng(0)
    for P in ((1, 21, 75) if c == 240 else (1, 11)):
        keys = rng.random((P, m.n_cand))
        pat = m.decode(keys)
        timeit(f"evaluate_patterns P={P} ({c})", lambda m=m, pat=pat: m.evaluate_patterns(pat), n=3)

# 3. Refined solve_core on an N = 8 square (BM-02 / BM-07-2D style), m = 1, 2, 4.
hot = dict(models[240].hot)
for mm in (1, 2, 4):
    K = np.full((8 * mm, 8 * mm), 1.10)
    par = dict(hot, h=hot["h"] / mm)
    timeit(f"solve_core N=8 square m={mm} (one map)", lambda K=K, par=par: solve_core(K, par), n=3)
# Two-zone map (BM-07-2D style), m = 4, albedo 0.85 on outer faces, symmetry none.
K = np.ones((32, 32)); K[:, :16] = 1.15
par = dict(hot, h=hot["h"] / 4, albedo=0.85, symmetry="none")
timeit("solve_core two-zone N=8 m=4 symmetry none", lambda: solve_core(K, par), n=3)
# Real outlines: 20 random k-inf maps in one 3D call, quarter (V-07 style, each outline).
for c, m in models.items():
    rng = np.random.default_rng(1)
    maps = np.where(m.mask[None], rng.uniform(0.95, 1.20, (20,) + m.mask.shape), np.nan)
    timeit(f"solve_core 20 random maps quarter ({c})", lambda maps=maps, m=m: solve_core(maps, m.hot), n=3)

# 4. Plain power iteration step runs (V-11): max_iter = j for j = 1..J, tol 0, N = 8 square m = 1.
from toybwr.model import build_operator  # noqa: E402
A, _ = build_operator(np.ones((8, 8), bool), hot)
Ainv = np.linalg.inv(A)
kin = np.full((1, 64), 1.10)


def v11(J=200):
    """J one-step-at-a-time runs of plain power iteration (cost grows as J^2 / 2 iterations)."""
    for j in range(1, J + 1):
        power_iteration(Ainv, kin, tol=0.0, max_iter=j)


timeit("V-11 step runs J=200 (N=8, m=1)", v11, n=3)
timeit("dominance_estimate on N=8 m=4 square (1024 nodes)",
       lambda: dominance_estimate(np.linalg.inv(build_operator(np.ones((32, 32), bool), dict(hot, h=hot["h"] / 4))[0])), n=3)

# 5. Plain reference solve for a fast V-13 subset: iterations per second on the 764 core, P = 1.
m = models[764]
it_n = 2000


def plain_steps():
    """``it_n`` plain power-iteration steps on the 764 hot operator, one map."""
    power_iteration(m.Ainv_hot, np.ones((1, m.n_pos)) * 1.05, tol=0.0, max_iter=it_n)


t = timeit("plain power iteration 2000 steps (764, P=1)", plain_steps, n=3)
print(f"=> seconds per plain step (764, P=1): {t / it_n:.3e}")
print("numpy", np.__version__, "python", sys.version.split()[0])
```

**Script 3: `micro2.py`** (V-07 full cores and the V-13 reference cost)
```python
"""Supplementary primitive costs for test_physics.py (T-M4.1-3, WT-a0): V-07 unfolded full cores
and a plain tol-1e-12 reference solve (V-13 fast subset). Pin to one core, one BLAS thread.

Args (command line): the repository copy path. Prints name, median, min, max seconds, repeats.
Assumes the toybwr M3.5 prototype API.
"""
import os, statistics, sys, time
import numpy as np
REPO = os.path.abspath(sys.argv[1]); sys.path.insert(0, REPO); sys.dont_write_bytecode = True
from toybwr import ToyBWR, solve_core, power_iteration
DATA = {c: os.path.join(REPO, "toybwr", "data", f) for c, f in
        ((240, "bwr_toy_data.json"), (560, "bwr_toy_data_560.json"), (764, "bwr_toy_data_764.json"))}

def timeit(name, fn, n=3):
    """Time ``fn`` n times; print and return the median wall time (s)."""
    ts = []
    for _ in range(n):
        t0 = time.perf_counter(); out = fn(); ts.append(time.perf_counter() - t0)
    print(f"{name:60s} median {statistics.median(ts):8.4f} s  min {min(ts):8.4f}  max {max(ts):8.4f}  n={n}", flush=True)
    return out

for c, p in DATA.items():
    m = ToyBWR(p)
    rng = np.random.default_rng(1)
    q = np.where(m.mask[None], rng.uniform(0.95, 1.20, (20,) + m.mask.shape), np.nan)
    full = np.concatenate([np.concatenate([q[:, ::-1, ::-1], q[:, ::-1, :]], 2),
                           np.concatenate([q[:, :, ::-1], q], 2)], 1)   # unfold quarter -> full core
    parn = dict(m.hot, symmetry="none")
    timeit(f"V-07 full core, 20 maps, symmetry none, plain 1e-10 ({c}, {int(np.isfinite(full[0]).sum())} nodes)",
           lambda: solve_core(full, parn), n=1)
    # V-13 fast: Chebyshev tol 1e-6 vs plain tol 1e-12 on 20 random hot maps (quarter)
    kin = q[:, m.mask]
    timeit(f"V-13 Chebyshev tol 1e-6, 20 maps ({c})", lambda: power_iteration(m.Ainv_hot, kin, tol=1e-6, beta=m.beta_hot))
    timeit(f"V-13 plain tol 1e-12, 20 maps ({c})", lambda: power_iteration(m.Ainv_hot, kin, tol=1e-12, max_iter=1000000))
    # one map at a high dominance ratio: count steps of plain iteration to 1e-12
    ev = np.sort(np.linalg.eigvalsh(np.sqrt(kin[:1].T) * m.Ainv_hot * np.sqrt(kin[:1])))[::-1]
    print(f"   DR of map 0 ({c}): {ev[1]/ev[0]:.5f}")
```

**Recorded output of this run.** `micro.py` and `micro2.py` printed the numbers in section 6.2. The suite logs gave the tables in section 6.1.
