"""C-1 at M5: the run matrix and the S§9.2 checks, recomputed from the committed run files (TEST-PLAN-001 v5,
Section 8.1, C-1.0 to C-1.5; procedure P-5).  Read only: it reads the run folders and never writes to them.

Usage (from anywhere; the BLAS thread variables are set to 1 here):
    python3 tests/gatool/check_s92.py <results/gatool folder> <out.json> [--notebook run_matrix.md]
                                      [--workers N] [--cores 560,764] [--limit K]

What it does, in order:
  * Puts its own checkout's root (two folders above this file) first on ``sys.path`` and prints
    ``gatool.__file__`` and ``toybwr.__file__``, so the code under test is that checkout's.
  * C-1.0 (cores 240, 560, 764; the 12 valid combinations): counts the run files of
    ``<results>/<core>/<variant>/``; reads each file's seed from its name, its ``seed`` field and its history
    (generations 0 to ``ga.n_gen``), never from ``config.run.seeds`` (F-0141, closed); requires the seed state
    "complete" (``gatool.settings.seed_state``), ``git_commit`` = the M4.5 commit exactly (no ``-dirty``),
    the core's frozen identifier, a stored ``config_hash`` equal to the hash of the stored configuration, and
    no error or temporary file; checks one identifier per table and that each core's compare table
    (``<results>/<core>/comparison/comparison.txt``) shows the extrapolation count of every combination equal to
    the run files' count.  Chunk times are not in the run files (BN-M4.5): the per-seed ``time_s`` is printed.
  * C-1.1 and C-1.2 (cores 560 and 764): for each reported design, the genome plug-in is built from the run
    file's resolved configuration on the core's frozen default model (``gatool.fuel.build_models``,
    ``gatool.fom.make_fitness``; ``gatool.genomes.RefGenome`` or ``CPGenome`` with ``spe`` as in the run), once at
    the run's ``ga.n_cycles`` and once with only ``ga.n_cycles`` = 24.  g is rebuilt from ``reported.genome`` as
    T§9.1 v9 part 1 says: ``ssga.reference_ga.Genome(batch3, ftype, perm1, perm2)``; or, for the CP genome,
    g = ``ssga.cpga.Genome(dr, dth, fresh[a], fresh[b], dmax)``, ``g.dec = ssga.cpga.decode(comp.cl, g)`` and
    ``g.dec["converged"]`` = the reported design's ``express_converged`` (F-0154, F-0167; never expressed again).
    One ``report(g)`` call per cycle count gives the checker's record (part 1: ``invalid_reasons`` empty, and
    ``valid`` and ``invalid_reasons`` equal to the stored fields) and the design evaluated alone (part 2:
    consistency = F_ref and EFPD equal to the run file's exactly; settled = |dF| < 0.01 and |dEFPD| < 2).
  * C-1.3 and C-1.5 read the history (``F_ref_of_best`` at the last generation and at generation 0, S-Table 17's
    quantity); C-1.4 evaluates the core's reference pattern through the default fitness, as it is and with its
    cycle length at the window end, and compares it with M3.4b Cell R1's figures (to 0.01 EFPD).
  * Prints C-1.0's counts, then per core the lines of parts 1 to 5 in ``run_matrix``'s layout (Section 7.5),
    the S§9.2 verdict per combination and core, and for each cell that part 2 or 3 does not pass the record
    "not met; recorded as Pete decided (decision 20; F-0155 to F-0158, closed)" with the finding that covers it
    (TEST-PLAN-001 v5 Section 8.1 pass rule item 2).
  * With ``--notebook``, compares every printed line of parts 1 to 5 and of the verdict table with the same
    line of the notebook's Section 7.5, number by number at the notebook's digits (P-5 step 4).

Writes ``<out.json>`` (every per-seed figure) and ``<out.json>.md`` (the printed tables).  ``--cores`` and
``--limit`` (seeds per combination) restrict parts 1 to 5 for a quick dry run; the pass verdict then covers
only what ran.  Exit code: 0 when Section 8.1's pass rule item 1 holds for what was checked (C-1.0 passes,
part 1 passes, every seed consistent, every failing part 2 or 3 cell covered by one of F-0155 to F-0158, and,
with ``--notebook``, every compared line equal), 1 otherwise, 2 on a usage error.
Raises: OSError or KeyError on a missing or malformed run file (itself a C-1.0 defect).
"""
import argparse
import copy
import glob
import json
import os
import re
import statistics as st
import sys
from multiprocessing import get_context

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):    # one BLAS thread (T§3.6)
    os.environ.setdefault(_v, "1")

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
M45 = "73bf5bc96c2fc9827e382d15fbe3c0326798d35d"           # the M4.5 commit (BN-M4.4 addendum)
FROZEN = {240: "bwr-toy-2.2.0+data.ad4809074f80",           # BN-M4.4 step 1
          560: "bwr-toy-2.2.0+data.dcbc85aa4eff",
          764: "bwr-toy-2.2.0+data.8493e4f321f0"}
