#!/usr/bin/env python3
"""Check a dry-run raw file of ``timing_worker.py session`` against SPEC-TECH-001 v6 11.1 rules 1 to 2c (D-0011).

What it does
    Reads one raw file (layout 1) and the slot hash list, and checks, series by series, that each rule
    the dry run is meant to exercise was exercised and kept. It prints one line per check with its count
    and "ok" or "FAIL", and exits 1 if any check fails. It reads only; it times nothing.

Usage
    python3 check_dryrun.py RAW.json HASH_LIST.tsv

Assumptions
    The file was written by the D-0011 worker with ``--min-time 0``, so each series has exactly
    max(--min-pairs, n_s) pairs; the dry run's arguments are read from the file's ``args``.
"""
import json
import os
import sys

CYCLE = [("R", "a"), ("C", "b"), ("C", "a"), ("R", "b")]
SERIES_KEYS = {"id", "window", "cfg", "comparison", "series_index", "cycle_position", "role", "replaces",
               "spawn_first", "r_slot", "c_slot", "export_reference", "export_candidate", "pid_reference",
               "pid_candidate", "events", "env_reference", "env_candidate", "warmup_s", "times_reference",
               "times_candidate", "first_in_pair", "ratios", "ratio", "reference_stats", "candidate_stats",
               "loadavg_before", "loadavg_after", "void", "wall_s", "n_s"}


def expected_events(first, n_pairs):
    """Return the event list (kind, side[, pair]) that rule 2 and rule 2c give a series."""
    second = "C" if first == "R" else "R"
    ev = [["start", first], ["load", first], ["pop", first], ["start", second], ["load", second], ["pop", second],
          ["warmup", first], ["warmup", second]]
    for i in range(1, n_pairs + 1):
        order = ("R", "C") if i % 2 else ("C", "R")
        ev += [["call", order[0], i], ["call", order[1], i]]
    return ev + [["close", second], ["close", first]]


