# UK36 G1: France. Four jobs.
# (a) Resolve the departement codes left unjoined at Stage-0 (2A/2B and
#     overseas): audit the union of codes across the seven ADEME label files
#     against geo.api.gouv.fr, quantify what the non-departement codes carry.
# (b) Pull the label x fuel x departement three-way from the ADEME dpe03existant
#     aggregation API (Licence Ouverte, no registration): 7 bands x 6 fuel
#     buckets built from the exact type_energie_principale_chauffage category
#     strings, field=code_departement_ban. Cached to data/raw/france/.
# (c) Filosofi 2021 conditioners per departement: median standard of living
#     (MED_SL) and poverty rate (PR_MD60) from the INSEE DS_FILOSOFI_CC file.
# (d) SUREN panel: parse the 2022 and 2023 editions (downloaded this session)
#     with the same implied-dossiers extraction as Stage-0 used for 2024,
#     giving a three-edition departement panel. Pre-2022 departement annexes
#     were not found machine-readable on the BdF site this session.
# Deterministic; network calls only to data.ademe.fr, cached and skipped on re-run.

import json
import re
import time
import unicodedata
import urllib.parse
import urllib.request
from pathlib import Path

import openpyxl
import pandas as pd

W = Path(__file__).resolve().parent.parent
RAW = W / "data" / "raw" / "france"
PROC = W / "data" / "processed"
RES = W / "results"
CACHE = RAW / "ademe_label_fuel"
CACHE.mkdir(exist_ok=True)

UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) UK36-research"}

out = {"paper": "UK36", "step": "g1_france"}


def norm(s):
    s = unicodedata.normalize("NFKD", str(s))
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]", "", s.lower())


# ------------------------------------------------- (a) code resolution ------
geo = json.load(open(RAW / "geo_departements.json"))
geo_codes = {d["code"] for d in geo}
name2code = {norm(d["nom"]): d["code"] for d in geo}

label_counts = {}
for E in "ABCDEFG":
    d = json.load(open(RAW / f"ademe_dpe03_dep_etiquette_{E}.json"))
    for a in d["aggs"]:
        label_counts.setdefault(a["value"], {})[E] = a["total"]
all_codes = set(label_counts)
non_dep = sorted(all_codes - geo_codes)
COLLECTIVITY = {"975": "Saint-Pierre-et-Miquelon", "977": "Saint-Barthelemy",
                "978": "Saint-Martin", "984": "TAAF", "986": "Wallis-et-Futuna",
                "987": "Polynesie francaise", "988": "Nouvelle-Caledonie",
                "989": "Clipperton"}
audit = []
for c in non_dep:
    n = sum(label_counts[c].values())
    audit.append({"code": c, "n_dpe": n,
                  "class": COLLECTIVITY.get(c, "artefact/unknown")})
n_total = sum(sum(v.values()) for v in label_counts.values())
n_dep = sum(sum(label_counts[c].values()) for c in all_codes & geo_codes)
out["code_audit"] = {
    "ademe_codes_total": len(all_codes),
    "departement_codes_joined": len(all_codes & geo_codes),
    "corsica_2A_2B_join": bool({"2A", "2B"} <= (all_codes & geo_codes)),
    "non_departement_codes": audit,
    "dpe_in_departements": n_dep,
    "dpe_outside_departements": n_total - n_dep,
    "share_outside": round((n_total - n_dep) / n_total, 6),
}
print("code audit:", out["code_audit"]["share_outside"], "outside departements;",
      "2A/2B join:", out["code_audit"]["corsica_2A_2B_join"])

# ------------------------------------------------- (b) label x fuel x dep ---
fuel_nat = json.load(open(RAW / "ademe_dpe03_fuel_national.json"))
cats = [a["value"] for a in fuel_nat["aggs"]]


def bucket(cat: str) -> str:
    t = norm(cat)
    if "gaznaturel" in t:
        return "mains_gas"
    if "electricite" in t:
        return "electricity"
    if "fioul" in t:
        return "oil"
    if t in ("gpl", "propane", "butane"):
        return "lpg"
    if "bois" in t or "charbon" in t:
        return "solid_biomass"
    if "reseau" in t:
        return "community"
    return "other"          # Non affecte


buckets = {}
for c in cats:
    buckets.setdefault(bucket(c), []).append(c)
out["fuel_bucket_map"] = {b: v for b, v in buckets.items()}

BASE = ("https://data.ademe.fr/data-fair/api/v1/datasets/dpe03existant/"
        "values_agg?field=code_departement_ban&agg_size=120&size=0&qs=")


def fetch(band, bname, members):
    f = CACHE / f"label_{band}_fuel_{bname}.json"
    if f.exists():
        return json.load(open(f))
    ors = " OR ".join(f'"{m}"' for m in members)
    qs = f'etiquette_dpe:"{band}" AND type_energie_principale_chauffage:({ors})'
    url = BASE + urllib.parse.quote(qs, safe="")
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        d = json.loads(r.read().decode())
    json.dump(d, open(f, "w"), ensure_ascii=False)
    time.sleep(0.25)
    return d


