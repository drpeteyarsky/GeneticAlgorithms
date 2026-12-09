# Appendix A. `toybwr/model.py`, lines 1–332

The module text, the data paths, the physics functions and the solver seam.

- Version 2.2.0, commit `56387cb` (`56387cb5943600fa8f157bd597e81aa8e42cc649`).
- SHA-256 of the whole file `toybwr/model.py` at the commit: `69c9962d3b1d5dc656979004061371093b4a651d640f6939a8d2e09e80111423`.
- Lines 1 to 332 of 1076.

This listing is exact for version 2.2.0 (commit `56387cb`).  It is generated from that commit by `make_listings.py` and is regenerated for any later version; do not edit it by hand.  Comments in the source cite the developers' internal design records by identifier; those records are not part of this document.

````{.listing}
   1  """Toy BWR core model: physics functions and the class ``ToyBWR``.
   2  
   3  A cheap surrogate of a BWR reload design, vectorised over a batch of loadings (P loadings per call,
   4  P = 1 or more):
   5  
   6  * a quarter core (mirror symmetry); the outline is given by ``geometry.quarter_row_lengths`` in the
   7    data file (240, 560 and 764 assemblies in the shipped files in ``toybwr/data/``);
   8  * a candidate inventory of fresh and burned assemblies, larger than the number of positions;
   9  * an encoding of a loading as a real vector in [0, 1]^n_cand (``decode``, ``encode``), for
  10    optimizers that search a continuous space; loadings can also be given directly as candidate ids
  11    (``evaluate_patterns``) or as fuel types and exposures (``evaluate_loading``);
  12  * a two-mode linear reactivity model for nodal k-inf against exposure;
  13  * a one-group, 2D coarse-mesh finite-difference diffusion solve, one node per assembly
  14    (``solve_core``), for k-eff and the radial flux and power;
  15  * a hot control-rod treatment (a critical search at each depletion state), a few depletion steps,
  16    the cycle length, the peak bundle power ratio and the cold shutdown margin with a stuck rod.
  17  
  18  Control cells (SPEC-COMP-M4.13-CELLS 3, 4; from 2.0.0-dev.2): the blades are centred on the core
  19  centre, so with cs = ``geometry.control_cell`` the cell of quarter-core node (i, j) has block
  20  ((i + cs // 2) // cs, (j + cs // 2) // cs). In the quarter core the centre cell holds 1 node, a cell on
  21  a symmetry plane 2 and an interior cell 4. A cell has a blade (``cell_bladed``) only if it holds cs * cs
  22  assemblies in the full core; the nodes of the other (edge) cells are never rodded, hot or cold, and
  23  never stuck.
  24  
  25  Nothing here builds a model or reads a data file at import time, and the module keeps no state
  26  between calls. ``DATA_PATH`` names the model's own 240-assembly data file.
  27  
  28  The physics is the code of the former ``bwr_toy`` module, moved without change (SPEC-TECH-001 2.1,
  29  9.1). From 1.0.0 the public entry points check their inputs first (SPEC-TECH-001 4;
  30  ``toybwr/checks.py``) and then call an unchecked core that holds the unchanged arithmetic:
  31  ``power_iteration`` calls ``_power_iteration``, and ``evaluate_loading`` and ``evaluate_patterns``
  32  call ``ToyBWR._evaluate_loading`` (SPEC-COMP-M4.3-CHECKS 4). Internal callers call the cores
  33  directly, so valid internal data is not checked twice.
  34  
  35  Errors: the constructor raises ``OSError`` for a missing file and ``ToyBWRInputError`` (a
  36  ``ValueError``) for a malformed data file; the checked entry points raise ``ToyBWRInputError`` for a
  37  bad argument. The functions of SPEC-TECH-001 4.5 are not checked.
  38  
  39  Solver seam (SPEC-TECH-001 2.4; SPEC-COMP-M4.4-STAMP 4): every eigenvalue solve of an evaluation goes
  40  through ``ToyBWR._solve``, which looks its method up at each call in the private table ``_SOLVERS``
  41  (``"cheb-v0"``: a private copy of the Chebyshev branch of ``power_iteration``, bit-identical to it)
  42  and counts the solves that stop at their iteration cap. Public ``power_iteration``, ``solve_core`` and
  43  the importance solve in ``ToyBWR.__init__`` do not use the seam.
  44  """
  45  import copy
  46  import json
  47  import numbers
  48  import os
  49  
  50  import numpy as np
  51  
  52  from . import checks
  53  from .checks import ToyBWRInputError
  54  from .version import RELEASED_DATA_SHA256, _identifier, data_sha256
  55  
  56  DATA_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "bwr_toy_data.json")
  57  
  58  #: Base names of the shipped data files by core size (B-4.2).
  59  _CORE_FILES = {240: "bwr_toy_data.json", 560: "bwr_toy_data_560.json", 764: "bwr_toy_data_764.json"}
  60  
  61  LIBRARY_N_STEPS = 11
  62  """Depletion steps of a problem whose chosen fresh types include a library type (decision #26, rule (a)).
  63  Basis: CALC-019. 11 resolves the cycle length on every one- and two-type choice measured and passes
  64  E-L15 with margin 0.12; E-L15 fires from 13 on every problem (burned B near 37 GWd/t)."""
  65  
  66  
  67  def core_data_path(n_assemblies):
  68      """Return the absolute path of the shipped data file of a core size, in ``toybwr/data/`` (B-4.2).
  69  
  70      Args:
  71          n_assemblies: the number of fuel assemblies in the full core: the int 240, 560 or 764.
  72  
  73      Returns:
  74          The absolute path of ``bwr_toy_data.json``, ``bwr_toy_data_560.json`` or
  75          ``bwr_toy_data_764.json`` next to ``DATA_PATH``.
  76  
  77      Raises:
  78          ToyBWRInputError: for any other value, a bool or a float included; the message lists 240, 560
  79              and 764.
  80      """
  81      if (not isinstance(n_assemblies, numbers.Integral) or isinstance(n_assemblies, (bool, np.bool_))
  82              or int(n_assemblies) not in _CORE_FILES):
  83          raise ToyBWRInputError(f"core_data_path(n_assemblies): n_assemblies must be 240, 560 or 764; "
  84                                 f"got {n_assemblies!r}")
  85      return os.path.join(os.path.dirname(DATA_PATH), _CORE_FILES[int(n_assemblies)])
  86  
  87  
  88  # ----------------------------------------------------------------------------
  89  # Physics building blocks
  90  # ----------------------------------------------------------------------------
  91  
  92  def kinf_two_mode(E, k0, E_bo, k_peak, b):
  93      """Two-mode linear reactivity model: hot lattice k-inf at exposure E (GWd/t).
  94  
  95      Parameters are arrays broadcastable with E.  For E <= E_bo (burnable poison
  96      present) k-inf rises linearly from k0 to k_peak; after E_bo it declines
  97      linearly with slope b.  With E_bo = 0 (no poison) it is k0 - b*E.
  98      Returns an array shaped like E.
  99  
 100      No input checks; called on the hot path (SPEC-TECH-001 4.5).
 101      """
 102      E = np.asarray(E, float)
 103      E_bo = np.asarray(E_bo, float)
 104      rise = np.where(E_bo > 0, (k_peak - k0) / np.where(E_bo > 0, E_bo, 1.0), 0.0)
 105      early = k0 + rise * E
 106      late = k_peak - b * (E - E_bo)
 107      return np.where(E <= E_bo, early, late)
 108  
 109  
 110  def _albedo_coeff(D, sigma_a, h, albedo):
 111      """Normalized leakage coefficient of one outer face (divided by sigma_a*h^2).
 112  
 113      Uses the partial-current albedo condition J = phi_s*(1-a)/(2(1+a)) with a
 114      half-node diffusion term from the node centre to the surface.  albedo = 1
 115      is reflective (no leakage), albedo = 0 is vacuum (Marshak).
 116      """
 117      g = (1.0 - albedo) / (2.0 * (1.0 + albedo))
 118      d = 2.0 * D / h
 119      j_over_phi = d * g / (d + g) if g > 0 else 0.0
 120      return j_over_phi / (sigma_a * h)
 121  
 122  
 123  def build_operator(mask, params):
 124      """Build the one-group loss matrix A for the fuel nodes of ``mask``.
 125  
 126      mask:   2D bool array, True where there is fuel.
 127      params: dict with D (cm), sigma_a (1/cm), h (node width, cm), albedo (outer
 128              boundary, 1 = reflective, 0 = vacuum) and symmetry ("quarter": the
 129              low-index row and column edges are mirror-symmetry planes with zero
 130              current; "none": every edge is an outer boundary).
 131      The node balance, divided by sigma_a*h^2, is
 132          phi_i + (L^2/h^2) * sum_j (phi_i - phi_j) + b * n_out_i * phi_i = (kinf_i / k) phi_i
 133      with L^2 = D/sigma_a, the one-group diffusion area (not the migration area M^2, which is a
 134      two-group quantity).  Returns (A, node index array (n, 2)).
 135  
 136      Raises ToyBWRInputError for a mask that is not 2D bool with at least one True, or bad params
 137      (E-E10, SPEC-TECH-001 4.3).
 138      """
 139      checks.check_operator(mask, params)
 140      D, sa, h = params["D"], params["sigma_a"], params["h"]
 141      sym = params.get("symmetry", "quarter")
 142      nodes = np.argwhere(mask)
 143      idx = -np.ones(mask.shape, int)
 144      idx[tuple(nodes.T)] = np.arange(len(nodes))
 145      c = D / (sa * h * h)
 146      bcoef = _albedo_coeff(D, sa, h, params["albedo"])
 147      A = np.eye(len(nodes))
 148      nx, ny = mask.shape
 149      for k, (i, j) in enumerate(nodes):
 150          for di, dj in ((-1, 0), (1, 0), (0, -1), (0, 1)):
 151              ii, jj = i + di, j + dj
 152              if 0 <= ii < nx and 0 <= jj < ny and mask[ii, jj]:
 153                  A[k, k] += c
 154                  A[k, idx[ii, jj]] -= c
 155              elif sym == "quarter" and ((di == -1 and i == 0) or (dj == -1 and j == 0)):
 156                  pass  # mirror-symmetry plane: zero net current
 157              else:
 158                  A[k, k] += bcoef
 159      return A, nodes
 160  
 161  
 162  def dominance_estimate(Ainv):
 163      """Dominance ratio (second / first eigenvalue) of Ainv, i.e. of a uniform-k-inf core.
 164  
 165      No input checks; called on the hot path (SPEC-TECH-001 4.5).
 166      """
 167      w = np.sort(np.linalg.eigvalsh(Ainv))[::-1]
 168      return float(w[1] / w[0]) if len(w) > 1 else 0.0
 169  
 170  
 171  def power_iteration(Ainv, kinf, phi0=None, tol=1e-7, max_iter=5000, beta=None):
 172      """Fundamental mode of A phi = (1/k) diag(kinf) phi, batched over rows.
 173  
 174      Ainv:  (n, n) inverse loss matrix (symmetric).  kinf: (P, n) nodal k-inf.
 175      phi0:  optional (P, n) starting flux (warm start).
 176      beta:  assumed upper bound of the dominance ratio for Chebyshev
 177             acceleration of the power method; None = plain power method.
 178      Iterates until the largest change of the mean-1 flux between two
 179      iterations is below tol.  Returns (keff (P,), phi (P, n)) with phi
 180      normalized to mean 1 over the nodes.
 181  
 182      Checks its inputs first (E-E09, SPEC-TECH-001 4.3) and raises ToyBWRInputError for a bad one;
 183      then runs ``_power_iteration``, whose arithmetic is frozen (SPEC-TECH-001 2.4), so the results
 184      are bit-identical to it.
 185      """
 186      checks.check_power_iteration(Ainv, kinf, phi0, tol, max_iter, beta)
 187      return _power_iteration(Ainv, kinf, phi0=phi0, tol=tol, max_iter=max_iter, beta=beta)
 188  
 189  
 190  def _power_iteration(Ainv, kinf, phi0=None, tol=1e-7, max_iter=5000, beta=None):
 191      """The unchecked core of ``power_iteration``: the same arguments and results, no input checks.
 192  
 193      Internal callers (``solve_core`` and the importance solve in ``ToyBWR.__init__``) call it
 194      directly, because their inputs are valid by construction (SPEC-COMP-M4.3-CHECKS 4).
 195      """
 196      kinf = np.atleast_2d(np.asarray(kinf, float))
 197      n = kinf.shape[1]
 198      x = np.ones_like(kinf) / n if phi0 is None else phi0 / phi0.sum(axis=1, keepdims=True)
 199  
 200      def T(v):
 201          y = (v * kinf) @ Ainv
 202          return y / y.sum(axis=1, keepdims=True)
 203  
 204      if beta is None:
 205          for it in range(max_iter):
 206              xn = T(x)
 207              done = np.abs(xn - x).max() * n < tol
 208              x = xn
 209              if done:
 210                  break
 211      else:
 212          # Chebyshev semi-iterative acceleration for error modes with ratios in [0, beta]
 213          g = 2.0 / (2.0 - beta)
 214          rho = beta / (2.0 - beta)
 215          xold, x = x, x + g * (T(x) - x)
 216          w = 1.0 / (1.0 - rho * rho / 2.0)
 217          it = 1
 218          while it < max_iter:
 219              for _ in range(4):
 220                  xn = xold + w * (g * (T(x) - x) + x - xold)
 221                  xold, x = x, xn
 222                  w = 1.0 / (1.0 - rho * rho * w / 4.0)
 223                  it += 1
 224              if np.abs(x - xold).max() * n < tol:
 225                  break
 226      y = (x * kinf) @ Ainv
 227      k = y.sum(axis=1) / x.sum(axis=1)
 228      return k, x * n
 229  
 230  
 231  def solve_core(kinf_map, params, tol=1e-10):
 232      """Standalone 2D one-group coarse-mesh finite-difference diffusion solve, one node per assembly.
 233  
 234      kinf_map: 2D array (nx, ny) of nodal k-inf, NaN where there is no fuel; or a
 235                3D array (P, nx, ny) of P maps with the same fuel layout.
 236      params:   dict with D (cm), sigma_a (1/cm), h (cm), albedo, symmetry
 237                (see ``build_operator``).
 238      Returns (keff, flux_map, power_map).  flux and power are normalized to mean 1
 239      over fuel nodes and are NaN outside the fuel.  keff is a float for a 2D
 240      input and a (P,) array for a 3D input.  Power is kinf*flux (sigma_a is the
 241      same in every node, so nu*Sigma_f is proportional to kinf).
 242  
 243      Checks its inputs first (E-E08, SPEC-TECH-001 4.3) and raises ToyBWRInputError for a bad one.
 244      """
 245      checks.check_solve_core(kinf_map, params, tol)
 246      K = np.asarray(kinf_map, float)
 247      single = K.ndim == 2
 248      K = K[None] if single else K
 249      mask = np.isfinite(K[0])
 250      A, nodes = build_operator(mask, params)
 251      Ainv = np.linalg.inv(A)
 252      kin = K[:, mask]
 253      keff, phi = _power_iteration(Ainv, kin, tol=tol, max_iter=20000)
 254      pw = phi * kin
 255      pw /= pw.mean(axis=1, keepdims=True)
 256      fl = np.full(K.shape, np.nan)
 257      pm = np.full(K.shape, np.nan)
 258      fl[:, mask] = phi
 259      pm[:, mask] = pw
 260      if single:
 261          return float(keff[0]), fl[0], pm[0]
 262      return keff, fl, pm
 263  
 264  
 265  # ----------------------------------------------------------------------------
 266  # The solver seam's methods (SPEC-TECH-001 2.4; SPEC-COMP-M4.4-STAMP 4.1, 4.2, 4.4)
 267  # ----------------------------------------------------------------------------
 268  
 269  #: Iteration cap of the solves of an evaluation: the default of ``power_iteration`` (STAMP 4.2).
 270  _SEAM_MAX_ITER = 5000
 271  
 272  
 273  def _cheb_v0(Ainv, kinf, phi0, tol, beta, max_iter=_SEAM_MAX_ITER):
 274      """Method ``"cheb-v0"`` of the seam: the Chebyshev branch of ``power_iteration``, copied.
 275  
 276      Every operation is the one of ``power_iteration(Ainv, kinf, phi0=phi0, tol=tol,
 277      max_iter=max_iter, beta=beta)`` in the same order, so keff and phi are bit-identical to it
 278      (STAMP 4.2). The copy exists only to report the rows that stop at the cap.
 279  
 280      Args:
 281          Ainv: (n, n) inverse loss matrix.  kinf: (P, n) nodal k-inf.  phi0: None or (P, n).
 282          tol: stop tolerance on the largest flux change (times n).  beta: the Chebyshev bound.
 283          max_iter: the iteration cap (keyword; 5000 in an evaluation). A test may bind a smaller one,
 284              for example with ``functools.partial`` (STAMP v1.1 4.5).
 285  
 286      Returns:
 287          (keff (P,), phi (P, n) normalised to mean 1, at_cap bool (P,)). A row is at its cap when the
 288          loop ended at ``max_iter`` rather than on the stop test and the row's own last flux change,
 289          ``abs(x - xold).max(axis=1) * n``, is not below ``tol`` (STAMP 4.4). All False when the stop
 290          test held.
 291  
 292      No input checks; called on the hot path (SPEC-TECH-001 4.5).
 293      """
 294      kinf = np.atleast_2d(np.asarray(kinf, float))
 295      n = kinf.shape[1]
 296      x = np.ones_like(kinf) / n if phi0 is None else phi0 / phi0.sum(axis=1, keepdims=True)
 297  
 298      def T(v):
 299          y = (v * kinf) @ Ainv
 300          return y / y.sum(axis=1, keepdims=True)
 301  
 302      g = 2.0 / (2.0 - beta)
 303      rho = beta / (2.0 - beta)
 304      xold, x = x, x + g * (T(x) - x)
 305      w = 1.0 / (1.0 - rho * rho / 2.0)
 306      it = 1
 307      at_cap = None
 308      while it < max_iter:
 309          for _ in range(4):
 310              xn = xold + w * (g * (T(x) - x) + x - xold)
 311              xold, x = x, xn
 312              w = 1.0 / (1.0 - rho * rho * w / 4.0)
 313              it += 1
 314          if np.abs(x - xold).max() * n < tol:
 315              break
 316      else:
 317          # the loop ended at the cap: the per-row test runs only here, so a normal solve pays nothing
 318          at_cap = np.abs(x - xold).max(axis=1) * n >= tol
 319      y = (x * kinf) @ Ainv
 320      k = y.sum(axis=1) / x.sum(axis=1)
 321      if at_cap is None:
 322          at_cap = np.zeros(len(k), bool)
 323      return k, x * n, at_cap
 324  
 325  
 326  #: The seam's method table (STAMP v1.1 4.1). Entries are called as ``f(Ainv, kin, phi0, tol, beta)``
 327  #: and return ``(keff, phi, at_cap)``. ``ToyBWR._solve`` looks the name up here at each call.
 328  _SOLVERS = {"cheb-v0": _cheb_v0}
 329  #: The method a new ``ToyBWR`` uses (copied to ``self._solver`` in ``__init__``).
 330  _SOLVER = "cheb-v0"
 331  
 332  
````
