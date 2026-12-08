# Class check report

- Replaced version: `/home/user/ga/.devteam/bwr-toy-model/build/prototypes/v0` (commit 2de313f9fd1ecc6d00c83d6e9f746afc47066b52, MODEL_VERSION None)
- Candidate: `/home/user/ga/.devteam/bwr-toy-model/build/prototypes/solver/L4` (commit 2de313f9fd1ecc6d00c83d6e9f746afc47066b52, MODEL_VERSION None, float32: False)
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
| adv_c560 | 331 | search:hot_rod[1] | 3.78356487703203 | 0.00782, rpf_states | False | 0.142, rpf_states | 0.256, 0.000711, 0.00405 (as produced) |
| adv_c560 | 332 | search:hot_rod[2] | 8.824217698624679 | 0.00542, rpf_states | False | 0.0935, rpf_states | 0.0706, 0.000467, 0.00118 (as produced) |
| adv_c764 | 191 | random[191] | 2.063301771638525 | 0.00786, rpf_states | False | 0.0107, rpf_states | 0.0284, 5.33e-05, 0.000272 (as produced) |
| adv_c764 | 290 | random[290] | 10.664182803262795 | 0.00457, rpf_states | False | 0.000537, rpf_states | 0.000614, 2.69e-06, 1.3e-05 (as produced) |
| adv_c764 | 301 | decoupled:centre+diag:all-fresh | 2.965034252309748 | 0.00128, rpf_states | False | 0.00376, rpf_states | 0.0468, 1.88e-05, 0.000343 (as produced) |
| adv_c764 | 333 | search:hot_rod[3] | 9.834774816364309 | 0.0288, rpf_states | False | 0.00218, rpf_states | 0.000344, 1.09e-05, 0 (as produced) |
| adv_c764 | 334 | search:hot_rod[4] | 2.300953088613526 | 0.00105, rpf_states | False | 0.00064, rpf_states | 0.000478, 3.2e-06, 7.31e-06 (as produced) |
| adv_c764 | 335 | search:hot_rod[5] | 17.759975853269 | 0.00233, rpf_states | False | 0.00547, rpf_states | 0.0108, 2.73e-05, 0.000119 (as produced) |
| adv_c764 | 336 | search:hot_rod[6] | 40.401889360844976 | 0.00511, rpf_states | False | 0.000599, rpf_states | 0.000806, 3e-06, 7.39e-06 (as produced) |
| adv_c764 | 337 | search:hot_rod[7] | 2.89731903128038 | 0.00192, rpf_states | False | 0.00343, rpf_states | 0.00437, 1.71e-05, 0.000132 (as produced) |
| adv_c764 | 342 | search:hot_rod[12] | 3.6190547943348985 | 0.00421, rpf_states | False | 0.000677, rpf_states | 0.000364, 3.39e-06, 2.91e-06 (as produced) |
| adv_c764 | 344 | search:hot_rod[14] | 5.537600771573514 | 0.00249, rpf_states | False | 0.00174, rpf_states | 0.000845, 8.68e-06, 3.88e-05 (as produced) |
| adv_c764 | 353 | search:cold[3] | 5.580913332153212 | 0.000941, rpf_states | False | 0.00353, rpf_states | 0.00421, 1.76e-05, 0.00015 (as produced) |
| adv_c764 | 364 | search:cold[14] | 5.667490935051193 | 0.00219, rpf_states | False | 0.0358, rpf_states | 0.0549, 0.000179, 0.00111 (as produced) |
| adv_c764 | 368 | search:cold[18] | 9.561260931043353 | 0.0608, rpf_states | False | 0.064, rpf_states | 0.00426, 0.00032, 7.41e-05 (as produced) |

## Loadings outside class S, per mode

- A: none
- B: none
- C: none
- A2: none
- C2: none

## Worst output per case and key

