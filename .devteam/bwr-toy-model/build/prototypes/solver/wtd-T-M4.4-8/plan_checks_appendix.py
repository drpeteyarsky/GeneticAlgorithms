import math

SIG_P, SIG_C, FIXED, C_OVER_R, K_FLOOR = 0.0372, 0.0, 1.5, 1.10, 3
C2 = {(240,1,1):.0270,(240,1,16):.0536,(240,1,64):.1465,(240,1,75):.1879,(240,1,256):.5461,
      (240,8,1):.3020,(240,8,16):.4519,(240,8,64):1.0812,(240,8,75):1.3147,(240,8,256):3.7868,
      (560,1,1):.0909,(560,1,16):.4008,(560,1,64):1.2978,(560,1,75):1.4433,(560,1,256):4.3046,
      (560,8,1):.8880,(560,8,16):2.8925,
      (764,1,1):.1353,(764,1,16):.6387,(764,1,64):2.3921,(764,1,75):2.8366,(764,1,256):8.8421,
      (764,8,1):1.1132,(764,8,16):5.3272}
C11_R = {(240,1,1):.032,(240,1,16):.068,(240,1,64):.148,(240,1,75):.159,(240,1,256):.438,
         (560,1,1):.099,(560,1,16):.296,(560,1,64):.996,(560,1,75):1.178,(560,1,256):3.506,
         (764,1,1):.148,(764,1,16):.574,(764,1,64):1.947,(764,1,75):2.285,(764,1,256):6.929,
         (240,8,1):.228,(240,8,16):.485,(240,8,64):1.041,(240,8,75):1.236,(240,8,256):3.217,
         (560,8,1):.799,(560,8,16):2.295,(764,8,1):1.201,(764,8,16):4.288}
Q = {(240,1,1):.203,(240,1,16):.25,(240,1,64):.19,(240,1,75):.25,(240,1,256):.214,
     (560,1,1):.25,(560,1,16):.239,(560,1,64):.161,(560,1,75):.088,(560,1,256):.042,
     (764,1,1):.164,(764,1,16):.164,(764,1,64):.105,(764,1,75):.068,(764,1,256):.068,
     (240,8,1):.233,(240,8,16):.139,(240,8,64):.094,(240,8,75):.126,(240,8,256):.107,
     (560,8,1):.117,(560,8,16):.123,(764,8,1):.155,(764,8,16):.092}

def r_est(core, P):
    if (core, 1, P) in C2:
        return C2[(core, 1, P)]
    pts = sorted(p for (c, y, p) in C2 if c == core and y == 1)
    lo = max([p for p in pts if p < P], default=None)
    hi = min([p for p in pts if p > P], default=None)
    if hi is None:
        lo, hi = pts[-2], pts[-1]
    a, b = C2[(core, 1, lo)], C2[(core, 1, hi)]
    return a + (b - a) * (P - lo) / (hi - lo)

def nearest(core, R, table):
    return min((k for k in table if k[0] == core), key=lambda k: abs(table[k] - R))

def design(q, g, n_rule, pair_s, overhead):
    a2, lim, best = (0.93 * q) ** 2, g * g / 4 - SIG_C ** 2, None
    for k in range(K_FLOOR, 200):
        room = k * lim - SIG_P ** 2
        if room <= 0:
            continue
        n = max(n_rule, math.floor(a2 / room) + 1)
        se = math.sqrt(SIG_C ** 2 + (SIG_P ** 2 + a2 / n) / k)
        t = k * (overhead + n * pair_s)
        if best is None or t < best[3] - 1e-9:
            best = (k, n, 2 * se, t)
    return best

judged = 0.0
for entry, core, P in [("patterns", c, p) for c in (240, 560, 764) for p in (75, 100)] + \
                      [("population", c, 75) for c in (240, 560, 764)]:
    R = r_est(core, P)
    a = b = (core, 1, P) if (core, 1, P) in Q else None
    if a is None:
        a, b = nearest(core, R, C2), nearest(core, R, C11_R)
    q = max(Q[a], Q[b])
    n_rule = max(7, math.ceil(10 / R))
    pair = R * (1 + C_OVER_R)
    k, n, two_se, t = design(q, 0.10, n_rule, pair, FIXED + pair)
    judged += t
    print(entry, core, P, round(R, 4), a, b, q, n_rule, f"{k} x {n}", f"{100*two_se:.2f}%", round(t),
          f"P(unresolved | 1.00) {0.5 * math.erfc(0.10 / (two_se / 2) / math.sqrt(2)):.1e}")
info = sum(FIXED + (R := r_est(c, P)) * 2.1 * (1 + max(7, math.ceil(10 / R)))
           for c in (240, 560, 764) for P in (1, 10, 300))
chk = sum(3 * (FIXED + (R := r_est(c, P) * C_OVER_R) + max(7, math.ceil(10 / R)) * R * 1.05)
          for c in (240, 560, 764) for P in (75, 100))
print(f"judged {judged:.0f} s, information {info:.0f} s, checks-alone {chk:.0f} s")
print(f"WT-b {chk:.0f} s; WT-d {judged + info + chk:.0f} s")
