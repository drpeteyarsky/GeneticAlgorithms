# Class check report

- Replaced version: `/home/user/ga/.devteam/bwr-toy-model/build/prototypes/solver/c1a` (commit 2de313f9fd1ecc6d00c83d6e9f746afc47066b52, MODEL_VERSION None)
- Candidate: `/home/user/ga/.devteam/bwr-toy-model/build/prototypes/solver/pl-c1a` (commit 2de313f9fd1ecc6d00c83d6e9f746afc47066b52, MODEL_VERSION None, float32: False)
- Headline: none chosen: Decision 3 (F-0153, F-0175) is open; see all five

## Verdict under each rodded-output option (7.5 open item, Decision 3)

| Option | Verdict |
|---|---|
| A: rodded outputs at the replaced version's rod positions where the step pattern differs | outside |
| B: strict 0.5% on every output as produced | outside |
| C: ARO and Haling powers only | S |
| A2: every output at the replaced version's rod positions where the step pattern differs; sensitive loadings against the converged reference | outside |
| C2: ARO and Haling powers only, every output at the replaced version's rod positions where the step pattern differs | S |

Class N: False. Not admissible because: nothing. Incomplete: ['cap hits not observable for cases adv_c240, adv_c560, adv_c764, c240_base, c240_fresh_given, c240_mode_sequence, c240_pc_off, c240_rank_kinf, c240_rank_power, c240_rods_off, c560_base, c764_base'].

## Loadings whose search step pattern differs (mode A list)

None.

## Sensitive loadings against the converged reference (mode A2)

