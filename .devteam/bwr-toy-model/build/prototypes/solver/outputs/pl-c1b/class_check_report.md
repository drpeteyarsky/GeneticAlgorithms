# Class check report

- Replaced version: `/home/user/ga/.devteam/bwr-toy-model/build/prototypes/solver/c1b` (commit 2de313f9fd1ecc6d00c83d6e9f746afc47066b52, MODEL_VERSION None)
- Candidate: `/home/user/ga/.devteam/bwr-toy-model/build/prototypes/solver/pl-c1b` (commit 2de313f9fd1ecc6d00c83d6e9f746afc47066b52, MODEL_VERSION None, float32: True)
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
| adv_c560 | 331 | search:hot_rod[1] | 4.114713457781053 | 0.148, rpf_states | False | 0.147, rpf_states | 0.266, 0.000734, 0.0042 (as produced) |
| adv_c560 | 332 | search:hot_rod[2] | 9.469715027687835 | 0.132, rpf_states | False | 0.114, rpf_states | 0.0871, 0.000569, 0.00146 (as produced) |
| adv_c764 | 191 | random[191] | 2.078268933290756 | 0.00781, rpf_states | False | 0.000374, rpf_states | 0.001, 1.87e-06, 9.71e-06 (as produced) |
| adv_c764 | 290 | random[290] | 10.66977500854471 | 0.00501, rpf_states | False | 8.95e-06, rpf_states | 8.47e-06, 4.48e-08, 1.71e-07 (as produced) |
| adv_c764 | 301 | decoupled:centre+diag:all-fresh | 2.9706401585135724 | 0.00503, rpf_states | False | 5.22e-05, rpf_states | 0.000701, 2.61e-07, 5.59e-06 (as produced) |
| adv_c764 | 333 | search:hot_rod[3] | 10.657853726066794 | 0.354, rpf_states | False | 0.00716, rpf_states | 0.000547, 3.58e-05, 0 (as produced) |
| adv_c764 | 334 | search:hot_rod[4] | 2.314977360088426 | 0.027, rpf_states | False | 0.00072, rpf_states | 0.000641, 3.6e-06, 2.78e-06 (as produced) |
| adv_c764 | 335 | search:hot_rod[5] | 17.820636249456477 | 0.206, rpf_states | False | 0.00275, rpf_states | 0.00693, 1.38e-05, 6.37e-05 (as produced) |
| adv_c764 | 336 | search:hot_rod[6] | 40.299338632225286 | 0.369, rpf_states | False | 0.00217, rpf_states | 0.00166, 1.09e-05, 5.97e-06 (as produced) |
| adv_c764 | 337 | search:hot_rod[7] | 2.917159813726789 | 0.0637, rpf_states | False | 0.000576, rpf_states | 0.000589, 2.88e-06, 1.77e-05 (as produced) |
| adv_c764 | 342 | search:hot_rod[12] | 3.6500129043761653 | 0.111, rpf_states | False | 0.00191, rpf_states | 0.00087, 9.54e-06, 1.47e-06 (as produced) |
| adv_c764 | 344 | search:hot_rod[14] | 5.551588119412893 | 0.0983, rpf_states | False | 0.000284, rpf_states | 0.000235, 1.42e-06, 1.55e-05 (as produced) |
| adv_c764 | 353 | search:cold[3] | 6.444330886021721 | 0.00912, rpf_states | False | 0.0036, rpf_states | 0.00415, 1.8e-05, 0.000148 (as produced) |
| adv_c764 | 364 | search:cold[14] | 5.648999683508075 | 0.0286, rpf_states | False | 0.0335, rpf_states | 0.0515, 0.000168, 0.00104 (as produced) |
| adv_c764 | 368 | search:cold[18] | 11.188681714812052 | 0.0125, rpf_states | False | 0.0568, rpf_states | 0.00366, 0.000284, 6.45e-05 (as produced) |

## Loadings outside class S, per mode

- A: none
- B: none
- C: none
- A2: none
- C2: none

## Worst output per case and key

