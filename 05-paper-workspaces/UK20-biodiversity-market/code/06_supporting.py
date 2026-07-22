"""UK20 / SUS-1  G2 step 3: supporting findings.

Run AFTER 04_headline.py and 05_attack.py.  These are the paper's other
pre-registered research questions, not a repair of the attacked headline.

  A  RQ2 supply concentration: Herfindahl on responsible bodies by site count,
     site area and allocated units, with light entity resolution.  The pricing
     half of RQ2 is checked against the register's own fields and reported as
     not observable if no price field exists.
  B  Spatial detail behind the export share and the displacement distance.
  C  RQ3 the habitat trade: distinctiveness composition of what is already on a
     gain site against what is created or enhanced there, using the Statutory
     Biodiversity Metric's own distinctiveness bands.  NOTE the estimand: the
     register records the gain site's own baseline, not the habitat destroyed at
     the development, so this measures the uplift being sold, not like-for-like
     replacement of what was lost.
  D  Rare but high-salience cells reported separately rather than averaged away.

Writes results/supporting.json.
"""
import collections
import json
import re
import warnings
from pathlib import Path

import numpy as np
import openpyxl
import pandas as pd

warnings.filterwarnings("ignore", category=UserWarning, module="openpyxl")

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
RES = ROOT / "results"
full = json.load(open(RAW / "bng_sites_full.json"))
sites = pd.read_parquet(ROOT / "data" / "processed" / "sites.parquet")
allocs = pd.read_parquet(ROOT / "data" / "processed" / "allocations.parquet")
lads = pd.read_parquet(ROOT / "data" / "processed" / "lads.parquet")
out = {}

# --------------------------------------------------------------- A  RQ2
print("A. RQ2 SUPPLY CONCENTRATION\n")


def norm_body(b):
    x = re.sub(r"\s+", " ", (b or "").strip().upper())
    x = re.sub(r"\bLIMITED\b", "LTD", x)
    x = re.sub(r"[.,]", "", x)
    return re.sub(r"\bLTD\b", "", x).strip()


site_ct, area_ct, raw_ct = collections.Counter(), collections.Counter(), collections.Counter()
for s in full:
    bodies = s.get("responsibleBodies") or ["(none)"]
    share = (s.get("siteSize") or 0.0) / len(bodies)
    for b in bodies:
        raw_ct[b] += 1
        site_ct[norm_body(b)] += 1
        area_ct[norm_body(b)] += share
unit_ct = collections.Counter()
for _, r in allocs.iterrows():
    unit_ct[r["body"]] += r["area_units"]


def hhi(c):
    t = sum(c.values())
    return round(sum((v / t) ** 2 for v in c.values()) * 10000, 1) if t else None


def shares(c, k):
    t = sum(c.values())
    return round(100 * sum(v for _, v in c.most_common(k)) / t, 1)


for lab, c in (("site count", site_ct), ("site area (ha)", area_ct),
               ("allocated area units", unit_ct)):
    out[f"hhi_{lab.split()[0]}"] = hhi(c)
    print(f"  HHI by {lab:22s} {hhi(c):8.1f}   "
          f"top1 {shares(c,1):5.1f}%  top3 {shares(c,3):5.1f}%  top5 {shares(c,5):5.1f}%  "
          f"({len(c)} bodies)")
    out[f"shares_{lab.split()[0]}"] = {"top1": shares(c, 1), "top3": shares(c, 3),
                                       "top5": shares(c, 5), "n_bodies": len(c)}
out["bodies_raw"] = len(raw_ct)
out["bodies_normalised"] = len(site_ct)
out["top10_bodies_by_units"] = [[k, round(v, 2)] for k, v in unit_ct.most_common(10)]
print(f"\n  responsible bodies: {len(raw_ct)} raw strings, {len(site_ct)} after "
      f"entity resolution")
print("  top ten by allocated area units:")
for k, v in unit_ct.most_common(10):
    print(f"      {v:9.2f}  {k}")

price_fields = set()
for s in full[:50]:
    price_fields |= {k for k in s if "pric" in k.lower() or "cost" in k.lower()
                     or "value" in k.lower()}
    for a in (s.get("allocations") or [])[:5]:
        price_fields |= {k for k in a if "pric" in k.lower() or "cost" in k.lower()
                         or "value" in k.lower()}
out["price_fields_in_register"] = sorted(price_fields)
print(f"\n  price or cost fields anywhere in the register: "
      f"{sorted(price_fields) if price_fields else 'none'}")
print("  RQ2's pricing half is therefore NOT COMPUTABLE from the register: no "
      "transaction\n  price is published, so concentration cannot be regressed on price here.")

