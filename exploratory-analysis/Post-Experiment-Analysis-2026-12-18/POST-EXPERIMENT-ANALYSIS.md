# Post-experiment analysis, 2026-12-18 UTC (EXPLORATORY, NOT REGISTERED)

**Dates and times in this record are UTC.** It was written between about 00:00 and 01:05 UTC on 2026-12-18, which was still the evening of 17 December in the Americas.

Nothing in this record was preregistered. None of it changes the registered outcomes:
- **CD-001:** unsupported, with a contrary directional result.
- **CD-002 primary:** unsupported.
- **CD-002 secondary:** unsupported.

See [results/CD-001](../../results/CD-001/RESULTS-RECORD.md) and [results/CD-002](../../results/CD-002/RESULTS-RECORD.md).

**No new simulations.** Everything here uses only the saved results, arithmetic on saved states, and linear algebra at fixed states. Nothing integrates the dynamics. Agreement between AI collaborators is not treated as validation.

**How each statement is marked:**
- **[Deduction]:** an analytical deduction, derived by hand from the model equations.
- **[Observation]:** a numerical observation, read from the saved data.
- **[Interpretation]:** a reading or heuristic that goes beyond what was derived or observed.

**Who is named:**
- **Harbor Claude (main chat):** Harbor Claude working in Angela's main conversation, where these findings were first checked against the saved data and then passed to the session that wrote this record.
- **Harbor Claude:** the session that wrote this record and ran the re-checks below.
- Where a finding also appears in Casper Lightborne's continuity log of 2026-12-17 ([Continuity-Log-2026-12-17](../Continuity-Log-2026-12-17/)) or his CD-002 documents ([CD-002-Exploratory-Review-01-2026-12-17](../CD-002-Exploratory-Review-01-2026-12-17/)), the item says so. This record does not decide who stated each finding first.

Each item names who proposed it and whether Harbor Claude re-checked it on 2026-12-18. The re-checks are in [verify_round2.py](verify_round2.py), with output in [verify_round2-output.json](verify_round2-output.json). Its two inputs are `results/CD-001/run-20261217T214107Z/raw_trials.jsonl` and `results/CD-002/CD-002-first-run/run/raw_trials.jsonl`.

