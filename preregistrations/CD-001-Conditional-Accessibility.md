# CD-001 — Conditional Accessibility and Reversible Reconfiguration in Coupled Oscillator Networks

**Principal investigator** — Angela South aka Polaris Alcyone.

**Research program** — Crossing Dynamics.

**Status** — Prospective computational protocol.

## 1. Research question

Can the location of an otherwise identical intervention relative to the coupling structure of a network systematically influence which configurations are accessible and recoverable?

## 2. Primary prediction

In a ring of identical attractively coupled oscillators containing one weakened connection, interventions applied across that weakened connection will permit reversible transitions away from and back to synchronization across a larger range of intervention amplitudes than equivalent interventions applied across the diametrically opposite ordinary connection.

## 3. Mathematical system

Use the nearest-neighbor Kuramoto model in a rotating reference frame.

dθᵢ/dt = Σⱼ Kᵢⱼ sin(θⱼ − θᵢ)

The sum includes the two neighboring oscillators.

All natural frequencies are identical.

Coupling is symmetric.

No noise or continuing external forcing is introduced.

## 4. Network conditions

Use network sizes:

N = 12, 16 and 20.

Set ordinary edge coupling to 1 in normalized units.

Assign the edge between oscillators 0 and 1 a reduced coupling strength.

Test independently:

Kweak = 0.50, 0.70 and 0.90.

Nine primary network conditions result.

Additionally, test homogeneous rings with every connection equal to 1 as symmetry controls.

## 5. Starting configuration

Complete phase synchronization.

All initial phases equal zero.

## 6. Intervention

Apply one instantaneous phase displacement to two adjacent oscillators.

Subtract amplitude d from the first oscillator and add amplitude d to the second.

Condition A — oscillators 0 and 1, spanning the weakened connection.

Condition B — oscillators N/2 and N/2 + 1, spanning the diametrically opposite ordinary connection.

Test signed amplitudes from −175 through +175 degrees in five-degree increments, excluding zero.

Include zero-displacement controls separately.

Each independent trial begins from the original synchronized configuration.

This produces 70 nonzero intervention settings per location per network condition.

The intervention budget is matched angular displacement.

Equivalent energetic expenditure is not assumed.

## 7. Numerical procedure

Use fourth-order Runge–Kutta integration.

Initial step size 0.05 normalized time units.

Repeat using step size 0.025 for numerical verification.

Allow a maximum of 500 normalized time units following each intervention.

Classify a configuration as settled when the maximum absolute oscillator phase velocity remains below 10⁻⁸ for ten consecutive normalized time units.

Calculate winding number from the sum of principal wrapped neighboring phase differences divided by 2π and rounded to the nearest integer.

Record final neighboring phase differences.

Unequal coupling strengths may produce unequal equilibrium phase differences.

Trials failing to settle or producing inconsistent classifications across verification runs will be recorded as unresolved.

## 8. Returnability test

For every intervention producing a settled nonzero winding configuration, apply the exact opposite signed displacement at the original intervention location following relaxation.

Allow a second relaxation interval under identical numerical criteria.

A successful reversible excursion requires:

A. The initial intervention produces a settled nonzero winding configuration.

B. The reverse intervention restores synchronization, with every wrapped neighboring phase difference within 10⁻⁶ radians of zero.

The measured quantity is recovery through this specific reverse intervention.

## 9. Primary outcome

Reversible transition coverage equals the number of successful reversible excursions divided by 70.

Calculate separately for Conditions A and B in each of the nine network conditions.

Define:

Δ = Coverage A − Coverage B

## 10. Predetermined scoring criteria

The directional prediction receives provisional support only if:

- Δ is positive in at least seven of nine network conditions.
- Mean Δ across all nine conditions is at least 0.10.

These are prospective decision criteria rather than statistical significance thresholds.

Failure to satisfy either criterion will be recorded as an unsupported primary prediction.

A negative overall mean will additionally be recorded as a contrary directional result.

If unresolved classifications could change the primary determination, report the outcome as inconclusive.

Homogeneous-ring controls must demonstrate equivalent outcomes at the two intervention locations within numerical tolerance.

## 11. Secondary outcomes

- Distinct accessible windings.
- Minimum successful angular displacement.
- Outbound transition coverage.
- Conditional return coverage.
- Relaxation time.
- Weighted mathematical potential before and after each intervention.
- Numerical discrepancies.

Secondary outcomes cannot retrospectively replace the primary outcome.

## 12. Interpretation

Possible conventional explanations include local coupling strength, attraction basin geometry, symmetry, winding number, mathematical potential differences and the location of the intervention.

Results must be evaluated against these explanations.

A positive result establishes the directional relationship registered here within the specified model and conditions.

It does not establish additional predictive power for Crossing Dynamics beyond existing dynamical systems theory.

---

## Common research integrity requirements

These requirements apply to both CD-001 and CD-002.

1. Preserve all original registration documents.
2. Publish amendments as separately dated documents.
3. Record whether experimental results were available before each amendment.
4. Preserve raw results, including negative and unresolved trials.
5. Report numerical methods, software versions, dependencies and computational environments.
6. Preserve reproducible source code.
7. Separate exploratory analyses from registered outcomes.
8. Maintain a public elimination ledger.
9. Identify relevant conventional explanations before pursuing additional theoretical machinery.
10. Do not redefine coherence, accessibility, navigation or successful outcomes after observing results.
11. Preserve the distinction between mathematical potential and physical intervention cost.
12. Record whether observations support the registered prediction, contradict it, leave it unresolved or reveal observational equivalence with an existing framework.
13. Do not interpret results from these oscillator systems as direct evidence for Singularity Gravity, dark matter mechanisms, consciousness, or the proposed hierarchy of coherence baselines.
14. Treat analytical deductions already known before registration as analytical benchmarks.
15. Do not claim independent empirical validation from agreement among AI systems.

## Initial references

Wiley, Strogatz and Girvan (2006). *The Size of the Sync Basin.* https://pubmed.ncbi.nlm.nih.gov/16599769/

Menck et al. (2013). *How Basin Stability Complements the Linear-Stability Paradigm.* https://doi.org/10.1038/nphys2516

Mihara et al. *Basin Sizes Depend on Stable Eigenvalues in the Kuramoto Model.* https://arxiv.org/abs/2112.10040

Further references concerning control theory, reachable sets, viability theory, hysteresis and dynamical accessibility will be added following verification.
