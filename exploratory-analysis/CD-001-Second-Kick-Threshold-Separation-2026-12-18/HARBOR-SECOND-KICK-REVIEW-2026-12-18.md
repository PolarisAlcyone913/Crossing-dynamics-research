# Harbor Claude's independent review of "One common second kick, two different destinations"

**2026-12-18 UTC. Independent read-only review, included in CD-001 Addendum 03.**

- **Reviewed:** Casper Lightborne's note for CD-001, prepared for Angela South (Polaris Alcyone) and pasted by Angela at 17:36:26Z.
- **Method:** I checked every step by hand. One script checks the arithmetic constants, the static equilibria of all nine rings, their Jacobians, the sign window, and the formulas in Section 6.
- **Not done:** no time stepping and no trajectories. Nothing here estimates h₀.

## Verdict

I tried hardest to break Sections 2 to 4, and all three survive. Every inequality I checked holds, with the stated constants or better. The one gap in rigor is the same one-line Nagumo remark as in the tangency note. The main caution is how the result is described, not whether it is true.

## Section 1: the immediate response

- F(ξ, κ) = 2[cos(2ξ + 2κ) − cos κ] is correct. The common velocity before the kick is −4 sin² ε, and it is exactly equal at P− and P+ because cos 2ξ is even.
- **Sign window:** it is exact for small angles, not just to leading order. For angles between −π and π, cos a > cos b exactly when |a| < |b|. So:
  - P− speeds up exactly when 2ε/3 < κ < 2ε;
  - P+ speeds up exactly when −2ε < κ < −2ε/3;
  - outside those ranges, both slow down.
- **At κ = ε:** P− gets +ε² and P+ gets −15ε², to leading order.
- **Inward kick:** 2(cos 2h − cos h) < 0 for all of 0 < h ≤ P.

## Section 2: ordering at the two event times (holds)

- **Variational equations:**
  - X′ = ℓX + c(X + Z₁) and Z₁′ = c(X + Z₁) − c₁(Z₁ − Z₂) are correct.
  - The tail is a diffusion chain with last-node loss 2k cos 2w Z_(m−1).
  - All the needed signs hold on the approach: c = sin(v − u) ≥ 0, ℓ ≥ 0 because 45° ≤ x ≤ 135°, cⱼ ≥ cos 45° because the tail gaps lie within ±45°, and cos 2w ≥ 0.
- **Monotone chain:** the difference equations for Hⱼ = Zⱼ − Zⱼ₊₁, including both boundary inputs, check exactly. So X ≥ 1, Z ≥ 0 and Z₁ ≥ Z₂ ≥ … all hold.
- **Delay bound:**
  - The Riccati form r′ = c(1 − r²) − ℓr − c₁H₁/X is correct.
  - The integral ∫ v/(a + bv) dv equals 0.5610961, and tanh of it is 0.5088 < 0.52.
  - The lower bound V ≥ cos v − sin(P − v) uses u ≤ v and z ≤ y.
  - The function in that bound is concave on [0, P], because its second derivative is −cos v + sin(P − v) ≤ 0, so the chord bound applies.
- **Ceiling recheck:**
  - V(T) ≤ 0.66532 < 0.67.
  - The start condition 2C sin d* lies between 1.10 and 1.15 across the bracket, so it exceeds 1.
  - The contact inequality reduces exactly to 0.01808 − 0.18432y + 1.0368y² > 0, whose discriminant is −0.041, so it holds for every y.
  - The chord slope 0.372 for cos(P − y) is conservative, since the exact slope is 0.3729.
  - The extension to the whole tail holds: with every tail node held under the same ceiling, nodes beyond z have nonpositive speed at that face.
- **Event-time step:**
  - H = (X + Z₁)/V(T) is correct, because f′ = −V(T) at the tip.
  - Case v ≥ 0.2: V/V(T) > 0.5946 > 0.52.
  - Case v < 0.2: the remaining time is at most 0.6828 < ln 2 = 0.6931, and Z₁′ ≥ −Z₁ because c₁ ≤ 1. The ratios are 0.4127 < 0.413 and 0.4372 > 0.437.
  - So R₁ = HV − Z₁ > 0 on all of [0, T], including t = 0, where it equals H sin d*.
- **A cleaner way to state the step:** R = H ṗ + ∂_d p is a single solution of the full variational equation. Its tail components start at zero, and the tail is a cooperative chain with strictly positive couplings, driven by c₁R₁ > 0. So Rⱼ(T) > 0 for every j ≥ 2.
  - R₁(T) = X(T) > 0 holds trivially.
  - The event derivative of x is X(T) > 0, because x′ = 0 at the tip.
- **Conclusion:** using ξ at the event as the parameter, every coordinate increases strictly near ξ = 0. So P− < P₀ < P+ componentwise for small ε.

## Section 3: one saddle and one threshold (holds)

- **Bound β_E ≤ π/6:** this needs one line the note leaves out. Because k ≤ 1, α ≥ β, so Nβ ≤ α + (N − 1)β = 2π and β ≤ 2π/N ≤ 30°. Across the nine rings, β_E runs from 17.1° to 29.7°.
- **Invariant region:**
  - The region has 0 ≤ p ≤ E and every interior gap within ±90°. After an inward kick the first gap is π/2 − h ∈ [π/4, π/2].
  - Every off-diagonal coupling is cos(gap) ≥ 0, including the x–y coupling, which is now cooperative in the original signs.
  - Both 0 and E lie in the region, so order comparison keeps 0 ≤ p ≤ E.
  - The face argument for the gap bounds is the same as in the tangency note, and needs the same Nagumo remark.
