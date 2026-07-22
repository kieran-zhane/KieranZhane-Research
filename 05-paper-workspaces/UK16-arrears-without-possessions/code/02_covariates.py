"""UK16 G1 step 2: the covariate layer.

Four sources, all open, none behind a wall:

  A. Bank of England Bankstats / Interactive Database effective and quoted
     mortgage rates, downloaded here (Bank Rate, effective rate on the
     outstanding stock of secured lending to households, two-year fixed 75 per
     cent LTV quoted rate, and the standard variable rate).
  B. HMCTS and MoJ civil justice throughput: mean and median weeks from
     mortgage possession claim to order, to warrant and to repossession,
     quarterly 2005 to 2026 Q1, read straight out of the MoJ possession
     statistics ODS (sheet Data_3). This is the court-capacity and backlog
     measure RQ3 needs and it is already on disk. The ODS is read with the
     standard library, because the shared venv has no odfpy and the programme
     forbids installing one.
  C. English Indices of Multiple Deprivation 2019, local authority district
     summaries (a copy already on disk under 02-datasets).
  D. Land Registry: the UK House Price Index full file (Price Paid derived,
     local authority coded, monthly) and the 2025 Price Paid transaction file
     as an independent check on the index level. Deflated to a leverage
     covariate by ASHE resident median annual gross pay per authority.

Everything geographic is aggregated onto the geo.py harmonised authority set
so that it joins the MoJ panel exactly. Aggregation of a rate or an index to a
successor authority is weighted by Census 2021 households, never a plain mean.

SEED=0. Deterministic. Downloads are recorded with byte counts and sha256 into
results/covariates.json and appended to data/raw/MANIFEST.md by hand.
"""

import hashlib
import json
import sys
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from geo import EW_PREFIXES, harmonise                    # noqa: E402
from mlar import PROC, RAW, RESULTS                       # noqa: E402
from odsread import moj_timeliness                        # noqa: E402

SEED = 0
np.random.seed(SEED)

SHARED = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/"
              "Portfolio/Summer 2026 Research/02-datasets/data/raw")
BOE = RAW / "boe"
BOE.mkdir(parents=True, exist_ok=True)
RETRIEVED = "2026-07-22"

out = {"script": "02_covariates.py", "seed": SEED,
       "retrieval_date": RETRIEVED, "sources": {}}


def p(s=""):
    print(s, flush=True)


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


p("=" * 78)
p("UK16 G1.2  COVARIATE LAYER")
p("=" * 78)

# ------------------------------------------------------------------ A. rates
p("\n[A] Bank of England rates (Interactive Database CSV endpoint)")
BOE_SERIES = {
    "IUMABEDR": "Official Bank Rate, end month",
    "IUAABEDR": "Official Bank Rate, annual average, from 1985",
    "CFMHSDE": ("Effective interest rate, outstanding sterling secured "
                "lending to households, monthly average"),
    "IUMBV34": "Quoted rate, 2 year fixed 75% LTV mortgage",
    "IUMTLMV": "Quoted rate, standard variable mortgage",
}
BOE_URL = ("https://www.bankofengland.co.uk/boeapps/database/"
           "_iadb-fromshowcolumns.asp?csv.x=yes&Datefrom=01/Jan/1985"
           "&Dateto=01/Jul/2026&SeriesCodes={code}&CSVF=TN&UsingCodes=Y"
           "&VPD=Y&VFD=N")
rates = {}
boe_manifest = {}
for code, desc in BOE_SERIES.items():
    dest = BOE / f"{code}.csv"
    if not dest.exists():
        url = BOE_URL.format(code=code)
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=90) as r:
            body = r.read()
        if not body.startswith(b"DATE,"):
            raise RuntimeError(f"BoE series {code} did not return CSV")
        dest.write_bytes(body)
    s = pd.read_csv(dest)
    s["DATE"] = pd.to_datetime(s["DATE"], format="%d %b %Y")
    s = s.set_index("DATE")[code].astype(float)
    rates[code] = s
    boe_manifest[code] = {"description": desc, "bytes": dest.stat().st_size,
                          "sha256": sha(dest), "n_obs": int(len(s)),
                          "first": str(s.index.min().date()),
                          "last": str(s.index.max().date()),
                          "url": BOE_URL.format(code=code)}
    p(f"    {code:9s} {len(s):4d} months {s.index.min().date()} to "
      f"{s.index.max().date()}   {desc[:48]}")

