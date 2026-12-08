"""C4a: a weight, form or role change moves the selection fitness or the appeal, never F_ref."""
import numpy as np
import gatool
from gatool.settings import resolve, data_path
from gatool.fom import make_fitness
from gatool.genomes import RefGenome
from toybwr import ToyBWR
model = None
def evalpop(variant, fom):
    global model
    cfg, info = resolve(gatool.config(variant=variant, fom=fom))
    cfg["ga"]["n_cycles"] = 8
    if model is None:
        model = ToyBWR(data_path(cfg))
    comp = RefGenome(model, cfg, make_fitness(cfg["fom"], model))
    pop = comp.init_population(np.random.default_rng(0), 8, ())
    res = comp.evaluate(pop)
    return np.array([r["F"] for r in res]), np.array([r["F_ref"] for r in res]), np.array([r.get("appeal", np.nan) for r in res])
F0, R0, _ = evalpop("ref", {})
ok = True
for name, fom in [("(i) fom.sdm.w=300", {"sdm": {"w": 300.0}}), ("(ii) fom.sdm.form=asym", {"sdm": {"form": "asym"}})]:
    F, R, _ = evalpop("ref", fom)
    c = bool(np.any(np.abs(F - F0) > 1e-9)); u = bool(np.all(np.abs(R - R0) <= 1e-9))
    ok &= c and u
    print(f"{name}: selection F changed {c} (max |dF| {np.max(np.abs(F-F0)):.4g}); F_ref unchanged {u} (max |dF_ref| {np.max(np.abs(R-R0)):.3g})")
Fs, Rs, As = evalpop("ss", {})
Fa, Ra, Aa = evalpop("ss", {"sdm": {"role": "appeal"}})
c = bool(np.any(np.abs(Aa - As) > 1e-9)); u = bool(np.all(np.abs(Ra - Rs) <= 1e-9)) and bool(np.all(np.abs(Rs - R0) <= 1e-9))
ok &= c and u
print(f"(iii) ss with fom.sdm.role=appeal: appeal changed {c} (max |dA| {np.nanmax(np.abs(Aa-As)):.4g}); selection F changed {bool(np.any(np.abs(Fa-Fs)>1e-9))}; F_ref unchanged {u}")
print("C4a:", "PASS" if ok else "FAIL")
