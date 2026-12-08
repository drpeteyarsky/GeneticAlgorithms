---
id: RES-BEN-001
type: benchmarks
author_role: researcher
milestone: M3
version: 3
status: draft
owner: team
inputs: [BRIEF-001, D-0002, D-0005, RES-LIT-001 (v3), RES-LIT-002 (v3), CALC-005, F-0008, F-0020, F-0102]
visible_to: [team-lead, liaison, architect, researcher, test-engineer, qa-reviewer, writer]
---

# Validation benchmarks

## Change note (version 3, dispatch D-0008, 2026-12-01)

| Item | Where | Change |
|---|---|---|
| F-0102 item 1 | Section "Running BM-06 and BM-07-2D on the code", first and third bullets | The k convergence of my solver scripts is now quoted as RES-LIT-002 v3 section 1.3 gives it: about 1E-9 or better (largest k error 3E-12 with Chebyshev, 1.3E-9 unaccelerated), not "about 1E-8". I now say that the code's stop test differs from my scripts', so the 1E-7 agreement is an expectation, not a measured bound. No benchmark value, band or pass rule changed. |

## Change note (version 2, dispatch D-0005, 2026-12-01)

| Item | Where | Change |
|---|---|---|
| F-0020 item 1 | New row BM-07-2D; Appendix script `bm07_2d.py` | Two-zone 8 x 8 quarter core that the code can run (mirror only on the two inner faces). Analytic k, FD reference scheme values for m = 1, 2, 4, 8, 16, Richardson values, analytic point and node-averaged x-direction flux ratios, and FD reference node shapes. |
| F-0020 item 2 | BM-06 row; new section "Running BM-06 and BM-07-2D on the code" | Values for a code run limited to m = 8, with Richardson extrapolation from m = 4 and 8, and m = 16 on the reference scheme only. |
| F-0020 answers | BM-01, BM-07 rows; "Information needed" | The code's albedo formula is the one assumed here; mirror on outer faces only through albedo = 1. BM-07 (1D form) cannot run on the code; BM-07-2D replaces it for code runs. |
| F-0008 | BM-10 row | The value 1.02959 is now attributed to R27 only; R26 reports 1.02986 and 1.02975. |

No expected value from version 1 changed.

These benchmarks let a tester check a one-group, two-dimensional diffusion eigenvalue solver and the model's input data without knowing the design. Reference numbers [Rn] point to section 12 of `research/literature-review.md`.

## How to use these benchmarks

**Problem being solved.** One-group diffusion: -div(D grad phi) + Sigma_a phi = (1/k) nu-Sigma_f phi, with nu-Sigma_f = k-inf x Sigma_a in every node. Units: lengths in cm, cross sections in 1/cm, D in cm.

**Boundaries.**
- *Mirror* (reflective) boundary: zero net current, d(phi)/dn = 0. Used on the two symmetry lines of a quarter core.
- *Albedo* boundary with albedo beta: -D d(phi)/dn = gamma phi, with gamma = (1 - beta) / (2 (1 + beta)). This follows from the diffusion (P1) partial currents J_out = phi/4 - (D/2) d(phi)/dn and J_in = phi/4 + (D/2) d(phi)/dn, with beta = J_in / J_out. For beta = 0.85, gamma = 0.040541. beta = 1 is a mirror; beta = 0 is the Marshak vacuum condition (gamma = 0.5).
- If the code defines its albedo boundary another way, the analytic values below change. The tester must first confirm the code's formula (see "Information needed" at the end).

**Geometry used.** Square quarter core, N x N nodes of width h = 15.24 cm, mirror on the two inner faces (x = 0, y = 0), albedo on the two outer faces (x = X, y = X), X = N h. A uniform medium in 2D separates: k = k-inf / (1 + L^2 (Bx^2 + By^2)), L^2 = D / Sigma_a, with the buckling B the smallest positive root of D B tan(B X) = gamma.

**Where the numbers come from.** The analytic values come from closed-form one-group diffusion theory [R33, R34]. I computed the numbers myself with the Python scripts in the Appendix (numpy 1.x, scipy brentq). The "FD reference scheme" columns are from a mesh-centred finite-difference scheme I wrote for this purpose (described in the Appendix); they show what a correct, second-order code of that kind gives, but a correct code with a different boundary discretisation will give slightly different numbers at coarse mesh. The convergence target is always the analytic value.

**Tolerances.** "Uncertainty" for analytic values is round-off only (better than 1E-6 in k). For coarse-mesh comparisons, the expected discretisation error is stated.

## Benchmark table

