<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Results — Exp B2: anticipation calibrator (triad family)

Prereg frozen first (`prereg.md`, sha256 in `prereg.sha256`).
Classical toy only; no claim about nature, brains, consciousness,
history, or healing. Fresh disjoint seeds: primary 49001-49128,
robustness 50001-50128 (128 each). FAILs kept; bars not moved.
Exp-b M3/M5/M7 remain FAILs; B2 bars are new (N1-N14).

## primary — score 11/14

Claims: {'N1': True, 'N2': True, 'N3': True, 'N4': False, 'N5': True, 'N6': False, 'N7': True, 'N8': True, 'N9': True, 'N10': True, 'N11': False, 'N12': True, 'N13': True, 'N14': True}

### main T=60 kappa=0.01 — nodrift

| variant | med err base/obs/cal/heal/cal_heal/triad | effects obs/cal/heal/cal_heal/triad | excess [95% CI] | pair synergy | observer increment |
|---|---|---|---|---|---|
| original | 0.997/0.997/0.632/0.364/0.160/0.029 | 0.000/0.455/1.007/1.830/3.546 | 2.084 [2.076,2.093] | 0.368 | 1.716 |
| eta_matched | 0.997/0.997/0.632/0.364/0.160/0.069 | 0.000/0.455/1.007/1.830/2.674 | 1.212 [1.208,1.216] | 0.368 | 0.844 |
| mirror | 0.997/0.997/0.596/0.364/0.081/0.074 | 0.000/0.515/1.007/2.510/2.603 | 1.082 [1.078,1.086] | 0.988 | 0.093 |
| anticip_timed | 0.997/0.997/0.596/0.364/0.081/0.074 | 0.000/0.515/1.007/2.510/2.603 | 1.082 [1.078,1.086] | 0.988 | 0.093 |
| anticip_full | 0.997/0.997/0.746/0.364/0.485/0.488 | 0.000/0.289/1.007/0.721/0.713 | -0.583 [-0.586,-0.579] | -0.576 | -0.007 |
| wrong_against | 0.997/0.997/0.747/0.364/0.485/0.488 | 0.000/0.289/1.007/0.721/0.713 | -0.583 [-0.585,-0.579] | -0.575 | -0.007 |

### main T=60 kappa=0.01 — drift

| variant | med err base/obs/cal/heal/cal_heal/triad | effects obs/cal/heal/cal_heal/triad | excess [95% CI] | pair synergy | observer increment |
|---|---|---|---|---|---|
| original | 0.997/0.997/0.704/0.364/0.389/0.486 | 0.000/0.348/1.007/0.942/0.719 | -0.636 [-0.638,-0.632] | -0.414 | -0.223 |
| eta_matched | 0.997/0.997/0.704/0.364/0.389/0.478 | 0.000/0.348/1.007/0.942/0.735 | -0.620 [-0.623,-0.616] | -0.414 | -0.207 |
| mirror | 0.997/0.997/0.701/0.364/0.375/0.341 | 0.000/0.352/1.007/0.979/1.073 | -0.286 [-0.289,-0.282] | -0.380 | 0.094 |
| anticip_timed | 0.997/0.997/0.694/0.364/0.352/0.317 | 0.000/0.361/1.007/1.040/1.145 | -0.224 [-0.227,-0.220] | -0.328 | 0.104 |
| anticip_full | 0.997/0.997/0.668/0.364/0.284/0.290 | 0.000/0.400/1.007/1.255/1.234 | -0.173 [-0.176,-0.169] | -0.152 | -0.021 |
| wrong_against | 0.997/0.997/0.720/0.364/0.392/0.419 | 0.000/0.325/1.007/0.933/0.866 | -0.467 [-0.470,-0.463] | -0.399 | -0.067 |

### main T=60 kappa=0.01 — drift_rev

