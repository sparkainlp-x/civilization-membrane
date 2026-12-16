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


# --- v0.3.0 spatial-temporal trauma geography (prereg_v0.3.0.md frozen) ---

def _laplacian(x, beta=1.0, border_col=None):
    """Sum of neighbour differences; edges crossing border scaled by beta.

    border_col: barrier between columns border_col-1 and border_col.
    Neumann (no-flux) outer boundaries via edge padding.
    """
    xp = np.pad(x, 1, mode="edge")
    up = xp[:-2, 1:-1] - x
    down = xp[2:, 1:-1] - x
    left = xp[1:-1, :-2] - x
    right = xp[1:-1, 2:] - x
    if border_col is not None and beta != 1.0:
        # flux across border: rightward from col border_col-1,
        # leftward from col border_col
        right[:, border_col - 1] *= beta
        left[:, border_col] *= beta
    return up + down + left + right


def _grid(rng, L, base=0.0, jitter=0.01):
    return base + rng.normal(0, jitter, (L, L))


def e1_propagation(seeds):
    L, c = 41, 20
    yy, xx = np.mgrid[0:L, 0:L]
    disk = (yy - c) ** 2 + (xx - c) ** 2 <= 1.5 ** 2
    out = {}
    for D in (0.05, 0.10, 0.20):
        arrivals, radii = [], []
        for s in seeds:
            rng = np.random.default_rng(s)
            x = _grid(rng, L)
            x[disk] = 1.0 + rng.normal(0, 0.01, disk.sum())
            arrival, radius40 = None, 0.0
            for t in range(1, 401):
                x = x + D * _laplacian(x)
                if arrival is None and x[c, c + 8] >= 0.005:
                    arrival = t
                if t == 40:
                    row = x[c, c:]
                    above = np.where(row >= 0.01)[0]
                    radius40 = float(above.max()) if len(above) else 0.0
                if arrival is not None and t >= 40:
                    break
            arrivals.append(arrival if arrival is not None else 400)
            radii.append(radius40)
        out[D] = (float(np.median(arrivals)), float(np.median(radii)))
    return out


def e2_barriers(seeds):
    L = 32
    yy, xx = np.mgrid[0:L, 0:L]
    disk = (yy - 16) ** 2 + (xx - 8) ** 2 <= 3.0 ** 2
    contain, diversity = {}, {}
    for beta in (1.0, 0.01):
        rights, dists = [], []
        for s in seeds:
            rng = np.random.default_rng(s)
            x = _grid(rng, L)
            x[disk] = 1.0
            for _ in range(300):
                x = x + 0.10 * _laplacian(x, beta, 16) - 0.002 * x
            rights.append(np.mean(x[:, 16:]))
            # cultural weights: 3 channels, left/right distinct
            w = np.zeros((L, L, 3))
            w[:, :16] = (0.8, 0.1, 0.1)
            w[:, 16:] = (0.1, 0.8, 0.1)
            w = w + rng.normal(0, 0.005, w.shape)
            for _ in range(400):
                for ch in range(3):
                    w[:, :, ch] += 0.10 * _laplacian(w[:, :, ch], beta, 16)
            dists.append(np.sum(np.abs(w[:, :16].mean(axis=(0, 1))
                                       - w[:, 16:].mean(axis=(0, 1)))))
        contain[beta] = float(np.median(rights))
        diversity[beta] = float(np.median(dists))
    return contain, diversity


def e3_diaspora(seeds):
    L = 32
    out = {}
    for m in (0, 2, 8):
        lefts, rights, wlefts = [], [], []
        for s in seeds:
            rng = np.random.default_rng(s)
            x = _grid(rng, L)
            x[:, :16] += 1.0
            w = np.zeros((L, L)); w[:, 16:] = 1.0
            w = w + rng.normal(0, 0.005, (L, L))
            for _ in range(200):
                x = x + 0.10 * _laplacian(x, 0.0, 16) - 0.003 * x
                w = w + 0.10 * _laplacian(w, 0.0, 16)
                for _ in range(m):
                    a = (rng.integers(L), rng.integers(16))
                    b = (rng.integers(L), 16 + rng.integers(16))
                    x[a], x[b] = x[b], x[a]
                    w[a], w[b] = w[b], w[a]
            lefts.append(np.mean(x[:, :16])); rights.append(np.mean(x[:, 16:]))
            wlefts.append(np.mean(w[:, :16]))
        out[m] = (float(np.median(lefts)), float(np.median(rights)),
                  float(np.median(wlefts)))
    return out


