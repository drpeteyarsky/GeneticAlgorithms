"""Running a configuration: validation, seeds in parallel, run files and the per-configuration summary.

Outputs (spec Section 8.2): run_seed<k>.json / .txt per seed and summary.json / summary.txt per
configuration in the output folder.  Every file carries the resolved configuration, its hash, the
toy model identifier, the core size, the gatool version, the git commit and the warnings.
"""
import glob
import json
import os
import subprocess
import time

import numpy as np

from . import __version__
from .settings import (FIGURES, RELEASED_240_ID, VERIFIED_240, ConfigError, config_hash, data_path, default_out,
                     resolve, validate)

PBPR_LIMIT = 1.0          # shortcut: the PBPR limit is fixed at 1.0 (as in the spec); read it from the data file if a later model changes it
SCALARS = ("F", "F_ref", "appeal", "pbpr", "sdm", "L_efpd", "cost", "n_fresh", "n_once", "n_twice", "f_k", "f_pbpr",
           "f_sdm", "f_eoc", "f_cost", "resid_max", "resid_mean")


def prepare(user, check_out=True):
    """Resolve and validate a user configuration.  Returns (cfg, warnings, model); raises ConfigError
    with every error and warning when validation fails.  check_out=False skips E9 (the check command
    without --out)."""
    cfg, info = resolve(user)
    if cfg["run"].get("out") is None and check_out:
        cfg["run"]["out"] = default_out(cfg)
    errors, warns, model = validate(cfg, info)
    if errors:
        raise ConfigError(errors, warns)
    return cfg, warns, model


def git_commit():
    """The repository's git commit (HEAD), or 'unknown'."""
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        return subprocess.run(["git", "-C", here, "rev-parse", "HEAD"], capture_output=True, text=True,
                              timeout=10).stdout.strip() or "unknown"
    except (OSError, subprocess.SubprocessError):
        return "unknown"


def _design(model, comp, g, r_ga, ss):
    """JSON record of one design: every scalar result, figure terms, fresh count per type and the
    report of the genome component (genome, loading map, validity).  The figures come from the design
    evaluated alone, as the module run scripts report their best design; the toy model's iterative
    solves make a batch result differ from it by up to about 1e-5 in F.  F_at_selection is the
    selection fitness the GA saw (batch evaluation)."""
    rep, r = comp.report(g)
    d = {k: r[k] for k in SCALARS if k in r}
    d["F_at_selection"] = r_ga["F"]
    if not ss:
        d.pop("appeal", None)
    d["terms"] = {f: r[f"t_{f}"] for f in FIGURES}
    d["values"] = {f: r[f"v_{f}"] for f in FIGURES}
    d["n_fresh_by_type"] = dict(zip(model.types, r["n_fresh_by_type"]))
    d["pbpr_states"] = r["pbpr_states"]
    d["cyc_L_efpd"] = r["cyc_L_efpd"]
    d.update(rep)
    for k in ("n_repair", "n_rep_chain", "n_rep_loop", "n_poor", "n_offcore", "mean_snap"):
        if k in r:
            d[k] = r[k]
    return d


def _text(rec):
    """Short text report of one run record."""
    rep, fit = rec["reported"], rec["fittest"]
    lines = [f"gatool {rec['gatool_version']}  variant {rec['variant']}  seed {rec['seed']}  core {rec['core']}  "
             f"model {rec['model_version']}",
             f"config hash {rec['config_hash']}  verified combination: {rec['verified']}  git {rec['git_commit'][:12]}",
             f"run time {rec['time_s']:.1f} s, distinct designs evaluated {rec['n_eval']}"]
    lines += [f"warning {c}: {m}" for c, m in rec["warnings"]]
    for name, d in (("REPORTED DESIGN", rep), ("FITTEST DESIGN (hall-of-fame best)", fit)):
        lines.append(f"\n{name}")
        lines.append(f"  F_ref {d['F_ref']:.4f}  selection F {d['F']:.4f}" + (f"  appeal {d['appeal']:.4f}" if "appeal" in d else ""))
        lines.append(f"  EFPD {d['L_efpd']:.1f}  cost {d['cost']:.2f} M$  PBPR {d['pbpr']:.4f}  SDM {d['sdm']:+.5f}  "
                     f"fresh {d['n_fresh']} {d['n_fresh_by_type']}  valid loadings {d['valid']}")
        lines.append("  terms " + "  ".join(f"{k} {v:+.4f}" for k, v in d["terms"].items()))
    h = rec["history"]
    lines.append("\nbest F_ref (of the selection-best design) every 5th generation: "
                 + " ".join(f"{x['F_ref_of_best']:.3f}" for x in h[::5]))
    return "\n".join(lines) + "\n"


