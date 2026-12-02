---
id: DOCS-USER-GUIDE
type: docs
author_role: writer
milestone: M4.8
version: 1
status: draft
owner: team
inputs: ["D-0022 (Writer task item 2: T-M4.8-5)", "SPEC-COMP-M4.8-DOCS (v1: sections 2 to 7)", "SPEC-BEH-001 (v5 draft: sections 3 to 17)", "SPEC-TECH-001 (v7.6: 3, 9.5, 9.11, 12, 13)", "DOCS-FRAG-M4.1-health-check (v5)", "DOCS-FRAG-M4.2-coarse-mesh-error (v2)", "DOCS-FRAG-M4.3-errors (v3)", "DOCS-FRAG-M4.4-version (v2)", "DOCS-FRAG-M4.7-provenance-and-rationale (v5: Part 2, Part 5.2)", "DOCS-FRAG-M4.8-batch-dependence (v3)", "DOCS-FRAG-M4.8-UC-001 (v1)", "DOCS-FRAG-M4.10-package (v4)", "DOCS-FRAG-M4.5-hot-worth (v1)", "DOCS-GLOSSARY (v1)", "TEST-RES-DOC-CHECKS (v3)", F-0024, F-0292, F-0294, "docs/bwr-toy/manual/bwr-toy-manual.md (Tables 6 and 7, as of the repository head)"]
visible_to: [team-lead, liaison, architect, planner, engineer, test-engineer, qa-reviewer, writer, researcher, beta-tester, release-manager]
---

> **Draft notes (v1, D-0022, T-M4.8-5). Remove this box before release, together with every PENDING mark once it is cleared.**
>
> - **Structure.** I followed SPEC-COMP-M4.8-DOCS: the user guide is its own file, at the Architect's path. Sections 1 to 13 follow the outline of its section 3; the use-case appendices follow (Appendices A to F), then the glossary appendix (Appendix G). Sections 1 to 12 use no GA words; section 13, "From GA code", and Appendix A step 7 may. The assignment also asked for Tables 6 and 7, the flux-error statement and the batch-dependence statement, which the component note places in the manual. They are here as section 14 ("Interface tables") and section 15 ("Known limits"), written without naming the GA code, so that they can move into the manual unchanged. The manual itself (`docs/bwr-toy/manual/bwr-toy-manual.md`) is not revised by this dispatch; see finding F-0301. The README rows are in `docs/bwr-toy/readme-rows.md`.
> - **Gate.** The assignment says to write this after the T-M4.8-4 proceed. That proceed was not among my inputs. I wrote it now, as a draft, and checked every code example myself (next item). The Test Engineer's run of Appendix A (T-M4.8-3) is still the formal check.
> - **Checked against the running product.** I ran every `python` block of this file, in order, in one session, from the root of an export of the 1.0.0 candidate `b1f1c6f`, and the command lines of sections 1, 8 and 9. Every block ran, and each "You should see" held at 1.0.0, except the numbers marked PENDING below, which change with the final version.
> - **PENDING (value, T-M4.8-7)** marks every number that changes with the final version 2.0.0: the reference loading's row, the 12 hash characters of each identifier, the test counts and run times, the baseline's numpy version and file name, the solve count of the rebinding example, and every number of the batch-dependence statement (from the CALC-012 rerun on 2.0.0). For the record, at 1.0.0 (`b1f1c6f`): reference row `0   700.7       0.0       24    28.80   1.260   2.465 -0.0093  2.193`; identifiers 240 `bwr-toy-1.0.0+data.45cbb63666ac`, 560 `bwr-toy-1.0.0+data.fc2c1902f102`, 764 `bwr-toy-1.0.0+data.4aca1f6e3775`; `python -m pytest toybwr/tests` `382 passed, 2 skipped in 19.76s` on a shared machine.
> - **Pending decision #17.** Section 15.1 gives the 1.0.0 figures of the flux exception. At 0.22 the Liaison relayed flat 1.467 × 10⁻⁴ and warm 2.223 × 10⁻⁴ (F-0300). The section marks both as PENDING (decision #17).
> - **Not changed by the final version, so not marked.** The coarse-mesh error numbers (CALC-006 v4: all-rods-out solves, which the hot blade worth does not enter), the lock tolerances and reproducibility limits, the error messages and the result-key list.
> - **Batch-dependence statement.** F-0144 option C text (its option 1, "document"), from `docs/fragments/M4.8-batch-dependence.md` v3, with its numbers left for T-M4.8-7.

# Toy BWR core model: user guide

This guide shows you how to use the toy BWR core model, the Python package `toybwr`: how to build a model, score loadings, read every result with its unit, record the version, handle errors and check that the model is healthy. Every step has code that runs as written.

The guide is for anyone who drives the model from an optimizer: a GA, simulated annealing or any other search method. Sections 1 to 12 apply to every optimizer. Section 13, "From GA code", is for code that reaches the model through the GA code's module `ssga.bwr_toy`. For the physics, the sources of every input and the research behind them, see the manual, `docs/bwr-toy/manual/bwr-toy-manual.md`.

This guide describes model version **2.0.0**.

**Terms used in this guide.** The glossary (Appendix G) defines every term. These come up on almost every page:

- **Loading:** one arrangement of fuel bundles in the core: which bundle sits in each position.
- **Candidate:** one bundle of the inventory that the model can load. The 240-assembly core has 78 candidates for 60 positions of a quarter core.
- **Batch:** the loadings you pass to the model in one call. **P** is the number of loadings in the batch, 1 or more. Scoring one loading at a time is a normal way of working.
- **Keys:** an encoding of a loading as a real vector, one number from 0 to 1 per candidate, for optimizers that search a continuous space. The model's decoder turns keys into loadings.
- **Repository root:** the top folder of the repository, the one that holds `toybwr/`. Run every command in this guide from there.

# 1. Quick start

1. Open a terminal in the repository root and install the required packages:

   ```
   python -m pip install -r requirements.txt
   ```

2. Evaluate the reference loading from the command line:

   ```
   python -m toybwr --reference
   ```

   You should see one line `model: <identifier>` on the error stream, then a table with a header and one row on standard output, for example:

   ```
   pattern  L_EFPD  shortfall  n_fresh  cost_M$  PBPR    RPFmax   SDM     cv
         0   <row>
   ```

   **PENDING (value, T-M4.8-7):** the 2.0.0 row.

3. Evaluate the same loading in Python:

   ```python
   import toybwr

   m = toybwr.ToyBWR()                              # the 240-assembly core
   r = m.evaluate_patterns(m.reference_pattern)     # one loading: a batch of one
   print(r["L_efpd"], r["shortfall"], r["pbpr"], r["sdm"], r["cv"])
   print(r["model_version"])
   ```

   You should see the same numbers as the table of step 2, each as an array of one value, and the identifier.

4. Check the diagnostics:

   ```python
   print(r["n_solve_unconverged"], r["search_converged"].all())
   ```

   You should see `[0] True`.

   After each evaluation, check the two diagnostic keys: `n_solve_unconverged` should be 0 and `search_converged` should be all `True` for every loading. If not, that loading's numbers rest on a solve or rod search that did not converge (see "Diagnostic keys", section 5.2).

5. Run the model's own tests:

   ```
   python -m pytest toybwr/tests
   ```

   You should see a last line with only passed and skipped tests, and no failures or errors.

**If Python says `No module named toybwr`,** you are not in the repository root. Change to it and run again. **If it says `No module named numpy` or `No module named pytest`,** do step 1 first (section 9, "Before you start", shows the full messages).

# 2. Build a model

**What you need.** Python 3, numpy and scipy (step 1 of the quick start installs them). Start Python in the repository root.

1. Import the package and build a model:

   ```python
   import toybwr
   m = toybwr.ToyBWR()
   ```

   or

   ```python
   from toybwr import ToyBWR
   m = ToyBWR()
   ```

With no argument, `ToyBWR()` uses the 240-assembly data file, `toybwr/data/bwr_toy_data.json`. Its path is `toybwr.DATA_PATH`. To use another core, pass the path of its data file (section 4):

```python
m560 = ToyBWR("toybwr/data/bwr_toy_data_560.json")
```

What importing and building do:

- `import toybwr` builds no model and opens no data file. A model is built only when you call `ToyBWR(...)`.
- Building a model reads and checks the data file once. A bad file stops with a message (section 7.3).
- The model keeps no state between your calls. Two calls with the same loadings give the same numbers.
- Importing `toybwr`, building a model, evaluating loadings and running `python -m toybwr` load no other code from the repository.

**The data folders.**

| Folder | What it holds | Can you edit it? |
|---|---|---|
| `toybwr/data/` | The three released data files: `bwr_toy_data.json` (240 assemblies), `bwr_toy_data_560.json` (560) and `bwr_toy_data_764.json` (764). | No. These are the released files. To try other values, copy a file under a new name, outside this folder, and pass its path to `ToyBWR(...)` or to `--data`. |
| `toybwr/tests/data/` | The stored outputs and loadings that the model's tests compare against (the regression baseline and test sets). | No. The tests fail if these files change. |

Each data file names its own content in the model's version identifier, so a result tells you which file produced it (section 6).

**Useful attributes of a built model.**

| Attribute | What it holds |
|---|---|
| `m.n_pos`, `m.n_cand` | Number of core positions (quarter core) and of candidates: 60 and 78 (240 assemblies), 140 and 182 (560), 191 and 247 (764). |
| `m.reference_pattern` | The data file's reference loading: one candidate id per position, or `None` if the file has none. |
| `m.cand_type`, `m.cand_E0`, `m.cand_fresh` | For each candidate: fuel-type index, beginning-of-cycle exposure (GWd/t), and `True` if it is fresh. |
| `m.types` | Fuel-type names; the index in this list is the fuel-type index. |
| `m.nodes`, `m.mask` | The row and column of each position in the quarter core, and the map of fuel positions (section 10). |
| `m.version`, `m.data_is_released`, `m.data_path` | The version identifier, whether the data file is a released one, and its absolute path (section 6). |

# 3. Evaluate loadings

You can give the model loadings in three forms. Each call returns the same set of results (section 5), with one entry per loading, in the order you passed them.

## 3.1 By keys

`m.decode(keys)` turns a (P × number of candidates) array of keys into a (P × number of positions) array of loadings. Each value is a candidate id. Then evaluate them with `evaluate_patterns`:

```python
import numpy as np
import toybwr

m = toybwr.ToyBWR()
keys = np.random.default_rng(1).random((4, m.n_cand))   # 4 loadings
r = m.evaluate_patterns(m.decode(keys))
print(r["L_efpd"].shape)
```

You should see `(4,)`.

`decode` sorts the keys: it gives valid loadings for any finite keys, including keys a little outside 0 to 1. `m.encode(pattern)` goes the other way, and `m.reference_keys()` gives keys that decode to the reference loading.

## 3.2 By candidate ids

If your optimizer works on loadings directly, skip the keys and pass candidate ids, one per position, to `evaluate_patterns`. Each candidate may appear at most once in a loading:

```python
pat = m.decode(keys)            # any (P, n_pos) array of candidate ids
r = m.evaluate_patterns(pat)
```

## 3.3 By fuel type and exposure

`evaluate_loading(t, E0, fresh=None, cost=None, n_fresh=None)` takes, for each position, a fuel-type index `t` and a beginning-of-cycle exposure `E0` in GWd/t, each a (P × number of positions) array. Use it when your loadings are not drawn from the inventory, for example in a study over several cycles.

```python
pat = m.decode(keys)
t = m.cand_type[pat]       # fuel-type index per position
E0 = m.cand_E0[pat]        # exposure per position, GWd/t
fresh = m.cand_fresh[pat]  # True where the bundle is fresh
r = m.evaluate_loading(t, E0, fresh=fresh)
print(r["cost"], r["n_fresh"])
```

You should see the fresh-fuel cost (M$) and the number of fresh bundles of each of the 4 loadings, the same as `evaluate_patterns(pat)` gives.

**Warning.** Without `fresh` (or your own `cost` and `n_fresh`), the model does not know which bundles are fresh, so the fresh-fuel cost and the fresh-bundle count are zero. Pass `fresh` whenever you score on cost.

Exposures above 70 GWd/t, carried from earlier cycles, are allowed as long as k-inf stays above 0. Repeated fuel types and exposures across positions are allowed.

## 3.4 One loading at a time

You can pass a single loading as a one-dimensional array where the model expects a batch. The model treats it as a **batch of one**: a batch with P = 1.

| Function | One loading as | Result |
|---|---|---|
| `decode(keys)` | `keys` with one value per candidate | a (1, number of positions) array |
| `evaluate_patterns(pat)` | `pat` with one id per position | the full result set with P = 1 |
| `evaluate_loading(t, E0, fresh, cost, n_fresh)` | `t`, `E0` and `fresh` with one value per position; `cost` and `n_fresh` as single numbers | the full result set with P = 1 |

Results always keep the batch axis. For example, `r["L_efpd"]` has shape (1,), not a single number, and `r["rpf_states"]` has shape (1, S + 1, number of positions). So code written for batches works unchanged.

Use one form per call: `t` and `E0` must both be one-dimensional or both two-dimensional. A one-dimensional array of the wrong length stops with the shape message of section 7.4, which gives the expected length.

**Batch or one at a time?** Both are normal. Scoring many loadings per call is faster per loading. A loading's power-shape results can differ very slightly between the two ways, and between batches (the batch effect, section 15.2).

# 4. Switch core size

The model comes with three cores: 240 assemblies (the primary core), 560 and 764. Build the model from the data file of the core you want.

## 4.1 Get a data file by core size

`core_data_path(n)` gives the absolute path of the released data file for a core of n assemblies:

```python
import toybwr
path = toybwr.core_data_path(560)
m = toybwr.ToyBWR(path)
```

n must be 240, 560 or 764. Any other value, including `560.0` or `True`, raises `ToyBWRInputError` with a message that lists 240, 560 and 764.

