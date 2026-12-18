# CD-002 first-run archive

Start with CD-002-results.md. Open CD-002-results.html locally in a browser to select signed kick amplitudes. It reads embedded results without contacting a server. It shows a static summary when scripts are disabled.

- run/ contains untouched outputs. execution.log and preflight.json record launch and provenance.
- ORIGINAL-SHA256SUMS.txt was produced immediately after exit. SHA256SUMS.txt covers every archive file except itself. input-inventory.txt is the full historical input manifest, including CD-001 items outside this package. The mapping of the ten imported files is in preflight.json.
- registrations/ contains v1 and all CD-002 amendments and the pre-run analytical addendum. source/ preserves the original files.
- review/verify.py checks hashes, endpoint arithmetic, grid completeness, control metadata, classifications and verdicts. Its output is review/verification.json. The time arrays give minimum, median and maximum declaration times. review/endpoints.csv contains one row per nonzero trial.
- To review without simulating, run the following from the archive root using Python 3.10+ with assertions enabled.

```sh
sha256sum --check SHA256SUMS.txt
python3 -B review/verify.py
```

For an independent audit, reconstruct classifications from the saved phases in run/raw_trials.jsonl before consulting the summary. No new integration or source changes are needed.
