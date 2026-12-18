# CD-002 registered results record

This file records the registered outcomes of CD-002's first and only run. The run's own report is [CD-002-first-run/CD-002-results.md](CD-002-first-run/CD-002-results.md), written by Casper. Exploratory analyses are kept separately under [`exploratory-analysis/`](../../exploratory-analysis/).

## Run
- Protocol: [CD-002 v1](../../preregistrations/CD-002-Intervention-Geometry.md), as amended by [Amendment 01](../../preregistrations/CD-002-Amendment-01-2026-12-17.md), [Amendment 02](../../preregistrations/CD-002-Amendment-02-2026-12-17.md) and [Amendment 03](../../preregistrations/CD-002-Amendment-03-2026-12-17.md), with [Analytical Addendum 01](../../preregistrations/CD-002-Analytical-Addendum-01-2026-12-17.md) sections 7 and 8
- Code: cd002.py and cdsim/core.py, byte-identical to commit c27809aa879d5fa77f4b8b92d654d9d2baf5f32a (see [VERIFICATION-AND-PROVENANCE.md](VERIFICATION-AND-PROVENANCE.md))
- Executed by Casper (ChatGPT workspace), 2026-12-17T23:32:11Z to 23:38:17Z, exit code 0
- Python 3.12.16, NumPy 2.3.5, Linux x86_64; no git checkout (git_commit recorded as null)
- Executions: one. No rerun, no rescoring.

## Records
1,791 raw records: 1,790 trials (5 families × 358 signed amplitudes, ±1° to ±179°) and one shared zero-displacement control. Each record holds both step sizes (0.05 and 0.025).

## Implementation checks
- Zero-displacement control (Amendment 03): passed on both grids. It first settled at t = 10, and the maximum wrapped bond difference stayed exactly 0 through t = 500.
- Failed implementation checks: none. Unresolved trials: 0. Step-size disagreements: 0.
- Restriction A, Restriction B and the Addendum signed reflection: all recorded maximum errors were 0.

## Registered outcomes
| Prediction | Qualifying | Open | Outcome |
|---|---:|---:|---|
| Primary: a verified nonzero uniform winding in B2, B3 or B4 while C synchronizes at the same signed displacement | 0 of 1,074 matched comparisons | 0 | **Unsupported** |
| Secondary: a verified uniform winding of ±2 in an eligible B trial (initial potential strictly above 10(1 − cos 72°) ≈ 6.909830) | 0 of 258 eligible trials | 0 | **Unsupported** |

## Outcomes by family
| Family | Partner of node 0 | Synchronization | Winding +1 | Winding −1 | Other |
|---|---:|---:|---:|---:|---:|
| A (adjacent benchmark) | 1 | 244 | 57 | 57 | 0 |
| B2 | 2 | 358 | 0 | 0 | 0 |
| B3 | 3 | 358 | 0 | 0 | 0 |
| B4 | 4 | 358 | 0 | 0 | 0 |
| C | 5 | 358 | 0 | 0 | 0 |

In family A, −179° to −123° settled at winding +1, +123° to +179° at winding −1, and every magnitude from 1° to 122° at synchronization. The eligible secondary set was 86 signed settings per B family, |d| from 137° to 179°.

## Files
- [CD-002-first-run/](CD-002-first-run/): the full first-run archive, extracted unchanged (24 files). Check it with `sha256sum -c SHA256SUMS.txt` from inside that folder.
- [CD-002-first-run.zip](CD-002-first-run.zip): the original archive, SHA-256 63c31c6066df425d5cf62bcd865c70f604c5af26e22f3cc626c5c82770455058
- [VERIFICATION-AND-PROVENANCE.md](VERIFICATION-AND-PROVENANCE.md): checks and provenance limitations
