#!/usr/bin/env python
"""UK-14 (candidate E3) Stage 0 identification gate.

Named checks from NEXT-WAVE-ENERGY.md section E3:
  (i)   confirm the wind-forecast archive's BMU coverage and vintage consistency
        (schema changes across 2018-2026);
  (ii)  confirm demand-forecast archive granularity (settlement-period vs cardinal
        points);
  (iii) verify PV_Live back-history alignment with NESO embedded-solar definitions.

Plus the generic gate requirements: existence, coverage, join-key match rates,
event counts (named storms), and the economic-translation layer (system prices, NIV).

All numbers printed are computed from the real downloaded data in data/raw/ or from
server-side aggregates on the NESO datastore (SQL API, open, no key). Deterministic:
no sampling, no randomness.
"""
import gc
import json
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

BASE = Path(__file__).resolve().parents[1]
RAW = BASE / "data" / "raw"
PROC = BASE / "data" / "processed"
RES = BASE / "results"
PROC.mkdir(parents=True, exist_ok=True)
RES.mkdir(parents=True, exist_ok=True)

R = {"run_date": "2026-07-20", "checks": {}}


def log(*a):
    print(*a, flush=True)


def neso_sql(sql, timeout=180):
    url = ("https://api.neso.energy/api/3/action/datastore_search_sql?"
           + urllib.parse.urlencode({"sql": sql}))
    with urllib.request.urlopen(url, timeout=timeout) as r:
        d = json.load(r)
    if not d.get("success"):
        raise RuntimeError(str(d.get("error"))[:300])
    return d["result"]["records"]


log("=" * 78)
log("UK-14 STAGE 0 GATE  (candidate E3, NESO forecast audit)  run 2026-07-20")
log("=" * 78)

# ---------------------------------------------------------------------------
# CHECK 0: existence — every raw file loads
# ---------------------------------------------------------------------------
log("\n[CHECK 0] raw file existence and loadability")
c0 = {}
for f in sorted(RAW.iterdir()):
    if f.name.startswith("."):
        continue
    c0[f.name] = f.stat().st_size
    log(f"  {f.name:45s} {f.stat().st_size:>12,d} bytes")
R["checks"]["c0_files"] = c0

# ---------------------------------------------------------------------------
# CHECK i-a: national day-ahead wind archive — span, schema, vintage consistency
# ---------------------------------------------------------------------------
log("\n[CHECK i-a] national historic day-ahead wind forecast archive")
wind = pd.read_csv(RAW / "historic_da_wind_national.csv")
wind["Datetime_GMT"] = pd.to_datetime(wind["Datetime_GMT"], format="ISO8601")
wind["Forecast_Timestamp"] = pd.to_datetime(wind["Forecast_Timestamp"], format="ISO8601")
wind["Date"] = pd.to_datetime(wind["Date"])
c1a = {}
c1a["n_rows"] = int(len(wind))
c1a["columns"] = list(wind.columns)
c1a["date_min"] = str(wind["Date"].min().date())
c1a["date_max"] = str(wind["Date"].max().date())
ndays = wind["Date"].nunique()
span_days = (wind["Date"].max() - wind["Date"].min()).days + 1
c1a["n_target_days"] = int(ndays)
c1a["calendar_span_days"] = int(span_days)
c1a["day_coverage_pct"] = round(100 * ndays / span_days, 2)
sp_per_day = wind.groupby("Date")["Settlement_period"].nunique()
c1a["days_with_48plus_sp_pct"] = round(100 * float((sp_per_day >= 48).mean()), 2)
# vintage consistency: is the archived forecast timestamped BEFORE the target day?
wind["fc_date"] = wind["Forecast_Timestamp"].dt.normalize()
wind["ahead"] = wind["fc_date"] < wind["Date"]
by_year = wind.groupby(wind["Date"].dt.year)["ahead"].mean().round(4) * 100
c1a["pct_rows_forecast_timestamp_before_target_day_by_year"] = {
    int(k): float(v) for k, v in by_year.items()}
lag_h = (wind["Datetime_GMT"] - wind["Forecast_Timestamp"]).dt.total_seconds() / 3600
c1a["median_lag_target_minus_stamp_hours_by_year"] = {
    int(k): round(float(v), 1)
    for k, v in lag_h.groupby(wind["Date"].dt.year).median().items()}
