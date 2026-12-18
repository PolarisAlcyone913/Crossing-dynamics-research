"""Numerical core shared by CD-001 and CD-002.

Model (CD-001 v1 section 3; CD-002 Analytical Addendum 01 section 1):

    dtheta_i/dt = K_i sin(theta_{i+1} - theta_i) + K_{i-1} sin(theta_{i-1} - theta_i)

on a ring with indices taken mod N. K_e is the coupling of edge e, the edge
between oscillators e and e + 1. Identical natural frequencies, rotating frame,
no noise, no continuing forcing.

Integration is classical fourth-order Runge-Kutta with a fixed step. Settling is
the registered criterion: the maximum absolute phase velocity stays below 1e-8
for ten consecutive normalized time units, within 500 time units.

Nothing in this module runs on import.
"""

from __future__ import annotations

import json
import math
import platform
import subprocess
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Callable, Dict, Optional

import numpy as np

TWO_PI = 2.0 * math.pi

# Registered numerical constants (CD-001 v1 section 7, CD-002 v1 section 9).
STEP_SIZES = (0.05, 0.025)
MAX_TIME = 500.0
SETTLE_VELOCITY = 1e-8
SETTLE_WINDOW = 10.0
PHASE_TOL = 1e-6


def wrap(x):
    """Principal value of an angle, in [-pi, pi)."""
    return (np.asarray(x, dtype=float) + math.pi) % TWO_PI - math.pi


def circular_distance(a, b):
    """Smaller of |a - b| mod 2pi and 2pi minus that value."""
    d = np.abs(np.asarray(a, dtype=float) - np.asarray(b, dtype=float)) % TWO_PI
    return np.minimum(d, TWO_PI - d)


def edge_differences(theta):
    """Unwrapped neighbor differences: entry e is theta_{e+1} - theta_e (mod N indices)."""
    return np.roll(theta, -1) - theta


def wrapped_differences(theta):
    return wrap(edge_differences(theta))


def winding_number(theta) -> int:
    """Sum of principal wrapped neighbor differences over 2pi, rounded to the nearest integer."""
    return int(np.rint(wrapped_differences(theta).sum() / TWO_PI))


def is_synchronized(theta, tol: float = PHASE_TOL) -> bool:
    """Every wrapped neighbor difference within tol radians of zero."""
    return bool(np.all(np.abs(wrapped_differences(theta)) <= tol))


def potential(theta, K) -> float:
    """Weighted mathematical potential U = sum_e K_e (1 - cos(theta_{e+1} - theta_e))."""
    return float(np.sum(K * (1.0 - np.cos(edge_differences(theta)))))


def velocity(theta, K):
    """Right-hand side of the model for coupling vector K (K[e] couples e and e + 1)."""
    s = K * np.sin(edge_differences(theta))
    # Oscillator i receives +s[i] from edge i and -s[i-1] from edge i-1,
    # because sin(theta_{i-1} - theta_i) = -sin(theta_i - theta_{i-1}).
    return s - np.roll(s, 1)


def rk4_step(theta, K, h: float, k1):
    """One classical RK4 step; k1 is velocity(theta, K), passed in to avoid recomputing it."""
    k2 = velocity(theta + 0.5 * h * k1, K)
    k3 = velocity(theta + 0.5 * h * k2, K)
    k4 = velocity(theta + h * k3, K)
    return theta + (h / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)


@dataclass
class Relaxation:
    """Outcome of one relaxation interval at one step size."""

    settled: bool
    theta: np.ndarray        # state at the end of the first settling window, or at MAX_TIME if not settled
    t_end: float             # time at which settling was declared, or MAX_TIME
    t_window_start: Optional[float]  # start of the first settling window (None if not settled)
    steps: int
    max_symmetry_errors: Dict[str, float]  # largest value of each monitored symmetry error


def relax(
    theta0,
    K,
    h: float,
    *,
    symmetry_errors: Optional[Dict[str, Callable[[np.ndarray], float]]] = None,
    project: Optional[Callable[[np.ndarray], np.ndarray]] = None,
) -> Relaxation:
    """Integrate from theta0 until the registered settling criterion is met or MAX_TIME passes.

    The velocity is sampled at every grid point t_n = n h (it is the RK4 k1 of
    that step). Settling is declared at the first grid point that ends a run of
    consecutive grid points, all with max |velocity| < 1e-8, spanning exactly
    SETTLE_WINDOW time units (round(10 / h) + 1 points). The returned state is
    the state at that grid point, which is where CD-001 Amendment 01 section 1
    applies the reverse intervention.

    symmetry_errors, if given, maps a name to a function of the state; each is
    evaluated at every grid point and its maximum is recorded under that name.
    project, if given, is applied after every step (used only for the CD-002
    symmetry-enforced verification calculation).
    """
    n_max = int(round(MAX_TIME / h))
    n_window = int(round(SETTLE_WINDOW / h))
    theta = np.array(theta0, dtype=float)
    if project is not None:
        theta = project(theta)
    run = 0
    symmetry_errors = symmetry_errors or {}
    sym_max = {name: 0.0 for name in symmetry_errors}
    for n in range(n_max + 1):
        k1 = velocity(theta, K)
        for name, fn in symmetry_errors.items():
            sym_max[name] = max(sym_max[name], float(fn(theta)))
        if float(np.max(np.abs(k1))) < SETTLE_VELOCITY:
            run += 1
            if run >= n_window + 1:
                return Relaxation(True, theta, n * h, (n - n_window) * h, n, sym_max)
        else:
            run = 0
        if n == n_max:
            break
        theta = rk4_step(theta, K, h, k1)
        if project is not None:
            theta = project(theta)
    return Relaxation(False, theta, n_max * h, None, n_max, sym_max)


def state_record(rel: Relaxation, K) -> dict:
    """JSON-ready description of a relaxation's final state."""
    return {
        "settled": rel.settled,
        "t_window_start": rel.t_window_start,
        "t_end": rel.t_end,
        "steps": rel.steps,
        "winding": winding_number(rel.theta),
        "synchronized": is_synchronized(rel.theta),
        "final_phases": [float(x) for x in rel.theta],
        "final_wrapped_differences": [float(x) for x in wrapped_differences(rel.theta)],
        "potential": potential(rel.theta, K),
        "max_symmetry_errors": rel.max_symmetry_errors,
    }


def environment() -> dict:
    """Software and computational environment (integrity requirement 5)."""
    info = {
        "python": sys.version,
        "numpy": np.__version__,
        "platform": platform.platform(),
        "machine": platform.machine(),
        "float_info_epsilon": sys.float_info.epsilon,
        "utc_start": datetime.now(timezone.utc).isoformat(),
    }
    try:
        here = __file__.rsplit("/", 2)[0]
        info["git_commit"] = subprocess.run(
            ["git", "-C", here, "rev-parse", "HEAD"], capture_output=True, text=True, check=True
        ).stdout.strip()
        info["git_worktree_dirty"] = bool(
            subprocess.run(
                ["git", "-C", here, "status", "--porcelain"], capture_output=True, text=True, check=True
            ).stdout.strip()
        )
    except Exception as exc:  # record, never fail the run over it
        info["git_commit"] = None
        info["git_error"] = repr(exc)
    return info


def write_json(path, obj) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2, sort_keys=True)
        f.write("\n")
