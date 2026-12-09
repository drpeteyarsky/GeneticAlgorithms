"""The compare command: a comparison table in the form of results/specpga/comparison/comparison.txt.

Each argument is [LABEL=]DIR[,DIR...]: one configuration, from one or more folders that hold either
gatool run files (summary.json and run_seed<k>.json) or a stored module run (multiseed_summary.json
and run_seed<k>.json, as benchmarks/run_*.py wrote them).  Folders of one argument are pooled (for
example the stored CPGA seeds 0-4 and 5-9).  The command refuses to compare runs with different toy
model identifiers, and marks configurations with a W3 warning.  Per-type fresh counts come from
``n_fresh_by_type`` or, in stored rows without it, from the ``n_<Name>`` keys (spec rev 3 Delta 8.1); the
generation columns follow the runs' length and SPE debuts (technical Section 3.7).  Each configuration
gets the count of its reported designs whose cycle length toybwr extrapolated past the depletion window
(``efpd_extrapolated``), and each such seed is marked in the per-seed lines (spec rev 3 Delta 9.4); a
stored module run carries no flag, so its count is shown as not known.
"""
import glob
import json
import os

import numpy as np

from .fom import PBPR_LIMIT


def generation_columns(n_g, debuts):
    """Generation columns of the 'mean best F_ref by generation' block (technical Section 3.7).

    Args:
        n_g: the number of history entries every listed seed has (generations 0 to n_g - 1).
        debuts: the SPE debut generations of the listed runs (any iterable of int; may be empty).

    Returns:
        Sorted list of every 10th generation, the last one (n_g - 1), and each debut minus one, the debut
        and the debut plus one, all within 0 to n_g - 1.  With 75 generations and a debut at 25 this is the
        stored table's columns (0, 10, 20, 24, 25, 26, 30, 40, 50, 60, 75) plus 70.  Empty if n_g is 0.
    """
    if n_g <= 0:
        return []
    cols = set(range(0, n_g, 10)) | {n_g - 1} | {g + d for g in debuts for d in (-1, 0, 1)}
    return sorted(g for g in cols if 0 <= g < n_g)


def by_type_counts(row, fn):
    """Per-type fresh counts of one stored row (spec rev 3 Delta 8.1, the stored-run reader rule).

    Args:
        row: one row of a stored ``multiseed_summary.json``.
        fn: the file name, for the message.

    Returns:
        ``row["n_fresh_by_type"]`` if the row has it; otherwise {name: row["n_<name>"]} over every key
        ``n_<name>`` whose name begins with a capital letter (``n_A``, ``n_B`` in the stored results), in
        the row's key order.

    Raises:
        CompareError naming the file and seed when the counts do not sum to the row's ``n_fresh`` (a
        capitalised ``n_`` key that is not a fuel type, or a missing type, is caught this way).
    """
    if "n_fresh_by_type" in row:
        counts = dict(row["n_fresh_by_type"])
    else:
        counts = {k[2:]: row[k] for k in row if k.startswith("n_") and k[2:3].isupper()}
    if sum(counts.values()) != row["n_fresh"]:
        raise CompareError(f"{fn}, seed {row['seed']}: the per-type counts {counts} sum to {sum(counts.values())}, "
                           f"not to n_fresh = {row['n_fresh']}")
    return counts


class CompareError(Exception):
    """The runs cannot be compared (mixed model identifiers, missing or unreadable files)."""


def _read(fn):
    """The JSON content of run file fn.  Raises CompareError naming the file and the reason when it
    cannot be opened or is not valid JSON."""
    try:
        with open(fn) as f:
            return json.load(f)
    except OSError as e:
        raise CompareError(f"{fn} cannot be read: {e.strerror or e}") from None
    except ValueError as e:                 # JSON and text-decoding errors
        raise CompareError(f"{fn} is not valid JSON: {e}") from None


def _field_error(fn, e):
    """CompareError for a run file that parses but lacks a field compare needs (KeyError, TypeError,
    IndexError e)."""
    what = f"field {e}" if isinstance(e, KeyError) else f"{type(e).__name__}: {e}"
    return CompareError(f"{fn} is not a gatool or stored run file this version can read (missing or bad {what})")