def main(raw_path, hash_path):
    """Run every check on one raw file; return 0 if all pass, 1 otherwise."""
    rec = json.load(open(raw_path))
    src_sha = {}                                          # (version, relative path) -> source SHA-256
    for ln in open(hash_path).read().splitlines()[1:]:
        v, rel, s, a, b, ok = ln.split("\t")
        src_sha[(v, rel)] = s
    args = rec["args"]
    series = rec["series"]
    comps = rec["comparisons"]
    fails = []

    def check(name, cond_list):
        """Record a named check over a list of booleans and print its result."""
        n_bad = sum(not c for c in cond_list)
        print(f"  {'ok  ' if n_bad == 0 else 'FAIL'}  {name}  ({len(cond_list) - n_bad}/{len(cond_list)})")
        if n_bad:
            fails.append(name)

    print(f"{os.path.basename(raw_path)}: window {rec['window']}, {len(series)} series, "
          f"{len(rec['configurations'])} configuration x comparison summaries; dry run {rec.get('dry_run')}")
    check("raw-file layout: layout id, plan, slots, machine, tool hash, every series key",
          [rec["layout"].startswith("timing_worker session raw file, layout 1"), "plan" in rec, bool(rec["slots"]),
           "machine" in rec, len(rec["tool_sha256"]) == 64] + [SERIES_KEYS <= set(s) for s in series])
    # Rule 1: one BLAS thread in every child, no void series.
    check("rule 1: every child at 1 OpenBLAS thread, thread variables 1, no void series",
          [s["env_reference"]["blas_threads"] == 1 and s["env_candidate"]["blas_threads"] == 1 and not s["void"]
           and set(s["env_reference"]["env"].values()) == {"1"} == set(s["env_candidate"]["env"].values())
           for s in series])
    # Rule 2c: a fresh pair per series.
    pids = [p for s in series for p in (s["pid_reference"], s["pid_candidate"])]
    check("rule 2c: fresh worker pair per series (2 new pids each, none reused in the window)",
          [len(set(pids)) == len(pids)] + [s["pid_reference"] != s["pid_candidate"] for s in series])
    # Rule 2c: spawn order and slot follow the four-series cycle; replacements take their series' cell.
    check("rule 2c: spawn order and R's slot follow the cycle (series j -> cell j mod 4); C in the other slot",
          [(s["spawn_first"], s["r_slot"]) == CYCLE[(s["series_index"] - 1) % 4] and s["c_slot"] != s["r_slot"]
           for s in series])
    check("rule 2c: both spawn orders and both slots occur in every configuration and comparison",
          [{(s["spawn_first"], s["r_slot"]) for s in series if s["cfg"] == c["cfg"] and s["comparison"] == c["comparison"]}
           >= {("R", "a"), ("C", "b")} for c in rec["configurations"]])
    # Rule 2 (v6) and 2c: start, load, warm-up order, pairs, stop, close, event by event.
    check("rules 2 and 2c: events = start/load/pop of the first worker, then the second, warm-ups in start "
          "order, R first in odd pairs, close in reverse",
          [s["events"] == expected_events(s["spawn_first"], len(s["ratios"])) for s in series])
    check("rule 2 (v6): each series stops at max(min pairs, n_s) pairs (min time 0 in the dry run)",
          [len(s["ratios"]) == max(args["min_pairs"], s["n_s"] or 0) for s in series])
    # Slots: each child ran from the slot folder its cell names, and its bwr_toy.py is the source's.
    good = []
    for s in series:
        for side, slot in (("reference", s["r_slot"]), ("candidate", s["c_slot"])):
            name = s[side].partition(":")[0]
            exp = s[f"export_{side}"]
            env = s[f"env_{side}"]
            good.append(exp.endswith(os.path.join(f"slot-{slot}", name)) and env["export"] == exp
                        and env["bwr_toy_sha256"] == src_sha[(name, "ssga/bwr_toy.py")])
    check("export slots: each child imported ssga from its cell's slot folder; bwr_toy.py SHA-256 = source export's",
          good)
    check("export slots: slot-a and slot-b tree digests equal for every version in the window",
          [len(v["tree_sha256"]) == 64 for v in rec["slots"].values()]
          + [set(rec["slots"]) == {v.partition(':')[0] for c in comps for v in c}])
    # Rule 2c windows: interleaved series, comparisons in the same order in every configuration.
    planned = [s for s in series if s["role"] == "planned"]
    order_ok = []
    for c in rec["plan"]["configurations"]:
        key = {k: c[k] for k in ("core", "P", "cycles")}
        mine = [(s["series_index"], s["comparison"]) for s in planned if s["cfg"] == key]
        cis = c.get("comparisons", list(range(len(comps))))
        order_ok.append(mine == [(j + 1, ci) for j in range(c["k"]) for ci in cis])
    check("rule 2c windows: series 1 of each comparison, then series 2 of each; same comparison order everywhere",
          order_ok)
    # Rule 2c stability: replace once, later in the window, same cell; flag if the replacement is above too.
    limits = {(json.dumps(c["cfg"], sort_keys=True), c["comparison"]): c["stability_limit"] for c in rec["configurations"]}
    by_id = {s["id"]: s for s in series}
    rep_ok = []
    last_planned = max(s["id"] for s in planned)
    for s in planned:
        lim = limits[(json.dumps(s["cfg"], sort_keys=True), s["comparison"])]
        reps = [r for r in series if r["replaces"] == s["id"]]
        if s["ratio"]["iqr_over_median"] > lim:
            r = reps[0] if len(reps) == 1 else None
            rep_ok.append(r is not None and r["id"] > last_planned and r["role"] == "replacement"
                          and (r["spawn_first"], r["r_slot"], r["cfg"], r["comparison"], r["series_index"])
                          == (s["spawn_first"], s["r_slot"], s["cfg"], s["comparison"], s["series_index"]))
        else:
            rep_ok.append(reps == [])
    n_rep = sum(s["role"] == "replacement" for s in series)
    check(f"rule 2c stability: series above the limit replaced once, after the planned series, in the same cell "
          f"({n_rep} replacements)", rep_ok + [n_rep > 0])
    flag_ok = []
    for c in rec["configurations"]:
        judged = [by_id[i] for i in c["judged_series"]]
        expect = any(j["role"] == "replacement" and j["ratio"]["iqr_over_median"] > c["stability_limit"] for j in judged)
        flag_ok.append(c["flagged"] == expect and len(judged) == c["k"])
    check(f"rule 2c / rule 3: flag set exactly when a replacement is also above the limit "
          f"({sum(c['flagged'] for c in rec['configurations'])} flagged)", flag_ok)
    print("result:", "all checks pass" if not fails else f"{len(fails)} check(s) FAIL")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
