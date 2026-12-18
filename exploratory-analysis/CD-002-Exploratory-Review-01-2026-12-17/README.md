# CD-002 exploratory review and near-180° note (2026-12-17, not registered)

**Exploratory only.** Everything in this folder came after the one CD-002 run (20261217T233211Z). None of it changes the registered outcome: primary unsupported (0/1,074) and secondary unsupported (0/258). See [`results/CD-002/RESULTS-RECORD.md`](../../results/CD-002/RESULTS-RECORD.md). No numerical integration was done for any of it.

## Contents and status

| File | Author and date | Status |
|---|---|---|
| [`CD-002-near-180.txt`](CD-002-near-180.txt) | Casper Lightborne (ChatGPT), 2026-12-17 | **Original**, unedited. Exploratory council note on near-180° departure. |
| [`CD-002-Exploratory-Review-01.md`](CD-002-Exploratory-Review-01.md) | Header: Angela South (Polaris Alcyone) and Casper Lightborne, 17 December 2026 | **Reconstruction.** A new rendering of the earlier chat review, made from the saved records with later council corrections folded in. It is not a verbatim historical transcript, as its own provenance note says. |
| [`CD-002-R-and-U.md`](CD-002-R-and-U.md) | Header: Angela South (Polaris Alcyone), 17 December 2026 | New. Definition of R and the derivation of U = 20(1 − R) immediately after the kick, with its limits. |
| [`check-cd002-review.py`](check-cd002-review.py) | From Angela's supplement, prepared with Casper Lightborne | New. Read-only checker using the standard library only. |
| [`CD-002-settling-times.csv`](CD-002-settling-times.csv) | Same | New. Declaration times for every magnitude and family, both grids. |
| [`harbor-recheck-2026-12-18/`](harbor-recheck-2026-12-18/) | Harbor Claude, 2026-12-18 | Re-run of the near-180° appendix (below) |

All five supplied files came in `Harbor-CD-Supplement-2026-12-17.txt`, which Angela delivered on 2026-12-18. Harbor Claude extracted them without running code. Each one's size and SHA-256 matched the supplement's manifest.

## Read with these notes

- **Restricted to the signed reflection.** The near-180° rates (2.45149, 2.67886, 2.75574 and 2.77016 for B2, B3, B4 and C) are the leading rates that the registered opposite-sign kick can excite. That kick keeps the antisymmetry xⱼ = −x₍ₖ₋ⱼ₎. The larger rates (3.56968, 2.89916, 2.80622 and 2.79129) belong to the other symmetry class, which a matching-sign kick would excite. No matching-sign kick was registered or run.
- **Exit delays were not measured.** The records hold settlement times, not departure times. ln(2)/r is the expected added time per halving of the distance to 180°, under the assumption that the rest of the journey changes little. That assumption is open.
- **The ladder was chosen after the results were seen.** The comparison in the near-180° note was picked after inspecting the run, as the note itself says.
- **"Neither count includes C."** In Review 01, the 258 and 252 counts cover B2 to B4, matching the registered secondary. Family C has a further 86 trials above the registered threshold and 84 above the one-bond saddle. All of them synchronized.

## Harbor Claude's checks (2026-12-18, read-only)

Input: `results/CD-002/CD-002-first-run/run/raw_trials.jsonl`, SHA-256 9d145f9a…064ec, as both documents name.

- **Checker:** reviewed first (standard library only; reads the file, writes CSV to standard output, no network or file writes). Run with `python3 -I -B check-cd002-review.py raw_trials.jsonl` under Python 3.13.18. Every assertion passed, including:
  - the U = 20(1 − R) identity to within 1e−12 for every nonadjacent trial
  - the 258 and 252 counts
  - the strict ordering at all 179 magnitudes on both grids
  - the four 1° times from the linear formula
  - the single C-minus-B4 exception at 179°

  Its output is **byte-identical** to `CD-002-settling-times.csv`.
- **Near-180° appendix:** the Python appendix of `CD-002-near-180.txt`, copied verbatim to [`cd2edge-from-near-180-appendix.py`](harbor-recheck-2026-12-18/cd2edge-from-near-180-appendix.py). It does linear algebra at a fixed state and reads stored step counts. It does not integrate the dynamics. It was run with NumPy 2.5.3. Its output, [`cd2edge-output.txt`](harbor-recheck-2026-12-18/cd2edge-output.txt), reproduces every rate, projection, estimate and observed increase in the note's table.
- **By hand:**
  - R(0⁺) at 123° is 0.691072, and at 179° the two signs give 0.60003046 and 0.60004061.
  - R_same² − R_opposite² = sin²(d)/25.
  - The 1° threshold times are 31.18645, 32.15418, 32.44628 and 32.70903.
  - The linear C-minus-B4 spacing is 0.262755. On the fine grid it is 0.250 at 91 magnitudes, 0.275 at 87, and 0.225 at 179°.
  - The C-minus-B2 gap narrows by 0.225 from 164° to 179°, and four times the difference in the estimates is 0.130.

  All agree with the documents. Harbor Claude's own derivation of U = 20(1 − R) in the [2026-12-18 record](../Post-Experiment-Analysis-2026-12-18/POST-EXPERIMENT-ANALYSIS.md) reaches the same result.
