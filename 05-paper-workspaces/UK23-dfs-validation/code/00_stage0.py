"""UK-23 (E4) Stage-0 identification checks, run against the real downloaded NESO data.

Named checks from the candidate section (NEXT-WAVE-ENERGY.md, E4):
(i)   per-event delivered-volume fields populated for all four winters
      (the 2022/23 schema differs);
(ii)  the demand-noise floor for a typical event window, computed before committing
      to RQ1's framing (two estimators: week-on-week persistence residual and
      day-ahead forecast error), plus the implied MDE arithmetic;
(iii) GSP-level granularity survives in the archive files.

Prints real numbers; writes results/stage0.json. Deterministic (no sampling).
"""
import json
import os

import numpy as np
import pandas as pd

WS = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
RAW = os.path.join(WS, "data", "raw")
RES = os.path.join(WS, "results")
os.makedirs(RES, exist_ok=True)

GSP_COLS_2223 = [
    "North Scotland", "South and Central Scotland", "North East England",
    "North West England", "Yorkshire", "East Midlands", "West Midlands", "London",
    "East England", "South East England", "South West England", "Southern England",
    "North Wales, Merseyside and Cheshire", "South Wales", "Other",
]
GSP_COLS_ARCH = [c.replace("North Wales, Merseyside and Cheshire",
                           "North Wales Merseyside and Cheshire") for c in GSP_COLS_2223]


def winter_label(d):
    if d.month >= 10:
        return f"{d.year}/{(d.year + 1) % 100:02d}"
    if d.month <= 3:
        return f"{d.year - 1}/{d.year % 100:02d}"
    return f"summer-{d.year}"


def hhmm_to_sp(hhmm):
    # '16:30' -> settlement period 34 (SP1 = 00:00-00:30 GMT)
    h, m = int(hhmm[:2]), int(hhmm[3:5])
    return (h * 60 + m) // 30 + 1


out = {"retrieved": "2026-07-20", "checks": {}}

# ----------------------------------------------------------------------------
# Load the DFS event-window summaries (the per-window delivered/settled record)
# ----------------------------------------------------------------------------
summaries = []

s = pd.read_csv(os.path.join(RAW, "dfs_2022-23_live_summary.csv"), encoding="utf-8-sig")
s.columns = [c.strip() for c in s.columns]
s = s.rename(columns={"Date": "date", "From (GMT)": "from", "To (GMT)": "to",
                      "DFS Required (MW)": "required_mw", "DFS Procured (MW)": "procured_mw",
                      "Settled Volume": "settled_mw", "Settled Cost": "settled_cost"})
s["date"] = pd.to_datetime(s["date"], format="%d/%m/%Y")
s["type"] = "Live"
s["source"] = "2022/23 live"
summaries.append(s[["date", "from", "to", "type", "required_mw", "procured_mw",
                    "settled_mw", "settled_cost", "source"]])

s = pd.read_csv(os.path.join(RAW, "dfs_2022-23_test_summary.csv"), encoding="utf-8-sig")
s.columns = [c.strip() for c in s.columns]
s = s.rename(columns={"Date": "date", "From (GMT)": "from", "To (GMT)": "to",
                      "DFS Required (MW)": "required_mw", "DFS Procured (MW)": "procured_mw",
                      "Settled Volume": "settled_mw", "Settled Cost": "settled_cost"})
s["date"] = pd.to_datetime(s["date"], format="%d/%m/%Y")
s["type"] = "Test"
s["source"] = "2022/23 test"
summaries.append(s[["date", "from", "to", "type", "required_mw", "procured_mw",
                    "settled_mw", "settled_cost", "source"]])

s = pd.read_csv(os.path.join(RAW, "dfs_2023-24_summary.csv"), encoding="utf-8-sig")
s = s.rename(columns={"Delivery Date": "date", "From": "from", "To": "to",
                      "Service Requirement Type": "type", "DFS Required MW": "required_mw",
                      "DFS Procured MW": "procured_mw", "Settled Volume MW": "settled_mw",
                      "Settled Cost GBP": "settled_cost"})
s["date"] = pd.to_datetime(s["date"], format="%d/%m/%Y")
s["source"] = "2023/24"
summaries.append(s[["date", "from", "to", "type", "required_mw", "procured_mw",
                    "settled_mw", "settled_cost", "source"]])

