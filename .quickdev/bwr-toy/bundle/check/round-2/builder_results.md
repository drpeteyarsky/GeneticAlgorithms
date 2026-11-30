# Benchmark results

Runs per configuration: 20 (seeds 0 to 19).  Values are medians over runs.  "Acceptable" is the share of runs whose final population holds at least one solution with c <= c_star + tol.  A dash means fewer than half of the runs found an acceptable solution.

## BWR-cost

| Algorithm | best c | acceptable runs | best s (acceptable) | best s (within tol of own best c) | hypervolume | diversity |
|---|---|---|---|---|---|---|
| GA-plain | 0 | 65% | 23.800 | 22.575 | 0.2524 | 0.1605 |
| GA | 0 | 70% | 24.025 | 22.400 | 0.2499 | 0.1487 |
| Lex | 0 | 70% | 23.925 | 22.200 | 0.2499 | 0.1231 |
| EpsLex | 0.6553 | 60% | 23.275 | 21.950 | 0.2683 | 0.1517 |
| FeasFirst | 0 | 70% | 23.250 | 22.175 | 0.2551 | 0.1309 |
| Weighted | 0.6771 | 65% | 23.900 | 22.525 | 0.2499 | 0.1497 |
| NSGA-II | 29.039 | 10% | — | 20.750 | 0.3350 | 2.245 |
| SSGA | 0.0534 | 60% | 23.700 | 21.975 | 0.2393 | 0.1566 |
| SSGA-anneal | 10.586 | 40% | — | 21.950 | 0.2390 | 0.1390 |
| SSGA-2sex | 0 | 60% | 23.575 | 22.500 | 0.2524 | 0.1289 |

## BWR-margin

| Algorithm | best c | acceptable runs | best s (acceptable) | best s (within tol of own best c) | hypervolume | diversity |
|---|---|---|---|---|---|---|
| GA-plain | 0 | 65% | 0.9790 | 0.9790 | 0.1565 | 0.1605 |
| GA | 0 | 70% | 0.9843 | 0.9791 | 0.1814 | 0.1487 |
| Lex | 0 | 70% | 0.9802 | 0.9741 | 0.2058 | 0.1516 |
| EpsLex | 0 | 60% | 0.9574 | 0.9384 | 0.2158 | 0.1609 |
| FeasFirst | 0 | 70% | 0.9480 | 0.9389 | 0.2459 | 0.1712 |
| Weighted | 3.153 | 55% | 0.9955 | 0.9784 | 0.2143 | 0.1388 |
| NSGA-II | 0 | 65% | 0.9408 | 0.9396 | 0.5477 | 1.413 |
| SSGA | 0 | 80% | 0.9749 | 0.9735 | 0.2516 | 0.1657 |
| SSGA-anneal | 0 | 65% | 0.9793 | 0.9744 | 0.2727 | 0.1464 |
| SSGA-2sex | 0 | 70% | 0.9800 | 0.9768 | 0.2200 | 0.1534 |

# Significance tests

Two-sided Mann-Whitney U tests of each SSGA variant against each baseline, Holm-corrected within each problem and measure.  A is the Vargha-Delaney effect size (probability the SSGA run is better; 0.5 = no difference, above 0.71 or below 0.29 is a large effect).  Runs with no acceptable solution count as the worst value for the acceptable-set measure.  Cells show A, with ▲ (SSGA significantly better), ▼ (significantly worse) or a blank (not significant at 0.05).

## best critical value (`best_c`)

