# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
import numpy as np
from civilization import (messenger_median, persecution_rmse,
                          diaspora_run, anchor_errors)

def evaluate(seeds):
    scatter = messenger_median(seeds, strategy="scatter")
    capital = messenger_median(seeds, strategy="capital")
    word = messenger_median(seeds, strategy="word", dose=32)
    base = messenger_median(seeds, strategy="none", dose=0)
    triad = messenger_median(seeds, strategy="triad", dose=32)
    sweep = {q: messenger_median(seeds, q0=q, strategy="none", dose=0)
             for q in np.arange(0.08, 0.261, 0.02)}
    vals = list(sweep.values())
    jump = max(b - a for a, b in zip(vals, vals[1:]))
    hk = float(np.median([persecution_rmse(s, "holo_knowing") for s in seeds]))
    loc = float(np.median([persecution_rmse(s, "local") for s in seeds]))
    hu = float(np.median([persecution_rmse(s, "holo_unaware") for s in seeds]))
    dia = float(np.median([diaspora_run(s, 2) for s in seeds]))
    dia0 = float(np.median([diaspora_run(s, 0) for s in seeds]))
    minority, every = anchor_errors()
    claims = {
        "M1_scatter_beats_capital": scatter - capital >= 0.20,
        "M2_word_nothing_triad_ignites": abs(word - base) <= 0.02 and triad >= 0.80,
        "M3_threshold_sharp": jump >= 0.50,
        "M4_holographic_recreation": hk < 0.20 and loc > 0.40 and hu > 0.40,
        "M5_diaspora_spread": dia >= 0.50 and dia0 == 0.0,
        "M6_every_unit_anchor": minority > 0.70 and every < 0.30,
    }
    return {"scatter": scatter, "capital": capital, "word": word,
            "baseline": base, "triad": triad,
            "sweep": {f"{q:.2f}": v for q, v in sweep.items()},
            "max_jump": jump, "rmse_holo_knowing": hk, "rmse_local": loc,
            "rmse_holo_unaware": hu, "diaspora_B": dia,
            "diaspora_B_no_migration": dia0, "minority_err": minority,
            "every_unit_err": every, "claims": claims,
            "pass": sum(claims.values()), "total": len(claims)}

if __name__ == "__main__":
    primary = evaluate(range(1401, 1465))
    robust = evaluate(range(1501, 1565))
    print(json.dumps({"primary": primary, "robustness": robust}, indent=2))
    with open("results_v0.5.0.json", "w") as f:
        json.dump({"primary": primary, "robustness": robust}, f, indent=2)
