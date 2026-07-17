#!/usr/bin/env python3
"""
UK-4 -- Stage 2: clean and build the LA x quarter (and LA x month) panel.

Rev 3 (post-red-team): UK Finance lending is DROPPED entirely (user
decision -- unconfirmable reuse terms, discontinued 2021Q4, ~73% coverage).
Composition is rebuilt from the PROPERTY-LEVEL EPC register (one row per
UPRN, latest certificate), which retires the certificates-vs-dwellings
denominator problem; Census 2021 TS054 supplies the PRS margin on which the
2026 mandate binds.

Inputs  (data/raw/, see MANIFEST.md)      Outputs (data/processed/)
  D1_domestic_EPCs_by_band_LA.ods    ->     epc_la_quarter.parquet
  02-datasets/.../epc/certificates-*  ->    epc_property_reduced.parquet
                                            epc_property_2025q4.csv
  pp-YYYY.csv (2015-2026)            ->     ppd_la_month.parquet
  IoD2019_File7_*.csv                ->     imd_lad_current.csv
  moj_csvs/CSVs/LA CSV.csv           ->     possessions_la_quarter.parquet
  TS054_2021_tenure_LA.csv           ->     tenure_lad.csv
  ONSPD_FEB_2026.zip                 ->     rural_lad.csv
                                            panel_la_quarter.parquet
                                            panel_la_month.parquet
"""
import io
import sys
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROC = ROOT / "data" / "processed"
PROC.mkdir(parents=True, exist_ok=True)

BANDS = ["A", "B", "C", "D", "E", "F", "G"]

# --------------------------------------------------------------------------
# Historic LAD code -> current (2025) LAD code.  The EPC live table, PPD and
# MoJ data report abolished districts up to abolition and successors after;
# everything is harmonised to current codes before cumulating/merging.
# --------------------------------------------------------------------------
HARMONISE = {
    # Buckinghamshire (Apr 2020)
    "E07000004": "E06000060", "E07000005": "E06000060",
    "E07000006": "E06000060", "E07000007": "E06000060",
    # North Northamptonshire (Apr 2021)
    "E07000150": "E06000061", "E07000152": "E06000061",
    "E07000153": "E06000061", "E07000156": "E06000061",
    # West Northamptonshire (Apr 2021)
    "E07000151": "E06000062", "E07000154": "E06000062", "E07000155": "E06000062",
    # Cumberland (Apr 2023)
    "E07000026": "E06000063", "E07000028": "E06000063", "E07000029": "E06000063",
    # Westmorland and Furness (Apr 2023)
    "E07000027": "E06000064", "E07000030": "E06000064", "E07000031": "E06000064",
    # North Yorkshire (Apr 2023)
    "E07000163": "E06000065", "E07000164": "E06000065", "E07000165": "E06000065",
    "E07000166": "E06000065", "E07000167": "E06000065", "E07000168": "E06000065",
    "E07000169": "E06000065",
    # Somerset (Apr 2023)
    "E07000187": "E06000066", "E07000188": "E06000066",
    "E07000189": "E06000066", "E07000246": "E06000066",
    # 2019 predecessors (present in PPD/MoJ historic rows)
    "E06000028": "E06000058", "E06000029": "E06000058", "E07000048": "E06000058",
    "E07000049": "E06000059", "E07000050": "E06000059", "E07000051": "E06000059",
    "E07000052": "E06000059", "E07000053": "E06000059",
    "E07000205": "E07000244", "E07000206": "E07000244",
    "E07000201": "E07000245", "E07000204": "E07000245",
    "E07000190": "E06000066", "E07000191": "E06000066",
    # Barnsley / Sheffield code change (2025)
    "E08000016": "E08000038", "E08000019": "E08000039",
}


