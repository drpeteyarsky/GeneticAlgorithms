---
id: CALC-PRESET-MATCH
type: calc-notebook
author_role: engineer
milestone: M4.4
version: 1
status: draft
owner: team
inputs: [SPEC-TECH-001 v7 Section 8 (step 3 (b), step 4, items 4 and 6) and Section 9 (tests 1 and 16), docs/gatool/spec.md S§9.1 (as quoted in F-0107), PLAN-MS-001 v8 (M4.4), test plan v2 (FZ-3b, FZ-4, T16, T1.d), D-0007 (freeze declared in advance on conditions; F-0107 option 1), decision #16, F-0053, F-0107, CALC-TOYBWR-IDENTITY, CALC-EXTRAP-220-BUILD v2 (Cells R3, R4, R4b), results/ (stored runs), repo at 025f323 and the freeze commit 88d908d]
visible_to: [technical-writer, team-lead, architect, engineer, test-engineer, qa-reviewer, liaison]
---
# Calculation notebook: the S§9.1 preset match at the M4.4 freeze

Format: Markdown with fenced code blocks and the C13 sections (Jupyter is not installed). Scripts are in `.devteam/gatool/_runs/D-0007-engineer-m4.4/scripts/`; outputs in `/home/user/gatool-proto/m4.4-work/`.

## 1. Header

| Field | Value |
|---|---|
| id | CALC-PRESET-MATCH (`build/calcs/preset_match.md`) |
| purpose | S§9.1 for the five presets on the frozen toybwr against their stored seeds: `reference`, `cpga`, `afga`, `ssga` (step 4, after step 3 (a)) and `specpga` (step 3 (b), by S§9.1 only); the pass or fail of each, and the count of reported designs with `efpd_extrapolated` true |
| supports | the freeze decision (D-0007 Notes: the freeze is declared in advance on conditions, by the Team Lead after M4.4; decision #7); technical v7 Section 8 step 4 and step 3 (b); decision #16 (`specpga` verified by the S§9.1 match on the frozen toybwr; its result sets `cp+spe` in `VERIFIED_240_IDS`); F-0107 option 1 (D-0007); F-0053 (freeze part); test 16; freeze record `build/notes/M4.4-freeze.md` |
| author | Engineer, dispatch D-0007 (M4.4) |
| version | 1 |
| change note | v1: first version. |

## 2. Purpose

AC-3's standard for every preset is S§9.1's statistical match against the stored runs. For `reference`, `cpga`, `afga` and `ssga` the identity check (step 3 (a), `build/calcs/toybwr_identity.md` Cell R5) already shows their runs unchanged; this notebook applies S§9.1 to all 10 (or 5) seeds. For `specpga`, whose cycle lengths at toybwr 2.1.0's old cap change under 2.2.0, S§9.1 is the whole verification (decision #16). Questions:

1. Does each preset pass both parts of S§9.1 on the frozen toybwr?
2. For `specpga`: pass or fail, and how many reported designs have `efpd_extrapolated` true?
3. Which `VERIFIED_240_IDS` entry follows (technical Section 8, item 4)?

## 3. Inputs and sources

| Name | Value | Units | Source | Why chosen |
|---|---|---|---|---|
| Code and toybwr | repo at 025f323 (the freeze commit 88d908d changes only `VERIFIED_240_IDS` and tests, which change no number); toybwr 2.2.0, 576c314's `toybwr/` | – | `build/calcs/toybwr_identity.md` Cell R1 | the frozen setup |
| Tool runs | `python3 -m gatool run --preset <p> --seeds 0-9 --workers 4` (`afga`: `0-4`), 240 default problem, presets at their defaults (`cpga` and `specpga` on the old gene) | – | technical Section 8 step 4 | the stored seeds |
| Stored runs | `reference`: `results/ssga-bwr/reference-ga`; `cpga`: `results/cpga` (seeds 0 to 4) and `results/specpga/cpga-seeds5-9` (5 to 9); `afga`: `results/afga` (0 to 4); `ssga`: `results/ssga-bwr` (rows of `multiseed_summary.json` = the `final` design); `specpga`: `results/specpga` | – | repo `results/`; CALC-EXTRAP-EXPOSURE (same folders) | the stored runs, toybwr 2.0.0 |
| Loader | `gatool.compare.load`: figures of the reported designs; per-generation best F_ref from the history (`F_ref_of_best` in gatool runs; stored `best_F`, `F_ref_of_best` or `fit_F_ref`) | – | `gatool/compare.py` | the tool's own reader, also used by test 16; `n_feasible` is not read (technical Section 8, item 6) |
| Welch t | `gatool.compare.welch(a, b)` = (mean_a − mean_b) / sqrt(s_a²/n_a + s_b²/n_b), sample variances (ddof 1), tool minus stored | – | `gatool/compare.py` | S§9.1 part 1 |
| Pass limit, part 1 | \|t\| < 2.1 | – | S§9.1 | the spec's limit |
| Rerun, part 1 | a failing figure: seeds 10 to 19 (`afga` 5 to 14) join the first ones; t recomputed over all the tool's seeds | – | D-0007, F-0107 option 1 | as decided |
| Part 2 | mean best F_ref at generations 10, 25, 50, 75 within 2 SE of the stored mean; SE = stored SD (ddof 1) / sqrt(number of stored seeds); no rerun | – | S§9.1; D-0007, F-0107 option 1 | as decided |
| Workers | 4 | – | the Liaison's note | task |

## 4. Assumptions and limitations

1. **History index = generation.** Index g of the history is generation g (generation 0 first), on both sides, as in M3.4b's `s91b.py`.
2. **"Within two standard errors"** is read as \|difference\| ≤ 2 SE, as in M3.4b's Cell R4b.
3. **No rerun was needed.** No figure failed part 1 on any preset, so seeds 10 to 19 (5 to 14) were not run; `preset_match.py` and test 16 run them only when a figure fails.
4. **The four identity presets give t = 0 by construction**: their run files equal the stored ones seed by seed (Cell R2). The S§9.1 rows for them confirm this, they test nothing new.
5. **`specpga`'s stored runs are toybwr 2.0.0's**, where cycle lengths at the old cap are capped; on the frozen toybwr they are extrapolated. A difference is therefore toybwr's change, not the tool's (decision #16).

## 5. Method

1. Run each preset's first seeds on the frozen toybwr (`jobs.sh match`).
2. Part 1: for each of F_ref, EFPD (`L_efpd`), cost, PBPR and SDM of the reported designs, Welch's t (tool minus stored); pass if \|t\| < 2.1; on a fail, run the 10 more seeds (`jobs.sh more <preset>`) and recompute t over all the tool's seeds.
3. Part 2: at generations 10, 25, 50 and 75, the tool's mean best F_ref minus the stored mean, divided by the stored SE; pass if within ±2.
4. A preset passes when all five figures and all four generations pass. Count the reported designs with `efpd_extrapolated` true.
5. Per seed (Cell R2), whether the tool's reported design equals the stored one in all five figures and whether the history's best F_ref list equals the stored one.
6. Test 16 repeats the computation inside pytest on the freeze commit (Cell R3).

## 6. Code

### 6.1 The S§9.1 computation (`preset_match.py`)

```python
"""S§9.1 preset match on the frozen toybwr (M4.4, technical Section 8, step 4; steps 3 (b) for specpga).

Usage: python3 -I preset_match.py <repo root> <match root> <more root> <out_json> [preset ...]

For each preset (default: reference cpga afga ssga specpga), the tool's runs in <match root>/<preset>/
(seeds 0-9, afga 0-4) are compared with the stored runs under <repo root>/results/ by S§9.1, as decided in
D-0007 (F-0107 option 1):
  part 1: Welch's t (tool minus stored, ``gatool.compare.welch``) on F_ref, EFPD (``L_efpd``), cost, PBPR and
          SDM of the reported designs; a figure passes when |t| < 2.1.  A failing figure is recomputed over
          the first seeds plus the 10 more seeds of <more root>/<preset>/ (seeds 10-19, afga 5-14), which join
          the first ones, against the same stored seeds; it is a mismatch only if it still fails.  If the
          more seeds are not there yet, the figure is reported as "needs rerun".
  part 2: the mean best F_ref at generations 10, 25, 50 and 75 over the tool's first seeds must lie within
          two standard errors of the stored mean, SE = stored seeds' SD (ddof=1) / sqrt(their number).
          No rerun: a generation outside the band fails the preset.
A preset passes when every figure and every generation passes.  It also reports the number of reported
designs with ``efpd_extrapolated`` true (first seeds; and over the more seeds where used) and the model
identifiers of both sides.  Both sides are read with the tool's own loader ``gatool.compare.load`` (stored
history key ``best_F``, ``F_ref_of_best`` or ``fit_F_ref``; the history's ``n_feasible`` is not used).
Writes every number to out_json and prints Markdown tables.  Returns exit code 0 (the verdicts are data).
Raises ``gatool.compare.CompareError`` on a missing or malformed folder.
"""
import json
import os
import sys

STORED = {"reference": ["ssga-bwr/reference-ga"], "cpga": ["cpga", "specpga/cpga-seeds5-9"], "afga": ["afga"],
          "ssga": ["ssga-bwr"], "specpga": ["specpga"]}
FIGS = (("F_ref", "F_ref"), ("EFPD", "L_efpd"), ("cost", "cost"), ("PBPR", "pbpr"), ("SDM", "sdm"))
GENS = (10, 25, 50, 75)
T_MAX = 2.1


def main(argv):
    """Compute and print S§9.1 per preset; write the JSON record."""
    repo, match, more, out = os.path.abspath(argv[0]), argv[1], argv[2], argv[3]
    presets = argv[4:] or list(STORED)
    sys.path.insert(0, repo)
    import numpy as np
    from gatool.compare import load, welch
    res = {}
    for p in presets:
        st = load(",".join(os.path.join(repo, "results", d) for d in STORED[p]))
        tl = load(os.path.join(match, p))
        mp = os.path.join(more, p)
        tm = load(mp) if os.path.exists(os.path.join(mp, "summary.json")) else None
        rec = dict(stored_seeds=[x["seed"] for x in st["rows"]], tool_seeds=[x["seed"] for x in tl["rows"]],
                   stored_models=sorted(st["models"]), tool_models=sorted(tl["models"]),
                   more_seeds=[x["seed"] for x in tm["rows"]] if tm else None, part1={}, part2={})
        assert len(rec["tool_seeds"]) == len(rec["stored_seeds"]), (p, rec["tool_seeds"], rec["stored_seeds"])
        for lab, k in FIGS:
            a, b = np.array([x[k] for x in tl["rows"]], float), np.array([x[k] for x in st["rows"]], float)
            t = welch(a, b)
            f = dict(tool_mean=a.mean(), tool_sd=a.std(ddof=1), stored_mean=b.mean(), stored_sd=b.std(ddof=1), t=t,
                     passed_first=abs(t) < T_MAX)
            if not f["passed_first"]:
                if tm is None:
                    f["result"] = "needs rerun"
                else:
                    a2 = np.concatenate([a, [x[k] for x in tm["rows"]]])
                    f.update(t_rerun=welch(a2, b), n_tool_rerun=len(a2), tool_mean_rerun=a2.mean(),
                             tool_sd_rerun=a2.std(ddof=1))
                    f["result"] = "pass after rerun" if abs(f["t_rerun"]) < T_MAX else "fail"
            else:
                f["result"] = "pass"
            rec["part1"][lab] = f
        Hs = np.array([st["hist"][s] for s in sorted(st["hist"])], float)
        Ht = np.array([tl["hist"][s] for s in sorted(tl["hist"])], float)
        assert sorted(st["hist"]) == rec["stored_seeds"] and sorted(tl["hist"]) == rec["tool_seeds"], p
        for g in GENS:
            m, sd = Hs[:, g].mean(), Hs[:, g].std(ddof=1)
            se = sd / np.sqrt(len(Hs))
            mt = Ht[:, g].mean()
            rec["part2"][g] = dict(stored_mean=m, stored_sd=sd, se=se, tool_mean=mt, diff=mt - m, diff_se=(mt - m) / se,
                                   passed=bool(abs(mt - m) <= 2 * se))
        rec["n_extrapolated"] = sum(bool(x["extrap"]) for x in tl["rows"])
        rec["n_extrapolated_more"] = sum(bool(x["extrap"]) for x in tm["rows"]) if tm else None
        rec["extrapolated_seeds"] = [x["seed"] for x in tl["rows"] if x["extrap"]]
        rec["part1_pass"] = all(f["result"] in ("pass", "pass after rerun") for f in rec["part1"].values())
        rec["part1_pending"] = any(f["result"] == "needs rerun" for f in rec["part1"].values())
        rec["part2_pass"] = all(x["passed"] for x in rec["part2"].values())
        rec["verdict"] = ("pending rerun" if rec["part1_pending"] and rec["part2_pass"]
                          else "pass" if rec["part1_pass"] and rec["part2_pass"] else "fail")
        res[p] = rec
        print(f"\n### {p}: {rec['verdict']}\n\ntool seeds {rec['tool_seeds']} ({rec['tool_models']}); stored seeds "
              f"{rec['stored_seeds']} ({rec['stored_models']}); more seeds {rec['more_seeds']}; reported designs with "
              f"efpd_extrapolated true: {rec['n_extrapolated']} of {len(rec['tool_seeds'])} (seeds {rec['extrapolated_seeds']})"
              + (f", more seeds: {rec['n_extrapolated_more']}" if tm else ""))
        print("\n| figure | tool mean | tool SD | stored mean | stored SD | Welch t | result |\n|---|---|---|---|---|---|---|")
        for lab, f in rec["part1"].items():
            extra = f" (rerun over {f['n_tool_rerun']} seeds: t {f['t_rerun']:+.2f})" if "t_rerun" in f else ""
            print(f"| {lab} | {f['tool_mean']:.4f} | {f['tool_sd']:.4f} | {f['stored_mean']:.4f} | {f['stored_sd']:.4f} | "
                  f"{f['t']:+.2f} | {f['result']}{extra} |")
        print("\n| generation | stored mean | stored SD | SE | tool mean | difference | difference / SE | result |"
              "\n|---|---|---|---|---|---|---|---|")
        for g, x in rec["part2"].items():
            print(f"| {g} | {x['stored_mean']:.4f} | {x['stored_sd']:.4f} | {x['se']:.4f} | {x['tool_mean']:.4f} | "
                  f"{x['diff']:+.4f} | {x['diff_se']:+.2f} | {'pass' if x['passed'] else 'fail'} |")
    with open(out, "w") as f:
        json.dump(res, f, indent=1, default=float)
    print("\nverdicts:", {p: r["verdict"] for p, r in res.items()})
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

### 6.2 The per-seed table (`seed_table.py`)

```python
"""Per-seed table of the preset match (M4.4, build/calcs/preset_match.md, Cell R2).

Usage: python3 -I seed_table.py <repo root> <match root> [preset ...]

For each preset and seed, reads the tool's reported design (``<match root>/<preset>/``) and the stored one
(the same folders as ``preset_match.py``) with ``gatool.compare.load``, and prints F_ref, EFPD, cost, PBPR and
SDM of both, whether all five are equal exactly, the tool's ``efpd_extrapolated``, and, for the history,
whether the whole per-generation best F_ref list equals the stored one exactly.  Prints Markdown.
Returns nothing; raises ``gatool.compare.CompareError`` on a missing folder.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from preset_match import STORED  # noqa: E402  (the same stored folders)

FIGS = ("F_ref", "L_efpd", "cost", "pbpr", "sdm")


def main(argv):
    """Print one table per preset."""
    repo, match = os.path.abspath(argv[0]), argv[1]
    sys.path.insert(0, repo)
    from gatool.compare import load
    for p in argv[2:] or list(STORED):
        st = load(",".join(os.path.join(repo, "results", d) for d in STORED[p]))
        tl = load(os.path.join(match, p))
        srow = {x["seed"]: x for x in st["rows"]}
        print(f"\n{p}\n\n| seed | tool F_ref | stored F_ref | tool EFPD | stored EFPD | tool cost | stored cost | tool PBPR | "
              "stored PBPR | tool SDM | stored SDM | 5 figures equal | history best F_ref equal | efpd_extrapolated |\n|"
              + "---|" * 14)
        n_eq = n_h = 0
        for x in tl["rows"]:
            s = x["seed"]
            y = srow[s]
            eq = all(x[k] == y[k] for k in FIGS)
            heq = tl["hist"][s] == st["hist"][s]
            n_eq += eq
            n_h += heq
            print(f"| {s} | " + " | ".join(f"{x[k]:.4f} | {y[k]:.4f}" for k in FIGS) + f" | {eq} | {heq} | {x['extrap']} |")
        print(f"\n{p}: {n_eq} of {len(tl['rows'])} seeds with all five figures equal; {n_h} with the history's best F_ref equal")


if __name__ == "__main__":
    main(sys.argv[1:])
```

### 6.3 The runs

`jobs.sh match` (mode `match`; the whole script is in `build/calcs/toybwr_identity.md` Section 6.7):

```bash
for p in reference cpga afga ssga specpga; do
  s=0-9; [ $p = afga ] && s=0-4
  ( cd /home/user/GeneticAlgorithms && python3 -m gatool run --preset $p --seeds $s --workers 4 --out $W/match/$p > $W/match/$p.log 2>&1 )
done
```

### 6.4 Test 16 (`tests/gatool/test_preset_match.py`, in the freeze commit)

```python
"""Test 16 (technical spec Section 9; Section 8, steps 3 (b) and 4; spec S§9.1; M4.4): the five presets on the
repo's (frozen) toybwr against their stored seeds by S§9.1, as decided in D-0007 (F-0107 option 1).

For each preset the tool runs seeds 0 to 9 (``afga``: 0 to 4) on the 240 default problem, and the reported
designs are compared with the stored runs under ``results/``:

* part 1: Welch's t (``gatool.compare.welch``, tool minus stored) on F_ref, EFPD, cost, PBPR and SDM of the
  reported designs; a figure passes when |t| < 2.1.  A figure that fails is rerun with 10 more seeds
  (10 to 19; ``afga``: 5 to 14), which join the first ones, and its t is computed again over all the tool's
  seeds against the same stored seeds; it is a mismatch only if it still fails;
* part 2: the mean best F_ref at generations 10, 25, 50 and 75 of the tool's first seeds lies within two
  standard errors of the stored mean, the standard error being the stored seeds' SD (ddof=1) over the square
  root of their number.  No rerun: a generation outside the band fails the preset.

``reference``, ``cpga``, ``afga`` and ``ssga`` must pass.  ``specpga`` is reported on its own line (decision #16;
F-0097 until it is settled): pass or fail, the rerun seeds if any, and the number of reported designs with
``efpd_extrapolated`` true.  Its fail does not fail the test; ``VERIFIED_240_IDS`` must agree with its line
(``cp+spe`` under the repo's 240 identifier exactly when it passes; technical Section 8, item 4).
Both sides are read with the tool's own loader (``gatool.compare.load``); the history's ``n_feasible`` is not
used (technical Section 8, item 6).  The same computation, with every number, is in
``.devteam/gatool/build/calcs/preset_match.md`` (M4.4).

Slow (about 50 minutes with 4 workers, longer with fewer): runs only with GATOOL_SLOW=1.  The worker count is
GATOOL_SLOW_WORKERS (default 2), so a reviewer on a 2-worker budget can run it.
Run from the repository root:  GATOOL_SLOW=1 python3 -m pytest -q -s tests/gatool/test_preset_match.py
"""
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import gatool  # noqa: E402
from gatool.compare import load, welch  # noqa: E402
from gatool.settings import VERIFIED_240_IDS  # noqa: E402
from toybwr import ToyBWR  # noqa: E402

RESULTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "results")
pytestmark = pytest.mark.slow
WORKERS = int(os.environ.get("GATOOL_SLOW_WORKERS", "2"))
#: stored folders of each preset (cpga's seeds 5 to 9 are stored beside the specpga runs)
STORED = {"reference": ["ssga-bwr/reference-ga"], "cpga": ["cpga", "specpga/cpga-seeds5-9"], "afga": ["afga"],
          "ssga": ["ssga-bwr"], "specpga": ["specpga"]}
FIGURES = ("F_ref", "L_efpd", "cost", "pbpr", "sdm")
GENERATIONS = (10, 25, 50, 75)
T_MAX = 2.1


def seeds(preset, more=False):
    """The tool's seeds of a preset: the first ones (as many as stored), or the 10 more of the rerun."""
    n = 5 if preset == "afga" else 10
    return list(range(n, n + 10)) if more else list(range(n))


def run_preset(preset, ss, od):
    """Run seeds ss of a preset at its defaults into folder od; return the folder (str)."""
    gatool.run(gatool.config(preset=preset, seeds=ss, run={"workers": WORKERS, "out": str(od)}))
    return str(od)


def s91(preset, tmp):
    """S§9.1 for one preset (module docstring).

    Args:
        preset: the preset name.  tmp: a pathlib folder for the runs.

    Returns:
        dict: ``part1`` {figure: (t of the first seeds, t after the rerun or None, passed)}, ``part2``
        {generation: (difference / SE, passed)}, ``rerun`` (True if the 10 more seeds ran), ``n_extrapolated``
        (reported designs with ``efpd_extrapolated`` true, first seeds; plus the more seeds if they ran),
        ``models`` (the tool's identifiers) and ``passed``.

    Raises:
        gatool.compare.CompareError if a stored or tool folder cannot be read.
    """
    st = load(",".join(os.path.join(RESULTS, d) for d in STORED[preset]))
    tl = load(run_preset(preset, seeds(preset), tmp / "first"))
    assert [x["seed"] for x in tl["rows"]] == seeds(preset) and len(st["rows"]) == len(tl["rows"])
    col = lambda c, k: np.array([x[k] for x in c["rows"]], float)     # noqa: E731
    part1, more = {}, None
    for k in FIGURES:
        t = welch(col(tl, k), col(st, k))
        t2 = None
        if abs(t) >= T_MAX:
            more = more or load(run_preset(preset, seeds(preset, more=True), tmp / "more"))
            t2 = welch(np.concatenate([col(tl, k), col(more, k)]), col(st, k))
        part1[k] = (t, t2, abs(t) < T_MAX or (t2 is not None and abs(t2) < T_MAX))
    Hs = np.array([st["hist"][s] for s in sorted(st["hist"])], float)
    Ht = np.array([tl["hist"][s] for s in sorted(tl["hist"])], float)
    part2 = {}
    for g in GENERATIONS:
        se = Hs[:, g].std(ddof=1) / np.sqrt(len(Hs))
        d = Ht[:, g].mean() - Hs[:, g].mean()
        part2[g] = (d / se, abs(d) <= 2 * se)
    n_ext = sum(bool(x["extrap"]) for x in tl["rows"] + (more["rows"] if more else []))
    return dict(part1=part1, part2=part2, rerun=more is not None, n_extrapolated=n_ext, models=tl["models"],
                passed=all(v[2] for v in part1.values()) and all(v[1] for v in part2.values()))


def line(preset, r):
    """One printed line of a preset's result (test 16 records it with ``-s``)."""
    p1 = ", ".join(f"{k} t {t:+.2f}" + (f" (rerun {t2:+.2f})" if t2 is not None else "")
                   for k, (t, t2, _) in r["part1"].items())
    p2 = ", ".join(f"g{g} {z:+.2f} SE" for g, (z, _) in r["part2"].items())
    return (f"test 16 {preset}: {'pass' if r['passed'] else 'FAIL'}; {p1}; {p2}; rerun seeds "
            f"{seeds(preset, True) if r['rerun'] else 'none'}; reported designs with efpd_extrapolated true: "
            f"{r['n_extrapolated']}; models {sorted(r['models'])}")


@pytest.mark.parametrize("preset", ["reference", "cpga", "afga", "ssga"])
def test_preset_match(preset, tmp_path):
    """reference, cpga, afga and ssga pass S§9.1 on the repo's toybwr (technical Section 8, step 4)."""
    r = s91(preset, tmp_path)
    print("\n" + line(preset, r))
    assert r["passed"], line(preset, r)


def test_specpga_match_and_verified_ids(tmp_path):
    """specpga on its own line [D16]: pass or fail by S§9.1 (a fail does not fail this test), and
    ``VERIFIED_240_IDS`` agrees with it: ``cp+spe`` is listed under the repo's 240 identifier exactly when it
    passed (technical Section 8, step 3 (b) and item 4)."""
    r = s91("specpga", tmp_path)
    print("\n" + line("specpga", r))
    vid = ToyBWR().version
    assert ("cp+spe" in VERIFIED_240_IDS.get(vid, ())) == r["passed"], (vid, line("specpga", r))
```

## 7. Results

### Cell R1: S§9.1 per preset

`python3 -I preset_match.py /home/user/GeneticAlgorithms $W/match $W/more $W/preset_match_first.json`:

```text

### reference: pass

tool seeds [0, 1, 2, 3, 4, 5, 6, 7, 8, 9] (['bwr-toy-2.2.0+data.ad4809074f80']); stored seeds [0, 1, 2, 3, 4, 5, 6, 7, 8, 9] (['bwr-toy-2.0.0+data.4b40e548443b']); more seeds None; reported designs with efpd_extrapolated true: 0 of 10 (seeds [])

| figure | tool mean | tool SD | stored mean | stored SD | Welch t | result |
|---|---|---|---|---|---|---|
| F_ref | 799.2361 | 0.2774 | 799.2361 | 0.2774 | +0.00 | pass |
| EFPD | 470.5227 | 35.1262 | 470.5227 | 35.1262 | +0.00 | pass |
| cost | 25.0300 | 1.4469 | 25.0300 | 1.4469 | +0.00 | pass |
| PBPR | 0.9976 | 0.0104 | 0.9976 | 0.0104 | +0.00 | pass |
| SDM | 0.0390 | 0.0071 | 0.0390 | 0.0071 | +0.00 | pass |

| generation | stored mean | stored SD | SE | tool mean | difference | difference / SE | result |
|---|---|---|---|---|---|---|---|
| 10 | 798.4035 | 0.4641 | 0.1468 | 798.4035 | +0.0000 | +0.00 | pass |
| 25 | 798.7935 | 0.1875 | 0.0593 | 798.7935 | +0.0000 | +0.00 | pass |
| 50 | 798.9704 | 0.2159 | 0.0683 | 798.9704 | +0.0000 | +0.00 | pass |
| 75 | 799.2361 | 0.2774 | 0.0877 | 799.2361 | +0.0000 | +0.00 | pass |

### cpga: pass

tool seeds [0, 1, 2, 3, 4, 5, 6, 7, 8, 9] (['bwr-toy-2.2.0+data.ad4809074f80']); stored seeds [0, 1, 2, 3, 4, 5, 6, 7, 8, 9] (['bwr-toy-2.0.0+data.4b40e548443b']); more seeds None; reported designs with efpd_extrapolated true: 0 of 10 (seeds [])

| figure | tool mean | tool SD | stored mean | stored SD | Welch t | result |
|---|---|---|---|---|---|---|
| F_ref | 799.2342 | 0.3103 | 799.2342 | 0.3103 | +0.00 | pass |
| EFPD | 486.4485 | 33.3051 | 486.4485 | 33.3051 | +0.00 | pass |
| cost | 24.9400 | 0.6769 | 24.9400 | 0.6769 | +0.00 | pass |
| PBPR | 1.0052 | 0.0177 | 1.0052 | 0.0177 | +0.00 | pass |
| SDM | 0.0454 | 0.0057 | 0.0454 | 0.0057 | +0.00 | pass |

| generation | stored mean | stored SD | SE | tool mean | difference | difference / SE | result |
|---|---|---|---|---|---|---|---|
| 10 | 798.7692 | 0.4441 | 0.1404 | 798.7692 | +0.0000 | +0.00 | pass |
| 25 | 798.9458 | 0.4519 | 0.1429 | 798.9458 | +0.0000 | +0.00 | pass |
| 50 | 799.1370 | 0.3245 | 0.1026 | 799.1370 | +0.0000 | +0.00 | pass |
| 75 | 799.2342 | 0.3103 | 0.0981 | 799.2342 | +0.0000 | +0.00 | pass |

### afga: pass

tool seeds [0, 1, 2, 3, 4] (['bwr-toy-2.2.0+data.ad4809074f80']); stored seeds [0, 1, 2, 3, 4] (['bwr-toy-2.0.0+data.4b40e548443b']); more seeds None; reported designs with efpd_extrapolated true: 0 of 5 (seeds [])

| figure | tool mean | tool SD | stored mean | stored SD | Welch t | result |
|---|---|---|---|---|---|---|
| F_ref | 799.0485 | 0.4264 | 799.0485 | 0.4264 | +0.00 | pass |
| EFPD | 447.8711 | 38.9465 | 447.8711 | 38.9465 | +0.00 | pass |
| cost | 24.6200 | 0.7887 | 24.6200 | 0.7887 | +0.00 | pass |
| PBPR | 0.9926 | 0.0057 | 0.9926 | 0.0057 | +0.00 | pass |
| SDM | 0.0448 | 0.0080 | 0.0448 | 0.0080 | +0.00 | pass |

| generation | stored mean | stored SD | SE | tool mean | difference | difference / SE | result |
|---|---|---|---|---|---|---|---|
| 10 | 798.5453 | 0.4336 | 0.1939 | 798.5453 | +0.0000 | +0.00 | pass |
| 25 | 798.8055 | 0.2371 | 0.1060 | 798.8055 | +0.0000 | +0.00 | pass |
| 50 | 798.9360 | 0.2043 | 0.0914 | 798.9360 | +0.0000 | +0.00 | pass |
| 75 | 799.0485 | 0.4264 | 0.1907 | 799.0485 | +0.0000 | +0.00 | pass |

### ssga: pass

tool seeds [0, 1, 2, 3, 4, 5, 6, 7, 8, 9] (['bwr-toy-2.2.0+data.ad4809074f80']); stored seeds [0, 1, 2, 3, 4, 5, 6, 7, 8, 9] (['bwr-toy-2.0.0+data.4b40e548443b']); more seeds None; reported designs with efpd_extrapolated true: 0 of 10 (seeds [])

| figure | tool mean | tool SD | stored mean | stored SD | Welch t | result |
|---|---|---|---|---|---|---|
| F_ref | 799.6510 | 0.2670 | 799.6510 | 0.2670 | +0.00 | pass |
| EFPD | 521.6614 | 4.8048 | 521.6614 | 4.8048 | +0.00 | pass |
| cost | 25.7900 | 1.2414 | 25.7900 | 1.2414 | +0.00 | pass |
| PBPR | 1.0070 | 0.0132 | 1.0070 | 0.0132 | +0.00 | pass |
| SDM | 0.0340 | 0.0033 | 0.0340 | 0.0033 | +0.00 | pass |

| generation | stored mean | stored SD | SE | tool mean | difference | difference / SE | result |
|---|---|---|---|---|---|---|---|
| 10 | 798.8834 | 0.5740 | 0.1815 | 798.8834 | +0.0000 | +0.00 | pass |
| 25 | 799.3048 | 0.4282 | 0.1354 | 799.3048 | +0.0000 | +0.00 | pass |
| 50 | 799.6897 | 0.2143 | 0.0678 | 799.6897 | +0.0000 | +0.00 | pass |
| 75 | 799.7964 | 0.0561 | 0.0177 | 799.7964 | +0.0000 | +0.00 | pass |

### specpga: pass

tool seeds [0, 1, 2, 3, 4, 5, 6, 7, 8, 9] (['bwr-toy-2.2.0+data.ad4809074f80']); stored seeds [0, 1, 2, 3, 4, 5, 6, 7, 8, 9] (['bwr-toy-2.0.0+data.4b40e548443b']); more seeds None; reported designs with efpd_extrapolated true: 9 of 10 (seeds [0, 1, 2, 3, 5, 6, 7, 8, 9])

| figure | tool mean | tool SD | stored mean | stored SD | Welch t | result |
|---|---|---|---|---|---|---|
| F_ref | 799.7874 | 0.7234 | 800.0533 | 0.5872 | -0.90 | pass |
| EFPD | 795.2625 | 78.8197 | 765.7899 | 90.2324 | +0.78 | pass |
| cost | 28.4100 | 0.9243 | 28.0200 | 1.1213 | +0.85 | pass |
| PBPR | 1.0539 | 0.0446 | 1.0405 | 0.0435 | +0.68 | pass |
| SDM | 0.0130 | 0.0040 | 0.0145 | 0.0065 | -0.63 | pass |

| generation | stored mean | stored SD | SE | tool mean | difference | difference / SE | result |
|---|---|---|---|---|---|---|---|
| 10 | 798.5013 | 1.1796 | 0.3730 | 798.5380 | +0.0367 | +0.10 | pass |
| 25 | 799.0545 | 0.9424 | 0.2980 | 798.9869 | -0.0676 | -0.23 | pass |
| 50 | 799.7022 | 0.7275 | 0.2301 | 799.6175 | -0.0847 | -0.37 | pass |
| 75 | 800.0533 | 0.5872 | 0.1857 | 799.7874 | -0.2658 | -1.43 | pass |

verdicts: {'reference': 'pass', 'cpga': 'pass', 'afga': 'pass', 'ssga': 'pass', 'specpga': 'pass'}
```

| Preset | Seeds (tool / stored) | Part 1: \|t\| largest | Rerun | Part 2: largest \|difference\| / SE | Reported designs with `efpd_extrapolated` true | Verdict |
|---|---|---|---|---|---|---|
| `reference` | 10 / 10 | 0.00 | none | 0.00 | 0 of 10 | **pass** |
| `cpga` | 10 / 10 | 0.00 | none | 0.00 | 0 of 10 | **pass** |
| `afga` | 5 / 5 | 0.00 | none | 0.00 | 0 of 5 | **pass** |
| `ssga` | 10 / 10 | 0.00 | none | 0.00 | 0 of 10 | **pass** |
| `specpga` | 10 / 10 | 0.90 | none | 1.43 | 9 of 10 | **pass** |

Wall time of the runs (4 workers): `reference` 339 s, `cpga` 495 s, `afga` 211 s, `ssga` 303 s, `specpga` 506 s.

### Cell R2: per seed

`python3 -I seed_table.py /home/user/GeneticAlgorithms $W/match`:


reference

| seed | tool F_ref | stored F_ref | tool EFPD | stored EFPD | tool cost | stored cost | tool PBPR | stored PBPR | tool SDM | stored SDM | 5 figures equal | history best F_ref equal | efpd_extrapolated |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 798.8355 | 798.8355 | 429.2051 | 429.2051 | 24.0000 | 24.0000 | 0.9886 | 0.9886 | 0.0484 | 0.0484 | True | True | False |
| 1 | 799.1749 | 799.1749 | 454.7688 | 454.7688 | 24.2000 | 24.2000 | 0.9876 | 0.9876 | 0.0305 | 0.0305 | True | True | False |
| 2 | 798.9443 | 798.9443 | 431.7233 | 431.7233 | 24.0000 | 24.0000 | 0.9894 | 0.9894 | 0.0451 | 0.0451 | True | True | False |
| 3 | 799.4438 | 799.4438 | 501.5695 | 501.5695 | 28.4000 | 28.4000 | 1.0081 | 1.0081 | 0.0371 | 0.0371 | True | True | False |
| 4 | 799.4531 | 799.4531 | 517.9682 | 517.9682 | 26.6000 | 26.6000 | 1.0097 | 1.0097 | 0.0325 | 0.0325 | True | True | False |
| 5 | 798.9750 | 798.9750 | 433.3393 | 433.3393 | 24.0000 | 24.0000 | 0.9827 | 0.9827 | 0.0519 | 0.0519 | True | True | False |
| 6 | 799.0787 | 799.0787 | 459.9582 | 459.9582 | 24.2000 | 24.2000 | 1.0083 | 1.0083 | 0.0385 | 0.0385 | True | True | False |
| 7 | 799.4308 | 799.4308 | 506.8427 | 506.8427 | 24.8000 | 24.8000 | 1.0085 | 1.0085 | 0.0344 | 0.0344 | True | True | False |
| 8 | 799.6984 | 799.6984 | 509.4278 | 509.4278 | 25.5000 | 25.5000 | 0.9946 | 0.9946 | 0.0342 | 0.0342 | True | True | False |
| 9 | 799.3268 | 799.3268 | 460.4245 | 460.4245 | 24.6000 | 24.6000 | 0.9990 | 0.9990 | 0.0370 | 0.0370 | True | True | False |

reference: 10 of 10 seeds with all five figures equal; 10 with the history's best F_ref equal

cpga

| seed | tool F_ref | stored F_ref | tool EFPD | stored EFPD | tool cost | stored cost | tool PBPR | stored PBPR | tool SDM | stored SDM | 5 figures equal | history best F_ref equal | efpd_extrapolated |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 799.1637 | 799.1637 | 511.3763 | 511.3763 | 25.3000 | 25.3000 | 1.0271 | 1.0271 | 0.0411 | 0.0411 | True | True | False |
| 1 | 799.7506 | 799.7506 | 517.1310 | 517.1310 | 26.2000 | 26.2000 | 0.9973 | 0.9973 | 0.0416 | 0.0416 | True | True | False |
| 2 | 799.3609 | 799.3609 | 498.9309 | 498.9309 | 25.6000 | 25.6000 | 1.0055 | 1.0055 | 0.0409 | 0.0409 | True | True | False |
| 3 | 798.9760 | 798.9760 | 443.5247 | 443.5247 | 24.2000 | 24.2000 | 1.0031 | 1.0031 | 0.0464 | 0.0464 | True | True | False |
| 4 | 799.0830 | 799.0830 | 465.6830 | 465.6830 | 24.2000 | 24.2000 | 1.0097 | 1.0097 | 0.0528 | 0.0528 | True | True | False |
| 5 | 798.9359 | 798.9359 | 517.5369 | 517.5369 | 24.8000 | 24.8000 | 1.0252 | 1.0252 | 0.0402 | 0.0402 | True | True | False |
| 6 | 799.4020 | 799.4020 | 469.3430 | 469.3430 | 24.4000 | 24.4000 | 0.9674 | 0.9674 | 0.0530 | 0.0530 | True | True | False |
| 7 | 798.7542 | 798.7542 | 425.9522 | 425.9522 | 24.3000 | 24.3000 | 0.9985 | 0.9985 | 0.0540 | 0.0540 | True | True | False |
| 8 | 799.6026 | 799.6026 | 497.8781 | 497.8781 | 25.1000 | 25.1000 | 0.9956 | 0.9956 | 0.0426 | 0.0426 | True | True | False |
| 9 | 799.3130 | 799.3130 | 517.1285 | 517.1285 | 25.3000 | 25.3000 | 1.0224 | 1.0224 | 0.0412 | 0.0412 | True | True | False |

cpga: 10 of 10 seeds with all five figures equal; 10 with the history's best F_ref equal

afga

| seed | tool F_ref | stored F_ref | tool EFPD | stored EFPD | tool cost | stored cost | tool PBPR | stored PBPR | tool SDM | stored SDM | 5 figures equal | history best F_ref equal | efpd_extrapolated |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 798.8346 | 798.8346 | 431.2136 | 431.2136 | 23.8000 | 23.8000 | 0.9857 | 0.9857 | 0.0472 | 0.0472 | True | True | False |
| 1 | 799.7807 | 799.7807 | 516.2341 | 516.2341 | 24.8000 | 24.8000 | 0.9989 | 0.9989 | 0.0310 | 0.0310 | True | True | False |
| 2 | 798.8554 | 798.8554 | 428.8462 | 428.8462 | 24.7000 | 24.7000 | 0.9875 | 0.9875 | 0.0453 | 0.0453 | True | True | False |
| 3 | 799.0521 | 799.0521 | 442.0276 | 442.0276 | 24.0000 | 24.0000 | 0.9946 | 0.9946 | 0.0494 | 0.0494 | True | True | False |
| 4 | 798.7196 | 798.7196 | 421.0339 | 421.0339 | 25.8000 | 25.8000 | 0.9962 | 0.9962 | 0.0509 | 0.0509 | True | True | False |

afga: 5 of 5 seeds with all five figures equal; 5 with the history's best F_ref equal

ssga

| seed | tool F_ref | stored F_ref | tool EFPD | stored EFPD | tool cost | stored cost | tool PBPR | stored PBPR | tool SDM | stored SDM | 5 figures equal | history best F_ref equal | efpd_extrapolated |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 799.8009 | 799.8009 | 520.7690 | 520.7690 | 24.8000 | 24.8000 | 0.9981 | 0.9981 | 0.0336 | 0.0336 | True | True | False |
| 1 | 799.8450 | 799.8450 | 526.1466 | 526.1466 | 24.8000 | 24.8000 | 0.9988 | 0.9988 | 0.0349 | 0.0349 | True | True | False |
| 2 | 799.2130 | 799.2130 | 518.7022 | 518.7022 | 25.7000 | 25.7000 | 1.0283 | 1.0283 | 0.0410 | 0.0410 | True | True | False |
| 3 | 799.8655 | 799.8655 | 527.7249 | 527.7249 | 28.1000 | 28.1000 | 0.9959 | 0.9959 | 0.0330 | 0.0330 | True | True | False |
| 4 | 799.3821 | 799.3821 | 519.0835 | 519.0835 | 26.6000 | 26.6000 | 1.0196 | 1.0196 | 0.0348 | 0.0348 | True | True | False |
| 5 | 799.7224 | 799.7224 | 511.8344 | 511.8344 | 26.0000 | 26.0000 | 1.0000 | 1.0000 | 0.0310 | 0.0310 | True | True | False |
| 6 | 799.7586 | 799.7586 | 520.4811 | 520.4811 | 24.8000 | 24.8000 | 1.0028 | 1.0028 | 0.0350 | 0.0350 | True | True | False |
| 7 | 799.8146 | 799.8146 | 520.2371 | 520.2371 | 24.8000 | 24.8000 | 0.9999 | 0.9999 | 0.0365 | 0.0365 | True | True | False |
| 8 | 799.2306 | 799.2306 | 525.5432 | 525.5432 | 27.5000 | 27.5000 | 1.0290 | 1.0290 | 0.0305 | 0.0305 | True | True | False |
| 9 | 799.8772 | 799.8772 | 526.0919 | 526.0919 | 24.8000 | 24.8000 | 0.9977 | 0.9977 | 0.0298 | 0.0298 | True | True | False |

ssga: 10 of 10 seeds with all five figures equal; 10 with the history's best F_ref equal

specpga

| seed | tool F_ref | stored F_ref | tool EFPD | stored EFPD | tool cost | stored cost | tool PBPR | stored PBPR | tool SDM | stored SDM | 5 figures equal | history best F_ref equal | efpd_extrapolated |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 799.0298 | 800.1082 | 781.6548 | 824.7097 | 28.6000 | 28.6000 | 1.0602 | 1.0507 | 0.0100 | 0.0109 | False | False | True |
| 1 | 799.9470 | 799.9470 | 787.0012 | 787.0012 | 28.6000 | 28.6000 | 1.0532 | 1.0532 | 0.0105 | 0.0105 | True | True | True |
| 2 | 799.5103 | 800.4409 | 785.4288 | 595.3264 | 28.6000 | 25.8000 | 1.0771 | 0.9796 | 0.0144 | 0.0294 | False | False | True |
| 3 | 799.0541 | 799.0541 | 824.0604 | 824.0604 | 28.6000 | 28.6000 | 1.1029 | 1.1029 | 0.0121 | 0.0121 | True | True | True |
| 4 | 800.5359 | 800.5359 | 613.5350 | 613.5350 | 26.0000 | 26.0000 | 0.9898 | 0.9898 | 0.0229 | 0.0229 | True | True | False |
| 5 | 799.2699 | 799.2699 | 787.2809 | 787.2809 | 28.4000 | 28.4000 | 1.0893 | 1.0893 | 0.0102 | 0.0102 | True | True | True |
| 6 | 800.1579 | 800.0420 | 856.4192 | 875.9374 | 28.6000 | 28.6000 | 1.0508 | 1.0577 | 0.0104 | 0.0106 | False | False | True |
| 7 | 799.8847 | 799.8847 | 776.8297 | 776.8297 | 28.6000 | 28.6000 | 1.0575 | 1.0575 | 0.0151 | 0.0151 | True | True | True |
| 8 | 801.2688 | 801.0786 | 926.4727 | 794.9041 | 29.7000 | 28.6000 | 0.9647 | 0.9806 | 0.0139 | 0.0123 | False | False | True |
| 9 | 799.2156 | 800.1712 | 813.9422 | 778.3141 | 28.4000 | 28.4000 | 1.0940 | 1.0441 | 0.0100 | 0.0107 | False | False | True |

specpga: 5 of 10 seeds with all five figures equal; 5 with the history's best F_ref equal

`reference`, `cpga`, `afga` and `ssga` give the stored reported design in every seed (all five figures and the whole best-F_ref history equal). `specpga` gives the stored figures in seeds 1, 3, 4, 5 and 7 and other designs in seeds 0, 2, 6, 8 and 9, as M3.4b found on the 2.2.0 build (Cell R3 there); 9 of its 10 reported designs have their last scored cycle extrapolated past the window (all but seed 4); seed 8's (926.47 EFPD) is past the old cap.

### Cell R3: test 16 on the freeze commit

`GATOOL_SLOW=1 GATOOL_SLOW_WORKERS=4 python3 -m pytest -q -s -rs tests/gatool/test_preset_match.py` at 88d908d (`post_freeze.sh`, step `t16`):

```text
test 16 reference: pass; F_ref t +0.00, L_efpd t +0.00, cost t +0.00, pbpr t +0.00, sdm t +0.00; g10 +0.00 SE, g25 +0.00 SE, g50 +0.00 SE, g75 +0.00 SE; rerun seeds none; reported designs with efpd_extrapolated true: 0; models ['bwr-toy-2.2.0+data.ad4809074f80']
test 16 cpga: pass; F_ref t +0.00, L_efpd t +0.00, cost t +0.00, pbpr t +0.00, sdm t +0.00; g10 +0.00 SE, g25 +0.00 SE, g50 +0.00 SE, g75 +0.00 SE; rerun seeds none; reported designs with efpd_extrapolated true: 0; models ['bwr-toy-2.2.0+data.ad4809074f80']
test 16 afga: pass; F_ref t +0.00, L_efpd t +0.00, cost t +0.00, pbpr t +0.00, sdm t +0.00; g10 +0.00 SE, g25 +0.00 SE, g50 +0.00 SE, g75 +0.00 SE; rerun seeds none; reported designs with efpd_extrapolated true: 0; models ['bwr-toy-2.2.0+data.ad4809074f80']
test 16 ssga: pass; F_ref t +0.00, L_efpd t +0.00, cost t +0.00, pbpr t +0.00, sdm t +0.00; g10 +0.00 SE, g25 +0.00 SE, g50 +0.00 SE, g75 +0.00 SE; rerun seeds none; reported designs with efpd_extrapolated true: 0; models ['bwr-toy-2.2.0+data.ad4809074f80']
test 16 specpga: pass; F_ref t -0.90, L_efpd t +0.78, cost t +0.85, pbpr t +0.68, sdm t -0.63; g10 +0.10 SE, g25 -0.23 SE, g50 -0.37 SE, g75 -1.43 SE; rerun seeds none; reported designs with efpd_extrapolated true: 9; models ['bwr-toy-2.2.0+data.ad4809074f80']
5 passed in 1866.44s (0:31:06)
```

pytest exit code 0. **Test 16 passes**: the four presets pass, `specpga` passes, and `VERIFIED_240_IDS` lists `cp+spe` under the frozen identifier, as its line requires; the t values and generation offsets equal Cell R1's.

## 8. Conclusions

1. **`reference`, `cpga`, `afga` and `ssga` pass S§9.1** on the frozen toybwr: every Welch t is 0.00 and every generation mean equals the stored one, because each seed's run equals the stored run (Cell R2). No rerun.
2. **`specpga` passes S§9.1** on the frozen toybwr (decision #16): all five \|t\| < 2.1 (largest 0.90) and all four generations within two standard errors (largest 1.43 SE, generation 75), with no rerun. 9 of its 10 reported designs have `efpd_extrapolated` true. The figures equal M3.4b's on the 2.2.0 build (Cells R4, R4b there).
3. **For the product:** by technical Section 8 item 4, the frozen 240 identifier `bwr-toy-2.2.0+data.ad4809074f80` gets `ref`, `cp`, `af`, `ss` and, on this pass, `cp+spe` in `VERIFIED_240_IDS` (freeze commit 88d908d). `specpga` on the frozen version then warns no W1 and is verified (test 1, M4.4 part). F-0097 (how AC-3 is recorded if `specpga` fails) does not arise.

## 9. How to reproduce

Environment: Linux, Python 3.13.18, numpy 2.5.3, pytest 9.1.1; 4 worker processes; about 31 minutes for the runs (Cell R1's wall times), seconds for the scripts.

1. Repo at the freeze commit 88d908d, clean `git status -- gatool ssga toybwr`; `W=/home/user/gatool-proto/m4.4-work`.
2. `<scripts>/jobs.sh match` (resumable: rerun the same command after a stop).
3. `python3 -I <scripts>/preset_match.py /home/user/GeneticAlgorithms $W/match $W/more $W/preset_match_first.json` and `python3 -I <scripts>/seed_table.py /home/user/GeneticAlgorithms $W/match`.
4. If a figure fails part 1: `<scripts>/jobs.sh more <preset>`, then step 3 again.
5. Test 16 alone: `GATOOL_SLOW=1 GATOOL_SLOW_WORKERS=4 python3 -m pytest -q -s tests/gatool/test_preset_match.py` (about 30 minutes with 4 workers).

Expected: the outputs above; runs are deterministic for the same code and seed.
