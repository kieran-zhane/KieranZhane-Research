"""
UK-11 — step 2: clean and harmonise to an England LA x year panel.

Outputs (data/processed/):
  eco_cumulative_la.csv       LA(2023) x year-end cumulative ECO measures, Dec 2018-Dec 2025
  eco_flows_la_year.csv       LA(2023) x year annual ECO delivery flow, 2019-2025
  fuel_poverty_la_year.csv    LA(2023) x data-year fuel poverty, 2017-2024 (LIHC/LILEE tagged)
  possessions_la_year.csv     LA(2023) x year mortgage & landlord possession actions, 2017-2025
  la_static.csv               LA(2023): IMD 2019, Census 2021 households, GHG voucher measures
  analysis_panel.csv          merged LA(2023) x year panel

Harmonisation notes (all handled in code, documented in RESULTS.md):
  * All geographies mapped to April-2023 English lower-tier local authorities
    (296 LADs) by aggregating predecessor districts (2019-2023 local
    government reorganisations). Counts are summed; rates recomputed.
  * Fuel poverty metric changed from LIHC (data years <=2018) to LILEE
    (data years >=2019). Series are tagged by metric and NEVER spliced;
    panel regressions use LILEE years only.
  * ECO annual flows are first differences of successive editions'
    cumulative counts; small negative differences (revisions) are
    reported and floored at zero.
"""
import os
import re
import zipfile

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "..", "data", "raw")
OUT = os.path.join(HERE, "..", "data", "processed")
os.makedirs(OUT, exist_ok=True)

ENG_LAD_PREFIX = ("E06", "E07", "E08", "E09")

# Predecessor -> April-2023 LTLA successor mapping (England reorganisations 2019-2023)
SUCCESSOR = {
    # Bournemouth, Christchurch and Poole (Apr 2019)
    "E06000028": "E06000058", "E06000029": "E06000058", "E07000048": "E06000058",
    # Dorset (Apr 2019)
    "E07000049": "E06000059", "E07000050": "E06000059", "E07000051": "E06000059",
    "E07000052": "E06000059", "E07000053": "E06000059",
    # East Suffolk / West Suffolk (Apr 2019)
    "E07000205": "E07000244", "E07000206": "E07000244",
    "E07000201": "E07000245", "E07000204": "E07000245",
    # Somerset West and Taunton (Apr 2019) then Somerset UA (Apr 2023)
    "E07000190": "E06000066", "E07000191": "E06000066", "E07000246": "E06000066",
    # Buckinghamshire (Apr 2020)
    "E07000004": "E06000060", "E07000005": "E06000060",
    "E07000006": "E06000060", "E07000007": "E06000060",
    # North / West Northamptonshire (Apr 2021)
    "E07000150": "E06000061", "E07000152": "E06000061",
    "E07000153": "E06000061", "E07000156": "E06000061",
    "E07000151": "E06000062", "E07000154": "E06000062", "E07000155": "E06000062",
    # Cumberland / Westmorland and Furness (Apr 2023)
    "E07000026": "E06000063", "E07000028": "E06000063", "E07000029": "E06000063",
    "E07000027": "E06000064", "E07000030": "E06000064", "E07000031": "E06000064",
    # North Yorkshire UA (Apr 2023)
    "E07000163": "E06000065", "E07000164": "E06000065", "E07000165": "E06000065",
    "E07000166": "E06000065", "E07000167": "E06000065", "E07000168": "E06000065",
    "E07000169": "E06000065",
    # Somerset UA (Apr 2023)
    "E07000187": "E06000066", "E07000188": "E06000066", "E07000189": "E06000066",
    # 2023 code relabels after minor boundary amendments (same LA):
    # Barnsley and Sheffield — harmonise to the codes used by Census TS041
    "E08000038": "E08000016", "E08000039": "E08000019",
    # Pre-2013/14 GSS code relabels (same LA, 1:1) still used by the
    # fuel-poverty 2019/2020 editions (data years 2017/2018) — audit R1:
    "E06000048": "E06000057",  # Northumberland
    "E08000020": "E08000037",  # Gateshead
    "E07000097": "E07000242",  # East Hertfordshire
    "E07000100": "E07000240",  # St Albans
    "E07000101": "E07000243",  # Stevenage
    "E07000104": "E07000241",  # Welwyn Hatfield
}


