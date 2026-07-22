"""UK-17 (CR-2) 01: ingest the raw Insolvency Service and IMD files and build the
analysis panels.

Outputs (data/processed/):
  monthly_ew.csv         England and Wales monthly panel, 2000-01 to 2026-06
  monthly_ni.csv         Northern Ireland monthly panel, 2019-01 to 2026-06
  quarterly_scotland.csv Scotland quarterly panel, 2016Q1 onwards
  dro_channel_monthly.csv   DROs by authorising body, monthly 2023-01 to 2026-06
  iva_firm_monthly.csv      IVA registrations by case firm, monthly 2023-01 to 2026-06
  iva_firm_annual.csv       IVA registrations by firm, annual (providers publication)
  la_panel.csv           LA-level annual counts/rates 2015-2025 joined to IMD 2019
  workingdays.csv        England and Wales working days per month (deterministic)

Everything is computed from data/raw/. No random step here; SEED fixed for the
whole pipeline in code/common.py.
"""

import json
import re
from pathlib import Path

import numpy as np
import pandas as pd

BASE = Path(__file__).resolve().parents[1]
RAW = BASE / "data" / "raw"
PROC = BASE / "data" / "processed"
RESULTS = BASE / "results"
PROC.mkdir(parents=True, exist_ok=True)
RESULTS.mkdir(parents=True, exist_ok=True)

SEED = 0
np.random.seed(SEED)

MONTHLY_XLSX = RAW / "individual_insolvency_tables_jun2026.xlsx"
LOC_XLSX = RAW / "insolvencies_by_location_2015_2025.xlsx"
PROV_XLSX = RAW / "iva_outcomes_providers_2025.xlsx"
IMD_XLSX = RAW / "imd2019_file10_la_summaries.xlsx"
LONGRUN_CSV = RAW / "individual_insolvency_longrun_jun2026.csv"

log = {"script": "01_build_panel.py", "seed": SEED, "steps": {}}


def to_num(x):
    """Insolvency Service shorthand: [z] [x] [c] [low] -> NaN."""
    if isinstance(x, str):
        x = x.replace(",", "").strip()
        if x.startswith("["):
            return np.nan
        try:
            return float(x)
        except ValueError:
            return np.nan
    return float(x) if pd.notna(x) else np.nan


def banner(t):
    print("\n" + "=" * 78)
    print(t)
    print("=" * 78)


# --------------------------------------------------------------------------
# 1. England and Wales monthly panel (long-run CSV)
# --------------------------------------------------------------------------
banner("1. England and Wales monthly panel")

lr = pd.read_csv(LONGRUN_CSV)
lr["period_m"] = pd.PeriodIndex(lr["period"], freq="M")
lr = lr.sort_values("period_m").reset_index(drop=True)
for c in lr.columns:
    if c.startswith("EW_"):
        lr[c] = lr[c].map(to_num)

keep = [
    "period_m",
    "EW_DRO_NSA", "EW_DRO_SA",
    "EW_bankruptcy_NSA", "EW_bankruptcy_SA",
    "EW_debtor_bankrupt_NSA", "EW_creditor_bankrupt_NSA",
    "EW_IVA_NSA", "EW_IVA_SA",
    "EW_total_individuals_NSA", "EW_total_individuals_SA",
    "EW_total_breathing_space_NSA", "EW_standard_breathing_space_NSA",
    "EW_mental_health_breathing_space_NSA",
]
ew = lr[keep].copy()
ew.columns = [c.replace("EW_", "") if c != "period_m" else c for c in ew.columns]
ew["year"] = ew["period_m"].dt.year
ew["month"] = ew["period_m"].dt.month

print(f"rows {len(ew)}; span {ew['period_m'].iloc[0]} to {ew['period_m'].iloc[-1]}")
gaps = len(pd.period_range(ew["period_m"].iloc[0], ew["period_m"].iloc[-1], freq="M")) - len(ew)
print(f"calendar gaps: {gaps}")
for c in ["DRO_NSA", "debtor_bankrupt_NSA", "IVA_NSA", "total_breathing_space_NSA"]:
    nn = ew[c].notna()
    print(f"  {c:34s} first {ew.loc[nn,'period_m'].iloc[0]}  last {ew.loc[nn,'period_m'].iloc[-1]}"
          f"  n={int(nn.sum())}")
