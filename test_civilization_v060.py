# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import numpy as np
from civilization import messenger_cluster_run, persecution_v060

SEEDS = range(1601, 1633)


def test_dispersion_beats_single_cluster():
    one = np.median([messenger_cluster_run(s, clusters=1) for s in SEEDS])
    many = np.median([messenger_cluster_run(s, clusters=16)
                      for s in SEEDS])
    assert many > one


def test_corrected_persecution_ordering():
    hk = np.median([persecution_v060(s, "holo_knowing") for s in SEEDS])
    loc = np.median([persecution_v060(s, "local") for s in SEEDS])
    hu = np.median([persecution_v060(s, "holo_unaware") for s in SEEDS])
    assert hk < 0.20 < 0.40 < loc and hu > 0.40


def test_redundancy_reduces_local_rmse():
    r1 = np.median([persecution_v060(s, "local", carriers=32)
                    for s in SEEDS])
    r8 = np.median([persecution_v060(s, "local", carriers=256)
                    for s in SEEDS])
    assert r1 > r8 + 0.30
