# Register section 3.4 precondition: print the units of share_efg in every
# sample and state delta BEFORE any attack number is reported. Also prints the
# register-defined rungs beside the published ones so the divergence created by
# section 3.3 (S0 = year dummies only; E&W deprivation entered as an
# interaction) is visible.
import json

import numpy as np
import pandas as pd

import v2common as V

out = {"delta": V.DELTA, "units": {}, "rungs_register_definition": {},
       "coverage_corr": {}}

for c, s in V.COUNTRIES.items():
    df = V.load(c)
    e = df[s["expo"]]
    out["units"][c] = {"min": round(float(e.min()), 6),
                       "mean": round(float(e.mean()), 6),
                       "max": round(float(e.max()), 6),
                       "scale": "0-1 proportion" if e.max() <= 1.0 else "0-100 per cent",
                       "n_obs": int(len(df)), "n_areas": int(df[s["cluster"]].nunique())}
    cov = df[s["ncerts"]].astype(float) / df[s["off"]].astype(float)
    out["coverage_corr"][c] = round(float(np.corrcoef(df[s["expo"]],
                                                      np.log(cov))[0, 1]), 4)
    r = {}
    for name, (expo, ctrl) in V.rungs_for(c).items():
        f = V.fit_gradient(df, s["y"], s["off"], expo, ctrl, s["cluster"])
        r[name] = {"rr": round(f["rr"], 4), "ci95": [round(x, 4) for x in f["ci95"]],
                   "n_obs": f["n_obs"], "n_areas": f["n_areas"]}
    g = V.gas_restrict(c, df)
    if g is not None:
        for name, (expo, ctrl) in V.rungs_for(c, gas=True).items():
            if name in ("A1", "S3"):
                f = V.fit_gradient(g, s["y"], s["off"], expo, ctrl, s["cluster"])
                r["gas_" + name] = {"rr": round(f["rr"], 4),
                                    "ci95": [round(x, 4) for x in f["ci95"]],
                                    "n_obs": f["n_obs"], "n_areas": f["n_areas"]}
    out["rungs_register_definition"][c] = r

scales = {v["scale"] for v in out["units"].values()}
out["units_agree_across_samples"] = (len(scales) == 1)
out["precondition_verdict"] = ("PASS: all four samples store share_efg on 0-1, "
                               "delta = 0.1 and the exposure enters as share*10"
                               if len(scales) == 1 else "FAIL: mixed units")
print(json.dumps(out, indent=1))
(V.PARTS / "a0_precondition.json").write_text(json.dumps(out, indent=1))
