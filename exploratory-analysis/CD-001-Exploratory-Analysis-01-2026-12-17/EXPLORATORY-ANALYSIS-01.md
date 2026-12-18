# CD-001 exploratory analysis 01: EXPLORATORY, NOT REGISTERED

Everything in this file is exploratory. None of it was preregistered, and none of it changes the registered CD-001 determination, which stays **unsupported, with a contrary directional result** (see review-package-run-20261217T214107Z/RESULTS-RECORD.md).

- Source: the preserved run/raw_trials.jsonl of run-20261217T214107Z (sha256 66626956…cca4ee), read only.
- Method: cd001_explore01.py in this folder reads the saved records. It integrates nothing and runs no simulation. Its full output is analysis-output.json.
- Requested by Angela on 2026-12-17 (Casper's six questions and Axioma's two checks).

## Limits of the saved data
- Only final states were saved, not trajectories. So the moment a crossing happens cannot be read from these files.
- "Settling time" below is `t_window_start`: when max |velocity| first fell below 1e-8 and stayed there for 10 time units. It is reported on the 0.05 step grid unless stated otherwise. Most of it is the slow final approach to rest, so it measures time to settle under the registered criterion, not time to cross.

## 1. Location B against the homogeneous rings, amplitude by amplitude
For every N (12, 16, 20) and every Kweak (0.5, 0.7, 0.9), B was compared with the homogeneous ring at both locations, at all 70 signed amplitudes, on success, signed outbound winding, return classification and status.

- **Mismatches: 0 of 1,260 comparisons.** B succeeded on the same amplitudes as the homogeneous rings, not merely the same number: ±125° through ±175°. The signed winding matched at every amplitude, and every return was restored.
- Same winding is not the same settled configuration. With a weak link the twisted state is uneven, and the weak bond carries a larger angle (section 7). The homogeneous ring's twist is spread evenly.

## 2. Nesting of A's successful amplitudes as coupling rises
Same at N = 12, 16 and 20:

| Kweak | Successful amplitudes at A | Count |
|---|---|---|
| 0.5 | none | 0/70 |
| 0.7 | ±150° to ±175° | 12/70 |
| 0.9 | ±130° to ±175° | 20/70 |
| 1 (homogeneous) | ±125° to ±175° | 22/70 |

The sets are nested: 0.5 ⊆ 0.7 ⊆ 0.9 ⊆ homogeneous. Every success set is one unbroken band reaching up to ±175°, symmetric in sign.

## 3. Settling times for matched successful amplitudes
Matched amplitudes are the 12 that succeeded in every group listed (±150° to ±175°). Values are medians over those 12, in time units (outbound / return).

| Group | N = 12 | N = 16 | N = 20 |
|---|---|---|---|
| Homogeneous | 77.4 / 66.25 | 123.45 / 113.2 | 181.45 / 171.675 |
| A, Kweak 0.9 | 78.875 / 67.35 | 125.125 / 114.625 | 183.35 / 173.425 |
| B, Kweak 0.9 | 79.0 / 67.45 | 125.25 / 114.7 | 183.475 / 173.5 |
| A, Kweak 0.7 | 86.125 / 70.55 | 131.75 / 118.8 | 190.275 / 178.5 |
| B, Kweak 0.7 | 84.95 / 70.9 | 131.0 / 119.05 | 189.7 / 178.75 |
| B, Kweak 0.5 | 108.0 / 77.3 | 145.45 / 127.05 | 203.35 / 188.3 |

What the table shows:
- Lower Kweak gave longer settling, outbound and return, at both A and B.
- At the same Kweak, A and B differed by about one time unit or less. At 0.7, A's outbound settled about 0.6 to 1.2 units later than B's, and A's return 0.25 to 0.35 units sooner.
- Settling time grew with N in every group.
- Within one group, outbound times spread about 2 to 3 units across amplitudes; return times spread 0.1 units or less.
- +d and −d gave identical times in every case.
- Failed kicks (which all settled back to winding 0) are summarized in analysis-output.json, under "3_failed_outbound_times".

Conditional returnability is undefined at A with Kweak 0.5, because no outbound transition occurred there. It is not counted as 0% or 100%.

## 4. Across network sizes
For every Kweak and location, N = 12, 16 and 20 gave the **same successful amplitudes and the same signed windings**, not only the same counts.