def to2023(code: str) -> str:
    return SUCCESSOR.get(code, code)


def find_header_row(df: pd.DataFrame, needle: str = "Area Code") -> int:
    for i in range(min(len(df), 15)):
        vals = [str(v) for v in df.iloc[i] if pd.notna(v)]
        if any(needle.lower() in v.lower() or "local authority code" in v.lower()
               for v in vals):
            return i
    raise ValueError(f"header row not found ({needle})")


def num(s: pd.Series) -> pd.Series:
    return pd.to_numeric(
        s.astype(str).str.replace(",", "").str.replace("[x]", "", regex=False),
        errors="coerce")


# --------------------------------------------------------------------------
# 1. ECO cumulative measures by LA, per HEE detailed-report edition
# --------------------------------------------------------------------------
HEE_EDITIONS = [
    # (year-end of cumulative window, file, sheet)
    (2018, "hee_detailed_tables_2018ed_apr2019.xlsx", "T3.4"),
    (2019, "hee_detailed_tables_2019ed_mar2020.xlsx", "T3.4"),
    (2020, "hee_detailed_tables_2020ed_mar2021.xlsx", "T3.4"),
    (2021, "hee_detailed_tables_2021ed_mar2022.xlsx", "T3.4"),
    (2022, "hee_detailed_tables_2022ed_mar2023.xlsx", "T3.4"),
    (2023, "hee_detailed_tables_2023ed_mar2024.xlsx", "T3.4"),
    (2024, "hee_detailed_tables_2024ed_mar2025.xlsx", "T1.4"),
    (2025, "hee_detailed_tables_2025ed_mar2026.xlsx", "T1.4"),
]


def eco_col(cols) -> str:
    cand = [c for c in cols
            if isinstance(c, str)
            and "measures installed" in c.lower()
            and "eco" in c.lower().replace("energy company obligation", "eco")
            and "%" not in c and "percentage" not in c.lower()
            and "per 1,000" not in c.lower()]
    # prefer 'Total ECO measures installed' if present
    for c in cand:
        if c.lower().startswith("total eco"):
            return c
    if cand:
        return cand[0]
    raise ValueError(f"no ECO column among {list(cols)}")


def parse_hee_edition(path: str, sheet: str) -> pd.DataFrame:
    raw = pd.read_excel(path, sheet_name=sheet, header=None)
    h = find_header_row(raw)
    df = raw.iloc[h + 1:].copy()
    df.columns = [str(c) if pd.notna(c) else f"c{i}"
                  for i, c in enumerate(raw.iloc[h])]
    code_col = df.columns[0]
    col = eco_col(df.columns)
    out = df[[code_col, col]].copy()
    out.columns = ["la_code", "cum_eco"]
    out["la_code"] = out["la_code"].astype(str).str.strip()
    out = out[out["la_code"].str.startswith(ENG_LAD_PREFIX)]
    out["cum_eco"] = num(out["cum_eco"])
    out = out.dropna(subset=["cum_eco"])
    out["la_code"] = out["la_code"].map(to2023)
    return out.groupby("la_code", as_index=False)["cum_eco"].sum()


cum_frames = []
for yr, fname, sheet in HEE_EDITIONS:
    d = parse_hee_edition(os.path.join(RAW, fname), sheet)
    d["year_end"] = yr
    cum_frames.append(d)
    print(f"HEE {yr}: {len(d)} LAs, GB-Eng cum ECO = {d.cum_eco.sum():,.0f}")
