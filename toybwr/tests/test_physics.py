"""Physics checks of the diffusion solve, fast subset (B-8.0 fast subset; SPEC-TECH-001 6.1, 6.4, 10.1; TP-36).

Two groups of tests live here.

1. **The V-check rows of SPEC-TECH-001 v7.4 6.4 (F-0275).** Expected values come from CALC-001 v3
   (``build/calcs/CALC-001-benchmark-expected-values.ipynb``), traced to the benchmarks BM-01 to BM-09
   of RES-BEN-001. Each test names its V-check and benchmark in its docstring.

   =========  ===========================  ===========================================================
   Check      Benchmark                    What runs here (pytest keeps to m <= 4, SPEC-TECH-001 6.1)
   =========  ===========================  ===========================================================
   V-01       BM-01                        N = 8 square and the three outlines, albedo 1, both
                                           symmetries, hot and cold constants
   V-02       BM-02, BM-03, BM-04          m = 1 against the FD reference scheme; error vs analytic
   V-03       BM-05, albedo range          Richardson R(2, 4) vs analytic; monotone in albedo; albedo
                                           1 equals V-01. R(4, 8) stays in CALC-006
   V-04       BM-06                        m = 1, 2, 4; observed order; R(2, 4). m = 8 stays in CALC-006
   V-05       BM-07-2D                     rule (1) at m = 1, 2, 4; rule (3) from m = 1, 2, 4; the
                                           m = 1 error reported. Rule (2), R(4, 8), stays in CALC-006
   V-06       BM-08                        m = 1 rule. The m = 8 rule stays in CALC-006
   V-07       --                           quarter vs unfolded full core, 20 maps per outline
   V-08       --                           diagonal-symmetric maps on each outline
   V-09       --                           ``build_operator`` vs an independent assembly from 8.2
   V-11       BM-09                        plain iteration step by step; fitted ratio vs
                                           ``dominance_estimate`` vs analytic
   V-13 (a)   adversarial set (6.6)        fast subset: per core, the first loading of each search and
                                           the largest DR of each solve type on the version under
                                           test (F-0304 (c)), read from the record CALC-006 picks
                                           per MAJOR version (F-0306); v0's one documented miss (764 core,
                                           set index 330, hot rodded) is the known exception
                                           (decision #14)
   V-13 (b)   adversarial set (6.6)        the seam ``ToyBWR._solve`` on the (a) subset, flat and
                                           warm; with the seam identity test (STAMP 9 item 3);
                                           from M4.4 (skips until then). Maps with their own
                                           bounds (``V13_MAP_RECORD``: 1.x the known exception, 2.x
                                           the five 764 maps of SPEC-COMP-M4.13-CELLS 8) follow
                                           decision #17's rule (decisions #18 and #20)
   V-14 (a)   --                           ``solve_core`` 3D vs 2D, 20 maps per core
   =========  ===========================  ===========================================================

2. **Fourteen closed-form and dense-solver checks** written at M4.10 before 6.4 and CALC-001 were
   available (F-0275). They need no outside reference value, and they stay.

Assumptions
    The public docstrings of ``kinf_two_mode``, ``_albedo_coeff``, ``build_operator``,
    ``dominance_estimate``, ``power_iteration`` and ``solve_core`` and SPEC-TECH-001 8.2, 8.5 and 8.8
    describe the equations. Mesh refinement follows SPEC-TECH-001 6.3: ``np.kron`` of the mask,
    h / m, each sub-node takes its assembly's k-inf, mirror planes on the low-index faces.
"""
import functools
import math
import os

import numpy as np
import pytest

import toybwr
import toybwr.model

HERE = os.path.dirname(os.path.abspath(__file__))
ADVERSARIAL = os.path.join(HERE, "data", "bwr_toy_adversarial_set.npz")
DATA_DIR = os.path.dirname(toybwr.DATA_PATH)
#: A typical hot one-group parameter set (cm, 1/cm), used only for the analytic checks.
PARAMS = dict(D=1.3, sigma_a=0.013, h=15.24, albedo=0.85, symmetry="quarter")


def _params(**kw):
    """PARAMS with some entries replaced."""
    p = dict(PARAMS)
    p.update(kw)
    return p


def _k_eig(kmap, params):
    """Reference k-eff and power map by a dense generalized eigen-solve of A phi = (1/k) K phi.

    Args:
        kmap: 2D nodal k-inf map, NaN outside the fuel.
        params: diffusion parameters as for ``build_operator``.

    Returns:
        (k, power map with mean 1 over the fuel, NaN outside).
    """
    mask = np.isfinite(kmap)
    A, _ = toybwr.build_operator(mask, params)
    K = np.diag(kmap[mask])
    w, v = np.linalg.eig(np.linalg.solve(A, K))   # K phi = k A phi, as A^-1 K phi = k phi (numpy only)
    i = int(np.argmax(w.real))
    phi = np.abs(v[:, i].real)
    pw = phi * kmap[mask]
    pm = np.full(kmap.shape, np.nan)
    pm[mask] = pw / pw.mean()
    return float(w[i].real), pm


# --------------------------------------------------------------- two-mode reactivity (8.4)

def test_kinf_two_mode_closed_form():
    """Two-mode linear reactivity: k0 at E = 0, k_peak at E_bo, slope -b after E_bo; with E_bo = 0
    it is k0 - b E. Exact to round-off."""
    E = np.array([0.0, 5.0, 10.0, 20.0, 40.0])
    k = toybwr.kinf_two_mode(E, 1.10, 10.0, 1.20, 0.008)
    want = np.array([1.10, 1.15, 1.20, 1.20 - 0.08, 1.20 - 0.24])
    assert np.allclose(k, want, rtol=0, atol=1e-14)
    k0 = toybwr.kinf_two_mode(E, 1.25, 0.0, 1.25, 0.01)
    assert np.allclose(k0, 1.25 - 0.01 * E, rtol=0, atol=1e-14)
    assert k.shape == E.shape


# --------------------------------------------------------------- boundary condition (6.5)

def test_albedo_coefficient_limits():
    """Boundary: albedo 1 is reflective (no leakage); albedo 0 is the Marshak vacuum condition
    J = phi_s / 2 with a half-node diffusion term; the leakage falls as the albedo rises."""
    D, sa, h = PARAMS["D"], PARAMS["sigma_a"], PARAMS["h"]
    assert toybwr.model._albedo_coeff(D, sa, h, 1.0) == 0.0
    d, g = 2 * D / h, 0.5
    assert toybwr.model._albedo_coeff(D, sa, h, 0.0) == pytest.approx(d * g / (d + g) / (sa * h), rel=1e-14)
    vals = [toybwr.model._albedo_coeff(D, sa, h, a) for a in np.linspace(0, 1, 11)]
    assert all(x > y for x, y in zip(vals, vals[1:-1])) and vals[-1] == 0.0


# --------------------------------------------------------------- infinite medium

@pytest.mark.parametrize("symmetry", ["quarter", "none"])
def test_reflective_uniform_core_gives_kinf(symmetry):
    """Infinite medium: a uniform core with reflective outer faces (albedo 1) has k-eff = k-inf and a
    flat flux and power (1e-9)."""
    kmap = np.full((5, 5), 1.137)
    keff, flux, power = toybwr.solve_core(kmap, _params(albedo=1.0, symmetry=symmetry))
    assert keff == pytest.approx(1.137, abs=1e-9)
    assert np.allclose(flux, 1.0, atol=1e-9) and np.allclose(power, 1.0, atol=1e-9)


def test_uniform_core_matches_dense_eigenvalue():
    """Uniform leaking core: k-eff = k-inf / lambda_min(A), the smallest eigenvalue of the loss
    matrix from a dense symmetric eigen-solve (1e-9)."""
    mask = np.ones((6, 6), bool)
    mask[4:, 4:] = False
    kmap = np.where(mask, 1.2, np.nan)
    A, _ = toybwr.build_operator(mask, PARAMS)
    lam = np.linalg.eigvalsh(A).min()
    keff, _, _ = toybwr.solve_core(kmap, PARAMS)
    assert keff == pytest.approx(1.2 / lam, abs=1e-9)
    assert keff < 1.2


def test_heterogeneous_core_matches_dense_eigen_solve():
    """Heterogeneous core: k-eff and the power map equal a dense generalized eigen-solve of the same
    discrete equations (k 1e-9, power 1e-6)."""
    m = toybwr.ToyBWR(toybwr.DATA_PATH)
    kmap = np.full(m.mask.shape, np.nan)
    kmap[m.mask] = np.random.default_rng(11).uniform(0.95, 1.20, m.n_pos)
    keff, _, power = toybwr.solve_core(kmap, m.hot)
    k_ref, p_ref = _k_eig(kmap, m.hot)
    assert keff == pytest.approx(k_ref, abs=1e-9)
    assert np.allclose(power[m.mask], p_ref[m.mask], atol=1e-6)


def test_leakage_rises_as_albedo_falls_and_core_shrinks():
    """Leakage: for a uniform core, k-eff rises with the albedo and with the core size."""
    k_by_albedo = [toybwr.solve_core(np.full((5, 5), 1.1), _params(albedo=a))[0] for a in (0.0, 0.5, 0.9, 1.0)]
    assert all(x < y for x, y in zip(k_by_albedo, k_by_albedo[1:]))
    k_by_size = [toybwr.solve_core(np.full((n, n), 1.1), _params(albedo=0.5))[0] for n in (3, 5, 8)]
    assert all(x < y for x, y in zip(k_by_size, k_by_size[1:]))