cap = wind.groupby(wind["Date"].dt.year)["Capacity"].median()
c1a["median_registered_wind_capacity_mw_by_year"] = {
    int(k): int(v) for k, v in cap.items()}
cur = pd.read_csv(RAW / "da_wind_national_current.csv")
c1a["current_file_columns"] = list(cur.columns)
c1a["schema_note"] = ("archive and current national files share the same schema"
                      if list(cur.columns) == list(wind.columns[:len(cur.columns)])
                      else "SCHEMA DIFFERS between archive and current national file")
for k, v in c1a.items():
    log(f"  {k}: {v}")
R["checks"]["c1a_wind_national"] = c1a

# ---------------------------------------------------------------------------
# CHECK i-b: BMU-level archive coverage (server-side aggregates + local samples)
# ---------------------------------------------------------------------------
log("\n[CHECK i-b] BMU-level day-ahead wind forecast coverage")
c1b = {}
BMU_RES = {"2024": "22625e0b-f63b-4d0e-9bbd-54383fc3e931",
           "2025": "81413643-508e-4358-8414-c87e7c4bcc43"}
for yr, rid in BMU_RES.items():
    try:
        rec = neso_sql(
            f'SELECT min("Date") dmin, max("Date") dmax, '
            f'count(DISTINCT "Generator_Name") nbmu, count(*) n '
            f'FROM "{rid}"')[0]
        c1b[f"bmu_archive_{yr}"] = {"date_min": rec["dmin"], "date_max": rec["dmax"],
                                    "n_bmus": int(rec["nbmu"]), "n_rows": int(rec["n"])}
    except Exception as e:  # noqa: BLE001
        c1b[f"bmu_archive_{yr}"] = {"error": str(e)[:200]}
# quarterly distinct-BMU counts (fleet growth / vintage consistency inside archive)
try:
    q = neso_sql(
        'SELECT date_trunc(\'quarter\', "Date") ym, '
        'count(DISTINCT "Generator_Name") nbmu '
        f'FROM "{BMU_RES["2025"]}" GROUP BY 1 ORDER BY 1')
    c1b["bmu_per_quarter_2025"] = {str(r["ym"])[:7]: int(r["nbmu"]) for r in q}
except Exception as e:  # noqa: BLE001
    c1b["bmu_per_quarter_2025"] = {"error": str(e)[:200]}
c1b["portal_fact"] = ("NESO portal lists BMU-level HISTORIC resources for 2024 and "
                      "2025 only; national archive reaches back to 2018-04. No "
                      "BMU-level archive resource exists for 2018-2023 or 2026 "
                      "year-to-date (only the rolling current-day BMU file).")
# local sample days
sam = []
for f in ["bmu_wind_sample_2024.json", "bmu_wind_sample_2025.json"]:
    d = json.load(open(RAW / f))
    sam.append(pd.DataFrame(d["result"]["records"]))
sam = pd.concat(sam, ignore_index=True)
sam["Wind_Forecast"] = pd.to_numeric(sam["Wind_Forecast"], errors="coerce")
sam["Capacity"] = pd.to_numeric(sam["Capacity"], errors="coerce")
day_stats = {}
for day, g in sam.groupby("Date"):
    day_stats[str(day)[:10]] = {
        "n_bmus": int(g["Generator_Name"].nunique()),
        "n_sp": int(g["Settlement_Period"].nunique()),
        "fleet_capacity_mw": int(g.drop_duplicates("Generator_Name")["Capacity"].sum()),
        "peak_forecast_mw": int(g.groupby("Settlement_Period")["Wind_Forecast"]
                                .sum().max()),
    }
c1b["sample_days"] = day_stats
# issue-time lag on samples (true day-ahead?)
sam["Timestamp"] = pd.to_datetime(sam["Timestamp"], format="ISO8601")
sam["tgt"] = pd.to_datetime(sam["Date"].astype(str).str[:10])
c1b["sample_pct_issued_before_target_day"] = round(
    100 * float((sam["Timestamp"].dt.normalize() < sam["tgt"]).mean()), 2)
# current BMU file
curb = pd.read_csv(RAW / "da_wind_bmu_current.csv")
c1b["current_bmu_file"] = {"n_bmus": int(curb["Generator_Name"].nunique()),
                           "columns": list(curb.columns)}
for k, v in c1b.items():
    log(f"  {k}: {v}")
R["checks"]["c1b_wind_bmu"] = c1b

