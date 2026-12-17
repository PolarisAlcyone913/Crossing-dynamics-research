# CD-000 — Exploratory Oscillator Ring Analysis

**Status** — Retrospective computational exploration.

This analysis was conducted before prospective registration.

The initial investigation examined ten identical oscillators arranged in a nearest-neighbor Kuramoto ring with uniform coupling.

Five initial configurations were examined, corresponding to winding numbers −2, −1, 0, +1 and +2.

Each configuration received 70 nonzero angular intervention settings and one zero-displacement control.

The intervention consisted of equal and opposite angular displacements applied exclusively to two adjacent oscillators.

355 total trials were evaluated.

## Original transition counts

Each row contains the number of nonzero intervention settings resulting in the five destination windings, ordered −2, −1, 0, +1, +2.

| Initial winding | → −2 | → −1 | → 0 | → +1 | → +2 |
|---|---|---|---|---|---|
| Initial −2 | 25 | 43 | 2 | 0 | 0 |
| Initial −1 | 0 | 39 | 31 | 0 | 0 |
| Initial 0 | 0 | 11 | 48 | 11 | 0 |
| Initial +1 | 0 | 0 | 31 | 39 | 0 |
| Initial +2 | 0 | 0 | 2 | 43 | 25 |

Returnability was inferred from the available transition map following full relaxation. Independent second-intervention trials were not conducted in this initial exploration.

## Global attraction basin estimates

A subsequent analysis sampled 200,000 independently randomized initial phase configurations.

The estimated attraction counts were:

| Winding | Count |
|---|---|
| −2 | 30 |
| −1 | 32,100 |
| 0 | 136,061 |
| +1 | 31,784 |
| +2 | 25 |

These results support the relevance of conventional attraction basin geometry.

The global abundance of a destination’s basin and its accessibility through a particular intervention family are distinct measurements.

## Exact intervention restriction

For unit coupling and identical natural frequencies in a rotating reference frame, define the mathematical potential:

U = Σ[1 − cos(θᵢ₊₁ − θᵢ)]

During unforced relaxation:

dU/dt = −Σ(dθᵢ/dt)² ≤ 0

Beginning from complete synchronization, equal and opposite interventions of magnitude d applied to adjacent oscillators produce:

U = 2(1 − cos d) + 1 − cos(2d)

Equivalently:

U = 4.5 − 2(cos d + 0.5)²

Therefore:

U ≤ 4.5

For either uniformly twisted configuration with winding magnitude two:

U = 10[1 − cos(2π/5)] ≈ 6.90983

Consequently, a single adjacent equal-and-opposite intervention followed by unforced relaxation cannot reach either two-twist configuration from complete synchronization.

This restriction applies to the specified intervention family.

## Research status

| Proposition | Status |
|---|---|
| Global synchronization magnitude alone predicts accessibility | Rejected as a sufficient description in this example. |
| Attraction basin geometry contributes to accessibility | Supported. |
| Available interventions constrain accessibility | Mathematically demonstrated within the specified model. |
| Reachability and returnability are interchangeable | Rejected within the sampled transition graph. |
| Elevated coherence increases navigational capacity | Untested. |
| Crossing Dynamics provides additional predictive value beyond conventional theory | Unresolved. |

This analysis constitutes an exploratory demonstration and methodological calibration.

## Original computational archives

> **PLACEHOLDER — awaiting original materials from the principal investigator.**
>
> The original source code, raw trial outputs, execution records, software versions and computational environment for CD-000 have not yet been deposited. They will be added to [`CD-000-archive/`](CD-000-archive/) exactly as provided.
>
> No raw data, code or execution record for CD-000 has been reconstructed or generated for this repository.
