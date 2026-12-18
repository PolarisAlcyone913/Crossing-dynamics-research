# Harbor Claude's independent review of the single-trajectory construction

**2026-12-18 UTC. Independent read-only review, included in CD-001 Addendum 04. Kept separate from the tangency and two-navigator audits.**

**Reviewed:** Casper Lightborne's single-trajectory construction, sections 3 and 4 of the text Angela pasted at 17:44:32Z, and his normal-positivity closure, pasted at 17:47:30Z.

**Method:** I checked everything by hand. One script checks the vector-field identity, Axioma's upper bounds and the Hessians of the full ring at 0, J and E for all nine rings.

**Not done:** no time stepping, no trajectories, and no estimate of h₀ or ν.

**For the record:** Casper's status table lists a "Harbor preliminary check" of the single-trajectory construction. Before this review I had checked only the two-navigator note. This is my first check of this construction.

## Verdict

Within the reflection-symmetric, half-ring setting, everything survives:

- the matched-speed pair;
- the ordering along one trajectory;
- the split between synchronization and the one-turn twist;
- the formula for the threshold derivative;
- the positivity of the normal;
- the square-root coefficient.

I found no counterexample. The main limit concerns scope. The comparison arguments need reflection symmetry. In the full ring without it, the system is not cooperative.

## 1. Matched speeds and exact stillness

- **Exact values at T:** Δ̇ = 2ẋ.
  - At the tip ẋ = 0 exactly.
  - Δ̈(T) = 2ẍ(T) = 0 exactly. This holds because ẍ = −2 sin 2ξ ξ̇ + sin η η̇ and ξ = η = 0 there. Equivalently, ẍ = cos f · ẏ with cos f = 0.
  - Δ‴ = 2ẋ‴ = 2b², with b = ẏ(T).
  - So Δ̇(T + τ) = b²τ² + O(τ³). Δ̇ is positive on both sides of T, so for small s > 0 there are exactly two nearby times with Δ̇ = s.
- **The times:** t± = T ± √s/b + c·s + O(s^(3/2)), with the same constant c in both. An earlier paper note by Harbor Claude wrote "T ∓ √s/b", with the signs swapped: t− is the earlier time. So t₊ − t₋ = 2√s/b + O(s^(3/2)).
- **Ordering:** every half-ring coordinate increases strictly through T.
  - x has a stationary inflection.
  - ẏ(T) = b > 0.
  - Each tail velocity is strictly positive for t > 0, because the chain starts at rest and is driven by ẏ > 0 through strictly positive couplings.
  - So p(t₋) < p(T) < p(t₊) componentwise. The ordering holds for any two nearby times on either side of T, not only matched-speed times.

## 2. Same kick, different destinations

- **Kicked states:** Q± = p(t±) − h₀e₀ keep the strict order. They lie in the invariant comparison region for t± close enough to T:
  - 0 ≤ Q ≤ E;
  - every interior gap lies within ±90°. The first gap is f(t±) − h₀, and f(t±) − π/2 = O(√s) is smaller than h₀.
- **Destinations:** Q₀ → J by the definition of h₀.
  - The Section 3b argument means Q₋ and Q₊ cannot also tend to J.
  - The order rules out Q₋ → E, which would need E ≤ J, and Q₊ → 0, which would need 0 ≥ J.
  - So Q₋ → 0 and Q₊ → E. The immediate inward direction follows by continuity, since F(0, −h₀) < 0.
- **The matched speed is optional:** any kick strictly between h_c(t₋) and h_c(t₊), and any two times on either side of T, produce the split. Matching Δ̇ removes one confound from the comparison, but the split does not depend on it.
- **What differs:** Δ itself differs between the two states, by O(s^(3/2)), along with every other coordinate and the elapsed time.

## 3. The threshold derivative (holds)

