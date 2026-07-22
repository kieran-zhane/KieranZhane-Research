"""UK27 / SUS-3 step 11: fragility of the redesigned headline.

Step 10 attacked the headline on the two named confounds and, by the
pre-registered rule, it survived. That rule tests the POINT ESTIMATE against
confounding. It does not test whether the inference itself is sound, and the
headline's z is only about -2.3, which is exactly the region where a result
lives or dies on the standard error rather than on the coefficient.

So this script attacks the inference and the functional form instead. Nothing
here is a repair: every test below can only weaken the headline, none can
strengthen it, and all of them are reported whatever they show.

    F1  WITHIN-STRATUM PERMUTATION TEST. The deprivation rank is permuted
        inside each stratum, which is the exact null of "the operator's
        remedial choices are unrelated to who lives around the asset, given
        operator, settlement type and spill band". This gives a p-value that
        does not depend on the cluster bootstrap being well specified.
        Permutation is done both freely within stratum and by whole catchment
        blocks, the latter preserving spatial correlation under the null.

    F2  CLUSTERING LEVEL. The headline clusters on 2,338 WFD catchments.
        Deprivation and capital planning are correlated at a coarser scale than
        that. The interval is recomputed clustering on local authority district
        (317) and on catchment-within-company, and reported at every level.

    F3  LEAVE-ONE-COMPANY-OUT. Ten operators, and the design is within
        operator. If one company's reporting behaviour carries the whole
        result the finding is about that company, not about England.

    F4  SHAPE. The slope index is a linear summary. The within-stratum
        deviation is reported by deprivation decile, and a linear-in-rank model
        is tested against unrestricted decile dummies. If the pattern is not
        monotone the linear index is a bad summary of it whatever its p-value.

    F5  RADIUS. The deprivation of the surroundings is recomputed at 2 km and
        10 km instead of 5 km.

    F6  MEASUREMENT EQUITY (a separate, self-contained question). Is the
        monitoring record itself less complete where deprivation is higher?
        The outcome is the EA's own threshold, monitor operational for less
        than 90 per cent of the reporting period, within the same strata. If
        deprived areas are less monitored then every spill statistic in this
        literature is biased where it matters most.

Input : data/processed/regaction_panel.csv.gz, results/headline_alloc.json
Output: results/fragility_alloc.json
Deterministic, SEED=0, no network.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fe import (boot_summary, cluster_bootstrap, demean, excludes_zero,  # noqa: E402
                fe_slope, frac_rank)

_head_mod = __import__("09_headline_alloc")
prep, strata_codes, run_sii = _head_mod.prep, _head_mod.strata_codes, _head_mod.run_sii

SEED = 0
N_PERM = 5000
ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
RESULTS = ROOT / "results"
KEYS = ["wasc", "ruc2", "spill_band"]


def sii(d, outcome, keys):
    y = d[outcome].to_numpy(float)
    r = d["R"].to_numpy(float)
    g, ng = strata_codes(d, keys)
    return fe_slope(y, r, g, ng)


def permutation_test(d, outcome, keys, block=None, n_perm=N_PERM, seed=SEED):
    """Permute R within strata (optionally in whole `block` units) under H0."""
    rng = np.random.default_rng(seed)
    dd = d.dropna(subset=[outcome]).reset_index(drop=True)
    y = dd[outcome].to_numpy(float)
    r = dd["R"].to_numpy(float)
    g, ng = strata_codes(dd, keys)
    obs = fe_slope(y, r, g, ng)
    if block is None:
        units = np.arange(len(dd))
        unit_r = r.copy()
        unit_of_row = units
    else:
        b, nb = pd.factorize(dd[block].astype(str))
        unit_of_row = b
        # a block's deprivation is its mean rank; blocks are permuted whole
        unit_r = np.bincount(b, weights=r, minlength=len(nb)) / np.bincount(b, minlength=len(nb))
        units = np.arange(len(nb))
    null = np.empty(n_perm)
    for i in range(n_perm):
        perm_unit_r = rng.permutation(unit_r)
        null[i] = fe_slope(y, perm_unit_r[unit_of_row], g, ng)
    p_two = float((np.abs(null) >= abs(obs)).mean())
    return {
        "observed_pp": round(obs * 100, 4),
        "null_mean_pp": round(float(null.mean() * 100), 4),
        "null_sd_pp": round(float(null.std(ddof=1) * 100), 4),
        "null_p2.5_pp": round(float(np.percentile(null, 2.5) * 100), 4),
        "null_p97.5_pp": round(float(np.percentile(null, 97.5) * 100), 4),
        "p_value_two_sided": round(p_two, 5),
        "n_perm": int(n_perm),
        "block": block or "row (free within stratum)",
    }


def sii_clustered(d, outcome, keys, cluster_col, n_boot=1000, seed=SEED):
    dd = d.dropna(subset=[outcome]).reset_index(drop=True)
    y = dd[outcome].to_numpy(float)
    r = dd["R"].to_numpy(float)
    g, _ = strata_codes(dd, keys)

    def stat(rows):
        u, gi = np.unique(g[rows], return_inverse=True)
        return fe_slope(y[rows], r[rows], gi, len(u))

    point = sii(dd, outcome, keys)
    vals = cluster_bootstrap(stat, dd[cluster_col].astype(str).to_numpy(),
                             n_boot=n_boot, seed=seed)
    res = boot_summary(point, vals)
    res["cluster"] = cluster_col
    res["n_clusters"] = int(dd[cluster_col].astype(str).nunique())
    res["n"] = int(len(dd))
    return res


def main():
    print("=" * 78)
    print("UK27 / SUS-3  step 11  FRAGILITY of the redesigned headline")
    print("=" * 78)
    panel = pd.read_csv(PROC / "regaction_panel.csv.gz", low_memory=False)
    d = prep(panel)
    d["lad"] = d["lad_code"].fillna("NA").astype(str)
    d["catch_co"] = d["catchment"].astype(str) + "|" + d["wasc"].astype(str)
    head = json.loads((RESULTS / "headline_alloc.json").read_text())
    H = head["HEADLINE_sii_improvement_2025"]
    print(f"headline SII = {H['point']:+.3f} pp [{H['ci95_lo']:+.3f}, {H['ci95_hi']:+.3f}]"
          f"  z={H['z']}")
    out = {"seed": SEED, "headline": H}

    # ------------------------------------------------------------------ F1
    print("\nF1  within-stratum permutation test (exact null)")
    p_free = permutation_test(d, "any_improvement", KEYS)
    p_block = permutation_test(d, "any_improvement", KEYS, block="cluster")
    out["F1_permutation"] = {"free_within_stratum": p_free, "catchment_blocks": p_block}
    for tag, p in (("free within stratum", p_free), ("catchment blocks", p_block)):
        print(f"  {tag:<24} obs={p['observed_pp']:+.3f} pp  null sd={p['null_sd_pp']:.3f}  "
              f"null 95% [{p['null_p2.5_pp']:+.3f}, {p['null_p97.5_pp']:+.3f}]  "
              f"p={p['p_value_two_sided']:.4f}")

    # ------------------------------------------------------------------ F2
    print("\nF2  clustering level")
    cl = {}
    for c in ("cluster", "catch_co", "lad"):
        cl[c] = sii_clustered(d, "any_improvement", KEYS, c)
        print(f"  cluster on {c:<10} ({cl[c]['n_clusters']:>5,} units)  "
              f"SII={cl[c]['point']:+.3f} pp [{cl[c]['ci95_lo']:+.3f}, {cl[c]['ci95_hi']:+.3f}]  "
              f"se={cl[c]['boot_se']:.3f}  excl0={excludes_zero(cl[c])}")
    out["F2_clustering"] = cl

    # ------------------------------------------------------------------ F3
    print("\nF3  leave-one-company-out")
    loo = {}
    for co in sorted(d["wasc"].unique()):
        sub = d[d["wasc"] != co].reset_index(drop=True)
        r = run_sii(sub, "any_improvement", KEYS, n_boot=400)
        loo[str(co)] = {"dropped": str(co), "n_remaining": r["n"],
                        "point": r["point"], "ci95_lo": r["ci95_lo"],
                        "ci95_hi": r["ci95_hi"],
                        "excludes_zero": bool(excludes_zero(r))}
        own = d[d["wasc"] == co]
        loo[str(co)]["n_dropped"] = int(len(own))
        loo[str(co)]["dropped_improvement_rate_pct"] = round(
            float(own["any_improvement"].mean() * 100), 2)
        print(f"  drop {str(co)[:26]:<26} (n={len(own):>5,}, impr "
              f"{loo[str(co)]['dropped_improvement_rate_pct']:>5.1f}%)  "
              f"SII={r['point']:+7.3f} [{r['ci95_lo']:+7.3f}, {r['ci95_hi']:+7.3f}] "
              f"excl0={excludes_zero(r)}")
    out["F3_leave_one_company_out"] = loo
    pts = [v["point"] for v in loo.values()]
    n_excl = sum(v["excludes_zero"] for v in loo.values())
    out["F3_summary"] = {"min_point": min(pts), "max_point": max(pts),
                         "n_specs_excluding_zero": int(n_excl), "n_specs": len(pts)}
    print(f"  range {min(pts):+.3f} to {max(pts):+.3f} pp; "
          f"{n_excl} of {len(pts)} leave-one-out fits exclude zero")

    # ------------------------------------------------------------------ F4
    print("\nF4  shape: is the gradient monotone?")
    y = d["any_improvement"].to_numpy(float)
    g, ng = strata_codes(d, KEYS)
    yd = demean(y, g, ng)
    dec = pd.qcut(d["R"], 10, labels=False)
    shape = {}
    for k in range(10):
        m = (dec == k).to_numpy()
        shape[k + 1] = {"n": int(m.sum()),
                        "raw_rate_pct": round(float(y[m].mean() * 100), 2),
                        "within_stratum_dev_pp": round(float(yd[m].mean() * 100), 3),
                        "mean_imd_5k": round(float(d.loc[m, "imd_5k"].mean()), 2)}
        print(f"  decile {k+1:>2} (IMD {shape[k+1]['mean_imd_5k']:>5.1f})  n={shape[k+1]['n']:>5,}  "
              f"raw={shape[k+1]['raw_rate_pct']:>6.2f}%  "
              f"within-stratum dev={shape[k+1]['within_stratum_dev_pp']:+6.2f} pp")
    devs = np.array([shape[k]["within_stratum_dev_pp"] for k in range(1, 11)])
    # Spearman rank correlation of the decile deviation with the decile index
    rk = np.arange(1, 11, dtype=float)
    dr = pd.Series(devs).rank().to_numpy()
    rho = float(np.corrcoef(rk, dr)[0, 1])
    # linear-in-rank restriction vs unrestricted decile dummies (weighted R2 gain)
    rd = demean(d["R"].to_numpy(float), g, ng)
    b_lin = fe_slope(y, d["R"].to_numpy(float), g, ng)
    ss_tot = float((yd ** 2).sum())
    ss_lin = float(((yd - b_lin * rd) ** 2).sum())
    D = np.column_stack([demean((dec == k).astype(float).to_numpy(), g, ng)
                         for k in range(1, 10)])
    coef, *_ = np.linalg.lstsq(D, yd, rcond=None)
    ss_dum = float(((yd - D @ coef) ** 2).sum())
    n, q = len(y), 8
    f_stat = ((ss_lin - ss_dum) / q) / (ss_dum / (n - ng - 9))
    out["F4_shape"] = {
        "by_decile": shape,
        "spearman_rho_dev_vs_decile": round(rho, 4),
        "n_sign_changes_in_deviation": int((np.diff(np.sign(devs)) != 0).sum()),
        "r2_linear_in_rank": round(1 - ss_lin / ss_tot, 6),
        "r2_decile_dummies": round(1 - ss_dum / ss_tot, 6),
        "F_linear_vs_dummies": round(float(f_stat), 3),
        "note": "F is indicative only; it assumes independence and the design is clustered",
    }
    print(f"  Spearman(rank of deviation, decile) = {rho:+.3f}; "
          f"sign changes across deciles = {out['F4_shape']['n_sign_changes_in_deviation']}")
    print(f"  within-stratum R2: linear-in-rank {out['F4_shape']['r2_linear_in_rank']:.5f} "
          f"vs decile dummies {out['F4_shape']['r2_decile_dummies']:.5f}")

    # ------------------------------------------------------------------ F5
    print("\nF5  radius of the surroundings")
    rad = {}
    for col, lab in (("imd_2k", "2 km"), ("imd_5k", "5 km"), ("imd_10k", "10 km")):
        dd = prep(panel, dep=col)
        rad[col] = run_sii(dd, "any_improvement", KEYS, n_boot=1000)
        print(f"  {lab:<6} SII={rad[col]['point']:+7.3f} pp "
              f"[{rad[col]['ci95_lo']:+7.3f}, {rad[col]['ci95_hi']:+7.3f}] "
              f"excl0={excludes_zero(rad[col])}")
    out["F5_radius"] = rad

    # ------------------------------------------------------------------ F6
    print("\nF6  measurement equity: is the monitoring record less complete "
          "where deprivation is higher?")
    allo = panel[panel["year"] == 2025].copy()
    allo = allo.dropna(subset=["edm_below90", "imd_5k", "spill_count"]).reset_index(drop=True)
    allo["ruc2"] = allo["RUC11CD"].fillna("NA").str[0].map(
        lambda c: "urban" if c in ("A", "B", "C") else ("rural" if c in ("D", "E", "F") else "NA"))
    allo["spill_band"] = pd.cut(allo["spill_count"], bins=[0, 10, 20, 40, 60, np.inf],
                                right=False, labels=["0-9", "10-19", "20-39", "40-59", "60+"]).astype(str)
    allo["cluster"] = np.where(allo["catchment"].fillna("").astype(str).str.len() > 0,
                               "C:" + allo["catchment"].astype(str),
                               "L:" + allo["lad_code"].fillna("NA").astype(str))
    allo["R"] = frac_rank(allo["imd_5k"].to_numpy(float))
    mon = {}
    mon["below90_all_overflows"] = run_sii(allo, "edm_below90", KEYS, n_boot=1000)
    allo["uptime"] = allo["pct_operational"].astype(float) / 100.0
    mon["uptime_all_overflows"] = run_sii(allo.dropna(subset=["uptime"]).reset_index(drop=True),
                                          "uptime", KEYS, n_boot=1000)
    for k, v in mon.items():
        print(f"  {k:<28} n={v['n']:>6,} base={v['outcome_mean_pct']:>6.2f}%  "
              f"SII={v['point']:+7.3f} pp [{v['ci95_lo']:+7.3f}, {v['ci95_hi']:+7.3f}] "
              f"excl0={excludes_zero(v)}  MDE={v['mde_80pct_power']:.3f}")
    out["F6_measurement_equity"] = mon

    with open(RESULTS / "fragility_alloc.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f"\nwrote {RESULTS / 'fragility_alloc.json'}")


if __name__ == "__main__":
    main()
