# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
import civilization as civ

def evaluate(seeds):
    d1 = civ.d1_period_law(seeds)
    cells_ok = all(abs(m - a) / a <= 0.07 for m, a in d1.values())
    near = all(abs(d1[(d, 0.95)][0] - (4 * d + 2)) / (4 * d + 2) <= 0.10
               for d in (1, 2, 4, 8))
    mono = d1[(4, 0.5)][0] > d1[(4, 0.8)][0] > d1[(4, 0.95)][0]
    d2 = civ.d2_resonance(seeds)
    d3 = civ.d3_damping(seeds)
    d4 = civ.d4_context(seeds)
    d5 = civ.d5_independent(seeds)
    claims = {
        "D1": bool(cells_ok and near and mono),
        "D2": bool(d2["strong"] >= 3 and d2["weak"] <= 0.5),
        "D3": bool(d3["plain"] > 300 and d3["anchor"] <= 100
                   and d3["diverse"] <= 100),
        "D4": bool(d4["tagged"][0] / d4["single"][0] <= 0.25
                   and d4["tagged"][1] / d4["single"][1] <= 0.35),
        "D5": bool(d5["independent"] / d5["shared"] <= 0.35),
    }
    return {
        "d1_periods": {f"d{d}_k{frac}kc": {"measured": m, "analytic": a}
                       for (d, frac), (m, a) in sorted(d1.items())},
        "d2_amplitude_ratios": d2,
        "d3_settling_steps": d3,
        "d4_context": {k: {"mean_err": v[0], "peak_err": v[1]}
                       for k, v in d4.items()},
        "d5_late_rms": d5,
        "claims": claims,
        "pass_count": sum(claims.values()),
    }

if __name__ == "__main__":
    out = {"primary_seeds_301_364": evaluate(range(301, 365)),
           "robustness_seeds_401_464": evaluate(range(401, 465))}
    with open("results_v0.2.0.json", "w") as f:
        json.dump(out, f, indent=2)
    print(json.dumps(out, indent=2))
