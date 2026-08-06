"""A1. The band-exclusion sentence. Target: the abstract.

Derives s from the published HEE T4.4 scheme matrices and f from the only
computable lower anchor in open data (the unconditional LILEE rate), then
asks whether any admissible (s, f) puts the reclassification floor inside the
achieved interval.

Positive controls are built and run first.
"""
import json
import os

import numpy as np
import pandas as pd

import _common as C
from _sweep import Cell, absorb_many

SEED = 0
BOOT_SEED = 11
B_BOOT = 999
SIGMA = 1.0344
NREP = 200
QUOTED_FLOOR = 0.87

rt = json.load(open(os.path.join(C.PROC, "redteam_summary.json")))
d = C.lilee_frame()
IMD_X, BFP_X = C.imd_x(d), C.bfp_x(d)
d = d.reset_index(drop=True)

SPECS = {"clean_controls": IMD_X, "full_battery": IMD_X + BFP_X}
cells = {k: Cell(d, C.X, v, ["la_code", "region_year"])
         for k, v in SPECS.items()}

# --------------------------------------------------------------------------
# Bootstrap designs: 999 pairs-cluster draws, built once and reused
# --------------------------------------------------------------------------
las = d["la_code"].unique()
by_la = {la: g.index.to_numpy() for la, g in d.groupby("la_code")}
rng_b = np.random.default_rng(BOOT_SEED)
DRAWS = []
for _ in range(B_BOOT):
    pick = rng_b.choice(las, size=len(las), replace=True)
    rows = np.concatenate([by_la[la] for la in pick])
    bid = np.concatenate([np.full(len(by_la[la]), k)
                          for k, la in enumerate(pick)])
    DRAWS.append((rows, bid))
print(f"  built {len(DRAWS)} bootstrap draws (seed {BOOT_SEED})")


def boot_xres(ctrl_cols):
    """Residualised treatment for every bootstrap draw, computed once."""
    out = []
    la_all = d["la_code"].astype(str).to_numpy()
    ry_all = d["region_year"].astype(str).to_numpy()
    Xall = d[[C.X] + ctrl_cols].to_numpy(float)
    for rows, _ in DRAWS:
        sub = Xall[rows]
        g1 = np.unique(la_all[rows], return_inverse=True)[1]
        g2 = np.unique(ry_all[rows], return_inverse=True)[1]
        groups = [(g1, int(g1.max() + 1)), (g2, int(g2.max() + 1))]
        M = absorb_many(sub.copy(), groups)
        xr, Cr = M[:, 0].copy(), M[:, 1:]
        if Cr.shape[1]:
            proj = np.linalg.pinv(Cr.T @ Cr) @ Cr.T
            xr = xr - Cr @ (proj @ xr)
        out.append((rows, xr, float(xr @ xr)))
    return out


BOOT = {k: boot_xres(v) for k, v in SPECS.items()}
print("  bootstrap designs residualised")


def boot_coefs(spec, y):
    """b for every draw given a raw outcome vector (FWL identity)."""
    return np.array([float(xr @ y[rows] / den) if den > 0 else np.nan
                     for rows, xr, den in BOOT[spec]])


def exclusion(spec, y, floor=QUOTED_FLOOR):
    est = cells[spec].fit(y)
    L = float(est["coef"] - 1.96 * est["se"])
    reps = boot_coefs(spec, y)
    n_below = int((reps <= -floor).sum())
    lo = float(np.percentile(reps, 2.5))
    return {"coef": float(est["coef"]), "se": float(est["se"]),
            "L_analytic": L, "L_boot_pct": lo,
            "boot_se": float(np.std(reps, ddof=1)),
            "n_draws_at_or_below_floor": n_below,
            "excluded": bool(n_below == 0 and L > -floor)}


# ==========================================================================
# Positive controls
# ==========================================================================
la_i = np.unique(d["la_code"].astype(str), return_inverse=True)[1]
yr_i = np.unique(d["year"].astype(str), return_inverse=True)[1]
D = np.hstack([np.eye(la_i.max() + 1)[la_i],
               np.eye(yr_i.max() + 1)[yr_i][:, 1:]])
cf, *_ = np.linalg.lstsq(D, d["fp_rate"].to_numpy(float), rcond=None)
yhat = D @ cf
x_real = d[C.X].to_numpy(float)
imd = d["imd_avg_score"].to_numpy(float)
rng = np.random.default_rng(SEED)
EPS = rng.normal(0.0, SIGMA, size=(len(d), NREP))


def run_control(beta_vec, tag):
    Y = yhat[:, None] + beta_vec[:, None] * x_real[:, None] + EPS
    out = {}
    for spec in SPECS:
        est = cells[spec].fit(Y)
        Lan = est["coef"] - 1.96 * est["se"]
        nb = np.array([int((boot_coefs(spec, Y[:, r]) <= -QUOTED_FLOOR).sum())
                       for r in range(NREP)])
        excl = (nb == 0) & (Lan > -QUOTED_FLOOR)
        out[spec] = {"mean_coef": float(np.mean(est["coef"])),
                     "mean_L_analytic": float(np.mean(Lan)),
                     "mean_draws_at_or_below_floor": float(np.mean(nb)),
                     "share_excluded": float(np.mean(excl)),
                     "share_not_excluded": float(np.mean(~excl))}
        print(f"    [{tag}/{spec}] mean b {np.mean(est['coef']):+.3f}, "
              f"mean L {np.mean(Lan):+.3f}, share excluded "
              f"{np.mean(excl):.3f}")
    return out


