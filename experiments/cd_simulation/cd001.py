"""CD-001: Conditional Accessibility and Reversible Reconfiguration.

Implements CD-001 v1 (tag CD-001-preregistration) as amended by
CD-001 Amendment 01 (2026-12-17). Nothing runs unless --execute is given.

    python cd001.py                 # prints the registered plan, integrates nothing
    python cd001.py --execute       # runs the full registered protocol
"""

from __future__ import annotations

import argparse
import json
import math
import os
from datetime import datetime, timezone
from fractions import Fraction

import numpy as np

from cdsim.core import (
    PHASE_TOL,
    STEP_SIZES,
    circular_distance,
    environment,
    potential,
    relax,
    state_record,
    write_json,
)

# Registered conditions (v1 sections 4 and 6).
SIZES = (12, 16, 20)
K_WEAK = (0.50, 0.70, 0.90)
AMPLITUDES_DEG = [d for d in range(-175, 180, 5) if d != 0]  # 70 nonzero settings
LOCATIONS = ("A", "B")
N_SETTINGS = len(AMPLITUDES_DEG)
assert N_SETTINGS == 70

UNRESOLVED = "unresolved"


def couplings(N: int, k_weak):
    """Edge 0 joins oscillators 0 and 1. k_weak=None gives the homogeneous control ring."""
    K = np.ones(N)
    if k_weak is not None:
        K[0] = k_weak
    return K