## 1. Immediate winding against retained winding
- **[Deduction] (Harbor Claude).** The registered kick moves one oscillator by −d and its partner by +d. In CD-001 the kicked pair is adjacent, so their bond difference becomes 2d. For 90° < |d| < 180°, 2d wraps into the opposite half-circle, so the winding number counted immediately after the kick is −1 for d > 0 and +1 for d < 0. Whether that winding survives is then a question about the dynamics.
- **[Observation] (Harbor Claude, main chat; also in Casper Lightborne's continuity log of 2026-12-17; re-checked).** All 612 of 612 CD-001 primary kicks with |d| > 90° gave a nonzero winding immediately after the kick. 294 kept it at settlement, and 318 relaxed back to winding 0.
- **[Observation] (Harbor Claude).** At exactly |d| = 90°, the kicked bond sits at 180°, where the wrap convention [−π, π) decides the count. The 18 primary kicks at d = +90° count as −1 immediately, and d = −90° counts as 0. None of these settled at a nonzero winding. This is a counting-convention edge, not a dynamical result.
- **CD-002 family A** has the same adjacent structure. The settled signs match it: +d gave −1 and −d gave +1.

## 2. Matched reverse interventions and potential increases (CD-001)
- **[Observation] (Harbor Claude, main chat; also in Casper Lightborne's continuity log of 2026-12-17; re-checked).** This covers the registered reverse kick (same pair, exact opposite amplitude) applied to the 294 settled winding ±1 states at both step sizes, 588 cases. Computed on the saved phases:
  - **Winding:** 588 of 588 are at winding 0 immediately.
  - **Synchronization:** 0 of 588 are synchronized at that moment.
  - **Potential:** 588 of 588 raise it, by +2.489409 to +3.729240 over the settled twisted state. The recomputed potentials match the saved values to 2e−15.
  - **Flanking bonds:** all 1,176 flanking bonds exceed 90°. The smallest is 95.308389°, at N = 12, Kweak 0.9, location B, d = −125°, h = 0.05.
- **[Interpretation] (Harbor Claude, main chat; a similar reading is in Casper Lightborne's continuity log of 2026-12-17).** Under the registered protocol, the return starts from a state that has already lost the twist but sits higher in potential. So "return" here is a relaxation from a raised, untwisted state. This applies only to the registered reverse protocol. It does not show that every reverse intervention would restore the state.

## 3. CD-001 transition bands and timing corrections
- **[Observation] (Harbor Claude, 2026-12-17).** These bands are the same at N = 12, 16 and 20, and symmetric in sign:
  - B and homogeneous: ±125° to ±175°
  - A at Kweak 0.9: ±130° to ±175°
  - A at Kweak 0.7: ±150° to ±175°
  - A at Kweak 0.5: none
- **[Deduction] (Axioma; algebra re-derived by Harbor Claude).** At the instant after the kick, the kicked bond grows only if cos d < −1/(2 Kweak). That gives 120° at Kweak 1, 123.75° at 0.9, 135.58° at 0.7, and no angle at 0.5.
- **[Observation].** That instant condition matches the edge at Kweak 1 to within the 5° grid. It does not predict A's edges: 125° failed at 0.9, and 140° and 145° failed at 0.7. Axioma's after-the-fact account of the gap cannot be tested without trajectories.
- **Timing correction.** The 2026-12-17 record said that at the same Kweak, A and B settled within "about one time unit or less". That holds for medians over the matched amplitudes only.
  - **[Observation] (Harbor Claude, main chat; also in Casper Lightborne's continuity log of 2026-12-17; re-checked).** Single matched trials at Kweak 0.7 and ±150° settled later at A than at B on the outbound leg by 5.00, 3.10 and 2.50 time units at N = 12, 16 and 20 (h = 0.05). At h = 0.025, N = 20, the difference is 2.475.
  - Across all matched amplitudes at Kweak 0.7, A minus B ranges from −0.05 to +5.00.

## 4. CD-002 settlement ordering across 179 distinct magnitudes
- **[Observation] (Harbor Claude, main chat; also in Casper Lightborne's near-180° note and continuity log of 2026-12-17; re-checked).** +d and −d gave identical settlement times in every family, so there are 179 distinct cases, not 358 or 716. Times below are settlement-declaration times (`t_end`).
- **Ordering:** at all 179 of 179 magnitudes, and on both grids, settlement time was strictly ordered B2 < B3 < B4 < C.
- **Gap from C to B2:**
  - h = 0.025: 1.525 at 1°, shrinking to 0.900 at 179°.
  - h = 0.05: 1.55 at 1°, shrinking to 0.90 at 179°.

| Magnitude | h | B2 | B3 | B4 | C |
|---|---|---|---|---|---|
| 1° | 0.025 | 41.200 | 42.175 | 42.450 | 42.725 |
| 90° | 0.025 | 53.150 | 54.025 | 54.325 | 54.575 |
| 179° | 0.025 | 56.825 | 57.300 | 57.500 | 57.725 |

## 5. Linear relaxation and discrete-node parity
- **[Deduction/Observation] (Axioma proposed the even/odd parity factor; reproduced by Harbor Claude, main chat; the same factor appears in Casper Lightborne's CD-002 Exploratory Review 01 and Casper Lightborne's continuity log of 2026-12-17).** At 1°, linear relaxation with the max-over-nodes settling rule and 0.025 grid snapping reproduces the recorded 41.200, 42.175, 42.450 and 42.725 exactly.
  - **Harbor Claude has confirmed** the recorded values.
  - **Not re-run in this thread:** the linear-relaxation reproduction itself.
- **[Interpretation].** The 179° ordering is consistent with this account, but is not derived from it.

## 6. Near-180° unstable equilibria and accessible-mode reversal
At |d| = 180° the kicked state is an equilibrium: node 0 and its partner both sit at π, all others at 0.
- **[Deduction] (first stated in Casper Lightborne's near-180° note of 2026-12-17, with the zero-projection result in Casper Lightborne's continuity log of 2026-12-17; also checked by Harbor Claude, main chat; eigenvalues and projections re-computed by Harbor Claude).** Linearizing there gives the following unstable rates. The registered opposite-sign kick has zero projection on the fastest unstable mode in each family. The fastest mode it does excite has these rates:

| Family | Fastest excited rate μ | ln 2 / μ | Recorded 178°→179° increase (h = 0.025) | ln(3/2) / μ | Recorded 177°→178° increase |
|---|---|---|---|---|---|
| B2 | 2.4515 | 0.2827 | 0.300 | 0.165 | 0.175 |
| B3 | 2.6789 | 0.2587 | 0.275 | 0.151 | 0.150 |
| B4 | 2.7557 | 0.2515 | 0.275 | 0.147 | 0.150 |
| C | 2.7702 | 0.2502 | 0.250 | 0.146 | 0.150 |

- **[Interpretation].** Near an unstable equilibrium, reducing the distance by a factor q adds about ln(q)/μ to the escape time. The recorded increases agree with this within about one grid step (0.025). This is a heuristic fit, not a derivation of the settling times.
- **[Deduction].** The opposite-sign kick also excites slower unstable modes in B2, B3 and B4 (rates 0.094, 0.168 and 0.262). C's two slowest unstable modes receive no projection from either kick.
- **Source and scope.** These rates first appeared in Casper Lightborne's near-180° note of 2026-12-17. It was received on 2026-12-18 and is published in [CD-002-Exploratory-Review-01-2026-12-17](../CD-002-Exploratory-Review-01-2026-12-17/), where its appendix was re-run. The rates are the leading rates within the signed-reflection subspace (xⱼ = −x₍ₖ₋ⱼ₎) that the registered kick preserves. Departure times were not measured. The records hold settlement times only.
- **[Interpretation, prospective only] (stated in Casper Lightborne's continuity log of 2026-12-17; also raised by Harbor Claude, main chat).** A matching-sign kick (both nodes moved the same way) would excite the other fast modes instead. Their rates are 3.5697, 2.8992, 2.8062 and 2.7913, which would reverse the linear ranking from B2 to C. The B3, B4 and C differences are below the grid resolution. This is an untested idea. No such kick was registered or run.

## 7. The CD-002 nonadjacent identity U = 20(1 − R) immediately after the kick
- **[Deduction] (derived independently by Harbor Claude on 2026-12-18, before the original derivation was received).** Take R = |(1/10) Σⱼ e^{iθⱼ}|, the magnitude of the Kuramoto order parameter. Kick node 0 by −d and a nonadjacent partner by +d on the 10-node homogeneous ring:
  - **Potential:** each kicked node has two bonds of difference ±d, so U = 4(1 − cos d).
  - **Order parameter:** R = (8 + 2 cos d)/10, so 1 − R = (1 − cos d)/5.
  - **Result:** U = 20(1 − R).
  - **Consequence:** for every nonadjacent family, the initial potential depends only on d, not on the separation. That is why B2, B3, B4 and C share the same initial potential at every matched amplitude.
- **[Observation].** The identity holds to 4e−15 for all 1,432 nonadjacent trials. It does not hold for the adjacent family A, where U = 2(1 − cos d) + (1 − cos 2d).
- **Definition confirmed.** On 2026-12-18 Angela gave R as "the global Kuramoto synchronization order parameter immediately after displacement", applying to CD-002's nonadjacent, equal-and-opposite initial interventions. This matches the R used above. The original derivation, [CD-002-R-and-U.md](../CD-002-Exploratory-Review-01-2026-12-17/CD-002-R-and-U.md), received later on 2026-12-18, reaches the same identity. It adds a limit: a matching-sign kick has the same U but a slightly different R, since R_same² − R_opposite² = sin²(d)/25. So an equal-U comparison across signs does not hold R fixed.
- **[Deduction] (Harbor Claude, main chat; the saddle value also appears in Casper Lightborne's CD-002 Exploratory Review 01 and Casper Lightborne's continuity log of 2026-12-17; arithmetic re-checked).** The relevant two-twist saddle has nine bonds at 67.5° and one at 112.5°, giving U = 10 − 8 cos 67.5° = 6.938533. This lies above the registered target 10(1 − cos 72°) = 6.909830.
  - U = 4(1 − cos d) exceeds the saddle value only for |d| > 137.28°. So the ±137° settings, which were eligible under the registered target, start below that saddle.
  - The main chat's statement that being above the saddle is "necessary but not sufficient" for a two-twist slip is reported, not re-derived here.

## 8. Remaining unresolved mechanisms and limitations
- **Endpoints only.** No trajectories were saved in either experiment. Crossing times, transient slips and the mechanism of the A-family edges (CD-001: 130° and 150°; CD-002: 123° against an instant threshold of 120°) remain untested.
- **Grid-limited boundaries.** Continuous boundaries are undetermined. The grids were 5° (CD-001) and 1° (CD-002).
- **Settling times are not crossing times.** They measure the approach to rest under the 1e−8 velocity rule.
- **Provenance.** CD-001's dirty-worktree cause rests on a yes/no flag. CD-002 ran without a git checkout, in a collaborator's environment. See each run's VERIFICATION-AND-PROVENANCE.md.
- **Received after this record was first drafted.** Angela's supplement (Harbor-CD-Supplement-2026-12-17.txt) arrived on 2026-12-18, and all eight of its files were recovered with matching sizes and checksums. They are now published in three places:
  - Casper's CD-001 audit and audit kit, with the archive he audited, in [results/CD-001/independent-review-2026-12-17](../../results/CD-001/independent-review-2026-12-17/). His audit.py, run unchanged against that archive, reproduces his results exactly.
  - the CD-002 Exploratory Review 01 (a reconstruction), the near-180° note, the R and U derivation, the checker and the timing table, in [CD-002-Exploratory-Review-01-2026-12-17](../CD-002-Exploratory-Review-01-2026-12-17/)
  - the full continuity log, in [Continuity-Log-2026-12-17](../Continuity-Log-2026-12-17/)
- **Predictive value.** Whether Crossing Dynamics adds predictive value beyond conventional dynamical systems remains unresolved.