# --------------------------------------------------------------- symmetry

def test_quarter_core_equals_mirrored_full_core():
    """Mirror symmetry: a quarter core with zero-current symmetry planes gives the same k-eff and
    the same power shape as the full core built by mirroring it, solved with no symmetry (1e-8)."""
    m = toybwr.ToyBWR(toybwr.DATA_PATH)
    q = np.full(m.mask.shape, np.nan)
    q[m.mask] = np.random.default_rng(12).uniform(0.95, 1.20, m.n_pos)
    full = np.block([[q[::-1, ::-1], q[::-1, :]], [q[:, ::-1], q]])
    kq, _, pq = toybwr.solve_core(q, m.hot)
    kf, _, pf = toybwr.solve_core(full, dict(m.hot, symmetry="none"))
    assert kf == pytest.approx(kq, abs=1e-8)
    n = q.shape[0]
    quadrant = pf[n:, n:]
    assert np.allclose(quadrant[m.mask], pq[m.mask], atol=1e-6)


# --------------------------------------------------------------- normalization and batching

def test_solve_core_normalization_and_batch():
    """``solve_core`` output: flux and power mean 1 over the fuel, NaN outside; a (P, nx, ny) input
    gives the same k-eff as P single solves (1e-9)."""
    m = toybwr.ToyBWR(toybwr.DATA_PATH)
    maps = np.random.default_rng(13).uniform(0.95, 1.20, (3,) + m.mask.shape)
    maps[:, ~m.mask] = np.nan
    k3, f3, p3 = toybwr.solve_core(maps, m.hot)
    assert k3.shape == (3,)
    for i in range(3):
        k, f, p = toybwr.solve_core(maps[i], m.hot)
        assert k3[i] == pytest.approx(k, abs=1e-9)
        assert np.isnan(f[~m.mask]).all() and np.isnan(p[~m.mask]).all()
        assert f[m.mask].mean() == pytest.approx(1.0, abs=1e-12)
        assert p[m.mask].mean() == pytest.approx(1.0, abs=1e-12)


def test_power_iteration_chebyshev_equals_plain():
    """The Chebyshev-accelerated power method converges to the plain power method's answer
    (k 1e-9, flux 1e-6) on a heterogeneous core."""
    m = toybwr.ToyBWR(toybwr.DATA_PATH)
    kin = np.random.default_rng(14).uniform(0.95, 1.20, (2, m.n_pos))
    k1, p1 = toybwr.power_iteration(m.Ainv_hot, kin, tol=1e-10, max_iter=20000)
    k2, p2 = toybwr.power_iteration(m.Ainv_hot, kin, tol=1e-10, max_iter=20000, beta=m.beta_hot)
    assert np.allclose(k1, k2, atol=1e-9) and np.allclose(p1, p2, atol=1e-6)


def test_dominance_estimate_matches_eigenvalues():
    """``dominance_estimate`` is the ratio of the two largest eigenvalues of A^-1, in (0, 1)."""
    m = toybwr.ToyBWR(toybwr.DATA_PATH)
    w = np.sort(np.linalg.eigvals(m.Ainv_hot).real)[::-1]
    dr = toybwr.dominance_estimate(m.Ainv_hot)
    assert dr == pytest.approx(w[1] / w[0], rel=1e-10)
    assert 0.0 < dr < 1.0


# --------------------------------------------------------------- fast V-13 subset (6.6)

@pytest.mark.parametrize("core, name", [("c240", "bwr_toy_data.json"), ("c560", "bwr_toy_data_560.json"),
                                        ("c764", "bwr_toy_data_764.json")])
def test_adversarial_subset_gives_physical_results(core, name):
    """Fast V-13 subset: the four stored adversarial loadings with the highest v0 hot dominance ratio
    give finite results, k-eff in (0.5, 2), power shapes of mean 1, and no unconverged solve where
    the model reports the count (``n_solve_unconverged``, from 1.0.0)."""
    with np.load(ADVERSARIAL) as z:
        pats, dr = z[f"{core}/patterns"], z[f"{core}/v0_dr"]
    pick = np.argsort(-dr.max(axis=1), kind="stable")[:4]
    m = toybwr.ToyBWR(os.path.join(DATA_DIR, name))
    r = m.evaluate_patterns(pats[pick])
    for k in ("keff", "keff_rod", "L_efpd", "pbpr", "sdm", "cv", "rpf_states"):
        assert np.all(np.isfinite(r[k])), k
    assert np.all((r["keff"] > 0.5) & (r["keff"] < 2.0))
    assert np.allclose(r["rpf_states"].mean(axis=2), 1.0, atol=1e-9)
    if "n_solve_unconverged" in r:
        assert np.all(np.asarray(r["n_solve_unconverged"]) == 0)


# =============================================================================================
# V-check rows of SPEC-TECH-001 v7.4 6.4, expected values from CALC-001 v3 (F-0275)
# =============================================================================================

#: Node (assembly) width, cm (RES-BEN-001 geometry; CALC-001 Inputs).
H = 15.24
#: One-group constants (D cm, Sigma_a 1/cm): hot BM-02, cold BM-03 (CALC-001 Inputs; SPEC-TECH-001 8.3).
HOT = (1.3, 0.013)
COLD = (1.1, 0.0156)
#: Uniform k-inf of BM-01 to BM-06 (CALC-001 Inputs).
KINF = 1.10
#: Albedo of the benchmark outer faces (BM-02 to BM-04, BM-07-2D).
ALBEDO = 0.85

# CALC-001 v3 values. "8 digits" are the code-run values of cell "BM-07-2D and BM-06: FD reference
# scheme" (RES-BEN-001 v2 "Values for a code run"); "6 dp" are RES-BEN-001 values at their stated digits.
#: BM-02 / BM-06 analytic k (CALC-001, 8 digits).
BM02_ANALYTIC = 1.07725983
#: BM-06 FD reference k at m = 1, 2, 4 (CALC-001, 8 digits). m = 8 (1.07726081) is CALC-006's.
BM06_FD = {1: 1.07732268, 2: 1.07727556, 4: 1.07726376}
#: BM-02 FD error at m = 1, stated to 2 significant figures (CALC-001; 6.4 V-02 "expected +6.3e-5").
BM02_FD_ERROR_M1 = 6.3e-5
#: BM-03 analytic k (6 dp) and FD reference k at m = 1 (6 dp; CALC-001 states no more digits).
BM03_ANALYTIC = 1.082877
BM03_FD_M1 = 1.082926
#: BM-04 analytic k, N = 16, hot and cold (6 dp). CALC-001 states no BM-04 FD value.
BM04_ANALYTIC = {"hot": 1.092897, "cold": 1.094803}
#: BM-05 (albedo 0, Marshak vacuum) analytic k, N = 8 (6 dp).
BM05_ANALYTIC = {"hot": 1.066070, "cold": 1.075703}
#: BM-07-2D: k-inf per assembly column, FD reference k at m = 1, 2, 4 (8 digits), analytic k, and the
#: m = 1 coarse-mesh error stated to 2 significant figures (+8.1e-4, about 81 pcm).
BM07_COLS = [1.15] * 4 + [1.00] * 4
BM07_FD = {1: 1.10496671, 2: 1.10436050, 4: 1.10420531}
BM07_ANALYTIC = 1.10415325
BM07_ERROR_M1 = 8.1e-4
#: BM-08 node-averaged 1D cosine shape, normalised to the centre node (5 dp), and centre / average of
#: the 2D node power (4 dp), for BM-02 (hot) and BM-03 (cold).
BM08_SHAPE = {"hot": (1.00000, 0.97554, 0.92721, 0.85619, 0.76424, 0.65358, 0.52694, 0.38740),
              "cold": (1.00000, 0.97401, 0.92272, 0.84744, 0.75015, 0.63336, 0.50011, 0.35386)}
BM08_CENTRE = {"hot": 1.7250, "cold": 1.7887}
#: BM-09 analytic dominance ratio of the 2D quarter core (4 dp).
BM09_DR = {"hot": 0.9170, "cold": 0.9377}

CORES = (("c240", "bwr_toy_data.json", 240), ("c560", "bwr_toy_data_560.json", 560),
         ("c764", "bwr_toy_data_764.json", 764))
