"""Harbor Claude, 2026-12-18 UTC. Read-only checks of Casper's tangency note.
No time stepping and no trajectories. Only closed-form values, static equilibria
and Taylor coefficients of the solution at t = 0 (power-series algebra)."""
import json
from mpmath import mp, mpf, pi, sin, cos, asin, log, sqrt, quad, radians, degrees, factorial

mp.dps = 40
P = pi / 4
out = {}

# 1. Axioma's chord bound and the bracket.
a, b = 1 - 1 / sqrt(2), (sqrt(2) - 1) / P
closed = P**3 * (1 - sqrt(2) + log(1 + sqrt(2))) / (4 * (sqrt(2) - 1))
numeric = quad(lambda v: v**2 / (2 * (a + b * v)), [0, P])
L_P = 0.245 * P**3 / (1 + 0.57 * P**2)
out["chord_bound_deg"] = float(degrees(closed))
out["chord_bound_quad_deg"] = float(degrees(numeric))
out["L_P_deg"] = float(degrees(L_P))
out["bracket_deg"] = [float(135 - degrees(closed)), float(135 - degrees(L_P))]
# concavity and chord of cos v - sin(P - v) on [0, P]
out["chord_end_values"] = [float(cos(0) - sin(P)), float(cos(P) - sin(0))]

# 2. Principal branch for the nine rings, and the bounds used after the tip.
rings = {}
for N in (12, 16, 20):
    for k in (0.5, 0.7, 0.9):
        kk = mpf(k)
        g = lambda q: asin(q / kk) + (N - 1) * asin(q) - 2 * pi
        lo, hi = mpf(0), kk
        for _ in range(160):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if g(m) < 0 else (lo, m)
        q = (lo + hi) / 2
        al, be = asin(q / kk), asin(q)
        m_ = N // 2
        E = [pi - (i + mpf(1) / 2) * be for i in range(m_)]
        rings[f"N={N} k={k}"] = {
            "sum_at_q_eq_k_deg": float(degrees(pi / 2 + (N - 1) * asin(kk))),
            "alpha_deg": float(degrees(al)), "beta_deg": float(degrees(be)),
            "E0_minus_135_deg": float(degrees(E[0]) - 135), "E1_minus_45_deg": float(degrees(E[1]) - 45),
            "E_last_minus_alpha_over_2": float(E[-1] - al / 2),
        }
out["rings"] = rings

# 3. Taylor coefficients at t = 0 (series algebra only) for the k-sensitivity order claim.
def series_solution(N, k, d, order):
    m = N // 2
    p = [[mpf(0)] * (order + 1) for _ in range(m)]
    p[0][0] = d
    def sincos(a, n):
        s = [sin(a[0])] + [mpf(0)] * n
        c = [cos(a[0])] + [mpf(0)] * n
        for j in range(1, n + 1):
            s[j] = sum(i * a[i] * c[j - i] for i in range(1, j + 1)) / j
            c[j] = -sum(i * a[i] * s[j - i] for i in range(1, j + 1)) / j
        return s
    for n in range(order):
        # coefficients 0..n of each b, then p_{n+1} = (b_i - b_{i+1})_n / (n + 1)
        b = []
        b.append([-v for v in sincos([2 * c for c in p[0][: n + 1]], n)])
        for i in range(1, m):
            b.append(sincos([p[i - 1][j] - p[i][j] for j in range(n + 1)], n))
        b.append([mpf(k) * v for v in sincos([2 * c for c in p[m - 1][: n + 1]], n)])
        for i in range(m):
            p[i][n + 1] = (b[i][n] - b[i + 1][n]) / (n + 1)
    return p

order_checks = {}
for N in (12, 16):
    d = radians(129)
    x1 = series_solution(N, 0.5, d, N + 1)[0]
    x2 = series_solution(N, 0.9, d, N + 1)[0]
    diff = [(x2[j] - x1[j]) / mpf("0.4") for j in range(N + 2)]
    first = next(j for j in range(N + 2) if abs(diff[j]) > mpf(10) ** -30)
    predicted = -sin(2 * d) / factorial(N - 1)
    order_checks[f"N={N}"] = {"first_k_dependent_order": first, "coefficient": float(diff[first]),
                              "predicted_-sin2d/(N-1)!": float(predicted)}
    # also check y ~ s t, z ~ s t^2/2
    p = series_solution(N, 0.7, d, 4)
    order_checks[f"N={N}"]["y1_z2_vs_sin_d"] = [float(p[1][1]), float(p[2][2] * 2), float(sin(d))]
out["k_order"] = order_checks
print(json.dumps(out, indent=1))
