"""UK20 / SUS-1  G2 panel construction.

Builds the analysis panel that every later script reads.

  sites      one row per registered biodiversity gain site (312)
  allocs     one row per development-to-gain-site allocation (2419)
  lads       one row per 2024 local authority district in England, with a
             population-weighted deprivation percentile and a rural-urban class

Geography is done in pure Python: OS National Grid references parse to
easting/northing, and an even-odd ray-casting point-in-polygon runs against the
ONS LAD (Dec 2024) BGC boundaries already served in EPSG:27700.  No geopandas,
no pyproj, no reprojection.

Deprivation scale used throughout: an LSOA's national IMD 2019 rank is mapped to
a percentile p = 100*(rank-0.5)/32844 with rank 1 = most deprived, so p is LOW in
deprived neighbourhoods and HIGH in affluent ones.  A district's value is the
population-weighted mean of its LSOAs' p.  A positive origin-to-destination
change therefore means compensation is delivered somewhere LESS deprived than
the district that permitted the development.

SEED = 0.  No wall-clock dependence.  Writes data/processed/*.parquet and
results/panel_build.json.
"""
import collections
import csv
import json
import math
import re
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 0
ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROC = ROOT / "data" / "processed"
RES = ROOT / "results"
PROC.mkdir(parents=True, exist_ok=True)
RES.mkdir(parents=True, exist_ok=True)

rep = {}