| ID | Description | Source [Rn] | Inputs (units) | Expected result (units, uncertainty) | Applies to |
|---|---|---|---|---|---|
| BM-01 | Infinite medium: all boundaries mirror (or beta = 1). | Theory [R33, R34] | Any N; uniform k-inf = 1.10; D = 1.3 cm; Sigma_a = 0.013 /cm. Also repeat with D = 1.1 cm, Sigma_a = 0.0156 /cm. | k = 1.100000 (exact, to solver tolerance). Flux and node power flat: every node equal to within solver tolerance. Same result on any mesh. | Diffusion solver, boundary handling, nu-Sigma_f = k-inf x Sigma_a construction. On the code, use albedo = 1 on the outer faces (the only way it sets a mirror there; F-0020). |
| BM-02 | Uniform quarter core, albedo 0.85 on outer faces, hot constants. | Theory [R33, R34]; my calculation | N = 8 (X = 121.92 cm); k-inf = 1.10; D = 1.3 cm; Sigma_a = 0.013 /cm; beta = 0.85. | Analytic k = 1.077260. Buckling Bx = By = 1.027358E-2 /cm. FD reference scheme at 1 node per assembly: 1.077323 (error +6.3E-5). | Diffusion solver, albedo boundary |
| BM-03 | As BM-02, cold constants. | Theory; my calculation | N = 8; k-inf = 1.10; D = 1.1 cm; Sigma_a = 0.0156 /cm; beta = 0.85. | Analytic k = 1.082877; B = 1.058905E-2 /cm. FD reference scheme, 1 node per assembly: 1.082926. | Cold state path |
| BM-04 | As BM-02, larger core. | Theory; my calculation | N = 16 (X = 243.84 cm); hot constants; k-inf = 1.10; beta = 0.85. | Analytic k = 1.092897; B = 5.700451E-3 /cm. Cold constants: k = 1.094803. | Core size switching |
| BM-05 | As BM-02, vacuum (Marshak) outer boundary. | Theory; my calculation | N = 8; hot constants; k-inf = 1.10; beta = 0. | Analytic k = 1.066070 (cold constants: 1.075703). N = 16: hot 1.091134, cold 1.093713. | Albedo formula over its full range |
| BM-06 | Mesh refinement of BM-02: split each assembly node into m x m sub-nodes (m = 1, 2, 4, 8, 16). | Theory; my calculation | As BM-02. | FD reference scheme: m = 1: 1.077323; 2: 1.077276; 4: 1.077264; 8: 1.077261; 16: 1.077260. Converges to the analytic 1.077260. Error falls by about 4 each time h halves (second order). Pass if the code converges to 1.077260 within 2E-6 and the observed order is between 1.8 and 2.2. Code runs limited to m = 8: see "Running BM-06 and BM-07-2D on the code". | Mesh refinement behaviour (AC-3) |
| BM-07 | Two-zone slab (1D): inner zone k-inf = 1.15, outer zone k-inf = 1.00. Run as a 2D problem with one node row in y and mirror on both y faces, or as a 1D strip. | Theory (piecewise cos / cosh closed form); my calculation | Hot constants D = 1.3 cm, Sigma_a = 0.013 /cm in both zones. Mirror at x = 0; inner zone 0 to 60.96 cm (4 nodes); outer zone 60.96 to 121.92 cm (4 nodes); albedo 0.85 at x = 121.92 cm. | Analytic k = 1.115571. Analytic flux ratios: phi(60.96 cm) / phi(0) = 0.47932; phi(121.92 cm) / phi(0) = 0.06842. FD reference scheme: m = 1: 1.116360 (error +7.9E-4, about 79 pcm); 2: 1.115772; 4: 1.115622; 8: 1.115584; 16: 1.115574. Pass if refinement converges to 1.115571 within 5E-6. | Heterogeneous coarse-mesh error; material interface handling. FD reference scheme and 1D codes only: the model's code cannot set mirrors on both y faces (F-0020). For the code, use BM-07-2D. |
| BM-07-2D | Two-zone quarter core in 2D (the code-runnable form of BM-07). | Theory (separable piecewise cos / cosh closed form) [R33, R34]; my calculation | N = 8 (X = 121.92 cm), h = 15.24 cm; mirror at x = 0 and y = 0; albedo 0.85 at x = X and y = X; hot constants D = 1.3 cm, Sigma_a = 0.013 /cm in every node; k-inf = 1.15 in columns 0 to 3 (0 <= x < 60.96 cm) and 1.00 in columns 4 to 7 (60.96 to 121.92 cm), for every row. "Column" = index along x. | Analytic k = 1.104153 (1.10415325; round-off below 1E-8). Separation: phi(x, y) = f(x) cos(By y), By = 1.027358E-2 /cm (BM-02), L^2 By^2 = 1.055464E-2. Analytic point flux ratios: f(60.96 cm) / f(0) = 0.47771; f(121.92 cm) / f(0) = 0.06757. Analytic node-averaged x shape, columns 0 to 7, relative to column 0: 1.00000, 0.92851, 0.79063, 0.59623, 0.38169, 0.23324, 0.14276, 0.08778 (the same in every row). FD reference scheme k: m = 1: 1.104967 (error +8.1E-4, about 81 pcm); 2: 1.104360; 4: 1.104205; 8: 1.104166; 16: 1.104157. Observed order 1.973, 1.993, 1.998, 2.000. Richardson from m = 4 and 8: 1.104153 (2E-8 above analytic). FD reference node x shape relative to column 0, m = 1: 1.00000, 0.92979, 0.79429, 0.60303, 0.36942, 0.22636, 0.13876, 0.08518; m = 8 (mean of sub-nodes): 1.00000, 0.92853, 0.79069, 0.59633, 0.38149, 0.23313, 0.14270, 0.08774. Pass rule: see "Running BM-06 and BM-07-2D on the code". | Heterogeneous coarse-mesh error and material interfaces, on the code (AC-3) |
| BM-08 | Flux and power shape of BM-02. | Theory; my calculation | As BM-02. | Node-averaged 1D shape relative to the first (centre) node, nodes 1 to 8: 1.00000, 0.97554, 0.92721, 0.85619, 0.76424, 0.65358, 0.52694, 0.38740. 2D node power is the product of the x and y factors. Relative to the quarter-core average node power: centre node 1.7250, outer corner node 0.25889. Cold constants (BM-03): 1D shape 1.00000, 0.97401, 0.92272, 0.84744, 0.75015, 0.63336, 0.50011, 0.35386; centre / average 1.7887. The FD reference scheme agrees with the hot 1D shape within 5E-4 at 1 node per assembly and within 2E-5 with m = 8 sub-nodes per assembly. | Power distribution, symmetry, normalisation |
| BM-09 | Dominance ratio (convergence rate of unaccelerated power iteration) for BM-02 and BM-03. | Theory [R21, R23]; my calculation | As BM-02 and BM-03. Second symmetric mode: B2 X between pi and 1.5 pi (B2 = 3.2092E-2 /cm hot; 3.2699E-2 /cm cold). | Continuous-problem dominance ratio for the 2D quarter core: hot 0.9170, cold 0.9377. Unaccelerated power iteration should reduce the eigenvalue and source error by about this factor per iteration once early transients die out. The discrete value at 1 node per assembly differs slightly. With Chebyshev or other acceleration on, the converged k must equal the unaccelerated k to within the convergence tolerance. | Eigenvalue convergence (AC-3) |
| BM-10 | IAEA 2D LWR benchmark (Argonne problem 11-A2). Two-group. | [R25]; data confirmed in [R26]; value from [R27] only | Two-group: fuel D1 = 1.5, D2 = 0.4 cm, Sigma(1->2) = 0.02 /cm, Sigma_a1 = 0.010 /cm, Sigma_a2 = 0.080 / 0.085 / 0.130 /cm (fuel 1 / fuel 2 / fuel 2 + rod), nu-Sigma_f2 = 0.135 /cm, nu-Sigma_f1 = 0; reflector D1 = 2.0, D2 = 0.3 cm, Sigma(1->2) = 0.04 /cm, Sigma_a1 = 0, Sigma_a2 = 0.010 /cm. Axial buckling 0.8E-4 /cm^2 added as D B^2 to absorption. Outer boundary coefficient 0.4692. Geometry: see the problem book figure. | k = 1.02959, as given by R27 only (a software tutorial that labels it "Argonne" without a formal citation). R26 confirms the problem data but does not quote 1.02959; it reports its own results, 1.02986 (quarter core) and 1.02975 (eighth core). I could not see the problem book. Evidence grade Weak; treat the last two digits as uncertain. | Only a two-group solver. Not applicable to the current one-group model. |
| BM-11 | Control blade worth on lattice k-inf (input-data check, not a solver test). | [R8] Table 3; [R9] Tables 22 to 25 | BOL BWR lattices. R8: hot = fuel 1000 K, coolant 560 K; cold = 300 K. R9: fuel 900 K, moderator 600 K. | Delta k-inf (uncontrolled minus controlled). Cold: 0.149 to 0.152 (R8). Hot 40% void: 0.215 to 0.222 (R8); 0.186 to 0.272 (R9). Hot 0% void: 0.187 to 0.193 (R8); 0.172 to 0.242 (R9). Hot 70 to 80% void: 0.241 to 0.251 (R8, 70%); 0.199 to 0.321 (R9, 80%). Code-to-code (CASMO vs VIM) differences about 0.002 to 0.003. | Blade worth input (AC-4) |
| BM-12 | Lattice k-inf versus void at BOL (input-data check). | [R8] Tables 1 and 2 | GE11 and SPC 9x9 lattices with gadolinia, BOL, no xenon. | Uncontrolled k-inf, CASMO (VIM): GE11 hot 0% 1.08498 (1.08973); 40% 1.06681 (1.07070); 70% 1.04807 (1.04818); cold 1.12496 (1.12327). SPC hot 0% 1.08575 (1.09006); 40% 1.06942 (1.07144); 70% 1.05373 (1.05212); cold 1.11977 (1.11868). | BOL k-inf magnitude at about 45% void |
| BM-13 | Gadolinia k-inf peak location (input-data check). | [R11] Sec. 2.1; [R13] | Modern BWR lattices with gadolinia, depleted hot. | Peak k-inf at assembly burnup below about 20 GWd/MTU; heavier Gd loadings peak later and lower. Peak k-inf about 1.25 (0% void), 1.22 (40%), 1.18 (70%) for the OECD Phase IIIB assembly (R13, weak source). | k-inf versus exposure break point |
| BM-14 | Shutdown margin convention (rule check). | [R31] B 3.1.1; [R32] Def. 1.45, Sec. 3.2.A.1 | Cold (68 F, 20 C), xenon-free; highest-worth rod fully withdrawn; all other operable rods fully inserted. | SDM >= 0.38% delta-k/k when the highest-worth rod is found by analysis; >= 0.28% when found by test (R32). NUREG-1433 Rev. 5 places the value in the plant COLR and adds 0.10% delta-k/k for calculation-only demonstrations (R31). | Shutdown margin routine |
| BM-15 | BWR average bundle power and peaking (input-data check). | [R30] Table 1.8-1 | BWR/4: 3293 MWt, 764 assemblies. | Average bundle power 4.31 MWt (BWR/3 3.49, BWR/5 4.35, BWR/6 4.78). Design total peaking factor 2.21 to 3.0. A 9.0 MWt peak bundle power corresponds to radial peaking 2.09 on a 4.31 MWt average. | Thermal limit surrogate |

