# CD-001 registered results record

This file records the registered outcome of CD-001's first and only run. Exploratory analyses are kept separately under [`exploratory-analysis/`](../../exploratory-analysis/).

## Run
- Protocol: [CD-001 v1](../../preregistrations/CD-001-Conditional-Accessibility.md) as amended by [CD-001 Amendment 01](../../preregistrations/CD-001-Amendment-01-2026-12-17.md)
- Code: commit c27809aa879d5fa77f4b8b92d654d9d2baf5f32a, reviewed before execution
- Command: `python3 -u experiments/cd_simulation/cd001.py --execute --output <run directory>`
- Started 2026-12-17T21:41:07Z, finished 2026-12-17T22:01:06Z, exit code 0
- Python 3.13.18, NumPy 2.5.3, Linux x86_64 ([environment.json](run-20261217T214107Z/environment.json))
- Executions: one. No rerun, no rescoring, no change to scoring.

## Records
1,692 raw records in [raw_trials.jsonl](run-20261217T214107Z/raw_trials.jsonl), as planned:
- 1,260 primary trials (N = 12, 16, 20; Kweak = 0.5, 0.7, 0.9; locations A and B; 70 amplitudes)
- 420 homogeneous-control trials
- 12 zero-displacement controls

## Implementation checks
- Zero-displacement controls: 12 of 12 remained synchronized
- Homogeneous-control comparison (A against B with an N/2 shift): no mismatches at N = 12, 16, 20
- Unresolved trials: 0. Step-size disagreements: 0.
- No condition was affected by a failed check.

## Registered primary outcome
- Determination: **unsupported**
- Contrary directional result: **true**
- Δ per condition (coverage A minus coverage B, exact fractions; best case equals worst case):

| Condition | Coverage A | Coverage B | Δ |
|---|---|---|---|
| N=12, Kweak=0.5 | 0/70 | 22/70 | −11/35 |
| N=12, Kweak=0.7 | 12/70 | 22/70 | −1/7 |
| N=12, Kweak=0.9 | 20/70 | 22/70 | −1/35 |
| N=16, Kweak=0.5 | 0/70 | 22/70 | −11/35 |
| N=16, Kweak=0.7 | 12/70 | 22/70 | −1/7 |
| N=16, Kweak=0.9 | 20/70 | 22/70 | −1/35 |
| N=20, Kweak=0.5 | 0/70 | 22/70 | −11/35 |
| N=20, Kweak=0.7 | 12/70 | 22/70 | −1/7 |
| N=20, Kweak=0.9 | 20/70 | 22/70 | −1/35 |

- Mean Δ: −17/105 (best case and worst case)

## Registered secondary outcomes (from [summary.json](run-20261217T214107Z/summary.json))
- Homogeneous rings: 22/70 at both locations for N = 12, 16, 20
- Accessible windings reached: −1 and +1 wherever coverage was nonzero
- Every verified nonzero outbound transition was restored on return (294 of 294 in the primary conditions)
- Conditional returnability is undefined where no outbound transition occurred (location A, Kweak 0.5)

## Files
- [run-20261217T214107Z/](run-20261217T214107Z/): environment.json, raw_trials.jsonl, summary.json, exactly as written by the run
- [logs/](logs/): the failed first launch (execution-20261217T214040Z.log) and the run (execution-20261217T214107Z.log)
- [SHA256SUMS-run-20261217T214107Z.txt](SHA256SUMS-run-20261217T214107Z.txt): checksums taken right after the run; check with `sha256sum -c` from this folder
- [VERIFICATION-AND-PROVENANCE.md](VERIFICATION-AND-PROVENANCE.md): checks, independent review and provenance limitations
