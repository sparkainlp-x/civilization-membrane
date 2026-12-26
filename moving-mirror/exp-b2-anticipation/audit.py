# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Exp B2: anticipation (pre-positioning) calibrator, triad family.

Classical toy simulation ONLY; no claim about nature, brains, or
consciousness. See prereg.md (frozen, sha256 in prereg.sha256, before
this code was written).

Extends exp-b: evidence-gated timed anticipation (blend toward the
predicted next-phase target in the last 8 steps of each 20-step phase,
enabled only after an observed switch), full-time anticipation
(exp-b's roll+1 "wrong" control relabelled), corrected wrong control
(roll-1, against the rotation), reversed-rotation regime, and a
kappa x horizon sweep. Replicates are vectorized over the seed set
with common random numbers pre-drawn per seed, so all arms are exactly
paired (declared in prereg; no bit-for-bit claim vs exp-b).
"""
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PRIMARY = list(range(49001, 49129))    # 128 fresh seeds
ROBUST = list(range(50001, 50129))     # 128 fresh seeds
BOOT_SEED = 20261228
N_AGENTS = 128
T_MAIN = 60
T_MAX = 180
PHASE = 20
SIGMA = 0.03
MIRROR_SEED_OFFSET = 999983
OBS_LAG = 2
OBS_NOISE = 0.10
OBS_EMA = 0.25
SELF_EMA = 0.08
MIRROR_GAMMA = 5.0
MIRROR_ETA = 0.05
KAPPA_MAIN = 0.01
HEALER_ALPHA = 0.05
REGISTER_THRESH = 0.30
ANTICIP_WINDOW_START = 12              # phase_step >= 12: last 8 steps

CONDS = {"baseline": (False, False, False),
         "observer": (True, False, False),
         "calibrator": (False, True, False),
         "healer": (False, False, True),
         "cal_heal": (False, True, True),
         "triad": (True, True, True)}
VARIANTS = ["original", "eta_matched", "mirror", "anticip_timed",
            "anticip_full", "wrong_against"]
MIRROR_FAMILY = ("mirror", "anticip_timed", "anticip_full",
                 "wrong_against")
REGIMES = ["nodrift", "drift", "drift_rev"]
SWEEP_KAPPAS = [0.01, 0.03, 0.05]
SWEEP_HORIZONS = [60, 120, 180]
SWEEP_VARIANTS = ["original", "eta_matched", "mirror", "anticip_timed"]
SWEEP_CONDS = ["baseline", "calibrator", "healer", "cal_heal", "triad"]


def bias_at(step, regime):
    """Channel bias vector at a step."""
    bias = np.zeros(3)
    if regime == "nodrift":
        bias[2] = 1.0
    elif regime == "drift":
        bias[[2, 0, 1][(step // PHASE) % 3]] = 1.0
    elif regime == "drift_rev":
        bias[[2, 1, 0][(step // PHASE) % 3]] = 1.0
    else:
        raise ValueError(regime)
    return bias


def mirror_target(est):
    """Target weights from estimated bias excess over channel median.

    est: (..., 3). Returns same shape, rows sum to 1.
    """
    excess = np.clip(est - np.median(est, axis=-1, keepdims=True), 0, None)
    t = np.exp(-MIRROR_GAMMA * excess)
    return t / t.sum(axis=-1, keepdims=True)


def register_seen(m, seen):
    """Register argmax channel as observed-corrupt if max(m) > thresh.

    m: (..., 3); seen: (..., 3) bool, updated in place and returned.
    """
    amax = np.argmax(m, axis=-1)
    strong = np.max(m, axis=-1) > REGISTER_THRESH
    idx = tuple(np.indices(amax.shape))
    seen[idx + (amax,)] |= strong
    return seen


def transform_target(target, variant, step, enabled):
    """Anticipation / wrong-control transform of the mirror target.

    target: (..., 3); enabled: (...) bool (evidence gate, anticip_timed
    only). Direction prior is +1 (drift rotation 2->0->1).
    """
    if variant == "mirror":
        return target
    if variant == "anticip_full":
        return np.roll(target, 1, axis=-1)
    if variant == "wrong_against":
        return np.roll(target, -1, axis=-1)
    if variant == "anticip_timed":
        phase_step = step % PHASE
        if phase_step < ANTICIP_WINDOW_START:
            return target
        a = (phase_step - (ANTICIP_WINDOW_START - 1)) / \
            (PHASE - ANTICIP_WINDOW_START)
        blended = (1.0 - a) * target + a * np.roll(target, 1, axis=-1)
        return np.where(enabled[..., None], blended, target)
    raise ValueError(variant)


def make_noise(seeds, t_max=T_MAX):
    """Pre-draw common random numbers per seed (paired across arms)."""
    s = len(seeds)
    x0 = np.empty((s, N_AGENTS))
    read_noise = np.empty((t_max, s, N_AGENTS, 3))
    step_noise = np.empty((t_max, s, N_AGENTS))
    report_noise = np.empty((t_max, s, 3))
    for i, seed in enumerate(seeds):
        rng = np.random.default_rng(seed)
        x0[i] = rng.normal(1.0, 0.25, N_AGENTS)
        read_noise[:, i] = rng.normal(0, SIGMA, (t_max, N_AGENTS, 3))
        step_noise[:, i] = rng.normal(0, 0.001, (t_max, N_AGENTS))
        mrng = np.random.default_rng(seed + MIRROR_SEED_OFFSET)
        report_noise[:, i] = mrng.normal(0, OBS_NOISE, (t_max, 3))
    return {"x0": x0, "read": read_noise, "step": step_noise,
            "report": report_noise}


def simulate(noise, regime, variant, cond, kappa=KAPPA_MAIN, horizon=T_MAIN):
    """Median |x| per replicate. cond = (observer, calibrator, healer)."""
    observer, calibrator, healer = cond
    s = noise["x0"].shape[0]
    x = noise["x0"].copy()
    w = np.full((s, N_AGENTS, 3), 1.0 / 3.0)
    healthy = np.array([0.5, 0.5, 0.0])
    m_global = np.zeros((s, 3))
    m_self = np.zeros((s, N_AGENTS, 3))
    seen_global = np.zeros((s, 3), dtype=bool)
    seen_self = np.zeros((s, N_AGENTS, 3), dtype=bool)
    biases = np.array([bias_at(t, regime) for t in range(horizon)])
    for step in range(horizon):
        readings = biases[step][None, None, :] + noise["read"][step]
        c = np.sum(w * readings, axis=2)
        if calibrator:
            if variant in MIRROR_FAMILY:
                if observer:
                    report = biases[max(0, step - OBS_LAG)][None, :] + \
                        noise["report"][step]
                    m_global = m_global + OBS_EMA * (report - m_global)
                    register_seen(m_global, seen_global)
                    enabled = np.broadcast_to(
                        (seen_global.sum(axis=1) >= 2)[:, None],
                        (s, N_AGENTS))
                    target = np.broadcast_to(
                        mirror_target(m_global)[:, None, :],
                        (s, N_AGENTS, 3))
                else:
                    m_self = m_self + SELF_EMA * (readings - m_self)
                    register_seen(m_self, seen_self)
                    enabled = seen_self.sum(axis=2) >= 2
                    target = mirror_target(m_self)
                target = transform_target(target, variant, step, enabled)
                w = w + MIRROR_ETA * (target - w)
            elif observer:
                eta = 0.05 if variant == "eta_matched" else 0.20
                w = w + eta * (healthy[None, None, :] - w)
            else:
                disagree = np.abs(readings - c[:, :, None])
                w = w * np.exp(-0.05 * disagree)
                w = w / w.sum(axis=2, keepdims=True)
            x = x - kappa * (x - c)
        if healer:
            x = x - HEALER_ALPHA * (x - c)
        x = x + noise["step"][step]
    return np.median(np.abs(x), axis=1)


def summarize(med):
    """Log-effects, excess, pair synergy, observer increment."""
    eff = {k: float(np.log(med["baseline"] / med[k])) for k in CONDS}
    singles = eff["observer"] + eff["calibrator"] + eff["healer"]
    return {
        "median_err": {k: float(v) for k, v in med.items()},
        "log_effects": eff,
        "sum_singles": float(singles),
        "excess": float(eff["triad"] - singles),
        "pair_synergy": float(eff["cal_heal"]
                              - (eff["calibrator"] + eff["healer"])),
        "observer_increment": float(eff["triad"] - eff["cal_heal"]),
    }


def run_set(seeds):
    noise = make_noise(seeds)
    errs = {}
    cache = {}   # conds without calibrator: variant/kappa independent

    def get(regime, variant, cond_name, kappa, horizon):
        key = (regime, variant, cond_name, kappa, horizon)
        if key in errs:
            return errs[key]
        cond = CONDS[cond_name]
        if not cond[1]:
            ckey = (regime, cond_name, horizon)
            if ckey not in cache:
                cache[ckey] = simulate(noise, regime, variant, cond,
                                       kappa, horizon)
            errs[key] = cache[ckey]
        else:
            errs[key] = simulate(noise, regime, variant, cond,
                                 kappa, horizon)
        return errs[key]

    # Main experiment
    main = {}
    for regime in REGIMES:
        main[regime] = {}
        for variant in VARIANTS:
            med = {c: float(np.median(get(regime, variant, c,
                                          KAPPA_MAIN, T_MAIN)))
                   for c in CONDS}
            main[regime][variant] = summarize(med)

    # Kappa / horizon sweep (drift)
    sweep = {}
    for kappa in SWEEP_KAPPAS:
        sweep[str(kappa)] = {}
        for horizon in SWEEP_HORIZONS:
            sweep[str(kappa)][str(horizon)] = {}
            for variant in SWEEP_VARIANTS:
                med = {c: float(np.median(get("drift", variant, c,
                                              kappa, horizon)))
                       for c in SWEEP_CONDS}
                med["observer"] = med["baseline"]  # exact null (tested)
                sweep[str(kappa)][str(horizon)][variant] = summarize(med)

    # Paired bootstrap
    rng = np.random.default_rng(BOOT_SEED)
    idx = rng.integers(0, len(seeds), size=(4000, len(seeds)))
    boot_med = {k: np.median(v[idx], axis=1) for k, v in errs.items()}

    def boot_eff(regime, variant, cond, kappa=KAPPA_MAIN, horizon=T_MAIN):
        base = boot_med[(regime, variant, "baseline", kappa, horizon)]
        return np.log(base / boot_med[(regime, variant, cond,
                                       kappa, horizon)])

    def boot_excess(regime, variant, kappa=KAPPA_MAIN, horizon=T_MAIN):
        return (boot_eff(regime, variant, "triad", kappa, horizon)
                - boot_eff(regime, variant, "observer", kappa, horizon)
                - boot_eff(regime, variant, "calibrator", kappa, horizon)
                - boot_eff(regime, variant, "healer", kappa, horizon)) \
            if horizon == T_MAIN and kappa == KAPPA_MAIN else \
            (boot_eff(regime, variant, "triad", kappa, horizon)
             - boot_eff(regime, variant, "calibrator", kappa, horizon)
             - boot_eff(regime, variant, "healer", kappa, horizon))

    for regime in REGIMES:
        for variant in VARIANTS:
            ex = boot_excess(regime, variant)
            main[regime][variant]["excess_ci95"] = [
                float(np.percentile(ex, 2.5)),
                float(np.percentile(ex, 97.5))]

    def ci(vals):
        return [float(np.percentile(vals, 2.5)),
                float(np.percentile(vals, 97.5))]

    diffs = {
        "N3_rescue_anticip_minus_eta_drift": ci(
            boot_eff("drift", "anticip_timed", "triad")
            - boot_eff("drift", "eta_matched", "triad")),
        "N4_anticip_minus_mirror_drift": ci(
            boot_eff("drift", "anticip_timed", "triad")
            - boot_eff("drift", "mirror", "triad")),
        "N5_excess_anticip_minus_eta_drift": ci(
            boot_excess("drift", "anticip_timed")
            - boot_excess("drift", "eta_matched")),
        "N6_wrong_against_minus_anticip_drift": ci(
            boot_eff("drift", "wrong_against", "triad")
            - boot_eff("drift", "anticip_timed", "triad")),
        "N7_anticip_minus_mirror_drift_rev": ci(
            boot_eff("drift_rev", "anticip_timed", "triad")
            - boot_eff("drift_rev", "mirror", "triad")),
        "N8_wrong_against_minus_mirror_drift_rev": ci(
            boot_eff("drift_rev", "wrong_against", "triad")
            - boot_eff("drift_rev", "mirror", "triad")),
        "N14_anticip_full_minus_mirror_drift": ci(
            boot_eff("drift", "anticip_full", "triad")
            - boot_eff("drift", "mirror", "triad")),
        "N11_cal_gain_mirror_minus_heuristic_k0.05_T60": ci(
            boot_eff("drift", "mirror", "calibrator", 0.05, 60)
            - boot_eff("drift", "original", "calibrator", 0.05, 60)),
        "N13_rescue_T120_k0.01": ci(
            boot_eff("drift", "anticip_timed", "triad", 0.01, 120)
            - boot_eff("drift", "eta_matched", "triad", 0.01, 120)),
    }
    for horizon in SWEEP_HORIZONS:
        diffs[f"cal_gain_k0.01_T{horizon}"] = ci(
            boot_eff("drift", "mirror", "calibrator", 0.01, horizon)
            - boot_eff("drift", "original", "calibrator", 0.01, horizon))
        diffs[f"rescue_k0.01_T{horizon}"] = ci(
            boot_eff("drift", "anticip_timed", "triad", 0.01, horizon)
            - boot_eff("drift", "eta_matched", "triad", 0.01, horizon))

    nd, dr, rv = main["nodrift"], main["drift"], main["drift_rev"]
    sw = sweep
    cal_gain_k01 = [
        sw["0.01"][str(h)]["mirror"]["log_effects"]["calibrator"]
        - sw["0.01"][str(h)]["original"]["log_effects"]["calibrator"]
        for h in SWEEP_HORIZONS]
    claims = {
        "N1": 1.80 <= nd["original"]["excess"] <= 2.35,
        "N2": (dr["eta_matched"]["log_effects"]["triad"]
               <= nd["eta_matched"]["log_effects"]["triad"] - 0.50),
        "N3": (dr["anticip_timed"]["log_effects"]["triad"]
               >= dr["eta_matched"]["log_effects"]["triad"] + 0.40),
        "N4": (dr["anticip_timed"]["log_effects"]["triad"]
               >= dr["mirror"]["log_effects"]["triad"] + 0.10),
        "N5": dr["anticip_timed"]["excess"] >= dr["eta_matched"]["excess"] + 0.25,
        "N6": (dr["wrong_against"]["log_effects"]["triad"]
               <= dr["anticip_timed"]["log_effects"]["triad"] - 0.40),
        "N7": (rv["anticip_timed"]["log_effects"]["triad"]
               <= rv["mirror"]["log_effects"]["triad"] + 0.05),
        "N8": (rv["wrong_against"]["log_effects"]["triad"]
               >= rv["mirror"]["log_effects"]["triad"] + 0.10),
        "N9": (nd["anticip_timed"]["log_effects"]["triad"]
               >= nd["eta_matched"]["log_effects"]["triad"] - 0.25),
        "N10": max(cal_gain_k01) <= 0.10,
        "N11": (sw["0.05"]["60"]["mirror"]["log_effects"]["calibrator"]
                >= sw["0.05"]["60"]["original"]["log_effects"]["calibrator"]
                + 0.20),
        "N12": (sw["0.05"]["60"]["mirror"]["log_effects"]["calibrator"]
                >= sw["0.01"]["60"]["mirror"]["log_effects"]["calibrator"]
                + 0.30),
        "N13": (sw["0.01"]["120"]["anticip_timed"]["log_effects"]["triad"]
                - sw["0.01"]["120"]["eta_matched"]["log_effects"]["triad"]
                >= 0.40),
        "N14": (dr["anticip_full"]["log_effects"]["triad"]
                >= dr["mirror"]["log_effects"]["triad"] + 0.10),
    }
    return {"main": main, "sweep": sweep, "diff_ci95": diffs,
            "claims": claims,
            "score": f"{sum(claims.values())}/{len(claims)}"}


def main():
    result = {}
    for label, seeds in [("primary", PRIMARY), ("robustness", ROBUST)]:
        result[label] = run_set(seeds)
        print(label, result[label]["score"], result[label]["claims"],
              flush=True)
    with open(os.path.join(HERE, "results.json"), "w") as f:
        json.dump(result, f, indent=1, default=float)
    write_results_md(result)
    print("wrote results.json/results.md")


def write_results_md(r):
    lines = [
        "<!-- SPDX-License-Identifier: AGPL-3.0-only -->",
        "<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->",
        "# Results — Exp B2: anticipation calibrator (triad family)",
        "",
        "Prereg frozen first (`prereg.md`, sha256 in `prereg.sha256`).",
        "Classical toy only; no claim about nature, brains, consciousness,",
        "history, or healing. Fresh disjoint seeds: primary 49001-49128,",
        "robustness 50001-50128 (128 each). FAILs kept; bars not moved.",
        "Exp-b M3/M5/M7 remain FAILs; B2 bars are new (N1-N14).",
        "",
    ]
    for label in ("primary", "robustness"):
        d = r[label]
        lines += [f"## {label} — score {d['score']}", "",
                  f"Claims: {d['claims']}", ""]
        for regime in REGIMES:
            lines += [f"### main T=60 kappa=0.01 — {regime}", "",
                      "| variant | med err base/obs/cal/heal/cal_heal/triad "
                      "| effects obs/cal/heal/cal_heal/triad | excess "
                      "[95% CI] | pair synergy | observer increment |",
                      "|---|---|---|---|---|---|"]
            for variant in VARIANTS:
                a = d["main"][regime][variant]
                med = "/".join(f"{a['median_err'][c]:.3f}" for c in CONDS)
                eff = "/".join(f"{a['log_effects'][c]:.3f}" for c in
                               ("observer", "calibrator", "healer",
                                "cal_heal", "triad"))
                lines.append(
                    f"| {variant} | {med} | {eff} | {a['excess']:.3f} "
                    f"[{a['excess_ci95'][0]:.3f},{a['excess_ci95'][1]:.3f}] "
                    f"| {a['pair_synergy']:.3f} "
                    f"| {a['observer_increment']:.3f} |")
            lines.append("")
        lines += ["### kappa x horizon sweep (drift): triad / cal-alone "
                  "/ excess", "",
                  "| kappa | T | " + " | ".join(SWEEP_VARIANTS) + " |",
                  "|---|---|" + "---|" * len(SWEEP_VARIANTS)]
        for kappa in SWEEP_KAPPAS:
            for horizon in SWEEP_HORIZONS:
                cells = []
                for variant in SWEEP_VARIANTS:
                    a = d["sweep"][str(kappa)][str(horizon)][variant]
                    cells.append(
                        f"{a['log_effects']['triad']:.3f} / "
                        f"{a['log_effects']['calibrator']:.3f} / "
                        f"{a['excess']:.3f}")
                lines.append(f"| {kappa} | {horizon} | "
                             + " | ".join(cells) + " |")
        lines += ["", "Key diff 95% CIs (paired bootstrap, 4000):"]
        for k, v in d["diff_ci95"].items():
            lines.append(f"- {k}: [{v[0]:.3f}, {v[1]:.3f}]")
        lines.append("")
    lines += ["## Verdicts and FAIL diagnosis",
              "",
              "Diagnosis appended post-hoc below the generated tables; "
              "bars were not moved. (Re-running audit.py regenerates "
              "the tables above and drops the appended diagnosis.)"]
    with open(os.path.join(HERE, "results.md"), "w") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