log["steps"]["ew_monthly"] = {
    "rows": int(len(ew)), "calendar_gaps": int(gaps),
    "span": [str(ew["period_m"].iloc[0]), str(ew["period_m"].iloc[-1])],
}

# --------------------------------------------------------------------------
# 2. Northern Ireland monthly panel (Table 9 of the monthly workbook)
# --------------------------------------------------------------------------
banner("2. Northern Ireland monthly panel (Table 9)")


def read_period_table(path, sheet, first_col_name, value_names):
    """Read a workbook sheet whose first column is 'Period' with annual rows
    ('2019') then monthly rows ('Jan 2019'). Returns the monthly rows only."""
    d = pd.read_excel(path, sheet_name=sheet, header=None)
    hdr = d.index[d[0].astype(str).str.strip() == first_col_name][0]
    body = d.iloc[hdr + 1:].copy()
    body.columns = [str(v).strip() for v in d.iloc[hdr].tolist()]
    body = body.rename(columns={first_col_name: "Period"})
    body["Period"] = body["Period"].astype(str).str.strip()
    mon = body[body["Period"].str.match(r"^[A-Z][a-z]{2} \d{4}$")].copy()
    mon["period_m"] = pd.PeriodIndex(
        pd.to_datetime(mon["Period"], format="%b %Y"), freq="M")
    out = mon[["period_m"] + list(value_names.keys())].copy()
    out = out.rename(columns=value_names)
    for c in value_names.values():
        out[c] = out[c].map(to_num)
    return out.sort_values("period_m").reset_index(drop=True)


ni = read_period_table(
    MONTHLY_XLSX, "Table_9", "Period",
    {"Total individual insolvencies": "ni_total",
     "Bankruptcies": "ni_bankruptcy",
     "Debt relief orders": "ni_DRO",
     "Individual voluntary arrangements": "ni_IVA"})
print(f"rows {len(ni)}; span {ni['period_m'].iloc[0]} to {ni['period_m'].iloc[-1]}")
print(f"  NI DRO annual totals: "
      + ", ".join(f"{y}={int(ni[ni.period_m.dt.year == y]['ni_DRO'].sum())}"
                  for y in range(2019, 2026)))
log["steps"]["ni_monthly"] = {
    "rows": int(len(ni)),
    "span": [str(ni["period_m"].iloc[0]), str(ni["period_m"].iloc[-1])],
    "dro_annual": {int(y): float(ni[ni.period_m.dt.year == y]["ni_DRO"].sum())
                   for y in range(2019, 2026)},
}

# --------------------------------------------------------------------------
# 3. Scotland quarterly (Table 8) -- no DRO instrument, MAP bankruptcy instead
# --------------------------------------------------------------------------
banner("3. Scotland quarterly panel (Table 8)")
d = pd.read_excel(MONTHLY_XLSX, sheet_name="Table_8", header=None)
hdr = d.index[d[0].astype(str).str.strip() == "Period"][0]
sc = d.iloc[hdr + 1:].copy()
sc.columns = [str(v).strip() for v in d.iloc[hdr].tolist()]
sc["Period"] = sc["Period"].astype(str).str.strip()
sc = sc[sc["Period"].str.match(r"^Q[1-4] \d{4}$")].copy()
sc["period_q"] = pd.PeriodIndex(
    [f"{p.split()[1]}{p.split()[0]}" for p in sc["Period"]], freq="Q")
sc = sc.rename(columns={"Total individual insolvencies": "sc_total",
                        "All bankruptcies": "sc_bankruptcy",
                        "Bankruptcies: LILA/MAP": "sc_map",
                        "Protected trust deeds": "sc_ptd"})
sc = sc[["period_q", "sc_total", "sc_bankruptcy", "sc_map", "sc_ptd"]]
for c in sc.columns[1:]:
    sc[c] = sc[c].map(to_num)
sc = sc.sort_values("period_q").reset_index(drop=True)
print(f"rows {len(sc)}; span {sc['period_q'].iloc[0]} to {sc['period_q'].iloc[-1]}")
print("  Scotland has no DRO; the MAP (minimal asset process) bankruptcy is the "
      "nearest instrument.")
