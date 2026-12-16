# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import numpy as np
from civilization import leader_median

SEEDS = range(1801, 1833)


def test_amplitude_dose_direction():
    assert leader_median(SEEDS, "err", A=1.0) \
        > leader_median(SEEDS, "err", A=0.3) + 0.25


def test_correlation_fluctuation():
    hi = leader_median(SEEDS, "late_rms_fluct", rho=0.95)
    lo = leader_median(SEEDS, "late_rms_fluct", rho=0.30)
    assert hi >= 1.4 * lo


def test_self_knowing_resists():
    assert leader_median(SEEDS, "err", q=0.40) \
        < leader_median(SEEDS, "err", q=0.0)


def test_conformity_drags_knowing():
    assert leader_median(SEEDS, "err_knowing", conformity=0.20) \
        > leader_median(SEEDS, "err_knowing", conformity=0.0)
    assert leader_median(SEEDS, "std_x", conformity=0.20) \
        < leader_median(SEEDS, "std_x", conformity=0.0)


def test_factcheck_beats_observer():
    assert leader_median(SEEDS, "err", calibrator=0.05) \
        < 0.80 * leader_median(SEEDS, "err")
