# CD-002 — Intervention Geometry, Symmetry and the Expansion of Reachable Sets

**Principal investigator** — Angela South aka Polaris Alcyone.

**Research program** — Crossing Dynamics.

**Status** — Prospective computational protocol incorporating previously derived analytical constraints.

## 1. Research question

Can the spatial arrangement of an intervention alter the accessibility of stable configurations when angular displacement and initial mathematical potential are held constant?

## 2. Background

The previous investigation established an exact potential restriction for adjacent equal-and-opposite interventions.

Nonadjacent interventions introduce a different potential function.

This creates an opportunity to separate the effects of intervention geometry from the total initial mathematical potential.

## 3. Mathematical system

Ten identical, attractively coupled oscillators.

Nearest-neighbor ring topology.

Uniform coupling K = 1.

Identical natural frequencies in a rotating reference frame.

No noise or continuing external forcing.

All trials begin from complete synchronization.

## 4. Intervention families

Family A — Adjacent pair. Oscillators 0 and 1.

Family B2 — Nonadjacent pair. Oscillators 0 and 2.

Family B3 — Nonadjacent pair. Oscillators 0 and 3.

Family B4 — Nonadjacent pair. Oscillators 0 and 4.

Family C — Diametrically opposite pair. Oscillators 0 and 5.

Apply displacement −d to oscillator 0 and +d to the second specified oscillator.

All other oscillators remain initially unchanged.

Test signed amplitudes from −179 degrees through +179 degrees in one-degree increments, excluding zero.

Include zero-displacement controls separately.

This produces 358 nonzero intervention settings per family.

The adjacent-family comparison includes previously explored amplitudes and will be treated as a benchmark and replication control rather than wholly prospective evidence.

## 5. Mathematical potential

Define:

U = Σ[1 − cos(θᵢ₊₁ − θᵢ)]

Family A gives:

U_A(d) = 2(1 − cos d) + 1 − cos(2d)

Maximum U_A = 4.5

All nonadjacent families give:

U_B(d) = U_C(d) = 4(1 − cos d)

Maximum possible value over continuous angles = 8.

The two-twist target requires:

U_target ≈ 6.90983

Consequently, nonadjacent interventions can exceed the potential of the two-twist target.

Exceeding this value is a necessary energetic condition for reaching the target during subsequent unforced relaxation.

It is insufficient to establish accessibility.

The mathematical potential is a model quantity and must remain distinguished from actual physical intervention expenditure.

## 6. Previously derived analytical restrictions

**Restriction A — Potential.**

The adjacent intervention cannot reach winding +2 or −2 from complete synchronization through one intervention followed by unforced relaxation.

**Restriction B — Reflection symmetry.**

For the diametrically opposite intervention, reflection through oscillators 0 and 5 preserves the initial condition and the governing equations.

Nonzero uniform winding configurations are reversed under this reflection.

Under exact deterministic evolution, the preserved reflection symmetry prevents convergence to either nonzero uniformly twisted configuration.

These restrictions were derived before registration.

Their computational reproduction will serve as implementation checks.

They are not independent empirical discoveries arising from the prospective simulation.

## 7. Primary prospective prediction

At least one of the nonadjacent, non-diametrically-opposite intervention families B2, B3 or B4 will produce a settled nonzero winding configuration for at least one matched signed intervention amplitude under which Family C returns to synchronization.

This is a provisional directional prediction chosen before conducting the proposed comparison.

The removal of the identified symmetry restriction does not guarantee that the prediction will succeed.

## 8. Stronger secondary prediction

At least one of Families B2, B3 or B4 will access winding +2 or −2 at an intervention amplitude for which the initial mathematical potential exceeds the two-twist target potential.

This remains an independent secondary prediction.

Failure of this prediction will be recorded explicitly even if the primary prediction succeeds.

## 9. Numerical procedure

Use fourth-order Runge–Kutta integration.

Initial step size 0.05 normalized time units.

Repeat at 0.025 for verification.

Allow a maximum of 500 normalized time units following intervention.

Require maximum absolute phase velocity below 10⁻⁸ for ten consecutive normalized time units.

Determine final winding from wrapped neighboring phase differences.

Require final neighboring phase differences to agree with the corresponding uniform winding configuration within 10⁻⁶ radians.

Record stationary configurations that do not satisfy the uniform winding criterion separately.

Record numerical nonconvergence and solver disagreement as unresolved.

For symmetry-preserving controls, monitor reflection error and distinguish numerical symmetry breaking from mathematical behavior. Use a symmetry-enforced verification calculation before interpreting an apparent violation of the symmetry restriction.

## 10. Primary outcome

The primary prediction receives support if at least one preregistered nonadjacent, non-diametrically-opposite intervention produces a verified nonzero winding destination while the corresponding matched Family C trial returns to synchronization.

If every resolved matched intervention returns to synchronization, the prediction is unsupported.

If unresolved cases could change the determination, record an inconclusive result.

## 11. Secondary outcomes

- Number of distinct accessible windings by family.
- Minimum displacement associated with each destination.
- Minimum initial potential associated with each destination.
- Fraction of interventions producing a change of winding.
- Dependence on spatial separation.
- Relaxation time.
- Agreement with analytical restrictions.
- Sensitivity to numerical precision.
- Differences between intervention families at matched initial potential.

## 12. Interpretation of possible negative results

If all nonadjacent single-pair interventions fail to access the targeted configurations, this will indicate additional restrictions deserving investigation.

Potential future extensions include distributed interventions, three-oscillator interventions, temporary coupling modification and multiple interventions separated by controlled time intervals.

These extensions are outside the registered primary protocol.

They must not be introduced retrospectively to rescue an unsuccessful prediction.

## 13. Relationship to metamobility

This experiment investigates whether changing the available means of intervention alters the reachable configuration set.

A positive result would establish externally induced changes in accessibility within the specified system.

An experiment demonstrating endogenous metamobility would additionally require the system to acquire, generate, select or modify its own means of intervention under defined constraints.

That stronger question remains open.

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
