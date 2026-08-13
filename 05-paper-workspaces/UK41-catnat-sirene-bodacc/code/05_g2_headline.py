"""UK-41 G2 step 1: the abstract-carrying statistic and the address-artefact arm.

WITHDRAWN FRAMING, DO NOT REINSTATE. The docstring below is the G2 text as it was
written before adversarial protocol v2. Round 1 (attacks/V2-RUN-ROUND1.md) dropped
claims C1, C3 and C4 and round 2 (attacks/V2-RUN.md) dropped K2 for want of an
admissible test, so the wedge is no longer a result and the insolvency estimand is
retired. The script is kept unchanged because results/headline.json is the frozen
record it produced; nothing in the live paper is quoted from it.

Headline estimand (descriptive, altitude = failure after certified events, never
the effect of disasters): the establishment-level BODACC insolvency-opening rate
in the two years after the 2023 flood-certification year among establishments in
flood-2023 communes, versus the sector x age x commune-size cell-matched rate
among establishments in communes with no CatNat act 2021-2025, computed BOTH on
the physical establishment commune (etablissement join, the correct join France
uniquely permits) and on the legal-seat commune (siege join, all a
Companies-House-style register could do). The siege-minus-etablissement wedge is a
(withdrawn, see the header above)
first-class measurement result (the folded W3R-5 arm), not a nuisance.

Writes results/headline.json. SEED=0, deterministic (seeded commune-cluster
bootstrap only).
"""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from uk41_lib import (PANEL, RES, SEED, save_json, group_rows, aggregate,
                      point_estimate, bootstrap_stats, mde_rate, win_days,
                      SECTION_ORDER)

REPS = 400


def load():
    u = pd.read_parquet(PANEL / "universe.parquet")
    coh = pd.read_parquet(PANEL / "cohorts.parquet")
    size = pd.read_parquet(PANEL / "commune_size.parquet")
    controls = json.loads((PANEL / "controls.json").read_text())["communes"]
    size_map = dict(zip(size["commune"].astype(str), size["size_band"].astype(int)))
    return u, coh, size_map, controls


def cohort_set(coh, name, clean_only=False):
    sub = coh[coh["cohort"] == name]
    if clean_only:
        sub = sub[sub["clean"]]
    return set(sub["commune"].astype(str))


def idx_map(communes):
    return {c: i for i, c in enumerate(sorted(communes))}


def estimate(er, cr, ne, nc, dims, reps=0):
    agg1 = aggregate(er, dims, ne)
    agg0 = aggregate(cr, dims, nc)
    pe = point_estimate(agg1, agg0)
    pe["dims"] = list(dims)
    pe["mde_excess_per_1000"] = mde_rate(pe["p0_matched"], pe["n_exposed_covered"], 1.0)
    if reps:
        def stat(vals):
            e, r = vals[0]
            return [e * 1000, r]
        lo, hi, se, _ = bootstrap_stats([(agg1, agg0)], ne, nc, reps=reps,
                                        seed=SEED, stat=stat)
        pe["excess_per_1000_ci95"] = [float(lo[0]), float(hi[0])]
        pe["rate_ratio_ci95"] = [float(lo[1]), float(hi[1])]
        pe["excess_per_1000_se"] = float(se[0])
    return pe, (agg1, agg0)


