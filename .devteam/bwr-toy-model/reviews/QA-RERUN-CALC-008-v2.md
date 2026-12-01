---
id: QA-RERUN-CALC-008-v2
type: review
author_role: qa-reviewer
milestone: M3.4
version: 1
status: draft
owner: team
inputs: [CALC-008 v2, SPEC-TECH-001 v5.1 (7.4, 7.5, 7.7), F-0171, F-0175, build/prototypes/v0/, build/prototypes/adversarial/, build/prototypes/regression/]
visible_to: [team-lead, architect, test-engineer, engineer, qa-reviewer, liaison]
---

# QA review QA-RERUN-CALC-008-v2 of CALC-008 v2 (class S derived limits): clean rerun
Verdict: pass with fixes

Task T-M3.4-4 (dispatch D-0010, group B). I reran CALC-008 v2 from a clean kernel and checked the Part A3 and Part E numbers that the revised Decision 3 card quotes.

## Summary
- **Every number reproduces.** All 26 code cells give byte-identical text output to the stored v2, and the C4 figure is byte-identical. The only difference is the timing line of cell 10 ("seconds per unperturbed evaluation"), which the notebook marks as scheduling only.
- **No number on the card fails to reproduce.** So there was nothing to send to the Liaison and the Team Lead at once.
- **One wording point (F-0197, minor).** "33 loadings above 20 pcm at 1 pcm" counts *loading runs* (each loading once per sign, +1 and −1 pcm), not distinct loadings. Also, 2 of those 33 runs (and 1 of the 13 at 0.5 pcm) did not flip a search step. F-0175 counts all of them as the effect of a step flip. The number is right. What it counts needs saying, because Pete reads it.
- **F-0171 is confirmed.** Cell C4 has an `image/png` output (see F-0171).

## How I ran it
| Item | Value |
|---|---|
| Notebook copied unchanged | `_runs/D-0010-qa008/work/CALC-008-class-s-derived-limits.ipynb`, SHA-256 `6318132a859f18e418b6365985f09a545c88454df66966f8a265f5a046c698e3`. It equals `build/calcs/CALC-008-class-s-derived-limits.ipynb` and the copy in my inputs. I left this copy untouched, and its hash was the same after the run. |
| Copy executed | `_runs/D-0010-qa008/work/rerun.ipynb` (a second copy of the same file) |
| Command | `jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=-1 rerun.ipynb`, new kernel, with `CALC008_EXPORT=build/prototypes/v0`, `CALC008_ADVSET=build/prototypes/adversarial/bwr_toy_adversarial_set.npz`, `CALC008_WORKERS=3` and `PYTHONDONTWRITEBYTECODE=1` |
| Environment | Python 3.13.18, numpy 2.5.3, pandas 3.0.5, matplotlib 3.11.2, Linux x86-64, 4 cores shared with other heavy runs (load average up to about 12). This was not a timing window. |
| Run time | 17:12 to 17:45 UTC, about 33 minutes. The notebook says 18 to 19 minutes. The difference is load from the other runs, and no number depends on it. |
| Provenance printed by the setup cell | commit 2de313f9fd1e…; `bwr_toy.py` and the three data-file hashes, plus the adversarial-set hash `a746c233…c5ff`. All equal the stored values. The two provenance asserts and the B-1.8 bit-identical determinism assert passed. |
| Side effects | No `__pycache__` was written into `build/prototypes/v0/`. Nothing outside my run folder was written. |
| Comparison | A script (`_runs/D-0010-qa008/tools/compare.py`) diffs the text outputs of every code cell and compares the PNG bytes |

## The card's numbers, kind by kind
"Repeats" means the rerun gives the same digits as the stored v2.

