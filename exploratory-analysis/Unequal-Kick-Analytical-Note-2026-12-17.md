# Analytical note: unequal kicks on the ten-oscillator ring (outside CD-001 and CD-002)

**Date** — 2026-12-17.

**Principal investigator** — Angela South aka Polaris Alcyone.

**Chronology** — Recorded on 2026-12-17, after the CD-001 and CD-002 registrations and their amendments, and before any CD-001 or CD-002 run.

**Status** — An analytical deduction recorded for possible future investigation. It is not part of CD-001 or CD-002, and it is not a registered prediction. No simulation has been run. It came from pre-run audits by Casper Lightborne and Axioma and was checked by hand by Harbor Claude.

## Setup

The ten-oscillator ring of CD-002 §3, starting from complete synchronization. Oscillator 0 is displaced by +179° and a second oscillator by −90°. The mean phase is then 8.9°, not zero, so these interventions fall outside every registered family. The initial potential is 2(1 − cos 179°) + 2(1 − cos 90°) ≈ 5.9997 in both cases below.

## Comparison at t = 0.03

| Second oscillator | Winding at t = 0.03 |
| --- | --- |
| 2 | +1 |
| 3 | 0 |

**Oscillators 0 and 2.** The difference θ₁ − θ₀ starts at −179° and its magnitude grows at 1 − 3 sin 1° ≈ 0.9476 rad per unit time. Every difference has a second derivative of at most 16 in magnitude, so by t = 0.03 it has grown by at least 0.9476 × 0.03 − 8 × 0.03² ≈ 0.02123 rad, more than the 0.01745 rad needed to pass 180°. The other near-critical difference, θ₀ − θ₉, starts shrinking and can grow by at most 0.00563 rad, and the ±90° and zero differences move by at most 0.12 rad. Exactly one difference passes 180°, so the wrapped winding is +1 at t = 0.03.

**Oscillators 0 and 3.** Both differences next to oscillator 0 start shrinking at 3 sin 1° ≈ 0.05236 rad per unit time, and by the same bound neither can grow by more than 0.00563 rad before t = 0.03. No difference passes 180°, so the winding is 0 at t = 0.03.

## What this does not show

The first case reaches nonzero winding transiently. Whether that winding persists or later disappears is unresolved. The second case shows only that no crossing happens by t = 0.03; it says nothing about later times.
