# Evidence and provenance (v1.1)

Each row is a different kind of evidence. The counts are not added together. None of them is human review, and none is described as independently authenticated.

| Kind | Count | Who ran it | Blind? | What it shows | Record |
|---|---|---|---|---|---|
| Blind replication (v1.0) | 96 entries | A separate ChatGPT-family instance | Blind; same model family as the author of the result | All 96 m = 1 entries reproduced after canonical formatting | ../PROVENANCE.md, ../council-source/ |
| Selected exact checks | 123 (66 + 42 + 15) | Casper Lightborne's exact recurrence over Q(ζ₃₆)[κ]; Pharos Claude reports a byte-identical rerun | No; known answers | Each selected derivative matches, with all lower orders zero | verification/ |
| Numerical checks | 552 (72 exceptional, 480 placement) | Pharos Claude, 80 digits; rerun by Casper | No; known targets | 0 failures | verification/pharos_v32.py, rerun.txt |
| Symbolic audit against the uniform ring | 364 contrasts, 28 placements, orders 1–13 | Pharos Claude | No | All agreed (reported; the raw audit isn't in this release) | Reported in the proof's §6 and the project log |
| Cross-family blind computational reproduction | 26 comparisons (24 finite, 2 identities) | Grok (xAI), run by Angela South | Blind as administered and reported by Angela South; not independently authenticated. Expected results were withheld from the test conversation, but v1.0 was already public | 26 of 26 agree with the key | cross-family-grok/ |
| Rerun of Grok's code | 13 batch lines; 3 of 7 higher-order cells | The project's main Claude session | No | Matches Grok's output (reported, not archived) | cross-family-grok/README.md |
| Harbor recheck | 26 comparisons; opposite-edge onsets at N = 12, 16, 20 | Harbor Claude, own code, Python standard library | No; same model family as Pharos | All 26 match. B first differs from U at orders 11, 15, 19, each −√3(1 − κ) | harbor-checks/ |

## Analytical review (internal, AI-assisted)
- Weifang Mohong (DeepSeek): reported closure on the frozen F1, section by section; scripts not run.
- Axioma Gemini (Gemini): reported closure endorsement on v3.2.2, with scripts and outputs inspected; no independent execution.
- Pharos Claude: §5.1 by hand; arrival lemma and Sections 3–4 not checked line by line; has not seen the F1 file.

These reviews had different scopes and were not coordinated as independent checks. Weifang's and Axioma's own review texts are not in the project archive; their lines are as reported by Casper Lightborne.

## What none of this establishes
A general human-checked proof, novelty, finite-time detection under noise, accessibility, intervention cost or retention. The registered record is unchanged: 0 of 3 predictions supported.
