---
id: DOCS-FRAG-MC01-LIB
type: docs
author_role: researcher
milestone: MC-01
version: 1.3
status: draft
owner: team
inputs: [RES-LIT-003 (v1.2), F-0406, F-0408, "D-0040 (T-MC01-1)", "QA-CIT-005 (v1)", F-0449, F-0450, F-0451, F-0452, F-0453, F-0454, "D-0042 (T-MC01-1b)", F-0485, "D-0043 (T-MC01-1c)", F-0544, F-0568, F-0575, "D-0044 (T-MC01-1d)"]
visible_to: [team-lead, writer, liaison, architect, engineer, qa-reviewer, release-manager]
---

# Basis for the fuel library curves (fragment for the manual)

> Note to the Writer: this fragment states the evidence and the assumptions. The coefficients the Engineer finally uses come from the generator notebook. Where this text gives a coefficient, check it against the notebook before release. Voice: third person, "the developers". The change note below is for the team, not for the manual.

**Change note (v1.3, D-0044, T-MC01-1d; not for the manual).**
- **F-0544.** The table row "−0.002·w term" now gives the range RES-LIT-003 LR-4.1 states, 0 to −0.005, as section 9 of RES-LIT-003 v1.2 now does too. Its grade (Assumed) is unchanged.
- **F-0568.** I added the paragraph "Cost basis" after the table, from RES-LIT-003 LR-4.7 and Appendix C: the tails assay (0.25 wt%, the developers' assumption), the feed and separative-work formulas with the value function, the formula for C(e), and C(e) at the enrichments Appendix C gives (3.6, 4.2, 4.5 and 4.9 wt%). Appendix C gives no value at 4.3, 4.4, 4.6, 4.7 or 4.8 wt%, so the table holds none; the formulas give them. The C row of the table points to the paragraph. I added "Tails assay" to the glossary list, from RES-LIT-003 section 10.
- **F-0575.** The value function V takes the assays as mass fractions (0.0025, 0.00711, e/100), not in wt%. The paragraph says so.
No other claim, value, grade or reference number changed.

**Change note (v1.2, D-0043, T-MC01-1c; not for the manual).** For F-0485, I added two parts that the Writer needs from RES-LIT-003, which is not a Writer input: the table "Coefficients, ranges and grades" (from RES-LIT-003 section 9) and the list "Terms for the glossary" (from RES-LIT-003 section 10). I copied every central value, range and grade from section 9 and added none; where section 9 gives no range, the table says so. Reference numbers in the grades are this fragment's (section 9's R55 is [3] here). No claim, rule value or reference number of v1.1 changed.

**Change note (v1.1, D-0042, T-MC01-1b; not for the manual).** I corrected claims that went beyond the sources' words, after the citation review QA-CIT-005. No rule value changed. The reference numbering is unchanged (1 to 12).
- **F-0449.** The residual penalty no longer cites [1]. NUREG/CR-7194's "less than 0.5% Δk" is a sum of criticality-validation penalty factors, not a residual after burnout. The statement now rests on [3] alone, stated as PWR and throughout burnup, with its grade.
- **F-0450.** The 1.03 to 1.05 window is now described as a BOC filter in LEU+ (5 to 10 wt%) optimisation studies from one laboratory, with the other targets of the same work (1.05 to 1.15 [5]; about 1.1 [9]). "This value places the library inside the published design range" is replaced by the true statement: `k0` of the gadolinia types is 1.002 to 1.049, 19 of 32 below 1.03, so the library sits near the low end of, or below, these targets.
- **F-0451.** The fragment did not cite R52's "sustain kinf". No change needed; the slope bullet already says it is fitted, not published.
- **F-0452.** "Design studies use 2 to 8 wt% Gd2O3 [5, 6]" is replaced by "about 3 to 8 wt% [5]; a criticality scoping study steps 2 to 8 [6]", with [6]'s unit. "The library's 12 rods at 2 to 8 wt% is therefore typical" is narrowed: the 2 wt% types are lighter than any published design loading.
- **F-0453.** The hold-down bullet now gives the adopted −0.002 per wt% term and says that no published source gives `k0` against concentration at a fixed rod count; [1]'s "heavier loading" changes rods and concentration together.
- **F-0454.** "Fresh" is replaced by "beginning-of-cycle (BOC)" where [5] says BOC.
- **Re-check of every citing sentence (root cause).** Further changes: [2] is quoted as "typically up to about 10 wt%" rather than "the practical upper limit"; the burnout peaks of 10 to 14 GWd/t now say that only [10] states a loading (12 rods at 5 wt%); the 0.02 linearity figure is marked as the developers' calculation; the cold-minus-hot values of [12] are marked as two older lattices; "to hold fresh-fuel k-inf in a narrow band [5]" now follows the source ("to hold reactivity down early in the cycle").

