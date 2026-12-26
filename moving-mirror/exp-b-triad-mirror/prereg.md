<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration — Exp B: moving-mirror self-tracking calibrator in the civilization-membrane triad

Frozen BEFORE any experiment code was written or run, 2026-12-26.
Classical toy simulation ONLY. No claim about nature, brains,
consciousness, real history, trauma/healing in people, or civilization
dynamics. "Observer / calibrator / healer / mirror" are mechanism labels
in the toy. Nothing pushed; local only. FAILs kept forever; bars below
never move after seeing results. No pilot/tuning runs were done before
freezing this file; parameter choices below are analytic, from the
prior audit's published numbers only.

## Prior state being extended (cascade-triad audit, 2026-12-26)

Log-effects: observer 0, calibrator 0.454, healer 1.012, triad 3.546;
excess +2.080 original / +2.078 fresh seeds; eta-matched (0.05) excess
1.209; decomposition: calibrator+healer pair synergy 0.367 + observer
increment 1.711, eta-matching cuts the increment to 0.842; calibrator
eta 0.05 heuristic-alone -> 0.20 targeted with observer; leak
calibrator-alone targeted gain +0.074 FAILed the +0.2 bar (B4), weak
actuation kappa=0.01 and the 60-step horizon cap it.

## Source mechanism replicated exactly

`~/workspace/civilization-membrane/civilization.py::_role_ablation`:
N=128 agents, x0 ~ N(1, 0.25), 3 channels, readings = bias + N(0, 0.03),
weights w start 1/3 per agent, consensus c = sum_j w_j * readings_j
(computed BEFORE the weight update each step), 60 steps.
Calibrator: reweight + weak actuation x -= 0.01*(x-c).
Healer: x -= 0.05*(x-c). Observer: no actuation.
Per step x += N(0, 0.001). Error = median |x| at horizon.
Original calibrator: with observer w += 0.20*(healthy-w),
healthy=(0.5,0.5,0); alone w *= exp(-0.05*|readings-c|), renormalized.
RNG draw order of the main stream is preserved exactly in every arm
(mirror-report noise uses a separate stream, below), so the original
arm in the no-drift regime must reproduce the source function bit-for-bit
(unit test), and all arms are paired on identical main-stream draws.

## New factor: drifting field + moving-mirror calibrator

Two regimes, everything else identical:
- `nodrift`: bias = (0,0,1) all 60 steps (the original field).
- `drift`: corrupted channel rotates every 20 steps:
  steps 0-19 bias (0,0,1), steps 20-39 bias (1,0,0),
  steps 40-59 bias (0,1,0). Magnitude 1.0 throughout.
  The static healthy target (0.5,0.5,0) is therefore wrong for the
  last 40 steps; tracking, not rate, is what could rescue it.

Mirror calibrator (eta = 0.05, matched to the heuristic rate scale;
no rate confound; kappa/alpha/horizon unchanged):
- It maintains an estimate `m` of the channel-bias vector and sets
  target weights from the estimated excess over the channel median:
  e_j = max(0, m_j - median_k m_k), target_j ∝ exp(-5 * e_j),
  normalized; then w += 0.05 * (target - w).
- With observer (triad): the observer report is the true bias lagged
  2 steps plus Gaussian noise sigma=0.10 per channel, one shared
  report for all agents; m (init 0) is an EMA of reports,
  m += 0.25 * (report - m). Report noise is drawn from a separate
  RNG stream seeded `seed + 999983`, never touching the main stream.
- Alone (no observer): self-tracking from the agent's own readings,
  per-agent EMA m_i (init 0), m_i += 0.08 * (readings_i - m_i)
  (slower/laggier than the observer report by construction).
- Wrong-calibration mirror control: identical estimator, lag, noise,
  eta and actuation, but the target weights are rolled by one channel
  (target_wrong = roll(target, 1)) before the w update.

## Arms

Variants (calibrator mode): `original` (observer->static eta 0.20,
alone->heuristic), `eta_matched` (observer->static eta 0.05,
alone->heuristic), `mirror` (above, eta 0.05 with or without
observer), `wrong_mirror` (rolled-target control, eta 0.05).
Conditions per variant per regime: baseline, observer, calibrator,
healer, cal_heal (calibrator+healer, no observer), triad.
Statistic: median error across seeds; log effect
E = log(median err_baseline / median err_condition);
excess = E_triad - (E_observer + E_calibrator + E_healer);
pair synergy = E_cal_heal - (E_calibrator + E_healer);
observer increment = E_triad - E_cal_heal
(so excess = pair synergy + observer increment - E_observer).
Paired bootstrap 95% CIs: 4000 resamples of seeds, same resample
index across every variant/regime/condition, bootstrap RNG seed
20261227, percentile intervals on excess and on the M3/M4/M5 diffs.

Fresh disjoint seeds (not used by civilization-membrane v0.1-v0.8 or
the cascade-triad audit):
- primary: 43001-43128 (128 seeds)
- robustness: 44001-44128 (128 seeds)
Every claim is judged on BOTH seed sets separately; score X/Y per set.

## Claims and numeric bars (frozen)

- M1 (replication): nodrift original excess in [1.80, 2.35]
  (prior fresh-seed value 2.078; exact bit-for-bit source replication
  is additionally required by unit test).
- M2 (drift hurts the static target): drift eta_matched triad effect
  <= nodrift eta_matched triad effect - 0.50.
- M3 (mirror rescue, eta matched): drift mirror triad effect
  >= drift eta_matched triad effect + 0.40.
- M4 (excess rises): drift mirror excess
  >= drift eta_matched excess + 0.25.
- M5 (calibrator-alone self-tracking gain, old B4 bar in the new
  drifting setting): drift mirror calibrator-alone effect
  >= drift original (heuristic) calibrator-alone effect + 0.20.
- M6 (observer increment cheaper in rate): drift mirror triad effect
  at eta 0.05 >= drift original triad effect at eta 0.20 + 0.25.
- M7 (wrong-calibration control does not rescue): drift wrong_mirror
  triad effect <= drift mirror triad effect - 0.40.
- M8 (no-drift no-harm): nodrift mirror triad effect
  >= nodrift eta_matched triad effect - 0.25.

## Reporting

All excess numbers for all arms (4 variants x 2 regimes) on both seed
sets, with log-effects, pair synergy, observer increment, CIs;
verdict per claim per set; FAILs kept and named; tests run and
reported. Diagnosis after results is post-hoc and labelled as such;
no bar moved, no seed swapped.
