# Benchmark results

Runs per configuration: 20 (seeds 0 to 19).  Values are medians over runs.  "Acceptable" is the share of runs whose final population holds at least one solution with c <= c_star + tol.  A dash means fewer than half of the runs found an acceptable solution.

## BWR-cost

| Algorithm | best c | acceptable runs | best s (acceptable) | best s (within tol of own best c) | hypervolume | diversity |
|---|---|---|---|---|---|---|
| GA-plain | 0 | 70% | 23.025 | 22.400 | 0.2723 | 0.1520 |
| GA | 0 | 80% | 22.925 | 21.950 | 0.2692 | 0.1380 |
| Lex | 0 | 80% | 22.475 | 21.950 | 0.2747 | 0.1222 |
| EpsLex | 0 | 65% | 23.100 | 21.450 | 0.2866 | 0.1472 |
| FeasFirst | 0 | 80% | 22.375 | 21.825 | 0.2791 | 0.1428 |
| Weighted | 0 | 85% | 22.275 | 21.875 | 0.2788 | 0.1245 |
| NSGA-II | 6.081 | 45% | — | 20.200 | 0.4211 | 1.894 |
| SSGA | 1.364 | 55% | 24.775 | 22.075 | 0.2587 | 0.1483 |
| SSGA-anneal | 0 | 65% | 23.575 | 22.250 | 0.2528 | 0.1381 |
| SSGA-2sex | 7.301 | 45% | — | 21.750 | 0.2809 | 0.1293 |

## BWR-margin

| Algorithm | best c | acceptable runs | best s (acceptable) | best s (within tol of own best c) | hypervolume | diversity |
|---|---|---|---|---|---|---|
| GA-plain | 0 | 70% | 0.9375 | 0.9375 | 0.3102 | 0.1520 |
| GA | 0 | 80% | 0.9358 | 0.9358 | 0.2938 | 0.1380 |
| Lex | 0 | 80% | 0.8777 | 0.8777 | 0.4272 | 0.1266 |
| EpsLex | 0 | 90% | 0.8431 | 0.8431 | 0.5338 | 0.1672 |
| FeasFirst | 0 | 80% | 0.8571 | 0.8571 | 0.4730 | 0.1420 |
| Weighted | 0 | 60% | 0.9197 | 0.9139 | 0.3214 | 0.1341 |
| NSGA-II | 0 | 65% | 0.8231 | 0.8231 | 0.6551 | 0.3166 |
| SSGA | 0 | 70% | 0.9221 | 0.9161 | 0.4221 | 0.1641 |
| SSGA-anneal | 0 | 80% | 0.9117 | 0.9117 | 0.4353 | 0.1439 |
| SSGA-2sex | 0 | 55% | 0.9372 | 0.9216 | 0.3830 | 0.1465 |

# Significance tests

Two-sided Mann-Whitney U tests of each SSGA variant against each baseline, Holm-corrected within each problem and measure.  A is the Vargha-Delaney effect size (probability the SSGA run is better; 0.5 = no difference, above 0.71 or below 0.29 is a large effect).  Runs with no acceptable solution count as the worst value for the acceptable-set measure.  Cells show A, with ▲ (SSGA significantly better), ▼ (significantly worse) or a blank (not significant at 0.05).

## best critical value (`best_c`)

| Problem | SSGA variant | GA-plain | GA | Lex | EpsLex | FeasFirst | Weighted | NSGA-II |
|---|---|---|---|---|---|---|---|---|
| BWR-cost | SSGA | 0.40 | 0.34 | 0.34 | 0.43 | 0.36 | 0.32 | 0.56 |
| BWR-cost | SSGA-anneal | 0.48 | 0.41 | 0.41 | 0.49 | 0.43 | 0.39 | 0.62 |
| BWR-cost | SSGA-2sex | 0.33 | 0.29 | 0.29 | 0.38 | 0.30 | 0.26▼ | 0.50 |
| BWR-margin | SSGA | 0.49 | 0.43 | 0.43 | 0.41 | 0.45 | 0.52 | 0.50 |
| BWR-margin | SSGA-anneal | 0.55 | 0.48 | 0.48 | 0.45 | 0.51 | 0.58 | 0.56 |
| BWR-margin | SSGA-2sex | 0.46 | 0.40 | 0.40 | 0.36 | 0.41 | 0.48 | 0.46 |

