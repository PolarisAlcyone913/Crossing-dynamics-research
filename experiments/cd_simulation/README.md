# CD-001 and CD-002 simulation code

**Status** — Committed for code review. This code has not been run. No integration of the dynamics, test run, simulation or experiment has been carried out with it. Execution waits for the principal investigator after code review.

This code implements the registered protocols as they stand in `preregistrations/`:

- `cd001.py` — CD-001 v1 (tag `CD-001-preregistration`) with CD-001 Amendment 01.
- `cd002.py` — CD-002 v1 (tag `CD-002-preregistration`) with Amendments 01, 02 and 03 and Analytical Addendum 01, sections 7 and 8.
- `cdsim/core.py` — the shared model, fourth-order Runge–Kutta step, settling test, winding number, potential and environment record.

No registered parameter can be changed from the command line. Without `--execute`, each script prints its registered plan and integrates nothing. Abbreviated options are switched off, so only the full `--execute` flag starts a run.

```
python cd001.py --execute
python cd002.py --execute
```

Each run writes to a new folder, `results/CD-00X/run-<UTC time>/`: `environment.json` (Python, NumPy, platform, git commit and whether the working tree had uncommitted changes), `raw_trials.jsonl` (every trial and control, including unresolved trials and every failed check, in full), and `summary.json`.

## Requirements

Python 3 and NumPy. Written against Python 3.13 and NumPy 2.5; the exact versions used are recorded in each run's `environment.json`.

## Implementation choices for review

The registrations leave these details open. Each is a choice made in this code, not a registered rule, and each is a point to check in review before any run.

1. **Settling test on the step grid** — the phase velocity is sampled at every step (the Runge–Kutta k1 of that step). A run is settled at the first step that ends an unbroken run of steps, all with largest absolute velocity below 10⁻⁸, spanning exactly ten time units: 201 grid points, or 200 integration steps, at 0.05, and 401 grid points, or 400 steps, at 0.025. The state at that step is the settled state.
2. **Wrapping** — principal values are taken in [−π, π).
3. **Tolerances are inclusive** — "within 10⁻⁶ radians" is tested as ≤ 10⁻⁶.
4. **CD-001 zero-displacement controls** — with d = 0 both locations give the same start, so one control is run for each of the nine primary networks and the three homogeneous rings, at both step sizes.
5. **CD-001 homogeneous comparison** — besides the trial classification, each step size is compared separately: settled or not, and settled neighbor differences after the N/2 index shift within 10⁻⁶ circular distance, for the outbound and the return relaxation.
6. **CD-001 withholding** — a homogeneous-control mismatch or a failed zero control at size N marks all three primary conditions of that size as affected; a failed zero control in one primary network marks that network. The determination is withheld if setting the affected conditions' Δ to +1 or to −1 gives different determinations.
7. **CD-001 return classification** — restored (every wrapped neighbor difference within 10⁻⁶ of zero) or settled but not restored. The return winding is recorded in the raw results.
8. **CD-001 inconclusive rule** — the determination is computed with every unresolved trial counted as a success at A and a failure at B, and the other way round. If the two disagree, the result is inconclusive. Coverage and Δ use exact fractions, so the 0.10 threshold has no rounding error.
9. **CD-002 Restriction A check** — a Family A integration that settles with winding +2 or −2 is a failed check.
10. **CD-002 Addendum 01 section 7 check** — applied to each integration: either step size settling at anything other than synchronization in Families B2, B3, B4 or C is a failed check.
11. **CD-002 symmetry-enforced verification** — runs only when a Family C integration reaches a verified nonzero uniform winding. It uses the registered Restriction B reflection through oscillators 0 and 5, θ′ⱼ = θ₍₋ⱼ₎, and projects the state onto the states that reflection leaves unchanged after every step. Its result is recorded beside the trial and does not resolve the failed check, which stays for the principal investigator to investigate and document.
12. **CD-002 withholding** — failed-check trials are scored as unresolved. A verdict is withheld if setting every failed-check trial to its most favorable classification (verified winding ±2 for a B-family trial, synchronization for Family C) and to its least favorable (settled nonuniform) gives different verdicts.
13. **Reflection error** — two symmetries are monitored at every step. The Analytical Addendum 01 symmetry, θ′ⱼ = −θ₍ₖ₋ⱼ₎, is monitored for every family as the largest circular distance between θⱼ and −θ₍ₖ₋ⱼ₎. The registered Restriction B reflection, θ′ⱼ = θ₍₋ⱼ₎, is monitored for Family C as the largest circular distance between θⱼ and θ₍₋ⱼ₎. Both hold for the Family C start, but only the second reverses winding, so only it excludes a nonzero uniform twist.
14. **CD-002 two-twist target** — U_target = 10(1 − cos 72°) ≈ 6.90983, computed in the code. Eligibility for the secondary prediction compares the computed initial potential with it.
15. **Weighted potential** — U = Σ Kₑ(1 − cos Δₑ), so for CD-001 the weak edge carries its reduced coupling. CD-002 has every Kₑ = 1.
16. **CD-001 secondary reporting** — a verified outbound transition (settled, with the same signed nonzero winding at both step sizes) counts toward outbound transition coverage and accessible windings even when its return is unresolved. Returns are reported as restored, settled but not restored, or unresolved. Conditional return coverage is restored returns over every verified outbound transition, including those whose return is unresolved. Primary scoring is unchanged.
17. **CD-002 secondary reporting** — a trial with a failed implementation check is listed as pending investigation, with its computed classification and winding beside it, and is not counted as a resolved destination.
18. **CD-002 zero-displacement control** — implements CD-002 Amendment 03. At each step size the control is integrated and checked at every grid point from t = 0 through t = 500 inclusive, however early it first settles. It records the first time the settling criterion is met, the largest absolute wrapped neighboring phase difference over the whole interval and the first time that difference exceeds 10⁻⁶, if it does. A missing integration, a nonfinite value, any exceedance or no settlement is a failure. A failure at either step size withholds both CD-002 verdicts. Ordinary trials still stop at their first settlement. CD-001 is unchanged.

No license has been assigned to this code. That decision is the principal investigator's.
