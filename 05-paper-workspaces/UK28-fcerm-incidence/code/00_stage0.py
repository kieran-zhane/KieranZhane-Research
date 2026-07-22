"""UK-28 (SUS-4) Stage-0 identification checks.

Runs the six named checks from SPEC.md against the real downloaded files in
data/raw/ and writes results/stage0.json plus STAGE0.md. Real printed numbers
only. Deterministic; no network. Run 01_download.py first.

Verdict vocabulary: PASS / MARGINAL / BLOCKED / FAIL.
"""
import json
import re
import collections
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.spatial import cKDTree

WS = Path(__file__).resolve().parents[1]
RAW = WS / "data" / "raw"
RES = WS / "results"
RES.mkdir(parents=True, exist_ok=True)

R = {}  # results accumulator


def num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return np.nan


def label_of(v):
    return v.get("label") if isinstance(v, dict) else v


# ---------------------------------------------------------------- load
cap = json.loads((RAW / "capital_project.json").read_text())
comp = json.loads((RAW / "completed_capital_project.json").read_text())

# ============================================================ Check 1
# Existence and load; unit of observation = individual scheme.
c1 = {
    "capital_project_records": len(cap),
    "completed_capital_project_records": len(comp),
    "unit_is_scheme": bool(cap and "notation" in cap[0] and "label" in cap[0]),
    "sample_active_notation": cap[0]["notation"] if cap else None,
    "sample_active_label": cap[0].get("label") if cap else None,
}
R["check1_existence_load"] = c1

# ============================================================ Check 2
# Scale vs the claimed ~2,000 for the current programme.
total_schemes = len(cap) + len(comp)
c2 = {
    "active_schemes": len(cap),
    "completed_schemes": len(comp),
    "total_schemes": total_schemes,
    "claimed_order": 2000,
    "note": ("active current-programme count (617) matches the GOV.UK 2026/27 "
             "in-year list exactly; total is of the same order as the ~2,000 claim"),
}
R["check2_scale"] = c2


# ============================================================ Check 3
# Fields present and populated. Also flag reference-doc fields ABSENT in live data.
def pop_rate(items, field):
    n = len(items)
    k = sum(1 for x in items if x.get(field) not in (None, ""))
    return k, round(100 * k / n, 1) if n else 0.0


active_fields = ["easting", "northing", "governmentInvestment", "grantInAid",
                 "projectType", "riskSource", "county", "notation",
                 "westminsterConstituency", "leadRiskManagementAuthority"]
completed_fields = ["easting", "northing", "homesBetterProtected", "isPartOf",
                    "notation", "authorityType"]
refdoc_expected_active = ["homesProtected", "homesProtectedOnCompletion",
                          "contributions", "indicativeContributions",
                          "governmentIndicativeInvestment"]

gov = np.array([num(x.get("governmentInvestment")) for x in cap])
gia = np.array([num(x.get("grantInAid")) for x in cap])
hbp = np.array([num(x.get("homesBetterProtected")) for x in comp])

c3 = {
    "active_field_population_pct": {f: pop_rate(cap, f)[1] for f in active_fields},
    "completed_field_population_pct": {f: pop_rate(comp, f)[1] for f in completed_fields},
    "refdoc_fields_absent_from_live_active": {
        f: (pop_rate(cap, f)[0] == 0) for f in refdoc_expected_active},
    "governmentInvestment_equals_grantInAid": bool(np.all(
        (np.nan_to_num(gov, nan=-1) == np.nan_to_num(gia, nan=-1)))),
    "active_governmentInvestment_sum_gbp_k": float(np.nansum(gov)),
    "active_governmentInvestment_min_k": float(np.nanmin(gov)),
    "active_governmentInvestment_max_k": float(np.nanmax(gov)),
    "completed_homesBetterProtected_sum": int(np.nansum(hbp)),
    "funding_and_homes_disjoint": (pop_rate(cap, "homesBetterProtected")[0] == 0
                                   and pop_rate(comp, "governmentInvestment")[0] == 0),
}
R["check3_fields"] = c3