## Notes for the tester

- BM-01 to BM-09 test the solver. BM-11 to BM-15 test inputs and conventions against published data; they are ranges, not pass/fail values, unless the team sets an acceptance band.
- BM-07 is the most telling coarse-mesh test: at one node per assembly, the reference scheme is about 79 pcm high. A correct code of a different scheme should show an error of the same order that shrinks by about 4 per mesh halving. On the code, run BM-07-2D instead (about 81 pcm high at one node per assembly).
- For the 2D uniform tests the problem separates, so a 1D run must give k = k-inf / (1 + L^2 B^2) with the same B: BM-02 in 1D gives 1.088511 (hot) and 1.091371 (cold).

## Running BM-06 and BM-07-2D on the code (F-0020 item 2)

The code builds a dense operator and its inverse, so a code run is practical up to m = 8 (64 x 64 = 4,096 nodes; two dense 4,096 x 4,096 float64 matrices take about 0.27 GB). m = 16 (16,384 nodes) is practical only on the reference scheme, which is a 1D eigenproblem after separation. The Architect reports that the code's albedo formula and half-node term are the same as the FD reference scheme (F-0020), so a correct code should reproduce the reference values below to within its eigenvalue convergence, not just converge to the same limit.

**Can BM-06 use m = 8 and Richardson extrapolation from m = 4 and 8 on the code, with m = 16 only on the reference scheme?** Yes. My reasons (from the values below, computed by the Appendix script):
- At m = 8 the reference scheme is already 9.8E-7 from the analytic k, inside the BM-06 tolerance of 2E-6. So BM-06's "converges to 1.077260 within 2E-6" can be shown at m = 8.
- The observed order is 1.9985, 1.9996 and 1.9999 for the halvings 1 to 2, 2 to 4 and 4 to 8, all inside 1.8 to 2.2. m = 16 adds only a fourth order value (2.0000).
- The scheme is in its asymptotic range by m = 4, so the Richardson value R(4, 8) = (4 k_8 - k_4) / 3 lands 9E-11 from the analytic k. It is a much sharper test of the limit than m = 16 alone (error 2.5E-7).
- m = 16 remains useful on the reference scheme only, to show that the order stays at 2.

