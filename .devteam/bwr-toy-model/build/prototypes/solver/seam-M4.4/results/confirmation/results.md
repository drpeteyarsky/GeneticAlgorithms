# Benchmark results

Runs per configuration: 31 (seeds 1000 to 1030).  Values are medians over runs.  "Acceptable" is the share of runs whose final population holds at least one solution with c <= c_star + tol.  A dash means fewer than half of the runs found an acceptable solution.

## T1

| Algorithm | best c | acceptable runs | best s (acceptable) | best s (within tol of own best c) | hypervolume | diversity |
|---|---|---|---|---|---|---|
| GA-plain | 0.0681 | 81% | 75.919 | 70.455 | 0.5310 | 0.1633 |
| GA | 0.0040 | 100% | 87.537 | 84.264 | 0.4554 | 0.1471 |
| Lex | 0.0040 | 100% | 82.194 | 82.194 | 0.4520 | 0.1478 |
| EpsLex | 0.3095 | 74% | 1.306 | 0.1147 | 0.9893 | 0.1462 |
| FeasFirst | 0.0392 | 100% | 0.9196 | 0.9196 | 0.9857 | 0.2346 |
| Weighted | 0.0206 | 100% | 1.077 | 1.077 | 0.9926 | 0.1511 |
| NSGA-II | 7.009 | 0% | — | 0.7875 | 0.8587 | 0.4036 |
| SSGA | 0.0044 | 100% | 23.642 | 23.642 | 0.8424 | 0.1883 |
| SSGA-anneal | 0.0199 | 100% | 25.486 | 25.486 | 0.8423 | 0.1423 |
| SSGA-2sex | 0.0044 | 100% | 20.860 | 20.860 | 0.8727 | 0.1724 |

## T2

| Algorithm | best c | acceptable runs | best s (acceptable) | best s (within tol of own best c) | hypervolume | diversity |
|---|---|---|---|---|---|---|
| GA-plain | 2.23e-16 | 100% | 12.794 | 12.794 | 0.7258 | 0.1183 |
| GA | 2.21e-21 | 100% | 14.858 | 14.858 | 0.7292 | 0.0986 |
| Lex | 2.21e-21 | 100% | 14.858 | 14.858 | 0.7292 | 0.0986 |
| EpsLex | 1.21e-11 | 100% | 0.0041 | 0.0041 | 0.9999 | 0.1039 |
| FeasFirst | 8.48e-12 | 100% | 0.0039 | 0.0039 | 0.9999 | 0.1042 |
| Weighted | 3.64e-13 | 100% | 0.000113 | 0.000113 | 1.0000 | 0.0917 |
| NSGA-II | 1.4e-16 | 100% | 0.000663 | 0.000663 | 1.0000 | 0.0077 |
| SSGA | 9.41e-16 | 100% | 3.196 | 3.196 | 0.9393 | 0.2156 |
| SSGA-anneal | 3.48e-18 | 100% | 2.233 | 2.233 | 0.9559 | 0.0943 |
| SSGA-2sex | 4.32e-15 | 100% | 3.198 | 3.198 | 0.9395 | 0.2065 |

## T3

| Algorithm | best c | acceptable runs | best s (acceptable) | best s (within tol of own best c) | hypervolume | diversity |
|---|---|---|---|---|---|---|
| GA-plain | 0.1464 | 6% | — | 0.9911 | 0.1190 | 0.1484 |
| GA | 0.0034 | 97% | 0.9805 | 0.9642 | 0.1242 | 0.0561 |
| Lex | 0.0034 | 97% | 0.9805 | 0.9642 | 0.1242 | 0.0561 |
| EpsLex | 0.1705 | 3% | — | 0.9210 | 0.1515 | 0.1599 |
| FeasFirst | 0.0172 | 97% | 0.9744 | 0.9528 | 0.1395 | 0.0709 |
| Weighted | 0.0030 | 94% | 0.9739 | 0.9642 | 0.1249 | 0.0560 |
| NSGA-II | 0.4587 | 0% | — | 0.9325 | 0.2553 | 0.6798 |
| SSGA | 0.0086 | 90% | 0.9847 | 0.9732 | 0.1397 | 0.0642 |
| SSGA-anneal | 0.0071 | 100% | 0.9888 | 0.9712 | 0.1443 | 0.0562 |
| SSGA-2sex | 0.0072 | 84% | 0.9705 | 0.9668 | 0.1367 | 0.0593 |

