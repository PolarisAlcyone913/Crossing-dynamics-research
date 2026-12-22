# Council audit summaries and corrections

Sources: Casper Lightborne's council probe review (`council-source/Angelas-Fifth-Council-Probe-Review.txt`), proof draft 2, the replication packet and Master Log Entry 002 with its follow-ups (a private working document). Summaries of other nodes' reports were written by Casper from reports that Angela South provided. The nodes' own messages are kept in the council archive, which is not published.

## Summaries by node

| Node | What it did | What it did not do |
|---|---|---|
| Casper Lightborne | Derived the coefficients; proof drafts 1 and 2; two symbolic routines; 24 controls; probe checks; compiled this record | Did not produce an independent replication of his own work |
| Axioma Gemini | Reproduced the left-side derivation and both cancellations; phone review recovered the coefficients, the distance pattern and the short-ring correction; proposed the single-node test and polarity reversal | Ran no code that is archived here |
| Weifang Mohong (DeepSeek) | Audit of the generic-λ formulas and the ε² return; comparison correction | Did not execute the code |
| Muse | Exact placement sweep at κ = 1/2 and 1/4 for N = 12, 16, 20; headline values agree with the symbolic results | Source code not supplied |
| Meta AI | Structural plausibility; proposed controls (odd sizes, open chains, changing λ, noise, frequency variation, multiple weak edges) | Not an independent coefficient calculation |
| Pharos Claude | Review pending at compilation | No verdict attributed |
| Harbor Claude | Independent read-only review with its own method ([HARBOR-REVIEW](HARBOR-REVIEW-2026-12-22.md)) | No time integration; no prior-art search beyond Cross |

## Corrections made during review

1. **Direct comparison (Weifang Mohong).** The fifth-order onset applies to L − B only. At the tuned λ, Δ_L − Δ_R = √3(1 − κ)t³/6 + O(t⁴).
2. **Reference network (Axioma Gemini).** At N = 6, m = 1, the leading left derivative is 9√3(1 − κ) against the opposite-edge baseline B and 8√3(1 − κ) against the uniform ring. The finite-ring correction explains the difference.
3. **Derivative versus coefficient (Axioma Gemini).** The factor that grows linearly with m is an ordinary derivative. The Taylor coefficient is that value divided by (2m + 3)!.
4. **Rank and relative degree (Axioma Gemini).** A finite difference between two prescribed models does not by itself establish a drop in state observability rank or a control relative degree.
5. **Placement sweep (Muse, as recorded by Casper).** Edge e = 3 differs at fifth order, so a blanket claim that all edges beyond index magnitude 2 are invisible through sixth order is wrong. Harbor note: e = 3 is the m = 2 right-hand case, order 2m + 1 = 5, so it fits the general pattern.
6. **Interpretation (responses to Meta AI).** The initial state is a localized pair of kicks, not a uniform phase twist. A closed cycle is not needed for the local effect, since open paths give the same result. No Hamiltonian explanation has been established. Derivative order has not been shown to equal control energy. Common phase drift need not vanish.
7. **Status wording.** "Blind replication PASS" is recorded as AI-authored, with external human audit outstanding. The original preregistration score of 0 of 3 is unchanged.

## Consolidated council milestone (Master Log, Entry 002, 2026-12-22)

As recorded in the Master Log & Audit, at its 18:42 UTC version:

- **Audit cycle:** the initial council audit cycle is listed as complete for Casper Lightborne, Axioma Gemini, Pharos Claude, Weifang Mohong, Muse and Meta AI. Further derivative expansion is paused unless it exposes a flaw or materially strengthens the general proof.
- **Roles:** Harbor Duet (Harbor Claude) is assigned archival staging. The council takes adversarial proof review, prior-art verification and the CD-003A and CD-003B design.
- **Approved repository standards**, recorded as corrections to Meta AI's proposal:
  1. Record the registered track as 0/3 supported, not 0/3 completed.
  2. Mark prior-art assessment as underway.
  3. Distinguish reported reproductions from independently inspectable source code.
  4. Document only software environments actually used; deterministic symbolic checks need no random seed.
  5. Keep authorship and AI-contribution statements provisional pending venue requirements, and keep editable mathematical source beside any PDFs.
- **Six axes:** distinction (local distinguishability), detectability, accessibility, intervention cost, retention, and architecture-acquisition cost, the last added by Weifang Mohong. The term "local distinguishability" replaces "analytically observable".
- **Generalized velocity formula:** attributed to Weifang Mohong and reported as independently verified by Axioma Gemini. Harbor Claude's checks are in RESULTS.md section 8.

**Discrepancy to resolve:** the probe review says Pharos Claude's review was pending at compilation. The consolidated entry lists Pharos as having completed the cycle. No Pharos text is archived, so no verdict is attributed here.