def _delay_grid(rng, delays, k=0.34, D=0.005, steps=300):
    """Per-cell delayed healing; delays = (L,L) int array. Returns series
    of spatial mean and per-cell RMS."""
    L = delays.shape[0]
    maxd = int(delays.max())
    hist = [np.ones((L, L)) + rng.normal(0, 0.05, (L, L))
            for _ in range(maxd + 1)]
    x = hist[-1].copy()
    means, rmss = [], []
    idx = np.arange(L)
    for _ in range(steps):
        delayed = np.empty_like(x)
        for d in np.unique(delays):
            mask = delays == d
            delayed[mask] = hist[-1 - int(d)][mask]
        x = x - k * delayed + D * _laplacian(x)
        hist.append(x.copy()); hist.pop(0)
        means.append(np.mean(x)); rmss.append(np.sqrt(np.mean(x ** 2)))
    return np.array(means), np.array(rmss)


def e4_delay_geography(seeds, D=0.005):
    L = 32
    uniform = np.full((L, L), 4)
    diverse = np.ones((L, L), int)
    diverse[:16, 16:] = 2; diverse[16:, :16] = 3; diverse[16:, 16:] = 4
    out = {}
    for name, delays in (("uniform", uniform), ("diverse", diverse)):
        mean_rms, cell_rms = [], []
        for s in seeds:
            means, rmss = _delay_grid(np.random.default_rng(s), delays, D=D)
            mean_rms.append(np.sqrt(np.mean(means[150:300] ** 2)))
            cell_rms.append(np.median(rmss[150:300]))
        out[name] = (float(np.median(mean_rms)), float(np.median(cell_rms)))
    return out


def e5_epicentre(seeds, shock_r=4.0):
    L, c = 41, 20
    yy, xx = np.mgrid[0:L, 0:L]
    r = np.sqrt((yy - c) ** 2 + (xx - c) ** 2)
    bins = [(0, 2), (2, 4), (4, 6), (6, 8), (8, 10)]
    masks = [(r >= lo) & (r < hi) for lo, hi in bins]
    peaks_all, rec_all = [], []
    for s in seeds:
        rng = np.random.default_rng(s)
        x = _grid(rng, L)
        x[r <= shock_r] = 1.0
        series = [np.array([np.mean(x[m]) for m in masks])]
        for _ in range(500):
            x = x + 0.05 * _laplacian(x) - 0.002 * x
            series.append(np.array([np.mean(x[m]) for m in masks]))
        series = np.array(series)
        peaks_all.append(series.max(axis=0))
        rec = []
        for b in range(5):
            above = np.where(series[:, b] > 0.05)[0]
            rec.append(above.max() if len(above) else 0)
        rec_all.append(rec)
    peaks = np.median(peaks_all, axis=0)
    recs = np.median(rec_all, axis=0)
    centres = np.array([1.0, 3.0, 5.0, 7.0, 9.0])
    # log peak vs centre^2, bins 2-5 (index 1..4)
    A = np.vstack([centres[1:] ** 2, np.ones(4)]).T
    coef, *_ = np.linalg.lstsq(A, np.log(np.maximum(peaks[1:], 1e-9)),
                               rcond=None)
    pred = A @ coef
    ss_res = np.sum((np.log(peaks[1:]) - pred) ** 2)
    ss_tot = np.sum((np.log(peaks[1:]) - np.log(peaks[1:]).mean()) ** 2)
    r2 = 1.0 - ss_res / ss_tot
    return peaks, recs, float(r2)