## 5. Step-size differences in settling times
Settling times at h = 0.025 and h = 0.05 were compared for all 2,106 settled relaxations, outbound and return, in trials with a resolved outbound winding.
- 1,082 agreed exactly.
- 1,024 were exactly 0.025 earlier at h = 0.025.
- No difference exceeded 0.025, which is one fine-grid step, as expected from the finer sampling grid.

## 6. Conditional returnability
- Where outbound transitions occurred, 294 of 294 in the primary conditions and 132 of 132 in the homogeneous rings were restored.
- Undefined at A, Kweak 0.5 (no outbound transitions).

## 7. Axioma's checks and analysis (unverified analysis by Axioma, checked where the data allow)
Agreement between AI reviewers is not treated as validation here. Each point below is checked against the registration, the saved data or hand algebra, and nothing more.

**Setup.** Axioma's mechanism assumes the kicked pair at A straddles the weak bond with opposite displacements. That matches the registration and the code: A kicks oscillators 0 and 1, edge 0 joins them and is the weakened edge, and the kick is −d on oscillator 0 and +d on oscillator 1.

**Check 1, the predicted bands, sign by sign.** Confirmed at N = 12, 16 and 20:
- A at 0.9: 130° to 175°, both signs
- A at 0.7: 150° to 175°, both signs
- B and homogeneous: 125° to 175°, both signs

No interior gaps.

**Check 2, settled weak-bond angle in winding ±1 states.** CD-001 has no ten-node ring (sizes are 12, 16, 20), so Axioma's N = 10 case does not exist in this data. Measured angles, which are the same at A and B to within 1e-5°:

| N | Kweak | Weak bond | Each strong bond |
|---|---|---|---|
| 12 | 0.5 | 64.61° (B only) | 26.85° |
| 12 | 0.7 | 43.45° | 28.78° |
| 12 | 0.9 | 33.39° | 29.69° |
| 16 | 0.5 | 45.67° (B only) | 20.96° |
| 16 | 0.7 | 32.13° | 21.86° |
| 16 | 0.9 | 24.98° | 22.33° |
| 20 | 0.5 | 35.92° (B only) | 17.06° |
| 20 | 0.7 | 25.59° | 17.60° |
| 20 | 0.9 | 19.96° | 17.90° |

All are below 90°. Hand check for N = 12, Kweak 0.5: 0.5·sin 64.61° = 0.452 = sin 26.85°, and 64.61° + 11 × 26.85° = 360°.

**Initial-rate formula.** Re-derived by hand from the registered equations: the central gap changes at −2 sin d (1 + 2 Kweak cos d) at the instant after the kick. It points outward only when cos d < −1/(2 Kweak). This gives thresholds of 120° (Kweak 1), 123.75° (0.9) and 135.58° (0.7), and no angle at 0.5. Algebra confirmed.

**Does that threshold predict the bands?**
- Homogeneous and B: yes, at 5° resolution (threshold 120°, first success 125°).
- A at 0.9: no. The threshold allows 125°, but 125° failed; the first success was 130°.
- A at 0.7: no. The threshold allows 140° and 145°, but both failed; the first success was 150°.

No success fell below the time-zero threshold, but the data do not show that the threshold is necessary. Axioma's "dynamic squeeze" account of the gap was written after the results were seen, and cannot be tested without trajectories, which were not saved.

**Potential formula at A.** U0 = Kweak(1 − cos 2d) + 2(1 − cos d), which reduces to 4 − (1 + cos d)² at Kweak 0.5. It matches the saved potential after the kick at every A trial, to within 9e-16. Its slope 2(1 + cos d) sin d is positive on (0°, 180°). Algebra confirmed. Axioma's own caveat stands: this alone does not prove failure at every angle near 180°.

**Section FOUR, the reverse kick removing the twist.** Applying the reverse kick to the saved settled states (arithmetic only, no integration) gives winding 0 immediately, in all 852 cases checked (426 restored trials × 2 step sizes). Consistent with Axioma's account.

**Not checkable from this data:**
- The 1 to 2 time-unit locality of the decision (no trajectories saved).
- "the earlier exploratory runs" baseline. The CD-001 homogeneous controls do give 22/70, but no earlier runs are in this repo to compare.
- The flanking-bond prediction, which would need new simulations. Not run.