#: V-13 tolerances (6.4): GA-path Chebyshev solve against plain tol 1e-12.
V13_DK, V13_DPHI, GA_TOL, GA_CAP, REF_CAP = 1e-6, 1e-4, 1e-6, 5000, 10 ** 6
#: v0's one recorded V-13 miss (6.4 V-13, decision #14; CALC-006 v1 and v2, F-0143): core, set index,
#: solve type. Its bounds, and on 2.x those of four more maps, are in ``V13_MAP_RECORD``.
V13_KNOWN_MISS = ("c764", 330, "hot_rod")
#: Maps judged against their own recorded max |dphi| instead of 1e-4, per MAJOR model version (v0
#: counts as 1), core and set index: the state-0 hot rodded map of that loading, flat started and warm
#: started (SPEC-TECH-001 v7.15 6.4 V-13 and 6.6.1; SPEC-COMP-M4.2-VERIF 5 assertion 2). Only under
#: v0's method ``cheb-v0``; a new method gets no exception (decision #14).
#: - MAJOR 1: the known exception, 1.008e-4 flat (CALC-006 v1, F-0143) and 1.0296e-4 warm (CALC-006
#:   v4, F-0287 option 1; final, kept for 1.x by decision #17: SPEC-TECH-001 v7.15 6.6.1 rule 6).
#: - MAJOR 2 (from ``2.0.0-dev.2``, and ``2.0.0``, which carries its numbers): the five 764 maps that
#:   miss 1e-4 with the corrected control cells (decisions #18 and #20; SPEC-COMP-M4.13-CELLS 8), with
#:   the values measured at 5 significant figures on the cells prototype (NOTE-T-M4.13-4 2; CALC-006 v5
#:   on the tag is the record). Decision #17's rule is unchanged: accept the measured values and
#:   document them. The worst are 1.3416e-4 warm (set 340) and 1.2543e-4 flat (set 331); sets 334, 335
#:   and 339 are back at 1e-4. Where a start type measured within 1e-4 (set 332 flat) its bound stays
#:   1e-4 (``_v13_bound``). ``2.0.0-dev.1``'s eight-map record (CALC-006 v4.3) is history.
#: The bound is the recorded value plus half a unit of its last recorded digit (6.6.1 rule 2).
#: Every other map and solve keeps 1e-4; |dk| <= 1e-6 everywhere.
V13_MAP_RECORD = {
    1: {("c764", 330): {"flat": 1.008e-4, "warm": 1.0296e-4}},
    2: {("c764", 330): {"flat": 1.1041e-4, "warm": 1.0991e-4},
        ("c764", 331): {"flat": 1.2543e-4, "warm": 1.2594e-4},
        ("c764", 332): {"flat": 9.8649e-5, "warm": 1.0061e-4},
        ("c764", 333): {"flat": 1.1012e-4, "warm": 1.2693e-4},
        ("c764", 340): {"flat": 1.0978e-4, "warm": 1.3416e-4}},
}


def _major():
    """The MAJOR part of ``toybwr.MODEL_VERSION`` as an int; 1 for v0, which has no version."""
    v = getattr(toybwr, "MODEL_VERSION", None)
    return 1 if v is None else int(v.split(".")[0])


def _half_unit_up(x):
    """``x`` plus half a unit of its last written digit: 1.008e-4 -> 1.0085e-4, 2.2234e-4 -> 2.22345e-4.

    The digits are those of ``repr(x)``, which for a literal of up to 15 significant figures is the
    literal as written."""
    import decimal
    return float(decimal.Decimal(repr(x)) + decimal.Decimal(5).scaleb(decimal.Decimal(repr(x)).as_tuple().exponent - 1))


def _v13_bound(core, i, start):
    """The max |dphi| bound of the state-0 hot rodded map of set index ``i`` on ``core`` for a solve
    started ``start`` ("flat" or "warm") under ``cheb-v0``: the map's recorded value plus half a unit
    (never below 1e-4) if ``V13_MAP_RECORD`` lists the map for this MAJOR version, else 1e-4."""
    rec = V13_MAP_RECORD.get(_major(), {}).get((core, i))
    return V13_DPHI if rec is None else max(V13_DPHI, _half_unit_up(rec[start]))


def _recorded_maps(core):
    """Set indexes of ``core`` that ``V13_MAP_RECORD`` lists for this MAJOR version (sorted)."""
    return sorted(i for c, i in V13_MAP_RECORD.get(_major(), {}) if c == core)


def _const(state):
    """Return (D, Sigma_a) for "hot" or "cold"."""
    return HOT if state == "hot" else COLD


def _gamma(albedo):
    """Albedo coefficient gamma = (1 - alpha) / (2 (1 + alpha)) (SPEC-TECH-001 8.2; CALC-001)."""
    return (1.0 - albedo) / (2.0 * (1.0 + albedo))


def _bisect(f, a, b):
    """Root of ``f`` in [a, b] by bisection to the last bit (numpy-free scalar code; the fast set uses no
    scipy, SPEC-COMP-M4.2-VERIF 4).

    Raises:
        ValueError: if ``f(a)`` and ``f(b)`` have the same sign.
    """
    fa = f(a)
    if fa * f(b) > 0:
        raise ValueError("no sign change in the bracket")
    for _ in range(200):
        c = 0.5 * (a + b)
        if c <= a or c >= b:
            break
        fc = f(c)
        if fc == 0.0:
            return c
        if (fc < 0) == (fa < 0):
            a, fa = c, fc
        else:
            b = c
    return 0.5 * (a + b)


def _analytic_k(state, N, albedo, kinf=KINF):
    """Analytic k of a uniform N x N quarter core with mirrors at x = 0, y = 0 (CALC-001 Method 1).

    The fundamental buckling B solves D B tan(B X) = gamma, X = N h, with B X in (0, pi/2); then
    k = k-inf / (1 + L^2 2 B^2), L^2 = D / Sigma_a.

    Args:
        state: "hot" or "cold" constants.
        N: assemblies per side.
        albedo: outer-face albedo in [0, 1].
        kinf: uniform k-inf.

    Returns:
        float: the analytic k (k-inf itself for albedo 1).

    Raises:
        ValueError: from ``_bisect`` if the bracket holds no root (not expected for albedo in [0, 1)).
    """
    D, sa = _const(state)
    g = _gamma(albedo)
    if g == 0.0:
        return kinf
    X = N * H
    B = _bisect(lambda b: D * b * math.tan(b * X) - g, 1e-12, math.pi / (2 * X) - 1e-12)
    return kinf / (1.0 + D / sa * 2.0 * B * B)


def _fd_reference_k(state, N, m=1, albedo=ALBEDO, kinf=KINF):
    """FD reference scheme k of a uniform N x N quarter core (CALC-001 Method 2, rebuilt from it).

    1D mesh-centred leakage matrix with a mirror at 0 and the half-node albedo term at X; the 2D core
    separates, so k = k-inf / (1 + 2 lambda_min / Sigma_a).

    Args:
        state: "hot" or "cold". N: assemblies per side. m: sub-nodes per assembly. albedo: outer faces.
        kinf: uniform k-inf.

    Returns:
        float: the FD reference k.
    """
    D, sa = _const(state)
    n = N * m
    hh = N * H / n
    c = D / hh ** 2
    A = np.zeros((n, n))
    for i in range(n):
        if i > 0:
            A[i, i] += c
            A[i, i - 1] -= c
        if i < n - 1:
            A[i, i] += c
            A[i, i + 1] -= c
    g = _gamma(albedo)
    A[n - 1, n - 1] += (g * (2 * D / hh) / (2 * D / hh + g)) / hh
    return kinf / (1.0 + 2.0 * np.linalg.eigvalsh(A).min() / sa)


@functools.lru_cache(maxsize=None)
def _code_square(state, N, m=1, albedo=ALBEDO, cols=None, kinf=KINF, symmetry="quarter"):
    """Run the code's ``solve_core`` on an N x N square refined m x m (SPEC-TECH-001 6.3).

    Args:
        state: "hot" or "cold" constants.
        N: assemblies per side.
        m: sub-nodes per assembly side.
        albedo: outer-face albedo.
        cols: optional tuple of k-inf per assembly column (length N); else uniform ``kinf``.
        kinf: uniform k-inf when ``cols`` is None.
        symmetry: "quarter" (mirrors on the low-index faces) or "none".

    Returns:
        (k, assembly power map (N, N) with mean 1, flux map at sub-node level).

    Results are cached: several V-checks share the same solves.
    """
    D, sa = _const(state)
    K = np.full((N, N), kinf) if cols is None else np.tile(np.asarray(cols, float), (N, 1))
    Kf = np.kron(K, np.ones((m, m)))
    params = dict(D=D, sigma_a=sa, h=H / m, albedo=albedo, symmetry=symmetry)
    k, flux, power = toybwr.solve_core(Kf, params)
    pw = power.reshape(N, m, N, m).sum(axis=(1, 3))
    return float(k), pw / pw.mean(), flux


def _richardson(k_coarse, k_fine):
    """Second-order Richardson value (4 k_fine - k_coarse) / 3 (SPEC-TECH-001 6.3)."""
    return (4.0 * k_fine - k_coarse) / 3.0


def _order(k1, k2, k4):
    """Observed order log2(|k_m - k_2m| / |k_2m - k_4m|) (SPEC-TECH-001 6.3)."""
    return math.log2(abs(k1 - k2) / abs(k2 - k4))


@pytest.fixture(scope="module")
def models():
    """The three shipped cores, built from ``toybwr/data/``: {core label: ToyBWR}."""
    return {c: toybwr.ToyBWR(os.path.join(DATA_DIR, f)) for c, f, _ in CORES}


# --------------------------------------------------------------- V-01 (BM-01)

@pytest.mark.parametrize("state", ["hot", "cold"])
@pytest.mark.parametrize("symmetry", ["quarter", "none"])
def test_v01_infinite_medium(models, state, symmetry):
    """V-01 (BM-01): with albedo 1 on every outer face and k-inf 1.10 everywhere, the N = 8 square and
    the three real outlines give |k - 1.10| <= 1e-9 and a flat flux, max |phi - 1| <= 1e-8 (6.4)."""
    D, sa = _const(state)
    masks = {"N=8 square": np.ones((8, 8), bool)}
    masks.update({c: mdl.mask for c, mdl in models.items()})
    for name, mask in masks.items():
        kmap = np.where(mask, KINF, np.nan)
        k, flux, _ = toybwr.solve_core(kmap, dict(D=D, sigma_a=sa, h=H, albedo=1.0, symmetry=symmetry))
        assert abs(k - KINF) <= 1e-9, (name, k)
        assert np.nanmax(np.abs(flux[mask] - 1.0)) <= 1e-8, name


# --------------------------------------------------------------- V-02 (BM-02, BM-03, BM-04)

