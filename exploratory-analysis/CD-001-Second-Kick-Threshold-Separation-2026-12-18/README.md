# CD-001 Addendum 03: matched second interventions, threshold separation and an analytical double dissociation (2026-12-18 UTC)

**EXPLORATORY, NOT REGISTERED. DRAFT FOR REVIEW.** Nothing here changes a registered outcome. CD-001 remains **unsupported, with a contrary directional result** ([results record](../../results/CD-001/RESULTS-RECORD.md)).

- **The registered run** contained no second, mid-trajectory kicks. Nothing in this addendum was observed.
- **No simulation was run.**
- **What this addendum is:** deductions about the exact continuous equations. Each was checked by inequalities, static equilibria and linear algebra.
- **Dependency:** it rests on [Addendum 02](../CD-001-Tangency-and-Scaling-2026-12-18/README.md), which covers the tangency, its uniqueness and the same-basin result.
- **Addendum 04** depends on this one.

## Who did what

- **Casper Lightborne**, with Angela South (Polaris Alcyone), wrote the note [`CD-001-Second-Kick-2026-12-18.txt`](CD-001-Second-Kick-2026-12-18.txt) and the proofs in it.
  - The file is a copy of the note as pasted in the council exchange. It starts at the note's title and ends at its last line.
  - One conversational line before the note and one after it are left out. Nothing inside the note was edited.
- **Axioma Gemini** proposed separating the two return thresholds. Casper's earlier reply, relayed by Angela South, credits the double-dissociation framing to Axioma.
- **Earlier second-kick analyses:** Pharos Claude, Muse, Weifang Mohong and Axioma Gemini supplied them, as stated in the note. These established the difference in immediate response. The texts attributed to Muse and Meta are word for word identical, so they count as one review until their source is clarified.
- **Reviews of the full threshold proof, as listed in Casper's status table and relayed by Angela South on 18 December:**
  - Weifang Mohong found no fatal objection.
  - Axioma Gemini reviewed it and proposed extensions. Those extensions are in Addendum 04, marked provisional.
  - Harbor Claude found that it holds.
  - Pharos Claude and Muse had not yet reviewed it.
  - Only Harbor's review is included here.
- **Harbor Claude** wrote the independent read-only review [`HARBOR-SECOND-KICK-REVIEW-2026-12-18.md`](HARBOR-SECOND-KICK-REVIEW-2026-12-18.md) and its check script.

## 1. Archived observations

- None of the results here was observed.
- One item concerns the registered starts. At B with 120°, the 18 exact ties counted as stationary in Addendum 01 have x″(0) = −√3/4 at the kicked node. That gives Δ″(0) = −√3/2 for the central gap. This is arithmetic on the registered starting state.

## 2. Deductions about the exact continuous equations

All of these are for B, in the reflection-symmetric half-ring.

1. **Immediate response (§1).**
   - Take the two flank-event states P− and P+, where x = 135° ∓ ε. Before a second kick they have the same central-gap velocity, −4 sin²ε.
   - For a common kick κ, their immediate directions differ exactly when 2ε/3 < |κ| < 2ε. This is exact for small angles.
   - Direction here means the sign of the central gap's velocity just after the kick. Inside the window one state moves forward (the gap grows) and the other moves backward. At the window's ends one velocity is exactly zero. Outside the window, for small kicks, both move backward. The window is about direction, not speed: a state moving backward can be moving backward faster.
   - A common outward kick of ε gives opposite immediate directions, and both still settle to the one-turn twist.
2. **Ordering at separate event times (§2).**
   - Every coordinate of the event state increases strictly with the first kick near d*. So P− < P₀ < P+ componentwise.
   - At fixed time, the proof bounds the lag ratio of the outer nodes by tanh(∫c dt). Since ∫c dt ≤ 0.5611 < 0.57, the ratio is below tanh(0.57) < 0.52. The proof then moves to the event time.
3. **One threshold per state (§3).**
   - After an inward kick h, the state stays in an invariant region where the half-ring dynamics preserve order.
   - The only equilibria there are synchronisation 0, a saddle J and the principal twist E.
   - J has exactly one unstable direction. Two ordered starts cannot both tend to J.
   - Sweeping h from 0 to 45° therefore crosses exactly one critical kick. Below it the state goes to E, above it to 0, and exactly at it to J.
4. **Separation (§4).**
   - Let h₀ be the critical kick for P₀. Then 0 < h− < h₀ − ε < h₀ + ε < h+ < 45°.
   - Every common inward kick in [h₀ − ε, h₀ + ε] sends P− to synchronisation and P+ to the twist. Both central gaps shrink immediately.
   - The window is wider than 2ε. That is a lower bound, not a measured width.
5. **The double dissociation.** Two observables can come apart in both directions:
   - Immediate direction can differ while the destination agrees (item 1).
   - The destination can differ while the immediate direction agrees (item 4).
6. **The peak-speed correction (§6).** (S_peak − S)/S = 16ε⁴/b² + O(ε⁵), with ε = |ξ|.
   - The fourth-order claim is Casper Lightborne's.
   - Pharos Claude and Axioma Gemini derived the explicit leading coefficient, and Muse and Weifang Mohong confirmed the scaling, as relayed by Angela South.
   - Harbor derived the same coefficient independently for Addendum 02. The two forms agree because the event offset is ε = A|δ| + O(δ²).

## 3. What is general and what is specific

- **General:** given ordered states and the equilibrium list {0, J, E}, the destination split is standard behaviour of order-preserving systems near a saddle with one unstable direction.
- **Specific to these equations:**
  - the ordering at two different event times;
  - the complete equilibrium list;
  - the exact equality of the central-gap velocity at P− and P+.
- **What it does not show:** this is a proposed analytical double dissociation for one model. It does not establish transfer, independent predictive advantage, an experimental hit or a universal law.

## 4. Exploratory numerical work

There is none for this addendum.

## 5. Possible prospective tests (not registered)

Casper's note (§5) outlines a future trajectory check:
- estimate h₀ on the central event state;
- apply that same h₀ to P− and P+;
- locate h− and h+ separately;
- check error bounds relative to ε;
- score long residence near J as unresolved instead of forcing it into a destination.

No such study is registered. CD-003 is not registered.

## 6. Limitations

- **No numbers:** the proof gives no value for h₀ and no largest admissible ε. Testing it needs trajectory work.
- **Reflection symmetry is essential:**
  - In the half-ring, the central bond and the weak bond enter only as self-terms, which is what makes the system preserve order.
  - In the full ring the central bond at J has negative stiffness, so that property fails.
  - The conclusions hold for exactly symmetric states and kicks.
- **What is matched:** the kicks are matched in angular displacement. The full state, the elapsed time and the energy change are not matched. The test uses each trajectory's own first 90° flank event, not an equal clock time.
- **Two steps the note leaves implicit, stated here:**
  - **β_E ≤ 30°.** Because k ≤ 1, α = arcsin(q/k) ≥ arcsin q = β. So Nβ ≤ α + (N − 1)β = 2π, and β_E ≤ 2π/N ≤ 30° for N ≥ 12.
  - **Invariance of the gap box.** The box of interior gaps within ±90° is a closed convex polyhedron, and the field is Lipschitz. The face inequalities put the field into the box or along its face at every boundary point. So by Nagumo's theorem the box is forward-invariant, as in Addendum 02.

## Reproduce

```sh
python3 -I -B harbor_secondkick_checks.py   # needs mpmath
```

The script checks constants, static equilibria and eigenvalues only. It does not integrate the model in time.
