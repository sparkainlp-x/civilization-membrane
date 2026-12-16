<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Results v0.3.0 — trauma, time, geography

Prereg frozen before measuring (`prereg_v0.3.0.md`). Primary seeds
701-764, robustness 801-864, medians; verdicts agree on both sets.
Classical toy, metaphor only. No real history/geography/trauma claim,
no simulation proof (explicit non-claim retained).

## Verdict: 4/6 PASS

| Claim | Verdict | Numbers |
|---|---|---|
| E1 propagation speed | PASS | arrival at r=8: t=84 / 43 / 22 for D=0.05/0.10/0.20 (ratios 1.95, 1.95 ~ 1/D diffusive); front radius t=40: 5 / 7 / 8 |
| E2 barriers | PASS | right-half mean beta=0.01: 0.00044 vs beta=1: 0.00536 (0.08x); diversity L1 barrier 1.336 (0.95x initial 1.4) vs open 0.777 (0.55x) |
| E3 diaspora | PASS | left mean m=0/2/8: 0.548 / 0.332 / 0.275; right mean 0.00001 / 0.217 / 0.274; left healthy-context w 0.00004 / 0.395 / 0.499 |
| E4 delay geography | PASS | late spatial-mean RMS diverse delays {1,2,3,4}: 0.089 vs uniform d=4: 0.366 (0.24x); per-cell RMS 0.173 vs 0.358 |
| E5 epicentre gradient | **FAIL kept** | peaks 1.0 / 1.0 / 0.224 / 0.089 / 0.043 (centre bins saturated by shock disk, not strictly decreasing); log-peak vs r^2 R^2=0.904 passes sub-bar; recovery 500(cap) / 494 / 452 / 374 / 0 — centre/bin[6,8) ratio 1.34 < frozen 2x |
| E6 border heals first | **FAIL kept** | fixed recovery cols 15/13/11/7/1: 195 / 232 / 259 / 292 / 311 (monotone, but border/deepest 0.63 > frozen 0.50); adaptive border 122 (0.63x fixed, passes sub-bar) |

## Patterns (spatial-temporal laws in the toy)

1. **Trauma spreads diffusively**: arrival time ~ 1/D, front radius
   grows sublinearly; doubling coupling halves arrival time, it does
   not double reach.
2. **Geography is a filter**: a near-closed border (beta=0.01) cuts
   cross-border trauma to 0.08x and preserves cultural-weight diversity
   at 0.95x initial vs 0.55x open. Isolation contains trauma *and*
   preserves independence — same edge, two effects.
3. **Diaspora is two-way**: migration heals origin (left 0.548->0.275)
   by burdening host (right 0->0.274) and carrying healthy context back
   (w 0->0.499). At m=8 the two halves nearly equalise (0.275/0.274):
   diaspora redistributes, healing eta does the actual removal.
4. **Delay diversity decoheres cycles**: regions with different
   institutional delays oscillate out of phase; global mean RMS falls to
   0.24x uniform-delay resonance (cycle law v0.2.0, geographic form).
   Exploratory: stronger spatial coupling D=0->0.10 does *not*
   resynchronise (ratio 0.25->0.19) — coupling helps diverse regions
   cancel, contrary to the resync guess.
5. **Epicentre peak falls Gaussian-like** (log peak ~ r^2, R^2=0.90),
   but recovery time does not follow the same gradient in a finite
   region: weak healing (eta=0.002) + reflected boundaries saturate
   the whole grid above threshold for ~500 steps. Distance predicts
   *peak* trauma, not *duration*, when the region is closed.
   Exploratory shock-size: r=2 recovery 239/213/118/0/0 (gradient
   restored when shock mass is small); r=6 saturates all bins at cap.
6. **Border heals first only if the healthy side is anchored.**
   Unanchored healthy neighbour absorbs trauma, gradient flattens
   (195 vs 311). Exploratory anchored-healthy variant: recovery
   47 / 147 / 206 / 270 / 304 — border 0.15x deepest. Disagreement-
   adaptive coupling (trust healthier neighbours) speeds border
   recovery 195->122 even unanchored.

## Honest limits

E5/E6 FAILs stay FAIL; thresholds not moved. Finite-grid saturation
and unanchored-neighbour absorption are diagnosed mechanisms, tested
only as labelled exploratory variants, not as claims. Next by value:
v0.4.0 frozen claims for anchored-border gradient, open-boundary
(absorbing edge) epicentre recovery law, barrier beta threshold curve,
migration rate vs eta tradeoff optimum.
