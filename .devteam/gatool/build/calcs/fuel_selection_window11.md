---
id: CALC-M3.2b-WINDOW11
type: calc-notebook
author_role: engineer
milestone: M3.2b
version: 3
status: draft
owner: team
inputs: [PLAN-MS-001 v3, F-0018, F-0038, F-0044, F-0045, F-0061, REV-M3-prototypes v2, BN-M3.2, CALC-M3.2-FUEL-SELECTION v2, toybwr 2.1.0 at 119ea0c and its release notes, toybwr 2.1.0 at 2a4b439 (M3.2 outputs), toybwr 2.0.0]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer]
---
# Calculation notebook: the EFPD cap under a fuel selection on toybwr 119ea0c (11-step window) (M3.2b)

Format: Markdown with fenced code blocks (Jupyter is not installed; house standard B0.2 item 4). Each "Code" block is a cell. Run it from the worktree root `/home/user/gatool-proto/m3.2b` with `PYTHONPATH=.` and `PYTHONDONTWRITEBYTECODE=1`, so nothing is written into the read-only toybwr checkout. Each "Output" block is what the cell wrote in my final clean rerun (`proto/m32b_rerun_all.sh`, chunks A and B, Cell 11), committed at `a3bea73`. The exception is the timing part of Cell 2: since version 2 it comes from five standalone runs of the corrected `proto/m32b_window.py`, committed at `271a380` (F-0044).

## 1. Header

