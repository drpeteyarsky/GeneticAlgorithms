---
id: NOTE-T-M4.9-4
type: build-note
author_role: engineer
milestone: M4.9
version: 1
status: in-review
owner: team
inputs: [D-0025 (T-M4.9-4; Team Lead's ruling of 2026-12-02 ~05:45Z), SPEC-COMP-M4.9-INTEG (v1), REL-BRANCH-001 (v3), build/prototypes/cpga/ (COMMIT.txt), tests/draft-T-M4.9-3/test_cpga_usage_shim.py (SHA-256 dd43802c…99914fb, named in SPEC-COMP-M4.9-INTEG)]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, liaison, release-manager]
---

# Build note T-M4.9-4: integration tests through `ssga.bwr_toy`

## Summary

I ran the whole integration set of SPEC-COMP-M4.9-INTEG (S-1 to S-6, I-1 to I-7) on one tested pair. Every item passed.

| Tested pair | Full hash |
|---|---|
| Team (the "2.0.0" build, Team Lead's ruling: before the tag) | `c477d3b769c110826707e58f1c3e891a25f1bb75` |
| CPGA (`claude/project-thread-iijlec`, PR 10) | `8f657667efee7e564e8d437bc19a70f54c65aa90` |

The new integration tests are **not committed** (Team Lead's ruling). They are kept as a workspace export under `build/prototypes/integration/tests/`, in repository layout, to be copied to `tests/` of the team branch and committed after the 2.0.0 tag. I made no change in `/home/user/ga-team` or `/home/user/ga`: no file written, nothing staged, no git command that changes state.

**T-M4.9-4 was done at 06:03 UTC**, before the timing window of T-M4.9-12 and WT-h opened.

## The integration tests (workspace export, to be committed after the tag)

| File (repository path) | SHA-256 | What it holds |
|---|---|---|
| `tests/test_cpga_usage_shim.py` | `d2ee75d7f8a753872cf0a18fcc4144ba529258f4e4bf4881324ef073796ebd28` | I-1: the T-M4.9-3 draft shim test, adopted with the two changes of SPEC-COMP-M4.9-INTEG 8.2 (below). 26 tests |
| `tests/test_integration_workers.py` | `e5757a508bb700df0c547a0dbdf03c36350a9f587dff3400e20ac349fa793a9f` | New. I-6 and I-7 as tests: the repository's scripts run unchanged as command lines in fresh processes, with two pool workers, once with the default start method and once under `spawn`. 4 tests, about 17 s |

Both files go under `tests/` (GA side). Neither may go under `toybwr/tests/`, because both import `ssga` (SPEC-TECH-001 9.8).

**Changes to the draft shim test (SPEC-COMP-M4.9-INTEG 8.2; the Liaison's note, Architect item 3b):**

1. `test_running_version_and_identifier` has no version literal. It checks `ssga.bwr_toy.MODEL_VERSION is toybwr.MODEL_VERSION`, that `ToyBWR().version` starts with `bwr-toy-<MODEL_VERSION>+data.`, and that it does not end with `.local`. The constant `EXPECTED_VERSION` is gone. The "2.0.0" check is in this note, as S-5.
2. `test_cpga_attribute_values` asserts `reference_pattern is not None` before it takes the shape.
3. The module docstring no longer says "DRAFT", and states the two changes.

**How `test_integration_workers.py` sets the start method and the worker count.** It does not change the scripts. Each run goes through a small wrapper written to the test's temporary folder. The wrapper imports the script as a module, sets the start method when asked, and calls the script's `main`. `run_benchmark.py` uses `Pool()` with its default size, `os.process_cpu_count()` in Python 3.13; the test sets `PYTHON_CPU_COUNT=2` for the wrapper's process, so the pool holds two workers. `run_reference_ga.py` gets `--workers 2`.

## Run folder (S-1 to S-6)

The run folder was a scratch folder, not in either repository.

| Rule | What I did | Result |
|---|---|---|
| S-1 | `git -C /home/user/ga-team archive c477d3b769c1… \| tar -x` | team export |
| S-2 | `git ls-remote origin refs/heads/claude/project-thread-iijlec refs/pull/10/head`, run read only in `/home/user/ga` at 05:38 UTC | both `8f657667efee7e564e8d437bc19a70f54c65aa90`; then `git -C /home/user/ga archive 8f657667… \| tar -x` (the commit is in the local object store; no fetch) |
| S-3 | copied `ssga/cpga.py`, `ssga/pairlog.py`, `ssga/reference_ga.py`, `tests/test_cpga.py`, `tests/test_reference_ga.py`, `benchmarks/run_cpga.py` from the CPGA export over the team export | done; nothing under `toybwr/`, `ssga/bwr_toy.py` or `ssga/data/` copied |
| S-4 | `cmp` of every file under `ssga/`, `tests/` and `benchmarks/` of the CPGA export with the team export, before the overlay | differ: `ssga/bwr_toy.py`, the three `ssga/data/*.json`, `benchmarks/analyze.py`, `benchmarks/run_benchmark.py`, `benchmarks/run_reference_ga.py`. No file is only in the CPGA export. The six overlay files are identical on both sides |
| S-5 | setup check in the run folder | `MODEL_VERSION == "2.0.0"`: True. `ssga.bwr_toy.ToyBWR is toybwr.ToyBWR`: True. `ToyBWR().version` = `ssga.bwr_toy.model().version` = `bwr-toy-2.0.0+data.4b40e548443b`: starts with `bwr-toy-2.0.0+data.`, no `.local` |
| S-6 | no `BWR_*` variable set | Python 3.13.18, numpy 2.5.3, scipy 1.18.1, `Linux-6.18.44-fc-v1098-x86_64-with-glibc2.39`, 4 logical processors |

S-4's list differs from NOTE-T-M4.9-3's as the Architect quotes it: it also names `benchmarks/analyze.py` and `benchmarks/run_benchmark.py`. These are the M4.4 stamp changes of the team branch (SPEC-TECH-001 5.7). The CPGA branch does not use either. In `ssga/`, the only differences are the model files, as expected, so nothing in `ssga/` goes to the Team Lead under S-4.

## Results (I-1 to I-7)

All commands ran from the run folder root. Logs are in `build/prototypes/integration/logs/`.

| Item | Command | Result | Pass rule met |
|---|---|---|---|
| I-1 | `python -m pytest -q -p no:cacheprovider tests/test_cpga_usage_shim.py` (the 8.2 version) | 26 passed (0.5 s) | yes |
| I-2 | `python -m pytest -q -p no:cacheprovider -rs tests` (with both new files in place) | 228 passed, 1 skipped (71 s) | yes. The skip: `tests/test_bwr_toy_adapter.py:691`, "at 2.x the tag is the version's own baseline", a version-gated 1.x-only check; it waits for no item |
| I-3 | `python -m pytest -q -p no:cacheprovider tests/test_cpga.py tests/test_reference_ga.py` | 30 passed (9 s) | yes |
| I-4 (a) | `python benchmarks/run_cpga.py --seed 0 --pop 10 --gen 3 --out <scratch>` | exit 0, 1.5 s, result files written | yes |
| I-4 (b) | `python benchmarks/run_cpga.py --seed 0 --out <scratch>` | exit 0, 56.7 s | yes |
| I-4 (c) | `python benchmarks/run_cpga.py --seeds 0 1 2 3 4 --workers 2 --out <scratch>` | exit 0, 187.6 s (the script reports 187.3 s on 2 workers) | yes |
| I-5 | `python benchmarks/run_cpga.py --seed 0 --out <scratch>` in the CPGA export alone (v0) | exit 0, 68.3 s. Of the 3282 values in the recorded `results/cpga/run_seed0.json`, 3281 are equal in the rerun. The one that differs is `time_s`, the run's wall time (62.5 s recorded, 67.8 s rerun), which is not a model output. Key only in the rerun: `best_dmax` in each `history` entry | yes (wall time aside, as in T-M4.9-3) |
| I-6 | `test_integration_workers.py::test_i6_benchmark_harness_pool_workers[default]` and `[spawn]`, and the same commands once by hand: `PYTHON_CPU_COUNT=2 python benchmarks/run_bwr_benchmark.py run --seeds 2 --pop 10 --gens 5 --problems BWR-cost BWR-margin T1 --out <scratch>/raw.json.gz`, then `... analyze --raw <scratch>/raw.json.gz --out <scratch>/res` | both tests passed (about 8 s each). By hand: 60 runs; every BWR row has `model_version` = `bwr-toy-2.0.0+data.4b40e548443b` = `ssga.bwr_toy.model().version`; T1 rows have none; top-level `model_versions` names the two BWR problems; `analyze` exit 0; `model_versions.json` gives 20 runs each for the BWR problems and "not recorded" for T1; `results.md` has `Model version: bwr-toy-2.0.0+data.4b40e548443b (20 runs)` under both BWR headings and no such line under T1 | yes |
| I-7 | `test_integration_workers.py::test_i7_reference_ga_two_workers[default]` and `[spawn]`, and by hand: `python benchmarks/run_reference_ga.py --seeds 0 1 --workers 2 --pop 4 --gen 2 --cycles 2 --out <scratch>` | both tests passed. By hand: exit 0, "on 2 workers"; `run_seed0.json`, `run_seed1.json` and both rows of `multiseed_summary.json` carry `model_version` = `bwr-toy-2.0.0+data.4b40e548443b`; `run_seed0.txt`, `run_seed1.txt`, `multiseed_summary.txt` and standard output end with `model: bwr-toy-2.0.0+data.4b40e548443b` | yes |

**I-6 settings.** SPEC-COMP-M4.9-INTEG asks for "the smallest settings RB accepts". `run` exits 0 with population 6 and 1 or 3 generations, but `analyze` then fails: its figure 2 sets a log scale, and every plotted BWR median is `inf` because no run found a feasible loading (`ValueError: Data cannot be log-scaled because all values are <= 0`). The same happens at main before hardening, so it is old behaviour; I raised it as F-0323. Population 10 with 5 generations is the smallest I tried with which both exit 0, so the test uses it.

**I-4 best design per seed (information, no bar; SPEC-COMP-M4.9-INTEG 2.3).** Team `c477d3b` with the CPGA overlay:

| Run | F | PBPR | SDM | Cycle length (EFPD) | Fresh cost (M$) | Fresh count |
|---|---|---|---|---|---|---|
| (a) seed 0, pop 10, gen 3 | 796.4 | 1.185 | 0.01227 | 563.0 | 33.0 | 28 |
| (b) seed 0 | 799.7 | 0.9841 | 0.03175 | 511.2 | 31.0 | 26 |
| (c) seed 0 | 799.7 | 0.9841 | 0.03175 | 511.2 | 31.0 | 26 |
| (c) seed 1 | 801.0 | 0.9475 | 0.01015 | 751.6 | 36.3 | 31 |
| (c) seed 2 | 801.0 | 1.000 | 0.01043 | 790.7 | 35.4 | 30 |
| (c) seed 3 | 801.0 | 0.8741 | 0.01100 | 780.8 | 36.0 | 30 |
| (c) seed 4 | 799.7 | 0.9755 | 0.03812 | 501.2 | 32.3 | 27 |

None of the CPGA's result files carries a model identifier (as F-0317 records).

## SPEC-COMP-M4.9-INTEG 7.2 and 7.3

- **7.2 item 2 (same CPGA commit):** holds at 05:38 UTC (S-2).
- **7.2 item 1 (same team content):** the tag does not exist yet, so the diff `c477d3b` to the tag commit cannot be made now. It is the Team Lead's validity rule for the tag step.
- **7.3:** the changed shim test ran as I-1 and I-2 on `c477d3b` (26 passed; 228 passed, 1 skipped). When the commit that adds the two files is made after the tag, 7.3 asks for I-1 and I-2 once more on that commit.

## Files

| Path | What |
|---|---|
| `build/prototypes/integration/tests/test_cpga_usage_shim.py` | I-1 test, 8.2 version (to commit after the tag) |
| `build/prototypes/integration/tests/test_integration_workers.py` | I-6 and I-7 tests (to commit after the tag) |
| `build/prototypes/integration/logs/I-1.log`, `I-2.log`, `I-3.log`, `I-4a.log`, `I-4b.log`, `I-4c.log`, `I-5.log` | standard output of each command, with its exit code and wall time |
| `build/prototypes/integration/logs/I-4-I-5-summary.log` | the I-5 comparison and the I-4 best-design numbers |
| `build/prototypes/integration/logs/I-6-direct.log`, `I-7-direct.log` | the I-6 and I-7 commands run by hand |
| `build/prototypes/integration/logs/I-6-I-7-pytest.log` | the passing run of `test_integration_workers.py` (final file) |
| `build/prototypes/integration/logs/I-2.before-comment-fix.log`, `I-6-I-7-pytest.before-comment-fix.log` | the same two runs before I changed one comment line of `test_integration_workers.py` to cite F-0323; same counts (228 passed, 1 skipped; 4 passed). I reran both so the logs match the final file |
| `build/prototypes/integration/logs/I-6-I-7-pytest.first-attempt.log` | the first run of that file, with an earlier version of the test. Two test faults showed: (1) I-6 at population 6 and 1 generation failed in `analyze` (the log-scale error above); (2) under `spawn` the workers could not read the wrapper's command-line arguments, so the pool kept restarting them, and I stopped the run. The test now uses population 10 with 5 generations, and the wrapper takes the root and script from the environment. Kept as the record; it is not a product result |

## Proposed glossary entry

- **Start method:** how Python's `multiprocessing` creates a worker process. `fork` copies the parent; `spawn` starts a new interpreter that imports the main module again. A pool that works under `fork` can fail under `spawn` when the worker needs set-up that only the parent ran.
