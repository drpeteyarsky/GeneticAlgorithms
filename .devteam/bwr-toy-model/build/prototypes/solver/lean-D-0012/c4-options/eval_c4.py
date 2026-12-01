"""F-0226 evidence: one evaluate_population (240 core, 1 cycle) of the c4 export with C4 variants; min of 5 calls.

Not a judged timing (one process, no pairing). Variants: D-0009 (eigh every product), lapack/1 (L4),
hyb8/1 (eigh up to order 8, LAPACK above), and the same three with the test every 4 products (/4).
Also prints the summed products (largest row per solve) of the evaluation.
Usage: OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python3 -B eval_c4.py
"""
import os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import timing_worker as tw
import numpy as np
import lanczos_variants as LV
ch = tw.Child(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "c4"), "c4")
S = ch.bt._solvers
orig = S.lanczos
def hyb(J0):
    def f(a,b):
        m,jj=a.shape
        if jj<=J0:
            Tm=np.zeros((m,jj,jj)); ii=np.arange(jj); Tm[:,ii,ii]=a
            if jj>1: Tm[:,ii[:-1],ii[1:]]=b; Tm[:,ii[1:],ii[:-1]]=b
            ev,evec=np.linalg.eigh(Tm); return ev[:,-1], evec[:,:,-1]
        return LV._largest_ritz(a,b)
    return f
variants = {"D0009": orig,
  "lapack/1": lambda *a, **k: LV.lanczos_v(*a, **k, every=1, ritz=LV._largest_ritz),
  "hyb8/1": lambda *a, **k: LV.lanczos_v(*a, **k, every=1, ritz=hyb(8)),
  "eigh/4": lambda *a, **k: LV.lanczos_v(*a, **k, every=4, ritz=hyb(99)),
  "lapack/4": lambda *a, **k: LV.lanczos_v(*a, **k, every=4, ritz=LV._largest_ritz),
  "hyb8/4": lambda *a, **k: LV.lanczos_v(*a, **k, every=4, ritz=hyb(8))}
for P in (75, 1):
    ch.cmd_load(dict(core=240)); ch.cmd_pop(dict(P=P))
    res={}
    for name, fn in variants.items():
        S.lanczos = fn
        ch.m._solve_log=[]; ch.R.evaluate_population(ch.lay, ch.genomes, 1)
        its=sum(int(e["iterations"].max()) for e in ch.m._solve_log); ch.m._solve_log=None
        ts=[]
        for _ in range(5):
            t0=time.perf_counter(); ch.R.evaluate_population(ch.lay, ch.genomes, 1); ts.append(time.perf_counter()-t0)
        res[name]=(round(min(ts),4), its)
    print(P, res)
