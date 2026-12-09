"""MC2-B12 check: every loadings message quoted in the docs is what the model prints (B-14.3, B-14.4, B-14.5).

Usage: python -I messages.py <tree_code> <tree_docs> <tree_2.1.0> <workdir>
Builds edited copies of the shipped 240 file (named bwr_toy_data.json, or my_core.json / old.json for
the 2.1.0 file), triggers each error, and checks that the end of str(error) appears verbatim, in
backticks, in the manual and in the user guide. Prints one line per case.
"""
import copy, json, os, sys
code, docs, old, work = sys.argv[1:5]
sys.path.insert(0, code)
from toybwr import ToyBWR, ToyBWRInputError
man = open(f"{docs}/docs/bwr-toy/manual/bwr-toy-manual.md").read()
ug = open(f"{docs}/docs/bwr-toy/user-guide/bwr-toy-user-guide.md").read()
base = json.load(open(f"{code}/toybwr/data/bwr_toy_data.json"))
def ft(d): return d["fuel_types"] if isinstance(d["fuel_types"], dict) else {x["name"]: x for x in d["fuel_types"]}
def build(edit, name="bwr_toy_data.json", src=None):
    d = copy.deepcopy(src if src is not None else base); edit(d)
    os.makedirs(work, exist_ok=True); p = os.path.join(work, name)
    json.dump(d, open(p, "w"), indent=1); return p
def err(f):
    try: f(); return None
    except ToyBWRInputError as e:
        assert isinstance(e, ValueError); return str(e)
def doc_has(msg, both=True):
    return (f"`{msg}`" in man, f"`{msg}`" in ug)
def pop(d, *ks):
    t = d
    for k in ks[:-1]: t = t[k] if not isinstance(t, list) else t
    t.pop(ks[-1])
def T(d, n): return ft(d)[n]
cases = [
 ("block as list", lambda d: d.__setitem__("loading_basis", [3.81, 92]), "bwr_toy_data.json: loading_basis must be an object; got list"),
 ("drop n_fuel_rods", lambda d: d["loading_basis"].pop("n_fuel_rods"), "bwr_toy_data.json: missing key 'loading_basis.n_fuel_rods'"),
 ("height 0", lambda d: d["loading_basis"].__setitem__("active_height_m", 0), "bwr_toy_data.json: loading_basis.active_height_m must be a number > 0; got 0"),
 ("rods 92.5", lambda d: d["loading_basis"].__setitem__("n_fuel_rods", 92.5), "bwr_toy_data.json: loading_basis.n_fuel_rods must be an integer > 0; got 92.5"),
 ("no block", lambda d: d.pop("loading_basis"), "bwr_toy_data.json: fuel_types.A has u235_kg_per_m but the file has no loading_basis; add the block or remove the loadings"),
 ("drop A gd", lambda d: T(d, "A").pop("gd2o3_kg_per_m"), "bwr_toy_data.json: missing key 'fuel_types.A.gd2o3_kg_per_m' (the file has loading_basis, so every fuel type has both loadings)"),
 ("A no descriptors", lambda d: [T(d, "A").pop(k, None) for k in ("library", "enrichment_wt_pct", "gd2o3_wt_pct", "n_gd_rods")], "bwr_toy_data.json: fuel_types.A has no enrichment_wt_pct, gd2o3_wt_pct or n_gd_rods; a file with loading_basis describes every fuel type"),
 ("A wt% null", lambda d: T(d, "A").__setitem__("gd2o3_wt_pct", None), "bwr_toy_data.json: fuel_types.A has gd2o3_wt_pct null, so its Gd2O3 loading cannot be checked; a file with loading_basis states gd2o3_wt_pct"),
 ("rods 10", lambda d: d["loading_basis"].__setitem__("n_fuel_rods", 10), "bwr_toy_data.json: fuel_types.E42G2 has n_gd_rods 12, more than loading_basis.n_fuel_rods 10"),
 ("A U null", lambda d: T(d, "A").__setitem__("u235_kg_per_m", None), "bwr_toy_data.json: fuel_types.A.u235_kg_per_m must be a number >= 0; got null"),
 ("E45G4 e 4.6", lambda d: T(d, "E45G4").__setitem__("enrichment_wt_pct", 4.6), "bwr_toy_data.json: fuel_types.E45G4.u235_kg_per_m is 2.125984, but enrichment_wt_pct 4.6, gd2o3_wt_pct 4, n_gd_rods 12 and loading_basis give 2.173228 (tolerance 1e-06 kg/m)"),
 ("A gd 0.24531", lambda d: T(d, "A").__setitem__("gd2o3_kg_per_m", 0.24531), "bwr_toy_data.json: fuel_types.A.gd2o3_kg_per_m is 0.24531, but enrichment_wt_pct 4.2, gd2o3_wt_pct 5.0, n_gd_rods 8 and loading_basis give 0.245299 (tolerance 1e-06 kg/m)"),
]
ok = True
for name, edit, doc in cases:
    p = build(edit); e = err(lambda: ToyBWR(p))
    good = e is not None and e.endswith(doc)
    ok &= good and all(doc_has(doc))
    print(f"{name}: model {'==' if good else '!='} doc; in manual/guide {doc_has(doc)}; got {e!r}" if not good else f"{name}: model == doc; in manual/guide {doc_has(doc)}")
