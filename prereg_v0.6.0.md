<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v0.6.0 — corrected messenger laws (frozen before measuring)

Recalibration of v0.5.0 FAILs M1/M4. **M1 and M4 stay FAIL forever;
no v0.5.0 threshold is moved.** New claims below are corrected laws
derived from the v0.5.0 failure analysis, frozen before measuring on
fresh seeds. Primary seeds 1601-1664, robustness 1701-1764. Medians
unless stated. Metaphor only; faith boundary as in v0.5.0 (no proof
claim about Jesus, any religion, or real history).

Messenger substrate as v0.5.0: 16x16 torus, theta ~ U(0.2,0.6),
exposure = 0.5*global + 0.5*local neighbour fraction, T=12, q0=0.08.

- H1 Margin is real but magnitude-modest: scatter B=16 final minus
  capital B=16 final >= 0.08. (v0.5.0 measured 0.143/0.219 against a
  0.20 bar; corrected claim is the replicable magnitude, not 0.20.)
- H2 Margin is an inverted-U in dose: margin(B=16) > margin(B=4)
  and margin(B=16) > margin(B=48). Too little dose ignites nothing;
  enough dose ignites even the capital, so the scatter advantage
  peaks at intermediate dose.
- H3 Dispersion law (clustering): dose B=16 placed as c clusters
  (c random centres, dose = free nodes nearest any centre) has final
  crystallized fraction non-decreasing in c for c = 1, 4, 16, and
  final(c=16) - final(c=1) >= 0.08. Nucleation-site count, not dose
  alone, drives ignition.
- H4 Corrected persecution bars (pattern scale fixed): pattern
  coordinates ~ N(0,1) (coordinate RMS 1, not unit-norm dim-32),
  carriers 128, destroy 75%. Holographic stored copy = pattern +
  bias b=0.5 + noise sigma=0.5; knowing subtracts b, unaware does
  not; local = each carrier stores one coordinate (redundancy 4 per
  coordinate), unseen coordinates reconstruct as 0. Claims:
  RMSE(holo+knowing) < 0.20, RMSE(local) > 0.40,
  RMSE(holo+unaware) > 0.40. (Same bar numbers as M4, corrected
  architecture/scale; M4 itself stays FAIL.)
- H5 Redundancy law: local-encoding RMSE decreases with redundancy
  r = carriers/dim for r = 1, 2, 4, 8 (dim 32, destroy 75%):
  RMSE(r=1) > RMSE(r=2) > RMSE(r=4) > RMSE(r=8) and
  RMSE(r=1) - RMSE(r=8) >= 0.30. Persecution survival of a
  photographic encoding is redundancy depth, quantified:
  a coordinate is lost with probability ~0.75^r.
- H6 Scale law: doubling pattern coordinate scale (N(0,1) -> N(0,2),
  bias/noise fixed) multiplies local RMSE by a factor in [1.7, 2.3]
  while holo+knowing RMSE changes by factor < 1.3. Absolute RMSE
  bars are meaningless without pattern scale — the M4 design flaw,
  stated as a law.

FAILs kept. No threshold moving after measuring.
