# A4 on C4: is the Scottish negative a country fact or two councils?
# Register section 4, A4.
import itertools

import numpy as np

import v2common as V

AID = "A4"
THRESH = ("OVERTURNED if the maximum rate ratio over all pair-drops reaches "
          "1.000 or above; WEAKENED if it reaches 0.900; else SURVIVES")

SC = V.COUNTRIES["scotland"]
EW = V.COUNTRIES["england_wales"]
sc_gas = V.gas_restrict("scotland", V.load("scotland"))
ew_gas = V.gas_restrict("england_wales", V.load("england_wales"))
_, SCC = V.rungs_for("scotland", gas=True)["S3"]
_, EWC = V.rungs_for("england_wales", gas=True)["S3"]


def sweep(df, s, ctrl, ycol=None):
    y = ycol or s["y"]
    areas = sorted(df[s["cluster"]].unique())
    full = V.rr_only(df, y, s["off"], s["gas_expo"], ctrl, s["cluster"])
    one = {}
    for a in areas:
        one[a] = V.rr_only(df[df[s["cluster"]] != a], y, s["off"],
                           s["gas_expo"], ctrl, s["cluster"])
    best, arg = -np.inf, None
    vals = []
    for a, b in itertools.combinations(areas, 2):
        v = V.rr_only(df[~df[s["cluster"]].isin([a, b])], y, s["off"],
                      s["gas_expo"], ctrl, s["cluster"])
        if v is None:
            continue
        vals.append(v)
        if v > best:
            best, arg = v, (a, b)
    return {"full": full, "n_areas": len(areas), "n_pairs": len(vals),
            "max_pair_drop": best, "argmax_pair": arg,
            "min_pair_drop": float(np.min(vals)),
            "leave_one_out_max": max(v for v in one.values() if v is not None)}


def verdict(r):
    m = r["max_pair_drop"]
    return "OVERTURNED" if m >= 1.000 else ("WEAKENED" if m >= 0.900 else "SURVIVES")


real = sweep(sc_gas, SC, SCC)
ab = ["Aberdeen City", "Aberdeenshire"]
real["aberdeen_pair_drop"] = V.rr_only(
    sc_gas[~sc_gas[SC["cluster"]].isin(ab)], SC["y"], SC["off"],
    SC["gas_expo"], SCC, SC["cluster"])
real_v = verdict(real)

# ------------------------------------------------------------- CONTROL-FALSE -
rate = float(sc_gas[SC["y"]].sum() / sc_gas[SC["off"]].sum())
is_ab = sc_gas[SC["cluster"]].isin(ab).values
x10 = sc_gas[SC["gas_expo"]].values * V.EXPO_MULT
offv = sc_gas[SC["off"]].values.astype(float)


def cf_draw(c):
    mu = offv * rate * np.exp(np.where(is_ab, -c * x10, 0.0))
    d = sc_gas.copy()
    d["y_syn"] = V.poisson_draw(mu, V.rng())
    return d


lo, hi = 0.0, 6.0
mid = 0.0
for _ in range(40):
    mid = 0.5 * (lo + hi)
    v = V.rr_only(cf_draw(mid), "y_syn", SC["off"], SC["gas_expo"], SCC,
                  SC["cluster"])
    if abs(v - 0.70) < 0.01:
        break
    if v > 0.70:
        lo = mid
    else:
        hi = mid
cf = cf_draw(mid)
cf.to_csv(V.CTRL / "a4_control_false_scotland.csv", index=False)
cf_r = sweep(cf, SC, SCC, ycol="y_syn")
cf_r["c_star"] = mid
cf_r["target_0.70_hit"] = bool(abs(cf_r["full"] - 0.70) < 0.01)
cf_r["aberdeen_pair_drop"] = V.rr_only(cf[~cf[SC["cluster"]].isin(ab)], "y_syn",
                                       SC["off"], SC["gas_expo"], SCC, SC["cluster"])

# -------------------------------------------------------------- CONTROL-TRUE -
ct = sc_gas.copy()
ct["y_syn"] = V.poisson_draw(offv * rate * np.exp(np.log(0.67) * x10), V.rng())
ct.to_csv(V.CTRL / "a4_control_true_scotland.csv", index=False)
ct_r = sweep(ct, SC, SCC, ycol="y_syn")

ew_r = sweep(ew_gas, EW, EWC)

detail = {"real_scotland": real, "control_false": cf_r, "control_true": ct_r,
          "england_wales_comparator": {
              "full": ew_r["full"], "n_areas": ew_r["n_areas"],
              "n_pairs": ew_r["n_pairs"],
              "range_pair_drops": [ew_r["min_pair_drop"], ew_r["max_pair_drop"]],
              "argmax_pair": ew_r["argmax_pair"]}}

V.write_part(AID, V.verdict_obj(
    AID, "C4",
    {"scotland_within_gas_S3": round(real["full"], 4),
     "max_pair_drop": round(real["max_pair_drop"], 4),
     "argmax_pair": real["argmax_pair"],
     "aberdeen_pair_drop": round(real["aberdeen_pair_drop"], 4),
     "n_pairs": real["n_pairs"]},
    THRESH, real_v, verdict(cf_r), verdict(ct_r), detail,
    cf_built=bool(cf_r["target_0.70_hit"])))
