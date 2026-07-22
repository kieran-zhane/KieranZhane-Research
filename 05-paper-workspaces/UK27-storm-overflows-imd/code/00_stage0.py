"""UK27 / SUS-3 Stage-0 identification checks.

Runs the named Stage-0 checks from the SUS-3 candidate section against the real
downloaded Environment Agency EDM annual returns and the ancillary open datasets
(IMD 2019, LSOA 2011 population-weighted centroids, DEFRA bathing waters, EA
rainfall stations). Prints real numbers, writes results/stage0.json.

Design under test: join per-overflow spill count/duration (geolocated by Outlet
Discharge NGR) to (i) IMD at LSOA, (ii) bathing-water classification, (iii) a
rainfall/catchment conditioning handle. The question this script answers is
whether that unit, those joins, the routine-spiller threshold (>=20 spills/yr)
and the 2024->2025 window are actually observable in the files on disk.

Public data only. Deterministic. No network. Shared venv.
"""
import glob
import json
import math
import os
import re
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.spatial import cKDTree

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
RESULTS = ROOT / "results"
RESULTS.mkdir(exist_ok=True)

YEARS = [2020, 2021, 2022, 2023, 2024, 2025]


# ----------------------------------------------------------------------------
# OSGB National Grid Reference -> easting / northing (British National Grid)
# ----------------------------------------------------------------------------
def ngr_to_en(ref):
    """Parse an alphanumeric OS grid reference (e.g. 'SP6419046470') to
    (easting, northing) in metres. Returns None on any malformation."""
    if ref is None:
        return None
    s = str(ref).strip().upper().replace(" ", "")
    if len(s) < 2 or not s[0].isalpha() or not s[1].isalpha():
        return None
    l1 = ord(s[0]) - ord("A")
    l2 = ord(s[1]) - ord("A")
    if l1 > 7:  # skip 'I'
        l1 -= 1
    if l2 > 7:
        l2 -= 1
    e100 = ((l1 - 2) % 5) * 5 + (l2 % 5)
    n100 = (19 - (l1 // 5) * 5) - (l2 // 5)
    if e100 < 0 or n100 < 0:
        return None
    rest = s[2:]
    if not rest:
        de = dn = 0
        return e100 * 100000, n100 * 100000
    if not rest.isdigit() or len(rest) % 2 != 0:
        return None
    half = len(rest) // 2
    if half > 5:
        return None
    de = int(rest[:half]) * (10 ** (5 - half))
    dn = int(rest[half:]) * (10 ** (5 - half))
    return e100 * 100000 + de, n100 * 100000 + dn


def parse_spill_count(v):
    try:
        f = float(v)
        if math.isnan(f):
            return np.nan
        return f
    except (TypeError, ValueError):
        return np.nan


def parse_duration_hours(v):
    """Best-effort parse of the Total Duration cell to hours. Handles
    'hh:mm:ss', 'N days, hh:mm:ss', and bare numeric hours (2020 files)."""
    if v is None:
        return np.nan
    if isinstance(v, (int, float)):
        return float(v)
    s = str(v).strip()
    if s == "" or s.lower() in {"n/a", "na", "not applicable"}:
        return np.nan
    days = 0.0
    m = re.match(r"^\s*(\d+)\s*days?,\s*(.*)$", s, re.IGNORECASE)
    if m:
        days = float(m.group(1))
        s = m.group(2).strip()
    if ":" in s:
        parts = s.split(":")
        try:
            hh = float(parts[0]) if parts[0] else 0.0
            mm = float(parts[1]) if len(parts) > 1 and parts[1] else 0.0
            ss = float(parts[2]) if len(parts) > 2 and parts[2] else 0.0
            return days * 24 + hh + mm / 60 + ss / 3600
        except ValueError:
            return np.nan
    try:
        return days * 24 + float(s)
    except ValueError:
        return np.nan


# ----------------------------------------------------------------------------
# Harmonised reader for the EDM annual-return spreadsheets
# ----------------------------------------------------------------------------
def _match(cols, *needles):
    for i, c in enumerate(cols):
        cl = str(c).lower()
        if all(n in cl for n in needles):
            return i
    return None


def read_sheet(df_raw):
    """df_raw is a header-less DataFrame of one sheet. Locate the header row
    (the one containing 'Total Duration'), map columns by name, return a tidy
    per-overflow frame, or None if this sheet is not an overflow table."""
    hdr = None
    for r in range(min(12, len(df_raw))):
        rowvals = [str(x) for x in df_raw.iloc[r].tolist()]
        if any("total duration" in v.lower() for v in rowvals):
            hdr = r
            break
    if hdr is None:
        return None
    cols = [str(x) for x in df_raw.iloc[hdr].tolist()]
    body = df_raw.iloc[hdr + 1:].reset_index(drop=True)
    body.columns = range(body.shape[1])

    i_wasc = _match(cols, "water company")
    i_site = _match(cols, "site name")
    i_permit = _match(cols, "ea permit") or _match(cols, "permit")
    i_ngr = _match(cols, "ngr")
    i_catch = _match(cols, "catchment")
    i_bath = _match(cols, "bathing")
    i_dur = _match(cols, "total duration")
    i_spill = _match(cols, "counted spill")
    i_uid = _match(cols, "unique id")
    i_pct = _match(cols, "% of reporting") or _match(cols, "reporting %") \
        or _match(cols, "% of report")

    def col(idx):
        if idx is None:
            return pd.Series([np.nan] * len(body))
        return body[idx]

    out = pd.DataFrame({
        "unique_id": col(i_uid),
        "wasc": col(i_wasc),
        "site": col(i_site),
        "permit": col(i_permit),
        "ngr": col(i_ngr),
        "catchment": col(i_catch),
        "bathing_water": col(i_bath),
        "duration_raw": col(i_dur),
        "spill_count_raw": col(i_spill),
        "pct_operational_raw": col(i_pct),
    })
    # drop empty rows (no water company and no site)
    out = out[~(out["wasc"].isna() & out["site"].isna())].reset_index(drop=True)
    # a genuine data row must have either a permit or a site string
    out = out[out["site"].notna() | out["permit"].notna()].reset_index(drop=True)
    return out


def load_year(year):
    frames = []
    if year == 2020:
        files = sorted(glob.glob(str(RAW / "Event_Duration_Monitoring_-_Storm_Overflows_-2020" / "EAv EDM*.xlsx")))
        for f in files:
            xl = pd.ExcelFile(f)
            for sn in xl.sheet_names:
                raw = xl.parse(sn, header=None, dtype=object)
                t = read_sheet(raw)
                if t is not None and len(t):
                    frames.append(t)
    else:
        cand = glob.glob(str(RAW / f"EDM_{year}_Storm_Overflow_Annual_Return" / "*all water and sewerage companies.xlsx"))
        if not cand:
            return None
        xl = pd.ExcelFile(cand[0])
        # 2025 carries an 'All WaSC' combined sheet plus per-company duplicates
        sheets = ["All WaSC"] if "All WaSC" in xl.sheet_names else xl.sheet_names
        for sn in sheets:
            raw = xl.parse(sn, header=None, dtype=object)
            t = read_sheet(raw)
            if t is not None and len(t):
                frames.append(t)
    if not frames:
        return None
    df = pd.concat(frames, ignore_index=True)
    df["year"] = year
    df["spill_count"] = df["spill_count_raw"].map(parse_spill_count)
    df["duration_hours"] = df["duration_raw"].map(parse_duration_hours)
    df["pct_operational"] = pd.to_numeric(df["pct_operational_raw"], errors="coerce")
    en = df["ngr"].map(ngr_to_en)
    df["easting"] = [e[0] if isinstance(e, tuple) else np.nan for e in en]
    df["northing"] = [e[1] if isinstance(e, tuple) else np.nan for e in en]
    return df


def is_populated_bathing(v):
    if v is None:
        return False
    s = str(v).strip().lower()
    return s not in {"", "nan", "not applicable", "n/a", "na", "none"}


def main():
    print("=" * 78)
    print("UK27 / SUS-3  Stage-0 identification checks")
    print("EA Event Duration Monitoring storm-overflow annual returns")
    print("=" * 78)

    # --- ancillary reference data ---
    imd = pd.read_csv(RAW / "IoD2019_Scores_Ranks_Deciles.csv")
    imd = imd.rename(columns={
        "LSOA code (2011)": "lsoa",
        "Index of Multiple Deprivation (IMD) Decile (where 1 is most deprived 10% of LSOAs)": "imd_decile",
        "Index of Multiple Deprivation (IMD) Score": "imd_score",
    })[["lsoa", "imd_decile", "imd_score"]]
    pwc = pd.read_csv(RAW / "LSOA11_PWC.csv").dropna(subset=["easting", "northing"])
    pwc_en = pwc[["easting", "northing"]].to_numpy()
    tree = cKDTree(pwc_en)

    bw = pd.read_csv(RAW / "bathing_waters.csv", engine="python", on_bad_lines="skip")
    bw_e = pd.to_numeric(bw["sampling point > easting"], errors="coerce")
    bw_n = pd.to_numeric(bw["sampling point > northing"], errors="coerce")
    bw_pts = np.column_stack([bw_e, bw_n])
    bw_pts = bw_pts[~np.isnan(bw_pts).any(axis=1)]
    bw_tree = cKDTree(bw_pts) if len(bw_pts) else None

    rf = pd.read_csv(RAW / "rainfall_stations.csv", engine="python", on_bad_lines="skip")
    n_rain_active = int((rf.get("status.label") == "Active").sum()) if "status.label" in rf else len(rf)

    print(f"\nReference data loaded:")
    print(f"  IMD 2019 English LSOAs         : {len(imd):,}")
    print(f"  LSOA 2011 PWC centroids (E+W)  : {len(pwc):,}")
    print(f"  DEFRA bathing-water points     : {len(bw_pts):,} (clean geocoded)")
    print(f"  EA rainfall stations (active)  : {n_rain_active:,} / {len(rf):,}")

    per_year = {}
    all_years_df = []
    for year in YEARS:
        df = load_year(year)
        if df is None:
            print(f"\n[{year}] no file found")
            continue
        n = len(df)
        has_ngr_col = df["ngr"].notna().any()
        n_parsed = int(df["easting"].notna().sum())
        parse_rate = n_parsed / n if n else 0.0

        # spill counts
        sc = df["spill_count"]
        n_sc = int(sc.notna().sum())
        n_routine = int((sc >= 20).sum())
        n_high = int((sc >= 40).sum())
        med_sc = float(np.nanmedian(sc)) if n_sc else float("nan")
        total_spills = float(np.nansum(sc))

        # census completeness proxy (share reporting >=50% of period operational)
        pct = df["pct_operational"]
        n_pct = int(pct.notna().sum())
        mean_pct = float(np.nanmean(pct)) if n_pct else float("nan")

        # bathing water flag from the EDM file itself
        n_bath_flagged = int(df["bathing_water"].map(is_populated_bathing).sum())

        # spatial joins for geolocated rows
        geo = df[df["easting"].notna()].copy()
        eng_join_rate = np.nan
        near_bw_5km = np.nan
        med_nn_m = np.nan
        n_geo = len(geo)
        if n_geo:
            pts = geo[["easting", "northing"]].to_numpy()
            dist, idx = tree.query(pts, k=1)
            geo["lsoa"] = pwc.iloc[idx]["LSOA11CD"].to_numpy()
            geo["nn_centroid_m"] = dist
            med_nn_m = float(np.median(dist))
            merged = geo.merge(imd, on="lsoa", how="left")
            eng_lsoa = geo["lsoa"].str.startswith("E01")
            imd_ok = merged["imd_decile"].notna()
            eng_join_rate = float(imd_ok.mean())
            geo["imd_decile"] = merged["imd_decile"].to_numpy()
            if bw_tree is not None:
                bwd, _ = bw_tree.query(pts, k=1)
                near_bw_5km = float((bwd <= 5000).mean())
            geo["year"] = year
            all_years_df.append(geo)

        per_year[year] = {
            "n_overflows": n,
            "has_ngr_column": bool(has_ngr_col),
            "n_ngr_parsed": n_parsed,
            "ngr_parse_rate": round(parse_rate, 4),
            "n_spillcount_present": n_sc,
            "median_spill_count": None if math.isnan(med_sc) else round(med_sc, 2),
            "total_spills": int(total_spills),
            "n_routine_20plus": n_routine,
            "n_high_40plus": n_high,
            "mean_pct_operational": None if math.isnan(mean_pct) else round(mean_pct, 2),
            "n_bathing_flagged_in_edm": n_bath_flagged,
            "n_geolocated_rows": n_geo,
            "median_nn_centroid_m": None if math.isnan(med_nn_m) else round(med_nn_m, 1),
            "imd_join_rate_geolocated": None if (isinstance(eng_join_rate, float) and math.isnan(eng_join_rate)) else round(eng_join_rate, 4),
            "share_within_5km_bathing": None if (isinstance(near_bw_5km, float) and math.isnan(near_bw_5km)) else round(near_bw_5km, 4),
        }
        print(f"\n[{year}] overflows={n:,}  ngr_col={has_ngr_col}  "
              f"ngr_parsed={n_parsed:,} ({parse_rate:.1%})")
        print(f"        spill_count present={n_sc:,}  median={med_sc:.1f}  "
              f"total_spills={int(total_spills):,}  routine(>=20)={n_routine:,}  high(>=40)={n_high:,}")
        print(f"        mean %operational={mean_pct:.1f}  bathing-flagged(EDM)={n_bath_flagged:,}")
        if n_geo:
            print(f"        geolocated={n_geo:,}  median nn-centroid={med_nn_m:.0f} m  "
                  f"IMD-join(geo)={eng_join_rate:.1%}  within5km bathing={near_bw_5km:.1%}")

    # ---- 2024 -> 2025 distributional window (RQ2) ----
    window = {}
    if 2024 in per_year and 2025 in per_year and all_years_df:
        big = pd.concat(all_years_df, ignore_index=True)
        d24 = big[big["year"] == 2024].copy()
        d25 = big[big["year"] == 2025].copy()
        # match on Unique ID (verified unique per year; permit is NOT unique,
        # ~13.1k distinct permits for ~14.3k overflows -> many-to-many blowup)
        key = "unique_id"
        m24 = d24.dropna(subset=[key]).drop_duplicates(subset=[key])
        m25 = d25.dropna(subset=[key]).drop_duplicates(subset=[key])
        merged = m24.merge(m25, on=key, suffixes=("_24", "_25"))
        n_matched = len(merged)
        # deprivation gradient feasibility: correlation spill_count x imd_decile in 2025
        d25v = d25.dropna(subset=["spill_count", "imd_decile"])
        corr = float(np.corrcoef(d25v["spill_count"], d25v["imd_decile"])[0, 1]) if len(d25v) > 10 else float("nan")
        tot24 = float(np.nansum(d24["spill_count"]))
        tot25 = float(np.nansum(d25["spill_count"]))
        window = {
            "matched_overflows_24_25": n_matched,
            "total_spills_2024": int(tot24),
            "total_spills_2025": int(tot25),
            "pct_change_total_spills": round(100 * (tot25 - tot24) / tot24, 2) if tot24 else None,
            "n_2025_with_spill_and_imd": int(len(d25v)),
            "pearson_spillcount_imd_decile_2025": None if math.isnan(corr) else round(corr, 4),
        }
        print("\n" + "-" * 78)
        print("2024->2025 window (RQ2) and deprivation-gradient feasibility (RQ1):")
        print(f"  overflows matched across 2024&2025 (by Unique ID): {n_matched:,}")
        print(f"  total spills 2024={int(tot24):,}  2025={int(tot25):,}  "
              f"change={window['pct_change_total_spills']}%")
        print(f"  2025 rows with both spill_count & IMD decile: {len(d25v):,}")
        print(f"  Pearson(spill_count, IMD decile) 2025: {corr:.4f}  "
              f"(decile 1=most deprived; sign is the raw gradient, unconditioned)")

    # ---- verdict ----
    # PASS conditions: geolocated per-overflow census exists 2024&2025, NGR parses
    # at high rate, IMD join works, routine-spiller threshold populated, bathing +
    # rainfall conditioning handles present.
    g25 = per_year.get(2025, {})
    g24 = per_year.get(2024, {})
    conds = {
        "2025 per-overflow census present": g25.get("n_overflows", 0) > 10000,
        "2025 NGR parse rate >= 0.98": g25.get("ngr_parse_rate", 0) >= 0.98,
        "2024 NGR parse rate >= 0.98": g24.get("ngr_parse_rate", 0) >= 0.98,
        "2025 IMD join (geo) >= 0.85": (g25.get("imd_join_rate_geolocated") or 0) >= 0.85,
        "2025 routine spillers observable (>=100)": g25.get("n_routine_20plus", 0) >= 100,
        "bathing-water linkage observable": g25.get("n_bathing_flagged_in_edm", 0) >= 100,
        "rainfall conditioning handle present": n_rain_active >= 100,
        "2024->2025 window matchable (>=5000)": window.get("matched_overflows_24_25", 0) >= 5000,
    }
    passed = sum(conds.values())
    if all(conds.values()):
        verdict = "PASS"
    elif passed >= len(conds) - 2:
        verdict = "MARGINAL"
    else:
        verdict = "FAIL"

    print("\n" + "=" * 78)
    print("VERDICT CONDITIONS")
    for k, v in conds.items():
        print(f"  [{'x' if v else ' '}] {k}")
    print(f"\nSTAGE-0 VERDICT: {verdict}  ({passed}/{len(conds)} conditions met)")
    print("=" * 78)

    out = {
        "candidate": "SUS-3 / UK27",
        "title": "Who Lives Downstream of the Spills",
        "retrieval_date": "2026-07-21",
        "reference_data": {
            "imd_english_lsoas": len(imd),
            "lsoa_pwc_centroids": len(pwc),
            "bathing_points_clean": int(len(bw_pts)),
            "rainfall_stations_active": n_rain_active,
        },
        "per_year": per_year,
        "window_2024_2025": window,
        "verdict_conditions": {k: bool(v) for k, v in conds.items()},
        "conditions_met": f"{passed}/{len(conds)}",
        "verdict": verdict,
    }
    with open(RESULTS / "stage0.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f"\nwrote {RESULTS / 'stage0.json'}")
    return out


if __name__ == "__main__":
    main()
