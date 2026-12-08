# Sounding-board review of the M2 open decisions (2026-12-01)

## Opening takes
**Nova (Explorer)**
I agree with the team on F-0022 A, F-0023 B, F-0126 A and D6 A: sound housekeeping, nothing to widen.
F-0080 B is right, but the question is too narrow. Solves are 86-97% of the time, so the bigger gain may come from elsewhere: a cheap first pass (score early generations at a looser tolerance, re-score survivors at full accuracy), or running the batch across several threads, which changes no number. Either could beat a 1.3x solver change.
F-0021: treat B as an opportunity. If each loading converges on its own, finished rows drop out early, which may be faster; its number change is about the solver tolerance. If M3.3 forces a new major version anyway, put B in that same version so users absorb one break, not two.
F-0125: A is right, but B costs little: a pip-installable toybwr could become a public test problem for other GA groups or for teaching.
Question for Pete: do you picture toybwr ever used outside this project, and would that change how much you'd pay now for each design always getting the same numbers?
**Sherman (Skeptic)**
The weakest assumption is that a "final model" exists for the CPGA rerun. F-0021 C ("B later, only if V-14 shows...") and a possible class S solver both leave doors open to number-moving changes after M7, each another MAJOR version and another rerun.
F-0021: keep C, but V-14 must finish before M7 and test GA-shaped batches (75 diverse loadings including slow convergers), not just the regression batches. Pass: A stands. Fail: B goes in the same release. Nothing "later".
F-0080: B is right, but the 1.3x class S bar is measured on the 240 core, where the (Weak) estimates predict about 1.0x. In practice B means "no class S solver". Say so openly.
D6: A is fine, but put every class S change into one version, not three.
Agree as written: F-0022 A, F-0023 B, F-0125 A (the import-isolation test is the real boundary), F-0126 A.
Question for Pete: is your CPGA rerun budget one rerun on one final model, or will you rerun every time a MAJOR version moves the numbers?
**Penny (Pragmatist)**
Agree: F-0022 A (costs nothing), F-0023 B (cheapest honest signal), F-0125 A and F-0126 A (zero churn for the CPGA; the import-isolation test does the separating, not a second repo), F-0021 C, but V-14 can be tiny: score 50 designs alone and inside mixed batches and compare. An afternoon, not a milestone.
Change: F-0080 B: keep two bars, but 1.1x on a 0.19 s case is about 20 ms; require repeated timings with a stated spread. If F-0021 B is ever needed, ship it in the same major version as any class S solver change, so users pay the comparability cost once.
D6 A: one end-of-project PR is a single big lump drifting from main. Merge 1.0.0 (hardening plus split, numbers unchanged) as soon as it's ready; the CPGA sees nothing because the adapter keeps imports working. Then tag 2.0.0 and 3.0.0 as planned.
Question for Pete: who reviews the final pull request, and how many hours do they have for it?
**Lora (Advocate)**
The users are the GA developers: Pete, the CPGA thread, a future SSGA. They need numbers they trust and nothing that breaks running work.
Agree: F-0022 A, F-0126 A (no warning noise mid-study), F-0125 A (no one is asking to pip-install this), F-0080 B (a class S change forces reruns, so it should buy a clear speed-up).
Tighten: F-0023 B: keys only help if users see them; the GA quick-start should say "check n_solve_unconverged". F-0021 C: GA users care whether the cache or the ranking changes, so V-14 should also report rank-order flips between batches.
Change: D6 to a hybrid. Merge 1.0.0 early (no number change; clearer errors, diagnostics, the split). Hold 2.0.0 and 3.0.0 until M7. Under A the CPGA goes without the hardening it would benefit from and gains no comparability for the wait.
Question for Pete: besides you and the CPGA thread, who do you expect to run this model in the next year?
**Link (Connector)**
Most of these have known answers elsewhere, so borrow.
F-0080, agree with B. Compilers draw the same line: optimisations giving identical results are taken whenever they help; -ffast-math, which changes numbers, must earn its place. Class N is the first kind, class S the second.
F-0021, agree with C, but write B down now. SciPy's vectorised root finders (scipy.optimize.elementwise) stop each element on its own test with a per-row mask, a pattern to copy directly, so B is less risky than it sounds.
F-0023, agree with B. SciPy's OptimizeResult (success, status, nit) is the standard: report problems in returned data, don't raise.
F-0022, agree with A, with a caveat: scikit-learn went the other way and rejects 1D input with "reshape your data". You get one chance to choose cleanly.
F-0125, F-0126, D6: agree with A on all three; a separate package in the same repo with an import-isolation test is common practice, and splitting it out later is cheap.
The prior art that matters most is COCO/BBOB, the optimiser benchmarking suite: it stamps the suite version into every data file so results from different versions can't be mixed unnoticed.
Question for Pete: will every saved GA result carry the toybwr version string, so mixing model versions is caught automatically?
**Dexter (Domain Expert: reactor-physics code developer)**
I agree with the team on five of the seven: F-0022 A, F-0023 B, F-0125 A, F-0126 A and D6 A. Diagnostic result keys are what production core simulators do. A raised error kills a batch, and warnings get ignored.