# --------------------------------------------------------------------------
# 1. EPC lodgements by LA x quarter x band  ->  cumulative certified stock
# --------------------------------------------------------------------------
def build_epc():
    print("== EPC live table D1 (by LA) ==")
    df = pd.read_excel(RAW / "D1_domestic_EPCs_by_band_LA.ods", engine="odf",
                       sheet_name="D1_by_LA", skiprows=4)
    df.columns = ["la_code", "la_name", "quarter_raw", "lodgements",
                  "floor_area", *BANDS, "not_recorded"]
    df = df[df["la_code"].astype(str).str.match(r"^[EW]0")].copy()
    yq = df["quarter_raw"].astype(str).str.extract(r"(\d{4})/(\d)")
    df["quarter"] = pd.PeriodIndex(yq[0] + "Q" + yq[1], freq="Q")
    for b in BANDS:
        df[b] = pd.to_numeric(df[b], errors="coerce").fillna(0)
    df["lodgements"] = pd.to_numeric(df["lodgements"], errors="coerce").fillna(0)

    # name (incl. historic district names) -> current LAD code, for PPD join
    name_map = (df[["la_code", "la_name"]].drop_duplicates()
                .assign(la_code=lambda d: d["la_code"].replace(HARMONISE),
                        key=lambda d: norm_name(d["la_name"])))
    name_map = name_map[["key", "la_code"]].drop_duplicates()

    # harmonise to current LADs and re-aggregate (code-switch quarters are
    # split across old/new codes in D1, so summing is correct)
    df["la_code"] = df["la_code"].replace(HARMONISE)
    cur_names = df.sort_values("quarter").groupby("la_code")["la_name"].last()
    df = (df.groupby(["la_code", "quarter"], as_index=False)
          [["lodgements", *BANDS]].sum())
    df["la_name"] = df["la_code"].map(cur_names)
    df = df.sort_values(["la_code", "quarter"])
    # cumulative certified stock (lodgement counts; a dwelling re-certified
    # after improvement appears in both bands -- caveat documented in RESULTS)
    for b in BANDS:
        df[f"cum_{b}"] = df.groupby("la_code")[b].cumsum()
    cum_cols = [f"cum_{b}" for b in BANDS]
    df["cum_total"] = df[cum_cols].sum(axis=1)
    df["share_FG"] = (df["cum_F"] + df["cum_G"]) / df["cum_total"]
    df["share_EFG"] = (df["cum_E"] + df["cum_F"] + df["cum_G"]) / df["cum_total"]
    df["share_D_below"] = (df["cum_D"] + df["cum_E"] + df["cum_F"] + df["cum_G"]) / df["cum_total"]
    out = df[["la_code", "la_name", "quarter", "lodgements", *BANDS,
              *cum_cols, "cum_total", "share_FG", "share_EFG", "share_D_below"]]
    out.to_parquet(PROC / "epc_la_quarter.parquet")
    print(f"   {len(out):,} LA-quarter rows, {out.la_code.nunique()} LAs, "
          f"{out.quarter.min()}..{out.quarter.max()}")
    return out, name_map


# --------------------------------------------------------------------------
# 2. Price Paid Data  ->  LA x month transaction counts and median prices
# --------------------------------------------------------------------------
PPD_COLS = {1: "price", 2: "date", 12: "district", 14: "ppd_cat"}

# PPD district-name variants -> normalised EPC live-table LA names
DISTRICT_FIX = {
    "CITY OF BRISTOL": "BRISTOL CITY OF",
    "CITY OF DERBY": "DERBY",
    "CITY OF KINGSTON UPON HULL": "KINGSTON UPON HULL CITY OF",
    "CITY OF NOTTINGHAM": "NOTTINGHAM",
    "CITY OF PETERBOROUGH": "PETERBOROUGH",
    "CITY OF PLYMOUTH": "PLYMOUTH",
    "CITY OF WESTMINSTER": "WESTMINSTER",
    "COUNTY OF HEREFORDSHIRE": "HEREFORDSHIRE COUNTY OF",
    "HEREFORDSHIRE": "HEREFORDSHIRE COUNTY OF",
    "RHONDDA CYNON TAFF": "RHONDDA CYNON TAF",
    "THE VALE OF GLAMORGAN": "VALE OF GLAMORGAN",
    "WREKIN": "TELFORD AND WREKIN",
    "SHEPWAY": "FOLKESTONE AND HYTHE",
}

