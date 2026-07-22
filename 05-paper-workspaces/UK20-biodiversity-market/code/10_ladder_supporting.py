"""UK20 / SUS-1  G2 REDESIGN, step 3: supporting findings around the recovered
statutory spatial risk multiplier.  Run AFTER 08_ladder.py and 09_ladder_attack.py.

None of these is a repair of the headline.  They are the measurements the
recovered ladder makes possible for the first time, plus two audits of the
register as an accountability instrument that need no ladder at all.

  A  where the market sits on the statutory spatial hierarchy: tier shares by
     credited units, by allocations, by conveyed hectares, and the wedge in both
     units and hectares
  B  who pays the discount: tier mix by distance, by permitting authority type,
     by responsible body, by receiving district
  C  external validation of the recovered gross densities against the statutory
     metric's own distinctiveness bands (a density the estimator never saw)
  D  the parcel ledger: does the register's own arithmetic reconcile, that is,
     is any habitat parcel sold to more developments than it can cover
  E  rare and high-salience cells, shown rather than averaged

Writes results/ladder_supporting.json.
"""
import collections
import json
import re
import time
import warnings
from pathlib import Path

import numpy as np
import openpyxl
import pandas as pd

warnings.filterwarnings("ignore", category=UserWarning, module="openpyxl")

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROC = ROOT / "data" / "processed"
RES = ROOT / "results"
t0 = time.time()
out = {}

full = json.load(open(RAW / "bng_sites_full.json"))
res = pd.read_parquet(PROC / "geo_tiers.parquet")
A = pd.read_parquet(PROC / "ladder_all.parquet")
allocs = pd.read_parquet(PROC / "allocations.parquet")
gpar = pd.read_parquet(PROC / "parcel_g.parquet")
GRID = [1.0, 0.75, 0.5]

# --------------------------------------------------------------- A
print("A. WHERE THE MARKET SITS ON THE STATUTORY SPATIAL HIERARCHY\n")
res["gross_units"] = res.area_units / res.m
tot_u = float(res.area_units.sum())
tot_g = float(res.gross_units.sum())
tab = res.groupby("m").agg(allocations=("m", "size"),
                           credited_units=("area_units", "sum"),
                           conveyed_ha=("alloc_ha", "sum"),
                           gross_units=("gross_units", "sum"))
tab["share_units"] = tab.credited_units / tot_u
tab["share_allocs"] = tab.allocations / len(res)
tab["share_ha"] = tab.conveyed_ha / res.alloc_ha.sum()
print(tab.round(3).to_string())
out["tier_table"] = {str(k): {kk: round(float(vv), 4) for kk, vv in v.items()}
                     for k, v in tab.to_dict("index").items()}
out["credited_units"] = round(tot_u, 3)
out["gross_units"] = round(tot_g, 3)
out["wedge_units"] = round(tot_g - tot_u, 3)
out["wedge_share_of_gross"] = round((tot_g - tot_u) / tot_g, 4)
print(f"\n  credited {tot_u:.2f} units against {tot_g:.2f} units of gain-site value "
      f"conveyed: a wedge of {tot_g-tot_u:.2f} units, "
      f"{100*(tot_g-tot_u)/tot_g:.1f} per cent of everything conveyed")

# the wedge expressed as land: hectares conveyed that buy no credit
ha_per_unit = float(res.alloc_ha.sum() / tot_u)
print(f"  conveyed hectares per credited unit {ha_per_unit:.4f}; the wedge is "
      f"equivalent to {(tot_g-tot_u)*ha_per_unit:.1f} ha of the conveyed habitat")
out["conveyed_ha"] = round(float(res.alloc_ha.sum()), 3)
out["ha_per_credited_unit"] = round(ha_per_unit, 4)
out["wedge_ha_equivalent"] = round((tot_g - tot_u) * ha_per_unit, 2)

disc = res[res.m < 1.0]
print(f"  {len(disc)} of {len(res)} allocations ({100*len(disc)/len(res):.1f} per cent) and "
      f"{100*disc.area_units.sum()/tot_u:.1f} per cent of credited units are discounted;"
      f" {100*res.loc[res.m==0.5,'area_units'].sum()/tot_u:.1f} per cent sit on the bottom rung")
out["discounted_share_allocations"] = round(len(disc) / len(res), 4)
out["discounted_share_units"] = round(float(disc.area_units.sum() / tot_u), 4)
out["bottom_rung_share_units"] = round(float(res.loc[res.m == 0.5, "area_units"].sum() / tot_u), 4)

# --------------------------------------------------------------- B
print("\nB. WHO PAYS THE DISCOUNT\n")
res["urban_origin"] = res.orig_ruc.astype(str).str.strip().str.lower().str.startswith("urban")
for lab, key in (("permitting district urban/rural", "orig_ruc"),
                 ("receiving district urban/rural", "dest_ruc")):
    t = res.groupby(res[key].astype(str)).apply(
        lambda d: pd.Series({"n": len(d), "units": d.area_units.sum(),
                             "H": float(np.sum(d.area_units*d.m)/np.sum(d.area_units))}),
        include_groups=False)
    print(f"  {lab}:"); print(t.round(3).to_string())
    out[f"H_by_{key}"] = {str(k): {kk: round(float(vv), 4) for kk, vv in v.items()}
                          for k, v in t.to_dict("index").items()}

