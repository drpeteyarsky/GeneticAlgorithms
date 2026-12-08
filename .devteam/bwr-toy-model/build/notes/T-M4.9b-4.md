---
id: NOTE-T-M4.9b-4
type: build-note
author_role: engineer
milestone: M4.9b
version: 1
status: in-review
owner: team
inputs: [D-0036 (P2d: T-M4.9b-4, T-M4.9b-12, T-M4.9b-6), D-0034 (task text), SPEC-COMP-M4.9-INTEG (v2: S-1 to S-6, I-1 to I-7, 7.2), NOTE-T-M4.9-4 (v4, the c477d3b run), CALC-004 v4 (part C), CALC-015 v1.1]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, liaison, release-manager]
---

# Build note T-M4.9b-4: integration rerun on T2 (`dbafa59`)

## Summary

On the final 2.0.0, T2, I reran I-1 to I-4 and I-6 to I-7 from exports only. Every item passes.

- I-1, the shim test, and I-4, the real CPGA calls, pass unchanged with the decision #18 cell counts (22 cells, 17 with a blade, on the 240 core).
- I did not rerun I-5, the v0 control on the CPGA commit, because the CPGA tip has not moved (7.2 item 2).
- I made no change in either repository and committed nothing. I changed no code.

The timing part of this task, the pre-check, WT-h and WT-h2, is in CALC-004 v4, part C. The pre-check passes at 0.900, and all nine WT-h rows pass at B_h = 1.10, none rerun.

**One S-4 row for the Team Lead (information).** `ssga/reference_ga.py` now differs between the CPGA export and the team export. The difference is the F-0387 (d) docstring commit `45b12b1`. An AST compare with the docstrings blanked is equal, so the CPGA does not run on GA code the team branch lacks.

| Tested pair | Full hash |
|---|---|
| Team (T2, final 2.0.0) | `dbafa5964614b95a5d227829987c99d0d2407fb8` |
| CPGA (`claude/project-thread-iijlec`, PR 10) | `8f657667efee7e564e8d437bc19a70f54c65aa90` (both refs, `git ls-remote origin` at 2026-12-08T08:37:56Z) |

## Run folder (S-1 to S-6)

The run folder is a scratch folder outside both repositories. The logs are in `build/logs/D-0036-eng/`.

| Rule | Result |
|---|---|
| S-1 | `git -C /home/user/ga-team archive dbafa59 \| tar -x`. Full hash as above (`S-1-team-hash.txt`) |
| S-2 | Both refs read `8f657667…`, unchanged since NOTE-T-M4.9-4. Exported from `/home/user/ga`'s object store, with no fetch (`S-2-cpga-refs.txt`) |
| S-3 | The six overlay files were copied. Five are byte-identical to the team's copy. `ssga/reference_ga.py` is not; see S-4 (`S-3.txt`) |
| S-4 | Files that differ: `ssga/bwr_toy.py`, the three `ssga/data/*.json`, `benchmarks/analyze.py`, `benchmarks/run_benchmark.py`, `benchmarks/run_reference_ga.py` (all as before), **plus `ssga/reference_ga.py`**. That file differs only in docstrings: AST equal with docstrings blanked, and the only commit on it after `c477d3b` is `45b12b1` (`S-4.txt`). **This goes to the Team Lead in the record, as information.** |
| S-5 | `MODEL_VERSION == "2.0.0"`: True. `ssga.bwr_toy.ToyBWR is toybwr.ToyBWR`: True. `ToyBWR().version` = `model().version` = `bwr-toy-2.0.0+data.4b40e548443b`, with no `.local`. `n_cells` 22, 17 with a blade (`S-5-S-6.txt`) |
| S-6 | No `BWR_*` variable. Python 3.13.18, numpy 2.5.3, scipy 1.18.1, `Linux-6.18.44-fc-v1362-x86_64-with-glibc2.39`, 4 logical processors |

## Results

All commands ran from the run-folder root, at 08:38 to 08:45 UTC, before the timing window.

