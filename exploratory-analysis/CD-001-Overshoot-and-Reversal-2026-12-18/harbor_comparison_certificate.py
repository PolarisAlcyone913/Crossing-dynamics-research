"""Harbor Claude's independent check of the B 125/130 deg comparison bounds (2026-12-18).

Written before reading Casper Lightborne's checker. Method differs from his:
mpmath interval arithmetic (outward rounding) over a uniform partition of [0, P],
with sinc enclosed by monotonicity on [0, pi] instead of Taylor bounds.

Hypothetical exceptional arrival (B, K_c = 1): x -> 3P, y -> P with x-dot >= 0, P = pi/4.
u = 3P - x, v = P - y, du/dv = (cos 2u - cos(v - u)) / (cos(v - u) - sin(y - z)),
0 <= z <= C y^2, C = 18/25.
F_- uses z = C y^2, F_+ uses z = 0. Claimed bounds L <= u <= H with
L = 0.245 v^3 / (1 + 0.57 v^2), H = (2/3) v^3 / (1 + 1.25 v).

Checks on every subinterval, after dividing by v^2:
  L: F_-(L, v)/v^2 - L'(v)/v^2 >= margin > 0
  H: H'(v)/v^2 - F_+(H, v)/v^2 >= margin > 0
  0 <= r <= 1/3 for r = b/v, and both denominators > 0.
Also: the ceiling inequality's quadratic and the second-order start condition.
"""
import json
import sys

from mpmath import iv, mpf, mp

iv.dps = 30
mp.dps = 30

P = iv.pi / 4
C = iv.mpf(18) / 25


def sinc_enclosure(t):
    """t is an interval inside [0, 1]; sinc is decreasing on [0, pi]."""
    a, b = mpf(t.a), mpf(t.b)
    assert a >= 0 and b <= 1.0001

    def s(x):
        if x == 0:
            return iv.mpf(1)
        xi = iv.mpf(x)
        return iv.sin(xi) / xi

    lo, hi = s(b), s(a)
    return iv.mpf([lo.a, hi.b])


def check(n):
    worst = {"L": None, "H": None}
    for i in range(n):
        v = iv.mpf([i, i + 1]) / n * P  # contains the exact subinterval
        y = P - v
        # L
        rL = iv.mpf("0.245") * v ** 2 / (1 + iv.mpf("0.57") * v ** 2)
        dL = iv.mpf("0.245") * (3 + iv.mpf("0.57") * v ** 2) / (1 + iv.mpf("0.57") * v ** 2) ** 2
        # H
        rH = (iv.mpf(2) / 3) * v ** 2 / (1 + iv.mpf("1.25") * v)
        dH = (iv.mpf(2) / 3) * (3 + iv.mpf("2.5") * v) / (1 + iv.mpf("1.25") * v) ** 2
        for name, r, db, zsin in (("L", rL, dL, iv.sin(y - C * y ** 2)), ("H", rH, dH, iv.sin(y))):
            assert r.a >= 0 and r.b <= mpf(1) / 3, (name, i)
            b = r * v
            num_over_v2 = (1 + r) * (1 - 3 * r) / 2 * sinc_enclosure(v * (1 + r) / 2) * sinc_enclosure(v * (1 - 3 * r) / 2)
            den = iv.cos(v - b) - zsin
            assert den.a > 0, (name, i)
            F = num_over_v2 / den
            margin = (F - db) if name == "L" else (db - F)
            lo = mpf(margin.a)
            if worst[name] is None or lo < worst[name][0]:
                worst[name] = (lo, i)
    return worst


def main():
    out = {}
    for n in (512, 2048):
        w = check(n)
        out[f"subintervals_{n}"] = {k: {"min_margin_lower_bound": float(v[0]), "at_subinterval": v[1]} for k, v in w.items()}
    # End values in degrees.
    Pm = mp.pi / 4
    L = mpf("0.245") * Pm ** 3 / (1 + mpf("0.57") * Pm ** 2)
    H = (mpf(2) / 3) * Pm ** 3 / (1 + mpf("1.25") * Pm)
    out["L(P)_deg"] = float(L * 180 / mp.pi)
    out["H(P)_deg"] = float(H * 180 / mp.pi)
    # Ceiling quadratic 0.01808 - 0.18432 y + 1.0368 y^2: discriminant.
    out["ceiling_quadratic_discriminant"] = float(mpf("0.18432") ** 2 - 4 * mpf("1.0368") * mpf("0.01808"))
    # Chord bound cos(P - y) >= 0.707 + 0.372 y on [0, P]: chord slope and intercept.
    out["chord_intercept_cosP"] = float(mp.cos(Pm))
    out["chord_slope"] = float((1 - mp.cos(Pm)) / Pm)
    # Second-order start of the ceiling z <= C y^2: needs sin|d| > 1/(2C) = 25/36.
    out["start_condition_needs_sin_d_gt"] = 25 / 36
    out["sin_125"] = float(mp.sin(mp.radians(125)))
    out["sin_130"] = float(mp.sin(mp.radians(130)))
    # Largest |d| where the start condition holds.
    out["start_condition_holds_up_to_deg"] = float(180 - mp.degrees(mp.asin(mpf(25) / 36)))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