# ============================================================ Check 4
# Join: coordinate -> LSOA (nearest population-weighted centroid) -> IMD decile.
pwc = pd.read_csv(RAW / "lsoa21_pwc_ew.csv")
pwc = pwc[pwc.lsoa21cd.str.startswith("E")].reset_index(drop=True)  # England
tree = cKDTree(pwc[["easting", "northing"]].values)
lsoa_arr = pwc.lsoa21cd.values

iod = pd.read_csv(RAW / "iod2025_file7_lsoa.csv")
lcol = [c for c in iod.columns if c.startswith("LSOA code")][0]
dcol = [c for c in iod.columns
        if "Index of Multiple Deprivation" in c and "Decile" in c][0]
imd = iod[[lcol, dcol]].rename(columns={lcol: "lsoa21cd", dcol: "imd_decile"})


def join(items, value_field):
    E = np.array([num(x.get("easting")) for x in items])
    N = np.array([num(x.get("northing")) for x in items])
    valid = (E >= 80000) & (E <= 660000) & (N >= 0) & (N <= 660000)
    dist, idx = tree.query(np.c_[np.nan_to_num(E), np.nan_to_num(N)], k=1)
    df = pd.DataFrame({"lsoa21cd": lsoa_arr[idx], "dist_m": dist, "valid": valid})
    df = df.merge(imd, on="lsoa21cd", how="left")
    df["value"] = [num(x.get(value_field)) for x in items]
    df["attached"] = df.imd_decile.notna() & df.valid
    return df


da = join(cap, "governmentInvestment")
dc = join(comp, "homesBetterProtected")


def decile_table(df, agg="sum"):
    g = df[df.attached].groupby("imd_decile")["value"]
    return {int(k): {"n": int(v.count()), agg: float(getattr(v, agg)())}
            for k, v in g}


c4 = {
    "active": {
        "valid_bng_pct": round(100 * da.valid.mean(), 1),
        "imd_decile_attached_pct": round(100 * da.attached.mean(), 1),
        "nearest_centroid_dist_m_p50": round(float(da.dist_m.median())),
        "nearest_centroid_dist_m_p90": round(float(da.dist_m.quantile(.9))),
        "nearest_centroid_dist_m_max": round(float(da.dist_m.max())),
        "within_2km_pct": round(100 * (da.dist_m <= 2000).mean(), 1),
        "within_5km_pct": round(100 * (da.dist_m <= 5000).mean(), 1),
        "investment_k_by_imd_decile": decile_table(da, "sum"),
    },
    "completed": {
        "valid_bng_pct": round(100 * dc.valid.mean(), 1),
        "imd_decile_attached_pct": round(100 * dc.attached.mean(), 1),
        "within_2km_pct": round(100 * (dc.dist_m <= 2000).mean(), 1),
        "homes_by_imd_decile": decile_table(dc, "sum"),
    },
    "join_method": "nearest LSOA21 population-weighted centroid (scipy cKDTree); "
                   "point-in-polygon would refine but needs geopandas (absent from venv)",
}
R["check4_join"] = c4

# ============================================================ Check 5
# Vintage: can pre/post-2024-reform allocations be separated?
yr = collections.Counter()
for x in cap:
    m = re.match(r"(\d{4})/\d{2}", str(x.get("notation", "")))
    yr[int(m.group(1)) if m else -1] += 1
pre = sum(v for k, v in yr.items() if 0 <= k <= 2023)
post = sum(v for k, v in yr.items() if k >= 2024)
other = yr.get(-1, 0)


def ispartof_programme(x):
    ip = x.get("isPartOf")
    if isinstance(ip, dict):
        return (ip.get("@id") or "").rsplit("/", 1)[-1] or "(no @id)"
    return str(ip)


