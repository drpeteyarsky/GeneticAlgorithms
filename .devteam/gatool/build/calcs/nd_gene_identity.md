---
id: CALC-M3.1-ND-GENE
type: calc-notebook
author_role: engineer
milestone: M3.1
version: 2
status: draft
owner: team
inputs: [PLAN-MS-001, F-0001, docs/gatool/spec.md rev 2 Sections 5.5 6 8.3 9.1, results/cpga, results/specpga]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer]
---
# Calculation notebook: the n-dimensional CP fresh gene keeps the presets exact (M3.1)

Format: Markdown with fenced code blocks (Jupyter is not installed; house standard B0.2 item 4). Each "Code" block is a cell: run it from the worktree root `/home/user/gatool-proto/m3.1` with `PYTHONPATH=.`. Each "Output" block is what the cell printed in my clean rerun.

## 1. Header

| Field | Value |
|---|---|
| id | CALC-M3.1-ND-GENE (`build/calcs/nd_gene_identity.md`) |
| purpose | Test the riskiest assumption of M3.1: a CP fresh gene with one number per fuel-type descriptor keeps the `cp` and `specpga` presets bit-identical to the stored 240-core runs, and runs on a library with three descriptors per type. |
| supports | Milestone M3.1 (PLAN-MS-001); spec rev 2 Section 5.5 (CP genome), Section 6 (fuel types, Tables 12 and 13), Section 8.3 items 3 and 4 (short runs), Section 9.1 (reproduction of stored results); F-0001 (cross-version rule, see Assumptions) |
| author | Engineer (dispatch D-0001) |
| version | 2 |
| change note | Version 2 (M3.2b, dispatch D-0002, F-0031): Cell 5's comment lines renumbered to the docstring's checks (1) to (5), and the tie comment now says what the check shows (rounding decides the C/D tie, giving D, not cost; F-0009). The two text references to the tie now say check 4 (Section 4 and Section 7). Comments and text only: no number changed. The corrected script is `proto/snap_checks.py` on branch `proto/m3.2b`; I reran it on the M3.1 code (Cell 5) and its output is the same to the last digit (`proto_out_fixes/snap_checks.txt` on `proto/m3.2b`). Version 1: code at branch `proto/m3.1`, commits `af2268e` (gene) and `29c6462` (scripts, docstrings); outputs at `78b4ad0`; head sanity comparison added at `4ecda21`. |

## 2. Purpose

Does the generalized fresh gene change any number of the default problem? I ran the `cpga` and `specpga` presets on the 240 core for seeds 0 and 1 with the new code and compared every field of each run file with the stored module run (`results/cpga`, `results/specpga`) and with the run file of the unmodified gatool. Then I asked whether every CP combination builds and runs with a three-dimensional gene, with the descriptors taken from the data file and, separately, from gatool's own table `[fuel.<type>]`.

Terms used below:
- **Descriptor:** a number that describes a fresh fuel type, for example wt% U-235 or the Gd rod count.
- **Fresh gene:** the part of each CP gene that says which fresh type a location wants if it is left empty. Before M3.1 it was two numbers (u, d); now it is one number per descriptor.
- **Snap:** the decoder step that turns the fresh gene into a fuel type: the nearest type, with each descriptor scaled to its range over the library, ties to the cheaper type.
- **Never-silent fresh step:** the mutation of a fresh location, which moves it to the nearest other type so the loading always changes.
- **Bit-identical:** equal with `==` on every number as written to JSON (no tolerance).

## 3. Inputs and sources

| Name | Value | Units | Source | Why chosen |
|---|---|---|---|---|
| Presets | `cpga` (variant `cp`), `specpga` (variant `cp+spe`), all defaults | — | spec Table 11 | The two presets that use the CP fresh gene; the other three presets do not touch it. |
| Seeds | 0 and 1 | — | M3.1 task | Stored runs exist for both presets. |
| Core | 240 bundles, toy model `bwr-toy-2.0.0+data.4b40e548443b` | — | `toybwr/data/bwr_toy_data.json` (worktree) | The core of the stored runs. |
| Stored CPGA runs | `results/cpga/run_seed0.json`, `run_seed1.json` | — | repo, commit d82af71 | Reference for `cpga`. |
| Stored SPECPGA runs | `results/specpga/run_seed0.json`, `run_seed1.json` | — | repo, commit d82af71 | Reference for `specpga`. |
| Unmodified gatool | gatool, ssga and toybwr at commit `d82af71` (branch head before M3.1), extracted with `git archive` | — | repo | Second reference: every field of the run file, including fields the stored files lack. |
| Descriptor table, 240 core | A (4.2, 8), B (3.6, 5) | wt% U-235, Gd rods | spec Table 13 (gatool default `[fuel]`) | The data file has no numeric descriptors, so the tool's own table is used. |
| Synthetic library | A (4.2, 5.0, 8), B (3.6, 4.0, 5), C (3.9, 6.0, 6), D (4.0, 3.0, 7) | wt% U-235, wt% Gd2O3, Gd rods | made by `proto/make_3desc_data.py` from the 240-core file | Four types, three descriptors each; the Gd2O3 values are invented so the third descriptor is not a function of the other two. |
| Data-file descriptor names | `enrichment_wt_pct`, `gd2o3_wt_pct`, `n_gd_rods` | — | milestone plan, "Dependency on toybwr 2.1.0" | The field names of the coming toybwr 2.1.0 data file. |
| Short configuration | population 10, 3 generations, 2 cycles, SPE debut at generation 2, seed 0 | — | spec Section 8.3 item 3 | As the spec's short runs. |

## 4. Assumptions and limitations

