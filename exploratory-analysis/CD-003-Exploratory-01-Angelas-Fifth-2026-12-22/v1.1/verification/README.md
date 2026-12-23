# Verification scripts and recorded output

These are the scripts and outputs from the frozen Proof v3.2.2-F1 archive, unchanged.

| Script | Expected output | Rows | What it checks |
|---|---|---|---|
| verify.py | verification.txt | 66 | Selected exact derivatives against known targets, exact arithmetic over Q(ζ₃₆)[κ] |
| verify_boundaries.py | boundary-checks.txt | 42 | Boundary and control cases |
| verify_exceptions.py | exceptions.txt | 15 | B against U at N = 4, 6, 8, 10, 12 at the three exceptional angles |
| pharos_v32.py | rerun.txt | 552 numerical checks, 0 failures | Pharos Claude's separate 80-digit implementation (mpmath 1.3.0, seed 7) |

**How to rerun.** Use Python 3.12 with SymPy 1.14.0 and assertions enabled (don't use -O). Run each script in this folder and compare its standard output with the file named above. pharos_v32.py also needs mpmath.

**Who has run them.** Casper Lightborne wrote and ran the three exact scripts. Pharos Claude reports rerunning them with byte-identical output. Casper reran pharos_v32.py and recorded rerun.txt. Harbor Claude has not rerun them for v1.1.

**What they are.** Selected known-answer checks. They all use one deterministic recurrence, so no seed is needed. They are not blind and don't prove the general theorem. The argument for arbitrary distance is in the proof. The 552 count is 72 exceptional cases plus 480 placement comparisons. pharos_v32.py's every-node diagnostics, which compare orders 0 to 18 at N = 4, 8, 12, are outside the 552.