def _border_recovery(rng, adaptive, gamma=2.0):
    L = 32
    x = _grid(rng, L)
    x[:, :16] += 1.0
    cols = [15, 13, 11, 7, 1]
    hist = {col: [] for col in cols}
    for _ in range(600):
        if adaptive:
            xp = np.pad(x, 1, mode="edge")
            flux = np.zeros_like(x)
            for nb in (xp[:-2, 1:-1], xp[2:, 1:-1],
                       xp[1:-1, :-2], xp[1:-1, 2:]):
                diff = nb - x
                flux += (1.0 + gamma * np.maximum(0.0, -diff)) * diff
            x = x + 0.10 * flux - 0.005 * x
        else:
            x = x + 0.10 * _laplacian(x) - 0.005 * x
        for col in cols:
            hist[col].append(np.mean(x[:, col]))
    rec = []
    for col in cols:
        ser = np.array(hist[col])
        below = (ser < 0.20).astype(int)
        run = np.convolve(below, np.ones(20, int), "valid")
        idx = np.where(run >= 20)[0]
        rec.append(float(idx[0]) if len(idx) else 600.0)
    return rec


def e6_border(seeds):
    fixed = np.median([_border_recovery(np.random.default_rng(s), False)
                       for s in seeds], axis=0)
    adaptive = np.median([_border_recovery(np.random.default_rng(s), True)
                          for s in seeds], axis=0)
    return fixed, adaptive


# --- v0.4.0 synergy / crystallize / holographic (prereg_v0.4.0.md frozen) ---

def _role_ablation(rng, observer, calibrator, healer, steps=60,
                   sigma=0.03):
    """Triad ablation. Channels bias (0,0,1); consensus c = w.readings.
    Observer identifies healthy channels (no actuation). Calibrator
    reweights (targeted with observer, disagreement heuristic alone)
    + weak actuation. Healer actuates toward consensus alpha=0.05."""
    x = rng.normal(1.0, 0.25, N)
    w = np.full((N, 3), 1.0 / 3.0)
    bias = np.array([0.0, 0.0, 1.0])
    healthy = np.array([0.5, 0.5, 0.0])
    for _ in range(steps):
        readings = bias[None, :] + rng.normal(0, sigma, (N, 3))
        c = np.sum(w * readings, axis=1)
        if calibrator:
            if observer:
                w = w + 0.20 * (healthy[None, :] - w)
            else:
                disagree = np.abs(readings - c[:, None])
                w = w * np.exp(-0.05 * disagree)
                w = w / w.sum(axis=1, keepdims=True)
            x = x - 0.01 * (x - c)
        if healer:
            x = x - 0.05 * (x - c)
        x = x + rng.normal(0, 0.001, N)
    return float(np.median(np.abs(x)))


def f1_f3_roles(seeds):
    conds = {
        "baseline": (False, False, False),
        "observer": (True, False, False),
        "calibrator": (False, True, False),
        "healer": (False, False, True),
        "triad": (True, True, True),
        "cal_heal": (False, True, True),
        "obs_heal": (True, False, True),
        "obs_cal": (True, True, False),
    }
    out = {}
    for name, (o, cal, h) in conds.items():
        errs = [_role_ablation(np.random.default_rng(s), o, cal, h)
                for s in seeds]
        out[name] = float(np.median(errs))
    return out


def _cascade(rng, q0, n=256):
    """Threshold cascade: crystallize when global fraction > theta_i."""
    theta = rng.uniform(0.2, 0.6, n)
    cryst = np.zeros(n, bool)
    k = int(round(q0 * n))
    if k:
        cryst[rng.choice(n, k, replace=False)] = True
    for _ in range(100):
        frac = cryst.mean()
        new = cryst | (theta < frac)
        if new.sum() == cryst.sum():
            break
        cryst = new
    return float(cryst.mean())


def f2_f6_cascade(seeds):
    qs = np.round(np.arange(0.0, 0.601, 0.02), 2)
    curve = {}
    for q in qs:
        finals = [_cascade(np.random.default_rng(s), float(q))
                  for s in seeds]
        curve[float(q)] = float(np.median(finals))
    return curve


