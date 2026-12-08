---
id: PLAN-CI-001
type: plan
author_role: liaison
milestone: M2
version: 1
status: in-review
owner: team
inputs: [D-0006]
visible_to: [team-lead, liaison]
---
# Check-in plan (agreed with the Team Lead from D-0006 note 4; awaiting Pete's approval at the M2 gate)
| # | When | What Pete sees | What he is asked | If no answer |
|---|---|---|---|---|
| CI-1 | End of M3.1 and M3.2 | Short note: v0 baseline captured; verification spike results (coarse-mesh error, largest dominance ratio vs bound, batch-dependence size) | Nothing unless a physics error or bound violation (escalated at once) | Work continues |
| Gate M3 | End of M3.3 and M3.4 | Speed-up table, selected method and class, class S limits, build proposal | Approve M4 build | M4 waits |
| CI-2 | M4.5, before hot-worth version 2.0.0 merges on the team branch | One-page before/after summary (CALC-009) | Any objection | Proceeds; CPGA thread told first |
| CI-3 | M4.6, only if solver change is class S (3.0.0) | One-page before/after summary (CALC-010) with speed-up | Any objection | Proceeds |
| CI-4 | Early M4.7/M4.8 | One-page manual sample in Pete's voice | Voice and detail right? | Writer continues in that style |
| Gate M7 | End | Release package | Sign-off | — |
Extra check-in triggers: any physics error, any change to agreed behaviour, schedule slip.
