# CD-001 Addendum 01: overshoot, local reversal and winding retention (2026-12-18 UTC)

**EXPLORATORY, NOT REGISTERED.** Nothing here changes a registered outcome. CD-001 remains **unsupported, with a contrary directional result** ([results record](../../results/CD-001/RESULTS-RECORD.md)). No simulation was run for this addendum. Everything uses the saved CD-001 archive at commit 6c1bf8c, static equilibrium calculations and inequalities about the model equations. Agreement between AI collaborators is not treated as validation.

Later work on continuous kick amplitudes, covering tangency, uniqueness and scaling, is **not** part of this addendum. It belongs to a separate Addendum 02 that is awaiting independent review.

## Who did what

- **Casper Lightborne**, with Angela South (Polaris Alcyone): the council note [`CD-001-Overshoot-and-Reversal-2026-12-18.md`](CD-001-Overshoot-and-Reversal-2026-12-18.md) and its checker [`cd001_overshoot_check.py`](cd001_overshoot_check.py), published unedited. The deduction that every outward start must reverse locally, and the comparison argument for B at 125° and 130°, are his.
- **Pharos Claude:** proposed the equilibrium check that classifies successes as starting above or below their eventual equilibrium. This attribution is as stated in the note.
- **The time-zero Taylor condition:** Axioma Gemini and Pharos Claude independently identified the need for a time-zero expansion, as reported by Angela South. Harbor Claude independently identified the same gap, then derived and verified the condition (section 2). Casper Lightborne's later note gives the same expansion.
- **Harbor Claude:** an independent read-only review, in [`HARBOR-REVIEW-2026-12-18.md`](HARBOR-REVIEW-2026-12-18.md).
  - It used its own archive check ([`harbor_overshoot_archive.py`](harbor_overshoot_archive.py)) and its own interval-arithmetic certificate check ([`harbor_comparison_certificate.py`](harbor_comparison_certificate.py), which needs mpmath). Both were written before Casper's checker was opened.
  - Casper's checker was then run unchanged, and its outputs are saved here.
  - It also used a static count of starts that lie above the prespecified branch, split by initial direction ([`harbor_prospective_overshoot.py`](harbor_prospective_overshoot.py)).

**Separately reported, not part of this record:** Pharos Claude reports exploratory RK4 checks of borderline starts. They are separate from the registered CD-001 experiment and from its archive. Their trajectories were not inspected for this addendum and nothing here relies on them.

## 1. Archived observations (read from the saved endpoints)

Both Casper's checker and Harbor's independent check give the same results:

- **Archive:** `results/CD-001/run-20261217T214107Z/raw_trials.jsonl`, SHA-256 66626956…cca4ee.
- **Trials:** 1,260 primary signed trials. In 612 of them the adjacent kick has |d| > 90°, which imposes a nonzero winding at the kick.
- **Settled retention:** 294 of those 612 still carry the winding at settlement, at both step sizes. These are the 294 successes, with 588 saved outbound endpoints.
- **The one-turn branch:** every successful endpoint sits on the one-turn equilibrium branch with all principal bond angles below 90°. The largest deviation on any bond is 3.6 × 10⁻⁸ rad, and on the central bond 2.1 × 10⁻⁸ rad.

### Overshoot, measured two ways

Both measures use the lift where the kicked edge carries the extra turn.

