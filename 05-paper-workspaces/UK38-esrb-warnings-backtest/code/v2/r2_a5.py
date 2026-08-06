"""A5 vs C5: derived specification curve, post-treatment refits, and (Amendment
1c) a derived leave-one-country-out limb with an absolute threshold.

OVERTURNED if more than 10 pct of the derived level-scale curve returns
beta_warned above +0.58 pp with p below 0.05, or if either post-treatment refit
does, or if any leave-one-country-out refit does. WEAKENED if 5 to 10 pct of the
level-scale curve clears that bar, or either refit or any leave-one-out refit
returns beta above +0.58 pp with p in [0.05, 0.10], or more than 10 pct of the
RANK-scale curve returns p below 0.05.
"""

import json
import os

import numpy as np
import pandas as pd
from scipy import stats

from r2common import (OVER, RESULTS, SEED, SURV, WEAK, admissibility, banner,
                      derived_indicator_set, fl_permutation_p, load_panel,
                      modal, ols, subsets_upto, write_part)

Y = "d_share_pp"
S3 = ["boom_hpi_15_21", "d_hh_debt_15_21", "eba_t0_share_pct"]
NMIN = 20
COHORT_2021 = None


def _fit(df, ycol, wcol, ctrls, n_perm, seed=SEED, ranks=True):
    dd = df[[ycol, wcol] + ctrls].dropna()
    if len(dd) < NMIN:
        return None
    y = dd[ycol].to_numpy(float)
    w = dd[wcol].to_numpy(float)
    Z = dd[ctrls].to_numpy(float) if ctrls else None
    b, se, _, p = fl_permutation_p(y, w, Z, n_perm=n_perm, seed=seed)
    out = {"controls": ctrls, "n": int(len(dd)), "beta": round(b, 4),
           "se": round(se, 4), "p": round(p, 5)}
    if ranks:
        yr = stats.rankdata(y)
        Zr = (np.column_stack([stats.rankdata(dd[c]) for c in ctrls])
              if ctrls else None)
        rb, _, _, rp = fl_permutation_p(yr, w, Zr, n_perm=n_perm, seed=seed)
        out.update({"rank_beta": round(rb, 4), "rank_p": round(rp, 5)})
    return out


def run_a5(panel, ycol=Y, n_perm=20000, verbose=False, refine=True):
    keep, _ = derived_indicator_set(panel, "2021-12-31", verbose=verbose,
                                    label="A5 conditioner set")
    d = panel[panel[ycol].notna()].copy()
    d["w"] = d["warned"].astype(float)

    specs, dropped = [], 0
    for sub in subsets_upto(keep, 3):
        r = _fit(d, ycol, "w", sub, n_perm)
        if r is None:
            dropped += 1
        else:
            specs.append(r)
    if refine and specs:
        for key in ("p", "rank_p"):
            for i in sorted(range(len(specs)), key=lambda j: specs[j][key])[:10]:
                specs[i][key] = _fit(d, ycol, "w", specs[i]["controls"],
                                     100000)[key]
                specs[i][f"{key}_100k"] = True

    n = len(specs)
    lev_hits = [s for s in specs if s["beta"] > 0.58 and s["p"] < 0.05]
    rank_hits = [s for s in specs if s["rank_p"] < 0.05]
    share_lev = len(lev_hits) / n if n else float("nan")
    share_rank = len(rank_hits) / n if n else float("nan")

    pre = [c if c != "eba_t0_share_pct" else "eba_pre_share_pct" for c in S3]
    refit_2020 = _fit(d, ycol, "w", pre, 100000)
    c21 = set(COHORT_2021) & set(d.index)
    drop = {i for i in d.index if d.loc[i, "warned"] and i not in c21}
    d21 = d.drop(index=sorted(drop)).copy()
    d21["w"] = [1.0 if i in c21 else 0.0 for i in d21.index]
    refit_c21 = _fit(d21, ycol, "w", S3, 100000)

    # Amendment 1c: derived leave-one-country-out over the S3 estimation sample.
    s3_sample = list(d[[ycol, "w"] + S3].dropna().index)
    loo = []
    for iso in s3_sample:
        r = _fit(d.drop(index=[iso]), ycol, "w", S3, n_perm, ranks=False)
        if r is not None:
            loo.append({"omitted": iso, "beta": r["beta"], "p": r["p"],
                        "n": r["n"]})
    loo_worst = max(loo, key=lambda r: r["beta"]) if loo else None
    loo_range = ([min(r["beta"] for r in loo), max(r["beta"] for r in loo)]
                 if loo else None)

    trig, weak = [], []
    if share_lev > 0.10:
        trig.append(f"{share_lev:.1%} of the level curve has beta > +0.58 "
                    "with p < 0.05")
    elif share_lev >= 0.05:
        weak.append(f"{share_lev:.1%} of the level curve clears the bar")
    for nm, r in (("2020Q1-start refit", refit_2020),
                  ("2021-cohort refit", refit_c21)):
        if r is None:
            weak.append(f"{nm} not estimable at n >= {NMIN}")
        elif r["beta"] > 0.58 and r["p"] < 0.05:
            trig.append(f"{nm} beta {r['beta']:+.3f} p {r['p']:.4f}")
        elif r["beta"] > 0.58 and 0.05 <= r["p"] <= 0.10:
            weak.append(f"{nm} beta {r['beta']:+.3f} p {r['p']:.4f}")
    for r in loo:
        if r["beta"] > 0.58 and r["p"] < 0.05:
            trig.append(f"leave-out-{r['omitted']} beta {r['beta']:+.3f} "
                        f"p {r['p']:.4f}")
        elif r["beta"] > 0.58 and 0.05 <= r["p"] <= 0.10:
            weak.append(f"leave-out-{r['omitted']} beta {r['beta']:+.3f} "
                        f"p {r['p']:.4f}")
    if share_rank > 0.10:
        weak.append(f"{share_rank:.1%} of the rank curve has p < 0.05")
    verdict = OVER if trig else (WEAK if weak else SURV)
    return {"verdict": verdict, "triggers": trig, "weak_flags": weak,
            "K": len(keep), "conditioner_set": keep,
            "n_specs_fitted": n, "n_specs_dropped_below_20": dropped,
            "share_level_hits": round(float(share_lev), 4),
            "share_rank_hits": round(float(share_rank), 4),
            "level_hit_specs": [s["controls"] for s in lev_hits],
            "worst_level": max(specs, key=lambda s: s["beta"]) if specs else None,
            "min_level_p": min(specs, key=lambda s: s["p"]) if specs else None,
            "min_rank_p": min(specs, key=lambda s: s["rank_p"]) if specs else None,
            "refit_2020_start": refit_2020, "refit_2021_cohort": refit_c21,
            "loo_n": len(loo), "loo_beta_range": loo_range,
            "loo_worst": loo_worst, "loo": loo, "curve": specs}


