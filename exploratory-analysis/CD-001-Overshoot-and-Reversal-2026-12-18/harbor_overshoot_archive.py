"""Harbor Claude's independent read-only check of the CD-001 archive (2026-12-18).

Written before reading Casper Lightborne's cd001_overshoot_check.py.
No integration: only the saved endpoints, the registered initial state, and
scalar root finding for the equilibrium branch.

Usage: python3 -I -B harbor_overshoot_archive.py raw_trials.jsonl
"""
import collections
import hashlib
import json
import math
import sys

from mpmath import mp, mpf, asin, pi as mpi, cos as mcos, sin as msin

mp.dps = 50
EXPECTED = "66626956293ccfe651584abbffecea6c5165991967e92d2b0ad2f76135cca4ee"
TWO_PI = 2 * math.pi


def wrap(a):
    """Principal value in [-pi, pi), as in cdsim/core.py."""
    return (a + math.pi) % TWO_PI - math.pi


def equilibrium(N, k):
    """One-turn branch, all principal bond angles below 90 deg.
    alpha = asin(q/k) on the weak bond, beta = asin(q) on the others,
    alpha + (N-1) beta = 2 pi. Returns (q, alpha, beta) by bisection on q in (0, k)."""
    k = mpf(k)
    g = lambda q: asin(q / k) + (N - 1) * asin(q) - 2 * mpi
    lo, hi = mpf(0), k
    assert g(lo) < 0 < g(hi)
    for _ in range(200):
        mid = (lo + hi) / 2
        if g(mid) < 0:
            lo = mid
        else:
            hi = mid
    q = (lo + hi) / 2
    return q, asin(q / k), asin(q)


def main(path):
    raw = open(path, "rb").read()
    sha = hashlib.sha256(raw).hexdigest()
    out = {"sha256": sha, "sha256_matches_expected": sha == EXPECTED}
    trials = [json.loads(l) for l in raw.decode().splitlines() if l.strip()]
    prim = [t for t in trials if t["kind"] == "trial" and t["k_weak"] is not None]
    out["primary_trials"] = len(prim)

    eq = {}
    for N in (12, 16, 20):
        for k in (0.5, 0.7, 0.9):
            q, a, b = eq[(N, k)] = equilibrium(N, k)
            assert a < mpi / 2 and b < mpi / 2

    table = collections.defaultdict(lambda: collections.Counter())
    outward = collections.Counter()
    nonoutward_success = 0
    max_lift_err = 0.0
    max_bond_deg = 0.0
    min_target_miss = (10.0, None)
    class_mismatch = 0
    endpoint_classified = 0
    branch_fail = 0
    for t in prim:
        N, k, loc, d = t["N"], t["k_weak"], t["location"], t["d_deg"]
        s = 1 if d > 0 else -1
        x0 = math.radians(abs(d))
        Kc = k if loc == "A" else 1.0
        # x-dot at t=0 with y=0 (registered start: -d at pair[0], +d at pair[1]).
        xdot0 = -Kc * math.sin(2 * x0) - math.sin(x0)
        is_out = xdot0 > 0
        if is_out:
            outward[(loc, k, "success" if t["success"] else "failure")] += 1
        elif t["success"]:
            nonoutward_success += 1
        if not t["success"]:
            continue
        q, a, b = eq[(N, k)]
        target = float(2 * mpi - (a if loc == "A" else b))
        gap0 = 2 * x0
        over = gap0 > target
        miss = abs(math.degrees(gap0 - target))
        if miss < min_target_miss[0]:
            min_target_miss = (miss, f"{loc}, N={N}, k={k}, |d|={abs(d)}")
        table[(loc, k)]["success"] += 1
        table[(loc, k)]["over" if over else "not_over"] += 1
        p0, p1 = t["pair"]
        ec = p0  # edge e joins e and e+1
        for h in ("0.05", "0.025"):
            ob = t["integrations"][h]["outbound"]
            th = ob["final_phases"]
            # Oriented, lifted bond angles: bond e is theta_{e+1} - theta_e.
            bonds = []
            for e in range(N):
                w = s * wrap(th[(e + 1) % N] - th[e])
                bonds.append(w)
                max_bond_deg = max(max_bond_deg, abs(math.degrees(w)))
            # Expected oriented principal angles on the one-turn branch: every bond
            # sits at -angle (alpha on the weak edge 0, beta elsewhere), so the wrapped
            # sum is -2 pi. The kicked edge carries the extra turn: its lift is 2 pi - angle.
            ang = [float(a) if e == 0 else float(b) for e in range(N)]
            exp = [-ang[e] for e in range(N)]
            err = max(abs(bonds[e] - exp[e]) for e in range(N))
            if err > 1e-6:
                branch_fail += 1
            max_lift_err = max(max_lift_err, err)
            gap_end = bonds[ec] + TWO_PI
            endpoint_over = gap_end < gap0
            endpoint_classified += 1
            if endpoint_over != over:
                class_mismatch += 1
            assert ob["winding"] == -s * 1 or ob["winding"] == s * 1
            if (loc, N, k, abs(d)) == ("A", 12, 0.7, 150) and h == "0.05" and s > 0:
                out["example_A_N12_k07_150"] = {
                    "initial_gap_rate": 2 * xdot0,
                    "endpoint_gap_deg": math.degrees(gap_end),
                    "target_gap_deg": math.degrees(target),
                    "endpoint_flank_deg": math.degrees(s * wrap(th[(p1 + 1) % N] - th[p1])),
                }
    out["successes_by_condition"] = {f"{l} k={k}": dict(c) for (l, k), c in sorted(table.items())}
    out["successes_total"] = sum(c["success"] for c in table.values())
    out["overshoot_total"] = sum(c["over"] for c in table.values())
    out["not_overshoot_total"] = sum(c["not_over"] for c in table.values())
    out["outward_starts"] = {f"{l} k={k} {r}": n for (l, k, r), n in sorted(outward.items())}
    out["outward_total"] = sum(outward.values())
    out["successes_not_outward"] = nonoutward_success
    out["endpoints_checked"] = endpoint_classified
    out["endpoint_vs_equilibrium_classification_mismatches"] = class_mismatch
    out["endpoints_off_expected_branch_gt_1e-6"] = branch_fail
    out["max_abs_bond_error_vs_branch_rad"] = max_lift_err
    out["max_abs_bond_angle_deg"] = max_bond_deg
    out["closest_initial_gap_to_target"] = {"deg": min_target_miss[0], "case": min_target_miss[1]}
    out["equilibria"] = {f"N={N} k={k}": {"q": float(v[0]), "alpha_deg": float(v[1] * 180 / mpi),
                                          "beta_deg": float(v[2] * 180 / mpi),
                                          "A_target_deg": float(360 - v[1] * 180 / mpi),
                                          "B_target_deg": float(360 - v[2] * 180 / mpi)}
                         for (N, k), v in sorted(eq.items())}
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