**What the curves are.** Each library type has the same two-mode k-inf curve as fuel types A and B: hot k-inf at about 45% void with the control rods out. With gadolinia, k-inf rises in a straight line from its beginning-of-life value `k0` to a peak `k_peak` at the burnout exposure `E_bo`, then falls with slope `b`. Without gadolinia, the curve is one straight line, `k0 − b·E`. All values are assumed. The developers derived them from a few rules, set out below, anchored on fuel type A (4.2 wt% U-235).

**What the published sources show.**
- Gadolinia lowers a fresh bundle's k-inf. Reactivity then rises to a single peak, below about 20 GWd/t in modern designs, and afterwards follows the curve of the same fuel without gadolinia [1].
- A lighter gadolinia loading peaks earlier and higher; a heavier loading peaks later and lower [1]. In [1], a heavier loading means more gadolinia rods at a higher gadolinia concentration; the source does not separate the two.
- Gadolinia burns from the outside of the pellet inward [2]. This is why the burnout exposure depends mainly on how much gadolinia each rod holds, and the drop in fresh-fuel k-inf depends mainly on how many rods there are. That reading is the developers' own, not a statement of the sources.
- In one study of PWR assemblies, the reactivity with gadolinia was always lower than without, by up to about 0.5% Δk, more so at higher gadolinia loadings, throughout burnup [3]. The developers found no BWR source for the size of this residual. Evidence grade: weak to moderate (one PWR report).
- Modern 10x10 assemblies carry about 12 to 14 gadolinia rods [4]. Design studies use about 3 to 8 wt% Gd2O3 [5]; a criticality scoping study steps the loading through 2, 4, 6 and 8 wt% [6], with the unit printed as "wt % Gd". Gd2O3 is typically kept to about 10 wt% or less [2]. The library's 12 rods is therefore typical. Its 4 to 8 wt% types lie inside the design-study range; its 2 wt% types are lighter than any published design loading the developers found.
- Lattice optimisation studies for higher-enrichment fuel (5 to 10 wt% U-235) from one laboratory keep lattices whose beginning-of-cycle (BOC) k-inf is between about 1.03 and 1.05 [5]. The same body of work also uses other targets: 1.05 to 1.15 for the first cycle [5], and about 1.1 at BOC [9]. Evidence grade: weak to moderate as a reference for this library, whose enrichments are lower.
- Xenon settles within about 2 days and samarium within about 20 days of operation [7]. At the model's bundle power, that is less than 0.6 GWd/t, inside the first depletion step.
- Fresh-fuel cost follows the uranium feed, the conversion, the separative work and the fabrication. Reference unit costs are $86/kgU, $13/kgU, $125/SWU and $400/kgU (2017 dollars) [8].

**What the developers assumed** (no published source gives these values):
- The k-inf of fuel without gadolinia rises with enrichment by about 0.05 per wt% U-235. This is the developers' estimate from simple reactor physics.
- The post-burnout slope `b` falls slightly as enrichment rises. It is fitted through types A and B.
- Twelve gadolinia rods lower fresh-fuel k-inf by about 0.30, plus a further 0.002 per wt% Gd2O3. Assumed, no published source found, for both values: in particular, no published source gives how `k0` changes with the concentration at a fixed number of rods. With these values, `k0` of the 32 gadolinia types is 1.002 to 1.049, and 19 of them are below 1.03. The library therefore sits near the low end of, or below, the published BOC targets [5, 9], which are for higher-enrichment lattices.
- The burnout exposure is proportional to the Gd2O3 concentration, at about 2.4 GWd/t per wt%. This value is consistent with published peaks of about 10 to 14 GWd/t in 10x10 designs [4, 9, 10]. Only [10] states the loading with the peak: 12 rods at 5 wt% Gd2O3.
- The peak lies on the post-burnout line, less a residual penalty of up to about 0.005 at 8 wt%. Assumed, no published source found, for the linear form; the size is guided by [3].
- For fuel without gadolinia, `k0` is the value after xenon and samarium have settled. A single straight line in k-inf then stays within about 0.02 of a straight line in reactivity, the standard linear reactivity model [11], over 0 to 40 GWd/t. The 0.02 is the developers' own calculation.
- The cold-minus-hot difference keeps the values of types A and B (0.03, falling by 0.0003 per GWd/t) for every type. Published fresh-fuel values for two older lattices are larger, about 0.05 to 0.06 [12]. The developers kept the A and B values so that all types are treated alike. The difference matters only for the shutdown margin.
- Cost is type A's cost, 1.3 M$, scaled by the ratio of the front-end plus fabrication cost at each enrichment to that at 4.2 wt%. This scaling reproduces type B's cost within 2%. The model's costs are about 3.6 times the reference front-end plus fabrication cost, so they are best read as a relative cost index. Gadolinia adds no cost.