def test_v02_fd_reference_scheme_rebuilt_reproduces_calc001():
    """V-02 precondition: the FD reference scheme rebuilt here (CALC-001 Method 2) reproduces CALC-001's
    stated values, BM-02 m = 1 to 8 digits and BM-03 m = 1 to 6 dp, so it may supply the BM-04 values
    that CALC-001 does not state."""
    assert round(_fd_reference_k("hot", 8), 8) == BM06_FD[1]
    assert round(_fd_reference_k("cold", 8), 6) == BM03_FD_M1


@pytest.mark.parametrize("case, state, N", [("BM-02", "hot", 8), ("BM-03", "cold", 8),
                                            ("BM-04 hot", "hot", 16), ("BM-04 cold", "cold", 16)])
def test_v02_code_equals_fd_reference_at_one_node_per_assembly(case, state, N):
    """V-02 (BM-02, BM-03, BM-04): at m = 1 the code's k equals the FD reference k within 1e-6 (6.4).

    The reference is the rebuilt scheme (8+ digits), checked against CALC-001 by the test above.
    The error against the analytic k is reported (6.4); for BM-02 it is +6.3e-5 at 2 significant
    figures, as CALC-001 states, and every case lies above its analytic value (the FD scheme
    over-estimates k at coarse mesh)."""
    k, _, _ = _code_square(state, N)
    k_fd = _fd_reference_k(state, N)
    assert abs(k - k_fd) <= 1e-6, (case, k, k_fd)
    k_ana = {"BM-02": BM02_ANALYTIC, "BM-03": BM03_ANALYTIC, "BM-04 hot": BM04_ANALYTIC["hot"],
             "BM-04 cold": BM04_ANALYTIC["cold"]}[case]
    err = k - k_ana
    print(f"V-02 {case}: code k {k:.8f}, FD ref {k_fd:.8f}, code - FD {k - k_fd:+.2e}, "
          f"code - analytic {err:+.3e}")
    assert err > 0, (case, err)
    if case == "BM-02":
        assert float(f"{err:.1e}") == BM02_FD_ERROR_M1, err


# --------------------------------------------------------------- V-03 (BM-05 and the albedo range)

def test_v03_analytic_values_reproduce_calc001():
    """V-03 precondition: the analytic k computed here (CALC-001 Method 1) equals CALC-001's stated
    BM-05 (albedo 0) and BM-02 / BM-03 (albedo 0.85) values at 6 dp, so it may supply the albedo 0.25
    and 0.5 values that CALC-001 does not state."""
    for state in ("hot", "cold"):
        assert round(_analytic_k(state, 8, 0.0), 6) == BM05_ANALYTIC[state]
    assert round(_analytic_k("hot", 8, 0.85), 8) == BM02_ANALYTIC
    assert round(_analytic_k("cold", 8, 0.85), 6) == BM03_ANALYTIC


@pytest.mark.parametrize("state", ["hot", "cold"])
def test_v03_albedo_over_its_full_range(state):
    """V-03 (BM-05 and alpha in {0, 0.25, 0.5, 0.85, 1}), N = 8 square, k-inf 1.10.

    Fast form at m <= 4: the Richardson value R(2, 4) is within 2e-6 of the analytic k (the 6.4 rule
    uses R(4, 8), which needs m = 8 and stays in CALC-006; R(2, 4) is the same extrapolation one
    mesh coarser). k rises strictly with alpha at m = 1 and m = 4, and alpha = 1 equals V-01
    (|k - 1.10| <= 1e-9)."""
    alphas = (0.0, 0.25, 0.5, 0.85, 1.0)
    k1 = [_code_square(state, 8, 1, a)[0] for a in alphas]
    k2 = [_code_square(state, 8, 2, a)[0] for a in alphas]
    k4 = [_code_square(state, 8, 4, a)[0] for a in alphas]
    for a, c, f in zip(alphas, k2, k4):
        r = _richardson(c, f)
        k_ana = _analytic_k(state, 8, a)
        print(f"V-03 {state} alpha {a}: R(2,4) {r:.9f}, analytic {k_ana:.9f}, diff {r - k_ana:+.2e}")
        assert abs(r - k_ana) <= 2e-6, (a, r, k_ana)
    assert all(x < y for x, y in zip(k1, k1[1:])), k1
    assert all(x < y for x, y in zip(k4, k4[1:])), k4
    assert abs(k1[-1] - KINF) <= 1e-9 and abs(k4[-1] - KINF) <= 1e-9


# --------------------------------------------------------------- V-04 (BM-06)

def test_v04_mesh_refinement_uniform_core():
    """V-04 (BM-06): BM-02 refined m = 1, 2, 4 on the code.

    - the code equals CALC-001's 8-digit FD reference k at each m within 1e-6 (the V-02 rule, here
      under refinement);
    - the observed order from m = 1, 2, 4 is in [1.8, 2.2] (6.4);
    - the Richardson value R(2, 4) is within 2e-6 of 1.077260 (analytic 1.07725983).
    The m = 8 value and R(4, 8) stay in CALC-006 (m = 8 is too slow for pytest, 6.1)."""
    k = {m: _code_square("hot", 8, m)[0] for m in (1, 2, 4)}
    for m in (1, 2, 4):
        assert abs(k[m] - BM06_FD[m]) <= 1e-6, (m, k[m], BM06_FD[m])
    p = _order(k[1], k[2], k[4])
    assert 1.8 <= p <= 2.2, p
    r = _richardson(k[2], k[4])
    print(f"V-04: k {k}, observed order {p:.4f}, R(2,4) {r:.8f} (analytic {BM02_ANALYTIC})")
    assert abs(r - BM02_ANALYTIC) <= 2e-6, r


# --------------------------------------------------------------- V-05 (BM-07-2D)

def test_v05_heterogeneous_core_two_zones():
    """V-05 (BM-07-2D): N = 8, k-inf 1.15 in columns 0 to 3 and 1.00 in columns 4 to 7, hot, alpha 0.85.

    - rule (1): code k at m = 1, 2, 4 equals CALC-001's FD reference k within 1e-6;
    - rule (3): observed order from m = 1, 2, 4 in [1.8, 2.2];
    - rule (4), reported: the m = 1 coarse-mesh error is +8.1e-4 at 2 significant figures.
    Rule (2), R(4, 8) within 5e-6 of the analytic k, needs m = 8 and stays in CALC-006 (TP-36 note)."""
    cols = tuple(BM07_COLS)
    k = {m: _code_square("hot", 8, m, cols=cols)[0] for m in (1, 2, 4)}
    for m in (1, 2, 4):
        assert abs(k[m] - BM07_FD[m]) <= 1e-6, (m, k[m], BM07_FD[m])
    p = _order(k[1], k[2], k[4])
    assert 1.8 <= p <= 2.2, p
    err = k[1] - BM07_ANALYTIC
    print(f"V-05: k {k}, observed order {p:.4f}, m = 1 error {err:+.3e} ({err * 1e5:.1f} pcm)")
    assert float(f"{err:.1e}") == BM07_ERROR_M1, err


# --------------------------------------------------------------- V-06 (BM-08)

@pytest.mark.parametrize("state", ["hot", "cold"])
def test_v06_power_shape_and_normalisation(state):
    """V-06 (BM-08), m = 1: the code's power on the BM-02 (hot) and BM-03 (cold) cores.

    The 1D shape (row 0 of the assembly power, over its centre node) is within 5e-4 of the analytic
    node averages, and centre / average of the 2D power is within 2e-3 of CALC-001's value (6.4).
    The power map has mean 1 over the 64 nodes. The m = 8 rule (2e-5 and 1e-4) stays in CALC-006."""
    _, pw, _ = _code_square(state, 8)
    assert pw.mean() == pytest.approx(1.0, abs=1e-12)
    shape = pw[0] / pw[0, 0]
    diff = np.abs(shape - np.array(BM08_SHAPE[state])).max()
    print(f"V-06 {state}: max |shape - analytic| {diff:.2e}; centre/average {pw[0, 0]:.5f}")
    assert diff <= 5e-4, diff
    assert abs(pw[0, 0] - BM08_CENTRE[state]) <= 2e-3, pw[0, 0]


# --------------------------------------------------------------- V-07 (mirror symmetry)

@pytest.mark.parametrize("core", ["c240", "c560", "c764"])
def test_v07_quarter_core_equals_unfolded_full_core(models, core):
    """V-07: for each real outline and 20 random k-inf maps (uniform in [0.95, 1.20],
    ``default_rng(7000 + core size)``), the quarter core and the unfolded full core (symmetry "none")
    give |dk| <= 1e-10, and the flux of each of the four full-core quadrants, mirrored back, equals
    the quarter flux within 1e-8 (6.4)."""
    m = models[core]
    size = dict((c, n) for c, _, n in CORES)[core]
    q = np.full((20,) + m.mask.shape, np.nan)
    q[:, m.mask] = np.random.default_rng(7000 + size).uniform(0.95, 1.20, (20, m.n_pos))
    top = np.concatenate([q[:, ::-1, ::-1], q[:, ::-1, :]], axis=2)
    bottom = np.concatenate([q[:, :, ::-1], q], axis=2)
    full = np.concatenate([top, bottom], axis=1)
    kq, fq, _ = toybwr.solve_core(q, m.hot)
    kf, ff, _ = toybwr.solve_core(full, dict(m.hot, symmetry="none"))
    assert np.abs(kq - kf).max() <= 1e-10
    n = m.mask.shape[0]
    quadrants = (ff[:, n:, n:], ff[:, :n, :n][:, ::-1, ::-1], ff[:, :n, n:][:, ::-1, :], ff[:, n:, :n][:, :, ::-1])
    for quad in quadrants:
        assert np.abs(quad[:, m.mask] - fq[:, m.mask]).max() <= 1e-8