## T4

| Algorithm | best c | acceptable runs | best s (acceptable) | best s (within tol of own best c) | hypervolume | diversity |
|---|---|---|---|---|---|---|
| GA-plain | 1.743 | 90% | 0.0135 | 0.0133 | 0.9633 | 0.1451 |
| GA | 1.745 | 81% | 0.0139 | 0.0134 | 0.9640 | 0.1105 |
| Lex | 1.745 | 81% | 0.0139 | 0.0134 | 0.9640 | 0.1105 |
| EpsLex | 1.738 | 97% | 0.0135 | 0.0113 | 0.9681 | 0.1043 |
| FeasFirst | 1.746 | 81% | 0.0121 | 0.0119 | 0.9646 | 0.1047 |
| Weighted | 1.741 | 84% | 0.0135 | 0.0132 | 0.9651 | 0.1123 |
| NSGA-II | 1.758 | 90% | 0.0119 | 0.0109 | 0.9663 | 0.1533 |
| SSGA | 1.733 | 100% | 0.0136 | 0.0132 | 0.9687 | 0.1457 |
| SSGA-anneal | 1.734 | 97% | 0.0132 | 0.0129 | 0.9673 | 0.1183 |
| SSGA-2sex | 1.742 | 97% | 0.0138 | 0.0137 | 0.9661 | 0.1469 |

# Significance tests

Two-sided Mann-Whitney U tests of each SSGA variant against each baseline, Holm-corrected within each problem and measure.  A is the Vargha-Delaney effect size (probability the SSGA run is better; 0.5 = no difference, above 0.71 or below 0.29 is a large effect).  Runs with no acceptable solution count as the worst value for the acceptable-set measure.  Cells show A, with ▲ (SSGA significantly better), ▼ (significantly worse) or a blank (not significant at 0.05).

## best critical value (`best_c`)

| Problem | SSGA variant | GA-plain | GA | Lex | EpsLex | FeasFirst | Weighted | NSGA-II |
|---|---|---|---|---|---|---|---|---|
| T1 | SSGA | 0.94▲ | 0.45 | 0.45 | 0.98▲ | 0.88▲ | 0.86▲ | 1.00▲ |
| T1 | SSGA-anneal | 0.79▲ | 0.20▼ | 0.20▼ | 0.95▲ | 0.66 | 0.54 | 1.00▲ |
| T1 | SSGA-2sex | 0.92▲ | 0.47 | 0.47 | 0.99▲ | 0.85▲ | 0.79▲ | 1.00▲ |
| T2 | SSGA | 0.36 | 0.03▼ | 0.03▼ | 0.97▲ | 0.96▲ | 0.89▲ | 0.33▼ |
| T2 | SSGA-anneal | 0.73▲ | 0.19▼ | 0.19▼ | 0.99▲ | 0.99▲ | 0.98▲ | 0.70▲ |
| T2 | SSGA-2sex | 0.39 | 0.06▼ | 0.06▼ | 0.97▲ | 0.96▲ | 0.87▲ | 0.36 |
| T3 | SSGA | 0.98▲ | 0.43 | 0.43 | 0.99▲ | 0.67 | 0.42 | 1.00▲ |
| T3 | SSGA-anneal | 1.00▲ | 0.43 | 0.43 | 1.00▲ | 0.74▲ | 0.40 | 1.00▲ |
| T3 | SSGA-2sex | 0.98▲ | 0.37 | 0.37 | 0.99▲ | 0.66 | 0.36 | 1.00▲ |
| T4 | SSGA | 0.64 | 0.63 | 0.63 | 0.54 | 0.69 | 0.63 | 0.80▲ |
| T4 | SSGA-anneal | 0.65 | 0.63 | 0.63 | 0.57 | 0.68 | 0.63 | 0.79▲ |
| T4 | SSGA-2sex | 0.53 | 0.55 | 0.55 | 0.41 | 0.58 | 0.53 | 0.69 |