# --------------------------------------------------------------- B  spatial
print("\nB. SPATIAL DETAIL\n")
d = allocs[allocs.in_primary].copy()
q = d.dist_km.quantile([0.1, 0.25, 0.5, 0.75, 0.9, 0.99]).round(1).to_dict()
out["distance_km_quantiles"] = {str(k): float(v) for k, v in q.items()}
print("  displacement distance (permitting-district population centroid to gain site):")
print("      " + "  ".join(f"p{int(k*100)} {v:.1f}km" for k, v in q.items()))
w = d.area_units.to_numpy(dtype=float)
for thr in (0, 10, 25, 50, 100, 200):
    sh = 100 * w[(d.dist_km > thr).to_numpy()].sum() / w.sum()
    out[f"unit_share_over_{thr}km_pct"] = round(float(sh), 1)
    print(f"      area units delivered more than {thr:4d} km away: {sh:5.1f}%")

recv = d.groupby("dest_nm").area_units.sum().sort_values(ascending=False)
out["receiving_district_hhi"] = hhi(collections.Counter(recv.to_dict()))
out["top10_receiving_districts"] = [[k, round(v, 2)] for k, v in recv.head(10).items()]
print(f"\n  receiving districts: {len(recv)} of {len(lads)} English districts receive any "
      f"off-site unit;\n  Herfindahl of units across receiving districts "
      f"{out['receiving_district_hhi']:.1f}")
print("  top ten receiving districts by area units:")
for k, v in recv.head(10).items():
    print(f"      {v:9.2f}  {k}")

perm = d.groupby("orig_nm").area_units.sum().sort_values(ascending=False)
out["n_permitting_districts"] = int(len(perm))
net = (recv.reindex(sorted(set(recv.index) | set(perm.index))).fillna(0)
       - perm.reindex(sorted(set(recv.index) | set(perm.index))).fillna(0))
out["biggest_net_importers"] = [[k, round(v, 2)] for k, v in net.nlargest(5).items()]
out["biggest_net_exporters"] = [[k, round(v, 2)] for k, v in net.nsmallest(5).items()]
print("\n  largest net importers of units:  " +
      ", ".join(f"{k} {v:+.1f}" for k, v in net.nlargest(5).items()))
print("  largest net exporters of units:  " +
      ", ".join(f"{k} {v:+.1f}" for k, v in net.nsmallest(5).items()))

# --------------------------------------------------------------- C  RQ3
print("\nC. RQ3 HABITAT TRADE (distinctiveness)\n")
wb = openpyxl.load_workbook(RAW / "statutory_biodiversity_metric_1_0_4.xlsx",
                            read_only=True, data_only=True)


def key(t):
    x = (t or "").strip().lower().replace("’", "'")
    x = re.sub(r"\s+", " ", x)
    x = x.replace("heathland and shrub", "heathland and scrub")
    return x


lut = {}
for r in wb["G-1 All Habitats"].iter_rows(min_row=3, values_only=True):
    if r[10]:
        for col in (0, 1):
            if r[col]:
                lut.setdefault(key(r[col]), (str(r[10]).strip().title(), r[11]))
for r in wb["G-6 Hedgerow Data"].iter_rows(min_row=3, values_only=True):
    if r[1] and r[2]:
        lut.setdefault(key(r[1]), (str(r[2]).strip().title(), r[3]))
for r in wb["G-7 WaterC' Data"].iter_rows(min_row=4, values_only=True):
    if r[1] and r[2]:
        lut.setdefault(key(r[1]), (str(r[2]).strip().title(), r[3]))
out["distinctiveness_lut_entries"] = len(lut)
print(f"  distinctiveness lookup built from the Statutory Biodiversity Metric 1.0.4: "
      f"{len(lut)} habitat labels")

BANDS = ["V.Low", "Low", "Medium", "High", "V.High"]


def habrows(node):
    rs = []
    for s in full:
        n = s.get(node) or {}
        for cat in ("areas", "hedgerows", "watercourses"):
            for h in (n.get(cat) or []):
                b, sc = lut.get(key(h.get("type")), (None, None))
                rs.append({"ref": s["referenceNumber"], "module": cat,
                           "type": h.get("type"), "size": h.get("size") or 0.0,
                           "condition": (h.get("condition") or "").strip(),
                           "intervention": h.get("interventionType"),
                           "band": b, "score": sc})
    return pd.DataFrame(rs)


