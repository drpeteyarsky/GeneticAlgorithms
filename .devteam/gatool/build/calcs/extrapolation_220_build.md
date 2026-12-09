---
id: CALC-EXTRAP-220-BUILD
type: calc-notebook
author_role: engineer
milestone: M3.4b
version: 2
status: draft
owner: team
inputs: [plan v6 (milestones.md) M3.4b, F-0053, F-0062, F-0063, BN-M3.4, CALC-EXTRAP-EXPOSURE, BN-M4.2a, NOTE-TOYBWR-220, gatool commit 436fc20 (M4.2a), toybwr 2.2.0 build at 433a6d5 (0aa00f4 plus a comment), M3.4's scripts and runs in /home/user/gatool-proto/m3.4-work, results/ of the five presets, technical spec S§9.1 (D-0006)]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, liaison]
---
# Calculation notebook: the presets on the toybwr 2.2.0 build (M3.4b)

Format: Markdown with fenced code blocks and the C13 sections (Jupyter is not installed; plan v6). Each "Code" block is a script, saved under the name given; each "Output" block is what it printed. **This is a pre-release build of toybwr 2.2.0. No number here enters the report.**

## 1. Header

| Field | Value |
|---|---|
| id | CALC-EXTRAP-220-BUILD (`build/calcs/extrapolation_220_build.md`) |
| purpose | On the toybwr 2.2.0 build: check what M3.4 inferred on 2.1.0 (the four presets that never reach the old cap are unchanged; rows below the old cap are bit-identical), and measure what 2.2.0 does to `specpga` (10 seeds, S§9.1 comparison against the stored runs); count extrapolated cycles in short 560 and 764 runs, for information |
| supports | plan v6 milestone M3.4b; F-0053 (how `specpga` is verified; Pete's decision #16: statistical match on toybwr 2.2.0); F-0062 (the rewritten freeze check: at-cap count and row-level check); technical v5 Section 8 |
| author | Engineer, dispatch D-0005 |
| version | 2 |
| change note | v2 (dispatch D-0006): Cell R4b added, S§9.1's pass rule applied to `specpga` (part 1 from Cell R4, part 2 by the new script `s91b.py`, Section 6.9b); Conclusion 3 and Section 9 step 5 updated. No new run; no other figure changed. v1: first version. |

## 2. Purpose

M3.4 counted, on toybwr 2.1.0, which preset evaluations reach the 2.1.0 cap of the cycle length (880.43 EFPD on all three cores). It inferred, from toybwr's own statement, that the four presets that never reach the cap (`reference`, `cpga`, `afga`, `ssga`) cannot change under 2.2.0, and that `specpga`, which reaches the cap in every stored seed, will change. This notebook tests both on the 2.2.0 build, and answers four questions:

1. Do `reference`, `cpga`, `afga` and `ssga`, seeds 0 and 1, give the stored runs on 2.2.0 in every paired field?
2. Row by row: does 2.2.0 give bit-identical outputs for every loading that 2.1.0 put below the old cap, and an `L_efpd` at or above the cap with `L_extrapolated` true for every loading 2.1.0 put at the cap?
3. What does `specpga` give on 2.2.0 over its 10 stored seeds, and does it still match the stored runs statistically (S§9.1)?
4. For information: how many cycles of the reported design are extrapolated in short `reference` and `cp` runs on the 560 and 764 cores, and by how much?

## 3. Inputs and sources

| Name | Value | Units | Source | Why chosen |
|---|---|---|---|---|
| gatool code | commit 436fc20 (M4.2a), detached worktree `/home/user/gatool-proto/m3.4b` | – | task D-0005 M3.4b | the commit the team builds on now |
| toybwr code | `toybwr/` of 433a6d5 (branch `claude/project-thread-xhmbvl`), checked out into that worktree only; equal to 0aa00f4's `toybwr/` apart from a two-line comment in `toybwr/checks.py` (a molar-mass source label) | – | task; Liaison's note in the task | the 2.2.0 build; 433a6d5 per the Liaison, no code difference to 0aa00f4 (cell R0) |
| toybwr 2.1.0 reference | M3.4's worktree `/home/user/gatool-proto/m3.4` (3cfbf1c, toybwr 2.1.0), unchanged | – | BN-M3.4 | the runs M3.4 counted |
| `MODEL_VERSION` and identifiers | 2.2.0; `bwr-toy-2.2.0+data.ad4809074f80` (240), `…dcbc85aa4eff` (560), `…8493e4f321f0` (764) | – | cell R0 | recorded, as the task asks |
| Window, old cap | 684.782609 and 880.434783 on all three cores (7 steps of 2.5 GWd/t, 39.130435 EFPD per GWd/t) | EFPD | cell R0, read from the model | as in M3.4 |
| Cap tolerance | 1e-6 | EFPD | F-0062; CALC-EXTRAP-EXPOSURE | as M3.4 |
| Stored runs | `results/ssga-bwr/reference-ga`, `results/cpga`, `results/afga`, `results/ssga-bwr` (record `final`), `results/specpga` (seeds 0 to 9) at 436fc20 | – | repo `results/`; BN-M4.2a | the stored seeds |
| Paired-field comparison | `tests/gatool/test_presets.py` at 436fc20 (M4.2a's), its functions called on these runs | – | BN-M4.2a | the comparison the task names |
| S§9.1 figures | Welch t of F_ref, EFPD, cost, PBPR, SDM (2.2.0 minus stored); mean best F_ref at generations 10, 25, 50, 75 | – | task; `gatool.compare.welch` and `_load_folder` | the tool's own statistics, not a copy |
| Significance mark | \|t\| > 2.1 "roughly significant at 5 % for 10 vs 10 seeds" | – | `gatool/compare.py` | the only threshold in my inputs; S§9.1's own pass rule is not in my inputs |
| Short runs | `reference` and `cp`, seed 0, `ga.n_gen` = 10, 560 and 764 cores | – | task part (4) | for information |
| BLAS threads | `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS` = 1, set before numpy loads | – | F-0063 | one thread per worker |

## 4. Assumptions and limitations

1. **Pre-release build.** toybwr 2.2.0 is not released and not on main. Every number here can change with the release; M4.1d records the released one.
2. **"Extrapolated" is toybwr's own flag.** On 2.2.0 I count `L_extrapolated`, and cross-check it on every row against case "end" of `_cycle_length` (`keff[:, -1] >= m.k_target`; column "disagree", 0 everywhere).
3. **"At or past the old cap"** on 2.2.0 is `L_efpd >= 880.434783 - 1e-6`. On 2.1.0 "at the cap" is `|L_efpd - 880.434783| <= 1e-6`, as in M3.4.
4. **Row-level replay.** I recorded every model call of `specpga` and `cpga` seed 0 on 2.1.0 (inputs in full, outputs as 16-byte BLAKE2b digests per row and key), then replayed the same calls with the same batches in a separate process on 2.2.0. A batch is kept whole because the rod search may iterate over the whole batch. Keys new in 2.2.0 (`L_extrapolated`, `L_extrap_efpd`) have no 2.1.0 digest; I check them against the 2.1.0 k-eff test instead.
5. **The wrappers change nothing.** They call the model, `evaluate_population` and `run_seed` unchanged and only read results. The four presets' 2.2.0 runs equal M3.4's 2.1.0 runs (R1), so the wrappers do not alter a run.
6. **Mapping a kept design's cycle to the model's flag.** The run file records a design's per-cycle `cyc_L_efpd`, not its flags. I map each recorded value to the (`L_extrapolated`, `L_extrap_efpd`) pair the model gave with that exact `L_efpd`; no value mapped to two pairs in any run (`n_ambiguous_L` = 0).
7. **Wall times are not measurements.** Two copies of the job list ran at once for part of the first run (Section 7, "Run notes"), next to another Engineer's two workers. Nothing in this notebook measures time.
8. **Not covered:** other seeds, fuel selections, toybwr's accuracy of the extrapolation (NOTE-TOYBWR-220 reports it).

## 5. Method

1. **R0, the build.** Record `MODEL_VERSION`, the three default-problem identifiers, the evaluate keys and each core's reference-pattern `L_efpd` on 2.2.0 and on 2.1.0 (`env220.py`).
2. **R1, part (1).** Run `reference`, `cpga`, `afga`, `ssga`, seeds 0 and 1, on the 240 default problem through `gatool.run` with the counting wrappers (`count_extrap_220.py`). Compare the runs with the stored runs by M4.2a's test functions (`check_presets4.py`), and leaf by leaf with M3.4's 2.1.0 run files (`cmp_runfiles.py`).
3. **R2, part (2).** `record_rows_210.py` on 2.1.0, then `replay_rows_220.py` on 2.2.0, for `specpga` and `cpga` seed 0. Below the old cap: every 2.1.0 output key bit-identical, and `L_extrapolated` equal to the 2.1.0 k-eff test. At the old cap: 2.2.0 `L_efpd` at or above the cap, `L_extrapolated` true, and the keys that differ listed.
4. **R3 to R5, part (3).** Run `specpga` seeds 0 to 9 on 2.2.0 with the wrappers. Per seed: whether the reported design equals the stored one, its figures, its last cycle's `L_extrapolated` and `L_extrap_efpd`, its cycles past the window and at or past the old cap (`s91.py`); what changed against the 2.1.0 run (`specpga_diff220.py`); the counts (`collect220.py`). Then S§9.1: Welch's t of each figure and the mean best F_ref at generations 10, 25, 50, 75, 2.2.0 against the stored 10 seeds, with gatool's own `welch` and `_load_folder`. Welch's t is t = (mean_a − mean_b) / sqrt(s_a²/n_a + s_b²/n_b), with sample variances (ddof 1).
5. **R6, part (4).** `reference` and `cp`, seed 0, 10 generations on 560 and 764 with the same wrappers; per cycle of the reported design, `L_efpd`, `L_extrapolated` and `L_extrap_efpd`.
6. **R7.** Rerun every job from a clean start into `runs_rerun/` and re-record the 2.1.0 rows into `rows210_rerun/`; compare file by file (`cmp_rerun220.py`).

## 6. Code

All scripts are in `/home/user/gatool-proto/m3.4b-work/`. Each runs with `python3 -I` and puts the worktree first on `sys.path`, so gatool, ssga and toybwr come from that worktree only.

### 6.1 The build record (`env220.py`)

```python
"""Record the toybwr build of a worktree: MODEL_VERSION, the three default-problem identifiers, the
evaluate keys, and each core's reference pattern (M3.4b).

Usage: python3 -I env220.py <worktree>
Prints, per core (240, 560, 764): the model identifier, n_steps, window and old cap (EFPD), the sorted
keys of ``evaluate_patterns`` on the reference pattern, and the reference pattern's L_efpd, and on a
toybwr that has them, L_extrapolated and L_extrap_efpd.
Raises whatever toybwr raises on a bad data file.
"""
import os
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):   # one BLAS thread (F-0063)
    os.environ.setdefault(_v, "1")


def main(wt):
    """Build each default model from the worktree's toybwr and print the quantities above."""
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
        ext = (f", L_extrapolated {bool(r['L_extrapolated'][0])}, L_extrap_efpd {float(r['L_extrap_efpd'][0]):.6f}"
               if "L_extrapolated" in r else "")
        print(f"core {n}: id {m.version}; n_steps {m.n_steps}; window {win:.6f}, old cap {cap:.6f} EFPD; "
              f"reference pattern L_efpd {float(r['L_efpd'][0]):.6f}{ext}")
        print(f"  evaluate keys ({len(r)}): {sorted(r)}")


if __name__ == "__main__":
    main(sys.argv[1])
```

### 6.2 The counting wrapper on 2.2.0 (`count_extrap_220.py`), adapted from M3.4's `count_extrap.py`

It reads toybwr's own `L_extrapolated` and `L_extrap_efpd` per row, cross-checks the flag against the k-eff test, counts rows at or past the old cap, and maps each kept design's recorded cycle lengths back to the model's flags.

```python
"""Count extrapolated evaluations of one gatool seed on toybwr 2.2.0 and read the kept designs'
extrapolation from the model (M3.4b; adapted from M3.4's count_extrap.py).

Runs one seed of one gatool preset or variant in this process with read-only wrappers:
  * around ``toybwr.model.ToyBWR._evaluate_loading`` (both ``evaluate_loading`` and
    ``evaluate_patterns`` call it): per row, extrapolated = toybwr's own ``L_extrapolated``;
    cross-check against ``keff[:, -1] >= m.k_target`` (case "end" of ``_cycle_length``); at or past
    the 2.1.0 cap = ``L_efpd >= (m.n_steps + 2) * m.dE * m.efpd_per_gwdt - 1e-6``; the largest
    ``L_extrap_efpd``. It also keeps, for every distinct ``L_efpd`` value, the set of
    (``L_extrapolated``, ``L_extrap_efpd``) pairs the model gave with it, so that the kept designs'
    recorded per-cycle lengths can be mapped back to the model's own flags;
  * around ``ssga.reference_ga.evaluate_population`` and ``ssga.cpga.evaluate_population``: the cycle
    index of each model call, to count the last scored cycle apart;
  * around ``gatool.loop.run_seed``: keeps the reported, fittest and hall-of-fame designs.

Usage (worktree = 436fc20 with 2.2.0's toybwr; run with ``python3 -I``):
    python3 -I count_extrap_220.py <worktree> <preset or variant> <core> <seed> <out_dir> [n_gen]
Writes <out_dir>/run_seed<k>.json (gatool's) and <out_dir>/count220_seed<k>.json (this script's).
Returns exit code 1 if gatool reports a failed seed; raises whatever gatool or the model raise.
Assumes the toybwr build has ``L_extrapolated`` and ``L_extrap_efpd`` (2.2.0); KeyError otherwise.
"""
import json
import os
import sys
import time

# one BLAS thread per process, set before numpy loads (F-0063)
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")


def main(argv):
    """Run one seed with the wrappers and write the counts.

    Args:
        argv: [worktree, preset-or-variant, core, seed, out_dir] and optionally n_gen (a short run).

    Returns:
        Process exit code: 0 on success, 1 if the seed failed in gatool.
    """
    wt, name, core, seed, od = argv[:5]
    n_gen = int(argv[5]) if len(argv) > 5 else None
    core, seed = int(core), int(seed)
    sys.path.insert(0, wt)                       # gatool, ssga and toybwr from the worktree only
    import numpy as np
    import toybwr.model as TM
    import gatool
    import gatool.loop as GL
    import ssga.reference_ga as R
    import ssga.cpga as C
    from gatool.settings import PRESETS

    rows = dict(n_calls=0, n_rows=0, n_ext=0, n_disagree=0, n_ge_oldcap=0, n_gt_oldcap=0,
                n_last_rows=0, n_ext_last=0, n_ge_oldcap_last=0, max_L_extrap_efpd=0.0, max_L_efpd=-np.inf)
    by_L = {}                                    # L_efpd value -> {(L_extrapolated, L_extrap_efpd)}
    cyc = dict(n=None, k=0)
    orig = TM.ToyBWR._evaluate_loading

    def counted(self, t, E0, fresh, cost, n_fresh):
        """Call the original core unchanged, then count its rows (reads the result only)."""
        r = orig(self, t, E0, fresh, cost, n_fresh)
        L, ext, xe = r["L_efpd"], r["L_extrapolated"], r["L_extrap_efpd"]
        cap = (self.n_steps + 2) * self.dE * self.efpd_per_gwdt
        ge = L >= cap - 1e-6
        rows["n_calls"] += 1
        rows["n_rows"] += len(L)
        rows["n_ext"] += int(ext.sum())
        rows["n_disagree"] += int((ext != (r["keff"][:, -1] >= self.k_target)).sum())
        rows["n_ge_oldcap"] += int(ge.sum())
        rows["n_gt_oldcap"] += int((L > cap + 1e-6).sum())
        rows["max_L_extrap_efpd"] = max(rows["max_L_extrap_efpd"], float(xe.max()))
        rows["max_L_efpd"] = max(rows["max_L_efpd"], float(L.max()))
        for a, b, c in zip(L.tolist(), ext.tolist(), xe.tolist()):
            by_L.setdefault(a, set()).add((b, c))
        if cyc["n"] is not None:                 # last scored cycle: its L_efpd sets the eoc term
            last = cyc["k"] == cyc["n"] - 1
            cyc["k"] += 1
            if last:
                rows["n_last_rows"] += len(L)
                rows["n_ext_last"] += int(ext.sum())
                rows["n_ge_oldcap_last"] += int(ge.sum())
        return r

    TM.ToyBWR._evaluate_loading = counted

    def tracking(orig_ep, first):
        """Wrap an evaluate_population so the model wrapper knows each call's cycle index
        (``first``: 0 in reference_ga, 1 in cpga, whose cycle 0 is the reference pattern)."""
        def ep(*a, **kw):
            n = a[2] if len(a) > 2 else kw.get("n_cycles", R.N_CYCLES)
            cyc.update(n=n, k=first)
            try:
                return orig_ep(*a, **kw)
            finally:
                cyc.update(n=None, k=0)
        return ep

    R.evaluate_population = tracking(R.evaluate_population, 0)
    C.evaluate_population = tracking(C.evaluate_population, 1)

    captured = {}
    orig_run_seed = GL.run_seed

    def run_seed(cfg, model, seed, *a, **kw):
        """gatool's run_seed unchanged; keeps its output and the model's window and old cap."""
        out = orig_run_seed(cfg, model, seed, *a, **kw)
        captured.update(out=out, window=model.n_steps * model.dE * model.efpd_per_gwdt,
                        cap=(model.n_steps + 2) * model.dE * model.efpd_per_gwdt)
        return out

    GL.run_seed = run_seed                       # runner._seed imports it from gatool.loop at call time

    sections = {"ga": {"n_gen": n_gen}} if n_gen else {}
    kw = dict(preset=name) if name in PRESETS else dict(variant=name)
    os.makedirs(od, exist_ok=True)
    t0 = time.perf_counter()
    res = gatool.run(gatool.config(core=core, seeds=[seed], run={"workers": 1, "out": od}, **kw, **sections))
    if any("error" in r for r in res):
        return 1
    out = captured["out"]

    def ext_of(Lv):
        """The model's (L_extrapolated, L_extrap_efpd) for a recorded cycle length; None if the value
        was never seen or maps to more than one pair (reported as ambiguous)."""
        s = by_L.get(Lv)
        return list(next(iter(s))) if s and len(s) == 1 else None

    def design(r):
        """Per cycle of a kept design: [L_efpd, L_extrapolated, L_extrap_efpd] from the model."""
        return [[c] + (ext_of(c) or [None, None]) for c in r["cyc_L_efpd"]]

    rep = out["reported"][1]
    rec = dict(name=name, core=core, seed=seed, n_gen=n_gen, wall_s=time.perf_counter() - t0,
               n_eval=out["n_eval"], window_efpd=captured["window"], oldcap_efpd=captured["cap"], **rows,
               n_ambiguous_L=sum(len(s) > 1 for s in by_L.values()),
               reported=dict(F_ref=rep["F_ref"], L_efpd=rep["L_efpd"], cost=rep["cost"], pbpr=rep["pbpr"],
                             sdm=rep["sdm"], ext=ext_of(rep["L_efpd"]), cycles=design(rep)),
               fittest_cycles=design(out["fittest"][1]), hof_cycles=[design(r) for _, r in out["hof"]])
    with open(os.path.join(od, f"count220_seed{seed}.json"), "w") as f:
        json.dump(rec, f, indent=1)
    print(json.dumps({k: v for k, v in rec.items() if k not in ("hof_cycles", "fittest_cycles")}))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

### 6.3 Recording the 2.1.0 rows (`record_rows_210.py`)

Runs one preset seed on M3.4's 2.1.0 worktree and keeps every model call's inputs and a digest of every output row.

```python
"""Record every loading one gatool seed evaluates on toybwr 2.1.0, with per-row digests of every
output (M3.4b row-level check, part 1 of 2).

Runs one preset seed in this process (M3.4's worktree, commit 3cfbf1c with toybwr 2.1.0) with a
read-only wrapper around ``toybwr.model.ToyBWR._evaluate_loading``. Per model call it keeps a copy of
the inputs (t, E0, fresh, cost, n_fresh), the model's settings (identifier, n_steps, dE,
efpd_per_gwdt, k_target, ctl, lim), and per output key: for a per-row array (first dimension P) a
16-byte BLAKE2b digest of each row's raw bytes (with dtype and row shape), else the value's repr.
It also keeps each row's L_efpd and last-state k-eff as numbers.

Usage: python3 -I record_rows_210.py <worktree 2.1.0> <preset> <seed> <out_dir>
Writes <out_dir>/run_seed<k>.json (gatool's, to check the run is M3.4's) and
<out_dir>/rows_seed<k>.npz plus <out_dir>/rows_seed<k>.json (calls and non-row values).
Exit code 1 if gatool reports a failed seed.
"""
import hashlib
import json
import os
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):   # one BLAS thread (F-0063)
    os.environ.setdefault(_v, "1")


def row_digests(r, P, np):
    """Per output key of result dict r: (P,) array of 16-byte digests, or the repr of a non-row value.

    Args:
        r: an ``_evaluate_loading`` result.  P: the batch size.  np: numpy.

    Returns:
        (digests {key: list of P bytes}, other {key: repr string}).
    """
    dig, other = {}, {}
    for k, v in r.items():
        if isinstance(v, np.ndarray) and v.ndim >= 1 and v.shape[0] == P:
            a = np.ascontiguousarray(v)
            tag = f"{a.dtype.str}{a.shape[1:]}".encode()
            dig[k] = [hashlib.blake2b(tag + a[i].tobytes(), digest_size=16).digest() for i in range(P)]
        else:
            other[k] = repr(v)
    return dig, other


def settings(m):
    """The model attributes a replay must match (repr strings)."""
    return dict(version=m.version, n_steps=m.n_steps, dE=repr(m.dE), efpd=repr(m.efpd_per_gwdt),
                k_target=repr(m.k_target), ctl=repr(sorted(m.ctl.items())), lim=repr(sorted(m.lim.items())))


def main(argv):
    """Run one seed with the recording wrapper and write the record files."""
    wt, name, seed, od = argv[0], argv[1], int(argv[2]), argv[3]
    sys.path.insert(0, wt)
    import numpy as np
    import toybwr.model as TM
    import gatool

    calls, T, E0s, FR, CO, NF, keys, D, L, K = [], [], [], [], [], [], None, [], [], []
    orig = TM.ToyBWR._evaluate_loading

    def recorded(self, t, E0, fresh, cost, n_fresh):
        """Call the original unchanged; copy its inputs and digest its outputs."""
        args = [None if x is None else np.array(x, copy=True) for x in (t, E0, fresh, cost, n_fresh)]
        r = orig(self, t, E0, fresh, cost, n_fresh)
        nonlocal keys
        P = len(r["L_efpd"])
        dig, other = row_digests(r, P, np)
        if keys is None:
            keys = sorted(dig)
        if sorted(dig) != keys:
            raise RuntimeError(f"row keys changed: {sorted(dig)} vs {keys}")
        calls.append(dict(P=P, none=[x is None for x in args], other=other, settings=settings(self)))
        T.append(args[0]); E0s.append(args[1])
        FR.append(np.zeros(args[0].shape, bool) if args[2] is None else args[2])
        CO.append(np.zeros(P) if args[3] is None else args[3]); NF.append(np.zeros(P, np.int64) if args[4] is None else args[4])
        D.append(np.array([[dig[k][i] for k in keys] for i in range(P)], dtype="S16"))
        L.append(r["L_efpd"].copy()); K.append(r["keff"][:, -1].copy())
        return r

    TM.ToyBWR._evaluate_loading = recorded
    os.makedirs(od, exist_ok=True)
    res = gatool.run(gatool.config(preset=name, core=240, seeds=[seed], run={"workers": 1, "out": od}))
    if any("error" in r for r in res):
        return 1
    np.savez_compressed(os.path.join(od, f"rows_seed{seed}.npz"), t=np.concatenate(T), E0=np.concatenate(E0s),
                        fresh=np.concatenate(FR), cost=np.concatenate(CO), n_fresh=np.concatenate(NF),
                        dig=np.concatenate(D), L_efpd=np.concatenate(L), keff_last=np.concatenate(K))
    with open(os.path.join(od, f"rows_seed{seed}.json"), "w") as f:
        json.dump(dict(preset=name, seed=seed, keys=keys, calls=calls), f)
    print(f"{name} seed {seed}: {len(calls)} calls, {sum(c['P'] for c in calls)} rows, row keys {keys}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

### 6.4 Replaying the rows on 2.2.0 (`replay_rows_220.py`)

```python
"""Re-evaluate on toybwr 2.2.0 every loading recorded on 2.1.0 and compare row by row (M3.4b
row-level check, part 2 of 2).

Reads <rec_dir>/rows_seed<k>.npz and .json written by record_rows_210.py, builds the 240 core's
default model from the 2.2.0 worktree, and replays the recorded model calls in their order and with
their batches (``ToyBWR._evaluate_loading`` with the same arrays; a batch is kept whole because the
solver's iterations can depend on the whole batch). Then, per row, with ``cap`` the 2.1.0 cap
``(n_steps + 2) * dE * efpd_per_gwdt``:
  * below the old cap (2.1.0 ``L_efpd`` < cap - 1e-6): every output key of 2.1.0 must have the same
    16-byte digest of its raw bytes on 2.2.0 (bit-identical), and ``L_extrapolated`` must equal
    2.1.0's ``keff[:, -1] >= k_target``;
  * at the old cap (|L_efpd - cap| <= 1e-6 on 2.1.0): 2.2.0's ``L_efpd`` >= cap - 1e-6 and
    ``L_extrapolated`` true; the keys whose digests differ are listed (expected: L_efpd only, and
    shortfall if it were not 0).
Non-row values (``n_lim``, ``model_version``, ``p_haling`` if None) are compared per call.

Usage: python3 -I replay_rows_220.py <worktree 2.2.0> <rec_dir> <seed> <out_json>
Prints the summary and writes it to out_json.
Assumes the recording's model settings equal the 2.2.0 default model's (checked: reported).
"""
import json
import os
import sys
from collections import Counter

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):   # one BLAS thread (F-0063)
    os.environ.setdefault(_v, "1")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def main(argv):
    """Replay, compare and write the summary."""
    wt, rec, seed, out = argv[0], argv[1], int(argv[2]), argv[3]
    sys.path.insert(0, wt)
    import numpy as np
    from toybwr import ToyBWR
    from toybwr.model import core_data_path
    from toybwr.version import MODEL_VERSION
    from record_rows_210 import row_digests, settings

    meta = json.load(open(os.path.join(rec, f"rows_seed{seed}.json")))
    with np.load(os.path.join(rec, f"rows_seed{seed}.npz")) as f:
        z = {k: f[k] for k in f.files}      # read each array once (NpzFile decompresses on every access)
    keys = meta["keys"]
    m = ToyBWR(core_data_path(240))
    s22 = settings(m)
    cap = (m.n_steps + 2) * m.dE * m.efpd_per_gwdt
    set_diff = Counter()
    for c in meta["calls"]:
        for k, v in c["settings"].items():
            if v != s22[k]:
                set_diff[(k, v if k == "version" else "differs")] += 1
    o, other_diff = 0, Counter()
    new_keys = None
    L21, L22 = z["L_efpd"], np.empty(len(z["L_efpd"]))
    EXT, XE = np.zeros(len(L21), bool), np.zeros(len(L21))
    rowdiff = np.zeros((len(L21), len(keys)), bool)
    for c in meta["calls"]:
        P = c["P"]
        sl = slice(o, o + P)
        args = [None if n else z[k][sl] for k, n in zip(("t", "E0", "fresh", "cost", "n_fresh"), c["none"])]
        r = m._evaluate_loading(*args)
        dig, other = row_digests(r, P, np)
        if new_keys is None:
            new_keys = sorted(dig)
        for k in keys:
            rowdiff[sl, keys.index(k)] = np.array(dig[k], dtype="S16") != z["dig"][sl, keys.index(k)]
        for k, v in c["other"].items():
            if other.get(k) != v:
                other_diff[k] += 1
        L22[sl], EXT[sl], XE[sl] = r["L_efpd"], r["L_extrapolated"], r["L_extrap_efpd"]
        o += P
    below = L21 < cap - 1e-6
    at = np.abs(L21 - cap) <= 1e-6
    past21 = z["keff_last"] >= m.k_target
    res = dict(
        model_version=MODEL_VERSION, identifier=m.version, seed=seed, rec=rec, n_calls=len(meta["calls"]),
        n_rows=int(len(L21)), row_keys_210=keys, row_keys_220=new_keys,
        settings_differing=[[*k, n] for k, n in set_diff.items()],
        nonrow_values_differing_calls=dict(other_diff),
        n_below=int(below.sum()), n_at=int(at.sum()), n_other=int((~below & ~at).sum()),
        below_rows_any_key_differs=int(rowdiff[below].any(axis=1).sum()),
        below_keys_differing={k: int(rowdiff[below, i].sum()) for i, k in enumerate(keys) if rowdiff[below, i].any()},
        below_ext_vs_210_keff_test_disagree=int((EXT[below] != past21[below]).sum()),
        below_ext_true=int(EXT[below].sum()), below_extrap_efpd_max=float(XE[below].max()),
        at_L220_ge_cap=int((L22[at] >= cap - 1e-6).sum()), at_L220_gt_cap=int((L22[at] > cap + 1e-6).sum()),
        at_ext_true=int(EXT[at].sum()),
        at_keys_differing={k: int(rowdiff[at, i].sum()) for i, k in enumerate(keys) if rowdiff[at, i].any()},
        at_L220_min=float(L22[at].min()) if at.any() else None, at_L220_max=float(L22[at].max()) if at.any() else None,
        at_L220_median=float(np.median(L22[at])) if at.any() else None,
        at_extrap_efpd_min=float(XE[at].min()) if at.any() else None,
        at_extrap_efpd_max=float(XE[at].max()) if at.any() else None,
        L22_minus_L21_max_below=float(np.abs(L22[below] - L21[below]).max()))
    with open(out, "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

### 6.5 The job list (`run_all_220.sh`)

Two workers; a job whose output exists is skipped, so the same command resumes after a stop.

```bash
#!/bin/bash
# M3.4b: the row-level replays and every gatool job on the 2.2.0 worktree, 2 workers.
# A job whose output exists is skipped (resume). Usage: ./run_all_220.sh [runs folder name, default runs]
W=/home/user/gatool-proto/m3.4b-work; WT=/home/user/gatool-proto/m3.4b; R=${1:-runs}
job() {  # replay <preset> | <name> <core> <seed> [n_gen]
  cd $WT
  if [ "$1" = replay ]; then
    o=$W/$R/replay_$2_seed0.json; [ -f $o ] && exit 0; mkdir -p $W/$R
    python3 -I $W/replay_rows_220.py $WT $W/rows210/$2 0 $o > $W/$R/replay_$2.log 2>&1; exit
  fi
  od=$W/$R/$1_$2${4:+_g$4}
  [ -f $od/count220_seed$3.json ] && exit 0
  mkdir -p $od
  python3 -I $W/count_extrap_220.py $WT $1 $2 $3 $od $4 > $od/log_seed$3.txt 2>&1
}
export -f job; export W WT R
{
  echo "replay specpga"; echo "replay cpga"
  for p in reference afga ssga cpga; do for s in 0 1; do echo "$p 240 $s"; done; done
  for s in 0 1 2 3 4 5 6 7 8 9; do echo "specpga 240 $s"; done
  for c in 560 764; do for p in reference cp; do echo "$p $c 0 10"; done; done
} | xargs -P 2 -L 1 bash -c 'job "$@"' _
echo ALLDONE
```

### 6.6 The four presets against the stored runs (`check_presets4.py`)

```python
"""Compare the 2.2.0 runs of reference, afga, ssga and cpga, seeds 0 and 1, with the stored module
runs: M4.2a's comparison (tests/gatool/test_presets.py at 436fc20), plus M3.4's reported-design check.

Usage (from the 2.2.0 worktree, whose results/ holds the stored runs):
    python3 -I check_presets4.py <worktree> <runs folder>
<runs folder>/<preset>_240/run_seed<k>.json are the gatool run files. The test module's own functions
are called with these runs in place of its fixture (which would also run specpga); each prints PASS
or the assertion that failed. Then, per preset and seed: the reported design against the stored one
(cyc_L_efpd, L_efpd, pbpr, sdm, cost, and F_ref where stored F is F_ref), the run's model identifier
and its warning codes.
"""
import importlib.util
import json
import os
import sys

wt, runs_dir = sys.argv[1], sys.argv[2]
sys.path.insert(0, wt)
spec = importlib.util.spec_from_file_location("test_presets", os.path.join(wt, "tests/gatool/test_presets.py"))
TP = importlib.util.module_from_spec(spec)
spec.loader.exec_module(TP)
P4 = ("reference", "afga", "ssga", "cpga")
runs = {p: [json.load(open(f"{runs_dir}/{p}_240/run_seed{k}.json")) for k in TP.SEEDS] for p in P4}


def attempt(label, fn, *a):
    """Call one test function and print PASS or the failure."""
    try:
        fn(*a)
        print(f"{label}: PASS")
    except AssertionError as e:
        print(f"{label}: FAIL {e!r}")


for p, folder in (("reference", ("ssga-bwr", "reference-ga")), ("afga", ("afga",)), ("cpga", ("cpga",))):
    attempt(f"test_best_design_presets[{p}]", TP.test_best_design_presets, runs, p, folder)
attempt("test_ssga_preset", TP.test_ssga_preset, runs)

STORED = {"reference": ("results/ssga-bwr/reference-ga", "best"), "cpga": ("results/cpga", "best"),
          "afga": ("results/afga", "best"), "ssga": ("results/ssga-bwr", "final")}
for p in P4:
    d, k = STORED[p]
    for s, g in zip(TP.SEEDS, runs[p]):
        st, r = json.load(open(os.path.join(wt, d, f"run_seed{s}.json")))[k], g["reported"]
        same = all(st[x] == r[x] for x in ("cyc_L_efpd", "L_efpd", "pbpr", "sdm", "cost"))
        if p in ("cpga", "reference"):
            same = same and st["F"] == r["F_ref"]
        print(f"{p:9s} seed {s}: reported == stored {same}; model {g['model_version']}; "
              f"warnings {[w[0] for w in g['warnings']]}")
```

### 6.7 Leaf-by-leaf comparison of run files (`cmp_runfiles.py`)

```python
"""List every JSON path whose value differs between two gatool run files (M3.4b).

Usage: python3 -I cmp_runfiles.py <runs A> <runs B> <name>_240 <seed> [<seed> ...]
Compares <runs A>/<name>_240/run_seed<k>.json with the same file under <runs B> leaf by leaf and
prints the number of leaves and the differing paths (lists are compared item by item); paths under
``.config.fuel`` are collapsed to one entry with their count (the M4.2a fuel record).
"""
import json
import sys


def leaves(x, p=""):
    """Yield (path, value) for every leaf of a JSON value."""
    if isinstance(x, dict):
        for k in x:
            yield from leaves(x[k], f"{p}.{k}")
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from leaves(v, f"{p}[{i}]")
    else:
        yield p, x


a_root, b_root, name, seeds = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
for s in seeds:
    a = dict(leaves(json.load(open(f"{a_root}/{name}/run_seed{s}.json"))))
    b = dict(leaves(json.load(open(f"{b_root}/{name}/run_seed{s}.json"))))
    diff = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))
    fuel = [k for k in diff if k.startswith(".config.fuel")]
    diff = [k for k in diff if not k.startswith(".config.fuel")] + ([f".config.fuel.* ({len(fuel)} leaves)"] if fuel else [])
    print(f"{name} seed {s}: {len(a)} / {len(b)} leaves; differing: {diff}")
```

### 6.8 The count table (`collect220.py`)

```python
"""Tabulate the M3.4b count files (count220_seed<k>.json), with M3.4's 2.1.0 counts beside them.

Usage: python3 -I collect220.py <runs folder> <M3.4 runs folder>
Per run folder and seed: model rows, rows extrapolated on 2.2.0 (L_extrapolated), of them in the last
scored cycle, rows at or past the 2.1.0 cap, k-eff/flag disagreements, largest L_extrap_efpd and
L_efpd; and from M3.4's count_seed<k>.json for the same job (if any): rows, past the window, at the
cap. Then the reported design's per-cycle extrapolation (cycles with L_extrapolated true, with
L_extrap_efpd) and the number of kept designs (fittest and hall of fame) with any cycle extrapolated
or at or past the old cap.
"""
import glob
import json
import os
import sys

root, old = sys.argv[1], sys.argv[2]
print("| run | seed | rows | extrapolated | of them last cycle | at/past old cap | of them last cycle | disagree "
      "| max L_extrap_efpd | max L_efpd | 2.1.0 rows | 2.1.0 past window | 2.1.0 at cap | reported: extrapolated "
      "cycles (L_extrap_efpd) | reported cycles at/past old cap | kept designs with a cycle at/past old cap |")
print("|---|" + "---|" * 15)
for d in sorted(glob.glob(os.path.join(root, "*"))):
    for f in sorted(glob.glob(os.path.join(d, "count220_seed*.json")), key=lambda f: int(f.split("seed")[-1][:-5])):
        c = json.load(open(f))
        of = os.path.join(old, os.path.basename(d), f"count_seed{c['seed']}.json")
        o = json.load(open(of)) if os.path.exists(of) else None
        cap = c["oldcap_efpd"] - 1e-6
        rep = c["reported"]["cycles"]
        ext = ", ".join(f"c{i + 1} ({x[2]:.1f})" for i, x in enumerate(rep) if x[1]) or "-"
        if any(x[1] is None for x in rep):
            ext += " [some cycles not mapped]"
        ge = ",".join(f"c{i + 1}" for i, x in enumerate(rep) if x[0] >= cap) or "-"
        kept = [c["fittest_cycles"]] + c["hof_cycles"]
        nk = sum(any(x[0] >= cap for x in k) for k in kept)
        print(f"| {os.path.basename(d)} | {c['seed']} | {c['n_rows']} | {c['n_ext']} | {c['n_ext_last']} | "
              f"{c['n_ge_oldcap']} | {c['n_ge_oldcap_last']} | {c['n_disagree']} | {c['max_L_extrap_efpd']:.2f} | "
              f"{c['max_L_efpd']:.2f} | " + (f"{o['n_rows']} | {o['n_past']} | {o['n_cap']}" if o else "- | - | -")
              + f" | {ext} | {ge} | {nk} of {len(kept)} |")
```

### 6.9 `specpga` per seed and the S§9.1 comparison (`s91.py`)

```python
"""specpga on toybwr 2.2.0 against the stored runs: per-seed table and the S§9.1 comparison (M3.4b).

Usage (from the 2.2.0 worktree, whose results/ holds the stored runs):
    python3 -I s91.py <worktree> <specpga 2.2.0 run folder>
The folder holds gatool's run_seed<k>.json and summary.json, and count220_seed<k>.json of
count_extrap_220.py. Per seed it prints: whether the reported design equals the stored one
(cyc_L_efpd, L_efpd, pbpr, sdm, cost and F_ref against stored F, exact), whether its genome equals
the stored best_genome (the same design, whatever its per-cycle lengths), F_ref, EFPD, cost, PBPR, SDM,
the model's L_extrapolated and L_extrap_efpd for the reported L_efpd, and the reported design's
cycles past the window and at or past the 2.1.0 cap. Then the S§9.1 figures: mean and SD of each of
F_ref, L_efpd, cost, pbpr, sdm, Welch's t (2.2.0 minus stored) by gatool.compare.welch, and the mean
best F_ref at generations 10, 25, 50, 75, read by gatool.compare._load_folder (both sides).
"""
import json
import os
import sys

import numpy as np

wt, d = sys.argv[1], sys.argv[2]
sys.path.insert(0, wt)
from gatool.compare import _load_folder, welch   # noqa: E402  (the tool's own loader and Welch t)

st_dir = os.path.join(wt, "results/specpga")
print("| seed | reported = stored | genome = stored | F_ref | EFPD | cost | PBPR | SDM | L_extrapolated | L_extrap_efpd | "
      "cycles past window | cycles at/past old cap | stored F_ref | stored EFPD |")
print("|---|" + "---|" * 13)
for s in range(10):
    sd = json.load(open(os.path.join(st_dir, f"run_seed{s}.json")))
    st = sd["best"]
    r = json.load(open(os.path.join(d, f"run_seed{s}.json")))["reported"]
    c = json.load(open(os.path.join(d, f"count220_seed{s}.json")))
    same = all(st[x] == r[x] for x in ("cyc_L_efpd", "L_efpd", "pbpr", "sdm", "cost")) and st["F"] == r["F_ref"]
    gen = sd["best_genome"] == {x: r["genome"][x] for x in sd["best_genome"]}
    ext = c["reported"]["ext"]
    cyc = c["reported"]["cycles"]
    past = ",".join(str(i + 1) for i, x in enumerate(cyc) if x[1])
    ge = ",".join(str(i + 1) for i, x in enumerate(cyc) if x[0] >= c["oldcap_efpd"] - 1e-6)
    print(f"| {s} | {same} | {gen} | {r['F_ref']:.3f} | {r['L_efpd']:.2f} | {r['cost']:.1f} | {r['pbpr']:.4f} | "
          f"{r['sdm']:.4f} | {ext[0] if ext else 'n/a'} | {f'{ext[1]:.2f}' if ext else 'n/a'} | {past or '-'} | "
          f"{ge or '-'} | {st['F']:.3f} | {st['L_efpd']:.2f} |")

rows_n, hist_n, models_n, _, _ = _load_folder(d)
rows_s, hist_s, models_s, _, _ = _load_folder(st_dir)
print(f"\n2.2.0 runs: {len(rows_n)} seeds, models {sorted(models_n)}; stored: {len(rows_s)} seeds, models {sorted(models_s)}")
print("\n| figure | 2.2.0 mean | 2.2.0 SD | stored mean | stored SD | Welch t (2.2.0 - stored) |")
print("|---|---|---|---|---|---|")
for k in ("F_ref", "L_efpd", "cost", "pbpr", "sdm"):
    a, b = np.array([x[k] for x in rows_n], float), np.array([x[k] for x in rows_s], float)
    print(f"| {k} | {a.mean():.4f} | {a.std(ddof=1):.4f} | {b.mean():.4f} | {b.std(ddof=1):.4f} | {welch(a, b):+.2f} |")
print("\n| mean best F_ref at generation | 10 | 25 | 50 | 75 |")
print("|---|---|---|---|---|")
for lab, h in (("2.2.0", hist_n), ("stored", hist_s)):
    H = np.array([h[s] for s in sorted(h)])
    print(f"| {lab} ({len(H)} seeds, {H.shape[1]} generations) | " + " | ".join(f"{H[:, g].mean():.3f}" for g in (10, 25, 50, 75)) + " |")
```

### 6.9b S§9.1 part 2: generation means within two standard errors (`s91b.py`)

```python
"""S§9.1 part 2 for specpga on toybwr 2.2.0: generation means against two standard errors (M3.4b, Cell R4b).

Usage (from the 2.2.0 worktree, whose results/ holds the stored runs):
    python3 -I s91b.py <worktree> <specpga 2.2.0 run folder>

Reads both sides with gatool.compare._load_folder, the loader and history key of s91.py (Cell R4):
the stored side's per-generation best F_ref comes from results/specpga, the 2.2.0 side's from the
run folder's run_seed<k>.json. For generations 10, 25, 50 and 75 it prints the stored 10 seeds'
mean best F_ref, its sample standard deviation (ddof=1), its standard error SD / sqrt(n), the 2.2.0
mean, the difference (2.2.0 minus stored), the difference in standard errors, and "pass" when
|difference| <= 2 SE (S§9.1 item 2), else "fail". Prints one overall line.

Parameters: argv[1] worktree path; argv[2] the 2.2.0 specpga run folder.
Returns: nothing; prints Markdown tables to stdout.
Raises: whatever _load_folder raises on a missing or malformed run file; AssertionError if the two
sides do not have the same seeds or a history shorter than 76 generations.
Assumption: history index g is generation g (generation 0 first), as in s91.py.
"""
import os
import sys

import numpy as np

wt, d = sys.argv[1], sys.argv[2]
sys.path.insert(0, wt)
from gatool.compare import _load_folder   # noqa: E402  (the tool's own loader, as in Cell R4)

_, hist_n, _, _, _ = _load_folder(d)
_, hist_s, _, _, _ = _load_folder(os.path.join(wt, "results/specpga"))
assert sorted(hist_n) == sorted(hist_s), (sorted(hist_n), sorted(hist_s))
Hn = np.array([hist_n[s] for s in sorted(hist_n)], float)
Hs = np.array([hist_s[s] for s in sorted(hist_s)], float)
assert Hn.shape[1] >= 76 and Hs.shape[1] >= 76, (Hn.shape, Hs.shape)
n = Hs.shape[0]
print(f"seeds: stored {sorted(hist_s)}, 2.2.0 {sorted(hist_n)}; generations: stored {Hs.shape[1]}, 2.2.0 {Hn.shape[1]}\n")
print("| generation | stored mean | stored SD | stored SE | 2.2.0 mean | difference (2.2.0 - stored) | difference / SE | 2 SE | result |")
print("|---|---|---|---|---|---|---|---|---|")
ok = []
for g in (10, 25, 50, 75):
    m, sd = Hs[:, g].mean(), Hs[:, g].std(ddof=1)
    se = sd / np.sqrt(n)
    mn = Hn[:, g].mean()
    diff = mn - m
    ok.append(abs(diff) <= 2 * se)
    print(f"| {g} | {m:.4f} | {sd:.4f} | {se:.4f} | {mn:.4f} | {diff:+.4f} | {diff / se:+.2f} | {2 * se:.4f} | "
          f"{'pass' if ok[-1] else 'fail'} |")
print(f"\npart 2: {sum(ok)} of 4 generations within two standard errors -> {'pass' if all(ok) else 'fail'}")
```

### 6.10 What changed in each `specpga` run against 2.1.0 (`specpga_diff220.py`)

```python
"""Per specpga seed: how the 2.2.0 run file differs from M3.4's 2.1.0 run file, and whether the best-F
history of each side equals the stored one (M3.4b).

Usage (from the 2.2.0 worktree, whose results/ holds the stored runs):
    python3 -I specpga_diff220.py <M3.4 runs folder> <M3.4b runs folder>
Per seed it prints the number of differing leaves of the two run files grouped by top-level key
(lists collapsed), the reported design's differing leaves if fewer than 5, and whether the history's
F_ref_of_best equals the stored history's best_F (the key gatool.compare reads for a stored run) on
2.1.0 and on 2.2.0, with the number of generations that differ on 2.2.0.
"""
import collections
import json
import re
import sys



def leaves(x, p=""):
    """Yield (path, value) for every leaf of a JSON value (as in cmp_runfiles.py)."""
    if isinstance(x, dict):
        for k in x:
            yield from leaves(x[k], f"{p}.{k}")
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from leaves(v, f"{p}[{i}]")
    else:
        yield p, x


old, new = sys.argv[1], sys.argv[2]
for s in range(10):
    a = dict(leaves(json.load(open(f"{old}/specpga_240/run_seed{s}.json"))))
    b = dict(leaves(json.load(open(f"{new}/specpga_240/run_seed{s}.json"))))
    diff = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))
    groups = collections.Counter(re.sub(r"\[\d+\]", "[]", k).split(".")[1] for k in diff)
    rep = [k for k in diff if k.startswith(".reported")]
    st = [h["best_F"] for h in json.load(open(f"results/specpga/run_seed{s}.json"))["history"]]
    h21 = [h["F_ref_of_best"] for h in json.load(open(f"{old}/specpga_240/run_seed{s}.json"))["history"]]
    h22 = [h["F_ref_of_best"] for h in json.load(open(f"{new}/specpga_240/run_seed{s}.json"))["history"]]
    print(f"seed {s}: {len(diff)} leaves differ {dict(groups)}; reported: "
          + (", ".join(f"{k} {a.get(k)!r} -> {b.get(k)!r}" for k in rep) if len(rep) < 5 else f"{len(rep)} leaves")
          + f"; best-F history = stored: 2.1.0 {h21 == st}, 2.2.0 {h22 == st} ({sum(x != y for x, y in zip(h22, st))} of {len(st)} generations differ)")
