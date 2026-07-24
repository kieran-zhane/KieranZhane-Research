"""UK-40 G2 step 3: supporting findings around the attacked headline.

  - The five-year RR2.0 calibration leg on the core states (FL, NC, SC):
    loss-ratio quintiles and AUC per loss year 2022-2025, each computed with
    and without named-event claims, plus leave-one-event-out for the 2024
    year (Helene, Milton) and 2022 (Ian), since a pricing model is judged on
    both attritional and event years.
  - Per-state heterogeneity of the 2022 head-to-head.
  - The claims-side regime-attribution validity check: monthly in-force RR2.0
    exposure share against the claims-side RR2.0 share.
  - Rare-event discipline: Poisson intervals on regime claim frequencies,
    Wilson interval on the Ian share, premium-weighted quintile variant,
    legacy claim-mass audit.
"""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

sys.path.insert(0, str(Path(__file__).resolve().parent))
from g2lib import CellArrays, qlr, regime_eval, tilt, wauc  # noqa: E402

SEED = 0
MIN_POL = 20
WS = Path(__file__).resolve().parents[1]
PROC = WS / "data" / "processed" / "g1"
RESULTS = WS / "results"
CORE = ["FL", "NC", "SC"]

out = {"seed": SEED}
COLS = ["score", "expo", "earned", "n_pol", "clm_n", "clm_paid",
        "clm_noian_n", "clm_noian_paid", "clm_nonamed_n", "clm_nonamed_paid"]
# the yearly calibration panel (panel_year) carries clm_nonamed but not clm_noian
COLS_YEAR = ["score", "expo", "earned", "n_pol", "clm_n", "clm_paid",
             "clm_nonamed_n", "clm_nonamed_paid"]

print("=" * 78)
print("UK-40 G2 STEP 3  -  supporting findings")
print("=" * 78)


def poisson_ci(k, expo):
    lo = stats.chi2.ppf(0.025, 2 * k) / 2 / expo if k > 0 else 0.0
    hi = stats.chi2.ppf(0.975, 2 * k + 2) / 2 / expo
    return float(lo), float(hi)


def wilson(k, n):
    if n == 0:
        return None
    z = 1.959963984540054
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return {"p": round(p, 4), "lo": round(c - h, 4), "hi": round(c + h, 4)}


# ------------------------------------------------- 1. calibration leg by year
print("\n[CALIBRATION LEG] RR2.0 premium vs realised claims, core states")
py = pd.read_parquet(PROC / "panel_year.parquet")
clm_all = pd.concat([pd.read_parquet(p) for st in CORE
                     for p in sorted(PROC.glob(f"clm_{st}_*.parquet"))],
                    ignore_index=True)
clm_all["paid"] = (pd.to_numeric(clm_all["amountPaidOnBuildingClaim"],
                                 errors="coerce").fillna(0)
                   + pd.to_numeric(clm_all["amountPaidOnContentsClaim"],
                                   errors="coerce").fillna(0))
clm_all["tract"] = clm_all["censusGeoid"].astype("string").str[:11]
LEGACY = set("123456789") | set("ABEFGPQRSTW")
rm = clm_all["rateMethod"].astype("string")
clm_all["regime"] = np.where(rm == "RE", "RR2",
                             np.where(rm.isin(list(LEGACY)), "legacy", "drop"))
clm_all = clm_all[clm_all["regime"] != "drop"]
clm_all["yol"] = pd.to_numeric(clm_all["yearOfLoss"], errors="coerce")
clm_all["event"] = clm_all["floodEvent"].astype("string")

for c in ("state", "tract", "regime"):
    py[c] = py[c].astype(str)
    clm_all[c] = clm_all[c].astype(str)