cum = pd.concat(cum_frames, ignore_index=True)
cum.to_csv(os.path.join(OUT, "eco_cumulative_la.csv"), index=False)

wide = cum.pivot(index="la_code", columns="year_end", values="cum_eco")
flows = wide.diff(axis=1).iloc[:, 1:]  # 2019..2025 flows
neg = int((flows < 0).sum().sum())
print(f"negative annual flows from revisions: {neg} cells "
      f"({neg / flows.size:.2%}) — floored at 0")
raw_totals = flows.sum().round(0).astype(int).to_dict()
flows = flows.clip(lower=0)
floored_totals = flows.sum().round(0).astype(int).to_dict()
print(f"England annual flow totals, raw edition differences: {raw_totals}")
print(f"England annual flow totals, after flooring:          {floored_totals}")
flows_long = (flows.reset_index()
              .melt(id_vars="la_code", var_name="year", value_name="eco_flow")
              .dropna())
flows_long["year"] = flows_long["year"].astype(int)
flows_long.to_csv(os.path.join(OUT, "eco_flows_la_year.csv"), index=False)

# --------------------------------------------------------------------------
# 2. Fuel poverty by LA, per edition (data year)
# --------------------------------------------------------------------------
FP_EDITIONS = [
    (2017, "fuel_poverty_subregional_2019ed_2017data.xlsx", "LIHC"),
    (2018, "fuel_poverty_subregional_2020ed_2018data.xlsx", "LIHC"),
    (2019, "fuel_poverty_subregional_2021ed_2019data.xlsx", "LILEE"),
    (2020, "fuel_poverty_subregional_2022ed_2020data.xlsx", "LILEE"),
    (2021, "fuel_poverty_subregional_2023ed_2021data.xlsx", "LILEE"),
    (2022, "fuel_poverty_subregional_2024ed_2022data.xlsx", "LILEE"),
    (2023, "fuel_poverty_subregional_2025ed_2023data.xlsx", "LILEE"),
    (2024, "fuel_poverty_subregional_2026ed_2024data.xlsx", "LILEE"),
]


def parse_fp(path: str) -> pd.DataFrame:
    raw = pd.read_excel(path, sheet_name="Table 2", header=None)
    h = find_header_row(raw, needle="Code")
    hdr = [str(c) if pd.notna(c) else f"c{i}" for i, c in enumerate(raw.iloc[h])]
    df = raw.iloc[h + 1:].copy()
    df.columns = hdr
    code_col = hdr[0]
    hh_col = [c for c in hdr if "number of households" in c.lower()
              and "fuel" not in c.lower()][0]
    fph_col = [c for c in hdr if "fuel poor households" in c.lower()
               or "households in fuel poverty" in c.lower()][0]
    out = df[[code_col, hh_col, fph_col]].copy()
    out.columns = ["la_code", "households", "fp_households"]
    out["la_code"] = out["la_code"].astype(str).str.strip()
    out = out[out["la_code"].str.startswith(ENG_LAD_PREFIX)]
    out["households"] = num(out["households"])
    out["fp_households"] = num(out["fp_households"])
    out = out.dropna(subset=["households", "fp_households"])
    out["la_code"] = out["la_code"].map(to2023)
    out = out.groupby("la_code", as_index=False)[["households", "fp_households"]].sum()
    out["fp_rate"] = 100 * out["fp_households"] / out["households"]
    return out


fp_frames = []
for yr, fname, metric in FP_EDITIONS:
    d = parse_fp(os.path.join(RAW, fname))
    d["data_year"] = yr
    d["metric"] = metric
    fp_frames.append(d)
    print(f"FP {yr} ({metric}): {len(d)} LAs, England fp rate = "
          f"{100 * d.fp_households.sum() / d.households.sum():.2f}%")
fp = pd.concat(fp_frames, ignore_index=True)
fp.to_csv(os.path.join(OUT, "fuel_poverty_la_year.csv"), index=False)