For BM-07-2D the same plan works, with one difference: at m = 8 the error is still 1.3E-5, which is outside a 5E-6 band. So for BM-07-2D the convergence check needs the Richardson value; m = 8 alone is not enough.

**Values for a code run** (FD reference scheme, 8 digits; deterministic, round-off about 1E-14; my calculation):

| Quantity | BM-06 (uniform k-inf 1.10) | BM-07-2D (two-zone) |
|---|---|---|
| Analytic k | 1.07725983 | 1.10415325 |
| FD k, m = 1 | 1.07732268 | 1.10496671 |
| FD k, m = 2 | 1.07727556 | 1.10436050 |
| FD k, m = 4 | 1.07726376 | 1.10420531 |
| FD k, m = 8 | 1.07726081 | 1.10416628 |
| FD k, m = 16 (reference scheme only) | 1.07726007 | 1.10415650 |
| Error at m = 8 | +9.8E-7 | +1.30E-5 |
| Observed order, 1-2 / 2-4 / 4-8 / 8-16 | 1.9985 / 1.9996 / 1.9999 / 2.0000 | 1.9727 / 1.9931 / 1.9983 / 1.9996 |
| Richardson R(4, 8) | 1.07725983 (diff +9E-11) | 1.10415327 (diff +2.1E-8) |
| Richardson R(8, 16) (reference scheme only) | 1.07725983 | 1.10415325 (diff +1.3E-9) |

