# Class check report

- Replaced version: `/home/user/ga/.devteam/bwr-toy-model/build/prototypes/solver/L1` (commit 2de313f9fd1ecc6d00c83d6e9f746afc47066b52, MODEL_VERSION None)
- Candidate: `/home/user/ga/.devteam/bwr-toy-model/build/prototypes/solver/Lp` (commit 2de313f9fd1ecc6d00c83d6e9f746afc47066b52, MODEL_VERSION None, float32: False)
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
| adv_c560 | 331 | search:hot_rod[1] | 3.783563163738817 | 0.154, rpf_states | False | 0.142, rpf_states | 0.256, 0.00071, 0.00405 (as produced) |
| adv_c560 | 332 | search:hot_rod[2] | 8.824112366898785 | 0.125, rpf_states | False | 0.0909, rpf_states | 0.0686, 0.000455, 0.00115 (as produced) |
| adv_c764 | 191 | random[191] | 2.0633015988225742 | 0.0068, rpf_states | False | 0.0107, rpf_states | 0.0285, 5.33e-05, 0.000273 (as produced) |
| adv_c764 | 290 | random[290] | 10.664149907966475 | 0.0295, rpf_states | False | 0.000888, rpf_states | 0.000315, 4.44e-06, 3.49e-06 (as produced) |
| adv_c764 | 301 | decoupled:centre+diag:all-fresh | 2.9650708995184774 | 0.00929, rpf_states | False | 0.00466, rpf_states | 0.0577, 2.33e-05, 0.000428 (as produced) |
| adv_c764 | 333 | search:hot_rod[3] | 9.834219980954058 | 0.28, rpf_states | False | 0.0138, rpf_states | 0.000933, 6.88e-05, 0 (as produced) |
| adv_c764 | 334 | search:hot_rod[4] | 2.30097156032816 | 0.032, rpf_states | False | 0.001, rpf_states | 0.000833, 5.02e-06, 3.34e-06 (as produced) |
| adv_c764 | 335 | search:hot_rod[5] | 17.760097525673146 | 0.209, rpf_states | False | 0.00855, rpf_states | 0.0184, 4.28e-05, 0.000183 (as produced) |
| adv_c764 | 336 | search:hot_rod[6] | 40.40181927397315 | 0.274, rpf_states | False | 0.000523, rpf_states | 0.000624, 2.62e-06, 9.57e-06 (as produced) |
| adv_c764 | 337 | search:hot_rod[7] | 2.8973113466145963 | 0.0549, rpf_states | False | 0.00319, rpf_states | 0.00416, 1.6e-05, 0.000126 (as produced) |
| adv_c764 | 342 | search:hot_rod[12] | 3.619285398856365 | 0.0531, rpf_states | False | 0.00408, rpf_states | 0.00199, 2.04e-05, 8.15e-07 (as produced) |
| adv_c764 | 344 | search:hot_rod[14] | 5.537554924644282 | 0.101, rpf_states | False | 0.000697, rpf_states | 0.00148, 3.48e-06, 0.0001 (as produced) |
| adv_c764 | 353 | search:cold[3] | 5.5809140609577765 | 0.00438, rpf_states | False | 0.00356, rpf_states | 0.00421, 1.78e-05, 0.00015 (as produced) |
| adv_c764 | 364 | search:cold[14] | 5.667492769134018 | 0.0473, rpf_states | False | 0.0357, rpf_states | 0.0548, 0.000178, 0.00111 (as produced) |
| adv_c764 | 368 | search:cold[18] | 9.561114563067054 | 0.0421, rpf_states | False | 0.0677, rpf_states | 0.00458, 0.000338, 8.08e-05 (as produced) |

## Loadings outside class S, per mode

- A: none
- B: none
- C: none
- A2: none
- C2: none

## Worst output per case and key

