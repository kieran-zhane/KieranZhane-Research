"""A3 vs C3: is the milder realised shock a currency-regime artefact?

OVERTURNED if the warned-minus-control Hodges-Lehmann shift in the 2021-24 HPI
path changes sign in either the euro-only or the non-euro-only subsample, or if
the level-conditioned mortgage-rate contrast has permutation p above 0.10 AND
its point estimate falls below 0.98 pp. WEAKENED if the sign holds in both
subsamples but either subsample p exceeds 0.10.
"""

import numpy as np

from v2common import (OVER, SEED, SURV, WEAK, admissibility, banner,
                      fl_permutation_p, hodges_lehmann, load_panel, modal, mwu,
                      write_part)

PATH = "hpi_21_24"
MIR = "d_mir_out_2112_2312"
MIRL = "mir_out_2021m12"


def _hl(df, col):
    w = df["warned"].astype(bool)
    a = df.loc[w, col].dropna().to_numpy(float)
    b = df.loc[~w, col].dropna().to_numpy(float)
    if len(a) < 1 or len(b) < 1:
        return None
    est, lo, hi = hodges_lehmann(a, b)
    p, n1, n0 = mwu(a, b)
    return {"hl_pp": round(est, 3), "ci95": [round(lo, 3), round(hi, 3)],
            "p": round(float(p), 5), "n_warned": n1, "n_control": n0}


def run_a3(panel):
    d = panel[panel[PATH].notna() & panel["policy_area"].notna()].copy()
    d["euro"] = (d["policy_area"] == "XM")
    pooled = _hl(d, PATH)
    euro = _hl(d[d["euro"]], PATH)
    non = _hl(d[~d["euro"]], PATH)

    dlog = d.copy()
    dlog["log_path"] = np.log1p(dlog[PATH] / 100.0) * 100.0
    logs = {"pooled": _hl(dlog, "log_path"),
            "euro": _hl(dlog[dlog["euro"]], "log_path"),
            "non_euro": _hl(dlog[~dlog["euro"]], "log_path")}

    m = panel[panel[MIR].notna() & panel[MIRL].notna()]
    y = m[MIR].to_numpy(float)
    w = m["warned"].to_numpy(float)
    Z = m[[MIRL]].to_numpy(float)
    beta_lvl, se_lvl, _, p_lvl = fl_permutation_p(y, w, Z)
    from scipy import stats as _st
    yr = _st.rankdata(y)
    Zr = np.column_stack([_st.rankdata(Z[:, 0])])
    _, _, _, p_rank = fl_permutation_p(yr, w, Zr)
    contrast = -beta_lvl                      # control minus warned, pp

    trig, weak = [], []
    ps = np.sign(pooled["hl_pp"])
    for nm, r in (("euro", euro), ("non_euro", non)):
        if r is None:
            trig.append(f"{nm} subsample empty")
        elif np.sign(r["hl_pp"]) != ps:
            trig.append(f"HL sign flips in {nm} ({r['hl_pp']:+.3f} vs pooled "
                        f"{pooled['hl_pp']:+.3f})")
        elif r["p"] > 0.10:
            weak.append(f"{nm} subsample p {r['p']:.4f} > 0.10")
    if p_rank > 0.10 and contrast < 0.98:
        trig.append(f"conditioned rate contrast {contrast:+.3f}pp < 0.98 with "
                    f"rank perm p {p_rank:.4f} > 0.10")
    verdict = OVER if trig else (WEAK if weak else SURV)
    return {"verdict": verdict, "triggers": trig, "weak_flags": weak,
            "pooled": pooled, "euro": euro, "non_euro": non, "log_scale": logs,
            "mir_n": int(len(m)),
            "mir_beta_warned_pp": round(beta_lvl, 3),
            "mir_contrast_control_minus_warned_pp": round(contrast, 3),
            "mir_se": round(se_lvl, 3),
            "mir_perm_p_level": round(p_lvl, 5),
            "mir_perm_p_rank": round(p_rank, 5)}


def synth(panel, seed, euro_offset, warned_path_shift, warned_mir_shift):
    rng = np.random.default_rng(seed)
    d = panel.copy()
    euro = (d["policy_area"] == "XM").to_numpy()
    w = d["warned"].astype(bool).to_numpy()
    for col, off, sh in ((PATH, euro_offset, warned_path_shift),
                         (MIR, 0.0, warned_mir_shift)):
        obs = panel[col].to_numpy(float)
        mu, sd = np.nanmean(obs), np.nanstd(obs, ddof=1)
        draw = rng.normal(mu, sd, len(d)) + off * euro + sh * w
        d[col] = np.where(np.isfinite(obs), draw, np.nan)
    return d


if __name__ == "__main__":
    banner("A3 vs C3: milder realised shock, currency-regime split")
    panel = load_panel()
    cf_v = [run_a3(synth(panel, s, -15.0, 0.0, 0.0))["verdict"] for s in range(21)]
    ct_v = [run_a3(synth(panel, s, 0.0, -14.1, -1.96))["verdict"] for s in range(21)]
    cf, ct = modal(cf_v), modal(ct_v)
    cf0 = run_a3(synth(panel, SEED, -15.0, 0.0, 0.0))
    ct0 = run_a3(synth(panel, SEED, 0.0, -14.1, -1.96))
    print(f"  CONTROL-FALSE modal {cf}; seed0 triggers {cf0['triggers']}")
    print(f"  CONTROL-TRUE  modal {ct}; seed0 triggers {ct0['triggers']} "
          f"weak {ct0['weak_flags']}")
    print(f"  CONTROL-TRUE per-seed {ct_v}")
    adm = admissibility(cf, ct)
    real = run_a3(panel)
    print(f"  REAL pooled HL {real['pooled']}")
    print(f"  REAL euro     {real['euro']}")
    print(f"  REAL non-euro {real['non_euro']}")
    print(f"  REAL mir n {real['mir_n']} contrast "
          f"{real['mir_contrast_control_minus_warned_pp']}pp rank p "
          f"{real['mir_perm_p_rank']} level p {real['mir_perm_p_level']}")
    print(f"  REAL verdict {real['verdict']} {real['triggers']} {real['weak_flags']}")
    print(f"  attack_admissible = {adm}")
    write_part("a3", {"attack": "A3", "claim": "C3",
                      "control_false_verdict": cf, "control_false_seeds": cf_v,
                      "control_false_seed0": cf0,
                      "control_true_verdict": ct, "control_true_seeds": ct_v,
                      "control_true_seed0": ct0,
                      "attack_admissible": adm,
                      "verdict": real["verdict"] if adm else None,
                      "real": real})
