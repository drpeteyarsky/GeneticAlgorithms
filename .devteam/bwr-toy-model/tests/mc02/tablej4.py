"""MC2-B12 check of manual Table J-4 and the worked example (B-14.1, LOADINGS 3.2).

Usage: python -I tablej4.py <tree>
Reads Table J-4 from <tree>/docs/bwr-toy/manual/bwr-toy-manual.md and compares each row with the
three shipped data files at <tree>/toybwr/data and with round(formula, 6) (formulas J-1 to J-5,
written from the spec). Prints mismatches and a summary.
"""
import json, re, sys
tree = sys.argv[1]
md = open(f"{tree}/docs/bwr-toy/manual/bwr-toy-manual.md").read()
sec = md[md.index("Table: **Table J-4.**"):]
rows = [l.split("|")[1:-1] for l in sec.splitlines()[3:] if l.startswith("| ") and not l.startswith("| Type")]
rows = [[c.strip() for c in r] for r in rows][:42]
files = [json.load(open(f"{tree}/toybwr/data/{n}")) for n in ("bwr_toy_data.json", "bwr_toy_data_560.json", "bwr_toy_data_764.json")]
def ft(d):
    f = d["fuel_types"]; return f if isinstance(f, dict) else {x["name"]: x for x in f}
def formula(e, w, n, H=3.81, N=92, MU=180.0):
    AU = 1 / ((e / 100) / 235.0439299 + (1 - e / 100) / 238.0507882)
    mU = MU / N; mUO2 = mU * (AU + 2 * 15.999) / AU; mGd = mUO2 * w / (100 - w)
    return (e / 100) * MU / H, n * mGd / H
bad = 0
names = set()
for r in rows:
    name, e, w, n, u, g = r[0], float(r[1]), float(r[2]), int(r[3]), float(r[4]), float(r[5])
    names.add(name)
    for i, d in enumerate(files):
        t = ft(d)[name]
        got = (t["enrichment_wt_pct"], t["gd2o3_wt_pct"] or 0, t["n_gd_rods"], t["u235_kg_per_m"], t["gd2o3_kg_per_m"])
        if got != (e, w, n, u, g):
            bad += 1; print("MISMATCH", name, i, got, (e, w, n, u, g))
    fu, fg = formula(e, w, n)
    if (round(fu, 6), round(fg, 6)) != (u, g):
        bad += 1; print("FORMULA", name, round(fu, 6), round(fg, 6), u, g)
print("rows", len(rows), "distinct", len(names), "file types", len(ft(files[0])), "same set", names == set(ft(files[0])))
print("basis", [d.get("loading_basis") for d in files], "mass", [d["cycle"]["assembly_mass_tHM"] for d in files])
print("A worked", formula(4.2, 5.0, 8))
print("mismatches", bad)