# districts abolished pre-2019 that never appear in the EPC live table:
# map straight to the current LAD code
NAME_TO_CODE = {
    "BOURNEMOUTH": "E06000058", "POOLE": "E06000058",
    "CHRISTCHURCH": "E06000058",
    "EAST DORSET": "E06000059", "NORTH DORSET": "E06000059",
    "WEST DORSET": "E06000059", "PURBECK": "E06000059",
    "WEYMOUTH AND PORTLAND": "E06000059",
    "SUFFOLK COASTAL": "E07000244", "WAVENEY": "E07000244",
    "FOREST HEATH": "E07000245", "ST EDMUNDSBURY": "E07000245",
    "TAUNTON DEANE": "E06000066", "WEST SOMERSET": "E06000066",
}


def norm_name(s: pd.Series) -> pd.Series:
    s = (s.astype(str).str.upper()
         .str.replace(r"[.,'()]", "", regex=True)
         .str.replace(r"\s+", " ", regex=True).str.strip())
    return s


def build_ppd(name_map):
    print("== Price Paid Data ==")
    la_lookup = name_map
    frames = []
    for y in range(2015, 2027):
        f = RAW / f"pp-{y}.csv"
        d = pd.read_csv(f, header=None, usecols=list(PPD_COLS),
                        names=[PPD_COLS[i] for i in sorted(PPD_COLS)],
                        dtype={"price": "int64", "date": "str",
                               "district": "str", "ppd_cat": "str"})
        d = d[d["ppd_cat"] == "A"]          # standard price-paid entries only
        d["month"] = pd.PeriodIndex(pd.to_datetime(
            d["date"].str[:10], format="%Y-%m-%d"), freq="M")
        frames.append(d[["price", "district", "month"]])
        print(f"   pp-{y}: {len(d):,} category-A rows")
    ppd = pd.concat(frames, ignore_index=True)
    del frames
    ppd["key"] = norm_name(ppd["district"]).replace(DISTRICT_FIX)
    ppd = ppd.merge(la_lookup[["key", "la_code"]], on="key", how="left")
    ppd["la_code"] = ppd["la_code"].fillna(ppd["key"].map(NAME_TO_CODE))
    unmatched = ppd[ppd["la_code"].isna()]
    if len(unmatched):
        top = unmatched["key"].value_counts().head(20)
        print("   UNMATCHED district names (top 20):\n", top.to_string())
    match_rate = ppd["la_code"].notna().mean()
    print(f"   district->LA match rate: {match_rate:.4%} of {len(ppd):,} rows")
    agg = (ppd.dropna(subset=["la_code"])
           .groupby(["la_code", "month"])
           .agg(n_trans=("price", "size"), median_price=("price", "median"))
           .reset_index())
    agg.to_parquet(PROC / "ppd_la_month.parquet")
    print(f"   {len(agg):,} LA-month rows, {agg.la_code.nunique()} LAs, "
          f"{agg.month.min()}..{agg.month.max()}")
    return agg


# --------------------------------------------------------------------------
# 3. IMD 2019 (England)  ->  population-weighted score per CURRENT LAD
# --------------------------------------------------------------------------
def build_imd():
    print("== IMD 2019 -> current LAD ==")
    cols = ["LSOA code (2011)", "Local Authority District code (2019)",
            "Index of Multiple Deprivation (IMD) Score",
            "Total population: mid 2015 (excluding prisoners)"]
    imd = pd.read_csv(RAW / "IoD2019_File7_all_scores_ranks_deciles_LSOA.csv",
                      usecols=cols)
    imd.columns = ["lsoa", "lad19", "imd_score", "pop"]
    imd["la_code"] = imd["lad19"].replace(HARMONISE)
    g = (imd.assign(w=imd["imd_score"] * imd["pop"])
         .groupby("la_code")
         .agg(imd_score=("w", "sum"), pop=("pop", "sum"),
              n_lsoa=("lsoa", "size")))
    g["imd_score"] = g["imd_score"] / g["pop"]
    g = g.reset_index()
    g["imd_decile_la"] = pd.qcut(g["imd_score"], 10, labels=range(1, 11)).astype(int)
    # decile 10 = most deprived tenth of English LADs (highest average score)
    g.to_csv(PROC / "imd_lad_current.csv", index=False)
    print(f"   {len(g)} current English LADs (from {imd.lad19.nunique()} 2019 LADs)")
    return g


