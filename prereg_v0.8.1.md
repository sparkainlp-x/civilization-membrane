<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v0.8.1 — anchored healthy side (frozen before measuring)

v0.8.0 N1/N3 FAIL kept (N2 robustness FAIL kept). Idea from v0.3.0
E6 exploratory: border heals first only if healthy side anchored.
Design seeds 9101-9132 disclosed. Fresh primary 2201-2264,
robustness 2301-2364. New param `floor_B` anchor floor region B only;
`regional_noise` tested in design, did not help, not claimed.
- P1 Baseline ratio: A=0 rho=0.9 err > 2.0x rho=0 err; rho=0 err < 0.18.
- P2 Strong floor: A=0 anchor_floor=0.10 err < 0.15 and < 0.40x baseline.
- P3 Anchored barrier: barrier=0.9,regional=1,floor_B=0.05
  err_B/err_A < 0.35 and err_B < 0.25.
- P4 Leak ordering: global coupling + floor_B=0.05 ratio exceeds
  regional + floor_B ratio by >= 0.15 (social leak persists).
