# Appendix B. `toybwr/model.py`, lines 328–1007

The class `ToyBWR`, from the banner comment before it to the end of the file.

- Version 2.1.0, commit `517b1d2` (`517b1d25e3184fc943817240bf1b6d7611914ed1`).
- SHA-256 of the whole file `toybwr/model.py` at the commit: `953590a2eeec988d4d4b985de26878cf18a82cc3cfd131412d36e68093e38a55`.
- Lines 328 to 1007 of 1007.

This listing is exact for version 2.1.0 (commit `517b1d2`).  It is generated from that commit by `make_listings.py` and is regenerated for any later version; do not edit it by hand.  Comments in the source cite the developers' internal design records by identifier; those records are not part of this document.

````{.listing}
 328  # ----------------------------------------------------------------------------
 329  # The core model
 330  # ----------------------------------------------------------------------------
 331  
 332  class ToyBWR:
 333      """Holds the geometry, operators and inventory, and evaluates loading patterns.
 334  
 335      Not thread-safe: one instance must not evaluate in two threads at once (the GA harness uses
 336      processes, SPEC-TECH-001 3.11); the seam's cap counter lives on the instance during an
 337      evaluation (SPEC-COMP-M4.4-STAMP 4.4).
 338  
 339      Version stamp (SPEC-TECH-001 5.2): ``data_path`` (absolute path the model was built from),
 340      ``data_sha256`` (the data hash at load, 5.3; a later change to ``lim``, which is
 341      ``data["limits"]``, does not change it), ``data_is_released`` and ``version`` (the identifier).
 342      Each result carries ``model_version``: ``version``, plus ``.modified`` when ``ctl`` or ``lim``
 343      differ from the loaded file (5.4). Other attributes changed by hand (fuel tables and so on) are
 344      not tracked.
 345  
 346      Fresh-type selection (SPEC-COMP-MC01-FUELLIB 3.3, 3.4; from 2.1.0): ``fresh_types`` (list of str,
 347      sorted) names the types that may be loaded fresh in this problem. ``types`` is the sorted list
 348      of the types the problem uses (a type index is an index into it); with no selection it is the
 349      data file's non-library types. With a selection, ``n_cand`` and the ``cand_*`` arrays describe
 350      the problem inventory (3.4) while ``data`` stays the loaded file.
 351  
 352      Control cells (SPEC-COMP-M4.13-CELLS 4): ``cell`` (n_pos,) is each position's cell, bladed or
 353      not, and ``n_cells`` the number of cells; ``cell_bladed`` (n_cells,) bool is True where the cell
 354      has a blade; ``cell_group`` (n_cells,) is the rod group of a bladed cell and -1 for an unbladed
 355      one; ``group_onehot`` (n_cells, n_groups) has zero rows for unbladed cells; ``cell_onehot`` and
 356      ``cell_size`` are as before.
 357      """
 358  
 359      def __init__(self, path=DATA_PATH, *, fresh_types=None):
 360          """Load the data file at ``path``, check it and precompute operators and tables.
 361  
 362          Args:
 363              path: the data file (JSON, SPEC-TECH-001 3.5); default ``DATA_PATH``.
 364              fresh_types: keyword only (SPEC-COMP-MC01-FUELLIB 3.3, 3.4). None (default) builds the
 365                  default problem: the file's own inventory, ``types`` = the non-library fuel types.
 366                  ``"all"`` or a list or tuple of fuel-type names builds a problem whose fresh
 367                  candidates are F of each selected type (F = the file's number of fresh entries), at
 368                  0 GWd/t, followed by the file's non-fresh entries; ``reference_pattern`` is then None
 369                  and the identifier carries ``.types.<12 hex>``.
 370  
 371          Raises:
 372              OSError: the file cannot be opened (E-L01).
 373              ToyBWRInputError: the file is not valid JSON (E-L02), breaks a load-time rule
 374                  (E-L03 to E-L12, E-L16, E-L17, SPEC-TECH-001 4.2), the selection is bad (E-L18), or
 375                  the problem breaks E-L13 to E-L15, in that order.
 376          """
 377          self._data_name = os.path.basename(path)          # message context (4.1)
 378          with open(path) as f:
 379              try:
 380                  d = json.load(f)
 381              except json.JSONDecodeError as e:
 382                  raise checks.json_error(self._data_name, e) from None
 383          checks.check_data(d, self._data_name)              # E-L03 to E-L12, before any derived value
 384          sel = checks.check_fresh_types(fresh_types, d, self._data_name)   # E-L18: None or sorted names
 385          self.data = d
 386          g = d["geometry"]
 387          if "quarter_row_lengths" in g:
 388              # explicit staircase outline: number of fuel nodes in each quarter-core row, from the
 389              # symmetry plane outward (used by the larger core variants); checked by E-L06
 390              rows = [int(r) for r in g["quarter_row_lengths"]]
 391              n = max(len(rows), rows[0])
 392              self.mask = np.zeros((n, n), bool)
 393              for i, r in enumerate(rows):
 394                  self.mask[i, :r] = True
 395          else:
 396              n, R = g["quarter_grid"], g["core_radius_nodes"]
 397              ii, jj = np.meshgrid(np.arange(n), np.arange(n), indexing="ij")
 398              self.mask = (ii + 0.5) ** 2 + (jj + 0.5) ** 2 <= R * R
 399          self.h = g["node_width_cm"]
 400          hot, cold = d["diffusion"]["hot"], d["diffusion"]["cold"]
 401          self.hot = dict(D=hot["D_cm"], sigma_a=hot["sigma_a_per_cm"], h=self.h, albedo=hot["albedo"], symmetry="quarter")
 402          self.cold = dict(D=cold["D_cm"], sigma_a=cold["sigma_a_per_cm"], h=self.h, albedo=cold["albedo"], symmetry="quarter")
 403          A_h, self.nodes = build_operator(self.mask, self.hot)
 404          A_c, _ = build_operator(self.mask, self.cold)
 405          self.Ainv_hot, self.Ainv_cold = np.linalg.inv(A_h), np.linalg.inv(A_c)
 406          # Chebyshev bounds: uniform-core dominance ratio plus a margin for heterogeneous loadings
 407          self.beta_hot = min(0.995, dominance_estimate(self.Ainv_hot) + 0.03)
 408          self.beta_cold = min(0.995, dominance_estimate(self.Ainv_cold) + 0.03)
 409          self.n_pos = len(self.nodes)
 410          # fixed loading order: positions from the core centre outward
 411          r = np.hypot(self.nodes[:, 0] + 0.5, self.nodes[:, 1] + 0.5)
 412          self.order = np.lexsort((self.nodes[:, 1], self.nodes[:, 0], np.round(r, 6)))
 413          # control cells (SPEC-COMP-M4.13-CELLS 3, 4): blades centred on the core centre, so the
 414          # blocks are offset by cs // 2; the centre cell holds 1 quarter node, a plane cell 2
 415          cs = g["control_cell"]
 416          blk = np.stack([(self.nodes[:, 0] + cs // 2) // cs, (self.nodes[:, 1] + cs // 2) // cs], axis=1)
 417          _, self.cell = np.unique(blk[:, 0] * 1000 + blk[:, 1], return_inverse=True)
 418          self.n_cells = self.cell.max() + 1
 419          self.cell_onehot = np.eye(self.n_cells)[self.cell]            # (n_pos, n_cells)
 420          self.cell_size = self.cell_onehot.sum(axis=0)                  # nodes per cell in the quarter
 421          cell_blk = np.array([blk[self.cell == c][0] for c in range(self.n_cells)])
 422          # full-core assemblies per cell: a quarter node of the centre cell stands for 4 full-core
 423          # assemblies of that cell, of a plane cell for 2, of an interior cell for 1. Used only to
 424          # decide which cells have a blade; no weighting uses it (CELLS 5).
 425          mult = np.where((cell_blk == 0).all(axis=1), 4, np.where((cell_blk == 0).any(axis=1), 2, 1))
 426          self._cell_assemblies = (self.cell_size * mult).astype(int)
 427          self.cell_bladed = self._cell_assemblies == cs * cs           # (n_cells,) bool, public
 428          self._node_bladed = self.cell_bladed[self.cell]                # (n_pos,) bool
 429          # octant symmetry of the rod pattern: a bladed cell and its mirror image across the diagonal
 430          # form one rod group and always share one insertion fraction; unbladed cells are in no group
 431          lookup = {tuple(b_): c for c, b_ in enumerate(cell_blk)}
 432          mirror = np.array([lookup[(b_[1], b_[0])] for b_ in cell_blk])
 433          assert np.array_equal(self.cell_bladed, self.cell_bladed[mirror]), "blade set is not octant-symmetric"
 434          rep_ = np.minimum(np.arange(self.n_cells), mirror)
 435          keys = np.unique(rep_[self.cell_bladed])
 436          # -1 for an unbladed cell, so no ``cell_group[cell] == g`` test counts its nodes in a group
 437          self.cell_group = np.where(self.cell_bladed, np.searchsorted(keys, rep_), -1)
 438          self.n_groups = np.int64(len(keys))
 439          self.group_onehot = (self.cell_group[:, None] == np.arange(self.n_groups)[None, :]).astype(float)   # (n_cells, n_groups); zero rows for unbladed cells
 440          # first-order importance (flux^2 of a uniform cold core) for picking the stuck rod
 441          _, phi0 = _power_iteration(self.Ainv_cold, np.ones((1, self.n_pos)), tol=1e-12, max_iter=20000)
 442          self.importance = phi0[0] ** 2
 443          # fuel tables and the problem inventory (SPEC-COMP-MC01-FUELLIB 3.3, 3.4)
 444          ft = d["fuel_types"]
 445          inv = d["inventory"]
 446          if sel is None:
 447              # default problem: the file's inventory; library types are a menu only, so a file
 448              # without the key behaves as in 2.0.0
 449              self.types = sorted(t for t in ft if not ft[t].get("library", False))
 450              self.fresh_types = sorted({a["type"] for a in inv if a["batch"] == "fresh"})
 451          else:
 452              burned = [a for a in inv if a["batch"] != "fresh"]
 453              n_f = len(inv) - len(burned)                   # F: fresh candidates per selected type
 454              self.fresh_types = sel
 455              self.types = sorted(set(sel) | {a["type"] for a in burned})
 456              inv = [{"type": t, "exposure": 0.0, "batch": "fresh"} for t in sel for _ in range(n_f)] + burned
 457          self.tp = {k: np.array([ft[t][k] for t in self.types]) for k in
 458                     ("k0", "E_bo", "k_peak", "b", "cold_swing0", "cold_swing_slope", "cost_Musd")}
 459          self.n_cand = len(inv)
 460          self.cand_type = np.array([self.types.index(a["type"]) for a in inv])
 461          self.cand_E0 = np.array([a["exposure"] for a in inv], float)
 462          self.cand_batch = np.array([a["batch"] for a in inv])
 463          self.cand_fresh = self.cand_batch == "fresh"
 464          self.cand_cost = np.where(self.cand_fresh, self.tp["cost_Musd"][self.cand_type], 0.0)
 465          cy = d["cycle"]
 466          self.dE, self.n_steps = cy["dE_step_GWd_t"], cy["n_steps"]
 467          self.k_target = cy["k_target"]
 468          self.p_assy = cy["assembly_power_MWt"]
 469          self.efpd_per_gwdt = 1000.0 * cy["assembly_mass_tHM"] / self.p_assy
 470          self.target_E = cy["target_EFPD"] / self.efpd_per_gwdt
 471          self.lin_slope = cy["linear_slope_dk_per_GWd_t"]
 472          self.lim = d["limits"]
 473          self.ctl = dict(d["control"])
 474          ref = d.get("reference_pattern")
 475          # the reference loading names candidates of the file's own inventory, so a selected problem has none
 476          self.reference_pattern = None if ref is None or sel is not None else np.array(ref, int)
 477          self._selection = sel                               # None on the default problem (E-E12, identifier)
 478          self._validate()
 479          # version stamp (SPEC-COMP-M4.4-STAMP 3.2): after every check, because the canonical JSON
 480          # refuses NaN with a bare ValueError that E-L05 reports better
 481          self.data_path = os.path.abspath(path)
 482          self.data_sha256 = data_sha256(self.data)
 483          self.data_is_released = self.data_sha256 in RELEASED_DATA_SHA256.values()
 484          self.version = _identifier(self.data_sha256, self.data_is_released, sel)
 485          self._ctl0 = copy.deepcopy(self.ctl)
 486          self._lim0 = copy.deepcopy(self.lim)
 487          # solver seam (SPEC-COMP-M4.4-STAMP 4.1, 4.4)
 488          self._solver = _SOLVER
 489          self._cap_count = None
 490  
 491      def _validate(self):
 492          """Load-time rules that need derived values: E-L13 to E-L15 (SPEC-TECH-001 4.2).
 493  
 494          Every other load-time rule runs earlier, in ``checks.check_data``, so no condition is tested
 495          twice (SPEC-COMP-M4.3-CHECKS 3). The messages keep their v0 wording.
 496  
 497          Raises:
 498              ToyBWRInputError: fewer candidates than positions (E-L13), a bad reference pattern
 499                  (E-L14), or k-inf that goes non-positive within a cycle (E-L15).
 500          """
 501          if self.n_cand < self.n_pos:
 502              raise ToyBWRInputError(f"inventory has {self.n_cand} candidates, fewer than the {self.n_pos} core positions")
 503          rp = self.reference_pattern
 504          if rp is not None and (rp.shape != (self.n_pos,) or rp.min() < 0 or rp.max() >= self.n_cand
 505                                 or len(np.unique(rp)) != self.n_pos):
 506              raise ToyBWRInputError("reference_pattern must list n_pos distinct candidate ids, one per position")
 507          kmin = self.kinf_hot(self.cand_type, self.cand_E0 + self.n_steps * self.dE * 3).min()
 508          if kmin <= 0:
 509              raise ToyBWRInputError("k-inf curves go non-positive within the exposure range of a cycle")
 510  
 511      def _solve(self, which, kin, phi0=None, tol=1e-6, *, rows=None):
 512          """The solver seam: one eigenvalue solve of an evaluation (SPEC-TECH-001 2.4; STAMP 4.1).
 513  
 514          Args:
 515              which: "hot" (``Ainv_hot``, ``beta_hot``) or "cold" (``Ainv_cold``, ``beta_cold``).
 516              kin: (P, n_pos) nodal k-inf of the rows to solve.
 517              phi0: optional (P, n_pos) warm start.
 518              tol: stop tolerance (1e-6 in an evaluation).
 519              rows: keyword only, private: int (P,) rows of the evaluation that these rows are, for
 520                  the cap count; None means 0..P-1.
 521  
 522          Returns:
 523              (keff (P,), phi (P, n_pos)) with phi normalised to mean 1, as ``power_iteration``.
 524  
 525          Raises:
 526              ValueError: ``self._solver`` names no method of ``_SOLVERS`` (the message lists them),
 527                  or ``which`` is neither "hot" nor "cold".
 528  
 529          The method is looked up in ``_SOLVERS`` at each call, so a patch of the table entry or of
 530          ``ToyBWR._solve`` reaches every call site (STAMP v1.1 4.1, 4.5). While an evaluation runs
 531          (``self._cap_count`` is not None), each row at its iteration cap adds 1 to its loading's
 532          count (STAMP 4.4). No input checks; called on the hot path (SPEC-TECH-001 4.5).
 533          """
 534          method = _SOLVERS.get(self._solver)
 535          if method is None:
 536              raise ValueError(f"unknown solve method {self._solver!r}; known methods: {', '.join(sorted(_SOLVERS))}")
 537          if which == "hot":
 538              Ainv, beta = self.Ainv_hot, self.beta_hot
 539          elif which == "cold":
 540              Ainv, beta = self.Ainv_cold, self.beta_cold
 541          else:
 542              raise ValueError(f"which must be 'hot' or 'cold'; got {which!r}")
 543          k, phi, at_cap = method(Ainv, kin, phi0, tol, beta)
 544          if self._cap_count is not None and at_cap.any():
 545              r = np.arange(len(at_cap)) if rows is None else np.asarray(rows)
 546              np.add.at(self._cap_count, r[at_cap], 1)
 547          return k, phi
 548  
 549      def _finish_diagnostics(self, keff, keff_rod, cap_count):
 550          """The work done once at the end of an evaluation (STAMP 3.3, 5): the F-0023 B keys and the
 551          result's ``model_version``. Kept in one method so CALC-004 can time it alone.
 552  
 553          Args:
 554              keff, keff_rod: (P, S+1) all-rods-out and rodded hot k-eff of the evaluation.
 555              cap_count: int64 (P,) seam solves at their cap per loading.
 556  
 557          Returns:
 558              {"n_solve_unconverged": cap_count, "search_converged": bool (P, S+1),
 559              "model_version": str}. ``search_converged`` is True where the state needs no rods
 560              (keff <= k_crit + tol) or its rod search ended within ``search_tol_dk`` of ``k_crit``,
 561              and all True with control disabled; ``k_crit`` and the tolerance are read from ``ctl`` as
 562              it is during the call. ``model_version`` gets ``.modified`` when ``ctl`` or ``lim``
 563              differ from the copies taken at load (5.4).
 564          """
 565          ctl = self.ctl
 566          if ctl["enabled"]:
 567              kc, tol = ctl["k_crit"], ctl["search_tol_dk"]
 568              sc = (keff <= kc + tol) | (np.abs(keff_rod - kc) <= tol)
 569          else:
 570              sc = np.ones(keff.shape, bool)
 571          mv = self.version + (".modified" if (ctl != self._ctl0 or self.lim != self._lim0) else "")
 572          return dict(n_solve_unconverged=cap_count, search_converged=sc, model_version=mv)
 573  
 574      def _ctx(self, call):
 575          """The message context of a method call, e.g. ``ToyBWR.decode(keys) [bwr_toy_data.json]`` (4.1)."""
 576          return f"ToyBWR.{call} [{self._data_name}]"
 577  
 578      # -- encoding -----------------------------------------------------------
 579      def decode(self, keys):
 580          """Decode the real vectors ``keys`` (P, n_cand) into loading patterns (P, n_pos) of candidate ids per position.
 581  
 582          The input is an encoding of a loading as a real vector, for optimizers that search a
 583          continuous space: one value in [0, 1] per candidate bundle.  P is the number of loadings
 584          in the batch, 1 or more.
 585  
 586          The candidate with the smallest value goes to the first position of the
 587          fixed centre-outward order, and so on; the remaining candidates are not loaded.
 588  
 589          A 1D ``keys`` of length n_cand is a batch of one and gives (1, n_pos) (F-0022 A).
 590          Raises ToyBWRInputError for keys that are not numbers, of the wrong shape, empty or not
 591          finite (E-E01); values outside [0, 1] are allowed (E-E02).
 592          """
 593          keys = checks.as_keys(keys, self.n_cand, self._ctx("decode(keys)"))
 594          ranked = np.argsort(keys, axis=1, kind="stable")[:, : self.n_pos]
 595          pat = np.empty_like(ranked)
 596          pat[:, self.order] = ranked
 597          return pat
 598  
 599      def encode(self, pattern):
 600          """Encode a loading pattern (n_pos,) of candidate ids as a real vector (n_cand,) that decodes to it.
 601  
 602          The result is an encoding of a loading as a real vector, for optimizers that search a
 603          continuous space; ``decode`` maps it back to the same pattern.
 604  
 605          Raises ToyBWRInputError for a pattern that is not n_pos distinct integer candidate ids (E-E03).
 606          """
 607          pattern = checks.as_pattern(pattern, self.n_pos, self.n_cand, self._ctx("encode(pattern)"))
 608          keys = np.full(self.n_cand, 0.99)
 609          unused = np.setdiff1d(np.arange(self.n_cand), pattern)
 610          keys[unused] = np.linspace(0.6, 0.99, len(unused))
 611          keys[pattern[self.order]] = np.linspace(0.01, 0.5, self.n_pos)
 612          return keys
 613  
 614      def reference_keys(self):
 615          """Return the reference loading pattern of the data file as a real vector (n_cand,).
 616  
 617          The result is an encoding of a loading as a real vector, for optimizers that search a
 618          continuous space (see ``encode``); ``decode`` maps it back to the reference pattern.
 619          Raises ToyBWRInputError (a ValueError) if the model was built with fresh_types (the
 620          reference loading belongs to the default problem, SPEC-COMP-MC01-FUELLIB 3.3), or if the
 621          data file has no reference_pattern.
 622          """
 623          if self._selection is not None:
 624              raise ToyBWRInputError("this model was built with fresh_types and has no reference_pattern; "
 625                                     "the reference loading belongs to the default problem")
 626          if self.reference_pattern is None:
 627              raise ToyBWRInputError("the data file has no reference_pattern")
 628          return self.encode(self.reference_pattern)
 629  
 630      # -- physics ------------------------------------------------------------
 631      def kinf_hot(self, t, E):
 632          """Hot k-inf of fuel type index t at exposure E (arrays of the same shape).
 633  
 634          No input checks; called on the hot path (SPEC-TECH-001 4.5).
 635          """
 636          return kinf_two_mode(E, self.tp["k0"][t], self.tp["E_bo"][t], self.tp["k_peak"][t], self.tp["b"][t])
 637  
 638      def kinf_cold(self, t, E):
 639          """Cold (unrodded) k-inf of fuel type t at exposure E.
 640  
 641          No input checks; called on the hot path (SPEC-TECH-001 4.5).
 642          """
 643          return self.kinf_hot(t, E) + self.tp["cold_swing0"][t] - self.tp["cold_swing_slope"][t] * E
 644  
 645      def rod_fraction(self, x, rank):
 646          """Node rod-insertion fractions for rod-search parameters x (P,) and rod-group keys rank (P, n_groups).
 647  
 648          A rod group is a bladed control cell and its mirror image across the core diagonal (octant
 649          symmetry); both get the same fraction. The nodes of unbladed cells get 0 whatever x and rank
 650          are (SPEC-COMP-M4.13-CELLS 4 item 1).
 651  
 652          mode "sequence": rank is the cell's place in the rod order (0 = first in) and the
 653          cell fraction is clip(x - rank, 0, 1), so x = 2.4 means the first two cells fully inserted
 654          and the third 40 % inserted.  mode "ceiling": rank is the cell's all-rods-out power over the
 655          hottest cell's power (p in (0, 1]) and the cell fraction is clip((p - 1 + x) / width, 0, 1):
 656          x sets a power ceiling, and every cell above it is rodded in proportion to its excess, so the
 657          hottest cells are rodded first and deepest.  Returns (P, n_pos).
 658          P is the number of loadings in the batch, 1 or more.
 659  
 660          No input checks; called on the hot path (SPEC-TECH-001 4.5).
 661          """
 662          if self.ctl["mode"] == "sequence":
 663              f = np.clip(x[:, None] - rank, 0.0, 1.0)
 664          else:
 665              f = np.clip((rank - 1.0 + x[:, None]) / self.ctl["ceiling_width"], 0.0, 1.0)
 666          # cell_group is -1 on unbladed cells; the mask makes sure that index never leaks a fraction
 667          return f[:, self.cell_group][:, self.cell] * self._node_bladed
 668  
 669      def haling_shape(self, t, E0, n_iter=60, damp=0.1):
 670          """Haling target power shape (P, n_pos), mean 1, for fuel types t and BOC exposures E0.
 671  
 672          The Haling shape is the power shape that, held constant over the whole cycle, reproduces
 673          itself as the all-rods-out shape at the end of the cycle (target exposure): p = shape of
 674          k-inf(E0 + p * E_target).  Found by damped fixed-point iteration from a flat shape.
 675          P is the number of loadings in the batch, 1 or more.
 676  
 677          No input checks; called on the hot path (SPEC-TECH-001 4.5).
 678          """
 679          p = np.ones_like(E0, dtype=float)
 680          phi = None
 681          for _ in range(n_iter):
 682              kin = self.kinf_hot(t, E0 + p * self.target_E)
 683              _, phi = self._solve("hot", kin, phi0=phi)
 684              pn = phi * kin
 685              p = (1.0 - damp) * p + damp * pn / pn.mean(axis=1, keepdims=True)
 686          return p
 687  
 688      def critical_search(self, kin, phi_aro, keff_aro, x0, phi0=None, p_target=None):
 689          """Find the rod pattern that holds hot k-eff at k_crit for nodal k-inf kin (P, n_pos).
 690  
 691          Rod groups (a bladed control cell and its mirror image across the diagonal, octant symmetry;
 692          unbladed cells are in no group and their nodes enter no key, SPEC-COMP-M4.13-CELLS 4) are
 693          keyed, highest first, by control "rank_by": "haling" (default) uses the ratio of the group's
 694          mean all-rods-out power to its mean Haling target power p_target (P, n_pos), so rods go
 695          first where the power most exceeds the Haling target; "power" uses the mean all-rods-out
 696          power; "kinf" the mean unrodded hot k-inf.  Mode "sequence" inserts the groups in that
 697          order; mode "ceiling" rods every group whose key exceeds a ceiling in proportion to its
 698          excess.  A rodded node has hot k-inf reduced by f * rod_worth_hot (f = insertion
 699          fraction, an axial-average stand-in for the rod depth).  The search finds the
 700          sequence position x in [0, n_groups] with k-eff(x) = k_crit by a bracketed secant
 701          (regula falsi, Illinois variant) on the patterns whose all-rods-out k-eff exceeds k_crit.
 702          x0 (P,) is the starting guess (the previous state's x); phi0 an optional warm-start flux.
 703          Returns (x (P,), keff (P,), phi (P, n_pos), f_node (P, n_pos)); patterns that need no
 704          rods get x = 0 and the all-rods-out solution.
 705          P is the number of loadings in the batch, 1 or more.
 706  
 707          No input checks; called on the hot path (SPEC-TECH-001 4.5).
 708          """
 709          ctl = self.ctl
 710          kc, W, tol = ctl["k_crit"], ctl["rod_worth_hot_dk_inf"], ctl["search_tol_dk"]
 711          P = len(kin)
 712          gsize = self.cell_size @ self.group_onehot
 713          gmean = lambda v: ((v @ self.cell_onehot) @ self.group_onehot) / gsize   # group mean of a nodal field
 714          how = ctl.get("rank_by", "haling")
 715          if how == "kinf":
 716              key = gmean(kin)
 717          elif how == "power" or p_target is None:
 718              key = gmean(phi_aro * kin)
 719          else:
 720              pw = phi_aro * kin
 721              key = gmean(pw / pw.mean(axis=1, keepdims=True)) / gmean(p_target)
 722          if ctl["mode"] == "sequence":
 723              rank = np.empty((P, self.n_groups))
 724              rank[np.arange(P)[:, None], np.argsort(-key, axis=1, kind="stable")] = np.arange(self.n_groups)
 725              xmax = float(self.n_groups)
 726          else:
 727              rank = key / key.max(axis=1, keepdims=True)
 728              xmax = 1.0 + ctl["ceiling_width"]
 729          x = np.zeros(P)
 730          keff = keff_aro.copy()
 731          phi = phi_aro.copy()
 732          act = np.flatnonzero(keff_aro > kc + tol)
 733          if len(act) == 0:
 734              return x, keff, phi, np.zeros_like(kin)
 735          n = len(act)
 736          xlo, klo = np.zeros(n), keff_aro[act].copy()
 737          xhi, khi = np.full(n, np.nan), np.full(n, np.nan)
 738          xa = np.clip(x0[act], 0.05 * xmax, xmax)
 739          ph = (phi0 if phi0 is not None else phi_aro)[act].copy()
 740          ka = klo.copy()
 741          side = np.zeros(n, int)
 742          todo = np.arange(n)                      # patterns (indices into act) still searching
 743          for it in range(ctl["max_iter"]):
 744              rows = act[todo]
 745              kt, pt = self._solve("hot", kin[rows] - W * self.rod_fraction(xa[todo], rank[rows]),
 746                                   phi0=ph[todo], rows=rows)
 747              ka[todo], ph[todo] = kt, pt
 748              above = kt > kc
 749              # bracket update (Illinois variant: halve the kept end's offset when one end is kept twice)
 750              xlo[todo] = np.where(above, xa[todo], xlo[todo])
 751              klo[todo] = np.where(above, kt, klo[todo])
 752              xhi[todo] = np.where(~above, xa[todo], xhi[todo])
 753              khi[todo] = np.where(~above, kt, khi[todo])
 754              st = side[todo]
 755              klo[todo] = np.where(~above & (st == -1), kc + 0.5 * (klo[todo] - kc), klo[todo])
 756              khi[todo] = np.where(above & (st == 1), kc + 0.5 * (khi[todo] - kc), khi[todo])
 757              side[todo] = np.where(above, 1, -1)
 758              go = (np.abs(kt - kc) > tol) & ~(above & (xa[todo] >= xmax))   # not converged and rods left
 759              todo = todo[go]
 760              if len(todo) == 0 or it == ctl["max_iter"] - 1:
 761                  break
 762              have = np.isfinite(khi[todo])
 763              x_sec = xlo[todo] + (klo[todo] - kc) * (np.where(have, xhi[todo], 0.0) - xlo[todo]) / np.where(have, klo[todo] - khi[todo], 1.0)
 764              # not bracketed yet: extrapolate along the line through (0, k_aro) and the last point
 765              x_ext = xa[todo] + (ka[todo] - kc) * xa[todo] / np.maximum(keff_aro[act[todo]] - ka[todo], 1e-6) * 1.1
 766              xa[todo] = np.clip(np.where(have, x_sec, x_ext), 0.0, xmax)
 767          x[act], keff[act], phi[act] = xa, ka, ph
 768          return x, keff, phi, self.rod_fraction(x, rank)
 769  
 770      def state_solve(self, kin, phi0=None, x0=None, phi_r0=None, p_target=None):
 771          """Hot solves at one depletion state: all-rods-out, then the critical rod search.
 772  
 773          kin: (P, n_pos) unrodded hot k-inf; phi0, phi_r0: warm-start fluxes (ARO, rodded);
 774          x0: (P,) first guess of the rod position.  With control disabled the rodded results
 775          equal the all-rods-out ones.
 776          Returns (keff_aro, phi_aro, x, keff_rod, phi_rod, rpf) with rpf the rodded power shape
 777          (mean 1), the shape used for depletion and the bundle power limit.
 778          P is the number of loadings in the batch, 1 or more.
 779  
 780          No input checks; called on the hot path (SPEC-TECH-001 4.5).
 781          """
 782          k_aro, phi = self._solve("hot", kin, phi0=phi0)
 783          if not self.ctl["enabled"]:
 784              rpf = phi * kin
 785              return k_aro, phi, np.zeros(len(kin)), k_aro, phi, rpf / rpf.mean(axis=1, keepdims=True)
 786          x0 = np.full(len(kin), self.ctl["x_guess"]) if x0 is None else x0
 787          x, k_rod, phi_r, f = self.critical_search(kin, phi, k_aro, x0, phi_r0, p_target)
 788          rpf = phi_r * (kin - self.ctl["rod_worth_hot_dk_inf"] * f)
 789          return k_aro, phi, x, k_rod, phi_r, rpf / rpf.mean(axis=1, keepdims=True)
 790  
 791      def evaluate_patterns(self, pat):
 792          """Run the cycle model for loading patterns pat (P, n_pos) of candidate ids.  Returns a dict of results.
 793  
 794          Looks up each candidate's fuel type, BOC exposure and fresh-fuel cost and calls
 795          ``evaluate_loading``; see there for the keys.  P is the number of loadings in the batch,
 796          1 or more; a 1D ``pat`` of length n_pos is a batch of one (F-0022 A).
 797  
 798          Raises ToyBWRInputError for ids that are not integers, of the wrong shape, an empty batch,
 799          an id outside the inventory, or a candidate loaded twice in one loading (E-E04).
 800          """
 801          pat = checks.as_patterns(pat, self.n_pos, self.n_cand, self._ctx("evaluate_patterns(pat)"))
 802          # the fuel types and exposures built from valid candidate ids are valid by construction, so
 803          # the unchecked core is called directly (SPEC-COMP-M4.3-CHECKS 4)
 804          return self._evaluate_loading(self.cand_type[pat], self.cand_E0[pat], None,
 805                                        self.cand_cost[pat].sum(axis=1), self.cand_fresh[pat].sum(axis=1))
 806  
 807      def evaluate_loading(self, t, E0, fresh=None, cost=None, n_fresh=None):
 808          """Run the cycle model for loadings given per position.  Returns a dict of results.
 809  
 810          Checks the inputs first (E-E05 to E-E07, SPEC-TECH-001 4.3) and raises ToyBWRInputError for
 811          a bad one; then runs ``_evaluate_loading``. A single loading may be given as 1D arrays
 812          (``t``, ``E0``, ``fresh`` of shape (n_pos,), ``cost`` and ``n_fresh`` scalars or (1,)); it is
 813          a batch of one, and every result keeps its batch axis (F-0022 A).
 814  
 815          P is the number of loadings in the batch, 1 or more.
 816          t:  (P, n_pos) fuel-type index per position (index into ``self.types``).
 817          E0: (P, n_pos) BOC exposure per position (GWd/t).
 818          fresh: optional (P, n_pos) bool, True where the bundle is fresh; used for the fresh-fuel cost
 819                 and count when cost / n_fresh are not given (default: no fresh bundles). On a problem
 820                 built with a selection, a fresh position must hold a type of ``fresh_types`` (E-E12).
 821          cost, n_fresh: optional (P,) values put in the result as they are.
 822  
 823          At each depletion state: an all-rods-out (ARO) hot solve gives k-eff ARO (for the cycle
 824          length); a critical search (``critical_search``) then finds the rod pattern that holds
 825          hot k-eff at k_crit, and that rodded power shape is used for the bundle power limit and the
 826          depletion step.  With control "pc" on, each step uses the mean of the start-of-step shape
 827          and the rodded shape predicted at the end of the step (predictor-corrector).
 828          Keys: keff (P, steps+1) all-rods-out hot k-eff; keff_rod (P, steps+1) rodded hot k-eff;
 829          rod_x (P, steps+1) rod-search parameter x of the critical search; p_haling (P, n_pos) Haling
 830          target shape (None unless rank_by is "haling");
 831          L_efpd, shortfall, pbpr (peak bundle power over the bundle power limit), rpf_max (both the
 832          worst over the states up to the target, rodded shapes), sdm, R, k_stuck, cost, n_fresh,
 833          violations (P, 2) normalized (bundle power, SDM), cv,
 834          rpf_boc (P, n_pos) BOC all-rods-out shape, rpf_states (P, steps+1, n_pos) rodded shapes,
 835          n_lim (number of states up to the first one at or past the target), E_states (P, steps+1, n_pos)
 836          nodal exposures at each state, E_target (P, n_pos) nodal exposures at the target (EOC).
 837          From 1.0.0 also (SPEC-TECH-001 3.4): model_version (str, the identifier, with ``.modified``
 838          when ``ctl`` or ``lim`` were changed after loading); n_solve_unconverged (int64 (P,), solves
 839          of each loading that stopped at the iteration cap); search_converged (bool (P, steps+1),
 840          whether each state's rod search ended within ``search_tol_dk`` of ``k_crit``). A loading with
 841          n_solve_unconverged > 0 or a False in search_converged has numbers that rest on an
 842          unconverged solve or search.
 843          """
 844          t, E0, fresh, cost, n_fresh = checks.as_loading(
 845              t, E0, fresh, cost, n_fresh, n_pos=self.n_pos, types=self.types, kinf_hot=self.kinf_hot,
 846              kinf_cold=self.kinf_cold, ctx=lambda arg: self._ctx(f"evaluate_loading({arg})"),
 847              fresh_types=self._selection)
 848          return self._evaluate_loading(t, E0, fresh, cost, n_fresh)
 849  
 850      def _evaluate_loading(self, t, E0, fresh, cost, n_fresh):
 851          """The unchecked core of ``evaluate_loading`` (SPEC-COMP-M4.3-CHECKS 4).
 852  
 853          P is the number of loadings in the batch, 1 or more; n_pos is the number of core positions.
 854  
 855          Args:
 856              t: int (P, n_pos) fuel-type indexes.  E0: float (P, n_pos) BOC exposures, GWd/t.
 857              fresh: None or bool (P, n_pos).  cost, n_fresh: None or (P,) arrays.
 858  
 859          Returns:
 860              The result dict of ``evaluate_loading``.
 861  
 862          No input checks: the callers (``evaluate_loading`` after its checks, ``evaluate_patterns``)
 863          pass valid batch arrays.
 864  
 865          The seam counts solves at their cap into ``self._cap_count`` during the call; it is set back
 866          to None at the end, also on an error (STAMP 4.4).
 867          """
 868          self._cap_count = np.zeros(len(t), np.int64)
 869          try:
 870              r = self._cycle(t, E0, fresh, cost, n_fresh)
 871              r.update(self._finish_diagnostics(r["keff"], r["keff_rod"], self._cap_count))
 872          finally:
 873              self._cap_count = None
 874          return r
 875  
 876      def _cycle(self, t, E0, fresh, cost, n_fresh):
 877          """The cycle model of ``_evaluate_loading`` (the v0 body of ``evaluate_loading``, unchanged).
 878  
 879          P is the number of loadings in the batch, 1 or more; n_pos is the number of core positions.
 880  
 881          Args:
 882              t: int (P, n_pos) fuel-type indexes.  E0: float (P, n_pos) BOC exposures, GWd/t.
 883              fresh: None or bool (P, n_pos).  cost, n_fresh: None or (P,) arrays; when either is None,
 884                  it is computed from ``fresh`` (no fresh fuel when ``fresh`` is None too).
 885  
 886          Returns:
 887              The result dict of ``evaluate_loading`` without the diagnostic keys and ``model_version``,
 888              which ``_evaluate_loading`` adds through ``_finish_diagnostics``.
 889  
 890          Raises:
 891              Nothing of its own; numpy errors on arrays of the wrong shape or dtype.
 892  
 893          No input checks; called on the hot path (SPEC-TECH-001 4.5).
 894          """
 895          P = len(t)
 896          if cost is None or n_fresh is None:
 897              fr = np.zeros(t.shape, bool) if fresh is None else fresh
 898              cost = np.where(fr, self.tp["cost_Musd"][t], 0.0).sum(axis=1) if cost is None else cost
 899              n_fresh = fr.sum(axis=1) if n_fresh is None else n_fresh
 900          lim = self.lim
 901          E = E0.copy()
 902          S = self.n_steps
 903          E_states = np.empty((P, S + 1, self.n_pos))
 904          keff = np.empty((P, S + 1))
 905          keff_rod = np.empty((P, S + 1))
 906          rod_x = np.zeros((P, S + 1))
 907          rpf_states = np.empty((P, S + 1, self.n_pos))
 908          rpfm = np.zeros(P)
 909          n_lim_steps = min(self.n_steps, int(np.ceil(self.target_E / self.dE - 1e-9))) + 1  # states up to the first one at or past the target
 910          phi = phi_r = None
 911          x_prev = np.full(P, self.ctl["x_guess"])
 912          rpf_boc = None
 913          p_hal = self.haling_shape(t, E) if self.ctl.get("rank_by", "haling") == "haling" else None
 914          for s in range(S + 1):
 915              kin = self.kinf_hot(t, E)
 916              keff[:, s], phi, rod_x[:, s], keff_rod[:, s], phi_r, rpf = self.state_solve(kin, phi, x_prev, phi_r, p_hal)
 917              x_prev = np.where(rod_x[:, s] > 0, rod_x[:, s], x_prev)
 918              if s == 0:
 919                  rpf_boc = phi * kin / (phi * kin).mean(axis=1, keepdims=True)
 920              rpf_states[:, s] = rpf
 921              E_states[:, s] = E
 922              if s < n_lim_steps:
 923                  rpfm = np.maximum(rpfm, rpf.max(axis=1))
 924              if s < S:
 925                  if self.ctl["enabled"] and self.ctl["pc"]:
 926                      # predictor-corrector: deplete with the mean of the start shape and the rodded
 927                      # shape predicted at the end of the step
 928                      *_, rpf_end = self.state_solve(self.kinf_hot(t, E + rpf * self.dE), phi, x_prev, phi_r, p_hal)
 929                      E = E + 0.5 * (rpf + rpf_end) * self.dE
 930                  else:
 931                      E = E + rpf * self.dE
 932          L = self._cycle_length(keff)
 933          # cold shutdown margin at BOC with the highest-worth rod stuck out, minus R. Only bladed
 934          # nodes are rodded cold, and only a bladed cell can be stuck; a stuck quarter-core cell is the
 935          # symmetric set of its blades (SPEC-COMP-M4.13-CELLS 4 items 3 and 4)
 936          kc = self.kinf_cold(t, E0)
 937          rodded = kc - lim["rod_worth_dk_inf"] * self._node_bladed
 938          score = (kc * self.importance) @ self.cell_onehot        # (P, n_cells) first-order worth estimate
 939          score[:, ~self.cell_bladed] = -np.inf
 940          top = np.argsort(-score, axis=1)[:, :2]
 941          k_stuck = np.zeros(P)
 942          for m in range(top.shape[1]):
 943              stuck = self.cell[None, :] == top[:, m:m + 1]
 944              kk, _ = self._solve("cold", np.where(stuck, kc, rodded))
 945              k_stuck = np.maximum(k_stuck, kk)
 946          n_lim = n_lim_steps
 947          R = np.maximum(0.0, keff[:, :n_lim].max(axis=1) - keff[:, 0])
 948          sdm = 1.0 - k_stuck - R
 949          viol = np.stack([
 950              np.maximum(0.0, rpfm * self.p_assy / lim["bundle_power_limit_MWt"] - 1.0),
 951              np.maximum(0.0, lim["SDM_min"] - sdm) / lim["SDM_min"],
 952          ], axis=1)
 953          L_efpd = L * self.efpd_per_gwdt
 954          target = self.target_E * self.efpd_per_gwdt
 955          return dict(keff=keff, keff_rod=keff_rod, rod_x=rod_x, L_efpd=L_efpd, shortfall=np.maximum(0.0, target - L_efpd),
 956                      pbpr=rpfm * self.p_assy / lim["bundle_power_limit_MWt"], rpf_max=rpfm, sdm=sdm, R=R, k_stuck=k_stuck,
 957                      cost=cost, n_fresh=n_fresh,
 958                      violations=viol, cv=viol.sum(axis=1), p_haling=p_hal, rpf_boc=rpf_boc, rpf_states=rpf_states,
 959                      n_lim=n_lim, E_states=E_states, E_target=self._exposure_at_target(E_states))
 960  
 961      def _exposure_at_target(self, E_states):
 962          """Nodal exposures (P, n_pos) when the core-average exposure gain reaches the target.
 963  
 964          The core-average gain over one depletion step is dE (the rodded shapes have mean 1), so the
 965          target lies a fixed fraction of the way between two states; the nodal exposures are
 966          interpolated linearly between those states (or extrapolated with the last step if the
 967          target lies past the last state).  P is the number of loadings in the batch, 1 or more.
 968  
 969          No input checks; called on the hot path (SPEC-TECH-001 4.5).
 970          """
 971          S = E_states.shape[1] - 1
 972          j = min(int(np.floor(self.target_E / self.dE + 1e-12)), S - 1)
 973          w = self.target_E / self.dE - j
 974          return E_states[:, j] + w * (E_states[:, j + 1] - E_states[:, j])
 975  
 976      def _cycle_length(self, keff):
 977          """Core-average cycle exposure (GWd/t) where hot k-eff falls to k_target.
 978  
 979          Uses the last state with k >= k_target and interpolates linearly to the
 980          next state; past the last state it extrapolates with the last slope
 981          (at most two extra steps).  If k-eff never reaches k_target, the length
 982          is extrapolated back from the peak with the linear-reactivity slope
 983          (it can be negative, so the shortfall keeps a gradient).
 984  
 985          No input checks; called on the hot path (SPEC-TECH-001 4.5).
 986          """
 987          P, n = keff.shape
 988          Ex = np.arange(n) * self.dE
 989          above = keff >= self.k_target
 990          last = np.where(above.any(axis=1), n - 1 - np.argmax(above[:, ::-1], axis=1), -1)
 991          L = np.empty(P)
 992          for case in ("mid", "end", "none"):
 993              m = (last >= 0) & (last < n - 1) if case == "mid" else (last == n - 1) if case == "end" else last < 0
 994              if not m.any():
 995                  continue
 996              r = np.flatnonzero(m)
 997              if case == "mid":
 998                  j = last[r]
 999                  k1, k2 = keff[r, j], keff[r, j + 1]
1000                  L[r] = Ex[j] + self.dE * (k1 - self.k_target) / (k1 - k2)
1001              elif case == "end":
1002                  slope = np.minimum((keff[r, -1] - keff[r, -2]) / self.dE, -1e-4)
1003                  L[r] = Ex[-1] + np.minimum((keff[r, -1] - self.k_target) / -slope, 2 * self.dE)
1004              else:
1005                  jp = np.argmax(keff[r], axis=1)
1006                  L[r] = Ex[jp] - (self.k_target - keff[r, jp]) / self.lin_slope
1007          return L
````
