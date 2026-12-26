# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit  # noqa: E402


def test_seeds_fresh_and_disjoint():
    assert len(audit.PRIMARY) == 128 and len(audit.ROBUST) == 128
    assert not set(audit.PRIMARY) & set(audit.ROBUST)
    exp_b = set(range(43001, 43129)) | set(range(44001, 44129)) | set(range(49001, 49129)) | set(range(50001, 50129))
    assert not (set(audit.PRIMARY) | set(audit.ROBUST)) & exp_b


def test_bias_schedules():
    assert list(audit.bias_at(0, "drift")) == [0, 0, 1]
    assert list(audit.bias_at(20, "drift")) == [1, 0, 0]
    assert list(audit.bias_at(40, "drift")) == [0, 1, 0]
    assert list(audit.bias_at(60, "drift")) == [0, 0, 1]   # wraps
    assert list(audit.bias_at(20, "drift_rev")) == [0, 1, 0]
    assert list(audit.bias_at(40, "drift_rev")) == [1, 0, 0]
    assert list(audit.bias_at(60, "drift_rev")) == [0, 0, 1]
    for step in (0, 20, 40, 59, 179):
        assert list(audit.bias_at(step, "nodrift")) == [0, 0, 1]


def test_mirror_target_downweights_estimated_corrupt_channel():
    t = audit.mirror_target(np.array([0.0, 0.0, 1.0]))
    assert abs(t.sum() - 1.0) < 1e-12
    assert t[2] < 0.02 and abs(t[0] - t[1]) < 1e-12
    t0 = audit.mirror_target(np.array([0.3, 0.3, 0.3]))
    assert np.allclose(t0, 1.0 / 3.0)


def test_transform_target_directions():
    target = np.array([[0.49, 0.49, 0.02]])
    enabled = np.array([True])
    # roll+1 = next-phase target under drift 2->0->1
    assert np.allclose(
        audit.transform_target(target, "anticip_full", 0, enabled),
        [[0.02, 0.49, 0.49]])
    # roll-1 = previous-phase target (corrected wrong control)
    assert np.allclose(
        audit.transform_target(target, "wrong_against", 0, enabled),
        [[0.49, 0.02, 0.49]])
    assert np.allclose(
        audit.transform_target(target, "mirror", 19, enabled), target)


def test_anticip_timed_gate_and_window():
    target = np.array([[0.49, 0.49, 0.02]])
    on = np.array([True])
    off = np.array([False])
    # outside window: unchanged even when enabled
    assert np.allclose(
        audit.transform_target(target, "anticip_timed", 11, on), target)
    assert np.allclose(
        audit.transform_target(target, "anticip_timed", 31, on), target)
    # inside window but no evidence: unchanged (nodrift no-harm gate)
    assert np.allclose(
        audit.transform_target(target, "anticip_timed", 19, off), target)
    # last step of phase, enabled: fully next-phase target
    assert np.allclose(
        audit.transform_target(target, "anticip_timed", 19, on),
        [[0.02, 0.49, 0.49]])
    # first window step: a = 1/8 blend, rows still sum to 1
    blended = audit.transform_target(target, "anticip_timed", 12, on)
    assert abs(blended.sum() - 1.0) < 1e-12
    assert np.allclose(blended, 0.875 * target
                       + 0.125 * np.roll(target, 1, axis=-1))


def test_register_seen_threshold():
    seen = np.zeros((2, 3), dtype=bool)
    audit.register_seen(np.array([[0.1, 0.2, 0.29],
                                  [0.0, 0.0, 0.31]]), seen)
    assert not seen[0].any()          # below threshold: nothing
    assert list(seen[1]) == [False, False, True]


def test_observer_alone_exact_null_and_pairing():
    noise = audit.make_noise([51001, 51002], t_max=60)
    for regime in audit.REGIMES:
        base = audit.simulate(noise, regime, "mirror",
                              audit.CONDS["baseline"])
        obs = audit.simulate(noise, regime, "mirror",
                             audit.CONDS["observer"])
        assert np.array_equal(base, obs)
        # baseline identical across variants (common random numbers)
        base2 = audit.simulate(noise, regime, "anticip_timed",
                               audit.CONDS["baseline"])
        assert np.array_equal(base, base2)


def test_kappa_zero_calibrator_alone_is_baseline():
    noise = audit.make_noise([51001], t_max=60)
    base = audit.simulate(noise, "drift", "mirror",
                          audit.CONDS["baseline"], kappa=0.0)
    cal = audit.simulate(noise, "drift", "mirror",
                         audit.CONDS["calibrator"], kappa=0.0)
    assert np.array_equal(base, cal)


def test_anticip_timed_equals_mirror_in_nodrift_triad():
    # Evidence gate never enables without an observed switch: the
    # observer-report EMA stays on channel 2 in nodrift.
    noise = audit.make_noise(list(range(51001, 51017)), t_max=60)
    mirror = audit.simulate(noise, "nodrift", "mirror",
                            audit.CONDS["triad"])
    anticip = audit.simulate(noise, "nodrift", "anticip_timed",
                             audit.CONDS["triad"])
    assert np.array_equal(mirror, anticip)


def test_excess_decomposition_identity():
    med = {"baseline": 1.0, "observer": 1.0, "calibrator": 0.6,
           "healer": 0.35, "cal_heal": 0.15, "triad": 0.03}
    s = audit.summarize(med)
    assert abs(s["excess"] - (s["pair_synergy"]
                              + s["observer_increment"]
                              - s["log_effects"]["observer"])) < 1e-12


def test_anticip_ramp_whole_phase_and_gate():
    target = np.array([[0.49, 0.49, 0.02]])
    on = np.array([True])
    off = np.array([False])
    # phase start: a=0, current target; phase end: a=1, next target
    assert np.allclose(
        audit.transform_target(target, "anticip_ramp", 0, on), target)
    assert np.allclose(
        audit.transform_target(target, "anticip_ramp", 19, on),
        [[0.02, 0.49, 0.49]])
    # mid-phase blend sums to 1; gate off: unchanged at any step
    mid = audit.transform_target(target, "anticip_ramp", 10, on)
    assert abs(mid.sum() - 1.0) < 1e-12
    assert np.allclose(
        audit.transform_target(target, "anticip_ramp", 19, off), target)


def test_anticip_ramp_equals_mirror_in_nodrift_triad():
    noise = audit.make_noise(list(range(51001, 51017)), t_max=60)
    mirror = audit.simulate(noise, "nodrift", "mirror",
                            audit.CONDS["triad"])
    ramp = audit.simulate(noise, "nodrift", "anticip_ramp",
                          audit.CONDS["triad"])
    assert np.array_equal(mirror, ramp)
