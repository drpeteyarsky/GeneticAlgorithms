---
id: CALC-M3.2-FUEL-SELECTION
type: calc-notebook
author_role: engineer
milestone: M3.2
version: 2
status: draft
owner: team
inputs: [PLAN-MS-001, F-0001, F-0002, F-0003, F-0008, F-0009, BN-M3.1, CALC-M3.1-ND-GENE, docs/gatool/spec.md rev 2 Sections 5.5 6 8.3, toybwr 2.1.0 at 2a4b439 and its docs, toybwr 2.0.0]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer]
---
# Calculation notebook: the fuel selection on the real toybwr 2.1.0 interface (M3.2)

Format: Markdown with fenced code blocks (Jupyter is not installed; house standard B0.2 item 4). Each "Code" block is a cell: run it from the worktree root `/home/user/gatool-proto/m3.2` with `PYTHONPATH=.` and `PYTHONDONTWRITEBYTECODE=1` (so nothing is written into the read-only toybwr checkout). Each "Output" block is what the cell wrote in my clean rerun (`proto/m32_rerun_all.sh`, Cell 9).

## 1. Header

| Field | Value |
|---|---|
| id | CALC-M3.2-FUEL-SELECTION (`build/calcs/fuel_selection_smoke.md`) |
| purpose | Test the M3.2 assumption: the fuel selection works on the real toybwr 2.1.0 interface. `ToyBWR(path, fresh_types=...)` with a Gd-only subset runs every valid combination; the regions and the CP reference state come from the default model; descriptors null for a selected type are dropped; the share of loadings at the EFPD cap is measured per selection; and the five presets give bit-identical results on 2.0.0 and 2.1.0 for seed 0. |
| supports | Milestone M3.2 (PLAN-MS-001); spec rev 2 Section 5.5 (CP genome), Section 6 (fuel types), Section 8.3 items 3 and 4 (short runs); AC-4, AC-5, UC-004; F-0001 option 2 (early look), F-0002 (cap), F-0003 option 1 (pending, used as recommended), F-0008 item 2 (descriptor order); new findings F-0018, F-0019, F-0020 |
| toybwr | **2.1.0 at commit `2a4b439ff3c9555a0ef32616fb3c300f0b7ad314`** (branch `claude/project-thread-gibxdl`, local ref, not fetched again), detached read-only worktree `/home/user/gatool-proto/toybwr-2.1.0`; 2.0.0 = the package as on main `dbd6484` (git tree `938d381`) |
| author | Engineer (dispatch D-0001) |
| version | 2 |
| change note | Version 2 (M3.2b, dispatch D-0002, F-0032): Section 7, the sentence after the cap-share table now gives the F_ref range of the 16 capped non-SPE designs (801.1767 to 801.2195, read from Cell 5) and names the S1 `cp+spe` design separately (at the cap, F_ref 357.07). Text only; no calculation changed. All numbers of this notebook are for toybwr 2a4b439 (7-step window under a selection); the cap shares on 119ea0c (11-step window under a library selection) are in `build/calcs/fuel_selection_window11.md`. Version 1: first version. Product code at branch `proto/m3.2` commit `bfa59c0`; all outputs from the clean rerun at `bfa59c0`, committed at `b90d6fa`. In `b90d6fa` I also changed the comparison script of Cell 7 so that it counts `verified` and the W1 warning as identifier fields (they compare the identifier with the 2.0.0 one) and lets the M3.1 comparison differ in the seed list; the cross-version runs were not repeated, only compared again (`--skip-runs`). `c2f3d14` adds one comment line (a `shortcut:` marker) to `gatool/settings.py`, no code. |

## 2. Purpose

Can the n-dimensional CP fresh gene of M3.1 and the reference genome run a problem whose fresh fuel is a subset of the toybwr 2.1.0 fuel library, through toybwr's own `fresh_types` argument, without changing the default problem? And how often does such a problem put the cycle length at toybwr's EFPD cap?

