# CD-002 | Intervention geometry and winding

**Registered results · First execution · 17 December 2026**  
Crossing Dynamics · Principal investigator Angela South (Polaris Alcyone)  
Run 20261217T233211Z · CD-002 v1 with Amendments 01–03 and Analytical Addendum 01

**Both registered predictions were unsupported.** All 1,432 nonadjacent trials settled at synchronization. Both numerical resolutions agreed on every final classification. No unresolved trials, failed implementation checks, pending investigations or symmetry-enforced verification runs occurred.

## Registered decisions

| Prediction | Qualifying | Unresolved that could qualify | Decision |
|---|---:|---:|---|
| A verified nonzero uniform winding in B2, B3 or B4 while C synchronizes at the same signed displacement | 0 of 1,074 matched comparisons | 0 | Unsupported |
| A verified uniform winding of +2 or −2 in an eligible B trial | 0 of 258 eligible trials | 0 | Unsupported |

The primary comparison reuses each C result for three B comparisons. For the secondary prediction, the initial mathematical potential had to strictly exceed 10(1 − cos 72°) ≈ 6.909830. In each of B2, B3 and B4, 86 signed settings met this condition, with absolute displacements from 137° through 179°. The corresponding C trials were excluded from this denominator. These counts describe a deterministic grid.

## Outcomes by family

Each trial began at complete synchronization on a ten-oscillator homogeneous ring. The kick applied −d to node 0 and +d to the indicated partner. Signed d ran from −179° to +179° in one-degree increments, excluding zero. No reverse intervention was used.

| Family | Partner | Sync | +1 | −1 | Other settled | Unresolved | Nonzero winding |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 1 | 244 | 57 | 57 | 0 | 0 | 114/358 |
| B2 | 2 | 358 | 0 | 0 | 0 | 0 | 0/358 |
| B3 | 3 | 358 | 0 | 0 | 0 | 0 | 0/358 |
| B4 | 4 | 358 | 0 | 0 | 0 | 0 | 0/358 |
| C | 5 | 358 | 0 | 0 | 0 | 0 | 0/358 |

A was the adjacent benchmark. Every tested magnitude of 1°–122° settled at synchronization. The signed interval −179° through −123° settled at winding +1, and +123° through +179° at winding −1. This identifies 123° as the smallest successful magnitude tested for A. The continuous boundary remains undetermined. The smallest initial U observed among A trials reaching either signed twist was 4.0003045633 at |d| = 179°. The minimum setting and minimum initial U for synchronization in each family occurred at |d| = 1°.

Only B2, B3, B4 and C shared the same initial potential at every matched amplitude. The adjacent benchmark has a different potential function. Its contrast with those families does not isolate geometry at fixed potential. Within the matched nonadjacent set, there was no difference in settled destination across the tested separations.

## Timing and checks

Classical RK4 with fixed steps 0.05 and 0.025. Settlement was declared at the end of the first ten-unit grid window with maximum absolute velocity below 10⁻⁸, with a 500-unit limit. Final bond tolerance was 10⁻⁶ radians. Times below are declaration times in normalized units, across 358 settings in each row.

| Family | Median h=0.05 | Maximum h=0.05 | Median h=0.025 | Maximum h=0.025 |
|---|---:|---:|---:|---:|
| A | 52.800 | 72.450 | 52.775 | 72.425 |
| B2 | 53.150 | 56.850 | 53.150 | 56.825 |
| B3 | 54.050 | 57.300 | 54.025 | 57.300 |
| B4 | 54.350 | 57.500 | 54.325 | 57.500 |
| C | 54.600 | 57.750 | 54.575 | 57.725 |

- The shared zero control first settled at t = 10 on both grids. Maximum absolute wrapped bond difference remained exactly zero through t = 500 on each grid. Both checks passed.
- The finer grid reported the same declaration time in 872 trials and a time 0.025 earlier in 918, to numerical precision.
- All recorded maximum reflection errors were zero. Neither analytical restriction was violated. The latest nonadjacent settlement was 57.75, inside the pre-run bound of 279.01.
- A separate read-only checker reconstructed all 3,580 trial endpoints from saved phases and applied both decision rules. Largest recorded-endpoint speed recomputed was 4.55 × 10⁻¹⁰. Maximum corresponding bond discrepancy between grids was below 7.01 × 10⁻¹² rad.

The invariant-region argument was documented after preregistration and before simulation. Agreement with its predictions is a numerical consistency check. The saved data do not record the full phase trajectories and cannot independently establish the absence of every transient phase slip. The checker did not integrate the dynamics or constitute a separate replication.

## Execution and source provenance

One registered invocation in the ChatGPT workspace, 23:32:11–23:38:17 UTC on 17 December 2026, exit 0. Python 3.12.16, NumPy 2.3.5, Linux x86_64. 1,791 raw records include 1,790 trials and one shared control. Both step sizes were included in each record, for 3,582 integrations.

The investigator supplied the source in the CD-001 review ZIP, identified as commit c27809aa879d5fa77f4b8b92d654d9d2baf5f32a. Before launch, all five source files and five CD-002 protocol documents were compared byte-for-byte to that export and checked against its inventory. This workspace contained no Git checkout. The runner recorded git_commit as null and a Git metadata lookup error. The recorded source attribution relies on the export and its SHA-256 hashes. The source README retains the pre-run status as shipped.

Raw JSONL SHA-256  
`9d145f9ae4c7a84e7242c2528b44d9f7e4397446e3658dfa67e15ee420f064ec`

The review archive includes the original run, launch log, preflight, manifests, protocols, unmodified source, read-only review script, verification output, endpoint CSV and interactive viewer. No GitHub publication was made.
