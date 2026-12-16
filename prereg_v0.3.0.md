<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Preregistration v0.3.0 — trauma, time, geography (frozen before measuring)

Classical toy simulation only. Metaphor. **No claim about real history,
real geography, real trauma/healing in people, consciousness, or proof
that reality is a simulation** (unfalsifiable here; explicit non-claim
retained from v0.1.0/v0.2.0). No threshold from v0.1.0/v0.2.0 is moved;
v0.1.0 C4 stays FAIL.

Spatial model: agents on a 2D lattice, state x = trauma-pattern error
(0 healthy, 1 trauma pattern). Explicit diffusion coupling
x += D * sum_neighbors (x_j - x_i), D <= 0.2 (stable), optional local
healing decay -eta*x, geographic barriers = reduced conductance beta on
edges crossing a border, migration = random cross-border cell swaps
carrying x and a healthy-context share w, healing anchors / healthy
regions placed geographically, institutional delay d per region for the
cycle claim. Initial per-cell jitter sigma=0.01 (seeded); dynamics
deterministic thereafter. Fresh seeds: primary 701-764, robustness
801-864 (64 paired each). Medians across seeds unless stated.

## Claims

- **E1 Trauma propagation speed law.** 41x41, epicentre disk r<=1.5 at
  x=1, no healing (eta=0), D in {0.05, 0.10, 0.20}. Arrival time at
  distance r=8 (first x >= 0.005) decreases with D, with ratios
  t(0.05)/t(0.10) and t(0.10)/t(0.20) each in [1.6, 2.5] (diffusive
  t ~ 1/D). Front radius at t=40 (largest r with x >= 0.01 along the
  centre row) increases with D, ratio R(0.20)/R(0.05) in [1.2, 2.0].
- **E2 Barriers contain trauma, preserve diversity.** 32x32, vertical
  border between columns 15/16 with edge conductance factor beta.
  (a) Containment: trauma disk r<=3 at (16,8), D=0.10, eta=0.002,
  t=300: right-half mean x at beta=0.01 <= 0.20x right-half mean at
  beta=1. (b) Diversity: cultural weight vectors left (0.8,0.1,0.1),
  right (0.1,0.8,0.1), weight diffusion D=0.10, t=400: L1 distance
  between half-mean weights at beta=0.01 >= 0.90x initial distance
  (1.4), at beta=1 <= 0.75x initial, ratio barrier/no-barrier >= 1.25.
- **E3 Diaspora carries trauma and healing both ways.** 32x32, barrier
  beta=0 (no diffusive crossing), D=0.10 within halves, eta=0.003,
  left x=1/w=0, right x=0/w=1, t=200, migration = m random cross-border
  swaps/step carrying (x,w), m in {0,2,8}. Left mean x decreases and
  right mean x increases monotonically in m; at m=8 left mean
  <= 0.70x m=0 left mean (healthy diaspora heals origin), right mean
  >= 0.15 (trauma diaspora burdens host), right mean at m=0 <= 0.02,
  and left healthy-context share w at m=8 >= 0.30 vs <= 0.05 at m=0.
- **E4 Geographic delay diversity damps cycles (cycle-law link).**
  32x32 delayed healing x_{t+1} = x_t - k*x_{t-d_i} + weak diffusion
  D=0.005, k=0.34, x0=1. Uniform delay d=4 everywhere (near kc(4)=0.347,
  coherent resonance) vs quadrant delays {1,2,3,4}: late RMS (steps
  150-300) of the spatial mean x-bar for diverse delays <= 0.45x uniform
  (phase decoherence across regions), and late mean per-cell RMS also
  lower for diverse.
- **E5 Epicentre distance gradient.** 41x41, shock disk r<=4 at x=1,
  D=0.05, eta=0.002, t<=500, radial annulus bins [0,2),[2,4),[4,6),
  [6,8),[8,10). Peak bin-mean x decreases monotonically with distance;
  log(peak) vs bin-centre^2 linear fit over bins 2-5 has R^2 >= 0.80
  (diffusive Gaussian-like falloff); recovery time (last t bin mean
  > 0.05) at centre bin >= 2x bin [6,8) and nonincreasing with distance.
- **E6 Border regions heal first; disagreement speeds it.** 32x32, left
  half x=1, right half x=0, D=0.10, eta=0.005, t<=600. Recovery time
  (first sustained 20 steps below 0.20) by distance from border on the
  trauma side (columns 15,13,11,7,1): monotone nondecreasing with
  distance, border column <= 0.50x deepest column. Disagreement-adaptive
  coupling (flux weight toward healthier neighbours
  1 + 2*max(0, x_i - x_j)) cuts border-column recovery to <= 0.75x the
  fixed-coupling control.

Thresholds frozen. FAILs kept. Sweeps (coupling range D, barrier beta,
migration m, shock size, coupling resynchronisation in E4) reported
exploratory after claims, clearly labelled.
