---
id: FIX-D-0010-teCls
type: build-note
author_role: test-engineer
milestone: M3
version: 1
status: in-review
owner: team
inputs: [build/prototypes/solver/class_check.py (v1), build/prototypes/solver/test_class_check.py (v1), build/calcs/CALC-008-class-s-derived-limits.ipynb (v2), SPEC-TECH-001 v5.1 (6.4, 7.5), F-0167, F-0168, F-0175, F-0184, D-0010 task text (revised Decision 3)]
visible_to: [team-lead, architect, test-engineer, engineer, qa-reviewer, liaison]
---

# Fix note D-0010: class_check.py modes A2 and C2, the sensitive-loading rule, and F-0184

I added the revised Decision 3 modes to `class_check.py` and fixed the F-0184 generator. I then reran CALC-008 v2 Part E's changes under the new modes. I recommend no option: Decision 3 is Pete's.

**Input I did not have.** My assignment lists "this dispatch, notes section 1.1 (revised Decision 3)" as an input, but it was not in my run folder. I worked from the task text alone. I list the readings I had to make below, and I raise them as F-0192 so that they can be checked against section 1.1.

## Outputs

| Path | What changed |
|---|---|
| `build/prototypes/solver/class_check.py` (v2) | Modes A2 and C2 next to A, B and C, which are unchanged. Also the `sensitive` command, the converged reference (`collect --reference`), loading subsets (`--rows-from`) and uniform-shift runs (`--shift`). `check` now runs every new step. The report adds the per-mode lists of loadings outside class S (with the keys) and the sensitive-loading table. |
| `build/prototypes/solver/test_class_check.py` (v2) | Every verdict check now covers all five modes. Seven new tests. 27 tests in all, 27 pass (34 s). |
| `build/prototypes/regression/make_bwr_regression_baseline.py` | The F-0184 fix. |
| `build/prototypes/regression/test_make_bwr_regression_baseline.py` (v2) | New test 5 (F-0184). 18 tests in all, 18 pass. B0 still regenerates byte-equal. |
| `findings/F-0184.md` | Resolution written. Status: fixed-pending-confirmation. |
| `findings/F-0191.md`, `findings/F-0192.md` | New findings (see the end of this note). |
| `_runs/D-0010-teCls/parte/run_part_e_a2_c2.py` and `part_e_a2_c2.json` | The script and raw results behind the Part E table below. |

## 1. What each mode does now

Terms used below:
- **Step pattern:** how many search solves each loading takes in each of the 15 critical searches of an evaluation.
- **Fixed-rod rerun:** the candidate run again with every search replaced by one solve at given node insertion fractions (F-0168 item 1). All 15 searches are fixed (item 2).

| Mode | Reference for a loading | Candidate values used | Judged outputs |
|---|---|---|---|
| A (unchanged) | v0 | Rodded outputs from the fixed-rod rerun at v0's positions where the step pattern differs. All other outputs as produced. | All |
| B (unchanged) | v0 | As produced | All |
| C (unchanged) | v0 | As produced | All except the rodded outputs, which are reported, not judged |
| **A2** | v0. On a **sensitive** loading: the **converged reference**. | **Every** output (ARO `keff`, `L_efpd`, `shortfall`, `R`, `sdm`, the rodded outputs and the rest) from the fixed-rod rerun where the step pattern differs from the reference's step pattern. Otherwise as produced. | All |
| **C2** | v0 | Every output from the fixed-rod rerun at v0's positions where the step pattern differs | As C |

The 20 pcm, 0.5%, derived and box limits are the same in every mode. In A2, on sensitive loadings, the limits are computed from the reference's values, and the box limit from the reference's ARO k-eff. Class N is still judged against v0 in every mode, because 7.5 defines it that way.

Two new terms:
- **Converged reference:** v0's evaluation of only the sensitive loadings of a case, as one batch, with every solve replaced by plain power iteration at tol 1e-12 and a cap of 1,000,000 iterations (F-0167).
- **Smooth gain:** how much an output moves per pcm of a uniform k-eff shift on every solve, measured on a loading whose step pattern that shift does not change.

The A2 verdict is never a silent pass. It reads:
- "incomplete" when there is no sensitive file, a sensitive loading has no reference, or a needed rerun is missing;
- "invalid" when any reference solve reached its cap (F-0167). Class N still stands in that case.