rate_q = pd.DataFrame(rates).resample("QE").mean()
rate_q.index = [f"{d.year}Q{d.quarter}" for d in rate_q.index]
rate_q.index.name = "quarter"
p(f"    quarterly rate panel: {rate_q.shape[0]} quarters x "
  f"{rate_q.shape[1]} series, {rate_q.index[0]} to {rate_q.index[-1]}")
peak = rate_q.IUMABEDR.loc["2022Q1":"2026Q1"]
p(f"    Bank Rate 2020Q4 {rate_q.IUMABEDR['2020Q4']:.2f}%, peak "
  f"{peak.max():.2f}% ({peak.idxmax()}), 2026Q1 "
  f"{rate_q.IUMABEDR['2026Q1']:.2f}%")
p(f"    effective rate on the outstanding stock: 2021Q4 "
  f"{rate_q.CFMHSDE['2021Q4']:.2f}% -> peak {rate_q.CFMHSDE.max():.2f}% "
  f"({rate_q.CFMHSDE.idxmax()}) -> 2026Q1 {rate_q.CFMHSDE['2026Q1']:.2f}%")
out["sources"]["boe_rates"] = {
    "licence": "Bank of England, free for publication with attribution",
    "series": boe_manifest,
    "quarterly_panel_quarters": int(rate_q.shape[0]),
    "bank_rate_2020Q4": round(float(rate_q.IUMABEDR["2020Q4"]), 3),
    "bank_rate_peak": round(float(peak.max()), 3),
    "bank_rate_peak_quarter": str(peak.idxmax()),
    "effective_stock_rate_2021Q4": round(float(rate_q.CFMHSDE["2021Q4"]), 3),
    "effective_stock_rate_peak": round(float(rate_q.CFMHSDE.max()), 3),
    "effective_stock_rate_peak_quarter": str(rate_q.CFMHSDE.idxmax()),
    "effective_stock_rate_2026Q1": round(float(rate_q.CFMHSDE["2026Q1"]), 3),
}

# --------------------------------------------------- B. court throughput
p("\n[B] HMCTS / MoJ mortgage possession timeliness (ODS sheet Data_3)")
ods = RAW / "moj_possession_tables_2026q1.ods"
tl = moj_timeliness(ods)
keep = [c for c in tl.columns if c.startswith(("Mean", "Med"))
        or c in ("Order", "Warrant", "Poss")]
tl = tl[keep]
p(f"    Data_3 quarterly rows {len(tl)}, {tl.index[0]} to {tl.index[-1]}")
p(f"    columns: {list(tl.columns)}")
for q in ("2009Q2", "2019Q4", "2023Q2", "2024Q2", "2025Q4", "2026Q1"):
    if q in tl.index:
        p(f"      {q}: mean weeks claim->order "
          f"{tl.loc[q, 'MeanTime_Order']:.1f}, claim->warrant "
          f"{tl.loc[q, 'MeanTime_Warrant']:.1f}, claim->possession "
          f"{tl.loc[q, 'MeanTime_Poss']:.1f}")
out["sources"]["moj_timeliness"] = {
    "file": ods.name, "sheet": "Data_3",
    "licence": "Open Government Licence v3",
    "quarters": int(len(tl)), "first": tl.index[0], "last": tl.index[-1],
    "mean_weeks_claim_to_possession": {
        q: round(float(tl.loc[q, "MeanTime_Poss"]), 1)
        for q in ("2009Q2", "2019Q4", "2023Q2", "2024Q2", "2025Q4", "2026Q1")
        if q in tl.index},
    "mean_weeks_claim_to_order": {
        q: round(float(tl.loc[q, "MeanTime_Order"]), 1)
        for q in ("2009Q2", "2019Q4", "2023Q2", "2024Q2", "2025Q4", "2026Q1")
        if q in tl.index},
}

# ---------------------------------------------------------------- C. IMD 2019
p("\n[C] English IMD 2019, local authority district summaries")
imd_path = (SHARED / "deprivation"
            / "File_10_IoD2019_Local_Authority_District_Summaries_lower_tier"
              ".xlsx")
imd = pd.read_excel(imd_path, sheet_name="IMD")
imd.columns = [c.strip() for c in imd.columns]
imd = imd.rename(columns={
    "Local Authority District code (2019)": "code_2019",
    "Local Authority District name (2019)": "name_2019",
    "IMD - Average score": "imd_average_score",
    "IMD - Rank of average score": "imd_rank_of_average_score",
    "IMD - Proportion of LSOAs in most deprived 10% nationally":
        "imd_prop_lsoa_most_deprived_decile"})
