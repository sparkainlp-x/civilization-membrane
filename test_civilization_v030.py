# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import numpy as np
import civilization as civ

SEEDS = list(range(701, 717))


def test_e1_propagation_speed():
    e1 = civ.e1_propagation(SEEDS)
    assert e1[0.05][0] > e1[0.10][0] > e1[0.20][0]
    assert 1.6 <= e1[0.05][0] / e1[0.10][0] <= 2.5


def test_e2_barrier_contains():
    contain, diversity = civ.e2_barriers(SEEDS)
    assert contain[0.01] <= 0.20 * contain[1.0]
    assert diversity[0.01] > diversity[1.0]


def test_e3_diaspora_both_ways():
    e3 = civ.e3_diaspora(SEEDS)
    assert e3[8][0] < e3[0][0] and e3[8][1] > e3[0][1]


def test_e4_delay_diversity_damps():
    e4 = civ.e4_delay_geography(SEEDS)
    assert e4["diverse"][0] <= 0.45 * e4["uniform"][0]


def test_e5_peak_gradient():
    peaks, recs, r2 = civ.e5_epicentre(SEEDS)
    assert peaks[2] > peaks[3] > peaks[4]
    assert r2 >= 0.80


def test_e6_border_gradient_and_adaptive():
    fixed, adaptive = civ.e6_border(SEEDS)
    assert fixed[0] < fixed[4]
    assert adaptive[0] <= 0.75 * fixed[0]
