"""Unit tests of the toy BWR model: the two-mode k-inf model, the nodal solver sanity cases,
the random-key decoding and the harness interface.  Run from the repository root:
    python -m pytest -q tests/test_bwr_toy.py
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from ssga import bwr_toy as b  # noqa: E402

PARAMS = dict(D=1.3, sigma_a=0.013, h=15.24, albedo=0.85, symmetry="quarter")


def test_kinf_two_mode_poisoned_piecewise_linear_with_peak_at_break():
    """Poisoned fuel: two linear segments, rising then falling, peak exactly at E_bo."""
    E = np.linspace(0, 40, 401)
    k = b.kinf_two_mode(E, 1.06, 11.0, 1.20, 0.0085)
    assert np.isclose(k[0], 1.06)
    assert np.isclose(k.max(), 1.20) and np.isclose(E[np.argmax(k)], 11.0)
    d = np.diff(k) / np.diff(E)
    early, late = d[E[1:] <= 11.0], d[E[:-1] >= 11.0]
    assert np.allclose(early, (1.20 - 1.06) / 11.0) and np.allclose(late, -0.0085)


def test_kinf_two_mode_unpoisoned_single_line():
    """Unpoisoned fuel (E_bo = 0): one linear decline from k0."""
    E = np.linspace(0, 40, 41)
    k = b.kinf_two_mode(E, 1.15, 0.0, 1.15, 0.0095)
    assert np.allclose(k, 1.15 - 0.0095 * E)


def test_uniform_reflective_gives_keff_equal_kinf_and_flat_flux():
    """All-reflective boundaries and uniform k-inf: k-eff = k-inf within 1e-6, flat flux."""
    m = b.model()
    for sym in ("quarter", "none"):
        p = dict(PARAMS, albedo=1.0, symmetry=sym)
        for kinf in (0.95, 1.0, 1.12):
            K = np.where(m.mask, kinf, np.nan)
            keff, flux, power = b.solve_core(K, p)
            assert abs(keff - kinf) < 1e-6
            assert np.nanmax(np.abs(flux - 1.0)) < 1e-6


def test_albedo_and_vacuum_boundary_lower_keff_and_peak_flux_at_centre():
    """Vacuum or albedo outer boundary: k-eff < k-inf and flux falls from centre to edge."""
    m = b.model()
    for albedo in (0.0, 0.5, 0.85):
        K = np.where(m.mask, 1.10, np.nan)
        keff, flux, _ = b.solve_core(K, dict(PARAMS, albedo=albedo))
        assert keff < 1.10
        assert np.nanargmax(flux) == 0  # node (0, 0) touches the core centre
        assert flux[0, 0] > flux[0, 6] and flux[0, 0] > flux[4, 4]
    # a full square with vacuum on all four sides peaks in the middle
    K = np.full((9, 9), 1.10)
    keff, flux, _ = b.solve_core(K, dict(PARAMS, albedo=0.0, symmetry="none"))
    assert keff < 1.10 and np.unravel_index(np.argmax(flux), flux.shape) == (4, 4)


def test_solver_batched_matches_single():
    """A 3D stack of maps gives the same answers as solving each map alone."""
    m = b.model()
    rng = np.random.default_rng(1)
    Ks = np.where(m.mask[None], 0.95 + 0.25 * rng.random((3,) + m.mask.shape), np.nan)
    kb, fb, _ = b.solve_core(Ks, PARAMS)
    for i in range(3):
        k1, f1, _ = b.solve_core(Ks[i], PARAMS)
        assert abs(k1 - kb[i]) < 1e-9 and np.nanmax(np.abs(f1 - fb[i])) < 1e-7


def test_chebyshev_matches_plain_power_iteration():
    """The accelerated solver used in the GA agrees with the plain power method."""
    m = b.model()
    rng = np.random.default_rng(2)
    pat = m.decode(rng.random((50, m.n_cand)))
    kin = m.kinf_hot(m.cand_type[pat], m.cand_E0[pat])
    k0, p0 = b.power_iteration(m.Ainv_hot, kin, tol=1e-12, max_iter=50000)
    k1, p1 = b.power_iteration(m.Ainv_hot, kin, tol=1e-6, beta=m.beta_hot)
    assert np.abs(k0 - k1).max() < 1e-6 and np.abs(p0 - p1).max() < 1e-4


def test_decode_encode_roundtrip_and_valid_patterns():
    """Decoded patterns load distinct candidates; encode() inverts decode()."""
    m = b.model()
    X = np.random.default_rng(3).random((20, m.n_cand))
    pat = m.decode(X)
    assert pat.shape == (20, m.n_pos)
    assert all(len(set(p)) == m.n_pos for p in pat)
    for p in pat[:5]:
        assert np.array_equal(m.decode(m.encode(p)[None])[0], p)


def test_problem_interface():
    """Each instance returns finite (c, s, cv) with c >= 0 and cv >= 0 for a population."""
    for name, prob in b.BWR_PROBLEMS.items():
        X = prob.lower + np.random.default_rng(4).random((30, prob.n)) * (prob.upper - prob.lower)
        c, s, cv = prob.evaluate(X)
        assert c.shape == s.shape == cv.shape == (30,)
        assert np.all(np.isfinite(c)) and np.all(np.isfinite(s)) and np.all(c >= 0) and np.all(cv >= 0)


def _mirror_index(m):
    """Index of each node's mirror image across the core diagonal."""
    pos = {tuple(p): k for k, p in enumerate(m.nodes)}
    return np.array([pos[(j, i)] for i, j in m.nodes])


