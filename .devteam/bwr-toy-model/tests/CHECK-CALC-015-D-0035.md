---
id: CHECK-CALC-015-D-0035
type: test-results
author_role: test-engineer
milestone: M4.13
version: 1
status: in-review
owner: team
inputs: [D-0035 (T-M4.13-9), build/calcs/CALC-015-before-after-control-cells.ipynb (v1, as saved 05:35Z), "tags 2.0.0-dev.1 (94cc5e7) and 2.0.0-dev.2 (bd7a810), git archive exports", "the step baselines _2.0.0-dev.1 and _2.0.0-dev.2"]
visible_to: [team-lead, engineer, test-engineer, qa-reviewer, writer]
---

# Check record: CALC-015's reference table, independently (T-M4.13-9)

**Result.** All 114 rows of CALC-015 Step 4 agree with my independent table at the precision CALC-015 prints. The rows cover three cores, each with:
- 10 scalars;
- 2 violations;
- keff, keff_rod and rod_x at 8 states;
- n_solve_unconverged;
- search_converged.

Both columns agree, and so do the differences. There is no finding.

## How I computed it

- **Exports.** I made one `git archive` export of each tag. Each version runs in its own fresh `python -I` process, with 1 BLAS thread.
- **Code path.** I used none of CALC-015's code:
  - I import the model through the GA-side adapter (`ssga.bwr_toy.ToyBWR`), with the adapter's copies of the data files (`ssga/data/`). CALC-015's worker goes through `toybwr.model.core_data_path`.
  - I evaluate the reference loading alone with `evaluate_patterns`.
  - I format with my own script.
- **Second source.** I also read row 0 (the reference loading) of the case `c<core>_base` in each version's regression baseline. That case is a batch of 21, so it carries the batch effect. Its differences from the alone values are at most:
  - 6.4e-5 EFPD on L_efpd;
  - 2.6e-6 on cv;
  - 2.0e-6 on rpf_max;
  - 2.2e-8 on sdm.

  These are within the batch effects of CALC-012 v5. They show in a few rows at 6 significant figures, as expected.
- **Prototype.** The 764 dev.2 reference values equal the prototype values of NOTE-T-M4.13-4: SDM 0.0233596 and L 880.435 EFPD.

## Files

- Scripts: `tests/check-calc015-D-0035/ref_check.py` and `ref_table.py`.
- My table: `tests/check-calc015-D-0035/ref_table.txt`.
- Commands:
  ```
  python -I ref_check.py <export> ref-<v>.json
  python ref_table.py ref-d1.json ref-d2.json
  ```
