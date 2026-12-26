<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results — Exp B: moving-mirror self-tracking calibrator (triad)

Prereg frozen first (`prereg.md`, sha256 in `prereg.sha256`).
Classical toy only; no claim about nature, brains, consciousness,
history, or healing. Fresh disjoint seeds: primary 43001-43128,
robustness 44001-44128 (128 each). FAILs kept; bars not moved.

## primary — score 5/8

Claims: {'M1': True, 'M2': True, 'M3': False, 'M4': True, 'M5': False, 'M6': True, 'M7': False, 'M8': True}

### nodrift

| variant | med err base/obs/cal/heal/cal_heal/triad | effects obs/cal/heal/cal_heal/triad | excess [95% CI] | pair synergy | observer increment |
|---|---|---|---|---|---|
| original | 0.998/0.998/0.634/0.364/0.160/0.029 | 0.000/0.454/1.009/1.832/3.547 | 2.084 [2.076,2.090] | 0.370 | 1.715 |
| eta_matched | 0.998/0.998/0.634/0.364/0.160/0.069 | 0.000/0.454/1.009/1.832/2.676 | 1.214 [1.209,1.216] | 0.370 | 0.844 |
| mirror | 0.998/0.998/0.597/0.364/0.081/0.074 | 0.000/0.514/1.009/2.513/2.604 | 1.082 [1.076,1.085] | 0.990 | 0.092 |
| wrong_mirror | 0.998/0.998/0.749/0.364/0.485/0.488 | 0.000/0.288/1.009/0.722/0.715 | -0.581 [-0.585,-0.579] | -0.574 | -0.007 |

### drift

| variant | med err base/obs/cal/heal/cal_heal/triad | effects obs/cal/heal/cal_heal/triad | excess [95% CI] | pair synergy | observer increment |
|---|---|---|---|---|---|
| original | 0.998/0.998/0.706/0.364/0.389/0.486 | 0.000/0.347/1.009/0.944/0.721 | -0.635 [-0.638,-0.633] | -0.412 | -0.223 |
| eta_matched | 0.998/0.998/0.706/0.364/0.389/0.478 | 0.000/0.347/1.009/0.944/0.737 | -0.619 [-0.622,-0.617] | -0.412 | -0.207 |
| mirror | 0.998/0.998/0.703/0.364/0.375/0.341 | 0.000/0.351/1.009/0.980/1.075 | -0.285 [-0.288,-0.283] | -0.379 | 0.094 |
| wrong_mirror | 0.998/0.998/0.670/0.364/0.284/0.290 | 0.000/0.399/1.009/1.258/1.236 | -0.171 [-0.176,-0.169] | -0.150 | -0.021 |

Key diff 95% CIs (paired bootstrap, 4000):
- M3_triad_mirror_minus_eta_drift: [0.337, 0.340]
- M4_excess_mirror_minus_eta_drift: [0.333, 0.335]
- M5_cal_mirror_minus_original_drift: [0.004, 0.005]

## robustness — score 5/8

Claims: {'M1': True, 'M2': True, 'M3': False, 'M4': True, 'M5': False, 'M6': True, 'M7': False, 'M8': True}

### nodrift

| variant | med err base/obs/cal/heal/cal_heal/triad | effects obs/cal/heal/cal_heal/triad | excess [95% CI] | pair synergy | observer increment |
|---|---|---|---|---|---|
| original | 0.997/0.997/0.632/0.364/0.160/0.029 | 0.000/0.456/1.008/1.832/3.549 | 2.085 [2.079,2.091] | 0.368 | 1.717 |
| eta_matched | 0.997/0.997/0.632/0.364/0.160/0.069 | 0.000/0.456/1.008/1.832/2.676 | 1.212 [1.209,1.214] | 0.368 | 0.844 |
| mirror | 0.997/0.997/0.595/0.364/0.081/0.074 | 0.000/0.516/1.008/2.512/2.605 | 1.082 [1.079,1.085] | 0.989 | 0.093 |
| wrong_mirror | 0.997/0.997/0.747/0.364/0.485/0.488 | 0.000/0.289/1.008/0.721/0.714 | -0.583 [-0.585,-0.581] | -0.576 | -0.007 |

### drift

| variant | med err base/obs/cal/heal/cal_heal/triad | effects obs/cal/heal/cal_heal/triad | excess [95% CI] | pair synergy | observer increment |
|---|---|---|---|---|---|
| original | 0.997/0.997/0.704/0.364/0.389/0.485 | 0.000/0.348/1.008/0.942/0.720 | -0.636 [-0.638,-0.634] | -0.413 | -0.223 |
| eta_matched | 0.997/0.997/0.704/0.364/0.389/0.478 | 0.000/0.348/1.008/0.942/0.735 | -0.620 [-0.622,-0.619] | -0.413 | -0.207 |
| mirror | 0.997/0.997/0.701/0.364/0.375/0.341 | 0.000/0.352/1.008/0.979/1.074 | -0.286 [-0.288,-0.284] | -0.381 | 0.095 |
| wrong_mirror | 0.997/0.997/0.668/0.364/0.284/0.290 | 0.000/0.401/1.008/1.256/1.235 | -0.173 [-0.175,-0.171] | -0.152 | -0.021 |

