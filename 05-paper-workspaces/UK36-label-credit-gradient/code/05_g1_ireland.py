# UK36 G1: Ireland. Three jobs.
# (a) Record the data.courts.ie audit: the machine-readable annual-report
#     dataset (downloaded this session) is national-grain only, no county or
#     court-office column, so the county possession outcome named at Stage-0
#     as a G1 check does NOT exist machine-readable. The Irish leg stays
#     label-rich, outcome-national.
# (b) Build the county x year x band and county x year x fuel label panels
#     from the CSO EBA02 cube on disk.
# (c) Fetch CSO CIA02 county disposable income per person (open PxStat, no
#     registration) as the county conditioner, cached.
# Deterministic; the only network call is the cached CIA02 fetch.

import json
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

W = Path(__file__).resolve().parent.parent
RAW = W / "data" / "raw" / "ireland"
PROC = W / "data" / "processed"
RES = W / "results"

out = {"paper": "UK36", "step": "g1_ireland"}

# ------------------------------------------------- (a) courts audit ---------
cr = pd.read_csv(RAW / "courts_annual_report_2024.csv")
poss = cr[cr.CATEGORY.str.contains("Possession", case=False)
          & (cr.AREA_OF_LAW == "Civil")]
out["courts_audit"] = {
    "dataset": "data.courts.ie annual-report-2024.csv (also 2017-2023 editions)",
    "columns": cr.columns.tolist(),
    "geographic_dimension": False,
    "civil_possession_rows": poss[["JURISDICTION", "CATEGORY", "INCOMING", "RESOLVED"]]
        .to_dict("records"),
    "verdict": "NO county or court-office grain in the machine-readable datasets; "
               "county possession outcome does not exist open; IE leg stays national-only",
}
print("courts audit: geographic dimension =", False)

# ------------------------------------------------- (b) EBA02 panels ---------
js = json.load(open(RAW / "cso_EBA02_ber_county.json"))
dims = js["id"]
sizes = js["size"]
idx = {d: list(js["dimension"][d]["category"]["index"]) for d in dims}
lab = {d: js["dimension"][d]["category"]["label"] for d in dims}
arr = np.array(js["value"], dtype=float).reshape(sizes)
pos = {d: i for i, d in enumerate(dims)}
D_RATING, D_FUEL, D_CTY = "C03440V04149", "C03442V04151", "C03444V04153"
D_TYPE, D_PERIOD = "C03151V03803", "C03441V04150"
years = idx["TLIST(A1)"]

sel = [slice(None)] * len(dims)
sel[pos["STATISTIC"]] = 0
sel[pos[D_TYPE]] = idx[D_TYPE].index("-")
sel[pos[D_PERIOD]] = idx[D_PERIOD].index("-")

# year x rating x county at fuel total
s1 = list(sel)
s1[pos[D_FUEL]] = idx[D_FUEL].index("-")
cube_rating = arr[tuple(s1)]          # year x rating x county
# year x fuel x county at rating total
s2 = list(sel)
s2[pos[D_RATING]] = idx[D_RATING].index("-")
cube_fuel = arr[tuple(s2)]            # year x fuel x county

cty_codes = idx[D_CTY]
cty_names = [lab[D_CTY][c] for c in cty_codes]
all_cty = cty_codes.index("-")

rows = []
for iy, y in enumerate(years):
    for ir, rc in enumerate(idx[D_RATING]):
        if rc == "-":
            continue
        for ic, cc in enumerate(cty_codes):
            if ic == all_cty:
                continue
            v = cube_rating[iy, ir, ic]
            if v == v and v > 0:
                rows.append({"county": cty_names[ic], "year": int(y),
                             "band": lab[D_RATING][rc], "n": int(v)})
band_df = pd.DataFrame(rows)
band_df.to_csv(PROC / "ie_county_year_band.csv", index=False)

rows = []
for iy, y in enumerate(years):
    for if_, fc in enumerate(idx[D_FUEL]):
        if fc == "-":
            continue
        for ic, cc in enumerate(cty_codes):
            if ic == all_cty:
                continue
            v = cube_fuel[iy, if_, ic]
            if v == v and v > 0:
                rows.append({"county": cty_names[ic], "year": int(y),
                             "fuel": lab[D_FUEL][fc], "n": int(v)})
fuel_df = pd.DataFrame(rows)
fuel_df.to_csv(PROC / "ie_county_year_fuel.csv", index=False)
out["eba02"] = {
    "years": f"{years[0]}-{years[-1]}",
    "counties": int(band_df.county.nunique()),
    "band_cells": int(len(band_df)),
    "audits_total_band_cube": int(band_df.n.sum()),
    "fuel_cells": int(len(fuel_df)),
    "e_or_worse_categories": ["E", "F-G"],
}
print("EBA02 panels:", out["eba02"]["band_cells"], "band cells,",
      out["eba02"]["counties"], "counties")

# ------------------------------------------------- (c) CIA02 incomes --------
cia = RAW / "cso_CIA02_county_income.json"
if not cia.exists():
    url = ("https://ws.cso.ie/public/api.restful/PxStat.Data.Cube_API.ReadDataset/"
           "CIA02/JSON-stat/2.0/en")
    req = urllib.request.Request(url, headers={"User-Agent": "UK36-research"})
    with urllib.request.urlopen(req, timeout=120) as r:
        cia.write_bytes(r.read())
cj = json.load(open(cia))
cdims = cj["id"]
csizes = cj["size"]
cidx = {d: list(cj["dimension"][d]["category"]["index"]) for d in cdims}
clab = {d: cj["dimension"][d]["category"]["label"] for d in cdims}
carr = np.array(cj["value"], dtype=float).reshape(csizes)
stat_labels = {c: clab[cdims[0]][c] for c in cidx[cdims[0]]}
# take disposable income per person, latest year
stat_code = next(c for c, l in stat_labels.items() if "isposable" in l and "er" in l)
cyears = cidx["TLIST(A1)"]
cty_dim = [d for d in cdims if d.startswith("C")][0]
si = cidx[cdims[0]].index(stat_code)
yi = len(cyears) - 1
rows = []
for ic, cc in enumerate(cidx[cty_dim]):
    v = carr[si, yi, ic]
    if v == v:
        rows.append({"region": clab[cty_dim][cc], "disposable_income_pp": float(v),
                     "year": cyears[yi]})
inc = pd.DataFrame(rows)
inc.to_csv(PROC / "ie_county_income.csv", index=False)
out["cia02"] = {"statistic": stat_labels[stat_code], "year": cyears[yi],
                "regions": int(len(inc))}
print("CIA02:", out["cia02"])

json.dump(out, open(RES / "g1_ireland.json", "w"), indent=2, ensure_ascii=False)
print("Wrote results/g1_ireland.json")
