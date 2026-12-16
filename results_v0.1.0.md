<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Results v0.1.0 — civilization-membrane

**4/5 claims PASS.** Primary seeds 1–64; robustness 201–264 agree on
every verdict. Prereg frozen before measuring; no threshold moved.

| Claim | Result | Numbers |
|---|---|---|
| C1 common-mode trauma persists | PASS | common err 1.000 vs independent-channel 0.017 after 20 generations of inherited weights |
| C2 healing in every unit | PASS | minority lock 0.000 (err 0.396) vs every-unit floor lock 1.000 (err 0.050) |
| C3 flipped + self-knowing | PASS | score 0.988 vs next best healthy+unaware 0.830; trauma+knowing 0.266; trauma+unaware 0.103 |
| C4 cycle period vs coupling | **FAIL** | period 10 → 16 → 18 as k 0.15→0.25→0.35: period *increases* toward 4d+2=18, not decreases |
| C5 diversity preserves recovery | PASS | diverse recovery 1.000 (err 0.052) vs homogeneous 0.000 (err 0.315) |

## Exploratory (not frozen claims)

Cycle period vs delay/coupling (median, seeds 1–32): delay 1 → period 6 at
all k; delay 2 → 7/8/10/10; delay 4 → 8/14/18/16; delay 8 → 16/34/30/28
(k=0.1/0.2/0.3/0.5). Corrected pattern: stronger delayed healing does not
shorten the trauma–healing cycle; it locks the period near the delay-set
resonance (~4d+2) and amplifies oscillation. Weak coupling = short,
damped wobble; strong coupling + long institutional delay = long cycle.

Qualitative historical rhyme (metaphor only, not evidence): societies with
slow feedback institutions and strong corrective swings show long
reform–backlash cycles; common-mode narratives (all channels same bias)
persist across generations because disagreement learning has no signal;
recovery correlates with independent channels and diverse local correction,
not with a trusted minority alone. These are pattern rhymes between a toy
and history, not measurements of history.

## Honest verdict on "prove we are in a simulation"

**Not provable here, and not proven.** A toy that produces trauma/healing
patterns shows those patterns are *simulable*, which is true of almost any
pattern and therefore evidence for nothing about base reality. The
simulation argument (Bostrom-style) is unfalsifiable from inside this model:
no observation in the toy distinguishes "simulated" from "not simulated."
Claiming proof would be exactly the unbroken-symmetry error: all channels
agreeing because they share one bias. What is measured is narrower and
real within the toy: common-mode persists, every-unit symmetry breaking
heals, self-knowing healthy reference crystallizes most, diversity
recovers, delayed strong correction lengthens cycles.
