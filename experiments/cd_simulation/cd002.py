"""CD-002: Intervention Geometry, Symmetry and the Expansion of Reachable Sets.

Implements CD-002 v1 (tag CD-002-preregistration) as amended by Amendments 01, 02
and 03, with the verification requirements of Analytical Addendum 01
(sections 7 and 8). Nothing runs unless --execute is given.

    python cd002.py                 # prints the registered plan, integrates nothing
    python cd002.py --execute       # runs the full registered protocol
"""

from __future__ import annotations

import argparse
import json
import math
import os
from datetime import datetime, timezone

import numpy as np

from cdsim.core import (
    MAX_TIME,
    PHASE_TOL,
    SETTLE_VELOCITY,
    SETTLE_WINDOW,
    STEP_SIZES,
    TWO_PI,
    circular_distance,
    environment,
    potential,
    relax,
    rk4_step,
    state_record,
    velocity,
    wrapped_differences,
    write_json,
)

# Registered system and families (v1 sections 3 and 4).
N = 10
K = np.ones(N)
FAMILIES = {"A": 1, "B2": 2, "B3": 3, "B4": 4, "C": 5}
NONADJACENT_NONOPPOSITE = ("B2", "B3", "B4")
AMPLITUDES_DEG = [d for d in range(-179, 180) if d != 0]  # 358 nonzero settings
assert len(AMPLITUDES_DEG) == 358

# Two-twist target potential, U = N (1 - cos(2 pi * 2 / N)) (v1 section 5: about 6.90983).
U_TARGET = N * (1.0 - math.cos(TWO_PI * 2 / N))

# CD-002 Amendment 03: the zero-displacement control must pass at both step sizes, staying
# synchronized at every computed time point from t = 0 through t = 500; a failure at either
# step size withholds both prediction verdicts.
ZERO_CONTROL_NOTE = (
    "Under CD-002 Amendment 03 the zero-displacement control must pass at both step sizes: "
    "every wrapped neighboring phase difference within 1e-6 radians of zero at every computed "
    "time point from t = 0 through t = 500, and the v1 section 9 settling criterion met. A missing "
    "integration or a nonfinite value is a failure. A failure at either step size withholds both "
    "prediction verdicts until it is investigated, resolved and documented. Raw results are kept in full."
)

SYNC = "synchronization"
UNIFORM = "verified_nonzero_uniform_winding"
NONUNIFORM = "settled_nonuniform_stationary"
UNRESOLVED = "unresolved"


def initial_state(k: int, d_rad: float):
    """All phases zero, then -d at oscillator 0 and +d at oscillator k (v1 section 4)."""
    theta = np.zeros(N)
    theta[0] -= d_rad
    theta[k] += d_rad
    return theta


SIGNED = "addendum_signed_reflection"
UNSIGNED = "restriction_B_reflection_through_0_and_5"


def signed_reflection(k: int):
    """Analytical Addendum 01 section 3: theta'_j = -theta_{k-j} (indices mod N).
    It preserves the start of every family and the equations. It does not reverse
    winding, so it does not by itself exclude a uniform twist."""
    idx = np.array([(k - j) % N for j in range(N)])

    def error(theta):
        return float(np.max(circular_distance(theta, -theta[idx])))

    def project(theta):
        return 0.5 * (theta - theta[idx])

    return error, project


def unsigned_reflection():
    """v1 section 6, Restriction B: reflection through oscillators 0 and 5,
    theta'_j = theta_{-j} (indices mod N). It preserves the Family C start and the
    equations, and it reverses winding, so it excludes nonzero uniform twists."""
    idx = np.array([(-j) % N for j in range(N)])

    def error(theta):
        return float(np.max(circular_distance(theta, theta[idx])))

    def project(theta):
        return 0.5 * (theta + theta[idx])

    return error, project


def classify_state(rec: dict) -> dict:
    """Amendment 01, amendment to section 9: classification of one integration."""
    if not rec["settled"]:
        return {"class": UNRESOLVED, "winding": None}
    w = rec["winding"]
    diffs = np.array(rec["final_wrapped_differences"])
    if np.all(np.abs(diffs) <= PHASE_TOL):
        return {"class": SYNC, "winding": 0}
    if w != 0 and np.all(circular_distance(diffs, TWO_PI * w / N) <= PHASE_TOL):
        return {"class": UNIFORM, "winding": w}
    return {"class": NONUNIFORM, "winding": w}