## best nice-to-have among acceptable (`s_acc`)

| Problem | SSGA variant | GA-plain | GA | Lex | EpsLex | FeasFirst | Weighted | NSGA-II |
|---|---|---|---|---|---|---|---|---|
| T1 | SSGA | 0.95▲ | 0.96▲ | 0.97▲ | 0.27▼ | 0.09▼ | 0.01▼ | 1.00▲ |
| T1 | SSGA-anneal | 0.93▲ | 0.93▲ | 0.94▲ | 0.27▼ | 0.09▼ | 0.00▼ | 1.00▲ |
| T1 | SSGA-2sex | 0.98▲ | 0.99▲ | 0.99▲ | 0.27▼ | 0.10▼ | 0.01▼ | 1.00▲ |
| T2 | SSGA | 0.95▲ | 0.93▲ | 0.93▲ | 0.00▼ | 0.00▼ | 0.00▼ | 0.00▼ |
| T2 | SSGA-anneal | 0.93▲ | 0.92▲ | 0.92▲ | 0.00▼ | 0.00▼ | 0.00▼ | 0.00▼ |
| T2 | SSGA-2sex | 0.95▲ | 0.93▲ | 0.93▲ | 0.00▼ | 0.00▼ | 0.00▼ | 0.00▼ |
| T3 | SSGA | 0.94▲ | 0.43 | 0.43 | 0.95▲ | 0.36 | 0.36 | 0.95▲ |
| T3 | SSGA-anneal | 0.99▲ | 0.46 | 0.46 | 1.00▲ | 0.40 | 0.40 | 1.00▲ |
| T3 | SSGA-2sex | 0.91▲ | 0.53 | 0.53 | 0.92▲ | 0.50 | 0.48 | 0.92▲ |
| T4 | SSGA | 0.52 | 0.64 | 0.64 | 0.50 | 0.33 | 0.57 | 0.16▼ |
| T4 | SSGA-anneal | 0.57 | 0.68 | 0.68 | 0.54 | 0.32 | 0.60 | 0.15▼ |
| T4 | SSGA-2sex | 0.47 | 0.57 | 0.57 | 0.44 | 0.32 | 0.50 | 0.16▼ |

## best nice-to-have within tol of run's best (`s_rel`)

| Problem | SSGA variant | GA-plain | GA | Lex | EpsLex | FeasFirst | Weighted | NSGA-II |
|---|---|---|---|---|---|---|---|---|
| T1 | SSGA | 0.96▲ | 0.97▲ | 0.98▲ | 0.00▼ | 0.09▼ | 0.01▼ | 0.01▼ |
| T1 | SSGA-anneal | 0.91▲ | 0.93▲ | 0.94▲ | 0.00▼ | 0.09▼ | 0.00▼ | 0.01▼ |
| T1 | SSGA-2sex | 0.98▲ | 0.99▲ | 0.99▲ | 0.00▼ | 0.10▼ | 0.01▼ | 0.02▼ |
| T2 | SSGA | 0.95▲ | 0.93▲ | 0.93▲ | 0.00▼ | 0.00▼ | 0.00▼ | 0.00▼ |
| T2 | SSGA-anneal | 0.93▲ | 0.92▲ | 0.92▲ | 0.00▼ | 0.00▼ | 0.00▼ | 0.00▼ |
| T2 | SSGA-2sex | 0.95▲ | 0.93▲ | 0.93▲ | 0.00▼ | 0.00▼ | 0.00▼ | 0.00▼ |
| T3 | SSGA | 0.74▲ | 0.44 | 0.44 | 0.14▼ | 0.31▼ | 0.44 | 0.17▼ |
| T3 | SSGA-anneal | 0.70▲ | 0.47 | 0.47 | 0.18▼ | 0.39 | 0.47 | 0.21▼ |
| T3 | SSGA-2sex | 0.76▲ | 0.49 | 0.49 | 0.17▼ | 0.38 | 0.49 | 0.21▼ |
| T4 | SSGA | 0.52 | 0.53 | 0.53 | 0.01▼ | 0.26▼ | 0.47 | 0.00▼ |
| T4 | SSGA-anneal | 0.58 | 0.59 | 0.59 | 0.01▼ | 0.29▼ | 0.53 | 0.00▼ |
| T4 | SSGA-2sex | 0.46 | 0.45 | 0.45 | 0.03▼ | 0.26▼ | 0.40 | 0.02▼ |

