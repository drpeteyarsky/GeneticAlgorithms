---
id: R-M3.5-9
type: review
author_role: qa-reviewer
milestone: M3
version: 1
status: in-review
owner: team
inputs: [SPEC-TECH-001 v5 (2.1, 9.11, 9.12), SPEC-BEH-001 v4 (B-12.10, B-12.11), F-0158, build/prototypes/split/toybwr/]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, writer]
---

# QA review R-M3.5-9: optimizer-neutral review of `toybwr` in the split prototype (T-M3.5-9)
Verdict: pass with fixes

I checked each row of SPEC-TECH-001 9.11 against `build/prototypes/split/toybwr/`. I did not rely on the Engineer's own review (`optimizer-neutral-review.md`); I compared with it only at the end. No row fails for M3.5. 9.11 says "M3.5 checks this table on the split prototype; M4.10 applies it". So the docstring rows that are not yet applied are M4.10 work, and I list them as carried, not as findings. The one fix is a gap in the record: the Engineer's list of M4.3 items leaves out 1D input to `decode` (F-0174).

**Terms.**
- **Optimizer-neutral:** free of GA-only assumptions. That means no GA words (population, genome, fitness, generation) in new text, no GA state or caches, and no assumption that loadings come in generational batches (B-12.10).
- **Frozen name:** a name that existing GA code already uses. It stays as it is (AC-2, B-2.1). A frozen name is never a finding here.

## How I checked

- I read `toybwr/__init__.py`, `model.py`, `cli.py` and `__main__.py`.
- I searched the package's non-test files for GA terms, in names as well as in strings and comments. The terms: popul*, pop, genome, gene(s), fitness, generation, chromosome, offspring, crossover, mutat*, elit*, individual, harness, GA, SSGA, "random key(s)" and "P".
- I reran `run_neutral_review.py`. Its output equals `neutral-review.log`.
- In a fresh process with `-I`, I checked four things: a batch of one, 1D input to `decode`, the attributes of the submodule `toybwr.model`, and whether `ssga` got imported.

## 9.11, row by row

| 9.11 row | What I found in `toybwr/` | Status |
|---|---|---|
| Module docstring | The `toybwr/model.py` docstring says "vectorised over a batch of loadings (P loadings per call, P = 1 or more)". It describes the encoding as being "for optimizers that search a continuous space", and replaces the wrong fuel-type list with "fresh and burned assemblies". The harness paragraph is in the adapter now. The `toybwr/__init__.py` docstring says the package "imports nothing from any optimizer's code" | met |
| `decode`, `encode`, `reference_keys` | The names are **frozen**. The `decode` docstring still opens with "Random keys (P, n_cand) -> loading patterns", which is v0's text, moved without change. The 9.11 wording ("an encoding of a loading as a real vector …") is M4.10's to apply | carried to M4.10, no finding |
| `evaluate_patterns`, `evaluate_loading`, "P" | The names are neutral. "population" appears nowhere in `toybwr`. P is defined once, in the module docstring. The method docstrings use P without defining it, which 9.11 asks M4.10 to fix | met for M3.5; P in each method docstring is carried to M4.10 |
| Result keys | Unchanged from v0. They are physics and limit quantities | met |
| GA state or caches | There is no `model()` function, no `_MODEL`, no module-level `ToyBWR` instance (I checked `vars(toybwr.model)`), no registry and no problems. Importing opens no data file. The only module-level values are `DATA_PATH` and `__all__`. **F-0158:** `toybwr.model` is the submodule `toybwr/model.py`, not a model. I judge this on the intent (no shared model), and it meets the v5 wording | met |
| Generational batches | The batch-wide stopping test of v0 is still there, as 9.11 records. Measuring it and then removing or documenting it is M3.6/M4 work (2.5, 6.9). For one random loading, the alone and in-batch results differed by up to 2.3e-5 (largest absolute difference over `keff`, `L_efpd`, `pbpr` and `sdm`). This is the expected batch dependence, not a new effect | not in M3.5 |
| Command line | `python -m toybwr`. The description is "Evaluate random-key vectors with the toy model and print one line per pattern". The program name is "python -m toybwr". The frozen table header keeps "pattern". 9.11 accepts this text | met |
| Objective scalars | `toybwr` has none of `_f_cost`, `_f_margin`, `make_problems`, `BWR_PROBLEMS`, `register` or `Problem`. `tests/test_bwr_toy_adapter.py::test_objectives_equal_result_keys_bit_for_bit` proves that BWR-cost is (`shortfall`, `cost`, `cv`) and BWR-margin is (`shortfall`, `pbpr`, `cv`) bit for bit; it passed in my rerun. The user-guide section is M4.8 | met |
| One-loading evaluation | A batch of one through `evaluate_patterns` and through `evaluate_loading` gives all 20 keys, and a repeat is bit-identical (B-1.8). 1D input to `evaluate_patterns` works. **1D input to `decode` fails** (`AxisError: axis 1 is out of bounds`), and so does 1D input to `evaluate_loading`. 9.11 ties both to F-0022 A, which is M4.3 work. The Engineer's gap list names `evaluate_loading` but not `decode` (F-0174). The P = 1 timing is M3.3/M3.6 | met for M3.5; two M4.3 items carried |
| Version identifier | Not in the prototype (`toybwr/version.py` arrives at M4.4) | not in M3.5 |
| Optimizer features | None added: there are no move generators, neighbourhoods, annealer or population tools | met |

## GA-term search, names included

There were no hits for any GA term, in names or in text. What the search did find:
- **"random-key"** in the CLI description and in the `decode` docstring. 9.11 accepts the frozen encoding, and the docstring rewording is M4.10.
- **"pattern"** throughout. It is a frozen term, used in the table header and in `evaluate_patterns`.
- **P** as the batch size. It is a neutral symbol.

The Engineer's scan in `run_neutral_review.py` covers string literals and comments only, with a shorter term list. My search adds names and a few more terms, and finds nothing new.

## Frozen names (listed, not findings)

`ToyBWR`, `decode`, `encode`, `reference_keys`, `evaluate_patterns`, `evaluate_loading`, `kinf_hot`, `kinf_cold`, `rod_fraction`, `haling_shape`, `critical_search`, `state_solve`, `kinf_two_mode`, `build_operator`, `dominance_estimate`, `power_iteration`, `solve_core`, `_albedo_coeff`, every result key of 3.4, the CLI options and the table header "pattern …".

## Carried to later milestones (by 9.11's own plan, no finding)

- **M4.10:** the docstrings of `decode`, `encode` and `reference_keys` take the 9.11 wording, and every method docstring that uses P defines it as "the number of loadings in the batch, 1 or more".
- **M4.3:** 1D input to `decode` and to `evaluate_loading` (F-0022 A), plus `ToyBWRInputError` and `core_data_path`.
- **M4.4:** `MODEL_VERSION`, `__version__`, `--version`, `--reference` and the `model:` line.

## Comparison with the Engineer's review

I agree with its result and with its rows. It has one omission: its gap list leaves out 1D `decode` (F-0174). Its frontmatter cites SPEC-TECH-001 v4. In 9.11, v5 is the same as v4, so this changes nothing.

## Findings raised

- **F-0174** (minor, routed to the Engineer): see `findings/F-0174.md`.
