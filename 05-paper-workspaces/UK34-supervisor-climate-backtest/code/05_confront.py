"""UK-34 G2 step 5: the two demonstration confrontations, exactly as
pre-registered in 01.

CBES leg: imported from UK-8 (submission-ready). The levels and rates rho are
recomputed here from UK-8's processed CSVs on disk as an integrity check; the
convention-lattice range is read from UK-8's published robustness files.

ECB leg: digitised Chart 14 section aggregates (03) against the EBA delta-NPE
register (04, primary) and the pre-registered robustness cuts. Exact
permutation inference (full enumeration at n <= 9). The failed stress
certificate in 03 voids full-ranking statements, so rho is reported with the
stress-draw propagation interval and no section ranking is quoted.

Outputs: results/confrontation.json.
SEED = 0 (only the stress draws, already generated in 03, carry randomness).
"""

import itertools
import json
import math
import os

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

WS = ("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/"
      "Portfolio/Summer 2026 Research/05-paper-workspaces")
UK34 = os.path.join(WS, "UK34-supervisor-climate-backtest")
PROC = os.path.join(UK34, "data", "processed")
RESULTS = os.path.join(UK34, "results")
UK08 = os.path.join(WS, "UK08-scenario-backtest", "data", "processed")

SECTIONS = list("ABCDEFGHL")
ECB_TO_EUROSTAT = {"B": "B-E", "C": "B-E", "D": "B-E", "E": "B-E",
                   "F": "F", "G": "G", "H": "H", "L": "K-N"}


def exact_null(n):
    """Exact |rho| null over all n! permutations. Returns (rhos, critical)."""
    base = np.arange(n, dtype=float)
    perms = np.array(list(itertools.permutations(range(n))), dtype=float)
    d = perms - base
    rho = 1.0 - 6.0 * (d ** 2).sum(axis=1) / (n * (n ** 2 - 1))
    a = np.abs(rho)
    # smallest c in the support with P(|rho| >= c) <= 0.05
    support = np.unique(a)
    tail = np.array([(a >= c).mean() for c in support])
    crit = float(support[tail <= 0.05].min())
    return rho, crit


def exact_p(rho_obs, rhos):
    return float((np.abs(rhos) >= abs(rho_obs) - 1e-12).mean())


