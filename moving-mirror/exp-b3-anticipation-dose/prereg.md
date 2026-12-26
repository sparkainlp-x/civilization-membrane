<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# Preregistration — Exp B3: anticipation lead-time dose + heuristic lock-in cell

Frozen BEFORE any B3 code was written or run, 2026-12-26. Classical toy
simulation ONLY. No claim about nature, brains, consciousness, real
history, trauma/healing in people, or civilization dynamics. Nothing
pushed; local only. Exp-B (M3/M5/M7 FAIL) and exp-B2 (N4/N6/N11 FAIL)
bars are NOT moved and those FAILs stay forever; B3 is a new
preregistration on fresh disjoint seeds, justified only by two
measured B2 mechanisms (below). No B3 pilot/tuning runs were done;
design choices are analytic from B2's published numbers. Honest
ceiling > chasing PASS.

## Measured mechanisms justifying B3 (exp-B2, 11/14 both sets)

1. Anticipation lead-time dose: evidence-gated 8-step blend ramp
   (anticip_timed) beat lagged mirror by only +0.071 (N4 FAIL vs
   +0.10 bar) while full-time anticipation beat it by +0.161
   (N14 PASS). Weight motion at eta=0.05 has timescale 1/eta=20
   steps = one full phase, so an 8-step ramp underdoses
   pre-positioning. Rescue still cleared +0.40 (+0.410, N3 PASS).
   Corrected wrong control (roll-1) did not beat the real arm
   (0.866 vs 1.145) but the -0.40 margin failed (-0.279, N6 FAIL);
   crossover confirmed direction/timing as mechanism (N7/N8 PASS).
2. Kappa x horizon calibrator-alone interaction: gain over heuristic
   was +0.004 (kappa=0.01,T60), +0.029 (kappa=0.05,T60, N11 FAIL vs
   +0.20), but +0.288 at (kappa=0.05,T180) in the preregistered
   sweep, because heuristic cal-alone effect declined T120->T180 at
   kappa>=0.03 while mirror kept rising — post-hoc heuristic
   weight lock-in hypothesis. B2's prereg disposition said retire
   the cal-alone claim if N10 passed and N11 failed; that disposition
   is revised EXPLICITLY here, on the basis of the preregistered
   sweep, for ONE confirmatory fresh-seed test of the
   (kappa=0.05,T180) cell at the same +0.20 bar, plus a
   weight-concentration diagnostic. This is cell selection from B2
   data, disclosed as such; N11 remains FAIL. If P10 fails on fresh
   seeds, the claim is retired with no further cell hunting.

## Mechanism (unchanged from B2 unless stated)

Identical toy: N=128 agents/replicate, x0~N(1,0.25), readings =
bias+N(0,0.03), w start 1/3, c=sum w*readings before weight update,
calibrator x-=kappa*(x-c), healer x-=0.05*(x-c), x+=N(0,0.001),
error median|x| then median across replicates. Original / eta_matched
/ mirror / anticip_timed (gated 8-step ramp) / anticip_full (roll+1)
/ wrong_against (roll-1) exactly as B2, eta=0.05 for all mirror-family
arms (eta-matching kept; rate is not information), observer report
lag 2, noise 0.10, EMA 0.25; self EMA 0.08; evidence gate: channel
registered when argmax(m) with max(m)>0.30, anticipation enabled
after >=2 distinct registered channels. Vectorized replicates with
common random numbers pre-drawn per seed (main default_rng(seed),
report default_rng(seed+999983)), all arms exactly paired, as B2.

New arm:
- `anticip_ramp`: evidence-gated whole-phase ramp. When enabled,
  a = phase_step/19 (phase_step = step mod 20, so a goes 0 -> 1
  across the phase) and
  target = (1-a)*target + a*roll(target,+1).
  Before evidence (incl. all of nodrift) it reduces to the mirror.
  Rationale: lead time matched to the 1/eta=20-step weight-motion
  timescale while keeping the current-phase target early in the
  phase, unlike anticip_full which sacrifices it entirely.

Main: variants {original, eta_matched, mirror, anticip_timed,
anticip_ramp, anticip_full, wrong_against} x regimes {nodrift, drift,
drift_rev} x conditions {baseline, observer, calibrator, healer,
cal_heal, triad}, T=60, kappa=0.01. Effects/excess/synergy/observer
increment as B2. Paired bootstrap 4000, seed 20261229.

Targeted cells (drift only, disclosed cell selection from B2 sweep):
- Rescue at T=120, kappa=0.01: eta_matched vs anticip_ramp triad.
- Calibrator-alone at kappa=0.05, T=180: original (heuristic),
  mirror, anticip_ramp, plus baseline; and weight-concentration
  diagnostic: per replicate, mean over agents of max_j w_j at
  horizon in the calibrator-alone condition, median across
  replicates, for heuristic vs mirror.

## Fresh disjoint seeds

- primary: 51001-51128 (128 replicates)
- robustness: 52001-52128 (128 replicates)
Disjoint from exp-b (43k/44k), B2 (49k/50k), and the other
moving-mirror eval blocks (41k-48k). Every claim judged on BOTH sets
separately. Bounded compute: main grid + 2 targeted cells, T<=180.

## Claims and numeric bars (frozen)

- P1 (rescue, same +0.40 bar): drift anticip_ramp triad effect
  >= drift eta_matched triad effect + 0.40.
- P2 (beats lagged tracking, same +0.10 bar N4 failed):
  drift anticip_ramp triad >= drift mirror triad + 0.10.
- P3 (ramp at least matches full-time anticipation):
  drift anticip_ramp triad >= drift anticip_full triad + 0.00.
- P4 (dose ordering): drift anticip_ramp triad
  >= drift anticip_timed triad + 0.03.
- P5 (corrected wrong control margin, same -0.40 N6 failed):
  drift wrong_against triad <= drift anticip_ramp triad - 0.40.
- P6 (direction specificity): drift_rev anticip_ramp triad
  <= drift_rev mirror triad + 0.05.
- P7 (crossover replication): drift_rev wrong_against triad
  >= drift_rev mirror triad + 0.10.
- P8 (nodrift no-harm, same -0.25): nodrift anticip_ramp triad
  >= nodrift eta_matched triad - 0.25.
- P9 (excess rescue, same +0.25): drift anticip_ramp excess
  >= drift eta_matched excess + 0.25.
- P10 (cal-alone confirmatory cell, same +0.20 bar N11 failed at
  T60): kappa=0.05, T=180, mirror calibrator-alone effect
  >= original heuristic calibrator-alone effect + 0.20.
- P11 (anticipation cal-alone, same cell/bar): kappa=0.05, T=180,
  anticip_ramp calibrator-alone effect >= heuristic + 0.20.
- P12 (heuristic lock-in diagnostic): kappa=0.05, T=180,
  calibrator-alone median mean-max-w for heuristic
  >= that for mirror + 0.10.

12 claims. Exploratory, no bars: T120 rescue magnitude, observer
increments, all main-grid arms, whether any drift excess turns
positive.

## Stopping rule (declared in advance)

B3 is the last iteration in this family unless a NEW mechanism (not a
parameter tweak) appears in B3 results. If P1/P2/P5 pass, anticipation
dose is established in this toy; remaining FAILs are reported as the
ceiling. If P10 fails, calibrator-alone claim retired. No B4 cell
hunting, no bar moves, FAILs kept and named.

## Reporting

All main arms x regimes both sets, targeted cells, diff CIs, verdict
per claim per set, tests reported. Diagnosis post-hoc and labelled.
