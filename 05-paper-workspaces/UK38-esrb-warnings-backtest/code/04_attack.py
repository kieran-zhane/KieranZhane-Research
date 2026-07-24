"""UK-38 G2: the two pre-specified attacks on the named statistic.

Attack 1 (selection-on-boom): warnings target credit-fuelled booms, so the
warned set is selected on exactly the indicators the ESRB scoreboard
carries. The contrast is recomputed conditional on pre-warning boom
intensity (2015-2021 house price growth; 2015-2021 household debt-to-GDP
change, the scoreboard-family leverage indicator). If the contrast dies
under this conditioning, that IS the finding: the warnings identified
booms but added no incremental information about realised distress.

Attack 2 (mean reversion from starting levels): the control group is
dominated by GFC-legacy high-NPL countries still running down defaulted
stock (control median starting share 2.38 pct vs warned 0.88 pct), so the
raw difference in changes is entangled with reversion. The contrast is
recomputed conditional on the starting defaulted-share level, and in a
variant on the 2020Q1-2021Q4 pre-window trend.

Then both together, then both plus the experienced-shock conditioners
(pre-specified attack i in the SPEC): the 2021-2024 house-price path and
the policy-rate rise (euro members mapped to the ECB; the euro-area
outstanding-mortgage-rate variant runs on the MIR subsample).

Inference: Freedman-Lane label permutation (100,000 draws, SEED=0) on the
warned coefficient, run on levels and on rank-transformed data; jackknife
influence; thin-cell and SILC-substitution robustness. The least
favourable defensible cut is flagged for the abstract per standing rule.
"""

import json
import os

import numpy as np
import pandas as pd
from scipy import stats

from g2_common import SEED, fl_permutation_p, ols

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROC = os.path.join(BASE, "data", "processed")
RESULTS = os.path.join(BASE, "results")

panel = pd.read_csv(os.path.join(PROC, "analysis_panel.csv"), index_col=0)
out = {"paper": "UK38", "gate": "G2-attack", "seed": SEED, "n_perm": 100000}

BOOM = ["boom_hpi_15_21", "d_hh_debt_15_21"]
LEVEL = ["eba_t0_share_pct"]
SHOCK = ["hpi_21_24", "d_policy_pp"]

SPECS = [
    ("S0_unconditional", []),
    ("S1_boom", BOOM),
    ("S2_level", LEVEL),
    ("S2b_pretrend", ["d_pre_pp"]),
    ("S3_boom_plus_level", BOOM + LEVEL),
    ("S4_full", BOOM + LEVEL + SHOCK),
]


def run_ladder(df, ycol, specs, label, level_map=None):
    """OLS + FL permutation, levels and ranks, for each spec."""
    res = {}
    print(f"\n== {label} (outcome {ycol})")
    for name, ctrls in specs:
        cols = [ycol, "warned"] + ctrls
        dd = df[cols].dropna()
        y = dd[ycol].to_numpy(float)
        wv = dd["warned"].to_numpy(float)
        Z = dd[ctrls].to_numpy(float) if ctrls else None
        beta, se, t, p = fl_permutation_p(y, wv, Z)
        # rank version (partial Spearman analogue): rank everything
        yr = stats.rankdata(y)
        Zr = (np.column_stack([stats.rankdata(dd[c]) for c in ctrls])
              if ctrls else None)
        rb, rse, rt, rp = fl_permutation_p(yr, wv, Zr, seed=SEED)
        nw = int(dd["warned"].sum())
        res[name] = {
            "n": len(dd), "n_warned": nw, "n_control": len(dd) - nw,
            "controls": ctrls,
            "beta_warned_pp": round(beta, 3), "se": round(se, 3),
            "perm_p": round(p, 5),
            "rank_beta": round(rb, 3), "rank_perm_p": round(rp, 5),
        }
        print(f"  {name:<22} n {len(dd):>2}  beta {beta:+7.3f}pp "
              f"(se {se:.3f})  perm p {p:.4f} | rank perm p {rp:.4f}")
    return res


# ------------------------------------------------------------ primary EBA
eba = panel[panel["d_share_pp"].notna()].copy()
out["eba"] = run_ladder(eba, "d_share_pp", SPECS, "EBA defaulted-share change")

# Jackknife influence on the combined attack spec (S3)
cols = ["d_share_pp", "warned"] + BOOM + LEVEL
dd = eba[cols].dropna()
betas = {}
for iso in dd.index:
    d2 = dd.drop(index=iso)
    b, _, _, _ = fl_permutation_p(
        d2["d_share_pp"].to_numpy(float), d2["warned"].to_numpy(float),
        d2[BOOM + LEVEL].to_numpy(float), n_perm=1)
    betas[iso] = round(float(b), 3)
