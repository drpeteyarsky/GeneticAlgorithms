# Appendix B. `toybwr/model.py`, lines 328–974

The class `ToyBWR`, from the banner comment before it to the end of the file.

- Tag `2.0.0`, commit `dbafa59` (`dbafa5964614b95a5d227829987c99d0d2407fb8`).
- SHA-256 of the whole file `toybwr/model.py` at the tag: `70d0b28cf546132fa367368c10370dee286cea1e5ca94ee53c33ee0a66dd0f4e`.
- Lines 328 to 974 of 974.

This listing is exact for version 2.0.0.  It is generated from the tag by `make_listings.py` and is regenerated for any later version; do not edit it by hand.  Comments in the source cite the developers' internal design records by identifier; those records are not part of this document.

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
346      Control cells (SPEC-COMP-M4.13-CELLS 4): ``cell`` (n_pos,) is each position's cell, bladed or
347      not, and ``n_cells`` the number of cells; ``cell_bladed`` (n_cells,) bool is True where the cell
348      has a blade; ``cell_group`` (n_cells,) is the rod group of a bladed cell and -1 for an unbladed
349      one; ``group_onehot`` (n_cells, n_groups) has zero rows for unbladed cells; ``cell_onehot`` and
350      ``cell_size`` are as before.
351      """
352  
353      def __init__(self, path=DATA_PATH):
354          """Load the data file at ``path``, check it and precompute operators and tables.
355  
356          Args:
357              path: the data file (JSON, SPEC-TECH-001 3.5); default ``DATA_PATH``.
358  
359          Raises:
360              OSError: the file cannot be opened (E-L01).
361              ToyBWRInputError: the file is not valid JSON (E-L02) or breaks a load-time rule
362                  (E-L03 to E-L15, SPEC-TECH-001 4.2), in that order.
363          """
364          self._data_name = os.path.basename(path)          # message context (4.1)
365          with open(path) as f:
366              try:
367                  d = json.load(f)
368              except json.JSONDecodeError as e:
369                  raise checks.json_error(self._data_name, e) from None
370          checks.check_data(d, self._data_name)              # E-L03 to E-L12, before any derived value
371          self.data = d
372          g = d["geometry"]
373          if "quarter_row_lengths" in g:
374              # explicit staircase outline: number of fuel nodes in each quarter-core row, from the
375              # symmetry plane outward (used by the larger core variants); checked by E-L06
376              rows = [int(r) for r in g["quarter_row_lengths"]]
377              n = max(len(rows), rows[0])
378              self.mask = np.zeros((n, n), bool)
379              for i, r in enumerate(rows):
380                  self.mask[i, :r] = True
381          else:
382              n, R = g["quarter_grid"], g["core_radius_nodes"]
383              ii, jj = np.meshgrid(np.arange(n), np.arange(n), indexing="ij")
384              self.mask = (ii + 0.5) ** 2 + (jj + 0.5) ** 2 <= R * R
385          self.h = g["node_width_cm"]
386          hot, cold = d["diffusion"]["hot"], d["diffusion"]["cold"]
387          self.hot = dict(D=hot["D_cm"], sigma_a=hot["sigma_a_per_cm"], h=self.h, albedo=hot["albedo"], symmetry="quarter")
388          self.cold = dict(D=cold["D_cm"], sigma_a=cold["sigma_a_per_cm"], h=self.h, albedo=cold["albedo"], symmetry="quarter")
389          A_h, self.nodes = build_operator(self.mask, self.hot)
390          A_c, _ = build_operator(self.mask, self.cold)
391          self.Ainv_hot, self.Ainv_cold = np.linalg.inv(A_h), np.linalg.inv(A_c)
392          # Chebyshev bounds: uniform-core dominance ratio plus a margin for heterogeneous loadings
393          self.beta_hot = min(0.995, dominance_estimate(self.Ainv_hot) + 0.03)
394          self.beta_cold = min(0.995, dominance_estimate(self.Ainv_cold) + 0.03)
395          self.n_pos = len(self.nodes)
396          # fixed loading order: positions from the core centre outward
397          r = np.hypot(self.nodes[:, 0] + 0.5, self.nodes[:, 1] + 0.5)
398          self.order = np.lexsort((self.nodes[:, 1], self.nodes[:, 0], np.round(r, 6)))
399          # control cells (SPEC-COMP-M4.13-CELLS 3, 4): blades centred on the core centre, so the
400          # blocks are offset by cs // 2; the centre cell holds 1 quarter node, a plane cell 2
401          cs = g["control_cell"]
402          blk = np.stack([(self.nodes[:, 0] + cs // 2) // cs, (self.nodes[:, 1] + cs // 2) // cs], axis=1)
403          _, self.cell = np.unique(blk[:, 0] * 1000 + blk[:, 1], return_inverse=True)
404          self.n_cells = self.cell.max() + 1
405          self.cell_onehot = np.eye(self.n_cells)[self.cell]            # (n_pos, n_cells)
406          self.cell_size = self.cell_onehot.sum(axis=0)                  # nodes per cell in the quarter
407          cell_blk = np.array([blk[self.cell == c][0] for c in range(self.n_cells)])
408          # full-core assemblies per cell: a quarter node of the centre cell stands for 4 full-core
409          # assemblies of that cell, of a plane cell for 2, of an interior cell for 1. Used only to
410          # decide which cells have a blade; no weighting uses it (CELLS 5).
411          mult = np.where((cell_blk == 0).all(axis=1), 4, np.where((cell_blk == 0).any(axis=1), 2, 1))
412          self._cell_assemblies = (self.cell_size * mult).astype(int)
413          self.cell_bladed = self._cell_assemblies == cs * cs           # (n_cells,) bool, public
414          self._node_bladed = self.cell_bladed[self.cell]                # (n_pos,) bool
415          # octant symmetry of the rod pattern: a bladed cell and its mirror image across the diagonal
416          # form one rod group and always share one insertion fraction; unbladed cells are in no group
417          lookup = {tuple(b_): c for c, b_ in enumerate(cell_blk)}
418          mirror = np.array([lookup[(b_[1], b_[0])] for b_ in cell_blk])
419          assert np.array_equal(self.cell_bladed, self.cell_bladed[mirror]), "blade set is not octant-symmetric"
420          rep_ = np.minimum(np.arange(self.n_cells), mirror)
421          keys = np.unique(rep_[self.cell_bladed])
422          # -1 for an unbladed cell, so no ``cell_group[cell] == g`` test counts its nodes in a group
423          self.cell_group = np.where(self.cell_bladed, np.searchsorted(keys, rep_), -1)
424          self.n_groups = np.int64(len(keys))
425          self.group_onehot = (self.cell_group[:, None] == np.arange(self.n_groups)[None, :]).astype(float)   # (n_cells, n_groups); zero rows for unbladed cells
426          # first-order importance (flux^2 of a uniform cold core) for picking the stuck rod
427          _, phi0 = _power_iteration(self.Ainv_cold, np.ones((1, self.n_pos)), tol=1e-12, max_iter=20000)
428          self.importance = phi0[0] ** 2
429          # fuel tables
430          self.types = sorted(d["fuel_types"])
431          ft = d["fuel_types"]
432          self.tp = {k: np.array([ft[t][k] for t in self.types]) for k in
433                     ("k0", "E_bo", "k_peak", "b", "cold_swing0", "cold_swing_slope", "cost_Musd")}
434          inv = d["inventory"]
435          self.n_cand = len(inv)
436          self.cand_type = np.array([self.types.index(a["type"]) for a in inv])
437          self.cand_E0 = np.array([a["exposure"] for a in inv], float)
438          self.cand_batch = np.array([a["batch"] for a in inv])
439          self.cand_fresh = self.cand_batch == "fresh"
440          self.cand_cost = np.where(self.cand_fresh, self.tp["cost_Musd"][self.cand_type], 0.0)
441          cy = d["cycle"]
442          self.dE, self.n_steps = cy["dE_step_GWd_t"], cy["n_steps"]
443          self.k_target = cy["k_target"]
444          self.p_assy = cy["assembly_power_MWt"]
445          self.efpd_per_gwdt = 1000.0 * cy["assembly_mass_tHM"] / self.p_assy
446          self.target_E = cy["target_EFPD"] / self.efpd_per_gwdt
447          self.lin_slope = cy["linear_slope_dk_per_GWd_t"]
448          self.lim = d["limits"]
449          self.ctl = dict(d["control"])
450          ref = d.get("reference_pattern")
451          self.reference_pattern = None if ref is None else np.array(ref, int)
452          self._validate()
453          # version stamp (SPEC-COMP-M4.4-STAMP 3.2): after every check, because the canonical JSON
454          # refuses NaN with a bare ValueError that E-L05 reports better
455          self.data_path = os.path.abspath(path)
456          self.data_sha256 = data_sha256(self.data)
457          self.data_is_released = self.data_sha256 in RELEASED_DATA_SHA256.values()
458          self.version = _identifier(self.data_sha256, self.data_is_released)
459          self._ctl0 = copy.deepcopy(self.ctl)
460          self._lim0 = copy.deepcopy(self.lim)
461          # solver seam (SPEC-COMP-M4.4-STAMP 4.1, 4.4)
462          self._solver = _SOLVER
463          self._cap_count = None
464  
465      def _validate(self):
466          """Load-time rules that need derived values: E-L13 to E-L15 (SPEC-TECH-001 4.2).
467  
468          Every other load-time rule runs earlier, in ``checks.check_data``, so no condition is tested
469          twice (SPEC-COMP-M4.3-CHECKS 3). The messages keep their v0 wording.
470  
471          Raises:
472              ToyBWRInputError: fewer candidates than positions (E-L13), a bad reference pattern
473                  (E-L14), or k-inf that goes non-positive within a cycle (E-L15).
474          """
475          if self.n_cand < self.n_pos:
476              raise ToyBWRInputError(f"inventory has {self.n_cand} candidates, fewer than the {self.n_pos} core positions")
477          rp = self.reference_pattern
478          if rp is not None and (rp.shape != (self.n_pos,) or rp.min() < 0 or rp.max() >= self.n_cand
479                                 or len(np.unique(rp)) != self.n_pos):
480              raise ToyBWRInputError("reference_pattern must list n_pos distinct candidate ids, one per position")
481          kmin = self.kinf_hot(self.cand_type, self.cand_E0 + self.n_steps * self.dE * 3).min()
482          if kmin <= 0:
483              raise ToyBWRInputError("k-inf curves go non-positive within the exposure range of a cycle")
484  
485      def _solve(self, which, kin, phi0=None, tol=1e-6, *, rows=None):
486          """The solver seam: one eigenvalue solve of an evaluation (SPEC-TECH-001 2.4; STAMP 4.1).
487  
488          Args:
489              which: "hot" (``Ainv_hot``, ``beta_hot``) or "cold" (``Ainv_cold``, ``beta_cold``).
490              kin: (P, n_pos) nodal k-inf of the rows to solve.
491              phi0: optional (P, n_pos) warm start.
492              tol: stop tolerance (1e-6 in an evaluation).
493              rows: keyword only, private: int (P,) rows of the evaluation that these rows are, for
494                  the cap count; None means 0..P-1.
495  
496          Returns:
497              (keff (P,), phi (P, n_pos)) with phi normalised to mean 1, as ``power_iteration``.
498  
499          Raises:
500              ValueError: ``self._solver`` names no method of ``_SOLVERS`` (the message lists them),
501                  or ``which`` is neither "hot" nor "cold".
502  
503          The method is looked up in ``_SOLVERS`` at each call, so a patch of the table entry or of
504          ``ToyBWR._solve`` reaches every call site (STAMP v1.1 4.1, 4.5). While an evaluation runs
505          (``self._cap_count`` is not None), each row at its iteration cap adds 1 to its loading's
506          count (STAMP 4.4). No input checks; called on the hot path (SPEC-TECH-001 4.5).
507          """
508          method = _SOLVERS.get(self._solver)
509          if method is None:
510              raise ValueError(f"unknown solve method {self._solver!r}; known methods: {', '.join(sorted(_SOLVERS))}")
511          if which == "hot":
512              Ainv, beta = self.Ainv_hot, self.beta_hot
513          elif which == "cold":
514              Ainv, beta = self.Ainv_cold, self.beta_cold
515          else:
516              raise ValueError(f"which must be 'hot' or 'cold'; got {which!r}")
517          k, phi, at_cap = method(Ainv, kin, phi0, tol, beta)
518          if self._cap_count is not None and at_cap.any():
519              r = np.arange(len(at_cap)) if rows is None else np.asarray(rows)
520              np.add.at(self._cap_count, r[at_cap], 1)
521          return k, phi
522  
523      def _finish_diagnostics(self, keff, keff_rod, cap_count):
524          """The work done once at the end of an evaluation (STAMP 3.3, 5): the F-0023 B keys and the
525          result's ``model_version``. Kept in one method so CALC-004 can time it alone.
526  
527          Args:
528              keff, keff_rod: (P, S+1) all-rods-out and rodded hot k-eff of the evaluation.
529              cap_count: int64 (P,) seam solves at their cap per loading.
530  
531          Returns:
532              {"n_solve_unconverged": cap_count, "search_converged": bool (P, S+1),
533              "model_version": str}. ``search_converged`` is True where the state needs no rods
534              (keff <= k_crit + tol) or its rod search ended within ``search_tol_dk`` of ``k_crit``,
535              and all True with control disabled; ``k_crit`` and the tolerance are read from ``ctl`` as
536              it is during the call. ``model_version`` gets ``.modified`` when ``ctl`` or ``lim``
537              differ from the copies taken at load (5.4).
538          """
539          ctl = self.ctl
540          if ctl["enabled"]:
541              kc, tol = ctl["k_crit"], ctl["search_tol_dk"]
542              sc = (keff <= kc + tol) | (np.abs(keff_rod - kc) <= tol)
543          else:
544              sc = np.ones(keff.shape, bool)
545          mv = self.version + (".modified" if (ctl != self._ctl0 or self.lim != self._lim0) else "")
546          return dict(n_solve_unconverged=cap_count, search_converged=sc, model_version=mv)
547  
548      def _ctx(self, call):
549          """The message context of a method call, e.g. ``ToyBWR.decode(keys) [bwr_toy_data.json]`` (4.1)."""
550          return f"ToyBWR.{call} [{self._data_name}]"
551  
552      # -- encoding -----------------------------------------------------------
553      def decode(self, keys):
554          """Decode the real vectors ``keys`` (P, n_cand) into loading patterns (P, n_pos) of candidate ids per position.
555  
556          The input is an encoding of a loading as a real vector, for optimizers that search a
557          continuous space: one value in [0, 1] per candidate bundle.  P is the number of loadings
558          in the batch, 1 or more.
559  
560          The candidate with the smallest value goes to the first position of the
561          fixed centre-outward order, and so on; the remaining candidates are not loaded.
562  
563          A 1D ``keys`` of length n_cand is a batch of one and gives (1, n_pos) (F-0022 A).
564          Raises ToyBWRInputError for keys that are not numbers, of the wrong shape, empty or not
565          finite (E-E01); values outside [0, 1] are allowed (E-E02).
566          """
567          keys = checks.as_keys(keys, self.n_cand, self._ctx("decode(keys)"))
568          ranked = np.argsort(keys, axis=1, kind="stable")[:, : self.n_pos]
569          pat = np.empty_like(ranked)
570          pat[:, self.order] = ranked
571          return pat
572  
573      def encode(self, pattern):
574          """Encode a loading pattern (n_pos,) of candidate ids as a real vector (n_cand,) that decodes to it.
575  
576          The result is an encoding of a loading as a real vector, for optimizers that search a
577          continuous space; ``decode`` maps it back to the same pattern.
578  
579          Raises ToyBWRInputError for a pattern that is not n_pos distinct integer candidate ids (E-E03).
580          """
581          pattern = checks.as_pattern(pattern, self.n_pos, self.n_cand, self._ctx("encode(pattern)"))
582          keys = np.full(self.n_cand, 0.99)
583          unused = np.setdiff1d(np.arange(self.n_cand), pattern)
584          keys[unused] = np.linspace(0.6, 0.99, len(unused))
585          keys[pattern[self.order]] = np.linspace(0.01, 0.5, self.n_pos)
586          return keys
587  
588      def reference_keys(self):
589          """Return the reference loading pattern of the data file as a real vector (n_cand,).
590  
591          The result is an encoding of a loading as a real vector, for optimizers that search a
592          continuous space (see ``encode``); ``decode`` maps it back to the reference pattern.
593          Raises ToyBWRInputError (a ValueError) if the data file has no reference_pattern.
594          """
595          if self.reference_pattern is None:
596              raise ToyBWRInputError("the data file has no reference_pattern")
597          return self.encode(self.reference_pattern)
598  
599      # -- physics ------------------------------------------------------------
600      def kinf_hot(self, t, E):
601          """Hot k-inf of fuel type index t at exposure E (arrays of the same shape).
602  
603          No input checks; called on the hot path (SPEC-TECH-001 4.5).
604          """
605          return kinf_two_mode(E, self.tp["k0"][t], self.tp["E_bo"][t], self.tp["k_peak"][t], self.tp["b"][t])
606  
607      def kinf_cold(self, t, E):
608          """Cold (unrodded) k-inf of fuel type t at exposure E.
609  
610          No input checks; called on the hot path (SPEC-TECH-001 4.5).
611          """
612          return self.kinf_hot(t, E) + self.tp["cold_swing0"][t] - self.tp["cold_swing_slope"][t] * E
613  
614      def rod_fraction(self, x, rank):
615          """Node rod-insertion fractions for rod-search parameters x (P,) and rod-group keys rank (P, n_groups).
616  
617          A rod group is a bladed control cell and its mirror image across the core diagonal (octant
618          symmetry); both get the same fraction. The nodes of unbladed cells get 0 whatever x and rank
619          are (SPEC-COMP-M4.13-CELLS 4 item 1).
620  
621          mode "sequence": rank is the cell's place in the rod order (0 = first in) and the
622          cell fraction is clip(x - rank, 0, 1), so x = 2.4 means the first two cells fully inserted
623          and the third 40 % inserted.  mode "ceiling": rank is the cell's all-rods-out power over the
624          hottest cell's power (p in (0, 1]) and the cell fraction is clip((p - 1 + x) / width, 0, 1):
625          x sets a power ceiling, and every cell above it is rodded in proportion to its excess, so the
626          hottest cells are rodded first and deepest.  Returns (P, n_pos).
627          P is the number of loadings in the batch, 1 or more.
628  
629          No input checks; called on the hot path (SPEC-TECH-001 4.5).
630          """
631          if self.ctl["mode"] == "sequence":
632              f = np.clip(x[:, None] - rank, 0.0, 1.0)
633          else:
634              f = np.clip((rank - 1.0 + x[:, None]) / self.ctl["ceiling_width"], 0.0, 1.0)
635          # cell_group is -1 on unbladed cells; the mask makes sure that index never leaks a fraction
636          return f[:, self.cell_group][:, self.cell] * self._node_bladed
637  
638      def haling_shape(self, t, E0, n_iter=60, damp=0.1):
639          """Haling target power shape (P, n_pos), mean 1, for fuel types t and BOC exposures E0.
640  
641          The Haling shape is the power shape that, held constant over the whole cycle, reproduces
642          itself as the all-rods-out shape at the end of the cycle (target exposure): p = shape of
643          k-inf(E0 + p * E_target).  Found by damped fixed-point iteration from a flat shape.
644          P is the number of loadings in the batch, 1 or more.
645  
646          No input checks; called on the hot path (SPEC-TECH-001 4.5).
647          """
648          p = np.ones_like(E0, dtype=float)
649          phi = None
650          for _ in range(n_iter):
651              kin = self.kinf_hot(t, E0 + p * self.target_E)
652              _, phi = self._solve("hot", kin, phi0=phi)
653              pn = phi * kin
654              p = (1.0 - damp) * p + damp * pn / pn.mean(axis=1, keepdims=True)
655          return p
656  
657      def critical_search(self, kin, phi_aro, keff_aro, x0, phi0=None, p_target=None):
658          """Find the rod pattern that holds hot k-eff at k_crit for nodal k-inf kin (P, n_pos).
659  
660          Rod groups (a bladed control cell and its mirror image across the diagonal, octant symmetry;
661          unbladed cells are in no group and their nodes enter no key, SPEC-COMP-M4.13-CELLS 4) are
662          keyed, highest first, by control "rank_by": "haling" (default) uses the ratio of the group's
663          mean all-rods-out power to its mean Haling target power p_target (P, n_pos), so rods go
664          first where the power most exceeds the Haling target; "power" uses the mean all-rods-out
665          power; "kinf" the mean unrodded hot k-inf.  Mode "sequence" inserts the groups in that
666          order; mode "ceiling" rods every group whose key exceeds a ceiling in proportion to its
667          excess.  A rodded node has hot k-inf reduced by f * rod_worth_hot (f = insertion
668          fraction, an axial-average stand-in for the rod depth).  The search finds the
669          sequence position x in [0, n_groups] with k-eff(x) = k_crit by a bracketed secant
670          (regula falsi, Illinois variant) on the patterns whose all-rods-out k-eff exceeds k_crit.
671          x0 (P,) is the starting guess (the previous state's x); phi0 an optional warm-start flux.
672          Returns (x (P,), keff (P,), phi (P, n_pos), f_node (P, n_pos)); patterns that need no
673          rods get x = 0 and the all-rods-out solution.
674          P is the number of loadings in the batch, 1 or more.
675  
676          No input checks; called on the hot path (SPEC-TECH-001 4.5).
677          """
678          ctl = self.ctl
679          kc, W, tol = ctl["k_crit"], ctl["rod_worth_hot_dk_inf"], ctl["search_tol_dk"]
680          P = len(kin)
681          gsize = self.cell_size @ self.group_onehot
682          gmean = lambda v: ((v @ self.cell_onehot) @ self.group_onehot) / gsize   # group mean of a nodal field
683          how = ctl.get("rank_by", "haling")
684          if how == "kinf":
685              key = gmean(kin)
686          elif how == "power" or p_target is None:
687              key = gmean(phi_aro * kin)
688          else:
689              pw = phi_aro * kin
690              key = gmean(pw / pw.mean(axis=1, keepdims=True)) / gmean(p_target)
691          if ctl["mode"] == "sequence":
692              rank = np.empty((P, self.n_groups))
693              rank[np.arange(P)[:, None], np.argsort(-key, axis=1, kind="stable")] = np.arange(self.n_groups)
694              xmax = float(self.n_groups)
695          else:
696              rank = key / key.max(axis=1, keepdims=True)
697              xmax = 1.0 + ctl["ceiling_width"]
698          x = np.zeros(P)
699          keff = keff_aro.copy()
700          phi = phi_aro.copy()
701          act = np.flatnonzero(keff_aro > kc + tol)
702          if len(act) == 0:
703              return x, keff, phi, np.zeros_like(kin)
704          n = len(act)
705          xlo, klo = np.zeros(n), keff_aro[act].copy()
706          xhi, khi = np.full(n, np.nan), np.full(n, np.nan)
707          xa = np.clip(x0[act], 0.05 * xmax, xmax)
708          ph = (phi0 if phi0 is not None else phi_aro)[act].copy()
709          ka = klo.copy()
710          side = np.zeros(n, int)
711          todo = np.arange(n)                      # patterns (indices into act) still searching
712          for it in range(ctl["max_iter"]):
713              rows = act[todo]
714              kt, pt = self._solve("hot", kin[rows] - W * self.rod_fraction(xa[todo], rank[rows]),
715                                   phi0=ph[todo], rows=rows)
716              ka[todo], ph[todo] = kt, pt
717              above = kt > kc
718              # bracket update (Illinois variant: halve the kept end's offset when one end is kept twice)
719              xlo[todo] = np.where(above, xa[todo], xlo[todo])
720              klo[todo] = np.where(above, kt, klo[todo])
721              xhi[todo] = np.where(~above, xa[todo], xhi[todo])
722              khi[todo] = np.where(~above, kt, khi[todo])
723              st = side[todo]
724              klo[todo] = np.where(~above & (st == -1), kc + 0.5 * (klo[todo] - kc), klo[todo])
725              khi[todo] = np.where(above & (st == 1), kc + 0.5 * (khi[todo] - kc), khi[todo])
726              side[todo] = np.where(above, 1, -1)
727              go = (np.abs(kt - kc) > tol) & ~(above & (xa[todo] >= xmax))   # not converged and rods left
728              todo = todo[go]
729              if len(todo) == 0 or it == ctl["max_iter"] - 1:
730                  break
731              have = np.isfinite(khi[todo])
732              x_sec = xlo[todo] + (klo[todo] - kc) * (np.where(have, xhi[todo], 0.0) - xlo[todo]) / np.where(have, klo[todo] - khi[todo], 1.0)
733              # not bracketed yet: extrapolate along the line through (0, k_aro) and the last point
734              x_ext = xa[todo] + (ka[todo] - kc) * xa[todo] / np.maximum(keff_aro[act[todo]] - ka[todo], 1e-6) * 1.1
735              xa[todo] = np.clip(np.where(have, x_sec, x_ext), 0.0, xmax)
736          x[act], keff[act], phi[act] = xa, ka, ph
737          return x, keff, phi, self.rod_fraction(x, rank)
738  
739      def state_solve(self, kin, phi0=None, x0=None, phi_r0=None, p_target=None):
740          """Hot solves at one depletion state: all-rods-out, then the critical rod search.
741  
742          kin: (P, n_pos) unrodded hot k-inf; phi0, phi_r0: warm-start fluxes (ARO, rodded);
743          x0: (P,) first guess of the rod position.  With control disabled the rodded results
744          equal the all-rods-out ones.
745          Returns (keff_aro, phi_aro, x, keff_rod, phi_rod, rpf) with rpf the rodded power shape
746          (mean 1), the shape used for depletion and the bundle power limit.
747          P is the number of loadings in the batch, 1 or more.
748  
749          No input checks; called on the hot path (SPEC-TECH-001 4.5).
750          """
751          k_aro, phi = self._solve("hot", kin, phi0=phi0)
752          if not self.ctl["enabled"]:
753              rpf = phi * kin
754              return k_aro, phi, np.zeros(len(kin)), k_aro, phi, rpf / rpf.mean(axis=1, keepdims=True)
755          x0 = np.full(len(kin), self.ctl["x_guess"]) if x0 is None else x0
756          x, k_rod, phi_r, f = self.critical_search(kin, phi, k_aro, x0, phi_r0, p_target)
757          rpf = phi_r * (kin - self.ctl["rod_worth_hot_dk_inf"] * f)
758          return k_aro, phi, x, k_rod, phi_r, rpf / rpf.mean(axis=1, keepdims=True)
759  
760      def evaluate_patterns(self, pat):
761          """Run the cycle model for loading patterns pat (P, n_pos) of candidate ids.  Returns a dict of results.
762  
763          Looks up each candidate's fuel type, BOC exposure and fresh-fuel cost and calls
764          ``evaluate_loading``; see there for the keys.  P is the number of loadings in the batch,
765          1 or more; a 1D ``pat`` of length n_pos is a batch of one (F-0022 A).
766  
767          Raises ToyBWRInputError for ids that are not integers, of the wrong shape, an empty batch,
768          an id outside the inventory, or a candidate loaded twice in one loading (E-E04).
769          """
770          pat = checks.as_patterns(pat, self.n_pos, self.n_cand, self._ctx("evaluate_patterns(pat)"))
771          # the fuel types and exposures built from valid candidate ids are valid by construction, so
772          # the unchecked core is called directly (SPEC-COMP-M4.3-CHECKS 4)
773          return self._evaluate_loading(self.cand_type[pat], self.cand_E0[pat], None,
774                                        self.cand_cost[pat].sum(axis=1), self.cand_fresh[pat].sum(axis=1))
775  
776      def evaluate_loading(self, t, E0, fresh=None, cost=None, n_fresh=None):
777          """Run the cycle model for loadings given per position.  Returns a dict of results.
778  
779          Checks the inputs first (E-E05 to E-E07, SPEC-TECH-001 4.3) and raises ToyBWRInputError for
780          a bad one; then runs ``_evaluate_loading``. A single loading may be given as 1D arrays
781          (``t``, ``E0``, ``fresh`` of shape (n_pos,), ``cost`` and ``n_fresh`` scalars or (1,)); it is
782          a batch of one, and every result keeps its batch axis (F-0022 A).
783  
784          P is the number of loadings in the batch, 1 or more.
785          t:  (P, n_pos) fuel-type index per position (index into ``self.types``).
786          E0: (P, n_pos) BOC exposure per position (GWd/t).
787          fresh: optional (P, n_pos) bool, True where the bundle is fresh; used for the fresh-fuel cost
788                 and count when cost / n_fresh are not given (default: no fresh bundles).
789          cost, n_fresh: optional (P,) values put in the result as they are.
790  
791          At each depletion state: an all-rods-out (ARO) hot solve gives k-eff ARO (for the cycle
792          length); a critical search (``critical_search``) then finds the rod pattern that holds
793          hot k-eff at k_crit, and that rodded power shape is used for the bundle power limit and the
794          depletion step.  With control "pc" on, each step uses the mean of the start-of-step shape
795          and the rodded shape predicted at the end of the step (predictor-corrector).
796          Keys: keff (P, steps+1) all-rods-out hot k-eff; keff_rod (P, steps+1) rodded hot k-eff;
797          rod_x (P, steps+1) rod-search parameter x of the critical search; p_haling (P, n_pos) Haling
798          target shape (None unless rank_by is "haling");
799          L_efpd, shortfall, pbpr (peak bundle power over the bundle power limit), rpf_max (both the
800          worst over the states up to the target, rodded shapes), sdm, R, k_stuck, cost, n_fresh,
801          violations (P, 2) normalized (bundle power, SDM), cv,
802          rpf_boc (P, n_pos) BOC all-rods-out shape, rpf_states (P, steps+1, n_pos) rodded shapes,
803          n_lim (number of states up to the first one at or past the target), E_states (P, steps+1, n_pos)
804          nodal exposures at each state, E_target (P, n_pos) nodal exposures at the target (EOC).
805          From 1.0.0 also (SPEC-TECH-001 3.4): model_version (str, the identifier, with ``.modified``
806          when ``ctl`` or ``lim`` were changed after loading); n_solve_unconverged (int64 (P,), solves
807          of each loading that stopped at the iteration cap); search_converged (bool (P, steps+1),
808          whether each state's rod search ended within ``search_tol_dk`` of ``k_crit``). A loading with
809          n_solve_unconverged > 0 or a False in search_converged has numbers that rest on an
810          unconverged solve or search.
811          """
812          t, E0, fresh, cost, n_fresh = checks.as_loading(
813              t, E0, fresh, cost, n_fresh, n_pos=self.n_pos, types=self.types, kinf_hot=self.kinf_hot,
814              kinf_cold=self.kinf_cold, ctx=lambda arg: self._ctx(f"evaluate_loading({arg})"))
815          return self._evaluate_loading(t, E0, fresh, cost, n_fresh)
816  
817      def _evaluate_loading(self, t, E0, fresh, cost, n_fresh):
818          """The unchecked core of ``evaluate_loading`` (SPEC-COMP-M4.3-CHECKS 4).
819  
820          P is the number of loadings in the batch, 1 or more; n_pos is the number of core positions.
821  
822          Args:
823              t: int (P, n_pos) fuel-type indexes.  E0: float (P, n_pos) BOC exposures, GWd/t.
824              fresh: None or bool (P, n_pos).  cost, n_fresh: None or (P,) arrays.
825  
826          Returns:
827              The result dict of ``evaluate_loading``.
828  
829          No input checks: the callers (``evaluate_loading`` after its checks, ``evaluate_patterns``)
830          pass valid batch arrays.
831  
832          The seam counts solves at their cap into ``self._cap_count`` during the call; it is set back
833          to None at the end, also on an error (STAMP 4.4).
834          """
835          self._cap_count = np.zeros(len(t), np.int64)
836          try:
837              r = self._cycle(t, E0, fresh, cost, n_fresh)
838              r.update(self._finish_diagnostics(r["keff"], r["keff_rod"], self._cap_count))
839          finally:
840              self._cap_count = None
841          return r
842  
843      def _cycle(self, t, E0, fresh, cost, n_fresh):
844          """The cycle model of ``_evaluate_loading`` (the v0 body of ``evaluate_loading``, unchanged).
845  
846          P is the number of loadings in the batch, 1 or more; n_pos is the number of core positions.
847  
848          Args:
849              t: int (P, n_pos) fuel-type indexes.  E0: float (P, n_pos) BOC exposures, GWd/t.
850              fresh: None or bool (P, n_pos).  cost, n_fresh: None or (P,) arrays; when either is None,
851                  it is computed from ``fresh`` (no fresh fuel when ``fresh`` is None too).
852  
853          Returns:
854              The result dict of ``evaluate_loading`` without the diagnostic keys and ``model_version``,
855              which ``_evaluate_loading`` adds through ``_finish_diagnostics``.
856  
857          Raises:
858              Nothing of its own; numpy errors on arrays of the wrong shape or dtype.
859  
860          No input checks; called on the hot path (SPEC-TECH-001 4.5).
861          """
862          P = len(t)
863          if cost is None or n_fresh is None:
864              fr = np.zeros(t.shape, bool) if fresh is None else fresh
865              cost = np.where(fr, self.tp["cost_Musd"][t], 0.0).sum(axis=1) if cost is None else cost
866              n_fresh = fr.sum(axis=1) if n_fresh is None else n_fresh
867          lim = self.lim
868          E = E0.copy()
869          S = self.n_steps
870          E_states = np.empty((P, S + 1, self.n_pos))
871          keff = np.empty((P, S + 1))
872          keff_rod = np.empty((P, S + 1))
873          rod_x = np.zeros((P, S + 1))
874          rpf_states = np.empty((P, S + 1, self.n_pos))
875          rpfm = np.zeros(P)
876          n_lim_steps = min(self.n_steps, int(np.ceil(self.target_E / self.dE - 1e-9))) + 1  # states up to the first one at or past the target
877          phi = phi_r = None
878          x_prev = np.full(P, self.ctl["x_guess"])
879          rpf_boc = None
880          p_hal = self.haling_shape(t, E) if self.ctl.get("rank_by", "haling") == "haling" else None
881          for s in range(S + 1):
882              kin = self.kinf_hot(t, E)
883              keff[:, s], phi, rod_x[:, s], keff_rod[:, s], phi_r, rpf = self.state_solve(kin, phi, x_prev, phi_r, p_hal)
884              x_prev = np.where(rod_x[:, s] > 0, rod_x[:, s], x_prev)
885              if s == 0:
886                  rpf_boc = phi * kin / (phi * kin).mean(axis=1, keepdims=True)
887              rpf_states[:, s] = rpf
888              E_states[:, s] = E
889              if s < n_lim_steps:
890                  rpfm = np.maximum(rpfm, rpf.max(axis=1))
891              if s < S:
892                  if self.ctl["enabled"] and self.ctl["pc"]:
893                      # predictor-corrector: deplete with the mean of the start shape and the rodded
894                      # shape predicted at the end of the step
895                      *_, rpf_end = self.state_solve(self.kinf_hot(t, E + rpf * self.dE), phi, x_prev, phi_r, p_hal)
896                      E = E + 0.5 * (rpf + rpf_end) * self.dE
897                  else:
898                      E = E + rpf * self.dE
899          L = self._cycle_length(keff)
900          # cold shutdown margin at BOC with the highest-worth rod stuck out, minus R. Only bladed
901          # nodes are rodded cold, and only a bladed cell can be stuck; a stuck quarter-core cell is the
902          # symmetric set of its blades (SPEC-COMP-M4.13-CELLS 4 items 3 and 4)
903          kc = self.kinf_cold(t, E0)
904          rodded = kc - lim["rod_worth_dk_inf"] * self._node_bladed
905          score = (kc * self.importance) @ self.cell_onehot        # (P, n_cells) first-order worth estimate
906          score[:, ~self.cell_bladed] = -np.inf
907          top = np.argsort(-score, axis=1)[:, :2]
908          k_stuck = np.zeros(P)
909          for m in range(top.shape[1]):
910              stuck = self.cell[None, :] == top[:, m:m + 1]
911              kk, _ = self._solve("cold", np.where(stuck, kc, rodded))
912              k_stuck = np.maximum(k_stuck, kk)
913          n_lim = n_lim_steps
914          R = np.maximum(0.0, keff[:, :n_lim].max(axis=1) - keff[:, 0])
915          sdm = 1.0 - k_stuck - R
916          viol = np.stack([
917              np.maximum(0.0, rpfm * self.p_assy / lim["bundle_power_limit_MWt"] - 1.0),
918              np.maximum(0.0, lim["SDM_min"] - sdm) / lim["SDM_min"],
919          ], axis=1)
920          L_efpd = L * self.efpd_per_gwdt
921          target = self.target_E * self.efpd_per_gwdt
922          return dict(keff=keff, keff_rod=keff_rod, rod_x=rod_x, L_efpd=L_efpd, shortfall=np.maximum(0.0, target - L_efpd),
923                      pbpr=rpfm * self.p_assy / lim["bundle_power_limit_MWt"], rpf_max=rpfm, sdm=sdm, R=R, k_stuck=k_stuck,
924                      cost=cost, n_fresh=n_fresh,
925                      violations=viol, cv=viol.sum(axis=1), p_haling=p_hal, rpf_boc=rpf_boc, rpf_states=rpf_states,
926                      n_lim=n_lim, E_states=E_states, E_target=self._exposure_at_target(E_states))
927  
928      def _exposure_at_target(self, E_states):
929          """Nodal exposures (P, n_pos) when the core-average exposure gain reaches the target.
930  
931          The core-average gain over one depletion step is dE (the rodded shapes have mean 1), so the
932          target lies a fixed fraction of the way between two states; the nodal exposures are
933          interpolated linearly between those states (or extrapolated with the last step if the
934          target lies past the last state).  P is the number of loadings in the batch, 1 or more.
935  
936          No input checks; called on the hot path (SPEC-TECH-001 4.5).
937          """
938          S = E_states.shape[1] - 1
939          j = min(int(np.floor(self.target_E / self.dE + 1e-12)), S - 1)
940          w = self.target_E / self.dE - j
941          return E_states[:, j] + w * (E_states[:, j + 1] - E_states[:, j])
942  
943      def _cycle_length(self, keff):
944          """Core-average cycle exposure (GWd/t) where hot k-eff falls to k_target.
945  
946          Uses the last state with k >= k_target and interpolates linearly to the
947          next state; past the last state it extrapolates with the last slope
948          (at most two extra steps).  If k-eff never reaches k_target, the length
949          is extrapolated back from the peak with the linear-reactivity slope
950          (it can be negative, so the shortfall keeps a gradient).
951  
952          No input checks; called on the hot path (SPEC-TECH-001 4.5).
953          """
954          P, n = keff.shape
955          Ex = np.arange(n) * self.dE
956          above = keff >= self.k_target
957          last = np.where(above.any(axis=1), n - 1 - np.argmax(above[:, ::-1], axis=1), -1)
958          L = np.empty(P)
959          for case in ("mid", "end", "none"):
960              m = (last >= 0) & (last < n - 1) if case == "mid" else (last == n - 1) if case == "end" else last < 0
961              if not m.any():
962                  continue
963              r = np.flatnonzero(m)
964              if case == "mid":
965                  j = last[r]
966                  k1, k2 = keff[r, j], keff[r, j + 1]
967                  L[r] = Ex[j] + self.dE * (k1 - self.k_target) / (k1 - k2)
968              elif case == "end":
969                  slope = np.minimum((keff[r, -1] - keff[r, -2]) / self.dE, -1e-4)
970                  L[r] = Ex[-1] + np.minimum((keff[r, -1] - self.k_target) / -slope, 2 * self.dE)
971              else:
972                  jp = np.argmax(keff[r], axis=1)
973                  L[r] = Ex[jp] - (self.k_target - keff[r, jp]) / self.lin_slope
974          return L
````
