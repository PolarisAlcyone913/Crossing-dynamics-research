# CD-001 exploratory analysis 01 (2026-12-17)

**Exploratory. Not registered.** Nothing here changes the registered CD-001 outcome in [results/CD-001/RESULTS-RECORD.md](../../results/CD-001/RESULTS-RECORD.md).

The files are published as written on 2026-12-17, without edits:
- **[EXPLORATORY-NOTES.md](EXPLORATORY-NOTES.md):** Casper's first observations on the results, with counts checked by Harbor Claude.
- **[EXPLORATORY-ANALYSIS-01.md](EXPLORATORY-ANALYSIS-01.md):** Harbor Claude's read-only analysis, made at the principal investigator's request. It covers:
  - location B against the homogeneous rings
  - nesting at A
  - settling times
  - consistency across network sizes
  - step sizes
  - checks of Axioma's analysis
- **[cd001_explore01.py](cd001_explore01.py) and [analysis-output.json](analysis-output.json):** the script that produced the analysis, and its full output. The script reads `results/CD-001/run-20261217T214107Z/raw_trials.jsonl` and integrates nothing.
- **[SHA256SUMS.txt](SHA256SUMS.txt):** checksums for the analysis files, as written on 2026-12-17.

Two things about reading the 2026-12-17 files:
- **Paths:** their file paths refer to the private review package. The same files are in `results/CD-001/`.
- **A later correction:** section 3 says matched settling times at A and B "differed by about one time unit or less" at the same Kweak. That holds for medians only. Single matched trials differ by up to 5.00 time units. See the correction in [Post-Experiment-Analysis-2026-12-18](../Post-Experiment-Analysis-2026-12-18/POST-EXPERIMENT-ANALYSIS.md#3-cd-001-transition-bands-and-timing-corrections).
