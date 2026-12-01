---
id: REV-M3.1-GEN-ENG
type: review
author_role: engineer
milestone: M3
version: 1
status: in-review
owner: team
inputs: [PLAN-TASKS-001 v2 (T-M3.1-7), SPEC-TECH-001 v4 (3.1, 3.4, 5.1, 5.6, 7.1 to 7.3, 7.6, 9.3, 9.4), build/prototypes/regression/make_bwr_regression_baseline.py, build/prototypes/regression/bwr_toy_regression_baseline_v0.npz and .json, build/prototypes/regression/b0-repeat-check.md, build/prototypes/v0/]
visible_to: [team-lead, test-engineer, engineer, architect, qa-reviewer]
---

# Independent review of the baseline generator (T-M3.1-7)

**Result: I confirm all three points of T-M3.1-7 for B0.** The script calls only names that exist on main. It covers every case of SPEC-TECH-001 7.1. It runs with no change on a branch where those names come through the adapter.

I found one gap for **later** baselines, not for B0, and raised it to the Test Engineer as **F-0155** (minor): the default file tag, the metadata of step baselines, and the commit in a git worktree. `--tag` and `--commit` work around it by hand.

I reviewed against SPEC-TECH-001 v4, which replaces v3 where they differ. For this script the only differences are in 7.3 and 7.6: how later baselines are named and what their metadata records. Both bear only on F-0155.

## 1. The script calls only names on main

I read every use of the model in the script and checked each name against `ssga/bwr_toy.py` of the v0 export (commit `2de313f9fd1ecc6d00c83d6e9f746afc47066b52`). The B0 run and its repeat (`b0-repeat-check.md`) show that all of them resolve on main.

| Kind | Names the script uses | On main | Route after the split (SPEC-TECH-001 9.4) |
|---|---|---|---|
| Module names | `ToyBWR`, `DATA_PATH`, `BWR_PROBLEMS`, `solve_core` | yes | re-export (`ToyBWR`, `solve_core`); adapter's own (`DATA_PATH`, frozen `ssga/data` value); GA glue (`BWR_PROBLEMS`) |
| Optional module name | `MODEL_VERSION`, read with `getattr(..., None)` | absent, so `None` (correct for v0, 7.3) | re-export |
| Command line | `python -m ssga.bwr_toy --random 5 --seed 0 --data <file>` | yes | adapter `main` (9.7) |
| `ToyBWR` methods | `decode`, `reference_keys`, `evaluate_patterns`, `evaluate_loading` | yes | one class (9.4, last rows) |
| `ToyBWR` attributes | `n_cand`, `reference_pattern`, `cand_type`, `cand_E0`, `cand_fresh`, `mask`, `hot`, `ctl` | yes | one class |
| `Problem` method | `BWR_PROBLEMS[name].evaluate` | yes (`ssga.problems.Problem`) | unchanged GA side |

No private name is used. One remark for the Architect, with no finding: 7.3 lists the names as "`ToyBWR`, `DATA_PATH`, `BWR_PROBLEMS` and `python -m ssga.bwr_toy`". The script also needs `solve_core`, because 7.1 has `solve_core` cases. `solve_core` is frozen (3.1) and re-exported as the identical object (9.4), so nothing breaks. The list in 7.3 is just one name short.

## 2. It covers every case of 7.1

| 7.1 / 7.2 asks for | The script | Check |
|---|---|---|
| 240 core: reference pattern, then 20 loadings from `default_rng(1240).random((20, 78))`, decoded, one batch | `c240_base`, 21 loadings, reference first; metadata expression `default_rng(1240).random((20, 78))` | yes |
| 560 and 764 cores: reference, then 10 from `default_rng(1560)` / `(1764)` | `c560_base`, `c764_base`, 11 each; the key width is each core's `n_cand` (182, 247) | yes |
| The same 21 loadings with `mode` "sequence", `rank_by` "power" and "kinf", `enabled` False, `pc` False | five `c240_*` cases, each with a fresh model so no setting leaks | yes |
| `evaluate_loading` on the reference loading with `fresh` given | `c240_fresh_given`: `fresh=cand_fresh[ref]`, no `cost` or `n_fresh` passed | yes |
| `solve_core` on 5 seeded maps per core, `default_rng(2240/2560/2764)`, uniform in [0.95, 1.20] | `c*_solve_core`; NaN outside the fuel; one 2D call per map, with `params = model.hot` | yes (7.1 does not name the parameters; `hot` is the natural reading, and the metadata records it) |
| `BWR-cost` and `BWR-margin` triples for the 21 base-core key vectors | `problem_*`: `reference_keys()`, then the same `default_rng(1240)` vectors | yes |
| CLI standard output of `--random 5 --seed 0` for each core | stored in the JSON for each core, with `--data <file>` | yes |
| 7.2: every result key except `model_version` | stops with an error if a key of 3.4 is missing; skips `model_version`; records `None` keys (`p_haling` when `rank_by` is not "haling") | yes |
| 7.3: metadata (commit, date, Python, numpy, scipy, platform, `MODEL_VERSION`, data hashes by the 5.3 rule, seeds, case list) | all present in `bwr_toy_regression_baseline_v0.json`; the hash is computed by the script | yes |
| 7.3: `--out DIR`, default `toybwr/tests/data/` | default `<repo>/toybwr/tests/data` | yes |

