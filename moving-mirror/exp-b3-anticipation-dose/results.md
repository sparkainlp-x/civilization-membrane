<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results — Exp B3: anticipation lead-time dose + lock-in cell

Prereg frozen first (`prereg.md`, sha256 in `prereg.sha256`).
Classical toy only; no claim about nature, brains, consciousness,
history, or healing. Fresh disjoint seeds: primary 51001-51128,
robustness 52001-52128 (128 each). FAILs kept; bars not moved.
Exp-b M3/M5/M7 and B2 N4/N6/N11 remain FAILs; B3 bars are P1-P12.

## primary — score 7/12

Claims: {'P1': False, 'P2': False, 'P3': False, 'P4': False, 'P5': False, 'P6': True, 'P7': True, 'P8': True, 'P9': True, 'P10': True, 'P11': True, 'P12': True}

### main T=60 kappa=0.01 — nodrift

| variant | med err base/obs/cal/heal/cal_heal/triad | effects obs/cal/heal/cal_heal/triad | excess [95% CI] | pair synergy | observer increment |
|---|---|---|---|---|---|
| original | 0.996/0.996/0.632/0.364/0.160/0.029 | 0.000/0.455/1.007/1.830/3.549 | 2.086 [2.081,2.091] | 0.368 | 1.718 |
| eta_matched | 0.996/0.996/0.632/0.364/0.160/0.069 | 0.000/0.455/1.007/1.830/2.675 | 1.213 [1.210,1.215] | 0.368 | 0.845 |
| mirror | 0.996/0.996/0.595/0.364/0.081/0.074 | 0.000/0.515/1.007/2.511/2.603 | 1.081 [1.078,1.084] | 0.989 | 0.091 |
| anticip_timed | 0.996/0.996/0.595/0.364/0.081/0.074 | 0.000/0.515/1.007/2.511/2.603 | 1.081 [1.078,1.084] | 0.989 | 0.091 |
| anticip_ramp | 0.996/0.996/0.595/0.364/0.081/0.074 | 0.000/0.515/1.007/2.511/2.603 | 1.081 [1.078,1.084] | 0.989 | 0.091 |
| anticip_full | 0.996/0.996/0.747/0.364/0.485/0.488 | 0.000/0.288/1.007/0.720/0.713 | -0.582 [-0.585,-0.581] | -0.575 | -0.007 |
| wrong_against | 0.996/0.996/0.746/0.364/0.485/0.488 | 0.000/0.289/1.007/0.720/0.713 | -0.583 [-0.585,-0.582] | -0.576 | -0.007 |

### main T=60 kappa=0.01 — drift

| variant | med err base/obs/cal/heal/cal_heal/triad | effects obs/cal/heal/cal_heal/triad | excess [95% CI] | pair synergy | observer increment |
|---|---|---|---|---|---|
| original | 0.996/0.996/0.704/0.364/0.388/0.485 | 0.000/0.347/1.007/0.942/0.719 | -0.636 [-0.638,-0.635] | -0.413 | -0.223 |
| eta_matched | 0.996/0.996/0.704/0.364/0.388/0.478 | 0.000/0.347/1.007/0.942/0.734 | -0.620 [-0.622,-0.619] | -0.413 | -0.207 |
| mirror | 0.996/0.996/0.701/0.364/0.374/0.341 | 0.000/0.351/1.007/0.979/1.072 | -0.287 [-0.289,-0.285] | -0.380 | 0.093 |
| anticip_timed | 0.996/0.996/0.694/0.364/0.352/0.317 | 0.000/0.361/1.007/1.040/1.144 | -0.224 [-0.227,-0.223] | -0.328 | 0.104 |
| anticip_ramp | 0.996/0.996/0.695/0.364/0.353/0.331 | 0.000/0.361/1.007/1.038/1.103 | -0.265 [-0.267,-0.264] | -0.329 | 0.064 |
| anticip_full | 0.996/0.996/0.668/0.364/0.284/0.290 | 0.000/0.400/1.007/1.256/1.234 | -0.173 [-0.175,-0.171] | -0.151 | -0.021 |
| wrong_against | 0.996/0.996/0.720/0.364/0.392/0.419 | 0.000/0.325/1.007/0.933/0.865 | -0.467 [-0.470,-0.466] | -0.399 | -0.068 |

### main T=60 kappa=0.01 — drift_rev

