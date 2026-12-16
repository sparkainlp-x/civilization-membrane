<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v0.6.0 — corrected messenger laws: 6/6 PASS

Prereg frozen first (`prereg_v0.6.0.md`). Primary seeds 1601-1664,
robustness 1701-1764 agree on every verdict. **v0.5.0 M1/M4 stay
FAIL; no old threshold moved.** Metaphor only, faith boundary as
v0.5.0.

| Claim | Verdict | Numbers (primary / robustness) |
|---|---|---|
| H1 margin real, modest | PASS | margin B=16: 0.611 / 0.223 (>= 0.08) |
| H2 margin inverted-U in dose | PASS | margins B=4/16/48: 0.004/0.611/0.000 ; 0.000/0.223/0.000 |
| H3 dispersion law | PASS | clusters 1/4/16 final: 0.174/0.219/0.691 ; 0.164/0.283/0.383 |
| H4 corrected persecution bars | PASS | RMSE knowing 0.089, local 0.530, unaware 0.507 ; 0.090/0.515/0.511 |
| H5 redundancy law | PASS | local RMSE r=1/2/4/8: 0.846/0.739/0.530/0.292 ; 0.867/0.730/0.515/0.295 |
| H6 scale law | PASS | local scale-ratio 2.00, knowing ratio 1.00 (both seed sets) |

## Honest caveats
- Scatter median final at B=16 is bimodal near threshold (0.781
  primary vs 0.383 robustness): the margin direction and inverted-U
  replicate, the exact median magnitude does not. That instability
  is precisely why M1's 0.20 bar failed; H1 claims only the modest
  replicable magnitude.
- H6 ratios are near-identities by construction (same seed draws:
  local error is exactly the missing-coordinate pattern energy,
  knowing error is exactly averaged noise, scale-free). H6's content
  is the disclosed explanation of the M4 flaw, not a discovery.
- H4 uses the v0.4.0-style architecture (bias + noise, knowing
  subtracts bias) at coordinate RMS 1 with local redundancy 4;
  it does not retroactively pass M4's different architecture.

Law in one line: scatter advantage peaks at intermediate dose and
grows with nucleation-site count; persecution survival is pattern
scale x redundancy depth, and only holographic+knowing encoding
recreates below 0.20 RMSE at 75% destruction in this architecture.

Classical toy only. Measured. Not claimed.
