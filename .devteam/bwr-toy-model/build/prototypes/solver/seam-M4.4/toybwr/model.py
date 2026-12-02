"""Toy BWR core model: physics functions and the class ``ToyBWR``.

A cheap surrogate of a BWR reload design, vectorised over a batch of loadings (P loadings per call,
P = 1 or more):

* a quarter core (mirror symmetry); the outline is given by ``geometry.quarter_row_lengths`` in the
  data file (240, 560 and 764 assemblies in the shipped files in ``toybwr/data/``);
* a candidate inventory of fresh and burned assemblies, larger than the number of positions;
* an encoding of a loading as a real vector in [0, 1]^n_cand (``decode``, ``encode``), for
  optimizers that search a continuous space; loadings can also be given directly as candidate ids
  (``evaluate_patterns``) or as fuel types and exposures (``evaluate_loading``);
* a two-mode linear reactivity model for nodal k-inf against exposure;
* a one-group, 2D coarse-mesh finite-difference diffusion solve, one node per assembly
  (``solve_core``), for k-eff and the radial flux and power;
* a hot control-rod treatment (a critical search at each depletion state), a few depletion steps,
  the cycle length, the peak bundle power ratio and the cold shutdown margin with a stuck rod.

Nothing here builds a model or reads a data file at import time, and the module keeps no state
between calls. ``DATA_PATH`` names the model's own 240-assembly data file.

The code from ``DATA_PATH`` to the end of ``ToyBWR`` is the code of the former ``bwr_toy``
module, moved without change (SPEC-TECH-001 2.1, 9.1); only this docstring and the import block are
new.

Errors: the constructor raises ``OSError`` for a missing file and ``ValueError`` or ``KeyError`` for
a malformed data file; see ``ToyBWR._validate``.
"""
import json
import os

import numpy as np

DATA_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "bwr_toy_data.json")


# ----------------------------------------------------------------------------
# Physics building blocks
# ----------------------------------------------------------------------------

def kinf_two_mode(E, k0, E_bo, k_peak, b):
    """Two-mode linear reactivity model: hot lattice k-inf at exposure E (GWd/t).

    Parameters are arrays broadcastable with E.  For E <= E_bo (burnable poison
    present) k-inf rises linearly from k0 to k_peak; after E_bo it declines
    linearly with slope b.  With E_bo = 0 (no poison) it is k0 - b*E.
    Returns an array shaped like E.
    """
    E = np.asarray(E, float)
    E_bo = np.asarray(E_bo, float)
    rise = np.where(E_bo > 0, (k_peak - k0) / np.where(E_bo > 0, E_bo, 1.0), 0.0)
    early = k0 + rise * E
    late = k_peak - b * (E - E_bo)
    return np.where(E <= E_bo, early, late)


def _albedo_coeff(D, sigma_a, h, albedo):
    """Normalized leakage coefficient of one outer face (divided by sigma_a*h^2).

    Uses the partial-current albedo condition J = phi_s*(1-a)/(2(1+a)) with a
    half-node diffusion term from the node centre to the surface.  albedo = 1
    is reflective (no leakage), albedo = 0 is vacuum (Marshak).
    """
    g = (1.0 - albedo) / (2.0 * (1.0 + albedo))
    d = 2.0 * D / h
    j_over_phi = d * g / (d + g) if g > 0 else 0.0
    return j_over_phi / (sigma_a * h)


def build_operator(mask, params):
    """Build the one-group loss matrix A for the fuel nodes of ``mask``.

    mask:   2D bool array, True where there is fuel.
    params: dict with D (cm), sigma_a (1/cm), h (node width, cm), albedo (outer
            boundary, 1 = reflective, 0 = vacuum) and symmetry ("quarter": the
            low-index row and column edges are mirror-symmetry planes with zero
            current; "none": every edge is an outer boundary).
    The node balance, divided by sigma_a*h^2, is
        phi_i + (M^2/h^2) * sum_j (phi_i - phi_j) + b * n_out_i * phi_i = (kinf_i / k) phi_i
    with M^2 = D/sigma_a.  Returns (A, node index array (n, 2)).
    """
    D, sa, h = params["D"], params["sigma_a"], params["h"]
    sym = params.get("symmetry", "quarter")
    nodes = np.argwhere(mask)
    idx = -np.ones(mask.shape, int)
    idx[tuple(nodes.T)] = np.arange(len(nodes))
    c = D / (sa * h * h)
    bcoef = _albedo_coeff(D, sa, h, params["albedo"])
    A = np.eye(len(nodes))
    nx, ny = mask.shape
    for k, (i, j) in enumerate(nodes):
        for di, dj in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            ii, jj = i + di, j + dj
            if 0 <= ii < nx and 0 <= jj < ny and mask[ii, jj]:
                A[k, k] += c
                A[k, idx[ii, jj]] -= c
            elif sym == "quarter" and ((di == -1 and i == 0) or (dj == -1 and j == 0)):
                pass  # mirror-symmetry plane: zero net current
            else:
                A[k, k] += bcoef
    return A, nodes


def dominance_estimate(Ainv):
    """Dominance ratio (second / first eigenvalue) of Ainv, i.e. of a uniform-k-inf core."""
    w = np.sort(np.linalg.eigvalsh(Ainv))[::-1]
    return float(w[1] / w[0]) if len(w) > 1 else 0.0


