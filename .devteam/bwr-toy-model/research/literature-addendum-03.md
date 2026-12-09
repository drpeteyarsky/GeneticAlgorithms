---
id: RES-LIT-004
type: literature-review
author_role: researcher
milestone: MX1 (MC-02)
version: 1
status: draft
owner: team
inputs: [F-0783, "RES-LIT-003 (literature-addendum-02, v1.2; form and grading only)", "SPEC-COMP-MC02-LOADINGS (v1, sec. 3.2 only)", FB-0002, "D-0051 (T-MC02-R1)"]
visible_to: [team-lead, liaison, architect, researcher, writer, qa-reviewer, engineer, release-manager]
---

# Literature addendum 03: sources for the assembly loading basis (MC-02)

Targeted addendum to RES-LIT-003 (literature-addendum-02) for T-MC02-R1 and finding F-0783. Sections follow C21, scoped to the question. Grades follow RES-LIT-003: strong (several independent sources), moderate (one good source), weak (indirect or dated). New references continue from R61 in RES-LIT-003 and start at R62 (section 11). This is documentation only. I change no value.

## 1. Summary for the team

I looked for a citable source for each number in the loading basis of SPEC-COMP-MC02-LOADINGS 3.2 that RES-LIT-003 did not source.

- **3.81 m active height: sourced, Moderate.** An ORNL reference report lists the GE14 10x10 assembly with an active fuel rod length of 381 cm (R62, Table 21). A GE Hitachi licensing report gives 3810 mm as the typical BWR/4-6 active fuel length (R64, vendor). An ORNL burnup-credit model of GE14 uses 25 axial nodes of 6 in, 150 in in all (R66, indirect).
- **92 fuel rods: sourced, Moderate. "Full length" is not.** The same ORNL table lists 92 fuel rods for GE14 (R62). GE14 and GNF2 have 92 fuel rods and two large water rods in a 10x10 array, but 14 of the 92 are part-length rods; 78 are full length (R62 sec. 2.2.1.1; R63; R64; R65). So "92 rods treated as full length" is a simplification of the basis, not a published design. I raise F-0855 (owner: customer).
- **U-235 and U-238 molar masses: the values are sourced, but not by AME2020.** 235.0439299 and 238.0507882 g/mol are the AME2003 atomic masses (R68), rounded to 7 decimals. AME2020 gives 235.043928117 and 238.050786936 u (R67). The label "AME2020" in LOADINGS 3.2 is wrong. The difference changes no stored loading: at most 4e-10 kg/m against a 1e-6 rounding step (Appendix A). I raise F-0854 (owner: customer, as D-0051 asks for any contradiction).
- **O = 15.999 g/mol: sourced, Moderate.** 15.999 is the IUPAC conventional atomic weight of oxygen in the 2013 report (R69, Table 3). The 2021 report gives the same 15.999 as the "abridged standard atomic weight", which it says replaces the former conventional atomic weights (R70, Table 1).
- **Bonus, related to LR-4.7 of RES-LIT-003.** The ORNL table gives an average initial uranium mass of 179.25 kg per GE14 assembly (range 173.67 to 183.37 kg) (R62, Table 21). That is consistent with the 180 kgU basis.

Nothing in this addendum is "assumed, no published source found". The full-length treatment of all 92 rods is an assumption of the basis; the sources contradict it (F-0855).

## 2. Research questions

- **Q1** What source gives a 3.81 m (150 in) active fuel height for a BWR assembly?
- **Q2** What source gives 92 fuel rods per assembly (a 10x10 lattice with water rods), and are they full length?
- **Q3** What source gives U-235 = 235.0439299 g/mol and U-238 = 238.0507882 g/mol, and are these the AME2020 values?
- **Q4** What source gives O = 15.999 g/mol as the IUPAC conventional atomic weight?

## 3. Search record

All searches were made on 2026-12-09 with the general web search tool. Pages were read with a text-extraction fetch, which returns about the first 100,000 to 120,000 characters of a document. Two hosts of the atomic mass tables (IAEA AMDC, IMP Lanzhou) and the ANL copy were refused by the network proxy (HTTP 403). I read the AME2020 and AME2003 table files from copies kept in public software repositories on GitHub, whose headers name the publication (S-M7, S-M8). Two pages (a BAM repository PDF and a Debian source file) returned only a bot check.

