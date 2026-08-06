#!/usr/bin/env python3
"""A-3. Census recall against the external Insolvency Service frame (UK-33 style).

OVERTURNED on the orders census if order recall < 0.95; on the petition census if
number-or-name petition recall < 0.90. WEAKENED at 0.95-0.99 and 0.90-0.95.
Additionally OVERTURNED on the composition estimate if the recall gap between the
ChD_CompaniesCourt template and the pooled remainder exceeds 5 pp.
"""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

import v2lib as V
from v2lib import L

WIN = ("2025-07", "2026-05")
PET_REF_WINDOW = ("2025-01", "2026-05")


def register_names(numbers):
    cb = pd.read_parquet(V.SHARED / "data" / "processed" / "companies_basic.parquet",
                         columns=["company_number", "company_name"])
    cb = cb[cb.company_number.isin(numbers)]
    return dict(zip(cb.company_number, cb.company_name))


def run_attack(orders, cen, off, regnames, label, query_numbers=None,
               query_kind="official"):
    nums = list(query_numbers) if query_numbers is not None else \
        off[(off.month_registered >= WIN[0]) & (off.month_registered <= WIN[1])
            ].company_number.tolist()
    onums = set(orders.company_number.dropna())
    pnums = set(cen.company_number_snip.dropna())
    pnames = set(cen.company_name.dropna().map(L.norm_coname))

    hit_o, hit_p_num, hit_p_any, tmpl = [], [], [], []
    cen_by_num = cen.dropna(subset=["company_number_snip"]).groupby(
        "company_number_snip").template.first().to_dict()
    cen_by_name = cen.assign(_k=cen.company_name.map(L.norm_coname)).groupby(
        "_k").template.first().to_dict()
    for n in nums:
        hit_o.append(n in onums)
        by_num = n in pnums
        nm = regnames.get(n)
        key = L.norm_coname(nm) if isinstance(nm, str) else None
        by_name = bool(key) and key in pnames
        hit_p_num.append(by_num)
        hit_p_any.append(by_num or by_name)
        t = cen_by_num.get(n) if by_num else (cen_by_name.get(key) if by_name else None)
        tmpl.append(t)

    n_q = len(nums)
    r_o = float(np.mean(hit_o))
    r_p = float(np.mean(hit_p_any))
    r_pn = float(np.mean(hit_p_num))
    reg_cov = float(np.mean([n in regnames for n in nums]))

    # template-conditional recall, identified from the matched template mix
    ref = cen[(cen.month >= PET_REF_WINDOW[0]) & (cen.month <= PET_REF_WINDOW[1])]
    f_chd = float((ref.template == "ChD_CompaniesCourt").mean())
    matched = [t for t in tmpl if t is not None]
    m_chd = float(np.mean([t == "ChD_CompaniesCourt" for t in matched])) if matched else np.nan
    if 0 < f_chd < 1 and 0 < m_chd < 1:
        # r_p = f*rc + (1-f)*rr ;  m_chd = f*rc / r_p
        rc = m_chd * r_p / f_chd
        rr = (1 - m_chd) * r_p / (1 - f_chd)
        gap = abs(rc - rr)
    else:
        rc = rr = gap = float("nan")

    v_o = "OVERTURNED" if r_o < 0.95 else ("WEAKENED" if r_o < 0.99 else "SURVIVES")
    v_p = "OVERTURNED" if r_p < 0.90 else ("WEAKENED" if r_p < 0.95 else "SURVIVES")
    v_t = "OVERTURNED" if (gap == gap and gap > 0.05) else "SURVIVES"

    by_month = {}
    if query_kind == "official":
        sub = off[(off.month_registered >= WIN[0]) & (off.month_registered <= WIN[1])]
        mm = sub.month_registered.tolist()
        d = pd.DataFrame({"m": mm, "o": hit_o, "p": hit_p_any})
        by_month = {k: {"n": int(len(g)), "order_recall": round(float(g.o.mean()), 4),
                        "petition_recall": round(float(g.p.mean()), 4)}
                    for k, g in d.groupby("m")}

    return {"label": label, "n_query": n_q,
            "register_name_coverage": round(reg_cov, 4),
            "order_recall": round(r_o, 4),
            "petition_recall_number_or_name": round(r_p, 4),
            "petition_recall_number_only": round(r_pn, 4),
            "matched_chd_share": round(m_chd, 4) if m_chd == m_chd else None,
            "census_chd_share_ref_window": round(f_chd, 4),
            "recall_chd": round(rc, 4) if rc == rc else None,
            "recall_rest": round(rr, 4) if rr == rr else None,
            "template_recall_gap_pp": round(100 * gap, 2) if gap == gap else None,
            "verdict_orders": v_o, "verdict_petitions": v_p,
            "verdict_template_gap": v_t,
            "by_month": by_month}


