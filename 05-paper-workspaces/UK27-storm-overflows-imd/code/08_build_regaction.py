"""UK27 / SUS-3 step 08: the regulatory-action panel (REDESIGN build).

Why this file exists. The paper's original headline, the population-weighted
concentration index of spill exposure with respect to deprivation, was
OVERTURNED by its own attack in `05_attack.py`: standardising on rurality,
settlement density, rainfall and water company left CI = -0.0166 with an
interval covering zero. That question is closed and is not retried here.

The redesign moves the outcome from WHERE THE SPILLS ARE to WHO GETS THE FIX.
The Environment Agency's EDM annual return carries, for every overflow, three
administrative fields that the analysis so far has discarded:

    "High Spill Frequency - Operational Review - Single year reason"
    "High Spill Frequency - Operational Review - Long-term average reason"
    "Investigation activity for the reporting period"
    "Improvement activity for the reporting period"
    "EDM Operation - % of reporting period EDM operational"
    "EDM Operation - Reporting % - Primary Reason <90%"

The first two encode the regulator's OWN definition of which assets are
high-spilling and therefore under an obligation to be reviewed. The next two
encode what the operator says it did about it. That pairing gives a risk set
defined by the regulator and an outcome that is an allocation decision by the
operator, which is a different estimand from spill exposure and is exposed to a
different confound structure.

Crucially, the confounds that destroyed the first design can now be held fixed
BY CONSTRUCTION rather than adjusted for after the fact, because the comparison
is between ASSETS rather than between places:

    water company        exact stratum (the operator makes the decision)
    settlement type      exact stratum (ONS Rural-Urban Classification)
    spill severity       exact stratum (band of counted spills, the trigger)
    catchment            exact stratum in the attack (WFD waterbody)

Rainfall and catchment hydrology enter the allocation decision only through how
much the asset spills, and that is precisely what the severity stratum holds
fixed. Nothing here is standardised by regression on a nuisance model.

This script only BUILDS. It computes no statistic that bears on the research
question. The statistic is named in `09_headline_alloc.py` and attacked in
`10_attack_alloc.py`, both of whose docstrings were written before either was
run.

Deprivation of the population an overflow serves is measured as the
population-weighted mean IMD 2019 score of the English LSOAs whose
population-weighted centroid lies within 5 km of the outlet. That is the
"who lives around this outlet" measure. It is used instead of the host LSOA's
own IMD because Finding 10 of the first design showed host-LSOA attribution is
unstable for outlets near boundaries, estuaries and the coast; the host-LSOA
score is carried alongside as a robustness handle.

Inputs : data/raw/EDM_{2024,2025}_Storm_Overflow_Annual_Return/*all water and
         sewerage companies.xlsx, data/processed/overflow_lsoa.csv.gz,
         data/processed/lsoa_panel.csv.gz
Outputs: data/processed/regaction_panel.csv.gz, results/regaction_build.json
Deterministic, SEED=0, no network.
"""
import glob
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.spatial import cKDTree

sys.path.insert(0, str(Path(__file__).resolve().parent))
from osgb import ngr_to_en  # noqa: E402

SEED = 0
np.random.seed(SEED)

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROC = ROOT / "data" / "processed"
RESULTS = ROOT / "results"
YEARS = [2024, 2025]
RADIUS_M = 5000.0

# Category vocabulary of the EDM return, verified against the 2024 and 2025
# files. Multi-label cells are comma separated.
NO_IMPROVEMENT = "no improvement action in reporting period"
NO_INVESTIGATION = "no investigation activity in reporting period"
NOT_MET = "high spill threshold not met"
# Statutory drivers: the Storm Overflows Discharge Reduction Plan (Env Act),
# the Urban Waste Water Treatment Regulations, and the bathing / shellfish
# water designations. These are the prioritisation rules written into policy.
STATUTORY_TOKENS = ("env act", "sodrp", "uwwtr", "bathing water", "shellfish")
OPERATIONAL_TOKEN = "operational"


def _match(cols, *needles, avoid=()):
    for i, c in enumerate(cols):
        cl = str(c).replace("\n", " ").lower()
        if all(n in cl for n in needles) and not any(a in cl for a in avoid):
            return i
    return None


