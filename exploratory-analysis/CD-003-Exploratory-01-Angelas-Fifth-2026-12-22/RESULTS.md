# Exact derivative results

The first nonzero order of a contrast is its **local distinguishability order** (see [SPECIFICATION.md](SPECIFICATION.md)).

All values are ordinary derivatives at t = 0, with symbolic κ, h = 1 − κ, r = √3. "Casper" means Casper Lightborne's two routines (edge sine/cosine recurrence and direct node Taylor composition). "Blind" means the separate AI implementation `blind.py`. "Harbor" means Harbor Claude's own Picard-series method in [harbor-checks/](harbor-checks/), which shares no code with the council archive.

## 1. Headline case, m = 1, a = 120°, against B

| Quantity | Order 1–5 values (λ = 1/√3) | Computed by | Checked by |
|---|---|---|---|
| Δ_B | 0, 0, 3r, 7r, −8r | Casper, Blind | Harbor |
| L − B | 0, 0, 0, 0, 8rh | Casper, Blind | Harbor |
| R − B | 0, 0, −rh, … | Casper, Blind | Harbor |
| L − R | 0, 0, +rh, … | Casper, Blind | Harbor |

At symbolic λ, the third derivatives are L − B = −rh(rλ − 1)²/4, R − B = −rh(rλ + 1)²/4, L − R = 3λh.

All 24 canonical lines (N = 12, 16, 20; tuned and symbolic λ; B, L − B, R − B, L − R) were reproduced byte for byte by Harbor's independent method. The SHA-256 of the 24 lines is `1355aa64e3104c10a59b8e0efd6931320090a2d33a800882a23d7b85ba009e89`, the same value Casper and the blind agent reported ([output](harbor-checks/outputs/check_canonical_replication-output.txt)).

## 2. General distance m, a = 120°

| Contrast | Tuned λ = 1/√3 | Generic λ |
|---|---|---|
| L − B | order 2m+3, 4(m+1)rh for N ≥ 2m+6; (4m+5)rh at N = 2m+4 | order 2m+1, −rh(rλ − 1)²/4 |
| R − B | order 2m+1, −rh | order 2m+1, −rh(rλ + 1)²/4 |
| L − R | order 2m+1, +rh | order 2m+1, 3λh |

- **Source:** Casper's proof draft 2, sections 2 and 3.
- **Checked by Casper** (`verify.py`, recorded in `verified.txt`): 14 (m, N) pairs, m = 1 to 3.
- **Checked by Harbor:** tuned, m = 1 to 6 at N = 2m+4, 2m+6, 2m+8; generic λ, m = 1 to 4 at N = 2m+4, 2m+6. All hold.
- **Near the tuned value:** for λ = 1/√3 + ε the order-(2m+1) left value is −3rhε²/4, so the delay holds only exactly at the tuned value. This follows algebraically from the generic formula.
- **Negative tuning:** λ = −1/√3 exchanges the two sides, by the reflection in section 5.
- **N = 2m+2:** L, R and B are the same edge, so no order distinguishes them.

## 3. Finite-ring correction