**What the literature and these numbers support (for the Architect to decide):**
- Compare the code's k at m = 1, 2, 4 and 8 directly with the FD reference column. The code's stop test is on the flux change (tol 1E-6), and k converges much more tightly than the flux (about 1E-9 or better in my solver scripts: largest k error 3E-12 with Chebyshev and 1.3E-9 unaccelerated, RES-LIT-002 v3 section 1.3), so agreement to about 1E-7 is a reasonable expectation if the code really uses the same scheme. The code's stop test (checked every 4 iterations, on max |x - x_old| x n) differs from my scripts', so this is an expectation, not a measured bound. A larger difference points to a different boundary or interface discretisation.
- Observed order from the code's own errors against the analytic k, for 1 to 2, 2 to 4 and 4 to 8, each in 1.8 to 2.2. (A three-mesh estimate, log2((k_2 - k_4) / (k_4 - k_8)), needs no analytic value and gives the same result here.)
- Richardson R(4, 8) from the code within the existing band of the analytic k (2E-6 for BM-06, 5E-6 for BM-07-2D). The margin is large: the reference scheme lands within 1E-10 and 2.1E-8. Richardson extrapolation amplifies the solver's k noise by at most about 1.7 (4/3 + 1/3), which is negligible at a k convergence of about 1E-9 or better.
- Use the node-averaged flux shapes for BM-07-2D, not the point ratios, when comparing with code output: the code returns node values. At m = 1, the code's column shape should match the "FD reference m = 1" shape; the analytic node-averaged shape differs from it by up to 3.2% (column 4), which is the coarse-mesh error, not a code error.
- The full 2D operator gives the same k as the separable reference to 3E-14 at every m (checked by the Appendix script), so a code that builds the full 2D problem should reproduce the column values exactly as listed.

## Appendix: scripts that reproduce the expected values

Run with `python3 -I script.py`. They need numpy and scipy only.

**Analytic uniform core (BM-02 to BM-05).**
```python
import math
from scipy.optimize import brentq
h = 15.24
def buckling(D, beta, X):
    g = (1 - beta) / (2 * (1 + beta))          # -D dphi/dn = g phi
    if g == 0: return 0.0                       # mirror: no leakage
    return brentq(lambda B: D * B * math.tan(B * X) - g, 1e-12, math.pi / (2 * X) - 1e-12)
for D, Sa in [(1.3, 0.013), (1.1, 0.0156)]:
    for N in (8, 16):
        for beta in (0.85, 0.0):
            B = buckling(D, beta, N * h)
            print(D, Sa, N, beta, B, 1.10 / (1 + D / Sa * 2 * B * B))
```

**FD reference scheme (BM-02, BM-03, BM-06).** Mesh-centred nodes of width hh; node-to-node coupling D/hh^2; mirror at x = 0 adds nothing; at the albedo face the boundary flux is eliminated through a half-node: leakage per unit area = phi_N * g (2D/hh) / (2D/hh + g). The 2D problem separates, so k = k-inf / (1 + 2 lambda / Sigma_a), with lambda the smallest eigenvalue of the 1D leakage operator.
```python
import numpy as np
def lam1d(D, X, n, g):
    hh = X / n; c = D / hh**2; A = np.zeros((n, n))
    for i in range(n):
        if i > 0:     A[i, i] += c; A[i, i-1] -= c
        if i < n - 1: A[i, i] += c; A[i, i+1] -= c
    A[n-1, n-1] += (g * (2*D/hh) / (2*D/hh + g)) / hh
    return np.linalg.eigvalsh(A).min()
g = 0.15 / 3.7
for D, Sa in [(1.3, 0.013), (1.1, 0.0156)]:
    print([round(1.10 / (1 + 2 * lam1d(D, 8*15.24, 8*m, g) / Sa), 6) for m in (1, 2, 4, 8, 16)])
```