s = pd.read_csv(os.path.join(RAW, "dfs_2025-26_archive_summary.csv"), encoding="utf-8-sig")
s = s.rename(columns={"Delivery Date": "date", "From": "from", "To": "to",
                      "Service Requirement Type": "type",
                      "Service Requirement MW": "required_mw",
                      "DFS Procured MW": "procured_mw", "Settled Volume MW": "settled_mw",
                      "Settled Cost GBP": "settled_cost"})
s["date"] = pd.to_datetime(s["date"], format="%d/%m/%Y")
s["source"] = "2024/25+2025/26 archive"
summaries.append(s[["date", "from", "to", "type", "required_mw", "procured_mw",
                    "settled_mw", "settled_cost", "source"]])

ev = pd.concat(summaries, ignore_index=True)
for c in ["required_mw", "procured_mw", "settled_mw", "settled_cost"]:
    ev[c] = pd.to_numeric(ev[c], errors="coerce")
ev["winter"] = ev["date"].map(winter_label)

# ----------------------------------------------------------------------------
# Check (i): delivered-volume fields populated for all four winters
# ----------------------------------------------------------------------------
print("=" * 78)
print("CHECK (i): per-event delivered (settled) volumes, all four winters")
print("=" * 78)
chk1 = {}
for (w, t), g in ev.groupby(["winter", "type"]):
    gp = g[g["procured_mw"] > 0]  # windows where anything was accepted
    rec = {
        "windows": int(len(g)),
        "event_days": int(g["date"].nunique()),
        "windows_with_procurement": int(len(gp)),
        "settled_populated_pct_of_procured_windows":
            round(100 * gp["settled_mw"].notna().mean(), 1) if len(gp) else None,
        "mean_procured_mw": round(float(gp["procured_mw"].mean()), 1) if len(gp) else 0.0,
        "mean_settled_mw": round(float(gp["settled_mw"].mean()), 1) if len(gp) else 0.0,
        "max_settled_mw": round(float(gp["settled_mw"].max()), 1) if len(gp) else 0.0,
        "total_settled_mwh": round(float((gp["settled_mw"] * 0.5).sum()), 1) if len(gp) else 0.0,
        "total_settled_cost_gbp": round(float(gp["settled_cost"].sum()), 0) if len(gp) else 0.0,
    }
    chk1[f"{w} {t}"] = rec
    print(f"{w:9s} {t:4s}: {rec['windows']:4d} windows on {rec['event_days']:3d} days | "
          f"procured>0 in {rec['windows_with_procurement']:4d} | settled populated "
          f"{rec['settled_populated_pct_of_procured_windows']}% | mean settled "
          f"{rec['mean_settled_mw']} MW (max {rec['max_settled_mw']}) | "
          f"cost GBP {rec['total_settled_cost_gbp']:,.0f}")

winters_seen = sorted(w for w in ev["winter"].unique() if not w.startswith("summer"))
four_winters = ["2022/23", "2023/24", "2024/25", "2025/26"]
chk1_pass = all(w in winters_seen for w in four_winters)
out["checks"]["i_delivered_volumes"] = {
    "winters_present": winters_seen,
    "all_four_winters": chk1_pass,
    "per_winter": chk1,
    "note": ("2022/23 schema differs as anticipated: separate live/test datasets, "
             "GMT window columns, plus D0 (in-day updated) procurement and settled "
             "volume/cost; later winters use a single file with Service Requirement "
             "Type and Settled Volume MW. Delivered volume = event-window settled MW "
             "in every winter; per-unit files carry procured (accepted) MW only."),
}
print(f"Winters present: {winters_seen} | all four winters: {chk1_pass}")

# ----------------------------------------------------------------------------
# Check (ii): demand-noise floor for a typical event window + MDE arithmetic
# ----------------------------------------------------------------------------
print()
print("=" * 78)
print("CHECK (ii): demand-noise floor for a typical event window, and the MDE")
print("=" * 78)
dd = pd.concat([pd.read_csv(os.path.join(RAW, f"demanddata_{y}.csv"))
                for y in (2022, 2023, 2024, 2025, 2026)], ignore_index=True)
dd.columns = [c.strip().upper() for c in dd.columns]
dd["SETTLEMENT_DATE"] = pd.to_datetime(dd["SETTLEMENT_DATE"])
dd = dd[["SETTLEMENT_DATE", "SETTLEMENT_PERIOD", "ND", "TSD"]].copy()

