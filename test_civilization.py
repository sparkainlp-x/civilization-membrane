# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import numpy as np
import civilization as civ

SEEDS = range(1, 9)

def test_c1_common_persists():
    common, indep = civ.c1_common_mode(SEEDS)
    assert common >= 0.80 and indep <= 0.20

def test_c2_every_unit():
    out = civ.c2_every_unit(SEEDS)
    assert out["minority"][0] <= 0.10 and out["every"][0] >= 0.80

def test_c3_reference():
    out = civ.c3_reference(SEEDS)
    assert max(out, key=out.get) == "healthy+knowing"

def test_c4_period_finite():
    out = civ.c4_cycles(SEEDS)
    assert all(np.isfinite(v) and v > 0 for v in out.values())

def test_c5_diversity():
    out = civ.c5_diversity(SEEDS)
    assert out["diverse"][0] > out["homogeneous"][0]
