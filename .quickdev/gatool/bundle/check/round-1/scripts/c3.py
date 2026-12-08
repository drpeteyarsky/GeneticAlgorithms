"""C3a, C3b, C3c: errors E1 to E12 (with `run`), several errors at once, warnings W1 to W5."""
import copy, glob, json, shutil
from common import *
D = "check/round-1/c3"
os.makedirs(D, exist_ok=True)
base = load("src/toybwr/data/bwr_toy_data.json")
noref = copy.deepcopy(base); noref.pop("reference_pattern")
json.dump(noref, open(f"{D}/noref.json", "w"))
three = copy.deepcopy(base); three["fuel_types"]["C"] = dict(base["fuel_types"]["B"], k0=1.06, cost_Musd=1.0, label="4.0 wt% U-235, 4 Gd rods")
json.dump(three, open(f"{D}/three_nodesc.json", "w"))
S = ["--seeds", "0"] + SHORT
ERR = {
 "E1": ["--variant", "spe"],
 "E2": ["--variant", "cp", "--set", "ref.relax=true"],
 "E3": ["--variant", "cp+spe", "--set", 'cp.mutation="gaussian"', "--set", "spe.debuts=[2]"],
 "E4": ["--variant", "cp+spe", "--set", "spe.debuts=[9]"],
 "E5": ["--variant", "cp+spe", "--set", "cp.freeze_dmax=true", "--set", "spe.debuts=[2]"],
 "E6": ["--variant", "ref", "--set", "ss.p_elite=0.3"],
 "E7": ["--variant", "ref", "--set", "ga.p_cross=1.5"],
 "E8": ["--variant", "ref", "--data", f"{D}/noref.json"],
 "E10": ["--variant", "ss", "--set", 'fom.cost_per_efpd.role="off"'],
 "E11": ["--variant", "ref", "--set", 'fom.k.form="asym"'],
 "E12": ["--variant", "cp", "--data", f"{D}/three_nodesc.json"],
 "E12b": ["--variant", "cp+spe", "--set", 'spe.frozen_design="Z"', "--set", "spe.debuts=[2]"],
}
ok_all = True
def nruns(od):
    return len(glob.glob(f"{od}/run_seed*.json"))
for code, args in ERR.items():
    od = f"{D}/{code}"
    rc, out = gatool(["run"] + args + S + ["--out", od])
    want = code[:3] if code != "E10" and code != "E11" and code != "E12" else code
    want = code.rstrip("b")
    ok = rc == 2 and f"{want}" in out and nruns(od) == 0
    ok_all &= ok
    print(f"$ python3 -m gatool run {' '.join(args + S)} --out {od}\n{out.strip()}\n[exit {rc}; run files {nruns(od)}] {want}: {'PASS' if ok else 'FAIL'}\n")
# E9: a first good run, then a different configuration into the same folder
od = f"{D}/E9"
rc1, out1 = gatool(["run", "--variant", "ref"] + S + ["--out", od])
before = sorted(os.listdir(od))
rc, out = gatool(["run", "--variant", "cp"] + S + ["--out", od])
after = sorted(os.listdir(od))
ok = rc1 == 0 and rc == 2 and "E9" in out and before == after and load(f"{od}/run_seed0.json")["variant"] == "ref"
ok_all &= ok
print(f"$ python3 -m gatool run --variant ref {' '.join(S)} --out {od}   [exit {rc1}]\n$ python3 -m gatool run --variant cp {' '.join(S)} --out {od}\n{out.strip()}\n[exit {rc}; folder unchanged {before == after}] E9: {'PASS' if ok else 'FAIL'}\n")
print("C3a:", "PASS" if ok_all else "FAIL")
# C3b
od = f"{D}/multi"
args = ["--variant", "cp+spe", "--set", "ref.relax=true", "--set", 'cp.mutation="gaussian"', "--set", "ga.p_cross=1.5", "--set", "spe.debuts=[2]"]
rc, out = gatool(["run"] + args + S + ["--out", od])
ok = rc == 2 and all(c in out for c in ("E2", "E3", "E7")) and nruns(od) == 0
print(f"$ python3 -m gatool run {' '.join(args + S)} --out {od}\n{out.strip()}\n[exit {rc}]\nC3b: {'PASS' if ok else 'FAIL'}\n")
# C3c
WARN = {
 "W1": ["--variant", "cp+ss"],
 "W2": ["--variant", "ss", "--set", 'fom.eoc.role="both"'],
 "W3": ["--preset", "ssga", "--set", "ss.top_k_elite=5"],
 "W4": ["--variant", "ref"],
 "W5": ["--variant", "af", "--set", 'fom.pbpr.form="linear"', "--set", 'fom.sdm.form="linear"'],
}
ok_all = True
for code, args in WARN.items():
    od = f"{D}/{code}"
    rc, out = gatool(["run"] + args + S + ["--out", od])
    f = f"{od}/run_seed0.json"
    stored = [w[0] for w in load(f)["warnings"]] if os.path.exists(f) else []
    ok = rc == 0 and f"warning {code}" in out and code in stored
    ok_all &= ok
    printed = [l for l in out.splitlines() if l.startswith("warning")]
    print(f"$ python3 -m gatool run {' '.join(args + S)} --out {od}\n" + "\n".join(printed) + f"\n[exit {rc}; warnings in run file {stored}] {code}: {'PASS' if ok else 'FAIL'}\n")
# extra observation: a verified combination on 240 does not get W1
rc, out = gatool(["run", "--preset", "reference", "--seeds", "0-4", "--set", "ga.n_gen=1", "--set", "ga.pop_size=6", "--set", "ga.n_cycles=2", "--out", f"{D}/noW1"])
print("observation: preset reference on 240 warns:", [l.split(":")[0] for l in out.splitlines() if l.startswith("warning")], "exit", rc)
print("C3c:", "PASS" if ok_all else "FAIL")