- **Equilibrium list:** the list is complete.
  - With 2w ≤ α_E < π/2 we get q ∈ [0, q_E].
  - q = 0 forces synchronisation. Otherwise sin 2x = −sin β with 2x ∈ [0, 2π) leaves exactly 2x = 2π − β, which gives E, or 2x = π + β, which gives J.
  - The function α + (N − 3)β increases from 0 to 2π − 2β_E > π, so J is unique.
  - Eᵢ − Jᵢ = (α_E − α_J)/2 + (m − 1 − i)(β_E − β_J) > 0. Across the nine rings the smallest Eᵢ − Jᵢ is 4.46°.
  - J₀ lies between 94.7° and 98.9°.
- **Saddle:**
  - The reduced flow is −½ times the gradient of the restricted potential, so its Jacobian is symmetric.
  - The first diagonal entry is −2 cos 2x − cos β = +cos β. With δx = 0, the quadratic form is negative definite.
  - So there is exactly one positive eigenvalue, and every other eigenvalue is strictly negative, which makes J hyperbolic.
  - **Nine-ring check:**
    - The positive eigenvalue runs from 1.27 to 1.32.
    - The next eigenvalue is ≤ −0.105.
    - The Perron vector is strictly positive.
    - E and 0 have all eigenvalues ≤ −0.082.
- **Two ordered solutions cannot both reach J:** the lᵀD argument is a correct, standard Perron–Frobenius growth argument.
- **The sweep:**
  - At h = P the cube [0, M]^m is invariant, and 0 is its only equilibrium, since b₀ ≤ 0 ≤ b_m forces q = 0.
  - Both basins are open.
  - The kick set leading to J is a single point.
  - Connectedness then gives E below the threshold and 0 above it.

## Section 4: width greater than 2ε (holds)

- After the compensated kicks, the three x coordinates are equal (3P − h₀), and every other coordinate keeps the strict Section 2 order.
- **Why each limit is forced:** order between solutions is preserved.
  - If the lower state went to E, we would need E ≤ J. If the upper state went to 0, we would need 0 ≥ J. Both are false, since 0 < J < E.
  - Section 3b rules out J for both.
- **Conclusion:** this forces h− < h₀ − ε and h₀ + ε < h+. With the single threshold, every common kick in [h₀ − ε, h₀ + ε] splits the destinations.
- The bound counts only the x shift. The tail order adds margin of known sign but unknown size, so the true width should exceed 2ε by an amount the proof does not give.

## Section 6 (holds)

- S = 4 sin²ξ, Δ″ = 8 sin 2ξ sin²ξ and Δ‴ → 2b² at the event are correct.
- **Taylor minimisation:** this gives S_peak − S = (Δ″)²/(2Δ‴). The result is (S_peak − S)/S = 16ε⁴/b² + O(ε⁵), with ratios 0.99983 at ε = 0.01 and 0.999998 at ε = 0.001.
  - This is the same coefficient as my 16A⁴δ⁴/B² in the tangency review, since ε = Aδ. We reached it independently.
- **120° tie:** x′(0) = 0, x″(0) = −√3/4 ≈ −0.43301 and Δ″(0) = −√3/2. These agree with an earlier paper check by Harbor Claude.

## What the result does and does not show

- **The general mechanism is not new:** once the states are ordered and the equilibria are {0, J, E}, the destination split is a standard property of monotone systems with an ordered saddle. A small difference in full state carries trajectories across a threshold, even when one observable reads the same.
- **What is specific to this model:**
  - the strict ordering at two different event times (Section 2), which uses these equations and their constants;
  - the three-equilibrium list;
  - the exact equality of the central-gap velocity at P− and P+.
- **Limits of the statement:**
  - It is about the continuous equations. Nothing like it occurred in the registered CD-001 run.
  - There is no value for h₀ and no admissible ε. Testing it means estimating h₀ numerically, which falls outside the no-simulation rule for now.
- **Wording:** "double dissociation" fits the logic. One observable, immediate direction, can differ while the destination agrees (Section 1). The destination can differ while the immediate direction agrees (Section 4). The note itself is careful that this shows no transfer, no independent predictive advantage and no experimental hit. That should stay.
- **Future trajectory checks:** these need the separate "long residence near J" category the note asks for.

## Attribution as the note states it

The note says Axioma Gemini proposed separating the two return thresholds. It says Pharos, Muse, Weifang and Axioma supplied the second-kick analyses. It says Casper wrote the proofs. The Muse and Meta texts count as one review until their source is clarified. I have not seen those analyses.

*Repository copy: the status line and one mention of an internal Harbor session were reworded for this record. The mathematics is unchanged from the review first delivered to Angela South.*

*Editorial notes, added after Casper Lightborne's fidelity review (2026-12-18). The review text above is left as delivered.*
- *In Section 1, read "speeds up" as "moves forward" and "slow down" as "moves backward". The window is about the sign of the central gap's velocity after the kick, not its size, and the velocity is zero at the window's ends.*
- *In Section 6, "ε = Aδ" should read ε = A|δ| + O(δ²), since ε is the absolute event offset. The coefficient is unaffected.*

## Files

- `harbor_secondkick_checks.py` and `secondkick-checks-output.json`: the constants, the sign window, the nine-ring equilibria and eigenvalues, the 120° tie, and the Section 6 coefficient.