leg = {}
for y in range(2022, 2026):
    cells = py[py["yol"] == y]
    ca = CellArrays(cells, COLS_YEAR, min_pol=MIN_POL)
    r_all = regime_eval(ca, q=5)
    r_non = regime_eval(ca, q=5, pos="clm_nonamed_n", paid="clm_nonamed_paid")
    s, sn = r_all["RR2"], r_non["RR2"]
    leg[y] = {"with_events": {
                  "auc": s["auc"], "tilt": s["tilt"], "lr": s["lr"],
                  "claims": s["n_claims"], "expo": s["expo"],
                  "quintile_lr": s["bins"]},
              "attritional_only": {
                  "auc": sn["auc"], "tilt": sn["tilt"], "lr": sn["lr"],
                  "claims": sn["n_claims"], "quintile_lr": sn["bins"]},
              "legacy_2022_only": ({"auc": r_all["legacy"]["auc"],
                                    "tilt": r_all["legacy"]["tilt"],
                                    "lr": r_all["legacy"]["lr"],
                                    "claims": r_all["legacy"]["n_claims"]}
                                   if y == 2022 else None)}
    print(f"  {y} RR2: AUC {s['auc']:.3f} tilt "
          f"{'-' if s['tilt'] is None else format(s['tilt'], '.2f')} "
          f"LR {s['lr']:.3f} claims {s['n_claims']:,.0f} | attritional: "
          f"AUC {sn['auc']:.3f} tilt "
          f"{'-' if sn['tilt'] is None else format(sn['tilt'], '.2f')} "
          f"LR {sn['lr']:.3f} claims {sn['n_claims']:,.0f}")
out["calibration_leg"] = leg

# leave-one-event-out for the named hurricanes
print("\n[LEAVE-ONE-EVENT-OUT] RR2.0 year AUC and tilt without each named event")
loo = {}
for y, ev in [(2022, "Hurricane Ian"), (2024, "Hurricane Helene"),
              (2024, "Hurricane Milton"), (2024, "Hurricane Debby")]:
    cells = py[py["yol"] == y].copy()
    cy = clm_all[(clm_all["yol"] == y) & (clm_all["event"] != ev)]
    agg = (cy.groupby(["state", "tract", "regime"], observed=True)
           .agg(loo_n=("paid", "size"), loo_paid=("paid", "sum")).reset_index())
    cells = cells.merge(agg, on=["state", "tract", "regime"], how="left")
    cells["loo_n"] = cells["loo_n"].fillna(0)
    cells["loo_paid"] = cells["loo_paid"].fillna(0)
    ca = CellArrays(cells, ["score", "expo", "earned", "n_pol",
                            "loo_n", "loo_paid"], min_pol=MIN_POL)
    r = regime_eval(ca, pos="loo_n", paid="loo_paid")["RR2"]
    loo[f"{y}_wo_{ev.split()[-1]}"] = {"auc": r["auc"], "tilt": r["tilt"],
                                       "lr": r["lr"], "claims": r["n_claims"]}
    print(f"  {y} without {ev}: AUC {r['auc']:.3f} tilt "
          f"{'-' if r['tilt'] is None else format(r['tilt'], '.2f')} "
          f"LR {r['lr']:.3f} claims {r['n_claims']:,.0f}")
out["leave_one_event_out"] = loo

# ------------------------------------------------- 2. per-state heterogeneity
print("\n[HETEROGENEITY] 2022 head-to-head by state")
panel = pd.read_parquet(PROC / "panel_w1.parquet")
sample = json.loads((RESULTS / "g1_sample.json").read_text())
het = {}
groups = [(st, panel[panel["state"] == st]) for st in CORE]
groups.append(("extras_pooled",
               panel[~panel["state"].isin(CORE)]))
for name, cells in groups:
    if not len(cells):
        continue
    ca = CellArrays(cells, COLS, min_pol=MIN_POL)
    r = regime_eval(ca)
    het[name] = {"delta_auc": r["delta_auc"],
                 "auc_rr2": r["RR2"]["auc"], "auc_legacy": r["legacy"]["auc"],
                 "claims_rr2": r["RR2"]["n_claims"],
                 "claims_legacy": r["legacy"]["n_claims"]}
    d = r["delta_auc"]
    print(f"  {name:>13}: dAUC {d if np.isfinite(d) else float('nan'):+.4f} "
          f"(claims {r['RR2']['n_claims']:,.0f}/{r['legacy']['n_claims']:,.0f})")
out["heterogeneity_by_state"] = het

# ------------------------------------------------- 3. regime-attribution validity
print("\n[VALIDITY] in-force RR2.0 exposure share vs claims-side RR2.0 share")
mv = pd.read_parquet(PROC / "monthly_validity.parquet")
m22 = mv[mv["month"].str[:4] == "2022"]
gap = (m22["clm_rr2_share"] - m22["expo_rr2_share"]).abs()
w = m22["clm_rr2"] + m22["clm_leg"]
out["validity"] = {
    "months_2022": m22[["month", "expo_rr2_share", "clm_rr2_share",
                        "clm_rr2", "clm_leg"]].round(4).to_dict("records"),
    "mean_abs_gap_2022": round(float(gap.mean()), 4),
    "claimweighted_mean_abs_gap_2022": round(float((gap * w).sum() / w.sum()), 4),
    "corr_expo_clm_share": round(float(
        m22["expo_rr2_share"].corr(m22["clm_rr2_share"])), 4)}
