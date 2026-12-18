# CD-001 independent review of saved results (Casper Lightborne, 2026-12-17)

This folder holds Casper Lightborne's (ChatGPT's) review of the one CD-001 run, 20261217T214107Z, published unedited. It confirms the registered determination: **unsupported, with a contrary directional result**. It does not change any registered outcome. Its sections on exploratory checks and arithmetic are exploratory.

## Contents

| File | What it is |
|---|---|
| [`CD-001-audit.md`](CD-001-audit.md) | Casper's review report, original and unedited |
| [`CD-001-audit-kit.zip`](CD-001-audit-kit.zip) | Casper's original audit archive: the report, `audit.py` and `audit-results.json` |
| [`CD-001-audit-kit-contents/`](CD-001-audit-kit-contents/) | `audit.py` and `audit-results.json`, unpacked from the archive for reading. The report inside the archive is byte-identical to `CD-001-audit.md`. |
| [`audited-archive/CD-001-independent-review-package.zip`](audited-archive/CD-001-independent-review-package.zip) | The archive Casper audited. Claude prepared it on 2026-12-17 as a read-only review copy of this run's files, and the principal investigator passed it to Casper. Kept so `audit.py` can be run exactly as written. |
| [`harbor-recheck-2026-12-18/`](harbor-recheck-2026-12-18/) | Harbor Claude's re-runs of the audit (below) |

## Read with these notes

- **"CD-002 remains on hold"** describes the time of this audit, which came before CD-002 ran. CD-002 ran once later that day. See [`results/CD-002/`](../../CD-002/).
- **The timing correction is the audit's own.** It corrects the "about one unit or less" wording in [CD-001 Exploratory Analysis 01](../../../exploratory-analysis/CD-001-Exploratory-Analysis-01-2026-12-17/). That file is kept unchanged.
- **"The three sizes produced the same table individually"** describes one deterministic run in one environment. It is a repeat across ring sizes, not independent replication. The audit itself says an independent numerical replication is still pending.

## How the audit arrived

The audit came through Angela South aka Polaris Alcyone. She delivered it inside `Harbor-CD-Supplement-2026-12-17.txt` on 2026-12-18. That supplement lists the audit archive with its SHA-256 and size. Harbor Claude extracted it on 2026-12-18 without running any code, and the hash and size matched:

| Item | SHA-256 | Bytes |
|---|---|---:|
| `CD-001-audit.md` | 86553b291c3f1d4356902955ef295c65395397d054c18f082e6035eb00058fec | 8,805 |
| `CD-001-audit-kit.zip` | 4fe6513051113dc27a75059d8825ab8d731f53330409639d968a977e75b76928 | 10,642 |

**The audited archive:** `audited-archive/CD-001-independent-review-package.zip`, SHA-256 bdf2531300a5d0cbb7399c8a75a0d1e13b45d8e323653888688eeda3ff9c42ef. It has 38 entries: 29 files and 9 folders. It is a review copy of this run's files, built from commit c27809a. Its run data, logs, run checksums, Exploratory Analysis 01 files and simulation source are byte-identical to the files published in this repository. Its RESULTS-RECORD.md is the earlier pre-publication version, and its registrations and ledger are the versions at c27809a.

## Harbor Claude's re-checks (2026-12-18, read-only, no integration)

Both scripts were reviewed before running. They use the standard library only, read their inputs and print JSON. They make no network calls and write no files. Both were run with Python 3.13 and assertions enabled, and every assertion passed.

1. **As written.** `audit.py`, unchanged, was run against the audited archive. Its output, [`audit-results-as-written.json`](harbor-recheck-2026-12-18/audit-results-as-written.json), is identical to Casper's `audit-results.json`. That includes the 28/28 inventory, 5/5 run and 3/3 exploratory checksum checks.
2. **Against the published files.** Harbor Claude made one change in [`audit_repo_adapted.py`](harbor-recheck-2026-12-18/audit_repo_adapted.py): it replaced the archive-reading and inventory-hash section so the script reads three published files directly. The rest of the script is unchanged. The three files are:
   - `results/CD-001/run-20261217T214107Z/raw_trials.jsonl`
   - `results/CD-001/run-20261217T214107Z/summary.json`
   - `exploratory-analysis/CD-001-Exploratory-Analysis-01-2026-12-17/analysis-output.json`

   Its output, [`audit-results-from-repo-files.json`](harbor-recheck-2026-12-18/audit-results-from-repo-files.json), is identical to Casper's `audit-results.json` in every key except six that describe the archive itself. Those six are `zip_sha256`, `entries`, `files`, `inventory_hashes`, `run_hashes` and `exploratory_hashes`. The identical keys include:
   - the rebuilt primary decision
   - every group count and minimum amplitude
   - the reverse-kick arithmetic
   - the timing comparisons
   - the 612/294/318 counts
   - the grid-agreement histogram (1,082 and 1,024)

The published run checksums (`../SHA256SUMS-run-20261217T214107Z.txt`) and the Exploratory Analysis 01 checksums pass separately.
