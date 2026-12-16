<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v0.5.0 — Messenger extension: 4/6 PASS (primary)

Metaphor metaphysics, respectful boundary: a messenger is modelled as an
external input agent to a common-mode empire membrane. **No proof claim
about Jesus, any religion, or real history. Faith is outside
measurement; the toy neither confirms nor refutes any faith claim.**
The shape rhymes; the rhyme is measurable, the meaning is not ours to
measure.

Primary seeds 1401-1464, robustness 1501-1564. Prereg frozen first.

| Claim | Verdict | Numbers (primary / robustness) |
|---|---|---|
| M1 scattered beats capital | **FAIL** | scatter 0.303 vs capital 0.160, diff 0.143 < 0.20 bar; robustness diff 0.219 would pass — seed-sensitive, FAIL kept |
| M2 word nothing, triad ignites | PASS | word 0.086 = baseline 0.086 exactly; triad 1.000 / 1.000 |
| M3 threshold event sharp | PASS | sweep 0.14->0.16: 0.324->1.000, jump 0.676 / 0.723 |
| M4 holographic recreation | **FAIL** | holo+knowing RMSE 0.037 (<0.20 ok) but local 0.047 and holo+unaware 0.186, both under 0.40 bars |
| M5 diaspora spread | PASS | B final 0.996 / 1.000 with migration; 0.000 without |
| M6 every-unit anchor | PASS | minority err 0.900 vs every-unit floor 0.200 |

## FAIL analysis (kept, no bar moved)
- M1: scattered nucleation still beats capital concentration in both
  seed sets, but the margin is seed-sensitive at dose 16 (0.143 vs
  0.219). Direction replicates, frozen magnitude does not.
- M4: design flaw disclosed — pattern is unit-norm in dim 32, so
  coordinate RMS is ~0.177 and a 0.40 RMSE bar is near-unreachable;
  also local encoding had 8 carriers per coordinate, so 75%
  destruction still covered every coordinate. Ordering still holds
  (knowing 0.037 < local 0.047 < unaware 0.186) but far weaker than
  v0.4.0's architecture (0.090 vs 0.700/0.507). Redundancy depth, not
  holography alone, decides persecution survival in this variant.

## Metaphor reading (not a claim)
Word alone changes nothing; word + discernment + actuation ignites.
Seeds scattered among villages outperform a push on the capital.
Below threshold, islands; above it, an event. Diaspora carries the
pattern across isolation. An anchor in every unit heals what a trusted
minority cannot. Collaboration instead of collapse.

Classical toy only. Measured. Not claimed.
