"""UK-41 G2 step 3: supporting findings.

WITHDRAWN IN PART, DO NOT REINSTATE. Item 3 below, the RQ4 administrative-lag audit,
is removed from the paper under Part 3R of attacks/ATTACK-REGISTER-V2.md: it is an
arithmetic identity presented as a robustness test (defect D4) and round 1 found it
computes its quantiles on 2022 acts rather than 2023. Item 5, the MDE summary, is
superseded by interval bounds. The script is kept unchanged as the frozen record.

1. Peril heterogeneity, attacked. The one positive substantive cut in 06 is drought
   2022 (+0.44/1000, CI excluding zero). It is put through the same pre-period
   placebo / difference-in-differences as the flood headline: does the drought
   excess survive the baseline-propensity attack, or is it selection?
2. Establishment-closure margin (RQ1 second outcome): SIRENE administrative
   closure in the post window (a broader outcome than BODACC insolvency, capturing
   voluntary and forced cessation), exposed vs matched control.
3. RQ4 administrative-lag audit: the certification clock (arrete date minus event
   start) for the flood-2023 cohort, and the horizon below which the event-vs-
   certification timing choice is a first-order measurement artefact.
4. Sector composition of the flood-2023 exposed excess (descriptive).
5. MDE summary.

Writes results/support.json. SEED=0.
"""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from uk41_lib import (PANEL, RES, SEED, save_json, group_rows, aggregate,
                      point_estimate, bootstrap_stats, mde_rate, win_days, wilson,
                      SECTION_ORDER, opened_in)

REPS = 400
LAD_FULL = ["sector", "age", "size"]
SECTION_NAMES = {
    "A": "agriculture", "C": "manufacturing", "F": "construction",
    "G": "retail/wholesale/repair", "H": "transport", "I": "accommodation/food",
    "L": "real estate", "M": "professional/scientific", "N": "admin/support",
    "R": "arts/recreation", "S": "other services", "X": "pre-2008 NAF (unclassified)",
}


def load():
    u = pd.read_parquet(PANEL / "universe.parquet")
    coh = pd.read_parquet(PANEL / "cohorts.parquet")
    size = pd.read_parquet(PANEL / "commune_size.parquet")
    controls = json.loads((PANEL / "controls.json").read_text())["communes"]
    size_map = dict(zip(size["commune"].astype(str), size["size_band"].astype(int)))
    return u, coh, size_map, set(map(str, controls))


def cohort_set(coh, name, clean_only=True):
    sub = coh[coh["cohort"] == name]
    if clean_only:
        sub = sub[sub["clean"]]
    return set(sub["commune"].astype(str))


def idx_map(c):
    return {x: i for i, x in enumerate(sorted(c))}


def closure_y(u, start, end):
    cl = u["closure_days"].to_numpy()
    return ((cl >= start) & (cl <= end)).astype(np.float64)


def did(u, exp_set, ctl_set, size_map, y_pre=None, y_post=None):
    exp_index, ctl_index = idx_map(exp_set), idx_map(ctl_set)
    pairs, pts = [], {}
    for win, y in (("pre", y_pre), ("post", y_post)):
        er, cr, ne, nc = group_rows(u, "commune", win, exp_index, ctl_index, size_map, y=y)
        a1, a0 = aggregate(er, LAD_FULL, ne), aggregate(cr, LAD_FULL, nc)
        pairs.append((a1, a0)); pts[win] = point_estimate(a1, a0)
    lo, hi, se, _ = bootstrap_stats(pairs, len(exp_index), len(ctl_index), reps=REPS,
                                    seed=SEED, stat=lambda v: [v[0][0]*1000, v[1][0]*1000,
                                                               (v[1][0]-v[0][0])*1000])
    return {"pre": pts["pre"]["excess_per_1000"], "post": pts["post"]["excess_per_1000"],
            "did": pts["post"]["excess_per_1000"] - pts["pre"]["excess_per_1000"],
            "pre_ci95": [float(lo[0]), float(hi[0])], "post_ci95": [float(lo[1]), float(hi[1])],
            "did_ci95": [float(lo[2]), float(hi[2])], "did_se": float(se[2])}