REG_COLMAP = [
    ("unique_id", (("unique id",), {"avoid": ("old format",)})),
    ("wasc", (("water company",), {})),
    ("site", (("site name",), {})),
    ("permit", (("ea permit",), {})),
    ("ngr", (("ngr",), {})),
    ("asset_type", (("storm discharge asset type",), {})),
    ("catchment", (("catchment",), {})),
    ("bathing_water", (("bathing water",), {"avoid": ("improvement", "investigation")})),
    ("shellfish_water", (("shellfish",), {"avoid": ("improvement", "investigation")})),
    ("spill_count_raw", (("counted spill",), {})),
    ("lta_spill_raw", (("long-term average spill",), {})),
    ("data_start_raw", (("data start",), {})),
    ("pct_operational_raw", (("% of reporting period",), {})),
    ("edm_reason_lt90", (("primary reason",), {})),
    ("edm_action", (("action taken",), {})),
    ("hsf_single", (("high spill frequency", "single year"), {})),
    ("hsf_lta", (("high spill frequency", "long-term average reason"), {})),
    ("investigation", (("investigation activity",), {})),
    ("improvement", (("improvement activity",), {})),
]


def read_year(year):
    cand = glob.glob(str(RAW / f"EDM_{year}_Storm_Overflow_Annual_Return"
                          / "*all water and sewerage companies.xlsx"))
    if not cand:
        return None
    xl = pd.ExcelFile(cand[0])
    sheets = ["All WaSC"] if "All WaSC" in xl.sheet_names else xl.sheet_names
    frames = []
    for sn in sheets:
        d = xl.parse(sn, header=None, dtype=object)
        hdr = None
        for r in range(min(12, len(d))):
            vals = [str(x) for x in d.iloc[r].tolist()]
            if any("total duration" in v.lower() for v in vals):
                hdr = r
                break
        if hdr is None:
            continue
        cols = [str(x) for x in d.iloc[hdr].tolist()]
        body = d.iloc[hdr + 1:].reset_index(drop=True)
        body.columns = range(body.shape[1])

        def col(i):
            return body[i] if i is not None else pd.Series([np.nan] * len(body))

        t = pd.DataFrame({name: col(_match(cols, *nd, **kw))
                          for name, (nd, kw) in REG_COLMAP})
        t = t[t["wasc"].notna() & (t["site"].notna() | t["permit"].notna())]
        frames.append(t.reset_index(drop=True))
    df = pd.concat(frames, ignore_index=True)
    df["year"] = year
    df["spill_count"] = pd.to_numeric(df["spill_count_raw"], errors="coerce")
    df["lta_spill_count"] = pd.to_numeric(df["lta_spill_raw"], errors="coerce")
    df["data_start_year"] = pd.to_numeric(df["data_start_raw"], errors="coerce")
    df["pct_operational"] = pd.to_numeric(df["pct_operational_raw"], errors="coerce")
    en = df["ngr"].map(ngr_to_en)
    df["easting"] = [e[0] if isinstance(e, tuple) else np.nan for e in en]
    df["northing"] = [e[1] if isinstance(e, tuple) else np.nan for e in en]
    for c in ("unique_id", "wasc", "site", "permit", "asset_type", "catchment",
              "bathing_water", "shellfish_water", "edm_reason_lt90", "edm_action",
              "hsf_single", "hsf_lta", "investigation", "improvement"):
        df[c] = df[c].map(lambda v: "" if v is None or (isinstance(v, float) and np.isnan(v))
                          else str(v).strip())
    return df.drop(columns=[c for c in df.columns if c.endswith("_raw")])


def lc(s):
    return s.astype(str).str.strip().str.lower()


def designated(s):
    """True where a bathing / shellfish water designation cell is populated."""
    v = lc(s)
    return ~v.isin(["", "nan", "not applicable", "n/a", "na", "none", "0", "-"])


def has_any(cell, no_token):
    """Any activity reported at all (cell populated and not the 'none' label)."""
    v = str(cell).strip().lower()
    if v in ("", "nan", "n/a", "na", "not applicable", "none"):
        return np.nan            # genuinely unreported, not a reported zero
    return 0.0 if v == no_token else 1.0


def has_kind(cell, kind):
    v = str(cell).strip().lower()
    if v in ("", "nan", "n/a", "na", "not applicable", "none"):
        return np.nan
    if kind == "statutory":
        return 1.0 if any(t in v for t in STATUTORY_TOKENS) else 0.0
    return 1.0 if OPERATIONAL_TOKEN in v else 0.0