bt = res.groupby("body").apply(
    lambda d: pd.Series({"n": len(d), "units": d.area_units.sum(),
                         "H": float(np.sum(d.area_units*d.m)/np.sum(d.area_units)),
                         "share_bottom": float(d.loc[d.m == 0.5, "area_units"].sum()
                                               / d.area_units.sum())}),
    include_groups=False).sort_values("units", ascending=False).head(10)
print("\n  ten largest responsible bodies in the resolved sample:")
print(bt.round(3).to_string())
out["H_by_top_bodies"] = {str(k): {kk: round(float(vv), 4) for kk, vv in v.items()}
                          for k, v in bt.to_dict("index").items()}

dt = res.groupby("dest_nm").apply(
    lambda d: pd.Series({"n": len(d), "units": d.area_units.sum(),
                         "H": float(np.sum(d.area_units*d.m)/np.sum(d.area_units))}),
    include_groups=False).sort_values("units", ascending=False).head(10)
print("\n  ten largest receiving districts in the resolved sample:")
print(dt.round(3).to_string())
out["H_by_top_receiving_districts"] = {str(k): {kk: round(float(vv), 4) for kk, vv in v.items()}
                                       for k, v in dt.to_dict("index").items()}

# how many gain sites sell across more than one rung
per_site = res.groupby("ref").m.nunique()
print(f"\n  gain sites selling at more than one statutory rung: "
      f"{int((per_site>1).sum())} of {len(per_site)}; at all three: "
      f"{int((per_site==3).sum())}")
out["sites_multi_rung"] = int((per_site > 1).sum())
out["sites_all_three_rungs"] = int((per_site == 3).sum())
out["sites_resolved"] = int(len(per_site))

# --------------------------------------------------------------- C
print("\nC. EXTERNAL VALIDATION OF THE RECOVERED GROSS DENSITIES\n")
wb = openpyxl.load_workbook(RAW / "statutory_biodiversity_metric_1_0_4.xlsx", data_only=True)


def norm(s):
    x = re.sub(r"\s+", " ", str(s or "").replace("’", "'").strip().lower())
    return x.replace("heathland and shrub", "heathland and scrub")


# same lookup construction as 06_supporting.py: sheet G-1 columns 0 and 1 carry
# the habitat label, column 10 the distinctiveness band and column 11 its score
band, bscore = {}, {}
for r in wb["G-1 All Habitats"].iter_rows(min_row=3, values_only=True):
    if r[10]:
        for col in (0, 1):
            if r[col]:
                band.setdefault(norm(r[col]), str(r[10]).strip().title())
                bscore.setdefault(norm(r[col]), r[11])
print(f"  {len(band)} habitat labels banded from sheet G-1")

prows = []
for s in full:
    for h in (s.get("improvements") or {}).get("areas", []) or []:
        prows.append({"parcel": h["habitatReference"], "type": h.get("type"),
                      "cond": h.get("condition"), "itv": h.get("interventionType"),
                      "ha": float(h.get("size") or 0)})
PR = pd.DataFrame(prows).merge(gpar.reset_index(), on="parcel", how="inner")
PR["band"] = PR.type.map(lambda t: band.get(norm(t)))
PR["bscore"] = PR.type.map(lambda t: bscore.get(norm(t)))
CSC = {"poor": 1, "fairly poor": 1.5, "moderate": 2, "fairly good": 2.5, "good": 3,
       "n/a - other": 1, "condition assessment n/a": 1, "n/a - agricultural": 1,
       "n/a - other ": 1}
PR["cscore"] = PR.cond.map(lambda c: CSC.get(norm(c)))
ok = PR[PR.bscore.notna() & PR.cscore.notna() & (PR.g > 0)]
print(f"  {len(ok)} of {len(PR)} recovered parcels carry a distinctiveness band and a "
      f"condition score")
gb = ok.groupby("band").g.agg(["size", "median"]).reindex(
    ["V.Low", "Low", "Medium", "High", "V.High"]).dropna()
print("  median recovered gross density (units per hectare) by distinctiveness band:")
print(gb.round(3).to_string())
rho = float(pd.Series(ok.bscore * ok.cscore).corr(pd.Series(ok.g), method="spearman"))
print(f"  Spearman correlation of recovered density with distinctiveness x condition: {rho:.4f}")

# the metric multiplies the habitat score by a technical difficulty factor that
# depends on the habitat and on whether the parcel is created or enhanced
# (sheet G-3, columns A, C and E).  Adding it is the fair comparison.
diff_c, diff_e = {}, {}
for r in wb["G-3 Multipliers"].iter_rows(min_row=3, values_only=True):
    if r[0] and r[2] is not None:
        diff_c[norm(r[0])] = float(r[2])
    if r[0] and r[4] is not None:
        diff_e[norm(r[0])] = float(r[4])
ok = ok.assign(diff=[diff_e.get(norm(t), np.nan) if str(i).lower().startswith("enh")
                     else diff_c.get(norm(t), np.nan)
                     for t, i in zip(ok.type, ok.itv)])
