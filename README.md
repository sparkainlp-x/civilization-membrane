<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# civilization-membrane

Humanity/civilization history as a membrane toy: collective trauma as
common-mode shock, healing as recalibration / symmetry breaking,
generational pattern flip, independence vs shared correction. Population
N=128, cultural channel weights inherited across 20 generations, trauma
events, healing interventions (anchor floor, disagreement reweighting,
self-knowing reference, diversity).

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
civilization's actual dynamics. Historical cycle comparisons are
qualitative rhymes, not measurements.

## Run

```
~/workspace/.py311/bin/python3.11 run_v010.py
~/workspace/.py311/bin/python3.11 run_v020.py
~/workspace/.py311/bin/python3.11 -m pytest -q
```

Files: `civilization.py`, `run_v010.py`, `test_civilization.py`,
`prereg_v0.1.0.md`, `results_v0.1.0.md/.json`, `prereg_v0.2.0.md`,
`results_v0.2.0.md/.json`, `run_v020.py`, `test_civilization_v020.py`.

Measured. Not claimed.