C2 is "incomplete" without the fixed-rod rerun, as A is.

## 2. The sensitive-loading definition (my proposal)

A loading is **sensitive** when its **smooth gain**, measured on the replaced version, exceeds **2 class S limits per pcm**. That means either of:
- more than 1% of a bundle's rodded power per pcm (`rpf_states`);
- more than 40 pcm of ARO k-eff per pcm (`keff`).

Such a loading uses up a primary limit when the candidate's solves differ from v0's by a uniform 0.5 pcm, with no step flip.

**How it is measured.** `class_check.py sensitive` runs v0 twice more, with every solve shifted by +0.01 pcm and by −0.01 pcm. For each loading it takes the largest gain over the signs that do not flip its step pattern. A loading that flips under both signs counts as sensitive (gain not measurable). No loading did that on any set. The constants are `SENS_DELTA` = 1e-7 and `SENS_U` = 2.

**Why measured gain and not dominance ratio (DR) above β.** I tried both on the stored adversarial set, which holds v0's hot rodded DR and the hot bound β per loading:
- DR above β misses loading 290 of the 764 core (DR 0.991). That loading fails at a 0.1 pcm shift (F-0175 fact 2), and the gain rule catches it.
- On the 240 core, DR above β flags 55 loadings whose gain is at most 0.30 limits per pcm. β there is 0.957, so this flags many loadings with no sensitivity.
- The gain rule measures exactly the mechanism F-0175 found.

**How many loadings it catches per core:**

| Set | 240 core | 560 core | 764 core |
|---|---|---|---|
| Regression (7.1, all 9 result cases) | 0 of 148 in all cases (largest gain: 0.47 limits per pcm, 240 sequence mode) | 0 of 11 (0.41) | 0 of 11 (0.87) |
| Adversarial set (6.6) | 0 of 370 (0.30) | 2 of 370: 331, 332 (8.8) | 13 of 370: 191, 290, 301, 333, 334, 335, 336, 337, 342, 344, 353, 364, 368 (40.4) |
| Adversarial loadings with v0 hot rodded DR above β, for comparison | 55 (none sensitive) | 21 (both sensitive loadings among them) | 24 (7 of the 13 sensitive loadings among them) |
| 300 random loadings of 7.7 | 0 of 300 (0.23) | 0 of 300 (0.57) | 1 of 300: 190 (3.4) |

**Converged reference cost and cap.** No reference solve reached its cap. The largest iteration counts of one reference solve were 26,004 (adversarial 764 core), 8,035 (adversarial 560) and 4,349 (random 764).

**How far v0 itself is from the reference.** On every sensitive loading, v0 is within class S of the converged reference. Its worst output uses at most:
- 0.14 of its limit on the adversarial 560 core (the 764 core is lower);
- 0.008 of its limit on the random 764 core.

For example, on 764 loadings 335 and 336 (DR above β), v0's ARO k-eff is within 0.011 and 0.001 pcm of the reference, and its rodded powers within 0.003% and 0.0003%. The largest gaps are on 560 loading 331: 0.26 pcm and 0.071%. In every case v0 follows the reference's step pattern. The full 370-loading batch makes v0's solves run longer than a small batch would: in a 5-loading probe batch, 335 and 336 were 0.51 and 0.27 pcm off, still within class S. So on these sets v0 is not a poor reference. Its Chebyshev bound being below the loading's DR does not make its outputs inaccurate to class S size. This matters for Part E below (F-0191).

## 3. CALC-008 v2 Part E's three facts under A2 and C2 (for the record)

**What I ran.** Same cases as CALC-008 v2 Part E: the adversarial set and the 300 random loadings of 7.7, 3 cores each, 2010 loadings. Same changes:
- uniform k-eff shifts of ±0.1, ±0.5 and ±1 pcm on every solve;
- every loading solved alone at 1e-6 (per-loading stopping);
- odd loadings solved alone at 1e-7.

Each change was judged with `class_check.report` under all five modes.

**How to read the table:**
- Counts are summed over the three cores and both signs, as CALC-008 does. "adv" is the adversarial set, "r300" the random set.
- "Out" is the number of loadings outside class S. "via ARO keff" counts loadings outside on `keff`; "L_efpd" counts loadings past their box limit.
- "Rodded" counts loadings outside on `rpf_states`, split into sensitive / flipped vs v0 / other.