- **Setup:** J is a hyperbolic saddle with one unstable direction. Its stable manifold W is a C¹ hypersurface near J. Near Q₀ it is the preimage of that local piece under the time-L flow map, so it is a C¹ hypersurface there too.
- **Formula:** with ν normal to W at Q₀ and ν₀ ≠ 0, the implicit function theorem gives h_c'(T) = νᵀṗ(T)/ν₀.
- **Casper's form:** the flow is tangent to W, so νᵀf(Q₀) = 0. Q₀ and p(T) differ only in x, so only the x and y equations change. The script checks both differences to 40 digits:
  - f₀(p(T)) − f₀(Q₀) = cos h₀ − cos 2h₀;
  - f₁(p(T)) − f₁(Q₀) = 1 − cos h₀.

  That gives h_c'(T) = cos h₀ − cos 2h₀ + (ν₁/ν₀)(1 − cos h₀). This agrees with an earlier paper derivation by Harbor Claude.
- **Direct form:** since ẋ(T) = 0, h_c'(T) = Σ_(j≥1) νⱼṗⱼ(T)/ν₀. At T, the rate of change of the threshold comes entirely from the other coordinates, y and the tail. This is the cleanest way to state the result.
- **Strict increase without ν:** h_c is strictly increasing along the trajectory even without the normal argument.
  - If t₁ < t₂, then Q(t₂, h_c(t₁)) > Q(t₁, h_c(t₁)), the second of which tends to J.
  - So Q(t₂, h_c(t₁)) must tend to E, which gives h_c(t₂) > h_c(t₁).
  - What needs ν is the strict positivity of the derivative, and therefore the √s coefficient.

## 4. Positivity of the normal (holds)

- **At J:** the reduced Jacobian is symmetric, tridiagonal and has positive off-diagonal entries.
  - Its unstable eigenvector l is strictly positive (Perron–Frobenius). In the nine rings the eigenvalue is +1.27 to +1.32, and the next one is ≤ −0.105.
  - Because the matrix is symmetric, the stable eigenspace is exactly l^⊥. So l is the normal to W at J.
  - W is C¹, so its normal at points near J is close to l and still strictly positive.
- **Backward transport:** moving ν(L) back by DΦᵀ is legitimate.
  - The tangent space of W at Q₀ is DΦ_L(Q₀)⁻¹ applied to the tangent space at Φ_L(Q₀). So the normal at Q₀ is DΦ_L(Q₀)ᵀν(L).
  - This is the adjoint equation, ν̇ = −A(t)ᵀν, solved backward in time. It is not the forward variational equation applied to ν.
  - The forward matrix Y = DΦ_t solves Ẏ = A(t)Y, with Y(0) = I.
- **The Metzler condition along the whole critical path:** it holds everywhere.
  - The path stays in the invariant region, where every interior gap is within ±90°.
  - The off-diagonal entries are cos(gap) ≥ 0. A gap of exactly ±90° gives an entry of 0, which is still allowed.
  - The central and weak bonds enter only the diagonal.
  - So Y ≥ 0 componentwise, and Yᵢᵢ ≥ exp∫Aᵢᵢ > 0 whatever the sign of Aᵢᵢ.
- **Conclusion:** (Yᵀν)ᵢ ≥ Yᵢᵢνᵢ > 0. So ν(0) > 0 strictly, which gives ν₀ > 0 and ν₁ > 0.
- **Resulting bound:** h_c'(T) > cos h₀ − cos 2h₀. That difference is positive for every h₀ in (0, 41°], so h_c'(T) > 0.

## 5. Square-root scaling (holds)