def test_rod_fraction_sequence_and_octant_symmetry():
    """Sequence mode: x = 2.4 fully rods the first two rod groups and 40 % of the third, and every
    rod group (a cell and its mirror across the diagonal) gives an octant-symmetric rod pattern."""
    m = b.ToyBWR()
    m.ctl["mode"] = "sequence"
    rank = np.arange(m.n_groups, dtype=float)[None]
    f = m.rod_fraction(np.array([2.4]), rank)[0]
    gf = np.array([f[m.cell_group[m.cell] == g][0] for g in range(m.n_groups)])
    assert np.allclose(gf[:3], [1.0, 1.0, 0.4]) and np.allclose(gf[3:], 0.0)
    assert np.allclose(f, f[_mirror_index(m)])
    assert m.n_groups < m.n_cells


def test_critical_search_holds_keff_and_matches_solve_core():
    """At BOC the rodded hot k-eff is within the search tolerance of k_crit, and solve_core on the
    rodded k-inf map gives the same k-eff and power."""
    m = b.model()
    pat = m.decode(np.random.default_rng(5).random((40, m.n_cand)))
    kin = m.kinf_hot(m.cand_type[pat], m.cand_E0[pat])
    k_aro, phi = b.power_iteration(m.Ainv_hot, kin, tol=1e-9, max_iter=50000)
    x, k_rod, phi_r, f = m.critical_search(kin, phi, k_aro, np.full(len(pat), m.ctl["x_guess"]))
    need = k_aro > m.ctl["k_crit"] + m.ctl["search_tol_dk"]
    assert need.any()
    assert np.all(np.abs(k_rod[need] - m.ctl["k_crit"]) <= 2 * m.ctl["search_tol_dk"])
    assert np.all(x[~need] == 0)
    for i in np.flatnonzero(need)[:5]:
        K = np.full(m.mask.shape, np.nan)
        K[tuple(m.nodes.T)] = kin[i] - m.ctl["rod_worth_hot_dk_inf"] * f[i]
        k1, _, p1 = b.solve_core(K, m.hot)
        pw = phi_r[i] * K[tuple(m.nodes.T)]
        pw /= pw.mean()
        assert abs(k1 - k_rod[i]) < 1e-5 and np.abs(p1[tuple(m.nodes.T)] - pw).max() < 1e-3


def test_rods_off_gives_all_rods_out_shapes():
    """With control disabled, the shapes used for the limits are the all-rods-out shapes."""
    m = b.ToyBWR()
    m.ctl["enabled"] = False
    pat = m.decode(np.random.default_rng(6).random((10, m.n_cand)))
    r = m.evaluate_patterns(pat)
    assert np.allclose(r["rpf_states"][:, 0], r["rpf_boc"]) and np.all(r["rod_x"] == 0)


def test_core_size_variants_load_and_evaluate():
    """The 240-assembly base and the 560- and 764-assembly variants have the stated positions, an
    outline symmetric about the diagonal, and give finite results."""
    for size in (240, 560, 764):
        name = "bwr_toy_data.json" if size == 240 else f"bwr_toy_data_{size}.json"
        m = b.ToyBWR(os.path.join(os.path.dirname(b.DATA_PATH), name))
        assert 4 * m.n_pos == size
        assert np.array_equal(m.mask, m.mask.T)
        assert m.n_cand > m.n_pos
        r = m.evaluate_patterns(m.decode(np.random.default_rng(size).random((3, m.n_cand))))
        assert np.all(np.isfinite(r["L_efpd"])) and np.all(np.isfinite(r["cv"])) and np.all(r["cv"] >= 0)


