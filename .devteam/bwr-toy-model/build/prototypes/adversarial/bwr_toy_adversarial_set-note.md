---
id: TEST-RES-M3.2-ADVSET
type: test-results
author_role: test-engineer
milestone: M3
version: 1
status: in-review
inputs: [SPEC-TECH-001 v3 (6.6, 8.8, 8.9), PLAN-TASKS-001 v2 (T-M3.2-1, T-M3.2-2), build/prototypes/v0/]
visible_to: [team-lead, test-engineer, engineer, qa-reviewer]
---

# Adversarial set: sidecar note (T-M3.2-1, T-M3.2-2)

**Result: the set is built and stored, and a rerun from the seeds gives identical patterns.** All 45 data arrays of a second run in a fresh process are byte-equal to the stored ones. Only the date and the timings in the metadata differ.

**What the set shows at once (this goes to CALC-006 and findings F-0142 and F-0143):** on all three cores, some loadings have a dominance ratio above the Chebyshev bound β. In the hot rodded solve this happens for ordinary random loadings too, not only for the searched ones.

## Files

| File | SHA-256 |
|---|---|
| `make_bwr_adversarial_set.py` (the generator) | `899bd686d55e88ebac86a86c946faa2ba444be3413cea43523826f7210a9a86e` |
| `bwr_toy_adversarial_set.npz` (the set) | `a746c233b8d26ba7866883beadfd67e36ce30994b1533c1f00393def175bc5ff` |

The `.npz` hash is only good for this exact file. numpy writes the time into each zip entry, so a regenerated file has a different hash even when every array is the same. Compare arrays, not files.

## How it was made

- **Code:** the v0 export `build/prototypes/v0/`, commit `2de313f9fd1ecc6d00c83d6e9f746afc47066b52` (from its `COMMIT.txt`).
- **Machine:** Linux x86_64, 4 logical processors shared with other heavy runs, Python 3.13.18, numpy 2.5.3, 1 BLAS thread (`OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS` and `MKL_NUM_THREADS` set to 1).
- **Command** (from this folder, with `PYTHONDONTWRITEBYTECODE=1` so that nothing is written into the export):
  ```bash
  python3 make_bwr_adversarial_set.py --repo ../v0 --out .
  ```
- **Search size used:** the full size, 5,000 random loadings per search, then 200 single-swap steps from each of the top 20. The three searches of all three cores took 4.5 minutes in all, well inside the 30-minute budget guard, so the 2,000-loading fallback was not needed. The whole run took 5.3 minutes.

## What is in the set

Each core has 370 loadings, none repeated:

| Kind | Count | What it is |
|---|---|---|
| random | 300 | decoded from `default_rng(61000 + core).random((300, n_cand))` |
| reference | 1 | the data file's `reference_pattern` |
| decoupled | 5 | fresh fuel in two clusters far apart, twice-burned between. The cluster pairs are: centre + diagonal corner; centre + row-0 edge; row-0 edge + column-0 edge; diagonal corner + row-0 edge (all fresh bundles); and centre + diagonal corner with only the fresh bundles the positions force |
| checkerboard | 2 | the n_pos/2 most reactive candidates (BOC hot k-inf) on one parity of positions, the least reactive on the other; once for each parity |
| fresh_periphery | 2 | all fresh on the outermost positions; the rest either once-burned then twice-burned toward the centre, or a seeded random fill (`default_rng(68000 + core)`) |
| search | 60 | top 20 of each of the three DR searches (no loading was found twice) |

**Seeds** (each is base + core code, for example 62240 for the 240 core): 300 random loadings 61000; samples of the hot ARO, hot rodded and cold searches 62000, 63000 and 64000; uphill steps 65000, 66000 and 67000; fresh-periphery fill 68000. They are also in the `meta/json` entry of the `.npz`.

**The three searches** rank by, in turn:

1. **Hot ARO:** the hot all-rods-out DR at state 0.
2. **Hot rodded:** the hot rodded DR at state 0, on the k-inf map after the state-0 critical search.
3. **Cold:** the cold stuck-rod DR.

Each DR is λ₂/λ₁ of K^½·A⁻¹·K^½. One uphill step swaps the key of one loaded candidate with the key of any other candidate, and keeps the swap if the DR rises.

## Two choices I made where the spec leaves room

1. **Cold DR of a loading.** SPEC-TECH-001 6.6 says "the larger of the two stuck-cell maps". I read this as the larger **DR** of the two maps the SDM evaluation solves. Both DRs are stored (`v0_dr_cold_maps`).
2. **Batched search, single-loading report.** During the search, the hot rodded DR comes from critical searches run in fixed batches of 250, or of 20 during the uphill steps. Because the stopping test is batch-wide (F-0021), these DRs can differ from a single-loading run in the last digits. So every DR and iteration count stored in the set (`v0_dr`, `v0_iters`) is recomputed with the loading alone. The generator also checks, bit for bit, that its rebuilt rodded and stuck-rod maps reproduce the model's own `keff_rod` and `k_stuck`.

## Largest DR found, per core and solve type (loading alone, v0)

| Core | Solve type | β | Largest DR | Loadings above β (of 370) | Random loadings above β (of 300) |
|---|---|---|---|---|---|
| 240 | hot ARO | 0.9570 | 0.97942 | 43 | 0 |
| 240 | hot rodded | 0.9570 | 0.98430 | 55 | 19 |
| 240 | cold stuck-rod | 0.9751 | 0.98843 | 38 | 0 |
| 560 | hot ARO | 0.9933 | 0.99288 | 0 | 0 |
| 560 | hot rodded | 0.9933 | 0.99734 | 21 | 0 |
| 560 | cold stuck-rod | 0.9950 | 0.99696 | 21 | 0 |
| 764 | hot ARO | 0.9950 | 0.99555 | 4 | 0 |
| 764 | hot rodded | 0.9950 | 0.99934 | 24 | 3 |
| 764 | cold stuck-rod | 0.9950 | 0.99787 | 36 | 0 |

The largest number of GA-setting Chebyshev iterations in any single solve is 833 (764 core, hot rodded), against a cap of 5,000. CALC-006 v1 judges what these DRs mean for convergence (V-13(a)).

## Rerun check (T-M3.2-2 done-when)

I ran the same command a second time in a fresh process, writing to a scratch folder outside the workspace, and compared the two files:

```
array names equal: True 46
arrays not byte-equal (meta/json excluded): 0 []
metadata fields that differ: ['cores', 'date', 'search_minutes', 'total_minutes']
c240 patterns identical: True (370, 60)
   seeds equal: True
c560 patterns identical: True (370, 140)
   seeds equal: True
c764 patterns identical: True (370, 191)
   seeds equal: True
```

The `cores` metadata field differs only in the measured seconds of each search.

## Notes for M4.1

- `--repo` defaults to the parent of the script's folder, which is the repository root once the script is at `tests/make_bwr_adversarial_set.py`. `--out` defaults to `toybwr/tests/data/`.
- The script uses only names on main, listed in its docstring, including the instance attributes `importance`, `cell`, `cell_onehot`, `lim` and `ctl`. After the split these come through the adapter as attributes of the same class, so the script should run unchanged. The Engineer may want to confirm this when reviewing it, as T-M3.1-7 does for the baseline generator.
- The `v0_` arrays are diagnostics of v0. Later model versions recompute their own values; the patterns are the set.