def main():
    # ------------------------------------------------------------- CBES leg
    print("CBES leg (imported from UK-8, integrity-checked):")
    ex = pd.read_csv(os.path.join(UK08, "excess_by_cbes_sector.csv"))
    cb = pd.read_csv(os.path.join(UK08, "cbes_chart44_sectoral.csv"))
    m = ex[ex["cbes_sector"] != "Rest of economy"].merge(
        cb, left_on="cbes_sector", right_on="cbes_sector")
    assert len(m) == 7
    rho_lvl = spearmanr(m["late_action_pp"], m["pct_excess"]).statistic
    rates = pd.read_csv(os.path.join(UK08, "redteam_rates_cbes.csv"))
    mr = rates.merge(cb, left_on="cbes_sector", right_on="cbes_sector")
    rho_rate = spearmanr(mr["late_action_pp"], mr["pct_excess_rate"]).statistic
    fam = pd.read_csv(os.path.join(UK08, "redteam_baseline_family_rho.csv"))
    fam_lo, fam_hi = fam["spearman_rho"].min(), fam["spearman_rho"].max()
    lattice_lo = min(fam_lo, rho_lvl, rho_rate)
    lattice_hi = max(fam_hi, rho_lvl, rho_rate)
    rhos7, crit7 = exact_null(7)
    print(f"  levels rho (recomputed) = {rho_lvl:.3f} "
          f"(UK-8 published -0.321); rates rho = {rho_rate:.3f} "
          f"(UK-8 published +0.04)")
    print(f"  convention lattice range (incl. UK-8 baseline family): "
          f"[{lattice_lo:.3f}, {lattice_hi:.3f}]; n = 7; exact critical "
          f"|rho| = {crit7:.3f}")
    print(f"  UK-8 verdict imported: not positively informative, not robust "
          f"to trend or rate conventions; no cell of the lattice reaches "
          f"the MDE floor")

    # -------------------------------------------------------------- ECB leg
    print("\nECB leg (first-cut confrontation, capacity demonstration):")
    c14 = pd.read_csv(os.path.join(PROC, "ecb_chart14_sectoral.csv"))
    eba = pd.read_csv(os.path.join(PROC, "eba_section_realisation.csv")) \
        .set_index("section")
    proj_mean = c14.groupby("nace_section")["loss_bp_rea"].mean()
    proj_med = c14.groupby("nace_section")["loss_bp_rea"].median()
    real_npe = eba.loc[SECTIONS, "d_npe_ratio_pp"]
    real_imp = eba.loc[SECTIONS, "d_imp_ratio_pp"]

    rhos9, crit9 = exact_null(9)
    rhos8, crit8 = exact_null(8)
    rhos5, crit5 = exact_null(5)
    print(f"  exact critical |rho| (two-sided alpha 0.05): n=9 -> {crit9:.4f}; "
          f"n=8 -> {crit8:.4f}; n=5 -> {crit5:.4f}; n=7 -> {crit7:.4f}")

    grid = {}

    def add(name, x, y, rhos, crit, n):
        r = spearmanr(x, y).statistic
        p = exact_p(r, rhos)
        grid[name] = {"rho": round(float(r), 4), "exact_p": round(p, 4),
                      "n": n, "exact_critical": round(crit, 4),
                      "reaches_mde": bool(abs(r) >= crit)}
        print(f"  {name:55s} rho={r:+.3f} p={p:.3f} n={n} "
              f"crit={crit:.3f} {'REACHES MDE' if abs(r)>=crit else ''}")

    add("primary: mean agg vs EBA delta-NPE 202112-202412",
        proj_mean[SECTIONS], real_npe, rhos9, crit9, 9)
    add("robust: median agg vs EBA delta-NPE",
        proj_med[SECTIONS], real_npe, rhos9, crit9, 9)
    add("robust: mean agg vs EBA delta-impairment-ratio",
        proj_mean[SECTIONS], real_imp, rhos9, crit9, 9)
    s8 = [s for s in SECTIONS if s != "L"]
    add("robust: drop L (real estate), n=8",
        proj_mean[s8], real_npe[s8], rhos8, crit8, 8)

    # Eurostat grouping cut (5 cells; section A not covered)
    bkrt = pd.read_csv(os.path.join(PROC, "eurostat_bkrt_grouping.csv")) \
        .set_index("grouping")
    grp_proj = c14[c14["nace_section"] != "A"].assign(
        grouping=lambda d: d["nace_section"].map(ECB_TO_EUROSTAT)) \
        .groupby("grouping")["loss_bp_rea"].mean()
    grp_real = bkrt.loc[grp_proj.index, "pct_change"]
    add("robust: Eurostat BKRT pct change 2022-24 vs 2021, n=5",
        grp_proj, grp_real, rhos5, crit5, 5)

    # ------------------------- stress-draw propagation (certificate failed)
    draws = np.load(os.path.join(PROC, "ecb_chart14_stress_draws.npy"))
    sec_codes = pd.Categorical(c14["nace_section"],
                               categories=SECTIONS).codes
    nsec = len(SECTIONS)
    agg_draws = np.zeros((draws.shape[0], nsec))
    cnt = np.zeros(nsec)
    np.add.at(cnt, sec_codes, 1)
    for k in range(nsec):
        agg_draws[:, k] = draws[:, sec_codes == k].sum(axis=1) / cnt[k]
    # rank-correlate each draw against the fixed realisation
    real_rank = real_npe.rank().values
    pr = pd.DataFrame(agg_draws).rank(axis=1).values
    d = pr - real_rank
    rho_draws = 1.0 - 6.0 * (d ** 2).sum(axis=1) / (nsec * (nsec ** 2 - 1))
    lo, hi = np.percentile(rho_draws, [2.5, 97.5])
    print(f"\n  stress-draw propagation of the primary rho ({draws.shape[0]} "
          f"draws, +-6 bp jitter): 95pc interval [{lo:+.3f}, {hi:+.3f}], "
          f"min {rho_draws.min():+.3f}, max {rho_draws.max():+.3f}")
    print(f"  share of draws with |rho| >= exact critical ({crit9:.3f}): "
          f"{(np.abs(rho_draws) >= crit9).mean():.4f}")

    reaches = any(v["reaches_mde"] for v in grid.values())
    verdict = ("capacity demonstrated, verdict withheld: no cut reaches its "
               "exact MDE floor" if not reaches else
               "a cut reaches its MDE floor; see grid")
    print(f"\n  ECB leg framing (pre-registered attack 2 rule): {verdict}")

    res = {
        "stage": "G2 confrontation",
        "paper": "UK-34",
        "cbes_leg": {
            "import_source": "UK-8 processed CSVs on disk",
            "rho_levels_recomputed": round(float(rho_lvl), 4),
            "rho_rates_recomputed": round(float(rho_rate), 4),
            "lattice_range": [round(float(lattice_lo), 4),
                              round(float(lattice_hi), 4)],
            "n": 7,
            "exact_critical": round(crit7, 4),
            "verdict_imported": ("not positively informative; sign not "
                                 "robust to trend or rate conventions; no "
                                 "cell reaches the MDE floor"),
        },
        "ecb_leg": {
            "grid": grid,
            "exact_criticals": {"n9": round(crit9, 4), "n8": round(crit8, 4),
                                "n7": round(crit7, 4), "n5": round(crit5, 4)},
            "stress_propagation": {
                "rho_95pc": [round(float(lo), 4), round(float(hi), 4)],
                "rho_min_max": [round(float(rho_draws.min()), 4),
                                round(float(rho_draws.max()), 4)],
                "share_reaching_critical":
                    float((np.abs(rho_draws) >= crit9).mean()),
            },
            "framing": verdict,
            "ranking_statements": ("VOIDED by the failed stress certificate "
                                   "in 03; only rho objects with propagated "
                                   "intervals are reported"),
        },
    }
    out = os.path.join(RESULTS, "confrontation.json")
    with open(out, "w") as fh:
        json.dump(res, fh, indent=2, ensure_ascii=False)
    print(f"\nWrote {out}")


if __name__ == "__main__":
    main()
