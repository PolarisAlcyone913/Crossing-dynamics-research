# Specification and definitions

Restated by Harbor Claude from Casper Lightborne's [proof draft 2](council-source/Angelas-Fifth-Proof-v2.txt), sections 1 and 2. Where the two differ, the proof draft is the source.

## Model

- Nodes i = 0, …, N − 1, indices modulo N. Edge e joins e and e + 1, with the same weight in both directions.
- Rates: θ̇ᵢ = Σⱼ Kᵢⱼ f(θⱼ − θᵢ), summed over j = i − 1 and i + 1, with no degree normalisation and no time rescaling.
- Coupling: f(x) = sin x + λ(1 − cos x). Equivalently f(x) = [sin(x − α) + sin α]/cos α with λ = tan α, |α| < π/2. This is equation (5) of M. C. Cross, Phys. Rev. E 85, 046214 (2012), arXiv:1109.3684, with γ renamed λ.
- Weights: every edge has weight 1 except one edge of weight κ, 0 < κ < 1. Write h = 1 − κ and r = √3.
- Uniform reference X: every edge has weight 1.
- Path variant (controls only): remove edge ⌊N/2⌋ in both compared networks.

## Initial state and observable

- θ₀(0) = −a, θ₁(0) = +a, every other phase 0. Unless stated, a = 2π/3 (120°).
- Observable: the unwrapped gap Δ(t) = θ₁(t) − θ₀(t), initially 2a.
- Variant controls change θ₁(0) to b (single kick when b = 0) or reverse the pair. The generalized velocity formula keeps θ₀(0) = −120° and lets θ₁(0) = b be any real angle.

## Placements

For m ≥ 1 and even N ≥ 2m + 4:

| Label | Weak edge e | Its endpoints | Meaning |
|---|---|---|---|
| L | −(m + 1) | −m − 1, −m | m strong edges between the weak edge and node 0 |
| R | m + 1 | m + 1, m + 2 | m strong edges between node 1 and the weak edge |
| B | N/2 | N/2, N/2 + 1 | opposite the kicked pair |

The headline case is m = 1: L is edge −2 (nodes −2, −1), R is edge 2 (nodes 2, 3).

Contrasts: D_L = Δ_L − Δ_B, D_R = Δ_R − Δ_B, and the direct contrast Δ_L − Δ_R = D_L − D_R. The probe controls compare instead against the uniform reference X.

## Derivative order

J_j(y) is the j-th ordinary time derivative of y at t = 0. The **local distinguishability order** of a contrast (the council's preferred term; earlier drafts said "observability order") is the smallest j with J_j ≠ 0. If J_j = c is the first nonzero value, then y(t) = c t^j / j! + O(t^(j+1)). The systems are analytic, so a later order never means an interval of exact equality.

## Notation used across the files

| Symbol | Meaning | Note |
|---|---|---|
| κ, k | weak-edge weight | Casper's scripts write k; the text writes κ |
| h | 1 − κ | |
| r | √3 | |
| λ, lag | coupling asymmetry parameter | λ = 1/√3 is the tuned value |
| a | kick half-angle | 2π/3 unless stated |
| m | strong edges between the kicked pair and the weak edge | |
| d | 2m + 1 | |
| U, W | f(−a), f′(a) | the two cancellation factors |
| b | θ₁(0) in the generalized formula | b = +120° is the paired kick, b = 0 the single kick |
| v | θ̇₀(0) = f(120°) + f(b + 120°) | equals (2/√3)(2 + cos b) at λ = 1/√3 |
| U (baseline) | the uniform reference X | the probe files and the Master Log call it U; do not confuse it with the factor U = f(−a) |