For example, `toybwr.core_data_path(300)` gives:

```
ToyBWRInputError: core_data_path(n_assemblies): n_assemblies must be 240, 560 or 764; got 300
```

## 4.2 The data files

| Core | File in `toybwr/data/` | Candidates (`n_cand`) | Positions (`n_pos`) |
|---|---|---|---|
| 240 assemblies | `bwr_toy_data.json` | 78 | 60 |
| 560 assemblies | `bwr_toy_data_560.json` | 182 | 140 |
| 764 assemblies | `bwr_toy_data_764.json` | 247 | 191 |

GA code can also use the same files under `ssga/data/` (section 13.3).

On the command line, pick the core with `--data`:

```
python -m toybwr --reference --data toybwr/data/bwr_toy_data_560.json
```

## 4.3 Size your keys and loadings for the core

After you switch, the model expects keys with one value per candidate of that core, and loadings with one value per position, and it returns results sized for that core. Use `m.n_cand` and `m.n_pos` rather than fixed numbers:

```python
m764 = toybwr.ToyBWR(toybwr.core_data_path(764))
keys764 = np.random.default_rng(0).random((2, m764.n_cand))   # (2, 247)
r764 = m764.evaluate_patterns(m764.decode(keys764))
print(r764["rpf_states"].shape)
```

You should see `(2, 8, 191)`.

If you pass keys or loadings sized for another core, the model stops with a message that names the data file, the shape it expected and the shape it received:

```python
try:
    m764.decode(keys)          # keys made for the 240-assembly core
except toybwr.ToyBWRInputError as e:
    print(e)
```

You should see `ToyBWR.decode(keys) [bwr_toy_data_764.json]: keys must have shape (P, 247); got (4, 78)`.

# 5. Read the results

`evaluate_patterns` and `evaluate_loading` return a dictionary. Each key is one result. Table 7 lists every key, with its shape and unit. In the shapes, P is the number of loadings in the call, `n_pos` the number of core positions (60, 140 or 191), and S + 1 the number of depletion states: the beginning of the cycle and each of S depletion steps. S is 7 in every released data file, so S + 1 = 8.

## 5.1 Table 7: result keys

| Key | Type and shape | Unit | Meaning |
|---|---|---|---|
| `keff` | float (P, S+1) | — | Hot all-rods-out k-eff at each state. |
| `keff_rod` | float (P, S+1) | — | Hot rodded k-eff at each state; about 1 (`k_crit`, within the search tolerance) where rods are needed. |
| `rod_x` | float (P, S+1) | — | Rod-search parameter at each state. |
| `L_efpd` | float (P,) | EFPD | Cycle length. |
| `shortfall` | float (P,) | EFPD | Cycle-length shortfall below the 620 EFPD target: max(0, 620 − `L_efpd`). |
| `pbpr` | float (P,) | ratio | Peak bundle power ratio: peak bundle power over the counted states, divided by the 9.0 MWt limit. The limit is 1. |
| `rpf_max` | float (P,) | relative | Peak rodded relative power over the counted states (1 is an average bundle). |
| `sdm` | float (P,) | Δk | Cold shutdown margin with the highest-worth rod stuck out. The limit is 0.01 Δk. |
| `R` | float (P,) | Δk | Reactivity rise over the counted states, used in the SDM. |
| `k_stuck` | float (P,) | — | Cold stuck-rod k-eff, used in the SDM. |
| `cost` | float (P,) | M$ | Fresh-fuel cost (million US dollars). |
| `n_fresh` | int (P,) | count | Number of fresh bundles loaded. |
| `violations` | float (P, 2) | ratio | Normalised violations: [bundle power, SDM]. Each is 0 when its limit is met. |
| `cv` | float (P,) | ratio | Sum of the two violations. 0 means feasible. |
| `p_haling` | float (P, n_pos), or `None` when rods are not ranked by the Haling target | relative | Haling target power shape, mean 1. |
| `rpf_boc` | float (P, n_pos) | relative | All-rods-out relative power at the beginning of the cycle, mean 1. |
| `rpf_states` | float (P, S+1, n_pos) | relative | Rodded relative power at each state, mean 1. |
| `n_lim` | int (one value for the call) | count | Number of states that count toward `pbpr`, `rpf_max` and `R`. |
| `E_states` | float (P, S+1, n_pos) | GWd/t | Exposure of each bundle at each state. |
| `E_target` | float (P, n_pos) | GWd/t | Exposure of each bundle at the target cycle exposure. |
| `n_solve_unconverged` | int (P,) | count | Eigenvalue solves of this evaluation that stopped at the iteration cap before converging (section 5.2). 0 expected. |
| `search_converged` | bool (P, S+1) | — | Whether the rod search ended within its tolerance at each state (section 5.2). All `True` expected. |
| `model_version` | str (one value for the call) | — | Version identifier of the model and data that produced the results (section 6). |

"Relative" means divided by the core-average bundle power, so 1.0 is an average bundle. "—" means dimensionless. Per-position arrays are in the order of `m.nodes` (section 10).

**Which states count.** A cycle runs over S + 1 states, but the thermal limit and the reactivity rise count only the states up to and including the first one at or past the target exposure. `r["n_lim"]` gives that number, for the whole call. So `pbpr` and `rpf_max` are the peak over states 0 to `n_lim` − 1 of `rpf_states`, and `R` is the rise over the same states. The cycle length uses every state.

**Scoring results.** The results you need for scoring are, per loading: `L_efpd` and `shortfall` (EFPD), `pbpr` (the limit is 1), `sdm` (Δk), `cost` (M$), `n_fresh`, the two normalised violations in `violations` (bundle power, then SDM) and their sum `cv`. A loading with `cv` = 0 is feasible: it meets both limits.

## 5.2 Diagnostic keys

Each result set has two keys that tell you whether the model's solves converged for each loading. They are additions: no other result changes because of them.

**Terms used in this section**

- **Eigenvalue solve:** one calculation of k-eff and the flux shape for a loading at one depletion state. One evaluation makes many of them.
- **Iteration cap:** the largest number of iterations one solve may make: 5000.
- **Unconverged solve:** a solve that reached the iteration cap while its own result was still changing by more than its tolerance.
- **Rod search:** the search for the control-rod insertion that makes k-eff equal the critical value `k_crit`, at each depletion state.

| Key | Type and shape | Meaning |
|---|---|---|
| `n_solve_unconverged` | integer array, (P,) | For each loading, how many of its eigenvalue solves in this evaluation stopped at the iteration cap before converging. It counts every solve of the evaluation, hot and cold. 0 means every solve converged. |
| `search_converged` | true/false array, (P, S + 1) | For each loading and each depletion state (the same S + 1 states as `rpf_states`), whether the rod search ended within its tolerance of `k_crit`. A loading that needs no rods at a state counts as `True`. If rod control is switched off, every entry is `True`. |

P is the number of loadings in the call.

**What the values mean.** A loading with `n_solve_unconverged` above 0, or any `False` in its row of `search_converged`, has numbers that rest on a solve or a rod search that did not converge. Treat those numbers with care: they may not be as accurate as the numbers of other loadings.

`search_converged` covers the main rod search of each state. The extra search that the model runs to predict the next state is not in it, but the solves of that search are counted in `n_solve_unconverged`.

# 6. Record the version

Every result the model gives you carries a version identifier. Use it to make sure you compare only results from the same model and the same data.

**Terms used in this section**

- **Model version:** the version number of the model's code and physics, for example `2.0.0`. It follows semantic versioning: MAJOR.MINOR.PATCH.
- **Version identifier:** a short text string that names the model version and the content of the data file that produced a result. If the data file changes, even by one value, the identifier changes.
- **Data hash:** a fingerprint of a data file's content. The model computes it with SHA-256, a standard hash function, from the numbers and settings in the file. It leaves out the file's `about` text, so editing only that description does not change the hash.
- **Released data file:** a data file whose content is exactly that of one of the three data files shipped with this model version, whatever its name or folder.

## 6.1 How to read an identifier

An identifier has this form:

```
bwr-toy-<model version>+data.<first 12 characters of the data hash>[.local][.modified]
```

For example, the 240-assembly data file of version 2.0.0 gives `bwr-toy-2.0.0+data.<12 hex>`. **PENDING (value, T-M4.8-7):** the 12 characters for each core.

| Part | What it tells you |
|---|---|
| `bwr-toy-` | The model. It is the same whichever way you import the model. |
| `2.0.0` | The model version. |
| `+data.` and 12 characters | Which data content was loaded. Two files with the same content give the same 12 characters. |
| `.local` (optional) | The data file is not a released one: you loaded your own file, or a released file that someone has changed. |
| `.modified` (optional) | The control or limit settings of the model were changed in Python after it was built. This part appears only in results, not in `model.version` (see 6.4). |

Results with different identifiers come from different models or different data. Do not mix them in one comparison.

## 6.2 Where you can read it

| Where | How | What you get |
|---|---|---|
| The package | `toybwr.MODEL_VERSION` | The model version alone, for example `"2.0.0"`. `toybwr.__version__` is the same object. |
| A built model | `m.version` | The full identifier for the data file `m` was built from. |
| A result | `result["model_version"]` | The full identifier, plus `.modified` if the settings were changed (6.4). There is one value per call, not one per loading. |
| The command line | `python -m toybwr --version` | The full identifier for the default 240-assembly data file, on standard output. |
| The command line, another data file | `python -m toybwr --version --data PATH` | The full identifier for the data file at PATH. |

A built model also gives you:

- `m.data_is_released`: `True` if the data file you loaded is a released one, `False` if not (then `m.version` ends with `.local`).
- `m.data_sha256`: the full data hash, 64 hexadecimal characters, computed when the model was built.
- `m.data_path`: the absolute path of the data file the model was built from.

The package also gives you `toybwr.RELEASED_DATA_SHA256`, the data hashes of the three released data files, keyed by file name, and `toybwr.data_sha256(data)`, which computes the data hash of a loaded data dictionary.

## 6.3 Read the identifier from the command line

1. From the repository root, run:

   ```
   python -m toybwr --version
   ```

2. Check the output. You should see one line, the identifier, for example `bwr-toy-2.0.0+data.<12 hex>`. The command exits with code 0 and evaluates nothing. Any other option except `--data` is ignored.

If the data file cannot be loaded, the command prints one line that starts with `error:` and exits with code 2, as for any other run.

Every table run also prints the identifier, on the error stream, in a line that starts with `model:`:

```
model: bwr-toy-2.0.0+data.<12 hex>
```

The table on standard output is unchanged, so a script that reads the table does not see this line. If you redirect only standard output to a file, the identifier is not in that file. Save it separately, for example with `python -m toybwr --version`.

## 6.4 When the identifier changes

- **A new model version.** `MODEL_VERSION` changes, so every identifier changes.
- **A changed data file.** If any number or setting in a data file changes, its data hash changes, so the 12 characters change. If the file is no longer a released one, the identifier also ends with `.local`. This holds whether you change a released file or make your own copy. If a released file in the repository is changed, the test suite also fails and names the file (see section 9, "A released data file was changed").
- **Settings changed in Python.** If you change `m.ctl` (the control settings) or `m.lim` (the limit settings) of a built model, each result from that model gets `.modified` at the end of `result["model_version"]`. `m.version` does not change, because it describes the model as built. Changes to other attributes, such as the fuel tables, are **not** detected. If you change those, do not rely on the identifier to show it.

Moving or renaming a data file does not change its identifier. The model recognises a released file by its content, not by its name or folder.

## 6.5 Save the identifier with every result

When you save results, save the identifier with them:

- Save `result["model_version"]` with each saved result. It is always correct, including when settings were changed.
- Or, if you never change `m.ctl` or `m.lim`, save `m.version` once per run.

Later, before you compare saved results, check that they carry the same identifier. If they do not, compare them only after rerunning them on the same model version and data.

GA scripts in this repository save the identifier for you, and `benchmarks/analyze.py` refuses to mix results from different identifiers unless you tell it to (sections 13.7 and 13.8).

# 7. Handle errors

When you give the model a bad input, it stops the call and raises an error with one message. The message says where the problem is, what is wrong, what it received and what is allowed. The model checks its inputs before it computes anything, so a bad call never returns partial or wrong numbers.

**Terms used in this section**

- **Exception:** Python's way of stopping a call with an error. Each exception has a class (its kind) and a message.
- **`ToyBWRInputError`:** the class of every input error the model raises. It is a kind of `ValueError`, so code that catches `ValueError` also catches it.
- **Load-time check:** a check that runs once, when you build a model from a data file.
- **Evaluation-time check:** a check that runs each time you call a checked function, such as `decode` or `evaluate_patterns`.
- **Context:** the first part of a message, before the colon. It names the data file and key, or the function and argument, where the problem is.

## 7.1 The two kinds of error