def run_trial(family: str, d_deg: int, *, symmetry_enforced: bool = False) -> dict:
    if symmetry_enforced and family != "C":
        raise ValueError("symmetry-enforced verification is registered only for Family C")
    k = FAMILIES[family]
    d = math.radians(d_deg)
    signed_err, _ = signed_reflection(k)
    errors = {SIGNED: signed_err}
    if family == "C":
        unsigned_err, unsigned_proj = unsigned_reflection()
        errors[UNSIGNED] = unsigned_err
    start = initial_state(k, d)
    trial = {"family": family, "pair": [0, k], "d_deg": d_deg,
             "initial_potential": potential(start, K), "symmetry_enforced": symmetry_enforced,
             "integrations": {}}
    classes = []
    for h in STEP_SIZES:
        # The symmetry-enforced verification (v1 section 9) is defined only for Family C,
        # and it enforces the registered Restriction B reflection.
        rel = relax(start, K, h, symmetry_errors=errors,
                    project=unsigned_proj if symmetry_enforced else None)
        rec = state_record(rel, K)
        rec.update(classify_state(rec))
        trial["integrations"][str(h)] = rec
        classes.append((rec["class"], rec["winding"]))
    if any(c == UNRESOLVED for c, _ in classes):
        trial.update(classification=UNRESOLVED, reason="nonconvergence")
    elif classes[0] != classes[1]:
        trial.update(classification=UNRESOLVED, reason="step_size_disagreement")
    else:
        trial.update(classification=classes[0][0], winding=classes[0][1])
    return trial


def implementation_checks(trial: dict) -> list:
    """Failed implementation checks for one trial (v1 section 6, Amendment 01, Addendum 01 section 7)."""
    fails = []
    fam = trial["family"]
    integ = trial["integrations"]
    if set(integ) != {str(h) for h in STEP_SIZES}:
        fails.append("step_size_verification_missing_integration")
    settled = [r for r in integ.values() if r["settled"]]
    if fam == "A" and any(abs(r["winding"]) == 2 for r in settled):
        fails.append("restriction_A_winding_2_reached")
    if fam == "C" and any(r["class"] == UNIFORM for r in settled):
        fails.append("restriction_B_family_C_nonzero_uniform_winding")
    if fam in ("B2", "B3", "B4", "C") and any(r["class"] != SYNC for r in settled):
        fails.append("addendum_01_section_7_settled_other_than_synchronization")
    return fails


def primary_verdict(pairs) -> str:
    """Amendment 01, amendment to section 10. pairs is a list of (B class, C class)."""
    if any(b == UNIFORM and c == SYNC for b, c in pairs):
        return "supported"
    if any(b in (UNIFORM, UNRESOLVED) and c in (SYNC, UNRESOLVED) and UNRESOLVED in (b, c) for b, c in pairs):
        return "inconclusive"
    return "unsupported"


def secondary_verdict(eligible) -> str:
    """Amendment 01, amendment to section 8. eligible is a list of (class, winding)."""
    if any(c == UNIFORM and abs(w) == 2 for c, w in eligible):
        return "supported"
    if any(c == UNRESOLVED for c, _ in eligible):
        return "inconclusive"
    return "unsupported"


def score(trials: dict, failed: set, zero_control_passed: bool) -> dict:
    """Score both predictions. trials maps (family, d) -> trial; failed holds keys of trials
    with a failed implementation check, which are treated as unresolved (Amendment 01;
    Addendum 01 section 7). Under Amendment 02 a verdict is withheld if those trials could
    change it: the verdict is computed with each failed trial set to its most favorable
    and its least favorable classification, and withheld if the two differ."""

    def cls(key, mode):
        t = trials[key]
        if key in failed:
            if mode == "as_unresolved":
                return UNRESOLVED, None
            fam = key[0]
            if mode == "best":
                return (SYNC, 0) if fam == "C" else (UNIFORM, 2)
            return NONUNIFORM, None
        return t["classification"], t.get("winding")

    def verdicts(mode):
        pairs = [(cls((f, d), mode)[0], cls(("C", d), mode)[0])
                 for f in NONADJACENT_NONOPPOSITE for d in AMPLITUDES_DEG]
        eligible = [cls((f, d), mode) for f in NONADJACENT_NONOPPOSITE for d in AMPLITUDES_DEG
                    if trials[(f, d)]["initial_potential"] > U_TARGET]
        return primary_verdict(pairs), secondary_verdict(eligible), len(eligible)

    p_nom, s_nom, n_elig = verdicts("as_unresolved")
    p_hi, s_hi, _ = verdicts("best")
    p_lo, s_lo, _ = verdicts("worst")
    out = {
        "primary": {"verdict": p_nom},
        "secondary": {"verdict": s_nom, "eligible_trials": n_elig, "U_target": U_TARGET},
    }
    if failed and p_hi != p_lo:
        out["primary"] = {"verdict": "withheld", "reason": "a failed implementation check could change it (Amendment 02)"}
    if failed and s_hi != s_lo:
        out["secondary"].update(verdict="withheld", reason="a failed implementation check could change it (Amendment 02)")
    if not zero_control_passed:
        # Amendment 03: withheld whether or not the failure could change either verdict.
        reason = "the zero-displacement control failed (Amendment 03)"
        out["primary"] = {"verdict": "withheld", "reason": reason}
        out["secondary"] = {"verdict": "withheld", "reason": reason,
                            "eligible_trials": n_elig, "U_target": U_TARGET}
    return out


