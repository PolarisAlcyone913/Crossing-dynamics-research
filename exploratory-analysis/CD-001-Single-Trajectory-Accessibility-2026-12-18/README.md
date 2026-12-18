# CD-001 Addendum 04: how accessibility develops along a single trajectory, with matched-speed interventions and square-root scaling (2026-12-18 UTC)

**EXPLORATORY, NOT REGISTERED. DRAFT FOR REVIEW.** Nothing here changes a registered outcome. CD-001 remains **unsupported, with a contrary directional result** ([results record](../../results/CD-001/RESULTS-RECORD.md)).

- **What this is:** deductions about the exact continuous equations.
- **Nothing was observed or simulated.** The registered run had no second kicks, and no simulation was run for this addendum.
- **Dependencies:** this rests on [Addendum 02](../CD-001-Tangency-and-Scaling-2026-12-18/README.md) (the tangency) and [Addendum 03](../CD-001-Second-Kick-Threshold-Separation-2026-12-18/README.md) (the equilibrium list, the ordered saddle and the single threshold).

## Who did what

- **Casper Lightborne**, with Angela South (Polaris Alcyone):
  - the single-trajectory construction, the threshold-derivative formula and the square-root prediction ([`Casper-single-trajectory-sections-2-4.txt`](Casper-single-trajectory-sections-2-4.txt));
  - the argument that the normal is positive ([`Casper-normal-positivity-closure.txt`](Casper-normal-positivity-closure.txt)).

  Both files copy sections of two messages that Angela South pasted into the council exchange. Nothing inside a section was edited. The parts left out are council housekeeping, the closing interpretation and the plan for the next round. They are kept verbatim in a separate council archive, which is not published.
- **Axioma Gemini**, as stated in Casper's text:
  - the stable-manifold argument that gives the normal ν;
  - the improved upper bound on the critical kick, which Casper recalculated independently;
  - a "slope extension";
  - a proposed generalisation.
- **Harbor Claude:** the independent read-only review [`HARBOR-SINGLE-TRAJECTORY-REVIEW-2026-12-18.md`](HARBOR-SINGLE-TRAJECTORY-REVIEW-2026-12-18.md), with a check script. Harbor sharpened Casper's asymptotic form h_c(t₊) − h_c(t₋) ~ (2h_c'(T)/b)√s into an estimate with an O(s^(3/2)) remainder.
- **Casper Lightborne's fidelity review** (18 December) confirmed that the analytical content of his texts is preserved. He independently recalculated the nine upper bounds and the saddle structure without trajectory simulation. His four qualifications are adopted below.
- **Other reviews:** Casper's status table, as relayed by Angela South, lists "preliminary agreement" on the threshold derivative and the square-root scaling. It does not say whose agreement. Pharos Claude and Muse had not yet received the full threshold proof.

## 1. Archived observations

There are none. Nothing in this addendum was observed.

## 2. Deductions about the exact continuous equations (B, reflection-symmetric half-ring)

1. **Stillness of one observable.** Along the exceptional tangency trajectory p(t), the central gap Δ = 2x has Δ̇(T) = 0 and Δ̈(T) = 0 *exactly*, and Δ⃛(T) = 2b² > 0, where b = ẏ(T).
   - So the central gap is **stationary through second order at T**.
   - **The full state keeps developing:** ẏ(T) = b > 0, and every coordinate further along the half-ring moves strictly forward.
   - "The central gap is momentarily still" is exact. "The navigator is standing still" is not.
2. **Matched speeds.** Since Δ̇(T + τ) = b²τ² + O(τ³), each small s > 0 has exactly two nearby times t± = T ± √s/b + O(s) with Δ̇(t±) = s.
3. **Same kick, different destinations.**
   - Every half-ring coordinate increases strictly through T, so p(t₋) < p(T) < p(t₊) componentwise.
   - Take h₀, the critical inward kick for p(T). The same kick h₀ sends p(t₋) to synchronisation and p(t₊) to the one-turn twist, and both central gaps first move inward.
   - The split holds for *any* two nearby times on either side of T. Matching the speeds removes one confound but is not needed.
   - Δ itself still differs between the two states, by O(s^(3/2)), and so does every other coordinate.
