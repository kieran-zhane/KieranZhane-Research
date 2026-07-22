"""UK27 / SUS-3 step 05: THE ATTACK on the headline statistic.

This runs before any construction defence or robustness appendix is written.
The headline named in step 04 is the population-weighted concentration index of
2025 storm-overflow spill exposure (counted spills within 5 km) with respect to
IMD 2019. Two confounds are named here, in advance, as the two most obvious
ways that headline could be an artefact of this data rather than a fact about
England.

CONFOUND 1, rurality and settlement density.
    Sewerage is built settlement by settlement, so storm overflows per resident
    are mechanically far higher where population is sparse. Rural England is
    also systematically less deprived on IMD, an index whose domains are
    calibrated on urban-typical deprivation. A deprivation gradient in a
    per-person spill count could therefore be a settlement-geography gradient
    wearing a deprivation label.
    A1 CI within each ONS Rural-Urban Classification 2011 class.
    A2 CI indirectly standardised on RUC class.
    A3 CI indirectly standardised on RUC class and log population density.
    A4 CI on urban LSOAs only.

CONFOUND 2, hydrology and operator geography.
    Spill frequency is driven by rainfall and catchment, and England's wet
    uplands sit in particular water-company regions with their own deprivation
    distributions. A social gradient could be a rainfall map.
    B1 CI standardised on annual rainfall and heavy-rain days (EA gauges, IDW).
    B2 CI standardised on water-company region.
    B3 CI standardised on rainfall and water-company region jointly.
    B4 Within-catchment CI (WFD waterbody catchment fixed effects).

JOINT: CI standardised on both confound sets at once.

VERDICT RULE, fixed before the numbers are seen:
    OVERTURNED  if the jointly standardised CI flips sign against the raw CI,
                or its 95% cluster-bootstrap interval covers zero while the raw
                one does not, or |CI_joint| < 0.25 |CI_raw|.
    WEAKENED    if 0.25 <= |CI_joint|/|CI_raw| < 0.75, same sign, still
                excluding zero.
    SURVIVES    if |CI_joint|/|CI_raw| >= 0.75, same sign, still excluding zero.

The standardisation is refitted inside every bootstrap replicate, so the
reported standard errors are not conditional on one estimate of the nuisance
coefficients.

Input : data/processed/lsoa_panel.csv.gz, results/headline.json
Output: results/attack.json
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ci import (Z_ALPHA, Z_POWER, boot_summary, cluster_bootstrap, conc_index,  # noqa: E402
                dummies, wls)

SEED = 0
N_BOOT = 1000
ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
RESULTS = ROOT / "results"
COL = "spills_5k_2025"
URBAN_PREFIX = ("A1", "B1", "C1", "C2")  # ONS RUC 2011 urban classes


def build_X(df, spec):
    """Design matrix (with intercept) for an indirect standardisation."""
    n = len(df)
    parts = [np.ones((n, 1))]
    names = ["const"]
    if "ruc" in spec:
        D, cats = dummies(df["RUC11CD"].fillna("NA").to_numpy())
        parts.append(D)
        names += [f"ruc:{c}" for c in cats]
    if "density" in spec:
        ld = np.log(np.clip(df["density_per_km2"].to_numpy(float), 1e-3, None))
        parts.append(np.column_stack([ld, ld ** 2]))
        names += ["log_density", "log_density_sq"]
    if "rain" in spec:
        parts.append(np.column_stack([
            df["rain_mm_2025"].to_numpy(float) / 100.0,
            df["wetdays10_2025"].to_numpy(float),
        ]))
        names += ["rain_mm_2025_per100", "wetdays10_2025"]
    if "wasc" in spec:
        D, cats = dummies(df["wasc_2025"].fillna("NA").to_numpy())
        parts.append(D)
        names += [f"wasc:{c}" for c in cats]
    return np.hstack(parts), names


def ci_standardised(df, spec, col=COL, n_boot=N_BOOT, seed=SEED):
    """CI of the indirectly standardised exposure, with the standardisation
    refitted inside every cluster-bootstrap replicate."""
    e = df[col].to_numpy(float)
    w = df["population"].to_numpy(float)
    r = df["imd_rank"].to_numpy(float)
    cl = df["lad_code"].to_numpy()
    X, names = build_X(df, spec)

    def stat(rows):
        ee, ww, XX = e[rows], w[rows], X[rows]
        beta = wls(ee, XX, ww)
        mu = float((ww * ee).sum() / ww.sum())
        std = ee - XX @ beta + mu
        return conc_index(std, r[rows], ww)

    point = stat(np.arange(len(df)))
    vals = cluster_bootstrap(stat, cl, n_boot=n_boot, seed=seed)
    res = boot_summary(point, vals)
    res["spec"] = "+".join(spec) if spec else "none"
    res["n_terms"] = len(names)
    return res


def ci_within_group(df, group_col, col=COL, min_n=5, n_boot=500, seed=SEED):
    """Exposure demeaned within group (fixed effects), then the index."""
    d = df.dropna(subset=[group_col]).copy()
    sizes = d.groupby(group_col)[col].transform("size")
    d = d[sizes >= min_n].reset_index(drop=True)
    e = d[col].to_numpy(float)
    w = d["population"].to_numpy(float)
    r = d["imd_rank"].to_numpy(float)
    cl = d["lad_code"].to_numpy()
    g = pd.factorize(d[group_col])[0]
    ng = g.max() + 1

    def stat(rows):
        ee, ww, gg = e[rows], w[rows], g[rows]
        sw = np.bincount(gg, weights=ww, minlength=ng)
        se_ = np.bincount(gg, weights=ww * ee, minlength=ng)
        gm = np.where(sw > 0, se_ / np.maximum(sw, 1e-12), 0.0)
        mu = float((ww * ee).sum() / ww.sum())
        return conc_index(ee - gm[gg] + mu, r[rows], ww)

    point = stat(np.arange(len(d)))
    vals = cluster_bootstrap(stat, cl, n_boot=n_boot, seed=seed)
    res = boot_summary(point, vals)
    res["n_lsoa"] = int(len(d))
    res["n_groups"] = int(ng)
    res["min_group_size"] = min_n
    return res


def ci_subset(df, mask, col=COL, n_boot=N_BOOT, seed=SEED):
    d = df[mask].reset_index(drop=True)
    e = d[col].to_numpy(float)
    w = d["population"].to_numpy(float)
    r = d["imd_rank"].to_numpy(float)
    cl = d["lad_code"].to_numpy()
    point = conc_index(e, r, w)
    vals = cluster_bootstrap(lambda rows: conc_index(e[rows], r[rows], w[rows]),
                             cl, n_boot=n_boot, seed=seed)
    res = boot_summary(point, vals)
    res["n_lsoa"] = int(len(d))
    res["population"] = int(w.sum())
    res["mean_exposure"] = round(float((e * w).sum() / w.sum()), 3)
    return res


def excludes_zero(r):
    return (r["ci95_lo"] > 0) or (r["ci95_hi"] < 0)


def main():
    print("=" * 78)
    print("UK27 / SUS-3  step 05  ATTACK ON THE HEADLINE")
    print("=" * 78)
    df = pd.read_csv(PROC / "lsoa_panel.csv.gz")
    df = df.dropna(subset=["population", "imd_rank", "lad_code"])
    df = df[df["population"] > 0].reset_index(drop=True)
    head = json.loads((RESULTS / "headline.json").read_text())
    raw = head["headline_concentration_index"]
    print(f"raw headline CI = {raw['point']:+.4f} "
          f"[{raw['ci95_lo']:+.4f}, {raw['ci95_hi']:+.4f}]")

    out = {"seed": SEED, "n_boot": N_BOOT, "column": COL, "raw_headline": raw}

    # ------------------------------------------------- confound 1: rurality
    print("\nCONFOUND 1  rurality and settlement density")
    by_ruc = {}
    for code, sub in df.groupby(df["RUC11CD"].fillna("NA")):
        if len(sub) < 200:
            continue
        by_ruc[str(code)] = ci_subset(df, df["RUC11CD"].fillna("NA") == code, n_boot=500)
        by_ruc[str(code)]["label"] = str(sub["RUC11"].iloc[0])
    out["A1_ci_within_ruc_class"] = by_ruc
    for k, v in sorted(by_ruc.items()):
        print(f"  A1 {k} {v['label'][:34]:<34} n={v['n_lsoa']:>6,} "
              f"pop={v['population']:>11,} meanE={v['mean_exposure']:>7.1f} "
              f"CI={v['point']:+.4f} [{v['ci95_lo']:+.4f}, {v['ci95_hi']:+.4f}]")

    a2 = ci_standardised(df, ["ruc"])
    a3 = ci_standardised(df, ["ruc", "density"])
    urban = df["RUC11CD"].fillna("NA").isin(URBAN_PREFIX)
    a4 = ci_subset(df, urban)
    out["A2_standardised_ruc"] = a2
    out["A3_standardised_ruc_density"] = a3
    out["A4_urban_only"] = a4
    print(f"  A2 standardised on RUC class            CI={a2['point']:+.4f} "
          f"[{a2['ci95_lo']:+.4f}, {a2['ci95_hi']:+.4f}]")
    print(f"  A3 + log population density             CI={a3['point']:+.4f} "
          f"[{a3['ci95_lo']:+.4f}, {a3['ci95_hi']:+.4f}]")
    print(f"  A4 urban LSOAs only (n={a4['n_lsoa']:,}, pop {a4['population']:,}) "
          f"CI={a4['point']:+.4f} [{a4['ci95_lo']:+.4f}, {a4['ci95_hi']:+.4f}]")

    # ------------------------------------ confound 2: hydrology and operator
    print("\nCONFOUND 2  hydrology and operator geography")
    b1 = ci_standardised(df, ["rain"])
    b2 = ci_standardised(df, ["wasc"])
    b3 = ci_standardised(df, ["rain", "wasc"])
    b4 = ci_within_group(df, "catchment_2025")
    out["B1_standardised_rainfall"] = b1
    out["B2_standardised_wasc"] = b2
    out["B3_standardised_rainfall_wasc"] = b3
    out["B4_within_wfd_catchment"] = b4
    print(f"  B1 standardised on rainfall             CI={b1['point']:+.4f} "
          f"[{b1['ci95_lo']:+.4f}, {b1['ci95_hi']:+.4f}]")
    print(f"  B2 standardised on water company        CI={b2['point']:+.4f} "
          f"[{b2['ci95_lo']:+.4f}, {b2['ci95_hi']:+.4f}]")
    print(f"  B3 rainfall + water company             CI={b3['point']:+.4f} "
          f"[{b3['ci95_lo']:+.4f}, {b3['ci95_hi']:+.4f}]")
    print(f"  B4 within WFD catchment ({b4['n_groups']:,} catchments, "
          f"{b4['n_lsoa']:,} LSOAs) CI={b4['point']:+.4f} "
          f"[{b4['ci95_lo']:+.4f}, {b4['ci95_hi']:+.4f}]")

    # ------------------------------------------------------------ joint
    joint = ci_standardised(df, ["ruc", "density", "rain", "wasc"])
    out["JOINT_standardised_all"] = joint
    print(f"\n  JOINT standardised on all of the above  CI={joint['point']:+.4f} "
          f"[{joint['ci95_lo']:+.4f}, {joint['ci95_hi']:+.4f}]  "
          f"MDE={joint['mde_80pct_power']:.4f}")

    # ------------------------------------------------------------ verdict
    ratio = abs(joint["point"]) / abs(raw["point"]) if raw["point"] != 0 else np.nan
    same_sign = np.sign(joint["point"]) == np.sign(raw["point"])
    raw_sig = excludes_zero(raw)
    joint_sig = excludes_zero(joint)
    if (not same_sign) or (raw_sig and not joint_sig) or ratio < 0.25:
        verdict = "OVERTURNED"
    elif ratio < 0.75:
        verdict = "WEAKENED"
    else:
        verdict = "SURVIVES"
    out["attack_verdict"] = {
        "verdict": verdict,
        "ratio_joint_to_raw": round(float(ratio), 4),
        "same_sign": bool(same_sign),
        "raw_excludes_zero": bool(raw_sig),
        "joint_excludes_zero": bool(joint_sig),
        "rule": "OVERTURNED if sign flips, or joint CI covers zero while raw did "
                "not, or |joint|<0.25|raw|; WEAKENED if ratio in [0.25,0.75); "
                "else SURVIVES",
    }
    print(f"\n  ATTACK VERDICT: {verdict}  (|joint|/|raw| = {ratio:.3f}, "
          f"same sign {same_sign}, raw excl 0 {raw_sig}, joint excl 0 {joint_sig})")

    # ------------------------------- joint standardisation plus catchment FE
    def joint_then_catchment(d, col=COL, n_boot=500, seed=SEED):
        dd = d.dropna(subset=["catchment_2025"]).copy()
        sizes = dd.groupby("catchment_2025")[col].transform("size")
        dd = dd[sizes >= 5].reset_index(drop=True)
        e = dd[col].to_numpy(float)
        wv = dd["population"].to_numpy(float)
        rv = dd["imd_rank"].to_numpy(float)
        X, _ = build_X(dd, ["ruc", "density", "rain", "wasc"])
        g = pd.factorize(dd["catchment_2025"])[0]
        ng = g.max() + 1

        def stat(rows):
            ee, ww, XX, gg = e[rows], wv[rows], X[rows], g[rows]
            beta = wls(ee, XX, ww)
            mu = float((ww * ee).sum() / ww.sum())
            s = ee - XX @ beta + mu
            sw = np.bincount(gg, weights=ww, minlength=ng)
            sv = np.bincount(gg, weights=ww * s, minlength=ng)
            gm = np.where(sw > 0, sv / np.maximum(sw, 1e-12), 0.0)
            return conc_index(s - gm[gg] + float((ww * s).sum() / ww.sum()), rv[rows], ww)

        pt = stat(np.arange(len(dd)))
        vv = cluster_bootstrap(stat, dd["lad_code"].to_numpy(), n_boot=n_boot, seed=seed)
        rr = boot_summary(pt, vv)
        rr["n_lsoa"] = int(len(dd))
        rr["n_catchments"] = int(ng)
        return rr

    full = joint_then_catchment(df)
    out["FULL_joint_plus_catchment_fe"] = full
    print(f"  FULL  joint + WFD catchment fixed effects CI={full['point']:+.4f} "
          f"[{full['ci95_lo']:+.4f}, {full['ci95_hi']:+.4f}]  MDE={full['mde_80pct_power']:.4f}")

    # -------------------- does the overturn depend on how exposure is defined?
    print("\nSame attack applied to every alternative exposure definition:")
    alt = {}
    for c in ["spills_2k_2025", "spills_10k_2025", "hours_5k_2025",
              "routine_5k_2025", "n_ovf_5k_2025", "spills_5k_2024", "hours_5k_2024"]:
        raw_c = head["robustness_grid_ci"][c]
        j = ci_standardised(df, ["ruc", "density", "rain", "wasc"], col=c, n_boot=400)
        alt[c] = {"raw": raw_c, "joint_standardised": j,
                  "ratio": round(abs(j["point"]) / abs(raw_c["point"]), 4)
                  if raw_c["point"] else None,
                  "joint_excludes_zero": bool(excludes_zero(j))}
        print(f"  {c:<18} raw {raw_c['point']:+.4f} -> joint {j['point']:+.4f} "
              f"[{j['ci95_lo']:+.4f}, {j['ci95_hi']:+.4f}] "
              f"ratio {alt[c]['ratio']:.3f} sig={alt[c]['joint_excludes_zero']}")
    out["attack_on_alternative_exposures"] = alt

    # ------------------------------------------- what the confounds look like
    desc = {}
    for code, sub in df.groupby(df["RUC11CD"].fillna("NA")):
        w = sub["population"].to_numpy(float)
        desc[str(code)] = {
            "label": str(sub["RUC11"].iloc[0]),
            "n_lsoa": int(len(sub)),
            "population": int(w.sum()),
            "mean_imd_score": round(float((sub["imd_score"] * w).sum() / w.sum()), 2),
            "mean_spills_5k_2025": round(float((sub[COL] * w).sum() / w.sum()), 2),
            "mean_overflows_5k_2025": round(float((sub["n_ovf_5k_2025"] * w).sum() / w.sum()), 2),
            "mean_rain_mm_2025": round(float((sub["rain_mm_2025"] * w).sum() / w.sum()), 1),
            "median_density_per_km2": round(float(sub["density_per_km2"].median()), 1),
        }
    out["confound_descriptives_by_ruc"] = desc
    print("\nConfound descriptives by RUC class (population-weighted):")
    for k, v in sorted(desc.items()):
        print(f"  {k} {v['label'][:32]:<32} pop={v['population']:>11,} "
              f"IMD={v['mean_imd_score']:>6.2f} spills5k={v['mean_spills_5k_2025']:>7.1f} "
              f"ovf5k={v['mean_overflows_5k_2025']:>5.1f} rain={v['mean_rain_mm_2025']:>6.0f}")

    with open(RESULTS / "attack.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f"\nwrote {RESULTS / 'attack.json'}")


if __name__ == "__main__":
    main()
