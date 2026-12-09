---
id: DOCS-USER-GUIDE
type: docs
author_role: writer
milestone: MC-02
version: 14
status: draft
owner: team
inputs: ["F-0830 (T-MC02-6c, routed under D-0055)", "D-0055 (T-MC02-6b): F-0841 to F-0845, F-0867, F-0869, F-0873", "D-0050 (T-MC02-6)", "D-0051", "D-0052", "D-0053", "SPEC-BEH-001 (v5.9)", "SPEC-COMP assembly-loadings (v1.1)", "SPEC-COMP cycle-extrapolation (v1.1)", "build/notes/T-MC02-3.md", "CALC-020 (results)", "CALC-021 (results)", "DOCS-GLOSSARY (v13)", "CALC-014 (v2)", "CALC-015 (v1)", "CALC-006 (v5)", "CALC-012 (v5)", "SPEC-COMP-M4.13-CELLS (v1)", "SPEC-TECH-001 (v7.18: 12.1.2)", "DOCS-GLOSSARY (v7)", "D-0035 (T-M4.8b-7: control cells, SDM, five-map wording)", "log/decisions.md (rows 18 to 20)", "build/prototypes/cells/NOTE-T-M4.13-3.md", "D-0032 (F-0360 item 3, F-0361, F-0362 items a1 to a4 and c)", "tests/D-0032-te-notes.md", "SPEC-TECH-001 (v7.16: 12.1.2)", "D-0031 (decision #17, option (0): 15.1; draft box removed)", "log/decisions.md (row 17)", "D-0029 (Writer task items 2 and 3; NOTE-F-0335 v2 relay)", "build/notes/F-0335.md (NOTE-F-0335 v2)", "build/prototypes/F-0335/logs (v2)", "findings/F-0343 (Team Lead ruling)", "SPEC-TECH-001 (v7.13: 7.4)", "DOCS-GLOSSARY (v4)", "D-0028 (Writer task items 1 to 3: F-0339, F-0335, F-0341)", "DOCS-GLOSSARY (v3)", "build/notes/F-0335.md (NOTE-F-0335 v1: message texts)", "build/prototypes/F-0335/logs", "D-0027 (T-M5-5: F-0332; F-0333 items B-2 to B-4, B-6 to B-8)", "build/notes/F-0332-lock-messages.md (NOTE-F-0332-LOCK-MESSAGES v1)", "reviews/BETA-WALK-M5 (test counts)", "D-0024 (Writer task items 1 to 3: F-0307 items 3 and 4; T-M4.8-7)", "CALC-014 (v1)", "CALC-009 (v1.1, Step 8)", "CALC-006 (v4.4)", "SPEC-TECH-001 (v7.9: 6.6.1)", "findings/F-0307 (items 3 and 4)", "DOCS-GLOSSARY (v2)", "docs/bwr-toy/manual/bwr-toy-manual.md (workspace copy of D-0023: sections 8.3, 8.4, 12)", "D-0022 (Writer task item 2: T-M4.8-5)", "SPEC-COMP-M4.8-DOCS (v1: sections 2 to 7)", "SPEC-BEH-001 (v5 draft: sections 3 to 17)", "SPEC-TECH-001 (v7.6: 3, 9.5, 9.11, 12, 13)", "DOCS-FRAG-M4.1-health-check (v5)", "DOCS-FRAG-M4.2-coarse-mesh-error (v2)", "DOCS-FRAG-M4.3-errors (v3)", "DOCS-FRAG-M4.4-version (v2)", "DOCS-FRAG-M4.7-provenance-and-rationale (v5: Part 2, Part 5.2)", "DOCS-FRAG-M4.8-batch-dependence (v3)", "DOCS-FRAG-M4.8-UC-001 (v1)", "DOCS-FRAG-M4.10-package (v4)", "DOCS-FRAG-M4.5-hot-worth (v1)", "DOCS-GLOSSARY (v1)", "TEST-RES-DOC-CHECKS (v3)", F-0024, F-0292, F-0294, "docs/bwr-toy/manual/bwr-toy-manual.md (Tables 6 and 7, as of the repository head)"]
visible_to: [team-lead, liaison, architect, planner, engineer, test-engineer, qa-reviewer, writer, researcher, beta-tester, release-manager]
---

# Toy BWR core model: user guide

The purpose of this guide is to show you how to use the toy BWR core model, the Python package `toybwr`: how to build a model, score loadings, read every result with its unit, record the version, handle errors and check that the model is healthy.  Every step has code that runs as written.

The guide is for anyone who drives the model from an optimizer: a GA, simulated annealing or any other search method.  Sections 1 to 12 apply to every optimizer.  Section 13, "From GA code", is for code that reaches the model through the GA code's module `ssga.bwr_toy`.  For the physics, the sources of every input and the research behind them, see the manual, `docs/bwr-toy/manual/bwr-toy-manual.md`.  To read, check or change the code itself, see the programmer's manual, `docs/bwr-toy/programmers-manual/bwr-toy-programmers-manual.md`.

This guide describes model version **2.2.0**.

**Terms used in this guide.**  The glossary (Appendix G) defines every term.  These come up on almost every page:

- **Loading:** one arrangement of fuel bundles in the core: which bundle sits in each position.
- **Candidate:** one bundle of the inventory that the model can load.  The 240-assembly core has 78 candidates for 60 positions of a quarter core.
- **Batch:** the loadings you pass to the model in one call.  **P** is the number of loadings in the batch, 1 or more.  Scoring one loading at a time is a normal way of working.
- **Keys:** an encoding of a loading as a real vector, one number from 0 to 1 per candidate, for optimizers that search a continuous space.  The model's decoder turns keys into loadings.
- **Repository root:** the top folder of the repository, the one that holds `toybwr/`.  Run every command in this guide from there.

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
         0   717.4       0.0       24    28.80   1.296   2.536  0.0141  0.296
   ```

   These are the numbers of version 2.2.0 on the 240-assembly core, the same as those of versions 2.1.0 and 2.0.0.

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

   After each evaluation, check the two diagnostic keys: `n_solve_unconverged` should be 0 and `search_converged` should be all `True` for every loading.  If not, that loading's numbers rest on a solve or rod search that did not converge (see "Diagnostic keys", section 5.2).

5. Run the model's own tests:

   ```
   python -m pytest toybwr/tests
   ```

   You should see a last line with only passed and skipped tests, and no failures or errors.

**If Python says `No module named toybwr`,** Python cannot see the repository root.  If you typed the command or started Python yourself, you are not in the repository root: change to it and run again.  If you ran a script stored outside the repository, Python looks for `toybwr` in the script's own folder, not in the folder you are in.  Run the script with the repository root on `PYTHONPATH`, for example in a POSIX shell (bash, zsh):

```
PYTHONPATH=/path/to/repository python /path/to/script.py
```

Or keep the script in the repository root.  **If it says `No module named numpy` or `No module named pytest`,** do step 1 first (section 9, "Before you start", shows the full messages).

# 2. Build a model

**What you need.**  Python 3, numpy and scipy (step 1 of the quick start installs them).  Start Python in the repository root.  To import `toybwr` from a script stored outside the repository, run the script with the repository root on `PYTHONPATH` (`PYTHONPATH=/path/to/repository python /path/to/script.py` in a POSIX shell), or keep the script in the repository root (section 1).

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

With no argument, `ToyBWR()` uses the 240-assembly data file, `toybwr/data/bwr_toy_data.json`.  Its path is `toybwr.DATA_PATH`.  To use another core, pass the path of its data file (section 4):

```python
m560 = ToyBWR("toybwr/data/bwr_toy_data_560.json")
```

What importing and building do:

- `import toybwr` builds no model and opens no data file.  A model is built only when you call `ToyBWR(...)`.
- Building a model reads and checks the data file once.  A bad file stops with a message (section 7.3).
- The model keeps no state between your calls.  Therefore, two calls with the same loadings give the same numbers.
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
| `m.fresh_types` | The fuel types that may be loaded fresh on this problem, sorted: `["A", "B"]` unless you choose others (section 2.1). |
| `m.n_steps` | The depletion window of this problem, in steps: 7 with the shipped data files, or 11 when your choice of fresh types holds a library type (section 2.2).  The data file's own value is `m.data["cycle"]["n_steps"]`. |
| `m.nodes`, `m.mask` | The row and column of each position in the quarter core, and the map of fuel positions (section 10). |
| `m.version`, `m.data_is_released`, `m.data_path` | The version identifier, whether the data file is a released one, and its absolute path (section 6). |

## 2.1 Choose the fresh fuel types

Each data file defines 42 fuel types: A, B and the 40 types of the **fuel-type library**, 4.2 to 4.9 wt% U-235, each without gadolinia or with 2, 4, 6 or 8 wt% Gd2O3 in each of 12 gadolinia rods.  A library type has a name that says what it is: `E`, the enrichment in tenths of a percent, `G` and the Gd2O3 content in wt%.  For example, `E45G4` is 4.5 wt% U-235 with 4 wt% Gd2O3, and `E45G0` is 4.5 wt% U-235 without gadolinia.  The manual's Appendix J lists all 42 types with their curves and values, and gives the basis for the curves.

When you build a model without a choice, you get the **default problem**: the data file's own inventory, with the fresh types A and B.  To let other types be loaded fresh, give `fresh_types` when you build the model.

**In Python.**

1. Build a model with the fresh types you want:

   ```python
   from toybwr import ToyBWR

   m = ToyBWR(fresh_types=["E45G4", "E46G4"])     # two library types
   print(m.fresh_types, m.types, m.n_cand)
   ```

   You should see `['E45G4', 'E46G4'] ['A', 'B', 'E45G4', 'E46G4'] 108`.

2. To allow every type, A and B included, give `"all"`:

   ```python
   m_all = ToyBWR(fresh_types="all")
   print(len(m_all.fresh_types), m_all.n_cand)
   ```

   You should see `42 1308`.

3. To use another core, give its path as well, for example `ToyBWR("toybwr/data/bwr_toy_data_560.json", fresh_types=["E45G4"])`.

`fresh_types` takes `None` (the default problem), `"all"`, or a list or tuple of names in any order.  You may leave A and B out.  The order of the names, and `"all"` against the full list written out, make no difference.  To choose the 40 library types and not A and B, read their names from the data file (section 2.3), or write them out.

**On the command line.**  Add `--fresh-types` with `all` or names separated by commas:

```
python -m toybwr --fresh-types E45G4,E46G4 --random 2
python -m toybwr --fresh-types all --version
```

You should see the usual table, and a `model:` line whose identifier carries the selection part (section 2.4).  `--fresh-types` works with `--random`, `--keys` and `--version`, and with `--data`.  It does not work with `--reference`, because the reference loading belongs to the default problem.

## 2.2 What a choice does to the candidates

A choice of fresh types builds a new problem with its own candidates:

- **Fresh candidates first.**  For each chosen type, sorted by name, the problem holds as many fresh candidates, at zero exposure, as the data file has fresh entries in all: 30, 70 and 95 on the 240-, 560- and 764-assembly cores.
- **Then the burned candidates,** every once- and twice-burned entry of the data file, unchanged and in the same order.

Therefore:

- **The number of candidates follows from your choice,** and so does the length of a key vector: 48 + 30 = 78 for one type and 48 + 60 = 108 for two types on the 240-assembly core, and 1308 for `"all"`.  Size your keys with `m.n_cand` (section 4.3).
- **One chosen type can fill every fresh position that the default problem can fill,** and several chosen types together allow more fresh assemblies than the default problem.  The fresh-fuel cost prices every fresh assembly.
- **`["A", "B"]` given explicitly is not the default problem.**  It gives 30 fresh candidates of each type (108 on the 240-assembly core), not the data file's 15 of each, and its identifier carries a selection part.  Keys sized 78 are then refused with the shape message (section 7.4).  It keeps the 7-step window, but its larger number of fresh candidates lets random keys make loadings whose cycle length is extrapolated far past the window (see "A choice of A and B only and random keys" below).
- **No reference loading.**  The reference loading belongs to the default problem, so `m.reference_pattern` is `None` under a choice, and `m.reference_keys()` stops with `this model was built with fresh_types and has no reference_pattern; the reference loading belongs to the default problem`.  On the command line, `--fresh-types` cannot be combined with `--reference`.
- **The fuel-type indices.**  `m.types` holds the chosen types and the types of the burned fuel (A and B in the shipped files), sorted.  A and B sort first, so they keep the indices 0 and 1.  A choice does not change any type's physics.
- **A longer depletion window when you choose a library type.**  The **depletion window** is the number of depletion steps that one evaluation follows, each 2.5 GWd/t of core-average exposure.  When your choice holds at least one library type, the model follows the cycle for 11 steps instead of the data file's 7, so it can resolve a cycle longer than the default window instead of extrapolating it.  The default problem, and a choice of A and B only, keep the data file's 7 steps.  `m.n_steps` gives the window of a built model; the model sets it from your choice and the data file, and the data file has no key for it.

  | Problem | Window (`m.n_steps`) | Cycle length at the last state of the window | States per result (`n_steps + 1`) |
  |---|---|---|---|
  | The default problem (no choice) | 7 | 684.78 EFPD | 8 |
  | `["A", "B"]`, `["A"]` or `["B"]` | 7 | 684.78 EFPD | 8 |
  | Any choice that holds at least one library type, for example `["E45G4"]` or `["A", "E45G4"]` | 11 | 1076.09 EFPD | 12 |
  | `"all"` | 11 | 1076.09 EFPD | 12 |

  A cycle longer than that is extrapolated past the last state, with no upper limit, and the result flags it (`L_extrapolated`, section 5.1).

  The table is for the shipped data files.  A data file of your own whose fuel types have no `library` key keeps its own `cycle.n_steps` for any choice.  On a choice that holds a library type, the window is 11 steps whatever the data file's `cycle.n_steps` says, so a data file of your own with a `cycle.n_steps` larger than 11 follows fewer steps on such a choice than on its own default problem, so more of its cycle lengths are extrapolated.  The physics stays the same: a loading of A and B evaluated by fuel type and exposure gives the same numbers on a problem with an 11-step window as on the default problem for the first 7 depletion steps, and the same cycle length whenever the cycle ends within those 7 steps.  The 7-step window ends at 684.78 EFPD (7 × 2.5 GWd/t × 39.13 EFPD per GWd/t).  The model finds a cycle longer than that past the last state of the 7-step window, by extrapolation (Table 7), so the same loading can give a different cycle length on the 11-step window.  The difference is small only where the cycle ends inside the 7-step window or just past it.  For example, the reference loading of the 240-assembly core, 0.33 steps past the 7-step window, gives 717.42 EFPD on the default problem and 711.51 EFPD on a choice that holds a library type.  However, where the 7-step cycle length is extrapolated well past the window, the 11-step cycle length can be hundreds of EFPD shorter, because the extrapolation overestimates more the further it reaches (section 5.1, and the manual, Table 4-1).  The reference loading of the 560-assembly core, 4.06 steps past the 7-step window, gives 1081.68 EFPD on the default problem and 839.32 EFPD on a choice that holds a library type, and that of the 764-assembly core, 4.72 steps past it, gives 1146.28 and 870.01 EFPD.  Therefore, do not read such a drop as an effect of the library choice.  The 11-step window makes each evaluation cost up to about 1.5 times as much as a 7-step evaluation of the same loading.

**`"all"` and random keys: every cycle length is extrapolated.**  With `"all"`, the problem offers 30 fresh candidates of each of the 42 types on the 240-assembly core, which makes 1260 of its 1308 candidates fresh.  A loading made from random keys by `m.decode` takes the candidates in key order, so nearly every position gets a fresh bundle: the median is 58 of 60 positions on the 240-assembly core, 135 of 140 on the 560-assembly core and 184 of 191 on the 764-assembly core.  Such a core is still above the target k-eff at the end of the 11-step window.  Therefore, the cycle length of every such loading is extrapolated far past the window: `L_extrapolated` is `True`, and `L_efpd` is at least 1271.74 EFPD.  Such a cycle length says that the loading is very reactive, not how long its cycle is.  On the 560- and 764-assembly cores, it is expected to order such loadings only coarsely, like random loadings with A and B; the developers did not measure this ordering for `"all"` (section 5.1).  The model does not limit the number of fresh bundles.  Whatever generates your loadings must control the number of fresh bundles, for example by placing a chosen number of fresh bundles and filling the rest with burned bundles, or you can choose fewer types.

**A choice of A and B only and random keys: many cycle lengths extrapolated far past the window.**  `["A", "B"]` keeps the 7-step window, but it offers twice the fresh candidates of the default problem, so a loading made from random keys gets more fresh bundles.  With the keys `np.random.default_rng(0).random((300, m.n_cand))` on the 240-assembly core and `np.random.default_rng(0).random((10, m.n_cand))` on the larger cores, the developers got 27 to 42 fresh bundles on the 240-assembly core (18 to 28 on the default problem), 76 to 84 on the 560-assembly core (52 to 61) and 98 to 109 on the 764-assembly core (68 to 81).  Many such loadings are still above the target k-eff two steps past the end of the 7-step window, so their cycle length is extrapolated at least that far, to 880.43 EFPD or more: 39 of the 300 loadings (13%) on the 240-assembly core, and 10 of 10 on each of the 560- and 764-assembly cores.  Another seed or sample size gives somewhat different counts on the 240-assembly core.  On the larger cores, the cycle length therefore orders random loadings only coarsely (section 5.1).  The same advice holds as for `"all"`: whatever generates your loadings must control the number of fresh bundles.

**Build your loadings from the problem.**  If you write an optimizer, or adapt one, for a problem with a choice, build its loadings from the problem's own inventory (`m.n_cand`, `m.cand_type`, `m.cand_E0`, `m.cand_fresh`), for example with keys or candidate ids.  If you build loadings by fuel type and exposure instead, take the fresh choices from `m.fresh_types`, not from `m.types`, because `m.types` also holds the types of the burned fuel, and pass `fresh` so that the model checks each fresh position and prices it:

```python
import numpy as np
from toybwr import ToyBWR

m = ToyBWR(fresh_types=["E45G4", "E46G4"])
rng = np.random.default_rng(0)

# by keys: always within the problem's inventory
keys = rng.random((2, m.n_cand))
r = m.evaluate_patterns(m.decode(keys))

