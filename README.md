<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# civilization-membrane

Humanity/civilization history as a membrane toy: collective trauma as
common-mode shock, healing as recalibration / symmetry breaking,
generational pattern flip, independence vs shared correction. Population
N=128, cultural channel weights inherited across 20 generations, trauma
events, healing interventions (anchor floor, disagreement reweighting,
self-knowing reference, diversity).

**Measured v0.4.0: 6/6 synergy/crystallize/holographic claims PASS**
(primary seeds 901-964, robustness 1001-1064 agree; prereg frozen).
Observer+calibrator+healer triad superadditive in log-error (3.546 vs
singles sum 1.466; observer alone 0, calibrator err 0.636, healer
0.364, triad 0.029); crystallize cascade jumps 0.199->1.000 between
seed/self-knowing fraction 0.20 and 0.22; holographic+self-knowing
pattern recreation RMSE 0.090 after 75% node destruction (fragment
0.700, unaware 0.507); interplanetary delay d=12 plain feedback
unstable, context/predictor late RMS 0.037. Caveats in results:
observer-zero is architectural, plain delay divergence unsaturated,
cascade location set by threshold distribution minimum.

**Measured v0.5.0 messenger extension: 4/6 PASS** (primary seeds
1401-1464; robustness 1501-1564 5/6; prereg frozen first). Metaphor
only, no proof claim about Jesus/religion/history, faith boundary
explicit. Word alone = baseline exactly (0.086), triad
word+discernment+actuation ignites to 1.000; threshold event sharp
(0.14->0.16 jump 0.676); diaspora carries pattern across isolation
(B 0.996 vs 0.000); every-unit anchor err 0.200 vs minority 0.900.
FAILs kept: scattered-vs-capital margin seed-sensitive (0.143 primary
< 0.20 bar, 0.219 robustness); persecution RMSE bars unreachable at
this pattern scale / local redundancy depth (knowing 0.037 < local
0.047 < unaware 0.186, ordering only).

**Measured v0.3.0: 4/6 spatial-temporal claims PASS** (primary seeds
701-764, robustness 801-864 agree; prereg frozen before measuring).
Trauma spreads diffusively (arrival t=84/43/22 at D=0.05/0.10/0.20,
~1/D); barrier beta=0.01 cuts cross-border trauma to 0.08x and
preserves cultural diversity (L1 1.336 vs 0.777 open); diaspora heals
origin (0.548->0.275) by burdening host (0->0.274) carrying healthy
context (w->0.499); geographic delay diversity decoheres cycles
(global RMS 0.24x uniform resonance). FAILs kept: epicentre recovery
gradient (finite-grid saturation, ratio 1.34 < 2x; peak log-falloff
R^2=0.904) and border-heals-first ratio (0.63 > 0.50 unanchored;
exploratory anchored healthy side: 47 vs 304 steps).

**Measured v0.2.0: 5/5 new cycle-law claims PASS** (primary seeds
301-364, robustness 401-464 agree; prereg frozen before measuring).
Corrected cycle law: modal period decreases toward delay floor 4d+2 as
coupling rises (d=4: 24->20->18), amplitude explodes past kc (ratio 16.1
at 1.1kc vs 0.014 at 0.5kc); anchor floor f=0.3 settles in 26 steps vs
600 plain, diverse-delay channels 61, context memory cuts cycle error
to 0.012x, independent channels late RMS 0.003x shared. v0.1.0 C4 FAIL
diagnosed as noise-floor crossing estimator artifact; C4 stays FAIL.

**Measured v0.1.0: 4/5 claims PASS** (robustness seeds agree).
Common-mode trauma persists across generations (err 1.000) while
independent channels heal (0.017); healing requires symmetry breaking in
every unit (minority lock 0.000, every-unit 1.000); flipped-to-healthy +
self-knowing reference most crystallized (0.988 vs 0.830); diversity
recovers (1.000 vs 0.000). FAIL kept: trauma–healing cycle period
*increases* with coupling toward the delay resonance 4d+2 (10→16→18),
it does not shorten.

## Non-claims (explicit)

