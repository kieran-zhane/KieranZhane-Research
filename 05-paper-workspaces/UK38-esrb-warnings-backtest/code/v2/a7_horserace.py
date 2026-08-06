"""A7 vs C7: starting-level-conditioned, Holm-adjusted horse race over the
DERIVED indicator set.

OVERTURNED if the Holm-adjusted conditioned p for household debt/GDP change
2015-21 exceeds 0.05, or if any other ESRB scoreboard-family indicator attains a
Holm-adjusted conditioned p below 0.05 with the same sign.
"""

import numpy as np
from scipy import stats

from v2common import (OVER, SEED, SURV, WEAK, admissibility, banner,
                      derived_indicator_set, fl_permutation_p, holm, load_panel,
                      modal, write_part)

LEV = "d_hh_debt_15_21"
COND = "eba_t0_share_pct"
BANK, ARR = "d_share_pp", "d_silc_pp"

# ESRB scoreboard families present in the panel, assigned by indicator identity.
# Columns not in a scoreboard family (outcome levels and trends) are marked so.
FAMILY = {"boom_hpi_15_21": "price_growth",
          "hh_debt_gdp_2021": "leverage_level",
          "d_hh_debt_15_21": "leverage_change",
          "dsr_2021q4": "debt_service",
          "policy_2021m12": "rate_fixation_proxy",
          "mir_out_2021m12": "rate_fixation_proxy",
          "silc_2021": "not_scoreboard_arrears_level",
          "eba_pre_share_pct": "not_scoreboard_outcome_level",
          "d_pre_pp": "not_scoreboard_outcome_trend",
          "eba_t0_share_pct": "conditioner"}


def _leg(panel, ycol, cols, n_perm):
    res, ps, names = {}, [], []
    for c in cols:
        d = panel[[ycol, c, COND]].dropna()
        if len(d) < 8:
            continue
        y = stats.rankdata(d[ycol].to_numpy(float))
        x = stats.rankdata(d[c].to_numpy(float))
        Z = np.column_stack([stats.rankdata(d[COND].to_numpy(float))])
        b, se, _, p = fl_permutation_p(y, x, Z, n_perm=n_perm)
        rho, prho = stats.spearmanr(d[ycol], d[c])
        res[c] = {"n": int(len(d)), "spearman_rho": round(float(rho), 4),
                  "spearman_p": round(float(prho), 5),
                  "cond_beta_rank": round(b, 4), "cond_p": round(p, 5),
                  "family": FAMILY.get(c, "unmapped")}
        ps.append(p)
        names.append(c)
    adj = holm(ps)
    for c, a in zip(names, adj):
        res[c]["cond_p_holm"] = round(float(a), 5)
    return res


def run_a7(panel, n_perm=100000, verbose=False):
    keep, _ = derived_indicator_set(panel, "2021-12-31", verbose=verbose,
                                    label="A7 indicator set")
    cols = [c for c in keep if c != COND]
    bank = _leg(panel[panel[BANK].notna()], BANK, cols, n_perm)
    arr = _leg(panel[panel[ARR].notna()], ARR, cols, n_perm)

    lev = bank.get(LEV)
    trig, weak = [], []
    if lev is None:
        trig.append("leverage indicator not estimable")
    else:
        if lev["cond_p_holm"] > 0.05:
            trig.append(f"Holm-adjusted conditioned leverage p "
                        f"{lev['cond_p_holm']:.4f} > 0.05")
        if 0.05 <= lev["cond_p_holm"] <= 0.10:
            weak.append(f"Holm-adjusted leverage p {lev['cond_p_holm']:.4f} "
                        "in [0.05, 0.10]")
        if lev["cond_p"] < 0.05 <= lev["cond_p_holm"]:
            weak.append(f"unadjusted leverage p {lev['cond_p']:.4f} < 0.05 but "
                        f"adjusted {lev['cond_p_holm']:.4f} is not")
        sgn = np.sign(lev["cond_beta_rank"])
        for c, r in bank.items():
            if c == LEV or r["family"].startswith("not_scoreboard"):
                continue
            if r["cond_p_holm"] < 0.05 and np.sign(r["cond_beta_rank"]) == sgn:
                trig.append(f"{c} ({r['family']}) also clears Holm at "
                            f"{r['cond_p_holm']:.4f} with the same sign")
    verdict = OVER if trig else (WEAK if weak else SURV)
    return {"verdict": verdict, "triggers": trig, "weak_flags": weak,
            "K": len(cols), "indicator_set": cols, "banking": bank,
            "arrears": arr}


def synth(panel, seed, driver, target_rho=0.53):
    """Outcome generated as a monotone function of one indicator alone at the
    target Spearman correlation, plus independent noise."""
    rng = np.random.default_rng(seed)
    a = target_rho / np.sqrt(max(1 - target_rho ** 2, 1e-12))
    d = panel.copy()
    for ycol in (BANK, ARR):
        obs = panel[ycol].to_numpy(float)
        sub = panel[[ycol, driver]].dropna()
        z = stats.zscore(stats.rankdata(sub[driver].to_numpy(float)))
        val = a * z + rng.normal(0, 1, len(sub))
        val = val * np.nanstd(obs, ddof=1) + np.nanmean(obs)
        col = np.full(len(d), np.nan)
        pos = {k: i for i, k in enumerate(d.index)}
        for k, v in zip(sub.index, val):
            col[pos[k]] = v
        d[ycol] = col
    return d


if __name__ == "__main__":
    banner("A7 vs C7: conditioned, multiplicity-controlled horse race")
    panel = load_panel()
    _ = derived_indicator_set(panel, "2021-12-31", verbose=True,
                              label="A7 indicator set")
    cf_v = [run_a7(synth(panel, s, "boom_hpi_15_21"))["verdict"] for s in range(21)]
    ct_v = [run_a7(synth(panel, s, LEV))["verdict"] for s in range(21)]
    cf, ct = modal(cf_v), modal(ct_v)
    cf0 = run_a7(synth(panel, SEED, "boom_hpi_15_21"))
    ct0 = run_a7(synth(panel, SEED, LEV))
    print(f"  CONTROL-FALSE modal {cf}; seed0 {cf0['triggers']}")
    print(f"  CONTROL-TRUE  per-seed {ct_v}")
    print(f"  CONTROL-TRUE  modal {ct}; seed0 leverage raw cond p "
          f"{ct0['banking'][LEV]['cond_p']} Holm "
          f"{ct0['banking'][LEV]['cond_p_holm']} triggers {ct0['triggers']}")
    adm = admissibility(cf, ct)
    real = run_a7(panel)
    print(f"  K = {real['K']}: {real['indicator_set']}")
    for c, r in real["banking"].items():
        print(f"    {c:<22} rho {r['spearman_rho']:+.3f} cond p {r['cond_p']:.4f} "
              f"Holm {r['cond_p_holm']:.4f} [{r['family']}]")
    print(f"  REAL verdict {real['verdict']} {real['triggers']} {real['weak_flags']}")
    print(f"  attack_admissible = {adm}")
    write_part("a7", {"attack": "A7", "claim": "C7",
                      "control_false_verdict": cf, "control_false_seeds": cf_v,
                      "control_false_seed0": cf0,
                      "control_true_verdict": ct, "control_true_seeds": ct_v,
                      "control_true_seed0": ct0,
                      "attack_admissible": adm,
                      "verdict": real["verdict"] if adm else None,
                      "real": real})
