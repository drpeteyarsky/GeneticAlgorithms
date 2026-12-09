---
id: CALC-EXTRAP-EXPOSURE
type: calc-notebook
author_role: engineer
milestone: M3.4
version: 1
status: draft
owner: team
inputs: [F-0053, SPEC-TECH v4 Sections 1 (fact 3), 6, 8, plan v5 (M3.4), NOTE-TOYBWR-220, gatool commit 3cfbf1c (M4.1c) with toybwr 2.1.0, results/ of the five presets]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, liaison]
---
# Calculation notebook: exposure of the presets to toybwr 2.2.0's extrapolation

Format: Markdown with fenced code blocks and the C13 sections (Jupyter is not installed; plan v5).

## 1. Header

| Field | Value |
|---|---|
| id | CALC-EXTRAP-EXPOSURE (`build/calcs/extrapolation_exposure.md`) |
| purpose | Count, per preset and stored seed on the 240 core's default problem, the model evaluations whose cycle length is past the depletion window and those at the cap, on toybwr 2.1.0; the same for one short `ref` and `cp` run on the 560 and 764 cores (for information) |
| supports | F-0053; plan v5 milestone M3.4; technical v4 Section 6 item 5 and Section 8 steps 2 (c) and 3 (the seeds of the F-0001 identity check) |
| author | Engineer, dispatch D-0004 |
| version | 1 |
| change note | First version. |

## 2. Purpose

Can toybwr 2.2.0's linear extrapolation of the cycle length change any of the five presets' runs on the 240 core? At toybwr 2.1.0 a cycle length is extrapolated past the depletion window when the core is still critical at the last state (by at most two steps, the cap). Any evaluation in that state may get another cycle length under 2.2.0, and through the fitness another run. I count those evaluations in every stored seed, and I check whether any design the run keeps (reported, fittest, hall of fame) is among them.

## 3. Inputs and sources

| Name | Value | Units | Source | Why chosen |
|---|---|---|---|---|
| gatool and toybwr code | commit 3cfbf1c (M4.1c), toybwr `MODEL_VERSION` 2.1.0, detached worktree `/home/user/gatool-proto/m3.4` | – | task D-0004 M3.4 | the commit the team builds on; toybwr 2.1.0 is the repo's version there |
| Presets and stored seeds | `reference` (seeds 0 to 9), `cpga` (0 to 9), `afga` (0 to 4), `ssga` (0 to 9), `specpga` (0 to 9) | – | `gatool/settings.py` `PRESETS`, `VERIFIED_240` | every stored seed (task) |
| Stored runs compared | `results/ssga-bwr/reference-ga`, `results/cpga` (0 to 4), `results/specpga/cpga-seeds5-9` (5 to 9), `results/afga`, `results/ssga-bwr` (record `final`), `results/specpga` | – | repo `results/` | the stored runs of the presets' seeds |
| 240 core identifier | `bwr-toy-2.1.0+data.2516412fdf24` | – | Section 7, cell R2 | – |
| Window | `m.n_steps * m.dE * m.efpd_per_gwdt` = 7 × 2.5 × 39.130435 = 684.782609 on all three cores | EFPD | technical v4 Section 6 item 1; Section 7, cell R2 | read from the model, not a constant |
| Cap | `(m.n_steps + 2) * m.dE * m.efpd_per_gwdt` = 880.434783 on all three cores | EFPD | technical v4 Section 1 fact 3, Section 6 item 3 | toybwr 2.1.0's documented rule |
| Cap tolerance | 1e-6 | EFPD | task text; technical v4 Section 6 item 3 | as specified |
| `m.k_target` | 1.0 on all three cores | – | Section 7, cell R2 | – |
| Short runs on 560 and 764 | `reference` and `cpga`, seed 0, `ga.n_gen` = 10 (75 per generation as default) | – | task ("one short run … for information") | about 1.5 to 3 minutes each |
| toybwr 2.2.0 change | rows below the 2.1.0 cap stay bit-identical; `L_efpd` uncapped; only rows at the cap move | – | NOTE-TOYBWR-220 (code not landed) | used only to interpret the counts, Section 8 |

## 4. Assumptions and limitations

