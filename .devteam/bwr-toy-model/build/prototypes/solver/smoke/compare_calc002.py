#!/usr/bin/env python3
"""Compare a ``timing_worker.py profile`` result with CALC-002's recorded call-site tables (T-M3.3-2 smoke).

What it does
    Reads the two printed tables of CALC-002 v2 (``build/calcs/CALC-002-solver-cost-profile.ipynb``):
    the item 2 table of calls per call site and dense products (code cell 28) and the table of
    iterations per call (code cell 30). Rebuilds both tables, with the same formatting, from the
    seam profile and compares them cell by cell as text. Counts are exact; the iteration means are
    compared at CALC-002's printed precision (one decimal), the maxima exactly.

Usage
    python compare_calc002.py PROFILE.json CALC-002.ipynb

Returns
    Exit status 0 if every cell matches, 1 otherwise. Prints each mismatch.

Assumptions
    CALC-002 v2's cell order and table layout, as recorded in its outputs (version 2 of the
    notebook was not rerun after version 1, so its outputs are the version 1 run).
"""
import json
import sys

GROUPS = {"Haling": ["haling"], "state": ["state_aro", "state_aro/pred"],
          "crit": ["crit_search", "crit_search/pred"], "SDM": ["cold_sdm"]}


def table_rows(nb, cell):
    """Return the data rows of the first text table printed by code cell ``cell`` as lists of cells.

    Cells are separated by runs of two or more spaces, as CALC-002's ``table`` helper prints them.
    """
    text = "".join("".join(o.get("text", "")) for o in nb["cells"][cell].get("outputs", []))
    lines = text.splitlines()
    start = next(i for i, ln in enumerate(lines) if set(ln.replace(" ", "")) == {"-"}) + 1
    rows = []
    for ln in lines[start:]:
        if not ln.strip():
            break
        rows.append([c for c in ln.strip().split("  ") if c.strip()])
    return [[c.strip() for c in r] for r in rows]


def site(rec, s, field):
    """Return one field of one site's summary, 0 when the site made no calls."""
    return rec["sites"].get(s, {}).get(field, 0)


def ours(profile):
    """Rebuild CALC-002's two tables from a seam profile: {(core, cycles, P): (counts row, iterations row)}."""
    out = {}
    for c in profile["cores"]:
        for rec in c["jobs"]:
            cnt = {g: [site(rec, s, "calls") for s in ss] for g, ss in GROUPS.items()}
            total = sum(sum(v) for v in cnt.values())
            row1 = [str(c["core"]), str(rec["cycles"]), str(rec["P"]), str(cnt["Haling"][0]),
                    f"{cnt['state'][0]}+{cnt['state'][1]}", f"{cnt['crit'][0]}+{cnt['crit'][1]}",
                    str(cnt["SDM"][0]), str(total), str(rec["prod_calls"])]
            row2 = [str(c["core"]), str(rec["cycles"]), str(rec["P"])]
            for g, ss in GROUPS.items():
                n = sum(site(rec, s, "calls") for s in ss)
                its = sum(site(rec, s, "it_sum") for s in ss)
                mx = max(site(rec, s, "it_max") for s in ss)
                rws = sum(site(rec, s, "rows_mean") * site(rec, s, "calls") for s in ss)
                row2.append(f"{its / n:.1f} / {mx}" if n else "-")
                if g == "crit":
                    row2.append(f"{rws / n:.1f}" if n else "-")
            out[(c["core"], rec["cycles"], rec["P"])] = (row1, row2)
    return out


def main(argv):
    """Compare and print the result; return the exit status."""
    profile = json.load(open(argv[1]))
    nb = json.load(open(argv[2]))
    counts, iters = table_rows(nb, 28), table_rows(nb, 30)
    mine = ours(profile)
    bad = 0
    n = 0
    for theirs, idx in ((counts, 0), (iters, 1)):
        for row in theirs:
            key = (int(row[0]), int(row[1]), int(row[2]))
            n += 1
            if key not in mine:
                print("missing in profile:", key)
                bad += 1
                continue
            if mine[key][idx] != row:
                print("mismatch", key, "\n  CALC-002:", row, "\n  seam    :", mine[key][idx])
                bad += 1
    cap = sum(v["cap_hits"] for c in profile["cores"] for j in c["jobs"] for v in j["sites"].values())
    print(f"compared {n} rows ({len(counts)} call-count rows, {len(iters)} iteration rows): {bad} mismatches")
    print(f"cap hits in the profile: {cap}")
    print("solver:", sorted({c["solver"] for c in profile["cores"]}), " BLAS threads:",
          sorted({c["env"]["blas_threads"] for c in profile["cores"]}))
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