| Case | Key | max abs diff | /N ceiling | /S limit (A, B, C, A2, C2) | class (A, B, C, A2, C2) | worst loading, state |
|---|---|---|---|---|---|---|
| adv_c240 | E_states | 0.00011 | 0.11 | 0.00198, 0.00198, not judged, 0.00198, not judged | N, N, N, N, N | 303, 3 |
| adv_c240 | E_target | 3.18e-05 | 0.0318 | 0.000279, 0.000279, not judged, 0.000279, not judged | N, N, N, N, N | 248, None |
| adv_c240 | L_efpd | 0.00033 | 0.0033 | 0.000594, 0.000594, 0.000594, 0.000594, 0.000594 | N, N, N, N, N | 248, None |
| adv_c240 | R | 9.35e-08 | 0.00935 | 0.000234, 0.000234, 0.000234, 0.000234, 0.000234 | N, N, N, N, N | 303, None |
| adv_c240 | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c240 | cv | 9.11e-06 | 0.0911 | 0.000135, 0.000135, not judged, 0.000135, not judged | N, N, N, N, N | 24, None |
| adv_c240 | k_stuck | 7.18e-08 | 0.00718 | 0.000359, 0.000359, 0.000359, 0.000359, 0.000359 | N, N, N, N, N | 170, None |
| adv_c240 | keff | 1.21e-07 | 0.0121 | 0.000607, 0.000607, 0.000607, 0.000607, 0.000607 | N, N, N, N, N | 248, 6 |
| adv_c240 | keff_rod | 1.33e-07 | 0.0133 | 0.000342, 0.000342, 0.000342, 0.000342, 0.000342 | N, N, N, N, N | 349, 4 |
| adv_c240 | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c240 | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| adv_c240 | p_haling | 4.84e-07 | 0.00484 | 0.000257, 0.000257, 0.000257, 0.000257, 0.000257 | N, N, N, N, N | 42, None |
| adv_c240 | pbpr | 1.82e-05 | 0.182 | 0.00371, 0.00371, not judged, 0.00371, not judged | N, N, N, N, N | 303, None |
| adv_c240 | rod_x | 1.23e-06 | 0.00123 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 280, 4 |
| adv_c240 | rpf_boc | 6.24e-06 | 0.0624 | 0.000794, 0.000794, 0.000794, 0.000794, 0.000794 | N, N, N, N, N | 315, None |
| adv_c240 | rpf_max | 3.56e-05 | 0.356 | 0.00371, 0.00371, not judged, 0.00371, not judged | N, N, N, N, N | 303, None |
| adv_c240 | rpf_states | 3.59e-05 | 0.359 | 0.00542, 0.00542, not judged, 0.00542, not judged | N, N, N, N, N | 303, 2 |
| adv_c240 | sdm | 1.02e-07 | 0.0102 | 0.000171, 0.000171, 0.000171, 0.000171, 0.000171 | N, N, N, N, N | 303, None |
| adv_c240 | shortfall | 0.00033 | 0.0033 | 0.000594, 0.000594, 0.000594, 0.000594, 0.000594 | N, N, N, N, N | 248, None |
| adv_c240 | violations | 8.36e-06 | 0.0836 | 0.000508, 0.000508, 0.000139, 0.000508, 0.000139 | N, N, N, N, N | 24, None |
| adv_c560 | E_states | 0.000322 | 0.322 | 0.00864, 0.00864, not judged, 0.0243, not judged | N, N, N, N, N | 269, 5 |
| adv_c560 | E_target | 0.000101 | 0.101 | 0.00226, 0.00226, not judged, 0.00961, not judged | N, N, N, N, N | 269, None |
| adv_c560 | L_efpd | 0.0038 | 0.038 | 0.00175, 0.00175, 0.00175, 0.0118, 0.00175 | N, N, N, N, N | 309, None |
| adv_c560 | R | 1.49e-07 | 0.0149 | 0.000373, 0.000373, 0.000373, 0.000514, 0.000373 | N, N, N, N, N | 308, None |
| adv_c560 | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c560 | cv | 4.37e-05 | 0.437 | 0.000622, 0.000622, not judged, 0.00122, not judged | N, N, N, N, N | 47, None |
| adv_c560 | k_stuck | 1.13e-07 | 0.0113 | 0.000563, 0.000563, 0.000563, 0.000563, 0.000563 | N, N, N, N, N | 276, None |
| adv_c560 | keff | 4.66e-07 | 0.0466 | 0.00233, 0.00233, 0.00233, 0.014, 0.00233 | N, N, N, N, N | 309, 7 |
| adv_c560 | keff_rod | 4.11e-07 | 0.0411 | 0.00123, 0.00123, 0.00123, 0.014, 0.00123 | N, N, N, N, N | 269, 5 |
| adv_c560 | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c560 | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| adv_c560 | p_haling | 5.67e-07 | 0.00567 | 0.00027, 0.00027, 0.00027, 0.00027, 0.00027 | N, N, N, N, N | 300, None |
| adv_c560 | pbpr | 4.3e-05 | 0.43 | 0.0042, 0.0042, not judged, 0.00797, not judged | N, N, N, N, N | 47, None |
| adv_c560 | rod_x | 6.5e-06 | 0.0065 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 269, 5 |
| adv_c560 | rpf_boc | 6.58e-06 | 0.0658 | 0.00134, 0.00134, 0.00134, 0.00134, 0.00134 | N, N, N, N, N | 161, None |
| adv_c560 | rpf_max | 8.42e-05 | 0.842 | 0.0042, 0.0042, not judged, 0.00797, not judged | N, N, N, N, N | 47, None |
| adv_c560 | rpf_states | 0.000373 | 3.73 | 0.0344, 0.0344, not judged, 0.154, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 332, 3 |
| adv_c560 | sdm | 1.44e-07 | 0.0144 | 0.00024, 0.00024, 0.00024, 0.000368, 0.00024 | N, N, N, N, N | 308, None |
| adv_c560 | shortfall | 0.000326 | 0.00326 | 0.000427, 0.000427, 0.000427, 0.000427, 0.000427 | N, N, N, N, N | 323, None |
| adv_c560 | violations | 4.3e-05 | 0.43 | 0.0042, 0.0042, 0.00019, 0.00797, 0.00019 | N, N, N, N, N | 47, None |
| adv_c764 | E_states | 0.00316 | 3.16 | 0.0499, 0.0499, not judged, 0.0502, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 347, 5 |
| adv_c764 | E_target | 0.00149 | 1.49 | 0.0151, 0.0151, not judged, 0.0151, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 335, None |
| adv_c764 | L_efpd | 0.00984 | 0.0984 | 0.0135, 0.0135, 0.0135, 0.0135, 0.0135 | N, N, N, N, N | 346, None |
| adv_c764 | R | 6.7e-07 | 0.067 | 0.00167, 0.00167, 0.00167, 0.00167, 0.00167 | N, N, N, N, N | 347, None |
| adv_c764 | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c764 | cv | 0.00156 | 15.6 | 0.0197, 0.0197, not judged, 0.0205, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 335, None |
| adv_c764 | k_stuck | 1.06e-07 | 0.0106 | 0.000531, 0.000531, 0.000531, 0.000531, 0.000531 | N, N, N, N, N | 147, None |
| adv_c764 | keff | 4.97e-06 | 0.497 | 0.0249, 0.0249, 0.0249, 0.0258, 0.0249 | N, N, N, N, N | 335, 5 |
| adv_c764 | keff_rod | 4.07e-06 | 0.407 | 0.0155, 0.0155, 0.0155, 0.0155, 0.0155 | N, N, N, N, N | 335, 6 |
| adv_c764 | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| adv_c764 | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| adv_c764 | p_haling | 1.04e-05 | 0.104 | 0.0013, 0.0013, 0.0013, 0.0013, 0.0013 | N, N, N, N, N | 309, None |
| adv_c764 | pbpr | 0.00156 | 15.6 | 0.0808, 0.0808, not judged, 0.0842, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 335, None |
| adv_c764 | rod_x | 0.000151 | 0.151 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 336, 1 |
| adv_c764 | rpf_boc | 8.59e-06 | 0.0859 | 0.00248, 0.00248, 0.00248, 0.00248, 0.00248 | N, N, N, N, N | 248, None |
| adv_c764 | rpf_max | 0.00305 | 30.5 | 0.0808, 0.0808, not judged, 0.0842, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 335, None |
| adv_c764 | rpf_states | 0.00305 | 30.5 | 0.274, 0.274, not judged, 0.28, not judged | S, S, S (reported, not judged), S, S (reported, not judged) | 335, 2 |
| adv_c764 | sdm | 6.94e-07 | 0.0694 | 0.00116, 0.00116, 0.00116, 0.00116, 0.00116 | N, N, N, N, N | 347, None |
| adv_c764 | shortfall | 0.00356 | 0.0356 | 0.00518, 0.00518, 0.00518, 0.00518, 0.00518 | N, N, N, N, N | 355, None |
| adv_c764 | violations | 0.00156 | 15.6 | 0.0808, 0.0808, 0.00116, 0.0842, 0.00116 | S, S, S, S, S | 335, None |
| c240_base | E_states | 1.34e-05 | 0.0134 | 0.000415, 0.000415, not judged, 0.000415, not judged | N, N, N, N, N | 9, 5 |
| c240_base | E_target | 1.04e-05 | 0.0104 | 0.000108, 0.000108, not judged, 0.000108, not judged | N, N, N, N, N | 4, None |
| c240_base | L_efpd | 7.82e-05 | 0.000782 | 0.000134, 0.000134, 0.000134, 0.000134, 0.000134 | N, N, N, N, N | 12, None |
| c240_base | R | 1.63e-08 | 0.00163 | 4.07e-05, 4.07e-05, 4.07e-05, 4.07e-05, 4.07e-05 | N, N, N, N, N | 5, None |
| c240_base | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_base | cv | 2.84e-06 | 0.0284 | 4.22e-05, 4.22e-05, not judged, 4.22e-05, not judged | N, N, N, N, N | 16, None |
| c240_base | k_stuck | 4.35e-08 | 0.00435 | 0.000218, 0.000218, 0.000218, 0.000218, 0.000218 | N, N, N, N, N | 7, None |
| c240_base | keff | 2.77e-08 | 0.00277 | 0.000139, 0.000139, 0.000139, 0.000139, 0.000139 | N, N, N, N, N | 12, 5 |
| c240_base | keff_rod | 9.75e-08 | 0.00975 | 0.000133, 0.000133, 0.000133, 0.000133, 0.000133 | N, N, N, N, N | 11, 2 |
| c240_base | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_base | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_base | p_haling | 1.85e-07 | 0.00185 | 4.97e-05, 4.97e-05, 4.97e-05, 4.97e-05, 4.97e-05 | N, N, N, N, N | 13, None |
| c240_base | pbpr | 1.54e-06 | 0.0154 | 0.000247, 0.000247, not judged, 0.000247, not judged | N, N, N, N, N | 6, None |
| c240_base | rod_x | 6.98e-07 | 0.000698 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 19, 4 |
| c240_base | rpf_boc | 1.32e-06 | 0.0132 | 0.000489, 0.000489, 0.000489, 0.000489, 0.000489 | N, N, N, N, N | 1, None |
| c240_base | rpf_max | 3.01e-06 | 0.0301 | 0.000247, 0.000247, not judged, 0.000247, not judged | N, N, N, N, N | 6, None |
| c240_base | rpf_states | 5.49e-06 | 0.0549 | 0.000961, 0.000961, not judged, 0.000961, not judged | N, N, N, N, N | 11, 0 |
| c240_base | sdm | 4.35e-08 | 0.00435 | 7.26e-05, 7.26e-05, 7.26e-05, 7.26e-05, 7.26e-05 | N, N, N, N, N | 7, None |
| c240_base | shortfall | 7.82e-05 | 0.000782 | 0.000134, 0.000134, 0.000134, 0.000134, 0.000134 | N, N, N, N, N | 12, None |
| c240_base | violations | 2.13e-06 | 0.0213 | 0.000247, 0.000247, 3.55e-05, 0.000247, 3.55e-05 | N, N, N, N, N | 13, None |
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
| c240_mode_sequence | E_target | 5.94e-06 | 0.00594 | 0.000107, 0.000107, not judged, 0.000107, not judged | N, N, N, N, N | 7, None |
| c240_mode_sequence | L_efpd | 0.000129 | 0.00129 | 9.83e-05, 9.83e-05, 9.83e-05, 9.83e-05, 9.83e-05 | N, N, N, N, N | 0, None |
| c240_mode_sequence | R | 1.53e-08 | 0.00153 | 3.82e-05, 3.82e-05, 3.82e-05, 3.82e-05, 3.82e-05 | N, N, N, N, N | 1, None |
| c240_mode_sequence | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_mode_sequence | cv | 2.25e-06 | 0.0225 | 3.29e-05, 3.29e-05, not judged, 3.29e-05, not judged | N, N, N, N, N | 17, None |
| c240_mode_sequence | k_stuck | 4.35e-08 | 0.00435 | 0.000218, 0.000218, 0.000218, 0.000218, 0.000218 | N, N, N, N, N | 7, None |
| c240_mode_sequence | keff | 5.69e-08 | 0.00569 | 0.000284, 0.000284, 0.000284, 0.000284, 0.000284 | N, N, N, N, N | 0, 5 |
| c240_mode_sequence | keff_rod | 2.67e-08 | 0.00267 | 0.000134, 0.000134, 0.000134, 0.000134, 0.000134 | N, N, N, N, N | 1, 7 |
| c240_mode_sequence | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_mode_sequence | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_mode_sequence | p_haling | 1.85e-07 | 0.00185 | 4.97e-05, 4.97e-05, 4.97e-05, 4.97e-05, 4.97e-05 | N, N, N, N, N | 13, None |
| c240_mode_sequence | pbpr | 1.37e-06 | 0.0137 | 0.000207, 0.000207, not judged, 0.000207, not judged | N, N, N, N, N | 1, None |
| c240_mode_sequence | rod_x | 1.2e-06 | 0.0012 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 7, 3 |
| c240_mode_sequence | rpf_boc | 1.32e-06 | 0.0132 | 0.000489, 0.000489, 0.000489, 0.000489, 0.000489 | N, N, N, N, N | 1, None |
| c240_mode_sequence | rpf_max | 2.69e-06 | 0.0269 | 0.000207, 0.000207, not judged, 0.000207, not judged | N, N, N, N, N | 1, None |
| c240_mode_sequence | rpf_states | 4.13e-06 | 0.0413 | 0.00108, 0.00108, not judged, 0.00108, not judged | N, N, N, N, N | 7, 7 |
| c240_mode_sequence | sdm | 4.35e-08 | 0.00435 | 7.26e-05, 7.26e-05, 7.26e-05, 7.26e-05, 7.26e-05 | N, N, N, N, N | 7, None |
| c240_mode_sequence | shortfall | 4.96e-05 | 0.000496 | 9.83e-05, 9.83e-05, 9.83e-05, 9.83e-05, 9.83e-05 | N, N, N, N, N | 4, None |
| c240_mode_sequence | violations | 2.1e-06 | 0.021 | 0.000207, 0.000207, 3.5e-05, 0.000207, 3.5e-05 | N, N, N, N, N | 13, None |
| c240_pc_off | E_states | 1.99e-05 | 0.0199 | 0.000961, 0.000961, not judged, 0.000961, not judged | N, N, N, N, N | 9, 6 |
| c240_pc_off | E_target | 1.74e-05 | 0.0174 | 0.000213, 0.000213, not judged, 0.000213, not judged | N, N, N, N, N | 9, None |
| c240_pc_off | L_efpd | 0.000126 | 0.00126 | 0.000188, 0.000188, 0.000188, 0.000188, 0.000188 | N, N, N, N, N | 12, None |
| c240_pc_off | R | 2.11e-08 | 0.00211 | 5.27e-05, 5.27e-05, 5.27e-05, 5.27e-05, 5.27e-05 | N, N, N, N, N | 5, None |
| c240_pc_off | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_pc_off | cv | 2.02e-06 | 0.0202 | 3.04e-05, 3.04e-05, not judged, 3.04e-05, not judged | N, N, N, N, N | 13, None |
| c240_pc_off | k_stuck | 4.35e-08 | 0.00435 | 0.000218, 0.000218, 0.000218, 0.000218, 0.000218 | N, N, N, N, N | 7, None |
| c240_pc_off | keff | 3.9e-08 | 0.0039 | 0.000195, 0.000195, 0.000195, 0.000195, 0.000195 | N, N, N, N, N | 12, 6 |
| c240_pc_off | keff_rod | 5.4e-08 | 0.0054 | 0.000195, 0.000195, 0.000195, 0.000195, 0.000195 | N, N, N, N, N | 5, 4 |
| c240_pc_off | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_pc_off | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_pc_off | p_haling | 1.85e-07 | 0.00185 | 4.97e-05, 4.97e-05, 4.97e-05, 4.97e-05, 4.97e-05 | N, N, N, N, N | 13, None |
| c240_pc_off | pbpr | 1.55e-06 | 0.0155 | 0.000311, 0.000311, not judged, 0.000311, not judged | N, N, N, N, N | 9, None |
| c240_pc_off | rod_x | 5.72e-07 | 0.000572 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 11, 2 |
| c240_pc_off | rpf_boc | 1.32e-06 | 0.0132 | 0.000489, 0.000489, 0.000489, 0.000489, 0.000489 | N, N, N, N, N | 1, None |
| c240_pc_off | rpf_max | 3.03e-06 | 0.0303 | 0.000311, 0.000311, not judged, 0.000311, not judged | N, N, N, N, N | 9, None |
| c240_pc_off | rpf_states | 5.49e-06 | 0.0549 | 0.000961, 0.000961, not judged, 0.000961, not judged | N, N, N, N, N | 11, 0 |
| c240_pc_off | sdm | 4.35e-08 | 0.00435 | 7.26e-05, 7.26e-05, 7.26e-05, 7.26e-05, 7.26e-05 | N, N, N, N, N | 7, None |
| c240_pc_off | shortfall | 0.000126 | 0.00126 | 0.000188, 0.000188, 0.000188, 0.000188, 0.000188 | N, N, N, N, N | 12, None |
| c240_pc_off | violations | 2.25e-06 | 0.0225 | 0.000153, 0.000153, 3.76e-05, 0.000153, 3.76e-05 | N, N, N, N, N | 17, None |
| c240_rank_kinf | E_states | 7.9e-06 | 0.0079 | 0.000306, 0.000306, not judged, 0.000306, not judged | N, N, N, N, N | 7, 2 |
| c240_rank_kinf | E_target | 4.9e-06 | 0.0049 | 8.61e-05, 8.61e-05, not judged, 8.61e-05, not judged | N, N, N, N, N | 4, None |
| c240_rank_kinf | L_efpd | 5.79e-05 | 0.000579 | 6.41e-05, 6.41e-05, 6.41e-05, 6.41e-05, 6.41e-05 | N, N, N, N, N | 4, None |
| c240_rank_kinf | R | 1.64e-08 | 0.00164 | 4.09e-05, 4.09e-05, 4.09e-05, 4.09e-05, 4.09e-05 | N, N, N, N, N | 1, None |
| c240_rank_kinf | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_kinf | cv | 2.24e-06 | 0.0224 | 3.35e-05, 3.35e-05, not judged, 3.35e-05, not judged | N, N, N, N, N | 13, None |
| c240_rank_kinf | k_stuck | 4.35e-08 | 0.00435 | 0.000218, 0.000218, 0.000218, 0.000218, 0.000218 | N, N, N, N, N | 7, None |
| c240_rank_kinf | keff | 2.07e-08 | 0.00207 | 0.000104, 0.000104, 0.000104, 0.000104, 0.000104 | N, N, N, N, N | 14, 0 |
| c240_rank_kinf | keff_rod | 2.82e-08 | 0.00282 | 6.8e-05, 6.8e-05, 6.8e-05, 6.8e-05, 6.8e-05 | N, N, N, N, N | 3, 0 |
| c240_rank_kinf | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_kinf | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_rank_kinf | pbpr | 1.18e-06 | 0.0118 | 0.000206, 0.000206, not judged, 0.000206, not judged | N, N, N, N, N | 3, None |
| c240_rank_kinf | rod_x | 8.59e-08 | 8.59e-05 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 13, 4 |
| c240_rank_kinf | rpf_boc | 1.23e-06 | 0.0123 | 0.000707, 0.000707, 0.000707, 0.000707, 0.000707 | N, N, N, N, N | 9, None |
| c240_rank_kinf | rpf_max | 2.31e-06 | 0.0231 | 0.000206, 0.000206, not judged, 0.000206, not judged | N, N, N, N, N | 3, None |
| c240_rank_kinf | rpf_states | 3.84e-06 | 0.0384 | 0.000735, 0.000735, not judged, 0.000735, not judged | N, N, N, N, N | 7, 1 |
| c240_rank_kinf | sdm | 4.35e-08 | 0.00435 | 7.26e-05, 7.26e-05, 7.26e-05, 7.26e-05, 7.26e-05 | N, N, N, N, N | 7, None |
| c240_rank_kinf | shortfall | 5.79e-05 | 0.000579 | 6.41e-05, 6.41e-05, 6.41e-05, 6.41e-05, 6.41e-05 | N, N, N, N, N | 4, None |
| c240_rank_kinf | violations | 2.25e-06 | 0.0225 | 0.000206, 0.000206, 3.75e-05, 0.000206, 3.75e-05 | N, N, N, N, N | 13, None |
| c240_rank_power | E_states | 1.8e-05 | 0.018 | 0.000409, 0.000409, not judged, 0.000409, not judged | N, N, N, N, N | 1, 7 |
| c240_rank_power | E_target | 1.79e-05 | 0.0179 | 0.000243, 0.000243, not judged, 0.000243, not judged | N, N, N, N, N | 1, None |
| c240_rank_power | L_efpd | 0.000151 | 0.00151 | 0.000234, 0.000234, 0.000234, 0.000234, 0.000234 | N, N, N, N, N | 1, None |
| c240_rank_power | R | 2.09e-08 | 0.00209 | 5.22e-05, 5.22e-05, 5.22e-05, 5.22e-05, 5.22e-05 | N, N, N, N, N | 14, None |
| c240_rank_power | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_power | cv | 2.93e-06 | 0.0293 | 4.28e-05, 4.28e-05, not judged, 4.28e-05, not judged | N, N, N, N, N | 17, None |
| c240_rank_power | k_stuck | 4.35e-08 | 0.00435 | 0.000218, 0.000218, 0.000218, 0.000218, 0.000218 | N, N, N, N, N | 7, None |
| c240_rank_power | keff | 5.8e-08 | 0.0058 | 0.00029, 0.00029, 0.00029, 0.00029, 0.00029 | N, N, N, N, N | 1, 6 |
| c240_rank_power | keff_rod | 2.63e-08 | 0.00263 | 0.000123, 0.000123, 0.000123, 0.000123, 0.000123 | N, N, N, N, N | 19, 4 |
| c240_rank_power | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rank_power | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_rank_power | pbpr | 1.26e-06 | 0.0126 | 0.000149, 0.000149, not judged, 0.000149, not judged | N, N, N, N, N | 4, None |
| c240_rank_power | rod_x | 1.01e-06 | 0.00101 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 19, 5 |
| c240_rank_power | rpf_boc | 1.23e-06 | 0.0123 | 0.000707, 0.000707, 0.000707, 0.000707, 0.000707 | N, N, N, N, N | 9, None |
| c240_rank_power | rpf_max | 2.46e-06 | 0.0246 | 0.000149, 0.000149, not judged, 0.000149, not judged | N, N, N, N, N | 4, None |
| c240_rank_power | rpf_states | 3.89e-06 | 0.0389 | 0.00101, 0.00101, not judged, 0.00101, not judged | N, N, N, N, N | 2, 4 |
| c240_rank_power | sdm | 4.35e-08 | 0.00435 | 7.26e-05, 7.26e-05, 7.26e-05, 7.26e-05, 7.26e-05 | N, N, N, N, N | 7, None |
| c240_rank_power | shortfall | 0.000151 | 0.00151 | 0.000234, 0.000234, 0.000234, 0.000234, 0.000234 | N, N, N, N, N | 1, None |
| c240_rank_power | violations | 2.21e-06 | 0.0221 | 0.000149, 0.000149, 3.69e-05, 0.000149, 3.69e-05 | N, N, N, N, N | 17, None |
| c240_rods_off | E_states | 1.31e-05 | 0.0131 | 0.000489, 0.000489, not judged, 0.000489, not judged | N, N, N, N, N | 1, 7 |
| c240_rods_off | E_target | 1.28e-05 | 0.0128 | 0.000297, 0.000297, not judged, 0.000297, not judged | N, N, N, N, N | 1, None |
| c240_rods_off | L_efpd | 5.6e-05 | 0.00056 | 6.49e-05, 6.49e-05, 6.49e-05, 6.49e-05, 6.49e-05 | N, N, N, N, N | 1, None |
| c240_rods_off | R | 1.59e-08 | 0.00159 | 3.98e-05, 3.98e-05, 3.98e-05, 3.98e-05, 3.98e-05 | N, N, N, N, N | 14, None |
| c240_rods_off | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rods_off | cv | 2.16e-06 | 0.0216 | 3.22e-05, 3.22e-05, not judged, 3.22e-05, not judged | N, N, N, N, N | 13, None |
| c240_rods_off | k_stuck | 4.35e-08 | 0.00435 | 0.000218, 0.000218, 0.000218, 0.000218, 0.000218 | N, N, N, N, N | 7, None |
| c240_rods_off | keff | 2.5e-08 | 0.0025 | 0.000125, 0.000125, 0.000125, 0.000125, 0.000125 | N, N, N, N, N | 1, 3 |
| c240_rods_off | keff_rod | 2.5e-08 | 0.0025 | 0.000125, 0.000125, 0.000125, 0.000125, 0.000125 | N, N, N, N, N | 1, 3 |
| c240_rods_off | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_rods_off | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c240_rods_off | p_haling | 1.85e-07 | 0.00185 | 4.97e-05, 4.97e-05, 4.97e-05, 4.97e-05, 4.97e-05 | N, N, N, N, N | 13, None |
| c240_rods_off | pbpr | 7.8e-07 | 0.0078 | 0.000113, 0.000113, not judged, 0.000113, not judged | N, N, N, N, N | 18, None |
| c240_rods_off | rod_x | 0 | 0 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 0, 0 |
| c240_rods_off | rpf_boc | 1.32e-06 | 0.0132 | 0.000489, 0.000489, 0.000489, 0.000489, 0.000489 | N, N, N, N, N | 1, None |
| c240_rods_off | rpf_max | 1.53e-06 | 0.0153 | 0.000113, 0.000113, not judged, 0.000113, not judged | N, N, N, N, N | 18, None |
| c240_rods_off | rpf_states | 5.93e-06 | 0.0593 | 0.000779, 0.000779, not judged, 0.000779, not judged | N, N, N, N, N | 12, 7 |
| c240_rods_off | sdm | 4.35e-08 | 0.00435 | 7.26e-05, 7.26e-05, 7.26e-05, 7.26e-05, 7.26e-05 | N, N, N, N, N | 7, None |
| c240_rods_off | shortfall | 5.6e-05 | 0.00056 | 6.49e-05, 6.49e-05, 6.49e-05, 6.49e-05, 6.49e-05 | N, N, N, N, N | 1, None |
| c240_rods_off | violations | 2.16e-06 | 0.0216 | 0.000113, 0.000113, 3.6e-05, 0.000113, 3.6e-05 | N, N, N, N, N | 13, None |
| c240_solve_core | flux_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_solve_core | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c240_solve_core | power_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | E_states | 1.69e-05 | 0.0169 | 0.00119, 0.00119, not judged, 0.00119, not judged | N, N, N, N, N | 7, 2 |
| c560_base | E_target | 1.19e-05 | 0.0119 | 0.000244, 0.000244, not judged, 0.000244, not judged | N, N, N, N, N | 6, None |
| c560_base | L_efpd | 0.000165 | 0.00165 | 0.000241, 0.000241, 0.000241, 0.000241, 0.000241 | N, N, N, N, N | 7, None |
| c560_base | R | 2.47e-08 | 0.00247 | 6.18e-05, 6.18e-05, 6.18e-05, 6.18e-05, 6.18e-05 | N, N, N, N, N | 7, None |
| c560_base | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | cv | 2.65e-06 | 0.0265 | 3.54e-05, 3.54e-05, not judged, 3.54e-05, not judged | N, N, N, N, N | 10, None |
| c560_base | k_stuck | 3.8e-08 | 0.0038 | 0.00019, 0.00019, 0.00019, 0.00019, 0.00019 | N, N, N, N, N | 8, None |
| c560_base | keff | 5.45e-08 | 0.00545 | 0.000272, 0.000272, 0.000272, 0.000272, 0.000272 | N, N, N, N, N | 7, 7 |
| c560_base | keff_rod | 9.99e-08 | 0.00999 | 0.000166, 0.000166, 0.000166, 0.000166, 0.000166 | N, N, N, N, N | 0, 5 |
| c560_base | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c560_base | p_haling | 5.42e-07 | 0.00542 | 0.000104, 0.000104, 0.000104, 0.000104, 0.000104 | N, N, N, N, N | 0, None |
| c560_base | pbpr | 5.06e-06 | 0.0506 | 0.000318, 0.000318, not judged, 0.000318, not judged | N, N, N, N, N | 8, None |
| c560_base | rod_x | 1.44e-06 | 0.00144 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 4, 3 |
| c560_base | rpf_boc | 2.76e-06 | 0.0276 | 0.000613, 0.000613, 0.000613, 0.000613, 0.000613 | N, N, N, N, N | 5, None |
| c560_base | rpf_max | 9.91e-06 | 0.0991 | 0.000318, 0.000318, not judged, 0.000318, not judged | N, N, N, N, N | 8, None |
| c560_base | rpf_states | 9.91e-06 | 0.0991 | 0.00189, 0.00189, not judged, 0.00189, not judged | N, N, N, N, N | 8, 7 |
| c560_base | sdm | 3.8e-08 | 0.0038 | 6.34e-05, 6.34e-05, 6.34e-05, 6.34e-05, 6.34e-05 | N, N, N, N, N | 8, None |
| c560_base | shortfall | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_base | violations | 5.06e-06 | 0.0506 | 0.000318, 0.000318, 6.34e-05, 0.000318, 6.34e-05 | N, N, N, N, N | 8, None |
| c560_solve_core | flux_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_solve_core | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c560_solve_core | power_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_base | E_states | 3.04e-05 | 0.0304 | 0.00107, 0.00107, not judged, 0.00107, not judged | N, N, N, N, N | 6, 7 |
| c764_base | E_target | 2.01e-05 | 0.0201 | 0.000415, 0.000415, not judged, 0.000415, not judged | N, N, N, N, N | 6, None |
| c764_base | L_efpd | 0.000153 | 0.00153 | 0.000485, 0.000485, 0.000485, 0.000485, 0.000485 | N, N, N, N, N | 3, None |
| c764_base | R | 1.4e-08 | 0.0014 | 3.5e-05, 3.5e-05, 3.5e-05, 3.5e-05, 3.5e-05 | N, N, N, N, N | 5, None |
| c764_base | cost | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_base | cv | 6.4e-06 | 0.064 | 8.63e-05, 8.63e-05, not judged, 8.63e-05, not judged | N, N, N, N, N | 6, None |
| c764_base | k_stuck | 6.06e-08 | 0.00606 | 0.000303, 0.000303, 0.000303, 0.000303, 0.000303 | N, N, N, N, N | 8, None |
| c764_base | keff | 1.03e-07 | 0.0103 | 0.000515, 0.000515, 0.000515, 0.000515, 0.000515 | N, N, N, N, N | 6, 7 |
| c764_base | keff_rod | 1.03e-07 | 0.0103 | 0.000515, 0.000515, 0.000515, 0.000515, 0.000515 | N, N, N, N, N | 6, 7 |
| c764_base | n_fresh | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_base | n_lim | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | None, None |
| c764_base | p_haling | 6.3e-07 | 0.0063 | 0.000222, 0.000222, 0.000222, 0.000222, 0.000222 | N, N, N, N, N | 1, None |
| c764_base | pbpr | 6.24e-06 | 0.0624 | 0.000435, 0.000435, not judged, 0.000435, not judged | N, N, N, N, N | 6, None |
| c764_base | rod_x | 1.73e-06 | 0.00173 | not judged, not judged, not judged, not judged, not judged | N, N, N, N, N | 0, 4 |
| c764_base | rpf_boc | 5.73e-06 | 0.0573 | 0.00191, 0.00191, 0.00191, 0.00191, 0.00191 | N, N, N, N, N | 1, None |
| c764_base | rpf_max | 1.22e-05 | 0.122 | 0.000435, 0.000435, not judged, 0.000435, not judged | N, N, N, N, N | 6, None |
| c764_base | rpf_states | 1.58e-05 | 0.158 | 0.00374, 0.00374, not judged, 0.00374, not judged | N, N, N, N, N | 7, 3 |
| c764_base | sdm | 6.06e-08 | 0.00606 | 0.000101, 0.000101, 0.000101, 0.000101, 0.000101 | N, N, N, N, N | 8, None |
| c764_base | shortfall | 5e-05 | 0.0005 | 0.000106, 0.000106, 0.000106, 0.000106, 0.000106 | N, N, N, N, N | 10, None |
| c764_base | violations | 6.24e-06 | 0.0624 | 0.000435, 0.000435, 2.75e-05, 0.000435, 2.75e-05 | N, N, N, N, N | 6, None |
| c764_solve_core | flux_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_solve_core | keff | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| c764_solve_core | power_map | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| problem_BWR-cost | c | 7.82e-05 | 0.000782 | 0, 0, 0, 0, 0 | N, N, N, N, N | 12, None |
| problem_BWR-cost | cv | 2.84e-06 | 0.0284 | 0, 0, 0, 0, 0 | N, N, N, N, N | 16, None |
| problem_BWR-cost | s | 0 | 0 | 0, 0, 0, 0, 0 | N, N, N, N, N | 0, None |
| problem_BWR-margin | c | 7.82e-05 | 0.000782 | 0, 0, 0, 0, 0 | N, N, N, N, N | 12, None |
| problem_BWR-margin | cv | 2.84e-06 | 0.0284 | 0, 0, 0, 0, 0 | N, N, N, N, N | 16, None |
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