# --------------------------------------------------------------------------
# 4. MoJ possessions  ->  LA x quarter (mortgage & landlord claims/repos)
# --------------------------------------------------------------------------
def build_possessions():
    print("== MoJ possessions ==")
    d = pd.read_csv(RAW / "moj_csvs" / "CSVs" / "LA CSV.csv")
    d = d[d["la_code"].astype(str).str.match(r"^[EW]0")].copy()
    d["la_code"] = d["la_code"].replace(HARMONISE)
    d["quarter"] = pd.PeriodIndex(d["year"].astype(str) + d["quarter"], freq="Q")
    piv = (d.pivot_table(index=["la_code", "quarter"],
                         columns=["possession_type", "possession_action"],
                         values="value", aggfunc="sum")
           .fillna(0))
    piv.columns = [f"{t.lower()}_{a.lower()}" for t, a in piv.columns]
    keep = [c for c in piv.columns if c.startswith(("mortgage_",))]
    landlord = [c for c in piv.columns if "landlord" in c and c.endswith("_claims")]
    piv["landlord_claims_all"] = piv[landlord].sum(axis=1)
    out = piv[keep + ["landlord_claims_all"]].reset_index()
    out.to_parquet(PROC / "possessions_la_quarter.parquet")
    print(f"   {len(out):,} LA-quarter rows, {out.la_code.nunique()} LAs, "
          f"{out.quarter.min()}..{out.quarter.max()}")
    return out


# --------------------------------------------------------------------------
# NOTE (Rev 3): the property-level EPC register (68 GB, 23.5M certs) is
# aggregated by code/00_epc_aggregate.py to
# data/processed/epc_la_year_band_tenure.csv (LA x year x band x tenure).
# 03_analysis.py reads that small aggregate directly. 02_clean.py no
# longer streams the register (that path stalled repeatedly and is
# unnecessary once the aggregate exists).
# --------------------------------------------------------------------------
# 5c. Census 2021 TS054 tenure -> private-rented share per LA
# --------------------------------------------------------------------------
def build_tenure():
    print("== Census 2021 TS054 tenure ==")
    d = pd.read_csv(RAW / "TS054_2021_tenure_LA.csv")
    d.columns = ["la_code", "la_name", "ten_code", "ten_label", "n"]
    d["la_code"] = d["la_code"].replace(HARMONISE)
    tot = d[d["ten_code"] != -8].groupby("la_code")["n"].sum().rename("hh")
    prs = (d[d["ten_label"].str.startswith("Private rented")]
           .groupby("la_code")["n"].sum().rename("prs_hh"))
    outr = (d[d["ten_label"] == "Owned: Owns outright"]
            .groupby("la_code")["n"].sum().rename("outright_hh"))
    mort = (d[d["ten_label"] == "Owned: Owns with a mortgage or loan"]
            .groupby("la_code")["n"].sum().rename("mortgaged_hh"))
    g = pd.concat([tot, prs, outr, mort], axis=1).reset_index()
    g["prs_share"] = g["prs_hh"] / g["hh"]
    g["outright_share"] = g["outright_hh"] / g["hh"]
    g["mortgaged_share"] = g["mortgaged_hh"] / g["hh"]
    g.to_csv(PROC / "tenure_lad.csv", index=False)
    print(f"   {len(g)} LAs; mean PRS share {g.prs_share.mean():.4f} "
          f"(p10 {g.prs_share.quantile(.1):.3f}, "
          f"p90 {g.prs_share.quantile(.9):.3f})")
    return g


# --------------------------------------------------------------------------
# 5b. LAD rurality from ONSPD RUC11 postcode indicators (England & Wales)
#     rural = 2011 Rural-Urban Classification codes D1/D2 (rural town and
#     fringe), E1/E2 (village), F1/F2 (hamlets & isolated dwellings)
# --------------------------------------------------------------------------
RURAL_RUC11 = {"D1", "D2", "E1", "E2", "F1", "F2"}