# --------------------------------------------------------------- V-08 (octant symmetry)

@pytest.mark.parametrize("core", ["c240", "c560", "c764"])
def test_v08_diagonal_symmetric_map_gives_symmetric_flux(models, core):
    """V-08: on each outline, 20 k-inf maps made symmetric about the diagonal give a flux symmetric
    about the diagonal within 1e-10 (6.4). The outline itself is symmetric (E-L06)."""
    m = models[core]
    size = dict((c, n) for c, _, n in CORES)[core]
    assert np.array_equal(m.mask, m.mask.T)
    q = np.full((20,) + m.mask.shape, np.nan)
    q[:, m.mask] = np.random.default_rng(8000 + size).uniform(0.95, 1.20, (20, m.n_pos))
    q = 0.5 * (q + q.transpose(0, 2, 1))
    _, flux, _ = toybwr.solve_core(q, m.hot)
    assert np.abs(flux[:, m.mask] - flux.transpose(0, 2, 1)[:, m.mask]).max() <= 1e-10


# --------------------------------------------------------------- V-09 (operator assembly)

def _assemble(mask, D, sa, h, albedo, symmetry):
    """Independent assembly of the loss matrix of SPEC-TECH-001 8.2 (not from the code).

    Node balance divided by Sigma_a h^2: A_ii = 1 + c (number of fuel neighbours) + beta_out n_out,i,
    A_ij = -c for each fuel neighbour j, with c = D / (Sigma_a h^2). n_out,i counts the faces that
    touch neither a fuel node nor a symmetry plane (symmetry "quarter": the low-index faces of row 0
    and column 0). beta_out = d gamma / (d + gamma) / (Sigma_a h), d = 2 D / h, and 0 when gamma = 0.

    Args:
        mask: 2D bool, True on fuel. D, sa, h: cm, 1/cm, cm. albedo: in [0, 1].
        symmetry: "quarter" or "none".

    Returns:
        (A, nodes): A (n, n) float; nodes (n, 2) in ``np.argwhere`` (raster) order.
    """
    nodes = np.argwhere(mask)
    index = -np.ones(mask.shape, int)
    index[tuple(nodes.T)] = np.arange(len(nodes))
    c = D / (sa * h * h)
    g = _gamma(albedo)
    d = 2.0 * D / h
    b_out = (d * g / (d + g)) / (sa * h) if g > 0 else 0.0
    A = np.eye(len(nodes))
    for i, (r, col) in enumerate(nodes):
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            rr, cc = r + dr, col + dc
            if symmetry == "quarter" and ((dr == -1 and r == 0) or (dc == -1 and col == 0)):
                continue                       # mirror plane: zero net current
            if 0 <= rr < mask.shape[0] and 0 <= cc < mask.shape[1] and mask[rr, cc]:
                A[i, i] += c
                A[i, index[rr, cc]] -= c
            else:
                A[i, i] += b_out               # outer or staircase face: albedo leakage
    return A, nodes


def test_v09_operator_assembly(models):
    """V-09: ``build_operator`` against the independent assembly of 8.2 on the BM squares (N = 8, 16),
    the three outlines, both symmetries, alpha in {0, 0.85, 1}, hot and cold constants:
    max |dA| <= 1e-14 max |A|, the same node order, A symmetric; and for each shipped core
    ||A Ainv - I|| <= 1e-10 (max element) for the model's own ``Ainv_hot`` and ``Ainv_cold`` (6.4)."""
    masks = {"N=8": np.ones((8, 8), bool), "N=16": np.ones((16, 16), bool)}
    masks.update({c: mdl.mask for c, mdl in models.items()})
    for name, mask in masks.items():
        for state in ("hot", "cold"):
            D, sa = _const(state)
            for symmetry in ("quarter", "none"):
                for albedo in (0.0, 0.85, 1.0):
                    params = dict(D=D, sigma_a=sa, h=H, albedo=albedo, symmetry=symmetry)
                    A, nodes = toybwr.build_operator(mask, params)
                    A_ref, nodes_ref = _assemble(mask, D, sa, H, albedo, symmetry)
                    case = (name, state, symmetry, albedo)
                    assert np.array_equal(nodes, nodes_ref), case
                    assert np.abs(A - A_ref).max() <= 1e-14 * np.abs(A_ref).max(), case
                    assert np.array_equal(A, A.T), case
    for core, m in models.items():
        for params, Ainv in ((m.hot, m.Ainv_hot), (m.cold, m.Ainv_cold)):
            A, _ = toybwr.build_operator(m.mask, params)
            assert np.abs(A @ Ainv - np.eye(m.n_pos)).max() <= 1e-10, core


# --------------------------------------------------------------- V-11 (BM-09)

#: Iteration window for the V-11 fit: past the start-up transient of the higher modes, and above
#: round-off for a ratio near 0.92 to 0.94.
V11_WINDOW = range(40, 121)
#: "tol = 0" of 6.4 V-11. E-E09 (4.3) will reject tol <= 0 from M4.3, so the test uses the smallest
#: positive float: no flux change can fall below it, so every call runs exactly max_iter steps (F-0280).
V11_TOL = 5e-324


@pytest.mark.parametrize("state", ["hot", "cold"])
def test_v11_plain_power_iteration_rate(state):
    """V-11 (BM-09): plain power iteration on BM-02 (hot) or BM-03 (cold), N = 8, m = 1.

    For j in 40..120 run ``power_iteration`` from the flat start with ``max_iter = j`` and no
    effective tolerance; the flux error max |phi_j - phi_exact| decays as DR^j. The ratio fitted by
    least squares to log(error) is within 0.005 of ``dominance_estimate``, and ``dominance_estimate``
    is within 0.01 of the analytic 0.9170 (hot) or 0.9377 (cold); the differences are printed (6.4)."""
    D, sa = _const(state)
    mask = np.ones((8, 8), bool)
    A, _ = toybwr.build_operator(mask, dict(D=D, sigma_a=sa, h=H, albedo=ALBEDO, symmetry="quarter"))
    Ainv = np.linalg.inv(A)
    kin = np.full((1, 64), KINF)
    w, v = np.linalg.eigh(A)
    phi_exact = np.abs(v[:, 0]) / np.abs(v[:, 0]).mean()
    errors = []
    for j in V11_WINDOW:
        _, phi = toybwr.power_iteration(Ainv, kin, tol=V11_TOL, max_iter=j)
        errors.append(np.abs(phi[0] - phi_exact).max())
    slope = np.polyfit(np.array(V11_WINDOW, float), np.log(errors), 1)[0]
    fitted = math.exp(slope)
    dr = toybwr.dominance_estimate(Ainv)
    print(f"V-11 {state}: fitted ratio {fitted:.5f}, dominance_estimate {dr:.5f} "
          f"(fit - estimate {fitted - dr:+.5f}), analytic {BM09_DR[state]} (estimate - analytic "
          f"{dr - BM09_DR[state]:+.5f}); errors {errors[0]:.2e} .. {errors[-1]:.2e}")
    assert errors[-1] > 1e-12, "the window reaches round-off; the fit would be meaningless"
    assert abs(fitted - dr) <= 0.005
    assert abs(dr - BM09_DR[state]) <= 0.01


# --------------------------------------------------------------- V-13 (adversarial set, 6.6)

class _CountingArray(np.ndarray):
    """A matrix view that counts the products ``v @ self``; the product itself is unchanged.

    ``power_iteration`` applies A^-1 as ``(x * k) @ Ainv`` (SPEC-TECH-001 8.8), once per iteration
    plus once at the end for k-eff, so the count minus 1 is the number of iterations (CALC-006).
    """

    count = 0

    def __rmatmul__(self, other):
        """Count one product and return ``other @ self`` as a plain ndarray."""
        _CountingArray.count += 1
        return np.matmul(other, self.view(np.ndarray))


def _solve_counted(Ainv, kin, **kw):
    """Run ``power_iteration`` on one map and count its iterations.

    Args:
        Ainv: (n, n) inverse loss matrix. kin: (n,) k-inf map. kw: passed on (tol, max_iter, beta).

    Returns:
        (k-eff float, flux (n,), iterations int).

    Raises:
        AssertionError: if no product was counted (the counting view no longer sees the solve).
    """
    _CountingArray.count = 0
    k, phi = toybwr.power_iteration(Ainv.view(_CountingArray), kin[None], **kw)
    assert _CountingArray.count > 0, "the iteration counter saw no product"
    return float(k[0]), phi[0], _CountingArray.count - 1


def _dominance_ratio(Ainv, k):
    """lambda_2 / lambda_1 of the symmetric K^1/2 A^-1 K^1/2 for one positive k-inf map (6.6 step 1)."""
    s = np.sqrt(k)
    w = np.linalg.eigvalsh(s[:, None] * Ainv * s[None, :])
    return w[-2] / w[-1]


