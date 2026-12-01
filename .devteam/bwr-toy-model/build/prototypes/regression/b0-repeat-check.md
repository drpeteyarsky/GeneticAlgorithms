---
id: TEST-RES-M3.1-B0-REPEAT
type: test-results
author_role: test-engineer
milestone: M3
version: 1
status: in-review
inputs: [SPEC-TECH-001 v3, PLAN-TASKS-001 v2, build/prototypes/v0/]
visible_to: [team-lead, test-engineer, engineer, qa-reviewer]
---

# B0 repeat check (T-M3.1-4)

**Result: the second run is bit-identical.** All 200 arrays are byte-equal, and the command-line text of all three cores is identical. No finding is needed for risk R6 on this point.

## What I compared

- **B0 (T-M3.1-3):** `bwr_toy_regression_baseline_v0.npz` and `.json` in this folder, made at 2026-12-01T13:43:03 UTC.
- **Repeat:** a second run of `make_bwr_regression_baseline.py` in a fresh Python process at 13:43:14 UTC, written to a scratch folder outside the workspace.
- **Code:** the v0 export `build/prototypes/v0/`, commit `2de313f9fd1ecc6d00c83d6e9f746afc47066b52` (from its `COMMIT.txt`).
- **Machine:** Linux x86_64, 4 logical processors, Python 3.13.18, numpy 2.5.3, scipy 1.18.1, OpenBLAS 0.3.34 with 1 thread (the generator sets `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS` and `MKL_NUM_THREADS` to 1; OpenBLAS reported 1).

"Byte-equal" means the same dtype, the same shape and the same raw bytes (`ndarray.tobytes()`). That is stricter than `np.array_equal`: it also tells -0.0 from 0.0 and compares NaN bit patterns (the `solve_core` maps hold NaN outside the fuel).

I did not compare the `.npz` files byte for byte. numpy writes the current time into each zip entry, so the files differ even when every array is the same.

## Comparison output

```
array names equal: True 200
arrays not byte-equal: 0
CLI c240 identical: True
CLI c560 identical: True
CLI c764 identical: True
meta data_files equal: True
meta cases equal: True
meta seeds equal: True
meta commit equal: True
meta numpy equal: True
meta blas equal: True
dates 2026-12-01T13:43:03+00:00 2026-12-01T13:43:14+00:00
```

Only the date differs in the metadata, as expected.

## Coverage of B0

The generator stops with an error if any result key of SPEC-TECH-001 3.4 is missing, so all 20 keys are present in every result case. `p_haling` is `None` by design when `rank_by` is not "haling" (3.4). The metadata lists it under `none_keys` for `c240_rank_power` and `c240_rank_kinf`.

| Case | Loadings | What it is (7.1) |
|---|---|---|
| `c240_base`, `c560_base`, `c764_base` | 21, 11, 11 | reference pattern first, then 20 / 10 / 10 loadings decoded from `default_rng(1240 / 1560 / 1764)`, one batch per core |
| `c240_mode_sequence`, `c240_rank_power`, `c240_rank_kinf`, `c240_rods_off`, `c240_pc_off` | 21 each | the same 21 loadings with `ctl["mode"] = "sequence"`, `rank_by` "power" and "kinf", `enabled` False, `pc` False |
| `c240_fresh_given` | 1 | `evaluate_loading` on the reference loading with `fresh` given |
| `c240_solve_core`, `c560_solve_core`, `c764_solve_core` | 5 each | `solve_core(map, model.hot)` on maps from `default_rng(2240 / 2560 / 2764)`, uniform in [0.95, 1.20], NaN outside the fuel |
| `problem_BWR-cost`, `problem_BWR-margin` | 21 each | the (c, s, cv) triples for the 21 base-core key vectors (`reference_keys()`, then the 20 random-key vectors) |
| CLI `c240`, `c560`, `c764` (in the JSON) | 5 each | standard output of `python -m ssga.bwr_toy --random 5 --seed 0 --data <file>` |

The `inputs/` arrays (the decoded loadings, the `solve_core` k-inf maps and the 21 key vectors) are also stored and were also byte-equal.

## Two choices I made where 7.1 leaves room

1. **`solve_core`:** I call it once per map with a 2D map, not once with a (5, nx, ny) batch. This keeps the case free of batch dependence (6.9). The metadata records it.
2. **Command line:** I pass `--data <file>` for all three cores, including the 240 core, so the three runs have the same form. The metadata records the arguments with the file's base name, because the folder differs between checkouts.

## How to repeat

From `build/prototypes/regression/`, with `PYTHONDONTWRITEBYTECODE=1` so that nothing is written into the v0 export:

```bash
python3 make_bwr_regression_baseline.py --repo ../v0 --out "$TMPDIR/b0repeat"
python3 - "$TMPDIR/b0repeat" <<'EOF'
import sys, json, numpy as np
S = sys.argv[1]
a = np.load("bwr_toy_regression_baseline_v0.npz"); b = np.load(S + "/bwr_toy_regression_baseline_v0.npz")
ja = json.load(open("bwr_toy_regression_baseline_v0.json")); jb = json.load(open(S + "/bwr_toy_regression_baseline_v0.json"))
print("array names equal:", sorted(a.files) == sorted(b.files), len(a.files))
bad = [k for k in a.files if not (a[k].dtype == b[k].dtype and a[k].shape == b[k].shape and a[k].tobytes() == b[k].tobytes())]
print("arrays not byte-equal:", len(bad), bad)
for c in ja["cli"]:
    print("CLI", c, "identical:", ja["cli"][c] == jb["cli"][c])
EOF
```

A full generator run takes about 2.5 s on this machine.
