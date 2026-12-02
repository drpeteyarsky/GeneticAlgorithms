---
id: REL-NOTES-2.0.0
type: release-notes
author_role: release-manager
milestone: M6
version: 1
status: in-review
owner: team
inputs: [D-0031 v1.1 B4 (T-M6-2), D-0032, release/M7-release-plan.md v1.4, release/team-branch.md v5, docs/fragments/M4.12-final-version.md v2, findings/F-0355.md, findings/F-0362.md, log/decisions.md, "toybwr-hardening at 25ca531"]
visible_to: [team-lead, liaison, release-manager, writer, qa-reviewer, beta-tester, engineer, test-engineer, architect, customer]
---

# Release notes 2.0.0

These notes describe version 2.0.0 of the toy BWR core model. It is the first released version of the model as a package of its own. Earlier results came from the model that was inside the GA code; these notes call that "the model before 2.0.0".

## What the model does

The toy BWR model scores reactor core loading patterns for optimization studies. You give it one loading pattern or a batch of them. It returns:

- the cycle length;
- the peaking factors;
- the shutdown margin;
- the constraint violations;
- the fresh-fuel cost.

It covers three core sizes: 240, 560 and 764 assemblies. It is a toy problem for testing optimizers, such as genetic algorithms or simulated annealing. It is not a design tool, and its physics constants are meant to be reasonable rather than exact.

## What's included

| Part | Where | What it is |
|---|---|---|
| The model package | `toybwr/` | The model, its three data files, its command line (`python -m toybwr`) and its own tests. It has no GA code in it, so you can use it with any optimizer. |
| The GA-side name | `ssga/bwr_toy.py` | The old name `ssga.bwr_toy` still works. It gives you the same objects as `toybwr`, and it keeps the GA problem wrappers (`BWR_PROBLEMS`, `register()`). The old data paths under `ssga/data/` still work. |
| The manual | `docs/bwr-toy/manual/bwr-toy-manual.md` and `.pdf` | Physics, interface, where each input comes from, verification, known limits and versions. Appendix H is the glossary. |
| The user guide | `docs/bwr-toy/user-guide/bwr-toy-user-guide.md` | How to build the model, score loadings, read results, check the model is healthy, and use it from GA code. Appendices A to F walk through the six use cases. Appendix G is the glossary. |
| The glossary | `docs/glossary.md` | Every term the manual and the guide define. |
| The regression lock | `toybwr/tests/`, `tests/` | Tests that check your installation gives the released numbers. |
| Integration tests | `tests/test_cpga_usage_shim.py`, `tests/test_integration_workers.py` | Tests that check that GA code and benchmark scripts work with 2.0.0, including with worker processes. |

## Get started

1. Install the packages: `python -m pip install -r requirements.txt`.
2. Check that the model is healthy: `python -m pytest toybwr/tests`, then `python -m pytest tests`.
3. Score the reference loading: `python -m toybwr --reference`.

On a correct installation, step 2 gives 397 passed and 8 skipped, then 228 passed and 1 skipped. The skips are expected: each one applies only to other model versions. Step 3 prints `model: bwr-toy-2.0.0+data.4b40e548443b` and a cycle length of 728.1 EFPD.

## What changed from the model before 2.0.0

### One number-moving change: the hot control blade worth

The hot blade worth is now **0.22 Δk on k-inf** (data key `control.rod_worth_hot_dk_inf`). It was 0.16. The new value matches the published literature. The cold blade worth stays at 0.16. Every other data value and the solve method stay the same.

This change moves your results. For example, the reference loading of the 240-assembly core now gives 728.11 EFPD, up from 700.69.

Over 300 random loadings per core:

| Core | Largest change in cycle length (median) | Largest change in peak bundle power ratio (median) | Feasible share, before → 2.0.0 |
|---|---|---|---|
| 240 | 24.5 EFPD (6.0) | 0.27 (0.065) | 10.7% → 7.0% |
| 560 | 139 EFPD (8.7) | 1.04 (0.15) | 0% → 0% |
| 764 | 144 EFPD (17.4) | 1.70 (0.25) | 0% → 0% |

`cost`, `n_fresh` and `k_stuck` do not change. Rankings stay close but not identical: Kendall tau between the old and new orders is 0.94, 0.84 and 0.73 on the three cores. The manual's section 13, "Versions", gives the full comparison.

### Changes that move no number

- **A package of its own.** The model is now the `toybwr` package, separate from the GA code.
- **A version identifier.** Every result carries `model_version`, for example `bwr-toy-2.0.0+data.4b40e548443b`. The identifiers of the three cores are:

  | Core | Identifier |
  |---|---|
  | 240 assemblies | `bwr-toy-2.0.0+data.4b40e548443b` |
  | 560 assemblies | `bwr-toy-2.0.0+data.563ac062b072` |
  | 764 assemblies | `bwr-toy-2.0.0+data.7aee4f6596df` |

  `python -m toybwr --version` prints it. The benchmark and reference GA scripts save it in their result files.
