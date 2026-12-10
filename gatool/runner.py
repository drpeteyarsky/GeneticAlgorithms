"""Running a configuration: validation, seeds in parallel, run files and the per-configuration summary.

Outputs (spec Section 8.2): run_seed<k>.json / .txt per seed and summary.json / summary.txt per
configuration in the output folder.  Every file carries the resolved configuration, its hash, the
toy model identifier, the core size, the gatool version, the git commit and the warnings.

Files (technical spec Section 7.2): each is written to a temporary name <name>.tmp and moved into place
with os.replace, the text file first and the JSON file last, so a stop at any instant leaves each seed
complete, partial or absent (settings.seed_state).  JSON files are strict JSON (RFC 8259): a quantity
with no value is written as null, never as NaN.  A seed whose process raises writes
run_seed<k>.error.txt; the other seeds go on.  Warnings are printed once, by ``run``.

Resume (spec rev 3 Section 8.4): repeating a command into the same folder skips its complete seeds, runs
its partial seeds again from scratch and runs its absent ones; the summary is rewritten over every complete
seed with the wall time of the last command and the total compute time (decision #10).  Each run file
carries the git commit that made it, and a resume after a code change is allowed (decision #9).
"""
import glob
import json
import math
import os
import subprocess
import sys
import time
import traceback

import numpy as np

from . import __version__
from .fom import PBPR_LIMIT, window
from .settings import (FIGURES, ConfigError, config_hash, data_path, default_out,
                     resolve, seed_state, validate, verified_240)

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
    """The repository's git commit, for the run files.

    Returns:
        HEAD's commit id, with '-dirty' appended when gatool/, ssga/ or toybwr/ has uncommitted changes
        (``git status --porcelain -- gatool ssga toybwr`` not empty; technical Section 3.6, F-0047), so a
        run on a locally changed toy model is marked too.  'unknown' outside a git checkout, when git is
        missing, or when git does not answer within 10 s.

    Raises:
        Nothing: OSError and subprocess errors give 'unknown'.

    Assumes the repository root is the folder above this package (found from this module's __file__).
    """
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    try:
        head = subprocess.run(["git", "-C", root, "rev-parse", "HEAD"], capture_output=True, text=True,
                              timeout=10).stdout.strip()
        if not head:
            return "unknown"
        dirty = subprocess.run(["git", "-C", root, "status", "--porcelain", "--", "gatool", "ssga", "toybwr"],
                               capture_output=True, text=True, timeout=10).stdout.strip()
        return head + ("-dirty" if dirty else "")
    except (OSError, subprocess.SubprocessError):
        return "unknown"