## hypervolume (`hv`)

| Problem | SSGA variant | GA-plain | GA | Lex | EpsLex | FeasFirst | Weighted | NSGA-II |
|---|---|---|---|---|---|---|---|---|
| T1 | SSGA | 0.97▲ | 0.98▲ | 0.98▲ | 0.01▼ | 0.10▼ | 0.01▼ | 0.44 |
| T1 | SSGA-anneal | 0.92▲ | 0.94▲ | 0.94▲ | 0.00▼ | 0.10▼ | 0.00▼ | 0.45 |
| T1 | SSGA-2sex | 0.99▲ | 0.99▲ | 0.99▲ | 0.01▼ | 0.11▼ | 0.00▼ | 0.58 |
| T2 | SSGA | 0.94▲ | 0.92▲ | 0.92▲ | 0.00▼ | 0.00▼ | 0.00▼ | 0.00▼ |
| T2 | SSGA-anneal | 0.91▲ | 0.90▲ | 0.90▲ | 0.01▼ | 0.01▼ | 0.00▼ | 0.00▼ |
| T2 | SSGA-2sex | 0.94▲ | 0.92▲ | 0.92▲ | 0.00▼ | 0.00▼ | 0.00▼ | 0.00▼ |
| T3 | SSGA | 0.68 | 0.57 | 0.57 | 0.36 | 0.41 | 0.57 | 0.03▼ |
| T3 | SSGA-anneal | 0.67 | 0.55 | 0.55 | 0.37 | 0.42 | 0.55 | 0.01▼ |
| T3 | SSGA-2sex | 0.66 | 0.53 | 0.53 | 0.32 | 0.40 | 0.53 | 0.03▼ |
| T4 | SSGA | 0.75▲ | 0.77▲ | 0.77▲ | 0.50 | 0.67 | 0.75▲ | 0.53 |
| T4 | SSGA-anneal | 0.62 | 0.65 | 0.65 | 0.37 | 0.55 | 0.65 | 0.44 |
| T4 | SSGA-2sex | 0.61 | 0.66 | 0.66 | 0.37 | 0.57 | 0.64 | 0.45 |

# Mating-bias sweep (SSGA pool size k)

k = 1 is the GA; larger k means a stronger preference for attractive mates.  Medians over runs.

| Problem | k | best c | acceptable runs | best s (within tol of own best c) |
|---|---|---|---|---|
| T1 | 1 | 0.0040 | 100% | 84.264 |
| T1 | 2 | 0.0044 | 100% | 23.642 |
| T1 | 4 | 1.180 | 19% | 40.328 |
| T1 | 8 | 7.452 | 0% | 76.342 |
| T2 | 1 | 2.21e-21 | 100% | 14.858 |
| T2 | 2 | 9.41e-16 | 100% | 3.196 |
| T2 | 4 | 3.53e-14 | 100% | 0.0086 |
| T2 | 8 | 9.65e-16 | 100% | 1.9e-05 |
| T3 | 1 | 0.0034 | 97% | 0.9642 |
| T3 | 2 | 0.0086 | 90% | 0.9732 |
| T3 | 4 | 0.0432 | 61% | 0.9718 |
| T3 | 8 | 0.1169 | 26% | 0.9537 |
| T4 | 1 | 1.745 | 81% | 0.0134 |
| T4 | 2 | 1.733 | 100% | 0.0132 |
| T4 | 4 | 1.743 | 81% | 0.0144 |
| T4 | 8 | 1.744 | 61% | 0.0144 |

