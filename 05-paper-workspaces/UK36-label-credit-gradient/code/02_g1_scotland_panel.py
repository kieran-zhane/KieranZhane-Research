# UK36 G1: Scotland. (1) Stream the on-disk Scottish EPC register (40 quarterly
# CSVs, 2016Q2-2026Q1, 2.6 GB, read in place from UK15) to an LA x lodgement-year
# x band x fuel aggregate. (2) Extract the AiB personal-insolvency LA panel
# (counts and rates per 10,000 adults, FY 2018-19 to 2024-25) from the annual
# publication on disk. (3) Build the SIMD 2020v2 LA deprivation composite
# (population-weighted share of datazones in the most deprived national quintile).
# Deterministic; no downloads in this script.

import json
from pathlib import Path

import openpyxl
import pandas as pd

W = Path(__file__).resolve().parent.parent
RAW = W / "data" / "raw"
PROC = W / "data" / "processed"
RES = W / "results"
SC_DIR = Path(
    "/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
    "Summer 2026 Research/05-paper-workspaces/UK15-heat-pump-incidence/data/raw/scotland_epc"
)

VALID_BANDS = set("ABCDEFG")
SOLID_TOKENS = ("wood", "coal", "anthracite", "smokeless", "biomass", "dual fuel", "solid")


def fuel_cat(s) -> str:
    if s is None or s != s or str(s).strip() == "":
        return "unknown"
    t = str(s).lower()
    if "mains gas" in t:
        return "mains_gas"
    if "electric" in t:
        return "electricity"
    if "oil" in t or "b30" in t or "biodiesel" in t:
        return "oil"
    if "lpg" in t or "lng" in t:
        return "lpg"
    if any(k in t for k in SOLID_TOKENS):
        return "solid_biomass"
    if "community" in t or "heat network" in t:
        return "community"
    return "other"


out = {"paper": "UK36", "step": "g1_scotland"}

# ---------------------------------------------------------------- EPC ------
usecols = ["CURRENT_ENERGY_RATING", "LOCAL_AUTHORITY_LABEL", "MAIN_FUEL", "LODGEMENT_DATE"]
parts = []
n_files = 0
for f in sorted(SC_DIR.glob("Q* *.csv")):
    n_files += 1
    df = pd.read_csv(f, usecols=lambda c: c in usecols, dtype=str,
                     low_memory=True, encoding="utf-8-sig")
    df = df[df.LOCAL_AUTHORITY_LABEL.notna()
            & (df.LOCAL_AUTHORITY_LABEL != "Local Authority")]
    df["band"] = df.CURRENT_ENERGY_RATING.str.strip().str.upper()
    df = df[df.band.isin(VALID_BANDS)]
    df["fuel"] = [fuel_cat(v) for v in df.MAIN_FUEL.to_numpy()]
    df["ly"] = df.LODGEMENT_DATE.str.slice(0, 4)
    g = (df.groupby(["LOCAL_AUTHORITY_LABEL", "ly", "band", "fuel"], dropna=False)
         .size().rename("n").reset_index())
    parts.append(g)
agg = (pd.concat(parts, ignore_index=True)
       .groupby(["LOCAL_AUTHORITY_LABEL", "ly", "band", "fuel"], dropna=False)["n"]
       .sum().reset_index()
       .rename(columns={"LOCAL_AUTHORITY_LABEL": "la_name"}))
agg.to_csv(PROC / "sc_epc_la_year_band_fuel.csv", index=False)
out["epc_files_streamed"] = n_files
out["epc_certificates"] = int(agg.n.sum())
out["epc_las"] = int(agg.la_name.nunique())
out["epc_years"] = sorted(agg.ly.unique().tolist())
known = agg[agg.fuel != "unknown"]
out["epc_fuel_known_share"] = round(float(known.n.sum() / agg.n.sum()), 4)
out["epc_mains_gas_share_of_known"] = round(
    float(known[known.fuel == "mains_gas"].n.sum() / known.n.sum()), 4)
print("EPC aggregate:", out["epc_certificates"], "certs,",
      out["epc_las"], "LAs,", n_files, "files")

# ---------------------------------------------------------------- AiB ------
wb = openpyxl.load_workbook(RAW / "scotland/aib_annual_2024-25.xlsx", data_only=True)


def parse_la_table(sheet):
    ws = wb[sheet]
    rows = list(ws.iter_rows(values_only=True))
    hdr_i = next(i for i, r in enumerate(rows) if r[0] == "Local Authority")
    hdr = rows[hdr_i]
    fy_cols = [(j, str(h)) for j, h in enumerate(hdr)
               if h is not None and str(h).strip()[:2] == "20" and "-" in str(h)]
    recs = []
    for r in rows[hdr_i + 1:]:
        la = r[0]
        if la is None or str(la).strip() in ("Scotland", "Unknown", ""):
            continue
        for j, fy in fy_cols:
            v = r[j]
            if isinstance(v, (int, float)):
                recs.append({"la_name": str(la).strip(), "fy": fy, "value": float(v)})
    return pd.DataFrame(recs)


counts = parse_la_table("Table_la_1a").rename(columns={"value": "insolvencies"})
rates = parse_la_table("Table_la_1b").rename(columns={"value": "rate_per_10k_adults"})
aib = counts.merge(rates, on=["la_name", "fy"], how="left")
aib.to_csv(PROC / "sc_aib_insolvencies_la_fy.csv", index=False)
out["aib_las"] = int(aib.la_name.nunique())
out["aib_fys"] = sorted(aib.fy.unique().tolist())
out["aib_cells"] = int(len(aib))
out["aib_total_2024_25"] = int(aib[aib.fy == "2024-25"].insolvencies.sum())
print("AiB panel:", out["aib_cells"], "cells,", out["aib_fys"])

# ---------------------------------------------------------------- SIMD -----
simd = pd.read_excel(RAW / "scotland/simd2020v2_ranks.xlsx", sheet_name="SIMD 2020v2 ranks")
n_dz = len(simd)
simd["quintile"] = pd.qcut(simd.SIMD2020v2_Rank, 5, labels=False) + 1  # 1 = most deprived
la = simd.groupby("Council_area").apply(
    lambda d: pd.Series({
        "share_dz_most_deprived_quintile":
            float((d.quintile == 1).mul(d.Total_population).sum() / d.Total_population.sum()),
        "mean_rank_pct": float((d.SIMD2020v2_Rank / n_dz).mean()),
    }), include_groups=False).reset_index().rename(columns={"Council_area": "la_name"})
la.to_csv(PROC / "sc_simd_la_composite.csv", index=False)
out["simd_las"] = int(len(la))
print("SIMD LA composite:", len(la), "LAs")

RES.mkdir(exist_ok=True)
json.dump(out, open(RES / "g1_scotland.json", "w"), indent=2, ensure_ascii=False)
print("Wrote results/g1_scotland.json")
