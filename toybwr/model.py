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

Control cells (SPEC-COMP-M4.13-CELLS 3, 4; from 2.0.0-dev.2): the blades are centred on the core
centre, so with cs = ``geometry.control_cell`` the cell of quarter-core node (i, j) has block
((i + cs // 2) // cs, (j + cs // 2) // cs). In the quarter core the centre cell holds 1 node, a cell on
a symmetry plane 2 and an interior cell 4. A cell has a blade (``cell_bladed``) only if it holds cs * cs
assemblies in the full core; the nodes of the other (edge) cells are never rodded, hot or cold, and
never stuck.

Nothing here builds a model or reads a data file at import time, and the module keeps no state
between calls. ``DATA_PATH`` names the model's own 240-assembly data file.

The physics is the code of the former ``bwr_toy`` module, moved without change (SPEC-TECH-001 2.1,
9.1). From 1.0.0 the public entry points check their inputs first (SPEC-TECH-001 4;
``toybwr/checks.py``) and then call an unchecked core that holds the unchanged arithmetic:
``power_iteration`` calls ``_power_iteration``, and ``evaluate_loading`` and ``evaluate_patterns``
call ``ToyBWR._evaluate_loading`` (SPEC-COMP-M4.3-CHECKS 4). Internal callers call the cores
directly, so valid internal data is not checked twice.

Errors: the constructor raises ``OSError`` for a missing file and ``ToyBWRInputError`` (a
``ValueError``) for a malformed data file; the checked entry points raise ``ToyBWRInputError`` for a
bad argument. The functions of SPEC-TECH-001 4.5 are not checked.

Solver seam (SPEC-TECH-001 2.4; SPEC-COMP-M4.4-STAMP 4): every eigenvalue solve of an evaluation goes
through ``ToyBWR._solve``, which looks its method up at each call in the private table ``_SOLVERS``
(``"cheb-v0"``: a private copy of the Chebyshev branch of ``power_iteration``, bit-identical to it)
and counts the solves that stop at their iteration cap. Public ``power_iteration``, ``solve_core`` and
the importance solve in ``ToyBWR.__init__`` do not use the seam.
"""
import copy
import json
import numbers
import os

import numpy as np

from . import checks
from .checks import ToyBWRInputError
from .version import RELEASED_DATA_SHA256, _identifier, data_sha256

DATA_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "bwr_toy_data.json")

#: Base names of the shipped data files by core size (B-4.2).
_CORE_FILES = {240: "bwr_toy_data.json", 560: "bwr_toy_data_560.json", 764: "bwr_toy_data_764.json"}

LIBRARY_N_STEPS = 11
"""Depletion steps of a problem whose chosen fresh types include a library type (decision #26, rule (a)).
Basis: CALC-019. 11 resolves the cycle length on every one- and two-type choice measured and passes
E-L15 with margin 0.12; E-L15 fires from 13 on every problem (burned B near 37 GWd/t)."""


def core_data_path(n_assemblies):
    """Return the absolute path of the shipped data file of a core size, in ``toybwr/data/`` (B-4.2).

    Args:
        n_assemblies: the number of fuel assemblies in the full core: the int 240, 560 or 764.

    Returns:
        The absolute path of ``bwr_toy_data.json``, ``bwr_toy_data_560.json`` or
        ``bwr_toy_data_764.json`` next to ``DATA_PATH``.

    Raises:
        ToyBWRInputError: for any other value, a bool or a float included; the message lists 240, 560
            and 764.
    """
    if (not isinstance(n_assemblies, numbers.Integral) or isinstance(n_assemblies, (bool, np.bool_))
            or int(n_assemblies) not in _CORE_FILES):
        raise ToyBWRInputError(f"core_data_path(n_assemblies): n_assemblies must be 240, 560 or 764; "
                               f"got {n_assemblies!r}")
    return os.path.join(os.path.dirname(DATA_PATH), _CORE_FILES[int(n_assemblies)])


# ----------------------------------------------------------------------------
# Physics building blocks
# ----------------------------------------------------------------------------

def kinf_two_mode(E, k0, E_bo, k_peak, b):
    """Two-mode linear reactivity model: hot lattice k-inf at exposure E (GWd/t).

    Parameters are arrays broadcastable with E.  For E <= E_bo (burnable poison
    present) k-inf rises linearly from k0 to k_peak; after E_bo it declines
    linearly with slope b.  With E_bo = 0 (no poison) it is k0 - b*E.
    Returns an array shaped like E.

    No input checks; called on the hot path (SPEC-TECH-001 4.5).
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
        phi_i + (L^2/h^2) * sum_j (phi_i - phi_j) + b * n_out_i * phi_i = (kinf_i / k) phi_i
    with L^2 = D/sigma_a, the one-group diffusion area (not the migration area M^2, which is a
    two-group quantity).  Returns (A, node index array (n, 2)).

    Raises ToyBWRInputError for a mask that is not 2D bool with at least one True, or bad params
    (E-E10, SPEC-TECH-001 4.3).
    """
    checks.check_operator(mask, params)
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
    """Dominance ratio (second / first eigenvalue) of Ainv, i.e. of a uniform-k-inf core.

    No input checks; called on the hot path (SPEC-TECH-001 4.5).
    """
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

    Checks its inputs first (E-E09, SPEC-TECH-001 4.3) and raises ToyBWRInputError for a bad one;
    then runs ``_power_iteration``, whose arithmetic is frozen (SPEC-TECH-001 2.4), so the results
    are bit-identical to it.
    """
    checks.check_power_iteration(Ainv, kinf, phi0, tol, max_iter, beta)
    return _power_iteration(Ainv, kinf, phi0=phi0, tol=tol, max_iter=max_iter, beta=beta)


def _power_iteration(Ainv, kinf, phi0=None, tol=1e-7, max_iter=5000, beta=None):
    """The unchecked core of ``power_iteration``: the same arguments and results, no input checks.

    Internal callers (``solve_core`` and the importance solve in ``ToyBWR.__init__``) call it
    directly, because their inputs are valid by construction (SPEC-COMP-M4.3-CHECKS 4).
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
    """Standalone 2D one-group coarse-mesh finite-difference diffusion solve, one node per assembly.

    kinf_map: 2D array (nx, ny) of nodal k-inf, NaN where there is no fuel; or a
              3D array (P, nx, ny) of P maps with the same fuel layout.
    params:   dict with D (cm), sigma_a (1/cm), h (cm), albedo, symmetry
              (see ``build_operator``).
    Returns (keff, flux_map, power_map).  flux and power are normalized to mean 1
    over fuel nodes and are NaN outside the fuel.  keff is a float for a 2D
    input and a (P,) array for a 3D input.  Power is kinf*flux (sigma_a is the
    same in every node, so nu*Sigma_f is proportional to kinf).

    Checks its inputs first (E-E08, SPEC-TECH-001 4.3) and raises ToyBWRInputError for a bad one.
    """
    checks.check_solve_core(kinf_map, params, tol)
    K = np.asarray(kinf_map, float)
    single = K.ndim == 2
    K = K[None] if single else K
    mask = np.isfinite(K[0])
    A, nodes = build_operator(mask, params)
    Ainv = np.linalg.inv(A)
    kin = K[:, mask]
    keff, phi = _power_iteration(Ainv, kin, tol=tol, max_iter=20000)
    pw = phi * kin
    pw /= pw.mean(axis=1, keepdims=True)
    fl = np.full(K.shape, np.nan)
    pm = np.full(K.shape, np.nan)
    fl[:, mask] = phi
    pm[:, mask] = pw
    if single:
        return float(keff[0]), fl[0], pm[0]
    return keff, fl, pm


# ----------------------------------------------------------------------------
# The solver seam's methods (SPEC-TECH-001 2.4; SPEC-COMP-M4.4-STAMP 4.1, 4.2, 4.4)
# ----------------------------------------------------------------------------

#: Iteration cap of the solves of an evaluation: the default of ``power_iteration`` (STAMP 4.2).
_SEAM_MAX_ITER = 5000


def _cheb_v0(Ainv, kinf, phi0, tol, beta, max_iter=_SEAM_MAX_ITER):
    """Method ``"cheb-v0"`` of the seam: the Chebyshev branch of ``power_iteration``, copied.

    Every operation is the one of ``power_iteration(Ainv, kinf, phi0=phi0, tol=tol,
    max_iter=max_iter, beta=beta)`` in the same order, so keff and phi are bit-identical to it
    (STAMP 4.2). The copy exists only to report the rows that stop at the cap.

    Args:
        Ainv: (n, n) inverse loss matrix.  kinf: (P, n) nodal k-inf.  phi0: None or (P, n).
        tol: stop tolerance on the largest flux change (times n).  beta: the Chebyshev bound.
        max_iter: the iteration cap (keyword; 5000 in an evaluation). A test may bind a smaller one,
            for example with ``functools.partial`` (STAMP v1.1 4.5).

    Returns:
        (keff (P,), phi (P, n) normalised to mean 1, at_cap bool (P,)). A row is at its cap when the
        loop ended at ``max_iter`` rather than on the stop test and the row's own last flux change,
        ``abs(x - xold).max(axis=1) * n``, is not below ``tol`` (STAMP 4.4). All False when the stop
        test held.

    No input checks; called on the hot path (SPEC-TECH-001 4.5).
    """
    kinf = np.atleast_2d(np.asarray(kinf, float))
    n = kinf.shape[1]
    x = np.ones_like(kinf) / n if phi0 is None else phi0 / phi0.sum(axis=1, keepdims=True)

    def T(v):
        y = (v * kinf) @ Ainv
        return y / y.sum(axis=1, keepdims=True)

    g = 2.0 / (2.0 - beta)
    rho = beta / (2.0 - beta)
    xold, x = x, x + g * (T(x) - x)
    w = 1.0 / (1.0 - rho * rho / 2.0)
    it = 1
    at_cap = None
    while it < max_iter:
        for _ in range(4):
            xn = xold + w * (g * (T(x) - x) + x - xold)
            xold, x = x, xn
            w = 1.0 / (1.0 - rho * rho * w / 4.0)
            it += 1
        if np.abs(x - xold).max() * n < tol:
            break
    else:
        # the loop ended at the cap: the per-row test runs only here, so a normal solve pays nothing
        at_cap = np.abs(x - xold).max(axis=1) * n >= tol
    y = (x * kinf) @ Ainv
    k = y.sum(axis=1) / x.sum(axis=1)
    if at_cap is None:
        at_cap = np.zeros(len(k), bool)
    return k, x * n, at_cap


#: The seam's method table (STAMP v1.1 4.1). Entries are called as ``f(Ainv, kin, phi0, tol, beta)``
#: and return ``(keff, phi, at_cap)``. ``ToyBWR._solve`` looks the name up here at each call.
_SOLVERS = {"cheb-v0": _cheb_v0}
#: The method a new ``ToyBWR`` uses (copied to ``self._solver`` in ``__init__``).
_SOLVER = "cheb-v0"


# ----------------------------------------------------------------------------
# The core model
# ----------------------------------------------------------------------------

class ToyBWR:
    """Holds the geometry, operators and inventory, and evaluates loading patterns.

    Not thread-safe: one instance must not evaluate in two threads at once (the GA harness uses
    processes, SPEC-TECH-001 3.11); the seam's cap counter lives on the instance during an
    evaluation (SPEC-COMP-M4.4-STAMP 4.4).

    Version stamp (SPEC-TECH-001 5.2): ``data_path`` (absolute path the model was built from),
    ``data_sha256`` (the data hash at load, 5.3; a later change to ``lim``, which is
    ``data["limits"]``, does not change it), ``data_is_released`` and ``version`` (the identifier).
    Each result carries ``model_version``: ``version``, plus ``.modified`` when ``ctl`` or ``lim``
    differ from the loaded file (5.4). Other attributes changed by hand (fuel tables and so on) are
    not tracked.

    Fresh-type selection (SPEC-COMP-MC01-FUELLIB 3.3, 3.4; from 2.1.0): ``fresh_types`` (list of str,
    sorted) names the types that may be loaded fresh in this problem. ``types`` is the sorted list
    of the types the problem uses (a type index is an index into it); with no selection it is the
    data file's non-library types. With a selection, ``n_cand`` and the ``cand_*`` arrays describe
    the problem inventory (3.4) while ``data`` stays the loaded file.

    Control cells (SPEC-COMP-M4.13-CELLS 4): ``cell`` (n_pos,) is each position's cell, bladed or
    not, and ``n_cells`` the number of cells; ``cell_bladed`` (n_cells,) bool is True where the cell
    has a blade; ``cell_group`` (n_cells,) is the rod group of a bladed cell and -1 for an unbladed
    one; ``group_onehot`` (n_cells, n_groups) has zero rows for unbladed cells; ``cell_onehot`` and
    ``cell_size`` are as before.
    """

    def __init__(self, path=DATA_PATH, *, fresh_types=None):
        """Load the data file at ``path``, check it and precompute operators and tables.

        Args:
            path: the data file (JSON, SPEC-TECH-001 3.5); default ``DATA_PATH``.
            fresh_types: keyword only (SPEC-COMP-MC01-FUELLIB 3.3, 3.4). None (default) builds the
                default problem: the file's own inventory, ``types`` = the non-library fuel types.
                ``"all"`` or a list or tuple of fuel-type names builds a problem whose fresh
                candidates are F of each selected type (F = the file's number of fresh entries), at
                0 GWd/t, followed by the file's non-fresh entries; ``reference_pattern`` is then None
                and the identifier carries ``.types.<12 hex>``. If any chosen type is a library type, the
                problem depletes ``LIBRARY_N_STEPS`` steps instead of the file's ``cycle.n_steps``
                (decision #26).

        Raises:
            OSError: the file cannot be opened (E-L01).
            ToyBWRInputError: the file is not valid JSON (E-L02), breaks a load-time rule
                (E-L03 to E-L12, E-L16, E-L17, SPEC-TECH-001 4.2; E-L19, E-L20, the assembly
                loadings, SPEC-COMP-MC02-LOADINGS 3.4), the selection is bad (E-L18), or the problem
                breaks E-L13 to E-L15, in that order.
        """
        self._data_name = os.path.basename(path)          # message context (4.1)
        with open(path) as f:
            try:
                d = json.load(f)
            except json.JSONDecodeError as e:
                raise checks.json_error(self._data_name, e) from None
        checks.check_data(d, self._data_name)              # E-L03 to E-L12, before any derived value
        sel = checks.check_fresh_types(fresh_types, d, self._data_name)   # E-L18: None or sorted names
        self.data = d
        g = d["geometry"]
        if "quarter_row_lengths" in g:
            # explicit staircase outline: number of fuel nodes in each quarter-core row, from the
            # symmetry plane outward (used by the larger core variants); checked by E-L06
            rows = [int(r) for r in g["quarter_row_lengths"]]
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
        # control cells (SPEC-COMP-M4.13-CELLS 3, 4): blades centred on the core centre, so the
        # blocks are offset by cs // 2; the centre cell holds 1 quarter node, a plane cell 2
        cs = g["control_cell"]
        blk = np.stack([(self.nodes[:, 0] + cs // 2) // cs, (self.nodes[:, 1] + cs // 2) // cs], axis=1)
        _, self.cell = np.unique(blk[:, 0] * 1000 + blk[:, 1], return_inverse=True)
        self.n_cells = self.cell.max() + 1
        self.cell_onehot = np.eye(self.n_cells)[self.cell]            # (n_pos, n_cells)
        self.cell_size = self.cell_onehot.sum(axis=0)                  # nodes per cell in the quarter
        cell_blk = np.array([blk[self.cell == c][0] for c in range(self.n_cells)])
        # full-core assemblies per cell: a quarter node of the centre cell stands for 4 full-core
        # assemblies of that cell, of a plane cell for 2, of an interior cell for 1. Used only to
        # decide which cells have a blade; no weighting uses it (CELLS 5).
        mult = np.where((cell_blk == 0).all(axis=1), 4, np.where((cell_blk == 0).any(axis=1), 2, 1))
        self._cell_assemblies = (self.cell_size * mult).astype(int)
        self.cell_bladed = self._cell_assemblies == cs * cs           # (n_cells,) bool, public
        self._node_bladed = self.cell_bladed[self.cell]                # (n_pos,) bool
        # octant symmetry of the rod pattern: a bladed cell and its mirror image across the diagonal
        # form one rod group and always share one insertion fraction; unbladed cells are in no group
        lookup = {tuple(b_): c for c, b_ in enumerate(cell_blk)}
        mirror = np.array([lookup[(b_[1], b_[0])] for b_ in cell_blk])
        assert np.array_equal(self.cell_bladed, self.cell_bladed[mirror]), "blade set is not octant-symmetric"
        rep_ = np.minimum(np.arange(self.n_cells), mirror)
        keys = np.unique(rep_[self.cell_bladed])
        # -1 for an unbladed cell, so no ``cell_group[cell] == g`` test counts its nodes in a group
        self.cell_group = np.where(self.cell_bladed, np.searchsorted(keys, rep_), -1)
        self.n_groups = np.int64(len(keys))
        self.group_onehot = (self.cell_group[:, None] == np.arange(self.n_groups)[None, :]).astype(float)   # (n_cells, n_groups); zero rows for unbladed cells
        # first-order importance (flux^2 of a uniform cold core) for picking the stuck rod
        _, phi0 = _power_iteration(self.Ainv_cold, np.ones((1, self.n_pos)), tol=1e-12, max_iter=20000)
        self.importance = phi0[0] ** 2
        # fuel tables and the problem inventory (SPEC-COMP-MC01-FUELLIB 3.3, 3.4)
        ft = d["fuel_types"]
        inv = d["inventory"]
        if sel is None:
            # default problem: the file's inventory; library types are a menu only, so a file
            # without the key behaves as in 2.0.0
            self.types = sorted(t for t in ft if not ft[t].get("library", False))
            self.fresh_types = sorted({a["type"] for a in inv if a["batch"] == "fresh"})
        else:
            burned = [a for a in inv if a["batch"] != "fresh"]
            n_f = len(inv) - len(burned)                   # F: fresh candidates per selected type
            self.fresh_types = sel
            self.types = sorted(set(sel) | {a["type"] for a in burned})
            inv = [{"type": t, "exposure": 0.0, "batch": "fresh"} for t in sel for _ in range(n_f)] + burned
        self.tp = {k: np.array([ft[t][k] for t in self.types]) for k in
                   ("k0", "E_bo", "k_peak", "b", "cold_swing0", "cold_swing_slope", "cost_Musd")}
        self.n_cand = len(inv)
        self.cand_type = np.array([self.types.index(a["type"]) for a in inv])
        self.cand_E0 = np.array([a["exposure"] for a in inv], float)
        self.cand_batch = np.array([a["batch"] for a in inv])
        self.cand_fresh = self.cand_batch == "fresh"
        self.cand_cost = np.where(self.cand_fresh, self.tp["cost_Musd"][self.cand_type], 0.0)
        cy = d["cycle"]
        self.dE = cy["dE_step_GWd_t"]
        # decision #26 rule (a): a choice that holds a library type depletes LIBRARY_N_STEPS steps; otherwise the file's
        self.n_steps = LIBRARY_N_STEPS if sel is not None and any(ft[t].get("library") is True for t in sel) else cy["n_steps"]
        self.k_target = cy["k_target"]
        self.p_assy = cy["assembly_power_MWt"]
        self.efpd_per_gwdt = 1000.0 * cy["assembly_mass_tHM"] / self.p_assy
        self.target_E = cy["target_EFPD"] / self.efpd_per_gwdt
        self.lin_slope = cy["linear_slope_dk_per_GWd_t"]
        self.lim = d["limits"]
        self.ctl = dict(d["control"])
        ref = d.get("reference_pattern")
        # the reference loading names candidates of the file's own inventory, so a selected problem has none
        self.reference_pattern = None if ref is None or sel is not None else np.array(ref, int)
        self._selection = sel                               # None on the default problem (E-E12, identifier)
        self._validate()
        # version stamp (SPEC-COMP-M4.4-STAMP 3.2): after every check, because the canonical JSON
        # refuses NaN with a bare ValueError that E-L05 reports better
        self.data_path = os.path.abspath(path)
        self.data_sha256 = data_sha256(self.data)
        self.data_is_released = self.data_sha256 in RELEASED_DATA_SHA256.values()
        self.version = _identifier(self.data_sha256, self.data_is_released, sel)
        self._ctl0 = copy.deepcopy(self.ctl)
        self._lim0 = copy.deepcopy(self.lim)
        # solver seam (SPEC-COMP-M4.4-STAMP 4.1, 4.4)
        self._solver = _SOLVER
        self._cap_count = None

    def _validate(self):
        """Load-time rules that need derived values: E-L13 to E-L15 (SPEC-TECH-001 4.2).

        Every other load-time rule runs earlier, in ``checks.check_data``, so no condition is tested
        twice (SPEC-COMP-M4.3-CHECKS 3). The messages keep their v0 wording.

        Raises:
            ToyBWRInputError: fewer candidates than positions (E-L13), a bad reference pattern
                (E-L14), or k-inf that goes non-positive within a cycle (E-L15).
        """
        if self.n_cand < self.n_pos:
            raise ToyBWRInputError(f"inventory has {self.n_cand} candidates, fewer than the {self.n_pos} core positions")
        rp = self.reference_pattern
        if rp is not None and (rp.shape != (self.n_pos,) or rp.min() < 0 or rp.max() >= self.n_cand
                               or len(np.unique(rp)) != self.n_pos):
            raise ToyBWRInputError("reference_pattern must list n_pos distinct candidate ids, one per position")
        kmin = self.kinf_hot(self.cand_type, self.cand_E0 + self.n_steps * self.dE * 3).min()
        if kmin <= 0:
            raise ToyBWRInputError("k-inf curves go non-positive within the exposure range of a cycle")

    def _solve(self, which, kin, phi0=None, tol=1e-6, *, rows=None):
        """The solver seam: one eigenvalue solve of an evaluation (SPEC-TECH-001 2.4; STAMP 4.1).

        Args:
            which: "hot" (``Ainv_hot``, ``beta_hot``) or "cold" (``Ainv_cold``, ``beta_cold``).
            kin: (P, n_pos) nodal k-inf of the rows to solve.
            phi0: optional (P, n_pos) warm start.
            tol: stop tolerance (1e-6 in an evaluation).
            rows: keyword only, private: int (P,) rows of the evaluation that these rows are, for
                the cap count; None means 0..P-1.

        Returns:
            (keff (P,), phi (P, n_pos)) with phi normalised to mean 1, as ``power_iteration``.

        Raises:
            ValueError: ``self._solver`` names no method of ``_SOLVERS`` (the message lists them),
                or ``which`` is neither "hot" nor "cold".

        The method is looked up in ``_SOLVERS`` at each call, so a patch of the table entry or of
        ``ToyBWR._solve`` reaches every call site (STAMP v1.1 4.1, 4.5). While an evaluation runs
        (``self._cap_count`` is not None), each row at its iteration cap adds 1 to its loading's
        count (STAMP 4.4). No input checks; called on the hot path (SPEC-TECH-001 4.5).
        """
        method = _SOLVERS.get(self._solver)
        if method is None:
            raise ValueError(f"unknown solve method {self._solver!r}; known methods: {', '.join(sorted(_SOLVERS))}")
        if which == "hot":
            Ainv, beta = self.Ainv_hot, self.beta_hot
        elif which == "cold":
            Ainv, beta = self.Ainv_cold, self.beta_cold
        else:
            raise ValueError(f"which must be 'hot' or 'cold'; got {which!r}")
        k, phi, at_cap = method(Ainv, kin, phi0, tol, beta)
        if self._cap_count is not None and at_cap.any():
            r = np.arange(len(at_cap)) if rows is None else np.asarray(rows)
            np.add.at(self._cap_count, r[at_cap], 1)
        return k, phi

    def _finish_diagnostics(self, keff, keff_rod, cap_count):
        """The work done once at the end of an evaluation (STAMP 3.3, 5): the F-0023 B keys and the
        result's ``model_version``. Kept in one method so CALC-004 can time it alone.

        Args:
            keff, keff_rod: (P, S+1) all-rods-out and rodded hot k-eff of the evaluation.
            cap_count: int64 (P,) seam solves at their cap per loading.

        Returns:
            {"n_solve_unconverged": cap_count, "search_converged": bool (P, S+1),
            "model_version": str}. ``search_converged`` is True where the state needs no rods
            (keff <= k_crit + tol) or its rod search ended within ``search_tol_dk`` of ``k_crit``,
            and all True with control disabled; ``k_crit`` and the tolerance are read from ``ctl`` as
            it is during the call. ``model_version`` gets ``.modified`` when ``ctl`` or ``lim``
            differ from the copies taken at load (5.4).
        """
        ctl = self.ctl
        if ctl["enabled"]:
            kc, tol = ctl["k_crit"], ctl["search_tol_dk"]
            sc = (keff <= kc + tol) | (np.abs(keff_rod - kc) <= tol)
        else:
            sc = np.ones(keff.shape, bool)
        mv = self.version + (".modified" if (ctl != self._ctl0 or self.lim != self._lim0) else "")
        return dict(n_solve_unconverged=cap_count, search_converged=sc, model_version=mv)

    def _ctx(self, call):
        """The message context of a method call, e.g. ``ToyBWR.decode(keys) [bwr_toy_data.json]`` (4.1)."""
        return f"ToyBWR.{call} [{self._data_name}]"

    # -- encoding -----------------------------------------------------------
    def decode(self, keys):
        """Decode the real vectors ``keys`` (P, n_cand) into loading patterns (P, n_pos) of candidate ids per position.

        The input is an encoding of a loading as a real vector, for optimizers that search a
        continuous space: one value in [0, 1] per candidate bundle.  P is the number of loadings
        in the batch, 1 or more.

        The candidate with the smallest value goes to the first position of the
        fixed centre-outward order, and so on; the remaining candidates are not loaded.

        A 1D ``keys`` of length n_cand is a batch of one and gives (1, n_pos) (F-0022 A).
        Raises ToyBWRInputError for keys that are not numbers, of the wrong shape, empty or not
        finite (E-E01); values outside [0, 1] are allowed (E-E02).
        """
        keys = checks.as_keys(keys, self.n_cand, self._ctx("decode(keys)"))
        ranked = np.argsort(keys, axis=1, kind="stable")[:, : self.n_pos]
        pat = np.empty_like(ranked)
        pat[:, self.order] = ranked
        return pat

    def encode(self, pattern):
        """Encode a loading pattern (n_pos,) of candidate ids as a real vector (n_cand,) that decodes to it.

        The result is an encoding of a loading as a real vector, for optimizers that search a
        continuous space; ``decode`` maps it back to the same pattern.

        Raises ToyBWRInputError for a pattern that is not n_pos distinct integer candidate ids (E-E03).
        """
        pattern = checks.as_pattern(pattern, self.n_pos, self.n_cand, self._ctx("encode(pattern)"))
        keys = np.full(self.n_cand, 0.99)
        unused = np.setdiff1d(np.arange(self.n_cand), pattern)
        keys[unused] = np.linspace(0.6, 0.99, len(unused))
        keys[pattern[self.order]] = np.linspace(0.01, 0.5, self.n_pos)
        return keys

    def reference_keys(self):
        """Return the reference loading pattern of the data file as a real vector (n_cand,).

        The result is an encoding of a loading as a real vector, for optimizers that search a
        continuous space (see ``encode``); ``decode`` maps it back to the reference pattern.
        Raises ToyBWRInputError (a ValueError) if the model was built with fresh_types (the
        reference loading belongs to the default problem, SPEC-COMP-MC01-FUELLIB 3.3), or if the
        data file has no reference_pattern.
        """
        if self._selection is not None:
            raise ToyBWRInputError("this model was built with fresh_types and has no reference_pattern; "
                                   "the reference loading belongs to the default problem")
        if self.reference_pattern is None:
            raise ToyBWRInputError("the data file has no reference_pattern")
        return self.encode(self.reference_pattern)

    def fuel_loadings(self, types=None):
        """Return the assembly loadings of fuel types of the data file (SPEC-COMP-MC02-LOADINGS 3.5).

        The loadings are the file's stored ``u235_kg_per_m`` and ``gd2o3_kg_per_m``: U-235 and Gd2O3
        in kg per metre of active fuel height of one assembly, on the file's ``loading_basis`` (read
        it as ``data["loading_basis"]``). No physics reads them.

        Args:
            types: None (default) for every fuel type of the data file (all 42 in the shipped
                files), whatever ``fresh_types`` the model was built with; or a list or tuple of
                fuel-type names. Duplicates give one entry; an empty list gives ``{}``.

        Returns:
            ``{name: {"u235_kg_per_m": float, "gd2o3_kg_per_m": float}}``, names sorted, values the
            stored file values as Python floats. New dicts on every call: changing them changes
            nothing in the model.

        Raises:
            ToyBWRInputError: E-E13, ``types`` is a str, another kind than a list or tuple, holds a
                non-str element or an unknown name; then E-E14, the data file has no assembly
                loadings (no ``loading_basis``; data files before 2.2.0 have none).
        """
        ctx = self._ctx("fuel_loadings(types)")
        ft = self.data["fuel_types"]
        names = checks.as_fuel_type_names(types, ft, ctx)                  # E-E13
        if "loading_basis" not in self.data:                                # E-E14
            raise ToyBWRInputError(f"{ctx}: the data file has no assembly loadings (no loading_basis); data "
                                   f"files before 2.2.0 have none")
        return {t: {k: float(ft[t][k]) for k in checks.LOADING_KEYS} for t in names}

    # -- physics ------------------------------------------------------------
    def kinf_hot(self, t, E):
        """Hot k-inf of fuel type index t at exposure E (arrays of the same shape).

        No input checks; called on the hot path (SPEC-TECH-001 4.5).
        """
        return kinf_two_mode(E, self.tp["k0"][t], self.tp["E_bo"][t], self.tp["k_peak"][t], self.tp["b"][t])

    def kinf_cold(self, t, E):
        """Cold (unrodded) k-inf of fuel type t at exposure E.

        No input checks; called on the hot path (SPEC-TECH-001 4.5).
        """
        return self.kinf_hot(t, E) + self.tp["cold_swing0"][t] - self.tp["cold_swing_slope"][t] * E

    def rod_fraction(self, x, rank):
        """Node rod-insertion fractions for rod-search parameters x (P,) and rod-group keys rank (P, n_groups).

        A rod group is a bladed control cell and its mirror image across the core diagonal (octant
        symmetry); both get the same fraction. The nodes of unbladed cells get 0 whatever x and rank
        are (SPEC-COMP-M4.13-CELLS 4 item 1).

        mode "sequence": rank is the cell's place in the rod order (0 = first in) and the
        cell fraction is clip(x - rank, 0, 1), so x = 2.4 means the first two cells fully inserted
        and the third 40 % inserted.  mode "ceiling": rank is the cell's all-rods-out power over the
        hottest cell's power (p in (0, 1]) and the cell fraction is clip((p - 1 + x) / width, 0, 1):
        x sets a power ceiling, and every cell above it is rodded in proportion to its excess, so the
        hottest cells are rodded first and deepest.  Returns (P, n_pos).
        P is the number of loadings in the batch, 1 or more.

        No input checks; called on the hot path (SPEC-TECH-001 4.5).
        """
        if self.ctl["mode"] == "sequence":
            f = np.clip(x[:, None] - rank, 0.0, 1.0)
        else:
            f = np.clip((rank - 1.0 + x[:, None]) / self.ctl["ceiling_width"], 0.0, 1.0)
        # cell_group is -1 on unbladed cells; the mask makes sure that index never leaks a fraction
        return f[:, self.cell_group][:, self.cell] * self._node_bladed

    def haling_shape(self, t, E0, n_iter=60, damp=0.1):
        """Haling target power shape (P, n_pos), mean 1, for fuel types t and BOC exposures E0.

        The Haling shape is the power shape that, held constant over the whole cycle, reproduces
        itself as the all-rods-out shape at the end of the cycle (target exposure): p = shape of
        k-inf(E0 + p * E_target).  Found by damped fixed-point iteration from a flat shape.
        P is the number of loadings in the batch, 1 or more.

        No input checks; called on the hot path (SPEC-TECH-001 4.5).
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

        Rod groups (a bladed control cell and its mirror image across the diagonal, octant symmetry;
        unbladed cells are in no group and their nodes enter no key, SPEC-COMP-M4.13-CELLS 4) are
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

        No input checks; called on the hot path (SPEC-TECH-001 4.5).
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

        No input checks; called on the hot path (SPEC-TECH-001 4.5).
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
        1 or more; a 1D ``pat`` of length n_pos is a batch of one (F-0022 A).  The state arrays
        have shape (P, n_steps + 1) (``keff``, ``keff_rod``, ``rod_x``, ``search_converged``) and
        (P, n_steps + 1, n_pos) (``rpf_states``, ``E_states``); ``n_steps`` is the problem's window
        (SPEC-COMP-MC01-FUELLIB 3.4.1).

        Raises ToyBWRInputError for ids that are not integers, of the wrong shape, an empty batch,
        an id outside the inventory, or a candidate loaded twice in one loading (E-E04).
        """
        pat = checks.as_patterns(pat, self.n_pos, self.n_cand, self._ctx("evaluate_patterns(pat)"))
        # the fuel types and exposures built from valid candidate ids are valid by construction, so
        # the unchecked core is called directly (SPEC-COMP-M4.3-CHECKS 4)
        return self._evaluate_loading(self.cand_type[pat], self.cand_E0[pat], None,
                                      self.cand_cost[pat].sum(axis=1), self.cand_fresh[pat].sum(axis=1))

    def evaluate_loading(self, t, E0, fresh=None, cost=None, n_fresh=None):
        """Run the cycle model for loadings given per position.  Returns a dict of results.

        Checks the inputs first (E-E05 to E-E07, SPEC-TECH-001 4.3) and raises ToyBWRInputError for
        a bad one; then runs ``_evaluate_loading``. A single loading may be given as 1D arrays
        (``t``, ``E0``, ``fresh`` of shape (n_pos,), ``cost`` and ``n_fresh`` scalars or (1,)); it is
        a batch of one, and every result keeps its batch axis (F-0022 A).

        P is the number of loadings in the batch, 1 or more.
        t:  (P, n_pos) fuel-type index per position (index into ``self.types``).
        E0: (P, n_pos) BOC exposure per position (GWd/t).
        fresh: optional (P, n_pos) bool, True where the bundle is fresh; used for the fresh-fuel cost
               and count when cost / n_fresh are not given (default: no fresh bundles). On a problem
               built with a selection, a fresh position must hold a type of ``fresh_types`` (E-E12).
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
        From 1.0.0 also (SPEC-TECH-001 3.4): model_version (str, the identifier, with ``.modified``
        when ``ctl`` or ``lim`` were changed after loading); n_solve_unconverged (int64 (P,), solves
        of each loading that stopped at the iteration cap); search_converged (bool (P, steps+1),
        whether each state's rod search ended within ``search_tol_dk`` of ``k_crit``). A loading with
        n_solve_unconverged > 0 or a False in search_converged has numbers that rest on an
        unconverged solve or search.
        From 2.2.0 also (SPEC-COMP-MC02-EXTRAP 3.5): L_extrapolated (bool (P,), True when hot k-eff is
        still at or above k_target at the last state, so L_efpd was extrapolated past the window, with
        no upper limit; ``_cycle_length``); L_extrap_efpd (float (P,), how far past the last state
        L_efpd reaches, EFPD; 0.0 where not extrapolated).
        """
        t, E0, fresh, cost, n_fresh = checks.as_loading(
            t, E0, fresh, cost, n_fresh, n_pos=self.n_pos, types=self.types, kinf_hot=self.kinf_hot,
            kinf_cold=self.kinf_cold, ctx=lambda arg: self._ctx(f"evaluate_loading({arg})"),
            fresh_types=self._selection)
        return self._evaluate_loading(t, E0, fresh, cost, n_fresh)

    def _evaluate_loading(self, t, E0, fresh, cost, n_fresh):
        """The unchecked core of ``evaluate_loading`` (SPEC-COMP-M4.3-CHECKS 4).

        P is the number of loadings in the batch, 1 or more; n_pos is the number of core positions.

        Args:
            t: int (P, n_pos) fuel-type indexes.  E0: float (P, n_pos) BOC exposures, GWd/t.
            fresh: None or bool (P, n_pos).  cost, n_fresh: None or (P,) arrays.

        Returns:
            The result dict of ``evaluate_loading``.

        No input checks: the callers (``evaluate_loading`` after its checks, ``evaluate_patterns``)
        pass valid batch arrays.

        The seam counts solves at their cap into ``self._cap_count`` during the call; it is set back
        to None at the end, also on an error (STAMP 4.4).
        """
        self._cap_count = np.zeros(len(t), np.int64)
        try:
            r = self._cycle(t, E0, fresh, cost, n_fresh)
            r.update(self._finish_diagnostics(r["keff"], r["keff_rod"], self._cap_count))
        finally:
            self._cap_count = None
        return r

    def _cycle(self, t, E0, fresh, cost, n_fresh):
        """The cycle model of ``_evaluate_loading`` (the v0 body of ``evaluate_loading``, unchanged).

        P is the number of loadings in the batch, 1 or more; n_pos is the number of core positions.

        Args:
            t: int (P, n_pos) fuel-type indexes.  E0: float (P, n_pos) BOC exposures, GWd/t.
            fresh: None or bool (P, n_pos).  cost, n_fresh: None or (P,) arrays; when either is None,
                it is computed from ``fresh`` (no fresh fuel when ``fresh`` is None too).

        Returns:
            The result dict of ``evaluate_loading`` without the diagnostic keys and ``model_version``,
            which ``_evaluate_loading`` adds through ``_finish_diagnostics``.

        Raises:
            Nothing of its own; numpy errors on arrays of the wrong shape or dtype.

        No input checks; called on the hot path (SPEC-TECH-001 4.5).
        """
        P = len(t)
        if cost is None or n_fresh is None:
            fr = np.zeros(t.shape, bool) if fresh is None else fresh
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
        # the cycle length was extrapolated past the last state (the "end" case of _cycle_length);
        # how far, in EFPD (SPEC-COMP-MC02-EXTRAP 3.5)
        ext = keff[:, -1] >= self.k_target
        # cold shutdown margin at BOC with the highest-worth rod stuck out, minus R. Only bladed
        # nodes are rodded cold, and only a bladed cell can be stuck; a stuck quarter-core cell is the
        # symmetric set of its blades (SPEC-COMP-M4.13-CELLS 4 items 3 and 4)
        kc = self.kinf_cold(t, E0)
        rodded = kc - lim["rod_worth_dk_inf"] * self._node_bladed
        score = (kc * self.importance) @ self.cell_onehot        # (P, n_cells) first-order worth estimate
        score[:, ~self.cell_bladed] = -np.inf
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
                    n_lim=n_lim, E_states=E_states, E_target=self._exposure_at_target(E_states),
                    L_extrapolated=ext,
                    L_extrap_efpd=np.where(ext, (L - S * self.dE) * self.efpd_per_gwdt, 0.0))

    def _exposure_at_target(self, E_states):
        """Nodal exposures (P, n_pos) when the core-average exposure gain reaches the target.

        The core-average gain over one depletion step is dE (the rodded shapes have mean 1), so the
        target lies a fixed fraction of the way between two states; the nodal exposures are
        interpolated linearly between those states (or extrapolated with the last step if the
        target lies past the last state).  P is the number of loadings in the batch, 1 or more.

        No input checks; called on the hot path (SPEC-TECH-001 4.5).
        """
        S = E_states.shape[1] - 1
        j = min(int(np.floor(self.target_E / self.dE + 1e-12)), S - 1)
        w = self.target_E / self.dE - j
        return E_states[:, j] + w * (E_states[:, j + 1] - E_states[:, j])

    def _cycle_length(self, keff):
        """Core-average cycle exposure (GWd/t) where hot k-eff falls to k_target.

        Uses the last state with k >= k_target and interpolates linearly to the
        next state.  If k-eff is still at or above k_target at the last state (n_steps * dE), the
        length is extrapolated past the window with no upper limit, in two segments
        (SPEC-COMP-MC02-EXTRAP 3.2; decision #33): up to two extra steps with the last step's slope
        (floored at -1e-4 per GWd/t), exactly as in 2.1.0, whose cap was (n_steps + 2) * dE; beyond
        that, the excess k-eff left at that point is extrapolated with the steeper of the last step's
        slope and the linear-reactivity slope ``lin_slope``.  A length below the old cap is therefore
        the 2.1.0 value bit for bit, and one that reached it is now at least the cap, finite and
        growing with k-eff at the last state.  If k-eff never reaches k_target, the length
        is extrapolated back from the peak with the linear-reactivity slope
        (it can be negative, so the shortfall keeps a gradient).

        Args:
            keff: hot all-rods-out k-eff per state, (P, n_steps + 1).

        Returns:
            The cycle length of each loading, GWd/t, (P,).

        No input checks; called on the hot path (SPEC-TECH-001 4.5).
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
                slope = np.minimum((keff[r, -1] - keff[r, -2]) / self.dE, -1e-4)   # 2.1.0, unchanged
                d = (keff[r, -1] - self.k_target) / -slope                         # 2.1.0 distance past the last state
                # past the old cap (Ex[-1] + 2 dE): the rest of the excess, at the steeper of the
                # last step's slope and the LRM slope (SPEC-COMP-MC02-EXTRAP 3.2)
                past = 2 * self.dE + np.maximum(keff[r, -1] - self.k_target + 2 * self.dE * slope, 0.0) \
                    / np.maximum(-slope, self.lin_slope)
                L[r] = Ex[-1] + np.where(d >= 2 * self.dE, past, d)
            else:
                jp = np.argmax(keff[r], axis=1)
                L[r] = Ex[jp] - (self.k_target - keff[r, jp]) / self.lin_slope
        return L