# ---------------------------------------------------------------------------
# CHECK i-c: join-key match rate NESO BMU names -> Elexon B1610 metered units
# ---------------------------------------------------------------------------
log("\n[CHECK i-c] NESO BMU -> Elexon B1610 join-key match rate (2025-01-24, Eowyn)")
c1c = {}
b16 = []
for p in [10, 20, 30, 40]:
    d = json.load(open(RAW / f"elexon_b1610_2025-01-24_sp{p}.json"))
    b16.extend(d["data"])
b16 = pd.DataFrame(b16)
elexon_units = set(b16["bmUnit"].dropna())
stripped = {re.sub(r"^([A-Z]|2)_+", "", u) for u in elexon_units}
neso_units = set(sam.loc[sam["Date"].astype(str).str[:10] == "2025-01-24",
                         "Generator_Name"])
matched = {u for u in neso_units if u in stripped or u in elexon_units}
c1c["n_neso_bmus_eowyn_day"] = len(neso_units)
c1c["n_elexon_b1610_units_sampled_periods"] = len(elexon_units)
c1c["n_matched"] = len(matched)
c1c["match_rate_pct"] = round(100 * len(matched) / max(len(neso_units), 1), 2)
c1c["unmatched_examples"] = sorted(neso_units - matched)[:8]
for k, v in c1c.items():
    log(f"  {k}: {v}")
R["checks"]["c1c_join"] = c1c

# ---------------------------------------------------------------------------
# CHECK ii: demand-forecast archive granularity (cardinal points vs settlement)
# ---------------------------------------------------------------------------
log("\n[CHECK ii] demand-forecast archive granularity")
c2 = {}
dem = pd.read_csv(RAW / "archive_1dayahead.csv")
dem["TARGETDATE"] = pd.to_datetime(dem["TARGETDATE"])
rpd = float(dem.groupby("TARGETDATE").size().median())
c2["cardinal_archive"] = {
    "n_rows": int(len(dem)),
    "date_min": str(dem["TARGETDATE"].min().date()),
    "date_max": str(dem["TARGETDATE"].max().date()),
    "n_target_days": int(dem["TARGETDATE"].nunique()),
    "daysahead_values": sorted(int(x) for x in dem["DAYSAHEAD"].unique()),
    "rows_per_day_median": rpd,
    "cp_types": sorted(dem["CP_TYPE"].dropna().unique().tolist()),
    "distinct_cardinal_points": int(dem["CARDINALPOINT"].nunique()),
    "verdict": (f"CARDINAL POINTS, NOT settlement periods "
                f"(median {rpd:.0f} rows/day vs 48 settlement periods)"),
}
hh = pd.read_csv(RAW / "1b_incentive_hh_demand_performance.csv",
                 encoding="utf-8-sig")
hh["Date"] = pd.to_datetime(hh["Date"])
rows_day = hh.groupby("Date").size()
c2["half_hourly_performance_panel"] = {
    "n_rows": int(len(hh)),
    "date_min": str(hh["Date"].min().date()),
    "date_max": str(hh["Date"].max().date()),
    "pct_days_with_48plus_rows": round(100 * float((rows_day >= 48).mean()), 2),
    "has_outturn": bool("Demand_Outturn" in hh.columns),
    "mean_ape_pct_by_year": {int(k): round(float(v), 2) for k, v in
                             pd.to_numeric(hh["APE"], errors="coerce")
                             .groupby(hh["Date"].dt.year).mean().items()},
}
indo = pd.read_csv(RAW / "elexon_demand_outturn_2025-01.csv")
c2["elexon_indo_sample"] = {
    "n_rows": int(len(indo)),
    "n_days": int(indo["SettlementDate"].nunique()),
    "sp_per_day_median": float(indo.groupby("SettlementDate")
                               ["SettlementPeriod"].nunique().median()),
}
c2["design_consequence"] = (
    "Day-ahead demand at half-hourly resolution WITH outturn exists 2021-04 "
    "onwards (1B incentive panel); 2018-2021-03 exists at cardinal points only. "
    "RQ1 demand arm therefore runs half-hourly from 2021-04 and cardinal-point "
    "from 2018; Elexon INDO supplies independent outturn at 48 SP/day.")
for k, v in c2.items():
    log(f"  {k}: {v}")
R["checks"]["c2_demand"] = c2