def _one(args):
    """Run one seed in this process and write its run files.  Returns the summary row."""
    cfg, seed, warns, meta, verbose = args
    from toybwr import ToyBWR
    from .loop import run_seed
    model = ToyBWR(data_path(cfg))
    ss = "ss" in out_tokens(cfg)
    out = run_seed(cfg, model, seed, verbose=verbose)
    comp = out["component"]
    rec = dict(meta, seed=seed, time_s=out["time_s"], n_eval=out["n_eval"], warnings=warns,
               reported=_design(model, comp, *out["reported"], ss), fittest=_design(model, comp, *out["fittest"], ss),
               hof=[dict(F=r["F"], F_ref=r["F_ref"], genome=g.as_dict()) for g, r in out["hof"]],
               history=out["history"], stages=out["stages"], debuts=out["debuts"],
               debut_draws=dict(mean=float(np.mean(out["debut_draws"])), max=int(max(out["debut_draws"])))
               if out["debut_draws"] else None)
    od = cfg["run"]["out"]
    with open(os.path.join(od, f"run_seed{seed}.json"), "w") as f:
        json.dump(rec, f, indent=1)
    with open(os.path.join(od, f"run_seed{seed}.txt"), "w") as f:
        f.write(_text(rec))
    return _row(rec)


def _row(rec):
    """Summary row of one run record (its reported design)."""
    r = rec["reported"]
    return dict({k: r[k] for k in SCALARS if k in r}, seed=rec["seed"], n_fresh_by_type=r["n_fresh_by_type"],
                over_limit=bool(r["pbpr"] > PBPR_LIMIT), fittest_F_ref=rec["fittest"]["F_ref"],
                valid=bool(r["valid"] and rec["fittest"]["valid"]), time_s=rec["time_s"], n_eval=rec["n_eval"])


def out_tokens(cfg):
    """Variant tokens of a validated configuration."""
    v = cfg["run"]["variant"]
    return () if v == "ref" else tuple(v.split("+"))


def run(user, verbose=False):
    """Validate and run every seed of a configuration (Python interface, ``gatool.run``).

    user: a user configuration dict (``gatool.config``) or an already resolved dict.  Raises
    ConfigError if validation fails.  Returns a list of summary rows, one per seed, and writes the run
    files and the summary into run.out."""
    cfg, warns, model = prepare(user)
    od = cfg["run"]["out"]
    os.makedirs(od, exist_ok=True)
    core = 4 * model.n_pos
    meta = dict(gatool_version=__version__, git_commit=git_commit(), variant=cfg["run"]["variant"], config=cfg,
                config_hash=config_hash(cfg), model_version=model.version, core=core,
                data_file=os.path.basename(data_path(cfg)),
                verified=bool(cfg["run"]["variant"] in VERIFIED_240 and model.version == RELEASED_240_ID))
    for c, m in warns:
        print(f"warning {c}: {m}", flush=True)
    seeds = cfg["run"]["seeds"]
    t0 = time.perf_counter()
    jobs = [(cfg, s, warns, meta, verbose) for s in seeds]
    workers = min(cfg["run"]["workers"], len(seeds))
    if workers > 1:
        from multiprocessing import get_context
        with get_context("fork").Pool(workers) as pool:
            rows = pool.map(_one, jobs, chunksize=1)
    else:
        rows = [_one(j) for j in jobs]
    write_summary(od, time.perf_counter() - t0)
    return rows


