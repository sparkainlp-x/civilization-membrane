# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.expanduser("~/workspace/civilization-membrane"))
import audit  # noqa: E402
import civilization as civ  # noqa: E402


def test_original_nodrift_replicates_source_exactly():
    for cond in audit.CONDS.values():
        mine = audit.role_ablation(424242, *cond, "original", "nodrift")
        theirs = civ._role_ablation(np.random.default_rng(424242), *cond)
        assert mine == theirs


def test_observer_alone_is_exact_null_both_regimes():
    for regime in audit.REGIMES:
        base = audit.role_ablation(99, False, False, False,
                                   "original", regime)
        obs = audit.role_ablation(99, True, False, False,
                                  "original", regime)
        assert base == obs


def test_bias_rotation_schedule():
    assert list(audit.bias_at(0, "drift")) == [0, 0, 1]
    assert list(audit.bias_at(19, "drift")) == [0, 0, 1]
    assert list(audit.bias_at(20, "drift")) == [1, 0, 0]
    assert list(audit.bias_at(39, "drift")) == [1, 0, 0]
    assert list(audit.bias_at(40, "drift")) == [0, 1, 0]
    assert list(audit.bias_at(59, "drift")) == [0, 1, 0]
    for step in (0, 20, 40, 59):
        assert list(audit.bias_at(step, "nodrift")) == [0, 0, 1]


def test_mirror_target_downweights_estimated_corrupt_channel():
    t = audit.mirror_target(np.array([0.0, 0.0, 1.0]))
    assert abs(t.sum() - 1.0) < 1e-12
    assert t[2] < 0.02 and abs(t[0] - t[1]) < 1e-12
    # no estimated excess -> uniform target (no-harm fixed point)
    t0 = audit.mirror_target(np.array([0.3, 0.3, 0.3]))
    assert np.allclose(t0, 1.0 / 3.0)


def test_wrong_mirror_differs_from_mirror_and_is_deterministic():
    a = audit.role_ablation(43001, True, True, True, "mirror", "drift")
    b = audit.role_ablation(43001, True, True, True, "mirror", "drift")
    wrong = audit.role_ablation(43001, True, True, True,
                                "wrong_mirror", "drift")
    assert a == b
    assert wrong != a


def test_excess_decomposition_identity():
    med = {"baseline": 1.0, "observer": 1.0, "calibrator": 0.6,
           "healer": 0.35, "cal_heal": 0.15, "triad": 0.03}
    s = audit.summarize(med)
    assert abs(s["excess"] - (s["pair_synergy"]
                              + s["observer_increment"]
                              - s["log_effects"]["observer"])) < 1e-12
