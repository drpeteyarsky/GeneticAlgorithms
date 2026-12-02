---
id: TEST-RESULTS-WT-g
type: test-results
author_role: test-engineer
milestone: M4
version: 4
status: in-review
owner: team
inputs: [D-0025 (T-M4.9-5, WT-g; Team Lead's ruling via the Liaison), REL-BRANCH-001 v3, "D-0026 (F-0327 item Q-2)", QA-REVIEW-M4.9, "D-0028 (F-0340)", "D-0031 (F-0340, the commit line)"]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, release-manager]
---

# Results WT-g (T-M4.9-5): full suite on the "2.0.0" build

**Change note.** v4 (D-0031, F-0340): I added one line under the integration table, naming the commit that holds the final files. I recomputed no hash. No result, count or time changes. v3 (D-0028, F-0340): I labelled the SHA-256 values in "Information only: the uncommitted integration tests" as the hashes at this run. The file `tests/test_integration_workers.py` has changed since this run, so its hash here is not the hash of the final file. I did not recompute any hash. Once the integration tests are committed, I will add one line naming the commit that holds the final file. No result, count or time changes. v2 (D-0026, F-0327 item Q-2): I corrected one sentence in "Information only: the uncommitted integration tests". v1 said the shim test cannot import the CPGA module without the overlay. That was wrong: `c477d3b` already holds all six overlay files, byte-identical to the CPGA's, so the overlay changes nothing. No result, count or time changes. v1: first version.

## Verdict

**Pass.** The committed suite passes on `c477d3b`, and it takes **91.4 s** of wall time on one core. The limit is 5 minutes (300 s).

## What I ran on

| Item | Value |
|---|---|
| Commit | `c477d3b769c110826707e58f1c3e891a25f1bb75` ("F-0311 item 2: pin the final baseline _2.0.0 metadata"), head of `toybwr-hardening`. Per the Team Lead's ruling, "2.0.0" means this build and its `_2.0.0` data. The `2.0.0` tag does not exist yet (tags present: `1.0.0`, `2.0.0-dev.1`). |
| Source | A clean export of the commit (`git -C /home/user/ga-team archive c477d3b… \| tar -x`) into a scratch folder. The worktree was clean (`git status --short` printed nothing) and at `c477d3b` before and after my runs. |
| `MODEL_VERSION` | `2.0.0` |
| One core | Every command ran under `taskset -c 0` (the machine has 4 logical processors). No other heavy job was running (load average 0.25 at the start). |
| Environment | Python 3.13.18, numpy 2.5.3, scipy 1.18.1, pytest 9.1.1, `Linux-6.18.44-fc-v1098-x86_64-with-glibc2.39`. No `BWR_*` variable set. |
| Time | Wall time from the shell, start to end of each command. Window 06:28:37Z to 06:31:47Z, 2026-12-02. |

I changed no file under `toybwr/`, `ssga/`, `benchmarks/` or the scripts, made no commit, and ran no git command that changes state.

## Results

| Test | Traces to | Pass/Fail | Evidence | Finding |
|---|---|---|---|---|
| WT-g-1 Full suite, model side: `python -m pytest -q -p no:cacheprovider -rs toybwr/tests` | T-M4.9-5; SPEC-TECH-001 10.1 | Pass | 397 passed, 8 skipped; exit 0; **33.5 s**. `logs-WT-g/01-model-suite.log` | none |
| WT-g-2 Full suite, GA side: `python -m pytest -q -p no:cacheprovider -rs tests` (separate process) | T-M4.9-5 | Pass | 198 passed, 1 skipped; exit 0; **57.9 s**. `logs-WT-g/02-ga-suite.log` | none |
| WT-g-3 Lock, model-side reader, own process: `toybwr/tests/test_regression.py` | T-M4.9-5; SPEC-TECH-001 7.3 | Pass | 18 passed, 2 skipped (the problem triples, GA glue); 3.0 s. Reader selects `toybwr/tests/data/bwr_toy_regression_baseline_2.0.0`, with `ssga` not imported. `logs-WT-g/03-lock-model-side.log`, `07-baseline-model-side.log` | none |
| WT-g-4 Lock, GA-side reader, own process: `tests/test_bwr_toy_regression.py` | T-M4.9-5; SPEC-TECH-001 7.3 | Pass | 19 passed; 3.1 s. Reader selects `toybwr/tests/data/bwr_toy_regression_baseline_2.0.0`. `logs-WT-g/04-lock-ga-side.log`, `06-baselines-chosen.log` | none |
| WT-g-5 Both lock readers in one process are refused | SPEC-TECH-001 9.8 (by design) | Pass | Exit 2 at collection: the model-side blocker stops `import ssga.bwr_toy` in the GA-side reader. This is why WT-g-3 and WT-g-4 run in separate processes. `logs-WT-g/08-combined-run-refused.log` | none |
| WT-g-6 `toybwr` tests with `ssga` not importable (blocker active) | AC-15; SPEC-TECH-001 10.1 items 2 and 3 | Pass | WT-g-1 ran with the `conftest.py` blocker installed: every `ssga` import raises `ModuleNotFoundError`. | none |
| WT-g-7 `toybwr` tests with `ssga` absent from disk | AC-15; SPEC-TECH-001 9.8 | Pass | Export of `toybwr/` alone; `find_spec('ssga')` is None. 396 passed, 9 skipped; exit 0; 33.0 s. The one extra skip is `test_isolation.py:63`, "the GA package is not next to toybwr here; check 1 still runs". `logs-WT-g/09-ssga-absent-check.log`, `10-model-suite-ssga-absent.log` | none |
| WT-g-8 Import-isolation test, own process: `toybwr/tests/test_isolation.py -v` | AC-15; SPEC-TECH-001 9.8 checks 1 to 3 | Pass | 8 passed (fresh process, command line, `--version` command line, static scan, planted violations, standard-library/numpy/scipy imports only, no GA words); 1.4 s. `logs-WT-g/05-isolation.log` | none |
| WT-g-9 Time budget: WT-g-1 + WT-g-2 on one core | T-M4.9-5 (at most 5 minutes) | Pass | 33.5 s + 57.9 s = **91.4 s** (pytest's own times: 33.13 s + 57.28 s = 90.4 s). Margin 208.6 s. | none |

Logs are in `tests/logs-WT-g/` of the workspace.

### Skips (all gated on the version or on GA glue)

- `toybwr/tests/test_regression.py:218` (2): problem triples `problem_BWR-cost`, `problem_BWR-margin`; the GA-side reader checks them.
- `toybwr/tests/test_step_baseline_metadata.py:101` (1): checked only while the running version is `2.0.0-dev.1`.
- `toybwr/tests/test_version.py:130` (3), `:155` (1), `:225` (1): 1.x-only checks.
- `tests/test_bwr_toy_adapter.py:691` (1): "at 2.x the tag is the version's own baseline".

### Comparison with the last tagged step

At `2.0.0-dev.1` the record gives 390 passed, 7 skipped (model) and 198 passed, 1 skipped (GA). At `c477d3b` the model side has 397 passed, 8 skipped. The one new skip is the step-baseline metadata test, which holds only at `2.0.0-dev.1`. The GA side is unchanged.

## Information only: the uncommitted integration tests

These are not part of WT-g's pass/fail or time. I copied the two workspace files from `build/prototypes/integration/tests/` into a third export of `c477d3b`, with the six CPGA overlay files from `8f657667efee7e564e8d437bc19a70f54c65aa90` (`ssga/cpga.py`, `ssga/pairlog.py`, `ssga/reference_ga.py`, `tests/test_cpga.py`, `tests/test_reference_ga.py`, `benchmarks/run_cpga.py`). The overlay is a no-op at `c477d3b`: all six files are already in that commit, byte-identical to the CPGA's (`tests/logs-T-M5-2/12-overlay-identity.log`; QA-REVIEW-M4.9 section 2 found the same). So the two files also pass without the overlay: QA's rerun of `pytest tests` with them in a plain export of `c477d3b` gave 228 passed, 1 skipped (QA-REVIEW-M4.9 section 2), and the shim draft alone passes in a plain export too (`tests/logs-T-M5-2/17a-shim-draft.log`). Committing the two files to `tests/` will therefore not break `pytest tests` on the team branch.

| Run | Result |
|---|---|
| `taskset -c 0 python -m pytest -q -p no:cacheprovider -rs tests/test_cpga_usage_shim.py tests/test_integration_workers.py` | 30 passed; exit 0; 28.7 s. SHA-256 of the two files at this run: `d2ee75d7…6ebd28` (`test_cpga_usage_shim.py`) and `e5757a50…793a9f` (`test_integration_workers.py`), the same as the Engineer's build note listed at that time. These hashes identify the versions this run used; they may differ from the hashes of the files as committed. `logs-WT-g/11-integration-info.log`, `11-integration-info.sha` |

**Final files (F-0340).** The commit that holds the final `tests/test_cpga_usage_shim.py` and `tests/test_integration_workers.py` is `f729ca83c7addc612ec9990175ee9f781e3c41f6` ("T-M4.9-4: the M4.9 integration tests") on `toybwr-hardening`. Neither file changes between that commit and `cdbb624` (`git diff --stat f729ca8 cdbb624` on the two paths is empty).

Once these files are committed, the GA-side suite will grow by about 28 s on one core. The committed suite plus these would still be about 120 s, well inside the 5-minute limit.

## Findings

None. I did not use F-0324.