| # | Where | Query or target | Kept |
|---|---|---|---|
| S-M1 | Web | `GNF2 10x10 fuel assembly 92 fuel rods 78 full length 14 part length active fuel length 150 inches NRC` | R63, R64 |
| S-M2 | Web | `ORNL report GE14 10x10 assembly 92 fuel rods 14 part-length active fuel length 381 cm` | R62, R65; ORNL/TM-2023/2991 read, not kept (7x7 and 8x8 only) |
| S-M3 | Web | `NRC safety evaluation GE14 fuel "150 inches" active fuel length 10x10 92 rods` | none new (GNF S-0000-0086-4470 read: 92 rods, 14 part length, no length; vendor, not kept) |
| S-M4 | Web | `BWR 10x10 assembly "92 fuel rods" "active fuel length" 150 in OSTI report` | none new (R46 of RES-LIT-001 re-checked: no rod count or height in the record) |
| S-M5 | Web | `NUREG/CR BWR GE14 assembly model "381 cm" active fuel height 92 fuel rods part-length` | R66; NEDO-33237 read, not kept (lengths redacted) |
| S-M6 | Web | `AME2020 atomic mass evaluation Wang Chinese Physics C 45 030003 U-235 235.0439299`; `AME2020 mass_1.mas20 txt amdc iaea` | R67 (record; the IAEA PDF copy was cut off before A = 109) |
| S-M7 | GitHub code search, then direct fetch | `235043928`; `mass_1.mas20`; file `openmc/data/mass_1.mas20.txt` in the OpenMC repository | R67 (table file, U and O rows) |
| S-M8 | GitHub code search, then direct fetch | `235.0439299`; `238.0507882`; `mass.mas03`; file `molmod/data/mass.mas03` in the molmod repository | R68 (table file, U rows) |
| S-M9 | Direct fetch | NIST "Atomic Weights and Isotopic Compositions", uranium and oxygen pages | none (U-235 235.0439301, U-238 238.0507884, no source edition named; O interval only) |
| S-M10 | Web | `IUPAC standard atomic weights oxygen conventional atomic weight 15.999` | CIAAW oxygen page and IUPAC 2019 web table read (interval; 2019 table shows 15.9995 with no "conventional" label); led to R69, R70 |
| S-M11 | Web | `Prohaska 2022 "Standard atomic weights of the elements 2021" Pure and Applied Chemistry 94 573 conventional atomic weight` | R70 |
| S-M12 | Web | `Meija 2016 "Atomic weights of the elements 2013" Pure Appl. Chem. 88 265 conventional atomic weights table oxygen 15.999` | R69 |

## 4. Findings

### LR-4.1 (Q1) Active fuel height 3.81 m (150 in)

**What the sources show.**
- ORNL's reference report on fuel assemblies for source-term calculations lists the GE14 10x10 assembly (class G4610G14) with an active fuel rod length of 381 cm (R62, Table 21, "Fuel region characteristics for the BWR/4–6 fuel class", p. 16).
- A GE Hitachi licensing report gives the typical BWR/4-6 assembly active fuel length as 3810 mm, and the same for the BWRX-300 (R64, Table 2-1, p. 5). It is vendor material, consistent with R62.
- An ORNL burnup-credit study models GE14 in 25 axial nodes, each 6 in (15.24 cm), which is 150 in (R66). This is a model height, not a design statement.
- Not every BWR has this height: an ORNL benchmark of Hatch Unit 1 (7x7 and 8x8 fuel) models 365.76 cm and notes the actual fuel height is 381 cm (ORNL/TM-2023/2991, Table 2.2; read, not kept as a reference because it covers older lattices). The GNF2 long and short part-length rods have 2591 mm and 1372 mm of active fuel (R64, Table 2-1).

**What I conclude (my interpretation).** 3.81 m is the published full-length active fuel length of GE14 and of typical BWR/4-6 assemblies. It fits a 10x10 assembly of the kind the basis describes.

**Grade.** Moderate (R62, one national-laboratory report; R64 vendor, consistent; R66 indirect).

### LR-4.2 (Q2) 92 fuel rods, and whether they are full length

**What the sources show.**
- ORNL lists 92 fuel rods and 2 water rods in a 10x10 array for GE14 (R62, Table 21, p. 16). It adds that a GE14 bundle typically has 14 partial-length fuel rods, with a nominal active length of 213.36 cm (R62, sec. 2.2.1.1, p. 17, citing a plant UFSAR).
- GNF2 "consists of 92 fuel rods and two large central water rods" in a 10x10 array; the two water rods take eight rod positions; 14 positions hold part-length rods; Table 2-1 lists 78 full-length rods for both GE14 and GNF2 (R63, sec. 2.0, sec. 2.2.1, Table 2-1; R64, sec. 2.0, Table 2-1). GNF2 has 8 long part-length rods (about two thirds of full length) and 6 short ones (R63; R64). Both are vendor reports.
- NUREG/CR-7162 describes a measured GE14 (10x10) assembly whose 14 partial-length rod locations are water above the part-length zone (R65, sec. 3.3.1, p. 25).

