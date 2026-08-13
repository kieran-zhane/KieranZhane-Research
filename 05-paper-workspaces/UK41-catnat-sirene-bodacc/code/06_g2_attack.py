"""UK-41 G2 step 2: the two pre-specified attacks, run before any defence.

WITHDRAWN FRAMING, DO NOT REINSTATE. The docstring below is the G2 text as it was
written before adversarial protocol v2. The least-favourable-cut rule it names was
diagnosed as defect D2 in attacks/ATTACK-REGISTER-V2.md (a hand-written candidate
list with a verdict predicate applied after the numbers were seen) and the address
arm it calls a result was dropped in round 1. The script is kept unchanged because
results/attack.json is the frozen record it produced.

The abstract-carrying statistic (05): the cell-matched establishment-level excess
BODACC insolvency-opening rate after flood-2023 certification (etablissement join).

Attack 1 - CERTIFICATION ENDOGENEITY. Certified communes are selected on damage,
so they differ (coastal, flood-prone, economically distinct). Two teeth:
  1a compositional: the sector x age x commune-size matching ladder (S0 raw to S3
     full); already halves-then-kills the raw excess in 05, reproduced here.
  1b baseline propensity (the real tooth): the identical matched excess in the PRE
     period 2021-2022 (before the 2023 event) is a placebo; a difference-in-
     differences (post minus pre, shared commune-cluster bootstrap) nets out any
     time-invariant selection the covariate match leaves behind.
Robustness grid over control definition, clean vs all cohort communes, horizon and
peril fixes the least-favourable cut, which by the standing rule is the abstract's
number.

Attack 2 - ADDRESS ARTEFACT (withdrawn, see the header above)
(the folded W3R-5 arm, a first-class result). The same
estimand computed on the siege commune instead of the etablissement commune, across
cohorts and horizons; the siege-minus-etablissement wedge is the measurement
finding. If the substantive result flips under join choice, the measurement paper
is the paper.

Writes results/attack.json. SEED=0.
"""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from uk41_lib import (PANEL, PROC, RES, SEED, save_json, group_rows, aggregate,
                      point_estimate, bootstrap_stats, mde_rate, win_days)

REPS = 400
LAD_FULL = ["sector", "age", "size"]


def load():
    u = pd.read_parquet(PANEL / "universe.parquet")
    coh = pd.read_parquet(PANEL / "cohorts.parquet")
    size = pd.read_parquet(PANEL / "commune_size.parquet")
    controls = json.loads((PANEL / "controls.json").read_text())["communes"]
    size_map = dict(zip(size["commune"].astype(str), size["size_band"].astype(int)))
    cat = pd.read_parquet(PANEL / "catnat_acts.parquet", columns=["commune"])
    ever_certified = set(cat["commune"].astype(str).unique())
    return u, coh, size_map, set(map(str, controls)), ever_certified


def cohort_set(coh, name, clean_only):
    sub = coh[coh["cohort"] == name]
    if clean_only:
        sub = sub[sub["clean"]]
    return set(sub["commune"].astype(str))


def idx_map(communes):
    return {c: i for i, c in enumerate(sorted(communes))}


def matched(u, exp_set, ctl_set, exposure_col, win_name, size_map, dims=LAD_FULL, reps=0):
    exp_index, ctl_index = idx_map(exp_set), idx_map(ctl_set)
    er, cr, ne, nc = group_rows(u, exposure_col, win_name, exp_index, ctl_index, size_map)
    agg1 = aggregate(er, dims, ne)
    agg0 = aggregate(cr, dims, nc)
    pe = point_estimate(agg1, agg0)
    pe["mde_excess_per_1000"] = mde_rate(pe["p0_matched"], pe["n_exposed_covered"], 1.0)
    if reps:
        lo, hi, se, _ = bootstrap_stats([(agg1, agg0)], ne, nc, reps=reps, seed=SEED,
                                        stat=lambda v: [v[0][0] * 1000, v[0][1]])
        pe["excess_per_1000_ci95"] = [float(lo[0]), float(hi[0])]
        pe["rate_ratio_ci95"] = [float(lo[1]), float(hi[1])]
    return pe, (agg1, agg0, ne, nc)


def did(u, exp_set, ctl_set, exposure_col, size_map, reps=REPS):
    """Post-minus-pre matched excess with a shared commune-cluster bootstrap."""
    exp_index, ctl_index = idx_map(exp_set), idx_map(ctl_set)
    pairs = []
    pts = {}
    for win in ("pre", "post"):
        er, cr, ne, nc = group_rows(u, exposure_col, win, exp_index, ctl_index, size_map)
        a1 = aggregate(er, LAD_FULL, ne)
        a0 = aggregate(cr, LAD_FULL, nc)
        pairs.append((a1, a0))
        pts[win] = point_estimate(a1, a0)

    def stat(v):
        pre_exc, post_exc = v[0][0], v[1][0]
        return [pre_exc * 1000, post_exc * 1000, (post_exc - pre_exc) * 1000]
    lo, hi, se, _ = bootstrap_stats(pairs, len(exp_index), len(ctl_index), reps=reps,
                                    seed=SEED, stat=stat)
    return {
        "pre_excess_per_1000": pts["pre"]["excess_per_1000"],
        "post_excess_per_1000": pts["post"]["excess_per_1000"],
        "did_excess_per_1000": pts["post"]["excess_per_1000"] - pts["pre"]["excess_per_1000"],
        "pre_p1": pts["pre"]["p1"], "pre_p0": pts["pre"]["p0_matched"],
        "post_p1": pts["post"]["p1"], "post_p0": pts["post"]["p0_matched"],
        "pre_ci95": [float(lo[0]), float(hi[0])],
        "post_ci95": [float(lo[1]), float(hi[1])],
        "did_ci95": [float(lo[2]), float(hi[2])],
        "did_se": float(se[2]),
    }