**Two-zone slab (BM-07).** Analytic: in each zone phi'' = -a phi with a = (k-inf / k - 1) / L^2; cos/sin where a > 0, cosh/sinh where a < 0; start phi(0) = 1, phi'(0) = 0; find k so that -D phi'(X) = g phi(X).
```python
import math, numpy as np
from scipy.optimize import brentq
D, Sa, h = 1.3, 0.013, 15.24; L2 = D / Sa; X1, X = 4*h, 8*h; g = 0.15 / 3.7
def prop(p, dp, kinf, k, s):
    a = (kinf / k - 1) / L2
    if a > 0:
        B = math.sqrt(a); return p*math.cos(B*s) + dp/B*math.sin(B*s), -p*B*math.sin(B*s) + dp*math.cos(B*s)
    K = math.sqrt(-a);    return p*math.cosh(K*s) + dp/K*math.sinh(K*s), p*K*math.sinh(K*s) + dp*math.cosh(K*s)
def resid(k):
    p, dp = prop(1.0, 0.0, 1.15, k, X1); p, dp = prop(p, dp, 1.00, k, X - X1)
    return -D*dp - g*p
ks = np.linspace(1.0001, 1.1499, 2000); r = [resid(k) for k in ks]
print(max(brentq(resid, ks[i], ks[i+1]) for i in range(len(ks)-1) if r[i]*r[i+1] < 0))
```
The FD values for BM-07 use the same scheme as above with the inner four (times m) nodes at k-inf = 1.15 and the generalised eigenproblem (A + Sigma_a I) phi = (1/k) diag(k-inf Sigma_a) phi.

**Shape and dominance ratio (BM-08, BM-09).** Node average of cos(Bx) over node i is [sin(B x_(i+1)) - sin(B x_i)] / (B h). The second symmetric mode is the root of D B tan(B X) = g with B X in (pi, 1.5 pi). The 2D dominance ratio is (1 + L^2 (2 B1^2)) / (1 + L^2 (B1^2 + B2^2)).