imd["code"] = imd.code_2019.map(harmonise)
p(f"    IMD 2019 rows {len(imd)}, distinct harmonised codes "
  f"{imd.code.nunique()}")

ts_h = pd.read_csv(PROC / "ts054_ltla_harmonised.csv")
# Weights are Census 2021 households keyed on the SOURCE code, taken from the
# unaggregated TS054 file, which is on 2021 boundaries and therefore carries
# every predecessor of the 2023 reorganisation. Source codes retired before
# 2021 (the 2019 Dorset and Suffolk, 2020 Buckinghamshire and 2021
# Northamptonshire mergers) have no 2021 household count, so those groups fall
# back to an unweighted mean and the fallback is counted rather than hidden.
_ts_raw = pd.read_csv(RAW / "census2021-ts054" / "census2021-ts054-ltla.csv")
W_SRC = pd.Series(
    _ts_raw["Tenure of household: Total: All households"].values,
    index=_ts_raw["geography code"].values)
_equal_weight_groups = {"count": 0, "codes": []}


def agg_weighted(frame, srccol, cols, tag=""):
    """Harmonise `frame` to the target codes, household-weighting means."""
    recs = []
    for code, d in frame.groupby("code", sort=True):
        ww = d[srccol].map(W_SRC)
        if len(d) > 1 and (ww.isna().any() or float(ww.sum()) <= 0):
            _equal_weight_groups["count"] += 1
            _equal_weight_groups["codes"].append(f"{tag}{code}")
            ww = pd.Series(np.ones(len(d)), index=d.index)
        elif len(d) == 1:
            ww = pd.Series(np.ones(len(d)), index=d.index)
        rec = {"code": code, "n_source_districts": len(d)}
        for c in cols:
            rec[c] = float(np.average(d[c].to_numpy(),
                                      weights=ww.to_numpy(dtype=float)))
        recs.append(rec)
    return pd.DataFrame(recs)


imd_h = agg_weighted(imd, "code_2019",
                     ["imd_average_score",
                      "imd_prop_lsoa_most_deprived_decile"], tag="imd:")
p(f"    aggregated to {len(imd_h)} harmonised English authorities "
  f"(household-weighted where a successor absorbs several districts; "
  f"{_equal_weight_groups['count']} group(s) fell back to an unweighted mean "
  f"because the predecessors pre-date the 2021 census boundaries)")
p(f"    multi-district successors: "
  f"{int((imd_h.n_source_districts > 1).sum())}")
p(f"    IMD average score range {imd_h.imd_average_score.min():.1f} to "
  f"{imd_h.imd_average_score.max():.1f}")
out["sources"]["imd_2019"] = {
    "file": imd_path.name, "licence": "Open Government Licence v3",
    "source_rows": int(len(imd)),
    "harmonised_authorities": int(len(imd_h)),
    "imd_average_score_range": [round(float(imd_h.imd_average_score.min()), 2),
                                round(float(imd_h.imd_average_score.max()), 2)],
    "aggregation": "Census 2021 household-weighted mean across predecessors",
    "multi_district_successors": int((imd_h.n_source_districts > 1).sum()),
}

# ------------------------------------------------------- D. Land Registry
p("\n[D] Land Registry UK HPI and Price Paid, plus ASHE pay")
hpi = pd.read_csv(SHARED / "house_prices" / "UK-HPI-full-file-2026-04.csv",
                  usecols=["Date", "RegionName", "AreaCode", "AveragePrice",
                           "SalesVolume"])
hpi["Date"] = pd.to_datetime(hpi.Date, format="%d/%m/%Y")
hpi["year"] = hpi.Date.dt.year
hpi = hpi[hpi.AreaCode.str[:3].isin(EW_PREFIXES)]
hpi["code"] = hpi.AreaCode.map(harmonise)
hpi_src = (hpi.groupby(["AreaCode", "code", "year"])
              .agg(avg_price=("AveragePrice", "mean"),
                   sales=("SalesVolume", "sum"))
              .reset_index())
hpi_y = pd.concat(
    [agg_weighted(d, "AreaCode", ["avg_price"], tag=f"hpi{y}:").assign(year=y)
     for y, d in hpi_src.groupby("year")], ignore_index=True)
