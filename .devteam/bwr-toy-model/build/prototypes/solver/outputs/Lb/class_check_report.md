# Class check report

- Replaced version: `/home/user/ga/.devteam/bwr-toy-model/build/prototypes/v0` (commit 2de313f9fd1ecc6d00c83d6e9f746afc47066b52, MODEL_VERSION None)
- Candidate: `/home/user/ga/.devteam/bwr-toy-model/build/prototypes/solver/Lb` (commit 2de313f9fd1ecc6d00c83d6e9f746afc47066b52, MODEL_VERSION None, float32: True)
- **Final verdict (7.5 v6.1, all five modes): S**
- Headline: S

## Verdict under each mode of the rodded-output rule (SPEC-TECH-001 v6.1 7.5)

| Mode | Verdict |
|---|---|
| A: rodded outputs from the fixed-rod rerun at the replaced version's positions where the step pattern differs; every other output as produced; all judged | S |
| B: every output as produced; all judged (strict 0.5% on every bundle power) | S |
| C: every output as produced; rodded outputs reported, not judged (ARO and Haling powers judged) | S |
| A2: every output from the fixed-rod rerun where the step pattern differs from the reference's; reference = the replaced version, or the converged reference on a sensitive loading; all judged | S |
| C2: every output from the fixed-rod rerun at the replaced version's positions where the step pattern differs; no sensitive-loading rule; judged as C | S |

Class N: False. Not admissible because: nothing. Incomplete: no.

Float32 rule (7.5): {'threads1': False, 'threads4': 'missing', 'reversed': 'missing', 'classN_shown': False}

## Loadings whose search step pattern differs (mode A list)

None.

## Rerun floor (device check), beside every mode that uses a fixed-rod rerun (7.5)

No mode judged any value from a rerun (no step pattern differs), so there is no floor to report.

## Sensitive loadings against the converged reference (mode A2)

