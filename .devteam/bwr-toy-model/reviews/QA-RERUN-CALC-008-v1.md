---
id: QA-RERUN-CALC-008-v1
type: review
author_role: qa-reviewer
milestone: M3.4
version: 1
status: in-review
owner: team
inputs: [CALC-008 (v1), SPEC-TECH-001 (v5, 7.4, 7.5), F-0152, F-0153, build/prototypes/v0/, D-0009]
visible_to: [team-lead, architect, test-engineer, engineer, qa-reviewer, liaison]
---

# QA review QA-RERUN-CALC-008-v1 of CALC-008 v1 (class S derived limits): clean rerun
Verdict: pass

**Every number in CALC-008 v1 reproduces exactly.** This includes every number that Decision 3 (F-0153) and the F-0152 box limit rest on. I raised one polish finding, F-0171: the C4 figure is not embedded. No number depends on it.

## What I did
- **Copy rerun.** I copied `build/calcs/CALC-008-class-s-derived-limits.ipynb` v1 unchanged into `_runs/D-0009-qaB2/rerun/ws/build/calcs/`. I set `CALC008_EXPORT` to the real `build/prototypes/v0/` and read it in place.
- **SHA-256 of the copy before the run:** `0967e754e5baeab152c273d2fefe925a980a55a4531bc8a54aec20425a60cd28`. This is the same as the workspace file and the D-0009 input copy. My copy of v1 is taken. The Test Engineer may start v2.
- **Clean kernel.** I ran `jupyter nbconvert --to notebook --execute --inplace` in a new kernel, with `PYTHONDONTWRITEBYTECODE=1`. The run took 2 min 16 s and finished with no errors.
- **Machine.** The machine was shared with other heavy runs, and no timing window was open. The notebook holds no timings, and BLAS is pinned to one thread.
- **Environment.** Python 3.13.18, numpy 2.5.3, pandas 3.0.5, matplotlib 3.11.2.
- **Read-only inputs.** I hashed the 684 files of `build/prototypes/v0/` and `build/prototypes/regression/` before and after the run. They did not change.
- **Comparison.** I compared every code-cell output of the rerun (21 cells) with the stored v1 output, text for text. All 21 are identical. The unperturbed runs are again bit-identical, which the notebook asserts.

## Does each kind of number repeat?
| Kind of number | Part / cell | Repeats? | Values |
|---|---|---|---|
| Provenance | set-up | Yes | commit 2de313f9; `bwr_toy.py` 9cd93264…1e48; data 5d7719ef… / 8f500d79… / 94a09b78… |
| Cases and constants | reference run | Yes | 148 evaluations; EFPD/GWd/t 39.1304; dE 2.5; w 0.3378 |
| `R`, `sdm`, SDM violation | A1 | Yes | utilisation 1.0 each; 148/148 worst cases on a corner; 70 loadings within reach |
| `rpf_max`, `pbpr`, power violation, `cv` | A2 | Yes | utilisation 1.0 each; 138 loadings with pbpr > 0.995 |
| **Cycle length, F-0152 cases** | A3 | **Yes** | branches mid 135 / end 10 / end-cap 3. 11 loadings exceed the provisional formula, and 1 exceeds 2.0 EFPD. **764 core, loading 3: 4.019 EFPD against a provisional 1.352** (exact/prov 2.9733). 560/9: 1.8859 against 0.6944. 240-sequence / rank_power / pc_off: 1.36 / 1.08 / 1.53. |
| Closed form against the box | A3 | Yes | within 5% away from boundaries (largest ratio 1.0284). The only boundary case is 240/7, 4 pcm from k_target: 1.1183 against 0.7238. |
| Exposures | A4 | Yes | utilisation 1.000000 (`E_states`, `E_target`) |
| **Primary-limit perturbations** | B1, B2, B3 | **Yes** | +20 pcm: u_rpf_states 19.346 (**9.7%**, 764 core). −20 pcm: u_keff 8.275 (**165 pcm**). Random ±0.5% power (seed 4): u_rpf_states 157.134 (**79%**), u_keff 12.053 (**241 pcm**). Amplification is at critical_search and state_solve; Haling and cold do not amplify. 5 of 21 sequence-mode loadings have a key gap below 1%. 240-sequence: 78.6%. |
| Derived/limit and derived/implied tables, `keff_rod` rule checks | B1 | Yes | every `/implied` = 1.000 (E_target 0.875 at most); 656 `keff_rod` rule failures in B, 0 where the ARO k-eff is within 20 pcm |
| **Sub-pcm gain and step changes** | C1 | **Yes** | **0.5 pcm on every seam solve: 2.386% rodded power, step pattern changed.** Gain: up to 0.4331%/pcm (764, all solves) and 0.4523%/pcm (764, search only). ARO k-eff 6.4328 pcm/pcm. `rod_x` 0.0024/pcm. |
| Solve-tolerance changes | C2 | Yes | at most 0.01209 pcm (`keff_rod`) and 0.00175% power; no step change |
| **Stopping margins** | C3 | **Yes** | **smallest 0.0691 pcm** (240-rank_power); **up to 9** search solves within 1 pcm |
| **Fine scan** | C4 | **Yes** | **smallest shift with a step change 0.20 pcm** (240-sequence). **`keff_rod` up to 71.575 pcm** (240-rank_power). **Rodded power up to 2.5233%**. `rod_x` up to 0.0274. |
| **Per-row tolerance / per-loading stopping** | D | **Yes** | all values in the per-row tolerance table repeat. Alone at 1e-6: u_rpf 0.0037, u_keff 0.0004, 148/148 class N. Alone at 1e-5: u_rpf 0.0532, 136/148 class N. Derived/implied 1.0 everywhere; 0 step changes. |
| Verdict table | Results | Yes | every verdict repeats: holds for all rows except `L_efpd`/`shortfall` ("does not hold"); `rod_x` not judged |

The values in SPEC-TECH-001 v5, section 7.5 ("What CALC-008 v1 measured" and the box-limit row), and in F-0152 and F-0153 match these rerun outputs after rounding (0.07 pcm, 9, 0.2 pcm, 72 pcm, 0.03, 2.5%, 2.4%, 0.45%/pcm, 6.4, 1.1 pcm, 9.7%, 165 pcm, 79%, 241 pcm, 4.02 EFPD, 1.35, 1.12 against 0.72, within 3%).

## Findings
- **F-0171** (polish, calc-notebook, routed to the test engineer): the C4 figure is referred to but not embedded. The `Agg` backend makes `display(fig)` store only the text `<Figure …>`. This is true in both the stored v1 and the rerun.

## Notes
- **Rerun copy:** `_runs/D-0009-qaB2/rerun/ws/build/calcs/CALC-008-class-s-derived-limits.ipynb` (SHA-256 after the run 94392e7e…8914; it differs from the input only in execution metadata). **Original copy:** `_runs/D-0009-qaB2/rerun/orig/`.
- **Scope.** This review covers v1 on the 148 regression loadings. CALC-008 v2 (the adversarial set) is rerun later, as T-M3.4-4.