```

### 6.11 The clean-rerun comparison (`cmp_rerun220.py`)

```python
"""Compare a clean rerun of every M3.4b job with the first run (M3.4b, notebook cell R7).

Usage: python3 -I cmp_rerun220.py <runs folder> <rerun folder> [<rows210 folder> <rows210 rerun folder>]
Compares, for every count220_seed<k>.json and replay_<preset>_seed0.json of the first folder, the
same file in the rerun field by field (``wall_s`` excepted), and every gatool run_seed<k>.json leaf by
leaf (``time_s``, ``config.run.out`` and the folder name in ``.warnings`` excepted). With the two
rows210 folders, it also compares the 2.1.0 recordings: every array of rows_seed0.npz and the whole
rows_seed0.json. Prints the files compared and every difference; ends with the number of differences.
Raises FileNotFoundError if a rerun file is missing.
"""
import glob
import json
import os
import sys

import numpy as np


def leaves(x, p=""):
    """Yield (path, value) for every leaf of a JSON value."""
    if isinstance(x, dict):
        for k in x:
            yield from leaves(x[k], f"{p}.{k}")
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from leaves(v, f"{p}[{i}]")
    else:
        yield p, x


a_root, b_root = sys.argv[1], sys.argv[2]
n_files, diffs = 0, []
for fa in sorted(glob.glob(os.path.join(a_root, "**", "*.json"), recursive=True)):
    rel = os.path.relpath(fa, a_root)
    base = os.path.basename(fa)
    if not (base.startswith(("count220_seed", "replay_", "run_seed"))):
        continue                                   # summary.json repeats the run files
    a = dict(leaves(json.load(open(fa))))
    b = dict(leaves(json.load(open(os.path.join(b_root, rel)))))
    skip = {".wall_s", ".time_s", ".config.run.out"}
    d = [k for k in sorted(set(a) | set(b)) if k not in skip and a.get(k) != b.get(k)
         and not (k.startswith(".warnings") and str(a.get(k)).replace(a_root, b_root) == str(b.get(k)))]
    n_files += 1
    diffs += [f"{rel}: {k}" for k in d]
