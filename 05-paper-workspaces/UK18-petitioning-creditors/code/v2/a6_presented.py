#!/usr/bin/env python3
"""A-6. The advertised-versus-presented direction and the publication-date estimand.

OVERTURNED on the direction claim if the mean HMRC lag differs from the non-HMRC lag
by more than 14 days in either direction. OVERTURNED on the year profile if
presentation-dated reassignment moves the 2022 or the 2025 share by more than 5.1 pp.
WEAKENED if either moves by more than half that. SURVIVES if all three are inside.
"""
from __future__ import annotations

import json
import re

import numpy as np
import pandas as pd

import v2lib as V

ORD = re.compile(r"(\d{1,2})\s*(?:st|nd|rd|th)\b", re.I)
BOOT = 10000


def parse_presented(s):
    if not isinstance(s, str):
        return pd.NaT
    t = ORD.sub(r"\1", re.sub(r"\s+", " ", s).strip())
    return pd.to_datetime(t, dayfirst=True, errors="coerce")


def run_attack(lab, label):
    d = lab.copy()
    d["_pub"] = pd.to_datetime(d.published_date)
    d["_pres"] = d.presented_date_raw.map(parse_presented)
    p = d[d._pres.notna()].copy()
    p["_lag"] = (p._pub - p._pres).dt.days
    p = p[(p._lag >= -30) & (p._lag <= 730)]        # drop unparseable outliers

    h = p[p.hmrc_v2]._lag.to_numpy()
    o = p[~p.hmrc_v2]._lag.to_numpy()
    diff = float(h.mean() - o.mean())

    rng = V.rng()
    p = p.reset_index(drop=True)
    lag = p._lag.to_numpy(float)
    ish = p.hmrc_v2.to_numpy(bool)
    days = {y: sorted(p[p.year == y]._pub.unique()) for y in V.YEARS}
    grp = {y: [np.where((p.year == y).to_numpy() & (p._pub == dd).to_numpy())[0]
               for dd in days[y]] for y in V.YEARS}
    bs = np.empty(BOOT)
    for r_ in range(BOOT):
        idx = []
        for y in V.YEARS:
            if not days[y]:
                continue
            pick = rng.integers(0, len(grp[y]), len(grp[y]))
            idx.append(np.concatenate([grp[y][i] for i in pick]))
        ii = np.concatenate(idx)
        m = ish[ii]
        bs[r_] = (lag[ii][m].mean() - lag[ii][~m].mean()) if m.any() and (~m).any() \
            else np.nan
    ci = [float(np.nanquantile(bs, .025)), float(np.nanquantile(bs, .975))]

    # presentation-year reassignment of the E1 year cells
    pub_share, pres_share, moves = {}, {}, {}
    p["_presyear"] = p._pres.dt.strftime("%Y")
    for y in ("2022", "2025"):
        a = p[p.year == y]
        b = p[p._presyear == y]
        pub_share[y] = float(a.hmrc_v2.mean()) if len(a) else np.nan
        pres_share[y] = float(b.hmrc_v2.mean()) if len(b) else np.nan
        moves[y] = 100 * (pres_share[y] - pub_share[y])

    # month-level December and January cells that carry the seasonal claim
    seas = {}
    for mm in ("12", "01"):
        a = p[p._pub.dt.strftime("%m") == mm]
        b = p[p._pres.dt.strftime("%m") == mm]
        seas[mm] = {"n_pub": int(len(a)), "hmrc_pub": round(float(a.hmrc_v2.mean()), 4)
                    if len(a) else None,
                    "n_pres": int(len(b)), "hmrc_pres": round(float(b.hmrc_v2.mean()), 4)
                    if len(b) else None}

    mx = max(abs(moves["2022"]), abs(moves["2025"]))
    v_dir = ("OVERTURNED" if abs(diff) > 14 else
             "WEAKENED" if abs(diff) > 7 else "SURVIVES")
    v_yr = ("OVERTURNED" if mx > 5.1 else
            "WEAKENED" if mx > 2.55 else "SURVIVES")
    order = {"OVERTURNED": 0, "WEAKENED": 1, "SURVIVES": 2}
    v = min([v_dir, v_yr], key=lambda s: order[s])
    return {"label": label, "n_parsed": int(len(p)),
            "verdict_direction_limb": v_dir, "verdict_year_limb": v_yr,
            "n_with_raw": int(d.presented_date_raw.notna().sum()),
            "mean_lag_hmrc": round(float(h.mean()), 2),
            "mean_lag_other": round(float(o.mean()), 2),
            "median_lag_hmrc": round(float(np.median(h)), 1),
            "median_lag_other": round(float(np.median(o)), 1),
            "lag_diff_days": round(diff, 2),
            "lag_diff_day_clustered95": [round(ci[0], 2), round(ci[1], 2)],
            "share_2022_pub": round(pub_share["2022"], 4),
            "share_2022_pres": round(pres_share["2022"], 4),
            "share_2025_pub": round(pub_share["2025"], 4),
            "share_2025_pres": round(pres_share["2025"], 4),
            "move_2022_pp": round(moves["2022"], 2),
            "move_2025_pp": round(moves["2025"], 2),
            "seasonal_cells": seas,
            "verdict": v}