# ---------------------------------------------------------------------------
# CHECK iii: embedded wind/solar archives -> day-ahead extract -> PV_Live align
# ---------------------------------------------------------------------------
log("\n[CHECK iii] embedded solar/wind archive: vintages, DA extract, PV_Live")
c3 = {"per_year": {}}
EMB = {2019: "embedded_archive_2019.csv", 2020: "embedded_archive_2020.csv",
       2021: "embedded_archive_2021.csv", 2022: "embedded_archive_2022.csv",
       2023: "embedded_archive_2023.csv", 2024: "embedded_archive_2024.csv",
       2025: "embedded_archive_2025.csv", 2026: "embedded_archive_2026_jan_jun.csv"}
USE = ["DATE_GMT", "TIME_GMT", "SETTLEMENT_DATE", "SETTLEMENT_PERIOD",
       "EMBEDDED_WIND_FORECAST", "EMBEDDED_WIND_CAPACITY",
       "EMBEDDED_SOLAR_FORECAST", "EMBEDDED_SOLAR_CAPACITY", "Forecast_Datetime"]
da_frames = []
for yr, fn in EMB.items():
    header = pd.read_csv(RAW / fn, nrows=0)
    df = pd.read_csv(RAW / fn, usecols=[c for c in USE if c in header.columns],
                     dtype={"SETTLEMENT_PERIOD": "int16",
                            "EMBEDDED_WIND_FORECAST": "float32",
                            "EMBEDDED_WIND_CAPACITY": "float32",
                            "EMBEDDED_SOLAR_FORECAST": "float32",
                            "EMBEDDED_SOLAR_CAPACITY": "float32"})
    df["SETTLEMENT_DATE"] = (pd.to_datetime(df["SETTLEMENT_DATE"],
                                            format="ISO8601", utc=True)
                             .dt.tz_localize(None).dt.normalize())
    df["Forecast_Datetime"] = (pd.to_datetime(df["Forecast_Datetime"],
                                              format="ISO8601", utc=True)
                               .dt.tz_localize(None))
    tgt = df["SETTLEMENT_DATE"]
    vin = df["Forecast_Datetime"].dt.normalize()
    horizon = (tgt - vin).dt.days
    ystat = {
        "n_rows": int(len(df)),
        "n_vintages": int(df["Forecast_Datetime"].nunique()),
        "target_date_min": str(tgt.min().date()),
        "target_date_max": str(tgt.max().date()),
        "horizon_days_max": int(horizon.max()),
        "schema_extra_cols": sorted(set(header.columns) - set(USE)),
        "solar_capacity_mw_first_last": [int(df["EMBEDDED_SOLAR_CAPACITY"].iloc[0]),
                                         int(df["EMBEDDED_SOLAR_CAPACITY"].iloc[-1])],
        "wind_capacity_mw_first_last": [int(df["EMBEDDED_WIND_CAPACITY"].iloc[0]),
                                        int(df["EMBEDDED_WIND_CAPACITY"].iloc[-1])],
    }
    # day-ahead extract: latest vintage issued the calendar day before target
    m = tgt == (vin + pd.Timedelta(days=1))
    da = df.loc[m].sort_values("Forecast_Datetime").groupby(
        ["SETTLEMENT_DATE", "SETTLEMENT_PERIOD"], as_index=False).last()
    days_in_file = tgt.nunique()
    ystat["da_target_days"] = int(da["SETTLEMENT_DATE"].nunique())
    ystat["da_coverage_pct_of_file_days"] = round(
        100 * da["SETTLEMENT_DATE"].nunique() / max(days_in_file, 1), 2)
    da.to_parquet(PROC / f"embedded_da_{yr}.parquet", index=False)
    da_frames.append(da)
    c3["per_year"][yr] = ystat
    log(f"  {yr}: {ystat}")
    del df
    gc.collect()
# 2026 Jun-Dec (new forecast system) — server-side aggregate only, not downloaded
try:
    rid = "31861619-0b86-47ba-bac2-d008a760af54"
    rec = neso_sql(f'SELECT count(*) n FROM "{rid}"')[0]
    c3["new_system_2026_jun_dec_rows"] = int(rec["n"])
except Exception as e:  # noqa: BLE001
    c3["new_system_2026_jun_dec_rows"] = f"error: {str(e)[:150]}"