rows = []
for band in "ABCDEFG":
    for bname, members in sorted(buckets.items()):
        d = fetch(band, bname, members)
        for a in d["aggs"]:
            rows.append({"dep_code": a["value"], "band": band,
                         "fuel": bname, "n": a["total"]})
lf = pd.DataFrame(rows)
lf = lf[lf.dep_code.isin(geo_codes)]
lf.to_csv(PROC / "fr_dep_label_fuel.csv", index=False)
# closure check against the per-label files
per_label_bucketed = lf.groupby("band").n.sum().to_dict()
per_label_direct = {E: sum(label_counts[c].get(E, 0) for c in all_codes & geo_codes)
                    for E in "ABCDEFG"}
out["label_fuel_pull"] = {
    "cells": int(len(lf)),
    "total_bucketed": int(lf.n.sum()),
    "per_label_bucketed": {k: int(v) for k, v in per_label_bucketed.items()},
    "per_label_direct": per_label_direct,
    "coverage_of_labelled": round(lf.n.sum() / sum(per_label_direct.values()), 4),
}
print("label x fuel pull:", out["label_fuel_pull"]["total_bucketed"], "of",
      sum(per_label_direct.values()), "labelled DPE bucketed")

# ------------------------------------------------- (c) Filosofi -------------
fil = pd.read_csv(RAW / "DS_FILOSOFI_CC_data.csv", sep=";", dtype=str)
fil.columns = [c.strip('"') for c in fil.columns]
dep = fil[(fil.GEO_OBJECT == "DEP")
          & (fil.FILOSOFI_MEASURE.isin(["MED_SL", "PR_MD60"]))].copy()
dep["OBS_VALUE"] = pd.to_numeric(dep.OBS_VALUE.str.replace(",", "."), errors="coerce")
piv = dep.pivot_table(index="GEO", columns="FILOSOFI_MEASURE",
                      values="OBS_VALUE", aggfunc="first").reset_index()
piv.columns.name = None
piv = piv.rename(columns={"GEO": "dep_code", "MED_SL": "median_std_living_eur",
                          "PR_MD60": "poverty_rate_pct"})
piv = piv[piv.dep_code.isin(geo_codes)]
piv.to_csv(PROC / "fr_dep_filosofi_2021.csv", index=False)
out["filosofi"] = {
    "departements": int(len(piv)),
    "median_of_medians_eur": float(piv.median_std_living_eur.median()),
    "poverty_rate_range_pct": [float(piv.poverty_rate_pct.min()),
                               float(piv.poverty_rate_pct.max())],
    "missing_poverty": int(piv.poverty_rate_pct.isna().sum()),
}
print("filosofi:", out["filosofi"])

# ------------------------------------------------- (d) SUREN panel ----------
fr_alias = {"indreetloir": "indreetloire"}


def parse_suren(glob_pat, year):
    recs = {}
    for fx in sorted(RAW.glob(glob_pat)):
        wb = openpyxl.load_workbook(fx, data_only=True)
        for sn in wb.sheetnames:
            if sn.startswith("Comparaison") or sn == sn.upper():
                continue
            ws = wb[sn]
            for r in ws.iter_rows(min_row=1, max_row=60, max_col=9, values_only=True):
                if r[1] == "Dettes financières" and r[3] is not None and r[6] is not None:
                    n_doss, part = float(r[3]), float(r[6])
                    if part > 0:
                        recs[sn] = round(n_doss / part * 100)
                    break
    rows = []
    for sn, v in recs.items():
        code = name2code.get(fr_alias.get(norm(sn), norm(sn)))
        if code:
            rows.append({"dep_code": code, "year": year, "dossiers_implied": v})
    return rows, len(recs)


suren_rows = []
for pat, yr in [("suren-2022_dettes_*.xlsx", 2022),
                ("SUREN-2023_DETTES_*.xlsx", 2023),
                ("SUREN-2024_DETTES_*.xlsx", 2024)]:
    rows, n_sheets = parse_suren(pat, yr)
    suren_rows.extend(rows)
    out[f"suren_{yr}"] = {"sheets": n_sheets, "matched": len(rows),
                          "national_implied": int(sum(r["dossiers_implied"] for r in rows))}
    print(f"SUREN {yr}: {n_sheets} sheets, {len(rows)} matched,",
          out[f"suren_{yr}"]["national_implied"], "dossiers implied")
sur = pd.DataFrame(suren_rows)
sur.to_csv(PROC / "fr_suren_dep_year.csv", index=False)
out["suren_panel_cells"] = int(len(sur))

RES.mkdir(exist_ok=True)
json.dump(out, open(RES / "g1_france.json", "w"), indent=2, ensure_ascii=False)
print("Wrote results/g1_france.json")
