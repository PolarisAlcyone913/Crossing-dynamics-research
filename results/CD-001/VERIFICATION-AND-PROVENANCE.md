# CD-001 verification and provenance

## Source attribution
- Executed by Harbor Claude (a Claude Code cloud session working for the principal investigator), with the principal investigator's authorization after a final static source review of commit c27809a.
- The run used a git checkout of the repository at c27809aa879d5fa77f4b8b92d654d9d2baf5f32a, recorded in environment.json.
- The two execution logs were written by the shell launcher, not by cd001.py. They record start time, commit, the number of changed files before launch (0), the command, and the exit code.

## Verification
- **Checksums:** the files in this folder match SHA256SUMS-run-20261217T214107Z.txt, which was taken right after the run.
- **Counts:** 1,692 records, matching the registered plan (1,260 primary, 420 homogeneous, 12 zero controls).
- **Read-only recount by Harbor Claude, 2026-12-17:** coverage per condition, 294 verified outbound transitions in the primary conditions (A: 96, B: 198), and 294 of 294 restored. All matched summary.json.
- **Independent audit by Casper (ChatGPT), 2026-12-17:** made from the CD-001 review package. It found the raw data consistent with the summary, 294 retained excursions, mean Δ = −17/105, and the contrary directional result confirmed. The report and audit kit are in [independent-review-2026-12-17/](independent-review-2026-12-17/), added on 2026-12-18 with Harbor Claude's re-run of its checks against the published files.

## Limitations
1. **Failed first launch.** A first launch at 2026-12-17T21:40:41Z failed before Python started, because the `/usr/bin/time` wrapper was not installed (exit 127). No integration ran. Its log is kept. The run that produced these results started at 21:41:07Z. This was not a rerun of the experiment.
2. **Dirty worktree flag.** environment.json records `git_worktree_dirty: true`. The launcher recorded 0 changed files immediately before launch. Afterwards the only untracked item seen was `experiments/cd_simulation/cdsim/__pycache__/`, which Python creates when it imports the code, and `git diff` was empty. The runner records only a yes/no flag, not the file list. So, as Casper noted, this cause cannot be independently verified from the saved files.
3. **Endpoints only.** Only final states and settling times were saved, not trajectories. Transient behaviour between the kick and settlement cannot be examined from these files.
4. **Single environment.** One run, in one environment (Python 3.13.18, NumPy 2.5.3). No independent re-execution has been made.
5. **Audit as re-run.** The archive Casper audited (SHA-256 bdf25313…) is kept with his review. His audit.py, run unchanged against it on 2026-12-18, reproduced his audit-results.json exactly. That confirms internal consistency of the saved files, not independent re-execution of the experiment.
