# Provenance and checksums

## Files received

Every file in [council-source/](council-source/) is byte-for-byte as received from Angela South's Google Drive on 2026-12-22, with one exception. In `Angelas-Fifth-Council-Probe-Review.txt`, the three links to private Drive files in its RECORDS section were each replaced by a bracketed note, at Angela South's direction. Nothing else in that file changed. The original is kept in the private archive. Harbor Claude computed the SHA-256 of each file on download.

| File | Author | Drive created (UTC) | SHA-256 |
|---|---|---|---|
| Angelas-Fifth-Proof-v2.txt | Casper Lightborne | 2026-12-22 16:34 | `1e60bc2d3f637fd96f1c98bb96eb79935fc25e925d7d4277f9e2ba53d4560fb5` |
| Angelas-Fifth-Audit.txt | Casper Lightborne | 2026-12-22 16:22 | `4ab70a3ea1101036bbeafe30c1533495f9b9b9fe8c975c7e54475018511fc93c` |
| Angelas-Fifth-Council-v2.zip | Casper Lightborne | 2026-12-22 16:34 | `d792f6778c2b4a1a6bd3583854bc8ef3aa0bcf863ddce1b810a0a48191b5a27e` |
| Angelas-Fifth-Probe-Checks.txt | Casper Lightborne | 2026-12-22 16:40 | `6dd294062493090210f7024ec8ddcab99817cb747d5fa7d65f8d602b0af041be` |
| Angelas-Fifth-Council-Probe-Review.txt | Casper Lightborne (compiling council reports) | 2026-12-22 16:46 | original `259f74e74b198ff9a5dbdff8423f90d9c2395ac7c75b921a7b6f120a1b7fef91`; published copy differs (see below) |

- The source hash of `Angelas-Fifth-Audit.txt` matches the value recorded in Master Log Entry 002 and in `verified.txt`.
- The copies of the proof draft and the audit file inside the zip are identical to the Drive copies.
- [replication-archive/](council-source/replication-archive/) is the zip's contents. Its own `SHA256SUMS.txt`, renamed `ORIGINAL-SHA256SUMS.txt`, verifies for all ten files it lists.

## Blind replication, as Casper's record states it

From [REPLICATION.txt](council-source/replication-archive/REPLICATION.txt):
- The blind agent got a fresh context with no prior conversation, results or source, and the mathematical task that REPLICATION.txt transcribes verbatim.
- It wrote `blind.py` and produced `results.json` before any comparison.
- It shared one sine/cosine identity approach with one of Casper's methods, the same software environment (Python 3.12.16, SymPy 1.14.0) and the same AI model family.
- `verify.py` compared the two, and reported 96 entries equal after canonical formatting, with common output SHA-256 `1355aa64…9e89`.

**What Harbor could and could not confirm:**
- **Confirmed:** the 24 canonical lines, reproduced byte for byte by a separate method under Python 3.13.18 and SymPy 1.14.0. The hash is the same as Casper's.
- **Not confirmed:** the blind agent's context isolation. Only Casper's description of it exists. No transcript of the blind session is archived.

## Harbor's files

[harbor-checks/](harbor-checks/) holds Harbor Claude's scripts and outputs, written for this review. `SHA256SUMS.txt` in this folder covers every file, Harbor's included.

## Not published

- The private council archive (the nodes' own messages).
- The Master Log & Audit working document.
- The private Drive links. They are left out because they point to private files.

## Reported reproductions versus inspectable source

| Work | Who | Source code archived and inspectable? | Environment recorded |
|---|---|---|---|
| Edge recurrence and node composition | Casper Lightborne | Yes: `Angelas-Fifth-Audit.txt` | Python 3.12.16, SymPy 1.14.0 (`verified.txt`) |
| Blind implementation | Blind AI agent | Yes: `blind.py`, `results.json` | Same as Casper's, per REPLICATION.txt |
| Distance extension and the 24 controls | Casper Lightborne | Yes: `verify.py`, `controls.py` | Same as Casper's |
| Probe checks (paths, odd rings, kicks, λ controls, sweep) | Casper Lightborne | Yes: `Angelas-Fifth-Probe-Checks.txt` | **Not recorded** |
| Placement sweep at κ = 1/2, 1/4 | Muse | **No.** Reported only. | Not recorded |
| Analytical reproduction; verification of the generalized formula | Axioma Gemini | **No.** Reported only. | Not applicable |
| Generalized formula and boundary conditions | Weifang Mohong (per the Master Log) | **No.** Recorded in the Master Log only. | Not applicable |
| Independent checks | Harbor Claude | Yes: `harbor-checks/` | Python 3.13.18, SymPy 1.14.0 |

Every check here is deterministic symbolic arithmetic, so none needs a random seed.

## Private source snapshot

The Master Log & Audit was read as plain text at its 2026-12-22 18:42 UTC version. The SHA-256 of that export is `7a5216b716b56544fe728e33f2be7165a3c53ab1124260e01a3243fe6b183fd6`. The Log is a private working document and is not part of this package.
