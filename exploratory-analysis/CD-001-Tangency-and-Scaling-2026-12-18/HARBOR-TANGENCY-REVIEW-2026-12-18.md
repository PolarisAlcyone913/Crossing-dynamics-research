# Harbor Claude's independent review of "CD-001: A pause inside the same winding basin"

**2026-12-18 UTC. Independent read-only review, included in CD-001 Addendum 02.**

- **Reviewed:** Casper Lightborne's note `CD-001-Tangency.txt` (SHA-256 4adb71e7…3986), prepared for Angela South (Polaris Alcyone).
- **Also checked:** two later claims that Angela relayed. One is Axioma's correction D/(WS) = 2/3 + O(δ²). The other is Casper's claim (S_peak − S)/S = O(δ⁴).
- **Method:** I checked every step by hand. Two small scripts check the closed-form values, the static equilibria, the Taylor coefficients of the solution at t = 0 (series algebra only) and the correction orders on model polynomials.
- **Not run:** no time stepping and no trajectories. Pharos Claude's RK4 numbers are reported only; I haven't seen his scripts. The later second-kick deduction is outside this review.

## Verdict

Every section survives, and I found no counterexample and no error in a stated inequality. There are two small gaps in rigor, both closable. Most of what needs care is how the results are described. The key distinction is between what is generic to any two-sided quadratic contact and what is specific to these equations.

## Section by section

**1. The first event.**
- The identity ẋ = cos 2ξ − cos η holds.
- The sign rule holds in the stated ranges: ẋ ≥ 0 exactly when η ≥ 2|ξ|.
- At an ordinary zero, ẍ = cos f · ẏ < 0. At the tip, ẋ = ẍ = 0 and x''' = ẏ² > 0, so the velocity touches zero and the phase has a stationary inflection.
- The finite-time argument holds. If no event occurred, the limits force either ẋ < 0 (when X = π) or ẏ bounded below by a positive number (when X < π), and both are contradictions.

**2. Exit side and existence.**
- **Comparison equation:** du/dv = ẋ/ẏ and the left wall u = v/3 are correct. The denominator bound cos v − sin(P − v) ≥ 1 − 1/√2 holds, because that function is concave on [0, P] and increasing.
- **Axioma's chord bound:** checked in closed form and by quadrature, giving 7.826609°. It is sharper than the earlier 9.338°. Since 7.83° < 10°, the 125° start turns on the left.
- **130° start:** the L comparison gives 5.031630° > 5°, so the 130° start crosses the centre. Both my earlier interval certificate and Casper's checker verified L.
- **Ceiling Taylor condition:** this is the same condition as in Addendum 01, Cs > 1/2, which holds throughout 125° to 130°. The ceiling argument does not depend on k or N, because on the ceiling the weak-edge term only pulls inward.
- **Existence:** the connectedness argument holds. One detail is unstated. Before the first event, ẋ and u have positive minima on any compact time interval that stops short of the event. Together with the strict crossing at the event, this makes both "turns on the left" and "crosses the centre" open conditions on the starting angle.
- **Bracket:** 135° − 7.826609° = 127.173391° and 135° − 5.031630° = 129.968370°. So "127.17° < d* < 129.97°" is correctly rounded outward. The bounds don't depend on k, so the same bracket serves all nine rings.

**3. Uniqueness.**
- In the coordinates (x, −y, −z, …, −w), the off-diagonal Jacobian entries are −cos f > 0 and the cosines of gaps smaller than 90°. The two reflected edges add only diagonal terms. So the system is cooperative while f > 90°.
- The region is convex: it is cut out by linear inequalities in the phases. So the averaged-Jacobian comparison applies, and it gives x₂ > x₁ and y₂ ≤ y₁.
- **Both cases of tip timing:** each leads to a contradiction.
  - If T₁ ≤ T₂, then x₂ > 3P before its own tip, which is impossible.
  - If T₂ < T₁, then y₁ < P strictly before its tip, because v = 0 forces u = 0.
- A tip also needs d < 135°, because an x that starts above 3P and increases cannot come back down to it. So there is at most one tip among all outward B kicks with 120° < d < 180°. Together with section 2, that makes exactly one per ring.

**4. Same basin.**
- **Gap box:** at a face where an interior gap equals ±90°, its rate of change is b_(i−1) − 2b_i + b_(i+1). This is ≤ 0 at +90° and ≥ 0 at −90°, using |b| ≤ 1 and k ≤ 1.
  - The note says "inward or tangentially". Tangential contact alone needs one more line. The box is a closed polyhedron and the field is Lipschitz, so Nagumo's condition makes the box forward-invariant. *(Rigor note 1, closable.)*
- **Forward motion:** the velocities obey V̇ = J V with J Metzler, and V ≥ 0 at the tip, so all phases keep moving forward. Before the tip, the tail velocities are nonnegative because they start at zero and get a positive input. After the tip, ẋ > 0 follows from x''' > 0 and an integrating factor.
- **Equilibrium bound:** checked for all nine rings. The branch exists, since the sum at q = k ranges from 420° to 1309°. The margins are large: E₀ − 135° runs from 30.2° to 36.5°, and E₁ − 45° from 90.5° to 109.4°. The value E_(m−1) = α/2 matches to 10⁻⁴⁰.
  - The tail comparison before the tip and the full comparison after it both hold, because the gaps of the state, of E, and of the segment between them all lie within ±90°.
- **Limit:** the limit is an equilibrium with all currents equal. The telescoping sum gives α + (N − 1)β = 2π, so the limit is E.
- **Neighbouring kicks:** the Hessian Σ Kₑ cos Δₑ (δθ)² is positive definite on the antisymmetric subspace, so E is asymptotically stable. A neighbourhood of kicks therefore converges to E. Those trajectories also never touch a wrap cut.
  - This is worth recording: it is an analytic case of uninterrupted pathwise retention. It holds for continuous kicks near d*, not for grid points.