def main():
    u, coh, size_map, ctl = load()
    out = {"reps": REPS}

    # ---- 1. peril heterogeneity, attacked with the pre-period placebo / DiD
    peril_did = {}
    for name in ["flood2023", "flood2022", "drought2022"]:
        peril_did[name] = did(u, cohort_set(coh, name), ctl, size_map)
        d = peril_did[name]
        print(f"DiD {name:11s}: pre {d['pre']:+.3f} post {d['post']:+.3f} "
              f"DiD {d['did']:+.3f} CI [{d['did_ci95'][0]:+.3f},{d['did_ci95'][1]:+.3f}]")
    out["peril_did"] = peril_did

    # ---- 2. establishment-closure margin (SIRENE closure in post window), flood-2023
    ps, pe = win_days("post")
    yc = closure_y(u, ps, pe)
    exp_index, ctl_index = idx_map(cohort_set(coh, "flood2023")), idx_map(ctl)
    er, cr, ne, nc = group_rows(u, "commune", "post", exp_index, ctl_index, size_map, y=yc)
    a1, a0 = aggregate(er, LAD_FULL, ne), aggregate(cr, LAD_FULL, nc)
    clo = point_estimate(a1, a0)
    lo, hi, se, _ = bootstrap_stats([(a1, a0)], ne, nc, reps=REPS, seed=SEED,
                                    stat=lambda v: [v[0][0]*1000, v[0][1]])
    out["closure_margin_flood2023"] = {
        "outcome": "SIRENE administrative closure (etatAdministratif F) in post window",
        "excess_per_1000": clo["excess_per_1000"], "rate_ratio": clo["rate_ratio"],
        "p1_per_1000": clo["p1"]*1000, "p0_per_1000": clo["p0_matched"]*1000,
        "excess_per_1000_ci95": [float(lo[0]), float(hi[0])],
        "mde_excess_per_1000": mde_rate(clo["p0_matched"], clo["n_exposed_covered"], 1.0),
    }
    print(f"closure margin flood2023: excess {clo['excess_per_1000']:+.3f}/1000 "
          f"CI [{lo[0]:+.3f},{hi[0]:+.3f}] p1 {clo['p1']*1000:.2f} p0 {clo['p0_matched']*1000:.2f}")

    # ---- 3. RQ4 administrative-lag audit, flood-2023 acts
    acts = pd.read_parquet(PANEL / "catnat_acts.parquet")
    acts["commune"] = acts["commune"].astype(str)
    # 2023 flood acts: event start in calendar 2023 (post window starts 2023-01-01)
    lo_d, hi_d = win_days("post")[0] - 365, win_days("post")[0] - 1
    fl23 = acts[(acts["peril"].str.contains("nondation", na=False)) &
                (acts["deb_days"] >= lo_d) & (acts["deb_days"] <= hi_d)]
    lag = (fl23["arr_days"] - fl23["deb_days"]).to_numpy()
    lag = lag[(lag >= 0) & (lag < 4000)]
    out["rq4_admin_lag_flood2023"] = {
        "n_acts": int(len(lag)),
        "median_days": float(np.median(lag)),
        "p75_days": float(np.percentile(lag, 75)),
        "p95_days": float(np.percentile(lag, 95)),
        "share_lag_gt_180d": float((lag > 180).mean()),
        "share_lag_gt_365d": float((lag > 365).mean()),
        "note": ("event-vs-certification timing is a first-order artefact only for "
                 "horizons shorter than the lag; at the 2-year cohort-window horizon "
                 "used here the median 40-day lag is immaterial, but a 6-month event "
                 "study would misattribute the share with lag>180d"),
    }
    print(f"RQ4 lag flood2023: median {np.median(lag):.0f}d, "
          f"share>180d {(lag>180).mean()*100:.1f}%, share>365d {(lag>365).mean()*100:.1f}%")

    # ---- 4. sector composition of the flood-2023 exposed rate (descriptive)
    start = win_days("post")[0]
    creation = u["creation_days"].to_numpy(); closure = u["closure_days"].to_numpy()
    alive = (creation <= start) & (closure > start)
    y = opened_in(u, *win_days("post"))
    exp_mask = alive & u["commune"].astype(str).isin(exp_index.keys()).to_numpy()
    sec = u["section_code"].to_numpy()[exp_mask]
    yy = y[exp_mask]
    sect = {}
    for code in np.unique(sec):
        letter = SECTION_ORDER[code]
        k = int(yy[sec == code].sum()); n = int((sec == code).sum())
        if n >= 2000:
            w = wilson(k, n)
            sect[letter] = {"name": SECTION_NAMES.get(letter, letter), "n": n,
                            "openings": k, "rate_per_1000": k/n*1000,
                            "wilson95_per_1000": [w[0]*1000, w[1]*1000]}
    out["sector_rates_flood2023_exposed"] = sect

    # ---- 5. MDE summary
    out["mde_summary"] = {
        "flood2023_headline_mde_per_1000": mde_rate(0.00865, 367048, 1.0),
        "drought2022_mde_per_1000": mde_rate(0.00865, 2216798, 1.0),
        "realised_excess_sd_note": "MDEs are two-sided 80%-power on the exposed arm",
    }
    save_json(RES / "support.json", out)


if __name__ == "__main__":
    main()
