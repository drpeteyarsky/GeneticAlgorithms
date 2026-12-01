# Class check report

- Replaced version: `/home/user/ga/.devteam/bwr-toy-model/build/prototypes/v0` (commit 2de313f9fd1ecc6d00c83d6e9f746afc47066b52, MODEL_VERSION None)
- Candidate: `/home/user/ga/.devteam/bwr-toy-model/build/prototypes/solver/Lv` (commit 2de313f9fd1ecc6d00c83d6e9f746afc47066b52, MODEL_VERSION None, float32: False)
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

## Loadings whose search step pattern differs (mode A list)

None.

## Rerun floor (device check), beside every mode that uses a fixed-rod rerun (7.5)

No mode judged any value from a rerun (no step pattern differs), so there is no floor to report.

## Sensitive loadings against the converged reference (mode A2)

Definition: sensitive: smooth gain (uniform +/-delta k-eff shift on every solve of the replaced version, signs that do not flip the loading's step pattern) above threshold class S limits per pcm in rpf_states (0.5% each) or ARO keff (20 pcm each); both signs flipping counts as sensitive (delta 1e-07, threshold 2.0 limits per pcm).

| Case | Loading | Label | gain (limits/pcm) | candidate vs reference (worst ratio, key) | pattern differs from reference | replaced vs reference (worst ratio, key) | replaced: keff (pcm), rpf_states (rel.), L_efpd (EFPD) |
|---|---|---|---|---|---|---|---|
| adv_c560 | 331 | search:hot_rod[1] | 3.78356487703203 | 0.148, rpf_states | False | 0.142, rpf_states | 0.256, 0.000711, 0.00405 (as produced) |
| adv_c560 | 332 | search:hot_rod[2] | 8.824217698624679 | 0.123, rpf_states | False | 0.0935, rpf_states | 0.0706, 0.000467, 0.00118 (as produced) |
| adv_c764 | 191 | random[191] | 2.063301771638525 | 0.00816, rpf_states | False | 0.0107, rpf_states | 0.0284, 5.33e-05, 0.000272 (as produced) |
| adv_c764 | 290 | random[290] | 10.664182803262795 | 0.0193, rpf_states | False | 0.000537, rpf_states | 0.000614, 2.69e-06, 1.3e-05 (as produced) |
| adv_c764 | 301 | decoupled:centre+diag:all-fresh | 2.965034252309748 | 0.00426, rpf_states | False | 0.00376, rpf_states | 0.0468, 1.88e-05, 0.000343 (as produced) |
| adv_c764 | 333 | search:hot_rod[3] | 9.834774816364309 | 0.275, rpf_states | False | 0.00218, rpf_states | 0.000344, 1.09e-05, 0 (as produced) |
| adv_c764 | 334 | search:hot_rod[4] | 2.300953088613526 | 0.0314, rpf_states | False | 0.00064, rpf_states | 0.000478, 3.2e-06, 7.31e-06 (as produced) |
| adv_c764 | 335 | search:hot_rod[5] | 17.759975853269 | 0.215, rpf_states | False | 0.00547, rpf_states | 0.0108, 2.73e-05, 0.000119 (as produced) |
| adv_c764 | 336 | search:hot_rod[6] | 40.401889360844976 | 0.319, rpf_states | False | 0.000599, rpf_states | 0.000806, 3e-06, 7.39e-06 (as produced) |
| adv_c764 | 337 | search:hot_rod[7] | 2.89731903128038 | 0.0562, rpf_states | False | 0.00343, rpf_states | 0.00437, 1.71e-05, 0.000132 (as produced) |
| adv_c764 | 342 | search:hot_rod[12] | 3.6190547943348985 | 0.0508, rpf_states | False | 0.000677, rpf_states | 0.000364, 3.39e-06, 2.91e-06 (as produced) |
| adv_c764 | 344 | search:hot_rod[14] | 5.537600771573514 | 0.1, rpf_states | False | 0.00174, rpf_states | 0.000845, 8.68e-06, 3.88e-05 (as produced) |
| adv_c764 | 353 | search:cold[3] | 5.580913332153212 | 0.0044, rpf_states | False | 0.00353, rpf_states | 0.00421, 1.76e-05, 0.00015 (as produced) |
| adv_c764 | 364 | search:cold[14] | 5.667490935051193 | 0.0469, rpf_states | False | 0.0358, rpf_states | 0.0549, 0.000179, 0.00111 (as produced) |
| adv_c764 | 368 | search:cold[18] | 9.561260931043353 | 0.045, rpf_states | False | 0.064, rpf_states | 0.00426, 0.00032, 7.41e-05 (as produced) |

## Loadings outside class S, per mode

- A: none
- B: none
- C: none
- A2: none
- C2: none

## Worst output per case and key

| Case | Key | max abs diff | /N ceiling | /S limit (A, B, C, A2, C2) | class (A, B, C, A2, C2) | worst loading, state |
|---|---|---|---|---|---|---|
| adv_c240 | E_states | 9.47e-05 | 0.0947 | 0.00172, 0.00172, not judged, 0.00172, not judged | N, N, N, N, N | 303, 3 |
| adv_c240 | E_target | 3.11e-05 | 0.0311 | 0.000272, 0.000272, not judged, 0.000272, not judged | N, N, N, N, N | 248, None |
| adv_c240 | L_efpd | 0.000325 | 0.00325 | 0.000584, 0.000584, 0.000584, 0.000584, 0.000584 | N, N, N, N, N | 248, None |
| adv_c240 | R | 9.86e-08 | 0.00986 | 0.000247, 0.000247, 0.000247, 0.000247, 0.000247 | N, N, N, N, N | 303, None |
| adv_c240 | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c240 | cv | 1.13e-05 | 0.113 | 0.000169, 0.000169, not judged, 0.000169, not judged | N, N, N, N, N | 145, None |
| adv_c240 | k_stuck | 1.06e-07 | 0.0106 | 0.000529, 0.000529, 0.000529, 0.000529, 0.000529 | N, N, N, N, N | 145, None |
| adv_c240 | keff | 1.2e-07 | 0.012 | 0.000598, 0.000598, 0.000598, 0.000598, 0.000598 | N, N, N, N, N | 248, 6 |
| adv_c240 | keff_rod | 1.33e-07 | 0.0133 | 0.000338, 0.000338, 0.000338, 0.000338, 0.000338 | N, N, N, N, N | 349, 4 |
| adv_c240 | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c240 | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| adv_c240 | p_haling | 4.84e-07 | 0.00484 | 0.000257, 0.000257, 0.000257, 0.000257, 0.000257 | N, N, N, N, N | 42, None |
| adv_c240 | pbpr | 1.62e-05 | 0.162 | 0.0033, 0.0033, not judged, 0.0033, not judged | N, N, N, N, N | 303, None |
| adv_c240 | rod_x | 1.23e-06 | 0.00123 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 280, 4 |
| adv_c240 | rpf_boc | 7.21e-06 | 0.0721 | 0.000939, 0.000939, 0.000939, 0.000939, 0.000939 | N, N, N, N, N | 313, None |
| adv_c240 | rpf_max | 3.16e-05 | 0.316 | 0.0033, 0.0033, not judged, 0.0033, not judged | N, N, N, N, N | 303, None |
| adv_c240 | rpf_states | 3.18e-05 | 0.318 | 0.00481, 0.00481, not judged, 0.00481, not judged | N, N, N, N, N | 303, 2 |
| adv_c240 | sdm | 1.13e-07 | 0.0113 | 0.000189, 0.000189, 0.000189, 0.000189, 0.000189 | N, N, N, N, N | 303, None |
| adv_c240 | shortfall | 0.000325 | 0.00325 | 0.000584, 0.000584, 0.000584, 0.000584, 0.000584 | N, N, N, N, N | 248, None |
| adv_c240 | violations | 1.11e-05 | 0.111 | 0.000508, 0.000508, 0.000186, 0.000508, 0.000186 | N, N, N, N, N | 145, None |
| adv_c560 | E_states | 0.000323 | 0.323 | 0.00864, 0.00864, not judged, 0.0235, not judged | N, N, N, N, N | 269, 5 |
| adv_c560 | E_target | 0.000102 | 0.102 | 0.00227, 0.00227, not judged, 0.00928, not judged | N, N, N, N, N | 269, None |
| adv_c560 | L_efpd | 0.00385 | 0.0385 | 0.00177, 0.00177, 0.00177, 0.0114, 0.00177 | N, N, N, N, N | 309, None |
| adv_c560 | R | 1.51e-07 | 0.0151 | 0.000377, 0.000377, 0.000377, 0.000505, 0.000377 | N, N, N, N, N | 308, None |
| adv_c560 | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c560 | cv | 4.34e-05 | 0.434 | 0.000618, 0.000618, not judged, 0.00118, not judged | N, N, N, N, N | 47, None |
| adv_c560 | k_stuck | 7.28e-08 | 0.00728 | 0.000364, 0.000364, 0.000364, 0.000364, 0.000364 | N, N, N, N, N | 339, None |
| adv_c560 | keff | 4.73e-07 | 0.0473 | 0.00236, 0.00236, 0.00236, 0.0135, 0.00236 | N, N, N, N, N | 309, 7 |
| adv_c560 | keff_rod | 4.1e-07 | 0.041 | 0.000841, 0.000841, 0.000841, 0.0135, 0.000841 | N, N, N, N, N | 269, 5 |
| adv_c560 | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c560 | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| adv_c560 | p_haling | 5.67e-07 | 0.00567 | 0.00027, 0.00027, 0.00027, 0.00027, 0.00027 | N, N, N, N, N | 300, None |
| adv_c560 | pbpr | 4.3e-05 | 0.43 | 0.00419, 0.00419, not judged, 0.0077, not judged | N, N, N, N, N | 47, None |
| adv_c560 | rod_x | 6.53e-06 | 0.00653 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 269, 5 |
| adv_c560 | rpf_boc | 6.32e-06 | 0.0632 | 0.00154, 0.00154, 0.00154, 0.00154, 0.00154 | N, N, N, N, N | 174, None |
| adv_c560 | rpf_max | 8.41e-05 | 0.841 | 0.00419, 0.00419, not judged, 0.0077, not judged | N, N, N, N, N | 47, None |
| adv_c560 | rpf_states | 0.000323 | 3.23 | 0.0298, 0.0298, not judged, 0.148, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 332, 3 |
| adv_c560 | sdm | 1.76e-07 | 0.0176 | 0.000293, 0.000293, 0.000293, 0.000327, 0.000293 | N, N, N, N, N | 308, None |
| adv_c560 | shortfall | 0.000328 | 0.00328 | 0.000425, 0.000425, 0.000425, 0.000425, 0.000425 | N, N, N, N, N | 323, None |
| adv_c560 | violations | 4.3e-05 | 0.43 | 0.00419, 0.00419, 0.00022, 0.0077, 0.00022 | N, N, N, N, N | 47, None |
| adv_c764 | E_states | 0.00357 | 3.57 | 0.0582, 0.0582, not judged, 0.0584, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 347, 5 |
| adv_c764 | E_target | 0.00156 | 1.56 | 0.0171, 0.0171, not judged, 0.0171, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 335, None |
| adv_c764 | L_efpd | 0.0109 | 0.109 | 0.0152, 0.0152, 0.0152, 0.0152, 0.0152 | N, N, N, N, N | 346, None |
| adv_c764 | R | 7.52e-07 | 0.0752 | 0.00188, 0.00188, 0.00188, 0.00188, 0.00188 | N, N, N, N, N | 347, None |
| adv_c764 | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c764 | cv | 0.00163 | 16.3 | 0.0206, 0.0206, not judged, 0.0211, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 335, None |
| adv_c764 | k_stuck | 6.85e-08 | 0.00685 | 0.000342, 0.000342, 0.000342, 0.000342, 0.000342 | N, N, N, N, N | 15, None |
| adv_c764 | keff | 5.2e-06 | 0.52 | 0.026, 0.026, 0.026, 0.0265, 0.026 | N, N, N, N, N | 335, 5 |
| adv_c764 | keff_rod | 4.26e-06 | 0.426 | 0.0174, 0.0174, 0.0174, 0.0174, 0.0174 | N, N, N, N, N | 335, 6 |
| adv_c764 | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c764 | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| adv_c764 | p_haling | 1.04e-05 | 0.104 | 0.0013, 0.0013, 0.0013, 0.0013, 0.0013 | N, N, N, N, N | 309, None |
| adv_c764 | pbpr | 0.00163 | 16.3 | 0.0844, 0.0844, not judged, 0.0866, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 335, None |
| adv_c764 | rod_x | 0.000177 | 0.177 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 336, 1 |
| adv_c764 | rpf_boc | 5.82e-06 | 0.0582 | 0.003, 0.003, 0.003, 0.003, 0.003 | N, N, N, N, N | 176, None |
| adv_c764 | rpf_max | 0.00319 | 31.9 | 0.0844, 0.0844, not judged, 0.0866, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 335, None |
| adv_c764 | rpf_states | 0.00319 | 31.9 | 0.319, 0.319, not judged, 0.319, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 335, 2 |
| adv_c764 | sdm | 7.43e-07 | 0.0743 | 0.00124, 0.00124, 0.00124, 0.00124, 0.00124 | N, N, N, N, N | 347, None |
| adv_c764 | shortfall | 0.00364 | 0.0364 | 0.0053, 0.0053, 0.0053, 0.0053, 0.0053 | N, N, N, N, N | 355, None |
| adv_c764 | violations | 0.00163 | 16.3 | 0.0844, 0.0844, 0.00124, 0.0866, 0.00124 | S, S, S, S, S | 335, None |
| c240_base | E_states | 1.43e-05 | 0.0143 | 0.000466, 0.000466, not judged, 0.000466, not judged | N, N, N, N, N | 9, 5 |
| c240_base | E_target | 1.08e-05 | 0.0108 | 0.000117, 0.000117, not judged, 0.000117, not judged | N, N, N, N, N | 4, None |
| c240_base | L_efpd | 7.82e-05 | 0.000782 | 0.000134, 0.000134, 0.000134, 0.000134, 0.000134 | N, N, N, N, N | 12, None |
| c240_base | R | 2.09e-08 | 0.00209 | 5.23e-05, 5.23e-05, 5.23e-05, 5.23e-05, 5.23e-05 | N, N, N, N, N | 14, None |
| c240_base | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_base | cv | 5.69e-06 | 0.0569 | 8.54e-05, 8.54e-05, not judged, 8.54e-05, not judged | N, N, N, N, N | 5, None |
| c240_base | k_stuck | 5.08e-08 | 0.00508 | 0.000254, 0.000254, 0.000254, 0.000254, 0.000254 | N, N, N, N, N | 5, None |
| c240_base | keff | 2.77e-08 | 0.00277 | 0.000139, 0.000139, 0.000139, 0.000139, 0.000139 | N, N, N, N, N | 12, 5 |
| c240_base | keff_rod | 9.78e-08 | 0.00978 | 0.000138, 0.000138, 0.000138, 0.000138, 0.000138 | N, N, N, N, N | 11, 2 |
| c240_base | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_base | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_base | p_haling | 1.85e-07 | 0.00185 | 4.97e-05, 4.97e-05, 4.97e-05, 4.97e-05, 4.97e-05 | N, N, N, N, N | 13, None |
| c240_base | pbpr | 1.54e-06 | 0.0154 | 0.000247, 0.000247, not judged, 0.000247, not judged | N, N, N, N, N | 6, None |
| c240_base | rod_x | 6.98e-07 | 0.000698 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 19, 4 |
| c240_base | rpf_boc | 1.23e-06 | 0.0123 | 0.000707, 0.000707, 0.000707, 0.000707, 0.000707 | N, N, N, N, N | 9, None |
| c240_base | rpf_max | 3.01e-06 | 0.0301 | 0.000247, 0.000247, not judged, 0.000247, not judged | N, N, N, N, N | 6, None |
| c240_base | rpf_states | 6.06e-06 | 0.0606 | 0.00106, 0.00106, not judged, 0.00106, not judged | N, N, N, N, N | 11, 0 |
| c240_base | sdm | 6.02e-08 | 0.00602 | 0.0001, 0.0001, 0.0001, 0.0001, 0.0001 | N, N, N, N, N | 5, None |
| c240_base | shortfall | 7.82e-05 | 0.000782 | 0.000134, 0.000134, 0.000134, 0.000134, 0.000134 | N, N, N, N, N | 12, None |
| c240_base | violations | 6.02e-06 | 0.0602 | 0.000247, 0.000247, 0.0001, 0.000247, 0.0001 | N, N, N, N, N | 5, None |
| c240_fresh_given | E_states | 0 | 0 | 0, 0, not judged, 0, not judged | N, N, N, N, N | 0, 0 |
| c240_fresh_given | E_target | 0 | 0 | 0, 0, not judged, 0, not judged | N, N, N, N, N | 0, None |
| c240_fresh_given | L_efpd | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_fresh_given | R | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_fresh_given | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_fresh_given | cv | 0 | 0 | 0, 0, not judged, 0, not judged | N, N, N, N, N | 0, None |
| c240_fresh_given | k_stuck | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_fresh_given | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, 0 |
| c240_fresh_given | keff_rod | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, 0 |
| c240_fresh_given | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_fresh_given | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_fresh_given | p_haling | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_fresh_given | pbpr | 0 | 0 | 0, 0, not judged, 0, not judged | N, N, N, N, N | 0, None |
| c240_fresh_given | rod_x | 0 | 0 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 0, 0 |
| c240_fresh_given | rpf_boc | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_fresh_given | rpf_max | 0 | 0 | 0, 0, not judged, 0, not judged | N, N, N, N, N | 0, None |
| c240_fresh_given | rpf_states | 0 | 0 | 0, 0, not judged, 0, not judged | N, N, N, N, N | 0, 0 |
| c240_fresh_given | sdm | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_fresh_given | shortfall | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_fresh_given | violations | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_mode_sequence | E_states | 7.1e-06 | 0.0071 | 0.000373, 0.000373, not judged, 0.000373, not judged | N, N, N, N, N | 0, 7 |
| c240_mode_sequence | E_target | 5.91e-06 | 0.00591 | 0.000107, 0.000107, not judged, 0.000107, not judged | N, N, N, N, N | 7, None |
| c240_mode_sequence | L_efpd | 0.000129 | 0.00129 | 9.83e-05, 9.83e-05, 9.83e-05, 9.83e-05, 9.83e-05 | N, N, N, N, N | 0, None |
| c240_mode_sequence | R | 2.03e-08 | 0.00203 | 5.08e-05, 5.08e-05, 5.08e-05, 5.08e-05, 5.08e-05 | N, N, N, N, N | 14, None |
| c240_mode_sequence | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_mode_sequence | cv | 5.21e-06 | 0.0521 | 7.76e-05, 7.76e-05, not judged, 7.76e-05, not judged | N, N, N, N, N | 5, None |
| c240_mode_sequence | k_stuck | 5.08e-08 | 0.00508 | 0.000254, 0.000254, 0.000254, 0.000254, 0.000254 | N, N, N, N, N | 5, None |
| c240_mode_sequence | keff | 5.69e-08 | 0.00569 | 0.000284, 0.000284, 0.000284, 0.000284, 0.000284 | N, N, N, N, N | 0, 5 |
| c240_mode_sequence | keff_rod | 2.67e-08 | 0.00267 | 0.000134, 0.000134, 0.000134, 0.000134, 0.000134 | N, N, N, N, N | 1, 7 |
| c240_mode_sequence | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_mode_sequence | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_mode_sequence | p_haling | 1.85e-07 | 0.00185 | 4.97e-05, 4.97e-05, 4.97e-05, 4.97e-05, 4.97e-05 | N, N, N, N, N | 13, None |
| c240_mode_sequence | pbpr | 1.37e-06 | 0.0137 | 0.000207, 0.000207, not judged, 0.000207, not judged | N, N, N, N, N | 1, None |
| c240_mode_sequence | rod_x | 1.24e-06 | 0.00124 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 7, 3 |
| c240_mode_sequence | rpf_boc | 1.23e-06 | 0.0123 | 0.000707, 0.000707, 0.000707, 0.000707, 0.000707 | N, N, N, N, N | 9, None |
| c240_mode_sequence | rpf_max | 2.69e-06 | 0.0269 | 0.000207, 0.000207, not judged, 0.000207, not judged | N, N, N, N, N | 1, None |
| c240_mode_sequence | rpf_states | 4.14e-06 | 0.0414 | 0.00108, 0.00108, not judged, 0.00108, not judged | N, N, N, N, N | 7, 7 |
| c240_mode_sequence | sdm | 4.78e-08 | 0.00478 | 7.97e-05, 7.97e-05, 7.97e-05, 7.97e-05, 7.97e-05 | N, N, N, N, N | 5, None |
| c240_mode_sequence | shortfall | 4.96e-05 | 0.000496 | 9.83e-05, 9.83e-05, 9.83e-05, 9.83e-05, 9.83e-05 | N, N, N, N, N | 4, None |
| c240_mode_sequence | violations | 4.78e-06 | 0.0478 | 0.000207, 0.000207, 7.97e-05, 0.000207, 7.97e-05 | N, N, N, N, N | 5, None |
| c240_pc_off | E_states | 2.17e-05 | 0.0217 | 0.00106, 0.00106, not judged, 0.00106, not judged | N, N, N, N, N | 9, 6 |
| c240_pc_off | E_target | 1.9e-05 | 0.019 | 0.000233, 0.000233, not judged, 0.000233, not judged | N, N, N, N, N | 9, None |
| c240_pc_off | L_efpd | 0.000126 | 0.00126 | 0.000188, 0.000188, 0.000188, 0.000188, 0.000188 | N, N, N, N, N | 12, None |
| c240_pc_off | R | 2.22e-08 | 0.00222 | 5.54e-05, 5.54e-05, 5.54e-05, 5.54e-05, 5.54e-05 | N, N, N, N, N | 14, None |
| c240_pc_off | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_pc_off | cv | 5.96e-06 | 0.0596 | 8.84e-05, 8.84e-05, not judged, 8.84e-05, not judged | N, N, N, N, N | 5, None |
| c240_pc_off | k_stuck | 5.08e-08 | 0.00508 | 0.000254, 0.000254, 0.000254, 0.000254, 0.000254 | N, N, N, N, N | 5, None |
| c240_pc_off | keff | 3.9e-08 | 0.0039 | 0.000195, 0.000195, 0.000195, 0.000195, 0.000195 | N, N, N, N, N | 12, 6 |
| c240_pc_off | keff_rod | 4.49e-08 | 0.00449 | 0.000195, 0.000195, 0.000195, 0.000195, 0.000195 | N, N, N, N, N | 5, 4 |
| c240_pc_off | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_pc_off | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_pc_off | p_haling | 1.85e-07 | 0.00185 | 4.97e-05, 4.97e-05, 4.97e-05, 4.97e-05, 4.97e-05 | N, N, N, N, N | 13, None |
| c240_pc_off | pbpr | 1.65e-06 | 0.0165 | 0.000331, 0.000331, not judged, 0.000331, not judged | N, N, N, N, N | 9, None |
| c240_pc_off | rod_x | 5.81e-07 | 0.000581 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 11, 2 |
| c240_pc_off | rpf_boc | 1.23e-06 | 0.0123 | 0.000707, 0.000707, 0.000707, 0.000707, 0.000707 | N, N, N, N, N | 9, None |
| c240_pc_off | rpf_max | 3.23e-06 | 0.0323 | 0.000331, 0.000331, not judged, 0.000331, not judged | N, N, N, N, N | 9, None |
| c240_pc_off | rpf_states | 6.06e-06 | 0.0606 | 0.00106, 0.00106, not judged, 0.00106, not judged | N, N, N, N, N | 11, 0 |
| c240_pc_off | sdm | 6.34e-08 | 0.00634 | 0.000106, 0.000106, 0.000106, 0.000106, 0.000106 | N, N, N, N, N | 5, None |
| c240_pc_off | shortfall | 0.000126 | 0.00126 | 0.000188, 0.000188, 0.000188, 0.000188, 0.000188 | N, N, N, N, N | 12, None |
| c240_pc_off | violations | 6.34e-06 | 0.0634 | 0.000166, 0.000166, 0.000106, 0.000166, 0.000106 | N, N, N, N, N | 5, None |
| c240_rank_kinf | E_states | 7.9e-06 | 0.0079 | 0.000306, 0.000306, not judged, 0.000306, not judged | N, N, N, N, N | 7, 2 |
| c240_rank_kinf | E_target | 4.9e-06 | 0.0049 | 8.61e-05, 8.61e-05, not judged, 8.61e-05, not judged | N, N, N, N, N | 4, None |
| c240_rank_kinf | L_efpd | 5.79e-05 | 0.000579 | 6.41e-05, 6.41e-05, 6.41e-05, 6.41e-05, 6.41e-05 | N, N, N, N, N | 4, None |
| c240_rank_kinf | R | 1.64e-08 | 0.00164 | 4.09e-05, 4.09e-05, 4.09e-05, 4.09e-05, 4.09e-05 | N, N, N, N, N | 1, None |
| c240_rank_kinf | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_kinf | cv | 5.82e-06 | 0.0582 | 8.6e-05, 8.6e-05, not judged, 8.6e-05, not judged | N, N, N, N, N | 5, None |
| c240_rank_kinf | k_stuck | 5.08e-08 | 0.00508 | 0.000254, 0.000254, 0.000254, 0.000254, 0.000254 | N, N, N, N, N | 5, None |
| c240_rank_kinf | keff | 2.07e-08 | 0.00207 | 0.000104, 0.000104, 0.000104, 0.000104, 0.000104 | N, N, N, N, N | 14, 0 |
| c240_rank_kinf | keff_rod | 2.82e-08 | 0.00282 | 6.8e-05, 6.8e-05, 6.8e-05, 6.8e-05, 6.8e-05 | N, N, N, N, N | 3, 0 |
| c240_rank_kinf | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_kinf | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_rank_kinf | pbpr | 1.18e-06 | 0.0118 | 0.000206, 0.000206, not judged, 0.000206, not judged | N, N, N, N, N | 3, None |
| c240_rank_kinf | rod_x | 8.59e-08 | 8.59e-05 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 13, 4 |
| c240_rank_kinf | rpf_boc | 1.23e-06 | 0.0123 | 0.000707, 0.000707, 0.000707, 0.000707, 0.000707 | N, N, N, N, N | 9, None |
| c240_rank_kinf | rpf_max | 2.31e-06 | 0.0231 | 0.000206, 0.000206, not judged, 0.000206, not judged | N, N, N, N, N | 3, None |
| c240_rank_kinf | rpf_states | 3.84e-06 | 0.0384 | 0.000735, 0.000735, not judged, 0.000735, not judged | N, N, N, N, N | 7, 1 |
| c240_rank_kinf | sdm | 5.67e-08 | 0.00567 | 9.44e-05, 9.44e-05, 9.44e-05, 9.44e-05, 9.44e-05 | N, N, N, N, N | 5, None |
| c240_rank_kinf | shortfall | 5.79e-05 | 0.000579 | 6.41e-05, 6.41e-05, 6.41e-05, 6.41e-05, 6.41e-05 | N, N, N, N, N | 4, None |
| c240_rank_kinf | violations | 5.67e-06 | 0.0567 | 0.000206, 0.000206, 9.44e-05, 0.000206, 9.44e-05 | N, N, N, N, N | 5, None |
| c240_rank_power | E_states | 1.8e-05 | 0.018 | 0.000409, 0.000409, not judged, 0.000409, not judged | N, N, N, N, N | 1, 7 |
| c240_rank_power | E_target | 1.79e-05 | 0.0179 | 0.000243, 0.000243, not judged, 0.000243, not judged | N, N, N, N, N | 1, None |
| c240_rank_power | L_efpd | 0.000151 | 0.00151 | 0.000234, 0.000234, 0.000234, 0.000234, 0.000234 | N, N, N, N, N | 1, None |
| c240_rank_power | R | 2.09e-08 | 0.00209 | 5.22e-05, 5.22e-05, 5.22e-05, 5.22e-05, 5.22e-05 | N, N, N, N, N | 14, None |
| c240_rank_power | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_power | cv | 3.75e-06 | 0.0375 | 5.48e-05, 5.48e-05, not judged, 5.48e-05, not judged | N, N, N, N, N | 17, None |
| c240_rank_power | k_stuck | 5.08e-08 | 0.00508 | 0.000254, 0.000254, 0.000254, 0.000254, 0.000254 | N, N, N, N, N | 5, None |
| c240_rank_power | keff | 5.8e-08 | 0.0058 | 0.00029, 0.00029, 0.00029, 0.00029, 0.00029 | N, N, N, N, N | 1, 6 |
| c240_rank_power | keff_rod | 2.63e-08 | 0.00263 | 0.000123, 0.000123, 0.000123, 0.000123, 0.000123 | N, N, N, N, N | 19, 4 |
| c240_rank_power | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_power | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_rank_power | pbpr | 1.26e-06 | 0.0126 | 0.000149, 0.000149, not judged, 0.000149, not judged | N, N, N, N, N | 4, None |
| c240_rank_power | rod_x | 1.01e-06 | 0.00101 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 19, 5 |
| c240_rank_power | rpf_boc | 1.23e-06 | 0.0123 | 0.000707, 0.000707, 0.000707, 0.000707, 0.000707 | N, N, N, N, N | 9, None |
| c240_rank_power | rpf_max | 2.46e-06 | 0.0246 | 0.000149, 0.000149, not judged, 0.000149, not judged | N, N, N, N, N | 4, None |
| c240_rank_power | rpf_states | 3.89e-06 | 0.0389 | 0.00101, 0.00101, not judged, 0.00101, not judged | N, N, N, N, N | 2, 4 |
| c240_rank_power | sdm | 5.12e-08 | 0.00512 | 8.53e-05, 8.53e-05, 8.53e-05, 8.53e-05, 8.53e-05 | N, N, N, N, N | 5, None |
| c240_rank_power | shortfall | 0.000151 | 0.00151 | 0.000234, 0.000234, 0.000234, 0.000234, 0.000234 | N, N, N, N, N | 1, None |
| c240_rank_power | violations | 3.03e-06 | 0.0303 | 0.000149, 0.000149, 5.06e-05, 0.000149, 5.06e-05 | N, N, N, N, N | 17, None |
| c240_rods_off | E_states | 1.38e-05 | 0.0138 | 0.000707, 0.000707, not judged, 0.000707, not judged | N, N, N, N, N | 1, 6 |
| c240_rods_off | E_target | 1.31e-05 | 0.0131 | 0.00027, 0.00027, not judged, 0.00027, not judged | N, N, N, N, N | 1, None |
| c240_rods_off | L_efpd | 5.67e-05 | 0.000567 | 6.57e-05, 6.57e-05, 6.57e-05, 6.57e-05, 6.57e-05 | N, N, N, N, N | 1, None |
| c240_rods_off | R | 2.04e-08 | 0.00204 | 5.09e-05, 5.09e-05, 5.09e-05, 5.09e-05, 5.09e-05 | N, N, N, N, N | 14, None |
| c240_rods_off | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rods_off | cv | 5.08e-06 | 0.0508 | 7.5e-05, 7.5e-05, not judged, 7.5e-05, not judged | N, N, N, N, N | 5, None |
| c240_rods_off | k_stuck | 5.08e-08 | 0.00508 | 0.000254, 0.000254, 0.000254, 0.000254, 0.000254 | N, N, N, N, N | 5, None |
| c240_rods_off | keff | 2.07e-08 | 0.00207 | 0.000104, 0.000104, 0.000104, 0.000104, 0.000104 | N, N, N, N, N | 14, 0 |
| c240_rods_off | keff_rod | 2.07e-08 | 0.00207 | 0.000104, 0.000104, 0.000104, 0.000104, 0.000104 | N, N, N, N, N | 14, 0 |
| c240_rods_off | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rods_off | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_rods_off | p_haling | 1.85e-07 | 0.00185 | 4.97e-05, 4.97e-05, 4.97e-05, 4.97e-05, 4.97e-05 | N, N, N, N, N | 13, None |
| c240_rods_off | pbpr | 7.8e-07 | 0.0078 | 0.000108, 0.000108, not judged, 0.000108, not judged | N, N, N, N, N | 18, None |
| c240_rods_off | rod_x | 0 | 0 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 0, 0 |
| c240_rods_off | rpf_boc | 1.23e-06 | 0.0123 | 0.000707, 0.000707, 0.000707, 0.000707, 0.000707 | N, N, N, N, N | 9, None |
| c240_rods_off | rpf_max | 1.53e-06 | 0.0153 | 0.000108, 0.000108, not judged, 0.000108, not judged | N, N, N, N, N | 18, None |
| c240_rods_off | rpf_states | 5.93e-06 | 0.0593 | 0.000783, 0.000783, not judged, 0.000783, not judged | N, N, N, N, N | 12, 7 |
| c240_rods_off | sdm | 5.08e-08 | 0.00508 | 8.47e-05, 8.47e-05, 8.47e-05, 8.47e-05, 8.47e-05 | N, N, N, N, N | 5, None |
| c240_rods_off | shortfall | 5.67e-05 | 0.000567 | 6.57e-05, 6.57e-05, 6.57e-05, 6.57e-05, 6.57e-05 | N, N, N, N, N | 1, None |
| c240_rods_off | violations | 5.08e-06 | 0.0508 | 0.000108, 0.000108, 8.47e-05, 0.000108, 8.47e-05 | N, N, N, N, N | 5, None |
| c240_solve_core | flux_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_solve_core | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_solve_core | power_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | E_states | 1.53e-05 | 0.0153 | 0.0012, 0.0012, not judged, 0.0012, not judged | N, N, N, N, N | 6, 6 |
| c560_base | E_target | 1.2e-05 | 0.012 | 0.000235, 0.000235, not judged, 0.000235, not judged | N, N, N, N, N | 6, None |
| c560_base | L_efpd | 0.000158 | 0.00158 | 0.000232, 0.000232, 0.000232, 0.000232, 0.000232 | N, N, N, N, N | 7, None |
| c560_base | R | 2.39e-08 | 0.00239 | 5.98e-05, 5.98e-05, 5.98e-05, 5.98e-05, 5.98e-05 | N, N, N, N, N | 2, None |
| c560_base | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | cv | 5.12e-06 | 0.0512 | 6.74e-05, 6.74e-05, not judged, 6.74e-05, not judged | N, N, N, N, N | 8, None |
| c560_base | k_stuck | 6.26e-08 | 0.00626 | 0.000313, 0.000313, 0.000313, 0.000313, 0.000313 | N, N, N, N, N | 4, None |
| c560_base | keff | 5.24e-08 | 0.00524 | 0.000262, 0.000262, 0.000262, 0.000262, 0.000262 | N, N, N, N, N | 7, 7 |
| c560_base | keff_rod | 9.99e-08 | 0.00999 | 0.000171, 0.000171, 0.000171, 0.000171, 0.000171 | N, N, N, N, N | 0, 5 |
| c560_base | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c560_base | p_haling | 5.42e-07 | 0.00542 | 0.000104, 0.000104, 0.000104, 0.000104, 0.000104 | N, N, N, N, N | 0, None |
| c560_base | pbpr | 5.12e-06 | 0.0512 | 0.000321, 0.000321, not judged, 0.000321, not judged | N, N, N, N, N | 8, None |
| c560_base | rod_x | 1.44e-06 | 0.00144 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 4, 3 |
| c560_base | rpf_boc | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | rpf_max | 1e-05 | 0.1 | 0.000321, 0.000321, not judged, 0.000321, not judged | N, N, N, N, N | 8, None |
| c560_base | rpf_states | 1e-05 | 0.1 | 0.00186, 0.00186, not judged, 0.00186, not judged | N, N, N, N, N | 8, 7 |
| c560_base | sdm | 6.26e-08 | 0.00626 | 0.000104, 0.000104, 0.000104, 0.000104, 0.000104 | N, N, N, N, N | 4, None |
| c560_base | shortfall | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | violations | 5.12e-06 | 0.0512 | 0.000321, 0.000321, 3.51e-05, 0.000321, 3.51e-05 | N, N, N, N, N | 8, None |
| c560_solve_core | flux_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_solve_core | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_solve_core | power_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_base | E_states | 2.35e-05 | 0.0235 | 0.00117, 0.00117, not judged, 0.00117, not judged | N, N, N, N, N | 6, 7 |
| c764_base | E_target | 1.38e-05 | 0.0138 | 0.00042, 0.00042, not judged, 0.00042, not judged | N, N, N, N, N | 6, None |
| c764_base | L_efpd | 0.000155 | 0.00155 | 0.00039, 0.00039, 0.00039, 0.00039, 0.00039 | N, N, N, N, N | 8, None |
| c764_base | R | 2.23e-08 | 0.00223 | 5.57e-05, 5.57e-05, 5.57e-05, 5.57e-05, 5.57e-05 | N, N, N, N, N | 5, None |
| c764_base | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_base | cv | 6.18e-06 | 0.0618 | 8.81e-05, 8.81e-05, not judged, 8.81e-05, not judged | N, N, N, N, N | 10, None |
| c764_base | k_stuck | 3.79e-08 | 0.00379 | 0.000189, 0.000189, 0.000189, 0.000189, 0.000189 | N, N, N, N, N | 9, None |
| c764_base | keff | 8.18e-08 | 0.00818 | 0.000409, 0.000409, 0.000409, 0.000409, 0.000409 | N, N, N, N, N | 6, 7 |
| c764_base | keff_rod | 8.18e-08 | 0.00818 | 0.000409, 0.000409, 0.000409, 0.000409, 0.000409 | N, N, N, N, N | 6, 7 |
| c764_base | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_base | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c764_base | p_haling | 6.3e-07 | 0.0063 | 0.000222, 0.000222, 0.000222, 0.000222, 0.000222 | N, N, N, N, N | 1, None |
| c764_base | pbpr | 4.69e-06 | 0.0469 | 0.000425, 0.000425, not judged, 0.000425, not judged | N, N, N, N, N | 6, None |
| c764_base | rod_x | 1.73e-06 | 0.00173 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 0, 4 |
| c764_base | rpf_boc | 2.56e-06 | 0.0256 | 0.000982, 0.000982, 0.000982, 0.000982, 0.000982 | N, N, N, N, N | 5, None |
| c764_base | rpf_max | 9.18e-06 | 0.0918 | 0.000425, 0.000425, not judged, 0.000425, not judged | N, N, N, N, N | 6, None |
| c764_base | rpf_states | 1.82e-05 | 0.182 | 0.0037, 0.0037, not judged, 0.0037, not judged | N, N, N, N, N | 3, 3 |
| c764_base | sdm | 3.79e-08 | 0.00379 | 6.31e-05, 6.31e-05, 6.31e-05, 6.31e-05, 6.31e-05 | N, N, N, N, N | 9, None |
| c764_base | shortfall | 5.51e-05 | 0.000551 | 0.000117, 0.000117, 0.000117, 0.000117, 0.000117 | N, N, N, N, N | 10, None |
| c764_base | violations | 4.69e-06 | 0.0469 | 0.000425, 0.000425, 3.13e-05, 0.000425, 3.13e-05 | N, N, N, N, N | 6, None |
| c764_solve_core | flux_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_solve_core | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_solve_core | power_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| problem_BWR-cost | c | 7.82e-05 | 0.000782 | 0, 0, 0, 0, 0 | N, N, N, N, N | 12, None |
| problem_BWR-cost | cv | 5.69e-06 | 0.0569 | 0, 0, 0, 0, 0 | N, N, N, N, N | 5, None |
| problem_BWR-cost | s | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| problem_BWR-margin | c | 7.82e-05 | 0.000782 | 0, 0, 0, 0, 0 | N, N, N, N, N | 12, None |
| problem_BWR-margin | cv | 5.69e-06 | 0.0569 | 0, 0, 0, 0, 0 | N, N, N, N, N | 5, None |
| problem_BWR-margin | s | 1.54e-06 | 0.0154 | 0, 0, 0, 0, 0 | N, N, N, N, N | 6, None |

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
| adv_c764 | BWR-cost | 370 | 0.9999 | 1.00 | False |
| adv_c764 | BWR-margin | 370 | 0.9999 | 1.00 | False |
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