print(f"json files compared: {n_files}")
if len(sys.argv) > 4:
    ra, rb = sys.argv[3], sys.argv[4]
    for p in ("specpga", "cpga"):
        za, zb = np.load(f"{ra}/{p}/rows_seed0.npz"), np.load(f"{rb}/{p}/rows_seed0.npz")
        for k in za.files:
            if not np.array_equal(za[k], zb[k]):
                diffs.append(f"rows210 {p} npz {k}")
        if json.load(open(f"{ra}/{p}/rows_seed0.json")) != json.load(open(f"{rb}/{p}/rows_seed0.json")):
            diffs.append(f"rows210 {p} rows_seed0.json")
        print(f"rows210 {p}: npz arrays {za.files} and rows_seed0.json compared")
for d in diffs:
    print("DIFF", d)
print(f"differences: {len(diffs)}")
```

## 7. Results

### Cell R0: the build

`git diff --stat 433a6d5 -- toybwr` in the worktree is empty; `git diff 0aa00f4 433a6d5 -- toybwr` changes only the comment above `M_U235, M_U238, M_O` in `toybwr/checks.py` (AME2020 to AME2003 source label; the numbers are the same). Outside `toybwr/` the worktree is 436fc20 unchanged.

`python3 -I env220.py /home/user/gatool-proto/m3.4b` (2.2.0):

```text
MODEL_VERSION 2.2.0
core 240: id bwr-toy-2.2.0+data.ad4809074f80; n_steps 7; window 684.782609, old cap 880.434783 EFPD; reference pattern L_efpd 717.420303, L_extrapolated True, L_extrap_efpd 32.637694
  evaluate keys (25): ['E_states', 'E_target', 'L_efpd', 'L_extrap_efpd', 'L_extrapolated', 'R', 'cost', 'cv', 'k_stuck', 'keff', 'keff_rod', 'model_version', 'n_fresh', 'n_lim', 'n_solve_unconverged', 'p_haling', 'pbpr', 'rod_x', 'rpf_boc', 'rpf_max', 'rpf_states', 'sdm', 'search_converged', 'shortfall', 'violations']
