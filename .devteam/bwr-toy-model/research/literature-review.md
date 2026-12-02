---
id: RES-LIT-001
type: literature-review
author_role: researcher
milestone: M2.5
version: 3.2
status: draft
owner: team
inputs: [BRIEF-001, D-0002, D-0004, D-0005, QA-CIT-002, F-0006, F-0007, F-0008, F-0009, F-0010, F-0011, F-0012, F-0054, D-0018, F-0269, F-0270, QA-CIT-004, F-0313, D-0025]
visible_to: [team-lead, liaison, architect, researcher, writer, test-engineer, qa-reviewer]
---

# Literature review: toy BWR core model (bwr-toy-model)

## Change note (version 3.2, minor, dispatch D-0025, 2026-12-02)

I fixed F-0313. Sections 5 and 9 described the model's gadolinium burnout exposure (`fuel_types.<T>.E_bo`, the "gadolinia break point") as "about 10 to 15 GWd/t". The data hold 12.0 GWd/t for fuel type A and 9.0 GWd/t for type B (Team Lead's triage note on F-0313, D-0025; I have not seen the data files). Both are assumed values. Both sentences now state the two data values. No source, verdict or grade changed: the evidence (R11, R13) supports a peak below about 20 GWd/MTU, and both values meet that.

"About 10 to 15 GWd/t" was the earlier description of the model's value, not a published range. No source I read gives 10 to 15 GWd/t. I keep it only as a note on the old wording. The published range is "below about 20 GWd/MTU, depending on loading".

| Finding | Where | Change |
|---|---|---|
| F-0313 | Sec. 5, "What I conclude", second bullet | Now states 12.0 GWd/t (type A) and 9.0 GWd/t (type B), assumed, both inside the published range (below about 20 GWd/MTU). |
| F-0313 | Sec. 9, gadolinia break point row | Input renamed from "about 10 to 15 GWd/t" to the two data values, marked assumed; basis says no source gives 9.0 or 12.0 themselves. Verdict (Roughly supports) and grade (Moderate) unchanged. |

The companion addendum (RES-LIT-002) is now version 4.4, and RES-PROV-SRC-001 is now version 1.1 (its row 10 carries the same change).

## Change note (version 3.1, minor, dispatch D-0018, 2026-12-01)

I fixed my item in F-0269 and my items in F-0270 (QA-CIT-004). No value, verdict or grade in section 9 changed; those rows changed only in which sources they cite. One grade in the body of section 5 changed (see the R12 row). I re-checked R17, R29, R47 and R48 on 2026-12-01 through a text-extraction fetch.

| Finding | Where | Change |
|---|---|---|
| F-0269 item 2; F-0270 item 3 | Secs. 4 and 10 | R9 has no cold 2D lattice case, so it cannot show that worth is lowest cold. The sentence now reads: "Both R8 and R9 show that blade worth rises with void; R8 also shows that it is lowest cold." Sec. 10 says the same. |
| F-0270 item 2 | Secs. 3 and 9 (albedo row) | The statement that modern codes model the reflector explicitly, with reflector constants from lattice calculations that include the nearby fuel, is now cited to R16 alone. R17 does not use the word "reflector"; it covers fuel-lattice branches only. Its use for the void branches (secs. 5 and 9) is correct and stays. |
| F-0270 item 6 (R12) | Secs. 5 and 9 (gadolinia row) | The single peak and near-linear fall are now cited to R11 and R13, with R12 described as consistent. R12 is cited for the void effect, which it states. Without R12, the sec. 5 grade for the peak below 20 GWd/MTU goes from "moderate to strong" to Moderate (R13 is not peer reviewed); the matching section 9 row was already Moderate. |
| F-0270 item 6 (R29) | Secs. 3, 7.1, 9 and 10 | "Fitted to plant data" is now attributed to R28 alone. R29 (an abstract) only identifies FLARE as a GE method for core reactivity and power distribution. "One node per assembly" for FLARE-type simulators is now marked as my description; neither R28 nor R29, as I read them, says it. |
| F-0270 item 1 | Sec. 8 | A pointer to RES-LIT-002 sec. 3.1 (version 4.2): R47 Table 5.1 and R48 sec. 2.2 give a 1.0% cold shutdown margin as a vendor design limit or target. |
| F-0270 item 7 | Sec. 12, closing note | It now says that R35 to R50 are in RES-LIT-002 sec. 6, with R50 added there in version 4.1. |

The companion addendum (RES-LIT-002) is now version 4.2. RES-PROV-SRC-001 carries some of the same sentences; see F-0277.

## Change note (version 3, dispatch D-0005, 2026-12-01)

I applied QA's polish fix F-0054 (QA-CIT-002). Section 5, first bullet: the statement that reactivity falls linearly with burnup is now attributed to R4 only; R2 and R3 are described as applying the linear reactivity model. No grade, value or row in section 9 changed. The companion addendum (RES-LIT-002) is now version 2.

## Change note (version 2, dispatch D-0004, 2026-12-01)

I applied the QA citation fixes in findings F-0006 to F-0012. I re-checked R15 and found the R6 and R7 authors. The changes are:

| Finding | Where | Change |
|---|---|---|
| F-0006 | Sections 4, 9, 12 (R10) | R10's 0.3099 is a reactivity (rho = 1/k_controlled - 1/k_uncontrolled), not a delta-k. I dropped R10 from the hot-worth range and now quote it as rho = 0.31 (delta-k about 0.30) for a 1977 PDQ diffusion model with an equivalent absorber slab, in different units. The hot range now rests on R8 and R9; the grade stays Strong. |
| F-0007 | Section 4 (R9 table) | "Peach Bottom 7x7" renamed "Peach Bottom Type 6 (8x8)". Values unchanged. |
| F-0008 | Section 7.3 | The IAEA 2D value 1.02959 is given by R27 only. R26 confirms the problem data but reports its own results (1.02986 and 1.02975). Grade lowered to Weak. |
| F-0009 | Sections 5, 9 | R1 to R4 are one line of work, seen as record and abstracts: linear-fall grade lowered to Moderate. Row "Unpoisoned k-inf falls linearly with exposure" now "Roughly supports, Moderate" (the LRM is linear in reactivity, the model in k-inf). Row "Cycle length from LRM" now "Supports, Moderate". I did not add an independent BWR source in the time box. |
| F-0010 | Sections 5, 9 | "40% void is the usual reference depletion condition" reworded: 40% void is a common mid-range case (R8, R9, R12, R17); only R10 depletes at constant 40%. Row "Curves at about 45% void" now "Roughly supports, Weak". How a 45% value is obtained from 0/40/70% data is set out in RES-LIT-002 Part 2. |
| F-0011 | Section 9 | Rows "Blade worth -0.16, cold" and "Gadolinia break point about 10 to 15 GWd/t" changed from "Supports" to "Roughly supports"; grades kept. |
| F-0012 | Sections 3, 8, 12 | R30 radial power is in Figure 1.8-18, not 1.8-19. R15 table locations corrected and every D value now tied to a table and column (the lower ends are confirmed: 1.3884 and 0.37478 are flux-weighted values; 0.38073 rounds to 0.381, so the range is now 0.381 to 0.384). R6 and R7 citations completed. |