def synth(lab, mode):
    d = lab.copy()
    pub = pd.to_datetime(d.published_date)
    if mode == "false_hmrc_lag60":
        pres = d.presented_date_raw.map(parse_presented)
        pres = pres.where(~d.hmrc_v2, pres - pd.Timedelta(days=60))
    else:                                    # true_constant_21
        pres = pub - pd.Timedelta(days=21)
    d["presented_date_raw"] = pd.array(pres.dt.strftime("%d %B %Y"), dtype="string")
    return d


def main():
    lab = V.load_labelled()
    res = {"attack": "A-6", "controls": {}}
    for mode, need in [("false_hmrc_lag60", "OVERTURNED"),
                       ("true_constant_21", "SURVIVES")]:
        r = run_attack(synth(lab, mode), mode)
        r["required"] = need
        r["control_passes_direction_limb"] = bool(r["verdict_direction_limb"] == need)
        r["control_passes_year_limb"] = bool(r["verdict_year_limb"] == need)
        res["controls"][mode] = r
        print(f"CONTROL {mode:20s} lag diff {r['lag_diff_days']:+.2f} d "
              f"[{r['verdict_direction_limb']}], moves "
              f"{r['move_2022_pp']:+.2f}/{r['move_2025_pp']:+.2f} pp "
              f"[{r['verdict_year_limb']}] -> dir "
              f"{'PASS' if r['control_passes_direction_limb'] else 'FAIL'}, year "
              f"{'PASS' if r['control_passes_year_limb'] else 'FAIL'}")
    res["admissible_direction_limb"] = all(
        c["control_passes_direction_limb"] for c in res["controls"].values())
    res["admissible_year_limb"] = all(
        c["control_passes_year_limb"] for c in res["controls"].values())
    res["admissible"] = res["admissible_direction_limb"]
    if res["admissible"]:
        r = run_attack(lab, "real")
        res["real"] = r
        print(f"\nREAL  n parsed {r['n_parsed']} of {r['n_with_raw']} with a raw string")
        print(f"      mean lag HMRC {r['mean_lag_hmrc']} d vs other {r['mean_lag_other']} d; "
              f"diff {r['lag_diff_days']:+.2f} d, day-clustered 95% "
              f"{r['lag_diff_day_clustered95']}")
        print(f"      2022 share {r['share_2022_pub']} -> {r['share_2022_pres']} "
              f"({r['move_2022_pp']:+.2f} pp); 2025 {r['share_2025_pub']} -> "
              f"{r['share_2025_pres']} ({r['move_2025_pp']:+.2f} pp)")
        print(f"      DIRECTION LIMB {r['verdict_direction_limb']}   "
              f"YEAR LIMB {r['verdict_year_limb']} "
              f"(admissible: {res['admissible_year_limb']})")
    (V.SCRATCH / "a6.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