## best nice-to-have among acceptable (`s_acc`)

| Problem | SSGA variant | GA-plain | GA | Lex | EpsLex | FeasFirst | Weighted | NSGA-II |
|---|---|---|---|---|---|---|---|---|
| BWR-cost | SSGA | 0.44 | 0.37 | 0.31 | 0.38 | 0.30 | 0.29 | 0.46 |
| BWR-cost | SSGA-anneal | 0.48 | 0.42 | 0.37 | 0.43 | 0.35 | 0.34 | 0.50 |
| BWR-cost | SSGA-2sex | 0.42 | 0.34 | 0.31 | 0.37 | 0.30 | 0.29 | 0.45 |
| BWR-margin | SSGA | 0.57 | 0.54 | 0.34 | 0.27 | 0.34 | 0.53 | 0.34 |
| BWR-margin | SSGA-anneal | 0.62 | 0.57 | 0.37 | 0.26 | 0.36 | 0.55 | 0.34 |
| BWR-margin | SSGA-2sex | 0.50 | 0.47 | 0.31 | 0.23▼ | 0.29 | 0.47 | 0.30 |

## best nice-to-have within tol of run's best (`s_rel`)

| Problem | SSGA variant | GA-plain | GA | Lex | EpsLex | FeasFirst | Weighted | NSGA-II |
|---|---|---|---|---|---|---|---|---|
| BWR-cost | SSGA | 0.56 | 0.55 | 0.47 | 0.39 | 0.43 | 0.47 | 0.17▼ |
| BWR-cost | SSGA-anneal | 0.51 | 0.50 | 0.43 | 0.35 | 0.39 | 0.43 | 0.12▼ |
| BWR-cost | SSGA-2sex | 0.64 | 0.62 | 0.56 | 0.48 | 0.52 | 0.55 | 0.25▼ |
| BWR-margin | SSGA | 0.62 | 0.60 | 0.38 | 0.24▼ | 0.37 | 0.49 | 0.23▼ |
| BWR-margin | SSGA-anneal | 0.65 | 0.62 | 0.39 | 0.22▼ | 0.38 | 0.49 | 0.21▼ |
| BWR-margin | SSGA-2sex | 0.64 | 0.62 | 0.39 | 0.21▼ | 0.37 | 0.47 | 0.22▼ |

## hypervolume (`hv`)

| Problem | SSGA variant | GA-plain | GA | Lex | EpsLex | FeasFirst | Weighted | NSGA-II |
|---|---|---|---|---|---|---|---|---|
| BWR-cost | SSGA | 0.52 | 0.49 | 0.46 | 0.41 | 0.39 | 0.40 | 0.03▼ |
| BWR-cost | SSGA-anneal | 0.47 | 0.44 | 0.42 | 0.35 | 0.33 | 0.36 | 0.02▼ |
| BWR-cost | SSGA-2sex | 0.59 | 0.56 | 0.54 | 0.47 | 0.49 | 0.49 | 0.04▼ |
| BWR-margin | SSGA | 0.64 | 0.69 | 0.45 | 0.34 | 0.44 | 0.59 | 0.06▼ |
| BWR-margin | SSGA-anneal | 0.65 | 0.69 | 0.43 | 0.32 | 0.43 | 0.56 | 0.05▼ |
| BWR-margin | SSGA-2sex | 0.63 | 0.66 | 0.44 | 0.32 | 0.42 | 0.57 | 0.05▼ |
