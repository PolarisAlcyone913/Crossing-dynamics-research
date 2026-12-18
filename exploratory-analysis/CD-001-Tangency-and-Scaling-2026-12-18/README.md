# CD-001 Addendum 02: continuous tangency, uniqueness, transient reversal and scaling laws (2026-12-18 UTC)

**EXPLORATORY, NOT REGISTERED. DRAFT FOR REVIEW.** Nothing here changes a registered outcome. CD-001 remains **unsupported, with a contrary directional result** ([results record](../../results/CD-001/RESULTS-RECORD.md)).

- **No simulation was run** for this addendum.
- **What it is:** deductions about the exact continuous equations at kicked edge B, for kick amplitudes *between* the registered grid points. They were checked with inequalities, static equilibria, linear algebra and Taylor coefficients at t = 0 only.
- **What it is not:** agreement between AI collaborators is not treated as validation.
- **Dependency:** it builds on [Addendum 01](../CD-001-Overshoot-and-Reversal-2026-12-18/README.md).
- **Later work:** later results on second kicks are in Addendum 03 and Addendum 04. They depend on this one.

## Who did what

**Casper Lightborne**, with Angela South (Polaris Alcyone):
- the note [`CD-001-Tangency.txt`](CD-001-Tangency.txt), published unedited;
- the exit-side argument, uniqueness, continued forward motion, the same-basin argument, the far-coupling results and the local scaling calculation.

**Contributions as stated in Casper's note:**
- **Pharos Claude:** proposed the equilibrium audit and asked for an explicit comparison condition.
- **Axioma Gemini:** supplied the cone geometry, the closed-form chord bound and the connectedness argument.
- **Axioma Gemini and Pharos Claude:** asked for the time-zero expansion.
- **Muse and Weifang Mohong:** emphasised the separate observables.

**Later refinements relayed by Angela South:**
- **Axioma Gemini:** the correction D/(WS) = 2/3 + O(δ²).
- **The fourth-order relative peak-speed correction, (S_peak − S)/S = O(δ⁴):** proposed by Casper Lightborne.
  - Pharos Claude and Axioma Gemini derived its explicit leading coefficient analytically in their reviews.
  - Muse and Weifang Mohong confirmed the scaling analytically.
  - Casper's later note records the coefficient as 16ε⁴/b² (Addendum 03, section 6).
- **Angela South:** corrected an earlier council reading. Reversal happens on both sides of d*, there is a pause exactly at d*, and both sides end at the same equilibrium.

**Harbor Claude:** an independent read-only review, in [`HARBOR-TANGENCY-REVIEW-2026-12-18.md`](HARBOR-TANGENCY-REVIEW-2026-12-18.md).
- It includes two check scripts.
- It found that every section holds, with two one-line gaps in rigor, and no counterexample.
- Harbor also derived independently the exact flank identity behind the O(δ⁴) correction and the same leading coefficient, 16A⁴δ⁴/B².
- **Casper Lightborne's fidelity review** (18 December) confirmed that the analytical content of his note is preserved. It also supplied the outward-rounded six-decimal bracket and the scoping of the sign of ẍ to the first ordinary zero, both adopted here.

Priority in the wider literature has not been investigated.

## 1. Archived observations

- The registered CD-001 grid uses ±5° to ±175° in 5° steps. No grid amplitude lies inside the tangency bracket below, so **no registered trial was a tangency**.
- On the grid, B at 125° reverses before the flank reaches 90°, and B at 130° crosses the centre first. This is consistent with Addendum 01's grid-only deduction.
- No trajectories were saved. Nothing in this addendum was observed.

## 2. Deductions about the exact continuous equations

These cover B, the reflection-symmetric half-ring reduction, N = 12, 16, 20 and k = 0.5, 0.7, 0.9. Section numbers refer to Casper's note.

1. **Event structure (§1).**
   - ẋ = cos 2ξ − cos η.
   - At the first ordinary zero of ẋ before the tip, ẍ = cos f · ẏ < 0, because f > 90° and ẏ > 0 there. Later zeros, such as the one where a reversal ends, can have ẍ > 0.
   - At the tip, where x = 135°, y = 45° and f = 90°, ẋ = ẍ = 0 and x‴ = ẏ² > 0.
   - The first event happens in finite time.
2. **Existence and bracket (§2).**
   - Exactly one tangency kick d* lies in **127.173390° < d* < 129.968371°**, published as 127.17° < d* < 129.97°. The comparison endpoints are 127.1733909…° and 129.9683701…°, rounded outward here.
   - The bracket is the same for all nine rings.
   - It uses Axioma's chord bound (7.826609°), the lower comparison (5.031630°), the time-zero ceiling condition sin d > 25/36, and connectedness.
