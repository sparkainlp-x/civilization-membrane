# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
import civilization as civ

def evaluate(seeds):
    c1_common, c1_indep = civ.c1_common_mode(seeds)
    c2 = civ.c2_every_unit(seeds)
    c3 = civ.c3_reference(seeds)
    ranked = sorted(c3.values(), reverse=True)
    c4 = civ.c4_cycles(seeds)
    periods = [c4[0.15], c4[0.25], c4[0.35]]
    c5 = civ.c5_diversity(seeds)
    claims = {
        "C1": bool(c1_common >= 0.80 and c1_indep <= 0.20),
        "C2": bool(c2["minority"][0] <= 0.10 and c2["every"][0] >= 0.80),
        "C3": bool(max(c3, key=c3.get) == "healthy+knowing"
                   and ranked[0] - ranked[1] >= 0.10),
        "C4": bool(periods[0] > periods[1] > periods[2]),
        "C5": bool(c5["diverse"][0] - c5["homogeneous"][0] >= 0.30),
    }
    return {
        "c1_common_err": c1_common, "c1_independent_err": c1_indep,
        "c2": {k: {"lock": v[0], "median_err": v[1]} for k, v in c2.items()},
        "c3_scores": c3,
        "c4_periods": {str(k): v for k, v in c4.items()},
        "c5": {k: {"recovery": v[0], "median_err": v[1]} for k, v in c5.items()},
        "claims": claims,
        "pass_count": sum(claims.values()),
    }

if __name__ == "__main__":
    primary = evaluate(range(1, 65))
    robust = evaluate(range(201, 265))
    out = {"primary_seeds_1_64": primary, "robustness_seeds_201_264": robust}
    with open("results_v0.1.0.json", "w") as f:
        json.dump(out, f, indent=2)
    print(json.dumps(out, indent=2))