- **Against the prespecified branch (prospective):** the target gap of the one-turn branch comes from the registered settings alone. So for every imposed winding, you can decide before any run whether the start lies above it. Of the 612 imposed windings, 86 start above.
- **Against the actual eventual destination (Pharos's check):** this needs to know where the run settled. It is therefore defined only for the 294 successes, of which 60 started above their equilibrium gap and 234 below. Every saved endpoint agrees at both step sizes.

For the successes the two measures coincide, because every success settled on the prespecified branch.

| Kicked edge | Kweak | Imposed windings | Above branch target | Successes | Successes above | Failures above |
|---|---:|---:|---:|---:|---:|---:|
| A | 0.5 | 102 | 26 | 0 | 0 | 26 |
| A | 0.7 | 102 | 18 | 36 | 18 | 0 |
| A | 0.9 | 102 | 12 | 60 | 12 | 0 |
| B | 0.5 | 102 | 10 | 66 | 10 | 0 |
| B | 0.7 | 102 | 10 | 66 | 10 | 0 |
| B | 0.9 | 102 | 10 | 66 | 10 | 0 |
| **Total** | | **612** | **86** | **294** | **60** | **26** |

The cross-tabulation with outcomes was made after the results were known. Starting above the branch target means a kick close to 180°. Outside A at Kweak 0.5, every such start succeeded. At A with Kweak 0.5, all 26 failed, along with every other trial in that condition. This pattern is recorded as an observation only. It is not a prediction.

### Position and initial direction together (post hoc observation)

Casper Lightborne independently confirmed the 86 above-target starts, as reported by Angela South. Harbor Claude recomputed the split below from the archive.

Both position and initial direction come from the registered start alone: position relative to the prespecified branch target, and the sign of the central gap's velocity at the kick. Only the outcome column comes from the archive.

| Start | Retained winding | Lost winding |
|---|---:|---:|
| Above branch target, moving outward | 60 | 0 |
| Above branch target, moving inward | 0 | 26 |
| Below branch target, moving outward | 234 | 18 |
| Below branch target, moving inward or stationary | 0 | 274 |
| **Total** | **294** | **318** |

- **All 60 above-target successes began moving outward. All 26 above-target failures began moving inward.** The 26 are A at Kweak 0.5, where no outward start is possible.
- **Position alone** loses information that initial direction supplies.
- **Initial direction alone** still leaves 18 outward failures.
- **The stationary starts** are the 18 exact ties at B with 120°.

This split was found after the results were known. It is not a registered prediction, and it does not show that either quantity causes retention.

The agreement between Pharos's check and the endpoints confirms that the endpoints are on the branch. It is close to automatic, because no initial gap lies within 0.035° of its target. The closest case is A, N = 20, Kweak 0.9, |d| = 170°.

## 2. Deductions about the exact continuous equations (not observed)

These follow from the registered starting states and the model equations. No trajectories were saved, so no reversal was ever recorded. **Every claim in this section is restricted to the registered CD-001 amplitude grid** (±5° to ±175° in 5° steps). Later analytical work reports an exception at a continuous B amplitude between grid points. It is under independent review for Addendum 02 and is not assessed here.

- **Outward starts** (from the starting state; this is arithmetic, not dynamics). On the grid, the central gap starts out growing in 312 signed trials: 114 at A and 198 at B. They comprise all 294 successes and 18 failures. The failures are A at Kweak 0.7 with 140° and 145°, and A at Kweak 0.9 with 125°. B at 120° is an exact tie and is not counted.
- **Local reversal on the grid (Casper).** In each of those 312 grid starts, the central gap velocity must become strictly negative before the flank next to the kicked edge first falls to 90°. Harbor's review checked each step:
  - A: forced by the bound 2(Kweak − 1) < 0.
  - B at 135° to 175°: forced because the equality case is unreachable.
  - B at 125° and 130°: forced by the comparison bounds 5.03° ≤ u ≤ 9.34°, which exclude the 5° and 10° that an exceptional arrival would need at those two grid amplitudes.
- **Time-zero Taylor condition.** The ceiling z ≤ (18/25)y² used for B at 125° and 130° starts degenerate at t = 0, so a second-order check is needed. Set g = z − Cy². Then g(0) = ġ(0) = 0 and g̈(0) = sin|d|(1 − 2C sin|d|), which is negative exactly when sin|d| > 25/36. That holds at 125° and 130°, so the ceiling holds from the start.
- **Winding through the first reversal (Casper).** Up to the first reversal no bond reaches a wrap cut, so the imposed winding is unchanged at that moment. This holds for the 18 failures too, which therefore lose their winding later. The archive cannot show when.

## 3. Retention: settled versus pathwise

- **Settled retention** is what the archive records: the winding at the end of the run. 294 of the 612 imposed windings had it.
- **Uninterrupted pathwise retention** means that no bond crosses a wrap cut at any instant between the kick and settlement. It is not observed for any trial, because no trajectories were saved.
  - On the grid, the deduction above establishes it only from the kick to the first local reversal.
  - After that it is open, for successes and failures alike. For example, endpoints cannot exclude a success that loses its winding and regains it before settling.

## 4. Interpretation (for council review)

- Reversal is forced on all 312 outward grid starts, so its existence cannot separate successes from failures. Only its timing or size could, and measuring them needs trajectories.
- Overshoot against the prespecified branch can be computed prospectively. Overshoot against the actual destination cannot.
- Initiation and settled retention can be told apart in the data: 612 adjacent kicks with |d| > 90° imposed a nonzero winding, and 294 kept it at settlement. This holds whichever mathematical discipline explains it.
- The mathematics here is standard ODE comparison for a first-order gradient system. Whether scoring initiation, transient reversal and retention separately adds predictive value specific to Crossing Dynamics is **unresolved**. Testing it would need a registered prediction, possibly in a second system.

Harbor's answer to the council's question on candidate primitives, and what would falsify their independence or transfer, is in the [review](HARBOR-REVIEW-2026-12-18.md#the-council-question-which-distinctions-are-primitives).

## Reproduce

```sh
python3 -I -B cd001_overshoot_check.py
python3 -I -B cd001_overshoot_check.py ../../results/CD-001/run-20261217T214107Z/raw_trials.jsonl
python3 -I -B harbor_overshoot_archive.py ../../results/CD-001/run-20261217T214107Z/raw_trials.jsonl
python3 -I -B harbor_prospective_overshoot.py ../../results/CD-001/run-20261217T214107Z/raw_trials.jsonl
python3 -I -B harbor_comparison_certificate.py   # needs mpmath
```

None of these imports the simulation code, integrates the model or writes to the archive.