print(m22[["month", "expo_rr2_share", "clm_rr2_share", "clm_rr2", "clm_leg"]]
      .round(3).to_string(index=False))
print(f"  mean abs gap {out['validity']['mean_abs_gap_2022']:.3f} "
      f"(claim-weighted {out['validity']['claimweighted_mean_abs_gap_2022']:.3f}), "
      f"corr {out['validity']['corr_expo_clm_share']:.3f}")

# ------------------------------------------------- 4. rare-event discipline
print("\n[RARE EVENTS] frequencies with Poisson intervals; Ian share Wilson")
ca_tract = CellArrays(panel, COLS, min_pol=MIN_POL)
r = regime_eval(ca_tract)
re_out = {}
for reg in ("RR2", "legacy"):
    k = int(r[reg]["n_claims"])
    ex = r[reg]["expo"]
    lo, hi = poisson_ci(k, ex)
    re_out[reg] = {"claims": k, "expo_years": ex,
                   "freq_per_1000": round(1000 * k / ex, 3),
                   "poisson_per_1000": [round(1000 * lo, 3),
                                        round(1000 * hi, 3)]}
    print(f"  {reg}: {k:,} claims / {ex:,.0f} yrs = "
          f"{1000 * k / ex:.2f}/1000 [{1000 * lo:.2f}, {1000 * hi:.2f}]")
r_ni = regime_eval(ca_tract, pos="clm_noian_n", paid="clm_noian_paid")
for reg in ("RR2", "legacy"):
    k = int(r[reg]["n_claims"])
    ian = k - int(r_ni[reg]["n_claims"])
    re_out[reg]["ian_share_wilson"] = wilson(ian, k)
out["rare_events"] = re_out

# premium-weighted quintile variant (bin by earned premium instead of exposure)
pw = {}
kept = panel[panel["n_pol"] >= MIN_POL]
for reg in ("RR2", "legacy"):
    d = kept[kept["regime"] == reg]
    bins = qlr(d["score"].to_numpy(float), d["earned"].to_numpy(float),
               d["earned"].to_numpy(float), d["clm_paid"].to_numpy(float),
               d["clm_n"].to_numpy(float), q=5)
    pw[reg] = {"quintile_lr": bins, "tilt": tilt(bins)}
out["premium_weighted_quintiles"] = pw
print(f"  premium-weighted tilt: RR2 "
      f"{'-' if pw['RR2']['tilt'] is None else format(pw['RR2']['tilt'], '.2f')}, "
      f"legacy "
      f"{'-' if pw['legacy']['tilt'] is None else format(pw['legacy']['tilt'], '.2f')}")

# legacy claim-mass audit and cells lost below MIN_POL
audit = {}
for reg in ("RR2", "legacy"):
    d = panel[panel["regime"] == reg]
    audit[reg] = {"cells_all": int(len(d)),
                  "cells_min20": int((d["n_pol"] >= MIN_POL).sum()),
                  "claims_all": float(d["clm_n"].sum()),
                  "claims_in_min20": float(d.loc[d["n_pol"] >= MIN_POL,
                                                 "clm_n"].sum())}
out["cell_audit"] = audit
print(f"  claims inside >=20 cells: RR2 "
      f"{audit['RR2']['claims_in_min20']:,.0f}/{audit['RR2']['claims_all']:,.0f}, "
      f"legacy {audit['legacy']['claims_in_min20']:,.0f}"
      f"/{audit['legacy']['claims_all']:,.0f}")

# event census (top events core states, from claims)
evc = (clm_all.groupby(["yol", "event"], dropna=False, observed=True)
       .agg(n=("paid", "size"), paid=("paid", "sum")).reset_index()
       .sort_values("n", ascending=False).head(12))
evc["event"] = evc["event"].astype(str)
out["event_census_core"] = evc.to_dict("records")

with open(RESULTS / "support.json", "w") as f:
    json.dump(out, f, indent=2, default=float)
print("\nresults/support.json written")