def main():
    print("=" * 78)
    print("UK27 / SUS-3  step 08  regulatory-action panel (redesign build)")
    print("=" * 78)
    diag = {"seed": SEED, "radius_m": RADIUS_M, "years": YEARS}

    # ---- LSOA frame for the surrounding-population deprivation measure
    lsoa = pd.read_csv(PROC / "lsoa_panel.csv.gz")
    lsoa = lsoa.dropna(subset=["easting", "northing", "population", "imd_score"])
    lsoa = lsoa[lsoa["population"] > 0].reset_index(drop=True)
    ltree = cKDTree(lsoa[["easting", "northing"]].to_numpy())
    lpop = lsoa["population"].to_numpy(float)
    limd = lsoa["imd_score"].to_numpy(float)
    # single-domain alternatives, so the headline can be shown not to depend on
    # the Living Environment domain of IMD (which itself scores air quality and
    # housing condition and is the domain a referee would call circular)
    ldom = {d: lsoa[d].to_numpy(float)
            for d in ("income_score", "health_score", "living_env_score")}
    print(f"LSOA frame for surroundings: {len(lsoa):,} LSOAs, "
          f"{int(lpop.sum()):,} people")

    # ---- host-LSOA assignment already built in step 03
    host = pd.read_csv(PROC / "overflow_lsoa.csv.gz", low_memory=False)
    host["unique_id"] = host["unique_id"].astype(str).str.strip()
    host = host[["unique_id", "year", "lsoa", "lsoa_source", "lad_code", "lad_name",
                 "imd_score", "imd_rank", "imd_decile", "RUC11CD", "RUC11",
                 "duration_hours", "wfd_id"]].rename(
        columns={"imd_score": "host_imd_score", "imd_rank": "host_imd_rank",
                 "imd_decile": "host_imd_decile"})

    frames, per_year = [], {}
    for y in YEARS:
        df = read_year(y)
        if df is None:
            continue
        n_raw = len(df)
        df = df[df["easting"].notna()].reset_index(drop=True)

        # ---- surrounding population deprivation, within RADIUS_M of the outlet
        pts = df[["easting", "northing"]].to_numpy()
        nb = ltree.query_ball_point(pts, r=RADIUS_M)
        imd5k, pop5k, n5k = [], [], []
        dom5k = {d: [] for d in ldom}
        for b in nb:
            if len(b) == 0:
                imd5k.append(np.nan)
                pop5k.append(0.0)
                n5k.append(0)
                for d in ldom:
                    dom5k[d].append(np.nan)
                continue
            w = lpop[b]
            imd5k.append(float((limd[b] * w).sum() / w.sum()))
            pop5k.append(float(w.sum()))
            n5k.append(len(b))
            for d, arr in ldom.items():
                dom5k[d].append(float((arr[b] * w).sum() / w.sum()))
        df["imd_5k"] = imd5k
        df["pop_5k"] = pop5k
        df["n_lsoa_5k"] = n5k
        for d in ldom:
            df[f"{d}_5k"] = dom5k[d]
        # fallback for outlets with no centroid inside the radius: nearest LSOA
        # alternative radii, so the headline can be shown not to hinge on 5 km
        for alt_r in (2000.0, 10000.0):
            nb_a = ltree.query_ball_point(pts, r=alt_r)
            vals = []
            for b in nb_a:
                if len(b) == 0:
                    vals.append(np.nan)
                    continue
                w = lpop[b]
                vals.append(float((limd[b] * w).sum() / w.sum()))
            df[f"imd_{int(alt_r/1000)}k"] = vals

        d_nn, i_nn = ltree.query(pts, k=1)
        df["dist_nearest_lsoa_m"] = d_nn
        n_fallback = int(df["imd_5k"].isna().sum())
        df["imd_5k_source"] = np.where(df["imd_5k"].isna(), "nearest_lsoa", "pop_weighted_5km")
        df["imd_5k"] = df["imd_5k"].fillna(pd.Series(limd[i_nn], index=df.index))
        for d, arr in ldom.items():
            df[f"{d}_5k"] = df[f"{d}_5k"].fillna(pd.Series(arr[i_nn], index=df.index))
        for k in ("imd_2k", "imd_10k"):
            df[k] = df[k].fillna(pd.Series(limd[i_nn], index=df.index))

        # ---- regulator-defined risk set and the operator's reported response
        df["hsf_lta_trigger"] = (lc(df["hsf_lta"]) != NOT_MET) & (lc(df["hsf_lta"]) != "")
        df["hsf_single_trigger"] = (lc(df["hsf_single"]) != NOT_MET) & (lc(df["hsf_single"]) != "")
        df["any_improvement"] = df["improvement"].map(lambda v: has_any(v, NO_IMPROVEMENT))
        df["any_investigation"] = df["investigation"].map(lambda v: has_any(v, NO_INVESTIGATION))
        for kind in ("statutory", "operational"):
            df[f"imp_{kind}"] = df["improvement"].map(lambda v, k=kind: has_kind(v, k))
            df[f"inv_{kind}"] = df["investigation"].map(lambda v, k=kind: has_kind(v, k))
        df["bathing_designated"] = designated(df["bathing_water"]).astype(int)
        df["shellfish_designated"] = designated(df["shellfish_water"]).astype(int)
        df["edm_below90"] = (df["pct_operational"] < 90).astype(float)
        df.loc[df["pct_operational"].isna(), "edm_below90"] = np.nan
        df["edm_years"] = np.where(df["data_start_year"].notna(),
                                   y - df["data_start_year"], np.nan)

        m = df.merge(host[host["year"] == y].drop(columns=["year"]),
                     on="unique_id", how="left")
        if len(m) != len(df):                       # duplicated unique_id guard
            m = m.drop_duplicates(subset=["unique_id"], keep="first").reset_index(drop=True)
        per_year[y] = {
            "rows_in_return": n_raw,
            "rows_geolocated": int(len(df)),
            "host_lsoa_matched": int(m["lsoa"].notna().sum()),
            "no_lsoa_centroid_within_5km": n_fallback,
            "median_pop_5k": int(np.median(m["pop_5k"])),
            "risk_set_lta_trigger": int(m["hsf_lta_trigger"].sum()),
            "risk_set_single_year_trigger": int(m["hsf_single_trigger"].sum()),
            "improvement_reported_share": round(float(m["any_improvement"].mean()), 4),
            "investigation_reported_share": round(float(m["any_investigation"].mean()), 4),
            "improvement_field_missing": int(m["any_improvement"].isna().sum()),
            "bathing_designated": int(m["bathing_designated"].sum()),
            "shellfish_designated": int(m["shellfish_designated"].sum()),
            "mean_imd_5k": round(float(m["imd_5k"].mean()), 3),
            "n_wasc": int(m["wasc"].nunique()),
            "n_catchment": int(m["catchment"].nunique()),
        }
        print(f"[{y}] return={n_raw:,} geo={len(df):,} host-LSOA={per_year[y]['host_lsoa_matched']:,} "
              f"risk-set(LTA)={per_year[y]['risk_set_lta_trigger']:,} "
              f"improvement={per_year[y]['improvement_reported_share']:.1%} "
              f"investigation={per_year[y]['investigation_reported_share']:.1%} "
              f"no-centroid-5km={n_fallback}")
        frames.append(m)

    panel = pd.concat(frames, ignore_index=True)
    out = PROC / "regaction_panel.csv.gz"
    panel.to_csv(out, index=False, compression="gzip")
    print(f"\npanel rows={len(panel):,} -> {out} ({out.stat().st_size:,} bytes)")

    # ---- descriptive cross-tabs (no research statistic is computed here)
    d25 = panel[panel["year"] == 2025]
    rs = d25[d25["hsf_lta_trigger"]]
    diag["per_year"] = per_year
    diag["risk_set_2025"] = {
        "n": int(len(rs)),
        "share_of_geolocated": round(float(len(rs) / len(d25)), 4),
        "mean_spill_count": round(float(rs["spill_count"].mean()), 2),
        "mean_lta_spill_count": round(float(rs["lta_spill_count"].mean()), 2),
        "improvement_rate": round(float(rs["any_improvement"].mean()), 4),
        "investigation_rate": round(float(rs["any_investigation"].mean()), 4),
        "statutory_improvement_rate": round(float(rs["imp_statutory"].mean()), 4),
        "operational_improvement_rate": round(float(rs["imp_operational"].mean()), 4),
        "by_wasc": {str(k): {"n": int(len(g)),
                             "improvement_rate": round(float(g["any_improvement"].mean()), 4),
                             "mean_imd_5k": round(float(g["imd_5k"].mean()), 2)}
                    for k, g in rs.groupby("wasc")},
        "by_ruc2": {str(k): {"n": int(len(g)),
                             "improvement_rate": round(float(g["any_improvement"].mean()), 4)}
                    for k, g in rs.groupby(rs["RUC11CD"].fillna("NA").str[0].map(
                        lambda c: "urban" if c in ("A", "B", "C") else
                        ("rural" if c in ("D", "E", "F") else "NA")))},
    }
    print("\nrisk set 2025 (LTA high-spill trigger):",
          json.dumps({k: v for k, v in diag["risk_set_2025"].items()
                      if not isinstance(v, dict)}, indent=2))
    with open(RESULTS / "regaction_build.json", "w") as f:
        json.dump(diag, f, indent=2)
    print(f"wrote {RESULTS / 'regaction_build.json'}")


if __name__ == "__main__":
    main()