# --------------------------------------------------------------------------- #
# 1.  OS National Grid reference -> easting / northing (metres)
# --------------------------------------------------------------------------- #
def osgb_en(ref):
    if not ref:
        return None
    r = ref.strip().upper().replace(" ", "")
    m = re.match(r"^([A-Z]{2})(\d+)$", r)
    if not m:
        return None
    c1, c2 = ord(m.group(1)[0]) - 65, ord(m.group(1)[1]) - 65
    if c1 > 7:
        c1 -= 1
    if c2 > 7:
        c2 -= 1
    e100 = ((c1 - 2) % 5) * 5 + (c2 % 5)
    n100 = (19 - (c1 // 5) * 5) - (c2 // 5)
    if not (0 <= e100 <= 7 and 0 <= n100 <= 12):
        return None
    d = m.group(2)
    if len(d) % 2:
        return None
    h = len(d) // 2
    if h == 0:
        de = dn = 0
        scale = 100000
    else:
        de, dn = int(d[:h]), int(d[h:])
        scale = 10 ** (5 - h)
    return e100 * 100000 + de * scale, n100 * 100000 + dn * scale


# --------------------------------------------------------------------------- #
# 2.  Point in polygon over Esri JSON rings (even-odd, handles holes)
# --------------------------------------------------------------------------- #
class LadIndex:
    def __init__(self, path):
        d = json.load(open(path))
        self.codes, self.names, self.rings = [], [], []
        self.cx, self.cy = [], []
        bb = []
        for f in d["features"]:
            a = f["attributes"]
            rings = [np.asarray(r, dtype=float) for r in f["geometry"]["rings"]]
            allpts = np.vstack(rings)
            bb.append([allpts[:, 0].min(), allpts[:, 0].max(),
                       allpts[:, 1].min(), allpts[:, 1].max()])
            self.codes.append(a["LAD24CD"])
            self.names.append(a["LAD24NM"])
            self.cx.append(a["BNG_E"])
            self.cy.append(a["BNG_N"])
            self.rings.append(rings)
        self.bb = np.asarray(bb)
        self.cx = np.asarray(self.cx, dtype=float)
        self.cy = np.asarray(self.cy, dtype=float)

    @staticmethod
    def _in_ring(x, y, ring):
        xs, ys = ring[:, 0], ring[:, 1]
        x1, y1 = xs[:-1], ys[:-1]
        x2, y2 = xs[1:], ys[1:]
        cross = ((y1 > y) != (y2 > y))
        if not cross.any():
            return False
        with np.errstate(divide="ignore", invalid="ignore"):
            xint = x1 + (y - y1) * (x2 - x1) / (y2 - y1)
        return bool((cross & (x < xint)).sum() % 2)

    def locate(self, x, y):
        """Return (index, mode) where mode is 'in' or 'nearest'."""
        cand = np.where((self.bb[:, 0] <= x) & (x <= self.bb[:, 1]) &
                        (self.bb[:, 2] <= y) & (y <= self.bb[:, 3]))[0]
        for i in cand:
            odd = 0
            for ring in self.rings[i]:
                odd ^= int(self._in_ring(x, y, ring))
            if odd:
                return int(i), "in"
        return int(np.argmin((self.cx - x) ** 2 + (self.cy - y) ** 2)), "nearest"


print("[1] loading LAD (Dec 2024) BGC boundaries, EPSG:27700 ...", flush=True)
lad = LadIndex(RAW / "lad24_bgc_27700.json")
eng = [i for i, c in enumerate(lad.codes) if c.startswith("E")]
print(f"    {len(lad.codes)} districts loaded, {len(eng)} in England")
rep["lad24_districts_total"] = len(lad.codes)
rep["lad24_districts_england"] = len(eng)


# --------------------------------------------------------------------------- #
# 3.  LSOA 2011 centroids -> LAD 2024, then IoD2019 -> district deprivation
# --------------------------------------------------------------------------- #
print("[2] assigning 2011 LSOA population-weighted centroids to 2024 districts ...", flush=True)
pwc = json.load(open(RAW / "lsoa11_pwc_27700.json"))
rows, n_near = [], 0
for f in pwc["features"]:
    g = f.get("geometry")
    if not g:
        continue
    i, mode = lad.locate(g["x"], g["y"])
    n_near += (mode == "nearest")
    rows.append((f["attributes"]["lsoa11cd"], lad.codes[i], lad.names[i], mode))
lsoa_lad = pd.DataFrame(rows, columns=["lsoa11cd", "lad24cd", "lad24nm", "assign_mode"])
print(f"    {len(lsoa_lad)} centroids placed "
      f"({n_near} fell outside every generalised polygon and took the nearest district)")
rep["lsoa_centroids_placed"] = len(lsoa_lad)
rep["lsoa_centroids_nearest_fallback"] = int(n_near)

iod = pd.read_csv(RAW / "iod2019_file7.csv")
IMD_RANK = "Index of Multiple Deprivation (IMD) Rank (where 1 is most deprived)"
IMD_SCORE = "Index of Multiple Deprivation (IMD) Score"
POP = "Total population: mid 2015 (excluding prisoners)"
N_LSOA = len(iod)
iod = iod.rename(columns={"LSOA code (2011)": "lsoa11cd"})
iod["imd_pct"] = 100.0 * (iod[IMD_RANK] - 0.5) / N_LSOA   # 0 = most deprived
iod = iod[["lsoa11cd", "imd_pct", IMD_SCORE, IMD_RANK, POP]].rename(
    columns={IMD_SCORE: "imd_score", IMD_RANK: "imd_rank", POP: "pop2015"})
print(f"    IoD2019 loaded: {N_LSOA} LSOAs")
rep["iod2019_lsoas"] = int(N_LSOA)

lsoa = lsoa_lad.merge(iod, on="lsoa11cd", how="inner")
print(f"    {len(lsoa)} English LSOAs joined to a 2024 district")
rep["lsoa_joined_to_lad"] = len(lsoa)

rows = []
for (cd, nm), d in lsoa.groupby(["lad24cd", "lad24nm"], sort=True):
    w = d["pop2015"].to_numpy(dtype=float)
    rows.append({
        "lad24cd": cd, "lad24nm": nm, "n_lsoa": len(d), "pop2015": float(w.sum()),
        "imd_pct_popw": float(np.average(d["imd_pct"].to_numpy(dtype=float), weights=w)),
        "imd_score_popw": float(np.average(d["imd_score"].to_numpy(dtype=float), weights=w)),
    })
lads = pd.DataFrame(rows)
lads = lads.merge(
    pd.DataFrame({"lad24cd": lad.codes, "lad_e": lad.cx, "lad_n": lad.cy}),
    on="lad24cd", how="left")

ruc = json.load(open(RAW / "lad24_ruc21.json"))
ruc = pd.DataFrame([f["attributes"] for f in ruc["features"]])[
    ["LAD24CD", "RUC21CD", "RUC21NM", "Urban_rural_flag"]].rename(
    columns={"LAD24CD": "lad24cd", "RUC21CD": "ruc21cd",
             "RUC21NM": "ruc21nm", "Urban_rural_flag": "ruc_flag"})
lads = lads.merge(ruc, on="lad24cd", how="left")
print(f"    district panel: {len(lads)} English districts, "
      f"IMD percentile {lads.imd_pct_popw.min():.1f}-{lads.imd_pct_popw.max():.1f}, "
      f"{lads.ruc_flag.isna().sum()} without a rural-urban class")
rep["lad_panel_rows"] = len(lads)
rep["lad_panel_missing_ruc"] = int(lads.ruc_flag.isna().sum())


# --------------------------------------------------------------------------- #
# 4.  LPA name -> district, from the ONS LAD24 to LPA24 lookup
# --------------------------------------------------------------------------- #
def norm_lpa(nm):
    """Normalise an LPA label for matching.  The register mixes a typographic
    apostrophe, a straight apostrophe and a mis-decoded UTF-8 apostrophe for the
    same authority, so all three collapse to nothing."""
    x = (nm or "").strip()
    x = x.replace("â€™", "'").replace("’", "'")
    x = re.sub(r"\s+", " ", x).upper()
    while True:
        y = re.sub(r"\s+(CITY COUNCIL|COUNTY COUNCIL|BOROUGH COUNCIL|"
                   r"DISTRICT COUNCIL|COUNCIL|LPA)$", "", x)
        if y == x:
            break
        x = y
    x = x.replace("'", "").replace(",", "")
    return x.strip()


lp = pd.DataFrame([f["attributes"] for f in
                   json.load(open(RAW / "lad24_lpa24.json"))["features"]])
lpa_to_lads = collections.defaultdict(list)
for _, r in lp.iterrows():
    lpa_to_lads[norm_lpa(r["LPA24NM"])].append(r["LAD24CD"])

# county (minerals and waste) planning authorities: a county LPA covers all of
# its constituent districts
cty = pd.DataFrame([f["attributes"] for f in
                    json.load(open(RAW / "lad24_cty24.json"))["features"]])
for nm, d in cty.groupby("CTY24NM"):
    lpa_to_lads.setdefault(norm_lpa(nm), list(d["LAD24CD"]))
    lpa_to_lads.setdefault(norm_lpa(nm + " County Council"), list(d["LAD24CD"]))

# legacy district names abolished by the 2023 reorganisation, still used by some
# planning references in the register; each maps into exactly one 2024 district
LEGACY = {"CARLISLE": "Cumberland", "RYEDALE": "North Yorkshire",
          "ALLERDALE": "Cumberland", "COPELAND": "Cumberland",
          "EDEN": "Westmorland and Furness", "BARROW-IN-FURNESS": "Westmorland and Furness",
          "SOUTH LAKELAND": "Westmorland and Furness",
          "CRAVEN": "North Yorkshire", "HAMBLETON": "North Yorkshire",
          "HARROGATE": "North Yorkshire", "RICHMONDSHIRE": "North Yorkshire",
          "SCARBOROUGH": "North Yorkshire", "SELBY": "North Yorkshire",
          "MENDIP": "Somerset", "SEDGEMOOR": "Somerset",
          "SOUTH SOMERSET": "Somerset", "SOMERSET WEST AND TAUNTON": "Somerset",
          "HULL": "Kingston upon Hull, City of"}
name_to_cd = dict(zip(lad.names, lad.codes))
for k, v in LEGACY.items():
    if v in name_to_cd:
        lpa_to_lads.setdefault(k, [name_to_cd[v]])
rep["ons_lpa24_names"] = len(lpa_to_lads)


# --------------------------------------------------------------------------- #
# 5.  The register
# --------------------------------------------------------------------------- #
print("[3] parsing the biodiversity gain sites register ...", flush=True)
full = json.load(open(RAW / "bng_sites_full.json"))


def norm_body(b):
    x = re.sub(r"\s+", " ", (b or "").strip().upper())
    x = re.sub(r"\bLIMITED\b", "LTD", x)
    x = re.sub(r"[.,]", "", x)
    return re.sub(r"\bLTD\b", "", x).strip()


site_rows = []
for s in full:
    en = osgb_en(s.get("gridReference"))
    i, mode = lad.locate(*en) if en else (None, "none")
    bodies = s.get("responsibleBodies") or []
    site_rows.append({
        "ref": s["referenceNumber"],
        "site_e": en[0] if en else np.nan,
        "site_n": en[1] if en else np.nan,
        "site_ha": s.get("siteSize"),
        "start_date": s.get("startDate"),
        "removal_date": s.get("removalDate"),
        "n_bodies": len(bodies),
        "body": norm_body(bodies[0]) if bodies else "(none)",
        "site_lad24cd": lad.codes[i] if i is not None else None,
        "site_lad24nm": lad.names[i] if i is not None else None,
        "site_locate_mode": mode,
        "n_alloc": len(s.get("allocations") or []),
    })
sites = pd.DataFrame(site_rows)
print(f"    {len(sites)} sites; located in a district: "
      f"{(sites.site_locate_mode == 'in').sum()} exactly, "
      f"{(sites.site_locate_mode == 'nearest').sum()} by nearest district")
rep["sites"] = len(sites)
rep["sites_pip_exact"] = int((sites.site_locate_mode == "in").sum())
rep["sites_pip_nearest"] = int((sites.site_locate_mode == "nearest").sum())
rep["sites_in_wales_or_outside_england"] = int(
    (~sites.site_lad24cd.fillna("").str.startswith("E")).sum())

alloc_rows = []
for s in full:
    for a in (s.get("allocations") or []):
        alloc_rows.append({
            "ref": s["referenceNumber"],
            "dev_ref": a.get("developerReference"),
            "lpa_raw": (a.get("localPlanningAuthority") or "").strip(),
            "planning_ref": (a.get("planningReference") or "").strip(),
            "project": a.get("projectName"),
            "area_units": a.get("areaUnits") or 0.0,
            "hedge_units": a.get("hedgerowUnits") or 0.0,
            "wc_units": a.get("watercoursesUnits") or 0.0,
        })
allocs = pd.DataFrame(alloc_rows)
allocs["total_units"] = allocs.area_units + allocs.hedge_units + allocs.wc_units
print(f"    {len(allocs)} allocations, {allocs.ref.nunique()} distinct gain sites, "
      f"{allocs.dev_ref.nunique()} distinct developments")
rep["allocations"] = len(allocs)
rep["allocated_sites"] = int(allocs.ref.nunique())
rep["distinct_developments"] = int(allocs.dev_ref.nunique())

# origin district from the LPA string
o_cd, o_multi, o_all = [], [], []
for nm in allocs.lpa_raw:
    cds = lpa_to_lads.get(norm_lpa(nm), [])
    o_cd.append(cds[0] if len(cds) == 1 else None)
    o_multi.append(len(cds))
    o_all.append(";".join(cds))
allocs["orig_lad24cd"] = o_cd
allocs["orig_lpa_n_lads"] = o_multi
allocs["orig_lad24cd_all"] = o_all
unmatched = sorted(set(allocs.loc[allocs.orig_lpa_n_lads == 0, "lpa_raw"]))
multi = sorted(set(allocs.loc[allocs.orig_lpa_n_lads > 1, "lpa_raw"]))
print(f"    LPA string -> district: {int((allocs.orig_lpa_n_lads == 1).sum())} one-to-one, "
      f"{int((allocs.orig_lpa_n_lads > 1).sum())} span several districts, "
      f"{int((allocs.orig_lpa_n_lads == 0).sum())} unmatched")
print(f"    unmatched LPA names: {unmatched}")
print(f"    multi-district LPA names: {multi}")
rep["alloc_lpa_one_to_one"] = int((allocs.orig_lpa_n_lads == 1).sum())
rep["alloc_lpa_multi_district"] = int((allocs.orig_lpa_n_lads > 1).sum())
rep["alloc_lpa_unmatched"] = int((allocs.orig_lpa_n_lads == 0).sum())
rep["lpa_unmatched_names"] = unmatched
rep["lpa_multi_district_names"] = multi


# --------------------------------------------------------------------------- #
# 6.  Join deprivation, rural-urban class and distance onto the allocations
# --------------------------------------------------------------------------- #
key = lads.set_index("lad24cd")
allocs = allocs.merge(
    sites[["ref", "site_e", "site_n", "site_lad24cd", "site_ha", "body", "n_alloc"]],
    on="ref", how="left")

for side, cd in (("orig", "orig_lad24cd"), ("dest", "site_lad24cd")):
    allocs[f"{side}_imd_pct"] = allocs[cd].map(key["imd_pct_popw"])
    allocs[f"{side}_imd_score"] = allocs[cd].map(key["imd_score_popw"])
    allocs[f"{side}_ruc"] = allocs[cd].map(key["ruc_flag"])
    allocs[f"{side}_ruc_cd"] = allocs[cd].map(key["ruc21cd"])
    allocs[f"{side}_nm"] = allocs[cd].map(key["lad24nm"])
allocs["orig_e"] = allocs.orig_lad24cd.map(key["lad_e"])
allocs["orig_n"] = allocs.orig_lad24cd.map(key["lad_n"])
allocs["dist_km"] = np.hypot(allocs.site_e - allocs.orig_e,
                             allocs.site_n - allocs.orig_n) / 1000.0
allocs["cross_lad"] = np.where(allocs.orig_lad24cd.notna() & allocs.site_lad24cd.notna(),
                               allocs.orig_lad24cd != allocs.site_lad24cd, np.nan)
allocs["imd_shift"] = allocs.dest_imd_pct - allocs.orig_imd_pct

# wide-origin variant: for LPAs that cover several districts (national parks,
# county minerals-and-waste authorities, a development corporation) take the
# population-weighted mean of the constituent districts.  Used only as a
# robustness check; the primary sample is the one-to-one matches.
pop = key["pop2015"]
imd = key["imd_pct_popw"]
lad_e, lad_n = key["lad_e"], key["lad_n"]
wide_imd, wide_e, wide_n = [], [], []
for s in allocs.orig_lad24cd_all:
    cds = [c for c in s.split(";") if c in key.index] if s else []
    if not cds:
        wide_imd.append(np.nan); wide_e.append(np.nan); wide_n.append(np.nan); continue
    w = pop.loc[cds].to_numpy(dtype=float)
    wide_imd.append(float(np.average(imd.loc[cds].to_numpy(dtype=float), weights=w)))
    wide_e.append(float(np.average(lad_e.loc[cds].to_numpy(dtype=float), weights=w)))
    wide_n.append(float(np.average(lad_n.loc[cds].to_numpy(dtype=float), weights=w)))
allocs["orig_imd_pct_wide"] = wide_imd
allocs["dist_km_wide"] = np.hypot(allocs.site_e - np.asarray(wide_e),
                                  allocs.site_n - np.asarray(wide_n)) / 1000.0
allocs["imd_shift_wide"] = allocs.dest_imd_pct - allocs.orig_imd_pct_wide

ok = allocs.orig_imd_pct.notna() & allocs.dest_imd_pct.notna()
allocs["in_primary"] = ok
print(f"[4] analysis sample: {int(ok.sum())}/{len(allocs)} allocations carry both an "
      f"origin and a destination deprivation value")
rep["primary_sample_allocations"] = int(ok.sum())
rep["primary_sample_sites"] = int(allocs.loc[ok, "ref"].nunique())
rep["primary_sample_bodies"] = int(allocs.loc[ok, "body"].nunique())
rep["primary_sample_area_units"] = float(allocs.loc[ok, "area_units"].sum())
rep["primary_sample_total_units"] = float(allocs.loc[ok, "total_units"].sum())
okw = allocs.orig_imd_pct_wide.notna() & allocs.dest_imd_pct.notna()
allocs["in_wide"] = okw
print(f"    wide-origin sample (adds LPAs covering several districts): {int(okw.sum())}")
rep["wide_sample_allocations"] = int(okw.sum())
rep["still_unmatched_allocations"] = int((~okw).sum())
rep["still_unmatched_names"] = sorted(set(allocs.loc[~okw, "lpa_raw"]))

sites.to_parquet(PROC / "sites.parquet", index=False)
allocs.to_parquet(PROC / "allocations.parquet", index=False)
lads.to_parquet(PROC / "lads.parquet", index=False)
lsoa.to_parquet(PROC / "lsoa_imd.parquet", index=False)
(RES / "panel_build.json").write_text(json.dumps(rep, indent=1, default=str))

print("\nwrote data/processed/{sites,allocations,lads,lsoa_imd}.parquet")
print("wrote results/panel_build.json")