base, impr = habrows("habitats"), habrows("improvements")
res = {}
for lab, df in (("gain-site baseline", base), ("created or enhanced", impr)):
    ar = df[df.module == "areas"]
    m = ar.band.notna()
    tot = ar["size"].sum()
    print(f"\n  {lab}: {len(ar)} area parcels, {tot:.1f} ha; "
          f"band resolved for {m.sum()}/{len(ar)} parcels "
          f"({100*ar.loc[m,'size'].sum()/tot:.1f}% of hectares)")
    comp = (ar[m].groupby("band")["size"].sum() / ar.loc[m, "size"].sum() * 100)
    comp = comp.reindex(BANDS).fillna(0).round(1)
    sc = ar[m].assign(sc=pd.to_numeric(ar.loc[m, "score"], errors="coerce"))
    mean_score = float(np.average(sc.sc, weights=sc["size"]))
    res[lab] = {"parcels": int(len(ar)), "hectares": float(tot),
                "band_resolved_parcels": int(m.sum()),
                "band_resolved_ha_pct": float(100 * ar.loc[m, "size"].sum() / tot),
                "band_share_of_ha_pct": comp.to_dict(),
                "area_weighted_distinctiveness_score": mean_score,
                "unmatched_types": sorted(set(ar.loc[~m, "type"].dropna()))}
    for b in BANDS:
        print(f"      {b:7s} {comp[b]:5.1f}% of hectares")
    print(f"      area-weighted distinctiveness score {mean_score:.3f}")
out["distinctiveness"] = res

iv = impr[impr.module == "areas"].groupby("intervention")["size"].agg(["count", "sum"])
out["intervention_area_ha"] = {k: [int(v["count"]), round(float(v["sum"]), 1)]
                               for k, v in iv.iterrows()}
print("\n  intervention split on the improvement side (area habitats):")
for k, v in iv.iterrows():
    print(f"      {k:10s} {int(v['count']):5d} parcels  {v['sum']:9.1f} ha  "
          f"({100*v['sum']/iv['sum'].sum():.1f}%)")

ivb = (impr[(impr.module == "areas") & impr.band.notna()]
       .pivot_table(index="band", columns="intervention", values="size",
                    aggfunc="sum").reindex(BANDS).fillna(0).round(1))
out["intervention_by_band_ha"] = ivb.to_dict()
print("\n  hectares by distinctiveness band and intervention:")
print("      " + ivb.to_string().replace("\n", "\n      "))

bs = res["gain-site baseline"]["area_weighted_distinctiveness_score"]
im = res["created or enhanced"]["area_weighted_distinctiveness_score"]
out["distinctiveness_uplift_score"] = im - bs
print(f"\n  area-weighted distinctiveness rises from {bs:.3f} on the gain-site baseline "
      f"to {im:.3f}\n  after intervention, an uplift of {im - bs:+.3f} metric points.")
print("  SCOPE: this is the gain site's own uplift.  The register does not record the")
print("  habitat destroyed at the development, so the lost-versus-created comparison")
print("  RQ3 asks for is NOT computable from the register alone.")
out["rq3_scope_note"] = ("register records the gain site's own baseline, not the "
                         "habitat lost at the development; like-for-like replacement "
                         "of the loss is not computable from the register")

# --------------------------------------------------------------- D  thin cells
print("\nD. RARE AND HIGH-SALIENCE CELLS (reported separately, not averaged)\n")
thin = {
    "sites_removed_from_register": int(sites.removal_date.notna().sum()),
    "sites_with_no_allocation_yet": int((sites.n_alloc == 0).sum()),
    "sites_with_allocation": int((sites.n_alloc > 0).sum()),
    "allocations_with_zero_area_units": int((allocs.area_units == 0).sum()),
    "allocations_with_zero_total_units": int((allocs.total_units == 0).sum()),
    "sites_with_multiple_responsible_bodies": int((sites.n_bodies > 1).sum()),
    "baseline_ha_very_high_distinctiveness": float(
        base[(base.module == "areas") & (base.band == "V.High")]["size"].sum()),
    "created_ha_very_high_distinctiveness": float(
        impr[(impr.module == "areas") & (impr.band == "V.High")]["size"].sum()),
    "habitat_rows_type_undefined": int(
        (pd.concat([base, impr]).type.fillna("") == "undefined - undefined").sum()),
    "allocations_dropped_from_primary": int((~allocs.in_primary).sum()),
    "sites_outside_england": int(
        (~sites.site_lad24cd.fillna("").str.startswith("E")).sum()),
}
for k, v in thin.items():
    print(f"  {k:48s} {v}")
out["thin_cells"] = thin

unalloc = sites[sites.n_alloc == 0]
out["unallocated_banked_ha"] = float(unalloc.site_ha.sum())
out["allocated_site_ha"] = float(sites[sites.n_alloc > 0].site_ha.sum())
print(f"\n  banked but unallocated supply: {len(unalloc)} sites, "
      f"{unalloc.site_ha.sum():.1f} ha of the register's "
      f"{sites.site_ha.sum():.1f} ha "
      f"({100*unalloc.site_ha.sum()/sites.site_ha.sum():.1f}%)")

(RES / "supporting.json").write_text(json.dumps(out, indent=1, default=str))
print(f"\nwrote {RES/'supporting.json'}")