**Two-zone quarter core in 2D (BM-07-2D, and the BM-06 code-run values), `bm07_2d.py`.** Version 2. The y direction is uniform, so the y operator's lowest eigenvalue adds a uniform transverse leakage, and the x problem uses a = (k-inf / k - 1 - L^2 By^2) / L^2 in each zone. The FD values solve the separated 1D generalised eigenproblem; the script also solves the full 2D sparse problem at every m as a check. Run with `python3 -I bm07_2d.py` (numpy and scipy only; about 2 s). Written and run on 2026-12-01 with Python 3.13, numpy 2.5.3, scipy 1.18.1.
```python
"""BM-07-2D expected values (RES-BEN-001 v2, Appendix): two-zone quarter core in 2D.

Problem: 8 x 8 quarter core of 15.24 cm assemblies; mirror at x = 0 and y = 0; albedo 0.85
at x = X and y = X (X = 121.92 cm); hot constants D = 1.3 cm, Sigma_a = 0.013 /cm in every
node; k-inf = 1.15 in columns 0 to 3 (0 <= x < 60.96 cm) and 1.00 in columns 4 to 7, for
every row. The problem separates: phi(x, y) = f(x) cos(By y), with By the BM-02 buckling.

Prints: By; the analytic k; analytic point flux ratios f(60.96)/f(0) and f(121.92)/f(0);
analytic node-averaged x shape; the FD reference scheme k for m = 1, 2, 4, 8, 16 (separable
form) with errors and observed orders; a full 2D sparse FD check of the separable form;
Richardson extrapolations; and the same items for BM-06 (uniform k-inf 1.10).

Run: python3 -I bm07_2d.py   (numpy and scipy only; the m = 16 full 2D check takes a few s).
Assumptions: albedo condition -D dphi/dn = gamma phi, gamma = (1 - beta)/(2 (1 + beta));
FD scheme is mesh-centred with the boundary flux eliminated through a half node
(leakage per unit area = phi gamma (2D/hh) / (2D/hh + gamma)), as in RES-BEN-001.
"""
import math
import numpy as np
import scipy.linalg as sla
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from scipy.integrate import quad
from scipy.optimize import brentq

H, N, D, SA, BETA = 15.24, 8, 1.3, 0.013, 0.85
X = N * H                      # 121.92 cm
X1 = 4 * H                     # zone interface, 60.96 cm
G = (1 - BETA) / (2 * (1 + BETA))
L2 = D / SA
MS = (1, 2, 4, 8, 16)


def buckling(D, g, X):
    """Smallest positive root of D B tan(B X) = g (uniform slab, mirror at 0, albedo at X)."""
    return brentq(lambda B: D * B * math.tan(B * X) - g, 1e-12, math.pi / (2 * X) - 1e-12, xtol=1e-16)


BY = buckling(D, G, X)


def transfer(p, dp, kinf, k, s):
    """Carry (f, f') across a uniform zone of width s; a = (kinf/k - 1 - L^2 By^2)/L^2 (a != 0)."""
    a = (kinf / k - 1.0 - L2 * BY**2) / L2
    if a > 0:
        B = math.sqrt(a)
        return p * math.cos(B * s) + dp / B * math.sin(B * s), -p * B * math.sin(B * s) + dp * math.cos(B * s)
    K = math.sqrt(-a)
    return p * math.cosh(K * s) + dp / K * math.sinh(K * s), p * K * math.sinh(K * s) + dp * math.cosh(K * s)


def resid(k):
    """Albedo residual -D f'(X) - gamma f(X) at x = X for trial k (f(0) = 1, f'(0) = 0)."""
    p, dp = transfer(1.0, 0.0, 1.15, k, X1)
    p, dp = transfer(p, dp, 1.00, k, X - X1)
    return -D * dp - G * p


def f_at(x, k):
    """Analytic x shape f(x), f(0) = 1."""
    if x <= X1:
        return transfer(1.0, 0.0, 1.15, k, x)[0]
    p, dp = transfer(1.0, 0.0, 1.15, k, X1)
    return transfer(p, dp, 1.00, k, x - X1)[0]


def leak1d(n, hh):
    """1D mesh-centred leakage matrix (1/cm units per unit volume), mirror at 0, albedo at X."""
    c = D / hh**2
    A = np.zeros((n, n))
    for i in range(n):
        if i > 0:
            A[i, i] += c; A[i, i - 1] -= c
        if i < n - 1:
            A[i, i] += c; A[i, i + 1] -= c
    A[n - 1, n - 1] += (G * (2 * D / hh) / (2 * D / hh + G)) / hh
    return A


def fd_sep(m, kinf_cols):
    """FD k and x flux (sub-node values) via separation: lam_y from the 1D y operator."""
    n = N * m; hh = H / m
    Ax = leak1d(n, hh)
    lam_y = np.linalg.eigvalsh(Ax).min()          # y operator is identical to the uniform x operator
    kin = np.repeat(np.asarray(kinf_cols, float), m)
    w, v = sla.eigh(np.diag(kin * SA), Ax + (SA + lam_y) * np.eye(n))
    return w[-1], np.abs(v[:, -1])


def fd_full2d(m, kinf_cols):
    """FD k from the full 2D sparse operator (no separation assumed)."""
    n = N * m; hh = H / m
    A1 = sp.csr_matrix(leak1d(n, hh)); I = sp.identity(n, format="csr")
    A = (sp.kron(I, A1) + sp.kron(A1, I) + SA * sp.identity(n * n)).tocsc()   # x index fastest
    kin = np.tile(np.repeat(np.asarray(kinf_cols, float), m), n)
    F = sp.diags(kin * SA).tocsc()
    w, _ = spla.eigsh(F, k=1, M=A, which="LA", tol=1e-13)
    return w[0]


def main():
    """Print all BM-07-2D and BM-06 values."""
    print(f"gamma = {G:.6f};  By = {BY:.6e} /cm;  L^2 By^2 = {L2 * BY**2:.6e}")
    grid = np.linspace(1.0001, 1.1499, 3000)
    r = [resid(k) for k in grid]
    roots = [brentq(resid, grid[i], grid[i + 1], xtol=1e-15) for i in range(len(grid) - 1) if r[i] * r[i + 1] < 0]
    k = max(roots)
    print(f"roots in scan: {[f'{x:.8f}' for x in roots]}")
    print(f"BM-07-2D analytic k = {k:.8f}")
    print(f"  f(60.96)/f(0) = {f_at(X1, k):.6f};  f(121.92)/f(0) = {f_at(X, k):.6f}")
    xs = np.linspace(0, X, 2001)
    assert min(f_at(x, k) for x in xs) > 0, "not the fundamental mode"
    avg = [quad(lambda x: f_at(x, k), i * H, (i + 1) * H, epsabs=1e-13)[0] / H for i in range(N)]
    print("  node-averaged x shape / column 0:", " ".join(f"{a / avg[0]:.5f}" for a in avg))
    cols = [1.15] * 4 + [1.00] * 4
    ks = []
    for m in MS:
        km, phi = fd_sep(m, cols)
        ks.append(km)
        if m in (1, 8):
            nodeav = phi.reshape(N, m).mean(axis=1)
            print(f"  FD m={m} node x shape / column 0:", " ".join(f"{a / nodeav[0]:.5f}" for a in nodeav))
    err = [x - k for x in ks]
    print("BM-07-2D FD reference k:", " ".join(f"m={m}: {x:.6f}" for m, x in zip(MS, ks)))
    print("  error vs analytic:", " ".join(f"{e:+.2e}" for e in err))
    print("  observed order:", " ".join(f"{math.log2(err[i] / err[i + 1]):.4f}" for i in range(len(MS) - 1)))
    r48 = (4 * ks[3] - ks[2]) / 3; r816 = (4 * ks[4] - ks[3]) / 3
    print(f"  Richardson R(4,8) = {r48:.8f} (diff {r48 - k:+.1e});  R(8,16) = {r816:.8f} (diff {r816 - k:+.1e})")
    for m in MS:
        k2 = fd_full2d(m, cols)
        print(f"  full 2D sparse check m={m}: {k2:.8f}  (separable - full = {ks[MS.index(m)] - k2:+.1e})")
    # BM-06 (uniform 1.10) for the item-2 answer
    ku = 1.10 / (1 + 2 * L2 * BY**2)
    ku_fd = [fd_sep(m, [1.10] * 8)[0] for m in MS]
    eu = [x - ku for x in ku_fd]
    print(f"BM-06 analytic k = {ku:.8f}")
    print("  FD:", " ".join(f"m={m}: {x:.8f}" for m, x in zip(MS, ku_fd)))
    print("  error:", " ".join(f"{e:+.2e}" for e in eu))
    print("  observed order:", " ".join(f"{math.log2(eu[i] / eu[i + 1]):.4f}" for i in range(len(MS) - 1)))
    u48 = (4 * ku_fd[3] - ku_fd[2]) / 3
    print(f"  Richardson R(4,8) = {u48:.8f} (diff {u48 - ku:+.1e})")


if __name__ == "__main__":
    main()
```