def power_iteration(Ainv, kinf, phi0=None, tol=1e-7, max_iter=5000, beta=None):
    """Fundamental mode of A phi = (1/k) diag(kinf) phi, batched over rows.

    Ainv:  (n, n) inverse loss matrix (symmetric).  kinf: (P, n) nodal k-inf.
    phi0:  optional (P, n) starting flux (warm start).
    beta:  assumed upper bound of the dominance ratio for Chebyshev
           acceleration of the power method; None = plain power method.
    Iterates until the largest change of the mean-1 flux between two
    iterations is below tol.  Returns (keff (P,), phi (P, n)) with phi
    normalized to mean 1 over the nodes.
    """
    kinf = np.atleast_2d(np.asarray(kinf, float))
    n = kinf.shape[1]
    x = np.ones_like(kinf) / n if phi0 is None else phi0 / phi0.sum(axis=1, keepdims=True)

    def T(v):
        y = (v * kinf) @ Ainv
        return y / y.sum(axis=1, keepdims=True)

    if beta is None:
        for it in range(max_iter):
            xn = T(x)
            done = np.abs(xn - x).max() * n < tol
            x = xn
            if done:
                break
    else:
        # Chebyshev semi-iterative acceleration for error modes with ratios in [0, beta]
        g = 2.0 / (2.0 - beta)
        rho = beta / (2.0 - beta)
        xold, x = x, x + g * (T(x) - x)
        w = 1.0 / (1.0 - rho * rho / 2.0)
        it = 1
        while it < max_iter:
            for _ in range(4):
                xn = xold + w * (g * (T(x) - x) + x - xold)
                xold, x = x, xn
                w = 1.0 / (1.0 - rho * rho * w / 4.0)
                it += 1
            if np.abs(x - xold).max() * n < tol:
                break
    y = (x * kinf) @ Ainv
    k = y.sum(axis=1) / x.sum(axis=1)
    return k, x * n


def solve_core(kinf_map, params, tol=1e-10):
    """Standalone 2D one-group nodal diffusion solve.

    kinf_map: 2D array (nx, ny) of nodal k-inf, NaN where there is no fuel; or a
              3D array (P, nx, ny) of P maps with the same fuel layout.
    params:   dict with D (cm), sigma_a (1/cm), h (cm), albedo, symmetry
              (see ``build_operator``).
    Returns (keff, flux_map, power_map).  flux and power are normalized to mean 1
    over fuel nodes and are NaN outside the fuel.  keff is a float for a 2D
    input and a (P,) array for a 3D input.  Power is kinf*flux (sigma_a is the
    same in every node, so nu*Sigma_f is proportional to kinf).
    """
    K = np.asarray(kinf_map, float)
    single = K.ndim == 2
    K = K[None] if single else K
    mask = np.isfinite(K[0])
    A, nodes = build_operator(mask, params)
    Ainv = np.linalg.inv(A)
    kin = K[:, mask]
    keff, phi = power_iteration(Ainv, kin, tol=tol, max_iter=20000)
    pw = phi * kin
    pw /= pw.mean(axis=1, keepdims=True)
    fl = np.full(K.shape, np.nan)
    pm = np.full(K.shape, np.nan)
    fl[:, mask] = phi
    pm[:, mask] = pw
    if single:
        return float(keff[0]), fl[0], pm[0]
    return keff, fl, pm


#: Private solver seam (SPEC-TECH-001 2.4; SPEC-COMP-M4.4-STAMP 4.1). Name of the eigenvalue-solve
#: method that ``ToyBWR._solve`` uses; each ``ToyBWR`` copies it to ``self._solver`` when it is built,
#: so a test or notebook can switch one instance. It is code, not data, so it is not read from the
#: data file (SPEC-TECH-001 2.3).
_SOLVER = "cheb-v0"
#: Iteration cap of every seam solve: the default ``max_iter`` of ``power_iteration`` (SPEC-TECH-001
#: 8.8), which every call site used in v0.
_SEAM_MAX_ITER = 5000


def _cheb_v0(Ainv, kinf, phi0, tol, max_iter, beta):
    """Method ``"cheb-v0"`` of the solver seam: a private copy of the Chebyshev branch of ``power_iteration``.

    Every arithmetic operation is the one ``power_iteration(Ainv, kinf, phi0=phi0, tol=tol,
    max_iter=max_iter, beta=beta)`` makes, in the same order, so keff and phi are bit-identical to it
    (SPEC-COMP-M4.4-STAMP 4.2). It has its own copy only so that it can also report which rows
    stopped at the iteration cap; ``power_iteration`` stays the public reference and is not touched.

    Args:
        Ainv: (n, n) inverse loss matrix (symmetric).
        kinf: (P, n) nodal k-inf; P is the number of loadings in the batch, 1 or more.
        phi0: optional (P, n) warm-start flux, or None for a flat start.
        tol: stop when the largest change of the mean-1 flux over the whole batch is below tol.
        max_iter: iteration cap.
        beta: dominance-ratio bound for the Chebyshev acceleration (not None; every seam call
            passes ``beta_hot`` or ``beta_cold``).

    Returns:
        (keff (P,), phi (P, n), at_cap) where phi is normalised to mean 1 per row, as
        ``power_iteration`` returns it, and at_cap is a (P,) bool array, or None when the solve
        stopped by its stop test. A row is at its cap when the loop ended at ``max_iter`` (not by
        the stop test) and that row's own last flux change is not below tol (SPEC-COMP-M4.4-STAMP
        4.4): v0's stop test is over the whole batch, so rows that had converged are not counted.

    Raises:
        Nothing of its own; no input checks (hot path, SPEC-TECH-001 4.5).
    """
    kinf = np.atleast_2d(np.asarray(kinf, float))
    n = kinf.shape[1]
    x = np.ones_like(kinf) / n if phi0 is None else phi0 / phi0.sum(axis=1, keepdims=True)

    def T(v):
        """One power-method step: the mean-1-sum normalised image of v (same as in power_iteration)."""
        y = (v * kinf) @ Ainv
        return y / y.sum(axis=1, keepdims=True)

    # Chebyshev semi-iterative acceleration for error modes with ratios in [0, beta]
    g = 2.0 / (2.0 - beta)
    rho = beta / (2.0 - beta)
    xold, x = x, x + g * (T(x) - x)
    w = 1.0 / (1.0 - rho * rho / 2.0)
    it = 1
    stopped = False
    while it < max_iter:
        for _ in range(4):
            xn = xold + w * (g * (T(x) - x) + x - xold)
            xold, x = x, xn
            w = 1.0 / (1.0 - rho * rho * w / 4.0)
            it += 1
        if np.abs(x - xold).max() * n < tol:
            stopped = True
            break
    # the per-row test runs only when the cap is reached, so a normal solve pays nothing for it
    at_cap = None if stopped else np.abs(x - xold).max(axis=1) * n >= tol
    y = (x * kinf) @ Ainv
    k = y.sum(axis=1) / x.sum(axis=1)
    return k, x * n, at_cap


