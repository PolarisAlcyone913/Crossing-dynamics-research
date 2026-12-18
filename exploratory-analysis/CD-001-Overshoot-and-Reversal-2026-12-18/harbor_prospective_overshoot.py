"""Harbor Claude, 2026-12-18 UTC: prospective overshoot against the prespecified branch.

Read-only. No integration. For every primary signed CD-001 trial whose kick
imposes a winding (|d| > 90 deg, so the kicked gap 2|d| passes 180 deg), compare
the registered initial gap 2|d| with the target gap of the prespecified one-turn
branch (2 pi - alpha at A, 2 pi - beta at B). That comparison needs only the
registered starting state and a static equilibrium, so it can be made before any
run. The initial direction of the central gap is also read from the registered
start: outward when cos|d| < -1/(2 Kc), inward when cos|d| > -1/(2 Kc), and
stationary at an exact tie (B at 120 deg). The archive's success flag is used
only to cross-tabulate afterward.

Usage: python3 -I -B harbor_prospective_overshoot.py raw_trials.jsonl
"""
import collections
import hashlib
import json
import math
import sys

from mpmath import mp, mpf, asin, cos as mcos, radians as mrad, pi as mpi

mp.dps = 50
EXPECTED = "66626956293ccfe651584abbffecea6c5165991967e92d2b0ad2f76135cca4ee"


def branch(N, k):
    k = mpf(k)
    g = lambda q: asin(q / k) + (N - 1) * asin(q) - 2 * mpi
    lo, hi = mpf(0), k
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if g(mid) < 0 else (lo, mid)
    q = (lo + hi) / 2
    return asin(q / k), asin(q)


def main(path):
    raw = open(path, "rb").read()
    sha = hashlib.sha256(raw).hexdigest()
    trials = [json.loads(l) for l in raw.decode().splitlines() if l.strip()]
    prim = [t for t in trials if t["kind"] == "trial" and t["k_weak"] is not None]
    eq = {(N, k): branch(N, k) for N in (12, 16, 20) for k in (0.5, 0.7, 0.9)}
    tab = collections.defaultdict(collections.Counter)
    split = collections.Counter()
    closest = (1e9, None)
    for t in prim:
        N, k, loc, d = t["N"], t["k_weak"], t["location"], abs(t["d_deg"])
        if d <= 90:
            continue
        a, b = eq[(N, k)]
        target = float(360 - (a if loc == "A" else b) * 180 / mpi)
        gap0 = 2 * d
        miss = abs(gap0 - target)
        if miss < closest[0]:
            closest = (miss, f"{loc}, N={N}, k={k}, |d|={d}")
        key = f"{loc} k={k}"
        tab[key]["imposed"] += 1
        tab[key]["above_branch_target"] += gap0 > target
        res = "success" if t["success"] else "failure"
        tab[key][f"{res}"] += 1
        tab[key][f"{res}_above_branch_target"] += gap0 > target
        kc = mpf(k) if loc == "A" else mpf(1)
        c, lim = mcos(mrad(d)), -1 / (2 * kc)
        direction = "outward" if c < lim - mpf("1e-30") else ("inward" if c > lim + mpf("1e-30") else "stationary")
        pos = "above" if gap0 > target else "below"
        split[f"{pos} branch target, {direction}, {'retained' if t['success'] else 'lost'}"] += 1
    tot = collections.Counter()
    for c in tab.values():
        tot.update(c)
    out = {"sha256_matches_expected": sha == EXPECTED, "by_condition": {k: dict(v) for k, v in sorted(tab.items())},
           "total": dict(tot), "position_direction_outcome": dict(sorted(split.items())), "closest_initial_gap_to_target_deg": {"deg": closest[0], "case": closest[1]}}
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