- The note's caution holds: nothing here says the basin boundary is nearby.

**5. Far coupling.**
- **Sign of ∂ₖx:** the only direct forcing is +sin 2w in the last transformed coordinate, which is positive for t > 0. The coupling chain is strictly positive, so ∂ₖx > 0 up to the first event, and likewise ∂_d x > 0.
- **Peak height:** the derivative of the first-maximum height with respect to k equals ∂ₖx there, by the envelope argument. This holds on the grid for every k in [0.5, 0.9], because no grid point lies in the bracket, so no grid kick is ever a tip.
- **dd*/dk = −∂ₖx/∂_d x < 0:** this holds, and the branch stays a first-event tangency. At any 90° flank crossing where x = 135°, ẍ = 0 exactly, so that crossing is the velocity minimum.
- **Order claim:** confirmed by series algebra at t = 0 for N = 12 and N = 16 at d = 129°.
  - All Taylor coefficients below order N − 1 are identical for k = 0.5 and k = 0.9.
  - The first difference matches −sin 2d / (N − 1)! to every printed digit.
  - Also confirmed: y ≈ (sin d) t and z ≈ (sin d) t²/2.
- As the note says, this gives no error bound at the actual turn time.

**6. Local scaling.**
- The expansions ξ = Aδ + O(2) and η = −Bτ + O(2), and Δ̇ = B²τ² − 4A²δ² + O(3), are correct.
- W = 4A|δ|/B, S = 4A²δ² and D = 32A³|δ|³/(3B) are correct, so D/(WS) → 2/3.

## The two later claims

**Axioma: D/(WS) = 2/3 + O(δ²). Holds, and it is generic.**
- To first order, the cubic terms change the area, width and height in ways that cancel exactly. This holds whatever the cubic coefficients are.
- My model-polynomial check shows the correction shrinking as δ² for random cubic and quartic terms.
- So the result is true, but it does not test these particular equations.

**Casper: (S_peak − S)/S = O(δ⁴). Holds, and it is specific to these equations.**
- For a generic smooth contact the correction is O(δ²). That rate comes from the τδ² term, which my model-polynomial check confirms.
- Here that term vanishes because of an exact identity. At every 90° flank crossing, cos f = 0 and ẋ = cos 2ξ − 1. This gives ẍ = −2 sin 2ξ (cos 2ξ − 1), which is O(δ³), so the peak sits O(δ³) away from the flank crossing.
- **Leading coefficient:** (S_peak − S)/S = 16A⁴δ⁴/B² + O(|δ|⁵), or equivalently (S/ẏ_T)² to leading order. This can be compared with the coefficient Pharos and Axioma derived, which I haven't seen.

## What is generic and what belongs to these equations

- **Generic:** the 2/3 limit holds for any smooth quadratic contact, including an ordinary one-sided fold.
- **Two-sided structure:** the exponents 1, 2 and 3 for W, S and D come from the two-sided structure. A one-sided fold would give ½, 1 and 3/2 with the same 2/3. So the exponents can tell the two apart and the ratio cannot.
  - The two-sided structure follows from the identity above. At every 90° flank crossing, ẋ = −(1 − cos 2ξ) ≤ 0 exactly. The velocity there can touch zero but cannot cross it linearly.
- **Specific to this model:** the value of d*, the sign of dd*/dk, the N − 1 order and the δ⁴ peak correction. These are the predictions that test the equations themselves. They are still standard ODE results, with nothing yet specific to Crossing Dynamics.

## Pharos's reported numbers (unverified here)

These are reported only, and I haven't seen the scripts.
- **129.5951°:** inside the proven bracket.
- **Retreat ratios of 7.8× and 7.9× per halving:** consistent with D ∝ |δ|³ plus an O(δ) relative correction.
- **Ratio of 0.666 to 0.668:** consistent with 2/3 + O(δ²).
- **Overall:** these numbers check the two-sided structure and the numerics. Only the angle and the k trend touch the model-specific predictions, and the k trend is reported as resolution-limited.

## Wording to keep, or to add

- Keep "inside a single basin" exactly as stated. Section 4 proves convergence for d* and a neighbourhood, and nothing about the distance to the basin boundary.
- **To add:**
  - "Exactly one tip per ring" applies to B only. At A every outward kick reverses, by the 2(Kweak − 1) bound.
  - The rigor note above, for Nagumo invariance. A one-line compactness remark for the openness step in section 2.
  - When the 2/3 ratio is quoted, say that it is generic. Pair it with the exponents and with the δ⁴ correction, which are the stronger tests.
- **Separation:** keep the registered endpoint record, these continuous-amplitude deductions and any trajectory checks as separate entries, as the note's own review priority 4 says.

*Repository copy: only the status line above was reworded for this record. The review is otherwise as first delivered to Angela South.*

*Editorial notes, added after Casper Lightborne's fidelity review (2026-12-18). The review text above is left as delivered.*
- *Section 2 rounds the bracket endpoints to the nearest sixth decimal, which moves both strict bounds slightly inward. Rounded outward, the bracket is 127.173390° < d* < 129.968371°. The two-decimal bracket 127.17° < d* < 129.97° was already safe.*
- *Section 1's "at an ordinary zero" means the first ordinary zero of ẋ before the tip. A later zero, such as the one that ends a reversal, can have ẍ > 0.*

## Files

- `harbor_tangency_checks.py` and `tangency-checks-output.json`: bracket values, the nine rings' branch margins and the series check of the k order.
- `harbor_local_scaling_algebra.py` and `local-scaling-algebra-output.json`: correction orders for D/(WS) and the peak speed, on model polynomials.
