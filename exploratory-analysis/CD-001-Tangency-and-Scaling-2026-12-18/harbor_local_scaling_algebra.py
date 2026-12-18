"""Harbor Claude, 2026-12-18 UTC. Pure algebra on model polynomials, no dynamics.
For -Delta_dot = 4A^2 d^2 - B^2 t^2 + cubic + quartic terms in (t, d), compute
D/(W S) and (S_peak - S)/S as d shrinks, to see the order of the corrections."""
from mpmath import mp, mpf, findroot, quad, diff, log
import json, random
mp.dps = 40
random.seed(7)
A, B = mpf("0.8"), mpf("0.6")
c = {k: mpf(random.uniform(-2, 2)) for k in ["t3", "t2d", "td2", "d3", "t4", "t3d", "t2d2", "td3", "d4"]}

def g_factory(kill_td2):
    def g(t, d):
        v = 4 * A**2 * d**2 - B**2 * t**2
        v += c["t3"] * t**3 + c["t2d"] * t**2 * d + (0 if kill_td2 else c["td2"]) * t * d**2 + c["d3"] * d**3
        v += c["t4"] * t**4 + c["t3d"] * t**3 * d + c["t2d2"] * t**2 * d**2 + c["td3"] * t * d**3 + c["d4"] * d**4
        return v
    return g

def measures(g, d):
    t0 = 2 * A * abs(d) / B
    lo = findroot(lambda t: g(t, d), -t0)
    hi = findroot(lambda t: g(t, d), t0)
    W, S = hi - lo, g(0, d)
    D = quad(lambda t: g(t, d), [lo, hi])
    tp = findroot(lambda t: diff(lambda s: g(s, d), t), 0)
    return D / (W * S), (g(tp, d) - S) / S

res = {}
for kill in (False, True):
    g = g_factory(kill)
    rows = []
    for d in [mpf(1) / 2**j for j in range(4, 9)]:
        r, s = measures(g, d)
        rows.append({"delta": float(d), "ratio_minus_2/3": float(r - mpf(2) / 3), "peak_rel": float(s)})
    # observed orders from successive halvings
    def order(key):
        return [float(log(abs(mpf(rows[i][key]) / mpf(rows[i + 1][key])), 2)) for i in range(len(rows) - 1)]
    res["t*d^2 term removed" if kill else "generic cubic"] = {"rows": rows, "order_ratio": order("ratio_minus_2/3"), "order_peak": order("peak_rel")}
print(json.dumps(res, indent=1))