| variant | med err base/obs/cal/heal/cal_heal/triad | effects obs/cal/heal/cal_heal/triad | excess [95% CI] | pair synergy | observer increment |
|---|---|---|---|---|---|
| original | 0.997/0.997/0.704/0.364/0.389/0.486 | 0.000/0.347/1.007/0.942/0.719 | -0.636 [-0.638,-0.632] | -0.413 | -0.223 |
| eta_matched | 0.997/0.997/0.704/0.364/0.389/0.478 | 0.000/0.347/1.007/0.942/0.735 | -0.620 [-0.622,-0.617] | -0.413 | -0.207 |
| mirror | 0.997/0.997/0.701/0.364/0.375/0.341 | 0.000/0.352/1.007/0.979/1.072 | -0.287 [-0.289,-0.283] | -0.380 | 0.094 |
| anticip_timed | 0.997/0.997/0.705/0.364/0.390/0.358 | 0.000/0.346/1.007/0.939/1.024 | -0.329 [-0.332,-0.325] | -0.415 | 0.086 |
| anticip_full | 0.997/0.997/0.720/0.364/0.392/0.419 | 0.000/0.325/1.007/0.933/0.866 | -0.467 [-0.469,-0.463] | -0.400 | -0.067 |
| wrong_against | 0.997/0.997/0.668/0.364/0.284/0.290 | 0.000/0.400/1.007/1.256/1.234 | -0.174 [-0.177,-0.170] | -0.152 | -0.022 |

### kappa x horizon sweep (drift): triad / cal-alone / excess

| kappa | T | original | eta_matched | mirror | anticip_timed |
|---|---|---|---|---|---|
| 0.01 | 60 | 0.719 / 0.348 / -0.636 | 0.735 / 0.348 / -0.620 | 1.073 / 0.352 / -0.286 | 1.145 / 0.361 / -0.224 |
| 0.01 | 120 | 0.752 / 0.595 / -0.933 | 0.753 / 0.595 / -0.932 | 1.135 / 0.598 / -0.553 | 1.246 / 0.640 / -0.484 |
| 0.01 | 180 | 0.754 / 0.740 / -1.081 | 0.754 / 0.740 / -1.081 | 1.139 / 0.761 / -0.716 | 1.251 / 0.830 / -0.673 |
| 0.03 | 60 | 0.710 / 0.766 / -1.063 | 0.732 / 0.766 / -1.041 | 1.121 / 0.781 / -0.667 | 1.200 / 0.816 / -0.623 |
| 0.03 | 120 | 0.720 / 0.916 / -1.286 | 0.721 / 0.916 / -1.285 | 1.164 / 0.978 / -0.904 | 1.264 / 1.075 / -0.901 |
| 0.03 | 180 | 0.721 / 0.846 / -1.219 | 0.721 / 0.846 / -1.219 | 1.167 / 1.013 / -0.941 | 1.268 / 1.121 / -0.948 |
| 0.05 | 60 | 0.701 / 0.916 / -1.222 | 0.725 / 0.916 / -1.198 | 1.151 / 0.945 / -0.802 | 1.229 / 1.001 / -0.780 |
| 0.05 | 120 | 0.703 / 0.900 / -1.287 | 0.705 / 0.900 / -1.286 | 1.191 / 1.033 / -0.932 | 1.280 / 1.132 / -0.942 |
| 0.05 | 180 | 0.704 / 0.750 / -1.140 | 0.704 / 0.750 / -1.140 | 1.194 / 1.038 / -0.938 | 1.283 / 1.139 / -0.950 |

Key diff 95% CIs (paired bootstrap, 4000):
- N3_rescue_anticip_minus_eta_drift: [0.409, 0.412]
- N4_anticip_minus_mirror_drift: [0.071, 0.072]
- N5_excess_anticip_minus_eta_drift: [0.395, 0.398]
- N6_wrong_against_minus_anticip_drift: [-0.281, -0.278]
- N7_anticip_minus_mirror_drift_rev: [-0.049, -0.048]
- N8_wrong_against_minus_mirror_drift_rev: [0.158, 0.164]
- N14_anticip_full_minus_mirror_drift: [0.158, 0.164]
- N11_cal_gain_mirror_minus_heuristic_k0.05_T60: [0.028, 0.030]
- N13_rescue_T120_k0.01: [0.491, 0.495]
- cal_gain_k0.01_T60: [0.004, 0.005]
- rescue_k0.01_T60: [0.409, 0.412]
- cal_gain_k0.01_T120: [0.002, 0.004]
- rescue_k0.01_T120: [0.491, 0.495]
- cal_gain_k0.01_T180: [0.019, 0.022]
- rescue_k0.01_T180: [0.497, 0.499]

