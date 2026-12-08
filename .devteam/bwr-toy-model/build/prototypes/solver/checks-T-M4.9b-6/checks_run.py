"""Checks-alone row only, on T2 (CALC-004 v4 part C; D-0036, Team Lead ruling after P2d).

Uses wtd_run.py unchanged (the part A driver): the same checks_series, CHECKS table, rule 3
(a series above IQR / median 0.25 is replaced once, after the planned series) and verdict_checks
(SPEC-COMP-M4.3-CHECKS 8.4: pass when F <= 0.02; an unresolved configuration is rerun once).
Only the stage differs: the paired rows of WT-d are not run.  Usage:
    python3 -B checks_run.py --out checks.jsonl
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wtd_run as w  # noqa: E402


def stage_checks(raw):
    """The checks-alone series of wtd_run.stage_wtd, alone: series, replacements, then reruns."""
    recs = {}
    for core, P in w.CHECKS:
        recs[("checks", core, P)] = [w.checks_series(raw, "checks", core, P, j + 1, "ab"[j % 2], "series")
                                     for j in range(3)]
    for key, rs in recs.items():
        for j, r in enumerate(list(rs)):
            if r["iqr_med"] > w.STAB:
                rs[j] = w.checks_series(raw, "checks", key[1], key[2], r["series"], r["slot"], "replacement")
    for key, rs in recs.items():
        v = w.verdict_checks(rs)
        raw.write(dict(kind="verdict", key=list(key), value=v[0], se=v[1], verdict=v[2], round=1))
        print(f"verdict {key}: F {v[0]:.6f} SE {v[1]:.6f} {v[2]}", flush=True)
        if v[2] == "unresolved":
            rr = [w.checks_series(raw, "checks", key[1], key[2], j + 1, "ab"[j % 2], "rerun") for j in range(3)]
            v2 = w.verdict_checks(rr)
            raw.write(dict(kind="verdict", key=list(key), value=v2[0], se=v2[1], verdict=v2[2], round=2))
    raw.write(dict(kind="footer", utc_end=w.now(), loadavg_end=list(os.getloadavg())))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    raw = w.Raw(a.out)
    w.header(raw, "checks")
    stage_checks(raw)