core 560: id bwr-toy-2.2.0+data.dcbc85aa4eff; n_steps 7; window 684.782609, old cap 880.434783 EFPD; reference pattern L_efpd 1081.684187, L_extrapolated True, L_extrap_efpd 396.901579
  evaluate keys (25): ['E_states', 'E_target', 'L_efpd', 'L_extrap_efpd', 'L_extrapolated', 'R', 'cost', 'cv', 'k_stuck', 'keff', 'keff_rod', 'model_version', 'n_fresh', 'n_lim', 'n_solve_unconverged', 'p_haling', 'pbpr', 'rod_x', 'rpf_boc', 'rpf_max', 'rpf_states', 'sdm', 'search_converged', 'shortfall', 'violations']
core 764: id bwr-toy-2.2.0+data.8493e4f321f0; n_steps 7; window 684.782609, old cap 880.434783 EFPD; reference pattern L_efpd 1146.276140, L_extrapolated True, L_extrap_efpd 461.493531
  evaluate keys (25): ['E_states', 'E_target', 'L_efpd', 'L_extrap_efpd', 'L_extrapolated', 'R', 'cost', 'cv', 'k_stuck', 'keff', 'keff_rod', 'model_version', 'n_fresh', 'n_lim', 'n_solve_unconverged', 'p_haling', 'pbpr', 'rod_x', 'rpf_boc', 'rpf_max', 'rpf_states', 'sdm', 'search_converged', 'shortfall', 'violations']