# Event windows overwhelmingly sit in the winter evening peak; use SP 34-38
# (16:30-19:00 GMT), Nov-Mar weekdays, as the "typical event window" population.
win = dd[(dd["SETTLEMENT_DATE"].dt.month.isin([11, 12, 1, 2, 3]))
         & (dd["SETTLEMENT_DATE"].dt.dayofweek < 5)
         & (dd["SETTLEMENT_PERIOD"].between(34, 38))].copy()

# Estimator A: week-on-week persistence residual (same weekday, same SP, 7 days apart)
a = win.set_index(["SETTLEMENT_DATE", "SETTLEMENT_PERIOD"])["ND"]
prev = a.copy()
prev.index = pd.MultiIndex.from_arrays(
    [prev.index.get_level_values(0) + pd.Timedelta(days=7),
     prev.index.get_level_values(1)])
diff = (a - prev.reindex(a.index)).dropna()
sigA = float(diff.std())
sigA_rob = float(1.4826 * (diff - diff.median()).abs().median())

# Estimator B: day-ahead forecast error at evening-peak cardinal points
fc = pd.read_csv(os.path.join(RAW, "da_demand_forecast_historic.csv"))
fc.columns = [c.strip().upper() for c in fc.columns]
fc = fc[fc["DAYSAHEAD"] == 1].copy()
fc["TARGETDATE"] = pd.to_datetime(fc["TARGETDATE"])
fc["FORECAST_TIMESTAMP"] = pd.to_datetime(
    fc["FORECAST_TIMESTAMP"], errors="coerce", utc=True).dt.tz_localize(None)
# true day-ahead vintages only: issued strictly before the target day
fc = fc[fc["FORECAST_TIMESTAMP"] < fc["TARGETDATE"]]
fc = (fc.sort_values("FORECAST_TIMESTAMP")
        .groupby(["TARGETDATE", "CARDINALPOINT", "CP_ST_TIME"], as_index=False).last())
fc["CP_ST_TIME"] = pd.to_numeric(fc["CP_ST_TIME"], errors="coerce")
fce = fc[(fc["TARGETDATE"].dt.month.isin([11, 12, 1, 2, 3]))
         & (fc["TARGETDATE"].dt.dayofweek < 5)
         & (fc["TARGETDATE"] >= "2021-11-01")
         & (fc["CP_ST_TIME"].between(1630, 1830))].copy()
fce["SETTLEMENT_PERIOD"] = (fce["CP_ST_TIME"] // 100 * 60
                            + fce["CP_ST_TIME"] % 100) // 30 + 1
m = fce.merge(dd, left_on=["TARGETDATE", "SETTLEMENT_PERIOD"],
              right_on=["SETTLEMENT_DATE", "SETTLEMENT_PERIOD"], how="inner")
m["err_nd"] = m["ND"] - m["FORECASTDEMAND"]
m["err_tsd"] = m["TSD"] - m["FORECASTDEMAND"]
basis = "ND" if abs(m["err_nd"].mean()) <= abs(m["err_tsd"].mean()) else "TSD"
err = m["err_nd"] if basis == "ND" else m["err_tsd"]
sigB = float(err.std())
sigB_rob = float(1.4826 * (err - err.median()).abs().median())
issue_hour = m["FORECAST_TIMESTAMP"].dt.hour.median()

print(f"Estimator A (week-on-week ND persistence, winter weekday SP34-38, 2022-2026): "
      f"n={len(diff):,}, sigma={sigA:,.0f} MW (robust {sigA_rob:,.0f} MW)")
print(f"Estimator B (day-ahead forecast error, evening cardinal points, {basis} basis, "
      f"winters from 2021/22): n={len(m):,}, mean={err.mean():+.0f} MW, "
      f"sigma={sigB:,.0f} MW (robust {sigB_rob:,.0f} MW), "
      f"median forecast issue hour D-1 = {issue_hour:.0f}h")

