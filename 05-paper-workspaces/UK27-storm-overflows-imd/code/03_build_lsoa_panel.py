"""UK27 / SUS-3 step 03: the analysis panel.

Two units are built here.

  (a) Overflow level. Every geolocated overflow is assigned to the LSOA whose
      2011 boundary CONTAINS it (point in polygon), replacing the Stage-0
      nearest-population-weighted-centroid rule. The disagreement between the
      two rules is measured and reported, because Stage-0 flagged it as the
      main construction risk.

  (b) Population level, and this is the estimand the paper is about. For every
      English LSOA, exposure in year y is the total counted spills (and spill
      hours) discharged in year y by EDM overflows whose outlet lies within r
      km of the LSOA population-weighted centroid, r in {2, 5, 10}. Population
      weights are the IMD 2019 mid-2015 LSOA populations. Deprivation is IMD
      2019. Two confound handles are attached: the ONS Rural-Urban
      Classification 2011 and LSOA population density, and gauge-interpolated
      annual rainfall plus a WFD catchment and water-company assignment.

Straight-line radius is a proxy for hydrological connectivity: a river network
would be better and is not open at the resolution needed. This is stated in
RESULTS.md rather than hidden.

Inputs : data/processed/edm_panel.csv.gz (step 02), data/raw/{IoD2019,LSOA11_PWC,
         ruc2011_lsoa,lsoa2011_bgc_27700.geojson,ea_rainfall_station_year}
Outputs: data/processed/lsoa_panel.csv.gz, data/processed/overflow_lsoa.csv.gz,
         results/panel_lsoa_build.json
Deterministic, SEED=0, no network.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.spatial import cKDTree

sys.path.insert(0, str(Path(__file__).resolve().parent))
from geom import assign_points, load_lsoa_polygons  # noqa: E402

SEED = 0
np.random.seed(SEED)

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROC = ROOT / "data" / "processed"
RESULTS = ROOT / "results"

RADII_M = [2000, 5000, 10000]
ANALYSIS_YEARS = [2024, 2025]
ROUTINE = 20  # spills per year, the EA's own "routine discharge" threshold


def not_applicable(v):
    if v is None or (isinstance(v, float) and np.isnan(v)):
        return True
    return str(v).strip().lower() in {"", "nan", "not applicable", "n/a", "na", "none", "0"}


def load_imd():
    imd = pd.read_csv(RAW / "IoD2019_Scores_Ranks_Deciles.csv")
    ren = {
        "LSOA code (2011)": "lsoa",
        "Local Authority District code (2019)": "lad_code",
        "Local Authority District name (2019)": "lad_name",
        "Index of Multiple Deprivation (IMD) Score": "imd_score",
        "Index of Multiple Deprivation (IMD) Rank (where 1 is most deprived)": "imd_rank",
        "Index of Multiple Deprivation (IMD) Decile (where 1 is most deprived 10% of LSOAs)": "imd_decile",
        "Income Score (rate)": "income_score",
        "Health Deprivation and Disability Score": "health_score",
        "Living Environment Score": "living_env_score",
        "Total population: mid 2015 (excluding prisoners)": "population",
    }
    imd = imd.rename(columns=ren)
    return imd[list(ren.values())]


def idw_rain(target_en, st, k=5, power=2.0):
    """Inverse-distance-weighted interpolation of gauge annual totals to points."""
    xy = st[["easting", "northing"]].to_numpy()
    tree = cKDTree(xy)
    d, idx = tree.query(target_en, k=min(k, len(xy)))
    d = np.atleast_2d(d)
    idx = np.atleast_2d(idx)
    w = 1.0 / np.maximum(d, 1.0) ** power
    w = w / w.sum(axis=1, keepdims=True)
    out = {}
    for col in ("rain_mm", "wetdays10", "wetdays1", "max_day_mm"):
        vals = st[col].to_numpy()[idx]
        out[col] = (w * vals).sum(axis=1)
    out["gauge_dist_m"] = d[:, 0]
    return out


def main():
    print("=" * 78)
    print("UK27 / SUS-3  step 03  overflow -> LSOA assignment and LSOA exposure panel")
    print("=" * 78)
    diag = {"seed": SEED, "radii_m": RADII_M, "routine_threshold": ROUTINE}

    panel = pd.read_csv(PROC / "edm_panel.csv.gz")
    imd = load_imd()
    pwc = pd.read_csv(RAW / "LSOA11_PWC.csv").dropna(subset=["easting", "northing"])
    ruc = pd.read_csv(RAW / "ruc2011_lsoa.csv").rename(columns={"LSOA11CD": "lsoa"})
    print(f"panel rows {len(panel):,} | IMD LSOAs {len(imd):,} | PWC {len(pwc):,} | RUC {len(ruc):,}")

    # ---------------------------------------------------------------- (a) PIP
    poly = load_lsoa_polygons()
    print(f"LSOA polygons loaded: {len(poly['codes']):,}, "
          f"{len(poly['x']):,} boundary vertices")

    geo = panel.dropna(subset=["easting", "northing"]).copy()
    pts = geo[["easting", "northing"]].drop_duplicates().reset_index(drop=True)
    print(f"point-in-polygon on {len(pts):,} distinct outlet locations ...")
    pts["lsoa_pip"] = assign_points(poly, pts["easting"].to_numpy(), pts["northing"].to_numpy())

    pwc_en = pwc[["easting", "northing"]].to_numpy()
    ctree = cKDTree(pwc_en)
    d_nn, i_nn = ctree.query(pts[["easting", "northing"]].to_numpy(), k=1)
    pts["lsoa_nn"] = pwc["LSOA11CD"].to_numpy()[i_nn]
    pts["nn_centroid_m"] = d_nn

    n_pip = int((pts["lsoa_pip"] != "").sum())
    same = pts.loc[pts["lsoa_pip"] != "", "lsoa_pip"].to_numpy() == \
        pts.loc[pts["lsoa_pip"] != "", "lsoa_nn"].to_numpy()
    diag["pip"] = {
        "n_distinct_outlet_points": int(len(pts)),
        "n_inside_an_lsoa_polygon": n_pip,
        "pip_rate": round(n_pip / len(pts), 4),
        "n_outside_all_polygons": int(len(pts) - n_pip),
        "agreement_pip_vs_nearest_centroid": round(float(same.mean()), 4),
        "median_nn_centroid_m": round(float(np.median(d_nn)), 1),
    }
    print(f"  inside a polygon: {n_pip:,}/{len(pts):,} ({n_pip/len(pts):.2%}); "
          f"nearest-centroid rule agrees for {same.mean():.2%} of them")

    geo = geo.merge(pts, on=["easting", "northing"], how="left")
    # An outlet that discharges into an estuary or the sea sits outside the
    # coastline-clipped LSOA polygons; those fall back to the nearest
    # population-weighted centroid, and the fallback share is reported.
    geo["lsoa"] = geo["lsoa_pip"].replace("", np.nan)
    geo["lsoa_source"] = np.where(geo["lsoa"].notna(), "point_in_polygon", "nearest_centroid")
    geo["lsoa"] = geo["lsoa"].fillna(geo["lsoa_nn"])
    diag["pip"]["fallback_share_overflow_rows"] = round(
        float((geo["lsoa_source"] == "nearest_centroid").mean()), 4)
    ofl = geo.merge(imd, on="lsoa", how="left").merge(ruc[["lsoa", "RUC11CD", "RUC11"]],
                                                      on="lsoa", how="left")
    ofl.to_csv(PROC / "overflow_lsoa.csv.gz", index=False, compression="gzip")
    print(f"  wrote {PROC / 'overflow_lsoa.csv.gz'}")

    # ------------------------------------------------------ (b) LSOA exposure
    eng = imd[imd["lsoa"].str.startswith("E01")].merge(
        pwc.rename(columns={"LSOA11CD": "lsoa"})[["lsoa", "easting", "northing"]],
        on="lsoa", how="left")
    eng = eng.merge(ruc[["lsoa", "RUC11CD", "RUC11"]], on="lsoa", how="left")
    area = pd.DataFrame({"lsoa": poly["codes"].astype(str), "area_m2": poly["area_m2"]})
    eng = eng.merge(area, on="lsoa", how="left")
    eng["density_per_km2"] = eng["population"] / (eng["area_m2"] / 1e6)
    print(f"English LSOA frame: {len(eng):,} rows; "
          f"missing centroid {int(eng['easting'].isna().sum())}, "
          f"missing RUC {int(eng['RUC11CD'].isna().sum())}, "
          f"missing area {int(eng['area_m2'].isna().sum())}")
    eng = eng.dropna(subset=["easting", "northing"]).reset_index(drop=True)
    target = eng[["easting", "northing"]].to_numpy()

    # rainfall
    rf = pd.read_csv(RAW / "ea_rainfall_station_year.csv")
    rf = rf[rf["n_days"] >= 330]
    for y in ANALYSIS_YEARS:
        st = rf[rf["year"] == y]
        got = idw_rain(target, st)
        for k, v in got.items():
            eng[f"{k}_{y}" if k != "gauge_dist_m" else "gauge_dist_m"] = v
        print(f"  rainfall {y}: {len(st):,} gauges, LSOA mean {got['rain_mm'].mean():.0f} mm "
              f"(p10 {np.percentile(got['rain_mm'],10):.0f}, p90 {np.percentile(got['rain_mm'],90):.0f}), "
              f"median gauge distance {np.median(got['gauge_dist_m'])/1000:.1f} km")
    diag["rainfall_gauges"] = {str(y): int((rf["year"] == y).sum()) for y in ANALYSIS_YEARS}

    # exposure by radius and year
    for y in ANALYSIS_YEARS:
        d = panel[(panel["year"] == y) & panel["easting"].notna()].copy()
        d["spill_count"] = pd.to_numeric(d["spill_count"], errors="coerce").fillna(0.0)
        d["duration_hours"] = pd.to_numeric(d["duration_hours"], errors="coerce").fillna(0.0)
        oxy = d[["easting", "northing"]].to_numpy()
        otree = cKDTree(oxy)
        sc = d["spill_count"].to_numpy()
        hr = d["duration_hours"].to_numpy()
        routine = (sc >= ROUTINE).astype(float)
        bathing = (~d["bathing_water"].map(not_applicable)).to_numpy().astype(float)
        for r in RADII_M:
            nb = otree.query_ball_point(target, r=r)
            eng[f"n_ovf_{r//1000}k_{y}"] = [len(b) for b in nb]
            eng[f"spills_{r//1000}k_{y}"] = [float(sc[b].sum()) for b in nb]
            eng[f"hours_{r//1000}k_{y}"] = [float(hr[b].sum()) for b in nb]
            eng[f"routine_{r//1000}k_{y}"] = [float(routine[b].sum()) for b in nb]
            eng[f"bathing_{r//1000}k_{y}"] = [float(bathing[b].sum()) for b in nb]
        dn, ni = otree.query(target, k=1)
        eng[f"dist_nearest_ovf_m_{y}"] = dn
        # nearest routine spiller
        rtree = cKDTree(oxy[sc >= ROUTINE])
        dr, _ = rtree.query(target, k=1)
        eng[f"dist_nearest_routine_m_{y}"] = dr
        # modal catchment / company among overflows within 10 km, else nearest
        eng[f"catchment_{y}"] = d["catchment"].to_numpy()[ni]
        eng[f"wasc_{y}"] = d["wasc"].to_numpy()[ni]
        print(f"  exposure {y}: {len(d):,} geolocated overflows; "
              f"LSOAs with >=1 overflow within 5 km "
              f"{(eng[f'n_ovf_5k_{y}'] > 0).mean():.1%}; "
              f"mean spills within 5 km {eng[f'spills_5k_{y}'].mean():.1f}")

    eng.to_csv(PROC / "lsoa_panel.csv.gz", index=False, compression="gzip")
    print(f"\nwrote {PROC / 'lsoa_panel.csv.gz'} ({(PROC / 'lsoa_panel.csv.gz').stat().st_size:,} bytes)")

    diag["lsoa_panel"] = {
        "n_lsoa": int(len(eng)),
        "population_total": int(eng["population"].sum()),
        "n_missing_ruc": int(eng["RUC11CD"].isna().sum()),
        "n_missing_area": int(eng["area_m2"].isna().sum()),
        "share_with_overflow_within_5km_2025": round(float((eng["n_ovf_5k_2025"] > 0).mean()), 4),
        "share_with_overflow_within_2km_2025": round(float((eng["n_ovf_2k_2025"] > 0).mean()), 4),
        "mean_spills_5km_2025": round(float(eng["spills_5k_2025"].mean()), 2),
        "mean_spills_5km_2024": round(float(eng["spills_5k_2024"].mean()), 2),
        "median_dist_nearest_ovf_m_2025": round(float(eng["dist_nearest_ovf_m_2025"].median()), 1),
    }
    with open(RESULTS / "panel_lsoa_build.json", "w") as f:
        json.dump(diag, f, indent=2)
    print(json.dumps(diag, indent=2))
    print(f"wrote {RESULTS / 'panel_lsoa_build.json'}")


if __name__ == "__main__":
    main()