def pair(N: int, location: str):
    """Condition A: oscillators 0 and 1. Condition B: oscillators N/2 and N/2 + 1."""
    return (0, 1) if location == "A" else (N // 2, N // 2 + 1)


def intervene(theta, p, d_rad, reverse=False):
    """Forward (v1 section 6): subtract d from the first oscillator, add d to the second.
    Reverse (Amendment 01 section 1): the exact opposite."""
    out = np.array(theta, dtype=float)
    s = -1.0 if reverse else 1.0
    out[p[0]] -= s * d_rad
    out[p[1]] += s * d_rad
    return out


def return_class(rec: dict) -> str:
    """Return classification of a settled second relaxation (v1 section 8B)."""
    return "restored" if rec["synchronized"] else "settled_not_restored"


def run_trial(N, K, location, d_deg) -> dict:
    p = pair(N, location)
    d = math.radians(d_deg)
    theta0 = np.zeros(N)
    trial = {"N": N, "couplings": [float(x) for x in K], "location": location, "pair": list(p),
             "d_deg": d_deg, "integrations": {}}

    outbound = {}
    for h in STEP_SIZES:
        start = intervene(theta0, p, d)
        rel = relax(start, K, h)
        outbound[h] = rel
        trial["integrations"][str(h)] = {
            "h": h,
            "potential_before_intervention": potential(theta0, K),
            "potential_after_intervention": potential(start, K),
            "outbound": state_record(rel, K),
        }

    o = [trial["integrations"][str(h)]["outbound"] for h in STEP_SIZES]
    # Amendment 01 section 1: reverse only after a verified settled nonzero outbound winding.
    if not all(x["settled"] for x in o):
        trial.update(status=UNRESOLVED, reason="outbound_not_settled", success=False)
        return trial
    if o[0]["winding"] != o[1]["winding"]:
        trial.update(status=UNRESOLVED, reason="outbound_winding_step_size_disagreement", success=False)
        return trial
    w = o[0]["winding"]
    trial["outbound_winding"] = w
    if w == 0:
        trial.update(status="resolved", return_classification=None, success=False)
        return trial

    for h in STEP_SIZES:
        rev_start = intervene(outbound[h].theta, p, d, reverse=True)
        rel2 = relax(rev_start, K, h)
        rec = trial["integrations"][str(h)]
        rec["potential_after_reverse_intervention"] = potential(rev_start, K)
        rec["return"] = state_record(rel2, K)

    r = [trial["integrations"][str(h)]["return"] for h in STEP_SIZES]
    if not all(x["settled"] for x in r):
        trial.update(status=UNRESOLVED, reason="return_not_settled", success=False)
        return trial
    rc = [return_class(x) for x in r]
    if rc[0] != rc[1]:
        trial.update(status=UNRESOLVED, reason="return_classification_step_size_disagreement", success=False)
        return trial
    trial.update(status="resolved", return_classification=rc[0], success=(rc[0] == "restored"))
    return trial


def classification_key(t: dict):
    """Amendment 01 section 2: signed outbound winding, return classification, or unresolved."""
    if t["status"] == UNRESOLVED:
        return (UNRESOLVED,)
    return ("resolved", t["outbound_winding"], t.get("return_classification"))


def compare_homogeneous(tA: dict, tB: dict, N: int) -> list:
    """Return the list of differences between Conditions A and B in a homogeneous ring
    (Amendment 01 section 2). An empty list means equivalent."""
    problems = []
    if classification_key(tA) != classification_key(tB):
        problems.append({"kind": "classification", "A": classification_key(tA), "B": classification_key(tB)})
    shift = N // 2
    for h in STEP_SIZES:
        ia, ib = tA["integrations"][str(h)], tB["integrations"][str(h)]
        for stage in ("outbound", "return"):
            a, b = ia.get(stage), ib.get(stage)
            if a is None and b is None:
                continue
            if (a is None) != (b is None):
                problems.append({"kind": "stage_presence", "h": h, "stage": stage})
                continue
            if a["settled"] != b["settled"]:
                problems.append({"kind": "settled_status", "h": h, "stage": stage})
                continue
            if not a["settled"]:
                continue
            # Edge e + N/2 under B corresponds to edge e under A.
            da = np.array(a["final_wrapped_differences"])
            db = np.roll(np.array(b["final_wrapped_differences"]), -shift)
            dist = float(np.max(circular_distance(da, db)))
            if dist > PHASE_TOL:
                problems.append({"kind": "final_differences", "h": h, "stage": stage, "max_circular_distance": dist})
    return problems


def zero_control(N, K) -> dict:
    """Zero-displacement control. With d = 0 both locations give the same start, so it is run once."""
    rec = {"N": N, "couplings": [float(x) for x in K], "integrations": {}}
    ok = True
    for h in STEP_SIZES:
        rel = relax(np.zeros(N), K, h)
        s = state_record(rel, K)
        rec["integrations"][str(h)] = s
        ok = ok and s["settled"] and s["synchronized"]
    rec["remains_synchronized"] = ok
    return rec


def determination(deltas):
    """v1 section 10, for exact rational Delta values."""
    positive = sum(1 for x in deltas if x > 0)
    mean = sum(deltas, Fraction(0)) / len(deltas)
    return "supported" if (positive >= 7 and mean >= Fraction(1, 10)) else "unsupported"


def score(conditions: dict, unknown: set) -> dict:
    """Primary scoring with the v1 section 10 inconclusive rule and the Amendment 01
    section 3 withholding rule.

    conditions maps (N, k_weak) -> {"A": (successes, unresolved), "B": (...)}.
    unknown holds conditions affected by a failed implementation check; their coverages
    are treated as able to take any value when deciding whether the failure could change
    the determination.
    """

    def verdict(unknown_best: bool):
        best, worst = [], []
        for key, c in conditions.items():
            sA, uA = c["A"]
            sB, uB = c["B"]
            if key in unknown:
                v = Fraction(1) if unknown_best else Fraction(-1)
                best.append(v)
                worst.append(v)
                continue
            best.append(Fraction(sA + uA, N_SETTINGS) - Fraction(sB, N_SETTINGS))
            worst.append(Fraction(sA, N_SETTINGS) - Fraction(sB + uB, N_SETTINGS))
        hi, lo = determination(best), determination(worst)
        if hi == lo:
            return hi, best, worst
        return "inconclusive", best, worst

    v_hi, best, worst = verdict(True)
    v_lo, _, _ = verdict(False)
    keys = list(conditions)
    out = {
        "conditions_in_order": [f"N={N}, Kweak={kw}" for N, kw in keys],
        "delta_best_case": [None if k in unknown else str(x) for k, x in zip(keys, best)],
        "delta_worst_case": [None if k in unknown else str(x) for k, x in zip(keys, worst)],
    }
    if unknown and v_hi != v_lo:
        out["determination"] = "withheld"
        out["reason"] = "a failed implementation check could change the primary determination"
        return out
    out["determination"] = v_hi
    if unknown:
        out["contrary_directional_result"] = "not assessed: failed implementation check"
        return out
    mean_hi = sum(best, Fraction(0)) / len(best)
    mean_lo = sum(worst, Fraction(0)) / len(worst)
    out["mean_delta_best_case"] = str(mean_hi)
    out["mean_delta_worst_case"] = str(mean_lo)
    if mean_hi < 0:
        out["contrary_directional_result"] = True
    elif mean_lo < 0:
        out["contrary_directional_result"] = "unresolved"
    else:
        out["contrary_directional_result"] = False
    return out


def secondary(trials) -> dict:
    """Secondary outcomes (v1 section 11) for one location in one network condition.

    A verified outbound transition (settled, same signed nonzero winding at both step
    sizes) counts as outbound accessibility whatever happens on the return, so it is
    counted here even when the return is unresolved. Primary scoring is unchanged."""
    verified_outbound = [t for t in trials if t.get("outbound_winding", 0) != 0]
    successes = [t for t in trials if t["success"]]
    not_restored = [t for t in verified_outbound if t.get("return_classification") == "settled_not_restored"]
    return_unresolved = [t for t in verified_outbound
                         if t["status"] == UNRESOLVED and t.get("reason", "").startswith("return_")]
    disagreements = [t for t in trials if t.get("reason", "").endswith("step_size_disagreement")]
    return {
        "distinct_accessible_windings": sorted({t["outbound_winding"] for t in verified_outbound}),
        "minimum_successful_abs_displacement_deg": min((abs(t["d_deg"]) for t in successes), default=None),
        "outbound_transition_coverage": f"{len(verified_outbound)}/{N_SETTINGS}",
        "returns": {
            "restored": len(successes),
            "settled_not_restored": len(not_restored),
            "unresolved": len(return_unresolved),
        },
        "conditional_return_coverage": {
            "restored_over_verified_outbound": (
                f"{len(successes)}/{len(verified_outbound)}" if verified_outbound else None),
            "denominator": "every verified nonzero outbound transition, including those whose return is unresolved",
        },
        "outbound_unresolved": sum(1 for t in trials if t.get("reason", "").startswith("outbound_")),
        "step_size_disagreements": len(disagreements),
    }


def plan() -> str:
    primary = len(SIZES) * len(K_WEAK) * len(LOCATIONS) * N_SETTINGS
    homog = len(SIZES) * len(LOCATIONS) * N_SETTINGS
    zero = len(SIZES) * len(K_WEAK) + len(SIZES)
    return (f"CD-001 registered plan: {primary} primary trials, {homog} homogeneous-control trials, "
            f"{zero} zero-displacement controls; each at step sizes {STEP_SIZES}.")


def main():
    # allow_abbrev=False: only the full --execute flag starts a run.
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter,
                                 allow_abbrev=False)
    ap.add_argument("--execute", action="store_true", help="run the registered protocol")
    ap.add_argument("--output", default=None, help="output directory (default: results/CD-001/run-<UTC time>)")
    args = ap.parse_args()
    print(plan())
    if not args.execute:
        print("Nothing was integrated. Pass --execute to run.")
        return

    repo = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out_dir = args.output or os.path.join(repo, "results", "CD-001", f"run-{stamp}")
    os.makedirs(out_dir, exist_ok=False)
    write_json(os.path.join(out_dir, "environment.json"), environment())

    networks = [(N, kw) for N in SIZES for kw in K_WEAK] + [(N, None) for N in SIZES]
    raw_path = os.path.join(out_dir, "raw_trials.jsonl")
    by_net = {}
    zero = {}
    with open(raw_path, "w", encoding="utf-8") as raw:
        for N, kw in networks:
            K = couplings(N, kw)
            z = zero_control(N, K)
            z.update(kind="zero_control", k_weak=kw)
            zero[(N, kw)] = z
            raw.write(json.dumps(z) + "\n")
            for loc in LOCATIONS:
                for d in AMPLITUDES_DEG:
                    t = run_trial(N, K, loc, d)
                    t.update(kind="trial", k_weak=kw)
                    raw.write(json.dumps(t) + "\n")
                    by_net.setdefault((N, kw), {}).setdefault(loc, []).append(t)

    # Implementation checks (Amendment 01 sections 2 and 3).
    checks = {"homogeneous_control_mismatches": {}, "zero_controls_not_synchronized": []}
    unknown = set()
    for N in SIZES:
        mismatches = []
        for tA, tB in zip(by_net[(N, None)]["A"], by_net[(N, None)]["B"]):
            probs = compare_homogeneous(tA, tB, N)
            if probs:
                mismatches.append({"d_deg": tA["d_deg"], "problems": probs})
        checks["homogeneous_control_mismatches"][str(N)] = mismatches
        if mismatches or not zero[(N, None)]["remains_synchronized"]:
            unknown.update((N, kw) for kw in K_WEAK)
    for (N, kw), z in zero.items():
        if not z["remains_synchronized"]:
            checks["zero_controls_not_synchronized"].append({"N": N, "k_weak": kw})
            if kw is not None:
                unknown.add((N, kw))

    conditions, per_condition = {}, {}
    for N in SIZES:
        for kw in K_WEAK:
            c = {}
            for loc in LOCATIONS:
                ts = by_net[(N, kw)][loc]
                c[loc] = (sum(t["success"] for t in ts), sum(t["status"] == UNRESOLVED for t in ts))
            conditions[(N, kw)] = c
            per_condition[f"N={N}, Kweak={kw}"] = {
                "coverage_A": f"{c['A'][0]}/{N_SETTINGS}", "unresolved_A": c["A"][1],
                "coverage_B": f"{c['B'][0]}/{N_SETTINGS}", "unresolved_B": c["B"][1],
                "secondary_A": secondary(by_net[(N, kw)]["A"]),
                "secondary_B": secondary(by_net[(N, kw)]["B"]),
                "affected_by_failed_check": (N, kw) in unknown,
            }

    summary = {
        "protocol": "CD-001 v1 as amended by Amendment 01",
        "primary": score(conditions, unknown),
        "conditions": per_condition,
        "implementation_checks": checks,
        "homogeneous_controls": {str(N): {loc: secondary(by_net[(N, None)][loc]) for loc in LOCATIONS} for N in SIZES},
        "raw_results": os.path.basename(raw_path),
    }
    write_json(os.path.join(out_dir, "summary.json"), summary)
    print(f"Wrote {out_dir}")


if __name__ == "__main__":
    main()
