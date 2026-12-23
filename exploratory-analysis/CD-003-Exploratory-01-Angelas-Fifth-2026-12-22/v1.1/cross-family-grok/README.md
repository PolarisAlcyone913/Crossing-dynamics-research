# Cross-family blind computational reproduction: Grok (xAI)

## What was asked
Grok was given the protocol in blind-prompt.txt: 26 comparisons (13 cases, left and right), with the answers withheld. For each, it had to find the first derivative order at which the measured gap differs from the opposite-edge baseline B, and the signed value at that order.

## How it was run
Angela South ran the test herself in a new Grok thread. The only other message in that thread was Casper Lightborne's request, after Grok's first answer, for the Python source; it gave no targets. The expected results were withheld from Grok's test conversation, although v1.0, which states them, was already public on GitHub a few hours before the test. Grok reported no prior exposure and no external retrieval during the test. Grok's isolation is therefore **attested by the participant who ran it, not independently authenticated**. Grok reported local execution with Python and SymPy and no web search, retrieval or memory use. Its model version and settings are not verified. Grok had participated briefly in earlier project work but had been largely inactive for several months.

## What came back
- **All 26 agree** with the protocol's answer key and with Harbor Claude's independent exact recomputation ([scorecard-from-grok-output.csv](scorecard-from-grok-output.csv); [../harbor-checks/outputs/grok-vs-harbor-comparison.txt](../harbor-checks/outputs/grok-vs-harbor-comparison.txt)).
- Grok's first batch, run to derivative order 10, computed 17 of the 24 non-identity cases. Grok then reran the other 7, which need orders 11 and 13, with the same function at higher order. Its labels on two of those runs ("L should be 11", "should be zero identity") were written before the runs, by extending its own earlier results.
- The two identity cases (N = 12, m = 5, where both placements coincide with B) rest on Grok's correct argument that the edges are the same edge. Its runs checked them only to orders 10 and 5.

## What is in grok-code-as-transcribed/
Grok's script (optimized_analyze.py), the first batch's output (results_order10.txt), and the follow-up commands and outputs. These are **transcriptions of Grok's replies as Angela South received them**, not files exported from Grok's sandbox. Grok describes them as the originals; the project does not hold Grok's own files. The script defines main() twice; Python uses the second, which is the 13-case batch.

## Reruns of Grok's code (non-blind)
The project's main Claude session (Harbor, in Angela South's main channel) reports rerunning the transcribed script with SymPy 1.14: the full order-10 batch reproduced all 13 output lines, and higher-order reruns reproduced N = 12, m = 4 (left) and N = 16, m = 5 (both sides). Its rerun files were not kept, so this is reported, not archived. The N = 16, m = 4; N = 20, m = 4; and N = 20, m = 5 follow-ups have not been rerun by anyone else.

## How to read this
This is cross-family answer agreement on a fixed protocol, with Grok's code available for inspection. It is not an independent human check, and its blind condition rests on Angela South's account. The scoring-key document isn't included; its expected values appear in the scorecard.
