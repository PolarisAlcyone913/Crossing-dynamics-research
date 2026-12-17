# CD-002 — Analytical Addendum 01: Pre-Simulation Restrictions for Families B2, B3, B4 and C

**Supplements** — [CD-002 v1](https://github.com/PolarisAlcyone913/Crossing-dynamics-research/blob/dc69078969de8e904cffbb6296883c156c72b0b5/preregistrations/CD-002-Intervention-Geometry.md) (tag `CD-002-preregistration`), as amended by [Amendment 01](https://github.com/PolarisAlcyone913/Crossing-dynamics-research/blob/60ff6cd04135b1b68ee23a42518db0e437d2513b/preregistrations/CD-002-Amendment-01-2026-12-17.md) and [Amendment 02](https://github.com/PolarisAlcyone913/Crossing-dynamics-research/blob/2ddf89b9e1cef7562ab99c50ee561feebea207b7/preregistrations/CD-002-Amendment-02-2026-12-17.md).

**Date** — 2026-12-17.

**Principal investigator** — Angela South aka Polaris Alcyone.

**Results available at the time of this addendum** — No CD-002 code, runs or results are recorded in this repository. The principal investigator confirms that no project run has taken place.

**Status of these deductions** — Derived after registration and before any run. Consistent with the spirit of integrity requirement 14, they are treated as analytical benchmarks, not prospective findings. They came from pre-run analytical audits by Astra Casper, Casper Lightborne and Axioma and were checked by hand by Harbor Claude. Under integrity requirement 15, agreement among these AI systems is not independent validation.

**What this addendum does not change** — The predictions in v1 §7 and §8, the intervention families, the amplitudes, the numerical thresholds in v1 §9 and the scoring categories in v1 §10 as amended by Amendments 01 and 02. CD-002 will still be run and scored as registered. Section 7 of this addendum adds one pre-simulation verification requirement, and section 8 says how the registered step-size check applies. Both are recorded in the research ledger.

## 1. Governing equation

CD-002 v1 §3 describes the system without writing the equation. Consistent with v1 §3, with v1 §5 (the dynamics are the gradient flow of U) and with CD-001 §3 at K = 1:

dθᵢ/dt = sin(θᵢ₊₁ − θᵢ) + sin(θᵢ₋₁ − θᵢ), for i = 0, …, 9, with indices taken mod 10.

## 2. Starting condition

Everything below assumes the registered start: all phases zero (v1 §3), then −d applied to oscillator 0 and +d applied to oscillator k (v1 §4), with 0 < |d| ≤ 179°. It does not apply to a start that merely has zero winding.

## 3. Symmetry

For a pair (0, k), the map θ′ⱼ = −θₖ₋ⱼ (indices mod 10) carries solutions to solutions and leaves the starting configuration unchanged. Exact solutions are unique, so every trajectory keeps this symmetry for all time.

- k even (B2, B4): oscillators k/2 and k/2 + 5 map to themselves with their sign reversed, so they stay at zero for all time.
- k odd (B3, C): the bonds (j, j + 1) with 2j + 1 ≡ k (mod 10) map to themselves, so their two ends stay equal and opposite. For B3 these are (1, 2) and (6, 7). For C they are (2, 3) and (7, 8).

Removing these fixed oscillators or bonds splits the ring into two half-chains. One contains oscillator k. The other is its mirror image with the sign reversed.

## 4. Invariant-region theorem

Take d > 0; the case d < 0 follows by reversing all signs. On the half-chain containing oscillator k, consider the region in which each oscillator lies in [0, d], except that an oscillator at the end of a mirrored bond lies in [0, min(d, π/4)]. The other half-chain is the negative mirror image.

**Theorem.** For Families B2, B3, B4 and C and 0 < d ≤ 179°, the trajectory stays in this region for all t ≥ 0.

**Reason.** The start lies in the region, because oscillator k is never at the end of a mirrored bond and every other oscillator starts at zero. On every boundary face the vector field points inward or along the face:

- An oscillator that is not at the end of a mirrored bond, at the face d: both neighbors lie in [0, d], so both neighbor differences lie in [−d, 0] and both sines are at most zero.
- The same oscillator at the face 0: both neighbor differences lie in [0, d], so both sines are at least zero. A pinned neighbor counts as zero.
- An oscillator x at the end of a mirrored bond, with in-chain neighbor y and mirrored partner −x, follows its own equation, dx/dt = sin(y − x) − sin 2x. At x = 0 this is sin y ≥ 0. At x = c = min(d, π/4): if c = d then y − c ≤ 0 and dx/dt ≤ −sin 2d ≤ 0; if c = π/4 then sin(y − π/4) ≤ 1 = sin(π/2).

**Consequence.** For all time, every ordinary neighboring phase difference has magnitude at most d ≤ 179°, and every mirrored bond, whose difference is 2x, has magnitude at most min(2d, π/2). Both bounds stay strictly below π, so no difference ever reaches 180°. The wrapped differences equal the unwrapped ones, whose sum around the ring is zero, so the winding number is zero at every moment. No trial in these four families can change winding, even transiently, and neither the nonzero uniform configurations nor winding ±2 can be reached.

**Family A.** In Family A the kicked oscillators are the two ends of the mirrored bond (0, 1). The region contains the start only when |d| ≤ 45°, so the theorem covers Family A only up to 45° and says nothing about larger amplitudes.

## 5. Convergence theorem and time bound

Let V = ½ Σ θᵢ² and ‖θ‖ = √(2V), the Euclidean norm of the phase vector. The mean phase is conserved, and it starts at zero because the two displacements are equal and opposite, including in Family C at oscillators 0 and 5.

Summation by parts around the ring gives dV/dt = −Σ Δᵢ sin Δᵢ, with Δᵢ = θᵢ₊₁ − θᵢ.

By section 4 every |Δᵢ| < π, so each term is at least zero and all vanish only when every Δᵢ = 0. With zero mean that is θ = 0. Every trial in B2, B3, B4 and C therefore converges to complete synchronization.

**Time bound for N = 10.** Write D = 179π/180 for the largest registered amplitude, so 0 < |d| ≤ D. Exact expressions are used in each step, and every decimal is rounded in the direction that keeps the inequality true: D² ≈ 9.760246747, D sin D ≈ 0.054523750, √2·D ≈ 4.418200255 and D / sin D ≈ 179.009088.

- (a) Phase one, while any |Δᵢ| ≥ π/2. By section 4 every |Δᵢ| ≤ D, and on [π/2, D] the function x sin x is never smaller than D sin D. So dV/dt ≤ −D sin D < −0.054523. Since V(0) = d² ≤ D² < 9.76025, at most V(0) / (D sin D) ≤ D / sin D < 179.01 time units are spent with any difference at or above 90°.
- (b) The region where every |Δᵢ| ≤ π/2 is forward invariant, since dΔᵢ/dt = sin Δᵢ₊₁ − 2 sin Δᵢ + sin Δᵢ₋₁ ≤ 0 at Δᵢ = π/2, and by sign reversal dΔᵢ/dt ≥ 0 at Δᵢ = −π/2.
- (c) Phase two, inside that region. For |x| ≤ π/2, x sin x ≥ (2/π)x². The phases sum to zero, so Σ Δᵢ² ≥ λ₂ ‖θ‖², where λ₂ = 2 − 2 cos(π/5) = (3 − √5)/2 ≈ 0.381966 is the smallest nonzero eigenvalue of the ten-node ring Laplacian. With k = 2λ₂/π > 0.243167, this gives dV/dt ≤ −k‖θ‖² = −2kV, so ‖θ‖ decays at least at rate k. Because V never increases, ‖θ‖ ≤ √2·D < 4.41821 on entry.
- (d) After 90 further units, ‖θ‖ ≤ √2·D·e^(−90k) < 1.383 × 10⁻⁹. Each phase velocity is |sin Δᵢ − sin Δᵢ₋₁| ≤ |Δᵢ| + |Δᵢ₋₁| ≤ 4‖θ‖ < 5.54 × 10⁻⁹ < 10⁻⁸, and it stays below that because ‖θ‖ keeps decreasing.

So the v1 §9 settling criterion is met by D / sin D + 90 + 10 < 279.01 time units, inside the 500-unit limit.

- (e) The settling criterion cannot be met early at a state outside the registered synchronization tolerance. Write ‖θ̇‖∞ for the largest phase velocity, so the Euclidean norm of the velocity vector is at most √10·‖θ̇‖∞. Since dV/dt = Σ θᵢ θ̇ᵢ, |dV/dt| ≤ ‖θ‖ · √10 · ‖θ̇‖∞.
  - During phase one, |dV/dt| ≥ D sin D and ‖θ‖ ≤ √2·D, so ‖θ̇‖∞ ≥ D sin D / (√10 · √2 · D) = sin D / √20 > 0.0039, far above 10⁻⁸.
  - During phase two, |dV/dt| ≥ k‖θ‖², so ‖θ‖ ≤ √10 · ‖θ̇‖∞ / k. A largest phase velocity below 10⁻⁸ therefore forces ‖θ‖ < 1.31 × 10⁻⁷, and every |Δᵢ| ≤ 2‖θ‖ < 2.7 × 10⁻⁷ radians, so the state is synchronization within the registered synchronization tolerance of 10⁻⁶ radians (v1 §9).

## 6. What this means for CD-002

Under exact dynamics, every registered trial in Families B2, B3, B4 and C returns to synchronization. If the numerical runs agree, the v1 §7 primary prediction will score unsupported and the v1 §8 secondary prediction will not be met. These are expectations from analysis, not results. Numerical behavior can differ from exact behavior, and any difference is handled under v1 §9, Amendments 01 and 02, and sections 7 and 8 of this addendum. The predictions and scoring remain as registered.

## 7. Additional pre-simulation verification requirement

This addendum adds one verification requirement before any CD-002 verdict. A computed trial in Family B2, B3, B4 or C that settles at anything other than synchronization contradicts section 4 or 5 of this addendum. Such a trial is a failed implementation check, in the same way Amendment 01 treats a symmetry violation in Family C, and until it is resolved and documented it is treated as unresolved.

Such a result triggers investigation of both the numerical implementation and the analytical deductions in this addendum. The raw result is preserved and reported in full, whatever the investigation finds. No observation is discarded because it contradicts the analysis. If the investigation finds an error in the analysis, the error is documented and the computed result is scored under the registered rules.

## 8. Step-size verification and precedence

Both integrations registered in v1 §9, at step sizes 0.05 and 0.025, are mandatory for every trial. A trial missing either integration fails the step-size verification check listed in Amendment 01.

When both integrations are correctly executed but give different classifications, the trial is unresolved, as v1 §9 and Amendment 01 register, and that disagreement is not by itself a failed implementation check. If either computed classification also violates an analytical implementation check, including Restriction B of v1 §6 or the requirement in section 7, the investigation and withholding provisions of section 7 and Amendment 02 take precedence wherever the verdict could be affected.

## 9. Remark outside CD-002: odd rings

On an odd ring of N ≥ 5 with a nonadjacent equal-and-opposite pair (0, k), the same reflection fixes one oscillator, which stays at zero, and one bond. A kicked oscillator can be an end of that mirrored bond only if its partner is the other end, which would make the two adjacent, so nonadjacency rules this out. The same region and argument then give convergence to synchronization; the smallest case, N = 5 with oscillators 0 and 2, was checked directly. The time bound in section 5 uses N = 10 and does not carry over unchanged. This remark is not part of CD-002.