def _state0_maps(m, pat):
    """The state-0 solve maps of one loading, built from public names (SPEC-TECH-001 8.5, 6.6):
    hot all-rods-out (``kinf_hot`` at BOC), hot rodded (k-inf minus W_hot times the insertion
    fraction that the first ``critical_search`` returns, recorded through an instance attribute,
    9.5 rule 3), and the two cold stuck-rod maps (k-inf cold minus W_cold, except the stuck cell;
    the two bladed cells with the highest sum of k-inf cold times ``importance``; nodes of unbladed
    cells are never rodded, from 2.0.0-dev.2, SPEC-COMP-M4.13-CELLS 4).

    Args:
        m: a ``ToyBWR``. pat: (n_pos,) candidate ids.

    Returns:
        dict {"hot_aro": (n,), "hot_rod": (n,), "cold": [(n,), (n,)]}.
    """
    t, E0 = m.cand_type[pat], m.cand_E0[pat]
    aro = m.kinf_hot(t, E0)
    seen = []
    search = type(m).critical_search

    def recording_search(kin, *a, **kw):
        """Pass the call through and keep its input map and insertion fractions."""
        out = search(m, kin, *a, **kw)
        seen.append((np.array(kin[0]), np.array(out[3][0])))
        return out

    m.critical_search = recording_search
    try:
        res = m.evaluate_patterns(pat[None])
    finally:
        del m.critical_search
    assert np.array_equal(seen[0][0], aro), "the first critical search did not start from the BOC map"
    rod = seen[0][0] - m.ctl["rod_worth_hot_dk_inf"] * seen[0][1]
    kc = m.kinf_cold(t, E0)
    # The cell map and the blade set come from the model (``cell``, ``cell_bladed``), so the test
    # carries no copy of the cell rule (SPEC-COMP-M4.13-CELLS 7): only bladed nodes are rodded cold,
    # and only a bladed cell can be stuck. A model without ``cell_bladed`` (before 2.0.0-dev.2) has a
    # blade on every cell.
    bladed = getattr(m, "cell_bladed", np.ones(m.n_cells, bool))
    node_bladed = bladed[m.cell]
    score = (kc * m.importance) @ m.cell_onehot
    score[~bladed] = -np.inf
    cold = []
    for cell in np.argsort(-score, kind="stable")[:2]:
        cmap = kc - m.lim["rod_worth_dk_inf"] * node_bladed
        cmap[m.cell == cell] = kc[m.cell == cell]
        cold.append(cmap)
    return {"hot_aro": aro, "hot_rod": rod, "cold": cold, "k_stuck": float(res["k_stuck"][0])}


def _cold_maps_are_v0(m):
    """True while the stored cold DRs (``v0_dr_cold_maps``, the cold column of ``v0_dr``) apply: the
    model has v0's control cells, a blade on every 2 x 2 block (no ``cell_bladed``). From
    ``2.0.0-dev.2`` the corrected cells change every cold stuck-rod map (SPEC-COMP-M4.13-CELLS 4 and 7),
    and the cold maps are checked against the model's own ``k_stuck`` instead."""
    return not hasattr(m, "cell_bladed")


#: Labels of the fast V-13 loadings in the stored set (SPEC-COMP-M4.2-VERIF 5): the first loading of
#: each DR search. On the 764 core ``search:hot_rod[0]`` is set index 330, the known exception.
V13_LABELS = ("search:hot_aro[0]", "search:hot_rod[0]", "search:cold[0]")


def _hot_worth_is_v0():
    """True while the stored hot rodded DRs apply: the model is v0 or MAJOR version 1. From
    ``2.0.0-dev.1`` the hot worth changes the hot rodded maps (SPEC-COMP-M4.2-VERIF 5, assertion 4)."""
    v = getattr(toybwr, "MODEL_VERSION", None)
    return v is None or v.split(".")[0] == "1"


#: The fast V-13 set: set indexes of the stored adversarial set per MAJOR model version (keyed as
#: ``V13_MAP_RECORD``) and core, as CALC-006 picks and records it on that version (F-0306, the Team
#: Lead's D-0024 ruling; SPEC-TECH-001 v7.9 6.6.1 "The fast V-13 set"; SPEC-COMP-M4.2-VERIF v1.3 5). The
#: rule: the first loading of each search (``V13_LABELS``), the core's reference loading (set index
#: 300), the top-DR loading of each solve type on that version where it differs (state-0 maps: hot
#: all-rods-out, hot rodded, cold the larger of the two stuck-rod maps), and on 2.x every map of
#: ``V13_MAP_RECORD``. CALC-006 checks its own pick against this list (same literal in its "Per-map
#: record" cell, ``FAST_SET``) and fails if they differ.
#: - MAJOR 1 (v0 and 1.x): the top-DR loadings are the column maxima of the stored ``v0_dr``:
#:   560 cold set 316 (``search:hot_aro[6]``), 764 cold set 313 (``search:hot_aro[3]``).
#: - MAJOR 2 (from ``2.0.0-dev.2``, and ``2.0.0``, which carries its numbers): picked with the
#:   corrected control cells (NOTE-T-M4.13-4; CALC-006 v5 on the tag records it): hot rodded top 334
#:   (240) and 331 (560, 764), cold top 311 (240, 764; 560's is 350, already in); plus the five 764
#:   maps. ``2.0.0-dev.1``'s lists (CALC-006 v4.4) are history.
#: The suite does not rank the 370 loadings at run time (v7.8 did, by a batch state-0 search: about
#: 16 s of the file's 45 s budget). A version with no list fails ``_v13_picks`` with a message that
#: names CALC-006; there is no run-time fallback.
V13_FAST_SET = {
    1: {"c240": [310, 330, 350, 300],
        "c560": [310, 330, 350, 300, 316],
        "c764": [310, 330, 350, 300, 313]},
    2: {"c240": [310, 330, 350, 300, 334, 311],
        "c560": [310, 330, 350, 300, 331],
        "c764": [310, 330, 350, 300, 331, 311, 332, 333, 340]},
}
#: Set index of each core's reference loading in the stored set (label ``reference``).
V13_REFERENCE_INDEX = 300


def _v13_picks(core, m=None):
    """Set indexes of the fast V-13 loadings of one core for the running MAJOR version, read from
    ``V13_FAST_SET`` (F-0306; SPEC-TECH-001 v7.9 6.6.1; SPEC-COMP-M4.2-VERIF v1.3 5).

    Args:
        core: core label. m: unused (kept so callers need not change).

    Returns:
        list of set indexes, the reference loading included.

    Raises:
        LookupError: no list is stored for the running version (CALC-006 must pick and record it).
    """
    rec = V13_FAST_SET.get(_major())
    if rec is None:
        # User terms (F-0351). For developers: CALC-006 picks the set (FAST_SET there, V13_FAST_SET
        # here; SPEC-TECH-001 6.6.1, F-0306)
        raise LookupError(f"no stored fast set of check loadings for model version "
                          f"{getattr(toybwr, 'MODEL_VERSION', None)} (major version {_major()}); the "
                          f"developers record one set for each major version, and this one has none")
    return list(rec[core])


@pytest.mark.parametrize("core, name, size", CORES)
def test_v13_fast_set_record(models, core, name, size):
    """F-0306 regression test (SPEC-TECH-001 v7.9 6.6.1; SPEC-COMP-M4.2-VERIF v1.3 5): the stored fast
    V-13 set of the running version has the form of the rule, without ranking anything at run time.

    - It holds the ``V13_LABELS`` loadings, the reference loading and every ``V13_MAP_RECORD`` map of
      this core, with no repeats.
    - The hot all-rods-out maps are not changed by the hot worth or the control cells, so on every
      MAJOR version the list holds the column maximum of the stored ``v0_dr`` for that type; on MAJOR 1
      also for hot rodded (the stored DRs are the version's own; VERIF 5 assertion 4); and for cold
      while the model has v0's control cells (``_cold_maps_are_v0``; the corrected cells of
      2.0.0-dev.2 change every cold map, SPEC-COMP-M4.13-CELLS 7).
    That a 2.x hot rodded pick is the top-DR loading of all 370 on the version is CALC-006's check."""
    picks = _v13_picks(core)
    assert len(picks) == len(set(picks)), (core, picks)
    with np.load(ADVERSARIAL) as z:
        labels = [str(x) for x in z[f"{core}/label"]]
        v0_dr = z[f"{core}/v0_dr"]
    assert labels[V13_REFERENCE_INDEX] == "reference"
    need = [labels.index(lab) for lab in V13_LABELS] + [V13_REFERENCE_INDEX] + _recorded_maps(core)
    cols = [0] + ([1] if _hot_worth_is_v0() else []) + ([2] if _cold_maps_are_v0(models[core]) else [])
    need += [int(np.argmax(v0_dr[:, col])) for col in cols]
    assert set(need) <= set(picks), (core, sorted(set(need) - set(picks)))


def test_v13_map_record_rule():
    """SPEC-TECH-001 v7.15 6.4 V-13 and 6.6.1 (decision #17 option (0), final; regression test of
    the per-map form that replaced the warm bound by major version of ``c0402b6``):
    - 1.x lists only the known exception (764, set 330) at 1.008e-4 flat and 1.0296e-4 warm;
    - 2.x lists exactly the five 764 maps 330 to 333 and 340 (decisions #18 and #20;
      SPEC-COMP-M4.13-CELLS 8; sets 334, 335 and 339 are back at 1e-4);
    - a bound is the recorded value plus half a unit of its last digit, never below 1e-4;
    - every other map, on every core, keeps 1e-4, for both start types (not 1.008e-4)."""
    assert set(V13_MAP_RECORD[1]) == {("c764", 330)}
    assert set(V13_MAP_RECORD[2]) == {("c764", i) for i in (330, 331, 332, 333, 340)}
    rec = V13_MAP_RECORD[_major()] if _major() in V13_MAP_RECORD else {}
    for (core, i), r in rec.items():
        for start in ("flat", "warm"):
            b = _v13_bound(core, i, start)
            assert b == max(V13_DPHI, _half_unit_up(r[start])), (core, i, start)
    for core in ("c240", "c560", "c764"):
        for i in (0, 329, 334, 335, 336, 339, 341, 369):
            assert _v13_bound(core, i, "flat") == _v13_bound(core, i, "warm") == V13_DPHI, (core, i)
    assert _half_unit_up(1.008e-4) == 1.0085e-4 and _half_unit_up(2.2234e-4) == 2.22345e-4