| Case | Key | max abs diff | /N ceiling | /S limit (A, B, C, A2, C2) | class (A, B, C, A2, C2) | worst loading, state |
|---|---|---|---|---|---|---|
| adv_c240 | E_states | 2.92e-05 | 0.0292 | 0.000623, 0.000623, not judged, 0.000623, not judged | N, N, N, N, N | 303, 3 |
| adv_c240 | E_target | 2.36e-05 | 0.0236 | 0.000436, 0.000436, not judged, 0.000436, not judged | N, N, N, N, N | 303, None |
| adv_c240 | L_efpd | 5.21e-05 | 0.000521 | 7.87e-05, 7.87e-05, 7.87e-05, 7.87e-05, 7.87e-05 | N, N, N, N, N | 47, None |
| adv_c240 | R | 2.73e-08 | 0.00273 | 6.82e-05, 6.82e-05, 6.82e-05, 6.82e-05, 6.82e-05 | N, N, N, N, N | 303, None |
| adv_c240 | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c240 | cv | 3.15e-06 | 0.0315 | 4.71e-05, 4.71e-05, not judged, 4.71e-05, not judged | N, N, N, N, N | 335, None |
| adv_c240 | k_stuck | 1.68e-10 | 1.68e-05 | 8.39e-07, 8.39e-07, 8.39e-07, 8.39e-07, 8.39e-07 | N, N, N, N, N | 354, None |
| adv_c240 | keff | 4.21e-08 | 0.00421 | 0.000211, 0.000211, 0.000211, 0.000211, 0.000211 | N, N, N, N, N | 303, 2 |
| adv_c240 | keff_rod | 2.08e-07 | 0.0208 | 7.38e-05, 7.38e-05, 7.38e-05, 7.38e-05, 7.38e-05 | N, N, N, N, N | 349, 3 |
| adv_c240 | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c240 | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| adv_c240 | p_haling | 1.23e-06 | 0.0123 | 0.000419, 0.000419, 0.000419, 0.000419, 0.000419 | N, N, N, N, N | 288, None |
| adv_c240 | pbpr | 4.52e-06 | 0.0452 | 0.000922, 0.000922, not judged, 0.000922, not judged | N, N, N, N, N | 303, None |
| adv_c240 | rod_x | 1.5e-06 | 0.0015 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 308, 6 |
| adv_c240 | rpf_boc | 7.4e-06 | 0.074 | 0.000932, 0.000932, 0.000932, 0.000932, 0.000932 | N, N, N, N, N | 310, None |
| adv_c240 | rpf_max | 8.84e-06 | 0.0884 | 0.000922, 0.000922, not judged, 0.000922, not judged | N, N, N, N, N | 303, None |
| adv_c240 | rpf_states | 1.34e-05 | 0.134 | 0.00182, 0.00182, not judged, 0.00182, not judged | N, N, N, N, N | 303, 5 |
| adv_c240 | sdm | 2.73e-08 | 0.00273 | 4.55e-05, 4.55e-05, 4.55e-05, 4.55e-05, 4.55e-05 | N, N, N, N, N | 303, None |
| adv_c240 | shortfall | 5.21e-05 | 0.000521 | 7.87e-05, 7.87e-05, 7.87e-05, 7.87e-05, 7.87e-05 | N, N, N, N, N | 47, None |
| adv_c240 | violations | 3.15e-06 | 0.0315 | 0.000454, 0.000454, 1.79e-05, 0.000454, 1.79e-05 | N, N, N, N, N | 335, None |
| adv_c560 | E_states | 0.00184 | 1.84 | 0.0201, 0.0201, not judged, 0.00245, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 331, 4 |
| adv_c560 | E_target | 0.000893 | 0.893 | 0.00828, 0.00828, not judged, 0.00241, not judged | N, N, N, N, N | 331, None |
| adv_c560 | L_efpd | 0.00382 | 0.0382 | 0.0102, 0.0102, 0.0102, 0.000706, 0.0102 | N, N, N, N, N | 331, None |
| adv_c560 | R | 1.76e-07 | 0.0176 | 0.000441, 0.000441, 0.000441, 0.000279, 0.000441 | N, N, N, N, N | 331, None |
| adv_c560 | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c560 | cv | 7.34e-05 | 0.734 | 0.00104, 0.00104, not judged, 0.000333, not judged | N, N, N, N, N | 331, None |
| adv_c560 | k_stuck | 4.19e-10 | 4.19e-05 | 2.09e-06, 2.09e-06, 2.09e-06, 2.09e-06, 2.09e-06 | N, N, N, N, N | 317, None |
| adv_c560 | keff | 2.41e-06 | 0.241 | 0.0121, 0.0121, 0.0121, 0.00202, 0.0121 | N, N, N, N, N | 331, 7 |
| adv_c560 | keff_rod | 2.41e-06 | 0.241 | 0.0121, 0.0121, 0.0121, 0.000738, 0.0121 | N, N, N, N, N | 331, 7 |
| adv_c560 | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c560 | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| adv_c560 | p_haling | 1.03e-06 | 0.0103 | 0.000474, 0.000474, 0.000474, 0.000474, 0.000474 | N, N, N, N, N | 275, None |
| adv_c560 | pbpr | 7.34e-05 | 0.734 | 0.00675, 0.00675, not judged, 0.00232, not judged | N, N, N, N, N | 331, None |
| adv_c560 | rod_x | 1.43e-05 | 0.0143 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 331, 5 |
| adv_c560 | rpf_boc | 2.29e-06 | 0.0229 | 0.000797, 0.000797, 0.000797, 0.000797, 0.000797 | N, N, N, N, N | 141, None |
| adv_c560 | rpf_max | 0.000144 | 1.44 | 0.00675, 0.00675, not judged, 0.00232, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 331, None |
| adv_c560 | rpf_states | 0.00147 | 14.7 | 0.134, 0.134, not judged, 0.00814, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 331, 3 |
| adv_c560 | sdm | 1.76e-07 | 0.0176 | 0.000294, 0.000294, 0.000294, 0.000186, 0.000294 | N, N, N, N, N | 331, None |
| adv_c560 | shortfall | 0.000228 | 0.00228 | 0.000274, 0.000274, 0.000274, 0.000274, 0.000274 | N, N, N, N, N | 286, None |
| adv_c560 | violations | 7.34e-05 | 0.734 | 0.00675, 0.00675, 8.64e-05, 0.00232, 8.64e-05 | N, N, N, N, N | 331, None |
| adv_c764 | E_states | 0.000395 | 0.395 | 0.0198, 0.0198, not judged, 0.0198, not judged | N, N, N, N, N | 355, 5 |
| adv_c764 | E_target | 0.000377 | 0.377 | 0.0073, 0.0073, not judged, 0.0073, not judged | N, N, N, N, N | 355, None |
| adv_c764 | L_efpd | 0.00171 | 0.0171 | 0.00249, 0.00249, 0.00249, 0.00249, 0.00249 | N, N, N, N, N | 355, None |
| adv_c764 | R | 2.29e-07 | 0.0229 | 0.000573, 0.000573, 0.000573, 0.000573, 0.000573 | N, N, N, N, N | 330, None |
| adv_c764 | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c764 | cv | 8.97e-05 | 0.897 | 0.00123, 0.00123, not judged, 0.000713, not judged | N, N, N, N, N | 364, None |
| adv_c764 | k_stuck | 1.74e-09 | 0.000174 | 8.68e-06, 8.68e-06, 8.68e-06, 1.29e-06, 8.68e-06 | N, N, N, N, N | 353, None |
| adv_c764 | keff | 9.05e-07 | 0.0905 | 0.00452, 0.00452, 0.00452, 0.00452, 0.00452 | N, N, N, N, N | 303, 3 |
| adv_c764 | keff_rod | 5.14e-07 | 0.0514 | 0.00257, 0.00257, 0.00257, 0.00119, 0.00257 | N, N, N, N, N | 364, 7 |
| adv_c764 | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c764 | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| adv_c764 | p_haling | 1.72e-06 | 0.0172 | 0.000961, 0.000961, 0.000961, 0.000961, 0.000961 | N, N, N, N, N | 267, None |
| adv_c764 | pbpr | 8.97e-05 | 0.897 | 0.00693, 0.00693, not judged, 0.00286, not judged | N, N, N, N, N | 364, None |
| adv_c764 | rod_x | 1.64e-05 | 0.0164 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 355, 6 |
| adv_c764 | rpf_boc | 7.12e-06 | 0.0712 | 0.00223, 0.00223, 0.00223, 0.00223, 0.00223 | N, N, N, N, N | 310, None |
| adv_c764 | rpf_max | 0.000176 | 1.76 | 0.00693, 0.00693, not judged, 0.00286, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 364, None |
| adv_c764 | rpf_states | 0.000181 | 1.81 | 0.0336, 0.0336, not judged, 0.0608, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 347, 5 |
| adv_c764 | sdm | 2.29e-07 | 0.0229 | 0.000382, 0.000382, 0.000382, 0.000382, 0.000382 | N, N, N, N, N | 330, None |
| adv_c764 | shortfall | 0.00171 | 0.0171 | 0.00249, 0.00249, 0.00249, 0.00249, 0.00249 | N, N, N, N, N | 355, None |
| adv_c764 | violations | 8.97e-05 | 0.897 | 0.00693, 0.00693, 9.04e-05, 0.00286, 9.04e-05 | N, N, N, N, N | 364, None |
| c240_base | E_states | 7.47e-06 | 0.00747 | 0.000391, 0.000391, not judged, 0.000391, not judged | N, N, N, N, N | 12, 2 |
| c240_base | E_target | 6.15e-06 | 0.00615 | 0.000121, 0.000121, not judged, 0.000121, not judged | N, N, N, N, N | 0, None |
| c240_base | L_efpd | 4.78e-05 | 0.000478 | 5.81e-05, 5.81e-05, 5.81e-05, 5.81e-05, 5.81e-05 | N, N, N, N, N | 0, None |
| c240_base | R | 7.53e-09 | 0.000753 | 1.88e-05, 1.88e-05, 1.88e-05, 1.88e-05, 1.88e-05 | N, N, N, N, N | 0, None |
| c240_base | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_base | cv | 1.13e-06 | 0.0113 | 1.67e-05, 1.67e-05, not judged, 1.67e-05, not judged | N, N, N, N, N | 15, None |
| c240_base | k_stuck | 1.36e-08 | 0.00136 | 6.78e-05, 6.78e-05, 6.78e-05, 6.78e-05, 6.78e-05 | N, N, N, N, N | 15, None |
| c240_base | keff | 1.88e-08 | 0.00188 | 9.39e-05, 9.39e-05, 9.39e-05, 9.39e-05, 9.39e-05 | N, N, N, N, N | 12, 5 |
| c240_base | keff_rod | 1.21e-07 | 0.0121 | 5.11e-05, 5.11e-05, 5.11e-05, 5.11e-05, 5.11e-05 | N, N, N, N, N | 10, 4 |
| c240_base | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_base | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_base | p_haling | 7.97e-07 | 0.00797 | 0.000249, 0.000249, 0.000249, 0.000249, 0.000249 | N, N, N, N, N | 5, None |
| c240_base | pbpr | 8.73e-07 | 0.00873 | 0.000139, 0.000139, not judged, 0.000139, not judged | N, N, N, N, N | 0, None |
| c240_base | rod_x | 3.75e-07 | 0.000375 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 20, 1 |
| c240_base | rpf_boc | 9.95e-07 | 0.00995 | 0.000397, 0.000397, 0.000397, 0.000397, 0.000397 | N, N, N, N, N | 8, None |
| c240_base | rpf_max | 1.71e-06 | 0.0171 | 0.000139, 0.000139, not judged, 0.000139, not judged | N, N, N, N, N | 0, None |
| c240_base | rpf_states | 4.18e-06 | 0.0418 | 0.00073, 0.00073, not judged, 0.00073, not judged | N, N, N, N, N | 16, 2 |
| c240_base | sdm | 1.04e-08 | 0.00104 | 1.74e-05, 1.74e-05, 1.74e-05, 1.74e-05, 1.74e-05 | N, N, N, N, N | 15, None |
| c240_base | shortfall | 3.51e-05 | 0.000351 | 5.81e-05, 5.81e-05, 5.81e-05, 5.81e-05, 5.81e-05 | N, N, N, N, N | 18, None |
| c240_base | violations | 1.04e-06 | 0.0104 | 0.000139, 0.000139, 1.74e-05, 0.000139, 1.74e-05 | N, N, N, N, N | 15, None |
| c240_fresh_given | E_states | 8.34e-06 | 0.00834 | 0.000203, 0.000203, not judged, 0.000203, not judged | N, N, N, N, N | 0, 6 |
| c240_fresh_given | E_target | 8.25e-06 | 0.00825 | 0.000129, 0.000129, not judged, 0.000129, not judged | N, N, N, N, N | 0, None |
| c240_fresh_given | L_efpd | 6.13e-05 | 0.000613 | 7.16e-05, 7.16e-05, 7.16e-05, 7.16e-05, 7.16e-05 | N, N, N, N, N | 0, None |
| c240_fresh_given | R | 5.07e-09 | 0.000507 | 1.27e-05, 1.27e-05, 1.27e-05, 1.27e-05, 1.27e-05 | N, N, N, N, N | 0, None |
| c240_fresh_given | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_fresh_given | cv | 1.03e-06 | 0.0103 | 1.56e-05, 1.56e-05, not judged, 1.56e-05, not judged | N, N, N, N, N | 0, None |
| c240_fresh_given | k_stuck | 1.5e-08 | 0.0015 | 7.5e-05, 7.5e-05, 7.5e-05, 7.5e-05, 7.5e-05 | N, N, N, N, N | 0, None |
| c240_fresh_given | keff | 1.94e-08 | 0.00194 | 9.71e-05, 9.71e-05, 9.71e-05, 9.71e-05, 9.71e-05 | N, N, N, N, N | 0, 6 |
| c240_fresh_given | keff_rod | 3.35e-08 | 0.00335 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, 6 |
| c240_fresh_given | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_fresh_given | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_fresh_given | p_haling | 3.98e-07 | 0.00398 | 8.06e-05, 8.06e-05, 8.06e-05, 8.06e-05, 8.06e-05 | N, N, N, N, N | 0, None |
| c240_fresh_given | pbpr | 9.75e-07 | 0.00975 | 0.000155, 0.000155, not judged, 0.000155, not judged | N, N, N, N, N | 0, None |
| c240_fresh_given | rod_x | 3.07e-07 | 0.000307 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 0, 6 |
| c240_fresh_given | rpf_boc | 6.88e-07 | 0.00688 | 0.00022, 0.00022, 0.00022, 0.00022, 0.00022 | N, N, N, N, N | 0, None |
| c240_fresh_given | rpf_max | 1.91e-06 | 0.0191 | 0.000155, 0.000155, not judged, 0.000155, not judged | N, N, N, N, N | 0, None |
| c240_fresh_given | rpf_states | 1.91e-06 | 0.0191 | 0.000365, 0.000365, not judged, 0.000365, not judged | N, N, N, N, N | 0, 7 |
| c240_fresh_given | sdm | 2.01e-08 | 0.00201 | 3.34e-05, 3.34e-05, 3.34e-05, 3.34e-05, 3.34e-05 | N, N, N, N, N | 0, None |
| c240_fresh_given | shortfall | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_fresh_given | violations | 2.01e-06 | 0.0201 | 0.000155, 0.000155, 3.34e-05, 0.000155, 3.34e-05 | N, N, N, N, N | 0, None |
| c240_mode_sequence | E_states | 1.27e-05 | 0.0127 | 0.00025, 0.00025, not judged, 0.00025, not judged | N, N, N, N, N | 16, 3 |
| c240_mode_sequence | E_target | 5.99e-06 | 0.00599 | 8.66e-05, 8.66e-05, not judged, 8.66e-05, not judged | N, N, N, N, N | 16, None |
| c240_mode_sequence | L_efpd | 3.52e-05 | 0.000352 | 6.42e-05, 6.42e-05, 6.42e-05, 6.42e-05, 6.42e-05 | N, N, N, N, N | 16, None |
| c240_mode_sequence | R | 6.43e-09 | 0.000643 | 1.61e-05, 1.61e-05, 1.61e-05, 1.61e-05, 1.61e-05 | N, N, N, N, N | 12, None |
| c240_mode_sequence | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_mode_sequence | cv | 1.7e-06 | 0.017 | 2.49e-05, 2.49e-05, not judged, 2.49e-05, not judged | N, N, N, N, N | 16, None |
| c240_mode_sequence | k_stuck | 1.36e-08 | 0.00136 | 6.78e-05, 6.78e-05, 6.78e-05, 6.78e-05, 6.78e-05 | N, N, N, N, N | 15, None |
| c240_mode_sequence | keff | 1.33e-08 | 0.00133 | 6.66e-05, 6.66e-05, 6.66e-05, 6.66e-05, 6.66e-05 | N, N, N, N, N | 16, 6 |
| c240_mode_sequence | keff_rod | 3.22e-08 | 0.00322 | 6.66e-05, 6.66e-05, 6.66e-05, 6.66e-05, 6.66e-05 | N, N, N, N, N | 0, 7 |
| c240_mode_sequence | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_mode_sequence | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_mode_sequence | p_haling | 7.97e-07 | 0.00797 | 0.000249, 0.000249, 0.000249, 0.000249, 0.000249 | N, N, N, N, N | 5, None |
| c240_mode_sequence | pbpr | 1.5e-06 | 0.015 | 0.000184, 0.000184, not judged, 0.000184, not judged | N, N, N, N, N | 16, None |
| c240_mode_sequence | rod_x | 1.45e-06 | 0.00145 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 16, 2 |
| c240_mode_sequence | rpf_boc | 9.95e-07 | 0.00995 | 0.000397, 0.000397, 0.000397, 0.000397, 0.000397 | N, N, N, N, N | 8, None |
| c240_mode_sequence | rpf_max | 2.94e-06 | 0.0294 | 0.000184, 0.000184, not judged, 0.000184, not judged | N, N, N, N, N | 16, None |
| c240_mode_sequence | rpf_states | 4.48e-06 | 0.0448 | 0.000702, 0.000702, not judged, 0.000702, not judged | N, N, N, N, N | 16, 1 |
| c240_mode_sequence | sdm | 8.96e-09 | 0.000896 | 1.49e-05, 1.49e-05, 1.49e-05, 1.49e-05, 1.49e-05 | N, N, N, N, N | 15, None |
| c240_mode_sequence | shortfall | 3.52e-05 | 0.000352 | 6.42e-05, 6.42e-05, 6.42e-05, 6.42e-05, 6.42e-05 | N, N, N, N, N | 16, None |
| c240_mode_sequence | violations | 1.5e-06 | 0.015 | 0.000184, 0.000184, 1.49e-05, 0.000184, 1.49e-05 | N, N, N, N, N | 16, None |
| c240_pc_off | E_states | 1.14e-05 | 0.0114 | 0.000391, 0.000391, not judged, 0.000391, not judged | N, N, N, N, N | 16, 2 |
| c240_pc_off | E_target | 7.92e-06 | 0.00792 | 0.000139, 0.000139, not judged, 0.000139, not judged | N, N, N, N, N | 0, None |
| c240_pc_off | L_efpd | 0.00014 | 0.0014 | 0.000138, 0.000138, 0.000138, 0.000138, 0.000138 | N, N, N, N, N | 0, None |
| c240_pc_off | R | 8.2e-09 | 0.00082 | 2.05e-05, 2.05e-05, 2.05e-05, 2.05e-05, 2.05e-05 | N, N, N, N, N | 13, None |
| c240_pc_off | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_pc_off | cv | 1.55e-06 | 0.0155 | 2.25e-05, 2.25e-05, not judged, 2.25e-05, not judged | N, N, N, N, N | 15, None |
| c240_pc_off | k_stuck | 1.36e-08 | 0.00136 | 6.78e-05, 6.78e-05, 6.78e-05, 6.78e-05, 6.78e-05 | N, N, N, N, N | 15, None |
| c240_pc_off | keff | 3.23e-08 | 0.00323 | 0.000162, 0.000162, 0.000162, 0.000162, 0.000162 | N, N, N, N, N | 12, 4 |
| c240_pc_off | keff_rod | 4.86e-08 | 0.00486 | 0.000137, 0.000137, 0.000137, 0.000137, 0.000137 | N, N, N, N, N | 20, 1 |
| c240_pc_off | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_pc_off | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_pc_off | p_haling | 7.97e-07 | 0.00797 | 0.000249, 0.000249, 0.000249, 0.000249, 0.000249 | N, N, N, N, N | 5, None |
| c240_pc_off | pbpr | 1.41e-06 | 0.0141 | 0.000173, 0.000173, not judged, 0.000173, not judged | N, N, N, N, N | 12, None |
| c240_pc_off | rod_x | 6.42e-07 | 0.000642 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 20, 1 |
| c240_pc_off | rpf_boc | 9.95e-07 | 0.00995 | 0.000397, 0.000397, 0.000397, 0.000397, 0.000397 | N, N, N, N, N | 8, None |
| c240_pc_off | rpf_max | 2.76e-06 | 0.0276 | 0.000173, 0.000173, not judged, 0.000173, not judged | N, N, N, N, N | 12, None |
| c240_pc_off | rpf_states | 3.83e-06 | 0.0383 | 0.000596, 0.000596, not judged, 0.000596, not judged | N, N, N, N, N | 18, 7 |
| c240_pc_off | sdm | 8.91e-09 | 0.000891 | 1.49e-05, 1.49e-05, 1.49e-05, 1.49e-05, 1.49e-05 | N, N, N, N, N | 15, None |
| c240_pc_off | shortfall | 9.18e-05 | 0.000918 | 0.000138, 0.000138, 0.000138, 0.000138, 0.000138 | N, N, N, N, N | 12, None |
| c240_pc_off | violations | 1.41e-06 | 0.0141 | 0.000173, 0.000173, 1.49e-05, 0.000173, 1.49e-05 | N, N, N, N, N | 12, None |
| c240_rank_kinf | E_states | 1e-05 | 0.01 | 0.000366, 0.000366, not judged, 0.000366, not judged | N, N, N, N, N | 16, 6 |
| c240_rank_kinf | E_target | 9.39e-06 | 0.00939 | 0.00017, 0.00017, not judged, 0.00017, not judged | N, N, N, N, N | 16, None |
| c240_rank_kinf | L_efpd | 3.62e-05 | 0.000362 | 4.12e-05, 4.12e-05, 4.12e-05, 4.12e-05, 4.12e-05 | N, N, N, N, N | 1, None |
| c240_rank_kinf | R | 1.16e-08 | 0.00116 | 2.89e-05, 2.89e-05, 2.89e-05, 2.89e-05, 2.89e-05 | N, N, N, N, N | 11, None |
| c240_rank_kinf | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_kinf | cv | 9.96e-07 | 0.00996 | 1.47e-05, 1.47e-05, not judged, 1.47e-05, not judged | N, N, N, N, N | 5, None |
| c240_rank_kinf | k_stuck | 1.36e-08 | 0.00136 | 6.78e-05, 6.78e-05, 6.78e-05, 6.78e-05, 6.78e-05 | N, N, N, N, N | 15, None |
| c240_rank_kinf | keff | 1.51e-08 | 0.00151 | 7.56e-05, 7.56e-05, 7.56e-05, 7.56e-05, 7.56e-05 | N, N, N, N, N | 11, 3 |
| c240_rank_kinf | keff_rod | 1.97e-08 | 0.00197 | 4.11e-05, 4.11e-05, 4.11e-05, 4.11e-05, 4.11e-05 | N, N, N, N, N | 10, 1 |
| c240_rank_kinf | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_kinf | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_rank_kinf | pbpr | 1.1e-06 | 0.011 | 0.000176, 0.000176, not judged, 0.000176, not judged | N, N, N, N, N | 11, None |
| c240_rank_kinf | rod_x | 5.28e-08 | 5.28e-05 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 20, 5 |
| c240_rank_kinf | rpf_boc | 2.02e-06 | 0.0202 | 0.000803, 0.000803, 0.000803, 0.000803, 0.000803 | N, N, N, N, N | 13, None |
| c240_rank_kinf | rpf_max | 2.15e-06 | 0.0215 | 0.000176, 0.000176, not judged, 0.000176, not judged | N, N, N, N, N | 11, None |
| c240_rank_kinf | rpf_states | 2.72e-06 | 0.0272 | 0.000687, 0.000687, not judged, 0.000687, not judged | N, N, N, N, N | 12, 7 |
| c240_rank_kinf | sdm | 1.79e-08 | 0.00179 | 2.98e-05, 2.98e-05, 2.98e-05, 2.98e-05, 2.98e-05 | N, N, N, N, N | 11, None |
| c240_rank_kinf | shortfall | 3.62e-05 | 0.000362 | 4.12e-05, 4.12e-05, 4.12e-05, 4.12e-05, 4.12e-05 | N, N, N, N, N | 1, None |
| c240_rank_kinf | violations | 1.79e-06 | 0.0179 | 0.000176, 0.000176, 2.98e-05, 0.000176, 2.98e-05 | N, N, N, N, N | 11, None |
| c240_rank_power | E_states | 1.39e-05 | 0.0139 | 0.000289, 0.000289, not judged, 0.000289, not judged | N, N, N, N, N | 16, 3 |
| c240_rank_power | E_target | 5.89e-06 | 0.00589 | 9.53e-05, 9.53e-05, not judged, 9.53e-05, not judged | N, N, N, N, N | 20, None |
| c240_rank_power | L_efpd | 3.64e-05 | 0.000364 | 5.02e-05, 5.02e-05, 5.02e-05, 5.02e-05, 5.02e-05 | N, N, N, N, N | 7, None |
| c240_rank_power | R | 5.87e-09 | 0.000587 | 1.47e-05, 1.47e-05, 1.47e-05, 1.47e-05, 1.47e-05 | N, N, N, N, N | 16, None |
| c240_rank_power | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_power | cv | 1.07e-06 | 0.0107 | 1.58e-05, 1.58e-05, not judged, 1.58e-05, not judged | N, N, N, N, N | 15, None |
| c240_rank_power | k_stuck | 1.36e-08 | 0.00136 | 6.78e-05, 6.78e-05, 6.78e-05, 6.78e-05, 6.78e-05 | N, N, N, N, N | 15, None |
| c240_rank_power | keff | 1.54e-08 | 0.00154 | 7.68e-05, 7.68e-05, 7.68e-05, 7.68e-05, 7.68e-05 | N, N, N, N, N | 16, 2 |
| c240_rank_power | keff_rod | 6.7e-08 | 0.0067 | 2.73e-05, 2.73e-05, 2.73e-05, 2.73e-05, 2.73e-05 | N, N, N, N, N | 0, 1 |
| c240_rank_power | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_power | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_rank_power | pbpr | 1.02e-06 | 0.0102 | 0.000149, 0.000149, not judged, 0.000149, not judged | N, N, N, N, N | 16, None |
| c240_rank_power | rod_x | 3.98e-07 | 0.000398 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 7, 3 |
| c240_rank_power | rpf_boc | 2.02e-06 | 0.0202 | 0.000803, 0.000803, 0.000803, 0.000803, 0.000803 | N, N, N, N, N | 13, None |
| c240_rank_power | rpf_max | 2e-06 | 0.02 | 0.000149, 0.000149, not judged, 0.000149, not judged | N, N, N, N, N | 16, None |
| c240_rank_power | rpf_states | 4.09e-06 | 0.0409 | 0.000828, 0.000828, not judged, 0.000828, not judged | N, N, N, N, N | 20, 3 |
| c240_rank_power | sdm | 1.05e-08 | 0.00105 | 1.74e-05, 1.74e-05, 1.74e-05, 1.74e-05, 1.74e-05 | N, N, N, N, N | 15, None |
| c240_rank_power | shortfall | 3.64e-05 | 0.000364 | 5.02e-05, 5.02e-05, 5.02e-05, 5.02e-05, 5.02e-05 | N, N, N, N, N | 7, None |
| c240_rank_power | violations | 1.05e-06 | 0.0105 | 0.000149, 0.000149, 1.74e-05, 0.000149, 1.74e-05 | N, N, N, N, N | 15, None |
| c240_rods_off | E_states | 1.02e-05 | 0.0102 | 0.000397, 0.000397, not judged, 0.000397, not judged | N, N, N, N, N | 16, 7 |
| c240_rods_off | E_target | 9.52e-06 | 0.00952 | 0.000186, 0.000186, not judged, 0.000186, not judged | N, N, N, N, N | 16, None |
| c240_rods_off | L_efpd | 2.84e-05 | 0.000284 | 2.99e-05, 2.99e-05, 2.99e-05, 2.99e-05, 2.99e-05 | N, N, N, N, N | 2, None |
| c240_rods_off | R | 1.48e-08 | 0.00148 | 3.69e-05, 3.69e-05, 3.69e-05, 3.69e-05, 3.69e-05 | N, N, N, N, N | 12, None |
| c240_rods_off | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rods_off | cv | 1.12e-06 | 0.0112 | 1.65e-05, 1.65e-05, not judged, 1.65e-05, not judged | N, N, N, N, N | 5, None |
| c240_rods_off | k_stuck | 1.36e-08 | 0.00136 | 6.78e-05, 6.78e-05, 6.78e-05, 6.78e-05, 6.78e-05 | N, N, N, N, N | 15, None |
| c240_rods_off | keff | 1.28e-08 | 0.00128 | 6.4e-05, 6.4e-05, 6.4e-05, 6.4e-05, 6.4e-05 | N, N, N, N, N | 12, 2 |
| c240_rods_off | keff_rod | 1.28e-08 | 0.00128 | 6.4e-05, 6.4e-05, 6.4e-05, 6.4e-05, 6.4e-05 | N, N, N, N, N | 12, 2 |
| c240_rods_off | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rods_off | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_rods_off | p_haling | 7.97e-07 | 0.00797 | 0.000249, 0.000249, 0.000249, 0.000249, 0.000249 | N, N, N, N, N | 5, None |
| c240_rods_off | pbpr | 1.05e-06 | 0.0105 | 0.000146, 0.000146, not judged, 0.000146, not judged | N, N, N, N, N | 18, None |
| c240_rods_off | rod_x | 0 | 0 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 0, 0 |
| c240_rods_off | rpf_boc | 9.95e-07 | 0.00995 | 0.000397, 0.000397, 0.000397, 0.000397, 0.000397 | N, N, N, N, N | 8, None |
| c240_rods_off | rpf_max | 2.06e-06 | 0.0206 | 0.000146, 0.000146, not judged, 0.000146, not judged | N, N, N, N, N | 18, None |
| c240_rods_off | rpf_states | 3.68e-06 | 0.0368 | 0.000642, 0.000642, not judged, 0.000642, not judged | N, N, N, N, N | 16, 7 |
| c240_rods_off | sdm | 1.55e-08 | 0.00155 | 2.59e-05, 2.59e-05, 2.59e-05, 2.59e-05, 2.59e-05 | N, N, N, N, N | 12, None |
| c240_rods_off | shortfall | 2.84e-05 | 0.000284 | 2.99e-05, 2.99e-05, 2.99e-05, 2.99e-05, 2.99e-05 | N, N, N, N, N | 2, None |
| c240_rods_off | violations | 1.05e-06 | 0.0105 | 0.000146, 0.000146, 1.47e-05, 0.000146, 1.47e-05 | N, N, N, N, N | 18, None |
| c240_solve_core | flux_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_solve_core | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_solve_core | power_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | E_states | 2.36e-05 | 0.0236 | 0.00065, 0.00065, not judged, 0.00065, not judged | N, N, N, N, N | 1, 3 |
| c560_base | E_target | 8.13e-06 | 0.00813 | 0.000216, 0.000216, not judged, 0.000216, not judged | N, N, N, N, N | 1, None |
| c560_base | L_efpd | 0.000128 | 0.00128 | 0.000195, 0.000195, 0.000195, 0.000195, 0.000195 | N, N, N, N, N | 1, None |
| c560_base | R | 1.56e-08 | 0.00156 | 3.9e-05, 3.9e-05, 3.9e-05, 3.9e-05, 3.9e-05 | N, N, N, N, N | 1, None |
| c560_base | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | cv | 2.27e-06 | 0.0227 | 3.08e-05, 3.08e-05, not judged, 3.08e-05, not judged | N, N, N, N, N | 6, None |
| c560_base | k_stuck | 8.45e-09 | 0.000845 | 4.23e-05, 4.23e-05, 4.23e-05, 4.23e-05, 4.23e-05 | N, N, N, N, N | 10, None |
| c560_base | keff | 4.39e-08 | 0.00439 | 0.00022, 0.00022, 0.00022, 0.00022, 0.00022 | N, N, N, N, N | 1, 7 |
| c560_base | keff_rod | 5.54e-08 | 0.00554 | 0.00022, 0.00022, 0.00022, 0.00022, 0.00022 | N, N, N, N, N | 6, 1 |
| c560_base | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c560_base | p_haling | 6.22e-07 | 0.00622 | 0.000182, 0.000182, 0.000182, 0.000182, 0.000182 | N, N, N, N, N | 10, None |
| c560_base | pbpr | 1.95e-06 | 0.0195 | 0.00017, 0.00017, not judged, 0.00017, not judged | N, N, N, N, N | 1, None |
| c560_base | rod_x | 1.05e-06 | 0.00105 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 1, 3 |
| c560_base | rpf_boc | 1.98e-06 | 0.0198 | 0.00117, 0.00117, 0.00117, 0.00117, 0.00117 | N, N, N, N, N | 6, None |
| c560_base | rpf_max | 3.82e-06 | 0.0382 | 0.00017, 0.00017, not judged, 0.00017, not judged | N, N, N, N, N | 1, None |
| c560_base | rpf_states | 7.89e-06 | 0.0789 | 0.00128, 0.00128, not judged, 0.00128, not judged | N, N, N, N, N | 1, 4 |
| c560_base | sdm | 1.2e-08 | 0.0012 | 1.99e-05, 1.99e-05, 1.99e-05, 1.99e-05, 1.99e-05 | N, N, N, N, N | 1, None |
| c560_base | shortfall | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | violations | 1.95e-06 | 0.0195 | 0.00017, 0.00017, 1.69e-05, 0.00017, 1.69e-05 | N, N, N, N, N | 1, None |
| c560_solve_core | flux_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_solve_core | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_solve_core | power_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_base | E_states | 1.96e-05 | 0.0196 | 0.000698, 0.000698, not judged, 0.000698, not judged | N, N, N, N, N | 6, 3 |
| c764_base | E_target | 6.55e-06 | 0.00655 | 0.000144, 0.000144, not judged, 0.000144, not judged | N, N, N, N, N | 6, None |
| c764_base | L_efpd | 7.52e-05 | 0.000752 | 8.11e-05, 8.11e-05, 8.11e-05, 8.11e-05, 8.11e-05 | N, N, N, N, N | 3, None |
| c764_base | R | 7.9e-09 | 0.00079 | 1.98e-05, 1.98e-05, 1.98e-05, 1.98e-05, 1.98e-05 | N, N, N, N, N | 10, None |
| c764_base | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_base | cv | 3.96e-06 | 0.0396 | 5.53e-05, 5.53e-05, not judged, 5.53e-05, not judged | N, N, N, N, N | 5, None |
| c764_base | k_stuck | 4e-09 | 0.0004 | 2e-05, 2e-05, 2e-05, 2e-05, 2e-05 | N, N, N, N, N | 6, None |
| c764_base | keff | 2.03e-08 | 0.00203 | 0.000101, 0.000101, 0.000101, 0.000101, 0.000101 | N, N, N, N, N | 1, 6 |
| c764_base | keff_rod | 3.12e-08 | 0.00312 | 8.83e-05, 8.83e-05, 8.83e-05, 8.83e-05, 8.83e-05 | N, N, N, N, N | 1, 7 |
| c764_base | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_base | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c764_base | p_haling | 8.16e-07 | 0.00816 | 0.000268, 0.000268, 0.000268, 0.000268, 0.000268 | N, N, N, N, N | 8, None |
| c764_base | pbpr | 3.96e-06 | 0.0396 | 0.000343, 0.000343, not judged, 0.000343, not judged | N, N, N, N, N | 5, None |
| c764_base | rod_x | 4.4e-07 | 0.00044 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 0, 4 |
| c764_base | rpf_boc | 2.11e-06 | 0.0211 | 0.000995, 0.000995, 0.000995, 0.000995, 0.000995 | N, N, N, N, N | 1, None |
| c764_base | rpf_max | 7.75e-06 | 0.0775 | 0.000343, 0.000343, not judged, 0.000343, not judged | N, N, N, N, N | 5, None |
| c764_base | rpf_states | 1.1e-05 | 0.11 | 0.0018, 0.0018, not judged, 0.0018, not judged | N, N, N, N, N | 5, 2 |
| c764_base | sdm | 9.86e-09 | 0.000986 | 1.64e-05, 1.64e-05, 1.64e-05, 1.64e-05, 1.64e-05 | N, N, N, N, N | 10, None |
| c764_base | shortfall | 2.81e-05 | 0.000281 | 5.96e-05, 5.96e-05, 5.96e-05, 5.96e-05, 5.96e-05 | N, N, N, N, N | 10, None |
| c764_base | violations | 3.96e-06 | 0.0396 | 0.000343, 0.000343, 1.64e-05, 0.000343, 1.64e-05 | N, N, N, N, N | 5, None |
| c764_solve_core | flux_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_solve_core | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_solve_core | power_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| problem_BWR-cost | c | 3.51e-05 | 0.000351 | 0, 0, 0, 0, 0 | N, N, N, N, N | 18, None |
| problem_BWR-cost | cv | 1.13e-06 | 0.0113 | 0, 0, 0, 0, 0 | N, N, N, N, N | 15, None |
| problem_BWR-cost | s | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| problem_BWR-margin | c | 3.51e-05 | 0.000351 | 0, 0, 0, 0, 0 | N, N, N, N, N | 18, None |
| problem_BWR-margin | cv | 1.13e-06 | 0.0113 | 0, 0, 0, 0, 0 | N, N, N, N, N | 15, None |
| problem_BWR-margin | s | 8.73e-07 | 0.00873 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |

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