The targeted research for brief v2 (AC-9 solver method, AC-11 hot blade worth, AC-13 CPR-equivalent bundle power) is in `research/literature-addendum-01.md` (RES-LIT-002). New references there are numbered from R35.

## 1. Scope and research questions

The brief (BRIEF-001, AC-3 and AC-4) asks the team to show that the coarse-mesh diffusion solve is correct and to find published support for the model's diffusion parameters, control blade worth and k-inf versus exposure curves. The Liaison gave me the model's current input values (listed in section 9). I did not see the code, the use cases or the design.

I turned the brief into these research questions before searching:

- **RQ-a.** What one-group or two-group, assembly-homogenised diffusion parameters (D, Sigma_a) and reflector/albedo treatments are published for BWRs, hot and cold?
- **RQ-b.** How much does a BWR control blade lower assembly k-inf (delta-k per blade), hot and cold?
- **RQ-c.** What is the linear reactivity model (LRM, Driscoll et al.), and what shape does k-inf versus exposure take for gadolinia-bearing BWR fuel, including the burnout peak?
- **RQ-d.** What is the Haling principle, and is it used as a target for BWR control rod patterns?
- **RQ-e.** How are coarse-mesh finite-difference diffusion solvers and power iteration (with Chebyshev acceleration) verified? What analytic and published benchmark solutions exist for a one-group 2D solver? What does "CMFD" mean in the literature?
- **RQ-f.** What bundle power and thermal limits, and what shutdown margin conventions, apply to BWRs?

**Terms used below.**
- *k-inf* (infinite multiplication factor): the neutron multiplication of a fuel lattice with no leakage.
- *Diffusion coefficient D* (cm) and *macroscopic absorption cross section Sigma_a* (1/cm): the two constants of one-group diffusion theory. The *diffusion area* L^2 = D / Sigma_a (cm^2) measures how far a neutron travels before absorption. The *migration area* M^2 adds the slowing-down distance in two-group theory.
- *Albedo* (beta): the ratio of the neutron current that returns into the core to the current that leaves it, at a boundary.
- *Blade worth*: the drop in k-inf (delta-k) when a control blade is inserted next to an assembly.
- *Evidence grade*: strong (several independent sources), moderate (one good source), weak (indirect or dated).

## 2. Search log

All searches were made on 2026-12-01 with the general web search tool (which indexes OSTI.GOV, NRC ADAMS, DSpace@MIT, ANS, OECD-NEA and others), plus direct fetches of the pages found. Someone else can repeat them by running the same queries.

| # | Where | Query |
|---|---|---|
| S1 | Web (scholarly and library hits) | `Driscoll Downar Pilat "The Linear Reactivity Model for Nuclear Fuel Management" American Nuclear Society 1990` |
| S2 | Web | `Haling "Operating strategy for maintaining an optimum power distribution throughout life" TID-7672` |
| S3 | Web (extended) | `Haling 1964 "Operating Strategy for Maintaining an Optimum Power Distribution Throughout Life" ANS Topical Meeting Nuclear Performance of Power Reactor Cores` |
| S4 | Web | `Argonne Code Center Benchmark Problem Book ANL-7416 Supplement 2 IAEA 2D LRA benchmark` |
| S5 | Web | `Smith 1983 "Nodal method storage reduction by nonlinear iteration" coarse mesh finite difference CMFD` and the variant with `Trans. Am. Nucl. Soc. 44 265` |
| S6 | Web | `BWR two-group cross sections assembly homogenized diffusion coefficient absorption benchmark OECD Peach Bottom NUREG/CR` |
| S7 | Web | `BWR control rod blade worth cold delta k infinity lattice gadolinia k-infinity versus exposure peak burnout` |
| S8 | Web | `BWR lattice "control rod worth" cold "k-infinity" controlled uncontrolled 0.2 delta k CASMO lattice thesis` |
| S9 | Web | `two-group diffusion constants typical BWR "D1" "D2" ...` and `"migration area" boiling water reactor hot void cm^2 one-group diffusion BWR core` |
| S10 | Web | `BWR technical specifications shutdown margin "0.38% dk/k" "highest worth control rod" NUREG-1433 SDM definition` and `NUREG-1433 Standard Technical Specifications General Electric BWR/4 Revision 5 shutdown margin 3.1.1` |
| S11 | Web | `Chebyshev acceleration power iteration neutron diffusion eigenvalue ...`; `Derstine "DIF3D ..." ANL-82-64`; `Ferguson Derstine "Optimized iteration strategies ..."`; `Hageman Young "Applied Iterative Methods"`; `Wachspress "Iterative Solution of Elliptic Systems ..."` |
| S12 | Web | `IAEA 2D PWR benchmark reference eigenvalue 1.02959 ...`; `"IAEA" 2D benchmark "0.4692" "1.02959" two-group "0.8E-4" buckling`; `LRA BWR benchmark 2D static eigenvalue ...` |
| S13 | Web | `Delp Fischer Harriman Stedwell "FLARE" three-dimensional boiling water reactor simulator GEAP-4598 1964` |
| S14 | Web | `linear reactivity model burnable poison gadolinium BWR ...`; `BWR lattice gadolinia k-infinity peak reactivity occurs at burnup GWd/MTU ...`; `"Phase IIIB" burn-up credit criticality benchmark BWR ...` |
| S15 | Web | `BWR "maximum bundle power" MWt typical ...`; `BWR radial peaking factor typical ...` |
| S16 | Web | `Pallotta Blomquist "VIM Monte Carlo versus CASMO comparisons for BWR advanced fuel designs"` |

Limits on access: direct download of NRC PDFs by `curl` was refused by the network proxy, so I read NRC documents through a text-extraction fetch. That tool returns about the first 100,000 characters of a document. Where I saw only part of a document, or only an abstract or catalogue record, I say so next to the reference in section 12.

## 3. RQ-a: Diffusion parameters and albedo treatment