m = ToyBWR(f"{code}/toybwr/data/bwr_toy_data.json")
fl = [("int", lambda: m.fuel_loadings(3), "ToyBWR.fuel_loadings(types) [bwr_toy_data.json]: types must be None or a list of fuel-type names; got int"),
      ("str", lambda: m.fuel_loadings("E45G4"), "ToyBWR.fuel_loadings(types) [bwr_toy_data.json]: types must be None or a list of fuel-type names; got the str 'E45G4' (write ['E45G4'])"),
      ("[3]", lambda: m.fuel_loadings([3]), "ToyBWR.fuel_loadings(types) [bwr_toy_data.json]: types[0] must be a fuel-type name (str); got 3")]
for name, f, doc in fl:
    e = err(f); good = e == doc; ok &= good and all(doc_has(doc))
    print(f"fuel_loadings {name}: model {'==' if good else '!='} doc; in manual/guide {doc_has(doc)}" + ("" if good else f"; got {e!r}"))
e = err(lambda: m.fuel_loadings(["A", "E45G9"]))
pre = "ToyBWR.fuel_loadings(types) [bwr_toy_data.json]: types[1] 'E45G9' is not a fuel type of this data file (defined: A, B, E42G0, "
good = e.startswith(pre) and e.endswith(", E49G8)") and len(e.split("(defined: ")[1].rstrip(")").split(", ")) == 42
docmsg = pre + "..., E49G8)"
ok &= good and all(doc_has(docmsg))
print(f"fuel_loadings unknown: model form {'ok' if good else 'BAD'} (42 names); doc (shortened) in manual/guide {doc_has(docmsg)}")
oldd = json.load(open(f"{old}/toybwr/data/bwr_toy_data.json"))
for fname, where in (("my_core.json", "manual"), ("old.json", "guide")):
    p = build(lambda d: None, fname, oldd); mo = ToyBWR(p); e = err(lambda: mo.fuel_loadings())
    doc = f"ToyBWR.fuel_loadings(types) [{fname}]: the data file has no assembly loadings (no loading_basis); data files before 2.2.0 have none"
    good = e == doc; h = doc_has(doc); ok &= good and (h[0] if where == "manual" else h[1])
    print(f"2.1.0 file as {fname}: model {'==' if good else '!='} doc; in manual/guide {h}" + ("" if good else f"; got {e!r}"))
print("ALL OK" if ok else "SOME CHECK FAILED")