```

`python3 -I env220.py /home/user/gatool-proto/m3.4` (2.1.0, for comparison):

```text
MODEL_VERSION 2.1.0
core 240: id bwr-toy-2.1.0+data.2516412fdf24; n_steps 7; window 684.782609, old cap 880.434783 EFPD; reference pattern L_efpd 717.420303
  evaluate keys (23): ['E_states', 'E_target', 'L_efpd', 'R', 'cost', 'cv', 'k_stuck', 'keff', 'keff_rod', 'model_version', 'n_fresh', 'n_lim', 'n_solve_unconverged', 'p_haling', 'pbpr', 'rod_x', 'rpf_boc', 'rpf_max', 'rpf_states', 'sdm', 'search_converged', 'shortfall', 'violations']
core 560: id bwr-toy-2.1.0+data.1906666a4259; n_steps 7; window 684.782609, old cap 880.434783 EFPD; reference pattern L_efpd 880.434783
  evaluate keys (23): ['E_states', 'E_target', 'L_efpd', 'R', 'cost', 'cv', 'k_stuck', 'keff', 'keff_rod', 'model_version', 'n_fresh', 'n_lim', 'n_solve_unconverged', 'p_haling', 'pbpr', 'rod_x', 'rpf_boc', 'rpf_max', 'rpf_states', 'sdm', 'search_converged', 'shortfall', 'violations']
core 764: id bwr-toy-2.1.0+data.a9f9b90bd3d7; n_steps 7; window 684.782609, old cap 880.434783 EFPD; reference pattern L_efpd 880.434783
  evaluate keys (23): ['E_states', 'E_target', 'L_efpd', 'R', 'cost', 'cv', 'k_stuck', 'keff', 'keff_rod', 'model_version', 'n_fresh', 'n_lim', 'n_solve_unconverged', 'p_haling', 'pbpr', 'rod_x', 'rpf_boc', 'rpf_max', 'rpf_states', 'sdm', 'search_converged', 'shortfall', 'violations']
