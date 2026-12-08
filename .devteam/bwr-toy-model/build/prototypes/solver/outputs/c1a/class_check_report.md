# Class check report

- Replaced version: `/home/user/ga/.devteam/bwr-toy-model/build/prototypes/v0` (commit 2de313f9fd1ecc6d00c83d6e9f746afc47066b52, MODEL_VERSION None)
- Candidate: `/home/user/ga/.devteam/bwr-toy-model/build/prototypes/solver/c1a` (commit 2de313f9fd1ecc6d00c83d6e9f746afc47066b52, MODEL_VERSION None, float32: False)
- Headline: none chosen: Decision 3 (F-0153, F-0175) is open; see all five

## Verdict under each rodded-output option (7.5 open item, Decision 3)

| Option | Verdict |
|---|---|
| A: rodded outputs at the replaced version's rod positions where the step pattern differs | S |
| B: strict 0.5% on every output as produced | S |
| C: ARO and Haling powers only | S |
| A2: every output at the replaced version's rod positions where the step pattern differs; sensitive loadings against the converged reference | S |
| C2: ARO and Haling powers only, every output at the replaced version's rod positions where the step pattern differs | S |

Class N: False. Not admissible because: nothing. Incomplete: ['cap hits not observable for cases adv_c240, adv_c560, adv_c764, c240_base, c240_fresh_given, c240_mode_sequence, c240_pc_off, c240_rank_kinf, c240_rank_power, c240_rods_off, c560_base, c764_base'].

## Loadings whose search step pattern differs (mode A list)

None.

## Sensitive loadings against the converged reference (mode A2)