# by fuel type and exposure: fresh types from m.fresh_types, with fresh and cost
pat = m.decode(keys)
t, E0, fresh = m.cand_type[pat], m.cand_E0[pat], m.cand_fresh[pat]
fresh_idx = [m.types.index(name) for name in m.fresh_types]
t = np.where(fresh, rng.choice(fresh_idx, size=t.shape), t)
cost = np.array([m.data["fuel_types"][m.types[k]]["cost_Musd"] for k in t[fresh]])
cost = np.bincount(np.nonzero(fresh)[0], weights=cost, minlength=len(t))
r2 = m.evaluate_loading(t, E0, fresh=fresh, cost=cost, n_fresh=fresh.sum(axis=1))
print(r["cost"], r2["cost"], r2["model_version"])
```

You should see two costs for each call, one per loading, and the identifier with its selection part.  An optimizer written for the default problem, which takes its fresh choices from A and B, is supported on the default problem only.

## 2.3 Read the fuel-type descriptors

Every fuel-type record in the data file has the same keys, so a program outside the model can select types from the data file alone:

| Key | What it holds |
|---|---|
| `label` | A description in words, for example `"4.5 wt% U-235, 12 Gd rods at 4 wt% Gd2O3"` or `"4.5 wt% U-235, no Gd"`. |
| `library` | `true` for a library type, `false` for A and B. |
| `enrichment_wt_pct` | The U-235 enrichment, wt%. |
| `gd2o3_wt_pct` | The Gd2O3 content, wt% in each gadolinia rod: 0 for a type without gadolinia, 5.0 for A and 3.75 for B.  In a data file of version 2.1.0, it is `null` ("not stated") for A and B. |
| `n_gd_rods` | The number of gadolinia rods per assembly: 0 or 12 for a library type, 8 for A and 5 for B. |

The last three are the **descriptors**.  The model does not use them in any calculation, except to check the assembly loadings (section 2.6).  Each record also holds its two assembly loadings, `u235_kg_per_m` and `gd2o3_kg_per_m` (section 2.6).

1. Read the fuel types from a data file:

   ```python
   import json
   from toybwr import DATA_PATH

   with open(DATA_PATH, encoding="utf-8") as f:
       ft = json.load(f)["fuel_types"]

   library = sorted(t for t, r in ft.items() if r["library"])
   gd4 = sorted(t for t, r in ft.items() if r["gd2o3_wt_pct"] == 4)
   light = sorted(t for t, r in ft.items()
                  if r["gd2o3_wt_pct"] is not None and r["gd2o3_wt_pct"] < 4)
   print(len(library), gd4[:3], light[:4])
   ```

   You should see `40 ['E42G4', 'E43G4', 'E44G4'] ['B', 'E42G0', 'E42G2', 'E43G0']`.  B is in the last list, because its Gd2O3 content, 3.75 wt%, is below 4.

2. Pass the names you selected to the model, for example `ToyBWR(fresh_types=gd4)`.

**Read `null` safely in older data files.**  In the data files of version 2.1.0, `gd2o3_wt_pct` is `null` (Python `None`) for A and B, because their Gd2O3 content was not stated.  Version 2.2.0 states it, 5.0 and 3.75 wt%, from the library's burnout rule (manual, Appendix J.2).  If you read files of both versions, keep the test below.  An equality test such as `== 4` is safe, because `None` never equals a number.  An ordering test such as `< 4` needs the test `is not None` first, as in the example; without it, Python stops with a `TypeError`.  A user data file without the `library` key is read as having no library types, so use `r.get("library", False)` if you read such files.

## 2.4 The identifier's selection part

A model built with a choice of fresh types adds a **selection part** to its version identifier, right after the data part:

```
bwr-toy-2.2.0+data.ad4809074f80.types.60c2dbcdee2c
```

`.types.` and 12 characters name the set of chosen types: the start of the SHA-256 hash of the sorted names joined by commas.  Two models built with the same set of types have the same identifier, whatever the order of the names.  The default problem has no selection part.  The part appears in `m.version`, in each result's `model_version`, in `python -m toybwr --version` and in the `model:` line.  Therefore, results scored on different choices, or on a choice and the default problem, cannot be mixed by mistake (section 6).

## 2.5 Messages about the choice

A bad choice stops when you build the model, with a `ToyBWRInputError` (section 7.4 lists every message):

| Problem | Example message |
|---|---|
| Not `None`, `"all"` or a list | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types must be None, 'all' or a list of fuel-type names; got 3` |
| One name not in a list | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types must be None, 'all' or a list of fuel-type names; got 'E45G4' (put one name in a list: ['E45G4'])` |
| `"all"` written with other letter case, for example `"ALL"` | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types must be None, 'all' or a list of fuel-type names; got 'ALL' (did you mean 'all'?)` |
| A name that is not a fuel type | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types[1] 'E45G9' is not a fuel type of this data file (defined: A, B, E42G0, ..., E49G8)` |
| `"all"` in any letter case as the only name of a list, for example `["ALL"]` or `--fresh-types ALL` | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types[0] 'ALL' is not a fuel type of this data file; did you mean 'all'?` |
| `"all"` inside a list, `["all"]` | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types[0] 'all' is not a fuel type of this data file; give 'all' on its own, not in a list` |
| A fresh position with a type that is not a fresh type of the problem | `ToyBWR.evaluate_loading(fresh) [bwr_toy_data.json]: loading 0, position 5 is marked fresh with type A, which is not a fresh type of this problem (fresh types: E45G4, E46G4)` |

The message for a name that is not a fuel type lists every defined type in full, sorted; the "..." in the example only shortens it.  A longer list that holds `"all"` in any letter case, for example `["E45G4", "ALL"]`, gets that message too, because `"all"` cannot be combined with names.  A data file that defines a fuel type named, for example, `All` can still choose it.  The last message comes later, from `evaluate_loading`, when you load a fresh position with a type you did not choose.

## 2.6 Read the assembly loadings

Every fuel type has two **assembly loadings**: the U-235 and the Gd2O3 in one assembly per meter of active fuel height, in kg/m.  The **active fuel height** is the length of a fuel rod that holds fuel.  The loadings let you describe fresh fuel by what it holds, for example to compare designs by their gadolinia, rather than by type name.  They are computed for one assembly of 180 kg of uranium (`cycle.assembly_mass_tHM`), 3.81 m of active height and 92 fuel rods, the **loading basis**, which the data file gives in its section `loading_basis`.  The model treats all 92 rods as full length.  The manual, Appendix J.7, gives the formulas, the sources and the loadings of all 42 types in Table J-4.  The model does not use the loadings in any calculation, so they change no result.

1. Read the loadings of the types you need:

   ```python
   from toybwr import ToyBWR

   m = ToyBWR()
   print(m.fuel_loadings(["A", "B", "E45G4"]))
   print(m.data["loading_basis"])
   ```

   You should see:

   ```
   {'A': {'u235_kg_per_m': 1.984252, 'gd2o3_kg_per_m': 0.245299}, 'B': {'u235_kg_per_m': 1.700787, 'gd2o3_kg_per_m': 0.11349}, 'E45G4': {'u235_kg_per_m': 2.125984, 'gd2o3_kg_per_m': 0.291294}}
   {'active_height_m': 3.81, 'n_fuel_rods': 92}
   ```

2. Leave out the argument, `m.fuel_loadings()`, to get all 42 fuel types of the data file, sorted by name.  You get all 42 whatever your choice of fresh types.

3. To get the loading of each candidate, or of each position of a loading, map the fuel types onto the candidates through `m.cand_type` and `m.types`:

   ```python
   import numpy as np
   from toybwr import ToyBWR

   m = ToyBWR()
   fl = m.fuel_loadings()                                              # every fuel type, by name
   gd = np.array([fl[name]["gd2o3_kg_per_m"] for name in m.types])     # by fuel-type index
   gd_cand = gd[m.cand_type]                                           # one value per candidate
   gd_pos = gd_cand[m.reference_pattern]                               # one value per position of a loading
   print(gd_cand.shape, gd_pos.shape, gd_pos[:4])
   ```

   You should see:

   ```
   (78,) (60,) [0.11349  0.245299 0.11349  0.245299]
   ```

   The same lines work on a model built with a choice of fresh types, because `m.types` and `m.cand_type` follow the choice.  For a batch of loadings `pat` of shape (P, `m.n_pos`), `gd_cand[pat]` gives one value per position of each loading.  Use `"u235_kg_per_m"` in place of `"gd2o3_kg_per_m"` for the U-235 loading.

The values are the ones stored in the data file, as Python floats.  Each call returns new dictionaries, so changing them changes nothing in the model.  A name given twice gives one entry, and an empty list gives an empty dictionary.  The same values are in the data file itself, as the keys `u235_kg_per_m` and `gd2o3_kg_per_m` of each fuel-type record.

**Data files of version 2.1.0 have no loadings.**  Such a file still loads and gives the same results as before, with a `.local` identifier.  However, `m.fuel_loadings()` on it stops with this message:

```
ToyBWR.fuel_loadings(types) [old.json]: the data file has no assembly loadings (no loading_basis); data files before 2.2.0 have none
```

Use a data file of version 2.2.0, or compute the loadings by the formulas of the manual, Appendix J.7.

**If you edit a fuel type.**  When a data file has `loading_basis`, the model checks every loading against the type's enrichment, Gd2O3 content and Gd rod count when you build the model, within 1 × 10⁻⁶ kg/m.  If you change a descriptor, or `cycle.assembly_mass_tHM`, recompute both loadings of each type it affects, or the model stops with a message such as:

```
bwr_toy_data.json: fuel_types.A.gd2o3_kg_per_m is 0.24531, but enrichment_wt_pct 4.2, gd2o3_wt_pct 5.0, n_gd_rods 8 and loading_basis give 0.245299 (tolerance 1e-06 kg/m)
```

The message gives the value the model computed, so you can see which value is off.  A data file of your own without `loading_basis` and without any loading key is not checked for loadings.  Section 7.3 lists every message about the loadings, and section 7.4 lists the messages of `fuel_loadings`.


# 3. Evaluate loadings

You can give the model loadings in three forms.  Each call returns the same set of results (section 5), with one entry per loading, in the order you passed them.

## 3.1 By keys

`m.decode(keys)` turns a (P × number of candidates) array of keys into a (P × number of positions) array of loadings, in which each value is a candidate id.  Then evaluate them with `evaluate_patterns`:

```python
import numpy as np
import toybwr