**Coefficients, ranges and grades.** The table gives, for each coefficient of the rules above, the central value the library uses, the range the developers consider, and the evidence grade. Here e is the enrichment in wt% U-235 and w the Gd2O3 content in wt% in each gadolinia rod.

| Coefficient | Where it enters | Central value | Range | Grade |
|---|---|---|---|---|
| α | k-inf of fuel without gadolinia: 1.318 + α·(e − 4.2) | 0.05 per wt% U-235 | 0.04 to 0.06 | Weak (α estimated) |
| n | post-burnout slope: b = 0.009·(4.2/e)^n per GWd/t | 0.35 | 0 to 0.5 | Weak; n assumed |
| H12 | hold-down of 12 gadolinia rods: `k0` = k-inf without gadolinia − H12 | 0.30 | 0.27 to 0.33 | Assumed |
| −0.002·w term | optional further drop of `k0` per wt% Gd2O3 (adopted in the library) | −0.002 per wt% Gd2O3 | 0 to −0.005 | Assumed |
| s | burnout exposure: `E_bo` = s·w | 2.4 GWd/t per wt% Gd2O3 | 1.8 to 2.9 (below 2.5 keeps the 8 wt% types below 20 GWd/t; 2.5 gives exactly 20.0) | Weak |
| r | residual penalty at the peak: r·w | 0.0006 per wt% Gd2O3 | 0 to 0.001 | Weak to moderate for the size (one PWR report [3]); weak for the form |
| C | cost scaling: `cost_Musd` = 1.3·C(e)/C(4.2) + G, with C(e) the front-end plus fabrication cost at enrichment e from the unit costs of [8] (see "Cost basis" below) | follows from the unit costs of [8] | no range given | Moderate |
| G | cost of the gadolinia in the same rule | 0 M$ | 0 to 0.01 M$ | Assumed |

The library uses the central values. The cold swing (0.03, falling by 0.0003 per GWd/t, for every type) has no range; it is assumed.

**Cost basis.** C(e) is the front-end plus fabrication cost of 1 kg of uranium enriched to e wt% U-235, in 2017 dollars per kgU, from the unit costs of [8]:

C(e) = F(e)·(86 + 13) + S(e)·125 + 400

- F(e) is the feed: the kilograms of natural uranium needed for 1 kg of product, F(e) = (e − 0.25)/(0.711 − 0.25), with e in wt% U-235. Here 0.711 wt% is the U-235 content of natural uranium, and 0.25 wt% is the tails assay, the U-235 content left in the depleted uranium. The tails assay of 0.25 wt% is the developers' assumption.
- S(e) is the separative work per kg of product, in SWU: S(e) = V(x_p) + (F − 1)·V(x_t) − F·V(x_f), with the value function V(x) = (2x − 1)·ln(x/(1 − x)). This is the standard value-function form. In V, each assay is a mass fraction, not a percentage: x_p = e/100 for the product, x_t = 0.0025 for the tails and x_f = 0.00711 for natural uranium.
- A bundle holds 180 kgU (0.18 tHM), so the cost per bundle is 180·C(e).

The developers' values at four enrichments:

| Enrichment (wt% U-235) | Feed (kgU per kgU of product) | Separative work (SWU per kgU) | C(e) ($/kgU) | C(e) per bundle (M$) |
|---|---|---|---|---|
| 3.6 (type B) | 7.267 | 5.014 | 1746.1 | 0.3143 |
| 4.2 (type A) | 8.568 | 6.246 | 2029.0 | 0.3652 |
| 4.5 | 9.219 | 6.871 | 2171.6 | 0.3909 |
| 4.9 | 10.087 | 7.712 | 2362.6 | 0.4253 |

The ratio C(3.6)/C(4.2) is 0.861; the model's ratio of type B's cost to type A's, 1.1/1.3, is 0.846. The rule gives 1.119 M$ at 3.6 wt% and 1.514 M$ at 4.9 wt%. The other library enrichments (4.3, 4.4, 4.6, 4.7 and 4.8 wt%) follow from the same formulas.