@pytest.mark.parametrize("core, name, size", CORES)
def test_v13a_fast_subset_of_adversarial_set(models, core, name, size):
    """V-13 (a), fast subset (6.4, 6.6; TP-36; SPEC-COMP-M4.2-VERIF 5): on each core, the loadings
    ``search:hot_aro[0]``, ``search:hot_rod[0]`` and ``search:cold[0]`` of the stored adversarial set,
    plus the loading with the largest DR of each solve type on the version under test where those
    miss it, and the reference loading (``_v13_picks``; F-0304 (c); read from ``V13_FAST_SET``, F-0306).

    For each loading's state-0 maps (hot ARO, hot rodded, both cold stuck-rod maps):
    - the DR computed here equals the stored ``v0_dr`` / ``v0_dr_cold_maps`` (1e-12), so the maps are
      the code's own (hot rodded only at v0 and 1.x: the hot worth changes those maps at 2.0.0-dev.1;
      cold only before 2.0.0-dev.2: the corrected cells change those maps, and from then the larger
      seam k-eff of the two rebuilt cold maps must equal the evaluation's ``k_stuck`` within 1e-12);
    - the public ``power_iteration`` with beta_hot or beta_cold, tol 1e-6, against plain tol 1e-12
      with a cap of 1,000,000 iterations: |dk| <= 1e-6, max |dphi| <= 1e-4, and fewer than 5000
      iterations; a plain reference at its cap makes the check invalid (a failure here);
    - the maps of ``V13_MAP_RECORD`` (hot rodded) may exceed 1e-4 but not their own flat bound
      (``_v13_bound``): on 1.x the known exception of decision #14 (764 core, set index 330, 1.008e-4);
      on 2.x the five 764 maps of SPEC-COMP-M4.13-CELLS 8 (decision #17's rule under decisions #18
      and #20).
    Every case's DR against beta is printed."""
    m = models[core]
    with np.load(ADVERSARIAL) as z:
        pats, v0_dr, v0_cold = z[f"{core}/patterns"], z[f"{core}/v0_dr"], z[f"{core}/v0_dr_cold_maps"]
    picks = _v13_picks(core, m)
    failures = []
    for i in picks:
        maps = _state0_maps(m, pats[i])
        cases = [("hot_aro", maps["hot_aro"], v0_dr[i, 0]), ("hot_rod", maps["hot_rod"], v0_dr[i, 1]),
                 ("cold", maps["cold"][0], v0_cold[i, 0]), ("cold", maps["cold"][1], v0_cold[i, 1])]
        if not _cold_maps_are_v0(m):
            # the two cold maps rebuilt here are the model's own: their larger seam k-eff is the
            # evaluation's k_stuck (SPEC-COMP-M4.13-CELLS 7; the cell map comes from the model)
            ks = max(float(m._solve("cold", c[None])[0][0]) for c in maps["cold"])
            assert abs(ks - maps["k_stuck"]) <= 1e-12, (core, i, "cold", ks, maps["k_stuck"])
        for typ, kin, dr_stored in cases:
            Ainv, beta = (m.Ainv_cold, m.beta_cold) if typ == "cold" else (m.Ainv_hot, m.beta_hot)
            dr = _dominance_ratio(Ainv, kin)
            if (typ == "hot_aro" or (typ == "hot_rod" and _hot_worth_is_v0())
                    or (typ == "cold" and _cold_maps_are_v0(m))):
                assert abs(dr - dr_stored) <= 1e-12, (core, i, typ, dr, dr_stored)
            kc, pc, it = _solve_counted(Ainv, kin, tol=GA_TOL, max_iter=GA_CAP, beta=beta)
            kp, pp, it_ref = _solve_counted(Ainv, kin, tol=1e-12, max_iter=REF_CAP)
            assert it_ref < REF_CAP, f"V-13 invalid: plain reference at its cap ({core}, {i}, {typ})"
            dk, dphi = abs(kc - kp), np.abs(pc - pp).max()
            print(f"V-13(a) {core} set index {i} {typ}: DR {dr:.5f} vs beta {beta:.4f}; {it} iterations "
                  f"(reference {it_ref}); |dk| {dk:.2e}; |dphi| {dphi:.3e}")
            limit = _v13_bound(core, i, "flat") if typ == "hot_rod" else V13_DPHI
            if dk > V13_DK or dphi > limit or it >= GA_CAP:
                failures.append((i, typ, dr, beta, it, dk, dphi))
    assert not failures, f"V-13 (a) failures on {core} (6.6: a finding with owner customer): {failures}"


SEAM_SKIP = "the solver seam ToyBWR._solve arrives at M4.4 (SPEC-TECH-001 2.4; SPEC-COMP-M4.4-STAMP 8, commit 2)"


def _seam_inputs(m, size):
    """Hot and cold k-inf maps (76, n_pos) of the reference loading plus 75 random loadings
    (``default_rng(7500 + size)``) at BOC, and a warm start for each: the flux of the other state's
    plain solve (a realistic, non-flat start)."""
    keys = np.random.default_rng(7500 + size).random((75, m.n_cand))
    pat = np.vstack([m.reference_pattern[None], m.decode(keys)])
    t, E0 = m.cand_type[pat], m.cand_E0[pat]
    hot, cold = m.kinf_hot(t, E0), m.kinf_cold(t, E0)
    _, warm_hot = toybwr.power_iteration(m.Ainv_cold, cold, tol=1e-6, beta=m.beta_cold)
    _, warm_cold = toybwr.power_iteration(m.Ainv_hot, hot, tol=1e-6, beta=m.beta_hot)
    return {"hot": (hot, warm_hot), "cold": (cold, warm_cold)}


@pytest.mark.parametrize("core, name, size", CORES)
def test_seam_identity(models, core, name, size):
    """SPEC-TECH-001 2.4, SPEC-COMP-M4.4-STAMP 4.1, 4.2 and 9 item 3: with method ``"cheb-v0"``,
    ``m._solve(which, kin, phi0)`` equals ``power_iteration(Ainv, kin, phi0=phi0, tol=1e-6, beta=beta)``
    of the matching state under ``np.array_equal``, for the reference loading and 75 random loadings,
    hot and cold, flat and warm started. Also: the default method is ``"cheb-v0"``, and an unknown
    method raises ``ValueError`` naming the known ones."""
    m = models[core]
    if not hasattr(type(m), "_solve"):
        pytest.skip(SEAM_SKIP)
    assert m._solver == "cheb-v0"
    for which, (kin, warm) in _seam_inputs(m, size).items():
        Ainv, beta = (m.Ainv_hot, m.beta_hot) if which == "hot" else (m.Ainv_cold, m.beta_cold)
        for phi0 in (None, warm):
            k1, f1 = m._solve(which, kin, phi0)
            k2, f2 = toybwr.power_iteration(Ainv, kin, phi0=phi0, tol=1e-6, beta=beta)
            assert np.array_equal(k1, k2) and np.array_equal(f1, f2), (core, which, phi0 is None)
            assert k1.shape == (len(kin),) and f1.shape == kin.shape
    m2 = toybwr.ToyBWR(os.path.join(os.path.dirname(toybwr.DATA_PATH), name))
    m2._solver = "no-such-method"
    with pytest.raises(ValueError) as e:
        m2._solve("hot", m2.kinf_hot(m2.cand_type[m2.reference_pattern], m2.cand_E0[m2.reference_pattern])[None])
    assert "cheb-v0" in str(e.value)


def test_seam_carries_every_call_site(monkeypatch):
    """SPEC-COMP-M4.4-STAMP 4.3, 4.5, build note K5 1: one evaluation of one loading goes through the
    seam only. A recorder on the instance's ``_solve`` sees the four GA-path call sites (``haling_shape``,
    ``state_solve``, ``critical_search`` with ``rows=``, and the cold stuck-rod solve in ``_cycle``);
    every seam call reaches the ``_SOLVERS`` entry the instance names (looked up at each call), and no
    call of the public ``power_iteration`` or the unchecked ``_power_iteration`` happens during
    ``evaluate_patterns`` (``solve_core`` and the importance solve are not on that path). The numbers
    are unchanged by the recording."""
    import sys
    m = toybwr.ToyBWR()
    if not hasattr(type(m), "_solve") or not hasattr(toybwr.model, "_SOLVERS"):
        pytest.skip(SEAM_SKIP)
    seen, real = [], m._solve

    def recorder(which, kin, phi0=None, tol=1e-6, **kw):
        """Record the caller, the state and the use of ``rows=``, and pass the call on."""
        seen.append((sys._getframe(1).f_code.co_name, which, "rows" in kw and kw["rows"] is not None))
        return real(which, kin, phi0, tol, **kw)

    entry = []
    base = toybwr.model._SOLVERS[m._solver]

    def counted(*a, **k):
        """Count a call of the table entry and pass it on."""
        entry.append(1)
        return base(*a, **k)

    direct = []

    def counting(f):
        """Count a direct call of a solver function and pass it on."""
        def g(*a, **k):
            direct.append(f.__name__)
            return f(*a, **k)
        return g

    monkeypatch.setitem(toybwr.model._SOLVERS, "test-count", counted)
    m._solver = "test-count"
    m._solve = recorder
    monkeypatch.setattr(toybwr.model, "power_iteration", counting(toybwr.model.power_iteration))
    monkeypatch.setattr(toybwr.model, "_power_iteration", counting(toybwr.model._power_iteration))
    r = m.evaluate_patterns(m.reference_pattern[None])
    monkeypatch.undo()
    sites = {c for c, _, _ in seen}
    assert {"haling_shape", "state_solve", "critical_search", "_cycle"} <= sites, sites
    assert {w for c, w, _ in seen if c == "_cycle"} == {"cold"}
    assert {c for c, _, rows in seen if rows} == {"critical_search"}
    assert len(entry) == len(seen) and direct == [], (len(entry), len(seen), direct)
    r0 = toybwr.ToyBWR().evaluate_patterns(m.reference_pattern[None])
    assert r.keys() == r0.keys()
    for k in r:
        if k != "model_version":
            assert np.asarray(r[k]).tobytes() == np.asarray(r0[k]).tobytes(), k