1. **The k-eff test is toybwr's own condition.** A cycle length is past the window when the last-state hot all-rods-out k-eff is at or above `m.k_target` (case "end" of `ToyBWR._cycle_length`). I cross-check it on every evaluation against `L_efpd >= window` (column "disagree"; 0 everywhere).
2. **One evaluation is one row of a model batch** (one loading in one cycle). A design is evaluated over 8 cycles (`ga.n_cycles`), so one design gives 8 rows (`reference`, `afga`, `ssga`) or 7 rows (`cpga`, `specpga`, whose cycle 1 is the core's reference pattern, depleted once per run). The counts also hold the report's re-evaluations of the reported and fittest designs alone, and the reference genome's own evaluations.
3. **Which cycle matters.** Only the last scored cycle's `L_efpd` enters the fitness (`eoc` term). An earlier cycle passes on only its exposures at the target (`E_target`), which do not use the cycle length (technical v4 Section 1, fact 11); its cycle length is recorded in `cyc_L_efpd`, one of the fields the stored-result comparison and the F-0001 identity check compare.
4. **The wrapper changes nothing.** It calls `ToyBWR._evaluate_loading` unchanged and only reads the result; two other wrappers only record which cycle a call belongs to and keep `run_seed`'s output. Section 7, cell R3 shows every reported design equal to the stored one.
5. **Threads.** The 45 runs on the 240 core ran before I added the one-BLAS-thread setting to the script (the script imported numpy before gatool, so gatool's `OMP_NUM_THREADS=1` default came too late). I reran `reference` and `specpga` seed 0 with the final script: every count is equal (cell R5), and the full rerun of all 49 jobs gives the same counts (cell R6).
6. **Not covered:** toybwr 2.2.0 itself (its code has not landed); fuel selections (M3.2b covered S1 and S2); seeds that are not stored.

## 5. Method

1. For each job (configuration, core, seed), run gatool's own `gatool.run` for one seed with one worker, in one process, with three read-only wrappers installed first:
   - around `toybwr.model.ToyBWR._evaluate_loading` (both `evaluate_loading` and `evaluate_patterns` call it): per row, past the window = `keff[:, -1] >= m.k_target`; at the cap = `|L_efpd − (m.n_steps + 2)·m.dE·m.efpd_per_gwdt| <= 1e-6`; disagree = past ≠ (`L_efpd >= m.n_steps·m.dE·m.efpd_per_gwdt`); reference-pattern rows (fuel types and exposures equal to the data file's reference pattern);
   - around `ssga.reference_ga.evaluate_population` and `ssga.cpga.evaluate_population`: the cycle index of each model call, so that rows of the last scored cycle are counted apart;
   - around `gatool.loop.run_seed`: keeps the reported, fittest and hall-of-fame designs, whose per-cycle `cyc_L_efpd` I then flag (0 inside the window, 1 past it, 2 at the cap).
2. Check that the wrapped runs are the stored runs: the reported design of each seed against the stored design (cell R3), and the full BN-M4.1 comparison for `cpga` seed 0 (cell R4).
3. Tabulate the counts per configuration and seed (cell R1), and the reference pattern of each core (cell R2).

## 6. Code

### 6.1 The counting wrapper (`/home/user/gatool-proto/m3.4-work/count_extrap.py`)

It runs one seed with the wrappers of Method item 1 and writes `count_seed<k>.json` next to gatool's own run files.

```python
"""Count, per toy-model evaluation, cycle lengths past the depletion window and at the cap (M3.4, F-0053).

Runs one seed of one gatool configuration in this process, with a read-only wrapper around
``toybwr.model.ToyBWR._evaluate_loading`` (the one core that both ``evaluate_loading`` and
``evaluate_patterns`` call).  The wrapper calls the original and only reads its result, so no number
changes; the run files are written by gatool as usual.

Per evaluated loading (one row of a batch) it counts:
  * past the window: last-state hot all-rods-out k-eff ``keff[:, -1] >= m.k_target`` (the condition of
    case "end" of ``ToyBWR._cycle_length``, under which 2.1.0 extrapolates and 2.2.0 will extrapolate);
  * at the cap: ``|L_efpd - (m.n_steps + 2) * m.dE * m.efpd_per_gwdt| <= 1e-6`` EFPD;
  * a cross-check: ``L_efpd >= m.n_steps * m.dE * m.efpd_per_gwdt`` must agree with the k-eff test
    on every row (it lets the per-design test below use the recorded per-cycle cycle lengths).

It also counts the rows that are the core's reference pattern and the rows of the last scored cycle
(the only cycle whose cycle length enters the fitness).  Per design kept by the GA (reported,
fittest, every hall-of-fame member) it flags each cycle's recorded ``cyc_L_efpd``: 0 inside the
window, 1 at or past the window, 2 at the cap.

Usage (the worktree is the gatool commit under test; run with ``python3 -I``):
    python3 -I count_extrap.py <worktree> <preset or variant> <core> <seed> <out_dir> [n_gen]
Writes <out_dir>/run_seed<k>.json (gatool's) and <out_dir>/count_seed<k>.json (this script's).
Raises whatever gatool or the model raise; exits 1 if gatool reports a failed seed.
"""
import json
import os
import sys
import time

# one BLAS thread per process, set before numpy loads (gatool sets the same defaults on import, but this
# script imports toybwr first); keeps the job within its worker budget
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")


def main(argv):
    """Run one seed with the counting wrapper and write the counts.

    Args:
        argv: [worktree, preset-or-variant, core, seed, out_dir] and optionally n_gen (a short run).

    Returns:
        Process exit code: 0 on success, 1 if the seed failed in gatool.
    """
    wt, name, core, seed, od = argv[:5]
    n_gen = int(argv[5]) if len(argv) > 5 else None
    core, seed = int(core), int(seed)
    sys.path.insert(0, wt)                       # import gatool, ssga and toybwr from the worktree only
    import numpy as np
    import toybwr.model as TM
    import gatool
    import gatool.loop as GL
    from gatool.settings import PRESETS

    rows = dict(n_calls=0, n_rows=0, n_past=0, n_cap=0, n_disagree=0, n_ref_rows=0, n_past_ref=0, n_cap_ref=0,
                n_last_rows=0, n_past_last=0, n_cap_last=0, max_keff_last_minus_target=-np.inf,
                max_L_minus_window_efpd=-np.inf, windows=set(), caps=set())
    orig = TM.ToyBWR._evaluate_loading

    def counted(self, t, E0, fresh, cost, n_fresh):
        """Call the original core unchanged, then count its rows (reads the result only)."""
        r = orig(self, t, E0, fresh, cost, n_fresh)
        keff, L = r["keff"], r["L_efpd"]
        win = self.n_steps * self.dE * self.efpd_per_gwdt
        cap = (self.n_steps + 2) * self.dE * self.efpd_per_gwdt
        past = keff[:, -1] >= self.k_target
        rows["n_calls"] += 1
        rows["n_rows"] += len(L)
        rows["n_past"] += int(past.sum())
        rows["n_cap"] += int((np.abs(L - cap) <= 1e-6).sum())
        rows["n_disagree"] += int((past != (L >= win)).sum())
        # rows that are the core's reference pattern (data-file loading), told apart from GA designs
        ref = self.reference_pattern
        is_ref = (np.all(t == self.cand_type[ref], axis=1) & np.all(E0 == self.cand_E0[ref], axis=1)
                  if ref is not None else np.zeros(len(L), bool))
        rows["n_ref_rows"] += int(is_ref.sum())
        rows["n_past_ref"] += int((past & is_ref).sum())
        rows["n_cap_ref"] += int(((np.abs(L - cap) <= 1e-6) & is_ref).sum())
        # rows of the last scored cycle of an evaluate_population call: the only cycle whose L_efpd
        # enters the fitness (eoc); earlier cycles pass on only their exposures at the target
        if cyc["n"] is not None:
            last = cyc["k"] == cyc["n"] - 1
            cyc["k"] += 1
            if last:
                rows["n_last_rows"] += len(L)
                rows["n_past_last"] += int(past.sum())
                rows["n_cap_last"] += int((np.abs(L - cap) <= 1e-6).sum())
        rows["max_keff_last_minus_target"] = max(rows["max_keff_last_minus_target"],
                                                 float((keff[:, -1] - self.k_target).max()))
        rows["max_L_minus_window_efpd"] = max(rows["max_L_minus_window_efpd"], float((L - win).max()))
        rows["windows"].add(round(win, 6))
        rows["caps"].add(round(cap, 6))
        return r

    TM.ToyBWR._evaluate_loading = counted

    import ssga.reference_ga as R
    import ssga.cpga as C
    cyc = dict(n=None, k=0)

    def tracking(orig_ep, first):
        """Wrap an evaluate_population so the model wrapper knows each call's cycle index.

        ``first`` is the cycle index of its first model call: 0 in reference_ga, 1 in cpga (cycle 0
        is the reference pattern, depleted once in CLayout)."""
        def ep(*a, **kw):
            n = a[2] if len(a) > 2 else kw.get("n_cycles", R.N_CYCLES)
            cyc.update(n=n, k=first)
            try:
                return orig_ep(*a, **kw)
            finally:
                cyc.update(n=None, k=0)
        return ep

    # the Evaluators and gatool.genomes look these up as module attributes at call time
    R.evaluate_population = tracking(R.evaluate_population, 0)
    C.evaluate_population = tracking(C.evaluate_population, 1)

    captured = {}
    orig_run_seed = GL.run_seed

    def run_seed(cfg, model, seed, verbose=False):
        """gatool's run_seed unchanged; keeps its output to test the kept designs afterwards."""
        out = orig_run_seed(cfg, model, seed, verbose=verbose)
        captured["out"], captured["window"] = out, model.n_steps * model.dE * model.efpd_per_gwdt
        captured.update(n_steps=model.n_steps, dE=model.dE, efpd=model.efpd_per_gwdt)
        return out

    GL.run_seed = run_seed                       # runner._seed imports it from gatool.loop at call time

    sections = {"ga": {"n_gen": n_gen}} if n_gen else {}
    kw = dict(preset=name) if name in PRESETS else dict(variant=name)
    os.makedirs(od, exist_ok=True)
    t0 = time.perf_counter()
    res = gatool.run(gatool.config(core=core, seeds=[seed], run={"workers": 1, "out": od}, **kw, **sections))
    if any("error" in r for r in res):
        return 1
    out, win = captured["out"], captured["window"]

    def flagged(r):
        """Per cycle of a kept design: 0 inside the window, 1 at or past the window, 2 at the cap."""
        return [2 if abs(c - cap) <= 1e-6 else int(c >= win) for c in r["cyc_L_efpd"]]

    cap = (captured["n_steps"] + 2) * captured["dE"] * captured["efpd"]

    rec = dict(name=name, core=core, seed=seed, n_gen=n_gen, wall_s=time.perf_counter() - t0,
               n_eval=out["n_eval"], window_efpd=sorted(rows.pop("windows")), cap_efpd=sorted(rows.pop("caps")),
               **rows,
               reported_flagged=flagged(out["reported"][1]), fittest_flagged=flagged(out["fittest"][1]),
               hof_flagged=[flagged(r) for _, r in out["hof"]],
               reported_cyc_L_efpd=out["reported"][1]["cyc_L_efpd"],
               hof_cyc_L_efpd=[r["cyc_L_efpd"] for _, r in out["hof"]])
    with open(os.path.join(od, f"count_seed{seed}.json"), "w") as f:
        json.dump(rec, f, indent=1)
    print(json.dumps({k: v for k, v in rec.items() if not k.endswith("cyc_L_efpd")}))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

### 6.2 The job list (`run_all.sh`)

It runs the 49 jobs with two worker processes; a job whose count file exists is skipped, so a stopped batch resumes by seed. `rerun_all.sh` is the same script writing into `runs_rerun/`.

```bash
#!/bin/bash
# Run every M3.4 job with 2 workers; a job whose count file exists is skipped (resume by seed).
W=/home/user/gatool-proto/m3.4-work; WT=/home/user/gatool-proto/m3.4
job() {  # name core seed [n_gen]
  od=$W/runs/$1_$2${4:+_g$4}
  [ -f $od/count_seed$3.json ] && exit 0
  mkdir -p $od
  cd $WT && python3 -I $W/count_extrap.py $WT $1 $2 $3 $od $4 > $od/log_seed$3.txt 2>&1
}
export -f job; export W WT
{
  for p in cpga reference ssga specpga; do for s in 0 1 2 3 4 5 6 7 8 9; do echo "$p 240 $s"; done; done
  for s in 0 1 2 3 4; do echo "afga 240 $s"; done
  for c in 560 764; do for p in reference cpga; do echo "$p $c 0 10"; done; done
} | xargs -P 2 -L 1 bash -c 'job "$@"' _
echo ALLDONE
```

### 6.3 The table (`collect.py`)

It reads every count file and prints one table per configuration.

```python
"""Tabulate the M3.4 count files (count_seed<k>.json) per configuration and seed, as Markdown.

Usage: python3 -I collect.py <runs folder>
For each run folder (<name>_<core>[_g<n_gen>]) and seed it prints: distinct designs (n_eval), model
evaluations (rows), past the window (all, of them the reference pattern, of them in the last scored
cycle), at the cap (all, last cycle), k-eff/L_efpd disagreements, and the kept designs (reported,
fittest, hall of fame) by their cycles at the cap ('cap c3') and past the window below the cap
('past c1,4'), else '-' (cycle 1 of a CP design is the core's reference pattern).
Then a total row per folder.
"""
import glob
import json
import os
import sys


def worst(flags):
    """Short label of one kept design's per-cycle flags (0 inside, 1 past the window, 2 at the cap):
    'cap cI' lists the cycles at the cap, 'past cJ' the other cycles past the window, '-' none."""
    def cyc(v):
        return ",".join(str(i + 1) for i, f in enumerate(flags) if f == v)
    parts = (["cap c" + cyc(2)] if 2 in flags else []) + (["past c" + cyc(1)] if 1 in flags else [])
    return " ".join(parts) or "-"


def main(root):
    """Print one Markdown table per run folder under ``root``."""
    keys = ("n_eval", "n_rows", "n_past", "n_past_ref", "n_past_last", "n_cap", "n_cap_last", "n_disagree")
    for d in sorted(glob.glob(os.path.join(root, "*"))):
        files = sorted(glob.glob(os.path.join(d, "count_seed*.json")),
                       key=lambda f: int(f.split("seed")[-1].split(".")[0]))
        if not files:
            continue
        print(f"\n### {os.path.basename(d)}\n")
        print("| seed | designs | evaluations | past window | of them ref. pattern | of them last cycle | at cap "
              "| at cap, last cycle | disagree | reported | fittest | hall of fame (5) | max L past window (EFPD) |")
        print("|---|" + "---|" * 12)
        tot = dict.fromkeys(keys, 0)
        for f in files:
            c = json.load(open(f))
            for k in keys:
                tot[k] += c[k]
            hof = "; ".join(worst(h) for h in c["hof_flagged"])
            print(f"| {c['seed']} | " + " | ".join(str(c[k]) for k in keys)
                  + f" | {worst(c['reported_flagged'])} | {worst(c['fittest_flagged'])} | {hof} "
                  f"| {c['max_L_minus_window_efpd']:.2f} |")
        print("| total | " + " | ".join(str(tot[k]) for k in keys) + " | | | | |")
        w, cap = json.load(open(files[0]))["window_efpd"], json.load(open(files[0]))["cap_efpd"]
        print(f"\nwindow {w} EFPD, cap {cap} EFPD, seeds {len(files)}")


if __name__ == "__main__":
    main(sys.argv[1])
```

### 6.4 The stored-run check (`check_stored.py`)

It compares each wrapped run's reported design with the stored design, field by field and bit for bit.

```python
"""Check that every wrapped run's reported design equals the stored run's design (M3.4).

Usage (from the worktree, whose results/ holds the stored runs): python3 -I <this> <runs folder>
For each preset and stored seed it compares the reported design's cyc_L_efpd, L_efpd, pbpr, sdm and
cost exactly (floats bit for bit) with the stored record ('best', or 'final' for the SSGA), and the
reported F_ref with the stored 'F' where the stored record is a reference-fitness record.
Prints one line per preset with one True/False per seed.
"""
import json
import sys

W = sys.argv[1]
STORED = [("reference", "results/ssga-bwr/reference-ga", "best", range(10)),
          ("cpga", "results/cpga", "best", range(5)), ("cpga", "results/specpga/cpga-seeds5-9", "best", range(5, 10)),
          ("afga", "results/afga", "best", range(5)), ("ssga", "results/ssga-bwr", "final", range(10)),
          ("specpga", "results/specpga", "best", range(10))]
for p, d, k, seeds in STORED:
    ok = []
    for s in seeds:
        st = json.load(open(f"{d}/run_seed{s}.json"))[k]
        new = json.load(open(f"{W}/{p}_240/run_seed{s}.json"))["reported"]
        same = all(st[x] == new[x] for x in ("cyc_L_efpd", "L_efpd", "pbpr", "sdm", "cost"))
        if p in ("cpga", "specpga", "reference"):        # their stored F is the reference fitness
            same = same and st["F"] == new["F_ref"]
        ok.append(same)
    print(f"{p:9s} {d:34s} seeds {seeds.start}-{seeds.stop - 1}: {ok}")
```

### 6.5 The BN-M4.1 comparison (`cmp.py`): BN-M4.1's script, with a docstring added

```python
"""Compare a gatool run file with a stored module run file (the BN-M4.1 comparison, unchanged).

Usage: python3 -I cmp.py <stored run_seed<k>.json> <gatool run_seed<k>.json>
Prints the number of compared fields, the differing ones, and further equality checks.
"""
import json, sys
st = json.load(open(sys.argv[1])); new = json.load(open(sys.argv[2]))
r, b = new["reported"], st["best"]
keys = [k for k in b if k in r and k not in ("F",)]
diff = [k for k in keys if r[k] != b[k]] + ([] if r["F_ref"] == b["F"] else ["F_ref"])
print("fields compared:", len(keys) + 1, "differing:", diff)
print("F_ref", r["F_ref"], "stored F", b["F"])
print("F_at_selection == ga_best_F:", r["F_at_selection"] == st["ga_best_F"], "; n_eval equal:", new["n_eval"] == st["n_eval"])
print("map dest/design/age equal:", r["map"]["dest"] == st["best_map"]["dest"], r["map"]["design"] == st["best_map"]["design"],
      r["map"]["age"] == st["best_map"]["age"])
print("genome equal:", all(r["genome"][k] == st["best_genome"][k] for k in ("dr", "dth", "u", "d", "dmax")))
print("history best_F/mean_F/n_feasible equal:", all([h[k] for h in st["history"]] == [h[k] for h in new["history"]]
      for k in ("best_F", "mean_F", "n_feasible")))
print("hof F equal:", [h["F"] for h in st["hof"]] == [h["F"] for h in new["hof"]])
print("valid:", r["valid"], new["fittest"]["valid"], "; git_commit:", new["git_commit"], "; version:", new["gatool_version"])
```

### 6.6 The rerun comparison (`cmp_reruns.py`)

```python
"""Compare two folders of M3.4 count files field by field, wall_s excepted.

Usage: python3 -I cmp_reruns.py <runs> <runs_rerun>
Prints the number of count files compared and every (file, field) that differs.
"""
import glob
import json
import os
import sys

a_root, b_root = sys.argv[1], sys.argv[2]
files = sorted(glob.glob(os.path.join(a_root, "*", "count_seed*.json")))
diff = []
for f in files:
    rel = os.path.relpath(f, a_root)
    a, b = json.load(open(f)), json.load(open(os.path.join(b_root, rel)))
    diff += [(rel, k) for k in sorted(set(a) | set(b)) if k != "wall_s" and a.get(k) != b.get(k)]
print("count files compared:", len(files), "; differing fields:", diff)
```

### 6.7 The reference pattern of each core (`refpatterns.py`)

```python
"""Window, cap and the reference pattern's cycle length on each core's default problem (M3.4).

Usage: python3 -I refpatterns.py <worktree>
Prints, per core (240, 560, 764): toybwr's MODEL_VERSION, the model identifier, n_steps, dE,
efpd_per_gwdt, k_target, the window and cap in EFPD, and for the data file's reference pattern the
last-state hot ARO k-eff, L_efpd, whether it is past the window and whether it is at the cap.
"""
import sys


def main(wt):
    """Evaluate each core's reference pattern once and print the quantities above."""
    sys.path.insert(0, wt)
    from toybwr import ToyBWR
    from toybwr.model import core_data_path
    from toybwr.version import MODEL_VERSION
    print("MODEL_VERSION", MODEL_VERSION)
    for n in (240, 560, 764):
        m = ToyBWR(core_data_path(n))
        win = m.n_steps * m.dE * m.efpd_per_gwdt
        cap = (m.n_steps + 2) * m.dE * m.efpd_per_gwdt
        r = m.evaluate_patterns(m.reference_pattern)
        k_last, L = float(r["keff"][0, -1]), float(r["L_efpd"][0])
        print(f"core {n}: id {m.version}; n_steps {m.n_steps}, dE {m.dE}, efpd_per_gwdt {m.efpd_per_gwdt:.6f}, "
              f"k_target {m.k_target}; window {win:.6f}, cap {cap:.6f} EFPD; reference pattern: last-state "
              f"k-eff {k_last:.6f}, L_efpd {L:.6f}, past window {k_last >= m.k_target}, "
              f"at cap {abs(L - cap) <= 1e-6}")


if __name__ == "__main__":
    main(sys.argv[1])
```

## 7. Results

### Cell R1: counts per configuration and seed

`python3 -I collect.py runs` (from `/home/user/gatool-proto/m3.4-work`). Columns: designs = gatool's `n_eval` (distinct designs); evaluations = model rows; "of them last cycle" = rows of the last scored cycle; reported, fittest, hall of fame: the cycles at the cap and past the window (cycle 1 of a `cpga` or `specpga` design is the core's reference pattern).


#### afga_240

| seed | designs | evaluations | past window | of them ref. pattern | of them last cycle | at cap | at cap, last cycle | disagree | reported | fittest | hall of fame (5) | max L past window (EFPD) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 4632 | 37072 | 8 | 0 | 1 | 0 | 0 | 0 | - | - | -; -; -; -; - | 18.70 |
| 1 | 4581 | 36664 | 1 | 0 | 0 | 0 | 0 | 0 | - | - | -; -; -; -; - | 14.22 |
| 2 | 4643 | 37160 | 29 | 0 | 1 | 0 | 0 | 0 | - | - | -; -; -; -; - | 44.18 |
| 3 | 4553 | 36440 | 7 | 0 | 0 | 0 | 0 | 0 | - | - | -; -; -; -; - | 47.27 |
| 4 | 4640 | 37136 | 98 | 0 | 7 | 0 | 0 | 0 | - | - | -; -; -; -; - | 77.72 |
| total | 23049 | 184472 | 143 | 0 | 9 | 0 | 0 | 0 | | | | |

window [684.782609] EFPD, cap [880.434783] EFPD, seeds 5

#### cpga_240

| seed | designs | evaluations | past window | of them ref. pattern | of them last cycle | at cap | at cap, last cycle | disagree | reported | fittest | hall of fame (5) | max L past window (EFPD) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 4585 | 32110 | 250 | 1 | 26 | 0 | 0 | 0 | past c1 | past c1 | past c1; past c1; past c1; past c1; past c1 | 112.01 |
| 1 | 4538 | 31781 | 180 | 1 | 15 | 0 | 0 | 0 | past c1 | past c1 | past c1; past c1; past c1; past c1; past c1 | 74.51 |
| 2 | 4597 | 32194 | 53 | 1 | 3 | 0 | 0 | 0 | past c1 | past c1 | past c1; past c1; past c1; past c1; past c1 | 88.04 |
| 3 | 4601 | 32222 | 108 | 1 | 8 | 0 | 0 | 0 | past c1 | past c1 | past c1; past c1; past c1; past c1; past c1 | 66.93 |
| 4 | 4607 | 32264 | 156 | 1 | 10 | 0 | 0 | 0 | past c1 | past c1 | past c1; past c1; past c1; past c1; past c1 | 90.32 |
| 5 | 4603 | 32236 | 225 | 1 | 22 | 0 | 0 | 0 | past c1 | past c1 | past c1; past c1; past c1; past c1; past c1 | 93.86 |
| 6 | 4566 | 31977 | 349 | 1 | 26 | 0 | 0 | 0 | past c1,3 | past c1,3 | past c1,3; past c1,3; past c1; past c1; past c1,3 | 91.91 |
| 7 | 4583 | 32096 | 225 | 1 | 14 | 0 | 0 | 0 | past c1 | past c1 | past c1; past c1; past c1; past c1; past c1 | 131.20 |
| 8 | 4527 | 31704 | 430 | 1 | 42 | 0 | 0 | 0 | past c1 | past c1 | past c1; past c1; past c1; past c1; past c1 | 105.26 |
| 9 | 4644 | 32523 | 94 | 1 | 3 | 0 | 0 | 0 | past c1 | past c1 | past c1; past c1; past c1; past c1; past c1 | 56.08 |
| total | 45851 | 321107 | 2070 | 10 | 169 | 0 | 0 | 0 | | | | |

window [684.782609] EFPD, cap [880.434783] EFPD, seeds 10

#### cpga_560_g10

| seed | designs | evaluations | past window | of them ref. pattern | of them last cycle | at cap | at cap, last cycle | disagree | reported | fittest | hall of fame (5) | max L past window (EFPD) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 687 | 4824 | 1746 | 1 | 29 | 606 | 3 | 0 | cap c1 past c2,3 | cap c1 past c2,3 | cap c1 past c2,3; cap c1 past c2,3; cap c1 past c2,3; cap c1,2,3 past c4,5,6,7,8; cap c1,3 past c2 | 195.65 |
| total | 687 | 4824 | 1746 | 1 | 29 | 606 | 3 | 0 | | | | |

window [684.782609] EFPD, cap [880.434783] EFPD, seeds 1

#### cpga_764_g10

| seed | designs | evaluations | past window | of them ref. pattern | of them last cycle | at cap | at cap, last cycle | disagree | reported | fittest | hall of fame (5) | max L past window (EFPD) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 686 | 4817 | 1910 | 1 | 8 | 1167 | 0 | 0 | cap c1,3 past c2 | cap c1,3 past c2 | cap c1,3 past c2; cap c1,3 past c2; cap c1,3 past c2; cap c1,2 past c3; cap c1,2,3 | 195.65 |
| total | 686 | 4817 | 1910 | 1 | 8 | 1167 | 0 | 0 | | | | |

window [684.782609] EFPD, cap [880.434783] EFPD, seeds 1

#### reference_240

| seed | designs | evaluations | past window | of them ref. pattern | of them last cycle | at cap | at cap, last cycle | disagree | reported | fittest | hall of fame (5) | max L past window (EFPD) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 4635 | 37096 | 9 | 0 | 1 | 0 | 0 | 0 | - | - | -; -; -; -; - | 18.70 |
| 1 | 4568 | 36560 | 12 | 0 | 1 | 0 | 0 | 0 | - | - | -; -; -; -; - | 68.69 |
| 2 | 4660 | 37296 | 234 | 0 | 29 | 0 | 0 | 0 | - | - | -; -; -; -; - | 57.77 |
| 3 | 4560 | 36496 | 5 | 0 | 0 | 0 | 0 | 0 | - | - | -; -; -; -; - | 28.00 |
| 4 | 4643 | 37160 | 153 | 0 | 12 | 0 | 0 | 0 | - | - | -; -; -; -; - | 106.36 |
| 5 | 4658 | 37280 | 1 | 0 | 0 | 0 | 0 | 0 | - | - | -; -; -; -; - | 41.98 |
| 6 | 4617 | 36952 | 3 | 0 | 0 | 0 | 0 | 0 | - | - | -; -; -; -; - | 26.58 |
| 7 | 4628 | 37040 | 103 | 0 | 6 | 0 | 0 | 0 | - | - | -; -; -; -; - | 54.24 |
| 8 | 4590 | 36736 | 1 | 0 | 0 | 0 | 0 | 0 | - | - | -; -; -; -; - | 0.40 |
| 9 | 4555 | 36456 | 86 | 0 | 8 | 0 | 0 | 0 | - | - | -; -; -; -; - | 52.25 |
| total | 46114 | 369072 | 607 | 0 | 57 | 0 | 0 | 0 | | | | |

window [684.782609] EFPD, cap [880.434783] EFPD, seeds 10

#### reference_560_g10

| seed | designs | evaluations | past window | of them ref. pattern | of them last cycle | at cap | at cap, last cycle | disagree | reported | fittest | hall of fame (5) | max L past window (EFPD) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 703 | 5640 | 466 | 0 | 0 | 9 | 0 | 0 | - | - | -; -; -; -; - | 195.65 |
| total | 703 | 5640 | 466 | 0 | 0 | 9 | 0 | 0 | | | | |

window [684.782609] EFPD, cap [880.434783] EFPD, seeds 1

#### reference_764_g10

| seed | designs | evaluations | past window | of them ref. pattern | of them last cycle | at cap | at cap, last cycle | disagree | reported | fittest | hall of fame (5) | max L past window (EFPD) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 690 | 5536 | 900 | 0 | 7 | 322 | 0 | 0 | past c1 | past c1 | past c1; past c1; past c1; past c1; past c1 | 195.65 |
| total | 690 | 5536 | 900 | 0 | 7 | 322 | 0 | 0 | | | | |

window [684.782609] EFPD, cap [880.434783] EFPD, seeds 1

#### specpga_240

| seed | designs | evaluations | past window | of them ref. pattern | of them last cycle | at cap | at cap, last cycle | disagree | reported | fittest | hall of fame (5) | max L past window (EFPD) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 4605 | 32250 | 14261 | 1 | 1402 | 1052 | 126 | 0 | cap c3 past c1,2,4,5,6,7,8 | cap c3 past c1,2,4,5,6,7,8 | cap c3 past c1,2,4,5,6,7,8; cap c3 past c1,2,4,5,6,7,8; past c1,2,3,4,5,6,7,8; past c1,2,3,4,5,6,7,8; past c1,2,3,4,5,6,7,8 | 195.65 |
| 1 | 4674 | 32733 | 12797 | 1 | 1252 | 705 | 78 | 0 | cap c3 past c1,4,5,6,7,8 | cap c3 past c1,4,5,6,7,8 | cap c3 past c1,4,5,6,7,8; past c1,2,3,4,5,6,7,8; past c1,2,3,4,5,6,7,8; cap c3 past c1,2,4,5,6,7,8; cap c3 past c1,4,5,6,7,8 | 195.65 |
| 2 | 4658 | 32621 | 13904 | 1 | 1531 | 854 | 103 | 0 | past c1,3 | past c1,3 | past c1,3; past c1,2,3,4,5,6,7,8; past c1,3; past c1,2,3,4,5,6,7,8; past c1 | 195.65 |
| 3 | 4604 | 32243 | 12025 | 1 | 1150 | 650 | 66 | 0 | cap c3 past c1,4,5,6,7,8 | cap c3 past c1,4,5,6,7,8 | cap c3 past c1,4,5,6,7,8; cap c3 past c1,4,5,6,7,8; past c1,3,4,5,6,7,8; cap c3 past c1,2,4,5,6,7,8; past c1,3,4,5,6,7,8 | 195.65 |
| 4 | 4693 | 32866 | 11106 | 1 | 919 | 494 | 53 | 0 | past c1,3 | past c1,3 | past c1,3; past c1,3; past c1,3; past c1,2,3,4,5,6,7,8; past c1,2,3,4,5,6,7,8 | 195.65 |
| 5 | 4617 | 32334 | 13954 | 1 | 1394 | 853 | 104 | 0 | past c1,2,3,4,5,6,7,8 | past c1,2,3,4,5,6,7,8 | past c1,2,3,4,5,6,7,8; past c1,2,3,4,5,6,7,8; past c1,2,3,4,5,6,7,8; past c1,2,3,4,5,6,7,8; past c1,2,3,4,5,6,7,8 | 195.65 |
| 6 | 4514 | 31613 | 12974 | 1 | 1361 | 611 | 70 | 0 | cap c3 past c1,2,4,5,6,7,8 | cap c3 past c1,2,4,5,6,7,8 | cap c3 past c1,2,4,5,6,7,8; cap c3,5,6,7,8 past c1,2,4; cap c3 past c1,2,4,5,6,7,8; cap c3 past c1,2,4,5,6,7,8; cap c3 past c1,2,4,5,6,7,8 | 195.65 |
| 7 | 4639 | 32488 | 12612 | 1 | 1305 | 672 | 78 | 0 | past c1,2,3,4,5,6,7,8 | past c1,2,3,4,5,6,7,8 | past c1,2,3,4,5,6,7,8; past c1,2,3,4,5,6,7,8; past c1,2,3,4,5,6,7,8; cap c3 past c1,2,4,5,6,7,8; past c1,2,3,4,5,6,7,8 | 195.65 |
| 8 | 4667 | 32684 | 12504 | 1 | 1213 | 698 | 77 | 0 | cap c3 past c1,2,4,5,6,7,8 | cap c3 past c1,2,4,5,6,7,8 | cap c3 past c1,2,4,5,6,7,8; cap c3 past c1,2,4,5,6,7,8; cap c3 past c1,2,4,5,6,7,8; cap c3 past c1,2,4,5,6,7,8; cap c3 past c1,2,4,5,6,7,8 | 195.65 |
| 9 | 4562 | 31949 | 12489 | 1 | 1288 | 680 | 85 | 0 | past c1,2,3,4,5,6,7,8 | past c1,2,3,4,5,6,7,8 | past c1,2,3,4,5,6,7,8; past c1,2,3,4,5,6,7,8; past c1,2,3,4,5,6,7,8; cap c3 past c1,2,4,5,6,7,8; cap c3 past c1,2,4,5,6,7,8 | 195.65 |
| total | 46233 | 323781 | 128626 | 10 | 12815 | 7269 | 840 | 0 | | | | |

window [684.782609] EFPD, cap [880.434783] EFPD, seeds 10

#### ssga_240

| seed | designs | evaluations | past window | of them ref. pattern | of them last cycle | at cap | at cap, last cycle | disagree | reported | fittest | hall of fame (5) | max L past window (EFPD) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 3628 | 29040 | 11 | 0 | 2 | 0 | 0 | 0 | - | - | -; -; -; -; - | 11.93 |
| 1 | 3812 | 30512 | 82 | 0 | 8 | 0 | 0 | 0 | - | - | -; -; -; -; - | 69.25 |
| 2 | 4191 | 33544 | 2 | 0 | 0 | 0 | 0 | 0 | - | - | -; -; -; -; - | 27.49 |
| 3 | 3655 | 29256 | 148 | 0 | 8 | 0 | 0 | 0 | - | - | -; -; -; -; - | 51.87 |
| 4 | 4061 | 32504 | 400 | 0 | 42 | 0 | 0 | 0 | - | - | -; -; -; -; - | 78.47 |
| 5 | 3387 | 27112 | 103 | 0 | 3 | 0 | 0 | 0 | - | - | -; -; -; -; - | 137.10 |
| 6 | 3624 | 29008 | 21 | 0 | 1 | 0 | 0 | 0 | - | - | -; -; -; -; - | 26.58 |
| 7 | 3641 | 29144 | 10 | 0 | 0 | 0 | 0 | 0 | - | - | -; -; -; -; - | 24.82 |
| 8 | 4106 | 32864 | 25 | 0 | 1 | 0 | 0 | 0 | - | - | -; -; -; -; - | 21.12 |
| 9 | 3907 | 31272 | 20 | 0 | 2 | 0 | 0 | 0 | - | - | -; -; -; -; - | 64.92 |
| total | 38012 | 304256 | 822 | 0 | 67 | 0 | 0 | 0 | | | | |

window [684.782609] EFPD, cap [880.434783] EFPD, seeds 10

**Summary on the 240 core** (all stored seeds):

| Preset | Seeds | Designs | Evaluations | Past the window | of them the reference pattern | of them last cycle | At the cap | of them last cycle | Kept designs at the cap | Reported designs with the last cycle past the window |
|---|---|---|---|---|---|---|---|---|---|---|
| `reference` | 10 | 46 114 | 369 072 | 607 (every seed, 1 to 234) | 0 | 57 | **0** | 0 | none | none |
| `cpga` | 10 | 45 851 | 321 107 | 2 070 (every seed, 53 to 430) | 10 | 169 | **0** | 0 | none | none |
| `afga` | 5 | 23 049 | 184 472 | 143 (every seed, 1 to 98) | 0 | 9 | **0** | 0 | none | none |
| `ssga` | 10 | 38 012 | 304 256 | 822 (every seed, 2 to 400) | 0 | 67 | **0** | 0 | none | none |
| `specpga` | 10 | 46 233 | 323 781 | 128 626 (every seed) | 10 | 12 815 | **7 269 (every seed, 494 to 1 052)** | 840 (every seed, 53 to 126) | reported and fittest: seeds 0, 1, 3, 6, 8 (cycle 3); hall of fame: seeds 0, 1, 3, 6, 7, 8, 9 | seeds 0, 1, 3, 5, 6, 7, 8, 9 |

Kept designs past the window (below the cap): every `cpga` and `specpga` kept design in cycle 1 (the reference pattern, 717.42 EFPD); `cpga` seed 6 also in cycle 3; `specpga` in many cycles (R1). No `reference`, `afga` or `ssga` kept design has any cycle past the window.

**Short runs on 560 and 764 (seed 0, 10 generations; for information):**

| Run | Evaluations | Past the window | At the cap | at the cap, last cycle | Kept designs at the cap |
|---|---|---|---|---|---|
| `reference` 560 | 5 640 | 466 | 9 | 0 | none |
| `reference` 764 | 5 536 | 900 | 322 | 0 | none (all kept designs past the window in cycle 1) |
| `cpga` 560 | 4 824 | 1 746 | 606 | 3 | all: cycle 1 (the reference pattern) and others |
| `cpga` 764 | 4 817 | 1 910 | 1 167 | 0 | all: cycle 1 (the reference pattern) and cycle 3 or 2 |

Sanity checks: "disagree" is 0 in every job (the k-eff test and `L_efpd >= window` agree on all 1 502 688 rows on 240 and 20 817 on 560 and 764); every job's window is 684.782609 EFPD and cap 880.434783 EFPD (7 steps, as fact 3 states for the default problem); the largest cycle length past the window is 195.65 EFPD = 2 × 2.5 × 39.130435, the two-step cap, so every at-cap row is a capped one; `reference` and `afga` and `ssga` never evaluate the reference pattern (0 rows), `cpga` and `specpga` evaluate it once per run.

### Cell R2: the reference pattern of each core

`python3 -I refpatterns.py /home/user/gatool-proto/m3.4`:

```text
MODEL_VERSION 2.1.0
core 240: id bwr-toy-2.1.0+data.2516412fdf24; n_steps 7, dE 2.5, efpd_per_gwdt 39.130435, k_target 1.0; window 684.782609, cap 880.434783 EFPD; reference pattern: last-state k-eff 1.009632, L_efpd 717.420303, past window True, at cap False
core 560: id bwr-toy-2.1.0+data.1906666a4259; n_steps 7, dE 2.5, efpd_per_gwdt 39.130435, k_target 1.0; window 684.782609, cap 880.434783 EFPD; reference pattern: last-state k-eff 1.057422, L_efpd 880.434783, past window True, at cap True
core 764: id bwr-toy-2.1.0+data.a9f9b90bd3d7; n_steps 7, dE 2.5, efpd_per_gwdt 39.130435, k_target 1.0; window 684.782609, cap 880.434783 EFPD; reference pattern: last-state k-eff 1.065050, L_efpd 880.434783, past window True, at cap True
```

The 240 reference pattern is past the window but below the cap (717.42 EFPD); the 560 and 764 reference patterns are at the cap, as NOTE-TOYBWR-220 states.

### Cell R3: the wrapped runs are the stored runs

`python3 -I check_stored.py /home/user/gatool-proto/m3.4-work/runs` (from the worktree):

```text
reference results/ssga-bwr/reference-ga      seeds 0-9: [True, True, True, True, True, True, True, True, True, True]
cpga      results/cpga                       seeds 0-4: [True, True, True, True, True]
cpga      results/specpga/cpga-seeds5-9      seeds 5-9: [True, True, True, True, True]
afga      results/afga                       seeds 0-4: [True, True, True, True, True]
ssga      results/ssga-bwr                   seeds 0-9: [True, True, True, True, True, True, True, True, True, True]
specpga   results/specpga                    seeds 0-9: [True, True, True, True, True, True, True, True, True, True]
```

All 45 reported designs equal the stored designs in `cyc_L_efpd`, `L_efpd`, `pbpr`, `sdm` and `cost`, and in F_ref for `reference`, `cpga` and `specpga`, bit for bit.

### Cell R4: `cpga` seed 0, the BN-M4.1 comparison

`python3 -I cmp.py results/cpga/run_seed0.json /home/user/gatool-proto/m3.4-work/runs/cpga_240/run_seed0.json`:

```text
fields compared: 22 differing: []
F_ref 799.1636670308743 stored F 799.1636670308743
F_at_selection == ga_best_F: True ; n_eval equal: True
map dest/design/age equal: True True True
genome equal: True
history best_F/mean_F/n_feasible equal: True
hof F equal: True
valid: True True ; git_commit: 3cfbf1c88e0e19aa35936ea76c48459cebfd76b8 ; version: 1.0.0.dev0
```

The same comparison for `specpga` seeds 0 and 5 gives 22 fields compared, none differing, F_at_selection and n_eval equal.

### Cell R5: one BLAS thread gives the same counts

`reference` and `specpga` seed 0 rerun with the final script into `runs_check/`; every field of the count files except `wall_s` is equal (`reference` 98 s against 68 s, `specpga` 135 s against 97 s).

### Cell R6: rerun from a clean start

All 49 jobs rerun with the final scripts into `runs_rerun/` (`rerun_all.sh`; the batch stopped once when the session's machine restarted after 38 jobs, and I resumed it by seed with the same command), compared with `runs/` by `python3 -I cmp_reruns.py runs runs_rerun`, field by field, `wall_s` excepted:

```text
count files compared: 49 ; differing fields: []
```

### Run times

On the 240 core, one seed took 63 to 214 s (sum over the 45 seeds 4 449 s, two workers, with other agents computing); the short runs took 82 s (560) and 155 to 161 s (764).

## 8. Conclusions

1. **The M3.4 criterion as written is not met.** Every preset has evaluations past the window in every stored seed (607 to 128 626 per preset). The 240 core's own reference pattern is past the window (717.42 EFPD), so every `cpga` and `specpga` run evaluates at least one row past the window.
2. **Four presets never reach the cap.** `reference`, `cpga`, `afga` and `ssga` have 0 evaluations at the cap in every stored seed, and none of their kept designs is at the cap. If toybwr 2.2.0 keeps every row below the 2.1.0 cap bit-identical (NOTE-TOYBWR-220), none of their numbers can change.
3. **`specpga` reaches the cap in every stored seed.** 7 269 evaluations are at the cap, 840 of them in the last scored cycle, where `L_efpd` sets the `eoc` term of the fitness. The reported design of seeds 0, 1, 3, 6 and 8 is at the cap in cycle 3 (its stored `cyc_L_efpd` holds 880.434783). Under 2.2.0 those rows get another cycle length, so `specpga`'s fitness values, history, and the `cyc_L_efpd` of those reported designs change, and the F-0001 identity check of `specpga` against toybwr 2.0.0 cannot pass on any stored seed.
4. **The flag of technical v4 Section 6 item 2 would be true for 8 of 10 stored `specpga` reported designs** (last cycle past the window, below the cap), and false for every reported design of the four other presets. Section 8 step 3's "`efpd_extrapolated` false everywhere" does not hold for `specpga` (F-0062).
5. **560 and 764 (for information):** short runs reach the cap often (9 to 1 167 rows per run); every `cpga` kept design holds the at-cap reference pattern as cycle 1. M4.5's matrix on these cores will have many extrapolated evaluations, as Section 6 item 7 expects.
6. Recommendation: **re-plan** (build note M3.4). F-0053 stays open with these counts.

## 9. How to reproduce

Environment: Linux, Python 3.13.18, numpy 2.5.3, no other dependency; 2 worker processes.

1. `git worktree add --detach /home/user/gatool-proto/m3.4 3cfbf1c` (in the repo; do not check out in the working tree).
2. Put the scripts of Section 6 into `/home/user/gatool-proto/m3.4-work/` and make `run_all.sh` executable.
3. `cd /home/user/gatool-proto/m3.4-work && nohup ./run_all.sh > run_all.log 2>&1 &` (about 40 to 75 minutes with 2 workers; rerun the same command to resume after a stop: it skips jobs whose `count_seed<k>.json` exists).
4. Cell R1: `python3 -I collect.py runs`. Cell R2: `cd /home/user/gatool-proto/m3.4 && python3 -I ../m3.4-work/refpatterns.py $PWD`. Cell R3: from the worktree, `python3 -I ../m3.4-work/check_stored.py /home/user/gatool-proto/m3.4-work/runs`. Cell R4: from the worktree, `python3 -I ../m3.4-work/cmp.py results/cpga/run_seed0.json ../m3.4-work/runs/cpga_240/run_seed0.json`.
5. For QA's rerun of one preset (plan v5): `cd /home/user/gatool-proto/m3.4 && python3 -I ../m3.4-work/count_extrap.py $PWD specpga 240 0 /tmp/qa/specpga_240` and compare `count_seed0.json` with this notebook's row (about 2 minutes).
