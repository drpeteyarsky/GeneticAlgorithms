"""Unit tests of the lean ``_solvers`` of D-0012 against the D-0009 module (F-0225). No timing.

What they check
    * Each fast path of ``chebyshev`` (batch-wide float64, per-row float64, batch-wide float32) is
      bit-identical to the D-0009 ``chebyshev`` and to the lean module's own ``_chebyshev_general``,
      with the same per-row iteration counts and cap flags, from flat and warm starts, on hot and
      cold operators of all three cores, for 1, 7 and 31 rows, and with low caps so that the cap
      branch runs.
    * The cases without a fast path (adaptive bound, float32 with per-row stopping) give the D-0009
      results bit for bit.
    * C1b's float32 steps stay float32 under numpy 2 promotion: every product with the float32
      matrix receives a float32 operand and gives a float32 result, and the float64 steps after the
      switch receive float64 operands.
    * ``_largest_ritz`` gives exactly what ``scipy.linalg.eigh_tridiagonal(select="i")`` gives, and
      the largest eigenvalue of ``numpy.linalg.eigh`` to round-off.
    * Lean ``lanczos`` (C4) takes the same number of products per row as D-0009's and agrees to
      round-off.

Usage
    PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 python3 -m pytest -q -p no:cacheprovider test_lean_solvers.py

Assumptions
    The exports ``c1`` (D-0009 module) and ``L1`` (lean module) and ``../adversarial/`` sit where
    D-0009 and D-0012 put them.
"""
import importlib.util
import os

import numpy as np
import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
SOLVER_DIR = os.path.dirname(HERE)
ADV = os.path.join(SOLVER_DIR, "..", "adversarial", "bwr_toy_adversarial_set.npz")
CORES = {240: "bwr_toy_data.json", 560: "bwr_toy_data_560.json", 764: "bwr_toy_data_764.json"}


def _load(name, path):
    """Import the module file ``path`` under ``name`` and return it."""
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


OLD = _load("solvers_d0009_t", os.path.join(SOLVER_DIR, "c1", "ssga", "_solvers.py"))
NEW = _load("solvers_lean_t", os.path.join(SOLVER_DIR, "L1", "ssga", "_solvers.py"))


def _operators():
    """Yield (label, Ainv, beta, kin, warm) for hot and cold operators of each core (31 loadings each).

    The loadings are every 12th of the adversarial set; cold k-inf has a seeded half of the nodes
    rodded, as ``smoke/d0009_checks.py selfcheck`` does.
    """
    adv = np.load(ADV)
    rng = np.random.default_rng(12012)
    for core, fname in CORES.items():
        yield from _core_ops(core, fname, adv, rng)


def _core_ops(core, fname, adv, rng):
    """Yield the hot and cold operator cases of one core (see ``_operators``)."""
    import sys
    sys.path.insert(0, os.path.join(SOLVER_DIR, "L1"))
    try:
        from ssga import bwr_toy as bt
    finally:
        sys.path.pop(0)
    m = bt.ToyBWR(os.path.join(SOLVER_DIR, "L1", "ssga", "data", fname))
    pat = adv[f"c{core}/patterns"][::12]
    kh = m.kinf_hot(m.cand_type[pat], m.cand_E0[pat])
    kc = m.kinf_cold(m.cand_type[pat], m.cand_E0[pat]) - m.lim["rod_worth_dk_inf"] * (rng.random(kh.shape) < 0.5)
    warm = 1.0 + 0.05 * rng.random(kh.shape)
    yield f"c{core}-hot", m.Ainv_hot, m.beta_hot, kh, warm
    yield f"c{core}-cold", m.Ainv_cold, m.beta_cold, kc, warm


OPS = list(_operators())
IDS = [o[0] for o in OPS]


def _same(a, b):
    """True when two (keff, phi, info) results are bit-identical, info keys included."""
    return (np.array_equal(a[0], b[0]) and np.array_equal(a[1], b[1]) and a[2].keys() == b[2].keys()
            and all(np.array_equal(a[2][k], b[2][k]) and a[2][k].dtype == b[2][k].dtype for k in a[2]))


@pytest.mark.parametrize("op", OPS, ids=IDS)
@pytest.mark.parametrize("mode", ["batch", "rowstop", "float32"])
def test_fast_paths_bit_identical(op, mode):
    """Fast path = D-0009 chebyshev = lean _chebyshev_general, flat and warm, several batch sizes and caps."""
    _, A, beta, kin, warm = op
    kw = dict(batch={}, rowstop=dict(rowstop=True), float32=dict(Ainv32=A.astype(np.float32)))[mode]
    for P in (1, 7, len(kin)):
        for phi0 in (None, warm[:P]):
            for cap in (5000, 13, 9):
                args = dict(phi0=phi0, tol=1e-6, beta=beta, max_iter=cap, **kw)
                a = OLD.chebyshev(A, kin[:P], **args)
                b = NEW.chebyshev(A, kin[:P], **args)
                c = NEW._chebyshev_general(A, kin[:P], **args)
                assert _same(a, b), (mode, P, phi0 is None, cap)
                assert _same(c, b), (mode, P, phi0 is None, cap)
                if cap == 9:
                    assert b[2]["capped"].any()          # the cap branch ran