| Item | Command | Result | Pass rule met |
|---|---|---|---|
| I-1 | `python -m pytest -q -p no:cacheprovider tests/test_cpga_usage_shim.py` | 26 passed (0.6 s) | yes, unchanged |
| I-2 | `python -m pytest -q -p no:cacheprovider -rs tests` | 228 passed, 1 skipped (105 s). The skip: `tests/test_bwr_toy_adapter.py:694`, "at 2.x the tag is the version's own baseline", the same version-gated skip as before | yes |
| I-3 | `python -m pytest -q -p no:cacheprovider tests/test_cpga.py tests/test_reference_ga.py` | 30 passed (11 s) | yes |
| I-4 (a) | `python benchmarks/run_cpga.py --seed 0 --pop 10 --gen 3 --out <scratch>` | exit 0, 1.6 s | yes |
| I-4 (b) | `python benchmarks/run_cpga.py --seed 0 --out <scratch>` | exit 0, 70.0 s | yes |
| I-4 (c) | `python benchmarks/run_cpga.py --seeds 0 1 2 3 4 --workers 2 --out <scratch>` | exit 0, 185.9 s (the script reports 185.7 s on 2 workers) | yes |
| I-6 | `test_integration_workers.py` (both start methods) and by hand: `PYTHON_CPU_COUNT=2 python benchmarks/run_bwr_benchmark.py run --seeds 2 --pop 10 --gens 5 --problems BWR-cost BWR-margin T1 …`, then `analyze` | tests passed. By hand: 60 rows; every BWR row has `model_version` `bwr-toy-2.0.0+data.4b40e548443b`; T1 rows have none; `model_versions.json` gives 20 runs per BWR problem and "not recorded" for T1; `results.md` has the model line under both BWR headings; `analyze` exit 0 | yes |
| I-7 | `test_integration_workers.py` (both start methods) and by hand: `python benchmarks/run_reference_ga.py --seeds 0 1 --workers 2 --pop 4 --gen 2 --cycles 2 …` | tests passed (4 passed for I-6 and I-7, 15 s). By hand: exit 0, "on 2 workers"; both `run_seed*.json` files and both `multiseed_summary.json` rows carry the identifier; the three `.txt` files end with `model: bwr-toy-2.0.0+data.4b40e548443b` | yes |

**I-4 best design per seed, against the earlier run on `c477d3b` (information, no bar).**

| Run | F | PBPR | SDM | Cycle length (EFPD) | Fresh cost (M$) | Fresh count | Earlier (`c477d3b`): F / PBPR / SDM / EFPD / cost / count |
|---|---|---|---|---|---|---|---|
| (a) seed 0, pop 10, gen 3 | 798.3 | 1.088 | 0.03108 | 633.8 | 34.1 | 29 | 796.4 / 1.185 / 0.01227 / 563.0 / 33.0 / 28 |
| (b) seed 0 | 800.3 | 1.031 | 0.01004 | 756.2 | 32.9 | 27 | 799.7 / 0.9841 / 0.03175 / 511.2 / 31.0 / 26 |
| (c) seed 0 | 800.3 | 1.031 | 0.01004 | 756.2 | 32.9 | 27 | 799.7 / 0.9841 / 0.03175 / 511.2 / 31.0 / 26 |
| (c) seed 1 | 800.2 | 1.042 | 0.01008 | 795.7 | 37.0 | 32 | 801.0 / 0.9475 / 0.01015 / 751.6 / 36.3 / 31 |
| (c) seed 2 | 801.0 | 0.9858 | 0.01010 | 800.4 | 35.8 | 30 | 801.0 / 1.000 / 0.01043 / 790.7 / 35.4 / 30 |
| (c) seed 3 | 801.1 | 0.9900 | 0.01031 | 816.9 | 35.6 | 30 | 801.0 / 0.8741 / 0.01100 / 780.8 / 36.0 / 30 |
| (c) seed 4 | 799.9 | 0.9925 | 0.03331 | 539.9 | 33.0 | 28 | 799.7 / 0.9755 / 0.03812 / 501.2 / 32.3 / 27 |

Run (b) and run (c) seed 0 agree with each other, as before.

The values differ from the earlier run because the model changed between the two runs: decision #18's cells and rod search. Seed 0's best design moves from PBPR 0.984, 511 EFPD, to PBPR 1.031, 756 EFPD. The best designs of seeds 0 and 1 now sit above PBPR 1.0, while every earlier best was at or below 1.0 apart from run (a). That matches the CALC-015 reading that bundle power binds on every core. None of the CPGA's result files carries a model identifier, as before (F-0317).

## 7.2

- **Item 2 (same CPGA commit).** Holds. Both refs read `8f657667…` at 08:37:56Z, so I-5 does not run again.
- **Item 1 (validity rule).** It fails for `c477d3b` → T2 by design, because the model changed under decision #18. That is why this rerun was dispatched. The results above are the 2.0.0 record, together with CALC-004 v4 part C for the timings.

## Files

| Path | What |
|---|---|
| `build/logs/D-0036-eng/S-1-team-hash.txt`, `S-2-cpga-refs.txt`, `S-3.txt`, `S-4.txt`, `S-5-S-6.txt` | Set-up records |
| `build/logs/D-0036-eng/I-1.log`, `I-2.log`, `I-3.log`, `I-4a.log`, `I-4b.log`, `I-4c.log`, `I-6-I-7-pytest.log`, `I-6-direct-run.log`, `I-6-direct-analyze.log`, `I-7-direct.log` | Standard output of each command, with its exit code, wall time and load |
| `build/logs/D-0036-eng/I-4-I-6-I-7-summary.log` | The I-4 table above, and the I-6 and I-7 identifier checks |
| `build/prototypes/solver/wth-T-M4.9b-6/` | The timing window of CALC-004 part C (exports, raw files, `window.log`) |