**What the library is not.** In design studies, the gadolinia loading rises with enrichment to hold reactivity down early in the cycle [5]. In the library the rod count is fixed, so fresh-fuel k-inf rises with enrichment. Types A and B (8 and 5 rods) are not members of the library family.

**Terms for the glossary** (plain-language proposals for terms that the fuel-library chapter uses, or for the ideas it describes):
- **Burnout exposure (`E_bo`):** the exposure at which the gadolinia in the gadolinia rods is essentially used up, so that the bundle's k-inf reaches its peak.
- **Hold-down:** how much k-inf the gadolinia takes away from a fresh bundle, compared with the same bundle without gadolinia.
- **Residual penalty:** the small amount of k-inf a bundle loses for good because of the gadolinia, even after the gadolinia has burned out.
- **Onion-skin depletion:** the way a strong absorber such as gadolinia burns from the surface of the pellet inward, leaving a shrinking black core.
- **Separative work (SWU):** the measure of the effort needed to enrich uranium; its cost is quoted per SWU.
- **Tails assay:** the U-235 content left in the depleted uranium from enrichment.

**References**
1. W. J. Marshall et al., *Technical Basis for Peak Reactivity Burnup Credit for BWR Spent Nuclear Fuel in Storage and Transportation Systems*, NUREG/CR-7194, U.S. NRC, April 2015, sec. 2.1. ADAMS ML15097A186.
2. J. A. Evans, D. D. Keiser Jr., M. D. DeHart, K. D. Weaver, *Burnable Absorbers in Nuclear Reactors – A Review*, INL/JOU-21-61443, Idaho National Laboratory, 2022. OSTI ID 1908247.
3. C. E. Sanders, J. C. Wagner, *Study of the Effect of Integral Burnable Absorbers for PWR Burnup Credit*, NUREG/CR-6760, U.S. NRC, March 2002, sec. 4. ADAMS ML020770436.
4. H. Hernandez-Lopez, G. Alonso, "Fuel assembly design symmetry implications for a boiling water reactor," *Journal of Nuclear Engineering* 7(2), 29 (2026). doi:10.3390/jne7020029.
5. J. W. Bae, U. Mertyurek, M. Asgari, *Light Water Reactor LEU+ Lattice Optimization*, ORNL/TM-2021/2366, Oak Ridge National Laboratory, 2022; and U. Mertyurek, W. A. Wieselquist, *Assessment of Core Physics Characteristics of Extended Enrichment and Higher Burnup LWR Fuels using the Polaris/PARCS Two-Step Approach, Vol. 2: BWR Fuel*, ORNL/TM-2022/2444, 2023, ADAMS ML23279A041.
6. A. M. Shaw, W. A. Metwally, W. J. Marshall, *Scoping Studies on the Impacts of Increased Enrichment on Nuclear Criticality Safety*, ORNL/TM-2024/3350, Oak Ridge National Laboratory, 2024.
7. U.S. Department of Energy, *DOE Fundamentals Handbook: Nuclear Physics and Reactor Theory*, Vol. 2, DOE-HDBK-1019/2-93, Module 3 (xenon and samarium). OSTI ID 10144945.
8. *Advanced Fuel Cycle Cost Basis – 2017 Edition*, INL/EXT-17-43826, Idaho National Laboratory, 2017 (OSTI ID 1423891), Table S-1, as reproduced in *EPJ Nuclear Sciences & Technologies* 7, 26 (2021), doi:10.1051/epjn/2021024.
9. R. Cumberland et al., *Isotopic and Fuel Lattice Parameter Trends in Extended Enrichment and Higher Burnup LWR Fuel, Vol. II: BWR Fuel*, ORNL/TM-2020/1835, Oak Ridge National Laboratory, 2021.
10. C. Casado, J. Sabater, J. F. Serrano, "Peak reactivity characterization and isotopic inventory calculations for BWR criticality applications," OECD/NEA burnup credit workshop, Córdoba, 2009 (presentation; not peer reviewed).
11. M. J. Driscoll, T. J. Downar, E. E. Pilat, *The Linear Reactivity Model for Nuclear Fuel Management*, American Nuclear Society, 1990.
12. A. S. Pallotta, R. N. Blomquist, "VIM Monte Carlo versus CASMO comparisons for BWR advanced fuel designs," Argonne National Laboratory, ANL/RA/CP--81715, c. 1994, Tables 1 and 2. OSTI ID 10129674.
