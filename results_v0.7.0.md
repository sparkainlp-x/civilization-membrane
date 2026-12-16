<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v0.7.0 — leader as common-mode noise: 5/8 PASS

Prereg frozen first (`prereg_v0.7.0.md`). Primary seeds 1801-1864,
robustness 1901-1964 agree on every verdict. Scenario label as Jean
requested; model is a generic charismatic polarizing leader archetype —
**no claim about any real person, party, electorate, or country, no
partisan claim, no real-world prediction.** Classical toy, metaphor.

| Claim | Verdict | Numbers (primary / robustness) |
|---|---|---|
| L1 amplitude dose | FAIL kept | err A=1.0 0.842/0.878 vs A=0.3 0.212/0.216 (diff 0.63, dose sub-bar passes) but A=0 baseline err 0.400/0.381, not < 0.15 |
| L2 correlation equal power | PASS | late mean-fluctuation RMS rho=0.95 vs 0.30 ratio 1.82 / 1.77 (>= 1.4) |
| L3 self-knowing resistance | PASS | err q=0/0.10/0.22/0.40: 1.065/0.842/0.788/0.641 ; 0.969/0.878/0.753/0.618 (q=0.40 is 0.60/0.64 of q=0) |
| L4 conformity locks | PASS | std(x) c=0.20 0.122 vs c=0 0.205; knowing err 0.483 vs 0.310 (0.519 vs 0.313) — more ordered, knowing carriers dragged wrong |
| L5 fact-check vs observer | PASS | calibrator err 0.577/0.602 vs observer-only 0.842/0.878 (ratio 0.69) |
| L6 barrier + diaspora | FAIL kept | barrier err_B 0.688/0.746 vs err_A 0.807/0.819 (ratio 0.85/0.91, not < 0.50); diaspora overall 0.755 vs 0.740 primary (worse), 0.776 vs 0.793 robustness (better) — inconsistent |
| L7 delay cycle | PASS | late RMS delayed d=4 2.30 vs immediate 0.162 (14x); dominant period 13.6 both sets, in [12,26] (floor 4d+2=18; saturated limit cycle runs faster) |
| L8 hysteresis | FAIL kept | persistence 30 steps after switch-off q=0.10: 0.945/0.850 (> 0.35 sub-bar passes); q=0.40: 0.405/0.456, not < 0.20 |

## Why the FAILs fail (mechanism, disclosed)

- **L1:** removing the leader target (A=0) does not remove the
  correlated noise (rho=0.9 stays). With only q=0.10 anchor restoring
  the population mean, common-mode noise random-walks the whole
  membrane to err ~0.40. Dose-response itself is large (0.63).
  Lesson in-toy: a quiet leader in a still-correlated information
  environment is not a healthy baseline.
- **L6:** barrier cuts leader penetration into region B by 90%, but
  conformity + independent-channel terms pull everyone toward the
  *global* mean, which region A dominates. Social coupling leaks
  across the barrier; penetration barriers alone do not isolate.
  Diaspora anchoring (4 carriers/step) is too weak/inconsistent at
  this dose to sign the effect.
- **L8:** direction holds (persistence 0.95 -> 0.41 as q rises) but
  decay is slower than the frozen bar: knowing carriers sit at lower
  x, so their anchor drag on the mean is weaker than q*k suggests,
  and common noise keeps re-exciting the mean.

## Exploratory sweep (labelled exploratory)

err over A x rho x q: A=1.0 dominates (0.84-0.88 at q=0.10,
0.62-0.64 at q=0.40, rho barely matters for final err — rho moves
fluctuation, L2, not level); A=0.3 err 0.21-0.24 at q=0.10,
0.16-0.19 at q=0.40. Self-knowing fraction and amplitude set the
level; correlation sets the volatility.

Law in one line: a charismatic polarizing broadcast is common-mode
noise with attention capture — amplitude sets error level, correlation
sets volatility that does not average out, conformity makes it
perfectly ordered and perfectly wrong (dragging even knowing
carriers), fact-check calibration cuts error ~31% while observation
alone cuts nothing, delayed correction oscillates, barriers leak
through social coupling, and internalized error persists after
switch-off unless self-knowing mass is high.

Classical toy only. Measured. Not claimed.
