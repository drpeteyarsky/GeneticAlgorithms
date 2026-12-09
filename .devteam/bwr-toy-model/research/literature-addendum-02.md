---
id: RES-LIT-003
type: literature-review
author_role: researcher
milestone: MC-01
version: 1.2
status: draft
owner: team
inputs: [BRIEF-001 (v5), RES-LIT-001 (v3.2), RES-LIT-002 (v4.4), RES-PROV-SRC-001 (v1.1), "SPEC-BEH-001 (v5.6, secs. 2, 9, 11)", "SPEC-TECH-001 (v7.19, sec. 3.5)", F-0406, F-0408, "D-0040 (T-MC01-1)", "QA-CIT-005 (v1)", F-0449, F-0450, F-0451, F-0452, F-0453, F-0454, "D-0042 (T-MC01-1b)", F-0544, F-0575, "D-0044 (T-MC01-1d)"]
visible_to: [team-lead, liaison, architect, researcher, writer, qa-reviewer, engineer, release-manager]  # Team Lead, D-0041: engineer and release-manager added, test-engineer removed (A6 literature-review default)
---

# Literature addendum 02: how the two-mode k-inf parameters scale with enrichment and gadolinia (fuel library, MC-01)

Targeted addendum for T-MC01-1 (findings F-0406 and F-0408, decisions #24 and #25). Sections follow C21, scoped to the question. References R1 to R50 are in RES-LIT-001 section 12 and RES-LIT-002 section 6. New references start at R51 (section 11).

## 0. Change note

**v1.2 (D-0044, T-MC01-1d).** For F-0544, I gave the optional −0.002 per wt% Gd2O3 term its range in the section 9 summary row: 0 to −0.005, as LR-4.1 already states. Section 9 had dropped it. The grade (Assumed) and every other rule, coefficient and range are unchanged. I kept LR-4.1's range: it is an assumption, like the term itself, and no source contradicts it.

For F-0575, I stated in LR-4.7 that the value function V takes the assays as mass fractions (e/100, 0.0025, 0.00711), as Appendix C computes them; written with wt% values, as before, the formula reads wrongly. No value changed.

**v1.1 (D-0042, T-MC01-1b).** I corrected what some sources are said to support, after the citation review QA-CIT-005. No rule, coefficient or range in section 9 changed. By finding:
- **F-0449.** R11 p. iii's "less than 0.5% Δk" is a sum of criticality-validation penalty factors for unvalidated nuclides, not a residual after burnout. I removed R11 as support for the residual (sections 1, LR-4.3) and described its p. iii factors correctly. The residual size now rests on R55 alone (PWR, throughout burnup), graded Weak to Moderate (LR-4.3, section 9). r = 0.0006 per wt% is unchanged. I added "penalty factor" to section 10.
- **F-0450.** I gave the 1.03 to 1.05 window its context in sections 1 and 7 and LR-4.1: a BOC filter in LEU+ (5 to 10 wt%) optimisation studies from one laboratory, with other targets in the same work (1.05 to 1.15 first cycle in R52; about 1.1 in R46). I removed "at about 40% void", which the cited passage does not state, and graded the window Weak to Moderate. I replaced "inside or near the published BOL design window" with the adopted rules' `k0` range: 1.002 to 1.049 for the gadolinia types, 19 of 32 below 1.03. H12 and its range are unchanged.
- **F-0451.** I quoted R52 with its qualifier ("with higher Gd2O3 loading") in LR-4.4 and section 8. I no longer use R52 as support for the direction of `b` against enrichment, because its effect is confounded with the gadolinia loading. The "Weak" grade and the rule are unchanged.
- **F-0452.** I re-graded the Gd2O3 span Moderate: about 3 or 4 to 8 wt% in design studies (R52, R53, R54, R8), typically up to about 10 wt% (R56). 2 wt% appears only as a scoping step in R61, whose Table 1 prints the unit as "wt % Gd" (sections 1, LR-4.8, 11). I removed "Concentrations of 4 to 6 wt% are the most common", which no source states.
- **F-0453 (my part).** This addendum does not cite R12 or R13. I made explicit that R11's "heavier loading" changes rod count and concentration together, so no published source gives `k0` falling with w at a fixed 12 rods. That term stays "assumed, no published source found" (sections 1, LR-4.1).
- **F-0454.** b(4.9) = 0.00853 (LR-4.4; section 9 does not print it). "s < 2.5" keeps 8 wt% below 20 GWd/t; s = 2.5 gives exactly 20.0 (LR-4.2, section 9). R54 locators: slide 6 for the base lattice, slides 9 and 10 for the peak region (LR-4.2). R10 locator: sec. 5.3.1 (LR-4.2, section 11). R53 says BOC, not BOL (LR-4.1, section 1).
- **Re-check of the rest.** I re-read every citing sentence of the basis fragment DOCS-FRAG-MC01-LIB against the source wording recorded in QA-CIT-005 and corrected it in its v1.1. In this addendum I also qualified R11's "heavier loading" wherever I used it for the rod-count effect (LR-4.1 grade).

## 1. Summary for the team

I looked for published evidence on how each parameter of the two-mode curve (`k0`, `E_bo`, `k_peak`, `b`, `cold_swing0`, `cold_swing_slope`, `cost_Musd`) changes with U-235 enrichment (3.6 to 4.9 wt%) and with the Gd2O3 concentration in 12 gadolinia rods (2 to 8 wt%).

What I found, in short:

- **The direction of every effect is published; the size mostly is not.** The sources say that a heavier gadolinia loading (more rods at a higher concentration) lowers the beginning-of-life (BOL) k-inf more and peaks later and lower, and that the curves join the gadolinia-free curve after the peak (R11). One PWR study reports that gadolinia leaves k-inf up to about 0.5% Δk lower throughout burnup (R55). They show the sizes only in figures that I could not read as numbers. So most coefficients below are graded Weak, and several are "assumed, no published source found".
- **Concentration sets the burnout exposure; rod count sets the BOL hold-down.** Gadolinia burns from the outside in, like an onion skin (R10, R56). My interpretation: a black absorber burns at a rate set by the neutron current into its surface, so the burnout exposure grows about in proportion to the Gd2O3 content, while the BOL hold-down depends mainly on the number of rods. I recommend `E_bo` = s·w with s about 2.4 GWd/t per wt% Gd2O3 (range 1.8 to 2.9).
- **The 2.0.0 description of types A and B is only partly supported.** Once the enrichment effect is set aside, more gadolinia gives a lower start (supported) and a later burnout (supported for a higher concentration). It does not give a higher peak: the literature says a heavier loading peaks *lower* (R11). Type A's higher peak comes from its higher enrichment (finding F-0410).
- **The anchors A and B carry a large built-in enrichment effect.** Their post-burnout lines, taken back to E = 0, differ by 0.0625 in k-inf over 0.6 wt% U-235, about 0.10 per wt%. My rough physics estimate for BOL is 0.04 to 0.06 per wt%. If the rod hold-down of A (about 0.035 per rod) is applied to 12 rods, `k0` falls to about 0.90, well below every published lattice target I found: a beginning-of-cycle (BOC) k-inf of about 1.03 to 1.05, used as a filter in LEU+ (5 to 10 wt%) optimisation studies (R52, R53), and other targets in the same body of work (1.05 to 1.15 in the first cycle, R52; about 1.1, R46). So I recommend anchoring the library on type A alone, with the slopes below, and treating type B as a check (finding F-0411).
- **A single straight line is adequate for fuel without gadolinia**, provided it is fitted through the post-xenon and post-samarium points. Xenon settles in about 2 days and samarium in about 20 days (R50), which is about 0.05 and 0.5 GWd/t at the model's power. That is inside the first 2.5 GWd/t depletion step. A straight line in k-inf differs from the linear reactivity model by up to about 0.02 in k-inf over 0 to 40 GWd/t (my calculation, Appendix A).
- **Cold swing.** I found no source for a trend with enrichment or gadolinia. Keeping 0.03 and 0.0003 for every type is defensible only as a stated assumption. The one published BOL value pair (R8) gives a cold-minus-hot difference of 0.053 to 0.061 at 45% void, about twice 0.03. The published trends of the void and Doppler coefficients suggest the swing grows with burnup, which is the opposite sign to the model's slope (finding F-0409).
- **Cost.** A cost that scales in proportion to the front-end cost (natural uranium, conversion, enrichment work) plus fabrication, at the published 2017 reference unit costs (R58, R59), reproduces the B-to-A cost ratio within 2%. The absolute level of the model's costs is about 3.6 times that front-end-plus-fabrication cost (finding F-0412). Natural gadolinia adds little; I found no published cost for it.
- **Typical designs.** Modern 10x10 assemblies carry about 12 to 14 gadolinia rods (R51), and published design studies use about 3 or 4 to 8 wt% Gd2O3 (R52, R53, R54, R8), with Gd2O3 typically kept to about 10 wt% or less (R56). A criticality scoping study steps 2 to 8 wt% (R61; its table prints the unit as "wt % Gd"). The customer's 12 rods is typical. Its 4 to 8 wt% types are inside the design-study range; its 2 wt% types are lighter than any published design loading I found.

Dead ends: lattice-code k-inf tables against enrichment at hot BWR conditions, and tables of peak exposure against Gd2O3 concentration. The parametric study in NUREG/CR-7194 (R11, sec. 3.4, Table 3.10, Figs. 3.9 to 3.19) is the best candidate, but I could not reach that part of the report (finding F-0413).

## 2. Research questions

The eight questions of T-MC01-1, numbered as there:

- **Q1** `k0` against enrichment (with and without gadolinia) and against Gd2O3 wt% at a fixed rod count.
- **Q2** `E_bo` against Gd2O3 wt%, rod count and enrichment.
- **Q3** `k_peak` against enrichment and Gd2O3, the residual penalty, and the 2.0.0 statement on A and B.
- **Q4** `b` against enrichment and gadolinia.
- **Q5** Whether a single line is adequate without gadolinia over 0 to about 40 GWd/t, and how xenon and samarium affect it.
- **Q6** Whether the cold swing depends on enrichment or gadolinia, and whether 0.03 and 0.0003 can be kept.
- **Q7** A basis for scaling `cost_Musd` with enrichment and gadolinia, anchored on A and B.
- **Q8** Typical gadolinia designs in 10x10 assemblies, how typical 12 rods at 2 to 8 wt% is, and plausible wt% for A and B.

## 3. Search record

All searches were made on 2026-12-08 with the general web search tool, and pages were read with a text-extraction fetch. That fetch returns about the first 92,000 to 100,000 characters of a document. A direct download of the NRC PDF of R11 was refused by the network proxy (HTTP 403), so I could not read past section 3.3 of R11.

| # | Where | Query | Kept |
|---|---|---|---|
| S-L1 | Web | `BWR lattice gadolinia concentration wt% Gd2O3 burnout exposure k-infinity peak versus gadolinium concentration enrichment` | R11 (re-read), R61 |
| S-L2 | Web (extended) | `gadolinium burnout time proportional to Gd2O3 concentration "onion skin" depletion BWR burnable absorber burnup peak GWd/t per wt%` | none directly; led to R56 |
| S-L3 | Web | `BWR 10x10 assembly typical number of gadolinia rods Gd2O3 weight percent range GE14 GNF2 ATRIUM 10 design` | R51, R52 |
| S-L4 | Web | `BWR lattice k-infinity versus U-235 enrichment sensitivity dk/k per wt% enrichment 40% void without gadolinia` | R60 |
| S-L5 | Web | `linear reactivity model initial reactivity rho0 linear function of enrichment discharge burnup proportional to enrichment BWR batch slope A per GWd` | none |
| S-L6 | Web (extended) | `BWR fuel lattice infinite multiplication factor enrichment 3.0 3.5 4.0 4.5 5.0 wt% beginning of life hot 40% void CASMO table k-infinity no gadolinium` | none (results without numbers) |
| S-L7 | Web (extended) | `gadolinia rod depletion burnout exposure increases linearly with Gd2O3 content "wt%" BWR lattice 3 wt% 5 wt% 7 wt% k-infinity peak shifts` | R56 |
| S-L8 | Web | `"Burnable absorbers in nuclear reactors" review Nuclear Engineering and Design 2022 gadolinia`; `gadolinium depletion rate approximately constant self-shielding burnout time proportional to initial gadolinium content per rod PWR BWR gadolinia fuel rod` | R56, R57 |
| S-L9 | Web (extended) | `BWR assembly gadolinia concentration sensitivity "peak" k-inf "GWd/t" 3 wt% Gd2O3 peak at about 8 GWd 5 wt% about 12 GWd lattice calculation results` | none usable |
| S-L10 | Web (extended) | `fresh BWR lattice k-inf increases with enrichment "pcm per" wt% U-235 lattice sensitivity enrichment reactivity coefficient BWR 10x10 hot operating` | R53 |
| S-L11 | Web (extended) | `"number of gadolinia rods" determines initial reactivity holddown "concentration" determines burnout time BWR` | R55 |
| S-L12 | Web | `Advanced Fuel Cycle Cost Basis report INL uranium enrichment SWU conversion fabrication cost per kgHM BWR fuel fabrication cost range`; `"Advanced Fuel Cycle Cost Basis" 2017 edition ... summary table` | R58, R59 |
| S-L13 | Web | `DOE Fundamentals Handbook reactor theory xenon equilibrium 40 to 50 hours samarium equilibrium negative reactivity percent` | R50 (another copy, new locators) |
| S-L14 | Direct fetch | R8 (OSTI 10129674), Tables 1 and 2: uncontrolled hot and cold k-inf | R8 (re-read) |
| S-L15 | Direct fetch | R10 (MITNE-194) for a burnout-time formula | R10 (re-read; no formula found) |
| S-L16 | Direct fetch | R46 (ORNL/TM-2020/1835) for enrichment and gadolinia trends | R46 (re-read) |

Sources read but not kept: B. Akdeniz, PhD thesis, Penn State, 2007 (the gadolinia results were past the extraction limit); S. S. Mustafa, *Scientific Reports* 13, 10518 (2023), doi:10.1038/s41598-023-37615-x (17.9 wt% fuel for a 15-year cycle; outside this range).

## 4. Findings

Notation used in all rules: e = lattice-average U-235 enrichment (wt%); w = Gd2O3 concentration in each gadolinia rod (wt%; w = 0 means no gadolinia); N = number of gadolinia rods (12 for the library); E = exposure (GWd/t). `k_U(e, E)` is the hot k-inf of the same lattice without gadolinia, after xenon and samarium have settled.

### LR-4.1 (Q1) `k0` against enrichment and Gd2O3

**What the sources show.**
- Gadolinia lowers BOL k-inf, and more rods at a higher concentration lower it more (R11 sec. 2.1, p. 6). R11 defines a heavier loading as "more gadolinium rods with higher gadolinium enrichment"; it does not separate rod count from concentration.
- In lattice optimisation studies for LEU+ fuel (5 to 10 wt% U-235) from one laboratory, lattices are kept if their BOC k-inf is between 1.03 and 1.05 (R52 sec. 5.1, p. 19, a feasibility filter; R53 p. 7, a BOC target, lattice averages 4.39 to 7.40 wt%). The cited passages do not state the void fraction; R52 sec. 2.2 gives 40 to 45% as nominal. The same work uses other targets: R52 sec. 5.1 refers to a first-cycle range of 1.05 to 1.15, and R46 (sec. 2, p. 6) designed its lattices for "kinf at BOC to 1.1". So the window is a design target in studies above the library's enrichments, not a single published range for fresh 10x10 lattices. As the enrichment rises, designers add gadolinia to hold the early reactivity down (R53 pp. 38 to 39; R52 p. 19).
- Two published BOL lattices with gadolinia (R8, Tables 1 and 2, CASMO-3G) have hot k-inf at 40% void of 1.0668 (GE11: 3.47 wt% U-235, 7 gadolinia rods at 3 and 4 wt% Gd2O3) and 1.0694 (SPC 9x9: 3.71 wt%, 9 rods at 3.0 wt%).
- Removing the gadolinia rods from a BWR assembly that had burned to 33 to 45 GWd/t raised k-inf by only about 0.004 to 0.005 (R60 p. 17). That is the residual effect, not the BOL hold-down.
- I found no published table of hot BWR k-inf against enrichment at BOL. R60's fit, k = 0.9683 + 0.1197·e − 0.0315·ln(T) − 0.00986·B, is for cold, flooded, cooled spent fuel at 33 to 45 GWd/t. It does not apply at BOL and hot conditions, but it shows that the enrichment effect on k-inf is about 0.12 per wt% at high exposure.

**What I conclude (my interpretation).**
- Without gadolinia, a rough estimate of the BOL sensitivity, from the change of η and of the thermal utilisation f alone, is 0.04 to 0.06 Δk-inf per wt% U-235 between 3.6 and 4.9 wt% (Appendix B). It ignores spectral hardening, which lowers it a little.
- With gadolinia, a 2 wt% Gd2O3 rod is already black to thermal neutrons. So the BOL hold-down depends mainly on N and very little on w. Higher enrichment hardens the spectrum and lowers absorber worth (R46 reports this for the blade), so at fixed N the hold-down falls slightly as e rises.
- The anchors give hold-downs of 0.278 for A (8 rods, 0.035 per rod) and 0.186 for B (5 rods, 0.037 per rod), using their post-burnout lines taken back to E = 0 (Appendix A). Scaled linearly to 12 rods, that gives about 0.42 and `k0` ≈ 0.90 at 4.2 wt%. That is far below the published BOC targets (about 1.03 to 1.1, above). In real lattices the hold-down per rod falls as rods are added, because the rods shadow one another (my interpretation).

**Recommended rule.**
- Without gadolinia: `k0(e) = k_U0(4.2) + α·(e − 4.2)`, with `k_U0(4.2)` = 1.318 (type A's post-burnout line at E = 0; see LR-4.3) and α = 0.05 per wt% U-235 (range 0.04 to 0.06).
- With gadolinia (12 rods): `k0(e, w) = k_U0(e) − H12`, with H12 = 0.30 Δk-inf (range 0.27 to 0.33), independent of w for w = 2 to 8 wt%. Without the optional term below, this gives `k0` of about 1.02 at 4.2 wt% and 1.05 at 4.9 wt%. With the optional term at −0.002 per wt% (adopted in F-0411), `k0` of the 32 gadolinia types is 1.002 to 1.049, and 19 of them are below 1.03 (every type at 4.2 to 4.5 wt%, and the heavier loadings at 4.6 and 4.7 wt%). So the library sits near the low end of, or below, the published BOC targets, which are for LEU+ lattices (my calculation).
- Optional: a slight w dependence of −0.002 per wt% Gd2O3 (range 0 to −0.005), as a light rod is a little less black. **Assumed, no published source found.** R11's heavier loading changes rod count and concentration together (sec. 2.1, p. 6), so it does not give the trend of `k0` with w at a fixed 12 rods.

**Grade.** Moderate that gadolinia lowers `k0` and that a heavier loading (more rods at a higher concentration) lowers it more (R11; R8 consistent). That the hold-down depends mainly on the rod count is my interpretation. Weak to Moderate for the 1.03 to 1.05 window as a reference for this library (R52, R53: a BOC filter in LEU+ optimisation studies from one laboratory, with other targets in the same work). Weak for α (my estimate; no published source found). **Assumed, no published source found** for H12 and for the weak w dependence.

### LR-4.2 (Q2) `E_bo` against Gd2O3 wt%, rod count and enrichment

**What the sources show.**
- Gadolinia burns from the outside inward, "in an onion-skin fashion" (R56 sec. 2.2, pp. 11 to 12). R10 modelled the rod as burning "as a cylinder with decreasing radius" (sec. 5.3.1, "Options Used").
- A lighter loading (fewer rods, lower wt%) peaks earlier; a heavier one peaks later (R11 sec. 2.1, p. 6). R11 does not separate rod count from concentration in the part I could read.
- Published 10x10 designs peak at about 10 to 13 GWd/t. R46 (sec. 2, p. 6) designed for a "gad peaking near 10 GWd/MTU". R51 (Fig. 8) reports that the gadolinia "depletes fully" at about 13 GWd/MT in 10x10 designs with 12 to 14 gadolinia rods. R54 uses a base lattice of 12 rods at 5 wt% Gd2O3 and shows peak-region exposures of about 13 to 14 GWd/t (slide 6 for the base lattice; 13.23 and 14.33 MWd/kgU on slides 9 and 10). None of these gives the concentration together with the peak exposure in text.
- Across enrichments of 4.3 to 7.5 wt% (with the gadolinia redesigned for each), R46 reports gadolinia peaks "at consistent burnups" (sec. 3.2, p. 12). In a PWR study, R57 states that a higher U-235 content delays gadolinium depletion.

**What I conclude (my interpretation).**
- A black rod burns at a rate set by the neutron current into its surface, not by how much gadolinium is inside it. So, to first order, the time and exposure to burnout grow in proportion to the Gd2O3 content of the rod, which at fixed pellet size is in proportion to w.
- The rod count matters less. More rods share the thermal flux, so each burns a little more slowly, but the effect is second order. The library has a fixed N = 12, so this matters only when comparing with A and B.
- From about 5 wt% giving 10 to 14 GWd/t, s is about 2.0 to 2.8 GWd/t per wt%.

**Recommended rule.** `E_bo(w) = s·w`, with s = 2.4 GWd/t per wt% Gd2O3 (range 1.8 to 2.9), independent of N and of e over 3.6 to 4.9 wt%. This gives 4.8, 9.6, 14.4 and 19.2 GWd/t for 2, 4, 6 and 8 wt%. All are below the published bound of about 20 GWd/t (R11). With the upper end of s, 8 wt% passes that bound. s < 2.5 keeps every type below it; s = 2.5 gives exactly 20.0 GWd/t at 8 wt%. An optional enrichment term of `(e/4.2)^m`, with m = 0 to 1, follows R57's direction. **Assumed, no published source found** for m.

**Grade.** Moderate that `E_bo` rises with the loading (R11; R57 and R46 for the enrichment direction, which disagree in emphasis). Weak for the proportional form (my interpretation of R10 and R56). Weak for s (indirect, from R46, R51 and R54, none of which pairs w with the peak exposure in text).

### LR-4.3 (Q3) `k_peak` against enrichment and Gd2O3; residual penalty; the 2.0.0 statement

**What the sources show.**
- After the peak, curves with gadolinia are "virtually the same" as the gadolinia-free curve (R11 p. 6). R51 says designs "behave similarly" once the gadolinia has gone.
- A lighter loading peaks earlier and "significantly higher"; a heavier one peaks later and lower (R11 p. 6).
- A residual penalty remains. For real PWR designs, the reactivity of assemblies with gadolinia was "always less (by as much as 0.5%)" than without, more so at higher loadings, and R55 states this throughout burnup, not only after burnout (R55 sec. 4, p. 67; Fig. 37, p. 50, which R55 says is not for quantifying reactivity effects). R55 is the only source I have for the size. R11's "less than 0.5% Δk" (p. iii) is a different quantity: the sum of criticality-safety penalty factors for transuranic, gadolinium and fission-product nuclides that lack validation data. It does not measure the reactivity gadolinia leaves after burnout. R56 (sec. 3.3.1, p. 21) says Gd2O3 is kept to about 10 wt% or less because of residual absorption. R57 attributes the residual to the gadolinium isotopes left behind.

**What I conclude (my interpretation).**
- In the two-mode form, the peak sits on the post-burnout line, so `k_peak = k_U(e, E_bo) − R(w)`, where R is the residual penalty. The real peak is rounded and lies a little below the corner of two straight lines; I found no source that gives how much.
- On the 2.0.0 statement that the type with more gadolinia (A) "starts lower, burns out later and reaches a higher peak", once enrichment is set aside:
  - *Starts lower:* supported. More rods give a larger hold-down (R11).
  - *Burns out later:* supported if A's Gd2O3 concentration is higher (R11; LR-4.2). Rod count alone has only a weak effect. A's concentration is not stated anywhere.
  - *Higher peak:* **not supported as a gadolinia effect.** At the same enrichment a heavier loading peaks lower, because the peak comes later on a falling line (R11) and the negative effect of gadolinia is larger at higher loading (R55, PWR). A's higher peak comes from its higher enrichment (4.2 against 3.6 wt%). See finding F-0410.

**Recommended rule.** `k_peak(e, w) = k_U0(e) − b(e)·E_bo(w) − R(w)`, with `R(w) = r·w` and r = 0.0006 Δk-inf per wt% Gd2O3 for 12 rods (range 0 to 0.001), so R ≤ 0.005 at 8 wt%. With LR-4.1 and LR-4.4 this fixes the whole post-burnout line by `k_U0(e)` and `b(e)`.

**Grade.** Moderate for the merge with the gadolinia-free curve and for "heavier loading, lower peak" (R11; R51 consistent). Weak to Moderate for a residual of at most about 0.005 (R55 alone: PWR assemblies, throughout burnup). Weak for the linear form of R(w). **Assumed, no published source found** for the rounding at the peak.

### LR-4.4 (Q4) Slope `b` after burnout

**What the sources show.**
- After burnout, the gadolinia curve follows the gadolinia-free curve (R11 p. 6). So `b` does not depend on the gadolinia, apart from the small residual.
- R52 (sec. 5.1, pp. 19 to 20) says that "the higher enrichment lattices with higher Gd2O3 loading sustain kinf" while "the lower enrichment lattices start to decrease in kinf". In R52 the flatter curve comes with more gadolinia, which is still burning, in LEU+ lattices (5 to 10 wt%). So R52 does not separate the enrichment effect from the gadolinia loading, and I do not use it for the post-burnout slope.
- The enrichment effect on k-inf at high exposure (about 0.12 per wt%, R60, cold, flooded, spent fuel) is larger than the BOL effect (LR-4.1). That suggests a flatter k-inf line at higher enrichment (my interpretation). In a 2D nodal context, R1 to R4 state the linear reactivity model in reactivity, with a slope that does not depend on enrichment to first order. That form gives a slightly steeper k-inf slope for a higher k, so the sources do not agree on the sign of the effect.
- The anchors have b = 0.009 (A, 4.2 wt%) and 0.0095 (B, 3.6 wt%). A power law through both gives b ∝ e^−0.35 (Appendix A).

**Recommended rule.** `b(e) = 0.009·(4.2/e)^n` per GWd/t, with n = 0.35 (range 0 to 0.5). It passes through both anchors and gives 0.00853 at 4.9 wt% (0.0085273). `b` does not depend on w.

**Grade.** Moderate that `b` does not depend on gadolinia (R11; R51 consistent). Weak for the direction with enrichment (R60 indirect; R52's effect is confounded with the gadolinia loading; R1 to R4 point the other way in k-inf). **Assumed, no published source found** for n (fitted to the two assumed anchors).

### LR-4.5 (Q5) A single line for fuel without gadolinia

**What the sources show.**
- The linear reactivity model treats reactivity, ρ = 1 − 1/k, as linear in exposure (R1 to R4; RES-LIT-001 sec. 5).
- Xenon reaches equilibrium "in about 40 to 50 hours" after a power change and samarium "in approximately 20 days (500 hours)" (R50, Module 3, pp. 40 and 46 of the DOE training copy).

**What I conclude (my interpretation).**
- At the model's 4.6 MWt per 0.18 tHM bundle (25.6 kW/kg), 2 days is about 0.05 GWd/t and 20 days about 0.51 GWd/t. The xenon and samarium drop is complete well inside the first 2.5 GWd/t depletion step. A line through the post-xenon, post-samarium points, extrapolated back to E = 0, describes the fuel from the first depletion step onward. The real value at E = 0 is higher by the xenon and samarium worth, a few per cent Δk (no published value re-read for this addendum). Only an evaluation at exactly E = 0 sees that difference.
- A straight line in k-inf differs from a straight line in ρ. For k-inf falling from 1.318 to 0.958 over 0 to 40 GWd/t, the best straight line in k-inf stays within 0.021 of the curve, and a chord through the end points within 0.029 (Appendix A). That is within the uncertainty of the assumed parameters.
- So a single mode "does the trick" for fuel without gadolinia, if `k0` is read as the post-xenon, post-samarium line value at E = 0, not the fresh-fuel value. Early plutonium build-up gives a slightly flatter start, but I found no source that gives its size for a BWR lattice.

**Recommended rule.** With w = 0: `E_bo` = 0, `k_peak` = `k0` = `k_U0(e)`, and k-inf = `k_U0(e) − b(e)·E`, with LR-4.1 and LR-4.4.

**Grade.** Moderate for linearity in reactivity (R1 to R4, one line of work). Moderate for the xenon and samarium times (R50, training handbook). Weak for "adequate" (my calculation against an idealised curve, not against lattice data).

### LR-4.6 (Q6) Cold swing

**What the sources show.**
- R8 gives uncontrolled BOL k-inf for two lattices with gadolinia, cold (300 K) and hot. Brought to 45% void by linear interpolation between 40% and 70% void, cold minus hot is 0.061 (GE11) and 0.053 (SPC 9x9) (Appendix A). Both are about twice the model's 0.03.
- The moderator void coefficient becomes more positive (smaller in size) as enrichment rises and more negative as burnup rises. The Doppler coefficient becomes less pronounced as enrichment rises and more pronounced as burnup rises (R46 sec. 3.2, Figs. 7 and 8, pp. 13 to 14).
- I found no source that gives the cold-to-hot difference against enrichment, Gd2O3 or exposure.

**What I conclude (my interpretation).**
- The cold swing is mostly the void and temperature defects. R46's trends suggest the swing grows with burnup and shrinks a little with enrichment. The model's slope, −0.0003 per GWd/t, makes it shrink with burnup. No source supports that sign.
- Across 3.6 to 4.9 wt% and 0 to 8 wt% Gd2O3, I expect the differences between types to be small next to the gap between 0.03 and the R8 values. A per-type rule would add detail with no source behind it.
- Keeping `cold_swing0` = 0.03 and `cold_swing_slope` = 0.0003 for every type is defensible only as a stated assumption, kept so that the library matches A and B. The cold swing affects only the shutdown margin, which limits no core on version 2.0.0 (B-7.6). Changing the values would change the physics, which needs the customer's approval (B-0.1). See finding F-0409.

**Recommended rule.** `cold_swing0` = 0.03 and `cold_swing_slope` = 0.0003 per GWd/t for all 40 types. **Assumed, no published source found** for the values and for their independence of e and w.

**Grade.** Weak (R8 gives one BOL pair, about 0.05 to 0.06; R46 gives trends only).

### LR-4.7 (Q7) Fresh-bundle cost

**What the sources show.**
- The 2017 DOE fuel-cycle cost basis (R58), as tabulated in R59 (Table 2, from R58 Table S-1), gives reference unit costs in 2017 dollars: natural uranium $86/kgU, conversion $13/kgU, enrichment $125/SWU, and BWR UO2 fabrication $400/kgHM.
- Enriching natural gadolinium to Gd-157 adds about $6,000 to $18,000 per PWR assembly (R57, sec. 3.4). That is for enriched gadolinium, and gives an upper bound on how small a gadolinia cost term is next to an assembly's cost. I found no published cost for natural Gd2O3 rods or for their separate fabrication.

**What I conclude (my interpretation).**
- With a tails assay of 0.25 wt% (my assumption), feed per kg of product is F(e) = (e − 0.25)/(0.711 − 0.25), and the separative work is S(e) = V(e/100) + (F − 1)·V(0.0025) − F·V(0.00711), with V(x) = (2x − 1)·ln(x/(1 − x)) and each assay x as a mass fraction. That is the standard value-function form. For 180 kgU, the front-end plus fabrication cost is 0.314 M$ at 3.6 wt% and 0.365 M$ at 4.2 wt%, a ratio of 0.861 (Appendix C). The model's B-to-A ratio, 1.1/1.3 = 0.846, is within 2% of it. An additive scaling (A's cost plus the published difference) would give B 1.25 M$, far from 1.1. So a proportional scaling fits both anchors and an additive one does not.
- The model's absolute costs are about 3.6 times the published front-end plus fabrication cost. They behave like a scaled cost index, not dollars (finding F-0412).

**Recommended rule.** `cost_Musd(e, w) = 1.3 × C(e)/C(4.2) + G(w)`, with `C(e) = F(e)·(86 + 13) + S(e)·125 + 400` in $/kgU. This gives 1.119 M$ at 3.6 wt% (B: 1.1), 1.3 at 4.2 wt% and 1.514 at 4.9 wt%. G(w) is the gadolinia term, G = 0 (range 0 to 0.01 M$ for any w > 0). **Assumed, no published source found** for G.

**Grade.** Moderate for the unit costs (R58 via R59; a DOE reference, read through a secondary table). Moderate for the enrichment arithmetic (standard). Weak for the proportional form (chosen because it fits two assumed anchors). **Assumed, no published source found** for G.

### LR-4.8 (Q8) Typical gadolinia designs in 10x10 assemblies

**What the sources show.**
- Rod counts in published 10x10 designs: 12 to 14 gadolinia rods (R51, Table 1: SVEA-96, ATRIUM-10 and GE-12 with 14, and one design with 12). In an industry study, 5, 6, 7, 8, 10 and 12 rods at 3 to 5 wt% Gd2O3, with a 12-rod, 5 wt% base lattice (R54). Older 9x9 and GE11 lattices have 7 to 9 rods at 3 to 4 wt% (R8). NUREG/CR-7194 uses examples of 6 rods at 4.2 or 5 wt% and 8 rods at 4 wt% (R11 pp. 12 to 14).
- Concentrations: design-optimisation studies allow 4, 6 and 8 wt% (R52 sec. 4.1; R53 p. 7; R53's summary gives 3 to 8). The industry study uses 3 to 5 wt% (R54) and the older lattices 3 and 4 wt% (R8). A criticality scoping study steps 2, 4, 6 and 8 (R61, Table 1). R61 is not a design study: its BWR case has 20 gadolinia rods at 10 to 20 wt% U-235, the loading is raised only as needed to keep keff below 0.94, and the table prints the unit as "wt % Gd", so the values may be Gd rather than Gd2O3. Gd2O3 is "typically up to about 10 wt%" (R56 sec. 3.3.1, p. 21). Real lattices mix several concentrations (R46 p. 8; R54).

**What I conclude (my interpretation).**
- Twelve rods is typical of 10x10 designs. Design studies span about 3 or 4 to 8 wt%. The library's 4 to 8 wt% types are inside that span; 8 wt% is at its heavy end. The 2 wt% types are lighter than any published design loading I found. Using one concentration in all 12 rods is a simplification, because real lattices mix concentrations.
- Plausible concentrations for the anchors, from LR-4.2 (w = `E_bo`/s with s = 1.8 to 2.9 GWd/t per wt%): type A (8 rods, `E_bo` 12.0 GWd/t) about 4 to 7 wt%, central 5.0 wt%; type B (5 rods, `E_bo` 9.0 GWd/t) about 3 to 5 wt%, central 3.75 wt%. Both are inside the published range. Neither value is stated anywhere for A or B.

**Grade.** Moderate for 12 to 14 rods (R51, one peer-reviewed paper; R54 consistent). Moderate for about 3 or 4 to 8 wt% in design studies (R52, R53, R54, R8), typically up to about 10 wt% (R56). The 2 wt% value appears only as a scoping step in R61, a criticality study, possibly in wt% Gd. Weak for A's and B's concentrations (derived through LR-4.2).

## 5. Best practices

- Build the library on one reference, the gadolinia-free line `k_U(e, E)`. Then apply the gadolinia as a hold-down at BOL, a burnout exposure and a residual. This keeps every type consistent with R11's statement that the curves merge after burnout.
- Read `k0` for fuel without gadolinia as the post-xenon, post-samarium value, and say so in the docs.
- Keep A and B unchanged, as the task requires, and treat B as a check rather than a fitting point (LR-4.1, F-0411).
- State for each coefficient whether it is published, estimated or assumed. Most here are estimated or assumed.

## 6. Lessons learned

- Published BWR lattice studies show k-inf curves in figures, not tables. Numbers for a scaling rule need either a lattice-code run or a source whose tables I could reach.
- The parametric gadolinia study in NUREG/CR-7194 (R11, sec. 3.4) is the most likely published source for the gadolinia rules. Its results sit beyond the reach of the text fetch available to me.

## 7. Directions not expected to be fruitful

- **Using R60's enrichment fit at BOL.** It is for cold, flooded, cooled spent fuel at 33 to 45 GWd/t, and it gives about 0.12 per wt%. Applied at BOL and hot conditions, it would overstate the enrichment effect.
- **Scaling the hold-down linearly with rod count from A and B.** It gives `k0` ≈ 0.90 for 12 rods, far below the published BOC targets (LR-4.1).
- **An additive cost rule.** It cannot reproduce both anchors (LR-4.7).

## 8. Disagreements and open problems

- **`b` and enrichment.** The linear reactivity model, with a slope that does not depend on enrichment, gives a steeper k-inf slope at a higher k. R60 (cold, flooded, spent fuel) points to flatter curves at higher enrichment. R52's "sustain kinf" applies to lattices "with higher Gd2O3 loading", so it does not separate enrichment from gadolinia. The anchors (B steeper than A) agree with R60's direction. Open.
- **`E_bo` and enrichment.** R57 (PWR) says a higher enrichment delays gadolinium depletion. R46 reports consistent peak burnups across enrichments, but with the gadolinia redesigned for each. Open; I recommend no enrichment term.
- **The anchors' enrichment effect.** The anchors carry about 0.10 per wt% in k-inf, against 0.04 to 0.06 per wt% in my BOL estimate. At high exposure, R60 shows effects of that size. The gap may come from the different gadolinia of A and B. Open (F-0411).
- **Cold-swing slope sign** (LR-4.6, F-0409).

## 9. Implications I see for this project (my interpretation)

Summary of the recommended rules for the generator notebook. The Architect decides; the Engineer computes. e is in wt% U-235, w in wt% Gd2O3 (0, 2, 4, 6, 8), and N = 12 for w > 0.

| Parameter | Rule | Coefficients (range) | Grade |
|---|---|---|---|
| `k_U0(e)` | 1.318 + α·(e − 4.2) | α = 0.05 per wt% (0.04 to 0.06) | Weak (α estimated) |
| `b(e)` | 0.009·(4.2/e)^n | n = 0.35 (0 to 0.5) | Weak; n assumed |
| `k0`, w = 0 | `k_U0(e)` | — | Moderate form, Weak value |
| `k0`, w > 0 | `k_U0(e)` − H12 [− 0.002·w optional] | H12 = 0.30 (0.27 to 0.33); w term −0.002 per wt% Gd2O3 (0 to −0.005) | Assumed |
| `E_bo` | s·w (0 for w = 0) | s = 2.4 GWd/t per wt% (1.8 to 2.9; < 2.5 keeps 8 wt% below 20 GWd/t; 2.5 gives exactly 20.0) | Weak |
| `k_peak`, w > 0 | `k_U0(e)` − `b(e)`·`E_bo` − r·w | r = 0.0006 per wt% (0 to 0.001) | Weak to Moderate size (R55 alone, PWR), Weak form |
| `k_peak`, w = 0 | `k0` | — | — |
| `cold_swing0`, `cold_swing_slope` | 0.03, 0.0003 per GWd/t, all types | — | Assumed |
| `cost_Musd` | 1.3·C(e)/C(4.2) + G | C as in LR-4.7; G = 0 (0 to 0.01 M$) | Moderate (C), Assumed (G) |

Check points for the notebook (mine, from Appendix A and C): with these rules, B's post-burnout line at 3.6 wt% would be 1.288 − 0.0095·E, against B's own 1.2555 − 0.0095·E. The difference, 0.03, is the enrichment-effect gap of F-0411. B's cost would be 1.119 against 1.1.

Two things follow for the library.
- In the customer's grid the rod count is fixed, so `k0` rises with enrichment at every gadolinia level. Real designs would add gadolinia instead (R53).
- The library family is not a continuation of A and B: they differ in rod count, and their gadolinia concentrations are unknown.

## 10. Terms defined (glossary proposals)

- **Burnout exposure (`E_bo`):** the exposure at which the gadolinia in the burnable absorber rods is essentially used up and the bundle's k-inf reaches its peak.
- **Hold-down:** the k-inf that the gadolinia removes from a fresh bundle, compared with the same bundle without gadolinia.
- **Residual penalty:** the small k-inf a bundle loses for good because of the gadolinia, after the gadolinia has burned out.
- **Onion-skin depletion:** the burning of a strong absorber from its surface inward, so that a shrinking black core remains.
- **Separative work (SWU):** the measure of enrichment effort; its cost is quoted per SWU.
- **Tails assay:** the U-235 content left in the depleted uranium from enrichment.
- **Penalty factor (burnup credit):** a margin added in a criticality-safety analysis to cover nuclides whose cross sections lack validation data. It is not a physical change in reactivity.

## 11. References (new, R51 onward; and earlier references re-read)

Access notes as in RES-LIT-001: [full], [partial], [abstract], [record].

- **[R51]** H. Hernandez-Lopez, G. Alonso, "Fuel assembly design symmetry implications for a boiling water reactor," *Journal of Nuclear Engineering* 7(2), 29 (2026). doi:10.3390/jne7020029. https://www.mdpi.com/2673-4362/7/2/29 [partial; text and Table 1; the paper's rod counts are not fully consistent between text and table; Gd2O3 wt% not stated] Peer reviewed.
- **[R52]** J. W. Bae, U. Mertyurek, M. Asgari, *Light Water Reactor LEU+ Lattice Optimization*, ORNL/TM-2021/2366, Oak Ridge National Laboratory, September 2022. https://info.ornl.gov/sites/publications/Files/Pub172008.pdf [partial; secs. 4.1, 5, 7; pp. 12, 19 to 20, 36] LEU+ lattices (5 to 10 wt% U-235); sec. 2.2 (nominal void 40 to 45%) per QA-CIT-005.
- **[R53]** U. Mertyurek, W. A. Wieselquist, *Assessment of Core Physics Characteristics of Extended Enrichment and Higher Burnup LWR Fuels using the Polaris/PARCS Two-Step Approach, Vol. 2: BWR Fuel*, ORNL/TM-2022/2444, Oak Ridge National Laboratory, August 2023. ADAMS ML23279A041. https://www.nrc.gov/docs/ML2327/ML23279A041.pdf [partial; p. 7, Table 6 p. 13, pp. 38 to 39; figures not readable]
- **[R54]** C. Casado, J. Sabater, J. F. Serrano (ENUSA Industrias Avanzadas), "Peak reactivity characterization and isotopic inventory calculations for BWR criticality applications," presentation, International Workshop on Advances in Applications of Burnup Credit for Spent Fuel Storage, Transport, Reprocessing, and Disposition, Córdoba, Spain, 27 to 30 October 2009 (OECD/NEA). https://www.oecd-nea.org/science/wpncs/buc/workshop-2009/presentations/2.4.Peak-reactivity-characterization.pdf [partial; slides 5 to 19; slide figures not legible] Workshop slides from a fuel vendor; not peer reviewed; used for design ranges only.
- **[R55]** C. E. Sanders, J. C. Wagner, *Study of the Effect of Integral Burnable Absorbers for PWR Burnup Credit*, NUREG/CR-6760 (ORNL/TM-2000/321), U.S. NRC, March 2002. ADAMS ML020770436. https://www.nrc.gov/docs/ML0207/ML020770436.pdf [partial; Tables 4 and 6; secs. 3.3.5 and 4; values on figure axes approximate] PWR, used for the residual penalty only.
- **[R56]** J. A. Evans, D. D. Keiser Jr., M. D. DeHart, K. D. Weaver, *Burnable Absorbers in Nuclear Reactors – A Review*, INL/JOU-21-61443 Rev. 0, Idaho National Laboratory, May 2022. OSTI ID 1908247. https://www.osti.gov/servlets/purl/1908247 [partial; secs. 1 to 4.2] Journal version on ScienceDirect, PII S0029549322000802 (I did not confirm its volume or pages).
- **[R57]** M. J. Bolukbasi, S. C. Middleburgh, M. Dahlfors, W. E. Lee, "Performance and economic assessment of enriched gadolinia burnable absorbers," *Progress in Nuclear Energy* 137, 103752 (2021). https://www.sciencedirect.com/science/article/abs/pii/S0149197021001190 ; text read at https://core.ac.uk/download/511307059.pdf [partial; secs. 2 to 3.4] PWR (AP-1000 type); peer reviewed.
- **[R58]** Idaho, Argonne and Oak Ridge National Laboratories, *Advanced Fuel Cycle Cost Basis – 2017 Edition*, INL/EXT-17-43826, September 2017. OSTI ID 1423891. https://www.osti.gov/biblio/1423891 [record; unit costs taken from R59's copy of Table S-1]
- **[R59]** *Application of sensitivity analysis in DYMOND/Dakota to fuel cycle transition scenarios*, EPJ Nuclear Sciences & Technologies 7, 26 (2021). doi:10.1051/epjn/2021024. OSTI ID 1841572. Table 2: https://www.epj-n.org/articles/epjn/full_html/2021/01/epjn210022/T2.html [partial; Table 2 only; the author names were not shown on the pages I saw (Argonne National Laboratory)] Peer reviewed; cited only as the carrier of R58's Table S-1.
- **[R60]** B. L. Broadhead, *K-Infinite Trends with Burnup, Enrichment, and Cooling Time for BWR Fuel Assemblies*, ORNL/M-6155, Oak Ridge National Laboratory, August 1998. https://core.ac.uk/download/71194209.pdf [partial; Table 5 footnote and p. 17; table body garbled in extraction] Dated; cold, flooded, spent-fuel conditions.
- **[R61]** A. M. Shaw, W. A. Metwally, W. J. Marshall, *Scoping Studies on the Impacts of Increased Enrichment on Nuclear Criticality Safety*, ORNL/TM-2024/3350, Oak Ridge National Laboratory, May 2024. https://info.ornl.gov/sites/publications/Files/Pub212257.pdf [partial; sec. 3, Table 1] Fresh-fuel criticality study at 10 to 20 wt% U-235; cited only for its 2, 4, 6, 8 loading steps; Table 1 prints the unit as "wt % Gd", so they may be Gd rather than Gd2O3. A criticality scoping study, not a design study.

**Re-read for this addendum (2026-12-08).**
- **[R8]** Tables 1 and 2 (uncontrolled k-inf) and the bundle descriptions: SPC 9x9 at 3.71 wt%, 9 rods at 3.0 wt% Gd2O3; GE11 at 3.47 wt%, 7 rods (4 at 4.0 and 3 at 3.0 wt%). One VIM cold value is garbled in extraction; I used the CASMO values.
- **[R10]** Sec. 5.3.1, "Options Used" (burning "as a cylinder with decreasing radius"). The Chapter 8 results remain illegible.
- **[R11]** Sec. 2.1, p. 6 and pp. 12 to 14, 23 to 24. P. iii gives criticality-validation penalty factors, not a residual reactivity (LR-4.3). Sec. 3.4 (the parametric gadolinia study) could not be reached (section 3).
- **[R46]** Secs. 2 and 3.1 to 3.2, pp. 6 to 14 (gadolinia peak near 10 GWd/MTU; lattices designed for "kinf at BOC to 1.1", p. 6; trends of the void and Doppler coefficients and of blade worth).
- **[R50]** Another copy of the same Module 3: DOE NTC training textbook, https://sites.ntc.doe.gov/partners/tr/Training%20Textbooks/10-Nuclear%20Physics-Reactor%20Theory/3-Mod-3%20Nuclear%20Parameters.pdf ; xenon p. 40, samarium p. 46 of that copy. The copy does not print the handbook number; the title and module match R50.

## Appendix A: Anchor, linearity and cold-swing checks (my calculation)

These are research checks, not the library calculation. Run with `python3 -I`.

```python
import numpy as np
# 1. Lines implied by anchors (post-burnout line extrapolated to E=0)
A=dict(e=4.2,N=8,k0=1.04,Ebo=12.0,kp=1.21,b=0.009)
B=dict(e=3.6,N=5,k0=1.07,Ebo=9.0,kp=1.17,b=0.0095)
for n,t in (("A",A),("B",B)):
    kU0=t["kp"]+t["b"]*t["Ebo"]; H=kU0-t["k0"]
    print(n,"implied kU0=%.4f holddown=%.4f per rod=%.4f"%(kU0,H,H/t["N"]))
kUA=lambda E:1.318-0.009*E; kUB=lambda E:1.2555-0.0095*E
for E in (0,10,20,30):
    print("E",E,"kU(A)-kU(B)=%.4f per wt%%=%.4f"%(kUA(E)-kUB(E),(kUA(E)-kUB(E))/0.6))
n=np.log(0.0095/0.009)/np.log(4.2/3.6); print("b ~ e^-n, n=%.3f"%n)
# 2. Straight line in k versus straight line in reactivity, 0..40 GWd/t
k0,k40=1.318,1.318-0.009*40
r0,r40=1-1/k0,1-1/k40
E=np.linspace(0,40,401); rho=r0+(r40-r0)*E/40; k=1/(1-rho)
p=np.polyfit(E,k,1); res=k-np.polyval(p,E)
print("chord max dev=%.4f"%np.max(np.abs(k-(k0+(k40-k0)*E/40))),"LSQ fit slope=%.5f int=%.4f maxdev=%.4f"%(p[0],p[1],np.abs(res).max()))
# 3. Hot k at 45% void interpolated from R8 (CASMO) and cold swing
for name,h40,h70,c in (("GE11",1.06681,1.04807,1.12496),("SPC9x9",1.06942,1.05373,1.11977)):
    h45=h40+(h70-h40)*5/30; print(name,"hot45=%.4f cold-hot45=%.4f cold-hot40=%.4f"%(h45,c-h45,c-h40))
```

Output:
```
A implied kU0=1.3180 holddown=0.2780 per rod=0.0348
B implied kU0=1.2555 holddown=0.1855 per rod=0.0371
E 0 kU(A)-kU(B)=0.0625 per wt%=0.1042
E 10 kU(A)-kU(B)=0.0675 per wt%=0.1125
E 20 kU(A)-kU(B)=0.0725 per wt%=0.1208
E 30 kU(A)-kU(B)=0.0775 per wt%=0.1292
b ~ e^-n, n=0.351
chord max dev=0.0287 LSQ fit slope=-0.00891 int=1.2972 maxdev=0.0208
GE11 hot45=1.0637 cold-hot45=0.0613 cold-hot40=0.0581
SPC9x9 hot45=1.0668 cold-hot45=0.0530 cold-hot40=0.0503
```

Assumption: the anchors' post-burnout lines contain no residual penalty. With a residual of up to 0.005, the implied hold-downs and `k_U0` values move by that amount at most.

## Appendix B: Rough BOL enrichment sensitivity (my estimate)

Only η and f change; p and ε are held fixed; 2200 m/s cross sections; the non-fuel absorption is held fixed at the value that gives f_ref at 4.2 wt%.

```python
nu,sf5,sa5,sa8=2.43,582.6,680.9,2.68
def eta(e): r=(100-e)/e; return nu*sf5/(sa5+r*sa8)
def fuelabs(e): return e*sa5+(100-e)*sa8
for f_ref in (0.90,0.93,0.95):
    q=(1-f_ref)/f_ref*fuelabs(4.2)
    f=lambda e: fuelabs(e)/(fuelabs(e)+q)
    rel=lambda e: eta(e)*f(e)/(eta(4.2)*f(4.2))
    for k_ref in (1.30,1.35):
        print("f_ref",f_ref,"k_ref",k_ref,"dk/de over 3.6-4.9 = %.4f per wt%%"%(k_ref*(rel(4.9)-rel(3.6))/1.3))
```

Output: 0.041 to 0.057 per wt% over f_ref = 0.90 to 0.95 and k_ref = 1.30 to 1.35. I round this to α = 0.05 (0.04 to 0.06). Spectral hardening at higher enrichment, which this ignores, lowers α a little.

## Appendix C: Front-end and fabrication cost against enrichment (my calculation)

Unit costs from R58 via R59 (2017 $); tails 0.25 wt% is my assumption; 180 kgU per bundle (`cycle.assembly_mass_tHM` = 0.18).

```python
import math
def V(x): return (2*x-1)*math.log(x/(1-x))
xf,xt=0.00711,0.0025
Unat,conv,swu,fab=86,13,125,400
m=180.0
for e in [3.6,4.2,4.5,4.9]:
    xp=e/100; F=(xp-xt)/(xf-xt); S=V(xp)+(F-1)*V(xt)-F*V(xf)
    c=F*(Unat+conv)+S*swu+fab
    print(e, round(F,3), round(S,3), round(c,1), round(c*m/1e6,4))
```

Output (e, feed kgU/kgU, SWU/kgU, $/kgU, M$ per bundle):
```
3.6 7.267 5.014 1746.1 0.3143
4.2 8.568 6.246 2029.0 0.3652
4.5 9.219 6.871 2171.6 0.3909
4.9 10.087 7.712 2362.6 0.4253
```
Ratio 3.6 to 4.2: 0.3143/0.3652 = 0.861 (model 0.846). Scaled to A: 3.6 wt% gives 1.119 M$ and 4.9 wt% gives 1.514 M$.
