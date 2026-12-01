# M3 gate briefing: toy BWR model hardening

Prepared 2026-12-01 for Pete. Source: D-0014 notes section 1.

## What the prototype tested, and the results

| Question | Result | Notebook and check |
|---|---|---|
| Can the regression lock tell a real change from noise? | Yes. Bit-identical reruns, and a lock tolerance per output at or below the agreed ceilings. | CALC-003; QA rerun clean (M3.1) |
| Is the diffusion solve right, even on the hardest loadings we could find? | Yes, with one exception. k-eff is always within 1.1e-7. The flux misses its 1e-4 check on one solve of 4,482, by 0.8%. Your decision #14 keeps today's numbers and documents that miss. | CALC-006 v2; QA rerun (M3.2) |
| Does a loading's result depend on its batch? | Slightly, on power shapes: up to 3.1e-3 against the 1e-4 limit on the 764 core. No GA ranking changed in any whole batch of 75 we tested (10 per core, 3 orders each). Per-loading convergence removes it, down to round-off. | CALC-012 v3; QA reruns (M3.2, M3.6) |
| Can the model be split into its own package without changing a number? | Yes. Every baseline is bit-identical, and every caller and both command lines behave the same. | M3.5 split prototype; QA review |
| How strictly can a faster solver be judged? | Class S limits are confirmed on the adversarial set. The rod search can amplify sub-pcm changes. No candidate changed a rod step, so your Decision 3 was not needed. | CALC-008 v2.1; QA rerun (M3.4) |
| **Is there a faster solve method?** | **No admissible one.** C1 and C1b repeat today's flux miss, so they fail your outright rule (#14). C1a and C1a+C1b make batch dependence far worse. C4 passes every check but runs at about 0.15 times today's speed (M = 0.15 [0.11, 0.20]; QA repeat 0.151), far below the 1.3x bar. **Today's solver stays.** | CALC-007 v5; QA-RERUN-CALC-007 (M3.3) |
| **Does per-loading convergence pay its way?** | **Yes.** On the headline GA case (240 core, 75 loadings) it costs 3.8% (c = 1.038 [0.998, 1.078]; QA repeat 1.035), within your 5%. It saves 5% and 9% on the 560 and 764 cores at 75 loadings. It costs 15 to 18% when loadings are scored one at a time (information; no limit applies). Its flux result equals today's (#15); it passes class S and makes batch effects round-off. | CALC-007 v5 M3.6; CALC-012 v3 (M3.6) |

**One caveat on the 3.8%.** A small timing offset tied to folder names cannot be fully excluded; our bound is ±5.5%. The judged rule reads the measured value. QA's repeat gave the same answer, and the product re-time at M4.11 checks it again in a different folder layout.

## What it means for you

- GA users keep today's solver and today's numbers, except for the two changes you approved: the hot blade worth (0.22) and per-loading convergence.
- With per-loading convergence, a loading scores the same whether it is evaluated alone or in a batch. That serves any optimizer (decision #12 (3)).
- A GA run with 75 loadings costs about 4% more on the 240 core and a little less on the larger cores. One-at-a-time scoring, as an annealer would do it, costs about 15 to 18% more.
- There is one final model version, and one pull request.

## Proposed build plan (milestones.md v5, section 3a)

1. Regression lock in the repository (M4.1).
2. Package split (M4.10).
3. Then, alongside each other: verification (M4.2), clear errors within 10% (M4.3), version stamp and seam (M4.4, internal 1.0.0), and the docs (M4.7, M4.8).
4. Hot worth (M4.5, 2.0.0-dev.1).
5. Per-loading convergence (M4.11, 2.0.0-dev.2).
6. The final version 2.0.0 (M4.12), with one check-in with you.
7. Integration (M4.9).
8. Then independent checks (M5), appendices (M6) and your sign-off with the single pull request (M7).

The solver step (M4.6) is skipped. Prototypes carry over where accepted. The Planner is writing the M4 tasks now (tasks v6), with the critical path in hours against the 2 December target.

**Main risks:**
- schedule (R12): if per-loading convergence would delay the final version, it is dropped and the batch effect is documented;
- the package split breaking a caller (R8): tested by M3.5 and again in M4.9;
- the 10% hardening budget (R5): measured in M4.3.

## Proposed changes to anything you approved

None to your requirements. Two records follow from your answers:
- the behaviour spec draft v5 records decisions #14 and #15 (V-13 as an outright gate for new methods; per-loading convergence on its own rule);
- the manual documents the one flux miss and the solver timings (AC-14).

Your Decision 2 (batch dependence) is no longer needed: per-loading convergence passes its rule. Decision 3 and the P = 1 question (F-0135) did not change any result.

## Team health so far

- M3 took longer than planned. The timing protocol needed four rounds:
  - calibration;
  - a between-process offset;
  - a folder-path offset;
  - an engine overhead in the test builds, which was found and fixed before any judged timing.
- Each round was caught by our own checks, and each fix was confirmed by its finder and by QA reruns.
- Every number in this briefing comes from a notebook that QA reran with identical results.
- Process changes are in place:
  - a standing pre-check before any judged timing;
  - decision rules fixed with their exact statistic before data;
  - card text put directly into task text.
- No open finding blocks M4.

## My recommendation

**Proceed.** Build v0's solver with per-loading convergence and the hot worth change, as one final version. The decision needed: authorise the full build.

## The gate card (exact text; all lines within the byte limits)

- **Question:** "Authorise the full build of the hardened toy model as proposed?"
- **A. "Proceed as proposed (recommended)":** "Keep today's solver; add per-loading convergence (3.8% cost on GA batches, removes the batch effect); hot worth 0.22; one final version, one PR."
- **B. "Proceed without per-loading conv.":** "Same build without per-loading convergence: one-at-a-time scoring stays 15-18% faster, and the batch effect is documented in the manual instead."
- **C. "Hold the build":** "Nothing in the repository changes. The team stops after the prototypes and waits for your instructions."
- **Reason:** "It meets every limit you set. No faster solver passes your flux rule, and per-loading convergence passes its 5% test while removing the batch effect."

Option B is there because one-at-a-time scoring is the use you anticipated in decision #12 (3), and per-loading convergence costs it 15 to 18%. Your 5% rule covers only the GA headline case. Under B, the batch effect is documented in the manual (decision #13's option C path, F-0144).

