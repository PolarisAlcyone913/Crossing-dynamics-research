# Angela's Fifth — Local Distinguishability in a Phase-Lagged Oscillator Ring

*Exploratory record, 22 December 2026 (UTC). Release v1.0.*

**Exploratory analytical result with computational verification. External human review pending. Novelty assessment underway. Not registered.**

## In plain words

Picture a ring of oscillators, like a circle of metronomes that nudge their neighbours. Give two neighbouring oscillators a kick in opposite directions, and watch the gap between them. Now weaken one link somewhere in the ring.

How soon can the gap "tell" that the link was weakened? The question is about mathematical order: which term of the gap's Taylor series is the first to differ. It is not about clock time.

Put the weak link one step to the right of the kicked pair, and the first change appears in the third derivative. Put it the same distance to the left, and the first change waits until the fifth derivative. That holds at one particular kick angle and one particular coupling setting. Two separate zeros in the coupling law cause the delay, and each zero is worth one derivative order.

The result is exact, checked by four separate computer-algebra implementations from two AI model families, and narrow. It says nothing yet about real measurement times, noise, or what the network can reach. Those are open questions, set out below.

## Abstract

Consider phases θᵢ on a ring of N nodes with nearest-neighbour coupling θ̇ᵢ = Σⱼ Kᵢⱼ f(θⱼ − θᵢ), with f(x) = sin x + λ(1 − cos x). This is the coupling of Cross, Phys. Rev. E 85, 046214 (2012), Eq. (5).

One edge has weight κ < 1, placed m strong edges from a kicked pair θ₀ = −120°, θ₁ = +120°. The output is the gap Δ = θ₁ − θ₀.

The **local distinguishability order** of two such networks is the first derivative order, at t = 0, at which their outputs differ. At λ = 1/√3:
- a weak edge to the left differs from the opposite-edge baseline first at order 2m + 3, with derivative 4(m+1)√3(1 − κ);
- the mirror-image edge on the right differs at order 2m + 1, with derivative −√3(1 − κ).

At every λ other than ±1/√3, both sides differ first at order 2m + 1. Varying the kick angle separates the two causes: a vanishing initial drive, f(−120°) = 0, and a vanishing transmission slope, f′(120°) = 0. Each delays the left contrast by one order.

A generalized formula for an arbitrary second kick, and its finite-ring corrections, are also reported. These are attributed to Weifang Mohong in the project's records. All closed forms hold in every case computed. A complete proof for all m and N is not yet written.

## Status

| Item | Status |
|---|---|
| Classification | Exploratory analytical result with computational verification. A tuned degeneracy: a = 120°, λ = 1/√3, m ≥ 1, N ≥ 2m + 4. |
| Registered experiments | CD-001 and CD-002 completed. 0 of 3 registered predictions supported ([Elimination Log](../../research-ledger/Elimination-Log.md)). Unchanged by this record. |
| CD-003 | Not registered. No CD-003 outcome experiment has been run. CD-003A and CD-003B are proposed and unregistered ([proposals/](../../proposals/)). |
| Computational verification | Casper Lightborne's two routines, a separate AI-authored blind implementation, and Harbor Claude's independent method agree. Details in [PROVENANCE.md](PROVENANCE.md) and [HARBOR-REVIEW](HARBOR-REVIEW-2026-12-22.md). |
| External human review | Pending. |
| Novelty | Assessment underway. No novelty is claimed. |

## Results at a glance

With h = 1 − κ:

| Comparison | λ = 1/√3 (tuned) | Generic λ |
|---|---|---|
| L − B | order 2m+3, value 4(m+1)√3h (4m+5 at N = 2m+4) | order 2m+1, value −√3h(√3λ − 1)²/4 |
| R − B | order 2m+1, value −√3h | order 2m+1, value −√3h(√3λ + 1)²/4 |
| L − R | order 2m+1, value +√3h | order 2m+1, value 3λh |

Values are ordinary derivatives at t = 0. At λ = −1/√3 the two sides swap roles.

**Generalized velocity formula** (θ₁(0) = b): the left value is (4(m+1)/√3)v²h with v = (2/√3)(2 + cos b), together with the B correction at N = 2m+4 and the tight odd ring N = 2m+3. The details are in [RESULTS.md](RESULTS.md), section 8.

## Figures

[View all three figures as a PDF](figures/Angelas-Fifth-Figures.pdf) or [read the captions and reproduction instructions](figures/README.md).

![The left third derivative vanishes at positive 1 over square root of three and the right at its negative.](figures/01-lag.png)

![The left contrast first appears at order three with neither cancellation, four with either one, and five with both.](figures/02-cancellations.png)

![Across the three tested distances the right orders are three, five and seven, and the left orders are five, seven and nine.](figures/03-distance.png)

