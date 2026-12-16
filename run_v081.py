# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import json
from civilization import leader_median
def evaluate(seeds):
    seeds=list(seeds); med=lambda k,**kw: leader_median(seeds,k,**kw)
    base=med("err",A=0); rho0=med("err",A=0,rho=0); floor=med("err",A=0,anchor_floor=0.10)
    rA=med("err_A",barrier=0.9,regional=1,floor_B=0.05); rB=med("err_B",barrier=0.9,regional=1,floor_B=0.05)
    gA=med("err_A",barrier=0.9,floor_B=0.05); gB=med("err_B",barrier=0.9,floor_B=0.05)
    claims={"P1_baseline_ratio":base>2.0*rho0 and rho0<0.18,
      "P2_strong_floor":floor<0.15 and floor<0.40*base,
      "P3_anchored_barrier":rB/rA<0.35 and rB<0.25,
      "P4_leak_ordering":(gB/gA)-(rB/rA)>=0.15}
    return {"baseline":base,"rho0":rho0,"ratio":base/rho0,"floor010":floor,
      "regional_anchored":{"err_A":rA,"err_B":rB,"ratio":rB/rA},
      "global_anchored":{"err_A":gA,"err_B":gB,"ratio":gB/gA},
      "claims":claims,"pass":sum(claims.values()),"total":len(claims)}
if __name__=="__main__":
    out={"primary":evaluate(range(2201,2265)),"robustness":evaluate(range(2301,2365))}
    print(json.dumps(out,indent=2)); json.dump(out,open("results_v0.8.1.json","w"),indent=2)