## V-13 on the adversarial set (reported apart; Decision 1)

| Core | Solve type | maps | pass | worst dk | worst max dphi | cap hits |
|---|---|---|---|---|---|---|
| c240 | hot_aro | 370 | True | 4.15e-14 | 1.2e-06 | 0 |
| c240 | hot_rod | 370 | True | 4.03e-14 | 1.3e-06 | 0 |
| c240 | cold | 740 | True | 4.7e-14 | 1.41e-06 | 0 |
| c560 | hot_aro | 370 | True | 2.46e-14 | 1.52e-06 | 0 |
| c560 | hot_rod | 370 | True | 5.13e-14 | 1.15e-06 | 0 |
| c560 | cold | 740 | True | 2.58e-14 | 2e-06 | 0 |
| c764 | hot_aro | 370 | True | 2.09e-14 | 1.28e-06 | 0 |
| c764 | hot_rod | 370 | True | 2.55e-14 | 1.3e-06 | 0 |
| c764 | cold | 740 | True | 4.53e-14 | 1.99e-06 | 0 |

## Notes

- 7.5 v6.1: the class S limits are confirmed; Decision 3 was withdrawn (D-0011). A class S verdict is final only when all five modes give it; otherwise the method is not adopted until Pete chooses the rule.
- Not checked here: CALC-012 rule R2, the existing tests, determinism.
- The V-13 result is reported apart and never changes the class verdict.