hpi_y = hpi_y.merge(hpi_src.groupby(["code", "year"], as_index=False)
                           .sales.sum(), on=["code", "year"], how="left")
p(f"    UK HPI: {hpi.AreaCode.nunique()} source codes -> "
  f"{hpi_y.code.nunique()} harmonised, {int(hpi_y.year.min())}-"
  f"{int(hpi_y.year.max())}")

ashe = pd.read_csv(SHARED / "earnings"
                   / "ashe_resident_median_annual_pay_la_2012_2025.csv",
                   usecols=["DATE", "GEOGRAPHY_CODE", "OBS_VALUE"])
ashe = ashe.rename(columns={"DATE": "year", "GEOGRAPHY_CODE": "code_src",
                            "OBS_VALUE": "median_pay"})
ashe = ashe[ashe.code_src.str[:3].isin(EW_PREFIXES)].copy()
ashe["code"] = ashe.code_src.map(harmonise)
ashe_h = pd.concat(
    [agg_weighted(d, "code_src", ["median_pay"], tag=f"ashe{y}:")
     .assign(year=y) for y, d in ashe.groupby("year")],
    ignore_index=True)[["code", "year", "median_pay"]]
p(f"    ASHE: {ashe.code_src.nunique()} source codes -> "
  f"{ashe_h.code.nunique()} harmonised, {int(ashe_h.year.min())}-"
  f"{int(ashe_h.year.max())}")

lev = hpi_y.merge(ashe_h, on=["code", "year"], how="inner")
lev["price_to_income"] = lev.avg_price / lev.median_pay
p(f"    price-to-income panel: {len(lev):,} authority-years, "
  f"{lev.code.nunique()} authorities")
for y in (2012, 2019, 2023, 2025):
    sub = lev[lev.year == y]
    if len(sub):
        p(f"      {y}: median {sub.price_to_income.median():.2f}, "
          f"IQR {sub.price_to_income.quantile(0.25):.2f}-"
          f"{sub.price_to_income.quantile(0.75):.2f}, range "
          f"{sub.price_to_income.min():.2f}-{sub.price_to_income.max():.2f}")

# Price Paid 2025 as an independent check on the index level.
#
# MEASURED DATA FAULT, recorded rather than worked around silently: the shared
# copy at 02-datasets/data/raw/house_prices/pp-2025.csv is truncated. It stops
# at exactly 37,748,736 bytes (36 MiB) in the middle of a quoted field, holding
# 216,861 complete records. The authoritative file has 907,694. Using the
# shared copy would have thrown away 76 per cent of 2025 transactions and
# skewed the geography, because the file is ordered by transaction identifier
# rather than randomly. UK16 therefore downloads its own copy.
PP_URL = ("http://prod.publicdata.landregistry.gov.uk.s3-website-eu-west-1"
          ".amazonaws.com/pp-2025.csv")
pp_path = RAW / "landregistry" / "pp-2025.csv"
if not pp_path.exists():
    pp_path.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(PP_URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=600) as r, \
            open(pp_path, "wb") as fh:
        while True:
            chunk = r.read(1 << 20)
            if not chunk:
                break
            fh.write(chunk)
shared_pp = SHARED / "house_prices" / "pp-2025.csv"
shared_bytes = shared_pp.stat().st_size if shared_pp.exists() else 0
#   field 1 price, field 2 date of transfer, field 12 district
pp = pd.read_csv(pp_path, header=None, usecols=[1, 2, 12],
                 names=["price", "date", "district"],
                 dtype={"price": float, "date": str, "district": str})
p(f"    Price Paid 2025 authoritative file: {pp_path.stat().st_size:,} bytes, "
  f"{len(pp):,} transactions")
p(f"    shared copy at 02-datasets is TRUNCATED: {shared_bytes:,} bytes, "
  f"{100 * shared_bytes / pp_path.stat().st_size:.1f}% of the real file; not "
  f"used")
pp_med = pp.groupby("district")["price"].agg(["median", "size"]).reset_index()
name_to_code = (ts_h.assign(nm=ts_h.name.str.upper())
                    .set_index("nm").code.to_dict())
pp_med["code"] = pp_med.district.str.upper().map(name_to_code)
chk = (pp_med.dropna(subset=["code"])
             .merge(hpi_y[hpi_y.year == 2025], on="code", how="inner"))
rho = float(chk["median"].corr(chk.avg_price, method="spearman"))
ratio = float((chk["median"] / chk.avg_price).median())
p(f"    Price Paid 2025: {len(pp):,} transactions, {len(pp_med)} districts; "
  f"{len(chk)} join to the harmonised set by name")
