#!/usr/bin/env python3
"""A-5. The lender ceiling in the abstract, on a derived candidate space.

OVERTURNED on the ceiling if the derived lender share point exceeds 6.1 pc under any
of the three rules. OVERTURNED on the quarter claim if the derived upper bound
divided by 44.6 exceeds 0.25. WEAKENED if the point stays at or below 6.1 while the
upper bound exceeds 9.3. SURVIVES if point <= 6.1 and upper <= 9.3 under every rule.
"""
from __future__ import annotations

import json
from collections import Counter

import numpy as np
import pandas as pd

import v2lib as V
from v2lib import L

SIC_DIVS = ("64", "65", "66")


def load_register():
    cb = pd.read_parquet(V.SHARED / "data" / "processed" / "companies_basic.parquet",
                         columns=["company_name", "sic_code_1"])
    cb = cb.dropna(subset=["company_name"])
    cb["_div"] = cb.sic_code_1.astype(str).str[:2]
    return cb


def build_rules(cb):
    """Rule 1: normalised-name match to a register entry with SIC in 64/65/66.
    Rule 2: a token set derived from the register with no hand input."""
    key = cb.company_name.map(L.norm_coname)
    lend = cb._div.isin(SIC_DIVS).to_numpy()
    sic_keys = set(key[lend])

    # token frequencies, document level
    def dfreq(names):
        c = Counter()
        for nm in names:
            c.update(set(V.tokens(nm)))
        return c
    n_all = len(cb)
    c_all = dfreq(cb.company_name.to_numpy())
    lender_names = cb.company_name[lend].to_numpy()
    n_len = len(lender_names)
    c_len = dfreq(lender_names)

    # support floor derived from the data, not chosen: a token survives only if the
    # Wilson lower bound on P(token | lender) exceeds P(token | whole register), so
    # singletons whose lift is an artefact of rarity are removed automatically.
    cand = {}
    for t, v in c_len.items():
        p_all = c_all.get(t, v) / n_all
        if L.wilson(v, n_len)[0] > p_all:
            cand[t] = v
    floor = float(min(cand.values())) if cand else 0.0
    lifts = {t: (v / n_len) / max(c_all.get(t, v) / n_all, 1e-12)
             for t, v in cand.items()}
    x = np.array([np.log10(v) for v in lifts.values()])

    # threshold fixed by the distribution: Otsu between-class variance maximiser
    grid = np.quantile(x, np.linspace(0.01, 0.99, 99))
    best, tau = -1.0, grid[0]
    for g in grid:
        a, b = x[x <= g], x[x > g]
        if len(a) < 2 or len(b) < 2:
            continue
        w0, w1 = len(a) / len(x), len(b) / len(x)
        bcv = w0 * w1 * (a.mean() - b.mean()) ** 2
        if bcv > best:
            best, tau = bcv, g
    tokset = {t for t, v in lifts.items() if np.log10(v) > tau}
    return sic_keys, tokset, {"token_support_floor": floor,
                              "log10_lift_threshold": round(float(tau), 4),
                              "n_candidate_tokens": len(cand),
                              "n_selected_tokens": len(tokset),
                              "sample_tokens": sorted(tokset)[:40]}


def e1_share(lab, cen, flag):
    cells = []
    for y in V.YEARS:
        g = lab[lab.year == y]
        cells.append((int((cen.year == y).sum()), int(flag[lab.year == y].sum()),
                      int(len(g))))
    pt, se, lo, hi, _ = L.strat_estimate(cells)
    return pt, lo, hi


