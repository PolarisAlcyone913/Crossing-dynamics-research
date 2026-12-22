"""Independent Taylor-jet computation for the weak-edge ring (my own code).

Method: Picard iteration on truncated power series in t, with exact
coefficients in Q(sqrt3)[k, lam] (or Q(sqrt3)[k] for numeric lag).
Phase deviations y_i(t) = theta_i(t) - theta_i(0); sin/cos of the gap
deviation via truncated Maclaurin series. No code from the packet is used.
"""
import sympy as sp
from sympy import QQ, sqrt
from sympy.polys.rings import ring
from math import factorial

K3 = QQ.algebraic_field(sqrt(3))
R, t, k, lam = ring("t,k,lam", K3)
S3 = R(K3.from_sympy(sqrt(3)))


def trunc(p, M):
    return R.from_dict({mon: c for mon, c in p.items() if mon[0] <= M}) if p else R(0)


def mul(a, b, M):
    return trunc(a * b, M)


def sincos_series(y, M):
    """sin(y), cos(y) for series y with y(0)=0, truncated at t^M."""
    s, c = R(0), R(1)
    pw = R(1)
    for n in range(1, M + 1):
        pw = mul(pw, y, M)
        if not pw:
            break
        coef = R(K3.from_sympy(sp.Rational(1, factorial(n))))
        term = pw * coef
        if n % 2 == 1:
            s += term if n % 4 == 1 else -term
        else:
            c += term if n % 4 == 0 else -term
    return s, c


def integrate(p):
    out = {}
    for mon, c in p.items():
        e = mon[0] + 1
        out[(e,) + mon[1:]] = c * K3.from_sympy(sp.Rational(1, e))
    return R.from_dict(out) if out else R(0)


def jet(N, weak_e, lag, M, sin_a, cos_a, sin_2a, cos_2a):
    """Return list of ordinary derivatives d^j Delta/dt^j at 0, j=1..M.

    sin_a etc are sympy exact values for the kick a (theta0=-a, theta1=+a).
    lag is a ring element (numeric or the symbol lam).
    """
    conv = lambda v: R(K3.from_sympy(sp.nsimplify(v)))
    # initial gap x0_{i->j} = theta_j(0) - theta_i(0)
    th = {0: "-a", 1: "a"}
    def gap0(i, j):
        vi = th.get(i % N, "0")
        vj = th.get(j % N, "0")
        table = {("0", "0"): (0, 1), ("-a", "a"): (sin_2a, cos_2a),
                 ("a", "-a"): (-sin_2a, cos_2a),
                 ("0", "a"): (sin_a, cos_a), ("a", "0"): (-sin_a, cos_a),
                 ("0", "-a"): (-sin_a, cos_a), ("-a", "0"): (sin_a, cos_a)}
        s0, c0 = table[(vi, vj)]
        return conv(s0), conv(c0)
    w = lambda i, j: (k if {i % N, j % N} == {weak_e % N, (weak_e + 1) % N} else R(1))
    g0 = {(i, j): gap0(i, j) for i in range(N) for j in ((i - 1) % N, (i + 1) % N)}
    y = [R(0)] * N
    for it in range(1, M + 1):
        new = []
        sc = {}
        for i in range(N):
            tot = R(0)
            for j in ((i - 1) % N, (i + 1) % N):
                d = y[j] - y[i]
                s, c = sincos_series(d, it - 1)
                s0, c0 = g0[(i, j)]
                sinx = s0 * c + c0 * s
                cosx = c0 * c - s0 * s
                fx = sinx + lag * (R(1) - cosx)
                tot += w(i, j) * fx
            new.append(integrate(trunc(tot, it - 1)))
        y = new
    D = y[1] - y[0]
    out = []
    for j in range(1, M + 1):
        coef = R.from_dict({(0,) + mon[1:]: c for mon, c in D.items() if mon[0] == j}) if D else R(0)
        out.append(coef * factorial(j))
    return out


def to_sym(p):
    return sp.expand(p.as_expr())
