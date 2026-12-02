---
id: RES-LIT-002
type: literature-review
author_role: researcher
milestone: M3
version: 4.4
status: draft
owner: team
inputs: [BRIEF-001 (v3), RES-LIT-001 (v3), RES-BEN-001, CALC-001, CALC-002, D-0004, D-0005, QA-CIT-002, F-0001, F-0004, F-0005, F-0006, F-0007, F-0008, F-0009, F-0010, F-0011, F-0012, F-0050, F-0051, F-0052, F-0053, F-0054, CALC-005, F-0100, F-0101, F-0102, QA-RERUN-CALC-005, F-0145, RES-PROV-SRC-001, F-0262, F-0268, F-0269, F-0270, QA-CIT-004, F-0276, F-0277, F-0313, D-0025]
visible_to: [team-lead, liaison, architect, researcher, writer, test-engineer, qa-reviewer]
---

# Literature addendum 01: solve method, hot blade worth, CPR-equivalent bundle power

## Change note (version 4.4, minor, dispatch D-0025, 2026-12-02)

For F-0313 I checked this addendum for any statement of the model's gadolinium burnout exposure (`E_bo`) as "about 10 to 15 GWd/t". It has none; the addendum does not cover the gadolinia break point. No text, value, grade or rank here changed. The fix is in RES-LIT-001 version 3.2 (secs. 5 and 9) and RES-PROV-SRC-001 version 1.1 (row 10): they now state the data values, 12.0 GWd/t (type A) and 9.0 GWd/t (type B), as assumed, inside the published range of a peak below about 20 GWd/MTU (R11, R13).

## Change note (version 4.3, minor, dispatch D-0019, 2026-12-02)

