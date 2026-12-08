---
id: BN-T-M3.3-2
type: build-note
author_role: engineer
milestone: M3
version: 1
status: in-review
owner: team
inputs: [PLAN-TASKS-001 v2 (T-M3.3-2), SPEC-TECH-001 v4 (6.10, 8.8, 8.9, 11.1, 11.3, 11.6), CALC-002 v2, D-0008 (paired mode; rowstop stub)]
visible_to: [team-lead, engineer, test-engineer, architect, qa-reviewer]
---

# Build note T-M3.3-2: seam instrumentation and timing worker, with paired mode

## Outputs

| Path | What it is |
|---|---|
| `build/prototypes/solver/timing_worker.py` | the worker: subcommands `profile`, `time`, `paired` (and the internal `child`) |
| `build/prototypes/solver/smoke/` | smoke-run records: JSON with every raw time and the environment of each worker, the printed summaries, `compare_calc002.py` and its output, `session.txt` (load average at the start and end) |

The module docstring of `timing_worker.py` gives the full usage.

## What the worker does

| T-M3.3-2 done-when item, or D-0008 addition | How the worker meets it |
|---|---|
| One fresh process per configuration and version, with the thread variables set before numpy is imported | Each measurement runs in a child process started with `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS` and `MKL_NUM_THREADS` set to 1 in its environment (or removed, with `--threads default`). `time` starts one child per (configuration, version). `paired` starts one R child and one C child per (configuration, candidate), held open for that configuration, as v4 rule 2 says. `PYTHONPATH` is cleared, and the child checks that `ssga` was imported from its export. |
| Rules 2 and 3 | `time`: one warm-up, then repeats until at least 7 repeats and at least 10 s of timed time. Reports n, median, Q1, Q3, IQR / median, min, max and range / median. A configuration above 0.25 is rerun once for all versions, after the grid's first pass, in fresh processes. It is flagged if still above 0.25, and both passes are kept. `--threads default` gives the rule 6 information runs instead: 7 repeats, no minimum time, no flag. |
| Per call site: solves, iterations, cap hits, wall times; setup cost | `profile` wraps the instance's `_solve` and gives, for each site of 8.9 (`haling`, `state_aro`, `state_aro/pred`, `crit_search`, `crit_search/pred`, `cold_sdm`): calls, rows per call, iterations (mean, max, sum), cap hits and wall time (sum, mean, max). It also gives total dense products and the time in the seam. The setup cost is the median of 7 `ToyBWR(path)` builds and of 7 `Layout` builds, after one warm-up. |
| BLAS thread count actually used; load averages | Each child reports the OpenBLAS thread count it uses. A judged run whose count is not 1 is marked void, and the exit status is 1. `os.getloadavg()` is recorded before and after each configuration or series. |
| Versions interleaved configuration by configuration across the exports (rule 5) | `time` with no `--versions` takes every export in `build/prototypes/solver/`, `v0` first, and runs them all for one configuration before the next. |
| Instruments the seam, not `power_iteration` (6.10) | The wrapper is bound on the model instance as `_solve`. An export without the seam (`v0`) can be timed but not profiled: the worker stops with an error. |
| Paired mode (D-0008, decision #13; v4 rule 2) | One untimed warm-up in each child, R first. Then pairs: R first in odd pairs, C first in even pairs. Each call runs after `gc.collect()`, timed with `perf_counter`. Pair i gives r_i = t_R / t_C. Stop at at least 7 pairs and at least 10 s timed. By default the 10 s is on the R side (v4); `--min-time-on both` puts it on each side (the D-0008 wording; F-0156). Reports the median ratio, Q1, Q3, IQR, IQR / median and the RSE estimate of 11.6. Also the cost-ratio view 1 / r_i, and each side's own n, median, Q1, Q3, IQR / median, min, max and range / median. Rule 3 applies to IQR / median of the ratios. With several candidates, each gets its own series against its own fresh R, in the same order in every configuration. |
| Stub for per-loading convergence (D-0008 item 4) | The version `cheb-v0:cheb-v0-rowstop` sets the instance's `_solver`. The patched `_solve` then raises `NotImplementedError`, and the worker reports the error and exits with status 2. Nothing is implemented. |

## Iterations and cap hits

- **Iterations.** These are the dense products with `Ainv_hot` and `Ainv_cold` inside one `_solve` call, minus one. The matrices are counting views of the same arrays, as in CALC-002, so the arithmetic is unchanged.
- **Other methods.** A future method behind the seam that multiplies with other matrices, such as a float32 copy, must set `self._last_solve_info = {"iterations": ..., "capped": ...}` before it returns. The worker then uses those values.
- **Cap hit.** A call is a cap hit when its iterations reach `power_iteration`'s default `max_iter` of 5000 (8.8). The count is per call, not per row; the prototype seam has no per-row cap flag (see `build/notes/T-M3.3-1.md`).

## Smoke runs

**These are not judged timings.** No timing window was open, and other heavy runs shared the machine: the 1-minute load average was 3.4 to 5.0 on 4 logical processors during the runs (`session.txt`; per configuration in each JSON). Every child reported 1 OpenBLAS thread.

**Machine:** Intel Xeon @ 2.10 GHz, 4 logical processors, Linux 6.18, Python 3.13.18, numpy 2.5.3, scipy 1.18.1, scipy-openblas 0.3.34.

### 1. `cheb-v0` reproduces CALC-002's call-site counts exactly

```
python3 -B ../timing_worker.py profile --version cheb-v0 --grid calc002 --out profile-cheb-v0-calc002.json
python3 -B -I compare_calc002.py profile-cheb-v0-calc002.json <CALC-002 v2 notebook>
compared 60 rows (30 call-count rows, 30 iteration rows): 0 mismatches
cap hits in the profile: 0
solver: ['cheb-v0']  BLAS threads: [1]
```

The comparison covers all 30 configurations of CALC-002: three cores; P = 1, 16, 64, 75 and 256; one and eight cycles.

- **Call counts.** For each site group (Haling; state main + predictor; rod search main + predictor; SDM), plus total calls and dense products. Every row is equal.
- **Iterations.** The mean and maximum per call for each group, and the mean rows per rod-search call, at CALC-002's printed precision. Every row is equal.
- **Sanity check.** In every job, dense products = calls + iterations, which is CALC-002's sanity check 3.

I also tested the comparator: after I changed one Haling count in a copy of the profile, it reported both affected rows and exited with status 1.

### 2. Paired mode, `cheb-v0` against itself, headline case (240 core, P = 75, one cycle)

```
python3 -B ../timing_worker.py paired --ref cheb-v0 --cand cheb-v0 --grid headline --out paired-smoke-headline.json
pairs 67   median ratio 0.9938   Q1 0.9611   Q3 1.0417   IQR 0.0806   IQR/median 8.1%   RSE 0.9%
R: median 0.1469 s, IQR/median 7.6%     C: median 0.1452 s, IQR/median 10.1%
```

The median ratio is 0.994, and the IQR band [0.961, 1.042] contains 1.00. The series stopped when R's timed time reached 10.06 s, at 67 pairs. The pair order alternated, R first in pair 1.

A second smoke run (`paired-smoke-both-sides.*`, `--min-time-on both`) on 240 P = 1 and P = 75 also exercised the rule 3 rerun:

- **P = 1.** 292 pairs; median 1.013 [0.946, 1.092].
- **P = 75, first pass.** 59 pairs; median 0.966 [0.840, 1.217]. IQR / median was 39.0%, which is above 0.25, so the configuration was rerun once.
- **P = 75, rerun.** 63 pairs; median 1.004 [0.927, 1.164]. IQR / median was 23.6%, so it was not flagged.

### 3. Unpaired mode, `v0` and `cheb-v0` interleaved (`time-smoke-v0-cheb-v0.*`)

| Config | Version | n | Median (s) | IQR / median |
|---|---|---|---|---|
| 240, P = 1, one cycle | v0 | 329 | 0.0279 | 11.5% |
| 240, P = 1, one cycle | cheb-v0 | 313 | 0.0289 | 17.3% |
| 240, P = 75, one cycle | v0 | 68 | 0.1425 | 9.2% |
| 240, P = 75, one cycle | cheb-v0 | 64 | 0.1465 | 18.7% |

No configuration was flagged.

### 4. Functional checks, scratch folder only, not kept

- **Rule 3 path.** Run with the stability limit set low on purpose: the rerun and flag path works in both `time` and `paired`.
- **Default threads.** `--threads default` runs report 4 OpenBLAS threads and exactly 7 repeats.
- **Stub.** `cheb-v0:cheb-v0-rowstop` stops with the `NotImplementedError` of the stub.
- **No seam.** `profile --version v0` stops with the "no solver seam" error.

## Not done here

- **No judged timing.** No timing window was open.
- **Calibration is a separate task.** The v0 calibration with the A/A paired run is T-M3.3-17 (SPEC-TECH-001 v4 6.10 names it CALC-011).
- **No CALC-004 entry point.** The worker times only `ssga.reference_ga.evaluate_population`, the entry point of 11.3. CALC-004's `evaluate_patterns` entry point (11.2) is not in it.

## How to reproduce

From `build/prototypes/solver/smoke/`:

```bash
python3 -B ../timing_worker.py profile --version cheb-v0 --grid calc002 --out profile-cheb-v0-calc002.json
python3 -B -I compare_calc002.py profile-cheb-v0-calc002.json ../../../calcs/CALC-002-solver-cost-profile.ipynb
python3 -B ../timing_worker.py paired --ref cheb-v0 --cand cheb-v0 --grid headline --out paired-smoke-headline.json
python3 -B ../timing_worker.py paired --ref cheb-v0 --cand cheb-v0 --grid custom --cores 240 --P 1 75 --min-time-on both --out paired-smoke-both-sides.json
python3 -B ../timing_worker.py time --versions v0 cheb-v0 --grid smoke --out time-smoke-v0-cheb-v0.json
```

Run times on the shared machine:

- the profile: about 3 minutes;
- each paired smoke run: about 20 to 60 s;
- the unpaired smoke run: about 45 s.

Counts repeat exactly. Times do not.