ok2 = ok[ok["diff"].notna()]
rho2 = float(pd.Series(ok2.bscore * ok2.cscore * ok2["diff"]).corr(
    pd.Series(ok2.g), method="spearman"))
print(f"  adding the statutory technical-difficulty multiplier (n = {len(ok2)}): "
      f"Spearman {rho2:.4f}")
out["validation_spearman_with_difficulty"] = round(rho2, 4)
out["validation_n_with_difficulty"] = int(len(ok2))
out["validation_parcels_banded"] = int(len(ok))
out["validation_median_g_by_band"] = {str(k): round(float(v), 4) for k, v in gb["median"].items()}
out["validation_n_by_band"] = {str(k): int(v) for k, v in gb["size"].items()}
out["validation_spearman_g_vs_metric_score"] = round(rho, 4)
out["recovered_g_quantiles"] = {q: round(float(gpar.g.quantile(q)), 4)
                                for q in (0.05, 0.25, 0.5, 0.75, 0.95)}

# --------------------------------------------------------------- D
print("\nD. THE PARCEL LEDGER: DOES THE REGISTER'S OWN ARITHMETIC RECONCILE\n")
imp_size, alloc_sum, alloc_n = {}, collections.Counter(), collections.Counter()
for s in full:
    for grp in ("areas", "hedgerows", "watercourses"):
        for h in (s.get("improvements") or {}).get(grp, []) or []:
            imp_size[h["habitatReference"]] = (s["referenceNumber"], grp,
                                               float(h.get("size") or 0))
    for a in s.get("allocations") or []:
        for grp in ("areas", "hedgerows", "watercourses"):
            for h in (a.get("habitats") or {}).get(grp, []) or []:
                alloc_sum[h["habitatReference"]] += float(h.get("size") or 0)
                alloc_n[h["habitatReference"]] += 1
led = pd.DataFrame([{"parcel": k, "site": imp_size[k][0], "module": imp_size[k][1],
                     "registered": imp_size[k][2], "allocated": v, "n_buyers": alloc_n[k]}
                    for k, v in alloc_sum.items()])
led["over"] = led.allocated - led.registered
print(f"  {len(led)} habitat parcels have at least one buyer, out of "
      f"{len(imp_size)} registered improvement parcels")
for tol in (0.0, 0.001, 0.01):
    o = led[led.over > led.registered * tol + tol]
    print(f"    parcels sold beyond their registered size at tolerance {tol}: "
          f"{len(o)} on {o.site.nunique()} sites, excess {o.over.sum():.4f}")
    out[f"ledger_overallocated_tol_{tol}"] = int(len(o))
out["ledger_parcels_with_buyers"] = int(len(led))
out["ledger_registered_parcels"] = int(len(imp_size))
out["ledger_utilisation"] = round(float(led.allocated.sum() / led.registered.sum()), 4)
out["ledger_worst_excess"] = led.sort_values("over", ascending=False).head(5).to_dict("records")
print(f"    utilisation of parcels that have any buyer: "
      f"{100*led.allocated.sum()/led.registered.sum():.1f} per cent of their registered size")

# --------------------------------------------------------------- E
print("\nE. RARE AND HIGH-SALIENCE CELLS\n")
out["allocations_zero_area_units"] = int((A.area_units <= 0).sum())
out["allocations_no_area_parcel"] = int((A.n_area_parcels == 0).sum())
out["parcels_never_allocated"] = int(len(imp_size) - len(led))
res_sites = set(res.ref)
print(f"  allocations with no area units at all: {out['allocations_zero_area_units']}")
print(f"  registered improvement parcels with no buyer: {out['parcels_never_allocated']} "
      f"of {len(imp_size)}")
print(f"  gain sites represented in the resolved sample: {len(res_sites)} of {len(full)}")
out["resolved_sites"] = len(res_sites)
bot = res[res.m == 0.5]
print(f"  bottom-rung trades: {len(bot)} allocations, {bot.area_units.sum():.1f} credited "
      f"units, median distance {bot.dist_km.median():.1f} km, max {bot.dist_km.max():.1f} km")
out["bottom_rung_median_km"] = round(float(bot.dist_km.median()), 2)
out["bottom_rung_max_km"] = round(float(bot.dist_km.max()), 2)
top1 = res[res.m == 1.0]
print(f"  top-rung trades: {len(top1)} allocations, median distance "
      f"{top1.dist_km.median():.1f} km, 90th percentile {top1.dist_km.quantile(0.9):.1f} km, "
      f"max {top1.dist_km.max():.1f} km")
out["top_rung_median_km"] = round(float(top1.dist_km.median()), 2)
out["top_rung_p90_km"] = round(float(top1.dist_km.quantile(0.9)), 2)
out["top_rung_max_km"] = round(float(top1.dist_km.max()), 2)

out["runtime_s"] = round(time.time() - t0, 1)
(RES / "ladder_supporting.json").write_text(json.dumps(out, indent=1, default=str))
print(f"\nwrote results/ladder_supporting.json  ({out['runtime_s']} s)")