def _debuts(history):
    """SPE debut generations of one run's history (entries flagged ``debut``, as gatool and the stored
    SPECPGA runs both write them; none for runs without SPE)."""
    return {g for g, h in enumerate(history) if isinstance(h, dict) and h.get("debut")}


def _load_folder(d):
    """Rows, histories, model identifiers, W3 flag, variant and SPE debut generations of one folder.

    Raises CompareError naming the file and the reason when a file cannot be read, lacks a field, or a
    stored row's per-type counts do not sum to its fresh count."""
    runs = {}
    # the folder is escaped so a '[', ']', '*' or '?' in its path is not read as a pattern (F-0046)
    for fn in glob.glob(os.path.join(glob.escape(d), "run_seed*.json")):
        base = os.path.basename(fn)[8:-5]
        if base.isdigit():
            runs[int(base)] = _read(fn)
    debuts = set()
    if os.path.exists(os.path.join(d, "summary.json")):
        rows, hist, models, w3, variant = [], {}, set(), False, None
        for s in sorted(runs):
            rec = runs[s]
            try:
                r = rec["reported"]
                rows.append(dict(seed=s, F_ref=r["F_ref"], F=r["F"], L_efpd=r["L_efpd"], cost=r["cost"],
                                 pbpr=r["pbpr"], sdm=r["sdm"], n_fresh=r["n_fresh"], by_type=r["n_fresh_by_type"],
                                 f_k=r["f_k"], f_pbpr=r["f_pbpr"], extrap=r.get("efpd_extrapolated")))
                hist[s] = [h["F_ref_of_best"] for h in rec["history"]]
                debuts |= _debuts(rec["history"])
                models.add(rec["model_version"])
                w3 |= any(c == "W3" for c, _ in rec["warnings"])
                variant = rec["variant"]
            except (KeyError, TypeError, IndexError) as e:
                raise _field_error(os.path.join(d, f"run_seed{s}.json"), e) from None
        return rows, hist, models, w3, variant, debuts
    if os.path.exists(os.path.join(d, "multiseed_summary.json")):
        fn = os.path.join(d, "multiseed_summary.json")
        stored = _read(fn)
        rows, hist, models = [], {}, set()
        for x in stored:
            try:
                s = x["seed"]
                rows.append(dict(seed=s, F_ref=x.get("F_ref", x["F"]), F=x["F"], L_efpd=x["L_efpd"], cost=x["cost"],
                                 pbpr=x["pbpr"], sdm=x["sdm"], n_fresh=x["n_fresh"],
                                 by_type=by_type_counts(x, fn), f_k=x["f_k"], f_pbpr=x["f_pbpr"],
                                 extrap=x.get("efpd_extrapolated")))     # None: the stored modules wrote no flag
                models.add(x["model_version"])
            except (KeyError, TypeError, IndexError) as e:
                raise _field_error(fn, e) from None
            if s in runs:
                try:
                    h = runs[s]["history"]
                    key = "F_ref_of_best" if "F_ref_of_best" in h[0] else "fit_F_ref" if "fit_F_ref" in h[0] else "best_F"
                    hist[s] = [g[key] for g in h]
                    debuts |= _debuts(h)
                except (KeyError, TypeError, IndexError) as e:
                    raise _field_error(os.path.join(d, f"run_seed{s}.json"), e) from None
        return rows, hist, models, False, "stored", debuts
    raise CompareError(f"{d} holds neither summary.json (gatool) nor multiseed_summary.json (stored run)")


def load(spec):
    """Load one [LABEL=]DIR[,DIR...] argument into a dict: label, rows, hist, models, w3, variant, debuts.
    Raises CompareError (see ``_load_folder``) or when no run is found."""
    label, _, dirs = spec.rpartition("=")
    dirs = dirs.split(",")
    label = label or os.path.basename(os.path.normpath(dirs[0]))
    rows, hist, models, w3, variants, debuts = [], {}, set(), False, set(), set()
    for d in dirs:
        if not os.path.isdir(d):
            raise CompareError(f"{d} is not a folder")
        r, h, m, w, v, db = _load_folder(d)
        debuts |= db
        rows += r
        hist.update(h)
        models |= m
        w3 |= w
        variants.add(v)
    if not rows:
        raise CompareError(f"{spec}: no runs found")
    rows.sort(key=lambda x: x["seed"])
    return dict(label=label, rows=rows, hist=hist, models=models, w3=w3, variant="/".join(sorted(map(str, variants))),
                debuts=debuts)


