# A2 on C2, RESTATED by ATTACK-REGISTER-V2 AMENDMENT 1 section A1.2.
# The counted set S excludes `unknown` always and excludes any fuel whose
# LA x year share correlates with offgas_share at |corr| >= 0.95 (mains_gas is
# an affine transform of offgas_share and would reverse by identity).
# Both controls are re-run under the restated condition, same code path.
import json

import numpy as np
import pandas as pd

import v2common as V

AID = "A2"
THRESH = ("counted set S = fuel categories excluding `unknown` and excluding any "
          "with |corr(share_f, offgas_share)| >= 0.95; OVERTURNED if two or more "
          "members of S reverse (S0 at or below 1.000 rising to at or above "
          "1.150); WEAKENED if exactly one; else SURVIVES; A2 deleted and C2 "
          "dropped if len(S) < 3")
CORR_EXCL = 0.95
C = V.COUNTRIES["england_wales"]

# ------------------------------------------------- LA x year fuel shares -----
epc = pd.read_csv(V.PROC / "ew_epc_la_year_band_fuel.csv",
                  dtype={"local_authority": str, "ly": int})
FUEL_VALUES = sorted(epc.fuel.unique())
tot = epc.groupby(["local_authority", "ly"]).n.sum().rename("n_all")
by = epc.groupby(["local_authority", "ly", "fuel"]).n.sum().unstack("fuel").fillna(0.0)
sh = by[FUEL_VALUES].div(tot, axis=0)
sh.columns = ["fsh_" + c for c in sh.columns]
sh = sh.reset_index().rename(columns={"local_authority": "la_code", "ly": "year"})

ew = V.load("england_wales").merge(sh, on=["la_code", "year"], how="inner")
ALLCOLS = ["fsh_" + f for f in FUEL_VALUES]
ew[ALLCOLS + ["offgas_share", "la_code", "year"]].to_csv(
    V.CTRL / "a2_fuel_shares_ew.csv", index=False)


def counted_set(df):
    """Register AMENDMENT A1.2. Same code path for real and both controls."""
    rows, S, excl = [], [], []
    for f in FUEL_VALUES:
        c = "fsh_" + f
        r = float(np.corrcoef(df[c].values, df["offgas_share"].values)[0, 1]) \
            if df[c].std() > 0 else float("nan")
        rows.append({"fuel": f, "mean_share": round(float(df[c].mean()), 6),
                     "min_share": round(float(df[c].min()), 6),
                     "max_share": round(float(df[c].max()), 6),
                     "corr_with_offgas_share": None if np.isnan(r) else round(r, 6)})
        if f == "unknown":
            excl.append({"fuel": f, "reason": "missingness indicator, not a fuel",
                         "corr": rows[-1]["corr_with_offgas_share"]})
        elif not np.isnan(r) and abs(r) >= CORR_EXCL:
            excl.append({"fuel": f, "reason": f"|corr| >= {CORR_EXCL}",
                         "corr": rows[-1]["corr_with_offgas_share"]})
        else:
            S.append(c)
    return rows, S, excl


TAB, S_REAL, EXCL_REAL = counted_set(ew)
print(f"[A2] distinct fuel values ({len(FUEL_VALUES)}): {FUEL_VALUES}")
print(pd.DataFrame(TAB).to_string(index=False))
print(f"[A2] excluded: {EXCL_REAL}")
print(f"[A2] counted set S ({len(S_REAL)}): {S_REAL}")


def sweep(df, cols):
    s0 = V.fit_gradient(df, C["y"], C["off"], C["expo"], [], C["cluster"])
    r = {"S0": s0}
    for c in cols + ["offgas_share", "fsh_mains_gas", "fsh_unknown"]:
        if c in df.columns:
            r[c] = V.fit_gradient(df, C["y"], C["off"], C["expo"], [c], C["cluster"])
    return r


def reversers(r, cols):
    if r["S0"]["rr"] > 1.000:
        return []
    return [c for c in cols if r.get(c) is not None and r[c]["rr"] >= 1.150]


def run(df, tag):
    tab, S, excl = counted_set(df)
    r = sweep(df, S)
    rev = reversers(r, S)
    v = ("OVERTURNED" if len(rev) >= 2 else
         ("WEAKENED" if len(rev) == 1 else "SURVIVES"))
    return {"tag": tag, "counted_set": S, "excluded": excl, "table": tab,
            "rr": {k: round(x["rr"], 4) for k, x in r.items() if x},
            "reversers": rev, "n_counted": len(S), "verdict": v}


real = run(ew, "real")

# ------------------------------------------------------------- CONTROL-FALSE -
g = V.rng()
d_std = ((ew.depriv_pctile - ew.depriv_pctile.mean()) / ew.depriv_pctile.std()).values
rate0 = V.year_effects(ew, C["y"], C["off"])
mu = (ew[C["off"]].values * rate0
      * np.exp(-0.02 * ew[C["expo"]].values * V.EXPO_MULT + 0.5 * d_std))
cf = ew.copy()
cf[C["y"]] = V.poisson_draw(mu, g)
for c in [x for x in ALLCOLS if x != "fsh_unknown"]:       # the seven fuel shares
    m, sd = ew[c].mean(), ew[c].std()
    cf[c] = m + sd * d_std + g.normal(0.0, np.sqrt(0.3 * sd ** 2), len(ew))
cf.to_csv(V.CTRL / "a2v2_control_false_ew.csv", index=False)
cfr = run(cf, "control_false")

# -------------------------------------------------------------- CONTROL-TRUE -
g2 = V.rng()
og = ((ew.offgas_share - ew.offgas_share.mean()) / ew.offgas_share.std()).values
mu = (ew[C["off"]].values * rate0
      * np.exp(np.log(1.20) * ew[C["expo"]].values * V.EXPO_MULT - 3.0 * og))
ct = ew.copy()
ct[C["y"]] = V.poisson_draw(mu, g2)
ct.to_csv(V.CTRL / "a2v2_control_true_ew.csv", index=False)
ctr = run(ct, "control_true")

deleted = len(S_REAL) < 3
V.write_part(AID, V.verdict_obj(
    AID, "C2",
    {"S0": real["rr"]["S0"], "offgas_control": real["rr"]["offgas_share"],
     "counted_set_size": real["n_counted"],
     "n_reversers_in_S": len(real["reversers"])},
    THRESH, real["verdict"], cfr["verdict"], ctr["verdict"],
    {"amendment": "AMENDMENT 1 A1.2, restated counted set",
     "distinct_fuel_values": FUEL_VALUES,
     "unknown_mean_share": round(float(ew["fsh_unknown"].mean()), 6),
     "real": real, "control_false": cfr, "control_true": ctr,
     "attack_deleted_len_S_below_3": bool(deleted),
     "n_obs": int(real["rr"] and V.fit_gradient(ew, C["y"], C["off"], C["expo"],
                                                [], C["cluster"])["n_obs"])}))
print(json.dumps({"S": S_REAL, "real_rr": real["rr"],
                  "cf_rr": cfr["rr"], "ct_rr": ctr["rr"]}, indent=1))