F-0080: B is right, but a 1.1x bar sits close to the timing noise on a 0.19 s case. Require the median of repeated runs, at a fixed thread count. Also, single-precision products are not a free class N change. Float32 rounding error is about 1e-7, so a 1e-6 flux-change test becomes marginal and may stall or stop on noise. Assume it is class S until V-14 shows otherwise.

F-0021: I would change this one to B, done now. When a loading's numbers depend on its batch, that is a reproducibility defect, not a matter for the manual. The rod search and cycle-length interpolation amplify it. The reference GA's cache keeps the first score it gets, so results also depend on evaluation order. You already need a new MAJOR version and baseline for the hot blade worth. Putting per-row convergence into that same version means one break in comparability instead of two. Masking rows that have converged may also make it faster.

Question for Pete: would you accept one combined class S version that carries both the hot-worth change and per-row convergence, so the CPGA reruns against a single new baseline?
**Tessa (Tester)**
Agree: F-0022 A, F-0023 B, F-0125 A, F-0126 A, D6 A; each is testable and none changes a number.
F-0080 B only if timing backs it: a 1.1x bar means something only if run-to-run noise on the 240 case is well under 10%, and nobody has measured that yet.
F-0021: change when C happens. Run V-14 now. If B is needed, it goes in the same major version as a class S solver change.
Test 1 (batch dependence): 20 fixed loadings scored alone (P=1) and inside 10 random 75-loading batches on all three cores; record largest change in k-eff, cycle length and objective, and any rank flips. All under 1e-5 and 0.1 EFPD with no flips: C holds. Any flip or exceedance: do B now. About 1-2 hours.
Test 2 (timing noise): time the headline case 20 times; coefficient of variation above ~4% means the 1.1x bar needs repeated, paired timings. About 20 minutes.
Question for Pete: what difference in cycle length or rank order would make you willing to break comparability for batch independence?

## Facilitation
Consensus: F-0022 A, F-0023 B (+quick-start tells users to check keys), F-0125 A, F-0126 A all seven. F-0080 B all seven with conditions (repeated/median timings with spread; B effectively rules out class S solver on 240 core, say so; float32 treated as class S until shown otherwise; bigger gains may come from threads or two-pass tolerance). F-0021: run V-14 soon on GA-shaped batches incl. rank flips (Sherman, Penny, Lora, Tessa); if B adopted put it in the same MAJOR version as other number-moving changes (Nova, Sherman, Penny, Dexter, Tessa). D6: five back A; Penny and Lora want 1.0.0 merged early; Sherman wants all class S changes in one version.
Key disagreement F-0021: Dexter (B now, inside hot-worth version; batch dependence is a defect whatever its size) vs Tessa (measure first, B only on rank flip or limit exceedance). Values/priorities plus a factual part (rod-search amplification; whether masking is faster).

**Dexter (Domain Expert), answering Bridget:** No. If differences stay below 1e-6 in k-eff and 0.01 EFPD on all three cores, with no rank flips, then the cache's order dependence is no bigger than the solver tolerance. That isn't worth a break in comparability. Tessa has persuaded me: run V-14 now, and do B only if it fails or if a class S version is coming anyway. Two conditions: (1) the 20 loadings should deliberately include the slowest-converging designs (highest dominance ratio); random loadings would make the test too easy to pass. (2) Test 1 should become a standing regression check rerun with every solver change, because Chebyshev or single precision changes how each row converges, and that is where batch coupling would grow.
**Tessa (Tester), answering Bridget:** Dexter has persuaded me on the timing. 2.0.0 is the version that breaks comparability for certain, so B belongs there, not in a later solver version. His point about evaluation order also makes this a reproducibility defect, not something to document. If B is no slower, nothing would stop me putting it in 2.0.0. Two conditions remain: B must cost no more than about 5% on the 240-bundle headline case, measured with paired timings; and it must not hold up the hot-worth release. Test 1 still runs on 1.x, but its job changes: it becomes the "before" measurement for 2.0.0, not the gate on doing B.
**Dexter (Domain Expert), clarifying:** Yes, 2.0.0 counts: it breaks comparability anyway, so B should go into it. I accept both of Tessa's conditions: B may cost at most about 5% on the 240-bundle case, measured with paired timings, and it must not delay 2.0.0. If either fails, ship 2.0.0 without B and keep C, with V-14 run on the slowest-converging loadings.
