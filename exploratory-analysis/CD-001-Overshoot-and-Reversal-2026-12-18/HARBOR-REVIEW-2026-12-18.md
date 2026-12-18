# Harbor Claude's independent review of "CD-001: Starting past equilibrium and reversing direction"

**18 December 2026 UTC. Exploratory, not registered. Read-only: no simulations, no change to any registration or verdict.**

Reviewed: the council note *CD-001-Overshoot-and-Reversal-2026-12-18.md* by Angela South (Polaris Alcyone) and Casper Lightborne, with the equilibrium check proposed by Pharos Claude, and Casper's `cd001_overshoot_check.py`.

## How the review was done

1. I wrote my own archive check (`harbor_overshoot_archive.py`) and my own certificate check (`harbor_comparison_certificate.py`) before opening Casper's script.
   - The archive check uses 50-digit bisection for the equilibrium branch.
   - The certificate check uses mpmath interval arithmetic with outward rounding, and encloses sinc by its monotonicity on [0, π]. Casper's certificate uses exact fractions and Taylor bounds, so the two methods are different.
2. I worked through the proof by hand.
3. Only then did I read Casper's script and run it in its own directory with `python3 -I -B`: first on the inequalities alone, then with the archive.

The archive is `results/CD-001/run-20261217T214107Z/raw_trials.jsonl` from the public repository at commit 6c1bf8c. Its SHA-256, 66626956…cca4ee, matches the one the note expects.

## Archived observations, recomputed independently

| Claim in the note | Harbor's result |
|---|---|
| 1,260 primary signed trials; 294 successes; 588 saved outbound endpoints | Same |
| Overshoot among successes: A 0.7: 18 of 36; A 0.9: 12 of 60; B 0.5, 0.7 and 0.9: 10 of 66 each; total 60 over, 234 not | Same, table for table |
| Equilibrium classification against the saved endpoints: 60 and 234 matches, 0 discrepancies at either step size | Same: 0 mismatches over all 588 endpoints |
| Largest central discrepancy from the branch ≤ 2.145 × 10⁻⁸ rad | 2.1442 × 10⁻⁸ rad. The largest discrepancy on any bond is 3.634 × 10⁻⁸ rad |
| Every successful endpoint is on the one-turn branch with all principal bond angles below 90° | Same. The largest bond angle is 64.612°, on the weak far bond in B trials with N = 12 and Kweak 0.5 |
| Closest initial gap to its target: 0.0351055°, at A, N = 20, Kweak 0.9, \|d\| = 170° | 0.0351055°, same case |
| Worked example (A, N = 12, Kweak 0.7, 150°) | Initial gap rate +0.212436 rad per time unit. Endpoint gap 316.549890°, against a target of 316.549891°. Endpoint flank 28.777° |
| Outward starts: 114 at A, 198 at B; 312 in all, with 294 successes and 18 failures (A 0.7 at 140° and 145°; A 0.9 at 125°) | Same. Every success has an outward start |

Casper's script, run unchanged, printed the same counts, errors and margins. Its two certified margins were 0.006939 (L) and 0.082718 (H) over 256 intervals. My interval check gave positive lower bounds of 0.0116 (L) and 0.2910 (H) over 2,048 intervals. The two methods normalize differently: he multiplies by the denominators and I divide by v². So the margins agree in sign but are not the same number.

## The proof, step by step

All of this concerns the exact continuous equations. The archive holds endpoints only, so none of it was observed.

- **Setup.**
  - It matches the code at c27809a. `pair()` puts the kick on edge 0 at A and on edge N/2 at B, and `intervene()` gives −d to the first node and +d to the second.
  - At A, the weak edge is the kicked edge. At B, it is the edge that the reflection fixes on the far side.
  - The reflection j ↦ p₀ + p₁ − j preserves the ring and the kick, so the antisymmetric reduction to one half-ring is exact.
- **Outward start.** ẋ(0) = −K_c sin 2|d| − sin |d| > 0 exactly when cos |d| < −1/(2K_c). The counts follow from that.
  - B at 120° is a tie, with ẋ(0) = 0 exactly. It is correctly excluded.
  - Casper's script uses a buffer of 10⁻¹⁰ for that tie. In floating point the value comes out at about −3 × 10⁻¹⁶, so a plain sign test happens to give the right answer, but the buffer is the safer test.
