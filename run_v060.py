# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
import numpy as np
from civilization import (messenger_median, messenger_cluster_run,
                          persecution_v060)


def med(vals):
    return float(np.median(vals))


def evaluate(seeds):
    seeds = list(seeds)
    margins = {}
    for dose in (4, 16, 48):
        scatter = messenger_median(seeds, strategy="scatter", dose=dose)
        capital = messenger_median(seeds, strategy="capital", dose=dose)
        margins[dose] = {"scatter": scatter, "capital": capital,
                         "margin": scatter - capital}
    clusters = {c: med([messenger_cluster_run(s, clusters=c)
                        for s in seeds]) for c in (1, 4, 16)}
    hk = med([persecution_v060(s, "holo_knowing") for s in seeds])
    loc = med([persecution_v060(s, "local") for s in seeds])
    hu = med([persecution_v060(s, "holo_unaware") for s in seeds])
    redundancy = {r: med([persecution_v060(s, "local", carriers=32 * r)
                          for s in seeds]) for r in (1, 2, 4, 8)}
    loc2 = med([persecution_v060(s, "local", scale=2.0) for s in seeds])
    hk2 = med([persecution_v060(s, "holo_knowing", scale=2.0)
               for s in seeds])
    claims = {
        "H1_margin_real_modest": margins[16]["margin"] >= 0.08,
        "H2_margin_inverted_U": (margins[16]["margin"]
                                 > margins[4]["margin"]
                                 and margins[16]["margin"]
                                 > margins[48]["margin"]),
        "H3_dispersion_law": (clusters[1] <= clusters[4] <= clusters[16]
                              and clusters[16] - clusters[1] >= 0.08),
        "H4_corrected_persecution_bars": hk < 0.20 and loc > 0.40
        and hu > 0.40,
        "H5_redundancy_law": (redundancy[1] > redundancy[2]
                              > redundancy[4] > redundancy[8]
                              and redundancy[1] - redundancy[8] >= 0.30),
        "H6_scale_law": (1.7 <= loc2 / loc <= 2.3
                         and hk2 / hk < 1.3),
    }
    return {"margins": {str(k): v for k, v in margins.items()},
            "clusters": {str(k): v for k, v in clusters.items()},
            "rmse_holo_knowing": hk, "rmse_local": loc,
            "rmse_holo_unaware": hu,
            "redundancy_rmse": {str(k): v for k, v in redundancy.items()},
            "local_scale2_ratio": loc2 / loc,
            "holo_knowing_scale2_ratio": hk2 / hk,
            "claims": claims, "pass": sum(claims.values()),
            "total": len(claims)}


if __name__ == "__main__":
    primary = evaluate(range(1601, 1665))
    robust = evaluate(range(1701, 1765))
    print(json.dumps({"primary": primary, "robustness": robust},
                     indent=2))
    with open("results_v0.6.0.json", "w") as f:
        json.dump({"primary": primary, "robustness": robust}, f,
                  indent=2)