**Agreement with CALC-008.** The A, B and C columns reproduce CALC-008 v2 E3 where it has the same quantity: flips 4/8, 37/31 and 79/63; ARO k-eff over 20 pcm 0/1, 9/4 and 21/12; `L_efpd` past its box limit 0/0, 3/3 and 10/7. This is so even though the two tools fix the rods differently (F-0168 item 1).

| Change | Flips (adv / r300) | A: out (adv / r300) | B: out | C: out | **A2: out** | A2: via ARO keff / `L_efpd` | A2: rodded (sensitive / flipped / other) | **C2: out** | C2: via ARO keff |
|---|---|---|---|---|---|---|---|---|---|
| uniform 0.1 pcm | 4 / 8 | 6 / 1 | 9 / 7 | 0 / 1 | **7 / 0** | 0 / 0 | adv 7/0/0, r300 0 | **0 / 0** | 0 |
| uniform 0.5 pcm | 37 / 31 | 34 / 6 | 59 / 26 | 9 / 4 | **26 / 2** | 1 / 0 (adv) | adv 25/0/1, r300 2/0/0 | **1 / 0** | 1 (adv) |
| uniform 1 pcm | 79 / 63 | 63 / 16 | 112 / 56 | 21 / 12 | **44 / 4** | 2 / 0 (adv) | adv 22/0/22, r300 2/0/2 | **2 / 0** | 2 (adv) |
| per-loading stopping (1e-6) | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | **0 / 0** | 0 / 0 | 0 | **0 / 0** | 0 |
| odd loadings alone at 1e-7 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | **0 / 0** | 0 / 0 | 0 | **0 / 0** | 0 |

**Fact 1 (a flip moves the ARO k-eff and `L_efpd`).**
- Under A2 and C2, no flipped loading fails on any output, on either set, at any shift. Judged at v0's rod positions, the flipped loadings' ARO k-eff moves by the shift alone. For example, 560 random loading 58 moves 0.10 pcm instead of 23.7 pcm.
- Under A, B and C, those flips still fail: 1, 13 and 33 loadings on ARO k-eff at 0.1, 0.5 and 1 pcm.
- The three loadings that fail on ARO k-eff under A2 and C2 are not flipped. They are sensitive 764 adversarial loadings (301, 335, 336) whose smooth ARO k-eff gain is up to 42 pcm per pcm. They fail at 0.5 pcm or more.

**Fact 2 (sensitive loadings exceed 0.5% without a flip).**
- The converged reference **does not remove** these failures under A2. At 0.1 pcm, A2 fails 7 adversarial loadings on rodded power, all of them sensitive: 764 core loadings 290, 335 and 336 (both signs) and 368. Under A it was 6.
- At 0.5 pcm, A2 fails 25 sensitive loadings, plus 2 on the random 764 core (loading 190).
- The candidate's worst output on a sensitive loading was 4.1 times its limit at 0.1 pcm and 31.7 times at 1 pcm.
- The reason: v0 is within 0.14 of the limits of the reference (section 2), so changing the reference changes almost nothing. The candidate's own 0.1 pcm difference, amplified by the rod search's smooth response, is what fails.
- At 1 pcm, A2 also fails 22 adversarial and 2 random loadings that are neither sensitive nor flipped. Their gain lies between 1 and 2 limits per pcm, below the threshold.
- C2 does not judge rodded power. It fails only the 1 to 2 high-gain 764 loadings above, through their ARO k-eff, from 0.5 pcm up. It fails nothing at 0.1 pcm.

**Fact 3 (realistic per-row tolerance changes).** Per-loading stopping at 1e-6 and odd loadings alone at 1e-7 flip no step on any of the 2010 loadings. Every mode gives class S or N on every case. On sensitive loadings, the candidate stays within 0.32 of the limits of the converged reference.

**Summary for Decision 3 (facts only):**
- The fixed positions of A2 and C2 remove the flip-driven failures of fact 1 entirely on these sets.
- The sensitive-loading rule as I defined it does not remove the smooth-gain failures of fact 2. On these sets that leaves A2 about as strict as A on rodded power (7 against 6 loadings at 0.1 pcm).
- C2 passes every 0.1 pcm run and fails 1 to 2 loadings (ARO k-eff, 764 adversarial core) from 0.5 pcm up.

I raise the fact 2 result as **F-0191**.

## 4. Tests added (each traces to a 7.5 item or finding)