p(f"    check against the index: Spearman {rho:.3f}, median ratio of raw "
  f"median price to index average price {ratio:.3f}")
out["sources"]["land_registry"] = {
    "hpi_file": "UK-HPI-full-file-2026-04.csv",
    "price_paid_file": "pp-2025.csv",
    "ashe_file": "ashe_resident_median_annual_pay_la_2012_2025.csv",
    "licence": "Open Government Licence v3 (HM Land Registry, ONS)",
    "hpi_source_codes": int(hpi.AreaCode.nunique()),
    "hpi_harmonised_codes": int(hpi_y.code.nunique()),
    "price_to_income_authority_years": int(len(lev)),
    "price_to_income_2025_median": round(
        float(lev.loc[lev.year == 2025, "price_to_income"].median()), 3),
    "price_to_income_2025_range": [
        round(float(lev.loc[lev.year == 2025, "price_to_income"].min()), 3),
        round(float(lev.loc[lev.year == 2025, "price_to_income"].max()), 3)],
    "price_paid_transactions_2025": int(len(pp)),
    "price_paid_url": PP_URL,
    "price_paid_bytes": int(pp_path.stat().st_size),
    "price_paid_sha256": sha(pp_path),
    "price_paid_districts_joined": int(len(chk)),
    "price_paid_vs_index_spearman": round(rho, 4),
    "price_paid_vs_index_median_ratio": round(ratio, 4),
    "shared_copy_truncated": {
        "path": str(shared_pp),
        "bytes": int(shared_bytes),
        "authoritative_bytes": int(pp_path.stat().st_size),
        "pct_of_authoritative": round(
            100 * shared_bytes / pp_path.stat().st_size, 1),
        "note": "the 02-datasets copy stops mid-record at 36 MiB and holds "
                "216,861 of 907,694 transactions; UK16 downloaded its own",
    },
}

# ------------------------------------------------------------- assemble
p("\n[E] Assemble the authority-level covariate table")
cov = (ts_h[["code", "name", "households", "mortgaged_share",
             "outright_share"]]
       .merge(imd_h, on="code", how="left")
       .merge(lev[lev.year == 2025][["code", "avg_price", "median_pay",
                                     "price_to_income"]],
              on="code", how="left"))
cov = cov.rename(columns={"avg_price": "avg_price_2025",
                          "median_pay": "median_pay_2025",
                          "price_to_income": "price_to_income_2025"})
cov["leverage_exposure"] = cov.mortgaged_share * cov.price_to_income_2025
n_full = int(cov.dropna(subset=["imd_average_score", "price_to_income_2025"])
                .shape[0])
p(f"    {len(cov)} authorities; {n_full} with both IMD and price-to-income "
  f"(the shortfall is Wales, which IMD 2019 does not cover)")
miss_imd = cov[cov.imd_average_score.isna()]
p(f"    without IMD: {len(miss_imd)} authorities, all Welsh: "
  f"{bool((miss_imd.code.str[:3] == 'W06').all())}")
cov.to_csv(PROC / "la_covariates.csv", index=False)
rate_q.to_csv(PROC / "rates_quarterly.csv")
tl.to_csv(PROC / "court_timeliness_quarterly.csv")
p(f"    written: {PROC / 'la_covariates.csv'}, "
  f"{PROC / 'rates_quarterly.csv'}, "
  f"{PROC / 'court_timeliness_quarterly.csv'}")

out["harmonisation_fallbacks"] = {
    "groups_using_an_unweighted_mean": _equal_weight_groups["count"],
    "reason": "predecessor codes retired before the 2021 census boundaries "
              "have no Census 2021 household weight",
    "examples": sorted(set(_equal_weight_groups["codes"]))[:12],
}
out["covariate_table"] = {
    "authorities": int(len(cov)),
    "with_imd_and_price_to_income": n_full,
    "missing_imd_all_welsh": bool((miss_imd.code.str[:3] == "W06").all()),
    "leverage_exposure_range": [
        round(float(cov.leverage_exposure.min()), 4),
        round(float(cov.leverage_exposure.max()), 4)],
    "columns": list(cov.columns),
}

with open(RESULTS / "covariates.json", "w") as fh:
    json.dump(out, fh, indent=2)
p(f"\nwritten: {RESULTS / 'covariates.json'}")
p("=" * 78)