| variant | med err base/obs/cal/heal/cal_heal/triad | effects obs/cal/heal/cal_heal/triad | excess [95% CI] | pair synergy | observer increment |
|---|---|---|---|---|---|
| original | 0.996/0.996/0.704/0.364/0.389/0.485 | 0.000/0.348/1.007/0.941/0.719 | -0.636 [-0.638,-0.635] | -0.413 | -0.222 |
| eta_matched | 0.996/0.996/0.704/0.364/0.389/0.478 | 0.000/0.348/1.007/0.941/0.734 | -0.620 [-0.622,-0.619] | -0.413 | -0.207 |
| mirror | 0.996/0.996/0.701/0.364/0.374/0.341 | 0.000/0.351/1.007/0.979/1.073 | -0.286 [-0.288,-0.284] | -0.380 | 0.094 |
| anticip_timed | 0.996/0.996/0.705/0.364/0.390/0.357 | 0.000/0.346/1.007/0.939/1.025 | -0.328 [-0.331,-0.327] | -0.414 | 0.086 |
| anticip_ramp | 0.996/0.996/0.712/0.364/0.417/0.406 | 0.000/0.335/1.007/0.871/0.898 | -0.444 [-0.447,-0.443] | -0.471 | 0.027 |
| anticip_full | 0.996/0.996/0.720/0.364/0.392/0.419 | 0.000/0.325/1.007/0.933/0.865 | -0.467 [-0.470,-0.466] | -0.399 | -0.068 |
| wrong_against | 0.996/0.996/0.668/0.364/0.284/0.290 | 0.000/0.400/1.007/1.256/1.233 | -0.174 [-0.177,-0.172] | -0.152 | -0.022 |

### targeted cells (drift)

Rescue T=120 kappa=0.01 triad effects: eta_matched 0.754, anticip_ramp 1.220

Cal-alone kappa=0.05 T=180: effect / median mean-max-w

- original: 0.749 / 0.582
- mirror: 1.038 / 0.414
- anticip_ramp: 1.156 / 0.377

Key diff 95% CIs (paired bootstrap, 4000):
- P1_rescue_ramp_minus_eta_drift: [0.367, 0.369]
- P2_ramp_minus_mirror_drift: [0.030, 0.031]
- P3_ramp_minus_full_drift: [-0.134, -0.130]
- P4_ramp_minus_timed_drift: [-0.042, -0.040]
- P5_wrong_against_minus_ramp_drift: [-0.239, -0.237]
- P6_ramp_minus_mirror_drift_rev: [-0.176, -0.175]
- P7_wrong_against_minus_mirror_drift_rev: [0.157, 0.162]
- P9_excess_ramp_minus_eta_drift: [0.354, 0.356]
- P10_cal_gain_mirror_k0.05_T180: [0.288, 0.289]
- P11_cal_gain_ramp_k0.05_T180: [0.407, 0.408]
- P12_w_conc_heuristic_minus_mirror: [0.168, 0.168]
- rescue_T120_ramp_minus_eta: [0.465, 0.467]

## robustness — score 7/12

Claims: {'P1': False, 'P2': False, 'P3': False, 'P4': False, 'P5': False, 'P6': True, 'P7': True, 'P8': True, 'P9': True, 'P10': True, 'P11': True, 'P12': True}

### main T=60 kappa=0.01 — nodrift

| variant | med err base/obs/cal/heal/cal_heal/triad | effects obs/cal/heal/cal_heal/triad | excess [95% CI] | pair synergy | observer increment |
|---|---|---|---|---|---|
| original | 1.003/1.003/0.634/0.364/0.160/0.029 | 0.000/0.458/1.013/1.837/3.550 | 2.079 [2.075,2.087] | 0.366 | 1.713 |
| eta_matched | 1.003/1.003/0.634/0.364/0.160/0.069 | 0.000/0.458/1.013/1.837/2.680 | 1.209 [1.207,1.213] | 0.366 | 0.843 |
| mirror | 1.003/1.003/0.597/0.364/0.081/0.074 | 0.000/0.518/1.013/2.517/2.609 | 1.078 [1.076,1.083] | 0.986 | 0.092 |
| anticip_timed | 1.003/1.003/0.597/0.364/0.081/0.074 | 0.000/0.518/1.013/2.517/2.609 | 1.078 [1.076,1.083] | 0.986 | 0.092 |
| anticip_ramp | 1.003/1.003/0.597/0.364/0.081/0.074 | 0.000/0.518/1.013/2.517/2.609 | 1.078 [1.076,1.083] | 0.986 | 0.092 |
| anticip_full | 1.003/1.003/0.749/0.364/0.485/0.488 | 0.000/0.292/1.013/0.727/0.720 | -0.585 [-0.586,-0.582] | -0.578 | -0.007 |
| wrong_against | 1.003/1.003/0.749/0.364/0.485/0.488 | 0.000/0.292/1.013/0.727/0.719 | -0.585 [-0.586,-0.582] | -0.578 | -0.007 |

