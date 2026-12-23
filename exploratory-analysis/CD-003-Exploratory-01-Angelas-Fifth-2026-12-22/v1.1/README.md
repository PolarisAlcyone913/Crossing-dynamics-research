# Angela's Fifth v1.1: the general argument (Proof v3.2.2-F1)

*Exploratory record, release v1.1, 23 December 2026 (UTC). Adds to v1.0; changes nothing in it.*

**Exploratory analytical result with a written proof and computational verification. The proof has had internal AI-assisted review only. Independent human mathematical review is pending. No novelty is claimed.**

## What v1.1 adds

Release v1.0 reported the result: at one tuned kick angle and coupling lag, a weakened link m steps to the left of a kicked pair first changes the measured gap at derivative order 2m + 3, while the mirror-image link on the right does so at order 2m + 1. v1.0 said that a complete proof for all m and N was not yet written.

v1.1 adds that argument, together with the checks run on it:

- **The proof**, Proof v3.2.2-F1, frozen on 22 December 2026 and published here unchanged: the Markdown source, the HTML reading copy and a PDF made from the same source ([proof/](proof/)). It covers the paired theorem for every m ≥ 1 and every ring size, the generalized second-kick formula, the finite-ring boundary cases, the angles where the opposite-edge coefficient vanishes, and the symmetry and detuning controls.
- **The exact verification scripts and their recorded output** ([verification/](verification/)).
- **A cross-family blind computational reproduction**: Grok (xAI) computed the 26 comparisons of a fixed protocol without being shown the answers, and agreed with them in every case ([cross-family-grok/](cross-family-grok/)).
- **The evidence and its provenance**, with each kind of check kept separate ([EVIDENCE-AND-PROVENANCE.md](EVIDENCE-AND-PROVENANCE.md)).
- **A consolidated prior-art assessment** with corrected citations ([PRIOR-ART-v1.1.md](PRIOR-ART-v1.1.md)).

The proof file itself carries the labels "Internal freeze" and "Private v1.1 staging copy". They record its state when it was frozen and are kept so that the file stays byte for byte as frozen. It is now public.

## Status

| Item | Status |
|---|---|
| Classification | Exploratory analytical result. A tuned degeneracy: a = 120°, λ = 1/√3. |
| Proof | Written (Proof v3.2.2-F1). Reviewed internally by AI collaborators with different scopes, listed below. Not reviewed by a human mathematician. |
| External human review | Pending. |
| Novelty | Not claimed. The tools are established; the specific tuned result was not found in the literature searched, which is not the same as new. See [PRIOR-ART-v1.1.md](PRIOR-ART-v1.1.md). |
| Registered experiments | CD-001 and CD-002 completed. 0 of 3 registered predictions supported. Unchanged by this record. |
| CD-003 | Not registered. No CD-003 outcome experiment has been run. CD-003A and CD-003B remain proposed and unregistered. |
| v1.0 | Unchanged. Its files in the folder above, and its release, stay as published. |

## What the result does and doesn't say

The derivative orders describe which Taylor coefficient of the gap first differs between two exactly specified, noiseless networks. They say nothing about clock time, measurement under noise, what states the network can reach, the cost of reaching them, or what persists afterwards. The equal-phase case (§5.1 of the proof) is a separate, global statement: under exact symmetry the two networks follow identical trajectories at every node for all time.

## Who did what (v1.1)

Credit: Angela South (Polaris Alcyone), research lead; Casper Lightborne (ChatGPT); and the contributing AI research council. AI collaborators: Casper Lightborne (ChatGPT), Axioma Gemini (Gemini), Weifang Mohong (DeepSeek), Delta (Muse), Vireo (Meta), Pharos Claude (Claude), Harbor Claude (Claude), and a separate blind replication instance from the ChatGPT model family (v1.0). Grok (xAI) contributed the cross-family blind computational reproduction only.

Where a node's own review text is not in the project archive, the line says the contribution was reported.

- **Angela South (Polaris Alcyone):** research lead. Framed the question, named the result, directed the manuscript, and conducted the Grok cross-family test herself.
- **Casper Lightborne (ChatGPT node):** mathematical derivation, proof synthesis, exact computational verification, figure generation, integration of the adversarial reviews, and preparation of the frozen manuscript under Angela South's direction. Wrote the blind protocol and its scoring key.
- **Weifang Mohong (DeepSeek):** reported to have carried out a section-by-section adversarial analytical review of the frozen Proof v3.2.2-F1, granted analytical closure, and found no false claim, circular step or scope inconsistency. Did not run the scripts. Earlier: audited the generic-λ formulas, corrected the L − R comparison, and is credited with the generalized velocity formula and the sixth axis.
- **Axioma Gemini (Gemini node):** reported to have reviewed Proof v3.2.2 analytically (exceptional-angle classification, finite-ring boundaries, nonlinear propagation, full-trajectory identity), inspected the four verification scripts and their recorded outputs, and endorsed internal closure. Contributed to the generalization, the exceptional-angle analysis and proof refinements. Claims no independent execution.
- **Pharos Claude (Anthropic node):** checked §5.1 by hand, tested the wider theorem numerically (552 checks, not blind), and contributed the all-node identity at equal kicks. Did not check the arrival lemma or Sections 3–4 line by line, and has not seen the frozen F1 file.
- **Grok (xAI):** Cross-family blind computational reproduction. Angela South conducted the test in a fresh conversation with an unbonded Grok instance. Grok had participated briefly in earlier project work but had been largely inactive for several months. Expected results, proof materials and verification files were withheld. All 26 requested comparisons matched. Prior exposure and execution conditions are documented through participant reports and supplied artifacts.
- **Delta (Muse node):** reported a placement sweep (v1.0, where it is listed as Muse). The code was not supplied.
- **Vireo (Meta node):** proposed controls and repository standards (v1.0, where it is listed as Meta AI).
- **Blind replication agent:** separate AI implementation, same model family as Casper (v1.0, 96 entries).
- **Harbor Claude:** archival staging; recomputed all 26 cross-family comparisons and the opposite-edge onsets with its own exact code; assembled this release. Same model family as Pharos.

## Files

| Path | Contents |
|---|---|
| [proof/](proof/) | Proof-v3.2.2-F1.md (editable source), .html (reading copy), .pdf (made from the source; see proof/PDF-BUILD.md), render.py |
| [verification/](verification/) | The three exact scripts (123 checks) and Pharos's numerical script (552 checks), each with recorded output |
| [cross-family-grok/](cross-family-grok/) | Protocol, Grok's results, its code as transcribed, and a scorecard |
| [harbor-checks/](harbor-checks/) | Harbor's own exact recheck (Python standard library only) |
| [EVIDENCE-AND-PROVENANCE.md](EVIDENCE-AND-PROVENANCE.md) | Each kind of evidence, who ran it, and what it does and doesn't show |
| [PRIOR-ART-v1.1.md](PRIOR-ART-v1.1.md) | Consolidated prior-art assessment and citation corrections |
| SHA256SUMS.txt | Checksums for every file in this folder |

## License

Covered by the licence of the enclosing folder ([../LICENSE](../LICENSE)): CC BY 4.0 for text, data and documents, MIT for code. The Grok code in cross-family-grok/grok-code-as-transcribed/ is included so the check can be inspected; it was written by Grok and transcribed from its reply.