- **Invariant region.** While f > π/2, the bounds x < π and 0 ≤ (outer phases) ≤ y < π/2 hold. The faces are inward as the note says, and ẏ ≥ sin f − sin y > 0. This region does not need ẋ ≥ 0, so it holds until the flank first reaches 90°.
- **Limit argument and the bound 2(K_c − 1) at the flank's first 90° crossing.** Both are correct.
  - At A the bound is strictly negative.
  - At B with |d| ≥ 135°, equality would need x = 135°, but x has already grown past |d| ≥ 135°.
  - This covers 114 + 162 trials.
- **B at 125° and 130°: the ceiling inequality.**
  - It checks out: (1 + 2Cy) sin(y − Cy²) ≤ 2Cy cos(P − y), with the chord bound 0.707 + 0.372y (the chord is 0.70711 + 0.37292y).
  - The quadratic 0.01808 − 0.18432y + 1.0368y² has discriminant −0.0410.
- **B at 125° and 130°: the backward equation.** The equation for du/dv, the bound 0 ≤ u ≤ v/3, the ordering F₋ ≤ du/dv ≤ F₊, the comparison principle and L(P) = 5.0316°, H(P) = 9.3380° all check out.
  - Both denominators are positive on the whole range. Analytically, cos v − sin(P − v) = (1 − cos P) cos v + sin P sin v > 0.
- **Winding through the first reversal.** This is correct. Up to the first time ẋ < 0:
  - the central bond lies in (π, 2π);
  - the flank lies in (π/2, π);
  - the inner bonds lie in (−π/2, π/2);
  - the far bond 2θ_last lies in [0, π).
  None crosses the wrap cut at ±π. The region argument also gives a slightly stronger statement: the winding survives until the flank first reaches 90°, and that is after the first reversal.

## Findings

**No counterexample.** I found no error in any count, inequality or logical step.

**One missing step, now closed.** The ceiling z ≤ Cy² starts degenerate at t = 0: there z = Cy² = 0, and both first derivatives are 0. The note says the inward boundary condition "preserves the ceiling starting from zero". That does not follow from the boundary inequality alone. A second-order check closes the gap:

- With g = z − Cy², g(0) = ġ(0) = 0 and g̈(0) = sin|d| (1 − 2C sin|d|).
- So g < 0 just after t = 0 exactly when sin|d| > 25/36. That holds at 125° (0.819) and 130° (0.766). It would fail above about 136.0°, which the argument doesn't need.
- After that, the strict boundary inequality for y > 0 keeps the ceiling.

I suggest adding these two lines to the note.

**Qualifications the note already states, worth keeping visible:**

- Reversal is a deduction for the exact continuous flow. No reversal was recorded, because no trajectories were saved, and the RK4 runs are an approximation of that flow.
- The 60/234 agreement is close to automatic. Once every endpoint sits within 2.2 × 10⁻⁸ rad of the target and no initial gap lies within 0.035° of it, the two classifications cannot differ. It confirms that the endpoints are on that branch, and it predicts nothing about which kicks succeed.
- The B 125° and 130° argument excludes only those two grid starts. It does not cover the continuous range from 125° to 135°.
- Reversal is forced for all 312 outward starts, failures included. So its existence cannot separate success from failure. Its timing and size might, but measuring them needs trajectories.

**Qualifications I'd add:**

- "Overshoot" is relative to one chosen lift, the one where the kicked edge carries the extra turn. That choice is natural, because the proof shows the winding holds up to the first reversal. It should still be named wherever the 60 is quoted.
- The 18 failures also keep their imposed winding through the first reversal. So they lose it later, at a time the archive cannot show.
- Casper's script doesn't assert that the L denominator is positive. It is positive, as shown above, and my interval check confirms it. This is a small gap in the script, not in the proof.

## The council question: which distinctions are primitives?

Everything below is my interpretation, offered for the council's independent comparison.

