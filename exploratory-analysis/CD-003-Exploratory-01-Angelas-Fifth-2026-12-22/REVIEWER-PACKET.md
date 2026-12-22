# External reviewer packet: Angela's Fifth

This page is meant to be read on its own. It states the claim, its assumptions, the derivation as it stands, how to reproduce every number, what has and has not been checked, and the questions we most want a reviewer to try to break. **All checking so far is AI work. No human has verified it.**

## 1. The claim

**Setting.** Phases θᵢ on a ring of N nodes, indices modulo N, with

θ̇ᵢ = Σ_(j = i ± 1) Kᵢⱼ f(θⱼ − θᵢ),  f(x) = sin x + λ(1 − cos x),

with no normalisation. This is Cross's coupling (Phys. Rev. E 85, 046214, Eq. 5), equivalently a Sakaguchi-type phase lag with λ = tan α. Every edge has weight 1 except one edge of weight κ ∈ (0, 1), and h = 1 − κ. The initial state is θ₀ = −a, θ₁ = +a and every other phase 0. The output is Δ = θ₁ − θ₀.

**Placements.** For m ≥ 1, the weak edge is L = edge −(m+1), joining −m−1 and −m; or R = edge m+1, joining m+1 and m+2; or B = edge N/2. Each is compared with the same network with that edge restored (the uniform reference X), or with B.

**Claim (exact for the cases computed; proposed in general).** At a = 2π/3 and λ = 1/√3, for even N ≥ 2m + 6, the first nonzero time derivative at t = 0 is:
- for Δ_L − Δ_B: order 2m + 3, value 4(m+1)√3h;
- for Δ_R − Δ_B: order 2m + 1, value −√3h.

At N = 2m + 4 the left value is (4m+5)√3h. For any other λ, both contrasts begin at order 2m + 1, with values −√3h(√3λ ∓ 1)²/4. The pair (a, λ) = (2π/3, 1/√3) is the unique point with 0 < a < π where both of the factors U = f(−a) and W = f′(a) vanish. Each factor alone delays the left contrast by one order.

**Generalized form** (attributed to Weifang Mohong; no written proof yet). With θ₁(0) = b, the left value against X is (4(m+1)/√3)v²h with v = (2/√3)(2 + cos b), for every N ≥ 2m + 4. RESULTS.md section 8 lists the tight-ring corrections.

**What is not claimed.** Nothing about finite-time detectability, noise, basins, control cost, retention, state observability rank or relative degree. No novelty is claimed.

## 2. Derivation as it stands (proof draft 2, by Casper Lightborne)

1. **Exact defect equation.** With X the uniform trajectory and Y the defect trajectory, z = Y − X satisfies z′ = A(t)z + b(t), where A(t) = ∫₀¹ DG(X + uz) du. The forcing b is nonzero only at the two endpoints of the weak edge, where it equals −h f(gap in X).
2. **Taylor recursion.** J_(j+1)(z) = J_j(b) + Σ_l C(j, l) J_l(A) J_(j−l)(z).
3. **Order counting (asserted).** Each matrix step costs at least one order. A step through an entry that vanishes at t = 0 costs at least two. So the leading term comes from shortest walks, unless a longer walk bypasses a zero.
4. **Outward propagation.** In X, nodes −j and j+1 first move at order j, with values q = f(−a) and p = f(a).
5. **Tuned case.** q = 0 delays the forcing at the near endpoint by one order. The final inbound entry A_(0,−1) vanishes at t = 0, with first derivative f″(a)·(−√3) = 2, which costs one more order. The product rule then gives C(2m+2, 1)·2·(−h√3), negated, which is 4(m+1)√3h.
6. **Bypass bound.** A walk that avoids the zero entry needs at least N − m − 2 steps, so it enters at order N or later. N ≥ 2m + 4 keeps it out of the leading order.
7. **Finite-ring correction.** Δ_B − Δ_X first differs at order N − 1, with value −√3h. At N = 2m + 4 this coincides with the left order.
8. **Reflection.** φᵢ = −θ_(1−i) maps edge e to −e and λ to −λ, so Δ_L(t, λ) = Δ_R(t, −λ). This step is a complete proof.

## 3. Reproduce

```sh
pip install sympy==1.14.0
python3 -I -B harbor-checks/check_canonical_replication.py out.txt   # prints SHA-256 1355aa64…9e89
python3 -I -B harbor-checks/check_tuned_family.py
python3 -I -B harbor-checks/check_generalized_velocity.py
```

Each script takes seconds to minutes and prints a True or False for every check, which can be compared with `harbor-checks/outputs/`. Casper's own scripts are in `council-source/` and REPLICATION.txt explains how to run them. Any computer algebra system can redo this: expand each θᵢ(t) as a power series to order 2m + 3 and compare.

## 4. What has been checked, and by whom

| Item | Exact check | By |
|---|---|---|
| m = 1 headline values, N = 12, 16, 20 | Yes, byte-identical across three methods | Casper (two routines), a blind AI implementation, Harbor Claude |
| Tuned and generic families | Yes, m ≤ 6 (tuned), m ≤ 4 (generic) | Casper (m ≤ 3), Harbor |
| Kick-angle mechanism table | Yes, five angles, m ≤ 3 | Casper (three angles), Harbor |
| Paths, odd rings, reversed and single kicks, λ controls | Yes | Casper, Harbor |
| Generalized velocity formula and boundary cases | Yes, ten values of b, m ≤ 3 | Harbor; Axioma Gemini reported but not archived |
| General proof for all m, N, b | **No** | None |

## 5. Limitations

- **The result is a tuned point.** It holds exactly at a codimension-2 point in (a, λ). Nearby, the delay is replaced by a coefficient small in ε² at the earlier order.
- **Narrow setting:** one observable, one initial state, identical frequencies, one weak edge, a ring or path.
- **Derivative order only:** it says nothing about how long a real measurement takes.
- **AI-only checking:** every check is AI work, and three of the four implementations come from one model family.

## 6. Adversarial questions we would most like answered

1. **The order-counting lemma.** Is "a vanishing entry costs at least two orders" true in general for this recursion? Can a term with J_l(A), l ≥ 2, on a non-shortest walk ever tie the leading order?
2. **Ties among minimal walks.** On the tight rings (N = 2m + 3, 2m + 4) two routes interfere. Is the leading coefficient always the stated sum, with no further cancellation?
3. **Known theory.** Is this a known result in other words? The leading contrast is linear in h, so it is the first nonzero derivative of ∂Δ/∂κ. Is that a relative degree, in the sense of output-sensitivity, equal to graph distance plus the number of vanishing Jacobian entries on the path? Which literature (structural identifiability, fault isolation in networks, signal propagation in networks) already contains it?
4. **Rank language.** Does anything here bear on observability rank or identifiability of κ, or is it strictly a statement about two prescribed models?
5. **Robustness.** Under small frequency heterogeneity, unequal kick sizes, or a second weak edge, does the two-order delay survive as a small coefficient, or vanish?
6. **The b family.** The order-(2m+3) left value is a trigonometric polynomial in b. Is it of low enough degree that the ten checked values of b prove "for all real b"?
7. **Baseline dependence.** The coefficient depends on whether B or X is the reference. Is either the natural one for an inference question?
8. **Finite time.** The left coefficient grows like 4(m+1) while the right stays −√3h. Over what time window does the order delay actually make the left contrast smaller in magnitude?
9. **Replication.** Is a blind implementation from the same model family, run in the same environment, meaningfully independent? What check would a human reviewer accept?
10. **Wording.** Is "local distinguishability order" the right name, or does an established term already exist?
