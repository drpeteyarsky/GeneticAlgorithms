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
| 8 | 2026-12-09 | M2 (check-in 1) | F-0009: ties in the never-silent fresh step break as the snap (cheaper, then data-file order), exact equality | "2. This sounds reasonable to me, approved as recommended." | F-0009 option 1. |
| 9 | 2026-12-09 | M2 (check-in 1) | F-0014: allow a resume after the code changed; each run file records its code version | "3. Yes" | F-0014 option 3. |
| 10 | 2026-12-09 | M2 (check-in 1) | F-0015: summary reports the last command's wall time, labelled, plus total compute time | "4. Yes" | F-0015 option 2. |
| 11 | 2026-12-09 | M2 (check-in 1) | F-0003 (with F-0019, F-0026): drop one-value descriptors, allow one fresh type, refuse indistinguishable types | "Ah, so the recommendation for 1 is to drop descriptors that are irrelevant? I'm not sure this would be ideal if later on a new fuel type is introduced, if someone wanted to explore some multi-cycle optimizations in the future.  Rather than dropping descriptors can we clarify descriptors?  What are your top recommendations to address?" and "The CPGAs will use U and Gd genes, in my mind these U and Gd genes represented a kind of total U235 and total Gd in the assembly, which could correspond to different fuel types, there might be higher Gd loading in fewer rods that yields a similar Gd amount to an assembly with lower Gd loading but more Gd rods.  Perhaps we need an input when we call these libraries that calculates these U and Gd values as the assembly loading or a quantity that is representative of the load (like kg/m of height or something).  that way the snapping will be the assembly design that gives the closest masses.  If we implement something like this, we might need an input in the toy model or in the GA configuration files that list the assembly types and give the respective loadings." | Option 1 declined. Pending: card on loading genes (U-235 and Gd2O3 kg/m, library-wide scale, loadings from toybwr data with config override, presets keep the old gene). New scope: goes to the Team Lead. |
| 12 | 2026-12-09 | M2 (check-in 1) | F-0025: cap flags (topic (h)) | "5. Does this refer to situations where the because of the cycle length an assembly achieves a burnup longer than what is represented in the curves?  If so, can we just invoke the linear reactivity assumption to extrapolate?" | Explained (cap is cycle length, not bundle burnup). Pending: card on flags vs asking toybwr for LRM extrapolation. |