# Tolerance misspecification

FeasFirst and EpsLex are told the tolerance scaled by the factor shown; the measures still use the true tolerance.  The SSGA does not use the tolerance at all.  Medians over runs.

| Problem | Algorithm | factor | best c | acceptable runs | best s (acceptable) |
|---|---|---|---|---|---|
| T1 | FeasFirst | 0.1 | 0.0211 | 100% | 7.567 |
| T1 | FeasFirst | 1 | 0.0392 | 100% | 0.9196 |
| T1 | FeasFirst | 3 | 1.039 | 45% | — |
| T1 | FeasFirst | 10 | 3.168 | 6% | — |
| T1 | EpsLex | 0.1 | 0.0423 | 100% | 0.5159 |
| T1 | EpsLex | 1 | 0.3095 | 74% | 1.306 |
| T1 | EpsLex | 3 | 3.108 | 3% | — |
| T1 | EpsLex | 10 | 8.089 | 0% | — |
| T1 | SSGA | n/a | 0.0044 | 100% | 23.642 |
| T2 | FeasFirst | 0.1 | 2.64e-12 | 100% | 1.280 |
| T2 | FeasFirst | 1 | 8.48e-12 | 100% | 0.0039 |
| T2 | FeasFirst | 3 | 4.5e-12 | 100% | 0.000151 |
| T2 | FeasFirst | 10 | 3.33e-12 | 100% | 3.87e-05 |
| T2 | EpsLex | 0.1 | 2.64e-12 | 100% | 1.254 |
| T2 | EpsLex | 1 | 1.21e-11 | 100% | 0.0041 |
| T2 | EpsLex | 3 | 6.49e-12 | 100% | 0.000175 |
| T2 | EpsLex | 10 | 1.56e-12 | 100% | 3.87e-05 |
| T2 | SSGA | n/a | 9.41e-16 | 100% | 3.196 |
| T3 | FeasFirst | 0.1 | 0.0037 | 97% | 0.9805 |
| T3 | FeasFirst | 1 | 0.0172 | 97% | 0.9744 |
| T3 | FeasFirst | 3 | 0.0569 | 32% | — |
| T3 | FeasFirst | 10 | 0.2283 | 0% | — |
| T3 | EpsLex | 0.1 | 0.0060 | 97% | 0.9732 |
| T3 | EpsLex | 1 | 0.1705 | 3% | — |
| T3 | EpsLex | 3 | 0.5954 | 0% | — |
| T3 | EpsLex | 10 | 0.7070 | 0% | — |
| T3 | SSGA | n/a | 0.0086 | 90% | 0.9847 |
| T4 | FeasFirst | 0.1 | 1.745 | 81% | 0.0139 |
| T4 | FeasFirst | 1 | 1.746 | 81% | 0.0121 |
| T4 | FeasFirst | 3 | 1.757 | 87% | 0.0144 |
| T4 | FeasFirst | 10 | 1.777 | 74% | 0.0145 |
| T4 | EpsLex | 0.1 | 1.748 | 71% | 0.0135 |
| T4 | EpsLex | 1 | 1.738 | 97% | 0.0135 |
| T4 | EpsLex | 3 | 1.766 | 84% | 0.0145 |
| T4 | EpsLex | 10 | 1.763 | 84% | 0.0144 |
| T4 | SSGA | n/a | 1.733 | 100% | 0.0136 |
