# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
from civilization import leader_run, leader_median
def test_anchor_floor_reduces_baseline():
    s=range(3001,3017)
    assert leader_median(s,"err",A=0,anchor_floor=0.10) < leader_median(s,"err",A=0)
def test_anchored_barrier_protects_B():
    s=range(3001,3017)
    assert leader_median(s,"err_B",barrier=0.9,regional=1,floor_B=0.05) < leader_median(s,"err_B",barrier=0.9)
def test_post_triad_reduces_persistence():
    s=range(3001,3017)
    assert leader_median(s,"persistence",q=0.10,hysteresis=30,heal_after=0.05,floor_after=0.02) < leader_median(s,"persistence",q=0.10,hysteresis=30)
def test_backward_compat():
    assert leader_run(1)["err"]>0