jk = pd.Series(betas)
print(f"\n  S3 jackknife: beta range [{jk.min():+.3f}, {jk.max():+.3f}]; "
      f"most influential {jk.idxmin()} (drop -> {jk.min():+.3f}), "
      f"{jk.idxmax()} (drop -> {jk.max():+.3f})")
out["eba"]["S3_jackknife"] = {
    "beta_range_pp": [float(jk.min()), float(jk.max())],
    "min_at": jk.idxmin(), "max_at": jk.idxmax(),
    "per_country": betas,
}

# Stratified view of attack 2: contrast within starting-level strata
eba["t0_stratum"] = pd.cut(eba["eba_t0_share_pct"], [0, 1.0, 2.5, 100],
                           labels=["low_le1", "mid_1_2p5", "high_gt2p5"],
                           include_lowest=True)
strata = {}
print("\n  starting-level strata (attack 2, seen directly):")
for sname, g in eba.groupby("t0_stratum", observed=True):
    gw = g[g["warned"]]["d_share_pp"]
    gc = g[~g["warned"]]["d_share_pp"]
    strata[str(sname)] = {
        "warned": {i: round(float(v), 3) for i, v in gw.items()},
        "controls": {i: round(float(v), 3) for i, v in gc.items()},
        "warned_median": (round(float(gw.median()), 3) if len(gw) else None),
        "control_median": (round(float(gc.median()), 3) if len(gc) else None),
    }
    print(f"    {sname:<10} warned n {len(gw)} median "
          f"{gw.median() if len(gw) else float('nan'):+.3f} | control n "
          f"{len(gc)} median {gc.median() if len(gc) else float('nan'):+.3f}")
out["eba"]["t0_strata"] = strata

# ------------------------------------------------- robustness: thin cells
thin = ["BG", "HU"]
eba_thick = eba.drop(index=[i for i in thin if i in eba.index])
out["eba_drop_thin"] = run_ladder(
    eba_thick, "d_share_pp", SPECS,
    f"EBA excluding thin cells {' '.join(thin)} (BG 2 banks EUR 7m, HU 3 "
    "banks EUR 2.2bn)")

# ------------------------------------------------- robustness: euro + MIR
euro = panel[panel["d_share_pp"].notna()
             & panel["d_mir_out_2112_2312"].notna()].copy()
SPECS_MIR = [("S4_full_mir",
              BOOM + LEVEL + ["hpi_21_24", "d_mir_out_2112_2312"])]
out["eba_euro_mir"] = run_ladder(
    euro, "d_share_pp", SPECS_MIR,
    "euro-area subsample, experienced mortgage-rate conditioner")

# --------------------------------------------- SILC outcome substitution
silc = panel[panel["d_silc_pp"].notna()].copy()
SPECS_SILC = [
    ("S0_unconditional", []),
    ("S1_boom", BOOM),
    ("S2_level", ["silc_2021"]),
    ("S3_boom_plus_level", BOOM + ["silc_2021"]),
    ("S4_full", BOOM + ["silc_2021"] + SHOCK),
]
out["silc"] = run_ladder(silc, "d_silc_pp", SPECS_SILC,
                         "SILC arrears substitution")

# ------------------------------------- the least favourable defensible cut
candidates = {}
for fam, keyset in (("eba", out["eba"]), ("eba_drop_thin", out["eba_drop_thin"])):
    for spec, r in keyset.items():
        if not isinstance(r, dict) or "beta_warned_pp" not in r:
            continue
        if spec == "S0_unconditional":
            continue  # the attack must be conditioned
        candidates[f"{fam}.{spec}"] = (r["beta_warned_pp"],
                                       max(r["perm_p"], r["rank_perm_p"]))
least_fav = max(candidates, key=lambda k: candidates[k][1])
out["least_favourable_cut"] = {
    "cut": least_fav,
    "beta_warned_pp": candidates[least_fav][0],
    "worst_perm_p": candidates[least_fav][1],
    "all_conditioned_cuts": {k: {"beta_pp": v[0], "worst_p": v[1]}
                             for k, v in candidates.items()},
}
print(f"\n== least favourable conditioned cut: {least_fav} "
      f"beta {candidates[least_fav][0]:+.3f}pp, worst perm p "
      f"{candidates[least_fav][1]:.4f}")

with open(os.path.join(RESULTS, "attack.json"), "w") as f:
    json.dump(out, f, indent=2, default=str)
print("wrote results/attack.json")
