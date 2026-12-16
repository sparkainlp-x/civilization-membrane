# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
from civilization import leader_median
def evaluate(seeds):
    seeds=list(seeds); med=lambda k,**kw: leader_median(seeds,k,**kw)
    base=med("err",A=0); rho0=med("err",A=0,rho=0)
    floors={str(f):med("err",A=0,anchor_floor=f) for f in (0,0.02,0.05,0.10)}
    gA=med("err_A",barrier=0.9); gB=med("err_B",barrier=0.9); gall=med("err",barrier=0.9)
    rA=med("err_A",barrier=0.9,regional=1); rB=med("err_B",barrier=0.9,regional=1)
    aB=med("err_B",barrier=0.9,regional=1,anchor_floor=0.02)
    aall=med("err",barrier=0.9,regional=1,anchor_floor=0.02)
    pers60={str(q):med("persistence",q=q,hysteresis=60) for q in (0.10,0.22,0.40)}
    plain30=med("persistence",q=0.10,hysteresis=30)
    triad30=med("persistence",q=0.10,hysteresis=30,heal_after=0.05,floor_after=0.02)
    claims={
     "N1_baseline_decomposition": base>2.5*rho0 and rho0<0.18,
     "N2_anchor_floor_baseline": floors["0.05"]<0.18 and floors["0.05"]<0.40*base,
     "N3_barrier_leak": gB/gA>0.65 and rB/rA<0.55,
     "N4_anchored_regional_barrier": aB<0.35 and aall<0.75*gall,
     "N5_persistence_decay": pers60["0.1"]>pers60["0.22"]>pers60["0.4"] and pers60["0.1"]>0.50 and pers60["0.4"]<0.35,
     "N6_post_switch_triad": triad30<0.25 and triad30<0.40*plain30,
     "N7_floor_dose_monotone": floors["0"]>floors["0.02"]>floors["0.05"]>floors["0.1"],
    }
    return {"baseline_rho09":base,"baseline_rho0":rho0,"floors":floors,
      "barrier_global":{"err_A":gA,"err_B":gB,"ratio":gB/gA,"err":gall},
      "barrier_regional":{"err_A":rA,"err_B":rB,"ratio":rB/rA},
      "anchored_regional":{"err_B":aB,"err":aall},
      "persistence60":pers60,"persistence30_plain_q010":plain30,
      "persistence30_triad_q010":triad30,
      "claims":claims,"pass":sum(claims.values()),"total":len(claims)}
if __name__=="__main__":
    out={"primary":evaluate(range(2001,2065)),"robustness":evaluate(range(2101,2165))}
    print(json.dumps(out,indent=2))
    json.dump(out,open("results_v0.8.0.json","w"),indent=2)