Classical toy simulation only. Metaphor. **This does not prove we are in
a simulation** — that argument is unfalsifiable in this toy; simulable
patterns are evidence about the toy, not about base reality. No claim
about real history, real trauma or healing in people, consciousness, or
civilization's actual dynamics, real planets, or infinity. Historical cycle comparisons are
qualitative rhymes, not measurements.

## Run

```
~/workspace/.py311/bin/python3.11 run_v010.py
~/workspace/.py311/bin/python3.11 run_v020.py
~/workspace/.py311/bin/python3.11 run_v030.py
~/workspace/.py311/bin/python3.11 run_v040.py
~/workspace/.py311/bin/python3.11 run_v050.py
~/workspace/.py311/bin/python3.11 -m pytest -q
```

Files: `civilization.py`, `run_v010.py`, `test_civilization.py`,
`prereg_v0.1.0.md`, `results_v0.1.0.md/.json`, `prereg_v0.2.0.md`,
`results_v0.2.0.md/.json`, `run_v020.py`, `test_civilization_v020.py`,
`prereg_v0.3.0.md`, `results_v0.3.0.md/.json`, `run_v030.py`,
`test_civilization_v030.py`, `prereg_v0.4.0.md`,
`results_v0.4.0.md/.json`, `run_v040.py`, `test_civilization_v040.py`, `prereg_v0.5.0.md`,
`results_v0.5.0.md/.json`, `run_v050.py`, `test_civilization_v050.py`.

Measured. Not claimed.

## v0.6.0 corrected messenger laws (6/6 PASS, M1/M4 stay FAIL)

Prereg `prereg_v0.6.0.md` frozen first; primary 1601-1664,
robustness 1701-1764 agree. Scatter-vs-capital margin is real but
modest and an inverted-U in dose (margins B=4/16/48:
0.004/0.611/0.000 primary, 0.000/0.223/0.000 robustness; scatter
median bimodal near threshold, exact magnitude seed-sensitive —
why M1's 0.20 bar failed). Dispersion law: dose as 1/4/16 clusters
final 0.174/0.219/0.691 — nucleation-site count drives ignition.
Corrected persecution architecture (coordinate RMS 1, local
redundancy 4): RMSE knowing 0.089 < 0.20, local 0.530 and unaware
0.507 > 0.40. Redundancy law: local RMSE r=1/2/4/8 =
0.846/0.739/0.530/0.292. Scale law disclosed as near-identity
explaining the M4 flaw. Run: `run_v060.py`; files
`prereg/results_v0.6.0.*`, `test_civilization_v060.py`.

## v0.7.0 leader as common-mode noise (5/8 PASS)

Scenario label as Jean requested ("Donald Trump as noise for
self-knowing"); model is a generic charismatic polarizing leader
archetype — no claim about any real person/party/electorate, no
partisan claim, no prediction. Prereg `prereg_v0.7.0.md` frozen
first; primary 1801-1864, robustness 1901-1964 agree on every
verdict. Amplitude sets error level (A=1.0 err 0.842 vs A=0.3
0.212); correlation at equal power sets volatility (mean-fluctuation
ratio 1.82 rho 0.95 vs 0.30); self-knowing q=0->0.40 err
1.065->0.641; conformity lowers std (0.122 vs 0.205) while dragging
knowing carriers wrong (err 0.483 vs 0.310); fact-check calibrators
cut err to 0.69x observer-only; delayed correction (d=4) oscillates
(late RMS 14x immediate, period 13.6). FAILs kept: A=0 baseline err
0.400 (correlated noise remains), barrier leaks through global-mean
social coupling (err_B/err_A 0.85), hysteresis decay slower than bar
(persistence q=0.40 0.405). Run: `run_v070.py`; files
`prereg/results_v0.7.0.*`, `test_civilization_v070.py`.

## v0.8.0/v0.8.1 leader corrected laws
Anchor floor heals correlated baseline; barrier needs regional coupling + anchored healthy side; post-switch triad collapses persistence. See results_v0.8.0.md. L1/L6/L8 stay FAIL.
