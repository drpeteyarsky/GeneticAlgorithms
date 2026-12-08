---
id: DECISIONS
type: decision-log
author_role: liaison
milestone: M1
version: 1
status: approved
owner: customer
inputs: []
visible_to: [team-lead, liaison, release-manager]
---
# Decision log
| # | Date | Milestone | Question as put | Customer's answer (verbatim) | Resulting change |
|---|---|---|---|---|---|
| 1 | 2026-12-08 | M1 | (Pete's own request, before the spec) | "Once the spec is complete, let's run this through quick-dev and then the lean/fast-track dev-team." | The project starts from the quick-dev bundle; Pete asked for the lean team and the fast track. |
| 2 | 2026-12-08 | M1 | Spec revision 1 questions and changes | Pete's changes (verbatim in docs/gatool/spec.md Section 12 and the status line): 560/764 cores in scope; AF on selectable quantities with weights; reference weights configurable; SS split of figures configurable; SPE slice order configurable; SS top-N configurable; generalize fuel types; heuristics toggle-able, on by default; SPE+reference future work; keep both elites; worst-state option off by default; "statistical match is enough to start"; "All new combinations that are consistent and viable should be included and tested." | Spec revision 2 (docs/gatool/spec.md). |
| 3 | 2026-12-08 | M1 | Seeds on the larger cores | "Let's do 10 seeds everywhere, but make it configurable, just 10 by default." | 10 seeds for every combination on every core; run.seeds defaults to 10 seeds. |
| 4 | 2026-12-08 | M1 | Frozen shuffle when the fresh slice goes first | "Question 2: shared is the way to go" | spe.frozen_move = shared. Spec revision 2 approved. |
| 5 | 2026-12-08 | M1 | Where should long runs go? | Chose "In the cloud now" | Long runs run in the cloud session right away. |
| 6 | 2026-12-08 | M1 | (Pete, via the fuel-library thread) | "These types should be available for selection, but for any problem, the user should be able to specify what types are available for consideration on a problem specific basis" | The GA tool takes a per-problem list of available fresh fuel types (toybwr 2.1.0 fresh_types). |
| 7 | 2026-12-08 | M1 | Approve the dev-team brief, the lean team (no Researcher, Planner or Beta Tester) and the fast track, with my readings of the brief's 4 open questions and option 2 of F-0001 (cross-version preset check after a one-seed identity check) | Chose "Approve as proposed" | Brief BRIEF-001 approved; lean team and fast track on; open questions 1-4 settled as read in the brief; F-0001 resolved by option 2. |