**What I conclude (my interpretation).**
- 92 fuel rods per 10x10 assembly with water rods is the published count for GE14 and GNF2.
- Treating all 92 as full length is a simplification. With 180 kgU fixed per bundle and the same uranium per unit length in every rod, a full-length rod holds about 180/85.6 = 2.10 kg (GNF2) or 180/85.8 = 2.10 kg (GE14) of uranium, not 180/92 = 1.96 kg. If the gadolinia rods are full length (I found no source on that point for these designs), the basis gives about 7% less Gd2O3 per metre than such an assembly would (Appendix A). The U-235 loading does not depend on N. The basis is the customer's (decision #31), so I raise F-0855 and propose no value.

**Grade.** Moderate for 92 rods (R62; R63, R64 vendor, consistent). Moderate that 14 of the 92 are part length (R62; R65; R63, R64 consistent). "All 92 full length" is contradicted by these sources and is an assumption of the basis.

### LR-4.3 (Q3) U-235 and U-238 molar masses

**What the sources show.**
- AME2020 (R67) gives the atomic mass of U-235 as 235 043 928.117 ± 1.198 µu and of U-238 as 238 050 786.936 ± 1.601 µu, that is 235.0439281 and 238.0507869 u to 7 decimals (table file mass_1.mas20, rows 92-235 and 92-238; file header names Wang et al., Chinese Physics C 45, 030003, March 2021).
- AME2003 (R68) gives 235 043 929.918 ± 1.957 µu and 238 050 788.247 ± 2.044 µu, that is 235.0439299 and 238.0507882 u to 7 decimals (table file mass.mas03; header names Audi, Wapstra and Thibault, Nuclear Physics A729, 337, 2003).
- The NIST isotopic-composition page shows yet other values, 235.0439301(19) and 238.0507884(20), without naming the evaluation (S-M9).
- The atomic mass in u equals the molar mass in g/mol to well within these digits.

**What I conclude (my interpretation).**
- The two values in LOADINGS 3.2 are AME2003, not AME2020. They differ from AME2020 by +1.8e-6 (U-235) and +1.3e-6 (U-238) g/mol, about the size of the AME2003 uncertainty.
- Applied to the formulas of 3.2, the difference moves `u235_kg_per_m` not at all and `gd2o3_kg_per_m` by at most 4e-10 kg/m for A, B, E45G4 and E49G8, against the 1e-6 rounding of the stored value. No stored loading changes (Appendix A). Either the label or the values can be corrected without changing any number in the data file; that choice is the customer's (F-0854).

**Grade.** Moderate (one evaluation per value set; the evaluation is the governing consensus table, and I read the table rows themselves). The "AME2020" label is contradicted (R67).

### LR-4.4 (Q4) Oxygen 15.999 g/mol

**What the sources show.**
- The IUPAC 2013 report lists 15.999 as the conventional atomic weight of oxygen (R69, sec. 7, Table 3). Conventional values serve users who need one number for an unspecified sample, such as trade and commerce.
- The standard atomic weight of oxygen is the interval [15.999 03, 15.999 77] (R70, Table 1; CIAAW oxygen page, S-M10).
- The 2021 report gives 15.999 ± 0.001 as the abridged standard atomic weight of oxygen, and says the abridged values replace the former conventional atomic weights (R70, Table 1 and text).

**What I conclude (my interpretation).** 15.999 is correct. "IUPAC conventional atomic weight" is the 2013 wording; the current (2021) wording is "abridged standard atomic weight". The Writer may cite either report; citing R70 with the current term is the more up-to-date form. The value is the same, so I raise no finding.

**Grade.** Moderate (one standards body, two of its reports agreeing).

## 5. Best practices

- Cite an atomic mass evaluation by edition, and take the value from that edition's table, because editions differ in the sixth or seventh decimal (LR-4.3).
- For a 10x10 BWR assembly, state the rod count with its part-length rods, or say that the model treats all rods as full length (LR-4.2).

## 6. Lessons learned

- Many software libraries still carry AME2003 isotope masses (S-M8 found them in several widely used packages). A value copied from such a library can be labelled with a later edition by mistake.

