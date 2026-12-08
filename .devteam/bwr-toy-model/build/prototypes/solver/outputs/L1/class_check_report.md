# Class check report

- Replaced version: `/home/user/ga/.devteam/bwr-toy-model/build/prototypes/v0` (commit 2de313f9fd1ecc6d00c83d6e9f746afc47066b52, MODEL_VERSION None)
- Candidate: `/home/user/ga/.devteam/bwr-toy-model/build/prototypes/solver/L1` (commit 2de313f9fd1ecc6d00c83d6e9f746afc47066b52, MODEL_VERSION None, float32: False)
- **Final verdict (7.5 v6.1, all five modes): N**
- Headline: N

## Verdict under each mode of the rodded-output rule (SPEC-TECH-001 v6.1 7.5)

| Mode | Verdict |
|---|---|
| A: rodded outputs from the fixed-rod rerun at the replaced version's positions where the step pattern differs; every other output as produced; all judged | N |
| B: every output as produced; all judged (strict 0.5% on every bundle power) | N |
| C: every output as produced; rodded outputs reported, not judged (ARO and Haling powers judged) | N |
| A2: every output from the fixed-rod rerun where the step pattern differs from the reference's; reference = the replaced version, or the converged reference on a sensitive loading; all judged | N |
| C2: every output from the fixed-rod rerun at the replaced version's positions where the step pattern differs; no sensitive-loading rule; judged as C | N |

Class N: True. Not admissible because: nothing. Incomplete: no.

## Loadings whose search step pattern differs (mode A list)

None.

## Rerun floor (device check), beside every mode that uses a fixed-rod rerun (7.5)

No mode judged any value from a rerun (no step pattern differs), so there is no floor to report.

## Sensitive loadings against the converged reference (mode A2)

