"""UK27 / SUS-3 step 02: harmonised per-overflow panel, 2021-2025.

Reads the Environment Agency EDM storm-overflow annual returns as downloaded
(data/raw/EDM_YYYY_.../ *all water and sewerage companies.xlsx) and emits one
tidy row per overflow per year with the fields the analysis needs.

2020 is deliberately excluded from the panel: it carries no Outlet Discharge
NGR column, so it cannot be geolocated, and mean monitor uptime is 32%.

Column names drift across vintages (Cycle 2 vs Cycle 3 waterbody IDs, duration
in bare hours 2021-2023 vs hh:mm:ss 2024-2025, Unique ID absent before 2023,
'All WaSC' combined sheet only in 2025), so columns are matched by substring
rather than position. Counts are checked against results/stage0.json.

Output: data/processed/edm_panel.csv.gz and results/panel_build.json.
Deterministic, SEED=0, no network.
"""
import glob
import json
import math
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from osgb import ngr_to_en  # noqa: E402

SEED = 0
np.random.seed(SEED)

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROC = ROOT / "data" / "processed"
RESULTS = ROOT / "results"
PROC.mkdir(parents=True, exist_ok=True)
RESULTS.mkdir(exist_ok=True)

YEARS = [2021, 2022, 2023, 2024, 2025]


def parse_spill_count(v):
    try:
        f = float(v)
        return np.nan if math.isnan(f) else f
    except (TypeError, ValueError):
        return np.nan


def parse_duration_hours(v):
    """Total Duration cell -> hours. 'hh:mm:ss', 'N days, hh:mm:ss', bare hours."""
    if v is None:
        return np.nan
    if isinstance(v, (int, float)):
        return float(v)
    s = str(v).strip()
    if s == "" or s.lower() in {"n/a", "na", "not applicable", "nan"}:
        return np.nan
    days = 0.0
    m = re.match(r"^\s*(\d+)\s*days?,\s*(.*)$", s, re.IGNORECASE)
    if m:
        days = float(m.group(1))
        s = m.group(2).strip()
    if ":" in s:
        p = s.split(":")
        try:
            hh = float(p[0]) if p[0] else 0.0
            mm = float(p[1]) if len(p) > 1 and p[1] else 0.0
            ss = float(p[2]) if len(p) > 2 and p[2] else 0.0
            return days * 24 + hh + mm / 60 + ss / 3600
        except ValueError:
            return np.nan
    try:
        return days * 24 + float(s)
    except ValueError:
        return np.nan


def _match(cols, *needles, avoid=()):
    for i, c in enumerate(cols):
        cl = str(c).lower()
        if all(n in cl for n in needles) and not any(a in cl for a in avoid):
            return i
    return None


COLMAP = [
    ("unique_id", (("unique id",), {"avoid": ("old format",)})),
    ("wasc", (("water company",), {})),
    ("site", (("site name",), {})),
    ("permit", (("ea permit",), {})),
    ("asset_type", (("storm discharge asset type",), {})),
    ("ngr", (("ngr",), {})),
    ("wfd_id", (("wfd waterbody id",), {})),
    ("catchment", (("catchment",), {})),
    ("receiving_water", (("receiving water",), {})),
    ("shellfish_water", (("shellfish",), {})),
    ("bathing_water", (("bathing",), {})),
    ("treatment", (("treatment method",), {})),
    ("duration_raw", (("total duration",), {})),
    ("spill_count_raw", (("counted spill",), {})),
    ("lta_spill_raw", (("long-term average spill",), {})),
    ("data_start_raw", (("data start",), {})),
    ("pct_operational_raw", (("% of reporting period",), {})),
]


def read_sheet(df_raw):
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

    def col(idx):
        return body[idx] if idx is not None else pd.Series([np.nan] * len(body))

    data = {}
    for name, (needles, kw) in COLMAP:
        data[name] = col(_match(cols, *needles, **kw))
    out = pd.DataFrame(data)
    out = out[~(out["wasc"].isna() & out["site"].isna())].reset_index(drop=True)
    out = out[out["site"].notna() | out["permit"].notna()].reset_index(drop=True)
    return out


