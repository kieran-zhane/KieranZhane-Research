# A6 on C6: do the MDEs survive a wild cluster bootstrap? Register section 4, A6.
# Rademacher weights at cluster level, 999 replications, SEED=0, null imposed on
# the exposure coefficient. For a Poisson GLM the null-imposed wild cluster
# bootstrap is implemented on the score (a wild bootstrap of the cluster score
# vector with a one-step Newton update), because a wild resampling of the count
# itself can produce negative outcomes. Recorded as a deviation.
import numpy as np
import pandas as pd
import statsmodels.api as sm

import v2common as V

AID = "A6"
THRESH = ("OVERTURNED if the French bootstrap MDE exceeds 1.15, or if the "
          "Scottish or Dutch bootstrap MDE falls below 1.15; WEAKENED if the "
          "French MDE lies in (1.084, 1.15]; else SURVIVES")
REPS = 999


def wild_boot(df, y, off, expo, controls, cluster):
    d = df.dropna(subset=[y, off, expo] + list(controls)).copy()
    d = d[d[off] > 0]
    X = V.design(d, expo, controls)
    X = X[X.columns[(X.std(axis=0) > 0) | (X.columns == "const")]]
    cols = list(X.columns)
    j = cols.index("expo10")
    Xr = X.drop(columns="expo10")
    o = np.log(d[off].astype(float).values)
    yv = d[y].astype(float).values
    rr = sm.GLM(yv, Xr, family=sm.families.Poisson(), offset=o).fit()
    mu = np.asarray(rr.fittedvalues)
    Xa = X.to_numpy(dtype=float)
    A = Xa.T @ (Xa * mu[:, None])
    Ainv = np.linalg.pinv(A)
    resid = yv - mu
    S = Xa * resid[:, None]
    gidx = pd.factorize(d[cluster])[0]
    G = gidx.max() + 1
    Sg = np.zeros((G, Xa.shape[1]))
    np.add.at(Sg, gidx, S)
    meat = Sg.T @ Sg
    se_r = float(np.sqrt((Ainv @ meat @ Ainv)[j, j]))
    g = V.rng()
    w = g.choice(np.array([-1.0, 1.0]), size=(REPS, G))
    B = (w @ Sg) @ Ainv.T
    bstar = B[:, j]
    se_boot = float(np.std(bstar, ddof=1))
    q = float(np.percentile(np.abs(bstar / se_r), 97.5))
    full = V.fit_gradient(d, y, off, expo, controls, cluster)
    return {"beta": full["beta_per10pp"], "se_analytic": full["se"],
            "se_boot": se_boot, "reps": REPS, "n_clusters": int(G),
            "mde_analytic": float(np.exp(2.802 * full["se"])),
            "mde_boot": float(np.exp(2.802 * se_boot)),
            "sym_boot_ci95": [float(np.exp(full["beta_per10pp"] - q * full["se"])),
                              float(np.exp(full["beta_per10pp"] + q * full["se"]))]}


def leg(country, df=None, ycol=None, cluster=None):
    s = V.COUNTRIES[country]
    d = V.load(country) if df is None else df
    _, ctrl = V.rungs_for(country)["S3"]
    return wild_boot(d, ycol or s["y"], s["off"], s["expo"], ctrl,
                     cluster or s["cluster"])


def verdict(fr_mde, sc_mde=None, nl_mde=None):
    if fr_mde > 1.15:
        return "OVERTURNED"
    if sc_mde is not None and (sc_mde < 1.15 or nl_mde < 1.15):
        return "OVERTURNED"
    return "WEAKENED" if fr_mde > 1.084 else "SURVIVES"


real = {c: leg(c) for c in ("england_wales", "scotland", "france", "netherlands")}
real_v = verdict(real["france"]["mde_boot"], real["scotland"]["mde_boot"],
                 real["netherlands"]["mde_boot"])

# ---------------------------------------------------------------- controls ---
FR = V.COUNTRIES["france"]
fr = V.load("france")
rate0 = V.year_effects(fr, FR["y"], FR["off"])
deps = np.array(sorted(fr.dep_code.unique()))

g = V.rng()
pick = set(g.choice(deps, size=12, replace=False))
cf = fr[fr.dep_code.isin(pick)].copy()
cf["y_syn"] = V.poisson_draw(cf[FR["off"]].values * rate0[fr.dep_code.isin(deps)
                                                          & fr.dep_code.isin(pick)],
                             V.rng())
cf.to_csv(V.CTRL / "a6_control_false_france12.csv", index=False)
cf_r = leg("france", cf, "y_syn")

parts = []
g2 = V.rng()
for k in range(4):
    p = fr.copy()
    p["dep_code"] = p.dep_code + f"_r{k}"
    p["y_syn"] = V.poisson_draw(p[FR["off"]].values * rate0, g2)
    parts.append(p)
ct = pd.concat(parts, ignore_index=True)
ct.to_csv(V.CTRL / "a6_control_true_france_x4.csv", index=False)
ct_r = leg("france", ct, "y_syn")


def brief(r):
    return {k: (round(v, 5) if isinstance(v, float) else
                ([round(x, 4) for x in v] if isinstance(v, list) else v))
            for k, v in r.items()}


V.write_part(AID, V.verdict_obj(
    AID, "C6",
    {c: {"mde_analytic": round(real[c]["mde_analytic"], 4),
         "mde_boot": round(real[c]["mde_boot"], 4),
         "n_clusters": real[c]["n_clusters"]} for c in real},
    THRESH, real_v, verdict(cf_r["mde_boot"]), verdict(ct_r["mde_boot"]),
    {"real": {c: brief(real[c]) for c in real},
     "control_false_france_12_deps": brief(cf_r),
     "control_true_france_replicated_x4": brief(ct_r),
     "control_verdicts_use_the_french_clause_only": True}))