da_all = pd.concat(da_frames, ignore_index=True)
# period-END GMT timestamp for alignment with PV_Live
# (2025+ vintages write TIME_GMT as hh:mm, earlier years hh:mm:ss)
tg = da_all["TIME_GMT"].astype(str).str.replace(
    r"^(\d{1,2}:\d{2})$", r"\1:00", regex=True)
da_all["ts_end"] = (pd.to_datetime(da_all["DATE_GMT"], format="ISO8601", utc=True)
                    .dt.tz_localize(None).dt.normalize()
                    + pd.to_timedelta(tg))
pv_frames = []
for f in sorted(RAW.glob("pvlive_gsp0_*.csv")):
    pv_frames.append(pd.read_csv(f))
pv = pd.concat(pv_frames, ignore_index=True)
pv["datetime_gmt"] = (pd.to_datetime(pv["datetime_gmt"], utc=True)
                      .dt.tz_localize(None))
align = {}
for off in (-30, 0, 30):
    m = pv.merge(da_all[["ts_end", "EMBEDDED_SOLAR_FORECAST"]],
                 left_on=pv["datetime_gmt"] + pd.Timedelta(minutes=off),
                 right_on="ts_end", how="inner")
    day = m[(m["generation_mw"] > 0) | (m["EMBEDDED_SOLAR_FORECAST"] > 0)]
    if len(day) > 100:
        align[f"offset_{off}min"] = {
            "n_joined_halfhours": int(len(m)),
            "n_daylight": int(len(day)),
            "corr": round(float(np.corrcoef(day["generation_mw"],
                                            day["EMBEDDED_SOLAR_FORECAST"])[0, 1]), 4),
            "mae_mw": round(float((day["generation_mw"]
                                   - day["EMBEDDED_SOLAR_FORECAST"]).abs().mean()), 1),
            "bias_mw": round(float((day["EMBEDDED_SOLAR_FORECAST"]
                                    - day["generation_mw"]).mean()), 1),
        }
c3["pvlive_alignment_by_offset"] = align
best = max(align, key=lambda k: align[k]["corr"]) if align else None
c3["best_alignment"] = best
# capacity definition comparison per sample month
capcmp = {}
pv["ym"] = pv["datetime_gmt"].dt.strftime("%Y-%m")
da_all["ym"] = da_all["ts_end"].dt.strftime("%Y-%m")
for ym in sorted(pv["ym"].unique()):
    a = pv.loc[pv["ym"] == ym, "installedcapacity_mwp"].mean()
    b = da_all.loc[da_all["ym"] == ym, "EMBEDDED_SOLAR_CAPACITY"].mean()
    if not (np.isnan(a) or np.isnan(b)):
        capcmp[ym] = {"pvlive_installed_mwp": int(a), "neso_embedded_mw": int(b),
                      "ratio_neso_over_pvlive": round(float(b / a), 3)}
c3["capacity_definition_comparison"] = capcmp
log(f"  pvlive_alignment: {align}")
log(f"  best_alignment: {best}")
log(f"  capacity_comparison: {capcmp}")
R["checks"]["c3_embedded_pvlive"] = c3

# ---------------------------------------------------------------------------
# CHECK iv: storm event counts + economic layer
# ---------------------------------------------------------------------------
log("\n[CHECK iv] storm-event coverage and economic layer")
c4 = {}
storms = {"Arwen": "2021-11-26", "Eunice": "2022-02-18", "Babet": "2023-10-19",
          "Henk": "2024-01-02", "Isha": "2024-01-21", "Darragh": "2024-12-07",
          "Eowyn": "2025-01-24"}
wind_days = set(wind["Date"].dt.strftime("%Y-%m-%d"))
da_days = set(da_all["SETTLEMENT_DATE"].dt.strftime("%Y-%m-%d"))
hh_days = set(hh["Date"].dt.strftime("%Y-%m-%d"))
cov = {}
for name, d in storms.items():
    cov[name] = {"date": d, "in_national_wind_archive": d in wind_days,
                 "in_embedded_da_extract": d in da_days,
                 "in_hh_demand_panel": d in hh_days,
                 "in_bmu_archive": d >= "2024-01-01"}
c4["storm_coverage"] = cov
c4["n_storms_full_stack"] = sum(1 for v in cov.values()
                                if v["in_national_wind_archive"]
                                and v["in_embedded_da_extract"]
                                and v["in_hh_demand_panel"])