def welch(a, b):
    """Welch's t of the means of samples a and b (a minus b)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    se = np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))
    return float((a.mean() - b.mean()) / se) if se > 0 else (0.0 if a.mean() == b.mean() else float("inf"))


def _col(c, k):
    """Values of key k over the rows of configuration c (cost per 100 EFPD for 'cpe')."""
    if k == "cpe":
        return np.array([100 * x["cost"] / x["L_efpd"] for x in c["rows"]])
    return np.array([x[k] for x in c["rows"]], float)


def compare(specs, out=None):
    """Build the comparison text (and, if out is given, write it and the figure); print it and return it.

    Args:
        specs: the [LABEL=]DIR[,DIR...] arguments, one per configuration; the first is the Welch baseline.
        out: folder for comparison.txt and fitness_vs_generation.png (None: print only).

    Returns:
        The table text.  Columns: F_ref, EFPD, cost, PBPR, SDM, the fresh count and one count per fresh
        type over every type of any listed configuration, in order of first appearance (0 where a
        configuration lacks a type; Delta 8.1); generation columns from ``generation_columns``; the count of
        reported designs with ``efpd_extrapolated`` per configuration and an ``[x]`` mark on each such seed
        (Delta 9.4; "n/a" for a configuration with a seed that carries no flag).  The
        figure is written when matplotlib imports; otherwise a note says it was not.

    Raises:
        CompareError: mixed model identifiers, an unreadable or incomplete run file, or stored per-type
            counts that do not sum to the fresh count (the command line exits with code 2).
    """
    cs = [load(s) for s in specs]
    models = set().union(*(c["models"] for c in cs))
    if len(models) != 1:
        raise CompareError("refusing to compare runs with different toy model identifiers: "
                           + "; ".join(f"{c['label']}: {sorted(c['models'])}" for c in cs))
    model = models.pop()
    types = list(dict.fromkeys(t for c in cs for x in c["rows"] for t in x["by_type"]))   # order of first appearance
    for c in cs:
        for x in c["rows"]:
            for t in types:
                x[f"n_{t}"] = x["by_type"].get(t, 0)
        c["name"] = c["label"] + (" *" if c["w3"] else "")
    seeds = sorted(set().union(*({x["seed"] for x in c["rows"]} for c in cs)))
    w = max(16, max(len(c["name"]) for c in cs) + 1)
    L = [f"gatool comparison, seeds {seeds}; model {model}",
         "Reported design: best of the hall of fame; with SS the most appealing of the top_k_final fittest of the final "
         "generation.  F_ref = reference GA fitness (default table, per-core normalizations).",
         "Configurations: " + "; ".join(f"{c['name']} = {c['variant']} ({len(c['rows'])} seeds)" for c in cs), ""]
    keys = ["F_ref", "L_efpd", "cost", "pbpr", "sdm", "n_fresh"] + [f"n_{t}" for t in types]
    L.append(f"{'GA':{w}s}" + "".join(f"{k:>18s}" for k in keys) + f"{'M$/100 EFPD':>15s}")
    for c in cs:
        line = f"{c['name']:{w}s}"
        for k in keys:
            v = _col(c, k)
            line += f"  {v.mean():8.3f}+-{v.std(ddof=1) if len(v) > 1 else 0:6.3f}"
        v = _col(c, "cpe")
        line += f"   {v.mean():6.3f}+-{v.std(ddof=1) if len(v) > 1 else 0:5.3f}"
        L.append(line)
    L += ["", f"Thermal limit and criticality of the reported designs (over the limit = PBPR above {PBPR_LIMIT} in "
              "some state up to the target):"]
    for c in cs:
        pb = _col(c, "pbpr")
        over = pb > PBPR_LIMIT
        fk, fp, F = _col(c, "f_k"), _col(c, "f_pbpr"), _col(c, "F_ref")
        within = F[~over]
        L.append(f"  {c['name']:{w}s} designs over the limit {int(over.sum())} of {len(pb)}; max PBPR {pb.max():.3f}; "
                 f"mean f_k {fk.mean():.4f} (F penalty {100 * fk.mean():.2f}); mean 160 f_pbpr {160 * fp.mean():.2f}; "
                 f"mean F_ref of designs within the limit " + (f"{within.mean():.3f}" if len(within) else "n/a"))
    L += ["", "Reported designs with a cycle length extrapolated past the depletion window (efpd_extrapolated; "
              "marked [x] per seed below):"]
    for c in cs:
        flags = [x["extrap"] for x in c["rows"]]
        L.append(f"  {c['name']:{w}s} " + (f"{sum(flags)} of {len(flags)}" if None not in flags
                                            else f"n/a: {flags.count(None)} of {len(flags)} seeds carry no flag "
                                                 "(stored module run or a run file older than the flag)"))
    if len(cs) > 1:
        L += ["", f"Welch t of each configuration against {cs[0]['name']} (|t| > 2.1 is roughly significant at 5% for "
                  "10 vs 10 seeds):"]
        for c in cs[1:]:
            L.append(f"  {c['name']:{w}s}" + "   ".join(
                f"{k} {welch(_col(c, k2), _col(cs[0], k2)):+.2f}" for k, k2 in
                (("F_ref", "F_ref"), ("L_efpd", "L_efpd"), ("cost", "cost"), ("pbpr", "pbpr"), ("sdm", "sdm"),
                 ("M$/100 EFPD", "cpe"))))
    n_g = min(len(h) for c in cs for h in c["hist"].values()) if all(c["hist"] for c in cs) else 0
    gens = generation_columns(n_g, set().union(*(c["debuts"] for c in cs)))
    if gens:
        L += ["", f"{'Mean best F_ref by generation':{w + 2}s}" + "".join(f"{g:>9d}" for g in gens)]
        for c in cs:
            H = np.array([h[:n_g] for h in c["hist"].values()])
            L.append(f"  {c['name']:{w}s}" + "".join(f"{H[:, g].mean():9.3f}" for g in gens))
    L += ["", "Per seed (F_ref, EFPD, cost; [x] = cycle length extrapolated past the depletion window):"]
    for s in seeds:
        parts = []
        for c in cs:
            x = next((r for r in c["rows"] if r["seed"] == s), None)
            parts.append(f"{c['label'][:8]:8s} " + (f"{x['F_ref']:.3f} {x['L_efpd']:.1f} {x['cost']:.1f}"
                                                    + (" [x]" if x["extrap"] else "") if x else "-"))
        L.append(f"  seed {s}: " + " | ".join(parts))
    if any(c["w3"] for c in cs):
        L += ["", "* W3: the configuration differs from the verified one; not comparable with the verified baseline "
                  "without a rerun of it."]
    L += ["", f"model: {model}"]
    text = "\n".join(L) + "\n"
    print(text)
    if out:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "comparison.txt"), "w") as f:
            f.write(text)
        try:
            import matplotlib
        except ImportError:          # the figure is optional (B-4.4); the table holds the same data
            matplotlib = None
            print("note: matplotlib is not installed; fitness_vs_generation.png not written")
        if n_g and matplotlib is not None:
            matplotlib.use("Agg")
            import matplotlib.pyplot as plt
            fig, ax = plt.subplots(figsize=(7, 4.5))
            for c in cs:
                H = np.array([h[:n_g] for h in c["hist"].values()])
                ax.plot(np.arange(n_g), H.mean(axis=0), label=c["name"])
            ax.set_xlabel("generation")
            ax.set_ylabel("mean best F_ref over seeds")
            ax.set_title(f"F_ref of the selection-best design, {model}", fontsize=9)
            ax.legend(fontsize=8)
            ax.grid(alpha=0.3)
            fig.tight_layout()
            fig.savefig(os.path.join(out, "fitness_vs_generation.png"), dpi=120)
            plt.close(fig)
    return text