def main():
    cen = V.load_census()
    orders = pd.read_parquet(V.PROC / "orders_census.parquet")
    off = pd.read_parquet(V.PROC / "official_compulsory.parquet")
    sub = off[(off.month_registered >= WIN[0]) & (off.month_registered <= WIN[1])]
    need = set(sub.company_number) | set(cen.company_number_snip.dropna()) | \
        set(orders.company_number.dropna())
    regnames = register_names(need)

    res = {"attack": "A-3", "window": list(WIN), "controls": {}}

    # ---- control, claim FALSE: seeded 25 per cent deletion from both censuses
    rng = V.rng()
    o_del = orders.sample(frac=0.75, random_state=0)
    c_del = cen.sample(frac=0.75, random_state=0)
    r = run_attack(o_del, c_del, off, regnames, "false_delete25")
    r.pop("by_month")
    r["required"] = "both limbs OVERTURNED, recall near 0.75"
    r["control_passes"] = bool(r["verdict_orders"] == "OVERTURNED"
                               and r["verdict_petitions"] == "OVERTURNED")
    res["controls"]["false_delete25"] = r
    print(f"CONTROL false_delete25   order={r['order_recall']} pet={r['petition_recall_number_or_name']} "
          f"-> {'PASS' if r['control_passes'] else 'FAIL'}")

    # ---- control, claim TRUE: query set drawn from the censuses themselves
    q_pet = cen.dropna(subset=["company_number_snip"]).sample(
        2000, random_state=0).company_number_snip.tolist()
    q_ord = orders.dropna(subset=["company_number"]).sample(
        2000, random_state=0).company_number.tolist()
    rp = run_attack(orders, cen, off, regnames, "true_census_drawn_petitions",
                    query_numbers=q_pet, query_kind="census")
    ro = run_attack(orders, cen, off, regnames, "true_census_drawn_orders",
                    query_numbers=q_ord, query_kind="census")
    for nm, rr_, key in [("true_census_drawn_petitions", rp, "petition_recall_number_or_name"),
                         ("true_census_drawn_orders", ro, "order_recall")]:
        rr_.pop("by_month")
        rr_["required"] = f"{key} >= 0.99"
        rr_["control_passes"] = bool(rr_[key] >= 0.99)
        res["controls"][nm] = rr_
        print(f"CONTROL {nm:30s} {key}={rr_[key]} -> "
              f"{'PASS' if rr_['control_passes'] else 'FAIL'}")

    # ---- extra control for the template limb: ChD-only 25 per cent deletion
    chd = cen[cen.template == "ChD_CompaniesCourt"]
    drop = chd.sample(frac=0.25, random_state=0).index
    r_t = run_attack(orders, cen.drop(index=drop), off, regnames, "false_chd_delete25")
    r_t.pop("by_month")
    r_t["required"] = "verdict_template_gap OVERTURNED"
    r_t["control_passes"] = bool(r_t["verdict_template_gap"] == "OVERTURNED")
    res["controls"]["false_chd_delete25"] = r_t
    print(f"CONTROL false_chd_delete25  gap={r_t['template_recall_gap_pp']} pp -> "
          f"{'PASS' if r_t['control_passes'] else 'FAIL'}")

    res["admissible_recall_limbs"] = bool(
        res["controls"]["false_delete25"]["control_passes"]
        and res["controls"]["true_census_drawn_petitions"]["control_passes"]
        and res["controls"]["true_census_drawn_orders"]["control_passes"])
    res["admissible_template_limb"] = bool(
        r_t["control_passes"]
        and res["controls"]["true_census_drawn_petitions"]["template_recall_gap_pp"] is not None
        and abs(res["controls"]["true_census_drawn_petitions"]["template_recall_gap_pp"]) <= 5.0)

    if res["admissible_recall_limbs"]:
        r = run_attack(orders, cen, off, regnames, "real")
        res["real"] = r
        print(f"\nREAL  n={r['n_query']}  register name coverage {r['register_name_coverage']}")
        print(f"      order recall {r['order_recall']}  -> {r['verdict_orders']}")
        print(f"      petition recall (number or name) {r['petition_recall_number_or_name']} "
              f"(number only {r['petition_recall_number_only']}) -> {r['verdict_petitions']}")
        print(f"      template recall gap {r['template_recall_gap_pp']} pp "
              f"(ChD {r['recall_chd']} vs rest {r['recall_rest']}) -> {r['verdict_template_gap']}")
    (V.SCRATCH / "a3.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
