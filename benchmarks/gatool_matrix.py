"""The M4.5 long-run matrix: one chunk of one block of gatool runs (technical spec Sections 3.11 and 7.3).

Usage (from the root of the checkout whose results it writes):
    python3 benchmarks/gatool_matrix.py --block {240,240-demo,560,764} --budget-min 95 --workers 4

Blocks (spec S§10.3 items 2 to 4; 10 seeds, 0 to 9, per configuration, default problem of the core):
    240, 560, 764   the 12 valid combinations of spec Table 2 at the defaults on that core;
    240-demo        the five parameter-set demonstrations of S§10.3 item 4 on the 240 core: ``cp+ss+spe`` with
                    (a) ``fom.pbpr.states = worst``, (b) the fresh slice first, (c) ``ss.top_k_elite = 3``, and
                    (d) both heuristics (checkerboard, twice-burned periphery) off for ``ref`` and ``cp``.
Each configuration's seeds go to ``results/gatool/<block>/<name>/`` under this checkout, so E9 guards every
folder.  The seeds still missing (not 'complete' by ``settings.seed_state``) run in waves of ``--workers``
seeds, in block order; a wave may span two configurations, each of which then runs through ``gatool.run``
in its own process.  A wave starts only if ``elapsed + wave estimate <= --budget-min``: the estimate is the
slowest per-seed time of Table 20 for the core (240: 2.1 min, 560: 8 min, 764: 13 min) until a wave has
run, then the mean wall time of this chunk's waves.  At the end the chunk prints the seeds done and the
seeds still missing.  Relaunch the same command until it exits 0; a partial seed is rerun from scratch.
Exit codes: 0 the block is complete, 3 seeds are still missing (relaunch), 2 a configuration error.

gatool is imported before numpy and the work runs under ``if __name__ == "__main__":``, so every worker
takes the fork path with one BLAS thread (technical Section 3.6, F-0063).
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)                 # this checkout's gatool, ssga and toybwr
import gatool  # noqa: E402  (first: before anything imports numpy, so the workers fork with one BLAS thread)

import argparse  # noqa: E402
import multiprocessing as mp  # noqa: E402
import time  # noqa: E402

from gatool.runner import prepare  # noqa: E402
from gatool.settings import ConfigError, all_combinations, config_hash, seed_state  # noqa: E402

SEEDS = list(range(10))
EST_MIN = {240: 2.1, 560: 8.0, 764: 13.0}        # S-Table 20, slowest per-seed time per core (minutes)
VALID = [n for n, ok, _ in all_combinations() if ok]            # spec Table 2, rows 1 to 12
HEURISTICS_OFF = {"checkerboard": False, "twice_burned_periphery": False}
DEMO = [                                          # S§10.3 item 4: (folder name, configuration keywords)
    ("cp+ss+spe_pbpr-worst", dict(variant="cp+ss+spe", fom={"pbpr": {"states": "worst"}})),
    ("cp+ss+spe_fresh-first", dict(variant="cp+ss+spe", spe={"stages": [["fresh"], ["move", "fresh", "dmax"]]})),
    ("cp+ss+spe_top-k-elite-3", dict(variant="cp+ss+spe", ss={"top_k_elite": 3})),
    ("ref_heuristics-off", dict(variant="ref", heuristics=HEURISTICS_OFF)),
    ("cp_heuristics-off", dict(variant="cp", heuristics=HEURISTICS_OFF)),
]
BLOCKS = ("240", "240-demo", "560", "764")


def block_configs(block):
    """The configurations of a block.

    Args:
        block: one of ``BLOCKS``.

    Returns:
        (core, [(name, user configuration), ...]) in block order; each configuration is a ``gatool.config``
        dict with the core, seeds 0 to 9 and its output folder ``out_dir(block, name)``.

    Raises:
        KeyError: an unknown block.
    """
    if block not in BLOCKS:
        raise KeyError(block)
    core = 240 if block == "240-demo" else int(block)
    items = DEMO if block == "240-demo" else [(n, dict(variant=n)) for n in VALID]
    return core, [(name, gatool.config(core=core, seeds=list(SEEDS), run={"out": out_dir(block, name)}, **kw))
                  for name, kw in items]


def out_dir(block, name):
    """Output folder of one configuration: ``results/gatool/<block>/<name>`` under this checkout."""
    return os.path.join(ROOT, "results", "gatool", block, name)


def missing_seeds(user):
    """Seeds of configuration ``user`` that are not complete in its output folder.

    Validates the configuration (``runner.prepare``) to get its hash and model identifier, then asks
    ``settings.seed_state`` for each seed.  Raises ConfigError as ``gatool.run`` would (for example E9)."""
    cfg, _, model = prepare(user)
    h, od = config_hash(cfg), cfg["run"]["out"]
    return [s for s in cfg["run"]["seeds"] if seed_state(od, s, h, model.version) != "complete"]


def run_waves(tasks, workers, budget_s, estimate_s, run_wave, clock=time.monotonic, t0=None):
    """Run tasks in waves of ``workers``, starting a wave only if ``elapsed + wave estimate <= budget``.

    Args:
        tasks: the units of work (one seed each), in order.
        workers: wave size.
        budget_s: the chunk's budget in seconds.
        estimate_s: the wave estimate before any wave has run (seconds).
        run_wave: callable that runs one wave (a list of tasks) and returns when it is done.
        clock: time source in seconds (a stub in the unit test).
        t0: the chunk's start on ``clock`` (default: now).

    Returns:
        (the tasks of the waves that ran, the wall time of each wave in seconds).

    After a wave the estimate becomes the mean wall time of the waves run so far (technical Section 7.3).
    """
    t0 = clock() if t0 is None else t0
    est, times, done = estimate_s, [], []
    for i in range(0, len(tasks), workers):
        if clock() - t0 + est > budget_s:
            break
        w0 = clock()
        run_wave(tasks[i:i + workers])
        times.append(clock() - w0)
        est = sum(times) / len(times)
        done += tasks[i:i + workers]
    return done, times


def _run_group(user, seeds):
    """Child process: run ``seeds`` of one configuration through ``gatool.run``, one worker per seed.
    Exits 1 if a seed failed (its run_seed<k>.error.txt says why)."""
    user = dict(user, run=dict(user["run"], seeds=seeds, workers=len(seeds)))
    rows = gatool.run(user)
    sys.exit(1 if any("error" in r for r in rows) else 0)


def run_wave(wave):
    """Run one wave of (name, user configuration, seed) tasks: one process per configuration in the wave,
    all at once, each running its seeds in parallel; returns when every process has ended.  Configurations
    never share a folder, so no two processes write into one folder (runner.run's shortcut)."""
    groups = {}
    for name, user, seed in wave:
        groups.setdefault(name, (user, []))[1].append(seed)
    ctx = mp.get_context("fork")         # gatool came first, so the fork path (technical Section 3.6)
    procs = [ctx.Process(target=_run_group, args=g) for g in groups.values()]
    for p in procs:
        p.start()
    for p in procs:
        p.join()


def main(argv=None):
    """Run one chunk of a block.  Returns the exit code (0 complete, 3 seeds missing, 2 configuration error)."""
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--block", required=True, choices=BLOCKS, help="block to run")
    ap.add_argument("--budget-min", type=float, default=95.0, help="chunk budget in minutes (default 95)")
    ap.add_argument("--workers", type=int, default=4, help="seeds per wave (default 4)")
    a = ap.parse_args(argv)
    t0 = time.monotonic()
    core, configs = block_configs(a.block)
    try:
        tasks = [(name, user, s) for name, user in configs for s in missing_seeds(user)]
    except ConfigError as e:
        for c, m in e.errors:
            print(f"error {c}: {m}", file=sys.stderr)
        return 2
    print(f"block {a.block}: {len(tasks)} seeds missing at the start; budget {a.budget_min} min, "
          f"{a.workers} workers, first wave estimate {EST_MIN[core]} min", flush=True)
    done, times = run_waves(tasks, a.workers, 60 * a.budget_min, 60 * EST_MIN[core], run_wave, t0=t0)
    print(f"block {a.block}: {len(times)} waves in {(time.monotonic() - t0) / 60:.1f} min "
          f"(wave times, min: {', '.join(f'{t / 60:.1f}' for t in times)})")
    left = {name: missing_seeds(user) for name, user in configs}
    n_left = sum(map(len, left.values()))
    print(f"block {a.block}: seeds done {len(configs) * len(SEEDS) - n_left} of {len(configs) * len(SEEDS)}; "
          f"still missing {n_left}")
    for name, seeds in left.items():
        if seeds:
            print(f"  {name}: {seeds}")
    print("ALL DONE" if not n_left else "relaunch the same command to continue", flush=True)
    return 0 if not n_left else 3


if __name__ == "__main__":
    sys.exit(main())
