# Benchmark results

Runs per configuration: 2 (seeds 0 to 1).  Values are medians over runs.  "Acceptable" is the share of runs whose final population holds at least one solution with c <= c_star + tol.  A dash means fewer than half of the runs found an acceptable solution.

## BWR-cost

Model version: bwr-toy-2.0.0+data.4b40e548443b (20 runs)

| Algorithm | best c | acceptable runs | best s (acceptable) | best s (within tol of own best c) | hypervolume | diversity |
|---|---|---|---|---|---|---|
| GA-plain | — | 0% | — | — | 0.1031 | 3.376 |
| GA | — | 0% | — | — | 0.1031 | 3.380 |
| Lex | — | 0% | — | — | 0.1031 | 3.380 |
| EpsLex | — | 0% | — | — | 0.1031 | 3.380 |
| FeasFirst | — | 0% | — | — | 0.1031 | 3.380 |
| Weighted | — | 0% | — | — | 0.1031 | 3.380 |
| NSGA-II | — | 0% | — | — | 0.1031 | 2.986 |
| SSGA | — | 0% | — | — | 0.1031 | 3.380 |
| SSGA-anneal | — | 0% | — | — | 0.1031 | 3.375 |
| SSGA-2sex | — | 0% | — | — | 0.1031 | 3.342 |

## BWR-margin

Model version: bwr-toy-2.0.0+data.4b40e548443b (20 runs)

| Algorithm | best c | acceptable runs | best s (acceptable) | best s (within tol of own best c) | hypervolume | diversity |
|---|---|---|---|---|---|---|
| GA-plain | — | 0% | — | — | 0.000649 | 3.376 |
| GA | — | 0% | — | — | 0.000649 | 3.380 |
| Lex | — | 0% | — | — | 0.000649 | 3.380 |
| EpsLex | — | 0% | — | — | 0.000649 | 3.380 |
| FeasFirst | — | 0% | — | — | 0.000649 | 3.380 |
| Weighted | — | 0% | — | — | 0.000649 | 3.380 |
| NSGA-II | — | 0% | — | — | 0.000649 | 2.986 |
| SSGA | — | 0% | — | — | 0.000649 | 3.380 |
| SSGA-anneal | — | 0% | — | — | 0.000649 | 3.375 |
| SSGA-2sex | — | 0% | — | — | 0.000649 | 3.342 |

## T1

| Algorithm | best c | acceptable runs | best s (acceptable) | best s (within tol of own best c) | hypervolume | diversity |
|---|---|---|---|---|---|---|
| GA-plain | 167 | 0% | — | 104 | 0 | 1.695 |
| GA | 168 | 0% | — | 82.788 | 0 | 1.701 |
| Lex | 168 | 0% | — | 82.788 | 0 | 1.701 |
| EpsLex | 168 | 0% | — | 82.788 | 0 | 1.701 |
| FeasFirst | 168 | 0% | — | 82.788 | 0 | 1.701 |
| Weighted | 168 | 0% | — | 82.788 | 0 | 1.701 |
| NSGA-II | 166 | 0% | — | 107 | 0 | 1.437 |
| SSGA | 164 | 0% | — | 86.549 | 0 | 1.705 |
| SSGA-anneal | 169 | 0% | — | 83.707 | 0 | 1.701 |
| SSGA-2sex | 169 | 0% | — | 109 | 0 | 1.696 |

# Significance tests

Two-sided Mann-Whitney U tests of each SSGA variant against each baseline, Holm-corrected within each problem and measure.  A is the Vargha-Delaney effect size (probability the SSGA run is better; 0.5 = no difference, above 0.71 or below 0.29 is a large effect).  Runs with no acceptable solution count as the worst value for the acceptable-set measure.  Cells show A, with ▲ (SSGA significantly better), ▼ (significantly worse) or a blank (not significant at 0.05).

## best critical value (`best_c`)

| Problem | SSGA variant | GA-plain | GA | Lex | EpsLex | FeasFirst | Weighted | NSGA-II |
|---|---|---|---|---|---|---|---|---|
| BWR-cost | SSGA | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| BWR-cost | SSGA-anneal | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| BWR-cost | SSGA-2sex | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| BWR-margin | SSGA | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| BWR-margin | SSGA-anneal | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| BWR-margin | SSGA-2sex | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| T1 | SSGA | 0.50 | 0.62 | 0.62 | 0.62 | 0.62 | 0.62 | 0.50 |
| T1 | SSGA-anneal | 0.38 | 0.38 | 0.38 | 0.38 | 0.38 | 0.38 | 0.25 |
| T1 | SSGA-2sex | 0.38 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.25 |

## best nice-to-have among acceptable (`s_acc`)

| Problem | SSGA variant | GA-plain | GA | Lex | EpsLex | FeasFirst | Weighted | NSGA-II |
|---|---|---|---|---|---|---|---|---|
| BWR-cost | SSGA | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| BWR-cost | SSGA-anneal | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| BWR-cost | SSGA-2sex | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| BWR-margin | SSGA | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| BWR-margin | SSGA-anneal | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| BWR-margin | SSGA-2sex | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| T1 | SSGA | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| T1 | SSGA-anneal | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| T1 | SSGA-2sex | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |

## best nice-to-have within tol of run's best (`s_rel`)

| Problem | SSGA variant | GA-plain | GA | Lex | EpsLex | FeasFirst | Weighted | NSGA-II |
|---|---|---|---|---|---|---|---|---|
| BWR-cost | SSGA | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| BWR-cost | SSGA-anneal | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| BWR-cost | SSGA-2sex | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| BWR-margin | SSGA | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| BWR-margin | SSGA-anneal | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| BWR-margin | SSGA-2sex | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| T1 | SSGA | 0.50 | 0.38 | 0.38 | 0.38 | 0.38 | 0.38 | 0.75 |
| T1 | SSGA-anneal | 0.62 | 0.38 | 0.38 | 0.38 | 0.38 | 0.38 | 0.75 |
| T1 | SSGA-2sex | 0.12 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.50 |

## hypervolume (`hv`)

| Problem | SSGA variant | GA-plain | GA | Lex | EpsLex | FeasFirst | Weighted | NSGA-II |
|---|---|---|---|---|---|---|---|---|
| BWR-cost | SSGA | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| BWR-cost | SSGA-anneal | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| BWR-cost | SSGA-2sex | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| BWR-margin | SSGA | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| BWR-margin | SSGA-anneal | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| BWR-margin | SSGA-2sex | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| T1 | SSGA | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| T1 | SSGA-anneal | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |
| T1 | SSGA-2sex | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |

# Figures

- Figure 2 (fig2-convergence.png), BWR-cost, median best critical c: not plotted; every plotted median is infinite (no run reached a finite value).
- Figure 2 (fig2-convergence.png), BWR-cost, median best s (within tol): not plotted; every plotted median is infinite (no run reached a finite value).
- Figure 2 (fig2-convergence.png), BWR-margin, median best critical c: not plotted; every plotted median is infinite (no run reached a finite value).
- Figure 2 (fig2-convergence.png), BWR-margin, median best s (within tol): not plotted; every plotted median is infinite (no run reached a finite value).