## robustness — score 11/14

Claims: {'N1': True, 'N2': True, 'N3': True, 'N4': False, 'N5': True, 'N6': False, 'N7': True, 'N8': True, 'N9': True, 'N10': True, 'N11': False, 'N12': True, 'N13': True, 'N14': True}

### main T=60 kappa=0.01 — nodrift

| variant | med err base/obs/cal/heal/cal_heal/triad | effects obs/cal/heal/cal_heal/triad | excess [95% CI] | pair synergy | observer increment |
|---|---|---|---|---|---|
| original | 1.001/1.001/0.635/0.364/0.160/0.029 | 0.000/0.456/1.012/1.834/3.551 | 2.083 [2.072,2.087] | 0.366 | 1.716 |
| eta_matched | 1.001/1.001/0.635/0.364/0.160/0.069 | 0.000/0.456/1.012/1.834/2.678 | 1.211 [1.205,1.213] | 0.366 | 0.844 |
| mirror | 1.001/1.001/0.598/0.364/0.081/0.074 | 0.000/0.516/1.012/2.515/2.608 | 1.080 [1.076,1.083] | 0.988 | 0.093 |
| anticip_timed | 1.001/1.001/0.598/0.364/0.081/0.074 | 0.000/0.516/1.012/2.515/2.608 | 1.080 [1.076,1.083] | 0.988 | 0.093 |
| anticip_full | 1.001/1.001/0.750/0.364/0.485/0.488 | 0.000/0.289/1.012/0.725/0.718 | -0.583 [-0.587,-0.582] | -0.576 | -0.007 |
| wrong_against | 1.001/1.001/0.749/0.364/0.485/0.488 | 0.000/0.291/1.012/0.725/0.718 | -0.585 [-0.587,-0.582] | -0.577 | -0.007 |

### main T=60 kappa=0.01 — drift

| variant | med err base/obs/cal/heal/cal_heal/triad | effects obs/cal/heal/cal_heal/triad | excess [95% CI] | pair synergy | observer increment |
|---|---|---|---|---|---|
| original | 1.001/1.001/0.707/0.364/0.389/0.486 | 0.000/0.349/1.012/0.947/0.724 | -0.637 [-0.640,-0.635] | -0.414 | -0.223 |
| eta_matched | 1.001/1.001/0.707/0.364/0.389/0.478 | 0.000/0.349/1.012/0.947/0.739 | -0.621 [-0.624,-0.619] | -0.414 | -0.207 |
| mirror | 1.001/1.001/0.703/0.364/0.375/0.341 | 0.000/0.353/1.012/0.983/1.078 | -0.287 [-0.290,-0.285] | -0.382 | 0.095 |
| anticip_timed | 1.001/1.001/0.697/0.364/0.352/0.317 | 0.000/0.363/1.012/1.045/1.149 | -0.226 [-0.229,-0.223] | -0.330 | 0.104 |
| anticip_full | 1.001/1.001/0.671/0.364/0.284/0.290 | 0.000/0.401/1.012/1.260/1.238 | -0.175 [-0.178,-0.172] | -0.153 | -0.022 |
| wrong_against | 1.001/1.001/0.722/0.364/0.392/0.420 | 0.000/0.327/1.012/0.938/0.870 | -0.469 [-0.472,-0.467] | -0.401 | -0.068 |

### main T=60 kappa=0.01 — drift_rev

| variant | med err base/obs/cal/heal/cal_heal/triad | effects obs/cal/heal/cal_heal/triad | excess [95% CI] | pair synergy | observer increment |
|---|---|---|---|---|---|
| original | 1.001/1.001/0.706/0.364/0.389/0.486 | 0.000/0.349/1.012/0.947/0.724 | -0.637 [-0.640,-0.635] | -0.414 | -0.223 |
| eta_matched | 1.001/1.001/0.706/0.364/0.389/0.478 | 0.000/0.349/1.012/0.947/0.739 | -0.621 [-0.624,-0.619] | -0.414 | -0.207 |
| mirror | 1.001/1.001/0.704/0.364/0.374/0.341 | 0.000/0.353/1.012/0.984/1.078 | -0.287 [-0.290,-0.285] | -0.381 | 0.094 |
| anticip_timed | 1.001/1.001/0.707/0.364/0.390/0.358 | 0.000/0.347/1.012/0.944/1.030 | -0.330 [-0.333,-0.328] | -0.416 | 0.086 |
| anticip_full | 1.001/1.001/0.723/0.364/0.392/0.420 | 0.000/0.326/1.012/0.938/0.870 | -0.469 [-0.472,-0.467] | -0.401 | -0.068 |
| wrong_against | 1.001/1.001/0.670/0.364/0.284/0.290 | 0.000/0.401/1.012/1.260/1.238 | -0.175 [-0.178,-0.173] | -0.153 | -0.022 |