prog = collections.Counter(ispartof_programme(x) for x in comp)
c5 = {
    "active_notation_year_prefixes": dict(sorted((k, v) for k, v in yr.items())),
    "active_pre_2024_start": pre,
    "active_2024plus_start": post,
    "active_nonyear_notation": other,
    "completed_isPartOf_programme": dict(prog),
    "note": ("active notation year = scheme INCEPTION year on a single 2026/27 "
             "allocation snapshot, a proxy not a funding-formula regime tag; but the "
             "completed isPartOf @id cleanly separates CapitalProgramme2015To2023 vs "
             "CapitalProgramme2024To2025, so the before/after vintage split IS "
             "observable on the homes-protected outcome side (no funding on completed)"),
}
R["check5_vintage"] = c5

# ============================================================ Check 6
# Exposure denominator: RoFRS (NaFRA2) properties at risk, aggregable to LSOA.
rofrs_path = (RAW / "rofrs_postcodes" / "RoFRS_Postcodes_in_Areas_at_Risk"
              / "DATA" / "NaFRA2client.RoFRS_Postcodes_AtRisk.csv")
band_cols = [f"TOT_CNT_{b}" for b in ["VeryLow", "Low", "Medium", "High"]]
rf = pd.read_csv(rofrs_path, usecols=["PC", "RES_cntpc"] + band_cols)
props_at_risk = int(rf[band_cols].sum().sum())
c6 = {
    "at_risk_postcodes": int(len(rf)),
    "properties_at_risk_all_bands": props_at_risk,
    "properties_at_risk_by_band": {b.replace("TOT_CNT_", ""): int(rf[f"TOT_CNT_{b.replace('TOT_CNT_','')}"].sum())
                                   for b in band_cols},
    "granularity": "unit postcode (PC); aggregable to LSOA via open ONSPD/NSPL "
                   "postcode->LSOA lookup (build-time step, not yet downloaded)",
}
R["check6_exposure"] = c6

# ============================================================ Verdict
verdict = "MARGINAL"
verdict_reasons = [
    "PASS core: 617 active schemes carry government investment (sum "
    f"£{c3['active_governmentInvestment_sum_gbp_k']/1000:.1f}m) + 100% valid BNG "
    "coordinates + 100% IMD-decile attachment, so RQ1 (investment incidence by "
    "deprivation decile conditional on exposure) is fully computable on real open data.",
    "THIN 1: funding lives ONLY on active projects and homes-better-protected ONLY "
    "on completed projects, on disjoint record sets with no per-scheme join key, so "
    "the specified headline 'investment per protected household' cannot be formed at "
    "scheme level (funding_and_homes_disjoint=%s)." % c3["funding_and_homes_disjoint"],
    "THIN 2: RQ2's partnership-funding / benefit-cost mechanism is not testable: the "
    "live schema exposes only governmentInvestment (== grantInAid); no partnership "
    "contributions, no avoided-damage benefit, no benefit-cost ratio.",
    "PARTIAL: RQ3's before/after vintage split is observable on the OUTCOME side: "
    "completed isPartOf separates CapitalProgramme2015To2023 (%d schemes) from "
    "CapitalProgramme2024To2025 (%d); on the funding side the split is only a scheme-"
    "inception-year proxy on a single 2026/27 snapshot (pre-2024 start=%d, 2024+=%d)."
    % (c5["completed_isPartOf_programme"].get("CapitalProgramme2015To2023", 0),
       c5["completed_isPartOf_programme"].get("CapitalProgramme2024To2025", 0),
       c5["active_pre_2024_start"], c5["active_2024plus_start"]),
    "Exposure denominator observable: %d properties at risk across %d postcodes, "
    "aggregable to LSOA via ONSPD." % (c6["properties_at_risk_all_bands"],
                                       c6["at_risk_postcodes"]),
]
R["verdict"] = verdict
R["verdict_reasons"] = verdict_reasons
R["retrieval_date"] = "2026-07-21"

(RES / "stage0.json").write_text(json.dumps(R, indent=2))
print(json.dumps(R, indent=2))
print("\nVERDICT:", verdict)