```

2.2.0 adds exactly two evaluate keys, `L_extrapolated` and `L_extrap_efpd` (25 against 23). The window and old cap are unchanged. The 240 reference pattern's `L_efpd` is unchanged (717.420303, extrapolated by 32.64 EFPD, below the old cap). The 560 and 764 reference patterns move from the old cap (880.43) to 1081.68 and 1146.28 EFPD, as NOTE-TOYBWR-220 states.

### Cell R1: part (1), the four presets, seeds 0 and 1

`python3 -I ../m3.4b-work/check_presets4.py $PWD /home/user/gatool-proto/m3.4b-work/runs` (from the worktree):

```text
test_best_design_presets[reference]: PASS
test_best_design_presets[afga]: PASS
test_best_design_presets[cpga]: PASS
test_ssga_preset: PASS
reference seed 0: reported == stored True; model bwr-toy-2.2.0+data.ad4809074f80; warnings ['W1', 'W4']
reference seed 1: reported == stored True; model bwr-toy-2.2.0+data.ad4809074f80; warnings ['W1', 'W4']
afga      seed 0: reported == stored True; model bwr-toy-2.2.0+data.ad4809074f80; warnings ['W1', 'W4']
afga      seed 1: reported == stored True; model bwr-toy-2.2.0+data.ad4809074f80; warnings ['W1', 'W4']
ssga      seed 0: reported == stored True; model bwr-toy-2.2.0+data.ad4809074f80; warnings ['W1', 'W4']
ssga      seed 1: reported == stored True; model bwr-toy-2.2.0+data.ad4809074f80; warnings ['W1', 'W4']
cpga      seed 0: reported == stored True; model bwr-toy-2.2.0+data.ad4809074f80; warnings ['W1', 'W4']
cpga      seed 1: reported == stored True; model bwr-toy-2.2.0+data.ad4809074f80; warnings ['W1', 'W4']
```

Leaf by leaf against M3.4's 2.1.0 run files (`cmp_runfiles.py /home/user/gatool-proto/m3.4-work/runs runs <name> <seeds>`; also the two short `reference` runs of R6):

```text
reference_240 seed 0: 2904 / 3087 leaves; differing: ['.config.run.out', '.config_hash', '.git_commit', '.model_version', '.time_s', '.warnings[0][1]', '.config.fuel.* (190 leaves)']
reference_240 seed 1: 2904 / 3087 leaves; differing: ['.config.run.out', '.config_hash', '.git_commit', '.model_version', '.time_s', '.warnings[0][1]', '.config.fuel.* (190 leaves)']
afga_240 seed 0: 2904 / 3087 leaves; differing: ['.config.run.out', '.config_hash', '.git_commit', '.model_version', '.time_s', '.warnings[0][1]', '.config.fuel.* (190 leaves)']
afga_240 seed 1: 2904 / 3087 leaves; differing: ['.config.run.out', '.config_hash', '.git_commit', '.model_version', '.time_s', '.warnings[0][1]', '.config.fuel.* (190 leaves)']
ssga_240 seed 0: 3286 / 3469 leaves; differing: ['.config.run.out', '.config_hash', '.git_commit', '.model_version', '.time_s', '.warnings[0][1]', '.config.fuel.* (190 leaves)']
ssga_240 seed 1: 3286 / 3469 leaves; differing: ['.config.run.out', '.config_hash', '.git_commit', '.model_version', '.time_s', '.warnings[0][1]', '.config.fuel.* (190 leaves)']
cpga_240 seed 0: 3905 / 4088 leaves; differing: ['.config.run.out', '.config_hash', '.git_commit', '.model_version', '.time_s', '.warnings[0][1]', '.config.fuel.* (190 leaves)']
cpga_240 seed 1: 3905 / 4088 leaves; differing: ['.config.run.out', '.config_hash', '.git_commit', '.model_version', '.time_s', '.warnings[0][1]', '.config.fuel.* (190 leaves)']
reference_560_g10 seed 0: 4894 / 5077 leaves; differing: ['.config.run.out', '.config_hash', '.git_commit', '.model_version', '.time_s', '.warnings[0][1]', '.config.fuel.* (190 leaves)']
reference_764_g10 seed 0: 6653 / 6836 leaves; differing: ['.config.run.out', '.config_hash', '.git_commit', '.model_version', '.time_s', '.warnings[0][1]', '.config.fuel.* (190 leaves)']
```

Every M4.2a paired-field test passes, every reported design equals the stored one, and every run file equals M3.4's 2.1.0 run except in provenance: the output folder, the config hash, the git commit, the model identifier, the wall time, the text of warning W1 (which names the model identifier), and the fuel record that M4.2a added to the config (436fc20 against 3cfbf1c; 183 leaves more). The only warnings are W1 ("no stored results on this core", because the 2.2.0 identifier is not a verified 240 identifier; expected) and W4 (one seed per run).

### Cell R2: part (2), row-level check of `specpga` and `cpga` seed 0

`replay_rows_220.py /home/user/gatool-proto/m3.4b <rec dir> 0 <out>`, `cpga`:

```text
{
 "model_version": "2.2.0",
 "identifier": "bwr-toy-2.2.0+data.ad4809074f80",
 "seed": 0,
 "rec": "/home/user/gatool-proto/m3.4b-work/rows210/cpga",
 "n_calls": 547,
 "n_rows": 32110,
 "row_keys_210": [
  "E_states",
  "E_target",
  "L_efpd",
  "R",
  "cost",
  "cv",
  "k_stuck",
  "keff",
  "keff_rod",
  "n_fresh",
  "n_solve_unconverged",
  "p_haling",
  "pbpr",
  "rod_x",
  "rpf_boc",
  "rpf_max",
  "rpf_states",
  "sdm",
  "search_converged",
  "shortfall",
  "violations"
 ],
 "row_keys_220": [
  "E_states",
  "E_target",
  "L_efpd",
  "L_extrap_efpd",
  "L_extrapolated",
  "R",
  "cost",
  "cv",
  "k_stuck",
  "keff",
  "keff_rod",
  "n_fresh",
  "n_solve_unconverged",
  "p_haling",
  "pbpr",
  "rod_x",
  "rpf_boc",
  "rpf_max",
  "rpf_states",
  "sdm",
  "search_converged",
  "shortfall",
  "violations"
 ],
 "settings_differing": [
  [
   "version",
   "bwr-toy-2.1.0+data.2516412fdf24",
   547
  ]
 ],
 "nonrow_values_differing_calls": {
  "model_version": 547
 },
 "n_below": 32110,
 "n_at": 0,
 "n_other": 0,
 "below_rows_any_key_differs": 0,
 "below_keys_differing": {},
 "below_ext_vs_210_keff_test_disagree": 0,
 "below_ext_true": 250,
 "below_extrap_efpd_max": 112.01111945335084,
 "at_L220_ge_cap": 0,
 "at_L220_gt_cap": 0,
 "at_ext_true": 0,
 "at_keys_differing": {},
 "at_L220_min": null,
 "at_L220_max": null,
 "at_L220_median": null,
 "at_extrap_efpd_min": null,
 "at_extrap_efpd_max": null,
 "L22_minus_L21_max_below": 0.0
}
```

`specpga`:

```text
{
 "model_version": "2.2.0",
 "identifier": "bwr-toy-2.2.0+data.ad4809074f80",
 "seed": 0,
 "rec": "/home/user/gatool-proto/m3.4b-work/rows210/specpga",
 "n_calls": 547,
 "n_rows": 32250,
 "row_keys_210": [
  "E_states",
  "E_target",
  "L_efpd",
  "R",
  "cost",
  "cv",
  "k_stuck",
  "keff",
  "keff_rod",
  "n_fresh",
  "n_solve_unconverged",
  "p_haling",
  "pbpr",
  "rod_x",
  "rpf_boc",
  "rpf_max",
  "rpf_states",
  "sdm",
  "search_converged",
  "shortfall",
  "violations"
 ],
 "row_keys_220": [
  "E_states",
  "E_target",
  "L_efpd",
  "L_extrap_efpd",
  "L_extrapolated",
  "R",
  "cost",
  "cv",
  "k_stuck",
  "keff",
  "keff_rod",
  "n_fresh",
  "n_solve_unconverged",
  "p_haling",
  "pbpr",
  "rod_x",
  "rpf_boc",
  "rpf_max",
  "rpf_states",
  "sdm",
  "search_converged",
  "shortfall",
  "violations"
 ],
 "settings_differing": [
  [
   "version",
   "bwr-toy-2.1.0+data.2516412fdf24",
   547
  ]
 ],
 "nonrow_values_differing_calls": {
  "model_version": 547
 },
 "n_below": 31198,
 "n_at": 1052,
 "n_other": 0,
 "below_rows_any_key_differs": 0,
 "below_keys_differing": {},
 "below_ext_vs_210_keff_test_disagree": 0,
 "below_ext_true": 13209,
 "below_extrap_efpd_max": 195.64098510352534,
 "at_L220_ge_cap": 1052,
 "at_L220_gt_cap": 1052,
 "at_ext_true": 1052,
 "at_keys_differing": {
  "L_efpd": 1052
 },
 "at_L220_min": 880.4873396787866,
 "at_L220_max": 1194.4838141080672,
 "at_L220_median": 965.661429566926,
 "at_extrap_efpd_min": 195.7047309831344,
 "at_extrap_efpd_max": 509.701205412415,
 "L22_minus_L21_max_below": 0.0
}
```

| Check | `cpga` seed 0 | `specpga` seed 0 |
|---|---|---|
| model calls, rows | 547, 32 110 | 547, 32 250 |
| rows below the old cap on 2.1.0 | 32 110 | 31 198 |
| of them with any output key not bit-identical | 0 | 0 |
| of them with `L_extrapolated` ≠ the 2.1.0 k-eff test | 0 (250 true) | 0 (13 209 true) |
| rows at the old cap on 2.1.0 | 0 | 1 052 |
| of them with 2.2.0 `L_efpd` ≥ cap | – | 1 052 (all above it: 880.49 to 1 194.48, median 965.66 EFPD) |
| of them with `L_extrapolated` true | – | 1 052 (`L_extrap_efpd` 195.70 to 509.70 EFPD) |
| output keys that differ at the cap | – | `L_efpd` only |
| non-row values that differ | `model_version` (every call) | `model_version` (every call) |
| model settings that differ | the identifier only | the identifier only |

No exception. Every row below the old cap is bit-identical in all 21 of 2.1.0's output keys; every row at the old cap gets a larger `L_efpd` and `L_extrapolated` true, and nothing else changes (in particular `shortfall`, as NOTE-TOYBWR-220 states). The 2.1.0 recordings reproduce M3.4's runs: each recording's run file equals M3.4's `run_seed0.json` except in the output folder and wall time.

### Cell R3: part (3), `specpga` seeds 0 to 9 on 2.2.0, per seed

`python3 -I ../m3.4b-work/s91.py $PWD /home/user/gatool-proto/m3.4b-work/runs/specpga_240` (from the worktree), first table. "Cycles past window" are the reported design's cycles with `L_extrapolated` true (cycle 1 is the reference pattern); `L_extrapolated` and `L_extrap_efpd` are for the last scored cycle, whose `L_efpd` is the design's EFPD. "reported = stored" compares `cyc_L_efpd`, `L_efpd`, `pbpr`, `sdm`, `cost` and F_ref exactly; "genome = stored" says whether it is the same design.

```text
| seed | reported = stored | genome = stored | F_ref | EFPD | cost | PBPR | SDM | L_extrapolated | L_extrap_efpd | cycles past window | cycles at/past old cap | stored F_ref | stored EFPD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | False | False | 799.030 | 781.65 | 28.6 | 1.0602 | 0.0100 | True | 96.87 | 1,2,3,4,5,6,7,8 | 3 | 800.108 | 824.71 |
| 1 | False | True | 799.947 | 787.00 | 28.6 | 1.0532 | 0.0105 | True | 102.22 | 1,3,4,5,6,7,8 | 3 | 799.947 | 787.00 |
| 2 | False | False | 799.510 | 785.43 | 28.6 | 1.0771 | 0.0144 | True | 100.65 | 1,2,3,4,5,6,7,8 | - | 800.441 | 595.33 |
| 3 | False | True | 799.054 | 824.06 | 28.6 | 1.1029 | 0.0121 | True | 139.28 | 1,3,4,5,6,7,8 | 3 | 799.054 | 824.06 |
| 4 | True | True | 800.536 | 613.54 | 26.0 | 0.9898 | 0.0229 | False | 0.00 | 1,3 | - | 800.536 | 613.54 |
| 5 | True | True | 799.270 | 787.28 | 28.4 | 1.0893 | 0.0102 | True | 102.50 | 1,2,3,4,5,6,7,8 | - | 799.270 | 787.28 |
| 6 | False | False | 800.158 | 856.42 | 28.6 | 1.0508 | 0.0104 | True | 171.64 | 1,2,3,4,5,6,7,8 | - | 800.042 | 875.94 |
| 7 | True | True | 799.885 | 776.83 | 28.6 | 1.0575 | 0.0151 | True | 92.05 | 1,2,3,4,5,6,7,8 | - | 799.885 | 776.83 |
| 8 | False | False | 801.269 | 926.47 | 29.7 | 0.9647 | 0.0139 | True | 241.69 | 1,2,3,4,5,6,7,8 | 3,4,5,6,7,8 | 801.079 | 794.90 |
| 9 | False | False | 799.216 | 813.94 | 28.4 | 1.0940 | 0.0100 | True | 129.16 | 1,2,3,4,5,6,7,8 | - | 800.171 | 778.31 |

2.2.0 runs: 10 seeds, models ['bwr-toy-2.2.0+data.ad4809074f80']; stored: 10 seeds, models ['bwr-toy-2.0.0+data.4b40e548443b']

| figure | 2.2.0 mean | 2.2.0 SD | stored mean | stored SD | Welch t (2.2.0 - stored) |
|---|---|---|---|---|---|
| F_ref | 799.7874 | 0.7234 | 800.0533 | 0.5872 | -0.90 |
| L_efpd | 795.2625 | 78.8197 | 765.7899 | 90.2324 | +0.78 |
| cost | 28.4100 | 0.9243 | 28.0200 | 1.1213 | +0.85 |
| pbpr | 1.0539 | 0.0446 | 1.0405 | 0.0435 | +0.68 |
| sdm | 0.0130 | 0.0040 | 0.0145 | 0.0065 | -0.63 |