### main T=60 kappa=0.01 — drift

| variant | med err base/obs/cal/heal/cal_heal/triad | effects obs/cal/heal/cal_heal/triad | excess [95% CI] | pair synergy | observer increment |
|---|---|---|---|---|---|
| original | 1.003/1.003/0.706/0.364/0.389/0.486 | 0.000/0.350/1.013/0.948/0.725 | -0.638 [-0.639,-0.635] | -0.415 | -0.223 |
| eta_matched | 1.003/1.003/0.706/0.364/0.389/0.478 | 0.000/0.350/1.013/0.948/0.741 | -0.622 [-0.623,-0.619] | -0.415 | -0.207 |
| mirror | 1.003/1.003/0.703/0.364/0.375/0.341 | 0.000/0.355/1.013/0.985/1.080 | -0.288 [-0.289,-0.284] | -0.383 | 0.095 |
| anticip_timed | 1.003/1.003/0.696/0.364/0.352/0.317 | 0.000/0.364/1.013/1.046/1.151 | -0.226 [-0.227,-0.222] | -0.331 | 0.105 |
| anticip_ramp | 1.003/1.003/0.697/0.364/0.353/0.331 | 0.000/0.364/1.013/1.045/1.110 | -0.267 [-0.268,-0.264] | -0.332 | 0.065 |
| anticip_full | 1.003/1.003/0.670/0.364/0.284/0.290 | 0.000/0.403/1.013/1.261/1.240 | -0.176 [-0.178,-0.173] | -0.155 | -0.021 |
| wrong_against | 1.003/1.003/0.722/0.364/0.392/0.419 | 0.000/0.328/1.013/0.939/0.872 | -0.470 [-0.471,-0.466] | -0.402 | -0.068 |

### main T=60 kappa=0.01 — drift_rev

| variant | med err base/obs/cal/heal/cal_heal/triad | effects obs/cal/heal/cal_heal/triad | excess [95% CI] | pair synergy | observer increment |
|---|---|---|---|---|---|
| original | 1.003/1.003/0.706/0.364/0.388/0.486 | 0.000/0.350/1.013/0.948/0.725 | -0.638 [-0.639,-0.635] | -0.415 | -0.223 |
| eta_matched | 1.003/1.003/0.706/0.364/0.388/0.478 | 0.000/0.350/1.013/0.948/0.741 | -0.622 [-0.623,-0.619] | -0.415 | -0.208 |
| mirror | 1.003/1.003/0.703/0.364/0.375/0.341 | 0.000/0.355/1.013/0.985/1.078 | -0.290 [-0.291,-0.286] | -0.383 | 0.093 |
| anticip_timed | 1.003/1.003/0.707/0.364/0.390/0.358 | 0.000/0.349/1.013/0.945/1.030 | -0.332 [-0.333,-0.329] | -0.417 | 0.085 |
| anticip_ramp | 1.003/1.003/0.715/0.364/0.417/0.406 | 0.000/0.339/1.013/0.877/0.903 | -0.448 [-0.449,-0.445] | -0.474 | 0.026 |
| anticip_full | 1.003/1.003/0.722/0.364/0.392/0.419 | 0.000/0.329/1.013/0.939/0.872 | -0.470 [-0.471,-0.467] | -0.402 | -0.068 |
| wrong_against | 1.003/1.003/0.670/0.364/0.284/0.290 | 0.000/0.403/1.013/1.262/1.241 | -0.175 [-0.176,-0.171] | -0.154 | -0.021 |

### targeted cells (drift)

Rescue T=120 kappa=0.01 triad effects: eta_matched 0.759, anticip_ramp 1.226

Cal-alone kappa=0.05 T=180: effect / median mean-max-w

- original: 0.755 / 0.581
- mirror: 1.044 / 0.414
- anticip_ramp: 1.162 / 0.377

Key diff 95% CIs (paired bootstrap, 4000):
- P1_rescue_ramp_minus_eta_drift: [0.368, 0.370]
- P2_ramp_minus_mirror_drift: [0.029, 0.031]
- P3_ramp_minus_full_drift: [-0.131, -0.128]
- P4_ramp_minus_timed_drift: [-0.043, -0.041]
- P5_wrong_against_minus_ramp_drift: [-0.239, -0.237]
- P6_ramp_minus_mirror_drift_rev: [-0.176, -0.174]
- P7_wrong_against_minus_mirror_drift_rev: [0.161, 0.165]
- P9_excess_ramp_minus_eta_drift: [0.355, 0.357]
- P10_cal_gain_mirror_k0.05_T180: [0.288, 0.289]
- P11_cal_gain_ramp_k0.05_T180: [0.406, 0.408]
- P12_w_conc_heuristic_minus_mirror: [0.167, 0.168]
- rescue_T120_ramp_minus_eta: [0.465, 0.467]