| Error | When | What to do |
|---|---|---|
| `OSError` (Python's own, for example `FileNotFoundError`) | The data file is missing or cannot be read. The message names the path. | Check the path. Paths are relative to the folder you run from; run from the repository root. |
| `ToyBWRInputError` | Any other bad input: a data file or an argument. | Read the message, fix the input it names, and run again. |

To catch the model's errors in your own code (here `my_core.json` stands for your own data file):

```python
from toybwr import ToyBWR, ToyBWRInputError

try:
    m = ToyBWR("my_core.json")
except OSError as e:
    print("cannot read the data file:", e)
except ToyBWRInputError as e:
    print("bad data file:", e)
```

## 7.2 How to read a message

Most messages have this form:

```
<context>: <what> must be <rule>; got <value or shape>
```

For a data file, the context is the file's name and the key, for example `bwr_toy_data_560.json: diffusion.hot.albedo`. For a function call, it is the function and argument, followed by the data file's name in brackets, for example `ToyBWR.decode(keys) [bwr_toy_data.json]`. The file name has no folder, so a message reads the same for a file in either data folder.

## 7.3 Data file errors (when you build a model)

These come from `ToyBWR(path)`. The model checks the file once, in this order: it opens, it is valid JSON, its sections and keys are there, and each value is of the right kind and range. It stops at the first problem.

| Problem | Example message | What to do |
|---|---|---|
| Missing or unreadable file | `FileNotFoundError: [Errno 2] No such file or directory: 'my_core.json'` | Check the path (7.1). |
| Not valid JSON | `bwr_toy_data.json: not valid JSON at line 12 column 5 (Expecting ',' delimiter)` | Open the file at the line and column given and fix the syntax, often a missing comma or bracket. |
| Missing section | `bwr_toy_data.json: missing section 'cycle'` | Add the section. The sections are `geometry`, `diffusion`, `fuel_types`, `cycle`, `limits`, `control` and `inventory`. Other sections are allowed and ignored. |
| Missing key | `bwr_toy_data.json: missing key 'cycle.k_target'` | Add the key. Compare with a released data file. |
| Wrong kind of value | `bwr_toy_data.json: cycle.n_steps must be an integer >= 1; got 0` | Numbers must be numbers (not `true` or `false`), finite, and whole where the key is a count. |
| Geometry | `bwr_toy_data.json: geometry.quarter_row_lengths must give an outline symmetric about the diagonal (octant symmetry)` | The quarter-core outline must be the same when mirrored about its diagonal. Row lengths must be at least 1 and must not increase. |
| Diffusion values | `bwr_toy_data_560.json: diffusion.hot.albedo must be in [0, 1]; got 1.2` | D and Σa must be above 0; the albedo must be from 0 to 1. |
| Fuel types | `bwr_toy_data.json: fuel_types.B.b must be a finite number >= 0; got -0.01` | See the rules below this table. |
| Cycle values | `bwr_toy_data.json: cycle.dE_step_GWd_t must be > 0; got 0` | Every cycle value must be above 0; `n_steps` must be a whole number, 1 or more. |
| Limits | `bwr_toy_data.json: limits.SDM_min must be > 0; got 0` | `bundle_power_limit_MWt` and `SDM_min` must be above 0; `rod_worth_dk_inf` must be 0 or more; every limit must be a finite number. |
| Control settings | `bwr_toy_data.json: control.ceiling_width must be > 0 in ceiling mode; got 0` | See the rules below this table. |
| Inventory | `bwr_toy_data.json: inventory[17].type 'C' is not a defined fuel type (defined: A, B)` | Each bundle's `type` must be a fuel type defined in `fuel_types`; `batch` a non-empty text; `exposure` from 0 to 70 GWd/t; `id` equal to its place in the list, counting from 0. |

Some checks keep the wording they had in earlier versions, without the file name in front:

- Fuel types: `fuel-type field 'k0' must be finite numbers` and `fuel types need k0 > 0, k_peak > 0 and E_bo >= 0`. Each fuel type also needs `b` of 0 or more, finite `cold_swing0` and `cold_swing_slope`, `cost_Musd` of 0 or more, and, if present, a text `label`.
- Limits: `limit 'SDM_min' must be a finite number, got nan`.
- Control settings:
  - `control mode must be 'sequence' or 'ceiling'`
  - `control rank_by must be 'haling', 'kinf' or 'power'`
  - `control needs an integer max_iter >= 1 and booleans enabled and pc`
  - `control field 'k_crit' must be a finite number >= 0`, and the same text for `search_tol_dk` and `x_guess`
- Inventory: `candidate exposures must lie in 0-70 GWd/t`.
- Three checks run after the model has worked out the core layout:
  - there must be at least as many candidate bundles as core positions: `inventory has 59 candidates, fewer than the 60 core positions`;
  - the reference loading, if the file has one, must list one different candidate for each position: `reference_pattern must list n_pos distinct candidate ids, one per position`;
  - k-inf must stay above 0 over a cycle: `k-inf curves go non-positive within the exposure range of a cycle`.

## 7.4 Argument errors (when you call a function)

These come from the model's public functions. The checks run on every call, before any physics.

| Function and problem | Example message | What to do |
|---|---|---|
| `decode(keys)`: wrong shape, or values that are not finite numbers | `ToyBWR.decode(keys) [bwr_toy_data.json]: keys must have shape (P, 78); got (5, 247)` | Give one row of keys per loading, with one value per candidate of the loaded core: 78 for 240 assemblies, 182 for 560, 247 for 764. Here the keys were made for the 764-assembly core. |
| `encode(pattern)`: a candidate used twice, out of range, or the wrong shape | `ToyBWR.encode(pattern) [bwr_toy_data.json]: candidate 12 appears twice` | Give one candidate id per core position, each from 0 to (number of candidates − 1), with no repeats. |
| `evaluate_patterns(pat)`: a candidate loaded twice | `ToyBWR.evaluate_patterns(pat) [bwr_toy_data.json]: loading 3 loads candidate 41 at positions 7 and 22` | Each loading must use each candidate at most once. Loadings and positions are counted from 0. The same function also checks the shape, that the ids are whole numbers and that each is in range. |
| `evaluate_loading(t, ...)`: a fuel-type index that is not allowed | `ToyBWR.evaluate_loading(t) [bwr_toy_data.json]: fuel-type index must be 0..1 (A, B); got -1 at loading 0, position 5` | Use whole numbers from 0 to (number of fuel types − 1). A negative index is an error. A float array of whole numbers is accepted. |
| `evaluate_loading(E0)`: an exposure that is negative, not finite, or so large that k-inf is not above 0 | `ToyBWR.evaluate_loading(E0) [bwr_toy_data.json]: exposure 15000 GWd/t at loading 2, position 0 gives non-positive k-inf for type A; exposures are in GWd/t (was MWd/t passed?)` | Give exposures in GWd/t. The hint about MWd/t appears when the value is above 1000: divide by 1000. |
| `evaluate_loading(fresh, cost, n_fresh)`: wrong shape or not finite | `ToyBWR.evaluate_loading(fresh) [bwr_toy_data.json]: fresh must have shape (4, 60); got (60,)` | `fresh` must have the same shape as `t`; `cost` and `n_fresh` one value per loading. |
| No loadings at all (an empty batch) | `ToyBWR.evaluate_patterns(pat) [bwr_toy_data.json]: at least one loading is needed; got shape (0, 60)` | Pass at least one loading. Each function gives its own context. The last number is the number of core positions (60 for 240 assemblies), or, for `decode`, the number of candidates (78 for 240 assemblies). |
| `reference_keys()` when the data file has no reference loading | `the data file has no reference_pattern` | Use a data file with a `reference_pattern`, or make your own keys. |
| `solve_core(kinf_map, params, tol)`: a bad map | `solve_core(kinf_map): map 2 has NaN at fuel position (3, 4) of map 0` | The map must be 2D or 3D, with k-inf above 0 at every fuel position, NaN only outside the core, the same NaN layout in every map, and no infinities; `tol` must be above 0. |
| `power_iteration(...)`: sizes that do not match | `power_iteration(kinf): last dimension must be 60 to match Ainv; got 140` | Give k-inf with one value per node of the operator, finite and above 0. |
| `build_operator(mask, params)`: a bad setting | `build_operator(params): symmetry must be 'quarter' or 'none'; got 'half'` | `D`, `sigma_a` and `h` must be above 0, `albedo` from 0 to 1, and `mask` must mark at least one node. |

Keys and loadings sized for another core give the same shape message, with the shape the loaded core expects and the shape you passed. The data file's name in the message tells you which core is loaded.

**Inputs that are allowed.** These are not errors and keep working:

- keys a little outside 0 to 1 in Python calls (`decode` only sorts them);
- exposures above 70 GWd/t carried from earlier cycles, in `evaluate_loading`, as long as k-inf stays above 0;
- the same fuel type and exposure repeated at many positions, for example many fresh bundles at 0.0 GWd/t.

## 7.5 Command-line errors

`python -m toybwr` prints errors as one line on the error stream and exits with code 2. On success it exits with code 0. The line has this form:

```
error: <error class>: <message>
```

| Problem | What you see | What to do |
|---|---|---|
| Missing data file | `error: FileNotFoundError: [Errno 2] No such file or directory: 'nosuch.json'` | Check the path after `--data`. It is printed as you typed it. |
| Missing key file | `error: FileNotFoundError: nosuch.csv not found.` | Check the path after `--keys`. |
| A bad data file | `error: ToyBWRInputError: ` followed by one of the messages of 7.3, for example `error: ToyBWRInputError: bad_nsteps.json: cycle.n_steps must be an integer >= 1; got 0` | Fix the data file as in 7.3. |
| A bad key file | `error: ToyBWRInputError: ` followed by a message about the shape, a value that is not finite, or a value outside [0, 1] | Each row needs one value per candidate, each from 0 to 1. The messages are `each key row needs 78 values; got shape (2, 77)` (the number is the number of candidates of the loaded core; the shape is that of your file) and `keys must be finite numbers in [0, 1]` (for a value that is not a finite number and for a value outside [0, 1]). |
| A negative `--random` | `error: ToyBWRInputError: --random must not be negative` | Give 0 or more. `--random 0` gives 5 loadings, as before. |
| `--reference` with a data file that has no reference loading | `error: ToyBWRInputError: my_core.json has no reference_pattern` | Use `--keys` or `--random` instead. |
| `--reference` together with `--keys` or `--random`, or an unknown option | the command line's own usage message and `python -m toybwr: error: ...` | Use one of `--reference`, `--keys` and `--random` at a time. |

`--version` reports a data file that cannot be loaded in the same way.

## 7.6 Functions without input checks

These functions do not check their inputs, because the model calls them many times in every evaluation and a check there would slow every evaluation down. Their docstrings say "no input checks; called on the hot path".

`kinf_two_mode`, `dominance_estimate`, `ToyBWR.kinf_hot`, `ToyBWR.kinf_cold`, `rod_fraction`, `haling_shape`, `critical_search`, `state_solve`, `_cycle_length` and `_exposure_at_target`.

If you call one of them yourself, give it valid inputs. A bad input there can raise a numpy error, or return numbers without meaning, instead of a clear message.

The model also does not check:

- control settings you change in `m.ctl` after the model is built (the version identifier in each result shows the change; see section 6.4);
- results that become unphysical during depletion. A check there would stop a whole batch because of one extreme loading.

# 8. Run from the command line

`python -m toybwr` is the model's own command line. It prints a table on standard output: pattern number, cycle length (EFPD), shortfall (EFPD), number of fresh bundles, fresh cost (M$), peak bundle power ratio, peak relative power, SDM (Δk) and constraint violation. It prints the version identifier on the error stream, in one line of the form `model: <identifier>`, so the table on standard output stays clean.

| Command | What it does |
|---|---|
| `python -m toybwr --reference` | Evaluates the data file's reference loading. |
| `python -m toybwr --random N --seed S` | Evaluates N random loadings, from random-key vectors made with seed S (default 0). `--random 0`, or no option at all, gives 5 loadings. |
| `python -m toybwr --keys FILE.csv` | Evaluates the loadings whose keys are in FILE.csv: one loading per row, one comma-separated value per candidate, each in [0, 1]. |
| `python -m toybwr --version` | Prints the version identifier and stops. |
| add `--data PATH` | Uses the data file at PATH instead of `toybwr/data/bwr_toy_data.json`. |

Use only one of `--reference`, `--keys` and `--random` at a time.

For example:

1. Run:

   ```
   python -m toybwr --random 5 --seed 0
   ```

2. Check the output. You should see a header and five rows, numbered 0 to 4, on standard output, and one line `model: <identifier>` on the error stream. The command exits with code 0.

To make a key file from Python, for example two random loadings of the 240-assembly core:

```python
np.savetxt("keys.csv", np.random.default_rng(1).random((2, 78)), delimiter=",")
```

Then run `python -m toybwr --keys keys.csv`.

**Exit codes.** 0 on success. 2 for a bad input: the command prints one line on the error stream that starts with `error:`, names the file and says what is wrong, and prints nothing on standard output. Section 7.5 lists each message.

**Read the table in a script.** The table on standard output has a fixed form: the header above, then one line per loading. The `model:` line is on the error stream, so redirecting standard output to a file gives the table only. Save the identifier separately (section 6.3).

# 9. Check the model is healthy

Before you compare optimizers, or compare new results with old ones, check that the model you are running is the released model and gives the released numbers. This section shows you how to run the test suite and how to read the messages of the regression lock.

**Terms used in this section**

- **Test suite:** the set of automatic tests that comes with the repository. You run it with `pytest`.
- **Regression baseline:** the stored outputs of one model version for a fixed set of loadings. Later runs are compared with it.
- **Regression lock:** the test that evaluates every stored loading again and compares each output with the regression baseline. It fails if any output differs by more than its tolerance.
- **Lock tolerance:** the largest difference the lock accepts for one output. It is much tighter than the model's reproducibility limits.
- **Reproducibility limit:** the largest difference the model allows between two installations for one output (the limits in the table below).
- **Version identifier:** a short text string that names the model version and the data file that produced a result. If the data file changes, even by one value, the identifier changes.

## Before you start

1. Open a terminal in the repository root (the folder that contains `tests/`, `toybwr/` and `ssga/`). Run every command in this section from there.
2. Install the required packages:

   ```
   python -m pip install -r requirements.txt
   ```

   The file installs numpy, scipy, matplotlib and pytest. The model itself needs only Python 3, numpy and scipy.

**If you skip step 2**, the suite does not start, and you see Python's or pytest's own messages:

- Without pytest:

  ```
  <python path>: No module named pytest
  ```

- With pytest but without numpy, pytest stops while it collects the tests. For each test file it prints:

  ```
  ImportError while importing test module '<path>/tests/<file>.py'.
  ...
  E   ModuleNotFoundError: No module named 'numpy'
  ```

  The run ends with `Interrupted: N errors during collection`.

In either case, do step 2 and run the suite again.

## Run the whole test suite

1. Run:

   ```
   python -m pytest tests
   ```

2. Wait for it to finish. It runs both the GA code's tests and the model's own tests. It should take no more than five minutes on one processor core of a laptop.
3. Read the last line. If every test passed, it shows only passed and skipped tests, for example `N passed, M skipped in T s`, and no failures or errors. Your model is healthy and you can start your comparison. **PENDING (value, T-M4.8-7):** N, M and T for version 2.0.0.

If any test fails, `pytest` prints the name of each failed test and its message above the last line. See [Read the lock messages](#read-the-lock-messages) below.

The suite covers:

- the physics pieces;
- the critical rod search;
- depletion and cycle length;
- the thermal limit and the shutdown margin;
- symmetry and determinism;
- bad inputs;
- the regression lock.

## Run only the model's own tests

If you use the model without the GA code, or the GA code cannot be imported on your machine, run only the model's tests:

```
python -m pytest toybwr/tests
```

These tests pass even where the GA code cannot be imported.

## Read the lock messages

The regression lock fails for one of three main reasons. Each message tells you which. In the messages below, `<path>` is the full path of the file on your machine.

### A released data file was changed

**What you see.** Every lock test fails or stops with an error, and each one gives this message:

```
<path>/ssga/data/bwr_toy_data.json differs from the released data file used for the baseline; regenerate the baseline only with an approved MAJOR version change
```

The message names the changed file. It can be any of the three data files, in `ssga/data/` or in `toybwr/data/`.

**What it means.** Someone has edited a released data file. Results from that file are not results of the released model. Its version identifier also differs from the released one.

**What to do.**

1. Restore the released copy of the named file. In a git checkout, run `git checkout -- <file>`, with the path from the message.
2. Run `python -m pytest tests` again.
3. Check that the lock now passes.

If you changed the file on purpose, keep the edited copy under another name, outside `ssga/data/` and `toybwr/data/`, and load it by path. Do not mix its results with results from the released files.

### The two copies of a data file differ

The model keeps each data file in two places, `toybwr/data/` and `ssga/data/`, and the two copies must be byte-for-byte the same.

**What you see.** The lock fails with the message above, naming the changed copy. A separate test also fails and names both files, in this form:

```
ssga/data/<file> differs from toybwr/data/<file> (the canonical file): copy toybwr/data/<file> over ssga/data/<file>; data values change only with an approved version (SPEC-TECH-001 5.5)
```

For example:

```
ssga/data/bwr_toy_data_560.json differs from toybwr/data/bwr_toy_data_560.json (the canonical file): copy toybwr/data/bwr_toy_data_560.json over ssga/data/bwr_toy_data_560.json; data values change only with an approved version (SPEC-TECH-001 5.5)
```

pytest prints it after `AssertionError: `, followed by its own byte-by-byte comparison of the two files. The paths in this message are relative to the repository root, wherever you run from.

**What it means.** One of the two copies has been changed. The test treats the copy in `toybwr/data/` as the canonical one. The lock message above tells you which copy was changed.

The message ends with "(SPEC-TECH-001 5.5)". That is a reference to the developers' internal design document. You do not need it to fix the problem. The message also tells you to copy the file in `toybwr/data/` over the one in `ssga/data/`. That is right only when the copy in `ssga/data/` is the one that changed. Follow the steps below instead. They work whichever copy changed.

**What to do.**

1. Restore the released copy of each named file, as above. Do not simply copy one file over the other: if the lock message names the file in `toybwr/data/`, that is the copy that was changed, and copying it over `ssga/data/` would spread the change.
2. Run `python -m pytest tests` again.
3. Check that both tests now pass.

### Your numbers differ from the released numbers

**What you see.** The lock fails, with one line for each output that is over its tolerance, in this form:

```
case <case> (core <core>), key <key>, loading <i>: largest difference <d> exceeds the lock tolerance <t>; numpy <baseline numpy> for the baseline, numpy <this numpy> for this run
```

For example:

```
case c240_base (core c240), key keff, loading 8: largest difference 1.958e-07 exceeds the lock tolerance 1e-07; numpy 2.5.3 for the baseline, numpy 2.5.3 for this run
```

The lock also compares the command-line table text. If that differs, it shows the first line that differs, the baseline text and your text:

```
CLI text for c560 (python -m ssga.bwr_toy --random 5 --seed 0 --data bwr_toy_data_560.json) differs; numpy 2.5.3 for the baseline, numpy 2.5.3 for this run:
line 1: baseline '      0   750.8       0.0       59    70.70   2.810   5.499  0.0131  1.810', this run '      0   750.8       0.0       59    70.70   2.810   5.498  0.0131  1.810'
```

**What it means.** Your installation computes numbers that differ from the baseline by more than the lock tolerance. The most common cause is a different numpy version, or a change to the model's code.

The lock is much tighter than the model's reproducibility limits. So the lock can fail while every difference is still within those limits. The table gives both. All values are absolute differences.

| Output | Result keys | Lock tolerance | Reproducibility limit |
|---|---|---|---|
| k-eff, rodded and stuck-rod k-eff, reactivity rise, SDM | `keff`, `keff_rod`, `k_stuck`, `R`, `sdm` | 1 × 10⁻⁷ | 1 × 10⁻⁵ |
| Relative powers, peak bundle power ratio | `rpf_boc`, `rpf_states`, `p_haling`, `pbpr`, `rpf_max` | 1 × 10⁻⁶ | 1 × 10⁻⁴ |
| Rod-search parameter | `rod_x` | 1 × 10⁻⁵ | 1 × 10⁻³ |
| Exposures (GWd/t) | `E_states`, `E_target` | 1 × 10⁻⁵ | 1 × 10⁻³ |
| Cycle length, shortfall (EFPD) | `L_efpd`, `shortfall` | 1 × 10⁻³ | 0.1 |
| Normalised violations and their sum | `violations`, `cv` | 1 × 10⁻⁵ | 1 × 10⁻⁴ |
| Costs, fresh-bundle count, number of limit states | `cost`, `n_fresh`, `n_lim` | must be identical | must be identical |
| A single core solve: k, and flux and power maps | `solve_core` outputs | 1 × 10⁻⁹ (k), 1 × 10⁻⁸ (maps) | 1 × 10⁻⁵ (k), 1 × 10⁻⁴ (powers) |
| Command-line table | – | same text, line by line | – |

**What to do.**

1. Read the two numpy versions in the message. The first is the version used to make the baseline.
2. If they differ, install the baseline's version, for example `python -m pip install numpy==2.5.3`, using the version from your message. (`requirements.txt` does not pin it.) **PENDING (value, T-M4.8-7):** the baseline numpy version of version 2.0.0.
3. Run `python -m pytest tests` again, and check that the lock now passes.
4. If the numpy versions are the same and the lock still fails, check that you have not changed the model's code: in a git checkout, `git status` shows any changed file. Restore it and run the suite again.

If you cannot use the baseline's numpy version, compare each `<d>` in the messages with the reproducibility limit in the table. If every difference is within its limit, your numbers are within the model's stated limits. Even then, compare only results that you made on the same installation, and do not mix them with results made on the baseline installation.

### Other lock messages

These messages mean that a run's results no longer have the form the baseline expects. They should not appear on an unchanged checkout.

- `case <case>: not produced by this run`
- `case <case>, key <key>: missing from this run`
- `case <case>, key <key>: shape <new> differs from baseline shape <old>`
- `case <case>, key <key>: baseline value is None, this run gives an array`
- `inputs differ from the baseline: [<names>]`

**What to do.** Restore any changed file (`git status` shows them), run `python -m pytest tests` again, and check that the lock passes. If it still fails on an unchanged checkout, report the message to the developers.

# 10. Inspect one design

For any loading you can see much more than the scoring results: k-eff, the rod position and the power of every bundle at every depletion state, the exposures, and the parts of the shutdown margin. Table 7 (section 5.1) lists them all.

1. Evaluate the loading on its own:

   ```python
   m = toybwr.ToyBWR()
   r = m.evaluate_patterns(m.reference_pattern)
   ```

2. Read the cycle history. Each of these has one value per state:

   ```python
   print(r["keff"][0])       # hot all-rods-out k-eff at each state
   print(r["keff_rod"][0])   # hot rodded k-eff at each state (about 1 when rods are needed)
   print(r["rod_x"][0])      # rod-search parameter at each state
   print(r["n_lim"])         # states that count toward PBPR and R
   ```

   You should see three rows of 8 numbers and one whole number.

3. Read the shutdown margin and its parts:

   ```python
   print(r["sdm"], r["k_stuck"], r["R"])   # SDM (Δk), stuck-rod k-eff, reactivity rise (Δk)
   ```

4. Draw a core map. `m.nodes` gives the row and column of each position in the quarter core, in the order of every per-position result. Put a per-position result on a map of the quarter core:

   ```python
   import numpy as np

   grid = np.full(m.mask.shape, np.nan)                         # NaN where there is no fuel
   grid[m.nodes[:, 0], m.nodes[:, 1]] = r["rpf_states"][0, 0]   # rodded power at the beginning of the cycle
   print(grid.shape)
   ```

   You should see `(9, 9)` for the 240-assembly core. Row 0 and column 0 are on the mirror planes at the core centre. Plot `grid` with any plotting tool, for example `matplotlib.pyplot.imshow(grid)`. Use the same steps for `rpf_boc`, `p_haling`, `E_states[0, s]` or `E_target[0]`.

The model computes only the average power of each bundle (node-average power). It does not give pin powers or powers inside a bundle.

# 11. Find where an input comes from

Every key input of the model has a value, a source and a grade of evidence in the manual's table "Where the model inputs come from" (section 5 of the manual). For each input, the table gives:

- the value in version 2.0.0, and its key in the data files;
- a published source, or the plain words "assumed, no published source found";
- the reasoning;
- the verdict (Supports, Roughly supports, Does not support) and the strength of the evidence (Strong, Moderate, Weak).

To look up one input:

1. Find its key in a data file, for example `control.rod_worth_hot_dk_inf` for the hot blade worth, or `limits.bundle_power_limit_MWt` for the bundle power limit.
2. Open the manual at "Where the model inputs come from" and find the row with that data key.
3. For more detail, follow the row to the manual's appendices "Diffusion parameters", "CPR-equivalent bundle power" or "Research rationale". The reference numbers (R1, R2, ...) are listed at the end of "Research rationale".

Each data file also says so in its `about` text: "Sources for every input: see the manual, 'Where the model inputs come from'."

# 12. Using the results in an optimizer

The model scores loadings. It does not decide how you combine the results into an objective. Any optimizer can build its objective from the result keys of one evaluation.

**Two ready-made objectives.** The repository's GA code defines two problems on the 240-assembly core. Each is three result keys of `evaluate_patterns(decode(X))`, where `X` is a (P × 78) array of keys:

| Objective | First value | Second value | Constraint violation |
|---|---|---|---|
| BWR-cost | `shortfall` (EFPD) | `cost` (M$) | `cv` |
| BWR-margin | `shortfall` (EFPD) | `pbpr` (ratio) | `cv` |

So you can build the same numbers yourself, without the GA code:

```python
X = np.random.default_rng(0).random((10, m.n_cand))
r = m.evaluate_patterns(m.decode(X))
bwr_cost = (r["shortfall"], r["cost"], r["cv"])
bwr_margin = (r["shortfall"], r["pbpr"], r["cv"])
```

**A single number.** An optimizer that needs one number per loading, such as simulated annealing, needs a scalar. A weighted sum, a penalty on `cv`, or a lexicographic order (first `cv`, then `shortfall`, then the second value) are all reasonable. The choice is the optimizer's own; the model does not prescribe one.

**Things to keep in mind.**

- Check the diagnostic keys after each evaluation (section 5.2).
- Save `result["model_version"]` with your results (section 6).
- A loading's power-shape results, and so `pbpr` and `cv`, can differ very slightly with the other loadings in its batch. On the 560- and 764-assembly cores this goes beyond the model's reproducibility limits. See "Batch dependence" (section 15.2).

# 13. From GA code

If your GA code imports `ssga.bwr_toy`, it keeps working with no change and shows no new warning. `ssga.bwr_toy` is the GA code's way in to the model package `toybwr`.

**Terms used in this section**

- **Re-export:** a name in one module that is the very same object as a name defined in another module.
- **Rebinding (monkeypatching):** assigning a new object to a name in a module, or to an entry of a table in a module, while a program runs, for example `module.name = my_wrapper`.
- **Wrapper:** a function that you put in place of another one. It does something extra, such as counting its calls, and then calls the original function and returns its result unchanged.

## 13.1 Same objects, two names

Every model name in `ssga.bwr_toy` is a re-export of the same name in `toybwr`. For example:

```python
import ssga.bwr_toy, toybwr
ssga.bwr_toy.ToyBWR is toybwr.ToyBWR    # True
```

So a model built through either name is the same kind of object and gives the same numbers, bit for bit on the same machine. Results scored through either name that carry the same version identifier can be mixed in one comparison.

## 13.2 What stays in `ssga.bwr_toy`

These parts belong to the GA code and are not in `toybwr`:

- the two ready-made problems, "BWR-cost" and "BWR-margin";
- `register`, which adds them to the problem registry;
- `model()`, the shared model the problems use. It is built from `ssga/data/bwr_toy_data.json`, the 240-assembly core.

## 13.3 The old data paths still work

The paths `ssga/data/bwr_toy_data.json`, `ssga/data/bwr_toy_data_560.json` and `ssga/data/bwr_toy_data_764.json` keep working. Each holds a byte-for-byte copy of the file of the same name in `toybwr/data/`. A model built from either copy gives the same numbers and the same version identifier. A test fails and names both files if the two copies ever differ.

`python -m ssga.bwr_toy` takes the same options as `python -m toybwr` and prints the same table. Without `--data` it uses `ssga/data/bwr_toy_data.json`; `python -m toybwr` uses `toybwr/data/bwr_toy_data.json`. The files have the same content, so both commands print the same numbers and the same version identifier.

## 13.4 Rebinding rule: patch `toybwr.model`, not `ssga.bwr_toy`

The model's code lives in `toybwr/model.py`. The model finds the functions it calls through that module, at the moment it calls them. Rebinding a name on `ssga.bwr_toy` does **not** reach the model.

For example, this has no effect on the model's solves:

```python
import ssga.bwr_toy, toybwr

def my_wrapper(*args, **kwargs):    # any function; this one just calls the solver
    return toybwr.power_iteration(*args, **kwargs)

ssga.bwr_toy.power_iteration = my_wrapper    # the model never calls this
```

Only later look-ups of `ssga.bwr_toy.power_iteration` see the wrapper. (Before the package split, the same rebinding did reach the model. If your code relies on that, change it.)

Rebinding `toybwr.model.power_iteration` does not reach the model's solves either. `power_iteration` is the public, checked eigenvalue solver for your own calls. During an evaluation the model does not call it. Each eigenvalue solve of an evaluation goes through the model's private solver table, `toybwr.model._SOLVERS`, under the name `"cheb-v0"`. The model looks up that entry each time it solves. (The leading `_` marks a private name: it is not part of the frozen interface.)

To instrument the model's solves, for example to count them:

1. Replace the table entry with a wrapper that calls the original and returns its result unchanged:

   ```python
   import toybwr, toybwr.model

   original = toybwr.model._SOLVERS["cheb-v0"]
   calls = 0

   def my_wrapper(*args, **kwargs):
       global calls
       calls += 1
       return original(*args, **kwargs)

   toybwr.model._SOLVERS["cheb-v0"] = my_wrapper
   ```

2. Build a model and evaluate loadings as usual, through `toybwr` or through `ssga.bwr_toy`. There is only one table, so the patch reaches the model whichever name you built it through.
3. Check the count. For one evaluation of one loading on the 240-assembly core, `calls` is 112 per loading, for example (120 on the reference loading). The count depends on the loading, because the rod search takes a different number of steps on each loading. **PENDING (value, T-M4.8-7):** both counts for 2.0.0. The results are the same numbers as without the wrapper.
4. When you have finished, put the original back:

   ```python
   toybwr.model._SOLVERS["cheb-v0"] = original
   ```

The table entry covers the solves of `evaluate_patterns` and `evaluate_loading`. It does not cover `solve_core`, or the one solve the model makes when you build it.

In the same session, the three rebindings give these counts for one evaluation of one loading on the 240-assembly core:

| Rebinding | Wrapper calls during one evaluation |
|---|---|
| `ssga.bwr_toy.power_iteration = my_wrapper` | 0 |
| `toybwr.model.power_iteration = my_wrapper` | 0 |
| `toybwr.model._SOLVERS["cheb-v0"] = my_wrapper` | 112 per loading, for example (120 on the reference loading) |

The two 0 counts hold for every loading.

Other ways to change the model:

- Patch a class attribute of `ToyBWR`. There is only one class, so a patch there reaches the model through both names.
- Change an instance attribute of a built model, such as `m.ctl`, `m.lim` or `m.Ainv_hot`. These behave as before, whichever name you built the model through.

Do not change shared module-level objects such as `RELEASED_DATA_SHA256` while a program runs.

## 13.5 Errors through `ssga.bwr_toy`

- `ssga.bwr_toy.ToyBWRInputError` is the same class as `toybwr.ToyBWRInputError`. Catch either name, or `ValueError`.
- Every message is the same through either name. A message about a data file names only the file name, which is the same in `toybwr/data/` and `ssga/data/`.
- The ready-made problems check the keys you pass to `evaluate(X)` through `decode`, so a bad key array gives the `decode` message of section 7.4.
- `python -m ssga.bwr_toy` prints the same error lines, with the same exit codes, as `python -m toybwr`. The missing-data-file line of section 7.5 was checked through both commands.
- Where an earlier version raised `ValueError` for a bad data file or key file, it now raises `ToyBWRInputError`, which is a `ValueError`; on the command line, the line now reads `error: ToyBWRInputError: ...` where it read `error: ValueError: ...`. A missing key in a data file used to raise a bare `KeyError`; it now raises `ToyBWRInputError` with the key's name.

## 13.6 The same identifier through `ssga.bwr_toy`

`ssga.bwr_toy` gives you the same version objects as `toybwr`:

```python
import ssga.bwr_toy, toybwr
ssga.bwr_toy.MODEL_VERSION is toybwr.MODEL_VERSION    # True
```

The same holds for `__version__`, `RELEASED_DATA_SHA256` and `data_sha256`. A model built through either name reports the same identifier for the same data content.

`python -m ssga.bwr_toy --version [--data PATH]` prints the identifier and stops, and every table run of `python -m ssga.bwr_toy` prints the `model:` line on the error stream, as `python -m toybwr` does. Without `--data`, it uses `ssga/data/bwr_toy_data.json`, which has the same content as `toybwr/data/bwr_toy_data.json`, so both commands print the same identifier.

For the 240-assembly core, all of these give the same identifier, and `data_is_released` is `True` for each:

| Built or run as | `data_path` |
|---|---|
| `toybwr.ToyBWR()` or `ssga.bwr_toy.ToyBWR()` | `<repository root>/toybwr/data/bwr_toy_data.json` |
| `ssga.bwr_toy.model()` (the shared model of the ready-made problems) | `<repository root>/ssga/data/bwr_toy_data.json` |
| `python -m toybwr --version`, `python -m ssga.bwr_toy --version` | — |

Results scored through `ssga.bwr_toy` and through `toybwr` that carry the same identifier can be mixed in one comparison.

The ready-made problems "BWR-cost" and "BWR-margin" also carry the identifier, as the attribute `model_version` of each problem object.

## 13.7 The identifier in saved GA results

The repository's GA scripts save the identifier with the results they write. Nothing they saved before is changed: every existing key, column, file and option stays, and older files load and analyse as before.

| Script | What it adds |
|---|---|
| `benchmarks/run_benchmark.py` | In the raw results file, each row of a BWR problem gets the key `model_version`, set by the process that scored the run. A top-level key `model_versions` maps each BWR problem run to its identifier. Rows of the other test problems have no identifier. |
| `benchmarks/run_bwr_benchmark.py` | Nothing of its own: the identifier comes with the BWR problems it registers. |
| `benchmarks/run_reference_ga.py` | The run file `run_seed<s>.json` gets the top-level key `model_version`. Each row of a multi-seed summary file gets `model_version`. Each text report, and the run text printed on standard output, ends with the line `model: <identifier>`. |
| `benchmarks/analyze.py` | Writes a new file, `model_versions.json`, in the output folder: for each problem, each identifier with its number of runs. In `results.md`, under each problem heading (`## <problem>`) and before its table, adds the line `Model version: <identifier> (<n> runs)` when that problem's runs carry an identifier. |

A run saved before the identifier existed counts as "not recorded".

## 13.8 `analyze.py` refuses mixed model versions

If the runs of one problem carry more than one identifier ("not recorded" counts as one), `analyze.py` writes nothing and stops with this message on the error stream, and exit code 2:

```
error: results for <problem> come from more than one model version: <id1> (<n1> runs), <id2> (<n2> runs); analyse them separately, or pass --allow-mixed-models to combine them
```

**What to do.**

1. Analyse the runs of each identifier separately, or rerun the older runs on the current model version.
2. If you really want to combine them, add `--allow-mixed-models`. `results.md` then starts with one warning line that names each mixed problem and its identifiers, and `model_versions.json` lists them. The line has this form:

   ```
   Warning: results combine more than one model version (--allow-mixed-models): <problem>: <id1> (<n1> runs), <id2> (<n2> runs)
   ```

   If more than one problem is mixed, the same line names each of them, separated by `; `. A blank line and the heading `# Benchmark results` follow it.

A raw file saved before the identifier existed has the single value "not recorded" for every problem, so it is analysed exactly as before.

## 13.9 Results scored before version 2.0.0

Results scored before 2.0.0 carry no identifier, or an identifier of an internal version (1.x or `2.0.0-dev.N`). Rerun them once on 2.0.0 before you compare them with new results.

# 14. Interface tables

These tables list the model's public names, as names of the package `toybwr`. Every name here keeps its signature, shape, unit and meaning from version to version.

## 14.1 Table 6: functions, constants and the class

| Name | Call or type | Returns, shape, unit |
|---|---|---|
| `toybwr.ToyBWR(path=toybwr.DATA_PATH)` | class | A built model for the data file at `path` (section 2). |
| `toybwr.DATA_PATH` | str | Absolute path of `toybwr/data/bwr_toy_data.json`, the 240-assembly core. |
| `toybwr.core_data_path(n_assemblies)` | 240, 560 or 764 | Absolute path of that core's data file in `toybwr/data/`. Other values raise `ToyBWRInputError` (section 4.1). |
| `toybwr.MODEL_VERSION`, `toybwr.__version__` | str | The model version, for example `"2.0.0"` (one object, two names). |
| `toybwr.RELEASED_DATA_SHA256` | dict {file name: 64 hex characters} | Data hashes of the three released data files. |
| `toybwr.data_sha256(data)` | a loaded data dictionary | Its data hash, 64 hexadecimal characters. |
| `toybwr.ToyBWRInputError` | class, a kind of `ValueError` | Raised for every bad input (section 7). |
| `toybwr.kinf_two_mode(E, k0, E_bo, k_peak, b)` | broadcastable arrays; `E`, `E_bo` in GWd/t, `b` per GWd/t | Hot k-inf, shaped like the broadcast of `E`. No input checks. |
| `toybwr.build_operator(mask, params)` | `mask` 2D bool; `params` with `D` (cm), `sigma_a` (1/cm), `h` (cm), `albedo` (0 to 1), optional `symmetry` (`"quarter"` or `"none"`) | `(A, nodes)`: the loss matrix divided by Σa·h², (n, n), and the row and column of each fuel node, (n, 2). |
| `toybwr.dominance_estimate(Ainv)` | (n, n) symmetric | Dominance ratio of a uniform core. No input checks. |
| `toybwr.power_iteration(Ainv, kinf, phi0=None, tol=1e-7, max_iter=5000, beta=None)` | `kinf` (P, n) or (n,) | `(keff, phi)`: (P,) and (P, n), flux normalised to mean 1. `beta=None` is plain power iteration; otherwise Chebyshev with that bound. A checked solver for your own calls; the model's evaluations do not call it. |
| `toybwr.solve_core(kinf_map, params, tol=1e-10)` | `kinf_map` (nx, ny) or (P, nx, ny), NaN where there is no fuel | `(keff, flux_map, power_map)`: `keff` a number for a 2D map, (P,) for 3D; maps of the input's shape, mean 1 over the fuel, NaN outside. |
| `toybwr.main(argv=None)` | command-line arguments | The exit code of `python -m toybwr` (0 or 2; section 8). |

## 14.2 Table 6 (continued): methods of a built model `m`

| Method | Arguments | Returns |
|---|---|---|
| `m.decode(keys)` | (P, `n_cand`) or (`n_cand`,) float keys | (P, `n_pos`) int candidate ids. |
| `m.encode(pattern)` | (`n_pos`,) int candidate ids | (`n_cand`,) float keys that decode to `pattern`. |
| `m.reference_keys()` | — | (`n_cand`,) keys that decode to the reference loading. Raises `ToyBWRInputError` if the data file has none. |
| `m.evaluate_patterns(pat)` | (P, `n_pos`) or (`n_pos`,) int candidate ids | The result dictionary (Table 7). |
| `m.evaluate_loading(t, E0, fresh=None, cost=None, n_fresh=None)` | `t` int fuel-type index and `E0` exposure in GWd/t, each (P, `n_pos`) or (`n_pos`,); `fresh` bool, same shape; `cost` (P,) M$; `n_fresh` (P,) | The result dictionary (Table 7). Without `fresh`, `cost` and `n_fresh` are 0. |
| `m.kinf_hot(t, E)`, `m.kinf_cold(t, E)` | same-shape int and float arrays | Hot k-inf, and cold unrodded k-inf, of the same shape. No input checks. |
| `m.rod_fraction(x, rank)` | `x` (P,), `rank` (P, number of rod groups) | (P, `n_pos`) rod insertion fractions. No input checks. |
| `m.haling_shape(t, E0, n_iter=60, damp=0.1)` | (P, `n_pos`) arrays | (P, `n_pos`) Haling target shape, mean 1. No input checks. |
| `m.critical_search(kin, phi_aro, keff_aro, x0, phi0=None, p_target=None)` | (P, `n_pos`), (P, `n_pos`), (P,), (P,) | `(x, keff, phi, f_node)`. No input checks. |
| `m.state_solve(kin, phi0=None, x0=None, phi_r0=None, p_target=None)` | as above | `(keff_aro, phi_aro, x, keff_rod, phi_rod, rpf)`. No input checks. |

The attributes of a built model that you are most likely to use are listed in section 2. Their names, types and units do not change.

Table 7, the result keys, is in section 5.1.

# 15. Known limits

The model is a toy. Its numbers are not plant numbers, and it has these known limits. Each one is measured and kept as a standing check.

## 15.1 Flux error on slow-converging loadings

The model finds k-eff and the flux with power iteration and Chebyshev acceleration (the **solve method**). Chebyshev acceleration needs a bound on the **dominance ratio**, a number between 0 and 1 that measures how quickly the flux iteration settles. The model uses a fixed bound for each core.

Some loadings, mostly with control rods in, have a dominance ratio above that bound, on all three cores. The largest the developers found are 0.979 to 0.988 on the 240-assembly core, and up to 0.999 on the 764-assembly core. On these loadings the solve converges more slowly than the bound assumes:

- **k-eff is not affected** beyond its limit: it stays within 1 × 10⁻⁶ of the fully converged value (largest difference found 1.1 × 10⁻⁷, over 4,482 solves).
- **The flux, and so the bundle power, can be about 1 × 10⁻⁴ from the fully converged value.** On the worst loading found (764-assembly core, hot, rods in) it is 1.008 × 10⁻⁴, 0.8% over the check's limit of 1 × 10⁻⁴.
- The error grows with how far the dominance ratio is above the bound, so a loading your optimizer reaches by chance could be somewhat worse.

The model keeps these numbers. The developers decided to document the error rather than change the solve (decision #14). A stored set of difficult loadings checks it on every change, and a new solve method is adopted only if it passes this check outright, with no exception.

**PENDING (decision #17):** the figures above are those of 1.0.0. At the hot blade worth of 2.0.0 (0.22), the same loading gives 1.467 × 10⁻⁴ for a solve from a flat start and 2.223 × 10⁻⁴ for a warm-started solve (`docs/fragments/M4.5-hot-worth.md`). How these are judged, and so how this section states them, waits for decision #17.

**What you should do.** For comparing loadings and optimizers on this model, nothing: every loading is scored by the same solve, and the same loading always gets the same numbers. Do not read bundle powers of a slow-converging loading as closer than about 1 × 10⁻⁴ to the fully converged solution of the model's own equation.

## 15.2 Batch dependence: results can shift slightly with the other loadings in a batch

**PENDING (value, T-M4.8-7):** every number in this section is that of CALC-012 v3, measured with the solve method that 2.0.0 keeps. Each is replaced or confirmed from the CALC-012 rerun on 2.0.0. If the rerun changes which results go over a limit, the wording follows the measurement.

You can score loadings one at a time, or many at once in a single batch call. A **loading** is one arrangement of fuel bundles in the core. A **batch call** is one call to `evaluate_patterns` or `evaluate_loading` that scores several loadings together.

A loading's results can differ slightly depending on which other loadings are in the same batch call. This is the **batch effect** (also called batch dependence). The same loading, scored alone and scored in a batch, can give slightly different numbers.

In version 2.0.0, the batch effect stays within the model's reproducibility limits (listed below) for most results. The main exception is the **power-shape outputs** on the 560- and 764-assembly cores. Power-shape outputs are the results that describe how power is spread across the core: `rpf_states`, `pbpr`, `rpf_max`, `violations` and `cv`. On those two cores, the batch effect goes beyond the limits: up to about 1 × 10⁻³ on relative powers, and up to about 5 × 10⁻⁴ on the peak bundle power ratio (`pbpr`) and the violation sum. On the 764-assembly core it also goes beyond the limit on **exposures** (`E_states`) in one measured case: 2.1 × 10⁻³ GWd/t, against the limit of 1 × 10⁻³ GWd/t, when the 20 slowest-converging loadings are evaluated in one batch. It does not change k-eff, cycle length, costs or rankings at the measured level.

The 240-assembly core stays within every limit.

### How large it is

The table shows the largest difference measured between a loading's result in a batch and the same loading scored alone, with the solve method of version 2.0.0.

The reproducibility limits for these results are:

- `rpf_states`, `pbpr`, `rpf_max`, `violations` and `cv`: 1 × 10⁻⁴ each;
- `E_states` (exposures): 1 × 10⁻³ GWd/t.

Values in **bold** are over the limit.

| Core | How the loadings were batched | `rpf_states` | `pbpr` | `rpf_max` | `violations`, `cv` | `E_states` (GWd/t) |
|---|---|---|---|---|---|---|
| 764 | 100 random loadings in one batch | **3.5e-4** | **1.8e-4** | **3.5e-4** | **1.8e-4** | 3.9e-4 |
| 764 | 20 slowest-converging loadings in one batch | **1.0e-3** | **5.2e-4** | **1.0e-3** | **5.2e-4** | **2.1e-3** |
| 764 | Each loading in 10 batches of 75 loadings | **1.9e-4** | 9.5e-5 | ≤ 1.9e-4 | 9.5e-5 | 3.5e-4 |
| 560 | Each loading in 10 batches of 75 loadings | **1.2e-4** | 1.4e-5 | ≤ 2.7e-5 | 1.4e-5 | 1.4e-4 |
| 560 | 20 slowest-converging loadings in one batch | **3.2e-4** | 1.4e-5 | 2.7e-5 | 1.4e-5 | 2.2e-4 |

For the 764 core in batches of 75 loadings, `rpf_max` was measured only as at most 1.9e-4, so it may or may not be over the limit.

In one test, the 20 slowest-converging loadings on the 764 core, the exposures `E_states` also went over their limit, to 2.1e-3 GWd/t.

### What does not change beyond the limits

On all three cores (240, 560 and 764), these results stay within the limits:

- **k-eff**, rodded k-eff and stuck-rod k-eff change by at most 7.1e-7.
- **Cycle length** and **shortfall** change by at most 1.1e-3 EFPD.
- **SDM**, **R** and `rod_x` stay within the limits.
- **Cost** and **fresh-bundle count** are identical.

No ranking of loadings changed in the batches tested. An objective built from these results, for example from `shortfall`, `cost`, `pbpr` and `cv`, moves only as much as those results do. On the 764 core, `cv` and `pbpr` change by up to 5.2e-4.

### Why it happens

The largest changes come from loadings that converge slowly. These are loadings whose rodded dominance ratio is near 1. The **dominance ratio** measures how quickly the solver's flux iteration settles; the closer it is to 1, the more iterations it needs.

All loadings in a batch share one stopping test. That test converges the rodded flux of these slow loadings only to about 1e-4. So their power-shape results depend on what else is in the batch.

**Per-loading convergence** would remove the effect: each loading's solve would stop on its own test. It was tested and met its rule, but it was not put into version 2.0.0 (decision #16). So version 2.0.0 keeps the batch effect, and this section documents it. The developers repeat the measurement as a standing check.

### What you should do

1. Compare loadings only with other loadings scored the same way. For example, compare results from batches of the same kind with each other, or compare results scored one loading at a time with each other.
2. If exact power-shape values matter, for example for your final candidates, rescore those loadings one at a time. Call the evaluator with one loading per call, and use those results.

You should then see power-shape values that do not depend on any other loading.

### Sources

- CALC-006 V-14
- CALC-012 v3 (to be confirmed by the rerun on version 2.0.0)
- Finding F-0144 (option 1, "document")
- Decision #16

## 15.3 How close the solve is to an exact diffusion answer

The model solves its diffusion equation with **one node per assembly**: each fuel assembly is one cell of the calculation, with one flux value. A **coarse-mesh error** is the difference between that answer and the exact answer to the same equation. Here, "the same equation" means the model's own one-group diffusion equation, with the same constants and the same boundary. The exact answer is what you would get with an infinitely fine mesh.

The error in k-eff is given in **pcm**. One pcm is one hundred-thousandth (0.00001) of k-eff. For example, 81 pcm is a k-eff difference of 0.00081.

The coarse-mesh error is not the model's error against a real reactor. That error comes mostly from the model's simplified inputs and form, which the manual's table "Where the model inputs come from" describes. The coarse-mesh error only tells you how well the solve handles its own equation.

### How large it is on test cores

The developers measured the error on five small test cores whose exact answer is known. Each is a square core, modelled as one quarter with mirror boundaries on the two inner faces, with the model's boundary albedo of 0.85 and an assembly width of 15.24 cm. "Hot" and "cold" use the model's hot and cold diffusion constants.

| Test core | Layout | Exact k-eff | Model's k-eff (one node per assembly) | Error |
|---|---|---|---|---|
| Uniform, hot | 16 × 16 assemblies (8 × 8 in the quarter), every k-inf 1.10 | 1.07726 | 1.07732 | +6.3 pcm |
| Uniform, cold | same layout, cold constants | 1.08288 | 1.08293 | +4.9 pcm |
| Uniform, larger, hot | 32 × 32 assemblies (16 × 16 in the quarter), every k-inf 1.10 | 1.09290 | 1.09290 | +0.5 pcm |
| Uniform, larger, cold | same layout, cold constants | 1.09480 | 1.09481 | +0.4 pcm |
| Two-zone, hot | 16 × 16 assemblies: a central strip 8 assemblies wide with k-inf 1.15, and a strip 4 assemblies wide with k-inf 1.00 on each side | 1.10415 | 1.10497 | **+81.3 pcm** |

The k-eff values are rounded to five decimals; the errors are computed from the unrounded values.

What the table shows:

- **The error is small on a uniform core,** under 7 pcm, and smaller on the larger core. On a uniform core the flux changes slowly from one assembly to the next, so one value per assembly describes it well.
- **The error grows where k-inf changes sharply between neighbouring assemblies.** The two-zone core has one such step, from 1.15 to 1.00, and its error is about 81 pcm.
- **In every case the model's k-eff is slightly higher than the exact value.**

The developers also split each assembly of the two-zone core into 2 × 2, 4 × 4 and 8 × 8 nodes. Each time the node size halves, the error falls to about a quarter. Extrapolating from the two finest meshes gives the exact value to within 0.002 pcm. This shows that the solve is correctly built: the error at one node per assembly is the expected error of the mesh, not a fault in the code.

### How large it is on the model's cores

The developers also measured the error on the three released cores. For each core they took its reference loading at the beginning of the cycle, with all control rods out and hot conditions. There is no exact answer for these cores, so they solved each one again with every assembly split into smaller nodes, and extrapolated to an infinitely fine mesh. This extrapolated value is called the **Richardson value**. They then compared the normal one-node-per-assembly answer with it.

| Core | k-eff error | Largest error in one assembly's power | Largest error relative to that assembly's own power |
|---|---|---|---|
| 240 assemblies | +84 pcm | 0.036 | 4.7% |
| 560 assemblies | +60 pcm | 0.036 | 5.9% |
| 764 assemblies | +57 pcm | 0.038 | 4.5% |

Assembly powers are relative: 1.0 is the core-average assembly power. So an error of 0.036 means 3.6% of an average assembly's power.

In short, at one node per assembly, on these loadings:

- **k-eff is +57 to +84 pcm too high.**
- **The assembly-power error is up to 0.036 to 0.038 of the core-average assembly power, or 4.5 to 5.9% of the assembly's own power.**

These values are good to about two significant figures. The extrapolation has some error of its own, because the core's stepped outline does not change as the nodes get smaller in exactly the way the extrapolation assumes.

### What it means for you

- **A real loading has many k-inf steps.** Fresh assemblies sit next to burned ones, so k-inf changes from one assembly to the next across the whole core. That is why the error on the real cores (57 to 84 pcm) is much larger than on the uniform test cores (under 7 pcm).
- **The real-core figures are for one loading per core,** the reference loading, at the beginning of the cycle with all rods out. Other loadings, other depletion states and rodded states may give somewhat different errors.
- **The error is built into the model.** It is not random: the same loading always gets the same answer. Every result the model gives uses the same one-node-per-assembly solve, so a comparison between loadings or optimizers scored on this model is a comparison on the model's own numbers, and the error does not blur it. The error matters when you compare the model's numbers with those of a finer-mesh or nodal code.

### How this relates to the estimate in the manual's "Research rationale"

The manual's appendix "Research rationale" quotes a larger figure: about 200 to 400 pcm in k-eff and up to about 8% in node power for one node per assembly. That figure is not a published result. It is the developers' own estimate, with weak evidence, on a small square test core with the model's one-group hot constants. It holds only for strongly mixed loadings: a checkerboard of two k-inf values, and random loadings with some rodded assemblies. On a uniform loading the same estimate gave about 6 pcm.

So the figures agree with each other: the error is small on a uniform core, and it grows as the loading gets more mixed. The model's own measured errors, under 7 pcm on uniform test cores, about 81 pcm on the two-zone core and 57 to 84 pcm on the reference loadings, fall within that span.

### Sources

- CALC-006, "Diffusion solve verification" (version 4; the values of version 3 repeat): V-02 (uniform cores), V-05 (two-zone core and mesh refinement) and V-15 (the three released cores).
- The exact k-eff values are those of CALC-001, which CALC-006 quotes.
- The estimate of 200 to 400 pcm: RES-LIT-002 sec. 1.2, as the appendix "Research rationale" cites it, and the Researcher's review RES-REV-M4.7-001 addendum 01.

# Appendix A. UC-001: Score a batch of loadings

## Goal

You have an optimizer, for example a GA, that proposes loadings and needs a score for each. You want to score a whole batch of loadings in one call and read, for each loading, the numbers you need: cycle-length shortfall, cost or thermal margin, and the constraint violation.

**Terms used in this appendix**

- **Loading:** one arrangement of fuel bundles in the core.
- **Batch:** the loadings you pass to the model in one call. **P** is the number of loadings in the batch, 1 or more. A GA calls its batch a population.
- **Keys:** an encoding of a loading as a real vector, one number from 0 to 1 per candidate bundle, for optimizers that search a continuous space. The model's decoder (`decode`) turns keys into loadings.
- **Candidate:** one bundle of the inventory that the model can load. The 240-assembly core has 78 candidates for 60 positions (a quarter core).
- **Feasible:** a loading with a constraint violation (`cv`) of 0: it meets both the bundle power limit and the shutdown margin limit.

## Prerequisites

- You have installed the required packages: `python -m pip install -r requirements.txt`, from the repository root.
- You run Python from the repository root, the folder that holds `toybwr/`.
- You know the core size you want. This appendix uses the 240-assembly core, the default.

## Steps

1. Build the model:

   ```python
   import numpy as np
   import toybwr

   m = toybwr.ToyBWR()        # the 240-assembly core
   print(m.n_cand, m.n_pos)   # 78 candidates, 60 positions
   ```

   You should see `78 60`.

2. Make a batch of keys, one row per loading. Here, 75 random loadings:

   ```python
   rng = np.random.default_rng(0)
   X = rng.random((75, m.n_cand))   # shape (75, 78), values in [0, 1)
   ```

   Your optimizer supplies its own rows instead.

3. Decode the keys and evaluate the whole batch in one call:

   ```python
   pat = m.decode(X)              # shape (75, 60): a candidate id for each position
   r = m.evaluate_patterns(pat)   # a dictionary of results
   print(r["L_efpd"].shape, r["rpf_states"].shape)
   ```

   You should see `(75,) (75, 8, 60)`. Every per-loading result has one entry per loading, in the order of the rows of `X`.

4. Check the two diagnostic keys:

   ```python
   print((r["n_solve_unconverged"] == 0).all(), r["search_converged"].all())
   ```

   You should see `True True`. If not, the loadings whose entries differ rest on a solve or rod search that did not converge. Treat their numbers with care (section 5).

5. Read the numbers you score with:

   ```python
   shortfall = r["shortfall"]   # EFPD below the 620 EFPD target; 0 if the cycle is long enough
   cost = r["cost"]             # fresh-fuel cost, million US dollars
   pbpr = r["pbpr"]             # peak bundle power ratio; the limit is 1
   cv = r["cv"]                 # sum of the normalised violations; 0 means feasible
   feasible = cv == 0
   print(feasible.sum(), "of", len(cv), "loadings are feasible")
   ```

   Section 5 lists every result key with its unit.

6. Save the version identifier with your scores:

   ```python
   version = r["model_version"]
   print(version)
   ```

   You should see one text string of the form `bwr-toy-2.0.0+data.<12 hex characters>`. Save it with every result you keep (section 6).

7. *Optional, in GA code.* The two ready-made problems of `ssga.bwr_toy` give the same numbers from the same keys:

   ```python
   from ssga.bwr_toy import BWR_PROBLEMS

   c, s, cv_ga = BWR_PROBLEMS["BWR-cost"].evaluate(X)    # shortfall, cost, violation
   print(np.array_equal(c, r["shortfall"]), np.array_equal(s, r["cost"]), np.array_equal(cv_ga, r["cv"]))

   c, s, cv_ga = BWR_PROBLEMS["BWR-margin"].evaluate(X)  # shortfall, PBPR, violation
   print(np.array_equal(s, r["pbpr"]))
   ```

   You should see `True True True` and `True`.

## Other ways to pass loadings

**By candidate ids.** If your optimizer works on loadings directly, skip the keys and pass candidate ids, one per position, to `evaluate_patterns`. Each candidate may appear at most once in a loading.

**By fuel type and exposure.** If your loadings are not drawn from the inventory, for example in a multi-cycle study, give a fuel-type index and a beginning-of-cycle exposure (GWd/t) for each position, and mark the fresh bundles:

```python
pat1 = m.reference_pattern              # the data file's reference loading, shape (60,)
t = m.cand_type[pat1][None]             # fuel-type index per position, shape (1, 60)
E0 = m.cand_E0[pat1][None]              # exposure per position, GWd/t, shape (1, 60)
fresh = m.cand_fresh[pat1][None]        # True where the bundle is fresh
r_tE = m.evaluate_loading(t, E0, fresh=fresh)
r_id = m.evaluate_patterns(pat1[None])
print(all(np.array_equal(r_tE[k], r_id[k]) for k in r_id if k not in ("n_lim", "model_version")))
```

You should see `True`: both calls describe the same loading and give the same numbers.

**Warning.** If you leave out `fresh`, the model does not know which bundles are fresh, so the fresh-fuel cost and the fresh-bundle count are zero:

```python
r0 = m.evaluate_loading(t, E0)
print(r0["cost"], r0["n_fresh"])
```

You should see `[0.] [0]`. Pass `fresh`, or your own `cost` and `n_fresh`, whenever you score on cost.

**One loading at a time.** You can pass a single loading as a one-dimensional array. The model treats it as a batch of one, and every result keeps the batch axis:

```python
r1 = m.evaluate_patterns(m.decode(X[0]))
print(r1["L_efpd"].shape)
```

You should see `(1,)`.

## Expected result

- One call returns a dictionary of results for the whole batch, one entry per loading, in your order.
- `n_solve_unconverged` is 0 and `search_converged` is all `True` for every loading.
- `result["model_version"]` names the model version and data that scored the batch.
- Scoring the same loadings again, in the same batch and on the same machine, gives identical numbers:

  ```python
  r_again = m.evaluate_patterns(m.decode(X))
  print(np.array_equal(r_again["cv"], r["cv"]), np.array_equal(r_again["rpf_states"], r["rpf_states"]))
  ```

  You should see `True True`.

## Common mistakes and how to recover

| What you see | Why | What to do |
|---|---|---|
| `ToyBWRInputError: ToyBWR.decode(keys) [bwr_toy_data_764.json]: keys must have shape (P, 247); got (75, 78)` | The keys were made for one core and the model was built for another. The file name in brackets names the core that is loaded. | Make one key per candidate of the loaded core: 78 (240 assemblies), 182 (560) or 247 (764). Use `m.n_cand`. |
| `cost` and `n_fresh` are all 0 | You called `evaluate_loading` without `fresh`. | Pass `fresh`, or `cost` and `n_fresh`. |
| `ToyBWR.evaluate_patterns(pat) [bwr_toy_data.json]: loading 3 loads candidate 12 at positions 7 and 22` | A loading uses the same candidate twice. | Use each candidate at most once per loading. `decode` always gives valid loadings. |
| `ToyBWR.evaluate_loading(E0) [bwr_toy_data.json]: exposure 15000 GWd/t at loading 2, position 0 gives non-positive k-inf for type A; exposures are in GWd/t (was MWd/t passed?)` | Exposures were given in MWd/t. | Divide by 1000; exposures are in GWd/t. |
| `n_solve_unconverged` above 0, or a `False` in `search_converged` | A solve or rod search for that loading did not converge. | Treat that loading's numbers with care; see section 5. |
| A loading's power-shape numbers differ slightly between two runs with different batches | The batch effect (section 15.2). | Compare loadings scored the same way; rescore final candidates one at a time. |
| Results from two runs carry different `model_version` values | They come from different model versions or data. | Do not compare them together; rerun the older results on the current version. |
| `No module named toybwr` | Python was not started in the repository root. | Change to the repository root and start again. |

For every error message, see section 7.

# Appendix B. UC-002: Run the reference loading from the command line

## Goal

You want to see the model's numbers for a data file's reference loading without writing any code.

## Prerequisites

- The required packages are installed (section 1, step 1).
- A terminal is open in the repository root.

## Steps

1. Run:

   ```
   python -m toybwr --reference
   ```

2. Check the output. You should see:
   - on the error stream, one line `model: <identifier>`;
   - on standard output, the header `pattern  L_EFPD  shortfall  n_fresh  cost_M$  PBPR    RPFmax   SDM     cv` and one row, numbered 0. **PENDING (value, T-M4.8-7):** the 2.0.0 row.

   The command exits with code 0.
3. For another core, add `--data`:

   ```
   python -m toybwr --reference --data toybwr/data/bwr_toy_data_764.json
   ```

4. To see only the version identifier, run `python -m toybwr --version`.

## Expected result

One table row for the reference loading, with cycle length (EFPD), shortfall (EFPD), number of fresh bundles, fresh cost (M$), peak bundle power ratio, peak relative power, SDM (Δk) and constraint violation, and the identifier of the model and data that produced it. The numbers match those quoted in the manual for the same model version.

## Common mistakes and how to recover

| What you see | Why | What to do |
|---|---|---|
| `No module named toybwr` | The terminal is not in the repository root. | Change to the repository root. |
| `No module named numpy` | The required packages are not installed. | Run `python -m pip install -r requirements.txt`. |
| `error: FileNotFoundError: [Errno 2] No such file or directory: '...'`, exit code 2 | The path after `--data` is wrong. | Check the path; it is relative to the folder you run from. |
| `error: ToyBWRInputError: my_core.json has no reference_pattern`, exit code 2 | Your own data file has no reference loading. | Use `--random` or `--keys`. |
| `python -m toybwr: error: argument --random: not allowed with argument --reference` | Two ways of choosing loadings were given. | Use one of `--reference`, `--keys` and `--random`. |
| The `model:` line is missing from your saved output | You redirected only standard output. | Save the identifier separately with `python -m toybwr --version`. |

# Appendix C. UC-003: Switch to the 560- or 764-assembly core

## Goal

You want to run the same work on a larger core.

## Prerequisites

- You can build and evaluate the model on the 240-assembly core (section 2 and Appendix A).

## Steps

1. Build the model from the larger core's data file:

   ```python
   m = toybwr.ToyBWR(toybwr.core_data_path(560))
   print(m.n_cand, m.n_pos)
   ```

   You should see `182 140`.

2. Size your keys from the model, not from fixed numbers:

   ```python
   keys = np.random.default_rng(0).random((3, m.n_cand))
   r = m.evaluate_patterns(m.decode(keys))
   print(r["rpf_states"].shape, r["model_version"])
   ```

   You should see `(3, 8, 140)` and an identifier whose 12 hash characters differ from those of the 240-assembly core.

3. On the command line, add `--data toybwr/data/bwr_toy_data_560.json` (or `_764.json`) to any command.

## Expected result

Results sized for the larger core: 182 candidates and 140 positions for 560 assemblies, 247 and 191 for 764. The identifier names the larger core's data file.

## Common mistakes and how to recover

| What you see | Why | What to do |
|---|---|---|
| `ToyBWR.decode(keys) [bwr_toy_data_560.json]: keys must have shape (P, 182); got (3, 78)` | The keys were sized for the 240-assembly core. | Use `m.n_cand` for the number of keys. |
| `core_data_path(n_assemblies): n_assemblies must be 240, 560 or 764; got 300` | No core of that size is released. | Use 240, 560 or 764. |
| Power-shape results shift slightly between batches | The batch effect is larger on these cores (section 15.2). | Compare loadings scored the same way; rescore final candidates one at a time. |
| Results of two cores mixed in one comparison | Different cores give different identifiers. | Compare results of one core at a time. |

# Appendix D. UC-004: Confirm the model is healthy before a comparison

## Goal

Before you compare optimizers, or new results with old ones, you want to know that your installation runs the released model and gives the released numbers.

## Prerequisites

- The required packages are installed, including pytest (section 1, step 1).
- A terminal is open in the repository root.

## Steps

1. Run the whole suite:

   ```
   python -m pytest tests
   ```

2. Read the last line. You should see only passed and skipped tests, and no failures or errors. **PENDING (value, T-M4.8-7):** the counts and run time for 2.0.0.
3. If you use the model without the GA code, run `python -m pytest toybwr/tests` instead.
4. Read the version identifier of the model you will use: `python -m toybwr --version`. Check that `m.data_is_released` is `True` for each model you build.

## Expected result

Every test passes. Your results will carry the released identifier, without `.local` or `.modified`.

## Common mistakes and how to recover

| What you see | Why | What to do |
|---|---|---|
| `... differs from the released data file used for the baseline ...` | A released data file was changed. | Restore it (section 9, "A released data file was changed"). |
| `ssga/data/<file> differs from toybwr/data/<file> (the canonical file) ...` | The two copies of a data file differ. | Restore the released copy of each named file (section 9, "The two copies of a data file differ"). |
| `... largest difference <d> exceeds the lock tolerance <t>; numpy <a> for the baseline, numpy <b> for this run` | Your numpy version differs from the baseline's, or the code was changed. | Install the baseline's numpy version, or restore the code (section 9, "Your numbers differ from the released numbers"). |
| `Interrupted: N errors during collection` | numpy is not installed. | Run `python -m pip install -r requirements.txt`. |

# Appendix E. UC-005: Inspect one design in detail

## Goal

You have one loading you care about, for example the best one an optimizer found, and you want to see why it scores as it does.

## Prerequisites

- You have the loading as keys, as candidate ids, or as fuel types and exposures.

## Steps

1. Evaluate the loading on its own, as a batch of one (section 3.4). For the reference loading: `r = m.evaluate_patterns(m.reference_pattern)`.
2. Check the diagnostic keys (section 5.2).
3. Read the cycle history, the rod positions and the shutdown margin parts, as in section 10, steps 2 and 3.
4. Draw core maps of the power, exposure or Haling target, as in section 10, step 4.
5. Check which states count toward the thermal limit with `r["n_lim"]` (section 5.1).

## Expected result

For each state: hot all-rods-out k-eff, rodded k-eff, rod-search parameter, rodded bundle powers and exposures; the beginning-of-cycle all-rods-out power and the Haling target; the peak relative power; the stuck-rod k-eff and the reactivity rise; and the two diagnostic keys.

## Common mistakes and how to recover

| What you see | Why | What to do |
|---|---|---|
| Results have a leading dimension of 1, for example `r["L_efpd"]` is `[701.]` | A single loading is a batch of one; results keep the batch axis. | Index with `[0]`, for example `r["L_efpd"][0]`. |
| A map looks scrambled | The per-position results are in the order of `m.nodes`, not row by row of a square. | Place them with `m.nodes`, as in section 10, step 4. |
| `p_haling` is `None` | The data file's rods are not ranked by the Haling target (`control.rank_by`). | Use a released data file, or another map. |
| The power shape differs slightly from the same loading inside a batch | The batch effect (section 15.2). | For one design, use the batch-of-one numbers. |

# Appendix F. UC-006: Find where a model input comes from

## Goal

You want to know where a number in the model comes from and how far to trust it.

## Prerequisites

- You know which input you are asking about, or its key in a data file.

## Steps

Follow section 11.

## Expected result

For the input: its value in version 2.0.0, a published source or "assumed, no published source found", the reasoning, a verdict and a grade of evidence. For the hot blade worth, the bundle power limit and the diffusion parameters, an appendix of the manual gives more detail.

## Common mistakes and how to recover

| What you see | Why | What to do |
|---|---|---|
| The data file holds a value that differs from the manual's table | The file is not a released one, or it belongs to another model version. | Check `m.data_is_released` and `m.version`. The manual quotes version 2.0.0. |
| An input you are looking for is not in the table | The table lists the key inputs and model-form choices, not every number. | Read the data file's key and the manual's physics section. |

# Appendix G. Glossary

Terms marked **(GA code)** concern only the GA code's way in to the model. They appear in the user guide's glossary appendix and are left out of the manual's, so that the manual stays independent of any one optimizer.

| Term | Definition (plain language) | Example |
|---|---|---|
| Adapter (`ssga.bwr_toy`) (GA code) | The GA-side module through which GA code reaches the model. It holds no model code of its own: it hands GA code the model's objects under their old names, and it holds the GA glue. | `ssga.bwr_toy.ToyBWR is toybwr.ToyBWR` gives `True`. |
| Albedo (α) | The fraction of neutrons leaving the core at its edge that are sent back in. 1 is a perfect mirror; 0 sends nothing back. | The model uses 0.85. |
| Batch (P) | The loadings you pass to the model in one call. P is their number, 1 or more. A GA calls its batch a population. | P = 1 for an optimizer that scores one loading at a time. |
| Batch dependence (batch effect) | A loading's results changing slightly with the other loadings evaluated in the same call. | Up to about 1 × 10⁻³ on relative powers on the 764-assembly core (see "Known limits"). |
| Batch of one | A single loading passed as a one-dimensional array and treated as a batch with one row. Results keep the batch axis. | `m.decode(keys[0])` gives shape (1, 60). |
| Before/after report | The comparison of old and new model outputs that the customer receives for each approved change that moves numbers. | |
| Blade worth (hot, cold) | How much a fully inserted control blade lowers the k-inf of the assemblies next to it, as a Δk on k-inf. "Hot" is at operating conditions (about 45% void); "cold" is at shutdown. | Hot 0.22; cold 0.16. |
| Calculation notebook | A rerunnable record of a calculation, kept in `build/calcs/`, that anyone can rerun to get the same numbers. | CALC-005 reproduces the hot blade worth. |
| Candidate | One bundle of the inventory that the model can load into the core. | The 240-assembly core has 78 candidates for 60 positions. |
| Chebyshev acceleration | A way of combining successive power-iteration results so that the solve converges in far fewer steps. It needs an upper bound on the dominance ratio. | |
| CMFD (in this project) | Short for coarse-mesh finite difference. Here it means only the model's plain coarse-mesh finite-difference diffusion solve. It is not the CMFD acceleration method of Smith (1983). | |
| Coarse-mesh error | The difference between the model's answer with one node per assembly and the exact answer to the same diffusion equation. | About 81 pcm in k-eff on a two-zone test core; +57 to +84 pcm on the released cores' reference loadings. |
| Coarse-mesh finite-difference diffusion solve | The model's way of finding k-eff and the power shape: one node per assembly, one energy group, two dimensions, neighbours coupled by a plain finite-difference term, no nodal correction. | |
| Context (of a message) | The first part of an error message, before the colon: the data file and key, or the function and argument, where the problem is. | `ToyBWR.decode(keys) [bwr_toy_data.json]` |
| Control cell | The 2 × 2 block of assemblies around one cross-shaped control blade. In the model, each assembly of a rodded control cell takes the full blade worth. | |
| CPR, MCPR, OLMCPR, SLMCPR | Critical power ratio (critical power over actual power); its minimum over the core; the operating limit on that minimum; the safety limit. | OLMCPR about 1.44 for GE-14-class fuel. |
| Critical power | The bundle power at which boiling transition begins on the fuel rods, for the bundle's flow and conditions. | |
| Data file | A JSON file that holds every number that describes one core (240, 560 or 764 assemblies). | `toybwr/data/bwr_toy_data.json` |
| Data hash | A fingerprint (SHA-256) of a data file's numbers and settings, leaving out its `about` text. Any change of a value gives a different hash. | The 12 characters after `+data.` in a version identifier. |
| Diagnostic keys | The two result keys that say whether each loading's solves and rod searches converged. | `n_solve_unconverged`, `search_converged` |
| Differential rod worth | The reactivity a control rod removes per unit length of insertion at a given position. | |
| Diffusion area (L²) | D divided by Σa in one-group theory. It measures how far a neutron spreads before it is absorbed; larger means more leakage. | Hot: 1.3 / 0.013 = 100 cm². |
| Docketed vendor licensing document | A report a fuel or reactor vendor files with the NRC for a licensing action. A primary source for design data, but not peer reviewed and not an NRC endorsement of each value. | R47, R48, R49 |
| Dominance ratio | A number between 0 and 1 that measures how quickly the flux iteration of a solve settles. The closer it is to 1, the more iterations the solve needs. | Up to about 0.999 on some rodded loadings of the 764-assembly core. |
| EFPD | Effective full-power days: the length of a cycle counted as days at full power. | The target cycle length is 620 EFPD. |
| Eigenvalue solve | One calculation of k-eff and the flux shape for a loading at one depletion state. One evaluation makes many of them. | |
| Evaluation-time check | A check that runs each time you call a checked function. | The shape check of `decode`. |
| Evidence grade | How strong the evidence for a model input is: Strong (several independent sources agree), Moderate (one good source) or Weak (indirect or dated sources, or none). | The boundary albedo: Weak. |
| Exception | Python's way of stopping a call with an error. Each exception has a class (its kind) and a message. | `ToyBWRInputError` |
| Feasible | A loading with a constraint violation (`cv`) of 0: it meets both the bundle power limit and the shutdown margin limit. | |
| Final version | The one model version released to users, on the numbers of the last internal step. | 2.0.0 |
| Fine-mesh answer | The result of the same diffusion problem solved with each assembly split into many small nodes, used as the accurate reference when measuring the error of one node per assembly. | 8 × 8 sub-nodes per assembly, extrapolated. |
| GA glue (GA code) | The parts that exist only to serve the GA harness: the shared model `model()`, the ready-made problems BWR-cost and BWR-margin, and `register`. They stay with the GA code. | |
| Guarded copy | A file kept in two places, with a test that fails if the two ever differ by one byte. | `ssga/data/bwr_toy_data.json` and `toybwr/data/bwr_toy_data.json` |
| Haling target | A power shape that stays constant over the cycle. The model inserts control rods where the power most exceeds it. | The result key `p_haling`. |
| Import isolation | The rule, checked by a test, that the model package never loads any GA code. | |
| Integral rod worth | The total reactivity a control rod removes when inserted to a given position. | |
| Internal version (step) | A model version on the developers' branch that brings in one approved change, with its own identifier, baseline and report. It is not released to users. | `2.0.0-dev.1` |
| Iteration cap | The largest number of iterations one eigenvalue solve may make. | 5000 |
| k-eff | The neutron multiplication of the whole core, with leakage. | |
| k-inf | The neutron multiplication of one assembly type in an infinite lattice, with no leakage. | |
| Keys (random keys) | An encoding of a loading as a real vector, one number per candidate, for optimizers that search a continuous space. Sorting the keys decides which candidates are loaded and where. | A (P × 78) array for the 240-assembly core. |
| Kendall tau | A measure of how well two orderings of the same items agree: 1 is the same order, 0 no relation, −1 the reverse order. | 0.94 between the 1.0.0 and 2.0.0 orders of 300 loadings on the 240-assembly core. |
| Krylov solver | An eigenvalue solver that builds its answer from a growing set of repeated operator products. | The batched Lanczos solver the developers timed. |
| Lattice calculation | A calculation of one fuel assembly with mirror boundaries, standing for an infinite array of identical assemblies. | R8, R9 |
| Load-time check | A check that runs once, when you build a model from a data file. | The JSON and missing-key checks. |
| Loading (loading pattern) | One arrangement of fuel bundles in the core: which candidate sits in each position. | The data file's `reference_pattern`. |
| Lock tolerance | The largest difference the regression lock accepts for one output. It is much tighter than the reproducibility limit. | 1 × 10⁻⁷ on k-eff. |
| Manual | The reference description of the model package `toybwr`, for any optimizer. | `docs/bwr-toy/manual/bwr-toy-manual.md` |
| Mesh refinement | Splitting each node into smaller ones to see how the answer changes as the mesh gets finer. | Halving the node size cuts the model's error to about a quarter. |
| MFLCPR | Maximum fraction of limiting CPR: the operating limit divided by the bundle's CPR, at the most limiting bundle. 1.0 means at the limit. | 0.874 in a sample core edit. |
| Migration area (M²) | The two-group counterpart of the diffusion area. It also counts the distance a neutron travels while slowing down. | 55 cm² for the IAEA benchmark fuel. |
| Model version | The version number of the model's code and physics, in MAJOR.MINOR.PATCH form. | `toybwr.MODEL_VERSION` gives `"2.0.0"`. |
| Nodal method | A solver that represents the flux shape inside each assembly-size node with polynomials or analytic functions, giving near-fine-mesh accuracy with one node per assembly. | NEM, ANM |
| Node | One cell of the diffusion calculation, with one flux value. The model uses one node per assembly. | |
| Node-average (bundle) power | The relative power of one assembly, averaged over the assembly. The model computes only this, not pin powers. | |
| Optimizer-neutral | Describing and building the model so that any search method can use it, with no GA terms or GA state. | |
| Package | A folder of Python code that you import by name. | `import toybwr` |
| Paired timing | Timing the old and new methods one right after the other, many times, alternating which goes first; the median of the ratios is reported. | |
| pcm | One hundred-thousandth (0.00001) of k-eff. | 81 pcm is 0.00081 in k-eff. |
| Peak bundle power ratio (PBPR) | The peak bundle power over the counted states of the cycle, divided by the 9.0 MWt bundle power limit. Above 1 breaks the limit. | The result key `pbpr`. |
| Peaking allowance | A bundle power limit divided by the core-average bundle power. | 9.0 / 4.6 = 1.96. |
| Per-loading convergence | Each loading's solves stop on that loading's own convergence test, so its numbers do not depend on the rest of the batch. Not in version 2.0.0. | |
| Power iteration | A solve that repeats a flux update until the flux stops changing. | |
| Pre-release identifier | A version such as `2.0.0-dev.1` that sorts before `2.0.0` and is marked as not final. | |
| Provenance table | The manual's table that gives, for each key model input, its value, its source and how strong the evidence is. | "Where the model inputs come from" |
| Rank flip | Two loadings whose order under an objective changes when they are scored in a batch instead of alone. | |
| Re-export (GA code) | A name in one module that is the very same object as a name defined in another module. | `ssga.bwr_toy.ToyBWR is toybwr.ToyBWR` |
| Rebinding (monkeypatching) | Assigning a new object to a name in a module, or to an entry of a table in a module, while a program runs. | `toybwr.model._SOLVERS["cheb-v0"] = my_wrapper` |
| Regression baseline | The stored outputs of one model version for a fixed set of loadings. Later runs are compared with it. | |
| Regression lock | The test that evaluates every stored loading again and compares each output with the regression baseline. It fails if any output differs by more than its tolerance. | |
| Relative assembly power | An assembly's power divided by the core-average assembly power. | 1.0 is an average assembly; an error of 0.036 is 3.6% of an average assembly's power. |
| Released data file | A data file whose content is exactly that of one of the data files shipped with the model version, whatever its name or folder. | `m.data_is_released` is `True`. |
| Repository root | The top folder of the repository, the one that holds `toybwr/`. Run every command from there. | |
| Reproducibility limit | The largest difference the model allows between two installations for one output. | 1 × 10⁻⁵ on k-eff. |
| Richardson value | An estimate of the infinitely-fine-mesh answer, made by extrapolating from the answers on two meshes, one with nodes half the size of the other. | R(4, 8): from 4 × 4 and 8 × 8 nodes per assembly. |
| Rod search | The search, at each depletion state, for the control-rod insertion that makes k-eff equal the critical value. | The result key `rod_x`. |
| Round-off level | Differences no larger than the regression lock's tolerance, the size of floating-point rounding. | |
| Shutdown margin (SDM) | How far below critical the cold core is with the highest-worth control rod stuck out, in Δk. | The limit is 0.01 Δk. |
| Single precision | Storing numbers with about 7 significant digits instead of about 16. Faster but less exact. | |
| Solve method | The numerical procedure that finds k-eff and the flux of the coarse-mesh problem. Changing it does not change the problem being solved. | Power iteration with Chebyshev acceleration. |
| Speed-up | Old median time divided by new median time for the same batch on the same machine. | 1.5× means the new method takes two thirds of the time. |
| Test suite | The set of automatic tests that comes with the repository. You run it with `pytest`. | `python -m pytest tests` |
| `toybwr` | The Python package that holds the toy BWR model, its data files, its tests and its command line, separate from the GA code. | `python -m toybwr --reference` |
| `ToyBWRInputError` | The class of every input error the model raises. It is a kind of `ValueError`, so code that catches `ValueError` also catches it. | `except ToyBWRInputError as e:` |
| Unchecked function | A function that does not check its inputs, because it runs many times in each evaluation. | `haling_shape` |
| Unconverged solve | A solve that reached the iteration cap while its result was still changing by more than its tolerance. | Counted in `n_solve_unconverged`. |
| Top-10% overlap | The share of the best tenth of the items under one ordering that is also in the best tenth under another. | 26 of 30. |
| User guide | The how-to document for the model, with code that runs. It is the one document that shows the GA code's way in. | `docs/bwr-toy/user-guide/bwr-toy-user-guide.md` |
| Verdict | How well published sources back a model input: Supports, Roughly supports or Does not support. | The hot diffusion coefficient: Roughly supports. |
| Version identifier (version stamp) | A short text string that names the model version and the content of the data file behind a result, with `.local` for a data file that is not released and `.modified` for settings changed after the model was built. | `bwr-toy-2.0.0+data.<12 hex>` |
| Void fraction | The share of the coolant volume that is steam. | The hot k-inf curves are for about 45% void. |
| Warm start | Beginning a solve from an earlier flux instead of a flat guess. | |
| Wrapper | A function that you put in place of another one. It does something extra, such as counting its calls, and then calls the original function and returns its result unchanged. | A function that counts the model's eigenvalue solves. |
