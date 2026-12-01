---
id: SPEC-COMP-M4.7-PROV
type: component
author_role: architect
milestone: M4.7
version: 1
status: in-review
owner: team
inputs: ["PLAN-TASKS-001 (v6.1: 6.10, T-M4.7-2 to T-M4.7-6)", "SPEC-TECH-001 (v7.1: 3.5, 5.3, 8, 9.2, 12)", "SPEC-BEH-001 (v4: B-7.1 to B-7.5, B-11.3, B-11.5 to B-11.7)", "RES-LIT-001 (v3: sections 3, 9, 10)", "log/decisions.md (rows 3, 5, 6, 10, 14, 16)", reviews/QA-RERUN-CALC-003]
visible_to: [team-lead, liaison, architect, researcher, writer, engineer, test-engineer, qa-reviewer]
---

# Provenance table, research appendices and data `about` fields (T-M4.7-2)

## 1. Scope

This note sets the structure of three things the Technical Writer writes in M4.7 (T-M4.7-5) and the Engineer applies (T-M4.7-6):

1. the provenance table of the manual (B-7.1 to B-7.3; UC-006; AC-4);
2. the research appendices (AC-12, AC-13, AC-14; B-11.5 to B-11.7), and the solve-name wording (B-7.4);
3. the `about` field of the three data files.

It sets structure only. The Writer supplies the text, the Researcher checks it (T-M4.7-7) and QA checks every citation (T-M4.7-8).

**Terms.**
- **Provenance table:** the one manual table that gives, for each key model input, its value, its source and the strength of the evidence (B-7.1).
- **Evidence grade:** Strong, Moderate or Weak, as RES-LIT-001 section 9 assigns them.
- **Verdict:** Supports, Roughly supports or Does not support, with the meanings in the key of RES-LIT-001 section 9.

All values in these documents are those of the final version 2.0.0 (B-11.2, B-8.8). Under decision #16, the hot worth 0.22 is the only number-moving change in 2.0.0.

## 2. The provenance table

### 2.1 Place
The manual (`docs/bwr-toy/manual/`), in a section titled "Where the model inputs come from" (UC-006). The appendices of section 3 and the physics description link to it.

### 2.2 Columns
| # | Column | Content rule |
|---|---|---|
| 1 | Input | Plain name of the input, as B-7.1 names it |
| 2 | Data key | The key of SPEC-TECH-001 3.5, or "code" when the input is a model form, not a data value |
| 3 | Value in 2.0.0 | With its unit; the same value in all three data files (8, opening paragraph) |
| 4 | Verdict | One of the three of RES-LIT-001 section 9 |
| 5 | Source | Reference numbers (R-numbers of RES-LIT-001 or RES-LIT-002) and, where a notebook reproduced the number, the notebook; or the exact words **"assumed, no published source found"** |
| 6 | Reasoning | One or two sentences |
| 7 | Evidence | Strong, Moderate or Weak |

No cell may be blank (T-M4.7-3 done-when).

### 2.3 Rows
The table has at least these rows, in this order. Each row's starting basis is the RES-LIT-001 section 9 row named; the Writer and Researcher fill the cells in T-M4.7-3.

| # | Input (B-7.1 wording) | Data key | RES-LIT-001 §9 row | Note |
|---|---|---|---|---|
| 1 | Diffusion coefficient, hot | `diffusion.hot.D_cm` | Hot D = 1.3 cm | |
| 2 | Absorption cross section, hot | `diffusion.hot.sigma_a_per_cm` | Hot Σa = 0.013 /cm | |
| 3 | Diffusion coefficient and absorption cross section, cold | `diffusion.cold.*` | Cold D, Σa | |
| 4 | Boundary albedo | `diffusion.hot.albedo`, `diffusion.cold.albedo` | Albedo 0.85 | "assumed, no published source found" (Weak) |
| 5 | Hot blade worth | `control.rod_worth_hot_dk_inf` | Blade worth at hot | Value 0.22 (B-7.5); source RES-LIT-002 §2 and CALC-005, not the v0 row's 0.16 (B-7.2) |
| 6 | Cold blade worth | `limits.rod_worth_dk_inf` | Blade worth, cold | 0.16 (B-7.2) |
| 7 | Blade worth linear in insertion | code | Worth linear in insertion fraction | "assumed, no published source found" (B-7.2) |
| 8 | Full worth on each assembly next to a fully inserted blade | code | — | Lattice convention (8.5; B-7.2) |
| 9 | Two-mode k-inf curve form and its parameters | `fuel_types.<T>.k0`, `.k_peak`, `.E_bo`, `.b`, `.cold_swing0`, `.cold_swing_slope` | Unpoisoned linear fall; gadolinia rise then fall | Linear in k-inf, not reactivity (RES-LIT-001 §10) |
| 10 | Gadolinium burnout exposure | `fuel_types.<T>.E_bo` | Gadolinia break point | |
| 11 | Void condition | `about` text (not a key) | Curves at about 45% void | |
| 12 | Bundle power limit | `limits.bundle_power_limit_MWt` | Thermal limit / 9.0 MWt | Called a surrogate; points to the CPR note (B-7.3) |
| 13 | Shutdown margin criterion | `limits.SDM_min` | Cold SDM with stuck rod | Definition is supported; the 0.01 Δk limit is compared with R32 (8.7) |
| 14 | Assembly power | `cycle.assembly_power_MWt` | — (no row) | See section 5, item 1 |

