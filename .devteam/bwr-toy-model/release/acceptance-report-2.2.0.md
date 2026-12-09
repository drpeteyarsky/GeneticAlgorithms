---
id: ACCEPT-2.2.0
type: briefing
author_role: liaison
milestone: MX5
version: 1
status: approved
visible_to: [team-lead, liaison, release-manager]
---
# Acceptance check, toybwr 2.2.0 (MC-02)

I checked the release at D3 758a31e (code M 576c314) against FB-0002, FB-0003 and decisions #31 to #33.

| Item | Customer's ask / decision | Delivered | Evidence | Verdict |
|---|---|---|---|---|
| F-0700 | Assembly loadings (U-235, Gd2O3 kg/m) for all fuel types, one basis in the data file, API for any optimizer (#31) | `u235_kg_per_m`, `gd2o3_kg_per_m` on all 42 types in all 3 files; `loading_basis` {3.81 m, 92 rods} + `cycle.assembly_mass_tHM`; load check E-L19/E-L20; `ToyBWR.fuel_loadings(types=None)`; 2.1.0 files still load | CALC-020; proof 1 (218 arrays identical); TE 4a/4b; QA 5a | accept |
| #32 | A 5.0 wt%, B 3.75 wt% Gd2O3 | A 5.0, B 3.75 in data | data at M | accept |
| F-0780 | Uncapped linear extrapolation when supercritical at end of window; flag and distance; numbers move only at the old cap; docs state accuracy (#33) | R4 rule; `L_extrapolated`, `L_extrap_efpd`; only capped rows moved (c560 row 0, c764 rows 0-1); shortfall unchanged | CALC-021 proof 2; TE 4a/4b independent reproduction; QA hand check | accept, with documented accuracy limits (coarse ranking on Gd-heavy 560/764 designs; overestimate grows with distance) |
| F-0701, F-0781 | Docs in Pete's voice: Appendix J basis and table, accuracy limits, user guide, programmer's manual with listings, release notes | Manual J.7, 4.7, Table 4-1, H.9; guide 2.6, 5.1, 15.4; programmer's manual re-cited to M; release notes 2.2.0 | QA 5b + D3 addendum; Beta 7/7b | accept |
| Constraint | toybwr separate from GA code; default A/B problem bit-identical | no ssga import; no ssga/*.py change; default 240 problem bit-identical | QA 5a; TE 4a | accept |

Open with the customer: F-0855 (92 full-length rods; card posted, recommended keep), F-0853 (longer window, now/later/never), CLI extrapolation marker (now/later/never). Queue: 10 small items (maintenance/queue.md). No field defect, so no escape review.