| Problem | SSGA variant | GA-plain | GA | Lex | EpsLex | FeasFirst | Weighted | NSGA-II |
|---|---|---|---|---|---|---|---|---|
| BWR-cost | SSGA | 0.46 | 0.47 | 0.47 | 0.53 | 0.47 | 0.49 | 0.77▲ |
| BWR-cost | SSGA-anneal | 0.37 | 0.39 | 0.39 | 0.43 | 0.39 | 0.37 | 0.70 |
| BWR-cost | SSGA-2sex | 0.48 | 0.51 | 0.51 | 0.54 | 0.51 | 0.51 | 0.75▲ |
| BWR-margin | SSGA | 0.56 | 0.57 | 0.57 | 0.59 | 0.54 | 0.67 | 0.58 |
| BWR-margin | SSGA-anneal | 0.49 | 0.50 | 0.50 | 0.52 | 0.47 | 0.59 | 0.50 |
| BWR-margin | SSGA-2sex | 0.52 | 0.53 | 0.53 | 0.55 | 0.50 | 0.62 | 0.54 |

## best nice-to-have among acceptable (`s_acc`)

| Problem | SSGA variant | GA-plain | GA | Lex | EpsLex | FeasFirst | Weighted | NSGA-II |
|---|---|---|---|---|---|---|---|---|
| BWR-cost | SSGA | 0.51 | 0.51 | 0.49 | 0.47 | 0.45 | 0.54 | 0.72▲ |
| BWR-cost | SSGA-anneal | 0.37 | 0.36 | 0.34 | 0.37 | 0.34 | 0.39 | 0.63 |
| BWR-cost | SSGA-2sex | 0.48 | 0.49 | 0.46 | 0.44 | 0.42 | 0.51 | 0.72▲ |
| BWR-margin | SSGA | 0.61 | 0.62 | 0.51 | 0.46 | 0.41 | 0.55 | 0.40 |
| BWR-margin | SSGA-anneal | 0.56 | 0.58 | 0.47 | 0.42 | 0.36 | 0.50 | 0.36 |
| BWR-margin | SSGA-2sex | 0.53 | 0.55 | 0.45 | 0.41 | 0.34 | 0.49 | 0.35 |

## best nice-to-have within tol of run's best (`s_rel`)

| Problem | SSGA variant | GA-plain | GA | Lex | EpsLex | FeasFirst | Weighted | NSGA-II |
|---|---|---|---|---|---|---|---|---|
| BWR-cost | SSGA | 0.57 | 0.60 | 0.57 | 0.44 | 0.53 | 0.58 | 0.30 |
| BWR-cost | SSGA-anneal | 0.58 | 0.61 | 0.57 | 0.44 | 0.54 | 0.59 | 0.31 |
| BWR-cost | SSGA-2sex | 0.51 | 0.54 | 0.49 | 0.36 | 0.45 | 0.51 | 0.28 |
| BWR-margin | SSGA | 0.65 | 0.64 | 0.51 | 0.34 | 0.38 | 0.56 | 0.25 |
| BWR-margin | SSGA-anneal | 0.60 | 0.58 | 0.45 | 0.32 | 0.33 | 0.52 | 0.23▼ |
| BWR-margin | SSGA-2sex | 0.54 | 0.54 | 0.41 | 0.25▼ | 0.29 | 0.48 | 0.17▼ |

## hypervolume (`hv`)

| Problem | SSGA variant | GA-plain | GA | Lex | EpsLex | FeasFirst | Weighted | NSGA-II |
|---|---|---|---|---|---|---|---|---|
| BWR-cost | SSGA | 0.50 | 0.52 | 0.50 | 0.45 | 0.47 | 0.49 | 0.10▼ |
| BWR-cost | SSGA-anneal | 0.47 | 0.52 | 0.50 | 0.41 | 0.44 | 0.46 | 0.10▼ |
| BWR-cost | SSGA-2sex | 0.51 | 0.55 | 0.51 | 0.44 | 0.46 | 0.52 | 0.08▼ |
| BWR-margin | SSGA | 0.69 | 0.66 | 0.57 | 0.48 | 0.55 | 0.58 | 0.03▼ |
| BWR-margin | SSGA-anneal | 0.65 | 0.64 | 0.56 | 0.50 | 0.54 | 0.55 | 0.04▼ |
| BWR-margin | SSGA-2sex | 0.65 | 0.59 | 0.53 | 0.45 | 0.49 | 0.56 | 0.03▼ |