| mean best F_ref at generation | 10 | 25 | 50 | 75 |
|---|---|---|---|---|
| 2.2.0 (10 seeds, 76 generations) | 798.538 | 798.987 | 799.618 | 799.787 |
| stored (10 seeds, 76 generations) | 798.501 | 799.054 | 799.702 | 800.053 |
```

What changed in each run against M3.4's 2.1.0 run (`python3 -I ../m3.4b-work/specpga_diff220.py /home/user/gatool-proto/m3.4-work/runs /home/user/gatool-proto/m3.4b-work/runs`; the 191 `config` leaves are the M4.2a fuel record and the output folder):

```text
seed 0: 1230 leaves differ {'config': 191, 'config_hash': 1, 'fittest': 336, 'git_commit': 1, 'history[]': 198, 'hof[]': 163, 'model_version': 1, 'n_eval': 1, 'reported': 336, 'time_s': 1, 'warnings[][]': 1}; reported: 336 leaves; best-F history = stored: 2.1.0 True, 2.2.0 False (20 of 76 generations differ)
seed 1: 236 leaves differ {'config': 191, 'config_hash': 1, 'fittest': 1, 'git_commit': 1, 'history[]': 38, 'model_version': 1, 'reported': 1, 'time_s': 1, 'warnings[][]': 1}; reported: .reported.cyc_L_efpd[2] 880.4347826086956 -> 1041.9157363316285; best-F history = stored: 2.1.0 True, 2.2.0 True (0 of 76 generations differ)
seed 2: 2636 leaves differ {'config': 191, 'config_hash': 1, 'fittest': 438, 'git_commit': 1, 'history[]': 567, 'hof[]': 996, 'model_version': 1, 'n_eval': 1, 'reported': 438, 'time_s': 1, 'warnings[][]': 1}; reported: 438 leaves; best-F history = stored: 2.1.0 True, 2.2.0 False (70 of 76 generations differ)
seed 3: 233 leaves differ {'config': 191, 'config_hash': 1, 'fittest': 1, 'git_commit': 1, 'history[]': 35, 'model_version': 1, 'reported': 1, 'time_s': 1, 'warnings[][]': 1}; reported: .reported.cyc_L_efpd[2] 880.4347826086956 -> 882.6920033422258; best-F history = stored: 2.1.0 True, 2.2.0 True (0 of 76 generations differ)
seed 4: 226 leaves differ {'config': 191, 'config_hash': 1, 'git_commit': 1, 'history[]': 30, 'model_version': 1, 'time_s': 1, 'warnings[][]': 1}; reported: ; best-F history = stored: 2.1.0 True, 2.2.0 True (0 of 76 generations differ)
seed 5: 241 leaves differ {'config': 191, 'config_hash': 1, 'git_commit': 1, 'history[]': 45, 'model_version': 1, 'time_s': 1, 'warnings[][]': 1}; reported: ; best-F history = stored: 2.1.0 True, 2.2.0 True (0 of 76 generations differ)
seed 6: 1726 leaves differ {'config': 191, 'config_hash': 1, 'fittest': 234, 'git_commit': 1, 'history[]': 399, 'hof[]': 662, 'model_version': 1, 'n_eval': 1, 'reported': 234, 'time_s': 1, 'warnings[][]': 1}; reported: 234 leaves; best-F history = stored: 2.1.0 True, 2.2.0 False (47 of 76 generations differ)
seed 7: 243 leaves differ {'config': 191, 'config_hash': 1, 'git_commit': 1, 'history[]': 47, 'model_version': 1, 'time_s': 1, 'warnings[][]': 1}; reported: ; best-F history = stored: 2.1.0 True, 2.2.0 True (0 of 76 generations differ)
seed 8: 2384 leaves differ {'config': 191, 'config_hash': 1, 'fittest': 350, 'git_commit': 1, 'history[]': 591, 'hof[]': 896, 'model_version': 1, 'n_eval': 1, 'reported': 350, 'time_s': 1, 'warnings[][]': 1}; reported: 350 leaves; best-F history = stored: 2.1.0 True, 2.2.0 False (69 of 76 generations differ)
seed 9: 2049 leaves differ {'config': 191, 'config_hash': 1, 'fittest': 366, 'git_commit': 1, 'history[]': 248, 'hof[]': 872, 'model_version': 1, 'n_eval': 1, 'reported': 366, 'time_s': 1, 'warnings[][]': 1}; reported: 366 leaves; best-F history = stored: 2.1.0 True, 2.2.0 False (23 of 76 generations differ)
```

| Seeds | What 2.2.0 changes |
|---|---|
| 4, 5, 7 | Nothing in the reported, fittest or hall-of-fame designs, `n_eval` or the best-F history; only the population mean F of 30 to 47 generations (some non-best members had at-cap rows). The reported design equals the stored one in every field. |
| 1, 3 | The same design, F_ref, EFPD, cost, PBPR and SDM; only its cycle 3 length, which was at the old cap: 880.43 → 1 041.92 (seed 1) and 882.69 (seed 3) EFPD. Only the last cycle enters F, so the best-F history is unchanged. |
| 0, 2, 6, 8, 9 | A different reported design. F_ref changes by −1.078, −0.931, +0.116, +0.190, −0.955; the best-F history differs in 20 to 70 of 76 generations. |

So 3 of 10 reported designs are the stored ones in every field, 5 of 10 are the same design (seeds 1 and 3 differ only in a recorded cycle-3 length), and 5 of 10 are other designs.

### Cell R4: part (3), the S§9.1 comparison against the stored 10 seeds

Second and third tables of the same output (above), restated:

| Figure | 2.2.0 mean (SD) | stored mean (SD) | Welch t (2.2.0 − stored) |
|---|---|---|---|
| F_ref | 799.787 (0.723) | 800.053 (0.587) | −0.90 |
| EFPD | 795.26 (78.82) | 765.79 (90.23) | +0.78 |
| cost | 28.41 (0.92) | 28.02 (1.12) | +0.85 |
| PBPR | 1.0539 (0.0446) | 1.0405 (0.0435) | +0.68 |
| SDM | 0.0130 (0.0040) | 0.0145 (0.0065) | −0.63 |

| Mean best F_ref at generation | 10 | 25 | 50 | 75 |
|---|---|---|---|---|
| 2.2.0 | 798.538 | 798.987 | 799.618 | 799.787 |
| stored | 798.501 | 799.054 | 799.702 | 800.053 |
| difference | +0.037 | −0.067 | −0.084 | −0.266 |

Every \|t\| is below 1, far from the 2.1 mark of `gatool.compare`. The generation means differ by at most 0.27, smaller than one seed-to-seed SD of F_ref (0.59 to 0.72). The stored side's history key is `best_F`, which `gatool.compare` reads for stored runs; on 2.1.0 gatool's `F_ref_of_best` equals it in all 76 generations of all 10 seeds (`specpga_diff220.py`, "2.1.0 True"), so the two sides measure the same quantity. Both sides have 10 seeds and 76 generations. I do not have S§9.1's pass rule in my inputs, so I state the figures and do not declare a pass. (v1; v2 applies the rule in Cell R4b.)

### Cell R4b: part (3), S§9.1's pass rule applied to `specpga` (v2)

S§9.1's rule (technical spec Section 9.1): (1) a preset passes when Welch's |t| < 2.1 for each of F_ref, EFPD, cost, PBPR and SDM of the reported designs; (2) the mean best F_ref at generations 10, 25, 50 and 75 lies within two standard errors of the stored mean.

**Part 1** (figures from Cell R4, no new run):

| Figure | Welch t (2.2.0 − stored) | \|t\| < 2.1 |
|---|---|---|
| F_ref | −0.90 | pass |
| EFPD | +0.78 | pass |
| cost | +0.85 | pass |
| PBPR | +0.68 | pass |
| SDM | −0.63 | pass |

Part 1 verdict: **pass** (5 of 5). No figure fails, so S§9.1's rerun with 10 more seeds does not apply.

**Part 2.** I computed, for each generation, the stored 10 seeds' mean best F_ref, its sample standard deviation SD (ddof = 1) and its standard error SE = SD / √10, and compared the 2.2.0 mean with it: pass when \|2.2.0 mean − stored mean\| ≤ 2 SE. The script (`s91b.py`, Section 6.9b) uses the same loader (`gatool.compare._load_folder`) and the same history key as Cell R4: `F_ref_of_best` for the 2.2.0 runs in `/home/user/gatool-proto/m3.4b-work/runs/specpga_240`, and the stored key read by `_load_folder` for `results/specpga` (equal to `F_ref_of_best` on 2.1.0, Cell R4). The worktree's `results/specpga` is identical to the repo's (`diff -rq`, no difference). Units: F_ref is dimensionless.

`cd /home/user/gatool-proto/m3.4b && python3 -I ../m3.4b-work/s91b.py $PWD ../m3.4b-work/runs/specpga_240` (output saved as `s91b_out.txt`):

```text
seeds: stored [0, 1, 2, 3, 4, 5, 6, 7, 8, 9], 2.2.0 [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]; generations: stored 76, 2.2.0 76

| generation | stored mean | stored SD | stored SE | 2.2.0 mean | difference (2.2.0 - stored) | difference / SE | 2 SE | result |
|---|---|---|---|---|---|---|---|---|
| 10 | 798.5013 | 1.1796 | 0.3730 | 798.5380 | +0.0367 | +0.10 | 0.7461 | pass |
| 25 | 799.0545 | 0.9424 | 0.2980 | 798.9869 | -0.0676 | -0.23 | 0.5960 | pass |
| 50 | 799.7022 | 0.7275 | 0.2301 | 799.6175 | -0.0847 | -0.37 | 0.4601 | pass |
| 75 | 800.0533 | 0.5872 | 0.1857 | 799.7874 | -0.2658 | -1.43 | 0.3714 | pass |

