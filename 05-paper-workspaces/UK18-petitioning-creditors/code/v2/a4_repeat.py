#!/usr/bin/env python3
"""A-4. Notices are not petitions: repeat advertisement in the denominator.

OVERTURNED if the de-duplicated E2 window share moves by more than 1.0 pp at any W,
or if the 2022-to-2025 rise moves by more than 5.1 pp. WEAKENED if the repeat share
is 2.0 pc or more at W=365 while the share moves less than 1.0 pt. SURVIVES if the
repeat share is below 2.0 pc at W=365 and no reported quantity moves by more than
1.0 pt.
"""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

import v2lib as V
from v2lib import L

WINDOWS = [30, 60, 90, 180, 365]


def keyed(cen):
    k = cen.company_number_snip.where(cen.company_number_snip.notna(),
                                      cen.company_name.map(L.norm_coname))
    return cen.assign(_key=k, _dt=pd.to_datetime(cen.published_date))


def first_in_group(df, w):
    """Greedy grouping: a notice joins the open group if it is within w days of the
    group's first notice. Returns a boolean mask of group-first notices."""
    keep = np.ones(len(df), bool)
    d = df.sort_values(["_key", "_dt"])
    pos = {i: p for p, i in enumerate(df.index)}
    anchor_key, anchor_t = None, None
    for idx, kk, tt in zip(d.index, d._key.to_numpy(), d._dt.to_numpy()):
        if kk != anchor_key or (tt - anchor_t) / np.timedelta64(1, "D") > w:
            anchor_key, anchor_t = kk, tt
        else:
            keep[pos[idx]] = False
    return keep


def e2(cen_sub, rates):
    return float(cen_sub.template.map(rates).mean()) if len(cen_sub) else np.nan


def recovery_share(cen, rates):
    b, c = cen[cen.year == "2022"], cen[cen.year == "2025"]
    d_tot = len(c) - len(b)
    if d_tot == 0:
        return np.nan
    return (len(c) * e2(c, rates) - len(b) * e2(b, rates)) / d_tot


def run_attack(cen, lab, label):
    rates = {t: float(lab[lab.template == t].hmrc_v2.mean())
             for t in L.TEMPLATE_ORDER if len(lab[lab.template == t])}
    ck = keyed(cen)
    base_share = e2(ck, rates)
    base_year = {y: e2(ck[ck.year == y], rates) for y in V.YEARS}
    base_rise = base_year["2025"] - base_year["2022"]
    base_rec = recovery_share(ck, rates)

    per_w = {}
    for w in WINDOWS:
        keep = first_in_group(ck, w)
        red = ck[keep]
        rep_notice = 1.0 - keep.mean()
        by_t = {t: round(float(1.0 - keep[(ck.template == t).to_numpy()].mean()), 4)
                for t in L.TEMPLATE_ORDER if (ck.template == t).any()}
        sh = e2(red, rates)
        yr = {y: e2(red[red.year == y], rates) for y in V.YEARS}
        per_w[w] = {
            "repeat_share_notices": round(float(rep_notice), 4),
            "repeat_share_by_template": by_t,
            "n_after": int(len(red)),
            "E2_window_share": round(sh, 4),
            "share_move_pp": round(100 * (sh - base_share), 3),
            "rise_move_pp": round(100 * ((yr["2025"] - yr["2022"]) - base_rise), 3),
            "recovery_share_move_pp": round(
                100 * (recovery_share(red, rates) - base_rec), 3),
        }

    max_share_move = max(abs(v["share_move_pp"]) for v in per_w.values())
    max_rise_move = max(abs(v["rise_move_pp"]) for v in per_w.values())
    rep365 = per_w[365]["repeat_share_notices"]
    if max_share_move > 1.0 or max_rise_move > 5.1:
        v = "OVERTURNED"
    elif rep365 >= 0.02:
        v = "WEAKENED"
    else:
        v = "SURVIVES"
    return {"label": label, "baseline_E2_window_share": round(base_share, 4),
            "baseline_rise_pp": round(100 * base_rise, 2),
            "max_abs_share_move_pp": round(max_share_move, 3),
            "max_abs_rise_move_pp": round(max_rise_move, 3),
            "repeat_share_at_365": rep365, "verdict": v, "by_window": per_w}


def synth(cen, mode):
    if mode == "true_unique_companies":
        out = cen.copy()
        out["company_number_snip"] = pd.array(
            [f"{i:08d}" for i in range(len(out))], dtype="string")
        out["company_name"] = pd.array([f"CO{i} LIMITED" for i in range(len(out))],
                                       dtype="string")
        return out
    # false: duplicate 15 pc of ChD petitions only, at a 45-day lag
    ck = cen[cen.template == "ChD_CompaniesCourt"]
    dup = ck.sample(frac=0.15, random_state=0).copy()
    dt = pd.to_datetime(dup.published_date) + pd.Timedelta(days=45)
    dup["published_date"] = pd.array(dt.dt.strftime("%Y-%m-%d"), dtype="string")
    dup["year"] = pd.array(dt.dt.strftime("%Y"), dtype="string")
    dup["month"] = pd.array(dt.dt.strftime("%Y-%m"), dtype="string")
    dup["notice_id"] = dup.notice_id.astype(str) + "D"
    return pd.concat([cen, dup], ignore_index=True)


def main():
    cen, lab = V.load_census(), V.load_labelled()
    res = {"attack": "A-4", "controls": {}}
    for mode, need in [("false_chd_dup15", "OVERTURNED"),
                       ("true_unique_companies", "SURVIVES")]:
        r = run_attack(synth(cen, mode), lab, mode)
        r.pop("by_window")
        r["required"] = need
        r["control_passes"] = bool(r["verdict"] == need)
        res["controls"][mode] = r
        print(f"CONTROL {mode:24s} share move {r['max_abs_share_move_pp']} pp, "
              f"repeat365 {r['repeat_share_at_365']} {r['verdict']:11s} -> "
              f"{'PASS' if r['control_passes'] else 'FAIL'}")
    res["admissible"] = all(c["control_passes"] for c in res["controls"].values())
    if res["admissible"]:
        r = run_attack(cen, lab, "real")
        res["real"] = r
        print(f"\nREAL  repeat share at 365d {r['repeat_share_at_365']}, "
              f"max |share move| {r['max_abs_share_move_pp']} pp, "
              f"max |rise move| {r['max_abs_rise_move_pp']} pp -> {r['verdict']}")
        for w, v in r["by_window"].items():
            print(f"      W={w:3d}  repeat {v['repeat_share_notices']:.4f}  "
                  f"share move {v['share_move_pp']:+.3f} pp  "
                  f"rise move {v['rise_move_pp']:+.3f} pp  "
                  f"recovery move {v['recovery_share_move_pp']:+.3f} pp")
    (V.SCRATCH / "a4.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