Key diff 95% CIs (paired bootstrap, 4000):
- M3_triad_mirror_minus_eta_drift: [0.337, 0.339]
- M4_excess_mirror_minus_eta_drift: [0.333, 0.335]
- M5_cal_mirror_minus_original_drift: [0.004, 0.005]

## Verdicts and FAIL diagnosis (diagnosis post-hoc, bars not moved)

Scores identical on both seed sets: **5/8** (M1, M2, M4, M6, M8 PASS;
M3, M5, M7 FAIL). Tests 6/6, including bit-for-bit replication of
source `_role_ablation` for the original arm in nodrift.

- M1 PASS: nodrift original excess 2.084/2.085 (prior fresh 2.078);
  effects obs 0 / cal 0.454 / heal 1.009 / triad 3.547 replicate.
- M2 PASS: drift cuts eta-matched triad effect 2.676 -> 0.737
  (static target wrong for 40 of 60 steps); original eta 0.20 is
  worse still under drift (0.721) — faster convergence to a stale
  target hurts.
- M3 FAIL: mirror rescue is real but smaller than the bar: drift
  triad effect 1.075 vs eta-matched 0.737, diff +0.338
  [0.337, 0.340] < +0.40 bar. Bottleneck is eta=0.05 weight motion
  plus estimator lag (report lag 2 + EMA 0.25): w on the newly
  corrupt channel starts each phase near 0.45 and only decays
  toward ~0 within the 20-step phase. Tracking helps; rate still
  caps how much of it cashes out in 60 steps.
- M4 PASS: drift excess rises from -0.619 (eta-matched) to -0.285
  (mirror), diff +0.334 [0.333, 0.335]. Excess stays negative under
  drift in every arm — drift destroys the log-superadditivity even
  when tracked; the mirror recovers about half the loss.
- M5 FAIL: mirror calibrator-alone under drift 0.351 vs heuristic
  alone 0.347, gain +0.004 [0.004, 0.005], far under the old +0.20
  B4 bar. Self-tracking EMA 0.08 (lag ~12 steps) cannot follow
  20-step rotation phases, and kappa=0.01 actuation caps the
  calibrator-alone effect regardless (nodrift mirror-alone gain
  over heuristic is only +0.060, like the prior leak +0.074).
  The mirror's value is in the triad (observer report + healer
  actuation), not alone.
- M6 PASS: mirror triad at eta 0.05 (1.075) beats original triad
  at eta 0.20 (0.721) under drift by +0.354 — the observer
  increment is cheaper in rate when the target moves with the
  field. Observer increment flips sign: original -0.223,
  eta-matched -0.207, mirror +0.094. In nodrift the mirror also
  makes the observer nearly redundant: increment 0.092 vs
  eta-matched 0.844, because self-tracking cal_heal already
  reaches 2.513.
- M7 FAIL: wrong_mirror drift triad effect 1.236 BEATS mirror
  1.075. Diagnosis: control-design artifact, found post-hoc.
  Under rotation 2->0->1, rolling the correct target by +1 yields
  exactly the NEXT phase's correct target, so the "wrong" control
  is an anticipatory tracker that pre-positions weights before
  each switch — and anticipation beats lagged tracking here.
  In nodrift the same control is correctly terrible (triad 0.715,
  excess -0.581), confirming the roll itself is wrong when the
  field does not rotate in the matching direction. A valid wrong
  control for rotating fields must roll against the rotation,
  permute per seed, or reverse the rotation; that is a follow-up
  experiment, not a repair to this one's bar. M7 FAILs as frozen.
- M8 PASS: nodrift mirror triad 2.604 vs eta-matched 2.676,
  diff -0.072 within the -0.25 no-harm tolerance; lag/noise cost
  is small when the field is static.

## Law (toy)
Under a rotating corrupted channel, static targeted calibration
turns the observer increment negative; a lagged/noisy moving-mirror
target at matched eta 0.05 flips it back positive (+0.094), raises
excess by +0.334, and beats the eta 0.20 original — but weight-motion
rate and estimator lag cap the rescue (+0.338, under the +0.40 bar),
self-tracking alone gains nothing under rotation (+0.004), excess
stays negative under drift in all arms, and an anticipatory
(pre-positioning) target beats a lagged tracking one. Tracking
direction and timing matter as much as tracking itself.