The Writer may add the other RES-LIT-001 section 9 rows (one-group 2D at one node per assembly, assembly pitch, quarter core, νΣf = k-inf × Σa, cycle length from the LRM, Haling target) after row 14, under a sub-heading "Model form".

## 3. Appendices and the solve name

The M4.8 note (`01-spec/components/user-guide-and-manual.md`) fixes where these sit in the manual. The content of each is fixed by SPEC-TECH-001 12; I give only the sections each must have.

### 3.1 Appendix "Diffusion parameters" (AC-12, B-11.5, decision #6)
1. The model's one-group values (8.3): D, Σa, L² hot and cold, α = 0.85, γ = 0.040541.
2. Published two-group values (R15) beside them.
3. Why the one-group values are reasonable (hot L² plausible for a voided core; cold somewhat high), and that modern codes use explicit reflectors (R16, R17).
4. The toy-problem caveat, in Pete's words of decision #6.
5. Terms: diffusion area, migration area, albedo. The manual uses "diffusion area" for D/Σa (8.3; F-0024).

### 3.2 Appendix "CPR-equivalent bundle power" (AC-13, B-11.6, decision #5)
1. Definitions: critical power, CPR, OLMCPR, SLMCPR, MFLCPR.
2. Sources with their source type (12).
3. The formula P_lim = P_peak / MFLCPR and the stated assumptions.
4. The result, with every number from CALC-005.
5. The statement that the model keeps 9.0 MWt.

### 3.3 Appendix "Research rationale" (AC-14, B-11.7, decision #10)
1. **Hot blade worth:** the items of SPEC-TECH-001 12, AC-14 item 1. Numbers from CALC-005.
2. **Solve-method choice:** the items of 12, AC-14 item 2. Numbers from CALC-007 v5. Under decision #16, the final version keeps v0's solve method **without** per-loading convergence. The appendix must not say that per-loading convergence is in the final version. (SPEC-TECH-001 v7.1 12 still says it is; v7.2 corrects this.)
3. **CPR back-calculation:** a short pointer to the appendix of 3.2, with the reason 9.0 MWt stays.

### 3.4 Solve name (B-7.4, F-0003)
In the manual's physics description, not in an appendix: the name "coarse-mesh finite-difference diffusion solve (one node per assembly, no nodal correction)", the meaning of Pete's "CMFD", and the note that it is not CMFD acceleration in the sense of Smith (1983). The method in use is power iteration with Chebyshev acceleration (8.8), so the F-0003 wording stands.

### 3.5 Rules for all of section 3
- Every number matches its notebook (T-M4.7-5 done-when).
- Every claim has a reference number; QA checks each (T-M4.7-8).
- Pete's voice; "the developers" for self-reference; no GA words in new text (B-11.3, 9.11).

## 4. Data `about` fields

### 4.1 What can change
Only the **top-level `about` string** of each data file. It is the one key that the code does not read and that the canonical data hash leaves out (3.5, 5.3). Any other added or changed key would change the data hash and so fail the lock (B-5.6). So:
- `about` stays a single string. No nested `about` fields, no new keys.
- The edit changes only that string. The rest of the file keeps its bytes, so the diff is one line per file.

### 4.2 Content (one string per file, in this order)
1. What the file is: the core (240, 560 or 764 assemblies) and that it holds the toy model's data.
2. The void condition: the hot k-inf curves are for about 45% void, rods out (row 11 of 2.3; this is the only place it is stated in the data).
3. A pointer: "Sources for every input: see the manual, 'Where the model inputs come from'."

It quotes no input values. The keys already hold them, and a second copy could drift. It uses no GA words (9.11).

### 4.3 Where and when
- The Engineer edits the canonical files in `toybwr/data/` and copies them over `ssga/data/` in the same commit (9.2). This needs M4.10 done (T-M4.7-6 depends on T-M4.10-14).
- Checks (T-M4.7-6 done-when): data hashes unchanged, the data-copy guard passes, the lock passes.
- Side effect to expect: a raw-file SHA-256 changes even though the canonical hash does not. CALC-003 records raw SHA-256 values of the data files in its set-up cell (QA-RERUN-CALC-003). A later rerun of a notebook that records raw file hashes will show the new values. That is expected and is not a data change.

## 5. Gaps and riskiest assumption

**Riskiest assumption:** that every B-7.1 input has either a source or the plain words "assumed, no published source found", with no blank row. T-M4.7-3 tests it.

Known gaps for T-M4.7-3:
1. **Assembly power (4.6 MWt)** has no row in RES-LIT-001 section 9. RES-LIT-002 section 3 (not in my inputs) covers average bundle powers; the Researcher decides whether it gives a source. If not, the row says "assumed, no published source found".
2. **Full worth per adjacent assembly** (row 8) has no RES-LIT-001 section 9 row. Its basis is the lattice convention in SPEC-TECH-001 8.5 and RES-LIT-002 §2 (not in my inputs).
3. I did not have RES-LIT-002, `research/literature-addendum-01.md`, `research/benchmarks.md`, CALC-005 or CALC-007. I cite them only as SPEC-TECH-001 12 cites them.

## 6. Literature use

The structure follows RES-LIT-001 section 9 (rows, verdicts, grades) and section 10 (the reactivity-versus-k-inf precision, row 9). I depart from no practice the review recommends.

## 7. Proposed glossary entries
- **Provenance table:** the manual's table of each key input with its value, source and evidence grade.
- **Evidence grade:** Strong, Moderate or Weak, the Researcher's rating of how well a source backs a value.
- **Canonical data hash:** the SHA-256 of a data file's content with the `about` key left out (SPEC-TECH-001 5.3).
