"""UK27 / SUS-3 step 07: the same attack, applied to the RQ2 finding.

Step 05 overturned the RQ1 headline. The surviving candidate for the abstract
is then RQ2: the 2024 to 2025 reduction in spills was regressive, with the most
deprived decile's exposure falling 24.8 per cent against 37.5 per cent for the
least deprived. That claim must not be allowed to inherit the abstract
un-attacked, so the same two confounds are run against it.

The obvious confound for RQ2 is not rurality but the OPERATOR: the reduction is
wildly uneven by water company (Anglian -61.8 per cent, Thames -60.5 per cent
against South West -17.8 per cent, United Utilities -21.8 per cent), and
company regions have different deprivation profiles. If the regressive
reduction is just "the north west and south west improved least and are more
deprived", it is a statement about company programmes, not about deprivation.
The second confound is rainfall: 2025 was much drier than 2024 (LSOA-mean 918
mm to 683 mm on EA gauges), and the drying was not spatially uniform.

Tests
  R1 population-level: CI(2025) - CI(2024) on exposure standardised each year
     on rurality, density, that year's rainfall and water company.
  R2 the same difference within WFD catchment.
  R3 matched-overflow: percentage change by host-LSOA deprivation decile,
     computed within water company (company-demeaned), so the company
     programme is differenced out.
  R4 matched-overflow WLS of proportional change on host IMD decile with
     water-company and rural-urban fixed effects.

Verdict rule is the step-05 rule, applied to the CI difference.

Input : data/processed/{lsoa_panel,overflow_lsoa}.csv.gz
Output: results/rq2_attack.json
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ci import boot_summary, cluster_bootstrap, conc_index, dummies, wls  # noqa: E402

SEED = 0
N_BOOT = 1000
ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
RESULTS = ROOT / "results"


def build_X(df, year):
    n = len(df)
    parts = [np.ones((n, 1))]
    D, _ = dummies(df["RUC11CD"].fillna("NA").to_numpy())
    parts.append(D)
    ld = np.log(np.clip(df["density_per_km2"].to_numpy(float), 1e-3, None))
    parts.append(np.column_stack([ld, ld ** 2]))
    parts.append(np.column_stack([
        df[f"rain_mm_{year}"].to_numpy(float) / 100.0,
        df[f"wetdays10_{year}"].to_numpy(float)]))
    D, _ = dummies(df[f"wasc_{year}"].fillna("NA").to_numpy())
    parts.append(D)
    return np.hstack(parts)


def main():
    print("=" * 78)
    print("UK27 / SUS-3  step 07  attack on the RQ2 (regressive reduction) finding")
    print("=" * 78)
    df = pd.read_csv(PROC / "lsoa_panel.csv.gz")
    df = df.dropna(subset=["population", "imd_rank", "imd_decile", "lad_code"])
    df = df[df["population"] > 0].reset_index(drop=True)
    out = {"seed": SEED, "n_boot": N_BOOT}

    e24 = df["spills_5k_2024"].to_numpy(float)
    e25 = df["spills_5k_2025"].to_numpy(float)
    w = df["population"].to_numpy(float)
    r = df["imd_rank"].to_numpy(float)
    cl = df["lad_code"].to_numpy()
    X24, X25 = build_X(df, 2024), build_X(df, 2025)

    def std_ci(rows, e, X):
        ee, ww, XX = e[rows], w[rows], X[rows]
        beta = wls(ee, XX, ww)
        mu = float((ww * ee).sum() / ww.sum())
        return conc_index(ee - XX @ beta + mu, r[rows], ww)

    def diff(rows):
        return std_ci(rows, e25, X25) - std_ci(rows, e24, X24)

    allrows = np.arange(len(df))
    raw_diff = conc_index(e25, r, w) - conc_index(e24, r, w)
    pt = diff(allrows)
    vals = cluster_bootstrap(diff, cl, n_boot=N_BOOT, seed=SEED)
    r1 = boot_summary(pt, vals)
    r1["raw_difference"] = round(float(raw_diff), 5)
    r1["ci_2024_standardised"] = round(std_ci(allrows, e24, X24), 5)
    r1["ci_2025_standardised"] = round(std_ci(allrows, e25, X25), 5)
    out["R1_standardised_ci_difference"] = r1
    print(f"\nR1 standardised CI(2024) = {r1['ci_2024_standardised']:+.4f}, "
          f"CI(2025) = {r1['ci_2025_standardised']:+.4f}")
    print(f"   difference = {r1['point']:+.4f} [{r1['ci95_lo']:+.4f}, {r1['ci95_hi']:+.4f}] "
          f"(raw difference was {raw_diff:+.4f}); MDE {r1['mde_80pct_power']:.4f}")

    # R2 within catchment
    d2 = df.dropna(subset=["catchment_2025"]).copy()
    sizes = d2.groupby("catchment_2025")["spills_5k_2025"].transform("size")
    d2 = d2[sizes >= 5].reset_index(drop=True)
    g = pd.factorize(d2["catchment_2025"])[0]
    ng = g.max() + 1
    a24, a25 = d2["spills_5k_2024"].to_numpy(float), d2["spills_5k_2025"].to_numpy(float)
    w2, r2v, cl2 = (d2["population"].to_numpy(float), d2["imd_rank"].to_numpy(float),
                    d2["lad_code"].to_numpy())
    Y24, Y25 = build_X(d2, 2024), build_X(d2, 2025)

    def std_fe(rows, e, X):
        ee, ww, XX, gg = e[rows], w2[rows], X[rows], g[rows]
        beta = wls(ee, XX, ww)
        mu = float((ww * ee).sum() / ww.sum())
        s = ee - XX @ beta + mu
        sw = np.bincount(gg, weights=ww, minlength=ng)
        sv = np.bincount(gg, weights=ww * s, minlength=ng)
        gm = np.where(sw > 0, sv / np.maximum(sw, 1e-12), 0.0)
        return conc_index(s - gm[gg] + float((ww * s).sum() / ww.sum()), r2v[rows], ww)

    def diff_fe(rows):
        return std_fe(rows, a25, Y25) - std_fe(rows, a24, Y24)

    rows2 = np.arange(len(d2))
    r2 = boot_summary(diff_fe(rows2), cluster_bootstrap(diff_fe, cl2, n_boot=500, seed=SEED))
    r2["n_lsoa"] = int(len(d2))
    r2["n_catchments"] = int(ng)
    out["R2_within_catchment_ci_difference"] = r2
    print(f"R2 within-catchment difference = {r2['point']:+.4f} "
          f"[{r2['ci95_lo']:+.4f}, {r2['ci95_hi']:+.4f}]  "
          f"({r2['n_lsoa']:,} LSOAs, {r2['n_catchments']:,} catchments)")

    # R3 / R4 matched overflows
    ofl = pd.read_csv(PROC / "overflow_lsoa.csv.gz", low_memory=False)
    a = ofl[ofl["year"] == 2024][["unique_id", "spill_count", "imd_decile", "imd_score",
                                  "wasc", "RUC11CD", "catchment"]]
    b = ofl[ofl["year"] == 2025][["unique_id", "spill_count"]]
    mm = (a.dropna(subset=["unique_id"]).drop_duplicates("unique_id")
          .merge(b.dropna(subset=["unique_id"]).drop_duplicates("unique_id"),
                 on="unique_id", suffixes=("_24", "_25"))
          .dropna(subset=["imd_decile", "wasc"]))
    mm["spill_count_24"] = pd.to_numeric(mm["spill_count_24"], errors="coerce")
    mm["spill_count_25"] = pd.to_numeric(mm["spill_count_25"], errors="coerce")
    mm = mm.dropna(subset=["spill_count_24", "spill_count_25"])

    # R3 percentage change by decile, computed within company then pooled
    rows = []
    for name, s in mm.groupby("wasc"):
        for k in range(1, 11):
            t = s[s["imd_decile"] == k]
            if len(t) < 20 or t["spill_count_24"].sum() <= 0:
                continue
            rows.append({"wasc": name, "decile": k, "n": len(t),
                         "spills24": float(t["spill_count_24"].sum()),
                         "spills25": float(t["spill_count_25"].sum())})
    cell = pd.DataFrame(rows)
    cell["pct_change"] = 100 * (cell["spills25"] - cell["spills24"]) / cell["spills24"]
    # company-demeaned change, weighted by 2024 spills
    cell["co_mean"] = cell.groupby("wasc").apply(
        lambda t: pd.Series(
            np.repeat(100 * (t["spills25"].sum() - t["spills24"].sum()) / t["spills24"].sum(),
                      len(t)), index=t.index), include_groups=False).reset_index(level=0, drop=True)
    cell["demeaned"] = cell["pct_change"] - cell["co_mean"]
    prof = {}
    for k in range(1, 11):
        t = cell[cell["decile"] == k]
        if not len(t):
            continue
        prof[str(k)] = {
            "n_cells": int(len(t)),
            "pooled_pct_change": round(float(100 * (t["spills25"].sum() - t["spills24"].sum())
                                             / t["spills24"].sum()), 2),
            "company_demeaned_pct_change": round(
                float((t["demeaned"] * t["spills24"]).sum() / t["spills24"].sum()), 2),
        }
    out["R3_matched_change_by_decile_within_company"] = prof
    print("\nR3 matched-overflow change by host decile, raw and company-demeaned:")
    print("  decile:            " + " ".join(f"{k:>8d}" for k in range(1, 11)))
    print("  pooled %% change:   " + " ".join(
        f"{prof[str(k)]['pooled_pct_change']:8.1f}" if str(k) in prof else "     n/a"
        for k in range(1, 11)))
    print("  company-demeaned:  " + " ".join(
        f"{prof[str(k)]['company_demeaned_pct_change']:8.1f}" if str(k) in prof else "     n/a"
        for k in range(1, 11)))

    # R4 WLS of proportional change on IMD decile with company and RUC dummies
    keep = mm[mm["spill_count_24"] >= 5].copy()
    y = ((keep["spill_count_25"] - keep["spill_count_24"])
         / keep["spill_count_24"]).to_numpy(float)
    wt = keep["spill_count_24"].to_numpy(float)
    dec = keep["imd_decile"].to_numpy(float)
    Dw, _ = dummies(keep["wasc"].astype(str).to_numpy())
    Dr, _ = dummies(keep["RUC11CD"].fillna("NA").astype(str).to_numpy())
    specs = {
        "unconditional": np.column_stack([np.ones(len(keep)), dec]),
        "plus_company": np.column_stack([np.ones(len(keep)), dec, Dw]),
        "plus_company_and_ruc": np.column_stack([np.ones(len(keep)), dec, Dw, Dr]),
    }
    r4 = {}
    for nm, X in specs.items():
        def stat(rows, X=X):
            return float(wls(y[rows], X[rows], wt[rows])[1])
        pt = stat(np.arange(len(keep)))
        vv = cluster_bootstrap(stat, keep["wasc"].astype(str).to_numpy()
                               if False else keep["catchment"].fillna("NA").astype(str).to_numpy(),
                               n_boot=500, seed=SEED)
        r4[nm] = boot_summary(pt, vv)
        print(f"R4 {nm:<22} beta(IMD decile) = {r4[nm]['point']:+.5f} "
              f"[{r4[nm]['ci95_lo']:+.5f}, {r4[nm]['ci95_hi']:+.5f}]  "
              f"MDE {r4[nm]['mde_80pct_power']:.5f}")
    r4["n_overflows"] = int(len(keep))
    r4["note"] = ("outcome is (spills2025-spills2024)/spills2024 on overflows with "
                  ">=5 spills in 2024, weighted by 2024 spills, clustered on WFD "
                  "catchment; positive beta means less deprived host areas "
                  "improved LESS")
    out["R4_matched_wls"] = r4

    # verdict on RQ2
    raw = raw_diff
    j = r1["point"]
    ratio = abs(j) / abs(raw) if raw else np.nan
    same = np.sign(j) == np.sign(raw)
    jsig = (r1["ci95_lo"] > 0) or (r1["ci95_hi"] < 0)
    if (not same) or (not jsig) or ratio < 0.25:
        verdict = "OVERTURNED"
    elif ratio < 0.75:
        verdict = "WEAKENED"
    else:
        verdict = "SURVIVES"
    out["rq2_attack_verdict"] = {"verdict": verdict, "ratio": round(float(ratio), 4),
                                 "same_sign": bool(same), "joint_excludes_zero": bool(jsig)}
    print(f"\nRQ2 ATTACK VERDICT: {verdict} (|std|/|raw| = {ratio:.3f}, "
          f"same sign {same}, excludes zero {jsig})")

    with open(RESULTS / "rq2_attack.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f"wrote {RESULTS / 'rq2_attack.json'}")


if __name__ == "__main__":
    main()