I answered F-0276 item 2 (the Writer's): is GE-14 with vanished rods at 45% void 0.216 or 0.217? I recomputed it from R9's six-figure Serpent eigenvalues (Tables 22 to 25, pp. 34, 37, 41 and 45, re-read on 2026-12-02 through a text-extraction fetch), not from the four-decimal worths. No proposed value, range, median, grade or rank changed.

| Item | Where | Change |
|---|---|---|
| F-0276 item 2 | Sec. 2.2 table and a note below it; Appendix B (new eigenvalue block and its output) | From the eigenvalues, GE-14 with vanished rods has worth 0.966607 - 0.751855 = 0.214752 at 40% void and 0.942449 - 0.713857 = 0.228592 at 80% void, so **w45 = 0.21648** (five decimals; 0.216482). That is below 0.2165, so **0.216 stands**. The four-decimal inputs (0.2148 / 0.2286) give 0.216525, which would round to 0.217: rounding the worths to four decimals first is what moved it across the tie. The other three R9 lattices from the eigenvalues: Peach Bottom Type 6 0.27297, GE-9 0.27667, GE-14 0.18797 (0.273, 0.277 and 0.188, as before). The range stays 0.188 to 0.277 and the median stays 0.2239 (it depends only on the two R8 lattices). |
| F-0276 item 2 (precision) | Sec. 2.2, note below the table | R9 sec. 4.1.1 (p. 33) gives the Serpent eigenvalue uncertainty as about 1 pcm or less. My estimate, treating the four eigenvalues as independent at 1 pcm each, is a standard deviation of about 0.000013 on w45. 0.21648 is 0.000018 below the tie, so the third decimal (0.216) is what the published eigenvalues support, but not by a wide statistical margin. This is my interpretation; it changes no stated value. |

## Change note (version 4.2, minor, dispatch D-0018, 2026-12-01)

I fixed my items in F-0269 (mine), F-0270 (QA-CIT-004) and F-0268 (the Writer's). No proposed value, no headline result, no grade of an existing claim and no shortlist rank changed. The proposed hot worth stays 0.22 (range 0.19 to 0.28), and the CPR-equivalent bundle power stays about 8.5 MWt (range 7.4 to 9.8).

| Item | Where | Change |
|---|---|---|
| F-0269 item 1 | Sec. 2.2 table and spread line; Appendix B (script and output) | The R9 worths are now entered at four decimals, taken from R9's six-figure Serpent eigenvalues (Tables 22 to 25; I re-read the tables on 2026-12-01): 40% / 80% void are 0.2661 / 0.3213 (Peach Bottom Type 6), 0.2725 / 0.3062 (GE-9), 0.1864 / 0.1990 (GE-14) and 0.2148 / 0.2286 (GE-14 with vanished rods). At 45% void two values change at the third decimal: GE-9 0.276 to 0.277 and GE-14 with vanished rods 0.217 to 0.216. The six-lattice range is now 0.188 to 0.277. The median (0.2239) is unchanged; the mean moves from 0.2335 to 0.2337 (0.234 at three figures, unchanged). Every value and range at two figures is unchanged. |
| F-0269 item 1 (CALC-005) | Appendix B, introduction | CALC-005 Part B keeps its three-decimal R9 inputs until the M5 calculation rerun. The median it reports (0.2239) is the same either way. I say this next to the script, and I added a backlog line for the Test Engineer (T-M5) to F-0269. |
| F-0268 | Sec. 3, below the result; Appendix B, introduction | New sentence: 7.42 to 9.84 MWt is the span of P_lim over all three MFLCPR values (6.9 / 0.93 and 8.6 / 0.874), not the range at MFLCPR 0.90, which is 7.67 to 9.56 MWt. The allowance span 1.59 to 2.04 is of the same kind. This is the "CALC-005 entry" the dispatch names: this addendum has no section headed CALC-005, so I put the line where CALC-005 Part B reproduces my numbers (sec. 3 and Appendix B). |
| F-0270 item 1 | New sec. 3.1; sec. 6 (R47, R48 access notes) | The 1.0% cold shutdown margin is now sourced: R47 Table 5.1 (p. 64; the caption printed above the table misreads "Table 6.1") and R48 sec. 2.2 (text, not Table 2-2, whose row is redacted). Verdict Supports (as a vendor design limit, not a technical-specification limit); grade Moderate (one vendor family). |
| F-0270 item 5 | Sec. 6 (R50) | Locator is now pp. 51 to 53, with a note on where the summation sentence falls in the two copies; cover date January 1993 added. |
| F-0270 item 8 | Sec. 3 ("What the sources say" and the back-calculation) | I now say what R48 contributes: its 10% MCPR design margin corresponds to an MFLCPR of about 1 / 1.1 = 0.91, so it supports the middle value 0.90. The record shows 0.90 was chosen as the midpoint of 0.874 and 0.93 (0.902); R48 is consistent with it but was not its stated basis. |
| F-0270 item 7 | Sec. 6 heading note | Sec. 6 now says that it holds R35 to R50, and that R50 was added in version 4.1 after it was first cited in RES-PROV-SRC-001. |
| Companion file | Introduction | RES-LIT-001 is now version 3.1 (F-0269 item 2 and F-0270 items 2, 3 and 6). |

Not changed here: RES-PROV-SRC-001 (the provenance source entries) also carries several of these items (rows 4, 5, 9, 12, 13 and the R50 entry). It was not among my outputs for D-0018, so I raised F-0277 for the Team Lead. The Writer can take each fix from this file and RES-LIT-001 v3.1.

## Change note (version 4.1, minor, dispatch D-0017, 2026-12-01)

F-0262 item 2: I added R50 (DOE-HDBK-1019/2-93) to the reference list in section 6, so that the provenance table and the manual's reference list can point to it. I first cited it in the source check for the provenance table (RES-PROV-SRC-001 section 4), as context for row 7 (blade worth linear in insertion). It is not a source for any value in this addendum. No text, number, grade or rank in sections 0 to 5 or in the appendices changed.

| Item | Where | Change |
|---|---|---|
| F-0262 item 2 | Sec. 6 | New entry R50, with its access note and its use (context only). |

## Change note (version 4, dispatch D-0009, 2026-12-01)

I fixed the reopened F-0101 (items 1 to 3 of the Test Engineer's confirmation attempt) and F-0145 (from QA-RERUN-CALC-005) together, because they concern the same sentences. No proposed value, no headline result, no shortlist rank and no number already in the addendum changed. The new numbers all come from the two recorded CALC-005 runs (v1 and v2, 2026-12-01) and from QA's rerun in window WT-1: 19 and 11 of 24 timing ratios within a factor 1.3; the warm-start time at n = 196 of 1.06 (CALC-005 v2) and 1.02 (WT-1) times the flat-start time; the largest change of one ratio between the two CALC-005 runs, a factor 3.1 (Wielandt / Rayleigh-quotient at n = 196: 3.9 and 12.0). The step ratios 121 / 95 and 30 / 23 restate iteration counts already in the section 1.3 tables.

| Item | Where | Change |
|---|---|---|
| F-0101 item 1 | Sec. 1.3 (introduction); Sec. 1.4 (introduction); Sec. 1.5 (introduction) | "good to about +/- 40%" is gone. The time-based factors are now described as single-run ratios that can move by a factor of 2 to 3 between quiet runs on one machine, so only their direction is evidence, and only where the factor is large. |
| F-0101 item 2 | Sec. 1.3, the "Added in version 3" sentence | It now reports both CALC-005 runs (v1: 19 of 24 within a factor 1.3, no reversal; v2: 11 of 24, one reversal, the warm start at n = 196) and QA's WT-1 rerun of that ratio (1.02). |
| F-0101 item 3; F-0145 | Sec. 1.4 (introduction), C1 (b) and "Out of scope"; Sec. 1.5 (introduction), rank 4 and a new "Basis of rank 4" paragraph | The warm-start gain at n = 196 is now a step saving: 95 against 121 steps (and 23 against 30 at n = 64), which is deterministic and gives the "20 to 25% fewer" steps and rank 4's "1.2 to 1.3x". I say that the time saving at n = 196 was not seen in two quiet reruns and is left for M3.3 to measure. The table time (0.076 s) is unchanged. |
| Glossary | Sec. 7 | Two proposed entries: *timing ratio* and *step ratio*. |

## Change note (version 3, dispatch D-0008, 2026-12-01)

I fixed the three findings that the Test Engineer raised when reproducing version 2 in CALC-005 (`build/calcs/CALC-005-research-addendum-checks.ipynb`). No proposed value, no headline result and no shortlist rank changed. No number already in the addendum changed except the one table cell in F-0100. The only new numbers are the 0.9950-bound run (82 steps, 1.58x), which comes from CALC-005, and the k errors written as absolute values (3E-12, 1.3E-9), which restate the 3E-7 and 1.3E-4 pcm already in the section 1.3 table.

| Item | Where | Change |
|---|---|---|
| F-0100 | Sec. 3, back-calculation table, MFLCPR 0.93 row | P_lim range "7.4 to 9.3" is now "7.4 to 9.2" MWt (8.6 / 0.93 = 9.247; the script prints 9.25, which had been rounded twice). The headline range 7.4 to 9.8 MWt is unchanged. |
| F-0101 item 1 | Sec. 1.4 C5; Sec. 1.5 ("Ruled out") | "3 to 16 times slower" is now "3 to 24 times slower", which is what the section 1.3 table gives (0.304 / 0.096 = 3.2 to 0.154 / 0.0065 = 23.7). I note that the 24 times rests on the n = 64 one-pair time (0.154 s), which CALC-005 did not reproduce. The table values are unchanged. |
| F-0101 item 2 | Sec. 1.3, "Sparse factorisation" | "took about the same time as" is now "was no faster than" the dense product at n = 196. The times and the conclusion (no gain) are unchanged. |
| F-0101 item 3 | Sec. 1.3 (introduction); Sec. 1.4 (introduction); Sec. 1.5 (introduction); Appendix A | The BLAS thread count of my timing run was **not recorded**: neither the scripts nor the run notes set or print it. I now say so. Next to the speed-up factors I now say that they are single-run ratios, good to about +/- 40%, for ranking only, and that M3.3 re-times the candidates in the real code. |
| F-0102 item 1 | Sec. 1.3, "Tolerance" | "about 1E-8" is now what the scripts show: largest k error about 3E-12 (Chebyshev) and 1.3E-9 (unaccelerated), so about 1E-9 or better, for these scripts' stop test only. The matching sentences in RES-BEN-001 ("Running BM-06 and BM-07-2D on the code") are updated in its version 3. |
| F-0102 item 2 | Sec. 1.4 C4 | "Lanczos with 25 to 30 steps matches or beats the current Chebyshev accuracy" now says that 30 steps beats it and 25 steps is slightly less accurate, though far inside the tolerance. The time fractions and speed-ups are unchanged. |
| F-0102 item 3 | Sec. 1.5, rank 1; Sec. 1.5 note | The basis of each end of "1.5 to 2.3x" is now stated: 2.3 = 122 / 52 steps (`cheb_sigma.py`); 1.5 is supported by the CALC-005 run at the model's capped bound 0.9950 (82 steps; 82 / 52 = 1.58). Version 2 did not record where 1.5 came from. These are step ratios, not timings. |

## Change note (version 2, dispatch D-0005, 2026-12-01)

I applied the QA citation fixes from QA-CIT-002 and used the code facts the Team Lead read for me. No proposed value and no shortlist rank changed.

| Item | Where | Change |
|---|---|---|
| F-0050 | Sec. 1.4 C6 (a), (b); Sec. 4 | Each source is now quoted as it stands: R20 reports execution time cut by two orders of magnitude; R40 reports up to one order of magnitude greater efficiency. "At equal accuracy against fine-mesh finite differences" is now marked as my reading, supported by R20's context sentence. |
| F-0051 | Sec. 1.4 C4; Sec. 4 | The "unaccelerated power iteration" baseline is now given for R38 and R39 only. R37 compares against a standard Wielandt shift. R36 and R43 name no such baseline in the parts I read. The C4 grade now rests on R38 and R39. |
| F-0052 | Sec. 1.4 C4, C6, C7; Secs. 2.1, 2.5; Sec. 6 | R36: "can be unstable" (the manual's words) replaces "ill-conditioned"; the C7 cost statement is marked as my interpretation. R45: the peer-reviewed version (*Computer Physics Communications*, 2013) is now cited. R46: "pcm of reactivity" and "grows in magnitude" are labelled as my readings. R40: authors given in cover-page order (Henry, Sims) in the reference and the text. |
| F-0053 | Sec. 3; Sec. 6 (R49); Appendix B | R49 is now described as 17 plants in AREVA's operating-experience database (seven European, fuel licensing only) plus Monticello, added for comparison. **Monticello stays in the statistics** (18 plants), and Appendix B now also prints the 17-plant sensitivity. The OLMCPR grade now rests on R30 alone; R47 is consistent through its SLMCPR only. |
| Code facts (D-0005) | Secs. 1.5 (note), 2.3, 2.4, 5 | How the model applies blade worth, the model's dominance ratios and Chebyshev scheme, and the fuel the data represent, as read from `ssga/bwr_toy.py` and the data files by the Team Lead. Section 5 no longer lists them as missing. |

This addendum answers the three targeted questions of dispatch D-0004 for brief v2: the fastest coarse-mesh solve for population evaluation (Part 1, AC-9, decisions #4 and #8), a literature-consistent hot blade worth at about 45% void (Part 2, AC-11, decision #3), and a CPR-limited equivalent bundle power (Part 3, AC-13, decision #5). References R1 to R34 are in `research/literature-review.md` (RES-LIT-001, now version 3.1). New references start at R35 (section 6). I did not see the code. In version 1 the facts about the solver came from the Team Lead's D-0004 assignment text; in version 2, the facts in sections 1.5 (note), 2.4 and 5 come from the Team Lead's reading of `ssga/bwr_toy.py` and the data files (D-0005).

Evidence grades follow RES-LIT-001: **strong** (several independent sources), **moderate** (one good source), **weak** (indirect or dated). Where a number is my own calculation, I say "my estimate" and the script is in Appendix A or B. Finding F-0040 asks for those scripts to go into a calculation notebook, as F-0004 did for the benchmarks.

## 0. Research questions and search log

**Questions.**
- **Q1.** For a one-group, 2D, one-node-per-assembly core with n = 60 to 191 nodes, where the loss operator A is the same for every loading and only the diagonal fission term changes, which eigenvalue method gives the fastest solve for a batch of P loadings, at what accuracy, and does it keep the shared operator?
- **Q2.** How accurate is one node per assembly in finite differences, and how much do nodal methods, CMFD, or a finer mesh change k-eff and node-average power?
- **Q3.** What hot blade worth (delta-k on k-inf) do published lattice calculations give at about 45% void, and how does it map to the model's worth per fully inserted blade?
- **Q4.** What are typical OLMCPR, MFLCPR at full power, and peak and average bundle powers for modern BWR fuel, and what CPR-limited equivalent peak bundle power follows?

**Search log.** All searches were made on 2026-12-01 with the general web search tool (standard or extended mode) and direct fetches of the pages found. Direct `curl` downloads of PDFs from dspace.mit.edu were refused by the network proxy, so I read documents through a text-extraction fetch, which returns about the first 100,000 characters.

| # | Where | Query |
|---|---|---|
| S17 | Web | `Borresen 1971 simplified coarse-mesh three-dimensional diffusion scheme gross power distribution boiling water reactor Nuclear Science and Engineering` |
| S18 | Web | `Lawrence "Progress in nodal methods for the solution of the neutron diffusion and transport equations" Progress in Nuclear Energy 1986 accuracy eigenvalue assembly power` |
| S19 | Web | `Warsa Wareing Morel Krylov subspace iterations deterministic k-eigenvalue calculations Arnoldi Nuclear Science and Engineering 2004` |
| S20 | Web | `Gill Azmy Newton's method k-eigenvalue neutron diffusion theory comparison power iteration Chebyshev Wielandt Nuclear Science and Engineering 2011` |
| S21 | Web | `comparison eigenvalue solvers neutron diffusion Krylov-Schur SLEPc power iteration Wielandt Chebyshev Verdú Ginestar Hernández Vidal` |
| S22 | Web | `IAEA 2D benchmark finite difference coarse mesh error eigenvalue pcm assembly power error nodal expansion method analytic nodal method comparison table one node per assembly` |
| S23 | Web | `Smith "analytic nodal method" 1979 thesis MIT two-group multidimensional static transient neutron diffusion IAEA benchmark accuracy` |
| S24 | Web (extended) | `"finite difference" "nodal expansion method" IAEA 2D PWR benchmark mesh size 20 cm eigenvalue error pcm maximum assembly power error percent Nuclear Engineering and Technology` |
| S25 | Web (extended) | `coarse mesh finite difference error IAEA benchmark "one mesh per assembly" OR "20 cm mesh" eigenvalue error assembly power error percent ...` |
| S26 | Web | `PARCS theory manual CMFD nonlinear analytic nodal method two-node problem update frequency computing time ratio finite difference` |
| S27 | Web | `Wielandt shift outer iterations reduced CMFD eigenvalue diffusion number of outer iterations power iteration comparison table pcm nuclear` |
| S28 | Web | `Knyazev 2001 "Toward the optimal preconditioned eigensolver: ..." SIAM Journal on Scientific Computing 23 517` |
| S29 | Web (extended) | `BWR lattice control rod worth versus burnup exposure gadolinia depletion "control rod worth" decreases increases with exposure CASMO ...` |
| S30 | Web | `NEDC-33173P safety evaluation peak bundle power MWt hot bundle power-to-flow ratio extended power uprate GE14` |
| S31 | Web | `"MFLCPR" typical value full power BWR core monitoring 0.9 operating limit MCPR 1.4 GNF2 cycle` |
| S32 | Web (extended) | `"peak bundle power" MWt BWR extended power uprate ...`; `"hot bundle" power "MWt" BWR radial peaking ...`; `BWR "peak bundle power" OR "maximum bundle power" "MWt" MELLLA+ OR "power uprate" ...` |
| S33 | Web | `Finnemann Bennewitz Wagner 1977 "Interface current techniques for multidimensional reactor calculations" Atomkernenergie` |
| S34 | Web, OpenAlex API | Bibliographic look-ups: Space-Dependent Wielandt Shifts (Yee et al.); LOBPCG (Knyazev); R6 and R7 authors (see RES-LIT-001 v2) |

**Terms used below.**
- *Power iteration*: repeat phi <- A^-1 F phi and rescale; it converges to the fundamental mode at a rate set by the *dominance ratio* (second eigenvalue over first).
- *Chebyshev acceleration*: a three-term recurrence that combines successive power iterates so the error falls much faster than the dominance ratio alone allows. It needs an estimate (a *bound*) of the dominance ratio. *Adaptive* Chebyshev updates that bound during the iteration.
- *Wielandt (shifted inverse) iteration*: power iteration on (A - F/k_s)^-1 F, with k_s a shift slightly above k-eff; it lowers the effective dominance ratio but needs a new operator for every shift and every loading. *Rayleigh-quotient iteration* updates the shift every step.
- *Krylov eigensolvers*: methods that build the best approximation from the space spanned by x, Gx, G^2 x, ... *Arnoldi* is the general form; *Lanczos* is the form for symmetric operators; *LOBPCG* is a block Krylov-like method that uses warm starts well.
- *Nodal methods* (*NEM*, nodal expansion method; *ANM*, analytic nodal method): solve the diffusion equation on assembly-size nodes with a polynomial or analytic flux shape inside each node, so they are far more accurate than finite differences at the same node size.
- *CMFD* (coarse-mesh finite difference, in the acceleration sense): a finite-difference problem on the assembly mesh whose coupling coefficients are corrected so it reproduces a nodal (or transport) answer.
- *pcm*: 1E-5 in k.

## 1. Part 1: Fastest coarse-mesh solve for population evaluation (AC-9)

### 1.1 One fact about the problem that shapes every answer

The eigenproblem is A phi = (1/k) F_p phi, with A symmetric positive definite and the same for every loading, and F_p = diag(k-inf_p Sigma_a) diagonal and positive. So it is a symmetric-definite pencil. Writing y = F_p^(1/2) phi turns it into the ordinary symmetric problem S_p y = k y, with S_p = F_p^(1/2) A^-1 F_p^(1/2). This is standard linear algebra (my statement, not from a reactor-physics source). Two consequences follow (my interpretation):
- All eigenvalues are real and positive, so Chebyshev and Lanczos theory for symmetric operators applies.
- One product with S_p costs the same as one power-iteration step: a diagonal scaling, one product with the shared dense A^-1, and another scaling. So any method built from products with A^-1 keeps the shared operator. Any method that needs (A - sigma F_p)^-1, or a new coupling matrix per loading, loses it.

### 1.2 How accurate is one node per assembly (finite differences)?

This sets the scale of "acceptable accuracy" for every candidate, because a method that changes the discretisation moves the numbers by about this much.

- *Literature.* Assembly-size finite differences are known to need many more unknowns than nodal methods for the same accuracy: Henry and Sims [R40] say fine-mesh finite differences require "an excessive number of unknowns" [R40, Sec. 1.3]; Adams reports nodal methods give power errors "on the order of 1%" at assembly-size nodes in 2D LWR tests [R41]. Zerkle states that nodal accuracy at assembly size is "much higher than finite-difference methods" [R20, abstract]. I could not read a table of finite-difference errors at one node per assembly for a published benchmark: the relevant tables in R20 (Tables 4-5 to 4-7) and R40 (Table 3.5) were beyond the part of the text I could extract.
- *My estimate* (Appendix A, `coarse_error.py`). I solved an 8 x 8 quarter core (hot constants, albedo 0.85) with each assembly split into m x m sub-nodes and took the Richardson extrapolation of m = 4 and 8 as the reference:

  | Loading | m = 1 (current) dk, pcm | max / rms node power error, % | m = 2 dk, pcm | max / rms, % |
  |---|---|---|---|---|
  | Uniform k-inf 1.10 (BM-02) | +6 | 0.17 / 0.05 | +2 | 0.04 / 0.01 |
  | Checkerboard 1.20 / 1.00 | +217 | 2.9 / 2.2 | +64 | 0.8 / 0.6 |
  | Random k-inf 0.95 to 1.25, 15% of nodes rodded (-0.16), three cases | +295 to +398 | 5.8 to 7.6 / 2.9 to 3.5 | +79 to +106 | 1.5 to 2.1 / 0.8 to 0.9 |

  So on GA-like heterogeneous loadings, one node per assembly is about 200 to 400 pcm high in k and up to about 8% off in node power, much more than the 80 pcm of the smooth two-zone slab BM-07. The error falls by about 4 for each halving of the mesh, as expected for a second-order scheme.

**What I conclude (my interpretation).** Any candidate that changes the discretisation (nodal, CMFD, a finer mesh, a corrected scheme) will change k-eff by hundreds of pcm and node powers by several percent on GA loadings. Any candidate that keeps the discretisation and only changes the eigensolver changes the numbers by less than the convergence tolerance. These are two different kinds of change under AC-1. I raise F-0041 so that Pete can say which kind "acceptable accuracy" in AC-9 allows.

**Grade.** Weak for the size of the coarse-mesh error (my calculation on a square test core; literature agrees qualitatively). Strong that nodal methods are much more accurate than finite differences at assembly size (R20, R40, R41, R42 agree).

### 1.3 Speed evidence: my timing sketch

The literature on eigensolvers deals with large sparse problems (thousands to millions of unknowns), where dense inverses are impossible. Our problem is tiny (n <= 191) and batched, so the literature gives the theory but not the timings. I therefore timed the candidates that keep the discretisation, on a square N x N quarter core with the model's constants, P = 200 random heterogeneous loadings, numpy 2.5.3 and scipy 1.18.1 on a shared 4-core Intel Xeon (2.1 GHz). Convergence target: 1E-6 on the flux change, as in the model. The error columns compare with a dense symmetric eigensolver. Appendix A has the script (`solver_timing.py`). **All rows are my estimates.** The times are from a run on a quiet machine. A rerun while other jobs loaded the machine gave identical iteration counts and errors but times up to 10 times (in one row far more) longer, with the rows slowed unevenly; so only ratios from one quiet run mean anything, and the M3.3 prototype must time the candidates again. **The BLAS thread count of this run was not recorded** (the scripts neither set nor print it), so I cannot say how many threads the times used. *Added in version 3, revised in version 4:* the Test Engineer reran my scripts twice at one BLAS thread on the same quiet machine (CALC-005 v1 and v2, `build/calcs/CALC-005-research-addendum-checks.ipynb`). Both runs reproduced every iteration count and error. The times reproduced less well. In v1, 19 of 24 timing ratios were within a factor 1.3 of mine, none in the other direction. In v2, 11 of the same 24 were, and one changed direction: the warm start at n = 196 took 1.06 times the flat-start time, against 0.79 in my table. QA's rerun of v2 (QA-RERUN-CALC-005, window WT-1) gave 1.02 for that ratio. Between the two CALC-005 runs, one ratio moved by a factor 3.1 (Wielandt / Rayleigh-quotient at n = 196: 3.9 and 12.0). So every time ratio and speed-up factor in sections 1.3 to 1.5 is a **single-run ratio that can move by a factor of 2 to 3 between quiet runs on one machine**. Only its direction (faster or slower than the current method) is evidence, and only where the factor is large; a factor near 1 may be run noise. Factors from step counts are deterministic, and I mark them as such. M3.3 re-times the candidates in the real code.

**N = 14 (n = 196, close to the 191-node 764 core). Uniform dominance ratio 0.968; population range 0.948 to 0.983.**

| Method (same discretisation) | Time per population (s) | us per loading | Iterations | max dk (pcm) | max node power error (%) |
|---|---|---|---|---|---|
| Power, dense A^-1, unaccelerated | 0.335 | 1676 | 451 | 1.3E-4 | 0.058 |
| **Power + Chebyshev, bound = uniform DR + 0.03 (current), flat start** | **0.096** | **478** | **121** | 3E-7 | 0.013 |
| Same, warm start from a nearby loading | 0.076 | 382 | 95 | 7E-7 | 0.010 |
| Same, float32 arithmetic | 0.046 | 228 | 122 | 0.054 | 0.014 |
| Lanczos on S_p, 25 steps, flat start | 0.050 | 250 | 25 | 1.6E-5 | 0.021 |
| Lanczos on S_p, 30 steps, flat start | 0.065 | 322 | 30 | 1E-8 | 0.0005 |
| Dense symmetric eigensolver, one pair per loading (LAPACK evr, loop) | 0.304 | 1521 | - | 7E-11 | 4E-11 |
| Dense symmetric eigensolver, all modes, batched | 0.856 | 4278 | - | reference | reference |
| Rayleigh-quotient (Wielandt) iteration, 3 LU factorisations per loading | 0.458 | 2288 | 3 | 2E-10 | 8E-5 |

**N = 8 (n = 64, close to the 60-node 240 core). Uniform dominance ratio 0.919; population range 0.899 to 0.949.**

| Method | Time per population (s) | Iterations | max dk (pcm) | max node power error (%) |
|---|---|---|---|---|
| Power, unaccelerated | 0.026 | 152 | 1.4E-5 | 0.011 |
| **Power + Chebyshev (current), flat start** | **0.0065** | **30** | 3E-7 | 0.002 |
| Same, warm start | 0.0051 | 23 | 4E-7 | 0.0009 |
| Same, float32 | 0.0040 | 30 | 0.032 | 0.002 |
| Lanczos, 20 steps | 0.014 | 20 | 2E-10 | 4E-5 |
| Dense eigensolver, one pair per loading | 0.154 | - | 9E-11 | 8E-12 |
| Dense eigensolver, all modes, batched | 0.076 | - | reference | reference |
| Rayleigh-quotient (Wielandt), 3 LU per loading | 0.034 | 3 | 2E-10 | 1E-9 |

**Chebyshev bound sensitivity** (Appendix A, `cheb_sigma.py`; same loadings; my estimate):

| Core | Bound used | Iterations | max node power error (%) |
|---|---|---|---|
| n = 196 | 0.9990 | 165 | 0.016 |
| n = 196 | 0.9979 (uniform DR + 0.03, current) | 122 | 0.015 |
| n = 196 | 0.9931 (population maximum + 0.01) | 73 | 0.014 |
| n = 196 | 0.9861 (population maximum + 0.003) | 52 | 0.011 |
| n = 196 | 0.9779 (uniform + 0.01, below the population maximum 0.983) | 69 | 0.005 |
| n = 64 | 0.9990 | 173 | 0.003 |
| n = 64 | 0.9555 (population maximum + 0.01) | 32 | 0.0015 |
| n = 64 | 0.9490 (uniform DR + 0.03, current) | 30 | 0.002 |
| n = 64 | 0.9290 (uniform + 0.01, below the population maximum 0.946) | 41 | 0.003 |

Other observations from the same runs (my estimates):
- **Sparse factorisation instead of the dense inverse.** 60 sweeps with a sparse LU of A (one factorisation, P right-hand sides per sweep) was no faster than the dense product at n = 196 (0.18 s versus 0.14 s) and about 7 times longer at n = 64. The dense inverse is the better choice at these sizes.
- **Population size.** At P = 1000 the Chebyshev solve took 0.58 s per population (579 us per loading) against 478 us at P = 200: cost per loading is nearly flat in P, as expected for one batched matrix product per step.
- **Tolerance.** A 1E-6 limit on the flux change leaves node powers converged to about 1E-4 relative (0.01%) at n = 196, because convergence is slow when the dominance ratio is near 1. k is converged far better: the largest k error against the dense reference is about 3E-12 with Chebyshev and 1.3E-9 unaccelerated (3E-7 and 1.3E-4 pcm in the tables above), so about 1E-9 or better. This holds for these scripts' stop test; the model's stop test differs (section 1.5 note) and I did not test it.
- **Heterogeneous dominance ratios.** Some random loadings have a higher dominance ratio than the uniform core (0.983 against 0.968 at n = 196; 0.946 against 0.919 at n = 64). The current +0.03 margin covers this; a margin of +0.01 would not, for some loadings, although in my test those loadings still converged, more slowly.
- **Bound too high costs a lot.** A bound of 0.999 needs 165 to 173 steps at either core size. At n = 64 the current bound is already near the best; at n = 196 it is not.

### 1.4 Candidates

For each candidate: (a) accuracy at one node per assembly (k-eff, node-average power), (b) cost and scaling, (c) shared operator kept or not, (d) same discretisation (same numbers) or new discretisation (new numbers), (e) robustness on heterogeneous loadings and with warm starts.

The speed-up and slow-down factors below that come from times ("x times faster", "x times slower") are single-run ratios from section 1.3. They can move by a factor of 2 to 3 between quiet runs on one machine, so only their direction is evidence, and only where the factor is large (section 1.3); M3.3 re-times the candidates in the real code. Factors given as step counts (C1a, and the warm-start saving in C1) are deterministic, but the time saved need not follow the step ratio: at n = 196 the warm start saves 21% of the steps, yet saved no time in two quiet reruns.

**C1. Finite differences, dense A^-1, Chebyshev power iteration (current).**
- (a) It *is* the model's discretisation: 6 pcm and 0.2% from the fine-mesh limit on a uniform core, 200 to 400 pcm and up to about 8% node power on heterogeneous loadings (section 1.2, my estimate).
- (b) Each step is one batched product, 2 n^2 flops per loading. Steps: about 30 (n = 64) to 120 (n = 196) from a flat start at the current bound; 20 to 25% fewer with warm starts (95 against 121 at n = 196, 23 against 30 at n = 64; step counts, so deterministic). This is a step saving, not a measured time saving: at n = 196 the warm start was faster in my run (0.076 s against 0.096 s) but took 1.06 and 1.02 times the flat-start time in two quiet reruns (CALC-005 v2; QA-RERUN-CALC-005). M3.3 measures the time saving. Steps grow as the dominance ratio approaches 1, which it does for larger cores (BM-09; R21, R23). Cost is linear in P.
- (c) Yes. (d) Reference. (e) Robust while the bound is above the true dominance ratio; Chebyshev theory says an underestimate slows or can spoil convergence [R23]. Chebyshev acceleration of the outer iteration is the long-standing production practice in finite-difference codes (PDQ-7 [R41]; Ferguson and Derstine [R21]; DIF3D [R22]).
- Grade: strong for the method (R21, R22, R23, R41); weak for my timings.

**C1a. Same, with an adaptive (or population-based) Chebyshev bound.** Hageman and Young describe adaptive procedures that estimate the bound during the iteration [R23; I saw the book record only]. My estimate: at n = 196, setting the bound near the population's largest dominance ratio cuts the steps from 122 to 52 (2.3 times); at n = 64 there is no gain (30 steps either way), because the current bound is already close. Same discretisation and operator; numbers change only within the tolerance. Risk: a loading whose dominance ratio is above the bound; my under-estimate case (0.978) still converged in 69 steps, but that is one test, not a proof.

**C1b. Same, in single precision (float32) for the iteration.** My estimate: 1.6 times (n = 64) to 2.1 times (n = 196) faster, with k changed by 0.03 to 0.05 pcm and node powers unchanged at the tolerance. The matrix product dominates, and single precision halves its memory traffic. Same discretisation, but the last digits of k change, so it needs a float64 final step (for example a float64 Rayleigh quotient or a few float64 steps) to meet a tight AC-1 tolerance. I found no reactor-physics source for this; it is my own measurement.

**C2. Sparse direct or iterative linear solves.**
- (a) Same numbers. (b) My estimate: no faster than the dense inverse at n = 196 and about 7 times slower at n = 64. Inner iterative solves (CG, BiCGSTAB, multigrid) would add an inner loop per step; they pay off only for large problems. PARCS uses Krylov linear solvers (BiCGSTAB, GMRES with incomplete-LU preconditioning) because its 3D problems are large [R36, Sec. 3.2].
- (c) A sparse factorisation of A can be shared. (d) Same discretisation. (e) Robust.
- Verdict (my interpretation): no gain at n <= 191, where the dense inverse fits in cache (191^2 x 8 bytes = 0.3 MB).

**C3. Wielandt (shifted) inverse iteration, including Rayleigh-quotient iteration.**
- (a) Same numbers; converges in very few steps (3 Rayleigh-quotient steps reached 2E-10 pcm in my test).
- (b) Each step needs (A - F_p / k_s)^-1, which depends on the loading, so each loading needs its own factorisation, about n^3/3 operations, at every shift change. My estimate: 3 to 5 times slower than C1 for P = 200 (0.46 s against 0.096 s at n = 196). The literature reports large savings in *outer* iterations (PARCS uses a Wielandt shift of delta-k = 0.04 [R36, Sec. 2.1]; space-dependent shifts cut power iterations by up to 46% and time by 40% against a standard Wielandt shift in 1D [R37]), but those codes pay for inner iterative solves anyway, which we do not.
- (c) **No**: the shared inverse is lost. (d) Same discretisation. (e) A shift too close to the eigenvalue makes the system ill-conditioned; a shift too far slows convergence; Rayleigh-quotient iteration from a poor start can lock onto the wrong mode (standard theory; R23).
- Verdict (my interpretation): not a speed-up here.

**C4. Krylov eigensolvers (Arnoldi, Lanczos, LOBPCG, Newton-Krylov).**
- (a) Same numbers. (b) Each Lanczos step is one product with S_p (same cost as a power step) plus orthogonalisation (about 2 m n per step with full re-orthogonalisation). Warsa et al. found implicitly restarted Arnoldi about 5 times faster than unaccelerated power iteration for a transport problem with dominance ratio 0.985 [R38 (conference version), Table V], and note it suits problems with dominance ratios near 1 [R39]. Gill and Azmy report Newton-Krylov (JFNK) as feasible and computationally beneficial on 2D diffusion benchmarks, with little sensitivity to the dominance ratio in 1D [R43; abstract only]. The Warsa et al. comparisons are against *unaccelerated* power iteration [R38, R39]; R43's abstract does not name its baseline (power iteration appears there as a preconditioner). My interpretation: Chebyshev acceleration already captures much of the gain that R38 and R39 measure. My estimate: Lanczos with 25 to 30 steps takes 0.5 to 0.7 of the current Chebyshev time at n = 196 (1.5 to 1.9 times faster). With 30 steps it beats the current Chebyshev accuracy; with 25 steps it is slightly less accurate (1.6E-5 against 3E-7 pcm in k, 0.021% against 0.013% in node power), though both are far inside the tolerance; at n = 64 it is about 2 times *slower*. Against an adaptive bound (C1a, 52 steps) I expect little or no gain.
- (c) **Yes**, because S_p uses the shared A^-1 (section 1.1). (d) Same discretisation. (e) Lanczos needs no bound, so it adapts to each loading's dominance ratio. Single-vector Lanczos made poor use of my warm starts (15 warm steps gave 0.3% power error at n = 196). LOBPCG [R44] is designed to use warm starts; a study of sequences of related eigenproblems found speed-ups of more than 2.5 times (LOBPCG) and almost to just above 3 times (Chebyshev-filtered subspace iteration) from reusing previous eigenvectors [R45; peer-reviewed journal version, *Computer Physics Communications* 2013; I read the arXiv version; different field]. I did not test LOBPCG.
- Grade: moderate for the literature claim that Krylov methods beat *unaccelerated* power iteration (R38 and R39, one group's work; R43 supports a benefit but names no baseline in its abstract); weak for any gain over Chebyshev here (my estimate only).

**C5. Direct batched dense eigensolvers.**
- (a) Exact to rounding (useful as a test oracle). (b) O(n^3) per loading, with no benefit from warm starts or loose tolerances. My estimate: 3 to 24 times slower than C1 (n = 196: 0.30 s with a one-pair LAPACK driver, 0.86 s batched all-modes; n = 64: 0.08 to 0.15 s against 0.0065 s). The top of that range comes from the n = 64 one-pair time (0.154 s), which may be an outlier from a loaded moment: the CALC-005 rerun found that case much faster. The verdict (slower in every case) does not depend on it.
- (c) Uses A^-1 but must factor each S_p. (d) Same discretisation. (e) Fully robust.
- Verdict: slower; keep as a reference for tests. GPU batched solvers are outside the brief's numpy and scipy constraint.

**C6. Nodal methods (NEM, ANM) at one node per assembly.**
- (a) Much more accurate than finite differences at the same node size. Examples: NEM on the two-group IAEA 2D benchmark at one node per assembly gives -7.6 pcm and 1.22% maximum assembly power error (0.43% average); a higher-order expansion gives 0.7 pcm and 0.91%; on 3D LRA BWR, -16 pcm and 2.15% [R42, results tables; conference paper]. Adams reports about 1% power errors at assembly size [R41]. Zerkle reports that modern nodal methods "reduced the execution time ... by two orders of magnitude" while they "rival the accuracy of finite-difference methods while using a coarse, assembly-sized mesh" [R20, Sec. 1.1]. Henry and Sims report that their nodal scheme "can be an order of magnitude more computationally efficient than conventional finite difference methods" [R40, abstract], with no statement about accuracy. My reading: both speed claims compare a coarse nodal solve with a fine-mesh finite-difference solve of similar accuracy; R20's context sentence supports this, but neither source states "at equal accuracy" in those words.
- (b) On my reading in (a), the reported speed-ups are against a *fine-mesh* finite-difference solve. At the *same* mesh, a nodal method does more work per iteration than C1 (it solves for intranodal shape terms as well as node averages). Zerkle's polynomial nodal code took 17 to 21 outer iterations on the IAEA 2D problem at 20 cm nodes [R20, Table 3-1]. I found no source that times a nodal method against an assembly-mesh finite-difference solve.
- (c) **No** (my interpretation): the nodal coupling depends on the solution, so there is no single linear operator to invert once for the population.
- (d) **Changes the discretisation**: k-eff moves by about 200 to 400 pcm and node powers by up to about 8% on GA loadings (section 1.2). It would need Pete's approval as a physics change (AC-1).
- (e) Robust in production use. PARCS notes that ANM "can be unstable" when a node is close to critical, and uses NEM there, which "does not have the numerical instability of the ANM" [R36, Secs. 4.1.1 and 4.1.2].
- Verdict (my interpretation): an accuracy upgrade, not a speed-up. It is a dead end for AC-9 unless Pete wants the accuracy and accepts the slower solve.

**C7. CMFD-accelerated nodal methods.**
- (a) Same accuracy as C6 (CMFD reproduces the nodal answer) [R18, R19, R36].
- (b) PARCS solves a CMFD problem on the coarse mesh and updates the coupling corrections with nodal two-node problems at every interface at a chosen outer-iteration interval [R36, Secs. 1, 4.2]. R36 does not quantify the cost. My interpretation: the CMFD problem costs about as much as C1 per iteration, plus the two-node updates, so the cost is at least that of C1 and usually more.
- (c) **No**: the corrected coupling coefficients depend on the flux, so each loading has its own CMFD matrix and the shared inverse is lost.
- (d) Changes the discretisation (as C6). (e) Robust in production (PARCS).
- Verdict: as C6.

**C8. Cheaper coarse-mesh corrections.**
- *Sub-meshing (m x m finite-difference nodes per assembly).* Keeps a fixed linear operator, so the shared inverse survives. m = 2 cuts the error by about 4 (my estimate: 300 to 400 pcm down to 80 to 106 pcm; 7.6% down to about 2%; BM-07: 79 to 20 pcm). Cost: n grows 4 times, so each dense product costs about 16 times more, and the dominance ratio rises slightly. Changes the numbers. My interpretation: an accuracy option, not a speed option.
- *Børresen's coarse-mesh scheme.* Developed for BWR gross power distribution with the mesh equal to the assembly pitch, with very modest memory, and reported as better than the nodal coupling methods of its time [R35; abstract only, no accuracy numbers seen]. I could not confirm whether its operator stays fixed between loadings. Changes the numbers.
- Grade: weak (one abstract; my estimate for sub-meshing).

**Out of scope but relevant.** The number of eigenvalue solves per cycle evaluation (Haling passes, rod search, shutdown-margin cases) multiplies whatever per-solve gain a method gives. Warm starts save C1 20 to 25% of its steps in my test (95 against 121 at n = 196, 23 against 30 at n = 64; deterministic). The time saving at n = 196 was not seen in two quiet reruns and is left for M3.3 to measure. Solve-count reductions are design choices, not solver methods, so I note them only.

### 1.5 Ranked shortlist for the M3.3 timing prototype

All four keep the current discretisation (so AC-1 holds within tolerance) and the shared A^-1. The speed-ups are my estimates from Appendix A, per eigenvalue solve, against the current method; timing in the real code decides. The factors from times (ranks 2 and 3, and the "ruled out" factors) are single-run ratios that can move by a factor of 2 to 3 between quiet runs on one machine, so only their direction is evidence, and only where the factor is large (section 1.3); M3.3 re-times the candidates in the real code. The factors of ranks 1 and 4 are ratios of step counts, which are deterministic; the basis of each is given below the table.

| Rank | Candidate | Expected speed-up | Main risk |
|---|---|---|---|
| 1 | **C1a: Chebyshev with an adaptive or population-based bound** (Hageman and Young adaptive procedure [R23], or a bound from a quick estimate of each batch's dominance ratio) | 1.0x on the 240 core; about 1.5 to 2.3x on the 560 and 764 cores | A loading with a dominance ratio above the bound converges slowly or erratically; needs a safe fallback to the current bound. |
| 2 | **C1b: float32 batched products with a float64 final step** (combinable with 1 or 3) | 1.6 to 2.1x | Last-digit changes in k (about 0.05 pcm) unless the float64 polish step is right; AC-1's "tight tolerance" must allow for it. |
| 3 | **C4: batched Lanczos (or LOBPCG) on the symmetrised operator F^1/2 A^-1 F^1/2** | 0.5x (240 core) to 1.9x (764 core) against the current bound; probably about 1x against rank 1 | Orthogonalisation cost and Python overhead per step at small n; stopping rule per loading; poor use of warm starts by single-vector Lanczos (LOBPCG may do better, untested). |
| 4 | C1 as is, with warm starts everywhere (baseline) | 1.2 to 1.3x fewer steps where warm starts are not yet used (a step ratio; the time saving at n = 196 is not confirmed) | None for accuracy; the step saving may not give a time saving at n = 196 (see below). This is the reference for timing. |

*Basis of rank 1's "1.5 to 2.3x" (stated in version 3).* Both ends are ratios of Chebyshev step counts at n = 196 against the current, uncapped bound 0.9979 (122 steps). The upper end, 2.3, is 122 / 52 steps at a bound of population maximum + 0.003 (`cheb_sigma.py`, section 1.3). Version 2 did not record where the lower end 1.5 came from; no Appendix A output gives it (the nearest is 122 / 73 = 1.67). It is supported by a run that CALC-005 added at the model's capped bound 0.9950: 82 steps, so 82 / 52 = 1.58 against the same adaptive bound. On the 240 core (n = 64) there is no gain (30 steps either way).

*Basis of rank 4's "1.2 to 1.3x" (stated in version 4).* Both ends are ratios of Chebyshev step counts, flat start against a warm start from a nearby loading (section 1.3): 121 / 95 = 1.27 at n = 196 and 30 / 23 = 1.30 at n = 64. They are deterministic. They are a step saving, not a time saving. In my run the warm start also saved time at both sizes, and at n = 64 every rerun kept that direction. At n = 196 two quiet reruns did not: the warm start took 1.06 times (CALC-005 v2) and 1.02 times (QA-RERUN-CALC-005) the flat-start time. So the time saving at n = 196 is left for M3.3 to measure. No rank changes: rank 4 is the baseline, and it applies only to the cold shutdown-margin solves (note below).

Ruled out for speed by the evidence above: dense eigensolvers (3 to 24x slower), Wielandt and Rayleigh-quotient iteration (3 to 5x slower, loses the shared operator), sparse solves (no gain at n <= 191), nodal and CMFD-nodal methods (slower per solve at the same mesh, lose the shared operator, and change k by hundreds of pcm). Combined, ranks 1 and 2 might give about 1.6x (240 core) to 3 to 5x (764 core) per solve; this is my estimate only.

**Grade for the shortlist.** Weak (my timings on a square test core, one machine, my own implementations). The ranking rests on the theory in R21, R23, R38 and R39 and on section 1.1.

**Note added in version 2: how my test cores compare with the model (code facts from D-0005; the comparison is my interpretation).**
- *Dominance ratios.* The model's uniform-core dominance ratios are hot 0.9270 / 0.9633 / 0.9720 and cold 0.9451 / 0.9729 / 0.9795 for the 240 / 560 / 764 cores (60 / 140 / 191 quarter-core nodes). My square test cores gave 0.919 (n = 64) and 0.968 (n = 196), close to the model's hot 240 and 764 values. So the iteration counts in section 1.3 are of the right size for the hot solves. The cold solves have higher ratios and will need somewhat more steps.
- *Chebyshev bound.* The model uses beta = min(0.995, uniform ratio + 0.03): hot 0.9570 / 0.9933 / 0.9950, cold 0.9751 / 0.9950 / 0.9950. My n = 196 runs used 0.9979 (no cap). The model's capped 0.9950 lies between my 0.9931 (73 steps) and 0.9979 (122 steps) cases, so the rank 1 gain on the 764 core is likely toward the lower end of my 1.5 to 2.3 times range. CALC-005's run at 0.9950 (82 steps; 1.58x) confirms this (version 3). The range and the rank stay as stated.
- *Margin under the cap.* The cap leaves the 764-core bound only 0.023 (hot) and 0.0155 (cold) above the uniform ratio. On my n = 196 core, heterogeneous loadings reached 0.015 above the uniform ratio. So some 764-core cold loadings may sit near or above the model's bound, where Chebyshev convergence slows. CALC-002 item 4 counts the loadings above the bound; it had no results when I wrote this. This supports the fallback named as rank 1's main risk.
- *Scheme.* The model applies T(v) = (v x k-inf) A^-1, normalised to sum 1, with extrapolation g = 2/(2 - beta), rho = beta/(2 - beta), and the two-term Chebyshev weight w (1/(1 - rho^2/2) at the start, then w <- 1/(1 - rho^2 w/4)). This is the standard Chebyshev semi-iterative form for eigenvalues of the iteration operator in [0, beta] (standard theory, as in R23; I saw only the book record). My test used a three-term recurrence on the same interval, which is equivalent in exact arithmetic. The model's stop test runs every 4 iterations and stops a batch only when the slowest loading has met max |x - x_old| x n < 1e-6 (max_iter 5000).
- *Warm starts.* The model already warm-starts the Haling loop, the rod search and the predictor. Only the cold shutdown-margin solves start flat. So rank 4 ("warm starts where not yet used") applies only to the cold solves, and its gain per evaluation is small.

## 2. Part 2: Hot blade worth at about 45% void (AC-11, decision #3)

### 2.1 Sources and lattices

I used only delta-k values (uncontrolled minus controlled k-inf), hot conditions:
- **R8** (Pallotta and Blomquist, Table 3): GE11 and SPC 9x9 BOL lattices with gadolinia; CASMO-3G and VIM Monte Carlo; fuel 1000 K, coolant 560 K; 0, 40 and 70% void.
- **R9** (Lawing, Palmtag and Asgari, Tables 22 to 25, worths computed by me as uncontrolled minus controlled from the six-figure eigenvalues, kept to four decimals since version 4.2): Peach Bottom Type 6 (8x8), GE-9, GE-14, GE-14 with vanished rods; Serpent 2; moderator 600 K, fuel 900 K; 0, 40 and 80% void.
- **R10** is not used: its worth is a reactivity from a 1977 PDQ equivalent-slab model (F-0006).
- **New source R46** (Cumberland et al., ORNL/TM-2020/1835, Sec. 3.2, Figure 9): control blade worth versus burnup for a GNF2-type 10x10 lattice with gadolinia, at 40% void, from Polaris. It gives worth in "pcm" with no formula and only as a figure, plotted as negative values (my reading: pcm of reactivity). I use it for the trend with burnup, not for a value.

### 2.2 From 0/40/70% (and 80%) void to 45%

I interpolated linearly in void between 40% and the next published void (70% for R8, 80% for R9): w45 = w40 + (w_high - w40) x 5 / (high - 40). For R8, a quadratic through 0, 40 and 70% changes the result by at most 0.0004, so curvature does not matter at this precision (Appendix B, my calculation).

| Lattice | Source | w40 | w70 or w80 | w45 (my interpolation) |
|---|---|---|---|---|
| GE11 9x9 (mean of CASMO 0.2195 and VIM 0.2223) | R8 | 0.2153 / 0.2183 | 0.2408 / 0.2426 (70%) | 0.221 |
| SPC 9x9 (CASMO = VIM) | R8 | 0.2221 | 0.2505 (70%) | 0.227 |
| Peach Bottom Type 6 (8x8) | R9 | 0.2661 | 0.3213 (80%) | 0.273 |
| GE-9 | R9 | 0.2725 | 0.3062 (80%) | 0.277 |
| GE-14 (10x10) | R9 | 0.1864 | 0.1990 (80%) | 0.188 |
| GE-14 with vanished rods (10x10) | R9 | 0.2148 | 0.2286 (80%) | 0.216 |

*Version 4.3 (F-0276 item 2).* The w45 column is rounded from the R9 eigenvalues themselves, not from the four-decimal worths shown. From the eigenvalues (Appendix B): Peach Bottom Type 6 0.27297, GE-9 0.27667, GE-14 0.18797, GE-14 with vanished rods 0.21648. The four-decimal worths in the table give 0.216525 for GE-14 with vanished rods, which would round to 0.217; the eigenvalue value 0.21648 is below 0.2165, so the stated value is 0.216. Recomputing from the rounded worths in this table can change that last digit.

Spread across the six lattices: **0.188 to 0.277 delta-k**; median 0.224; mean 0.234. (Version 4.2: the R9 inputs are now at four decimals. In versions 1 to 4.1 they were rounded to three decimals first, which gave 0.276 for GE-9 and 0.217 for GE-14 with vanished rods, and a range of 0.188 to 0.276. The median, the mean and every value at two figures are unchanged.) Modern 9x9 and 10x10 designs (GE11, SPC 9x9, GE-14) give 0.188 to 0.227; older 8x8-era designs (Peach Bottom Type 6, GE-9) give 0.27 to 0.28.

### 2.3 Value I propose

**control.rod_worth_hot_dk_inf = 0.22 delta-k on k-inf per fully inserted blade, at about 45% void, hot operating conditions; literature range 0.19 to 0.28.** 0.22 is the median of the six lattices, rounded to two figures, and sits at the centre of the modern 9x9/10x10 group. It is about 1.4 times the cold value of 0.16 (which stays unchanged). Whether to use the median of all designs or a modern-fuel value (0.19 to 0.23) is Pete's choice; I give 0.22 because it is inside both groups' reach and central to the whole set.

*Which fuel the model represents (added in version 2, code facts from D-0005).* The data files say only that the data are made up (a toy, not a real plant), with two fuel types: A (4.2 wt% U-235, 8 Gd rods) and B (3.6 wt% U-235, 5 Gd rods), 0.18 tHM per assembly, 15.24 cm node pitch, and hot k-inf "roughly representative of 45% void, rods out". No lattice array (8x8, 9x9 or 10x10) is named. So the data do not narrow the range. Both the all-design median (0.22) and a value from the modern-fuel range (0.19 to 0.23) are defensible. I keep 0.22 with the range 0.19 to 0.28; the choice between them is Pete's at the gate.

**Grade.** Strong for the range (two independent sources, three codes, six lattices). Moderate for the single value 0.22 (it depends on which lattices one treats as representative).

### 2.4 Blade geometry: how the lattice worth maps to the model

- *What the sources compute.* R8 and R9 are 2D single-assembly lattice calculations with reflective boundaries and the blade along the assembly's two wide-gap faces (the corner of a four-assembly control cell). With reflective boundaries, this represents an infinite array in which every assembly sits next to one fully inserted blade. So the published delta-k is the drop in k-inf of an assembly that has one fully inserted blade at its corner (my reading of the lattice convention, as in RES-LIT-001 section 4).
- *How the model applies the worth (code facts from D-0005).* Hot: every node of a rodded control cell (the 2 x 2 block of assemblies around one cruciform blade; fewer nodes where a symmetry plane or the core edge cuts the cell) gets k-inf_hot - W_hot x f, where f in [0, 1] is the insertion fraction of the cell's rod group and W_hot = `control.rod_worth_hot_dk_inf`. Each of the four assemblies takes the full reduction; the worth is not divided among them. Cold (shutdown margin): every node gets k-inf_cold - W_cold, with W_cold = `limits.rod_worth_dk_inf` = 0.16 and f = 1, except the nodes of the stuck cell.
- *How that maps to the model (my interpretation).* Mirroring a single-assembly lattice with the blade at one corner gives an infinite array with one cruciform per 2 x 2 cell, so every assembly sits next to exactly one fully inserted blade. That is the model's fully rodded control cell, in which each of the four assemblies loses the full worth. So the version 1 assumption holds, and the published lattice delta-k maps directly to W_hot: each of the four assemblies sees 0.22 when the blade is fully in. No conversion is needed.
- *What the model leaves out (my interpretation).* A real blade also raises absorption, which shortens the diffusion length of the rodded assembly. The model keeps D and Sigma_a and lowers only k-inf. This is consistent with using k-inf as the only rod input; the leakage effect is second order for a toy model.
- *Insertion.* No source tests a worth that is linear in insertion fraction (RES-LIT-001 section 4); this has not changed.

### 2.5 Are BOL lattice worths with gadolinia fair across a cycle?

- R46 reports an "increasing rod worth trend with burnup" at 40% void in all its 10x10 lattices "as the spectrum for all lattices become more thermal" (Sec. 3.2, Figure 9), and that "as enrichment increases, the blade worth decreases". Because the figure plots worth as negative, I read "increasing" as **growing in magnitude**; that is my reading, not R46's words. Gadolinia, while present, absorbs thermal neutrons and competes with the blade, so BOL-with-gadolinia lattices give values toward the low end of the cycle (my interpretation of the mechanism; R46 states only the trend).
- So the R8 values (BOL with gadolinia) are likely low compared with a cycle average, and the proposed 0.22 is not biased high. I could not read absolute worths from R46's figure, so I cannot say by how much.
- **Grade.** Moderate (one source for the burnup trend, R46, consistent with the void trend in R8 and R9).

## 3. Part 3: CPR-limited equivalent bundle power (AC-13, decision #5)

**Terms.** *Critical power* is the bundle power at which boiling transition starts, for the bundle's flow, pressure, inlet subcooling and power shapes. *CPR* (critical power ratio) = critical power / actual bundle power. *OLMCPR* is the operating limit on the minimum CPR in the core; *SLMCPR* is the safety limit. *MFLCPR* (maximum fraction of limiting CPR) = OLMCPR / CPR, taken at the most limiting bundle; MFLCPR = 1 means that bundle is at its operating limit.

**What the sources say.**
- OLMCPR is typically 1.2 to 1.5, "around 1.44" for GE-14-class fuel; SLMCPR about 1.07 [R30, Sec. 1.8.5.2 to 1.8.5.3]. A GNF mixed-core report gives SLMCPR 1.06 (two-loop) and 1.08 (single-loop) [R47, Sec. 1.0]; it gives no OLMCPR value.
- MFLCPR at full power: R30's sample core edit (99.6% power) shows a highest MFLCPR of 0.874, with the top ten from 0.833 to 0.874 [R30, Figure 1.8-18]. GNF's design margin target is MFLCPR 0.93 [R47, Table 5.2]. GE's hypothetical ESBWR design uses a 10% MCPR design margin [R48, Table 2-2, p. 10]. My reading: a 10% margin means the limiting bundle's CPR is at least 1.1 times the operating limit, so MFLCPR is at most about 1 / 1.1 = 0.91 (added in version 4.2, F-0270 item 8).
- Peak and average bundle powers: an AREVA table lists 17 BWRs from AREVA's operating-experience database (plants A to Q; seven of them, marked "(X)", are European plants for which AREVA currently does fuel licensing only), plus Monticello, "added for comparison purposes only, i.e., not in the Operating Experience database" [R49, Table 2-1, p. 2-2]. The 18 plants have 444 to 840 assemblies, several are uprated, average bundle power is 3.9 to 5.6 MWt and approximate peak bundle power 6.9 to 8.6 MWt. **I include Monticello in the statistics** (my choice: it is a US BWR reported in the same table on the same basis; its status concerns AREVA's database, not the data). With it: median peak 7.65 MWt, peak/average 1.48 to 1.78 (median 1.64). Without it (17 database plants): range unchanged, median peak 7.7 MWt, median peak/average 1.64 (Appendix B). R30 gives 4.31 MWt average for a BWR/4 (Table 1.8-1).
- R47, R48 and R49 are vendor licensing documents on the NRC docket (non-proprietary versions). I treat them as technical reports from recognised institutions, not as marketing. QA accepted this for these numbers at the Moderate grade (QA-CIT-002 section 4): they are primary sources for design data but not peer reviewed, docketing is not NRC endorsement of each value, and R47 and R48 come from the same vendor family.

**Back-calculation (my calculation, Appendix B).** If the CPR-limiting bundle is the peak-power bundle, and its critical power stays fixed as its power rises (same flow), then MFLCPR rises in proportion to its power. The power at which it reaches the limit (MFLCPR = 1) is

  P_lim = P_peak / MFLCPR  (equivalently P_lim = P_critical / OLMCPR).

With P_peak = 6.9 to 8.6 MWt and MFLCPR = 0.874 to 0.93:

| MFLCPR assumed | P_lim range (MWt) | P_lim at median peak 7.65 MWt | Peaking allowance P_lim / P_avg (median) |
|---|---|---|---|
| 0.874 (R30 sample) | 7.9 to 9.8 | 8.75 | 1.88 |
| 0.90 (mid; near R48's 10% margin) | 7.7 to 9.6 | 8.50 | 1.83 |
| 0.93 (R47 design target) | 7.4 to 9.2 | 8.23 | 1.77 |

*Basis of the 0.90 row (stated in version 4.2).* I chose 0.90 as a middle value between R30's sample (0.874) and R47's design target (0.93); their midpoint is 0.902. R48's 10% MCPR design margin, about MFLCPR 0.91, is consistent with it and is the third source behind the MFLCPR span, but it was not the stated basis of 0.90.

**Result.** A typical CPR-limited equivalent peak bundle power is **about 8.5 MWt (range about 7.4 to 9.8 MWt)**, or a peaking allowance over the average bundle of **about 1.8 (range about 1.6 to 2.0)**. Without Monticello the MFLCPR 0.90 median is 8.56 MWt instead of 8.50 MWt (8.6 rather than 8.5 at two figures); the range, the allowance (1.82 against 1.83) and the comparison with the model below do not change. The model's 9.0 MWt on a 4.6 MWt average is an allowance of 1.96: at the top of the range. At the model's 4.6 MWt average, the median allowance 1.83 would give about 8.4 MWt. I recommend nothing; 9.0 MWt stays unless Pete decides otherwise (decision #5).

*Which range is which (added in version 4.2, F-0268).* The headline range **7.4 to 9.8 MWt (7.42 to 9.84 in Appendix B) spans all three MFLCPR values**: its low end is the lowest peak at the highest MFLCPR (6.9 / 0.93 = 7.42) and its high end the highest peak at the lowest MFLCPR (8.6 / 0.874 = 9.84). At MFLCPR 0.90 alone the range is 7.67 to 9.56 MWt (7.7 to 9.6). The allowance range 1.6 to 2.0 (1.59 to 2.04) is the same kind of span (1.48 / 0.93 and 1.78 / 0.874); at MFLCPR 0.90 alone it is 1.65 to 1.98. CALC-005 Part B reproduces the Appendix B output, so the same reading applies to its numbers: a document that quotes 7.42 to 9.84 MWt next to the 0.90 median of 8.5 MWt should call it the range over MFLCPR 0.874 to 0.93.

**Assumptions and limits (my interpretation).**
- The peak-power bundle is assumed to be the CPR-limiting one. In practice the limiting bundle also depends on axial shape, local (R-factor) peaking and flow, so it is often near, not at, the peak-power bundle.
- Critical power is held fixed as bundle power rises. In a real hot bundle, more power means more two-phase pressure drop and less flow, so critical power falls a little; P_lim above is therefore slightly high.
- The peak powers in R49 are "approximate" design values, and the MFLCPR values are from other plants. Pairing them assumes a typical plant.
- I could not find a published critical power for a GE14 or GNF2 bundle at rated conditions, so I could not use the P_critical / OLMCPR form independently.

**Grade.** Moderate for OLMCPR (R30 alone; R47 gives no OLMCPR and is consistent with R30 through its SLMCPR only). Moderate for MFLCPR at full power (two sources: one sample edit and one design target). Moderate for peak and average bundle powers (one table: 17 database plants plus Monticello). Weak for the back-calculated 8.5 MWt (my calculation on paired typical values).

### 3.1 Cold shutdown margin value (added in version 4.2, F-0270 item 1)

RES-LIT-001 sec. 8 found the definition of shutdown margin (cold, xenon-free, highest-worth rod stuck out) in the technical specifications [R31, R32], but no source for a criterion of 0.01 delta-k. QA found two sources already in this reference list that give 1.0%. I re-read both on 2026-12-01 through a text-extraction fetch.

**What the sources say.**
- R47, sec. 5.2.2 (p. 62), says "Core design limits are provided in Table 5.1". Table 5.1 "Core Design Limits" (p. 64) lists "Cold Shutdown Margin - One Stuck Control Rod 1.0% Δk" and "Boron Injection Shutdown Margin 1.0% Δk". Table 5.2 "Core Design Margin Targets" (p. 64) gives a target of 1.3% Δk for the stuck-rod case. The List of Tables and the body text call the limits table Table 5.1. The caption printed above the table itself reads "Table 6.1", which is a misprint: Table 6.1 is the SLMCPR comparison in sec. 6 (p. 86 in the List of Tables). A reader who sees "Table 6.1" on p. 64 has found the right table.
- R48, sec. 2.2 "Cold Shutdown Margin" (p. 6, text only), says "it is typical to target a 1.0% CSDM for any time in the cycle". R48's own target value is redacted, and so is the "Cold Shutdown Margin" row of its Table 2-2 (p. 10). So the citation is to sec. 2.2, not to Table 2-2. R48 gives the 1.0% with no unit beyond the per cent.

**What I conclude (my interpretation).**
- A cold shutdown margin of 1.0% Δk, that is 0.01 delta-k, is a vendor core-design limit (R47) and a typical design target (R48). The model's 0.01 delta-k matches it. R47's unit, "% Δk", is the same kind of quantity as the model's delta-k; R48 gives no unit.
- It is not a technical-specification limit. The licensed values are lower: at least 0.38% delta-k/k by analysis or 0.28% by test [R32], or a plant value in the COLR [R31]. So 0.01 delta-k is a design value with margin above the licensed limit, not the licensed limit itself.
- R47 and R48 come from the same vendor family (GE / GNF). By the key in RES-LIT-001 sec. 1 they count as one source, not two independent ones.

**Verdict and grade.** Supports, for 0.01 delta-k as a vendor cold-shutdown-margin design limit. A document that wants to stress that it is not a licensed limit may write "Roughly supports"; the evidence is the same. Grade: **Moderate** (one vendor family; docketed vendor licensing documents, not peer reviewed). The earlier statement "no source gives 0.01 delta-k" no longer holds.

## 4. Negative results and disagreements

- **Nodal methods are not a speed-up at the same mesh.** R20 reports execution time cut by two orders of magnitude and R40 up to one order of magnitude in efficiency, against finite-difference methods [R20, Sec. 1.1; R40, abstract]. My reading (supported by R20's statement that nodal methods rival finite-difference accuracy on an assembly-size mesh) is that these comparisons are against fine-mesh finite differences of similar accuracy, not against assembly-mesh finite differences. At the same mesh, nodal methods cost more per solve and change the answer.
- **Published Krylov and Wielandt gains are not measured against Chebyshev-accelerated power iteration.** The Krylov gains in R38 and R39 are measured against unaccelerated power iteration. R37's space-dependent Wielandt gains are measured against a standard Wielandt shift, in 1D. R36 (the PARCS shift) and R43 (JFNK) give no such baseline in the parts I read. All are large sparse problems. Against a Chebyshev-accelerated power iteration on a dense, shared, tiny operator, my timings show little or no gain (Lanczos) or a loss (Wielandt).
- **Coarse-mesh error is larger on GA-like loadings than on the smooth benchmarks.** BM-07 suggests about 80 pcm; random heterogeneous loadings give 200 to 400 pcm and up to about 8% in node power (my estimate).
- **Blade worth depends on design era.** 8x8-era lattices (R9: Peach Bottom Type 6, GE-9) are about 0.05 delta-k higher than modern 9x9 and 10x10 lattices at the same void. A single value cannot match both.

## 5. Information needed: answered in version 2

The three items version 1 listed here were answered from the code (`ssga/bwr_toy.py` and the data files, read by the Team Lead for dispatch D-0005). I have not seen the code myself.

- **How the model applies blade worth.** Hot: every node of a rodded control cell gets k-inf_hot - W_hot x f, and each of the four assemblies takes the full reduction. Cold: every node except the stuck cell gets k-inf_cold - 0.16. *Effect:* the section 2.4 assumption holds; the lattice delta-k maps directly to W_hot. No value changes.
- **Dominance ratios and the Chebyshev scheme.** Uniform-core ratios hot 0.9270 / 0.9633 / 0.9720 and cold 0.9451 / 0.9729 / 0.9795 (240 / 560 / 764); bound beta = min(0.995, ratio + 0.03); warm starts in the Haling loop, rod search and predictor; flat starts for the cold shutdown-margin solves. Per-loading ratios on real loadings (CALC-002 item 4) had no results when I wrote this, so I did not use them. *Effect:* the timing cores are representative; the rank 1 gain on the 764 core is likely toward the lower end of its range; rank 4 applies only to the cold solves (section 1.5 note). No rank changes.
- **Which fuel the model represents.** The data name two made-up fuel types (A: 4.2 wt% U-235, 8 Gd rods; B: 3.6 wt%, 5 Gd rods; 0.18 tHM per assembly) and no lattice array. *Effect:* the hot worth range cannot be narrowed; 0.22 stays, with the range, and the choice between the all-design median and the modern-fuel range (0.19 to 0.23) is Pete's at the gate (section 2.3).

Nothing remains open from version 1.

## 6. New references (R35 onward)

This section holds R35 to R50. R1 to R34 are in RES-LIT-001 sec. 12. R50 was added in version 4.1; it was first cited in RES-PROV-SRC-001 section 4.

Access notes as in RES-LIT-001: [full], [partial], [abstract], [record].

- **[R35]** S. Børresen, "A simplified, coarse-mesh, three-dimensional diffusion scheme for calculating the gross power distribution in a boiling water reactor," *Nuclear Science and Engineering* 44(1), 37-43 (1971). doi:10.13182/NSE71-A18903. https://www.ans.org/pubs/journals/nse/article-18903/ [abstract] Foundational.
- **[R36]** T. Downar, Y. Xu, V. Seker, N. Hudson, *Theory Manual for the PARCS Kinetics Core Simulator Module*, PARCS v3.0, University of Michigan and U.S. NRC, draft 12/1/09. ADAMS ML101610117. https://www.nrc.gov/docs/ML1016/ML101610117.pdf [partial; Secs. 1 to 4.2]
- **[R37]** B. C. Yee, B. M. Kochunas, E. W. Larsen, Y. Xu, "Space-dependent Wielandt shifts for multigroup diffusion eigenvalue problems," *Nuclear Science and Engineering* 188(2), 140-159 (2017). doi:10.1080/00295639.2017.1350001. https://www.osti.gov/biblio/1565597 [abstract]
- **[R38]** J. S. Warsa, T. A. Wareing, J. E. Morel, J. M. McGhee, R. B. Lehoucq, "Krylov subspace iterations for the calculation of k-eigenvalues with SN transport codes," Nuclear Mathematical and Computational Sciences Conference, Gatlinburg, TN, April 6-11, 2003 (LANL). https://core.ac.uk/download/71328794.pdf [partial; Tables III to VI partly garbled in extraction]
- **[R39]** J. S. Warsa, T. A. Wareing, J. E. Morel, J. M. McGhee, R. B. Lehoucq, "Krylov subspace iterations for deterministic k-eigenvalue calculations," *Nuclear Science and Engineering* 147(1), 26-42 (2004). doi:10.13182/NSE04-1. https://www.ans.org/pubs/journals/nse/article-2416/ [abstract]
- **[R40]** A. F. Henry, R. N. Sims, *A Coarse-Mesh Nodal Diffusion Method Based on Response Matrix Considerations*, MIT Department of Nuclear Engineering, March 1977 (report based on R. N. Sims's doctoral thesis; thesis supervisor A. F. Henry). https://core.ac.uk/download/78054937.pdf [partial; abstract and Chapters 1 to 3; results tables not extracted; no report number on the title page. Author order as printed on the cover page, re-checked 2026-12-01; the thesis title page inside names Sims alone. The order changes no claim.]
- **[R41]** C. H. Adams, "Current trends in methods for neutron diffusion calculations," Argonne National Laboratory, prepared for the ANS Topical Meeting on Improved Methods for Analysis of Nuclear Systems, Tucson, AZ, March 28-30, 1977. https://scispace.com/pdf/current-trends-in-methods-for-neutron-diffusion-calculations-gzzkreks8r.pdf [partial; report number not legible] Dated, but describes practice that still governs (Chebyshev outer acceleration).
- **[R42]** S. B. Paixão, F. C. Silva, "Extending the nodal expansion method basis functions," International Nuclear Atlantic Conference (INAC 2021), virtual, 2021. https://inac2021.aben.com.br/resumos/R0051-1.pdf [full; conference paper; table column headers lost in extraction, so I matched values to the legend order]
- **[R43]** D. F. Gill, Y. Y. Azmy, "Newton's method for solving k-eigenvalue problems in neutron diffusion theory," *Nuclear Science and Engineering* 167(2), 141-153 (2011). doi:10.13182/NSE09-98. https://www.ans.org/pubs/journals/nse/article-11556/ [abstract]
- **[R44]** A. V. Knyazev, "Toward the optimal preconditioned eigensolver: locally optimal block preconditioned conjugate gradient method," *SIAM Journal on Scientific Computing* 23(2), 517-541 (2001). doi:10.1137/S1064827500366124 [record]
- **[R45]** E. Di Napoli, M. Berljafa, "Block iterative eigensolvers for sequences of correlated eigenvalue problems," *Computer Physics Communications* (2013), doi:10.1016/j.cpc.2013.06.017 (peer-reviewed journal version; DOI as given on the arXiv abstract page; I did not confirm volume and pages). Version read: arXiv:1206.3768 (AICES-2012/12-1), 2012, https://arxiv.org/pdf/1206.3768 [partial; I read the arXiv preprint, not the journal text; electronic-structure field, used only for the warm-start mechanism]
- **[R46]** R. Cumberland, R. Sweet, U. Mertyurek, R. Hall, W. A. Wieselquist, *Isotopic and Fuel Lattice Parameter Trends in Extended Enrichment and Higher Burnup LWR Fuel, Volume II: BWR Fuel*, ORNL/TM-2020/1835, Oak Ridge National Laboratory, March 2021. https://info.ornl.gov/sites/publications/Files/Pub149874.pdf [partial; Sec. 3.2 and Figure 9 caption and text; values not read from the figure]
- **[R47]** Global Nuclear Fuel - Americas, *Mixed Core Analysis Report (MCAR) for Hope Creek Reload 12 Cycle 13*, 0000-0029-7705-MCAR Rev. 0, April 2005 (attachment to PSEG letter LR-N05-0330). ADAMS ML053190242. https://www.nrc.gov/docs/ML0531/ML053190242.pdf [partial; Sec. 1.0; Sec. 5.2.2 with Table 5.1 "Core Design Limits" and Table 5.2 "Core Design Margin Targets", both p. 64 (the caption printed above Table 5.1 misreads "Table 6.1"; the List of Tables and the body text say 5.1); re-read 2026-12-01; vendor licensing document, non-proprietary version]
- **[R48]** GE Nuclear Energy, *Hypothetical ESBWR Core Design*, Rev. 1, Enclosure 2 to MFN 04-063, June 6, 2004. ADAMS ML041740135. https://www.nrc.gov/docs/ML0417/ML041740135.pdf [partial; Sec. 2.2 "Cold Shutdown Margin" (p. 6), Tables 2-2 (p. 10) and 4-1; re-read 2026-12-01; the cold-shutdown-margin values in sec. 2.2 and Table 2-2 are redacted; vendor licensing document]
- **[R49]** AREVA NP Inc., *Applicability of AREVA NP BWR Methods to Monticello*, ANP-3224NP Rev. 2, June 2013. ADAMS ML13200A190. https://www.nrc.gov/docs/ML1320/ML13200A190.pdf [partial; Table 2-1, p. 2-2: 17 operating-experience plants A to Q, seven marked "(X)" (fuel licensing only, Europe), plus Monticello for comparison only; re-read 2026-12-01; text extraction garbled the table layout, so column assignments are inferred from the headers; vendor licensing document]
- **[R50]** U.S. Department of Energy, *DOE Fundamentals Handbook: Nuclear Physics and Reactor Theory, Volume 2*, DOE-HDBK-1019/2-93, January 1993, Module 3 "Reactor Theory (Nuclear Parameters)", "Integral and Differential Control Rod Worth", pp. 51 to 53. OSTI ID 10144945. https://www.osti.gov/biblio/10144945 [partial; read through a text mirror of the handbook (nuclearpowertraining.tpub.com), used only as a lead to the DOE report; figures not shown. The OSTI record confirms the report number and title but lists no authors, no date and no full-text link. The cover date January 1993 is as QA read it on the DOE copy (QA-CIT-004); I did not see the cover. Locators: integral worth is defined on p. 51; differential worth, and its peak near the core centre, on p. 52. The sentence that integral worth is the sum of the differential worths falls on p. 52 in the text mirror I re-read on 2026-12-01 and on p. 53 in the DOE copy QA read; both copies have machine-extracted page markers, so I cite pp. 51 to 53.] Training handbook, not peer reviewed. Cited as context only: integral rod worth is the sum of the differential worths, which peak near the core centre, so a real rod's worth is not linear in its position (pp. 52 to 53). The S shape of the integral curve follows from that description; R50 shows it in a figure I did not see. Not a source for the model's linear-in-insertion rule, which stays "assumed, no published source found". First cited in RES-PROV-SRC-001 section 4 (added in version 4.1; locator and date corrected in version 4.2).

Also used: R8, R9, R18 to R23, R30 (RES-LIT-001 v2).

## 7. Proposed glossary entries

- **Chebyshev acceleration:** a way of combining successive power-iteration results so that the eigenvalue solve converges much faster; it needs an estimate of the dominance ratio.
- **Wielandt shift:** a change to the power iteration that subtracts part of the fission source from both sides, so each step converges faster but needs a harder linear solve.
- **Krylov eigensolver (Arnoldi, Lanczos, LOBPCG):** a method that finds the best eigenvector approximation from a growing set of repeated operator products; Lanczos is the version for symmetric problems.
- **Nodal method (NEM, ANM):** a solver that represents the flux shape inside each assembly-size node with polynomials or analytic functions, giving near-fine-mesh accuracy with one node per assembly.
- **Critical power:** the bundle power at which boiling transition begins on the fuel rods, for the bundle's flow and conditions.
- **CPR, MCPR, OLMCPR, SLMCPR:** critical power ratio (critical power over actual power); its minimum over the core; the operating limit on that minimum; the safety limit.
- **MFLCPR:** maximum fraction of limiting CPR, the operating limit divided by the bundle's CPR, at the most limiting bundle; 1.0 means at the limit.
- **Peaking allowance (bundle power):** the ratio of a bundle power limit to the core-average bundle power.
- **Control cell:** the 2 x 2 block of assemblies around one cruciform control blade. In the model, every assembly of a rodded control cell takes the full blade worth (added in version 2).
- **Chebyshev bound (beta):** the assumed upper limit on the dominance ratios of the loadings being solved; Chebyshev acceleration is tuned for error modes up to this value and slows for a loading whose dominance ratio is higher (added in version 2).
- **Timing ratio:** a method's wall time for one population divided by the Chebyshev flat-start time from the same run. It can change by a factor of 2 to 3 between quiet runs, so only its direction is used, to rank methods (added in version 4; wording as proposed by QA in QA-RERUN-CALC-005).
- **Step ratio:** the number of iteration steps one method or setting needs divided by the number another needs. It is the same in every run for given inputs, but the time saved need not follow it (added in version 4).
- **Docketed vendor licensing document:** a report a fuel or reactor vendor submits to the NRC for a licensing action, filed in ADAMS; the non-proprietary version is public. A primary source for design data, but not peer reviewed and not an NRC endorsement of each value (proposed by QA in QA-CIT-002; added in version 2).

## Appendix A: Solver timing and coarse-mesh error scripts (my estimates)

Run each with `python3 -I <script>` (numpy and scipy only). Outputs in section 1 come from `solver_timing.py 14 200 1` and `solver_timing.py 8 200 2`, `cheb_sigma.py <folder holding solver_timing.py>`, and `coarse_error.py`, on 2026-12-01 (numpy 2.5.3, scipy 1.18.1, Python 3.13). Timings vary between runs and machines; iteration counts and errors are reproducible for a given seed. The BLAS thread count of that run was not recorded: the scripts neither set nor print it (added in version 3, F-0101). To control it in a rerun, set `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS` and `MKL_NUM_THREADS` before numpy is imported, as CALC-005 does.

**`solver_timing.py`**

```python
"""Timing and accuracy sketch of batched one-group eigensolvers (RES-LIT-002, Appendix A).

Builds a square quarter core (mirror on the inner faces, albedo on the outer faces,
mesh-centred finite differences, one node per assembly, half-node albedo term), then
solves A phi = (1/k) F_p phi for a population of P random loadings (F_p = diag(kinf_p Sa))
with several eigensolvers that keep the same discretisation. Reports wall time per
population solve, iterations, and the error in k and node power against a dense
symmetric eigensolver reference.

Run: python3 -I solver_timing.py [N] [P] [seed]
Needs numpy and scipy only. All numbers are the Researcher's own estimates on one machine;
the geometry is a square N x N quarter core, not the model's actual core outline.
"""
import sys
import time
import numpy as np
import scipy.linalg as sla
import scipy.sparse as sp
import scipy.sparse.linalg as spla

H, D, SA, BETA = 15.24, 1.3, 0.013, 0.85
G = (1 - BETA) / (2 * (1 + BETA))
TOL = 1e-6


def build_A(N):
    """Return the dense n x n loss operator (per unit volume) for an N x N quarter core."""
    n = N * N
    c = D / H**2
    gb = (G * (2 * D / H) / (2 * D / H + G)) / H     # half-node albedo leakage
    A = np.zeros((n, n))
    for i in range(N):
        for j in range(N):
            p = i * N + j
            A[p, p] += SA
            for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                ii, jj = i + di, j + dj
                if 0 <= ii < N and 0 <= jj < N:
                    A[p, p] += c
                    A[p, ii * N + jj] -= c
                elif ii == N or jj == N:                    # outer face: albedo
                    A[p, p] += gb
                # ii or jj == -1: mirror, no leakage
    return A


def loadings(N, P, rng):
    """Random heterogeneous loadings: kinf uniform in 0.95..1.25; 15% of nodes lowered by 0.16 x U(0.2, 1) (partly rodded)."""
    k = rng.uniform(0.95, 1.25, size=(P, N * N))
    rod = rng.random((P, N * N)) < 0.15
    k[rod] -= 0.16 * rng.uniform(0.2, 1.0, size=rod.sum())
    return k


def ref_eigh(A, kinf):
    """Reference: dense symmetric eigensolver on S = F^1/2 A^-1 F^1/2 (batched, all modes)."""
    Ainv = np.linalg.inv(A)
    s = np.sqrt(kinf * SA)
    S = s[:, :, None] * Ainv[None] * s[:, None, :]
    w, v = np.linalg.eigh(S)
    k = w[:, -1]
    phi = np.abs(v[:, :, -1]) / s                      # back to flux
    dr = w[:, -2] / w[:, -1]
    return k, phi, dr


def power(phi_w, kinf, cheb=True, sigma=None, warm=None):
    """Batched power iteration x <- A^-1 F x with optional Chebyshev (interval [0, sigma])."""
    P, n = kinf.shape
    f = kinf * SA
    x = np.ones((P, n), dtype=kinf.dtype) if warm is None else warm.astype(kinf.dtype)
    x /= np.linalg.norm(x, axis=1, keepdims=True)
    k = np.ones(P)
    xm1 = None
    it = 0
    if cheb:
        gam, c = 2 / sigma, sigma / 2
        z0 = (2 - sigma) / sigma
        tm1, t = 1.0, z0
    while True:
        it += 1
        y = (x * f) @ phi_w                             # A^-1 symmetric: (A^-1 F x)^T = x^T F A^-1
        knew = np.einsum('pi,pi->p', y, x * f) / np.einsum('pi,pi->p', x, x * f)  # Rayleigh quotient
        By = y / knew[:, None]
        if cheb and it > 3:
            if xm1 is None:
                xn = gam * (By - c * x) / z0
                tm1, t = 1.0, z0
            else:
                tn = 2 * z0 * t - tm1
                xn = (2 * t / tn) * gam * (By - c * x) - (tm1 / tn) * xm1
                tm1, t = t, tn
            xm1 = x
        else:
            xn = By
        nrm = np.linalg.norm(xn, axis=1, keepdims=True)
        xn_n = xn / nrm
        dx = np.abs(xn_n - x / np.linalg.norm(x, axis=1, keepdims=True)).max()
        if xm1 is not None:
            xm1 = xm1 / nrm
        x = xn_n
        dk = np.abs(knew - k).max()
        k = knew
        if (dx < TOL and dk < TOL) or it > 2000:
            break
    return k, np.abs(x), it


def lanczos(Ainv, kinf, m=30, warm=None):
    """Batched Lanczos (full reorthogonalisation) on S = F^1/2 A^-1 F^1/2, m steps, Ritz value."""
    P, n = kinf.shape
    s = np.sqrt(kinf * SA)
    q = (np.ones((P, n)) if warm is None else warm * s)
    q /= np.linalg.norm(q, axis=1, keepdims=True)
    Q = np.zeros((P, m, n)); al = np.zeros((P, m)); be = np.zeros((P, m))
    Q[:, 0] = q
    for j in range(m):
        w = ((Q[:, j] * s) @ Ainv) * s
        al[:, j] = np.einsum('pi,pi->p', w, Q[:, j])
        # full reorthogonalisation (twice) against the basis so far
        for _ in range(2):
            w -= np.einsum('pj,pjn->pn', np.einsum('pjn,pn->pj', Q[:, :j + 1], w), Q[:, :j + 1])
        if j + 1 < m:
            be[:, j] = np.linalg.norm(w, axis=1)
            Q[:, j + 1] = w / be[:, j:j + 1]
    T = np.zeros((P, m, m))
    idx = np.arange(m)
    T[:, idx, idx] = al
    T[:, idx[:-1], idx[1:]] = be[:, :-1]
    T[:, idx[1:], idx[:-1]] = be[:, :-1]
    w, v = np.linalg.eigh(T)
    y = np.einsum('pjn,pj->pn', Q, v[:, :, -1])
    return w[:, -1], np.abs(y) / s


def wielandt_rqi(A, kinf, k0, its=3):
    """Shifted inverse (Rayleigh-quotient) iteration with a new LU per loading per step."""
    P, n = kinf.shape
    f = kinf * SA
    x = np.ones((P, n)); lam = 1 / k0
    for _ in range(its):
        M = A[None] - lam[:, None, None] * (np.eye(n)[None] * f[:, None, :])
        y = np.linalg.solve(M, (x * f)[:, :, None])[:, :, 0]
        y /= np.linalg.norm(y, axis=1, keepdims=True)
        lam = np.einsum('pi,ij,pj->p', y, A, y) / np.einsum('pi,pi->p', y, y * f)
        x = y
    return 1 / lam, np.abs(x)


def errs(k, phi, kref, phiref, kinf):
    """Max |dk| in pcm and max node power error in percent (power = kinf Sa phi, mean 1)."""
    def pw(ph):
        p = kinf * ph
        return p / p.mean(axis=1, keepdims=True)
    return np.abs(k - kref).max() * 1e5, (np.abs(pw(phi) - pw(phiref)) / pw(phiref)).max() * 100


def tm(fn, rep=3):
    """Best wall time of rep calls and the last result."""
    best = 1e9
    for _ in range(rep):
        t0 = time.perf_counter(); r = fn(); best = min(best, time.perf_counter() - t0)
    return best, r


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    P = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    rng = np.random.default_rng(int(sys.argv[3]) if len(sys.argv) > 3 else 1)
    A = build_A(N); n = N * N
    Ainv = np.linalg.inv(A)
    kinf = loadings(N, P, rng)
    t_ref, (kref, phiref, dr) = tm(lambda: ref_eigh(A, kinf), 1)
    _, _, dr_u = ref_eigh(A, np.full((1, n), 1.1))
    sig = dr_u[0] + 0.03
    print(f"N={N} n={n} P={P}  uniform DR={dr_u[0]:.4f}  population DR range {dr.min():.4f}..{dr.max():.4f}")
    print(f"{'method':44} {'time/pop (s)':>12} {'us/solve':>9} {'iters':>6} {'dk pcm':>9} {'dP %':>9}")
    def row(name, t, it, k, phi):
        ek, ep = errs(k, phi, kref, phiref, kinf)
        print(f"{name:44} {t:12.4f} {t / P * 1e6:9.1f} {str(it):>6} {ek:9.2e} {ep:9.2e}")
    row("dense eigh, all modes (batched)", t_ref, '-', kref, phiref)
    # subset eigh per loading (MRRR, one eigenpair)
    def sub():
        s = np.sqrt(kinf * SA); ks = []; ps = []
        for p in range(P):
            S = s[p][:, None] * Ainv * s[p][None]
            w, v = sla.eigh(S, subset_by_index=[n - 1, n - 1], driver='evr')
            ks.append(w[0]); ps.append(np.abs(v[:, 0]) / s[p])
        return np.array(ks), np.array(ps)
    t, (k, phi) = tm(sub, 1); row("dense eigh, one pair per loading (evr loop)", t, '-', k, phi)
    t, (k, phi, it) = tm(lambda: power(Ainv, kinf, cheb=False)); row("power, dense A^-1, unaccelerated", t, it, k, phi)
    t, (k, phi, it) = tm(lambda: power(Ainv, kinf, cheb=True, sigma=sig)); row("power + Chebyshev (DR_u+0.03), flat start", t, it, k, phi)
    # warm start: exact solution of a nearby loading (kinf perturbed by 0.005 per node, as between Haling passes)
    _, warm, _ = ref_eigh(A, kinf + 0.005 * rng.standard_normal(kinf.shape))
    t, (k, phi, it) = tm(lambda: power(Ainv, kinf, cheb=True, sigma=sig, warm=warm)); row("power + Chebyshev, warm start (nearby loading)", t, it, k, phi)
    t, (k, phi, it) = tm(lambda: power(Ainv, kinf, cheb=False, warm=warm)); row("power unaccelerated, warm start", t, it, k, phi)
    t, (k, phi, it) = tm(lambda: power(Ainv.astype(np.float32), kinf.astype(np.float32), cheb=True, sigma=np.float32(sig))); row("power + Chebyshev, float32", t, it, k, phi)
    for m in (12, 20, 25, 30):
        t, (k, phi) = tm(lambda: lanczos(Ainv, kinf, m)); row(f"Lanczos m={m}, flat start", t, m, k, phi)
    for m in (6, 10, 15):
        t, (k, phi) = tm(lambda: lanczos(Ainv, kinf, m, warm=warm)); row(f"Lanczos m={m}, warm start", t, m, k, phi)
    t, (k, phi) = tm(lambda: wielandt_rqi(A, kinf, kref * (1 + 0.003 * rng.standard_normal(P)), 3), 1)
    row("Rayleigh-quotient (Wielandt) iter, 3 LU/loading", t, 3, k, phi)
    # sparse LU of A once, power iteration with P right-hand sides per step (unaccelerated count)
    As = sp.csc_matrix(A); lu = spla.splu(As)
    def sparse_pi(maxit=60):
        f = kinf * SA; x = np.ones((P, n))
        for _ in range(maxit):
            x = lu.solve((x * f).T).T
            x /= np.linalg.norm(x, axis=1, keepdims=True)
        return x
    t, _ = tm(lambda: sparse_pi(60), 1)
    t_d, _ = tm(lambda: [((np.ones((P, n)) * kinf) @ Ainv) for _ in range(60)], 1)
    print(f"60 sweeps: sparse LU solves {t:.4f} s vs dense A^-1 GEMM {t_d:.4f} s")


if __name__ == "__main__":
    main()
```

**`cheb_sigma.py`**

```python
"""Sensitivity of Chebyshev iteration count to the dominance-ratio bound (RES-LIT-002 App. A)."""
import sys, numpy as np
sys.path.insert(0, sys.argv[1])
import solver_timing as st
for N in (8, 14):
    rng = np.random.default_rng(1)
    A = st.build_A(N); Ainv = np.linalg.inv(A); kinf = st.loadings(N, 200, rng)
    kref, phiref, dr = st.ref_eigh(A, kinf)
    _, _, dru = st.ref_eigh(A, np.full((1, N*N), 1.1))
    print(f"N={N}: uniform DR {dru[0]:.4f}, population max {dr.max():.4f}")
    for sig in sorted({round(dr.max()+0.003,4), round(dr.max()+0.01,4), round(dru[0]+0.01,4), round(dru[0]+0.03,4), 0.999}):
        k, phi, it = st.power(Ainv, kinf, cheb=True, sigma=sig)
        ek, ep = st.errs(k, phi, kref, phiref, kinf)
        print(f"  sigma={sig:.4f}: iters {it:4d}  dk {ek:.1e} pcm  dP {ep:.1e} %")
```

**`coarse_error.py`**

```python
"""One-node-per-assembly FD error in k and assembly power for heterogeneous 2D loadings
(RES-LIT-002, Appendix A). Square N x N quarter core, hot constants, albedo 0.85;
each assembly split into m x m sub-nodes; reference = Richardson extrapolation of m = 4, 8.
Run: python3 -I coarse_error.py   (numpy, scipy)."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spla
H, D, SA, G = 15.24, 1.3, 0.013, 0.15 / 3.7

def solve(kinf_asm, N, m):
    """k and assembly-power map for sub-mesh m (sparse shift-invert eigensolve)."""
    M = N * m; h = H / m; c = D / h**2; gb = (G * (2*D/h) / (2*D/h + G)) / h
    kin = np.kron(kinf_asm.reshape(N, N), np.ones((m, m))).ravel()
    rows, cols, vals = [], [], []
    for i in range(M):
        for j in range(M):
            p = i*M + j; d = SA
            for di, dj in ((1,0),(-1,0),(0,1),(0,-1)):
                ii, jj = i+di, j+dj
                if 0 <= ii < M and 0 <= jj < M:
                    d += c; rows.append(p); cols.append(ii*M+jj); vals.append(-c)
                elif ii == M or jj == M:
                    d += gb
            rows.append(p); cols.append(p); vals.append(d)
    A = sp.csc_matrix((vals, (rows, cols)), shape=(M*M, M*M))
    F = sp.diags(kin * SA)
    w, v = spla.eigsh(F, k=1, M=A, which='LA')     # F x = k A x -> largest k
    phi = np.abs(v[:, 0]); pw = (kin * phi).reshape(N, m, N, m).sum(axis=(1, 3)).ravel()
    return w[0], pw / pw.mean()

rng = np.random.default_rng(7)
N = 8
cases = {"uniform 1.10": np.full(N*N, 1.10),
         "checkerboard 1.20/1.00": np.array([1.20 if (i+j) % 2 == 0 else 1.00 for i in range(N) for j in range(N)])}
for s in range(3):
    k = rng.uniform(0.95, 1.25, N*N); rod = rng.random(N*N) < 0.15; k[rod] -= 0.16
    cases[f"random #{s+1} (0.95..1.25, 15% rodded -0.16)"] = k
print(f"{'case':44} {'m':>2} {'k':>10} {'dk pcm':>8} {'max dP %':>9} {'rms dP %':>9}")
for name, kv in cases.items():
    res = {m: solve(kv, N, m) for m in (1, 2, 4, 8)}
    kref = (4*res[8][0] - res[4][0]) / 3
    pref = (4*res[8][1] - res[4][1]) / 3
    for m in (1, 2, 4):
        k, p = res[m]; e = (p - pref) / pref * 100
        print(f"{name:44} {m:>2} {k:10.6f} {(k-kref)*1e5:8.1f} {np.abs(e).max():9.2f} {np.sqrt((e**2).mean()):9.2f}")
```

**Output of `coarse_error.py`**

```
case                                          m          k   dk pcm  max dP %  rms dP %
uniform 1.10                                  1   1.077323      6.3      0.17      0.05
uniform 1.10                                  2   1.077276      1.6      0.04      0.01
uniform 1.10                                  4   1.077264      0.4      0.01      0.00
checkerboard 1.20/1.00                        1   1.081346    217.3      2.89      2.15
checkerboard 1.20/1.00                        2   1.079810     63.7      0.77      0.63
checkerboard 1.20/1.00                        4   1.079347     17.5      0.21      0.17
random #1 (0.95..1.25, 15% rodded -0.16)      1   1.076306    398.3      7.24      3.54
random #1 (0.95..1.25, 15% rodded -0.16)      2   1.073379    105.6      1.98      0.93
random #1 (0.95..1.25, 15% rodded -0.16)      4   1.072593     27.0      0.51      0.24
random #2 (0.95..1.25, 15% rodded -0.16)      1   1.072786    294.9      5.76      2.94
random #2 (0.95..1.25, 15% rodded -0.16)      2   1.070631     79.4      1.49      0.79
random #2 (0.95..1.25, 15% rodded -0.16)      4   1.070042     20.5      0.38      0.20
random #3 (0.95..1.25, 15% rodded -0.16)      1   1.050981    337.9      7.60      3.35
random #3 (0.95..1.25, 15% rodded -0.16)      2   1.048489     88.7      2.06      0.88
random #3 (0.95..1.25, 15% rodded -0.16)      4   1.047828     22.6      0.53      0.22
```

## Appendix B: Hot worth interpolation and CPR back-calculation (my calculation)

Run with `python3 -I worth_cpr.py` (standard library only). Inputs are the published values quoted in sections 2 and 3. Version 2 labels the R49 rows and prints the CPR statistics with and without Monticello (F-0053); the worth part and the 18-plant lines are unchanged from version 1.

*Version 4.2 (F-0269).* The R9 inputs are now the worths from R9's six-figure eigenvalues, at four decimals (versions 1 to 4.1 used three). All four R9 lattice results change at the fourth decimal, and two of them also at the third: Peach Bottom Type 6 0.2729 to 0.2730, GE-9 0.2762 to 0.2767, GE-14 0.1876 to 0.1880, GE-14 with vanished rods 0.2167 to 0.2165. The median stays 0.2239; the mean moves from 0.2335 to 0.2337. The CPR lines are unchanged. CALC-005 Part B still runs the three-decimal inputs until the M5 calculation rerun; its median is the same.

*Version 4.3 (F-0276 item 2).* A second block, below the main script and run on its own (`python3 -I` on that block; standard library only), computes the R9 worths at 45% void directly from the six-figure Serpent eigenvalues of Tables 22 to 25, with the same linear interpolation. It answers the rounding tie on GE-14 with vanished rods: 0.21648, so 0.216. The main script keeps its four-decimal inputs; its output is unchanged.

*Reading the CPR output (version 4.2, F-0268).* Each MFLCPR line prints the P_lim range for that MFLCPR alone. The headline range 7.42 to 9.84 MWt is the span over all three lines (lowest value of the 0.93 line to highest value of the 0.874 line); the allowance span 1.59 to 2.04 is formed the same way.

```python
"""RES-LIT-002 Appendix B: hot blade worth at 45% void and CPR-equivalent bundle power."""
import statistics as st
# Blade worth, delta k-inf (uncontrolled - controlled), from R8 Table 3 and R9 Tables 22-25.
r8 = {"GE11 CASMO": (0.2153, 0.2408), "GE11 VIM": (0.2183, 0.2426),
      "SPC 9x9 CASMO": (0.2221, 0.2505), "SPC 9x9 VIM": (0.2221, 0.2505)}      # 40%, 70% void
# R9: k(uncontrolled) - k(controlled) from the six-figure Serpent eigenvalues, kept to four decimals (v4.2).
r9 = {"Peach Bottom Type 6 (8x8)": (0.2661, 0.3213), "GE-9": (0.2725, 0.3062),
      "GE-14": (0.1864, 0.1990), "GE-14 vanished rods": (0.2148, 0.2286)}       # 40%, 80% void
w45 = {}
for k, (a, b) in r8.items():
    w45[k] = a + (b - a) * 5 / 30
for k, (a, b) in r9.items():
    w45[k] = a + (b - a) * 5 / 40
for k, v in w45.items():
    print(f"{k:28} {v:.4f}")
lat = {"GE11": (w45["GE11 CASMO"] + w45["GE11 VIM"]) / 2, "SPC 9x9": (w45["SPC 9x9 CASMO"] + w45["SPC 9x9 VIM"]) / 2,
       **{k: w45[k] for k in r9}}
vals = sorted(lat.values())
print("per lattice:", {k: round(v, 4) for k, v in lat.items()})
print(f"min {min(vals):.4f} max {max(vals):.4f} median {st.median(vals):.4f} mean {st.mean(vals):.4f}")
# Curvature check on R8 0/40/70: linear 40->70 vs quadratic through 0/40/70 at 45%
r8_0 = {"GE11 CASMO": 0.1870, "GE11 VIM": 0.1886, "SPC 9x9 CASMO": 0.1924, "SPC 9x9 VIM": 0.1934}
for k, (a, b) in r8.items():
    y0 = r8_0[k]; x = 45
    q = y0*(x-40)*(x-70)/((0-40)*(0-70)) + a*(x-0)*(x-70)/((40-0)*(40-70)) + b*(x-0)*(x-40)/((70-0)*(70-40))
    print(f"{k:16} linear {w45[k]:.4f} quadratic {q:.4f} diff {q-w45[k]:+.4f}")
# CPR: ANP-3224NP Rev. 2 Table 2-1 (avg, approximate peak MWt/FA). Rows A to Q are the 17 plants of
# AREVA's operating-experience database (C, G, H, I, J, K, L marked "(X)": fuel licensing only, Europe);
# the last row is Monticello, "added for comparison purposes only, i.e., not in the Operating Experience database".
# Monticello is a US BWR reported on the same basis, so I keep it in the statistics (18 plants) and
# print the 17-plant database-only sensitivity as well.
t21 = [(4.4,7.2),(4.4,7.4),(4.3,7.3),(4.4,7.5),(5.0,8.0),(4.1,7.3),(4.3,7.6),(4.7,8.0),(4.9,8.1),(5.2,7.8),
       (5.6,8.6),(3.9,6.9),(5.0,7.7),(4.9,7.7),(4.6,7.2),(5.2,8.0),(5.2,7.7),(4.1,7.3)]   # A..Q, Monticello
for label, rows in (("18 plants (with Monticello)", t21), ("17 database plants (without Monticello)", t21[:17])):
    pk = [p for a, p in rows]; rat = [p / a for a, p in rows]
    print(f"{label}: peak MWt {min(pk)}..{max(pk)} median {st.median(pk)}; "
          f"peak/avg {min(rat):.2f}..{max(rat):.2f} median {st.median(rat):.2f}")
    for f in (0.874, 0.90, 0.93):
        print(f"  MFLCPR {f}: P_lim = peak/MFLCPR -> {min(pk)/f:.2f}..{max(pk)/f:.2f}, median {st.median(pk)/f:.2f} MWt;"
              f" allowance {min(rat)/f:.2f}..{max(rat)/f:.2f}, median {st.median(rat)/f:.2f}; x4.6 MWt -> {4.6*st.median(rat)/f:.2f}")
print("model allowance 9.0/4.6 =", round(9.0/4.6, 3))
```

**Output**

```
GE11 CASMO                   0.2195
GE11 VIM                     0.2223
SPC 9x9 CASMO                0.2268
SPC 9x9 VIM                  0.2268
Peach Bottom Type 6 (8x8)    0.2730
GE-9                         0.2767
GE-14                        0.1880
GE-14 vanished rods          0.2165
per lattice: {'GE11': 0.2209, 'SPC 9x9': 0.2268, 'Peach Bottom Type 6 (8x8)': 0.273, 'GE-9': 0.2767, 'GE-14': 0.188, 'GE-14 vanished rods': 0.2165}
min 0.1880 max 0.2767 median 0.2239 mean 0.2337
GE11 CASMO       linear 0.2195 quadratic 0.2193 diff -0.0003
GE11 VIM         linear 0.2223 quadratic 0.2222 diff -0.0001
SPC 9x9 CASMO    linear 0.2268 quadratic 0.2265 diff -0.0004
SPC 9x9 VIM      linear 0.2268 quadratic 0.2264 diff -0.0004
18 plants (with Monticello): peak MWt 6.9..8.6 median 7.65; peak/avg 1.48..1.78 median 1.64
  MFLCPR 0.874: P_lim = peak/MFLCPR -> 7.89..9.84, median 8.75 MWt; allowance 1.69..2.04, median 1.88; x4.6 MWt -> 8.66
  MFLCPR 0.9: P_lim = peak/MFLCPR -> 7.67..9.56, median 8.50 MWt; allowance 1.65..1.98, median 1.83; x4.6 MWt -> 8.41
  MFLCPR 0.93: P_lim = peak/MFLCPR -> 7.42..9.25, median 8.23 MWt; allowance 1.59..1.91, median 1.77; x4.6 MWt -> 8.14
17 database plants (without Monticello): peak MWt 6.9..8.6 median 7.7; peak/avg 1.48..1.78 median 1.64
  MFLCPR 0.874: P_lim = peak/MFLCPR -> 7.89..9.84, median 8.81 MWt; allowance 1.69..2.04, median 1.87; x4.6 MWt -> 8.61
  MFLCPR 0.9: P_lim = peak/MFLCPR -> 7.67..9.56, median 8.56 MWt; allowance 1.65..1.98, median 1.82; x4.6 MWt -> 8.36
  MFLCPR 0.93: P_lim = peak/MFLCPR -> 7.42..9.25, median 8.28 MWt; allowance 1.59..1.91, median 1.76; x4.6 MWt -> 8.09
model allowance 9.0/4.6 = 1.957
```

**Eigenvalue block (version 4.3, F-0276 item 2)**

```python
# Version 4.3 (F-0276 item 2): R9 worths at 45% void from the six-figure Serpent eigenvalues themselves.
# k_serp from R9 Tables 22-25 (pp. 34, 37, 41, 45): (uncontrolled, controlled) at 40% and at 80% void.
r9_k = {"Peach Bottom Type 6 (8x8)": ((1.083620, 0.817562), (1.042600, 0.721281)),
        "GE-9": ((1.069030, 0.796580), (1.036350, 0.730167)),
        "GE-14": ((0.971401, 0.785002), (0.947437, 0.748449)),
        "GE-14 vanished rods": ((0.966607, 0.751855), (0.942449, 0.713857))}
for k, ((u40, c40), (u80, c80)) in r9_k.items():
    a, b = u40 - c40, u80 - c80                      # worth = uncontrolled - controlled
    w = a + (b - a) * 5 / 40                         # same linear interpolation as above
    print(f"{k:28} w40 {a:.6f} w80 {b:.6f} w45 {w:.6f} = {w:.5f} -> {w:.3f}")
```

**Output**

```
Peach Bottom Type 6 (8x8)    w40 0.266058 w80 0.321319 w45 0.272966 = 0.27297 -> 0.273
GE-9                         w40 0.272450 w80 0.306183 w45 0.276667 = 0.27667 -> 0.277
GE-14                        w40 0.186399 w80 0.198988 w45 0.187973 = 0.18797 -> 0.188
GE-14 vanished rods          w40 0.214752 w80 0.228592 w45 0.216482 = 0.21648 -> 0.216
```
