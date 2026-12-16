<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Preregistration v0.2.0 — civilization-membrane cycle law (frozen before measuring)

Classical toy simulation only. Metaphor. No claim about real history,
trauma/healing in people, consciousness, or simulation of reality.
**v0.1.0 C4 stays FAIL forever** (period 10→16→18 as k rose, against its
frozen decreasing prediction, measured by late zero-crossings under noise
sigma=0.001). No threshold from v0.1.0 is moved. This round tests a
corrected cycle law with new claims, derived analytically before measuring:

Delayed healing feedback x_{t+1} = x_t - k*x_{t-d} has characteristic
z^(d+1) - z^d + k = 0, critical coupling kc(d) = 2*sin(pi/(4d+2)), and at
k=kc the dominant root has |z|=1 and period exactly 4d+2. Below kc the
dominant-root period is *above* 4d+2 and decreases toward it as k rises;
the v0.1.0 late-crossing estimator instead measured noise-floor crossings
once weak coupling had decayed below sigma, inverting the apparent trend.

Fresh seeds: primary 301-364, robustness 401-464 (64 paired each).
Period estimator (D1): deterministic (sigma=0), jittered unit history,
zero crossings after step 200, period = 2*median crossing interval.
Other claims: sigma=0.001 unless stated. Medians across seeds.

## Claims

- **D1 Modal period law P(k,d).** For d in {1,2,4,8} and k/kc in
  {0.5,0.8,0.95}: measured period within 7% of the analytic dominant-root
  period in every cell; at k=0.95kc period within 10% of 4d+2 for every d;
  and period decreases monotonically in k at d=4.
- **D2 Resonance amplification.** At d=4, amplitude ratio
  RMS(steps150-250)/RMS(steps0-50): k=1.1kc gives ratio >= 3 (growth past
  resonance), k=0.5kc gives ratio <= 0.5 (damped), median across seeds.
- **D3 Anchor/diversity damping shortens settling.** At d=4, k=0.35
  (near resonance, plain settling > 300 steps capped at 600): anchor floor
  f=0.3 (30% of correction instantaneous, 70% delayed) and diverse-delay
  channels (delays 1/4/7, equal thirds, same total k) each settle
  (|x|<0.10 sustained 20 steps) in <= 100 steps median.
- **D4 Context memory breaks the cycle.** Alternating trauma contexts
  (bias +1/-1 switching every 50 steps, learner eta=0.05): context-tagged
  dual estimates vs single estimate, blocks 4-7 (third cycle onward):
  mean |error| ratio tagged/single <= 0.25 and post-switch peak |error|
  ratio <= 0.35, medians across seeds.
- **D5 Independent channels prevent oscillation.** At d=4-equivalent total
  k=0.35: independent diverse-delay channels (1/4/7) late RMS
  (steps150-300) <= 0.35x single shared-delay channel (d=4) late RMS,
  median across seeds.

Thresholds frozen. FAILs kept. Sweep k,d,anchor f,diversity reported
exploratory after claims, clearly labelled.
