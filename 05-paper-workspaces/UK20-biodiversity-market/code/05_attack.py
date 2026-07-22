"""UK20 / SUS-1  G2 step 2: ATTACK the named headline statistic.

The headline named in 04_headline.py is

    H = unit-weighted mean change in district deprivation percentile between the
        permitting local planning authority and the receiving gain-site district,
        H > 0 = compensation delivered somewhere less deprived.

Two attacks, chosen as the two most obvious confounds present in this data set.

ATTACK 1  RURAL-URBAN LAND AVAILABILITY.
    Deprivation in England is an urban phenomenon and land for habitat creation
    is a rural commodity, so ANY off-site market must move units from urban to
    rural districts, and rural districts score as less deprived on the IMD
    whatever the market does.  If H is entirely the rural-urban composition of
    origins and destinations, the environmental-justice reading of H fails: it
    would be a statement about where farmland is, not about who bears the loss.
    Decompose H into a between-rural-urban-class part and a within-class part
    using the ONS Rural Urban Classification 2021 of 2024 districts, and re-run
    H restricted to allocations whose origin and destination share a class.

ATTACK 2  SUPPLIER CONCENTRATION AND PSEUDO-REPLICATION.
    The 2,350 allocations are not 2,350 independent observations: they come from
    185 gain sites held by 63 responsible bodies, one of which holds a quarter of
    the register.  If H is carried by a handful of landholdings then it describes
    those landholdings, not a market.  Leave-one-out over responsible bodies,
    gain sites and receiving districts, plus the clustered against naive interval.

SEED = 0, B = 4000 cluster-bootstrap draws.  Writes results/attack.json.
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
head = json.load(open(RES / "headline.json"))

d = a[a.in_primary].copy()
out = {"seed": SEED, "bootstrap_draws": B,
       "headline_H": head["H_primary"]["estimate"],
       "headline_ci": [head["H_primary"]["ci_lo"], head["H_primary"]["ci_hi"]]}


def wmean(x, w=None):
    x = np.asarray(x, dtype=float)
    w = np.ones(len(x)) if w is None else np.asarray(w, dtype=float)
    m = np.isfinite(x) & np.isfinite(w)
    if not m.any() or w[m].sum() == 0:
        return np.nan
    return float(np.average(x[m], weights=w[m]))


def cboot(df, value, weight="area_units", cluster="ref", B=B, seed=SEED):
    rng = np.random.default_rng(seed)
    uniq, inv = np.unique(df[cluster].to_numpy(), return_inverse=True)
    groups = [np.where(inv == k)[0] for k in range(len(uniq))]
    x = df[value].to_numpy(dtype=float)
    w = np.ones(len(df)) if weight is None else df[weight].to_numpy(dtype=float)
    draws = np.empty(B)
    for b in range(B):
        rows = np.concatenate([groups[p] for p in rng.integers(0, len(uniq), len(uniq))])
        draws[b] = wmean(x[rows], w[rows])
    return draws


def stat(label, df, value="imd_shift", weight="area_units", cluster="ref", show=True):
    est = wmean(df[value], None if weight is None else df[weight])
    dr = cboot(df, value, weight, cluster)
    lo, hi = np.percentile(dr, [2.5, 97.5])
    se = float(dr.std(ddof=1))
    p = float(2 * min((dr <= 0).mean(), (dr >= 0).mean()))
    r = {"label": label, "estimate": est, "ci_lo": float(lo), "ci_hi": float(hi),
         "se": se, "boot_p_two_sided": p, "n_rows": len(df),
         "n_clusters": int(df[cluster].nunique()),
         "units": float(df[weight].sum()) if weight else float(len(df)),
         "mde_80pct_power": float(2.802 * se)}
    if show:
        print(f"  {label:56s} {est:8.3f}  95% CI [{lo:7.3f}, {hi:7.3f}]  "
              f"p {p:.4f}  n {len(df):5d}/{df[cluster].nunique():4d}cl")
    return r


print("=== UK20 / SUS-1  G2 ATTACK on the named headline ===")
print(f"headline H = {out['headline_H']:.3f} percentile points, "
      f"95% CI [{out['headline_ci'][0]:.3f}, {out['headline_ci'][1]:.3f}]\n")

# ------------------------------------------------------------------ ATTACK 1
print("ATTACK 1  rural-urban land availability")
cls_col = "ruc21cd"
cmean = {}
for k, g in lads.groupby(cls_col):
    cmean[k] = float(np.average(g.imd_pct_popw.to_numpy(dtype=float),
                                weights=g.pop2015.to_numpy(dtype=float)))
flagmean = {}
for k, g in lads.groupby("ruc_flag"):
    flagmean[k] = float(np.average(g.imd_pct_popw.to_numpy(dtype=float),
                                   weights=g.pop2015.to_numpy(dtype=float)))
out["ruc_class_mean_imd_pct"] = cmean
out["ruc_flag_mean_imd_pct"] = flagmean
print("  national population-weighted deprivation percentile by rural-urban class:")
for k in sorted(cmean):
    print(f"      {k}  {cmean[k]:6.2f}   "
          f"({int((lads[cls_col] == k).sum())} districts)")
print(f"  and by the coarse flag: " +
      ", ".join(f"{k} {v:.2f}" for k, v in sorted(flagmean.items())))

for lab, col, mp in (("RUC21 8-class", "ruc_cd", cmean), ("urban/rural flag", "ruc", flagmean)):
    d[f"c_orig_{lab}"] = d[f"orig_{col}"].map(mp)
    d[f"c_dest_{lab}"] = d[f"dest_{col}"].map(mp)
    d[f"between_{lab}"] = d[f"c_dest_{lab}"] - d[f"c_orig_{lab}"]
    d[f"within_{lab}"] = d["imd_shift"] - d[f"between_{lab}"]

print("\n  decomposition of H (between-class composition + within-class residual):")
att1 = {}
for lab in ("RUC21 8-class", "urban/rural flag"):
    b = stat(f"H_between, {lab}", d, f"between_{lab}")
    w = stat(f"H_within,  {lab}", d, f"within_{lab}")
    att1[lab] = {"between": b, "within": w,
                 "between_share_of_H": b["estimate"] / out["headline_H"],
                 "within_share_of_H": w["estimate"] / out["headline_H"]}
    print(f"      {lab}: between accounts for "
          f"{100 * b['estimate'] / out['headline_H']:.1f}% of H, "
          f"within for {100 * w['estimate'] / out['headline_H']:.1f}%")

print("\n  H restricted to allocations that do not change rural-urban class:")
same8 = d[d.orig_ruc_cd == d.dest_ruc_cd]
sameflag = d[d.orig_ruc == d.dest_ruc]
att1["same_RUC21_class"] = stat("H | same RUC21 class", same8)
att1["same_urban_rural_flag"] = stat("H | same urban/rural flag", sameflag)
att1["same_RUC21_and_cross_district"] = stat(
    "H | same RUC21 class and cross-district", same8[same8.cross_lad == 1])
att1["cross_district_only"] = stat("H | cross-district (any class)", d[d.cross_lad == 1])

print("\n  H by origin type:")
for k in ("Urban", "Rural"):
    att1[f"origin_{k}"] = stat(f"H | origin district is {k}", d[d.orig_ruc == k])

flow = (d.groupby([d.orig_ruc, d.dest_ruc])["area_units"].sum()
        / d.area_units.sum() * 100).round(2)
out["unit_flow_shares_pct"] = {f"{k[0]}->{k[1]}": float(v) for k, v in flow.items()}
print("\n  share of area units by rural-urban flow:")
for k, v in flow.items():
    print(f"      {k[0]:5s} -> {k[1]:5s}  {v:5.2f}%")
out["attack1_rural_urban"] = att1

# ------------------------------------------------------------------ ATTACK 2
print("\nATTACK 2  supplier concentration and pseudo-replication")
tot = d.area_units.sum()
by_body = d.groupby("body").area_units.sum().sort_values(ascending=False)
by_site = d.groupby("ref").area_units.sum().sort_values(ascending=False)
by_dest = d.groupby("dest_nm").area_units.sum().sort_values(ascending=False)
out["top_body_unit_share_pct"] = float(100 * by_body.iloc[0] / tot)
out["top5_body_unit_share_pct"] = float(100 * by_body.iloc[:5].sum() / tot)
out["top_site_unit_share_pct"] = float(100 * by_site.iloc[0] / tot)
out["top5_site_unit_share_pct"] = float(100 * by_site.iloc[:5].sum() / tot)
out["top_dest_district_unit_share_pct"] = float(100 * by_dest.iloc[0] / tot)
print(f"  top responsible body holds {out['top_body_unit_share_pct']:.1f}% of allocated "
      f"area units ({by_body.index[0]}); top five {out['top5_body_unit_share_pct']:.1f}%")
print(f"  top gain site holds {out['top_site_unit_share_pct']:.1f}%; "
      f"top five {out['top5_site_unit_share_pct']:.1f}%")
print(f"  top receiving district holds {out['top_dest_district_unit_share_pct']:.1f}% "
      f"({by_dest.index[0]})")

loo = {}
for dim, series, col in (("responsible body", by_body, "body"),
                         ("gain site", by_site, "ref"),
                         ("receiving district", by_dest, "dest_nm")):
    print(f"\n  leave-one-out over the ten largest by {dim}:")
    rows = []
    for k in series.index[:10]:
        sub = d[d[col] != k]
        r = stat(f"drop {str(k)[:44]}", sub, show=True)
        r["dropped"] = str(k)
        r["dropped_unit_share_pct"] = float(100 * series[k] / tot)
        rows.append(r)
    loo[dim] = rows
    ests = [r["estimate"] for r in rows]
    sign_flips = sum(1 for e in ests if e <= 0)
    cross_zero = sum(1 for r in rows if r["ci_lo"] <= 0 <= r["ci_hi"])
    print(f"      range of H across the ten drops: {min(ests):.3f} to {max(ests):.3f}; "
          f"{sign_flips} non-positive; {cross_zero}/10 intervals contain zero")
    loo[dim + "_summary"] = {"min": float(min(ests)), "max": float(max(ests)),
                             "n_nonpositive": sign_flips, "n_ci_contains_zero": cross_zero}
out["attack2_concentration"] = loo

# single most influential unit in each dimension
infl = {}
for dim, col in (("body", "body"), ("site", "ref"), ("dest_district", "dest_nm")):
    deltas = {}
    for k in d[col].dropna().unique():
        sub = d[d[col] != k]
        if len(sub) < 100:
            continue
        deltas[str(k)] = wmean(sub.imd_shift, sub.area_units) - out["headline_H"]
    worst = min(deltas, key=lambda k: deltas[k])
    best = max(deltas, key=lambda k: deltas[k])
    infl[dim] = {"largest_downward_delta": {"unit": worst, "delta_H": deltas[worst],
                                            "H_without": out["headline_H"] + deltas[worst]},
                 "largest_upward_delta": {"unit": best, "delta_H": deltas[best],
                                          "H_without": out["headline_H"] + deltas[best]}}
    print(f"\n  most influential single {dim}: removing {worst} moves H by "
          f"{deltas[worst]:+.3f} to {out['headline_H'] + deltas[worst]:.3f}; "
          f"removing {best} moves it {deltas[best]:+.3f} to "
          f"{out['headline_H'] + deltas[best]:.3f}")
out["single_unit_influence"] = infl

out["naive_vs_clustered_se_ratio"] = (head["H_primary"]["se"] /
                                      head["H_naive_iid"]["se"])

# sample-definition check: does dropping the 69 allocations whose planning
# authority spans several districts matter?  The wide variant puts them back with
# a population-weighted origin.
print("\nSAMPLE-DEFINITION CHECK")
wide = a[a.in_wide].copy()
out["H_wide_origin_sample"] = stat("H on all 2419 allocations (wide origin)",
                                   wide, "imd_shift_wide")

# ------------------------------------------------------------------ verdict
print("\n" + "=" * 76)
H = out["headline_H"]
w8 = att1["RUC21 8-class"]["within"]
s8 = att1["same_RUC21_class"]
loo_min = min(loo["responsible body_summary"]["min"], loo["gain site_summary"]["min"],
              loo["receiving district_summary"]["min"])
zero_cross = (loo["responsible body_summary"]["n_ci_contains_zero"] +
              loo["gain site_summary"]["n_ci_contains_zero"] +
              loo["receiving district_summary"]["n_ci_contains_zero"])

survives_1 = (w8["ci_lo"] > 0) and (s8["ci_lo"] > 0)
survives_2 = (loo_min > 0) and (zero_cross == 0)
if survives_1 and survives_2:
    verdict = "SURVIVES"
elif (w8["estimate"] <= 0) or (s8["estimate"] <= 0) or (loo_min <= 0):
    verdict = "OVERTURNED"
else:
    verdict = "WEAKENED"
out["attack_verdict"] = verdict
out["verdict_inputs"] = {
    "within_class_estimate": w8["estimate"], "within_class_ci": [w8["ci_lo"], w8["ci_hi"]],
    "within_class_mde": w8["mde_80pct_power"],
    "same_class_estimate": s8["estimate"], "same_class_ci": [s8["ci_lo"], s8["ci_hi"]],
    "same_class_mde": s8["mde_80pct_power"],
    "loo_min_H": loo_min, "loo_intervals_containing_zero": zero_cross}
print(f"ATTACK OUTCOME: {verdict}")
print(f"  attack 1: within-class component {w8['estimate']:.3f} "
      f"[{w8['ci_lo']:.3f}, {w8['ci_hi']:.3f}] of a headline {H:.3f}; "
      f"same-class subsample {s8['estimate']:.3f} "
      f"[{s8['ci_lo']:.3f}, {s8['ci_hi']:.3f}] "
      f"(MDE at 80% power {s8['mde_80pct_power']:.3f})")
print(f"  attack 2: leave-one-out H never falls below {loo_min:.3f}; "
      f"{zero_cross}/30 leave-one-out intervals contain zero")
print("=" * 76)

(RES / "attack.json").write_text(json.dumps(out, indent=1))
print(f"wrote {RES/'attack.json'}")