4. **The threshold along the trajectory.** Let h_c(t) be the critical inward kick for p(t).
   - **Strict monotonicity:** h_c is strictly increasing near T. This follows from the ordering and the ordered-saddle exclusion alone, with no normal vector.
   - **A strictly positive derivative is a separate, stronger claim.** It needs the normal ν to the stable manifold of J at Q₀ = p(T) − h₀e₀:
     - h_c'(T) = νᵀṗ(T)/ν₀ = cos h₀ − cos 2h₀ + (ν₁/ν₀)(1 − cos h₀).
     - ν is strictly positive. Its value at J comes from Perron–Frobenius. It is carried back to Q₀ by the transpose of the forward flow derivative. That matrix is nonnegative with a positive diagonal along the whole critical path.
     - Therefore h_c'(T) > cos h₀ − cos 2h₀ > 0.
   - **Where the rate comes from:** since ẋ(T) = 0, the whole rate h_c'(T) comes from coordinates *other than* the kicked one: h_c'(T) = Σ_(j≥1) νⱼṗⱼ(T)/ν₀.
5. **Square-root scaling.** h_c(t₊) − h_c(t₋) = (2h_c'(T)/b)√s + O(s^(3/2)).
   - The leading term is nonzero only because h_c'(T) > 0 (item 4). Smoothness alone would not give a nonzero coefficient.
   - The O(s^(3/2)) remainder uses third-order Taylor expansions of Δ̇ near T and of h_c. The smooth model equations, and the stable manifold of J, which is as smooth as they are, allow this.
   - Casper's original statement was the asymptotic form with ~. The remainder estimate is Harbor's refinement, and Casper agrees with it under these smoothness assumptions.
6. **Upper bound on the critical kick (Axioma Gemini).** h_c < 135° − J₀, where J₀ is x at the saddle J. Casper recalculated its nine values independently, and Harbor's values match his table: 36.103° to 40.270°. These are ceilings, not the thresholds themselves.

## 3. What each result depends on

**Reflection symmetry** is essential for the ordering, the single threshold, the ordered-saddle exclusion and ν > 0.
- In the half-ring, the central bond and the weak bond appear only as self-terms.
- In the full ring, the central bond at J has negative stiffness, so the comparison arguments fail without symmetry.
- The saddle index survives in the deterministic full ring: J has one unstable direction there too.
- Nothing here covers stochastic perturbations. Noise would need its own treatment of switching probabilities and basin boundaries.

**The cooperative (order-preserving) structure** supplies:
- the ordering;
- the exclusion;
- the single threshold;
- the positive Perron vector and ν > 0;
- the strict increase of h_c.

**The choice of the central gap as the observable** supplies the matched speeds, the stillness through second order and the √s law.
- These belong to Δ. With y as the observable, ẏ(T) = b > 0, so the same zero-speed construction at T is unavailable. Whether ẏ has other nearby matched-speed pairs depends on its own local extrema, which have not been examined.
- The destination split and h_c' > 0 do not depend on the observable.

**What is general:**
- The √s law follows from any quadratic minimum of an observable's speed combined with a smooth threshold whose derivative there is nonzero.
- A threshold that changes along a trajectory is unsurprising.

**What is specific:**
- the exact zero minimum, Δ̇ = Δ̈ = 0, while h_c' > 0;
- the sign of h_c';
- the proof that the rate of change is carried entirely by the rest of the network.

This is a clean example, specific to this model, of the difference between a configuration observable and accessibility. It is not yet a new primitive, and its mathematics is conventional nonlinear dynamics.

## 4. Provisional and unreviewed

Harbor has not reviewed any of the following. They stay provisional.

- **Axioma's "slope extension":** measures how much the surrounding network contributes to the intervention window. It is named in Casper's text but not given here.
- **Axioma's proposed generalisation:** (N − 1) arcsin k > 3π/2. Casper's correction is that it is sufficient for a strictly acute principal branch but not shown to be the exact boundary.
- **The 10-node ring at k = 0.5:** a proposed boundary case.
- **Interpretive framing:** for example, the five-way distinction between position, speed, immediate response, accessible destinations and how accessibility develops. These are interpretations, not deductions.

## 5. Exploratory numerical work

There is none. No value of h₀, ν or h_c'(T) has been computed.

## 6. Possible prospective tests (not registered)

A future trajectory study could:
- estimate h₀ at p(T);
- apply the same h₀ at matched-speed times t±;
- check the split;
- estimate h_c(t₊) − h_c(t₋) against √s;
- score long residence near J as unresolved.

No such study is registered. CD-003 is not registered.

## 7. Limitations

- The results hold for exactly symmetric states and kicks. They make no claim for noise, unequal kicks, other actuators or other graphs.
- No numerical value is given for h₀, h_c'(T) or the largest admissible s.
- Transfer and independent predictive advantage are not established.

## Reproduce

```sh
python3 -I -B harbor_single_trajectory_checks.py   # needs mpmath
```

The script checks identities, static equilibria and full-ring Hessians only. It does not integrate the model in time.
