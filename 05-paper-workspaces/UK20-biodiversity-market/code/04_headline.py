"""UK20 / SUS-1  G2 step 1: NAME and COMPUTE the abstract-carrying statistic.

THE NAMED HEADLINE STATISTIC (fixed before any robustness work, and before the
attack in 05_attack.py):

    H  =  the biodiversity-unit-weighted mean change in district deprivation
          percentile between the local planning authority that permitted a
          development and the district in which its off-site compensation is
          registered.

          H = sum_i w_i (p_dest,i - p_orig,i) / sum_i w_i

    w_i     allocated area biodiversity units on allocation i
    p       population-weighted mean IMD 2019 national percentile of the
            district's LSOAs, 0 = most deprived, 100 = least deprived

    H > 0 means statutory biodiversity compensation is delivered in districts
    LESS deprived than the ones that granted the permission: the displacement
    the pre-mandate modelling literature warned about.

Uncertainty is a cluster bootstrap over gain sites, because 2,350 allocations
come from at most 189 registered sites; SEED = 0, B = 4000.

Also computes the two supporting spatial facts that share the abstract: the
share of units delivered outside the permitting district, and the displacement
distance.  Writes results/headline.json.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 0
B = 4000
ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "results"
a = pd.read_parquet(ROOT / "data" / "processed" / "allocations.parquet")
lads = pd.read_parquet(ROOT / "data" / "processed" / "lads.parquet")

d = a[a.in_primary].copy()
out = {"seed": SEED, "bootstrap_draws": B}

print("=== UK20 / SUS-1  headline statistic ===\n")
print(f"analysis sample  {len(d)} allocations | {d.ref.nunique()} gain sites | "
      f"{d.body.nunique()} responsible bodies | {d.orig_lad24cd.nunique()} permitting "
      f"districts | {d.site_lad24cd.nunique()} receiving districts")
print(f"allocated units  area {d.area_units.sum():.2f}, hedgerow {d.hedge_units.sum():.2f}, "
      f"watercourse {d.wc_units.sum():.2f}\n")
out["n_allocations"] = len(d)
out["n_sites"] = int(d.ref.nunique())
out["n_bodies"] = int(d.body.nunique())
out["n_origin_districts"] = int(d.orig_lad24cd.nunique())
out["n_destination_districts"] = int(d.site_lad24cd.nunique())
out["area_units"] = float(d.area_units.sum())
out["hedgerow_units"] = float(d.hedge_units.sum())
out["watercourse_units"] = float(d.wc_units.sum())


def wmean(x, w):
    w = np.asarray(w, dtype=float)
    x = np.asarray(x, dtype=float)
    m = np.isfinite(x) & np.isfinite(w)
    if w[m].sum() == 0:
        return np.nan
    return float(np.average(x[m], weights=w[m]))


def cluster_boot(df, value, weight, cluster, B=B, seed=SEED):
    """Bootstrap the weighted mean by resampling whole clusters."""
    rng = np.random.default_rng(seed)
    keys = df[cluster].to_numpy()
    uniq, inv = np.unique(keys, return_inverse=True)
    idx_by_cluster = [np.where(inv == k)[0] for k in range(len(uniq))]
    x = df[value].to_numpy(dtype=float)
    w = df[weight].to_numpy(dtype=float) if weight else np.ones(len(df))
    draws = np.empty(B)
    for b in range(B):
        pick = rng.integers(0, len(uniq), len(uniq))
        rows = np.concatenate([idx_by_cluster[p] for p in pick])
        draws[b] = wmean(x[rows], w[rows])
    return draws


def report(name, df, value, weight, cluster):
    est = wmean(df[value], df[weight] if weight else np.ones(len(df)))
    draws = cluster_boot(df, value, weight, cluster)
    lo, hi = np.percentile(draws, [2.5, 97.5])
    se = float(draws.std(ddof=1))
    p = float(2 * min((draws <= 0).mean(), (draws >= 0).mean()))
    print(f"  {name:52s} {est:8.3f}   95% CI [{lo:7.3f}, {hi:7.3f}]  "
          f"se {se:6.3f}  boot p {p:.4f}  ({df[cluster].nunique()} clusters)")
    return {"estimate": est, "ci_lo": float(lo), "ci_hi": float(hi), "se": se,
            "boot_p_two_sided": p, "n_rows": len(df),
            "n_clusters": int(df[cluster].nunique()),
            "mde_80pct_power": float(2.802 * se)}


print("HEADLINE  H = unit-weighted mean shift in district deprivation percentile")
print("          (positive = compensation lands in a LESS deprived district)\n")
out["H_primary"] = report("H, weighted by allocated area units [HEADLINE]",
                          d, "imd_shift", "area_units", "ref")
out["H_total_units"] = report("H, weighted by all allocated units",
                              d, "imd_shift", "total_units", "ref")
out["H_unweighted"] = report("H, one row per allocation (unweighted)",
                             d, "imd_shift", None, "ref")

# per-site version: each gain site contributes its own unit-weighted mean once
site = (d.groupby("ref")
         .apply(lambda g: pd.Series({
             "imd_shift": wmean(g.imd_shift, g.area_units if g.area_units.sum() > 0
                                else np.ones(len(g))),
             "body": g.body.iloc[0],
             "area_units": g.area_units.sum()}), include_groups=False)
         .reset_index())
out["H_per_site"] = report("H, one row per gain site (equal site weight)",
                           site, "imd_shift", None, "ref")
out["H_per_site_body_clustered"] = report("H, per gain site, clustered on responsible body",
                                          site, "imd_shift", None, "body")
print()

# naive iid interval, for contrast with the clustered one
rng = np.random.default_rng(SEED)
x = d.imd_shift.to_numpy(dtype=float)
w = d.area_units.to_numpy(dtype=float)
naive = np.empty(B)
for b in range(B):
    p_ = rng.integers(0, len(d), len(d))
    naive[b] = wmean(x[p_], w[p_])
nlo, nhi = np.percentile(naive, [2.5, 97.5])
out["H_naive_iid"] = {"estimate": out["H_primary"]["estimate"],
                      "ci_lo": float(nlo), "ci_hi": float(nhi),
                      "se": float(naive.std(ddof=1))}
print(f"  naive iid bootstrap over allocations           "
      f"{out['H_primary']['estimate']:8.3f}   95% CI [{nlo:7.3f}, {nhi:7.3f}]  "
      f"se {naive.std(ddof=1):6.3f}")
print(f"  clustering on gain site widens the interval by a factor of "
      f"{out['H_primary']['se'] / naive.std(ddof=1):.2f}\n")

# direction of travel and the levels behind the difference
share_up = wmean(d.imd_shift > 0, d.area_units) * 100
share_up_n = float((d.imd_shift > 0).mean() * 100)
out["share_units_to_less_deprived_pct"] = share_up
out["share_allocations_to_less_deprived_pct"] = share_up_n
out["mean_origin_imd_pct_unitw"] = wmean(d.orig_imd_pct, d.area_units)
out["mean_dest_imd_pct_unitw"] = wmean(d.dest_imd_pct, d.area_units)
out["median_origin_imd_pct"] = float(d.orig_imd_pct.median())
out["median_dest_imd_pct"] = float(d.dest_imd_pct.median())
def wquantile(x, w, q):
    x = np.asarray(x, dtype=float)
    w = np.asarray(w, dtype=float)
    m = np.isfinite(x) & np.isfinite(w) & (w > 0)
    x, w = x[m], w[m]
    o = np.argsort(x)
    x, w = x[o], w[o]
    c = np.cumsum(w) - 0.5 * w
    return float(np.interp(q * w.sum(), c, x))


out["median_shift_allocations"] = float(d.imd_shift.median())
out["median_shift_unitw"] = wquantile(d.imd_shift, d.area_units, 0.5)
out["q25_shift_unitw"] = wquantile(d.imd_shift, d.area_units, 0.25)
out["q75_shift_unitw"] = wquantile(d.imd_shift, d.area_units, 0.75)
pos = d[d.imd_shift > 0]
neg = d[d.imd_shift < 0]
out["mean_shift_when_positive_unitw"] = wmean(pos.imd_shift, pos.area_units)
out["mean_shift_when_negative_unitw"] = wmean(neg.imd_shift, neg.area_units)

print("SHAPE OF THE SHIFT DISTRIBUTION (the mean is not the median)")
print(f"  unit-weighted median shift                       "
      f"{out['median_shift_unitw']:.2f}  "
      f"(quartiles {out['q25_shift_unitw']:.2f} to {out['q75_shift_unitw']:.2f})")
print(f"  median shift over allocations                    "
      f"{out['median_shift_allocations']:.2f}")
print(f"  mean shift among units that move up (less deprived)   "
      f"{out['mean_shift_when_positive_unitw']:.2f}")
print(f"  mean shift among units that move down (more deprived) "
      f"{out['mean_shift_when_negative_unitw']:.2f}\n")

print("LEVELS")
print(f"  unit-weighted mean deprivation percentile, permitting district  "
      f"{out['mean_origin_imd_pct_unitw']:.2f}")
print(f"  unit-weighted mean deprivation percentile, receiving district   "
      f"{out['mean_dest_imd_pct_unitw']:.2f}")
print(f"  share of area units delivered in a LESS deprived district       "
      f"{share_up:.1f}%")
print(f"  share of allocations delivered in a LESS deprived district      "
      f"{share_up_n:.1f}%")
print(f"  England district deprivation percentile spans "
      f"{lads.imd_pct_popw.min():.1f} to {lads.imd_pct_popw.max():.1f} "
      f"(sd {lads.imd_pct_popw.std():.1f}), so H is "
      f"{out['H_primary']['estimate'] / lads.imd_pct_popw.std():.2f} district sd\n")
out["lad_imd_pct_sd"] = float(lads.imd_pct_popw.std())
out["H_in_district_sd"] = float(out["H_primary"]["estimate"] / lads.imd_pct_popw.std())

# supporting spatial facts
cross = d.cross_lad.astype(float)
out["share_units_outside_permitting_district_pct"] = wmean(cross, d.area_units) * 100
out["share_allocations_outside_permitting_district_pct"] = float(cross.mean() * 100)
out["median_distance_km"] = float(d.dist_km.median())
out["unitw_mean_distance_km"] = wmean(d.dist_km, d.area_units)
out["p90_distance_km"] = float(d.dist_km.quantile(0.90))
out["share_units_over_50km_pct"] = wmean(d.dist_km > 50, d.area_units) * 100
print("SUPPORTING SPATIAL FACTS")
print(f"  area units delivered outside the permitting district  "
      f"{out['share_units_outside_permitting_district_pct']:.1f}%")
print(f"  allocations outside the permitting district           "
      f"{out['share_allocations_outside_permitting_district_pct']:.1f}%")
print(f"  median displacement distance                          "
      f"{out['median_distance_km']:.1f} km  "
      f"(unit-weighted mean {out['unitw_mean_distance_km']:.1f} km, "
      f"p90 {out['p90_distance_km']:.1f} km)")
print(f"  area units travelling more than 50 km                 "
      f"{out['share_units_over_50km_pct']:.1f}%")

RES.mkdir(exist_ok=True)
(RES / "headline.json").write_text(json.dumps(out, indent=1))
print(f"\nwrote {RES/'headline.json'}")
