# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import civilization as civ

SEEDS = range(301, 309)

def test_d1_period_law():
    out = civ.d1_period_law(SEEDS)
    assert all(abs(m - a) / a <= 0.07 for m, a in out.values())
    assert out[(4, 0.5)][0] > out[(4, 0.8)][0] > out[(4, 0.95)][0]

def test_d2_resonance():
    out = civ.d2_resonance(SEEDS)
    assert out["strong"] >= 3 and out["weak"] <= 0.5

def test_d3_damping():
    out = civ.d3_damping(SEEDS)
    assert out["plain"] > 300 and out["anchor"] <= 100
    assert out["diverse"] <= 100

def test_d4_context():
    out = civ.d4_context(SEEDS)
    assert out["tagged"][0] / out["single"][0] <= 0.25
    assert out["tagged"][1] / out["single"][1] <= 0.35

def test_d5_independent():
    out = civ.d5_independent(SEEDS)
    assert out["independent"] / out["shared"] <= 0.35
