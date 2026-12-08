# Appendix A. `toybwr/model.py`, lines 1–327

The module text, the data paths, the physics functions and the solver seam.

- Version 2.1.0, commit `517b1d2` (`517b1d25e3184fc943817240bf1b6d7611914ed1`).
- SHA-256 of the whole file `toybwr/model.py` at the commit: `953590a2eeec988d4d4b985de26878cf18a82cc3cfd131412d36e68093e38a55`.
- Lines 1 to 327 of 1007.

This listing is exact for version 2.1.0 (commit `517b1d2`).  It is generated from that commit by `make_listings.py` and is regenerated for any later version; do not edit it by hand.  Comments in the source cite the developers' internal design records by identifier; those records are not part of this document.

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
  61  
  62  def core_data_path(n_assemblies):
  63      """Return the absolute path of the shipped data file of a core size, in ``toybwr/data/`` (B-4.2).
  64  
  65      Args:
  66          n_assemblies: the number of fuel assemblies in the full core: the int 240, 560 or 764.
  67  
  68      Returns:
  69          The absolute path of ``bwr_toy_data.json``, ``bwr_toy_data_560.json`` or
  70          ``bwr_toy_data_764.json`` next to ``DATA_PATH``.
  71  
  72      Raises:
  73          ToyBWRInputError: for any other value, a bool or a float included; the message lists 240, 560
  74              and 764.
  75      """
  76      if (not isinstance(n_assemblies, numbers.Integral) or isinstance(n_assemblies, (bool, np.bool_))
  77              or int(n_assemblies) not in _CORE_FILES):
  78          raise ToyBWRInputError(f"core_data_path(n_assemblies): n_assemblies must be 240, 560 or 764; "
  79                                 f"got {n_assemblies!r}")
  80      return os.path.join(os.path.dirname(DATA_PATH), _CORE_FILES[int(n_assemblies)])
  81  
  82  
  83  # ----------------------------------------------------------------------------
  84  # Physics building blocks
  85  # ----------------------------------------------------------------------------
  86  
  87  def kinf_two_mode(E, k0, E_bo, k_peak, b):
  88      """Two-mode linear reactivity model: hot lattice k-inf at exposure E (GWd/t).
  89  
  90      Parameters are arrays broadcastable with E.  For E <= E_bo (burnable poison
  91      present) k-inf rises linearly from k0 to k_peak; after E_bo it declines
  92      linearly with slope b.  With E_bo = 0 (no poison) it is k0 - b*E.
  93      Returns an array shaped like E.
  94  
  95      No input checks; called on the hot path (SPEC-TECH-001 4.5).
  96      """
  97      E = np.asarray(E, float)
  98      E_bo = np.asarray(E_bo, float)
  99      rise = np.where(E_bo > 0, (k_peak - k0) / np.where(E_bo > 0, E_bo, 1.0), 0.0)
 100      early = k0 + rise * E
 101      late = k_peak - b * (E - E_bo)
 102      return np.where(E <= E_bo, early, late)
 103  
 104  
 105  def _albedo_coeff(D, sigma_a, h, albedo):
 106      """Normalized leakage coefficient of one outer face (divided by sigma_a*h^2).
 107  
 108      Uses the partial-current albedo condition J = phi_s*(1-a)/(2(1+a)) with a
 109      half-node diffusion term from the node centre to the surface.  albedo = 1
 110      is reflective (no leakage), albedo = 0 is vacuum (Marshak).
 111      """
 112      g = (1.0 - albedo) / (2.0 * (1.0 + albedo))
 113      d = 2.0 * D / h
 114      j_over_phi = d * g / (d + g) if g > 0 else 0.0
 115      return j_over_phi / (sigma_a * h)
 116  
 117  
 118  def build_operator(mask, params):
 119      """Build the one-group loss matrix A for the fuel nodes of ``mask``.
 120  
 121      mask:   2D bool array, True where there is fuel.
 122      params: dict with D (cm), sigma_a (1/cm), h (node width, cm), albedo (outer
 123              boundary, 1 = reflective, 0 = vacuum) and symmetry ("quarter": the
 124              low-index row and column edges are mirror-symmetry planes with zero
 125              current; "none": every edge is an outer boundary).
 126      The node balance, divided by sigma_a*h^2, is
 127          phi_i + (L^2/h^2) * sum_j (phi_i - phi_j) + b * n_out_i * phi_i = (kinf_i / k) phi_i
 128      with L^2 = D/sigma_a, the one-group diffusion area (not the migration area M^2, which is a
 129      two-group quantity).  Returns (A, node index array (n, 2)).
 130  
 131      Raises ToyBWRInputError for a mask that is not 2D bool with at least one True, or bad params
 132      (E-E10, SPEC-TECH-001 4.3).
 133      """
 134      checks.check_operator(mask, params)
 135      D, sa, h = params["D"], params["sigma_a"], params["h"]
 136      sym = params.get("symmetry", "quarter")
 137      nodes = np.argwhere(mask)
 138      idx = -np.ones(mask.shape, int)
 139      idx[tuple(nodes.T)] = np.arange(len(nodes))
 140      c = D / (sa * h * h)
 141      bcoef = _albedo_coeff(D, sa, h, params["albedo"])
 142      A = np.eye(len(nodes))
 143      nx, ny = mask.shape
 144      for k, (i, j) in enumerate(nodes):
 145          for di, dj in ((-1, 0), (1, 0), (0, -1), (0, 1)):
 146              ii, jj = i + di, j + dj
 147              if 0 <= ii < nx and 0 <= jj < ny and mask[ii, jj]:
 148                  A[k, k] += c
 149                  A[k, idx[ii, jj]] -= c
 150              elif sym == "quarter" and ((di == -1 and i == 0) or (dj == -1 and j == 0)):
 151                  pass  # mirror-symmetry plane: zero net current
 152              else:
 153                  A[k, k] += bcoef
 154      return A, nodes
 155  
 156  
 157  def dominance_estimate(Ainv):
 158      """Dominance ratio (second / first eigenvalue) of Ainv, i.e. of a uniform-k-inf core.
 159  
 160      No input checks; called on the hot path (SPEC-TECH-001 4.5).
 161      """
 162      w = np.sort(np.linalg.eigvalsh(Ainv))[::-1]
 163      return float(w[1] / w[0]) if len(w) > 1 else 0.0
 164  
 165  
 166  def power_iteration(Ainv, kinf, phi0=None, tol=1e-7, max_iter=5000, beta=None):
 167      """Fundamental mode of A phi = (1/k) diag(kinf) phi, batched over rows.
 168  
 169      Ainv:  (n, n) inverse loss matrix (symmetric).  kinf: (P, n) nodal k-inf.
 170      phi0:  optional (P, n) starting flux (warm start).
 171      beta:  assumed upper bound of the dominance ratio for Chebyshev
 172             acceleration of the power method; None = plain power method.
 173      Iterates until the largest change of the mean-1 flux between two
 174      iterations is below tol.  Returns (keff (P,), phi (P, n)) with phi
 175      normalized to mean 1 over the nodes.
 176  
 177      Checks its inputs first (E-E09, SPEC-TECH-001 4.3) and raises ToyBWRInputError for a bad one;
 178      then runs ``_power_iteration``, whose arithmetic is frozen (SPEC-TECH-001 2.4), so the results
 179      are bit-identical to it.
 180      """
 181      checks.check_power_iteration(Ainv, kinf, phi0, tol, max_iter, beta)
 182      return _power_iteration(Ainv, kinf, phi0=phi0, tol=tol, max_iter=max_iter, beta=beta)
 183  
 184  
 185  def _power_iteration(Ainv, kinf, phi0=None, tol=1e-7, max_iter=5000, beta=None):
 186      """The unchecked core of ``power_iteration``: the same arguments and results, no input checks.
 187  
 188      Internal callers (``solve_core`` and the importance solve in ``ToyBWR.__init__``) call it
 189      directly, because their inputs are valid by construction (SPEC-COMP-M4.3-CHECKS 4).
 190      """
 191      kinf = np.atleast_2d(np.asarray(kinf, float))
 192      n = kinf.shape[1]
 193      x = np.ones_like(kinf) / n if phi0 is None else phi0 / phi0.sum(axis=1, keepdims=True)
 194  
 195      def T(v):
 196          y = (v * kinf) @ Ainv
 197          return y / y.sum(axis=1, keepdims=True)
 198  
 199      if beta is None:
 200          for it in range(max_iter):
 201              xn = T(x)
 202              done = np.abs(xn - x).max() * n < tol
 203              x = xn
 204              if done:
 205                  break
 206      else:
 207          # Chebyshev semi-iterative acceleration for error modes with ratios in [0, beta]
 208          g = 2.0 / (2.0 - beta)
 209          rho = beta / (2.0 - beta)
 210          xold, x = x, x + g * (T(x) - x)
 211          w = 1.0 / (1.0 - rho * rho / 2.0)
 212          it = 1
 213          while it < max_iter:
 214              for _ in range(4):
 215                  xn = xold + w * (g * (T(x) - x) + x - xold)
 216                  xold, x = x, xn
 217                  w = 1.0 / (1.0 - rho * rho * w / 4.0)
 218                  it += 1
 219              if np.abs(x - xold).max() * n < tol:
 220                  break
 221      y = (x * kinf) @ Ainv
 222      k = y.sum(axis=1) / x.sum(axis=1)
 223      return k, x * n
 224  
 225  
 226  def solve_core(kinf_map, params, tol=1e-10):
 227      """Standalone 2D one-group coarse-mesh finite-difference diffusion solve, one node per assembly.
 228  
 229      kinf_map: 2D array (nx, ny) of nodal k-inf, NaN where there is no fuel; or a
 230                3D array (P, nx, ny) of P maps with the same fuel layout.
 231      params:   dict with D (cm), sigma_a (1/cm), h (cm), albedo, symmetry
 232                (see ``build_operator``).
 233      Returns (keff, flux_map, power_map).  flux and power are normalized to mean 1
 234      over fuel nodes and are NaN outside the fuel.  keff is a float for a 2D
 235      input and a (P,) array for a 3D input.  Power is kinf*flux (sigma_a is the
 236      same in every node, so nu*Sigma_f is proportional to kinf).
 237  
 238      Checks its inputs first (E-E08, SPEC-TECH-001 4.3) and raises ToyBWRInputError for a bad one.
 239      """
 240      checks.check_solve_core(kinf_map, params, tol)
 241      K = np.asarray(kinf_map, float)
 242      single = K.ndim == 2
 243      K = K[None] if single else K
 244      mask = np.isfinite(K[0])
 245      A, nodes = build_operator(mask, params)
 246      Ainv = np.linalg.inv(A)
 247      kin = K[:, mask]
 248      keff, phi = _power_iteration(Ainv, kin, tol=tol, max_iter=20000)
 249      pw = phi * kin
 250      pw /= pw.mean(axis=1, keepdims=True)
 251      fl = np.full(K.shape, np.nan)
 252      pm = np.full(K.shape, np.nan)
 253      fl[:, mask] = phi
 254      pm[:, mask] = pw
 255      if single:
 256          return float(keff[0]), fl[0], pm[0]
 257      return keff, fl, pm
 258  
 259  
 260  # ----------------------------------------------------------------------------
 261  # The solver seam's methods (SPEC-TECH-001 2.4; SPEC-COMP-M4.4-STAMP 4.1, 4.2, 4.4)
 262  # ----------------------------------------------------------------------------
 263  
 264  #: Iteration cap of the solves of an evaluation: the default of ``power_iteration`` (STAMP 4.2).
 265  _SEAM_MAX_ITER = 5000
 266  
 267  
 268  def _cheb_v0(Ainv, kinf, phi0, tol, beta, max_iter=_SEAM_MAX_ITER):
 269      """Method ``"cheb-v0"`` of the seam: the Chebyshev branch of ``power_iteration``, copied.
 270  
 271      Every operation is the one of ``power_iteration(Ainv, kinf, phi0=phi0, tol=tol,
 272      max_iter=max_iter, beta=beta)`` in the same order, so keff and phi are bit-identical to it
 273      (STAMP 4.2). The copy exists only to report the rows that stop at the cap.
 274  
 275      Args:
 276          Ainv: (n, n) inverse loss matrix.  kinf: (P, n) nodal k-inf.  phi0: None or (P, n).
 277          tol: stop tolerance on the largest flux change (times n).  beta: the Chebyshev bound.
 278          max_iter: the iteration cap (keyword; 5000 in an evaluation). A test may bind a smaller one,
 279              for example with ``functools.partial`` (STAMP v1.1 4.5).
 280  
 281      Returns:
 282          (keff (P,), phi (P, n) normalised to mean 1, at_cap bool (P,)). A row is at its cap when the
 283          loop ended at ``max_iter`` rather than on the stop test and the row's own last flux change,
 284          ``abs(x - xold).max(axis=1) * n``, is not below ``tol`` (STAMP 4.4). All False when the stop
 285          test held.
 286  
 287      No input checks; called on the hot path (SPEC-TECH-001 4.5).
 288      """
 289      kinf = np.atleast_2d(np.asarray(kinf, float))
 290      n = kinf.shape[1]
 291      x = np.ones_like(kinf) / n if phi0 is None else phi0 / phi0.sum(axis=1, keepdims=True)
 292  
 293      def T(v):
 294          y = (v * kinf) @ Ainv
 295          return y / y.sum(axis=1, keepdims=True)
 296  
 297      g = 2.0 / (2.0 - beta)
 298      rho = beta / (2.0 - beta)
 299      xold, x = x, x + g * (T(x) - x)
 300      w = 1.0 / (1.0 - rho * rho / 2.0)
 301      it = 1
 302      at_cap = None
 303      while it < max_iter:
 304          for _ in range(4):
 305              xn = xold + w * (g * (T(x) - x) + x - xold)
 306              xold, x = x, xn
 307              w = 1.0 / (1.0 - rho * rho * w / 4.0)
 308              it += 1
 309          if np.abs(x - xold).max() * n < tol:
 310              break
 311      else:
 312          # the loop ended at the cap: the per-row test runs only here, so a normal solve pays nothing
 313          at_cap = np.abs(x - xold).max(axis=1) * n >= tol
 314      y = (x * kinf) @ Ainv
 315      k = y.sum(axis=1) / x.sum(axis=1)
 316      if at_cap is None:
 317          at_cap = np.zeros(len(k), bool)
 318      return k, x * n, at_cap
 319  
 320  
 321  #: The seam's method table (STAMP v1.1 4.1). Entries are called as ``f(Ainv, kin, phi0, tol, beta)``
 322  #: and return ``(keff, phi, at_cap)``. ``ToyBWR._solve`` looks the name up here at each call.
 323  _SOLVERS = {"cheb-v0": _cheb_v0}
 324  #: The method a new ``ToyBWR`` uses (copied to ``self._solver`` in ``__init__``).
 325  _SOLVER = "cheb-v0"
 326  
 327  
````