print("\n  A1 positive control, claim FALSE (rate registers the floor, "
      "IMD-loaded -0.87):")
beta_false = -QUOTED_FLOOR * imd / imd.mean()
ctrl_false = run_control(beta_false, "FALSE")
ctrl_false["passes"] = bool(
    ctrl_false["clean_controls"]["share_not_excluded"] >= 0.80)

print("  A1 positive control, claim TRUE (zero effect):")
ctrl_true = run_control(np.zeros(len(d)), "TRUE")
ctrl_true["passes"] = bool(
    ctrl_true["clean_controls"]["share_excluded"] >= 0.95)

admissible = bool(ctrl_false["passes"] and ctrl_true["passes"])
print(f"\n  A1 controls: FALSE not-excluded >= 0.80 = {ctrl_false['passes']}, "
      f"TRUE excluded >= 0.95 = {ctrl_true['passes']} -> "
      f"admissible = {admissible}")

# ==========================================================================
# Step 1. B_star
# ==========================================================================
y_real = d["fp_rate"].to_numpy(float)
real = {spec: exclusion(spec, y_real) for spec in SPECS}
limits = {f"{spec}_{k}": real[spec][k]
          for spec in SPECS for k in ("L_analytic", "L_boot_pct")}
B_star = float(max(abs(v) for v in limits.values() if v < 0))
print(f"\n  step 1 limits {json.dumps({k: round(v, 4) for k, v in limits.items()})}")
print(f"  B_star = {B_star:.4f} pp")

# ==========================================================================
# Steps 2 to 4. Derived (s, f) space
# ==========================================================================
per_scheme = rt["J_inputs"]["grant_scheme_analogue"]["per_scheme"]
S_SET = sorted(float(v["share_crossing_to_C_plus"]) for v in per_scheme.values())
print(f"  derived s from {len(S_SET)} published T4.4 sub-tables: "
      f"{[round(s, 4) for s in S_SET]}")

panel = C.load_panel()
lil24 = panel[(panel.metric == "LILEE") & (panel.year == 2024)]
f_lo = float(lil24["fp_households"].sum() / lil24["households"].sum())
F_SET = np.round(np.arange(f_lo, 0.9500001, 0.01), 6)
print(f"  f_lo = {lil24['fp_households'].sum():,.0f} / "
      f"{lil24['households'].sum():,.0f} = {f_lo:.4f}; "
      f"f grid {len(F_SET)} points to 0.95")

h10 = float(rt["J_treated_homes_per_100_measures_per1000hh"]) / 10.0
print(f"  h/10 = {h10:.4f} (paper's computed treated homes per 100 "
      f"measures/1,000 hh)")

grid = [(s, float(f), h10 * s * float(f)) for s in S_SET for f in F_SET]
floors = np.array([g[2] for g in grid])
min_floor = float(floors.min())
argmin = grid[int(np.argmin(floors))]
share_below = float((floors <= B_star).mean())
share_below_quoted = float((floors <= QUOTED_FLOOR).mean())
print(f"  min(floor) = {min_floor:.4f} pp at s={argmin[0]:.4f}, "
      f"f={argmin[1]:.4f} over {len(grid)} (s, f) points")
print(f"  share of derived space with floor <= B_star ({B_star:.3f}): "
      f"{share_below:.4f}")
print(f"  share with floor <= 0.87: {share_below_quoted:.4f}")

if admissible:
    if min_floor <= B_star or share_below >= 0.05:
        verdict = "OVERTURNED"
    elif min_floor <= QUOTED_FLOOR:
        verdict = "WEAKENED"
    else:
        verdict = "SURVIVES"
else:
    verdict = "UNTESTED (attack inadmissible)"
print(f"  A1 VERDICT: {verdict}")

out = {"attack": "A1 band-exclusion sentence",
       "positive_control_false": ctrl_false,
       "positive_control_true": ctrl_true,
       "admissible": admissible,
       "step1_limits": limits, "B_star": B_star,
       "real_exclusion_test": real,
       "derived_s": S_SET, "n_s": len(S_SET),
       "f_lo": f_lo, "f_lo_numerator": float(lil24["fp_households"].sum()),
       "f_lo_denominator": float(lil24["households"].sum()),
       "n_f": int(len(F_SET)), "h_over_10": h10,
       "n_grid_points": len(grid),
       "min_floor": min_floor,
       "min_floor_at": {"s": argmin[0], "f": argmin[1]},
       "share_of_space_with_floor_below_B_star": share_below,
       "share_of_space_with_floor_below_0.87": share_below_quoted,
       "interval_supported_statement": (
           f"the interval excludes every reclassification floor above "
           f"{B_star:.3f} pp"),
       "verdict": verdict}
json.dump(out, open(os.path.join(C.RESULTS, "v2_a1.json"), "w"), indent=1)
print("  written results/v2_a1.json")