Definition: sensitive: smooth gain (uniform +/-delta k-eff shift on every solve of the replaced version, signs that do not flip the loading's step pattern) above threshold class S limits per pcm in rpf_states (0.5% each) or ARO keff (20 pcm each); both signs flipping counts as sensitive (delta 1e-07, threshold 2.0 limits per pcm).

| Case | Loading | Label | gain (limits/pcm) | candidate vs reference (worst ratio, key) | pattern differs from reference | replaced vs reference (worst ratio, key) | replaced: keff (pcm), rpf_states (rel.), L_efpd (EFPD) |
|---|---|---|---|---|---|---|---|
| adv_c560 | 331 | search:hot_rod[1] | 3.78356487703203 | 0.142, rpf_states | False | 0.142, rpf_states | 0.256, 0.000711, 0.00405 (as produced) |
| adv_c560 | 332 | search:hot_rod[2] | 8.824217698624679 | 0.0909, rpf_states | False | 0.0935, rpf_states | 0.0706, 0.000467, 0.00118 (as produced) |
| adv_c764 | 191 | random[191] | 2.063301771638525 | 0.0107, rpf_states | False | 0.0107, rpf_states | 0.0284, 5.33e-05, 0.000272 (as produced) |
| adv_c764 | 290 | random[290] | 10.664182803262795 | 0.000888, rpf_states | False | 0.000537, rpf_states | 0.000614, 2.69e-06, 1.3e-05 (as produced) |
| adv_c764 | 301 | decoupled:centre+diag:all-fresh | 2.965034252309748 | 0.00466, rpf_states | False | 0.00376, rpf_states | 0.0468, 1.88e-05, 0.000343 (as produced) |
| adv_c764 | 333 | search:hot_rod[3] | 9.834774816364309 | 0.0138, rpf_states | False | 0.00218, rpf_states | 0.000344, 1.09e-05, 0 (as produced) |
| adv_c764 | 334 | search:hot_rod[4] | 2.300953088613526 | 0.001, rpf_states | False | 0.00064, rpf_states | 0.000478, 3.2e-06, 7.31e-06 (as produced) |
| adv_c764 | 335 | search:hot_rod[5] | 17.759975853269 | 0.00855, rpf_states | False | 0.00547, rpf_states | 0.0108, 2.73e-05, 0.000119 (as produced) |
| adv_c764 | 336 | search:hot_rod[6] | 40.401889360844976 | 0.000523, rpf_states | False | 0.000599, rpf_states | 0.000806, 3e-06, 7.39e-06 (as produced) |
| adv_c764 | 337 | search:hot_rod[7] | 2.89731903128038 | 0.00319, rpf_states | False | 0.00343, rpf_states | 0.00437, 1.71e-05, 0.000132 (as produced) |
| adv_c764 | 342 | search:hot_rod[12] | 3.6190547943348985 | 0.00408, rpf_states | False | 0.000677, rpf_states | 0.000364, 3.39e-06, 2.91e-06 (as produced) |
| adv_c764 | 344 | search:hot_rod[14] | 5.537600771573514 | 0.000697, rpf_states | False | 0.00174, rpf_states | 0.000845, 8.68e-06, 3.88e-05 (as produced) |
| adv_c764 | 353 | search:cold[3] | 5.580913332153212 | 0.00356, rpf_states | False | 0.00353, rpf_states | 0.00421, 1.76e-05, 0.00015 (as produced) |
| adv_c764 | 364 | search:cold[14] | 5.667490935051193 | 0.0357, rpf_states | False | 0.0358, rpf_states | 0.0549, 0.000179, 0.00111 (as produced) |
| adv_c764 | 368 | search:cold[18] | 9.561260931043353 | 0.0677, rpf_states | False | 0.064, rpf_states | 0.00426, 0.00032, 7.41e-05 (as produced) |

## Loadings outside class S, per mode

- A: none
- B: none
- C: none
- A2: none
- C2: none

## Worst output per case and key

| Case | Key | max abs diff | /N ceiling | /S limit (A, B, C, A2, C2) | class (A, B, C, A2, C2) | worst loading, state |
|---|---|---|---|---|---|---|
| adv_c240 | E_states | 1.41e-07 | 0.000141 | 1.58e-05, 1.58e-05, not judged, 1.58e-05, not judged | N, N, N, N, N | 319, 1 |
| adv_c240 | E_target | 9.12e-08 | 9.12e-05 | 1.35e-06, 1.35e-06, not judged, 1.35e-06, not judged | N, N, N, N, N | 319, None |
| adv_c240 | L_efpd | 7.65e-07 | 7.65e-06 | 7.22e-07, 7.22e-07, 7.22e-07, 7.22e-07, 7.22e-07 | N, N, N, N, N | 319, None |
| adv_c240 | R | 4.16e-10 | 4.16e-05 | 1.04e-06, 1.04e-06, 1.04e-06, 1.04e-06, 1.04e-06 | N, N, N, N, N | 313, None |
| adv_c240 | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c240 | cv | 2.15e-08 | 0.000215 | 3.29e-07, 3.29e-07, not judged, 3.29e-07, not judged | N, N, N, N, N | 315, None |
| adv_c240 | k_stuck | 3.15e-10 | 3.15e-05 | 1.58e-06, 1.58e-06, 1.58e-06, 1.58e-06, 1.58e-06 | N, N, N, N, N | 354, None |
| adv_c240 | keff | 8.78e-10 | 8.78e-05 | 4.39e-06, 4.39e-06, 4.39e-06, 4.39e-06, 4.39e-06 | N, N, N, N, N | 312, 0 |
| adv_c240 | keff_rod | 8.83e-10 | 8.83e-05 | 5.88e-07, 5.88e-07, 5.88e-07, 5.88e-07, 5.88e-07 | N, N, N, N, N | 311, 1 |
| adv_c240 | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c240 | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| adv_c240 | p_haling | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c240 | pbpr | 2.15e-08 | 0.000215 | 4e-06, 4e-06, not judged, 4e-06, not judged | N, N, N, N, N | 315, None |
| adv_c240 | rod_x | 4.32e-08 | 4.32e-05 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 313, 0 |
| adv_c240 | rpf_boc | 1.35e-06 | 0.0135 | 0.000149, 0.000149, 0.000149, 0.000149, 0.000149 | N, N, N, N, N | 312, None |
| adv_c240 | rpf_max | 4.21e-08 | 0.000421 | 4e-06, 4e-06, not judged, 4e-06, not judged | N, N, N, N, N | 315, None |
| adv_c240 | rpf_states | 1.09e-07 | 0.00109 | 3.04e-05, 3.04e-05, not judged, 3.04e-05, not judged | N, N, N, N, N | 319, 0 |
| adv_c240 | sdm | 4.19e-10 | 4.19e-05 | 6.98e-07, 6.98e-07, 6.98e-07, 6.98e-07, 6.98e-07 | N, N, N, N, N | 313, None |
| adv_c240 | shortfall | 7.65e-07 | 7.65e-06 | 7.22e-07, 7.22e-07, 7.22e-07, 7.22e-07, 7.22e-07 | N, N, N, N, N | 319, None |
| adv_c240 | violations | 2.15e-08 | 0.000215 | 4e-06, 4e-06, 1.3e-12, 4e-06, 1.3e-12 | N, N, N, N, N | 315, None |
| adv_c560 | E_states | 1.94e-05 | 0.0194 | 0.000314, 0.000314, not judged, 0.0212, not judged | N, N, N, N, N | 332, 3 |
| adv_c560 | E_target | 7.45e-06 | 0.00745 | 5.71e-05, 5.71e-05, not judged, 0.00877, not judged | N, N, N, N, N | 332, None |
| adv_c560 | L_efpd | 3.44e-05 | 0.000344 | 8.51e-05, 8.51e-05, 8.51e-05, 0.0108, 8.51e-05 | N, N, N, N, N | 332, None |
| adv_c560 | R | 4.36e-09 | 0.000436 | 1.09e-05, 1.09e-05, 1.09e-05, 0.000478, 1.09e-05 | N, N, N, N, N | 167, None |
| adv_c560 | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c560 | cv | 1.32e-06 | 0.0132 | 1.82e-05, 1.82e-05, not judged, 0.0011, not judged | N, N, N, N, N | 332, None |
| adv_c560 | k_stuck | 4.63e-10 | 4.63e-05 | 2.31e-06, 2.31e-06, 2.31e-06, 2.31e-06, 2.31e-06 | N, N, N, N, N | 317, None |
| adv_c560 | keff | 2.06e-08 | 0.00206 | 0.000103, 0.000103, 0.000103, 0.0128, 0.000103 | N, N, N, N, N | 332, 7 |
| adv_c560 | keff_rod | 2.06e-08 | 0.00206 | 0.000103, 0.000103, 0.000103, 0.0128, 0.000103 | N, N, N, N, N | 332, 7 |
| adv_c560 | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c560 | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| adv_c560 | p_haling | 0 | 0 | 0, 0, 0, 5.7e-08, 0 | N, N, N, N, N | 0, None |
| adv_c560 | pbpr | 1.32e-06 | 0.0132 | 0.000105, 0.000105, not judged, 0.00717, not judged | N, N, N, N, N | 332, None |
| adv_c560 | rod_x | 3.29e-07 | 0.000329 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 332, 4 |
| adv_c560 | rpf_boc | 5.45e-07 | 0.00545 | 0.00031, 0.00031, 0.00031, 0.00031, 0.00031 | N, N, N, N, N | 330, None |
| adv_c560 | rpf_max | 2.59e-06 | 0.0259 | 0.000105, 0.000105, not judged, 0.00717, not judged | N, N, N, N, N | 332, None |
| adv_c560 | rpf_states | 2.79e-05 | 0.279 | 0.00255, 0.00255, not judged, 0.142, not judged | N, N, N, N, N | 332, 3 |
| adv_c560 | sdm | 4.36e-09 | 0.000436 | 7.26e-06, 7.26e-06, 7.26e-06, 0.000318, 7.26e-06 | N, N, N, N, N | 167, None |
| adv_c560 | shortfall | 4.3e-06 | 4.3e-05 | 1.16e-05, 1.16e-05, 1.16e-05, 1.16e-05, 1.16e-05 | N, N, N, N, N | 305, None |
| adv_c560 | violations | 1.32e-06 | 0.0132 | 0.000105, 0.000105, 7.24e-06, 0.00717, 7.24e-06 | N, N, N, N, N | 332, None |
| adv_c764 | E_states | 8.92e-05 | 0.0892 | 0.00139, 0.00139, not judged, 0.00368, not judged | N, N, N, N, N | 333, 2 |
| adv_c764 | E_target | 4e-05 | 0.04 | 0.000773, 0.000773, not judged, 0.00187, not judged | N, N, N, N, N | 355, None |
| adv_c764 | L_efpd | 0.000334 | 0.00334 | 0.000267, 0.000267, 0.000267, 0.0016, 0.000267 | N, N, N, N, N | 346, None |
| adv_c764 | R | 1.65e-08 | 0.00165 | 4.12e-05, 4.12e-05, 4.12e-05, 0.000148, 4.12e-05 | N, N, N, N, N | 301, None |
| adv_c764 | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c764 | cv | 2.38e-05 | 0.238 | 0.0003, 0.0003, not judged, 0.00131, not judged | N, N, N, N, N | 335, None |
| adv_c764 | k_stuck | 2.21e-09 | 0.000221 | 1.1e-05, 1.1e-05, 1.1e-05, 2.35e-06, 1.1e-05 | N, N, N, N, N | 353, None |
| adv_c764 | keff | 1.09e-07 | 0.0109 | 0.000546, 0.000546, 0.000546, 0.00289, 0.000546 | N, N, N, N, N | 301, 3 |
| adv_c764 | keff_rod | 6.21e-08 | 0.00621 | 0.000297, 0.000297, 0.000297, 0.00274, 0.000297 | N, N, N, N, N | 335, 6 |
| adv_c764 | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c764 | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| adv_c764 | p_haling | 0 | 0 | 0, 0, 0, 1.4e-07, 0 | N, N, N, N, N | 0, None |
| adv_c764 | pbpr | 2.38e-05 | 0.238 | 0.00123, 0.00123, not judged, 0.00737, not judged | N, N, N, N, N | 335, None |
| adv_c764 | rod_x | 1.75e-06 | 0.00175 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 355, 6 |
| adv_c764 | rpf_boc | 1.98e-06 | 0.0198 | 0.00136, 0.00136, 0.00136, 0.00136, 0.00136 | N, N, N, N, N | 248, None |
| adv_c764 | rpf_max | 4.66e-05 | 0.466 | 0.00123, 0.00123, not judged, 0.00737, not judged | N, N, N, N, N | 335, None |
| adv_c764 | rpf_states | 5.59e-05 | 0.559 | 0.0116, 0.0116, not judged, 0.0677, not judged | N, N, N, N, N | 346, 2 |
| adv_c764 | sdm | 1.65e-08 | 0.00165 | 2.75e-05, 2.75e-05, 2.75e-05, 9.89e-05, 2.75e-05 | N, N, N, N, N | 301, None |
| adv_c764 | shortfall | 0.000183 | 0.00183 | 0.000267, 0.000267, 0.000267, 0.000267, 0.000267 | N, N, N, N, N | 355, None |
| adv_c764 | violations | 2.38e-05 | 0.238 | 0.00123, 0.00123, 2.75e-05, 0.00737, 2.75e-05 | N, N, N, N, N | 335, None |
| c240_base | E_states | 4.64e-07 | 0.000464 | 3.52e-05, 3.52e-05, not judged, 3.52e-05, not judged | N, N, N, N, N | 5, 1 |
| c240_base | E_target | 3.18e-07 | 0.000318 | 4.2e-06, 4.2e-06, not judged, 4.2e-06, not judged | N, N, N, N, N | 9, None |
| c240_base | L_efpd | 3.07e-06 | 3.07e-05 | 5.37e-06, 5.37e-06, 5.37e-06, 5.37e-06, 5.37e-06 | N, N, N, N, N | 5, None |
| c240_base | R | 3.5e-09 | 0.00035 | 8.75e-06, 8.75e-06, 8.75e-06, 8.75e-06, 8.75e-06 | N, N, N, N, N | 5, None |
| c240_base | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_base | cv | 1.33e-06 | 0.0133 | 1.98e-05, 1.98e-05, not judged, 1.98e-05, not judged | N, N, N, N, N | 15, None |
| c240_base | k_stuck | 1.43e-08 | 0.00143 | 7.14e-05, 7.14e-05, 7.14e-05, 7.14e-05, 7.14e-05 | N, N, N, N, N | 15, None |
| c240_base | keff | 2.67e-09 | 0.000267 | 1.34e-05, 1.34e-05, 1.34e-05, 1.34e-05, 1.34e-05 | N, N, N, N, N | 5, 0 |
| c240_base | keff_rod | 6.46e-09 | 0.000646 | 3.65e-06, 3.65e-06, 3.65e-06, 3.65e-06, 3.65e-06 | N, N, N, N, N | 15, 1 |
| c240_base | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_base | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_base | p_haling | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_base | pbpr | 3.15e-08 | 0.000315 | 4.74e-06, 4.74e-06, not judged, 4.74e-06, not judged | N, N, N, N, N | 5, None |
| c240_base | rod_x | 7.34e-08 | 7.34e-05 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 8, 0 |
| c240_base | rpf_boc | 3.14e-07 | 0.00314 | 8.77e-05, 8.77e-05, 8.77e-05, 8.77e-05, 8.77e-05 | N, N, N, N, N | 15, None |
| c240_base | rpf_max | 6.17e-08 | 0.000617 | 4.74e-06, 4.74e-06, not judged, 4.74e-06, not judged | N, N, N, N, N | 5, None |
| c240_base | rpf_states | 4.22e-07 | 0.00422 | 7.21e-05, 7.21e-05, not judged, 7.21e-05, not judged | N, N, N, N, N | 5, 0 |
| c240_base | sdm | 1.31e-08 | 0.00131 | 2.18e-05, 2.18e-05, 2.18e-05, 2.18e-05, 2.18e-05 | N, N, N, N, N | 15, None |
| c240_base | shortfall | 3.07e-06 | 3.07e-05 | 5.37e-06, 5.37e-06, 5.37e-06, 5.37e-06, 5.37e-06 | N, N, N, N, N | 5, None |
| c240_base | violations | 1.31e-06 | 0.0131 | 2.18e-05, 2.18e-05, 2.18e-05, 2.18e-05, 2.18e-05 | N, N, N, N, N | 15, None |
| c240_fresh_given | E_states | 1.26e-06 | 0.00126 | 0.000148, 0.000148, not judged, 0.000148, not judged | N, N, N, N, N | 0, 7 |
| c240_fresh_given | E_target | 1.22e-06 | 0.00122 | 1.9e-05, 1.9e-05, not judged, 1.9e-05, not judged | N, N, N, N, N | 0, None |
| c240_fresh_given | L_efpd | 1.25e-05 | 0.000125 | 1.46e-05, 1.46e-05, 1.46e-05, 1.46e-05, 1.46e-05 | N, N, N, N, N | 0, None |
| c240_fresh_given | R | 6.86e-09 | 0.000686 | 1.72e-05, 1.72e-05, 1.72e-05, 1.72e-05, 1.72e-05 | N, N, N, N, N | 0, None |
| c240_fresh_given | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_fresh_given | cv | 2.76e-07 | 0.00276 | 4.16e-06, 4.16e-06, not judged, 4.16e-06, not judged | N, N, N, N, N | 0, None |
| c240_fresh_given | k_stuck | 9.74e-09 | 0.000974 | 4.87e-05, 4.87e-05, 4.87e-05, 4.87e-05, 4.87e-05 | N, N, N, N, N | 0, None |
| c240_fresh_given | keff | 5.86e-09 | 0.000586 | 2.93e-05, 2.93e-05, 2.93e-05, 2.93e-05, 2.93e-05 | N, N, N, N, N | 0, 0 |
| c240_fresh_given | keff_rod | 1.03e-08 | 0.00103 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, 2 |
| c240_fresh_given | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_fresh_given | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_fresh_given | p_haling | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_fresh_given | pbpr | 1.16e-08 | 0.000116 | 1.83e-06, 1.83e-06, not judged, 1.83e-06, not judged | N, N, N, N, N | 0, None |
| c240_fresh_given | rod_x | 4.55e-07 | 0.000455 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 0, 0 |
| c240_fresh_given | rpf_boc | 1.12e-06 | 0.0112 | 0.000131, 0.000131, 0.000131, 0.000131, 0.000131 | N, N, N, N, N | 0, None |
| c240_fresh_given | rpf_max | 2.26e-08 | 0.000226 | 1.83e-06, 1.83e-06, not judged, 1.83e-06, not judged | N, N, N, N, N | 0, None |
| c240_fresh_given | rpf_states | 8.61e-07 | 0.00861 | 0.000289, 0.000289, not judged, 0.000289, not judged | N, N, N, N, N | 0, 0 |
| c240_fresh_given | sdm | 2.87e-09 | 0.000287 | 4.79e-06, 4.79e-06, 4.79e-06, 4.79e-06, 4.79e-06 | N, N, N, N, N | 0, None |
| c240_fresh_given | shortfall | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_fresh_given | violations | 2.87e-07 | 0.00287 | 4.79e-06, 4.79e-06, 4.79e-06, 4.79e-06, 4.79e-06 | N, N, N, N, N | 0, None |
| c240_mode_sequence | E_states | 3.7e-08 | 3.7e-05 | 2.1e-06, 2.1e-06, not judged, 2.1e-06, not judged | N, N, N, N, N | 18, 3 |
| c240_mode_sequence | E_target | 2.89e-08 | 2.89e-05 | 2.6e-07, 2.6e-07, not judged, 2.6e-07, not judged | N, N, N, N, N | 18, None |
| c240_mode_sequence | L_efpd | 1.69e-07 | 1.69e-06 | 2.87e-07, 2.87e-07, 2.87e-07, 2.87e-07, 2.87e-07 | N, N, N, N, N | 18, None |
| c240_mode_sequence | R | 2.7e-09 | 0.00027 | 6.76e-06, 6.76e-06, 6.76e-06, 6.76e-06, 6.76e-06 | N, N, N, N, N | 5, None |
| c240_mode_sequence | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_mode_sequence | cv | 1.34e-06 | 0.0134 | 1.95e-05, 1.95e-05, not judged, 1.95e-05, not judged | N, N, N, N, N | 15, None |
| c240_mode_sequence | k_stuck | 1.43e-08 | 0.00143 | 7.14e-05, 7.14e-05, 7.14e-05, 7.14e-05, 7.14e-05 | N, N, N, N, N | 15, None |
| c240_mode_sequence | keff | 2.67e-09 | 0.000267 | 1.34e-05, 1.34e-05, 1.34e-05, 1.34e-05, 1.34e-05 | N, N, N, N, N | 5, 0 |
| c240_mode_sequence | keff_rod | 6.42e-10 | 6.42e-05 | 2.02e-07, 2.02e-07, 2.02e-07, 2.02e-07, 2.02e-07 | N, N, N, N, N | 18, 0 |
| c240_mode_sequence | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_mode_sequence | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_mode_sequence | p_haling | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_mode_sequence | pbpr | 1.39e-09 | 1.39e-05 | 2.03e-07, 2.03e-07, not judged, 2.03e-07, not judged | N, N, N, N, N | 18, None |
| c240_mode_sequence | rod_x | 4.22e-08 | 4.22e-05 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 18, 0 |
| c240_mode_sequence | rpf_boc | 3.14e-07 | 0.00314 | 8.77e-05, 8.77e-05, 8.77e-05, 8.77e-05, 8.77e-05 | N, N, N, N, N | 15, None |
| c240_mode_sequence | rpf_max | 2.71e-09 | 2.71e-05 | 2.03e-07, 2.03e-07, not judged, 2.03e-07, not judged | N, N, N, N, N | 18, None |
| c240_mode_sequence | rpf_states | 2.86e-08 | 0.000286 | 4.17e-06, 4.17e-06, not judged, 4.17e-06, not judged | N, N, N, N, N | 18, 0 |
| c240_mode_sequence | sdm | 1.34e-08 | 0.00134 | 2.23e-05, 2.23e-05, 2.23e-05, 2.23e-05, 2.23e-05 | N, N, N, N, N | 15, None |
| c240_mode_sequence | shortfall | 1.69e-07 | 1.69e-06 | 2.87e-07, 2.87e-07, 2.87e-07, 2.87e-07, 2.87e-07 | N, N, N, N, N | 18, None |
| c240_mode_sequence | violations | 1.34e-06 | 0.0134 | 2.23e-05, 2.23e-05, 2.23e-05, 2.23e-05, 2.23e-05 | N, N, N, N, N | 15, None |
| c240_pc_off | E_states | 1.06e-06 | 0.00106 | 7.21e-05, 7.21e-05, not judged, 7.21e-05, not judged | N, N, N, N, N | 5, 1 |
| c240_pc_off | E_target | 7.12e-07 | 0.000712 | 9.45e-06, 9.45e-06, not judged, 9.45e-06, not judged | N, N, N, N, N | 9, None |
| c240_pc_off | L_efpd | 4.62e-06 | 4.62e-05 | 6.92e-06, 6.92e-06, 6.92e-06, 6.92e-06, 6.92e-06 | N, N, N, N, N | 15, None |
| c240_pc_off | R | 4.51e-09 | 0.000451 | 1.13e-05, 1.13e-05, 1.13e-05, 1.13e-05, 1.13e-05 | N, N, N, N, N | 5, None |
| c240_pc_off | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_pc_off | cv | 1.35e-06 | 0.0135 | 1.96e-05, 1.96e-05, not judged, 1.96e-05, not judged | N, N, N, N, N | 15, None |
| c240_pc_off | k_stuck | 1.43e-08 | 0.00143 | 7.14e-05, 7.14e-05, 7.14e-05, 7.14e-05, 7.14e-05 | N, N, N, N, N | 15, None |
| c240_pc_off | keff | 2.83e-09 | 0.000283 | 1.42e-05, 1.42e-05, 1.42e-05, 1.42e-05, 1.42e-05 | N, N, N, N, N | 5, 4 |
| c240_pc_off | keff_rod | 6.44e-09 | 0.000644 | 7.22e-06, 7.22e-06, 7.22e-06, 7.22e-06, 7.22e-06 | N, N, N, N, N | 5, 4 |
| c240_pc_off | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_pc_off | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_pc_off | p_haling | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_pc_off | pbpr | 6.35e-08 | 0.000635 | 1.1e-05, 1.1e-05, not judged, 1.1e-05, not judged | N, N, N, N, N | 15, None |
| c240_pc_off | rod_x | 7.34e-08 | 7.34e-05 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 8, 0 |
| c240_pc_off | rpf_boc | 3.14e-07 | 0.00314 | 8.77e-05, 8.77e-05, 8.77e-05, 8.77e-05, 8.77e-05 | N, N, N, N, N | 15, None |
| c240_pc_off | rpf_max | 1.24e-07 | 0.00124 | 1.1e-05, 1.1e-05, not judged, 1.1e-05, not judged | N, N, N, N, N | 15, None |
| c240_pc_off | rpf_states | 4.22e-07 | 0.00422 | 7.21e-05, 7.21e-05, not judged, 7.21e-05, not judged | N, N, N, N, N | 5, 0 |
| c240_pc_off | sdm | 1.29e-08 | 0.00129 | 2.15e-05, 2.15e-05, 2.15e-05, 2.15e-05, 2.15e-05 | N, N, N, N, N | 15, None |
| c240_pc_off | shortfall | 3.09e-06 | 3.09e-05 | 4.66e-06, 4.66e-06, 4.66e-06, 4.66e-06, 4.66e-06 | N, N, N, N, N | 13, None |
| c240_pc_off | violations | 1.29e-06 | 0.0129 | 2.15e-05, 2.15e-05, 2.15e-05, 2.15e-05, 2.15e-05 | N, N, N, N, N | 15, None |
| c240_rank_kinf | E_states | 0 | 0 | 0, 0, not judged, 0, not judged | N, N, N, N, N | 0, 0 |
| c240_rank_kinf | E_target | 0 | 0 | 0, 0, not judged, 0, not judged | N, N, N, N, N | 0, None |
| c240_rank_kinf | L_efpd | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_kinf | R | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_kinf | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_kinf | cv | 1.43e-06 | 0.0143 | 2.15e-05, 2.15e-05, not judged, 2.15e-05, not judged | N, N, N, N, N | 15, None |
| c240_rank_kinf | k_stuck | 1.43e-08 | 0.00143 | 7.14e-05, 7.14e-05, 7.14e-05, 7.14e-05, 7.14e-05 | N, N, N, N, N | 15, None |
| c240_rank_kinf | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, 0 |
| c240_rank_kinf | keff_rod | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, 0 |
| c240_rank_kinf | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_kinf | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_rank_kinf | pbpr | 0 | 0 | 0, 0, not judged, 0, not judged | N, N, N, N, N | 0, None |
| c240_rank_kinf | rod_x | 0 | 0 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 0, 0 |
| c240_rank_kinf | rpf_boc | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_kinf | rpf_max | 0 | 0 | 0, 0, not judged, 0, not judged | N, N, N, N, N | 0, None |
| c240_rank_kinf | rpf_states | 0 | 0 | 0, 0, not judged, 0, not judged | N, N, N, N, N | 0, 0 |
| c240_rank_kinf | sdm | 1.43e-08 | 0.00143 | 2.38e-05, 2.38e-05, 2.38e-05, 2.38e-05, 2.38e-05 | N, N, N, N, N | 15, None |
| c240_rank_kinf | shortfall | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_kinf | violations | 1.43e-06 | 0.0143 | 2.38e-05, 2.38e-05, 2.38e-05, 2.38e-05, 2.38e-05 | N, N, N, N, N | 15, None |
| c240_rank_power | E_states | 0 | 0 | 0, 0, not judged, 0, not judged | N, N, N, N, N | 0, 0 |
| c240_rank_power | E_target | 0 | 0 | 0, 0, not judged, 0, not judged | N, N, N, N, N | 0, None |
| c240_rank_power | L_efpd | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_power | R | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_power | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_power | cv | 1.43e-06 | 0.0143 | 2.12e-05, 2.12e-05, not judged, 2.12e-05, not judged | N, N, N, N, N | 15, None |
| c240_rank_power | k_stuck | 1.43e-08 | 0.00143 | 7.14e-05, 7.14e-05, 7.14e-05, 7.14e-05, 7.14e-05 | N, N, N, N, N | 15, None |
| c240_rank_power | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, 0 |
| c240_rank_power | keff_rod | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, 0 |
| c240_rank_power | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_power | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_rank_power | pbpr | 0 | 0 | 0, 0, not judged, 0, not judged | N, N, N, N, N | 0, None |
| c240_rank_power | rod_x | 0 | 0 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 0, 0 |
| c240_rank_power | rpf_boc | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_power | rpf_max | 0 | 0 | 0, 0, not judged, 0, not judged | N, N, N, N, N | 0, None |
| c240_rank_power | rpf_states | 0 | 0 | 0, 0, not judged, 0, not judged | N, N, N, N, N | 0, 0 |
| c240_rank_power | sdm | 1.43e-08 | 0.00143 | 2.38e-05, 2.38e-05, 2.38e-05, 2.38e-05, 2.38e-05 | N, N, N, N, N | 15, None |
| c240_rank_power | shortfall | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_power | violations | 1.43e-06 | 0.0143 | 2.38e-05, 2.38e-05, 2.38e-05, 2.38e-05, 2.38e-05 | N, N, N, N, N | 15, None |
| c240_rods_off | E_states | 1.16e-06 | 0.00116 | 8.77e-05, 8.77e-05, not judged, 8.77e-05, not judged | N, N, N, N, N | 15, 3 |
| c240_rods_off | E_target | 5.48e-07 | 0.000548 | 1.22e-05, 1.22e-05, not judged, 1.22e-05, not judged | N, N, N, N, N | 15, None |
| c240_rods_off | L_efpd | 5.16e-06 | 5.16e-05 | 6.37e-06, 6.37e-06, 6.37e-06, 6.37e-06, 6.37e-06 | N, N, N, N, N | 5, None |
| c240_rods_off | R | 2.49e-09 | 0.000249 | 6.22e-06, 6.22e-06, 6.22e-06, 6.22e-06, 6.22e-06 | N, N, N, N, N | 11, None |
| c240_rods_off | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rods_off | cv | 1.36e-06 | 0.0136 | 2.06e-05, 2.06e-05, not judged, 2.06e-05, not judged | N, N, N, N, N | 15, None |
| c240_rods_off | k_stuck | 1.43e-08 | 0.00143 | 7.14e-05, 7.14e-05, 7.14e-05, 7.14e-05, 7.14e-05 | N, N, N, N, N | 15, None |
| c240_rods_off | keff | 3.13e-09 | 0.000313 | 1.56e-05, 1.56e-05, 1.56e-05, 1.56e-05, 1.56e-05 | N, N, N, N, N | 5, 3 |
| c240_rods_off | keff_rod | 3.13e-09 | 0.000313 | 1.56e-05, 1.56e-05, 1.56e-05, 1.56e-05, 1.56e-05 | N, N, N, N, N | 5, 3 |
| c240_rods_off | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rods_off | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_rods_off | p_haling | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rods_off | pbpr | 8.86e-08 | 0.000886 | 1.37e-05, 1.37e-05, not judged, 1.37e-05, not judged | N, N, N, N, N | 11, None |
| c240_rods_off | rod_x | 0 | 0 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 0, 0 |
| c240_rods_off | rpf_boc | 3.14e-07 | 0.00314 | 8.77e-05, 8.77e-05, 8.77e-05, 8.77e-05, 8.77e-05 | N, N, N, N, N | 15, None |
| c240_rods_off | rpf_max | 1.73e-07 | 0.00173 | 1.37e-05, 1.37e-05, not judged, 1.37e-05, not judged | N, N, N, N, N | 11, None |
| c240_rods_off | rpf_states | 3.14e-07 | 0.00314 | 8.77e-05, 8.77e-05, not judged, 8.77e-05, not judged | N, N, N, N, N | 15, 0 |
| c240_rods_off | sdm | 1.37e-08 | 0.00137 | 2.28e-05, 2.28e-05, 2.28e-05, 2.28e-05, 2.28e-05 | N, N, N, N, N | 15, None |
| c240_rods_off | shortfall | 5.16e-06 | 5.16e-05 | 6.37e-06, 6.37e-06, 6.37e-06, 6.37e-06, 6.37e-06 | N, N, N, N, N | 5, None |
| c240_rods_off | violations | 1.37e-06 | 0.0137 | 2.28e-05, 2.28e-05, 2.28e-05, 2.28e-05, 2.28e-05 | N, N, N, N, N | 15, None |
| c240_solve_core | flux_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_solve_core | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_solve_core | power_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | E_states | 1.26e-06 | 0.00126 | 0.000215, 0.000215, not judged, 0.000215, not judged | N, N, N, N, N | 2, 1 |
| c560_base | E_target | 5.72e-07 | 0.000572 | 9.6e-06, 9.6e-06, not judged, 9.6e-06, not judged | N, N, N, N, N | 2, None |
| c560_base | L_efpd | 3.68e-06 | 3.68e-05 | 5.63e-06, 5.63e-06, 5.63e-06, 5.63e-06, 5.63e-06 | N, N, N, N, N | 7, None |
| c560_base | R | 4.22e-09 | 0.000422 | 1.05e-05, 1.05e-05, 1.05e-05, 1.05e-05, 1.05e-05 | N, N, N, N, N | 6, None |
| c560_base | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | cv | 4.98e-07 | 0.00498 | 6.56e-06, 6.56e-06, not judged, 6.56e-06, not judged | N, N, N, N, N | 8, None |
| c560_base | k_stuck | 4.87e-09 | 0.000487 | 2.44e-05, 2.44e-05, 2.44e-05, 2.44e-05, 2.44e-05 | N, N, N, N, N | 8, None |
| c560_base | keff | 4.08e-09 | 0.000408 | 2.04e-05, 2.04e-05, 2.04e-05, 2.04e-05, 2.04e-05 | N, N, N, N, N | 6, 0 |
| c560_base | keff_rod | 1.54e-08 | 0.00154 | 4.82e-06, 4.82e-06, 4.82e-06, 4.82e-06, 4.82e-06 | N, N, N, N, N | 6, 1 |
| c560_base | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c560_base | p_haling | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | pbpr | 5.83e-08 | 0.000583 | 5.69e-06, 5.69e-06, not judged, 5.69e-06, not judged | N, N, N, N, N | 2, None |
| c560_base | rod_x | 1.98e-07 | 0.000198 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 3, 0 |
| c560_base | rpf_boc | 8.89e-07 | 0.00889 | 0.000255, 0.000255, 0.000255, 0.000255, 0.000255 | N, N, N, N, N | 3, None |
| c560_base | rpf_max | 1.14e-07 | 0.00114 | 5.69e-06, 5.69e-06, not judged, 5.69e-06, not judged | N, N, N, N, N | 2, None |
| c560_base | rpf_states | 1.19e-06 | 0.0119 | 0.000397, 0.000397, not judged, 0.000397, not judged | N, N, N, N, N | 2, 0 |
| c560_base | sdm | 4.87e-09 | 0.000487 | 8.12e-06, 8.12e-06, 8.12e-06, 8.12e-06, 8.12e-06 | N, N, N, N, N | 8, None |
| c560_base | shortfall | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | violations | 4.87e-07 | 0.00487 | 8.12e-06, 8.12e-06, 8.12e-06, 8.12e-06, 8.12e-06 | N, N, N, N, N | 8, None |
| c560_solve_core | flux_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_solve_core | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_solve_core | power_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_base | E_states | 2.23e-06 | 0.00223 | 0.000143, 0.000143, not judged, 0.000143, not judged | N, N, N, N, N | 6, 1 |
| c764_base | E_target | 1.64e-06 | 0.00164 | 2.75e-05, 2.75e-05, not judged, 2.75e-05, not judged | N, N, N, N, N | 6, None |
| c764_base | L_efpd | 4.98e-06 | 4.98e-05 | 1.88e-05, 1.88e-05, 1.88e-05, 1.88e-05, 1.88e-05 | N, N, N, N, N | 6, None |
| c764_base | R | 5.06e-09 | 0.000506 | 1.26e-05, 1.26e-05, 1.26e-05, 1.26e-05, 1.26e-05 | N, N, N, N, N | 0, None |
| c764_base | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_base | cv | 8.74e-07 | 0.00874 | 1.22e-05, 1.22e-05, not judged, 1.22e-05, not judged | N, N, N, N, N | 4, None |
| c764_base | k_stuck | 8.74e-09 | 0.000874 | 4.37e-05, 4.37e-05, 4.37e-05, 4.37e-05, 4.37e-05 | N, N, N, N, N | 6, None |
| c764_base | keff | 4.46e-09 | 0.000446 | 2.23e-05, 2.23e-05, 2.23e-05, 2.23e-05, 2.23e-05 | N, N, N, N, N | 0, 0 |
| c764_base | keff_rod | 1.21e-08 | 0.00121 | 2.1e-05, 2.1e-05, 2.1e-05, 2.1e-05, 2.1e-05 | N, N, N, N, N | 3, 1 |
| c764_base | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_base | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c764_base | p_haling | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_base | pbpr | 4.45e-07 | 0.00445 | 5.79e-05, 5.79e-05, not judged, 5.79e-05, not judged | N, N, N, N, N | 0, None |
| c764_base | rod_x | 1.63e-07 | 0.000163 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 0, 0 |
| c764_base | rpf_boc | 6.22e-07 | 0.00622 | 0.000363, 0.000363, 0.000363, 0.000363, 0.000363 | N, N, N, N, N | 0, None |
| c764_base | rpf_max | 8.71e-07 | 0.00871 | 5.79e-05, 5.79e-05, not judged, 5.79e-05, not judged | N, N, N, N, N | 0, None |
| c764_base | rpf_states | 2.03e-06 | 0.0203 | 0.000183, 0.000183, not judged, 0.000183, not judged | N, N, N, N, N | 3, 3 |
| c764_base | sdm | 8.74e-09 | 0.000874 | 1.46e-05, 1.46e-05, 1.46e-05, 1.46e-05, 1.46e-05 | N, N, N, N, N | 6, None |
| c764_base | shortfall | 6.16e-07 | 6.16e-06 | 1.42e-06, 1.42e-06, 1.42e-06, 1.42e-06, 1.42e-06 | N, N, N, N, N | 9, None |
| c764_base | violations | 8.74e-07 | 0.00874 | 5.79e-05, 5.79e-05, 1.46e-05, 5.79e-05, 1.46e-05 | N, N, N, N, N | 6, None |
| c764_solve_core | flux_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_solve_core | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_solve_core | power_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| problem_BWR-cost | c | 3.07e-06 | 3.07e-05 | 0, 0, 0, 0, 0 | N, N, N, N, N | 5, None |
| problem_BWR-cost | cv | 1.33e-06 | 0.0133 | 0, 0, 0, 0, 0 | N, N, N, N, N | 15, None |
| problem_BWR-cost | s | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| problem_BWR-margin | c | 3.07e-06 | 3.07e-05 | 0, 0, 0, 0, 0 | N, N, N, N, N | 5, None |
| problem_BWR-margin | cv | 1.33e-06 | 0.0133 | 0, 0, 0, 0, 0 | N, N, N, N, N | 15, None |
| problem_BWR-margin | s | 3.15e-08 | 0.000315 | 0, 0, 0, 0, 0 | N, N, N, N, N | 5, None |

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
