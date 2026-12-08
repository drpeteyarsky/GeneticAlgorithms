---
id: TEST-RES-M3.5-CALLERS
type: test-results
author_role: engineer
milestone: M3
version: 1
status: in-review
owner: team
inputs: [SPEC-TECH-001 v4, SPEC-BEH-001 v4, PLAN-TASKS-001 v2, EXT-CPGA-001, B0 (build/prototypes/regression/), build/prototypes/split/, build/prototypes/cpga/, build/prototypes/v0/]
visible_to: [team-lead, test-engineer, engineer, qa-reviewer, liaison]
---

# Every caller on the split (T-M3.5-5)

**Result: 35 of 35 checks pass.** The existing tests pass unchanged. The benchmark scripts run with pool workers under the default start method (fork, on Linux) and under `spawn`, and their results equal v0's. The CPGA branch's own code runs unchanged on the split adapter and gives bit-identical numbers. The pickle round trips of 9.6 work. The `toybwr` tests pass with `ssga` blocked, and also on a copy of `toybwr/` alone, where `ssga` does not exist at all.

The script is `run_callers_check.py` in this folder. Its full output is `callers-check.log`, with paths shortened to `<split>`, `<prototypes>` and `<work>`. Every run used one BLAS thread. The run took about one minute of light compute, and none of it ran inside a timing window. The v0 and CPGA exports were only read: every process that imported from them had `PYTHONDONTWRITEBYTECODE=1`, and afterwards neither folder had a new file.

## Results

| # | Check (spec item) | Settings | Result |
|---|---|---|---|
| 1 | `tests/test_bwr_toy.py`, `test_reference_ga.py`, `test_ssga.py` byte-identical to the commit, and passing (B-2.3, 9.9) | `python -m pytest`; `test_cpga.py` also run | byte-identical; 57 passed |
| 2 | Adapter, data-copy and suite-runner tests (9.2, 9.4, 9.7, 9.8 check 4, 10.2) | `tests/test_bwr_toy_adapter.py`, `test_bwr_toy_data_copies.py`, `test_toybwr_suite.py` | 64 passed, 8 skipped (1.0.0 items, see below) |
| 3 | `python -m pytest toybwr/tests` with `ssga` blocked (9.8 checks 1 to 4, B-12.3) | repository root of the split | 22 passed, 3 skipped |
| 4 | The same suite on a copy of `toybwr/` alone in an empty folder | `importlib.util.find_spec("ssga")` is None there | 21 passed, 4 skipped |
| 5 | The `conftest.py` "own process" exit (10.1 item 3) | pytest started in a process that had imported `ssga` | stops with the 10.1 message, exit 4 |
| 6 | GA-side regression lock against B0 (7.3) | `regression/test_bwr_toy_regression.py`, `BWR_REGRESSION_REPO` = split | 19 passed (data hashes of both folders, inputs, 15 cases, 3 CLI texts) |
| 7 | `run_bwr_benchmark.py run`, pool workers, default start method (9.6, 3.11) | `--seeds 2 --gens 3 --pop 12 --problems BWR-cost BWR-margin`, all 10 algorithms, `Pool()` on 4 processors | 40 runs; rows equal to v0's, timing fields left out |
| 8 | The same under `spawn` | `multiprocessing.set_start_method("spawn")`, then the script run as `__main__` through `runpy`, so the workers re-import it | 40 runs; rows equal to v0's |
| 9 | `run_reference_ga.py`, two seeds on two workers (9.6) | `--seeds 0 1 --workers 2 --pop 8 --gen 2 --cycles 2` | both seeds' JSON equal to v0's, timing left out |
| 10 | CPGA's `tests/test_cpga.py` on the split adapter | overlay folder, see below | 12 passed |
| 11 | CPGA's `benchmarks/run_cpga.py`, two seeds on two workers | `--seeds 0 1 --workers 2 --pop 8 --gen 2 --cycles 3` (the script needs at least 3 cycles) | both seeds' JSON equal to the unsplit CPGA export's, timing left out |
| 12 | Every model call that EXT-CPGA-001 lists, made directly | see the list below | 75 arrays, bit-identical to the unsplit export |
| 13 | 9.6 pickle round trips | `tests/test_bwr_toy_adapter.py::test_pickle_round_trips`, plus a `ToyBWR` and `BWR_PROBLEMS["BWR-cost"]` sent to and back from a `spawn` pool worker | pass; numbers bit-identical after the trip |

