# A2 on C2: is the English reversal fuel-specific? Register section 4, A2.
import numpy as np
import pandas as pd

import v2common as V

AID = "A2"
THRESH = ("OVERTURNED if two or more of the six non-off-gas single-fuel "
          "controls reverse (S0 at or below 1.000 rising to at or above "
          "1.150); WEAKENED if exactly one does; else SURVIVES")
C = V.COUNTRIES["england_wales"]

epc = pd.read_csv(V.PROC / "ew_epc_la_year_band_fuel.csv",
                  dtype={"local_authority": str, "ly": int})
tot = epc.groupby(["local_authority", "ly"]).n.sum().rename("n_all")
by = epc.groupby(["local_authority", "ly", "fuel"]).n.sum().unstack("fuel").fillna(0.0)
FUELS = [f for f in by.columns if f != "unknown"]          # the seven categories
sh = by[FUELS].div(tot, axis=0)
sh.columns = ["fsh_" + c for c in sh.columns]
sh = sh.reset_index().rename(columns={"local_authority": "la_code", "ly": "year"})

ew = V.load("england_wales").merge(sh, on=["la_code", "year"], how="inner")
FCOLS = ["fsh_" + f for f in FUELS]
NONGAS = [c for c in FCOLS if c != "fsh_mains_gas"]


def sweep(df):
    s0 = V.fit_gradient(df, C["y"], C["off"], C["expo"], [], C["cluster"])
    r = {"S0": s0}
    for c in FCOLS + ["offgas_share"]:
        r[c] = V.fit_gradient(df, C["y"], C["off"], C["expo"], [c], C["cluster"])
    return r


def reversers(r, cols):
    if r["S0"]["rr"] > 1.000:
        return []
    return [c for c in cols if r[c] is not None and r[c]["rr"] >= 1.150]


def verdict(r):
    n = len(reversers(r, NONGAS))
    return "OVERTURNED" if n >= 2 else ("WEAKENED" if n == 1 else "SURVIVES")


real = sweep(ew)
real_v = verdict(real)

# ------------------------------------------------------------- CONTROL-FALSE -
g = V.rng()
d_std = ((ew.depriv_pctile - ew.depriv_pctile.mean()) / ew.depriv_pctile.std()).values
rate0 = V.year_effects(ew, C["y"], C["off"])
mu = (ew[C["off"]].values * rate0
      * np.exp(-0.02 * ew[C["expo"]].values * V.EXPO_MULT + 0.5 * d_std))
cf = ew.copy()
cf[C["y"]] = V.poisson_draw(mu, g)
for c in FCOLS:
    m, sd = ew[c].mean(), ew[c].std()
    cf[c] = m + sd * d_std + g.normal(0.0, np.sqrt(0.3 * sd ** 2), len(ew))
cf.to_csv(V.CTRL / "a2_control_false_ew.csv", index=False)
cf_r = sweep(cf)
cf_v = verdict(cf_r)

# -------------------------------------------------------------- CONTROL-TRUE -
g2 = V.rng()
og = ((ew.offgas_share - ew.offgas_share.mean()) / ew.offgas_share.std()).values
mu = (ew[C["off"]].values * rate0
      * np.exp(np.log(1.20) * ew[C["expo"]].values * V.EXPO_MULT - 3.0 * og))
ct = ew.copy()
ct[C["y"]] = V.poisson_draw(mu, g2)
ct.to_csv(V.CTRL / "a2_control_true_ew.csv", index=False)
ct_r = sweep(ct)
ct_v = verdict(ct_r)

detail = {"fuel_categories": FUELS,
          "real": {k: round(v["rr"], 4) for k, v in real.items() if v},
          "real_reversers": reversers(real, NONGAS),
          "control_false": {k: round(v["rr"], 4) for k, v in cf_r.items() if v},
          "control_false_reversers": reversers(cf_r, NONGAS),
          "control_true": {k: round(v["rr"], 4) for k, v in ct_r.items() if v},
          "control_true_reversers": reversers(ct_r, NONGAS),
          "n_obs": int(real["S0"]["n_obs"]), "n_areas": int(real["S0"]["n_areas"])}

V.write_part(AID, V.verdict_obj(
    AID, "C2",
    {"S0": round(real["S0"]["rr"], 4),
     "offgas_control": round(real["offgas_share"]["rr"], 4),
     "n_nongas_reversers": len(reversers(real, NONGAS))},
    THRESH, real_v, cf_v, ct_v, detail))
