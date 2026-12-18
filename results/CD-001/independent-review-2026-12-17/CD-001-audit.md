# CD-001 | Independent review of saved results

**17 December 2026 · Crossing Dynamics · Angela South (Polaris Alcyone)**  
**Reviewer** Casper Lightborne (ChatGPT) · Run 20261217T214107Z · CD-001 v1 and Amendment 01

**Decision confirmed.** The registered prediction was unsupported, with a contrary directional result. All nine comparisons favored intervention across the opposite ordinary bond (B). The review found no scoring discrepancy that changes this determination. It did find a timing qualification in the exploratory narrative.

This is a reanalysis of one existing run. The reviewer had seen the reported outcome. New Python code reconstructed the classifications from the saved phases. No supplied code ran, no dynamics were integrated, and CD-002 remains on hold. An independent numerical replication is still pending.

## Registered outcome

A spans the weak bond. B is diametrically opposite. Each location had 70 signed settings per network. A successful excursion required a settled nonzero outbound winding followed by synchronized return under the matched reverse displacement. The three sizes (12, 16 and 20) produced the same table individually.

| Weak coupling | A successes | B successes | A minus B |
|---|---:|---:|---:|
| 0.50 | 0/70 | 22/70 | −11/35 |
| 0.70 | 12/70 | 22/70 | −1/7 |
| 0.90 | 20/70 | 22/70 | −1/35 |

Section 10 required both a positive difference in at least 7 of 9 conditions and a mean difference of at least +0.10. There were **0 positive and 9 negative**. Across sizes, A scored 96/630 (15.24%) and B scored 198/630 (31.43%). The equal-weight mean was **−17/105, or −16.19 percentage points**. The mean fell 26.19 percentage points below the registered threshold. The settings form a deterministic grid, so these percentages describe coverage of that grid.

All 294 primary nonzero outbound trials returned under the matched reverse intervention. The 132 homogeneous nonzero outbound trials also returned. Conditional returnability at A for 0.50 is undefined because there were no qualifying outbound endpoints. A different amplitude or intervention location on return remains untested.

## Integrity and source review

| Check | Finding |
|---|---|
| Archive | 38 entries comprising 29 files and 9 directories. The inventory lists the 28 other files. |
| SHA-256 | 28/28 inventory entries, 5/5 original run and log entries, 3/3 exploratory entries matched. The archive matches the supplied eight-character prefix. |
| Grid | 1,260 primary trials, 420 homogeneous trials and 12 zero controls. No missing or duplicate settings. |
| Endpoint records | 4,236 across both step sizes, including controls and returns. All had finite phases, consistent winding, wrapped differences, synchronization flags, potentials and time-window metadata. |
| Settlement | Largest recomputed endpoint speed was 4.396 × 10⁻⁹, below 10⁻⁸. All reported windows span ten time units. |
| Controls | All 12 zero controls were flat at their stored endpoints at both step sizes. All 210 homogeneous A/B pairs matched after an index shift of N/2, with zero measured circular discrepancy. |
| Classification | No unresolved trials or step-size disagreements. Largest corresponding endpoint bond difference between grids was below 7.46 × 10⁻¹¹ rad. |

The independent checker used atan2(sin x, cos x) for endpoint angles, 2K sin²(x/2) for edge potentials, and direct neighbor sums for velocity. No settled endpoint was at the ±π branch cut. It recomputed the primary decision using fractions before comparing it with the packaged summary. The included source files cd001.py and cdsim/core.py implement the specified coupling, signs, classical RK4, grid-point settlement rule, per-step-size reversal at the end of the first qualifying window, and the two-part decision rule. The passing run does not exercise every failure-handling branch.

The successful launch log records a clean start and exit code 0. The earlier launch exited 127 because the timing utility was missing before Python started. Both logs and the environment identify commit c27809aa879d5fa77f4b8b92d654d9d2baf5f32a. The environment reports a dirty tree after startup. The supplied results record attributes this to an untracked Python cache and reports no tracked edits. The archive lacks a contemporaneous file-level Git status or diff to independently establish the cause. Retain that note. The archive checks establish internal consistency, not independent proof of which bytes ran.