VALID = ["ref", "cp", "af", "ss", "cp+spe", "cp+af", "cp+ss", "af+ss", "cp+af+ss", "cp+af+spe", "cp+ss+spe",
         "cp+af+ss+spe"]                                     # S-Table 2 rows 1 to 12 (the driver's block order)
SEEDS = list(range(10))
TOL_F, TOL_EFPD, LONG = 0.01, 2.0, 24                       # T§9.1 part 2 (TOL_F, TOL_EFPD); 24 cycles
CELL_R1 = {560: (1081.68, 396.90), 764: (1146.28, 461.49)}  # M3.4b Cell R1: L_efpd, EFPD past the window
BINS = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 6)]
# Which closed finding covers a failing cell (F-0155 to F-0158, closed on decision #20): (part, core) ->
# (finding, combinations it lists).
COVER = {(2, 560): ("F-0155", set(VALID)), (2, 764): ("F-0156", set(VALID)),
         (3, 560): ("F-0157", set(VALID)), (3, 764): ("F-0158", {"af", "cp+af"})}
DECIDED = "not met; recorded as Pete decided (decision 20; F-0155 to F-0158, closed)"


def setup():
    """Put this checkout first on sys.path; import gatool before numpy; check toybwr is this checkout's.

    Returns:
        (gatool.__file__, toybwr.__file__).
    Raises:
        AssertionError if toybwr is imported from anywhere else (not a frozen setup, T§8 item 1).
    """
    if sys.path[:1] != [ROOT]:
        sys.path.insert(0, ROOT)
    import gatool
    import toybwr
    assert os.path.dirname(os.path.abspath(toybwr.__file__)) == os.path.join(ROOT, "toybwr"), toybwr.__file__
    return gatool.__file__, toybwr.__file__


def seeds_in(folder):
    """Seeds of a run folder from the file names ``run_seed<k>.json`` (sorted)."""
    return sorted(int(re.fullmatch(r"run_seed(\d+)\.json", os.path.basename(p)).group(1))
                  for p in glob.glob(os.path.join(glob.escape(folder), "run_seed*.json")))


# ------------------------------------------------------------------------------------------------ C-1.0
def compare_counts(path):
    """Per-configuration extrapolation counts from a compare table: {label: (n, of)}; {} if the file is missing."""
    if not os.path.exists(path):
        return {}
    out, on = {}, False
    for ln in open(path).read().splitlines():
        if ln.startswith("Reported designs with a cycle length extrapolated"):
            on = True
            continue
        if on:
            m = re.match(r"\s+(\S+)\s.*?(\d+|n/a) of (\d+)\s*$", ln)
            if not m:
                break
            out[m.group(1)] = (m.group(2), int(m.group(3)))
    return out