def main():
    u, coh, size_map, controls = load()
    ctl_set = set(map(str, controls))
    ctl_index = idx_map(ctl_set)
    out = {"panel_rows": int(len(u)), "reps": REPS,
           "control_definition": "no CatNat act of any peril, event start 2021-2025",
           "window_post": list(win_days("post")),
           "window_pre": list(win_days("pre")),
           "estimand": ("establishment-level P(parent SIREN has a BODACC opening "
                        "judgment in the window | establishment alive at window "
                        "start); control rate direct-standardised to the exposed "
                        "sector x age x commune-size distribution")}

    # ---- headline cohort: flood-2023, clean communes only
    exp_set = cohort_set(coh, "flood2023", clean_only=True)
    exp_index = idx_map(exp_set)
    out["flood2023_clean_communes"] = len(exp_set)
    out["control_communes"] = len(ctl_set)

    LADDER = {"S0_raw": [], "S1_size": ["size"], "S2_sector_size": ["sector", "size"],
              "S3_full": ["sector", "age", "size"]}

    # ETAB join (physical establishment commune) -- the correct join
    er, cr, ne, nc = group_rows(u, "commune", "post", exp_index, ctl_index, size_map)
    out["etab_post"] = {}
    for k, dims in LADDER.items():
        pe, _ = estimate(er, cr, ne, nc, dims, reps=REPS if k == "S3_full" else 0)
        out["etab_post"][k] = pe
    headline = out["etab_post"]["S3_full"]

    # SIEGE join (legal-seat commune) -- the Companies-House-style join
    ers, crs, nes, ncs = group_rows(u, "siege_commune", "post", exp_index, ctl_index, size_map)
    out["siege_post"] = {}
    for k, dims in LADDER.items():
        pe, _ = estimate(ers, crs, nes, ncs, dims, reps=REPS if k == "S3_full" else 0)
        out["siege_post"][k] = pe
    siege = out["siege_post"]["S3_full"]

    # ---- the address-artefact wedge, on the identical estimand (S3 matched)
    out["address_wedge_S3"] = {
        "excess_etab_per_1000": headline["excess_per_1000"],
        "excess_siege_per_1000": siege["excess_per_1000"],
        "wedge_per_1000": headline["excess_per_1000"] - siege["excess_per_1000"],
        "rate_ratio_etab": headline["rate_ratio"],
        "rate_ratio_siege": siege["rate_ratio"],
        "relative_bias_of_siege": (
            (siege["excess_per_1000"] - headline["excess_per_1000"])
            / headline["excess_per_1000"] if headline["excess_per_1000"] else float("nan")),
        "n_exposed_etab": headline["n_exposed"],
        "n_exposed_siege": siege["n_exposed"],
    }

    # misplacement share on the exposed-by-etab risk set (siege commune != etab commune)
    start, _ = win_days("post")
    creation = u["creation_days"].to_numpy()
    closure = u["closure_days"].to_numpy()
    alive = (creation <= start) & (closure > start)
    exp_by_etab = alive & u["commune"].isin(exp_index.keys()).to_numpy()
    sub = u.loc[exp_by_etab, ["commune", "siege_commune"]].astype(str)
    mis = (sub["siege_commune"] != sub["commune"])
    no_siege = (sub["siege_commune"] == "nan")
    out["misplacement_exposed_etab"] = {
        "n": int(len(sub)),
        "share_siege_differs": float(mis.mean()),
        "share_no_siege_row": float(no_siege.mean()),
        "share_siege_in_control_set": float(sub["siege_commune"].isin(ctl_set).mean()),
    }

    # section labels for the mapping
    out["section_order"] = SECTION_ORDER
    save_json(RES / "headline.json", out)

    # console summary
    print("\n==== HEADLINE (flood-2023 clean, post 2023-2024, etab join) ====")
    for k in LADDER:
        pe = out["etab_post"][k]
        print(f"  {k:16s} excess {pe['excess_per_1000']:+7.3f}/1000  RR {pe['rate_ratio']:.3f}  "
              f"p1 {pe['p1']*1000:6.2f}  p0 {pe['p0_matched']*1000:6.2f}  cov {pe['coverage_share']*100:.1f}%")
    print(f"  S3 exposed n={headline['n_exposed']:,} covered={headline['n_exposed_covered']:,} "
          f"events={headline['events_exposed_covered']:,}")
    print(f"  S3 excess 95% CI {headline['excess_per_1000_ci95']}  RR CI {headline['rate_ratio_ci95']}")
    print(f"  S3 MDE {headline['mde_excess_per_1000']:.3f}/1000")
    print("\n==== SIEGE join (address artefact) ====")
    for k in LADDER:
        pe = out["siege_post"][k]
        print(f"  {k:16s} excess {pe['excess_per_1000']:+7.3f}/1000  RR {pe['rate_ratio']:.3f}")
    w = out["address_wedge_S3"]
    print(f"\n  WEDGE (etab - siege) {w['wedge_per_1000']:+.3f}/1000; siege relative bias "
          f"{w['relative_bias_of_siege']*100:+.1f}%")
    m = out["misplacement_exposed_etab"]
    print(f"  misplacement among exposed-by-etab: {m['share_siege_differs']*100:.2f}% siege differs "
          f"({m['share_no_siege_row']*100:.2f}% no siege row)")


if __name__ == "__main__":
    main()