- **Input checks.** Bad data files and bad arguments now give clear error messages. The guide's section 7 lists them.
- **Diagnostic keys.** `n_solve_unconverged` and `search_converged` tell you if a solve hit its iteration cap or a rod search did not converge.
- **The regression lock.** It compares your numbers with the released 2.0.0 baseline. If a test fails, it tells you which output differs and by how much.
- **`benchmarks/analyze.py`** refuses to mix results from different model versions unless you pass `--allow-mixed-models`. It also now draws its figures when every median of a problem is infinite.

## What you need to do

- **Rerun your comparisons once on 2.0.0.** Results scored before 2.0.0 carry no identifier, so you can tell them apart. Do not mix them with 2.0.0 results in one comparison. The user guide's section 13.9 and the manual's section 13.7 say what a rerun changes.
- **Save the identifier with every result** (guide section 6.5).
- **To change the model's functions in a test, patch `toybwr.model`,** not `ssga.bwr_toy` (guide section 13.4).

## Known limitations

- **Batch dependence.** A loading's results depend slightly on the other loadings scored in the same batch. On the 560- and 764-assembly cores, some power-shape outputs exceed the limit of 1 × 10⁻⁴. The largest is 2.7 × 10⁻³ on `rpf_states` for the 764-assembly core. No ranking changed in any batch tested. The manual's section 12.2 gives the full table and its advice: compare loading patterns only with others scored the same way, in batches of the same kind or one at a time.
- **Flux convergence on eight 764-assembly maps.** On the 764-assembly core, eight deeply rodded hot maps at the beginning of the cycle converge less tightly than the flux check's 1 × 10⁻⁴. The worst is 2.2234 × 10⁻⁴ from a warm start and 1.9026 × 10⁻⁴ from a flat start. k-eff stays within 1 × 10⁻⁶. The model gives no per-loading signal of this. The manual's section 12.1 and Table 12-1 list all eight maps.
- **The bundle power limit is a surrogate.** The 9.0 MWt limit is not from a critical power calculation. The manual's Appendix F explains it.
- **One-group physics.** The diffusion parameters are one-group estimates, not published values. The manual's Appendix E compares them with published two-group values.
- **No pin-level detail.** The model gives bundle (node-average) powers only.

## Notable decisions

The project lead made these decisions during the work. The manual gives the reasons.

- **The hot blade worth was raised to 0.22** to match the literature (manual sections 13.1 and G.1).
- **The solve method stays as it was.** Faster methods were tested. None was adopted, because the only one that passed the flux check outright was slower (manual Appendix G).
- **Each loading is not converged on its own.** Doing so would remove the batch effect but make one-at-a-time scoring 15 to 18% slower. The batch effect is documented instead (manual section 12.2).
- **The eight 764-assembly maps keep their measured values.** They are documented rather than changed (manual section 12.1).
- **One final version.** Internal steps were not released, so you rerun only once, on 2.0.0.
- **The model is kept separate from the GA code,** so other optimizers can use it.

## Follow-up list

None of these items changes a number or a pass rule. They are planned for a later release.

1. **Four test failure messages still use internal check ids.** You see them only if a solver-accuracy check or the batch-dependence check fails. If you see one, report it to the developers with the list it prints.
   - `toybwr/tests/test_physics.py:985`: `V-13 invalid: plain reference at its cap (<core>, <i>, <type>)`
   - `toybwr/tests/test_physics.py:992`: `V-13 (a) failures on <core> (6.6: a finding with owner customer): <list>`
   - `toybwr/tests/test_physics.py:1203`: `V-13 (b) failures on <core> (6.6: a finding with owner customer): <list>`
   - `toybwr/tests/test_batch_dependence.py:75`: `a result key has no B-8.2 ceiling in this test` (only a developer who adds a result key can meet it)
2. **The data-copy message cites an internal document.** `tests/test_bwr_toy_data_copies.py:20` ends with "(SPEC-TECH-001 5.5)". You see it only if the two copies of a data file differ. The guide's section 9, "The two copies of a data file differ", tells you what to do.
3. **Some test names and descriptions say "B0".** B0 is the baseline of the model before 2.0.0, stored as `_v0`. The glossary defines it. Examples are `test_b0_kept_unchanged` and `test_b0_metadata_has_no_step_fields`.
4. **Figure 3 of the manual.** The solid grey line at k = 1.000 looks much like the light gridlines. The caption describes it correctly.

## Version history

| Version | Tag commit | Notes |
|---|---|---|
| 2.0.0 | `c477d3b` | This release. Later commits on the branch change only tests, `benchmarks/analyze.py` and the documentation. |