def c10(results):
    """C-1.0 for the 12 combinations on 240, 560 and 764.  Returns (record dict, ok)."""
    from gatool.settings import config_hash, seed_state
    rec, ok = {}, True
    for core in (240, 560, 764):
        rows, ids = [], set()
        cmp_counts = compare_counts(os.path.join(results, str(core), "comparison", "comparison.txt"))
        for v in VALID:
            od = os.path.join(results, str(core), v)
            ks = seeds_in(od)
            bad, n_ext, times = [], 0, []
            stray = sorted(os.path.basename(p) for p in glob.glob(os.path.join(glob.escape(od), "*"))
                           if p.endswith(".error.txt") or p.endswith(".tmp"))
            for k in ks:
                with open(os.path.join(od, f"run_seed{k}.json")) as f:
                    r = json.load(f)
                h, mv = r["config_hash"], r["model_version"]
                ids.add(mv)
                checks = dict(seed_field=r["seed"] == k,
                              history=[x["gen"] for x in r["history"]] == list(range(r["config"]["ga"]["n_gen"] + 1)),
                              state=seed_state(od, k, h, mv) == "complete",
                              commit=r["git_commit"] == M45,
                              identifier=mv == FROZEN[core],
                              hash=config_hash(r["config"]) == h,
                              variant=r["variant"] == v)
                bad += [f"seed {k}: {c}" for c, good in checks.items() if not good]
                n_ext += bool(r["reported"]["efpd_extrapolated"])
                times.append(r["time_s"])
            shown = cmp_counts.get(v)
            cmp_ok = shown is not None and shown == (str(n_ext), len(ks))
            good = ks == SEEDS and not stray and not bad and cmp_ok
            ok &= good
            rows.append(dict(variant=v, n_files=len(ks), seeds=ks, stray=stray, bad=bad, n_extrapolated=n_ext,
                             compare_count=shown, compare_ok=cmp_ok,
                             time_mean_min=st.mean(times) / 60 if times else None, ok=good))
        one = len(ids) == 1
        ok &= one
        rec[core] = dict(rows=rows, identifiers=sorted(ids), one_identifier=one,
                         compare_table=bool(cmp_counts))
    return rec, ok


# ------------------------------------------------------------------------------------------------ parts 1 to 5
def plugin(cfg, m, n_cycles):
    """The run's genome plug-in on model m with only ``ga.n_cycles`` changed (T§9.1 part 2)."""
    from gatool.fom import make_fitness
    from gatool.genomes import CPGenome, RefGenome
    c = copy.deepcopy(cfg)
    c["ga"]["n_cycles"] = n_cycles
    toks = c["run"]["variant"].split("+")
    fit = make_fitness(c["fom"], m)
    if "cp" in toks:
        return CPGenome(m, c, fit, c["spe"] if "spe" in toks else None, None)
    return RefGenome(m, c, fit, None)


def rebuild(comp, rec):
    """g from the run file's reported genome, as T§9.1 v9 part 1 says (F-0154, F-0167).

    Args:
        comp: the genome plug-in (a CP plug-in has the layout ``cl``).
        rec: the run file's record.
    Returns:
        ``ssga.reference_ga.Genome`` or ``ssga.cpga.Genome`` (with ``dec``).
    Raises:
        KeyError on a missing genome field.
    """
    import numpy as np
    from ssga import cpga as C
    from ssga import reference_ga as R
    d = rec["reported"]["genome"]
    if hasattr(comp, "cl"):
        a, b = rec["config"]["fuel"]["gene"]["names"]
        g = C.Genome(np.array(d["dr"], float), np.array(d["dth"], float), np.array(d["fresh"][a], float),
                     np.array(d["fresh"][b], float), float(d["dmax"]))
        g.dec = C.decode(comp.cl, g)                    # the stored genome is already written back: no express
        g.dec["converged"] = bool(rec["reported"]["express_converged"])    # decode does not set it; report reads it
        return g
    return R.Genome(np.array(d["batch3"]), np.array(d["ftype"]), np.array(d["perm1"]), np.array(d["perm2"]))