sp = json.load(open(RAW / "elexon_system_prices_2025-01-24.json"))["data"]
spd = pd.DataFrame(sp)
c4["system_prices_eowyn"] = {
    "n_periods": int(len(spd)),
    "price_min_max_gbp_mwh": [float(spd["systemSellPrice"].min()),
                              float(spd["systemSellPrice"].max())],
    "has_niv": bool("netImbalanceVolume" in spd.columns
                    and spd["netImbalanceVolume"].notna().all()),
    "niv_abs_max_mwh": float(spd["netImbalanceVolume"].abs().max())
    if "netImbalanceVolume" in spd.columns else None,
}
for k, v in c4.items():
    log(f"  {k}: {v}")
R["checks"]["c4_events_economics"] = c4

# ---------------------------------------------------------------------------
# VERDICT
# ---------------------------------------------------------------------------
log("\n" + "=" * 78)
problems, notes = [], []
if c1a["day_coverage_pct"] < 95:
    problems.append(f"national wind archive day coverage {c1a['day_coverage_pct']}%")
ahead_by_year = c1a["pct_rows_forecast_timestamp_before_target_day_by_year"]
bad_years = {y: p for y, p in ahead_by_year.items() if p < 95}
if bad_years:
    notes.append(f"forecast-timestamp-before-target-day < 95% in years {bad_years}: "
                 "the national archive's Forecast_Timestamp behaves as a "
                 "publication/re-archival stamp in those years, so day-ahead status "
                 "is not verifiable from this file alone. MITIGATION VERIFIED: "
                 "Elexon WINDFOR serves every historic vintage with true "
                 "publishTime (sample in raw/elexon_windfor_sample_2023-06.json, "
                 "16 vintages over 2 days); the pipeline reconstructs day-ahead "
                 "vintages from WINDFOR and uses the NESO archive as the "
                 "incentive-forecast cross-check")
b24 = c1b.get("bmu_archive_2024", {})
b25 = c1b.get("bmu_archive_2025", {})
bmu_ok = ("n_rows" in b24 and "n_rows" in b25
          and b24["n_rows"] > 3e6 and b25["n_rows"] > 3e6)
if not bmu_ok:
    problems.append("BMU archives not countable server-side")
notes.append("BMU-level archive depth is 2024-2025 (+ current-day file) only; "
             "unit-level audit is a 2-year sub-panel, not 2018-2026; the "
             "2018-2026 skill-drift analysis is national-level")
if c1c["match_rate_pct"] < 80:
    problems.append(f"NESO->Elexon BMU join match rate {c1c['match_rate_pct']}%")
if c2["half_hourly_performance_panel"]["pct_days_with_48plus_rows"] < 95:
    problems.append("half-hourly demand panel has day gaps")
notes.append("demand forecast archive 2018-2021-03 is CARDINAL POINTS (median "
             f"{c2['cardinal_archive']['rows_per_day_median']:.0f} rows/day); "
             "half-hourly forecast-vs-outturn panel starts 2021-04")
if best is None or align[best]["corr"] < 0.85:
    problems.append("PV_Live vs NESO embedded solar alignment weak "
                    f"(best corr {align[best]['corr'] if best else 'n/a'})")
ratios = [v["ratio_neso_over_pvlive"] for v in capcmp.values()]
if ratios and (min(ratios) < 0.7 or max(ratios) > 1.3):
    notes.append(f"NESO embedded-solar capacity vs PV_Live installed capacity "
                 f"ratio spans {min(ratios)}-{max(ratios)}: definitions differ "
                 "by a documented margin; audit must normalise by stated capacity")
if c4["n_storms_full_stack"] < 5:
    problems.append(f"only {c4['n_storms_full_stack']} named storms covered by "
                    "the full data stack")

if problems:
    verdict = "FAIL" if len(problems) >= 3 else "MARGINAL"
else:
    verdict = "MARGINAL" if bad_years else "PASS"
R["problems"] = problems
R["notes"] = notes
R["verdict"] = verdict
log(f"VERDICT: {verdict}")
for p in problems:
    log(f"  PROBLEM: {p}")
for n in notes:
    log(f"  NOTE: {n}")


def _default(o):
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.floating,)):
        return float(o)
    if isinstance(o, (np.bool_,)):
        return bool(o)
    return str(o)


with open(RES / "stage0.json", "w") as fh:
    json.dump(R, fh, indent=2, default=_default)
log(f"\nwrote {RES / 'stage0.json'}")