log["steps"]["scotland_quarterly"] = {
    "rows": int(len(sc)),
    "span": [str(sc["period_q"].iloc[0]), str(sc["period_q"].iloc[-1])]}

# --------------------------------------------------------------------------
# 4. DRO authorising body (Table 7a) and IVA case firm (Table 7b), monthly
# --------------------------------------------------------------------------
banner("4. Supply-channel monthly tables (7a DRO body, 7b IVA firm)")


def read_wide_entity_table(path, sheet, key_col):
    d = pd.read_excel(path, sheet_name=sheet, header=None)
    hdr = d.index[d[0].astype(str).str.strip() == key_col][0]
    cols = [str(v).replace(".0", "").strip() for v in d.iloc[hdr].tolist()]
    body = d.iloc[hdr + 1:].copy()
    body.columns = cols
    body = body[body[key_col].notna()]
    body = body[~body[key_col].astype(str).str.strip().str.lower().isin(
        ["nan", "source: insolvency service"])]
    monthly = [c for c in cols if re.match(r"^[A-Z][a-z]{2} \d{4}$", str(c))]
    annual = [c for c in cols if re.match(r"^(19|20)\d{2}$", str(c))]
    for c in monthly + annual:
        body[c] = body[c].map(to_num)
    return body, monthly, annual


dro_ch, dro_mon, dro_ann = read_wide_entity_table(MONTHLY_XLSX, "Table_7a", "Authorising Body")
iva_fm, iva_mon, iva_ann = read_wide_entity_table(MONTHLY_XLSX, "Table_7b", "Case Firm")

dro_long = dro_ch.melt(id_vars=["Authorising Body"], value_vars=dro_mon,
                       var_name="Period", value_name="n")
dro_long["period_m"] = pd.PeriodIndex(
    pd.to_datetime(dro_long["Period"], format="%b %Y"), freq="M")
dro_long = dro_long.rename(columns={"Authorising Body": "body"})[["period_m", "body", "n"]]

iva_long = iva_fm.melt(id_vars=["Case Firm"], value_vars=iva_mon,
                       var_name="Period", value_name="n")
iva_long["period_m"] = pd.PeriodIndex(
    pd.to_datetime(iva_long["Period"], format="%b %Y"), freq="M")
iva_long = iva_long.rename(columns={"Case Firm": "firm"})[["period_m", "firm", "n"]]

print(f"DRO authorising bodies: {dro_ch['Authorising Body'].nunique()} rows "
      f"(incl. Total); monthly cols {dro_mon[0]} to {dro_mon[-1]} ({len(dro_mon)})")
print(f"IVA case firms:         {iva_fm['Case Firm'].nunique()} rows "
      f"(incl. Total/Other); monthly cols {iva_mon[0]} to {iva_mon[-1]} ({len(iva_mon)})")
log["steps"]["channels"] = {
    "dro_bodies": int(dro_ch["Authorising Body"].nunique()),
    "iva_firms": int(iva_fm["Case Firm"].nunique()),
    "monthly_span": [dro_mon[0], dro_mon[-1]],
}

# providers publication (annual + monthly by firm) -- new IVA registrations
pr = pd.read_excel(PROV_XLSX, sheet_name="Table_3", header=None)
hdr = pr.index[pr[0].astype(str).str.strip() == "Firm"][0]
pcols = [str(v).replace(".0", "").strip() for v in pr.iloc[hdr].tolist()]
prb = pr.iloc[hdr + 1:].copy()
prb.columns = pcols
prb = prb[prb["Firm"].notna()]
prb = prb[~prb["Firm"].astype(str).str.lower().str.contains("total|source|note|^nan$", regex=True)]
p_ann = [c for c in pcols if re.match(r"^20(1[5-9]|2[0-5])$", str(c))]
for c in p_ann:
    prb[c] = prb[c].map(to_num)
print(f"IVA providers publication Table 3: {len(prb)} firms, annual cols "
      f"{p_ann[0]}-{p_ann[-1]}")

# --------------------------------------------------------------------------
# 5. Working days per month, England and Wales (deterministic construction)
# --------------------------------------------------------------------------
banner("5. England and Wales working days per month")


