"""UK20 / SUS-1  red-team corrections, run after the review round.

Verifies each reviewer finding against the artefacts and recomputes the numbers
the corrections need.  Nothing here re-estimates the headline; it reads the
frozen resolved sample (data/processed/geo_tiers.parquet) and the whole-register
allocation table (data/processed/ladder_all.parquet) and recomputes derived
quantities the manuscript got wrong or never reported.

Findings addressed:
  F1  distance-gradient "share at rung 1.00" is an ALLOCATION share, not a unit
      share; the manuscript body calls it "share of units".  Recompute both.
  F2  bottom-rung allocation share is 264/1687 = 15.6 per cent, not 15.7.
  F3  Table 8 caption says "ten largest" but shows seven bodies; list all ten.
  F4  the assumption-free premium floor, in the paper's own "per cent more value
      conveyed than credited" currency (P - 1), is 9.3 per cent at the top-rung
      bound, not the 14.2 per cent the abstract carried as "at least".  Report
      the premium at both assumption-free H bounds and the Jensen gap 1/H vs P.

Writes results/redteam_fixes.json.  SEED = 0, deterministic, no wall-clock input.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 0
ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
RES = ROOT / "results"
out = {}

res = pd.read_parquet(PROC / "geo_tiers.parquet")          # 1687 resolved, has m
A = pd.read_parquet(PROC / "ladder_all.parquet")           # 2419 whole register
head = json.loads((RES / "ladder.json").read_text())
sup = json.loads((RES / "ladder_supporting.json").read_text())

H0 = float(np.sum(res.area_units * res.m) / np.sum(res.area_units))
P0 = float(np.sum(res.area_units / res.m) / np.sum(res.area_units))
gross_res = float(np.sum(res.area_units / res.m))          # sum(u/m) over resolved
u_res = float(res.area_units.sum())
print(f"headline check: H {H0:.4f}  P {P0:.4f}  resolved units {u_res:.2f}  "
      f"gross {gross_res:.3f}")

# --------------------------------------------------------------------------- #
# F1  distance-band top-rung share: allocation-weighted vs unit-weighted
# --------------------------------------------------------------------------- #
print("\nF1  distance-gradient share at rung 1.00")
V = res[res.dist_km.notna()].copy()
V["band"] = pd.cut(V.dist_km, [-1, 10, 25, 50, 100, 200, 1e9],
                   labels=["<10", "10-25", "25-50", "50-100", "100-200", "200+"])
f1 = {}
for b, d in V.groupby("band", observed=True):
    share_alloc = float((d.m == 1.0).mean())
    share_units = float(d.loc[d.m == 1.0, "area_units"].sum() / d.area_units.sum())
    f1[str(b)] = {"n": int(len(d)),
                  "share_alloc_m1": round(share_alloc, 4),
                  "share_units_m1": round(share_units, 4)}
    print(f"   {b:8s} n {len(d):4d}  alloc-share {share_alloc:.4f}  "
          f"unit-share {share_units:.4f}")
out["f1_share_at_top_rung_by_distance"] = f1
out["f1_note"] = ("results/ladder_attack.json a2c share_m1 is the allocation "
                  "share ((m==1).mean()); the manuscript body wrongly named it a "
                  "unit share.  Corrected to 'share of allocations at rung 1.00'.")

# --------------------------------------------------------------------------- #
# F2  bottom-rung allocation share
# --------------------------------------------------------------------------- #
print("\nF2  bottom-rung allocation share")
n_bottom = int((res.m == 0.5).sum())
share_bottom_alloc = n_bottom / len(res)
print(f"   {n_bottom}/{len(res)} = {share_bottom_alloc:.5f} -> {100*share_bottom_alloc:.1f}%")
out["f2_bottom_rung_allocations"] = n_bottom
out["f2_resolved_allocations"] = int(len(res))
out["f2_bottom_rung_share_alloc"] = round(share_bottom_alloc, 4)
out["f2_bottom_rung_share_alloc_1dp_pct"] = round(100 * share_bottom_alloc, 1)
out["f2_note"] = ("264/1687 = 15.6 per cent to one decimal; the manuscript's "
                  "15.7 was a double-rounding of the 4dp value 0.1565.")

# --------------------------------------------------------------------------- #
# F3  the full ten largest responsible bodies (units-weighted)
# --------------------------------------------------------------------------- #
print("\nF3  ten largest responsible bodies by credited units")
bodies = (res.groupby("body")
          .apply(lambda d: pd.Series({
              "allocations": int(len(d)),
              "credited_units": round(float(d.area_units.sum()), 2),
              "H": round(float(np.sum(d.area_units * d.m) / np.sum(d.area_units)), 4),
              "share_bottom": round(float(d.loc[d.m == 0.5, "area_units"].sum()
                                          / d.area_units.sum()), 4)}),
                 include_groups=False)
          .sort_values("credited_units", ascending=False).head(10))
out["f3_top10_bodies"] = {str(k): v for k, v in bodies.to_dict("index").items()}
print(bodies.to_string())
out["f3_note"] = ("Table 8 listed seven of these ten; the three omitted are "
                  "Vale of White Horse, South Downs National Park and West "
                  "Oxfordshire.  All ten now shown so the caption is honoured.")

# --------------------------------------------------------------------------- #
# F4  the assumption-free premium bounds, in the abstract's own currency
# --------------------------------------------------------------------------- #
print("\nF4  assumption-free premium bounds (over-delivery = P - 1)")
unres = A[A.m.isna() & (A.area_units > 0)]
u_unres = float(unres.area_units.sum())
u_all = u_res + u_unres

# H bounds (already in ladder_attack.json; recomputed here for the record)
H_lo = (H0 * u_res + 0.5 * u_unres) / u_all         # all unresolved on bottom rung
H_hi = (H0 * u_res + 1.0 * u_unres) / u_all         # all unresolved on top rung

# premium P = sum(u/m)/sum(u).  Unresolved on the top rung contribute u/1 = u;
# on the bottom rung contribute u/0.5 = 2u.
P_hi_extreme = (gross_res + 2.0 * u_unres) / u_all  # all on bottom rung -> H_lo, largest premium
P_lo_extreme = (gross_res + 1.0 * u_unres) / u_all  # all on top rung -> H_hi, smallest premium
print(f"   unresolved units {u_unres:.2f}, whole register {u_all:.2f}")
print(f"   H assumption-free bounds: [{H_lo:.4f}, {H_hi:.4f}]")
print(f"   premium at H_hi={H_hi:.4f} (all unresolved top rung):  {P_lo_extreme:.4f} "
      f"-> {100*(P_lo_extreme-1):.1f}% more value conveyed than credited")
print(f"   premium at H_lo={H_lo:.4f} (all unresolved bottom rung): {P_hi_extreme:.4f} "
      f"-> {100*(P_hi_extreme-1):.1f}% more value conveyed than credited")
out["f4_unresolved_units"] = round(u_unres, 2)
out["f4_whole_register_units"] = round(u_all, 2)
out["f4_H_bound_lo"] = round(H_lo, 4)
out["f4_H_bound_hi"] = round(H_hi, 4)
out["f4_premium_at_H_hi_all_top"] = round(P_lo_extreme, 4)
out["f4_premium_at_H_lo_all_bottom"] = round(P_hi_extreme, 4)
out["f4_overdelivery_floor_assumption_free_pct"] = round(100 * (P_lo_extreme - 1), 1)
out["f4_overdelivery_ceiling_assumption_free_pct"] = round(100 * (P_hi_extreme - 1), 1)

# the three defensible coverage cuts, in premium/over-delivery currency
cuts = json.loads((RES / "ladder_attack.json").read_text())["cuts"]
cut_over = {k: round(100 * (v["premium"] - 1), 1) for k, v in cuts.items()}
least_fav_cut_over = min(cut_over.values())            # smallest over-delivery
print(f"   three coverage cuts, over-delivery %: {cut_over}")
print(f"   least favourable coverage cut over-delivery: {least_fav_cut_over}%")
out["f4_coverage_cut_overdelivery_pct"] = cut_over
out["f4_least_favourable_coverage_cut_overdelivery_pct"] = least_fav_cut_over

# Jensen gap: 1/H is not the premium; P is the unit-weighted mean of 1/m
out["f4_jensen_inverse_H_headline"] = round(1.0 / H0, 4)
out["f4_jensen_premium_headline"] = round(P0, 4)
out["f4_jensen_note"] = ("P is the unit-weighted mean of 1/m and exceeds 1/H by "
                         "Jensen's inequality: 1/H = {:.4f} (12.7 per cent) vs "
                         "P = {:.4f} (19.2 per cent) on the directly recovered "
                         "sample.".format(1.0 / H0, P0))
# WITHDRAWN claim quoted as the claim under test or as a superseded label; not asserted.
out["f4_note"] = ("The abstract's 'at least 14.2 per cent' is the least "
                  "favourable of three coverage cuts, not a hard floor: the "
                  "assumption-free bound puts over-delivery as low as "
                  f"{100*(P_lo_extreme-1):.1f} per cent (all unresolved units on "
                  "the top rung).  The SIGN is robust (P > 1 at every bound); the "
                  "verifier's '5.8 per cent' used 1/H_hi rather than the premium "
                  "P and is not the paper's stated currency.")

# --------------------------------------------------------------------------- #
# F5  clustering disclosure (referee 2): the interval rests on far fewer
#     effective clusters than its stated 158, and the unit weight is concentrated
# --------------------------------------------------------------------------- #
print("\nF5  effective clusters behind the site-cluster bootstrap")
site_u = res.groupby("ref").area_units.sum()
w = (site_u / site_u.sum()).to_numpy()
kish = float(1.0 / np.sum(w ** 2))                       # Kish effective sample size
top1 = float(np.sort(w)[::-1][:1].sum())
top5 = float(np.sort(w)[::-1][:5].sum())
top10 = float(np.sort(w)[::-1][:10].sum())
# leave-one-site-out H range
loso = []
for s in site_u.sort_values(ascending=False).head(10).index:
    d = res[res.ref != s]
    loso.append(float(np.sum(d.area_units * d.m) / np.sum(d.area_units)))
print(f"   sites {len(site_u)}, Kish effective clusters {kish:.1f}")
print(f"   unit weight of top 1/5/10 sites: {top1:.3f} / {top5:.3f} / {top10:.3f}")
print(f"   leave-one-site-out H over the ten largest: "
      f"[{min(loso):.4f}, {max(loso):.4f}]")
out["f5_sites"] = int(len(site_u))
out["f5_kish_effective_clusters"] = round(kish, 1)
out["f5_top1_site_unit_share"] = round(top1, 4)
out["f5_top5_site_unit_share"] = round(top5, 4)
out["f5_top10_site_unit_share"] = round(top10, 4)
out["f5_leave_one_site_out_H_range"] = [round(min(loso), 4), round(max(loso), 4)]
out["f5_note"] = ("The 95 per cent interval carries site-membership sampling "
                  "uncertainty only, not measurement or coverage error, and the "
                  "158 clusters are effectively about {:.0f} once unit weight is "
                  "accounted for; dropping any one of the ten largest sites keeps "
                  "H within [{:.4f}, {:.4f}].".format(kish, min(loso), max(loso)))

# --------------------------------------------------------------------------- #
# standing-rule ledger: every range in the paper, least-favourable end noted
# --------------------------------------------------------------------------- #
out["standing_rule_ledger"] = {
    "H_across_three_coverage_cuts": {"range": [0.8343, 0.9062],
                                     "abstract_carries": 0.9062,
                                     "is_least_favourable": True},
    "H_assumption_free_bounds": {"range": [round(H_lo, 4), round(H_hi, 4)],
                                 "direction_robust_below_1": True},
    "premium_across_three_coverage_cuts": {"range": [1.1417, 1.2841],
                                           "abstract_carries": 1.1417,
                                           "is_least_favourable_smallest_overdelivery": True},
    "premium_assumption_free_bounds": {"range": [round(P_lo_extreme, 4),
                                                 round(P_hi_extreme, 4)],
                                       "floor_overdelivery_pct": round(100 * (P_lo_extreme - 1), 1)},
    "headline_ci95": [0.8382, 0.9306],
}

RES.joinpath("redteam_fixes.json").write_text(json.dumps(out, indent=1, default=str))
print(f"\nwrote results/redteam_fixes.json")
