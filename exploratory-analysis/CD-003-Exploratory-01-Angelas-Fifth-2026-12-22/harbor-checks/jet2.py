"""Generalised version of jet.py (Harbor Claude's own code): arbitrary exact initial
phases, arbitrary edge weights (0 removes an edge), any N >= 3.
Picard iteration on truncated power series over Q(sqrt3)[k, lam]."""
import sympy as sp
from math import factorial
from jet import R, K3, k, lam, trunc, mul, sincos_series, integrate

def c(v):
    return R(K3.from_sympy(sp.nsimplify(sp.simplify(v))))

def jet(N, phases, weights, lag, M):
    """phases: dict node->exact angle (others 0). weights: dict frozenset{i,i+1}->ring elem.
    Returns d^j(theta1-theta0)/dt^j at 0, j=1..M, as sympy expressions."""
    th = [sp.S(phases.get(i, 0)) for i in range(N)]
    nb = lambda i: ((i - 1) % N, (i + 1) % N)
    w = lambda i, j: weights.get(frozenset({i % N, j % N}), R(1))
    g0 = {(i, j): (c(sp.sin(th[j] - th[i])), c(sp.cos(th[j] - th[i]))) for i in range(N) for j in nb(i)}
    y = [R(0)] * N
    for it in range(1, M + 1):
        new = []
        for i in range(N):
            tot = R(0)
            for j in nb(i):
                wij = w(i, j)
                if not wij:
                    continue
                s, cc = sincos_series(y[j] - y[i], it - 1)
                s0, c0 = g0[(i, j)]
                fx = (s0 * cc + c0 * s) + lag * (R(1) - (c0 * cc - s0 * s))
                tot += wij * fx
            new.append(integrate(trunc(tot, it - 1)))
        y = new
    D = y[1] - y[0]
    out = []
    for j in range(1, M + 1):
        coef = R.from_dict({(0,) + mon[1:]: cf for mon, cf in D.items() if mon[0] == j}) if D else R(0)
        out.append(sp.expand((coef * factorial(j)).as_expr()))
    return out
