"""A4 (feasibility ceiling) and A5 (the required-fall range as a share of
the treated baseline).

Run together, as the register requires, so the tenure and multiple grids are
shared and cannot diverge again.
"""
import json
import os

import numpy as np
import pandas as pd

import _common as C

rt = json.load(open(os.path.join(C.PROC, "redteam_summary.json")))
SHARE_100 = float(rt["J_treated_homes_per_100_measures_per1000hh"]) / 1000.0

# ---- TENURE_SHARE from HEE 2025 ed T4.3, ECO block, computed --------------
t43 = pd.read_excel(os.path.join(C.RAW, "hee_detailed_tables_2025ed_mar2026.xlsx"),
                    sheet_name="T4.3", header=None)
hdr = next(i for i in range(len(t43)) if str(t43.iloc[i, 0]).strip() == "Scheme")
eco = next(i for i in range(hdr, len(t43))
           if "Energy Company Obligation" in str(t43.iloc[i, 0]))
# Columns 2 to 14 are the installation years 2013 to 2025. Column 15 is the
# published row total and column 16 the valid percentage: summing from column 2
# to the end double-counts the row and adds its own percentage, which is the
# defect the v2 adjudication records (printed denominator 5,073,272 against a
# published 2,536,586). The shares are unaffected; the denominator is not.
YCOLS = slice(2, 15)
block = {}
for i in range(eco + 1, eco + 7):
    lab = str(t43.iloc[i, 1]).strip()
    if lab in ("nan", ""):
        break
    block[lab] = float(pd.to_numeric(t43.iloc[i, YCOLS], errors="coerce").sum())
known = sum(v for k, v in block.items()
            if k in ("Owner-occupied", "Rented (private)", "Rented (social)"))
TEN = {k: v / known for k, v in block.items() if k != "Total"}
OWNER = TEN["Owner-occupied"]
PRS_T = TEN["Rented (private)"]
RENTER = TEN["Rented (private)"] + TEN["Rented (social)"]
print(f"  T4.3 ECO block (2013 to 2025), known tenure {known:,.0f} households")
print(f"    owner {OWNER:.4f}, private rented {PRS_T:.4f}, "
      f"social rented {TEN['Rented (social)']:.4f}, renter {RENTER:.4f}")

# ---- DENOM_SHARE from Census TS054, computed ------------------------------
ten = pd.read_csv(os.path.join(C.RAW, "ons_census2021_ts054_tenure_la.csv"))
# The Nomis extract carries the 22 Welsh unitary authorities as well as the 296
# English districts. The outcome panel is England only, so the denominator must
# be too: England 23,436,053 households against 24,783,164 for England and Wales.
ten = ten[ten["GEOGRAPHY_CODE"].astype(str).str.startswith("E")]
tot = ten.groupby("C2021_TENURE_9_NAME")["OBS_VALUE"].sum()
allhh = float(tot["Total: All households"])
DEN_RENT = float(tot["Private rented"] + tot["Social rented"]) / allhh
DEN_PRS = float(tot["Private rented"]) / allhh
DEN_OWN = float(tot["Owned"]) / allhh
print(f"  TS054 England: renter share {DEN_RENT:.4f}, PRS share "
      f"{DEN_PRS:.4f}, owned share {DEN_OWN:.4f}")

MARGINS = {
    "landlord_all": {"outcome": "landlord_claims_per1000",
                     "tenure": RENTER, "denom": DEN_RENT,
                     "table_a5_infeasible": True},
    "landlord_arrears_only": {"outcome": "arrears_landlord_per1000",
                              "tenure": RENTER, "denom": DEN_RENT,
                              "table_a5_infeasible": False},
    "landlord_accelerated_s21": {"outcome": "accel_claims_per1000",
                                 "tenure": PRS_T, "denom": DEN_PRS,
                                 "table_a5_infeasible": True},
    "mortgage": {"outcome": "mortgage_claims_per1000",
                 "tenure": OWNER, "denom": DEN_OWN,
                 "table_a5_infeasible": True},
}
MULTIPLES = [1.0 + 0.1 * k for k in range(0, 51)]


def ceiling(m, mult):
    cfg = MARGINS[m]
    pop = float(rt["K_possessions"][f"K1_{m}"]["outcome_mean"])
    return SHARE_100 * cfg["tenure"] * mult * (pop / cfg["denom"])


