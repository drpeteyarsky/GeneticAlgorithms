import json, sys
a, b = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
SC = ("L_efpd", "shortfall", "pbpr", "rpf_max", "sdm", "k_stuck", "R", "cost", "n_fresh", "cv")
for n in ("240", "560", "764"):
    A, B = a[n]["alone"], b[n]["alone"]
    print(f"\n{n} core ({a[n]['identifier']} -> {b[n]['identifier']})")
    for k in SC:
        x, y = float(A[k]), float(B[k])
        bx, by = a[n]["baseline_row0"].get(k), b[n]["baseline_row0"].get(k)
        agree = (f"{x:.6g}" == f"{float(bx):.6g}", f"{y:.6g}" == f"{float(by):.6g}")
        print(f"| {k} | {x:.6g} | {y:.6g} | {y - x:+.4g} | baseline row0 same at 6g: {agree}")
    for j, lim in enumerate(("bundle power", "SDM")):
        x, y = A["violations"][j], B["violations"][j]
        print(f"| violations, {lim} | {x:.6g} | {y:.6g} | {y - x:+.4g} |")
    for k in ("keff", "keff_rod", "rod_x"):
        for s in range(len(A[k])):
            print(f"| {k} state {s} | {A[k][s]:.6f} | {B[k][s]:.6f} | {B[k][s] - A[k][s]:+.4g} |")
    print(f"| n_solve_unconverged | {A['n_solve_unconverged']} | {B['n_solve_unconverged']} |")
    print(f"| search_converged all | {all(A['search_converged'])} | {all(B['search_converged'])} |")
