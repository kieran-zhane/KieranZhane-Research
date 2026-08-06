"""A7 vs C7: starting-level-conditioned, Holm-adjusted horse race over the
DERIVED indicator set, on both outcome systems.

OVERTURNED if the Holm-adjusted conditioned p for household debt/GDP change
2015-21 exceeds 0.05, or if any other indicator belonging to an ESRB scoreboard
family (price growth, price valuation, lending-standard or rate-fixation proxies
present in the panel) attains a Holm-adjusted conditioned p below 0.05 with the
same sign. WEAKENED if the Holm leverage p lies in [0.05, 0.10], or the
unadjusted conditioned p is below 0.05 while the adjusted one is not.
"""

import numpy as np
from scipy import stats

from r2common import (OVER, SEED, SURV, WEAK, admissibility, banner,
                      derived_indicator_set, fl_permutation_p, holm, load_panel,
                      modal, write_part)

LEV = "d_hh_debt_15_21"
COND = "eba_t0_share_pct"
BANK, ARR = "d_share_pp", "d_silc_pp"

# The register enumerates the rival scoreboard families in prose: price growth,
# price valuation, lending-standard and rate-fixation proxies. The indicator SET
# is derived; only this family label is assigned, and it is assigned from the
# register's own enumeration.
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
RIVAL = {"price_growth", "price_valuation", "lending_standard",
         "rate_fixation_proxy"}
RIVAL_BROAD = RIVAL | {"leverage_level", "debt_service"}


def _leg(panel, ycol, cols, n_perm):
    res, ps, names = {}, [], []
    for c in cols:
        d = panel[[ycol, c, COND]].dropna()
        if len(d) < 8:
            continue
        y = stats.rankdata(d[ycol].to_numpy(float))
        x = stats.rankdata(d[c].to_numpy(float))
        Z = np.column_stack([stats.rankdata(d[COND].to_numpy(float))])
        b, _, _, p = fl_permutation_p(y, x, Z, n_perm=n_perm, seed=SEED)
        rho, prho = stats.spearmanr(d[ycol], d[c])
        res[c] = {"n": int(len(d)), "spearman_rho": round(float(rho), 4),
                  "spearman_p": round(float(prho), 5),
                  "cond_beta_rank": round(b, 4), "cond_p": round(p, 5),
                  "family": FAMILY.get(c, "unmapped")}
        ps.append(p)
        names.append(c)
    for c, a in zip(names, holm(ps)):
        res[c]["cond_p_holm"] = round(float(a), 5)
    return res


def run_a7(panel, n_perm=100000, verbose=False):
    keep, _ = derived_indicator_set(panel, "2021-12-31", verbose=verbose,
                                    label="A7 indicator set")
    cols = [c for c in keep if c != COND]
    bank = _leg(panel[panel[BANK].notna()], BANK, cols, n_perm)
    arr = _leg(panel[panel[ARR].notna()], ARR, cols, n_perm)

    lev = bank.get(LEV)
    trig, weak, broad = [], [], []
    if lev is None:
        trig.append("leverage indicator not estimable")
    else:
        if lev["cond_p_holm"] > 0.05:
            trig.append(f"Holm conditioned leverage p {lev['cond_p_holm']:.4f} "
                        "> 0.05")
        if 0.05 <= lev["cond_p_holm"] <= 0.10:
            weak.append(f"Holm leverage p {lev['cond_p_holm']:.4f} in "
                        "[0.05, 0.10]")
        if lev["cond_p"] < 0.05 <= lev["cond_p_holm"]:
            weak.append(f"unadjusted leverage p {lev['cond_p']:.4f} < 0.05 but "
                        f"adjusted {lev['cond_p_holm']:.4f} is not")
        sgn = np.sign(lev["cond_beta_rank"])
        for c, r in bank.items():
            if c == LEV or r["cond_p_holm"] >= 0.05:
                continue
            if np.sign(r["cond_beta_rank"]) != sgn:
                continue
            if r["family"] in RIVAL:
                trig.append(f"{c} ({r['family']}) clears Holm at "
                            f"{r['cond_p_holm']:.4f} with the same sign")
            elif r["family"] in RIVAL_BROAD:
                broad.append(f"{c} ({r['family']}) clears Holm at "
                             f"{r['cond_p_holm']:.4f} with the same sign")
    verdict = OVER if trig else (WEAK if weak else SURV)
    return {"verdict": verdict, "triggers": trig, "weak_flags": weak,
            "broad_reading_flags": broad, "K": len(cols),
            "indicator_set": cols, "banking": bank, "arrears": arr}


