---
id: CALC-TOYBWR-IDENTITY
type: calc-notebook
author_role: engineer
milestone: M4.4
version: 1
status: draft
owner: team
inputs: [SPEC-TECH-001 v7 Section 8 (steps 1 to 3, items 1, 4, 6), PLAN-MS-001 v8 (M4.4), test plan v2 (FZ-1 to FZ-3b, FZ-5), D-0007 (freeze declared in advance on conditions; F-0106 and F-0107 rulings), decision #7, decision #16, F-0053, F-0062, F-0106, BN-M3.4, BN-M3.4b, BN-M4.1d, BN-M4.3b, CALC-EXTRAP-EXPOSURE, CALC-EXTRAP-220-BUILD v2 (Cells R2, R7, Section 9), M3.4b's recordings and scripts in /home/user/gatool-proto/m3.4b-work, repo at 025f323 and the freeze commit 88d908d]
visible_to: [technical-writer, team-lead, architect, engineer, test-engineer, qa-reviewer, liaison]
---
# Calculation notebook: toybwr identity at the M4.4 freeze

Format: Markdown with fenced code blocks and the C13 sections (Jupyter is not installed). Each "Code" block is a script, saved under the name given in `.devteam/gatool/_runs/D-0007-engineer-m4.4/scripts/`; each "Output" block is what it printed. Large outputs (run files, recordings) are in `/home/user/gatool-proto/m4.4-work/`, outside the repository.

## 1. Header

| Field | Value |
|---|---|
| id | CALC-TOYBWR-IDENTITY (`build/calcs/toybwr_identity.md`) |
| purpose | The toybwr checks of the M4.4 freeze: record the frozen toybwr (step 1), check its extrapolation and that it changes nothing below toybwr 2.1.0's old cap (step 2), and show the four presets that never reach the old cap bit-identical between toybwr 2.0.0 and the frozen toybwr (step 3 (a)); record `specpga`'s statistical match (step 3 (b), details in `build/calcs/preset_match.md`) |
| supports | the freeze decision (D-0007 Notes: the freeze is declared in advance on conditions, by the Team Lead after M4.4; decision #7, OQ-1); technical v7 Section 8 steps 1, 2 (a) to (c), 3 (a) and (b), item 4; decision #16 (`specpga` by S§9.1 only); F-0062 and F-0053 (freeze part); F-0106 (recordings check); freeze record `build/notes/M4.4-freeze.md`; test plan FZ-1, FZ-2a, FZ-2b, FZ-2c, FZ-3a, FZ-3b |
| author | Engineer, dispatch D-0007 (M4.4) |
| version | 1 |
| change note | v1: first version. |

## 2. Purpose

The numerics freeze puts every M4.5 result on one gatool commit and one toybwr commit. The stored preset results were made on toybwr 2.0.0; the freeze is on toybwr 2.2.0 (576c314's `toybwr/`), which extrapolates the cycle length past the depletion window with no cap. This notebook answers:

1. Which toybwr is frozen, and is it the repo's own, unchanged 576c314 `toybwr/` (step 1)?
2. Does the frozen toybwr extrapolate as technical Section 6 designs for: its own flag, the tool's flag, the amount past the window, and no cap (step 2 (a))?
3. Are M3.4b's 2.1.0 recordings intact (F-0106), and does the frozen toybwr give bit-identical outputs for every recorded row below 2.1.0's old cap, and a length at or above the old cap with the flag set for every row at it (step 2 (b))?
4. Do seed 0 of `reference`, `cpga`, `afga` and `ssga` reach the old cap on the frozen toybwr (step 2 (c))?
5. Are those four presets' seed-0 run files bit-identical between toybwr 2.0.0 (worktree W-2.0) and the frozen toybwr, apart from the fields Section 8 names (step 3 (a))?
6. Does `specpga` pass S§9.1 on the frozen toybwr (step 3 (b), decision #16)?

If step 2 or step 3 (a) failed, the freeze would stop (plan v8, risk 4). Neither did.

## 3. Inputs and sources

| Name | Value | Units | Source | Why chosen |
|---|---|---|---|---|
| Repo before the freeze commit | 025f323 (branch `claude/project-thread-7dl3lh`); `gatool/`, `ssga/`, `toybwr/` equal to M4.3b's 3bee2b0 | – | `git diff --stat 3bee2b0 025f323 -- gatool ssga toybwr tests` is empty | the reviewed code (REV-M4.3b pass) |
| Freeze commit | 88d908d: 025f323 plus `VERIFIED_240_IDS` per combination (`gatool/settings.py`) and tests | – | step 5 | the commit M4.5 runs on |
| Frozen toybwr | the repo's own `toybwr/`, tree 690f793, equal to 576c314's (toybwr 2.2.0 release and tag) | – | step 1 (Cell R1) | technical Section 8, item 1 |
| toybwr 2.0.0 | `toybwr/` of dbd6484 (tree 938d381), in the detached worktree W-2.0 `/home/user/gatool-proto/m4.4-w20` only; the seven toybwr test files added after 2.0.0 removed there, so `git diff dbd6484 -- toybwr` is empty | – | technical Section 8, item 2 | the stored runs' toybwr |
| 2.1.0 recordings | `/home/user/gatool-proto/m3.4b-work/rows210/{cpga,specpga}/rows_seed0.{npz,json}` (37 MB), `cpga` and `specpga` seed 0, every model call on toybwr 2.1.0 | – | BN-M3.4b; CALC-EXTRAP-220-BUILD Cells R2, R7 | F-0106: nothing at the freeze runs on 2.1.0 |
| Old cap `cap_2.1` | `(m.n_steps + 2) * m.dE * m.efpd_per_gwdt`: 880.434783 (7 steps), 1271.739130 (11 steps) | EFPD | read from the model | technical Section 8 step 2 |
| Window `window_efpd` | `m.n_steps * m.dE * m.efpd_per_gwdt`: 684.782609 (7 steps), 1076.086957 (11 steps) | EFPD | `gatool.fom.window` | technical Section 6 item 1 |
| Tolerance | 1e-6 | EFPD | technical Section 8 step 2 | as M3.4 and M3.4b |
| Random loadings | 20 keys from `numpy.random.default_rng(2024).random((20, n_cand))`, decoded by `m.decode`, 240 core, `fresh_types="all"` | – | my choice of seed; toybwr's test T-23 uses the same construction | technical Section 8 step 2 (a) |
| BLAS threads | `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS` = 1 | – | F-0063 | one thread per process |
| Workers | 4 processes at most | – | the Liaison's note (only the Technical Writer runs alongside, briefly) | task |

## 4. Assumptions and limitations

1. **The recordings stand for the frozen code.** Step 2 (b) checks toybwr, not the GA: the recorded loadings were made by gatool 436fc20 on toybwr 2.1.0, and `cpga` seed 0 is bit-identical to its stored run on both toybwr versions (M4.1d, step 3 (a)), so its rows are the frozen code's rows too.
2. **Batches kept whole.** The replay calls `ToyBWR._evaluate_loading` with each recorded batch, unchanged, because the rod search can iterate over the whole batch.
3. **The counting wrapper changes nothing.** It calls the model, `evaluate_population` and `run_seed` unchanged and only reads results (M3.4, M3.4b). Its seed-0 counts equal M3.4b's on the 2.2.0 build exactly (Cell R4).
4. **Step 3 (a) compares two invocations that are the same:** `python3 -m gatool run --preset <p> --seeds 0 --workers 1 --out <dir>`, in W-2.0 and in the repo. So `config.run`, the seed list and W4 (which depends on the number of seeds) are equal on both sides.
5. **The fields left out of step 3 (a)** are those technical Section 8 step 3 (a) names: the identifier and what derives from it (`model_version`, `verified`, W1), `config.fuel.descriptors`, `config.fuel.loadings`, `config.fuel.source`, and the run-time fields `time_s`, `config.run.out` and `git_commit` (W-2.0 has a changed `toybwr/`, so its commit carries `-dirty`). `n_feasible` is compared (Section 8, item 6: both sides run the frozen code).
6. **The 11-step check is vacuous for "not flagged".** All 20 random loadings under `fresh_types="all"` are flagged, so the condition "`L_extrap_efpd` = 0 where not flagged" is tested only on the default problem's rows in step 2 (b) (63,308 rows below the old cap, of which 49,849 are not flagged) and in M4.3b's test 14.
7. **Not covered:** other cores' presets (no stored runs), fuel selections, the extrapolation's accuracy (F-0105; NOTE-TOYBWR-220).

## 5. Method

1. **Step 1 (Cell R1).** `freeze_env.py` reads git (HEAD, last commit on `toybwr/`, the `toybwr/` tree ids, `git diff 576c314 HEAD -- toybwr`, `git status --porcelain -- gatool ssga toybwr`) and toybwr (`MODEL_VERSION`, `RELEASED_DATA_SHA256`, `toybwr.__file__`, each core's identifier, window and old cap, the result keys), and the tool's 2.2.0 names (`gatool.fuel.LOADING_KEYS` against `toybwr.checks.LOADING_KEYS`; `gatool.fom.EXTRAPOLATED_KEY`). Run at 025f323 and at the freeze commit.
2. **Step 2 (a) (Cell R2).** `extrap_check.py` evaluates the 560 and 764 reference patterns and the 20 random loadings, and checks per loading: the tool's flag (the `fom.make_fitness` callable's `efpd_extrapolated`, as the GA computes it) = `L_extrapolated` = `keff[:, -1] >= m.k_target`; flagged ⇒ `L_efpd >= window_efpd` and |`L_extrap_efpd` − (`L_efpd` − `window_efpd`)| ≤ 1e-6; not flagged ⇒ `L_extrap_efpd` = 0; `window_efpd` = `n_steps·dE·efpd_per_gwdt`; no cap: `L_efpd >= cap_2.1 − 1e-6`, and the reference patterns strictly above `cap_2.1`.
3. **Step 2 (b) (Cells R3a, R3b).** First the recordings: M3.4b's `cmp_rerun220.py runs runs_rerun rows210 rows210_rerun`, run from `m3.4b-work`, must print "differences: 0" (as Cell R7), and the call and row counts must be Cell R2's. Then M3.4b's `replay_rows_220.py` with the repo (frozen toybwr) as worktree, in a separate process per preset. Below the old cap (2.1.0 `L_efpd < cap_2.1 − 1e-6`): every one of 2.1.0's 21 per-row output keys has the same 16-byte BLAKE2b digest of its raw bytes, and `L_extrapolated` equals 2.1.0's `keff[:, -1] >= k_target`; per call, the non-row values are equal except `model_version`. At the old cap (|`L_efpd − cap_2.1`| ≤ 1e-6): the frozen `L_efpd ≥ cap_2.1 − 1e-6` and `L_extrapolated` true. Any exception fails.
4. **Step 2 (c) (Cell R4).** M3.4b's `count_extrap_220.py` runs seed 0 of each of the four presets through `gatool.run` with read-only wrappers and counts, per model row, `L_efpd ≥ cap_2.1 − 1e-6` (must be 0) and `L_extrapolated` (past the window; counted and recorded).
5. **Step 3 (a) (Cell R5).** Run each preset's seed 0 in W-2.0 and in the repo with the same command (`jobs.sh w20`, `jobs.sh frozen0`), then compare the two run files leaf by leaf (`cmp_identity.py`). Repeated on the freeze commit (Cell R6).
6. **Step 3 (b) (Cell R7).** `specpga` seeds 0 to 9 on the frozen toybwr against its 10 stored runs by S§9.1 (`preset_match.py`, notebook `build/calcs/preset_match.md`).

## 6. Code

Every script runs with `python3 -I` and puts the repo (or worktree) named on its command line first on `sys.path`, so gatool, ssga and toybwr come from there only. M3.4b's scripts are used unchanged: my copies are byte-equal to the code blocks of `build/calcs/extrapolation_220_build.md` (Sections 6.2, 6.3, 6.4, 6.11; checked by extracting each block and comparing). They are repeated here so that this notebook stands alone.

### 6.1 Step 1: the record (`freeze_env.py`)

```python
"""Record the toybwr version the freeze is made on (M4.4, technical Section 8, step 1).

Usage: python3 -I freeze_env.py <repo root> [<baseline commit, default 576c314>]

Prints, for the repository at <repo root> (its own ``toybwr/``, ``gatool/``):
  * the git HEAD, the last commit that touched ``toybwr/``, the ``toybwr/`` tree id at HEAD and at the
    baseline, and the size of ``git diff <baseline> HEAD -- toybwr`` (expected 0 bytes);
  * ``git status --porcelain -- gatool ssga toybwr`` (expected empty);
  * ``toybwr.version.MODEL_VERSION``, ``RELEASED_DATA_SHA256`` and ``toybwr.__file__`` (must be the repo's
    own ``toybwr/``);
  * the 2.2.0 names the tool uses: ``gatool.fuel.LOADING_KEYS`` against ``toybwr.checks.LOADING_KEYS``,
    ``gatool.fom.EXTRAPOLATED_KEY`` and whether the evaluation result has it and ``L_extrap_efpd``, and
    whether any result key contains "cap" (expected none);
  * per core (240, 560, 764), the default problem's identifier, ``n_steps``, the window
    ``n_steps * dE * efpd_per_gwdt`` and toybwr 2.1.0's old cap ``(n_steps + 2) * dE * efpd_per_gwdt``.

Returns exit code 0. Raises whatever git or toybwr raises (a missing repo, a bad data file).
Assumes ``git`` is on PATH.
"""
import os
import subprocess
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):   # one BLAS thread (F-0063)
    os.environ.setdefault(_v, "1")


def git(repo, *args):
    """Run one git command in ``repo`` and return its stdout, stripped."""
    return subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True, check=True).stdout.strip()


def main(argv):
    """Print the record described in the module docstring."""
    repo, base = os.path.abspath(argv[0]), (argv[1] if len(argv) > 1 else "576c314")
    sys.path.insert(0, repo)
    print("HEAD", git(repo, "rev-parse", "HEAD"))
    print("last commit touching toybwr/", git(repo, "log", "-1", "--format=%H", "--", "toybwr"))
    print("toybwr/ tree at HEAD", git(repo, "rev-parse", "HEAD:toybwr"), "at", base, git(repo, "rev-parse", f"{base}:toybwr"))
    print(f"git diff {base} HEAD -- toybwr: {len(git(repo, 'diff', base, 'HEAD', '--', 'toybwr'))} bytes")
    print("git status --porcelain -- gatool ssga toybwr:", repr(git(repo, "status", "--porcelain", "--", "gatool", "ssga", "toybwr")))
    import toybwr
    import toybwr.checks as TC
    from toybwr import ToyBWR
    from toybwr.model import core_data_path
    from toybwr.version import MODEL_VERSION, RELEASED_DATA_SHA256
    from gatool import fom, fuel
    print("MODEL_VERSION", MODEL_VERSION)
    print("toybwr.__file__", toybwr.__file__, "(repo's own:", os.path.dirname(toybwr.__file__) == os.path.join(repo, "toybwr"), ")")
    for k, v in RELEASED_DATA_SHA256.items():
        print("RELEASED_DATA_SHA256", k, v)
    print("gatool.fuel.LOADING_KEYS", fuel.LOADING_KEYS, "== toybwr.checks.LOADING_KEYS:", tuple(fuel.LOADING_KEYS) == tuple(TC.LOADING_KEYS))
    print("gatool.fom.EXTRAPOLATED_KEY", repr(fom.EXTRAPOLATED_KEY))
    for n in (240, 560, 764):
        m = ToyBWR(core_data_path(n))
        r = m.evaluate_patterns(m.reference_pattern)
        win = m.n_steps * m.dE * m.efpd_per_gwdt
        cap = (m.n_steps + 2) * m.dE * m.efpd_per_gwdt
        print(f"core {n}: identifier {m.version}; n_steps {m.n_steps}; window {win:.6f} EFPD (fom.window "
              f"{fom.window(m):.6f}); old cap {cap:.6f} EFPD; result has {fom.EXTRAPOLATED_KEY}: "
              f"{fom.EXTRAPOLATED_KEY in r}, L_extrap_efpd: {'L_extrap_efpd' in r}; keys with 'cap': "
              f"{[k for k in r if 'cap' in k.lower()]}; {len(r)} result keys")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

### 6.2 Step 2 (a): extrapolation check (`extrap_check.py`)

```python
"""Extrapolation check on the frozen toybwr (M4.4, technical Section 8, step 2 (a)).

Usage: python3 -I extrap_check.py <repo root> <out_json>

Evaluates, with the repo's own toybwr and gatool:
  * the 560 and 764 cores' reference patterns on their default problems (7 steps);
  * 20 loadings from random keys (``numpy.random.default_rng(2024).random((20, n_cand))``, decoded by
    ``m.decode``) on the 240 core under ``fresh_types="all"`` (11 steps), where every loading is at
    toybwr 2.1.0's old cap (toybwr's test T-23).
For each loading it checks:
  1. the tool's ``efpd_extrapolated`` (the ``fom.make_fitness`` callable at the default ``[fom]``, as the
     GA calls it) equals toybwr's ``L_extrapolated``;
  2. ``L_extrapolated`` equals ``keff[:, -1] >= m.k_target``;
  3. flagged: ``L_efpd >= window_efpd`` and ``|L_extrap_efpd - (L_efpd - window_efpd)| <= 1e-6`` EFPD;
     not flagged: ``L_extrap_efpd == 0``;
  4. ``window_efpd`` (``fom.window``) equals ``m.n_steps * m.dE * m.efpd_per_gwdt``, with 7 and 11 steps;
  5. no cap: ``L_efpd >= cap_2.1 - 1e-6`` with ``cap_2.1 = (m.n_steps + 2) * m.dE * m.efpd_per_gwdt``,
     and the 560 and 764 reference patterns strictly above it.
Prints one line per group and "PASS" or "FAIL"; writes every number to out_json. Exit code 1 on FAIL.
Assumes toybwr 2.2.0 or later (``L_extrapolated`` in the result); raises KeyError otherwise.
"""
import json
import os
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):   # one BLAS thread (F-0063)
    os.environ.setdefault(_v, "1")

TOL = 1e-6          # EFPD, technical Section 8 step 2 (a)


def check(name, m, m0, pat, fitness_cfg, np, fom):
    """Evaluate the (P, n_pos) loadings ``pat`` on model ``m`` and apply checks 1 to 5.

    Args:
        name: label of the group.  m: the model of the problem.  m0: the default model (the tool's
        normalizing model, as under a selection).  pat: candidate-index loadings.  fitness_cfg: the
        ``[fom]`` table.  np, fom: numpy and ``gatool.fom``.

    Returns:
        dict of the group's numbers and per-check booleans, ``ok`` the conjunction.
    """
    r = m.evaluate_patterns(pat)
    fit = fom.make_fitness(fitness_cfg, m, m0)(m, r)
    tool = np.asarray(fit["efpd_extrapolated"]) == 1.0
    ext = np.asarray(r["L_extrapolated"], bool)
    L, X = np.asarray(r["L_efpd"], float), np.asarray(r["L_extrap_efpd"], float)
    win = fom.window(m)
    cap = (m.n_steps + 2) * m.dE * m.efpd_per_gwdt
    c = dict(
        tool_eq_toybwr=bool(np.array_equal(tool, ext)),
        flag_eq_keff_test=bool(np.array_equal(ext, r["keff"][:, -1] >= m.k_target)),
        flagged_past_window=bool(np.all(L[ext] >= win)),
        flagged_extrap_amount=bool(np.all(np.abs(X[ext] - (L[ext] - win)) <= TOL)),
        unflagged_extrap_zero=bool(np.all(X[~ext] == 0.0)),
        window_formula=bool(win == float(m.n_steps * m.dE * m.efpd_per_gwdt)),
        no_cap=bool(np.all(L >= cap - TOL)))
    return dict(group=name, identifier=m.version, n=int(len(L)), n_steps=int(m.n_steps), window_efpd=win,
                cap_21=cap, n_flagged=int(ext.sum()), L_efpd=L.tolist(), L_extrap_efpd=X.tolist(),
                max_amount_err=float(np.abs(X[ext] - (L[ext] - win)).max()) if ext.any() else None,
                L_min=float(L.min()), L_max=float(L.max()), n_distinct=int(len(np.unique(L))),
                checks=c, ok=all(c.values()))


def main(argv):
    """Run the groups, print and write the results."""
    repo, out = os.path.abspath(argv[0]), argv[1]
    sys.path.insert(0, repo)
    import numpy as np
    from toybwr import ToyBWR
    from toybwr.model import core_data_path
    from gatool import fom
    from gatool.settings import DEFAULTS
    groups = []
    for n in (560, 764):
        m = ToyBWR(core_data_path(n))
        g = check(f"{n} reference pattern", m, None, m.reference_pattern, DEFAULTS["fom"], np, fom)
        g["checks"]["ref_above_cap"] = bool(np.all(np.asarray(g["L_efpd"]) > g["cap_21"]))
        g["ok"] = all(g["checks"].values())
        groups.append(g)
    m0 = ToyBWR(core_data_path(240))
    m = ToyBWR(core_data_path(240), fresh_types="all")
    pat = m.decode(np.random.default_rng(2024).random((20, m.n_cand)))
    groups.append(check("240 fresh_types=all, 20 random keys", m, m0, pat, DEFAULTS["fom"], np, fom))
    ok = all(g["ok"] for g in groups)
    for g in groups:
        print(f"{g['group']}: {g['identifier']}, n_steps {g['n_steps']}, window {g['window_efpd']:.6f}, old cap "
              f"{g['cap_21']:.6f}, flagged {g['n_flagged']} of {g['n']}, L_efpd {g['L_min']:.2f} to {g['L_max']:.2f} "
              f"({g['n_distinct']} distinct), max |L_extrap_efpd - (L_efpd - window)| {g['max_amount_err']}; "
              f"checks {g['checks']}")
    print("PASS" if ok else "FAIL")
    with open(out, "w") as f:
        json.dump(dict(ok=ok, groups=groups), f, indent=1)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

### 6.3 Step 2 (b): recordings check (`cmp_rerun220.py`, M3.4b's, unchanged)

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

### 6.4 Step 2 (b): the recording's helpers (`record_rows_210.py`, M3.4b's, unchanged; the replay imports `row_digests` and `settings` from it)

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

### 6.5 Step 2 (b): the replay (`replay_rows_220.py`, M3.4b's, unchanged)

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

### 6.6 Step 2 (c): the counting wrapper (`count_extrap_220.py`, M3.4b's, unchanged)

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

### 6.7 The job list (`jobs.sh`)

Modes `count` (step 2 (c)), `w20` and `frozen0` (step 3 (a)), `match` and `more` (steps 3 (b) and 4). A job whose output is complete is skipped, so the same command resumes after a stop.

```bash
#!/bin/bash
# M4.4 freeze runs (technical Section 8, steps 2 (c), 3 and 4). Resumable: a job whose output is complete is
# skipped, and gatool itself skips complete seeds and reruns partial ones (technical Section 7.1).
# Usage: ./jobs.sh count|w20|frozen0|match|more [preset ...]
#   count : step 2 (c), seed 0 of reference cpga afga ssga with M3.4b's counting wrapper on the frozen toybwr,
#           4 processes at once, 1 worker each -> $W/step2c/<preset>/
#   w20   : step 3 (a), seed 0 of the four presets in W-2.0 (toybwr 2.0.0), 4 processes -> $W/step3a/$TAG/<preset>/
#   frozen0: step 3 (a), the same invocation in the repo (frozen toybwr) -> $W/step3a/$TAG/<preset>/
#   match : steps 3 (b) and 4, all five presets on the frozen toybwr, seeds 0-9 (afga 0-4), one preset at a
#           time with 4 workers -> $W/match/<preset>/
#   more  : the S§9.1 rerun of a failing figure, seeds 10-19 (afga 5-14) of the presets named -> $W/more/<preset>/
# Environment: REPO (frozen repo, default /home/user/GeneticAlgorithms), WT (W-2.0 worktree), W (output root).
REPO=${REPO:-/home/user/GeneticAlgorithms}; WT=${WT:-/home/user/gatool-proto/m4.4-w20}
W=${W:-/home/user/gatool-proto/m4.4-work}; S=$(cd "$(dirname "$0")" && pwd)
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1      # one BLAS thread (F-0063)
mode=$1; shift
case $mode in
count)
  for p in reference cpga afga ssga; do
    od=$W/step2c/$p; [ -f $od/count220_seed0.json ] && continue; mkdir -p $od
    ( cd $REPO && python3 -I $S/count_extrap_220.py $REPO $p 240 0 $od > $od/log_seed0.txt 2>&1; echo "count $p exit $?" ) &
  done; wait ;;
w20|frozen0)
  # TAG names the output set (default: w20 / frozen); the same invocation on both sides (--seeds 0 --workers 1)
  if [ $mode = w20 ]; then dir=$WT; tag=${TAG:-w20}; else dir=$REPO; tag=${TAG:-frozen}; fi
  for p in reference cpga afga ssga; do
    od=$W/step3a/$tag/$p; [ -f $od/summary.json ] && continue; mkdir -p $od
    ( cd $dir && python3 -m gatool run --preset $p --seeds 0 --workers 1 --out $od > $od.log 2>&1; echo "$mode $p exit $?" ) &
  done; wait ;;
match|more)
  for p in ${@:-reference cpga afga ssga specpga}; do
    if [ $mode = match ]; then s=0-9; [ $p = afga ] && s=0-4; od=$W/match/$p
    else s=10-19; [ $p = afga ] && s=5-14; od=$W/more/$p; fi
    mkdir -p $(dirname $od)
    ( cd $REPO && python3 -m gatool run --preset $p --seeds $s --workers 4 --out $od > $od.log 2>&1 ); echo "$mode $p exit $?"
  done ;;
*) echo "unknown mode $mode"; exit 2 ;;
esac
echo "DONE $mode"
```

### 6.8 Step 3 (a): the leaf-by-leaf comparison (`cmp_identity.py`)

```python
"""Step 3 (a) of the M4.4 freeze: one preset seed in W-2.0 (toybwr 2.0.0) against the frozen toybwr, leaf by leaf.

Usage: python3 -I cmp_identity.py <W-2.0 run_seed<k>.json> <frozen run_seed<k>.json> [<out_json>]

Technical Section 8, step 3 (a): the two run files must be bit-identical except
  * the identifier and the fields derived from it: ``model_version``, ``verified`` and the W1 warning
    (``warnings`` is compared with every W1 entry removed; the remaining entries must be equal);
  * ``config.fuel.descriptors``, ``config.fuel.loadings`` and ``config.fuel.source`` (Section 3.2, R11: they
    record the data file and differ between toybwr versions by design);
  * the run-time fields: ``time_s`` (anywhere), ``config.run.out``, ``config.run.seeds`` and
    ``config.run.workers`` (the invocation; ``config_hash`` leaves the same three out), and ``git_commit``
    (W-2.0 carries a changed ``toybwr/``, so its commit is marked ``-dirty``; both are printed).
For the freeze record both sides are run with the same invocation (``--seeds 0 --workers 1``), so the
seed list and worker count are equal anyway, and so is W4 (which depends on the number of seeds).
Everything else is compared exactly, as parsed JSON values (floats as written, bit for bit): in
particular ``config.fuel.gene``, ``config_hash``, ``window_efpd``, every design record with its
``efpd_extrapolated``, the hall of fame and the whole history, ``n_feasible`` included (both runs use the
same frozen code; technical Section 8, item 6).  If each run file has a ``summary.json`` beside it, the
summaries' ``n_efpd_extrapolated`` (the count of flagged reported designs) must be equal too.  Prints the excepted differences, every other difference
and "identical: True/False"; writes the same to out_json if given.  Exit code 0 if identical, 1 if not.
Raises OSError or ValueError on a missing or malformed file.
"""
import json
import os
import sys

EXCEPT_PREFIX = (".config.fuel.descriptors", ".config.fuel.loadings", ".config.fuel.source", ".config.run.seeds",
                 ".config.run.workers")
EXCEPT_EXACT = {".model_version", ".verified", ".config.run.out", ".git_commit"}


def leaves(x, p=""):
    """Yield (path, value) for every leaf of a JSON value (an empty dict or list is a leaf)."""
    if isinstance(x, dict) and x:
        for k in x:
            yield from leaves(x[k], f"{p}.{k}")
    elif isinstance(x, list) and x:
        for i, v in enumerate(x):
            yield from leaves(v, f"{p}[{i}]")
    else:
        yield p, x


def excepted(path):
    """True for a leaf that step 3 (a) leaves out of the identity (see the module docstring)."""
    return (path in EXCEPT_EXACT or path.startswith(EXCEPT_PREFIX) or path.endswith(".time_s")
            or path.startswith(".warnings"))


def main(argv):
    """Compare the two run files and report."""
    a, b = (json.load(open(f)) for f in argv[:2])
    la, lb = dict(leaves(a)), dict(leaves(b))
    keys = sorted(set(la) | set(lb))
    diff = [k for k in keys if not excepted(k) and (k not in la or k not in lb or la[k] != lb[k])]
    exc = [k for k in keys if excepted(k) and la.get(k, "<absent>") != lb.get(k, "<absent>")]
    wa = [w for w in a.get("warnings", []) if w[0] != "W1"]
    wb = [w for w in b.get("warnings", []) if w[0] != "W1"]
    res = dict(w20=argv[0], frozen=argv[1], n_leaves=[len(la), len(lb)], n_compared=len(keys) - sum(map(excepted, keys)),
               differences=diff, warnings_without_W1_equal=wa == wb,
               warnings=[[w[0] for w in a.get("warnings", [])], [w[0] for w in b.get("warnings", [])]],
               excepted_differing=sorted({".".join(k.split(".")[:4]) if k.startswith(".config.fuel") else k for k in exc}), model_version=[a.get("model_version"), b.get("model_version")],
               verified=[a.get("verified"), b.get("verified")], git_commit=[a.get("git_commit"), b.get("git_commit")],
               gene_equal=a["config"]["fuel"].get("gene") == b["config"]["fuel"].get("gene"),
               reported_efpd_extrapolated=[a["reported"].get("efpd_extrapolated"), b["reported"].get("efpd_extrapolated")],
               fittest_efpd_extrapolated=[a["fittest"].get("efpd_extrapolated"), b["fittest"].get("efpd_extrapolated")])
    sums = [os.path.join(os.path.dirname(os.path.abspath(f)), "summary.json") for f in argv[:2]]
    if all(os.path.exists(f) for f in sums):       # the per-configuration count of flagged reported designs
        res["summary_n_efpd_extrapolated"] = [json.load(open(f)).get("n_efpd_extrapolated") for f in sums]
    counts_equal = len(set(map(str, res.get("summary_n_efpd_extrapolated", [0])))) == 1
    res["identical"] = not diff and res["warnings_without_W1_equal"] and counts_equal
    for k in ("summary_n_efpd_extrapolated", "n_leaves", "n_compared", "model_version", "verified", "git_commit", "warnings", "gene_equal",
              "reported_efpd_extrapolated", "fittest_efpd_extrapolated", "excepted_differing"):
        if k not in res:
            continue
        print(f"{k}: {res[k]}")
    for k in diff:
        print("DIFF", k, la.get(k, "<absent>"), lb.get(k, "<absent>"))
    print(f"identical: {res['identical']}")
    if len(argv) > 2:
        with open(argv[2], "w") as f:
            json.dump(res, f, indent=1)
    return 0 if res["identical"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

### 6.9 After the freeze commit (`post_freeze.sh`)

```bash
#!/bin/bash
# M4.4 after the freeze commit: confirm step 3 (a) on the freeze commit, then the full suite and every slow test.
# Resumable: each step writes <name>.done when it finished; a rerun skips finished steps.
S=$(cd "$(dirname "$0")" && pwd); W=/home/user/gatool-proto/m4.4-work; REPO=/home/user/GeneticAlgorithms
cd $W
step() { [ -f $W/post/$1.done ] && { echo "skip $1"; return; }; echo "start $1 $(date -u +%FT%TZ)"; shift; "$@"; rc=$?; echo "rc $rc"; return $rc; }
mkdir -p $W/post
step w20c bash -c "TAG=w20c $S/jobs.sh w20 && TAG=frozenc $S/jobs.sh frozen0 && touch $W/post/w20c.done"
step suite bash -c "cd $REPO && GATOOL_SLOW=1 python3 -m pytest -q -rs -p no:cacheprovider tests --deselect tests/gatool/test_preset_match.py > $W/post/suite.log 2>&1; echo \$? > $W/post/suite.rc; touch $W/post/suite.done"
step t16 bash -c "cd $REPO && GATOOL_SLOW=1 GATOOL_SLOW_WORKERS=4 python3 -m pytest -q -s -rs -p no:cacheprovider tests/gatool/test_preset_match.py > $W/post/t16.log 2>&1; echo \$? > $W/post/t16.rc; touch $W/post/t16.done"
step toybwr bash -c "cd $REPO && python3 -m pytest -q -p no:cacheprovider toybwr/tests > $W/post/toybwr.log 2>&1; echo \$? > $W/post/toybwr.rc; touch $W/post/toybwr.done"
echo ALLDONE
```

## 7. Results

### Cell R0: the recordings exist and match Cell R7 (F-0106)

Run from `/home/user/gatool-proto/m3.4b-work`: `python3 -I <scripts>/cmp_rerun220.py runs runs_rerun rows210 rows210_rerun`, then the call and row counts of each `rows_seed0.json` and the files' SHA-256 (`rows210/` and `rows210_rerun/` give the same hashes).

```text
json files compared: 46
rows210 specpga: npz arrays ['t', 'E0', 'fresh', 'cost', 'n_fresh', 'dig', 'L_efpd', 'keff_last'] and rows_seed0.json compared
rows210 cpga: npz arrays ['t', 'E0', 'fresh', 'cost', 'n_fresh', 'dig', 'L_efpd', 'keff_last'] and rows_seed0.json compared
differences: 0
cpga: 547 calls, 32110 rows
specpga: 547 calls, 32250 rows
07d2b53f874d567004e8ea6a94b10ea503fc758f7568508efc69311a70395d65  rows210/cpga/rows_seed0.json
9a53fe11ca76e2f575937c72a83272f5a63793e3905f6b05b6558c6dee31dd42  rows210/cpga/rows_seed0.npz
885584c521bd767145fb73f1f03b107d414df1aca3041935147c571f5c94dd2d  rows210/specpga/rows_seed0.json
2ac88f852620e29172cf6351150326d3cbb7593905fdb9229ae6223bab78e45e  rows210/specpga/rows_seed0.npz
```

Both recordings exist; "differences: 0", as in Cell R7; 547 calls each, 32,110 rows (`cpga`) and 32,250 rows (`specpga`), 64,360 in all, as in Cell R2. I did not remake them.

### Cell R1: step 1, the frozen toybwr

At 025f323 (before the freeze commit), `python3 -I freeze_env.py /home/user/GeneticAlgorithms`:

```text
HEAD 025f323efd9a969015c46e99c71bb18127328dd9
last commit touching toybwr/ 576c314f2d1a644bb950e01d6f88c56221a1fa87
toybwr/ tree at HEAD 690f7930cc5ea2fe4c3c3b8be25bec058ac70452 at 576c314 690f7930cc5ea2fe4c3c3b8be25bec058ac70452
git diff 576c314 HEAD -- toybwr: 0 bytes
git status --porcelain -- gatool ssga toybwr: ''
MODEL_VERSION 2.2.0
toybwr.__file__ /home/user/GeneticAlgorithms/toybwr/__init__.py (repo's own: True )
RELEASED_DATA_SHA256 bwr_toy_data.json ad4809074f80290efd3df931c46881bc6bdbd8bc4c5d098aac4f31280ae077d3
RELEASED_DATA_SHA256 bwr_toy_data_560.json dcbc85aa4eff4281660888acb2018fafad8ce0b31100d494c7b121a3f32f1689
RELEASED_DATA_SHA256 bwr_toy_data_764.json 8493e4f321f0e6cf79085d5490d34717672e1d0fa62eb692ab8bd6c5c0b86b0c
gatool.fuel.LOADING_KEYS ('u235_kg_per_m', 'gd2o3_kg_per_m') == toybwr.checks.LOADING_KEYS: True
gatool.fom.EXTRAPOLATED_KEY 'L_extrapolated'
core 240: identifier bwr-toy-2.2.0+data.ad4809074f80; n_steps 7; window 684.782609 EFPD (fom.window 684.782609); old cap 880.434783 EFPD; result has L_extrapolated: True, L_extrap_efpd: True; keys with 'cap': []; 25 result keys
core 560: identifier bwr-toy-2.2.0+data.dcbc85aa4eff; n_steps 7; window 684.782609 EFPD (fom.window 684.782609); old cap 880.434783 EFPD; result has L_extrapolated: True, L_extrap_efpd: True; keys with 'cap': []; 25 result keys
core 764: identifier bwr-toy-2.2.0+data.8493e4f321f0; n_steps 7; window 684.782609 EFPD (fom.window 684.782609); old cap 880.434783 EFPD; result has L_extrapolated: True, L_extrap_efpd: True; keys with 'cap': []; 25 result keys
```

At the freeze commit 88d908d:

```text
HEAD 88d908d1f53c41f0323dc8028d7ab900e3aa4850
last commit touching toybwr/ 576c314f2d1a644bb950e01d6f88c56221a1fa87
toybwr/ tree at HEAD 690f7930cc5ea2fe4c3c3b8be25bec058ac70452 at 576c314 690f7930cc5ea2fe4c3c3b8be25bec058ac70452
git diff 576c314 HEAD -- toybwr: 0 bytes
git status --porcelain -- gatool ssga toybwr: ''
MODEL_VERSION 2.2.0
toybwr.__file__ /home/user/GeneticAlgorithms/toybwr/__init__.py (repo's own: True )
RELEASED_DATA_SHA256 bwr_toy_data.json ad4809074f80290efd3df931c46881bc6bdbd8bc4c5d098aac4f31280ae077d3
RELEASED_DATA_SHA256 bwr_toy_data_560.json dcbc85aa4eff4281660888acb2018fafad8ce0b31100d494c7b121a3f32f1689
RELEASED_DATA_SHA256 bwr_toy_data_764.json 8493e4f321f0e6cf79085d5490d34717672e1d0fa62eb692ab8bd6c5c0b86b0c
gatool.fuel.LOADING_KEYS ('u235_kg_per_m', 'gd2o3_kg_per_m') == toybwr.checks.LOADING_KEYS: True
gatool.fom.EXTRAPOLATED_KEY 'L_extrapolated'
core 240: identifier bwr-toy-2.2.0+data.ad4809074f80; n_steps 7; window 684.782609 EFPD (fom.window 684.782609); old cap 880.434783 EFPD; result has L_extrapolated: True, L_extrap_efpd: True; keys with 'cap': []; 25 result keys
core 560: identifier bwr-toy-2.2.0+data.dcbc85aa4eff; n_steps 7; window 684.782609 EFPD (fom.window 684.782609); old cap 880.434783 EFPD; result has L_extrapolated: True, L_extrap_efpd: True; keys with 'cap': []; 25 result keys
core 764: identifier bwr-toy-2.2.0+data.8493e4f321f0; n_steps 7; window 684.782609 EFPD (fom.window 684.782609); old cap 880.434783 EFPD; result has L_extrapolated: True, L_extrap_efpd: True; keys with 'cap': []; 25 result keys
```

- toybwr version 2.2.0; toybwr git commit 576c314 (`576c314f2d1a644bb950e01d6f88c56221a1fa87`, the last commit that touches `toybwr/`); `git diff 576c314 88d908d -- toybwr` is empty; the `toybwr/` tree is 690f793 on both.
- Identifiers: 240 `bwr-toy-2.2.0+data.ad4809074f80`, 560 `bwr-toy-2.2.0+data.dcbc85aa4eff`, 764 `bwr-toy-2.2.0+data.8493e4f321f0`, as M4.1d recorded.
- `toybwr.__file__` is the repo's own `toybwr/__init__.py`.
- 2.2.0 names: `gatool.fuel.LOADING_KEYS` = `toybwr.checks.LOADING_KEYS` = (`u235_kg_per_m`, `gd2o3_kg_per_m`); `gatool.fom.EXTRAPOLATED_KEY` = `L_extrapolated`, present in every result with `L_extrap_efpd`; no result key contains "cap".
- `git status --porcelain -- gatool ssga toybwr` is empty at both commits.

### Cell R2: step 2 (a), extrapolation check

`python3 -I extrap_check.py /home/user/GeneticAlgorithms <out>` (at 025f323; toybwr is the same at the freeze commit):

```text
560 reference pattern: bwr-toy-2.2.0+data.dcbc85aa4eff, n_steps 7, window 684.782609, old cap 880.434783, flagged 1 of 1, L_efpd 1081.68 to 1081.68 (1 distinct), max |L_extrap_efpd - (L_efpd - window)| 5.684341886080802e-14; checks {'tool_eq_toybwr': True, 'flag_eq_keff_test': True, 'flagged_past_window': True, 'flagged_extrap_amount': True, 'unflagged_extrap_zero': True, 'window_formula': True, 'no_cap': True, 'ref_above_cap': True}
764 reference pattern: bwr-toy-2.2.0+data.8493e4f321f0, n_steps 7, window 684.782609, old cap 880.434783, flagged 1 of 1, L_efpd 1146.28 to 1146.28 (1 distinct), max |L_extrap_efpd - (L_efpd - window)| 5.684341886080802e-14; checks {'tool_eq_toybwr': True, 'flag_eq_keff_test': True, 'flagged_past_window': True, 'flagged_extrap_amount': True, 'unflagged_extrap_zero': True, 'window_formula': True, 'no_cap': True, 'ref_above_cap': True}
240 fresh_types=all, 20 random keys: bwr-toy-2.2.0+data.ad4809074f80.types.885c52b49288, n_steps 11, window 1076.086957, old cap 1271.739130, flagged 20 of 20, L_efpd 1422.73 to 1666.95 (20 distinct), max |L_extrap_efpd - (L_efpd - window)| 2.2737367544323206e-13; checks {'tool_eq_toybwr': True, 'flag_eq_keff_test': True, 'flagged_past_window': True, 'flagged_extrap_amount': True, 'unflagged_extrap_zero': True, 'window_formula': True, 'no_cap': True}
PASS
```

| Loadings | Window | Old cap | Flagged | `L_efpd` range | Largest \|`L_extrap_efpd` − (`L_efpd` − window)\| | Result |
|---|---|---|---|---|---|---|
| 560 reference pattern (7 steps) | 684.78 | 880.43 | 1 of 1 | 1081.68 | 5.7e-14 | pass, above the old cap |
| 764 reference pattern (7 steps) | 684.78 | 880.43 | 1 of 1 | 1146.28 | 5.7e-14 | pass, above the old cap |
| 240, `fresh_types="all"`, 20 random keys (11 steps) | 1076.09 | 1271.74 | 20 of 20 | 1422.73 to 1666.95 (20 distinct) | 2.3e-13 | pass |

Every check holds on every loading: the tool's flag equals toybwr's, toybwr's flag equals its k-eff condition, the amount past the window is `L_efpd − window_efpd` within 1e-6, the window follows `n_steps` (7 and 11), and no length is held at the old cap.

### Cell R3a: step 2 (b), row-level check, `cpga` seed 0

`python3 -I replay_rows_220.py /home/user/GeneticAlgorithms /home/user/gatool-proto/m3.4b-work/rows210/cpga 0 <out>` (the two key lists printed by the script are left out here: 2.1.0's 21 row keys are `E_states, E_target, L_efpd, R, cost, cv, k_stuck, keff, keff_rod, n_fresh, n_solve_unconverged, p_haling, pbpr, rod_x, rpf_boc, rpf_max, rpf_states, sdm, search_converged, shortfall, violations`; the frozen toybwr has the same plus `L_extrap_efpd`, `L_extrapolated`):

```text
{
 "model_version": "2.2.0",
 "identifier": "bwr-toy-2.2.0+data.ad4809074f80",
 "seed": 0,
 "rec": "/home/user/gatool-proto/m3.4b-work/rows210/cpga",
 "n_calls": 547,
 "n_rows": 32110,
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

### Cell R3b: step 2 (b), row-level check, `specpga` seed 0

```text
{
 "model_version": "2.2.0",
 "identifier": "bwr-toy-2.2.0+data.ad4809074f80",
 "seed": 0,
 "rec": "/home/user/gatool-proto/m3.4b-work/rows210/specpga",
 "n_calls": 547,
 "n_rows": 32250,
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

| Recording | Rows | Below the old cap | of them bit-identical in all 21 keys | `L_extrapolated` = 2.1.0 k-eff test (below) | At the old cap | at or above it on the frozen toybwr, flagged | Keys that differ at the cap | Frozen `L_efpd` at the cap |
|---|---|---|---|---|---|---|---|---|
| `cpga` seed 0 | 32,110 | 32,110 | 32,110 | 32,110 (250 flagged) | 0 | – | – | – |
| `specpga` seed 0 | 32,250 | 31,198 | 31,198 | 31,198 (13,209 flagged) | 1,052 | 1,052 | `L_efpd` only (1,052) | 880.49 to 1194.48 EFPD (median 965.66) |
| total | 64,360 | 63,308 | 63,308 | 63,308 | 1,052 | 1,052 | | |

Per call, the settings differ only in the identifier (2.1.0's `bwr-toy-2.1.0+data.2516412fdf24` against the frozen one) and the non-row values only in `model_version` (547 calls each), as allowed. No row falls between the two cases (`n_other` 0). No exception. Both outputs equal M3.4b's Cell R2 outputs on the 2.2.0 build field for field (only the recording path is the same input). **Step 2 (b) passes.**

### Cell R4: step 2 (c), at-cap count, seed 0 of the four presets

`jobs.sh count` (four processes at once, 1 worker each), then the counts read from each `count220_seed0.json`:

| Preset | Evaluations (`n_eval`) | Model calls | Model rows | Rows past the window (`L_extrapolated`) | of them in the last scored cycle | Rows at or above `cap_2.1` − 1e-6 | Largest `L_extrap_efpd` | Largest `L_efpd` | Flag against the k-eff test, disagreements | Reported design flagged |
|---|---|---|---|---|---|---|---|---|---|---|
| `reference` | 4635 | 624 | 37096 | 9 | 1 | **0** | 18.70 | 703.48 | 0 | False |
| `cpga` | 4585 | 547 | 32110 | 250 | 26 | **0** | 112.01 | 796.79 | 0 | False |
| `afga` | 4632 | 624 | 37072 | 8 | 1 | **0** | 18.70 | 703.48 | 0 | False |
| `ssga` | 3628 | 624 | 29040 | 11 | 2 | **0** | 11.93 | 696.71 | 0 | False |

Every count equals M3.4b's for the same seeds on the 2.2.0 build (every field but `wall_s`) and M3.4's on toybwr 2.1.0 (past the window 9, 250, 8, 11; at the cap 0). **No evaluation reaches the old cap: step 2 (c) passes.** Evaluations past the window are counted above and are not limited.

### Cell R5: step 3 (a), identity of the four presets, toybwr 2.0.0 against the frozen toybwr (at 025f323)

`jobs.sh w20` (W-2.0 at 025f323 with dbd6484's `toybwr/`) and `jobs.sh frozen0` (repo at 025f323), then `python3 -I cmp_identity.py <W-2.0 run_seed0.json> <frozen run_seed0.json>` per preset:

```text
== reference
summary_n_efpd_extrapolated: [0, 0]
n_leaves: [2933, 3095]
n_compared: 2904
model_version: ['bwr-toy-2.0.0+data.4b40e548443b', 'bwr-toy-2.2.0+data.ad4809074f80']
verified: [True, False]
git_commit: ['025f323efd9a969015c46e99c71bb18127328dd9-dirty', '025f323efd9a969015c46e99c71bb18127328dd9']
warnings: [['W4'], ['W1', 'W4']]
gene_equal: True
reported_efpd_extrapolated: [False, False]
fittest_efpd_extrapolated: [False, False]
excepted_differing: ['.config.fuel.descriptors', '.config.fuel.loadings', '.config.fuel.source', '.config.run.out', '.git_commit', '.model_version', '.time_s', '.verified', '.warnings[0][0]', '.warnings[0][1]', '.warnings[1][0]', '.warnings[1][1]']
identical: True
== cpga
summary_n_efpd_extrapolated: [0, 0]
n_leaves: [4065, 4227]
n_compared: 4036
model_version: ['bwr-toy-2.0.0+data.4b40e548443b', 'bwr-toy-2.2.0+data.ad4809074f80']
verified: [True, False]
git_commit: ['025f323efd9a969015c46e99c71bb18127328dd9-dirty', '025f323efd9a969015c46e99c71bb18127328dd9']
warnings: [['W4'], ['W1', 'W4']]
gene_equal: True
reported_efpd_extrapolated: [False, False]
fittest_efpd_extrapolated: [False, False]
excepted_differing: ['.config.fuel.descriptors', '.config.fuel.loadings', '.config.fuel.source', '.config.run.out', '.git_commit', '.model_version', '.time_s', '.verified', '.warnings[0][0]', '.warnings[0][1]', '.warnings[1][0]', '.warnings[1][1]']
identical: True
== afga
summary_n_efpd_extrapolated: [0, 0]
n_leaves: [2933, 3095]
n_compared: 2904
model_version: ['bwr-toy-2.0.0+data.4b40e548443b', 'bwr-toy-2.2.0+data.ad4809074f80']
verified: [True, False]
git_commit: ['025f323efd9a969015c46e99c71bb18127328dd9-dirty', '025f323efd9a969015c46e99c71bb18127328dd9']
warnings: [['W4'], ['W1', 'W4']]
gene_equal: True
reported_efpd_extrapolated: [False, False]
fittest_efpd_extrapolated: [False, False]
excepted_differing: ['.config.fuel.descriptors', '.config.fuel.loadings', '.config.fuel.source', '.config.run.out', '.git_commit', '.model_version', '.time_s', '.verified', '.warnings[0][0]', '.warnings[0][1]', '.warnings[1][0]', '.warnings[1][1]']
identical: True
== ssga
summary_n_efpd_extrapolated: [0, 0]
n_leaves: [3315, 3477]
n_compared: 3286
model_version: ['bwr-toy-2.0.0+data.4b40e548443b', 'bwr-toy-2.2.0+data.ad4809074f80']
verified: [True, False]
git_commit: ['025f323efd9a969015c46e99c71bb18127328dd9-dirty', '025f323efd9a969015c46e99c71bb18127328dd9']
warnings: [['W4'], ['W1', 'W4']]
gene_equal: True
reported_efpd_extrapolated: [False, False]
fittest_efpd_extrapolated: [False, False]
excepted_differing: ['.config.fuel.descriptors', '.config.fuel.loadings', '.config.fuel.source', '.config.run.out', '.git_commit', '.model_version', '.time_s', '.verified', '.warnings[0][0]', '.warnings[0][1]', '.warnings[1][0]', '.warnings[1][1]']
identical: True
```

| Preset | Leaves compared | Differences outside the excepted fields | `fuel.gene` equal | `efpd_extrapolated` (reported, fittest) W-2.0 / frozen | Summary count W-2.0 / frozen | Warnings W-2.0 / frozen | `verified` W-2.0 / frozen | Identical |
|---|---|---|---|---|---|---|---|---|
| `reference` | 2904 | 0 | True | False, False / False, False | 0 / 0 | W4 / W1, W4 | True / False | **True** |
| `cpga` | 4036 | 0 | True | False, False / False, False | 0 / 0 | W4 / W1, W4 | True / False | **True** |
| `afga` | 2904 | 0 | True | False, False / False, False | 0 / 0 | W4 / W1, W4 | True / False | **True** |
| `ssga` | 3286 | 0 | True | False, False / False, False | 0 / 0 | W4 / W1, W4 | True / False | **True** |

In W-2.0 the flag comes from the k-eff fallback (toybwr 2.0.0 has no `L_extrapolated`), on the frozen toybwr from `L_extrapolated`; they agree. The excepted fields that differ are exactly `config.fuel.descriptors`, `config.fuel.loadings`, `config.fuel.source`, `config.run.out`, `git_commit`, `model_version`, `time_s`, `verified` and the W1 entry of `warnings`. **Step 3 (a) passes for all four presets.**

Cross-check (information): each frozen seed-0 run file equals seed 0 of the 10-seed, 4-worker preset-match run (`match/<preset>/run_seed0.json`) in every leaf except `config.run.seeds`, `config.run.workers`, `config.run.out`, `time_s` and W4.

### Cell R6: step 3 (a) repeated on the freeze commit 88d908d

The same commands with W-2.0 reset to 88d908d (with dbd6484's `toybwr/`) and the repo at 88d908d (`post_freeze.sh`, step `w20c`; output sets `w20c` and `frozenc`):

```text
== reference
summary_n_efpd_extrapolated: [0, 0]
n_leaves: [2933, 3093]
n_compared: 2904
model_version: ['bwr-toy-2.0.0+data.4b40e548443b', 'bwr-toy-2.2.0+data.ad4809074f80']
verified: [True, True]
git_commit: ['88d908d1f53c41f0323dc8028d7ab900e3aa4850-dirty', '88d908d1f53c41f0323dc8028d7ab900e3aa4850']
warnings: [['W4'], ['W4']]
gene_equal: True
reported_efpd_extrapolated: [False, False]
fittest_efpd_extrapolated: [False, False]
excepted_differing: ['.config.fuel.descriptors', '.config.fuel.loadings', '.config.fuel.source', '.config.run.out', '.git_commit', '.model_version', '.time_s']
identical: True
== cpga
summary_n_efpd_extrapolated: [0, 0]
n_leaves: [4065, 4225]
n_compared: 4036
model_version: ['bwr-toy-2.0.0+data.4b40e548443b', 'bwr-toy-2.2.0+data.ad4809074f80']
verified: [True, True]
git_commit: ['88d908d1f53c41f0323dc8028d7ab900e3aa4850-dirty', '88d908d1f53c41f0323dc8028d7ab900e3aa4850']
warnings: [['W4'], ['W4']]
gene_equal: True
reported_efpd_extrapolated: [False, False]
fittest_efpd_extrapolated: [False, False]
excepted_differing: ['.config.fuel.descriptors', '.config.fuel.loadings', '.config.fuel.source', '.config.run.out', '.git_commit', '.model_version', '.time_s']
identical: True
== afga
summary_n_efpd_extrapolated: [0, 0]
n_leaves: [2933, 3093]
n_compared: 2904
model_version: ['bwr-toy-2.0.0+data.4b40e548443b', 'bwr-toy-2.2.0+data.ad4809074f80']
verified: [True, True]
git_commit: ['88d908d1f53c41f0323dc8028d7ab900e3aa4850-dirty', '88d908d1f53c41f0323dc8028d7ab900e3aa4850']
warnings: [['W4'], ['W4']]
gene_equal: True
reported_efpd_extrapolated: [False, False]
fittest_efpd_extrapolated: [False, False]
excepted_differing: ['.config.fuel.descriptors', '.config.fuel.loadings', '.config.fuel.source', '.config.run.out', '.git_commit', '.model_version', '.time_s']
identical: True
== ssga
summary_n_efpd_extrapolated: [0, 0]
n_leaves: [3315, 3475]
n_compared: 3286
model_version: ['bwr-toy-2.0.0+data.4b40e548443b', 'bwr-toy-2.2.0+data.ad4809074f80']
verified: [True, True]
git_commit: ['88d908d1f53c41f0323dc8028d7ab900e3aa4850-dirty', '88d908d1f53c41f0323dc8028d7ab900e3aa4850']
warnings: [['W4'], ['W4']]
gene_equal: True
reported_efpd_extrapolated: [False, False]
fittest_efpd_extrapolated: [False, False]
excepted_differing: ['.config.fuel.descriptors', '.config.fuel.loadings', '.config.fuel.source', '.config.run.out', '.git_commit', '.model_version', '.time_s']
identical: True
```

| Preset | Leaves compared | Differences outside the excepted fields | `fuel.gene` equal | `efpd_extrapolated` (reported, fittest) W-2.0 / frozen | Summary count W-2.0 / frozen | Warnings W-2.0 / frozen | `verified` W-2.0 / frozen | Identical |
|---|---|---|---|---|---|---|---|---|
| `reference` | 2904 | 0 | True | False, False / False, False | 0 / 0 | W4 / W4 | True / True | **True** |
| `cpga` | 4036 | 0 | True | False, False / False, False | 0 / 0 | W4 / W4 | True / True | **True** |
| `afga` | 2904 | 0 | True | False, False / False, False | 0 / 0 | W4 / W4 | True / True | **True** |
| `ssga` | 3286 | 0 | True | False, False / False, False | 0 / 0 | W4 / W4 | True / True | **True** |

All four presets: identical reference True, cpga True, afga True, ssga True. **Step 3 (a) passes on the freeze commit too.** On the freeze commit both identifiers are listed in `VERIFIED_240_IDS`, so neither side warns W1 and both are verified; only W4 (one seed) remains on each side.

### Cell R7: step 3 (b), `specpga` by S§9.1 [D16]

From `build/calcs/preset_match.md`, Cells R1 and R2 (seeds 0 to 9 on the frozen toybwr against the 10 stored runs; rule of technical Section 8 step 4, as decided in D-0007, F-0107 option 1):

| Part | Result |
|---|---|
| (1) Welch t, tool − stored, first 10 seeds | F_ref −0.90, EFPD +0.78, cost +0.85, PBPR +0.68, SDM −0.63: all \|t\| < 2.1, no rerun needed |
| (2) mean best F_ref, generations 10, 25, 50, 75 | +0.10, −0.23, −0.37, −1.43 standard errors: all within two |
| Verdict | **pass** |
| Reported designs with `efpd_extrapolated` true | 9 of 10 (all seeds but 4) |
| Reported designs equal to the stored ones in F_ref, EFPD, cost, PBPR and SDM | 5 of 10 (seeds 1, 3, 4, 5, 7) |

The figures equal M3.4b's Cells R4 and R4b on the 2.2.0 build. By decision #16 the pass makes the stored `specpga` runs count for the frozen identifier, so the freeze commit lists `cp+spe` under it (technical Section 8, item 4).

### Cell R8: clean rerun of step 2 on the freeze commit

At 88d908d, into `$W/rerun/` (a new output root): `extrap_check.py`, both replays (in parallel), and `W=$W/rerun jobs.sh count`. Then `cmp` of the step 2 (a) output text and both replay JSON files against Cells R2, R3a and R3b, and a field-by-field comparison of the four `count220_seed0.json` files against Cell R4 (`wall_s` excepted):

```text
2a-same
2b-cpga-same
2b-specpga-same
reference differs in []
cpga differs in []
afga differs in []
ssga differs in []
```

Every step 2 output is reproduced exactly on the freeze commit. Step 3 (a) was repeated there in Cell R6, and step 3 (b) by test 16 (`build/calcs/preset_match.md` Cell R3).

## 8. Conclusions

1. **Frozen toybwr:** toybwr 2.2.0, git commit 576c314, imported from the repo's own `toybwr/`, unchanged at the freeze commit 88d908d (`git diff 576c314 88d908d -- toybwr` empty). Identifiers: 240 `bwr-toy-2.2.0+data.ad4809074f80`, 560 `bwr-toy-2.2.0+data.dcbc85aa4eff`, 764 `bwr-toy-2.2.0+data.8493e4f321f0`.
2. **Step 2 passes.** The extrapolation is toybwr's documented one, the tool's flag is toybwr's, and there is no cap (2 (a)). M3.4b's recordings are intact, and every one of the 63,308 recorded rows below the old cap is bit-identical on the frozen toybwr, with the 1,052 at-cap rows moved to or above the old cap and flagged, `L_efpd` the only key that moves (2 (b)). Seed 0 of the four presets never reaches the old cap (2 (c)). So toybwr 2.2.0 changes nothing for `reference`, `cpga`, `afga` and `ssga` (F-0062's test, as designed).
3. **Step 3 (a) passes:** `reference`, `cpga` (old gene), `afga` and `ssga` seed 0 give bit-identical run files on toybwr 2.0.0 and the frozen toybwr, apart from the fields Section 8 names, with `fuel.gene` and `efpd_extrapolated` (and its count) equal; at 025f323 and again at the freeze commit.
4. **Step 3 (b): `specpga` passes S§9.1** on the frozen toybwr (decision #16), with 9 of 10 reported designs extrapolated.
5. **For the product:** the freeze commit 88d908d lists the frozen 240 identifier in `VERIFIED_240_IDS` with `ref`, `cp`, `af`, `ss` and `cp+spe`. Nothing stops the freeze; the declaration is the Team Lead's.

## 9. How to reproduce

Environment: Linux, Python 3.13.18, numpy 2.5.3 (scipy 1.18.1, matplotlib 3.11.2, pytest 9.1.1 installed, not used by these scripts); up to 4 processes. About 2 minutes for steps 1 and 2 (a) and (b), 3 minutes for step 2 (c), 3 minutes for each side of step 3 (a).

1. Repo at the freeze commit (88d908d) with a clean `git status -- gatool ssga toybwr`. Scripts: `.devteam/gatool/_runs/D-0007-engineer-m4.4/scripts/` (or Section 6). Output root `W=/home/user/gatool-proto/m4.4-work`.
2. W-2.0: `git worktree add --detach /home/user/gatool-proto/m4.4-w20 88d908d`; inside it only: `git checkout dbd6484 -- toybwr`, then `git diff --name-only --diff-filter=A dbd6484 88d908d -- toybwr | xargs git rm -q` (removes the seven test files added after 2.0.0); `git diff dbd6484 -- toybwr` must be empty.
3. Cell R0: `cd /home/user/gatool-proto/m3.4b-work && python3 -I <scripts>/cmp_rerun220.py runs runs_rerun rows210 rows210_rerun`.
4. Cell R1: `python3 -I <scripts>/freeze_env.py /home/user/GeneticAlgorithms`.
5. Cell R2: `python3 -I <scripts>/extrap_check.py /home/user/GeneticAlgorithms $W/step2a/extrap_check.json`.
6. Cells R3a, R3b: `for p in cpga specpga; do python3 -I <scripts>/replay_rows_220.py /home/user/GeneticAlgorithms /home/user/gatool-proto/m3.4b-work/rows210/$p 0 $W/step2b/replay_${p}_seed0.json; done` (about 1 and 2 minutes).
7. Cell R4: `<scripts>/jobs.sh count`.
8. Cells R5, R6: `<scripts>/jobs.sh w20; <scripts>/jobs.sh frozen0`, then `python3 -I <scripts>/cmp_identity.py $W/step3a/w20/<p>/run_seed0.json $W/step3a/frozen/<p>/run_seed0.json` for each preset. With `TAG=<name>` the two output sets get other names.
9. Cell R7: see `build/calcs/preset_match.md`, Section 9.
10. Cell R8: steps 5 to 7 again with `W=$W/rerun` and new output paths, then compare as in Cell R8.

Expected: the outputs above. Every run is deterministic for the same code and seed; only wall times, output folders and `git_commit` differ.