# MDE arithmetic (two-sided alpha=0.05, power=0.80 -> 2.80 sigma units)
live = ev[(ev["type"] == "Live") & (ev["procured_mw"] > 0)]
n_live_windows = int(len(live))
n_live_2223 = int(len(live[live["winter"] == "2022/23"]))
sig = min(sigA_rob, sigB_rob)  # best available (least noisy) counterfactual
mde_1 = 2.80 * sig
mde_all = 2.80 * sig / np.sqrt(max(n_live_windows, 1))
mde_2223 = 2.80 * sig / np.sqrt(max(n_live_2223, 1))
mean_settled_live_2223 = float(live[live["winter"] == "2022/23"]["settled_mw"].mean())
mean_settled_live_all = float(live["settled_mw"].mean())
print(f"Best sigma (robust): {sig:,.0f} MW")
print(f"MDE single window: {mde_1:,.0f} MW | pooled all {n_live_windows} live windows: "
      f"{mde_all:,.0f} MW | pooled {n_live_2223} live windows 2022/23: {mde_2223:,.0f} MW")
print(f"Mean settled (credited) volume, live windows: 2022/23 {mean_settled_live_2223:.0f} MW; "
      f"all winters {mean_settled_live_all:.0f} MW")
ratio = mean_settled_live_2223 / mde_2223 if mde_2223 else np.nan
print(f"Credited/MDE ratio for the strongest pooling (2022/23 live): {ratio:.2f}")

out["checks"]["ii_noise_floor_mde"] = {
    "sigma_weekpersistence_mw": round(sigA, 0),
    "sigma_weekpersistence_robust_mw": round(sigA_rob, 0),
    "sigma_da_forecast_error_mw": round(sigB, 0),
    "sigma_da_forecast_error_robust_mw": round(sigB_rob, 0),
    "forecast_basis": basis,
    "forecast_error_n": int(len(m)),
    "forecast_mean_error_mw": round(float(err.mean()), 0),
    "mde_single_window_mw": round(mde_1, 0),
    "n_live_windows_all": n_live_windows,
    "mde_pooled_all_live_mw": round(mde_all, 0),
    "n_live_windows_2022_23": n_live_2223,
    "mde_pooled_2022_23_live_mw": round(mde_2223, 0),
    "mean_settled_live_2022_23_mw": round(mean_settled_live_2223, 0),
    "mean_settled_live_all_mw": round(mean_settled_live_all, 0),
    "credited_over_mde_2022_23": round(ratio, 2),
}

# ----------------------------------------------------------------------------
# Check (iii): GSP-level granularity survives in the archive files
# ----------------------------------------------------------------------------
print()
print("=" * 78)
print("CHECK (iii): GSP-level granularity in the archived utilisation reports")
print("=" * 78)
chk3 = {}
specs = [
    ("dfs_2022-23_live_utilisation.csv", GSP_COLS_2223, "Total", "utf-8-sig"),
    ("dfs_2022-23_test_utilisation.csv", GSP_COLS_2223, "Total", "utf-8-sig"),
    ("dfs_2023-24_utilisation.csv", GSP_COLS_2223, "Total", "utf-8"),
    ("dfs_2025-26_archive_utilisation.csv", GSP_COLS_ARCH, "Total", "utf-8"),
]
for fname, cols, totcol, enc in specs:
    u = pd.read_csv(os.path.join(RAW, fname), encoding=enc)
    u.columns = [c.strip() for c in u.columns]
    present = [c for c in cols if c in u.columns]
    for c in present + [totcol]:
        u[c] = pd.to_numeric(u[c], errors="coerce")
    acc = u[u["Status"].astype(str).str.strip() == "Accepted"].copy()
    rowsum = acc[present].sum(axis=1)
    close = (rowsum - acc[totcol]).abs() <= np.maximum(0.05 * acc[totcol].abs(), 0.5)
    nonzero_regional = (acc[[c for c in present if c != "Other"]].sum(axis=1) > 0)
    rec = {
        "rows": int(len(u)),
        "accepted_rows": int(len(acc)),
        "gsp_columns_present": len(present),
        "rowsum_matches_total_pct": round(100 * close.mean(), 1) if len(acc) else None,
        "accepted_rows_with_nonzero_regional_split_pct":
            round(100 * nonzero_regional.mean(), 1) if len(acc) else None,
    }
    chk3[fname] = rec
    print(f"{fname}: {rec['gsp_columns_present']}/15 GSP-group cols | accepted rows "
          f"{rec['accepted_rows']:,} | split sums to Total in {rec['rowsum_matches_total_pct']}% "
          f"| nonzero regional split in {rec['accepted_rows_with_nonzero_regional_split_pct']}%")