Definition: sensitive: smooth gain (uniform +/-delta k-eff shift on every solve of the replaced version, signs that do not flip the loading's step pattern) above threshold class S limits per pcm in rpf_states (0.5% each) or ARO keff (20 pcm each); both signs flipping counts as sensitive (delta 1e-07, threshold 2.0 limits per pcm).

| Case | Loading | Label | gain (limits/pcm) | candidate vs reference (worst ratio, key) | pattern differs from reference | replaced vs reference (worst ratio, key) | replaced: keff (pcm), rpf_states (rel.), L_efpd (EFPD) |
|---|---|---|---|---|---|---|---|
| adv_c560 | 331 | search:hot_rod[1] | 3.78356487703203 | 0.611, rpf_states | False | 0.142, rpf_states | 0.256, 0.000711, 0.00405 (as produced) |
| adv_c560 | 332 | search:hot_rod[2] | 8.824217698624679 | 0.176, rpf_states | False | 0.0935, rpf_states | 0.0706, 0.000467, 0.00118 (as produced) |
| adv_c764 | 191 | random[191] | 2.063301771638525 | 6.23e-07, rpf_states | False | 0.0107, rpf_states | 0.0284, 5.33e-05, 0.000272 (as produced) |
| adv_c764 | 290 | random[290] | 10.664182803262795 | 4.22e-05, rpf_states | False | 0.000537, rpf_states | 0.000614, 2.69e-06, 1.3e-05 (as produced) |
| adv_c764 | 301 | decoupled:centre+diag:all-fresh | 2.965034252309748 | 8.91e-08, rpf_states | False | 0.00376, rpf_states | 0.0468, 1.88e-05, 0.000343 (as produced) |
| adv_c764 | 333 | search:hot_rod[3] | 9.834774816364309 | 0.548, rpf_states | False | 0.00218, rpf_states | 0.000344, 1.09e-05, 0 (as produced) |
| adv_c764 | 334 | search:hot_rod[4] | 2.300953088613526 | 0.00213, rpf_states | False | 0.00064, rpf_states | 0.000478, 3.2e-06, 7.31e-06 (as produced) |
| adv_c764 | 335 | search:hot_rod[5] | 17.759975853269 | 0.787, rpf_states | False | 0.00547, rpf_states | 0.0108, 2.73e-05, 0.000119 (as produced) |
| adv_c764 | 336 | search:hot_rod[6] | 40.401889360844976 | 0.00314, rpf_states | False | 0.000599, rpf_states | 0.000806, 3e-06, 7.39e-06 (as produced) |
| adv_c764 | 337 | search:hot_rod[7] | 2.89731903128038 | 0.00158, rpf_states | False | 0.00343, rpf_states | 0.00437, 1.71e-05, 0.000132 (as produced) |
| adv_c764 | 342 | search:hot_rod[12] | 3.6190547943348985 | 0.00535, rpf_states | False | 0.000677, rpf_states | 0.000364, 3.39e-06, 2.91e-06 (as produced) |
| adv_c764 | 344 | search:hot_rod[14] | 5.537600771573514 | 0.0116, rpf_states | False | 0.00174, rpf_states | 0.000845, 8.68e-06, 3.88e-05 (as produced) |
| adv_c764 | 353 | search:cold[3] | 5.580913332153212 | 0.00267, rpf_states | False | 0.00353, rpf_states | 0.00421, 1.76e-05, 0.00015 (as produced) |
| adv_c764 | 364 | search:cold[14] | 5.667490935051193 | 0.152, rpf_states | False | 0.0358, rpf_states | 0.0549, 0.000179, 0.00111 (as produced) |
| adv_c764 | 368 | search:cold[18] | 9.561260931043353 | 0.33, rpf_states | False | 0.064, rpf_states | 0.00426, 0.00032, 7.41e-05 (as produced) |

## Loadings outside class S, per mode

- A: none
- B: none
- C: none
- A2: none
- C2: none

## Worst output per case and key

| Case | Key | max abs diff | /N ceiling | /S limit (A, B, C, A2, C2) | class (A, B, C, A2, C2) | worst loading, state |
|---|---|---|---|---|---|---|
| adv_c240 | E_states | 4.37e-05 | 0.0437 | 0.000854, 0.000854, not judged, 0.000854, not judged | N, N, N, N, N | 303, 3 |
| adv_c240 | E_target | 1.88e-05 | 0.0188 | 0.000218, 0.000218, not judged, 0.000218, not judged | N, N, N, N, N | 303, None |
| adv_c240 | L_efpd | 4.52e-05 | 0.000452 | 6.4e-05, 6.4e-05, 6.4e-05, 6.4e-05, 6.4e-05 | N, N, N, N, N | 303, None |
| adv_c240 | R | 4.02e-08 | 0.00402 | 0.0001, 0.0001, 0.0001, 0.0001, 0.0001 | N, N, N, N, N | 303, None |
| adv_c240 | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c240 | cv | 7.28e-06 | 0.0728 | 0.000112, 0.000112, not judged, 0.000112, not judged | N, N, N, N, N | 349, None |
| adv_c240 | k_stuck | 6.24e-10 | 6.24e-05 | 3.12e-06, 3.12e-06, 3.12e-06, 3.12e-06, 3.12e-06 | N, N, N, N, N | 313, None |
| adv_c240 | keff | 4.19e-08 | 0.00419 | 0.000209, 0.000209, 0.000209, 0.000209, 0.000209 | N, N, N, N, N | 335, 3 |
| adv_c240 | keff_rod | 1.57e-07 | 0.0157 | 5.23e-05, 5.23e-05, 5.23e-05, 5.23e-05, 5.23e-05 | N, N, N, N, N | 349, 3 |
| adv_c240 | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c240 | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| adv_c240 | p_haling | 8.57e-07 | 0.00857 | 0.000311, 0.000311, 0.000311, 0.000311, 0.000311 | N, N, N, N, N | 275, None |
| adv_c240 | pbpr | 7.28e-06 | 0.0728 | 0.00142, 0.00142, not judged, 0.00142, not judged | N, N, N, N, N | 349, None |
| adv_c240 | rod_x | 3.94e-07 | 0.000394 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 349, 2 |
| adv_c240 | rpf_boc | 6.25e-06 | 0.0625 | 0.000799, 0.000799, 0.000799, 0.000799, 0.000799 | N, N, N, N, N | 310, None |
| adv_c240 | rpf_max | 1.42e-05 | 0.142 | 0.00142, 0.00142, not judged, 0.00142, not judged | N, N, N, N, N | 349, None |
| adv_c240 | rpf_states | 2.19e-05 | 0.219 | 0.00307, 0.00307, not judged, 0.00307, not judged | N, N, N, N, N | 303, 5 |
| adv_c240 | sdm | 4.02e-08 | 0.00402 | 6.7e-05, 6.7e-05, 6.7e-05, 6.7e-05, 6.7e-05 | N, N, N, N, N | 303, None |
| adv_c240 | shortfall | 4.52e-05 | 0.000452 | 6.4e-05, 6.4e-05, 6.4e-05, 6.4e-05, 6.4e-05 | N, N, N, N, N | 303, None |
| adv_c240 | violations | 7.28e-06 | 0.0728 | 0.00142, 0.00142, 5.95e-06, 0.00142, 5.95e-06 | N, N, N, N, N | 349, None |
| adv_c560 | E_states | 0.00637 | 6.37 | 0.0698, 0.0698, not judged, 0.0911, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 331, 4 |
| adv_c560 | E_target | 0.00309 | 3.09 | 0.0288, 0.0288, not judged, 0.0376, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 331, None |
| adv_c560 | L_efpd | 0.0133 | 0.133 | 0.0354, 0.0354, 0.0354, 0.0463, 0.0354 | N, N, N, N, N | 331, None |
| adv_c560 | R | 6.01e-07 | 0.0601 | 0.0015, 0.0015, 0.0015, 0.00198, 0.0015 | N, N, N, N, N | 331, None |
| adv_c560 | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c560 | cv | 0.000257 | 2.57 | 0.00362, 0.00362, not judged, 0.00472, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 331, None |
| adv_c560 | k_stuck | 1.01e-09 | 0.000101 | 5.07e-06, 5.07e-06, 5.07e-06, 5.07e-06, 5.07e-06 | N, N, N, N, N | 353, None |
| adv_c560 | keff | 8.41e-06 | 0.841 | 0.0421, 0.0421, 0.0421, 0.0549, 0.0421 | N, N, N, N, N | 331, 7 |
| adv_c560 | keff_rod | 8.41e-06 | 0.841 | 0.0421, 0.0421, 0.0421, 0.0549, 0.0421 | N, N, N, N, N | 331, 7 |
| adv_c560 | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c560 | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| adv_c560 | p_haling | 1.76e-06 | 0.0176 | 0.000258, 0.000258, 0.000258, 0.000258, 0.000258 | N, N, N, N, N | 303, None |
| adv_c560 | pbpr | 0.000257 | 2.57 | 0.0236, 0.0236, not judged, 0.0308, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 331, None |
| adv_c560 | rod_x | 4.98e-05 | 0.0498 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 331, 5 |
| adv_c560 | rpf_boc | 2.69e-05 | 0.269 | 0.00237, 0.00237, 0.00237, 0.00237, 0.00237 | N, N, N, N, N | 316, None |
| adv_c560 | rpf_max | 0.000502 | 5.02 | 0.0236, 0.0236, not judged, 0.0308, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 331, None |
| adv_c560 | rpf_states | 0.00509 | 50.9 | 0.469, 0.469, not judged, 0.611, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 331, 3 |
| adv_c560 | sdm | 6.01e-07 | 0.0601 | 0.001, 0.001, 0.001, 0.00132, 0.001 | N, N, N, N, N | 331, None |
| adv_c560 | shortfall | 0.000524 | 0.00524 | 0.000828, 0.000828, 0.000828, 0.000828, 0.000828 | N, N, N, N, N | 316, None |
| adv_c560 | violations | 0.000257 | 2.57 | 0.0236, 0.0236, 2.37e-05, 0.0308, 2.37e-05 | S, S, S, S, S | 331, None |
| adv_c764 | E_states | 0.0121 | 12.1 | 0.104, 0.104, not judged, 0.104, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 335, 3 |
| adv_c764 | E_target | 0.00579 | 5.79 | 0.0423, 0.0423, not judged, 0.0426, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 335, None |
| adv_c764 | L_efpd | 0.016 | 0.16 | 0.0214, 0.0214, 0.0214, 0.0216, 0.0214 | N, N, N, N, N | 335, None |
| adv_c764 | R | 1.49e-06 | 0.149 | 0.00374, 0.00374, 0.00374, 0.00376, 0.00374 | N, N, N, N, N | 335, None |
| adv_c764 | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c764 | cv | 0.00606 | 60.6 | 0.0764, 0.0764, not judged, 0.0769, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 335, None |
| adv_c764 | k_stuck | 2.71e-09 | 0.000271 | 1.36e-05, 1.36e-05, 1.36e-05, 8.29e-06, 1.36e-05 | N, N, N, N, N | 353, None |
| adv_c764 | keff | 1.86e-05 | 1.86 | 0.093, 0.093, 0.093, 0.0935, 0.093 | S, S, S, S, S | 335, 5 |
| adv_c764 | keff_rod | 1.53e-05 | 1.53 | 0.0157, 0.0157, 0.0157, 0.0158, 0.0157 | S, S, S, S, S | 335, 6 |
| adv_c764 | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c764 | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| adv_c764 | p_haling | 2.36e-06 | 0.0236 | 0.000392, 0.000392, 0.000392, 0.000392, 0.000392 | N, N, N, N, N | 338, None |
| adv_c764 | pbpr | 0.00606 | 60.6 | 0.314, 0.314, not judged, 0.316, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 335, None |
| adv_c764 | rod_x | 0.00024 | 0.24 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 335, 2 |
| adv_c764 | rpf_boc | 4.13e-05 | 0.413 | 0.00347, 0.00347, 0.00347, 0.00347, 0.00347 | N, N, N, N, N | 312, None |
| adv_c764 | rpf_max | 0.0119 | 119 | 0.314, 0.314, not judged, 0.316, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 335, None |
| adv_c764 | rpf_states | 0.0119 | 119 | 0.782, 0.782, not judged, 0.787, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 335, 2 |
| adv_c764 | sdm | 1.49e-06 | 0.149 | 0.00249, 0.00249, 0.00249, 0.00251, 0.00249 | N, N, N, N, N | 335, None |
| adv_c764 | shortfall | 0.00456 | 0.0456 | 0.00504, 0.00504, 0.00504, 0.00504, 0.00504 | N, N, N, N, N | 361, None |
| adv_c764 | violations | 0.00606 | 60.6 | 0.314, 0.314, 0.000146, 0.316, 0.000146 | S, S, S, S, S | 335, None |
| c240_base | E_states | 1.49e-05 | 0.0149 | 0.000625, 0.000625, not judged, 0.000625, not judged | N, N, N, N, N | 12, 4 |
| c240_base | E_target | 1.05e-05 | 0.0105 | 0.000163, 0.000163, not judged, 0.000163, not judged | N, N, N, N, N | 12, None |
| c240_base | L_efpd | 7.56e-05 | 0.000756 | 0.000127, 0.000127, 0.000127, 0.000127, 0.000127 | N, N, N, N, N | 16, None |
| c240_base | R | 8.4e-09 | 0.00084 | 2.1e-05, 2.1e-05, 2.1e-05, 2.1e-05, 2.1e-05 | N, N, N, N, N | 17, None |
| c240_base | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_base | cv | 1.49e-06 | 0.0149 | 2.22e-05, 2.22e-05, not judged, 2.22e-05, not judged | N, N, N, N, N | 16, None |
| c240_base | k_stuck | 1.04e-08 | 0.00104 | 5.18e-05, 5.18e-05, 5.18e-05, 5.18e-05, 5.18e-05 | N, N, N, N, N | 8, None |
| c240_base | keff | 3.2e-08 | 0.0032 | 0.00016, 0.00016, 0.00016, 0.00016, 0.00016 | N, N, N, N, N | 16, 5 |
| c240_base | keff_rod | 5.39e-08 | 0.00539 | 6.64e-05, 6.64e-05, 6.64e-05, 6.64e-05, 6.64e-05 | N, N, N, N, N | 16, 3 |
| c240_base | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_base | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_base | p_haling | 4.61e-06 | 0.0461 | 0.00152, 0.00152, 0.00152, 0.00152, 0.00152 | N, N, N, N, N | 4, None |
| c240_base | pbpr | 1.19e-06 | 0.0119 | 0.000163, 0.000163, not judged, 0.000163, not judged | N, N, N, N, N | 16, None |
| c240_base | rod_x | 4.11e-07 | 0.000411 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 16, 3 |
| c240_base | rpf_boc | 6.28e-07 | 0.00628 | 0.000229, 0.000229, 0.000229, 0.000229, 0.000229 | N, N, N, N, N | 13, None |
| c240_base | rpf_max | 2.32e-06 | 0.0232 | 0.000163, 0.000163, not judged, 0.000163, not judged | N, N, N, N, N | 16, None |
| c240_base | rpf_states | 5.11e-06 | 0.0511 | 0.00121, 0.00121, not judged, 0.00121, not judged | N, N, N, N, N | 12, 3 |
| c240_base | sdm | 1.22e-08 | 0.00122 | 2.03e-05, 2.03e-05, 2.03e-05, 2.03e-05, 2.03e-05 | N, N, N, N, N | 5, None |
| c240_base | shortfall | 7.56e-05 | 0.000756 | 0.000127, 0.000127, 0.000127, 0.000127, 0.000127 | N, N, N, N, N | 16, None |
| c240_base | violations | 1.22e-06 | 0.0122 | 0.000163, 0.000163, 2.03e-05, 0.000163, 2.03e-05 | N, N, N, N, N | 5, None |
| c240_fresh_given | E_states | 2.53e-05 | 0.0253 | 0.000972, 0.000972, not judged, 0.000972, not judged | N, N, N, N, N | 0, 3 |
| c240_fresh_given | E_target | 1.58e-05 | 0.0158 | 0.000198, 0.000198, not judged, 0.000198, not judged | N, N, N, N, N | 0, None |
| c240_fresh_given | L_efpd | 0.00019 | 0.0019 | 0.000222, 0.000222, 0.000222, 0.000222, 0.000222 | N, N, N, N, N | 0, None |
| c240_fresh_given | R | 2.34e-09 | 0.000234 | 5.85e-06, 5.85e-06, 5.85e-06, 5.85e-06, 5.85e-06 | N, N, N, N, N | 0, None |
| c240_fresh_given | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_fresh_given | cv | 4.14e-06 | 0.0414 | 6.24e-05, 6.24e-05, not judged, 6.24e-05, not judged | N, N, N, N, N | 0, None |
| c240_fresh_given | k_stuck | 1.54e-09 | 0.000154 | 7.69e-06, 7.69e-06, 7.69e-06, 7.69e-06, 7.69e-06 | N, N, N, N, N | 0, None |
| c240_fresh_given | keff | 6.25e-08 | 0.00625 | 0.000313, 0.000313, 0.000313, 0.000313, 0.000313 | N, N, N, N, N | 0, 6 |
| c240_fresh_given | keff_rod | 1.34e-07 | 0.0134 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, 7 |
| c240_fresh_given | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_fresh_given | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_fresh_given | p_haling | 1.65e-06 | 0.0165 | 0.00073, 0.00073, 0.00073, 0.00073, 0.00073 | N, N, N, N, N | 0, None |
| c240_fresh_given | pbpr | 3.75e-06 | 0.0375 | 0.000595, 0.000595, not judged, 0.000595, not judged | N, N, N, N, N | 0, None |
| c240_fresh_given | rod_x | 5.11e-07 | 0.000511 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 0, 7 |
| c240_fresh_given | rpf_boc | 9.52e-07 | 0.00952 | 0.000112, 0.000112, 0.000112, 0.000112, 0.000112 | N, N, N, N, N | 0, None |
| c240_fresh_given | rpf_max | 7.33e-06 | 0.0733 | 0.000595, 0.000595, not judged, 0.000595, not judged | N, N, N, N, N | 0, None |
| c240_fresh_given | rpf_states | 7.33e-06 | 0.0733 | 0.00135, 0.00135, not judged, 0.00135, not judged | N, N, N, N, N | 0, 7 |
| c240_fresh_given | sdm | 3.88e-09 | 0.000388 | 6.46e-06, 6.46e-06, 6.46e-06, 6.46e-06, 6.46e-06 | N, N, N, N, N | 0, None |
| c240_fresh_given | shortfall | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_fresh_given | violations | 3.75e-06 | 0.0375 | 0.000595, 0.000595, 6.46e-06, 0.000595, 6.46e-06 | N, N, N, N, N | 0, None |
| c240_mode_sequence | E_states | 1.4e-05 | 0.014 | 0.000623, 0.000623, not judged, 0.000623, not judged | N, N, N, N, N | 12, 3 |
| c240_mode_sequence | E_target | 8.99e-06 | 0.00899 | 0.000138, 0.000138, not judged, 0.000138, not judged | N, N, N, N, N | 16, None |
| c240_mode_sequence | L_efpd | 4.85e-05 | 0.000485 | 8.86e-05, 8.86e-05, 8.86e-05, 8.86e-05, 8.86e-05 | N, N, N, N, N | 16, None |
| c240_mode_sequence | R | 4.58e-09 | 0.000458 | 1.14e-05, 1.14e-05, 1.14e-05, 1.14e-05, 1.14e-05 | N, N, N, N, N | 15, None |
| c240_mode_sequence | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_mode_sequence | cv | 1.38e-06 | 0.0138 | 2.06e-05, 2.06e-05, not judged, 2.06e-05, not judged | N, N, N, N, N | 5, None |
| c240_mode_sequence | k_stuck | 1.04e-08 | 0.00104 | 5.18e-05, 5.18e-05, 5.18e-05, 5.18e-05, 5.18e-05 | N, N, N, N, N | 8, None |
| c240_mode_sequence | keff | 2.6e-08 | 0.0026 | 0.00013, 0.00013, 0.00013, 0.00013, 0.00013 | N, N, N, N, N | 16, 5 |
| c240_mode_sequence | keff_rod | 3.28e-08 | 0.00328 | 4.44e-05, 4.44e-05, 4.44e-05, 4.44e-05, 4.44e-05 | N, N, N, N, N | 8, 3 |
| c240_mode_sequence | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_mode_sequence | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_mode_sequence | p_haling | 4.61e-06 | 0.0461 | 0.00152, 0.00152, 0.00152, 0.00152, 0.00152 | N, N, N, N, N | 4, None |
| c240_mode_sequence | pbpr | 1.21e-06 | 0.0121 | 0.000147, 0.000147, not judged, 0.000147, not judged | N, N, N, N, N | 16, None |
| c240_mode_sequence | rod_x | 2.07e-06 | 0.00207 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 11, 1 |
| c240_mode_sequence | rpf_boc | 6.28e-07 | 0.00628 | 0.000229, 0.000229, 0.000229, 0.000229, 0.000229 | N, N, N, N, N | 13, None |
| c240_mode_sequence | rpf_max | 2.37e-06 | 0.0237 | 0.000147, 0.000147, not judged, 0.000147, not judged | N, N, N, N, N | 16, None |
| c240_mode_sequence | rpf_states | 6.24e-06 | 0.0624 | 0.00106, 0.00106, not judged, 0.00106, not judged | N, N, N, N, N | 16, 2 |
| c240_mode_sequence | sdm | 1.07e-08 | 0.00107 | 1.78e-05, 1.78e-05, 1.78e-05, 1.78e-05, 1.78e-05 | N, N, N, N, N | 5, None |
| c240_mode_sequence | shortfall | 4.85e-05 | 0.000485 | 8.86e-05, 8.86e-05, 8.86e-05, 8.86e-05, 8.86e-05 | N, N, N, N, N | 16, None |
| c240_mode_sequence | violations | 1.21e-06 | 0.0121 | 0.000147, 0.000147, 1.78e-05, 0.000147, 1.78e-05 | N, N, N, N, N | 16, None |
| c240_pc_off | E_states | 1.49e-05 | 0.0149 | 0.000625, 0.000625, not judged, 0.000625, not judged | N, N, N, N, N | 15, 5 |
| c240_pc_off | E_target | 1.32e-05 | 0.0132 | 0.000141, 0.000141, not judged, 0.000141, not judged | N, N, N, N, N | 0, None |
| c240_pc_off | L_efpd | 0.000143 | 0.00143 | 0.000164, 0.000164, 0.000164, 0.000164, 0.000164 | N, N, N, N, N | 0, None |
| c240_pc_off | R | 6.92e-09 | 0.000692 | 1.73e-05, 1.73e-05, 1.73e-05, 1.73e-05, 1.73e-05 | N, N, N, N, N | 0, None |
| c240_pc_off | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_pc_off | cv | 1.44e-06 | 0.0144 | 2.14e-05, 2.14e-05, not judged, 2.14e-05, not judged | N, N, N, N, N | 5, None |
| c240_pc_off | k_stuck | 1.04e-08 | 0.00104 | 5.18e-05, 5.18e-05, 5.18e-05, 5.18e-05, 5.18e-05 | N, N, N, N, N | 8, None |
| c240_pc_off | keff | 3.65e-08 | 0.00365 | 0.000183, 0.000183, 0.000183, 0.000183, 0.000183 | N, N, N, N, N | 12, 4 |
| c240_pc_off | keff_rod | 3.25e-08 | 0.00325 | 0.000162, 0.000162, 0.000162, 0.000162, 0.000162 | N, N, N, N, N | 12, 6 |
| c240_pc_off | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_pc_off | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_pc_off | p_haling | 4.61e-06 | 0.0461 | 0.00152, 0.00152, 0.00152, 0.00152, 0.00152 | N, N, N, N, N | 4, None |
| c240_pc_off | pbpr | 1.46e-06 | 0.0146 | 0.000176, 0.000176, not judged, 0.000176, not judged | N, N, N, N, N | 11, None |
| c240_pc_off | rod_x | 3.37e-07 | 0.000337 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 7, 3 |
| c240_pc_off | rpf_boc | 6.28e-07 | 0.00628 | 0.000229, 0.000229, 0.000229, 0.000229, 0.000229 | N, N, N, N, N | 13, None |
| c240_pc_off | rpf_max | 2.85e-06 | 0.0285 | 0.000176, 0.000176, not judged, 0.000176, not judged | N, N, N, N, N | 11, None |
| c240_pc_off | rpf_states | 3.73e-06 | 0.0373 | 0.000935, 0.000935, not judged, 0.000935, not judged | N, N, N, N, N | 7, 3 |
| c240_pc_off | sdm | 1.38e-08 | 0.00138 | 2.3e-05, 2.3e-05, 2.3e-05, 2.3e-05, 2.3e-05 | N, N, N, N, N | 5, None |
| c240_pc_off | shortfall | 0.000109 | 0.00109 | 0.000164, 0.000164, 0.000164, 0.000164, 0.000164 | N, N, N, N, N | 12, None |
| c240_pc_off | violations | 1.46e-06 | 0.0146 | 0.000176, 0.000176, 2.3e-05, 0.000176, 2.3e-05 | N, N, N, N, N | 11, None |
| c240_rank_kinf | E_states | 1.14e-05 | 0.0114 | 0.000373, 0.000373, not judged, 0.000373, not judged | N, N, N, N, N | 3, 4 |
| c240_rank_kinf | E_target | 5.32e-06 | 0.00532 | 8.93e-05, 8.93e-05, not judged, 8.93e-05, not judged | N, N, N, N, N | 20, None |
| c240_rank_kinf | L_efpd | 2.51e-05 | 0.000251 | 2.86e-05, 2.86e-05, 2.86e-05, 2.86e-05, 2.86e-05 | N, N, N, N, N | 20, None |
| c240_rank_kinf | R | 1.86e-08 | 0.00186 | 4.65e-05, 4.65e-05, 4.65e-05, 4.65e-05, 4.65e-05 | N, N, N, N, N | 12, None |
| c240_rank_kinf | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_kinf | cv | 1.41e-06 | 0.0141 | 2.09e-05, 2.09e-05, not judged, 2.09e-05, not judged | N, N, N, N, N | 5, None |
| c240_rank_kinf | k_stuck | 1.04e-08 | 0.00104 | 5.18e-05, 5.18e-05, 5.18e-05, 5.18e-05, 5.18e-05 | N, N, N, N, N | 8, None |
| c240_rank_kinf | keff | 2.49e-08 | 0.00249 | 0.000125, 0.000125, 0.000125, 0.000125, 0.000125 | N, N, N, N, N | 3, 3 |
| c240_rank_kinf | keff_rod | 1.8e-08 | 0.0018 | 2.64e-05, 2.64e-05, 2.64e-05, 2.64e-05, 2.64e-05 | N, N, N, N, N | 3, 2 |
| c240_rank_kinf | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_kinf | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_rank_kinf | pbpr | 3.06e-07 | 0.00306 | 5.34e-05, 5.34e-05, not judged, 5.34e-05, not judged | N, N, N, N, N | 3, None |
| c240_rank_kinf | rod_x | 8.39e-08 | 8.39e-05 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 3, 3 |
| c240_rank_kinf | rpf_boc | 9.82e-07 | 0.00982 | 0.00019, 0.00019, 0.00019, 0.00019, 0.00019 | N, N, N, N, N | 0, None |
| c240_rank_kinf | rpf_max | 5.98e-07 | 0.00598 | 5.34e-05, 5.34e-05, not judged, 5.34e-05, not judged | N, N, N, N, N | 3, None |
| c240_rank_kinf | rpf_states | 4.8e-06 | 0.048 | 0.00106, 0.00106, not judged, 0.00106, not judged | N, N, N, N, N | 20, 5 |
| c240_rank_kinf | sdm | 1.59e-08 | 0.00159 | 2.65e-05, 2.65e-05, 2.65e-05, 2.65e-05, 2.65e-05 | N, N, N, N, N | 12, None |
| c240_rank_kinf | shortfall | 2.51e-05 | 0.000251 | 2.86e-05, 2.86e-05, 2.86e-05, 2.86e-05, 2.86e-05 | N, N, N, N, N | 20, None |
| c240_rank_kinf | violations | 1.12e-06 | 0.0112 | 5.34e-05, 5.34e-05, 1.86e-05, 5.34e-05, 1.86e-05 | N, N, N, N, N | 5, None |
| c240_rank_power | E_states | 1.83e-05 | 0.0183 | 0.000851, 0.000851, not judged, 0.000851, not judged | N, N, N, N, N | 11, 2 |
| c240_rank_power | E_target | 7.12e-06 | 0.00712 | 0.000127, 0.000127, not judged, 0.000127, not judged | N, N, N, N, N | 11, None |
| c240_rank_power | L_efpd | 6.24e-05 | 0.000624 | 7.67e-05, 7.67e-05, 7.67e-05, 7.67e-05, 7.67e-05 | N, N, N, N, N | 0, None |
| c240_rank_power | R | 1.01e-08 | 0.00101 | 2.52e-05, 2.52e-05, 2.52e-05, 2.52e-05, 2.52e-05 | N, N, N, N, N | 11, None |
| c240_rank_power | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_power | cv | 2.25e-06 | 0.0225 | 3.4e-05, 3.4e-05, not judged, 3.4e-05, not judged | N, N, N, N, N | 0, None |
| c240_rank_power | k_stuck | 1.04e-08 | 0.00104 | 5.18e-05, 5.18e-05, 5.18e-05, 5.18e-05, 5.18e-05 | N, N, N, N, N | 8, None |
| c240_rank_power | keff | 3.26e-08 | 0.00326 | 0.000163, 0.000163, 0.000163, 0.000163, 0.000163 | N, N, N, N, N | 5, 5 |
| c240_rank_power | keff_rod | 7.7e-08 | 0.0077 | 3.39e-05, 3.39e-05, 3.39e-05, 3.39e-05, 3.39e-05 | N, N, N, N, N | 0, 1 |
| c240_rank_power | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_power | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_rank_power | pbpr | 1.11e-06 | 0.0111 | 0.000179, 0.000179, not judged, 0.000179, not judged | N, N, N, N, N | 0, None |
| c240_rank_power | rod_x | 3.5e-07 | 0.00035 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 0, 0 |
| c240_rank_power | rpf_boc | 9.82e-07 | 0.00982 | 0.00019, 0.00019, 0.00019, 0.00019, 0.00019 | N, N, N, N, N | 0, None |
| c240_rank_power | rpf_max | 2.17e-06 | 0.0217 | 0.000179, 0.000179, not judged, 0.000179, not judged | N, N, N, N, N | 0, None |
| c240_rank_power | rpf_states | 5.23e-06 | 0.0523 | 0.000849, 0.000849, not judged, 0.000849, not judged | N, N, N, N, N | 11, 1 |
| c240_rank_power | sdm | 1.14e-08 | 0.00114 | 1.9e-05, 1.9e-05, 1.9e-05, 1.9e-05, 1.9e-05 | N, N, N, N, N | 0, None |
| c240_rank_power | shortfall | 3.99e-05 | 0.000399 | 7.67e-05, 7.67e-05, 7.67e-05, 7.67e-05, 7.67e-05 | N, N, N, N, N | 5, None |
| c240_rank_power | violations | 1.14e-06 | 0.0114 | 0.000179, 0.000179, 1.9e-05, 0.000179, 1.9e-05 | N, N, N, N, N | 0, None |
| c240_rods_off | E_states | 4.44e-06 | 0.00444 | 0.000229, 0.000229, not judged, 0.000229, not judged | N, N, N, N, N | 12, 3 |
| c240_rods_off | E_target | 2.34e-06 | 0.00234 | 6.7e-05, 6.7e-05, not judged, 6.7e-05, not judged | N, N, N, N, N | 18, None |
| c240_rods_off | L_efpd | 2.02e-05 | 0.000202 | 2.39e-05, 2.39e-05, 2.39e-05, 2.39e-05, 2.39e-05 | N, N, N, N, N | 12, None |
| c240_rods_off | R | 1.83e-08 | 0.00183 | 4.57e-05, 4.57e-05, 4.57e-05, 4.57e-05, 4.57e-05 | N, N, N, N, N | 12, None |
| c240_rods_off | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rods_off | cv | 9.26e-07 | 0.00926 | 1.37e-05, 1.37e-05, not judged, 1.37e-05, not judged | N, N, N, N, N | 5, None |
| c240_rods_off | k_stuck | 1.04e-08 | 0.00104 | 5.18e-05, 5.18e-05, 5.18e-05, 5.18e-05, 5.18e-05 | N, N, N, N, N | 8, None |
| c240_rods_off | keff | 1.6e-08 | 0.0016 | 7.99e-05, 7.99e-05, 7.99e-05, 7.99e-05, 7.99e-05 | N, N, N, N, N | 12, 2 |
| c240_rods_off | keff_rod | 1.6e-08 | 0.0016 | 7.99e-05, 7.99e-05, 7.99e-05, 7.99e-05, 7.99e-05 | N, N, N, N, N | 12, 2 |
| c240_rods_off | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rods_off | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_rods_off | p_haling | 4.61e-06 | 0.0461 | 0.00152, 0.00152, 0.00152, 0.00152, 0.00152 | N, N, N, N, N | 4, None |
| c240_rods_off | pbpr | 4.67e-07 | 0.00467 | 6.47e-05, 6.47e-05, not judged, 6.47e-05, not judged | N, N, N, N, N | 18, None |
| c240_rods_off | rod_x | 0 | 0 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 0, 0 |
| c240_rods_off | rpf_boc | 6.28e-07 | 0.00628 | 0.000229, 0.000229, 0.000229, 0.000229, 0.000229 | N, N, N, N, N | 13, None |
| c240_rods_off | rpf_max | 9.13e-07 | 0.00913 | 6.47e-05, 6.47e-05, not judged, 6.47e-05, not judged | N, N, N, N, N | 18, None |
| c240_rods_off | rpf_states | 3.02e-06 | 0.0302 | 0.000368, 0.000368, not judged, 0.000368, not judged | N, N, N, N, N | 16, 6 |
| c240_rods_off | sdm | 1.56e-08 | 0.00156 | 2.6e-05, 2.6e-05, 2.6e-05, 2.6e-05, 2.6e-05 | N, N, N, N, N | 12, None |
| c240_rods_off | shortfall | 2.02e-05 | 0.000202 | 2.39e-05, 2.39e-05, 2.39e-05, 2.39e-05, 2.39e-05 | N, N, N, N, N | 12, None |
| c240_rods_off | violations | 9.05e-07 | 0.00905 | 6.47e-05, 6.47e-05, 1.51e-05, 6.47e-05, 1.51e-05 | N, N, N, N, N | 5, None |
| c240_solve_core | flux_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_solve_core | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_solve_core | power_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | E_states | 4.1e-05 | 0.041 | 0.00238, 0.00238, not judged, 0.00238, not judged | N, N, N, N, N | 8, 1 |
| c560_base | E_target | 2.35e-05 | 0.0235 | 0.000429, 0.000429, not judged, 0.000429, not judged | N, N, N, N, N | 5, None |
| c560_base | L_efpd | 0.000217 | 0.00217 | 0.000318, 0.000318, 0.000318, 0.000318, 0.000318 | N, N, N, N, N | 7, None |
| c560_base | R | 3.37e-08 | 0.00337 | 8.43e-05, 8.43e-05, 8.43e-05, 8.43e-05, 8.43e-05 | N, N, N, N, N | 10, None |
| c560_base | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | cv | 1.42e-05 | 0.142 | 0.000206, 0.000206, not judged, 0.000206, not judged | N, N, N, N, N | 5, None |
| c560_base | k_stuck | 8.33e-09 | 0.000833 | 4.17e-05, 4.17e-05, 4.17e-05, 4.17e-05, 4.17e-05 | N, N, N, N, N | 8, None |
| c560_base | keff | 7.04e-08 | 0.00704 | 0.000352, 0.000352, 0.000352, 0.000352, 0.000352 | N, N, N, N, N | 7, 7 |
| c560_base | keff_rod | 1.85e-07 | 0.0185 | 0.000195, 0.000195, 0.000195, 0.000195, 0.000195 | N, N, N, N, N | 6, 1 |
| c560_base | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c560_base | p_haling | 5.59e-06 | 0.0559 | 0.0015, 0.0015, 0.0015, 0.0015, 0.0015 | N, N, N, N, N | 7, None |
| c560_base | pbpr | 1.42e-05 | 0.142 | 0.00157, 0.00157, not judged, 0.00157, not judged | N, N, N, N, N | 5, None |
| c560_base | rod_x | 1.29e-06 | 0.00129 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 1, 3 |
| c560_base | rpf_boc | 7.26e-06 | 0.0726 | 0.00184, 0.00184, 0.00184, 0.00184, 0.00184 | N, N, N, N, N | 9, None |
| c560_base | rpf_max | 2.77e-05 | 0.277 | 0.00157, 0.00157, not judged, 0.00157, not judged | N, N, N, N, N | 5, None |
| c560_base | rpf_states | 2.77e-05 | 0.277 | 0.00413, 0.00413, not judged, 0.00413, not judged | N, N, N, N, N | 5, 5 |
| c560_base | sdm | 3.89e-08 | 0.00389 | 6.49e-05, 6.49e-05, 6.49e-05, 6.49e-05, 6.49e-05 | N, N, N, N, N | 10, None |
| c560_base | shortfall | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | violations | 1.42e-05 | 0.142 | 0.00157, 0.00157, 6.49e-05, 0.00157, 6.49e-05 | N, N, N, N, N | 5, None |
| c560_solve_core | flux_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_solve_core | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_solve_core | power_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_base | E_states | 0.000205 | 0.205 | 0.00375, 0.00375, not judged, 0.00375, not judged | N, N, N, N, N | 4, 2 |
| c764_base | E_target | 7.28e-05 | 0.0728 | 0.000883, 0.000883, not judged, 0.000883, not judged | N, N, N, N, N | 4, None |
| c764_base | L_efpd | 0.000147 | 0.00147 | 0.000327, 0.000327, 0.000327, 0.000327, 0.000327 | N, N, N, N, N | 7, None |
| c764_base | R | 8.41e-08 | 0.00841 | 0.00021, 0.00021, 0.00021, 0.00021, 0.00021 | N, N, N, N, N | 4, None |
| c764_base | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_base | cv | 4.57e-05 | 0.457 | 0.000639, 0.000639, not judged, 0.000639, not judged | N, N, N, N, N | 4, None |
| c764_base | k_stuck | 5.49e-09 | 0.000549 | 2.75e-05, 2.75e-05, 2.75e-05, 2.75e-05, 2.75e-05 | N, N, N, N, N | 6, None |
| c764_base | keff | 8.37e-08 | 0.00837 | 0.000418, 0.000418, 0.000418, 0.000418, 0.000418 | N, N, N, N, N | 4, 2 |
| c764_base | keff_rod | 8.37e-08 | 0.00837 | 0.000352, 0.000352, 0.000352, 0.000352, 0.000352 | N, N, N, N, N | 3, 1 |
| c764_base | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_base | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c764_base | p_haling | 4.05e-07 | 0.00405 | 0.000223, 0.000223, 0.000223, 0.000223, 0.000223 | N, N, N, N, N | 6, None |
| c764_base | pbpr | 3.77e-05 | 0.377 | 0.00327, 0.00327, not judged, 0.00327, not judged | N, N, N, N, N | 4, None |
| c764_base | rod_x | 4.88e-06 | 0.00488 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 4, 2 |
| c764_base | rpf_boc | 4.04e-06 | 0.0404 | 0.0012, 0.0012, 0.0012, 0.0012, 0.0012 | N, N, N, N, N | 6, None |
| c764_base | rpf_max | 7.38e-05 | 0.738 | 0.00327, 0.00327, not judged, 0.00327, not judged | N, N, N, N, N | 4, None |
| c764_base | rpf_states | 0.000205 | 2.05 | 0.0185, 0.0185, not judged, 0.0185, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 4, 2 |
| c764_base | sdm | 7.95e-08 | 0.00795 | 0.000133, 0.000133, 0.000133, 0.000133, 0.000133 | N, N, N, N, N | 4, None |
| c764_base | shortfall | 2.65e-05 | 0.000265 | 6.12e-05, 6.12e-05, 6.12e-05, 6.12e-05, 6.12e-05 | N, N, N, N, N | 9, None |
| c764_base | violations | 3.77e-05 | 0.377 | 0.00327, 0.00327, 0.000133, 0.00327, 0.000133 | N, N, N, N, N | 4, None |
| c764_solve_core | flux_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_solve_core | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_solve_core | power_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| problem_BWR-cost | c | 7.56e-05 | 0.000756 | 0, 0, 0, 0, 0 | N, N, N, N, N | 16, None |
| problem_BWR-cost | cv | 1.49e-06 | 0.0149 | 0, 0, 0, 0, 0 | N, N, N, N, N | 16, None |
| problem_BWR-cost | s | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| problem_BWR-margin | c | 7.56e-05 | 0.000756 | 0, 0, 0, 0, 0 | N, N, N, N, N | 16, None |
| problem_BWR-margin | cv | 1.49e-06 | 0.0149 | 0, 0, 0, 0, 0 | N, N, N, N, N | 16, None |
| problem_BWR-margin | s | 1.19e-06 | 0.0119 | 0, 0, 0, 0, 0 | N, N, N, N, N | 16, None |

## Conditions for both classes

- Cap hits: none; not observable: ['adv_c240', 'adv_c560', 'adv_c764', 'c240_base', 'c240_fresh_given', 'c240_mode_sequence', 'c240_pc_off', 'c240_rank_kinf', 'c240_rank_power', 'c240_rods_off', 'c560_base', 'c764_base']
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

## V-13 on the adversarial set (reported apart; Decision 1)

| Core | Solve type | maps | pass | worst dk | worst max dphi | cap hits |
|---|---|---|---|---|---|---|
| c240 | hot_aro | 370 | True | 5.4e-08 | 1.32e-05 | 0 |
| c240 | hot_rod | 370 | True | 2.96e-08 | 1.78e-05 | 0 |
| c240 | cold | 740 | True | 1.83e-07 | 2.22e-05 | 0 |
| c560 | hot_aro | 370 | True | 7.11e-08 | 2.61e-05 | 0 |
| c560 | hot_rod | 370 | True | 5.92e-08 | 7.81e-05 | 0 |
| c560 | cold | 740 | True | 1.92e-07 | 6.13e-05 | 0 |
| c764 | hot_aro | 370 | True | 4.38e-08 | 3.95e-05 | 0 |
| c764 | hot_rod | 370 | False | 5.8e-08 | 0.000258 | 0 |
| c764 | cold | 740 | True | 2.69e-07 | 8.9e-05 | 0 |

## Notes

- Class S verdicts are provisional until T-M3.4-5 (7.5 table provisional; Decision 3 open).
- Not checked here: CALC-012 rule R2, the existing tests, determinism.
- The V-13 result is reported apart and never changes the class verdict (Decision 1 open).
