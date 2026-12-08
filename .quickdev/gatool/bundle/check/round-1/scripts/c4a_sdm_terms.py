"""Probe for the C4a adaptation: the SDM term and SDM of the 8 drawn genomes (default fom)."""
import numpy as np, gatool
from gatool.settings import resolve, data_path
from gatool.fom import make_fitness
from gatool.genomes import RefGenome
from toybwr import ToyBWR
cfg, _ = resolve(gatool.config(variant="ref"))
m = ToyBWR(data_path(cfg))
comp = RefGenome(m, cfg, make_fitness(cfg["fom"], m))
res = comp.evaluate(comp.init_population(np.random.default_rng(0), 8, ()))
print("t_sdm:", [round(float(r["t_sdm"]), 6) for r in res]); print("sdm:", [round(float(r["sdm"]), 4) for r in res], "SDM_min", m.lim["SDM_min"])