def m_star(m, b_abs):
    c1 = ceiling(m, 1.0)
    exact = b_abs / c1 if c1 > 0 else np.inf
    grid = next((mult for mult in MULTIPLES if ceiling(m, mult) >= b_abs), None)
    return exact, grid


# ==========================================================================
# A4 positive controls
# ==========================================================================
ctrl = {}
for m in MARGINS:
    e_false, _ = m_star(m, 0.5 * ceiling(m, 1.0))
    e_true, _ = m_star(m, 20.0 * ceiling(m, 1.0))
    ctrl[m] = {"false_m_star": e_false, "false_returns_feasible": bool(e_false < 1.0),
               "true_m_star": e_true, "true_returns_infeasible": bool(e_true > 5.0)}
a4_false = all(v["false_returns_feasible"] for v in ctrl.values())
a4_true = all(v["true_returns_infeasible"] for v in ctrl.values())
a4_admissible = bool(a4_false and a4_true)
print(f"\n  A4 controls: |b| = 0.5x ceiling -> m* < 1 for every margin = "
      f"{a4_false}; |b| = 20x ceiling -> m* > 5 = {a4_true} -> "
      f"admissible = {a4_admissible}")

# ==========================================================================
# A4 real
# ==========================================================================
a4 = {}
for m, cfg in MARGINS.items():
    k6 = rt["K_possessions"][f"K6_{m}_full_battery"]
    b_abs = abs(float(k6["coef"]))
    exact, grid = m_star(m, b_abs)
    a4[m] = {"full_battery_coef": float(k6["coef"]), "p": float(k6["p"]),
             "tenure_share": cfg["tenure"], "denom_share": cfg["denom"],
             "population_rate": float(rt["K_possessions"][f"K1_{m}"]["outcome_mean"]),
             "tenure_consistent_baseline_1x": float(
                 rt["K_possessions"][f"K1_{m}"]["outcome_mean"] / cfg["denom"]),
             "effective_treated_share": SHARE_100 * cfg["tenure"],
             "paper_ceiling_at_1x": SHARE_100 * float(
                 rt["K_possessions"][f"K1_{m}"]["outcome_mean"]),
             "derived_ceiling_at_1x": ceiling(m, 1.0),
             "m_star_exact": float(exact),
             "m_star_grid": (float(grid) if grid else None),
             "table_a5_infeasible": cfg["table_a5_infeasible"],
             "margin_verdict": ("OVERTURNED" if exact <= 3.0 else
                                "WEAKENED" if exact <= 5.0 else "SURVIVES")}
    print(f"    {m}: |b| {b_abs:.4f}; paper ceiling "
          f"{a4[m]['paper_ceiling_at_1x']:.4f}; derived ceiling(1x) "
          f"{a4[m]['derived_ceiling_at_1x']:.4f}; m* = {exact:.2f} -> "
          f"{a4[m]['margin_verdict']}")

flagged = [m for m, v in a4.items() if v["table_a5_infeasible"]]
a4_verdict = ("UNTESTED (attack inadmissible)" if not a4_admissible else
              "OVERTURNED" if any(a4[m]["m_star_exact"] <= 3.0 for m in flagged)
              else "WEAKENED" if any(a4[m]["m_star_exact"] <= 5.0
                                     for m in flagged) else "SURVIVES")
print(f"  A4 VERDICT (paper's Table A5 verdict as written): {a4_verdict}")

# ==========================================================================
# A5. The required-fall range as a share of baseline, recomputed consistently
# ==========================================================================
def required_fall(m, mde):
    return mde / (SHARE_100 * MARGINS[m]["tenure"])


def pct_at(m, mde, mult):
    base = (float(rt["K_possessions"][f"K1_{m}"]["outcome_mean"])
            / MARGINS[m]["denom"] * mult)
    return 100.0 * required_fall(m, mde) / base


