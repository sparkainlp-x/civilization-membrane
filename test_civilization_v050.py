# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
from civilization import messenger_run, persecution_rmse, diaspora_run, anchor_errors

def test_word_equals_baseline():
    assert messenger_run(1, strategy="word", dose=32) == \
        messenger_run(1, strategy="none", dose=0)

def test_scatter_at_least_capital_seed1():
    assert messenger_run(1, strategy="scatter") >= \
        messenger_run(1, strategy="capital")

def test_holo_knowing_beats_local_median():
    import numpy as np
    hk = np.median([persecution_rmse(s, "holo_knowing") for s in range(20)])
    loc = np.median([persecution_rmse(s, "local") for s in range(20)])
    assert hk < loc

def test_no_migration_no_spread():
    assert diaspora_run(1, migration=0) == 0.0

def test_anchor_errors():
    minority, every = anchor_errors()
    assert minority > every
