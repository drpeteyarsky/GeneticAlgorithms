---
id: QA-RERUN-CALC-005
type: review
author_role: qa-reviewer
milestone: M2.6
version: 1
status: in-review
owner: team
inputs: [CALC-005 (v2), RES-LIT-002 (v3), F-0040]
visible_to: [team-lead, qa-reviewer, test-engineer, researcher, architect]
---

# QA review QA-RERUN-CALC-005 of CALC-005 v2 (rerun in timing window WT-1)
Verdict: pass with fixes

Every deterministic number reproduces exactly, including all the numbers behind the 0.22 hot worth and the 8.5 MWt note. The timing ratios keep their direction except one (the Chebyshev warm start at n = 196). Four to five of the 18 ratios are outside the +/- 40% band that RES-LIT-002 v3 states. The fixes I ask for are F-0145 and F-0146. Neither touches decision #3 or decision #5.

## What I ran

- **Task.** T-M2.6-5, dispatch D-0008, timing window WT-1.
- **Notebook.** `build/calcs/CALC-005-research-addendum-checks.ipynb` v2, as handed to me. SHA-256 of the input: `11b3dbf7e2da2dad9bdb94ee57cf032e870a9bfd1c79c65bdc4fb1dd7dee71ab`. It held the Test Engineer's WT-1a outputs (run 13:34:11 to 13:34:24).
- **How.** I ran an unchanged copy in a fresh kernel with `jupyter nbconvert --to notebook --execute --inplace`, at `_runs/D-0008-qa-reviewer/rerun/CALC-005-qa-rerun.ipynb`. I did not change the workspace notebook, so its recorded run is still the WT-1a run.
- **Thread count.** The Setup cell set one BLAS thread and confirmed it through OpenBLAS ("BLAS threads in use: 1").
- **Environment.** Python 3.13.18, numpy 2.5.3, scipy 1.18.1. The CPU was an Intel Xeon at 2.10 GHz with 4 logical processors. This is the same environment the notebook records.
- **Timing and load.** The whole run took 13.9 s, from 13:36:56 to 13:37:10 UTC on 2026-12-01. The timing cells ran from 13:36:58 to 13:37:07. The load average is the share of CPU demand averaged over the last 1, 5 and 15 minutes.

| When | 1-min | 5-min | 15-min |
|---|---|---|---|
| Start of my session (13:36:35) | 0.07 | 0.08 | 0.02 |
| Just before the kernel started (13:36:56) | 0.05 | 0.07 | 0.02 |
| Start of the timing cells (printed by the notebook) | 0.05 | - | - |
| End of the timing cells (printed by the notebook) | 0.19 | - | - |
| End of the notebook (13:37:10) | 0.19 | 0.10 | 0.03 |
| After my comparisons | 0.09 | 0.08 | 0.02 |

Before the run, the only other process using CPU was the agent host process, at about 3%. The machine was quiet, as WT-1 requires.

## Results by kind of number

The notebook counts 238 comparisons. Here is the result for each kind.

| Kind | Checks | Reproduced in my rerun | Same as WT-1a? |
|---|---|---|---|
| Exact (deterministic) | 194 | 194 | Yes. Every printed stated and computed value is identical. |
| Round-off level (dense eigensolver errors, both below 1E-9 pcm) | 4 | 4 | Yes. The computed values are identical (8.88E-11, 3.83E-11, 8.88E-11, 7.65E-12). |
| Statements checked against script output ("claim") | 14 | 14 | Yes |
| Timing ratios (rule: within a factor 1.3) | 26 | 15 (11 not) | No. WT-1a had 13 (13 not). This is expected for timings. |

- The stop rule passed: there were 0 deterministic mismatches, and `KNOWN_MISS` is empty.
- All five sanity checks passed.
- I compared the printed output of every deterministic cell with the WT-1a outputs (the Part A1 deterministic outputs, `cheb_sigma.py`, the bound table, `coarse_error.py` and `worth_cpr.py`). Every cell is identical except for two kinds of line:
  - the running "N of M checks reproduce" counts, which include timing checks;
  - one sanity-check difference between `build_A` and `coarse_error.py`, at the 1E-15 level (-4.4E-16 in WT-1a, 2.0E-15 here). The notebook expects this: the ARPACK start vector is random and moves k only at about 1E-14. It is far below any printed digit.
- The iteration counts and errors of the timing run are identical to WT-1a. Some examples:
  - n = 196: 451 / 121 / 95 / 122 steps, max dk 1.30E-4 and 3.13E-7 pcm;
  - n = 64: 152 / 30 / 23 steps;
  - P = 1000: 123 steps.

**Exact and round-off numbers reproduce. Statements reproduce.**