| Kind of number | Card / F-0175 value | Rerun (cell) | Result |
|---|---|---|---|
| Part A3 box limits | 6.07 EFPD (240, loading 368), 5.74 (560, 97), 8.19 (764, 80); regression 4.02 (764, 3); v4 formula too tight on 198 adversarial loadings, 61 above 2.0 EFPD; F-0152 check 0 of 1110; closed form vs box 1.0458 (4.6%) away from a boundary | cells 16 and 18, identical text | **Repeats** |
| ARO k-eff change at a 0.1 pcm shift | 23.7 pcm (560 core, random loading 58, −0.1 pcm) | E3/E4b: 23.6771 pcm, r300-560 row 58; option A rerun 0.1007 pcm | **Repeats** |
| Loadings with ARO k-eff above 20 pcm | 13 at 0.5 pcm (up to 47.8 pcm); 33 at 1 pcm (up to 49.5 pcm); `L_efpd` past box 6 and 17 | E3 per-set sums: 0.5 pcm 9 + 4 = 13, max 47.7970; 1 pcm 21 + 12 = 33, max 49.4552 (adv-764 row 157, +1 pcm); `L_efpd` 3 + 3 = 6 and 10 + 7 = 17 | **Repeats as counts of loading runs.** See F-0197. |
| Smooth gain | up to 20% of rodded power per pcm (764 adversarial); regression 0.45% | C1: adv-764 20.2009 %/pcm (all seam solves; 22.69 with search solves only); regression 764 0.4331 (0.4523 search only) | **Repeats** |
| Loadings above 0.5% with no flip | 3 at 0.1 pcm; 30 at 1 pcm or less, 28 adversarial; 335 and 336 (DR 0.9991, 0.9990 vs β 0.995) up to 15.8%; 290 (DR 0.991) up to 5.4% | E4a: 30 rows, 28 adversarial, 2 random (r300-764 rows 190, 280); 3 at 0.1 pcm (adv-764 290, 335, 336); 336 15.84%, 335 4.30%, 290 5.38%; DR 0.99910, 0.99904, 0.99102 | **Repeats** |
| Per-loading stopping and odd loadings at 1e-7 | 0 flips on 2010 loadings; rodded power at most 0.16%; ARO k-eff at most 0.52 pcm | E3: flipped 0 in all four rows; 0.1595% and 0.5200 pcm (adversarial, per-loading stopping); odd loadings 0.0628% and 0.2262 pcm | **Repeats** |
| Flip rates | 0.1 pcm: 4 of 2220 / 8 of 1800; 0.5 pcm: 37 / 31; 1 pcm: 79 / 63 | E3 per-set sums of `flipped`: 4 / 8, 37 / 31, 79 / 63 | **Repeats** |
| Stopping margins (F-0175) | smallest 0.001 to 0.026 pcm per core; 60 to 110 search solves per core within 1 pcm | E1: smallest 0.0010 (r300-240) to 0.0259 (adv-764); 60 (r300-240) to 110 (adv-764) | **Repeats** |

I do not have the revised Decision 3 card itself. Its text is not in my inputs, and nor is note section 1.1 of the dispatch. So I checked the numbers that the task lists and that F-0175 and the notebook's Conclusions give. If the card quotes any other Part A3 or Part E number, it is still in an output that repeats exactly, because every cell's text output is identical.

## Findings
- **F-0197 (minor, documentation, routed to the test engineer).** The count of "loadings" whose ARO k-eff moved past 20 pcm is a count of loading runs over both signs. At 1 pcm, at least two loadings are counted twice (adversarial 764 core, loading 335; random 764 core, loading 51). So the 33 runs cover at most 31 distinct loadings. E4b lists 29 distinct flipped loadings, and I cannot tell from the outputs exactly which loadings the 2 runs that did not flip belong to. Also, F-0175 point 1 counts these runs as the effect of a step flip. But E4b lists only 19 + 12 = 31 flipped runs at 1 pcm, against 33 in E3, and 12 against 13 at 0.5 pcm. The rest moved past 20 pcm through smooth gain with no flip. The flip-rate line already says "loading runs (both signs)". The 20 pcm counts should say the same, and should say that they include non-flip runs. Nothing judged changes.

## Other checks
- **House standards.** The setup cell, `pmap` and the Part E workers have docstrings. The C4 cell comments say why the PNG is embedded. Frontmatter, inputs with sources, assumptions, method, results, conclusions and "How to reproduce" are all present.
- **Reproduce instructions.** These are accurate. The stated run time is for a lightly loaded machine. On a shared machine, expect up to about twice as long (polish, no finding).
- **Internal consistency, not a defect.** Conclusions point 2 gives the smallest stopping margins as 0.0045 / 0.011 / 0.026 pcm and "70 to 110" solves, for the adversarial set only. Point 4.3 and F-0175 give 0.001 to 0.026 and 60 to 110, over both sets. Both match E1. A reader comparing the two may wonder why they differ, because point 2 does not say "adversarial only" in that bullet.

## Proposed glossary entry
- *Loading run:* one evaluation of one loading under one change, for example the +1 pcm shift. A loading evaluated at +1 and −1 pcm gives two loading runs.
