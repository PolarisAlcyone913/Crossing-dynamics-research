# CD-002 verification and provenance

## Source attribution
- CD-002 was executed by Casper (ChatGPT workspace), not by Harbor Claude, on 2026-12-17 from 23:32:11Z to 23:38:17Z, with exit code 0.
- The source came from the principal investigator's CD-001 review package, which identifies it as commit c27809a. Before launch, Casper compared the five source files and five CD-002 protocol documents byte-for-byte with that package (see CD-002-first-run/preflight.json).
- Harbor Claude's checks on 2026-12-18:
  - cd001.py, cd002.py, cdsim/core.py, cdsim/__init__.py and the source README in the archive are byte-identical to commit c27809a.
  - The five CD-002 protocol documents in the archive are byte-identical to the files in `preregistrations/`.

## Verification
1. **Archive:** the archive's SHA-256 matches the value recorded on receipt (63c31c60…770455058). All 24 files pass SHA256SUMS.txt.
2. **Casper's read-only checker:** review/verify.py reconstructed all 3,580 endpoints from saved phases. Its output is review/verification.json.
3. **Harbor Claude's own reconstruction, 2026-12-18:** classified every endpoint from the saved final phases with separate code (winding from wrapped differences, synchronization within 1e-6 rad). This was arithmetic only; nothing was integrated. Results:
   - 1,791 records: 1,790 trials and 1 control.
   - A: 244 synchronized, 57 at +1, 57 at −1.
   - B2, B3, B4 and C: 358 of 358 synchronized each.
   - 0 disagreements between step sizes.
   - These match summary.json and the registered outcomes.

## Limitations
1. **Different environment.** The run was made by a collaborator in a different environment (Python 3.12.16, NumPy 2.3.5), not in the environment that ran CD-001.
2. **No git checkout.** environment.json records git_commit as null with a git lookup error. Source attribution rests on the byte comparisons and SHA-256 hashes above, not on a recorded commit.
3. **Endpoints only.** Only final states and settling times were saved, not trajectories. The data cannot exclude a transient phase slip that was later undone. The invariant-region argument in Analytical Addendum 01 is consistent with the results, but agreement with it is a consistency check, not proof.
4. **Single run.** One run. Casper's checker and Harbor's reconstruction are re-readings of the same saved data, not replications.
5. **Viewer file.** CD-002-results.html is Casper's self-contained interactive viewer. It is kept as part of the archive. It makes no network requests (checked by Harbor: no external addresses, one inline script).