def seed_row(path):
    """Parts 1, 2, 3 and 5 for one run file (runs in a worker process).  Returns its row (dict)."""
    setup()
    from gatool.fuel import build_models
    with open(path) as f:
        rec = json.load(f)
    cfg, rp = rec["config"], rec["reported"]
    m, _ = build_models(cfg)
    assert m.version == rec["model_version"]
    n = cfg["ga"]["n_cycles"]
    ev = {}
    for cyc in (n, LONG):
        comp = plugin(cfg, m, cyc)
        r_rec, res = comp.report(rebuild(comp, rec))
        ev[cyc] = dict(F=float(res["F_ref"]), E=float(res["L_efpd"]), resid=float(res["resid_max"]),
                       ext=bool(res["efpd_extrapolated"]), valid=bool(r_rec["valid"]),
                       reasons=list(r_rec["invalid_reasons"]), genome=r_rec["genome"] == rp["genome"],
                       map=r_rec.get("map") == rp.get("map"))
    a, b = ev[n], ev[LONG]
    h = rec["history"]
    return dict(variant=rec["variant"], seed=rec["seed"],
                valid=a["valid"] and not a["reasons"], reasons=a["reasons"],
                equal_stored=a["valid"] == rp["valid"] and a["reasons"] == rp["invalid_reasons"],
                valid24=b["valid"] and not b["reasons"], genome_same=a["genome"], map_same=a["map"],
                not_converged=rp.get("express_converged") is False,
                consistent=a["F"] == rp["F_ref"] and a["E"] == rp["L_efpd"],
                cons_dF=a["F"] - rp["F_ref"], cons_dE=a["E"] - rp["L_efpd"],
                F8=a["F"], F24=b["F"], E8=a["E"], E24=b["E"], dF=b["F"] - a["F"], dE=b["E"] - a["E"],
                r8=a["resid"], r24=b["resid"], x8=a["ext"], x24=b["ext"], x_stored=bool(rp["efpd_extrapolated"]),
                best_last=h[-1]["F_ref_of_best"], best_0=h[0]["F_ref_of_best"], maxpop_last=h[-1]["best_F_ref"],
                gen_first=h[0]["gen"], gen_last=h[-1]["gen"], n_gen=cfg["ga"]["n_gen"])


def reference_pattern(core):
    """C-1.3's bar and C-1.4's lines: the core's default reference pattern through the default fitness."""
    setup()
    import numpy as np
    from gatool.fom import make_fitness, window
    from gatool.settings import DEFAULTS
    from toybwr import ToyBWR
    from toybwr.model import core_data_path
    m = ToyBWR(core_data_path(core))
    r = m.evaluate_patterns(m.reference_pattern)
    fit = make_fitness(DEFAULTS["fom"], m)
    o, w = fit(m, r), window(m)
    o_end = fit(m, dict(r, L_efpd=np.full_like(r["L_efpd"], w)))     # cycle length at the window end only
    step = m.dE * m.efpd_per_gwdt
    L = float(r["L_efpd"][0])
    return dict(identifier=m.version, F_ref=float(o["F_ref"][0]), L_efpd=L, L_extrapolated=bool(r["L_extrapolated"][0]),
                L_extrap_efpd=float(r["L_extrap_efpd"][0]), window=w, past=L - w, step=step, steps=(L - w) / step,
                F_end=float(o_end["F_ref"][0]), f_eoc=float(o["f_eoc"][0]), f_eoc_end=float(o_end["f_eoc"][0]))


def sd(x):
    """Sample standard deviation (n - 1), as the summary, compare and ``run_matrix`` give it."""
    return st.stdev(x) if len(x) > 1 else 0.0


