# Appendix B. `toybwr/model.py`, lines 333–1020

The class `ToyBWR`, from the banner comment before it to the end of the file.

- Version 2.1.0, commit `c3b975a` (`c3b975a26c0c4b2bae5da761a1bc9027dd80c9f7`).
- SHA-256 of the whole file `toybwr/model.py` at the commit: `f71f28653be8eb38e18749f2faf049b4aeb32dbfc62dce71a05a26656d80d50a`.
- Lines 333 to 1020 of 1020.

This listing is exact for version 2.1.0 (commit `c3b975a`).  It is generated from that commit by `make_listings.py` and is regenerated for any later version; do not edit it by hand.  Comments in the source cite the developers' internal design records by identifier; those records are not part of this document.

````{.listing}
 333  # ----------------------------------------------------------------------------
 334  # The core model
 335  # ----------------------------------------------------------------------------
 336  
 337  class ToyBWR:
 338      """Holds the geometry, operators and inventory, and evaluates loading patterns.
 339  
 340      Not thread-safe: one instance must not evaluate in two threads at once (the GA harness uses
 341      processes, SPEC-TECH-001 3.11); the seam's cap counter lives on the instance during an
 342      evaluation (SPEC-COMP-M4.4-STAMP 4.4).
 343  
 344      Version stamp (SPEC-TECH-001 5.2): ``data_path`` (absolute path the model was built from),
 345      ``data_sha256`` (the data hash at load, 5.3; a later change to ``lim``, which is
 346      ``data["limits"]``, does not change it), ``data_is_released`` and ``version`` (the identifier).
 347      Each result carries ``model_version``: ``version``, plus ``.modified`` when ``ctl`` or ``lim``
 348      differ from the loaded file (5.4). Other attributes changed by hand (fuel tables and so on) are
 349      not tracked.
 350  
 351      Fresh-type selection (SPEC-COMP-MC01-FUELLIB 3.3, 3.4; from 2.1.0): ``fresh_types`` (list of str,
 352      sorted) names the types that may be loaded fresh in this problem. ``types`` is the sorted list
 353      of the types the problem uses (a type index is an index into it); with no selection it is the
 354      data file's non-library types. With a selection, ``n_cand`` and the ``cand_*`` arrays describe
 355      the problem inventory (3.4) while ``data`` stays the loaded file.
 356  
 357      Control cells (SPEC-COMP-M4.13-CELLS 4): ``cell`` (n_pos,) is each position's cell, bladed or
 358      not, and ``n_cells`` the number of cells; ``cell_bladed`` (n_cells,) bool is True where the cell
 359      has a blade; ``cell_group`` (n_cells,) is the rod group of a bladed cell and -1 for an unbladed
 360      one; ``group_onehot`` (n_cells, n_groups) has zero rows for unbladed cells; ``cell_onehot`` and
 361      ``cell_size`` are as before.
 362      """
 363  
 364      def __init__(self, path=DATA_PATH, *, fresh_types=None):
 365          """Load the data file at ``path``, check it and precompute operators and tables.
 366  
 367          Args:
 368              path: the data file (JSON, SPEC-TECH-001 3.5); default ``DATA_PATH``.
 369              fresh_types: keyword only (SPEC-COMP-MC01-FUELLIB 3.3, 3.4). None (default) builds the
 370                  default problem: the file's own inventory, ``types`` = the non-library fuel types.
 371                  ``"all"`` or a list or tuple of fuel-type names builds a problem whose fresh
 372                  candidates are F of each selected type (F = the file's number of fresh entries), at
 373                  0 GWd/t, followed by the file's non-fresh entries; ``reference_pattern`` is then None
 374                  and the identifier carries ``.types.<12 hex>``. If any chosen type is a library type, the
 375                  problem depletes ``LIBRARY_N_STEPS`` steps instead of the file's ``cycle.n_steps``
 376                  (decision #26).
 377  
 378          Raises:
 379              OSError: the file cannot be opened (E-L01).
 380              ToyBWRInputError: the file is not valid JSON (E-L02), breaks a load-time rule
 381                  (E-L03 to E-L12, E-L16, E-L17, SPEC-TECH-001 4.2), the selection is bad (E-L18), or
 382                  the problem breaks E-L13 to E-L15, in that order.
 383          """
 384          self._data_name = os.path.basename(path)          # message context (4.1)
 385          with open(path) as f:
 386              try:
 387                  d = json.load(f)
 388              except json.JSONDecodeError as e:
 389                  raise checks.json_error(self._data_name, e) from None
 390          checks.check_data(d, self._data_name)              # E-L03 to E-L12, before any derived value
 391          sel = checks.check_fresh_types(fresh_types, d, self._data_name)   # E-L18: None or sorted names
 392          self.data = d
 393          g = d["geometry"]
 394          if "quarter_row_lengths" in g:
 395              # explicit staircase outline: number of fuel nodes in each quarter-core row, from the
 396              # symmetry plane outward (used by the larger core variants); checked by E-L06
 397              rows = [int(r) for r in g["quarter_row_lengths"]]
 398              n = max(len(rows), rows[0])
 399              self.mask = np.zeros((n, n), bool)
 400              for i, r in enumerate(rows):
 401                  self.mask[i, :r] = True
 402          else:
 403              n, R = g["quarter_grid"], g["core_radius_nodes"]
 404              ii, jj = np.meshgrid(np.arange(n), np.arange(n), indexing="ij")
 405              self.mask = (ii + 0.5) ** 2 + (jj + 0.5) ** 2 <= R * R
 406          self.h = g["node_width_cm"]
 407          hot, cold = d["diffusion"]["hot"], d["diffusion"]["cold"]
 408          self.hot = dict(D=hot["D_cm"], sigma_a=hot["sigma_a_per_cm"], h=self.h, albedo=hot["albedo"], symmetry="quarter")
 409          self.cold = dict(D=cold["D_cm"], sigma_a=cold["sigma_a_per_cm"], h=self.h, albedo=cold["albedo"], symmetry="quarter")
 410          A_h, self.nodes = build_operator(self.mask, self.hot)
 411          A_c, _ = build_operator(self.mask, self.cold)
 412          self.Ainv_hot, self.Ainv_cold = np.linalg.inv(A_h), np.linalg.inv(A_c)
 413          # Chebyshev bounds: uniform-core dominance ratio plus a margin for heterogeneous loadings
 414          self.beta_hot = min(0.995, dominance_estimate(self.Ainv_hot) + 0.03)
 415          self.beta_cold = min(0.995, dominance_estimate(self.Ainv_cold) + 0.03)
 416          self.n_pos = len(self.nodes)
 417          # fixed loading order: positions from the core centre outward
 418          r = np.hypot(self.nodes[:, 0] + 0.5, self.nodes[:, 1] + 0.5)
 419          self.order = np.lexsort((self.nodes[:, 1], self.nodes[:, 0], np.round(r, 6)))
 420          # control cells (SPEC-COMP-M4.13-CELLS 3, 4): blades centred on the core centre, so the
 421          # blocks are offset by cs // 2; the centre cell holds 1 quarter node, a plane cell 2
 422          cs = g["control_cell"]
 423          blk = np.stack([(self.nodes[:, 0] + cs // 2) // cs, (self.nodes[:, 1] + cs // 2) // cs], axis=1)
 424          _, self.cell = np.unique(blk[:, 0] * 1000 + blk[:, 1], return_inverse=True)
 425          self.n_cells = self.cell.max() + 1
 426          self.cell_onehot = np.eye(self.n_cells)[self.cell]            # (n_pos, n_cells)
 427          self.cell_size = self.cell_onehot.sum(axis=0)                  # nodes per cell in the quarter
 428          cell_blk = np.array([blk[self.cell == c][0] for c in range(self.n_cells)])
 429          # full-core assemblies per cell: a quarter node of the centre cell stands for 4 full-core
 430          # assemblies of that cell, of a plane cell for 2, of an interior cell for 1. Used only to
 431          # decide which cells have a blade; no weighting uses it (CELLS 5).
 432          mult = np.where((cell_blk == 0).all(axis=1), 4, np.where((cell_blk == 0).any(axis=1), 2, 1))
 433          self._cell_assemblies = (self.cell_size * mult).astype(int)
 434          self.cell_bladed = self._cell_assemblies == cs * cs           # (n_cells,) bool, public
 435          self._node_bladed = self.cell_bladed[self.cell]                # (n_pos,) bool
 436          # octant symmetry of the rod pattern: a bladed cell and its mirror image across the diagonal
 437          # form one rod group and always share one insertion fraction; unbladed cells are in no group
 438          lookup = {tuple(b_): c for c, b_ in enumerate(cell_blk)}
 439          mirror = np.array([lookup[(b_[1], b_[0])] for b_ in cell_blk])
 440          assert np.array_equal(self.cell_bladed, self.cell_bladed[mirror]), "blade set is not octant-symmetric"
 441          rep_ = np.minimum(np.arange(self.n_cells), mirror)
 442          keys = np.unique(rep_[self.cell_bladed])
 443          # -1 for an unbladed cell, so no ``cell_group[cell] == g`` test counts its nodes in a group
 444          self.cell_group = np.where(self.cell_bladed, np.searchsorted(keys, rep_), -1)
 445          self.n_groups = np.int64(len(keys))
 446          self.group_onehot = (self.cell_group[:, None] == np.arange(self.n_groups)[None, :]).astype(float)   # (n_cells, n_groups); zero rows for unbladed cells
 447          # first-order importance (flux^2 of a uniform cold core) for picking the stuck rod
 448          _, phi0 = _power_iteration(self.Ainv_cold, np.ones((1, self.n_pos)), tol=1e-12, max_iter=20000)
 449          self.importance = phi0[0] ** 2
 450          # fuel tables and the problem inventory (SPEC-COMP-MC01-FUELLIB 3.3, 3.4)
 451          ft = d["fuel_types"]
 452          inv = d["inventory"]
 453          if sel is None:
 454              # default problem: the file's inventory; library types are a menu only, so a file
 455              # without the key behaves as in 2.0.0
 456              self.types = sorted(t for t in ft if not ft[t].get("library", False))
 457              self.fresh_types = sorted({a["type"] for a in inv if a["batch"] == "fresh"})
 458          else:
 459              burned = [a for a in inv if a["batch"] != "fresh"]
 460              n_f = len(inv) - len(burned)                   # F: fresh candidates per selected type
 461              self.fresh_types = sel
 462              self.types = sorted(set(sel) | {a["type"] for a in burned})
 463              inv = [{"type": t, "exposure": 0.0, "batch": "fresh"} for t in sel for _ in range(n_f)] + burned
 464          self.tp = {k: np.array([ft[t][k] for t in self.types]) for k in
 465                     ("k0", "E_bo", "k_peak", "b", "cold_swing0", "cold_swing_slope", "cost_Musd")}
 466          self.n_cand = len(inv)
 467          self.cand_type = np.array([self.types.index(a["type"]) for a in inv])
 468          self.cand_E0 = np.array([a["exposure"] for a in inv], float)
 469          self.cand_batch = np.array([a["batch"] for a in inv])
 470          self.cand_fresh = self.cand_batch == "fresh"
 471          self.cand_cost = np.where(self.cand_fresh, self.tp["cost_Musd"][self.cand_type], 0.0)
 472          cy = d["cycle"]
 473          self.dE = cy["dE_step_GWd_t"]
 474          # decision #26 rule (a): a choice that holds a library type depletes LIBRARY_N_STEPS steps; otherwise the file's
 475          self.n_steps = LIBRARY_N_STEPS if sel is not None and any(ft[t].get("library") is True for t in sel) else cy["n_steps"]
 476          self.k_target = cy["k_target"]
 477          self.p_assy = cy["assembly_power_MWt"]
 478          self.efpd_per_gwdt = 1000.0 * cy["assembly_mass_tHM"] / self.p_assy
 479          self.target_E = cy["target_EFPD"] / self.efpd_per_gwdt
 480          self.lin_slope = cy["linear_slope_dk_per_GWd_t"]
 481          self.lim = d["limits"]
 482          self.ctl = dict(d["control"])
 483          ref = d.get("reference_pattern")
 484          # the reference loading names candidates of the file's own inventory, so a selected problem has none
 485          self.reference_pattern = None if ref is None or sel is not None else np.array(ref, int)
 486          self._selection = sel                               # None on the default problem (E-E12, identifier)
 487          self._validate()
 488          # version stamp (SPEC-COMP-M4.4-STAMP 3.2): after every check, because the canonical JSON
 489          # refuses NaN with a bare ValueError that E-L05 reports better
 490          self.data_path = os.path.abspath(path)
 491          self.data_sha256 = data_sha256(self.data)
 492          self.data_is_released = self.data_sha256 in RELEASED_DATA_SHA256.values()
 493          self.version = _identifier(self.data_sha256, self.data_is_released, sel)
 494          self._ctl0 = copy.deepcopy(self.ctl)
 495          self._lim0 = copy.deepcopy(self.lim)
 496          # solver seam (SPEC-COMP-M4.4-STAMP 4.1, 4.4)
 497          self._solver = _SOLVER
 498          self._cap_count = None
 499  
 500      def _validate(self):
 501          """Load-time rules that need derived values: E-L13 to E-L15 (SPEC-TECH-001 4.2).
 502  
 503          Every other load-time rule runs earlier, in ``checks.check_data``, so no condition is tested
 504          twice (SPEC-COMP-M4.3-CHECKS 3). The messages keep their v0 wording.
 505  
 506          Raises:
 507              ToyBWRInputError: fewer candidates than positions (E-L13), a bad reference pattern
 508                  (E-L14), or k-inf that goes non-positive within a cycle (E-L15).
 509          """
 510          if self.n_cand < self.n_pos:
 511              raise ToyBWRInputError(f"inventory has {self.n_cand} candidates, fewer than the {self.n_pos} core positions")
 512          rp = self.reference_pattern
 513          if rp is not None and (rp.shape != (self.n_pos,) or rp.min() < 0 or rp.max() >= self.n_cand
 514                                 or len(np.unique(rp)) != self.n_pos):
 515              raise ToyBWRInputError("reference_pattern must list n_pos distinct candidate ids, one per position")
 516          kmin = self.kinf_hot(self.cand_type, self.cand_E0 + self.n_steps * self.dE * 3).min()
 517          if kmin <= 0:
 518              raise ToyBWRInputError("k-inf curves go non-positive within the exposure range of a cycle")
 519  
 520      def _solve(self, which, kin, phi0=None, tol=1e-6, *, rows=None):
 521          """The solver seam: one eigenvalue solve of an evaluation (SPEC-TECH-001 2.4; STAMP 4.1).
 522  
 523          Args:
 524              which: "hot" (``Ainv_hot``, ``beta_hot``) or "cold" (``Ainv_cold``, ``beta_cold``).
 525              kin: (P, n_pos) nodal k-inf of the rows to solve.
 526              phi0: optional (P, n_pos) warm start.
 527              tol: stop tolerance (1e-6 in an evaluation).
 528              rows: keyword only, private: int (P,) rows of the evaluation that these rows are, for
 529                  the cap count; None means 0..P-1.
 530  
 531          Returns:
 532              (keff (P,), phi (P, n_pos)) with phi normalised to mean 1, as ``power_iteration``.
 533  
 534          Raises:
 535              ValueError: ``self._solver`` names no method of ``_SOLVERS`` (the message lists them),
 536                  or ``which`` is neither "hot" nor "cold".
 537  
 538          The method is looked up in ``_SOLVERS`` at each call, so a patch of the table entry or of
 539          ``ToyBWR._solve`` reaches every call site (STAMP v1.1 4.1, 4.5). While an evaluation runs
 540          (``self._cap_count`` is not None), each row at its iteration cap adds 1 to its loading's
 541          count (STAMP 4.4). No input checks; called on the hot path (SPEC-TECH-001 4.5).
 542          """
 543          method = _SOLVERS.get(self._solver)
 544          if method is None:
 545              raise ValueError(f"unknown solve method {self._solver!r}; known methods: {', '.join(sorted(_SOLVERS))}")
 546          if which == "hot":
 547              Ainv, beta = self.Ainv_hot, self.beta_hot
 548          elif which == "cold":
 549              Ainv, beta = self.Ainv_cold, self.beta_cold
 550          else:
 551              raise ValueError(f"which must be 'hot' or 'cold'; got {which!r}")
 552          k, phi, at_cap = method(Ainv, kin, phi0, tol, beta)
 553          if self._cap_count is not None and at_cap.any():
 554              r = np.arange(len(at_cap)) if rows is None else np.asarray(rows)
 555              np.add.at(self._cap_count, r[at_cap], 1)
 556          return k, phi
 557  
 558      def _finish_diagnostics(self, keff, keff_rod, cap_count):
 559          """The work done once at the end of an evaluation (STAMP 3.3, 5): the F-0023 B keys and the
 560          result's ``model_version``. Kept in one method so CALC-004 can time it alone.
 561  
 562          Args:
 563              keff, keff_rod: (P, S+1) all-rods-out and rodded hot k-eff of the evaluation.
 564              cap_count: int64 (P,) seam solves at their cap per loading.
 565  
 566          Returns:
 567              {"n_solve_unconverged": cap_count, "search_converged": bool (P, S+1),
 568              "model_version": str}. ``search_converged`` is True where the state needs no rods
 569              (keff <= k_crit + tol) or its rod search ended within ``search_tol_dk`` of ``k_crit``,
 570              and all True with control disabled; ``k_crit`` and the tolerance are read from ``ctl`` as
 571              it is during the call. ``model_version`` gets ``.modified`` when ``ctl`` or ``lim``
 572              differ from the copies taken at load (5.4).
 573          """
 574          ctl = self.ctl
 575          if ctl["enabled"]:
 576              kc, tol = ctl["k_crit"], ctl["search_tol_dk"]
 577              sc = (keff <= kc + tol) | (np.abs(keff_rod - kc) <= tol)
 578          else:
 579              sc = np.ones(keff.shape, bool)
 580          mv = self.version + (".modified" if (ctl != self._ctl0 or self.lim != self._lim0) else "")
 581          return dict(n_solve_unconverged=cap_count, search_converged=sc, model_version=mv)
 582  
 583      def _ctx(self, call):
 584          """The message context of a method call, e.g. ``ToyBWR.decode(keys) [bwr_toy_data.json]`` (4.1)."""
 585          return f"ToyBWR.{call} [{self._data_name}]"
 586  
 587      # -- encoding -----------------------------------------------------------
 588      def decode(self, keys):
 589          """Decode the real vectors ``keys`` (P, n_cand) into loading patterns (P, n_pos) of candidate ids per position.
 590  
 591          The input is an encoding of a loading as a real vector, for optimizers that search a
 592          continuous space: one value in [0, 1] per candidate bundle.  P is the number of loadings
 593          in the batch, 1 or more.
 594  
 595          The candidate with the smallest value goes to the first position of the
 596          fixed centre-outward order, and so on; the remaining candidates are not loaded.
 597  
 598          A 1D ``keys`` of length n_cand is a batch of one and gives (1, n_pos) (F-0022 A).
 599          Raises ToyBWRInputError for keys that are not numbers, of the wrong shape, empty or not
 600          finite (E-E01); values outside [0, 1] are allowed (E-E02).
 601          """
 602          keys = checks.as_keys(keys, self.n_cand, self._ctx("decode(keys)"))
 603          ranked = np.argsort(keys, axis=1, kind="stable")[:, : self.n_pos]
 604          pat = np.empty_like(ranked)
 605          pat[:, self.order] = ranked
 606          return pat
 607  
 608      def encode(self, pattern):
 609          """Encode a loading pattern (n_pos,) of candidate ids as a real vector (n_cand,) that decodes to it.
 610  
 611          The result is an encoding of a loading as a real vector, for optimizers that search a
 612          continuous space; ``decode`` maps it back to the same pattern.
 613  
 614          Raises ToyBWRInputError for a pattern that is not n_pos distinct integer candidate ids (E-E03).
 615          """
 616          pattern = checks.as_pattern(pattern, self.n_pos, self.n_cand, self._ctx("encode(pattern)"))
 617          keys = np.full(self.n_cand, 0.99)
 618          unused = np.setdiff1d(np.arange(self.n_cand), pattern)
 619          keys[unused] = np.linspace(0.6, 0.99, len(unused))
 620          keys[pattern[self.order]] = np.linspace(0.01, 0.5, self.n_pos)
 621          return keys
 622  
 623      def reference_keys(self):
 624          """Return the reference loading pattern of the data file as a real vector (n_cand,).
 625  
 626          The result is an encoding of a loading as a real vector, for optimizers that search a
 627          continuous space (see ``encode``); ``decode`` maps it back to the reference pattern.
 628          Raises ToyBWRInputError (a ValueError) if the model was built with fresh_types (the
 629          reference loading belongs to the default problem, SPEC-COMP-MC01-FUELLIB 3.3), or if the
 630          data file has no reference_pattern.
 631          """
 632          if self._selection is not None:
 633              raise ToyBWRInputError("this model was built with fresh_types and has no reference_pattern; "
 634                                     "the reference loading belongs to the default problem")
 635          if self.reference_pattern is None:
 636              raise ToyBWRInputError("the data file has no reference_pattern")
 637          return self.encode(self.reference_pattern)
 638  
 639      # -- physics ------------------------------------------------------------
 640      def kinf_hot(self, t, E):
 641          """Hot k-inf of fuel type index t at exposure E (arrays of the same shape).
 642  
 643          No input checks; called on the hot path (SPEC-TECH-001 4.5).
 644          """
 645          return kinf_two_mode(E, self.tp["k0"][t], self.tp["E_bo"][t], self.tp["k_peak"][t], self.tp["b"][t])
 646  
 647      def kinf_cold(self, t, E):
 648          """Cold (unrodded) k-inf of fuel type t at exposure E.
 649  
 650          No input checks; called on the hot path (SPEC-TECH-001 4.5).
 651          """
 652          return self.kinf_hot(t, E) + self.tp["cold_swing0"][t] - self.tp["cold_swing_slope"][t] * E
 653  
 654      def rod_fraction(self, x, rank):
 655          """Node rod-insertion fractions for rod-search parameters x (P,) and rod-group keys rank (P, n_groups).
 656  
 657          A rod group is a bladed control cell and its mirror image across the core diagonal (octant
 658          symmetry); both get the same fraction. The nodes of unbladed cells get 0 whatever x and rank
 659          are (SPEC-COMP-M4.13-CELLS 4 item 1).
 660  
 661          mode "sequence": rank is the cell's place in the rod order (0 = first in) and the
 662          cell fraction is clip(x - rank, 0, 1), so x = 2.4 means the first two cells fully inserted
 663          and the third 40 % inserted.  mode "ceiling": rank is the cell's all-rods-out power over the
 664          hottest cell's power (p in (0, 1]) and the cell fraction is clip((p - 1 + x) / width, 0, 1):
 665          x sets a power ceiling, and every cell above it is rodded in proportion to its excess, so the
 666          hottest cells are rodded first and deepest.  Returns (P, n_pos).
 667          P is the number of loadings in the batch, 1 or more.
 668  
 669          No input checks; called on the hot path (SPEC-TECH-001 4.5).
 670          """
 671          if self.ctl["mode"] == "sequence":
 672              f = np.clip(x[:, None] - rank, 0.0, 1.0)
 673          else:
 674              f = np.clip((rank - 1.0 + x[:, None]) / self.ctl["ceiling_width"], 0.0, 1.0)
 675          # cell_group is -1 on unbladed cells; the mask makes sure that index never leaks a fraction
 676          return f[:, self.cell_group][:, self.cell] * self._node_bladed
 677  
 678      def haling_shape(self, t, E0, n_iter=60, damp=0.1):
 679          """Haling target power shape (P, n_pos), mean 1, for fuel types t and BOC exposures E0.
 680  
 681          The Haling shape is the power shape that, held constant over the whole cycle, reproduces
 682          itself as the all-rods-out shape at the end of the cycle (target exposure): p = shape of
 683          k-inf(E0 + p * E_target).  Found by damped fixed-point iteration from a flat shape.
 684          P is the number of loadings in the batch, 1 or more.
 685  
 686          No input checks; called on the hot path (SPEC-TECH-001 4.5).
 687          """
 688          p = np.ones_like(E0, dtype=float)
 689          phi = None
 690          for _ in range(n_iter):
 691              kin = self.kinf_hot(t, E0 + p * self.target_E)
 692              _, phi = self._solve("hot", kin, phi0=phi)
 693              pn = phi * kin
 694              p = (1.0 - damp) * p + damp * pn / pn.mean(axis=1, keepdims=True)
 695          return p
 696  
 697      def critical_search(self, kin, phi_aro, keff_aro, x0, phi0=None, p_target=None):
 698          """Find the rod pattern that holds hot k-eff at k_crit for nodal k-inf kin (P, n_pos).
 699  
 700          Rod groups (a bladed control cell and its mirror image across the diagonal, octant symmetry;
 701          unbladed cells are in no group and their nodes enter no key, SPEC-COMP-M4.13-CELLS 4) are
 702          keyed, highest first, by control "rank_by": "haling" (default) uses the ratio of the group's
 703          mean all-rods-out power to its mean Haling target power p_target (P, n_pos), so rods go
 704          first where the power most exceeds the Haling target; "power" uses the mean all-rods-out
 705          power; "kinf" the mean unrodded hot k-inf.  Mode "sequence" inserts the groups in that
 706          order; mode "ceiling" rods every group whose key exceeds a ceiling in proportion to its
 707          excess.  A rodded node has hot k-inf reduced by f * rod_worth_hot (f = insertion
 708          fraction, an axial-average stand-in for the rod depth).  The search finds the
 709          sequence position x in [0, n_groups] with k-eff(x) = k_crit by a bracketed secant
 710          (regula falsi, Illinois variant) on the patterns whose all-rods-out k-eff exceeds k_crit.
 711          x0 (P,) is the starting guess (the previous state's x); phi0 an optional warm-start flux.
 712          Returns (x (P,), keff (P,), phi (P, n_pos), f_node (P, n_pos)); patterns that need no
 713          rods get x = 0 and the all-rods-out solution.
 714          P is the number of loadings in the batch, 1 or more.
 715  
 716          No input checks; called on the hot path (SPEC-TECH-001 4.5).
 717          """
 718          ctl = self.ctl
 719          kc, W, tol = ctl["k_crit"], ctl["rod_worth_hot_dk_inf"], ctl["search_tol_dk"]
 720          P = len(kin)
 721          gsize = self.cell_size @ self.group_onehot
 722          gmean = lambda v: ((v @ self.cell_onehot) @ self.group_onehot) / gsize   # group mean of a nodal field
 723          how = ctl.get("rank_by", "haling")
 724          if how == "kinf":
 725              key = gmean(kin)
 726          elif how == "power" or p_target is None:
 727              key = gmean(phi_aro * kin)
 728          else:
 729              pw = phi_aro * kin
 730              key = gmean(pw / pw.mean(axis=1, keepdims=True)) / gmean(p_target)
 731          if ctl["mode"] == "sequence":
 732              rank = np.empty((P, self.n_groups))
 733              rank[np.arange(P)[:, None], np.argsort(-key, axis=1, kind="stable")] = np.arange(self.n_groups)
 734              xmax = float(self.n_groups)
 735          else:
 736              rank = key / key.max(axis=1, keepdims=True)
 737              xmax = 1.0 + ctl["ceiling_width"]
 738          x = np.zeros(P)
 739          keff = keff_aro.copy()
 740          phi = phi_aro.copy()
 741          act = np.flatnonzero(keff_aro > kc + tol)
 742          if len(act) == 0:
 743              return x, keff, phi, np.zeros_like(kin)
 744          n = len(act)
 745          xlo, klo = np.zeros(n), keff_aro[act].copy()
 746          xhi, khi = np.full(n, np.nan), np.full(n, np.nan)
 747          xa = np.clip(x0[act], 0.05 * xmax, xmax)
 748          ph = (phi0 if phi0 is not None else phi_aro)[act].copy()
 749          ka = klo.copy()
 750          side = np.zeros(n, int)
 751          todo = np.arange(n)                      # patterns (indices into act) still searching
 752          for it in range(ctl["max_iter"]):
 753              rows = act[todo]
 754              kt, pt = self._solve("hot", kin[rows] - W * self.rod_fraction(xa[todo], rank[rows]),
 755                                   phi0=ph[todo], rows=rows)
 756              ka[todo], ph[todo] = kt, pt
 757              above = kt > kc
 758              # bracket update (Illinois variant: halve the kept end's offset when one end is kept twice)
 759              xlo[todo] = np.where(above, xa[todo], xlo[todo])
 760              klo[todo] = np.where(above, kt, klo[todo])
 761              xhi[todo] = np.where(~above, xa[todo], xhi[todo])
 762              khi[todo] = np.where(~above, kt, khi[todo])
 763              st = side[todo]
 764              klo[todo] = np.where(~above & (st == -1), kc + 0.5 * (klo[todo] - kc), klo[todo])
 765              khi[todo] = np.where(above & (st == 1), kc + 0.5 * (khi[todo] - kc), khi[todo])
 766              side[todo] = np.where(above, 1, -1)
 767              go = (np.abs(kt - kc) > tol) & ~(above & (xa[todo] >= xmax))   # not converged and rods left
 768              todo = todo[go]
 769              if len(todo) == 0 or it == ctl["max_iter"] - 1:
 770                  break
 771              have = np.isfinite(khi[todo])
 772              x_sec = xlo[todo] + (klo[todo] - kc) * (np.where(have, xhi[todo], 0.0) - xlo[todo]) / np.where(have, klo[todo] - khi[todo], 1.0)
 773              # not bracketed yet: extrapolate along the line through (0, k_aro) and the last point
 774              x_ext = xa[todo] + (ka[todo] - kc) * xa[todo] / np.maximum(keff_aro[act[todo]] - ka[todo], 1e-6) * 1.1
 775              xa[todo] = np.clip(np.where(have, x_sec, x_ext), 0.0, xmax)
 776          x[act], keff[act], phi[act] = xa, ka, ph
 777          return x, keff, phi, self.rod_fraction(x, rank)
 778  
 779      def state_solve(self, kin, phi0=None, x0=None, phi_r0=None, p_target=None):
 780          """Hot solves at one depletion state: all-rods-out, then the critical rod search.
 781  
 782          kin: (P, n_pos) unrodded hot k-inf; phi0, phi_r0: warm-start fluxes (ARO, rodded);
 783          x0: (P,) first guess of the rod position.  With control disabled the rodded results
 784          equal the all-rods-out ones.
 785          Returns (keff_aro, phi_aro, x, keff_rod, phi_rod, rpf) with rpf the rodded power shape
 786          (mean 1), the shape used for depletion and the bundle power limit.
 787          P is the number of loadings in the batch, 1 or more.
 788  
 789          No input checks; called on the hot path (SPEC-TECH-001 4.5).
 790          """
 791          k_aro, phi = self._solve("hot", kin, phi0=phi0)
 792          if not self.ctl["enabled"]:
 793              rpf = phi * kin
 794              return k_aro, phi, np.zeros(len(kin)), k_aro, phi, rpf / rpf.mean(axis=1, keepdims=True)
 795          x0 = np.full(len(kin), self.ctl["x_guess"]) if x0 is None else x0
 796          x, k_rod, phi_r, f = self.critical_search(kin, phi, k_aro, x0, phi_r0, p_target)
 797          rpf = phi_r * (kin - self.ctl["rod_worth_hot_dk_inf"] * f)
 798          return k_aro, phi, x, k_rod, phi_r, rpf / rpf.mean(axis=1, keepdims=True)
 799  
 800      def evaluate_patterns(self, pat):
 801          """Run the cycle model for loading patterns pat (P, n_pos) of candidate ids.  Returns a dict of results.
 802  
 803          Looks up each candidate's fuel type, BOC exposure and fresh-fuel cost and calls
 804          ``evaluate_loading``; see there for the keys.  P is the number of loadings in the batch,
 805          1 or more; a 1D ``pat`` of length n_pos is a batch of one (F-0022 A).  The state arrays
 806          have shape (P, n_steps + 1) (``keff``, ``keff_rod``, ``rod_x``, ``search_converged``) and
 807          (P, n_steps + 1, n_pos) (``rpf_states``, ``E_states``); ``n_steps`` is the problem's window
 808          (SPEC-COMP-MC01-FUELLIB 3.4.1).
 809  
 810          Raises ToyBWRInputError for ids that are not integers, of the wrong shape, an empty batch,
 811          an id outside the inventory, or a candidate loaded twice in one loading (E-E04).
 812          """
 813          pat = checks.as_patterns(pat, self.n_pos, self.n_cand, self._ctx("evaluate_patterns(pat)"))
 814          # the fuel types and exposures built from valid candidate ids are valid by construction, so
 815          # the unchecked core is called directly (SPEC-COMP-M4.3-CHECKS 4)
 816          return self._evaluate_loading(self.cand_type[pat], self.cand_E0[pat], None,
 817                                        self.cand_cost[pat].sum(axis=1), self.cand_fresh[pat].sum(axis=1))
 818  
 819      def evaluate_loading(self, t, E0, fresh=None, cost=None, n_fresh=None):
 820          """Run the cycle model for loadings given per position.  Returns a dict of results.
 821  
 822          Checks the inputs first (E-E05 to E-E07, SPEC-TECH-001 4.3) and raises ToyBWRInputError for
 823          a bad one; then runs ``_evaluate_loading``. A single loading may be given as 1D arrays
 824          (``t``, ``E0``, ``fresh`` of shape (n_pos,), ``cost`` and ``n_fresh`` scalars or (1,)); it is
 825          a batch of one, and every result keeps its batch axis (F-0022 A).
 826  
 827          P is the number of loadings in the batch, 1 or more.
 828          t:  (P, n_pos) fuel-type index per position (index into ``self.types``).
 829          E0: (P, n_pos) BOC exposure per position (GWd/t).
 830          fresh: optional (P, n_pos) bool, True where the bundle is fresh; used for the fresh-fuel cost
 831                 and count when cost / n_fresh are not given (default: no fresh bundles). On a problem
 832                 built with a selection, a fresh position must hold a type of ``fresh_types`` (E-E12).
 833          cost, n_fresh: optional (P,) values put in the result as they are.
 834  
 835          At each depletion state: an all-rods-out (ARO) hot solve gives k-eff ARO (for the cycle
 836          length); a critical search (``critical_search``) then finds the rod pattern that holds
 837          hot k-eff at k_crit, and that rodded power shape is used for the bundle power limit and the
 838          depletion step.  With control "pc" on, each step uses the mean of the start-of-step shape
 839          and the rodded shape predicted at the end of the step (predictor-corrector).
 840          Keys: keff (P, steps+1) all-rods-out hot k-eff; keff_rod (P, steps+1) rodded hot k-eff;
 841          rod_x (P, steps+1) rod-search parameter x of the critical search; p_haling (P, n_pos) Haling
 842          target shape (None unless rank_by is "haling");
 843          L_efpd, shortfall, pbpr (peak bundle power over the bundle power limit), rpf_max (both the
 844          worst over the states up to the target, rodded shapes), sdm, R, k_stuck, cost, n_fresh,
 845          violations (P, 2) normalized (bundle power, SDM), cv,
 846          rpf_boc (P, n_pos) BOC all-rods-out shape, rpf_states (P, steps+1, n_pos) rodded shapes,
 847          n_lim (number of states up to the first one at or past the target), E_states (P, steps+1, n_pos)
 848          nodal exposures at each state, E_target (P, n_pos) nodal exposures at the target (EOC).
 849          From 1.0.0 also (SPEC-TECH-001 3.4): model_version (str, the identifier, with ``.modified``
 850          when ``ctl`` or ``lim`` were changed after loading); n_solve_unconverged (int64 (P,), solves
 851          of each loading that stopped at the iteration cap); search_converged (bool (P, steps+1),
 852          whether each state's rod search ended within ``search_tol_dk`` of ``k_crit``). A loading with
 853          n_solve_unconverged > 0 or a False in search_converged has numbers that rest on an
 854          unconverged solve or search.
 855          """
 856          t, E0, fresh, cost, n_fresh = checks.as_loading(
 857              t, E0, fresh, cost, n_fresh, n_pos=self.n_pos, types=self.types, kinf_hot=self.kinf_hot,
 858              kinf_cold=self.kinf_cold, ctx=lambda arg: self._ctx(f"evaluate_loading({arg})"),
 859              fresh_types=self._selection)
 860          return self._evaluate_loading(t, E0, fresh, cost, n_fresh)
 861  
 862      def _evaluate_loading(self, t, E0, fresh, cost, n_fresh):
 863          """The unchecked core of ``evaluate_loading`` (SPEC-COMP-M4.3-CHECKS 4).
 864  
 865          P is the number of loadings in the batch, 1 or more; n_pos is the number of core positions.
 866  
 867          Args:
 868              t: int (P, n_pos) fuel-type indexes.  E0: float (P, n_pos) BOC exposures, GWd/t.
 869              fresh: None or bool (P, n_pos).  cost, n_fresh: None or (P,) arrays.
 870  
 871          Returns:
 872              The result dict of ``evaluate_loading``.
 873  
 874          No input checks: the callers (``evaluate_loading`` after its checks, ``evaluate_patterns``)
 875          pass valid batch arrays.
 876  
 877          The seam counts solves at their cap into ``self._cap_count`` during the call; it is set back
 878          to None at the end, also on an error (STAMP 4.4).
 879          """
 880          self._cap_count = np.zeros(len(t), np.int64)
 881          try:
 882              r = self._cycle(t, E0, fresh, cost, n_fresh)
 883              r.update(self._finish_diagnostics(r["keff"], r["keff_rod"], self._cap_count))
 884          finally:
 885              self._cap_count = None
 886          return r
 887  
 888      def _cycle(self, t, E0, fresh, cost, n_fresh):
 889          """The cycle model of ``_evaluate_loading`` (the v0 body of ``evaluate_loading``, unchanged).
 890  
 891          P is the number of loadings in the batch, 1 or more; n_pos is the number of core positions.
 892  
 893          Args:
 894              t: int (P, n_pos) fuel-type indexes.  E0: float (P, n_pos) BOC exposures, GWd/t.
 895              fresh: None or bool (P, n_pos).  cost, n_fresh: None or (P,) arrays; when either is None,
 896                  it is computed from ``fresh`` (no fresh fuel when ``fresh`` is None too).
 897  
 898          Returns:
 899              The result dict of ``evaluate_loading`` without the diagnostic keys and ``model_version``,
 900              which ``_evaluate_loading`` adds through ``_finish_diagnostics``.
 901  
 902          Raises:
 903              Nothing of its own; numpy errors on arrays of the wrong shape or dtype.
 904  
 905          No input checks; called on the hot path (SPEC-TECH-001 4.5).
 906          """
 907          P = len(t)
 908          if cost is None or n_fresh is None:
 909              fr = np.zeros(t.shape, bool) if fresh is None else fresh
 910              cost = np.where(fr, self.tp["cost_Musd"][t], 0.0).sum(axis=1) if cost is None else cost
 911              n_fresh = fr.sum(axis=1) if n_fresh is None else n_fresh
 912          lim = self.lim
 913          E = E0.copy()
 914          S = self.n_steps
 915          E_states = np.empty((P, S + 1, self.n_pos))
 916          keff = np.empty((P, S + 1))
 917          keff_rod = np.empty((P, S + 1))
 918          rod_x = np.zeros((P, S + 1))
 919          rpf_states = np.empty((P, S + 1, self.n_pos))
 920          rpfm = np.zeros(P)
 921          n_lim_steps = min(self.n_steps, int(np.ceil(self.target_E / self.dE - 1e-9))) + 1  # states up to the first one at or past the target
 922          phi = phi_r = None
 923          x_prev = np.full(P, self.ctl["x_guess"])
 924          rpf_boc = None
 925          p_hal = self.haling_shape(t, E) if self.ctl.get("rank_by", "haling") == "haling" else None
 926          for s in range(S + 1):
 927              kin = self.kinf_hot(t, E)
 928              keff[:, s], phi, rod_x[:, s], keff_rod[:, s], phi_r, rpf = self.state_solve(kin, phi, x_prev, phi_r, p_hal)
 929              x_prev = np.where(rod_x[:, s] > 0, rod_x[:, s], x_prev)
 930              if s == 0:
 931                  rpf_boc = phi * kin / (phi * kin).mean(axis=1, keepdims=True)
 932              rpf_states[:, s] = rpf
 933              E_states[:, s] = E
 934              if s < n_lim_steps:
 935                  rpfm = np.maximum(rpfm, rpf.max(axis=1))
 936              if s < S:
 937                  if self.ctl["enabled"] and self.ctl["pc"]:
 938                      # predictor-corrector: deplete with the mean of the start shape and the rodded
 939                      # shape predicted at the end of the step
 940                      *_, rpf_end = self.state_solve(self.kinf_hot(t, E + rpf * self.dE), phi, x_prev, phi_r, p_hal)
 941                      E = E + 0.5 * (rpf + rpf_end) * self.dE
 942                  else:
 943                      E = E + rpf * self.dE
 944          L = self._cycle_length(keff)
 945          # cold shutdown margin at BOC with the highest-worth rod stuck out, minus R. Only bladed
 946          # nodes are rodded cold, and only a bladed cell can be stuck; a stuck quarter-core cell is the
 947          # symmetric set of its blades (SPEC-COMP-M4.13-CELLS 4 items 3 and 4)
 948          kc = self.kinf_cold(t, E0)
 949          rodded = kc - lim["rod_worth_dk_inf"] * self._node_bladed
 950          score = (kc * self.importance) @ self.cell_onehot        # (P, n_cells) first-order worth estimate
 951          score[:, ~self.cell_bladed] = -np.inf
 952          top = np.argsort(-score, axis=1)[:, :2]
 953          k_stuck = np.zeros(P)
 954          for m in range(top.shape[1]):
 955              stuck = self.cell[None, :] == top[:, m:m + 1]
 956              kk, _ = self._solve("cold", np.where(stuck, kc, rodded))
 957              k_stuck = np.maximum(k_stuck, kk)
 958          n_lim = n_lim_steps
 959          R = np.maximum(0.0, keff[:, :n_lim].max(axis=1) - keff[:, 0])
 960          sdm = 1.0 - k_stuck - R
 961          viol = np.stack([
 962              np.maximum(0.0, rpfm * self.p_assy / lim["bundle_power_limit_MWt"] - 1.0),
 963              np.maximum(0.0, lim["SDM_min"] - sdm) / lim["SDM_min"],
 964          ], axis=1)
 965          L_efpd = L * self.efpd_per_gwdt
 966          target = self.target_E * self.efpd_per_gwdt
 967          return dict(keff=keff, keff_rod=keff_rod, rod_x=rod_x, L_efpd=L_efpd, shortfall=np.maximum(0.0, target - L_efpd),
 968                      pbpr=rpfm * self.p_assy / lim["bundle_power_limit_MWt"], rpf_max=rpfm, sdm=sdm, R=R, k_stuck=k_stuck,
 969                      cost=cost, n_fresh=n_fresh,
 970                      violations=viol, cv=viol.sum(axis=1), p_haling=p_hal, rpf_boc=rpf_boc, rpf_states=rpf_states,
 971                      n_lim=n_lim, E_states=E_states, E_target=self._exposure_at_target(E_states))
 972  
 973      def _exposure_at_target(self, E_states):
 974          """Nodal exposures (P, n_pos) when the core-average exposure gain reaches the target.
 975  
 976          The core-average gain over one depletion step is dE (the rodded shapes have mean 1), so the
 977          target lies a fixed fraction of the way between two states; the nodal exposures are
 978          interpolated linearly between those states (or extrapolated with the last step if the
 979          target lies past the last state).  P is the number of loadings in the batch, 1 or more.
 980  
 981          No input checks; called on the hot path (SPEC-TECH-001 4.5).
 982          """
 983          S = E_states.shape[1] - 1
 984          j = min(int(np.floor(self.target_E / self.dE + 1e-12)), S - 1)
 985          w = self.target_E / self.dE - j
 986          return E_states[:, j] + w * (E_states[:, j + 1] - E_states[:, j])
 987  
 988      def _cycle_length(self, keff):
 989          """Core-average cycle exposure (GWd/t) where hot k-eff falls to k_target.
 990  
 991          Uses the last state with k >= k_target and interpolates linearly to the
 992          next state; past the last state it extrapolates with the last slope
 993          (at most two extra steps); the cap is (n_steps + 2) * dE, so it follows the problem's
 994          window.  If k-eff never reaches k_target, the length
 995          is extrapolated back from the peak with the linear-reactivity slope
 996          (it can be negative, so the shortfall keeps a gradient).
 997  
 998          No input checks; called on the hot path (SPEC-TECH-001 4.5).
 999          """
1000          P, n = keff.shape
1001          Ex = np.arange(n) * self.dE
1002          above = keff >= self.k_target
1003          last = np.where(above.any(axis=1), n - 1 - np.argmax(above[:, ::-1], axis=1), -1)
1004          L = np.empty(P)
1005          for case in ("mid", "end", "none"):
1006              m = (last >= 0) & (last < n - 1) if case == "mid" else (last == n - 1) if case == "end" else last < 0
1007              if not m.any():
1008                  continue
1009              r = np.flatnonzero(m)
1010              if case == "mid":
1011                  j = last[r]
1012                  k1, k2 = keff[r, j], keff[r, j + 1]
1013                  L[r] = Ex[j] + self.dE * (k1 - self.k_target) / (k1 - k2)
1014              elif case == "end":
1015                  slope = np.minimum((keff[r, -1] - keff[r, -2]) / self.dE, -1e-4)
1016                  L[r] = Ex[-1] + np.minimum((keff[r, -1] - self.k_target) / -slope, 2 * self.dE)
1017              else:
1018                  jp = np.argmax(keff[r], axis=1)
1019                  L[r] = Ex[jp] - (self.k_target - keff[r, jp]) / self.lin_slope
1020          return L
````