def test_rod_order_follows_haling_target_by_default_and_power_or_kinf_on_request():
    """Rod groups are keyed by all-rods-out power over the Haling target (default), by all-rods-out
    power, or by hot k-inf; the group with the highest key gets the deepest (sequence: first) rods,
    and the rodded pattern is octant symmetric."""
    mir = None
    for rank_by, mode in (("haling", "ceiling"), ("haling", "sequence"), ("power", "sequence"), ("kinf", "sequence")):
        m = b.ToyBWR()
        mir = _mirror_index(m)
        m.ctl.update(rank_by=rank_by, mode=mode)
        pat = m.decode(np.random.default_rng(7).random((20, m.n_cand)))
        t, E = m.cand_type[pat], m.cand_E0[pat]
        kin = m.kinf_hot(t, E)
        k_aro, phi = b.power_iteration(m.Ainv_hot, kin, tol=1e-9, max_iter=50000)
        p_h = m.haling_shape(t, E)
        x, _, _, f = m.critical_search(kin, phi, k_aro, np.full(len(pat), m.ctl["x_guess"]), p_target=p_h)
        pw = phi * kin
        pw = pw / pw.mean(axis=1, keepdims=True)
        node = {"haling": pw, "power": pw, "kinf": kin}[rank_by]
        gm = lambda v: ((v @ m.cell_onehot) @ m.group_onehot) / (m.cell_size @ m.group_onehot)
        key = gm(node) / gm(p_h) if rank_by == "haling" else gm(node)
        assert np.allclose(f, f[:, mir])
        for i in np.flatnonzero(x > 0):
            gf = (f[i] @ m.cell_onehot @ m.group_onehot) / (m.cell_size @ m.group_onehot)
            assert gf[int(np.argmax(key[i]))] >= gf.max() - 1e-12


def test_haling_shape_is_self_consistent():
    """The Haling shape reproduces itself as the end-of-cycle all-rods-out shape when every node is
    depleted at that shape to the target exposure."""
    for name in ("bwr_toy_data.json", "bwr_toy_data_764.json"):
        m = b.ToyBWR(os.path.join(os.path.dirname(b.DATA_PATH), name))
        pat = m.decode(np.random.default_rng(3).random((10, m.n_cand)))
        t, E = m.cand_type[pat], m.cand_E0[pat]
        p = m.haling_shape(t, E)
        kin = m.kinf_hot(t, E + p * m.target_E)
        _, phi = b.power_iteration(m.Ainv_hot, kin, tol=1e-9, max_iter=50000)
        pn = phi * kin
        assert np.abs(pn / pn.mean(axis=1, keepdims=True) - p).max() < 0.01
        assert np.allclose(p.mean(axis=1), 1.0)


def test_reference_pattern_has_40_percent_reload_checkerboard_and_burned_periphery():
    """Each core's reference loading pattern loads 40 percent fresh fuel (all with gadolinium), places
    fresh and once-burned fuel in a checkerboard in the interior and twice-burned fuel on the outer
    boundary, and decodes back from reference_keys."""
    for name in ("bwr_toy_data.json", "bwr_toy_data_560.json", "bwr_toy_data_764.json"):
        m = b.ToyBWR(os.path.join(os.path.dirname(b.DATA_PATH), name))
        ref = m.reference_pattern
        batch = m.cand_batch[ref]
        assert np.array_equal(m.decode(m.reference_keys()[None])[0], ref)
        assert (batch == "fresh").sum() == round(0.4 * m.n_pos) == (batch == "once").sum()
        assert all(m.data["fuel_types"][t]["E_bo"] > 0 for t in m.types)
        pos = {tuple(p): k for k, p in enumerate(m.nodes)}
        for k, (i, j) in enumerate(m.nodes):
            if (i + 1, j) not in pos or (i, j + 1) not in pos:
                assert batch[k] == "twice"
        # interior neighbors: fresh never shares a face with fresh in the reference pattern
        for (i, j), k in pos.items():
            for q in ((i + 1, j), (i, j + 1)):
                if q in pos and batch[k] == "fresh":
                    assert batch[pos[q]] != "fresh"