def tables(core, ref, by, nseeds):
    """The lines of parts 1 to 5 for one core, in ``run_matrix`` Section 7.5's layout.

    Returns:
        (list of lines, {variant: (part1 ok, part2 ok, part3 ok)}, {variant: part-1 consistency ok}).
    """
    L = [f"#### Core {core} ({ref['identifier']})", ""]
    b = next((f"{lo} to {hi}" for lo, hi in BINS if lo <= ref["steps"] < hi), "beyond 6")
    L.append("**Part 4, reference pattern.** F_ref {:.4f}; L_efpd {:.2f} EFPD; L_extrapolated {}; window_efpd {:.2f} "
             "EFPD; past the window {:.2f} EFPD (toybwr L_extrap_efpd {:.2f}; difference {:.1e}) = {:.2f} steps of "
             "{:.2f} EFPD, bin {} steps. At the window end its F_ref would be {:.4f} (f_eoc {:.4f} in place of {:.4f})."
             .format(ref["F_ref"], ref["L_efpd"], ref["L_extrapolated"], ref["window"], ref["past"],
                     ref["L_extrap_efpd"], ref["past"] - ref["L_extrap_efpd"], ref["steps"], ref["step"], b,
                     ref["F_end"], ref["f_eoc_end"], ref["f_eoc"]))
    L += ["", "**Part 1** | seeds checked | valid | equal to stored | left out (inconsistent) | genome record round trip"
          " | stored map round trip (CP) | decode not converged | valid over 24 cycles | Part 1"]
    p1, p2, p3, cons_ok = {}, {}, {}, {}
    for v in VALID:
        rs = [r for r in by[v] if r["consistent"]]
        out = [r for r in by[v] if not r["consistent"]]
        nv = sum(r["valid"] for r in rs)
        ne = sum(r["equal_stored"] for r in rs)
        p1[v] = nv == len(rs) == ne
        cons_ok[v] = not out
        tag = ("pass" if not out else "pass*") if p1[v] else "FAIL"
        cp = "cp" in v.split("+")
        L.append(f"| `{v}` | {len(rs)} | {nv} | {ne} | {', '.join(str(r['seed']) for r in out) or '-'} | "
                 f"{sum(r['genome_same'] for r in by[v])} | {sum(r['map_same'] for r in by[v]) if cp else '-'} | "
                 f"{sum(r['not_converged'] for r in by[v]) if cp else '-'} | {sum(r['valid24'] for r in by[v])} | {tag} |")
    bad = [(v, r["seed"], r["reasons"]) for v in VALID for r in by[v] if r["reasons"]]
    L += ["", "Invalid designs: " + ("none." if not bad else "; ".join(f"`{v}` seed {s}: {w}" for v, s, w in bad)), ""]
    L.append("**Part 2** | consistent (n of 10) | settled | largest |dF| | largest |dEFPD| | residual at 8 | at 24 | Part 2")
    for v in VALID:
        rs = [r for r in by[v] if r["consistent"]]
        nc, ns = len(rs), sum(abs(r["dF"]) < TOL_F and abs(r["dE"]) < TOL_EFPD for r in rs)
        p2[v] = nc == nseeds and ns == nseeds
        L.append(f"| `{v}` | {nc} | {ns} | {max(abs(r['dF']) for r in rs):.4f} | {max(abs(r['dE']) for r in rs):.2f}"
                 f" | {max(r['r8'] for r in rs):.4f} | {max(r['r24'] for r in rs):.4f} | {'pass' if p2[v] else 'FAIL'} |")
    allr = [r for v in VALID for r in by[v]]
    cons = [r for r in allr if r["consistent"]]
    big = max([max(abs(r["cons_dF"]), abs(r["cons_dE"])) for r in cons] or [0.0])
    incons = [r for r in allr if not r["consistent"]]
    L += ["", f"Consistent designs: {len(cons)} of {len(allr)}, each with F_ref and EFPD equal to the run file's "
          f"exactly (largest difference {big:.1e}). Inconsistent (left out): "
          + ("; ".join(f"`{r['variant']}` seed {r['seed']} (F_ref {r['cons_dF']:+.4f}, EFPD {r['cons_dE']:+.2f})"
                       for r in incons) or "none") + ".", ""]
    L.append("**Unsettled seeds** | Seed | dF | dEFPD | residual at 8 | at 24 | F_ref(8) | F_ref(24) | EFPD(8) | EFPD(24) | ext")
    for v in VALID:
        for r in by[v]:
            if not r["consistent"]:
                L.append(f"| `{v}` | {r['seed']} left out | - | - | - | - | - | - | - | - | - |")
            elif not (abs(r["dF"]) < TOL_F and abs(r["dE"]) < TOL_EFPD):
                mark = " ".join(x for x, f in (("x8", r["x8"]), ("x24", r["x24"])) if f) or "-"
                L.append(f"| `{v}` | {r['seed']} | {r['dF']:+.4f} | {r['dE']:+.2f} | {r['r8']:.4f} | {r['r24']:.4f} | "
                         f"{r['F8']:.4f} | {r['F24']:.4f} | {r['E8']:.1f} | {r['E24']:.1f} | {mark} |")
    bar = ref["F_ref"]
    L += ["", f"**Part 3** (bar {bar:.4f}) | mean best F_ref | SD | mean margin | lowest margin | seeds above | Part 3"
          " | above with best_F_ref"]
    for v in VALID:
        x = [r["best_last"] for r in by[v]]
        n_above = sum(a > bar for a in x)
        p3[v] = n_above == nseeds
        L.append(f"| `{v}` | {st.mean(x):.4f} | {sd(x):.4f} | {st.mean(x) - bar:+.4f} | {min(x) - bar:+.4f} | "
                 f"{n_above} | {'pass' if p3[v] else 'FAIL'} | {sum(r['maxpop_last'] > bar for r in by[v])} |")
    end = ref["F_end"]
    L += ["", f"**Part 4, per combination** (window-end F_ref {end:.4f}) | extrapolated (stored) | at 8 | at 24 | "
          "fails part 3 | mean clears | lowest clears"]
    for v in VALID:
        rs = by[v]
        x = [r["best_last"] for r in rs]
        line = (f"| `{v}` | {sum(r['x_stored'] for r in rs)} of {len(rs)} | {sum(r['x8'] for r in rs)} | "
                f"{sum(r['x24'] for r in rs)} | ")
        if p3[v]:
            line += "no | - | - |"
        else:
            line += (f"yes | {'yes' if st.mean(x) > end else 'no'} ({st.mean(x) - end:+.4f}) | "
                     f"{'yes' if min(x) > end else 'no'} ({min(x) - end:+.4f}) |")
        L.append(line)
    L += ["", "**Part 5** | mean best F_ref, gen 0 | gen last | mean improvement | SD | negative (seeds)"]
    for v in VALID:
        rs = by[v]
        imp = [r["best_last"] - r["best_0"] for r in rs]
        neg = [r["seed"] for r, d in zip(rs, imp) if d < 0]
        L.append(f"| `{v}` | {st.mean(r['best_0'] for r in rs):.4f} | {st.mean(r['best_last'] for r in rs):.4f} | "
                 f"{st.mean(imp):+.4f} | {sd(imp):.4f} | {', '.join(map(str, neg)) or 'none'} |")
    L.append("")
    return L, {v: (p1[v], p2[v], p3[v]) for v in VALID}, cons_ok