# --------------------------------------------------------------------------
# 3. MoJ possessions by LA x year
# --------------------------------------------------------------------------
with zipfile.ZipFile(os.path.join(RAW, "moj_possession_csvs_2026q1.zip")) as z:
    with z.open("CSVs/LA CSV.csv") as fh:
        moj = pd.read_csv(fh)
moj["la_code"] = moj["la_code"].astype(str).str.strip()
moj = moj[moj["la_code"].str.startswith(ENG_LAD_PREFIX)]
moj["la_code"] = moj["la_code"].map(to2023)
moj = moj[moj["possession_action"] == "Claims"]
moj["kind"] = np.where(moj["possession_type"] == "Mortgage", "mortgage",
                       np.where(moj["possession_type"].isin(
                           ["Accelerated_Landlord", "Private_Landlord",
                            "Social_Landlord"]), "landlord", "other"))
moj = moj[moj["kind"] != "other"]
poss = (moj.groupby(["la_code", "year", "kind"])["value"].sum()
        .unstack("kind").reset_index()
        .rename(columns={"mortgage": "mortgage_claims",
                         "landlord": "landlord_claims"}))
poss = poss[(poss["year"] >= 2017) & (poss["year"] <= 2025)]

# Landlord claims decomposed by claimant type (referee R1 MAJOR 2a): the
# pooled series mixes arrears-driven social/private claims with accelerated
# (predominantly s.21 no-fault) proceedings, which are not arrears-driven.
bytype = (moj[moj["kind"] == "landlord"]
          .groupby(["la_code", "year", "possession_type"])["value"].sum()
          .unstack("possession_type").reset_index()
          .rename(columns={"Accelerated_Landlord": "accel_claims",
                           "Private_Landlord": "private_claims",
                           "Social_Landlord": "social_claims"}))
poss = poss.merge(bytype, on=["la_code", "year"], how="left")
poss["arrears_landlord_claims"] = (poss[["private_claims", "social_claims"]]
                                   .sum(axis=1, min_count=1))
poss.to_csv(os.path.join(OUT, "possessions_la_year.csv"), index=False)
print(f"Possessions: {poss.la_code.nunique()} LAs, years "
      f"{poss.year.min()}-{poss.year.max()}")

# LA -> region lookup (1:1; source: MoJ LA CSV region field)
region = (moj[["la_code", "region"]].drop_duplicates()
          .groupby("la_code", as_index=False)["region"].first())

# --------------------------------------------------------------------------
# 4. Static: IMD 2019, Census 2021 households, GHG vouchers
# --------------------------------------------------------------------------
imd = pd.read_excel(os.path.join(RAW, "imd2019_file10_la_summaries.xlsx"),
                    sheet_name="IMD")
imd.columns = [c.strip() for c in imd.columns]
imd = imd.rename(columns={
    "Local Authority District code (2019)": "la_code",
    "IMD - Average score": "imd_avg_score"})
imd = imd[["la_code", "imd_avg_score"]].copy()
imd["la_code"] = imd["la_code"].map(to2023)
# merged LAs: household-weighted mean would need 2019 hh; use simple mean
imd = imd.groupby("la_code", as_index=False)["imd_avg_score"].mean()

hh = pd.read_csv(os.path.join(RAW, "ons_census2021_ts041_households_la.csv"))
hh = hh[hh["GEOGRAPHY_CODE"].astype(str).str.startswith(ENG_LAD_PREFIX)]
hh = hh.rename(columns={"GEOGRAPHY_CODE": "la_code",
                        "GEOGRAPHY_NAME": "la_name",
                        "OBS_VALUE": "hh_census2021"})
hh = hh[["la_code", "la_name", "hh_census2021"]]

ghg_raw = pd.read_excel(os.path.join(RAW, "ghg_vouchers_release_oct2022.xlsx"),
                        sheet_name="T2.3", header=None)
