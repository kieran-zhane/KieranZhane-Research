"""A2 vs C2: composition of the warned set, on a common sample, without the
BIS-filled countries, and under multiplicity control over a DERIVED indicator
set.

OVERTURNED if the Holm-adjusted p for household debt/GDP change 2015-21 exceeds
0.05, or the raw p for HPI growth 2015-21 falls below 0.05, or dropping GB and
NO moves the leverage raw p above 0.05.
"""

import numpy as np

from v2common import (OVER, SEED, SURV, WEAK, admissibility, banner,
                      derived_indicator_set, holm, load_panel, modal, mwu,
                      write_part)

LEV = "d_hh_debt_15_21"
PRICE = "boom_hpi_15_21"


def run_a2(panel, verbose=False):
    keep, _ = derived_indicator_set(panel, "2021-12-31", verbose=verbose,
                                    label="A2 indicator set")
    common = panel[panel[PRICE].notna() & panel[LEV].notna()]
    w = common["warned"].astype(bool)

    p_lev, n1, n0 = mwu(common.loc[w, LEV], common.loc[~w, LEV])
    p_pri, m1, m0 = mwu(common.loc[w, PRICE], common.loc[~w, PRICE])

    keep_iso = [i for i in common.index if i not in ("GB", "NO")]
    sub = common.loc[keep_iso]
    ws = sub["warned"].astype(bool)
    p_drop, d1, d0 = mwu(sub.loc[ws, LEV], sub.loc[~ws, LEV])

    raw, cols = [], []
    for c in keep:
        p, a, b = mwu(common.loc[w, c], common.loc[~w, c])
        if np.isfinite(p):
            raw.append(p)
            cols.append(c)
    adj = holm(raw)
    adj_map = dict(zip(cols, adj))
    raw_map = dict(zip(cols, raw))
    p_lev_adj = float(adj_map[LEV])

    trig = []
    if p_lev_adj > 0.05:
        trig.append(f"Holm-adjusted leverage p {p_lev_adj:.4f} > 0.05")
    if p_pri < 0.05:
        trig.append(f"raw HPI-growth p {p_pri:.4f} < 0.05")
    if p_drop > 0.05:
        trig.append(f"drop-GB-NO leverage p {p_drop:.4f} > 0.05")
    verdict = OVER if trig else SURV
    if verdict == SURV and (0.05 <= p_lev_adj <= 0.10 or 0.05 <= p_drop <= 0.10):
        verdict = WEAK
    return {"verdict": verdict, "triggers": trig,
            "K": len(cols), "derived_set": cols,
            "n_common": len(common), "n_common_warned": int(w.sum()),
            "p_leverage_raw": round(float(p_lev), 5),
            "p_leverage_holm": round(p_lev_adj, 5),
            "p_price_raw": round(float(p_pri), 5),
            "p_price_holm": round(float(adj_map[PRICE]), 5),
            "p_leverage_drop_gb_no": round(float(p_drop), 5),
            "n_drop": [d1, d0],
            "raw_p": {k: round(float(v), 5) for k, v in raw_map.items()},
            "holm_p": {k: round(float(v), 5) for k, v in adj_map.items()}}


def synth(panel, seed, lev_shift, price_shift):
    """Same 31 countries and warned labels; the two claim-bearing columns
    redrawn i.i.d. from one normal at the pooled realised mean and sd, then
    the registered warned shifts applied. Missingness preserved."""
    rng = np.random.default_rng(seed)
    d = panel.copy()
    w = d["warned"].astype(bool).to_numpy()
    for col, shift in ((LEV, lev_shift), (PRICE, price_shift)):
        obs = panel[col].to_numpy(float)
        mu, sd = np.nanmean(obs), np.nanstd(obs, ddof=1)
        draw = rng.normal(mu, sd, len(d)) + shift * w
        d[col] = np.where(np.isfinite(obs), draw, np.nan)
    return d


if __name__ == "__main__":
    banner("A2 vs C2: composition")
    panel = load_panel()
    _ = derived_indicator_set(panel, "2021-12-31", verbose=True,
                              label="A2 indicator set")

    cf_v = [run_a2(synth(panel, s, 0.0, 20.0))["verdict"] for s in range(21)]
    ct_v = [run_a2(synth(panel, s, 5.5, 0.0))["verdict"] for s in range(21)]
    cf, ct = modal(cf_v), modal(ct_v)
    cf0 = run_a2(synth(panel, SEED, 0.0, 20.0))
    ct0 = run_a2(synth(panel, SEED, 5.5, 0.0))
    print(f"  CONTROL-FALSE per-seed {cf_v}")
    print(f"  CONTROL-FALSE modal {cf}; seed 0 triggers {cf0['triggers']}")
    print(f"  CONTROL-TRUE  per-seed {ct_v}")
    print(f"  CONTROL-TRUE  modal {ct}; seed 0 leverage raw p "
          f"{ct0['p_leverage_raw']}, Holm {ct0['p_leverage_holm']}, "
          f"triggers {ct0['triggers']}")
    adm = admissibility(cf, ct)
    real = run_a2(panel)
    print(f"  K = {real['K']}: {real['derived_set']}")
    print(f"  REAL common sample n {real['n_common']} "
          f"({real['n_common_warned']} warned)")
    print(f"  REAL leverage raw p {real['p_leverage_raw']} Holm "
          f"{real['p_leverage_holm']}; price raw p {real['p_price_raw']}; "
          f"drop-GB-NO p {real['p_leverage_drop_gb_no']}")
    print(f"  REAL verdict {real['verdict']} {real['triggers']}")
    print(f"  attack_admissible = {adm}")

    write_part("a2", {"attack": "A2", "claim": "C2",
                      "control_false_verdict": cf, "control_false_seeds": cf_v,
                      "control_false_seed0": cf0,
                      "control_true_verdict": ct, "control_true_seeds": ct_v,
                      "control_true_seed0": ct0,
                      "attack_admissible": adm,
                      "verdict": real["verdict"] if adm else None,
                      "real": real})