def easter_sunday(year):
    """Anonymous Gregorian algorithm."""
    a = year % 19
    b, c = divmod(year, 100)
    d, e = divmod(b, 4)
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = divmod(c, 4)
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    month = (h + l - 7 * m + 114) // 31
    day = ((h + l - 7 * m + 114) % 31) + 1
    return pd.Timestamp(year=year, month=month, day=day)


def nth_weekday(year, month, weekday, n):
    d = pd.Timestamp(year=year, month=month, day=1)
    while d.weekday() != weekday:
        d += pd.Timedelta(days=1)
    return d + pd.Timedelta(days=7 * (n - 1))


def last_weekday(year, month, weekday):
    d = pd.Timestamp(year=year, month=month, day=1) + pd.offsets.MonthEnd(0)
    while d.weekday() != weekday:
        d -= pd.Timedelta(days=1)
    return d


def substitute(d, taken):
    while d.weekday() >= 5 or d in taken:
        d += pd.Timedelta(days=1)
    return d


def ew_bank_holidays(year):
    """England and Wales bank holidays. Standard rules plus the documented
    one-off and moved holidays 2020, 2022, 2023."""
    hol = []
    hol.append(substitute(pd.Timestamp(year, 1, 1), set()))
    es = easter_sunday(year)
    hol.append(es - pd.Timedelta(days=2))          # Good Friday
    hol.append(es + pd.Timedelta(days=1))          # Easter Monday
    if year == 2020:
        hol.append(pd.Timestamp(2020, 5, 8))       # VE Day 75, replaced early May
    else:
        hol.append(nth_weekday(year, 5, 0, 1))     # early May
    if year == 2022:
        hol += [pd.Timestamp(2022, 6, 2), pd.Timestamp(2022, 6, 3)]  # Platinum Jubilee
    else:
        hol.append(last_weekday(year, 5, 0))       # spring
    hol.append(last_weekday(year, 8, 0))           # summer
    if year == 2022:
        hol.append(pd.Timestamp(2022, 9, 19))      # state funeral
    if year == 2023:
        hol.append(pd.Timestamp(2023, 5, 8))       # coronation
    taken = set(hol)
    xmas = substitute(pd.Timestamp(year, 12, 25), taken)
    taken.add(xmas)
    boxing = substitute(pd.Timestamp(year, 12, 26), taken)
    hol += [xmas, boxing]
    return sorted(set(hol))


years = range(int(ew["year"].min()), int(ew["year"].max()) + 1)
hols = set()
for y in years:
    hols.update(ew_bank_holidays(y))
wd = []
for p in ew["period_m"]:
    days = pd.date_range(p.start_time, p.end_time, freq="D")
    n = sum(1 for d in days if d.weekday() < 5 and d.normalize() not in hols)
    wd.append(n)
ew["working_days"] = wd
print(f"working days: mean {np.mean(wd):.2f}, min {min(wd)}, max {max(wd)}")
print("  2024: " + ", ".join(
    f"{p.month:02d}={n}" for p, n in zip(ew["period_m"], ew["working_days"])
    if p.year == 2024))
print("  2023: " + ", ".join(
    f"{p.month:02d}={n}" for p, n in zip(ew["period_m"], ew["working_days"])
    if p.year == 2023))
log["steps"]["working_days"] = {"mean": float(np.mean(wd)), "min": int(min(wd)),
                                "max": int(max(wd)),
                                "n_bank_holidays_2024": int(len(ew_bank_holidays(2024)))}

# --------------------------------------------------------------------------
# 6. LA-level annual panel joined to IMD 2019
# --------------------------------------------------------------------------
banner("6. LA-level annual panel and the IMD 2019 join")


def read_location_table(sheet):
    d = pd.read_excel(LOC_XLSX, sheet_name=sheet, header=None)
    hdr = d.index[d[0].astype(str).str.strip() == "Code"][0]
    cols = [str(v).replace(".0", "").strip() for v in d.iloc[hdr].tolist()]
    body = d.iloc[hdr + 1:].copy()
    body.columns = cols
    body = body[body["Code"].notna() & body["Code"].astype(str).str.match(r"^[EWK]\d{8}")]
    yrs = [c for c in cols if re.match(r"^20\d{2}$", str(c))]
    for c in yrs:
        body[c] = body[c].map(to_num)
    return body, yrs