## Exploratory checks and wording corrections

**Location and size.** B matched both homogeneous locations in all 1,260 amplitude-level comparisons of success, signed winding, return and resolution. A's successful absolute amplitudes were empty at 0.50, 150°–175° at 0.70, and 130°–175° at 0.90. B and the homogeneous controls succeeded at 125°–175°. Both signs are included in 5° increments. The signed outcomes matched across sizes. These results do not locate continuous thresholds. Equal winding can coexist with unequal bond angles. The maximum settled weak-bond angle was 64.61152° at N = 12 and coupling 0.50.

**Timing correction for the council.** The phrase “about one unit or less” summarizes differences between group medians. It does not bound individual matched pairs. On the 0.05 grid, among the 12 common signed amplitudes with |d| ≥ 150°, the largest difference between outbound A and B medians at the same N and coupling was 1.175 units. The largest return median gap was 0.35. Outbound ranges across successful amplitudes within groups ran from 1.60 to 3.55 units.

At coupling 0.70, |d| = 150° was A’s first successful grid amplitude. Both signs gave the same timing.

| N | A minus B, h = 0.05 | A minus B, h = 0.025 |
|---|---:|---:|
| 12 | 5.000 | 5.000 |
| 16 | 3.100 | 3.100 |
| 20 | 2.500 | 2.475 |

For N = 12 the qualifying windows began at 89.4 (A) and 84.4 (B) and ended at 99.4 and 94.4. Across 2,106 paired relaxations (including homogeneous trials, excluding zero controls), 1,082 window starts agreed and 1,024 were one fine step earlier on the fine grid. The stored times measure settlement. The files do not show when a phase slip occurred or how long a transient lasted. The 150° case is a useful candidate for future trajectory recording.

## Additional exploratory arithmetic

**Imposition versus settlement.** For |d| strictly between 90° and 180°, the central bond wraps once immediately upon displacement. The other two affected bonds remain within the principal interval. There were 612 such primary settings. Of those, 294 ended with the same signed nonzero winding and 318 ended synchronized. The ±90° branch-cut cases are excluded from this calculation only. All registered denominators remain intact.

| Coupling | A, nonzero at settlement / initially nonzero above 90° | B, same measure |
|---|---:|---:|
| 0.50 | 0/102 | 66/102 |
| 0.70 | 36/102 | 66/102 |
| 0.90 | 60/102 | 66/102 |

At 0.50, the kick imposed nonzero winding in all 102 of these A cases. None settled with a nonzero winding. Saying “no winding was ever initiated” would be incorrect. Matching initial and final winding also cannot establish uninterrupted retention.

**The journey home.** Applying the registered reverse displacement arithmetically to each saved pre-return endpoint gave winding zero immediately for every one of the 294 primary returns at both step sizes. None yet met the synchronization tolerance. Even the smallest maximum absolute bond angle across those 588 reconstructed states was 95.308°. All subsequently recorded return endpoints were synchronized. The reverse intervention also raised the weighted mathematical potential in all 588 cases, by 2.489 to 3.729 normalized units. The external kick can add potential while the unforced dynamics dissipate it. This calculation does not measure physical work or establish a universal return theorem.

## Scope and provenance

Final states allow reclassification, potential checks, reverse-kick arithmetic and verification of reported window endpoints. They cannot independently certify every intermediate velocity, the first qualifying window, or basin-crossing times. A separate numerical implementation would test those questions. These results concern this registered oscillator protocol only.

Archive SHA-256  
`bdf2531300a5d0cbb7399c8a75a0d1e13b45d8e323653888688eeda3ff9c42ef`

Raw JSONL SHA-256  
`66626956293ccfe651584abbffecea6c5165991967e92d2b0ad2f76135cca4ee`

The companion archive includes this report, audit.py and audit-results.json. To reproduce the read-only checks with Python 3.10 or newer, use the original ZIP as the argument. Verification here used Python 3.12.16.

```sh
python3 audit.py "CD-001-independent-review-package 2.zip" > rechecked.json
```
