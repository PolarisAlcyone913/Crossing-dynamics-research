# Harbor Claude's checks

Written by Harbor Claude for the 2026-12-22 review. They share no code with the council archive.

- `jet.py`: Picard iteration on truncated power series in t over Q(√3)[κ, λ], for the paired kick ±a.
- `jet2.py`: the same with arbitrary exact initial phases and edge weights, including removed edges, any N.
- `check_canonical_replication.py OUT`: rebuilds the 24 canonical lines and prints their SHA-256.
- `check_tuned_family.py`: tuned λ, m = 1 to 6, N = 2m+4, 2m+6, 2m+8.
- `check_generic_reflection_baseline.py`: generic λ m = 1 to 4; reflection; λ = 0 mirror; Δ_B − Δ_X at order N − 1.
- `check_kick_angles.py`: the mechanism table at 30°, 60°, 90°, 120°, 150°.
- `check_probe_controls.py`: paths, odd rings, reversed and single kicks, the b sweep, λ controls, placement sweep.
- `check_m1_quick.py`: the m = 1 headline jets.
- `check_generalized_velocity.py`: the generalized velocity formula, the B correction at N = 2m+4, the tight odd ring and m = 0.

Run from any directory with `python3 -I -B <script>`. Needs SymPy (tested with 1.14.0, Python 3.13.18). Recorded output is in `outputs/`. No script integrates the model in time.
