# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Exp B: moving-mirror self-tracking calibrator in the triad.

Classical toy simulation ONLY; no claim about nature, brains, or
consciousness. See prereg.md (frozen before this code was written).

Replicates civilization-membrane/civilization.py::_role_ablation exactly
(main RNG stream untouched) for the original arm in the nodrift regime;
adds a drifting corrupted channel and a lagged/noisy mirror calibrator
at eta=0.05 (rate-matched), plus a wrong-calibration (rolled target)
control.
"""
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PRIMARY = list(range(43001, 43129))    # 128 fresh seeds
ROBUST = list(range(44001, 44129))     # 128 fresh seeds
BOOT_SEED = 20261227
N_AGENTS = 128
STEPS = 60
SIGMA = 0.03
MIRROR_SEED_OFFSET = 999983
OBS_LAG = 2
OBS_NOISE = 0.10
OBS_EMA = 0.25
SELF_EMA = 0.08
MIRROR_GAMMA = 5.0
MIRROR_ETA = 0.05

CONDS = {"baseline": (False, False, False),
         "observer": (True, False, False),
         "calibrator": (False, True, False),
         "healer": (False, False, True),
         "cal_heal": (False, True, True),
         "triad": (True, True, True)}
VARIANTS = ["original", "eta_matched", "mirror", "wrong_mirror"]
REGIMES = ["nodrift", "drift"]


def bias_at(step, regime):
    """Channel bias vector at a step; drift rotates the corrupt channel."""
    bias = np.zeros(3)
    if regime == "nodrift":
        bias[2] = 1.0
    elif regime == "drift":
        bias[[2, 0, 1][step // 20]] = 1.0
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


def role_ablation(seed, observer, calibrator, healer, variant, regime):
    """_role_ablation with variant/regime factors; main RNG stream exact.

    seed: int; main rng = default_rng(seed) as in the source audit.
    Mirror report noise: separate stream default_rng(seed+999983).
    """
    rng = np.random.default_rng(seed)
    mirror_rng = np.random.default_rng(seed + MIRROR_SEED_OFFSET)
    x = rng.normal(1.0, 0.25, N_AGENTS)
    w = np.full((N_AGENTS, 3), 1.0 / 3.0)
    healthy = np.array([0.5, 0.5, 0.0])
    m_global = np.zeros(3)                 # observer-report EMA (shared)
    m_self = np.zeros((N_AGENTS, 3))       # self-tracking EMA (per agent)
    for step in range(STEPS):
        readings = bias_at(step, regime)[None, :] + \
            rng.normal(0, SIGMA, (N_AGENTS, 3))
        c = np.sum(w * readings, axis=1)
        if calibrator:
            if variant in ("mirror", "wrong_mirror"):
                if observer:
                    report = bias_at(max(0, step - OBS_LAG), regime) + \
                        mirror_rng.normal(0, OBS_NOISE, 3)
                    m_global = m_global + OBS_EMA * (report - m_global)
                    target = mirror_target(m_global)[None, :]
                else:
                    m_self = m_self + SELF_EMA * (readings - m_self)
                    target = mirror_target(m_self)
                if variant == "wrong_mirror":
                    target = np.roll(target, 1, axis=-1)
                w = w + MIRROR_ETA * (target - w)
            elif observer:
                eta = 0.05 if variant == "eta_matched" else 0.20
                w = w + eta * (healthy[None, :] - w)
            else:
                disagree = np.abs(readings - c[:, None])
                w = w * np.exp(-0.05 * disagree)
                w = w / w.sum(axis=1, keepdims=True)
            x = x - 0.01 * (x - c)
        if healer:
            x = x - 0.05 * (x - c)
        x = x + rng.normal(0, 0.001, N_AGENTS)
    return float(np.median(np.abs(x)))


def summarize(med):
    """Log-effects, excess, pair synergy, observer increment from medians."""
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
    errs = {(regime, variant, cond): np.array(
        [role_ablation(s, *CONDS[cond], variant, regime) for s in seeds])
        for regime in REGIMES for variant in VARIANTS for cond in CONDS}
    rng = np.random.default_rng(BOOT_SEED)
    idx = rng.integers(0, len(seeds), size=(4000, len(seeds)))
    boot_med = {k: np.median(v[idx], axis=1) for k, v in errs.items()}

    def boot_summary(regime, variant):
        return [summarize({c: boot_med[(regime, variant, c)][i]
                           for c in CONDS}) for i in range(4000)]

    out = {}
    boots = {}
    for regime in REGIMES:
        out[regime] = {}
        for variant in VARIANTS:
            med = {c: float(np.median(errs[(regime, variant, c)]))
                   for c in CONDS}
            s = summarize(med)
            bs = boot_summary(regime, variant)
            boots[(regime, variant)] = bs
            ex = np.array([b["excess"] for b in bs])
            s["excess_ci95"] = [float(np.percentile(ex, 2.5)),
                                float(np.percentile(ex, 97.5))]
            out[regime][variant] = s

    def diff_ci(fn):
        vals = np.array([fn(i) for i in range(4000)])
        return [float(np.percentile(vals, 2.5)),
                float(np.percentile(vals, 97.5))]

    diffs = {
        "M3_triad_mirror_minus_eta_drift": diff_ci(lambda i:
            boots[("drift", "mirror")][i]["log_effects"]["triad"]
            - boots[("drift", "eta_matched")][i]["log_effects"]["triad"]),
        "M4_excess_mirror_minus_eta_drift": diff_ci(lambda i:
            boots[("drift", "mirror")][i]["excess"]
            - boots[("drift", "eta_matched")][i]["excess"]),
        "M5_cal_mirror_minus_original_drift": diff_ci(lambda i:
            boots[("drift", "mirror")][i]["log_effects"]["calibrator"]
            - boots[("drift", "original")][i]["log_effects"]["calibrator"]),
    }

    nd, dr = out["nodrift"], out["drift"]
    claims = {
        "M1": 1.80 <= nd["original"]["excess"] <= 2.35,
        "M2": (dr["eta_matched"]["log_effects"]["triad"]
               <= nd["eta_matched"]["log_effects"]["triad"] - 0.50),
        "M3": (dr["mirror"]["log_effects"]["triad"]
               >= dr["eta_matched"]["log_effects"]["triad"] + 0.40),
        "M4": dr["mirror"]["excess"] >= dr["eta_matched"]["excess"] + 0.25,
        "M5": (dr["mirror"]["log_effects"]["calibrator"]
               >= dr["original"]["log_effects"]["calibrator"] + 0.20),
        "M6": (dr["mirror"]["log_effects"]["triad"]
               >= dr["original"]["log_effects"]["triad"] + 0.25),
        "M7": (dr["wrong_mirror"]["log_effects"]["triad"]
               <= dr["mirror"]["log_effects"]["triad"] - 0.40),
        "M8": (nd["mirror"]["log_effects"]["triad"]
               >= nd["eta_matched"]["log_effects"]["triad"] - 0.25),
    }
    return {"arms": out, "diff_ci95": diffs, "claims": claims,
            "score": f"{sum(claims.values())}/{len(claims)}"}


def main():
    result = {}
    for label, seeds in [("primary", PRIMARY), ("robustness", ROBUST)]:
        result[label] = run_set(seeds)
        print(label, result[label]["score"], result[label]["claims"])
    with open(os.path.join(HERE, "results.json"), "w") as f:
        json.dump(result, f, indent=1, default=float)
    write_results_md(result)
    print("wrote results.json/results.md")


def write_results_md(r):
    lines = [
        "<!-- SPDX-License-Identifier: AGPL-3.0-only -->",
        "<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->",
        "# Results — Exp B: moving-mirror self-tracking calibrator (triad)",
        "",
        "Prereg frozen first (`prereg.md`, sha256 in `prereg.sha256`).",
        "Classical toy only; no claim about nature, brains, consciousness,",
        "history, or healing. Fresh disjoint seeds: primary 43001-43128,",
        "robustness 44001-44128 (128 each). FAILs kept; bars not moved.",
        "",
    ]
    for label in ("primary", "robustness"):
        d = r[label]
        lines += [f"## {label} — score {d['score']}", "",
                  f"Claims: {d['claims']}", ""]
        for regime in REGIMES:
            lines += [f"### {regime}", "",
                      "| variant | med err base/obs/cal/heal/cal_heal/triad "
                      "| effects obs/cal/heal/cal_heal/triad | excess "
                      "[95% CI] | pair synergy | observer increment |",
                      "|---|---|---|---|---|---|"]
            for variant in VARIANTS:
                a = d["arms"][regime][variant]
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
        lines += ["Key diff 95% CIs (paired bootstrap, 4000):"]
        for k, v in d["diff_ci95"].items():
            lines.append(f"- {k}: [{v[0]:.3f}, {v[1]:.3f}]")
        lines.append("")
    lines += ["## Verdicts and FAIL diagnosis",
              "",
              "See parent report; numbers above are the record. "
              "Diagnosis is post-hoc; bars were not moved."]
    with open(os.path.join(HERE, "results.md"), "w") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