The B0 files hold 14 cases (200 arrays) and 3 command-line texts, which matches the table.

## 3. It needs no change to run where the names come through the adapter

**Evidence: a dry run on a simulated split tree.** No branch with the adapter exists yet, so I built one in my scratch folder from the v0 export. It follows SPEC-TECH-001 9.3 and 9.4:

- `toybwr/model.py`: v0's code (lines 1 to 611), with `DATA_PATH` pointing at `toybwr/data/`;
- `toybwr/version.py`: `MODEL_VERSION = "1.0.0"`;
- `toybwr/data/`: copies of the three data files;
- `ssga/bwr_toy.py`: the adapter. It re-exports `ToyBWR`, `solve_core` and the other model names (`ssga.bwr_toy.ToyBWR is toybwr.ToyBWR` was True). It keeps the frozen `DATA_PATH`, `Problem`, `_MODEL`, `model`, `_f_cost`, `_f_margin`, `make_problems`, `BWR_PROBLEMS`, `register` and `main`, and `main` writes a `model:` line to standard error.

To act like 1.0.0, the simulated model also returns three extra result keys: `model_version`, `n_solve_unconverged` and `search_converged` (3.4, F-0023 B).

I ran the script on it with no change:

```
python make_bwr_regression_baseline.py --repo <sim> --out <scratch> --commit SIMULATION
B0 arrays: 200  sim arrays: 218  B0 arrays missing in sim: []
extra in sim: ['n_solve_unconverged', 'search_converged'] 18
common arrays not byte-equal: 0
CLI stdout identical: True
model_version recorded: 1.0.0
```

What this shows:

- **Import works through the adapter.** `import_model` checks that `ssga/bwr_toy.py` is in the given checkout. On the split branch that file is the adapter, so the check passes.
- **Data files are found in the frozen folder.** The script finds them next to `DATA_PATH` (`ssga/data/`), where the adapter keeps byte-identical copies (9.2).
- **Command-line text is still clean.** Only standard output is stored, so the new `model:` line on standard error does not enter the baseline.
- **The new keys are handled.** `model_version` is excluded. The two diagnostic keys are stored, which is what 7.2 asks for, since they are now keys of 3.4. A lock that reads `_v0` compares only the keys B0 has.

## 4. Gaps for later baselines (F-0155)

These do not affect B0 or the three points above. They matter when the script makes the step baselines of v4 7.6.

1. **Default tag.** `default_tag` gives `v1` for 1.0.0 and 1.1.0, and `v2` for every `2.0.0-dev.N` and for 2.0.0. v4 7.6 wants `_1.1.0`, `_2.0.0-dev.N` and `_2.0.0`. A second step run with the defaults would overwrite the first step's files.
2. **Step metadata.** Step metadata lacks the 5.1 identifier and the decision (7.3 (a), 7.6).
3. **Commit in a git worktree.** `find_commit` records `commit: null` in a git worktree, because there `.git` is a file, not a folder. I showed this on a scratch repository.

Small points, no finding:

- The metadata field `spec` says "SPEC-TECH-001 v3 sections 7.1 to 7.3". It should say v4 when the script is next changed.
- `blas_info` looks for OpenBLAS only in the `numpy.libs` folder of a pip wheel. With another numpy build it records `openblas_threads: null` but still records the thread variables.

## What I ran

- The B0 metadata check (seeds, cases, commit) and the dry run on the simulated split tree. Both were in my scratch folder, outside the workspace and the repository.
- `find_commit` and `default_tag`, called directly. `find_commit` ran on a scratch git repository with one worktree.
- I changed nothing in `build/prototypes/regression/`.