def _finite(x):
    """Copy of a JSON-ready structure with every NaN or infinite float replaced by None (null), so the
    file is strict JSON.  NaN marks a quantity with no value, for example the settling residual of a
    run with too few cycles (F-0039).  Tuples become lists, as json writes them anyway."""
    if isinstance(x, float):
        return x if math.isfinite(x) else None
    if isinstance(x, dict):
        return {k: _finite(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [_finite(v) for v in x]
    return x


def _json(obj):
    """Strict JSON text of obj (indent 1, as the run files have always been written).

    Args:
        obj: a JSON-ready structure (dicts, lists, tuples, str, int, float, bool, None).

    Returns:
        The JSON text, with every NaN or infinite float written as null (through ``_finite``).

    Raises:
        ValueError: only if a non-finite float reached json.dumps, that is if ``_finite`` missed one
            (``allow_nan=False``); it guards the strict-JSON promise rather than being expected.
        TypeError: if obj holds a value json cannot serialize.
    """
    return json.dumps(_finite(obj), indent=1, allow_nan=False)


def _write_atomic(path, text):
    """Write text to path through the temporary name <path>.tmp and os.replace (atomic on a local POSIX
    file system), so a stop never leaves a half-written file under the real name.  Raises OSError if the
    folder is not writable; the temporary file is removed in that case."""
    tmp = path + ".tmp"
    try:
        with open(tmp, "w") as f:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.remove(tmp)
        raise


def _design(model, comp, g, r_ga, ss):
    """JSON record of one design: every scalar result, figure terms, fresh count per type and the
    report of the genome component (genome, loading map, validity).  The figures come from the design
    evaluated alone, as the module run scripts report their best design; the toy model's iterative
    solves make a batch result differ from it by up to about 1e-5 in F.  F_at_selection is the
    selection fitness the GA saw (batch evaluation)."""
    # shortcut: the reported figures come from the design evaluated alone (up to 1e-5 in F from the batch
    # value), like the module run scripts, so stored-result comparisons are like for like; F_at_selection keeps
    # the GA's value; revisit only if the stored results are re-baselined
    rep, r = comp.report(g)
    d = {k: r[k] for k in SCALARS if k in r}
    d["F_at_selection"] = r_ga["F"]
    # toybwr's flag of the last scored cycle (fom.extrapolated), carried as 1.0 / 0.0 by the evaluators
    d["efpd_extrapolated"] = bool(r["efpd_extrapolated"])
    if not ss:
        d.pop("appeal", None)
    d["terms"] = {f: r[f"t_{f}"] for f in FIGURES}
    d["values"] = {f: r[f"v_{f}"] for f in FIGURES}
    d["n_fresh_by_type"] = dict(zip(comp.fresh, r["n_fresh_by_type"]))     # the genome's fresh-type table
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
             f"model {rec['model_version']}  depletion window ends at {rec['window_efpd']:.2f} EFPD",
             f"config hash {rec['config_hash']}  verified combination: {rec['verified']}  git {rec['git_commit'][:12]}",
             f"run time {rec['time_s']:.1f} s, distinct designs evaluated {rec['n_eval']}"]
    lines += [f"warning {c}: {m}" for c, m in rec["warnings"]]
    for name, d in (("REPORTED DESIGN", rep), ("FITTEST DESIGN (hall-of-fame best)", fit)):
        lines.append(f"\n{name}")
        lines.append(f"  F_ref {d['F_ref']:.4f}  selection F {d['F']:.4f}" + (f"  appeal {d['appeal']:.4f}" if "appeal" in d else ""))
        lines.append(f"  EFPD {d['L_efpd']:.1f}" + (" (extrapolated)" if d.get("efpd_extrapolated") else "")
                     + f"  cost {d['cost']:.2f} M$  PBPR {d['pbpr']:.4f}  SDM {d['sdm']:+.5f}  "
                     f"fresh {d['n_fresh']} {d['n_fresh_by_type']}  valid loadings {d['valid']}")
        lines.append("  terms " + "  ".join(f"{k} {v:+.4f}" for k, v in d["terms"].items()))
    h = rec["history"]
    lines.append("\nbest F_ref (of the selection-best design) every 5th generation: "
                 + " ".join(f"{x['F_ref_of_best']:.3f}" for x in h[::5]))
    return "\n".join(lines) + "\n"


def _one(args):
    """Run one seed in this process and write its run files.  Returns the summary row, or, if the seed
    raises any exception, writes the traceback to run_seed<k>.error.txt and returns dict(seed=k,
    error=<one line>) so the other seeds go on (B-3.30).  Raises nothing but BaseException (a stop)."""
    cfg, seed = args[0], args[1]
    od = cfg["run"]["out"]
    try:
        return _seed(*args)
    except Exception as e:
        _write_atomic(os.path.join(od, f"run_seed{seed}.error.txt"), traceback.format_exc())
        return dict(seed=seed, error=f"{type(e).__name__}: {e}")


def _seed(cfg, seed, warns, meta, verbose):
    """Run one seed and write run_seed<k>.txt, then run_seed<k>.json (the mark of a complete seed),
    both atomically, into the folder cfg["run"]["out"].

    Args:
        cfg: the validated configuration (gatool.config / settings.validate).
        seed: the seed number k.
        warns: the run's warnings as (code, message) pairs, stored in the run files.
        meta: fields common to every seed's record (variant, config hash, model identifier, version,
            git commit, configuration).
        verbose: print the generation log of the GA loop.

    Returns:
        The seed's summary row (``_row``), with None for any quantity that has no value.

    Raises:
        Any exception of the model, the GA loop or the file writes (for example OSError).  It does not
        catch them: its caller ``_one`` turns each into run_seed<k>.error.txt and an error row (B-3.30).

    Assumes E9 has passed for the folder, so writing over this seed's files loses no other configuration.
    """
    from .fuel import build_models
    from .loop import run_seed
    model, model0 = build_models(cfg)
    ss = "ss" in out_tokens(cfg)
    out = run_seed(cfg, model, seed, verbose=verbose, model0=None if model0 is model else model0)
    comp = out["component"]
    rec = dict(meta, seed=seed, time_s=out["time_s"], n_eval=out["n_eval"], warnings=warns,
               reported=_design(model, comp, *out["reported"], ss), fittest=_design(model, comp, *out["fittest"], ss),
               # R12 (F-0125): the CP genome's hall of fame in the same record as its reported and fittest designs
               hof=[dict(F=r["F"], F_ref=r["F_ref"],
                         genome=comp.genome_record(g) if hasattr(comp, "genome_record") else g.as_dict())
                    for g, r in out["hof"]],
               history=out["history"], stages=out["stages"], debuts=out["debuts"],
               debut_draws=dict(mean=float(np.mean(out["debut_draws"])), max=int(max(out["debut_draws"])))
               if out["debut_draws"] else None)
    od = cfg["run"]["out"]
    _write_atomic(os.path.join(od, f"run_seed{seed}.txt"), _text(rec))
    _write_atomic(os.path.join(od, f"run_seed{seed}.json"), _json(rec))
    return _row(_finite(rec))            # None for no value, as the summary reads it back


def _row(rec):
    """Summary row of one run record (its reported design).  ``efpd_extrapolated`` is None only for a run
    file written before the flag existed (a resume across a code change, decision #9)."""
    r = rec["reported"]
    return dict({k: r[k] for k in SCALARS if k in r}, seed=rec["seed"], n_fresh_by_type=r["n_fresh_by_type"],
                over_limit=bool(r["pbpr"] > PBPR_LIMIT), efpd_extrapolated=r.get("efpd_extrapolated"),
                fittest_F_ref=rec["fittest"]["F_ref"],
                valid=bool(r["valid"] and rec["fittest"]["valid"]), time_s=rec["time_s"], n_eval=rec["n_eval"])


def out_tokens(cfg):
    """Variant tokens of a validated configuration."""
    v = cfg["run"]["variant"]
    return () if v == "ref" else tuple(v.split("+"))


def run(user, verbose=False):
    """Validate and run every seed of a configuration (Python interface, ``gatool.run``).

    Args:
        user: a user configuration dict (``gatool.config``) or an already resolved dict.
        verbose: print the generation log of the GA loop.

    Returns:
        A list of summary rows, one per seed of run.seeds in that order.  A seed that raised has the row
        dict(seed=k, error=...) and its traceback in run_seed<k>.error.txt; ``run`` then prints the failed
        seeds to stderr and the command line ends with exit code 1.

    Raises:
        ConfigError: validation failed (nothing in the folder is changed).

    Resume (spec Section 8.4, technical Section 7.1): every seed of the command gets its state
    (settings.seed_state).  A complete seed is skipped with one printed line, its row read back from its
    run file, and a leftover temporary or error file of it removed; a partial seed's files are removed and
    the seed runs from scratch; an absent seed runs.  E9 has already refused a folder with a foreign or
    unreadable run file, so only this run's own files are ever removed.  A resume after a code change is
    allowed and not warned about (decision #9): each run file records the git commit that made it.  Prints
    each warning once (the command line does not print them again, F-0027).  The summary is rewritten
    over every complete seed in the folder, with the wall time of this command (decision #10).

    Workers (technical Section 3.6, F-0063): with more than one worker the seeds run in a process pool
    started with fork when gatool was imported before numpy, and with spawn when numpy came first
    (``gatool._NUMPY_FIRST``), so every worker has one BLAS thread; a numpy-first script must then call
    ``run`` under ``if __name__ == "__main__":``.  With one worker the seeds run in this process.  Every run
    file records ``window_efpd`` (``fom.window`` of the problem's model) and each design's
    ``efpd_extrapolated`` (``fom.extrapolated``).
    """
    t0 = time.perf_counter()
    cfg, warns, model = prepare(user)
    od = cfg["run"]["out"]
    os.makedirs(od, exist_ok=True)
    core = 4 * model.n_pos
    meta = dict(gatool_version=__version__, git_commit=git_commit(), variant=cfg["run"]["variant"], config=cfg,
                config_hash=config_hash(cfg), model_version=model.version, core=core, window_efpd=window(model),
                data_file=os.path.basename(data_path(cfg)),
                # verified: a stored-result combination on a verified identifier with no W3 change (technical 8, item 4)
                verified=verified_240(cfg["run"]["variant"], model.version, cfg["cp"]["fresh_gene"])
                and "W3" not in [c for c, _ in warns])
    for c, m in warns:
        print(f"warning {c}: {m}", flush=True)
    seeds = cfg["run"]["seeds"]
    # shortcut: no lock against two runs writing into one folder at once (they could remove each other's
    # files); the user guide forbids it; add a lock file if concurrent launches into one folder are needed
    done, todo = {}, []
    for s in seeds:
        base = os.path.join(od, f"run_seed{s}")
        state = seed_state(od, s, meta["config_hash"], meta["model_version"])
        if state == "complete":
            junk = [base + ".error.txt"] + glob.glob(glob.escape(base) + ".*.tmp")
            with open(base + ".json") as f:
                done[s] = _row(json.load(f))
            print(f"seed {s}: complete in {od}; skipped", flush=True)
        else:
            todo.append(s)
            junk = ([base + ".json", base + ".txt", base + ".error.txt"] + glob.glob(glob.escape(base) + ".*.tmp")
                    if state == "partial" else [])
        for fn in junk:
            if os.path.exists(fn):
                os.remove(fn)              # this run's own leftovers only: E9 refused foreign files
    jobs = [(cfg, s, warns, meta, verbose) for s in todo]
    workers = min(cfg["run"]["workers"], len(todo))
    if workers > 1:
        from multiprocessing import get_context

        from . import _NUMPY_FIRST           # read now, so a test can force the fork path (test 13)
        # fork when gatool loaded before numpy (each forked worker inherits one BLAS thread); spawn when numpy
        # came first: a spawned worker is a new interpreter whose numpy reads the thread variables gatool set
        # (technical Section 3.6, F-0063).  The seed's numbers do not depend on the start method.
        with get_context("spawn" if _NUMPY_FIRST else "fork").Pool(workers) as pool:
            new = pool.map(_one, jobs, chunksize=1)
    else:
        new = [_one(j) for j in jobs]
    for r in new:
        if "error" not in r:               # a stale error file of an earlier failed run of this seed
            fn = os.path.join(od, f"run_seed{r['seed']}.error.txt")
            if os.path.exists(fn):
                os.remove(fn)
    done.update((r["seed"], r) for r in new)
    rows = [done[s] for s in seeds]
    write_summary(od, time.perf_counter() - t0)
    failed = [r for r in rows if "error" in r]
    for r in failed:
        print(f"error: seed {r['seed']} failed ({r['error']}); traceback in "
              f"{os.path.join(od, 'run_seed%d.error.txt' % r['seed'])}",
              file=sys.stderr, flush=True)
    if failed:
        print(f"error: seeds {[r['seed'] for r in failed]} failed; the summary covers the complete seeds only; "
              "run the same command again to rerun them", file=sys.stderr, flush=True)
    return rows


def write_summary(od, wall=None):
    """Write summary.txt, then summary.json (both atomically, strict JSON) over every complete seed in
    folder od: a run_seed<k>.json with its run_seed<k>.txt (all share one configuration hash and model,
    E9).  Prints the summary without its warnings (``run`` has printed them).

    Args:
        od: the output folder.
        wall: the wall time of the command that writes the summary, in seconds (None if not known).

    Returns:
        The summary dict, or None (no file written) when the folder holds no complete seed.  It carries
        statistics of every quantity and of each fresh type's count (``n_fresh_<type>``), and the two
        times of decision #10: ``wall_time_last_command_s`` (``wall``, labelled 'wall time of the last
        command') and ``compute_time_s``, the sum of ``time_s`` over the seeds it covers; and
        ``n_efpd_extrapolated``, the count of reported designs whose cycle length toybwr extrapolated past
        the depletion window (Delta 9.4), marked per seed in the text.

    Raises:
        OSError if a file cannot be read or written; ValueError if a run file is not valid JSON (E9 and
        the atomic writes prevent both in a folder that only gatool writes).
    """
    recs = []
    # the folder is escaped so a '[', ']', '*' or '?' in its path is not read as a pattern (F-0046)
    for fn in sorted(glob.glob(os.path.join(glob.escape(od), "run_seed*.json")),
                     key=lambda p: int(os.path.basename(p)[8:-5])):
        if os.path.isfile(fn[:-5] + ".txt"):
            with open(fn) as f:
                recs.append(json.load(f))
    if not recs:
        print(f"no complete seed in {od}: no summary written", file=sys.stderr, flush=True)
        return None
    rows = [_row(rec) for rec in recs]
    stats = {}
    for k in SCALARS + ("fittest_F_ref", "time_s"):
        v = np.array([x[k] for x in rows if x.get(k) is not None], float)     # None: no value (F-0039)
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
                all_valid=all(x["valid"] for x in rows), wall_time_last_command_s=wall,
                n_efpd_extrapolated=sum(x["efpd_extrapolated"] is True for x in rows),
                compute_time_s=float(sum(x["time_s"] for x in rows)))
    lines = [f"gatool summary: variant {summ['variant']}, core {summ['core']}, seeds {summ['seeds']}, model "
             f"{summ['model_version']}, config hash {summ['config_hash']}",
             (f"wall time of the last command {wall:.1f} s; " if wall is not None else "")
             + f"total compute time {summ['compute_time_s']:.1f} s (sum of the seeds' run times)",
             "seed    F_ref        F    PBPR      SDM    EFPD   cost  fresh by type   valid  extrapolated  time_s"]
    flag = {True: "yes", False: "no", None: "n/a"}      # n/a: a run file older than the flag (F-0123)
    for x in rows:
        lines.append(f"{x['seed']:4d} {x['F_ref']:8.3f} {x['F']:8.3f} {x['pbpr']:7.4f} {x['sdm']:+8.5f} {x['L_efpd']:7.1f} "
                     f"{x['cost']:6.2f}  {x['n_fresh_by_type']}  {x['valid']}  {flag[x['efpd_extrapolated']]:>12s}  "
                     f"{x['time_s']:6.1f}")
    for k in ("F_ref", "F", "pbpr", "sdm", "L_efpd", "cost", "n_fresh") + tuple(f"n_fresh_{t}" for t in types):
        s = stats[k]
        lines.append(f"{k:7s} mean {s['mean']:9.4f}  std {s['std']:8.4f}  min {s['min']:9.4f}  max {s['max']:9.4f}")
    lines.append(f"designs over the PBPR limit {summ['n_over_limit']} of {len(rows)}; max PBPR {summ['max_pbpr']:.4f}; "
                 f"mean F_ref within the limit "
                 + (f"{summ['mean_F_ref_within_limit']:.4f}" if within else "n/a"))
    lines.append(f"designs with a cycle length extrapolated past the depletion window {summ['n_efpd_extrapolated']} "
                 f"of {len(rows)}")
    print("\n".join(lines), flush=True)        # without the warnings: run printed each once (F-0027)
    lines += [f"warning {c}: {m}" for c, m in (summ["warnings"] or [])]
    _write_atomic(os.path.join(od, "summary.txt"), "\n".join(lines) + "\n")
    _write_atomic(os.path.join(od, "summary.json"), _json(summ))
    return summ
