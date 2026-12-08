---
id: REV-M3.5-NEUTRAL
type: review
author_role: engineer
milestone: M3
version: 1.1
status: in-review
owner: team
inputs: [SPEC-TECH-001 v4 (9.11, 9.12, 2.3), SPEC-BEH-001 v4 (B-12.10, B-12.11), build/prototypes/split/]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, writer]
---

# Optimizer-neutral review of `toybwr` in the split prototype (SPEC-TECH-001 9.11)

**Change note (v1.1, D-0010, F-0174):** I added 1D input to `decode` to the one-loading row and to the M4.3 line of the gap list. Nothing else changed: no code, number or verdict.

**Result: passed for M3.5. There are no gaps against the parts of 9.11 that the prototype must meet.** Two docstring items are left for M4.10, and four items for M4.3 and M4.4. 9.11 itself assigns them there ("M3.5 checks this table on the split prototype; M4.10 applies it"), so I list them below and raise no finding.

The rule I checked against (9.11): new names, docstrings and messages are neutral, and frozen names stay as they are. "Neutral" means no GA words (population, genome, fitness, generation), no GA state or caches, and no assumption of generational batches (B-12.10).

## Every public `toybwr` name the prototype exposes

The evidence is `run_neutral_review.py`, with its output in `neutral-review.log`. It runs in a fresh process with `ssga` blocked.

| Name | Kind | New in M3.5? | Against 9.11 |
|---|---|---|---|
| `ToyBWR` | class, `toybwr.model` | moved (frozen) | Neutral name. Class docstring: "evaluates loading patterns". No GA state; the instance keeps nothing between calls apart from settings the caller changes (`ctl`). OK |
| `ToyBWR` public methods: `decode`, `encode`, `reference_keys`, `kinf_hot`, `kinf_cold`, `rod_fraction`, `haling_shape`, `critical_search`, `state_solve`, `evaluate_patterns`, `evaluate_loading` | methods | moved (frozen) | Names frozen and neutral. **Gap M4.10-a:** the `decode`/`encode`/`reference_keys` docstrings still say "Random keys ... -> loading patterns". 9.11 asks for "an encoding of a loading as a real vector, for optimizers that search a continuous space". **Gap M4.10-b:** method docstrings use "P" without defining it. 9.11 asks for "the number of loadings in the batch, 1 or more". The word "population" appears nowhere in `toybwr` |
| `kinf_two_mode`, `build_operator`, `dominance_estimate`, `power_iteration`, `solve_core` | functions, `toybwr.model` | moved (frozen) | Physics only. OK |
| `DATA_PATH` | str | new value (the model's own file) | Neutral. OK |
| `main` | function, `toybwr.cli` | new | Description: "Evaluate random-key vectors with the toy model and print one line per pattern". Usage: `python -m toybwr`. Neutral; "pattern" is in the frozen table header. OK |
| `toybwr.cli.main(argv=None, *, default_data=None)` | function | new | `default_data` is generic: any caller's adapter can use it. The module docstring says "A caller's adapter", not "GA". OK |
| `model`, `cli` | submodules | new | Module paths only. `toybwr.model` is the submodule, not a cached model (see F-0158) |
| Module docstring of `toybwr/model.py` | text | new | "vectorised over a batch of loadings (P loadings per call, P = 1 or more)". The encoding is described as being for optimizers that search a continuous space, and the wrong fuel-type list of v0 is gone. OK (F-0024's other fixes are for M4) |
| Result keys of `evaluate_patterns` / `evaluate_loading` | dict keys | unchanged | Physics and limit quantities. OK |

## Checks of the other 9.11 rows

| 9.11 row | What I found | Status |
|---|---|---|
| GA terms in new text | The scan of every string literal and comment in `toybwr/*.py` (tests excluded) for population, genome, fitness, generation(s), GA, harness, chromosome, crossover, mutation, elitism and individual(s) finds **0 hits** | OK |
| GA state or caches | `toybwr` has no `_MODEL` and no `model()` function. Importing it opened no data file (an audit hook saw no file opened other than `.py`/`.pyc`). Nothing is registered | OK |
| Objective scalars | `toybwr` has no `_f_cost`, `_f_margin`, `cost_objective`, `margin_objective`, `Problem`, `PROBLEMS` or `BWR_PROBLEMS`. The key mapping equals the GA glue bit for bit (`tests/test_bwr_toy_adapter.py::test_objectives_equal_result_keys_bit_for_bit`; all 42 B0 problem rows in `bit-identity.md`, routes 3 and 4) | OK |
| Generational batches | No change from v0; the batch-wide stopping test is M3.6/M4 work (2.5, 6.9) | not in M3.5 |
| One-loading evaluation | A batch of one through `evaluate_patterns` and `evaluate_loading` gives all 20 keys. A repeat is bit-identical (B-1.8). `evaluate_patterns` accepts 1D input. **Gap M4.3:** 1D input to `evaluate_loading` and to `decode` (F-0022 A) arrives at M4.3. Today `ToyBWR().decode(keys_1d)` raises `AxisError` (v1.1, F-0174) | OK for M3.5 |
| Version identifier | **Gap M4.4:** `MODEL_VERSION`, `__version__`, `--version` and the `model:` line are 1.0.0 items | not in M3.5 |
| Optimizer features | None added | OK |
| Liftable folder (9.12 items 1 to 6) | The `toybwr/tests` suite passes on a copy of `toybwr/` alone in an empty folder, where `ssga` cannot be found (`callers-check.md` row 4). Its data files, tests and B0 copy are inside it, and `python -m toybwr` works there. **Gap M4.3/M4.4:** `ToyBWRInputError` (`toybwr.checks`) and `toybwr.version` do not exist yet | OK for M3.5 |

## Gaps, in one list

1. **M4.10-a:** `decode`, `encode` and `reference_keys` docstrings, to the 9.11 wording. The code moved without change at M3.5, as T-M3.5-2 requires.
2. **M4.10-b:** define P as "the number of loadings in the batch, 1 or more" in the method docstrings.
3. **M4.3:** `ToyBWRInputError`, `core_data_path`, 1D input to `evaluate_loading`, and 1D input to `decode` (9.11 ties it to the same F-0022 A change; added in v1.1, F-0174).
4. **M4.4:** `MODEL_VERSION`, `__version__`, `RELEASED_DATA_SHA256`, `data_sha256`, `--version`, `--reference` and the `model:` line (1.0.0 items of M4).

## Evidence output

```
1. public names of toybwr:
   DATA_PATH            str        
   ToyBWR               type       toybwr.model
   build_operator       function   toybwr.model
   cli                  module     
   dominance_estimate   function   toybwr.model
   kinf_two_mode        function   toybwr.model
   main                 function   toybwr.cli
   model                module     
   power_iteration      function   toybwr.model
   solve_core           function   toybwr.model
   public methods of ToyBWR: critical_search, decode, encode, evaluate_loading, evaluate_patterns, haling_shape, kinf_cold, kinf_hot, reference_keys, rod_fraction, state_solve
   toybwr.cli.main signature: (argv=None, *, default_data=None)
2. files opened while importing toybwr (other than .py/.pyc): none
3. GA terms in string literals and comments of toybwr (non-test modules):
   0 hit(s)
4. batch of one: evaluate_patterns keys 20, repeat bit-identical True; evaluate_loading keys 20, repeat bit-identical True; 1D evaluate_patterns gives L_efpd shape (1,)
5. GA glue or objective names in toybwr (the submodule toybwr.model excepted): none
   GA modules imported: none

```