m = toybwr.ToyBWR()
keys = np.random.default_rng(1).random((4, m.n_cand))   # 4 loadings
r = m.evaluate_patterns(m.decode(keys))
print(r["L_efpd"].shape)
```

You should see `(4,)`.

`decode` sorts the keys: it gives valid loadings for any finite keys, including keys a little outside 0 to 1.  `m.encode(pattern)` goes the other way, and `m.reference_keys()` gives keys that decode to the reference loading.

`decode` fills the positions with candidates in key order and does not limit the number of fresh bundles.  Under `fresh_types="all"`, random keys therefore load nearly every position with fresh fuel, and every such loading is still above the target k-eff at the end of the 11-step window, so its cycle length is extrapolated far past the window.  Under `["A", "B"]`, random keys also load more fresh fuel than on the default problem, so many such loadings are extrapolated two steps or more past the 7-step window; on the 560- and 764-assembly cores, every one measured was.  For `["A", "B"]`, such cycle lengths order these loadings only coarsely on the 560- and 764-assembly cores, at a Spearman rank correlation of 0.692 and 0.526, but at 0.969 on the 240-assembly core.  For `"all"`, a similarly coarse ordering is expected on the larger cores, but the developers did not measure it (section 5.1).  Whatever generates your keys or loadings must control the number of fresh bundles (section 2.2).

## 3.2 By candidate ids

If your optimizer works on loadings directly, skip the keys and pass candidate ids, one per position, to `evaluate_patterns`.  Each candidate may appear at most once in a loading:

```python
pat = m.decode(keys)            # any (P, n_pos) array of candidate ids
r = m.evaluate_patterns(pat)
```

## 3.3 By fuel type and exposure

`evaluate_loading(t, E0, fresh=None, cost=None, n_fresh=None)` takes, for each position, a fuel-type index `t` and a beginning-of-cycle exposure `E0` in GWd/t, each a (P × number of positions) array.  Use it when your loadings are not drawn from the inventory, for example in a study over several cycles.

```python
pat = m.decode(keys)
t = m.cand_type[pat]       # fuel-type index per position
E0 = m.cand_E0[pat]        # exposure per position, GWd/t
fresh = m.cand_fresh[pat]  # True where the bundle is fresh
r = m.evaluate_loading(t, E0, fresh=fresh)
print(r["cost"], r["n_fresh"])
```

You should see the fresh-fuel cost (M$) and the number of fresh bundles of each of the 4 loadings, the same as `evaluate_patterns(pat)` gives.

**Warning.**  Without `fresh` (or your own `cost` and `n_fresh`), the model does not know which bundles are fresh, which results in a fresh-fuel cost and a fresh-bundle count of zero.  Therefore, pass `fresh` whenever you score on cost.

Exposures above 70 GWd/t, carried from earlier cycles, are allowed as long as k-inf stays above 0.  Repeated fuel types and exposures across positions are allowed.

## 3.4 One loading at a time

You can pass a single loading as a one-dimensional array where the model expects a batch.  The model treats it as a **batch of one**: a batch with P = 1.

| Function | One loading as | Result |
|---|---|---|
| `decode(keys)` | `keys` with one value per candidate | a (1, number of positions) array |
| `evaluate_patterns(pat)` | `pat` with one id per position | the full result set with P = 1 |
| `evaluate_loading(t, E0, fresh, cost, n_fresh)` | `t`, `E0` and `fresh` with one value per position; `cost` and `n_fresh` as single numbers | the full result set with P = 1 |

Results always keep the batch axis.  For example, `r["L_efpd"]` has shape (1,), not a single number, and `r["rpf_states"]` has shape (1, S + 1, number of positions).  Therefore, code written for batches works unchanged.

Use one form per call: `t` and `E0` must both be one-dimensional or both two-dimensional.  A one-dimensional array of the wrong length stops with the shape message of section 7.4, which gives the expected length.

**Batch or one at a time?**  Both are normal, and scoring many loadings per call is faster per loading.  On a problem whose choice of fresh types holds a library type, the 11-step window makes each evaluation cost up to about 1.5 times as much as a 7-step evaluation of the same loading (section 2.2).  However, a loading's power-shape results can differ slightly between the two ways, and between batches (the batch effect, section 15.2).

# 4. Switch core size

The model comes with three cores: 240 assemblies (the primary core), 560 and 764.  Build the model from the data file of the core you want.

## 4.1 Get a data file by core size

`core_data_path(n)` gives the absolute path of the released data file for a core of n assemblies:

```python
import toybwr
path = toybwr.core_data_path(560)
m = toybwr.ToyBWR(path)
```

n must be 240, 560 or 764.  Any other value, including `560.0` or `True`, raises `ToyBWRInputError` with a message that lists 240, 560 and 764.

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

After you switch, the model expects keys with one value per candidate of that core, and loadings with one value per position, and it returns results sized for that core.  Use `m.n_cand` and `m.n_pos` rather than fixed numbers:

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

`evaluate_patterns` and `evaluate_loading` return a dictionary in which each key is one result.  Table 7 lists every key, with its shape and unit.  In the shapes, P is the number of loadings in the call, `n_pos` the number of core positions (60, 140 or 191), and S + 1 the number of depletion states: the beginning of the cycle and each of S depletion steps.  S is the depletion window of the problem, `m.n_steps`: 7 in every released data file, so S + 1 = 8, except on a problem whose choice of fresh types holds a library type, where S is 11 and S + 1 = 12 (section 2.2).  The data file's own value is `m.data["cycle"]["n_steps"]`.

## 5.1 Table 7: result keys

| Key | Type and shape | Unit | Meaning |
|---|---|---|---|
| `keff` | float (P, S+1) | — | Hot all-rods-out k-eff at each state. |
| `keff_rod` | float (P, S+1) | — | Hot rodded k-eff at each state; about 1 (`k_crit`, within the search tolerance) where rods are needed. |
| `rod_x` | float (P, S+1) | — | Rod-search parameter at each state. |
| `L_efpd` | float (P,) | EFPD | Cycle length. A loading still at or above the target k-eff at the last depletion state has its cycle length extrapolated past that state, with no upper limit (manual Section 4.7); see "Extrapolated cycle lengths" below this table.  If hot all-rods-out k-eff never reaches the target, the cycle length is extrapolated back from the peak k-eff with the linear-reactivity slope, 0.008 per GWd/t (manual Section 4.7), so it lies below the exposure of the peak and can be negative, for example −310.6 EFPD for a 240-assembly core loaded with type A at 40 GWd/t in every position. |
| `L_extrapolated` | bool (P,) | — | `True` where the cycle length was extrapolated past the last depletion state, `False` otherwise.  It is `False` where the cycle ended inside the window, and also where hot all-rods-out k-eff never reached the target, whose `L_efpd` is extrapolated back from the peak (see `L_efpd`).  Therefore, `False` alone does not mean a cycle length resolved inside the window. |
| `L_extrap_efpd` | float (P,) | EFPD | How far past the last depletion state the extrapolated cycle length reaches: `L_efpd` minus the exposure of the last state in EFPD, S × `cycle.dE_step_GWd_t` × 1000 × `cycle.assembly_mass_tHM` / `cycle.assembly_power_MWt`, from the data file.  With the shipped files' 2.5 GWd/t, 0.18 tHM and 4.6 MWt, that is 39.13 EFPD per GWd/t and 97.83 EFPD per step, both rounded (684.78 EFPD with the 7-step window, 1076.09 EFPD with the 11-step window).  0.0 where `L_extrapolated` is `False`. |
| `shortfall` | float (P,) | EFPD | Cycle-length shortfall below the 620 EFPD target: max(0, 620 − `L_efpd`). |
| `pbpr` | float (P,) | ratio | Peak bundle power ratio: peak bundle power over the counted states, divided by the 9.0 MWt limit. The limit is 1. |
| `rpf_max` | float (P,) | relative | Peak rodded relative power over the counted states (1 is an average bundle). |
| `sdm` | float (P,) | Δk | Cold shutdown margin with the highest-worth rod stuck out. The limit is 0.01 Δk. |
| `R` | float (P,) | Δk | Reactivity rise over the counted states, used in the SDM. |
| `k_stuck` | float (P,) | — | Cold stuck-rod k-eff, used in the SDM. |
| `cost` | float (P,) | M$ | Fresh-fuel cost (million US dollars). |
| `n_fresh` | int (P,) | count | Number of fresh bundles loaded. |
| `violations` | float (P, 2) | ratio | Normalized violations: [bundle power, SDM]. Each is 0 when its limit is met. |
| `cv` | float (P,) | ratio | Sum of the two violations. 0 means feasible. |
| `p_haling` | float (P, n_pos), or `None` when rods are not ranked by the Haling target | relative | Haling target power shape, mean 1. |
| `rpf_boc` | float (P, n_pos) | relative | All-rods-out relative power at the beginning of the cycle, mean 1. |
| `rpf_states` | float (P, S+1, n_pos) | relative | Rodded relative power at each state, mean 1. |
| `n_lim` | int (one value for the call) | count | Number of states that count toward `pbpr`, `rpf_max` and `R`. |
| `E_states` | float (P, S+1, n_pos) | GWd/t | Exposure of each bundle at each state. |
| `E_target` | float (P, n_pos) | GWd/t | Exposure of each bundle at the target cycle exposure. |
| `n_solve_unconverged` | int (P,) | count | Eigenvalue solves of this evaluation that stopped at the iteration cap before converging (section 5.2). 0 expected. |
| `search_converged` | bool (P, S+1) | — | Whether the rod search ended within its tolerance at each state (section 5.2). All `True` expected with the shipped settings. |
| `model_version` | str (one value for the call) | — | Version identifier of the model and data that produced the results (section 6). |

"Relative" means divided by the core-average bundle power, so 1.0 is an average bundle.  "—" means dimensionless.  Per-position arrays are in the order of `m.nodes` (section 10).

**Which states count.**  A cycle runs over S + 1 states, but the thermal limit and the reactivity rise count only the states up to and including the first one at or past the target exposure.  `r["n_lim"]` gives that number, for the whole call.  Therefore, `pbpr` and `rpf_max` are the peak over states 0 to `n_lim` − 1 of `rpf_states`, and `R` is the rise over the same states.  The cycle length uses every state.

**Extrapolated cycle lengths.**  A cycle that has not ended at the last depletion state is extrapolated past it, as a straight line in k-eff, first with the slope of the last step and then at least as steeply as the linear-reactivity slope.  The extrapolation overestimates the cycle length, and the further it reaches, the more it overestimates.  For the default problem on all three cores together, the median overestimate is +14, +92, +187, +300 and +370 EFPD at 0 to 1, 1 to 2, 2 to 3, 3 to 4 and 4 to 6 steps past the last state (manual, Table 4-1).  For random keys with `["A", "B"]` on all three cores together, it is +406 EFPD at 6 steps and more.  The reason is gadolinia that is still burning at the last state: once it has burned out, k-eff falls faster than the straight line predicts.

How well the extrapolated cycle lengths order loadings depends on the core and the choice:

- **The default problem.**  On the 560-assembly core, the order of the extrapolated loadings agrees with the order of their cycle lengths resolved with a long window at a Spearman rank correlation of 0.970, and on the 764-assembly core at 0.962, against 0.968 and 0.952 for the capped cycle lengths of version 2.1.0.  On the 240-assembly core, few loadings of the default problem reach past the window.
- **`["A", "B"]` with random keys.**  On the 560- and 764-assembly cores, these loadings are ordered only coarsely, at 0.692 and 0.526, although better than the 0.373 and 0.355 of the tied cycle lengths of version 2.1.0.  On the 240-assembly core, they are ordered at 0.969.
- **`"all"` with random keys.**  A choice of all fuel types also gives loadings packed with fresh gadolinia fuel, like random keys with A and B, so a similar coarse ordering should be expected on the larger cores, and the final calculation did not measure it.

What you should do:

1. Read `L_extrapolated` and `L_extrap_efpd` with `L_efpd`.  Divide `L_extrap_efpd` by 97.83 EFPD for the distance in steps.
2. Treat a flagged cycle length that reaches far past the window as a sign that the loading is very reactive, not as a predicted cycle length.  The extrapolation ranks designs; it does not predict their cycle length.
3. Use `shortfall` with confidence: it is 0 for every extrapolated loading, because the last state of the shipped windows lies past the 620 EFPD target, and it is the same as in version 2.1.0.

**Scoring results.**  The results you need for scoring are, per loading: `L_efpd` and `shortfall` (EFPD), `pbpr` (the limit is 1), `sdm` (Δk), `cost` (M$), `n_fresh`, the two normalized violations in `violations` (bundle power, then SDM) and their sum `cv`.  A loading with `cv` = 0 is feasible: it meets both limits.

## 5.2 Diagnostic keys

Each result set has two keys that tell you whether the model's solves converged for each loading.  They are additions: no other result changes because of them.

**Terms used in this section**

- **Eigenvalue solve:** one calculation of k-eff and the flux shape for a loading at one depletion state.  One evaluation makes many of them.
- **Iteration cap:** the largest number of iterations one solve may make: 5000.
- **Unconverged solve:** a solve that reached the iteration cap while its own result was still changing by more than its tolerance.
- **Rod search:** the search for the control-rod insertion that makes k-eff equal the critical value `k_crit`, at each depletion state.

| Key | Type and shape | Meaning |
|---|---|---|
| `n_solve_unconverged` | integer array, (P,) | For each loading, how many of its eigenvalue solves in this evaluation stopped at the iteration cap before converging. It counts every solve of the evaluation, hot and cold. 0 means every solve converged. |
| `search_converged` | true/false array, (P, S + 1) | For each loading and each depletion state (the same S + 1 states as `rpf_states`), whether the rod search ended within its tolerance of `k_crit`. A loading that needs no rods at a state counts as `True`. If rod control is switched off, every entry is `True`. |

P is the number of loadings in the call.

**What the values mean.**  A loading with `n_solve_unconverged` above 0, or any `False` in its row of `search_converged`, has numbers that rest on a solve or a rod search that did not converge.  Treat those numbers with care: they may not be as accurate as the numbers of other loadings.

With the shipped settings, every rod search that the developers tested reaches its tolerance.  If you switch the rod mode to "sequence", which the data file offers for testing only, a rod search can end outside its tolerance; `search_converged` then shows `False` for that state.

`search_converged` covers the main rod search of each state.  However, the extra search that the model runs to predict the next state is not in it, although the solves of that search are counted in `n_solve_unconverged`.

# 6. Record the version

Every result the model gives you carries a version identifier.  Use it to make sure you compare only results from the same model and the same data.

**Terms used in this section**

- **Model version:** the version number of the model's code and physics, for example `2.2.0`.  It follows semantic versioning: MAJOR.MINOR.PATCH.
- **Version identifier:** a short text string that names the model version and the content of the data file that produced a result.  If the data file changes, even by one value, the identifier changes.
- **Data hash:** a fingerprint of a data file's content.  The model computes it with SHA-256, a standard hash function, from the numbers and settings in the file.  It leaves out the file's `about` text, so editing only that description does not change the hash.
- **Released data file:** a data file whose content is exactly that of one of the three data files shipped with this model version, whatever its name or folder.

## 6.1 How to read an identifier

An identifier has this form:

```
bwr-toy-<model version>+data.<first 12 characters of the data hash>[.types.<12 hex>][.local][.modified]
```

For example, the 240-assembly data file of version 2.2.0 gives `bwr-toy-2.2.0+data.ad4809074f80`.  The 560-assembly file gives `bwr-toy-2.2.0+data.dcbc85aa4eff`, and the 764-assembly file gives `bwr-toy-2.2.0+data.8493e4f321f0`.  The same 240-assembly file with the fresh types E45G4 and E46G4 gives `bwr-toy-2.2.0+data.ad4809074f80.types.60c2dbcdee2c` (section 2.4).

| Part | What it tells you |
|---|---|
| `bwr-toy-` | The model. It is the same whichever way you import the model. |
| `2.2.0` | The model version. |
| `+data.` and 12 characters | Which data content was loaded. Two files with the same content give the same 12 characters. |
| `.types.` and 12 characters (optional) | The selection part: which fresh types you chose (section 2.4). The default problem has none. |
| `.local` (optional) | The data file is not a released one: you loaded your own file, or a released file that someone has changed. |
| `.modified` (optional) | The control or limit settings of the model were changed in Python after it was built. This part appears only in results, not in `model.version` (see 6.4). |

Results with different identifiers come from different models or different data.  Do not mix them in one comparison.

## 6.2 Where you can read it

| Where | How | What you get |
|---|---|---|
| The package | `toybwr.MODEL_VERSION` | The model version alone, for example `"2.2.0"`. `toybwr.__version__` is the same object. |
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

2. Check the output.  You should see one line, the identifier, for example `bwr-toy-2.2.0+data.ad4809074f80` for the 240-assembly core.  The command exits with code 0 and evaluates nothing.  Any other option except `--data` and `--fresh-types` is ignored.  With `--fresh-types`, you get the identifier of that problem, with its selection part.

If the data file cannot be loaded, the command prints one line that starts with `error:` and exits with code 2, as for any other run.

Every table run also prints the identifier, on the error stream, in a line that starts with `model:`:

```
model: bwr-toy-2.2.0+data.ad4809074f80
```

The table on standard output is unchanged, so a script that reads the table does not see this line.  However, if you redirect only standard output to a file, the identifier is not in that file.  Therefore, save it separately, for example with `python -m toybwr --version`.

## 6.4 When the identifier changes

- **A new model version.**  `MODEL_VERSION` changes, so every identifier changes.  In version 2.2.0, the data part also changes on every core, because the data files now hold the assembly loadings.  A data file of version 2.1.0, loaded by version 2.2.0, gives the same results but ends with `.local`.
- **A changed data file.**  If any number or setting in a data file changes, its data hash changes, so the 12 characters change.  If the file is no longer a released one, the identifier also ends with `.local`.  This holds whether you change a released file or make your own copy.  If a released file in the repository is changed, the test suite also fails and names the file (see section 9, "A released data file was changed").
- **A choice of fresh types.**  A model built with `fresh_types` adds the selection part, so results scored on different choices, or on a choice and the default problem, carry different identifiers.
- **Settings changed in Python.**  If you change `m.ctl` (the control settings) or `m.lim` (the limit settings) of a built model, each result from that model gets `.modified` at the end of `result["model_version"]`.  `m.version` does not change, because it describes the model as built.  However, changes to other attributes, such as the fuel tables, are **not** detected.  Therefore, if you change those, do not rely on the identifier to show it.

Moving or renaming a data file does not change its identifier, because the model recognizes a released file by its content, not by its name or folder.

## 6.5 Save the identifier with every result

When you save results, save the identifier with them:

- Save `result["model_version"]` with each saved result.  It is always correct, including when settings were changed.
- Or, if you never change `m.ctl` or `m.lim`, save `m.version` once per run.
- If you scored on a choice of fresh types, also save `m.fresh_types` (or the `--fresh-types` value of the command line).  The identifier's selection part tells two choices apart, but you cannot read the fuel types back from it.

To check a saved identifier against a choice, compute the selection part with the rule of section 2.4:

```python
import hashlib
print(hashlib.sha256(",".join(sorted(m.fresh_types)).encode()).hexdigest()[:12])
```

For `m = toybwr.ToyBWR(fresh_types=["E45G4", "E46G4"])` you should see `60c2dbcdee2c`, the 12 characters after `.types.` in the identifier.  If they differ, the result was scored on another choice.

Later, before you compare saved results, check that they carry the same identifier.  If they do not, compare them only after rerunning them on the same model version and data.

GA scripts in this repository save the identifier for you, and `benchmarks/analyze.py` refuses to mix results from different identifiers unless you tell it to (sections 13.7 and 13.8).

# 7. Handle errors

When you give the model a bad input, it stops the call and raises an error with one message.  The message says where the problem is, what is wrong, what it received and what is allowed.  The model checks its inputs before it computes anything.  Therefore, a bad call never returns partial or wrong numbers.

**Terms used in this section**

- **Exception:** Python's way of stopping a call with an error.  Each exception has a class (its kind) and a message.
- **`ToyBWRInputError`:** the class of every input error the model raises.  It is a kind of `ValueError`, so code that catches `ValueError` also catches it.
- **Load-time check:** a check that runs once, when you build a model from a data file.
- **Evaluation-time check:** a check that runs each time you call a checked function, such as `decode` or `evaluate_patterns`.
- **Context:** the first part of a message, before the colon.  It names the data file and key, or the function and argument, where the problem is.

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

For a data file, the context is the file's name and the key, for example `bwr_toy_data_560.json: diffusion.hot.albedo`.  For a function call, it is the function and argument, followed by the data file's name in brackets, for example `ToyBWR.decode(keys) [bwr_toy_data.json]`.  The file name has no folder, so a message reads the same for a file in either data folder.

## 7.3 Data file errors (when you build a model)

These come from `ToyBWR(path)`.  The model checks the file once, in this order: it opens, it is valid JSON, its sections and keys are there, and each value is of the right kind and range.  It stops at the first problem.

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
| Inventory | `bwr_toy_data.json: inventory[17].type 'C' is not a defined fuel type (the inventory may use: A, B)` | Each bundle's `type` must be a fuel type defined in `fuel_types` and not a library type; the list names the types the inventory may use.  `batch` must be a non-empty text; `exposure` from 0 to 70 GWd/t; `id` equal to its place in the list, counting from 0. |
| Inventory with a library type | `bwr_toy_data.json: inventory[17].type 'E45G4' is a library type; the data file's inventory uses non-library types only` | Use A or B (or another type without `"library": true`) in the inventory.  Library types enter a problem only as fresh types chosen with `fresh_types`. |
| Assembly loadings | `bwr_toy_data.json: fuel_types.A.gd2o3_kg_per_m is 0.24531, but enrichment_wt_pct 4.2, gd2o3_wt_pct 5.0, n_gd_rods 8 and loading_basis give 0.245299 (tolerance 1e-06 kg/m)` | A stored loading does not match the type's description.  Recompute it by the formulas of the manual, Appendix J.7 (section 2.6).  The other messages are listed below this table. |
| Fuel-type descriptors | `bwr_toy_data.json: missing key 'fuel_types.E45G4.n_gd_rods'` | A fuel type that has any of the keys `library`, `enrichment_wt_pct`, `gd2o3_wt_pct` and `n_gd_rods` must have all three descriptors, and they must agree with each other and with the curve.  The other messages are listed below this table. |

Some checks keep the wording they had in earlier versions, without the file name in front:

- Fuel types: `fuel-type field 'k0' must be finite numbers` and `fuel types need k0 > 0, k_peak > 0 and E_bo >= 0`.  Each fuel type also needs `b` of 0 or more, finite `cold_swing0` and `cold_swing_slope`, `cost_Musd` of 0 or more, and, if present, a text `label`.
- Limits: `limit 'SDM_min' must be a finite number, got nan`.
- Control settings:
  - `control mode must be 'sequence' or 'ceiling'`
  - `control rank_by must be 'haling', 'kinf' or 'power'`
  - `control needs an integer max_iter >= 1 and booleans enabled and pc`
  - `control field 'k_crit' must be a finite number >= 0`, and the same text for `search_tol_dk` and `x_guess`
- Inventory: `candidate exposures must lie in 0-70 GWd/t`.
- Fuel-type descriptors.  These checks apply to every fuel type that has at least one of the keys `library`, `enrichment_wt_pct`, `gd2o3_wt_pct` and `n_gd_rods`.  A data file whose fuel types have none of these keys is checked as in version 2.0.0.  The examples use the 240-assembly file:
  - `bwr_toy_data.json: fuel_types.E45G4.library must be true or false; got 1`
  - `bwr_toy_data.json: fuel_types.E45G4.enrichment_wt_pct must be a number in (0, 20]; got 45`
  - `bwr_toy_data.json: fuel_types.E45G4.n_gd_rods must be an integer >= 0; got 12.5`
  - `bwr_toy_data.json: fuel_types.E45G0.gd2o3_wt_pct must be a number in [0, 20] (null only for a type with Gd rods); got null`
  - `bwr_toy_data.json: fuel_types.E45G4 has n_gd_rods 0 but gd2o3_wt_pct 4; a type without Gd rods has gd2o3_wt_pct 0`
  - `bwr_toy_data.json: fuel_types.E45G4 has n_gd_rods 12 but gd2o3_wt_pct 0; a type with Gd rods has gd2o3_wt_pct > 0 (or null when not stated)`
  - `bwr_toy_data.json: fuel_types.E45G0 has no Gd rods but E_bo 6.0; a type without Gd has E_bo 0`
  - `bwr_toy_data.json: fuel_types.E45G4 has 12 Gd rods but E_bo 0; a type with Gd has E_bo > 0 (a two-mode curve)`
  - `bwr_toy_data.json: fuel_types.E45G4 has 12 Gd rods but k_peak 1.02 is not above k0 1.03; a type with Gd has a burnable-absorber rise (k_peak > k0)`
  - `bwr_toy_data.json: fuel_types.E45G4.cost_Musd must be > 0; got 0`
  - `bwr_toy_data.json: fuel_types.E45G0 has E_bo 0, so k_peak must equal k0 (a single-mode curve); got k0 1.32, k_peak 1.3`

  A value from the data file is printed as the file's value was read: `null`, `true` and `false` for those JSON words, and otherwise the number as Python reads it, so a file value written `1.30` prints as `1.3`.
- Assembly loadings.  These checks apply to a data file that has the section `loading_basis` or any of the keys `u235_kg_per_m` and `gd2o3_kg_per_m`.  A data file with none of them, such as a data file of version 2.1.0, is checked as before.  The checks take the basis first, then the fuel types in sorted order:
  - `bwr_toy_data.json: loading_basis must be an object; got list`
  - `bwr_toy_data.json: missing key 'loading_basis.n_fuel_rods'`
  - `bwr_toy_data.json: loading_basis.active_height_m must be a number > 0; got 0`
  - `bwr_toy_data.json: loading_basis.n_fuel_rods must be an integer > 0; got 92.5`
  - `bwr_toy_data.json: fuel_types.A has u235_kg_per_m but the file has no loading_basis; add the block or remove the loadings`
  - `bwr_toy_data.json: missing key 'fuel_types.A.gd2o3_kg_per_m' (the file has loading_basis, so every fuel type has both loadings)`
  - `bwr_toy_data.json: fuel_types.A has no enrichment_wt_pct, gd2o3_wt_pct or n_gd_rods; a file with loading_basis describes every fuel type`
  - `bwr_toy_data.json: fuel_types.A has gd2o3_wt_pct null, so its Gd2O3 loading cannot be checked; a file with loading_basis states gd2o3_wt_pct`
  - `bwr_toy_data.json: fuel_types.E42G2 has n_gd_rods 12, more than loading_basis.n_fuel_rods 10`
  - `bwr_toy_data.json: fuel_types.A.u235_kg_per_m must be a number >= 0; got null`
  - `bwr_toy_data.json: fuel_types.E45G4.u235_kg_per_m is 2.125984, but enrichment_wt_pct 4.6, gd2o3_wt_pct 4, n_gd_rods 12 and loading_basis give 2.173228 (tolerance 1e-06 kg/m)`

  The last example is the message after the enrichment of E45G4 was changed to 4.6 without recomputing its loadings.  If you change `cycle.assembly_mass_tHM`, every loading fails this check.  The fix in each case is to recompute the loadings or to correct the descriptor (section 2.6).