def build_rural():
    print("== LAD rural postcode share (ONSPD RUC11) ==")
    z = zipfile.ZipFile(RAW / "ONSPD_FEB_2026.zip")
    parts = []
    with z.open("Data/ONSPD_FEB_2026_UK.csv") as f:
        for chunk in pd.read_csv(io.TextIOWrapper(f, encoding="latin-1"),
                                 usecols=["lad25cd", "ruc11ind"],
                                 dtype=str, chunksize=500_000):
            c = chunk[chunk["lad25cd"].str.match(r"^[EW]0", na=False)].copy()
            c["rural"] = c["ruc11ind"].isin(RURAL_RUC11)
            parts.append(c.groupby("lad25cd")["rural"].agg(["sum", "size"]))
    g = pd.concat(parts).groupby(level=0).sum()
    g["rural_share"] = g["sum"] / g["size"]
    out = (g.reset_index().rename(columns={"lad25cd": "la_code",
                                           "size": "n_postcodes"})
           [["la_code", "rural_share", "n_postcodes"]])
    out.to_csv(PROC / "rural_lad.csv", index=False)
    print(f"   {len(out)} LADs, mean rural postcode share "
          f"{out.rural_share.mean():.3f}")
    return out


# --------------------------------------------------------------------------
# 6. Merge master panels
# --------------------------------------------------------------------------
def build_centroids():
    """Population-weighted LAD centroids from ONSPD (for the Moran's I
    spatial diagnostic in 03_analysis.py)."""
    print("== LAD centroids (ONSPD lat/long) ==")
    z = zipfile.ZipFile(RAW / "ONSPD_FEB_2026.zip")
    sums = {}
    with z.open("Data/ONSPD_FEB_2026_UK.csv") as f:
        for ch in pd.read_csv(io.TextIOWrapper(f, encoding="latin-1"),
                              usecols=["lad25cd", "lat", "long"], dtype=str,
                              chunksize=500_000):
            ch = ch[ch.lad25cd.str.match(r"^[EW]0", na=False) & ch.lat.notna()]
            ch["lat"] = pd.to_numeric(ch.lat, errors="coerce")
            ch["long"] = pd.to_numeric(ch["long"], errors="coerce")
            ch = ch[ch.lat.between(-90, 90) & (ch.lat != 99.999999)]
            g = ch.groupby("lad25cd").agg(lat=("lat", "sum"),
                                          lon=("long", "sum"),
                                          n=("lat", "size"))
            for k, row in g.iterrows():
                if k in sums:
                    sums[k] = (sums[k][0]+row.lat, sums[k][1]+row.lon,
                               sums[k][2]+row.n)
                else:
                    sums[k] = (row.lat, row.lon, row.n)
    c = pd.DataFrame([(k, v[0]/v[2], v[1]/v[2]) for k, v in sums.items()],
                     columns=["la_code", "lat", "lon"])
    c.to_csv(PROC / "lad_centroids.csv", index=False)
    print(f"   {len(c)} LAD centroids")
    return c


# --------------------------------------------------------------------------
# 6. Merge quarterly panel (descriptive / appendix uses only; the Rev 3
#    identification runs off ppd_la_month + the EPC aggregate in 03).
#    UK Finance lending is DROPPED entirely (user decision, Rev 3).
# --------------------------------------------------------------------------
def build_panels(epc, ppd, imd, poss):
    print("== Master quarterly panel (descriptive/appendix) ==")
    ppd_q = ppd.copy()
    ppd_q["quarter"] = ppd_q["month"].dt.asfreq("Q")
    ppd_q = (ppd_q.groupby(["la_code", "quarter"])
             .agg(n_trans=("n_trans", "sum"),
                  median_price=("median_price", "median"))
             .reset_index())
    panel = (epc.merge(ppd_q, on=["la_code", "quarter"], how="left")
             .merge(poss, on=["la_code", "quarter"], how="left")
             .merge(imd[["la_code", "imd_score", "imd_decile_la"]],
                    on="la_code", how="left"))
    panel.to_parquet(PROC / "panel_la_quarter.parquet")
    print(f"   panel_la_quarter: {len(panel):,} rows, "
          f"{panel.la_code.nunique()} LAs")


def main():
    epc, name_map = build_epc()
    ppd = build_ppd(name_map)          # -> ppd_la_month.parquet (2026 design)
    imd = build_imd()
    poss = build_possessions()
    build_rural()                       # -> rural_lad.csv
    build_tenure()                      # -> tenure_lad.csv (Census PRS share)
    build_centroids()                   # -> lad_centroids.csv (Moran's I)
    build_panels(epc, ppd, imd, poss)
    print("DONE")


if __name__ == "__main__":
    main()