### kappa x horizon sweep (drift): triad / cal-alone / excess

| kappa | T | original | eta_matched | mirror | anticip_timed |
|---|---|---|---|---|---|
| 0.01 | 60 | 0.724 / 0.349 / -0.637 | 0.739 / 0.349 / -0.621 | 1.078 / 0.353 / -0.287 | 1.149 / 0.363 / -0.226 |
| 0.01 | 120 | 0.759 / 0.598 / -0.935 | 0.760 / 0.598 / -0.935 | 1.142 / 0.600 / -0.555 | 1.253 / 0.643 / -0.486 |
| 0.01 | 180 | 0.760 / 0.745 / -1.086 | 0.760 / 0.745 / -1.086 | 1.146 / 0.766 / -0.721 | 1.258 / 0.835 / -0.678 |
| 0.03 | 60 | 0.715 / 0.770 / -1.067 | 0.737 / 0.770 / -1.045 | 1.125 / 0.783 / -0.670 | 1.203 / 0.819 / -0.627 |
| 0.03 | 120 | 0.727 / 0.922 / -1.292 | 0.728 / 0.922 / -1.291 | 1.170 / 0.985 / -0.911 | 1.271 / 1.081 / -0.907 |
| 0.03 | 180 | 0.727 / 0.852 / -1.226 | 0.727 / 0.852 / -1.226 | 1.174 / 1.020 / -0.947 | 1.275 / 1.128 / -0.955 |
| 0.05 | 60 | 0.705 / 0.921 / -1.227 | 0.729 / 0.921 / -1.204 | 1.155 / 0.949 / -0.807 | 1.233 / 1.005 / -0.784 |
| 0.05 | 120 | 0.710 / 0.906 / -1.293 | 0.711 / 0.906 / -1.291 | 1.197 / 1.040 / -0.939 | 1.287 / 1.138 / -0.948 |
| 0.05 | 180 | 0.711 / 0.756 / -1.147 | 0.711 / 0.756 / -1.146 | 1.201 / 1.045 / -0.945 | 1.291 / 1.146 / -0.956 |

Key diff 95% CIs (paired bootstrap, 4000):
- N3_rescue_anticip_minus_eta_drift: [0.408, 0.411]
- N4_anticip_minus_mirror_drift: [0.071, 0.072]
- N5_excess_anticip_minus_eta_drift: [0.394, 0.397]
- N6_wrong_against_minus_anticip_drift: [-0.281, -0.278]
- N7_anticip_minus_mirror_drift_rev: [-0.049, -0.048]
- N8_wrong_against_minus_mirror_drift_rev: [0.158, 0.162]
- N14_anticip_full_minus_mirror_drift: [0.158, 0.163]
- N11_cal_gain_mirror_minus_heuristic_k0.05_T60: [0.028, 0.029]
- N13_rescue_T120_k0.01: [0.492, 0.495]
- cal_gain_k0.01_T60: [0.004, 0.005]
- rescue_k0.01_T60: [0.408, 0.411]
- cal_gain_k0.01_T120: [0.001, 0.004]
- rescue_k0.01_T120: [0.492, 0.495]
- cal_gain_k0.01_T180: [0.020, 0.022]
- rescue_k0.01_T180: [0.496, 0.499]

## Verdicts and FAIL diagnosis

Diagnosis appended post-hoc below the generated tables; bars were not moved. (Re-running audit.py regenerates the tables above and drops the appended diagnosis.)

### Diagnosis (post-hoc, appended; bars not moved)