Definition: sensitive: smooth gain (uniform +/-delta k-eff shift on every solve of the replaced version, signs that do not flip the loading's step pattern) above threshold class S limits per pcm in rpf_states (0.5% each) or ARO keff (20 pcm each); both signs flipping counts as sensitive (delta 1e-07, threshold 2.0 limits per pcm).

| Case | Loading | Label | gain (limits/pcm) | candidate vs reference (worst ratio, key) | pattern differs from reference | replaced vs reference (worst ratio, key) | replaced: keff (pcm), rpf_states (rel.), L_efpd (EFPD) |
|---|---|---|---|---|---|---|---|
| adv_c560 | 331 | search:hot_rod[1] | 3.7975855206507596 | 0.671, rpf_states | False | 0.611, rpf_states | 1.1, 0.00306, 0.0173 (as produced) |
| adv_c560 | 332 | search:hot_rod[2] | 8.826695424694606 | 0.479, rpf_states | False | 0.176, rpf_states | 0.135, 0.000881, 0.00225 (as produced) |
| adv_c764 | 191 | random[191] | 2.06326338703383 | 0.107, rpf_states | False | 6.23e-07, rpf_states | 1.69e-06, 3.11e-09, 1.66e-08 (as produced) |
| adv_c764 | 290 | random[290] | 10.664175982533532 | 0.0346, rpf_states | False | 4.22e-05, rpf_states | 0.000419, 2.11e-07, 8.83e-06 (as produced) |
| adv_c764 | 301 | decoupled:centre+diag:all-fresh | 2.9648521519914617 | 0.0573, rpf_states | False | 8.91e-08, rpf_states | 9.12e-07, 4.46e-10, 7.7e-09 (as produced) |
| adv_c764 | 333 | search:hot_rod[3] | 9.807805615428498 | 1.48, rpf_states | False | 0.548, rpf_states | 0.0408, 0.00274, 0 (as produced) |
| adv_c764 | 334 | search:hot_rod[4] | 2.301026151851738 | 0.0913, rpf_states | False | 0.00213, rpf_states | 0.00188, 1.07e-05, 9.77e-06 (as produced) |
| adv_c764 | 335 | search:hot_rod[5] | 17.79521342847529 | 0.798, rpf_states | False | 0.787, rpf_states | 1.87, 0.00393, 0.0161 (as produced) |
| adv_c764 | 336 | search:hot_rod[6] | 40.40150046578131 | 1.2, rpf_states | False | 0.00314, rpf_states | 0.00242, 1.57e-05, 3.08e-05 (as produced) |
| adv_c764 | 337 | search:hot_rod[7] | 2.897079324069466 | 0.199, rpf_states | False | 0.00158, rpf_states | 0.00163, 7.91e-06, 4.88e-05 (as produced) |
| adv_c764 | 342 | search:hot_rod[12] | 3.619254265642079 | 0.337, rpf_states | False | 0.00535, rpf_states | 0.00272, 2.67e-05, 6.8e-06 (as produced) |
| adv_c764 | 344 | search:hot_rod[14] | 5.536343873693318 | 0.333, rpf_states | False | 0.0116, rpf_states | 0.0104, 5.79e-05, 0.000691 (as produced) |
| adv_c764 | 353 | search:cold[3] | 5.5813987859849945 | 0.0352, rpf_states | False | 0.00267, rpf_states | 0.00304, 1.34e-05, 0.000108 (as produced) |
| adv_c764 | 364 | search:cold[14] | 5.797146404865258 | 0.0618, rpf_states | False | 0.152, rpf_states | 0.233, 0.000758, 0.00471 (as produced) |
| adv_c764 | 368 | search:cold[18] | 9.548126090979771 | 0.132, rpf_states | False | 0.33, rpf_states | 0.0128, 0.00165, 0.000191 (as produced) |

## Loadings outside class S, per mode

- A: adv_c764 [336]
- B: adv_c764 [336]
- C: none
- A2: adv_c764 [333, 336]
- C2: none

## Worst output per case and key

| Case | Key | max abs diff | /N ceiling | /S limit (A, B, C, A2, C2) | class (A, B, C, A2, C2) | worst loading, state |
|---|---|---|---|---|---|---|
| adv_c240 | E_states | 0.000285 | 0.285 | 0.00519, 0.00519, not judged, 0.00519, not judged | N, N, N, N, N | 303, 3 |
| adv_c240 | E_target | 4.99e-05 | 0.0499 | 0.00163, 0.00163, not judged, 0.00163, not judged | N, N, N, N, N | 303, None |
| adv_c240 | L_efpd | 0.00023 | 0.0023 | 0.000388, 0.000388, 0.000388, 0.000388, 0.000388 | N, N, N, N, N | 23, None |
| adv_c240 | R | 2.51e-07 | 0.0251 | 0.000627, 0.000627, 0.000627, 0.000627, 0.000627 | N, N, N, N, N | 303, None |
| adv_c240 | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c240 | cv | 3.51e-05 | 0.351 | 0.000525, 0.000525, not judged, 0.000525, not judged | N, N, N, N, N | 265, None |
| adv_c240 | k_stuck | 3.62e-07 | 0.0362 | 0.00181, 0.00181, 0.00181, 0.00181, 0.00181 | N, N, N, N, N | 265, None |
| adv_c240 | keff | 2.5e-07 | 0.025 | 0.00125, 0.00125, 0.00125, 0.00125, 0.00125 | N, N, N, N, N | 303, 3 |
| adv_c240 | keff_rod | 8.92e-07 | 0.0892 | 0.000299, 0.000299, 0.000299, 0.000299, 0.000299 | N, N, N, N, N | 349, 3 |
| adv_c240 | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c240 | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| adv_c240 | p_haling | 6.16e-06 | 0.0616 | 0.00322, 0.00322, 0.00322, 0.00322, 0.00322 | N, N, N, N, N | 125, None |
| adv_c240 | pbpr | 4.55e-05 | 0.455 | 0.00928, 0.00928, not judged, 0.00928, not judged | N, N, N, N, N | 303, None |
| adv_c240 | rod_x | 6.03e-06 | 0.00603 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 308, 6 |
| adv_c240 | rpf_boc | 1.13e-05 | 0.113 | 0.00268, 0.00268, 0.00268, 0.00268, 0.00268 | N, N, N, N, N | 311, None |
| adv_c240 | rpf_max | 8.9e-05 | 0.89 | 0.00928, 0.00928, not judged, 0.00928, not judged | N, N, N, N, N | 303, None |
| adv_c240 | rpf_states | 9.2e-05 | 0.92 | 0.014, 0.014, not judged, 0.014, not judged | N, N, N, N, N | 303, 2 |
| adv_c240 | sdm | 3.57e-07 | 0.0357 | 0.000595, 0.000595, 0.000595, 0.000595, 0.000595 | N, N, N, N, N | 265, None |
| adv_c240 | shortfall | 0.00023 | 0.0023 | 0.000388, 0.000388, 0.000388, 0.000388, 0.000388 | N, N, N, N, N | 23, None |
| adv_c240 | violations | 3.57e-05 | 0.357 | 0.000726, 0.000726, 0.000595, 0.000726, 0.000595 | N, N, N, N, N | 265, None |
| adv_c560 | E_states | 0.00225 | 2.25 | 0.0368, 0.0368, not judged, 0.0995, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 332, 3 |
| adv_c560 | E_target | 0.0009 | 0.9 | 0.00906, 0.00906, not judged, 0.0412, not judged | N, N, N, N, N | 332, None |
| adv_c560 | L_efpd | 0.00395 | 0.0395 | 0.00975, 0.00975, 0.00975, 0.0506, 0.00975 | N, N, N, N, N | 332, None |
| adv_c560 | R | 4.54e-07 | 0.0454 | 0.00113, 0.00113, 0.00113, 0.00206, 0.00113 | N, N, N, N, N | 332, None |
| adv_c560 | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c560 | cv | 0.000153 | 1.53 | 0.00211, 0.00211, not judged, 0.00517, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 332, None |
| adv_c560 | k_stuck | 2.92e-07 | 0.0292 | 0.00146, 0.00146, 0.00146, 0.00146, 0.00146 | N, N, N, N, N | 143, None |
| adv_c560 | keff | 2.36e-06 | 0.236 | 0.0118, 0.0118, 0.0118, 0.0601, 0.0118 | N, N, N, N, N | 332, 7 |
| adv_c560 | keff_rod | 2.36e-06 | 0.236 | 0.0118, 0.0118, 0.0118, 0.0601, 0.0118 | N, N, N, N, N | 332, 7 |
| adv_c560 | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c560 | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| adv_c560 | p_haling | 6.59e-06 | 0.0659 | 0.00628, 0.00628, 0.00628, 0.00628, 0.00628 | N, N, N, N, N | 167, None |
| adv_c560 | pbpr | 0.000153 | 1.53 | 0.0121, 0.0121, not judged, 0.0337, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 332, None |
| adv_c560 | rod_x | 3.86e-05 | 0.0386 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 332, 4 |
| adv_c560 | rpf_boc | 2.27e-05 | 0.227 | 0.0042, 0.0042, 0.0042, 0.0042, 0.0042 | N, N, N, N, N | 311, None |
| adv_c560 | rpf_max | 0.0003 | 3 | 0.0121, 0.0121, not judged, 0.0337, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 332, None |
| adv_c560 | rpf_states | 0.0033 | 33 | 0.303, 0.303, not judged, 0.671, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 332, 3 |
| adv_c560 | sdm | 4.65e-07 | 0.0465 | 0.000775, 0.000775, 0.000775, 0.00131, 0.000775 | N, N, N, N, N | 332, None |
| adv_c560 | shortfall | 0.000854 | 0.00854 | 0.000988, 0.000988, 0.000988, 0.000988, 0.000988 | N, N, N, N, N | 323, None |
| adv_c560 | violations | 0.000153 | 1.53 | 0.0121, 0.0121, 0.000531, 0.0337, 0.000531 | S, S, S, S, S | 332, None |
| adv_c764 | E_states | 0.0121 | 12.1 | 0.213, 0.213, not judged, 0.213, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 347, 5 |
| adv_c764 | E_target | 0.00751 | 7.51 | 0.0635, 0.0635, not judged, 0.0635, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 309, None |
| adv_c764 | L_efpd | 0.0336 | 0.336 | 0.0508, 0.0508, 0.0508, 0.0508, 0.0508 | N, N, N, N, N | 346, None |
| adv_c764 | R | 2.62e-06 | 0.262 | 0.00655, 0.00655, 0.00655, 0.00655, 0.00655 | N, N, N, N, N | 347, None |
| adv_c764 | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c764 | cv | 0.00182 | 18.2 | 0.0226, 0.0226, not judged, 0.0779, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 333, None |
| adv_c764 | k_stuck | 1.49e-07 | 0.0149 | 0.000743, 0.000743, 0.000743, 0.000743, 0.000743 | N, N, N, N, N | 184, None |
| adv_c764 | keff | 1.16e-05 | 1.16 | 0.058, 0.058, 0.058, 0.0946, 0.058 | S, S, S, S, S | 347, 7 |
| adv_c764 | keff_rod | 1.16e-05 | 1.16 | 0.058, 0.058, 0.058, 0.058, 0.058 | S, S, S, S, S | 347, 7 |
| adv_c764 | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c764 | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| adv_c764 | p_haling | 1.13e-05 | 0.113 | 0.00996, 0.00996, 0.00996, 0.00996, 0.00996 | N, N, N, N, N | 309, None |
| adv_c764 | pbpr | 0.00182 | 18.2 | 0.148, 0.148, not judged, 0.32, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 333, None |
| adv_c764 | rod_x | 0.000665 | 0.665 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 336, 1 |
| adv_c764 | rpf_boc | 3.66e-05 | 0.366 | 0.00379, 0.00379, 0.00379, 0.00379, 0.00379 | N, N, N, N, N | 313, None |
| adv_c764 | rpf_max | 0.00356 | 35.6 | 0.148, 0.148, not judged, 0.32, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 333, None |
| adv_c764 | rpf_states | 0.00826 | 82.6 | 1.2, 1.2, not judged, 1.48, not judged | outside, outside, S (reported, not judged), outside, S (reported, not judged) | 347, 5 |
| adv_c764 | sdm | 2.62e-06 | 0.262 | 0.00437, 0.00437, 0.00437, 0.00437, 0.00437 | N, N, N, N, N | 347, None |
| adv_c764 | shortfall | 0.00815 | 0.0815 | 0.00901, 0.00901, 0.00901, 0.00901, 0.00901 | N, N, N, N, N | 361, None |
| adv_c764 | violations | 0.00182 | 18.2 | 0.148, 0.148, 0.00437, 0.32, 0.00437 | S, S, S, S, S | 333, None |
| c240_base | E_states | 2.2e-05 | 0.022 | 0.000779, 0.000779, not judged, 0.000779, not judged | N, N, N, N, N | 1, 3 |
| c240_base | E_target | 1.18e-05 | 0.0118 | 0.000189, 0.000189, not judged, 0.000189, not judged | N, N, N, N, N | 1, None |
| c240_base | L_efpd | 0.000261 | 0.00261 | 0.000305, 0.000305, 0.000305, 0.000305, 0.000305 | N, N, N, N, N | 0, None |
| c240_base | R | 2.08e-08 | 0.00208 | 5.19e-05, 5.19e-05, 5.19e-05, 5.19e-05, 5.19e-05 | N, N, N, N, N | 5, None |
| c240_base | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_base | cv | 4.88e-06 | 0.0488 | 7.36e-05, 7.36e-05, not judged, 7.36e-05, not judged | N, N, N, N, N | 0, None |
| c240_base | k_stuck | 9.62e-08 | 0.00962 | 0.000481, 0.000481, 0.000481, 0.000481, 0.000481 | N, N, N, N, N | 6, None |
| c240_base | keff | 6.54e-08 | 0.00654 | 0.000327, 0.000327, 0.000327, 0.000327, 0.000327 | N, N, N, N, N | 0, 7 |
| c240_base | keff_rod | 9.9e-08 | 0.0099 | 0.000186, 0.000186, 0.000186, 0.000186, 0.000186 | N, N, N, N, N | 0, 7 |
| c240_base | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_base | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_base | p_haling | 1.72e-06 | 0.0172 | 0.000568, 0.000568, 0.000568, 0.000568, 0.000568 | N, N, N, N, N | 6, None |
| c240_base | pbpr | 2.62e-06 | 0.0262 | 0.000416, 0.000416, not judged, 0.000416, not judged | N, N, N, N, N | 0, None |
| c240_base | rod_x | 7.13e-07 | 0.000713 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 0, 7 |
| c240_base | rpf_boc | 9.37e-07 | 0.00937 | 0.000226, 0.000226, 0.000226, 0.000226, 0.000226 | N, N, N, N, N | 2, None |
| c240_base | rpf_max | 5.13e-06 | 0.0513 | 0.000416, 0.000416, not judged, 0.000416, not judged | N, N, N, N, N | 0, None |
| c240_base | rpf_states | 6.56e-06 | 0.0656 | 0.00129, 0.00129, not judged, 0.00129, not judged | N, N, N, N, N | 7, 3 |
| c240_base | sdm | 9.16e-08 | 0.00916 | 0.000153, 0.000153, 0.000153, 0.000153, 0.000153 | N, N, N, N, N | 6, None |
| c240_base | shortfall | 0.000115 | 0.00115 | 9.6e-05, 9.6e-05, 9.6e-05, 9.6e-05, 9.6e-05 | N, N, N, N, N | 14, None |
| c240_base | violations | 4.93e-06 | 0.0493 | 0.000416, 0.000416, 8.22e-05, 0.000416, 8.22e-05 | N, N, N, N, N | 4, None |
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
| c240_mode_sequence | E_states | 2.46e-05 | 0.0246 | 0.000653, 0.000653, not judged, 0.000653, not judged | N, N, N, N, N | 10, 3 |
| c240_mode_sequence | E_target | 1.77e-05 | 0.0177 | 0.000237, 0.000237, not judged, 0.000237, not judged | N, N, N, N, N | 12, None |
| c240_mode_sequence | L_efpd | 0.000176 | 0.00176 | 0.000318, 0.000318, 0.000318, 0.000318, 0.000318 | N, N, N, N, N | 12, None |
| c240_mode_sequence | R | 1.98e-08 | 0.00198 | 4.95e-05, 4.95e-05, 4.95e-05, 4.95e-05, 4.95e-05 | N, N, N, N, N | 1, None |
| c240_mode_sequence | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_mode_sequence | cv | 4.81e-06 | 0.0481 | 6.99e-05, 6.99e-05, not judged, 6.99e-05, not judged | N, N, N, N, N | 4, None |
| c240_mode_sequence | k_stuck | 9.62e-08 | 0.00962 | 0.000481, 0.000481, 0.000481, 0.000481, 0.000481 | N, N, N, N, N | 6, None |
| c240_mode_sequence | keff | 6.6e-08 | 0.0066 | 0.00033, 0.00033, 0.00033, 0.00033, 0.00033 | N, N, N, N, N | 12, 6 |
| c240_mode_sequence | keff_rod | 7.05e-08 | 0.00705 | 0.000239, 0.000239, 0.000239, 0.000239, 0.000239 | N, N, N, N, N | 11, 5 |
| c240_mode_sequence | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_mode_sequence | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_mode_sequence | p_haling | 1.72e-06 | 0.0172 | 0.000568, 0.000568, 0.000568, 0.000568, 0.000568 | N, N, N, N, N | 6, None |
| c240_mode_sequence | pbpr | 1.57e-06 | 0.0157 | 0.000191, 0.000191, not judged, 0.000191, not judged | N, N, N, N, N | 11, None |
| c240_mode_sequence | rod_x | 3.18e-06 | 0.00318 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 6, 2 |
| c240_mode_sequence | rpf_boc | 9.37e-07 | 0.00937 | 0.000226, 0.000226, 0.000226, 0.000226, 0.000226 | N, N, N, N, N | 2, None |
| c240_mode_sequence | rpf_max | 3.07e-06 | 0.0307 | 0.000191, 0.000191, not judged, 0.000191, not judged | N, N, N, N, N | 11, None |
| c240_mode_sequence | rpf_states | 9.56e-06 | 0.0956 | 0.00117, 0.00117, not judged, 0.00117, not judged | N, N, N, N, N | 11, 5 |
| c240_mode_sequence | sdm | 9.21e-08 | 0.00921 | 0.000154, 0.000154, 0.000154, 0.000154, 0.000154 | N, N, N, N, N | 6, None |
| c240_mode_sequence | shortfall | 0.000176 | 0.00176 | 0.000318, 0.000318, 0.000318, 0.000318, 0.000318 | N, N, N, N, N | 12, None |
| c240_mode_sequence | violations | 5.08e-06 | 0.0508 | 0.000191, 0.000191, 8.47e-05, 0.000191, 8.47e-05 | N, N, N, N, N | 1, None |
| c240_pc_off | E_states | 2.25e-05 | 0.0225 | 0.000801, 0.000801, not judged, 0.000801, not judged | N, N, N, N, N | 1, 4 |
| c240_pc_off | E_target | 1.2e-05 | 0.012 | 0.000215, 0.000215, not judged, 0.000215, not judged | N, N, N, N, N | 1, None |
| c240_pc_off | L_efpd | 0.000264 | 0.00264 | 0.000277, 0.000277, 0.000277, 0.000277, 0.000277 | N, N, N, N, N | 0, None |
| c240_pc_off | R | 2.23e-08 | 0.00223 | 5.58e-05, 5.58e-05, 5.58e-05, 5.58e-05, 5.58e-05 | N, N, N, N, N | 5, None |
| c240_pc_off | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_pc_off | cv | 4.46e-06 | 0.0446 | 6.45e-05, 6.45e-05, not judged, 6.45e-05, not judged | N, N, N, N, N | 4, None |
| c240_pc_off | k_stuck | 9.62e-08 | 0.00962 | 0.000481, 0.000481, 0.000481, 0.000481, 0.000481 | N, N, N, N, N | 6, None |
| c240_pc_off | keff | 6.46e-08 | 0.00646 | 0.000323, 0.000323, 0.000323, 0.000323, 0.000323 | N, N, N, N, N | 17, 6 |
| c240_pc_off | keff_rod | 1.01e-07 | 0.0101 | 0.000323, 0.000323, 0.000323, 0.000323, 0.000323 | N, N, N, N, N | 0, 2 |
| c240_pc_off | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_pc_off | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_pc_off | p_haling | 1.72e-06 | 0.0172 | 0.000568, 0.000568, 0.000568, 0.000568, 0.000568 | N, N, N, N, N | 6, None |
| c240_pc_off | pbpr | 3.43e-06 | 0.0343 | 0.000343, 0.000343, not judged, 0.000343, not judged | N, N, N, N, N | 17, None |
| c240_pc_off | rod_x | 7.72e-07 | 0.000772 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 10, 4 |
| c240_pc_off | rpf_boc | 9.37e-07 | 0.00937 | 0.000226, 0.000226, 0.000226, 0.000226, 0.000226 | N, N, N, N, N | 2, None |
| c240_pc_off | rpf_max | 6.7e-06 | 0.067 | 0.000343, 0.000343, not judged, 0.000343, not judged | N, N, N, N, N | 17, None |
| c240_pc_off | rpf_states | 6.7e-06 | 0.067 | 0.0013, 0.0013, not judged, 0.0013, not judged | N, N, N, N, N | 17, 6 |
| c240_pc_off | sdm | 8.26e-08 | 0.00826 | 0.000138, 0.000138, 0.000138, 0.000138, 0.000138 | N, N, N, N, N | 6, None |
| c240_pc_off | shortfall | 0.000185 | 0.00185 | 0.000277, 0.000277, 0.000277, 0.000277, 0.000277 | N, N, N, N, N | 17, None |
| c240_pc_off | violations | 4.69e-06 | 0.0469 | 0.000343, 0.000343, 7.81e-05, 0.000343, 7.81e-05 | N, N, N, N, N | 4, None |
| c240_rank_kinf | E_states | 1.36e-05 | 0.0136 | 0.000659, 0.000659, not judged, 0.000659, not judged | N, N, N, N, N | 9, 7 |
| c240_rank_kinf | E_target | 1.22e-05 | 0.0122 | 0.00013, 0.00013, not judged, 0.00013, not judged | N, N, N, N, N | 9, None |
| c240_rank_kinf | L_efpd | 2.62e-05 | 0.000262 | 2.89e-05, 2.89e-05, 2.89e-05, 2.89e-05, 2.89e-05 | N, N, N, N, N | 3, None |
| c240_rank_kinf | R | 3.98e-08 | 0.00398 | 9.96e-05, 9.96e-05, 9.96e-05, 9.96e-05, 9.96e-05 | N, N, N, N, N | 0, None |
| c240_rank_kinf | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_kinf | cv | 5.52e-06 | 0.0552 | 8.5e-05, 8.5e-05, not judged, 8.5e-05, not judged | N, N, N, N, N | 0, None |
| c240_rank_kinf | k_stuck | 9.62e-08 | 0.00962 | 0.000481, 0.000481, 0.000481, 0.000481, 0.000481 | N, N, N, N, N | 6, None |
| c240_rank_kinf | keff | 3.98e-08 | 0.00398 | 0.000199, 0.000199, 0.000199, 0.000199, 0.000199 | N, N, N, N, N | 0, 2 |
| c240_rank_kinf | keff_rod | 3.22e-08 | 0.00322 | 5.59e-05, 5.59e-05, 5.59e-05, 5.59e-05, 5.59e-05 | N, N, N, N, N | 1, 1 |
| c240_rank_kinf | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_kinf | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_rank_kinf | pbpr | 1.89e-06 | 0.0189 | 0.000352, 0.000352, not judged, 0.000352, not judged | N, N, N, N, N | 9, None |
| c240_rank_kinf | rod_x | 9.07e-08 | 9.07e-05 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 1, 1 |
| c240_rank_kinf | rpf_boc | 2.7e-06 | 0.027 | 0.00084, 0.00084, 0.00084, 0.00084, 0.00084 | N, N, N, N, N | 6, None |
| c240_rank_kinf | rpf_max | 3.69e-06 | 0.0369 | 0.000352, 0.000352, not judged, 0.000352, not judged | N, N, N, N, N | 9, None |
| c240_rank_kinf | rpf_states | 5.26e-06 | 0.0526 | 0.00105, 0.00105, not judged, 0.00105, not judged | N, N, N, N, N | 10, 6 |
| c240_rank_kinf | sdm | 8.06e-08 | 0.00806 | 0.000134, 0.000134, 0.000134, 0.000134, 0.000134 | N, N, N, N, N | 18, None |
| c240_rank_kinf | shortfall | 2.62e-05 | 0.000262 | 2.89e-05, 2.89e-05, 2.89e-05, 2.89e-05, 2.89e-05 | N, N, N, N, N | 3, None |
| c240_rank_kinf | violations | 5.52e-06 | 0.0552 | 0.000352, 0.000352, 9.2e-05, 0.000352, 9.2e-05 | N, N, N, N, N | 0, None |
| c240_rank_power | E_states | 2.21e-05 | 0.0221 | 0.000657, 0.000657, not judged, 0.000657, not judged | N, N, N, N, N | 0, 3 |
| c240_rank_power | E_target | 1.45e-05 | 0.0145 | 0.000232, 0.000232, not judged, 0.000232, not judged | N, N, N, N, N | 1, None |
| c240_rank_power | L_efpd | 0.000149 | 0.00149 | 0.000138, 0.000138, 0.000138, 0.000138, 0.000138 | N, N, N, N, N | 0, None |
| c240_rank_power | R | 4e-08 | 0.004 | 0.0001, 0.0001, 0.0001, 0.0001, 0.0001 | N, N, N, N, N | 6, None |
| c240_rank_power | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_power | cv | 5.38e-06 | 0.0538 | 7.78e-05, 7.78e-05, not judged, 7.78e-05, not judged | N, N, N, N, N | 4, None |
| c240_rank_power | k_stuck | 9.62e-08 | 0.00962 | 0.000481, 0.000481, 0.000481, 0.000481, 0.000481 | N, N, N, N, N | 6, None |
| c240_rank_power | keff | 5.91e-08 | 0.00591 | 0.000296, 0.000296, 0.000296, 0.000296, 0.000296 | N, N, N, N, N | 15, 6 |
| c240_rank_power | keff_rod | 4.59e-08 | 0.00459 | 0.000135, 0.000135, 0.000135, 0.000135, 0.000135 | N, N, N, N, N | 5, 5 |
| c240_rank_power | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_power | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_rank_power | pbpr | 1.32e-06 | 0.0132 | 0.000211, 0.000211, not judged, 0.000211, not judged | N, N, N, N, N | 8, None |
| c240_rank_power | rod_x | 8.13e-07 | 0.000813 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 6, 0 |
| c240_rank_power | rpf_boc | 2.7e-06 | 0.027 | 0.00084, 0.00084, 0.00084, 0.00084, 0.00084 | N, N, N, N, N | 6, None |
| c240_rank_power | rpf_max | 2.59e-06 | 0.0259 | 0.000211, 0.000211, not judged, 0.000211, not judged | N, N, N, N, N | 8, None |
| c240_rank_power | rpf_states | 7.13e-06 | 0.0713 | 0.00133, 0.00133, not judged, 0.00133, not judged | N, N, N, N, N | 15, 4 |
| c240_rank_power | sdm | 8.01e-08 | 0.00801 | 0.000134, 0.000134, 0.000134, 0.000134, 0.000134 | N, N, N, N, N | 18, None |
| c240_rank_power | shortfall | 6.72e-05 | 0.000672 | 0.000112, 0.000112, 0.000112, 0.000112, 0.000112 | N, N, N, N, N | 8, None |
| c240_rank_power | violations | 4.69e-06 | 0.0469 | 0.000211, 0.000211, 7.81e-05, 0.000211, 7.81e-05 | N, N, N, N, N | 4, None |
| c240_rods_off | E_states | 1.7e-05 | 0.017 | 0.000631, 0.000631, not judged, 0.000631, not judged | N, N, N, N, N | 18, 7 |
| c240_rods_off | E_target | 1.53e-05 | 0.0153 | 0.000259, 0.000259, not judged, 0.000259, not judged | N, N, N, N, N | 18, None |
| c240_rods_off | L_efpd | 6.47e-05 | 0.000647 | 7.1e-05, 7.1e-05, 7.1e-05, 7.1e-05, 7.1e-05 | N, N, N, N, N | 6, None |
| c240_rods_off | R | 4.18e-08 | 0.00418 | 0.000105, 0.000105, 0.000105, 0.000105, 0.000105 | N, N, N, N, N | 15, None |
| c240_rods_off | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rods_off | cv | 6.69e-06 | 0.0669 | 0.000103, 0.000103, not judged, 0.000103, not judged | N, N, N, N, N | 0, None |
| c240_rods_off | k_stuck | 9.62e-08 | 0.00962 | 0.000481, 0.000481, 0.000481, 0.000481, 0.000481 | N, N, N, N, N | 6, None |
| c240_rods_off | keff | 3.84e-08 | 0.00384 | 0.000192, 0.000192, 0.000192, 0.000192, 0.000192 | N, N, N, N, N | 15, 2 |
| c240_rods_off | keff_rod | 3.84e-08 | 0.00384 | 0.000192, 0.000192, 0.000192, 0.000192, 0.000192 | N, N, N, N, N | 15, 2 |
| c240_rods_off | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rods_off | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_rods_off | p_haling | 1.72e-06 | 0.0172 | 0.000568, 0.000568, 0.000568, 0.000568, 0.000568 | N, N, N, N, N | 6, None |
| c240_rods_off | pbpr | 2.18e-06 | 0.0218 | 0.000302, 0.000302, not judged, 0.000302, not judged | N, N, N, N, N | 18, None |
| c240_rods_off | rod_x | 0 | 0 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 0, 0 |
| c240_rods_off | rpf_boc | 9.37e-07 | 0.00937 | 0.000226, 0.000226, 0.000226, 0.000226, 0.000226 | N, N, N, N, N | 2, None |
| c240_rods_off | rpf_max | 4.26e-06 | 0.0426 | 0.000302, 0.000302, not judged, 0.000302, not judged | N, N, N, N, N | 18, None |
| c240_rods_off | rpf_states | 4.62e-06 | 0.0462 | 0.00121, 0.00121, not judged, 0.00121, not judged | N, N, N, N, N | 12, 5 |
| c240_rods_off | sdm | 8.44e-08 | 0.00844 | 0.000141, 0.000141, 0.000141, 0.000141, 0.000141 | N, N, N, N, N | 6, None |
| c240_rods_off | shortfall | 6.47e-05 | 0.000647 | 7.1e-05, 7.1e-05, 7.1e-05, 7.1e-05, 7.1e-05 | N, N, N, N, N | 6, None |
| c240_rods_off | violations | 5.35e-06 | 0.0535 | 0.000302, 0.000302, 8.92e-05, 0.000302, 8.92e-05 | N, N, N, N, N | 0, None |
| c240_solve_core | flux_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_solve_core | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_solve_core | power_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | E_states | 6e-05 | 0.06 | 0.00257, 0.00257, not judged, 0.00257, not judged | N, N, N, N, N | 1, 3 |
| c560_base | E_target | 2.35e-05 | 0.0235 | 0.000365, 0.000365, not judged, 0.000365, not judged | N, N, N, N, N | 1, None |
| c560_base | L_efpd | 0.000219 | 0.00219 | 0.000197, 0.000197, 0.000197, 0.000197, 0.000197 | N, N, N, N, N | 9, None |
| c560_base | R | 3e-08 | 0.003 | 7.49e-05, 7.49e-05, 7.49e-05, 7.49e-05, 7.49e-05 | N, N, N, N, N | 0, None |
| c560_base | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | cv | 5.67e-06 | 0.0567 | 8.21e-05, 8.21e-05, not judged, 8.21e-05, not judged | N, N, N, N, N | 5, None |
| c560_base | k_stuck | 2.3e-08 | 0.0023 | 0.000115, 0.000115, 0.000115, 0.000115, 0.000115 | N, N, N, N, N | 4, None |
| c560_base | keff | 5.74e-08 | 0.00574 | 0.000287, 0.000287, 0.000287, 0.000287, 0.000287 | N, N, N, N, N | 6, 2 |
| c560_base | keff_rod | 1.18e-07 | 0.0118 | 0.000206, 0.000206, 0.000206, 0.000206, 0.000206 | N, N, N, N, N | 0, 1 |
| c560_base | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c560_base | p_haling | 2.72e-06 | 0.0272 | 0.00102, 0.00102, 0.00102, 0.00102, 0.00102 | N, N, N, N, N | 10, None |
| c560_base | pbpr | 8.3e-06 | 0.083 | 0.00092, 0.00092, not judged, 0.00092, not judged | N, N, N, N, N | 5, None |
| c560_base | rod_x | 2.91e-06 | 0.00291 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 6, 2 |
| c560_base | rpf_boc | 6.5e-06 | 0.065 | 0.00113, 0.00113, 0.00113, 0.00113, 0.00113 | N, N, N, N, N | 7, None |
| c560_base | rpf_max | 1.62e-05 | 0.162 | 0.00092, 0.00092, not judged, 0.00092, not judged | N, N, N, N, N | 5, None |
| c560_base | rpf_states | 2.22e-05 | 0.222 | 0.00456, 0.00456, not judged, 0.00456, not judged | N, N, N, N, N | 1, 4 |
| c560_base | sdm | 2.63e-08 | 0.00263 | 4.38e-05, 4.38e-05, 4.38e-05, 4.38e-05, 4.38e-05 | N, N, N, N, N | 5, None |
| c560_base | shortfall | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | violations | 8.3e-06 | 0.083 | 0.00092, 0.00092, 4.38e-05, 0.00092, 4.38e-05 | N, N, N, N, N | 5, None |
| c560_solve_core | flux_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_solve_core | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_solve_core | power_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_base | E_states | 0.000151 | 0.151 | 0.00304, 0.00304, not judged, 0.00304, not judged | N, N, N, N, N | 1, 3 |
| c764_base | E_target | 3.29e-05 | 0.0329 | 0.000287, 0.000287, not judged, 0.000287, not judged | N, N, N, N, N | 1, None |
| c764_base | L_efpd | 6.69e-05 | 0.000669 | 0.000168, 0.000168, 0.000168, 0.000168, 0.000168 | N, N, N, N, N | 3, None |
| c764_base | R | 2.01e-08 | 0.00201 | 5.03e-05, 5.03e-05, 5.03e-05, 5.03e-05, 5.03e-05 | N, N, N, N, N | 0, None |
| c764_base | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_base | cv | 5.54e-05 | 0.554 | 0.000666, 0.000666, not judged, 0.000666, not judged | N, N, N, N, N | 1, None |
| c764_base | k_stuck | 6.16e-08 | 0.00616 | 0.000308, 0.000308, 0.000308, 0.000308, 0.000308 | N, N, N, N, N | 5, None |
| c764_base | keff | 6.84e-08 | 0.00684 | 0.000342, 0.000342, 0.000342, 0.000342, 0.000342 | N, N, N, N, N | 1, 7 |
| c764_base | keff_rod | 3.24e-07 | 0.0324 | 0.000195, 0.000195, 0.000195, 0.000195, 0.000195 | N, N, N, N, N | 3, 1 |
| c764_base | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_base | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c764_base | p_haling | 7.29e-06 | 0.0729 | 0.00226, 0.00226, 0.00226, 0.00226, 0.00226 | N, N, N, N, N | 2, None |
| c764_base | pbpr | 5.62e-05 | 0.562 | 0.00242, 0.00242, not judged, 0.00242, not judged | N, N, N, N, N | 1, None |
| c764_base | rod_x | 2.42e-06 | 0.00242 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 10, 0 |
| c764_base | rpf_boc | 8.31e-06 | 0.0831 | 0.00171, 0.00171, 0.00171, 0.00171, 0.00171 | N, N, N, N, N | 4, None |
| c764_base | rpf_max | 0.00011 | 1.1 | 0.00242, 0.00242, not judged, 0.00242, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 1, None |
| c764_base | rpf_states | 0.000159 | 1.59 | 0.014, 0.014, not judged, 0.014, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 3, 3 |
| c764_base | sdm | 5.99e-08 | 0.00599 | 9.98e-05, 9.98e-05, 9.98e-05, 9.98e-05, 9.98e-05 | N, N, N, N, N | 3, None |
| c764_base | shortfall | 5.33e-05 | 0.000533 | 0.000123, 0.000123, 0.000123, 0.000123, 0.000123 | N, N, N, N, N | 9, None |
| c764_base | violations | 5.62e-05 | 0.562 | 0.00242, 0.00242, 2.75e-05, 0.00242, 2.75e-05 | N, N, N, N, N | 1, None |
| c764_solve_core | flux_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_solve_core | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_solve_core | power_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| problem_BWR-cost | c | 0.000115 | 0.00115 | 0, 0, 0, 0, 0 | N, N, N, N, N | 14, None |
| problem_BWR-cost | cv | 4.88e-06 | 0.0488 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| problem_BWR-cost | s | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| problem_BWR-margin | c | 0.000115 | 0.00115 | 0, 0, 0, 0, 0 | N, N, N, N, N | 14, None |
| problem_BWR-margin | cv | 4.88e-06 | 0.0488 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| problem_BWR-margin | s | 2.62e-06 | 0.0262 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |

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