## 7. Directions not expected to be fruitful

- NRC licensing topical reports for GE14 and GNF2 redact the active fuel lengths (NEDO-33270 Table 2-1; NEDO-33237 Table 2-1). The non-proprietary GE Hitachi report to the Canadian regulator (R64) and the ORNL reference report (R62) state them.

## 8. Disagreements and open problems

- Whether the gadolinia rods of GE14 or GNF2 are full length: I found no public source. It sets whether the 7% figure of LR-4.2 applies (F-0855).
- NIST's isotope page (S-M9) differs from both AME2003 and AME2020 in the seventh decimal. I did not find which evaluation it uses.

## 9. Implications I see for this project (my interpretation)

| Basis item (LOADINGS 3.2) | Source | Grade | Note |
|---|---|---|---|
| Active height 3.81 m (150 in) | R62 Table 21 (381 cm, GE14); R64 Table 2-1 (3810 mm, vendor) | Moderate | |
| 92 fuel rods | R62 Table 21 (GE14); R63, R64 (GNF2, vendor) | Moderate | 14 are part length, 78 full length (R62, R63, R64, R65); "full length" is an assumption (F-0855) |
| U-235 235.0439299, U-238 238.0507882 g/mol | R68 (AME2003) | Moderate | Not AME2020; AME2020 gives 235.043928117 and 238.050786936 (R67); no stored value changes (F-0854) |
| O 15.999 g/mol | R69 Table 3 (conventional, 2013); R70 Table 1 (abridged, 2021) | Moderate | |
| (Related) 180 kgU per assembly | R62 Table 21: 179.25 kg average for GE14 | Moderate | Consistent with LR-4.7 of RES-LIT-003 |

## 10. Terms defined (glossary proposals)

- **Active fuel length (active height):** the length of a fuel rod that holds fuel, without end plugs and plenum.
- **Part-length rod:** a fuel rod shorter than the others, ending part way up the assembly; above it the position holds water.
- **Water rod:** a large tube in the lattice that carries water instead of fuel, to moderate the centre of the assembly.
- **Atomic mass evaluation (AME):** the periodic consensus table of the masses of all known nuclides; editions include 2003, 2012, 2016 and 2020.
- **Standard atomic weight / abridged (formerly conventional) atomic weight:** IUPAC's atomic weight of an element in natural materials; where it is an interval, IUPAC gives one rounded value for everyday use.

## 11. References (new, R62 onward)

Access notes as in RES-LIT-001: [full], [partial], [abstract], [record].