**What the sources say.**
- Worley and Henry [R15] tabulate two-group, assembly-homogenised constants for a BWR quarter-core test problem. For "Assembly A" the fast and thermal diffusion coefficients are D1 = 1.388 (flux-weighted) to 1.409 (EGDC, equivalent constants) and D2 = 0.381 (EGDC, 0.38073) to 0.384 (flux-weighted, 0.38420) (Table 3.4, pp. 77-78; the same values appear in Table 2.1, p. 29). Assembly B has D1 = 1.442 (EGDC, 1.4416) to 1.447 (flux-weighted, 1.4470) and D2 = 0.375 (flux-weighted, 0.37478) to 0.392 (EGDC, 0.39246) (Table 2.1, p. 29). The row labels of Table 2.1 are garbled in the text extraction; I assigned D1 and D2 by magnitude and by agreement with Table 3.4. The extracted text does not print units; cm is the usual unit. The problem uses quarter-core symmetry and an 8 cm water reflector. The same report gives a two-group "albedo" matrix for the BWR problem with a11 = 0.876 and a22 = 0.398 for Assembly A (Table 3.1, p. 55). I could not confirm from the extract how that albedo is defined.
- The IAEA 2D benchmark [R25, as reproduced in R26] uses LWR-like two-group constants: fuel D1 = 1.5 cm, D2 = 0.4 cm, Sigma_a1 = 0.010/cm, Sigma_a2 = 0.080 to 0.130/cm, Sigma(1->2) = 0.02/cm; reflector D1 = 2.0 cm, D2 = 0.3 cm.
- The OECD/NEA Peach Bottom 2 turbine trip benchmark [R16] gives a BWR/4 core of 764 assemblies on a 15.24 cm (6.0 in) radial cell, with 124 explicit radial reflector nodes. Its two-group constants come as tables (rodded and unrodded libraries); the main text does not list values. Reflector constants come from lattice calculations that include adjacent fuel.
- NUREG/CR-7164 [R17] sets out the branch structure for BWR cross-section generation: coolant densities of 738, 457, 247 and 106 kg/m^3 (0, 40, 70 and 90% void at 7 MPa) and a cold branch at 1000 kg/m^3 and 293 K. It does not tabulate D or Sigma_a values in its text.
- FLARE is a GE method for core reactivity and power distribution [R29, abstract]. Kiguchi and Kawai describe it as a BWR three-dimensional core simulator with adjustable parameters, which they fitted to in-core probe data; they reported a mean error of 0.053 (normalised) in probe readings [R28, abstract]. So early BWR core simulators used adjustable constants fitted to plant data [R28]. That FLARE-type simulators used about one node per assembly is my description; neither abstract says it.
- Textbooks [R33, R34] derive one-group diffusion theory, the albedo boundary condition and the relation k = k-inf / (1 + L^2 B^2) for a bare or reflected homogeneous core. I did not reopen the books for this review, so I cite them for the method, not for page-specific values.

**What I conclude (my interpretation).**
- I found no published source that gives a one-group, assembly-homogenised D and Sigma_a pair for a BWR, hot or cold. The model's values cannot be traced to a primary source.
- The model's one-group D (1.3 cm hot, 1.1 cm cold) lies between the published two-group D2 (about 0.4 cm) and D1 (about 1.4 to 1.5 cm). A one-group D close to D1 is what one expects when leakage is dominated by fast neutrons. So the magnitude is plausible.
- The model's diffusion areas are L^2 = 1.3 / 0.013 = 100 cm^2 (hot) and 1.1 / 0.0156 = 70.5 cm^2 (cold). For comparison I computed the two-group migration area of the IAEA fuel 1 constants: M^2 = D1/(Sigma_a1 + Sigma_12) + D2/Sigma_a2 = 1.5/0.03 + 0.4/0.08 = 55 cm^2. That set represents a PWR with liquid water. A hot BWR at about 40% void has less moderator, so a larger migration area than 55 cm^2 is expected; 100 cm^2 is plausible. The cold BWR value should then be nearer the liquid-water value; 70.5 cm^2 is somewhat larger than the 55 cm^2 comparison. The direction (cold has a shorter diffusion length than hot) is right.
- I found no source for a single one-group albedo of 0.85 at a BWR core edge. Modern practice models the reflector explicitly, with reflector constants from lattice calculations that include the nearby fuel (R16); FLARE-era practice used fitted constants (R28).

**Evidence grade.** Weak for the one-group values (indirect, from two-group data and my own comparison). Moderate for the two-group magnitudes (two independent sources, R15 and R25). Weak for the albedo (no direct source).

## 4. RQ-b: Control blade worth on assembly k-inf

**What the sources say.**
- Pallotta and Blomquist [R8] give CASMO-3G and VIM Monte Carlo k-inf for two BOL BWR lattices with gadolinia (GE11 and an SPC 9x9), with and without the control blade. "Hot" is fuel 1000 K, coolant 560 K; "cold" is 300 K. Their Table 3 lists blade worth as uncontrolled minus controlled k-inf:

  | Lattice | 0% void hot | 40% void hot | 70% void hot | Cold |
  |---|---|---|---|---|
  | GE11 (CASMO / VIM) | 0.1870 / 0.1886 | 0.2153 / 0.2183 | 0.2408 / 0.2426 | 0.1493 / 0.1515 |
  | SPC 9x9 (CASMO / VIM) | 0.1924 / 0.1934 | 0.2221 / 0.2221 | 0.2505 / 0.2505 | 0.1511 / 0.1520 |

- Lawing, Palmtag and Asgari [R9] give Serpent 2 reference eigenvalues for 2D BWR lattices (reflective boundaries, moderator 600 K, fuel 900 K). The blade worths I computed from their Tables 22 to 25 (uncontrolled minus controlled) are:

  | Lattice | 0% void | 40% void | 80% void |
  |---|---|---|---|
  | Peach Bottom Type 6 (8x8) | 0.224 | 0.266 | 0.321 |
  | GE-9 | 0.242 | 0.272 | 0.306 |
  | GE-14 | 0.172 | 0.186 | 0.199 |
  | GE-14 (vanished rods) | 0.199 | 0.215 | 0.229 |

  The report has no cold 2D lattice case.
- Morales, Lanning and Pilat [R10] report, for a 2.19 w/o 8x8 BWR bundle (Vermont Yankee 8D219) at 40% void, k = 1.10305 unrodded and k = 0.8043 with an equivalent absorber slab in a PDQ diffusion calculation (Section 6.2.3). They give a slab worth of 0.3367, corrected by a factor 0.920 to 0.3099. These numbers fit rho = 1/0.8043 - 1/1.10305 = 0.3367, so the worth is a **reactivity (delta-k/k), not a delta-k**. The plain delta-k is about 0.30 (1.10305 - 0.8043 = 0.299 before correction). Because the units, the method (1977 PDQ slab model, not a transport lattice code) and the design differ from R8 and R9, I do not use R10 in the hot-worth range below.
- Both R8 and R9 show that blade worth rises with void (harder spectrum); R8 also shows that it is lowest cold. (R9 has no cold 2D lattice case.)