## How the CPGA calls ran

The CPGA branch is exported read only in `build/prototypes/cpga/` (commit `8f657667efee`; its `COMMIT.txt` says why that commit). For checks 10 to 12, I built an overlay folder in my run folder:

- From the CPGA export: `ssga/` (with `cpga.py`, `pairlog.py`, `reference_ga.py`), `benchmarks/` (with `run_cpga.py`) and `tests/` (with `test_cpga.py`).
- From the split: `ssga/bwr_toy.py` (the adapter), `ssga/data/` and `toybwr/` (without its tests).

A byte comparison confirmed that the five CPGA files in the overlay are the branch's own files. The CPGA code itself was not changed. "Unsplit" means the same calls run on the CPGA export as it is.

**CPGA calls run (EXT-CPGA-001):**

- `ToyBWR(path)` with `ssga/data/bwr_toy_data.json`, and `ToyBWR()` as RG calls it. From the split, `ToyBWR()` reads the `toybwr/data/` copy.
- The attributes `n_pos`, `nodes`, `mask`, `types`, `data["fuel_types"][T]["label"]` for each type, `tp["cost_Musd"]`, `reference_pattern`, `cand_type`, `cand_E0`, `cand_batch`, `cell`, `n_cells`, `n_cand`, `dE`, `n_steps`, `target_E`, `p_assy`, `lim["SDM_min"]` and `lim["bundle_power_limit_MWt"]`.
- `evaluate_loading(T, E0, fresh=FR)` with int and float (2, 60) arrays, and with one loading as (1, 60). The result keys `E_target`, `L_efpd`, `pbpr`, `sdm`, `cost`, `keff_rod`, `n_lim` and `rpf_states` were compared.
- `kinf_hot(types, E)` with 1D (60,) arrays.
- Through the CPGA's and RG's own code: `cpga.CLayout(m)`, which calls `evaluate_loading` and `kinf_hot`; `reference_ga.Layout(m)`; and `reference_ga.evaluate_population` on the reference genome over 2 cycles. Then `cpga.run` and `cpga.evaluate_population` inside `run_cpga.py` (check 11), and the 12 tests of `test_cpga.py` (check 10).

## Skipped items (1.0.0, not in the prototype)

T-M3.5-2 leaves out `toybwr/checks.py` and `toybwr/version.py`. They arrive at M4.3 and M4.4 (SPEC-TECH-001 9.3 item 3). So these tests skip and name that milestone:

- the 9.4 rows `core_data_path`, `data_sha256`, `ToyBWRInputError`, `MODEL_VERSION`/`__version__` and `RELEASED_DATA_SHA256`;
- the `--version` and `--reference` CLI cases of 9.7 and 9.8 check 2;
- the `RELEASED_DATA_SHA256` hash check of 9.2;
- the `ToyBWRInputError` pickle of 9.6;
- `model().data_path` (9.3).

Two places adapt to the same gap:
- 9.8 check 1 builds its three cores from the folder of `toybwr.DATA_PATH`, because `core_data_path` does not exist yet.
- The 9.4 GA-glue row for `model` checks that `toybwr.model` is the submodule `toybwr/model.py`, not a `model()` function. This is finding F-0158.

`tests/test_cpga.py` is on main but is not one of the three files that B-2.3 and SPEC-TECH-001 10.2 name. I ran it too, and it passes unchanged.

## How to reproduce

`python build/prototypes/split/run_callers_check.py <empty scratch folder>`. It needs about one minute on 4 processors and exits 0 when every check holds.
