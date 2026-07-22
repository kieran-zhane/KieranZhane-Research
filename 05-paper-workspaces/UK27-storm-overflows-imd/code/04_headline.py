"""UK27 / SUS-3 step 04: the named headline statistic.

THE STATISTIC THAT CARRIES THE ABSTRACT, named before anything is computed:

    CI(2025) = the population-weighted concentration index of storm-overflow
    spill exposure with respect to deprivation in England in 2025, where
    exposure for a person is the total counted spills discharged during 2025 by
    EDM-monitored storm overflows whose outlet lies within 5 km of that
    person's LSOA population-weighted centroid, deprivation rank is IMD 2019
    oriented most-deprived-first, and weights are LSOA populations.

    CI > 0 means the spill burden falls on the LESS deprived.
    CI < 0 means it falls on the MORE deprived.

The readable companion is D1/D10, the ratio of population-weighted mean
exposure in the most deprived tenth of the population to the least deprived
tenth.

Uncertainty is a 2,000-replicate cluster bootstrap over the 317 English local
authority districts (SEED=0). A minimum detectable effect at 80% power and a
two-sided 5% test is reported alongside every index, so any null here is a
bounded null.

Nothing in this script conditions on anything. Conditioning is step 05, which
is the attack, and it is run before any construction defence is written.

Input : data/processed/lsoa_panel.csv.gz
Output: results/headline.json
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ci import boot_summary, cluster_bootstrap, conc_index, decile_means  # noqa: E402

SEED = 0
N_BOOT = 2000
ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
RESULTS = ROOT / "results"

HEADLINE_COL = "spills_5k_2025"


def ci_with_boot(df, col, n_boot=N_BOOT, seed=SEED):
    e = df[col].to_numpy(dtype=float)
    w = df["population"].to_numpy(dtype=float)
    r = df["imd_rank"].to_numpy(dtype=float)
    cl = df["lad_code"].to_numpy()
    point = conc_index(e, r, w)
    vals = cluster_bootstrap(lambda rows: conc_index(e[rows], r[rows], w[rows]),
                             cl, n_boot=n_boot, seed=seed)
    return boot_summary(point, vals)


def ratio_with_boot(df, col, n_boot=N_BOOT, seed=SEED):
    e = df[col].to_numpy(dtype=float)
    w = df["population"].to_numpy(dtype=float)
    d = df["imd_decile"].to_numpy(dtype=float)
    cl = df["lad_code"].to_numpy()

    def rat(rows):
        m1 = d[rows] == 1
        m10 = d[rows] == 10
        a = (e[rows][m1] * w[rows][m1]).sum() / w[rows][m1].sum()
        b = (e[rows][m10] * w[rows][m10]).sum() / w[rows][m10].sum()
        return a / b if b > 0 else np.nan

    point = rat(np.arange(len(df)))
    vals = cluster_bootstrap(rat, cl, n_boot=n_boot, seed=seed)
    return boot_summary(point, vals)


def main():
    print("=" * 78)
    print("UK27 / SUS-3  step 04  HEADLINE STATISTIC")
    print("named in advance: population-weighted concentration index of 2025")
    print("storm-overflow spill exposure (5 km) with respect to IMD 2019")
    print("=" * 78)

    df = pd.read_csv(PROC / "lsoa_panel.csv.gz")
    df = df.dropna(subset=["population", "imd_rank", "imd_decile", "lad_code"])
    df = df[df["population"] > 0].reset_index(drop=True)
    print(f"analysis frame: {len(df):,} English LSOAs, "
          f"{int(df['population'].sum()):,} people, "
          f"{df['lad_code'].nunique()} local authority districts")

    out = {"seed": SEED, "n_boot": N_BOOT, "headline_column": HEADLINE_COL,
           "n_lsoa": int(len(df)), "population": int(df["population"].sum()),
           "n_lad_clusters": int(df["lad_code"].nunique()),
           "sign_convention": "CI>0 exposure on the LESS deprived; CI<0 on the MORE deprived"}

    # ---------------------------------------------------------------- headline
    head = ci_with_boot(df, HEADLINE_COL)
    out["headline_concentration_index"] = head
    print("\nHEADLINE")
    print(f"  CI(2025, spills within 5 km) = {head['point']:+.4f}  "
          f"(cluster-bootstrap SE {head['boot_se']:.4f}, "
          f"95% CI [{head['ci95_lo']:+.4f}, {head['ci95_hi']:+.4f}], z = {head['z']})")
    print(f"  minimum detectable |CI| at 80% power, 5% two-sided = "
          f"{head['mde_80pct_power']:.4f}")

    # ---------------------------------------------------- decile profile & D1/D10
    w = df["population"].to_numpy(float)
    prof = {}
    for col, label in [("spills_5k_2025", "counted spills 2025 within 5 km"),
                       ("hours_5k_2025", "spill hours 2025 within 5 km"),
                       ("routine_5k_2025", "routine (>=20/yr) overflows within 5 km"),
                       ("n_ovf_5k_2025", "overflows within 5 km"),
                       ("dist_nearest_ovf_m_2025", "distance to nearest overflow (m)"),
                       ("dist_nearest_routine_m_2025", "distance to nearest routine spiller (m)"),
                       ("spills_5k_2024", "counted spills 2024 within 5 km")]:
        prof[col] = {"label": label,
                     "by_decile": {str(k): round(v, 3) for k, v in
                                   decile_means(df[col].to_numpy(float),
                                                df["imd_decile"].to_numpy(), w).items()}}
    out["decile_profile"] = prof
    print("\nPopulation-weighted mean by IMD decile (1 = most deprived):")
    print("  decile:            " + " ".join(f"{k:>8d}" for k in range(1, 11)))
    for col in ("spills_5k_2025", "hours_5k_2025", "routine_5k_2025", "n_ovf_5k_2025"):
        vals = prof[col]["by_decile"]
        print(f"  {col:<18} " + " ".join(f"{vals[str(k)]:8.2f}" for k in range(1, 11)))
    for col in ("dist_nearest_ovf_m_2025", "dist_nearest_routine_m_2025"):
        vals = prof[col]["by_decile"]
        print(f"  {col:<18} " + " ".join(f"{vals[str(k)]:8.0f}" for k in range(1, 11)))

    d1d10 = ratio_with_boot(df, HEADLINE_COL)
    out["d1_over_d10_ratio"] = d1d10
    print(f"\n  D1/D10 exposure ratio = {d1d10['point']:.3f}  "
          f"95% CI [{d1d10['ci95_lo']:.3f}, {d1d10['ci95_hi']:.3f}]")

    # ------------------------------------------------- zero-exposure population
    zero = {}
    for k in range(1, 11):
        m = df["imd_decile"] == k
        zero[str(k)] = round(float(w[m][df.loc[m, "n_ovf_5k_2025"].to_numpy() == 0].sum()
                                   / w[m].sum()), 4)
    out["share_population_no_overflow_within_5km_by_decile"] = zero
    print("  share of decile population with NO overflow within 5 km:")
    print("        " + " ".join(f"{zero[str(k)]:8.3f}" for k in range(1, 11)))

    # -------------------------------------------------------- robustness grid
    grid = {}
    for col in ["spills_2k_2025", "spills_5k_2025", "spills_10k_2025",
                "hours_2k_2025", "hours_5k_2025", "hours_10k_2025",
                "routine_2k_2025", "routine_5k_2025", "routine_10k_2025",
                "n_ovf_5k_2025",
                "spills_5k_2024", "hours_5k_2024", "routine_5k_2024"]:
        grid[col] = ci_with_boot(df, col, n_boot=500, seed=SEED)
    out["robustness_grid_ci"] = grid
    print("\nRobustness grid (CI, 500-replicate cluster bootstrap):")
    for k, v in grid.items():
        star = "*" if (v["ci95_lo"] > 0) or (v["ci95_hi"] < 0) else " "
        print(f"  {k:<20} {v['point']:+8.4f}  [{v['ci95_lo']:+.4f}, {v['ci95_hi']:+.4f}] {star}")

    # unweighted (area-weighted) index, to show the population weighting matters
    e = df[HEADLINE_COL].to_numpy(float)
    r = df["imd_rank"].to_numpy(float)
    ones = np.ones(len(df))
    out["headline_ci_area_weighted"] = round(conc_index(e, r, ones), 5)
    print(f"\n  same index with equal LSOA weights (not population): "
          f"{out['headline_ci_area_weighted']:+.4f}")

    with open(RESULTS / "headline.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f"\nwrote {RESULTS / 'headline.json'}")


if __name__ == "__main__":
    main()
