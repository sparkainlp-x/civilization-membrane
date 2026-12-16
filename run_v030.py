# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""v0.3.0 spatial-temporal trauma geography (prereg frozen first)."""
import json
import civilization as civ

PRIMARY = list(range(701, 765))
ROBUST = list(range(801, 865))


def evaluate(seeds):
    e1 = civ.e1_propagation(seeds)
    contain, diversity = civ.e2_barriers(seeds)
    e3 = civ.e3_diaspora(seeds)
    e4 = civ.e4_delay_geography(seeds)
    peaks, recs, r2 = civ.e5_epicentre(seeds)
    fixed, adaptive = civ.e6_border(seeds)

    claims = {}
    claims["E1"] = bool(
        e1[0.05][0] > e1[0.10][0] > e1[0.20][0]
        and 1.6 <= e1[0.05][0] / e1[0.10][0] <= 2.5
        and 1.6 <= e1[0.10][0] / e1[0.20][0] <= 2.5
        and e1[0.05][1] < e1[0.10][1] < e1[0.20][1]
        and 1.2 <= e1[0.20][1] / e1[0.05][1] <= 2.0)
    claims["E2"] = bool(
        contain[0.01] <= 0.20 * contain[1.0]
        and diversity[0.01] >= 0.90 * 1.4
        and diversity[1.0] <= 0.75 * 1.4
        and diversity[0.01] / diversity[1.0] >= 1.25)
    claims["E3"] = bool(
        e3[0][0] > e3[2][0] > e3[8][0]
        and e3[0][1] < e3[2][1] < e3[8][1]
        and e3[8][0] <= 0.70 * e3[0][0]
        and e3[8][1] >= 0.15 and e3[0][1] <= 0.02
        and e3[8][2] >= 0.30 and e3[0][2] <= 0.05)
    claims["E4"] = bool(
        e4["diverse"][0] <= 0.45 * e4["uniform"][0]
        and e4["diverse"][1] < e4["uniform"][1])
    claims["E5"] = bool(
        all(peaks[i] > peaks[i + 1] for i in range(4))
        and r2 >= 0.80
        and recs[0] >= 2 * recs[3]
        and all(recs[i] >= recs[i + 1] for i in range(4)))
    claims["E6"] = bool(
        all(fixed[i] <= fixed[i + 1] for i in range(4))
        and fixed[0] <= 0.50 * fixed[4]
        and adaptive[0] <= 0.75 * fixed[0])

    detail = {
        "E1_arrival_radius": {str(k): v for k, v in e1.items()},
        "E2_contain_right_mean": {str(k): v for k, v in contain.items()},
        "E2_diversity_L1": {str(k): v for k, v in diversity.items()},
        "E3_left_right_wleft": {str(k): v for k, v in e3.items()},
        "E4_meanRMS_cellRMS": e4,
        "E5_peaks": peaks.tolist(), "E5_recovery": recs.tolist(),
        "E5_logpeak_R2": r2,
        "E6_fixed_recovery_cols15_13_11_7_1": fixed.tolist(),
        "E6_adaptive_recovery": adaptive.tolist(),
    }
    return claims, detail


def exploratory(seeds):
    """Labelled exploratory sweeps, not claims."""
    out = {}
    # barrier strength sweep (containment)
    out["beta_sweep_note"] = "see E2; beta in {1, 0.01} in claims"
    # E4 coupling resynchronisation
    for D in (0.0, 0.02, 0.05, 0.10):
        e4 = civ.e4_delay_geography(seeds[:32], D=D)
        out[f"E4_coupling_D{D}_diverse_over_uniform"] = (
            e4["diverse"][0] / e4["uniform"][0] if e4["uniform"][0] else None)
    # shock size sweep (E5 peaks/recovery)
    for r in (2.0, 6.0):
        peaks, recs, r2 = civ.e5_epicentre(seeds[:32], shock_r=r)
        out[f"E5_shock_r{r}"] = {"peaks": peaks.tolist(),
                                 "recovery": recs.tolist(), "R2": r2}
    return out


if __name__ == "__main__":
    claims_p, detail_p = evaluate(PRIMARY)
    claims_r, detail_r = evaluate(ROBUST)
    expl = exploratory(PRIMARY)
    result = {"claims_primary": claims_p, "claims_robust": claims_r,
              "detail_primary": detail_p, "detail_robust": detail_r,
              "exploratory": expl}
    print(json.dumps(result, indent=2, default=float))
    with open("results_v0.3.0.json", "w") as f:
        json.dump(result, f, indent=2, default=float)
    npass = sum(claims_p.values())
    print(f"\nv0.3.0: {npass}/6 PASS primary, "
          f"{sum(claims_r.values())}/6 robust")