gh = find_header_row(ghg_raw, needle="Code")
ghg = ghg_raw.iloc[gh + 1:].copy()
ghg.columns = [str(c) if pd.notna(c) else f"c{i}"
               for i, c in enumerate(ghg_raw.iloc[gh])]
gcode = ghg.columns[0]
gtot = [c for c in ghg.columns if "total" in str(c).lower()]
gcol = gtot[0] if gtot else ghg.columns[-1]
ghg = ghg[[gcode, gcol]].copy()
ghg.columns = ["la_code", "ghg_measures"]
ghg["la_code"] = ghg["la_code"].astype(str).str.strip()
ghg = ghg[ghg["la_code"].str.startswith(ENG_LAD_PREFIX)]
ghg["ghg_measures"] = num(ghg["ghg_measures"])
ghg = ghg.dropna(subset=["ghg_measures"])
ghg["la_code"] = ghg["la_code"].map(to2023)
ghg = ghg.groupby("la_code", as_index=False)["ghg_measures"].sum()

static = (hh.merge(imd, on="la_code", how="left")
          .merge(ghg, on="la_code", how="left")
          .merge(region, on="la_code", how="left"))
static.to_csv(os.path.join(OUT, "la_static.csv"), index=False)
print(f"Static: {len(static)} England LAs (2023); "
      f"IMD missing {static.imd_avg_score.isna().sum()}, "
      f"GHG missing {static.ghg_measures.isna().sum()}, "
      f"region missing {static.region.isna().sum()}")

# --------------------------------------------------------------------------
# 5. Merge analysis panel: LA(2023) x year (2017-2025)
# --------------------------------------------------------------------------
years = range(2017, 2026)
base = pd.MultiIndex.from_product(
    [static.la_code, years], names=["la_code", "year"]).to_frame(index=False)
panel = (base
         .merge(static, on="la_code", how="left")
         .merge(flows_long, on=["la_code", "year"], how="left")
         .merge(cum.rename(columns={"year_end": "year", "cum_eco": "cum_eco_dec"}),
                on=["la_code", "year"], how="left")
         .merge(fp.rename(columns={"data_year": "year"}),
                on=["la_code", "year"], how="left")
         .merge(poss, on=["la_code", "year"], how="left"))
panel["eco_flow_per1000"] = 1000 * panel["eco_flow"] / panel["hh_census2021"]
panel["cum_eco_per1000"] = 1000 * panel["cum_eco_dec"] / panel["hh_census2021"]
panel["mortgage_claims_per1000"] = (1000 * panel["mortgage_claims"]
                                    / panel["hh_census2021"])
panel["landlord_claims_per1000"] = (1000 * panel["landlord_claims"]
                                    / panel["hh_census2021"])
panel["arrears_landlord_per1000"] = (1000 * panel["arrears_landlord_claims"]
                                     / panel["hh_census2021"])
panel["accel_claims_per1000"] = (1000 * panel["accel_claims"]
                                 / panel["hh_census2021"])
# lagged cumulative intensity (Dec of year t-1)
panel = panel.sort_values(["la_code", "year"])
panel["cum_eco_per1000_lag"] = panel.groupby("la_code")["cum_eco_per1000"].shift(1)
# baseline attributes, held fixed, for attribute x year interactions
# (referee R3 MAJOR 2b): the small-area model's LA estimates are predicted
# from static attributes, so attribute x year absorbs national
# re-estimation loading on LA attribute profiles.
fp19 = (panel[panel.year == 2019][["la_code", "fp_rate"]]
        .rename(columns={"fp_rate": "fp_rate_2019"}))
panel = panel.merge(fp19, on="la_code", how="left")
panel.to_csv(os.path.join(OUT, "analysis_panel.csv"), index=False)
print(f"Panel: {panel.shape[0]} rows ({panel.la_code.nunique()} LAs x "
      f"{len(list(years))} years)")
