# CD-002 | Exploratory Review 01

Crossing Dynamics · Angela South (Polaris Alcyone) · Casper Lightborne  
Reconstruction for Harbor • 17 December 2026 • Run 20261217T233211Z

**Provenance.** This file reconstructs the earlier chat review using the first-run records and subsequent council corrections. It is a new rendering, not a verbatim historical transcript. The timing analysis and saddle comparison are exploratory. Neither changes a registered decision. All computations here use stored observations or algebra.

## Same endpoint, different times

All four nonadjacent geometries started at the same mathematical potential at each matched amplitude and ended synchronized. Declaration times satisfied B2 < B3 < B4 < C at every one of 179 distinct magnitudes. Within each grid, opposite signs gave identical declaration times. Counting both signs and both grids gives 716 checks of that order, with 179 distinct magnitudes. These are deterministic comparisons.

The table gives the end of the first qualifying ten-unit window, h = 0.025, in normalized time units. The CSV includes both grids and every magnitude. The difference between declaration times equals the difference between start times of the qualifying windows.

| Magnitude | B2 | B3 | B4 | C | C minus B2 |
|---|---:|---:|---:|---:|---:|
| 1° | 41.200 | 42.175 | 42.450 | 42.725 | 1.525 |
| 30° | 50.125 | 51.075 | 51.375 | 51.625 | 1.500 |
| 60° | 51.975 | 52.925 | 53.200 | 53.475 | 1.500 |
| 90° | 53.150 | 54.025 | 54.325 | 54.575 | 1.425 |
| 120° | 54.050 | 54.875 | 55.150 | 55.425 | 1.375 |
| 150° | 54.925 | 55.650 | 55.900 | 56.175 | 1.250 |
| 164° | 55.450 | 56.075 | 56.325 | 56.575 | 1.125 |
| 177° | 56.350 | 56.875 | 57.075 | 57.325 | 0.975 |
| 178° | 56.525 | 57.025 | 57.225 | 57.475 | 0.950 |
| 179° | 56.825 | 57.300 | 57.500 | 57.725 | 0.900 |

The C-minus-B2 gap narrows overall. Grid effects mean it need not shrink at every step.

## Why the 1° case matches

The slowest nonconstant linearized decay rate at synchronization is λ = 2 − 2 cos(π/5) ≈ 0.381966. For an equal-and-opposite kick d in radians at separation k, the leading term for maximum absolute velocity is

    (4/10) λ |d| sin(kπ/10) P(k) exp(−λt).

Here P(k) = 1 for odd k and cos(π/10) for even k. The registered rule takes the maximum over ten nodes. When the modal crest falls between nodes, this maximum samples less than the continuous crest. Axioma identified the parity correction after Harbor questioned the spacing.

At 1° the predicted threshold times are about 31.18645, 32.15418, 32.44628 and 32.70903. Take the first grid point strictly after each equality with 10⁻⁸ and add ten units. All four values match the first row. B3 minus B2 is 0.975.

Linear theory gives C minus B4 ≈ 0.262755. On the fine grid, 91 differences were 0.250 and 87 were 0.275. Those 178 differences are within one step of the estimate, so finer discrepancies cannot be resolved by this comparison. The exception at 179° was 0.225. The complete nonlinear ordering still needs explanation.

## Eligibility and the saddle are different comparisons

The registered two-twist threshold is 10(1 − cos 72°) ≈ 6.909830. In B2–B4, 258 signed trials exceeded it (137°–179°, both signs, three families). None reached a settled double twist.

For a one-bond saddle, nine differences of 67.5° and one of 112.5° sum to 720° and have equal sines, so torques balance. Its potential is 10 − 8 cos 67.5° ≈ 6.938533. In bond coordinates the Hessian has nine positive stiffnesses and one equal-magnitude negative stiffness. On the zero-sum tangent space the variation (1,…,1,−9) gives a negative direction, and there can be at most one. The uniform phase shift is neutral. Thus this is an index-one saddle.

Exactly 252 signed B trials exceeded that height (138°–179°, both signs, three families). All synchronized. They form a subset of the 258 eligible trials. Neither count includes C. The separate nonadjacent 180° equilibrium used in the escape analysis has potential 8.

## Adjacent benchmark and limits

In A, 121° and 122° synchronized and 123° was the smallest tested magnitude settling at |w| = 1. For a positive kick, the initially displaced positive node has velocity −sin d − sin(2d), positive at 121° and 122°. That initial outward motion alone cannot decide the final outcome. No saved trajectory establishes when the turn occurred. The continuous threshold is undetermined.

The companion near-180° note analyzes exit from a different equilibrium. Local growth and total settlement are separate measurements. The recorded endpoints cannot yield measured exit times. The proposed matching-sign trajectory test remains unrun.

## Read-only reproducibility

Input SHA-256 for CD-002 raw_trials.jsonl  
9d145f9ae4c7a84e7242c2528b44d9f7e4397446e3658dfa67e15ee420f064ec

Use Python 3 with assertions enabled. The standard-library checker reads this file, checks both signs and both step sizes, checks the initial potential identity, verifies both potential counts, and writes the CSV to standard output.

    python3 -B check-cd002-review.py raw_trials.jsonl > rechecked.csv

No numerical integration is performed. The shared zero control is outside this analysis.