#: The methods the seam knows, by name (SPEC-COMP-M4.4-STAMP 4.1).
_SOLVERS = {"cheb-v0": _cheb_v0}


# ----------------------------------------------------------------------------
# The core model
# ----------------------------------------------------------------------------

class ToyBWR:
    """Holds the geometry, operators and inventory, and evaluates loading patterns."""

    def __init__(self, path=DATA_PATH):
        """Load the data file at ``path`` and precompute operators and tables."""
        with open(path) as f:
            d = json.load(f)
        self.data = d
        g = d["geometry"]
        if "quarter_row_lengths" in g:
            # explicit staircase outline: number of fuel nodes in each quarter-core row, from the
            # symmetry plane outward (used by the larger core variants)
            rows = [int(r) for r in g["quarter_row_lengths"]]
            if not rows or min(rows) < 1 or any(a < b for a, b in zip(rows, rows[1:])):
                raise ValueError("quarter_row_lengths must be positive and non-increasing")
            n = max(len(rows), rows[0])
            self.mask = np.zeros((n, n), bool)
            for i, r in enumerate(rows):
                self.mask[i, :r] = True
        else:
            n, R = g["quarter_grid"], g["core_radius_nodes"]
            ii, jj = np.meshgrid(np.arange(n), np.arange(n), indexing="ij")
            self.mask = (ii + 0.5) ** 2 + (jj + 0.5) ** 2 <= R * R
        self.h = g["node_width_cm"]
        hot, cold = d["diffusion"]["hot"], d["diffusion"]["cold"]
        self.hot = dict(D=hot["D_cm"], sigma_a=hot["sigma_a_per_cm"], h=self.h, albedo=hot["albedo"], symmetry="quarter")
        self.cold = dict(D=cold["D_cm"], sigma_a=cold["sigma_a_per_cm"], h=self.h, albedo=cold["albedo"], symmetry="quarter")
        A_h, self.nodes = build_operator(self.mask, self.hot)
        A_c, _ = build_operator(self.mask, self.cold)
        self.Ainv_hot, self.Ainv_cold = np.linalg.inv(A_h), np.linalg.inv(A_c)
        # Chebyshev bounds: uniform-core dominance ratio plus a margin for heterogeneous loadings
        self.beta_hot = min(0.995, dominance_estimate(self.Ainv_hot) + 0.03)
        self.beta_cold = min(0.995, dominance_estimate(self.Ainv_cold) + 0.03)
        self.n_pos = len(self.nodes)
        # fixed loading order: positions from the core centre outward
        r = np.hypot(self.nodes[:, 0] + 0.5, self.nodes[:, 1] + 0.5)
        self.order = np.lexsort((self.nodes[:, 1], self.nodes[:, 0], np.round(r, 6)))
        # control cells: 2 x 2 blocks
        cs = g["control_cell"]
        cell_id = (self.nodes[:, 0] // cs) * 100 + self.nodes[:, 1] // cs
        _, self.cell = np.unique(cell_id, return_inverse=True)
        self.n_cells = self.cell.max() + 1
        self.cell_onehot = np.eye(self.n_cells)[self.cell]            # (n_pos, n_cells)
        self.cell_size = self.cell_onehot.sum(axis=0)                  # nodes per cell in the quarter
        # octant symmetry of the rod pattern: a cell and its mirror image across the diagonal form
        # one rod group and always share one insertion fraction
        blk = np.stack([self.nodes[:, 0] // cs, self.nodes[:, 1] // cs], axis=1)
        cell_blk = np.array([blk[self.cell == c][0] for c in range(self.n_cells)])
        lookup = {tuple(b_): c for c, b_ in enumerate(cell_blk)}
        mirror = np.array([lookup[(b_[1], b_[0])] for b_ in cell_blk])
        _, self.cell_group = np.unique(np.minimum(np.arange(self.n_cells), mirror), return_inverse=True)
        self.n_groups = self.cell_group.max() + 1
        self.group_onehot = np.eye(self.n_groups)[self.cell_group]     # (n_cells, n_groups)
        # first-order importance (flux^2 of a uniform cold core) for picking the stuck rod
        _, phi0 = power_iteration(self.Ainv_cold, np.ones((1, self.n_pos)), tol=1e-12, max_iter=20000)
        self.importance = phi0[0] ** 2
        # fuel tables
        self.types = sorted(d["fuel_types"])
        ft = d["fuel_types"]
        self.tp = {k: np.array([ft[t][k] for t in self.types]) for k in
                   ("k0", "E_bo", "k_peak", "b", "cold_swing0", "cold_swing_slope", "cost_Musd")}
        inv = d["inventory"]
        self.n_cand = len(inv)
        self.cand_type = np.array([self.types.index(a["type"]) for a in inv])
        self.cand_E0 = np.array([a["exposure"] for a in inv], float)
        self.cand_batch = np.array([a["batch"] for a in inv])
        self.cand_fresh = self.cand_batch == "fresh"
        self.cand_cost = np.where(self.cand_fresh, self.tp["cost_Musd"][self.cand_type], 0.0)
        cy = d["cycle"]
        self.dE, self.n_steps = cy["dE_step_GWd_t"], cy["n_steps"]
        self.k_target = cy["k_target"]
        self.p_assy = cy["assembly_power_MWt"]
        self.efpd_per_gwdt = 1000.0 * cy["assembly_mass_tHM"] / self.p_assy
        self.target_E = cy["target_EFPD"] / self.efpd_per_gwdt
        self.lin_slope = cy["linear_slope_dk_per_GWd_t"]
        self.lim = d["limits"]
        self.ctl = dict(d["control"])
        ref = d.get("reference_pattern")
        self.reference_pattern = None if ref is None else np.array(ref, int)
        self._solver = _SOLVER          # solve method of this instance (seam, SPEC-TECH-001 2.4)
        self._cap_count = None          # per-loading cap counts while an evaluation runs (4.4)
        self._last_cap_count = None     # prototype only: the counts of the last evaluation
        self._validate()

    def _validate(self):
        """Raise ValueError when the data file is inconsistent or out of range."""
        if self.n_cand < self.n_pos:
            raise ValueError(f"inventory has {self.n_cand} candidates, fewer than the {self.n_pos} core positions")
        for k, v in self.lim.items():
            if not isinstance(v, (int, float)) or not np.isfinite(v):
                raise ValueError(f"limit {k!r} must be a finite number, got {v!r}")
        for k, v in self.tp.items():
            if not np.all(np.isfinite(v)):
                raise ValueError(f"fuel-type field {k!r} must be finite numbers")
        if np.any(self.tp["k0"] <= 0) or np.any(self.tp["k_peak"] <= 0) or np.any(self.tp["E_bo"] < 0):
            raise ValueError("fuel types need k0 > 0, k_peak > 0 and E_bo >= 0")
        if np.any(self.cand_E0 < 0) or np.any(self.cand_E0 > 70):
            raise ValueError("candidate exposures must lie in 0-70 GWd/t")
        c = self.ctl
        if c.get("mode") not in ("sequence", "ceiling"):
            raise ValueError("control mode must be 'sequence' or 'ceiling'")
        if c.get("rank_by", "haling") not in ("haling", "kinf", "power"):
            raise ValueError("control rank_by must be 'haling', 'kinf' or 'power'")
        for k in ("k_crit", "rod_worth_hot_dk_inf", "search_tol_dk", "x_guess", "ceiling_width"):
            if not isinstance(c.get(k), (int, float)) or not np.isfinite(c[k]) or c[k] < 0:
                raise ValueError(f"control field {k!r} must be a finite number >= 0")
        if not isinstance(c.get("max_iter"), int) or c["max_iter"] < 1 or not all(isinstance(c.get(k), bool) for k in ("enabled", "pc")):
            raise ValueError("control needs an integer max_iter >= 1 and booleans enabled and pc")
        rp = self.reference_pattern
        if rp is not None and (rp.shape != (self.n_pos,) or rp.min() < 0 or rp.max() >= self.n_cand
                               or len(np.unique(rp)) != self.n_pos):
            raise ValueError("reference_pattern must list n_pos distinct candidate ids, one per position")
        kmin = self.kinf_hot(self.cand_type, self.cand_E0 + self.n_steps * self.dE * 3).min()
        if kmin <= 0:
            raise ValueError("k-inf curves go non-positive within the exposure range of a cycle")

    def _solve(self, which, kin, phi0=None, tol=1e-6, *, rows=None):
        """Eigenvalue solve of the model's own evaluation: the private solver seam (SPEC-TECH-001 2.4).

        Every eigenvalue solve of an evaluation goes through here: ``haling_shape``, the
        all-rods-out solve of ``state_solve`` (and so the predictor solves), each step of
        ``critical_search`` and the two cold stuck-rod solves of ``evaluate_loading``. The public
        ``power_iteration``, ``solve_core`` and the importance solve in ``__init__`` do not use it.

        Args:
            which: "hot" (``Ainv_hot``, ``beta_hot``) or "cold" (``Ainv_cold``, ``beta_cold``).
            kin: (P, n_pos) nodal k-inf of the rows to solve; P is the number of loadings in the
                batch, 1 or more.
            phi0: optional (P, n_pos) warm-start flux of the same rows.
            tol: stopping tolerance on the largest change of the mean-1 flux (1e-6 at every site).
            rows: keyword only, private. (P,) int array mapping the rows of this call to the rows of
                the evaluation, used only to count solves at their cap; None means rows 0 to P - 1.

        Returns:
            (keff (P,), phi (P, n_pos)), phi normalised to mean 1 per row: the contract of
            ``power_iteration``, bit-identical to it for method "cheb-v0".

        Raises:
            ValueError: if ``which`` is not "hot" or "cold", or ``self._solver`` names no method.

        Assumes one instance is not used by two threads at once (the cap counter is per instance).
        No input checks: it is on the hot path (SPEC-TECH-001 4.5).
        """
        if which == "hot":
            Ainv, beta = self.Ainv_hot, self.beta_hot
        elif which == "cold":
            Ainv, beta = self.Ainv_cold, self.beta_cold
        else:
            raise ValueError(f"which must be 'hot' or 'cold', got {which!r}")
        method = _SOLVERS.get(self._solver)
        if method is None:
            raise ValueError(f"unknown solver {self._solver!r}; known: {', '.join(_SOLVERS)}")
        k, phi, at_cap = method(Ainv, kin, phi0, tol, _SEAM_MAX_ITER, beta)
        if at_cap is not None and self._cap_count is not None:
            idx = np.arange(len(k)) if rows is None else rows
            np.add.at(self._cap_count, idx[at_cap], 1)
        return k, phi

    # -- encoding -----------------------------------------------------------
    def decode(self, keys):
        """Decode the real vectors ``keys`` (P, n_cand) into loading patterns (P, n_pos) of candidate ids per position.

        The input is an encoding of a loading as a real vector, for optimizers that search a
        continuous space: one value in [0, 1] per candidate bundle.  P is the number of loadings
        in the batch, 1 or more.

        The candidate with the smallest value goes to the first position of the
        fixed centre-outward order, and so on; the remaining candidates are not loaded.
        """
        ranked = np.argsort(keys, axis=1, kind="stable")[:, : self.n_pos]
        pat = np.empty_like(ranked)
        pat[:, self.order] = ranked
        return pat

    def encode(self, pattern):
        """Encode a loading pattern (n_pos,) of candidate ids as a real vector (n_cand,) that decodes to it.

        The result is an encoding of a loading as a real vector, for optimizers that search a
        continuous space; ``decode`` maps it back to the same pattern.
        """
        keys = np.full(self.n_cand, 0.99)
        unused = np.setdiff1d(np.arange(self.n_cand), pattern)
        keys[unused] = np.linspace(0.6, 0.99, len(unused))
        keys[pattern[self.order]] = np.linspace(0.01, 0.5, self.n_pos)
        return keys

    def reference_keys(self):
        """Return the reference loading pattern of the data file as a real vector (n_cand,).

        The result is an encoding of a loading as a real vector, for optimizers that search a
        continuous space (see ``encode``); ``decode`` maps it back to the reference pattern.
        Raises ValueError if the data file has no reference_pattern.
        """
        if self.reference_pattern is None:
            raise ValueError("the data file has no reference_pattern")
        return self.encode(self.reference_pattern)

    # -- physics ------------------------------------------------------------
    def kinf_hot(self, t, E):
        """Hot k-inf of fuel type index t at exposure E (arrays of the same shape)."""
        return kinf_two_mode(E, self.tp["k0"][t], self.tp["E_bo"][t], self.tp["k_peak"][t], self.tp["b"][t])

    def kinf_cold(self, t, E):
        """Cold (unrodded) k-inf of fuel type t at exposure E."""
        return self.kinf_hot(t, E) + self.tp["cold_swing0"][t] - self.tp["cold_swing_slope"][t] * E

    def rod_fraction(self, x, rank):
        """Node rod-insertion fractions for rod-search parameters x (P,) and rod-group keys rank (P, n_groups).

        A rod group is a control cell and its mirror image across the core diagonal (octant
        symmetry); both get the same fraction.

        mode "sequence": rank is the cell's place in the rod order (0 = first in) and the
        cell fraction is clip(x - rank, 0, 1), so x = 2.4 means the first two cells fully inserted
        and the third 40 % inserted.  mode "ceiling": rank is the cell's all-rods-out power over the
        hottest cell's power (p in (0, 1]) and the cell fraction is clip((p - 1 + x) / width, 0, 1):
        x sets a power ceiling, and every cell above it is rodded in proportion to its excess, so the
        hottest cells are rodded first and deepest.  Returns (P, n_pos).
        P is the number of loadings in the batch, 1 or more.
        """
        if self.ctl["mode"] == "sequence":
            f = np.clip(x[:, None] - rank, 0.0, 1.0)
        else:
            f = np.clip((rank - 1.0 + x[:, None]) / self.ctl["ceiling_width"], 0.0, 1.0)
        return f[:, self.cell_group][:, self.cell]

    def haling_shape(self, t, E0, n_iter=60, damp=0.1):
        """Haling target power shape (P, n_pos), mean 1, for fuel types t and BOC exposures E0.

        The Haling shape is the power shape that, held constant over the whole cycle, reproduces
        itself as the all-rods-out shape at the end of the cycle (target exposure): p = shape of
        k-inf(E0 + p * E_target).  Found by damped fixed-point iteration from a flat shape.
        P is the number of loadings in the batch, 1 or more.
        """
        p = np.ones_like(E0, dtype=float)
        phi = None
        for _ in range(n_iter):
            kin = self.kinf_hot(t, E0 + p * self.target_E)
            _, phi = self._solve("hot", kin, phi0=phi)
            pn = phi * kin
            p = (1.0 - damp) * p + damp * pn / pn.mean(axis=1, keepdims=True)
        return p

    def critical_search(self, kin, phi_aro, keff_aro, x0, phi0=None, p_target=None):
        """Find the rod pattern that holds hot k-eff at k_crit for nodal k-inf kin (P, n_pos).

        Rod groups (a control cell and its mirror image across the diagonal, octant symmetry) are
        keyed, highest first, by control "rank_by": "haling" (default) uses the ratio of the group's
        mean all-rods-out power to its mean Haling target power p_target (P, n_pos), so rods go
        first where the power most exceeds the Haling target; "power" uses the mean all-rods-out
        power; "kinf" the mean unrodded hot k-inf.  Mode "sequence" inserts the groups in that
        order; mode "ceiling" rods every group whose key exceeds a ceiling in proportion to its
        excess.  A rodded node has hot k-inf reduced by f * rod_worth_hot (f = insertion
        fraction, an axial-average stand-in for the rod depth).  The search finds the
        sequence position x in [0, n_groups] with k-eff(x) = k_crit by a bracketed secant
        (regula falsi, Illinois variant) on the patterns whose all-rods-out k-eff exceeds k_crit.
        x0 (P,) is the starting guess (the previous state's x); phi0 an optional warm-start flux.
        Returns (x (P,), keff (P,), phi (P, n_pos), f_node (P, n_pos)); patterns that need no
        rods get x = 0 and the all-rods-out solution.
        P is the number of loadings in the batch, 1 or more.
        """
        ctl = self.ctl
        kc, W, tol = ctl["k_crit"], ctl["rod_worth_hot_dk_inf"], ctl["search_tol_dk"]
        P = len(kin)
        gsize = self.cell_size @ self.group_onehot
        gmean = lambda v: ((v @ self.cell_onehot) @ self.group_onehot) / gsize   # group mean of a nodal field
        how = ctl.get("rank_by", "haling")
        if how == "kinf":
            key = gmean(kin)
        elif how == "power" or p_target is None:
            key = gmean(phi_aro * kin)
        else:
            pw = phi_aro * kin
            key = gmean(pw / pw.mean(axis=1, keepdims=True)) / gmean(p_target)
        if ctl["mode"] == "sequence":
            rank = np.empty((P, self.n_groups))
            rank[np.arange(P)[:, None], np.argsort(-key, axis=1, kind="stable")] = np.arange(self.n_groups)
            xmax = float(self.n_groups)
        else:
            rank = key / key.max(axis=1, keepdims=True)
            xmax = 1.0 + ctl["ceiling_width"]
        x = np.zeros(P)
        keff = keff_aro.copy()
        phi = phi_aro.copy()
        act = np.flatnonzero(keff_aro > kc + tol)
        if len(act) == 0:
            return x, keff, phi, np.zeros_like(kin)
        n = len(act)
        xlo, klo = np.zeros(n), keff_aro[act].copy()
        xhi, khi = np.full(n, np.nan), np.full(n, np.nan)
        xa = np.clip(x0[act], 0.05 * xmax, xmax)
        ph = (phi0 if phi0 is not None else phi_aro)[act].copy()
        ka = klo.copy()
        side = np.zeros(n, int)
        todo = np.arange(n)                      # patterns (indices into act) still searching
        for it in range(ctl["max_iter"]):
            rows = act[todo]
            kt, pt = self._solve("hot", kin[rows] - W * self.rod_fraction(xa[todo], rank[rows]),
                                 phi0=ph[todo], rows=rows)
            ka[todo], ph[todo] = kt, pt
            above = kt > kc
            # bracket update (Illinois variant: halve the kept end's offset when one end is kept twice)
            xlo[todo] = np.where(above, xa[todo], xlo[todo])
            klo[todo] = np.where(above, kt, klo[todo])
            xhi[todo] = np.where(~above, xa[todo], xhi[todo])
            khi[todo] = np.where(~above, kt, khi[todo])
            st = side[todo]
            klo[todo] = np.where(~above & (st == -1), kc + 0.5 * (klo[todo] - kc), klo[todo])
            khi[todo] = np.where(above & (st == 1), kc + 0.5 * (khi[todo] - kc), khi[todo])
            side[todo] = np.where(above, 1, -1)
            go = (np.abs(kt - kc) > tol) & ~(above & (xa[todo] >= xmax))   # not converged and rods left
            todo = todo[go]
            if len(todo) == 0 or it == ctl["max_iter"] - 1:
                break
            have = np.isfinite(khi[todo])
            x_sec = xlo[todo] + (klo[todo] - kc) * (np.where(have, xhi[todo], 0.0) - xlo[todo]) / np.where(have, klo[todo] - khi[todo], 1.0)
            # not bracketed yet: extrapolate along the line through (0, k_aro) and the last point
            x_ext = xa[todo] + (ka[todo] - kc) * xa[todo] / np.maximum(keff_aro[act[todo]] - ka[todo], 1e-6) * 1.1
            xa[todo] = np.clip(np.where(have, x_sec, x_ext), 0.0, xmax)
        x[act], keff[act], phi[act] = xa, ka, ph
        return x, keff, phi, self.rod_fraction(x, rank)

    def state_solve(self, kin, phi0=None, x0=None, phi_r0=None, p_target=None):
        """Hot solves at one depletion state: all-rods-out, then the critical rod search.

        kin: (P, n_pos) unrodded hot k-inf; phi0, phi_r0: warm-start fluxes (ARO, rodded);
        x0: (P,) first guess of the rod position.  With control disabled the rodded results
        equal the all-rods-out ones.
        Returns (keff_aro, phi_aro, x, keff_rod, phi_rod, rpf) with rpf the rodded power shape
        (mean 1), the shape used for depletion and the bundle power limit.
        P is the number of loadings in the batch, 1 or more.
        """
        k_aro, phi = self._solve("hot", kin, phi0=phi0)
        if not self.ctl["enabled"]:
            rpf = phi * kin
            return k_aro, phi, np.zeros(len(kin)), k_aro, phi, rpf / rpf.mean(axis=1, keepdims=True)
        x0 = np.full(len(kin), self.ctl["x_guess"]) if x0 is None else x0
        x, k_rod, phi_r, f = self.critical_search(kin, phi, k_aro, x0, phi_r0, p_target)
        rpf = phi_r * (kin - self.ctl["rod_worth_hot_dk_inf"] * f)
        return k_aro, phi, x, k_rod, phi_r, rpf / rpf.mean(axis=1, keepdims=True)

    def evaluate_patterns(self, pat):
        """Run the cycle model for loading patterns pat (P, n_pos) of candidate ids.  Returns a dict of results.

        Looks up each candidate's fuel type, BOC exposure and fresh-fuel cost and calls
        ``evaluate_loading``; see there for the keys.  P is the number of loadings in the batch,
        1 or more.
        """
        pat = np.atleast_2d(pat)
        return self.evaluate_loading(self.cand_type[pat], self.cand_E0[pat],
                                     cost=self.cand_cost[pat].sum(axis=1), n_fresh=self.cand_fresh[pat].sum(axis=1))

    def evaluate_loading(self, t, E0, fresh=None, cost=None, n_fresh=None):
        """Run the cycle model for loadings given per position; see ``_evaluate_loading``.

        Prototype seam wrapper (SPEC-COMP-M4.4-STAMP 4.4): counting of solves at their cap is on for
        the whole evaluation and off again afterwards, even if the evaluation raises. The counts of
        the last evaluation are left in ``self._last_cap_count`` (int64 (P,)); P is the number of
        loadings in the batch, 1 or more. The result dict is exactly that of ``_evaluate_loading``.
        """
        P = len(np.atleast_2d(np.asarray(t)))
        self._cap_count = np.zeros(P, np.int64)
        try:
            res = self._evaluate_loading(t, E0, fresh, cost, n_fresh)
            self._last_cap_count = self._cap_count
        finally:
            self._cap_count = None
        return res

    def _evaluate_loading(self, t, E0, fresh=None, cost=None, n_fresh=None):
        """Run the cycle model for loadings given per position.  Returns a dict of results.

        P is the number of loadings in the batch, 1 or more.
        t:  (P, n_pos) fuel-type index per position (index into ``self.types``).
        E0: (P, n_pos) BOC exposure per position (GWd/t).
        fresh: optional (P, n_pos) bool, True where the bundle is fresh; used for the fresh-fuel cost
               and count when cost / n_fresh are not given (default: no fresh bundles).
        cost, n_fresh: optional (P,) values put in the result as they are.

        At each depletion state: an all-rods-out (ARO) hot solve gives k-eff ARO (for the cycle
        length); a critical search (``critical_search``) then finds the rod pattern that holds
        hot k-eff at k_crit, and that rodded power shape is used for the bundle power limit and the
        depletion step.  With control "pc" on, each step uses the mean of the start-of-step shape
        and the rodded shape predicted at the end of the step (predictor-corrector).
        Keys: keff (P, steps+1) all-rods-out hot k-eff; keff_rod (P, steps+1) rodded hot k-eff;
        rod_x (P, steps+1) rod-search parameter x of the critical search; p_haling (P, n_pos) Haling
        target shape (None unless rank_by is "haling");
        L_efpd, shortfall, pbpr (peak bundle power over the bundle power limit), rpf_max (both the
        worst over the states up to the target, rodded shapes), sdm, R, k_stuck, cost, n_fresh,
        violations (P, 2) normalized (bundle power, SDM), cv,
        rpf_boc (P, n_pos) BOC all-rods-out shape, rpf_states (P, steps+1, n_pos) rodded shapes,
        n_lim (number of states up to the first one at or past the target), E_states (P, steps+1, n_pos)
        nodal exposures at each state, E_target (P, n_pos) nodal exposures at the target (EOC).
        """
        t = np.atleast_2d(np.asarray(t))
        E0 = np.atleast_2d(np.asarray(E0, float))
        P = len(t)
        if cost is None or n_fresh is None:
            fr = np.zeros(t.shape, bool) if fresh is None else np.atleast_2d(np.asarray(fresh, bool))
            cost = np.where(fr, self.tp["cost_Musd"][t], 0.0).sum(axis=1) if cost is None else cost
            n_fresh = fr.sum(axis=1) if n_fresh is None else n_fresh
        lim = self.lim
        E = E0.copy()
        S = self.n_steps
        E_states = np.empty((P, S + 1, self.n_pos))
        keff = np.empty((P, S + 1))
        keff_rod = np.empty((P, S + 1))
        rod_x = np.zeros((P, S + 1))
        rpf_states = np.empty((P, S + 1, self.n_pos))
        rpfm = np.zeros(P)
        n_lim_steps = min(self.n_steps, int(np.ceil(self.target_E / self.dE - 1e-9))) + 1  # states up to the first one at or past the target
        phi = phi_r = None
        x_prev = np.full(P, self.ctl["x_guess"])
        rpf_boc = None
        p_hal = self.haling_shape(t, E) if self.ctl.get("rank_by", "haling") == "haling" else None
        for s in range(S + 1):
            kin = self.kinf_hot(t, E)
            keff[:, s], phi, rod_x[:, s], keff_rod[:, s], phi_r, rpf = self.state_solve(kin, phi, x_prev, phi_r, p_hal)
            x_prev = np.where(rod_x[:, s] > 0, rod_x[:, s], x_prev)
            if s == 0:
                rpf_boc = phi * kin / (phi * kin).mean(axis=1, keepdims=True)
            rpf_states[:, s] = rpf
            E_states[:, s] = E
            if s < n_lim_steps:
                rpfm = np.maximum(rpfm, rpf.max(axis=1))
            if s < S:
                if self.ctl["enabled"] and self.ctl["pc"]:
                    # predictor-corrector: deplete with the mean of the start shape and the rodded
                    # shape predicted at the end of the step
                    *_, rpf_end = self.state_solve(self.kinf_hot(t, E + rpf * self.dE), phi, x_prev, phi_r, p_hal)
                    E = E + 0.5 * (rpf + rpf_end) * self.dE
                else:
                    E = E + rpf * self.dE
        L = self._cycle_length(keff)
        # cold shutdown margin at BOC with the highest-worth rod stuck out, minus R
        kc = self.kinf_cold(t, E0)
        rodded = kc - lim["rod_worth_dk_inf"]
        score = (kc * self.importance) @ self.cell_onehot        # (P, n_cells) first-order worth estimate
        top = np.argsort(-score, axis=1)[:, :2]
        k_stuck = np.zeros(P)
        for m in range(top.shape[1]):
            stuck = self.cell[None, :] == top[:, m:m + 1]
            kk, _ = self._solve("cold", np.where(stuck, kc, rodded))
            k_stuck = np.maximum(k_stuck, kk)
        n_lim = n_lim_steps
        R = np.maximum(0.0, keff[:, :n_lim].max(axis=1) - keff[:, 0])
        sdm = 1.0 - k_stuck - R
        viol = np.stack([
            np.maximum(0.0, rpfm * self.p_assy / lim["bundle_power_limit_MWt"] - 1.0),
            np.maximum(0.0, lim["SDM_min"] - sdm) / lim["SDM_min"],
        ], axis=1)
        L_efpd = L * self.efpd_per_gwdt
        target = self.target_E * self.efpd_per_gwdt
        return dict(keff=keff, keff_rod=keff_rod, rod_x=rod_x, L_efpd=L_efpd, shortfall=np.maximum(0.0, target - L_efpd),
                    pbpr=rpfm * self.p_assy / lim["bundle_power_limit_MWt"], rpf_max=rpfm, sdm=sdm, R=R, k_stuck=k_stuck,
                    cost=cost, n_fresh=n_fresh,
                    violations=viol, cv=viol.sum(axis=1), p_haling=p_hal, rpf_boc=rpf_boc, rpf_states=rpf_states,
                    n_lim=n_lim, E_states=E_states, E_target=self._exposure_at_target(E_states))

    def _exposure_at_target(self, E_states):
        """Nodal exposures (P, n_pos) when the core-average exposure gain reaches the target.

        The core-average gain over one depletion step is dE (the rodded shapes have mean 1), so the
        target lies a fixed fraction of the way between two states; the nodal exposures are
        interpolated linearly between those states (or extrapolated with the last step if the
        target lies past the last state).  P is the number of loadings in the batch, 1 or more.
        """
        S = E_states.shape[1] - 1
        j = min(int(np.floor(self.target_E / self.dE + 1e-12)), S - 1)
        w = self.target_E / self.dE - j
        return E_states[:, j] + w * (E_states[:, j + 1] - E_states[:, j])

    def _cycle_length(self, keff):
        """Core-average cycle exposure (GWd/t) where hot k-eff falls to k_target.

        Uses the last state with k >= k_target and interpolates linearly to the
        next state; past the last state it extrapolates with the last slope
        (at most two extra steps).  If k-eff never reaches k_target, the length
        is extrapolated back from the peak with the linear-reactivity slope
        (it can be negative, so the shortfall keeps a gradient).
        """
        P, n = keff.shape
        Ex = np.arange(n) * self.dE
        above = keff >= self.k_target
        last = np.where(above.any(axis=1), n - 1 - np.argmax(above[:, ::-1], axis=1), -1)
        L = np.empty(P)
        for case in ("mid", "end", "none"):
            m = (last >= 0) & (last < n - 1) if case == "mid" else (last == n - 1) if case == "end" else last < 0
            if not m.any():
                continue
            r = np.flatnonzero(m)
            if case == "mid":
                j = last[r]
                k1, k2 = keff[r, j], keff[r, j + 1]
                L[r] = Ex[j] + self.dE * (k1 - self.k_target) / (k1 - k2)
            elif case == "end":
                slope = np.minimum((keff[r, -1] - keff[r, -2]) / self.dE, -1e-4)
                L[r] = Ex[-1] + np.minimum((keff[r, -1] - self.k_target) / -slope, 2 * self.dE)
            else:
                jp = np.argmax(keff[r], axis=1)
                L[r] = Ex[jp] - (self.k_target - keff[r, jp]) / self.lin_slope
        return L