def main():
    u, coh, size_map, ctl_primary, ever_certified = load()
    universe_communes = set(u["commune"].astype(str).unique())
    ctl_never = universe_communes - ever_certified
    out = {"reps": REPS,
           "control_primary_n": len(ctl_primary),
           "control_never_ever_n": len(ctl_never)}

    exp_clean = cohort_set(coh, "flood2023", clean_only=True)
    exp_all = cohort_set(coh, "flood2023", clean_only=False)

    # ---- Attack 1a: matching ladder (etab, post) reproduced
    lad = {}
    for name, dims in [("S0_raw", []), ("S1_size", ["size"]),
                       ("S2_sector_size", ["sector", "size"]), ("S3_full", LAD_FULL)]:
        pe, _ = matched(u, exp_clean, ctl_primary, "commune", "post", size_map, dims=dims,
                        reps=REPS if name == "S3_full" else 0)
        lad[name] = {"excess_per_1000": pe["excess_per_1000"], "rate_ratio": pe["rate_ratio"],
                     "p1": pe["p1"], "p0_matched": pe["p0_matched"]}
        if name == "S3_full":
            lad[name]["excess_per_1000_ci95"] = pe["excess_per_1000_ci95"]
            lad[name]["mde_excess_per_1000"] = pe["mde_excess_per_1000"]
    out["attack1a_matching_ladder"] = lad

    # ---- Attack 1b: pre-period placebo and DiD (the real tooth)
    out["attack1b_did_flood2023_clean"] = did(u, exp_clean, ctl_primary, "commune", size_map)
    print("DiD flood2023 clean:", json.dumps(out["attack1b_did_flood2023_clean"], indent=0))

    # ---- Robustness grid: S3 matched excess (etab) under each cut
    grid = {}
    cuts = [
        ("flood2023_clean_ctlPrimary_post", exp_clean, ctl_primary, "post"),
        ("flood2023_all_ctlPrimary_post", exp_all, ctl_primary, "post"),
        ("flood2023_clean_ctlNeverEver_post", exp_clean, ctl_never, "post"),
        ("flood2023_clean_ctlPrimary_post1yr", exp_clean, ctl_primary, "post_1yr"),
        ("flood2023_clean_ctlPrimary_postext", exp_clean, ctl_primary, "post_ext"),
        ("flood2022_clean_ctlPrimary_post", cohort_set(coh, "flood2022", True), ctl_primary, "post"),
        ("drought2022_clean_ctlPrimary_post", cohort_set(coh, "drought2022", True), ctl_primary, "post"),
    ]
    for name, es, cs, win in cuts:
        pe, _ = matched(u, es, cs, "commune", win, size_map, reps=REPS)
        grid[name] = {
            "excess_per_1000": pe["excess_per_1000"],
            "excess_per_1000_ci95": pe["excess_per_1000_ci95"],
            "rate_ratio": pe["rate_ratio"],
            "mde_excess_per_1000": pe["mde_excess_per_1000"],
            "n_exposed": pe["n_exposed"], "coverage_share": pe["coverage_share"],
            "events_exposed_covered": pe["events_exposed_covered"],
        }
        print(f"  grid {name:42s} excess {pe['excess_per_1000']:+7.3f} "
              f"CI [{pe['excess_per_1000_ci95'][0]:+.3f},{pe['excess_per_1000_ci95'][1]:+.3f}] "
              f"MDE {pe['mde_excess_per_1000']:.3f} n {pe['n_exposed']:,}")
    out["attack1_robustness_grid"] = grid

    # least-favourable cut = the cut whose excess is most positive at the upper CI
    lf = max(grid.items(), key=lambda kv: kv[1]["excess_per_1000"])
    out["least_favourable_cut"] = {"name": lf[0], **lf[1]}

    # ---- Attack 2: address artefact across cohorts and horizons (etab vs siege)
    art = {}
    for coh_name in ["flood2023", "flood2022", "drought2022"]:
        es = cohort_set(coh, coh_name, clean_only=True)
        row = {}
        for exposure_col in ("commune", "siege_commune"):
            pe, _ = matched(u, es, ctl_primary, exposure_col, "post", size_map, reps=REPS)
            row[exposure_col] = {
                "excess_per_1000": pe["excess_per_1000"],
                "excess_per_1000_ci95": pe["excess_per_1000_ci95"],
                "rate_ratio": pe["rate_ratio"], "n_exposed": pe["n_exposed"],
            }
        row["wedge_per_1000"] = row["commune"]["excess_per_1000"] - row["siege_commune"]["excess_per_1000"]
        row["mde_etab"] = mde_rate(0.0086, row["commune"]["n_exposed"], 1.0)
        art[coh_name] = row
        print(f"  artefact {coh_name}: etab {row['commune']['excess_per_1000']:+.3f} "
              f"siege {row['siege_commune']['excess_per_1000']:+.3f} "
              f"wedge {row['wedge_per_1000']:+.3f}")
    out["attack2_address_artefact"] = art

    save_json(RES / "attack.json", out)


if __name__ == "__main__":
    main()
