"""Physics checks of the diffusion solve, fast subset (B-8.0 fast subset; SPEC-TECH-001 6.1, 10.1; TP-36).

Scope and limits
    SPEC-TECH-001 6.4 (the V-01 to V-15 checks and their tolerances) and CALC-001 (the expected
    values) were not in the Test Engineer's inputs for M4.10 (finding F-0275). So these tests use
    reference values that need no outside source: closed-form results of the one-group equations the
    public docstrings state, and an independent dense eigen-solve (``numpy.linalg``, ``scipy.linalg``)
    of the same discrete problem. Each test names the property it checks. The m <= 4 mesh checks, V-11,
    the V-13 seam check and V-14 (a) against CALC-001 values are left for when 6.4 and CALC-001 are
    given (F-0275).

    The fast V-13 here uses a subset of the stored adversarial set (6.6): the loadings with the highest
    v0 dominance ratio must give finite, physical results.

Assumptions
    The public docstrings of ``kinf_two_mode``, ``_albedo_coeff``, ``build_operator``,
    ``dominance_estimate``, ``power_iteration`` and ``solve_core`` describe the equations (they are
    part of the frozen interface, section 3).
"""
import os

import numpy as np
import pytest
import scipy.linalg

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
    w, v = scipy.linalg.eig(K, A)            # K phi = k A phi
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