#: The 1.x known exception's warm-start bound, by the name SPEC-COMP-M4.2-VERIF 5 uses (F-0287 option
#: 1, final; decision #17 keeps it for 1.x, SPEC-TECH-001 v7.15 6.6.1 rule 6): 1.0296e-4 plus half a
#: unit. ``_v13_bound`` applies it.
V13B_KNOWN_WARM_BOUND = _half_unit_up(V13_MAP_RECORD[1][("c764", 330)]["warm"])


def _exact(Ainv, kin):
    """Exact k-eff and flux (mean 1) of one map from ``numpy.linalg.eigh`` of K^1/2 A^-1 K^1/2, and the
    DR (SPEC-COMP-M4.2-VERIF 5, "Oracle")."""
    sq = np.sqrt(kin)
    w, v = np.linalg.eigh(sq[:, None] * Ainv * sq[None, :])
    phi = np.abs(v[:, -1] / sq)
    return w[-1], phi / phi.mean(), w[-2] / w[-1]


@pytest.mark.parametrize("core, name, size", CORES)
def test_v13b_seam_fast_subset(models, core, name, size):
    """V-13 (b) (6.4, 10.1; SPEC-COMP-M4.2-VERIF 5): the seam ``ToyBWR._solve`` on the fast V-13
    loadings of each core (``_v13_picks``) and the core's reference loading, each evaluated alone with a
    recorder on the instance's ``_solve`` (SPEC-COMP-M4.4-STAMP 4.5).

    - (b) warm: the recorded GA-path calls, with their warm starts: every call made during the state-0
      critical search and the state-0 cold stuck-rod solves of the adversarial loadings, and every call
      of the reference loading.
    - (b) flat: the state-0 maps again through ``m._solve(which, kin)``; on ``cheb-v0`` they equal
      ``power_iteration`` with beta and tol 1e-6 bit for bit.
    - Oracle: the exact solution from ``numpy.linalg.eigh``. Every solve: |dk| <= 1e-6 and max |dphi|
      <= 1e-4, except, under ``cheb-v0``, the state-0 hot rodded solves of the maps in
      ``V13_MAP_RECORD``, judged against their own bound for the start type (``_v13_bound``): on 1.x
      the 764 known exception (set 330), 1.008e-4 flat (decision #14) and 1.0296e-4 warm (F-0287
      option 1); on 2.x the five 764 maps of SPEC-COMP-M4.13-CELLS 8 (sets 330 to 333 and 340),
      flat and warm (decision #17's rule under decisions #18 and #20). Both are final under decision #17. A new method gets
      no exception.
    - ``n_solve_unconverged`` of each evaluation is 0; the DRs equal the stored ``v0_dr`` (hot rodded
      only at v0 and 1.x).
    """
    m = models[core]
    if not hasattr(type(m), "_solve"):
        # User terms (F-0351); the seam is the M4.4 one (SPEC-TECH-001 2.4; SPEC-COMP-M4.2-VERIF 5)
        pytest.skip("needs the solver interface ToyBWR._solve, which this model version does not have")
    with np.load(ADVERSARIAL) as z:
        pats, v0_dr = z[f"{core}/patterns"], z[f"{core}/v0_dr"]
    old_style = m._solver == "cheb-v0"
    failures = []

    def judge(tag, which, kin, k, phi, exception=None):
        """Compare one solved row with the exact solution and record a failure.

        ``exception`` is None (the 1e-4 rule) or ``(set index, start)`` with start "flat" or "warm":
        the map's own bound (``_v13_bound``); it applies only under ``cheb-v0``."""
        Ainv = m.Ainv_cold if which == "cold" else m.Ainv_hot
        ke, pe, _ = _exact(Ainv, kin)
        dk, dphi = abs(float(k) - ke), float(np.abs(phi - pe).max())
        limit = V13_DPHI
        if exception and old_style:
            limit = _v13_bound(core, *exception)
        if dk > V13_DK or dphi > limit:
            failures.append((tag, which, dk, dphi))
        return dk, dphi

    # The reference loading (in the stored set) is judged as ``None``: every state, as before F-0306.
    for i in [j for j in _v13_picks(core, m) if j != V13_REFERENCE_INDEX] + [None]:
        pat = m.reference_pattern if i is None else pats[i]
        recorded = i is not None and i in _recorded_maps(core)
        calls, in_search = [], [0]
        real_solve, real_search = m._solve, type(m).critical_search

        def recorder(which, kin, phi0=None, tol=1e-6, **kw):
            """Pass the call through; keep inputs, outputs and whether the first search was running."""
            k, phi = real_solve(which, kin, phi0, tol, **kw)
            calls.append((which, np.array(kin), np.array(k), np.array(phi), in_search[0] == 1, phi0 is not None))
            return k, phi

        def search(kin, *a, **kw):
            """Mark the calls made during the first critical search (state 0)."""
            in_search[0] += 1
            try:
                return real_search(m, kin, *a, **kw)
            finally:
                if in_search[0] == 1:
                    in_search[0] = 2

        m._solve, m.critical_search = recorder, search
        try:
            r = m.evaluate_patterns(pat[None])
        finally:
            del m._solve, m.critical_search
        assert np.all(np.asarray(r["n_solve_unconverged"]) == 0), (core, i)
        maps = _state0_maps(m, pat)
        cold0 = maps["cold"]
        for n_call, (which, kin, k, phi, state0_search, warm) in enumerate(calls):
            for row in range(len(kin)):
                is_cold0 = which == "cold" and any(np.array_equal(kin[row], c) for c in cold0)
                if i is None or state0_search or is_cold0:
                    # The rod search's solves of a recorded map: its own bound for the start type
                    # (6.6.1 rule 1); its all-rods-out rows keep 1e-4.
                    rodded = state0_search and which == "hot" and not np.array_equal(kin[row], maps["hot_aro"])
                    judge(f"{'warm' if warm else 'flat'} {core} {i} call {n_call}", which, kin[row], k[row],
                          phi[row], exception=(i, "warm" if warm else "flat") if recorded and rodded else None)
        flat = [("hot_aro", "hot", maps["hot_aro"]), ("hot_rod", "hot", maps["hot_rod"]),
                ("cold", "cold", cold0[0]), ("cold", "cold", cold0[1])]
        for typ, which, kin in flat:
            k, phi = m._solve(which, kin[None])
            if old_style:
                Ainv, beta = (m.Ainv_cold, m.beta_cold) if which == "cold" else (m.Ainv_hot, m.beta_hot)
                k2, phi2 = toybwr.power_iteration(Ainv, kin[None], tol=1e-6, beta=beta)
                assert np.array_equal(k, k2) and np.array_equal(phi, phi2), (core, i, typ)
            dk, dphi = judge(f"flat {core} {i} {typ}", which, kin, k[0], phi[0], exception=(i, "flat") if recorded and typ == "hot_rod" else None)
            _, _, dr = _exact(m.Ainv_cold if which == "cold" else m.Ainv_hot, kin)
            if i is not None and typ != "cold" and (typ == "hot_aro" or _hot_worth_is_v0()):
                assert abs(dr - v0_dr[i, 0 if typ == "hot_aro" else 1]) <= 1e-12, (core, i, typ, dr)
            print(f"V-13(b) flat {core} {i} {typ}: DR {dr:.5f}; |dk| {dk:.2e}; |dphi| {dphi:.3e}")
    assert not failures, f"V-13 (b) failures on {core} (6.6: a finding with owner customer): {failures}"


# --------------------------------------------------------------- V-14 (a)

@pytest.mark.parametrize("core, name, size", CORES)
def test_v14a_solve_core_batch_equals_single(models, core, name, size):
    """V-14 (a): ``solve_core`` on a 3D batch of 20 random k-inf maps (uniform in [0.95, 1.20],
    ``default_rng(6100 + core size)`` as CALC-006) against one 2D map at a time:
    |dk| <= 1e-9 and max |dphi| <= 1e-7 (6.4)."""
    m = models[core]
    maps = np.full((20,) + m.mask.shape, np.nan)
    maps[:, m.mask] = np.random.default_rng(6100 + size).uniform(0.95, 1.20, (20, m.n_pos))
    k3, f3, _ = toybwr.solve_core(maps, m.hot)
    for j in range(20):
        k2, f2, _ = toybwr.solve_core(maps[j], m.hot)
        assert abs(k3[j] - k2) <= 1e-9, (core, j)
        assert np.nanmax(np.abs(f3[j] - f2)) <= 1e-7, (core, j)