dro_la, yrs = read_location_table("Table_3a")
dro_rate_la, _ = read_location_table("Table_3b")
bnk_la, _ = read_location_table("Table_2a")
iva_la, _ = read_location_table("Table_4a")
tot_la, _ = read_location_table("Table_1a")

lad_re = r"^(E0[6789]|W06)"
lads = dro_la[dro_la["Code"].astype(str).str.match(lad_re)].copy()
print(f"lower-tier LADs in Table 3a: {len(lads)} "
      f"(English {int(lads['Code'].astype(str).str.startswith('E').sum())})")

# adult population implied by count / rate * 10000 (rate = per 10,000 adults)
rate_idx = dro_rate_la.set_index("Code")
pop = {}
for _, r in lads.iterrows():
    code = str(r["Code"])
    if code in rate_idx.index:
        rr = rate_idx.loc[code]
        vals = []
        for y in ["2023", "2024", "2025"]:
            cnt, rt = to_num(r[y]), to_num(rr[y])
            if pd.notna(cnt) and pd.notna(rt) and rt > 0:
                vals.append(1e4 * cnt / rt)
        if vals:
            pop[code] = float(np.mean(vals))

imd = pd.read_excel(IMD_XLSX, sheet_name="IMD")
imd.columns = [str(c).strip() for c in imd.columns]
imd = imd.rename(columns={
    "Local Authority District code (2019)": "imd_code",
    "Local Authority District name (2019)": "imd_name",
    "IMD - Average score": "imd_avg_score",
    "IMD - Rank of average score": "imd_rank_avg_score",
    "IMD - Proportion of LSOAs in most deprived 10% nationally": "imd_prop_worst10",
    "IMD 2019 - Extent": "imd_extent",
})
imd_codes = set(imd["imd_code"].astype(str))

eng = lads[lads["Code"].astype(str).str.startswith("E")].copy()
eng_codes = set(eng["Code"].astype(str))
unmatched = sorted(eng_codes - imd_codes)
print(f"English LADs unmatched to IMD 2019: {len(unmatched)}")
for c in unmatched:
    print(f"    {c}  {eng.loc[eng['Code'] == c, 'Name'].iloc[0]}")

# deterministic 2019 -> current crosswalk for the post-2019 mergers
CROSSWALK = {
    "E06000060": ["E07000004", "E07000005", "E07000006", "E07000007"],           # Buckinghamshire
    "E06000061": ["E07000150", "E07000152", "E07000153", "E07000156"],           # North Northamptonshire
    "E06000062": ["E07000151", "E07000154", "E07000155"],                        # West Northamptonshire
    "E06000063": ["E07000026", "E07000028", "E07000029"],                        # Cumberland
    "E06000064": ["E07000027", "E07000030", "E07000031"],                        # Westmorland and Furness
    "E06000065": ["E07000163", "E07000164", "E07000165", "E07000166",
                  "E07000167", "E07000168", "E07000169"],                        # North Yorkshire
    "E06000066": ["E07000187", "E07000188", "E07000246", "E07000189"],           # Somerset
    # pure code changes, identical boundaries (ONS recode)
    "E08000038": ["E08000016"],                                                  # Barnsley
    "E08000039": ["E08000019"],                                                  # Sheffield
}
imd_idx = imd.set_index("imd_code")
xwalk_rows = []
for new, olds in CROSSWALK.items():
    have = [o for o in olds if o in imd_idx.index]
    if not have:
        continue
    xwalk_rows.append({
        "imd_code": new,
        "imd_avg_score": float(imd_idx.loc[have, "imd_avg_score"].mean()),
        "imd_prop_worst10": float(imd_idx.loc[have, "imd_prop_worst10"].mean()),
        "imd_extent": float(imd_idx.loc[have, "imd_extent"].mean()),
        "n_constituent_2019_lads": len(have),
    })