# ------------------------------------------------------------------------------------------------ notebook
def notebook_rows(path):
    """The lines of the notebook's Section 7.5 that ``tables`` also prints, keyed by (core, part, combination).

    Returns:
        {(core, section, first cell): [cells]} for table rows, and {(core, "ref"): text} for the reference
        pattern line; sections are "p1", "p2", "unsettled", "p3", "p4", "p5" in the notebook's order per core
        (a section starts at each table header), and "verdict" for the verdict table.
    """
    text = open(path).read()
    sec = text[text.index("### 7.5"):text.index("### 7.6")]
    out, core, part, n_hdr = {}, None, None, 0
    order = ["p1", "p2", "unsettled", "p3", "p4", "p5"]
    for ln in sec.splitlines():
        m = re.match(r"#### Core (\d+)", ln)
        if m:
            core, n_hdr = int(m.group(1)), 0
            continue
        if ln.startswith("#### S§9.2 verdict"):
            core, part = "verdict", "verdict"
            continue
        if ln.startswith("**Part 4, reference pattern.**"):
            out[(core, "ref")] = ln
            continue
        if ln.startswith("| Combination"):
            if core != "verdict":
                part = order[n_hdr]
                n_hdr += 1
            continue
        if ln.startswith("|---"):
            continue
        if ln.startswith("| `"):
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            key = (core, part, cells[0] + (f" {cells[1]}" if part == "unsettled" else ""))
            out[key] = cells
        if ln.startswith("Consistent designs:") or ln.startswith("Invalid designs:"):
            out[(core, ln.split(":")[0])] = ln
    return out


