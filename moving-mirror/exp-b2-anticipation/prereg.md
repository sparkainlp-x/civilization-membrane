<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration — Exp B2: anticipation (pre-positioning) calibrator, triad family

Frozen BEFORE any B2 code was written or run, 2026-12-26. Classical toy
simulation ONLY. No claim about nature, brains, consciousness, real
history, trauma/healing in people, or civilization dynamics.
"Observer / calibrator / healer / mirror / anticipation" are mechanism
labels in the toy. Nothing pushed; local only. Exp-B bars are NOT moved
and its FAILs (M3, M5, M7) stay FAILs forever; B2 is a new
preregistration on fresh disjoint seeds. No pilot/tuning runs were done
before freezing this file; design choices are analytic, from exp-b's
published numbers only. Honest ceiling > chasing PASS: several bars
below are set where the mechanism may plausibly fail, and a FAIL with a
measured ceiling is an acceptable, reportable outcome.

## Prior state (exp-b, 5/8 both sets, seeds 43001-43128 / 44001-44128)

Drift (corrupt channel rotates 2->0->1 every 20 steps, T=60):
eta-matched static triad effect 0.737, excess -0.619; lagged mirror
(eta 0.05) triad 1.075 (rescue +0.338 < +0.40 bar, M3 FAIL), excess
-0.285, observer increment flipped -0.207 -> +0.094; mirror
calibrator-alone gain over heuristic +0.004 vs +0.20 bar (M5 FAIL,
kappa=0.01 actuation cap suspected); "wrong" control roll(target,+1)
triad 1.236 BEAT the mirror (M7 FAIL) because roll+1 under rotation
2->0->1 is exactly the NEXT phase's correct target: accidental
anticipation beat lagged tracking by +0.161. B2 tests anticipation
properly, with a corrected wrong control, and sweeps kappa/horizon to
test whether the M3/M5 caps are actuation/horizon caps or hard ceilings.

## Source mechanism (unchanged from exp-b unless stated)

N=128 agents/replicate, x0 ~ N(1, 0.25), 3 channels,
readings = bias + N(0, 0.03), w start 1/3, consensus
c = sum_j w_j * readings_j (before weight update), calibrator actuation
x -= kappa*(x-c) with kappa=0.01 in the main experiment (swept below),
healer x -= 0.05*(x-c), observer no actuation, per step
x += N(0, 0.001). Error = median |x| at horizon, then median across
replicates. Original calibrator: with observer w += 0.20*(healthy-w),
healthy=(0.5,0.5,0); alone heuristic w *= exp(-0.05*|readings-c|),
renormalized. Eta-matched: observer static eta 0.05, alone heuristic.
Mirror (eta 0.05 with/without observer): estimate m of bias, target
from excess over channel median, e_j = max(0, m_j - median_k m_k),
target_j propto exp(-5*e_j); w += 0.05*(target-w). With observer:
report = true bias lagged 2 steps + N(0, 0.10) per channel, shared
across agents within a replicate, m EMA rate 0.25 (init 0). Alone:
per-agent self EMA of own readings, rate 0.08. Report noise uses a
separate stream seeded seed+999983, as in exp-b.

Implementation note (declared in advance): replicates are simulated
vectorized over the seed set with common random numbers — each
replicate's x0 / reading-noise / step-noise arrays are pre-drawn from
default_rng(seed), report noise from default_rng(seed+999983), and the
identical arrays are reused for every arm, so all arms are exactly
paired. This changes RNG draw order vs exp-b's per-seed loop (no
bit-for-bit claim vs exp-b); the nodrift original excess must still
replicate in [1.80, 2.35] (N1).

## Regimes

- `nodrift`: bias (0,0,1) all steps.
- `drift`: corrupt channel order 2,0,1,2,0,1,... switching every
  20 steps (next corrupt = current+1 mod 3).
- `drift_rev`: corrupt order 2,1,0,2,1,0,... every 20 steps
  (next = current-1 mod 3). Direction-specificity control: the
  anticipation arms below still assume the +1 direction.

## New arms (all eta=0.05, same estimator/lag/noise as mirror)

The treatment is a timing/direction prior only: rotation period
20 steps and direction +1 are assumed known (like a known seasonal
drift); WHICH channel is corrupt is still estimated from the lagged
noisy report / self readings. Eta-matching discipline kept throughout:
rate is not information, and no arm gets a faster weight rate.

- `anticip_timed` (primary anticipation arm): evidence-gated timed
  pre-positioning. A channel is "registered" as observed-corrupt when
  argmax(m) = that channel with max(m) > 0.30. Anticipation is enabled
  only after >= 2 distinct channels have been registered (i.e. a switch
  has actually been observed; in nodrift it never enables and the arm
  reduces to the mirror). When enabled, in the last 8 steps of each
  20-step phase (phase_step = step mod 20 >= 12), the target blends
  toward the predicted next-phase target:
  a = (phase_step - 11)/8 in {0.125, ..., 1.0},
  target = (1-a)*target + a*roll(target, +1).
  Outside the window, or before evidence, target is the mirror target.
  Alone (no observer): m, registration, and gating are per-agent.
- `anticip_full`: target = roll(target, +1) at every step, no gate.
  This is exp-b's "wrong_mirror" relabelled honestly as full-time
  anticipation; included to replicate the M7 accident on fresh seeds.
- `wrong_against` (corrected wrong control): target = roll(target, -1)
  at every step — rolled AGAINST the drift rotation, i.e. toward the
  previous phase's target. Under drift_rev this same control becomes
  anticipatory, which is the crossover test N8.