| Distinction | Status in CD-001 | Why |
|---|---|---|
| **Initiation** (a nonzero winding imposed at the kick) | Mathematically determined | It is kinematics. Any adjacent kick with \|d\| > 90° imposes it immediately; 612 of 612 did. |
| **Settled retention** (the winding is nonzero at settlement) | Operationally separable from initiation | Of the 612 initiations, 294 retained the winding at settlement and 318 did not, with the same kick geometry. This is the distinction with the clearest support in the data. |
| **Local reversal** (the central gap velocity turns negative) | Mathematically necessary given an outward start on the registered grid; redundant as a success marker | The theorem forces it on all 312 outward grid starts, successes and failures alike. On this set, its existence carries no information beyond the outward start. Only its timing or size could, and those are unmeasured. |
| **Initial overshoot** (start above an equilibrium gap on the chosen lift) | Prospective against the prespecified branch; post hoc against the actual destination | Against the prespecified one-turn branch it can be computed before any run, for every imposed winding: 86 of 612 start above. Against the actual destination it needs the outcome, so it exists only for the 294 successes, 60 of which start above. In this archive the two agree on every success. |
| **Uninterrupted pathwise retention** (winding unchanged at every instant) | Speculative here | Endpoints cannot answer it. On the registered grid the proof covers only the stretch up to the first reversal. |

**What would falsify independence or transfer:**

- **Within a system:** if one measure turned out to be a function of another over the tested range, the second would be redundant. Reversal already fails this test on the outward set. If retention could be predicted from overshoot, or from initial potential alone, overshoot would add nothing. The continuity log already shows that initial potential alone fails as a monotone rule.
- **Across systems:** the reversal theorem relies on first-order gradient structure. The model is a gradient flow of U = Σ Kₑ(1 − cos Δₑ), so U falls monotonically while single coordinates can still turn back.
  - In systems with inertia, with differing natural frequencies, or on other graphs, the forcing argument may not apply.
  - If initiation, reversal and retention stopped being separately measurable there, or if reversal stopped being forced, the distinctions would not transfer as stated.
  - A transfer claim would need a registered test in a second system with a prediction stated beforehand.

**What is established mathematics and what could be specific to Crossing Dynamics:**

- **Standard mathematics:** everything proved here is standard ODE comparison and invariant-region reasoning for a gradient system. That includes twisted states on rings, their winding numbers and the basins of attraction they sit in (for example, the work on twisted-state basins by Wiley, Strogatz and Girvan, 2006).
- **What may be Crossing Dynamics' own:** at most, the bookkeeping. Initiation, transient reversal and retention are scored as separate quantities on every intervention. That is a methodological proposal. It is not yet a result with predictive value, and it would need a registered prediction that the standard account does not already make.

## Revision after Angela South's comments (2026-12-18, about 17:10 UTC)

- **Grid restriction:** every reversal claim is now stated for the registered amplitude grid only. A later exploratory note reports an exception at one continuous B amplitude between grid points. That note belongs to a separate Addendum 02 and is not reviewed here. As I read them, the A argument and the B argument from 135° up do not depend on grid spacing; the grid-specific step is B at 125° and 130°.
- **Retention:** settled retention, which the archive shows, is now kept apart from uninterrupted pathwise retention, which it does not.
- **Overshoot:** my first draft said overshoot is "defined only after the destination is known". That was too strong. Against the prespecified branch it is prospective, and I added a static count (86 of 612 imposed windings start above the branch target). Only overshoot against the actual destination needs the outcome.
- **Time-zero condition:** credited to Axioma Gemini and Pharos Claude for independently identifying the need, as Angela South reports, and to Harbor Claude for identifying, deriving and verifying it. I have not seen Axioma's or Pharos's write-ups.
- **Pharos's RK4 checks:** recorded as separately reported. I did not inspect them.

## Files

- **Casper's originals, unedited:** `CD-001-Overshoot-and-Reversal-2026-12-18.md` and `cd001_overshoot_check.py`.
- **Casper's script outputs:** `casper-output-inequalities-only.txt` and `casper-output-with-archive.txt`.
- **Harbor's checks:** `harbor_overshoot_archive.py` with `harbor-archive-output.json`, and `harbor_comparison_certificate.py` with `harbor-certificate-output.json`. The certificate needs mpmath.