- **[R62]** G. Radulescu, B. R. Grogan, K. Banerjee, *Fuel Assembly Reference Information for SNF Radiation Source Term Calculations*, ORNL/SPR-2021/2093, Oak Ridge National Laboratory, September 2021. https://info.ornl.gov/sites/publications/Files/Pub160949.pdf [partial; Table 21 p. 16, sec. 2.2.1.1 p. 17; page numbers from the extracted text] National laboratory report.
- **[R63]** Global Nuclear Fuel – Americas, *GNF2 Advantage Generic Compliance with NEDE-24011-P-A (GESTAR II)*, NEDO-33270 Revision 2 (non-proprietary), June 2009 (MFN 09-436, Enclosure 2). ADAMS ML091830618. https://www.nrc.gov/docs/ML0918/ML091830618.pdf [partial; sec. 2.0, sec. 2.2.1, Table 2-1; lengths redacted] Vendor licensing report to the NRC; used only as consistent support.
- **[R64]** GE Hitachi Nuclear Energy, *BWRX-300 Darlington New Nuclear Project (DNNP) GNF2 Fuel Design, Qualification, and BWR Fuel Licensing*, NEDO-33977 Revision 1 (non-proprietary), May 2023. Canadian Nuclear Safety Commission reference document CMD24-H3. https://api.cnsc-ccsn.gc.ca/dms/digital-medias/CMD24-H3-Ref-BWRX-300-DNNP-GNF2-Fuel-Design-Qualification-and-BWR-Fuel-Licensing-Non-Proprietary-Information.PDF/object [partial; sec. 2.0 p. 2, Table 2-1 p. 5] Vendor licensing report to a regulator; used only as consistent support.
- **[R65]** H. J. Smith, I. C. Gauld, U. Mertyurek, *Analysis of Experimental Data for High Burnup BWR Spent Fuel Isotopic Validation – SVEA-96 and GE14 Assembly Designs*, NUREG/CR-7162, U.S. NRC, March 2013. ADAMS ML13086A160. https://www.nrc.gov/docs/ML1308/ML13086A160.pdf [partial; Table 1-1 p. 3, sec. 3.3.1 p. 25]
- **[R66]** B. J. Ade, W. B. J. Marshall, G. Ilas, B. R. Betzler, S. M. Bowman, *Impact of Operating Parameters on Extended BWR Burnup Credit*, ORNL/TM-2017/46, Oak Ridge National Laboratory, 2017 (NUREG/CR number blank in the copy read). https://info.ornl.gov/sites/publications/files/Pub72662.pdf [partial; GE14 model description; 25 axial nodes of 6 in] Indirect support only.
- **[R67]** M. Wang, W. J. Huang, F. G. Kondev, G. Audi, S. Naimi, "The AME 2020 atomic mass evaluation (II). Tables, graphs and references," *Chinese Physics C* 45, 030003 (March 2021). Record: https://ui.adsabs.harvard.edu/abs/2021ChPhC..45c0003W . Table file mass_1.mas20 read from the copy at https://raw.githubusercontent.com/openmc-dev/openmc/develop/openmc/data/mass_1.mas20.txt (header: dated 3 March 2021, names this paper) [partial; U-234, U-235, U-238 and O rows of the table file; the IAEA PDF was cut off before A = 109] Peer reviewed. Authors as named in the table file header. I could not confirm this paper's DOI, so I give none (part (I) is doi:10.1088/1674-1137/abddb0).
- **[R68]** G. Audi, A. H. Wapstra, C. Thibault, "The AME2003 atomic mass evaluation (II). Tables, graphs and references," *Nuclear Physics A* 729, 337–676 (2003). Table file mass.mas03 read from the copy at https://raw.githubusercontent.com/molmod/molmod/master/molmod/data/mass.mas03 (header names this paper) [partial; U-235 and U-238 rows of the table file; paper not opened] Peer reviewed; superseded by AME2012, AME2016 and AME2020.
- **[R69]** J. Meija, T. B. Coplen, M. Berglund, W. A. Brand, P. De Bièvre, M. Gröning, N. E. Holden, J. Irrgeher, R. D. Loss, T. Walczyk, T. Prohaska, "Atomic weights of the elements 2013 (IUPAC Technical Report)," *Pure and Applied Chemistry* 88(3), 265–291 (2016). doi:10.1515/pac-2015-0305 [partial; sec. 7, Table 3] Peer-reviewed IUPAC technical report.
- **[R70]** T. Prohaska, J. Irrgeher, J. Benefield, J. K. Böhlke, L. A. Chesson, T. B. Coplen, T. Ding, P. J. H. Dunn, M. Gröning, N. E. Holden, H. A. J. Meijer, H. Moossen, A. Possolo, Y. Takahashi, J. Vogl, T. Walczyk, J. Wang, M. E. Wieser, S. Yoneda, X.-K. Zhu, J. Meija, "Standard atomic weights of the elements 2021 (IUPAC Technical Report)," *Pure and Applied Chemistry* 94(5), 573–600 (2022). doi:10.1515/pac-2019-0603 [partial; Table 1 and introduction] Peer-reviewed IUPAC technical report.

## Appendix A: Mass-table and rod-length sensitivities (my calculation)

Script and output: `_runs/D-0051-researcher/check.py` and `check.out` (Python 3, standard library only). It applies the formulas of LOADINGS 3.2 (M_U = 180 kg, H = 3.81 m, O = 15.999) with the 3.2 masses and with the AME2020 masses, and with N = 92 or a full-length-equivalent rod count.

1. **AME2003 against AME2020 masses.** Stored (rounded) values are identical for A, B, E45G4 and E49G8, and they match the 3.2 table (A 1.984252 and 0.245299; B 1.700787 and 0.11349; E45G4 2.125984 and 0.291294; E49G8 2.314961 and 0.607922). The largest unrounded difference is 3.9e-10 kg/m (E49G8).
2. **Full-length-equivalent rod count**, assuming every rod has the same uranium per metre: GNF2 N_eq = 78 + 8 × 2591/3810 + 6 × 1372/3810 = 85.60 (lengths from R64); GE14 N_eq = 78 + 14 × 213.36/381 = 85.84 (lengths from R62). Uranium per full-length rod is 2.103 or 2.097 kg, against 1.957 kg for 180/92. For type A, `gd2o3_kg_per_m` would be 0.2636 or 0.2629 instead of 0.2453 (ratio 1.075 or 1.072), if the gadolinia rods are full length. This is an illustration for F-0855, not a proposed value.