Score **11/14 on both seed sets**, identical verdicts. Tests 10/10.
PASS: N1, N2, N3, N5, N7, N8, N9, N10, N12, N13, N14.
FAIL: N4, N6, N11.

- N3 PASS, narrowly: anticip_timed rescue +0.410 [0.409, 0.412] over
  eta-matched (triad 1.145 vs 0.735), clearing the +0.40 bar exp-b's
  mirror missed (+0.338). Rescue grows with horizon (T120 +0.493,
  N13 PASS; T180 +0.498) and kappa (kappa=0.05, T60: 1.229 vs 0.725,
  +0.504). N5 PASS: excess -0.224 vs eta-matched -0.620 (+0.396);
  excess stays negative in every drift cell of the sweep — drift
  destroys log-superadditivity, anticipation recovers part of it.
  Observer increment: eta-matched -0.207, mirror +0.094,
  anticip_timed +0.104.
- N4 FAIL: anticip_timed beats lagged mirror by only +0.071
  [0.071, 0.072] < +0.10 bar, while anticip_full beats it by +0.161
  (N14 PASS, replicating exp-b's M7 accident as anticipation on fresh
  seeds). Mechanism: dose/lead-time. Weight motion at eta=0.05 has
  timescale 1/eta = 20 steps; an evidence-gated 8-step blend ramp
  underdoses pre-positioning relative to full-time anticipation.
  This is exactly the B3 trigger declared in the prereg.
- N6 FAIL on margin, not direction: wrong_against triad 0.866 does
  NOT beat anticip_timed 1.145, but the gap is -0.279, short of the
  -0.40 margin. Post-hoc: under drift, roll-1 target is close to the
  static healthy target in phases 2-3, so the corrected control still
  beats eta-matched static (0.735) by +0.131 — drift compresses arm
  differences and this control is weaker than its nodrift form
  (0.713 vs mirror 2.603). Direction validity is confirmed by the
  crossover: N7 PASS (wrong-direction anticip_timed in drift_rev
  1.024 vs mirror 1.072, -0.048) and N8 PASS (wrong_against in
  drift_rev 1.234, +0.161 over mirror, mirroring N14). Timing and
  direction, not the roll itself, are the mechanism.
- N9 PASS exactly: evidence gate never enables in nodrift, so
  anticip_timed is numerically identical to mirror there
  (triad 2.603/2.608). Anticipation tax in a stationary field is
  zero by construction of the gate, at the cost of no anticipation
  in the first drift phase.
- Calibrator-alone: N10 PASS (gain at kappa=0.01 is +0.004/+0.003/
  +0.021 at T=60/120/180, ceiling <= +0.10 confirmed at original
  kappa); N11 FAIL (kappa=0.05, T=60 gain +0.029 [0.028, 0.030],
  far under +0.20); N12 PASS (mirror cal-alone 0.352 -> 0.945 from
  kappa 0.01 to 0.05, actuation dose-response is real). BUT the
  preregistered sweep shows a kappa x horizon interaction the claims
  did not cover: cal-alone gain grows to +0.288 at kappa=0.05,
  T=180 (mirror 1.038 vs heuristic 0.750; anticip_timed 1.139,
  +0.389), because the heuristic cal-alone effect declines from
  T120 to T180 at kappa>=0.03 (0.916 -> 0.750 at kappa=0.05) while
  mirror keeps rising — consistent with heuristic weight lock-in
  over long horizons (post-hoc hypothesis). The prereg disposition
  said retire the claim if N10 passed and N11 failed; that
  disposition is revised explicitly, not silently, in the B3 prereg:
  one confirmatory fresh-seed test of the (kappa=0.05, T=180) cell
  at the same +0.20 bar, with a weight-concentration diagnostic.
  N11 remains FAIL as frozen.
- Ceiling evidence: best main drift arm is anticip_full (triad
  1.234, excess -0.173); no drift cell in main or sweep reaches
  positive excess. Anticipation is a partial rescue, not a
  restoration of nodrift superadditivity (excess 2.084).

B3 (fresh seeds, new prereg) is justified by two measured mechanisms:
(1) anticipation lead-time dose (N4 FAIL vs N14 PASS) — whole-phase
ramp arm; (2) heuristic lock-in / kappa x horizon cal-alone
interaction. N6's -0.40 margin is retried unchanged against the
stronger arm.