def f4_holographic(seeds):
    M, n_nodes, b, sigma = 32, 128, 0.5, 0.5
    out = {}
    for destroy in (0.50, 0.75):
        for mode in ("holo_knowing", "holo_unaware", "fragment_knowing"):
            rmses = []
            for s in seeds:
                rng = np.random.default_rng(s)
                p = rng.normal(0, 1, M)
                keep = rng.random(n_nodes) >= destroy
                if mode.startswith("holo"):
                    stored = p[None, :] + b + rng.normal(
                        0, sigma, (n_nodes, M))
                    recon = stored[keep].mean(axis=0) if keep.any() \
                        else np.zeros(M)
                else:
                    recon = np.zeros(M)
                    for j in range(M):
                        nodes = [i for i in range(n_nodes)
                                 if i % M == j and keep[i]]
                        if nodes:
                            vals = p[j] + b + rng.normal(
                                0, sigma, len(nodes))
                            recon[j] = vals.mean()
                if mode.endswith("knowing"):
                    recon = recon - b
                rmses.append(np.sqrt(np.mean((recon - p) ** 2)))
            out[(destroy, mode)] = float(np.median(rmses))
    return out


def _delayed_predictor(rng, predictor, d=12, k=0.20, steps=400,
                       sigma=0.01):
    hist = [1.0] * (d + 1)      # x history, hist[-1] current-ish
    kicks = []                   # kick u_t applied each step
    x = 1.0
    series = []
    for t in range(steps):
        delayed = hist[0]
        if predictor:
            # x_hat = delayed - k * sum of kicks applied since delayed
            recent = kicks[-d:] if d else []
            x_hat = delayed - k * float(np.sum(recent))
            u = x_hat
        else:
            u = delayed
        kicks.append(u)
        x = x - k * u + rng.normal(0, sigma)
        hist.append(x); hist.pop(0)
        series.append(x)
    series = np.array(series)
    return float(np.sqrt(np.mean(series[200:400] ** 2)))


def f5_interplanetary(seeds, d=12):
    out = {}
    for name, pred in (("plain", False), ("predictor", True)):
        rms = [_delayed_predictor(np.random.default_rng(s), pred, d=d)
               for s in seeds]
        out[name] = float(np.median(rms))
    return out


# --- v0.5.0 messenger extension (metaphor only; no religion/history claim) ---

def _neighbours(n=16):
    idx = np.arange(n * n).reshape(n, n)
    return np.array([[idx[(i + 1) % n, j], idx[(i - 1) % n, j],
                      idx[i, (j + 1) % n], idx[i, (j - 1) % n]]
                     for i in range(n) for j in range(n)])


def _messenger_cascade(state, theta, neigh, T=12):
    state = state.copy()
    for _ in range(T):
        expo = 0.5 * state.mean() + 0.5 * state[neigh].mean(1)
        new = (~state) & (expo >= theta)
        if not new.any():
            break
        state |= new
    return state


def messenger_run(seed, q0=0.08, dose=16, strategy="scatter", T=12):
    rng = np.random.default_rng(seed)
    N = 256
    theta = rng.uniform(0.2, 0.6, N)
    state = np.zeros(N, bool)
    state[rng.choice(N, int(q0 * N), replace=False)] = True
    free = np.where(~state)[0]
    if strategy == "scatter" and dose:
        state[rng.choice(free, dose, replace=False)] = True
    elif strategy == "capital" and dose:
        pos = np.column_stack(np.divmod(np.arange(N), 16))
        d = np.linalg.norm(pos - 7.5, axis=1)
        state[free[np.argsort(d[free])[:dose]]] = True
    elif strategy == "triad":
        sel = rng.choice(free, 32, replace=False)
        state[sel[:16]] = True
        theta[sel[16:]] -= 0.25
    elif strategy in ("word", "none"):
        pass
    return float(_messenger_cascade(state, theta, _neighbours(), T).mean())


def messenger_median(seeds, **kw):
    return float(np.median([messenger_run(s, **kw) for s in seeds]))


