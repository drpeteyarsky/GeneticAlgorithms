"""F-0226 evidence only (not in any export): C4's ``lanczos`` from the L4 export with two options.

``lanczos_v`` is the L4 ``lanczos`` with ``every`` (the Ritz pair and the residual test are made
only after every ``every``-th product of a run, and at the restart point) and ``ritz`` (the function
that returns the largest Ritz pair). ``every=1, ritz=_largest_ritz`` is L4 itself. Assumes the L4
export sits at ``../../L4``.
"""
import os

import numpy as np

import importlib.util  # noqa: E402

_spec = importlib.util.spec_from_file_location(
    "l4_solvers", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "L4", "ssga", "_solvers.py"))
_l4 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_l4)
_largest_ritz, LANCZOS_MAX_BASIS, _empty_info = _l4._largest_ritz, _l4.LANCZOS_MAX_BASIS, _l4._empty_info
def lanczos_v(Ainv, kin, phi0=None, tol=1e-6, max_iter=5000, max_basis=LANCZOS_MAX_BASIS, every=1, ritz=None):
    """Batched Lanczos on the symmetrised operator, with per-row residual stopping (C4).

    For row p, with K = diag(kin_p) and d = sqrt(kin_p), the eigenproblem Ainv K x = lambda x of
    ``power_iteration`` is similar to the symmetric problem S y = lambda y, S = K^1/2 Ainv K^1/2,
    y = K^1/2 x. The largest eigenvalue lambda_1 is k-eff and x = K^-1/2 y is the flux. Each row
    builds its own Krylov basis from products with the shared Ainv: S q = ((q * d) @ Ainv) * d.

    Per step: w = S q_j - beta_{j-1} q_{j-1}; alpha_j = q_j . w; w -= alpha_j q_j; full
    re-orthogonalisation against every basis vector, two passes of classical Gram-Schmidt; beta_j =
    |w|. The largest Ritz pair (theta, s) of each row's tridiagonal matrix is taken with
    ``_largest_ritz`` (LAPACK ``dstebz`` and ``dstein``, one row at a time; D-0012). The row stops when its residual, expressed
    on the mean-1 flux scale, is below ``tol``:

        beta_j |s_j| / (sqrt(min k_p) * |mean(K^-1/2 y)| * theta) < tol,

    where s_j is the last component of the Ritz vector s in the basis and y = Q s. beta_j |s_j| is
    |S y - theta y| (2-norm, y of unit norm); dividing by sqrt(min k_p) bounds the largest node value
    of K^-1/2 (S y - theta y); dividing by mean(K^-1/2 y) and theta puts it on the scale of the
    mean-1 flux, the scale of ``tol`` (8.8). mean(K^-1/2 y) is s . u with u_i = mean(q_i / d), kept
    per basis vector, so y itself is formed only when a row stops or restarts. When the basis reaches
    ``max_basis`` vectors the row restarts from its current Ritz vector. A row that stops leaves the
    active batch (per-row stopping: C4 is its own PL variant, SPEC-TECH-001 v5 2.5 rule 1).

    Args:
        Ainv: (n, n) float64 inverse loss matrix (symmetric).
        kin: (P, n) nodal k-inf, every value > 0 (``ToyBWR._solve`` sends any row that is not to
            ``chebyshev`` with the model's bound).
        phi0: optional (P, n) warm-start flux: start vector K^1/2 phi0; otherwise K^1/2 1.
        tol: stopping tolerance on the mean-1 flux scale.
        max_iter: cap on the products per row.
        max_basis: basis size at which a row restarts.

    Returns:
        (keff (P,), phi (P, n), info): keff is the Ritz value theta; phi = K^-1/2 y scaled to mean 1;
        ``info`` has ``iterations`` (products per row), ``capped``, ``restarts`` and ``residual``
        (the stopping quantity at exit) per row.

    Raises:
        ValueError: if any k-inf value is not > 0, or shapes differ.

    Assumes Ainv is symmetric to round-off (it is the inverse of the symmetric loss matrix). The
    start vector is deterministic, so the method is. Each row's basis, Ritz pair and test use only
    that row's arrays; the batched ``matmul`` calls and ``_largest_ritz`` work one row's matrix at a time.
    """
    kin = np.atleast_2d(np.asarray(kin, float))
    P, n = kin.shape
    if phi0 is not None and np.shape(phi0) != kin.shape:
        raise ValueError(f"phi0 has shape {np.shape(phi0)}, expected {kin.shape}")
    if not np.all(kin > 0):
        raise ValueError("lanczos needs k-inf > 0 in every node")
    m_max = int(min(max_basis, n))
    d_all = np.sqrt(kin)
    smin_all = np.sqrt(kin.min(axis=1))
    info = _empty_info(P)
    info["restarts"] = np.zeros(P, np.int64)
    info["residual"] = np.full(P, np.nan)
    k_out, phi_out = np.empty(P), np.empty((P, n))
    start = d_all * (np.ones_like(kin) if phi0 is None else phi0)
    total = np.zeros(P, np.int64)

    act = np.arange(P)
    q = start / np.linalg.norm(start, axis=1, keepdims=True)
    while act.size:
        # one Lanczos run of up to m_max steps for the active rows; rows that stop are compacted out
        m = act.size
        d, smin = d_all[act], smin_all[act]
        Q = np.zeros((m, m_max, n))
        U = np.zeros((m, m_max))                 # u_i = mean(q_i / d) per basis vector
        alpha = np.zeros((m, m_max))
        betas = np.zeros((m, m_max))
        Q[:, 0] = q
        U[:, 0] = (q / d).mean(axis=1)
        rows = act                               # global row ids of this run's arrays
        for j in range(m_max):
            qj = Q[:, j]
            w = ((qj * d) @ Ainv) * d
            total[rows] += 1
            a = np.einsum("ij,ij->i", qj, w)
            w = w - a[:, None] * qj
            if j > 0:
                w = w - betas[:, j - 1][:, None] * Q[:, j - 1]
            Qa = Q[:, :j + 1]
            for _ in range(2):                   # full re-orthogonalisation, two passes
                c = np.matmul(Qa, w[:, :, None])                   # (m, j+1, 1)
                w = w - np.matmul(c.transpose(0, 2, 1), Qa)[:, 0, :]
            b = np.linalg.norm(w, axis=1)
            alpha[:, j], betas[:, j] = a, b
            # largest Ritz pair of each row's (j+1) x (j+1) tridiagonal matrix (D-0012: LAPACK's
            # tridiagonal routines, row by row, in place of a full numpy.linalg.eigh; F-0225)
            last = j == m_max - 1
            if (j + 1) % every and not last:
                qn = w / b[:, None]
                Q[:, j + 1] = qn
                U[:, j + 1] = (qn / d).mean(axis=1)
                continue
            theta, s = ritz(alpha[:, :j + 1], betas[:, :j])
            mean_x = np.einsum("ij,ij->i", s, U[:, :j + 1])
            res = b * np.abs(s[:, -1]) / (smin * np.abs(mean_x) * theta)
            done = res < tol
            capped = ~done & (total[rows] >= max_iter)
            stop = done | capped
            last = j == m_max - 1
            if stop.any() or last:
                # form the Ritz vectors only for rows that stop now, or all rows at a restart
                need = stop | last
                y = np.matmul(s[need][:, None, :], Q[need, :j + 1])[:, 0, :]
                x = y / d[need]
                if stop.any():
                    sel = stop[need]
                    r_stop = rows[stop]
                    k_out[r_stop] = theta[stop]
                    phi_out[r_stop] = x[sel] / x[sel].mean(axis=1, keepdims=True)
                    info["iterations"][r_stop] = total[r_stop]
                    info["capped"][r_stop] = capped[stop]
                    info["residual"][r_stop] = res[stop]
                keep = ~stop
                if last:
                    ynext = y[keep[need]]
                rows = rows[keep]
                if rows.size == 0:
                    break
                if last:
                    break
                Q, U, alpha, betas, d, smin = Q[keep], U[keep], alpha[keep], betas[keep], d[keep], smin[keep]
                w, b = w[keep], b[keep]
            qn = w / b[:, None]
            Q[:, j + 1] = qn
            U[:, j + 1] = (qn / d).mean(axis=1)
        act = rows
        if act.size:                             # explicit restart from the current Ritz vector
            info["restarts"][act] += 1
            q = ynext / np.linalg.norm(ynext, axis=1, keepdims=True)
    return k_out, phi_out, info