def secondary_outcomes(trials: dict, failed: set) -> dict:
    """v1 section 11, computed from resolved trials. A trial with a failed implementation
    check is not counted as resolved: it is listed as pending investigation, with its
    computed classification kept beside it. Raw records hold everything else."""
    out = {}
    for fam in FAMILIES:
        ts = [trials[(fam, d)] for d in AMPLITUDES_DEG]
        pending = [t for t in ts if (fam, t["d_deg"]) in failed]
        resolved = [t for t in ts if t["classification"] != UNRESOLVED and (fam, t["d_deg"]) not in failed]
        dest = {}
        for t in resolved:
            key = f"{t['classification']}:{t.get('winding')}"
            cur = dest.setdefault(key, {"min_abs_d_deg": None, "min_initial_potential": None, "count": 0})
            cur["count"] += 1
            a = abs(t["d_deg"])
            cur["min_abs_d_deg"] = a if cur["min_abs_d_deg"] is None else min(cur["min_abs_d_deg"], a)
            u = t["initial_potential"]
            cur["min_initial_potential"] = u if cur["min_initial_potential"] is None else min(cur["min_initial_potential"], u)
        out[fam] = {
            "distinct_windings": sorted({t["winding"] for t in resolved if t.get("winding") is not None}),
            "destinations": dest,
            "fraction_changing_winding": f"{sum(1 for t in resolved if t.get('winding'))}/{len(ts)}",
            "resolved": len(resolved),
            "pending_investigation": [
                {"d_deg": t["d_deg"], "computed_classification": t["classification"],
                 "computed_winding": t.get("winding"), "failed_checks": t["failed_implementation_checks"]}
                for t in pending
            ],
            "unresolved_without_failed_check": sum(
                1 for t in ts if t["classification"] == UNRESOLVED and (fam, t["d_deg"]) not in failed),
            "step_size_disagreements": sum(1 for t in ts if t.get("reason") == "step_size_disagreement"),
            "max_symmetry_errors": {
                name: max(r["max_symmetry_errors"][name] for t in ts for r in t["integrations"].values())
                for name in ts[0]["integrations"][str(STEP_SIZES[0])]["max_symmetry_errors"]
            },
        }
    return out


def monitor_zero_control(h: float) -> dict:
    """One integration of the zero-displacement control under Amendment 03.

    Unlike an ordinary trial, the control does not stop when it settles: it is integrated
    and checked at every grid point from t = 0 through t = 500 inclusive. The first time
    the v1 section 9 settling criterion is met is recorded separately, using the same
    grid-point rule as ordinary trials (cdsim.core.relax)."""
    n_max = int(round(MAX_TIME / h))
    n_window = int(round(SETTLE_WINDOW / h))
    theta = np.zeros(N)
    run = 0
    settle_t_end = settle_t_window_start = None
    max_abs_diff = 0.0
    first_violation_t = None
    nonfinite_t = None
    last_n = 0
    for n in range(n_max + 1):
        last_n = n
        k1 = velocity(theta, K)
        if not (np.all(np.isfinite(theta)) and np.all(np.isfinite(k1))):
            nonfinite_t = n * h
            break
        diff = float(np.max(np.abs(wrapped_differences(theta))))
        max_abs_diff = max(max_abs_diff, diff)
        if diff > PHASE_TOL and first_violation_t is None:
            first_violation_t = n * h
        if float(np.max(np.abs(k1))) < SETTLE_VELOCITY:
            run += 1
            if run >= n_window + 1 and settle_t_end is None:
                settle_t_end, settle_t_window_start = n * h, (n - n_window) * h
        else:
            run = 0
        if n == n_max:
            break
        theta = rk4_step(theta, K, h, k1)
    completed = nonfinite_t is None and last_n == n_max
    passed = completed and first_violation_t is None and settle_t_end is not None
    return {
        "h": h,
        "monitored_through_t": last_n * h,
        "completed_full_interval": completed,
        "first_settlement_t_end": settle_t_end,
        "first_settlement_t_window_start": settle_t_window_start,
        "max_abs_wrapped_difference": max_abs_diff,
        "first_violation_t": first_violation_t,
        "first_nonfinite_t": nonfinite_t,
        "final_phases": [float(x) for x in theta],
        "passed": passed,
    }