Output (the "separable - full" differences come from ARPACK's random start vector and change between runs at the 1E-14 level; every other digit repeats exactly):
```
gamma = 0.040541;  By = 1.027358e-02 /cm;  L^2 By^2 = 1.055464e-02
roots in scan: ['1.10415325']
BM-07-2D analytic k = 1.10415325
  f(60.96)/f(0) = 0.477712;  f(121.92)/f(0) = 0.067567
  node-averaged x shape / column 0: 1.00000 0.92851 0.79063 0.59623 0.38169 0.23324 0.14276 0.08778
  FD m=1 node x shape / column 0: 1.00000 0.92979 0.79429 0.60303 0.36942 0.22636 0.13876 0.08518
  FD m=8 node x shape / column 0: 1.00000 0.92853 0.79069 0.59633 0.38149 0.23313 0.14270 0.08774
BM-07-2D FD reference k: m=1: 1.104967 m=2: 1.104360 m=4: 1.104205 m=8: 1.104166 m=16: 1.104157
  error vs analytic: +8.13e-04 +2.07e-04 +5.21e-05 +1.30e-05 +3.26e-06
  observed order: 1.9727 1.9931 1.9983 1.9996
  Richardson R(4,8) = 1.10415327 (diff +2.1e-08);  R(8,16) = 1.10415325 (diff +1.3e-09)
  full 2D sparse check m=1: 1.10496671  (separable - full = +2.2e-16)
  full 2D sparse check m=2: 1.10436050  (separable - full = +4.4e-16)
  full 2D sparse check m=4: 1.10420531  (separable - full = +3.3e-15)
  full 2D sparse check m=8: 1.10416628  (separable - full = -1.7e-14)
  full 2D sparse check m=16: 1.10415650  (separable - full = -2.9e-14)
BM-06 analytic k = 1.07725983
  FD: m=1: 1.07732268 m=2: 1.07727556 m=4: 1.07726376 m=8: 1.07726081 m=16: 1.07726007
  error: +6.29e-05 +1.57e-05 +3.93e-06 +9.83e-07 +2.46e-07
  observed order: 1.9985 1.9996 1.9999 2.0000
  Richardson R(4,8) = 1.07725983 (diff +8.6e-11)
```

## Information needed

Both items in version 1 are answered by the Architect in F-0020 (from SPEC-TECH-001 sections 6.2, 6.4 and 8):
- The code's albedo condition is gamma = (1 - alpha) / (2 (1 + alpha)) with a half-node term, leakage per face per unit area = phi_i d gamma / (d + gamma), d = 2D/h. This is the formula assumed here and the FD reference scheme, so the albedo benchmarks apply as written.
- The code sets a mirror on outer faces only through albedo = 1 on all outer faces. BM-01 runs as specified. BM-07 in its 1D form does not run on the code; BM-07-2D replaces it.

Nothing else is needed for BM-01 to BM-09 and BM-07-2D.
