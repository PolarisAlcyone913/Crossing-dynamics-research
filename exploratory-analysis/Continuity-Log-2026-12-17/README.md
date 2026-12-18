# Continuity log: "Crossing Dynamics — As It Stands, December 17, 2026"

**Not a registered record.** This folder holds the continuity log Casper Lightborne (ChatGPT) prepared with Angela South aka Polaris Alcyone. It records where the program stood after CD-001 and CD-002 had each been run once and scored. The registered outcomes stay as recorded in [`results/CD-001/RESULTS-RECORD.md`](../../results/CD-001/RESULTS-RECORD.md) and [`results/CD-002/RESULTS-RECORD.md`](../../results/CD-002/RESULTS-RECORD.md). Where this log and those records differ, the results records govern.

## Two versions

| File | What it is | How it arrived |
|---|---|---|
| [`Crossing-Dynamics-As-It-Stands-2026-12-17.txt`](Crossing-Dynamics-As-It-Stands-2026-12-17.txt) | The full technical working log and council handoff | In Angela's `Harbor-CD-Supplement-2026-12-17.txt`, delivered 2026-12-18. Extracted without running code. Size (15,277 bytes) and SHA-256 (c8370c8b…85a) matched the supplement's manifest. |
| [`AS-IT-STANDS-2026-12-17-portable-council-version.txt`](AS-IT-STANDS-2026-12-17-portable-council-version.txt) | Casper's shorter "portable council version" | Pasted by Angela into her chat with Harbor Claude on 2026-12-18 at 00:50 UTC. The paste flattened its tables to one cell per line. They are left that way so the words are exactly what was received. |

Both versions are published unedited and credited to their authors. Both are dated 17 December 2026. In this repository's order they come after the CD-002 run and the [CD-002 exploratory review](../CD-002-Exploratory-Review-01-2026-12-17/). They come before the [post-experiment analysis record of 2026-12-18](../Post-Experiment-Analysis-2026-12-18/).

## How to read the sections

- **Registered outcomes:** full log sections 02 and 04, and portable sections 2 and 4. These restate the run records.
- **Pre-run analytical deduction:** the account of Analytical Addendum 01 in full log section 04 and portable section 4. It was made after registration and before the CD-002 run.
- **Exploratory observations and analysis:** full log sections 03, 05 and 06, and portable sections 3, 5 and 6. All were made after the runs.
- **Interpretation:** "the gate is in the relation", the portable version's section 8 table, the full log's section 08, and the closing synthesis.
- **Proposal, not registered and not run:** full log section 07 and portable section 7.
- **Open questions:** the full log's questions and portable section 9.

## Checks against this repository's files (Harbor Claude, 2026-12-18)

All checks used the saved run records and arithmetic only. Nothing was re-simulated.

**Matches the run records, in both versions**
- **CD-001:** the 0/12/20 and 22/22/22 coverage, 96/630 and 198/630, −17/105, 294/294 returns, the 132 homogeneous returns, and 1,692 records.
- **CD-002:** 114/358 for family A and 0/358 for the others, 0/1,074, 0/258, 1,791 records and 3,582 integrations.
- **Winding and reverse kicks:**
  - 612 immediate nonzero windings, of which 294 were retained and 318 synchronized.
  - All 588 reverse kicks were at winding 0 immediately, none was synchronized, and every one raised U, by 2.489409 to 3.729240.
  - The 1,176 flanking bonds ranged from 95.308389° to 157.943109°.
- **Potential and torque (full log):**
  - At family A with Kweak 0.70, U was 4.1105 at 140° (failed) and 4.0821 at 150° (succeeded).
  - The torque thresholds predict outward starts at 125° for 0.90, and at 140° and 145° for 0.70, all of which synchronized.
  - Across all CD-001 outbound integrations, 504 that ended at winding 0 started above the lowest starting potential of any that kept a nonzero winding.
- **Timing:**
  - The A − B differences at 150° were 5.000, 3.100 and 2.500, with 2.475 on the fine grid at N = 20.
  - The settlement-time table matches the h = 0.025 times.
  - The latest nonadjacent declaration was 57.75.
  - The Addendum 01 bound is below 279.01.
- **Near-180°:**
  - The growth rates and ln(2)/r estimates match.
  - All four 178° to 179° residuals are smaller than 0.025.
  - The narrowing from 164° to 179° is 0.225, of which the estimates account for 0.130.
  - B2's matching-sign estimate is 0.194.
  - See the [CD-002 exploratory review folder](../CD-002-Exploratory-Review-01-2026-12-17/) for the checker and appendix re-runs.
- **Unequal-kick lead (full log section 07):** winding +1 at t = 0.03 for k = 2, and 0 for k = 3. This matches the [pre-run unequal-kick note](../Unequal-Kick-Analytical-Note-2026-12-17.md).
- **"28 entries in the CD-001 review inventory":** reproduced on 2026-12-18 by running Casper's audit.py, unchanged, against the audited archive, which is kept with his [CD-001 review](../../results/CD-001/independent-review-2026-12-17/). The 23 CD-002 manifest entries pass.

**Wording notes (framing only; the authors' text is unchanged)**
- **"The same results occurred independently at network sizes 12, 16 and 20"** (portable version). All three sizes ran in one deterministic run, in one environment, with the same code, so this is a repeat across ring sizes, not independent replication. The full log's own wording is "held separately", and it states that signs and solver checks do not create independent replications.
- **"Even 252 B-family interventions exceeding the identified phase-slip saddle's potential returned to synchronization"** (portable version). The 252 covers families B2 to B4. Family C has a further 84 trials above the same saddle value, and all of them synchronized too.
- **"Zero winding guarantees synchronization — Contradicted"** (portable version). This refers to the state just after the reverse kick, which had winding 0 but was not yet synchronized. Every one of those cases later settled to synchronization.
