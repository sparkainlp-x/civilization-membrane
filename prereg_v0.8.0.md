<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v0.8.0 — corrected laws for L1/L6/L8 (frozen before measuring)

Search in our ideas: anchor floor in every unit (symmetry law),
regional vs global coupling (barrier leak, v0.3 geography),
post-switch triad (observer/calibrator/healer), persistence decay
vs self-knowing mass. Design exploration on seeds 9001-9032
(disclosed); claims below frozen before measuring fresh primary
2001-2064, robustness 2101-2164. **v0.7.0 L1/L6/L8 stay FAIL.**
Neutral archetype framing as v0.7.0; toy metaphor, no real claim.

Model extensions (backward compatible): `anchor_floor` correction
in every unit; `regional` coupling target blends global/regional
mean; `heal_after`/`floor_after` post-switch calibrator + floor.

Claims (medians, both seed sets must pass):
- N1 Baseline decomposition: A=0, rho=0.9 err > 2.5x A=0,rho=0 err,
  and rho=0 err < 0.18. Correlated environment, not leader, sets baseline.
- N2 Anchor floor heals baseline: A=0,rho=0.9,anchor_floor=0.05
  err < 0.18 and < 0.40 x no-floor baseline.
- N3 Barrier leak mechanism: barrier=0.9 global coupling
  err_B/err_A > 0.65 (leak replicates); regional=1 ratio < 0.55.
- N4 Anchored regional barrier: barrier=0.9,regional=1,anchor_floor=0.02
  err_B < 0.35 and overall err < 0.75 x global-barrier overall.
- N5 Persistence decay law: hysteresis=60 persistence monotone
  decreasing q=0.10 > 0.22 > 0.40, q=0.10 > 0.50, q=0.40 < 0.35.
- N6 Post-switch triad: q=0.10,hysteresis=30,heal_after=0.05,
  floor_after=0.02 persistence < 0.25 and < 0.40 x plain persistence.
- N7 Floor dose monotone: A=0 err decreasing anchor_floor
  0 > 0.02 > 0.05 > 0.10.
