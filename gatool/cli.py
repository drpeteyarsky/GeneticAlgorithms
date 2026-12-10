"""Command line of gatool (spec Section 8.1).

    python -m gatool list
    python -m gatool check [config.toml] [options]       validate and print the resolved configuration
    python -m gatool run   [config.toml] [options]       run every seed
    python -m gatool compare [LABEL=]DIR[,DIR...] ...  [--out DIR]
Options of check and run: --preset P, --variant V, --core N, --data PATH, --fresh-types all|T1,T2,...,
--seeds 0-4,7, --workers N, --out DIR, --set section.key=value (repeatable; the value is read as TOML),
--verbose.
Exit codes: 0 done, 1 some seeds failed (each has run_seed<k>.error.txt), 2 configuration or input error
(every error listed).
"""
import argparse
import json
import sys

from . import settings as K
from .settings import ConfigError


def parse_seeds(text):
    """'0-4,7' -> [0, 1, 2, 3, 4, 7]."""
    out = []
    try:
        for part in str(text).split(","):
            part = part.strip()
            if "-" in part:
                a, b = part.split("-", 1)
                out += list(range(int(a), int(b) + 1))
            elif part:
                out.append(int(part))
    except ValueError:
        raise ValueError(f"--seeds {text!r}: give integers >= 0 and ranges, for example 0-4,7") from None
    return out


def user_config(a):
    """User configuration dict from a parsed check/run command line: file, then options, then --set."""
    user = K.load_toml(a.config) if a.config else {}
    run = user.setdefault("run", {})
    if a.preset:
        user["preset"] = a.preset
    if a.variant:
        run["variant"] = a.variant
    if a.core is not None:
        run["core"] = a.core
    if a.data:
        run["data"] = a.data
    if a.fresh_types is not None:
        # "all" or comma-separated names; the names are checked by validate (E13, E14)
        user.setdefault("fuel", {})["fresh_types"] = (
            "all" if a.fresh_types.strip() == "all" else [t.strip() for t in a.fresh_types.split(",") if t.strip()])
    if a.seeds is not None:
        run["seeds"] = parse_seeds(a.seeds)
    if a.workers is not None:
        run["workers"] = a.workers
    if a.out:
        run["out"] = a.out
    for item in a.set or []:
        path, v = K.parse_set(item)
        K.set_path(user, path, v)
    if not run:
        user.pop("run")
    return user


def print_errors(e):
    """Print every error and warning of a ConfigError to stderr."""
    for c, m in e.errors:
        print(f"error {c}: {m}", file=sys.stderr)
    for c, m in e.warnings:
        print(f"warning {c}: {m}", file=sys.stderr)


def cmd_list(a):
    """Print the axes, presets, figures of merit and the 16 combinations."""
    print("Axes: genome (ref | cp), fitness form (linear | af), mating (roulette | ss), schedule (single | spe)")
    print("Presets: " + ", ".join(f"{k} = {v['variant']}" for k, v in K.PRESETS.items()))
    print("Figures of merit (default role, form, weights):")
    for f in K.FIGURES:
        print(f"  {f:14s} {json.dumps(K.DEFAULTS['fom'][f])}")
    print("Combinations (spec Table 2):")
    for i, (n, valid, status) in enumerate(K.all_combinations(), 1):
        print(f"  {i:2d}  {n:14s} {status}")
    return 0


