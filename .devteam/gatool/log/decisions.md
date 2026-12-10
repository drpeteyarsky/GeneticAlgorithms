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
| 13 | 2026-12-09 | M2 (check-in 1) | F-0003 (with F-0019, F-0026), rephrased after Pete's question: CP fresh genes become assembly U-235 and Gd2O3 loadings (kg/m), library-wide scale, loadings from toybwr data with GA-config override, one-type problems keep their genes, identical loadings warn; cpga/specpga presets keep the old gene | "OK, let's do Option A - sounds like we need to send a minor feature request update to the dev-team for the toy bwr model - can you administer that in a separate thread?" (card closed on "Yes, as recommended") | New scope. toybwr 2.2.0 (thread "Add assembly loadings to toy BWR fuel types") adds u235_kg_per_m and gd2o3_kg_per_m to every fuel_types record and ToyBWR.fuel_loadings(types=None); A and B get a Gd2O3 wt%. GA tool re-plans M4.2 on loading genes. |
| 14 | 2026-12-09 | M2 (check-in 1) | F-0025: flag cycles at the depletion-window cap, or also ask toybwr for linear-reactivity extrapolation | "OK, for 5 let's get an implementation where if the reactor remains supercritical at the end of the depletion steps, a linear extrapolation is used to estimate the cycle energy so that we have differentiation in the fitness evaluation without performing exhaustive depletion calculations for candidates or individuals that we know are far from the desired cycle energy.  Sounds like another feature for the toy bwr model." (card closed on "Flag, and ask for extrapolation") | toybwr 2.2.0 adds linear extrapolation of cycle energy past the window (same toybwr thread). GA tool uses it and flags extrapolated cycle lengths (asked toybwr for a per-loading flag). |
| 15 | 2026-12-09 | M2 gate (check-in 1 part 2) | Confirm the spec revision 3 changes (delta v4 with check-in 1 answers; config loading overrides the data file with a warning; old gene only without a selection, E17; extrapolation with no upper limit) and the new AC-4 wording | Chose "Confirm as written" | Delta confirmed; brief version 2 with the amended AC-4 (F-0051); F-0055/F-0073 resolved as override-with-warning; E17 confirmed. |
| 16 | 2026-12-09 | M2 gate (check-in 1 part 2) | How should SPECPGA be verified now that toybwr 2.2.0 changes its runs? (F-0053) | Chose "Statistical match on 2.2.0 only" | Option 2: no exact SPECPGA check; SPECPGA verified by the AC-3 statistical match on 2.2.0; a failed match is reported as toybwr's change. No AC-3 clause added. Recommended option 1 was not chosen. |
| 17 | 2026-12-09 | M2 gate (check-in 1 part 2) | Which CP fresh-fuel gene should be the default? (F-0050 with F-0064; options A even first draw, B old gene unless selection, C as is, add-on 560/764 old-gene runs) | "I think in generation 0, the individuals should get random loadings from the available assembly pool, but the solution should be accelerated by using the checkerboard and periphery rules and loading still random assemblies there but giving them a batch average burnup.  In the intermediate region, the individuals can get random batch assignments and assemblies.  I think that would be the fairest way to start things off, and then the gen 0 individuals get the U/Gd genes from the random loads. Or did I misunderstand some part of the question/process?" | Read as option A (Liaison explained: even draw of fresh types from the allowed pool with genes set from the drawn type; heuristics already apply in generation 0; burnups come from depleting the common reference state to equilibrium, not assigned). M3.5b passed (t +0.40), so no fallback to B. No add-on runs. Card closed on A. |
| 18 | 2026-12-09 | M3 gate (go-ahead) | The prototypes are done. May we go ahead with the full build? | Chose "Go ahead" | Full build authorised: M4.2b (loading gene, even draw, override warning), M4.3b (extrapolation flags), then the M4.4 freeze and check-in 2. |
| 19 | 2026-12-09 | M4 (check-in 2) | The numbers are frozen (88d908d; M4.5 commit 73bf5bc). Start the long runs (all 12 combinations, three cores, about 10 hours)? (SPECPGA passed; W1 for specpga dropped as the team's reading of #16, Pete invited to object) | Chose "Go ahead" | M4.5b starts in the cloud on the M4.5 commit 73bf5bc in a detached worktree. F-0097 moot (AC-3 met for all five presets). |
| 20 | 2026-12-10 | M4 (check-in 3) | How should we record the 560 and 764 cores failing your Section 9.2 check? (A record as is, recommended; B rerun with more equilibrium cycles; C read the check differently) | Chose "A: Record it as it is" | S§9.2 recorded as not met on 560 and 764 with the numbers and reasons; settling reported as a measurement; no more runs. F-0155 to F-0158 answered. Next: M5 verification and the report. |

## Liaison log 2026-12-10 (D-0015)
- M5->M6 gate passed (D-0015): P-9 passes at 5255b47 and b0a6184; F-0243, F-0244, F-0246 closed.
- M6.3 accepted: REV-M6-docs v5 verdict "pass"; F-0241, F-0242, F-0249 closed. F-0249 (polish) was folded into the group K Writer loop with F-0224; QA confirmed it.
- Voice check (AC-7): one miss (F-0224, rule 25 spacing in the user guide), fixed and closed by the Liaison. Fifth docs commit b0a6184.
- Walk-through package sent to Pete: /mnt/project-files/gatool/walkthrough/.

### Decisions 21-26 (2026-12-10 21:17Z, M6 walk-through)
Question (card): "Confirm the final GA tool docs and spec revision 3 placements?" Options: "Confirm all; write CPGA revision" (recommended) / "Confirm all; leave revision wording" / "I have changes".
Pete's answer (verbatim card tap): Chose "Confirm all; write CPGA revision".
- 21: Report v5 confirmed.
- 22: User guide v8 confirmed (Pete tries it himself at M7).
- 23: Programmer's manual v10 with Appendices A to K confirmed; Appendix A (2 modules) and Appendix J (3 ssga modules) meet "one source-listing appendix per module" (risk 17 closed).
- 24: Glossary v7 confirmed.
- 25: Spec revision 3's 15 placements keep what Pete confirmed.
- 26: F-0209: yes. Spec Table 8 and Section 10.2 say "CPGA revision 3" and "CPGA revisions 1 and 2" (wording only). Routed to the Team Lead (delta v12, third spec commit, user guide Section 6.7 row) before M7.

## Liaison log 2026-12-10 (D-0016): M6->M7 gate passed
- Third spec commit 50d228f: `git diff 1673cee` shows exactly decision 26's two replacements (Table 8 cp.mutation row; Section 10.2 sentence after Table 19).
- F-0209 closed by the Writer; F-0252 deferred. Technical v13 Section 3.8 / row 1f: "`1.0.0.dev0` in the first release (73bf5bc); `1.0.0` with the first product-code change after it (F-0252)". Manual v11 Section 3: "`__version__` (`"1.0.0.dev0"` in this release; `1.0.0` comes with the first product-code change after it (F-0252))".
- R1 P-9 at 50d228f + docs: failures 0, not checked 0, exit 0; make_listings --check exit 0.
- Product code equals 73bf5bc; tests and benchmarks equal db54290. No finding open (deferred: F-0152, F-0198, F-0252). AC-7 read of the changed lines: clean.

### Record-edit approval (not a numbered decision)
(Pete, 2026-12-10 21:58Z, card: "May I make the routine record edits the team's automatic check blocked?" chose "Yes, make the edits". Liaison applied D-0017 triage frontmatter to F-0255..F-0258 and added release-manager to visible_to of 8 reviews.)

### Decision 27 (2026-12-10 22:20Z, M7 sign-off)
Question (card): "Sign off the gatool release (PR 18)?" Options: "Sign off as is" / "I'll try the user guide first" (recommended) / "Set version 1.0.0 first".
Pete's answer (verbatim card tap): Chose "Sign off as is".
Result: release accepted with __version__ "1.0.0.dev0" and known gaps F-0152, F-0198, F-0252, F-0257, F-0258 deferred to the first product-code change; Pete chose not to run his own guide trial before signing. PR 18 marked ready for review for Pete to merge. Workspace kept in the repository at .devteam/gatool/ on branch claude/project-thread-7dl3lh (merges to main with PR 18).

### Decision 28 (2026-12-10 22:22Z, after sign-off)
Pete (via the coordinator, verbatim): "yes, let's push the tag 1.0.0 for gatool"
Result: `__version__` set to "1.0.0" (F-0252 closed) in a small follow-up PR; Pete creates the 1.0.0 tag and GitHub release himself (tag pushes are refused from sessions).