def zero_control_passed(rec: dict) -> bool:
    """Amendment 03: both registered step sizes present, and each integration passed."""
    integ = rec.get("integrations", {})
    return set(integ) == {str(h) for h in STEP_SIZES} and all(i["passed"] for i in integ.values())


def zero_control() -> dict:
    """Zero-displacement control (v1 section 4; Amendment 03): the start is complete synchronization."""
    rec = {"kind": "zero_control", "integrations": {}}
    for h in STEP_SIZES:
        rec["integrations"][str(h)] = monitor_zero_control(h)
    rec["passed"] = zero_control_passed(rec)
    return rec


def plan() -> str:
    n = len(FAMILIES) * len(AMPLITUDES_DEG)
    return (f"CD-002 registered plan: {n} trials ({len(FAMILIES)} families x {len(AMPLITUDES_DEG)} amplitudes) "
            f"and one zero-displacement control; each at step sizes {STEP_SIZES}. "
            f"Symmetry-enforced verification runs only for a Family C trial that reaches a nonzero uniform winding.")


def main():
    # allow_abbrev=False: only the full --execute flag starts a run.
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter,
                                 allow_abbrev=False)
    ap.add_argument("--execute", action="store_true", help="run the registered protocol")
    ap.add_argument("--output", default=None, help="output directory (default: results/CD-002/run-<UTC time>)")
    args = ap.parse_args()
    print(plan())
    if not args.execute:
        print("Nothing was integrated. Pass --execute to run.")
        return

    repo = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out_dir = args.output or os.path.join(repo, "results", "CD-002", f"run-{stamp}")
    os.makedirs(out_dir, exist_ok=False)
    write_json(os.path.join(out_dir, "environment.json"), environment())

    trials, failed, check_log = {}, set(), []
    raw_path = os.path.join(out_dir, "raw_trials.jsonl")
    with open(raw_path, "w", encoding="utf-8") as raw:
        z = zero_control()
        raw.write(json.dumps(z) + "\n")
        for fam in FAMILIES:
            for d in AMPLITUDES_DEG:
                t = run_trial(fam, d)
                t["kind"] = "trial"
                fails = implementation_checks(t)
                t["failed_implementation_checks"] = fails
                if "restriction_B_family_C_nonzero_uniform_winding" in fails:
                    # v1 section 9: symmetry-enforced verification before interpreting the violation.
                    v = run_trial(fam, d, symmetry_enforced=True)
                    t["symmetry_enforced_verification"] = v
                if fails:
                    failed.add((fam, d))
                    check_log.append({"family": fam, "d_deg": d, "checks": fails})
                raw.write(json.dumps(t) + "\n")
                trials[(fam, d)] = t

    summary = {
        "protocol": "CD-002 v1 as amended by Amendments 01, 02 and 03, with Analytical Addendum 01 sections 7 and 8",
        "scoring": score(trials, failed, z["passed"]),
        "failed_implementation_checks": check_log,
        "note_on_failed_checks": ("Trials listed here are treated as unresolved until each failure is "
                                  "investigated, resolved and documented. Raw results are kept in full."),
        "zero_control": {
            "passed": z["passed"],
            "integrations": z["integrations"],
            "note": ZERO_CONTROL_NOTE,
        },
        "secondary_outcomes": secondary_outcomes(trials, failed),
        "raw_results": os.path.basename(raw_path),
    }
    write_json(os.path.join(out_dir, "summary.json"), summary)
    if not z["passed"]:
        print("WARNING: the zero-displacement control failed. Both CD-002 verdicts are withheld "
              "(Amendment 03). See zero_control in summary.json.")
    print(f"Wrote {out_dir}")


if __name__ == "__main__":
    main()