- Both sides use toy model 2.0.0 (the stored runs' identifier), so the F-0001 rule for comparing across model identifiers does not arise here. M3.2 does the cross-version check.
- The stored module files and the gatool run files have different layouts. I compare the fields that both carry (Section 6, cell 3 pairs each stored field with its gatool field). Stored fields with no gatool counterpart are listed. Most of them are covered by a second check: the fittest genome from the gatool run file is decoded and evaluated again with the new code and compared with every key of the stored `best` result.
- `n_pass` (decode and write-back passes of the GA's own child) is not compared in the re-evaluation: a written-back genome needs one pass by construction, whatever the code. The unmodified gatool gives the same 3-versus-1 for SPECPGA, so it is a property of the check, not of the gene.
- The per-generation history fields `mean_n_fresh`, `mean_snap`, `mean_offcore`, `mean_poor`, `mean_rep`, `mean_dmax`, `best_dmax`, `median_F` and the SPECPGA per-generation `n_A`, `n_B` are not in gatool's history, and `time_s` is wall time. They are not compared with the stored files. They are covered indirectly: the gatool run files equal those of the unmodified gatool in every field except the three expected ones, and the unmodified gatool equals the stored runs.
- Two seeds per preset, as the task asks. Bit identity for these two seeds shows that the random draws and the arithmetic follow the same path; it is not a proof for every seed.
- The synthetic library is made-up data that tests the code paths only; its numbers are not physics. The short runs test wiring, not performance.
- Snap ties are exact floating-point ties. A point that is tied in exact arithmetic can be decided by rounding (Cell 5, check 4; Section 7); raised as F-0009.

## 5. Method

1. **Generalize the gene** (`ssga/cpga.py`, `ssga/specpga.py`, `gatool/genomes.py`, `gatool/settings.py`):
   - The genome holds one array per descriptor, `Genome(dr, dth, x_1, ..., x_n, dmax)`. The old call `Genome(dr, dth, u, d, dmax)` is the two-descriptor case, and `g.u`, `g.d` stay as the first two arrays.
   - Bounds: for each descriptor j, `(min_j, max_j)` over the library.
   - Scaled value: `s_j = (x_j - min_j) / (max_j - min_j)`.
   - Snap: the type t that minimizes `sum_j (s_j(x) - s_j(t))^2`, summed term by term in descriptor order; ties go to the cheaper type (then library order).
   - Never-silent fresh step: the nearest other type by the same scaled distance; a tie goes to the type listed first.
   - Random draws: one uniform draw per descriptor, in descriptor order, between dth and D_max. Mutation and debut draws follow the same order.
   - Descriptor table: from the data file when its fuel types carry numeric `enrichment_wt_pct`, `gd2o3_wt_pct`, `n_gd_rods` (a field missing or null for any type is dropped); otherwise from `[fuel.<type>]`, in the key order of the first type. Where both exist, a `[fuel.<type>]` value of the same name must equal the data file's (E12).

   For two descriptors in the order (U-235, Gd rods), every step is the same arithmetic in the same order as before, so I expect bit-identical results.
2. **Presets:** run `cpga` and `specpga` for seeds 0 and 1 with the new code and with the unmodified gatool, two worker processes each.
3. **Compare:** pair each stored field with its gatool field and compare exactly; re-evaluate the fittest genome; diff the whole run file against the unmodified gatool's.
4. **Three-descriptor library:** make the library; check the snap and step on it; run the 8 valid CP combinations with descriptors from the data file and the same 8 with descriptors from `[fuel.<type>]`, plus 6 runs that reach the other fresh-gene code paths (Gaussian mutation, fresh slice first with shared and zero frozen shuffle, random debuts, both-elite debuts, frozen design C). Check each run file.
5. **Tests:** the repo tests (`tests/`, which include `tests/gatool`) in the worktree.

## 6. Code cells

### Cell 1: the code change

This is the whole change to the product code, as a diff against the branch head `d82af71`. `ssga/cpga.py` and `ssga/specpga.py` carry the n-dimensional gene: the `Genome` class, the per-descriptor bounds, `CLayout.scaled`, `snap_design`, write-back, blend crossover, the Gaussian and never-silent mutations and the debut. Each loop or list over descriptors runs in descriptor order, so the random draws come in the old order for (u, d). `gatool/settings.py` adds `fuel_table` (the descriptor source, the order and the E12 checks) and lets `[fuel.<type>]` hold any descriptor names. `gatool/genomes.py` builds the CP layout from `fuel_table` and draws the first generation one descriptor at a time. To see it, run:

Code:

```bash
git diff d82af71 29c6462 -- ssga gatool
```

Output (the diff):

```diff
diff --git a/gatool/genomes.py b/gatool/genomes.py
index 367271e..cfeef67 100644
--- a/gatool/genomes.py
+++ b/gatool/genomes.py
@@ -18,6 +18,8 @@ from ssga import cpga as C
 from ssga import reference_ga as R
 from ssga import specpga as S
 
+from .settings import fuel_table
+
 ALL_GROUPS = ("move", "fresh", "dmax")
 
 
@@ -103,9 +105,9 @@ class CPGenome:
         """Build the CP layout (heuristics, descriptors and operator settings from cfg) and the cached
         evaluator.  spe: the resolved [spe] section when the schedule is SPE, else None."""
         h, cp = cfg["heuristics"], cfg["cp"]
-        ud = {t: (float(cfg["fuel"][t]["u235_wt"]), float(cfg["fuel"][t]["n_gd"])) for t in model.types}
+        self.fuel = fuel_table(cfg, model)      # validated (E12) before the run
         self.cl = C.CLayout(model, bool(h["checkerboard"]), bool(h["twice_burned_periphery"]),
-                            bool(h["no_adjacent_once"]), design_ud=ud,
+                            bool(h["no_adjacent_once"]), design_ud=self.fuel["table"],
                             **{k: cp[k] for k in ("sig_dr", "sig_dth", "sig_fresh", "sig_dmax", "mut_draws",
                                                   "mut_parts", "dr_init")})
         self.n_cycles = cfg["ga"]["n_cycles"]
@@ -122,7 +124,7 @@ class CPGenome:
         return ("move", "fresh") + (() if self.freeze else ("dmax",))
 
     def _frozen_design(self):
-        """(u, d) of the frozen fresh design."""
+        """Descriptor values (n_desc,) of the frozen fresh design."""
         return self.cl.design_ud[self.cl.m.types.index(self.spe["frozen_design"])]
 
     def init_population(self, rng, pop_size, open_):
@@ -138,19 +140,19 @@ class CPGenome:
                 self.shared = (rng.uniform(-cl.dr_init, cl.dr_init, n), rng.uniform(*C.DTH_B, n))
             else:
                 self.shared = (np.zeros(n), np.zeros(n))
-        u0, d0 = self._frozen_design()
+        x0 = self._frozen_design()
         pop = []
         for _ in range(pop_size):
             if "move" in open_:
                 dr, dth = rng.uniform(-cl.dr_init, cl.dr_init, n), rng.uniform(*C.DTH_B, n)
             else:
                 dr, dth = self.shared
-            if "fresh" in open_:
-                u, d = rng.uniform(*cl.u_b, n), rng.uniform(*cl.d_b, n)
+            if "fresh" in open_:            # one draw per descriptor, in gene order (as the CPGA draws u, d)
+                x = [rng.uniform(*b, n) for b in cl.bounds]
             else:
-                u, d = np.full(n, u0), np.full(n, d0)
+                x = [np.full(n, v) for v in x0]
             dm = rng.uniform(*C.DMAX_B) if "dmax" in open_ else self.dmax
-            pop.append(C.express(cl, C.Genome(dr, dth, u, d, dm)))
+            pop.append(C.express(cl, C.Genome(dr, dth, *x, dm)))
         return pop
 
     def crossover(self, rng, ga, gb, open_):
diff --git a/gatool/settings.py b/gatool/settings.py
index 3be7f86..15bef8f 100644
--- a/gatool/settings.py
+++ b/gatool/settings.py
@@ -29,6 +29,9 @@ PRESETS = {                                              # spec Table 11
 # combinations with stored 240-core results on toy model 2.0.0 (spec Table 2) and their stored seeds
 VERIFIED_240 = {"ref": 10, "cp": 10, "af": 5, "ss": 10, "cp+spe": 10}
 RELEASED_240_ID = "bwr-toy-2.0.0+data.4b40e548443b"
+# numeric fuel-type descriptor fields of the data file (toybwr 2.1.0 names, milestone plan)
+# shortcut: a fixed list of the toybwr 2.1.0 field names; M3.2 checks it against the 2.1.0 data file
+DATA_DESCRIPTORS = ("enrichment_wt_pct", "gd2o3_wt_pct", "n_gd_rods")
 
 DEFAULTS = {
     "run": dict(variant="ref", seeds=list(range(10)), workers=1, out=None, core=240, data=None),
@@ -42,8 +45,7 @@ DEFAULTS = {
         eoc=dict(role="fitness", form="linear", w=1.0),
         cost=dict(role="fitness", form="linear", w=0.2),
         cost_per_efpd=dict(role="off", form="linear", w=1.0)),
-    # shortcut: two numeric descriptors per fuel type (u235_wt, n_gd), as the CP genome's (u, d) genes;
-    # a library described by other or more numbers needs an n-dimensional fresh gene in ssga/cpga.py
+    # spec Table 13; any number of descriptors per type, in this key order (the CP fresh gene's order)
     "fuel": {"A": dict(u235_wt=4.2, n_gd=8), "B": dict(u235_wt=3.6, n_gd=5)},
     "ref": dict(relax=False),
     "cp": dict(mutation="never_silent", sig_dr=1.0, sig_dth=15.0, sig_fresh=0.25, sig_dmax=0.5, mut_draws=20,
@@ -331,8 +333,8 @@ def validate(cfg, info, model=None):
             errors.append(("E6", f"unknown section or parameter {'.'.join(path)}"))
             continue
         if sec == "fuel":
-            if len(path) != 3 or path[2] not in ("u235_wt", "n_gd"):
-                errors.append(("E6", f"unknown parameter {'.'.join(path)} (fuel.<type>.u235_wt or .n_gd)"))
+            if len(path) != 3:           # descriptor names are free (spec Section 6); values are checked in E12
+                errors.append(("E6", f"unknown parameter {'.'.join(path)} (fuel.<type>.<descriptor>)"))
             continue
         if sec == "fom" and len(path) >= 2 and path[1] in FIGURES:
             if len(path) != 3 or path[2] not in DEFAULTS["fom"][path[1]]:
@@ -486,16 +488,7 @@ def validate(cfg, info, model=None):
             errors.append(("E12", f"spe.frozen_design = {cfg['spe']['frozen_design']!r} is not in the fuel library "
                                   f"{model.types}"))
         if cp:
-            fuel = cfg["fuel"]
-            for t in model.types:
-                d = fuel.get(t)
-                if not isinstance(d, dict) or not all(_typed(d.get(k), float) for k in ("u235_wt", "n_gd")):
-                    errors.append(("E12", f"fuel type {t!r} in the data file has no descriptors: add [fuel.{t}] "
-                                          f"u235_wt and n_gd"))
-            ud = [(fuel[t]["u235_wt"], fuel[t]["n_gd"]) for t in model.types
-                  if isinstance(fuel.get(t), dict) and all(_typed(fuel[t].get(k), float) for k in ("u235_wt", "n_gd"))]
-            if len(ud) == len(model.types) and (len({u for u, _ in ud}) < 2 or len({d for _, d in ud}) < 2):
-                errors.append(("E12", "the fuel descriptors must span a range in both u235_wt and n_gd"))
+            errors += [("E12", p) for p in fuel_table(cfg, model)["problems"]]
         # W1
         name = variant_name(tokens)
         if not (name in VERIFIED_240 and model.version == RELEASED_240_ID):
@@ -525,6 +518,53 @@ def validate(cfg, info, model=None):
 _MISSING = object()
 
 
+def fuel_table(cfg, model):
+    """The fuel-type descriptor table of a run (spec Section 6, Tables 12 and 13).
+
+    Source: the data file when its fuel types carry numeric descriptors (the DATA_DESCRIPTORS fields,
+    in that order; a field missing or null for any type of the library is dropped), else the tool's
+    own table [fuel.<type>] (the descriptors of the library's first type, in their key order; every
+    other type must have the same names).  Where both exist, a [fuel.<type>] value of a descriptor of
+    the same name must equal the data file's.
+    cfg: resolved configuration; model: the ToyBWR of the run.
+    Returns a dict: source ('data' or 'config'), names (tuple of descriptor names, in gene order),
+    table (dict type -> tuple of floats, every type of model.types), problems (list of E12 texts;
+    table is incomplete when problems is not empty).  Raises nothing."""
+    types, ft, fuel = list(model.types), model.data["fuel_types"], cfg["fuel"]
+    problems = []
+    names = tuple(f for f in DATA_DESCRIPTORS if all(_typed(ft[t].get(f), float) for t in types))
+    if names:
+        source = "data"
+        table = {t: tuple(float(ft[t][f]) for f in names) for t in types}
+        for t in types:
+            for j, f in enumerate(names):
+                v = fuel.get(t, {}).get(f) if isinstance(fuel.get(t), dict) else None
+                if v is not None and (not _typed(v, float) or float(v) != table[t][j]):
+                    problems.append(f"fuel.{t}.{f} = {v!r} disagrees with the data file ({table[t][j]})")
+        # shortcut: no name map between [fuel] names (u235_wt, n_gd) and data-file names; only equal names are checked
+    else:
+        source = "config"
+        first = fuel.get(types[0])
+        names = tuple(first) if isinstance(first, dict) else ()
+        table = {}
+        for t in types:
+            d = fuel.get(t)
+            if not isinstance(d, dict) or not d:
+                problems.append(f"fuel type {t!r} in the data file has no descriptors: add [fuel.{t}] with "
+                                f"{', '.join(names) or 'its descriptors'}")
+            elif set(d) != set(names) or not all(_typed(d[k], float) for k in names):
+                problems.append(f"fuel type {t!r} descriptors {d} must be numbers named {list(names)} "
+                                f"(as fuel type {types[0]!r})")
+            else:
+                table[t] = tuple(float(d[k]) for k in names)
+    if not problems:
+        flat = [n for j, n in enumerate(names) if len({table[t][j] for t in types}) < 2]
+        if flat:
+            problems.append(f"the fuel descriptors {flat} do not span a range over the library {types} (each "
+                            "descriptor needs at least two values)")
+    return dict(source=source, names=names, table=table, problems=problems)
+
+
 def _get(d, path, default):
     """d[path[0]][path[1]]... or default."""
     for p in path:
diff --git a/ssga/cpga.py b/ssga/cpga.py
index 4b453e3..d6efe31 100644
--- a/ssga/cpga.py
+++ b/ssga/cpga.py
@@ -1,8 +1,10 @@
 """Correlated phenotype GA (CPGA) on the toy BWR model, after the approved spec docs/cpga/spec.md.
 
-Genome: one gene g_k = (dr_k, dth_k, u_k, d_k) per quarter-core location k plus one global gene
-D_max with a freeze flag.  (dr_k, dth_k) is the polar move of the bundle that is in location k at
-EOC; (u_k, d_k) is the fresh design (wt% U-235, Gd rods) wanted at k if k is left empty.
+Genome: one gene g_k = (dr_k, dth_k, x_k) per quarter-core location k plus one global gene D_max
+with a freeze flag.  (dr_k, dth_k) is the polar move of the bundle that is in location k at EOC;
+x_k is the fresh design wanted at k if k is left empty, one number per fuel-type descriptor.  With
+the module's own descriptor table (DESIGN_UD) x_k = (u_k, d_k) (wt% U-235, Gd rods); gatool may
+pass a table with any number of descriptors (n-dimensional fresh gene, gatool spec Section 6).
 
 Decoder (once per genome, the same map in every equilibrium cycle):
 * Reference state: the data file's reference pattern, depleted once to the 620 EFPD target.  The
@@ -23,10 +25,11 @@ Decoder (once per genome, the same map in every equilibrium cycle):
   2 (preferring one whose chain is at most 2 long); a Region 2 location not in the third position
   of its chain takes the bundle of the nearest second-position location outside Region 2
   (preferring a discharged one, else one not moving into Region 2).
-* Every location with no incoming bundle is fresh and takes design A or B, whichever is nearer to
-  (u_k, d_k) in coordinates scaled to the B-to-A range.
+* Every location with no incoming bundle is fresh and takes the fuel type nearest to x_k, each
+  descriptor scaled to its range over the library (the B-to-A range for A and B); ties go to the
+  cheaper type.
 * Write-back: the moved bundles' (dr, dth) become the exact canonical displacement to the snapped
-  location and the fresh locations' (u, d) become the snapped design's values.  Unexpressed parts
+  location and the fresh locations' x_k become the snapped design's descriptor values.  Unexpressed parts
   and D_max are left as they are.
 
 Equilibrium evaluation: cycle 1 is the reference pattern (the same for every genome, depleted once);
@@ -76,8 +79,9 @@ class CLayout:
     location centres in pitches / degrees; adj (n_pos, n_pos) face neighbours in the quarter core;
     interior (n_pos,) True inside the twice-burned periphery (not Region 2); region0 (n_pos,);
     ref_type, ref_E0, ref_E_eoc, ref_kinf, ref_age (n_pos,) the reference state; order (n_pos,)
-    snap order; ref_res (dict) the reference cycle's scalar results; design_ud (n_types, 2);
-    u_b, d_b the fresh-gene bounds (min, max of each descriptor over the library); adj_zone (n_pos,)
+    snap order; ref_res (dict) the reference cycle's scalar results; design_ud (n_types, n_desc)
+    descriptor table; bounds (list of n_desc (min, max) pairs) the fresh-gene bounds, the minimum and
+    maximum of each descriptor over the library (u_b, d_b: the first two, for older callers); adj_zone (n_pos,)
     where the no-adjacent-once-burned rule applies; sig_dr, sig_dth, sig_fresh, sig_dmax, mut_draws,
     mut_parts, dr_init the operator settings (the module constants unless given).
     """
@@ -89,8 +93,13 @@ class CLayout:
         Optional (gatool), each default giving the module's behaviour: checkerboard,
         twice_burned_periphery (heuristic switches, passed to the reference GA Layout);
         no_adjacent_once (False drops the no-adjacent-once-burned decoder rule); design_ud (dict
-        type -> (wt% U-235, Gd rods); default DESIGN_UD); settings: any of sig_dr, sig_dth,
-        sig_fresh, sig_dmax, mut_draws, mut_parts, dr_init (default the module constants)."""
+        type -> sequence of descriptor values, the same number n_desc >= 1 for every type; default
+        DESIGN_UD, (wt% U-235, Gd rods)); settings: any of sig_dr, sig_dth, sig_fresh, sig_dmax,
+        mut_draws, mut_parts, dr_init (default the module constants).
+
+        Raises ValueError if the descriptor rows differ in length, if a descriptor does not span a
+        range over the library (its scaled distance would divide by zero), or if the module's own
+        table disagrees with a type's label; TypeError for an unknown setting."""
         self.m = m
         self.lay = R.Layout(m, checkerboard, twice_burned_periphery)
         n = m.n_pos
@@ -104,9 +113,13 @@ class CLayout:
         self.region2 = self.lay.region == 2
         self.adj_zone = self.interior if no_adjacent_once else np.zeros(n, bool)
         table = DESIGN_UD if design_ud is None else design_ud
-        self.design_ud = np.array([table[t] for t in m.types], float)
-        self.u_b = (float(self.design_ud[:, 0].min()), float(self.design_ud[:, 0].max()))
-        self.d_b = (float(self.design_ud[:, 1].min()), float(self.design_ud[:, 1].max()))
+        rows = [tuple(table[t]) for t in m.types]
+        if len({len(r) for r in rows}) != 1 or not rows[0]:
+            raise ValueError("every fuel type needs the same number (>= 1) of descriptors")
+        self.design_ud = np.array(rows, float)
+        self.bounds = [(float(c.min()), float(c.max())) for c in self.design_ud.T]
+        if any(lo == hi for lo, hi in self.bounds):
+            raise ValueError(f"each descriptor must span a range over the library, got bounds {self.bounds}")
         defaults = dict(sig_dr=SIG_DR, sig_dth=SIG_DTH, sig_fresh=SIG_FRESH, sig_dmax=SIG_DMAX,
                         mut_draws=MUT_DRAWS, mut_parts=MUT_PARTS, dr_init=DR_INIT)
         unknown = set(settings) - set(defaults)
@@ -114,7 +127,9 @@ class CLayout:
             raise TypeError(f"unknown CLayout settings {sorted(unknown)}")
         for k, v in defaults.items():
             setattr(self, k, settings.get(k, v))
-        for t, (u, d) in zip(m.types, self.design_ud):
+        # the label check knows only the module's own (wt% U-235, Gd rods) table; a table passed in
+        # may hold other descriptors, so its caller checks it
+        for t, (u, d) in zip(m.types, self.design_ud if design_ud is None else ()):
             lab = m.data["fuel_types"][t].get("label", "")
             if lab and not (f"{u:.1f} wt%" in lab and f"{int(d)} Gd" in lab):
                 raise ValueError(f"design {t} label {lab!r} does not match ({u}, {d})")
@@ -132,6 +147,24 @@ class CLayout:
                             n_fresh=int(fr.sum()))
         self.n = n
 
+    @property
+    def u_b(self):
+        """Bounds of the first descriptor (wt% U-235 with the module's table), for older callers."""
+        return self.bounds[0]
+
+    @property
+    def d_b(self):
+        """Bounds of the second descriptor (Gd rods with the module's table), for older callers."""
+        return self.bounds[1]
+
+    def scaled(self, x):
+        """Descriptor values scaled to [0, 1] over the library: (x_j - min_j) / (max_j - min_j).
+
+        x: array whose last axis holds the n_desc descriptors.  Returns a float array of the same shape."""
+        lo = np.array([b[0] for b in self.bounds])
+        hi = np.array([b[1] for b in self.bounds])
+        return (np.asarray(x, float) - lo) / (hi - lo)
+
     def inside(self, x, y):
         """True if the point (x, y) (pitches, quarter core, x, y >= 0) lies inside the fuel outline."""
         i, j = int(np.floor(x)), int(np.floor(y))
@@ -152,15 +185,19 @@ def fold(r, th):
     return r, t
 
 
-def snap_design(cl, u, d):
-    """Index of the fresh design nearest to (u, d), both scaled to the B-to-A range (ties go to the
-    lower-cost design).  Works on scalars or arrays."""
-    U_B, D_B = cl.u_b, cl.d_b             # the library's descriptor ranges (module U_B, D_B for A and B)
-    su = (np.asarray(u, float) - U_B[0]) / (U_B[1] - U_B[0])
-    sd = (np.asarray(d, float) - D_B[0]) / (D_B[1] - D_B[0])
-    s_des = np.stack([(cl.design_ud[:, 0] - U_B[0]) / (U_B[1] - U_B[0]),
-                      (cl.design_ud[:, 1] - D_B[0]) / (D_B[1] - D_B[0])], axis=1)      # (n_types, 2)
-    dist = (su[..., None] - s_des[:, 0]) ** 2 + (sd[..., None] - s_des[:, 1]) ** 2
+def snap_design(cl, *x):
+    """Index of the fresh design nearest to the descriptor values x = (x_1, ..., x_n_desc), each
+    scaled to its range over the library (the B-to-A range for A and B); ties go to the lower-cost
+    design.  Each x_j is a scalar or an array (all of one shape); returns an int array of that shape.
+    Raises ValueError if the number of values is not cl's descriptor count."""
+    if len(x) != len(cl.bounds):
+        raise ValueError(f"snap_design needs {len(cl.bounds)} descriptor values, got {len(x)}")
+    s_des = cl.scaled(cl.design_ud)                                                    # (n_types, n_desc)
+    dist = 0.0
+    for j, (lo, hi) in enumerate(cl.bounds):
+        # summed term by term in descriptor order: for (u, d) this is the 2-D formula, bit for bit
+        sx = (np.asarray(x[j], float) - lo) / (hi - lo)
+        dist = dist + (sx[..., None] - s_des[:, j]) ** 2
     cost = cl.m.tp["cost_Musd"]
     pref = np.lexsort((np.arange(len(cost)), cost))       # tie order: cheaper first
     return pref[np.argmin(dist[..., pref], axis=-1)]
@@ -170,39 +207,61 @@ def snap_design(cl, u, d):
 # Genome
 # ---------------------------------------------------------------------------------------------
 class Genome:
-    """CPGA genome: dr, dth, u, d (n_pos,) float arrays and dmax (float).  ``dec`` holds the decoded
-    map once ``express`` has run (None before)."""
+    """CPGA genome: dr, dth (n_pos,) float arrays, desc (list of n_desc (n_pos,) float arrays, one per
+    fuel-type descriptor) and dmax (float).  ``dec`` holds the decoded map once ``express`` has run
+    (None before).  ``u`` and ``d`` are the first two descriptor arrays (the module's (u, d) genes).
+
+    Built as Genome(dr, dth, x_1, ..., x_n_desc, dmax), so the module's Genome(dr, dth, u, d, dmax)
+    is the two-descriptor case."""
 
-    __slots__ = ("dr", "dth", "u", "d", "dmax", "dec")
+    __slots__ = ("dr", "dth", "desc", "dmax", "dec")
 
-    def __init__(self, dr, dth, u, d, dmax):
-        """Store copies of the gene parts."""
+    def __init__(self, dr, dth, *parts):
+        """Store copies of the gene parts: parts = (x_1, ..., x_n_desc, dmax).  Raises ValueError if
+        no descriptor array is given."""
+        if len(parts) < 2:
+            raise ValueError("Genome(dr, dth, x_1, ..., x_n_desc, dmax) needs at least one descriptor array")
         self.dr, self.dth = np.array(dr, float), np.array(dth, float)
-        self.u, self.d = np.array(u, float), np.array(d, float)
-        self.dmax = float(dmax)
+        self.desc = [np.array(x, float) for x in parts[:-1]]
+        self.dmax = float(parts[-1])
         self.dec = None
 
+    @property
+    def u(self):
+        """First descriptor array (wt% U-235 with the module's table); the array itself, not a copy."""
+        return self.desc[0]
+
+    @property
+    def d(self):
+        """Second descriptor array (Gd rods with the module's table); the array itself, not a copy."""
+        return self.desc[1]
+
     def copy(self):
         """Independent copy (the decoded map is shared, it is never changed in place)."""
-        g = Genome(self.dr, self.dth, self.u, self.d, self.dmax)
+        g = Genome(self.dr, self.dth, *self.desc, self.dmax)
         g.dec = self.dec
         return g
 
     def key(self):
-        """Hashable key of the genome values."""
-        return (self.dr.tobytes(), self.dth.tobytes(), self.u.tobytes(), self.d.tobytes(), self.dmax)
+        """Hashable key of the genome values (for (u, d) the module's key, unchanged)."""
+        return (self.dr.tobytes(), self.dth.tobytes(), *(x.tobytes() for x in self.desc), self.dmax)
 
     def as_dict(self):
-        """Gene values as plain lists (for JSON)."""
-        return dict(dr=self.dr.tolist(), dth=self.dth.tolist(), u=self.u.tolist(), d=self.d.tolist(), dmax=self.dmax)
+        """Gene values as plain lists (for JSON): keys u and d for two descriptors (the module's
+        format, unchanged), else desc (one list per descriptor)."""
+        # shortcut: the key names depend on the descriptor count; M4.2 fixes one run-file genome format
+        fresh = dict(u=self.u.tolist(), d=self.d.tolist()) if len(self.desc) == 2 else \
+            dict(desc=[x.tolist() for x in self.desc])
+        return dict(dr=self.dr.tolist(), dth=self.dth.tolist(), **fresh, dmax=self.dmax)
 
 
 def random_genome(cl, rng, dmax=DMAX_FROZEN, freeze=True):
-    """Draw an initial genome (spec Section 5.3): dr in [-3, 3], dth, u, d uniform in their bounds;
-    D_max the frozen value, or uniform in [0.5, 4] if not frozen.  Not yet decoded."""
+    """Draw an initial genome (spec Section 5.3): dr in [-3, 3], dth and each descriptor uniform in
+    their bounds (drawn in that order, so (u, d) draws as before); D_max the frozen value, or uniform
+    in [0.5, 4] if not frozen.  Not yet decoded."""
     n = cl.n
-    return Genome(rng.uniform(-cl.dr_init, cl.dr_init, n), rng.uniform(*DTH_B, n), rng.uniform(*cl.u_b, n),
-                  rng.uniform(*cl.d_b, n), dmax if freeze else rng.uniform(*DMAX_B))
+    return Genome(rng.uniform(-cl.dr_init, cl.dr_init, n), rng.uniform(*DTH_B, n),
+                  *[rng.uniform(*b, n) for b in cl.bounds], dmax if freeze else rng.uniform(*DMAX_B))
 
 
 # ---------------------------------------------------------------------------------------------
@@ -368,7 +427,7 @@ def decode(cl, g, trace=None):
         while k >= 0:
             age[k] = a
             k, a = dest[k], a + 1
-    tdesign = snap_design(cl, g.u, g.d)
+    tdesign = snap_design(cl, *g.desc)
     design = np.where(fresh, tdesign, -1)
     return dict(dest=dest, reason=reason, snap_dist=snap, fresh=fresh, design=design, tdesign=tdesign,
                 pred=pred, age=age, n_fallback=n_fb, n_r2_fill=n_fill, n_rep_chain=n_chain, n_rep_loop=n_loop,
@@ -379,17 +438,17 @@ def write_back(cl, g, dec):
     """Return a copy of g whose expressed genes hold the snapped values (spec Section 4.6).
 
     Moved bundles: (dr, dth) = exact displacement from location k to its destination (both quarter-core
-    locations, so the canonical unfolded form).  Fresh locations: (u, d) = the snapped design's values.
-    Everything else, and D_max, is left unchanged.
+    locations, so the canonical unfolded form).  Fresh locations: every descriptor = the snapped
+    design's value.  Everything else, and D_max, is left unchanged.
     """
-    h = Genome(g.dr, g.dth, g.u, g.d, g.dmax)
+    h = Genome(g.dr, g.dth, *g.desc, g.dmax)
     mv = dec["dest"] >= 0
     j = dec["dest"][mv]
     h.dr[mv] = cl.r[j] - cl.r[mv]
     h.dth[mv] = cl.th[j] - cl.th[mv]
     f = dec["fresh"]
-    h.u[f] = cl.design_ud[dec["design"][f], 0]
-    h.d[f] = cl.design_ud[dec["design"][f], 1]
+    for j, x in enumerate(h.desc):
+        x[f] = cl.design_ud[dec["design"][f], j]
     return h
 
 
@@ -410,8 +469,8 @@ def express(cl, g):
         # (unexpressed) value back where that keeps the same map
         mv = dec2["dest"] >= 0
         fr = dec2["fresh"]
-        hr = Genome(np.where(mv, h.dr, g.dr), np.where(mv, h.dth, g.dth), np.where(fr, h.u, g.u),
-                    np.where(fr, h.d, g.d), h.dmax)
+        hr = Genome(np.where(mv, h.dr, g.dr), np.where(mv, h.dth, g.dth),
+                    *[np.where(fr, a, b) for a, b in zip(h.desc, g.desc)], h.dmax)
         dr_ = decode(cl, hr)
         if dr_["key"] == dec2["key"]:
             h, dec2 = hr, dr_
@@ -441,14 +500,14 @@ def adjacent_once_pairs(cl, age):
 # ---------------------------------------------------------------------------------------------
 def blend(rng, ga, gb, freeze=True):
     """Blend crossover (spec Section 5.1): w ~ U(0, 1); child 1 = w a + (1 - w) b, child 2 =
-    (1 - w) a + w b, on all four numbers of every gene and on D_max (unless frozen).  Children are
+    (1 - w) a + w b, on every number of every gene (dr, dth, each descriptor) and on D_max (unless frozen).  Children are
     not yet decoded.  Returns (child 1, child 2, w)."""
     w = rng.random()
     kids = []
     for p, q in ((w, 1 - w), (1 - w, w)):
         dm = ga.dmax if freeze else p * ga.dmax + q * gb.dmax
-        kids.append(Genome(p * ga.dr + q * gb.dr, p * ga.dth + q * gb.dth, p * ga.u + q * gb.u,
-                           p * ga.d + q * gb.d, dm))
+        kids.append(Genome(p * ga.dr + q * gb.dr, p * ga.dth + q * gb.dth,
+                           *[p * a + q * b for a, b in zip(ga.desc, gb.desc)], dm))
     return kids[0], kids[1], w
 
 
@@ -468,14 +527,13 @@ def mutate(cl, rng, g, freeze=True):
     clipped to their bounds.  Returns (new undecoded Genome, (kind, location))."""
     parts = mutable_parts(cl, g, freeze)
     kind, k = parts[int(rng.integers(len(parts)))]
-    h = Genome(g.dr, g.dth, g.u, g.d, g.dmax)
-    U_B, D_B = cl.u_b, cl.d_b
+    h = Genome(g.dr, g.dth, *g.desc, g.dmax)
     if kind == "move":
         h.dr[k] = np.clip(h.dr[k] + rng.normal(0, cl.sig_dr), *DR_B)
         h.dth[k] = np.clip(h.dth[k] + rng.normal(0, cl.sig_dth), *DTH_B)
     elif kind == "fresh":
-        h.u[k] = np.clip(h.u[k] + rng.normal(0, cl.sig_fresh * (U_B[1] - U_B[0])), *U_B)
-        h.d[k] = np.clip(h.d[k] + rng.normal(0, cl.sig_fresh * (D_B[1] - D_B[0])), *D_B)
+        for x, (lo, hi) in zip(h.desc, cl.bounds):        # one step per descriptor, in order
+            x[k] = np.clip(x[k] + rng.normal(0, cl.sig_fresh * (hi - lo)), lo, hi)
     else:
         h.dmax = float(np.clip(h.dmax + rng.normal(0, cl.sig_dmax), *DMAX_B))
     return h, (kind, k)
@@ -483,19 +541,21 @@ def mutate(cl, rng, g, freeze=True):
 
 def _step(cl, rng, g, kind, k):
     """One never-silent mutation draw on part (kind, k) of decoded genome g: a Gaussian move or D_max
-    step as in mutate, or, for a fresh location, the nearest other fresh design.  Returns a Genome."""
-    h = Genome(g.dr, g.dth, g.u, g.d, g.dmax)
-    U_B, D_B = cl.u_b, cl.d_b
+    step as in mutate, or, for a fresh location, the nearest other fresh design in the scaled
+    descriptor space (a tie goes to the type listed first in the library).  Returns a Genome."""
+    h = Genome(g.dr, g.dth, *g.desc, g.dmax)
     if kind == "move":
         h.dr[k] = np.clip(h.dr[k] + rng.normal(0, cl.sig_dr), *DR_B)
         h.dth[k] = np.clip(h.dth[k] + rng.normal(0, cl.sig_dth), *DTH_B)
     elif kind == "fresh":
         cur = g.dec["design"][k]
-        su = (cl.design_ud[:, 0] - U_B[0]) / (U_B[1] - U_B[0])
-        sd = (cl.design_ud[:, 1] - D_B[0]) / (D_B[1] - D_B[0])
-        dd = np.hypot(su - su[cur], sd - sd[cur])
+        s = cl.scaled(cl.design_ud)                          # (n_types, n_desc)
+        dd = np.sqrt(((s - s[cur]) ** 2).sum(axis=1))
         dd[cur] = np.inf
-        h.u[k], h.d[k] = cl.design_ud[int(np.argmin(dd))]
+        # shortcut: a distance tie goes to the first type in the library (spec names no tie rule here)
+        new = cl.design_ud[int(np.argmin(dd))]
+        for j, x in enumerate(h.desc):
+            x[k] = new[j]
     else:
         h.dmax = float(np.clip(h.dmax + rng.normal(0, cl.sig_dmax), *DMAX_B))
     return h
diff --git a/ssga/specpga.py b/ssga/specpga.py
index b80b86c..168eb9d 100644
--- a/ssga/specpga.py
+++ b/ssga/specpga.py
@@ -27,10 +27,10 @@ import numpy as np
 from . import cpga as C
 from .bwr_toy import ToyBWR
 
-GROUPS = ("move", "fresh", "dmax")        # gene groups: (dr, dth); (u, d); D_max
+GROUPS = ("move", "fresh", "dmax")        # gene groups: (dr, dth); the fresh descriptors (u, d); D_max
 STAGES = (("move",), ("move", "fresh", "dmax"))
 DEBUTS = (25,)
-DEFAULT_DESIGN = "A"                      # fresh design the frozen (u, d) genes point at
+DEFAULT_DESIGN = "A"                      # fresh design the frozen fresh genes point at
 DEBUT_MODES = ("mutated", "random")
 
 
@@ -55,11 +55,12 @@ def check_schedule(stages, debuts, n_gen):
 
 
 def default_genome(cl, rng, design=DEFAULT_DESIGN, dmax=C.DMAX_FROZEN):
-    """Initial slice genome: (dr, dth) drawn as in the CPGA; (u, d) at the default design's values
-    at every location; D_max at its frozen value.  Not yet decoded."""
+    """Initial slice genome: (dr, dth) drawn as in the CPGA; every fresh descriptor at the default
+    design's value at every location; D_max at its frozen value.  Not yet decoded.  Raises ValueError
+    if ``design`` is not a type of cl's library."""
     n = cl.n
-    u, d = cl.design_ud[cl.m.types.index(design)]
-    return C.Genome(rng.uniform(-cl.dr_init, cl.dr_init, n), rng.uniform(*C.DTH_B, n), np.full(n, u), np.full(n, d),
+    vals = cl.design_ud[cl.m.types.index(design)]
+    return C.Genome(rng.uniform(-cl.dr_init, cl.dr_init, n), rng.uniform(*C.DTH_B, n), *[np.full(n, v) for v in vals],
                     dmax)
 
 
@@ -74,10 +75,9 @@ def blend_open(rng, ga, gb, open_):
             return p * s + q * t
         dr = mix(ga.dr, gb.dr) if "move" in open_ else x.dr
         dth = mix(ga.dth, gb.dth) if "move" in open_ else x.dth
-        u = mix(ga.u, gb.u) if "fresh" in open_ else x.u
-        d = mix(ga.d, gb.d) if "fresh" in open_ else x.d
+        desc = [mix(a, b) for a, b in zip(ga.desc, gb.desc)] if "fresh" in open_ else x.desc
         dm = mix(ga.dmax, gb.dmax) if "dmax" in open_ else x.dmax
-        kids.append(C.Genome(dr, dth, u, d, dm))
+        kids.append(C.Genome(dr, dth, *desc, dm))
     return kids[0], kids[1], w
 
 
@@ -112,8 +112,8 @@ def debut_genome(cl, rng, elite, open_, mode="mutated", taken=None):
     """One non-elite individual of a debut generation, expressed.
 
     mode "mutated" (the default, Pete's rule of 2026-12-08, after the 2021 paper): every gene of the
-    elite gets one CPGA mutation step (dr, dth, u, d Gaussian with the CPGA's standard deviations;
-    D_max too if its group is open), and the mutation is never silent: the whole draw is repeated, up
+    elite gets one CPGA mutation step (dr, dth and each fresh descriptor Gaussian with the CPGA's
+    standard deviations; D_max too if its group is open), and the mutation is never silent: the whole draw is repeated, up
     to C.MUT_DRAWS times, until the decoded loading differs from the elite's and from every loading in
     ``taken`` (keys of the debut individuals made so far).  mode "random": every gene drawn at random,
     the CPGA's initial draw (D_max drawn in [0.5, 4] if open, else kept frozen).
@@ -122,12 +122,12 @@ def debut_genome(cl, rng, elite, open_, mode="mutated", taken=None):
     taken = set() if taken is None else taken
     if mode == "random":
         return C.express(cl, C.random_genome(cl, rng, elite.dmax, freeze="dmax" not in open_)), 1
-    su, sd = cl.sig_fresh * (cl.u_b[1] - cl.u_b[0]), cl.sig_fresh * (cl.d_b[1] - cl.d_b[0])
+    sig = [cl.sig_fresh * (hi - lo) for lo, hi in cl.bounds]
     for draw in range(1, cl.mut_draws + 1):
+        # argument order fixes the draw order: dr, dth, each descriptor, D_max (as the (u, d) code drew)
         h = C.Genome(np.clip(elite.dr + rng.normal(0, cl.sig_dr, n), *C.DR_B),
                      np.clip(elite.dth + rng.normal(0, cl.sig_dth, n), *C.DTH_B),
-                     np.clip(elite.u + rng.normal(0, su, n), *cl.u_b),
-                     np.clip(elite.d + rng.normal(0, sd, n), *cl.d_b),
+                     *[np.clip(x + rng.normal(0, s, n), *b) for x, s, b in zip(elite.desc, sig, cl.bounds)],
                      float(np.clip(elite.dmax + rng.normal(0, cl.sig_dmax), *C.DMAX_B)) if "dmax" in open_ else elite.dmax)
         e = C.express(cl, h)
         if e.dec["key"] != elite.dec["key"] and e.dec["key"] not in taken:
@@ -145,13 +145,13 @@ def run(seed=0, pop_size=C.POP_SIZE, n_gen=C.N_GEN, p_cross=C.P_CROSS, p_mut=C.P
     are drawn by debut_genome; no crossover or mutation happens in that generation.  history entries
     are the CPGA's plus ``stage`` (0-based) and ``debut`` (True in a debut generation)."""
     check_schedule(stages, debuts, n_gen)
-    if design not in C.DESIGN_UD:
-        raise ValueError(f"design must be one of {tuple(C.DESIGN_UD)}")
     if debut_mode not in DEBUT_MODES:
         raise ValueError(f"debut_mode must be one of {DEBUT_MODES}")
     t0 = time.perf_counter()
     if cl is None:
         cl = C.CLayout(model if model is not None else ToyBWR())
+    if design not in cl.m.types:
+        raise ValueError(f"design must be one of {tuple(cl.m.types)}")
     rng = np.random.default_rng(seed)
     ev = C.Evaluator(cl, n_cycles)
     stage_of = np.searchsorted(np.asarray(debuts), np.arange(n_gen + 1), side="right")
```

### Cell 2: the driver

One script runs every calculation below from a clean start: it removes `proto_out/`, extracts the unmodified code from commit `d82af71` into `/tmp/m31_head`, runs both presets with it and with the new code (two worker processes), compares, remakes the synthetic library (and checks that the remade files equal the committed ones), runs the snap checks and the short runs. Its log is `proto_out/logs/rerun_all.log`.

Code:

```bash
#!/usr/bin/env bash
# Clean rerun of every M3.1 calculation (build/calcs/nd_gene_identity.md).  Run from the worktree root:
#   nohup bash proto/rerun_all.sh > proto_out_rerun.log 2>&1 &      (about 15 minutes on 2 cores)
# Uses at most 2 worker processes.  Writes proto_out/ (removed first).
set -euo pipefail
export PYTHONPATH="$PWD"
HEAD_COMMIT=d82af71            # branch head before M3.1 (unmodified gatool)
rm -rf proto_out /tmp/m31_head
mkdir -p proto_out/logs /tmp/m31_head
git archive "$HEAD_COMMIT" gatool ssga toybwr | tar -x -C /tmp/m31_head
echo "== 1. unmodified gatool (commit $HEAD_COMMIT), presets cpga and specpga, seeds 0 and 1"
(cd /tmp/m31_head && PYTHONPATH=/tmp/m31_head python3 -m gatool run --preset cpga --seeds 0-1 --workers 2 \
    --out "$OLDPWD/proto_out/head/cpga" && PYTHONPATH=/tmp/m31_head python3 -m gatool run --preset specpga \
    --seeds 0-1 --workers 2 --out "$OLDPWD/proto_out/head/specpga") > proto_out/logs/head_runs.log 2>&1
echo "== 2. n-dimensional gene (this worktree, commit $(git rev-parse --short HEAD)), same presets and seeds"
python3 -m gatool run --preset cpga --seeds 0-1 --workers 2 --out proto_out/nd/cpga > proto_out/logs/nd_preset_runs.log 2>&1
python3 -m gatool run --preset specpga --seeds 0-1 --workers 2 --out proto_out/nd/specpga >> proto_out/logs/nd_preset_runs.log 2>&1
echo "== 3. field-by-field comparison with the stored runs and the unmodified gatool"
for p in cpga specpga; do
  python3 proto/compare_stored.py --preset $p --run proto_out/nd/$p --stored results/$p --head proto_out/head/$p --reeval \
    || echo "compare $p: exit $?"
done | tee proto_out/compare_stored.txt
for p in cpga specpga; do       # sanity check: the unmodified gatool against the stored runs
  python3 proto/compare_stored.py --preset $p --run proto_out/head/$p --stored results/$p || echo "compare head $p: exit $?"
done > proto_out/compare_stored_head.txt
echo "== 4. synthetic 3-descriptor library, snap checks and short runs of every CP combination"
python3 proto/make_3desc_data.py
git diff --exit-code proto/data && echo "data files unchanged by the remake"
python3 proto/snap_checks.py | tee proto_out/snap_checks.txt
python3 proto/short_runs_3desc.py --jobs 2
echo "== done"
```

### Cell 3: field-by-field comparison with the stored runs

The tables `BEST_SAME`, `BEST_OTHER`, `MAP` and `SETTINGS` and the function `pairs` pair each stored field with its gatool field: the top-level seed, distinct designs evaluated and model identifier; the settings against the resolved configuration; the best genome; every key of the best result that gatool carries (`n_A`, `n_B` against `n_fresh_by_type`); the decoded map and the last-cycle loading; the hall of fame (F and genome of each of the 5 entries); and every history key both carry, as one list over the 76 generations. `diff` compares exactly. `--reeval` decodes and evaluates the fittest genome again with the new code and compares every key of the stored `best` (except `n_pass`, see Section 4). `--head` diffs the whole run file against the unmodified gatool's.

Code:

```python
"""Field-by-field comparison of gatool run files with the stored module runs (M3.1 prototype).

Purpose: show whether the `cpga` and `specpga` presets, run with the n-dimensional CP fresh gene,
give run files identical to the stored 240-core module runs (results/cpga, results/specpga) for
the given seeds, and list every field that differs.  Optionally also compares the run files with
those of the unmodified gatool (the branch head before M3.1), every field.
Inputs: gatool run folders (run_seed<k>.json) and the stored module run files (run_seed<k>.json).
The two files have different layouts; BEST_SAME, BEST_OTHER, MAP and SETTINGS below and pairs() pair
each stored field with its gatool field.
Stored fields with no gatool counterpart are listed as such, not compared.
Exact comparison: numbers with ==, lists element by element, no tolerance, except where the gatool
file rounds (loading E0 to 4 decimals; the stored value is rounded the same way before comparing).
Run from the worktree root:
  python3 proto/compare_stored.py --preset cpga --run proto_out/nd/cpga --stored results/cpga --seeds 0,1 \
      [--head DIR] [--reeval]
--reeval also decodes the gatool fittest genome again with the n-dimensional code (descriptor table
from the run's own configuration through gatool.settings.fuel_table) and evaluates it alone over the
run's cycles with the reference GA's fitness, then compares every key of the stored "best" result,
including those the gatool run file does not carry (F_raw, keff_rod, ...).  n_pass (decode /
write-back passes of the GA's own child) is printed but not compared: a written-back genome needs one
pass by construction, whatever the code.
Expected differences from the unmodified gatool run file: git_commit, time_s (wall time) and
config.run.out (the output folder).
Exit code 0 if every compared field is identical, else 1.
"""
import argparse
import json
import os
import sys

# stored "best" (the module's best design, evaluated alone) -> gatool "fittest" (hall-of-fame best)
BEST_SAME = ("F", "f_k", "f_pbpr", "f_sdm", "f_eoc", "f_cost", "pbpr", "sdm", "L_efpd", "cost", "n_fresh", "n_once",
             "n_twice", "resid_max", "resid_mean", "cyc_L_efpd", "pbpr_states", "n_rep_chain", "n_rep_loop", "n_poor",
             "n_offcore", "mean_snap")
BEST_OTHER = {"n_rep_once": "repairs.n_rep_once", "n_rep_r2": "repairs.n_rep_r2", "n_r2_fill": "repairs.n_r2_fill",
              "n_fallback": "repairs.n_fallback", "converged": "express_converged",
              "n_A": "n_fresh_by_type.A", "n_B": "n_fresh_by_type.B"}
MAP = {"dest": "map.dest", "reason": "map.reason", "design": "map.design", "age": "map.age",
       "last_cycle_age": "loading.age", "last_cycle_type": "loading.type", "last_cycle_E0": "loading.E0"}
SETTINGS = {"pop": "ga.pop_size", "gen": "ga.n_gen", "cycles": "ga.n_cycles", "pc": "ga.p_cross", "pm": "ga.p_mut",
            "F0": "fom.f0", "dmax": "cp.dmax", "freeze": "cp.freeze_dmax", "mutation": "cp.mutation",
            "stages": "spe.stages", "debuts": "spe.debuts", "design": "spe.frozen_design",
            "debut_mode": "spe.debut_mode"}


def get(d, path):
    """Value at a dotted path in nested dicts, or KeyError."""
    for p in path.split("."):
        d = d[p]
    return d


def diff(a, b, path=""):
    """List of (path, a, b) where a and b differ (exact; recursion into dicts and lists)."""
    if isinstance(a, dict) and isinstance(b, dict):
        out = []
        for k in sorted(set(a) | set(b), key=str):
            if k not in a or k not in b:
                out.append((f"{path}.{k}", a.get(k, "<missing>"), b.get(k, "<missing>")))
            else:
                out += diff(a[k], b[k], f"{path}.{k}")
        return out
    if isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            return [(path, f"<{len(a)} items>", f"<{len(b)} items>")]
        out = []
        for i, (x, y) in enumerate(zip(a, b)):
            out += diff(x, y, f"{path}[{i}]")
        return out
    return [] if a == b else [(path, a, b)]


def pairs(stored, run):
    """(stored field, gatool field, stored value, gatool value) for every paired field, and the list of
    stored fields with no gatool counterpart."""
    fit = run["fittest"]
    out, none = [], []

    def add(sname, gname, sval, groot):
        try:
            out.append((sname, gname, sval, get(groot, gname)))
        except (KeyError, TypeError):
            none.append(sname)

    for k in ("seed", "n_eval", "model_version"):
        add(k, k, stored[k], run)
    add("ga_best_F", "fittest.F_at_selection", stored["ga_best_F"], run)
    for k, v in stored["settings"].items():
        if k in SETTINGS:
            add(f"settings.{k}", "config." + SETTINGS[k], v, run)
        else:
            none.append(f"settings.{k}")
    for k, v in stored["best_genome"].items():
        add(f"best_genome.{k}", f"fittest.genome.{k}", v, run)
    for k, v in stored["best"].items():
        g = k if k in BEST_SAME else BEST_OTHER.get(k)
        if g is None:
            none.append(f"best.{k}")
        else:
            add(f"best.{k}", f"fittest.{g}", v, run)
    for k, v in stored["best_map"].items():
        if k == "fresh":            # gatool's map has no fresh list: a location is fresh where design >= 0
            out.append(("best_map.fresh", "fittest.map.design >= 0", v, [x >= 0 for x in fit["map"]["design"]]))
        elif k in MAP:
            add(f"best_map.{k}", f"fittest.{MAP[k]}", [round(x, 4) for x in v] if k == "last_cycle_E0" else v, run)
        else:
            none.append(f"best_map.{k}")
    if len(stored["hof"]) != len(run["hof"]):
        out.append(("hof (length)", "hof (length)", len(stored["hof"]), len(run["hof"])))
    for i, (s, g) in enumerate(zip(stored["hof"], run["hof"])):
        out.append((f"hof[{i}].F", f"hof[{i}].F", s["F"], g["F"]))
        out.append((f"hof[{i}].genome", f"hof[{i}].genome", s["genome"], g["genome"]))
    sh, gh = stored["history"], run["history"]
    out.append(("history (length)", "history (length)", len(sh), len(gh)))
    keys = [k for k in sh[0] if k in gh[0]]
    none += [f"history[].{k}" for k in sh[0] if k not in gh[0]]
    for k in keys:
        out.append((f"history[].{k}", f"history[].{k}", [h[k] for h in sh], [h[k] for h in gh]))
    for k in stored:
        if k not in ("seed", "n_eval", "model_version", "ga_best_F", "settings", "best_genome", "best", "best_map",
                     "hof", "history"):
            none.append(k)
    return out, none


def reeval(run):
    """Result dict of the run's fittest genome, decoded and evaluated again with the n-dimensional code."""
    import numpy as np
    from gatool.settings import data_path, fuel_table
    from ssga import cpga as C
    from toybwr import ToyBWR
    cfg = run["config"]
    m = ToyBWR(data_path(cfg))
    cl = C.CLayout(m, design_ud=fuel_table(cfg, m)["table"])
    g = run["fittest"]["genome"]
    desc = [g["u"], g["d"]] if "u" in g else g["desc"]
    e = C.express(cl, C.Genome(np.array(g["dr"]), np.array(g["dth"]), *map(np.array, desc), g["dmax"]))
    return C.evaluate_population(cl, [e], cfg["ga"]["n_cycles"])[0]


def main():
    """Compare and print; returns the exit code."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--preset", required=True)
    ap.add_argument("--run", required=True, help="gatool run folder")
    ap.add_argument("--stored", required=True, help="stored module run folder")
    ap.add_argument("--seeds", default="0,1")
    ap.add_argument("--head", help="gatool run folder of the unmodified code (optional)")
    ap.add_argument("--reeval", action="store_true", help="re-evaluate the fittest genome (see above)")
    a = ap.parse_args()
    bad = 0
    for seed in [int(s) for s in a.seeds.split(",")]:
        with open(os.path.join(a.run, f"run_seed{seed}.json")) as f:
            run = json.load(f)
        with open(os.path.join(a.stored, f"run_seed{seed}.json")) as f:
            stored = json.load(f)
        out, none = pairs(stored, run)
        nd = [(s, g, diff(sv, gv)) for s, g, sv, gv in out]
        differing = [(s, g, d) for s, g, d in nd if d]
        n_values = sum(len(json.dumps(sv)) for _, _, sv, _ in out)
        print(f"{a.preset} seed {seed}: {len(out)} paired fields compared ({n_values} characters of stored JSON), "
              f"{len(out) - len(differing)} identical, {len(differing)} differ")
        for s, g, d in differing:
            print(f"  DIFFERS {s} <-> {g}: {len(d)} value(s), first {d[0]}")
        print(f"  stored fields with no gatool counterpart (not compared): {', '.join(none)}")
        bad += len(differing)
        if a.reeval:
            r = reeval(run)
            keys = [k for k in stored["best"] if k != "n_pass"]
            rd = diff({k: stored["best"][k] for k in keys}, {k: r[k] for k in keys if k in r})
            print(f"  re-evaluated fittest genome vs stored best: {len(keys)} keys, "
                  + ("all identical" if not rd else f"{len(rd)} differing value(s), first {rd[0]}")
                  + f" (n_pass not compared: stored {stored['best'].get('n_pass')}, re-evaluated {r['n_pass']})")
            bad += len(rd)
        if a.head:
            with open(os.path.join(a.head, f"run_seed{seed}.json")) as f:
                head = json.load(f)
            hd = diff(head, run)
            exp = [x for x in hd if x[0] in (".time_s", ".git_commit", ".config.run.out")]
            other = [x for x in hd if x not in exp]
            print(f"  vs unmodified gatool run file: {len(hd)} differing value(s): "
                  + ", ".join(p for p, _, _ in exp) + (" (expected)" if exp else ""))
            for p, x, y in other[:20]:
                print(f"  DIFFERS from head {p}: {x!r} vs {y!r}")
            bad += len(other)
    print("RESULT: " + ("identical in every compared field" if not bad else f"{bad} differing field(s)"))
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
```

Output:

```text
cpga seed 0: 75 paired fields compared (36672 characters of stored JSON), 75 identical, 0 differ
  stored fields with no gatool counterpart (not compared): best.F_raw, best.F_sel, best.cyc_pbpr, best.cyc_sdm, best.cyc_n_fresh, best.n_forced, best.n_pass, best.n_adj_once, best.n_trans_fresh, best.n_old, best.map_age_match, best.keff_rod, best_map.nodes, history[].mean_n_fresh, history[].mean_snap, history[].mean_offcore, history[].mean_poor, history[].mean_rep, history[].mean_dmax, history[].best_dmax, time_s, rewrite_redecode_same
  re-evaluated fittest genome vs stored best: 40 keys, all identical (n_pass not compared: stored 1, re-evaluated 1)
  vs unmodified gatool run file: 3 differing value(s): .config.run.out, .git_commit, .time_s (expected)
cpga seed 1: 75 paired fields compared (36845 characters of stored JSON), 75 identical, 0 differ
  stored fields with no gatool counterpart (not compared): best.F_raw, best.F_sel, best.cyc_pbpr, best.cyc_sdm, best.cyc_n_fresh, best.n_forced, best.n_pass, best.n_adj_once, best.n_trans_fresh, best.n_old, best.map_age_match, best.keff_rod, best_map.nodes, history[].mean_n_fresh, history[].mean_snap, history[].mean_offcore, history[].mean_poor, history[].mean_rep, history[].mean_dmax, history[].best_dmax, time_s, rewrite_redecode_same
  re-evaluated fittest genome vs stored best: 40 keys, all identical (n_pass not compared: stored 1, re-evaluated 1)
  vs unmodified gatool run file: 3 differing value(s): .config.run.out, .git_commit, .time_s (expected)
RESULT: identical in every compared field
specpga seed 0: 79 paired fields compared (34544 characters of stored JSON), 79 identical, 0 differ
  stored fields with no gatool counterpart (not compared): best.F_raw, best.F_sel, best.cyc_pbpr, best.cyc_sdm, best.cyc_n_fresh, best.n_forced, best.n_pass, best.n_adj_once, best.n_trans_fresh, best.n_old, best.map_age_match, best.keff_rod, best_map.nodes, history[].median_F, history[].n_A, history[].n_B, history[].mean_n_fresh, history[].mean_dmax, history[].best_dmax, time_s, found_gen, rewrite_redecode_same
  re-evaluated fittest genome vs stored best: 40 keys, all identical (n_pass not compared: stored 3, re-evaluated 1)
  vs unmodified gatool run file: 3 differing value(s): .config.run.out, .git_commit, .time_s (expected)
specpga seed 1: 79 paired fields compared (33865 characters of stored JSON), 79 identical, 0 differ
  stored fields with no gatool counterpart (not compared): best.F_raw, best.F_sel, best.cyc_pbpr, best.cyc_sdm, best.cyc_n_fresh, best.n_forced, best.n_pass, best.n_adj_once, best.n_trans_fresh, best.n_old, best.map_age_match, best.keff_rod, best_map.nodes, history[].median_F, history[].n_A, history[].n_B, history[].mean_n_fresh, history[].mean_dmax, history[].best_dmax, time_s, found_gen, rewrite_redecode_same
  re-evaluated fittest genome vs stored best: 40 keys, all identical (n_pass not compared: stored 3, re-evaluated 1)
  vs unmodified gatool run file: 3 differing value(s): .config.run.out, .git_commit, .time_s (expected)
RESULT: identical in every compared field
```

### Cell 4: the synthetic three-descriptor library

The script copies the 240-core file, adds types C and D, and writes three descriptors for every type into the data file. It also writes the same library without the descriptor fields plus a TOML table `[fuel.<type>]` with three descriptors (`u235_wt`, `n_gd`, `gd_wt`), for the second source.

Code:

```python
"""Make the synthetic fuel library with three numeric descriptors per type (M3.1 prototype).

Purpose: a data file that toybwr accepts, with four fresh fuel types A, B, C, D, each carrying three
numeric descriptors in the data file (the toybwr 2.1.0 field names enrichment_wt_pct, gd2o3_wt_pct,
n_gd_rods), so that the CP fresh gene must be three-dimensional.  Also writes a TOML file that gives
the same library's descriptors through gatool's own table [fuel.<type>] (three made-up names), for
the second descriptor source.
Inputs: toybwr's released 240-bundle data file (toybwr.model.core_data_path(240)).
Assumptions (made-up data, not physics): C lies halfway between A and B (k-inf parameters and cost
averaged); D is two thirds A and one third B.  The Gd2O3 weight percents (A 5, B 4, C 6, D 3) are
invented so that the third descriptor is not a function of the other two.  The inventory and the
reference pattern are unchanged (only A and B), so the regions and cycle 1 are the 240 core's.
Run from the worktree root:  python3 proto/make_3desc_data.py
Writes proto/data/bwr_toy_data_3desc.json and proto/data/fuel_3desc.toml.
Raises: OSError if a file cannot be read or written.
"""
import json
import os

from toybwr.model import core_data_path

DESC = {  # type: (enrichment_wt_pct, gd2o3_wt_pct, n_gd_rods)
    "A": (4.2, 5.0, 8), "B": (3.6, 4.0, 5), "C": (3.9, 6.0, 6), "D": (4.0, 3.0, 7)}
MIX = {"C": 0.5, "D": 2.0 / 3.0}   # share of A in the k-inf parameters and cost of the made-up types


def main():
    """Write the data file and the TOML table; print the descriptor table."""
    with open(core_data_path(240)) as f:
        d = json.load(f)
    a, b = d["fuel_types"]["A"], d["fuel_types"]["B"]
    for t, w in MIX.items():
        d["fuel_types"][t] = {k: round(w * a[k] + (1 - w) * b[k], 6) for k in a if k != "label"}
    for t, (e, g, n) in DESC.items():
        ft = d["fuel_types"][t]
        ft["label"] = f"{e:.1f} wt% U-235, {n} Gd rods"
        ft.update(enrichment_wt_pct=e, gd2o3_wt_pct=g, n_gd_rods=n)
    d["about"] = ("SYNTHETIC test file made by proto/make_3desc_data.py from the 240-assembly toy file: adds fuel "
                  "types C and D and three numeric descriptors per type.")
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(os.path.join(here, "data"), exist_ok=True)
    with open(os.path.join(here, "data", "bwr_toy_data_3desc.json"), "w") as f:
        json.dump(d, f, indent=1)
    lines = ["# Descriptors of the synthetic library (proto/data/bwr_toy_data_3desc.json) through gatool's own table.",
             "# The names differ from the data file's, so a run with this file and the data file without its",
             "# descriptor fields (proto/data/bwr_toy_data_3desc_nodesc.json) takes them from here."]
    for t, (e, g, n) in DESC.items():
        lines += [f"[fuel.{t}]", f"u235_wt = {e}", f"n_gd = {n}", f"gd_wt = {g}"]
    with open(os.path.join(here, "data", "fuel_3desc.toml"), "w") as f:
        f.write("\n".join(lines) + "\n")
    for t in DESC:
        for k in ("enrichment_wt_pct", "gd2o3_wt_pct", "n_gd_rods"):
            d["fuel_types"][t].pop(k)
    d["about"] += " Descriptor fields removed (for the [fuel.<type>] route)."
    with open(os.path.join(here, "data", "bwr_toy_data_3desc_nodesc.json"), "w") as f:
        json.dump(d, f, indent=1)
    for t, v in DESC.items():
        print(t, v)


if __name__ == "__main__":
    main()
```

Output:

```text
A (4.2, 5.0, 8)
B (3.6, 4.0, 5)
C (3.9, 6.0, 6)
D (4.0, 3.0, 7)
data files unchanged by the remake
```

### Cell 5: snap and never-silent step on the three-descriptor library

This checks the new geometry directly. The checks are numbered (1) to (5) as in the script's docstring, and the code comments use the same numbers. The point in check 3 is chosen at scaled coordinates (0.62, 1.0, 0.6): with all three descriptors it is nearest C; with the Gd2O3 descriptor left out (a two-descriptor layout of the same library) it is nearest D. So the third number takes part in the snap. Check 4 puts a point at the exact-arithmetic midpoint of C and D: floating-point rounding decides it, and the expected output is `-> snap D`, the dearer type (F-0009); it does not test the cost tie rule. Check 5 steps one fresh location of each type of a random genome and compares the new type with the nearest other type computed by hand from the scaled table.

Code:

```python
"""Sanity checks of the n-dimensional snap and never-silent fresh step on the 3-descriptor library (M3.1).

Purpose: show on proto/data/bwr_toy_data_3desc.json that (1) the descriptor table comes from the data
file, (2) each library row snaps to its own type, (3) the third descriptor changes the snap of a point
whose nearest type differs when it is left out, (4) an exact-arithmetic tie between C and D is decided
by floating-point rounding, not by cost, and (5) the never-silent fresh step goes from each type to its
nearest other type in the scaled descriptor space.
Run from the worktree root:  PYTHONPATH=. python3 proto/snap_checks.py   (prints the results)
"""
import numpy as np
from gatool.settings import fuel_table, resolve
from ssga import cpga as C
from toybwr import ToyBWR

m = ToyBWR("proto/data/bwr_toy_data_3desc.json")
cfg, _ = resolve({"run": {"variant": "cp"}})
# 1. the descriptor table comes from the data file
ft = fuel_table(cfg, m)
print("source", ft["source"], "names", ft["names"])
cl = C.CLayout(m, design_ud=ft["table"])
print("bounds", cl.bounds)
print("scaled rows", dict(zip(m.types, np.round(cl.scaled(cl.design_ud), 4).tolist())))
print("cost", dict(zip(m.types, m.tp["cost_Musd"].tolist())))
# 2. each library row snaps to itself
print("rows snap to themselves:", [m.types[int(C.snap_design(cl, *row))] for row in cl.design_ud])
# 3. the third descriptor decides: scaled point (0.62, 1.0, 0.6)
lo = np.array([b[0] for b in cl.bounds]); hi = np.array([b[1] for b in cl.bounds])
p = lo + np.array([0.62, 1.0, 0.6]) * (hi - lo)
print("point", np.round(p, 4).tolist(), "3-D snap:", m.types[int(C.snap_design(cl, *p))])
cl2 = C.CLayout(m, design_ud={t: (v[0], v[2]) for t, v in ft["table"].items()})
print("same point without gd2o3 (2-D):", m.types[int(C.snap_design(cl2, p[0], p[2]))])
# 4. exact-arithmetic tie between C and D; rounding decides it (D), not cost; see F-0009
s = cl.scaled(cl.design_ud)
mid = lo + (s[2] + s[3]) / 2 * (hi - lo)
d2 = ((cl.scaled(mid) - s) ** 2).sum(axis=1)
print("C/D midpoint distances", d2.tolist(), "-> snap", m.types[int(C.snap_design(cl, *mid))])
# 5. never-silent fresh step: from each type to the nearest other type in scaled space
rng = np.random.default_rng(0)
g = C.express(cl, C.random_genome(cl, rng))
dd = np.sqrt(((s[:, None] - s[None]) ** 2).sum(-1)); np.fill_diagonal(dd, np.inf)
for t in range(len(m.types)):
    k = int(np.flatnonzero(g.dec["design"] == t)[0]) if (g.dec["design"] == t).any() else None
    if k is None:
        print(m.types[t], "not in this genome"); continue
    e = C.express(cl, C._step(cl, rng, g, "fresh", k))
    print(f"step from {m.types[t]} at location {k}: -> {m.types[int(e.dec['design'][k])]} "
          f"(nearest other {m.types[int(np.argmin(dd[t]))]})")
```

Output:

```text
source data names ('enrichment_wt_pct', 'gd2o3_wt_pct', 'n_gd_rods')
bounds [(3.6, 4.2), (3.0, 6.0), (5.0, 8.0)]
scaled rows {'A': [1.0, 0.6667, 1.0], 'B': [0.0, 0.3333, 0.0], 'C': [0.5, 1.0, 0.3333], 'D': [0.6667, 0.0, 0.6667]}
cost {'A': 1.3, 'B': 1.1, 'C': 1.2, 'D': 1.233333}
rows snap to themselves: ['A', 'B', 'C', 'D']
point [3.972, 6.0, 6.8] 3-D snap: C
same point without gd2o3 (2-D): D
C/D midpoint distances [0.45138888888888884, 0.6180555555555556, 0.2847222222222223, 0.2847222222222222] -> snap D
step from A at location 22: -> D (nearest other D)
step from B at location 46: -> C (nearest other C)
step from C at location 3: -> B (nearest other B)
step from D at location 1: -> A (nearest other A)
```

### Cell 6: every CP combination on the three-descriptor library

Each run goes through the command line. For each run file the script checks: exit code 0; the model identifier of the data file; the descriptor source (`data` or `config`) and three descriptor names; valid loadings of the reported and fittest designs; one fresh count per type (four types) that sums to the fresh count; a genome with three descriptor arrays; every fresh location's descriptors equal to its type's row (write-back); and the decoded type of every fresh location equal to the snap of its gene.

Code:

```python
"""Short runs of every CP combination on the synthetic three-descriptor library (M3.1 prototype).

Purpose: show that every valid combination with the CP genome builds and runs with a
three-dimensional fresh gene, with the descriptors taken from the data file and, separately, from
gatool's own table [fuel.<type>], and that the run files are consistent: exit code 0, the model
identifier of the data file, valid loadings, one fresh count per type (four types), a genome with
three descriptor arrays, every fresh location's descriptors written back to a library row, and the
decoded fresh design equal to the scaled-nearest type of those descriptors.
Short configuration (gatool spec Section 8.3): population 10, 3 generations, 2 cycles, SPE debut at
generation 2, seed 0.  Extra cases exercise the other fresh-gene code paths: the Gaussian mutation,
the fresh slice first (frozen fresh design and shared frozen shuffle), random debuts, both-elite
debuts and another frozen design.
Inputs: proto/data/bwr_toy_data_3desc.json, proto/data/bwr_toy_data_3desc_nodesc.json and
proto/data/fuel_3desc.toml (made by proto/make_3desc_data.py).
Run from the worktree root:  PYTHONPATH=. python3 proto/short_runs_3desc.py [--jobs 2]
Writes proto_out/short3/<case>/ and proto_out/short3_runs.txt; exit code 0 if every run passes.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np

from gatool.settings import all_combinations, fuel_table
from ssga import cpga as C
from toybwr import ToyBWR

DATA = "proto/data/bwr_toy_data_3desc.json"
NODESC = "proto/data/bwr_toy_data_3desc_nodesc.json"
TOML = "proto/data/fuel_3desc.toml"
SHORT = ["--set", "ga.pop_size=10", "--set", "ga.n_gen=3", "--set", "ga.n_cycles=2"]
EXTRA = {  # case name: (variant, extra --set items)
    "cp-gaussian": ("cp", ["cp.mutation='gaussian'"]),
    "cp+spe-fresh-first": ("cp+spe", ['spe.stages=[["fresh"],["move","fresh"],["move","fresh","dmax"]]',
                                      "spe.debuts=[1,2]"]),
    "cp+spe-fresh-first-zero": ("cp+spe", ['spe.stages=[["fresh"],["move","fresh","dmax"]]', "spe.debuts=[2]",
                                           "spe.frozen_move='zero'"]),
    "cp+spe-random-debut": ("cp+spe", ["spe.debuts=[2]", "spe.debut_mode='random'"]),
    "cp+ss+spe-both": ("cp+ss+spe", ["spe.debuts=[2]", "spe.debut_parent='both'"]),
    "cp+spe-frozen-C": ("cp+spe", ["spe.debuts=[2]", "spe.frozen_design='C'"]),
}


def cases():
    """(case name, source, variant, extra --set items) for every run."""
    cp = [n for n, valid, _ in all_combinations() if valid and "cp" in n.split("+")]
    out = []
    for src in ("data", "config"):
        out += [(f"{src}/{v}", src, v, ["spe.debuts=[2]"] if "spe" in v else []) for v in cp]
    out += [(f"data/{k}", "data", v, s) for k, (v, s) in EXTRA.items()]
    return out


def check(rec, path, src):
    """List of problems found in one run record."""
    probs = []
    m = ToyBWR(path)
    if rec["model_version"] != m.version:
        probs.append(f"model {rec['model_version']} != {m.version}")
    ft = fuel_table(rec["config"], m)
    if ft["source"] != src or len(ft["names"]) != 3 or ft["problems"]:
        probs.append(f"descriptor table {ft['source']} {ft['names']} {ft['problems']}")
    cl = C.CLayout(m, design_ud=ft["table"])
    tab = cl.design_ud
    for which in ("reported", "fittest"):
        d = rec[which]
        if not d["valid"]:
            probs.append(f"{which} invalid: {d['invalid_reasons']}")
        if len(d["n_fresh_by_type"]) != 4 or sum(d["n_fresh_by_type"].values()) != d["n_fresh"]:
            probs.append(f"{which} fresh by type {d['n_fresh_by_type']} (n_fresh {d['n_fresh']})")
        g = d["genome"]
        if "desc" not in g or len(g["desc"]) != 3 or any(len(x) != cl.n for x in g["desc"]):
            probs.append(f"{which} genome is not three-dimensional: keys {sorted(g)}")
            continue
        x = np.array(g["desc"])                                  # (3, n_pos)
        des = np.array(d["map"]["design"])
        fr = des >= 0
        if not np.array_equal(x[:, fr].T, tab[des[fr]]):
            probs.append(f"{which}: fresh descriptors not written back to library rows")
        if not np.array_equal(C.snap_design(cl, *x)[fr], des[fr]):
            probs.append(f"{which}: decoded design is not the nearest type of the gene")
    return probs


def one(case):
    """Run one case through the CLI and check it.  Returns a result dict."""
    name, src, variant, sets = case
    out = os.path.join("proto_out", "short3", name)
    shutil.rmtree(out, ignore_errors=True)
    cmd = [sys.executable, "-m", "gatool", "run"] + ([TOML] if src == "config" else []) + [
        "--variant", variant, "--seeds", "0", "--out", out, "--data", DATA if src == "data" else NODESC] + SHORT
    for s in sets:
        cmd += ["--set", s]
    t0 = time.perf_counter()
    p = subprocess.run(cmd, capture_output=True, text=True)
    r = dict(case=name, exit=p.returncode, time_s=time.perf_counter() - t0, problems=[])
    fn = os.path.join(out, "run_seed0.json")
    if p.returncode != 0 or not os.path.exists(fn):
        r["problems"].append(f"exit {p.returncode}: {p.stderr.strip()[-400:]}")
        return r
    with open(fn) as f:
        rec = json.load(f)
    r["problems"] += check(rec, DATA if src == "data" else NODESC, src)
    r.update(F_ref=rec["reported"]["F_ref"], by_type=rec["reported"]["n_fresh_by_type"], warnings=[c for c, _ in rec["warnings"]])
    return r


def main():
    """Run every case, print and write the table.  Returns 0 if every run passes."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    cs = cases()
    t0 = time.perf_counter()
    with ThreadPoolExecutor(a.jobs) as ex:
        res = list(ex.map(one, cs))
    lines = [f"Short runs on the 3-descriptor library (population 10, 3 generations, 2 cycles, SPE debut 2, seed 0): "
             f"{len(res)} runs, wall time {time.perf_counter() - t0:.0f} s",
             f"{'case':32s} exit time_s    F_ref  fresh by type (reported)       warnings  ok"]
    for r in res:
        lines.append(f"{r['case']:32s} {r['exit']:4d} {r['time_s']:6.1f} {r.get('F_ref', float('nan')):8.3f}  "
                     f"{str(r.get('by_type', '-')):30s} {','.join(r.get('warnings', [])):9s} "
                     f"{'yes' if not r['problems'] else 'NO: ' + '; '.join(r['problems'])}")
    bad = [r for r in res if r["problems"]]
    lines.append(f"passed {len(res) - len(bad)} of {len(res)}")
    text = "\n".join(lines) + "\n"
    print(text)
    os.makedirs("proto_out", exist_ok=True)
    with open(os.path.join("proto_out", "short3_runs.txt"), "w") as f:
        f.write(text)
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
```

Output:

```text
Short runs on the 3-descriptor library (population 10, 3 generations, 2 cycles, SPE debut 2, seed 0): 22 runs, wall time 8 s
case                             exit time_s    F_ref  fresh by type (reported)       warnings  ok
data/cp                             0    0.8  789.002  {'A': 1, 'B': 2, 'C': 7, 'D': 12} W1,W3,W4  yes
data/cp+spe                         0    0.7  793.098  {'A': 21, 'B': 0, 'C': 0, 'D': 0} W1,W3,W4  yes
data/cp+af                          0    0.7  787.834  {'A': 3, 'B': 0, 'C': 7, 'D': 11} W1,W3,W4  yes
data/cp+ss                          0    0.7  580.783  {'A': 5, 'B': 4, 'C': 6, 'D': 5} W1,W3,W4  yes
data/cp+af+ss                       0    0.7  754.141  {'A': 2, 'B': 2, 'C': 5, 'D': 11} W1,W3,W4  yes
data/cp+af+spe                      0    0.7  793.098  {'A': 21, 'B': 0, 'C': 0, 'D': 0} W1,W3,W4  yes
data/cp+ss+spe                      0    0.7  656.676  {'A': 20, 'B': 0, 'C': 0, 'D': 0} W1,W3,W4  yes
data/cp+af+ss+spe                   0    0.7  697.348  {'A': 23, 'B': 0, 'C': 0, 'D': 0} W1,W3,W4  yes
config/cp                           0    0.7  787.969  {'A': 2, 'B': 1, 'C': 14, 'D': 4} W1,W3,W4  yes
config/cp+spe                       0    0.7  793.098  {'A': 21, 'B': 0, 'C': 0, 'D': 0} W1,W3,W4  yes
config/cp+af                        0    0.8  794.015  {'A': 2, 'B': 2, 'C': 9, 'D': 11} W1,W3,W4  yes
config/cp+ss                        0    0.7  661.418  {'A': 2, 'B': 2, 'C': 8, 'D': 8} W1,W3,W4  yes
config/cp+af+ss                     0    0.8  763.436  {'A': 1, 'B': 1, 'C': 15, 'D': 3} W1,W3,W4  yes
config/cp+af+spe                    0    0.7  793.098  {'A': 21, 'B': 0, 'C': 0, 'D': 0} W1,W3,W4  yes
config/cp+ss+spe                    0    0.6  656.676  {'A': 20, 'B': 0, 'C': 0, 'D': 0} W1,W3,W4  yes
config/cp+af+ss+spe                 0    0.7  697.348  {'A': 23, 'B': 0, 'C': 0, 'D': 0} W1,W3,W4  yes
data/cp-gaussian                    0    0.7  788.719  {'A': 1, 'B': 1, 'C': 8, 'D': 11} W1,W3,W4  yes
data/cp+spe-fresh-first             0    0.7  788.789  {'A': 3, 'B': 4, 'C': 6, 'D': 9} W1,W3,W4  yes
data/cp+spe-fresh-first-zero        0    0.6  790.099  {'A': 4, 'B': 7, 'C': 1, 'D': 9} W1,W3,W4  yes
data/cp+spe-random-debut            0    0.7  793.098  {'A': 21, 'B': 0, 'C': 0, 'D': 0} W1,W3,W4  yes
data/cp+ss+spe-both                 0    0.7  777.742  {'A': 20, 'B': 0, 'C': 0, 'D': 0} W1,W3,W4  yes
data/cp+spe-frozen-C                0    0.7  791.434  {'A': 0, 'B': 0, 'C': 21, 'D': 0} W1,W3,W4  yes
passed 22 of 22
```

### Cell 7: tests

The repo tests, including `tests/gatool`, in the worktree at commit `29c6462` (log `proto_out/logs/pytest_all.log`). The 4 skips are tests that wait for later milestones (`tests/test_bwr_toy_adapter.py`, `tests/test_bwr_toy_data_copies.py`, `tests/test_saved_results_stamp.py`) and one wiring case that does not apply to the reference genome (`tests/gatool/test_wiring.py:135`).

Code:

```bash
PYTHONPATH=. python3 -m pytest -q -p no:cacheprovider tests
```

Output:

```text
341 passed, 4 skipped in 144.54s (0:02:24)
```

## 7. Results

**Presets (Cell 3).** All four run files are identical to the stored runs in every paired field.

| Preset | Seed | Paired fields | Identical | Re-evaluated `best` keys identical | Differences from unmodified gatool | Fittest F_ref | EFPD | Fresh A/B |
|---|---|---|---|---|---|---|---|---|
| cpga | 0 | 75 | 75 | 40 of 40 | git_commit, time_s, config.run.out only | 799.1637 | 511.38 | 11/10 |
| cpga | 1 | 75 | 75 | 40 of 40 | git_commit, time_s, config.run.out only | 799.7506 | 517.13 | 10/12 |
| specpga | 0 | 79 | 79 | 40 of 40 | git_commit, time_s, config.run.out only | 800.1082 | 824.71 | 22/0 |
| specpga | 1 | 79 | 79 | 40 of 40 | git_commit, time_s, config.run.out only | 799.9470 | 787.00 | 22/0 |

F_ref is the reference fitness (dimensionless), EFPD the cycle length in effective full-power days. The three differences from the unmodified gatool are expected: the git commit of the code, the wall time and the output folder name.

Stored fields not compared directly (no gatool counterpart): `time_s` (wall time), `rewrite_redecode_same`, `found_gen` (SPECPGA), `best_map.nodes`, the history diagnostics listed in Section 4; the `best.*` fields without counterpart are covered by the re-evaluation.

**Three-descriptor library (Cells 5 and 6).**
- The descriptor table came from the data file (`enrichment_wt_pct`, `gd2o3_wt_pct`, `n_gd_rods`), bounds (3.6, 4.2), (3.0, 6.0), (5.0, 8.0).
- Each library row snaps to itself. The test point snaps to C with three descriptors and to D with two, so the third descriptor takes part.
- The never-silent step goes A to D, B to C, C to B and D to A, the nearest other type in each case.
- 22 of 22 short runs pass every check: the 8 CP combinations with descriptors from the data file, the same 8 from `[fuel.<type>]`, and 6 runs on other code paths. Runs without SPE load all four types. With SPE and the move slice first, the fresh genes are frozen at A until the debut at generation 2, and in 3 generations no debut newcomer beat the elite, so those runs report A only (C with `frozen_design = C`). The fresh-first SPE runs load all four types.

**Tests (Cell 7).** 341 passed, 4 skipped.

**Sanity checks.**
- The unmodified gatool reproduces the stored runs in the same fields: Cell 3 without `--head` and `--reeval` on its run files gives 75 of 75 (cpga) and 79 of 79 (specpga) paired fields identical for both seeds (`proto_out/compare_stored_head.txt`, written by the driver). So the stored runs are a fair reference, and the new code changes nothing in them.
- The remade synthetic data files equal the committed ones (`git diff --exit-code proto/data`).
- Exact-arithmetic tie (check 4 in Cell 5): the C/D midpoint has squared distances 0.2847222222222223 (C) and 0.2847222222222222 (D) after rounding, so it snaps to D, the dearer type. Ties to the cheaper type hold only for exact floating-point ties (F-0009). The repo test `tests/test_cpga.py::test_snap_design_scaled_and_tie` pins the exact A/B ties of the 240 core, and it passes.

## 8. Conclusions

- The assumption holds. With the fresh gene generalized to one number per descriptor, the `cpga` and `specpga` presets give run files identical to the stored 240-core runs for seeds 0 and 1 in every compared field, and identical to the unmodified gatool's in every field except the commit, the wall time and the output folder. The reason: for (U-235, Gd rods) the new code does the same arithmetic and draws the same random numbers in the same order.
- Every CP combination builds and runs with a three-dimensional gene, with descriptors from the data file or from `[fuel.<type>]`, and the run files are consistent.
- I recommend **proceed** with M3.2 and M4.2 on this design, with two conditions:
  - The descriptor order must give (U-235, Gd rods) for the default problem, on both toybwr versions, or the presets stop being bit-identical. The prototype's data-file order (enrichment, Gd2O3, Gd rods, with null fields dropped) gives that for A and B on 2.1.0. M3.2 should confirm it on the real 2.1.0 file.
  - The technical spec should settle the descriptor name map, the treatment of a constant descriptor and the run-file genome format (F-0008), and the tie rules (F-0009).

## 9. How to reproduce

Environment: Linux, Python 3.13.18, numpy 2.5.3, scipy 1.18.1 (not used here), pytest 9.1.1; 4 cores, at most 2 worker processes used. No Jupyter.

```bash
$ cd /home/user/gatool-proto/m3.1            # worktree of branch proto/m3.1 (local, not pushed)
$ git checkout proto/m3.1                      # head 4ecda21 or later; the product code is as at 29c6462
$ nohup bash proto/rerun_all.sh > rerun.log 2>&1 &     # about 15 minutes; poll with: tail rerun.log
$ PYTHONPATH=. python3 -m pytest -q -p no:cacheprovider tests      # about 2.5 minutes
```

Expected: `RESULT: identical in every compared field` twice in `proto_out/compare_stored.txt`, `passed 22 of 22` at the end of `proto_out/short3_runs.txt`, the snap checks as in Cell 5, and `341 passed, 4 skipped`. Wall times and the git commit in the run files will differ. The script needs commit `d82af71` in the repository (for the unmodified gatool) and writes to `/tmp/m31_head`.

Cell 5 with the corrected comments (version 2, F-0031) runs on the M3.1 code from the script on branch `proto/m3.2b`; only its comments differ from `proto/snap_checks.py` on `proto/m3.1`:

```bash
$ cd /home/user/gatool-proto/m3.1 && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 /home/user/gatool-proto/m3.2b/proto/snap_checks.py
```

Note: my first preset runs were made at commit `af2268e`. The clean rerun at `29c6462` gave the same comparison results. `29c6462` changes only docstrings in the product code and adds the scripts. Commit `4ecda21` adds the head sanity comparison to the driver (its output was produced by the same command on the rerun's run files) and changes no product code.