| Test | Traces to | Kind |
|---|---|---|
| `test_aro_keff_step_flip_fails_b_passes_a2` | Revised Decision 3, F-0175 fact 1, F-0168. The candidate is v0 with a uniform −0.1 pcm shift on the 560 random set: loading 58 flips and its ARO k-eff moves 23.7 pcm. Verdicts: A, B and C outside; A2 and C2 S. | auto |
| `test_sensitivity_none_on_c240_regression` | The sensitive-loading definition (gains, threshold) | auto |
| `test_sensitivity_flags_high_gain_764_loadings` | Sensitive-loading rule, F-0175 fact 2. The rule flags 764 adversarial loadings 290, 335 and 336 and not the reference loading. | auto |
| `test_converged_reference_is_computed` | Converged reference (tol 1e-12, cap 1e6, F-0167). The reference is computed within its cap, and v0 is reported against it. | auto |
| `test_planted_sensitive_loading_judged_against_reference` | A planted sensitive loading where v0 is 30 pcm and 2% off the reference and the candidate agrees with the reference. A2 gives S; every other mode, including C2, gives outside. A2 is incomplete without the reference. | auto |
| `test_capped_reference_makes_a2_invalid` | F-0167: a capped reference makes A2 invalid | auto |
| `test_check_command_end_to_end` | The `check` pipeline including `sensitive`. v0 against v0 is N under all five modes, and the export gets no `__pycache__`. | auto |

The existing mode tests now also assert A2 and C2. In the planted step change of F-0168, A2 and C2 give S. The rodded power change with no flip is outside under A2 and S under C2.

## 5. F-0184

As the finding recommends:
- `run_cli` gives each child `PYTHONDONTWRITEBYTECODE=1`;
- `import_model` sets `sys.dont_write_bytecode = True` before importing `ssga`.

The new test runs the generator on a copy of the export, without the variable and without `-B`, and checks that no `__pycache__` or `.pyc` appears. The test fails on the old generator and passes on the fixed one. `test_b0_regenerates_byte_equal` still passes: B0 is byte-equal and only `date_utc` differs. `test_bwr_toy_regression.py` against B0 and the v0 export: 19 passed. Details are in the F-0184 Resolution.

## 6. Readings I made (F-0192)

1. **C2 is "revised option C".** I read it as C's judged set (rodded outputs reported, not judged) plus A2's fixed positions, with no sensitive rule. The other reading is "A2 without the sensitive rule". That would judge rodded powers and would equal A2 on every loading that is not sensitive. Under that reading, C2 would fail on the 0.1 to 1 pcm rodded counts in A2's "sensitive" column. I can add it as a sixth mode if wanted.
2. **The converged reference runs its own searches.** On a sensitive loading the reference replaces v0 in every role. So the candidate is judged at the reference's rod positions when its step pattern differs from the reference's, not v0's. The reference is evaluated as one batch per case holding only that case's sensitive loadings, which is not the full batch.
3. **The sensitive-loading definition** and its two constants (section 2).
4. **Per-loading "outside" lists.** A loading counts as outside when one of its elements exceeds both its class S limit and its class N ceiling. That is the element-wise form of the existing per-key rule.

## How to reproduce

- **Environment:** Python 3.13.18, numpy 2.5.3, pytest, Linux x86-64, BLAS pinned to one thread by every script. Every run was outside a timing window. Other agents' runs shared the machine; the results are deterministic, so this does not change them.
- **Tests:** from `build/prototypes/solver/`, run `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider test_class_check.py` (about 35 s). From `build/prototypes/regression/`, run `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider test_make_bwr_regression_baseline.py`.
- **Sensitive counts for the regression set:** `class_check.py collect --export ../v0 --out old.npz --sets regression`, then `class_check.py sensitive --export ../v0 --old old.npz --out sens.npz --sets regression`.
- **Part E table:** from `_runs/D-0010-teCls/parte/`, run `python3 run_part_e_a2_c2.py --workers 3`. It took 735 s with 3 workers on the shared 4-core machine, and the row changes another 373 s after a fix to the script's own row wrapper. It writes `part_e_a2_c2.json`; the table above sums its `outside` entries per set and change size.
- **Counting fix in the script.** My first run of the row changes reported false cap hits. The script's split solves added up their iteration counts in `class_check`'s counter. The script now leaves the count of the longest single solve. `class_check.py` itself was not involved.