Definition: sensitive: smooth gain (uniform +/-delta k-eff shift on every solve of the replaced version, signs that do not flip the loading's step pattern) above threshold class S limits per pcm in rpf_states (0.5% each) or ARO keff (20 pcm each); both signs flipping counts as sensitive (delta 1e-07, threshold 2.0 limits per pcm).

| Case | Loading | Label | gain (limits/pcm) | candidate vs reference (worst ratio, key) | pattern differs from reference | replaced vs reference (worst ratio, key) | replaced: keff (pcm), rpf_states (rel.), L_efpd (EFPD) |
|---|---|---|---|---|---|---|---|
| adv_c560 | 331 | search:hot_rod[1] | 3.78356487703203 | 0.147, rpf_states | False | 0.142, rpf_states | 0.256, 0.000711, 0.00405 (as produced) |
| adv_c560 | 332 | search:hot_rod[2] | 8.824217698624679 | 0.114, rpf_states | False | 0.0935, rpf_states | 0.0706, 0.000467, 0.00118 (as produced) |
| adv_c764 | 191 | random[191] | 2.063301771638525 | 0.000374, rpf_states | False | 0.0107, rpf_states | 0.0284, 5.33e-05, 0.000272 (as produced) |
| adv_c764 | 290 | random[290] | 10.664182803262795 | 8.95e-06, rpf_states | False | 0.000537, rpf_states | 0.000614, 2.69e-06, 1.3e-05 (as produced) |
| adv_c764 | 301 | decoupled:centre+diag:all-fresh | 2.965034252309748 | 5.22e-05, rpf_states | False | 0.00376, rpf_states | 0.0468, 1.88e-05, 0.000343 (as produced) |
| adv_c764 | 333 | search:hot_rod[3] | 9.834774816364309 | 0.00716, rpf_states | False | 0.00218, rpf_states | 0.000344, 1.09e-05, 0 (as produced) |
| adv_c764 | 334 | search:hot_rod[4] | 2.300953088613526 | 0.00072, rpf_states | False | 0.00064, rpf_states | 0.000478, 3.2e-06, 7.31e-06 (as produced) |
| adv_c764 | 335 | search:hot_rod[5] | 17.759975853269 | 0.00275, rpf_states | False | 0.00547, rpf_states | 0.0108, 2.73e-05, 0.000119 (as produced) |
| adv_c764 | 336 | search:hot_rod[6] | 40.401889360844976 | 0.00217, rpf_states | False | 0.000599, rpf_states | 0.000806, 3e-06, 7.39e-06 (as produced) |
| adv_c764 | 337 | search:hot_rod[7] | 2.89731903128038 | 0.000576, rpf_states | False | 0.00343, rpf_states | 0.00437, 1.71e-05, 0.000132 (as produced) |
| adv_c764 | 342 | search:hot_rod[12] | 3.6190547943348985 | 0.00191, rpf_states | False | 0.000677, rpf_states | 0.000364, 3.39e-06, 2.91e-06 (as produced) |
| adv_c764 | 344 | search:hot_rod[14] | 5.537600771573514 | 0.000284, rpf_states | False | 0.00174, rpf_states | 0.000845, 8.68e-06, 3.88e-05 (as produced) |
| adv_c764 | 353 | search:cold[3] | 5.580913332153212 | 0.0036, rpf_states | False | 0.00353, rpf_states | 0.00421, 1.76e-05, 0.00015 (as produced) |
| adv_c764 | 364 | search:cold[14] | 5.667490935051193 | 0.0335, rpf_states | False | 0.0358, rpf_states | 0.0549, 0.000179, 0.00111 (as produced) |
| adv_c764 | 368 | search:cold[18] | 9.561260931043353 | 0.0568, rpf_states | False | 0.064, rpf_states | 0.00426, 0.00032, 7.41e-05 (as produced) |

## Loadings outside class S, per mode

- A: none
- B: none
- C: none
- A2: none
- C2: none

## Worst output per case and key

| Case | Key | max abs diff | /N ceiling | /S limit (A, B, C, A2, C2) | class (A, B, C, A2, C2) | worst loading, state |
|---|---|---|---|---|---|---|
| adv_c240 | E_states | 4.89e-06 | 0.00489 | 0.00018, 0.00018, not judged, 0.00018, not judged | N, N, N, N, N | 347, 2 |
| adv_c240 | E_target | 1.76e-06 | 0.00176 | 2.74e-05, 2.74e-05, not judged, 2.74e-05, not judged | N, N, N, N, N | 309, None |
| adv_c240 | L_efpd | 5.12e-06 | 5.12e-05 | 6.46e-06, 6.46e-06, 6.46e-06, 6.46e-06, 6.46e-06 | N, N, N, N, N | 309, None |
| adv_c240 | R | 4.96e-09 | 0.000496 | 1.24e-05, 1.24e-05, 1.24e-05, 1.24e-05, 1.24e-05 | N, N, N, N, N | 347, None |
| adv_c240 | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c240 | cv | 1.61e-07 | 0.00161 | 2.44e-06, 2.44e-06, not judged, 2.44e-06, not judged | N, N, N, N, N | 6, None |
| adv_c240 | k_stuck | 3.26e-10 | 3.26e-05 | 1.63e-06, 1.63e-06, 1.63e-06, 1.63e-06, 1.63e-06 | N, N, N, N, N | 352, None |
| adv_c240 | keff | 7.56e-09 | 0.000756 | 3.78e-05, 3.78e-05, 3.78e-05, 3.78e-05, 3.78e-05 | N, N, N, N, N | 335, 3 |
| adv_c240 | keff_rod | 1.45e-08 | 0.00145 | 5.21e-06, 5.21e-06, 5.21e-06, 5.21e-06, 5.21e-06 | N, N, N, N, N | 349, 4 |
| adv_c240 | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c240 | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| adv_c240 | p_haling | 1.43e-07 | 0.00143 | 3.42e-05, 3.42e-05, 3.42e-05, 3.42e-05, 3.42e-05 | N, N, N, N, N | 275, None |
| adv_c240 | pbpr | 1.61e-07 | 0.00161 | 2.63e-05, 2.63e-05, not judged, 2.63e-05, not judged | N, N, N, N, N | 6, None |
| adv_c240 | rod_x | 1.72e-07 | 0.000172 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 309, 6 |
| adv_c240 | rpf_boc | 1.25e-06 | 0.0125 | 0.000137, 0.000137, 0.000137, 0.000137, 0.000137 | N, N, N, N, N | 312, None |
| adv_c240 | rpf_max | 3.16e-07 | 0.00316 | 2.63e-05, 2.63e-05, not judged, 2.63e-05, not judged | N, N, N, N, N | 6, None |
| adv_c240 | rpf_states | 9.28e-07 | 0.00928 | 0.000145, 0.000145, not judged, 0.000145, not judged | N, N, N, N, N | 347, 4 |
| adv_c240 | sdm | 4.96e-09 | 0.000496 | 8.26e-06, 8.26e-06, 8.26e-06, 8.26e-06, 8.26e-06 | N, N, N, N, N | 347, None |
| adv_c240 | shortfall | 5.12e-06 | 5.12e-05 | 6.46e-06, 6.46e-06, 6.46e-06, 6.46e-06, 6.46e-06 | N, N, N, N, N | 309, None |
| adv_c240 | violations | 1.61e-07 | 0.00161 | 2.63e-05, 2.63e-05, 1.31e-06, 2.63e-05, 1.31e-06 | N, N, N, N, N | 6, None |
| adv_c560 | E_states | 0.000153 | 0.153 | 0.00251, 0.00251, not judged, 0.0221, not judged | N, N, N, N, N | 332, 3 |
| adv_c560 | E_target | 8.32e-05 | 0.0832 | 0.000795, 0.000795, not judged, 0.00909, not judged | N, N, N, N, N | 338, None |
| adv_c560 | L_efpd | 0.0012 | 0.012 | 0.000671, 0.000671, 0.000671, 0.0112, 0.000671 | N, N, N, N, N | 309, None |
| adv_c560 | R | 3.34e-08 | 0.00334 | 8.34e-05, 8.34e-05, 8.34e-05, 0.000487, 8.34e-05 | N, N, N, N, N | 332, None |
| adv_c560 | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c560 | cv | 2.77e-05 | 0.277 | 0.000394, 0.000394, not judged, 0.00114, not judged | N, N, N, N, N | 47, None |
| adv_c560 | k_stuck | 3.17e-10 | 3.17e-05 | 1.59e-06, 1.59e-06, 1.59e-06, 1.59e-06, 1.59e-06 | N, N, N, N, N | 317, None |
| adv_c560 | keff | 1.65e-07 | 0.0165 | 0.000823, 0.000823, 0.000823, 0.0133, 0.000823 | N, N, N, N, N | 332, 7 |
| adv_c560 | keff_rod | 1.65e-07 | 0.0165 | 0.000823, 0.000823, 0.000823, 0.0133, 0.000823 | N, N, N, N, N | 332, 7 |
| adv_c560 | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c560 | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| adv_c560 | p_haling | 1.85e-07 | 0.00185 | 3.22e-05, 3.22e-05, 3.22e-05, 3.22e-05, 3.22e-05 | N, N, N, N, N | 303, None |
| adv_c560 | pbpr | 2.81e-05 | 0.281 | 0.00274, 0.00274, not judged, 0.00745, not judged | N, N, N, N, N | 47, None |
| adv_c560 | rod_x | 5.1e-06 | 0.0051 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 338, 5 |
| adv_c560 | rpf_boc | 1.52e-06 | 0.0152 | 0.000576, 0.000576, 0.000576, 0.000576, 0.000576 | N, N, N, N, N | 113, None |
| adv_c560 | rpf_max | 5.5e-05 | 0.55 | 0.00274, 0.00274, not judged, 0.00745, not judged | N, N, N, N, N | 47, None |
| adv_c560 | rpf_states | 0.000223 | 2.23 | 0.0204, 0.0204, not judged, 0.147, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 332, 3 |
| adv_c560 | sdm | 3.34e-08 | 0.00334 | 5.56e-05, 5.56e-05, 5.56e-05, 0.000324, 5.56e-05 | N, N, N, N, N | 332, None |
| adv_c560 | shortfall | 0.000195 | 0.00195 | 0.000226, 0.000226, 0.000226, 0.000226, 0.000226 | N, N, N, N, N | 338, None |
| adv_c560 | violations | 2.81e-05 | 0.281 | 0.00274, 0.00274, 2.28e-05, 0.00745, 2.28e-05 | N, N, N, N, N | 47, None |
| adv_c764 | E_states | 0.00022 | 0.22 | 0.00347, 0.00347, not judged, 0.00347, not judged | N, N, N, N, N | 309, 5 |
| adv_c764 | E_target | 0.000213 | 0.213 | 0.00233, 0.00233, not judged, 0.00233, not judged | N, N, N, N, N | 309, None |
| adv_c764 | L_efpd | 0.00104 | 0.0104 | 0.000802, 0.000802, 0.000802, 0.00151, 0.000802 | N, N, N, N, N | 162, None |
| adv_c764 | R | 4.35e-08 | 0.00435 | 0.000109, 0.000109, 0.000109, 0.000102, 0.000109 | N, N, N, N, N | 301, None |
| adv_c764 | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c764 | cv | 2.03e-05 | 0.203 | 0.000257, 0.000257, not judged, 0.00123, not judged | N, N, N, N, N | 335, None |
| adv_c764 | k_stuck | 1.28e-09 | 0.000128 | 6.39e-06, 6.39e-06, 6.39e-06, 8.08e-06, 6.39e-06 | N, N, N, N, N | 303, None |
| adv_c764 | keff | 4.75e-07 | 0.0475 | 0.00237, 0.00237, 0.00237, 0.00258, 0.00237 | N, N, N, N, N | 301, 3 |
| adv_c764 | keff_rod | 1.33e-07 | 0.0133 | 0.000665, 0.000665, 0.000665, 0.00258, 0.000665 | N, N, N, N, N | 328, 7 |
| adv_c764 | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c764 | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| adv_c764 | p_haling | 3.97e-07 | 0.00397 | 0.000121, 0.000121, 0.000121, 0.000121, 0.000121 | N, N, N, N, N | 338, None |
| adv_c764 | pbpr | 2.03e-05 | 0.203 | 0.00105, 0.00105, not judged, 0.00694, not judged | N, N, N, N, N | 335, None |
| adv_c764 | rod_x | 1.14e-05 | 0.0114 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 309, 4 |
| adv_c764 | rpf_boc | 9.61e-06 | 0.0961 | 0.00122, 0.00122, 0.00122, 0.00122, 0.00122 | N, N, N, N, N | 310, None |
| adv_c764 | rpf_max | 3.98e-05 | 0.398 | 0.00105, 0.00105, not judged, 0.00694, not judged | N, N, N, N, N | 335, None |
| adv_c764 | rpf_states | 9.01e-05 | 0.901 | 0.012, 0.012, not judged, 0.0568, not judged | N, N, N, N, N | 368, 7 |
| adv_c764 | sdm | 4.35e-08 | 0.00435 | 7.24e-05, 7.24e-05, 7.24e-05, 6.83e-05, 7.24e-05 | N, N, N, N, N | 301, None |
| adv_c764 | shortfall | 0.000551 | 0.00551 | 0.000802, 0.000802, 0.000802, 0.000802, 0.000802 | N, N, N, N, N | 355, None |
| adv_c764 | violations | 2.03e-05 | 0.203 | 0.00105, 0.00105, 7.24e-05, 0.00694, 7.24e-05 | N, N, N, N, N | 335, None |
| c240_base | E_states | 4.86e-06 | 0.00486 | 0.00021, 0.00021, not judged, 0.00021, not judged | N, N, N, N, N | 14, 4 |
| c240_base | E_target | 3.99e-06 | 0.00399 | 7.46e-05, 7.46e-05, not judged, 7.46e-05, not judged | N, N, N, N, N | 10, None |
| c240_base | L_efpd | 2.77e-05 | 0.000277 | 4.05e-05, 4.05e-05, 4.05e-05, 4.05e-05, 4.05e-05 | N, N, N, N, N | 10, None |
| c240_base | R | 9.82e-09 | 0.000982 | 2.45e-05, 2.45e-05, 2.45e-05, 2.45e-05, 2.45e-05 | N, N, N, N, N | 16, None |
| c240_base | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_base | cv | 1.04e-06 | 0.0104 | 1.55e-05, 1.55e-05, not judged, 1.55e-05, not judged | N, N, N, N, N | 16, None |
| c240_base | k_stuck | 1.32e-08 | 0.00132 | 6.58e-05, 6.58e-05, 6.58e-05, 6.58e-05, 6.58e-05 | N, N, N, N, N | 15, None |
| c240_base | keff | 1.38e-08 | 0.00138 | 6.91e-05, 6.91e-05, 6.91e-05, 6.91e-05, 6.91e-05 | N, N, N, N, N | 16, 4 |
| c240_base | keff_rod | 4.44e-08 | 0.00444 | 2.71e-05, 2.71e-05, 2.71e-05, 2.71e-05, 2.71e-05 | N, N, N, N, N | 10, 4 |
| c240_base | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_base | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_base | p_haling | 1.7e-07 | 0.0017 | 7.29e-05, 7.29e-05, 7.29e-05, 7.29e-05, 7.29e-05 | N, N, N, N, N | 12, None |
| c240_base | pbpr | 5.33e-07 | 0.00533 | 9.09e-05, 9.09e-05, not judged, 9.09e-05, not judged | N, N, N, N, N | 14, None |
| c240_base | rod_x | 2.46e-07 | 0.000246 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 10, 2 |
| c240_base | rpf_boc | 5.18e-07 | 0.00518 | 0.000147, 0.000147, 0.000147, 0.000147, 0.000147 | N, N, N, N, N | 15, None |
| c240_base | rpf_max | 1.04e-06 | 0.0104 | 9.09e-05, 9.09e-05, not judged, 9.09e-05, not judged | N, N, N, N, N | 14, None |
| c240_base | rpf_states | 2.15e-06 | 0.0215 | 0.000662, 0.000662, not judged, 0.000662, not judged | N, N, N, N, N | 10, 3 |
| c240_base | sdm | 9.41e-09 | 0.000941 | 1.57e-05, 1.57e-05, 1.57e-05, 1.57e-05, 1.57e-05 | N, N, N, N, N | 15, None |
| c240_base | shortfall | 2.77e-05 | 0.000277 | 4.05e-05, 4.05e-05, 4.05e-05, 4.05e-05, 4.05e-05 | N, N, N, N, N | 10, None |
| c240_base | violations | 9.41e-07 | 0.00941 | 9.09e-05, 9.09e-05, 1.57e-05, 9.09e-05, 1.57e-05 | N, N, N, N, N | 15, None |
| c240_fresh_given | E_states | 1.26e-06 | 0.00126 | 0.000171, 0.000171, not judged, 0.000171, not judged | N, N, N, N, N | 0, 1 |
| c240_fresh_given | E_target | 1.06e-06 | 0.00106 | 2.08e-05, 2.08e-05, not judged, 2.08e-05, not judged | N, N, N, N, N | 0, None |
| c240_fresh_given | L_efpd | 1.06e-05 | 0.000106 | 1.24e-05, 1.24e-05, 1.24e-05, 1.24e-05, 1.24e-05 | N, N, N, N, N | 0, None |
| c240_fresh_given | R | 6.88e-09 | 0.000688 | 1.72e-05, 1.72e-05, 1.72e-05, 1.72e-05, 1.72e-05 | N, N, N, N, N | 0, None |
| c240_fresh_given | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_fresh_given | cv | 1.11e-07 | 0.00111 | 1.68e-06, 1.68e-06, not judged, 1.68e-06, not judged | N, N, N, N, N | 0, None |
| c240_fresh_given | k_stuck | 8.19e-09 | 0.000819 | 4.09e-05, 4.09e-05, 4.09e-05, 4.09e-05, 4.09e-05 | N, N, N, N, N | 0, None |
| c240_fresh_given | keff | 5.6e-09 | 0.00056 | 2.8e-05, 2.8e-05, 2.8e-05, 2.8e-05, 2.8e-05 | N, N, N, N, N | 0, 0 |
| c240_fresh_given | keff_rod | 1.09e-08 | 0.00109 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, 2 |
| c240_fresh_given | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_fresh_given | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_fresh_given | p_haling | 4.92e-08 | 0.000492 | 9.12e-06, 9.12e-06, 9.12e-06, 9.12e-06, 9.12e-06 | N, N, N, N, N | 0, None |
| c240_fresh_given | pbpr | 1.98e-08 | 0.000198 | 3.14e-06, 3.14e-06, not judged, 3.14e-06, not judged | N, N, N, N, N | 0, None |
| c240_fresh_given | rod_x | 4.54e-07 | 0.000454 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 0, 0 |
| c240_fresh_given | rpf_boc | 1.12e-06 | 0.0112 | 0.00013, 0.00013, 0.00013, 0.00013, 0.00013 | N, N, N, N, N | 0, None |
| c240_fresh_given | rpf_max | 3.87e-08 | 0.000387 | 3.14e-06, 3.14e-06, not judged, 3.14e-06, not judged | N, N, N, N, N | 0, None |
| c240_fresh_given | rpf_states | 1.6e-06 | 0.016 | 0.000535, 0.000535, not judged, 0.000535, not judged | N, N, N, N, N | 0, 0 |
| c240_fresh_given | sdm | 1.31e-09 | 0.000131 | 2.19e-06, 2.19e-06, 2.19e-06, 2.19e-06, 2.19e-06 | N, N, N, N, N | 0, None |
| c240_fresh_given | shortfall | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_fresh_given | violations | 1.31e-07 | 0.00131 | 3.14e-06, 3.14e-06, 2.19e-06, 3.14e-06, 2.19e-06 | N, N, N, N, N | 0, None |
| c240_mode_sequence | E_states | 3.6e-06 | 0.0036 | 9.66e-05, 9.66e-05, not judged, 9.66e-05, not judged | N, N, N, N, N | 16, 3 |
| c240_mode_sequence | E_target | 2.92e-06 | 0.00292 | 4.6e-05, 4.6e-05, not judged, 4.6e-05, not judged | N, N, N, N, N | 1, None |
| c240_mode_sequence | L_efpd | 1.99e-05 | 0.000199 | 3.6e-05, 3.6e-05, 3.6e-05, 3.6e-05, 3.6e-05 | N, N, N, N, N | 12, None |
| c240_mode_sequence | R | 5.27e-09 | 0.000527 | 1.32e-05, 1.32e-05, 1.32e-05, 1.32e-05, 1.32e-05 | N, N, N, N, N | 17, None |
| c240_mode_sequence | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_mode_sequence | cv | 1.41e-06 | 0.0141 | 2.1e-05, 2.1e-05, not judged, 2.1e-05, not judged | N, N, N, N, N | 5, None |
| c240_mode_sequence | k_stuck | 1.32e-08 | 0.00132 | 6.58e-05, 6.58e-05, 6.58e-05, 6.58e-05, 6.58e-05 | N, N, N, N, N | 15, None |
| c240_mode_sequence | keff | 1.26e-08 | 0.00126 | 6.28e-05, 6.28e-05, 6.28e-05, 6.28e-05, 6.28e-05 | N, N, N, N, N | 4, 5 |
| c240_mode_sequence | keff_rod | 6.81e-09 | 0.000681 | 2.8e-05, 2.8e-05, 2.8e-05, 2.8e-05, 2.8e-05 | N, N, N, N, N | 0, 7 |
| c240_mode_sequence | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_mode_sequence | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_mode_sequence | p_haling | 1.7e-07 | 0.0017 | 7.29e-05, 7.29e-05, 7.29e-05, 7.29e-05, 7.29e-05 | N, N, N, N, N | 12, None |
| c240_mode_sequence | pbpr | 2.62e-07 | 0.00262 | 5.21e-05, 5.21e-05, not judged, 5.21e-05, not judged | N, N, N, N, N | 9, None |
| c240_mode_sequence | rod_x | 7.02e-07 | 0.000702 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 7, 3 |
| c240_mode_sequence | rpf_boc | 5.18e-07 | 0.00518 | 0.000147, 0.000147, 0.000147, 0.000147, 0.000147 | N, N, N, N, N | 15, None |
| c240_mode_sequence | rpf_max | 5.12e-07 | 0.00512 | 5.21e-05, 5.21e-05, not judged, 5.21e-05, not judged | N, N, N, N, N | 9, None |
| c240_mode_sequence | rpf_states | 1.3e-06 | 0.013 | 0.000287, 0.000287, not judged, 0.000287, not judged | N, N, N, N, N | 1, 5 |
| c240_mode_sequence | sdm | 1.16e-08 | 0.00116 | 1.94e-05, 1.94e-05, 1.94e-05, 1.94e-05, 1.94e-05 | N, N, N, N, N | 5, None |
| c240_mode_sequence | shortfall | 1.99e-05 | 0.000199 | 3.6e-05, 3.6e-05, 3.6e-05, 3.6e-05, 3.6e-05 | N, N, N, N, N | 12, None |
| c240_mode_sequence | violations | 1.16e-06 | 0.0116 | 5.21e-05, 5.21e-05, 1.94e-05, 5.21e-05, 1.94e-05 | N, N, N, N, N | 5, None |
| c240_pc_off | E_states | 8.15e-06 | 0.00815 | 0.00021, 0.00021, not judged, 0.00021, not judged | N, N, N, N, N | 16, 4 |
| c240_pc_off | E_target | 4.43e-06 | 0.00443 | 5.13e-05, 5.13e-05, not judged, 5.13e-05, not judged | N, N, N, N, N | 16, None |
| c240_pc_off | L_efpd | 3.33e-05 | 0.000333 | 4.7e-05, 4.7e-05, 4.7e-05, 4.7e-05, 4.7e-05 | N, N, N, N, N | 11, None |
| c240_pc_off | R | 6.53e-09 | 0.000653 | 1.63e-05, 1.63e-05, 1.63e-05, 1.63e-05, 1.63e-05 | N, N, N, N, N | 5, None |
| c240_pc_off | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_pc_off | cv | 1.32e-06 | 0.0132 | 1.96e-05, 1.96e-05, not judged, 1.96e-05, not judged | N, N, N, N, N | 5, None |
| c240_pc_off | k_stuck | 1.32e-08 | 0.00132 | 6.58e-05, 6.58e-05, 6.58e-05, 6.58e-05, 6.58e-05 | N, N, N, N, N | 15, None |
| c240_pc_off | keff | 1.49e-08 | 0.00149 | 7.45e-05, 7.45e-05, 7.45e-05, 7.45e-05, 7.45e-05 | N, N, N, N, N | 16, 4 |
| c240_pc_off | keff_rod | 1.79e-08 | 0.00179 | 5.79e-05, 5.79e-05, 5.79e-05, 5.79e-05, 5.79e-05 | N, N, N, N, N | 18, 0 |
| c240_pc_off | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_pc_off | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_pc_off | p_haling | 1.7e-07 | 0.0017 | 7.29e-05, 7.29e-05, 7.29e-05, 7.29e-05, 7.29e-05 | N, N, N, N, N | 12, None |
| c240_pc_off | pbpr | 4.69e-07 | 0.00469 | 7.89e-05, 7.89e-05, not judged, 7.89e-05, not judged | N, N, N, N, N | 14, None |
| c240_pc_off | rod_x | 2.3e-07 | 0.00023 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 12, 1 |
| c240_pc_off | rpf_boc | 5.18e-07 | 0.00518 | 0.000147, 0.000147, 0.000147, 0.000147, 0.000147 | N, N, N, N, N | 15, None |
| c240_pc_off | rpf_max | 9.18e-07 | 0.00918 | 7.89e-05, 7.89e-05, not judged, 7.89e-05, not judged | N, N, N, N, N | 14, None |
| c240_pc_off | rpf_states | 2e-06 | 0.02 | 0.000319, 0.000319, not judged, 0.000319, not judged | N, N, N, N, N | 16, 1 |
| c240_pc_off | sdm | 1.37e-08 | 0.00137 | 2.28e-05, 2.28e-05, 2.28e-05, 2.28e-05, 2.28e-05 | N, N, N, N, N | 5, None |
| c240_pc_off | shortfall | 3.33e-05 | 0.000333 | 4.7e-05, 4.7e-05, 4.7e-05, 4.7e-05, 4.7e-05 | N, N, N, N, N | 11, None |
| c240_pc_off | violations | 1.37e-06 | 0.0137 | 7.89e-05, 7.89e-05, 2.28e-05, 7.89e-05, 2.28e-05 | N, N, N, N, N | 5, None |
| c240_rank_kinf | E_states | 3.15e-06 | 0.00315 | 0.000105, 0.000105, not judged, 0.000105, not judged | N, N, N, N, N | 10, 3 |
| c240_rank_kinf | E_target | 1.79e-06 | 0.00179 | 2.51e-05, 2.51e-05, not judged, 2.51e-05, not judged | N, N, N, N, N | 10, None |
| c240_rank_kinf | L_efpd | 1.63e-05 | 0.000163 | 1.25e-05, 1.25e-05, 1.25e-05, 1.25e-05, 1.25e-05 | N, N, N, N, N | 10, None |
| c240_rank_kinf | R | 1.9e-08 | 0.0019 | 4.75e-05, 4.75e-05, 4.75e-05, 4.75e-05, 4.75e-05 | N, N, N, N, N | 12, None |
| c240_rank_kinf | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_kinf | cv | 1.58e-06 | 0.0158 | 2.34e-05, 2.34e-05, not judged, 2.34e-05, not judged | N, N, N, N, N | 5, None |
| c240_rank_kinf | k_stuck | 1.32e-08 | 0.00132 | 6.58e-05, 6.58e-05, 6.58e-05, 6.58e-05, 6.58e-05 | N, N, N, N, N | 15, None |
| c240_rank_kinf | keff | 1.72e-08 | 0.00172 | 8.61e-05, 8.61e-05, 8.61e-05, 8.61e-05, 8.61e-05 | N, N, N, N, N | 12, 2 |
| c240_rank_kinf | keff_rod | 2.01e-08 | 0.00201 | 8.83e-06, 8.83e-06, 8.83e-06, 8.83e-06, 8.83e-06 | N, N, N, N, N | 10, 1 |
| c240_rank_kinf | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_kinf | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_rank_kinf | pbpr | 3.25e-07 | 0.00325 | 4.65e-05, 4.65e-05, not judged, 4.65e-05, not judged | N, N, N, N, N | 5, None |
| c240_rank_kinf | rod_x | 2.7e-08 | 2.7e-05 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 10, 1 |
| c240_rank_kinf | rpf_boc | 5.4e-07 | 0.0054 | 0.000148, 0.000148, 0.000148, 0.000148, 0.000148 | N, N, N, N, N | 15, None |
| c240_rank_kinf | rpf_max | 6.36e-07 | 0.00636 | 4.65e-05, 4.65e-05, not judged, 4.65e-05, not judged | N, N, N, N, N | 5, None |
| c240_rank_kinf | rpf_states | 8.31e-07 | 0.00831 | 0.000166, 0.000166, not judged, 0.000166, not judged | N, N, N, N, N | 10, 1 |
| c240_rank_kinf | sdm | 1.96e-08 | 0.00196 | 3.27e-05, 3.27e-05, 3.27e-05, 3.27e-05, 3.27e-05 | N, N, N, N, N | 12, None |
| c240_rank_kinf | shortfall | 1.63e-05 | 0.000163 | 1.25e-05, 1.25e-05, 1.25e-05, 1.25e-05, 1.25e-05 | N, N, N, N, N | 10, None |
| c240_rank_kinf | violations | 1.26e-06 | 0.0126 | 4.65e-05, 4.65e-05, 2.1e-05, 4.65e-05, 2.1e-05 | N, N, N, N, N | 5, None |
| c240_rank_power | E_states | 3.28e-06 | 0.00328 | 9.38e-05, 9.38e-05, not judged, 9.38e-05, not judged | N, N, N, N, N | 16, 3 |
| c240_rank_power | E_target | 1.51e-06 | 0.00151 | 1.6e-05, 1.6e-05, not judged, 1.6e-05, not judged | N, N, N, N, N | 10, None |
| c240_rank_power | L_efpd | 3.87e-05 | 0.000387 | 5.34e-05, 5.34e-05, 5.34e-05, 5.34e-05, 5.34e-05 | N, N, N, N, N | 7, None |
| c240_rank_power | R | 7.91e-09 | 0.000791 | 1.98e-05, 1.98e-05, 1.98e-05, 1.98e-05, 1.98e-05 | N, N, N, N, N | 16, None |
| c240_rank_power | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_power | cv | 1.15e-06 | 0.0115 | 1.69e-05, 1.69e-05, not judged, 1.69e-05, not judged | N, N, N, N, N | 7, None |
| c240_rank_power | k_stuck | 1.32e-08 | 0.00132 | 6.58e-05, 6.58e-05, 6.58e-05, 6.58e-05, 6.58e-05 | N, N, N, N, N | 15, None |
| c240_rank_power | keff | 1.08e-08 | 0.00108 | 5.39e-05, 5.39e-05, 5.39e-05, 5.39e-05, 5.39e-05 | N, N, N, N, N | 7, 5 |
| c240_rank_power | keff_rod | 2.48e-08 | 0.00248 | 1.59e-05, 1.59e-05, 1.59e-05, 1.59e-05, 1.59e-05 | N, N, N, N, N | 8, 1 |
| c240_rank_power | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_power | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_rank_power | pbpr | 1.15e-06 | 0.0115 | 0.000141, 0.000141, not judged, 0.000141, not judged | N, N, N, N, N | 7, None |
| c240_rank_power | rod_x | 2.88e-07 | 0.000288 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 7, 3 |
| c240_rank_power | rpf_boc | 5.4e-07 | 0.0054 | 0.000148, 0.000148, 0.000148, 0.000148, 0.000148 | N, N, N, N, N | 15, None |
| c240_rank_power | rpf_max | 2.25e-06 | 0.0225 | 0.000141, 0.000141, not judged, 0.000141, not judged | N, N, N, N, N | 7, None |
| c240_rank_power | rpf_states | 2.53e-06 | 0.0253 | 0.00038, 0.00038, not judged, 0.00038, not judged | N, N, N, N, N | 7, 4 |
| c240_rank_power | sdm | 1.01e-08 | 0.00101 | 1.69e-05, 1.69e-05, 1.69e-05, 1.69e-05, 1.69e-05 | N, N, N, N, N | 5, None |
| c240_rank_power | shortfall | 3.87e-05 | 0.000387 | 5.34e-05, 5.34e-05, 5.34e-05, 5.34e-05, 5.34e-05 | N, N, N, N, N | 7, None |
| c240_rank_power | violations | 1.15e-06 | 0.0115 | 0.000141, 0.000141, 1.67e-05, 0.000141, 1.67e-05 | N, N, N, N, N | 7, None |
| c240_rods_off | E_states | 4.44e-06 | 0.00444 | 0.000147, 0.000147, not judged, 0.000147, not judged | N, N, N, N, N | 7, 4 |
| c240_rods_off | E_target | 2.3e-06 | 0.0023 | 4.4e-05, 4.4e-05, not judged, 4.4e-05, not judged | N, N, N, N, N | 17, None |
| c240_rods_off | L_efpd | 1.39e-05 | 0.000139 | 1.72e-05, 1.72e-05, 1.72e-05, 1.72e-05, 1.72e-05 | N, N, N, N, N | 5, None |
| c240_rods_off | R | 7.02e-09 | 0.000702 | 1.76e-05, 1.76e-05, 1.76e-05, 1.76e-05, 1.76e-05 | N, N, N, N, N | 11, None |
| c240_rods_off | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rods_off | cv | 1.42e-06 | 0.0142 | 2.12e-05, 2.12e-05, not judged, 2.12e-05, not judged | N, N, N, N, N | 18, None |
| c240_rods_off | k_stuck | 1.32e-08 | 0.00132 | 6.58e-05, 6.58e-05, 6.58e-05, 6.58e-05, 6.58e-05 | N, N, N, N, N | 15, None |
| c240_rods_off | keff | 7.78e-09 | 0.000778 | 3.89e-05, 3.89e-05, 3.89e-05, 3.89e-05, 3.89e-05 | N, N, N, N, N | 18, 7 |
| c240_rods_off | keff_rod | 7.78e-09 | 0.000778 | 3.89e-05, 3.89e-05, 3.89e-05, 3.89e-05, 3.89e-05 | N, N, N, N, N | 18, 7 |
| c240_rods_off | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rods_off | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_rods_off | p_haling | 1.7e-07 | 0.0017 | 7.29e-05, 7.29e-05, 7.29e-05, 7.29e-05, 7.29e-05 | N, N, N, N, N | 12, None |
| c240_rods_off | pbpr | 1.42e-06 | 0.0142 | 0.000198, 0.000198, not judged, 0.000198, not judged | N, N, N, N, N | 18, None |
| c240_rods_off | rod_x | 0 | 0 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 0, 0 |
| c240_rods_off | rpf_boc | 5.18e-07 | 0.00518 | 0.000147, 0.000147, 0.000147, 0.000147, 0.000147 | N, N, N, N, N | 15, None |
| c240_rods_off | rpf_max | 2.79e-06 | 0.0279 | 0.000198, 0.000198, not judged, 0.000198, not judged | N, N, N, N, N | 18, None |
| c240_rods_off | rpf_states | 2.9e-06 | 0.029 | 0.000309, 0.000309, not judged, 0.000309, not judged | N, N, N, N, N | 18, 7 |
| c240_rods_off | sdm | 1.03e-08 | 0.00103 | 1.72e-05, 1.72e-05, 1.72e-05, 1.72e-05, 1.72e-05 | N, N, N, N, N | 15, None |
| c240_rods_off | shortfall | 1.39e-05 | 0.000139 | 1.72e-05, 1.72e-05, 1.72e-05, 1.72e-05, 1.72e-05 | N, N, N, N, N | 5, None |
| c240_rods_off | violations | 1.42e-06 | 0.0142 | 0.000198, 0.000198, 1.72e-05, 0.000198, 1.72e-05 | N, N, N, N, N | 18, None |
| c240_solve_core | flux_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_solve_core | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_solve_core | power_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | E_states | 8.3e-06 | 0.0083 | 0.00034, 0.00034, not judged, 0.00034, not judged | N, N, N, N, N | 2, 2 |
| c560_base | E_target | 3.67e-06 | 0.00367 | 6.48e-05, 6.48e-05, not judged, 6.48e-05, not judged | N, N, N, N, N | 1, None |
| c560_base | L_efpd | 4.33e-05 | 0.000433 | 6.91e-05, 6.91e-05, 6.91e-05, 6.91e-05, 6.91e-05 | N, N, N, N, N | 7, None |
| c560_base | R | 1.3e-08 | 0.0013 | 3.24e-05, 3.24e-05, 3.24e-05, 3.24e-05, 3.24e-05 | N, N, N, N, N | 1, None |
| c560_base | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | cv | 2.27e-06 | 0.0227 | 3.09e-05, 3.09e-05, not judged, 3.09e-05, not judged | N, N, N, N, N | 6, None |
| c560_base | k_stuck | 8.47e-09 | 0.000847 | 4.23e-05, 4.23e-05, 4.23e-05, 4.23e-05, 4.23e-05 | N, N, N, N, N | 10, None |
| c560_base | keff | 2.51e-08 | 0.00251 | 0.000126, 0.000126, 0.000126, 0.000126, 0.000126 | N, N, N, N, N | 4, 7 |
| c560_base | keff_rod | 7.26e-08 | 0.00726 | 0.000126, 0.000126, 0.000126, 0.000126, 0.000126 | N, N, N, N, N | 6, 1 |
| c560_base | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c560_base | p_haling | 1.91e-07 | 0.00191 | 5.39e-05, 5.39e-05, 5.39e-05, 5.39e-05, 5.39e-05 | N, N, N, N, N | 3, None |
| c560_base | pbpr | 1.18e-06 | 0.0118 | 0.000115, 0.000115, not judged, 0.000115, not judged | N, N, N, N, N | 2, None |
| c560_base | rod_x | 3.47e-07 | 0.000347 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 6, 0 |
| c560_base | rpf_boc | 1.95e-06 | 0.0195 | 0.000715, 0.000715, 0.000715, 0.000715, 0.000715 | N, N, N, N, N | 9, None |
| c560_base | rpf_max | 2.31e-06 | 0.0231 | 0.000115, 0.000115, not judged, 0.000115, not judged | N, N, N, N, N | 2, None |
| c560_base | rpf_states | 4.84e-06 | 0.0484 | 0.00106, 0.00106, not judged, 0.00106, not judged | N, N, N, N, N | 2, 1 |
| c560_base | sdm | 1.17e-08 | 0.00117 | 1.95e-05, 1.95e-05, 1.95e-05, 1.95e-05, 1.95e-05 | N, N, N, N, N | 6, None |
| c560_base | shortfall | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | violations | 1.18e-06 | 0.0118 | 0.000115, 0.000115, 1.95e-05, 0.000115, 1.95e-05 | N, N, N, N, N | 2, None |
| c560_solve_core | flux_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_solve_core | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_solve_core | power_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_base | E_states | 1.63e-05 | 0.0163 | 0.000584, 0.000584, not judged, 0.000584, not judged | N, N, N, N, N | 5, 2 |
| c764_base | E_target | 5.93e-06 | 0.00593 | 7.6e-05, 7.6e-05, not judged, 7.6e-05, not judged | N, N, N, N, N | 5, None |
| c764_base | L_efpd | 7.09e-05 | 0.000709 | 7.82e-05, 7.82e-05, 7.82e-05, 7.82e-05, 7.82e-05 | N, N, N, N, N | 7, None |
| c764_base | R | 1.01e-08 | 0.00101 | 2.52e-05, 2.52e-05, 2.52e-05, 2.52e-05, 2.52e-05 | N, N, N, N, N | 10, None |
| c764_base | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_base | cv | 4.31e-06 | 0.0431 | 6.02e-05, 6.02e-05, not judged, 6.02e-05, not judged | N, N, N, N, N | 5, None |
| c764_base | k_stuck | 4e-09 | 0.0004 | 2e-05, 2e-05, 2e-05, 2e-05, 2e-05 | N, N, N, N, N | 6, None |
| c764_base | keff | 1.7e-08 | 0.0017 | 8.51e-05, 8.51e-05, 8.51e-05, 8.51e-05, 8.51e-05 | N, N, N, N, N | 6, 6 |
| c764_base | keff_rod | 3.5e-08 | 0.0035 | 4.84e-05, 4.84e-05, 4.84e-05, 4.84e-05, 4.84e-05 | N, N, N, N, N | 3, 1 |
| c764_base | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_base | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c764_base | p_haling | 5.36e-07 | 0.00536 | 0.000283, 0.000283, 0.000283, 0.000283, 0.000283 | N, N, N, N, N | 6, None |
| c764_base | pbpr | 4.31e-06 | 0.0431 | 0.000373, 0.000373, not judged, 0.000373, not judged | N, N, N, N, N | 5, None |
| c764_base | rod_x | 3.93e-07 | 0.000393 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 10, 3 |
| c764_base | rpf_boc | 1.65e-06 | 0.0165 | 0.000528, 0.000528, 0.000528, 0.000528, 0.000528 | N, N, N, N, N | 1, None |
| c764_base | rpf_max | 8.43e-06 | 0.0843 | 0.000373, 0.000373, not judged, 0.000373, not judged | N, N, N, N, N | 5, None |
| c764_base | rpf_states | 1.17e-05 | 0.117 | 0.00163, 0.00163, not judged, 0.00163, not judged | N, N, N, N, N | 5, 2 |
| c764_base | sdm | 1.2e-08 | 0.0012 | 2.01e-05, 2.01e-05, 2.01e-05, 2.01e-05, 2.01e-05 | N, N, N, N, N | 10, None |
| c764_base | shortfall | 1.71e-05 | 0.000171 | 3.63e-05, 3.63e-05, 3.63e-05, 3.63e-05, 3.63e-05 | N, N, N, N, N | 10, None |
| c764_base | violations | 4.31e-06 | 0.0431 | 0.000373, 0.000373, 2.01e-05, 0.000373, 2.01e-05 | N, N, N, N, N | 5, None |
| c764_solve_core | flux_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_solve_core | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_solve_core | power_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| problem_BWR-cost | c | 2.77e-05 | 0.000277 | 0, 0, 0, 0, 0 | N, N, N, N, N | 10, None |
| problem_BWR-cost | cv | 1.04e-06 | 0.0104 | 0, 0, 0, 0, 0 | N, N, N, N, N | 16, None |
| problem_BWR-cost | s | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| problem_BWR-margin | c | 2.77e-05 | 0.000277 | 0, 0, 0, 0, 0 | N, N, N, N, N | 10, None |
| problem_BWR-margin | cv | 1.04e-06 | 0.0104 | 0, 0, 0, 0, 0 | N, N, N, N, N | 16, None |
| problem_BWR-margin | s | 5.33e-07 | 0.00533 | 0, 0, 0, 0, 0 | N, N, N, N, N | 14, None |

## Conditions for both classes

- Cap hits: none; not observable: none; source: {'adv_c240': "seam flags (_last_solve_info['capped'], F-0195)", 'adv_c560': "seam flags (_last_solve_info['capped'], F-0195)", 'adv_c764': "seam flags (_last_solve_info['capped'], F-0195)", 'c240_base': "seam flags (_last_solve_info['capped'], F-0195)", 'c240_fresh_given': "seam flags (_last_solve_info['capped'], F-0195)", 'c240_mode_sequence': "seam flags (_last_solve_info['capped'], F-0195)", 'c240_pc_off': "seam flags (_last_solve_info['capped'], F-0195)", 'c240_rank_kinf': "seam flags (_last_solve_info['capped'], F-0195)", 'c240_rank_power': "seam flags (_last_solve_info['capped'], F-0195)", 'c240_rods_off': "seam flags (_last_solve_info['capped'], F-0195)", 'c560_base': "seam flags (_last_solve_info['capped'], F-0195)", 'c764_base': "seam flags (_last_solve_info['capped'], F-0195)"}
- Searches unconverged where the replaced version converged: none
- Counts and costs identical: True

## Rank agreement (7.5, 7.7)

| Case | Problem | n | Kendall tau | top-10% overlap | flag |
|---|---|---|---|---|---|
| adv_c240 | BWR-cost | 370 | 1.0000 | 1.00 | False |
| adv_c240 | BWR-margin | 370 | 1.0000 | 1.00 | False |
| adv_c560 | BWR-cost | 370 | 1.0000 | 1.00 | False |
| adv_c560 | BWR-margin | 370 | 1.0000 | 1.00 | False |
| adv_c764 | BWR-cost | 370 | 1.0000 | 1.00 | False |
| adv_c764 | BWR-margin | 370 | 1.0000 | 1.00 | False |
| c240_base | BWR-cost | 21 | 1.0000 | 1.00 | False |
| c240_base | BWR-margin | 21 | 1.0000 | 1.00 | False |
| c240_mode_sequence | BWR-cost | 21 | 1.0000 | 1.00 | False |
| c240_mode_sequence | BWR-margin | 21 | 1.0000 | 1.00 | False |
| c240_pc_off | BWR-cost | 21 | 1.0000 | 1.00 | False |
| c240_pc_off | BWR-margin | 21 | 1.0000 | 1.00 | False |
| c240_rank_kinf | BWR-cost | 21 | 1.0000 | 1.00 | False |
| c240_rank_kinf | BWR-margin | 21 | 1.0000 | 1.00 | False |
| c240_rank_power | BWR-cost | 21 | 1.0000 | 1.00 | False |
| c240_rank_power | BWR-margin | 21 | 1.0000 | 1.00 | False |
| c240_rods_off | BWR-cost | 21 | 1.0000 | 1.00 | False |
| c240_rods_off | BWR-margin | 21 | 1.0000 | 1.00 | False |
| c560_base | BWR-cost | 11 | 1.0000 | 1.00 | False |
| c560_base | BWR-margin | 11 | 1.0000 | 1.00 | False |
| c764_base | BWR-cost | 11 | 1.0000 | 1.00 | False |
| c764_base | BWR-margin | 11 | 1.0000 | 1.00 | False |

## Notes

- 7.5 v6.1: the class S limits are confirmed; Decision 3 was withdrawn (D-0011). A class S verdict is final only when all five modes give it; otherwise the method is not adopted until Pete chooses the rule.
- Not checked here: CALC-012 rule R2, the existing tests, determinism.
- The V-13 result is reported apart and never changes the class verdict.
