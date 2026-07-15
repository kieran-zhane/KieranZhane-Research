#!/usr/bin/env python3
"""
UK-12 02_clean.py — build the area-level panels.

Outputs (data/processed/):
  lsoa_panel.parquet : LSOA(2021) x year (2019, 2022-2024) metered gas+electricity,
                       IMD 2019 (population-weighted onto 2021 LSOAs), fuel poverty
                       (2024 LILEE), harmonised local authority mapping
  la_panel.csv       : local-authority (post-2023 geography) panel with metered
                       consumption, EPC-modelled energy use (MHCLG live tables D1/D3),
                       performance-gap measures, IMD aggregates, fuel poverty and
                       MoJ possession rates
  cleaning_log.txt   : row counts / coverage decisions (provenance for RESULTS.md)

Run:  .venv/bin/python code/02_clean.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROC = ROOT / "data" / "processed"
PROC.mkdir(parents=True, exist_ok=True)

YEARS = [2019, 2022, 2023, 2024]
EPC_WINDOW_RECENT = ("2020/1", "2024/4")   # lodgements aggregated 2020Q1-2024Q4
EPC_WINDOW_PRE = ("2015/1", "2019/4")      # pre-crisis window

# English & Welsh local-government reorganisations 2019-2023: map abolished
# districts to successor unitary authorities so every data source sits on the
# post-April-2023 geography (296 England + 22 Wales = 318 LAs).
SUCCESSOR = {
    # 2019 Dorset / BCP
    "E06000028": "E06000058", "E06000029": "E06000058", "E07000048": "E06000058",
    "E07000049": "E06000059", "E07000050": "E06000059", "E07000051": "E06000059",
    "E07000052": "E06000059", "E07000053": "E06000059",
    # 2019 Suffolk
    "E07000205": "E07000244", "E07000206": "E07000244",
    "E07000201": "E07000245", "E07000204": "E07000245",
    # 2019 Somerset West & Taunton (chains to 2023 Somerset)
    "E07000190": "E07000246", "E07000191": "E07000246",
    # 2020 Buckinghamshire
    "E07000004": "E06000060", "E07000005": "E06000060",
    "E07000006": "E06000060", "E07000007": "E06000060",
    # 2021 Northamptonshire
    "E07000150": "E06000061", "E07000152": "E06000061",
    "E07000153": "E06000061", "E07000156": "E06000061",
    "E07000151": "E06000062", "E07000154": "E06000062", "E07000155": "E06000062",
    # 2023 Cumbria
    "E07000026": "E06000063", "E07000028": "E06000063", "E07000029": "E06000063",
    "E07000027": "E06000064", "E07000030": "E06000064", "E07000031": "E06000064",
    # 2023 North Yorkshire
    "E07000163": "E06000065", "E07000164": "E06000065", "E07000165": "E06000065",
    "E07000166": "E06000065", "E07000167": "E06000065", "E07000168": "E06000065",
    "E07000169": "E06000065",
    # 2023 Somerset
    "E07000187": "E06000066", "E07000188": "E06000066", "E07000189": "E06000066",
    "E07000246": "E06000066",
}

log_lines = []


def log(msg):
    print(msg)
    log_lines.append(str(msg))


def harmonise_la(code):
    seen = set()
    while code in SUCCESSOR and code not in seen:
        seen.add(code)
        code = SUCCESSOR[code]
    return code


# ---------------------------------------------------------------- metered LSOA
def load_metered():
    frames = {}
    for fuel, fname in [("elec", "elec_domestic_LSOA_stacked_2010-2024.csv"),
                        ("gas", "gas_domestic_LSOA_stacked_2010-2024.csv")]:
        df = pd.read_csv(RAW / fname, encoding="cp1252")
        log(f"{fuel} LSOA raw rows: {len(df):,}; years {df.Year.min()}-{df.Year.max()}; "
            f"unique area codes {df.LSOA_code.nunique():,} "
            f"(incl. Scottish data zones, dropped at geography join)")
        df = df[df.Year.isin(YEARS)].copy()
        for c in ["Meters", "Consumption_kWh", "Mean_consumption_kWh_per_meter",
                  "Median_consumption_kWh_per_meter"]:
            df[c] = pd.to_numeric(df[c], errors="coerce")
        df = df.rename(columns={
            "Meters": f"{fuel}_meters", "Consumption_kWh": f"{fuel}_kwh",
            "Mean_consumption_kWh_per_meter": f"{fuel}_mean_kwh_per_meter",
            "Median_consumption_kWh_per_meter": f"{fuel}_median_kwh_per_meter"})
        keep = ["Year", "LA_code", "LA", "LSOA_code", "LSOA",
                f"{fuel}_meters", f"{fuel}_kwh",
                f"{fuel}_mean_kwh_per_meter", f"{fuel}_median_kwh_per_meter"]
        frames[fuel] = df[keep]
        log(f"{fuel} rows kept ({YEARS}): {len(frames[fuel]):,}")
    m = frames["elec"].merge(
        frames["gas"].drop(columns=["LA_code", "LA", "LSOA"]),
        on=["Year", "LSOA_code"], how="left")
    m["on_gas"] = m["gas_kwh"].notna()
    log(f"merged LSOA-year rows: {len(m):,}; share with gas data: {m.on_gas.mean():.3f}")
    m["total_kwh"] = m["elec_kwh"] + m["gas_kwh"].fillna(0)
    m["metered_kwh_per_hh"] = m["total_kwh"] / m["elec_meters"]
    return m


# ------------------------------------------------------------------ geography
def load_geo_imd():
    """Return a code-keyed table (LSOA 2021 codes, plus 2011-only codes as
    fallback keys) carrying LAD22, harmonised LA, and IMD 2019 aggregated onto
    the 2021 LSOA geography by population weighting."""
    lk = pd.read_csv(RAW / "LSOA11_LSOA21_LAD22_lookup.csv")
    lk = lk[["LSOA11CD", "LSOA21CD", "LAD22CD", "LAD22NM", "CHGIND"]].drop_duplicates()
    log(f"lookup rows: {len(lk):,}; unique LSOA11 {lk.LSOA11CD.nunique():,}; "
        f"unique LSOA21 {lk.LSOA21CD.nunique():,}; unique LAD22 {lk.LAD22CD.nunique()}")

    imd = pd.read_csv(RAW / "IMD2019_File7_all_scores_ranks_deciles.csv")
    cols = {
        "LSOA code (2011)": "LSOA11CD",
        "Index of Multiple Deprivation (IMD) Score": "imd_score",
        "Income Score (rate)": "income_score",
        "Total population: mid 2015 (excluding prisoners)": "population",
    }
    imd = imd[list(cols)].rename(columns=cols)
    log(f"IMD 2019 rows (England LSOA11): {len(imd):,}")

    j = lk.merge(imd, on="LSOA11CD", how="left")

    def agg21(d):
        w = d["population"].fillna(0)
        if d["imd_score"].notna().any() and w.sum() > 0:
            sc = np.average(d.loc[d.imd_score.notna(), "imd_score"],
                            weights=w[d.imd_score.notna()].clip(lower=1))
            inc = np.average(d.loc[d.income_score.notna(), "income_score"],
                             weights=w[d.income_score.notna()].clip(lower=1))
        else:
            sc, inc = np.nan, np.nan
        return pd.Series({
            "LAD22CD": d["LAD22CD"].iloc[0], "LAD22NM": d["LAD22NM"].iloc[0],
            "imd_score": sc, "income_score": inc,
            "population": w.sum() if w.sum() > 0 else np.nan})

    g21 = j.groupby("LSOA21CD").apply(agg21, include_groups=False).reset_index()
    # deciles re-ranked on the 2021-LSOA geography (England only), equal counts
    eng = g21.imd_score.notna()
    g21.loc[eng, "imd_decile"] = pd.qcut(g21.loc[eng, "imd_score"].rank(method="first"),
                                         10, labels=False) + 1
    # IMD score is "higher = more deprived"; decile 1 = most deprived (as published)
    g21.loc[eng, "imd_decile"] = 11 - g21.loc[eng, "imd_decile"]
    log(f"IMD on 2021 LSOAs: {int(eng.sum()):,} English LSOA21s; decile counts "
        f"{g21.loc[eng, 'imd_decile'].value_counts().min():.0f}-"
        f"{g21.loc[eng, 'imd_decile'].value_counts().max():.0f}")

    g21["la_cd"] = g21["LAD22CD"].map(harmonise_la)
    key = g21.rename(columns={"LSOA21CD": "code"})

    # fallback keys: discontinued 2011 codes (for any older-vintage rows)
    old = (j[~j.LSOA11CD.isin(set(g21.LSOA21CD))]
           .drop_duplicates("LSOA11CD")
           .rename(columns={"LSOA11CD": "code"}))
    old["la_cd"] = old["LAD22CD"].map(harmonise_la)
    old["imd_decile"] = np.nan  # assigned below from parent score
    old = old[["code", "LAD22CD", "LAD22NM", "imd_score", "income_score",
               "population", "imd_decile", "la_cd"]]
    # give 2011-code fallbacks a decile by locating their score in the 2021 ranking
    if old.imd_score.notna().any():
        bins = np.quantile(g21.loc[eng, "imd_score"], np.linspace(0, 1, 11))
        d = np.digitize(old.loc[old.imd_score.notna(), "imd_score"], bins[1:-1]) + 1
        old.loc[old.imd_score.notna(), "imd_decile"] = 11 - d
    key = pd.concat([key[old.columns], old], ignore_index=True)
    log(f"geo/IMD key table: {len(key):,} codes ({len(old):,} discontinued-2011 fallbacks)")
    return key


def load_fuel_poverty():
    fp = pd.read_excel(RAW / "fuel-poverty-sub-regional-2026-2024-data-tables.xlsx",
                       sheet_name="Table 4", skiprows=2)
    fp.columns = ["lsoa_cd", "lsoa_nm", "la_cd_fp", "la_nm", "region",
                  "fp_households", "fp_fuel_poor", "fp_rate"]
    fp = fp.dropna(subset=["lsoa_cd"])
    fp = fp[fp.lsoa_cd.astype(str).str.startswith("E01")]
    for c in ["fp_households", "fp_fuel_poor", "fp_rate"]:
        fp[c] = pd.to_numeric(fp[c], errors="coerce")
    log(f"fuel poverty LSOA rows (England, 2024 data, LILEE): {len(fp):,}")
    return fp[["lsoa_cd", "fp_households", "fp_fuel_poor", "fp_rate"]]


# ------------------------------------------------------------------ EPC tables
def read_epc_sheet(fname, sheet):
    df = pd.read_excel(RAW / fname, engine="odf", sheet_name=sheet, skiprows=4)
    df.columns = [str(c).strip() for c in df.columns]
    return df


def quarter_key(q):
    try:
        y, qq = str(q).split("/")
        return int(y) * 4 + int(qq) - 1
    except Exception:
        return np.nan


def load_epc():
    d1 = read_epc_sheet("EPC_D1_domestic_by_EER_band.ods", "D1_by_LA")
    d3 = read_epc_sheet("EPC_D3_domestic_floorarea_energyuse.ods", "D3_by_LA")
    d1 = d1.rename(columns={"Local Authority Code": "la", "Number Lodgements": "lodgements",
                            "Total Floor Area (m2)": "floor_area_m2"})
    d3 = d3.rename(columns={"Local Authority Code": "la", "Number Lodgements": "lodgements",
                            "Total Floor Area (m2)": "floor_area_m2",
                            "Energy Consumption Current (kWh/m2 pa)": "energy_kwh_m2_total"})
    for df in (d1, d3):
        df["qk"] = df["Quarter"].map(quarter_key)
        df.dropna(subset=["qk"], inplace=True)
        df["la_cd"] = df["la"].map(harmonise_la)
    log(f"EPC D1 by-LA rows: {len(d1):,} ({d1.Quarter.min()}..{d1.Quarter.max()}); "
        f"D3 rows: {len(d3):,}; raw LA codes {d1.la.nunique()} -> harmonised "
        f"{d1.la_cd.nunique()}")

    bands = ["A", "B", "C", "D", "E", "F", "G"]

    def window_agg(lo, hi, suffix):
        lo_k, hi_k = quarter_key(lo), quarter_key(hi)
        w1 = d1[(d1.qk >= lo_k) & (d1.qk <= hi_k)]
        w3 = d3[(d3.qk >= lo_k) & (d3.qk <= hi_k)]
        g1 = w1.groupby("la_cd").agg(
            lodgements=("lodgements", "sum"),
            **{f"band_{b}": (b, "sum") for b in bands})
        for b in bands:
            g1[f"share_{b}"] = g1[f"band_{b}"] / g1["lodgements"]
        g1["share_EFG"] = g1[["share_E", "share_F", "share_G"]].sum(axis=1)
        g1["share_AB"] = g1[["share_A", "share_B"]].sum(axis=1)
        g3 = w3.groupby("la_cd").agg(
            lodg3=("lodgements", "sum"),
            floor_area_m2=("floor_area_m2", "sum"),
            energy_kwh_m2_total=("energy_kwh_m2_total", "sum"))
        g3["epc_mean_kwh_m2"] = g3["energy_kwh_m2_total"] / g3["lodg3"]
        g3["epc_mean_floor_m2"] = g3["floor_area_m2"] / g3["lodg3"]
        g3["epc_modelled_kwh_per_dwelling"] = g3["epc_mean_kwh_m2"] * g3["epc_mean_floor_m2"]
        out = g1.join(g3, how="inner")
        out.columns = [f"{c}_{suffix}" for c in out.columns]
        return out

    rec = window_agg(*EPC_WINDOW_RECENT, "recent")
    pre = window_agg(*EPC_WINDOW_PRE, "pre")
    epc = rec.join(pre, how="left").reset_index()
    log(f"EPC LA aggregates: {len(epc):,} harmonised LAs; recent window "
        f"{EPC_WINDOW_RECENT}, pre window {EPC_WINDOW_PRE}")
    return epc


# -------------------------------------------------------------- Census tenure
def load_census_tenure():
    """Census 2021 TS054 (tenure), LTLA level -> harmonised LA (audit corr. #3)."""
    cs = pd.read_csv(RAW / "census2021_ts054" / "census2021-ts054-ltla.csv")
    pick = {
        "Tenure of household: Total: All households": "census_households",
        "Tenure of household: Owned: Owns outright": "hh_owned_outright",
        "Tenure of household: Owned: Owns with a mortgage or loan": "hh_mortgaged",
        "Tenure of household: Shared ownership": "hh_shared_ownership",
        "Tenure of household: Social rented": "hh_social_rented",
        "Tenure of household: Private rented": "hh_private_rented",
    }
    cols = {}
    for want, new in pick.items():
        exact = [c for c in cs.columns if c.strip() == want]
        match = exact or [c for c in cs.columns if c.strip().startswith(want)]
        assert len(match) == 1, f"TS054 column not found uniquely: {want} -> {match}"
        cols[match[0]] = new
    cs = cs.rename(columns=cols)
    cs["la_cd"] = cs["geography code"].map(harmonise_la)
    cs = cs[cs.la_cd.astype(str).str.match(r"^[EW]0")]
    g = cs.groupby("la_cd", as_index=False)[list(pick.values())].sum()
    # mortgaged = owns with mortgage/loan + shared ownership (part-mortgage tenure)
    g["hh_mortgaged_all"] = g.hh_mortgaged + g.hh_shared_ownership
    g["hh_rented"] = g.hh_social_rented + g.hh_private_rented
    g["share_mortgaged"] = g.hh_mortgaged_all / g.census_households
    g["share_rented"] = g.hh_rented / g.census_households
    g["share_private_rented"] = g.hh_private_rented / g.census_households
    log(f"Census TS054 tenure: {len(g)} harmonised LAs; E&W households "
        f"{g.census_households.sum():,}; mortgaged (incl. shared ownership) "
        f"{g.hh_mortgaged_all.sum():,}; rented {g.hh_rented.sum():,}")
    return g


# ------------------------------------------------------------------ MoJ courts
def load_possessions():
    mo = pd.read_csv(RAW / "moj_possession_csvs" / "CSVs" / "LA CSV.csv",
                     encoding="cp1252")
    log(f"MoJ LA rows: {len(mo):,}; possession_type: {sorted(mo.possession_type.unique())}; "
        f"action: {sorted(mo.possession_action.unique())}; years {mo.year.min()}-{mo.year.max()}")
    mo["value"] = pd.to_numeric(mo["value"], errors="coerce")
    mo = mo[mo.la_code.astype(str).str.match(r"^[EW]0")].copy()
    mo["la_cd"] = mo.la_code.map(harmonise_la)
    landlord = ["Accelerated_Landlord", "Private_Landlord", "Social_Landlord"]
    out = []
    for yr in [2019, 2024, 2025]:
        w = mo[mo.year == yr]
        cl = w[w.possession_action == "Claims"]
        rp = w[w.possession_action == "Repossessions"]
        g = pd.DataFrame({
            f"landlord_claims_{yr}":
                cl[cl.possession_type.isin(landlord)].groupby("la_cd")["value"].sum(),
            f"mortgage_claims_{yr}":
                cl[cl.possession_type == "Mortgage"].groupby("la_cd")["value"].sum(),
            f"repossessions_{yr}":
                rp[rp.possession_type.isin(landlord + ["Mortgage"])]
                .groupby("la_cd")["value"].sum(),
        })
        out.append(g)
    poss = pd.concat(out, axis=1).reset_index()
    log(f"MoJ LA aggregates: {len(poss):,} harmonised local authorities")
    return poss


def main():
    metered = load_metered()
    key = load_geo_imd()
    fp = load_fuel_poverty()

    lsoa = metered.merge(key.rename(columns={"code": "LSOA_code"}),
                         on="LSOA_code", how="left")
    for yr in YEARS:
        sub = lsoa[lsoa.Year == yr]
        log(f"  {yr}: rows {len(sub):,}, matched to E&W geography "
            f"{sub.LAD22CD.notna().mean():.4f} ({int(sub.LAD22CD.notna().sum()):,})")
    n0 = len(lsoa)
    lsoa = lsoa[lsoa.LAD22CD.notna()].copy()
    log(f"dropped non-E&W (Scottish data zones etc.): {n0 - len(lsoa):,} rows; "
        f"kept {len(lsoa):,}")
    log(f"IMD coverage of kept rows (England only expected): "
        f"{lsoa.imd_decile.notna().mean():.4f}")
    lsoa = lsoa.merge(fp.rename(columns={"lsoa_cd": "LSOA_code"}), on="LSOA_code", how="left")
    log(f"fuel poverty coverage of kept rows: {lsoa.fp_rate.notna().mean():.4f}")
    lsoa.to_parquet(PROC / "lsoa_panel.parquet", index=False)
    log(f"wrote lsoa_panel.parquet: {len(lsoa):,} rows")

    # ---------------- LA panel (harmonised post-2023 geography) ---------------
    la_year = (lsoa.groupby(["Year", "la_cd"], as_index=False)
               .agg(la_nm=("LAD22NM", "first"),
                    elec_meters=("elec_meters", "sum"), elec_kwh=("elec_kwh", "sum"),
                    gas_meters=("gas_meters", "sum"), gas_kwh=("gas_kwh", "sum"),
                    n_lsoa=("LSOA_code", "nunique")))
    la_year["metered_kwh_per_hh"] = (la_year.elec_kwh + la_year.gas_kwh.fillna(0)) / la_year.elec_meters
    la_year["gas_share_meters"] = la_year.gas_meters / la_year.elec_meters

    # IMD aggregated to LA (England): population-weighted score, share in deciles 1-3
    e = (lsoa[(lsoa.Year == 2024) & lsoa.imd_score.notna()]
         .drop_duplicates("LSOA_code"))
    grp = e.groupby("la_cd")
    la_imd = pd.DataFrame({
        "imd_score_popw": grp.apply(
            lambda d: np.average(d.imd_score, weights=d.population.clip(lower=1)),
            include_groups=False),
        "income_score_popw": grp.apply(
            lambda d: np.average(d.income_score, weights=d.population.clip(lower=1)),
            include_groups=False),
        "share_pop_decile123": grp.apply(
            lambda d: d.loc[d.imd_decile <= 3, "population"].sum() / d.population.sum(),
            include_groups=False),
    }).reset_index()

    la_fp = (lsoa[lsoa.Year == 2024].drop_duplicates("LSOA_code")
             .groupby("la_cd", as_index=False)
             .agg(fp_households=("fp_households", "sum"),
                  fp_fuel_poor=("fp_fuel_poor", "sum")))
    la_fp["fp_rate_la"] = 100 * la_fp.fp_fuel_poor / la_fp.fp_households

    epc = load_epc()
    poss = load_possessions()
    tenure = load_census_tenure()

    la = (la_year.merge(epc, on="la_cd", how="left")
                 .merge(la_imd, on="la_cd", how="left")
                 .merge(la_fp, on="la_cd", how="left")
                 .merge(poss, on="la_cd", how="left")
                 .merge(tenure, on="la_cd", how="left"))
    log(f"LA panel rows: {len(la):,} (LA x year); LAs: {la.la_cd.nunique()}; "
        f"EPC coverage: {la.epc_mean_kwh_m2_recent.notna().mean():.4f}; "
        f"possessions 2025 coverage: {la.landlord_claims_2025.notna().mean():.4f}")

    # ------------------------ performance gap ------------------------
    la["gap_ratio"] = la.metered_kwh_per_hh / la.epc_modelled_kwh_per_dwelling_recent
    la["log_gap"] = np.log(la.gap_ratio)
    la["metered_kwh_per_m2"] = la.metered_kwh_per_hh / la.epc_mean_floor_m2_recent

    # possession rates per 1,000 households — denominator year-matched to the
    # claims year (2019 claims / 2019 meters; 2024 and 2025 claims / 2024 meters,
    # the latest metered year) (audit correction #7)
    hh24 = la[la.Year == 2024].set_index("la_cd")["elec_meters"]
    hh19 = la[la.Year == 2019].set_index("la_cd")["elec_meters"]
    for col, hh in [("landlord_claims_2025", hh24), ("mortgage_claims_2025", hh24),
                    ("repossessions_2025", hh24),
                    ("landlord_claims_2024", hh24), ("mortgage_claims_2024", hh24),
                    ("repossessions_2024", hh24),
                    ("landlord_claims_2019", hh19), ("mortgage_claims_2019", hh19),
                    ("repossessions_2019", hh19)]:
        la[f"{col}_per1000"] = 1000 * la[col] / la.la_cd.map(hh)

    # tenure-exposure alternative denominators (audit correction #3)
    la["mortgage_claims_2025_per1000mort"] = 1000 * la.mortgage_claims_2025 / la.hh_mortgaged_all
    la["landlord_claims_2025_per1000rent"] = 1000 * la.landlord_claims_2025 / la.hh_rented
    la["metered_kwh_per_census_hh"] = (la.elec_kwh + la.gas_kwh.fillna(0)) / la.census_households

    la.to_csv(PROC / "la_panel.csv", index=False)
    log(f"wrote la_panel.csv: {len(la):,} rows, {la.shape[1]} cols")

    (PROC / "cleaning_log.txt").write_text("\n".join(log_lines) + "\n")


if __name__ == "__main__":
    main()
