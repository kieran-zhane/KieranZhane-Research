"""UK27 / SUS-3 step 06: supporting findings, run after the attack.

  1. RQ2, the distributional reading of the 2024 to 2025 reduction: who got the
     35 per cent cut, by deprivation decile, at population level and at
     matched-overflow level.
  2. The policy-relevant tail: routine (>=20 spills) and high-frequency (>=40)
     dischargers, conditioned on rather than averaged away.
  3. RQ1's bathing-water half, on the clean EA register: spill pressure against
     the revised Bathing Waters Directive classification, and the deprivation of
     the populations living beside each class of bathing water.
  4. The overflow-level estimand, which is what Stage-0 measured, now with
     point-in-polygon assignment, so the two estimands can be compared.
  5. A measurement-validity check the design needs: is monitor uptime itself
     socially patterned? If deprived areas were less monitored, every exposure
     number would be biased downward exactly where it matters.
  6. Water-company environmental performance. RQ3's financial-resilience join
     is NOT attempted here and is recorded as outstanding, with the reason.

Input : data/processed/{lsoa_panel,overflow_lsoa}.csv.gz, data/raw/bathing_waters_clean.csv
Output: results/supporting.json
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.spatial import cKDTree

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ci import boot_summary, cluster_bootstrap, conc_index, decile_means  # noqa: E402

SEED = 0
N_BOOT = 500
ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROC = ROOT / "data" / "processed"
RESULTS = ROOT / "results"


def wmean(x, w):
    x = np.asarray(x, float)
    w = np.asarray(w, float)
    m = np.isfinite(x) & np.isfinite(w)
    return float((x[m] * w[m]).sum() / w[m].sum()) if w[m].sum() > 0 else float("nan")


def ci_boot(df, col, n_boot=N_BOOT):
    e = df[col].to_numpy(float)
    w = df["population"].to_numpy(float)
    r = df["imd_rank"].to_numpy(float)
    point = conc_index(e, r, w)
    vals = cluster_bootstrap(lambda rows: conc_index(e[rows], r[rows], w[rows]),
                             df["lad_code"].to_numpy(), n_boot=n_boot, seed=SEED)
    return boot_summary(point, vals)


def main():
    print("=" * 78)
    print("UK27 / SUS-3  step 06  supporting findings")
    print("=" * 78)
    out = {"seed": SEED, "n_boot": N_BOOT}

    df = pd.read_csv(PROC / "lsoa_panel.csv.gz")
    df = df.dropna(subset=["population", "imd_rank", "imd_decile", "lad_code"])
    df = df[df["population"] > 0].reset_index(drop=True)
    w = df["population"].to_numpy(float)
    dec = df["imd_decile"].to_numpy()

    # ------------------------------------------------- 1. RQ2 decomposition
    print("\n1. RQ2  who received the 2024->2025 reduction")
    m24 = decile_means(df["spills_5k_2024"].to_numpy(float), dec, w)
    m25 = decile_means(df["spills_5k_2025"].to_numpy(float), dec, w)
    rq2 = {}
    for k in range(1, 11):
        rq2[str(k)] = {
            "mean_exposure_2024": round(m24[k], 2),
            "mean_exposure_2025": round(m25[k], 2),
            "abs_change": round(m25[k] - m24[k], 2),
            "pct_change": round(100 * (m25[k] - m24[k]) / m24[k], 2) if m24[k] else None,
        }
    tot24 = wmean(df["spills_5k_2024"], w)
    tot25 = wmean(df["spills_5k_2025"], w)
    print("  decile:        " + " ".join(f"{k:>8d}" for k in range(1, 11)))
    print("  2024 exposure: " + " ".join(f"{m24[k]:8.1f}" for k in range(1, 11)))
    print("  2025 exposure: " + " ".join(f"{m25[k]:8.1f}" for k in range(1, 11)))
    print("  %% change:      " + " ".join(f"{rq2[str(k)]['pct_change']:8.1f}" for k in range(1, 11)))
    print(f"  national population-weighted mean exposure "
          f"{tot24:.1f} -> {tot25:.1f} ({100*(tot25-tot24)/tot24:+.1f}%)")
    ci24 = ci_boot(df, "spills_5k_2024")
    ci25 = ci_boot(df, "spills_5k_2025")
    print(f"  CI(2024) = {ci24['point']:+.4f} [{ci24['ci95_lo']:+.4f}, {ci24['ci95_hi']:+.4f}]")
    print(f"  CI(2025) = {ci25['point']:+.4f} [{ci25['ci95_lo']:+.4f}, {ci25['ci95_hi']:+.4f}]")

    # difference of indices, same bootstrap draws
    e24 = df["spills_5k_2024"].to_numpy(float)
    e25 = df["spills_5k_2025"].to_numpy(float)
    r = df["imd_rank"].to_numpy(float)
    dvals = cluster_bootstrap(
        lambda rows: conc_index(e25[rows], r[rows], w[rows]) - conc_index(e24[rows], r[rows], w[rows]),
        df["lad_code"].to_numpy(), n_boot=N_BOOT, seed=SEED)
    dpoint = conc_index(e25, r, w) - conc_index(e24, r, w)
    dsum = boot_summary(dpoint, dvals)
    print(f"  CI(2025)-CI(2024) = {dsum['point']:+.4f} "
          f"[{dsum['ci95_lo']:+.4f}, {dsum['ci95_hi']:+.4f}]  MDE {dsum['mde_80pct_power']:.4f}")
    out["rq2_reduction_by_decile"] = {
        "by_decile": rq2,
        "national_mean_2024": round(tot24, 2), "national_mean_2025": round(tot25, 2),
        "national_pct_change": round(100 * (tot25 - tot24) / tot24, 2),
        "ci_2024": ci24, "ci_2025": ci25, "ci_difference_2025_minus_2024": dsum,
    }

    # matched-overflow version
    ofl = pd.read_csv(PROC / "overflow_lsoa.csv.gz")
    a = ofl[ofl["year"] == 2024][["unique_id", "spill_count", "imd_decile", "wasc"]]
    b = ofl[ofl["year"] == 2025][["unique_id", "spill_count"]]
    mm = a.dropna(subset=["unique_id"]).drop_duplicates("unique_id").merge(
        b.dropna(subset=["unique_id"]).drop_duplicates("unique_id"),
        on="unique_id", suffixes=("_24", "_25"))
    mm = mm.dropna(subset=["imd_decile"])
    matched = {}
    for k in range(1, 11):
        s = mm[mm["imd_decile"] == k]
        t24, t25 = float(s["spill_count_24"].sum()), float(s["spill_count_25"].sum())
        matched[str(k)] = {"n_overflows": int(len(s)),
                           "spills_2024": int(t24), "spills_2025": int(t25),
                           "pct_change": round(100 * (t25 - t24) / t24, 2) if t24 else None}
    print(f"\n  matched overflows 2024&2025 by Unique ID: {len(mm):,}")
    print("  decile:        " + " ".join(f"{k:>8d}" for k in range(1, 11)))
    print("  n overflows:   " + " ".join(f"{matched[str(k)]['n_overflows']:8,}" for k in range(1, 11)))
    print("  %% change:      " + " ".join(f"{matched[str(k)]['pct_change']:8.1f}" for k in range(1, 11)))
    out["rq2_matched_overflow_change_by_host_decile"] = {
        "n_matched": int(len(mm)), "by_decile": matched}

    # -------------------------------------------------------- 2. the tail
    print("\n2. the policy-relevant tail")
    tail = {}
    for col in ("routine_5k_2025", "routine_5k_2024"):
        tail[col] = {"by_decile": {str(k): round(v, 3) for k, v in
                                   decile_means(df[col].to_numpy(float), dec, w).items()},
                     "ci": ci_boot(df, col)}
    # share of population living within 5 km of at least one routine spiller
    share = {}
    for k in range(1, 11):
        m = dec == k
        share[str(k)] = round(float(w[m][df.loc[m, "routine_5k_2025"].to_numpy() > 0].sum()
                                    / w[m].sum()), 4)
    tail["share_pop_within_5km_of_a_routine_spiller_2025"] = share
    print("  decile:                    " + " ".join(f"{k:>7d}" for k in range(1, 11)))
    print("  routine spillers within 5km" + " ".join(
        f"{tail['routine_5k_2025']['by_decile'][str(k)]:7.2f}" for k in range(1, 11)))
    print("  share of pop near >=1      " + " ".join(f"{share[str(k)]:7.3f}" for k in range(1, 11)))
    print(f"  CI(routine count 2025) = {tail['routine_5k_2025']['ci']['point']:+.4f} "
          f"[{tail['routine_5k_2025']['ci']['ci95_lo']:+.4f}, "
          f"{tail['routine_5k_2025']['ci']['ci95_hi']:+.4f}]")
    out["tail_routine_spillers"] = tail

    # -------------------------------------------------- 3. bathing waters
    print("\n3. bathing waters (clean EA register)")
    bw = pd.read_csv(RAW / "bathing_waters_clean.csv")
    bw = bw[(bw["country"] == "England") & bw["easting"].notna()].reset_index(drop=True)
    panel = pd.read_csv(PROC / "edm_panel.csv.gz")
    p25 = panel[(panel["year"] == 2025) & panel["easting"].notna()].copy()
    p25["spill_count"] = pd.to_numeric(p25["spill_count"], errors="coerce").fillna(0.0)
    p25["duration_hours"] = pd.to_numeric(p25["duration_hours"], errors="coerce").fillna(0.0)
    otree = cKDTree(p25[["easting", "northing"]].to_numpy())
    bxy = bw[["easting", "northing"]].to_numpy()
    nb = otree.query_ball_point(bxy, r=5000)
    sc = p25["spill_count"].to_numpy()
    hr = p25["duration_hours"].to_numpy()
    bw["n_ovf_5k"] = [len(x) for x in nb]
    bw["spills_5k"] = [float(sc[x].sum()) for x in nb]
    bw["hours_5k"] = [float(hr[x].sum()) for x in nb]
    # deprivation of the population within 5 km of the bathing water
    ltree = cKDTree(df[["easting", "northing"]].to_numpy())
    lnb = ltree.query_ball_point(bxy, r=5000)
    imds = df["imd_score"].to_numpy(float)
    pops = w
    bw["local_imd_score"] = [wmean(imds[x], pops[x]) if len(x) else np.nan for x in lnb]
    bw["local_population"] = [float(pops[x].sum()) if len(x) else 0.0 for x in lnb]
    bwt = {}
    for cls, s in bw.groupby("classification"):
        bwt[str(cls)] = {
            "n": int(len(s)),
            "mean_spills_5k_2025": round(float(s["spills_5k"].mean()), 1),
            "median_spills_5k_2025": round(float(s["spills_5k"].median()), 1),
            "mean_hours_5k_2025": round(float(s["hours_5k"].mean()), 1),
            "mean_overflows_5k": round(float(s["n_ovf_5k"].mean()), 2),
            "mean_local_imd_score": round(float(s["local_imd_score"].mean()), 2),
            "total_local_population": int(np.nansum(s["local_population"])),
        }
    for k in sorted(bwt):
        v = bwt[k]
        print(f"  {k:<12} n={v['n']:>4}  spills5k mean={v['mean_spills_5k_2025']:>7.1f} "
              f"median={v['median_spills_5k_2025']:>6.1f}  local IMD={v['mean_local_imd_score']:>6.2f} "
              f"pop={v['total_local_population']:>10,}")
    # is a Poor bathing water more deprived than an Excellent one?
    poor = bw[bw["classification"] == "Poor"]["local_imd_score"].dropna()
    exc = bw[bw["classification"] == "Excellent"]["local_imd_score"].dropna()
    out["bathing_waters"] = {
        "n_england_geocoded": int(len(bw)),
        "by_classification": bwt,
        "poor_minus_excellent_local_imd": round(float(poor.mean() - exc.mean()), 3),
        "n_poor": int(len(poor)), "n_excellent": int(len(exc)),
        "note": "IMD score is higher = more deprived",
    }
    print(f"  Poor minus Excellent mean local IMD score: "
          f"{out['bathing_waters']['poor_minus_excellent_local_imd']:+.2f} "
          f"(n_poor={len(poor)}, n_excellent={len(exc)})")

    # --------------------------------------- 4. overflow-level estimand
    print("\n4. overflow-level estimand (the Stage-0 unit, now point-in-polygon)")
    o25 = ofl[(ofl["year"] == 2025)].dropna(subset=["imd_decile", "spill_count"]).copy()
    o25["spill_count"] = pd.to_numeric(o25["spill_count"], errors="coerce")
    o25 = o25.dropna(subset=["spill_count"])
    pear = float(np.corrcoef(o25["spill_count"], o25["imd_decile"])[0, 1])
    spear = float(pd.Series(o25["spill_count"]).corr(pd.Series(o25["imd_decile"]), method="spearman"))
    prof = {str(k): round(float(o25.loc[o25["imd_decile"] == k, "spill_count"].mean()), 2)
            for k in range(1, 11)}
    nprof = {str(k): int((o25["imd_decile"] == k).sum()) for k in range(1, 11)}
    print(f"  n={len(o25):,}  Pearson(spills, IMD decile) = {pear:+.4f}  Spearman = {spear:+.4f}")
    print("  decile:            " + " ".join(f"{k:>7d}" for k in range(1, 11)))
    print("  mean spills/overflow" + " ".join(f"{prof[str(k)]:7.1f}" for k in range(1, 11)))
    print("  n overflows        " + " ".join(f"{nprof[str(k)]:7,}" for k in range(1, 11)))
    out["overflow_level"] = {
        "n": int(len(o25)), "pearson_spills_imd_decile": round(pear, 4),
        "spearman_spills_imd_decile": round(spear, 4),
        "mean_spills_by_host_decile": prof, "n_overflows_by_host_decile": nprof,
        "stage0_pearson_for_comparison": 0.035,
    }

    # ------------------------------------ 5. monitor uptime by deprivation
    print("\n5. measurement validity: is monitor uptime socially patterned?")
    up = {}
    for y in (2024, 2025):
        o = ofl[(ofl["year"] == y)].dropna(subset=["imd_decile", "pct_operational"])
        up[str(y)] = {str(k): round(float(o.loc[o["imd_decile"] == k, "pct_operational"].mean()), 3)
                      for k in range(1, 11)}
        print(f"  {y} mean %% operational by host decile: " +
              " ".join(f"{up[str(y)][str(k)]:6.2f}" for k in range(1, 11)))
    out["monitor_uptime_by_host_decile"] = up

    # ------------------------------------------ 6. water-company performance
    print("\n6. water-company environmental performance 2025")
    comp = {}
    p24 = panel[(panel["year"] == 2024)].copy()
    p24["spill_count"] = pd.to_numeric(p24["spill_count"], errors="coerce")
    for name, s in p25.groupby("wasc"):
        s24 = p24[p24["wasc"] == name]
        t24 = float(np.nansum(s24["spill_count"]))
        t25 = float(np.nansum(s["spill_count"]))
        comp[str(name)] = {
            "n_overflows": int(len(s)),
            "total_spills_2025": int(t25),
            "total_spills_2024": int(t24),
            "pct_change": round(100 * (t25 - t24) / t24, 2) if t24 else None,
            "mean_spills_per_overflow": round(float(np.nanmean(s["spill_count"])), 2),
            "share_routine_20plus": round(float((s["spill_count"] >= 20).mean()), 4),
            "mean_pct_operational": round(float(np.nanmean(
                pd.to_numeric(s["pct_operational"], errors="coerce"))), 2),
        }
    for k in sorted(comp, key=lambda z: -comp[z]["mean_spills_per_overflow"]):
        v = comp[k]
        print(f"  {k[:28]:<28} n={v['n_overflows']:>6,} spills25={v['total_spills_2025']:>7,} "
              f"mean/ovf={v['mean_spills_per_overflow']:>6.1f} routine={v['share_routine_20plus']:.3f} "
              f"chg={v['pct_change']:>7.1f}%")
    out["water_company_2025"] = comp
    out["rq3_financial_join"] = {
        "attempted": False,
        "reason": "RQ3 requires operator-level financial-resilience indicators "
                  "(gearing, credit ratings, regulatory accounts) which are not "
                  "in this workspace's data/raw. Ofwat monitoring reports and "
                  "Companies House filings are open but were not pulled at G2; "
                  "with ten WaSCs the cross-section is n=10 regardless, so the "
                  "arm can only ever be descriptive.",
    }

    with open(RESULTS / "supporting.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f"\nwrote {RESULTS / 'supporting.json'}")


if __name__ == "__main__":
    main()