| Case | Key | max abs diff | /N ceiling | /S limit (A, B, C, A2, C2) | class (A, B, C, A2, C2) | worst loading, state |
|---|---|---|---|---|---|---|
| adv_c240 | E_states | 9.57e-05 | 0.0957 | 0.00171, 0.00171, not judged, 0.00171, not judged | N, N, N, N, N | 303, 3 |
| adv_c240 | E_target | 1.62e-05 | 0.0162 | 0.000187, 0.000187, not judged, 0.000187, not judged | N, N, N, N, N | 303, None |
| adv_c240 | L_efpd | 0.000177 | 0.00177 | 0.000318, 0.000318, 0.000318, 0.000318, 0.000318 | N, N, N, N, N | 248, None |
| adv_c240 | R | 8.79e-08 | 0.00879 | 0.00022, 0.00022, 0.00022, 0.00022, 0.00022 | N, N, N, N, N | 303, None |
| adv_c240 | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c240 | cv | 6.21e-06 | 0.0621 | 9.21e-05, 9.21e-05, not judged, 9.21e-05, not judged | N, N, N, N, N | 306, None |
| adv_c240 | k_stuck | 5.92e-08 | 0.00592 | 0.000296, 0.000296, 0.000296, 0.000296, 0.000296 | N, N, N, N, N | 216, None |
| adv_c240 | keff | 8.74e-08 | 0.00874 | 0.000437, 0.000437, 0.000437, 0.000437, 0.000437 | N, N, N, N, N | 303, 3 |
| adv_c240 | keff_rod | 1.68e-07 | 0.0168 | 0.000235, 0.000235, 0.000235, 0.000235, 0.000235 | N, N, N, N, N | 349, 4 |
| adv_c240 | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c240 | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| adv_c240 | p_haling | 4.9e-07 | 0.0049 | 0.000152, 0.000152, 0.000152, 0.000152, 0.000152 | N, N, N, N, N | 226, None |
| adv_c240 | pbpr | 1.61e-05 | 0.161 | 0.00329, 0.00329, not judged, 0.00329, not judged | N, N, N, N, N | 303, None |
| adv_c240 | rod_x | 1.03e-06 | 0.00103 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 329, 0 |
| adv_c240 | rpf_boc | 6.28e-06 | 0.0628 | 0.000792, 0.000792, 0.000792, 0.000792, 0.000792 | N, N, N, N, N | 321, None |
| adv_c240 | rpf_max | 3.15e-05 | 0.315 | 0.00329, 0.00329, not judged, 0.00329, not judged | N, N, N, N, N | 303, None |
| adv_c240 | rpf_states | 3.19e-05 | 0.319 | 0.00479, 0.00479, not judged, 0.00479, not judged | N, N, N, N, N | 303, 2 |
| adv_c240 | sdm | 9.76e-08 | 0.00976 | 0.000163, 0.000163, 0.000163, 0.000163, 0.000163 | N, N, N, N, N | 303, None |
| adv_c240 | shortfall | 0.000177 | 0.00177 | 0.000318, 0.000318, 0.000318, 0.000318, 0.000318 | N, N, N, N, N | 248, None |
| adv_c240 | violations | 5.63e-06 | 0.0563 | 0.000479, 0.000479, 9.38e-05, 0.000479, 9.38e-05 | N, N, N, N, N | 306, None |
| adv_c560 | E_states | 0.000311 | 0.311 | 0.00674, 0.00674, not judged, 0.0222, not judged | N, N, N, N, N | 269, 5 |
| adv_c560 | E_target | 9.65e-05 | 0.0965 | 0.00156, 0.00156, not judged, 0.00914, not judged | N, N, N, N, N | 269, None |
| adv_c560 | L_efpd | 0.00128 | 0.0128 | 0.000579, 0.000579, 0.000579, 0.0112, 0.000579 | N, N, N, N, N | 97, None |
| adv_c560 | R | 1.09e-07 | 0.0109 | 0.000271, 0.000271, 0.000271, 0.000511, 0.000271 | N, N, N, N, N | 308, None |
| adv_c560 | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c560 | cv | 3.16e-05 | 0.316 | 0.000451, 0.000451, not judged, 0.00114, not judged | N, N, N, N, N | 47, None |
| adv_c560 | k_stuck | 7.91e-08 | 0.00791 | 0.000396, 0.000396, 0.000396, 0.000396, 0.000396 | N, N, N, N, N | 60, None |
| adv_c560 | keff | 1.56e-07 | 0.0156 | 0.000781, 0.000781, 0.000781, 0.0133, 0.000781 | N, N, N, N, N | 303, 3 |
| adv_c560 | keff_rod | 4.08e-07 | 0.0408 | 0.000694, 0.000694, 0.000694, 0.0133, 0.000694 | N, N, N, N, N | 269, 5 |
| adv_c560 | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c560 | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| adv_c560 | p_haling | 3.73e-07 | 0.00373 | 0.00016, 0.00016, 0.00016, 0.00016, 0.00016 | N, N, N, N, N | 47, None |
| adv_c560 | pbpr | 3.2e-05 | 0.32 | 0.00313, 0.00313, not judged, 0.00746, not judged | N, N, N, N, N | 47, None |
| adv_c560 | rod_x | 6.48e-06 | 0.00648 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 269, 5 |
| adv_c560 | rpf_boc | 4.59e-06 | 0.0459 | 0.000772, 0.000772, 0.000772, 0.000772, 0.000772 | N, N, N, N, N | 310, None |
| adv_c560 | rpf_max | 6.27e-05 | 0.627 | 0.00313, 0.00313, not judged, 0.00746, not judged | N, N, N, N, N | 47, None |
| adv_c560 | rpf_states | 0.000193 | 1.93 | 0.0176, 0.0176, not judged, 0.148, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 332, 3 |
| adv_c560 | sdm | 1.12e-07 | 0.0112 | 0.000187, 0.000187, 0.000187, 0.000361, 0.000187 | N, N, N, N, N | 308, None |
| adv_c560 | shortfall | 0.000297 | 0.00297 | 0.000325, 0.000325, 0.000325, 0.000325, 0.000325 | N, N, N, N, N | 269, None |
| adv_c560 | violations | 3.2e-05 | 0.32 | 0.00313, 0.00313, 0.000152, 0.00746, 0.000152 | N, N, N, N, N | 47, None |
| adv_c764 | E_states | 0.00326 | 3.26 | 0.0653, 0.0653, not judged, 0.0657, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 347, 5 |
| adv_c764 | E_target | 0.00151 | 1.51 | 0.0156, 0.0156, not judged, 0.0156, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 335, None |
| adv_c764 | L_efpd | 0.00947 | 0.0947 | 0.0139, 0.0139, 0.0139, 0.0139, 0.0139 | N, N, N, N, N | 346, None |
| adv_c764 | R | 6.72e-07 | 0.0672 | 0.00168, 0.00168, 0.00168, 0.00168, 0.00168 | N, N, N, N, N | 347, None |
| adv_c764 | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c764 | cv | 0.00158 | 15.8 | 0.0199, 0.0199, not judged, 0.0202, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 335, None |
| adv_c764 | k_stuck | 6.34e-08 | 0.00634 | 0.000317, 0.000317, 0.000317, 0.000317, 0.000317 | N, N, N, N, N | 274, None |
| adv_c764 | keff | 4.83e-06 | 0.483 | 0.0242, 0.0242, 0.0242, 0.0245, 0.0242 | N, N, N, N, N | 335, 5 |
| adv_c764 | keff_rod | 3.96e-06 | 0.396 | 0.0158, 0.0158, 0.0158, 0.0158, 0.0158 | N, N, N, N, N | 335, 6 |
| adv_c764 | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c764 | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| adv_c764 | p_haling | 6.35e-06 | 0.0635 | 0.000783, 0.000783, 0.000783, 0.000783, 0.000783 | N, N, N, N, N | 338, None |
| adv_c764 | pbpr | 0.00158 | 15.8 | 0.0819, 0.0819, not judged, 0.083, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 335, None |
| adv_c764 | rod_x | 0.000203 | 0.203 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 336, 1 |
| adv_c764 | rpf_boc | 4.2e-06 | 0.042 | 0.00118, 0.00118, 0.00118, 0.00118, 0.00118 | N, N, N, N, N | 275, None |
| adv_c764 | rpf_max | 0.00309 | 30.9 | 0.0819, 0.0819, not judged, 0.083, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 335, None |
| adv_c764 | rpf_states | 0.00309 | 30.9 | 0.367, 0.367, not judged, 0.369, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 335, 2 |
| adv_c764 | sdm | 6.72e-07 | 0.0672 | 0.00112, 0.00112, 0.00112, 0.00112, 0.00112 | N, N, N, N, N | 347, None |
| adv_c764 | shortfall | 0.00101 | 0.0101 | 0.00134, 0.00134, 0.00134, 0.00135, 0.00134 | N, N, N, N, N | 336, None |
| adv_c764 | violations | 0.00158 | 15.8 | 0.0819, 0.0819, 0.00112, 0.083, 0.00112 | S, S, S, S, S | 335, None |
| c240_base | E_states | 1.33e-05 | 0.0133 | 0.000268, 0.000268, not judged, 0.000268, not judged | N, N, N, N, N | 14, 4 |
| c240_base | E_target | 8.3e-06 | 0.0083 | 9.7e-05, 9.7e-05, not judged, 9.7e-05, not judged | N, N, N, N, N | 14, None |
| c240_base | L_efpd | 8.31e-05 | 0.000831 | 0.000142, 0.000142, 0.000142, 0.000142, 0.000142 | N, N, N, N, N | 12, None |
| c240_base | R | 1.32e-08 | 0.00132 | 3.3e-05, 3.3e-05, 3.3e-05, 3.3e-05, 3.3e-05 | N, N, N, N, N | 1, None |
| c240_base | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_base | cv | 2.95e-06 | 0.0295 | 4.38e-05, 4.38e-05, not judged, 4.38e-05, not judged | N, N, N, N, N | 16, None |
| c240_base | k_stuck | 1.49e-08 | 0.00149 | 7.47e-05, 7.47e-05, 7.47e-05, 7.47e-05, 7.47e-05 | N, N, N, N, N | 8, None |
| c240_base | keff | 2.89e-08 | 0.00289 | 0.000145, 0.000145, 0.000145, 0.000145, 0.000145 | N, N, N, N, N | 12, 6 |
| c240_base | keff_rod | 4.67e-08 | 0.00467 | 0.000145, 0.000145, 0.000145, 0.000145, 0.000145 | N, N, N, N, N | 10, 4 |
| c240_base | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_base | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_base | p_haling | 1.91e-07 | 0.00191 | 5.11e-05, 5.11e-05, 5.11e-05, 5.11e-05, 5.11e-05 | N, N, N, N, N | 4, None |
| c240_base | pbpr | 1.08e-06 | 0.0108 | 0.000187, 0.000187, not judged, 0.000187, not judged | N, N, N, N, N | 1, None |
| c240_base | rod_x | 4.65e-07 | 0.000465 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 12, 5 |
| c240_base | rpf_boc | 1.27e-06 | 0.0127 | 0.000458, 0.000458, 0.000458, 0.000458, 0.000458 | N, N, N, N, N | 1, None |
| c240_base | rpf_max | 2.12e-06 | 0.0212 | 0.000187, 0.000187, not judged, 0.000187, not judged | N, N, N, N, N | 1, None |
| c240_base | rpf_states | 3.26e-06 | 0.0326 | 0.000633, 0.000633, not judged, 0.000633, not judged | N, N, N, N, N | 11, 7 |
| c240_base | sdm | 2.44e-08 | 0.00244 | 4.07e-05, 4.07e-05, 4.07e-05, 4.07e-05, 4.07e-05 | N, N, N, N, N | 12, None |
| c240_base | shortfall | 8.31e-05 | 0.000831 | 0.000142, 0.000142, 0.000142, 0.000142, 0.000142 | N, N, N, N, N | 12, None |
| c240_base | violations | 2.03e-06 | 0.0203 | 0.000187, 0.000187, 3.38e-05, 0.000187, 3.38e-05 | N, N, N, N, N | 16, None |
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
| c240_mode_sequence | E_states | 6.45e-06 | 0.00645 | 0.000187, 0.000187, not judged, 0.000187, not judged | N, N, N, N, N | 1, 6 |
| c240_mode_sequence | E_target | 5.91e-06 | 0.00591 | 9.53e-05, 9.53e-05, not judged, 9.53e-05, not judged | N, N, N, N, N | 1, None |
| c240_mode_sequence | L_efpd | 3.92e-05 | 0.000392 | 6.65e-05, 6.65e-05, 6.65e-05, 6.65e-05, 6.65e-05 | N, N, N, N, N | 18, None |
| c240_mode_sequence | R | 1.36e-08 | 0.00136 | 3.39e-05, 3.39e-05, 3.39e-05, 3.39e-05, 3.39e-05 | N, N, N, N, N | 1, None |
| c240_mode_sequence | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_mode_sequence | cv | 1.62e-06 | 0.0162 | 2.41e-05, 2.41e-05, not judged, 2.41e-05, not judged | N, N, N, N, N | 8, None |
| c240_mode_sequence | k_stuck | 1.49e-08 | 0.00149 | 7.47e-05, 7.47e-05, 7.47e-05, 7.47e-05, 7.47e-05 | N, N, N, N, N | 8, None |
| c240_mode_sequence | keff | 2.06e-08 | 0.00206 | 0.000103, 0.000103, 0.000103, 0.000103, 0.000103 | N, N, N, N, N | 5, 5 |
| c240_mode_sequence | keff_rod | 2.8e-08 | 0.0028 | 9.77e-05, 9.77e-05, 9.77e-05, 9.77e-05, 9.77e-05 | N, N, N, N, N | 0, 7 |
| c240_mode_sequence | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_mode_sequence | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_mode_sequence | p_haling | 1.91e-07 | 0.00191 | 5.11e-05, 5.11e-05, 5.11e-05, 5.11e-05, 5.11e-05 | N, N, N, N, N | 4, None |
| c240_mode_sequence | pbpr | 1.22e-06 | 0.0122 | 0.000202, 0.000202, not judged, 0.000202, not judged | N, N, N, N, N | 12, None |
| c240_mode_sequence | rod_x | 2.17e-06 | 0.00217 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 7, 3 |
| c240_mode_sequence | rpf_boc | 1.27e-06 | 0.0127 | 0.000458, 0.000458, 0.000458, 0.000458, 0.000458 | N, N, N, N, N | 1, None |
| c240_mode_sequence | rpf_max | 2.39e-06 | 0.0239 | 0.000202, 0.000202, not judged, 0.000202, not judged | N, N, N, N, N | 12, None |
| c240_mode_sequence | rpf_states | 2.65e-06 | 0.0265 | 0.000516, 0.000516, not judged, 0.000516, not judged | N, N, N, N, N | 17, 5 |
| c240_mode_sequence | sdm | 1.59e-08 | 0.00159 | 2.65e-05, 2.65e-05, 2.65e-05, 2.65e-05, 2.65e-05 | N, N, N, N, N | 8, None |
| c240_mode_sequence | shortfall | 3.92e-05 | 0.000392 | 6.65e-05, 6.65e-05, 6.65e-05, 6.65e-05, 6.65e-05 | N, N, N, N, N | 18, None |
| c240_mode_sequence | violations | 1.59e-06 | 0.0159 | 0.000202, 0.000202, 2.65e-05, 0.000202, 2.65e-05 | N, N, N, N, N | 8, None |
| c240_pc_off | E_states | 9.07e-06 | 0.00907 | 0.000319, 0.000319, not judged, 0.000319, not judged | N, N, N, N, N | 9, 6 |
| c240_pc_off | E_target | 8.22e-06 | 0.00822 | 0.000141, 0.000141, not judged, 0.000141, not judged | N, N, N, N, N | 18, None |
| c240_pc_off | L_efpd | 5.53e-05 | 0.000553 | 8.53e-05, 8.53e-05, 8.53e-05, 8.53e-05, 8.53e-05 | N, N, N, N, N | 12, None |
| c240_pc_off | R | 1.54e-08 | 0.00154 | 3.84e-05, 3.84e-05, 3.84e-05, 3.84e-05, 3.84e-05 | N, N, N, N, N | 1, None |
| c240_pc_off | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_pc_off | cv | 1.59e-06 | 0.0159 | 2.38e-05, 2.38e-05, not judged, 2.38e-05, not judged | N, N, N, N, N | 8, None |
| c240_pc_off | k_stuck | 1.49e-08 | 0.00149 | 7.47e-05, 7.47e-05, 7.47e-05, 7.47e-05, 7.47e-05 | N, N, N, N, N | 8, None |
| c240_pc_off | keff | 2.26e-08 | 0.00226 | 0.000113, 0.000113, 0.000113, 0.000113, 0.000113 | N, N, N, N, N | 18, 5 |
| c240_pc_off | keff_rod | 5.86e-08 | 0.00586 | 9.37e-05, 9.37e-05, 9.37e-05, 9.37e-05, 9.37e-05 | N, N, N, N, N | 5, 4 |
| c240_pc_off | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_pc_off | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_pc_off | p_haling | 1.91e-07 | 0.00191 | 5.11e-05, 5.11e-05, 5.11e-05, 5.11e-05, 5.11e-05 | N, N, N, N, N | 4, None |
| c240_pc_off | pbpr | 9.61e-07 | 0.00961 | 0.000157, 0.000157, not judged, 0.000157, not judged | N, N, N, N, N | 1, None |
| c240_pc_off | rod_x | 5.55e-07 | 0.000555 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 19, 4 |
| c240_pc_off | rpf_boc | 1.27e-06 | 0.0127 | 0.000458, 0.000458, 0.000458, 0.000458, 0.000458 | N, N, N, N, N | 1, None |
| c240_pc_off | rpf_max | 1.88e-06 | 0.0188 | 0.000157, 0.000157, not judged, 0.000157, not judged | N, N, N, N, N | 1, None |
| c240_pc_off | rpf_states | 3.27e-06 | 0.0327 | 0.000695, 0.000695, not judged, 0.000695, not judged | N, N, N, N, N | 12, 2 |
| c240_pc_off | sdm | 1.57e-08 | 0.00157 | 2.62e-05, 2.62e-05, 2.62e-05, 2.62e-05, 2.62e-05 | N, N, N, N, N | 12, None |
| c240_pc_off | shortfall | 5.53e-05 | 0.000553 | 8.53e-05, 8.53e-05, 8.53e-05, 8.53e-05, 8.53e-05 | N, N, N, N, N | 12, None |
| c240_pc_off | violations | 1.36e-06 | 0.0136 | 0.000157, 0.000157, 2.27e-05, 0.000157, 2.27e-05 | N, N, N, N, N | 8, None |
| c240_rank_kinf | E_states | 5.82e-06 | 0.00582 | 0.000229, 0.000229, not judged, 0.000229, not judged | N, N, N, N, N | 18, 7 |
| c240_rank_kinf | E_target | 5.03e-06 | 0.00503 | 8.84e-05, 8.84e-05, not judged, 8.84e-05, not judged | N, N, N, N, N | 18, None |
| c240_rank_kinf | L_efpd | 4.31e-05 | 0.000431 | 4.49e-05, 4.49e-05, 4.49e-05, 4.49e-05, 4.49e-05 | N, N, N, N, N | 7, None |
| c240_rank_kinf | R | 1.61e-08 | 0.00161 | 4.02e-05, 4.02e-05, 4.02e-05, 4.02e-05, 4.02e-05 | N, N, N, N, N | 14, None |
| c240_rank_kinf | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_kinf | cv | 1.93e-06 | 0.0193 | 2.94e-05, 2.94e-05, not judged, 2.94e-05, not judged | N, N, N, N, N | 8, None |
| c240_rank_kinf | k_stuck | 1.49e-08 | 0.00149 | 7.47e-05, 7.47e-05, 7.47e-05, 7.47e-05, 7.47e-05 | N, N, N, N, N | 8, None |
| c240_rank_kinf | keff | 2.18e-08 | 0.00218 | 0.000109, 0.000109, 0.000109, 0.000109, 0.000109 | N, N, N, N, N | 14, 0 |
| c240_rank_kinf | keff_rod | 1.75e-08 | 0.00175 | 6.64e-05, 6.64e-05, 6.64e-05, 6.64e-05, 6.64e-05 | N, N, N, N, N | 1, 3 |
| c240_rank_kinf | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_kinf | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_rank_kinf | pbpr | 6.79e-07 | 0.00679 | 0.000128, 0.000128, not judged, 0.000128, not judged | N, N, N, N, N | 7, None |
| c240_rank_kinf | rod_x | 3.82e-08 | 3.82e-05 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 9, 4 |
| c240_rank_kinf | rpf_boc | 1.24e-06 | 0.0124 | 0.000728, 0.000728, 0.000728, 0.000728, 0.000728 | N, N, N, N, N | 14, None |
| c240_rank_kinf | rpf_max | 1.33e-06 | 0.0133 | 0.000128, 0.000128, not judged, 0.000128, not judged | N, N, N, N, N | 7, None |
| c240_rank_kinf | rpf_states | 3.2e-06 | 0.032 | 0.000485, 0.000485, not judged, 0.000485, not judged | N, N, N, N, N | 16, 7 |
| c240_rank_kinf | sdm | 1.99e-08 | 0.00199 | 3.32e-05, 3.32e-05, 3.32e-05, 3.32e-05, 3.32e-05 | N, N, N, N, N | 8, None |
| c240_rank_kinf | shortfall | 4.31e-05 | 0.000431 | 4.49e-05, 4.49e-05, 4.49e-05, 4.49e-05, 4.49e-05 | N, N, N, N, N | 7, None |
| c240_rank_kinf | violations | 1.99e-06 | 0.0199 | 0.000128, 0.000128, 3.32e-05, 0.000128, 3.32e-05 | N, N, N, N, N | 8, None |
| c240_rank_power | E_states | 8.23e-06 | 0.00823 | 0.000226, 0.000226, not judged, 0.000226, not judged | N, N, N, N, N | 19, 5 |
| c240_rank_power | E_target | 7.41e-06 | 0.00741 | 9.79e-05, 9.79e-05, not judged, 9.79e-05, not judged | N, N, N, N, N | 19, None |
| c240_rank_power | L_efpd | 9.34e-05 | 0.000934 | 0.000117, 0.000117, 0.000117, 0.000117, 0.000117 | N, N, N, N, N | 0, None |
| c240_rank_power | R | 2.37e-08 | 0.00237 | 5.93e-05, 5.93e-05, 5.93e-05, 5.93e-05, 5.93e-05 | N, N, N, N, N | 14, None |
| c240_rank_power | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_power | cv | 2.23e-06 | 0.0223 | 3.32e-05, 3.32e-05, not judged, 3.32e-05, not judged | N, N, N, N, N | 16, None |
| c240_rank_power | k_stuck | 1.49e-08 | 0.00149 | 7.47e-05, 7.47e-05, 7.47e-05, 7.47e-05, 7.47e-05 | N, N, N, N, N | 8, None |
| c240_rank_power | keff | 2.45e-08 | 0.00245 | 0.000122, 0.000122, 0.000122, 0.000122, 0.000122 | N, N, N, N, N | 12, 6 |
| c240_rank_power | keff_rod | 3.23e-08 | 0.00323 | 8.65e-05, 8.65e-05, 8.65e-05, 8.65e-05, 8.65e-05 | N, N, N, N, N | 0, 6 |
| c240_rank_power | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_power | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_rank_power | pbpr | 1.25e-06 | 0.0125 | 0.000213, 0.000213, not judged, 0.000213, not judged | N, N, N, N, N | 1, None |
| c240_rank_power | rod_x | 5.27e-07 | 0.000527 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 19, 5 |
| c240_rank_power | rpf_boc | 1.24e-06 | 0.0124 | 0.000728, 0.000728, 0.000728, 0.000728, 0.000728 | N, N, N, N, N | 14, None |
| c240_rank_power | rpf_max | 2.44e-06 | 0.0244 | 0.000213, 0.000213, not judged, 0.000213, not judged | N, N, N, N, N | 1, None |
| c240_rank_power | rpf_states | 3.08e-06 | 0.0308 | 0.000636, 0.000636, not judged, 0.000636, not judged | N, N, N, N, N | 0, 6 |
| c240_rank_power | sdm | 2.52e-08 | 0.00252 | 4.2e-05, 4.2e-05, 4.2e-05, 4.2e-05, 4.2e-05 | N, N, N, N, N | 14, None |
| c240_rank_power | shortfall | 6.31e-05 | 0.000631 | 0.000117, 0.000117, 0.000117, 0.000117, 0.000117 | N, N, N, N, N | 12, None |
| c240_rank_power | violations | 2.02e-06 | 0.0202 | 0.000213, 0.000213, 3.36e-05, 0.000213, 3.36e-05 | N, N, N, N, N | 16, None |
| c240_rods_off | E_states | 1.18e-05 | 0.0118 | 0.000458, 0.000458, not judged, 0.000458, not judged | N, N, N, N, N | 18, 7 |
| c240_rods_off | E_target | 8.21e-06 | 0.00821 | 9.67e-05, 9.67e-05, not judged, 9.67e-05, not judged | N, N, N, N, N | 7, None |
| c240_rods_off | L_efpd | 2.89e-05 | 0.000289 | 3.17e-05, 3.17e-05, 3.17e-05, 3.17e-05, 3.17e-05 | N, N, N, N, N | 6, None |
| c240_rods_off | R | 1.52e-08 | 0.00152 | 3.81e-05, 3.81e-05, 3.81e-05, 3.81e-05, 3.81e-05 | N, N, N, N, N | 14, None |
| c240_rods_off | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rods_off | cv | 2.86e-06 | 0.0286 | 4.26e-05, 4.26e-05, not judged, 4.26e-05, not judged | N, N, N, N, N | 18, None |
| c240_rods_off | k_stuck | 1.49e-08 | 0.00149 | 7.47e-05, 7.47e-05, 7.47e-05, 7.47e-05, 7.47e-05 | N, N, N, N, N | 8, None |
| c240_rods_off | keff | 1.49e-08 | 0.00149 | 7.43e-05, 7.43e-05, 7.43e-05, 7.43e-05, 7.43e-05 | N, N, N, N, N | 18, 7 |
| c240_rods_off | keff_rod | 1.49e-08 | 0.00149 | 7.43e-05, 7.43e-05, 7.43e-05, 7.43e-05, 7.43e-05 | N, N, N, N, N | 18, 7 |
| c240_rods_off | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rods_off | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_rods_off | p_haling | 1.91e-07 | 0.00191 | 5.11e-05, 5.11e-05, 5.11e-05, 5.11e-05, 5.11e-05 | N, N, N, N, N | 4, None |
| c240_rods_off | pbpr | 2.86e-06 | 0.0286 | 0.000397, 0.000397, not judged, 0.000397, not judged | N, N, N, N, N | 18, None |
| c240_rods_off | rod_x | 0 | 0 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 0, 0 |
| c240_rods_off | rpf_boc | 1.27e-06 | 0.0127 | 0.000458, 0.000458, 0.000458, 0.000458, 0.000458 | N, N, N, N, N | 1, None |
| c240_rods_off | rpf_max | 5.6e-06 | 0.056 | 0.000397, 0.000397, not judged, 0.000397, not judged | N, N, N, N, N | 18, None |
| c240_rods_off | rpf_states | 5.6e-06 | 0.056 | 0.000562, 0.000562, not judged, 0.000562, not judged | N, N, N, N, N | 18, 7 |
| c240_rods_off | sdm | 1.67e-08 | 0.00167 | 2.79e-05, 2.79e-05, 2.79e-05, 2.79e-05, 2.79e-05 | N, N, N, N, N | 14, None |
| c240_rods_off | shortfall | 2.89e-05 | 0.000289 | 3.17e-05, 3.17e-05, 3.17e-05, 3.17e-05, 3.17e-05 | N, N, N, N, N | 6, None |
| c240_rods_off | violations | 2.86e-06 | 0.0286 | 0.000397, 0.000397, 2.5e-05, 0.000397, 2.5e-05 | N, N, N, N, N | 18, None |
| c240_solve_core | flux_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_solve_core | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_solve_core | power_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | E_states | 1.08e-05 | 0.0108 | 0.000821, 0.000821, not judged, 0.000821, not judged | N, N, N, N, N | 10, 2 |
| c560_base | E_target | 3.19e-06 | 0.00319 | 0.00012, 0.00012, not judged, 0.00012, not judged | N, N, N, N, N | 6, None |
| c560_base | L_efpd | 1.84e-05 | 0.000184 | 5.88e-05, 5.88e-05, 5.88e-05, 5.88e-05, 5.88e-05 | N, N, N, N, N | 8, None |
| c560_base | R | 1.6e-08 | 0.0016 | 4e-05, 4e-05, 4e-05, 4e-05, 4e-05 | N, N, N, N, N | 10, None |
| c560_base | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | cv | 1.48e-06 | 0.0148 | 2.15e-05, 2.15e-05, not judged, 2.15e-05, not judged | N, N, N, N, N | 5, None |
| c560_base | k_stuck | 7.85e-09 | 0.000785 | 3.92e-05, 3.92e-05, 3.92e-05, 3.92e-05, 3.92e-05 | N, N, N, N, N | 10, None |
| c560_base | keff | 2.29e-08 | 0.00229 | 0.000114, 0.000114, 0.000114, 0.000114, 0.000114 | N, N, N, N, N | 0, 7 |
| c560_base | keff_rod | 9.18e-08 | 0.00918 | 5.62e-05, 5.62e-05, 5.62e-05, 5.62e-05, 5.62e-05 | N, N, N, N, N | 2, 2 |
| c560_base | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c560_base | p_haling | 1.44e-07 | 0.00144 | 8.3e-05, 8.3e-05, 8.3e-05, 8.3e-05, 8.3e-05 | N, N, N, N, N | 5, None |
| c560_base | pbpr | 9.37e-07 | 0.00937 | 8.51e-05, 8.51e-05, not judged, 8.51e-05, not judged | N, N, N, N, N | 8, None |
| c560_base | rod_x | 8.09e-07 | 0.000809 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 10, 2 |
| c560_base | rpf_boc | 1.42e-06 | 0.0142 | 0.000631, 0.000631, 0.000631, 0.000631, 0.000631 | N, N, N, N, N | 9, None |
| c560_base | rpf_max | 1.83e-06 | 0.0183 | 8.51e-05, 8.51e-05, not judged, 8.51e-05, not judged | N, N, N, N, N | 8, None |
| c560_base | rpf_states | 5.04e-06 | 0.0504 | 0.00151, 0.00151, not judged, 0.00151, not judged | N, N, N, N, N | 10, 2 |
| c560_base | sdm | 1.44e-08 | 0.00144 | 2.4e-05, 2.4e-05, 2.4e-05, 2.4e-05, 2.4e-05 | N, N, N, N, N | 0, None |
| c560_base | shortfall | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | violations | 1.44e-06 | 0.0144 | 8.51e-05, 8.51e-05, 2.4e-05, 8.51e-05, 2.4e-05 | N, N, N, N, N | 0, None |
| c560_solve_core | flux_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_solve_core | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_solve_core | power_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_base | E_states | 1.75e-05 | 0.0175 | 0.000853, 0.000853, not judged, 0.000853, not judged | N, N, N, N, N | 4, 3 |
| c764_base | E_target | 6e-06 | 0.006 | 0.000104, 0.000104, not judged, 0.000104, not judged | N, N, N, N, N | 6, None |
| c764_base | L_efpd | 0.000159 | 0.00159 | 0.000221, 0.000221, 0.000221, 0.000221, 0.000221 | N, N, N, N, N | 8, None |
| c764_base | R | 9.39e-09 | 0.000939 | 2.35e-05, 2.35e-05, 2.35e-05, 2.35e-05, 2.35e-05 | N, N, N, N, N | 5, None |
| c764_base | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_base | cv | 4.63e-06 | 0.0463 | 6.47e-05, 6.47e-05, not judged, 6.47e-05, not judged | N, N, N, N, N | 4, None |
| c764_base | k_stuck | 1.13e-08 | 0.00113 | 5.65e-05, 5.65e-05, 5.65e-05, 5.65e-05, 5.65e-05 | N, N, N, N, N | 10, None |
| c764_base | keff | 7.97e-08 | 0.00797 | 0.000399, 0.000399, 0.000399, 0.000399, 0.000399 | N, N, N, N, N | 0, 7 |
| c764_base | keff_rod | 4.77e-08 | 0.00477 | 0.000238, 0.000238, 0.000238, 0.000238, 0.000238 | N, N, N, N, N | 6, 7 |
| c764_base | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_base | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c764_base | p_haling | 2.74e-07 | 0.00274 | 0.000107, 0.000107, 0.000107, 0.000107, 0.000107 | N, N, N, N, N | 6, None |
| c764_base | pbpr | 3.71e-06 | 0.0371 | 0.000322, 0.000322, not judged, 0.000322, not judged | N, N, N, N, N | 4, None |
| c764_base | rod_x | 7.84e-07 | 0.000784 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 5, 1 |
| c764_base | rpf_boc | 2e-06 | 0.02 | 0.000597, 0.000597, 0.000597, 0.000597, 0.000597 | N, N, N, N, N | 7, None |
| c764_base | rpf_max | 7.26e-06 | 0.0726 | 0.000322, 0.000322, not judged, 0.000322, not judged | N, N, N, N, N | 4, None |
| c764_base | rpf_states | 1.99e-05 | 0.199 | 0.0023, 0.0023, not judged, 0.0023, not judged | N, N, N, N, N | 4, 2 |
| c764_base | sdm | 9.17e-09 | 0.000917 | 1.53e-05, 1.53e-05, 1.53e-05, 1.53e-05, 1.53e-05 | N, N, N, N, N | 4, None |
| c764_base | shortfall | 1.63e-05 | 0.000163 | 3.46e-05, 3.46e-05, 3.46e-05, 3.46e-05, 3.46e-05 | N, N, N, N, N | 10, None |
| c764_base | violations | 3.71e-06 | 0.0371 | 0.000322, 0.000322, 1.53e-05, 0.000322, 1.53e-05 | N, N, N, N, N | 4, None |
| c764_solve_core | flux_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_solve_core | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_solve_core | power_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| problem_BWR-cost | c | 8.31e-05 | 0.000831 | 0, 0, 0, 0, 0 | N, N, N, N, N | 12, None |
| problem_BWR-cost | cv | 2.95e-06 | 0.0295 | 0, 0, 0, 0, 0 | N, N, N, N, N | 16, None |
| problem_BWR-cost | s | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| problem_BWR-margin | c | 8.31e-05 | 0.000831 | 0, 0, 0, 0, 0 | N, N, N, N, N | 12, None |
| problem_BWR-margin | cv | 2.95e-06 | 0.0295 | 0, 0, 0, 0, 0 | N, N, N, N, N | 16, None |
| problem_BWR-margin | s | 1.08e-06 | 0.0108 | 0, 0, 0, 0, 0 | N, N, N, N, N | 1, None |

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
| c240 | hot_aro | 370 | True | 2.43e-08 | 6.55e-06 | 0 |
| c240 | hot_rod | 370 | True | 3.96e-08 | 1.04e-05 | 0 |
| c240 | cold | 740 | True | 6.3e-08 | 8.65e-06 | 0 |
| c560 | hot_aro | 370 | True | 2.36e-08 | 2.97e-06 | 0 |
| c560 | hot_rod | 370 | True | 2.32e-08 | 2.39e-05 | 0 |
| c560 | cold | 740 | True | 9.27e-08 | 1.7e-05 | 0 |
| c764 | hot_aro | 370 | True | 2.87e-08 | 4.78e-06 | 0 |
| c764 | hot_rod | 370 | False | 3.28e-08 | 0.0001 | 0 |
| c764 | cold | 740 | True | 6.85e-08 | 2.77e-05 | 0 |

## Notes

- Class S verdicts are provisional until T-M3.4-5 (7.5 table provisional; Decision 3 open).
- Not checked here: CALC-012 rule R2, the existing tests, determinism.
- The V-13 result is reported apart and never changes the class verdict (Decision 1 open).