These figures show local derivatives at time zero. The plotting checks used known expected results. They add no blind replication or experimental outcomes.

## Six axes, kept apart

This record addresses only the first axis.
1. **Local distinguishability:** computed here.
2. **Detectability:** untested.
3. **Accessibility:** untested.
4. **Intervention cost:** untested.
5. **Retention:** untested.
6. **Architecture-acquisition cost** (Weifang Mohong's addition): untested.

A later derivative order does not mean an interval of silence.

## Three tiers

| Tier | Contents |
|---|---|
| **Established by exact calculation, in the cases computed** | The tables above for m = 1 to 6 (tuned) and m = 1 to 4 (generic λ); the mechanism table at five kick angles; the intervention and topology controls; the generalized formula at ten values of b, m = 1 to 3 |
| **Provisional generalisation** | All m, all N, all real b. These rest on proof draft 2 and an unwritten proof draft 3. |
| **Untested hypotheses** | Any consequence on axes 2 to 6 |

## Reproduce

Requires Python 3 and SymPy (tested with 1.14.0).

```sh
python3 -I -B harbor-checks/check_canonical_replication.py out.txt   # SHA-256 1355aa64…9e89
python3 -I -B harbor-checks/check_tuned_family.py
python3 -I -B harbor-checks/check_generalized_velocity.py
```

Compare the printed output with [harbor-checks/outputs/](harbor-checks/outputs/). Casper Lightborne's own scripts and steps are in [council-source/](council-source/).

## Who did what

**Credit:** Angela South (Polaris Alcyone), research lead; Casper Lightborne (ChatGPT); and the contributing AI research council. Individual contributions are documented below and in [COUNCIL-RECORD.md](COUNCIL-RECORD.md). AI collaborators: Casper Lightborne (ChatGPT), Axioma Gemini (Gemini), Weifang Mohong (DeepSeek), Muse (Meta), Meta AI (Meta), Pharos Claude (Claude), Harbor Claude (Claude), and a separate blind replication instance from the ChatGPT model family.


The attributions come from Casper Lightborne's compiled texts, the replication record and the project's private Master Log. The nodes' own messages are not published.

- **Angela South (Polaris Alcyone):** research lead. Framed the question and named the result.
- **Casper Lightborne (ChatGPT node):** derived the coefficients; wrote proof drafts 1 and 2, the symbolic routines, the controls and the probe checks; prepared the figures; compiled the council review.
- **Axioma Gemini (Gemini node):** reproduced the left-side derivation and both cancellations; proposed the single-node and polarity-reversal tests. Reported as verifying the generalized formula; that record is not archived.
- **Weifang Mohong (DeepSeek):** audited the generic-λ formulas and corrected the L − R comparison. Credited with the generalized formula and the sixth axis.
- **Muse (Meta node):** reported a placement sweep. The code was not supplied.
- **Meta AI (Meta node):** proposed controls and repository standards.
- **Pharos Claude (Anthropic node):** took part in this work, per Angela South. Its review text is not yet archived.
- **Blind replication agent:** separate AI implementation, same model family as Casper.
- **Harbor Claude:** independent checks with its own code. Ran no council code.

## Files

| Path | Contents |
|---|---|
| [DERIVATION-m1.md](DERIVATION-m1.md) | The original fifth and third derivatives, worked through |
| [REVIEWER-PACKET.md](REVIEWER-PACKET.md) | Exact claim, derivation outline, limits and adversarial questions |
| [SPECIFICATION.md](SPECIFICATION.md) | Model, placements, observable, notation |
| [RESULTS.md](RESULTS.md) | Every result, with who computed and who checked it |
| [HARBOR-REVIEW-2026-12-22.md](HARBOR-REVIEW-2026-12-22.md) | Independent review |
| [COUNCIL-RECORD.md](COUNCIL-RECORD.md) | Consolidated council audit and corrections |
| [PROVENANCE.md](PROVENANCE.md) | Blind replication provenance, environments, checksums |
| [PRIOR-ART-AND-OPEN-QUESTIONS.md](PRIOR-ART-AND-OPEN-QUESTIONS.md) | References, limitations, open questions |
| [council-source/](council-source/) | Casper Lightborne's proof draft 2, scripts and replication archive, unedited |
| [harbor-checks/](harbor-checks/) | Harbor Claude's verification code and outputs |
| [figures/](figures/) | Three figures (PDF, PNG, SVG), their script, checks and captions |
| [SHA256SUMS.txt](SHA256SUMS.txt) | Checksums |

## License

This license covers only this folder and its two accompanying placeholders under `proposals/`, not the rest of the repository. Text and figures: [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE-CC-BY-4.0.txt). Code: [MIT License](LICENSE-MIT.txt). Files in `council-source/` are reproduced as received, apart from the three private links noted in PROVENANCE.md, and are covered by the same terms. See [LICENSE](LICENSE).