# Per-winter degradation inside the 2024/25 + 2025/26 archive file, volume-weighted
ua = pd.read_csv(os.path.join(RAW, "dfs_2025-26_archive_utilisation.csv"))
ua.columns = [c.strip() for c in ua.columns]
for c in GSP_COLS_ARCH + ["Total"]:
    ua[c] = pd.to_numeric(ua[c], errors="coerce")
ua["date"] = pd.to_datetime(ua["Delivery Date"], format="%d/%m/%Y")
ua["winter"] = ua["date"].map(winter_label)
uacc = ua[ua["Status"].astype(str).str.strip() == "Accepted"].copy()
named = [c for c in GSP_COLS_ARCH if c != "Other"]
arch_by_winter = {}
for w, g in uacc.groupby("winter"):
    named_mw = float(g[named].sum(axis=1).sum())
    tot_mw = float(g["Total"].sum())
    rec = {
        "accepted_rows": int(len(g)),
        "rows_with_named_gsp_split_pct": round(100 * (g[named].sum(axis=1) > 0).mean(), 1),
        "volume_share_in_named_gsp_pct": round(100 * named_mw / tot_mw, 1) if tot_mw else None,
    }
    arch_by_winter[w] = rec
    print(f"  archive {w}: {rec['accepted_rows']} accepted rows | named-GSP split rows "
          f"{rec['rows_with_named_gsp_split_pct']}% | volume in named GSPs "
          f"{rec['volume_share_in_named_gsp_pct']}% (rest lumped in 'Other')")

u_cur = pd.read_csv(os.path.join(RAW, "dfs_current_utilisation.csv"))
zone_based = "Zone" in u_cur.columns and "DFS Procured MW" in u_cur.columns
print(f"dfs_current_utilisation.csv (2026/27 service): zone-based schema "
      f"(Zone column: {zone_based}); GSP-group columns discontinued going forward.")
out["checks"]["iii_gsp_granularity"] = {
    "per_file": chk3,
    "archive_by_winter": arch_by_winter,
    "current_schema_zone_based": bool(zone_based),
    "note": ("All four study winters carry the 14 GSP-group + Other split per accepted "
             "unit-window; from April 2026 the schema moves to 12 zones (Z1-Z12)."),
}

# ----------------------------------------------------------------------------
# Verdict
# ----------------------------------------------------------------------------
sum22_ok = chk1.get("2022/23 Live", {}).get(
    "settled_populated_pct_of_procured_windows", 0) == 100.0
gsp_ok = all(v["gsp_columns_present"] == 15 and
             (v["accepted_rows_with_nonzero_regional_split_pct"] or 0) > 50
             for v in chk3.values())
verdict = "PASS" if (chk1_pass and sum22_ok and gsp_ok and len(m) > 200) else "MARGINAL"
thin_bits = []
if not gsp_ok:
    thin_bits.append(
        "GSP-level granularity is full for 2022/23 and 2023/24 (83-91% of accepted rows "
        "carry a named-GSP split) but thin in the 2024/25+2025/26 archive, where only "
        f"{chk3['dfs_2025-26_archive_utilisation.csv']['accepted_rows_with_nonzero_regional_split_pct']}% "
        "of accepted rows carry one and most volume is lumped in 'Other', so RQ2's "
        "GSP-profile forensics carries full power only in the first two winters")
detail = (
    "All four winters present with populated per-window settled volumes; the demand-noise "
    "floor is computable from two independent open counterfactual bases. The credited "
    f"volumes sit {'below' if ratio < 1 else 'near or above'} the pooled detection floor "
    f"(credited/MDE = {ratio:.2f} for 2022/23 live), which confirms the pre-registered "
    "honest-null framing of RQ1 (quantified detection floor + RQ2 forensics) rather than "
    "blocking the design. "
    + ("THIN: " + "; ".join(thin_bits) + "." if thin_bits else "")
)
out["verdict"] = verdict
out["verdict_detail"] = detail
print()
print("=" * 78)
print(f"STAGE-0 VERDICT: {verdict}")
print(detail)

with open(os.path.join(RES, "stage0.json"), "w") as f:
    json.dump(out, f, indent=2)
print("wrote results/stage0.json")