3. **Uniqueness (§3).** There is at most one tip among all outward B kicks with 120° < d < 180°. This follows from a cooperative comparison in the coordinates (x, −y, −z, …). Together with item 2, there is exactly one tip per ring.
   - The "exactly one" applies to B only. At A every outward kick reverses.
4. **Same basin (§4).**
   - After the tip, every interior gap stays within ±90° and every phase keeps moving forward.
   - The state is bounded by the principal one-turn twist E and converges to it.
   - E is asymptotically stable, so a neighbourhood of kicks around d* converges to E without touching a wrap cut. This is an **analytic case of uninterrupted pathwise retention**, at continuous amplitudes near d*, not at grid points.
   - Nothing here locates the basin boundary.
5. **Transient reversal around the pause.**
   - Kicks slightly below or above d* both produce a brief backward motion of the central gap.
   - Exactly at d*, the velocity of the central gap touches zero without changing sign.
   - All of them end in the same basin.
6. **Far coupling (§5).**
   - **Sign of dd*/dk:** dd*/dk = −∂ₖx/∂_d x < 0.
   - **Order in t:** the first dependence on k at t = 0 appears at order t^(N−1). Its coefficient is −sin 2d/(N − 1)!, confirmed by series algebra for N = 12 and 16.
   - **Peak height:** for grid kicks at B, the first peak height strictly increases with k. This is a statement about the continuous flow and is unobserved.
7. **Local scaling (§6).**
   - Near d*, with δ = d − d*, the backward excursion has width W ∝ |δ|, depth S ∝ δ² and area D ∝ |δ|³.
   - D/(WS) → 2/3.
   - Corrections:
     - D/(WS) = 2/3 + O(δ²) (Axioma).
     - (S_peak − S)/S = 16A⁴δ⁴/B² + O(|δ|⁵), where A = ∂_d x and B = ẏ at the tip (Casper's fourth-order claim, with the coefficient derived by Pharos and Axioma and independently by Harbor). This comes from the exact identity ẋ = cos 2ξ − 1 at every 90° flank crossing.

## 3. What is generic and what belongs to these equations

- **Generic:** the 2/3 ratio and its O(δ²) correction hold for any smooth two-sided quadratic contact. The 2/3 ratio also holds for an ordinary one-sided fold. They are not evidence for these equations, and not for Crossing Dynamics.
- **Exponents:** the exponents (1, 2, 3) separate this two-sided contact from a fold, which would give (½, 1, 3/2).
- **Specific to these equations:** the bracket and d*, the sign of dd*/dk, the order N − 1, and the δ⁴ correction with its coefficient.
- **Still standard:** all of it is standard ODE theory for a first-order gradient system. None of it is yet specific to Crossing Dynamics.

## 4. Exploratory numerical work (reported, not verified)

Pharos Claude separately reports RK4 checks:
- d* ≈ 129.5951°;
- area ratios of 7.8 to 7.9 per halving of δ;
- D/(WS) between 0.666 and 0.668;
- a trend in k limited by resolution.

His scripts have not been seen. These numbers are consistent with sections 2 and 3, but are **unverified**. They are separate from the registered experiment and its archive, and nothing here relies on them.

## 5. Possible prospective tests (not registered)

A future trajectory study could test:
- each ring's d* against the bracket;
- the sign of dd*/dk;
- the exponents (1, 2, 3) together with the 2/3 ratio;
- the δ⁴ peak-speed correction.

No such study is registered. CD-003 is not registered.

## 6. Limitations

- **Two rigor details** that Casper's note leaves implicit are stated here:
  - **Invariance of the gap box (§4).** The box of interior gaps within ±90° is a closed convex polyhedron, and the vector field is Lipschitz. On each face the gap's rate of change is ≤ 0 at +90° and ≥ 0 at −90°. So at every boundary point the field points into the box or along its face, and by Nagumo's theorem the box is forward-invariant.
  - **Openness in the existence argument (§2).** Before the first event, ẋ and u have positive minima on any time interval that stops short of the event. Continuous dependence on the kick over that compact interval keeps those signs for nearby kicks. Together with the strict crossing at the event, this makes "turns on the left" and "crosses the centre" open conditions on d.
- **Symmetry:** the analysis uses the exact reflection symmetry of a B kick.
- **Scope:** it says nothing about unequal kicks, noise or other graphs.

## Reproduce

```sh
python3 -I -B harbor_tangency_checks.py        # needs mpmath
python3 -I -B harbor_local_scaling_algebra.py  # needs mpmath
```

Neither script imports the simulation code or integrates the model in time.
