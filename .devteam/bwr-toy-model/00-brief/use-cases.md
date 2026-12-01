---
id: UC-001
type: use-cases
author_role: liaison
milestone: M1
version: 1
status: in-review
owner: customer
inputs: [BRIEF-001]
visible_to: [team-lead, liaison, architect, beta-tester]
---
# Use cases

## UC-001: Score a population of loadings inside a GA
- User: a GA developer.
- Goal: evaluate many candidate core loadings at once and get cycle length, thermal limit ratio, shutdown margin and cost for each.
- Starting conditions: the repository is installed; the developer has loadings either as fuel type plus exposure per position, or as random keys.
- Good outcome: one call returns arrays with one entry per loading, with documented meaning and units.
- Likely mistakes / edge cases: wrong array shape; exposures in the wrong units; passing one loading instead of a batch; forgetting to mark fresh bundles so cost is zero.

## UC-002: Evaluate the reference loading from the command line
- User: a GA developer or Pete.
- Goal: check the model runs and see the numbers for the standard starting loading.
- Starting conditions: a terminal in the repository.
- Good outcome: a short table of results, matching the numbers in the docs.
- Likely mistakes / edge cases: running from the wrong folder; missing dependencies.

## UC-003: Switch to the 560 or 764 bundle core
- User: a GA developer.
- Goal: run the same evaluation on a larger core.
- Starting conditions: as UC-001.
- Good outcome: the model loads the other data file and evaluates loadings sized for that core.
- Likely mistakes / edge cases: reusing loadings sized for the 240 core.

## UC-004: Confirm the model is healthy before a comparison
- User: a GA developer or Pete.
- Goal: confirm the model on this machine gives the verified answers and record its version.
- Starting conditions: a fresh checkout.
- Good outcome: the test suite passes in a few minutes and the version identifier is known.
- Likely mistakes / edge cases: a modified data file; different numpy version.

## UC-005: Inspect one design in detail
- User: Pete or a GA developer studying a result.
- Goal: look at the power shapes, rod pattern, exposures and k-eff through the cycle for one loading.
- Starting conditions: a loading from a GA run.
- Good outcome: the detailed results are available and documented.
- Likely mistakes / edge cases: misreading which states count toward the limits.

## UC-006: Find out where a model input comes from
- User: Pete.
- Goal: cite the source for the diffusion parameters, blade worth and k-inf curves.
- Starting conditions: the manual.
- Good outcome: each input has a reference or a plain statement that it is assumed, with reasons.