## The 0.22 hot worth and the 8.5 MWt note

Both rest only on exact checks, and all of those reproduce, with values identical to WT-1a.

- **Hot worth, sec. 2.2 to 2.3 (decision #3).**
  - The six lattice worths at 45% void are 0.22095, 0.22683, 0.27288, 0.27625, 0.18763 and 0.21675.
  - Their median is 0.223892, which gives 0.22 at two figures. Their mean is 0.233547.
  - Their range is 0.1876 to 0.2763, or 0.19 to 0.28. The modern-fuel group runs from 0.19 to 0.23.
  - The largest change from the quadratic check is 0.000409, which is 0.0004 at the stated digits.
  - The ratio to the cold value is 1.375, which is about 1.4.
  - **0.22 rests on numbers that reproduce.** The notebook checks the arithmetic only, not how the values were copied from R8 and R9, and I did not check that either.
- **CPR-equivalent power, sec. 3 (decision #5).**
  - P_lim at MFLCPR 0.90 is 8.50 MWt. The range is 7.419 to 9.840 MWt.
  - The allowance is 1.827, with a range of 1.592 to 2.037.
  - The MFLCPR 0.93 high end is 9.247 MWt, which is 9.2 (the fixed F-0100 cell).
  - Without Monticello, P_lim is 8.556 MWt and the allowance is 1.818.
  - The model's allowance is 1.957, and the allowance times the average power gives 8.406 MWt.
  - **The 8.5 MWt note rests on numbers that reproduce.**

## Timing ratios: direction and the stated band

Each ratio is a method's time divided by the Chebyshev flat-start time from the same run.

- **The notebook's rule** counts a ratio as reproduced if it is within a factor 1.3 of the addendum's.
- **The addendum's band.** RES-LIT-002 v3 (sec. 1.4 introduction and sec. 1.5) states that the time-based factors are "single-run ratios, good to about +/- 40%, for ranking only".
- **How I read the band.** I applied it in two ways: as 0.6 to 1.4 times the stated ratio, and as within a factor 1.4. The addendum does not say which one it means (F-0146).

| Core | Method | Stated | WT-1a | WT-1 (mine) | Mine / stated | Direction (mine) | Within +/- 40%? (0.6-1.4 / factor 1.4) | WT-1 vs WT-1a |
|---|---|---|---|---|---|---|---|---|
| n=196 | power, unaccelerated | 3.490 | 3.071 | 2.922 | 0.84 | same | yes / yes | 1.05 |
| n=196 | Chebyshev, warm start | 0.792 | 1.059 | 1.021 | 1.29 | **reversed** | yes / yes | 1.04 |
| n=196 | Chebyshev, float32 | 0.479 | 0.547 | 0.440 | 0.92 | same | yes / yes | 1.24 |
| n=196 | Lanczos m=25 | 0.521 | 0.615 | 0.515 | 0.99 | same | yes / yes | 1.19 |
| n=196 | Lanczos m=30 | 0.677 | 0.804 | 0.582 | 0.86 | same | yes / yes | 1.38 |
| n=196 | dense eigh, one pair | 3.167 | 5.616 | 2.279 | 0.72 | same | yes / yes | **2.46** |
| n=196 | dense eigh, all modes | 8.917 | 14.396 | 12.812 | 1.44 | same | **no / no** | 1.12 |
| n=196 | Rayleigh-quotient (Wielandt) | 4.771 | 12.029 | 8.712 | 1.83 | same | **no / no** | 1.38 |
| n=64 | power, unaccelerated | 4.000 | 3.906 | 3.952 | 0.99 | same | yes / yes | 1.01 |
| n=64 | Chebyshev, warm start | 0.785 | 0.514 | 0.585 | 0.75 | same | yes / yes | 1.14 |
| n=64 | Chebyshev, float32 | 0.615 | 0.430 | 0.421 | 0.68 | same | yes / **no** | 1.02 |
| n=64 | Lanczos m=20 | 2.154 | 1.644 | 1.709 | 0.79 | same | yes / yes | 1.04 |
| n=64 | dense eigh, one pair | 23.692 | 3.599 | 7.075 | 0.30 | same | **no / no** | 1.97 |
| n=64 | dense eigh, all modes | 11.692 | 8.152 | 13.071 | 1.12 | same | yes / yes | 1.60 |
| n=64 | Rayleigh-quotient (Wielandt) | 5.231 | 5.997 | 5.994 | 1.15 | same | yes / yes | 1.00 |
| n=196 | 60 sweeps sparse LU / dense product | 1.286 | 3.016 | 3.660 | 2.85 | same | **no / no** | 1.21 |
| n=64 | 60 sweeps sparse LU / dense product | 7.000 | 4.597 | 7.855 | 1.12 | same | yes / yes | 1.71 |
| n=196 | us per loading, P=1000 / P=200 | 1.211 | 1.388 | 1.194 | 0.99 | - | yes / yes | 1.16 |

### Speed-up ranges quoted in secs. 1.4 and 1.5

The notebook checks each range against this run, with a factor 1.3 rule.

| Statement | Addendum's own table | WT-1a | WT-1 (mine) | Notebook rule |
|---|---|---|---|---|
| float32 speed-up 1.6 to 2.1x | 1.62-2.09 | 1.83-2.32 | 2.27-2.37 | ok |
| Lanczos 25-30 steps at n=196: 1.5 to 1.9x faster | 1.48-1.92 | 1.24-1.62 | 1.72-1.94 | ok |
| Lanczos at n=64 about 2x slower | 2.15 | 1.64 | 1.71 | ok |
| Wielandt / RQI 3 to 5x slower | 4.77-5.23 | 6.00-12.03 | 5.99-8.71 | not reproduced |
| dense eigensolvers 3 to 24x slower | 3.17-23.69 | 3.60-14.40 | 2.28-13.07 | not reproduced (2.28 < 3/1.3) |
| warm starts 1.2 to 1.3x (rank 4) | 1.26-1.27 | 0.94-1.94 | 0.98-1.71 | not reproduced |

### Direction

Seventeen of the 18 ratios kept their direction.

- **Ruled-out methods are still slower.** Every method the addendum rules out is still slower than the Chebyshev flat start: dense eigensolvers, Rayleigh-quotient iteration, unaccelerated power iteration and sparse LU.
- **Faster candidates are still faster.** At n = 196, float32 and Lanczos with 25 or 30 steps are still faster. At n = 64, Lanczos is still slower.
- **The shortlist ranking (ranks 1 to 3) holds.**
- **One reversal.** The Chebyshev warm start at n = 196 took 1.02 times the flat-start time. The addendum's ratio is 0.79. WT-1a gave 1.06, so two quiet one-thread runs agree that the warm start is not faster in time at n = 196. It still takes 21% fewer steps (95 against 121, deterministic). This weakens the time basis of rank 4 ("warm starts 1.2 to 1.3x") at the size closest to the 764 core. I raise **F-0145**.

### Band

The stated +/- 40% band does not hold.

- **My run.** Four of the 18 ratios are outside 0.6 to 1.4: all-modes dense eigensolver at n = 196, Rayleigh-quotient at n = 196, one-pair dense eigensolver at n = 64, and sparse LU at n = 196. Read as a factor 1.4, five are outside (adding float32 at n = 64).
- **Run to run.** My run and WT-1a were both quiet, at one thread, on the same machine, minutes apart. They still differ by up to a factor 2.46 (one-pair dense eigensolver at n = 196), and by more than 1.4 in four ratios.
- **F-0101.** This confirms, independently, the WT-1a result that reopened F-0101. I raise no new finding for the spread. It is evidence for F-0101.

**Timing ratios: the ranking direction reproduces except for the n = 196 warm start (F-0145). The ratios are not within the stated band (F-0101, reopened).**

## Notebook audit (rerun only)

- **It reproduces.** The notebook ran from a clean kernel with no errors in 14 s, which is within the stated 15 to 30 s. It set the thread count as documented.
- **It is self-contained.** It reads no files, and the seeds are fixed.
- **Timing rule (F-0146).** The notebook's timing rule (a factor 1.3) is not the band the addendum now states (+/- 40%). Neither document says how the band applies. So the notebook's "reproduced" count for timings does not answer directly whether the ratios are within the stated band. I had to work that out myself, above. I raise **F-0146** (polish).
- **What I did not do.** I did not re-audit the full C13 structure, docstrings or the source-value transcription. That was not part of this assignment.

## Findings raised

| ID | Severity | Routed to | Summary |
|---|---|---|---|
| F-0145 | minor | researcher | The time ratio of the Chebyshev warm start at n = 196 is reversed in two quiet one-thread runs (1.06, 1.02 against 0.79). Rank 4's "1.2 to 1.3x" has only a step-count basis at n = 196. |
| F-0146 | polish | test-engineer | The CALC-005 timing rule (a factor 1.3) differs from the band RES-LIT-002 v3 states (+/- 40%). The meaning of the band is not defined. |

Related open item: F-0101 (reopened by WT-1a). This rerun supports reopening it.

## Proposed glossary entry

- **Timing ratio:** a method's wall time for one population divided by the Chebyshev flat-start time from the same run. It is used only to rank methods.
