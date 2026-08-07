"""A5. "The six-hour rule never once triggered while those deals were financed".
(The quoted claim is the attack target; its unqualified wording was withdrawn at
repair, 2026-08-07, and restated series-specific in the manuscript.)

Falsification condition (A5): OVERTURNED if any cell using the contractually
specified series (hourly IMRP) returns one or more qualifying episodes in
2017-2019; WEAKENED if any MID cell does.

Controls: 2023 IMRP (must fire, >= 1 episode); 2023 IMRP with every price
replaced by its absolute value (must return exactly zero).
"""
from __future__ import annotations

import itertools

import numpy as np
import pandas as pd

from common import SEED, jdump, load_imrp_sp, load_mid_sp

RUNS = ["span_midnight", "within_calendar_day"]
THRESH = ["lt_zero", "le_zero"]


def episodes(df: pd.DataFrame, price_col: str, run_def: str, thresh: str,
             min_len: int) -> pd.DataFrame:
    s = df.sort_values(["date", "sp"]).reset_index(drop=True).copy()
    s["neg"] = s[price_col] < 0 if thresh == "lt_zero" else s[price_col] <= 0
    if run_def == "span_midnight":
        s["grp"] = (s["neg"] != s["neg"].shift()).cumsum()
    else:
        key = s["date"].astype(str)
        s["grp"] = ((s["neg"] != s["neg"].shift()) | (key != key.shift())).cumsum()
    neg = s[s["neg"]]
    if len(neg) == 0:
        return pd.DataFrame(columns=["start", "len", "year"])
    g = neg.groupby("grp").agg(start=("date", "first"), n=("date", "size"))
    g = g[g["n"] >= min_len]
    g["year"] = pd.to_datetime(g["start"]).dt.year
    return g.reset_index(drop=True)


def series_panels(imrp: pd.DataFrame, mid: pd.DataFrame) -> dict:
    a = imrp.rename(columns={"sp": "sp"})[["date", "sp", "price"]].copy()
    m = mid.copy()
    m["hour"] = ((m["sp"] - 1) // 2) + 1
    m["pv"] = m["price"] * m["volume"]
    mh = m.groupby(["date", "hour"]).agg(pv=("pv", "sum"), v=("volume", "sum")).reset_index()
    mh["price"] = mh["pv"] / mh["v"]
    mh = mh.rename(columns={"hour": "sp"})[["date", "sp", "price"]]
    ms = m[["date", "sp", "price"]].copy()
    return {"imrp_hourly": (a, 6),
            "mid_hourly_from_volume_weighted_sp": (mh, 6),
            "mid_sp_runs_ge12": (ms, 12)}


def grid_counts(panels: dict, years) -> pd.DataFrame:
    rows = []
    for sname, (df, minlen) in panels.items():
        for rd, th in itertools.product(RUNS, THRESH):
            ep = episodes(df, "price", rd, th, minlen)
            for y in years:
                rows.append(dict(series=sname, run_def=rd, threshold=th, year=int(y),
                                 episodes=int((ep["year"] == y).sum())))
    return pd.DataFrame(rows)


def main() -> dict:
    imrp, mid = load_imrp_sp(), load_mid_sp()

    # ---- controls first (2023 IMRP) -----------------------------------------
    i23 = imrp[imrp["year"] == 2023][["date", "sp", "price"]].copy()
    cf = grid_counts({"imrp_hourly": (i23, 6)}, [2023])
    abs23 = i23.copy()
    abs23["price"] = abs23["price"].abs()
    ct = grid_counts({"imrp_hourly": (abs23, 6)}, [2023])
    ctl = dict(
        claim_false_episodes_2023=cf.to_dict("records"),
        claim_false_max=int(cf["episodes"].max()),
        claim_false_verdict="OVERTURNED" if cf["episodes"].max() >= 1 else "SURVIVES",
        claim_false_pass=bool(cf["episodes"].max() >= 1),
        claim_true_episodes_2023_abs=int(ct["episodes"].sum()),
        claim_true_verdict="SURVIVES" if ct["episodes"].sum() == 0 else "OVERTURNED",
        claim_true_pass=bool(ct["episodes"].sum() == 0))
    admissible = bool(ctl["claim_false_pass"] and ctl["claim_true_pass"])
    out = dict(attack="A5", seed=SEED, controls=ctl, admissible=admissible)
    if not admissible:
        out["verdict"] = "INADMISSIBLE"
        return out

    # ---- real attack ---------------------------------------------------------
    panels = series_panels(imrp, mid)
    g = grid_counts(panels, range(2017, 2027))
    fin = g[g["year"].isin([2017, 2018, 2019])]
    imrp_hits = int(fin[fin["series"] == "imrp_hourly"]["episodes"].sum())
    mid_hits = int(fin[fin["series"] != "imrp_hourly"]["episodes"].sum())
    v = "OVERTURNED" if imrp_hits > 0 else ("WEAKENED" if mid_hits > 0 else "SURVIVES")
    out.update(cells=int(len(panels) * len(RUNS) * len(THRESH)),
               financing_years=fin.to_dict("records"),
               imrp_episodes_2017_2019=imrp_hits, mid_episodes_2017_2019=mid_hits,
               episodes_2025_imrp_span_lt=int(g[(g["series"] == "imrp_hourly")
                                                & (g["run_def"] == "span_midnight")
                                                & (g["threshold"] == "lt_zero")
                                                & (g["year"] == 2025)]["episodes"].iloc[0]),
               verdict=v)
    return out


if __name__ == "__main__":
    import json
    print(json.dumps(jdump(main()), indent=1)[:6000])
