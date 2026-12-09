# Appendix B. `toybwr/model.py`, lines 333–1076

The class `ToyBWR`, from the banner comment before it to the end of the file.

- Version 2.2.0, commit `576c314` (`576c314f2d1a644bb950e01d6f88c56221a1fa87`).
- SHA-256 of the whole file `toybwr/model.py` at the commit: `69c9962d3b1d5dc656979004061371093b4a651d640f6939a8d2e09e80111423`.
- Lines 333 to 1076 of 1076.

This listing is exact for version 2.2.0 (commit `576c314`).  It is generated from that commit by `make_listings.py` and is regenerated for any later version; do not edit it by hand.  Comments in the source cite the developers' internal design records by identifier; those records are not part of this document.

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
 381                  (E-L03 to E-L12, E-L16, E-L17, SPEC-TECH-001 4.2; E-L19, E-L20, the assembly
 382                  loadings, SPEC-COMP-MC02-LOADINGS 3.4), the selection is bad (E-L18), or the problem
 383                  breaks E-L13 to E-L15, in that order.
 384          """
 385          self._data_name = os.path.basename(path)          # message context (4.1)
 386          with open(path) as f:
 387              try:
 388                  d = json.load(f)
 389              except json.JSONDecodeError as e:
 390                  raise checks.json_error(self._data_name, e) from None
 391          checks.check_data(d, self._data_name)              # E-L03 to E-L12, before any derived value
 392          sel = checks.check_fresh_types(fresh_types, d, self._data_name)   # E-L18: None or sorted names
 393          self.data = d
 394          g = d["geometry"]
 395          if "quarter_row_lengths" in g:
 396              # explicit staircase outline: number of fuel nodes in each quarter-core row, from the
 397              # symmetry plane outward (used by the larger core variants); checked by E-L06
 398              rows = [int(r) for r in g["quarter_row_lengths"]]
 399              n = max(len(rows), rows[0])
 400              self.mask = np.zeros((n, n), bool)
 401              for i, r in enumerate(rows):
 402                  self.mask[i, :r] = True
 403          else:
 404              n, R = g["quarter_grid"], g["core_radius_nodes"]
 405              ii, jj = np.meshgrid(np.arange(n), np.arange(n), indexing="ij")
 406              self.mask = (ii + 0.5) ** 2 + (jj + 0.5) ** 2 <= R * R
 407          self.h = g["node_width_cm"]
 408          hot, cold = d["diffusion"]["hot"], d["diffusion"]["cold"]
 409          self.hot = dict(D=hot["D_cm"], sigma_a=hot["sigma_a_per_cm"], h=self.h, albedo=hot["albedo"], symmetry="quarter")
 410          self.cold = dict(D=cold["D_cm"], sigma_a=cold["sigma_a_per_cm"], h=self.h, albedo=cold["albedo"], symmetry="quarter")
 411          A_h, self.nodes = build_operator(self.mask, self.hot)
 412          A_c, _ = build_operator(self.mask, self.cold)
 413          self.Ainv_hot, self.Ainv_cold = np.linalg.inv(A_h), np.linalg.inv(A_c)
 414          # Chebyshev bounds: uniform-core dominance ratio plus a margin for heterogeneous loadings
 415          self.beta_hot = min(0.995, dominance_estimate(self.Ainv_hot) + 0.03)
 416          self.beta_cold = min(0.995, dominance_estimate(self.Ainv_cold) + 0.03)
 417          self.n_pos = len(self.nodes)
 418          # fixed loading order: positions from the core centre outward
 419          r = np.hypot(self.nodes[:, 0] + 0.5, self.nodes[:, 1] + 0.5)
 420          self.order = np.lexsort((self.nodes[:, 1], self.nodes[:, 0], np.round(r, 6)))
 421          # control cells (SPEC-COMP-M4.13-CELLS 3, 4): blades centred on the core centre, so the
 422          # blocks are offset by cs // 2; the centre cell holds 1 quarter node, a plane cell 2
 423          cs = g["control_cell"]
 424          blk = np.stack([(self.nodes[:, 0] + cs // 2) // cs, (self.nodes[:, 1] + cs // 2) // cs], axis=1)
 425          _, self.cell = np.unique(blk[:, 0] * 1000 + blk[:, 1], return_inverse=True)
 426          self.n_cells = self.cell.max() + 1
 427          self.cell_onehot = np.eye(self.n_cells)[self.cell]            # (n_pos, n_cells)
 428          self.cell_size = self.cell_onehot.sum(axis=0)                  # nodes per cell in the quarter
 429          cell_blk = np.array([blk[self.cell == c][0] for c in range(self.n_cells)])
 430          # full-core assemblies per cell: a quarter node of the centre cell stands for 4 full-core
 431          # assemblies of that cell, of a plane cell for 2, of an interior cell for 1. Used only to
 432          # decide which cells have a blade; no weighting uses it (CELLS 5).
 433          mult = np.where((cell_blk == 0).all(axis=1), 4, np.where((cell_blk == 0).any(axis=1), 2, 1))
 434          self._cell_assemblies = (self.cell_size * mult).astype(int)
 435          self.cell_bladed = self._cell_assemblies == cs * cs           # (n_cells,) bool, public
 436          self._node_bladed = self.cell_bladed[self.cell]                # (n_pos,) bool
 437          # octant symmetry of the rod pattern: a bladed cell and its mirror image across the diagonal
 438          # form one rod group and always share one insertion fraction; unbladed cells are in no group
 439          lookup = {tuple(b_): c for c, b_ in enumerate(cell_blk)}
 440          mirror = np.array([lookup[(b_[1], b_[0])] for b_ in cell_blk])
 441          assert np.array_equal(self.cell_bladed, self.cell_bladed[mirror]), "blade set is not octant-symmetric"
 442          rep_ = np.minimum(np.arange(self.n_cells), mirror)
 443          keys = np.unique(rep_[self.cell_bladed])
 444          # -1 for an unbladed cell, so no ``cell_group[cell] == g`` test counts its nodes in a group
 445          self.cell_group = np.where(self.cell_bladed, np.searchsorted(keys, rep_), -1)
 446          self.n_groups = np.int64(len(keys))
 447          self.group_onehot = (self.cell_group[:, None] == np.arange(self.n_groups)[None, :]).astype(float)   # (n_cells, n_groups); zero rows for unbladed cells
 448          # first-order importance (flux^2 of a uniform cold core) for picking the stuck rod
 449          _, phi0 = _power_iteration(self.Ainv_cold, np.ones((1, self.n_pos)), tol=1e-12, max_iter=20000)
 450          self.importance = phi0[0] ** 2
 451          # fuel tables and the problem inventory (SPEC-COMP-MC01-FUELLIB 3.3, 3.4)
 452          ft = d["fuel_types"]
 453          inv = d["inventory"]
 454          if sel is None:
 455              # default problem: the file's inventory; library types are a menu only, so a file
 456              # without the key behaves as in 2.0.0
 457              self.types = sorted(t for t in ft if not ft[t].get("library", False))
 458              self.fresh_types = sorted({a["type"] for a in inv if a["batch"] == "fresh"})
 459          else:
 460              burned = [a for a in inv if a["batch"] != "fresh"]
 461              n_f = len(inv) - len(burned)                   # F: fresh candidates per selected type
 462              self.fresh_types = sel
 463              self.types = sorted(set(sel) | {a["type"] for a in burned})
 464              inv = [{"type": t, "exposure": 0.0, "batch": "fresh"} for t in sel for _ in range(n_f)] + burned
 465          self.tp = {k: np.array([ft[t][k] for t in self.types]) for k in
 466                     ("k0", "E_bo", "k_peak", "b", "cold_swing0", "cold_swing_slope", "cost_Musd")}
 467          self.n_cand = len(inv)
 468          self.cand_type = np.array([self.types.index(a["type"]) for a in inv])
 469          self.cand_E0 = np.array([a["exposure"] for a in inv], float)
 470          self.cand_batch = np.array([a["batch"] for a in inv])
 471          self.cand_fresh = self.cand_batch == "fresh"
 472          self.cand_cost = np.where(self.cand_fresh, self.tp["cost_Musd"][self.cand_type], 0.0)
 473          cy = d["cycle"]
 474          self.dE = cy["dE_step_GWd_t"]
 475          # decision #26 rule (a): a choice that holds a library type depletes LIBRARY_N_STEPS steps; otherwise the file's
 476          self.n_steps = LIBRARY_N_STEPS if sel is not None and any(ft[t].get("library") is True for t in sel) else cy["n_steps"]
 477          self.k_target = cy["k_target"]
 478          self.p_assy = cy["assembly_power_MWt"]
 479          self.efpd_per_gwdt = 1000.0 * cy["assembly_mass_tHM"] / self.p_assy
 480          self.target_E = cy["target_EFPD"] / self.efpd_per_gwdt
 481          self.lin_slope = cy["linear_slope_dk_per_GWd_t"]
 482          self.lim = d["limits"]
 483          self.ctl = dict(d["control"])
 484          ref = d.get("reference_pattern")
 485          # the reference loading names candidates of the file's own inventory, so a selected problem has none
 486          self.reference_pattern = None if ref is None or sel is not None else np.array(ref, int)
 487          self._selection = sel                               # None on the default problem (E-E12, identifier)
 488          self._validate()
 489          # version stamp (SPEC-COMP-M4.4-STAMP 3.2): after every check, because the canonical JSON
 490          # refuses NaN with a bare ValueError that E-L05 reports better
 491          self.data_path = os.path.abspath(path)
 492          self.data_sha256 = data_sha256(self.data)
 493          self.data_is_released = self.data_sha256 in RELEASED_DATA_SHA256.values()
 494          self.version = _identifier(self.data_sha256, self.data_is_released, sel)
 495          self._ctl0 = copy.deepcopy(self.ctl)
 496          self._lim0 = copy.deepcopy(self.lim)
 497          # solver seam (SPEC-COMP-M4.4-STAMP 4.1, 4.4)
 498          self._solver = _SOLVER
 499          self._cap_count = None
 500  
 501      def _validate(self):
 502          """Load-time rules that need derived values: E-L13 to E-L15 (SPEC-TECH-001 4.2).
 503  
 504          Every other load-time rule runs earlier, in ``checks.check_data``, so no condition is tested
 505          twice (SPEC-COMP-M4.3-CHECKS 3). The messages keep their v0 wording.
 506  
 507          Raises:
 508              ToyBWRInputError: fewer candidates than positions (E-L13), a bad reference pattern
 509                  (E-L14), or k-inf that goes non-positive within a cycle (E-L15).
 510          """
 511          if self.n_cand < self.n_pos:
 512              raise ToyBWRInputError(f"inventory has {self.n_cand} candidates, fewer than the {self.n_pos} core positions")
 513          rp = self.reference_pattern
 514          if rp is not None and (rp.shape != (self.n_pos,) or rp.min() < 0 or rp.max() >= self.n_cand
 515                                 or len(np.unique(rp)) != self.n_pos):
 516              raise ToyBWRInputError("reference_pattern must list n_pos distinct candidate ids, one per position")
 517          kmin = self.kinf_hot(self.cand_type, self.cand_E0 + self.n_steps * self.dE * 3).min()
 518          if kmin <= 0:
 519              raise ToyBWRInputError("k-inf curves go non-positive within the exposure range of a cycle")
 520  
 521      def _solve(self, which, kin, phi0=None, tol=1e-6, *, rows=None):
 522          """The solver seam: one eigenvalue solve of an evaluation (SPEC-TECH-001 2.4; STAMP 4.1).
 523  
 524          Args:
 525              which: "hot" (``Ainv_hot``, ``beta_hot``) or "cold" (``Ainv_cold``, ``beta_cold``).
 526              kin: (P, n_pos) nodal k-inf of the rows to solve.
 527              phi0: optional (P, n_pos) warm start.
 528              tol: stop tolerance (1e-6 in an evaluation).
 529              rows: keyword only, private: int (P,) rows of the evaluation that these rows are, for
 530                  the cap count; None means 0..P-1.
 531  
 532          Returns:
 533              (keff (P,), phi (P, n_pos)) with phi normalised to mean 1, as ``power_iteration``.
 534  
 535          Raises:
 536              ValueError: ``self._solver`` names no method of ``_SOLVERS`` (the message lists them),
 537                  or ``which`` is neither "hot" nor "cold".
 538  
 539          The method is looked up in ``_SOLVERS`` at each call, so a patch of the table entry or of
 540          ``ToyBWR._solve`` reaches every call site (STAMP v1.1 4.1, 4.5). While an evaluation runs
 541          (``self._cap_count`` is not None), each row at its iteration cap adds 1 to its loading's
 542          count (STAMP 4.4). No input checks; called on the hot path (SPEC-TECH-001 4.5).
 543          """
 544          method = _SOLVERS.get(self._solver)
 545          if method is None:
 546              raise ValueError(f"unknown solve method {self._solver!r}; known methods: {', '.join(sorted(_SOLVERS))}")
 547          if which == "hot":
 548              Ainv, beta = self.Ainv_hot, self.beta_hot
 549          elif which == "cold":
 550              Ainv, beta = self.Ainv_cold, self.beta_cold
 551          else:
 552              raise ValueError(f"which must be 'hot' or 'cold'; got {which!r}")
 553          k, phi, at_cap = method(Ainv, kin, phi0, tol, beta)
 554          if self._cap_count is not None and at_cap.any():
 555              r = np.arange(len(at_cap)) if rows is None else np.asarray(rows)
 556              np.add.at(self._cap_count, r[at_cap], 1)
 557          return k, phi
 558  
 559      def _finish_diagnostics(self, keff, keff_rod, cap_count):
 560          """The work done once at the end of an evaluation (STAMP 3.3, 5): the F-0023 B keys and the
 561          result's ``model_version``. Kept in one method so CALC-004 can time it alone.
 562  
 563          Args:
 564              keff, keff_rod: (P, S+1) all-rods-out and rodded hot k-eff of the evaluation.
 565              cap_count: int64 (P,) seam solves at their cap per loading.
 566  
 567          Returns:
 568              {"n_solve_unconverged": cap_count, "search_converged": bool (P, S+1),
 569              "model_version": str}. ``search_converged`` is True where the state needs no rods
 570              (keff <= k_crit + tol) or its rod search ended within ``search_tol_dk`` of ``k_crit``,
 571              and all True with control disabled; ``k_crit`` and the tolerance are read from ``ctl`` as
 572              it is during the call. ``model_version`` gets ``.modified`` when ``ctl`` or ``lim``
 573              differ from the copies taken at load (5.4).
 574          """
 575          ctl = self.ctl
 576          if ctl["enabled"]:
 577              kc, tol = ctl["k_crit"], ctl["search_tol_dk"]
 578              sc = (keff <= kc + tol) | (np.abs(keff_rod - kc) <= tol)
 579          else:
 580              sc = np.ones(keff.shape, bool)
 581          mv = self.version + (".modified" if (ctl != self._ctl0 or self.lim != self._lim0) else "")
 582          return dict(n_solve_unconverged=cap_count, search_converged=sc, model_version=mv)
 583  
 584      def _ctx(self, call):
 585          """The message context of a method call, e.g. ``ToyBWR.decode(keys) [bwr_toy_data.json]`` (4.1)."""
 586          return f"ToyBWR.{call} [{self._data_name}]"
 587  
 588      # -- encoding -----------------------------------------------------------
 589      def decode(self, keys):
 590          """Decode the real vectors ``keys`` (P, n_cand) into loading patterns (P, n_pos) of candidate ids per position.
 591  
 592          The input is an encoding of a loading as a real vector, for optimizers that search a
 593          continuous space: one value in [0, 1] per candidate bundle.  P is the number of loadings
 594          in the batch, 1 or more.
 595  
 596          The candidate with the smallest value goes to the first position of the
 597          fixed centre-outward order, and so on; the remaining candidates are not loaded.
 598  
 599          A 1D ``keys`` of length n_cand is a batch of one and gives (1, n_pos) (F-0022 A).
 600          Raises ToyBWRInputError for keys that are not numbers, of the wrong shape, empty or not
 601          finite (E-E01); values outside [0, 1] are allowed (E-E02).
 602          """
 603          keys = checks.as_keys(keys, self.n_cand, self._ctx("decode(keys)"))
 604          ranked = np.argsort(keys, axis=1, kind="stable")[:, : self.n_pos]
 605          pat = np.empty_like(ranked)
 606          pat[:, self.order] = ranked
 607          return pat
 608  
 609      def encode(self, pattern):
 610          """Encode a loading pattern (n_pos,) of candidate ids as a real vector (n_cand,) that decodes to it.
 611  
 612          The result is an encoding of a loading as a real vector, for optimizers that search a
 613          continuous space; ``decode`` maps it back to the same pattern.
 614  
 615          Raises ToyBWRInputError for a pattern that is not n_pos distinct integer candidate ids (E-E03).
 616          """
 617          pattern = checks.as_pattern(pattern, self.n_pos, self.n_cand, self._ctx("encode(pattern)"))
 618          keys = np.full(self.n_cand, 0.99)
 619          unused = np.setdiff1d(np.arange(self.n_cand), pattern)
 620          keys[unused] = np.linspace(0.6, 0.99, len(unused))
 621          keys[pattern[self.order]] = np.linspace(0.01, 0.5, self.n_pos)
 622          return keys
 623  
 624      def reference_keys(self):
 625          """Return the reference loading pattern of the data file as a real vector (n_cand,).
 626  
 627          The result is an encoding of a loading as a real vector, for optimizers that search a
 628          continuous space (see ``encode``); ``decode`` maps it back to the reference pattern.
 629          Raises ToyBWRInputError (a ValueError) if the model was built with fresh_types (the
 630          reference loading belongs to the default problem, SPEC-COMP-MC01-FUELLIB 3.3), or if the
 631          data file has no reference_pattern.
 632          """
 633          if self._selection is not None:
 634              raise ToyBWRInputError("this model was built with fresh_types and has no reference_pattern; "
 635                                     "the reference loading belongs to the default problem")
 636          if self.reference_pattern is None:
 637              raise ToyBWRInputError("the data file has no reference_pattern")
 638          return self.encode(self.reference_pattern)
 639  
 640      def fuel_loadings(self, types=None):
 641          """Return the assembly loadings of fuel types of the data file (SPEC-COMP-MC02-LOADINGS 3.5).
 642  
 643          The loadings are the file's stored ``u235_kg_per_m`` and ``gd2o3_kg_per_m``: U-235 and Gd2O3
 644          in kg per metre of active fuel height of one assembly, on the file's ``loading_basis`` (read
 645          it as ``data["loading_basis"]``). No physics reads them.
 646  
 647          Args:
 648              types: None (default) for every fuel type of the data file (all 42 in the shipped
 649                  files), whatever ``fresh_types`` the model was built with; or a list or tuple of
 650                  fuel-type names. Duplicates give one entry; an empty list gives ``{}``.
 651  
 652          Returns:
 653              ``{name: {"u235_kg_per_m": float, "gd2o3_kg_per_m": float}}``, names sorted, values the
 654              stored file values as Python floats. New dicts on every call: changing them changes
 655              nothing in the model.
 656  
 657          Raises:
 658              ToyBWRInputError: E-E13, ``types`` is a str, another kind than a list or tuple, holds a
 659                  non-str element or an unknown name; then E-E14, the data file has no assembly
 660                  loadings (no ``loading_basis``; data files before 2.2.0 have none).
 661          """
 662          ctx = self._ctx("fuel_loadings(types)")
 663          ft = self.data["fuel_types"]
 664          names = checks.as_fuel_type_names(types, ft, ctx)                  # E-E13
 665          if "loading_basis" not in self.data:                                # E-E14
 666              raise ToyBWRInputError(f"{ctx}: the data file has no assembly loadings (no loading_basis); data "
 667                                     f"files before 2.2.0 have none")
 668          return {t: {k: float(ft[t][k]) for k in checks.LOADING_KEYS} for t in names}
 669  
 670      # -- physics ------------------------------------------------------------
 671      def kinf_hot(self, t, E):
 672          """Hot k-inf of fuel type index t at exposure E (arrays of the same shape).
 673  
 674          No input checks; called on the hot path (SPEC-TECH-001 4.5).
 675          """
 676          return kinf_two_mode(E, self.tp["k0"][t], self.tp["E_bo"][t], self.tp["k_peak"][t], self.tp["b"][t])
 677  
 678      def kinf_cold(self, t, E):
 679          """Cold (unrodded) k-inf of fuel type t at exposure E.
 680  
 681          No input checks; called on the hot path (SPEC-TECH-001 4.5).
 682          """
 683          return self.kinf_hot(t, E) + self.tp["cold_swing0"][t] - self.tp["cold_swing_slope"][t] * E
 684  
 685      def rod_fraction(self, x, rank):
 686          """Node rod-insertion fractions for rod-search parameters x (P,) and rod-group keys rank (P, n_groups).
 687  
 688          A rod group is a bladed control cell and its mirror image across the core diagonal (octant
 689          symmetry); both get the same fraction. The nodes of unbladed cells get 0 whatever x and rank
 690          are (SPEC-COMP-M4.13-CELLS 4 item 1).
 691  
 692          mode "sequence": rank is the cell's place in the rod order (0 = first in) and the
 693          cell fraction is clip(x - rank, 0, 1), so x = 2.4 means the first two cells fully inserted
 694          and the third 40 % inserted.  mode "ceiling": rank is the cell's all-rods-out power over the
 695          hottest cell's power (p in (0, 1]) and the cell fraction is clip((p - 1 + x) / width, 0, 1):
 696          x sets a power ceiling, and every cell above it is rodded in proportion to its excess, so the
 697          hottest cells are rodded first and deepest.  Returns (P, n_pos).
 698          P is the number of loadings in the batch, 1 or more.
 699  
 700          No input checks; called on the hot path (SPEC-TECH-001 4.5).
 701          """
 702          if self.ctl["mode"] == "sequence":
 703              f = np.clip(x[:, None] - rank, 0.0, 1.0)
 704          else:
 705              f = np.clip((rank - 1.0 + x[:, None]) / self.ctl["ceiling_width"], 0.0, 1.0)
 706          # cell_group is -1 on unbladed cells; the mask makes sure that index never leaks a fraction
 707          return f[:, self.cell_group][:, self.cell] * self._node_bladed
 708  
 709      def haling_shape(self, t, E0, n_iter=60, damp=0.1):
 710          """Haling target power shape (P, n_pos), mean 1, for fuel types t and BOC exposures E0.
 711  
 712          The Haling shape is the power shape that, held constant over the whole cycle, reproduces
 713          itself as the all-rods-out shape at the end of the cycle (target exposure): p = shape of
 714          k-inf(E0 + p * E_target).  Found by damped fixed-point iteration from a flat shape.
 715          P is the number of loadings in the batch, 1 or more.
 716  
 717          No input checks; called on the hot path (SPEC-TECH-001 4.5).
 718          """
 719          p = np.ones_like(E0, dtype=float)
 720          phi = None
 721          for _ in range(n_iter):
 722              kin = self.kinf_hot(t, E0 + p * self.target_E)
 723              _, phi = self._solve("hot", kin, phi0=phi)
 724              pn = phi * kin
 725              p = (1.0 - damp) * p + damp * pn / pn.mean(axis=1, keepdims=True)
 726          return p
 727  
 728      def critical_search(self, kin, phi_aro, keff_aro, x0, phi0=None, p_target=None):
 729          """Find the rod pattern that holds hot k-eff at k_crit for nodal k-inf kin (P, n_pos).
 730  
 731          Rod groups (a bladed control cell and its mirror image across the diagonal, octant symmetry;
 732          unbladed cells are in no group and their nodes enter no key, SPEC-COMP-M4.13-CELLS 4) are
 733          keyed, highest first, by control "rank_by": "haling" (default) uses the ratio of the group's
 734          mean all-rods-out power to its mean Haling target power p_target (P, n_pos), so rods go
 735          first where the power most exceeds the Haling target; "power" uses the mean all-rods-out
 736          power; "kinf" the mean unrodded hot k-inf.  Mode "sequence" inserts the groups in that
 737          order; mode "ceiling" rods every group whose key exceeds a ceiling in proportion to its
 738          excess.  A rodded node has hot k-inf reduced by f * rod_worth_hot (f = insertion
 739          fraction, an axial-average stand-in for the rod depth).  The search finds the
 740          sequence position x in [0, n_groups] with k-eff(x) = k_crit by a bracketed secant
 741          (regula falsi, Illinois variant) on the patterns whose all-rods-out k-eff exceeds k_crit.
 742          x0 (P,) is the starting guess (the previous state's x); phi0 an optional warm-start flux.
 743          Returns (x (P,), keff (P,), phi (P, n_pos), f_node (P, n_pos)); patterns that need no
 744          rods get x = 0 and the all-rods-out solution.
 745          P is the number of loadings in the batch, 1 or more.
 746  
 747          No input checks; called on the hot path (SPEC-TECH-001 4.5).
 748          """
 749          ctl = self.ctl
 750          kc, W, tol = ctl["k_crit"], ctl["rod_worth_hot_dk_inf"], ctl["search_tol_dk"]
 751          P = len(kin)
 752          gsize = self.cell_size @ self.group_onehot
 753          gmean = lambda v: ((v @ self.cell_onehot) @ self.group_onehot) / gsize   # group mean of a nodal field
 754          how = ctl.get("rank_by", "haling")
 755          if how == "kinf":
 756              key = gmean(kin)
 757          elif how == "power" or p_target is None:
 758              key = gmean(phi_aro * kin)
 759          else:
 760              pw = phi_aro * kin
 761              key = gmean(pw / pw.mean(axis=1, keepdims=True)) / gmean(p_target)
 762          if ctl["mode"] == "sequence":
 763              rank = np.empty((P, self.n_groups))
 764              rank[np.arange(P)[:, None], np.argsort(-key, axis=1, kind="stable")] = np.arange(self.n_groups)
 765              xmax = float(self.n_groups)
 766          else:
 767              rank = key / key.max(axis=1, keepdims=True)
 768              xmax = 1.0 + ctl["ceiling_width"]
 769          x = np.zeros(P)
 770          keff = keff_aro.copy()
 771          phi = phi_aro.copy()
 772          act = np.flatnonzero(keff_aro > kc + tol)
 773          if len(act) == 0:
 774              return x, keff, phi, np.zeros_like(kin)
 775          n = len(act)
 776          xlo, klo = np.zeros(n), keff_aro[act].copy()
 777          xhi, khi = np.full(n, np.nan), np.full(n, np.nan)
 778          xa = np.clip(x0[act], 0.05 * xmax, xmax)
 779          ph = (phi0 if phi0 is not None else phi_aro)[act].copy()
 780          ka = klo.copy()
 781          side = np.zeros(n, int)
 782          todo = np.arange(n)                      # patterns (indices into act) still searching
 783          for it in range(ctl["max_iter"]):
 784              rows = act[todo]
 785              kt, pt = self._solve("hot", kin[rows] - W * self.rod_fraction(xa[todo], rank[rows]),
 786                                   phi0=ph[todo], rows=rows)
 787              ka[todo], ph[todo] = kt, pt
 788              above = kt > kc
 789              # bracket update (Illinois variant: halve the kept end's offset when one end is kept twice)
 790              xlo[todo] = np.where(above, xa[todo], xlo[todo])
 791              klo[todo] = np.where(above, kt, klo[todo])
 792              xhi[todo] = np.where(~above, xa[todo], xhi[todo])
 793              khi[todo] = np.where(~above, kt, khi[todo])
 794              st = side[todo]
 795              klo[todo] = np.where(~above & (st == -1), kc + 0.5 * (klo[todo] - kc), klo[todo])
 796              khi[todo] = np.where(above & (st == 1), kc + 0.5 * (khi[todo] - kc), khi[todo])
 797              side[todo] = np.where(above, 1, -1)
 798              go = (np.abs(kt - kc) > tol) & ~(above & (xa[todo] >= xmax))   # not converged and rods left
 799              todo = todo[go]
 800              if len(todo) == 0 or it == ctl["max_iter"] - 1:
 801                  break
 802              have = np.isfinite(khi[todo])
 803              x_sec = xlo[todo] + (klo[todo] - kc) * (np.where(have, xhi[todo], 0.0) - xlo[todo]) / np.where(have, klo[todo] - khi[todo], 1.0)
 804              # not bracketed yet: extrapolate along the line through (0, k_aro) and the last point
 805              x_ext = xa[todo] + (ka[todo] - kc) * xa[todo] / np.maximum(keff_aro[act[todo]] - ka[todo], 1e-6) * 1.1
 806              xa[todo] = np.clip(np.where(have, x_sec, x_ext), 0.0, xmax)
 807          x[act], keff[act], phi[act] = xa, ka, ph
 808          return x, keff, phi, self.rod_fraction(x, rank)
 809  
 810      def state_solve(self, kin, phi0=None, x0=None, phi_r0=None, p_target=None):
 811          """Hot solves at one depletion state: all-rods-out, then the critical rod search.
 812  
 813          kin: (P, n_pos) unrodded hot k-inf; phi0, phi_r0: warm-start fluxes (ARO, rodded);
 814          x0: (P,) first guess of the rod position.  With control disabled the rodded results
 815          equal the all-rods-out ones.
 816          Returns (keff_aro, phi_aro, x, keff_rod, phi_rod, rpf) with rpf the rodded power shape
 817          (mean 1), the shape used for depletion and the bundle power limit.
 818          P is the number of loadings in the batch, 1 or more.
 819  
 820          No input checks; called on the hot path (SPEC-TECH-001 4.5).
 821          """
 822          k_aro, phi = self._solve("hot", kin, phi0=phi0)
 823          if not self.ctl["enabled"]:
 824              rpf = phi * kin
 825              return k_aro, phi, np.zeros(len(kin)), k_aro, phi, rpf / rpf.mean(axis=1, keepdims=True)
 826          x0 = np.full(len(kin), self.ctl["x_guess"]) if x0 is None else x0
 827          x, k_rod, phi_r, f = self.critical_search(kin, phi, k_aro, x0, phi_r0, p_target)
 828          rpf = phi_r * (kin - self.ctl["rod_worth_hot_dk_inf"] * f)
 829          return k_aro, phi, x, k_rod, phi_r, rpf / rpf.mean(axis=1, keepdims=True)
 830  
 831      def evaluate_patterns(self, pat):
 832          """Run the cycle model for loading patterns pat (P, n_pos) of candidate ids.  Returns a dict of results.
 833  
 834          Looks up each candidate's fuel type, BOC exposure and fresh-fuel cost and calls
 835          ``evaluate_loading``; see there for the keys.  P is the number of loadings in the batch,
 836          1 or more; a 1D ``pat`` of length n_pos is a batch of one (F-0022 A).  The state arrays
 837          have shape (P, n_steps + 1) (``keff``, ``keff_rod``, ``rod_x``, ``search_converged``) and
 838          (P, n_steps + 1, n_pos) (``rpf_states``, ``E_states``); ``n_steps`` is the problem's window
 839          (SPEC-COMP-MC01-FUELLIB 3.4.1).
 840  
 841          Raises ToyBWRInputError for ids that are not integers, of the wrong shape, an empty batch,
 842          an id outside the inventory, or a candidate loaded twice in one loading (E-E04).
 843          """
 844          pat = checks.as_patterns(pat, self.n_pos, self.n_cand, self._ctx("evaluate_patterns(pat)"))
 845          # the fuel types and exposures built from valid candidate ids are valid by construction, so
 846          # the unchecked core is called directly (SPEC-COMP-M4.3-CHECKS 4)
 847          return self._evaluate_loading(self.cand_type[pat], self.cand_E0[pat], None,
 848                                        self.cand_cost[pat].sum(axis=1), self.cand_fresh[pat].sum(axis=1))
 849  
 850      def evaluate_loading(self, t, E0, fresh=None, cost=None, n_fresh=None):
 851          """Run the cycle model for loadings given per position.  Returns a dict of results.
 852  
 853          Checks the inputs first (E-E05 to E-E07, SPEC-TECH-001 4.3) and raises ToyBWRInputError for
 854          a bad one; then runs ``_evaluate_loading``. A single loading may be given as 1D arrays
 855          (``t``, ``E0``, ``fresh`` of shape (n_pos,), ``cost`` and ``n_fresh`` scalars or (1,)); it is
 856          a batch of one, and every result keeps its batch axis (F-0022 A).
 857  
 858          P is the number of loadings in the batch, 1 or more.
 859          t:  (P, n_pos) fuel-type index per position (index into ``self.types``).
 860          E0: (P, n_pos) BOC exposure per position (GWd/t).
 861          fresh: optional (P, n_pos) bool, True where the bundle is fresh; used for the fresh-fuel cost
 862                 and count when cost / n_fresh are not given (default: no fresh bundles). On a problem
 863                 built with a selection, a fresh position must hold a type of ``fresh_types`` (E-E12).
 864          cost, n_fresh: optional (P,) values put in the result as they are.
 865  
 866          At each depletion state: an all-rods-out (ARO) hot solve gives k-eff ARO (for the cycle
 867          length); a critical search (``critical_search``) then finds the rod pattern that holds
 868          hot k-eff at k_crit, and that rodded power shape is used for the bundle power limit and the
 869          depletion step.  With control "pc" on, each step uses the mean of the start-of-step shape
 870          and the rodded shape predicted at the end of the step (predictor-corrector).
 871          Keys: keff (P, steps+1) all-rods-out hot k-eff; keff_rod (P, steps+1) rodded hot k-eff;
 872          rod_x (P, steps+1) rod-search parameter x of the critical search; p_haling (P, n_pos) Haling
 873          target shape (None unless rank_by is "haling");
 874          L_efpd, shortfall, pbpr (peak bundle power over the bundle power limit), rpf_max (both the
 875          worst over the states up to the target, rodded shapes), sdm, R, k_stuck, cost, n_fresh,
 876          violations (P, 2) normalized (bundle power, SDM), cv,
 877          rpf_boc (P, n_pos) BOC all-rods-out shape, rpf_states (P, steps+1, n_pos) rodded shapes,
 878          n_lim (number of states up to the first one at or past the target), E_states (P, steps+1, n_pos)
 879          nodal exposures at each state, E_target (P, n_pos) nodal exposures at the target (EOC).
 880          From 1.0.0 also (SPEC-TECH-001 3.4): model_version (str, the identifier, with ``.modified``
 881          when ``ctl`` or ``lim`` were changed after loading); n_solve_unconverged (int64 (P,), solves
 882          of each loading that stopped at the iteration cap); search_converged (bool (P, steps+1),
 883          whether each state's rod search ended within ``search_tol_dk`` of ``k_crit``). A loading with
 884          n_solve_unconverged > 0 or a False in search_converged has numbers that rest on an
 885          unconverged solve or search.
 886          From 2.2.0 also (SPEC-COMP-MC02-EXTRAP 3.5): L_extrapolated (bool (P,), True when hot k-eff is
 887          still at or above k_target at the last state, so L_efpd was extrapolated past the window, with
 888          no upper limit; ``_cycle_length``); L_extrap_efpd (float (P,), how far past the last state
 889          L_efpd reaches, EFPD; 0.0 where not extrapolated).
 890          """
 891          t, E0, fresh, cost, n_fresh = checks.as_loading(
 892              t, E0, fresh, cost, n_fresh, n_pos=self.n_pos, types=self.types, kinf_hot=self.kinf_hot,
 893              kinf_cold=self.kinf_cold, ctx=lambda arg: self._ctx(f"evaluate_loading({arg})"),
 894              fresh_types=self._selection)
 895          return self._evaluate_loading(t, E0, fresh, cost, n_fresh)
 896  
 897      def _evaluate_loading(self, t, E0, fresh, cost, n_fresh):
 898          """The unchecked core of ``evaluate_loading`` (SPEC-COMP-M4.3-CHECKS 4).
 899  
 900          P is the number of loadings in the batch, 1 or more; n_pos is the number of core positions.
 901  
 902          Args:
 903              t: int (P, n_pos) fuel-type indexes.  E0: float (P, n_pos) BOC exposures, GWd/t.
 904              fresh: None or bool (P, n_pos).  cost, n_fresh: None or (P,) arrays.
 905  
 906          Returns:
 907              The result dict of ``evaluate_loading``.
 908  
 909          No input checks: the callers (``evaluate_loading`` after its checks, ``evaluate_patterns``)
 910          pass valid batch arrays.
 911  
 912          The seam counts solves at their cap into ``self._cap_count`` during the call; it is set back
 913          to None at the end, also on an error (STAMP 4.4).
 914          """
 915          self._cap_count = np.zeros(len(t), np.int64)
 916          try:
 917              r = self._cycle(t, E0, fresh, cost, n_fresh)
 918              r.update(self._finish_diagnostics(r["keff"], r["keff_rod"], self._cap_count))
 919          finally:
 920              self._cap_count = None
 921          return r
 922  
 923      def _cycle(self, t, E0, fresh, cost, n_fresh):
 924          """The cycle model of ``_evaluate_loading`` (the v0 body of ``evaluate_loading``, unchanged).
 925  
 926          P is the number of loadings in the batch, 1 or more; n_pos is the number of core positions.
 927  
 928          Args:
 929              t: int (P, n_pos) fuel-type indexes.  E0: float (P, n_pos) BOC exposures, GWd/t.
 930              fresh: None or bool (P, n_pos).  cost, n_fresh: None or (P,) arrays; when either is None,
 931                  it is computed from ``fresh`` (no fresh fuel when ``fresh`` is None too).
 932  
 933          Returns:
 934              The result dict of ``evaluate_loading`` without the diagnostic keys and ``model_version``,
 935              which ``_evaluate_loading`` adds through ``_finish_diagnostics``.
 936  
 937          Raises:
 938              Nothing of its own; numpy errors on arrays of the wrong shape or dtype.
 939  
 940          No input checks; called on the hot path (SPEC-TECH-001 4.5).
 941          """
 942          P = len(t)
 943          if cost is None or n_fresh is None:
 944              fr = np.zeros(t.shape, bool) if fresh is None else fresh
 945              cost = np.where(fr, self.tp["cost_Musd"][t], 0.0).sum(axis=1) if cost is None else cost
 946              n_fresh = fr.sum(axis=1) if n_fresh is None else n_fresh
 947          lim = self.lim
 948          E = E0.copy()
 949          S = self.n_steps
 950          E_states = np.empty((P, S + 1, self.n_pos))
 951          keff = np.empty((P, S + 1))
 952          keff_rod = np.empty((P, S + 1))
 953          rod_x = np.zeros((P, S + 1))
 954          rpf_states = np.empty((P, S + 1, self.n_pos))
 955          rpfm = np.zeros(P)
 956          n_lim_steps = min(self.n_steps, int(np.ceil(self.target_E / self.dE - 1e-9))) + 1  # states up to the first one at or past the target
 957          phi = phi_r = None
 958          x_prev = np.full(P, self.ctl["x_guess"])
 959          rpf_boc = None
 960          p_hal = self.haling_shape(t, E) if self.ctl.get("rank_by", "haling") == "haling" else None
 961          for s in range(S + 1):
 962              kin = self.kinf_hot(t, E)
 963              keff[:, s], phi, rod_x[:, s], keff_rod[:, s], phi_r, rpf = self.state_solve(kin, phi, x_prev, phi_r, p_hal)
 964              x_prev = np.where(rod_x[:, s] > 0, rod_x[:, s], x_prev)
 965              if s == 0:
 966                  rpf_boc = phi * kin / (phi * kin).mean(axis=1, keepdims=True)
 967              rpf_states[:, s] = rpf
 968              E_states[:, s] = E
 969              if s < n_lim_steps:
 970                  rpfm = np.maximum(rpfm, rpf.max(axis=1))
 971              if s < S:
 972                  if self.ctl["enabled"] and self.ctl["pc"]:
 973                      # predictor-corrector: deplete with the mean of the start shape and the rodded
 974                      # shape predicted at the end of the step
 975                      *_, rpf_end = self.state_solve(self.kinf_hot(t, E + rpf * self.dE), phi, x_prev, phi_r, p_hal)
 976                      E = E + 0.5 * (rpf + rpf_end) * self.dE
 977                  else:
 978                      E = E + rpf * self.dE
 979          L = self._cycle_length(keff)
 980          # the cycle length was extrapolated past the last state (the "end" case of _cycle_length);
 981          # how far, in EFPD (SPEC-COMP-MC02-EXTRAP 3.5)
 982          ext = keff[:, -1] >= self.k_target
 983          # cold shutdown margin at BOC with the highest-worth rod stuck out, minus R. Only bladed
 984          # nodes are rodded cold, and only a bladed cell can be stuck; a stuck quarter-core cell is the
 985          # symmetric set of its blades (SPEC-COMP-M4.13-CELLS 4 items 3 and 4)
 986          kc = self.kinf_cold(t, E0)
 987          rodded = kc - lim["rod_worth_dk_inf"] * self._node_bladed
 988          score = (kc * self.importance) @ self.cell_onehot        # (P, n_cells) first-order worth estimate
 989          score[:, ~self.cell_bladed] = -np.inf
 990          top = np.argsort(-score, axis=1)[:, :2]
 991          k_stuck = np.zeros(P)
 992          for m in range(top.shape[1]):
 993              stuck = self.cell[None, :] == top[:, m:m + 1]
 994              kk, _ = self._solve("cold", np.where(stuck, kc, rodded))
 995              k_stuck = np.maximum(k_stuck, kk)
 996          n_lim = n_lim_steps
 997          R = np.maximum(0.0, keff[:, :n_lim].max(axis=1) - keff[:, 0])
 998          sdm = 1.0 - k_stuck - R
 999          viol = np.stack([
1000              np.maximum(0.0, rpfm * self.p_assy / lim["bundle_power_limit_MWt"] - 1.0),
1001              np.maximum(0.0, lim["SDM_min"] - sdm) / lim["SDM_min"],
1002          ], axis=1)
1003          L_efpd = L * self.efpd_per_gwdt
1004          target = self.target_E * self.efpd_per_gwdt
1005          return dict(keff=keff, keff_rod=keff_rod, rod_x=rod_x, L_efpd=L_efpd, shortfall=np.maximum(0.0, target - L_efpd),
1006                      pbpr=rpfm * self.p_assy / lim["bundle_power_limit_MWt"], rpf_max=rpfm, sdm=sdm, R=R, k_stuck=k_stuck,
1007                      cost=cost, n_fresh=n_fresh,
1008                      violations=viol, cv=viol.sum(axis=1), p_haling=p_hal, rpf_boc=rpf_boc, rpf_states=rpf_states,
1009                      n_lim=n_lim, E_states=E_states, E_target=self._exposure_at_target(E_states),
1010                      L_extrapolated=ext,
1011                      L_extrap_efpd=np.where(ext, (L - S * self.dE) * self.efpd_per_gwdt, 0.0))
1012  
1013      def _exposure_at_target(self, E_states):
1014          """Nodal exposures (P, n_pos) when the core-average exposure gain reaches the target.
1015  
1016          The core-average gain over one depletion step is dE (the rodded shapes have mean 1), so the
1017          target lies a fixed fraction of the way between two states; the nodal exposures are
1018          interpolated linearly between those states (or extrapolated with the last step if the
1019          target lies past the last state).  P is the number of loadings in the batch, 1 or more.
1020  
1021          No input checks; called on the hot path (SPEC-TECH-001 4.5).
1022          """
1023          S = E_states.shape[1] - 1
1024          j = min(int(np.floor(self.target_E / self.dE + 1e-12)), S - 1)
1025          w = self.target_E / self.dE - j
1026          return E_states[:, j] + w * (E_states[:, j + 1] - E_states[:, j])
1027  
1028      def _cycle_length(self, keff):
1029          """Core-average cycle exposure (GWd/t) where hot k-eff falls to k_target.
1030  
1031          Uses the last state with k >= k_target and interpolates linearly to the
1032          next state.  If k-eff is still at or above k_target at the last state (n_steps * dE), the
1033          length is extrapolated past the window with no upper limit, in two segments
1034          (SPEC-COMP-MC02-EXTRAP 3.2; decision #33): up to two extra steps with the last step's slope
1035          (floored at -1e-4 per GWd/t), exactly as in 2.1.0, whose cap was (n_steps + 2) * dE; beyond
1036          that, the excess k-eff left at that point is extrapolated with the steeper of the last step's
1037          slope and the linear-reactivity slope ``lin_slope``.  A length below the old cap is therefore
1038          the 2.1.0 value bit for bit, and one that reached it is now at least the cap, finite and
1039          growing with k-eff at the last state.  If k-eff never reaches k_target, the length
1040          is extrapolated back from the peak with the linear-reactivity slope
1041          (it can be negative, so the shortfall keeps a gradient).
1042  
1043          Args:
1044              keff: hot all-rods-out k-eff per state, (P, n_steps + 1).
1045  
1046          Returns:
1047              The cycle length of each loading, GWd/t, (P,).
1048  
1049          No input checks; called on the hot path (SPEC-TECH-001 4.5).
1050          """
1051          P, n = keff.shape
1052          Ex = np.arange(n) * self.dE
1053          above = keff >= self.k_target
1054          last = np.where(above.any(axis=1), n - 1 - np.argmax(above[:, ::-1], axis=1), -1)
1055          L = np.empty(P)
1056          for case in ("mid", "end", "none"):
1057              m = (last >= 0) & (last < n - 1) if case == "mid" else (last == n - 1) if case == "end" else last < 0
1058              if not m.any():
1059                  continue
1060              r = np.flatnonzero(m)
1061              if case == "mid":
1062                  j = last[r]
1063                  k1, k2 = keff[r, j], keff[r, j + 1]
1064                  L[r] = Ex[j] + self.dE * (k1 - self.k_target) / (k1 - k2)
1065              elif case == "end":
1066                  slope = np.minimum((keff[r, -1] - keff[r, -2]) / self.dE, -1e-4)   # 2.1.0, unchanged
1067                  d = (keff[r, -1] - self.k_target) / -slope                         # 2.1.0 distance past the last state
1068                  # past the old cap (Ex[-1] + 2 dE): the rest of the excess, at the steeper of the
1069                  # last step's slope and the LRM slope (SPEC-COMP-MC02-EXTRAP 3.2)
1070                  past = 2 * self.dE + np.maximum(keff[r, -1] - self.k_target + 2 * self.dE * slope, 0.0) \
1071                      / np.maximum(-slope, self.lin_slope)
1072                  L[r] = Ex[-1] + np.where(d >= 2 * self.dE, past, d)
1073              else:
1074                  jp = np.argmax(keff[r], axis=1)
1075                  L[r] = Ex[jp] - (self.k_target - keff[r, jp]) / self.lin_slope
1076          return L
````
