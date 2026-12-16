<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration v0.7.0 — charismatic polarizing leader as common-mode noise (frozen before measuring)

Scenario label as requested by Jean: "Donald Trump as noise for
self-knowing in civilization". **Neutral scientific framing:** the model
is a generic charismatic polarizing leader archetype — a high-amplitude,
highly correlated broadcast signal source. It encodes no claim about any
real person, party, electorate, or country, makes no partisan claim and
no real-world prediction. Classical toy, metaphor only, as all versions.

## Model (frozen)

N=256 agents, state x_i = belief error vs healthy pattern 0, T=200 steps
unless stated. Leader broadcast target amplitude A; attention capture
capture = A/(A+0.4); leader pull g = 0.12*capture toward A, applied with
regional penetration (1.0 region A, 1-barrier region B). Conformity
reward pull c=0.05 toward population mean (variant c=0.20 / c=0).
Independent-channel (disagreement) correction k_ind=0.10*(1-capture)
toward population mean — attention capture suppresses independent
channels. Self-knowing fraction q: anchor correction 0.25*x_i on
knowing agents only. Fact-check calibrators (variant): broadcast
correction 0.05*mean(x) to all, immediate or delayed d steps;
observer-only variant measures and applies no correction. Noise
sigma=0.08, decomposed sqrt(rho)*common + sqrt(1-rho)*idiosyncratic
(same total power at every rho). State clipped to [-3, 3] (saturation,
disclosed; binds only in the delayed-feedback instability).
Diaspora variant: each step, 4 self-knowing carriers from low-penetration
region B temporarily anchor in region A (extra 0.25*x correction on
4 random A agents), modelling returning carriers of independent context.
Hysteresis variant: after T=200 leader switches off for 30 steps,
all other terms continue.

Primary seeds 1801-1864, robustness 1901-1964. Medians unless stated.
Default condition: A=1.0, rho=0.9, q=0.10, c=0.05, no barrier,
no calibrators, no diaspora.

## Claims (frozen bars)

- L1 Amplitude dose: final mean |x| at A=1.0 exceeds A=0.3 by >= 0.25,
  and A=0 baseline final mean |x| < 0.15. Louder correlated broadcast,
  larger population error.
- L2 Correlation at equal power: late-window (steps 150-200) RMS
  fluctuation of population mean around its late mean at rho=0.95 is
  >= 1.4x that at rho=0.30, same sigma. Common-mode noise does not
  average out; independent noise does.
- L3 Self-knowing resistance: final mean |x| decreases monotonically
  over q = 0, 0.10, 0.22, 0.40, and err(q=0.40) < 0.65 * err(q=0).
  Self-knowing carriers resist the common-mode pull.
- L4 Conformity locks (perfectly ordered, perfectly wrong): c=0.20 vs
  c=0: population std(x) is lower at c=0.20, AND self-knowing subgroup
  mean |x| is higher at c=0.20 (conformity drags knowing carriers
  toward the biased mean).
- L5 Fact-check calibrators vs observer-only: broadcast calibrator
  correction final mean |x| < 0.80 * observer-only final mean |x|.
  (Observer-only applies no correction by construction — architectural,
  disclosed; the measured content is calibrator effect size.)
- L6 Barrier + diaspora: with barrier=0.9 on region B, final mean |x|
  in B < 0.50 * final mean |x| in A; and barrier+diaspora overall
  final mean |x| < barrier-only overall final mean |x|.
- L7 Media/fact-check delay cycle: delayed broadcast correction
  (d=4, gain 0.5) late-window RMS of population mean >= 2x immediate
  correction (d=0, same gain), and dominant period of the delayed
  population-mean series (FFT, steps 50-200) lies in [12, 26]
  (delay floor 4d+2 = 18, cf. v0.2.0 cycle law).
- L8 Hysteresis after leader removal: 30 steps after switch-off,
  population mean x retains > 0.35 of its switch-off value at q=0.10,
  and < 0.20 at q=0.40. Internalized common-mode error persists
  without self-knowing mass; it decays with it.

FAILs kept. No threshold moving after measuring. Exploratory sweeps
(amplitude x rho x q grid) reported separately, labelled exploratory.