def my_rows(lines_by_core, verdict_lines):
    """Same keys as ``notebook_rows`` for this script's lines."""
    out = {}
    order = ["p1", "p2", "unsettled", "p3", "p4", "p5"]
    for core, lines in lines_by_core.items():
        n_hdr, part = 0, None
        for ln in lines:
            if ln.startswith("**Part 4, reference pattern.**"):
                out[(core, "ref")] = ln
            elif ln.startswith("**Part") or ln.startswith("**Unsettled"):
                part = order[n_hdr]
                n_hdr += 1
            elif ln.startswith("| `"):
                cells = [c.strip() for c in ln.strip().strip("|").split("|")]
                out[(core, part, cells[0] + (f" {cells[1]}" if part == "unsettled" else ""))] = cells
            elif ln.startswith("Consistent designs:") or ln.startswith("Invalid designs:"):
                out[(core, ln.split(":")[0])] = ln
    for ln in verdict_lines:
        if ln.startswith("| `"):
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            out[("verdict", "verdict", cells[0])] = cells
    return out


def compare_notebook(mine, nb, cores):
    """Every key of ``mine`` against the notebook.  Returns the list of differences (text)."""
    diffs = []
    for k, v in mine.items():
        if k[0] not in cores and k[0] != "verdict":
            continue
        if k not in nb:
            diffs.append(f"{k}: not in the notebook")
        elif nb[k] != v:
            diffs.append(f"{k}: notebook {nb[k]} | mine {v}")
    for k in nb:
        if (k[0] in cores or (k[0] == "verdict" and len(cores) == 2)) and k not in mine:
            diffs.append(f"{k}: in the notebook, not printed here")
    return diffs


