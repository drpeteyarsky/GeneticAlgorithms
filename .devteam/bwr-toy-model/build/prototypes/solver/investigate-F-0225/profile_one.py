"""F-0225: cProfile one evaluate_population call (after one warm-up) of an export, through timing_worker.Child.
Usage (fresh process, 1 BLAS thread set by caller): python3 -B profile_one.py EXPORT[:SOLVER] P OUT.prof
"""
import cProfile, os, pstats, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import timing_worker as tw
spec, P, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
label, export, solver = tw.resolve_version(spec)
t0 = time.perf_counter()
ch = tw.Child(export, solver)
t_imp = time.perf_counter() - t0
ch.cmd_load(dict(core=240)); ch.cmd_pop(dict(P=P))
ch.R.evaluate_population(ch.lay, ch.genomes, 1)               # warm-up
t0 = time.perf_counter(); ch.R.evaluate_population(ch.lay, ch.genomes, 1); t_plain = time.perf_counter() - t0
pr = cProfile.Profile(); pr.enable(); ch.R.evaluate_population(ch.lay, ch.genomes, 1); pr.disable()
pr.dump_stats(out)
print(f"{spec} P={P}: import {t_imp:.3f} s, untimed-profile call {t_plain:.4f} s, n_pos {ch.m.n_pos}, solver {getattr(ch.m,'_solver',None)}")
st = pstats.Stats(pr); st.sort_stats("tottime").print_stats(14)