def persecution_rmse(seed, mode):
    """Destroy 75% carriers; reconstruct pattern dim 32."""
    rng = np.random.default_rng(seed)
    dim, carriers = 32, 256
    pattern = rng.normal(size=dim)
    pattern /= np.linalg.norm(pattern)
    keep = rng.choice(carriers, carriers // 4, replace=False)
    if mode == "local":
        rec = np.zeros(dim)
        seen = np.zeros(dim, bool)
        for c in keep:
            k = c % dim
            rec[k] = pattern[k]
            seen[k] = True
        # unseen coordinates stay 0 (photographic amputation)
    elif mode in ("holo_knowing", "holo_unaware"):
        signs = np.ones(carriers) if mode == "holo_knowing" \
            else rng.choice([-1.0, 1.0], carriers)
        stored = signs[:, None] * pattern[None, :] \
            + rng.normal(0, 0.3, (carriers, dim))
        rec = stored[keep].mean(0)
        if mode == "holo_knowing":
            rec = rec / max(np.linalg.norm(rec), 1e-9)
    return float(np.sqrt(np.mean((rec - pattern) ** 2)))


def diaspora_run(seed, migration=2, T=30):
    rng = np.random.default_rng(seed)
    N = 256
    theta = rng.uniform(0.2, 0.6, 2 * N)
    state = np.zeros(2 * N, bool)
    state[rng.choice(N, int(0.22 * N), replace=False)] = True
    neigh = _neighbours()
    for _ in range(T):
        for off in (0, N):
            s = state[off:off + N]
            expo = 0.5 * s.mean() + 0.5 * s[neigh].mean(1)
            state[off:off + N] = s | ((~s) & (expo >= theta[off:off + N]))
        if migration:
            a = rng.choice(N, migration, replace=False)
            b = N + rng.choice(N, migration, replace=False)
            state[a], state[b] = state[b].copy(), state[a].copy()
            theta[a], theta[b] = theta[b].copy(), theta[a].copy()
    return float(state[N:].mean())


def anchor_errors():
    """Common-mode bias 1: minority fully anchored vs every-unit floor."""
    minority = 0.9 * 1.0 + 0.1 * 0.0
    every = (1 - 0.8) * 1.0
    return float(minority), float(every)


# --- v0.6.0 corrected messenger laws (prereg_v0.6.0.md frozen) ---

def messenger_cluster_run(seed, q0=0.08, dose=16, clusters=16, T=12):
    """Dose placed as `clusters` nucleation sites: free nodes nearest
    to any of `clusters` random centres (torus distance)."""
    rng = np.random.default_rng(seed)
    N = 256
    theta = rng.uniform(0.2, 0.6, N)
    state = np.zeros(N, bool)
    state[rng.choice(N, int(q0 * N), replace=False)] = True
    free = np.where(~state)[0]
    if dose:
        centres = rng.choice(N, clusters, replace=False)
        pos = np.column_stack(np.divmod(np.arange(N), 16)).astype(float)
        d = np.abs(pos[free][:, None, :] - pos[centres][None, :, :])
        d = np.minimum(d, 16 - d)
        dist = np.sqrt((d ** 2).sum(2)).min(1)
        state[free[np.argsort(dist)[:dose]]] = True
    return float(_messenger_cascade(state, theta, _neighbours(), T).mean())


def persecution_v060(seed, mode, carriers=128, dim=32, destroy=0.75,
                    scale=1.0, bias=0.5, sigma=0.5):
    """Corrected-scale persecution reconstruction RMSE.

    Pattern coordinates ~ N(0, scale). Holographic carriers store the
    whole pattern + bias + noise; knowing subtracts bias, unaware
    does not. Local carriers each store one coordinate
    (redundancy = carriers/dim); unseen coordinates reconstruct as 0.
    """
    rng = np.random.default_rng(seed)
    pattern = rng.normal(0, scale, dim)
    keep_n = int(round(carriers * (1 - destroy)))
    keep = rng.choice(carriers, keep_n, replace=False)
    if mode == "local":
        rec = np.zeros(dim)
        seen = np.zeros(dim, bool)
        for c in keep:
            rec[c % dim] = pattern[c % dim]
            seen[c % dim] = True
    elif mode in ("holo_knowing", "holo_unaware"):
        stored = pattern[None, :] + bias + rng.normal(
            0, sigma, (carriers, dim))
        rec = stored[keep].mean(0)
        if mode == "holo_knowing":
            rec = rec - bias
    else:
        raise ValueError(mode)
    return float(np.sqrt(np.mean((rec - pattern) ** 2)))


# --- v0.7.0 charismatic polarizing leader as common-mode noise ---
# (prereg_v0.7.0.md frozen before measuring)
# Generic archetype only: no claim about any real person/party/electorate.

def leader_run(seed, A=1.0, rho=0.9, q=0.10, conformity=0.05,
               barrier=0.0, calibrator=0.0, cal_delay=0, diaspora=0,
               T=200, hysteresis=0, sigma=0.08, anchor_floor=0.0,
               regional=0.0, heal_after=0.0, floor_after=0.0,
               floor_B=0.0, regional_noise=0.0):
    """Leader broadcast as correlated noise source; see prereg v0.7.0.

    Returns dict of metrics. x = belief error vs healthy pattern 0.
    """
    rng = np.random.default_rng(seed)
    Nl = 256
    x = rng.normal(0, 0.05, Nl)
    knowing = np.zeros(Nl, bool)
    knowing[rng.choice(Nl, int(round(q * Nl)), replace=False)] = True
    capture = A / (A + 0.4) if A > 0 else 0.0
    g = 0.12 * capture
    penetration = np.ones(Nl)
    penetration[Nl // 2:] = 1.0 - barrier
    k_ind = 0.10 * (1.0 - capture)
    mean_hist = []
    x_switch = None
    total = T + hysteresis
    for t in range(total):
        leader_on = t < T
        m = x.mean()
        mean_hist.append(m)
        if t == T:
            x_switch = m
        dx = np.zeros(Nl)
        if leader_on:
            dx += g * penetration * (A - x)
        # coupling target: global mean, or regional mean (v0.8 barrier leak)
        if regional:
            mA, mB = x[:Nl//2].mean(), x[Nl//2:].mean()
            m_reg = np.concatenate([np.full(Nl//2, mA), np.full(Nl//2, mB)])
            m_tgt = (1-regional)*m + regional*m_reg
        else:
            m_tgt = m
        dx += conformity * (m_tgt - x)      # conformity reward
        dx += k_ind * (m_tgt - x)           # independent channels
        dx -= 0.25 * knowing * x            # self-knowing anchor
        dx -= anchor_floor * x              # anchor floor every unit
        if floor_B: dx[Nl//2:] -= floor_B * x[Nl//2:]  # anchored healthy side
        if not leader_on:
            dx -= heal_after * m            # post-switch calibrator
            dx -= floor_after * x           # post-switch anchor floor
        if calibrator:
            delayed_mean = mean_hist[max(0, t - cal_delay)]
            dx -= calibrator * delayed_mean  # fact-check broadcast
        if diaspora and leader_on:
            # returning self-knowing carriers anchor in region A
            idx = rng.choice(Nl // 2, diaspora, replace=False)
            dx[idx] -= 0.25 * x[idx]
        common = rng.normal()
        idio = rng.normal(size=Nl)
        noise = np.sqrt(rho) * common + np.sqrt(1.0 - rho) * idio
        if regional_noise:
            # barrier decorrelates common noise across regions
            cA, cB = rng.normal(), rng.normal()
            reg = np.concatenate([np.full(Nl//2, cA), np.full(Nl//2, cB)])
            noise = (1-regional_noise)*noise + regional_noise*(
                np.sqrt(rho)*reg + np.sqrt(1.0-rho)*idio)
        dx += sigma * noise
        x = np.clip(x + dx, -3.0, 3.0)
    mean_hist = np.array(mean_hist)
    late = mean_hist[150:200]
    out = {
        "err": float(np.mean(np.abs(x))),
        "mean_x": float(x.mean()),
        "std_x": float(x.std()),
        "err_knowing": float(np.mean(np.abs(x[knowing])))
        if knowing.any() else float("nan"),
        "err_A": float(np.mean(np.abs(x[:Nl // 2]))),
        "err_B": float(np.mean(np.abs(x[Nl // 2:]))),
        "late_rms_fluct": float(np.sqrt(np.mean((late - late.mean()) ** 2))),
        "late_rms": float(np.sqrt(np.mean(late ** 2))),
    }
    # dominant period of population-mean series, steps 50-200 (FFT)
    series = mean_hist[50:200] - mean_hist[50:200].mean()
    power = np.abs(np.fft.rfft(series)) ** 2
    if len(power) > 2 and power[1:].max() > 0:
        k_peak = 1 + int(np.argmax(power[1:]))
        out["period"] = float(len(series) / k_peak)
    else:
        out["period"] = float("nan")
    if hysteresis and x_switch not in (None, 0.0):
        out["persistence"] = float(x.mean() / x_switch)
    return out


def leader_median(seeds, key, **kw):
    return float(np.median([leader_run(s, **kw)[key] for s in seeds]))
