---
id: RES-BEN-001
type: benchmarks
author_role: researcher
milestone: M2.1
version: 1
status: draft
owner: team
inputs: [BRIEF-001, D-0002, RES-LIT-001]
visible_to: [team-lead, liaison, architect, researcher, test-engineer, qa-reviewer, writer]
---

# Validation benchmarks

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
| BM-01 | Infinite medium: all boundaries mirror (or beta = 1). | Theory [R33, R34] | Any N; uniform k-inf = 1.10; D = 1.3 cm; Sigma_a = 0.013 /cm. Also repeat with D = 1.1 cm, Sigma_a = 0.0156 /cm. | k = 1.100000 (exact, to solver tolerance). Flux and node power flat: every node equal to within solver tolerance. Same result on any mesh. | Diffusion solver, boundary handling, nu-Sigma_f = k-inf x Sigma_a construction |
| BM-02 | Uniform quarter core, albedo 0.85 on outer faces, hot constants. | Theory [R33, R34]; my calculation | N = 8 (X = 121.92 cm); k-inf = 1.10; D = 1.3 cm; Sigma_a = 0.013 /cm; beta = 0.85. | Analytic k = 1.077260. Buckling Bx = By = 1.027358E-2 /cm. FD reference scheme at 1 node per assembly: 1.077323 (error +6.3E-5). | Diffusion solver, albedo boundary |
| BM-03 | As BM-02, cold constants. | Theory; my calculation | N = 8; k-inf = 1.10; D = 1.1 cm; Sigma_a = 0.0156 /cm; beta = 0.85. | Analytic k = 1.082877; B = 1.058905E-2 /cm. FD reference scheme, 1 node per assembly: 1.082926. | Cold state path |
| BM-04 | As BM-02, larger core. | Theory; my calculation | N = 16 (X = 243.84 cm); hot constants; k-inf = 1.10; beta = 0.85. | Analytic k = 1.092897; B = 5.700451E-3 /cm. Cold constants: k = 1.094803. | Core size switching |
| BM-05 | As BM-02, vacuum (Marshak) outer boundary. | Theory; my calculation | N = 8; hot constants; k-inf = 1.10; beta = 0. | Analytic k = 1.066070 (cold constants: 1.075703). N = 16: hot 1.091134, cold 1.093713. | Albedo formula over its full range |
| BM-06 | Mesh refinement of BM-02: split each assembly node into m x m sub-nodes (m = 1, 2, 4, 8, 16). | Theory; my calculation | As BM-02. | FD reference scheme: m = 1: 1.077323; 2: 1.077276; 4: 1.077264; 8: 1.077261; 16: 1.077260. Converges to the analytic 1.077260. Error falls by about 4 each time h halves (second order). Pass if the code converges to 1.077260 within 2E-6 and the observed order is between 1.8 and 2.2. | Mesh refinement behaviour (AC-3) |
| BM-07 | Two-zone slab (1D): inner zone k-inf = 1.15, outer zone k-inf = 1.00. Run as a 2D problem with one node row in y and mirror on both y faces, or as a 1D strip. | Theory (piecewise cos / cosh closed form); my calculation | Hot constants D = 1.3 cm, Sigma_a = 0.013 /cm in both zones. Mirror at x = 0; inner zone 0 to 60.96 cm (4 nodes); outer zone 60.96 to 121.92 cm (4 nodes); albedo 0.85 at x = 121.92 cm. | Analytic k = 1.115571. Analytic flux ratios: phi(60.96 cm) / phi(0) = 0.47932; phi(121.92 cm) / phi(0) = 0.06842. FD reference scheme: m = 1: 1.116360 (error +7.9E-4, about 79 pcm); 2: 1.115772; 4: 1.115622; 8: 1.115584; 16: 1.115574. Pass if refinement converges to 1.115571 within 5E-6. | Heterogeneous coarse-mesh error; material interface handling |
| BM-08 | Flux and power shape of BM-02. | Theory; my calculation | As BM-02. | Node-averaged 1D shape relative to the first (centre) node, nodes 1 to 8: 1.00000, 0.97554, 0.92721, 0.85619, 0.76424, 0.65358, 0.52694, 0.38740. 2D node power is the product of the x and y factors. Relative to the quarter-core average node power: centre node 1.7250, outer corner node 0.25889. Cold constants (BM-03): 1D shape 1.00000, 0.97401, 0.92272, 0.84744, 0.75015, 0.63336, 0.50011, 0.35386; centre / average 1.7887. The FD reference scheme agrees with the hot 1D shape within 5E-4 at 1 node per assembly and within 2E-5 with m = 8 sub-nodes per assembly. | Power distribution, symmetry, normalisation |
| BM-09 | Dominance ratio (convergence rate of unaccelerated power iteration) for BM-02 and BM-03. | Theory [R21, R23]; my calculation | As BM-02 and BM-03. Second symmetric mode: B2 X between pi and 1.5 pi (B2 = 3.2092E-2 /cm hot; 3.2699E-2 /cm cold). | Continuous-problem dominance ratio for the 2D quarter core: hot 0.9170, cold 0.9377. Unaccelerated power iteration should reduce the eigenvalue and source error by about this factor per iteration once early transients die out. The discrete value at 1 node per assembly differs slightly. With Chebyshev or other acceleration on, the converged k must equal the unaccelerated k to within the convergence tolerance. | Eigenvalue convergence (AC-3) |
| BM-10 | IAEA 2D LWR benchmark (Argonne problem 11-A2). Two-group. | [R25]; data cross-checked in [R26]; value from [R27] | Two-group: fuel D1 = 1.5, D2 = 0.4 cm, Sigma(1->2) = 0.02 /cm, Sigma_a1 = 0.010 /cm, Sigma_a2 = 0.080 / 0.085 / 0.130 /cm (fuel 1 / fuel 2 / fuel 2 + rod), nu-Sigma_f2 = 0.135 /cm, nu-Sigma_f1 = 0; reflector D1 = 2.0, D2 = 0.3 cm, Sigma(1->2) = 0.04 /cm, Sigma_a1 = 0, Sigma_a2 = 0.010 /cm. Axial buckling 0.8E-4 /cm^2 added as D B^2 to absorption. Outer boundary coefficient 0.4692. Geometry: see the problem book figure. | k = 1.02959 (reference as reported in secondary sources; I could not see the problem book; treat the last digit as uncertain). | Only a two-group solver. Not applicable to the current one-group model. |
| BM-11 | Control blade worth on lattice k-inf (input-data check, not a solver test). | [R8] Table 3; [R9] Tables 22 to 25 | BOL BWR lattices. R8: hot = fuel 1000 K, coolant 560 K; cold = 300 K. R9: fuel 900 K, moderator 600 K. | Delta k-inf (uncontrolled minus controlled). Cold: 0.149 to 0.152 (R8). Hot 40% void: 0.215 to 0.222 (R8); 0.186 to 0.272 (R9). Hot 0% void: 0.187 to 0.193 (R8); 0.172 to 0.242 (R9). Hot 70 to 80% void: 0.241 to 0.251 (R8, 70%); 0.199 to 0.321 (R9, 80%). Code-to-code (CASMO vs VIM) differences about 0.002 to 0.003. | Blade worth input (AC-4) |
| BM-12 | Lattice k-inf versus void at BOL (input-data check). | [R8] Tables 1 and 2 | GE11 and SPC 9x9 lattices with gadolinia, BOL, no xenon. | Uncontrolled k-inf, CASMO (VIM): GE11 hot 0% 1.08498 (1.08973); 40% 1.06681 (1.07070); 70% 1.04807 (1.04818); cold 1.12496 (1.12327). SPC hot 0% 1.08575 (1.09006); 40% 1.06942 (1.07144); 70% 1.05373 (1.05212); cold 1.11977 (1.11868). | BOL k-inf magnitude at about 45% void |
| BM-13 | Gadolinia k-inf peak location (input-data check). | [R11] Sec. 2.1; [R13] | Modern BWR lattices with gadolinia, depleted hot. | Peak k-inf at assembly burnup below about 20 GWd/MTU; heavier Gd loadings peak later and lower. Peak k-inf about 1.25 (0% void), 1.22 (40%), 1.18 (70%) for the OECD Phase IIIB assembly (R13, weak source). | k-inf versus exposure break point |
| BM-14 | Shutdown margin convention (rule check). | [R31] B 3.1.1; [R32] Def. 1.45, Sec. 3.2.A.1 | Cold (68 F, 20 C), xenon-free; highest-worth rod fully withdrawn; all other operable rods fully inserted. | SDM >= 0.38% delta-k/k when the highest-worth rod is found by analysis; >= 0.28% when found by test (R32). NUREG-1433 Rev. 5 places the value in the plant COLR and adds 0.10% delta-k/k for calculation-only demonstrations (R31). | Shutdown margin routine |
| BM-15 | BWR average bundle power and peaking (input-data check). | [R30] Table 1.8-1 | BWR/4: 3293 MWt, 764 assemblies. | Average bundle power 4.31 MWt (BWR/3 3.49, BWR/5 4.35, BWR/6 4.78). Design total peaking factor 2.21 to 3.0. A 9.0 MWt peak bundle power corresponds to radial peaking 2.09 on a 4.31 MWt average. | Thermal limit surrogate |

## Notes for the tester

- BM-01 to BM-09 test the solver. BM-11 to BM-15 test inputs and conventions against published data; they are ranges, not pass/fail values, unless the team sets an acceptance band.
- BM-07 is the most telling coarse-mesh test: at one node per assembly, the reference scheme is about 79 pcm high. A correct code of a different scheme should show an error of the same order that shrinks by about 4 per mesh halving.
- For the 2D uniform tests the problem separates, so a 1D run must give k = k-inf / (1 + L^2 B^2) with the same B: BM-02 in 1D gives 1.088511 (hot) and 1.091371 (cold).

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

## Information needed

- The exact albedo boundary formula in the code. All albedo benchmarks assume -D dphi/dn = (1 - beta) / (2 (1 + beta)) phi.
- Whether the solver can set mirror boundaries on outer faces (needed for BM-01 and the 1D form of BM-07). If not, BM-01 can use beta = 1.
