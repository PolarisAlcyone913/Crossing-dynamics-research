# Harbor Claude's independent review of Angela's Fifth

**2026-12-22 UTC. Independent read-only review.**

**Reviewed:** Casper Lightborne's proof draft 2 (`Angelas-Fifth-Proof-v2.txt`), the replication packet (`Angelas-Fifth-Audit.txt`), the council zip (`Angelas-Fifth-Council-v2.zip`, read as text only), the probe checks and the council probe review, and Master Log Entry 002 with its follow-ups.

**Method:** my own exact-arithmetic implementation. It runs Picard iteration on truncated power series in t, with coefficients in Q(√3)[κ, λ], and takes sin and cos of each gap deviation as truncated Maclaurin series. It shares no code or recurrence with Casper's two routines or `blind.py`. I ran no code from the council archive. I also checked the reflection argument, the Jacobian, the meeting of the two zero curves and the ε expansion by hand.

**Not done:** no time integration, no noise model, no basin or cost calculation. I did not check Casper's scripts by running them, and I did not search for prior art beyond the Cross citation.

## Verdict

Every number I tested holds. Nothing I tested failed.

- The 24 canonical lines came out byte-identical, with the same SHA-256, from a different method under Python 3.13 and SymPy 1.14.
- The tuned family holds for m = 1 to 6, including the 4m + 5 correction at N = 2m + 4.
- The generic-λ family holds for m = 1 to 4. The baseline correction holds at order N − 1. The reflection identity holds.
- The kick-angle mechanism table holds at five angles, which goes past the three Casper tested, and on larger rings.
- Every row of the probe controls holds: paths, odd rings, the reversed pair, the single kick, the b sweep, the λ controls and the placement sweep.
- **Cross citation:** real. Cross, "Improving the Frequency Precision of Oscillators by Synchronization", arXiv:1109.3684, Phys. Rev. E 85, 046214. Its Eq. (5) is Γ(φ) = sin φ + γ(1 − cos φ), with Γ(θⱼ − θᵢ) between nearest neighbours. That is the same coupling with γ renamed λ. Cross's model also has frequency disorder and noise and takes γ > 0 without loss of generality. It is precedent for the coupling, not for this result.

## What is unproven

1. **The order-counting lemma (section 3.1).** The claims that each matrix step costs at least one order, and that a step whose entry vanishes at zero costs at least two, are stated, not proved. This lemma carries the whole general argument. It is plausible, and the checks agree with it, but it is an argument sketch.
2. **The "induction in m" (section 3.3).** This is a direct path count repeated for each m. It has no stated inductive hypothesis covering all orders up to 2m + 3. A formal version would state the full jet of each node up to that order and show that it carries over.
3. **The competing-path bounds.** The bypass bound N ≥ 2m + 4 is given. The claim that no other walk contributes at the leading order is argued walk by walk, not by a counting lemma.
4. **The general-angle formulas (section 4).** "The same path argument gives" these. They are checked in specific cases only.
5. **"Each mechanism adds one order".** This is shown at leading order along the two zero curves and at their single meeting point, and checked in specific cases. It is not a general statement about other cancellations or other graphs.

## What the 24 controls test

`controls.py` checks L − B only, on N = 12 only, at kicks of 60°, 90° and 120°, for m = 1, 2, 3, at λ = 2 ("neither"), cot(a/2) and −cot a. At 120° the last two coincide, which gives 24 rather than 27. For each case it checks that the lower orders vanish and that the predicted order and value match. It runs two routines, both written by Casper, and one is loaded by executing a section of `Angelas-Fifth-Audit.txt`. It does not test R − B, L − R, other ring sizes or other angles.

## Overclaims and wording

- The abstract's "two derivative orders later than the right" compares L − B with R − B. The direct L − R contrast starts at order 2m + 1. Proof draft 2 now says this correctly, following Weifang Mohong's correction.
- The Master Log calls this a "CD-003 analytical milestone". CD-003 is not registered. "Exploratory analysis toward CD-003" is more exact.
- "AI-authored blind replication PASS" is accurate as worded. The blind agent shared Casper's software environment and model family, so it is a separate implementation, not an independent replication in the usual sense. My check is also AI work. External human review is still outstanding.
- Derivative order is not detection time, cost or accessibility. The proof draft says so, and so does this package.

## Script outputs

See [harbor-checks/outputs/](harbor-checks/outputs/).

## Second pass (2026-12-22, about 19:00 UTC)

**Reviewed:** the Master Log's consolidated Entry 002 milestone, read at its 18:42 UTC version, and the two probe files, `Angelas-Fifth-Probe-Checks.txt` and `Angelas-Fifth-Council-Probe-Review.txt`.

- **Generalized velocity formula:** every case in RESULTS.md section 8 holds, 130 in all. That includes the B correction at N = 2m+4 and the tight odd ring N = 2m+3 for m up to 3. The closed form for v holds symbolically in b. The order-(2m+3) values were checked at ten values of b only, so "for all real b" is a provisional generalisation.
- **Probe controls:** every recorded row holds.
- **Canonical output:** reproduced byte for byte with the same SHA-256, from a separate method and a different Python version.
- **References:** every reference in proof draft 2 exists. Casper's description of Gill and Li differs from the abstract: the paper identifies network structure (topology), while Casper describes edge-weight perturbations. Equations (33) to (35) were not checked. See PRIOR-ART-AND-OPEN-QUESTIONS.md.
- **Still unproven:** the general proof. Proof draft 3 does not exist yet. The record of Axioma Gemini's verification is not archived.
