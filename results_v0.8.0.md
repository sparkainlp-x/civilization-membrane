<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results v0.8.0/v0.8.1 — corrected laws for L1/L6/L8

**v0.7.0 L1/L6/L8 stay FAIL. No threshold moved.** Toy metaphor,
neutral archetype, no real-world claim. Measured. Not claimed.

## v0.8.0 — primary 5/7, robustness 4/7 (2001-2064 / 2101-2164)
| Claim | Verdict | Numbers primary/robustness |
|---|---|---|
| N1 baseline decomposition | FAIL kept | ratio 2.49/2.28 < 2.5 bar; rho0 err 0.118/0.120 |
| N2 anchor floor 0.05 | PASS primary / FAIL robustness | 0.102 (<0.4x) / 0.151 (0.55x baseline 0.273) |
| N3 barrier leak regional | FAIL kept | global ratio 0.94/0.91; regional 0.70/0.64, not <0.55 |
| N4 anchored regional barrier | PASS | err_B 0.292/0.252; overall 0.513/0.468 vs global 0.853/0.805 |
| N5 persistence decay q | PASS | h60 q.10/.22/.40: 0.689/0.406/0.167; 0.788/0.481/0.173 |
| N6 post-switch triad | PASS | persistence30 q.10: 0.082/0.050 vs plain 0.741/0.776 |
| N7 floor dose monotone | PASS | err floor 0/.02/.05/.10: 0.294/0.164/0.102/0.091; 0.273/0.193/0.151/0.101 |

Lesson: regional coupling alone does not seal barrier — common
noise + 10% penetration remain. Healthy side must be anchored
(v0.3.0 E6 idea). Baseline median seed-sensitive (0.27-0.49).

## v0.8.1 — 4/4 PASS both sets (2201-2264 / 2301-2364)
| Claim | Numbers |
|---|---|
| P1 baseline ratio | 3.06/3.24x; rho0 err 0.121/0.120 |
| P2 strong floor 0.10 | err 0.133/0.104, <0.40x baseline 0.369/0.389 |
| P3 anchored barrier regional+floor_B 0.05 | err_B 0.217/0.189, ratio 0.237/0.211 |
| P4 leak ordering | global anchored ratio 0.486/0.495 vs regional 0.237/0.211 |

Law: correlated environment sets baseline; anchor floor in every
unit heals it; barrier works only with regional coupling AND
anchored healthy side; persistence decays with self-knowing mass
and post-switch triad collapses it (0.74 -> 0.08).

## Audit — other packages remaining FAILs / corrected status
| Package | Original FAILs | Corrected-law status |
|---|---|---|
| law-of-attraction | v0.1 C1/C2/C4 | v0.2 13/13 regime law; originals stay |
| independence | v0.1 C3/C8/C9/C10, v0.2 D1/D7 | v0.3 4/4; trusted-minority/voted claims proven false, buried |
| intention-propulsion | analog degradation etc | v0.5 2/2; analog graceful falsified 3 regimes, buried |
| recalibration | v0.1 C1/C4 | v0.2 6/6 symmetry law |
| symmetry-autocorrection | none | 10/10 |
| civilization | C4, E5/E6, M1/M4, L1/L6/L8, N1/N3 | v0.2 5/5, v0.6 6/6, v0.8.1 4/4 corrected; E5/E6 no dedicated corrected version yet |
| crystallize | v0.2 6 FAIL, K2, rewards R4/R8 | v0.3.1 4/4 dose-probability; R4/R8 stay |
| entropy | C1, D1 robustness Spearman | floor law D2-D4 pass; D1 not clean sweep |
| dna-repair | v0.1 5 FAIL | v0.2 7/7 corrected |
Not literal all-pass everywhere: buried false claims stay false.