- Three checks run after the model has worked out the core layout:
  - there must be at least as many candidate bundles as core positions: `inventory has 59 candidates, fewer than the 60 core positions`;
  - the reference loading, if the file has one, must list one different candidate for each position: `reference_pattern must list n_pos distinct candidate ids, one per position`;
  - k-inf must stay above 0 over a cycle: `k-inf curves go non-positive within the exposure range of a cycle`.

## 7.4 Argument errors (when you call a function)

These come from the model's public functions.  The checks run on every call, before any physics.

| Function and problem | Example message | What to do |
|---|---|---|
| `decode(keys)`: wrong shape, or values that are not finite numbers | `ToyBWR.decode(keys) [bwr_toy_data.json]: keys must have shape (P, 78); got (5, 247)` | Give one row of keys per loading, with one value per candidate of the loaded core: 78 for 240 assemblies, 182 for 560, 247 for 764. Here the keys were made for the 764-assembly core. |
| `encode(pattern)`: a candidate used twice, out of range, or the wrong shape | `ToyBWR.encode(pattern) [bwr_toy_data.json]: candidate 12 appears twice` | Give one candidate id per core position, each from 0 to (number of candidates − 1), with no repeats. |
| `evaluate_patterns(pat)`: a candidate loaded twice | `ToyBWR.evaluate_patterns(pat) [bwr_toy_data.json]: loading 3 loads candidate 41 at positions 7 and 22` | Each loading must use each candidate at most once. Loadings and positions are counted from 0. The same function also checks the shape, that the ids are whole numbers and that each is in range. |
| `ToyBWR(fresh_types=...)`: not `None`, `"all"` or a list of names | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types must be None, 'all' or a list of fuel-type names; got 3` | Give `None`, `"all"`, or a list or tuple of names. |
| `ToyBWR(fresh_types=...)`: `"all"` written with other letter case, for example `"ALL"` or `"All"` | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types must be None, 'all' or a list of fuel-type names; got 'ALL' (did you mean 'all'?)` | Write `"all"` in lower case. |
| `ToyBWR(fresh_types=...)`: one name not in a list | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types must be None, 'all' or a list of fuel-type names; got 'E45G4' (put one name in a list: ['E45G4'])` | Put the name in a list, as the message shows. |
| `ToyBWR(fresh_types=...)`: an element that is not a name | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types[2] must be a fuel-type name (str); got 7` | Give each fuel type by its name, as text. |
| `ToyBWR(fresh_types=...)`: an empty list | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types must name at least one fuel type; got []` | Name at least one type, or leave `fresh_types` out for the default problem. |
| `ToyBWR(fresh_types=...)`: a name twice | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types names 'E45G4' twice` | Name each type once. |
| `ToyBWR(fresh_types=...)`: a name that is not a fuel type of the data file | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types[1] 'E45G9' is not a fuel type of this data file (defined: A, B, E42G0, ..., E49G8)` | Use a name from the list.  The message lists every defined type in full, sorted; the "..." here only shortens the example. |
| `ToyBWR(fresh_types=...)`: a list whose only name is `"all"` in other letter case, for example `["ALL"]` (this is also what `--fresh-types ALL` gives) | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types[0] 'ALL' is not a fuel type of this data file; did you mean 'all'?` | Give `"all"` in lower case and not in a list, or `--fresh-types all` on the command line. |
| `ToyBWR(fresh_types=...)`: `"all"` inside a list, `["all"]` | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types[0] 'all' is not a fuel type of this data file; give 'all' on its own, not in a list` | Give `"all"` on its own, not in a list. |
| `ToyBWR(fresh_types=...)`: a data file whose inventory has no fresh entry | `ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types needs at least one fresh entry in the inventory to set the number of fresh candidates per type; this data file has none` | Use a data file whose inventory has at least one entry with the batch `"fresh"`. |
| `evaluate_loading(t, ...)`: a fuel-type index that is not allowed | `ToyBWR.evaluate_loading(t) [bwr_toy_data.json]: fuel-type index must be 0..1 (A, B); got -1 at loading 0, position 5` | Use whole numbers from 0 to (number of fuel types − 1).  A negative index is an error.  A float array of whole numbers is accepted.  The message lists every fuel type in index order, so it also maps each index to its name; with `fresh_types="all"` it lists all 42 names, with the range `0..41`. |
| `evaluate_loading(E0)`: an exposure that is negative, not finite, or so large that k-inf is not above 0 | `ToyBWR.evaluate_loading(E0) [bwr_toy_data.json]: exposure 15000 GWd/t at loading 2, position 0 gives non-positive k-inf for type A; exposures are in GWd/t (was MWd/t passed?)` | Give exposures in GWd/t. The hint about MWd/t appears when the value is above 1000: divide by 1000. |
| `evaluate_loading(fresh)` on a problem with a choice of fresh types: a fresh position with a type that is not a fresh type of the problem | `ToyBWR.evaluate_loading(fresh) [bwr_toy_data.json]: loading 0, position 5 is marked fresh with type A, which is not a fresh type of this problem (fresh types: E45G4, E46G4)` | Load fresh only the types in `m.fresh_types`.  This check runs only on a problem with a choice, and only when `fresh` is given. |
| `evaluate_loading(fresh, cost, n_fresh)`: wrong shape or not finite | `ToyBWR.evaluate_loading(fresh) [bwr_toy_data.json]: fresh must have shape (4, 60); got (60,)` | `fresh` must have the same shape as `t`; `cost` and `n_fresh` one value per loading. |
| No loadings at all (an empty batch) | `ToyBWR.evaluate_patterns(pat) [bwr_toy_data.json]: at least one loading is needed; got shape (0, 60)` | Pass at least one loading. Each function gives its own context. The last number is the number of core positions (60 for 240 assemblies), or, for `decode`, the number of candidates (78 for 240 assemblies). |
| `reference_keys()` when the data file has no reference loading | `the data file has no reference_pattern` | Use a data file with a `reference_pattern`, or make your own keys. |
| `reference_keys()` on a problem with a choice of fresh types | `this model was built with fresh_types and has no reference_pattern; the reference loading belongs to the default problem` | Call `reference_keys()` on a model of the default problem, or make your own keys. |
| `fuel_loadings(types)`: not `None`, a list or a tuple | `ToyBWR.fuel_loadings(types) [bwr_toy_data.json]: types must be None or a list of fuel-type names; got int` | Give `None`, or a list or tuple of names. |
| `fuel_loadings(types)`: one name not in a list | `ToyBWR.fuel_loadings(types) [bwr_toy_data.json]: types must be None or a list of fuel-type names; got the str 'E45G4' (write ['E45G4'])` | Put the name in a list, as the message shows.  For `"all"`, the message's hint (`write ['all']`) is wrong in version 2.2.0, because `["all"]` is refused too: leave out the argument, `m.fuel_loadings()`, to get every fuel type (section 2.6). |
| `fuel_loadings(types)`: an element that is not a name | `ToyBWR.fuel_loadings(types) [bwr_toy_data.json]: types[0] must be a fuel-type name (str); got 3` | Give each fuel type by its name, as text. |
| `fuel_loadings(types)`: a name that is not a fuel type of the data file | `ToyBWR.fuel_loadings(types) [bwr_toy_data.json]: types[1] 'E45G9' is not a fuel type of this data file (defined: A, B, E42G0, ..., E49G8)` | Use a name from the list.  The message lists every defined type in full, sorted. |
| `fuel_loadings()` on a data file without loadings, such as a data file of version 2.1.0 | `ToyBWR.fuel_loadings(types) [old.json]: the data file has no assembly loadings (no loading_basis); data files before 2.2.0 have none` | Use a data file of version 2.2.0, or compute the loadings by the formulas of the manual, Appendix J.7 (section 2.6). |
| `solve_core(kinf_map, params, tol)`: a bad map | `solve_core(kinf_map): map 2 has NaN at fuel position (3, 4) of map 0` | The map must be 2D or 3D, with k-inf above 0 at every fuel position, NaN only outside the core, the same NaN layout in every map, and no infinities; `tol` must be above 0. |
| `power_iteration(...)`: sizes that do not match | `power_iteration(kinf): last dimension must be 60 to match Ainv; got 140` | Give k-inf with one value per node of the operator, finite and above 0. |
| `build_operator(mask, params)`: a bad setting | `build_operator(params): symmetry must be 'quarter' or 'none'; got 'half'` | `D`, `sigma_a` and `h` must be above 0, `albedo` from 0 to 1, and `mask` must mark at least one node. |

Keys and loadings sized for another core give the same shape message, with the shape the loaded core expects and the shape you passed.  The data file's name in the message tells you which core is loaded.

**Inputs that are allowed.**  These are not errors and keep working:

- keys a little outside 0 to 1 in Python calls (`decode` only sorts them);
- exposures above 70 GWd/t carried from earlier cycles, in `evaluate_loading`, as long as k-inf stays above 0;
- the same fuel type and exposure repeated at many positions, for example many fresh bundles at 0.0 GWd/t.

## 7.5 Command-line errors

`python -m toybwr` prints errors as one line on the error stream and exits with code 2.  On success it exits with code 0.  The line has this form:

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
| `--fresh-types` together with `--reference` | `error: ToyBWRInputError: --reference evaluates the data file's own inventory; it cannot be combined with --fresh-types` | Use `--random` or `--keys` on a problem with a choice, or leave out `--fresh-types` to evaluate the reference loading pattern. |
| `--fresh-types` with an empty name, for example `E45G4,,E46G4` or `""` | `error: ToyBWRInputError: --fresh-types has an empty name; give 'all' or names separated by commas` | Give `all`, or names separated by single commas. |
| `--fresh-types` with no value | the command line's own usage message and `python -m toybwr: error: argument --fresh-types: expected one argument` | Give `all` or a list of names after the option. |
| `--fresh-types` with a bad name | `error: ToyBWRInputError: ` followed by one of the `fresh_types` messages above, for example `error: ToyBWRInputError: ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types[0] 'E45G9' is not a fuel type of this data file (defined: A, B, E42G0, ..., E49G8)` | Use a name from the list. |
| `--fresh-types` with `all` in other letter case, for example `ALL` or `All` | `error: ToyBWRInputError: ToyBWR(fresh_types) [bwr_toy_data.json]: fresh_types[0] 'ALL' is not a fuel type of this data file; did you mean 'all'?` | Write `--fresh-types all`. |

The command line checks an empty name first, then `--reference`, then the names.  If `--fresh-types` is given twice, the last value is used, as for every other option.

`--version` reports a data file that cannot be loaded in the same way.

## 7.6 Functions without input checks

These functions do not check their inputs, because the model calls them many times in every evaluation and a check there would slow every evaluation down.  Their docstrings say "no input checks; called on the hot path".

`kinf_two_mode`, `dominance_estimate`, `ToyBWR.kinf_hot`, `ToyBWR.kinf_cold`, `rod_fraction`, `haling_shape`, `critical_search`, `state_solve`, `_cycle_length` and `_exposure_at_target`.

If you call one of them yourself, give it valid inputs, because a bad input there can raise a numpy error, or return numbers without meaning, instead of a clear message.

The model also does not check:

- control settings you change in `m.ctl` after the model is built (the version identifier in each result shows the change; see section 6.4);
- results that become unphysical during depletion.  A check there would stop a whole batch because of one extreme loading.

# 8. Run from the command line

`python -m toybwr` is the model's own command line.  It prints a table on standard output: pattern number, cycle length (EFPD), shortfall (EFPD), number of fresh bundles, fresh cost (M$), peak bundle power ratio, peak relative power, SDM (Δk) and constraint violation.  It prints the version identifier on the error stream, in one line of the form `model: <identifier>`, so the table on standard output stays clean.

| Command | What it does |
|---|---|
| `python -m toybwr --reference` | Evaluates the data file's reference loading. |
| `python -m toybwr --random N --seed S` | Evaluates N random loadings, from random-key vectors made with seed S (default 0). `--random 0`, or no option at all, gives 5 loadings. |
| `python -m toybwr --keys FILE.csv` | Evaluates the loadings whose keys are in FILE.csv: one loading per row, one comma-separated value per candidate, each in [0, 1]. |
| `python -m toybwr --version` | Prints the version identifier and stops. |
| add `--data PATH` | Uses the data file at PATH instead of `toybwr/data/bwr_toy_data.json`. |
| add `--fresh-types SPEC` | Builds the model with your choice of fresh types (section 2.1).  SPEC is `all` or names separated by commas, for example `--fresh-types E45G4,E46G4`.  It works with `--random`, `--keys` and `--version`, but not with `--reference`.  Key rows must then hold one value per candidate of that problem (`m.n_cand`). |

Use only one of `--reference`, `--keys` and `--random` at a time.

For example:

1. Run:

   ```
   python -m toybwr --random 5 --seed 0
   ```

2. Check the output.  You should see a header and five rows, numbered 0 to 4, on standard output, and one line `model: <identifier>` on the error stream.  The command exits with code 0.

The table does not show whether a cycle length was extrapolated past the depletion window.  To see that, evaluate the loadings in Python and read `L_extrapolated` and `L_extrap_efpd` (section 5.1).

To make a key file from Python, for example two random loadings of the 240-assembly core:

```python
import numpy as np

np.savetxt("keys.csv", np.random.default_rng(1).random((2, 78)), delimiter=",")
```

Then run `python -m toybwr --keys keys.csv`.

**Exit codes.** 0 on success. 2 for a bad input: the command prints one line on the error stream that starts with `error:`, names the file and says what is wrong, and prints nothing on standard output.  Section 7.5 lists each message.

**Read the table in a script.**  The table on standard output has a fixed form: the header above, then one line per loading.  The `model:` line is on the error stream, so redirecting standard output to a file gives the table only.  Therefore, save the identifier separately (section 6.3).

# 9. Check the model is healthy

Before you compare optimizers, or compare new results with old ones, check that the model you are running is the released model and gives the released numbers.  This section shows you how to run the test suite and how to read the messages of the regression lock.

**Terms used in this section**

- **Test suite:** the set of automatic tests that comes with the repository.  You run it with `pytest`.
- **Regression baseline:** the stored outputs of one model version for a fixed set of loadings.  Later runs are compared with it.
- **Regression lock:** the test that evaluates every stored loading again and compares each output with the regression baseline.  It fails if any output differs by more than its tolerance.
- **Lock tolerance:** the largest difference the lock accepts for one output.  It is much tighter than the model's reproducibility limits.
- **Reproducibility limit:** the largest difference the model allows between a result and the released baseline for one output, for example on another installation (the limits in the table below).
- **Version identifier:** a short text string that names the model version and the data file that produced a result.  If the data file changes, even by one value, the identifier changes.

## Before you start

1. Open a terminal in the repository root: the folder that holds `toybwr/`, and also `tests/` and `ssga/` when the GA code is present.  Run every command in this section from there.
2. Install the required packages:

   ```
   python -m pip install -r requirements.txt
   ```

   The file installs numpy, scipy, matplotlib and pytest.  The model itself needs only Python 3, numpy and scipy.

**If you skip step 2**, the suite does not start, and you see Python's or pytest's own messages:

- Without pytest:

  ```
  <python path>: No module named pytest
  ```

- With pytest but without numpy, pytest stops while it collects the tests.  For each test file it prints:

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

   If your copy has no GA code, run `python -m pytest toybwr/tests` instead.

2. Wait for it to finish.  It runs both the GA code's tests and the model's own tests.  The model's own tests run inside one test of this suite, `tests/test_toybwr_suite.py`, so the counts differ: on version 2.2.0, `python -m pytest tests` reports 277 tests (276 passed and 1 skipped), and `python -m pytest toybwr/tests` alone reports 565 tests (555 passed and 10 skipped), with or without the GA code.  It should take no more than five minutes on one processor core of a laptop.
3. Read the last line.  If every test passed, it shows only passed and skipped tests, in the form `N passed, M skipped in T s`, and no failures or errors.  The counts and the time depend on the repository and your machine.  Your model is healthy and you can start your comparison.

