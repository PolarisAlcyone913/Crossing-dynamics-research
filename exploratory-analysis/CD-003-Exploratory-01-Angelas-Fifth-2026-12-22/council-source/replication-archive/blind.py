"""Separate AI computation, with no previous results provided.

All jets store ordinary derivatives at zero, with component 0 the initial value.
Edge i runs from i to i+1. S[i], C[i] track sin and cos of the oriented gap.
The derivatives are obtained solely from S' = C * gap' and C' = -S * gap',
using Leibniz's rule with binomial coefficients.
"""
from math import comb
import json
from pathlib import Path
import sympy as sp

k, lam = sp.symbols("k lambda", real=True)
fixed_lambda = 1 / sp.sqrt(3)
sizes = (12, 16, 20)


def delta_jet(n, edge, coupling, depth):
    weight = [sp.S.One] * n
    weight[edge % n] = k
    phase = [-2 * sp.pi / 3, 2 * sp.pi / 3] + [sp.S.Zero] * (n - 2)
    gap = [phase[(i + 1) % n] - phase[i] for i in range(n)]
    sin_jet = [[sp.sin(x)] for x in gap]
    cos_jet = [[sp.cos(x)] for x in gap]
    gap_velocity = [[] for _ in gap]
    output = []
    for m in range(depth):
        # m-th derivative of the vector field yields the (m+1)-st phase derivative.
        velocity = [sp.S.Zero] * n
        for i, w in enumerate(weight):
            odd = sin_jet[i][m]
            even = coupling * (int(m == 0) - cos_jet[i][m])
            velocity[i] += w * (odd + even)
            velocity[(i + 1) % n] += w * (-odd + even)
        velocity = [sp.expand(v) for v in velocity]
        for i in range(n):
            gap_velocity[i].append(sp.expand(velocity[(i + 1) % n] - velocity[i]))
        output.append(gap_velocity[0][-1])
        if m + 1 == depth:
            break
        for s, c, v in zip(sin_jet, cos_jet, gap_velocity):
            ds = sum(comb(m, j) * c[j] * v[m - j] for j in range(m + 1))
            dc = -sum(comb(m, j) * s[j] * v[m - j] for j in range(m + 1))
            s.append(sp.expand(ds))
            c.append(sp.expand(dc))
    return output


def compute(n, coupling, depth):
    base, left, right = [delta_jet(n, e, coupling, depth) for e in (n // 2, -2, 2)]
    rows = {}
    for m, (b, l, r) in enumerate(zip(base, left, right), 1):
        values = {"B": b, "L-B": l-b, "R-B": r-b, "L-R": l-r}
        row = {key: sp.factor(sp.expand(x), extension=sp.sqrt(3)) for key, x in values.items()}
        assert sp.expand(row["L-B"] - row["R-B"] - row["L-R"]) == 0
        assert all(sp.expand(row[key].subs(k, 1)) == 0 for key in ("L-B", "R-B", "L-R"))
        rows[str(m)] = row
    return rows


def main():
    results = {}
    for n in sizes:
        fixed = compute(n, fixed_lambda, 5)
        symbolic = compute(n, lam, 3)
        for m, row in symbolic.items():
            for label, expression in row.items():
                assert sp.expand(expression.subs(lam, fixed_lambda) - fixed[m][label]) == 0
        results[str(n)] = {"fixed": fixed, "symbolic": symbolic}
        print(n, results[str(n)], flush=True)

    payload = {
        "source": "Separate AI computation, no previous results provided",
        "quantity": "Ordinary derivatives at t=0 of unwrapped theta_1 - theta_0",
        "lambda": {"fixed": "1/sqrt(3)", "symbolic": "lambda"},
        "syntax": "SymPy strings; replace lambda by lam before Python parsing",
        "edges": {"B": "N/2", "L": "-2 mod N", "R": "2"},
        "results": results,
    }
    Path(__file__).with_name("results.json").write_text(json.dumps(payload, default=str, indent=2) + "\n")


if __name__ == "__main__":
    main()
