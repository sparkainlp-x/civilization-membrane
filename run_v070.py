# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
import numpy as np
from civilization import leader_median


def evaluate(seeds):
    seeds = list(seeds)
    med = lambda key, **kw: leader_median(seeds, key, **kw)

    err_A1 = med("err", A=1.0)
    err_A03 = med("err", A=0.3)
    err_A0 = med("err", A=0.0)
    fluct_hi = med("late_rms_fluct", rho=0.95)
    fluct_lo = med("late_rms_fluct", rho=0.30)
    q_errs = {q: med("err", q=q) for q in (0.0, 0.10, 0.22, 0.40)}
    std_c20 = med("std_x", conformity=0.20)
    std_c0 = med("std_x", conformity=0.0)
    know_c20 = med("err_knowing", conformity=0.20)
    know_c0 = med("err_knowing", conformity=0.0)
    err_cal = med("err", calibrator=0.05)
    err_obs = med("err")  # observer-only: no correction term
    barrier_A = med("err_A", barrier=0.9)
    barrier_B = med("err_B", barrier=0.9)
    barrier_all = med("err", barrier=0.9)
    diaspora_all = med("err", barrier=0.9, diaspora=4)
    rms_delay = med("late_rms", calibrator=0.5, cal_delay=4)
    rms_immed = med("late_rms", calibrator=0.5, cal_delay=0)
    period_delay = med("period", calibrator=0.5, cal_delay=4)
    persist_q10 = med("persistence", q=0.10, hysteresis=30)
    persist_q40 = med("persistence", q=0.40, hysteresis=30)

    claims = {
        "L1_amplitude_dose": (err_A1 - err_A03 >= 0.25
                              and err_A0 < 0.15),
        "L2_correlation_equal_power": fluct_hi >= 1.4 * fluct_lo,
        "L3_self_knowing_resistance": (
            q_errs[0.0] > q_errs[0.10] > q_errs[0.22] > q_errs[0.40]
            and q_errs[0.40] < 0.65 * q_errs[0.0]),
        "L4_conformity_locks": std_c20 < std_c0 and know_c20 > know_c0,
        "L5_factcheck_vs_observer": err_cal < 0.80 * err_obs,
        "L6_barrier_diaspora": (barrier_B < 0.50 * barrier_A
                                and diaspora_all < barrier_all),
        "L7_delay_cycle": (rms_delay >= 2.0 * rms_immed
                           and 12 <= period_delay <= 26),
        "L8_hysteresis": persist_q10 > 0.35 and persist_q40 < 0.20,
    }
    # exploratory sweep: amplitude x rho x q (labelled exploratory)
    sweep = {}
    for A in (0.3, 1.0):
        for rho in (0.3, 0.95):
            for q in (0.10, 0.40):
                sweep[f"A{A}_rho{rho}_q{q}"] = med(
                    "err", A=A, rho=rho, q=q)
    return {
        "err_A1": err_A1, "err_A03": err_A03, "err_A0": err_A0,
        "fluct_rho095": fluct_hi, "fluct_rho030": fluct_lo,
        "fluct_ratio": fluct_hi / fluct_lo,
        "q_errs": {str(k): v for k, v in q_errs.items()},
        "std_conformity020": std_c20, "std_conformity0": std_c0,
        "err_knowing_c020": know_c20, "err_knowing_c0": know_c0,
        "err_calibrator": err_cal, "err_observer_only": err_obs,
        "barrier_err_A": barrier_A, "barrier_err_B": barrier_B,
        "barrier_err_all": barrier_all,
        "diaspora_err_all": diaspora_all,
        "late_rms_delay4": rms_delay, "late_rms_immediate": rms_immed,
        "period_delay4": period_delay,
        "persistence_q010": persist_q10,
        "persistence_q040": persist_q40,
        "exploratory_sweep_err": sweep,
        "claims": claims, "pass": sum(claims.values()),
        "total": len(claims),
    }


if __name__ == "__main__":
    primary = evaluate(range(1801, 1865))
    robust = evaluate(range(1901, 1965))
    print(json.dumps({"primary": primary, "robustness": robust},
                     indent=2))
    with open("results_v0.7.0.json", "w") as f:
        json.dump({"primary": primary, "robustness": robust}, f,
                  indent=2)
