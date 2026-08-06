# A5 on C5: court throughput, not exposure. Register section 4, A5.
import numpy as np

import v2common as V

AID = "A5"
THRESH = ("OVERTURNED if either post window's point estimate exceeds the pre "
          "window's, or its 95pc lower bound is above 1.10; WEAKENED if either "
          "post point is within 0.02 of the pre point; else SURVIVES")
C = V.COUNTRIES["england_wales"]
_, S3 = V.rungs_for("england_wales")["S3"]
WIN = {"pre_2015_2019": lambda y: (y >= 2015) & (y <= 2019),
       "post_early_2022_2023": lambda y: (y >= 2022) & (y <= 2023),
       "post_late_2024_2025": lambda y: (y >= 2024) & (y <= 2025),
       "pre_incl_2020_2021": lambda y: (y >= 2015) & (y <= 2021)}


def windows(df, ycol):
    out = {}
    for k, f in WIN.items():
        d = df[f(df.year)]
        out[k] = V.fit_gradient(d, ycol, C["off"], C["expo"], S3, C["cluster"])
    return out


def verdict(w):
    pre = w["pre_2015_2019"]["rr"]
    posts = [w["post_early_2022_2023"], w["post_late_2024_2025"]]
    if any(p["rr"] > pre or p["ci95"][0] > 1.10 for p in posts):
        return "OVERTURNED"
    if any(abs(p["rr"] - pre) <= 0.02 for p in posts):
        return "WEAKENED"
    return "SURVIVES"


ew = V.load("england_wales")
real = windows(ew, C["y"])
real_v = verdict(real)

rate0 = V.year_effects(ew, C["y"], C["off"])
off = ew[C["off"]].values.astype(float)
x10 = ew[C["expo"]].values * V.EXPO_MULT
yr = ew.year.values
mor = np.where((yr == 2020) | (yr == 2021), 0.15, 1.0)


def draw(beta_by_year):
    mu = off * rate0 * mor * np.exp(beta_by_year * x10)
    d = ew.copy()
    d["y_syn"] = V.poisson_draw(mu, V.rng())
    return d


cf = draw(np.where(yr >= 2022, np.log(1.45), np.log(1.10)))
cf.to_csv(V.CTRL / "a5_control_false_ew.csv", index=False)
cf_w = windows(cf, "y_syn")

ct = draw(np.full(len(ew), np.log(1.175)))
ct.to_csv(V.CTRL / "a5_control_true_ew.csv", index=False)
ct_w = windows(ct, "y_syn")


def brief(w):
    return {k: {"rr": round(v["rr"], 4), "ci95": [round(x, 4) for x in v["ci95"]],
                "n_obs": v["n_obs"], "n_areas": v["n_areas"]} for k, v in w.items()}


V.write_part(AID, V.verdict_obj(
    AID, "C5", brief(real), THRESH, real_v, verdict(cf_w), verdict(ct_w),
    {"control_false": brief(cf_w), "control_true": brief(ct_w)}))