@pytest.mark.parametrize("op", OPS[:2], ids=IDS[:2])
def test_general_cases_unchanged(op):
    """Adaptive and float32-per-row cases still give the D-0009 results bit for bit."""
    _, A, beta, kin, warm = op
    A32 = A.astype(np.float32)
    for kw in (dict(adaptive=True), dict(adaptive=True, rowstop=True), dict(Ainv32=A32, rowstop=True),
               dict(Ainv32=A32, adaptive=True)):
        assert _same(OLD.chebyshev(A, kin, phi0=warm, beta=beta, **kw), NEW.chebyshev(A, kin, phi0=warm, beta=beta, **kw))


def test_empty_batch():
    """A batch of 0 rows returns empty arrays through the general path."""
    _, A, beta, kin, _ = OPS[0]
    for kw in ({}, dict(rowstop=True), dict(Ainv32=A.astype(np.float32))):
        k, phi, info = NEW.chebyshev(A, kin[:0], beta=beta, **kw)
        assert k.shape == (0,) and phi.shape == (0, kin.shape[1]) and info["iterations"].shape == (0,)


class _Recorder(np.ndarray):
    """ndarray view that records the dtype of the left operand and of the result of ``x @ self``."""

    log = []

    def __rmatmul__(self, other):
        """Record dtypes, then compute the product with plain arrays."""
        out = np.asarray(other) @ np.asarray(self)
        _Recorder.log.append((np.asarray(other).dtype, out.dtype))
        return out


def test_float32_steps_stay_float32():
    """Under numpy 2 promotion the C1b fast path keeps every float32 step in float32 (as D-0009 does)."""
    _, A, beta, kin, warm = OPS[0]
    A32 = A.astype(np.float32)
    _Recorder.log = []
    NEW._cheb_batch32(A.view(_Recorder), A32.view(_Recorder), kin, warm / warm.sum(axis=1, keepdims=True),
                      1e-6, beta, 5000)
    f32 = [d for d in _Recorder.log if d[0] == np.float32]
    f64 = [d for d in _Recorder.log if d[0] == np.float64]
    assert f32 and f64 and len(f32) + len(f64) == len(_Recorder.log)
    assert all(r == np.float32 for _, r in f32) and all(r == np.float64 for _, r in f64)
    # float32 products come first, then only float64 ones (one switch, batch-wide)
    kinds = [d[0] for d in _Recorder.log]
    assert kinds == sorted(kinds, key=lambda t: t == np.float64)
    # the promotion rules relied on (NEP 50): float32 array with float32 scalar or Python number
    x = np.ones(3, np.float32)
    assert (x * np.float32(1.1)).dtype == np.float32 and (x + 1.1).dtype == np.float32
    assert (np.abs(x).max() * 60).dtype == np.float32


def test_largest_ritz_is_eigh_tridiagonal():
    """``_largest_ritz`` = scipy's ``eigh_tridiagonal(select="i")`` exactly; = numpy eigh to round-off."""
    import scipy.linalg as sl
    rng = np.random.default_rng(7)
    for j in range(1, 41):
        a, b = rng.random((4, j)) + 1.0, rng.random((4, j - 1))
        th, s = NEW._largest_ritz(a, b)
        for i in range(4):
            T = np.diag(a[i]) + np.diag(b[i], 1) + np.diag(b[i], -1)
            ev, evec = np.linalg.eigh(T)
            assert abs(ev[-1] - th[i]) <= 1e-13 * abs(ev[-1])
            assert min(np.abs(evec[:, -1] - s[i]).max(), np.abs(evec[:, -1] + s[i]).max()) < 1e-10
            if j > 1:
                w, v = sl.eigh_tridiagonal(a[i], b[i], select="i", select_range=(j - 1, j - 1))
                assert w[0] == th[i] and np.array_equal(v[:, 0], s[i])


@pytest.mark.parametrize("op", OPS, ids=IDS)
def test_lanczos_same_products(op):
    """Lean C4 takes the same products per row as D-0009's and agrees to round-off."""
    _, A, _, kin, warm = op
    for phi0 in (None, warm):
        a = OLD.lanczos(A, kin, phi0=phi0)
        b = NEW.lanczos(A, kin, phi0=phi0)
        assert np.array_equal(a[2]["iterations"], b[2]["iterations"])
        assert np.array_equal(a[2]["restarts"], b[2]["restarts"])
        assert not b[2]["capped"].any()
        assert np.abs(a[0] - b[0]).max() < 1e-12 and np.abs(a[1] - b[1]).max() < 1e-9
