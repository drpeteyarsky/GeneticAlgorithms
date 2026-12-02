"""Write the malformed data files used by run_bad_inputs.sh from the current data file.
Run from the bundle root:  python3 evidence/bad-input/make_bad_inputs.py
Each file differs from data/bwr_toy_data.json in one way (named in the file name)."""
import copy
import json

D = "evidence/bad-input/"
base = json.load(open("data/bwr_toy_data.json"))
txt = json.dumps(base)
open(D + "truncated_data.json", "w").write(txt[:500])                     # cut off mid-file
d = copy.deepcopy(base); d["inventory"] = d["inventory"][:20]; json.dump(d, open(D + "short_inventory_data.json", "w"))
d = copy.deepcopy(base); d["limits"]["OLMCPR"] = "high"; json.dump(d, open(D + "wrong_type_data.json", "w"))
d = copy.deepcopy(base); d["fuel_types"]["A"]["k0"] = -1.0; json.dump(d, open(D + "out_of_range_kinf_data.json", "w"))
d = copy.deepcopy(base); d["control"]["mode"] = "random"; json.dump(d, open(D + "bad_control_mode_data.json", "w"))
d = copy.deepcopy(base); del d["control"]; json.dump(d, open(D + "missing_control_data.json", "w"))
print("wrote 6 malformed data files in", D)