Δ_B − Δ_X first differs from zero at order N − 1, with value −rh, for both tuned and symbolic λ.
- **Source:** proof draft 2, section 3.4.
- **Checked by Harbor:** N = 6, 8, 10, 12, tuned and symbolic λ.
- **Consequence:** at N = 2m+4, N − 1 = 2m+3 coincides with the left order, so subtracting B adds rh and the coefficient becomes 4m+5. At m = 1 that is 9rh on a 6-node ring against B, and 8rh against the uniform ring (Axioma Gemini's observation).

## 4. Varying the kick (post-unblinding controls)

With U = f(−a) and W = f′(a), m any, N ≥ 2m+6:

| Condition | λ | First L − B order | Value |
|---|---|---|---|
| Neither zero | generic | 2m+1 | −hUW |
| U = 0 only (no initial drive) | cot(a/2) | 2m+2 | 4h sin a (1 + cos a) W |
| W = 0 only (no first-order transmission) | −cot a | 2m+2 | −2(2m+1)hU |
| Both | a = 120°, λ = 1/√3 only | 2m+3 | 4(m+1)rh |

- **Source:** proof draft 2, section 4.
- **Checked by Casper** (`controls.py`): 24 cases, L − B only, N = 12, kicks 60°, 90°, 120°, m = 1 to 3.
- **Checked by Harbor:** kicks 30°, 60°, 90°, 120°, 150°, m = 1 to 3, N = 2m+6 and 2m+8. All hold.
- **By hand (Harbor):** the two zero curves meet only at a = 120°, λ = 1/√3 in 0 < a < π, and the Jacobian determinant of (U, W) with respect to (a, λ) there is 3√3/2.

## 5. Reflection

φᵢ(t) = −θ_(1−i)(t) maps edge e to edge −e, preserves the kick and the observable, and replaces λ by −λ. So Δ_L(t, λ) = Δ_R(t, −λ) for all t, Δ_B is even in λ, and at λ = 0 the L and R outputs coincide for all time.
- **Checked by Harbor:** by hand for all time, and on full jets for m = 1, 2.

## 6. Intervention and topology controls, against the uniform reference

Edges e = −2 (left) and e = 2 (right), λ = 1/√3 unless stated. Computed by Casper (`Angelas-Fifth-Probe-Checks.txt`). Every row was rechecked by Harbor ([output](harbor-checks/outputs/check_probe_controls-output.txt)).

| Case | Left | Right |
|---|---|---|
| Paired kick, rings and paths, N = 12, 13, 15, 16, 20 | order 5, +8rh | order 3, −rh |
| Reversed pair (+120°, −120°), N = 12 | order 3, +rh | order 5, −8rh |
| Single kick on node 0 (−120°, 0°), N = 12 | order 5, +32rh | order 5, −2rh |
| θ₁(0) = b with θ₀ = −120°, N = 12 | order 5, 8hv²/r with v = r + f(b + 120°), for b = 0, −120°, 60°, 180°, −90° | varies with b |
| λ = 0, paired, N = 12 | order 3, −rh/4 | order 3, −rh/4 |
| λ = 1/(2r), paired, N = 12 | order 3, −rh/16 | order 3, −9rh/16 |
| λ = 2/r, paired, N = 12 | order 3, −rh/4 | order 3, −9rh/4 |

Placement sweep through order 6, paired kick, N = 12 and 16 (Casper; checked by Harbor): e = −1 first order 1 (+rh); e = 0 order 1 (−rh); e = 1 order 2 (+κrh); e = 2 order 3 (−rh); e = 3 order 5 (−rh); e = −2 order 5 (+8rh). Every other placement shows no difference through order 6, which is only a finite cutoff. The e = 3 entry is the m = 2 right-hand case of section 2, not an exception to it.

**Caution on the single-kick row:** the two edges are equally far from the measured pair but not from the only kicked node, so this is a different intervention.

## 7. Quantities derived by hand

- **Common drift:** summing all rates gives 2λ Σ over edges of Kᵢⱼ[1 − cos(θⱼ − θᵢ)], which need not be zero (raised in the council record; checked by Harbor).
- **Leading ratio:** with the leading terms only, |D_L|/|D_R| ≈ (8/120)t⁵ ÷ (1/6)t³ = (2/5)t² near zero. Equating truncated terms at t = √(5/2) does not predict an actual crossover. A finite-time calculation would be needed (proposal CD-003A).

## 8. Generalized velocity formula and boundary conditions

Source: Master Log & Audit, Entry 002, consolidated council milestone (2026-12-22). The Master Log attributes the formula to Weifang Mohong and reports an independent verification by Axioma Gemini, which is not archived. No proof draft 3 exists yet. Harbor Claude checked every row below with its own code ([output](harbor-checks/outputs/check_generalized_velocity-output.txt)), at b = 0°, ±60°, ±90°, ±120°, 30°, 150° and 180°.

Setting: θ₀(0) = −120°, θ₁(0) = b, other phases 0, λ = 1/√3, left edge e = −(m+1). Write v = θ̇₀(0) = f(120°) + f(b + 120°) = (2/√3)(2 + cos b), which is always at least 2/√3 > 0.

| Case | Claimed first nonzero (order 2m+3) | Harbor checked |
|---|---|---|
| Uniform reference or open path, N ≥ 2m+4, even or odd | (4(m+1)/√3)v²h | m = 1, 2; N = 2m+4, 2m+5, 2m+6. All hold. |
| Opposite-edge baseline B, even N ≥ 2m+6 | the same | m = 1, 2; N = 2m+6. All hold. |
| B at N = 2m+4 | [(4(m+1)/√3)v² − f′(−b)f(b)]h | m = 1, 2. All hold. At b = 120° this gives (4m+5)√3h. |
| Tight odd ring N = 2m+3, uniform reference | (v + f(b))[(4(m+1)/√3)v + f′(−b)]h | m = 1, 2, 3. All hold. At N = 5, m = 1: 14√3h at b = 120° and 34√3h at b = 0°. |
| m = 0 (edge −1) | collapses to order 1 | Holds: order 1, +√3h, at N = 12. |

The closed form v = (2/√3)(2 + cos b) was checked symbolically in b. The order-(2m+3) values were checked at the listed b only, so "for all real b" is not yet proved.