**What I conclude (my interpretation).**
- In a reflective lattice calculation, each assembly sits next to one blade (on its two wide-gap faces). So the lattice delta-k is the drop each of the four assemblies around one inserted blade would see. On that reading, lowering the k-inf of all four neighbours by 0.16 matches the lattice convention.
- The model's 0.16 agrees with published cold worths (0.149 to 0.152, R8) within about 7%.
- At hot conditions near 40 to 45% void, published worths are 0.19 to 0.27 delta-k (R8, R9). The model's 0.16 is 15 to 40% below that range. Modern 10x10 lattices (GE-14) sit at the low end. R10's older PDQ slab model gives a larger value (rho = 0.31, delta-k about 0.30) in different units; it does not change this conclusion. A proposed hot value at about 45% void is in RES-LIT-002 Part 2.
- I found no source for blade worth varying linearly with insertion fraction. The model is 2D, so "insertion fraction" acts as an axial average. I did not find a source that tests that averaging.

**Evidence grade.** Strong for the hot range (two independent sources, R8 and R9, with three codes: CASMO, VIM and Serpent). Moderate for the cold value (one source, R8, two codes).

## 5. RQ-c: Linear reactivity model and k-inf versus exposure for gadolinia fuel

**What the sources say.**
- The linear reactivity model is set out in the monograph by Driscoll, Downar and Pilat [R1] (ANS, 1990). I saw only the library record. MIT reports from the same group apply it: R4 states the model as linear reactivity versus burnup; R2 and R3 apply the linear reactivity model (R2's abstract names "the linear reactivity method" as a set of algorithms; R3 refers to the "linear reactivity model of core behavior"). They use it to estimate cycle length and discharge burnup, and to rank fuel management choices. Sauer and Driscoll [R4] combined a coarse-mesh nodal model (1.5-group diffusion) with linear-reactivity depletion for reload optimisation (code LRM-NODAL). Loh, Driscoll and Lanning [R3] extended it to burnable poison and noted a residual poison reactivity penalty. I saw abstracts only for R2 to R4.
- NUREG/CR-7194 [R11] states that gadolinia makes BWR lattice reactivity peak at assembly burnups below about 20 GWd/MTU. Lighter gadolinium loadings peak earlier and higher; heavier loadings peak later and lower (Section 2.1, Figure 2.2). Hot full-power k-inf in that figure spans about 1.15 to 1.45 over 0 to 20 GWd/MTU.
- The OECD/NEA Phase IIIB benchmark [R12] depletes an 8x8 BWR assembly with gadolinia rods at uniform 0, 40 and 70% void and asks for the peak k-inf and its burnup. It reports that higher void lowers the initial k-inf and slows its fall with burnup (Section 4.3). It does not itself state that the curve has a single peak or a near-linear fall, and I could not read the numerical tables. So I cite R12 for the void effect, and as consistent with the peak described by R11 and R13.
- A 2025 analysis of the same benchmark [R13] gives peak k-inf of about 1.250, 1.216 and 1.177 at 0, 40 and 70% void, and says the peak occurs below about 20 GWd/MTU and moves to higher burnup with more void. This is a national-agency bulletin article, not a peer-reviewed journal paper; I treat it as weak.
- Morales et al. [R10] depleted a gadolinia BWR bundle at constant 40% void; their k-inf versus exposure figures (Chapter 8) were not legible in the extract.

**What I conclude (my interpretation).**
- A linear fall of reactivity with exposure for unpoisoned fuel is the standard LRM assumption. My sources for it (R1 to R4) are one group's work, seen as a catalogue record and abstracts, and R2 to R4 concern PWRs. The LRM is written in reactivity (rho = 1 - 1/k), not k-inf. Over the k range of a BWR cycle the two forms differ only slightly, but the docs should say which the model uses.
- The model's gadolinium burnout exposures are 12.0 GWd/t (fuel type A) and 9.0 GWd/t (type B). These are assumed values; no source gives them. Both are inside the published range (peak below about 20 GWd/MTU). Where the peak falls inside that range depends on the gadolinium loading (lighter loadings peak earlier, R11). *Changed in version 3.2 (F-0313):* this bullet used to say "about 10 to 15 GWd/t", which is not a published range and does not cover type B's 9.0.
- A straight-line rise from BOL to the peak is a simplification. Published curves are curved, but rise to a single peak and then fall in a nearly linear way. I found no source that names or tests a "two-mode linear" fit as such.
- 40% void is a common mid-range case in the sources I read (R8, R9, R12, R17); of these, R8 and R9 are fixed-state lattice calculations, R12 depletes at 0, 40 and 70% void with none named as the reference, and R17 uses 0, 40 and 70% as branches. Only R10 depletes at constant 40% void. I found no source that names 40% (or 45%) as the standard depletion void. So a 45% void basis is a reasonable mid-range choice, not a documented standard.

**Evidence grade.** Moderate for the linear fall (R1 to R4 are one line of work, seen only as record and abstracts; by the key in section 1 that is one source, not several). Moderate for the peak below 20 GWd/MTU (R11, R13; R12 consistent). Version 3 said "moderate to strong" and counted R12; R13 is not peer reviewed, so on R11 and R13 alone I grade it Moderate (changed in version 3.1). Weak for a linear rise to the peak (no direct source).

## 6. RQ-d: The Haling principle

**What the sources say.**
- R. K. Haling (General Electric) presented "Operating strategy for maintaining an optimum power distribution throughout life" at the ANS topical meeting on Nuclear Performance of Power-Reactor Cores, San Francisco, 26 to 27 September 1963 (report conf-360-6, published 1964) [R5]. The catalogue summary says it gives an operating method that keeps the power peaking factor low through the cycle, used in design to set parameters and in operation to set control rod patterns, aimed at Big Rock Point (a BWR). I saw the catalogue record only.
- A 1994 ANS Transactions paper [R6] describes the Haling principle as depleting the core with a power distribution held constant through the cycle. It finds the Haling cycle length close to standard depletion for PWRs. It also reports that a then-recent article found the Haling method inconsistent with maximising thermal margin in a BWR (abstract only).
- A Nuclear Technology paper [R7] uses exposure-dependent Haling power distributions as targets and then finds BWR control rod patterns that follow them (code OCTOPUS with SIMULATE-E). I saw the abstract only.

**What I conclude (my interpretation).** Using a Haling (constant-shape) distribution as the target for BWR control rod patterns is established practice (R5, R7). The literature also records a limit: a pure Haling target is not always the best for thermal margin in a BWR (R6, citing earlier work I did not find).

**Evidence grade.** Moderate (R5 is the primary source but I saw only its record; R6 and R7 are independent abstracts).

## 7. RQ-e: Verification of coarse-mesh finite-difference diffusion solvers

### 7.1 What "CMFD" means

**What the sources say.**
- In current literature, CMFD (coarse-mesh finite difference) usually names a *nonlinear acceleration method*. A low-order finite-difference problem on the coarse (assembly) mesh is solved, and its node-to-node coupling coefficients are corrected so that it reproduces a higher-order (nodal or transport) solution. The method is credited to K. S. Smith, "Nodal method storage reduction by nonlinear iteration" (Trans. ANS 44, 265, 1983) [R18]. I confirmed that citation through its entry in the reference list of KAPL-4708 [R19]. Sutton [R19] describes CMFD as a mesh-centred, seven-point finite-difference method whose coupling coefficients are recomputed from a nodal expansion method so that the CMFD solution matches it. Zerkle's MIT thesis [R20] uses CMFD the same way, as the "computational engine" of a nodal method.
- The plain, uncorrected finite-difference solve on one node per assembly is the older "coarse-mesh" simulator approach (FLARE-type simulators, R28, with R29 identifying FLARE; also the 1.5-group coarse-mesh nodal model of R4). Those models needed fitted parameters to match plant data (R28). That they used one node per assembly is my description; R28 and R29 do not say so in the parts I read.

**What I conclude (my interpretation).** The brief describes the model as a "coarse-mesh finite-difference diffusion solve", one node per assembly, with no higher-order correction mentioned. That is the second meaning, not CMFD acceleration. Readers who know the term will expect the first meaning. The docs should say which is meant (see F-0003).

**Evidence grade.** Strong (R18 via R19, R19, R20 agree; R4 and R28 for the older usage, R29 identifying FLARE).

### 7.2 Iteration and acceleration

**What the sources say.**
- The outer (fission-source) power iteration for the diffusion eigenvalue problem converges at a rate set by the dominance ratio, the ratio of the second to the first eigenvalue. Chebyshev polynomial acceleration of the outer iteration is the standard remedy in production finite-difference codes. Ferguson and Derstine [R21] give a modified Chebyshev scheme for the outer iteration with block SOR for inner iterations, and DIF3D [R22] implements it. The general theory is in Wachspress [R24] and Hageman and Young [R23]. I saw abstracts and catalogue records for these, not the full texts.

**What I conclude (my interpretation).** Verification of the iteration should show (1) that the converged eigenvalue does not depend on whether acceleration is on, (2) that the unaccelerated error falls by about the dominance ratio each iteration, and (3) that the convergence test is on both eigenvalue and source shape. Benchmark BM-09 gives expected dominance ratios.

**Evidence grade.** Moderate (R21, R22 are one line of work; R23, R24 are standard references seen only as records).

### 7.3 Reference solutions for a one-group 2D solver

**What the sources say.**
- One-group diffusion in a homogeneous slab, square or box has closed-form solutions for zero-flux, mirror and albedo (Robin) boundaries; textbooks derive them [R33, R34].
- The IAEA 2D benchmark (Argonne Benchmark Problem Book, ANL-7416 Supplement 2, problem 11-A2) [R25] is a two-group, quarter-core LWR problem with a water reflector and an axial buckling of 0.8E-4 (the geometry is given in the problem book's figure, which I did not see) and an outer boundary condition with coefficient 0.4692. The value k = 1.02959 is given, labelled "Argonne" but without a formal citation, by one software tutorial [R27]. R26 confirms the problem data (cross sections, Bg^2 = 0.8E-4, boundary coefficient 0.4692) but does not quote 1.02959; it reports its own results, k = 1.02986 (quarter core) and 1.02975 (eighth core). I could not read the problem book (the Supplement 3 record says paper copy only) and found no readable peer-reviewed paper that quotes the problem-book value with its citation. It needs a two-group solver.
- The LRA problem in the same book is a two-group BWR kinetics problem. I could not confirm its static eigenvalue from a readable source, so I give no value.
- The BWR Progression Problems [R9] give Serpent reference eigenvalues for 2D BWR lattices and a 2D mini-core. These are transport references for multi-group codes, not one-group diffusion targets.
- No published one-group 2D diffusion benchmark with an assembly-size mesh turned up in my searches.

**What I conclude (my interpretation).** For a one-group solver, the best checks are the analytic homogeneous solutions, a two-zone slab with a transcendental closed form, and mesh refinement, which should show second-order convergence (error falling by about 4 each time the mesh is halved). I worked out these expected results in `research/benchmarks.md`. The IAEA 2D benchmark only applies if the solver can run two groups.

**Evidence grade.** Strong for the analytic method (textbook theory). Weak for the IAEA reference value 1.02959 (one software tutorial, R27, only). If BM-10 is ever used as a test, a peer-reviewed statement of the problem-book value, or the paper copy of ANL-7416, is needed first.

## 8. RQ-f: Bundle power limits and shutdown margin

**What the sources say.**
- The NRC GE Systems Technology Manual, Chapter 1.8 "Thermal Limits" [R30], Table 1.8-1, gives average thermal power per bundle of 3.49 (BWR/3), 4.31 (BWR/4, 3293 MWt and 764 assemblies), 4.35 (BWR/5) and 4.78 MWt (BWR/6). It gives design total peaking factors of 3.0, 2.6, 2.51 and 2.21. The licensed thermal limits are MCPR (minimum critical power ratio; safety limit about 1.07, operating limits 1.2 to 1.5, about 1.44 for GE-14/GNF fuel), LHGR (13.4 to 14.4 kW/ft) and MAPLHGR (pp. 1.8-9 to 1.8-14). A sample core edit shows ring-average relative radial power up to 1.25 (Figure 1.8-18, page 1 of the sample core edit; maximum 1.251 in ring 2).
- Shutdown margin (SDM) is defined in BWR technical specifications as the reactivity by which the reactor would be subcritical with the highest-worth control rod fully withdrawn, all other operable rods fully inserted, at 68 F and xenon-free. The Oyster Creek technical specifications [R32] (Definition 1.45; Section 3.2.A.1) require SDM of at least 0.38% delta-k/k when the highest-worth rod is found by analysis, or 0.28% delta-k/k when found by test. The current Standard Technical Specifications for BWR/4 plants, NUREG-1433 Rev. 5 [R31], move the numerical limit to each plant's Core Operating Limits Report (COLR). They keep the highest-worth-rod assumption, and add 0.10% delta-k/k to the limit when SDM is shown by calculation only (Bases B 3.1.1).

**What I conclude (my interpretation).**
- There is no licensed "bundle power limit" as such. A peak bundle power of 9.0 MWt is a surrogate for MCPR. For a 764-bundle BWR/4 it allows a radial peaking of 9.0 / 4.31 = 2.09, which is more than the radial peaking seen in practice (about 1.25 ring-averaged in R30's sample). So the 9.0 MWt limit is loose unless the model's average bundle power is higher than 4.31 MWt. I do not know the model's core power for the 240, 560 and 764 cores; I need that to check further.
- The model's shutdown margin convention (cold, highest-worth rod stuck out) matches the technical specification definition. I was not told what SDM criterion value the model uses; 0.38% delta-k/k (R32) is the classic value. *Added in version 3.1:* a cold shutdown margin of 1.0% delta-k is a vendor core-design limit (R47, Table 5.1) and a typical design target (R48, sec. 2.2). These are design values, above the licensed limit; RES-LIT-002 sec. 3.1 gives the details, verdict and grade.

**Evidence grade.** Moderate for bundle power and peaking (one good NRC source). Strong for the SDM definition (R31, R32 agree).

## 9. Literature support for each model input

Key: **Supports** = a found source gives the same value or practice. **Roughly supports** = the value lies within or near a published range, or the practice matches with a stated simplification. **Does not support** = sources disagree, or I found no source.

| Model input (from the Liaison) | Verdict | Basis | Grade |
|---|---|---|---|
| One-group 2D diffusion, one node per assembly | Roughly supports | Used by early BWR simulators and LRM-based optimisers (R4, R28; R29 identifies FLARE; one node per assembly is my description); modern practice uses two-group nodal methods with corrections (R16, R18, R19). | Moderate |
| Assembly pitch about 15.24 cm | Supports | 15.24 cm (6.0 in) BWR/4 cell (R16); 15.24 cm lattice pitch (R9). | Strong |
| Quarter core with mirror symmetry | Supports | Standard for BWR and LWR test problems (R15, R25). | Moderate |
| Albedo boundary, beta = 0.85 | Does not support (no source found) | No published one-group BWR albedo found. Modern codes use explicit reflector nodes (R16). | Weak |
| Hot D = 1.3 cm | Roughly supports | Between published two-group D2 (about 0.4 cm) and D1 (about 1.4 to 1.5 cm) (R15, R25). No one-group source. | Weak |
| Hot Sigma_a = 0.013 /cm (L^2 = 100 cm^2) | Roughly supports | Plausible for a voided hot BWR relative to a 55 cm^2 liquid-water comparison (my calculation from R25 data). No direct source. | Weak |
| Cold D = 1.1 cm, Sigma_a = 0.0156 /cm (L^2 = 70.5 cm^2) | Roughly supports | Right direction (shorter than hot). Somewhat larger than the 55 cm^2 comparison. No direct source. | Weak |
| nu-Sigma_f = k-inf x Sigma_a | Supports | Makes the infinite-medium one-group eigenvalue equal k-inf, by definition (R33, R34). | Strong |
| Blade worth delta k-inf = -0.16 per fully inserted blade, cold | Roughly supports | Cold lattice worths 0.149 to 0.152 (R8, BOL lattices with gadolinia); 0.16 is 5 to 7% above that range. | Moderate |
| Blade worth -0.16 at hot, about 45% void | Does not support (low) | Hot 40% void lattice worths 0.19 to 0.27 delta-k (R8, R9). See F-0001; proposed value in RES-LIT-002 Part 2. | Strong |
| Worth linear in insertion fraction | Does not support (no source found) | No source tests a linear axial-average worth. | Weak |
| Unpoisoned k-inf falls linearly with exposure | Roughly supports | Linear reactivity model (R1 to R4) is linear in reactivity, not k-inf; one line of PWR work, seen as record and abstracts. | Moderate |
| Gadolinia fuel: linear rise to a peak, then linear fall | Roughly supports | Single peak then near-linear fall is published (R11, R13; R12 consistent); the rise is curved, not straight. | Moderate |
| Gadolinia break point (burnout exposure `E_bo`): 12.0 GWd/t (type A), 9.0 GWd/t (type B), assumed | Roughly supports | Peak below about 20 GWd/MTU, depending on loading (R11, R13); both values are below that. No source gives 9.0 or 12.0 themselves. (Before version 3.2 this row said "about 10 to 15 GWd/t"; F-0313.) | Moderate |
| Curves at about 45% void | Roughly supports | 40% void is a common mid-range case (R8, R9, R12, R17); R10 depletes at 40%. No source names a standard depletion void. | Weak |
| Cycle length from LRM with a k-eff target | Supports | Core purpose of the LRM (R1 to R4; one line of work). | Moderate |
| Haling constant-shape target for rod patterns | Supports | R5, R7; with the caveat in R6 that it may not maximise BWR thermal margin. | Moderate |
| Thermal limit: peak bundle power / 9.0 MWt | Roughly supports (as a surrogate) | No licensed bundle power limit; real limits are MCPR, LHGR, MAPLHGR (R30). 9.0 MWt is about 2.1 times BWR/4 average bundle power. See F-0005. | Moderate |
| Cold shutdown margin with highest-worth rod stuck out | Supports | Technical specification definition (R31, R32). | Strong |

## 10. Negative results and disagreements

- **Haling and BWR thermal margin.** R6 reports that an earlier study found the Haling method inconsistent with maximising thermal margin in a BWR, while R6 itself finds it effective for PWR reloads. The disagreement turns on the objective: Haling gives near-maximum cycle length with low peaking, but not necessarily the most thermal margin. I did not find the BWR study it cites.
- **Uncorrected coarse-mesh models need tuning.** FLARE-type simulators (one node per assembly, in my description) needed adjustable parameters fitted to plant data to reach about 5% probe errors (R28). Nonlinear CMFD was introduced so that a coarse-mesh finite-difference solve could reproduce a higher-order nodal answer (R18, R19). The uncorrected coarse-mesh solve is therefore known to carry discretisation error at assembly mesh size. In my two-zone slab test (BM-07) that error is about 80 pcm at one node per assembly.
- **Blade worth depends on void.** R8 and R9 agree that blade worth rises with void; R8 also shows that it is lowest cold. A single worth for hot and cold conditions cannot match both.
- **Reactivity versus k-inf in the LRM.** The LRM is linear in reactivity (R1 to R4). The model is linear in k-inf. The difference is small over a cycle, but the docs should be precise.

## 11. Proposed glossary entries

- **Albedo (beta):** the fraction of the neutron current leaving the core at a boundary that is returned into the core. beta = 1 is a perfect mirror; beta = 0 means nothing comes back.
- **Blade worth:** how much a control blade lowers k-inf (delta-k) when fully inserted next to an assembly.
- **CMFD (coarse-mesh finite difference):** in most literature, a method that solves a cheap finite-difference problem on the assembly mesh and corrects its coupling so it matches a more accurate solution. Also used loosely for any finite-difference diffusion solve on an assembly-size mesh.
- **Diffusion area (L^2) and migration area (M^2):** the mean square distance (divided by 6) a neutron travels before absorption; M^2 also counts slowing-down. Larger values mean more leakage.
- **Dominance ratio:** the ratio of the second-largest to the largest eigenvalue. It sets how fast power iteration converges.
- **Haling principle:** deplete the core with a power shape held fixed through the cycle; used as a target shape for control rod patterns.
- **k-inf:** multiplication factor of an infinite lattice of one assembly type (no leakage).
- **Linear reactivity model (LRM):** a fuel management model that assumes reactivity falls linearly with burnup.
- **MCPR, LHGR, MAPLHGR:** the BWR licensed thermal limits: minimum critical power ratio, linear heat generation rate, and maximum average planar LHGR.
- **Shutdown margin (SDM):** how far the cold, xenon-free core is below critical with the highest-worth control rod fully withdrawn and all others inserted.

## 12. References

Access notes: [full] I read the full text or the relevant sections; [partial] I read part of the text; [abstract] I saw only an abstract or summary; [record] I saw only a catalogue record.

- **[R1]** M. J. Driscoll, T. J. Downar, E. E. Pilat, *The Linear Reactivity Model for Nuclear Fuel Management*, American Nuclear Society, La Grange Park, IL, 1990. ISBN 0-89448-035-9. https://libcat.library.tamu.edu/Record/in00001207162/Description [record] Foundational; still governs simple fuel-management practice.
- **[R2]** M. J. Driscoll, *Final report on improved uranium utilization in PWRs*, MIT Energy Laboratory report MIT-EL 82-032 (MITNE-252), 1982. https://dspace.mit.edu/handle/1721.1/89572 [abstract]
- **[R3]** W. T. Loh, M. J. Driscoll, D. D. Lanning, *The use of burnable poison to improve uranium utilization in PWRs*, MIT-EL 82-014 (MITNE-250), 1982. https://dspace.mit.edu/handle/1721.1/60592 [abstract]
- **[R4]** I. L. Sauer, M. J. Driscoll, *A core reload pattern and composition optimization methodology for pressurized water reactors*, MITNE-266, 1985 (from a PhD thesis). https://dspace.mit.edu/handle/1721.1/89680 [abstract]
- **[R5]** R. K. Haling, "Operating strategy for maintaining an optimum power distribution throughout life," ANS Topical Meeting on Nuclear Performance of Power-Reactor Cores, San Francisco, 26 to 27 Sept. 1963; report conf-360-6, U.S. AEC, 1964. OSTI ID 4106975. https://searchworks.stanford.edu/view/11803930 [record] Foundational.
- **[R6]** K. Ivanov, L. Zhian, S. H. Levine, "Haling principle - an effective tool for designing PWR reload patterns," *Transactions of the American Nuclear Society* 70 (CONF-940602), 1994. OSTI ID 76089. https://www.osti.gov/biblio/76089 [abstract; authors from the OpenAlex record of the same paper (https://api.openalex.org/works?search=Haling%20principle%20an%20effective%20tool%20for%20designing%20PWR%20reload%20patterns), as the OSTI record lists none; page numbers not found]
- **[R7]** M. S. Taner, S. H. Levine, M.-Y. Hsiao, "A two-step method for developing a control rod program for boiling water reactors," *Nuclear Technology* 97(1), 27-38, January 1992. doi:10.13182/NT92-A34623. OSTI ID 5860693. https://www.ans.org/pubs/journals/nt/article-34623/ [abstract; authors, pages and date from the ANS journal page]
- **[R8]** A. S. Pallotta, R. N. Blomquist, "VIM Monte Carlo versus CASMO comparisons for BWR advanced fuel designs," conference paper, Argonne National Laboratory, ANL/RA/CP--81715, CONF-940407--11 (c. 1994). OSTI ID 10129674. https://www.osti.gov/servlets/purl/10129674 [full; Tables 1 to 3]
- **[R9]** C. Lawing, S. Palmtag, M. Asgari, *BWR Progression Problems*, ORNL/TM-2020/1792, Oak Ridge National Laboratory, September 2021. https://info.ornl.gov/sites/publications/Files/Pub148107.pdf [partial; Tables 22 to 26]
- **[R10]** D. Morales, D. D. Lanning, E. E. Pilat, *Reactor Physics Calculation of BWR Fuel Bundles Containing Gadolinia*, MIT report MITNE-194, January 1977 (from an SM thesis). https://core.ac.uk/download/78054985.pdf [partial; the Section 6.2.3 rod worth is a reactivity from a PDQ equivalent-slab model]
- **[R11]** W. J. Marshall, B. J. Ade, S. M. Bowman, I. C. Gauld, G. Ilas, U. Mertyurek, G. Radulescu, *Technical Basis for Peak Reactivity Burnup Credit for BWR Spent Nuclear Fuel in Storage and Transportation Systems*, NUREG/CR-7194, U.S. NRC, April 2015. ADAMS ML15097A186. https://www.nrc.gov/docs/ML1509/ML15097A186.pdf [partial; Sections 1 to 3.3]
- **[R12]** H. Okuno, Y. Naito, K. Suyama, *OECD/NEA Burnup Credit Criticality Benchmarks Phase IIIB: Burnup Calculations of BWR Fuel Assemblies for Storage and Transport*, NEA/NSC/DOC(2002)2 (JAERI-Research 2002-001), February 2002. https://cms.oecd-nea.org/upload/docs/application/pdf/2020-01/nsc-doc2002-2.pdf [partial]
- **[R13]** L. Koszuk, "On the depletion of gadolinium-bearing fuel rods in BWR assemblies: a study within the NEA/OECD benchmark," *Biuletyn Informacyjny Panstwowej Agencji Atomistyki* 4(138)/2025. https://www.gov.pl/attachment/3cce4864-e4bd-42d5-a280-a003497d7871 [summary only; not peer reviewed as far as I can tell]
- **[R15]** B. A. Worley, A. F. Henry, *Spatial Homogenization of Diffusion Theory Parameters*, MIT report COO-2262-10 / MITNE-210, September 1977. https://core.ac.uk/download/78054774.pdf [partial; Table 2.1 p. 29, Table 3.1 p. 55, Table 3.4 pp. 77-78; table layout partly garbled in extraction]
- **[R16]** J. Solis, K. N. Ivanov, B. Sarikaya, A. M. Olson, K. W. Hunt, *Boiling Water Reactor Turbine Trip (TT) Benchmark, Volume I: Final Specifications*, NEA/NSC/DOC(2001)1, OECD/NEA, 2001. https://cms.oecd-nea.org/upload/docs/application/pdf/2019-12/nsc-doc2001-1.pdf [partial]
- **[R17]** D. Wang, B. J. Ade, A. M. Ward, *Cross Section Generation Guidelines for TRACE/PARCS*, NUREG/CR-7164 (ORNL/TM-2012/518), U.S. NRC, June 2013. ADAMS ML13204A296. https://www.nrc.gov/docs/ML1320/ML13204A296.pdf [partial; re-checked 2026-12-01 through a text-extraction fetch that covered sections 1 to 9 and the references: the word "reflector" does not appear, so R17 is cited for fuel-lattice branches only (version 3.1)]
- **[R18]** K. S. Smith, "Nodal method storage reduction by nonlinear iteration," *Transactions of the American Nuclear Society* 44, 265 (1983). [not read; citation confirmed from the reference list of R19] Foundational for CMFD.
- **[R19]** T. M. Sutton, *NODEX: A High Order NEM-Based Multigroup Nodal Code*, KAPL-4708, Knolls Atomic Power Laboratory, February 1989. https://www.osti.gov/servlets/purl/6358592 [partial]
- **[R20]** M. L. Zerkle, *Development of a Polynomial Nodal Method with Flux and Current Discontinuity Factors*, PhD thesis, MIT Department of Nuclear Engineering, 1992. https://dspace.mit.edu/bitstream/1721.1/70657/2/26848738-MIT.pdf [partial]
- **[R21]** D. R. Ferguson, K. L. Derstine, "Optimized iteration strategies and data management considerations for fast reactor finite difference diffusion theory codes," *Nuclear Science and Engineering* 64(2), 593-604 (1977). doi:10.13182/NSE77-5 [abstract]
- **[R22]** *DIF3D: a code to solve one-, two-, and three-dimensional finite-difference diffusion theory problems*, Argonne National Laboratory report ANL-82-64 (DOE accession DE84012678). OSTI ID 7157044. https://www.osti.gov/biblio/7157044 [abstract]
- **[R23]** L. A. Hageman, D. M. Young, *Applied Iterative Methods*, Academic Press, 1981. ISBN 978-0-12-313340-3. https://shop.elsevier.com/books/applied-iterative-methods/hageman/978-0-12-313340-3 [record]
- **[R24]** E. L. Wachspress, *Iterative Solution of Elliptic Systems and Applications to the Neutron Diffusion Equations of Reactor Physics*, Prentice-Hall, Englewood Cliffs, NJ, 1966. [record, via a book review in Canadian Mathematical Bulletin] Foundational.
- **[R25]** Argonne Code Center, *Benchmark Problem Book*, ANL-7416, Supplement 2 (1977), problem 11-A2 ("Two-dimensional LWR problem", the IAEA 2D benchmark). Later revision: ANL-7416 Supplement 3, OSTI ID 6926543. [not read; problem identity and data confirmed via R26; Suppl. 3 record seen]
- **[R26]** G. Theler, FeenoX neutron diffusion examples (IAEA 2D and 3D PWR, two-zone slab). https://www.seamplex.com/feenox/examples/neutron_diffusion.html [software documentation; used only as a lead and to cross-check R25 data]
- **[R27]** MP-OFELIA tutorial, "ANL11-A2 neutronics steady state." https://ermete-lab.github.io/MP-OFELIA/Tutorials/fenicsx/neutronics/01_ANL11A2_neutronics_ss.html [software documentation; the only source I have for k = 1.02959, labelled "Argonne" without a formal citation; graded Weak]
- **[R28]** T. Kiguchi, T. Kawai, "A method for optimum determination of adjustable parameters in the boiling water reactor core simulator using operating data on flux distribution," *Nuclear Technology* 27(3), 315-326 (1975). doi:10.13182/NT75-A24307 [abstract]
- **[R29]** *FLARE: three-dimensional reactivity and power distribution* (General Electric), code package report ANL/NESC-167. OSTI ID 6489057. https://www.osti.gov/biblio/6489057 [abstract]
- **[R30]** U.S. NRC HRTD, *General Electric Systems Technology Manual*, Chapter 1.8 "Thermal Limits," Rev. 09/11. ADAMS ML11258A297. https://www.nrc.gov/docs/ML1125/ML11258A297.pdf [full]
- **[R31]** U.S. NRC, *Standard Technical Specifications, General Electric BWR/4 Plants*, NUREG-1433 Rev. 5, Vol. 1 Specifications (ML21272A357) and Vol. 2 Bases (ML21272A358), September 2021. https://www.nrc.gov/docs/ML2127/ML21272A358.pdf [partial; Bases B 3.1.1]
- **[R32]** Oyster Creek Nuclear Generating Station, Technical Specifications Sections 1.0, 3.2 and 4.2 (various amendments). ADAMS ML20070A023. https://www.nrc.gov/docs/ML2007/ML20070A023.pdf [partial; Definition 1.45 and Section 3.2.A.1]
- **[R33]** J. J. Duderstadt, L. J. Hamilton, *Nuclear Reactor Analysis*, John Wiley & Sons, 1976. ISBN 978-0-471-22363-4. [not reopened for this review; cited for standard one-group diffusion and albedo theory] Foundational.
- **[R34]** W. M. Stacey, *Nuclear Reactor Physics*, 3rd ed., Wiley-VCH, 2018. ISBN 978-3-527-41366-9. [not reopened for this review; cited for standard diffusion theory and numerical methods]

(Number R14 is not assigned; I dropped a source that turned out not to bear on the questions. References R35 to R50 are in RES-LIT-002 section 6; R50 was added there in version 4.1.)

## 13. Information I needed but was not given

- The model's core thermal power (or average bundle power) for the 240, 560 and 764 bundle cores. I need it to judge the 9.0 MWt limit.
- The shutdown margin criterion value the model uses.
- The exact albedo boundary formula in the code (how beta enters the finite-difference coupling). The benchmark values in `benchmarks.md` assume the usual diffusion relation, -D dphi/dn = (1 - beta) / (2 (1 + beta)) phi.
- Whether the same 0.16 blade worth is used for hot and cold states. (Answered for version 2 by the D-0004 assignment: the data hold a hot worth, control.rod_worth_hot_dk_inf, and a cold shutdown-margin worth, limits.rod_worth_dk_inf = 0.16. Pete's decision #3 changes only the hot worth.)
