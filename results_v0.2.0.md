<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Results v0.2.0 — civilization-membrane corrected cycle law

**5/5 new claims PASS.** Primary seeds 301–364; robustness 401–464 agree
on every verdict. Prereg (`prereg_v0.2.0.md`) frozen before measuring.
**v0.1.0 stays 4/5, C4 stays FAIL** — no threshold moved, C4 not re-scored.

## Why C4 failed: estimator, not just law

Delayed feedback x_{t+1}=x_t-k*x_{t-d}, kc(d)=2*sin(pi/(4d+2)). Below kc
the dominant-root period sits *above* 4d+2 and decreases toward it as k
rises (d=4: 24.0 → 19.3 → 18.3 analytic). v0.1.0 measured late zero
crossings under sigma=0.001 noise: weak coupling decays below the noise
floor, so crossings timed noise (~10), while near-resonant coupling stayed
above it (~18) — apparent period rose with k. Corrected law: stronger
delayed healing shortens modal period toward the delay floor 4d+2 but
amplifies/sustains amplitude past kc; it cannot beat the delay floor.

| Claim | Result | Numbers (primary) |
|---|---|---|
| D1 period law P(k,d) | PASS | all 12 cells within 7% analytic (worst d2 k0.8kc: 10 vs 10.73); k=0.95kc: 6/10/18/34 vs 4d+2=6/10/18/34; d4 monotone 24→20→18 |
| D2 resonance amplification | PASS | amplitude ratio k=1.1kc **16.1** vs k=0.5kc **0.014** |
| D3 anchor/diversity damping | PASS | settling plain 600 (cap) vs anchor f=0.3 **26** vs diverse delays 1/4/7 **61** steps |
| D4 context memory breaks cycle | PASS | mean err tagged 0.008 vs single 0.686 (ratio 0.012); peak 0.016 vs 1.857 (0.009) |
| D5 independent channels | PASS | late RMS independent 0.0031 vs shared 1.017 (ratio 0.003) |

## Exploratory sweeps (not frozen claims, seeds 301–332)

- Anchor f settling: 0→600, 0.05→221, 0.1→96, 0.2→43, 0.3→26, 0.5→10.
  Even f=0.05 breaks resonance; f>=0.1 settles under 100 steps.
- Delay diversity: (3,4,5) settling 471, (2,4,6) 113, (1,4,7) 61,
  (1,2,4,6,7) 69 — spread matters more than channel count; narrow
  diversity barely helps.
- Amplitude ratio vs k/kc (d=4): 0.5→0.014, 0.8→0.010, 0.95→0.262,
  1.0→1.035, 1.1→16.1, 1.25→815. Sharp resonance cliff at kc.
- Context ratio tagged/single <=0.235 across eta {0.02,0.05,0.1} x block
  length {25,50,100}; worst case slow learning + short blocks.

## Corrected cycle law (toy)

Period is set by delay (floor 4d+2), amplitude by distance to kc.
Healing harder does not cycle faster than institutions allow; past kc it
oscillates louder. Cycles break by: instantaneous anchor fraction,
delay-diverse independent channels, or context memory that stops
relearning the same trauma each return. Metaphor only; no claim about
real history, people, or simulation of reality (unfalsifiable here).
