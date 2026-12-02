---
id: NOTE-T-M4.9-4
type: build-note
author_role: engineer
milestone: M4.9
version: 4
status: in-review
owner: team
inputs: [D-0031 (integration-test commit; F-0340), D-0028 (F-0340), D-0025 (T-M4.9-4; Team Lead's ruling of 2026-12-02 ~05:45Z), D-0026, F-0327 (Q-1, Q-3, Q-4), SPEC-COMP-M4.9-INTEG (v1), REL-BRANCH-001 (v3), build/prototypes/cpga/ (COMMIT.txt), tests/draft-T-M4.9-3/test_cpga_usage_shim.py (SHA-256 dd43802c…99914fb, named in SPEC-COMP-M4.9-INTEG)]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, liaison, release-manager]
---

# Build note T-M4.9-4: integration tests through `ssga.bwr_toy`

**Change note (v4, D-0031, 2026-12-02; F-0340).** The "Final file" line now names the integration-test commit `f729ca8` on `toybwr-hardening`. The 7.3 item now records I-1 and I-2 on that commit. The hashes labelled "at this run" are unchanged. I recomputed no hash.

**Change note (v3, D-0028, 2026-12-02; F-0340).** Text only. The SHA-256 of `test_integration_workers.py` in the table below is now labelled as the hash at the run it belongs to: `60d52a02…` at the v2 run, `e5757a50…` at the v1 run. Each is correct for its run and is kept. The file changed again after the v2 run (F-0329, D-0027), so neither hash is the final file's. A line naming the commit that holds the final file follows the table; it is filled in after the integration-test commit (after the 2.0.0 tag). I recomputed no hash.

**Change note (v2, D-0026, 2026-12-02).** For F-0327: corrected the run time in the summary (Q-1); in `test_integration_workers.py`, fixed the run-time docstring (Q-3) and made the I-7 test assert the start method it ran under (Q-4). New SHA-256 for that file. I reran I-7 under both start methods on `c477d3b`, then the whole file (I-6 and I-7) and I-2 so the logs match the final file. See "F-0327 rerun (v2)". No other result changed.

## Summary

I ran the whole integration set of SPEC-COMP-M4.9-INTEG (S-1 to S-6, I-1 to I-7) on one tested pair. Every item passed.

| Tested pair | Full hash |
|---|---|
| Team (the "2.0.0" build, Team Lead's ruling: before the tag) | `c477d3b769c110826707e58f1c3e891a25f1bb75` |
| CPGA (`claude/project-thread-iijlec`, PR 10) | `8f657667efee7e564e8d437bc19a70f54c65aa90` |

The new integration tests are **not committed** (Team Lead's ruling). They are kept as a workspace export under `build/prototypes/integration/tests/`, in repository layout, to be copied to `tests/` of the team branch and committed after the 2.0.0 tag. I made no change in `/home/user/ga-team` or `/home/user/ga`: no file written, nothing staged, no git command that changes state.

**Run times (corrected in v2, F-0327 Q-1).** The main run of S-1 to S-6 and I-1 to I-7 ended at 06:03 UTC. After the comment fix, the I-6 and I-7 tests and I-2 were rerun from about 06:24 to 06:26 UTC (log times 06:24:56 and 06:26:08 UTC). v1 gave 06:03 UTC for the whole task, which was wrong for those reruns. QA found that the timings are unaffected (F-0327 Q-1). The v2 reruns ran from 06:46 to 06:54 UTC (below).

## The integration tests (workspace export, to be committed after the tag)

| File (repository path) | SHA-256 | What it holds |
|---|---|---|
| `tests/test_cpga_usage_shim.py` | `d2ee75d7f8a753872cf0a18fcc4144ba529258f4e4bf4881324ef073796ebd28` | I-1: the T-M4.9-3 draft shim test, adopted with the two changes of SPEC-COMP-M4.9-INTEG 8.2 (below). 26 tests |
| `tests/test_integration_workers.py` | at this run (v2, 06:50 to 06:54 UTC): `60d52a02f11332f89c5acb47a487a77a1a8aeb3c2ec978c05929e0f9022ae10b` (at the v1 run: `e5757a50…793a9f`). Not the final file (see below the table) | New. I-6 and I-7 as tests: the repository's scripts run unchanged as command lines in fresh processes, with two pool workers, once with the default start method and once under `spawn`. The I-7 test asserts the start method it ran under. 4 tests, about 17 s on an idle machine (about 35 s in the v2 rerun, on a loaded machine) |

**Final file (F-0340).** Commit that holds the final `tests/test_integration_workers.py`: `f729ca83c7addc612ec9990175ee9f781e3c41f6` on `toybwr-hardening` (D-0031, after the 2.0.0 tag). It also holds the final `tests/test_cpga_usage_shim.py`.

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
| I-2 | `python -m pytest -q -p no:cacheprovider -rs tests` (with both new files in place) | 228 passed, 1 skipped (71 s; v2 rerun with the final file: 228 passed, 1 skipped, 153 s on a loaded machine) | yes. The skip: `tests/test_bwr_toy_adapter.py:691`, "at 2.x the tag is the version's own baseline", a version-gated 1.x-only check; it waits for no item |
| I-3 | `python -m pytest -q -p no:cacheprovider tests/test_cpga.py tests/test_reference_ga.py` | 30 passed (9 s) | yes |
| I-4 (a) | `python benchmarks/run_cpga.py --seed 0 --pop 10 --gen 3 --out <scratch>` | exit 0, 1.5 s, result files written | yes |
| I-4 (b) | `python benchmarks/run_cpga.py --seed 0 --out <scratch>` | exit 0, 56.7 s | yes |
| I-4 (c) | `python benchmarks/run_cpga.py --seeds 0 1 2 3 4 --workers 2 --out <scratch>` | exit 0, 187.6 s (the script reports 187.3 s on 2 workers) | yes |
| I-5 | `python benchmarks/run_cpga.py --seed 0 --out <scratch>` in the CPGA export alone (v0) | exit 0, 68.3 s. Of the 3282 values in the recorded `results/cpga/run_seed0.json`, 3281 are equal in the rerun. The one that differs is `time_s`, the run's wall time (62.5 s recorded, 67.8 s rerun), which is not a model output. Key only in the rerun: `best_dmax` in each `history` entry | yes (wall time aside, as in T-M4.9-3) |
| I-6 | `test_integration_workers.py::test_i6_benchmark_harness_pool_workers[default]` and `[spawn]`, and the same commands once by hand: `PYTHON_CPU_COUNT=2 python benchmarks/run_bwr_benchmark.py run --seeds 2 --pop 10 --gens 5 --problems BWR-cost BWR-margin T1 --out <scratch>/raw.json.gz`, then `... analyze --raw <scratch>/raw.json.gz --out <scratch>/res` | both tests passed (about 8 s each). By hand: 60 runs; every BWR row has `model_version` = `bwr-toy-2.0.0+data.4b40e548443b` = `ssga.bwr_toy.model().version`; T1 rows have none; top-level `model_versions` names the two BWR problems; `analyze` exit 0; `model_versions.json` gives 20 runs each for the BWR problems and "not recorded" for T1; `results.md` has `Model version: bwr-toy-2.0.0+data.4b40e548443b (20 runs)` under both BWR headings and no such line under T1 | yes |
| I-7 | `test_integration_workers.py::test_i7_reference_ga_two_workers[default]` and `[spawn]`, and by hand: `python benchmarks/run_reference_ga.py --seeds 0 1 --workers 2 --pop 4 --gen 2 --cycles 2 --out <scratch>` | both tests passed (v2 rerun with the start-method assertion: both passed, `fork` and `spawn`; see below). By hand: exit 0, "on 2 workers"; `run_seed0.json`, `run_seed1.json` and both rows of `multiseed_summary.json` carry `model_version` = `bwr-toy-2.0.0+data.4b40e548443b`; `run_seed0.txt`, `run_seed1.txt`, `multiseed_summary.txt` and standard output end with `model: bwr-toy-2.0.0+data.4b40e548443b` | yes |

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
- **7.3:** the changed shim test ran as I-1 and I-2 on `c477d3b` (26 passed; 228 passed, 1 skipped). When the commit that adds the two files is made after the tag, 7.3 asks for I-1 and I-2 once more on that commit. *(v4)* Done on `f729ca8` (D-0031), in a run folder built by S-1 to S-6 (CPGA `8f657667…`, both refs read with `git ls-remote origin` at 12:41 UTC): I-1 26 passed; I-2 228 passed, 1 skipped (`tests/test_bwr_toy_adapter.py:694`, "at 2.x the tag is the version's own baseline"; line 694, not 691, because the F-0335 commit `d90131e` added lines above it). Logs: `build/logs/D-0031-eng/run2-I-1.log`, `run2-I-2.log`.

## Files

| Path | What |
|---|---|
| `build/prototypes/integration/tests/test_cpga_usage_shim.py` | I-1 test, 8.2 version (to commit after the tag) |
| `build/prototypes/integration/tests/test_integration_workers.py` | I-6 and I-7 tests (to commit after the tag) |
| `build/prototypes/integration/logs/I-1.log`, `I-3.log`, `I-4a.log`, `I-4b.log`, `I-4c.log`, `I-5.log` | standard output of each command, with its exit code and wall time |
| `build/prototypes/integration/logs/I-4-I-5-summary.log` | the I-5 comparison and the I-4 best-design numbers |
| `build/prototypes/integration/logs/I-6-direct.log`, `I-7-direct.log` | the I-6 and I-7 commands run by hand |
| `build/prototypes/integration/logs/I-6-I-7-pytest.log` | the passing run of `test_integration_workers.py` (final v2 file) |
| `build/prototypes/integration/logs/I-7-rerun.log` | v2: the I-7 tests under both start methods, verbose, with the start-method control |
| `build/prototypes/integration/logs/I-2.log` | v2: I-2 with the final v2 file |
| `build/prototypes/integration/logs/I-2.before-F-0327.log`, `I-6-I-7-pytest.before-F-0327.log` | the v1 logs of the same two runs (06:24 to 06:26 UTC), with the v1 file |
| `build/prototypes/integration/logs/I-2.before-comment-fix.log`, `I-6-I-7-pytest.before-comment-fix.log` | the same two runs before I changed one comment line of `test_integration_workers.py` to cite F-0323; same counts (228 passed, 1 skipped; 4 passed). I reran both so the logs match the final file |
| `build/prototypes/integration/logs/I-6-I-7-pytest.first-attempt.log` | the first run of that file, with an earlier version of the test. Two test faults showed: (1) I-6 at population 6 and 1 generation failed in `analyze` (the log-scale error above); (2) under `spawn` the workers could not read the wrapper's command-line arguments, so the pool kept restarting them, and I stopped the run. The test now uses population 10 with 5 generations, and the wrapper takes the root and script from the environment. Kept as the record; it is not a product result |

## F-0327 rerun (v2)

**What changed in `tests/test_integration_workers.py`.**

- Q-3: the module docstring said the tests take "about a minute". It now says the four tests take about 17 s together on an otherwise idle machine with four logical processors, and longer when other work shares the processors.
- Q-4: `test_i7_reference_ga_two_workers` now asserts that the wrapper's output contains `wrapper: start method <m>,`. For `spawn`, `<m>` is `spawn`. For the default, `<m>` is the platform's default, read as the first entry of `multiprocessing.get_all_start_methods()` (`fork` here). `run_reference_ga.py` at `c477d3b` builds its pool with `multiprocessing.Pool()`, which uses that global start method, so the line names the method the two workers ran under. A new helper, `_expected_start_method`, holds the rule. The I-7 docstring in the module header says so.
- No other change. `test_cpga_usage_shim.py` is unchanged (SHA-256 as above).

**Run folder.** Built again by S-1 to S-6 in a scratch folder:

| Rule | Result |
|---|---|
| S-1 | `git -C /home/user/ga-team archive c477d3b769c110826707e58f1c3e891a25f1bb75 \| tar -x` |
| S-2 | `git ls-remote origin` at 06:45:53 UTC: both refs `8f657667efee7e564e8d437bc19a70f54c65aa90`; export from `/home/user/ga` |
| S-3 | the six overlay files copied; each was byte-identical to the team export's copy |
| S-4 | not repeated (same pair as v1) |
| S-5 | `MODEL_VERSION == "2.0.0"`: True; `ToyBWR is toybwr.ToyBWR`: True; `ToyBWR().version` = `model().version` = `bwr-toy-2.0.0+data.4b40e548443b`, no `.local` |
| S-6 | no `BWR_*` variable; Python 3.13.18, numpy 2.5.3, scipy 1.18.1, `Linux-6.18.44-fc-v1098-x86_64-with-glibc2.39`, 4 logical processors |

Both test files (the v2 `test_integration_workers.py` and the unchanged `test_cpga_usage_shim.py`) were copied into `tests/` of the run folder.

**Results (06:50 to 06:54 UTC).** The load average was 6.2 to 7.2 on four processors during these runs, so the wall times are longer than in v1.

| Run | Command | Result |
|---|---|---|
| I-7, both start methods | `python -m pytest -v -p no:cacheprovider tests/test_integration_workers.py -k i7 --durations=0` | `[default]` passed, `[spawn]` passed (3.6 s) |
| I-7 control | each method run once through the test's own `_run` | default: first line `wrapper: start method fork, process cpu count 2`; spawn: `wrapper: start method spawn, process cpu count 2`. In each run the expected line is present and the other method's line is absent, so the new assertion fails if the method is wrong |
| I-6 and I-7 | `python -m pytest -q -p no:cacheprovider tests/test_integration_workers.py --durations=0` | 4 passed (35.5 s) |
| I-2 | `python -m pytest -q -p no:cacheprovider -rs tests` | 228 passed, 1 skipped (153 s); the same skip as v1 |

Earlier in the same session (06:46 to 06:50 UTC) I ran the same commands on an intermediate version of the file, which differed only in the docstring's timing sentence. The results were the same (I-7 2 passed; 4 passed; 228 passed, 1 skipped). Those logs are not kept.

## Proposed glossary entry

- **Start method:** how Python's `multiprocessing` creates a worker process. `fork` copies the parent; `spawn` starts a new interpreter that imports the main module again. A pool that works under `fork` can fail under `spawn` when the worker needs set-up that only the parent ran.