| Field | Value |
|---|---|
| id | CALC-M3.2b-WINDOW11 (`build/calcs/fuel_selection_window11.md`) |
| purpose | Repeat the M3.2 cap measurements (CALC-M3.2-FUEL-SELECTION, Cells 4 to 7) on toybwr 2.1.0 at commit 119ea0c, where a library selection gets an 11-step depletion window, and answer F-0018: is the cycle length still at the EFPD cap under the UC-004 selection? |
| supports | Milestone M3.2b (PLAN-MS-001 v3, dispatch D-0002); F-0018 (Resolution); F-0002 (cap); F-0038 item 1 (window per problem); UC-004; AC-5, AC-6; F-0001 option 2 (cross-version check repeated on 119ea0c) |
| toybwr | **2.1.0 at commit `119ea0ce2b52ed735d0668416a888fe7e8ec86c7`**, detached read-only worktree `/home/user/gatool-proto/toybwr-2.1.0-119ea0c`; its `git status` is clean after all runs. Comparison: 2.1.0 at `2a4b439` (the M3.2 outputs in `proto_out32/`, not rerun) and 2.0.0 (git tree `938d381`, kept at `proto/tb200/toybwr`) |
| code | Worktree `/home/user/gatool-proto/m3.2b`, local branch `proto/m3.2b` (not pushed). Product code (`gatool/`, `ssga/`) as M3.2 at `c2f3d14`, unchanged. Scripts and the `toybwr` link at `759549b`; the outputs of the final clean rerun at `a3bea73`; the interleaved timing of Cell 2 and its outputs at `271a380` |
| author | Engineer (dispatch D-0002); version 2: Engineer (dispatch D-0003); version 3: Engineer (dispatch D-0005) |
| version | 3 |
| change note | **Version 3 (2026-12-09, dispatch D-0005, F-0061; text only).** The single-run scatter of Cell 2 is restated in Sections 4, 7, 8 and 9 from all eleven quiet runs (my five and QA's six of F-0061): about 0.9 to 2.0 against the default problem, not 1.1 to 1.4. The cost figure stays the median over several runs (about 1.2 times). No code, output, cap, window or decision changed. **Version 2 (2026-12-09, dispatch D-0003, F-0044 and F-0045).** Cell 2 now times the four problems in 5 interleaved rounds, each round starting at the next problem, and takes each problem's median over the rounds; it gives the ratio against the default problem and against AB. I ran it five times on a quiet machine (`271a380`); the new Cell 2 output, the spread table after it, and Sections 4, 5, 7 and 8 state the cost from those runs: about 1.2 times per evaluation in toybwr, single runs 1.1 to 1.4 (version 1 said 1.24 to 1.29 from one run). Section 8 now says the EFPD range is for the 16 non-SPE designs (F-0045 item 2). The Cell 4 header comment names Cell 4 (F-0045 item 3). No other result changed. **Version 1:** first version. The outputs are from the final clean rerun of the driver at `759549b` (chunk A ran 00:10 to 00:22, chunk B 00:26 to 00:44 on 2026-12-09), committed at `a3bea73`. They equal the earlier run committed at `759549b` in every result; only wall times, the timing columns (Cell 2 and Cell 6) and the `git_commit` field of the run files differ. The per-check table of Cell 8 is new in this notebook (code in the notebook only; it reads the committed run files). |

## 2. Purpose

On toybwr 2.1.0 at 2a4b439, a library selection kept the default 7-step depletion window. Under the UC-004 example selection most loadings then sat at the EFPD cap, and the GA drove most reported designs there (F-0018). toybwr settled its F-0561 at 119ea0c: a library selection now gets an 11-step window. This notebook asks:

1. What are `m.n_steps` and the cap of the default problem, of `["A", "B"]`, of S1 and of S2 on the 240 core?
2. What share of the GA's generation-0 loadings is at the cap or beyond the window under S1 and S2?
3. Are the reported designs of the 12 full-length seed-0 runs on S1 and S2 at the cap or beyond the window, and what are their EFPD and F_ref?
4. Do the 12 short S1 combinations still pass every run-file check, including the new depletion-state count?
5. Are the five presets, seed 0, default problem, still bit-identical on 2.0.0 and 119ea0c?
6. How much longer does one evaluation take under S1 than on the default problem?
7. Does `gatool/` or an `ssga` module it calls assume a fixed step or state count?

Terms used below:
- **Default problem:** `ToyBWR(path)` with no selection: fresh types A and B.
- **Selection:** `ToyBWR(path, fresh_types=[...])`. `["A", "B"]` (called AB below) is a selection of the two default types.
- **Depletion step, `n_steps`, `dE`:** toybwr depletes each cycle in `n_steps` steps of `dE` = 2.5 GWd/t. The model keeps `n_steps + 1` depletion states (BOC and the end of each step).
- **Depletion window:** `n_steps * dE * efpd_per_gwdt` in EFPD (`efpd_per_gwdt` = 39.130435 EFPD per GWd/t on the 240 core).
- **EFPD cap:** the longest cycle toybwr reports: the window plus two more steps (toybwr's extrapolation limit), `(n_steps + 2) * dE * efpd_per_gwdt`. A design at the cap has EFPD as a cut-off, not a value (F-0002, F-0038).
- **At the cap:** |L_efpd − cap| ≤ 1e-6 EFPD. **Beyond the window:** L_efpd > window + 1e-6 EFPD (the cycle length is extrapolated).
- **Subsets:** S1 = the 20 Gd types of 4.5 to 4.9 wt% U-235 (`E45G2` to `E49G8`, UC-004's example); S2 = the 12 Gd types of 4.2 to 4.4 wt% (`E42G2` to `E44G8`). As in M3.2.
- **Reported design:** the design a run reports (for SS combinations the best by the appeal, else the fittest). **F_ref:** the reference figure of merit of a design (spec; the same scale as M3.2).
- **SPE combinations:** `cp+spe`, `cp+af+spe`, `cp+ss+spe`, `cp+af+ss+spe`. They keep the fresh design frozen at the first selected type until generation 25.
- **Bit-identical:** equal with `==` and the same JSON type for every number in the run file (no tolerance).

## 3. Inputs and sources

| Name | Value | Units | Source | Why chosen |
|---|---|---|---|---|
| toybwr 2.1.0 | commit `119ea0ce2b52ed735d0668416a888fe7e8ec86c7`, `MODEL_VERSION` 2.1.0 | — | `git worktree add --detach /home/user/gatool-proto/toybwr-2.1.0-119ea0c 119ea0c` | The commit that settles toybwr F-0561 (dispatch D-0002) |
| toybwr 2.1.0, M3.2 | commit `2a4b439` | — | M3.2 outputs `proto_out32/` (committed on `proto/m3.2` at `b90d6fa`) | The 7-step numbers of F-0018, for comparison; not rerun |
| toybwr 2.0.0 | git tree `938d381` | — | `proto/tb200/toybwr` | Cross-version reference (F-0001 option 2) |
| gatool and ssga | `proto/m3.2` at `c2f3d14`, unchanged | — | worktree `/home/user/gatool-proto/m3.2b` | M3.2b measures; it changes no product code |
| Core | 240 bundles, `toybwr/data/bwr_toy_data.json` of 119ea0c (data hash `2516412fdf24`) | — | toybwr | As M3.2 |
| `dE`, `efpd_per_gwdt` | 2.5, 39.130435 | GWd/t, EFPD per GWd/t | model attributes (Cell 2) | Read, not assumed |
| Expected `n_steps` | 7 (default, AB), 11 (S1, S2); caps 880.43 and 1271.74 EFPD | —, EFPD | toybwr 2.1.0 release notes at 119ea0c | Checked in Cell 2 |
| Subsets S1, S2 | as M3.2 | — | UC-004; M3.2 | Comparable with F-0018 |
| Short configuration | population 10, 3 generations, 2 cycles, SPE debut 2, seed 0 | — | spec Section 8.3 item 3; M3.2 | As M3.2 |
| Full configuration | tool defaults: population 75, 75 generations, 8 cycles, SPE debut 25, seed 0 | — | spec Tables 3 and 10; M3.2 | As M3.2 |
| Generation-0 sample | seeds 0 to 3, 75 loadings each, 8 cycles, ref genome and CP | — | `gatool.loop.run_seed`'s first draw; M3.2 | 300 loadings per genome and problem, as M3.2 |
| Random-key sample (Cell 3) | 200 loadings per problem, `numpy.random.default_rng(0)`, toybwr's `decode` | — | my choice | Loadings that toybwr itself puts at its cap, to test the computed cap |
| Timing loading (Cell 2) | the default reference pattern; fresh bundles A/B (default, AB), `E47G4` (S1), `E43G4` (S2) | — | my choice | The same burned bundles on all four problems; one mid-range type per subset |
| Cap tolerance | 1e-6 | EFPD | F-0002 resolution | As M3.2 |
| Presets | reference, cpga, afga, ssga, specpga, defaults, seed 0, no selection | — | spec Table 11 | As M3.2 Cell 7 |

## 4. Assumptions and limitations

- **One seed per combination, 240 core only.** The reported-design counts are out of 12 per subset; they are counts, not precise rates.
- **Method and seeds as M3.2.** I changed the M3.2 scripts only to take their output root from `M32_OUT`, to add the depletion-state check and a beyond-window column, and to print `n_steps` and the evaluation time (Cell 5). So every 119ea0c number is directly comparable with the 2a4b439 number of `fuel_selection_smoke.md`.
- **The 2a4b439 numbers are not rerun.** I read them from M3.2's committed outputs `proto_out32/`.
- **Regions, CP reference state and cost normalization come from the default model** (M3.2). On 119ea0c the default model keeps 7 steps, so the CP's cycle 1 (the reference pattern, depleted on the default model) has 8 states while cycles 2 onward under S1 or S2 have 12. The run file's `pbpr_states` has 12 states in every run under S1 and S2 (Cells 7 and 8), short (2 cycles) and full (8 cycles).
- **Timing is wall time on a shared 4-core machine.** Other processes slow single calls at random, so one median per problem is not enough (F-0044: in QA's rerun the default problem, then timed first, came out at 38 ms instead of about 24 ms, and every ratio fell below 1). Cell 2 therefore interleaves 5 rounds and takes medians over them. Over five runs on a quiet machine (1-minute load average below 1.0 at the start of each run), the toybwr ratio of S1 and S2 against the default problem was 1.11 to 1.39 (medians of the five runs 1.19 to 1.26). QA's six further quiet runs (F-0061) gave 0.93 to 2.00 (their medians 1.13 to 1.27): 5 rounds do not remove noise that lasts several rounds. So over all eleven quiet runs a single run gave about 0.9 to 2.0 against the default problem, and the figure I state is the median over several runs, not one run. Against AB, which is the same size of problem as default, it was 1.12 to 1.28 for batch 1 and 0.98 to 1.33 for batch 75 (Cell 2) in my five runs. AB against default was 0.89 to 1.20 in my five runs and 0.74 to 1.02 (batch 1) in QA's six. Batch 75 is noisier: it is a median of 5 calls per round, against 30 for batch 1. Under load (four runs while other agents' test suites ran; the 1-minute load average rose from near 0 to about 6 on the 4 cores) the same ratios were 1.04 to 1.86. So I give the cost as about 1.2 times, not as a precise figure.
- **The step-count search (Cell 4) is a text search with a manual review.** The functional test is that 48 runs under S1 and S2 (12 short and 12 full on each) pass with 12 states in their run files.
- **Broader selections and larger cores are not measured here,** apart from the random-key check of Cell 3.
- I did not open `research/benchmarks.md` or the literature review (not in my inputs). No benchmark applies to these measurements.

## 5. Method

1. **Checkouts (Cell 1).** A detached worktree of toybwr at 119ea0c, made read-only (`chmod -R a-w` on its package and docs). The m3.2b worktree is branch `proto/m3.2b` from `proto/m3.2` at `c2f3d14`; its `toybwr` link points at the 119ea0c package. 2.0.0 stays at `proto/tb200/toybwr` and runs through `proto/with_toybwr.py` (CALC-M3.2-FUEL-SELECTION Cell 1).
2. **Window and cap per problem (Cell 2).** For each problem I read `n_steps`, `dE` and `efpd_per_gwdt` from the model and compute
   - window = `n_steps * dE * efpd_per_gwdt`;
   - cap = `(n_steps + 2) * dE * efpd_per_gwdt`.

   I evaluate one loading and check that `keff`, `E_states` and `rpf_states` have `n_steps + 1` states. Then I time `evaluate_loading` on one loading (median of 30 calls) and on a batch of 75 copies (median of 5), each after one warm-up call. I do this in 5 interleaved rounds over the four problems; each round starts at the next problem, so no problem is always timed first. A problem's time is the median of its 5 round times. I divide by the default problem's time and by AB's time. I ran the script five times and report the spread of the ratios over the runs.
3. **The computed cap against toybwr's own (Cell 3).** 200 random-key loadings per problem (toybwr's `decode` of uniform keys) through `evaluate_patterns`. Where some loading reaches the cap, the largest `L_efpd` must equal the computed cap within 1e-6 EFPD.
4. **Fixed step count (Cell 4).** A text search of `gatool/` and the ssga modules it calls for the window's names, for the literals 7, 8, 9, 11 and 12, and for the cap and window values; I review every hit.
5. **Generation 0 (Cell 6).** As M3.2 Cell 4: the GA's own generation 0 for seeds 0 to 3, ref genome and CP, on the default problem, S1 and S2; the share with last-cycle EFPD at the cap and beyond the window. I also time the evaluation of the 300 loadings.
6. **The 12 combinations (Cells 7 and 8).** As M3.2 Cell 5: each valid combination, seed 0, short and full, on S1 and S2, through the CLI; each run file checked. Cell 8 shows every check of the 12 short S1 runs separately.
7. **Reported designs (Cell 9).** The share at the cap and beyond the window over all runs, and a side-by-side table of the full-length reported designs on 2a4b439 and 119ea0c.
8. **Cross-version (Cell 10).** As M3.2 Cell 7: each preset, seed 0, default problem, the same gatool code on 2.0.0 and on 119ea0c; run file and summary compared field by field.
9. **Evaluation time.** Cell 2 (toybwr alone) and Cell 6 (gatool's generation-0 evaluation, 8 cycles).

## 6. Code cells

### Cell 1: checkouts and the toybwr commit

The commands I ran once to make the checkout and the worktree:

```bash
git -C /home/user/GeneticAlgorithms worktree add --detach /home/user/gatool-proto/toybwr-2.1.0-119ea0c 119ea0c
chmod -R a-w /home/user/gatool-proto/toybwr-2.1.0-119ea0c/toybwr /home/user/gatool-proto/toybwr-2.1.0-119ea0c/docs
git -C /home/user/GeneticAlgorithms worktree add -b proto/m3.2b /home/user/gatool-proto/m3.2b proto/m3.2   # at c2f3d14
cd /home/user/gatool-proto/m3.2b
ln -sfn /home/user/gatool-proto/toybwr-2.1.0-119ea0c/toybwr toybwr    # the worktree imports 119ea0c
```

Step 0 of the driver records which toybwr each side imports, and the last step of chunk B checks the checkout is still clean.

Code:

```bash
git -C "$(readlink -f toybwr)/.." rev-parse HEAD
git -C "$(readlink -f toybwr)/.." status --porcelain
python3 -c "import toybwr; print('worktree toybwr', toybwr.__version__, toybwr.__file__)"
python3 proto/with_toybwr.py proto/tb200 toybwr --version
# end of chunk B:
git -C "$(readlink -f toybwr)/.." status --porcelain
```

Output (`proto_out32b/toybwr_210_commit.txt`; the empty `status` prints nothing; `proto_out32b/toybwr_status_after.txt` is empty):

```text
119ea0ce2b52ed735d0668416a888fe7e8ec86c7
worktree toybwr 2.1.0 /home/user/gatool-proto/m3.2b/toybwr/__init__.py
bwr-toy-2.0.0+data.4b40e548443b
```

### Cell 2: window, cap and evaluation time per problem

`proto/m32b_window.py` builds the four problems, prints the window table with its checks against the release notes, and times one evaluation.

Code:

```python
"""Depletion window, EFPD cap and evaluation time per problem on toybwr 2.1.0 at 119ea0c (M3.2b prototype).

Purpose: show, from the model's own attributes, the window each of four problems on the 240 core
depletes and the EFPD cap that follows from it (F-0002 resolution, F-0018, F-0038 item 1), and how
much longer one evaluation of a loading takes under a library selection.
Problems: default (ToyBWR(path)), AB (fresh_types=["A", "B"]), S1 (the 20 Gd types of 4.5 to 4.9 wt%
U-235), S2 (the 12 Gd types of 4.2 to 4.4 wt%).
For each problem: identifier, number of fresh types and candidates, n_steps, dE, EFPD per GWd/t,
window = n_steps * dE * efpd_per_gwdt, cap = (n_steps + 2) * dE * efpd_per_gwdt, n_lim (states up to
the target), and the number of depletion states of one evaluated loading (must be n_steps + 1).
Expected (toybwr 2.1.0 release notes, 119ea0c): n_steps 7 (default, AB) and 11 (S1, S2); cap 880.43 and
1271.74 EFPD.
Timing loading: the default problem's reference pattern given per position (types, BOC exposures,
fresh flags), with every fresh bundle of type A or B on default and AB, E47G4 on S1 and E43G4 on S2
(one mid-range type of each subset); the burned bundles are the same on all four.  Each problem
evaluates it with ``evaluate_loading``: batch of 1 (median of 30 calls) and batch of 75 (median of 5
calls), after one warm-up call; one process.  The four problems are timed in ROUNDS interleaved rounds,
each round starting at the next problem (so no problem is always timed first, F-0044); a problem's
time is the median of its round times.  Ratios are given against the default problem and against AB
(the same size of problem as default: 7 steps, 2 fresh types).
Run from the worktree root:  PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 proto/m32b_window.py
Prints the tables; exit code 0 if every check holds, else 1.  Raises what ToyBWR raises.
Assumption: the worktree's toybwr is the read-only 119ea0c checkout.
"""
import statistics
import sys
import time

import numpy as np

from toybwr import ToyBWR
from toybwr.model import core_data_path

S1 = [f"E4{e}G{g}" for e in range(5, 10) for g in (2, 4, 6, 8)]
S2 = [f"E4{e}G{g}" for e in range(2, 5) for g in (2, 4, 6, 8)]
PROBLEMS = {"default": (None, None, 7, 880.43), "AB": (["A", "B"], None, 7, 880.43),
            "S1": (S1, "E47G4", 11, 1271.74), "S2": (S2, "E43G4", 11, 1271.74)}
ROUNDS = 5
FAILS = []


def ok(cond, text):
    """Print a check line and remember a failure."""
    print(("PASS " if cond else "FAIL ") + text)
    if not cond:
        FAILS.append(text)


def timing_loading(m, m0, fresh_type):
    """The default reference pattern as (t, E0, fresh) arrays (1, n_pos) for model m.  Fresh bundles keep
    their type (A or B) if fresh_type is None, else become fresh_type; burned bundles keep their type name."""
    pat = m0.reference_pattern
    names = [m0.types[i] for i in m0.cand_type[pat]]
    fresh = m0.cand_fresh[pat].copy()
    t = np.array([m.types.index(fresh_type if (f and fresh_type) else n) for n, f in zip(names, fresh)])
    return t[None], m0.cand_E0[pat].astype(float)[None], fresh[None]


def median_time(f, n):
    """Median wall time in seconds of n calls of f(), after one warm-up call."""
    f()
    ts = []
    for _ in range(n):
        t0 = time.perf_counter()
        f()
        ts.append(time.perf_counter() - t0)
    return statistics.median(ts)


def main():
    """Print the window table, the per-round timing lines and the timing table.  Returns the exit code."""
    path = core_data_path(240)
    m0 = ToyBWR(path)
    print(f"240 core, data file {path}")
    print(f"{'problem':8s} {'identifier':52s} {'fresh':>5s} {'n_cand':>6s} {'n_steps':>7s} {'dE':>4s} "
          f"{'EFPD/(GWd/t)':>12s} {'window EFPD':>11s} {'cap EFPD':>11s} {'n_lim':>5s} {'states':>6s}")
    calls = {}
    for name, (sel, ftype, n_exp, cap_exp) in PROBLEMS.items():
        m = m0 if sel is None else ToyBWR(path, fresh_types=sel)
        win = m.n_steps * m.dE * m.efpd_per_gwdt
        cap = (m.n_steps + 2) * m.dE * m.efpd_per_gwdt
        t, E0, fresh = timing_loading(m, m0, ftype)
        r = m.evaluate_loading(t, E0, fresh=fresh)
        states = r["keff"].shape[1]
        print(f"{name:8s} {m.version:52s} {len(m.fresh_types):5d} {m.n_cand:6d} {m.n_steps:7d} {m.dE:4.1f} "
              f"{m.efpd_per_gwdt:12.6f} {win:11.4f} {cap:11.4f} {r['n_lim']:5d} {states:6d}")
        ok(m.n_steps == n_exp, f"{name}: n_steps {m.n_steps} == {n_exp} (release notes)")
        ok(round(cap, 2) == cap_exp, f"{name}: cap {cap:.4f} EFPD rounds to {cap_exp} (release notes)")
        ok(states == m.n_steps + 1 and r["E_states"].shape[1] == m.n_steps + 1 and r["rpf_states"].shape[1] == m.n_steps + 1,
           f"{name}: keff, E_states and rpf_states have n_steps + 1 = {m.n_steps + 1} states")
        print(f"         timing loading: L_efpd {r['L_efpd'][0]:.4f} EFPD, n_fresh {int(r['n_fresh'][0])}, fresh type "
              f"{ftype or 'A/B as in the reference pattern'}")
        t75, E75, f75 = (np.repeat(x, 75, axis=0) for x in (t, E0, fresh))
        # default arguments bind this problem's model and arrays (the loop rebinds the names)
        calls[name] = (lambda m=m, t=t, E0=E0, fresh=fresh: m.evaluate_loading(t, E0, fresh=fresh),
                       lambda m=m, t=t75, E0=E75, fresh=f75: m.evaluate_loading(t, E0, fresh=fresh))
    names = list(calls)
    rounds = {name: [] for name in names}
    print("\nEvaluation time per round (ms; batch 1 median of 30, batch 75 median of 5)")
    for k in range(ROUNDS):
        order = names[k % len(names):] + names[:k % len(names)]
        for name in order:
            rounds[name].append((median_time(calls[name][0], 30), median_time(calls[name][1], 5)))
        print(f"round {k + 1}, order {' '.join(order):20s} " + "  ".join(
            f"{n} {1e3 * rounds[n][k][0]:.2f}/{1e3 * rounds[n][k][1]:.1f}" for n in names))
    times = {n: tuple(statistics.median(x[i] for x in rounds[n]) for i in (0, 1)) for n in names}
    print(f"\nEvaluation time of the timing loading (evaluate_loading, one cycle, one process; "
          f"median over {ROUNDS} interleaved rounds)")
    print(f"{'problem':8s} {'batch 1 (ms)':>12s} {'/default':>8s} {'/AB':>6s} "
          f"{'batch 75 (ms)':>13s} {'/default':>8s} {'/AB':>6s}")
    (d1, d75), (a1, a75) = times["default"], times["AB"]
    for name, (x1, x75) in times.items():
        print(f"{name:8s} {1e3 * x1:12.2f} {x1 / d1:8.2f} {x1 / a1:6.2f} "
              f"{1e3 * x75:13.1f} {x75 / d75:8.2f} {x75 / a75:6.2f}")
    print(f"\n{len(FAILS)} failed checks")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
```

Output (`proto_out32b/window.txt`, run 5 of the five F-0044 runs at `271a380`; runs 1 to 5 are `proto_out32b/window_f0044_run1.txt` to `run5.txt`). The window part (everything before the timing lines) is identical in all five runs and in the `a3bea73` driver run:

```text
240 core, data file /home/user/gatool-proto/m3.2b/toybwr/data/bwr_toy_data.json
problem  identifier                                           fresh n_cand n_steps   dE EFPD/(GWd/t) window EFPD    cap EFPD n_lim states
default  bwr-toy-2.1.0+data.2516412fdf24                          2     78       7  2.5    39.130435    684.7826    880.4348     8      8
PASS default: n_steps 7 == 7 (release notes)
PASS default: cap 880.4348 EFPD rounds to 880.43 (release notes)
PASS default: keff, E_states and rpf_states have n_steps + 1 = 8 states
         timing loading: L_efpd 717.4203 EFPD, n_fresh 24, fresh type A/B as in the reference pattern
AB       bwr-toy-2.1.0+data.2516412fdf24.types.b17c8419f544       2    108       7  2.5    39.130435    684.7826    880.4348     8      8
PASS AB: n_steps 7 == 7 (release notes)
PASS AB: cap 880.4348 EFPD rounds to 880.43 (release notes)
PASS AB: keff, E_states and rpf_states have n_steps + 1 = 8 states
         timing loading: L_efpd 717.4203 EFPD, n_fresh 24, fresh type A/B as in the reference pattern
S1       bwr-toy-2.1.0+data.2516412fdf24.types.6a352d9af89a      20    648      11  2.5    39.130435   1076.0870   1271.7391     8     12
PASS S1: n_steps 11 == 11 (release notes)
PASS S1: cap 1271.7391 EFPD rounds to 1271.74 (release notes)
PASS S1: keff, E_states and rpf_states have n_steps + 1 = 12 states
         timing loading: L_efpd 850.5438 EFPD, n_fresh 24, fresh type E47G4
S2       bwr-toy-2.1.0+data.2516412fdf24.types.30063da4c44e      12    408      11  2.5    39.130435   1076.0870   1271.7391     8     12
PASS S2: n_steps 11 == 11 (release notes)
PASS S2: cap 1271.7391 EFPD rounds to 1271.74 (release notes)
PASS S2: keff, E_states and rpf_states have n_steps + 1 = 12 states
         timing loading: L_efpd 792.5242 EFPD, n_fresh 24, fresh type E43G4

Evaluation time per round (ms; batch 1 median of 30, batch 75 median of 5)
round 1, order default AB S1 S2     default 27.65/166.6  AB 23.95/118.9  S1 29.30/147.5  S2 33.66/153.1
round 2, order AB S1 S2 default     default 23.70/121.4  AB 26.86/118.7  S1 32.68/145.7  S2 32.95/153.4
round 3, order S1 S2 default AB     default 23.58/124.2  AB 34.72/148.8  S1 28.89/151.5  S2 30.20/151.8
round 4, order S2 default AB S1     default 35.67/135.8  AB 35.05/135.9  S1 30.05/147.6  S2 30.70/153.9
round 5, order default AB S1 S2     default 23.33/118.7  AB 23.58/136.4  S1 36.79/191.4  S2 53.00/267.3

Evaluation time of the timing loading (evaluate_loading, one cycle, one process; median over 5 interleaved rounds)
problem  batch 1 (ms) /default    /AB batch 75 (ms) /default    /AB
default         23.70     1.00   0.88         124.2     1.00   0.91
AB              26.86     1.13   1.00         135.9     1.09   1.00
S1              30.05     1.27   1.12         147.6     1.19   1.09
S2              32.95     1.39   1.23         153.4     1.24   1.13

0 failed checks
```

The next code reads the final timing table of each of the five runs and prints every ratio, its median and its range. A ratio of a problem against itself (1.00) is left out.

Code (in this notebook only; save it as `spread.py` and run it from the worktree root):

```python
"""Spread of the Cell 2 evaluation-time ratios over repeated runs of proto/m32b_window.py (F-0044).

Reads the final timing table of each file given on the command line (proto_out32b/window_f0044_run*.txt)
and prints, for each problem and measure, the ratio in every run and its median, minimum and maximum.
Usage (worktree root):  python3 - proto_out32b/window_f0044_run[1-5].txt < spread.py
Raises StopIteration if a file has no timing table.  Assumption: the table format of m32b_window.py.
"""
import statistics
import sys

COLS = ["b1/default", "b1/AB", "b75/default", "b75/AB"]
ratios = {}                                   # (problem, column) -> list of ratios, one per run
for fn in sys.argv[1:]:
    lines = open(fn).read().splitlines()
    head = next(i for i, x in enumerate(lines) if x.startswith("problem  batch 1"))
    for row in lines[head + 1: head + 5]:
        p, _, r1d, r1a, _, r75d, r75a = row.split()
        for c, v in zip(COLS, (r1d, r1a, r75d, r75a)):
            ratios.setdefault((p, c), []).append(float(v))
print(f"{len(sys.argv) - 1} runs; ratio of the median evaluation time (5 interleaved rounds per run)")
print(f"{'problem':8s} {'measure':12s} {'per run':32s} {'median':>6s} {'min':>5s} {'max':>5s}")
for (p, c), v in ratios.items():
    if p in ("default", "AB") and c.endswith(p):
        continue                              # a problem against itself is 1.00 by definition
    print(f"{p:8s} {c:12s} {' '.join(f'{x:.2f}' for x in v):32s} {statistics.median(v):6.2f} {min(v):5.2f} {max(v):5.2f}")
```

```bash
python3 - proto_out32b/window_f0044_run[1-5].txt < spread.py
```

Output (`proto_out32b/window_f0044_spread.txt`; `b1` is the batch of 1, `b75` the batch of 75):

```text
5 runs; ratio of the median evaluation time (5 interleaved rounds per run)
problem  measure      per run                          median   min   max
default  b1/AB        1.01 0.99 1.02 1.07 0.88           1.01  0.88  1.07
default  b75/AB       0.84 1.13 0.97 0.88 0.91           0.91  0.84  1.13
AB       b1/default   0.99 1.01 0.98 0.94 1.13           0.99  0.94  1.13
AB       b75/default  1.20 0.89 1.03 1.14 1.09           1.09  0.89  1.20
S1       b1/default   1.23 1.26 1.16 1.11 1.27           1.23  1.11  1.27
S1       b1/AB        1.24 1.25 1.18 1.18 1.12           1.18  1.12  1.25
S1       b75/default  1.17 1.15 1.22 1.31 1.19           1.19  1.15  1.31
S1       b75/AB       0.98 1.29 1.18 1.15 1.09           1.15  0.98  1.29
S2       b1/default   1.28 1.26 1.19 1.11 1.39           1.26  1.11  1.39
S2       b1/AB        1.28 1.26 1.21 1.18 1.23           1.23  1.18  1.28
S2       b75/default  1.20 1.18 1.34 1.33 1.24           1.24  1.18  1.34
S2       b75/AB       1.00 1.33 1.30 1.17 1.13           1.17  1.00  1.33
```

For comparison, the same script on the four runs I made first, while other agents' test suites ran (the 1-minute load average rose from near 0 to about 6 on the 4 cores) (`proto_out32b/window_f0044_loaded_run1.txt` to `run4.txt`; not used for the cost figure):

```text
4 runs; ratio of the median evaluation time (5 interleaved rounds per run)
problem  measure      per run                          median   min   max
default  b1/AB        0.87 0.92 0.95 0.73                0.90  0.73  0.95
default  b75/AB       1.21 1.09 0.90 0.89                1.00  0.89  1.21
AB       b1/default   1.14 1.08 1.05 1.37                1.11  1.05  1.37
AB       b75/default  0.83 0.92 1.11 1.13                1.02  0.83  1.13
S1       b1/default   1.54 1.13 1.54 1.74                1.54  1.13  1.74
S1       b1/AB        1.35 1.04 1.47 1.27                1.31  1.04  1.47
S1       b75/default  1.32 1.37 1.53 1.31                1.35  1.31  1.53
S1       b75/AB       1.59 1.49 1.38 1.16                1.44  1.16  1.59
S2       b1/default   1.61 1.44 1.61 1.86                1.61  1.44  1.86
S2       b1/AB        1.40 1.33 1.53 1.36                1.38  1.33  1.53
S2       b75/default  1.43 1.49 1.32 1.39                1.41  1.32  1.49
S2       b75/AB       1.73 1.63 1.19 1.24                1.44  1.19  1.73
```

The window and the checks are the same in all nine runs (`0 failed checks`). The runs were started by a loop that waits until the 1-minute load average is below 1.0 (`proto_out32b/logs/window_f0044_quiet.log`); runs 1 to 4 used the script before two text-only edits (a docstring and a print literal without placeholders), run 5 the committed script.

### Cell 3: the computed cap against toybwr's own cap

The cap of Cell 2 is my formula. This cell checks it against loadings that toybwr itself caps. toybwr's random-key `decode` loads mostly fresh fuel under a selection, so many of these loadings reach the cap. They are not GA loadings; generation 0 of the GA is in Cell 6.

Code:

```python
"""Check that the cap computed from the model's attributes is toybwr's own cap at 119ea0c (M3.2b prototype).

Purpose: the notebook computes cap = (n_steps + 2) * dE * efpd_per_gwdt.  This script finds loadings
that toybwr itself puts at its cap and compares their L_efpd with the computed value, on each problem
of m32b_window.py.  Random-key loadings (toybwr's own ``decode`` of uniform keys) load mostly fresh
fuel under a selection, so many reach the cap (toybwr 2.1.0 release notes, Known limitations).
For each problem: 200 random-key loadings (numpy default_rng(0)), one ``evaluate_patterns`` call;
prints the number with |L_efpd - cap| <= 1e-6 EFPD, the largest L_efpd and its difference from the cap.
Check: on every problem where some loading has L_efpd >= cap - 1e-6, the largest L_efpd equals the
computed cap within 1e-6 EFPD (no loading is above it).
Run from the worktree root:  PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 proto/m32b_cap_check.py
Prints the table; exit code 0 if every check holds, else 1.  Raises what ToyBWR raises.
"""
import sys

import numpy as np

from toybwr import ToyBWR
from toybwr.model import core_data_path

S1 = [f"E4{e}G{g}" for e in range(5, 10) for g in (2, 4, 6, 8)]
S2 = [f"E4{e}G{g}" for e in range(2, 5) for g in (2, 4, 6, 8)]
PROBLEMS = {"default": None, "AB": ["A", "B"], "S1": S1, "S2": S2}
N, TOL = 200, 1e-6


def main():
    """Print the table.  Returns the exit code."""
    path = core_data_path(240)
    fails = 0
    print(f"{N} random-key loadings per problem (default_rng(0)), 240 core, toybwr {ToyBWR(path).version}")
    print(f"{'problem':8s} {'n_steps':>7s} {'cap EFPD':>11s} {'at cap':>7s} {'max L_efpd':>11s} {'max - cap':>11s}  check")
    for name, sel in PROBLEMS.items():
        m = ToyBWR(path) if sel is None else ToyBWR(path, fresh_types=sel)
        cap = (m.n_steps + 2) * m.dE * m.efpd_per_gwdt
        L = m.evaluate_patterns(m.decode(np.random.default_rng(0).random((N, m.n_cand))))["L_efpd"]
        at = int((np.abs(L - cap) <= TOL).sum())
        if L.max() >= cap - TOL:
            good = abs(L.max() - cap) <= TOL
            fails += not good
            verdict = "PASS max L_efpd == computed cap" if good else "FAIL max L_efpd != computed cap"
        else:
            verdict = "no loading at the cap (no check)"
        print(f"{name:8s} {m.n_steps:7d} {cap:11.4f} {at:7d} {L.max():11.4f} {L.max() - cap:11.2e}  {verdict}")
    print(f"\n{fails} failed checks")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
```

Output (`proto_out32b/cap_check.txt`):

```text
200 random-key loadings per problem (default_rng(0)), 240 core, toybwr bwr-toy-2.1.0+data.2516412fdf24
problem  n_steps    cap EFPD  at cap  max L_efpd   max - cap  check
default        7    880.4348       0    675.9288   -2.05e+02  no loading at the cap (no check)
AB             7    880.4348      31    880.4348    0.00e+00  PASS max L_efpd == computed cap
S1            11   1271.7391     200   1271.7391    0.00e+00  PASS max L_efpd == computed cap
S2            11   1271.7391     117   1271.7391    0.00e+00  PASS max L_efpd == computed cap

0 failed checks
```

### Cell 4: search for a fixed step or state count

If gatool or ssga assumed 7 steps or 8 states anywhere, a run under an 11-step window would misread the state arrays. This cell searches for such an assumption.

Code:

```bash
#!/usr/bin/env bash
# Search gatool/ and the ssga modules gatool calls for a fixed depletion step or state count (M3.2b,
# build/calcs/fuel_selection_window11.md, Cell 4).
# Run from the worktree root:  bash proto/m32b_step_search.sh
# Files searched: gatool/*.py, and the ssga modules gatool imports directly or through them:
#   ssga/reference_ga.py, ssga/cpga.py, ssga/specpga.py, ssga/ssga_bwr.py (gatool.loop),
#   ssga/bwr_toy.py and ssga/problems.py (imported by those).  ssga/afga.py is listed too: gatool does
#   not import it, but its n_lim formula is the one place outside toybwr that computes a state count.
# Three searches; each hit is reviewed by hand in the notebook:
#   1. the words of the window and its arrays (n_steps, n_lim, dE, states, keff, E_states, rpf_states,
#      keff_rod, cyc_L_efpd, shape);
#   2. integer literals 7, 8, 9, 11, 12 (steps, states, steps + 2, and their 11-step values) outside
#      comments;
#   3. the cap and window values in EFPD (684.78, 880.43, 1076.09, 1271.74) and a last-state index [:, -1].
# Prints the hits; exit code 0.
set -uo pipefail
F="gatool/__init__.py gatool/__main__.py gatool/cli.py gatool/compare.py gatool/fom.py gatool/genomes.py gatool/loop.py
   gatool/runner.py gatool/settings.py ssga/reference_ga.py ssga/cpga.py ssga/specpga.py ssga/ssga_bwr.py ssga/bwr_toy.py
   ssga/problems.py ssga/afga.py"
echo "== imports of ssga from gatool"
grep -nE "^\s*(from ssga|import ssga|from \.|from \.\.)" gatool/*.py | grep ssga
grep -nE "^\s*from \. import|^\s*from \.[a-z_]+ import" ssga/reference_ga.py ssga/cpga.py ssga/specpga.py ssga/ssga_bwr.py ssga/bwr_toy.py
echo "== 1. window words"
grep -nE "n_steps|n_lim|\.dE\b|n_states|_states\b|\"keff|keff_rod|E_states|cyc_L_efpd|\.shape\[" $F
echo "== 2. integer literals 7 8 9 11 12 outside comment-only lines"
grep -nE "(^|[^A-Za-z0-9_.])(7|8|9|11|12)([^0-9.eA-Za-z_]|$)" $F | grep -vE "^[^:]+:[0-9]+:\s*#"
echo "== 3. cap or window values, last-state index"
grep -nE "684\.7|880\.4|1076\.0|1271\.7|\[:, *-1\]" $F || echo "(no hit)"
exit 0
```

Output (`proto_out32b/step_search.txt`):

```text
== imports of ssga from gatool
gatool/genomes.py:17:from ssga import cpga as C
gatool/genomes.py:18:from ssga import reference_ga as R
gatool/genomes.py:19:from ssga import specpga as S
gatool/loop.py:14:from ssga import ssga_bwr as SS
gatool/settings.py:501:        from ssga import reference_ga as R
ssga/reference_ga.py:47:from .bwr_toy import ToyBWR
ssga/cpga.py:43:from . import reference_ga as R
ssga/cpga.py:44:from .bwr_toy import ToyBWR
ssga/specpga.py:27:from . import cpga as C
ssga/specpga.py:28:from .bwr_toy import ToyBWR
ssga/ssga_bwr.py:32:from . import reference_ga as R
ssga/ssga_bwr.py:33:from .bwr_toy import ToyBWR
ssga/bwr_toy.py:35:from .problems import Problem
ssga/bwr_toy.py:102:    from . import PROBLEMS
== 1. window words
gatool/fom.py:33:    """Normalized raw quantities of one cycle result r: f_k (P,), pbpr_states (P, n_lim), x_S (P,),
gatool/fom.py:35:    nl = r["n_lim"]
gatool/fom.py:36:    f_k = np.abs(1.0 - r["keff_rod"][:, :nl]).mean(axis=1)
gatool/fom.py:37:    pbpr_all = r["rpf_states"].max(axis=2) * m.p_assy / m.lim["bundle_power_limit_MWt"]
gatool/fom.py:116:                   pbpr_states=v["pbpr_all"])
gatool/runner.py:61:    d["pbpr_states"] = r["pbpr_states"]
gatool/runner.py:62:    d["cyc_L_efpd"] = r["cyc_L_efpd"]
gatool/runner.py:181:                mean_F_ref_within_limit=float(np.mean(within)) if within else None,
gatool/runner.py:197:                 + (f"{summ['mean_F_ref_within_limit']:.4f}" if within else "n/a"))
ssga/reference_ga.py:96:        if not (0 < m.target_E <= m.n_steps * m.dE):
ssga/reference_ga.py:98:                             f"(0, {m.n_steps * m.dE:.2f}] GWd/t")
ssga/reference_ga.py:325:    Returns a dict of the terms plus F_raw (without F0), F (with F0) and pbpr_states.
ssga/reference_ga.py:327:    nl = r["n_lim"]
ssga/reference_ga.py:328:    f_k = np.abs(1.0 - r["keff_rod"][:, :nl]).mean(axis=1)
ssga/reference_ga.py:329:    pbpr_states = r["rpf_states"].max(axis=2) * m.p_assy / m.lim["bundle_power_limit_MWt"]
ssga/reference_ga.py:330:    f_pbpr = np.maximum(0.0, pbpr_states[:, :nl] / PBPR_REF - 1.0).mean(axis=1)
ssga/reference_ga.py:337:                pbpr_states=pbpr_states)
ssga/reference_ga.py:359:    lists cyc_L_efpd, cyc_pbpr, cyc_sdm, cyc_n_fresh, and (if keep_loadings) the decoded loadings,
ssga/reference_ga.py:403:    keys += [k for k in ft if k not in keys and k != "pbpr_states"]
ssga/reference_ga.py:417:                 cyc_L_efpd=hist[i]["L"], cyc_pbpr=hist[i]["pbpr"], cyc_sdm=hist[i]["sdm"], cyc_n_fresh=hist[i]["nf"],
ssga/reference_ga.py:418:                 pbpr_states=ft["pbpr_states"][i].tolist(), keff_rod=r["keff_rod"][i].tolist())
ssga/cpga.py:185:        return 0 <= i < mk.shape[0] and 0 <= j < mk.shape[1] and bool(mk[i, j])
ssga/cpga.py:654:    keys += [k for k in ft if k not in keys and k != "pbpr_states"]
ssga/cpga.py:668:                 cyc_L_efpd=[h[i] for h in hist["L"]], cyc_pbpr=[h[i] for h in hist["pbpr"]],
ssga/cpga.py:677:                 pbpr_states=ft["pbpr_states"][i].tolist(), keff_rod=r["keff_rod"][i].tolist())
ssga/problems.py:41:    return 10 * x.shape[1] + np.sum(x * x - 10 * np.cos(2 * np.pi * x), axis=1)
ssga/problems.py:46:    h = X.shape[1] // 2
ssga/problems.py:58:    p = np.zeros(X.shape[1])
ssga/problems.py:68:    n = X.shape[1]
ssga/afga.py:36:def safety_parts(pbpr_states, sdm, sdm_min):
ssga/afga.py:37:    """AFGA safety parts from the PBPR of each state up to the target, pbpr_states (P, n_lim), and
ssga/afga.py:39:    lp = lam(2.0 - np.asarray(pbpr_states, float))
ssga/afga.py:59:    parts = safety_parts(ft["pbpr_states"][:, :r["n_lim"]], r["sdm"], m.lim["SDM_min"])
ssga/afga.py:67:    """AFGA fitness of a stored reference GA or CPGA result dict (needs pbpr_states, sdm, f_k, f_eoc,
ssga/afga.py:68:    f_cost).  The states up to the target are the first n_lim of pbpr_states, where n_lim is the
ssga/afga.py:70:    n_lim = min(m.n_steps, int(np.ceil(m.target_E / m.dE - 1e-9))) + 1
ssga/afga.py:71:    ps = np.asarray(res["pbpr_states"], float)[None, :n_lim]
== 2. integer literals 7 8 9 11 12 outside comment-only lines
gatool/cli.py:7:Options of check and run: --preset P, --variant V, --core N, --data PATH, --seeds 0-4,7, --workers N,
gatool/cli.py:20:    """'0-4,7' -> [0, 1, 2, 3, 4, 7]."""
gatool/cli.py:31:        raise ValueError(f"--seeds {text!r}: give integers >= 0 and ranges, for example 0-4,7") from None
gatool/compare.py:6:example the stored CPGA seeds 0-4 and 5-9).  The command refuses to compare runs with different toy
gatool/compare.py:26:        base = os.path.basename(fn)[8:-5]
gatool/compare.py:156:            parts.append(f"{c['label'][:8]:8s} " + (f"{x['F_ref']:.3f} {x['L_efpd']:.1f} {x['cost']:.1f}" if x else "-"))
gatool/compare.py:176:            fig, ax = plt.subplots(figsize=(7, 4.5))
gatool/compare.py:182:            ax.set_title(f"F_ref of the selection-best design, {model}", fontsize=9)
gatool/compare.py:183:            ax.legend(fontsize=8)
gatool/fom.py:19:    1e-9 M$ so that the 240 core gives exactly the 28.8 the existing modules use (the float sum is
gatool/fom.py:22:    cost_ref = round(float(m.cand_cost[m.reference_pattern].sum()), 9)
gatool/genomes.py:27:    """The reference GA's four-part genome (spec Table 7), with the heuristic switches."""
gatool/genomes.py:102:    """The CPGA's correlated phenotype genome (spec Table 8), with the heuristic switches, the fuel
gatool/runner.py:75:             f"config hash {rec['config_hash']}  verified combination: {rec['verified']}  git {rec['git_commit'][:12]}",
gatool/runner.py:160:    for fn in sorted(glob.glob(os.path.join(od, "run_seed*.json")), key=lambda p: int(os.path.basename(p)[8:-5])):
gatool/settings.py:6:(E1 to E12) and warning (W1 to W5) of the spec, Section 7, at once.
gatool/settings.py:22:PRESETS = {                                              # spec Table 11
gatool/settings.py:38:    "ga": dict(pop_size=75, n_gen=75, p_cross=0.8, p_mut=0.2, n_elite=1, n_hof=5, n_cycles=8),
gatool/settings.py:49:    "fuel": {"A": dict(u235_wt=4.2, n_gd=8), "B": dict(u235_wt=3.6, n_gd=5)},
gatool/settings.py:91:    ("cp", "dr_init"): (float, lambda v: 0 < v <= 9.0, "in (0, 9] pitches"),
gatool/settings.py:417:                             "the CP genome's gene groups (future work, spec Section 11)"))
gatool/settings.py:561:    """The fuel-type descriptor table of a run (spec Section 6, Tables 12 and 13; F-0003 option 1).
ssga/reference_ga.py:17:  have once <= fresh and twice <= once (which, with the 12 twice-burned Region 2 positions, also
ssga/reference_ga.py:18:  gives at least 12 once-burned).  Only Region 3 positions change, last in scan order first (see
ssga/reference_ga.py:58:N_CYCLES = 8
ssga/reference_ga.py:248:    Because Region 2 always holds 12 twice-burned bundles, n2 <= n1 also gives n1 >= 12.
ssga/cpga.py:16:  goes on to rule 3); (3) otherwise the nearest allowed free location (never one of the 8 Region 0
ssga/cpga.py:64:MOVED, FORCED, OFFCORE, POOR, REP_CHAIN, REP_LOOP, R2_FILL, REP_MOVE = range(8)
ssga/specpga.py:114:    mode "mutated" (the default, Pete's rule of 2026-12-08, after the 2021 paper): every gene of the
ssga/ssga_bwr.py:39:APPEAL = "cost_per_efpd"   # Pete, 2026-12-08.  "cost_per_efpd": A = -(cost/28.8 M$) / (EFPD/620);
ssga/problems.py:70:    g = 1 + 9 * np.sum(X[:, 1:], axis=1) / (n - 1)
ssga/problems.py:86:    J = 2 * (np.sqrt(2) * h * l * (l ** 2 / 12 + ((h + t) / 2) ** 2))
ssga/afga.py:6:the penalty side (spec Section 4, approved by Pete 2026-12-08):
ssga/afga.py:70:    n_lim = min(m.n_steps, int(np.ceil(m.target_E / m.dE - 1e-9))) + 1
== 3. cap or window values, last-state index
(no hit)
```

My review of every hit:

| Hits | What they are | Fixed count? |
|---|---|---|
| `gatool/fom.py:35-37`, `ssga/reference_ga.py:327-330`, `ssga/afga.py:59` | `n_lim` is read from toybwr's result `r["n_lim"]`; `pbpr_states` is taken over every state of `rpf_states` | No: follows the model |
| `ssga/reference_ga.py:96-98` | checks `target_E <= m.n_steps * m.dE` | No: model attributes |
| `ssga/afga.py:70` | `n_lim = min(m.n_steps, ceil(target_E / dE)) + 1` for stored results (gatool does not import `afga`) | No: model attributes |
| `gatool/runner.py:61-62`, `ssga/reference_ga.py:403, 417-418`, `ssga/cpga.py:654, 668, 677` | copy `pbpr_states`, `cyc_L_efpd`, `keff_rod` as lists of whatever length the result has | No |
| `ssga/cpga.py:185`, `ssga/problems.py` | array shapes of the core grid and of the benchmark test functions | Not about depletion |
| Search 2: `gatool/cli.py`, `compare.py`, `fom.py:19-22`, `genomes.py`, `settings.py` docstrings | text, figure sizes, `[8:-5]` (the `run_seed` prefix of a file name), `[:8]` (label width), spec table numbers | No |
| `settings.py:38` and `ssga/reference_ga.py:58` (`n_cycles=8`, `N_CYCLES = 8`) | number of cycles, not states | No |
| `settings.py:49` (`n_gd=8`), `settings.py:91` (`dr_init` ≤ 9 pitches), `ssga/cpga.py:64` (`range(8)`: eight status codes), `ssga/problems.py:70, 86` | fuel descriptor, operator bound, status codes, test functions | No |
| `ssga/reference_ga.py:17-18, 248` (12 twice-burned Region 2 positions) | core layout, not states | No |
| Search 3 | no hit | — |

So no fixed step or state count. The functional test is Cells 7 and 8: every run file under S1 and S2 has 12 states.

### Cell 5: the changes to the M3.2 scripts

The three M3.2 scripts take their output root from `M32_OUT` (default `proto_out32`, so the M3.2 commands still work). The selection runs add the state-count check, `n_steps` in the header and a beyond-window column. The cap-share table adds `n_steps` and the evaluation time. The rest of each script is as in CALC-M3.2-FUEL-SELECTION, Cells 4, 5 and 7, and its full text is at `759549b` in the worktree.

Code:

```bash
git diff c2f3d14 759549b -- proto/m32_selection_runs.py proto/m32_cap_share.py proto/m32_cross_version.py
```

Output:

```diff
diff --git a/proto/m32_cap_share.py b/proto/m32_cap_share.py
index e046aa3..b663b18 100644
--- a/proto/m32_cap_share.py
+++ b/proto/m32_cap_share.py
@@ -8,7 +8,8 @@ and S2 (the 12 Gd types of 4.2 to 4.4 wt%), and for each genome without SPE (ref
 own generation 0 for seeds 0 to 3 (4 x 75 loadings, the tool defaults: 8 cycles) with the tool's
 components and evaluate them.  Prints the share of loadings whose last-cycle EFPD is at the cap
 (|L - cap| <= 1e-6 EFPD), whose last-cycle EFPD is beyond the window (L > window + 1e-6), and the share
-of all evaluated equilibrium cycles at the cap.
+of all evaluated equilibrium cycles at the cap; also the model's n_steps and the seconds spent evaluating
+the 300 loadings (8 cycles each, one process).
 --reported: reads the run files written by m32_selection_runs.py (short and full, S1 and S2) and by
 m32_cross_version.py (the five presets on 2.1.0, default problem) and prints the share of reported
 and fittest designs at the cap.
@@ -20,6 +21,7 @@ import glob
 import json
 import os
 import sys
+import time
 
 import numpy as np
 
@@ -27,6 +29,8 @@ from gatool.fom import make_fitness
 from gatool.genomes import CPGenome, RefGenome
 from gatool.settings import build_models, resolve, validate
 
+OUT = os.environ.get("M32_OUT", "proto_out32")   # output root: proto_out32 (M3.2, toybwr 2a4b439) or proto_out32b (M3.2b, 119ea0c)
+
 PROBLEMS = {"default": None,
             "S1": [f"E4{e}G{g}" for e in range(5, 10) for g in (2, 4, 6, 8)],
             "S2": [f"E4{e}G{g}" for e in range(2, 5) for g in (2, 4, 6, 8)]}
@@ -40,7 +44,8 @@ def window_cap(m):
 
 
 def generation0(sel, variant):
-    """Results of the GA's generation 0 for SEEDS (POP each), default settings.  Returns (results, model)."""
+    """Results of the GA's generation 0 for SEEDS (POP each), default settings.  Returns (results, model,
+    seconds spent in the genome's evaluate, all seeds; one process)."""
     user = {"run": {"variant": variant}}
     if sel is not None:
         user["run"]["fresh_types"] = sel
@@ -52,20 +57,23 @@ def generation0(sel, variant):
     fitness = make_fitness(cfg["fom"], m0)
     rm = None if m0 is m else m0
     comp = CPGenome(m, cfg, fitness, None, rm) if variant == "cp" else RefGenome(m, cfg, fitness, rm)
-    res = []
+    res, t_eval = [], 0.0
     for s in SEEDS:                     # the loop's own first draw for seed s (gatool.loop.run_seed)
-        res += comp.evaluate(comp.init_population(np.random.default_rng(s), POP, comp.open_groups(cfg)))
-    return res, m
+        pop = comp.init_population(np.random.default_rng(s), POP, comp.open_groups(cfg))
+        t0 = time.perf_counter()
+        res += comp.evaluate(pop)
+        t_eval += time.perf_counter() - t0
+    return res, m, t_eval
 
 
 def gen0_mode():
     """Print the generation-0 table."""
     print(f"Generation 0, seeds {list(SEEDS)}, population {POP}, 8 cycles (tool defaults), 240 core, toybwr 2.1.0")
     print(f"{'problem':8s} {'genome':6s} {'n':>4s} {'at cap (last cycle)':>20s} {'beyond window':>14s} "
-          f"{'cycles at cap':>16s} {'EFPD mean':>10s} {'EFPD max':>10s}  window / cap")
+          f"{'cycles at cap':>16s} {'EFPD mean':>10s} {'EFPD max':>10s} {'n_steps':>7s} {'eval s':>7s}  window / cap")
     for name, sel in PROBLEMS.items():
         for variant in ("ref", "cp"):
-            res, m = generation0(sel, variant)
+            res, m, t_eval = generation0(sel, variant)
             win, cap = window_cap(m)
             L = np.array([r["L_efpd"] for r in res])
             cyc = np.array([x for r in res for x in (r["cyc_L_efpd"][1:] if variant == "cp" else r["cyc_L_efpd"])])
@@ -73,7 +81,7 @@ def gen0_mode():
             print(f"{name:8s} {variant:6s} {len(L):4d} {at.sum():6d} ({at.mean():6.1%})     "
                   f"{(L > win + TOL).sum():4d} ({(L > win + TOL).mean():6.1%}) "
                   f"{(np.abs(cyc - cap) <= TOL).sum():5d}/{len(cyc):5d} ({(np.abs(cyc - cap) <= TOL).mean():5.1%}) "
-                  f"{L.mean():10.2f} {L.max():10.4f}  {win:.4f} / {cap:.4f}")
+                  f"{L.mean():10.2f} {L.max():10.4f} {m.n_steps:7d} {t_eval:7.1f}  {win:.4f} / {cap:.4f}")
     print("CP cycle 1 is the default problem's reference pattern (the same for every loading); it is left out of "
           "'cycles at cap' for cp.")
 
@@ -83,7 +91,7 @@ def reported_mode():
     print(f"{'source':34s} {'n':>3s} {'reported at cap':>16s} {'fittest at cap':>15s} {'reported beyond window':>23s}")
     for mode in ("short", "full"):
         for sub in ("S1", "S2"):
-            with open(f"proto_out32/sel_{mode}_{sub}.json") as f:
+            with open(f"{OUT}/sel_{mode}_{sub}.json") as f:
                 d = json.load(f)
             runs = [r for r in d["runs"] if "reported" in r]
             rep = sum(r["reported"]["at_cap"] for r in runs)
@@ -92,7 +100,7 @@ def reported_mode():
             caps = [r["variant"] for r in runs if r["reported"]["at_cap"]]
             print(f"{sub + ' ' + mode + ' (12 combinations)':34s} {len(runs):3d} {rep:7d} ({rep / len(runs):5.1%}) "
                   f"{fit:6d} ({fit / len(runs):5.1%}) {bw:13d} ({bw / len(runs):5.1%})" + (f"  at cap: {caps}" if caps else ""))
-    files = sorted(glob.glob("proto_out32/xv/210/*/run_seed0.json"))
+    files = sorted(glob.glob(f"{OUT}/xv/210/*/run_seed0.json"))
     rep = fit = bw = 0
     from toybwr import ToyBWR
     from toybwr.model import core_data_path
diff --git a/proto/m32_cross_version.py b/proto/m32_cross_version.py
index 6c6987e..4a7c1ae 100644
--- a/proto/m32_cross_version.py
+++ b/proto/m32_cross_version.py
@@ -3,7 +3,7 @@
 Purpose: F-0001 option 2 (early look).  Run each preset (reference, cpga, afga, ssga, specpga) for
 seed 0 on the default 240-core problem (no fresh-type selection) with this worktree's gatool code,
 once on toybwr 2.0.0 (proto/tb200/toybwr, the package as on main dbd6484) and once on toybwr 2.1.0
-(the worktree's toybwr link to the read-only checkout at 2a4b439), and compare the two run files
+(the worktree's toybwr link to a read-only checkout: 2a4b439 on proto/m3.2, 119ea0c on proto/m3.2b), and compare the two run files
 (run_seed0.json) and summaries (summary.json) field by field.
 Exact comparison: numbers with == and the same JSON type, lists element by element, two NaN equal;
 no tolerance.  Every differing field is listed.  Fields expected to differ: model_version (the
@@ -17,7 +17,7 @@ M3.1 ran seeds 0 and 1 with 2 workers in one folder, config.run.seeds, config.ru
 seed count in the W4 warning text).
 Run from the worktree root (at most 2 worker processes):
   PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 proto/m32_cross_version.py [--jobs 2] [--skip-runs]
-Writes proto_out32/xv/{200,210}/<preset>/ and proto_out32/cross_version.txt; exit code 0 if every
+Writes <out>/xv/{200,210}/<preset>/ and <out>/cross_version.txt (<out> = $M32_OUT, default proto_out32); exit code 0 if every
 preset differs only in the expected fields, else 1.
 """
 import argparse
@@ -30,6 +30,8 @@ import sys
 import time
 from concurrent.futures import ThreadPoolExecutor
 
+OUT = os.environ.get("M32_OUT", "proto_out32")   # output root: proto_out32 (M3.2, toybwr 2a4b439) or proto_out32b (M3.2b, 119ea0c)
+
 PRESETS = ("reference", "cpga", "afga", "ssga", "specpga")
 EXPECTED = {"model_version", "verified", "warnings", "time_s", "wall_time_s", "config.run.out", "rows.time_s",
             "stats.time_s.mean", "stats.time_s.std", "stats.time_s.min", "stats.time_s.max"}
@@ -88,7 +90,7 @@ def count_leaves(x):
 def run_one(job):
     """Run one preset on one toybwr version.  Returns (version, preset, exit code, seconds, stderr tail)."""
     ver, preset = job
-    out = os.path.join("proto_out32", "xv", ver, preset)
+    out = os.path.join(OUT, "xv", ver, preset)
     shutil.rmtree(out, ignore_errors=True)
     cmd = [sys.executable] + TB[ver] + ["run", "--preset", preset, "--seeds", "0", "--out", out]
     t0 = time.perf_counter()
@@ -117,10 +119,10 @@ def main():
     ok_all = True
     L.append("")
     for preset in PRESETS:
-        r0 = load(f"proto_out32/xv/200/{preset}/run_seed0.json")
-        r1 = load(f"proto_out32/xv/210/{preset}/run_seed0.json")
-        s0 = load(f"proto_out32/xv/200/{preset}/summary.json")
-        s1 = load(f"proto_out32/xv/210/{preset}/summary.json")
+        r0 = load(f"{OUT}/xv/200/{preset}/run_seed0.json")
+        r1 = load(f"{OUT}/xv/210/{preset}/run_seed0.json")
+        s0 = load(f"{OUT}/xv/200/{preset}/summary.json")
+        s1 = load(f"{OUT}/xv/210/{preset}/summary.json")
         d_run, d_sum = diff(r0, r1), diff(s0, s1)
         fields = sorted({generic(p) for p, _, _ in d_run + d_sum})
         unexpected = [f for f in fields if f not in EXPECTED]
@@ -141,7 +143,7 @@ def main():
         L.append(f"    seed 0 fittest: F_ref {rf['F_ref']!r}, EFPD {rf['L_efpd']!r}, fresh {rf['n_fresh_by_type']}")
     L.append("")
     for preset in ("cpga", "specpga"):
-        a31, a32 = load(f"proto_out/nd/{preset}/run_seed0.json"), load(f"proto_out32/xv/200/{preset}/run_seed0.json")
+        a31, a32 = load(f"proto_out/nd/{preset}/run_seed0.json"), load(f"{OUT}/xv/200/{preset}/run_seed0.json")
         d = diff(a31, a32)
         fields = sorted({generic(p) for p, _, _ in d})
         good = set(fields) <= EXPECTED_M31 and warnings_ok(a31["warnings"], a32["warnings"], "W4", "1 seed(s)")
@@ -151,7 +153,7 @@ def main():
     L.append(f"\nRESULT: {'every preset bit-identical across versions apart from the expected fields' if ok_all else 'differences found'}")
     text = "\n".join(L) + "\n"
     print(text)
-    with open("proto_out32/cross_version.txt", "w") as f:
+    with open(f"{OUT}/cross_version.txt", "w") as f:
         f.write(text)
     return 0 if ok_all else 1
 
diff --git a/proto/m32_selection_runs.py b/proto/m32_selection_runs.py
index b711d34..1921192 100644
--- a/proto/m32_selection_runs.py
+++ b/proto/m32_selection_runs.py
@@ -7,13 +7,14 @@ Checks per run: exit code 0; the model identifier is the selected problem's (wit
 reported and fittest loadings valid; one fresh count per model type, summing to n_fresh, non-zero only
 for selected types; last-cycle fresh bundles of selected types only; for the CP genome, a gene with
 one array per kept descriptor, every fresh location written back to a menu row, and the decoded
-design equal to the snap of the gene.
+design equal to the snap of the gene; pbpr_states has the model's n_steps + 1 depletion states (M3.2b).
 Modes: short = population 10, 3 generations, 2 cycles, SPE debut at generation 2 (spec Section 8.3
 item 3); full = the tool defaults (population 75, 75 generations, 8 cycles, SPE debut 25).  Seed 0.
 Subsets: S1 = the 20 Gd types of 4.5 to 4.9 wt% U-235; S2 = the 12 Gd types of 4.2 to 4.4 wt%.
 Run from the worktree root (toybwr = the 2.1.0 checkout):
   PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 proto/m32_selection_runs.py --mode short --subset S1 --jobs 2
-Writes proto_out32/sel/<mode>/<subset>/<variant>/ and proto_out32/sel_<mode>_<subset>.txt (+ .json);
+Writes <out>/sel/<mode>/<subset>/<variant>/ and <out>/sel_<mode>_<subset>.txt (+ .json), <out> = $M32_OUT
+(default proto_out32);
 exit code 0 if every run passes.
 """
 import argparse
@@ -32,6 +33,8 @@ from ssga import cpga as C
 from toybwr import ToyBWR
 from toybwr.model import core_data_path
 
+OUT = os.environ.get("M32_OUT", "proto_out32")   # output root: proto_out32 (M3.2, toybwr 2a4b439) or proto_out32b (M3.2b, 119ea0c)
+
 SUBSETS = {"S1": [f"E4{e}G{g}" for e in range(5, 10) for g in (2, 4, 6, 8)],
            "S2": [f"E4{e}G{g}" for e in range(2, 5) for g in (2, 4, 6, 8)]}
 SHORT = ["--set", "ga.pop_size=10", "--set", "ga.n_gen=3", "--set", "ga.n_cycles=2"]
@@ -58,6 +61,9 @@ def check(rec, m, sel):
     sel_idx = {m.types.index(t) for t in sel}
     for which in ("reported", "fittest"):
         d = rec[which]
+        if len(d["pbpr_states"]) != m.n_steps + 1:     # M3.2b: the state arrays follow the model's window
+            probs.append(f"{which}: {len(d['pbpr_states'])} depletion states in pbpr_states, model has n_steps + 1 = "
+                         f"{m.n_steps + 1}")
         if not d["valid"]:
             probs.append(f"{which} invalid: {d['invalid_reasons']}")
         by = d["n_fresh_by_type"]
@@ -97,7 +103,7 @@ def one(args):
     """Run one combination through the CLI and check it.  Returns a result dict."""
     mode, subset, variant, m, cap, win = args
     sel = SUBSETS[subset]
-    out = os.path.join("proto_out32", "sel", mode, subset, variant)
+    out = os.path.join(OUT, "sel", mode, subset, variant)
     shutil.rmtree(out, ignore_errors=True)
     cmd = [sys.executable, "-m", "gatool", "run", "--variant", variant, "--seeds", "0", "--out", out,
            "--set", "run.fresh_types=" + json.dumps(sel)]
@@ -139,14 +145,14 @@ def main():
     with ThreadPoolExecutor(a.jobs) as ex:
         res = list(ex.map(one, [(a.mode, a.subset, v, m, cap, win) for v in variants]))
     L = [f"Selection {a.subset} ({len(sel)} types: {sel[0]} .. {sel[-1]}), mode {a.mode}, seed 0, 240 core; "
-         f"model {m.version}; window {win:.4f} EFPD, cap {cap:.4f} EFPD; {len(res)} runs, wall time "
+         f"model {m.version}; n_steps {m.n_steps}; window {win:.4f} EFPD, cap {cap:.4f} EFPD; {len(res)} runs, wall time "
          f"{time.perf_counter() - t0:.0f} s", "",
-         f"{'variant':14s} exit time_s   F_ref(rep)   EFPD(rep) cap  F_ref(fit)  EFPD(fit) cap  ok"]
+         f"{'variant':14s} exit time_s   F_ref(rep)   EFPD(rep) cap >win  F_ref(fit)  EFPD(fit) cap  ok"]
     for r in res:
         if "reported" in r:
             rp, ft = r["reported"], r["fittest"]
             L.append(f"{r['variant']:14s} {r['exit']:4d} {r['time_s']:6.1f} {rp['F_ref']:11.4f} {rp['L_efpd']:11.4f} "
-                     f"{'yes' if rp['at_cap'] else 'no ':3s} {ft['F_ref']:11.4f} {ft['L_efpd']:10.4f} "
+                     f"{'yes' if rp['at_cap'] else 'no ':3s} {'yes' if rp['beyond_window'] else 'no ':4s} {ft['F_ref']:11.4f} {ft['L_efpd']:10.4f} "
                      f"{'yes' if ft['at_cap'] else 'no ':3s} {'yes' if not r['problems'] else 'NO: ' + '; '.join(r['problems'])}")
         else:
             L.append(f"{r['variant']:14s} {r['exit']:4d} {r['time_s']:6.1f}  NO: {'; '.join(r['problems'])}")
@@ -168,9 +174,9 @@ def main():
     L.append(f"passed {len(res) - len(bad)} of {len(res)}")
     text = "\n".join(L) + "\n"
     print(text)
-    with open(os.path.join("proto_out32", f"sel_{a.mode}_{a.subset}.txt"), "w") as f:
+    with open(os.path.join(OUT, f"sel_{a.mode}_{a.subset}.txt"), "w") as f:
         f.write(text)
-    with open(os.path.join("proto_out32", f"sel_{a.mode}_{a.subset}.json"), "w") as f:
+    with open(os.path.join(OUT, f"sel_{a.mode}_{a.subset}.json"), "w") as f:
         json.dump(dict(subset=a.subset, mode=a.mode, window=win, cap=cap, model=m.version, runs=res), f, indent=1)
     return 0 if not bad else 1
 
```

### Cell 6: share of generation-0 loadings at the cap

Code (driver step 4):

```bash
M32_OUT=proto_out32b python3 proto/m32_cap_share.py
```

Output (`proto_out32b/cap_share.txt`):

```text
Generation 0, seeds [0, 1, 2, 3], population 75, 8 cycles (tool defaults), 240 core, toybwr 2.1.0
problem  genome    n  at cap (last cycle)  beyond window    cycles at cap  EFPD mean   EFPD max n_steps  eval s  window / cap
default  ref     300      0 (  0.0%)        0 (  0.0%)     0/ 2400 ( 0.0%)     466.84   663.2387       7     4.2  684.7826 / 880.4348
default  cp      300      0 (  0.0%)        3 (  1.0%)     0/ 2100 ( 0.0%)     523.65   734.0281       7     3.6  684.7826 / 880.4348
S1       ref     300      0 (  0.0%)        0 (  0.0%)     0/ 2400 ( 0.0%)     862.89  1005.8609      11     6.4  1076.0870 / 1271.7391
S1       cp      300      0 (  0.0%)        0 (  0.0%)     0/ 2100 ( 0.0%)     899.97  1034.7462      11     5.5  1076.0870 / 1271.7391
S2       ref     300      0 (  0.0%)        0 (  0.0%)     0/ 2400 ( 0.0%)     684.11   857.6542      11     5.6  1076.0870 / 1271.7391
S2       cp      300      0 (  0.0%)        0 (  0.0%)     0/ 2100 ( 0.0%)     734.73   883.1097      11     4.8  1076.0870 / 1271.7391
CP cycle 1 is the default problem's reference pattern (the same for every loading); it is left out of 'cycles at cap' for cp.
```

For comparison, the same table at 2a4b439 (`proto_out32/cap_share.txt`, M3.2, not rerun; no `n_steps` or timing columns then):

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

### Cell 7: the 12 combinations, short and full, S1 and S2

Code (driver steps 3, 5 and 6):

```bash
M32_OUT=proto_out32b python3 proto/m32_selection_runs.py --mode short --subset S1 --jobs 2
M32_OUT=proto_out32b python3 proto/m32_selection_runs.py --mode short --subset S2 --jobs 2
M32_OUT=proto_out32b python3 proto/m32_selection_runs.py --mode full --subset S1 --jobs 2
M32_OUT=proto_out32b python3 proto/m32_selection_runs.py --mode full --subset S2 --jobs 2
```

Output, short S1 (`proto_out32b/sel_short_S1.txt`):

```text
Selection S1 (20 types: E45G2 .. E49G8), mode short, seed 0, 240 core; model bwr-toy-2.1.0+data.2516412fdf24.types.6a352d9af89a; n_steps 11; window 1076.0870 EFPD, cap 1271.7391 EFPD; 12 runs, wall time 4 s

variant        exit time_s   F_ref(rep)   EFPD(rep) cap >win  F_ref(fit)  EFPD(fit) cap  ok
ref               0    0.7    676.3224    763.1546 no  no      676.3224   763.1546 no  yes
cp                0    0.6    789.7796    726.1810 no  no      789.7796   726.1810 no  yes
af                0    0.7    685.7920    779.0033 no  no      685.7920   779.0033 no  yes
ss                0    0.6    111.3334    795.1314 no  no      677.2240   764.8655 no  yes
cp+spe            0    0.6    -37.4087    728.2040 no  no      -37.4087   728.2040 no  yes
cp+af             0    0.7    789.7796    726.1810 no  no      789.7796   726.1810 no  yes
cp+ss             0    0.6    648.5552    727.2212 no  no      789.7796   726.1810 no  yes
af+ss             0    0.7    109.9802    794.2216 no  no      742.3020   760.8291 no  yes
cp+af+ss          0    0.6    686.9797    761.3267 no  no      792.1544   705.6550 no  yes
cp+af+spe         0    0.7    -37.4087    728.2040 no  no      -37.4087   728.2040 no  yes
cp+ss+spe         0    0.6     18.3757    749.9222 no  no      283.1949   734.3026 no  yes
cp+af+ss+spe      0    0.6   -141.6199    751.0114 no  no      241.9740   759.3331 no  yes

Fresh count per selected type, reported design (columns in selection order):
variant         45G2  45G4  45G6  45G8  46G2  46G4  46G6  46G8  47G2  47G4  47G6  47G8  48G2  48G4  48G6  48G8  49G2  49G4  49G6  49G8  total
ref                0     2     0     2     0     2     0     2     1     1     1     1     0     1     3     1     2     0     0     1     20
cp                 0     1     3     0     0     2     2     0     1     2     3     0     1     1     2     1     2     0     0     0     21
af                 0     2     0     1     0     3     0     2     0     1     1     1     0     1     3     1     2     1     1     0     20
ss                 1     2     0     0     0     1     0     1     1     2     1     0     2     1     0     1     4     1     1     1     20
cp+spe            11     2     0     0     4     0     0     0     1     2     0     0     1     0     0     0     0     0     0     0     21
cp+af              0     1     3     0     0     2     2     0     1     2     3     0     1     1     2     1     2     0     0     0     21
cp+ss              0     1     3     0     0     3     1     0     0     2     2     1     0     1     4     0     1     0     0     1     20
af+ss              1     2     0     0     0     1     0     1     1     2     1     0     2     1     0     1     4     1     1     1     20
cp+af+ss           0     0     1     2     0     3     0     2     1     1     2     1     1     2     1     2     1     0     1     0     21
cp+af+spe         11     2     0     0     4     0     0     0     1     2     0     0     1     0     0     0     0     0     0     0     21
cp+ss+spe          7     4     0     0     8     1     0     0     1     0     0     0     0     0     0     0     0     0     0     0     21
cp+af+ss+spe      13     2     0     0     5     0     0     0     1     0     0     0     0     0     0     0     0     0     0     0     21

reported designs at the cap: 0 of 12; fittest designs at the cap: 0 of 12; reported designs beyond the window: 0 of 12
types loaded fresh in at least one reported design: 20 of 20
passed 12 of 12
```

Output, short S2 (`proto_out32b/sel_short_S2.txt`):

```text
Selection S2 (12 types: E42G2 .. E44G8), mode short, seed 0, 240 core; model bwr-toy-2.1.0+data.2516412fdf24.types.30063da4c44e; n_steps 11; window 1076.0870 EFPD, cap 1271.7391 EFPD; 12 runs, wall time 4 s

variant        exit time_s   F_ref(rep)   EFPD(rep) cap >win  F_ref(fit)  EFPD(fit) cap  ok
ref               0    0.8    794.1473    632.0955 no  no      794.1473   632.0955 no  yes
cp                0    0.8    793.5000    697.1189 no  no      793.5000   697.1189 no  yes
af                0    0.7    794.1473    632.0955 no  no      794.1473   632.0955 no  yes
ss                0    0.6    791.1182    677.7835 no  no      794.6360   625.4677 no  yes
cp+spe            0    0.6    143.1888    667.3629 no  no      143.1888   667.3629 no  yes
cp+af             0    0.6    798.6871    741.1597 no  no      798.6871   741.1597 no  yes
cp+ss             0    0.6    493.8931    728.7927 no  no      790.3205   655.3589 no  yes
af+ss             0    0.6    791.1182    677.7835 no  no      795.7502   623.4949 no  yes
cp+af+ss          0    0.6    784.1655    656.4404 no  no      790.0583   663.8749 no  yes
cp+af+spe         0    0.6    124.3901    677.9146 no  no      124.3901   677.9146 no  yes
cp+ss+spe         0    0.6   -471.7325    669.7585 no  no      361.8778   665.5749 no  yes
cp+af+ss+spe      0    0.6    165.7896    709.4553 no  no      375.2243   719.4782 no  yes

Fresh count per selected type, reported design (columns in selection order):
variant         42G2  42G4  42G6  42G8  43G2  43G4  43G6  43G8  44G2  44G4  44G6  44G8  total
ref                1     1     3     2     3     3     0     0     1     1     3     2     20
cp                 0     1     4     0     2     3     5     0     2     2     2     1     22
af                 1     1     3     2     3     3     0     0     1     1     3     2     20
ss                 2     1     0     1     1     3     1     3     0     3     4     1     20
cp+spe             9     6     1     0     4     0     0     0     0     0     0     0     20
cp+af              0     1     3     0     0     7     7     0     0     3     2     0     23
cp+ss              0     2     2     0     1    10     5     0     0     1     1     0     22
af+ss              2     1     0     1     1     3     1     3     0     3     4     1     20
cp+af+ss           0     3     4     1     4     4     2     0     0     0     2     0     20
cp+af+spe         13     4     1     0     4     0     0     0     0     0     0     0     22
cp+ss+spe         20     0     0     0     0     0     0     0     0     0     0     0     20
cp+af+ss+spe      13     5     0     0     3     0     0     0     0     0     0     0     21

reported designs at the cap: 0 of 12; fittest designs at the cap: 0 of 12; reported designs beyond the window: 0 of 12
types loaded fresh in at least one reported design: 12 of 12
passed 12 of 12
```

Output, full S1 (`proto_out32b/sel_full_S1.txt`):

```text
Selection S1 (20 types: E45G2 .. E49G8), mode full, seed 0, 240 core; model bwr-toy-2.1.0+data.2516412fdf24.types.6a352d9af89a; n_steps 11; window 1076.0870 EFPD, cap 1271.7391 EFPD; 12 runs, wall time 647 s

variant        exit time_s   F_ref(rep)   EFPD(rep) cap >win  F_ref(fit)  EFPD(fit) cap  ok
ref               0  100.9    801.2442    914.3187 no  no      801.2442   914.3187 no  yes
cp                0  122.0    801.1458    845.3972 no  no      801.1458   845.3972 no  yes
af                0   97.1    801.1396    840.7397 no  no      801.1396   840.7397 no  yes
ss                0   82.4    801.2229    890.9007 no  no      801.2229   890.9007 no  yes
cp+spe            0  112.8    373.0940    804.3235 no  no      373.0940   804.3235 no  yes
cp+af             0  118.8    801.1118    825.7064 no  no      801.1118   825.7064 no  yes
cp+ss             0  117.0    801.1805    866.3125 no  no      801.1832   864.6688 no  yes
af+ss             0   84.8    801.1900    867.8371 no  no      801.1900   867.8371 no  yes
cp+af+ss          0  110.9    801.1415    839.7102 no  no      801.1481   849.3085 no  yes
cp+af+spe         0  112.3    478.8294    781.6698 no  no      478.8294   781.6698 no  yes
cp+ss+spe         0  117.4    481.5760    788.4191 no  no      598.4070   743.4876 no  yes
cp+af+ss+spe      0  106.3    597.5991    773.9528 no  no      612.9498   757.0569 no  yes

Fresh count per selected type, reported design (columns in selection order):
variant         45G2  45G4  45G6  45G8  46G2  46G4  46G6  46G8  47G2  47G4  47G6  47G8  48G2  48G4  48G6  48G8  49G2  49G4  49G6  49G8  total
ref                2     2     1     3     0     0     3     0     0     0     3     1     0     0     4     1     0     0     1     1     22
cp                 0     0     0     0     0     1     4     1     0     4     4     3     1     0     0     2     0     0     0     0     20
af                 0     0     2     4     0     0     1     6     0     0     1     2     0     0     1     1     0     0     2     1     21
ss                 0     0     1     0     1     0     0     3     1     1     1     0     0     1     2     2     0     1     6     0     20
cp+spe             9     5     1     0     2     1     0     0     1     0     0     0     1     0     0     0     0     0     0     0     20
cp+af              0     0     1     3     1     1     2     0     0     1     3     2     1     2     1     0     1     0     0     1     20
cp+ss              0     0     0     0     1     1     5     3     0     0     1     1     0     2     3     0     1     1     0     1     20
af+ss              0     1     0     3     0     0     0     2     0     0     0     0     0     0     6     2     1     0     3     2     20
cp+af+ss           0     1     1     2     1     1     3     1     0     2     1     0     0     0     3     3     0     0     0     1     20
cp+af+spe          7     9     1     0     2     0     0     0     1     0     0     0     0     0     0     0     0     0     0     0     20
cp+ss+spe          9     8     0     0     2     1     0     0     0     0     0     0     0     0     0     0     0     0     0     0     20
cp+af+ss+spe       8     7     0     0     4     0     0     0     0     1     0     0     0     0     0     0     0     0     0     0     20

reported designs at the cap: 0 of 12; fittest designs at the cap: 0 of 12; reported designs beyond the window: 0 of 12
types loaded fresh in at least one reported design: 20 of 20
passed 12 of 12
```

Output, full S2 (`proto_out32b/sel_full_S2.txt`):

```text
Selection S2 (12 types: E42G2 .. E44G8), mode full, seed 0, 240 core; model bwr-toy-2.1.0+data.2516412fdf24.types.30063da4c44e; n_steps 11; window 1076.0870 EFPD, cap 1271.7391 EFPD; 12 runs, wall time 649 s

variant        exit time_s   F_ref(rep)   EFPD(rep) cap >win  F_ref(fit)  EFPD(fit) cap  ok
ref               0   94.1    801.1826    884.2522 no  no      801.1826   884.2522 no  yes
cp                0  108.4    801.1500    851.8422 no  no      801.1500   851.8422 no  yes
af                0   93.6    801.1773    894.0131 no  no      801.1773   894.0131 no  yes
ss                0   96.7    801.2467    940.5065 no  no      801.2467   940.5062 no  yes
cp+spe            0  112.3    796.4698    627.7018 no  no      796.4698   627.7018 no  yes
cp+af             0  110.1    801.0974    817.8169 no  no      801.0974   817.8169 no  yes
cp+ss             0  109.4    801.1800    872.7054 no  no      801.1800   872.7054 no  yes
af+ss             0   89.3    801.1390    850.1665 no  no      801.1390   850.1665 no  yes
cp+af+ss          0   91.0    801.1384    847.2364 no  no      801.1183   831.2422 no  yes
cp+af+spe         0  118.1    794.3699    640.3276 no  no      794.3699   640.3276 no  yes
cp+ss+spe         0  122.9    786.0520    672.8678 no  no      795.8484   631.3582 no  yes
cp+af+ss+spe      0  121.6    758.6954    665.7212 no  no      797.3124   616.2610 no  yes

Fresh count per selected type, reported design (columns in selection order):
variant         42G2  42G4  42G6  42G8  43G2  43G4  43G6  43G8  44G2  44G4  44G6  44G8  total
ref                0     1     3     1     0     0     5     2     1     5     4     2     24
cp                 0     0     1     0     0     6    13     2     0     1     0     0     23
af                 1     1     1     2     0     1     2     7     0     2     9     2     28
ss                 0     2     1     1     3     2     0    11     1     1     4     2     28
cp+spe            10     6     3     0     1     0     0     0     0     0     0     0     20
cp+af              1     4     2     1     0     2     3     4     1     3     1     1     23
cp+ss              0     3     0     0     1     3     9     1     0     1     4     1     23
af+ss              0     0     0     3     0     2     1     5     0     0     6     7     24
cp+af+ss           0     4     2     0     0     2     4     5     1     2     2     1     23
cp+af+spe          8     7     1     0     3     1     0     0     0     0     0     0     20
cp+ss+spe          8    10     0     0     1     1     0     0     0     0     0     0     20
cp+af+ss+spe       9     7     0     0     2     2     0     0     0     0     0     0     20

reported designs at the cap: 0 of 12; fittest designs at the cap: 0 of 12; reported designs beyond the window: 0 of 12
types loaded fresh in at least one reported design: 12 of 12
passed 12 of 12
```

### Cell 8: every run-file check of the 12 short S1 combinations

The selection-run script (Cell 7) collects the problems of all checks into one list per run, so its table shows only "yes". This cell reads the committed run files again and shows each check on its own. It reuses the script's `SUBSETS` and `snap` (the same CP layout), so the checks are the same.

Code (run as `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 - <<'EOF' ... EOF` from the worktree root; not a file in the worktree):

```python
"""Per-check table of the run files of the 12 short S1 combinations (M3.2b, fuel_selection_window11.md Cell 8).

Re-reads proto_out32b/sel/short/S1/<variant>/run_seed0.json and applies each check of
proto/m32_selection_runs.py ``check`` separately, so that every check shows its own result:
  exit  the run's exit code is 0 (from proto_out32b/sel_short_S1.json);
  id    model_version is the S1 identifier (with .types.<hex>);
  valid reported and fittest loadings valid;
  bytype one fresh count per model type, summing to n_fresh, zero for every type outside S1;
  fresh last-cycle fresh bundles of S1 types only;
  states pbpr_states has n_steps + 1 = 12 entries (reported and fittest);
  arrays (CP) one gene array per kept descriptor (2: u = wt% U-235, d = wt% Gd2O3);
  write (CP) every fresh location's descriptors are a menu row;
  snap  (CP) the decoded design equals the snap of the gene.
Run from the worktree root:  PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 - < this file
Prints one row per combination ("-" = not a CP run) and the count of failed checks.
Assumption: the run folders were written by proto/m32b_rerun_all.sh A.
"""
import json
import sys

import numpy as np

sys.path.insert(0, "proto")
import m32_selection_runs as S          # SUBSETS, snap (the same CP layout the driver's check builds)
from gatool.settings import fresh_menu, fuel_table
from toybwr import ToyBWR
from toybwr.model import core_data_path

sel = S.SUBSETS["S1"]
m = ToyBWR(core_data_path(240), fresh_types=sel)
sel_idx = {m.types.index(t) for t in sel}
summary = {r["variant"]: r for r in json.load(open("proto_out32b/sel_short_S1.json"))["runs"]}
cols = ["exit", "id", "valid", "bytype", "fresh", "states", "arrays", "write", "snap"]
print(f"model {m.version}, n_steps {m.n_steps}; checks on reported and fittest designs")
print(f"{'variant':14s} " + " ".join(f"{c:>6s}" for c in cols))
fails = 0
for v, row in summary.items():
    rec = json.load(open(f"proto_out32b/sel/short/S1/{v}/run_seed0.json"))
    cp = "cp" in v.split("+")
    res = dict(exit=row["exit"] == 0, id=rec["model_version"] == m.version)
    if cp:
        cfg = rec["config"]
        ft = fuel_table(cfg, m)
        tab = np.array([ft["table"][t] for t in fresh_menu(cfg, m)])
    for k in cols[2:]:
        res.setdefault(k, True if (cp or k not in ("arrays", "write", "snap")) else None)
    for which in ("reported", "fittest"):
        d = rec[which]
        by = d["n_fresh_by_type"]
        res["valid"] &= bool(d["valid"])
        res["bytype"] &= list(by) == m.types and sum(by.values()) == d["n_fresh"] and not any(by[t] for t in by if t not in sel)
        ld = d["loading"]
        fr = np.array(ld["fresh"]) if cp else np.array(ld["batch"]) == 0
        res["fresh"] &= set(np.array(ld["type"])[fr].tolist()) <= sel_idx
        res["states"] &= len(d["pbpr_states"]) == m.n_steps + 1
        if cp:
            g = d["genome"]
            x = np.array([g["u"], g["d"]] if "u" in g else g["desc"])
            des = np.array(d["map"]["design"])
            f = des >= 0
            res["arrays"] &= x.shape[0] == len(ft["names"])
            res["write"] &= bool(np.array_equal(x[:, f].T, tab[des[f]]))
            res["snap"] &= bool(np.array_equal(S.snap(cfg, m, ft, x)[f], des[f]))
    fails += sum(r is False for r in res.values())
    print(f"{v:14s} " + " ".join(f"{'-' if res[c] is None else ('pass' if res[c] else 'FAIL'):>6s}" for c in cols))
print(f"\n{fails} failed checks")
```

Output:

```text
model bwr-toy-2.1.0+data.2516412fdf24.types.6a352d9af89a, n_steps 11; checks on reported and fittest designs
variant          exit     id  valid bytype  fresh states arrays  write   snap
ref              pass   pass   pass   pass   pass   pass      -      -      -
cp               pass   pass   pass   pass   pass   pass   pass   pass   pass
af               pass   pass   pass   pass   pass   pass      -      -      -
ss               pass   pass   pass   pass   pass   pass      -      -      -
cp+spe           pass   pass   pass   pass   pass   pass   pass   pass   pass
cp+af            pass   pass   pass   pass   pass   pass   pass   pass   pass
cp+ss            pass   pass   pass   pass   pass   pass   pass   pass   pass
af+ss            pass   pass   pass   pass   pass   pass      -      -      -
cp+af+ss         pass   pass   pass   pass   pass   pass   pass   pass   pass
cp+af+spe        pass   pass   pass   pass   pass   pass   pass   pass   pass
cp+ss+spe        pass   pass   pass   pass   pass   pass   pass   pass   pass
cp+af+ss+spe     pass   pass   pass   pass   pass   pass   pass   pass   pass

0 failed checks
```

### Cell 9: reported designs at the cap, and 2a4b439 against 119ea0c

Code (driver step 8): `M32_OUT=proto_out32b python3 proto/m32_cap_share.py --reported`.

Output (`proto_out32b/cap_share_reported.txt`):

```text
source                               n  reported at cap  fittest at cap  reported beyond window
S1 short (12 combinations)          12       0 ( 0.0%)      0 ( 0.0%)             0 ( 0.0%)
S2 short (12 combinations)          12       0 ( 0.0%)      0 ( 0.0%)             0 ( 0.0%)
S1 full (12 combinations)           12       0 ( 0.0%)      0 ( 0.0%)             0 ( 0.0%)
S2 full (12 combinations)           12       0 ( 0.0%)      0 ( 0.0%)             0 ( 0.0%)
default A/B, 5 presets full (2.1.0)   5       0 ( 0.0%)      0 ( 0.0%)             1 (20.0%)
```

`proto/m32b_compare.py` puts the full-length reported designs of both commits side by side.

Code:

```python
"""Reported designs of the full-length selection runs on toybwr 2a4b439 (7 steps) and 119ea0c (11 steps) (M3.2b).

Purpose: put the M3.2 and M3.2b reported designs side by side for F-0018: for each subset (S1, S2) and
combination, the reported design's EFPD and F_ref on each commit, whether it is at the commit's cap or
beyond its window, and, for 119ea0c, how far it is below the 11-step window and whether it would
have been beyond the 7-step window (684.7826 EFPD) or at or above the 7-step cap (880.4348 EFPD).
Also the F_ref range of the non-SPE reported designs on each commit and the margin of the largest
reported EFPD to the 11-step window.
Inputs (run from the worktree root): proto_out32/sel_full_<subset>.json (M3.2, written at 2a4b439 and
committed on proto/m3.2) and proto_out32b/sel_full_<subset>.json (this rerun).
Run:  PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 proto/m32b_compare.py
Prints the tables; exit code 0.  Raises FileNotFoundError if an input is missing.
"""
import json
import sys

TOL = 1e-6


def load(path):
    """JSON file contents."""
    with open(path) as f:
        return json.load(f)


def main():
    """Print the comparison.  Returns 0."""
    for sub in ("S1", "S2"):
        old, new = load(f"proto_out32/sel_full_{sub}.json"), load(f"proto_out32b/sel_full_{sub}.json")
        w7, c7, w11, c11 = old["window"], old["cap"], new["window"], new["cap"]
        print(f"{sub}: 2a4b439 window {w7:.4f} / cap {c7:.4f} EFPD; 119ea0c window {w11:.4f} / cap {c11:.4f} EFPD")
        print(f"{'variant':14s} {'EFPD 7':>10s} {'cap7':>4s} {'F_ref 7':>10s} | {'EFPD 11':>10s} {'cap11':>5s} {'>win11':>6s} "
              f"{'win11-EFPD':>10s} {'>win7':>5s} {'>=cap7':>6s} {'F_ref 11':>10s}")
        by_old = {r["variant"]: r["reported"] for r in old["runs"]}
        n = dict(cap11=0, bw11=0, bw7=0, ge_cap7=0)
        for r in new["runs"]:
            a, b = by_old[r["variant"]], r["reported"]
            L = b["L_efpd"]
            flags = dict(cap11=abs(L - c11) <= TOL, bw11=L > w11 + TOL, bw7=L > w7 + TOL, ge_cap7=L >= c7 - TOL)
            for k, v in flags.items():
                n[k] += v
            print(f"{r['variant']:14s} {a['L_efpd']:10.4f} {'yes' if a['at_cap'] else 'no':>4s} {a['F_ref']:10.4f} | "
                  f"{L:10.4f} {'yes' if flags['cap11'] else 'no':>5s} {'yes' if flags['bw11'] else 'no':>6s} {w11 - L:10.2f} "
                  f"{'yes' if flags['bw7'] else 'no':>5s} {'yes' if flags['ge_cap7'] else 'no':>6s} {b['F_ref']:10.4f}")
        nonspe = [r for r in new["runs"] if "spe" not in r["variant"].split("+")]
        nonspe_old = [by_old[r["variant"]] for r in nonspe]
        Lmax = max(r["reported"]["L_efpd"] for r in new["runs"])
        print(f"119ea0c: at the 11-step cap {n['cap11']} of 12; beyond the 11-step window {n['bw11']} of 12; beyond the "
              f"7-step window {n['bw7']} of 12; at or above the 7-step cap {n['ge_cap7']} of 12")
        print(f"largest reported EFPD {Lmax:.4f}, {w11 - Lmax:.2f} EFPD below the 11-step window")
        print(f"F_ref of the {len(nonspe)} non-SPE reported designs: 2a4b439 {min(x['F_ref'] for x in nonspe_old):.4f} to "
              f"{max(x['F_ref'] for x in nonspe_old):.4f}; 119ea0c {min(r['reported']['F_ref'] for r in nonspe):.4f} to "
              f"{max(r['reported']['F_ref'] for r in nonspe):.4f}")
        same = [r["variant"] for r in new["runs"] if r["reported"] == by_old[r["variant"]]]
        print(f"reported design records equal on both commits (every recorded field): {same}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

Output (`proto_out32b/compare_7_11.txt`):

```text
S1: 2a4b439 window 684.7826 / cap 880.4348 EFPD; 119ea0c window 1076.0870 / cap 1271.7391 EFPD
variant            EFPD 7 cap7    F_ref 7 |    EFPD 11 cap11 >win11 win11-EFPD >win7 >=cap7   F_ref 11
ref              880.4348  yes   801.2195 |   914.3187    no     no     161.77   yes    yes   801.2442
cp               880.4348  yes   801.2120 |   845.3972    no     no     230.69   yes     no   801.1458
af               880.4348  yes   801.2130 |   840.7397    no     no     235.35   yes     no   801.1396
ss               880.4348  yes   801.2186 |   890.9007    no     no     185.19   yes    yes   801.2229
cp+spe           880.4348  yes   357.0692 |   804.3235    no     no     271.76   yes     no   373.0940
cp+af            880.4348  yes   801.2087 |   825.7064    no     no     250.38   yes     no   801.1118
cp+ss            880.4348  yes   801.1994 |   866.3125    no     no     209.77   yes     no   801.1805
af+ss            880.4348  yes   801.2160 |   867.8371    no     no     208.25   yes     no   801.1900
cp+af+ss         880.4348  yes   801.2126 |   839.7102    no     no     236.38   yes     no   801.1415
cp+af+spe        834.3904   no   478.9144 |   781.6698    no     no     294.42   yes     no   478.8294
cp+ss+spe        822.7274   no   542.0787 |   788.4191    no     no     287.67   yes     no   481.5760
cp+af+ss+spe     831.3790   no   614.0374 |   773.9528    no     no     302.13   yes     no   597.5991
119ea0c: at the 11-step cap 0 of 12; beyond the 11-step window 0 of 12; beyond the 7-step window 12 of 12; at or above the 7-step cap 2 of 12
largest reported EFPD 914.3187, 161.77 EFPD below the 11-step window
F_ref of the 8 non-SPE reported designs: 2a4b439 801.1994 to 801.2195; 119ea0c 801.1118 to 801.2442
reported design records equal on both commits (every recorded field): []

S2: 2a4b439 window 684.7826 / cap 880.4348 EFPD; 119ea0c window 1076.0870 / cap 1271.7391 EFPD
variant            EFPD 7 cap7    F_ref 7 |    EFPD 11 cap11 >win11 win11-EFPD >win7 >=cap7   F_ref 11
ref              880.4348  yes   801.2140 |   884.2522    no     no     191.83   yes    yes   801.1826
cp               880.4348  yes   801.2086 |   851.8422    no     no     224.24   yes     no   801.1500
af               880.4348  yes   801.1767 |   894.0131    no     no     182.07   yes    yes   801.1773
ss               880.4348  yes   801.2065 |   940.5065    no     no     135.58   yes    yes   801.2467
cp+spe           627.7018   no   796.4698 |   627.7018    no     no     448.39    no     no   796.4698
cp+af            880.4348  yes   801.1984 |   817.8169    no     no     258.27   yes     no   801.0974
cp+ss            880.4348  yes   801.2003 |   872.7054    no     no     203.38   yes     no   801.1800
af+ss            880.4348  yes   801.1802 |   850.1665    no     no     225.92   yes     no   801.1390
cp+af+ss         880.4348  yes   801.2136 |   847.2364    no     no     228.85   yes     no   801.1384
cp+af+spe        640.3276   no   794.3699 |   640.3276    no     no     435.76    no     no   794.3699
cp+ss+spe        655.7251   no   790.5898 |   672.8678    no     no     403.22    no     no   786.0520
cp+af+ss+spe     664.3382   no   790.6757 |   665.7212    no     no     410.37    no     no   758.6954
119ea0c: at the 11-step cap 0 of 12; beyond the 11-step window 0 of 12; beyond the 7-step window 8 of 12; at or above the 7-step cap 3 of 12
largest reported EFPD 940.5065, 135.58 EFPD below the 11-step window
F_ref of the 8 non-SPE reported designs: 2a4b439 801.1767 to 801.2140; 119ea0c 801.0974 to 801.2467
reported design records equal on both commits (every recorded field): ['cp+spe', 'cp+af+spe']
```

### Cell 10: presets, seed 0, toybwr 2.0.0 against 119ea0c

Code (driver step 7; the script is M3.2's, Cell 5 shows its change):

```bash
M32_OUT=proto_out32b python3 proto/m32_cross_version.py --jobs 2
```

Output (`proto_out32b/cross_version.txt`):

```text
run reference on toybwr 200: exit 0, 69 s
run reference on toybwr 210: exit 0, 67 s
run cpga      on toybwr 200: exit 0, 97 s
run cpga      on toybwr 210: exit 0, 99 s
run afga      on toybwr 200: exit 0, 68 s
run afga      on toybwr 210: exit 0, 67 s
run ssga      on toybwr 200: exit 0, 56 s
run ssga      on toybwr 210: exit 0, 58 s
run specpga   on toybwr 200: exit 0, 104 s
run specpga   on toybwr 210: exit 0, 103 s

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

### Cell 11: the driver

Code (`proto/m32b_rerun_all.sh`):

```bash
#!/usr/bin/env bash
# Clean rerun of every M3.2b calculation on toybwr 119ea0c (build/calcs/fuel_selection_window11.md).
# Run from the worktree root /home/user/gatool-proto/m3.2b, in two chunks of under an hour each:
#   nohup bash proto/m32b_rerun_all.sh A > m32b_rerun_A.log 2>&1 &     # removes proto_out32b first
#   nohup bash proto/m32b_rerun_all.sh B > m32b_rerun_B.log 2>&1 &     # after A has finished
# Uses at most 2 worker processes.  Writes proto_out32b/.  toybwr: the worktree's link to the read-only
# 119ea0c checkout; proto/tb200/toybwr (2.0.0) only through proto/with_toybwr.py.
set -euo pipefail
export PYTHONPATH="$PWD" PYTHONDONTWRITEBYTECODE=1 M32_OUT=proto_out32b
chunk="${1:?give the chunk: A or B}"
if [ "$chunk" = A ]; then
  rm -rf proto_out32b
  mkdir -p proto_out32b/logs
  echo "== 0. toybwr versions"
  git -C "$(readlink -f toybwr)/.." rev-parse HEAD | tee proto_out32b/toybwr_210_commit.txt
  git -C "$(readlink -f toybwr)/.." status --porcelain | tee -a proto_out32b/toybwr_210_commit.txt
  python3 -c "import toybwr; print('worktree toybwr', toybwr.__version__, toybwr.__file__)" | tee -a proto_out32b/toybwr_210_commit.txt
  python3 proto/with_toybwr.py proto/tb200 toybwr --version | tee -a proto_out32b/toybwr_210_commit.txt
  echo "== 1. window, cap and evaluation time per problem"
  python3 proto/m32b_window.py | tee proto_out32b/window.txt
  echo "== 1b. the computed cap against toybwr's own cap"
  python3 proto/m32b_cap_check.py | tee proto_out32b/cap_check.txt
  echo "== 2. search for a fixed step or state count"
  bash proto/m32b_step_search.sh > proto_out32b/step_search.txt
  echo "== 3. the 12 combinations, short, subsets S1 and S2"
  python3 proto/m32_selection_runs.py --mode short --subset S1 --jobs 2 > proto_out32b/logs/sel_short_S1.log
  python3 proto/m32_selection_runs.py --mode short --subset S2 --jobs 2 > proto_out32b/logs/sel_short_S2.log
  echo "== 4. generation-0 cap shares"
  python3 proto/m32_cap_share.py | tee proto_out32b/cap_share.txt
  echo "== 5. the 12 combinations, full length, subset S1"
  python3 proto/m32_selection_runs.py --mode full --subset S1 --jobs 2 > proto_out32b/logs/sel_full_S1.log
  echo "== chunk A done"
elif [ "$chunk" = B ]; then
  test -f proto_out32b/sel_full_S1.json
  echo "== 6. the 12 combinations, full length, subset S2"
  python3 proto/m32_selection_runs.py --mode full --subset S2 --jobs 2 > proto_out32b/logs/sel_full_S2.log
  echo "== 7. presets, seed 0, toybwr 2.0.0 against 2.1.0 (119ea0c)"
  python3 proto/m32_cross_version.py --jobs 2 > proto_out32b/logs/cross_version.log || echo "cross-version: exit $?"
  echo "== 8. reported-design cap shares (all runs)"
  python3 proto/m32_cap_share.py --reported | tee proto_out32b/cap_share_reported.txt
  echo "== 9. reported designs, 2a4b439 against 119ea0c"
  python3 proto/m32b_compare.py | tee proto_out32b/compare_7_11.txt
  git -C "$(readlink -f toybwr)/.." status --porcelain | tee proto_out32b/toybwr_status_after.txt
  echo "== chunk B done"
else
  echo "unknown chunk $chunk" >&2; exit 2
fi
```

Output: the driver logs `proto_out32b/logs/m32b_rerun_A.log` and `m32b_rerun_B.log` (they repeat the outputs above). Chunk A ended with `== chunk A done`, chunk B with `== chunk B done`; neither printed an error or a `cross-version: exit` line.

## 7. Results

**toybwr commit.** All 2.1.0 results are from `119ea0ce2b52ed735d0668416a888fe7e8ec86c7`. The checkout's `git status` is clean before and after the runs (Cell 1).

**Window and cap, 240 core (Cells 2 and 3).**

| Problem | Fresh types | Candidates | `n_steps` | States | Window (EFPD) | Cap (EFPD) |
|---|---|---|---|---|---|---|
| default | A, B | 78 | 7 | 8 | 684.7826 | 880.4348 |
| `["A", "B"]` | A, B | 108 | 7 | 8 | 684.7826 | 880.4348 |
| S1 | 20 | 648 | 11 | 12 | 1076.0870 | 1271.7391 |
| S2 | 12 | 408 | 11 | 12 | 1076.0870 | 1271.7391 |

`dE` is 2.5 GWd/t and `efpd_per_gwdt` 39.130435 on all four. The values match the release notes (12 checks pass). The computed cap equals toybwr's own: on AB, S1 and S2 the largest random-key `L_efpd` is the computed cap to within 0.00e+00 EFPD. The default problem has no random-key loading at the cap (largest 675.93 EFPD).

Of the 200 random-key loadings per problem, 0 (default), 31 (AB, 15.5 %), 200 (S1, 100 %) and 117 (S2, 58.5 %) are at the cap. These loadings are mostly fresh fuel, so they show what an unguided loading of a selection can reach, not what the GA loads.

**Generation 0, 300 loadings per row, last-cycle EFPD (Cell 6).**

| Problem, genome | At cap, 119ea0c | Beyond window, 119ea0c | Mean / max EFPD, 119ea0c | At cap, 2a4b439 | Beyond window, 2a4b439 |
|---|---|---|---|---|---|
| default, ref | 0 % | 0 % | 466.84 / 663.24 | 0 % | 0 % |
| default, CP | 0 % | 1.0 % (3) | 523.65 / 734.03 | 0 % | 1.0 % |
| S1, ref | **0 %** | **0 %** | 862.89 / 1005.86 | 92.0 % (276) | 100 % |
| S1, CP | **0 %** | **0 %** | 899.97 / 1034.75 | 99.3 % (298) | 100 % |
| S2, ref | **0 %** | **0 %** | 684.11 / 857.65 | 2.3 % (7) | 38.0 % (114) |
| S2, CP | **0 %** | **0 %** | 734.73 / 883.11 | 7.7 % (23) | 84.7 % (254) |

No cycle of any generation-0 loading is at the cap on 119ea0c (0 of 2400 ref cycles, 0 of 2100 CP cycles, per problem). The largest generation-0 EFPD under a selection is 1034.75 (S1, CP), 41.34 EFPD below the 11-step window.

**Full-length runs, seed 0, reported designs (Cells 7 and 9).** All 24 runs exit 0 and pass every check. EFPD is the reported design's last-cycle EFPD.

| Combination | S1 EFPD | S1 F_ref | S1 at 2a4b439 (EFPD / F_ref) | S2 EFPD | S2 F_ref | S2 at 2a4b439 (EFPD / F_ref) |
|---|---|---|---|---|---|---|
| `ref` | 914.3187 | 801.2442 | 880.4348 cap / 801.2195 | 884.2522 | 801.1826 | 880.4348 cap / 801.2140 |
| `cp` | 845.3972 | 801.1458 | 880.4348 cap / 801.2120 | 851.8422 | 801.1500 | 880.4348 cap / 801.2086 |
| `af` | 840.7397 | 801.1396 | 880.4348 cap / 801.2130 | 894.0131 | 801.1773 | 880.4348 cap / 801.1767 |
| `ss` | 890.9007 | 801.2229 | 880.4348 cap / 801.2186 | 940.5065 | 801.2467 | 880.4348 cap / 801.2065 |
| `cp+spe` | 804.3235 | 373.0940 | 880.4348 cap / 357.0692 | 627.7018 | 796.4698 | 627.7018 / 796.4698 |
| `cp+af` | 825.7064 | 801.1118 | 880.4348 cap / 801.2087 | 817.8169 | 801.0974 | 880.4348 cap / 801.1984 |
| `cp+ss` | 866.3125 | 801.1805 | 880.4348 cap / 801.1994 | 872.7054 | 801.1800 | 880.4348 cap / 801.2003 |
| `af+ss` | 867.8371 | 801.1900 | 880.4348 cap / 801.2160 | 850.1665 | 801.1390 | 880.4348 cap / 801.1802 |
| `cp+af+ss` | 839.7102 | 801.1415 | 880.4348 cap / 801.2126 | 847.2364 | 801.1384 | 880.4348 cap / 801.2136 |
| `cp+af+spe` | 781.6698 | 478.8294 | 834.3904 / 478.9144 | 640.3276 | 794.3699 | 640.3276 / 794.3699 |
| `cp+ss+spe` | 788.4191 | 481.5760 | 822.7274 / 542.0787 | 672.8678 | 786.0520 | 655.7251 / 790.5898 |
| `cp+af+ss+spe` | 773.9528 | 597.5991 | 831.3790 / 614.0374 | 665.7212 | 758.6954 | 664.3382 / 790.6757 |

| Count (of 12) | S1, 119ea0c | S1, 2a4b439 | S2, 119ea0c | S2, 2a4b439 |
|---|---|---|---|---|
| Reported design at the cap | **0** | 9 | **0** | 8 |
| Reported design beyond the window | **0** | 12 | **0** | 8 |
| Fittest design at the cap | 0 | 9 | 0 | 8 |
| Any of the 8 cycles of the reported design at the cap | 0 | — | 0 | — |
| Reported EFPD at or above the old 7-step cap (880.43) | 2 (`ref`, `ss`) | — | 3 (`ref`, `af`, `ss`) | — |
| Reported EFPD beyond the old 7-step window (684.78) | 12 | — | 8 | — |

- The largest reported EFPD is 914.3187 on S1 (`ref`, 161.77 EFPD below the 11-step window) and 940.5065 on S2 (`ss`, 135.58 EFPD below it).
- The reported designs now differ in EFPD. The 8 non-SPE designs have EFPD 825.71 to 914.32 and F_ref 801.1118 to 801.2442 on S1, and EFPD 817.82 to 940.51 and F_ref 801.0974 to 801.2467 on S2. At 2a4b439 the same designs all had EFPD 880.4348 and F_ref 801.1994 to 801.2195 (S1) and 801.1767 to 801.2140 (S2).
- 5 of the 24 reported designs have EFPD at or above the old cap of 880.43 EFPD, so the 7-step window was binding for them.
- The S1 `cp+spe` design is still heavily penalized (F_ref 373.09; 357.07 at 2a4b439), but its EFPD of 804.32 is no longer at the cap.
- The S2 `cp+spe` and `cp+af+spe` reported designs are equal on both commits in every recorded field. Their EFPD (627.70 and 640.33) is inside the 7-step window, so the longer window does not change them.

**Short runs (Cells 7 and 8).** The 12 short S1 combinations exit 0 and pass every run-file check: the S1 identifier `bwr-toy-2.1.0+data.2516412fdf24.types.6a352d9af89a`, valid reported and fittest loadings, one fresh count per model type and none outside S1, only S1 types fresh in the last cycle, 12 depletion states in `pbpr_states` (reported and fittest), and for the 8 CP combinations two gene arrays, every fresh location written back to a menu row, and the decoded design equal to the snap of the gene. 0 failed checks. All 20 S1 types appear fresh in some reported design. The 12 short S2 combinations also pass (12 of 12; 12 types used). No short-run reported or fittest design is at the cap or beyond the window (largest reported EFPD 795.13 on S1, 741.16 on S2).

**Cross-version, default problem, seed 0 (Cell 10).** Each of the five presets is bit-identical on 2.0.0 and 119ea0c, apart from the identifier and the two fields gatool derives from it:

| Preset | Run-file leaves | Fields that differ | Seed-0 fittest F_ref / EFPD / fresh A, B |
|---|---|---|---|
| reference | 2902 | `model_version`, `verified` (True on 2.0.0, False on 2.1.0), `warnings` (W1 on 2.1.0 only), `time_s`, `config.run.out` | 798.8355 / 429.21 / 10, 10 |
| cpga | 3903 | the same five | 799.1637 / 511.38 / 11, 10 |
| afga | 2902 | the same five | 798.8346 / 431.21 / 9, 11 |
| ssga | 3284 | the same five | 799.8009 / 520.77 / 14, 6 |
| specpga | 4059 | the same five | 800.1082 / 824.71 / 22, 0 |

The summaries differ in the same fields plus the wall-time statistics. These are the same values as on 2a4b439 (CALC-M3.2-FUEL-SELECTION, Section 7). No preset's seed-0 design is at the 880.43 EFPD cap; one is beyond the window (specpga, 824.71 EFPD), as on 2a4b439.

**Evaluation time, S1 and S2 against the default problem and against AB.** toybwr rows: median over the five quiet runs of Cell 2, with the range over the runs in brackets. Each run's value is itself a median over 5 interleaved rounds.

| Measure | S1 / default | S2 / default | S1 / AB | S2 / AB | AB / default |
|---|---|---|---|---|---|
| toybwr `evaluate_loading`, 1 loading (30 calls per round) | 1.23 (1.11 to 1.27) | 1.26 (1.11 to 1.39) | 1.18 (1.12 to 1.25) | 1.23 (1.18 to 1.28) | 0.99 (0.94 to 1.13) |
| toybwr `evaluate_loading`, 75 loadings (5 calls per round) | 1.19 (1.15 to 1.31) | 1.24 (1.18 to 1.34) | 1.15 (0.98 to 1.29) | 1.17 (1.00 to 1.33) | 1.09 (0.89 to 1.20) |

| Measure (Cell 6, one run, not repeated) | default | S1 | S2 | S1 / default | S2 / default |
|---|---|---|---|---|---|
| gatool generation 0, ref genome, 300 loadings, 8 cycles (s) | 4.2 | 6.4 | 5.6 | 1.52 | 1.33 |
| gatool generation 0, CP, 300 loadings, 8 cycles (s) | 3.6 | 5.5 | 4.8 | 1.53 | 1.33 |

One evaluation under S1 or S2 takes about 1.2 times as long as on the default problem in toybwr (11 steps against 7). Single runs scatter more widely: over eleven quiet runs (my five and QA's six, F-0061) one run gave about 0.9 to 2.0 against the default problem, so the figure is the median over several runs, not one run (QA's six runs: medians 1.13 to 1.27). AB, the same size of problem as default, times the same as default within the noise (0.89 to 1.20 in my five runs; 0.74 to 1.02 for one loading in QA's six), and S1 and S2 against AB give about the same ratios (one batch-75 run gave 0.98 and 1.00). In gatool's generation-0 evaluation the ratio was about 1.5 (S1) and 1.3 (S2) in the one run of Cell 6; I did not repeat that measurement, so I give it as an indication only. The generation-0 ratio also contains other differences between the problems (more fresh candidates, a different loading mix), not only the longer window. The better evidence for the cost of a whole run is the full-run wall time, which does not depend on one timing: the full-length S1 runs took 647 s wall time for the 12 combinations on 2 workers (2a4b439: 692 s; S2: 649 s, 2a4b439: 685 s; QA's rerun 678 s for each), so the longer window did not lengthen the full runs measurably.

**Fixed step-count search (Cell 4).** No fixed step or state count in `gatool/` or the ssga modules it calls. Every window-related hit reads `n_steps`, `dE` or `n_lim` from the model or its result. So I raised no F-0041 and changed no product code.

**Sanity checks.**
- 12 of 12 window checks pass (Cell 2), and the computed cap equals toybwr's own capped `L_efpd` (Cell 3).
- The default problem's numbers on 119ea0c are those of 2a4b439: the generation-0 rows (Cell 6) and the five presets (Cell 10) are equal.
- Every result of this rerun equals the earlier run committed at `759549b`, apart from wall times, the timing columns and the `git_commit` field of the run files.

## 8. Conclusions

- **F-0018's concern does not hold at 11 steps for UC-004's example (S1) or for S2.** On toybwr 119ea0c a selection of library types gets an 11-step window (1076.09 EFPD, cap 1271.74 EFPD).
  - Generation 0: 0 of 1200 loadings (S1 and S2, both genomes) are at the cap or beyond the window. At 2a4b439 92.0 % and 99.3 % of S1 loadings were at the cap.
  - Full-length runs: 0 of 24 reported designs are at the cap or beyond the window. At 2a4b439 it was 9 of 12 on S1 and 8 of 12 on S2 at the cap.
  - The largest reported EFPD is 135.58 EFPD below the 11-step window, so the margin is large.
- **The EFPD term of F has a gradient again under a selection.** The 16 non-SPE reported designs spread over 817.82 to 940.51 EFPD instead of all sitting at 880.4348. 5 of 24 have EFPD at or above the old 7-step cap, so the 7-step window was binding at 2a4b439.
- **The tool needed no change.** It follows the model's window. No fixed step or state count was found, and 48 runs under S1 and S2 pass with 12 states. This is option 1 of F-0018's Expected.
- **The default problem is unchanged.** It keeps 7 steps, and the five presets are bit-identical on 2.0.0 and 119ea0c apart from the identifier fields.
- **The cap is not gone.** toybwr's random-key loadings reach the 11-step cap under S1 (200 of 200) and S2 (117 of 200), and `["A", "B"]` keeps the 7-step cap (31 of 200 at the cap). Broader selections or larger cores may reach it with GA loadings too. So the cap flags and counts of the F-0002 resolution are still needed. The meaning of a capped EFPD is as F-0038 states.
- **Cost:** about 1.2 times the toybwr evaluation time per loading under S1 or S2 (five runs of 5 interleaved rounds: medians 1.19 to 1.26 against the default problem; single runs about 0.9 to 2.0 over eleven quiet runs, F-0061, so the figure is a median over several runs); about 1.5 times in gatool's generation 0 (one run, an indication only); no measurable change in full-run wall time. No budget depends on the per-evaluation figure (M4.4 and M4.5 run no selection).

## 9. How to reproduce

Environment: Linux, Python 3.13.18, numpy 2.5.3; 4 cores, at most 2 worker processes. No Jupyter.

```bash
$ git -C /home/user/GeneticAlgorithms worktree add --detach /home/user/gatool-proto/toybwr-2.1.0-119ea0c 119ea0c   # once
$ cd /home/user/gatool-proto/m3.2b       # branch proto/m3.2b (local, not pushed); scripts at 759549b, outputs at a3bea73
$ nohup bash proto/m32b_rerun_all.sh A > /tmp/m32b_rerun_A.log 2>&1 &    # about 12 min; removes and rewrites proto_out32b
$ nohup bash proto/m32b_rerun_all.sh B > /tmp/m32b_rerun_B.log 2>&1 &    # after A prints "== chunk A done"; about 18 min
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 - < cell8.py           # Cell 8, saved from this notebook
$ for i in 1 2 3 4 5; do PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 proto/m32b_window.py > /tmp/window_run$i.txt; done   # Cell 2 timing, about 40 s each, on a quiet machine
$ python3 - /tmp/window_run[1-5].txt < spread.py                         # the spread table of Cell 2
```

The worktree's `toybwr` link is absolute, so the 119ea0c checkout must be at `/home/user/gatool-proto/toybwr-2.1.0-119ea0c`. Chunk B needs the 2.0.0 package at `proto/tb200/toybwr` and M3.2's `proto_out32/sel_full_S1.json` and `sel_full_S2.json` (committed on the branch). Do not edit the driver while it runs.

Expected: `0 failed checks` in `proto_out32b/window.txt` and `cap_check.txt`; `passed 12 of 12` at the end of each `proto_out32b/sel_*.txt`; the shares above in `cap_share.txt` and `cap_share_reported.txt`; `RESULT: every preset bit-identical across versions apart from the expected fields` in `cross_version.txt`; and `0 failed checks` from Cell 8. Generation 0 and the runs are deterministic for the same code and seeds. Wall times, the timing columns and the `git_commit` field of the run files will differ. The Cell 2 ratios will differ from run to run: on a quiet machine a single run can give S1 and S2 anywhere from about 0.9 to 2.0 against the default problem (eleven quiet runs, F-0061), so compare the median over several runs, which was about 1.1 to 1.3, with the headline of about 1.2; on a loaded machine they scatter more. After the run, `git status` in the worktree shows only those differences, and the toybwr checkout's `git status --porcelain` is empty.