If any test fails, `pytest` prints the name of each failed test and its message above the last line.  See [Read the lock messages](#read-the-lock-messages) below.

The suite covers:

- the physics pieces;
- the critical rod search;
- depletion and cycle length, including the extrapolation past the depletion window;
- the assembly loadings and their check;
- the thermal limit and the shutdown margin;
- symmetry and determinism;
- bad inputs;
- the regression lock.

## Run only the model's own tests

If you use the model without the GA code, or the GA code cannot be imported on your machine, run only the model's tests:

```
python -m pytest toybwr/tests
```

These tests pass even where the GA code cannot be imported.  If they fail, see [Messages of the model-only run](#messages-of-the-model-only-run) below.

## Read the lock messages

The regression lock fails for one of three main reasons.  Each message tells you which.  In the messages below, `<path>` is the full path of the file on your machine.

### A released data file was changed

**What you see.**  Every lock test fails or stops with an error, and each one gives this message:

```
<path>/ssga/data/bwr_toy_data.json differs from the released data file used for the baseline; regenerate the baseline only with an approved MAJOR version change
```

The message names the changed file.  It can be any of the three data files, in `ssga/data/` or in `toybwr/data/`.

**What it means.**  Someone has edited a released data file.  Therefore, results from that file are not results of the released model, and its version identifier also differs from the released one.  The message's "MAJOR" wording predates version 2.2.0: the baseline belongs to the model version and changes when released results change, as it did at the minor version 2.2.0.  The advice below is unchanged.

**What to do.**

1. Restore the released copy of the named file.  In a git checkout, run `git checkout -- <file>`, with the path from the message.
2. Run `python -m pytest tests` again.
3. Check that the lock now passes.

If you changed the file on purpose, keep the edited copy under another name, outside `ssga/data/` and `toybwr/data/`, and load it by path.  Do not mix its results with results from the released files.

### The two copies of a data file differ

The model keeps each data file in two places, `toybwr/data/` and `ssga/data/`, and the two copies must be byte-for-byte the same.

**What you see.**  The lock fails with the message above, naming the changed copy.  A separate test also fails and names both files, in this form:

```
ssga/data/<file> differs from toybwr/data/<file> (the canonical file): copy toybwr/data/<file> over ssga/data/<file>; data values change only with an approved version (SPEC-TECH-001 5.5)
```

For example:

```
ssga/data/bwr_toy_data_560.json differs from toybwr/data/bwr_toy_data_560.json (the canonical file): copy toybwr/data/bwr_toy_data_560.json over ssga/data/bwr_toy_data_560.json; data values change only with an approved version (SPEC-TECH-001 5.5)
```

pytest prints it after `AssertionError: `, followed by its own byte-by-byte comparison of the two files.  The paths in this message are relative to the repository root, wherever you run from.

**What it means.**  One of the two copies has been changed.  The test treats the copy in `toybwr/data/` as the canonical one, and the lock message above tells you which copy was changed.

The message ends with "(SPEC-TECH-001 5.5)", a reference to the developers' internal design document, which you do not need to fix the problem.  The message also tells you to copy the file in `toybwr/data/` over the one in `ssga/data/`.  However, that is right only when the copy in `ssga/data/` is the one that changed.  Therefore, follow the steps below instead, because they work whichever copy changed.

**What to do.**

1. Restore the released copy of each named file, as above.  Do not simply copy one file over the other: if the lock message names the file in `toybwr/data/`, that is the copy that was changed, and copying it over `ssga/data/` would spread the change.
2. Run `python -m pytest tests` again.
3. Check that both tests now pass.

### Your numbers differ from the released numbers

**What you see.**  The lock fails, with one line for each output that is over its tolerance, in this form:

```
case <case> (core <core>), key <key>, loading <i>: largest difference <d> exceeds the lock tolerance <t>; numpy <baseline numpy> for the baseline, numpy <this numpy> for this run
```

For example:

```
case c240_base (core c240), key keff, loading 8: largest difference 1.958e-07 exceeds the lock tolerance 1e-07; numpy 2.5.3 for the baseline, numpy 2.5.3 for this run
```

The lock also compares the command-line table text.  If that differs, it shows the first line that differs, the baseline text and your text:

```
CLI text for c560 (python -m ssga.bwr_toy --random 5 --seed 0 --data bwr_toy_data_560.json) differs; numpy 2.5.3 for the baseline, numpy 2.5.3 for this run:
line 1: baseline '      0   750.8       0.0       59    70.70   2.810   5.499  0.0131  1.810', this run '      0   750.8       0.0       59    70.70   2.810   5.498  0.0131  1.810'
```

**What it means.**  Your installation computes numbers that differ from the baseline by more than the lock tolerance.  The most common cause is a different numpy version, or a change to the model's code.

The lock is much tighter than the model's reproducibility limits.  Therefore, the lock can fail while every difference is still within those limits.  The table gives both; all values are absolute differences.

| Output | Result keys | Lock tolerance | Reproducibility limit |
|---|---|---|---|
| k-eff, rodded and stuck-rod k-eff, reactivity rise, SDM | `keff`, `keff_rod`, `k_stuck`, `R`, `sdm` | 1 × 10⁻⁷ | 1 × 10⁻⁵ |
| Relative powers, peak bundle power ratio | `rpf_boc`, `rpf_states`, `p_haling`, `pbpr`, `rpf_max` | 1 × 10⁻⁶ | 1 × 10⁻⁴ |
| Rod-search parameter | `rod_x` | 1 × 10⁻⁵ | 1 × 10⁻³ |
| Exposures (GWd/t) | `E_states`, `E_target` | 1 × 10⁻⁵ | 1 × 10⁻³ |
| Cycle length, shortfall, distance of an extrapolated cycle length past the window (EFPD) | `L_efpd`, `shortfall`, `L_extrap_efpd` | 1 × 10⁻³ | 0.1 |
| Normalized violations and their sum | `violations`, `cv` | 1 × 10⁻⁵ | 1 × 10⁻⁴ |
| Costs, fresh-bundle count, number of limit states | `cost`, `n_fresh`, `n_lim` | must be identical (0 in messages) | must be identical (0 in messages) |
| A single core solve: k, and flux and power maps | `solve_core` outputs | 1 × 10⁻⁹ (k), 1 × 10⁻⁸ (maps) | 1 × 10⁻⁵ (k), 1 × 10⁻⁴ (maps) |
| Unconverged-solve counts, rod-search flags and extrapolation flags | `n_solve_unconverged`, `search_converged`, `L_extrapolated` | must be identical (0 in messages) | must be identical (0 in messages) |
| Command-line table | – | same text, line by line | – |

**What to do.**

1. Read the two numpy versions in the message.  The first is the version used to make the baseline.
2. If they differ, install the baseline's version, for example `python -m pip install numpy==2.5.3`, using the version from your message.  (`requirements.txt` does not pin it.)
3. Run `python -m pytest tests` again, and check that the lock now passes.
4. If the numpy versions are the same and the lock still fails, check that you have not changed the model's code: in a git checkout, `git status` shows any changed file.  Restore it and run the suite again.

If you cannot use the baseline's numpy version, compare each `<d>` in the messages with the reproducibility limit in the table.  If every difference is within its limit, your numbers are within the model's stated limits.  However, even then, compare only results that you made on the same installation, and do not mix them with results made on the baseline installation.

### Messages of the model-only run

`python -m pytest toybwr/tests` checks the model against the regression baseline with its own lock tests.  Their messages name the baseline of version 2.2.0 by its tag, `_2.2.0`.  Its stored outputs differ from those of the 2.0.0 baseline, `_2.0.0`, only in the cycle lengths that reached the old cap and in the two new result keys, `L_extrapolated` and `L_extrap_efpd`; the tests keep `_2.0.0` unchanged as the record of version 2.0.0.  These tests check that each output is **bit-identical** to the baseline: it has the same data type, shape and raw bytes, with no tolerance.  When an output is not bit-identical, the message also gives the largest difference, and it tells you whether that difference is within the lock tolerance and within the reproducibility limit.  The tolerances and limits are the ones in the table in "Your numbers differ from the released numbers".

**Not bit-identical to the baseline.**  What you see: one line for each output that is not bit-identical, in this form:

```
<case>/<key>: not bit-identical to the baseline _2.2.0; largest difference <d> at loading <i>; lock tolerance <t>: within|exceeded; reproducibility limit <limit>: within|exceeded; numpy <baseline numpy> for the baseline, <your numpy> now; the baseline used one BLAS thread, OPENBLAS_NUM_THREADS=<value> now
```

For example:

```
c240_base/pbpr: not bit-identical to the baseline _2.2.0; largest difference 3.000e-06 at loading 5; lock tolerance 1e-06: exceeded; reproducibility limit 0.0001: within; numpy 2.5.3 for the baseline, 2.5.3 now; the baseline used one BLAS thread, OPENBLAS_NUM_THREADS=1 now
```

What it means:

- The test computed one stored case again (here `c240_base`), and the named output (here `pbpr`, the peak bundle power ratio) is not bit-identical to the baseline.
- `<d>` is the largest absolute difference from the baseline, and "at loading 5" says where it occurs.  For a single core solve (a case whose name ends in `_solve_core`), the message says "at map <i>" instead.  An output with a single value has no position part.
- "within" means that the difference is no larger than the bound; "exceeded" means that it is larger.  In the example, the difference is above the lock tolerance but within the reproducibility limit, so the numbers are within the model's stated limits.
- For an output that must be identical, both bounds print as 0, for example `lock tolerance 0: exceeded; reproducibility limit 0: exceeded`.
- The last part gives the numpy version and the **BLAS thread** setting of the baseline and of your run, so that you can see whether your setup could explain the difference.  A BLAS thread is a worker thread of the linear-algebra library that numpy and scipy use; with more than one, the order of additions can change, and so can the last bits of a result.

The line can differ from the form above in three ways:

- `reproducibility limit: none set for this output` (or `lock tolerance: none set for this output`): the model sets no such bound for this output, so the message cannot compare the difference with one.  Every output in the table above has both bounds, so this part can appear only for an output that the table does not list.  If you see it, report the message to the developers.
- `shape <your shape>, baseline shape <shape>, so no difference can be computed`, in place of the difference and the two bounds: the output no longer has the form the baseline expects.
- `(the values are equal; data type <type>, baseline <type>)` after the reproducibility part: your numbers are the same as the baseline's, but they are stored as a different data type.

**Other messages of the model-only run.**  Each of these also means that the run does not match the baseline:

- `inputs differ from the baseline _2.2.0: [<names>]`: the stored inputs (the decoded loadings, the core-solve maps and the key vectors), computed again, are not bit-identical to the baseline.
- `<case>/<key>: missing from this run`, or `<case>/<key>: the baseline _2.2.0 has None, this run has an array`: the run's results no longer have the form the baseline expects.
- `AssertionError: standard output differs from the baseline _2.2.0`: the test ran the command line `python -m toybwr` for one core (240, 560 or 764), and the printed text is not the same as the text stored with the baseline.

**Messages that stop the model-only run.**  These should not appear on an unchanged installation of version 2.2.0:

- `no regression baseline for model version <v>: toybwr/tests/data/ has no bwr_toy_regression_baseline_<v>.npz and .json; the full repository, with the GA code, makes them with its baseline generator`.  The running model version has no stored baseline in `toybwr/tests/data/`.  Either the model's version or its baseline files were changed.  Restore them (`git status` shows any changed or missing file).  Only the developers make the baseline of a new version.
- Two failed tests named `test_b0_kept_unchanged[bwr_toy_regression_baseline_v0.json]` and `test_b0_metadata_has_no_step_fields`, in `toybwr/tests/test_step_baseline_metadata.py`.  Each prints an `AssertionError` that compares two values: two 64-character file hashes for the first, two commit ids for the second.  The `-` line is the expected value, and the `+` line is the value in your file.  For example:

  ```
  E       AssertionError: assert '111111111111...1111111111111' == '2de313f9fd1e...46afc47066b52'
  ```

  The files of the `_v0` baseline were changed.  `_v0` is the baseline of the original model, before version 2.0.0; the test descriptions that pytest prints call it B0.  Version 2.0.0 does not compare its results with `_v0`, but these tests check that its files stay exactly as released.  Restore the files in `toybwr/tests/data/` (`git status` shows any changed file).  In `python -m pytest tests`, the same change shows as one failed test, `tests/test_toybwr_suite.py::test_toybwr_suite_passes_in_own_process`, followed by the same two failures.
- `ModuleNotFoundError: No module named '<name>' (blocked: the model's own tests run without the GA code)`.  A model test tried to import the GA code, and the model's tests block that on purpose.  If you added or changed a test in `toybwr/tests/`, remove its import of the GA code.  If you see it on an unchanged installation, report the message to the developers.

**The run still passes on an unchanged installation.**  The model's tests pin one BLAS thread; the report header shows `toybwr tests: one BLAS thread`.  Therefore, with the baseline's numpy version, the model repeats its numbers bit for bit, and these checks pass.  Some tests are skipped.  The skips are expected and are not failures.  To see their reasons, run `python -m pytest -rs toybwr/tests`.  You should see these:

| Skip reason | Tests | Why |
|---|---|---|
| `problem_BWR-cost: this case needs the GA code, which is not part of the model; the repository's full test suite, with the GA code, checks it`, and the same for `problem_BWR-margin` | 2 | The whole suite, `python -m pytest tests`, checks these two cases. |
| `applies only to an intermediate development version of the model, not to this version` | 1 | The test does not apply to 2.2.0. |
| `checked only while the running version is 2.0.0` | 1 | The test checks the 2.0.0 baseline's link to the running version; the 2.0.0 baseline itself is still checked. |
| `the hash half of T-6 holds while the running version is 2.1.0` | 1 | The test checks that the 2.1.0 baseline holds the data hashes of the running version.  Version 2.2.0 has new data hashes, because the data files hold the loadings.  The first half of the test, which checks that the 2.1.0 baseline is unchanged, still runs. |
| `applies to model version 1 only; the data files changed in version 2` | 3 | As above. |
| `applies to model version 1 only; version 2 has its own data-file hashes` | 1 | As above. |
| `checks the identifier of model version 1.0.0 only` | 1 | As above. |

So `python -m pytest toybwr/tests` skips 10 tests, with or without the GA code.

**What to do.**

1. Look for the data-file line, `... differs from the released data file used for the baseline _2.2.0; ...`.  If it is there, it names the cause, and the other lines follow from it.  Restore the named file, as in "A released data file was changed", and go to step 5.
2. Read the reproducibility part of each "not bit-identical" line.
   - If every line says `reproducibility limit <limit>: within`, your numbers are within the model's stated limits.  The run still fails, because these tests ask for bit-identical numbers.  The cause is usually a different numpy version or BLAS setting.  Go to step 3 to make the run pass.  If you cannot, you can still use your results, but compare only results that you made on the same installation, and do not mix them with results made on the baseline installation.
   - If any line says `reproducibility limit <limit>: exceeded`, your numbers for that output are outside the model's stated limits.  Do not use results from this installation in a comparison.  Go to step 3.
   - If a line says `reproducibility limit: none set for this output`, the message does not tell you whether that output is within the model's limits.  Report the message to the developers, and go to step 3 to remove the difference before you rely on that output.
3. Read the numpy and BLAS part of a line.  If the two numpy versions differ, install the baseline's version, for example `python -m pip install numpy==2.5.3`, using the version from your message.  If `OPENBLAS_NUM_THREADS` is not `1` now, set it to `1`.
4. If the numpy versions are the same and the thread setting is `1`, check that you have not changed the model's code: in a git checkout, `git status` shows any changed file.  Restore it.
5. Run `python -m pytest toybwr/tests` again, and check that it shows only passed and skipped tests.

If the run still fails on an unchanged installation with the baseline's numpy version, report the messages to the developers.

### Other lock messages

These messages mean that a run's results no longer have the form the baseline expects.  They should not appear on an unchanged checkout.

- `case <case>: not produced by this run`
- `case <case>, key <key>: missing from this run`
- `case <case>, key <key>: shape <new> differs from baseline shape <old>`
- `case <case>, key <key>: baseline value is None, this run gives an array`
- `inputs differ from the baseline: [<names>]`

**What to do.**  Restore any changed file (`git status` shows them), run `python -m pytest tests` again, and check that the lock passes.  If it still fails on an unchanged checkout, report the message to the developers.

# 10. Inspect one design

For any loading you can see much more than the scoring results: k-eff, the rod position and the power of every bundle at every depletion state, the exposures, and the parts of the shutdown margin.  Table 7 (section 5.1) lists them all.

1. Evaluate the loading on its own, as a batch of one.  This example decodes one key vector, so it works on any problem, with or without a choice of fresh types:

   ```python
   import numpy as np
   import toybwr

   m = toybwr.ToyBWR()                                   # or a model built with a choice
   X = np.random.default_rng(1).random((4, m.n_cand))    # keys, as in section 3.1
   r = m.evaluate_patterns(m.decode(X[0]))               # one loading: a batch of one
   ```

   Use your own loading in place of `m.decode(X[0])`.  On the default problem you can also use the reference loading, `m.evaluate_patterns(m.reference_pattern)`.  The reference loading exists only on the default problem: on a model built with a choice, `m.reference_pattern` is `None` (section 2.2).

2. Read the cycle history.  Each of these has one value per state:

   ```python
   print(r["keff"][0])       # hot all-rods-out k-eff at each state
   print(r["keff_rod"][0])   # hot rodded k-eff at each state (about 1 when rods are needed)
   print(r["rod_x"][0])      # rod-search parameter at each state
   print(r["n_lim"])         # states that count toward PBPR and R
   ```

   You should see three rows of `m.n_steps + 1` numbers and one whole number: 8 numbers on the default problem, or 12 on a problem whose choice of fresh types holds a library type (section 2.2).

   Then read the cycle length, whether it was extrapolated past the last state, and how far:

   ```python
   print(r["L_efpd"][0], r["L_extrapolated"][0])   # cycle length (EFPD); True if extrapolated past the last state
   print(r["L_extrap_efpd"][0] / 97.83)            # how far past the last state, in steps (0.0 if not extrapolated)
   ```

   For the loading of step 1, you should see `542.951274577777 False` and `0.0`: the cycle ends inside the window.  For the reference loading of the 560-assembly core (`toybwr.ToyBWR("toybwr/data/bwr_toy_data_560.json")` and `m.evaluate_patterns(m.reference_pattern)`), the same lines give `1081.684187385527 True` and `4.057053855564497`: the cycle length is extrapolated about four steps past the window, where the manual's Table 4-1 gives a median overestimate of +370 EFPD.  Read such a cycle length as a sign of a reactive loading, not as a predicted cycle length (section 5.1, "Extrapolated cycle lengths").

3. Read the shutdown margin and its parts:

   ```python
   print(r["sdm"], r["k_stuck"], r["R"])   # SDM (Δk), stuck-rod k-eff, reactivity rise (Δk)
   ```

4. Draw a core map.  `m.nodes` gives the row and column of each position in the quarter core, in the order of every per-position result.  Put a per-position result on a map of the quarter core:

   ```python
   import numpy as np

   grid = np.full(m.mask.shape, np.nan)                         # NaN where there is no fuel
   grid[m.nodes[:, 0], m.nodes[:, 1]] = r["rpf_states"][0, 0]   # rodded power at the beginning of the cycle
   print(grid.shape)
   ```

   You should see `(9, 9)` for the 240-assembly core.  Row 0 and column 0 are on the mirror planes at the core center.  Plot `grid` with any plotting tool, for example `matplotlib.pyplot.imshow(grid)`.  Use the same steps for `rpf_boc`, `p_haling`, `E_states[0, s]` or `E_target[0]`.

The model computes only the average power of each bundle (node-average power); it does not give pin powers or powers inside a bundle.

# 11. Find where an input comes from

Every key input of the model has a value, a source and a grade of evidence in the manual's table "Where the model inputs come from" (section 5 of the manual).  For each input, the table gives:

- the value in version 2.2.0, and its key in the data files;
- a published source, or the plain words "assumed, no published source found";
- the reasoning;
- the verdict (Supports, Roughly supports, Does not support) and the strength of the evidence (Strong, Moderate, Weak).

To look up one input:

1. Find its key in a data file, for example `control.rod_worth_hot_dk_inf` for the hot blade worth, or `limits.bundle_power_limit_MWt` for the bundle power limit.
2. Open the manual at "Where the model inputs come from" and find the row with that data key.
3. For more detail, follow the row to the manual's appendices "Diffusion parameters", "CPR-equivalent bundle power", "Research rationale" or "Fuel-type library" (Appendix J).  Appendix J gives the curve of every library fuel type (Table J-1), the rules that give the library values with their sources and grades (Table J-2), and the cost basis.  The reference numbers (R1, R2, ...) are listed at the end of "Research rationale"; Appendix J lists its own (J1 to J20).  Appendix J.7 gives the basis and the sources of the assembly loadings.

Each data file also says so in its `about` text: "Sources for every input: see the manual, 'Where the model inputs come from'."

# 12. Using the results in an optimizer

The model scores loadings, but it does not decide how you combine the results into an objective.  Therefore, any optimizer can build its objective from the result keys of one evaluation.

**Two ready-made objectives.**  The repository's GA code defines two problems on the 240-assembly core.  Each is three result keys of `evaluate_patterns(decode(X))`, where `X` is a (P × 78) array of keys:

| Objective | First value | Second value | Constraint violation |
|---|---|---|---|
| BWR-cost | `shortfall` (EFPD) | `cost` (M$) | `cv` |
| BWR-margin | `shortfall` (EFPD) | `pbpr` (ratio) | `cv` |

Therefore, you can build the same numbers yourself, without the GA code:

```python
X = np.random.default_rng(0).random((10, m.n_cand))
r = m.evaluate_patterns(m.decode(X))
bwr_cost = (r["shortfall"], r["cost"], r["cv"])
bwr_margin = (r["shortfall"], r["pbpr"], r["cv"])
```

**A single number.**  An optimizer that needs one number per loading, such as simulated annealing, needs a scalar.  A weighted sum, a penalty on `cv`, or a lexicographic order (first `cv`, then `shortfall`, then the second value) are all reasonable.  The choice is the optimizer's own; the model does not prescribe one.

**Things to keep in mind.**

- Check the diagnostic keys after each evaluation (section 5.2).
- An objective built on `L_efpd` rests, for very reactive loadings, on a cycle length extrapolated past the window, which overestimates the cycle length and, for loadings packed with fresh gadolinia fuel on the larger cores, orders them only coarsely (section 5.1).  The two ready-made objectives use `shortfall`, which is the same as in version 2.1.0.
- Save `result["model_version"]` with your results (section 6).
- A loading's power-shape results (`rpf_states` and `rpf_max`) can differ slightly with the other loadings in its batch.  On the 560- and 764-assembly cores this goes beyond the model's reproducibility limits, and on the 764-assembly core the exposures at each state (`E_states`) also go beyond their limit.  `pbpr`, `violations`, `cv` and `E_target` stay within their limits.  See "Batch dependence" (section 15.2).

# 13. From GA code

If your GA code imports `ssga.bwr_toy`, it keeps working with no change and shows no new warning.  `ssga.bwr_toy` is the GA code's way in to the model package `toybwr`.

**Terms used in this section**

- **Re-export:** a name in one module that is the same object as a name defined in another module.
- **Rebinding (monkeypatching):** assigning a new object to a name in a module, or to an entry of a table in a module, while a program runs, for example `module.name = my_wrapper`.
- **Wrapper:** a function that you put in place of another one.  It does something extra, such as counting its calls, and then calls the original function and returns its result unchanged.

## 13.1 Same objects, two names

Every model name in `ssga.bwr_toy` is a re-export of the same name in `toybwr`.  For example:

```python
import ssga.bwr_toy, toybwr
ssga.bwr_toy.ToyBWR is toybwr.ToyBWR    # True
```

Therefore, a model built through either name is the same kind of object and gives the same numbers, bit for bit on the same machine.  Results scored through either name that carry the same version identifier can be mixed in one comparison.

## 13.2 What stays in `ssga.bwr_toy`

These parts belong to the GA code and are not in `toybwr`:

- the two ready-made problems, "BWR-cost" and "BWR-margin";
- `register`, which adds them to the problem registry;
- `model()`, the shared model the problems use.  It is built from `ssga/data/bwr_toy_data.json`, the 240-assembly core.

The two names `model` are different kinds of thing: `ssga.bwr_toy.model` is a function, which you call as `ssga.bwr_toy.model()` to get the shared model, while `toybwr.model` is the module `toybwr/model.py` (section 13.4), which you cannot call; on the `toybwr` side, you build a model with `toybwr.ToyBWR()`.

## 13.3 The old data paths still work

The paths `ssga/data/bwr_toy_data.json`, `ssga/data/bwr_toy_data_560.json` and `ssga/data/bwr_toy_data_764.json` keep working.  Each holds a byte-for-byte copy of the file of the same name in `toybwr/data/`.  A model built from either copy gives the same numbers and the same version identifier.  A test fails and names both files if the two copies ever differ.

`python -m ssga.bwr_toy` takes the same options as `python -m toybwr` and prints the same table.  Without `--data` it uses `ssga/data/bwr_toy_data.json`; `python -m toybwr` uses `toybwr/data/bwr_toy_data.json`.  The files have the same content, so both commands print the same numbers and the same version identifier.

## 13.4 Rebinding rule: patch `toybwr.model`, not `ssga.bwr_toy`

The model's code lives in `toybwr/model.py`.  The model finds the functions it calls through that module, at the moment it calls them.  Therefore, rebinding a name on `ssga.bwr_toy` does **not** reach the model.

For example, this has no effect on the model's solves:

```python
import ssga.bwr_toy, toybwr

def my_wrapper(*args, **kwargs):    # any function; this one just calls the solver
    return toybwr.power_iteration(*args, **kwargs)

ssga.bwr_toy.power_iteration = my_wrapper    # the model never calls this
```

Only later look-ups of `ssga.bwr_toy.power_iteration` see the wrapper.  (Before the package split, the same rebinding did reach the model.  If your code relies on that, change it.)

Rebinding `toybwr.model.power_iteration` does not reach the model's solves either.  `power_iteration` is the public, checked eigenvalue solver for your own calls, and the model does not call it during an evaluation.  Instead, each eigenvalue solve of an evaluation goes through the model's private solver table, `toybwr.model._SOLVERS`, under the name `"cheb-v0"`.  The model looks up that entry each time it solves.  (The leading `_` marks a private name: it is not part of the frozen interface.)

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

2. Build a model and evaluate loadings as usual, through `toybwr` or through `ssga.bwr_toy`.  There is only one table, so the patch reaches the model whichever name you built it through.
3. Check the count.  For one evaluation of one loading on the 240-assembly core, `calls` is a little over 100.  The exact count depends on the loading, because the rod search takes a different number of steps on each loading.  The results are the same numbers as without the wrapper.
4. When you have finished, put the original back:

   ```python
   toybwr.model._SOLVERS["cheb-v0"] = original
   ```

The table entry covers the solves of `evaluate_patterns` and `evaluate_loading`.  It does not cover `solve_core`, or the one solve the model makes when you build it.

In the same session, the three rebindings give these counts for one evaluation of one loading on the 240-assembly core:

| Rebinding | Wrapper calls during one evaluation |
|---|---|
| `ssga.bwr_toy.power_iteration = my_wrapper` | 0 |
| `toybwr.model.power_iteration = my_wrapper` | 0 |
| `toybwr.model._SOLVERS["cheb-v0"] = my_wrapper` | a little over 100, depending on the loading |

The two 0 counts hold for every loading.

Other ways to change the model:

- Patch a class attribute of `ToyBWR`.  There is only one class, so a patch there reaches the model through both names.
- Change an instance attribute of a built model, such as `m.ctl`, `m.lim` or `m.Ainv_hot`.  These behave as before, whichever name you built the model through.

Do not change shared module-level objects such as `RELEASED_DATA_SHA256` while a program runs.

## 13.5 Errors through `ssga.bwr_toy`

- `ssga.bwr_toy.ToyBWRInputError` is the same class as `toybwr.ToyBWRInputError`.  Catch either name, or `ValueError`.
- Every message is the same through either name.  A message about a data file names only the file name, which is the same in `toybwr/data/` and `ssga/data/`.
- The ready-made problems check the keys you pass to `evaluate(X)` through `decode`, so a bad key array gives the `decode` message of section 7.4.
- `python -m ssga.bwr_toy` prints the same error lines, with the same exit codes, as `python -m toybwr`.  The missing-data-file line of section 7.5 was checked through both commands.
- Where an earlier version raised `ValueError` for a bad data file or key file, it now raises `ToyBWRInputError`, which is a `ValueError`; on the command line, the line now reads `error: ToyBWRInputError: ...` where it read `error: ValueError: ...`.  A missing key in a data file used to raise a bare `KeyError`; it now raises `ToyBWRInputError` with the key's name.

## 13.6 The same identifier through `ssga.bwr_toy`

`ssga.bwr_toy` gives you the same version objects as `toybwr`:

```python
import ssga.bwr_toy, toybwr
ssga.bwr_toy.MODEL_VERSION is toybwr.MODEL_VERSION    # True
```

The same holds for `__version__`, `RELEASED_DATA_SHA256` and `data_sha256`.  A model built through either name reports the same identifier for the same data content.

`python -m ssga.bwr_toy --version [--data PATH]` prints the identifier and stops, and every table run of `python -m ssga.bwr_toy` prints the `model:` line on the error stream, as `python -m toybwr` does.  Without `--data`, it uses `ssga/data/bwr_toy_data.json`, which has the same content as `toybwr/data/bwr_toy_data.json`, so both commands print the same identifier.

For the 240-assembly core, all of these give the same identifier, and `data_is_released` is `True` for each:

| Built or run as | `data_path` |
|---|---|
| `toybwr.ToyBWR()` or `ssga.bwr_toy.ToyBWR()` | `<repository root>/toybwr/data/bwr_toy_data.json` |
| `ssga.bwr_toy.model()` (the shared model of the ready-made problems) | `<repository root>/ssga/data/bwr_toy_data.json` |
| `python -m toybwr --version`, `python -m ssga.bwr_toy --version` | — |

Results scored through `ssga.bwr_toy` and through `toybwr` that carry the same identifier can be mixed in one comparison.

The ready-made problems "BWR-cost" and "BWR-margin" also carry the identifier, as the attribute `model_version` of each problem object.

## 13.7 The identifier in saved GA results

The repository's GA scripts save the identifier with the results they write.  Nothing they saved before is changed: every existing key, column, file and option stays, and older files load and analyze as before.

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

1. Analyze the runs of each identifier separately, or rerun the older runs on the current model version.
2. If you still want to combine them, add `--allow-mixed-models`.  `results.md` then starts with one warning line that names each mixed problem and its identifiers, and `model_versions.json` lists them.  The line has this form:

   ```
   Warning: results combine more than one model version (--allow-mixed-models): <problem>: <id1> (<n1> runs), <id2> (<n2> runs)
   ```

   If more than one problem is mixed, the same line names each of them, separated by `; `.  A blank line and the heading `# Benchmark results` follow it.

A raw file saved before the identifier existed has the single value "not recorded" for every problem, so it is analyzed exactly as before.

## 13.9 Results scored before version 2.0.0

Results scored before 2.0.0 carry no identifier, or an identifier of an internal version (1.x or `2.0.0-dev.N`).  Rerun them once on 2.0.0 before you compare them with new results.

## 13.10 Control cells as crossover regions

The reference GA crosses over loadings by region: it exchanges the genes of one randomly chosen control cell between two parents.  It reads the regions from the model, as `m.cell` (the control cell of each position) and `m.n_cells` (the number of cells in the quarter core).

**Terms used in this subsection**

- **Control cell:** the group of four assemblies around one cruciform control blade.  In the quarter core, the cell at the core center holds one position, a cell on a symmetry plane two, and an interior cell four.  Near the core edge, some cells hold fewer than four assemblies in the full core and have no blade.
- **Bladed cell:** a control cell that has a blade.  The model rods only the positions of bladed cells.

In version 2.0.0:

- `m.cell` and `m.n_cells` cover every control cell, with or without a blade, so every position is in exactly one cell.  The base core has 22 cells.  The reference GA crosses over on these cells, bladed or not, with no change to the GA code.  The CPGA does not use the cells.
- `m.cell_bladed` is new.  It gives, for each cell, `True` if the cell has a blade and `False` if it does not.  The base core has 17 bladed cells.

For example:

```python
import toybwr
m = toybwr.ToyBWR()
print(m.n_cells, m.cell.shape, int(m.cell_bladed.sum()))
```

You should see `22 (60,) 17`.

The names and the way you call them are unchanged, but the values of `m.cell` and `m.n_cells` differ from those of the model before the correction of the control cells.  Therefore, a GA run made with the earlier cells is not repeated exactly, even with the same seed.

# 14. Interface tables

The manual holds the full tables of the model's public names, as names of the package `toybwr`.  This guide does not repeat them, so that there is one copy.  Every name keeps its signature, shape, unit and meaning from version to version.

## 14.1 Table 6: functions, constants and the class

See the manual, section 8.3, "Public Names (Table 6)".

## 14.2 Table 6 (continued): methods of a built model `m`

See the manual, section 8.3.  The attributes of a built model that you are most likely to use are in section 2 of this guide.  Table 7, the result keys, is in section 5.1 of this guide and in section 8.4 of the manual.

# 15. Known limits

The model is a toy, and its numbers are not plant numbers.  The manual's section 12, "Known Limits", states each known limit of the model's own calculation with its measured size.  This guide gives what each limit is, its main figures and what you should do, and points to the manual for the full measured sizes, so that there is one copy.

## 15.1 Flux error on slow-converging loadings

On some loadings, mostly with control rods in, the solve's flux converges less tightly than the model's own check requires.  In version 2.0.0, five difficult, deeply rodded maps of the 764-assembly core (a map is one loading at one depletion state and rod position, as one solve sees it) converge with a flux error above 1 × 10⁻⁴, up to 1.3416 × 10⁻⁴, while k-eff stays within 1 × 10⁻⁶.  The project lead, who owns the model's goals and decides its open questions, accepted these measured values, and the manual lists them in Table 12-1 (see the manual, section 12.1).  Every other map in the stored difficult-loading and regression sets, on every core, meets 1 × 10⁻⁴.

For comparing loadings and optimizers on this model, you need do nothing: the same loading always gets the same numbers.  Do not read the bundle powers of a slow-converging loading as closer than about 1.4 × 10⁻⁴ to the fully converged solution of the model's own equation.  This applies to deeply rodded hot states at the beginning of the cycle, where the measured cases lie, and the five that miss 1 × 10⁻⁴ are on the 764-assembly core.  The model gives no per-loading signal of this error: each of these solves meets its own stopping test, so the diagnostic keys (section 5.2) do not flag it.  See the manual, section 12.1.

## 15.2 Batch dependence: results can shift slightly with the other loadings in a batch

A loading's power-shape results (`rpf_states` and `rpf_max`) can differ slightly with the other loadings in the same batch call, and on the 560- and 764-assembly cores this goes beyond the model's reproducibility limits: up to 1.9 × 10⁻⁴ on the 560-assembly core and 1.2 × 10⁻³ on the 764-assembly core, against a limit of 1 × 10⁻⁴.  On the 764-assembly core, the exposures at each state (`E_states`) also go beyond their limit of 1 × 10⁻³ GWd/t, up to 1.3 × 10⁻³ GWd/t.  `pbpr`, `violations`, `cv`, `E_target`, k-eff, cycle length, costs and rankings stay within their limits.

What you should do:

1. Compare loadings only with other loadings scored the same way.
2. If exact power-shape values or exposures matter, for example for your final candidates, rescore those loadings one at a time, with one loading per call.

You should then see power-shape values and exposures that do not depend on any other loading.  See the manual, section 12.2, for the measured sizes.

## 15.3 How close the solve is to an exact diffusion answer

The model solves its diffusion equation with one node per assembly, which results in a k-eff about 57 to 84 pcm too high on the released cores' reference loadings, against an infinitely fine mesh of the same equation.  The error is built in and the same for every loading scored, so it does not blur comparisons on the model.  However, it matters only when you compare with a finer-mesh or nodal code.  See the manual, section 12.3.

## 15.4 Extrapolated cycle lengths: overestimated, and ordered coarsely on the larger cores for loadings packed with fresh gadolinia fuel

A cycle length extrapolated past the depletion window overestimates the cycle length, more the further it reaches (section 5.1, and the manual, section 4.7).  Under `fresh_types="all"`, loadings made from random keys load nearly all fresh fuel and are still above the target k-eff at the end of the 11-step depletion window, so every one of their cycle lengths is extrapolated far past it, and a similarly coarse ordering to that of A and B should be expected on the larger cores.  The model does not limit the number of fresh bundles.  Therefore, whatever generates your loadings must control the number of fresh bundles, or you can choose fewer types (section 2.2).

A choice of A and B only, `["A", "B"]`, keeps the 7-step window but offers twice the fresh candidates of the default problem, so loadings made from random keys are also extrapolated two steps or more past the window, most of all on the 560- and 764-assembly cores: 39 of 300 random loadings (13%) on the 240-assembly core, and 10 of 10 on each of the larger cores, with the keys of section 2.2.  On the 560- and 764-assembly cores, their cycle lengths order them only coarsely, at a Spearman rank correlation of 0.692 and 0.526 (section 5.1).  The same advice holds: whatever generates your loadings must control the number of fresh bundles (section 2.2).

## 15.5 The fuel curves are used beyond their stated range

The k-inf curves are stated to be accurate up to 40 GWd/t, while the bundles in a cycle reach 52 to 65 GWd/t on every problem and 58 to 68 GWd/t on a choice that holds a library type, so the late part of each cycle rests on the curves beyond that range, although k-inf stays positive there (the manual, section 12.4 and Appendix J.5).

# Appendix A. UC-001: Score a batch of loadings

## Goal

You have an optimizer, for example a GA, that proposes loadings and needs a score for each.  You want to score a whole batch of loadings in one call and read, for each loading, the numbers you need: cycle-length shortfall, cost or thermal margin, and the constraint violation.

**Terms used in this appendix**

- **Loading:** one arrangement of fuel bundles in the core.
- **Batch:** the loadings you pass to the model in one call.  **P** is the number of loadings in the batch, 1 or more.  A GA calls its batch a population.
- **Keys:** an encoding of a loading as a real vector, one number from 0 to 1 per candidate bundle, for optimizers that search a continuous space.  The model's decoder (`decode`) turns keys into loadings.
- **Candidate:** one bundle of the inventory that the model can load.  The 240-assembly core has 78 candidates for 60 positions (a quarter core).
- **Feasible:** a loading with a constraint violation (`cv`) of 0: it meets both the bundle power limit and the shutdown margin limit.

## Prerequisites

- You have installed the required packages: `python -m pip install -r requirements.txt`, from the repository root.
- You run Python from the repository root, the folder that holds `toybwr/`.  A script stored outside the repository runs with the repository root on `PYTHONPATH` (section 1).
- You know the core size you want.  This appendix uses the 240-assembly core, the default.

## Steps

1. Build the model:

   ```python
   import numpy as np
   import toybwr

   m = toybwr.ToyBWR()        # the 240-assembly core
   print(m.n_cand, m.n_pos)   # 78 candidates, 60 positions
   ```

   You should see `78 60`.

2. Make a batch of keys, one row per loading.  Here, 75 random loadings:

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

   You should see `(75,) (75, 8, 60)`.  Every per-loading result has one entry per loading, in the order of the rows of `X`.

4. Check the two diagnostic keys:

   ```python
   print((r["n_solve_unconverged"] == 0).all(), r["search_converged"].all())
   ```

   You should see `True True`.  If not, the loadings whose entries differ rest on a solve or rod search that did not converge.  Treat their numbers with care (section 5).

5. Read the numbers you score with:

   ```python
   shortfall = r["shortfall"]   # EFPD below the 620 EFPD target; 0 if the cycle is long enough
   cost = r["cost"]             # fresh-fuel cost, million US dollars
   pbpr = r["pbpr"]             # peak bundle power ratio; the limit is 1
   cv = r["cv"]                 # sum of the normalized violations; 0 means feasible
   feasible = cv == 0
   print(feasible.sum(), "of", len(cv), "loadings are feasible")
   ```

   Section 5 lists every result key with its unit.

6. Save the version identifier with your scores:

   ```python
   version = r["model_version"]
   print(version)
   ```

   You should see one text string of the form `bwr-toy-2.2.0+data.<12 hex characters>`.  Save it with every result you keep (section 6).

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

**By candidate ids.**  If your optimizer works on loadings directly, skip the keys and pass candidate ids, one per position, to `evaluate_patterns`.  Each candidate may appear at most once in a loading.

**By fuel type and exposure.**  If your loadings are not drawn from the inventory, for example in a multi-cycle study, give a fuel-type index and a beginning-of-cycle exposure (GWd/t) for each position, and mark the fresh bundles:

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

**Warning.**  If you leave out `fresh`, the model does not know which bundles are fresh, so the fresh-fuel cost and the fresh-bundle count are zero:

```python
r0 = m.evaluate_loading(t, E0)
print(r0["cost"], r0["n_fresh"])
```

You should see `[0.] [0]`.  Pass `fresh`, or your own `cost` and `n_fresh`, whenever you score on cost.

**One loading at a time.**  You can pass a single loading as a one-dimensional array.  The model treats it as a batch of one, and every result keeps the batch axis:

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
| A loading's power-shape numbers, or on the 764-assembly core its exposures, differ slightly between two runs with different batches | The batch effect (section 15.2). | Compare loadings scored the same way; rescore final candidates one at a time. |
| `L_efpd` far above the 620 EFPD target, or negative | The cycle length of a loading still above the target k-eff at the last state is extrapolated, and far past the window it overestimates by hundreds of EFPD.  A negative `L_efpd` is extrapolated back from the peak, for a loading that never reaches the target. | Score with `shortfall` with confidence: it is 0 for every loading extrapolated past the window.  Read `L_efpd` together with `L_extrapolated` and `L_extrap_efpd` (section 5.1). |
| Results from two runs carry different `model_version` values | They come from different model versions or data. | Do not compare them together; rerun the older results on the current version. |
| `No module named toybwr` | Python was not started in the repository root, or a script stored outside the repository was run without the root on `PYTHONPATH`. | Change to the repository root and start again. For a script stored elsewhere, run `PYTHONPATH=/path/to/repository python /path/to/script.py` (POSIX shell), or keep the script in the repository root. |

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

2. Check the output.  You should see:
   - on the error stream, one line `model: <identifier>`;
   - on standard output, the header `pattern  L_EFPD  shortfall  n_fresh  cost_M$  PBPR    RPFmax   SDM     cv` and one row, numbered 0:

     ```
     pattern  L_EFPD  shortfall  n_fresh  cost_M$  PBPR    RPFmax   SDM     cv
           0   717.4       0.0       24    28.80   1.296   2.536  0.0141  0.296
     ```

   The command exits with code 0.
3. For another core, add `--data`:

   ```
   python -m toybwr --reference --data toybwr/data/bwr_toy_data_764.json
   ```

4. To see only the version identifier, run `python -m toybwr --version`.

## Expected result

One table row for the reference loading, with cycle length (EFPD), shortfall (EFPD), number of fresh bundles, fresh cost (M$), peak bundle power ratio, peak relative power, SDM (Δk) and constraint violation, and the identifier of the model and data that produced it.  The numbers match those quoted in the manual for the same model version.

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

Results sized for the larger core: 182 candidates and 140 positions for 560 assemblies, 247 and 191 for 764.  The identifier names the larger core's data file.

## Common mistakes and how to recover

| What you see | Why | What to do |
|---|---|---|
| `ToyBWR.decode(keys) [bwr_toy_data_560.json]: keys must have shape (P, 182); got (3, 78)` | The keys were sized for the 240-assembly core. | Use `m.n_cand` for the number of keys. |
| `core_data_path(n_assemblies): n_assemblies must be 240, 560 or 764; got 300` | No core of that size is released. | Use 240, 560 or 764. |
| Power-shape results, and on the 764-assembly core the exposures, shift slightly between batches | The batch effect is larger on these cores (section 15.2). | Compare loadings scored the same way; rescore final candidates one at a time. |
| Results of two cores mixed in one comparison | Different cores give different identifiers. | Compare results of one core at a time. |

# Appendix D. UC-004: Confirm the model is healthy before a comparison

## Goal

Before you compare optimizers, or new results with old ones, you want to know that your installation runs the released model and gives the released numbers.

## Prerequisites

- The required packages are installed, including pytest (section 1, step 1).
- A terminal is open in the repository root.

If your copy has no GA code (no `tests/` and no `ssga/` folder next to `toybwr/`), run `python -m pytest toybwr/tests` in step 1 instead of `python -m pytest tests`, and go on from step 2.

## Steps

1. Run the whole suite:

   ```
   python -m pytest tests
   ```

2. Read the last line.  You should see only passed and skipped tests, and no failures or errors.
3. If a lock test fails, read the reproducibility part of each "not bit-identical" line: `within` means that your numbers are within the model's stated limits, and `exceeded` means that they are not.  Section 9, "Messages of the model-only run", says what to do in each case.
4. Read the version identifier of the model you will use: `python -m toybwr --version`.  Check that `m.data_is_released` is `True` for each model you build.

## Expected result

Every test passes.  Your results will carry the released identifier, without `.local` or `.modified`.  On a problem with a choice of fresh types, the identifier also carries a selection part, `.types.` and 12 characters (section 2.4).  That part is normal.

## Common mistakes and how to recover

| What you see | Why | What to do |
|---|---|---|
| `... differs from the released data file used for the baseline ...` | A released data file was changed. | Restore it (section 9, "A released data file was changed"). |
| `ssga/data/<file> differs from toybwr/data/<file> (the canonical file) ...` | The two copies of a data file differ. | Restore the released copy of each named file (section 9, "The two copies of a data file differ"). |
| `... largest difference <d> exceeds the lock tolerance <t>; numpy <a> for the baseline, numpy <b> for this run` | Your numpy version differs from the baseline's, or the code was changed. | Install the baseline's numpy version, or restore the code (section 9, "Your numbers differ from the released numbers"). |
| `<case>/<key>: not bit-identical to the baseline _2.2.0; ...; reproducibility limit <limit>: within; ...`, from `python -m pytest toybwr/tests` | Your numpy version or BLAS setting differs from the baseline's.  Your numbers are within the model's stated limits, but not bit-identical. | Install the baseline's numpy version (section 9, "Messages of the model-only run").  Until the run passes, compare only results made on this installation. |
| `... reproducibility limit <limit>: exceeded; ...` or `standard output differs from the baseline _2.2.0`, from `python -m pytest toybwr/tests` | A data file or the code was changed, or your numpy version or BLAS setting differs from the baseline's. | Look first for the data-file line; then follow section 9, "Messages of the model-only run".  Do not use results from this installation in a comparison until the run passes. |
| `Interrupted: N errors during collection` | numpy is not installed. | Run `python -m pip install -r requirements.txt`. |
| `ERROR: file or directory not found: tests` and `no tests ran` | Your copy has no GA code, so it has no `tests/` folder. | Run `python -m pytest toybwr/tests` instead. |

# Appendix E. UC-005: Inspect one design in detail

## Goal

You have one loading you care about, for example the best one an optimizer found, and you want to see why it scores as it does.

## Prerequisites

- You have the loading as keys, as candidate ids, or as fuel types and exposures.

## Steps

1. Evaluate the loading on its own, as a batch of one (section 3.4), for example `r = m.evaluate_patterns(m.decode(X[0]))` for the first loading of a batch of keys `X` (section 10, step 1).  This works on any problem.  The reference loading, `m.reference_pattern`, exists only on the default problem; on a model built with a choice it is `None`.
2. Check the diagnostic keys (section 5.2).
3. Read the cycle history, the rod positions and the shutdown margin parts, as in section 10, steps 2 and 3.
4. Read whether the cycle length was extrapolated past the last state, `r["L_extrapolated"][0]`, and how far, `r["L_extrap_efpd"][0] / 97.83` in steps, as in section 10, step 2.  A cycle length extrapolated far past the window overestimates the cycle length (section 5.1).
5. Draw core maps of the power, exposure or Haling target, as in section 10, step 4.
6. Check which states count toward the thermal limit with `r["n_lim"]` (section 5.1).

## Expected result

For each state: hot all-rods-out k-eff, rodded k-eff, rod-search parameter, rodded bundle powers and exposures; the beginning-of-cycle all-rods-out power and the Haling target; the peak relative power; the stuck-rod k-eff and the reactivity rise; and the two diagnostic keys.  For the loading: the cycle length, whether it was extrapolated past the last state, and how far.

## Common mistakes and how to recover

| What you see | Why | What to do |
|---|---|---|
| Results have a leading dimension of 1, for example `r["L_efpd"]` is `[717.42030282]` | A single loading is a batch of one; results keep the batch axis. | Index with `[0]`, for example `r["L_efpd"][0]`. |
| A map looks scrambled | The per-position results are in the order of `m.nodes`, not row by row of a square. | Place them with `m.nodes`, as in section 10, step 4. |
| `p_haling` is `None` | The data file's rods are not ranked by the Haling target (`control.rank_by`). | Use a released data file, or another map. |
| A cycle length far above the 620 EFPD target, for example 1081.68 EFPD for the reference loading of the 560-assembly core | The cycle had not ended at the last state, so the model extrapolated it, here 4.06 steps past the window.  The extrapolation overestimates the cycle length, more the further it reaches: a median of +370 EFPD at 4 to 6 steps on the default problem (manual, Table 4-1). | Check `L_extrapolated` and `L_extrap_efpd` (section 5.1).  Read a cycle length extrapolated far past the window as a sign of a reactive loading, not as a predicted cycle length. |
| The power shape or, on the 764-assembly core, the exposures differ slightly from the same loading inside a batch | The batch effect (section 15.2). | For one design, use the batch-of-one numbers. |

# Appendix F. UC-006: Find where a model input comes from

## Goal

You want to know where a number in the model comes from and how far to trust it.

## Prerequisites

- You know which input you are asking about, or its key in a data file.

## Steps

Follow section 11.

## Expected result

For the input: its value in version 2.2.0, a published source or "assumed, no published source found", the reasoning, a verdict and a grade of evidence.  For the hot blade worth, the bundle power limit and the diffusion parameters, an appendix of the manual gives more detail.  For the fuel-type library, the manual's Appendix J, "Fuel-type library", gives every type's curve, the rules with their sources and grades, and the cost basis.

## Common mistakes and how to recover

| What you see | Why | What to do |
|---|---|---|
| The data file holds a value that differs from the manual's table | The file is not a released one, or it belongs to another model version. | Check `m.data_is_released` and `m.version`. The manual quotes version 2.2.0. |
| An input you are looking for is not in the table | The table lists the key inputs and model-form choices, not every number. | Read the data file's key and the manual's physics section. |

# Appendix G. Glossary

Terms marked **(GA code)** concern only the GA code's way in to the model.  They appear in the user guide's glossary appendix and are left out of the manual's, so that the manual stays independent of any one optimizer.

| Term | Definition (plain language) | Example |
|---|---|---|
| Active fuel height (active height) | The length of a fuel rod that holds fuel, without the end plugs and the plenum. It is the length over which the assembly loadings are given per meter. | 3.81 m, `loading_basis.active_height_m`. |
| Adapter (`ssga.bwr_toy`) (GA code) | The GA-side module through which GA code reaches the model. It holds no model code of its own: it hands GA code the model's objects under their old names, and it holds the GA glue. | `ssga.bwr_toy.ToyBWR is toybwr.ToyBWR` gives `True`. |
| Albedo (α) | The fraction of neutrons leaving the core at its edge that are sent back in. 1 is a perfect mirror; 0 sends nothing back. | The model uses 0.85. |
| All-rods-out (ARO) | The state of the core with every control blade withdrawn. | The hot ARO k-eff decides the cycle length. |
| Assembly loading | The mass of U-235, or of Gd2O3, in one fuel assembly per meter of active fuel height, in kg/m. Data keys `u235_kg_per_m` and `gd2o3_kg_per_m` of each fuel type; `m.fuel_loadings()` returns them. The model does not use them in any calculation. | Type A: 1.984252 kg/m U-235 and 0.245299 kg/m Gd2O3. |
| B0 | The baseline of the original model, before version 2.0.0, stored as the `_v0` baseline files. Version 2.0.0 does not compare its results with it, but its tests check that the files stay as released; their names and descriptions still say B0. | `test_b0_kept_unchanged` |
| Baseline (`_2.2.0`, `_2.0.0`) | The regression baseline of a model version: the stored outputs that the model's own lock tests compare with. Version 2.2.0 compares with `_2.2.0`. `_2.0.0`, the baseline of version 2.0.0, is kept unchanged as its record. The messages name the baseline by its tag. | `c240_base/keff: not bit-identical to the baseline _2.2.0` |
| Batch dependence (batch effect) | A loading's results changing slightly with the other loadings evaluated in the same call. It is judged against the same limits as the reproducibility limits, but it is a different check: it compares a loading's results in different batches, not a result with the released baseline. | Up to about 1 × 10⁻³ on relative powers on the 764-assembly core (see "Known limits"). |
| Batch of one | A single loading passed as a one-dimensional array and treated as a batch with one row. Results keep the batch axis. | `m.decode(keys[0])` gives shape (1, 60). |
| Batch (P) | The loadings you pass to the model in one call. P is the number of loadings in a batch, 1 or more. | P = 1 for an optimizer that scores one loading at a time. |
| Before/after report | The comparison of old and new model outputs that the customer receives for each approved change that moves numbers. | |
| Beginning of cycle (BOC) | The first depletion state of a cycle, before any fuel is burned in that cycle. | State 0 of `rpf_states`. |
| Bit-identical | The same data type, shape and raw bytes. No tolerance is allowed. | The model's own lock tests check each stored output for this. |
| Blade worth (hot, cold) | How much a fully inserted control blade lowers the k-inf of the assemblies next to it, as a Δk on k-inf. "Hot" is at operating conditions (about 45% void); "cold" is at shutdown. | Hot 0.22; cold 0.16. |
| Bladed cell | A control cell that has a control blade. Only the nodes of bladed cells are ever rodded, and only a bladed cell can be the stuck rod. | `m.cell_bladed` |
| BLAS thread | A worker thread of the linear-algebra library that numpy and scipy use. With more than one thread, the order of additions can change, and so can the last bits of a result. | The model's own tests pin one BLAS thread. |
| Burnout exposure (`E_bo`) | The exposure at which the gadolinia in the gadolinia rods is essentially used up, so that the bundle's k-inf reaches its peak. | 2.4 GWd/t per wt% Gd2O3 in the library: 9.6 GWd/t for `E45G4`. |
| Calculation notebook | A rerunnable record of a calculation, from which the same numbers can be obtained again. The developers' notebooks are team records and are not shipped with the code; Appendix G.5 of the manual lists the ones the manual rests on. | The developers' notebook that reproduces the hot blade worth of 0.22. |
| Candidate | One bundle of the inventory that the model can load into the core. | The 240-assembly core has 78 candidates for 60 positions. |
| Chebyshev acceleration | A way of combining successive power-iteration results so that the solve converges in far fewer steps. It needs an upper bound on the dominance ratio. | |
| CMFD (in this project) | Short for coarse-mesh finite difference. Here it means only the model's plain coarse-mesh finite-difference diffusion solve. It is not the CMFD acceleration method of Smith (1983). | |
| Coarse-mesh error | The difference between the model's answer with one node per assembly and the exact answer to the same diffusion equation. | About 81 pcm in k-eff on a two-zone test core; +57 to +84 pcm on the released cores' reference loadings. |
| Coarse-mesh finite-difference diffusion solve | The model's way of finding k-eff and the power shape: one node per assembly, one energy group, two dimensions, neighbors coupled by a plain finite-difference term, no nodal correction. | |
| Constraint violation (cv) | The sum of the two normalized violations, of the bundle power limit and of the shutdown margin limit. 0 means both limits are met. | The result key `cv`. |
| Context (of a message) | The first part of an error message, before the colon: the data file and key, or the function and argument, where the problem is. | `ToyBWR.decode(keys) [bwr_toy_data.json]` |
| Control cell | The group of four assemblies around one cross-shaped control blade. The blades are centered on the core, so in the quarter core the center cell holds one node, a cell on a symmetry plane two, and an interior cell four. Near the core edge, a cell with fewer than four assemblies in the full core has no blade. In the model, each assembly of a rodded control cell takes the full blade worth. | 22 cells in the base core's quarter, 17 with a blade. |
| CPR, MCPR, OLMCPR, SLMCPR | Critical power ratio (critical power over actual power); its minimum over the core; the operating limit on that minimum; the safety limit. | OLMCPR about 1.44 for GE-14-class fuel. |
| Critical power | The bundle power at which boiling transition begins on the fuel rods, for the bundle's flow and conditions. | |
| Data file | A JSON file that holds every number that describes one core (240, 560 or 764 assemblies). | `toybwr/data/bwr_toy_data.json` |
| Data hash | A fingerprint (SHA-256) of a data file's numbers and settings, leaving out its `about` text. Any change of a value gives a different hash. | The 12 characters after `+data.` in a version identifier. |
| Default problem | The model built with no choice of fresh types: the data file's own inventory, with the fresh types A and B. Its identifier has no selection part. | `ToyBWR()` |
| Depletion window | The number of depletion steps that one evaluation follows, each 2.5 GWd/t of core-average exposure. It is the data file's `cycle.n_steps`, 7 in the shipped files, except on a problem whose choice of fresh types holds a library type, where it is 11. A cycle that has not ended at the last state of the window has its cycle length extrapolated past it. | `m.n_steps`; the last state is at 684.78 EFPD with 7 steps and 1076.09 EFPD with 11. |
| Descriptors | The three numeric keys of a fuel-type record that say what the fuel type is made of: `enrichment_wt_pct`, `gd2o3_wt_pct` and `n_gd_rods`. The model uses them only to check the assembly loadings. | E45G4: 4.5, 4, 12. |
| Diagnostic keys | The two result keys that say whether each loading's solves and rod searches converged. | `n_solve_unconverged`, `search_converged` |
| Differential rod worth | The reactivity a control rod removes per unit length of insertion at a given position. | |
| Diffusion area (L²) | D divided by Σa in one-group theory. It measures how far a neutron spreads before it is absorbed; larger means more leakage. | Hot: 1.3 / 0.013 = 100 cm². |
| Docketed vendor licensing document | A report a fuel or reactor vendor files with the NRC for a licensing action. A primary source for design data, but not peer reviewed and not an NRC endorsement of each value. | R47, R48, R49 |
| Dominance ratio | A number between 0 and 1 that measures how quickly the flux iteration of a solve settles. The closer it is to 1, the more iterations the solve needs. | Up to about 0.999 on some rodded loadings of the 764-assembly core. |
| EFPD | Effective full-power days: the length of a cycle counted as days at full power. | The target cycle length is 620 EFPD. |
| Eigenvalue solve | One calculation of k-eff and the flux shape for a loading at one depletion state. One evaluation makes many of them. | |
| Enrichment (wt% U-235) | The weight percent of the fissile isotope U-235 in the uranium of a fuel type. Data key `enrichment_wt_pct`. | 4.2 for type A; 4.2 to 4.9 for the library. |
| Evaluation-time check | A check that runs each time you call a checked function. | The shape check of `decode`. |
| Evidence grade | How strong the evidence for a model input is: Strong (several independent sources agree), Moderate (one good source) or Weak (indirect or dated sources, or none). | The boundary albedo: Weak. |
| Exception | Python's way of stopping a call with an error. Each exception has a class (its kind) and a message. | `ToyBWRInputError` |
| Extrapolated cycle length | A cycle length found past the last state of the depletion window, because k-eff there is still at or above the target. It is a straight-line estimate that overestimates the cycle length, more the further it reaches. Result keys `L_extrapolated` (whether) and `L_extrap_efpd` (how far past the last state, in EFPD). | The 560-assembly reference loading: 1081.68 EFPD, 396.90 EFPD past the last state. |
| Feasible | A loading with a constraint violation (`cv`) of 0: it meets both the bundle power limit and the shutdown margin limit. | |
| Final version | The one model version released to users, on the numbers of the last internal step. | 2.0.0 |
| Fine-mesh answer | The result of the same diffusion problem solved with each assembly split into many small nodes, used as the accurate reference when measuring the error of one node per assembly. | 8 × 8 sub-nodes per assembly, extrapolated. |
| Fresh-type choice (`fresh_types`) | The fuel types that a user allows to be loaded fresh on one problem, given when the model is built: `None` (the default problem), `"all"` or a list of names. Also called the fresh-type selection. | `ToyBWR(fresh_types=["E45G4"])`; `--fresh-types E45G4,E46G4` |
| Fuel-type library | The 40 fuel types, 4.2 to 4.9 wt% U-235, without gadolinia or with 2, 4, 6 or 8 wt% Gd2O3 in each of 12 gadolinia rods, that each data file defines besides A and B and marks `"library": true`. | `E42G0` to `E49G8` (manual Appendix J). |
| GA glue (GA code) | The parts that exist only to serve the GA harness: the shared model `model()`, the ready-made problems BWR-cost and BWR-margin, and `register`. They stay with the GA code. | |
| Gadolinia rod (Gd rod) | A fuel rod that holds gadolinium oxide (Gd2O3) as a burnable absorber. Data key `n_gd_rods` counts them per assembly. | 12 in each library type with gadolinia; 8 in type A. |
| Gd2O3 loading (wt% Gd2O3) | The weight percent of gadolinium oxide in the fuel of each gadolinia rod. Data key `gd2o3_wt_pct`: 0 for a type without gadolinia, 5.0 for A and 3.75 for B (`null`, not stated, for A and B in data files of version 2.1.0). Not to be confused with the assembly loading of Gd2O3, in kg/m. | `E45G4` has 4 wt% Gd2O3. |
| Guarded copy (GA code) | A data file kept in two places, the model's folder `toybwr/data/` and the GA code's folder `ssga/data/`, with a test that fails if the two ever differ by one byte. | `ssga/data/bwr_toy_data.json` and `toybwr/data/bwr_toy_data.json` |
| Haling target | A power shape that stays constant over the cycle. The model inserts control rods where the power most exceeds it. | The result key `p_haling`. |
| Hold-down | How much k-inf the gadolinia takes away from a fresh bundle, compared with the same bundle without gadolinia. | About 0.30 for the 12 gadolinia rods of a library type, plus 0.002 per wt% Gd2O3. |
| Hot path | The functions that one evaluation calls many times. They check no inputs, so that checks cost nothing per call; the checks run once, at the entry points that take user input. | `ToyBWR.critical_search` and `ToyBWR.rod_fraction` are on the hot path. |
| Import isolation | The rule, checked by a test, that the model package never loads any GA code. | |
| Integral rod worth | The total reactivity a control rod removes when inserted to a given position. | |
| Internal version (step) | A model version on the developers' branch that brings in one approved change, with its own identifier, baseline and report. It is not released to users. | `2.0.0-dev.1` |
| Iteration cap | The largest number of iterations one eigenvalue solve may make. | 5000 |
| k-eff | The neutron multiplication of the whole core, with leakage. | |
| Kendall tau | A measure of how well two orderings of the same items agree: 1 is the same order, 0 no relation, −1 the reverse order. | 0.94 between the 1.0.0 and 2.0.0 orders of 300 loadings on the 240-assembly core. |
| Keys (random keys) | An encoding of a loading as a real vector, one number per candidate, for optimizers that search a continuous space. Sorting the keys decides which candidates are loaded and where. | A (P × 78) array for the 240-assembly core. |
| k-inf | The neutron multiplication of one assembly type in an infinite lattice, with no leakage. | |
| Krylov solver | An eigenvalue solver that builds its answer from a growing set of repeated operator products. | The batched Lanczos solver the developers timed. |
| Lattice calculation | A calculation of one fuel assembly with mirror boundaries, standing for an infinite array of identical assemblies. | R8, R9 |
| Library type | One fuel type of the fuel-type library. Its name says what it is: `E`, the enrichment in tenths of a percent, `G` and the Gd2O3 content in wt%. It enters a problem only as a chosen fresh type. | `E45G4`: 4.5 wt% U-235, 4 wt% Gd2O3. |
| Linear reactivity model | A model of fuel reactivity as a straight line in exposure, used to estimate cycle length. The model uses a two-mode form for fuel with gadolinium. | Equation 1 (Section 4.3). |
| Loading basis | The assembly dimensions on which the assembly loadings are derived: the active height and the number of fuel rods, in the data file's section `loading_basis`, with the uranium mass of `cycle.assembly_mass_tHM`. | 3.81 m, 92 rods, 180 kg of uranium. |
| Loading (loading pattern) | One arrangement of fuel bundles in the core: which candidate sits in each position. Not the same as an assembly loading, which is the U-235 or Gd2O3 of one fuel assembly per meter (see "Assembly loading"). | The data file's `reference_pattern`. |
| Load-time check | A check that runs once, when you build a model from a data file. | The JSON and missing-key checks. |
| Lock tolerance | The largest difference the regression lock accepts for one output. It is much tighter than the reproducibility limit. | 1 × 10⁻⁷ on k-eff. |
| Manual | The reference description of the model package `toybwr`, for any optimizer. | `docs/bwr-toy/manual/bwr-toy-manual.md` |
| Map | One loading at one depletion state and rod position, as one solve sees it. Also the two-dimensional array of node values, such as flux or power, that the solve gives for it. | The five maps of the 764-assembly core in the manual's Table 12-1. |
| Mesh refinement | Splitting each node into smaller ones to see how the answer changes as the mesh gets finer. | Halving the node size cuts the model's error to about a quarter. |
| MFLCPR | Maximum fraction of limiting CPR: the operating limit divided by the bundle's CPR, at the most limiting bundle. 1.0 means at the limit. | 0.874 in a sample core edit. |
| Migration area (M²) | The two-group counterpart of the diffusion area. It also counts the distance a neutron travels while slowing down. | 55 cm² for the IAEA benchmark fuel. |
| Model version | The version number of the model's code and physics, in MAJOR.MINOR.PATCH form. | `toybwr.MODEL_VERSION` gives `"2.2.0"`. |
| Nodal method | A solver that represents the flux shape inside each assembly-size node with polynomials or analytic functions, giving near-fine-mesh accuracy with one node per assembly. | NEM, ANM |
| Node | One cell of the diffusion calculation, with one flux value. The model uses one node per assembly. | |
| Node-average (bundle) power | The relative power of one assembly, averaged over the assembly. The model computes only this, not pin powers. | |
| Onion-skin depletion | The way a strong absorber such as gadolinia burns from the surface of the pellet inward, leaving a shrinking black core. | Why the burnout exposure depends mainly on how much gadolinia each rod holds. |
| Optimizer-neutral | Describing and building the model so that any search method can use it, with no GA terms or GA state. | |
| Package | A folder of Python code that you import by name. | `import toybwr` |
| Paired timing | Timing the old and new methods one right after the other, many times, alternating which goes first; the median of the ratios is reported. | |
| Part-length rod | A fuel rod shorter than the full active height, used in some 10x10 BWR assemblies. The model's loading basis treats every rod as full length. | GE14 and GNF2 have 14 part-length rods of 92. |
| pcm | One hundred-thousandth (0.00001) of k-eff. | 81 pcm is 0.00081 in k-eff. |
| Peak bundle power ratio (PBPR) | The peak bundle power over the counted states of the cycle, divided by the 9.0 MWt bundle power limit. Above 1 breaks the limit. | The result key `pbpr`. |
| Peaking allowance | A bundle power limit divided by the core-average bundle power. | 9.0 / 4.6 = 1.96. |
| Per-loading convergence | Each loading's solves stop on that loading's own convergence test, so its numbers do not depend on the rest of the batch. Not in version 2.0.0. | |
| Power iteration | A solve that repeats a flux update until the flux stops changing. | |
| Predictor-corrector depletion | Depleting each step with the mean of the power shapes at the start of the step and at a predicted end of the step. | The data key `control.pc`. |
| Pre-release identifier | A version such as `2.0.0-dev.1` that sorts before `2.0.0` and is marked as not final. | |
| Problem inventory | The candidates a built model offers: the data file's inventory on the default problem, or, with a choice of fresh types, the fresh candidates of each chosen type followed by the data file's burned candidates. | 78 candidates for one chosen type on the 240-assembly core; 1308 for `"all"`. |
| Project lead | The person who owns the model's goals and decides its open questions, for example how the flux error of the five maps of the manual's Table 12-1 is treated. The project's decision log records each decision. | The project lead accepted the measured flux errors of the five maps. |
| Provenance table | The manual's table that gives, for each key model input, its value, its source and how strong the evidence is. | "Where the model inputs come from" |
| Radial peaking factor (RPF) | The largest relative assembly power in the core. | The result key `rpf_max`. |
| Rank flip | Two loadings whose order under an objective changes when they are scored in a batch instead of alone. | |
| Rebinding (monkeypatching) | Assigning a new object to a name in a module, or to an entry of a table in a module, while a program runs. | `toybwr.model._SOLVERS["cheb-v0"] = my_wrapper` |
| Re-export (GA code) | A name in one module that is the very same object as a name defined in another module. | `ssga.bwr_toy.ToyBWR is toybwr.ToyBWR` |
| Reference loading | The conventional starting loading stored in each data file: 40% fresh fuel in a checkerboard, burned fuel on the edge. | `python -m toybwr --reference` |
| Regression baseline | The stored outputs of one model version for a fixed set of loadings. Later runs are compared with it. | |
| Regression lock | The test that evaluates every stored loading again and compares each output with the regression baseline. It fails if any output differs by more than its tolerance. | |
| Relative assembly power | An assembly's power divided by the core-average assembly power. | 1.0 is an average assembly; an error of 0.036 is 3.6% of an average assembly's power. |
| Relative cost (cost index) | The fresh-fuel cost `cost_Musd` of a fuel type, read as an index for comparing types, not as a market price. It scales with enrichment through the front-end plus fabrication cost, and gadolinia adds no cost. | Every 4.5 wt% library type costs 1.39 M$. |
| Released data file | A data file whose content is exactly that of one of the data files shipped with the model version, whatever its name or folder. | `m.data_is_released` is `True`. |
| Repository root | The top folder of the repository, the one that holds `toybwr/`. Run every command from there. | |
| Reproducibility limit | The largest difference the model allows between a result and the released baseline for one output, for example on another installation. | 1 × 10⁻⁵ on k-eff. |
| Residual penalty | The small amount of k-inf a bundle loses for good because of the gadolinia, even after the gadolinia has burned out. | 0.0006 per wt% Gd2O3 in the library: about 0.005 at 8 wt%. |
| Richardson value | An estimate of the infinitely-fine-mesh answer, made by extrapolating from the answers on two meshes, one with nodes half the size of the other. | R(4, 8): from 4 × 4 and 8 × 8 nodes per assembly. |
| Rod group | One bladed control cell on the core diagonal, or two bladed cells that are mirror images across it. The rod search always inserts the cells of a group together. | 10 rod groups in the 240-assembly core. |
| Rod search | The search, at each depletion state, for the control-rod insertion that makes k-eff equal the critical value. | The result key `rod_x`. |
| Round-off level | Differences no larger than the regression lock's tolerance, the size of floating-point rounding. | |
| Selection part | The part `.types.<12 hex>` of the version identifier of a model built with a choice of fresh types. It names the set of chosen types, whatever their order. | `bwr-toy-2.2.0+data.ad4809074f80.types.0df3d3f8e58a` for `["E45G4"]` on the 240-assembly core. |
| Separative work (SWU) | The measure of the effort needed to enrich uranium; its cost is quoted per SWU. | A reference unit cost is 125 dollars per SWU (2017 dollars). |
| Shortfall | How far a loading's cycle length falls short of the 620 EFPD target; 0 if it reaches it. | The result key `shortfall`. |
| Shutdown margin (SDM) | How far below critical the cold core is with the highest-worth control rod stuck out, in Δk. | The limit is 0.01 Δk. |
| Single precision | Storing numbers with about 7 significant digits instead of about 16. Faster but less exact. | |
| Single-mode curve | A k-inf curve with no burnable-absorber rise, which only falls with exposure: `E_bo` = 0 and `k_peak` = `k0`. Every fuel type without gadolinia has one. | `E45G0` |
| Solve method | The numerical procedure that finds k-eff and the flux of the coarse-mesh problem. Changing it does not change the problem being solved. | Power iteration with Chebyshev acceleration. |
| Solver seam | The one method of the model through which every eigenvalue solve of an evaluation goes, so that a solve method can be replaced or wrapped in one place. It also counts the solves that stop at their iteration cap. | `ToyBWR._solve` (private). |
| Spearman rank correlation | A measure of how well two orderings of the same items agree: 1 is the same order, 0 no relation, −1 the reverse order. It is the correlation of the ranks. | 0.970 between the extrapolated and the resolved cycle lengths of the default problem on the 560-assembly core. |
| Speed-up | Old median time divided by new median time for the same batch on the same machine. | 1.5× means the new method takes two thirds of the time. |
| Stuck rod (symmetric set) | The control rod assumed stuck out in the shutdown margin. The model sticks one bladed cell of the quarter core, which stands for a mirror-symmetric set of blades in the full core. | One blade for the center cell, two for a cell on a symmetry plane, four for an interior cell. |
| Tails assay | The U-235 content left in the depleted uranium from enrichment. | The developers assume 0.25 wt% U-235 for the library cost (manual Appendix J.5). |
| Test suite | The set of automatic tests that comes with the repository. You run it with `pytest`. | `python -m pytest tests` |
| Top-10% overlap | The share of the best tenth of the items under one ordering that is also in the best tenth under another. | 26 of 30. |
| `toybwr` | The Python package that holds the toy BWR model, its data files, its tests and its command line, separate from the GA code. | `python -m toybwr --reference` |
| `ToyBWRInputError` | The class of every input error the model raises. It is a kind of `ValueError`, so code that catches `ValueError` also catches it. | `except ToyBWRInputError as e:` |
| Unchecked function | A function that does not check its inputs, because it runs many times in each evaluation. | `haling_shape` |
| Unconverged solve | A solve that reached the iteration cap while its result was still changing by more than its tolerance. | Counted in `n_solve_unconverged`. |
| Unrodded node | A node of a control cell without a blade. It is never rodded, hot or cold, and it is never part of the stuck rod. | 11 unrodded nodes in the base core's quarter. |
| User guide | The how-to document for the model, with code that runs. It is the one document that shows the GA code's way in. | `docs/bwr-toy/user-guide/bwr-toy-user-guide.md` |
| Verdict | How well published sources back a model input: Supports, Roughly supports or Does not support. | The hot diffusion coefficient: Roughly supports. |
| Version identifier (version stamp) | A short text string that names the model version and the content of the data file behind a result, with `.types.` and 12 characters for a choice of fresh types, `.local` for a data file that is not released and `.modified` for settings changed after the model was built. | `bwr-toy-2.2.0+data.<12 hex>` |
| Void fraction | The share of the coolant volume that is steam. | The hot k-inf curves are for about 45% void. |
| Warm start | Beginning a solve from an earlier flux instead of a flat guess. | |
| Wrapper | A function that you put in place of another one. It does something extra, such as counting its calls, and then calls the original function and returns its result unchanged. | A function that counts the model's eigenvalue solves. |