part 2: 4 of 4 generations within two standard errors -> pass
```

Sanity checks: both sides have seeds 0 to 9 and 76 generations; the 2.2.0 and stored means equal Cell R4's generation table (798.538, 798.987, 799.618, 799.787 against 798.501, 799.054, 799.702, 800.053), and the stored SD at generation 75 (0.5872) equals Cell R4's stored SD of F_ref, as it should (the best F_ref at the last generation is the reported F_ref). The closest case is generation 75: the difference, −0.266, is 1.43 SE against the limit of 2.

Part 2 verdict: **pass** (4 of 4 generations within two standard errors).

**S§9.1 verdict: `specpga` on the toybwr 2.2.0 build passes S§9.1 (part 1: 5 of 5 \|t\| < 2.1; part 2: 4 of 4 generations within 2 SE).** This is a pre-release build (433a6d5); M4.1d repeats the check on the released 2.2.0.

### Cell R5: part (3), extrapolated designs and counts

`python3 -I collect220.py runs /home/user/gatool-proto/m3.4-work/runs` (all jobs; the 2.1.0 columns come from M3.4's count files for the same job):

```text
| run | seed | rows | extrapolated | of them last cycle | at/past old cap | of them last cycle | disagree | max L_extrap_efpd | max L_efpd | 2.1.0 rows | 2.1.0 past window | 2.1.0 at cap | reported: extrapolated cycles (L_extrap_efpd) | reported cycles at/past old cap | kept designs with a cycle at/past old cap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| afga_240 | 0 | 37072 | 8 | 1 | 0 | 0 | 0 | 18.70 | 703.48 | 37072 | 8 | 0 | - | - | 0 of 6 |
| afga_240 | 1 | 36664 | 1 | 0 | 0 | 0 | 0 | 14.22 | 699.00 | 36664 | 1 | 0 | - | - | 0 of 6 |
| cp_560_g10 | 0 | 4824 | 1746 | 29 | 606 | 3 | 0 | 619.16 | 1303.94 | - | - | - | c1 (396.9), c2 (68.1), c3 (12.5) | c1 | 6 of 6 |
| cp_764_g10 | 0 | 4817 | 1910 | 8 | 1167 | 0 | 0 | 718.74 | 1403.53 | - | - | - | c1 (461.5), c2 (41.9), c3 (501.1) | c1,c3 | 6 of 6 |
| cpga_240 | 0 | 32110 | 250 | 26 | 0 | 0 | 0 | 112.01 | 796.79 | 32110 | 250 | 0 | c1 (32.6) | - | 0 of 6 |
| cpga_240 | 1 | 31781 | 180 | 15 | 0 | 0 | 0 | 74.51 | 759.29 | 31781 | 180 | 0 | c1 (32.6) | - | 0 of 6 |
| reference_240 | 0 | 37096 | 9 | 1 | 0 | 0 | 0 | 18.70 | 703.48 | 37096 | 9 | 0 | - | - | 0 of 6 |
| reference_240 | 1 | 36560 | 12 | 1 | 0 | 0 | 0 | 68.69 | 753.48 | 36560 | 12 | 0 | - | - | 0 of 6 |
| reference_560_g10 | 0 | 5640 | 466 | 0 | 9 | 0 | 0 | 311.47 | 996.25 | 5640 | 466 | 9 | - | - | 0 of 6 |
| reference_764_g10 | 0 | 5536 | 900 | 7 | 322 | 0 | 0 | 434.13 | 1118.91 | 5536 | 900 | 322 | c1 (91.5) | - | 0 of 6 |
| specpga_240 | 0 | 32600 | 13852 | 1349 | 1058 | 126 | 0 | 509.70 | 1194.48 | 32250 | 14261 | 1052 | c1 (32.6), c2 (34.6), c3 (208.1), c4 (109.4), c5 (99.0), c6 (97.2), c7 (96.9), c8 (96.9) | c3 | 3 of 6 |
| specpga_240 | 1 | 32733 | 12797 | 1252 | 705 | 78 | 0 | 448.23 | 1133.01 | 32733 | 12797 | 705 | c1 (32.6), c3 (357.1), c4 (110.6), c5 (99.1), c6 (100.6), c7 (101.8), c8 (102.2) | c3 | 4 of 6 |
| specpga_240 | 2 | 32446 | 14405 | 1615 | 916 | 118 | 0 | 450.30 | 1135.08 | 32621 | 13904 | 854 | c1 (32.6), c2 (27.6), c3 (71.9), c4 (94.1), c5 (96.1), c6 (99.7), c7 (100.5), c8 (100.6) | - | 0 of 6 |
| specpga_240 | 3 | 32243 | 12025 | 1150 | 650 | 66 | 0 | 532.65 | 1217.44 | 32243 | 12025 | 650 | c1 (32.6), c3 (197.9), c4 (156.4), c5 (146.6), c6 (140.9), c7 (138.9), c8 (139.3) | c3 | 4 of 6 |
| specpga_240 | 4 | 32866 | 11106 | 919 | 494 | 53 | 0 | 455.67 | 1140.45 | 32866 | 11106 | 494 | c1 (32.6), c3 (102.7) | - | 0 of 6 |
| specpga_240 | 5 | 32334 | 13954 | 1394 | 853 | 104 | 0 | 487.87 | 1172.65 | 32334 | 13954 | 853 | c1 (32.6), c2 (34.3), c3 (58.8), c4 (80.6), c5 (95.6), c6 (98.7), c7 (101.5), c8 (102.5) | - | 0 of 6 |
| specpga_240 | 6 | 31438 | 11658 | 1124 | 521 | 61 | 0 | 480.06 | 1164.84 | 31613 | 12974 | 611 | c1 (32.6), c2 (41.7), c3 (141.1), c4 (162.2), c5 (170.6), c6 (170.5), c7 (171.3), c8 (171.6) | - | 2 of 6 |
| specpga_240 | 7 | 32488 | 12612 | 1305 | 672 | 78 | 0 | 444.96 | 1129.75 | 32488 | 12612 | 672 | c1 (32.6), c2 (26.6), c3 (175.4), c4 (84.0), c5 (89.0), c6 (91.5), c7 (91.9), c8 (92.0) | - | 1 of 6 |
| specpga_240 | 8 | 32096 | 12361 | 1197 | 840 | 107 | 0 | 473.15 | 1157.93 | 32684 | 12504 | 698 | c1 (32.6), c2 (59.7), c3 (202.9), c4 (222.5), c5 (236.9), c6 (240.0), c7 (241.2), c8 (241.7) | c3,c4,c5,c6,c7,c8 | 2 of 6 |
| specpga_240 | 9 | 32208 | 12323 | 1269 | 662 | 83 | 0 | 435.38 | 1120.17 | 31949 | 12489 | 680 | c1 (32.6), c2 (2.5), c3 (157.8), c4 (138.9), c5 (134.0), c6 (131.3), c7 (129.9), c8 (129.2) | - | 3 of 6 |
| ssga_240 | 0 | 29040 | 11 | 2 | 0 | 0 | 0 | 11.93 | 696.71 | 29040 | 11 | 0 | - | - | 0 of 6 |
| ssga_240 | 1 | 30512 | 82 | 8 | 0 | 0 | 0 | 69.25 | 754.03 | 30512 | 82 | 0 | - | - | 0 of 6 |
```

`specpga`, 10 seeds, on 2.2.0 against M3.4's 2.1.0 counts:

| | 2.2.0 | 2.1.0 (M3.4) |
|---|---|---|
| model rows | 323 452 | 323 781 |
| extrapolated (past the window) | 127 093 | 128 626 |
| of them in the last scored cycle | 12 574 | 12 815 |
| at or past the old cap | 7 371 | 7 269 (at the cap) |
| of them in the last scored cycle | 874 | 840 |
| largest `L_extrap_efpd` | 532.65 EFPD (seed 3) | – (capped at 195.65) |

Reported designs on 2.2.0:
- **Last scored cycle extrapolated:** 9 of 10 (all but seed 4), by 92.05 to 241.69 EFPD (about 0.9 to 2.5 steps of 97.83 EFPD). On the stored runs it was 8 of 10 (BN-M3.4).
- **Last scored cycle at or past the old cap:** seed 8 only (926.47 EFPD, 241.69 extrapolated). No stored reported design had its last cycle at the cap.
- **Any cycle at or past the old cap:** seeds 0, 1, 3 (cycle 3) and 8 (cycles 3 to 8).
- **Kept designs (fittest and five hall-of-fame members) with a cycle at or past the old cap:** 0 to 4 of 6 per seed.

The four other presets: no row at or past the old cap, and their extrapolated rows are exactly M3.4's past-the-window rows (same numbers per seed).

### Cell R6: part (4), short runs on 560 and 764 (information)

From the count files (`count220_seed0.json`, `reported.cycles`: per cycle `L_efpd`, `L_extrapolated`, `L_extrap_efpd`):

| Run (seed 0, 10 generations) | Reported design: cycles extrapolated (of 8) | by how much (EFPD past the window) | last cycle | rows extrapolated / at or past old cap |
|---|---|---|---|---|
| `reference` 560 | 0 | – | 439.61, not extrapolated | 466 / 9 |
| `reference` 764 | 1 (cycle 1, 776.27) | 91.49 | 465.70, not extrapolated | 900 / 322 |
| `cp` 560 | 3 (cycle 1 = reference pattern 1 081.68; cycles 2, 3) | 396.90, 68.13, 12.45 | 512.93, not extrapolated | 1 746 / 606 |
| `cp` 764 | 3 (cycle 1 = reference pattern 1 146.28; cycle 2; cycle 3 at 1 185.86) | 461.49, 41.94, 501.08 | 542.67, not extrapolated | 1 910 / 1 167 |

The `reference` 560 and 764 runs equal M3.4's 2.1.0 runs apart from provenance (R1), although 9 and 322 of their rows were at the old cap: no kept design and no selection used those rows. In the `cp` runs the extrapolated cycles are early cycles, which pass on only their exposures; the last scored cycle, which sets the EFPD term, is inside the window in all four runs. Extrapolations reach 397 to 501 EFPD past the window (4 to 5 steps of 97.83 EFPD); NOTE-TOYBWR-220 gives the median overestimate as about +145 EFPD at 2 to 3 steps and +406 beyond 6, so these lengths are coarse.

### Cell R7: rerun from a clean start

All 24 jobs rerun with the same scripts into `runs_rerun/` (`./run_all_220.sh runs_rerun`), and the two 2.1.0 recordings into `rows210_rerun/` (one at a time), then `python3 -I cmp_rerun220.py runs runs_rerun rows210 rows210_rerun`:

```text
json files compared: 46
rows210 specpga: npz arrays ['t', 'E0', 'fresh', 'cost', 'n_fresh', 'dig', 'L_efpd', 'keff_last'] and rows_seed0.json compared
rows210 cpga: npz arrays ['t', 'E0', 'fresh', 'cost', 'n_fresh', 'dig', 'L_efpd', 'keff_last'] and rows_seed0.json compared
differences: 0
```

### Run notes

- On the 240 core one seed took 127 to 276 s wall time (`specpga` 207 to 276 s); the short runs 192 to 374 s. For part of the first run two copies of the job list ran at once (an earlier start of the same script had not stopped), so up to four of my processes ran next to another Engineer's two. The copies ran the same deterministic jobs into the same files; the clean rerun (R7), with one copy, gives the same results.
- No `shortcut:` markers: these are prototype scripts, not product code.

## 8. Conclusions

1. **M3.4's inference holds on the 2.2.0 build.** `reference`, `cpga`, `afga` and `ssga`, seeds 0 and 1, equal the stored runs in every paired field and M3.4's 2.1.0 runs in every field but provenance (R1). Every 2.1.0 row below the old cap is bit-identical on 2.2.0, and every row at the old cap gets `L_efpd` above the cap with `L_extrapolated` true, with no other output changed (R2). No exception. The F-0062 checks (at-cap count, row-level identity) work as designed on this build.
2. **2.2.0 adds exactly `L_extrapolated` and `L_extrap_efpd`**, and changes the three identifiers; on the 240 core it changes no row below the old cap. `L_extrapolated` equals toybwr 2.1.0's own k-eff test on every row checked (64 360 rows replayed in R2; 615 104 rows counted in the 22 runs, 0 disagreements).
3. **`specpga` changes, but not statistically.** 3 of 10 seeds give the stored reported design in every field; 2 more give the same design with a longer recorded cycle-3 length; 5 give other designs, with F_ref from −1.08 to +0.19 against the stored seed. Over 10 seeds, all five Welch t values lie between −0.90 and +0.85, and the mean best F_ref at generations 10, 25, 50, 75 is within 0.27 of the stored runs. On these figures `specpga` on 2.2.0 matches the stored runs statistically, which is the check Pete chose (decision #16). v2: applying S§9.1's rule (Cell R4b), `specpga` on this build passes both parts: every \|t\| < 2.1, and the mean best F_ref at each of the four generations lies within two standard errors of the stored mean (largest gap 1.43 SE, at generation 75).
4. **Extrapolated designs.** 9 of 10 `specpga` reported designs have their last scored cycle extrapolated (by up to 241.69 EFPD), and one (seed 8, 926.47 EFPD) lies past the old cap, where the fitness now rewards an extrapolated length (F-0056). The four other presets' reported designs on seeds 0 and 1 have no extrapolated last cycle.
5. **560 and 764 (information):** the reference patterns are extrapolated by 397 and 461 EFPD; `cp` reported designs carry 3 extrapolated cycles each (up to 501 EFPD), none in the last scored cycle; `reference` designs carry 0 and 1. M4.5's matrix on these cores will flag many extrapolated cycles, as technical v5 expects.
6. For M4.4: on this build the identity check of the four presets and the row-level check pass; `specpga` needs the statistical comparison, not identity. Re-run both on the released 2.2.0 (M4.1d).

## 9. How to reproduce

Environment: Linux, Python 3.13.18, numpy 2.5.3, no other dependency; 2 worker processes; about 45 minutes with 2 workers.

1. In the repo (never in its working tree): `git fetch origin claude/project-thread-xhmbvl`, then `git worktree add --detach /home/user/gatool-proto/m3.4b 436fc20` and, inside that worktree only, `git checkout 433a6d5 -- toybwr`. M3.4's worktree `/home/user/gatool-proto/m3.4` (3cfbf1c) and its runs in `/home/user/gatool-proto/m3.4-work/runs` must exist (BN-M3.4).
2. Put the scripts of Section 6 into `/home/user/gatool-proto/m3.4b-work/` and make `run_all_220.sh` executable.
3. Record the 2.1.0 rows (one at a time; about 2 minutes each): `cd /home/user/gatool-proto/m3.4 && for p in specpga cpga; do python3 -I ../m3.4b-work/record_rows_210.py $PWD $p 0 ../m3.4b-work/rows210/$p > ../m3.4b-work/rows210/log_$p.txt 2>&1; done`.
4. `cd /home/user/gatool-proto/m3.4b-work && nohup ./run_all_220.sh > run_all_220.log 2>&1 &` (rerun the same command to resume; start it only once).
5. From `/home/user/gatool-proto/m3.4b`: R0 `python3 -I ../m3.4b-work/env220.py $PWD`; R1 `python3 -I ../m3.4b-work/check_presets4.py $PWD ../m3.4b-work/runs` and `cmp_runfiles.py` as in R1; R3 and R4 `python3 -I ../m3.4b-work/s91.py $PWD ../m3.4b-work/runs/specpga_240` and `python3 -I ../m3.4b-work/specpga_diff220.py ../m3.4-work/runs ../m3.4b-work/runs`; R4b `python3 -I ../m3.4b-work/s91b.py $PWD ../m3.4b-work/runs/specpga_240` (seconds). From `m3.4b-work`: R5 and R6 `python3 -I collect220.py runs ../m3.4-work/runs`; R2 is in `runs/replay_<preset>.log`.
6. QA's reruns: one row-level case, `cd /home/user/gatool-proto/m3.4b && python3 -I ../m3.4b-work/replay_rows_220.py $PWD ../m3.4b-work/rows210/cpga 0 /tmp/qa/replay_cpga.json` (about 1 minute; compare with cell R2); one `specpga` seed, `python3 -I ../m3.4b-work/count_extrap_220.py $PWD specpga 240 8 /tmp/qa/specpga_240` (about 3 to 4 minutes; compare `count220_seed8.json` and `run_seed8.json` with `runs/specpga_240/`, e.g. by `cmp_rerun220.py`).

Expected: the outputs above; every run is deterministic for the same code and seed; only wall times and output folders differ.
