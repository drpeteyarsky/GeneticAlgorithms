# Class check report

- Replaced version: `/home/user/ga/.devteam/bwr-toy-model/build/prototypes/solver/c1a+c1b` (commit 2de313f9fd1ecc6d00c83d6e9f746afc47066b52, MODEL_VERSION None)
- Candidate: `/home/user/ga/.devteam/bwr-toy-model/build/prototypes/solver/pl-c1a+c1b` (commit 2de313f9fd1ecc6d00c83d6e9f746afc47066b52, MODEL_VERSION None, float32: True)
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

Float32 rule (7.5): {'threads1': False, 'threads4': False, 'reversed': False, 'classN_shown': False}

## Loadings whose search step pattern differs (mode A list)

None.

## Sensitive loadings against the converged reference (mode A2)

Definition: sensitive: smooth gain (uniform +/-delta k-eff shift on every solve of the replaced version, signs that do not flip the loading's step pattern) above threshold class S limits per pcm in rpf_states (0.5% each) or ARO keff (20 pcm each); both signs flipping counts as sensitive (delta 1e-07, threshold 2.0 limits per pcm).

| Case | Loading | Label | gain (limits/pcm) | candidate vs reference (worst ratio, key) | pattern differs from reference | replaced vs reference (worst ratio, key) | replaced: keff (pcm), rpf_states (rel.), L_efpd (EFPD) |
|---|---|---|---|---|---|---|---|
| adv_c560 | 331 | search:hot_rod[1] | 6.5341357375311215 | 0.639, rpf_states | False | 0.594, rpf_states | 1.07, 0.00297, 0.0168 (as produced) |
| adv_c560 | 332 | search:hot_rod[2] | 9.0662668200099 | 0.439, rpf_states | False | 0.19, rpf_states | 0.144, 0.000948, 0.00241 (as produced) |
| adv_c764 | 191 | random[191] | 2.063264905699032 | 0.0132, rpf_states | False | 0.000296, rpf_states | 0.000784, 1.48e-06, 7.58e-06 (as produced) |
| adv_c764 | 290 | random[290] | 10.66400525646986 | 0.0419, rpf_states | False | 3.94e-05, rpf_states | 1.84e-05, 1.97e-07, 4.17e-07 (as produced) |
| adv_c764 | 301 | decoupled:centre+diag:all-fresh | 2.964851820454675 | 0.0508, rpf_states | False | 8.33e-06, rpf_states | 7.86e-05, 4.16e-08, 6.03e-07 (as produced) |
| adv_c764 | 333 | search:hot_rod[3] | 11.439884113959248 | 1.35, rpf_states | False | 0.524, rpf_states | 0.0391, 0.00262, 0 (as produced) |
| adv_c764 | 334 | search:hot_rod[4] | 2.310476448737187 | 0.0921, rpf_states | False | 0.00176, rpf_states | 0.00155, 8.81e-06, 7.81e-06 (as produced) |
| adv_c764 | 335 | search:hot_rod[5] | 18.682823870887344 | 0.807, rpf_states | False | 0.785, rpf_states | 1.87, 0.00393, 0.0161 (as produced) |
| adv_c764 | 336 | search:hot_rod[6] | 40.398193946876 | 1.13, rpf_states | False | 0.00223, rpf_states | 0.00171, 1.11e-05, 2.63e-05 (as produced) |
| adv_c764 | 337 | search:hot_rod[7] | 2.9380012808487748 | 0.205, rpf_states | False | 0.00166, rpf_states | 0.00171, 8.28e-06, 5.14e-05 (as produced) |
| adv_c764 | 342 | search:hot_rod[12] | 3.6781383997908326 | 0.377, rpf_states | False | 0.00297, rpf_states | 0.00169, 1.49e-05, 4.24e-06 (as produced) |
| adv_c764 | 344 | search:hot_rod[14] | 5.611297128093662 | 0.33, rpf_states | False | 0.017, rpf_states | 0.0152, 8.49e-05, 0.00101 (as produced) |
| adv_c764 | 353 | search:cold[3] | 5.575340297130025 | 0.0345, rpf_states | False | 0.00326, rpf_states | 0.00371, 1.63e-05, 0.000132 (as produced) |
| adv_c764 | 364 | search:cold[14] | 5.741844303305124 | 0.0614, rpf_states | False | 0.148, rpf_states | 0.228, 0.00074, 0.0046 (as produced) |
| adv_c764 | 368 | search:cold[18] | 11.462452765110047 | 0.142, rpf_states | False | 0.293, rpf_states | 0.0115, 0.00146, 0.000173 (as produced) |

## Loadings outside class S, per mode

- A: adv_c764 [336]
- B: adv_c764 [336]
- C: none
- A2: adv_c764 [333, 336]
- C2: none

## Worst output per case and key

| Case | Key | max abs diff | /N ceiling | /S limit (A, B, C, A2, C2) | class (A, B, C, A2, C2) | worst loading, state |
|---|---|---|---|---|---|---|
| adv_c240 | E_states | 0.000281 | 0.281 | 0.00499, 0.00499, not judged, 0.00499, not judged | N, N, N, N, N | 303, 3 |
| adv_c240 | E_target | 4.36e-05 | 0.0436 | 0.000488, 0.000488, not judged, 0.000488, not judged | N, N, N, N, N | 303, None |
| adv_c240 | L_efpd | 0.000192 | 0.00192 | 0.000233, 0.000233, 0.000233, 0.000233, 0.000233 | N, N, N, N, N | 311, None |
| adv_c240 | R | 2.56e-07 | 0.0256 | 0.000641, 0.000641, 0.000641, 0.000641, 0.000641 | N, N, N, N, N | 303, None |
| adv_c240 | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c240 | cv | 5.77e-06 | 0.0577 | 8.46e-05, 8.46e-05, not judged, 8.46e-05, not judged | N, N, N, N, N | 64, None |
| adv_c240 | k_stuck | 7.26e-08 | 0.00726 | 0.000363, 0.000363, 0.000363, 0.000363, 0.000363 | N, N, N, N, N | 197, None |
| adv_c240 | keff | 2.56e-07 | 0.0256 | 0.00128, 0.00128, 0.00128, 0.00128, 0.00128 | N, N, N, N, N | 303, 3 |
| adv_c240 | keff_rod | 1.89e-07 | 0.0189 | 0.000252, 0.000252, 0.000252, 0.000252, 0.000252 | N, N, N, N, N | 86, 3 |
| adv_c240 | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c240 | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| adv_c240 | p_haling | 4.6e-07 | 0.0046 | 0.000245, 0.000245, 0.000245, 0.000245, 0.000245 | N, N, N, N, N | 103, None |
| adv_c240 | pbpr | 4.62e-05 | 0.462 | 0.00943, 0.00943, not judged, 0.00943, not judged | N, N, N, N, N | 303, None |
| adv_c240 | rod_x | 1.83e-06 | 0.00183 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 309, 6 |
| adv_c240 | rpf_boc | 1.13e-05 | 0.113 | 0.00137, 0.00137, 0.00137, 0.00137, 0.00137 | N, N, N, N, N | 311, None |
| adv_c240 | rpf_max | 9.05e-05 | 0.905 | 0.00943, 0.00943, not judged, 0.00943, not judged | N, N, N, N, N | 303, None |
| adv_c240 | rpf_states | 9.16e-05 | 0.916 | 0.0137, 0.0137, not judged, 0.0137, not judged | N, N, N, N, N | 303, 2 |
| adv_c240 | sdm | 2.59e-07 | 0.0259 | 0.000431, 0.000431, 0.000431, 0.000431, 0.000431 | N, N, N, N, N | 303, None |
| adv_c240 | shortfall | 0.000192 | 0.00192 | 0.000233, 0.000233, 0.000233, 0.000233, 0.000233 | N, N, N, N, N | 311, None |
| adv_c240 | violations | 5.89e-06 | 0.0589 | 0.000823, 0.000823, 9.82e-05, 0.000823, 9.82e-05 | N, N, N, N, N | 64, None |
| adv_c560 | E_states | 0.00185 | 1.85 | 0.0333, 0.0333, not judged, 0.0944, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 332, 3 |
| adv_c560 | E_target | 0.000743 | 0.743 | 0.00562, 0.00562, not judged, 0.0392, not judged | N, N, N, N, N | 332, None |
| adv_c560 | L_efpd | 0.00766 | 0.0766 | 0.008, 0.008, 0.008, 0.0481, 0.008 | N, N, N, N, N | 309, None |
| adv_c560 | R | 3.81e-07 | 0.0381 | 0.000952, 0.000952, 0.000952, 0.00199, 0.000952 | N, N, N, N, N | 332, None |
| adv_c560 | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c560 | cv | 0.000126 | 1.26 | 0.00174, 0.00174, not judged, 0.0049, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 332, None |
| adv_c560 | k_stuck | 1.8e-07 | 0.018 | 0.000902, 0.000902, 0.000902, 0.000902, 0.000902 | N, N, N, N, N | 162, None |
| adv_c560 | keff | 1.94e-06 | 0.194 | 0.00969, 0.00969, 0.00969, 0.0571, 0.00969 | N, N, N, N, N | 332, 7 |
| adv_c560 | keff_rod | 1.94e-06 | 0.194 | 0.00969, 0.00969, 0.00969, 0.0571, 0.00969 | N, N, N, N, N | 332, 7 |
| adv_c560 | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c560 | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| adv_c560 | p_haling | 7.36e-07 | 0.00736 | 0.000567, 0.000567, 0.000567, 0.000567, 0.000567 | N, N, N, N, N | 308, None |
| adv_c560 | pbpr | 0.000126 | 1.26 | 0.00995, 0.00995, not judged, 0.032, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 332, None |
| adv_c560 | rod_x | 3.22e-05 | 0.0322 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 332, 4 |
| adv_c560 | rpf_boc | 2.45e-05 | 0.245 | 0.0023, 0.0023, 0.0023, 0.0023, 0.0023 | N, N, N, N, N | 312, None |
| adv_c560 | rpf_max | 0.000247 | 2.47 | 0.00995, 0.00995, not judged, 0.032, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 332, None |
| adv_c560 | rpf_states | 0.00272 | 27.2 | 0.25, 0.25, not judged, 0.639, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 332, 3 |
| adv_c560 | sdm | 3.81e-07 | 0.0381 | 0.000634, 0.000634, 0.000634, 0.00133, 0.000634 | N, N, N, N, N | 332, None |
| adv_c560 | shortfall | 0.000762 | 0.00762 | 0.00103, 0.00103, 0.00103, 0.00103, 0.00103 | N, N, N, N, N | 323, None |
| adv_c560 | violations | 0.000126 | 1.26 | 0.00995, 0.00995, 0.000472, 0.032, 0.000472 | S, S, S, S, S | 332, None |
| adv_c764 | E_states | 0.012 | 12 | 0.201, 0.201, not judged, 0.201, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 347, 5 |
| adv_c764 | E_target | 0.00707 | 7.07 | 0.0598, 0.0598, not judged, 0.0598, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 309, None |
| adv_c764 | L_efpd | 0.0349 | 0.349 | 0.0502, 0.0502, 0.0502, 0.0502, 0.0502 | N, N, N, N, N | 346, None |
| adv_c764 | R | 2.59e-06 | 0.259 | 0.00649, 0.00649, 0.00649, 0.00649, 0.00649 | N, N, N, N, N | 347, None |
| adv_c764 | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c764 | cv | 0.00159 | 15.9 | 0.0198, 0.0198, not judged, 0.0788, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 333, None |
| adv_c764 | k_stuck | 1.01e-07 | 0.0101 | 0.000505, 0.000505, 0.000505, 0.000505, 0.000505 | N, N, N, N, N | 201, None |
| adv_c764 | keff | 1.15e-05 | 1.15 | 0.0574, 0.0574, 0.0574, 0.0957, 0.0574 | S, S, S, S, S | 347, 7 |
| adv_c764 | keff_rod | 1.15e-05 | 1.15 | 0.0574, 0.0574, 0.0574, 0.0574, 0.0574 | S, S, S, S, S | 347, 7 |
| adv_c764 | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c764 | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| adv_c764 | p_haling | 5.25e-06 | 0.0525 | 0.000647, 0.000647, 0.000647, 0.000647, 0.000647 | N, N, N, N, N | 338, None |
| adv_c764 | pbpr | 0.00159 | 15.9 | 0.146, 0.146, not judged, 0.323, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 333, None |
| adv_c764 | rod_x | 0.000628 | 0.628 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 336, 1 |
| adv_c764 | rpf_boc | 3.94e-05 | 0.394 | 0.00332, 0.00332, 0.00332, 0.00332, 0.00332 | N, N, N, N, N | 313, None |
| adv_c764 | rpf_max | 0.00312 | 31.2 | 0.146, 0.146, not judged, 0.323, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 333, None |
| adv_c764 | rpf_states | 0.00818 | 81.8 | 1.13, 1.13, not judged, 1.35, not judged | outside, outside, S (reported, not judged), outside, S (reported, not judged) | 347, 5 |
| adv_c764 | sdm | 2.59e-06 | 0.259 | 0.00432, 0.00432, 0.00432, 0.00432, 0.00432 | N, N, N, N, N | 347, None |
| adv_c764 | shortfall | 0.00842 | 0.0842 | 0.0116, 0.0116, 0.0116, 0.0116, 0.0116 | N, N, N, N, N | 361, None |
| adv_c764 | violations | 0.00159 | 15.9 | 0.146, 0.146, 0.00432, 0.323, 0.00432 | S, S, S, S, S | 333, None |
| c240_base | E_states | 2.75e-05 | 0.0275 | 0.000776, 0.000776, not judged, 0.000776, not judged | N, N, N, N, N | 1, 3 |
| c240_base | E_target | 1.34e-05 | 0.0134 | 0.000216, 0.000216, not judged, 0.000216, not judged | N, N, N, N, N | 1, None |
| c240_base | L_efpd | 0.000128 | 0.00128 | 0.000106, 0.000106, 0.000106, 0.000106, 0.000106 | N, N, N, N, N | 14, None |
| c240_base | R | 2.74e-08 | 0.00274 | 6.85e-05, 6.85e-05, 6.85e-05, 6.85e-05, 6.85e-05 | N, N, N, N, N | 17, None |
| c240_base | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_base | cv | 3.2e-06 | 0.032 | 4.71e-05, 4.71e-05, not judged, 4.71e-05, not judged | N, N, N, N, N | 17, None |
| c240_base | k_stuck | 1.86e-08 | 0.00186 | 9.28e-05, 9.28e-05, 9.28e-05, 9.28e-05, 9.28e-05 | N, N, N, N, N | 20, None |
| c240_base | keff | 3.44e-08 | 0.00344 | 0.000172, 0.000172, 0.000172, 0.000172, 0.000172 | N, N, N, N, N | 14, 3 |
| c240_base | keff_rod | 5.1e-08 | 0.0051 | 0.000103, 0.000103, 0.000103, 0.000103, 0.000103 | N, N, N, N, N | 20, 3 |
| c240_base | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_base | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_base | p_haling | 3.04e-07 | 0.00304 | 0.000108, 0.000108, 0.000108, 0.000108, 0.000108 | N, N, N, N, N | 5, None |
| c240_base | pbpr | 1.64e-06 | 0.0164 | 0.000264, 0.000264, not judged, 0.000264, not judged | N, N, N, N, N | 6, None |
| c240_base | rod_x | 5.72e-07 | 0.000572 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 17, 3 |
| c240_base | rpf_boc | 9.69e-07 | 0.00969 | 0.000254, 0.000254, 0.000254, 0.000254, 0.000254 | N, N, N, N, N | 13, None |
| c240_base | rpf_max | 3.21e-06 | 0.0321 | 0.000264, 0.000264, not judged, 0.000264, not judged | N, N, N, N, N | 6, None |
| c240_base | rpf_states | 6.95e-06 | 0.0695 | 0.00122, 0.00122, not judged, 0.00122, not judged | N, N, N, N, N | 1, 4 |
| c240_base | sdm | 2.74e-08 | 0.00274 | 4.57e-05, 4.57e-05, 4.57e-05, 4.57e-05, 4.57e-05 | N, N, N, N, N | 2, None |
| c240_base | shortfall | 0.000128 | 0.00128 | 0.000106, 0.000106, 0.000106, 0.000106, 0.000106 | N, N, N, N, N | 14, None |
| c240_base | violations | 2.44e-06 | 0.0244 | 0.000264, 0.000264, 4.07e-05, 0.000264, 4.07e-05 | N, N, N, N, N | 17, None |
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
| c240_mode_sequence | E_states | 2.47e-05 | 0.0247 | 0.000655, 0.000655, not judged, 0.000655, not judged | N, N, N, N, N | 10, 3 |
| c240_mode_sequence | E_target | 8.52e-06 | 0.00852 | 0.000133, 0.000133, not judged, 0.000133, not judged | N, N, N, N, N | 3, None |
| c240_mode_sequence | L_efpd | 6.82e-05 | 0.000682 | 0.000123, 0.000123, 0.000123, 0.000123, 0.000123 | N, N, N, N, N | 12, None |
| c240_mode_sequence | R | 1.41e-08 | 0.00141 | 3.51e-05, 3.51e-05, 3.51e-05, 3.51e-05, 3.51e-05 | N, N, N, N, N | 13, None |
| c240_mode_sequence | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_mode_sequence | cv | 2.12e-06 | 0.0212 | 3.15e-05, 3.15e-05, not judged, 3.15e-05, not judged | N, N, N, N, N | 5, None |
| c240_mode_sequence | k_stuck | 1.86e-08 | 0.00186 | 9.28e-05, 9.28e-05, 9.28e-05, 9.28e-05, 9.28e-05 | N, N, N, N, N | 20, None |
| c240_mode_sequence | keff | 3.03e-08 | 0.00303 | 0.000152, 0.000152, 0.000152, 0.000152, 0.000152 | N, N, N, N, N | 16, 5 |
| c240_mode_sequence | keff_rod | 4.92e-08 | 0.00492 | 0.000108, 0.000108, 0.000108, 0.000108, 0.000108 | N, N, N, N, N | 14, 1 |
| c240_mode_sequence | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_mode_sequence | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_mode_sequence | p_haling | 3.04e-07 | 0.00304 | 0.000108, 0.000108, 0.000108, 0.000108, 0.000108 | N, N, N, N, N | 5, None |
| c240_mode_sequence | pbpr | 1.55e-06 | 0.0155 | 0.000172, 0.000172, not judged, 0.000172, not judged | N, N, N, N, N | 4, None |
| c240_mode_sequence | rod_x | 3.59e-06 | 0.00359 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 6, 2 |
| c240_mode_sequence | rpf_boc | 9.69e-07 | 0.00969 | 0.000254, 0.000254, 0.000254, 0.000254, 0.000254 | N, N, N, N, N | 13, None |
| c240_mode_sequence | rpf_max | 3.02e-06 | 0.0302 | 0.000172, 0.000172, not judged, 0.000172, not judged | N, N, N, N, N | 4, None |
| c240_mode_sequence | rpf_states | 6.42e-06 | 0.0642 | 0.0013, 0.0013, not judged, 0.0013, not judged | N, N, N, N, N | 10, 4 |
| c240_mode_sequence | sdm | 2.59e-08 | 0.00259 | 4.31e-05, 4.31e-05, 4.31e-05, 4.31e-05, 4.31e-05 | N, N, N, N, N | 2, None |
| c240_mode_sequence | shortfall | 6.82e-05 | 0.000682 | 0.000123, 0.000123, 0.000123, 0.000123, 0.000123 | N, N, N, N, N | 12, None |
| c240_mode_sequence | violations | 1.55e-06 | 0.0155 | 0.000172, 0.000172, 2.44e-05, 0.000172, 2.44e-05 | N, N, N, N, N | 4, None |
| c240_pc_off | E_states | 3.29e-05 | 0.0329 | 0.000825, 0.000825, not judged, 0.000825, not judged | N, N, N, N, N | 1, 4 |
| c240_pc_off | E_target | 1.7e-05 | 0.017 | 0.000253, 0.000253, not judged, 0.000253, not judged | N, N, N, N, N | 1, None |
| c240_pc_off | L_efpd | 0.000126 | 0.00126 | 0.000196, 0.000196, 0.000196, 0.000196, 0.000196 | N, N, N, N, N | 8, None |
| c240_pc_off | R | 2.26e-08 | 0.00226 | 5.66e-05, 5.66e-05, 5.66e-05, 5.66e-05, 5.66e-05 | N, N, N, N, N | 1, None |
| c240_pc_off | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_pc_off | cv | 2.9e-06 | 0.029 | 4.3e-05, 4.3e-05, not judged, 4.3e-05, not judged | N, N, N, N, N | 5, None |
| c240_pc_off | k_stuck | 1.86e-08 | 0.00186 | 9.28e-05, 9.28e-05, 9.28e-05, 9.28e-05, 9.28e-05 | N, N, N, N, N | 20, None |
| c240_pc_off | keff | 4.23e-08 | 0.00423 | 0.000212, 0.000212, 0.000212, 0.000212, 0.000212 | N, N, N, N, N | 8, 5 |
| c240_pc_off | keff_rod | 4.65e-08 | 0.00465 | 0.000188, 0.000188, 0.000188, 0.000188, 0.000188 | N, N, N, N, N | 13, 3 |
| c240_pc_off | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_pc_off | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_pc_off | p_haling | 3.04e-07 | 0.00304 | 0.000108, 0.000108, 0.000108, 0.000108, 0.000108 | N, N, N, N, N | 5, None |
| c240_pc_off | pbpr | 1.57e-06 | 0.0157 | 0.000254, 0.000254, not judged, 0.000254, not judged | N, N, N, N, N | 16, None |
| c240_pc_off | rod_x | 7.2e-07 | 0.00072 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 1, 1 |
| c240_pc_off | rpf_boc | 9.69e-07 | 0.00969 | 0.000254, 0.000254, 0.000254, 0.000254, 0.000254 | N, N, N, N, N | 13, None |
| c240_pc_off | rpf_max | 3.06e-06 | 0.0306 | 0.000254, 0.000254, not judged, 0.000254, not judged | N, N, N, N, N | 16, None |
| c240_pc_off | rpf_states | 8.12e-06 | 0.0812 | 0.00131, 0.00131, not judged, 0.00131, not judged | N, N, N, N, N | 1, 4 |
| c240_pc_off | sdm | 2.96e-08 | 0.00296 | 4.93e-05, 4.93e-05, 4.93e-05, 4.93e-05, 4.93e-05 | N, N, N, N, N | 2, None |
| c240_pc_off | shortfall | 0.000126 | 0.00126 | 0.000196, 0.000196, 0.000196, 0.000196, 0.000196 | N, N, N, N, N | 8, None |
| c240_pc_off | violations | 2.18e-06 | 0.0218 | 0.000254, 0.000254, 3.63e-05, 0.000254, 3.63e-05 | N, N, N, N, N | 5, None |
| c240_rank_kinf | E_states | 7.63e-06 | 0.00763 | 0.00021, 0.00021, not judged, 0.00021, not judged | N, N, N, N, N | 7, 3 |
| c240_rank_kinf | E_target | 7.08e-06 | 0.00708 | 0.000117, 0.000117, not judged, 0.000117, not judged | N, N, N, N, N | 18, None |
| c240_rank_kinf | L_efpd | 3.62e-05 | 0.000362 | 3.83e-05, 3.83e-05, 3.83e-05, 3.83e-05, 3.83e-05 | N, N, N, N, N | 7, None |
| c240_rank_kinf | R | 2.92e-08 | 0.00292 | 7.29e-05, 7.29e-05, 7.29e-05, 7.29e-05, 7.29e-05 | N, N, N, N, N | 6, None |
| c240_rank_kinf | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_kinf | cv | 1.84e-06 | 0.0184 | 2.71e-05, 2.71e-05, not judged, 2.71e-05, not judged | N, N, N, N, N | 17, None |
| c240_rank_kinf | k_stuck | 1.86e-08 | 0.00186 | 9.28e-05, 9.28e-05, 9.28e-05, 9.28e-05, 9.28e-05 | N, N, N, N, N | 20, None |
| c240_rank_kinf | keff | 3.23e-08 | 0.00323 | 0.000161, 0.000161, 0.000161, 0.000161, 0.000161 | N, N, N, N, N | 6, 0 |
| c240_rank_kinf | keff_rod | 3.14e-08 | 0.00314 | 4.92e-05, 4.92e-05, 4.92e-05, 4.92e-05, 4.92e-05 | N, N, N, N, N | 0, 2 |
| c240_rank_kinf | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_kinf | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_rank_kinf | pbpr | 7.51e-07 | 0.00751 | 0.000136, 0.000136, not judged, 0.000136, not judged | N, N, N, N, N | 1, None |
| c240_rank_kinf | rod_x | 8.54e-08 | 8.54e-05 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 4, 1 |
| c240_rank_kinf | rpf_boc | 2.68e-06 | 0.0268 | 0.00084, 0.00084, 0.00084, 0.00084, 0.00084 | N, N, N, N, N | 6, None |
| c240_rank_kinf | rpf_max | 1.47e-06 | 0.0147 | 0.000136, 0.000136, not judged, 0.000136, not judged | N, N, N, N, N | 1, None |
| c240_rank_kinf | rpf_states | 5.24e-06 | 0.0524 | 0.00087, 0.00087, not judged, 0.00087, not judged | N, N, N, N, N | 10, 6 |
| c240_rank_kinf | sdm | 2.92e-08 | 0.00292 | 4.87e-05, 4.87e-05, 4.87e-05, 4.87e-05, 4.87e-05 | N, N, N, N, N | 6, None |
| c240_rank_kinf | shortfall | 3.62e-05 | 0.000362 | 3.83e-05, 3.83e-05, 3.83e-05, 3.83e-05, 3.83e-05 | N, N, N, N, N | 7, None |
| c240_rank_kinf | violations | 2.01e-06 | 0.0201 | 0.000136, 0.000136, 3.35e-05, 0.000136, 3.35e-05 | N, N, N, N, N | 5, None |
| c240_rank_power | E_states | 2.05e-05 | 0.0205 | 0.000655, 0.000655, not judged, 0.000655, not judged | N, N, N, N, N | 1, 4 |
| c240_rank_power | E_target | 1.68e-05 | 0.0168 | 0.000267, 0.000267, not judged, 0.000267, not judged | N, N, N, N, N | 1, None |
| c240_rank_power | L_efpd | 8.55e-05 | 0.000855 | 0.000116, 0.000116, 0.000116, 0.000116, 0.000116 | N, N, N, N, N | 0, None |
| c240_rank_power | R | 4.1e-08 | 0.0041 | 0.000102, 0.000102, 0.000102, 0.000102, 0.000102 | N, N, N, N, N | 6, None |
| c240_rank_power | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_power | cv | 2.4e-06 | 0.024 | 3.63e-05, 3.63e-05, not judged, 3.63e-05, not judged | N, N, N, N, N | 8, None |
| c240_rank_power | k_stuck | 1.86e-08 | 0.00186 | 9.28e-05, 9.28e-05, 9.28e-05, 9.28e-05, 9.28e-05 | N, N, N, N, N | 20, None |
| c240_rank_power | keff | 3.38e-08 | 0.00338 | 0.000169, 0.000169, 0.000169, 0.000169, 0.000169 | N, N, N, N, N | 8, 5 |
| c240_rank_power | keff_rod | 3.07e-08 | 0.00307 | 8.71e-05, 8.71e-05, 8.71e-05, 8.71e-05, 8.71e-05 | N, N, N, N, N | 8, 2 |
| c240_rank_power | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_power | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_rank_power | pbpr | 1.48e-06 | 0.0148 | 0.000224, 0.000224, not judged, 0.000224, not judged | N, N, N, N, N | 7, None |
| c240_rank_power | rod_x | 8.08e-07 | 0.000808 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 6, 0 |
| c240_rank_power | rpf_boc | 2.68e-06 | 0.0268 | 0.00084, 0.00084, 0.00084, 0.00084, 0.00084 | N, N, N, N, N | 6, None |
| c240_rank_power | rpf_max | 2.89e-06 | 0.0289 | 0.000224, 0.000224, not judged, 0.000224, not judged | N, N, N, N, N | 7, None |
| c240_rank_power | rpf_states | 7.17e-06 | 0.0717 | 0.00117, 0.00117, not judged, 0.00117, not judged | N, N, N, N, N | 15, 4 |
| c240_rank_power | sdm | 4.11e-08 | 0.00411 | 6.85e-05, 6.85e-05, 6.85e-05, 6.85e-05, 6.85e-05 | N, N, N, N, N | 6, None |
| c240_rank_power | shortfall | 6.93e-05 | 0.000693 | 0.000116, 0.000116, 0.000116, 0.000116, 0.000116 | N, N, N, N, N | 8, None |
| c240_rank_power | violations | 1.69e-06 | 0.0169 | 0.000224, 0.000224, 2.82e-05, 0.000224, 2.82e-05 | N, N, N, N, N | 15, None |
| c240_rods_off | E_states | 1.2e-05 | 0.012 | 0.000256, 0.000256, not judged, 0.000256, not judged | N, N, N, N, N | 18, 7 |
| c240_rods_off | E_target | 9.55e-06 | 0.00955 | 0.000166, 0.000166, not judged, 0.000166, not judged | N, N, N, N, N | 1, None |
| c240_rods_off | L_efpd | 6.27e-05 | 0.000627 | 6.88e-05, 6.88e-05, 6.88e-05, 6.88e-05, 6.88e-05 | N, N, N, N, N | 6, None |
| c240_rods_off | R | 3.24e-08 | 0.00324 | 8.1e-05, 8.1e-05, 8.1e-05, 8.1e-05, 8.1e-05 | N, N, N, N, N | 13, None |
| c240_rods_off | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rods_off | cv | 3.23e-06 | 0.0323 | 4.83e-05, 4.83e-05, not judged, 4.83e-05, not judged | N, N, N, N, N | 13, None |
| c240_rods_off | k_stuck | 1.86e-08 | 0.00186 | 9.28e-05, 9.28e-05, 9.28e-05, 9.28e-05, 9.28e-05 | N, N, N, N, N | 20, None |
| c240_rods_off | keff | 3.73e-08 | 0.00373 | 0.000187, 0.000187, 0.000187, 0.000187, 0.000187 | N, N, N, N, N | 2, 3 |
| c240_rods_off | keff_rod | 3.73e-08 | 0.00373 | 0.000187, 0.000187, 0.000187, 0.000187, 0.000187 | N, N, N, N, N | 2, 3 |
| c240_rods_off | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rods_off | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_rods_off | p_haling | 3.04e-07 | 0.00304 | 0.000108, 0.000108, 0.000108, 0.000108, 0.000108 | N, N, N, N, N | 5, None |
| c240_rods_off | pbpr | 1.45e-06 | 0.0145 | 0.00024, 0.00024, not judged, 0.00024, not judged | N, N, N, N, N | 18, None |
| c240_rods_off | rod_x | 0 | 0 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 0, 0 |
| c240_rods_off | rpf_boc | 9.69e-07 | 0.00969 | 0.000254, 0.000254, 0.000254, 0.000254, 0.000254 | N, N, N, N, N | 13, None |
| c240_rods_off | rpf_max | 2.84e-06 | 0.0284 | 0.00024, 0.00024, not judged, 0.00024, not judged | N, N, N, N, N | 18, None |
| c240_rods_off | rpf_states | 4.33e-06 | 0.0433 | 0.000794, 0.000794, not judged, 0.000794, not judged | N, N, N, N, N | 2, 7 |
| c240_rods_off | sdm | 4.69e-08 | 0.00469 | 7.82e-05, 7.82e-05, 7.82e-05, 7.82e-05, 7.82e-05 | N, N, N, N, N | 2, None |
| c240_rods_off | shortfall | 6.27e-05 | 0.000627 | 6.88e-05, 6.88e-05, 6.88e-05, 6.88e-05, 6.88e-05 | N, N, N, N, N | 6, None |
| c240_rods_off | violations | 2.67e-06 | 0.0267 | 0.00024, 0.00024, 4.46e-05, 0.00024, 4.46e-05 | N, N, N, N, N | 13, None |
| c240_solve_core | flux_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_solve_core | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_solve_core | power_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | E_states | 3.97e-05 | 0.0397 | 0.0012, 0.0012, not judged, 0.0012, not judged | N, N, N, N, N | 1, 3 |
| c560_base | E_target | 1.91e-05 | 0.0191 | 0.000287, 0.000287, not judged, 0.000287, not judged | N, N, N, N, N | 1, None |
| c560_base | L_efpd | 0.000189 | 0.00189 | 0.000277, 0.000277, 0.000277, 0.000277, 0.000277 | N, N, N, N, N | 7, None |
| c560_base | R | 1.58e-08 | 0.00158 | 3.96e-05, 3.96e-05, 3.96e-05, 3.96e-05, 3.96e-05 | N, N, N, N, N | 0, None |
| c560_base | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | cv | 7.27e-06 | 0.0727 | 9.7e-05, 9.7e-05, not judged, 9.7e-05, not judged | N, N, N, N, N | 10, None |
| c560_base | k_stuck | 5.6e-08 | 0.0056 | 0.00028, 0.00028, 0.00028, 0.00028, 0.00028 | N, N, N, N, N | 10, None |
| c560_base | keff | 5.87e-08 | 0.00587 | 0.000294, 0.000294, 0.000294, 0.000294, 0.000294 | N, N, N, N, N | 7, 7 |
| c560_base | keff_rod | 1.27e-07 | 0.0127 | 0.000168, 0.000168, 0.000168, 0.000168, 0.000168 | N, N, N, N, N | 2, 2 |
| c560_base | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c560_base | p_haling | 2.68e-07 | 0.00268 | 9.34e-05, 9.34e-05, 9.34e-05, 9.34e-05, 9.34e-05 | N, N, N, N, N | 0, None |
| c560_base | pbpr | 7.47e-06 | 0.0747 | 0.000828, 0.000828, not judged, 0.000828, not judged | N, N, N, N, N | 5, None |
| c560_base | rod_x | 1.51e-06 | 0.00151 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 1, 1 |
| c560_base | rpf_boc | 3.01e-06 | 0.0301 | 0.000561, 0.000561, 0.000561, 0.000561, 0.000561 | N, N, N, N, N | 3, None |
| c560_base | rpf_max | 1.46e-05 | 0.146 | 0.000828, 0.000828, not judged, 0.000828, not judged | N, N, N, N, N | 5, None |
| c560_base | rpf_states | 1.6e-05 | 0.16 | 0.00314, 0.00314, not judged, 0.00314, not judged | N, N, N, N, N | 6, 4 |
| c560_base | sdm | 6.18e-08 | 0.00618 | 0.000103, 0.000103, 0.000103, 0.000103, 0.000103 | N, N, N, N, N | 10, None |
| c560_base | shortfall | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | violations | 7.47e-06 | 0.0747 | 0.000828, 0.000828, 0.000103, 0.000828, 0.000103 | N, N, N, N, N | 5, None |
| c560_solve_core | flux_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_solve_core | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_solve_core | power_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_base | E_states | 0.00016 | 0.16 | 0.00277, 0.00277, not judged, 0.00277, not judged | N, N, N, N, N | 1, 3 |
| c764_base | E_target | 4.49e-05 | 0.0449 | 0.000373, 0.000373, not judged, 0.000373, not judged | N, N, N, N, N | 1, None |
| c764_base | L_efpd | 8.8e-05 | 0.00088 | 0.000145, 0.000145, 0.000145, 0.000145, 0.000145 | N, N, N, N, N | 3, None |
| c764_base | R | 1.24e-08 | 0.00124 | 3.11e-05, 3.11e-05, 3.11e-05, 3.11e-05, 3.11e-05 | N, N, N, N, N | 3, None |
| c764_base | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_base | cv | 5.28e-05 | 0.528 | 0.000634, 0.000634, not judged, 0.000634, not judged | N, N, N, N, N | 1, None |
| c764_base | k_stuck | 4.86e-08 | 0.00486 | 0.000243, 0.000243, 0.000243, 0.000243, 0.000243 | N, N, N, N, N | 8, None |
| c764_base | keff | 3.8e-08 | 0.0038 | 0.00019, 0.00019, 0.00019, 0.00019, 0.00019 | N, N, N, N, N | 2, 4 |
| c764_base | keff_rod | 1.24e-07 | 0.0124 | 0.000158, 0.000158, 0.000158, 0.000158, 0.000158 | N, N, N, N, N | 1, 3 |
| c764_base | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_base | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c764_base | p_haling | 4.39e-07 | 0.00439 | 0.000172, 0.000172, 0.000172, 0.000172, 0.000172 | N, N, N, N, N | 7, None |
| c764_base | pbpr | 5.35e-05 | 0.535 | 0.00231, 0.00231, not judged, 0.00231, not judged | N, N, N, N, N | 1, None |
| c764_base | rod_x | 1.57e-06 | 0.00157 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 1, 3 |
| c764_base | rpf_boc | 1.81e-06 | 0.0181 | 0.000493, 0.000493, 0.000493, 0.000493, 0.000493 | N, N, N, N, N | 2, None |
| c764_base | rpf_max | 0.000105 | 1.05 | 0.00231, 0.00231, not judged, 0.00231, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 1, None |
| c764_base | rpf_states | 0.000105 | 1.05 | 0.00987, 0.00987, not judged, 0.00987, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 3, 3 |
| c764_base | sdm | 4.86e-08 | 0.00486 | 8.11e-05, 8.11e-05, 8.11e-05, 8.11e-05, 8.11e-05 | N, N, N, N, N | 8, None |
| c764_base | shortfall | 2.8e-05 | 0.00028 | 6.46e-05, 6.46e-05, 6.46e-05, 6.46e-05, 6.46e-05 | N, N, N, N, N | 9, None |
| c764_base | violations | 5.35e-05 | 0.535 | 0.00231, 0.00231, 2.25e-05, 0.00231, 2.25e-05 | N, N, N, N, N | 1, None |
| c764_solve_core | flux_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_solve_core | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_solve_core | power_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| problem_BWR-cost | c | 0.000128 | 0.00128 | 0, 0, 0, 0, 0 | N, N, N, N, N | 14, None |
| problem_BWR-cost | cv | 3.2e-06 | 0.032 | 0, 0, 0, 0, 0 | N, N, N, N, N | 17, None |
| problem_BWR-cost | s | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| problem_BWR-margin | c | 0.000128 | 0.00128 | 0, 0, 0, 0, 0 | N, N, N, N, N | 14, None |
| problem_BWR-margin | cv | 3.2e-06 | 0.032 | 0, 0, 0, 0, 0 | N, N, N, N, N | 17, None |
| problem_BWR-margin | s | 1.64e-06 | 0.0164 | 0, 0, 0, 0, 0 | N, N, N, N, N | 6, None |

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
| c240 | hot_rod | 370 | True | 2.22e-08 | 1.79e-05 | 0 |
| c240 | cold | 740 | True | 1.11e-07 | 2.22e-05 | 0 |
| c560 | hot_aro | 370 | True | 5.24e-08 | 2.61e-05 | 0 |
| c560 | hot_rod | 370 | True | 3.74e-08 | 7.85e-05 | 0 |
| c560 | cold | 740 | True | 1.26e-07 | 6.23e-05 | 0 |
| c764 | hot_aro | 370 | True | 3.2e-08 | 3.94e-05 | 0 |
| c764 | hot_rod | 370 | False | 5.8e-08 | 0.000258 | 0 |
| c764 | cold | 740 | True | 2.69e-07 | 9.02e-05 | 0 |

## Notes

- Class S verdicts are provisional until T-M3.4-5 (7.5 table provisional; Decision 3 open).
- Not checked here: CALC-012 rule R2, the existing tests, determinism.
- The V-13 result is reported apart and never changes the class verdict (Decision 1 open).