def cmd_check(a):
    """Validate and print the resolved configuration."""
    from .runner import prepare
    try:
        user = user_config(a)
        cfg, warns, model = prepare(user, check_out=bool(a.out))
    except ConfigError as e:
        print_errors(e)
        return 2
    except (OSError, ValueError) as e:      # load_toml and parse_seeds name the file or option and the reason
        print(f"error: {e}", file=sys.stderr)
        return 2
    for c, m in warns:
        print(f"warning {c}: {m}")
    print(f"model: {model.version}")
    fuel = cfg["fuel"]
    print(f"fresh types of the problem: {', '.join(fuel['fresh'])}")
    for t in fuel["fresh"]:      # descriptors and loadings with their sources (spec Section 6.3, item 6)
        parts = [f"{k} {v} ({fuel['source']['descriptors'][t][k]})" for k, v in fuel["descriptors"][t].items()]
        parts += [f"{k} {v} ({fuel['source']['loadings'][t][k]})" for k, v in fuel["loadings"][t].items()]
        print(f"  {t}: " + ", ".join(parts))
    gene = fuel.get("gene")
    if gene:                     # with cp: the gene in use, its values and bounds (spec Section 6.3, item 6)
        a, b = gene["names"]
        print(f"CP fresh gene: {gene['kind']} ({a}, {b}); bounds {a} {gene['bounds'][0]}, {b} {gene['bounds'][1]}")
        for t, v in gene["design"].items():
            hid = gene["unpickable"].get(t)
            print(f"  {t}: {a} {v[0]}, {b} {v[1]}" + (f" (never picked: the snap loads {hid})" if hid else ""))
    print(f"config hash: {K.config_hash(cfg)}")
    print(json.dumps(cfg, indent=1))
    return 0


def cmd_run(a):
    """Run every seed of the configuration."""
    from .runner import run
    try:
        rows = run(user_config(a), verbose=a.verbose)      # run prints the warnings once (F-0027)
    except ConfigError as e:
        print_errors(e)
        return 2
    except (OSError, ValueError) as e:      # load_toml and parse_seeds name the file or option and the reason
        print(f"error: {e}", file=sys.stderr)
        return 2
    return 1 if any("error" in r for r in rows) else 0


def cmd_compare(a):
    """Comparison table of several run folders (gatool or stored module results)."""
    from .compare import CompareError, compare
    try:
        compare(a.runs, a.out)
    except CompareError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    except (OSError, ValueError, KeyError, TypeError, IndexError) as e:
        print(f"error: a run file cannot be read: {type(e).__name__}: {e}", file=sys.stderr)
        return 2
    return 0


def main(argv=None):
    """Parse the command line and run the sub-command.  Returns the exit code."""
    ap = argparse.ArgumentParser(prog="python -m gatool", description="Configurable GA tool for the toy BWR")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list", help="axes, presets, figures of merit and the 16 combinations")
    for name in ("check", "run"):
        p = sub.add_parser(name)
        p.add_argument("config", nargs="?", help="TOML configuration file (optional)")
        p.add_argument("--preset", help="start from a preset: reference, cpga, afga, ssga or specpga")
        p.add_argument("--variant", help="combination of options, for example cp or cp+ss+spe (see list)")
        p.add_argument("--core", type=int, help="core size: 240 (default), 560 or 764")
        p.add_argument("--data", help="toy model data file to use instead of the core's released file")
        p.add_argument("--fresh-types", help='fresh fuel types of the problem: "all" or names separated by commas')
        p.add_argument("--seeds",
                       help="seeds to run: a range such as 0-9, or numbers separated by commas (default 0-9)")
        p.add_argument("--workers", type=int, help="number of seeds run at once (default 1)")
        p.add_argument("--out", help="output folder (default runs/<variant>-<core>-<date>)")
        p.add_argument("--set", action="append", metavar="KEY=VALUE",
                       help="set one parameter, for example ga.n_gen=20; the value is read as TOML; repeatable")
        p.add_argument("--verbose", action="store_true", help="print the log of every generation")
    p = sub.add_parser("compare")
    p.add_argument("runs", nargs="+", metavar="[LABEL=]DIR[,DIR...]")
    p.add_argument("--out", help="folder for comparison.txt and the figure (default: print only)")
    a = ap.parse_args(argv)
    return dict(list=cmd_list, check=cmd_check, run=cmd_run, compare=cmd_compare)[a.cmd](a)
