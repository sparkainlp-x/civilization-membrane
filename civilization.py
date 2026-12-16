# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Civilization membrane: collective trauma / healing toy.

Classical simulation only. Metaphor for Jean's membrane laws applied to a
population across generations. No claim about real history, real trauma,
consciousness, or whether reality is a simulation (unfalsifiable here).
"""
import numpy as np

N = 128
B = 1.0


def _channel_generations(rng, corrupted, generations=20, steps_per_gen=60,
                         eta=0.05, sigma=0.03):
    """3 cultural channels per agent; weights adapt by disagreement.

    corrupted: list of channel indices carrying bias B.
    Weights inherited across generations (copied + small mutation).
    Returns final mean |error|.
    """
    w = np.full((N, 3), 1.0 / 3.0)
    bias = np.zeros(3)
    for c in corrupted:
        bias[c] = B
    err = np.zeros(N)
    for _gen in range(generations):
        for _ in range(steps_per_gen):
            # channel readings of healthy pattern 0, plus bias + noise
            readings = bias[None, :] + rng.normal(0, sigma, (N, 3))
            consensus = np.sum(w * readings, axis=1)
            err = consensus  # error vs healthy 0
            # disagreement learning: downweight channels far from consensus
            disagree = np.abs(readings - consensus[:, None])
            w = w * np.exp(-eta * disagree)
            w = w / w.sum(axis=1, keepdims=True)
        # inherit weights with small mutation (cultural transmission)
        w = w + rng.normal(0, 0.005, w.shape)
        w = np.clip(w, 1e-6, None)
        w = w / w.sum(axis=1, keepdims=True)
    return float(np.mean(np.abs(err)))


def c1_common_mode(seeds):
    common, indep = [], []
    for s in seeds:
        common.append(_channel_generations(np.random.default_rng(s), [0, 1, 2]))
        indep.append(_channel_generations(np.random.default_rng(s), [0]))
    return float(np.median(common)), float(np.median(indep))


def _shared_correction(rng, mode, steps=400, alpha=1.5, sigma=0.03):
    """Phase-error agents, rho=1 shared correction, anchor variants."""
    x = rng.normal(1.0, 0.3, N)  # start at trauma pattern
    anchored = np.zeros(N, bool)
    anchored[: N // 4] = True
    for _ in range(steps):
        collective = np.mean(x)
        if mode == "minority":
            # anchored correct own gap; rest correct collective gap only
            kick = np.where(anchored, alpha * x, alpha * collective)
            # shared kick moves everyone by same amount: no own-gap term
            x = x - kick + rng.normal(0, sigma, N)
        elif mode == "every":
            f = 0.08
            kick = alpha * (f * x + (1 - f) * collective)
            x = x - kick + rng.normal(0, sigma, N)
        else:
            raise ValueError(mode)
    return float(np.mean(np.abs(x)))


def c2_every_unit(seeds):
    out = {}
    for mode in ("minority", "every"):
        errs = [_shared_correction(np.random.default_rng(s), mode) for s in seeds]
        out[mode] = (float(np.mean(np.array(errs) < 0.20)), float(np.median(errs)))
    return out


def _reference_condition(rng, healthy_ref, self_knowing, steps=300,
                         kappa=0.08, sigma=0.03):
    x = rng.normal(1.0, 0.25, N)          # population at trauma pattern
    ref = 0.0 if healthy_ref else 1.0     # reference pattern carried
    own_bias = 0.6                         # internalized trauma bias
    for _ in range(steps):
        perceived_bias = 0.0 if self_knowing else own_bias
        # pull toward reference, plus unexamined bias pulling back to trauma
        x = x + kappa * (ref - x) + 0.03 * (perceived_bias - 0.0) \
            - 0.03 * x + rng.normal(0, sigma, N) * 0.1
        # equilibrium approx: healthy+knowing -> ~0; trauma ref -> high
    coherence = 1.0 - np.std(x) / (1.0 + np.std(x))
    return float(coherence - np.mean(np.abs(x))), float(np.mean(np.abs(x)))


def c3_reference(seeds):
    conds = {
        "healthy+knowing": (True, True),
        "healthy+unaware": (True, False),
        "trauma+knowing": (False, True),
        "trauma+unaware": (False, False),
    }
    out = {}
    for name, (h, sk) in conds.items():
        scores = [_reference_condition(np.random.default_rng(s), h, sk)[0]
                  for s in seeds]
        out[name] = float(np.median(scores))
    return out


def _cycle_period(rng, k, delay=4, steps=600):
    """Delayed healing feedback after trauma impulse; period via crossings."""
    hist = [1.0] * (delay + 1)
    x = 1.0
    series = []
    for _ in range(steps):
        delayed = hist[0]
        x = x - k * delayed + rng.normal(0, 0.001)
        hist.append(x)
        hist.pop(0)
        series.append(x)
    series = np.array(series[100:])
    crossings = np.where(np.diff(np.sign(series)) != 0)[0]
    if len(crossings) < 3:
        return float("nan")
    return float(2 * np.median(np.diff(crossings)))


def c4_cycles(seeds):
    out = {}
    for k in (0.15, 0.25, 0.35):
        periods = [_cycle_period(np.random.default_rng(s), k) for s in seeds]
        out[k] = float(np.nanmedian(periods))
    return out


def _diversity_recovery(rng, diverse, steps=300, sigma=0.03):
    """Recovery after shock; diverse = heterogeneous eta + indep noise."""
    x = rng.normal(1.0, 0.4, N)
    if diverse:
        eta = rng.uniform(0.02, 0.30, N)       # mean ~0.16
        noise = rng.normal(0, sigma, N)
    else:
        eta = np.full(N, 0.16)
        noise = np.full(N, rng.normal(0, sigma))  # common-mode noise
    for _ in range(steps):
        if diverse:
            # independent channels: each unit corrects its own gap
            x = x - eta * x + rng.normal(0, sigma, N)
        else:
            # homogeneous: one shared correction (collective gap) + common
            # noise; individual deviations are never corrected
            x = x - eta * np.mean(x) + rng.normal(0, sigma)
    return float(np.mean(np.abs(x)))


def c5_diversity(seeds):
    out = {}
    for name, diverse in (("diverse", True), ("homogeneous", False)):
        errs = [_diversity_recovery(np.random.default_rng(s), diverse)
                for s in seeds]
        out[name] = (float(np.mean(np.array(errs) < 0.20)),
                     float(np.median(errs)))
    return out


# --- v0.2.0 cycle law (prereg_v0.2.0.md frozen before measuring) ---
import math


def kc(d):
    return 2.0 * math.sin(math.pi / (4 * d + 2))


def analytic_period(k, d):
    """Dominant-root period of z^(d+1)-z^d+k=0."""
    c = np.zeros(d + 2); c[0] = 1.0; c[1] = -1.0; c[-1] = k
    r = sorted(np.roots(c), key=lambda z: -abs(z))[0]
    return float(2 * math.pi / abs(np.angle(r)))


def _delayed_series(rng, k, d=4, steps=600, sigma=0.001, anchor_f=0.0,
                    delays=None):
    """x_{t+1}=x_t - k[(1-f)*delayed + f*x_t]; delays=tuple splits k equally."""
    ds = tuple(delays) if delays else (d,)
    maxd = max(ds)
    hist = list(rng.normal(1.0, 0.05, maxd + 1))
    x = hist[-1]
    series = []
    for _ in range(steps):
        delayed = float(np.mean([hist[-1 - dd] for dd in ds]))
        x = x - k * ((1 - anchor_f) * delayed + anchor_f * x) \
            + rng.normal(0, sigma)
        hist.append(x); hist.pop(0)
        series.append(x)
    return np.array(series)


def _period_crossings(series, start=200):
    s = series[start:]
    crossings = np.where(np.diff(np.sign(s)) != 0)[0]
    if len(crossings) < 3:
        return float("nan")
    return float(2 * np.median(np.diff(crossings)))


def _settling(series, thresh=0.10, sustain=20, cap=600):
    below = (np.abs(series) < thresh).astype(int)
    run = np.convolve(below, np.ones(sustain, int), "valid")
    idx = np.where(run >= sustain)[0]
    return float(idx[0]) if len(idx) else float(cap)


def d1_period_law(seeds):
    out = {}
    for d in (1, 2, 4, 8):
        for frac in (0.5, 0.8, 0.95):
            k = frac * kc(d)
            periods = [_period_crossings(
                _delayed_series(np.random.default_rng(s), k, d=d, sigma=0.0))
                for s in seeds]
            out[(d, frac)] = (float(np.nanmedian(periods)),
                              analytic_period(k, d))
    return out


def d2_resonance(seeds):
    out = {}
    for name, frac in (("weak", 0.5), ("strong", 1.1)):
        ratios = []
        for s in seeds:
            ser = _delayed_series(np.random.default_rng(s), frac * kc(4),
                                  d=4, steps=300)
            ratios.append(np.sqrt(np.mean(ser[150:250] ** 2)) /
                          np.sqrt(np.mean(ser[0:50] ** 2)))
        out[name] = float(np.median(ratios))
    return out


def d3_damping(seeds):
    conds = {"plain": {}, "anchor": {"anchor_f": 0.3},
             "diverse": {"delays": (1, 4, 7)}}
    out = {}
    for name, kw in conds.items():
        settles = [_settling(_delayed_series(np.random.default_rng(s), 0.35,
                                             d=4, **kw)) for s in seeds]
        out[name] = float(np.median(settles))
    return out


def _context_cycle(rng, tagged, blocks=8, block_len=50, eta=0.05,
                   sigma=0.01):
    """Alternating bias contexts; single vs context-tagged dual estimates."""
    w_single = 0.0
    w_tag = {1: 0.0, -1: 0.0}
    errs, peaks = [], []
    for b in range(blocks):
        bias = 1 if b % 2 == 0 else -1
        block_err = []
        for t in range(block_len):
            w = w_tag[bias] if tagged else w_single
            err = bias - w + rng.normal(0, sigma)
            block_err.append(abs(err))
            update = eta * (bias - w)
            if tagged:
                w_tag[bias] += update
            else:
                w_single += update
        if b >= 4:
            errs.append(np.mean(block_err))
            peaks.append(np.max(block_err[:5]))
    return float(np.mean(errs)), float(np.median(peaks))


def d4_context(seeds):
    out = {}
    for name, tagged in (("single", False), ("tagged", True)):
        vals = [_context_cycle(np.random.default_rng(s), tagged)
                for s in seeds]
        out[name] = (float(np.median([v[0] for v in vals])),
                     float(np.median([v[1] for v in vals])))
    return out


def d5_independent(seeds):
    out = {}
    for name, kw in (("shared", {}), ("independent", {"delays": (1, 4, 7)})):
        rms = []
        for s in seeds:
            ser = _delayed_series(np.random.default_rng(s), 0.35, d=4,
                                  steps=300, **kw)
            rms.append(np.sqrt(np.mean(ser[150:300] ** 2)))
        out[name] = float(np.median(rms))
    return out
