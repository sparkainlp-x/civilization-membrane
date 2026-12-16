<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Preregistration v0.1.0 — civilization-membrane (frozen before measuring)

Classical toy simulation only. Metaphor. No claim about real history,
consciousness, trauma in real people, or whether reality is a simulation.
The simulation argument is unfalsifiable in this toy and is NOT tested here.

Population N=128 agents, 64 paired seeds (primary 1-64, robustness 201-264).
Healthy pattern = 0. Trauma = bias B=1.0 unless stated.

## Claims

- **C1 Common-mode trauma persists across generations.** With all 3 cultural
  channels carrying the same bias B (common-mode), inherited channel weights
  across 20 generations leave final mean |error| >= 0.80. With only 1 of 3
  channels corrupted (independent channels exist), final mean |error| <= 0.20.
- **C2 Healing requires symmetry breaking in every unit.** At full shared
  correction (rho=1), a trusted minority (25% anchored, rest shared) gives
  lock rate (mean |error| < 0.20) <= 0.10, while an anchor floor f=0.08 in
  *every* unit's update gives lock rate >= 0.80.
- **C3 Flipped + self-knowing reference most crystallized.** Four conditions
  (reference carries healthy vs trauma pattern x self-knowing bias-subtraction
  on/off), population starting at trauma pattern. Crystallization score =
  coherence (1 - sd/ (1+sd)) minus mean |error|. Flipped-to-healthy +
  self-knowing scores highest, by >= 0.10 over the next best condition.
- **C4 Trauma-healing cycle period vs coupling.** Delayed healing feedback
  (delay d=4) after a trauma impulse oscillates; measured period (zero
  crossings of mean error) decreases monotonically as coupling k rises over
  k in {0.15, 0.25, 0.35} (each step shorter than previous, medians).
- **C5 Diversity preserves recovery.** After common trauma shock, populations
  with diverse learning rates / independent channel noise (high diversity)
  recover (mean |error| < 0.20) at rate >= 0.30 higher than homogeneous
  populations with identical mean parameters.

Thresholds frozen. FAILs kept. No threshold moving after measuring.