## Verdicts and FAIL diagnosis

Diagnosis appended post-hoc below the generated tables; bars were not moved. (Re-running audit.py regenerates the tables above and drops the appended diagnosis.)

### Diagnosis (post-hoc, appended; bars not moved)

Score **7/12 on both seed sets**, identical verdicts. Tests 12/12.
PASS: P6, P7, P8, P9, P10, P11, P12.
FAIL: P1, P2, P3, P4, P5 — all five are the anticip_ramp arm.

- The whole-phase ramp is WORSE than both the 8-step timed ramp and
  full-time anticipation: drift triad ramp 1.103/1.110 vs timed
  1.144/1.151 (P4 diff -0.041) vs full 1.234/1.240 (P3 diff -0.132)
  vs mirror 1.072/1.080 (P2 diff +0.030, bar +0.10) vs eta-matched
  0.734/0.741 (P1 rescue +0.368, bar +0.40). Dose is NOT monotone in
  mean blend weight (mirror a=0, timed mean a~0.23, ramp mean
  a=0.5, full a=1; performance timed > ramp). Post-hoc mechanism:
  a mid-phase hedge target puts ~0.25 weight on both the current and
  next corrupt channels all phase, so consensus bias never gets low;
  anticipation pays when it is concentrated — late-phase
  pre-positioning (timed) or full commitment to the next phase
  (full) — not spread as a hedge. Observer increment tells the same
  story: timed +0.104, ramp +0.064, mirror +0.093, eta -0.207.
- P5 FAIL: wrong_against 0.865/0.872 vs ramp gap -0.238; even
  against the best arm (full 1.234) the gap is -0.369, still short
  of the -0.40 margin. The corrected wrong control never beats any
  anticipation arm, but under drift the -0.40 margin appears to be
  beyond this family's arm separation — a measured ceiling on the
  margin bar, kept as FAIL in both B2 (N6) and B3 (P5).
- P6/P7 PASS: direction specificity and crossover replicate a third
  time (ramp in drift_rev 0.898, -0.175 vs mirror — wrong-direction
  ramp hurts more than wrong-direction timed, -0.048 in B2, as dose
  predicts; wrong_against in drift_rev 1.233, +0.160 vs mirror).
  P8 PASS exactly (gate: ramp = mirror in nodrift). P9 PASS
  (excess -0.265 vs eta -0.620, +0.355); excess remains negative in
  every drift arm.
- Calibrator-alone cell CONFIRMED on fresh seeds: P10 PASS, mirror
  gain over heuristic at kappa=0.05/T180 = +0.288 [0.288, 0.289]
  (1.038 vs 0.749), replicating the B2 sweep cell (+0.288) almost
  exactly; P11 PASS, anticip_ramp cal-alone gain +0.407 (1.156);
  P12 PASS, heuristic weight concentration median mean-max-w 0.582
  vs mirror 0.414 (diff +0.168) — heuristic lock-in mechanism
  supported. So the cal-alone claim survives ONLY in the
  strong-actuation long-horizon form (kappa=0.05, T=180); at
  original kappa=0.01 it is ceilinged at <=+0.021 (B2 N10) and at
  T=60 it fails even at kappa=0.05 (+0.029, B2 N11 FAIL stands).
- T120 rescue (exploratory): ramp 1.220 vs eta 0.754, +0.466 —
  ramp rescue clears +0.40 at longer horizon even though it fails
  at T60; anticipation value grows with number of switches.

Stopping rule honoured: no B4. The remaining gaps (P5 margin,
ramp-vs-full) would require window-shape parameter tweaks, which
the B3 prereg declared out of bounds. Family ceiling, measured
across exp-b/B2/B3 on six disjoint seed sets: best drift triad arm
is full-time anticipation (1.234-1.240, rescue ~+0.50 over
eta-matched, +0.161 over lagged mirror, excess -0.173, still
negative); evidence-gated timed anticipation is the best
no-harm-in-nodrift arm (rescue +0.410 at T60, +0.493 at T120,
identical to mirror when the field does not drift); corrected
wrong control is direction-valid but the -0.40 margin is
unreachable under drift compression; calibrator-alone self-tracking
only beats the heuristic at strong actuation over long horizons,
via heuristic lock-in. External replication: still zero.
