# A3 on C3: is "one of four" an effect-size statement or a cluster count?
# Register section 4, A3.
import numpy as np

import v2common as V

AID = "A3"
THRESH = ("OVERTURNED if pi at 32 clusters is below 0.50; WEAKENED if pi is in "
          "[0.50, 0.70); SURVIVES if 0.70 or above")
C = V.COUNTRIES["england_wales"]
_, S3 = V.rungs_for("england_wales")["S3"]
NDRAW = 1000


def pi_at(df, k, seed_stream):
    las = np.array(sorted(df.la_code.unique()))
    hits = 0
    for _ in range(NDRAW):
        s = seed_stream.choice(las, size=k, replace=False)
        d = df[df.la_code.isin(s)]
        r = V.fit_gradient(d, C["y"], C["off"], C["expo"], S3, C["cluster"])
        if r is not None and r["ci95"][0] > 1.0:
            hits += 1
    return hits / NDRAW


def run(df):
    g = V.rng()
    return {str(k): pi_at(df, k, g) for k in (32, 98, 286)}


def verdict(p):
    x = p["32"]
    return "OVERTURNED" if x < 0.50 else ("WEAKENED" if x < 0.70 else "SURVIVES")


ew = V.load("england_wales")
real = run(ew)
real_v = verdict(real)

rate0 = V.year_effects(ew, C["y"], C["off"])
off = ew[C["off"]].values.astype(float)
x10 = ew[C["expo"]].values * V.EXPO_MULT

cf = ew.copy()
cf[C["y"]] = V.poisson_draw(off * rate0, V.rng())
cf.to_csv(V.CTRL / "a3_control_false_ew.csv", index=False)
cf_p = run(cf)

ct = ew.copy()
ct[C["y"]] = V.poisson_draw(off * rate0 * np.exp(np.log(1.60) * x10), V.rng())
ct.to_csv(V.CTRL / "a3_control_true_ew.csv", index=False)
ct_p = run(ct)

full = V.fit_gradient(ew, C["y"], C["off"], C["expo"], S3, C["cluster"])
detail = {"draws": NDRAW,
          "real_pi": real, "control_false_pi": cf_p, "control_true_pi": ct_p,
          "ew_S3_full_sample": {"rr": round(full["rr"], 4),
                                "ci95": [round(x, 4) for x in full["ci95"]],
                                "n_areas": full["n_areas"]}}
V.write_part(AID, V.verdict_obj(AID, "C3", {"pi_at_32": real["32"],
                                            "pi_at_98": real["98"],
                                            "pi_at_286": real["286"]},
                                THRESH, real_v, verdict(cf_p), verdict(ct_p),
                                detail))