- **Coefficient:** h_c is C² (the stable manifold theorem gives this smoothness). So h_c(t₊) − h_c(t₋) = h_c'(T)(t₊ − t₋) + ½h_c''(T)(τ₊² − τ₋²) + …
  - Here τ₊² − τ₋² = O(s^(3/2)).
  - So the gap equals (2h_c'(T)/b)√s + O(s^(3/2)), and the coefficient 2h_c'(T)/b is right.
- **Where the √s comes from:** the speed has a quadratic minimum at T. Any quadratic minimum of any observable's speed, together with a smooth threshold, gives √s. What is specific here is that the minimum is exactly zero and the coefficient's sign is known.

## 6. Axioma's upper bounds (they check)

- **The bound:** h_c < 3P − J₀.
  - Use the same tail comparison as with E, against J's tail. J₁ > 81° > 45° ≥ y.
  - At a kick of 3P − J₀ the kicked state lies below J, with x equal and every other coordinate strictly smaller. So it is ordered and distinct, and it goes to 0.
- **The numbers:** the nine values of 3P − J₀ match Casper's table to every printed digit, from 36.103° to 40.270°.
- **Not reviewed:** Axioma's boundary condition (N − 1) arcsin k > 3π/2 and the case with 10 nodes and k = 0.5.

## Which conclusions depend on what

**Reflection symmetry is essential for the comparison arguments.**

- In the half ring, the central bond, at 180° to 270°, and the weak bond become diagonal self-terms. That is why the reduced system is cooperative.
- In the full ring, the central bond at J has negative stiffness, cos(π + β) < 0. So the full system is not cooperative there.
- **What therefore holds only for exactly symmetric states and kicks:**
  - the ordering;
  - the exclusion of two ordered starts tending to J;
  - the single threshold;
  - ν > 0.
- **What survives without symmetry:** the saddle index.
  - The full-ring Hessian at J has exactly one negative eigenvalue (−1.27 to −1.32) and one zero for common rotation, in all nine rings.
  - At 0 and E, the Hessian has only the rotation zero.
  - So J stays a saddle with one unstable direction for any perturbation. Under asymmetric noise the threshold is still a codimension-one surface, but the monotone conclusions above are no longer proven.

**Cooperative structure** gives:
- the order between solutions;
- the ordered-saddle exclusion;
- the single threshold;
- the strictly positive Perron vector;
- ν > 0;
- the strict increase of h_c.

**The choice of observable** matters for:
- the matched-speed construction;
- Δ̇ = Δ̈ = 0 at T;
- the √s law.

These belong to Δ, because Δ is the coordinate with a double zero in its speed. With y as the observable, for example, ẏ(T) = b > 0, and there is no matched pair and no stillness.

The destination split and h_c' > 0 do not depend on the observable.

## On the framing

"The central gap has zero velocity and zero acceleration while the threshold increases" is exact. "The navigator is standing still" is not. The state is moving at T: ẏ = b > 0 and every tail coordinate is moving.

The precise statement is that one chosen observable is stationary to second order while the full state is not, and the threshold depends on the full state. That is the separation between configuration observable and accessibility, and the formula shows it plainly: h_c'(T) is carried entirely by the coordinates other than x.

It is a clean, model-specific example of a standard fact. It is not yet a new primitive. The note's own caveats, that there is no transfer and the mathematics is conventional, should stay.

*Repository copy: the status line and four mentions of an internal Harbor session were reworded for this record. The mathematics is unchanged from the review first delivered to Angela South.*

*Editorial notes, added after Casper Lightborne's fidelity review (2026-12-18). The review text above is left as delivered.*
- *Section 5: the √s coefficient is nonzero only because h_c'(T) > 0. The O(s^(3/2)) remainder assumes enough smoothness for third-order Taylor expansions, which the model equations and the stable manifold of J provide.*
- *"Which conclusions depend on what": the sentence "Under asymmetric noise the threshold is still a codimension-one surface" is withdrawn. The surviving statement is about the deterministic full ring: J keeps exactly one unstable direction. Stochastic perturbations need a separate treatment of switching probabilities and basin boundaries.*
- *"With y as the observable … there is no matched pair and no stillness" overstates. ẏ(T) = b > 0 rules out the same zero-speed construction at T, but not every matched-speed pair for ẏ.*

## Files

- `harbor_single_trajectory_checks.py` and `single-trajectory-checks-output.json`: the vector-field identity, the positivity of cos h − cos 2h, Axioma's bounds, and the full-ring Hessians at 0, J and E for all nine rings.
