---
id: QUEUE
type: queue
author_role: liaison
version: 2   # v2: Team Lead D-0054 added three MC-02 deferrals
status: active
visible_to: [team-lead, liaison]
---
# Maintenance queue (bwr-toy-model)

| Item | Source | Size | Status | Note |
|---|---|---|---|---|
| F-0636 GA-side test of T-26 (`python -m ssga.bwr_toy --fresh-types ALL` gives the hint and exits 2) | MC-01, D-0047 triage | S | queued | Checked by hand at 2.1.0 (MC-7i). Adding it changes the published `tests/` count, so it waits for the next cycle. |
| F-0820 `docs/bwr-toy/manual/variants*.json` hold pre-2.0.0 values (560 and 764 reference `L_efpd` 880.43, the 2.1.0 cap) | MC-02, D-0054 triage | S | queued | Regenerate with `make_variants.py characterize` (about 20 minutes, GA code; Engineer) at the next cycle that touches the manual. Not a 2.2.0 regression: the values have been pre-2.0.0 since 2.0.0, and no doc quotes a number from these files. Every field moves, so QA spot-checks the new files against the model. |
| F-0821 (merged into F-0672, with F-0464) presentation slide 12 and narration say "at least 880 EFPD" | MC-02, D-0054 triage | M | queued | Next presentation rebuild (slides, narration, video). Stop-gap done: the presentation README gives the 2.2.0 values and the accuracy caveat (T-MC02-6). |
| F-0866 CALC-021 cell 28: unused second objective in the B-8.6 item-4 loop | MC-02, D-0054 (split from F-0813) | S | queued | Do at the next CALC-021 rerun for any other reason; outputs do not change. F-0813's Markdown clarification ships in 2.2.0. |
| F-0840 `fuel_loadings("all")` hint, plus a letter-case "did you mean" hint | MC-02, D-0055 triage | S | queued | Next cycle that changes code; test rows in `test_loadings.py`; remove the guide 7.4 stop-gap then. |
| F-0868 lock-message "MAJOR" wording | MC-02, D-0055 triage | S | queued | Same cycle as F-0840 and F-0636; update the guide's quote and remove the stop-gap sentence. |
| F-0882 guide section 10 step 2 quotes full-precision 560 reference numbers whose last digits depend on BLAS thread count (~2e-12 EFPD) | MC-02, T-MC02-4c | S | queued | Polish (B2: polish goes to the backlog/queue); Liaison queued it to avoid another docs commit at D2. Round the quote or add a thread note. |
| F-0884 three wordings for "no source" in the manual table; guide section 11 and Appendix F name only one | MC-02, T-MC02-7b | S | queued | Polish; same next docs pass. |
| F-0885 guide quotes the changed-data lock message without the baseline name `_2.2.0` | MC-02, T-MC02-7b | S | queued | Polish; fix together with F-0868 (lock-message wording). |
| F-0861 LOADINGS 3.6 readers table lacks `tests/test_toybwr_suite.py` | MC-02, D-0056 triage | S | queued | Workspace spec text only; Architect fixes, Engineer confirms; next cycle that touches the LOADINGS note. |