def run_attack(lab, cen, sic_keys, tokset, label):
    pk = lab.pet_v2.fillna("").map(L.norm_coname)
    # a normalised key shorter than three characters is a collision artefact of the
    # normaliser (it strips LIMITED / LTD / PLC / COMPANY), not a register match
    r_sic = pk.isin(sic_keys) & (pk.str.len() >= 3)
    r_tok = lab.pet_v2.fillna("").map(lambda s: bool(set(V.tokens(s)) & tokset))
    not_hmrc = ~lab.hmrc_v2
    base = lab.ctype_v2 == "bank_or_lender"
    rules = {
        "sic_64_65_66": (r_sic & not_hmrc) | base,
        "derived_token_set": (r_tok & not_hmrc) | base,
        "union": ((r_sic | r_tok) & not_hmrc) | base,
    }
    out = {}
    for nm, f in rules.items():
        pt, lo, hi = e1_share(lab, cen, f)
        out[nm] = {"k": int(f.sum()), "point": round(pt, 4),
                   "normal95": [round(lo, 4), round(hi, 4)],
                   "upper_over_446": round(hi / 0.446, 4)}
    mx_pt = max(v["point"] for v in out.values())
    mx_hi = max(v["normal95"][1] for v in out.values())
    mx_q = max(v["upper_over_446"] for v in out.values())
    if mx_pt > 0.061 or mx_q > 0.25:
        v = "OVERTURNED"
    elif mx_hi > 0.093:
        v = "WEAKENED"
    else:
        v = "SURVIVES"
    return {"label": label, "rules": out, "max_point": round(mx_pt, 4),
            "max_upper": round(mx_hi, 4), "max_upper_over_446": round(mx_q, 4),
            "verdict": v}


def main():
    cen, lab = V.load_census(), V.load_labelled()
    cb = load_register()
    sic_keys, tokset, diag = build_rules(cb)
    print("derived token rule:", json.dumps(diag))
    res = {"attack": "A-5", "derived_rule": diag, "controls": {}}

    # control, claim FALSE: recode 20 seeded residual notices to SIC-64191 names
    pool = cb.company_name[cb.sic_code_1.astype(str) == "64191"].to_numpy()
    rng = V.rng()
    lab_f = lab.copy()
    idx = lab_f.index[lab_f.ctype_v2 == V.RESIDUAL]
    pick = rng.choice(idx, size=20, replace=False)
    lab_f.loc[pick, "pet_v2"] = pd.array(rng.choice(pool, size=20), dtype="string")
    r = run_attack(lab_f, cen, sic_keys, tokset, "false_recode20_sic64191")
    r["required"] = "OVERTURNED"
    r["control_passes"] = bool(r["verdict"] == "OVERTURNED")
    res["controls"]["false_recode20_sic64191"] = r
    print(f"CONTROL false_recode20_sic64191 max point {r['max_point']} "
          f"{r['verdict']} -> {'PASS' if r['control_passes'] else 'FAIL'}")

    # control, claim TRUE: every non-HMRC petitioner replaced by a retail name
    pool47 = cb.company_name[cb._div == "47"].to_numpy()
    lab_t = lab.copy()
    m = ~lab_t.hmrc_v2
    lab_t.loc[m, "pet_v2"] = pd.array(rng.choice(pool47, size=int(m.sum())),
                                      dtype="string")
    lab_t.loc[m, "ctype_v2"] = pd.array([V.RESIDUAL] * int(m.sum()), dtype="string")
    r2 = run_attack(lab_t, cen, sic_keys, tokset, "true_all_retail")
    r2["required"] = "SURVIVES and point <= 0.045"
    r2["control_passes"] = bool(r2["verdict"] == "SURVIVES" and r2["max_point"] <= 0.045)
    res["controls"]["true_all_retail"] = r2
    print(f"CONTROL true_all_retail        max point {r2['max_point']} "
          f"{r2['verdict']} -> {'PASS' if r2['control_passes'] else 'FAIL'}")

    res["admissible"] = all(c["control_passes"] for c in res["controls"].values())
    if res["admissible"]:
        r3 = run_attack(lab, cen, sic_keys, tokset, "real")
        res["real"] = r3
        print("\nREAL")
        for nm, v in r3["rules"].items():
            print(f"      {nm:20s} k={v['k']:3d} point {v['point']:.4f} "
                  f"95% {v['normal95']}  upper/44.6 = {v['upper_over_446']:.3f}")
        print(f"      VERDICT {r3['verdict']}")
    (V.SCRATCH / "a5.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