xwalk = pd.DataFrame(xwalk_rows)
covered = set(xwalk["imd_code"]) & set(unmatched)
print(f"crosswalk covers {len(covered)} of the {len(unmatched)} unmatched "
      f"(unweighted mean of constituent 2019 LADs; flagged in the panel)")

imd_slim = imd[["imd_code", "imd_avg_score", "imd_prop_worst10", "imd_extent"]].copy()
imd_slim["n_constituent_2019_lads"] = 1
imd_all = pd.concat([imd_slim, xwalk], ignore_index=True)

panel = eng[["Code", "Name", "Geography"] + yrs].copy()
panel.columns = ["code", "name", "geography"] + [f"dro_{y}" for y in yrs]
for src, tag in [(bnk_la, "bnk"), (iva_la, "iva"), (tot_la, "tot")]:
    s = src[src["Code"].astype(str).str.startswith("E")][["Code"] + yrs].copy()
    s.columns = ["code"] + [f"{tag}_{y}" for y in yrs]
    panel = panel.merge(s, on="code", how="left")
panel["adult_pop"] = panel["code"].map(pop)
panel = panel.merge(imd_all, left_on="code", right_on="imd_code", how="left")
panel["imd_exact_match"] = panel["code"].isin(imd_codes)
panel["imd_joined"] = panel["imd_avg_score"].notna()
print(f"panel: {len(panel)} English LADs; IMD joined {int(panel['imd_joined'].sum())} "
      f"({100 * panel['imd_joined'].mean():.1f}%); exact-boundary matches "
      f"{int(panel['imd_exact_match'].sum())}")
missing_pop = int(panel["adult_pop"].isna().sum())
print(f"  adult population derived for {len(panel) - missing_pop}/{len(panel)} LADs "
      f"(count/rate); missing {missing_pop}")
print(f"  suppressed/NA DRO cells 2023/2024/2025: "
      f"{int(panel['dro_2023'].isna().sum())}/{int(panel['dro_2024'].isna().sum())}/"
      f"{int(panel['dro_2025'].isna().sum())}")
log["steps"]["la_panel"] = {
    "n_english_lads": int(len(panel)),
    "imd_joined": int(panel["imd_joined"].sum()),
    "imd_exact_match": int(panel["imd_exact_match"].sum()),
    "unmatched_before_crosswalk": unmatched,
    "crosswalk_covered": sorted(covered),
    "adult_pop_missing": missing_pop,
}

# --------------------------------------------------------------------------
# coherence check: LA table vs long-run CSV
# --------------------------------------------------------------------------
ew_2024_lr = float(ew.loc[ew["year"] == 2024, "DRO_NSA"].sum())
la_2024_ew = float(dro_la.loc[dro_la["Code"] == "K04000001", "2024"].iloc[0])
print(f"\ncoherence: LA table E&W 2024 DRO total {la_2024_ew:.0f} vs long-run CSV "
      f"{ew_2024_lr:.0f} ({100 * la_2024_ew / ew_2024_lr:.2f}%)")
log["steps"]["coherence_2024"] = {"la_table": la_2024_ew, "longrun": ew_2024_lr,
                                  "pct": 100 * la_2024_ew / ew_2024_lr}

# --------------------------------------------------------------------------
# write
# --------------------------------------------------------------------------
banner("7. Writing processed panels")
ew.to_csv(PROC / "monthly_ew.csv", index=False)
ni.to_csv(PROC / "monthly_ni.csv", index=False)
sc.to_csv(PROC / "quarterly_scotland.csv", index=False)
dro_long.to_csv(PROC / "dro_channel_monthly.csv", index=False)
iva_long.to_csv(PROC / "iva_firm_monthly.csv", index=False)
prb[["Firm"] + p_ann].to_csv(PROC / "iva_firm_annual.csv", index=False)
panel.to_csv(PROC / "la_panel.csv", index=False)
ew[["period_m", "working_days"]].to_csv(PROC / "workingdays.csv", index=False)
for f in sorted(PROC.glob("*.csv")):
    print(f"  {f.name:28s} {f.stat().st_size:>9,d} bytes")

with open(RESULTS / "build_panel.json", "w") as fh:
    json.dump(log, fh, indent=2, default=str)
print(f"\nWritten: {RESULTS / 'build_panel.json'}")