def load_year(year):
    cand = glob.glob(str(RAW / f"EDM_{year}_Storm_Overflow_Annual_Return"
                          / "*all water and sewerage companies.xlsx"))
    if not cand:
        return None
    xl = pd.ExcelFile(cand[0])
    sheets = ["All WaSC"] if "All WaSC" in xl.sheet_names else xl.sheet_names
    frames = []
    for sn in sheets:
        t = read_sheet(xl.parse(sn, header=None, dtype=object))
        if t is not None and len(t):
            frames.append(t)
    if not frames:
        return None
    df = pd.concat(frames, ignore_index=True)
    df["year"] = year
    df["spill_count"] = df["spill_count_raw"].map(parse_spill_count)
    df["duration_hours"] = df["duration_raw"].map(parse_duration_hours)
    df["lta_spill_count"] = pd.to_numeric(df["lta_spill_raw"], errors="coerce")
    df["data_start_year"] = pd.to_numeric(df["data_start_raw"], errors="coerce")
    df["pct_operational"] = pd.to_numeric(df["pct_operational_raw"], errors="coerce")
    en = df["ngr"].map(ngr_to_en)
    df["easting"] = [e[0] if isinstance(e, tuple) else np.nan for e in en]
    df["northing"] = [e[1] if isinstance(e, tuple) else np.nan for e in en]
    for c in ("wasc", "site", "permit", "catchment", "receiving_water",
              "asset_type", "bathing_water", "shellfish_water", "treatment",
              "unique_id", "wfd_id"):
        df[c] = df[c].astype(object).map(lambda v: np.nan if v is None else str(v).strip()
                                         if not (isinstance(v, float) and math.isnan(v)) else np.nan)
    return df.drop(columns=[c for c in df.columns if c.endswith("_raw")])


def is_populated(v):
    if v is None:
        return False
    s = str(v).strip().lower()
    return s not in {"", "nan", "not applicable", "n/a", "na", "none", "0"}


def main():
    print("=" * 78)
    print("UK27 / SUS-3  step 02  harmonised per-overflow panel 2021-2025")
    print("=" * 78)
    frames, summary = [], {}
    for y in YEARS:
        df = load_year(y)
        if df is None:
            print(f"[{y}] no file")
            continue
        n = len(df)
        n_geo = int(df["easting"].notna().sum())
        n_sc = int(df["spill_count"].notna().sum())
        summary[y] = {
            "n_rows": n,
            "n_geolocated": n_geo,
            "ngr_parse_rate": round(n_geo / n, 4),
            "n_spill_count": n_sc,
            "total_spills": int(np.nansum(df["spill_count"])),
            "total_duration_hours": round(float(np.nansum(df["duration_hours"])), 1),
            "n_routine_20plus": int((df["spill_count"] >= 20).sum()),
            "n_high_40plus": int((df["spill_count"] >= 40).sum()),
            "mean_pct_operational": round(float(np.nanmean(df["pct_operational"])), 2),
            "n_unique_id": int(df["unique_id"].notna().sum()),
            "n_bathing_flagged": int(df["bathing_water"].map(is_populated).sum()),
            "n_catchments": int(df["catchment"].nunique()),
            "n_wasc": int(df["wasc"].nunique()),
        }
        print(f"[{y}] rows={n:,} geo={n_geo:,} ({n_geo/n:.1%}) spills={summary[y]['total_spills']:,} "
              f"hours={summary[y]['total_duration_hours']:,.0f} routine={summary[y]['n_routine_20plus']:,} "
              f"uptime={summary[y]['mean_pct_operational']:.1f}% catchments={summary[y]['n_catchments']:,}")
        frames.append(df)

    panel = pd.concat(frames, ignore_index=True)
    out = PROC / "edm_panel.csv.gz"
    panel.to_csv(out, index=False, compression="gzip")
    print(f"\npanel rows={len(panel):,}  ->  {out}  ({out.stat().st_size:,} bytes)")

    # reconciliation against Stage-0
    recon = {}
    s0p = RESULTS / "stage0.json"
    if s0p.exists():
        s0 = json.loads(s0p.read_text())
        for y in YEARS:
            a = s0["per_year"].get(str(y)) or s0["per_year"].get(y)
            if not a:
                continue
            recon[y] = {
                "stage0_rows": a["n_overflows"], "panel_rows": summary[y]["n_rows"],
                "rows_match": a["n_overflows"] == summary[y]["n_rows"],
                "stage0_geo": a["n_geolocated_rows"], "panel_geo": summary[y]["n_geolocated"],
                "geo_match": a["n_geolocated_rows"] == summary[y]["n_geolocated"],
            }
        print("\nreconciliation vs Stage-0:")
        for y, r in recon.items():
            print(f"  {y}: rows {r['stage0_rows']:,}=={r['panel_rows']:,} {r['rows_match']}   "
                  f"geo {r['stage0_geo']:,}=={r['panel_geo']:,} {r['geo_match']}")

    # duplicate diagnostics on the analysis years
    dup = {}
    for y in (2024, 2025):
        d = panel[panel["year"] == y]
        dup[y] = {
            "n_rows": len(d),
            "n_distinct_unique_id": int(d["unique_id"].nunique()),
            "n_distinct_permit": int(d["permit"].nunique()),
            "n_distinct_ngr": int(d["ngr"].nunique()),
            "unique_id_is_key": bool(d["unique_id"].nunique() == len(d)),
        }
    print("\nkey diagnostics:", json.dumps(dup, indent=2))

    with open(RESULTS / "panel_build.json", "w") as f:
        json.dump({"per_year": summary, "reconciliation_vs_stage0": recon,
                   "key_diagnostics": dup, "seed": SEED}, f, indent=2)
    print(f"wrote {RESULTS / 'panel_build.json'}")


if __name__ == "__main__":
    main()