# ------------------------------------------------------------------------------------------------ main
def main(argv=None):
    """Parse the arguments, run C-1.0 to C-1.5, print and write the record.  Returns the exit code."""
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("results", help="the results/gatool folder (read only)")
    ap.add_argument("out", help="output JSON record (outside the run folders)")
    ap.add_argument("--notebook", help="run_matrix.md to compare with (Section 7.5)")
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--cores", default="560,764")
    ap.add_argument("--limit", type=int, default=10, help="seeds per combination for parts 1 to 5 (dry run)")
    a = ap.parse_args(argv)
    results = os.path.abspath(a.results)
    if os.path.abspath(a.out).startswith(results + os.sep):
        print("error: the output must not be inside the run folders", file=sys.stderr)
        return 2
    gf, tf = setup()
    print(f"gatool: {gf}\ntoybwr: {tf}\nresults: {results}")
    cores = [int(c) for c in a.cores.split(",") if c]
    rec10, ok10 = c10(results)
    print("\nC-1.0 (12 combinations x seeds 0 to 9 on 240, 560, 764)")
    n_files = 0
    for core, b in rec10.items():
        print(f"core {core}: identifiers {b['identifiers']} (one per table: {b['one_identifier']}); compare table "
              f"{'found' if b['compare_table'] else 'MISSING'}")
        for r in b["rows"]:
            n_files += r["n_files"]
            print(f"  {r['variant']:14s} files {r['n_files']:2d}  extrapolated {r['n_extrapolated']:2d}  compare "
                  f"{r['compare_count']}  min/seed {r['time_mean_min'] or 0:6.2f}  {'OK' if r['ok'] else 'FAIL'}"
                  + "".join(f"\n      {x}" for x in r["bad"] + r["stray"]))
    print(f"C-1.0: {n_files} run files; {'pass' if ok10 else 'FAIL'}")

    files = [os.path.join(results, str(c), v, f"run_seed{k}.json") for c in cores for v in VALID
             for k in seeds_in(os.path.join(results, str(c), v))[:a.limit]]
    with get_context("spawn").Pool(a.workers) as pool:
        rows = []
        for i, r in enumerate(pool.imap(seed_row, files)):
            rows.append(r)
            print(f"{i + 1}/{len(files)} {files[i].split(os.sep)[-3]} {r['variant']} seed {r['seed']}: valid {r['valid']} "
                  f"consistent {r['consistent']} dF {r['dF']:+.4f} dEFPD {r['dE']:+.2f}", flush=True)
    refs = {c: reference_pattern(c) for c in cores}
    lines_by_core, verdicts, cons_all, ok = {}, {}, True, ok10
    nseeds = min(a.limit, 10)
    findings = []
    for c in cores:
        by = {v: sorted([r for r, f in zip(rows, files) if r["variant"] == v and f.split(os.sep)[-3] == str(c)],
                        key=lambda r: r["seed"]) for v in VALID}
        for v in VALID:
            assert all(r["gen_first"] == 0 and r["gen_last"] == r["n_gen"] for r in by[v]), (c, v)   # C-1.5
        lines, verdicts[c], cons = tables(c, refs[c], by, nseeds)
        lines_by_core[c] = lines
        cons_all &= all(cons.values())
        exp_L, exp_past = CELL_R1[c]
        if abs(refs[c]["L_efpd"] - exp_L) > 0.01 or abs(refs[c]["past"] - exp_past) > 0.01 or \
                abs(refs[c]["past"] - refs[c]["L_extrap_efpd"]) > 1e-6:
            findings.append(f"C-1.4 core {c}: reference pattern differs from M3.4b Cell R1 (calc-notebook finding)")
    # verdict per combination and core, with decision #20's record for parts 2 and 3
    vlines = ["| Combination | " + " | ".join(f"{c}: part 1 | part 2 | part 3 | S§9.2" for c in cores) + " |"]
    record = []
    for v in VALID:
        cells = []
        for c in cores:
            p1, p2, p3 = verdicts[c][v]
            cells += ["pass" if p1 else "FAIL", "pass" if p2 else "FAIL", "pass" if p3 else "FAIL",
                      "met" if p1 and p2 and p3 else "not met"]
            if not p1:
                findings.append(f"C-1.1 core {c} `{v}`: part 1 fails (defect, S§9.2, B-3.33)")
            for part, good in ((2, p2), (3, p3)):
                if good:
                    continue
                fid, combos = COVER[(part, c)]
                covered = v in combos
                record.append(f"core {c} `{v}` part {part}: {DECIDED}; covered by {fid}" if covered else
                              f"core {c} `{v}` part {part}: NOT COVERED by F-0155 to F-0158 (defect finding)")
                ok &= covered
        vlines.append(f"| `{v}` | " + " | ".join(cells) + " |")
    ok &= all(verdicts[c][v][0] for c in cores for v in VALID) and cons_all and not findings
    if not cons_all:
        findings.append("C-1.2: a consistency failure (defect)")
    text = []
    for c in cores:
        text += lines_by_core[c]
    text += ["#### S§9.2 verdict per combination and core", ""] + vlines + ["", "**Decision #20 record**"] + \
        [f"- {x}" for x in record] + [""]
    diffs = []
    if a.notebook:
        diffs = compare_notebook(my_rows(lines_by_core, vlines), notebook_rows(a.notebook), cores)
        text += [f"**Notebook comparison** ({a.notebook}): {len(diffs)} differences"] + [f"- {d}" for d in diffs]
        ok &= not diffs
    text += ["", f"Findings to raise: {'; '.join(findings) or 'none'}",
             f"C-1 pass rule item 1 (for what ran): {'pass' if ok else 'FAIL'}"]
    print("\n".join(text))
    with open(a.out, "w") as f:
        json.dump(dict(gatool=gf, toybwr=tf, results=results, c10=rec10, c10_ok=ok10, cores=cores,
                       reference=refs, rows=rows, verdicts={str(c): verdicts[c] for c in cores}, record=record,
                       notebook_differences=diffs, findings=findings, ok=ok), f, indent=1)
    with open(a.out + ".md", "w") as f:
        f.write("\n".join(text) + "\n")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
