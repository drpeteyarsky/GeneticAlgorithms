"""Make the synthetic three-fuel-type data file for the fuel-library test (success-test S5).

Purpose: a data file that toybwr accepts with a third fresh fuel type C, so that every valid gatool
combination can be run on a library of three types.
Inputs: src/toybwr/data/bwr_toy_data.json (the released 240-bundle file, copied unchanged with toybwr).
Assumptions (made-up data): type C lies between A and B: 3.9 wt% U-235 and 6 Gd rods, with k-inf
curve parameters and cost between those of A and B.  The inventory and reference pattern are
unchanged (only A and B), so the regions and cycle 1 are the 240 core's.  Its numbers are not
physics; it tests only that nothing in the tool assumes two types.
Run from the bundle root:  python3 calcs/make_3type_data.py   (writes data/bwr_toy_data_3types.json)
"""
import json
import os

src = os.path.join("src", "toybwr", "data", "bwr_toy_data.json")
with open(src) as f:
    d = json.load(f)
a, b = d["fuel_types"]["A"], d["fuel_types"]["B"]
c = {k: round((a[k] + b[k]) / 2, 6) for k in a if k != "label"}
c["label"] = "3.9 wt% U-235, 6 Gd rods"
d["fuel_types"]["C"] = c
d["about"] = "SYNTHETIC test file made by calcs/make_3type_data.py from the 240-assembly toy file: adds fuel type C."
with open(os.path.join("data", "bwr_toy_data_3types.json"), "w") as f:
    json.dump(d, f, indent=1)
print("type C:", c)