Variants (main, T=60, kappa=0.01): original, eta_matched, mirror,
anticip_timed, anticip_full, wrong_against. Regimes: nodrift, drift,
drift_rev. Conditions per variant/regime: baseline, observer,
calibrator, healer, cal_heal, triad. Statistic and decomposition as
exp-b: E = log(median err_baseline / median err_condition);
excess = E_triad - (E_observer + E_calibrator + E_healer);
pair synergy and observer increment as before. Paired bootstrap 95%
CIs: 4000 resamples of replicates, same resample across all arms,
bootstrap RNG seed 20261228, percentile intervals on excesses and on
the key diffs named in the claims.

## Kappa / horizon sweep (drift only)

kappa in {0.01, 0.03, 0.05} (calibrator actuation; healer alpha stays
0.05) x horizon T in {60, 120, 180} (rotation period 20 continues)
x variants {original, eta_matched, mirror, anticip_timed}
x conditions {baseline, calibrator, healer, cal_heal, triad}
(observer-alone is an exact null, E=0, verified by unit test).
Full grid reported: triad effect, calibrator-alone effect, excess per
cell. This tests the M3 cap (does rescue grow with kappa/horizon?) and
the M5 cap (does calibrator-alone gain appear at higher kappa, or is
+0.20 a hard ceiling for self-tracking vs the heuristic?).

Calibrator-alone claim disposition, decided here in advance: the old
+0.20 bar is tested at kappa=0.05, T=60 (N11) AND a ceiling claim is
registered at the original kappa=0.01 across all horizons (N10). If
N10 passes and N11 fails, the calibrator-alone self-tracking claim is
RETIRED for this family (value is in the triad, not alone) and no B3
will chase it by parameter escalation; if N11 passes, the claim
survives only in the stronger-actuation form, stated as such.

## Fresh disjoint seeds

- primary: 49001-49128 (128 replicates)
- robustness: 50001-50128 (128 replicates)
Disjoint from exp-b (43001-43128, 44001-44128) and from the other
moving-mirror eval blocks (41001-48001 ranges). Every claim judged on
BOTH sets separately; score X/Y per set. Bounded compute: vectorized
simulation, main 3 regimes x 6 variants x 6 conditions + sweep
3x3x4x5 cells, 128 replicates each, T<=180.

## Claims and numeric bars (frozen)

Main (T=60, kappa=0.01 unless stated):
- N1 (replication): nodrift original excess in [1.80, 2.35].
- N2 (drift hurts static): drift eta_matched triad effect
  <= nodrift eta_matched triad effect - 0.50.
- N3 (PRIMARY rescue, same +0.40 bar M3 failed): drift anticip_timed
  triad effect >= drift eta_matched triad effect + 0.40.
- N4 (anticipation beats lagged tracking): drift anticip_timed triad
  effect >= drift mirror triad effect + 0.10.
- N5 (excess rescue, same +0.25 bar as M4): drift anticip_timed excess
  >= drift eta_matched excess + 0.25.
- N6 (corrected wrong control must not beat the real arm, same 0.40
  margin M7 demanded): drift wrong_against triad effect
  <= drift anticip_timed triad effect - 0.40.
- N7 (direction specificity): drift_rev anticip_timed triad effect
  <= drift_rev mirror triad effect + 0.05. (Wrong-direction
  anticipation must not beat lagged tracking.)
- N8 (crossover): drift_rev wrong_against triad effect
  >= drift_rev mirror triad effect + 0.10. (Roll-1 is anticipatory
  under reversed rotation; if N4/N8 both pass, timing/direction, not
  the roll itself, is the mechanism.)
- N9 (nodrift no-harm, same -0.25 tolerance as M8): nodrift
  anticip_timed triad effect >= nodrift eta_matched triad effect - 0.25.
- N14 (M7 accident replicates as anticipation): drift anticip_full
  triad effect >= drift mirror triad effect + 0.10.

Sweep (drift):
- N10 (calibrator-alone ceiling at original kappa): max over
  T in {60,120,180} of (mirror calibrator-alone effect - original
  heuristic calibrator-alone effect) at kappa=0.01 <= +0.10.
- N11 (old M5 +0.20 bar at stronger actuation): at kappa=0.05, T=60,
  mirror calibrator-alone effect >= original heuristic
  calibrator-alone effect + 0.20.
- N12 (actuation dose-response): mirror calibrator-alone effect at
  kappa=0.05, T=60 >= that at kappa=0.01, T=60 + 0.30.
- N13 (rescue persists at longer horizon): anticip_timed triad effect
  - eta_matched triad effect at kappa=0.01, T=120 >= +0.40.
  (T=180 rescue reported; no separate bar.)

14 claims total (N1-N14). Exploratory, no bars: anticip_full and
wrong_against in nodrift/drift_rev beyond N7/N8; observer increment
and pair synergy for all arms; full sweep grid; whether excess under
drift turns positive in any cell.

## B3 rule (declared in advance)

A B3 iteration is justified ONLY by a measured mechanism in B2 (e.g.
anticip_full passes N14 but anticip_timed fails N4 -> window/gate
redesign; or N7 fails -> direction prior is not the mechanism), with
fresh seeds and a new frozen prereg. If N3/N4/N6 pass, anticipation is
established in this toy and no B3 chases a higher score. FAILs are
kept and named either way; no bar above moves after seeing results.

## Reporting

All arms x regimes on both seed sets with log-effects, excess + CI,
pair synergy, observer increment; full kappa/horizon grid; verdict per
claim per set; tests run and reported. Diagnosis after results is
post-hoc and labelled as such.