def synth(panel, seed, driver, target_rho=0.53):
    """Outcome generated as a monotone function of one derived indicator alone
    at the target Spearman correlation, plus independent noise, on both outcome
    systems."""
    rng = np.random.default_rng(seed)
    a = target_rho / np.sqrt(max(1 - target_rho ** 2, 1e-12))
    d = panel.copy()
    for ycol in (BANK, ARR):
        obs = panel[ycol].to_numpy(float)
        sub = panel[[ycol, driver]].dropna()
        z = stats.zscore(stats.rankdata(sub[driver].to_numpy(float)))
        val = (a * z + rng.normal(0, 1, len(sub))) * np.nanstd(obs, ddof=1) \
            + np.nanmean(obs)
        col = np.full(len(d), np.nan)
        pos = {k: i for i, k in enumerate(d.index)}
        for k, v in zip(sub.index, val):
            col[pos[k]] = v
        d[ycol] = col
    return d


if __name__ == "__main__":
    banner("A7 vs C7: conditioned, multiplicity-controlled horse race")
    panel = load_panel()
    keep, _ = derived_indicator_set(panel, "2021-12-31", verbose=True,
                                    label="A7 indicator set")
    NP = 20000
    cf_v = [run_a7(synth(panel, s, "boom_hpi_15_21"), NP)["verdict"]
            for s in range(21)]
    ct_v = [run_a7(synth(panel, s, LEV), NP)["verdict"] for s in range(21)]
    cf, ct = modal(cf_v), modal(ct_v)
    cf0 = run_a7(synth(panel, SEED, "boom_hpi_15_21"))
    ct0 = run_a7(synth(panel, SEED, LEV))
    print(f"  CONTROL-FALSE per-seed {cf_v}")
    print(f"  CONTROL-FALSE modal {cf}; seed0 {cf0['triggers']}")
    print(f"  CONTROL-TRUE  per-seed {ct_v}")
    print(f"  CONTROL-TRUE  modal {ct}; seed0 leverage rho "
          f"{ct0['banking'][LEV]['spearman_rho']} cond p "
          f"{ct0['banking'][LEV]['cond_p']} Holm "
          f"{ct0['banking'][LEV]['cond_p_holm']} triggers {ct0['triggers']} "
          f"weak {ct0['weak_flags']}")
    adm = admissibility(cf, ct)

    real = run_a7(panel)
    print(f"  K = {real['K']}: {real['indicator_set']}")
    for c, r in real["banking"].items():
        print(f"    BANK {c:<22} rho {r['spearman_rho']:+.3f} cond p "
              f"{r['cond_p']:.4f} Holm {r['cond_p_holm']:.4f} [{r['family']}]")
    for c, r in real["arrears"].items():
        print(f"    ARR  {c:<22} rho {r['spearman_rho']:+.3f} cond p "
              f"{r['cond_p']:.4f} Holm {r['cond_p_holm']:.4f}")
    print(f"  REAL verdict {real['verdict']} {real['triggers']} "
          f"{real['weak_flags']} broad {real['broad_reading_flags']}")
    print(f"  attack_admissible = {adm}")
    write_part("r2_a7", {"attack": "A7", "claim": "C7",
                         "control_false_verdict": cf, "control_false_seeds": cf_v,
                         "control_false_seed0": cf0,
                         "control_true_verdict": ct, "control_true_seeds": ct_v,
                         "control_true_seed0": ct0,
                         "attack_admissible": adm,
                         "verdict": real["verdict"] if adm else None,
                         "real": real})
