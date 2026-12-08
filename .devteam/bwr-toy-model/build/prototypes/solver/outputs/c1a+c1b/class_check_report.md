# Class check report

- Replaced version: `/home/user/ga/.devteam/bwr-toy-model/build/prototypes/v0` (commit 2de313f9fd1ecc6d00c83d6e9f746afc47066b52, MODEL_VERSION None)
- Candidate: `/home/user/ga/.devteam/bwr-toy-model/build/prototypes/solver/c1a+c1b` (commit 2de313f9fd1ecc6d00c83d6e9f746afc47066b52, MODEL_VERSION None, float32: True)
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

Float32 rule (7.5): {'threads1': False, 'threads4': False, 'reversed': False, 'classN_shown': False}

## Loadings whose search step pattern differs (mode A list)

None.

## Sensitive loadings against the converged reference (mode A2)

Definition: sensitive: smooth gain (uniform +/-delta k-eff shift on every solve of the replaced version, signs that do not flip the loading's step pattern) above threshold class S limits per pcm in rpf_states (0.5% each) or ARO keff (20 pcm each); both signs flipping counts as sensitive (delta 1e-07, threshold 2.0 limits per pcm).

| Case | Loading | Label | gain (limits/pcm) | candidate vs reference (worst ratio, key) | pattern differs from reference | replaced vs reference (worst ratio, key) | replaced: keff (pcm), rpf_states (rel.), L_efpd (EFPD) |
|---|---|---|---|---|---|---|---|
| adv_c560 | 331 | search:hot_rod[1] | 3.78356487703203 | 0.594, rpf_states | False | 0.142, rpf_states | 0.256, 0.000711, 0.00405 (as produced) |
| adv_c560 | 332 | search:hot_rod[2] | 8.824217698624679 | 0.19, rpf_states | False | 0.0935, rpf_states | 0.0706, 0.000467, 0.00118 (as produced) |
| adv_c764 | 191 | random[191] | 2.063301771638525 | 0.000296, rpf_states | False | 0.0107, rpf_states | 0.0284, 5.33e-05, 0.000272 (as produced) |
| adv_c764 | 290 | random[290] | 10.664182803262795 | 3.94e-05, rpf_states | False | 0.000537, rpf_states | 0.000614, 2.69e-06, 1.3e-05 (as produced) |
| adv_c764 | 301 | decoupled:centre+diag:all-fresh | 2.965034252309748 | 8.33e-06, rpf_states | False | 0.00376, rpf_states | 0.0468, 1.88e-05, 0.000343 (as produced) |
| adv_c764 | 333 | search:hot_rod[3] | 9.834774816364309 | 0.524, rpf_states | False | 0.00218, rpf_states | 0.000344, 1.09e-05, 0 (as produced) |
| adv_c764 | 334 | search:hot_rod[4] | 2.300953088613526 | 0.00176, rpf_states | False | 0.00064, rpf_states | 0.000478, 3.2e-06, 7.31e-06 (as produced) |
| adv_c764 | 335 | search:hot_rod[5] | 17.759975853269 | 0.785, rpf_states | False | 0.00547, rpf_states | 0.0108, 2.73e-05, 0.000119 (as produced) |
| adv_c764 | 336 | search:hot_rod[6] | 40.401889360844976 | 0.00223, rpf_states | False | 0.000599, rpf_states | 0.000806, 3e-06, 7.39e-06 (as produced) |
| adv_c764 | 337 | search:hot_rod[7] | 2.89731903128038 | 0.00166, rpf_states | False | 0.00343, rpf_states | 0.00437, 1.71e-05, 0.000132 (as produced) |
| adv_c764 | 342 | search:hot_rod[12] | 3.6190547943348985 | 0.00297, rpf_states | False | 0.000677, rpf_states | 0.000364, 3.39e-06, 2.91e-06 (as produced) |
| adv_c764 | 344 | search:hot_rod[14] | 5.537600771573514 | 0.017, rpf_states | False | 0.00174, rpf_states | 0.000845, 8.68e-06, 3.88e-05 (as produced) |
| adv_c764 | 353 | search:cold[3] | 5.580913332153212 | 0.00326, rpf_states | False | 0.00353, rpf_states | 0.00421, 1.76e-05, 0.00015 (as produced) |
| adv_c764 | 364 | search:cold[14] | 5.667490935051193 | 0.148, rpf_states | False | 0.0358, rpf_states | 0.0549, 0.000179, 0.00111 (as produced) |
| adv_c764 | 368 | search:cold[18] | 9.561260931043353 | 0.293, rpf_states | False | 0.064, rpf_states | 0.00426, 0.00032, 7.41e-05 (as produced) |

## Loadings outside class S, per mode

- A: none
- B: none
- C: none
- A2: none
- C2: none

## Worst output per case and key

| Case | Key | max abs diff | /N ceiling | /S limit (A, B, C, A2, C2) | class (A, B, C, A2, C2) | worst loading, state |
|---|---|---|---|---|---|---|
| adv_c240 | E_states | 4.37e-05 | 0.0437 | 0.000861, 0.000861, not judged, 0.000861, not judged | N, N, N, N, N | 303, 3 |
| adv_c240 | E_target | 1.92e-05 | 0.0192 | 0.000237, 0.000237, not judged, 0.000237, not judged | N, N, N, N, N | 303, None |
| adv_c240 | L_efpd | 4.8e-05 | 0.00048 | 6.79e-05, 6.79e-05, 6.79e-05, 6.79e-05, 6.79e-05 | N, N, N, N, N | 303, None |
| adv_c240 | R | 3.99e-08 | 0.00399 | 9.96e-05, 9.96e-05, 9.96e-05, 9.96e-05, 9.96e-05 | N, N, N, N, N | 303, None |
| adv_c240 | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c240 | cv | 6.57e-06 | 0.0657 | 0.000101, 0.000101, not judged, 0.000101, not judged | N, N, N, N, N | 349, None |
| adv_c240 | k_stuck | 5.19e-10 | 5.19e-05 | 2.6e-06, 2.6e-06, 2.6e-06, 2.6e-06, 2.6e-06 | N, N, N, N, N | 313, None |
| adv_c240 | keff | 4.29e-08 | 0.00429 | 0.000215, 0.000215, 0.000215, 0.000215, 0.000215 | N, N, N, N, N | 335, 3 |
| adv_c240 | keff_rod | 9.03e-08 | 0.00903 | 5.57e-05, 5.57e-05, 5.57e-05, 5.57e-05, 5.57e-05 | N, N, N, N, N | 349, 3 |
| adv_c240 | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c240 | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| adv_c240 | p_haling | 7.33e-07 | 0.00733 | 0.00026, 0.00026, 0.00026, 0.00026, 0.00026 | N, N, N, N, N | 275, None |
| adv_c240 | pbpr | 6.93e-06 | 0.0693 | 0.00141, 0.00141, not judged, 0.00141, not judged | N, N, N, N, N | 303, None |
| adv_c240 | rod_x | 2.2e-07 | 0.00022 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 349, 2 |
| adv_c240 | rpf_boc | 6.06e-06 | 0.0606 | 0.000774, 0.000774, 0.000774, 0.000774, 0.000774 | N, N, N, N, N | 310, None |
| adv_c240 | rpf_max | 1.36e-05 | 0.136 | 0.00141, 0.00141, not judged, 0.00141, not judged | N, N, N, N, N | 303, None |
| adv_c240 | rpf_states | 2.19e-05 | 0.219 | 0.00311, 0.00311, not judged, 0.00311, not judged | N, N, N, N, N | 303, 5 |
| adv_c240 | sdm | 3.99e-08 | 0.00399 | 6.64e-05, 6.64e-05, 6.64e-05, 6.64e-05, 6.64e-05 | N, N, N, N, N | 303, None |
| adv_c240 | shortfall | 4.8e-05 | 0.00048 | 6.79e-05, 6.79e-05, 6.79e-05, 6.79e-05, 6.79e-05 | N, N, N, N, N | 303, None |
| adv_c240 | violations | 6.57e-06 | 0.0657 | 0.00128, 0.00128, 5.22e-06, 0.00128, 5.22e-06 | N, N, N, N, N | 349, None |
| adv_c560 | E_states | 0.00613 | 6.13 | 0.0671, 0.0671, not judged, 0.0884, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 331, 4 |
| adv_c560 | E_target | 0.00297 | 2.97 | 0.0278, 0.0278, not judged, 0.0366, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 331, None |
| adv_c560 | L_efpd | 0.0128 | 0.128 | 0.0341, 0.0341, 0.0341, 0.0449, 0.0341 | N, N, N, N, N | 331, None |
| adv_c560 | R | 5.78e-07 | 0.0578 | 0.00145, 0.00145, 0.00145, 0.00192, 0.00145 | N, N, N, N, N | 331, None |
| adv_c560 | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c560 | cv | 0.000247 | 2.47 | 0.00349, 0.00349, not judged, 0.00459, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 331, None |
| adv_c560 | k_stuck | 2.27e-09 | 0.000227 | 1.13e-05, 1.13e-05, 1.13e-05, 1.13e-05, 1.13e-05 | N, N, N, N, N | 328, None |
| adv_c560 | keff | 8.1e-06 | 0.81 | 0.0405, 0.0405, 0.0405, 0.0533, 0.0405 | N, N, N, N, N | 331, 7 |
| adv_c560 | keff_rod | 8.1e-06 | 0.81 | 0.0405, 0.0405, 0.0405, 0.0533, 0.0405 | N, N, N, N, N | 331, 7 |
| adv_c560 | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c560 | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| adv_c560 | p_haling | 1.76e-06 | 0.0176 | 0.000258, 0.000258, 0.000258, 0.000258, 0.000258 | N, N, N, N, N | 303, None |
| adv_c560 | pbpr | 0.000247 | 2.47 | 0.0227, 0.0227, not judged, 0.0299, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 331, None |
| adv_c560 | rod_x | 4.79e-05 | 0.0479 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 331, 5 |
| adv_c560 | rpf_boc | 2.83e-05 | 0.283 | 0.00247, 0.00247, 0.00247, 0.00247, 0.00247 | N, N, N, N, N | 316, None |
| adv_c560 | rpf_max | 0.000483 | 4.83 | 0.0227, 0.0227, not judged, 0.0299, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 331, None |
| adv_c560 | rpf_states | 0.0049 | 49 | 0.451, 0.451, not judged, 0.594, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 331, 3 |
| adv_c560 | sdm | 5.78e-07 | 0.0578 | 0.000964, 0.000964, 0.000964, 0.00128, 0.000964 | N, N, N, N, N | 331, None |
| adv_c560 | shortfall | 0.00051 | 0.0051 | 0.000793, 0.000793, 0.000793, 0.000793, 0.000793 | N, N, N, N, N | 329, None |
| adv_c560 | violations | 0.000247 | 2.47 | 0.0227, 0.0227, 2.5e-05, 0.0299, 2.5e-05 | S, S, S, S, S | 331, None |
| adv_c764 | E_states | 0.0121 | 12.1 | 0.103, 0.103, not judged, 0.104, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 335, 3 |
| adv_c764 | E_target | 0.00578 | 5.78 | 0.0422, 0.0422, not judged, 0.0425, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 335, None |
| adv_c764 | L_efpd | 0.0159 | 0.159 | 0.0214, 0.0214, 0.0214, 0.0216, 0.0214 | N, N, N, N, N | 335, None |
| adv_c764 | R | 1.49e-06 | 0.149 | 0.00373, 0.00373, 0.00373, 0.00376, 0.00373 | N, N, N, N, N | 335, None |
| adv_c764 | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c764 | cv | 0.00604 | 60.4 | 0.0762, 0.0762, not judged, 0.0767, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 335, None |
| adv_c764 | k_stuck | 1.56e-09 | 0.000156 | 7.82e-06, 7.82e-06, 7.82e-06, 7.82e-06, 7.82e-06 | N, N, N, N, N | 358, None |
| adv_c764 | keff | 1.86e-05 | 1.86 | 0.0928, 0.0928, 0.0928, 0.0933, 0.0928 | S, S, S, S, S | 335, 5 |
| adv_c764 | keff_rod | 1.52e-05 | 1.52 | 0.0157, 0.0157, 0.0157, 0.0158, 0.0157 | S, S, S, S, S | 335, 6 |
| adv_c764 | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c764 | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| adv_c764 | p_haling | 3.79e-07 | 0.00379 | 0.000119, 0.000119, 0.000119, 0.000119, 0.000119 | N, N, N, N, N | 338, None |
| adv_c764 | pbpr | 0.00604 | 60.4 | 0.313, 0.313, not judged, 0.315, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 335, None |
| adv_c764 | rod_x | 0.00024 | 0.24 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 335, 2 |
| adv_c764 | rpf_boc | 3.72e-05 | 0.372 | 0.00313, 0.00313, 0.00313, 0.00313, 0.00313 | N, N, N, N, N | 312, None |
| adv_c764 | rpf_max | 0.0118 | 118 | 0.313, 0.313, not judged, 0.315, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 335, None |
| adv_c764 | rpf_states | 0.0118 | 118 | 0.78, 0.78, not judged, 0.785, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 335, 2 |
| adv_c764 | sdm | 1.49e-06 | 0.149 | 0.00248, 0.00248, 0.00248, 0.0025, 0.00248 | N, N, N, N, N | 335, None |
| adv_c764 | shortfall | 0.00488 | 0.0488 | 0.00539, 0.00539, 0.00539, 0.00539, 0.00539 | N, N, N, N, N | 361, None |
| adv_c764 | violations | 0.00604 | 60.4 | 0.313, 0.313, 0.000152, 0.315, 0.000152 | S, S, S, S, S | 335, None |
| c240_base | E_states | 1.37e-05 | 0.0137 | 0.000546, 0.000546, not judged, 0.000546, not judged | N, N, N, N, N | 12, 4 |
| c240_base | E_target | 9.58e-06 | 0.00958 | 0.00015, 0.00015, not judged, 0.00015, not judged | N, N, N, N, N | 12, None |
| c240_base | L_efpd | 6.98e-05 | 0.000698 | 0.000117, 0.000117, 0.000117, 0.000117, 0.000117 | N, N, N, N, N | 16, None |
| c240_base | R | 1.25e-08 | 0.00125 | 3.11e-05, 3.11e-05, 3.11e-05, 3.11e-05, 3.11e-05 | N, N, N, N, N | 16, None |
| c240_base | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_base | cv | 1.44e-06 | 0.0144 | 2.17e-05, 2.17e-05, not judged, 2.17e-05, not judged | N, N, N, N, N | 0, None |
| c240_base | k_stuck | 1.54e-08 | 0.00154 | 7.72e-05, 7.72e-05, 7.72e-05, 7.72e-05, 7.72e-05 | N, N, N, N, N | 15, None |
| c240_base | keff | 2.99e-08 | 0.00299 | 0.00015, 0.00015, 0.00015, 0.00015, 0.00015 | N, N, N, N, N | 16, 5 |
| c240_base | keff_rod | 5.23e-08 | 0.00523 | 5.79e-05, 5.79e-05, 5.79e-05, 5.79e-05, 5.79e-05 | N, N, N, N, N | 16, 3 |
| c240_base | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_base | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_base | p_haling | 1.17e-07 | 0.00117 | 3.86e-05, 3.86e-05, 3.86e-05, 3.86e-05, 3.86e-05 | N, N, N, N, N | 4, None |
| c240_base | pbpr | 1.23e-06 | 0.0123 | 0.000196, 0.000196, not judged, 0.000196, not judged | N, N, N, N, N | 0, None |
| c240_base | rod_x | 2.76e-07 | 0.000276 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 16, 5 |
| c240_base | rpf_boc | 6.73e-07 | 0.00673 | 0.000224, 0.000224, 0.000224, 0.000224, 0.000224 | N, N, N, N, N | 6, None |
| c240_base | rpf_max | 2.41e-06 | 0.0241 | 0.000196, 0.000196, not judged, 0.000196, not judged | N, N, N, N, N | 0, None |
| c240_base | rpf_states | 5.43e-06 | 0.0543 | 0.00121, 0.00121, not judged, 0.00121, not judged | N, N, N, N, N | 16, 1 |
| c240_base | sdm | 1.15e-08 | 0.00115 | 1.92e-05, 1.92e-05, 1.92e-05, 1.92e-05, 1.92e-05 | N, N, N, N, N | 15, None |
| c240_base | shortfall | 6.98e-05 | 0.000698 | 0.000117, 0.000117, 0.000117, 0.000117, 0.000117 | N, N, N, N, N | 16, None |
| c240_base | violations | 1.23e-06 | 0.0123 | 0.000196, 0.000196, 1.92e-05, 0.000196, 1.92e-05 | N, N, N, N, N | 0, None |
| c240_fresh_given | E_states | 1.07e-05 | 0.0107 | 0.000507, 0.000507, not judged, 0.000507, not judged | N, N, N, N, N | 0, 3 |
| c240_fresh_given | E_target | 4.26e-06 | 0.00426 | 5.86e-05, 5.86e-05, not judged, 5.86e-05, not judged | N, N, N, N, N | 0, None |
| c240_fresh_given | L_efpd | 4.81e-05 | 0.000481 | 5.62e-05, 5.62e-05, 5.62e-05, 5.62e-05, 5.62e-05 | N, N, N, N, N | 0, None |
| c240_fresh_given | R | 1.57e-08 | 0.00157 | 3.92e-05, 3.92e-05, 3.92e-05, 3.92e-05, 3.92e-05 | N, N, N, N, N | 0, None |
| c240_fresh_given | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_fresh_given | cv | 1.92e-06 | 0.0192 | 2.89e-05, 2.89e-05, not judged, 2.89e-05, not judged | N, N, N, N, N | 0, None |
| c240_fresh_given | k_stuck | 1.37e-08 | 0.00137 | 6.84e-05, 6.84e-05, 6.84e-05, 6.84e-05, 6.84e-05 | N, N, N, N, N | 0, None |
| c240_fresh_given | keff | 1.15e-08 | 0.00115 | 5.75e-05, 5.75e-05, 5.75e-05, 5.75e-05, 5.75e-05 | N, N, N, N, N | 0, 7 |
| c240_fresh_given | keff_rod | 4.58e-08 | 0.00458 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, 6 |
| c240_fresh_given | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_fresh_given | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_fresh_given | p_haling | 1.62e-07 | 0.00162 | 2.94e-05, 2.94e-05, 2.94e-05, 2.94e-05, 2.94e-05 | N, N, N, N, N | 0, None |
| c240_fresh_given | pbpr | 1.72e-06 | 0.0172 | 0.000273, 0.000273, not judged, 0.000273, not judged | N, N, N, N, N | 0, None |
| c240_fresh_given | rod_x | 3.96e-07 | 0.000396 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 0, 6 |
| c240_fresh_given | rpf_boc | 9.92e-07 | 0.00992 | 0.000116, 0.000116, 0.000116, 0.000116, 0.000116 | N, N, N, N, N | 0, None |
| c240_fresh_given | rpf_max | 3.36e-06 | 0.0336 | 0.000273, 0.000273, not judged, 0.000273, not judged | N, N, N, N, N | 0, None |
| c240_fresh_given | rpf_states | 5.08e-06 | 0.0508 | 0.000787, 0.000787, not judged, 0.000787, not judged | N, N, N, N, N | 0, 4 |
| c240_fresh_given | sdm | 1.99e-09 | 0.000199 | 3.31e-06, 3.31e-06, 3.31e-06, 3.31e-06, 3.31e-06 | N, N, N, N, N | 0, None |
| c240_fresh_given | shortfall | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_fresh_given | violations | 1.72e-06 | 0.0172 | 0.000273, 0.000273, 3.31e-06, 0.000273, 3.31e-06 | N, N, N, N, N | 0, None |
| c240_mode_sequence | E_states | 1.39e-05 | 0.0139 | 0.000623, 0.000623, not judged, 0.000623, not judged | N, N, N, N, N | 12, 3 |
| c240_mode_sequence | E_target | 8.85e-06 | 0.00885 | 0.000139, 0.000139, not judged, 0.000139, not judged | N, N, N, N, N | 1, None |
| c240_mode_sequence | L_efpd | 4.58e-05 | 0.000458 | 8.36e-05, 8.36e-05, 8.36e-05, 8.36e-05, 8.36e-05 | N, N, N, N, N | 16, None |
| c240_mode_sequence | R | 4.68e-09 | 0.000468 | 1.17e-05, 1.17e-05, 1.17e-05, 1.17e-05, 1.17e-05 | N, N, N, N, N | 15, None |
| c240_mode_sequence | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_mode_sequence | cv | 1.41e-06 | 0.0141 | 2.1e-05, 2.1e-05, not judged, 2.1e-05, not judged | N, N, N, N, N | 5, None |
| c240_mode_sequence | k_stuck | 1.54e-08 | 0.00154 | 7.72e-05, 7.72e-05, 7.72e-05, 7.72e-05, 7.72e-05 | N, N, N, N, N | 15, None |
| c240_mode_sequence | keff | 2.49e-08 | 0.00249 | 0.000124, 0.000124, 0.000124, 0.000124, 0.000124 | N, N, N, N, N | 16, 5 |
| c240_mode_sequence | keff_rod | 3.28e-08 | 0.00328 | 4e-05, 4e-05, 4e-05, 4e-05, 4e-05 | N, N, N, N, N | 8, 3 |
| c240_mode_sequence | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_mode_sequence | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_mode_sequence | p_haling | 1.17e-07 | 0.00117 | 3.86e-05, 3.86e-05, 3.86e-05, 3.86e-05, 3.86e-05 | N, N, N, N, N | 4, None |
| c240_mode_sequence | pbpr | 1.12e-06 | 0.0112 | 0.000137, 0.000137, not judged, 0.000137, not judged | N, N, N, N, N | 16, None |
| c240_mode_sequence | rod_x | 2.05e-06 | 0.00205 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 11, 1 |
| c240_mode_sequence | rpf_boc | 6.73e-07 | 0.00673 | 0.000224, 0.000224, 0.000224, 0.000224, 0.000224 | N, N, N, N, N | 6, None |
| c240_mode_sequence | rpf_max | 2.2e-06 | 0.022 | 0.000137, 0.000137, not judged, 0.000137, not judged | N, N, N, N, N | 16, None |
| c240_mode_sequence | rpf_states | 6.09e-06 | 0.0609 | 0.00106, 0.00106, not judged, 0.00106, not judged | N, N, N, N, N | 16, 2 |
| c240_mode_sequence | sdm | 1.1e-08 | 0.0011 | 1.83e-05, 1.83e-05, 1.83e-05, 1.83e-05, 1.83e-05 | N, N, N, N, N | 5, None |
| c240_mode_sequence | shortfall | 4.58e-05 | 0.000458 | 8.36e-05, 8.36e-05, 8.36e-05, 8.36e-05, 8.36e-05 | N, N, N, N, N | 16, None |
| c240_mode_sequence | violations | 1.12e-06 | 0.0112 | 0.000137, 0.000137, 1.83e-05, 0.000137, 1.83e-05 | N, N, N, N, N | 16, None |
| c240_pc_off | E_states | 1.56e-05 | 0.0156 | 0.000546, 0.000546, not judged, 0.000546, not judged | N, N, N, N, N | 15, 5 |
| c240_pc_off | E_target | 8.24e-06 | 0.00824 | 0.000117, 0.000117, not judged, 0.000117, not judged | N, N, N, N, N | 15, None |
| c240_pc_off | L_efpd | 8.14e-05 | 0.000814 | 9.29e-05, 9.29e-05, 9.29e-05, 9.29e-05, 9.29e-05 | N, N, N, N, N | 11, None |
| c240_pc_off | R | 5.45e-09 | 0.000545 | 1.36e-05, 1.36e-05, 1.36e-05, 1.36e-05, 1.36e-05 | N, N, N, N, N | 8, None |
| c240_pc_off | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_pc_off | cv | 1.85e-06 | 0.0185 | 2.71e-05, 2.71e-05, not judged, 2.71e-05, not judged | N, N, N, N, N | 11, None |
| c240_pc_off | k_stuck | 1.54e-08 | 0.00154 | 7.72e-05, 7.72e-05, 7.72e-05, 7.72e-05, 7.72e-05 | N, N, N, N, N | 15, None |
| c240_pc_off | keff | 2.12e-08 | 0.00212 | 0.000106, 0.000106, 0.000106, 0.000106, 0.000106 | N, N, N, N, N | 11, 6 |
| c240_pc_off | keff_rod | 3.01e-08 | 0.00301 | 0.000106, 0.000106, 0.000106, 0.000106, 0.000106 | N, N, N, N, N | 3, 1 |
| c240_pc_off | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_pc_off | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_pc_off | p_haling | 1.17e-07 | 0.00117 | 3.86e-05, 3.86e-05, 3.86e-05, 3.86e-05, 3.86e-05 | N, N, N, N, N | 4, None |
| c240_pc_off | pbpr | 1.46e-06 | 0.0146 | 0.000176, 0.000176, not judged, 0.000176, not judged | N, N, N, N, N | 11, None |
| c240_pc_off | rod_x | 2.46e-07 | 0.000246 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 12, 1 |
| c240_pc_off | rpf_boc | 6.73e-07 | 0.00673 | 0.000224, 0.000224, 0.000224, 0.000224, 0.000224 | N, N, N, N, N | 6, None |
| c240_pc_off | rpf_max | 2.86e-06 | 0.0286 | 0.000176, 0.000176, not judged, 0.000176, not judged | N, N, N, N, N | 11, None |
| c240_pc_off | rpf_states | 3.58e-06 | 0.0358 | 0.000935, 0.000935, not judged, 0.000935, not judged | N, N, N, N, N | 10, 3 |
| c240_pc_off | sdm | 1.24e-08 | 0.00124 | 2.06e-05, 2.06e-05, 2.06e-05, 2.06e-05, 2.06e-05 | N, N, N, N, N | 5, None |
| c240_pc_off | shortfall | 8.14e-05 | 0.000814 | 9.29e-05, 9.29e-05, 9.29e-05, 9.29e-05, 9.29e-05 | N, N, N, N, N | 11, None |
| c240_pc_off | violations | 1.46e-06 | 0.0146 | 0.000176, 0.000176, 2.06e-05, 0.000176, 2.06e-05 | N, N, N, N, N | 11, None |
| c240_rank_kinf | E_states | 9.52e-06 | 0.00952 | 0.000364, 0.000364, not judged, 0.000364, not judged | N, N, N, N, N | 3, 4 |
| c240_rank_kinf | E_target | 5.46e-06 | 0.00546 | 8.86e-05, 8.86e-05, not judged, 8.86e-05, not judged | N, N, N, N, N | 20, None |
| c240_rank_kinf | L_efpd | 2.56e-05 | 0.000256 | 2.93e-05, 2.93e-05, 2.93e-05, 2.93e-05, 2.93e-05 | N, N, N, N, N | 20, None |
| c240_rank_kinf | R | 1.85e-08 | 0.00185 | 4.63e-05, 4.63e-05, 4.63e-05, 4.63e-05, 4.63e-05 | N, N, N, N, N | 12, None |
| c240_rank_kinf | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_kinf | cv | 1.46e-06 | 0.0146 | 2.16e-05, 2.16e-05, not judged, 2.16e-05, not judged | N, N, N, N, N | 5, None |
| c240_rank_kinf | k_stuck | 1.54e-08 | 0.00154 | 7.72e-05, 7.72e-05, 7.72e-05, 7.72e-05, 7.72e-05 | N, N, N, N, N | 15, None |
| c240_rank_kinf | keff | 2.02e-08 | 0.00202 | 0.000101, 0.000101, 0.000101, 0.000101, 0.000101 | N, N, N, N, N | 3, 3 |
| c240_rank_kinf | keff_rod | 1.87e-08 | 0.00187 | 2.65e-05, 2.65e-05, 2.65e-05, 2.65e-05, 2.65e-05 | N, N, N, N, N | 10, 1 |
| c240_rank_kinf | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_kinf | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_rank_kinf | pbpr | 3.25e-07 | 0.00325 | 4.81e-05, 4.81e-05, not judged, 4.81e-05, not judged | N, N, N, N, N | 5, None |
| c240_rank_kinf | rod_x | 6.5e-08 | 6.5e-05 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 3, 3 |
| c240_rank_kinf | rpf_boc | 9.86e-07 | 0.00986 | 0.000179, 0.000179, 0.000179, 0.000179, 0.000179 | N, N, N, N, N | 0, None |
| c240_rank_kinf | rpf_max | 6.35e-07 | 0.00635 | 4.81e-05, 4.81e-05, not judged, 4.81e-05, not judged | N, N, N, N, N | 5, None |
| c240_rank_kinf | rpf_states | 4.74e-06 | 0.0474 | 0.00104, 0.00104, not judged, 0.00104, not judged | N, N, N, N, N | 20, 5 |
| c240_rank_kinf | sdm | 1.95e-08 | 0.00195 | 3.25e-05, 3.25e-05, 3.25e-05, 3.25e-05, 3.25e-05 | N, N, N, N, N | 12, None |
| c240_rank_kinf | shortfall | 2.56e-05 | 0.000256 | 2.93e-05, 2.93e-05, 2.93e-05, 2.93e-05, 2.93e-05 | N, N, N, N, N | 20, None |
| c240_rank_kinf | violations | 1.13e-06 | 0.0113 | 4.81e-05, 4.81e-05, 1.89e-05, 4.81e-05, 1.89e-05 | N, N, N, N, N | 5, None |
| c240_rank_power | E_states | 1.83e-05 | 0.0183 | 0.000854, 0.000854, not judged, 0.000854, not judged | N, N, N, N, N | 11, 2 |
| c240_rank_power | E_target | 7.2e-06 | 0.0072 | 0.000127, 0.000127, not judged, 0.000127, not judged | N, N, N, N, N | 11, None |
| c240_rank_power | L_efpd | 6.25e-05 | 0.000625 | 7.77e-05, 7.77e-05, 7.77e-05, 7.77e-05, 7.77e-05 | N, N, N, N, N | 0, None |
| c240_rank_power | R | 1.03e-08 | 0.00103 | 2.56e-05, 2.56e-05, 2.56e-05, 2.56e-05, 2.56e-05 | N, N, N, N, N | 11, None |
| c240_rank_power | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_power | cv | 2.17e-06 | 0.0217 | 3.27e-05, 3.27e-05, not judged, 3.27e-05, not judged | N, N, N, N, N | 0, None |
| c240_rank_power | k_stuck | 1.54e-08 | 0.00154 | 7.72e-05, 7.72e-05, 7.72e-05, 7.72e-05, 7.72e-05 | N, N, N, N, N | 15, None |
| c240_rank_power | keff | 2.06e-08 | 0.00206 | 0.000103, 0.000103, 0.000103, 0.000103, 0.000103 | N, N, N, N, N | 5, 5 |
| c240_rank_power | keff_rod | 7.8e-08 | 0.0078 | 4.03e-05, 4.03e-05, 4.03e-05, 4.03e-05, 4.03e-05 | N, N, N, N, N | 0, 1 |
| c240_rank_power | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_power | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_rank_power | pbpr | 1.09e-06 | 0.0109 | 0.000177, 0.000177, not judged, 0.000177, not judged | N, N, N, N, N | 0, None |
| c240_rank_power | rod_x | 3.57e-07 | 0.000357 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 0, 0 |
| c240_rank_power | rpf_boc | 9.86e-07 | 0.00986 | 0.000179, 0.000179, 0.000179, 0.000179, 0.000179 | N, N, N, N, N | 0, None |
| c240_rank_power | rpf_max | 2.14e-06 | 0.0214 | 0.000177, 0.000177, not judged, 0.000177, not judged | N, N, N, N, N | 0, None |
| c240_rank_power | rpf_states | 5.19e-06 | 0.0519 | 0.000841, 0.000841, not judged, 0.000841, not judged | N, N, N, N, N | 11, 1 |
| c240_rank_power | sdm | 1.2e-08 | 0.0012 | 2.01e-05, 2.01e-05, 2.01e-05, 2.01e-05, 2.01e-05 | N, N, N, N, N | 15, None |
| c240_rank_power | shortfall | 4.62e-05 | 0.000462 | 7.77e-05, 7.77e-05, 7.77e-05, 7.77e-05, 7.77e-05 | N, N, N, N, N | 16, None |
| c240_rank_power | violations | 1.2e-06 | 0.012 | 0.000177, 0.000177, 2.01e-05, 0.000177, 2.01e-05 | N, N, N, N, N | 15, None |
| c240_rods_off | E_states | 4.49e-06 | 0.00449 | 0.000224, 0.000224, not judged, 0.000224, not judged | N, N, N, N, N | 12, 3 |
| c240_rods_off | E_target | 2.32e-06 | 0.00232 | 6.88e-05, 6.88e-05, not judged, 6.88e-05, not judged | N, N, N, N, N | 18, None |
| c240_rods_off | L_efpd | 1.94e-05 | 0.000194 | 2.3e-05, 2.3e-05, 2.3e-05, 2.3e-05, 2.3e-05 | N, N, N, N, N | 12, None |
| c240_rods_off | R | 1.85e-08 | 0.00185 | 4.63e-05, 4.63e-05, 4.63e-05, 4.63e-05, 4.63e-05 | N, N, N, N, N | 12, None |
| c240_rods_off | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rods_off | cv | 1.12e-06 | 0.0112 | 1.69e-05, 1.69e-05, not judged, 1.69e-05, not judged | N, N, N, N, N | 15, None |
| c240_rods_off | k_stuck | 1.54e-08 | 0.00154 | 7.72e-05, 7.72e-05, 7.72e-05, 7.72e-05, 7.72e-05 | N, N, N, N, N | 15, None |
| c240_rods_off | keff | 1.62e-08 | 0.00162 | 8.11e-05, 8.11e-05, 8.11e-05, 8.11e-05, 8.11e-05 | N, N, N, N, N | 12, 2 |
| c240_rods_off | keff_rod | 1.62e-08 | 0.00162 | 8.11e-05, 8.11e-05, 8.11e-05, 8.11e-05, 8.11e-05 | N, N, N, N, N | 12, 2 |
| c240_rods_off | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rods_off | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_rods_off | p_haling | 1.17e-07 | 0.00117 | 3.86e-05, 3.86e-05, 3.86e-05, 3.86e-05, 3.86e-05 | N, N, N, N, N | 4, None |
| c240_rods_off | pbpr | 4.82e-07 | 0.00482 | 6.69e-05, 6.69e-05, not judged, 6.69e-05, not judged | N, N, N, N, N | 18, None |
| c240_rods_off | rod_x | 0 | 0 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 0, 0 |
| c240_rods_off | rpf_boc | 6.73e-07 | 0.00673 | 0.000224, 0.000224, 0.000224, 0.000224, 0.000224 | N, N, N, N, N | 6, None |
| c240_rods_off | rpf_max | 9.43e-07 | 0.00943 | 6.69e-05, 6.69e-05, not judged, 6.69e-05, not judged | N, N, N, N, N | 18, None |
| c240_rods_off | rpf_states | 3.05e-06 | 0.0305 | 0.00037, 0.00037, not judged, 0.00037, not judged | N, N, N, N, N | 16, 6 |
| c240_rods_off | sdm | 1.95e-08 | 0.00195 | 3.25e-05, 3.25e-05, 3.25e-05, 3.25e-05, 3.25e-05 | N, N, N, N, N | 12, None |
| c240_rods_off | shortfall | 1.94e-05 | 0.000194 | 2.3e-05, 2.3e-05, 2.3e-05, 2.3e-05, 2.3e-05 | N, N, N, N, N | 12, None |
| c240_rods_off | violations | 1.19e-06 | 0.0119 | 6.69e-05, 6.69e-05, 1.98e-05, 6.69e-05, 1.98e-05 | N, N, N, N, N | 15, None |
| c240_solve_core | flux_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_solve_core | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_solve_core | power_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | E_states | 4.58e-05 | 0.0458 | 0.00206, 0.00206, not judged, 0.00206, not judged | N, N, N, N, N | 2, 2 |
| c560_base | E_target | 2.71e-05 | 0.0271 | 0.000468, 0.000468, not judged, 0.000468, not judged | N, N, N, N, N | 5, None |
| c560_base | L_efpd | 9.44e-05 | 0.000944 | 0.000162, 0.000162, 0.000162, 0.000162, 0.000162 | N, N, N, N, N | 7, None |
| c560_base | R | 3.24e-08 | 0.00324 | 8.1e-05, 8.1e-05, 8.1e-05, 8.1e-05, 8.1e-05 | N, N, N, N, N | 10, None |
| c560_base | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | cv | 1.61e-05 | 0.161 | 0.000233, 0.000233, not judged, 0.000233, not judged | N, N, N, N, N | 5, None |
| c560_base | k_stuck | 8.43e-09 | 0.000843 | 4.22e-05, 4.22e-05, 4.22e-05, 4.22e-05, 4.22e-05 | N, N, N, N, N | 10, None |
| c560_base | keff | 5.45e-08 | 0.00545 | 0.000273, 0.000273, 0.000273, 0.000273, 0.000273 | N, N, N, N, N | 2, 2 |
| c560_base | keff_rod | 1.59e-07 | 0.0159 | 0.000218, 0.000218, 0.000218, 0.000218, 0.000218 | N, N, N, N, N | 2, 2 |
| c560_base | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c560_base | p_haling | 3.53e-07 | 0.00353 | 0.000112, 0.000112, 0.000112, 0.000112, 0.000112 | N, N, N, N, N | 0, None |
| c560_base | pbpr | 1.57e-05 | 0.157 | 0.00174, 0.00174, not judged, 0.00174, not judged | N, N, N, N, N | 5, None |
| c560_base | rod_x | 1.42e-06 | 0.00142 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 10, 2 |
| c560_base | rpf_boc | 1.98e-06 | 0.0198 | 0.000707, 0.000707, 0.000707, 0.000707, 0.000707 | N, N, N, N, N | 9, None |
| c560_base | rpf_max | 3.06e-05 | 0.306 | 0.00174, 0.00174, not judged, 0.00174, not judged | N, N, N, N, N | 5, None |
| c560_base | rpf_states | 3.06e-05 | 0.306 | 0.00453, 0.00453, not judged, 0.00453, not judged | N, N, N, N, N | 5, 5 |
| c560_base | sdm | 4.08e-08 | 0.00408 | 6.8e-05, 6.8e-05, 6.8e-05, 6.8e-05, 6.8e-05 | N, N, N, N, N | 10, None |
| c560_base | shortfall | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | violations | 1.57e-05 | 0.157 | 0.00174, 0.00174, 6.8e-05, 0.00174, 6.8e-05 | N, N, N, N, N | 5, None |
| c560_solve_core | flux_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_solve_core | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_solve_core | power_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_base | E_states | 0.000176 | 0.176 | 0.00324, 0.00324, not judged, 0.00324, not judged | N, N, N, N, N | 4, 2 |
| c764_base | E_target | 6.45e-05 | 0.0645 | 0.000783, 0.000783, not judged, 0.000783, not judged | N, N, N, N, N | 4, None |
| c764_base | L_efpd | 0.000173 | 0.00173 | 0.000191, 0.000191, 0.000191, 0.000191, 0.000191 | N, N, N, N, N | 7, None |
| c764_base | R | 7.4e-08 | 0.0074 | 0.000185, 0.000185, 0.000185, 0.000185, 0.000185 | N, N, N, N, N | 4, None |
| c764_base | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_base | cv | 3.89e-05 | 0.389 | 0.000544, 0.000544, not judged, 0.000544, not judged | N, N, N, N, N | 4, None |
| c764_base | k_stuck | 4.01e-09 | 0.000401 | 2e-05, 2e-05, 2e-05, 2e-05, 2e-05 | N, N, N, N, N | 6, None |
| c764_base | keff | 7.37e-08 | 0.00737 | 0.000369, 0.000369, 0.000369, 0.000369, 0.000369 | N, N, N, N, N | 4, 2 |
| c764_base | keff_rod | 5.74e-08 | 0.00574 | 0.000198, 0.000198, 0.000198, 0.000198, 0.000198 | N, N, N, N, N | 4, 0 |
| c764_base | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_base | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c764_base | p_haling | 8.03e-07 | 0.00803 | 0.000316, 0.000316, 0.000316, 0.000316, 0.000316 | N, N, N, N, N | 6, None |
| c764_base | pbpr | 3.17e-05 | 0.317 | 0.00276, 0.00276, not judged, 0.00276, not judged | N, N, N, N, N | 4, None |
| c764_base | rod_x | 4.05e-06 | 0.00405 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 4, 2 |
| c764_base | rpf_boc | 1.67e-06 | 0.0167 | 0.000537, 0.000537, 0.000537, 0.000537, 0.000537 | N, N, N, N, N | 1, None |
| c764_base | rpf_max | 6.21e-05 | 0.621 | 0.00276, 0.00276, not judged, 0.00276, not judged | N, N, N, N, N | 4, None |
| c764_base | rpf_states | 0.000181 | 1.81 | 0.0164, 0.0164, not judged, 0.0164, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 4, 2 |
| c764_base | sdm | 7.13e-08 | 0.00713 | 0.000119, 0.000119, 0.000119, 0.000119, 0.000119 | N, N, N, N, N | 4, None |
| c764_base | shortfall | 3.16e-05 | 0.000316 | 7.31e-05, 7.31e-05, 7.31e-05, 7.31e-05, 7.31e-05 | N, N, N, N, N | 9, None |
| c764_base | violations | 3.17e-05 | 0.317 | 0.00276, 0.00276, 0.000119, 0.00276, 0.000119 | N, N, N, N, N | 4, None |
| c764_solve_core | flux_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_solve_core | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_solve_core | power_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| problem_BWR-cost | c | 6.98e-05 | 0.000698 | 0, 0, 0, 0, 0 | N, N, N, N, N | 16, None |
| problem_BWR-cost | cv | 1.44e-06 | 0.0144 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| problem_BWR-cost | s | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| problem_BWR-margin | c | 6.98e-05 | 0.000698 | 0, 0, 0, 0, 0 | N, N, N, N, N | 16, None |
| problem_BWR-margin | cv | 1.44e-06 | 0.0144 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| problem_BWR-margin | s | 1.23e-06 | 0.0123 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |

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
| c240 | hot_aro | 370 | True | 4.28e-08 | 1.32e-05 | 0 |
| c240 | hot_rod | 370 | True | 2.18e-08 | 1.78e-05 | 0 |
| c240 | cold | 740 | True | 1.11e-07 | 2.22e-05 | 0 |
| c560 | hot_aro | 370 | True | 5.24e-08 | 2.61e-05 | 0 |
| c560 | hot_rod | 370 | True | 3.75e-08 | 7.82e-05 | 0 |
| c560 | cold | 740 | True | 1.26e-07 | 6.23e-05 | 0 |
| c764 | hot_aro | 370 | True | 3.2e-08 | 3.94e-05 | 0 |
| c764 | hot_rod | 370 | False | 5.8e-08 | 0.000258 | 0 |
| c764 | cold | 740 | True | 2.69e-07 | 9.02e-05 | 0 |

## Notes

- Class S verdicts are provisional until T-M3.4-5 (7.5 table provisional; Decision 3 open).
- Not checked here: CALC-012 rule R2, the existing tests, determinism.
- The V-13 result is reported apart and never changes the class verdict (Decision 1 open).