Terms used below:
- **Default problem:** the model built with no selection, `ToyBWR(path)`: the data file's own inventory, fresh types A and B.
- **Selection, selected model:** `ToyBWR(path, fresh_types=[...])`: fresh candidates of the selected types only; toybwr then gives no reference pattern.
- **Menu (fresh types):** the types a fresh gene may name: the selected types, or every type of the model without a selection.
- **Descriptor:** a number that describes a fresh type (wt% U-235, wt% Gd2O3, Gd rod count). The CP fresh gene holds one number per kept descriptor (M3.1).
- **Depletion window:** the exposure range the model depletes, `n_steps * dE`, here 684.7826 EFPD.
- **EFPD cap:** the longest cycle toybwr reports: the window plus two more depletion steps (toybwr's extrapolation limit, `ToyBWR._cycle_length`), here 880.4348 EFPD. A design at the cap has EFPD as a bound, not a value (F-0002).
- **Bit-identical:** equal with `==` and the same JSON type for every number as written to the run file (no tolerance).
- **Subsets:** S1 = the 20 Gd types of 4.5 to 4.9 wt% U-235 (`E45G2` to `E49G8`, UC-004's example); S2 = the 12 Gd types of 4.2 to 4.4 wt% (`E42G2` to `E44G8`).

## 3. Inputs and sources

| Name | Value | Units | Source | Why chosen |
|---|---|---|---|---|
| toybwr 2.1.0 | commit `2a4b439`, `MODEL_VERSION` 2.1.0 | — | `git worktree add --detach /home/user/gatool-proto/toybwr-2.1.0 2a4b439` | The interface to test (dispatch) |
| toybwr 2.0.0 | git tree `938d381` (equal to `dbd6484:toybwr`, main) | — | the repository's `toybwr/`, moved to `proto/tb200/toybwr` in the worktree | Reference for F-0001 option 2 |
| gatool and ssga | M3.1 prototype (`proto/m3.1`, `4ecda21`) plus the M3.2 changes (Cell 2) | — | worktree `/home/user/gatool-proto/m3.2`, branch `proto/m3.2` | M3.2 builds on M3.1 (plan) |
| Core | 240 bundles, `toybwr/data/bwr_toy_data.json` of 2.1.0 (data hash `2516412fdf24`) | — | toybwr 2.1.0 | The core of the stored results |
| Subset S1 | 20 types `E45G2` .. `E49G8` | — | UC-004 ("only the 4.5 to 4.9 wt% types with Gd") | The dispatch's Gd-only subset |
| Subset S2 | 12 types `E42G2` .. `E44G8` | — | my choice | The other end of the Gd library (less reactive), for the F-0002 comparison |
| Short configuration | population 10, 3 generations, 2 cycles, SPE debut at generation 2, seed 0 | — | spec Section 8.3 item 3 | As the spec's short runs |
| Full configuration | tool defaults: population 75, 75 generations, 8 cycles, SPE debut 25, seed 0 | — | spec Tables 3 and 10 | Reported designs as a real run gives them (F-0002 share) |
| Generation 0 sample | seeds 0 to 3, 75 loadings each, 8 cycles | — | the loop's own first draw (`gatool.loop.run_seed`) | 300 loadings per genome and problem |
| Cap test tolerance | 1e-6 | EFPD | F-0002 resolution | As the planned `efpd_at_cap` flag |
| Presets | reference, cpga, afga, ssga, specpga, defaults, seed 0, no selection | — | spec Table 11 | F-0001 option 2 one-seed check |
| Descriptor fields | `enrichment_wt_pct`, `gd2o3_wt_pct`, `n_gd_rods` | wt%, wt%, rods | toybwr 2.1.0 data file (Cell 3) | M3.1 assumed these names from the plan |

## 4. Assumptions and limitations

- **F-0003 is open (customer-owned).** I use its recommended option 1: a descriptor with one value over the fresh types is dropped; two or more fresh types with equal values in every kept descriptor are refused (E12). The one-type case of option 1 (empty fresh gene group) is not built: the prototype refuses any selection of fewer than two fresh types, for every genome (shortcut; the reference genome's gap is F-0019).
- **Regions, CP reference state and cost normalization come from the default model** `m0 = ToyBWR(path)` (dispatch). So under a selection the CP's cycle 1 is the default reference pattern, with A and B fresh bundles, depleted on `m0`; cycles 2 onward run on the selected model and load fresh fuel of the selected types only. With 2 cycles (short runs) the last cycle still holds reference-pattern bundles; with 8 cycles they are long gone. The reference genome's cycle 1 loads from the selected model's own inventory (its burned entries equal the default model's, Cell 3, check 3).
- **The menu is `m.fresh_types` under a selection, else `m.types`.** On the 240-core file of either version this is (A, B) on the default problem.
- **The SPE frozen design** defaults to the first fresh type: A on the default problem (as before), the alphabetically first selected type under a selection (`E45G2` for S1, `E42G2` for S2).
- **One seed per configuration.** The short runs test wiring, not performance. The full-length runs give one reported design per combination, so the reported-design shares are counts out of 12 (or 5), not precise rates.
- **Cross-version check:** one seed per preset, as F-0001 option 2 asks. Bit identity for one seed shows that the arithmetic and the random draws follow the same path; it is not a proof for every seed (M4.4 checks all seeds).
- The run file still names the two kept descriptors of a selection `u` and `d` (M3.1 shortcut, `ssga/cpga.py:265`, F-0008 item 4): for S1 and S2, `u` is wt% U-235 and `d` is wt% Gd2O3.
- I did not open `research/benchmarks.md` or the literature review (not in my inputs); no benchmark applies to a wiring test.

## 5. Method

1. **Checkouts.** A detached worktree of toybwr 2.1.0 at `2a4b439`, made read-only (`chmod -R a-w` on its package and docs; every Python call runs with `PYTHONDONTWRITEBYTECODE=1`); its `git status` is clean after all runs. The M3.2 worktree is branch `proto/m3.2` from `proto/m3.1`. Its `toybwr` is a link to the 2.1.0 checkout's package; the 2.0.0 package is kept at `proto/tb200/toybwr`, and `proto/with_toybwr.py` puts it first on `sys.path` to run the same gatool code on 2.0.0.
2. **Code change (Cell 2).** `run.fresh_types` (optional) is passed to `ToyBWR(path, fresh_types=...)`. `settings.build_models` returns the run's model and the default model. The reference GA `Layout` and the CP `CLayout` take `ref_model` (regions; for the CP also the cycle-1 reference state, depleted on `ref_model` and its type indexes mapped to the selected model's by name) and `fresh_types` (the menu). A fresh gene value is an index into the menu, mapped to a model type index by `fresh_idx` (reference genome) or `menu` (CP); with no selection both maps are the identity. The cost normalization takes the default model's reference pattern. `fuel_table` builds the descriptor table over the menu: data-file descriptors in the order `enrichment_wt_pct, gd2o3_wt_pct, n_gd_rods`, a field null for any menu type dropped, then F-0003 option 1.
3. **Interface checks (Cell 3):** field names and order, the default problem's table, the selected model's inventory and refusals, the tables of S1, S2 and two refused selections, the regions and reference state of a selected run, the window and cap.
4. **Generation 0 (Cell 4):** the GA's own generation 0 for seeds 0 to 3, reference genome and CP, default problem, S1 and S2; share of loadings with last-cycle EFPD at the cap (|L − cap| ≤ 1e-6 EFPD) and beyond the window (L > window + 1e-6).
5. **The 12 combinations (Cell 5):** each valid combination, seed 0, on S1 and S2, short and full; per-run checks and the fresh count per selected type of the reported design.
6. **Reported designs (Cell 6):** share at the cap over the runs of Cells 5 and 7.
7. **Cross-version (Cell 7):** each preset, seed 0, default problem, the same gatool code on 2.0.0 and on 2.1.0; run file and summary compared field by field.
8. **Tests (Cell 8):** the repo tests on both versions.

The cap: `window = n_steps * dE * efpd_per_gwdt` and `cap = window + 2 * dE * efpd_per_gwdt` (F-0002 resolution). Cell 3 checks it against toybwr's own `L_efpd` of the 560 and 764 reference patterns, which are at the cap.

## 6. Code cells

### Cell 1: checkouts and the toybwr commit

Make the read-only 2.1.0 checkout and the M3.2 worktree (once), and record which toybwr each side imports. The first block shows the commands I ran; the second is step 0 of the driver.

Code:

```bash
git -C /home/user/GeneticAlgorithms worktree add --detach /home/user/gatool-proto/toybwr-2.1.0 2a4b439
chmod -R a-w /home/user/gatool-proto/toybwr-2.1.0/toybwr /home/user/gatool-proto/toybwr-2.1.0/docs
git -C /home/user/GeneticAlgorithms worktree add -b proto/m3.2 /home/user/gatool-proto/m3.2 proto/m3.1
cd /home/user/gatool-proto/m3.2
mkdir -p proto/tb200 && git mv toybwr proto/tb200/toybwr          # 2.0.0, tree 938d381 = dbd6484:toybwr
ln -s /home/user/gatool-proto/toybwr-2.1.0/toybwr toybwr            # the worktree imports 2.1.0
```

```bash
git -C "$(readlink -f toybwr)/.." rev-parse HEAD
git -C "$(readlink -f toybwr)/.." status --porcelain
python3 -c "import toybwr; print('worktree toybwr', toybwr.__version__, toybwr.__file__)"
python3 proto/with_toybwr.py proto/tb200 toybwr --version
```

Output (`proto_out32/toybwr_210_commit.txt`; the empty `status` prints nothing):

```text
2a4b439ff3c9555a0ef32616fb3c300f0b7ad314
worktree toybwr 2.1.0 /home/user/gatool-proto/m3.2/toybwr/__init__.py
bwr-toy-2.0.0+data.4b40e548443b
```

The launcher that runs the same gatool code on toybwr 2.0.0:

```python
"""Run gatool (or any module) of this worktree with a chosen copy of the toybwr package (M3.2 prototype).

The worktree's own ``toybwr`` is a link to the read-only toybwr 2.1.0 checkout
(/home/user/gatool-proto/toybwr-2.1.0, commit 2a4b439).  This launcher puts another folder that
holds a ``toybwr`` package first on sys.path, so the same gatool code runs on toybwr 2.0.0.

Usage, from the worktree root:
    PYTHONDONTWRITEBYTECODE=1 python3 proto/with_toybwr.py proto/tb200 gatool run --preset cpga ...
Arguments: the folder holding the toybwr package, the module to run (e.g. gatool), then its own
arguments.  Raises whatever the module raises; the exit code is the module's.
Assumption: the folder holds only the toybwr package (no gatool or ssga copies that would shadow
this worktree's).
"""
import os
import runpy
import sys

if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    tb, module = os.path.abspath(sys.argv[1]), sys.argv[2]
    sys.path[:0] = [tb, root]                   # toybwr from tb first, then this worktree's gatool and ssga
    sys.argv = [module] + sys.argv[3:]
    runpy.run_module(module, run_name="__main__", alter_sys=True)
```

### Cell 2: the code change

This is the whole product-code change of M3.2, as a diff against the M3.1 head `4ecda21` (`git diff 4ecda21 c2f3d14 -- ssga gatool`). In `ssga/reference_ga.py`, `Layout` takes the regions from `ref_model` and the fresh-type gene range from `fresh_types`; `decode_cycle` maps a gene value to a type through `fresh_idx`. In `ssga/cpga.py`, `CLayout` builds the descriptor rows over the menu, depletes the reference state on `ref_model` and maps its types by name; the snap's cost tie order and the evaluator use `menu`. `ssga/specpga.py` looks the frozen design up in the menu. In `gatool`, `settings.py` adds `run.fresh_types`, `build_models`, `fresh_menu`, the model building in `validate`, and F-0003 option 1 in `fuel_table`; `genomes.py`, `loop.py`, `runner.py` and `fom.py` pass the default model on.

Code:

```bash
git diff 4ecda21 c2f3d14 -- ssga gatool
```

Output:

```diff
diff --git a/gatool/fom.py b/gatool/fom.py
index 678a0d8..e666bd1 100644
--- a/gatool/fom.py
+++ b/gatool/fom.py
@@ -85,7 +85,9 @@ def _sum(terms):
 
 
 def make_fitness(fom, model):
-    """Build the fitness callable for one model and one resolved [fom] section (see module docstring)."""
+    """Build the fitness callable for one model and one resolved [fom] section (see module docstring).
+    model: the default problem's model (its reference pattern gives the cost normalization; with a
+    fresh-type selection the run's own model has none, so the caller passes the default model)."""
     cost_ref, target = norms(model)
     ref_table = DEFAULTS["fom"]
 
diff --git a/gatool/genomes.py b/gatool/genomes.py
index cfeef67..cd986e3 100644
--- a/gatool/genomes.py
+++ b/gatool/genomes.py
@@ -18,7 +18,7 @@ from ssga import cpga as C
 from ssga import reference_ga as R
 from ssga import specpga as S
 
-from .settings import fuel_table
+from .settings import fresh_menu, fuel_table
 
 ALL_GROUPS = ("move", "fresh", "dmax")
 
@@ -28,10 +28,13 @@ class RefGenome:
 
     name = "ref"
 
-    def __init__(self, model, cfg, fitness):
-        """Build the layout (heuristic switches from cfg) and the cached evaluator with ``fitness``."""
+    def __init__(self, model, cfg, fitness, ref_model=None):
+        """Build the layout (heuristic switches from cfg) and the cached evaluator with ``fitness``.
+        ref_model: the default problem's model (regions), default model; the fresh-type genes name the
+        run's fresh types (settings.fresh_menu)."""
         h = cfg["heuristics"]
-        self.lay = R.Layout(model, bool(h["checkerboard"]), bool(h["twice_burned_periphery"]))
+        self.lay = R.Layout(model, bool(h["checkerboard"]), bool(h["twice_burned_periphery"]), ref_model=ref_model,
+                            fresh_types=fresh_menu(cfg, model))
         self.n_cycles = cfg["ga"]["n_cycles"]
         self.relax = bool(cfg["ref"]["relax"])
         self.fitness = fitness
@@ -101,13 +104,15 @@ class CPGenome:
 
     name = "cp"
 
-    def __init__(self, model, cfg, fitness, spe=None):
+    def __init__(self, model, cfg, fitness, spe=None, ref_model=None):
         """Build the CP layout (heuristics, descriptors and operator settings from cfg) and the cached
-        evaluator.  spe: the resolved [spe] section when the schedule is SPE, else None."""
+        evaluator.  spe: the resolved [spe] section when the schedule is SPE, else None.  ref_model:
+        the default problem's model (regions and the cycle-1 reference state), default model."""
         h, cp = cfg["heuristics"], cfg["cp"]
         self.fuel = fuel_table(cfg, model)      # validated (E12) before the run
         self.cl = C.CLayout(model, bool(h["checkerboard"]), bool(h["twice_burned_periphery"]),
-                            bool(h["no_adjacent_once"]), design_ud=self.fuel["table"],
+                            bool(h["no_adjacent_once"]), design_ud=self.fuel["table"], ref_model=ref_model,
+                            fresh_types=fresh_menu(cfg, model),
                             **{k: cp[k] for k in ("sig_dr", "sig_dth", "sig_fresh", "sig_dmax", "mut_draws",
                                                   "mut_parts", "dr_init")})
         self.n_cycles = cfg["ga"]["n_cycles"]
@@ -125,7 +130,7 @@ class CPGenome:
 
     def _frozen_design(self):
         """Descriptor values (n_desc,) of the frozen fresh design."""
-        return self.cl.design_ud[self.cl.m.types.index(self.spe["frozen_design"])]
+        return self.cl.design_ud[self.cl.fresh_types.index(self.spe["frozen_design"])]
 
     def init_population(self, rng, pop_size, open_):
         """First generation.  Without SPE, the CPGA's random genomes (cpga.run's draws).  With SPE, the
diff --git a/gatool/loop.py b/gatool/loop.py
index 1264d92..eba038f 100644
--- a/gatool/loop.py
+++ b/gatool/loop.py
@@ -36,17 +36,21 @@ def ss_pick(rng, P, w, A, elite, ss):
     return a, b, False
 
 
-def run_seed(cfg, model, seed, verbose=False):
+def run_seed(cfg, model, seed, verbose=False, ref_model=None):
     """Run one seed.  Returns a dict: reported (genome, result), fittest (genome, result), hof list,
-    history, n_eval, time_s, the genome component (for reports) and the stage schedule."""
+    history, n_eval, time_s, the genome component (for reports) and the stage schedule.
+    ref_model: the default problem's model when model has a fresh-type selection
+    (settings.build_models); None means model itself (the regions, the CP reference state and the
+    cost normalization come from it)."""
     t0 = time.perf_counter()
     tokens = parse_variant(cfg["run"]["variant"])      # validate() names the run by the fom table
     cp, ss, spe = "cp" in tokens, "ss" in tokens, "spe" in tokens
     ga = cfg["ga"]
     P, n_gen, pc, pm, n_elite, n_hof = ga["pop_size"], ga["n_gen"], ga["p_cross"], ga["p_mut"], ga["n_elite"], ga["n_hof"]
     f_floor = cfg["fom"]["f_floor"]
-    fitness = make_fitness(cfg["fom"], model)
-    gen_c = CPGenome(model, cfg, fitness, cfg["spe"] if spe else None) if cp else RefGenome(model, cfg, fitness)
+    fitness = make_fitness(cfg["fom"], model if ref_model is None else ref_model)
+    gen_c = (CPGenome(model, cfg, fitness, cfg["spe"] if spe else None, ref_model) if cp
+             else RefGenome(model, cfg, fitness, ref_model))
     if spe:
         stages = [tuple(s) for s in cfg["spe"]["stages"]]
         debuts = list(cfg["spe"]["debuts"])
diff --git a/gatool/runner.py b/gatool/runner.py
index f41c3b5..5346cc3 100644
--- a/gatool/runner.py
+++ b/gatool/runner.py
@@ -13,8 +13,8 @@ import time
 import numpy as np
 
 from . import __version__
-from .settings import (FIGURES, RELEASED_240_ID, VERIFIED_240, ConfigError, config_hash, data_path, default_out,
-                     resolve, validate)
+from .settings import (FIGURES, RELEASED_240_ID, VERIFIED_240, ConfigError, build_models, config_hash, data_path,
+                       default_out, resolve, validate)
 
 PBPR_LIMIT = 1.0          # shortcut: the PBPR limit is fixed at 1.0 (as in the spec); read it from the data file if a later model changes it
 SCALARS = ("F", "F_ref", "appeal", "pbpr", "sdm", "L_efpd", "cost", "n_fresh", "n_once", "n_twice", "f_k", "f_pbpr",
@@ -90,11 +90,10 @@ def _text(rec):
 def _one(args):
     """Run one seed in this process and write its run files.  Returns the summary row."""
     cfg, seed, warns, meta, verbose = args
-    from toybwr import ToyBWR
     from .loop import run_seed
-    model = ToyBWR(data_path(cfg))
+    model, ref_model = build_models(cfg)
     ss = "ss" in out_tokens(cfg)
-    out = run_seed(cfg, model, seed, verbose=verbose)
+    out = run_seed(cfg, model, seed, verbose=verbose, ref_model=None if ref_model is model else ref_model)
     comp = out["component"]
     rec = dict(meta, seed=seed, time_s=out["time_s"], n_eval=out["n_eval"], warnings=warns,
                reported=_design(model, comp, *out["reported"], ss), fittest=_design(model, comp, *out["fittest"], ss),
diff --git a/gatool/settings.py b/gatool/settings.py
index 15bef8f..faff638 100644
--- a/gatool/settings.py
+++ b/gatool/settings.py
@@ -294,6 +294,20 @@ def data_path(cfg):
     return core_data_path(int(cfg["run"]["core"]))
 
 
+def build_models(cfg):
+    """The toy models of a validated run: (model, ref_model).
+
+    model is ToyBWR(data file, fresh_types=run.fresh_types) when run.fresh_types is set (toybwr
+    2.1.0), else ToyBWR(data file); ref_model is the default problem's model ToyBWR(data file), which
+    gives the regions, the CP reference state and the cost normalization (it is model itself without
+    a selection, so the default problem builds one model as before).  Raises what ToyBWR raises."""
+    from toybwr import ToyBWR
+    path = data_path(cfg)
+    ref_model = ToyBWR(path)
+    sel = cfg["run"].get("fresh_types")
+    return (ref_model if sel is None else ToyBWR(path, fresh_types=sel)), ref_model
+
+
 def default_out(cfg):
     """Default output folder runs/<variant>-<core>-<date>."""
     core = cfg["run"]["core"] if not cfg["run"].get("data") else os.path.splitext(os.path.basename(cfg["run"]["data"]))[0]
@@ -340,7 +354,9 @@ def validate(cfg, info, model=None):
             if len(path) != 3 or path[2] not in DEFAULTS["fom"][path[1]]:
                 errors.append(("E6", f"unknown parameter {'.'.join(path)}"))
             continue
-        if len(path) != 2 or path[1] not in DEFAULTS[sec]:
+        # shortcut: run.fresh_types is an optional key outside DEFAULTS (so the default configuration and its
+        # hash are unchanged) and its value is checked by toybwr (E-L18, reported as E12); M4.2 places it per the spec
+        if len(path) != 2 or (path[1] not in DEFAULTS[sec] and path[:2] != ("run", "fresh_types")):
             errors.append(("E6", f"unknown parameter {'.'.join(path)}"))
             continue
         if sec == "ref" and cp:
@@ -462,32 +478,47 @@ def validate(cfg, info, model=None):
                     break
 
     # E8, E12 and the model
+    ref_model = model                # a model passed in is taken as the default problem's (no selection)
     if model is None:
         path = None
         try:
             from toybwr import ToyBWR
             path = data_path(cfg)
-            model = ToyBWR(path)
+            ref_model = model = ToyBWR(path)
         except Exception as e:      # shortcut: any data-file load failure is reported as E8, with toybwr's message
             if path is not None:
                 errors.append(("E8", f"data file {path} cannot be loaded: {type(e).__name__}: {e}"))
             model = None
+        sel = cfg["run"].get("fresh_types")
+        if model is not None and sel is not None:
+            try:
+                model = ToyBWR(path, fresh_types=sel)
+            except Exception as e:  # toybwr's E-L18 message; a TypeError on toybwr 2.0.0 (no fresh_types)
+                errors.append(("E12", f"run.fresh_types = {sel!r} not accepted by toybwr {ref_model.version}: "
+                                      f"{type(e).__name__}: {e}"))
+                model = None
     if model is not None:
         from ssga import reference_ga as R
         h = cfg["heuristics"]
-        if model.reference_pattern is None:
+        menu = fresh_menu(cfg, model)
+        if ref_model.reference_pattern is None:
             errors.append(("E8", "the data file has no reference pattern (the regions are taken from it)"))
         else:
             try:
-                R.Layout(model, bool(h["checkerboard"]), bool(h["twice_burned_periphery"]))
+                R.Layout(model, bool(h["checkerboard"]), bool(h["twice_burned_periphery"]), ref_model=ref_model,
+                         fresh_types=menu)
             except ValueError as e:
                 errors.append(("E8", f"data file: {e}"))
         if ("spe", "frozen_design") not in user:
-            cfg["spe"]["frozen_design"] = model.types[0]     # the first fuel type in the data file
-        if spe and cfg["spe"]["frozen_design"] not in model.types:
-            errors.append(("E12", f"spe.frozen_design = {cfg['spe']['frozen_design']!r} is not in the fuel library "
-                                  f"{model.types}"))
-        if cp:
+            cfg["spe"]["frozen_design"] = menu[0]     # the first fresh type (the data file's first type by default)
+        if spe and cfg["spe"]["frozen_design"] not in menu:
+            errors.append(("E12", f"spe.frozen_design = {cfg['spe']['frozen_design']!r} is not one of the fresh "
+                                  f"types {menu}"))
+        if len(menu) < 2:
+            # shortcut: one fresh type is refused for every genome (F-0003 option 1 would allow it with an empty
+            # fresh gene group); M4.2 builds the one-type case once F-0003 is settled
+            errors.append(("E12", f"run.fresh_types selects one fresh type {menu}; the prototype needs at least two"))
+        if cp and len(menu) >= 2:
             errors += [("E12", p) for p in fuel_table(cfg, model)["problems"]]
         # W1
         name = variant_name(tokens)
@@ -518,21 +549,34 @@ def validate(cfg, info, model=None):
 _MISSING = object()
 
 
+def fresh_menu(cfg, model):
+    """The fuel types the fresh genes may name, in their gene order: the model's fresh types when
+    run.fresh_types is set (toybwr 2.1.0 selection, sorted by toybwr), else every type of the model
+    (as before; on the 240-core file of either toybwr version this is A, B).
+    cfg: resolved configuration; model: the ToyBWR of the run.  Returns a list of type names."""
+    return list(model.fresh_types) if cfg["run"].get("fresh_types") is not None else list(model.types)
+
+
 def fuel_table(cfg, model):
-    """The fuel-type descriptor table of a run (spec Section 6, Tables 12 and 13).
+    """The fuel-type descriptor table of a run (spec Section 6, Tables 12 and 13; F-0003 option 1).
 
+    The table covers the fresh types of the run (``fresh_menu``), not the burned-only types.
     Source: the data file when its fuel types carry numeric descriptors (the DATA_DESCRIPTORS fields,
-    in that order; a field missing or null for any type of the library is dropped), else the tool's
-    own table [fuel.<type>] (the descriptors of the library's first type, in their key order; every
-    other type must have the same names).  Where both exist, a [fuel.<type>] value of a descriptor of
-    the same name must equal the data file's.
+    in that order; a field missing or null for any fresh type is dropped), else the tool's own table
+    [fuel.<type>] (the descriptors of the first fresh type, in their key order; every other fresh type
+    must have the same names).  Where both exist, a [fuel.<type>] value of a descriptor of the same
+    name must equal the data file's.  Then (F-0003 option 1, recommended, pending the customer) a
+    descriptor with one value over the fresh types is dropped, and two or more fresh types with the
+    same values in every kept descriptor are refused.
     cfg: resolved configuration; model: the ToyBWR of the run.
-    Returns a dict: source ('data' or 'config'), names (tuple of descriptor names, in gene order),
-    table (dict type -> tuple of floats, every type of model.types), problems (list of E12 texts;
-    table is incomplete when problems is not empty).  Raises nothing."""
-    types, ft, fuel = list(model.types), model.data["fuel_types"], cfg["fuel"]
+    Returns a dict: source ('data' or 'config'), names (tuple of kept descriptor names, in gene
+    order), table (dict fresh type -> tuple of floats), dropped_null (data-file names dropped because
+    null or missing for a fresh type), dropped_flat (names dropped because they have one value),
+    problems (list of E12 texts; table is incomplete when problems is not empty).  Raises nothing."""
+    types, ft, fuel = fresh_menu(cfg, model), model.data["fuel_types"], cfg["fuel"]
     problems = []
     names = tuple(f for f in DATA_DESCRIPTORS if all(_typed(ft[t].get(f), float) for t in types))
+    dropped_null = [f for f in DATA_DESCRIPTORS if f not in names and any(f in ft[t] for t in types)] if names else []
     if names:
         source = "data"
         table = {t: tuple(float(ft[t][f]) for f in names) for t in types}
@@ -557,12 +601,25 @@ def fuel_table(cfg, model):
                                 f"(as fuel type {types[0]!r})")
             else:
                 table[t] = tuple(float(d[k]) for k in names)
+    dropped_flat = []
     if not problems:
-        flat = [n for j, n in enumerate(names) if len({table[t][j] for t in types}) < 2]
-        if flat:
-            problems.append(f"the fuel descriptors {flat} do not span a range over the library {types} (each "
-                            "descriptor needs at least two values)")
-    return dict(source=source, names=names, table=table, problems=problems)
+        # F-0003 option 1: a descriptor with one value over the fresh types carries no information and
+        # would divide the scaled distance by a zero range, so it is dropped
+        keep = [j for j in range(len(names)) if len({table[t][j] for t in types}) > 1]
+        dropped_flat = [n for j, n in enumerate(names) if j not in keep]
+        names = tuple(names[j] for j in keep)
+        table = {t: tuple(table[t][j] for j in keep) for t in types}
+        same = {}
+        for t in types:
+            same.setdefault(table[t], []).append(t)
+        for row, ts in same.items():
+            if len(ts) > 1:
+                problems.append(f"the fresh types {ts} have the same values {dict(zip(names, row))} in every kept "
+                                f"descriptor {list(names)} (dropped: {dropped_null + dropped_flat}), so the fresh gene "
+                                "cannot tell them apart; select only one of them, or give the missing values in "
+                                "[fuel.<type>]")
+    return dict(source=source, names=names, table=table, dropped_null=dropped_null, dropped_flat=dropped_flat,
+                problems=problems)
 
 
 def _get(d, path, default):
diff --git a/ssga/cpga.py b/ssga/cpga.py
index d6efe31..e384998 100644
--- a/ssga/cpga.py
+++ b/ssga/cpga.py
@@ -79,15 +79,16 @@ class CLayout:
     location centres in pitches / degrees; adj (n_pos, n_pos) face neighbours in the quarter core;
     interior (n_pos,) True inside the twice-burned periphery (not Region 2); region0 (n_pos,);
     ref_type, ref_E0, ref_E_eoc, ref_kinf, ref_age (n_pos,) the reference state; order (n_pos,)
-    snap order; ref_res (dict) the reference cycle's scalar results; design_ud (n_types, n_desc)
-    descriptor table; bounds (list of n_desc (min, max) pairs) the fresh-gene bounds, the minimum and
+    snap order; ref_res (dict) the reference cycle's scalar results; fresh_types (list of the type names the
+    fresh gene may name) and menu (n_fresh_types,) their indexes into m.types; design_ud
+    (n_fresh_types, n_desc) descriptor table, one row per fresh type; bounds (list of n_desc (min, max) pairs) the fresh-gene bounds, the minimum and
     maximum of each descriptor over the library (u_b, d_b: the first two, for older callers); adj_zone (n_pos,)
     where the no-adjacent-once-burned rule applies; sig_dr, sig_dth, sig_fresh, sig_dmax, mut_draws,
     mut_parts, dr_init the operator settings (the module constants unless given).
     """
 
     def __init__(self, m, checkerboard=True, twice_burned_periphery=True, no_adjacent_once=True,
-                 design_ud=None, **settings):
+                 design_ud=None, ref_model=None, fresh_types=None, **settings):
         """Build the layout for ToyBWR ``m`` and deplete its reference pattern once.
 
         Optional (gatool), each default giving the module's behaviour: checkerboard,
@@ -96,12 +97,21 @@ class CLayout:
         type -> sequence of descriptor values, the same number n_desc >= 1 for every type; default
         DESIGN_UD, (wt% U-235, Gd rods)); settings: any of sig_dr, sig_dth, sig_fresh, sig_dmax,
         mut_draws, mut_parts, dr_init (default the module constants).
+        ref_model (default m): the model whose reference pattern gives the regions and the cycle-1
+        reference state (depleted on ref_model; its type indexes are mapped to m's by name).  gatool
+        passes the default model when m was built with a fresh-type selection (toybwr 2.1.0), which
+        has no reference pattern and refuses the reference pattern's fresh A and B as fresh fuel.
+        fresh_types (default every type of m): the fuel types the fresh gene snaps to, in this order;
+        design_ud needs a row for each of them only.  A design index (snap result, ``design``) is an
+        index into fresh_types; ``menu`` maps it to a type index of m.
 
         Raises ValueError if the descriptor rows differ in length, if a descriptor does not span a
         range over the library (its scaled distance would divide by zero), or if the module's own
         table disagrees with a type's label; TypeError for an unknown setting."""
         self.m = m
-        self.lay = R.Layout(m, checkerboard, twice_burned_periphery)
+        self.lay = R.Layout(m, checkerboard, twice_burned_periphery, ref_model=ref_model, fresh_types=fresh_types)
+        self.fresh_types = self.lay.fresh_types
+        self.menu = self.lay.fresh_idx                     # design index -> type index of m
         n = m.n_pos
         ii, jj = m.nodes[:, 0], m.nodes[:, 1]
         self.x, self.y = ii + 0.5, jj + 0.5
@@ -113,7 +123,7 @@ class CLayout:
         self.region2 = self.lay.region == 2
         self.adj_zone = self.interior if no_adjacent_once else np.zeros(n, bool)
         table = DESIGN_UD if design_ud is None else design_ud
-        rows = [tuple(table[t]) for t in m.types]
+        rows = [tuple(table[t]) for t in self.fresh_types]
         if len({len(r) for r in rows}) != 1 or not rows[0]:
             raise ValueError("every fuel type needs the same number (>= 1) of descriptors")
         self.design_ud = np.array(rows, float)
@@ -129,19 +139,22 @@ class CLayout:
             setattr(self, k, settings.get(k, v))
         # the label check knows only the module's own (wt% U-235, Gd rods) table; a table passed in
         # may hold other descriptors, so its caller checks it
-        for t, (u, d) in zip(m.types, self.design_ud if design_ud is None else ()):
+        for t, (u, d) in zip(self.fresh_types, self.design_ud if design_ud is None else ()):
             lab = m.data["fuel_types"][t].get("label", "")
             if lab and not (f"{u:.1f} wt%" in lab and f"{int(d)} Gd" in lab):
                 raise ValueError(f"design {t} label {lab!r} does not match ({u}, {d})")
-        ref = m.reference_pattern
-        self.ref_type = m.cand_type[ref].copy()
-        self.ref_E0 = m.cand_E0[ref].astype(float)
-        fr = m.cand_batch[ref] == "fresh"
-        r = m.evaluate_loading(self.ref_type[None], self.ref_E0[None], fresh=fr[None])
+        rm = m if ref_model is None else ref_model
+        ref = rm.reference_pattern
+        rm_type = rm.cand_type[ref]                         # type indexes of rm
+        self.ref_E0 = rm.cand_E0[ref].astype(float)
+        fr = rm.cand_batch[ref] == "fresh"
+        r = rm.evaluate_loading(rm_type[None], self.ref_E0[None], fresh=fr[None])
         self.ref_E_eoc = r["E_target"][0].copy()
-        self.ref_kinf = m.kinf_hot(self.ref_type, self.ref_E_eoc)
+        self.ref_kinf = rm.kinf_hot(rm_type, self.ref_E_eoc)
+        # the reference bundles in m's type indexes (the identity when rm is m)
+        self.ref_type = np.array([m.types.index(t) for t in rm.types])[rm_type] if rm is not m else rm_type.copy()
         code = {"fresh": 1, "once": 2, "twice": 3}
-        self.ref_age = np.array([code[b] for b in m.cand_batch[ref]])
+        self.ref_age = np.array([code[b] for b in rm.cand_batch[ref]])
         self.order = np.argsort(-self.ref_kinf, kind="stable")
         self.ref_res = dict(L_efpd=float(r["L_efpd"][0]), pbpr=float(r["pbpr"][0]), sdm=float(r["sdm"][0]),
                             n_fresh=int(fr.sum()))
@@ -198,7 +211,7 @@ def snap_design(cl, *x):
         # summed term by term in descriptor order: for (u, d) this is the 2-D formula, bit for bit
         sx = (np.asarray(x[j], float) - lo) / (hi - lo)
         dist = dist + (sx[..., None] - s_des[:, j]) ** 2
-    cost = cl.m.tp["cost_Musd"]
+    cost = cl.m.tp["cost_Musd"][cl.menu]                 # the fresh types' costs, in design order
     pref = np.lexsort((np.arange(len(cost)), cost))       # tie order: cheaper first
     return pref[np.argmin(dist[..., pref], axis=-1)]
 
@@ -603,7 +616,7 @@ def evaluate_population(cl, genomes, n_cycles=N_CYCLES, keep_loadings=False, fit
         raise ValueError("the CPGA needs n_cycles >= 2 (cycle 1 is the reference pattern)")
     decs = [g.dec for g in genomes]
     pred = np.array([d["pred"] for d in decs])
-    tdes = np.array([d["tdesign"] for d in decs])
+    tdes = cl.menu[np.array([d["tdesign"] for d in decs])]      # design index -> type index of m
     T = np.repeat(cl.ref_type[None], P, 0)
     E = np.repeat(cl.ref_E_eoc[None], P, 0)
     N = np.repeat(cl.ref_age[None], P, 0)
diff --git a/ssga/reference_ga.py b/ssga/reference_ga.py
index bbed7e1..87e1220 100644
--- a/ssga/reference_ga.py
+++ b/ssga/reference_ga.py
@@ -70,23 +70,33 @@ class Layout:
     Attributes: region (n_pos,) region number 0-3; fixed (n_pos,) batch of Regions 0-2 (-1 in
     Region 3); r3 (n_r3,) Region 3 positions in scan order; Lf, L1, L2 padded lengths of the
     fresh-type genes and the once- and twice-burned permutations; once0 / twice0 the cycle-1
-    supplies (dicts of type, E, id arrays ordered by candidate number); cells (n_pos,) control cell.
+    supplies (dicts of type, E, id arrays ordered by candidate number); cells (n_pos,) control cell;
+    fresh_types (list of type names a fresh gene may name), fresh_idx (their indexes into m.types) and
+    n_types (their number, the range of a fresh-type gene).
     """
 
-    def __init__(self, m, checkerboard=True, twice_burned_periphery=True):
+    def __init__(self, m, checkerboard=True, twice_burned_periphery=True, ref_model=None, fresh_types=None):
         """Build the layout for ToyBWR ``m`` from its reference pattern and node grid.
 
         checkerboard / twice_burned_periphery (optional, default True, the module's behaviour): with
         False, the central 4 x 4 block (Regions 0 and 1) or the twice-burned periphery (Region 2) joins
-        Region 3 (gatool heuristic switches)."""
+        Region 3 (gatool heuristic switches).
+        ref_model (optional, default m): the model whose reference pattern gives the regions.  gatool
+        passes the default model here when ``m`` was built with a fresh-type selection (toybwr 2.1.0),
+        which has no reference pattern of its own.
+        fresh_types (optional, default every type of m): the fuel types a fresh gene may name, in this
+        order; the fresh-type gene value i means type fresh_types[i].
+        Raises ValueError if ref_model has no reference pattern, the target lies outside the depletion
+        states, a region rule fails, or a fresh type is not a type of m."""
         self.m = m
         n = m.n_pos
-        if m.reference_pattern is None:
+        rm = m if ref_model is None else ref_model
+        if rm.reference_pattern is None:
             raise ValueError("the data file has no reference_pattern; the regions are taken from it")
         if not (0 < m.target_E <= m.n_steps * m.dE):
             raise ValueError(f"the target exposure {m.target_E:.2f} GWd/t must lie within the depletion states "
                              f"(0, {m.n_steps * m.dE:.2f}] GWd/t")
-        ref_batch = m.cand_batch[m.reference_pattern]
+        ref_batch = rm.cand_batch[rm.reference_pattern]
         region = np.full(n, 3)
         if twice_burned_periphery:
             region[ref_batch == "twice"] = 2
@@ -114,7 +124,12 @@ class Layout:
         self.L = {0: self.Lf, 1: self.L1, 2: self.L2}
         self.cap1, self.cap2 = len(once_ids), len(twice_ids)     # cycle-1 supplies (fixed_batch_map rule 3)
         self.cells = m.cell
-        self.n_types = len(m.types)
+        self.fresh_types = list(m.types if fresh_types is None else fresh_types)
+        unknown = [t for t in self.fresh_types if t not in m.types]
+        if unknown or not self.fresh_types:
+            raise ValueError(f"fresh types {self.fresh_types} must be a non-empty list of types of the model {m.types}")
+        self.fresh_idx = np.array([m.types.index(t) for t in self.fresh_types])   # gene value -> type index
+        self.n_types = len(self.fresh_types)          # fresh-type gene values 0 .. n_types - 1
 
 
 class Genome:
@@ -283,7 +298,7 @@ def decode_cycle(lay, g, once, twice, b=None):
     ids = np.full(n, -1)
     lab = np.full(n, -1)
     fpos = np.flatnonzero(b == 0)
-    typ[fpos] = g.ftype[:len(fpos)]
+    typ[fpos] = lay.fresh_idx[g.ftype[:len(fpos)]]     # the identity without a fresh-type selection
     for c, perm, sup in ((1, g.perm1, once), (2, g.perm2, twice)):
         pos = np.flatnonzero(b == c)
         if len(pos) > len(sup["id"]):
@@ -395,7 +410,7 @@ def evaluate_population(lay, genomes, n_cycles=N_CYCLES, keep_loadings=False, re
                  cost=float(r["cost"][i]), n_fresh=int((b == 0).sum()), n_once=int((b == 1).sum()),
                  n_twice=int((b == 2).sum()), n_A=int(((b == 0) & (loads[i]["type"] == 0)).sum()),
                  n_B=int(((b == 0) & (loads[i]["type"] == 1)).sum()),
-                 n_fresh_by_type=np.bincount(loads[i]["type"][b == 0], minlength=lay.n_types).tolist(),
+                 n_fresh_by_type=np.bincount(loads[i]["type"][b == 0], minlength=len(m.types)).tolist(),
                  n_repair=int(maps[i][1]), relax=bool(relax),
                  resid_max=float(np.abs(boc[i] - boc_prev[i]).max()) if boc_prev is not None else float("nan"),
                  resid_mean=float(np.abs(boc[i] - boc_prev[i]).mean()) if boc_prev is not None else float("nan"),
diff --git a/ssga/specpga.py b/ssga/specpga.py
index 168eb9d..0c7048c 100644
--- a/ssga/specpga.py
+++ b/ssga/specpga.py
@@ -57,9 +57,9 @@ def check_schedule(stages, debuts, n_gen):
 def default_genome(cl, rng, design=DEFAULT_DESIGN, dmax=C.DMAX_FROZEN):
     """Initial slice genome: (dr, dth) drawn as in the CPGA; every fresh descriptor at the default
     design's value at every location; D_max at its frozen value.  Not yet decoded.  Raises ValueError
-    if ``design`` is not a type of cl's library."""
+    if ``design`` is not one of cl's fresh types."""
     n = cl.n
-    vals = cl.design_ud[cl.m.types.index(design)]
+    vals = cl.design_ud[cl.fresh_types.index(design)]
     return C.Genome(rng.uniform(-cl.dr_init, cl.dr_init, n), rng.uniform(*C.DTH_B, n), *[np.full(n, v) for v in vals],
                     dmax)
 
@@ -150,8 +150,8 @@ def run(seed=0, pop_size=C.POP_SIZE, n_gen=C.N_GEN, p_cross=C.P_CROSS, p_mut=C.P
     t0 = time.perf_counter()
     if cl is None:
         cl = C.CLayout(model if model is not None else ToyBWR())
-    if design not in cl.m.types:
-        raise ValueError(f"design must be one of {tuple(cl.m.types)}")
+    if design not in cl.fresh_types:
+        raise ValueError(f"design must be one of {tuple(cl.fresh_types)}")
     rng = np.random.default_rng(seed)
     ev = C.Evaluator(cl, n_cycles)
     stage_of = np.searchsorted(np.asarray(debuts), np.arange(n_gen + 1), side="right")
```

### Cell 3: the 2.1.0 interface and the descriptor rules

What the script checks is in its docstring. Key points: the descriptor fields, their file order and their nulls; that the default problem's descriptor table is (U-235, Gd rods) for A and B and equals the tool's own `[fuel]` table (so the CP gene of the presets does not change, F-0008 item 2); what a selection changes in the model; F-0003 option 1 on S1, S2, a selection with indistinguishable types and a one-type selection; that the regions and the CP reference state of a selected run equal the default problem's; and the window and cap.

Code (`proto/m32_interface.py`):

```python
"""Checks of the toybwr 2.1.0 fuel-selection interface and of the M3.2 descriptor rules (M3.2 prototype).

Purpose: confirm on the real toybwr 2.1.0 package (the worktree's toybwr link, commit 2a4b439) the
facts the fuel selection is built on, and print every value the notebook quotes:
  1. the descriptor field names and their order in the data file, and which are null;
  2. the default problem: types, fresh types, reference pattern, identifier; the descriptor table
     that gatool.settings.fuel_table builds for it is (U-235, Gd rods) for A and B and equals the
     tool's own [fuel] table (spec Table 13), so the CP fresh gene is unchanged;
  3. a selection: types, inventory, reference pattern None, identifier, burned entries identical to
     the default model's;
  4. fuel_table under three selections (the Gd-only subset S1, the second subset S2, and a selection
     with indistinguishable types) and a one-type selection (F-0003 option 1 and the prototype's
     two-type minimum);
  5. the regions and the CP reference state of a selected run equal those of the default problem;
  6. the depletion window and the EFPD cap from the model (F-0002 resolution), checked against
     toybwr's own L_efpd of the 560 and 764 reference patterns.
Run from the worktree root:  PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 proto/m32_interface.py
Prints the results; exit code 0 if every check holds, else 1.  Raises nothing else.
"""
import json
import sys

import numpy as np

from gatool.settings import DATA_DESCRIPTORS, DEFAULTS, fresh_menu, fuel_table, resolve, validate
from ssga import cpga as C
from toybwr import ToyBWR
from toybwr.model import core_data_path

S1 = [f"E4{e}G{g}" for e in range(5, 10) for g in (2, 4, 6, 8)]     # Gd-only, 4.5 to 4.9 wt% (20 types)
S2 = [f"E4{e}G{g}" for e in range(2, 5) for g in (2, 4, 6, 8)]      # Gd-only, 4.2 to 4.4 wt% (12 types)
SAME = ["A", "E42G2", "E42G4"]                                       # F-0003 case 3
FAILS = []


def ok(cond, text):
    """Print a check line and remember a failure."""
    print(("PASS " if cond else "FAIL ") + text)
    if not cond:
        FAILS.append(text)


def cfg_for(sel, variant="cp"):
    """Resolved configuration of the variant on the 240 core with run.fresh_types = sel (None: none)."""
    user = {"run": {"variant": variant}}
    if sel is not None:
        user["run"]["fresh_types"] = sel
    return resolve(user)


def main():
    """Run the checks.  Returns the exit code."""
    path = core_data_path(240)
    d = json.load(open(path))
    ft = d["fuel_types"]
    print("== 1. data file", path)
    keys = list(ft["A"])
    print("fuel-type keys of A, in file order:", keys)
    desc_in_file = [k for k in keys if k in DATA_DESCRIPTORS]
    ok(tuple(desc_in_file) == DATA_DESCRIPTORS, f"descriptor fields in file order {desc_in_file} == gatool's "
                                                f"DATA_DESCRIPTORS {list(DATA_DESCRIPTORS)}")
    lib = [t for t in ft if ft[t].get("library")]
    print(f"types: {len(ft)} ({len(lib)} library, non-library {[t for t in ft if not ft[t].get('library')]})")
    for f in DATA_DESCRIPTORS:
        nulls = [t for t in ft if ft[t].get(f) is None]
        vals = sorted({ft[t][f] for t in ft if ft[t].get(f) is not None})
        print(f"  {f}: null for {nulls}; values {vals}")
    print("  n_gd_rods over the Gd library types:", sorted({ft[t]['n_gd_rods'] for t in lib if ft[t]['gd2o3_wt_pct']}))
    for t in ("A", "B", "E42G0", "E45G2", "E49G8"):
        print(f"  {t}: " + ", ".join(f"{f}={ft[t][f]}" for f in DATA_DESCRIPTORS) + f", cost {ft[t]['cost_Musd']}, "
              f"label {ft[t]['label']!r}")

    print("\n== 2. default problem")
    m0 = ToyBWR(path)
    print("version", m0.version, "| types", m0.types, "| fresh_types", m0.fresh_types, "| n_cand", m0.n_cand,
          "| reference pattern", None if m0.reference_pattern is None else len(m0.reference_pattern))
    cfg, info = cfg_for(None)
    e, w, _ = validate(cfg, info, m0)
    ok(not e, f"default cp configuration validates on 2.1.0 (errors {e})")
    t0 = fuel_table(cfg, m0)
    print("fuel_table:", {k: t0[k] for k in ("source", "names", "table", "dropped_null", "dropped_flat")})
    ok(t0["names"] == ("enrichment_wt_pct", "n_gd_rods"), "descriptor order for A, B is (U-235, Gd rods)")
    tool = {t: tuple(float(v) for v in DEFAULTS["fuel"][t].values()) for t in ("A", "B")}
    ok(t0["table"] == tool, f"data-file table {t0['table']} == tool table [fuel] {tool}")

    print("\n== 3. a selection (S1)")
    m1 = ToyBWR(path, fresh_types=S1)
    print("version", m1.version, "| types", m1.types, "| fresh_types == S1:", m1.fresh_types == sorted(S1),
          "| n_cand", m1.n_cand, "| reference pattern", m1.reference_pattern)
    nf = int((m0.cand_batch == "fresh").sum())
    ok(m1.n_cand == nf * len(S1) + (m0.n_cand - nf), f"inventory = {nf} fresh per selected type + the "
                                                       f"{m0.n_cand - nf} burned entries")
    b0, b1 = m0.cand_batch != "fresh", m1.cand_batch != "fresh"
    ok(np.array_equal(m0.cand_batch[b0], m1.cand_batch[b1]) and np.array_equal(m0.cand_E0[b0], m1.cand_E0[b1])
       and [m0.types[i] for i in m0.cand_type[b0]] == [m1.types[i] for i in m1.cand_type[b1]],
       "burned entries (batch, exposure, type name) equal the default model's, in the same order")
    ok(m1.reference_pattern is None, "reference_pattern is None under a selection")
    try:
        m1.reference_keys()
        ok(False, "reference_keys refused under a selection")
    except ValueError as ex:
        ok(True, f"reference_keys refused under a selection: {ex}")
    t, E0 = np.zeros((1, m1.n_pos), int), np.zeros((1, m1.n_pos))
    try:
        m1.evaluate_loading(t, E0, fresh=np.ones((1, m1.n_pos), bool))
        ok(False, "a fresh A bundle is refused under a selection (E-E12)")
    except ValueError as ex:
        ok(True, f"a fresh A bundle is refused under a selection (E-E12): {str(ex)[:120]}...")
    print("tp cost of A, B equal in both models:", m0.tp["cost_Musd"][:2].tolist() == m1.tp["cost_Musd"][:2].tolist())

    print("\n== 4. descriptor tables under selections (F-0003 option 1)")
    for name, sel in (("S1", S1), ("S2", S2), ("SAME", SAME), ("ONE", ["E45G2"])):
        cfg, info = cfg_for(sel)
        e, w, m = validate(cfg, info)
        if m is None:
            print(f"{name}: model not built; errors {e}")
            continue
        ftab = fuel_table(cfg, m)
        print(f"{name}: menu {fresh_menu(cfg, m)}")
        print(f"   names {ftab['names']}, dropped null {ftab['dropped_null']}, dropped one-value "
              f"{ftab['dropped_flat']}, E12 problems {ftab['problems']}, validate errors {e}")
        if name in ("S1", "S2"):
            ok(ftab["names"] == ("enrichment_wt_pct", "gd2o3_wt_pct") and ftab["dropped_flat"] == ["n_gd_rods"]
               and not e, f"{name}: n_gd_rods dropped (one value), two descriptors kept, no error")
            print("   bounds", [(min(v[j] for v in ftab["table"].values()), max(v[j] for v in ftab["table"].values()))
                                for j in range(len(ftab["names"]))])
        elif name == "SAME":
            ok(any("E42G2" in p and "E42G4" in p for p in ftab["problems"]) and any(c == "E12" for c, _ in e),
               "SAME: gd2o3 dropped (null for A), E42G2 and E42G4 refused as indistinguishable (E12)")
        else:
            ok(any(c == "E12" for c, _ in e), "ONE: a one-type selection is refused (prototype shortcut)")

    print("\n== 5. regions and CP reference state of a selected run come from the default model")
    cfg, info = cfg_for(S1)
    tab = fuel_table(cfg, m1)["table"]
    cl1 = C.CLayout(m1, design_ud=tab, ref_model=m0, fresh_types=fresh_menu(cfg, m1))
    cl0 = C.CLayout(m0, design_ud=fuel_table(*cfg_for(None)[:1], m0)["table"])
    ok(np.array_equal(cl1.lay.region, cl0.lay.region), "regions equal")
    ok(np.array_equal(cl1.ref_E_eoc, cl0.ref_E_eoc) and np.array_equal(cl1.ref_kinf, cl0.ref_kinf)
       and np.array_equal(cl1.ref_age, cl0.ref_age) and cl1.ref_res == cl0.ref_res,
       "reference state (EOC exposures, k-inf, ages, cycle-1 results) equal")
    ok([m1.types[i] for i in cl1.ref_type] == [m0.types[i] for i in cl0.ref_type], "reference bundle type names equal")
    ok([m1.types[i] for i in cl1.menu] == sorted(S1), "the CP menu is the 20 selected types")
    print("cycle-1 reference results:", cl0.ref_res)

    print("\n== 6. depletion window and EFPD cap (F-0002)")
    for core in (240, 560, 764):
        m = ToyBWR(core_data_path(core))
        win = m.n_steps * m.dE * m.efpd_per_gwdt
        cap = win + 2 * m.dE * m.efpd_per_gwdt
        r = m.evaluate_patterns(m.reference_pattern[None])
        print(f"core {core}: n_steps {m.n_steps}, dE {m.dE} GWd/t, {m.efpd_per_gwdt:.6f} EFPD per GWd/t, window "
              f"{win:.6f} EFPD, cap {cap:.6f} EFPD; states {r['keff'].shape[1]}; reference pattern L_efpd "
              f"{r['L_efpd'][0]:.6f}")
        ok(r["keff"].shape[1] == m.n_steps + 1, f"core {core}: n_steps + 1 depletion states")
        if core in (560, 764):
            ok(abs(r["L_efpd"][0] - cap) < 1e-6, f"core {core}: computed cap equals toybwr's L_efpd of the "
                                                  "reference pattern (at the cap) within 1e-6 EFPD")
    ms = ToyBWR(path, fresh_types=S1)
    ok(ms.n_steps == m0.n_steps and ms.dE == m0.dE, f"the selection keeps the window (n_steps {ms.n_steps}, dE {ms.dE})")
    print(f"\n{len(FAILS)} failed checks")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
```

Output (`proto_out32/interface.txt`):

```text
== 1. data file /home/user/gatool-proto/m3.2/toybwr/data/bwr_toy_data.json
fuel-type keys of A, in file order: ['label', 'library', 'enrichment_wt_pct', 'gd2o3_wt_pct', 'n_gd_rods', 'k0', 'E_bo', 'k_peak', 'b', 'cold_swing0', 'cold_swing_slope', 'cost_Musd']
PASS descriptor fields in file order ['enrichment_wt_pct', 'gd2o3_wt_pct', 'n_gd_rods'] == gatool's DATA_DESCRIPTORS ['enrichment_wt_pct', 'gd2o3_wt_pct', 'n_gd_rods']
types: 42 (40 library, non-library ['A', 'B'])
  enrichment_wt_pct: null for []; values [3.6, 4.2, 4.3, 4.4, 4.5, 4.6, 4.7, 4.8, 4.9]
  gd2o3_wt_pct: null for ['A', 'B']; values [0, 2, 4, 6, 8]
  n_gd_rods: null for []; values [0, 5, 8, 12]
  n_gd_rods over the Gd library types: [12]
  A: enrichment_wt_pct=4.2, gd2o3_wt_pct=None, n_gd_rods=8, cost 1.3, label '4.2 wt% U-235, 8 Gd rods'
  B: enrichment_wt_pct=3.6, gd2o3_wt_pct=None, n_gd_rods=5, cost 1.1, label '3.6 wt% U-235, 5 Gd rods'
  E42G0: enrichment_wt_pct=4.2, gd2o3_wt_pct=0, n_gd_rods=0, cost 1.3, label '4.2 wt% U-235, no Gd'
  E45G2: enrichment_wt_pct=4.5, gd2o3_wt_pct=2, n_gd_rods=12, cost 1.39, label '4.5 wt% U-235, 12 Gd rods at 2 wt% Gd2O3'
  E49G8: enrichment_wt_pct=4.9, gd2o3_wt_pct=8, n_gd_rods=12, cost 1.51, label '4.9 wt% U-235, 12 Gd rods at 8 wt% Gd2O3'

== 2. default problem
version bwr-toy-2.1.0+data.2516412fdf24 | types ['A', 'B'] | fresh_types ['A', 'B'] | n_cand 78 | reference pattern 60
PASS default cp configuration validates on 2.1.0 (errors [])
fuel_table: {'source': 'data', 'names': ('enrichment_wt_pct', 'n_gd_rods'), 'table': {'A': (4.2, 8.0), 'B': (3.6, 5.0)}, 'dropped_null': ['gd2o3_wt_pct'], 'dropped_flat': []}
PASS descriptor order for A, B is (U-235, Gd rods)
PASS data-file table {'A': (4.2, 8.0), 'B': (3.6, 5.0)} == tool table [fuel] {'A': (4.2, 8.0), 'B': (3.6, 5.0)}

== 3. a selection (S1)
version bwr-toy-2.1.0+data.2516412fdf24.types.6a352d9af89a | types ['A', 'B', 'E45G2', 'E45G4', 'E45G6', 'E45G8', 'E46G2', 'E46G4', 'E46G6', 'E46G8', 'E47G2', 'E47G4', 'E47G6', 'E47G8', 'E48G2', 'E48G4', 'E48G6', 'E48G8', 'E49G2', 'E49G4', 'E49G6', 'E49G8'] | fresh_types == S1: True | n_cand 648 | reference pattern None
PASS inventory = 30 fresh per selected type + the 48 burned entries
PASS burned entries (batch, exposure, type name) equal the default model's, in the same order
PASS reference_pattern is None under a selection
PASS reference_keys refused under a selection: this model was built with fresh_types and has no reference_pattern; the reference loading belongs to the default problem
PASS a fresh A bundle is refused under a selection (E-E12): ToyBWR.evaluate_loading(fresh) [bwr_toy_data.json]: loading 0, position 0 is marked fresh with type A, which is not a fr...
tp cost of A, B equal in both models: True

== 4. descriptor tables under selections (F-0003 option 1)
S1: menu ['E45G2', 'E45G4', 'E45G6', 'E45G8', 'E46G2', 'E46G4', 'E46G6', 'E46G8', 'E47G2', 'E47G4', 'E47G6', 'E47G8', 'E48G2', 'E48G4', 'E48G6', 'E48G8', 'E49G2', 'E49G4', 'E49G6', 'E49G8']
   names ('enrichment_wt_pct', 'gd2o3_wt_pct'), dropped null [], dropped one-value ['n_gd_rods'], E12 problems [], validate errors []
PASS S1: n_gd_rods dropped (one value), two descriptors kept, no error
   bounds [(4.5, 4.9), (2.0, 8.0)]
S2: menu ['E42G2', 'E42G4', 'E42G6', 'E42G8', 'E43G2', 'E43G4', 'E43G6', 'E43G8', 'E44G2', 'E44G4', 'E44G6', 'E44G8']
   names ('enrichment_wt_pct', 'gd2o3_wt_pct'), dropped null [], dropped one-value ['n_gd_rods'], E12 problems [], validate errors []
PASS S2: n_gd_rods dropped (one value), two descriptors kept, no error
   bounds [(4.2, 4.4), (2.0, 8.0)]
SAME: menu ['A', 'E42G2', 'E42G4']
   names ('n_gd_rods',), dropped null ['gd2o3_wt_pct'], dropped one-value ['enrichment_wt_pct'], E12 problems ["the fresh types ['E42G2', 'E42G4'] have the same values {'n_gd_rods': 12.0} in every kept descriptor ['n_gd_rods'] (dropped: ['gd2o3_wt_pct', 'enrichment_wt_pct']), so the fresh gene cannot tell them apart; select only one of them, or give the missing values in [fuel.<type>]"], validate errors [('E12', "the fresh types ['E42G2', 'E42G4'] have the same values {'n_gd_rods': 12.0} in every kept descriptor ['n_gd_rods'] (dropped: ['gd2o3_wt_pct', 'enrichment_wt_pct']), so the fresh gene cannot tell them apart; select only one of them, or give the missing values in [fuel.<type>]")]
PASS SAME: gd2o3 dropped (null for A), E42G2 and E42G4 refused as indistinguishable (E12)
ONE: menu ['E45G2']
   names (), dropped null [], dropped one-value ['enrichment_wt_pct', 'gd2o3_wt_pct', 'n_gd_rods'], E12 problems [], validate errors [('E12', "run.fresh_types selects one fresh type ['E45G2']; the prototype needs at least two")]
PASS ONE: a one-type selection is refused (prototype shortcut)

== 5. regions and CP reference state of a selected run come from the default model
PASS regions equal
PASS reference state (EOC exposures, k-inf, ages, cycle-1 results) equal
PASS reference bundle type names equal
PASS the CP menu is the 20 selected types
cycle-1 reference results: {'L_efpd': 717.4203028204184, 'pbpr': 1.2964246842552507, 'sdm': 0.014082726316848038, 'n_fresh': 24}

== 6. depletion window and EFPD cap (F-0002)
core 240: n_steps 7, dE 2.5 GWd/t, 39.130435 EFPD per GWd/t, window 684.782609 EFPD, cap 880.434783 EFPD; states 8; reference pattern L_efpd 717.420303
PASS core 240: n_steps + 1 depletion states
core 560: n_steps 7, dE 2.5 GWd/t, 39.130435 EFPD per GWd/t, window 684.782609 EFPD, cap 880.434783 EFPD; states 8; reference pattern L_efpd 880.434783
PASS core 560: n_steps + 1 depletion states
PASS core 560: computed cap equals toybwr's L_efpd of the reference pattern (at the cap) within 1e-6 EFPD
core 764: n_steps 7, dE 2.5 GWd/t, 39.130435 EFPD per GWd/t, window 684.782609 EFPD, cap 880.434783 EFPD; states 8; reference pattern L_efpd 880.434783
PASS core 764: n_steps + 1 depletion states
PASS core 764: computed cap equals toybwr's L_efpd of the reference pattern (at the cap) within 1e-6 EFPD
PASS the selection keeps the window (n_steps 7, dE 2.5)

0 failed checks
```

### Cell 4: share of generation-0 loadings at the cap

The script draws the GA's own first generation with the tool's components (the same calls and random-number order as `gatool.loop.run_seed`) and evaluates it over 8 cycles. The CP's cycle 1 is the default reference pattern, the same for every loading, so it is left out of the per-cycle count. With `--reported` it reads the run files of Cells 5 and 7 (Cell 6).

Code (`proto/m32_cap_share.py`):

```python
"""Share of loadings whose EFPD is at the depletion-window cap, per fresh-type selection (M3.2, F-0002).

Purpose: measure how often the cycle length sits at toybwr's cap (the depletion window plus toybwr's
two-step extrapolation limit), where EFPD and cost per EFPD become a bound and the GA sees no
gradient on cycle length.
Default mode (generation 0): for the default problem (A, B), S1 (the 20 Gd types of 4.5 to 4.9 wt%)
and S2 (the 12 Gd types of 4.2 to 4.4 wt%), and for each genome without SPE (ref, cp), draw the GA's
own generation 0 for seeds 0 to 3 (4 x 75 loadings, the tool defaults: 8 cycles) with the tool's
components and evaluate them.  Prints the share of loadings whose last-cycle EFPD is at the cap
(|L - cap| <= 1e-6 EFPD), whose last-cycle EFPD is beyond the window (L > window + 1e-6), and the share
of all evaluated equilibrium cycles at the cap.
--reported: reads the run files written by m32_selection_runs.py (short and full, S1 and S2) and by
m32_cross_version.py (the five presets on 2.1.0, default problem) and prints the share of reported
and fittest designs at the cap.
Run from the worktree root:  PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 proto/m32_cap_share.py [--reported]
Raises FileNotFoundError in --reported mode if a run file is missing.
"""
import argparse
import glob
import json
import os
import sys

import numpy as np

from gatool.fom import make_fitness
from gatool.genomes import CPGenome, RefGenome
from gatool.settings import build_models, resolve, validate

PROBLEMS = {"default": None,
            "S1": [f"E4{e}G{g}" for e in range(5, 10) for g in (2, 4, 6, 8)],
            "S2": [f"E4{e}G{g}" for e in range(2, 5) for g in (2, 4, 6, 8)]}
SEEDS, POP, TOL = (0, 1, 2, 3), 75, 1e-6


def window_cap(m):
    """(depletion window, EFPD cap) in EFPD from model m (F-0002 resolution)."""
    w = m.n_steps * m.dE * m.efpd_per_gwdt
    return w, w + 2 * m.dE * m.efpd_per_gwdt


def generation0(sel, variant):
    """Results of the GA's generation 0 for SEEDS (POP each), default settings.  Returns (results, model)."""
    user = {"run": {"variant": variant}}
    if sel is not None:
        user["run"]["fresh_types"] = sel
    cfg, info = resolve(user)
    errors, _, _ = validate(cfg, info)
    if errors:
        raise ValueError(errors)
    m, m0 = build_models(cfg)
    fitness = make_fitness(cfg["fom"], m0)
    rm = None if m0 is m else m0
    comp = CPGenome(m, cfg, fitness, None, rm) if variant == "cp" else RefGenome(m, cfg, fitness, rm)
    res = []
    for s in SEEDS:                     # the loop's own first draw for seed s (gatool.loop.run_seed)
        res += comp.evaluate(comp.init_population(np.random.default_rng(s), POP, comp.open_groups(cfg)))
    return res, m


def gen0_mode():
    """Print the generation-0 table."""
    print(f"Generation 0, seeds {list(SEEDS)}, population {POP}, 8 cycles (tool defaults), 240 core, toybwr 2.1.0")
    print(f"{'problem':8s} {'genome':6s} {'n':>4s} {'at cap (last cycle)':>20s} {'beyond window':>14s} "
          f"{'cycles at cap':>16s} {'EFPD mean':>10s} {'EFPD max':>10s}  window / cap")
    for name, sel in PROBLEMS.items():
        for variant in ("ref", "cp"):
            res, m = generation0(sel, variant)
            win, cap = window_cap(m)
            L = np.array([r["L_efpd"] for r in res])
            cyc = np.array([x for r in res for x in (r["cyc_L_efpd"][1:] if variant == "cp" else r["cyc_L_efpd"])])
            at = np.abs(L - cap) <= TOL
            print(f"{name:8s} {variant:6s} {len(L):4d} {at.sum():6d} ({at.mean():6.1%})     "
                  f"{(L > win + TOL).sum():4d} ({(L > win + TOL).mean():6.1%}) "
                  f"{(np.abs(cyc - cap) <= TOL).sum():5d}/{len(cyc):5d} ({(np.abs(cyc - cap) <= TOL).mean():5.1%}) "
                  f"{L.mean():10.2f} {L.max():10.4f}  {win:.4f} / {cap:.4f}")
    print("CP cycle 1 is the default problem's reference pattern (the same for every loading); it is left out of "
          "'cycles at cap' for cp.")


def reported_mode():
    """Print the reported-design table."""
    print(f"{'source':34s} {'n':>3s} {'reported at cap':>16s} {'fittest at cap':>15s} {'reported beyond window':>23s}")
    for mode in ("short", "full"):
        for sub in ("S1", "S2"):
            with open(f"proto_out32/sel_{mode}_{sub}.json") as f:
                d = json.load(f)
            runs = [r for r in d["runs"] if "reported" in r]
            rep = sum(r["reported"]["at_cap"] for r in runs)
            fit = sum(r["fittest"]["at_cap"] for r in runs)
            bw = sum(r["reported"]["beyond_window"] for r in runs)
            caps = [r["variant"] for r in runs if r["reported"]["at_cap"]]
            print(f"{sub + ' ' + mode + ' (12 combinations)':34s} {len(runs):3d} {rep:7d} ({rep / len(runs):5.1%}) "
                  f"{fit:6d} ({fit / len(runs):5.1%}) {bw:13d} ({bw / len(runs):5.1%})" + (f"  at cap: {caps}" if caps else ""))
    files = sorted(glob.glob("proto_out32/xv/210/*/run_seed0.json"))
    rep = fit = bw = 0
    from toybwr import ToyBWR
    from toybwr.model import core_data_path
    win, cap = window_cap(ToyBWR(core_data_path(240)))
    for fn in files:
        with open(fn) as f:
            r = json.load(f)
        rep += abs(r["reported"]["L_efpd"] - cap) <= TOL
        fit += abs(r["fittest"]["L_efpd"] - cap) <= TOL
        bw += r["reported"]["L_efpd"] > win + TOL
    n = len(files)
    print(f"{'default A/B, 5 presets full (2.1.0)':34s} {n:3d} {rep:7d} ({rep / n:5.1%}) {fit:6d} ({fit / n:5.1%}) "
          f"{bw:13d} ({bw / n:5.1%})")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--reported", action="store_true")
    a = ap.parse_args()
    reported_mode() if a.reported else gen0_mode()
    sys.exit(0)
```

Output (`proto_out32/cap_share.txt`):

```text
Generation 0, seeds [0, 1, 2, 3], population 75, 8 cycles (tool defaults), 240 core, toybwr 2.1.0
problem  genome    n  at cap (last cycle)  beyond window    cycles at cap  EFPD mean   EFPD max  window / cap
default  ref     300      0 (  0.0%)        0 (  0.0%)     0/ 2400 ( 0.0%)     466.84   663.2387  684.7826 / 880.4348
default  cp      300      0 (  0.0%)        3 (  1.0%)     0/ 2100 ( 0.0%)     523.65   734.0281  684.7826 / 880.4348
S1       ref     300    276 ( 92.0%)      300 (100.0%)  1590/ 2400 (66.2%)     878.77   880.4348  684.7826 / 880.4348
S1       cp      300    298 ( 99.3%)      300 (100.0%)  1802/ 2100 (85.8%)     880.35   880.4348  684.7826 / 880.4348
S2       ref     300      7 (  2.3%)      114 ( 38.0%)    41/ 2400 ( 1.7%)     689.97   880.4348  684.7826 / 880.4348
S2       cp      300     23 (  7.7%)      254 ( 84.7%)   193/ 2100 ( 9.2%)     756.41   880.4348  684.7826 / 880.4348
CP cycle 1 is the default problem's reference pattern (the same for every loading); it is left out of 'cycles at cap' for cp.
```

### Cell 5: every valid combination under a selection

Each of the 12 valid combinations runs through the command line with `--set run.fresh_types=[...]`, seed 0, then its run file is checked (docstring). Two worker processes. The tables give the reported design's fresh count per selected type.

Code (`proto/m32_selection_runs.py`):

```python
"""Every valid combination under a fresh-type selection on toybwr 2.1.0 (M3.2 prototype).

Purpose: show that each of the 12 valid combinations (spec Table 2) runs on the 240 core with
``run.fresh_types`` set, and record for each run the fresh count per type and whether the reported
and fittest designs have their EFPD at the depletion-window cap (F-0002).
Checks per run: exit code 0; the model identifier is the selected problem's (with ``.types.<hex>``);
reported and fittest loadings valid; one fresh count per model type, summing to n_fresh, non-zero only
for selected types; last-cycle fresh bundles of selected types only; for the CP genome, a gene with
one array per kept descriptor, every fresh location written back to a menu row, and the decoded
design equal to the snap of the gene.
Modes: short = population 10, 3 generations, 2 cycles, SPE debut at generation 2 (spec Section 8.3
item 3); full = the tool defaults (population 75, 75 generations, 8 cycles, SPE debut 25).  Seed 0.
Subsets: S1 = the 20 Gd types of 4.5 to 4.9 wt% U-235; S2 = the 12 Gd types of 4.2 to 4.4 wt%.
Run from the worktree root (toybwr = the 2.1.0 checkout):
  PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 proto/m32_selection_runs.py --mode short --subset S1 --jobs 2
Writes proto_out32/sel/<mode>/<subset>/<variant>/ and proto_out32/sel_<mode>_<subset>.txt (+ .json);
exit code 0 if every run passes.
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

from gatool.settings import all_combinations, fresh_menu, fuel_table
from ssga import cpga as C
from toybwr import ToyBWR
from toybwr.model import core_data_path

SUBSETS = {"S1": [f"E4{e}G{g}" for e in range(5, 10) for g in (2, 4, 6, 8)],
           "S2": [f"E4{e}G{g}" for e in range(2, 5) for g in (2, 4, 6, 8)]}
SHORT = ["--set", "ga.pop_size=10", "--set", "ga.n_gen=3", "--set", "ga.n_cycles=2"]
TOL = 1e-6                     # EFPD tolerance of the cap test (F-0002 resolution)


def window_cap(m):
    """(depletion window, EFPD cap) of model m in EFPD: n_steps * dE and two more steps (toybwr's
    extrapolation limit, ToyBWR._cycle_length), times EFPD per GWd/t."""
    w = m.n_steps * m.dE * m.efpd_per_gwdt
    return w, w + 2 * m.dE * m.efpd_per_gwdt


def check(rec, m, sel):
    """List of problems found in one run record; m is the selected model."""
    probs = []
    if rec["model_version"] != m.version:
        probs.append(f"model {rec['model_version']} != {m.version}")
    cp = "cp" in rec["variant"].split("+")
    if cp:
        cfg = rec["config"]
        ft = fuel_table(cfg, m)
        cl_tab = np.array([ft["table"][t] for t in fresh_menu(cfg, m)])
    sel_idx = {m.types.index(t) for t in sel}
    for which in ("reported", "fittest"):
        d = rec[which]
        if not d["valid"]:
            probs.append(f"{which} invalid: {d['invalid_reasons']}")
        by = d["n_fresh_by_type"]
        if list(by) != m.types or sum(by.values()) != d["n_fresh"] or any(by[t] for t in by if t not in sel):
            probs.append(f"{which} fresh by type {by} (n_fresh {d['n_fresh']})")
        ld = d["loading"]
        fresh = np.array(ld["fresh"]) if cp else np.array(ld["batch"]) == 0
        if not set(np.array(ld["type"])[fresh].tolist()) <= sel_idx:
            probs.append(f"{which}: a last-cycle fresh bundle is not of a selected type")
        if cp:
            g = d["genome"]
            x = np.array([g["u"], g["d"]] if "u" in g else g["desc"])       # (n_desc, n_pos)
            des = np.array(d["map"]["design"])
            fr = des >= 0
            if x.shape[0] != len(ft["names"]):
                probs.append(f"{which}: genome has {x.shape[0]} descriptor arrays, table {ft['names']}")
            elif not np.array_equal(x[:, fr].T, cl_tab[des[fr]]):
                probs.append(f"{which}: fresh descriptors not written back to menu rows")
            elif not np.array_equal(snap(cfg, m, ft, x)[fr], des[fr]):
                probs.append(f"{which}: decoded design is not the snap of the gene")
    return probs


_CL = {}


def snap(cfg, m, ft, x):
    """Snap of gene x with the run's CP layout (built once per process with the default model)."""
    key = tuple(ft["names"]), tuple(fresh_menu(cfg, m))
    if key not in _CL:
        m0 = ToyBWR(core_data_path(240))
        _CL[key] = C.CLayout(m, design_ud=ft["table"], ref_model=m0, fresh_types=fresh_menu(cfg, m))
    return C.snap_design(_CL[key], *x)


def one(args):
    """Run one combination through the CLI and check it.  Returns a result dict."""
    mode, subset, variant, m, cap, win = args
    sel = SUBSETS[subset]
    out = os.path.join("proto_out32", "sel", mode, subset, variant)
    shutil.rmtree(out, ignore_errors=True)
    cmd = [sys.executable, "-m", "gatool", "run", "--variant", variant, "--seeds", "0", "--out", out,
           "--set", "run.fresh_types=" + json.dumps(sel)]
    if mode == "short":
        cmd += SHORT + (["--set", "spe.debuts=[2]"] if "spe" in variant else [])
    t0 = time.perf_counter()
    p = subprocess.run(cmd, capture_output=True, text=True)
    r = dict(variant=variant, exit=p.returncode, time_s=time.perf_counter() - t0, problems=[])
    fn = os.path.join(out, "run_seed0.json")
    if p.returncode != 0 or not os.path.exists(fn):
        r["problems"].append(f"exit {p.returncode}: {p.stderr.strip()[-400:]}")
        return r
    with open(fn) as f:
        rec = json.load(f)
    r["problems"] += check(rec, m, sel)
    for which in ("reported", "fittest"):
        d = rec[which]
        r[which] = dict(F_ref=d["F_ref"], L_efpd=d["L_efpd"], at_cap=bool(abs(d["L_efpd"] - cap) <= TOL),
                        beyond_window=bool(d["L_efpd"] > win + TOL), pbpr=d["pbpr"], sdm=d["sdm"],
                        cost=d["cost"], n_fresh=d["n_fresh"],
                        by_type={t: v for t, v in d["n_fresh_by_type"].items() if t in sel},
                        cyc_at_cap=sum(abs(x - cap) <= TOL for x in d["cyc_L_efpd"]), n_cyc=len(d["cyc_L_efpd"]))
    r["model"] = rec["model_version"]
    return r


def main():
    """Run the 12 combinations, print and write the tables.  Returns 0 if every run passes."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=("short", "full"), default="short")
    ap.add_argument("--subset", choices=tuple(SUBSETS), default="S1")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    sel = SUBSETS[a.subset]
    m = ToyBWR(core_data_path(240), fresh_types=sel)
    win, cap = window_cap(m)
    variants = [n for n, valid, _ in all_combinations() if valid]
    t0 = time.perf_counter()
    with ThreadPoolExecutor(a.jobs) as ex:
        res = list(ex.map(one, [(a.mode, a.subset, v, m, cap, win) for v in variants]))
    L = [f"Selection {a.subset} ({len(sel)} types: {sel[0]} .. {sel[-1]}), mode {a.mode}, seed 0, 240 core; "
         f"model {m.version}; window {win:.4f} EFPD, cap {cap:.4f} EFPD; {len(res)} runs, wall time "
         f"{time.perf_counter() - t0:.0f} s", "",
         f"{'variant':14s} exit time_s   F_ref(rep)   EFPD(rep) cap  F_ref(fit)  EFPD(fit) cap  ok"]
    for r in res:
        if "reported" in r:
            rp, ft = r["reported"], r["fittest"]
            L.append(f"{r['variant']:14s} {r['exit']:4d} {r['time_s']:6.1f} {rp['F_ref']:11.4f} {rp['L_efpd']:11.4f} "
                     f"{'yes' if rp['at_cap'] else 'no ':3s} {ft['F_ref']:11.4f} {ft['L_efpd']:10.4f} "
                     f"{'yes' if ft['at_cap'] else 'no ':3s} {'yes' if not r['problems'] else 'NO: ' + '; '.join(r['problems'])}")
        else:
            L.append(f"{r['variant']:14s} {r['exit']:4d} {r['time_s']:6.1f}  NO: {'; '.join(r['problems'])}")
    L += ["", "Fresh count per selected type, reported design (columns in selection order):",
          f"{'variant':14s} " + " ".join(f"{t[1:]:>5s}" for t in sel) + "  total"]
    for r in res:
        if "reported" in r:
            by = r["reported"]["by_type"]
            L.append(f"{r['variant']:14s} " + " ".join(f"{by[t]:5d}" for t in sel) + f"  {sum(by.values()):5d}")
    ok_runs = [r for r in res if "reported" in r]
    n_rep = sum(r["reported"]["at_cap"] for r in ok_runs)
    n_fit = sum(r["fittest"]["at_cap"] for r in ok_runs)
    n_bw = sum(r["reported"]["beyond_window"] for r in ok_runs)
    L += ["", f"reported designs at the cap: {n_rep} of {len(ok_runs)}; fittest designs at the cap: {n_fit} of "
              f"{len(ok_runs)}; reported designs beyond the window: {n_bw} of {len(ok_runs)}",
          f"types loaded fresh in at least one reported design: "
          f"{sum(any(r['reported']['by_type'][t] for r in ok_runs) for t in sel)} of {len(sel)}"]
    bad = [r for r in res if r["problems"]]
    L.append(f"passed {len(res) - len(bad)} of {len(res)}")
    text = "\n".join(L) + "\n"
    print(text)
    with open(os.path.join("proto_out32", f"sel_{a.mode}_{a.subset}.txt"), "w") as f:
        f.write(text)
    with open(os.path.join("proto_out32", f"sel_{a.mode}_{a.subset}.json"), "w") as f:
        json.dump(dict(subset=a.subset, mode=a.mode, window=win, cap=cap, model=m.version, runs=res), f, indent=1)
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
```

Output, S1 short (`proto_out32/sel_short_S1.txt`):

```text
Selection S1 (20 types: E45G2 .. E49G8), mode short, seed 0, 240 core; model bwr-toy-2.1.0+data.2516412fdf24.types.6a352d9af89a; window 684.7826 EFPD, cap 880.4348 EFPD; 12 runs, wall time 5 s

variant        exit time_s   F_ref(rep)   EFPD(rep) cap  F_ref(fit)  EFPD(fit) cap  ok
ref               0    0.8    676.3770    797.0141 no     676.3770   797.0141 no  yes
cp                0    0.8    789.7989    738.1001 no     789.7989   738.1001 no  yes
af                0    0.8    685.9493    876.5388 no     685.9493   876.5388 no  yes
ss                0    0.8    410.0762    875.9608 no     677.2820   800.8325 no  yes
cp+spe            0    0.8    -37.4015    732.6980 no     -37.4015   732.6980 no  yes
cp+af             0    0.8    789.7989    738.1001 no     789.7989   738.1001 no  yes
cp+ss             0    0.7    345.5214    817.4082 no     789.7989   738.1001 no  yes
af+ss             0    0.7    386.9860    868.9932 no     742.3686   802.1664 no  yes
cp+af+ss          0    0.8    687.0527    806.5808 no     792.1601   709.2222 no  yes
cp+af+spe         0    0.7    -37.4015    732.6980 no     -37.4015   732.6980 no  yes
cp+ss+spe         0    0.8     18.3956    762.2480 no     283.2052   740.6603 no  yes
cp+af+ss+spe      0    0.8   -295.5885    762.1457 no     242.0001   775.5180 no  yes

Fresh count per selected type, reported design (columns in selection order):
variant         45G2  45G4  45G6  45G8  46G2  46G4  46G6  46G8  47G2  47G4  47G6  47G8  48G2  48G4  48G6  48G8  49G2  49G4  49G6  49G8  total
ref                0     2     0     2     0     2     0     2     1     1     1     1     0     1     3     1     2     0     0     1     20
cp                 0     1     3     0     0     2     2     0     1     2     3     0     1     1     2     1     2     0     0     0     21
af                 0     2     0     1     0     3     0     2     0     1     1     1     0     1     3     1     2     1     1     0     20
ss                 2     1     0     1     1     0     2     1     0     2     0     1     1     2     0     1     4     0     0     1     20
cp+spe            11     2     0     0     4     0     0     0     1     2     0     0     1     0     0     0     0     0     0     0     21
cp+af              0     1     3     0     0     2     2     0     1     2     3     0     1     1     2     1     2     0     0     0     21
cp+ss              0     0     0     0     0     3     1     0     2     2     3     1     1     3     1     2     1     0     0     1     21
af+ss              2     1     0     1     1     0     2     1     0     2     0     1     1     2     0     1     4     0     0     1     20
cp+af+ss           0     0     1     2     0     3     0     2     1     1     2     1     1     2     1     2     1     0     1     0     21
cp+af+spe         11     2     0     0     4     0     0     0     1     2     0     0     1     0     0     0     0     0     0     0     21
cp+ss+spe          7     4     0     0     8     1     0     0     1     0     0     0     0     0     0     0     0     0     0     0     21
cp+af+ss+spe      21     0     0     0     0     0     0     0     0     0     0     0     0     0     0     0     0     0     0     0     21

reported designs at the cap: 0 of 12; fittest designs at the cap: 0 of 12; reported designs beyond the window: 12 of 12
types loaded fresh in at least one reported design: 20 of 20
passed 12 of 12
```

Output, S2 short (`proto_out32/sel_short_S2.txt`):

```text
Selection S2 (12 types: E42G2 .. E44G8), mode short, seed 0, 240 core; model bwr-toy-2.1.0+data.2516412fdf24.types.30063da4c44e; window 684.7826 EFPD, cap 880.4348 EFPD; 12 runs, wall time 5 s

variant        exit time_s   F_ref(rep)   EFPD(rep) cap  F_ref(fit)  EFPD(fit) cap  ok
ref               0    0.8    794.1473    632.0955 no     794.1473   632.0955 no  yes
cp                0    0.9    793.5032    699.1221 no     793.5032   699.1221 no  yes
af                0    0.8    794.1473    632.0955 no     794.1473   632.0955 no  yes
ss                0    0.7    778.0345    784.9782 no     794.6360   625.4677 no  yes
cp+spe            0    0.7    143.1888    667.3629 no     143.1888   667.3629 no  yes
cp+af             0    0.8    798.7020    750.4334 no     798.7020   750.4334 no  yes
cp+ss             0    0.8    493.9027    734.7536 no     790.3205   655.3589 no  yes
af+ss             0    0.8    778.0345    784.9782 no     794.6360   625.4677 no  yes
cp+af+ss          0    0.7    784.1655    656.4404 no     790.0583   663.8749 no  yes
cp+af+spe         0    0.7    124.3901    677.9146 no     124.3901   677.9146 no  yes
cp+ss+spe         0    0.7   -471.7325    669.7585 no     361.8778   665.5749 no  yes
cp+af+ss+spe      0    0.8    165.7914    710.5480 no     375.2282   721.8528 no  yes

Fresh count per selected type, reported design (columns in selection order):
variant         42G2  42G4  42G6  42G8  43G2  43G4  43G6  43G8  44G2  44G4  44G6  44G8  total
ref                1     1     3     2     3     3     0     0     1     1     3     2     20
cp                 0     1     4     0     2     3     5     0     2     2     2     1     22
af                 1     1     3     2     3     3     0     0     1     1     3     2     20
ss                 1     2     2     2     1     3     2     1     1     6     2     0     23
cp+spe             9     6     1     0     4     0     0     0     0     0     0     0     20
cp+af              0     1     3     0     0     7     7     0     0     3     2     0     23
cp+ss              0     2     2     0     1    10     5     0     0     1     1     0     22
af+ss              1     2     2     2     1     3     2     1     1     6     2     0     23
cp+af+ss           0     3     4     1     4     4     2     0     0     0     2     0     20
cp+af+spe         13     4     1     0     4     0     0     0     0     0     0     0     22
cp+ss+spe         20     0     0     0     0     0     0     0     0     0     0     0     20
cp+af+ss+spe      13     5     0     0     3     0     0     0     0     0     0     0     21

reported designs at the cap: 0 of 12; fittest designs at the cap: 0 of 12; reported designs beyond the window: 6 of 12
types loaded fresh in at least one reported design: 12 of 12
passed 12 of 12
```

Output, S1 full (`proto_out32/sel_full_S1.txt`):

```text
Selection S1 (20 types: E45G2 .. E49G8), mode full, seed 0, 240 core; model bwr-toy-2.1.0+data.2516412fdf24.types.6a352d9af89a; window 684.7826 EFPD, cap 880.4348 EFPD; 12 runs, wall time 692 s

variant        exit time_s   F_ref(rep)   EFPD(rep) cap  F_ref(fit)  EFPD(fit) cap  ok
ref               0  103.1    801.2195    880.4348 yes    801.2195   880.4348 yes yes
cp                0  134.4    801.2120    880.4348 yes    801.2120   880.4348 yes yes
af                0   99.9    801.2130    880.4348 yes    801.2130   880.4348 yes yes
ss                0   86.7    801.2186    880.4348 yes    801.2186   880.4348 yes yes
cp+spe            0  122.3    357.0692    880.4348 yes    357.0692   880.4348 yes yes
cp+af             0  133.7    801.2087    880.4348 yes    801.2087   880.4348 yes yes
cp+ss             0  118.9    801.1994    880.4348 yes    801.2172   880.4348 yes yes
af+ss             0   85.5    801.2160    880.4348 yes    801.2160   880.4348 yes yes
cp+af+ss          0  125.2    801.2126    880.4348 yes    801.2126   880.4348 yes yes
cp+af+spe         0  128.6    478.9144    834.3904 no     478.9144   834.3904 no  yes
cp+ss+spe         0  126.8    542.0787    822.7274 no     550.0405   796.1869 no  yes
cp+af+ss+spe      0  105.4    614.0374    831.3790 no     614.0374   831.3790 no  yes

Fresh count per selected type, reported design (columns in selection order):
variant         45G2  45G4  45G6  45G8  46G2  46G4  46G6  46G8  47G2  47G4  47G6  47G8  48G2  48G4  48G6  48G8  49G2  49G4  49G6  49G8  total
ref                2     0     1     6     1     2     1     3     0     0     3     1     0     0     0     0     0     0     0     0     20
cp                 0     0     0     0     0     3     4     2     1     2     3     1     1     1     1     1     0     0     0     0     20
af                 0     1     1     4     0     0     4     3     0     0     1     1     0     1     0     4     0     0     0     0     20
ss                 0     1     1     2     0     1     0     5     1     1     1     0     0     1     3     1     0     1     1     0     20
cp+spe             8     5     1     0     3     1     0     0     1     0     0     0     1     0     0     0     0     0     0     0     20
cp+af              0     2     1     2     0     0     2     1     1     4     3     0     0     0     3     1     0     0     0     0     20
cp+ss              0     0     2     2     1     1     3     2     0     1     2     1     0     0     2     1     1     0     0     1     20
af+ss              0     1     1     8     1     0     0     2     0     0     2     0     0     0     2     2     1     0     0     0     20
cp+af+ss           0     2     1     2     0     0     4     1     1     3     1     1     0     0     1     3     0     0     0     0     20
cp+af+spe          7     9     1     0     2     0     0     0     1     0     0     0     0     0     0     0     0     0     0     0     20
cp+ss+spe         10     5     1     0     2     1     0     0     1     0     0     0     0     0     0     0     0     0     0     0     20
cp+af+ss+spe       9     2     2     0     1     5     0     0     1     0     0     0     0     0     0     0     0     0     0     0     20

reported designs at the cap: 9 of 12; fittest designs at the cap: 9 of 12; reported designs beyond the window: 12 of 12
types loaded fresh in at least one reported design: 20 of 20
passed 12 of 12
```

Output, S2 full (`proto_out32/sel_full_S2.txt`):

```text
Selection S2 (12 types: E42G2 .. E44G8), mode full, seed 0, 240 core; model bwr-toy-2.1.0+data.2516412fdf24.types.30063da4c44e; window 684.7826 EFPD, cap 880.4348 EFPD; 12 runs, wall time 685 s

variant        exit time_s   F_ref(rep)   EFPD(rep) cap  F_ref(fit)  EFPD(fit) cap  ok
ref               0  102.1    801.2140    880.4348 yes    801.2140   880.4348 yes yes
cp                0  122.8    801.2086    880.4348 yes    801.2086   880.4348 yes yes
af                0   99.2    801.1767    880.4348 yes    801.1767   880.4348 yes yes
ss                0   87.0    801.2065    880.4348 yes    801.2065   880.4348 yes yes
cp+spe            0  126.3    796.4698    627.7018 no     796.4698   627.7018 no  yes
cp+af             0  122.8    801.1984    880.4348 yes    801.1984   880.4348 yes yes
cp+ss             0  120.1    801.2003    880.4348 yes    801.2150   880.4348 yes yes
af+ss             0   91.3    801.1802    880.4348 yes    801.1802   880.4348 yes yes
cp+af+ss          0  100.9    801.2136    880.4348 yes    801.2136   880.4348 yes yes
cp+af+spe         0  129.4    794.3699    640.3276 no     794.3699   640.3276 no  yes
cp+ss+spe         0  124.7    790.5898    655.7251 no     798.4177   615.2076 no  yes
cp+af+ss+spe      0  107.6    790.6757    664.3382 no     793.4962   648.7156 no  yes

Fresh count per selected type, reported design (columns in selection order):
variant         42G2  42G4  42G6  42G8  43G2  43G4  43G6  43G8  44G2  44G4  44G6  44G8  total
ref                1     1     2     1     1     1     6     2     1     1     3     2     22
cp                 0     1     3     0     0     6    10     0     0     1     1     0     22
af                 3     1     3     3     0     1     3     7     0     0     1     3     25
ss                 0     0     3     5     0     2     1     1     0     1     5     5     23
cp+spe            10     6     3     0     1     0     0     0     0     0     0     0     20
cp+af              1     4     2     1     0     2     3     4     1     3     1     1     23
cp+ss              1     4     2     0     0     3     5     4     0     0     2     1     22
af+ss              1     1     0     6     0     3     1     3     0     1     3     6     25
cp+af+ss           0     4     2     1     0     3     5     4     0     0     2     1     22
cp+af+spe          8     7     1     0     3     1     0     0     0     0     0     0     20
cp+ss+spe          9    10     1     0     0     0     0     0     0     0     0     0     20
cp+af+ss+spe       8     9     0     0     2     1     0     0     0     0     0     0     20

reported designs at the cap: 8 of 12; fittest designs at the cap: 8 of 12; reported designs beyond the window: 8 of 12
types loaded fresh in at least one reported design: 12 of 12
passed 12 of 12
```

### Cell 6: share of reported designs at the cap

Code:

```bash
python3 proto/m32_cap_share.py --reported
```

Output (`proto_out32/cap_share_reported.txt`):

```text
source                               n  reported at cap  fittest at cap  reported beyond window
S1 short (12 combinations)          12       0 ( 0.0%)      0 ( 0.0%)            12 (100.0%)
S2 short (12 combinations)          12       0 ( 0.0%)      0 ( 0.0%)             6 (50.0%)
S1 full (12 combinations)           12       9 (75.0%)      9 (75.0%)            12 (100.0%)  at cap: ['ref', 'cp', 'af', 'ss', 'cp+spe', 'cp+af', 'cp+ss', 'af+ss', 'cp+af+ss']
S2 full (12 combinations)           12       8 (66.7%)      8 (66.7%)             8 (66.7%)  at cap: ['ref', 'cp', 'af', 'ss', 'cp+af', 'cp+ss', 'af+ss', 'cp+af+ss']
default A/B, 5 presets full (2.1.0)   5       0 ( 0.0%)      0 ( 0.0%)             1 (20.0%)
```

### Cell 7: presets, seed 0, toybwr 2.0.0 against 2.1.0

The same gatool code (commit `bfa59c0`) runs each preset once through the launcher on 2.0.0 and once directly on 2.1.0; then the two run files and summaries are compared leaf by leaf. A second comparison checks that the M3.2 change leaves the default problem as M3.1 had it (M3.1's own seed-0 files of `cpga` and `specpga`, made on 2.0.0).

Code (`proto/m32_cross_version.py`):

```python
"""One-seed cross-version identity check of the five presets, toybwr 2.0.0 against 2.1.0 (M3.2 prototype).

Purpose: F-0001 option 2 (early look).  Run each preset (reference, cpga, afga, ssga, specpga) for
seed 0 on the default 240-core problem (no fresh-type selection) with this worktree's gatool code,
once on toybwr 2.0.0 (proto/tb200/toybwr, the package as on main dbd6484) and once on toybwr 2.1.0
(the worktree's toybwr link to the read-only checkout at 2a4b439), and compare the two run files
(run_seed0.json) and summaries (summary.json) field by field.
Exact comparison: numbers with == and the same JSON type, lists element by element, two NaN equal;
no tolerance.  Every differing field is listed.  Fields expected to differ: model_version (the
model identifier) and what gatool derives from it alone (the run file's ``verified`` flag and the W1
warning, both a comparison of the identifier with the 2.0.0 one), the wall times (time_s,
wall_time_s, rows[].time_s, stats.time_s) and config.run.out (the output folder).
Also compares the 2.0.0 cpga and specpga seed-0 run files with the M3.1 prototype's
(proto_out/nd/<preset>/run_seed0.json, M3.1 code on 2.0.0): a check that the M3.2 changes leave the
default problem unchanged (expected differences: git_commit, time_s, config.run.out, and, because
M3.1 ran seeds 0 and 1 with 2 workers in one folder, config.run.seeds, config.run.workers and the
seed count in the W4 warning text).
Run from the worktree root (at most 2 worker processes):
  PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 proto/m32_cross_version.py [--jobs 2] [--skip-runs]
Writes proto_out32/xv/{200,210}/<preset>/ and proto_out32/cross_version.txt; exit code 0 if every
preset differs only in the expected fields, else 1.
"""
import argparse
import json
import math
import os
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

PRESETS = ("reference", "cpga", "afga", "ssga", "specpga")
EXPECTED = {"model_version", "verified", "warnings", "time_s", "wall_time_s", "config.run.out", "rows.time_s",
            "stats.time_s.mean", "stats.time_s.std", "stats.time_s.min", "stats.time_s.max"}
EXPECTED_M31 = {"git_commit", "time_s", "config.run.out", "config.run.seeds", "config.run.workers", "warnings"}
TB = {"200": ["proto/with_toybwr.py", "proto/tb200", "gatool"], "210": ["-m", "gatool"]}


def diff(a, b, path=""):
    """List of (path, a, b) where a and b differ: exact values and JSON types; two NaN are equal."""
    if isinstance(a, dict) and isinstance(b, dict):
        out = []
        for k in sorted(set(a) | set(b), key=str):
            p = f"{path}.{k}" if path else str(k)
            if k not in a or k not in b:
                out.append((p, a.get(k, "<missing>"), b.get(k, "<missing>")))
            else:
                out += diff(a[k], b[k], p)
        return out
    if isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            return [(path, f"<{len(a)} items>", f"<{len(b)} items>")]
        out = []
        for i, (x, y) in enumerate(zip(a, b)):
            out += diff(x, y, f"{path}[{i}]")
        return out
    if type(a) is not type(b):
        return [(path, a, b)]
    if isinstance(a, float) and math.isnan(a) and math.isnan(b):
        return []
    return [] if a == b else [(path, a, b)]


def generic(path):
    """A differing field's path with list indexes removed (rows[0].time_s -> rows.time_s)."""
    import re
    return re.sub(r"\[\d+\]", "", path)


def warnings_ok(w0, w1, code, must):
    """True if two warning lists ([code, text] pairs) are equal once the warnings of ``code`` are left
    out, and every left-out text of the second list contains ``must``."""
    def rest(w):
        return [x for x in w if x[0] != code]
    return rest(w0) == rest(w1) and all(must in x[1] for x in w1 if x[0] == code)


def count_leaves(x):
    """Number of scalar leaves of a JSON value."""
    if isinstance(x, dict):
        return sum(count_leaves(v) for v in x.values())
    if isinstance(x, list):
        return sum(count_leaves(v) for v in x)
    return 1


def run_one(job):
    """Run one preset on one toybwr version.  Returns (version, preset, exit code, seconds, stderr tail)."""
    ver, preset = job
    out = os.path.join("proto_out32", "xv", ver, preset)
    shutil.rmtree(out, ignore_errors=True)
    cmd = [sys.executable] + TB[ver] + ["run", "--preset", preset, "--seeds", "0", "--out", out]
    t0 = time.perf_counter()
    p = subprocess.run(cmd, capture_output=True, text=True)
    return ver, preset, p.returncode, time.perf_counter() - t0, p.stderr.strip()[-300:]


def load(path):
    """JSON file contents."""
    with open(path) as f:
        return json.load(f)


def main():
    """Run (unless --skip-runs) and compare.  Returns the exit code."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=2)
    ap.add_argument("--skip-runs", action="store_true")
    a = ap.parse_args()
    L = []
    if not a.skip_runs:
        jobs = [(v, p) for p in PRESETS for v in ("200", "210")]
        with ThreadPoolExecutor(a.jobs) as ex:
            for ver, preset, rc, secs, err in ex.map(run_one, jobs):
                L.append(f"run {preset:9s} on toybwr {ver}: exit {rc}, {secs:.0f} s" + (f"  {err}" if rc else ""))
    ok_all = True
    L.append("")
    for preset in PRESETS:
        r0 = load(f"proto_out32/xv/200/{preset}/run_seed0.json")
        r1 = load(f"proto_out32/xv/210/{preset}/run_seed0.json")
        s0 = load(f"proto_out32/xv/200/{preset}/summary.json")
        s1 = load(f"proto_out32/xv/210/{preset}/summary.json")
        d_run, d_sum = diff(r0, r1), diff(s0, s1)
        fields = sorted({generic(p) for p, _, _ in d_run + d_sum})
        unexpected = [f for f in fields if f not in EXPECTED]
        # the W1 warning names the 2.1.0 identifier; every other warning must be the same
        w_ok = all(warnings_ok(x["warnings"], y["warnings"], "W1", r1["model_version"]) for x, y in ((r0, r1), (s0, s1)))
        if not w_ok:
            unexpected.append("warnings (other than W1)")
        identical = not unexpected
        ok_all &= identical
        L.append(f"{preset}: run file {count_leaves(r0)} leaves, {len(d_run)} differ; summary {count_leaves(s0)} "
                 f"leaves, {len(d_sum)} differ; differing fields {fields}; "
                 f"{'BIT-IDENTICAL apart from the expected fields' if identical else 'DIFFERENT: ' + str(unexpected)}")
        for p, x, y in d_run:
            if p in ("model_version", "verified"):
                L.append(f"    {p}: 2.0.0 {x!r} | 2.1.0 {y!r}")
        L.append(f"    W1 on 2.1.0 only: {[w[1] for w in r1['warnings'] if w[0] == 'W1']}")
        rf = r0["fittest"]
        L.append(f"    seed 0 fittest: F_ref {rf['F_ref']!r}, EFPD {rf['L_efpd']!r}, fresh {rf['n_fresh_by_type']}")
    L.append("")
    for preset in ("cpga", "specpga"):
        a31, a32 = load(f"proto_out/nd/{preset}/run_seed0.json"), load(f"proto_out32/xv/200/{preset}/run_seed0.json")
        d = diff(a31, a32)
        fields = sorted({generic(p) for p, _, _ in d})
        good = set(fields) <= EXPECTED_M31 and warnings_ok(a31["warnings"], a32["warnings"], "W4", "1 seed(s)")
        ok_all &= good
        L.append(f"M3.1 code vs M3.2 code on toybwr 2.0.0, {preset} seed 0: differing fields {fields} "
                 f"({'as expected' if good else 'UNEXPECTED'})")
    L.append(f"\nRESULT: {'every preset bit-identical across versions apart from the expected fields' if ok_all else 'differences found'}")
    text = "\n".join(L) + "\n"
    print(text)
    with open("proto_out32/cross_version.txt", "w") as f:
        f.write(text)
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
```

Output (`proto_out32/cross_version.txt`; the run lines come from the driver's run, the comparison from `--skip-runs` after the script change of `b90d6fa`; the first comparison's log is `proto_out32/logs/cross_version.log`):

```text
run reference on toybwr 200: exit 0, 80 s
run reference on toybwr 210: exit 0, 83 s
run cpga      on toybwr 200: exit 0, 108 s
run cpga      on toybwr 210: exit 0, 115 s
run afga      on toybwr 200: exit 0, 77 s
run afga      on toybwr 210: exit 0, 77 s
run ssga      on toybwr 200: exit 0, 66 s
run ssga      on toybwr 210: exit 0, 66 s
run specpga   on toybwr 200: exit 0, 125 s
run specpga   on toybwr 210: exit 0, 118 s

reference: run file 2902 leaves, 5 differ; summary 189 leaves, 8 differ; differing fields ['config.run.out', 'model_version', 'rows.time_s', 'stats.time_s.max', 'stats.time_s.mean', 'stats.time_s.min', 'time_s', 'verified', 'wall_time_s', 'warnings']; BIT-IDENTICAL apart from the expected fields
    model_version: 2.0.0 'bwr-toy-2.0.0+data.4b40e548443b' | 2.1.0 'bwr-toy-2.1.0+data.2516412fdf24'
    verified: 2.0.0 True | 2.1.0 False
    W1 on 2.1.0 only: ['ref has no stored results on this core (bwr-toy-2.1.0+data.2516412fdf24)']
    seed 0 fittest: F_ref 798.835458033893, EFPD 429.20509127913976, fresh {'A': 10, 'B': 10}
cpga: run file 3903 leaves, 5 differ; summary 189 leaves, 8 differ; differing fields ['config.run.out', 'model_version', 'rows.time_s', 'stats.time_s.max', 'stats.time_s.mean', 'stats.time_s.min', 'time_s', 'verified', 'wall_time_s', 'warnings']; BIT-IDENTICAL apart from the expected fields
    model_version: 2.0.0 'bwr-toy-2.0.0+data.4b40e548443b' | 2.1.0 'bwr-toy-2.1.0+data.2516412fdf24'
    verified: 2.0.0 True | 2.1.0 False
    W1 on 2.1.0 only: ['cp has no stored results on this core (bwr-toy-2.1.0+data.2516412fdf24)']
    seed 0 fittest: F_ref 799.1636670308743, EFPD 511.376316605284, fresh {'A': 11, 'B': 10}
afga: run file 2902 leaves, 5 differ; summary 189 leaves, 8 differ; differing fields ['config.run.out', 'model_version', 'rows.time_s', 'stats.time_s.max', 'stats.time_s.mean', 'stats.time_s.min', 'time_s', 'verified', 'wall_time_s', 'warnings']; BIT-IDENTICAL apart from the expected fields
    model_version: 2.0.0 'bwr-toy-2.0.0+data.4b40e548443b' | 2.1.0 'bwr-toy-2.1.0+data.2516412fdf24'
    verified: 2.0.0 True | 2.1.0 False
    W1 on 2.1.0 only: ['af has no stored results on this core (bwr-toy-2.1.0+data.2516412fdf24)']
    seed 0 fittest: F_ref 798.8345598504263, EFPD 431.2135716378561, fresh {'A': 9, 'B': 11}
ssga: run file 3284 leaves, 5 differ; summary 194 leaves, 8 differ; differing fields ['config.run.out', 'model_version', 'rows.time_s', 'stats.time_s.max', 'stats.time_s.mean', 'stats.time_s.min', 'time_s', 'verified', 'wall_time_s', 'warnings']; BIT-IDENTICAL apart from the expected fields
    model_version: 2.0.0 'bwr-toy-2.0.0+data.4b40e548443b' | 2.1.0 'bwr-toy-2.1.0+data.2516412fdf24'
    verified: 2.0.0 True | 2.1.0 False
    W1 on 2.1.0 only: ['ss has no stored results on this core (bwr-toy-2.1.0+data.2516412fdf24)']
    seed 0 fittest: F_ref 799.8009373432229, EFPD 520.7689560518959, fresh {'A': 14, 'B': 6}
specpga: run file 4059 leaves, 5 differ; summary 189 leaves, 8 differ; differing fields ['config.run.out', 'model_version', 'rows.time_s', 'stats.time_s.max', 'stats.time_s.mean', 'stats.time_s.min', 'time_s', 'verified', 'wall_time_s', 'warnings']; BIT-IDENTICAL apart from the expected fields
    model_version: 2.0.0 'bwr-toy-2.0.0+data.4b40e548443b' | 2.1.0 'bwr-toy-2.1.0+data.2516412fdf24'
    verified: 2.0.0 True | 2.1.0 False
    W1 on 2.1.0 only: ['cp+spe has no stored results on this core (bwr-toy-2.1.0+data.2516412fdf24)']
    seed 0 fittest: F_ref 800.1082492489759, EFPD 824.7096741701902, fresh {'A': 22, 'B': 0}

M3.1 code vs M3.2 code on toybwr 2.0.0, cpga seed 0: differing fields ['config.run.out', 'config.run.seeds', 'config.run.workers', 'git_commit', 'time_s', 'warnings'] (as expected)
M3.1 code vs M3.2 code on toybwr 2.0.0, specpga seed 0: differing fields ['config.run.out', 'config.run.seeds', 'config.run.workers', 'git_commit', 'time_s', 'warnings'] (as expected)

RESULT: every preset bit-identical across versions apart from the expected fields
```

### Cell 8: repo tests on both versions

Code (`proto/m32_tests.sh`):

```bash
#!/usr/bin/env bash
# Repo tests of the M3.2 worktree on both toybwr versions (build/calcs/fuel_selection_smoke.md, Cell 8).
# Run from the worktree root:  bash proto/m32_tests.sh      (about 5 minutes, one process)
# 2.1.0: the worktree as it is (toybwr = link to the read-only 2.1.0 checkout).
# 2.0.0: a copy of the committed tree (git archive HEAD) in /tmp/m32_t200 with proto/tb200/toybwr put back
#        as toybwr; pytest puts the tree root first on sys.path, so the launcher proto/with_toybwr.py
#        cannot be used for the tests.
set -uo pipefail
export PYTHONDONTWRITEBYTECODE=1
mkdir -p proto_out32_tests
PYTHONPATH="$PWD" python3 -m pytest -q -p no:cacheprovider tests > proto_out32_tests/tests_toybwr210.txt 2>&1
tail -1 proto_out32_tests/tests_toybwr210.txt
rm -rf /tmp/m32_t200 && mkdir -p /tmp/m32_t200
git archive HEAD | tar -x -C /tmp/m32_t200 2>/dev/null
rm -f /tmp/m32_t200/toybwr && cp -r proto/tb200/toybwr /tmp/m32_t200/toybwr && rm -rf /tmp/m32_t200/proto/tb200
(cd /tmp/m32_t200 && PYTHONPATH=/tmp/m32_t200 python3 -m pytest -q -p no:cacheprovider tests) \
    > proto_out32_tests/tests_toybwr200.txt 2>&1
tail -1 proto_out32_tests/tests_toybwr200.txt
```

Output (last line of each log, and the failing test files on 2.1.0):

```text
2.0.0: 341 passed, 4 skipped in 145.44s (0:02:25)
2.1.0: 20 failed, 303 passed, 4 skipped, 18 errors in 140.73s (0:02:20)
    1  tests/gatool/test_validation.py
   13  tests/test_bwr_toy_adapter.py
    4  tests/test_bwr_toy_data_copies.py
   19  tests/test_bwr_toy_regression.py
    1  tests/test_cpga_usage_shim.py
```

### Cell 9: the driver

Code (`proto/m32_rerun_all.sh`):

```bash
#!/usr/bin/env bash
# Clean rerun of every M3.2 calculation (build/calcs/fuel_selection_smoke.md).  Run from the worktree root:
#   nohup bash proto/m32_rerun_all.sh > m32_rerun.log 2>&1 &      (about 1 hour on 2 cores)
# Uses at most 2 worker processes.  Writes proto_out32/ (removed first).  toybwr: the worktree's link
# to the read-only 2.1.0 checkout; proto/tb200/toybwr (2.0.0) only through proto/with_toybwr.py.
set -euo pipefail
export PYTHONPATH="$PWD" PYTHONDONTWRITEBYTECODE=1
rm -rf proto_out32
mkdir -p proto_out32/logs
echo "== 0. toybwr versions"
git -C "$(readlink -f toybwr)/.." rev-parse HEAD | tee proto_out32/toybwr_210_commit.txt
git -C "$(readlink -f toybwr)/.." status --porcelain | tee -a proto_out32/toybwr_210_commit.txt
python3 -c "import toybwr; print('worktree toybwr', toybwr.__version__, toybwr.__file__)" | tee -a proto_out32/toybwr_210_commit.txt
python3 proto/with_toybwr.py proto/tb200 toybwr --version | tee -a proto_out32/toybwr_210_commit.txt
echo "== 1. interface checks"
python3 proto/m32_interface.py | tee proto_out32/interface.txt
echo "== 2. the 12 combinations, short, subsets S1 and S2"
python3 proto/m32_selection_runs.py --mode short --subset S1 --jobs 2 > proto_out32/logs/sel_short_S1.log
python3 proto/m32_selection_runs.py --mode short --subset S2 --jobs 2 > proto_out32/logs/sel_short_S2.log
echo "== 3. generation-0 cap shares"
python3 proto/m32_cap_share.py | tee proto_out32/cap_share.txt
echo "== 4. the 12 combinations, full length, subsets S1 and S2"
python3 proto/m32_selection_runs.py --mode full --subset S1 --jobs 2 > proto_out32/logs/sel_full_S1.log
python3 proto/m32_selection_runs.py --mode full --subset S2 --jobs 2 > proto_out32/logs/sel_full_S2.log
echo "== 5. presets, seed 0, toybwr 2.0.0 against 2.1.0"
python3 proto/m32_cross_version.py --jobs 2 > proto_out32/logs/cross_version.log || echo "cross-version: exit $?"
echo "== 6. reported-design cap shares (all runs)"
python3 proto/m32_cap_share.py --reported | tee proto_out32/cap_share_reported.txt
echo "== done"
```

## 7. Results

**toybwr commit.** All 2.1.0 results are from `2a4b439ff3c9555a0ef32616fb3c300f0b7ad314`; the checkout's `git status` is clean after every run.

**2.1.0 interface (Cell 3), all 23 checks pass.**
- The descriptor fields are `enrichment_wt_pct`, `gd2o3_wt_pct`, `n_gd_rods`, in that order in each fuel type, as M3.1 assumed (`DATA_DESCRIPTORS`). `gd2o3_wt_pct` is null for A and B only.
- Default problem: the descriptor table is `enrichment_wt_pct`, `n_gd_rods` (Gd2O3 dropped as null), A (4.2, 8), B (3.6, 5): the order (U-235, Gd rods) and the values of the tool's own `[fuel]` table. So M3.1's condition (F-0008 item 2) holds on the real file.
- Under S1 and S2, `n_gd_rods` is 12 for every type and is dropped (F-0003 option 1); the gene keeps (wt% U-235, wt% Gd2O3), bounds (4.5, 4.9) and (2, 8) for S1, (4.2, 4.4) and (2, 8) for S2. {A, E42G2, E42G4} is refused (E12, E42G2 and E42G4 indistinguishable); a one-type selection is refused (E12, prototype).
- The regions and the CP reference state (EOC exposures, k-inf, ages, cycle-1 results) of an S1 run are equal to the default problem's.
- Window 684.7826 EFPD and cap 880.4348 EFPD on all three cores; the computed cap equals toybwr's `L_efpd` of the 560 and 764 reference patterns within 1e-6 EFPD. A selection does not change the window at 2a4b439 (`n_steps` 7, `dE` 2.5 GWd/t), so the open toybwr F-0561 (a longer window under a selection) is not in this commit.

**The 12 combinations on the Gd-only subset S1 (Cell 5): 12 of 12 run and pass every check, short and full.** Every run file carries the selected identifier `bwr-toy-2.1.0+data.2516412fdf24.types.6a352d9af89a`, one fresh count per model type (A and B always 0), and only selected types fresh. All 20 selected types appear fresh in at least one reported design. Fresh count per type of the reported design, short runs:

| Combination | 45G2 | 45G4 | 45G6 | 45G8 | 46G2 | 46G4 | 46G6 | 46G8 | 47G2 | 47G4 | 47G6 | 47G8 | 48G2 | 48G4 | 48G6 | 48G8 | 49G2 | 49G4 | 49G6 | 49G8 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `ref` | 0 | 2 | 0 | 2 | 0 | 2 | 0 | 2 | 1 | 1 | 1 | 1 | 0 | 1 | 3 | 1 | 2 | 0 | 0 | 1 | 20 |
| `cp` | 0 | 1 | 3 | 0 | 0 | 2 | 2 | 0 | 1 | 2 | 3 | 0 | 1 | 1 | 2 | 1 | 2 | 0 | 0 | 0 | 21 |
| `af` | 0 | 2 | 0 | 1 | 0 | 3 | 0 | 2 | 0 | 1 | 1 | 1 | 0 | 1 | 3 | 1 | 2 | 1 | 1 | 0 | 20 |
| `ss` | 2 | 1 | 0 | 1 | 1 | 0 | 2 | 1 | 0 | 2 | 0 | 1 | 1 | 2 | 0 | 1 | 4 | 0 | 0 | 1 | 20 |
| `cp+spe` | 11 | 2 | 0 | 0 | 4 | 0 | 0 | 0 | 1 | 2 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 |
| `cp+af` | 0 | 1 | 3 | 0 | 0 | 2 | 2 | 0 | 1 | 2 | 3 | 0 | 1 | 1 | 2 | 1 | 2 | 0 | 0 | 0 | 21 |
| `cp+ss` | 0 | 0 | 0 | 0 | 0 | 3 | 1 | 0 | 2 | 2 | 3 | 1 | 1 | 3 | 1 | 2 | 1 | 0 | 0 | 1 | 21 |
| `af+ss` | 2 | 1 | 0 | 1 | 1 | 0 | 2 | 1 | 0 | 2 | 0 | 1 | 1 | 2 | 0 | 1 | 4 | 0 | 0 | 1 | 20 |
| `cp+af+ss` | 0 | 0 | 1 | 2 | 0 | 3 | 0 | 2 | 1 | 1 | 2 | 1 | 1 | 2 | 1 | 2 | 1 | 0 | 1 | 0 | 21 |
| `cp+af+spe` | 11 | 2 | 0 | 0 | 4 | 0 | 0 | 0 | 1 | 2 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 |
| `cp+ss+spe` | 7 | 4 | 0 | 0 | 8 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 |
| `cp+af+ss+spe` | 21 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 |

The full-length S1 table, and both S2 tables (12 of 12 pass), are in Cell 5. With SPE, the fresh genes stay at the frozen design (E45G2 or E42G2) until the debut, so those runs load mostly the first types.

**Share at the EFPD cap (F-0002), 240 core, cap 880.4348 EFPD.**

| Problem | Generation 0, ref genome (300) | Generation 0, CP (300) | Reported designs, short (12) | Reported designs, full (12) |
|---|---|---|---|---|
| Default A/B | 0 % (0 beyond window) | 0 % (1.0 % beyond window) | — | 0 of 5 presets (1 beyond window: specpga, 824.71 EFPD) |
| S1 (4.5 to 4.9 wt%, Gd) | **92.0 %** (100 % beyond window) | **99.3 %** (100 % beyond window) | 0 of 12 (12 beyond window) | **9 of 12** |
| S2 (4.2 to 4.4 wt%, Gd) | 2.3 % (38.0 % beyond window) | 7.7 % (84.7 % beyond window) | 0 of 12 (6 beyond window) | **8 of 12** |

The short runs have 2 cycles, so their last cycle still holds reference-pattern bundles from the default problem; that is why none reaches the cap. In the full runs, every non-SPE combination's reported design is at the cap on both subsets (plus `cp+spe` on S1). All 17 capped designs have EFPD 880.4348. The 16 capped non-SPE designs (8 on S1, 8 on S2) have F_ref from 801.1767 (S2 `af`) to 801.2195 (S1 `ref`). The S1 `cp+spe` design is also at the cap, but with F_ref 357.07: its fitness is heavily penalized while its EFPD is only the cap. Raised as F-0018 (major).

**Cross-version identity, default problem, seed 0 (Cell 7).**

| Preset | Run-file leaves | Differing fields | Bit-identical apart from the identifier? | Seed-0 fittest F_ref / EFPD / fresh A, B |
|---|---|---|---|---|
| reference | 2902 | `model_version`, `verified`, `warnings` (W1), `time_s`, `config.run.out` | **yes** | 798.8355 / 429.21 / 10, 10 |
| cpga | 3903 | same five | **yes** | 799.1637 / 511.38 / 11, 10 |
| afga | 2902 | same five | **yes** | 798.8346 / 431.21 / 9, 11 |
| ssga | 3284 | same five | **yes** | 799.8009 / 520.77 / 14, 6 |
| specpga | 4059 | same five | **yes** | 800.1082 / 824.71 / 22, 0 |

The summaries differ in the same fields plus the wall-time statistics (`rows.time_s`, `stats.time_s`, `wall_time_s`). `verified` (True on 2.0.0, False on 2.1.0) and the extra W1 warning on 2.1.0 ("has no stored results on this core (bwr-toy-2.1.0+data.2516412fdf24)") come only from comparing the identifier with the constant 2.0.0 one (F-0020). Every number is the same. The cpga and specpga seed-0 values equal M3.1's (CALC-M3.1-ND-GENE, Section 7), and the M3.2 code's 2.0.0 run files equal M3.1's apart from the commit, the wall time, the output folder and the seed list.

**Tests (Cell 8).** toybwr 2.0.0: 341 passed, 4 skipped (as M3.1). toybwr 2.1.0: 303 passed, 4 skipped, 20 failed, 18 errors, all in tests pinned to 2.0.0 (regression baseline, `ssga/data` copies, version strings, gatool's W1 on the defaults); listed in F-0020.

**Sanity checks.**
- The interface script's check of the cap against toybwr's own `L_efpd` (560 and 764 reference patterns) passes, so the cap test measures toybwr's cap.
- The selected model's burned entries equal the default model's (type names, exposures, order), so the reference genome's cycle-1 supply is the same as on the default problem.
- Reported designs of capped runs show EFPD exactly 880.4347826086956, the cap.

## 8. Conclusions

- **The assumption holds.** The fuel selection works on the real toybwr 2.1.0 interface through `ToyBWR(path, fresh_types=...)`. All 12 valid combinations run on the Gd-only subset S1 (and on S2), short and full, with one fresh count per type, only selected types loaded fresh, and every check passed. The regions and the CP reference state come from the default model; descriptors null for a selected type are dropped; F-0003 option 1 works (n_gd_rods dropped for every Gd-only subset; indistinguishable types refused).
- **F-0001 option 2 (early look): every preset is bit-identical on 2.0.0 and 2.1.0 for seed 0**, apart from the model identifier and the two fields gatool derives from it (`verified`, W1). The descriptor order (U-235, Gd rods) holds on the 2.1.0 file.
- **F-0002: the cap is a real problem for the fuel library.** Under S1 nearly every random loading is at the cap, and under both S1 and S2 the GA drives the reported design to the cap in 8 or 9 of 12 combinations. At 2a4b439 a selection keeps the default window. Until toybwr lengthens the window (its F-0561) or the selection is chosen to stay inside it, fuel-library results would report EFPD as a bound (F-0018).
- I recommend **proceed** with M4.2 on this design, with three conditions: settle F-0018 before any fuel-selection run of M4.5; settle W1 and the `verified` flag for 2.1.0 (F-0020); and settle the one-type case for both genomes (F-0003, F-0019).

## 9. How to reproduce

Environment: Linux, Python 3.13.18, numpy 2.5.3, pytest 9.1.1; 4 cores, at most 2 worker processes used. No Jupyter.

```bash
$ git -C /home/user/GeneticAlgorithms worktree add --detach /home/user/gatool-proto/toybwr-2.1.0 2a4b439   # once
$ cd /home/user/gatool-proto/m3.2            # branch proto/m3.2 (local, not pushed), head c2f3d14 or later
$ nohup bash proto/m32_rerun_all.sh > m32_rerun.log 2>&1 &     # about 60 minutes; poll with: tail m32_rerun.log
$ bash proto/m32_tests.sh                                       # about 5 minutes
```

Expected: `0 failed checks` in `proto_out32/interface.txt`; `passed 12 of 12` at the end of each `proto_out32/sel_*.txt`; the shares above in `proto_out32/cap_share*.txt` (generation 0 is deterministic; the full runs are too, for the same code and seeds); `RESULT: every preset bit-identical across versions apart from the expected fields` in `proto_out32/cross_version.txt`; the test counts of Cell 8. Wall times and the git commit in the run files will differ. The toybwr link in the worktree is absolute: the 2.1.0 checkout must be at `/home/user/gatool-proto/toybwr-2.1.0`.