# A5 positive controls: landlord se scaled by 1/10 and by 10
se_ll = float(rt["K_possessions"]["K1_landlord_all"]["se"])
mde_ll = float(rt["K_possessions"]["K1_landlord_all"]["mde_80pct_power"])
MDE_PER_SE = mde_ll / se_ll
a5_false_mde = (se_ll / 10.0) * MDE_PER_SE
a5_true_mde = (se_ll * 10.0) * MDE_PER_SE
a5_false_pct1 = pct_at("landlord_all", a5_false_mde, 1.0)
a5_true_pcts = [pct_at("landlord_all", a5_true_mde, mu) for mu in MULTIPLES]
a5_false_ok = bool(a5_false_pct1 <= 100.0)
a5_true_ok = bool(min(a5_true_pcts) > 1000.0)
a5_admissible = bool(a5_false_ok and a5_true_ok)
print(f"\n  A5 controls: se/10 -> {a5_false_pct1:.1f} per cent at 1x, "
      f"detectable = {a5_false_ok}; se*10 -> min over multiples "
      f"{min(a5_true_pcts):.1f} per cent, above 1,000 everywhere = "
      f"{a5_true_ok} -> admissible = {a5_admissible}")

a5 = {}
for m in MARGINS:
    mde = float(rt["K_possessions"][f"K1_{m}"]["mde_80pct_power"])
    a5[m] = {"mde": mde,
             "required_fall_per1000_of_tenure": required_fall(m, mde),
             "pct_at_1x": pct_at(m, mde, 1.0),
             "pct_at_3x": pct_at(m, mde, 3.0),
             "pct_at_5x": pct_at(m, mde, 5.0),
             "paper_pct_at_1x": float(
                 rt["K_possessions"][f"K1_{m}"]["implied_required_fall_vs_baseline_pct"]),
             "detectable_below_100pct_at_mult_le_3": bool(
                 pct_at(m, mde, 3.0) < 100.0)}
    print(f"    {m}: consistent {a5[m]['pct_at_1x']:.1f} per cent at 1x, "
          f"{a5[m]['pct_at_3x']:.1f} at 3x, {a5[m]['pct_at_5x']:.1f} at 5x "
          f"(paper reported {a5[m]['paper_pct_at_1x']:.1f} at 1x)")

lo_end = min(v["pct_at_5x"] for v in a5.values())
hi_end = max(v["pct_at_1x"] for v in a5.values())
ll_lo, ll_hi = a5["landlord_all"]["pct_at_5x"], a5["landlord_all"]["pct_at_1x"]
withdrawn = bool(not (46.6 <= ll_lo <= 51.5) or not (232.8 <= ll_hi <= 257.3))
overturned = any(v["detectable_below_100pct_at_mult_le_3"] for v in a5.values())
a5_verdict = ("UNTESTED (attack inadmissible)" if not a5_admissible else
              "OVERTURNED" if overturned else
              "WITHDRAWN AS STATED" if withdrawn else "SURVIVES")
print(f"  consistent landlord endpoints {ll_lo:.1f} to {ll_hi:.1f} per cent "
      f"(abstract says 49 to 245); pooled across margins {lo_end:.1f} to "
      f"{hi_end:.1f}")
print(f"  A5 VERDICT: {a5_verdict}")

out = {"shared": {"share_treated_per_100_measures": SHARE_100,
                  "tenure_shares_T4.3": TEN,
                  "denom_shares_TS054": {"renter": DEN_RENT, "prs": DEN_PRS,
                                         "owned": DEN_OWN},
                  "multiples": [round(m, 2) for m in MULTIPLES]},
       "A4": {"attack": "A4 the feasibility-ceiling disposal of the "
                        "surviving positive possession coefficients",
              "positive_controls": ctrl, "admissible": a4_admissible,
              "margins": a4, "verdict": a4_verdict},
       "A5": {"attack": "A5 the required-fall range as a share of the "
                        "treated baseline",
              "positive_control_false_pct_at_1x": a5_false_pct1,
              "positive_control_false_passes": a5_false_ok,
              "positive_control_true_min_pct": float(min(a5_true_pcts)),
              "positive_control_true_passes": a5_true_ok,
              "admissible": a5_admissible, "margins": a5,
              "consistent_landlord_range": [ll_lo, ll_hi],
              "consistent_pooled_range": [lo_end, hi_end],
              "verdict": a5_verdict}}
json.dump(out, open(os.path.join(C.RESULTS, "v2_a4_a5.json"), "w"), indent=1)
print("  written results/v2_a4_a5.json")