def write_summary(od, wall=None):
    """Write summary.json and summary.txt over every run_seed*.json in folder od (all share one
    configuration hash, E9).  Returns the summary dict."""
    recs = []
    for fn in sorted(glob.glob(os.path.join(od, "run_seed*.json")), key=lambda p: int(os.path.basename(p)[8:-5])):
        with open(fn) as f:
            recs.append(json.load(f))
    rows = [_row(rec) for rec in recs]
    stats = {}
    for k in SCALARS + ("fittest_F_ref", "time_s"):
        v = np.array([x[k] for x in rows if k in x], float)
        if len(v):
            stats[k] = dict(mean=float(v.mean()), std=float(v.std(ddof=1)) if len(v) > 1 else 0.0,
                            min=float(v.min()), max=float(v.max()))
    types = list(rows[0]["n_fresh_by_type"]) if rows else []
    for t in types:
        v = np.array([x["n_fresh_by_type"][t] for x in rows], float)
        stats[f"n_fresh_{t}"] = dict(mean=float(v.mean()), std=float(v.std(ddof=1)) if len(v) > 1 else 0.0,
                                     min=float(v.min()), max=float(v.max()))
    within = [x["F_ref"] for x in rows if not x["over_limit"]]
    rec0 = recs[0] if recs else {}
    summ = dict(variant=rec0.get("variant"), config_hash=rec0.get("config_hash"), model_version=rec0.get("model_version"),
                core=rec0.get("core"), gatool_version=rec0.get("gatool_version"), config=rec0.get("config"),
                warnings=rec0.get("warnings"), seeds=[x["seed"] for x in rows], rows=rows, stats=stats,
                n_over_limit=sum(x["over_limit"] for x in rows), max_pbpr=max((x["pbpr"] for x in rows), default=None),
                mean_F_ref_within_limit=float(np.mean(within)) if within else None,
                all_valid=all(x["valid"] for x in rows), wall_time_s=wall)
    with open(os.path.join(od, "summary.json"), "w") as f:
        json.dump(summ, f, indent=1)
    lines = [f"gatool summary: variant {summ['variant']}, core {summ['core']}, seeds {summ['seeds']}, model "
             f"{summ['model_version']}, config hash {summ['config_hash']}"
             + (f", wall time {wall:.1f} s" if wall is not None else ""),
             "seed    F_ref        F    PBPR      SDM    EFPD   cost  fresh by type   valid  time_s"]
    for x in rows:
        lines.append(f"{x['seed']:4d} {x['F_ref']:8.3f} {x['F']:8.3f} {x['pbpr']:7.4f} {x['sdm']:+8.5f} {x['L_efpd']:7.1f} "
                     f"{x['cost']:6.2f}  {x['n_fresh_by_type']}  {x['valid']}  {x['time_s']:6.1f}")
    for k in ("F_ref", "F", "pbpr", "sdm", "L_efpd", "cost", "n_fresh"):
        s = stats[k]
        lines.append(f"{k:7s} mean {s['mean']:9.4f}  std {s['std']:8.4f}  min {s['min']:9.4f}  max {s['max']:9.4f}")
    lines.append(f"designs over the PBPR limit {summ['n_over_limit']} of {len(rows)}; max PBPR {summ['max_pbpr']:.4f}; "
                 f"mean F_ref within the limit "
                 + (f"{summ['mean_F_ref_within_limit']:.4f}" if within else "n/a"))
    lines += [f"warning {c}: {m}" for c, m in (summ["warnings"] or [])]
    with open(os.path.join(od, "summary.txt"), "w") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines), flush=True)
    return summ