def control_false(panel):
    d = panel.copy()
    d[Y] = d[Y] + 1.00 * d["warned"].astype(float)
    return d


def control_true(panel, seed):
    """S3 fitted values plus residuals permuted across countries: the
    conditioners keep their real association with the outcome and the warned
    effect is exactly zero."""
    d = panel[panel[Y].notna()].copy()
    dd = d[[Y] + S3].dropna()
    X = np.column_stack([np.ones(len(dd))]
                        + [dd[c].to_numpy(float) for c in S3])
    _, _, _, resid, fitted = ols(dd[Y].to_numpy(float), X)
    rng = np.random.default_rng(seed)
    out = panel.copy()
    out.loc[dd.index, Y] = fitted + resid[rng.permutation(len(resid))]
    out.loc[panel.index.difference(dd.index), Y] = np.nan
    return out


if __name__ == "__main__":
    banner("A5 vs C5: derived specification curve, refits, leave-one-out")
    panel = load_panel()
    st = json.load(open(os.path.join(RESULTS, "stage0.json")))
    reg = pd.DataFrame(st["checks"]["1_register"]["register"])
    COHORT_2021 = sorted(set(reg[reg["identifier"].str.split("/").str[1]
                                 == "2021"]["country"]))
    globals()["COHORT_2021"] = COHORT_2021
    print(f"  2021-cohort recipients derived from the register: {COHORT_2021}")
    keep, _ = derived_indicator_set(panel, "2021-12-31", verbose=True,
                                    label="A5 conditioner set")

    cf = run_a5(control_false(panel))
    print(f"  CONTROL-FALSE (+1.00 pp on warned): {cf['verdict']} share_lev "
          f"{cf['share_level_hits']:.3f} loo_range {cf['loo_beta_range']} "
          f"triggers {cf['triggers'][:3]}")
    ct_v = [run_a5(control_true(panel, s), refine=False)["verdict"]
            for s in range(21)]
    ct = modal(ct_v)
    ct0 = run_a5(control_true(panel, SEED))
    print(f"  CONTROL-TRUE per-seed {ct_v}")
    print(f"  CONTROL-TRUE modal {ct}; seed0 share_lev "
          f"{ct0['share_level_hits']:.3f} share_rank {ct0['share_rank_hits']:.3f} "
          f"loo_range {ct0['loo_beta_range']} triggers {ct0['triggers']} weak "
          f"{ct0['weak_flags']}")
    adm = admissibility(cf["verdict"], ct)

    real = run_a5(panel)
    print(f"  REAL K {real['K']} specs fitted {real['n_specs_fitted']} "
          f"(dropped {real['n_specs_dropped_below_20']})")
    print(f"  REAL share level hits {real['share_level_hits']:.4f}; share rank "
          f"hits {real['share_rank_hits']:.4f}")
    print(f"  REAL worst level {real['worst_level']}")
    print(f"  REAL min level p {real['min_level_p']}")
    print(f"  REAL min rank p  {real['min_rank_p']}")
    print(f"  REAL refit 2020Q1 {real['refit_2020_start']}")
    print(f"  REAL refit 2021c  {real['refit_2021_cohort']}")
    print(f"  REAL loo n {real['loo_n']} range {real['loo_beta_range']} worst "
          f"{real['loo_worst']}")
    print(f"  REAL verdict {real['verdict']} {real['triggers']} "
          f"{real['weak_flags']}")
    print(f"  attack_admissible = {adm}")
    write_part("r2_a5", {"attack": "A5", "claim": "C5",
                         "control_false_verdict": cf["verdict"],
                         "control_false": {k: v for k, v in cf.items()
                                           if k not in ("curve", "loo")},
                         "control_true_verdict": ct, "control_true_seeds": ct_v,
                         "control_true_seed0": {k: v for k, v in ct0.items()
                                                if k not in ("curve", "loo")},
                         "attack_admissible": adm,
                         "verdict": real["verdict"] if adm else None,
                         "real": real})
