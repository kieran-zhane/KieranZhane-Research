#!/usr/bin/env python3
"""UK18 (CR-3) step 2: NAME the abstract-carrying statistic, then compute it.

THE STATISTIC (fixed here, before 12_attack.py runs and before any defence is
written): the share of UK company winding-up petitions whose petitioning creditor
is HM Revenue and Customs, over the census of 24,688 petitions published in the
Gazette between 2022-01-01 and 2026-07-19, together with the change in that share
between calendar 2022 and calendar 2025.

Three estimators are computed, in increasing order of design fidelity. They are
all reported, because the difference between them is a result:

  E0  pooled sample share, unweighted. This is what Stage 0 reported (48.2%). It
      pools 2016 and 2019 backfill notices with the 2022-2026 window and gives
      every sampled year equal weight although the census years differ in size by
      a factor of 2.1. It is a sample statistic, not a census statistic.
  E1  year-stratified design estimate. Sample HMRC rate within each publication
      year, weighted by that year's census petition count. Correct for the census,
      but with n = 60 per year the annual rates carry +/- 12 pp of sampling error.
  E2  post-stratified on the census-observable notice template. The court heading
      survives the feed's 201-character truncation for all 24,688 notices, so the
      template is known for the WHOLE census and for every sampled notice. Six of
      the nine templates are degenerate in the labelled sample: five at zero
      (0 HMRC of 85, 0 of 40, 0 of 12, 0 of 5, 0 of 2) and one perfect
      (125 HMRC of 125), so post-stratification removes most of the sampling
      error rather than a little.

Uncertainty: Jeffreys-prior Monte Carlo over the stratum rates (20,000 draws,
SEED=0), which is the only honest treatment of strata observed at 0 of 85 and
125 of 125, where a plug-in binomial variance is exactly zero. Wilson intervals
are reported alongside for the raw per-year sample shares.

Outputs: results/headline.json
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import uk18lib as L  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
RESULTS = ROOT / "results"
DRAWS = 20000

STATEMENT = (
    "HMRC's share of UK company winding-up petitions, Gazette census of 24,688 "
    "petitions published 2022-01-01 to 2026-07-19, and its change from 2022 to 2025"
)


def template_cells(cen: pd.DataFrame, lab: pd.DataFrame, year: str | None = None):
    """(N_t, k_t, n_t) per census template. Rates pooled over 2022-2026 with
    census cell weights; census counts N_t taken for `year` if given."""
    sub = cen if year is None else cen[cen.year == year]
    N = sub.template.value_counts()
    cells, detail = [], {}
    for t in L.TEMPLATE_ORDER:
        N_t = int(N.get(t, 0))
        if N_t == 0:
            continue
        g = lab[lab.template == t]
        cells.append((N_t, int(g.hmrc_v2.sum()), int(len(g))))
        detail[t] = {"N": N_t, "k": int(g.hmrc_v2.sum()), "n": int(len(g))}
    return cells, detail


def main() -> None:
    cen = pd.read_parquet(PROC / "census_petitions.parquet")
    lab_all = pd.read_parquet(PROC / "labelled_sample.parquet")
    core = lab_all[~lab_all.stratum.str.contains("backfill")].copy()
    parsed = core[core.pet_v2.notna()].copy()

    out: dict = {"paper": "UK18", "step": "11_headline", "seed": L.SEED,
                 "statistic_named_before_attack": STATEMENT}

    years = ["2022", "2023", "2024", "2025", "2026"]
    Ny = cen.groupby("year").size()

    # ------------------------------------------------------------------ E0
    all_parsed = lab_all[lab_all.pet_v2.notna()]
    e0_k, e0_n = int((all_parsed.ctype_v2 == "hmrc").sum()), int(len(all_parsed))
    e0 = e0_k / e0_n
    out["E0_pooled_sample_unweighted_incl_backfill"] = {
        "k": e0_k, "n": e0_n, "point": round(e0, 4),
        "wilson95": [round(x, 4) for x in L.wilson(e0_k, e0_n)],
        "note": "the Stage-0 figure; pools 2016 and 2019 with 2022-2026 and ignores census year sizes",
    }

    # ------------------------------------------------------------------ E1
    per_year = {}
    cells_year = []
    for y in years:
        g = parsed[parsed.year == y]
        k, n = int(g.hmrc_v2.sum()), int(len(g))
        lo, hi = L.wilson(k, n)
        per_year[y] = {"k": k, "n": n, "share": round(k / n, 4),
                       "wilson95": [round(lo, 4), round(hi, 4)],
                       "census_N": int(Ny[y])}
        cells_year.append((int(Ny[y]), k, n))
    e1_pt, e1_se, e1_lo, e1_hi, _ = L.strat_estimate(cells_year)
    e1_mc, e1_mlo, e1_mhi, e1_draws = L.poststrat_posterior(cells_year, DRAWS, L.SEED)
    out["E1_year_stratified_design"] = {
        "per_year": per_year,
        "point": round(e1_pt, 4), "se": round(e1_se, 4),
        "normal95": [round(e1_lo, 4), round(e1_hi, 4)],
        "jeffreys_mc95": [round(e1_mlo, 4), round(e1_mhi, 4)],
        "note": "census year weights, sample rates; n=60 per year",
    }

    # ------------------------------------------------------------------ E2
    # rates by template, pooled 2022-2026 with census cell weights
    cell_pool = {}
    for t in L.TEMPLATE_ORDER:
        g = parsed[parsed.template == t]
        num = den = 0.0
        by_year = {}
        for y in years:
            N_ty = int(((cen.year == y) & (cen.template == t)).sum())
            gy = g[g.year == y]
            by_year[y] = {"N": N_ty, "k": int(gy.hmrc_v2.sum()), "n": int(len(gy))}
            if len(gy) and N_ty:
                num += N_ty * gy.hmrc_v2.mean()
                den += N_ty
        r = (num / den) if den else None
        n_tot, k_tot = int(len(g)), int(g.hmrc_v2.sum())
        cell_pool[t] = {
            "n_labelled": n_tot, "k_hmrc": k_tot,
            "rate_unweighted": round(k_tot / n_tot, 4) if n_tot else None,
            "rate_census_weighted": round(r, 4) if r is not None else None,
            "wilson95_unweighted": [round(x, 4) for x in L.wilson(k_tot, n_tot)] if n_tot else None,
            "census_N_total": int((cen.template == t).sum()),
            "census_share": round(float((cen.template == t).mean()), 4),
            "by_year": by_year,
        }

    def e2_for(year: str | None):
        cells, detail = template_cells(cen, parsed, year)
        pt, se, lo, hi, unl = L.strat_estimate(cells)
        mc, mlo, mhi, draws = L.poststrat_posterior(cells, DRAWS, L.SEED)
        mlo_b, mhi_b = L.manski_bounds(cells)
        return {"point": round(pt, 4), "se": round(se, 4),
                "normal95": [round(lo, 4), round(hi, 4)],
                "jeffreys_mc95": [round(mlo, 4), round(mhi, 4)],
                "unlabelled_stratum_weight": round(unl, 4),
                "manski_bounds": [round(mlo_b, 4), round(mhi_b, 4)],
                "cells": detail}, draws

    e2_all, e2_draws = e2_for(None)
    e2_years = {}
    year_draws = {}
    for y in years:
        e2_years[y], year_draws[y] = e2_for(y)

    out["E2_poststratified_on_census_template"] = {
        "template_rates": cell_pool,
        "overall": e2_all,
        "by_year": {y: {k: v for k, v in e2_years[y].items() if k != "cells"} for y in years},
    }

    # ---------------------------------------------- the 2022 -> 2025 change
    d_draws = year_draws["2025"] - year_draws["2022"]
    change = {
        "E1_2022": per_year["2022"]["share"], "E1_2025": per_year["2025"]["share"],
        "E1_change_pp": round(100 * (per_year["2025"]["share"] - per_year["2022"]["share"]), 1),
        "E1_change_z_p": [round(x, 4) for x in L.two_prop_z(
            per_year["2022"]["k"], per_year["2022"]["n"],
            per_year["2025"]["k"], per_year["2025"]["n"])],
        "E2_2022": e2_years["2022"]["point"], "E2_2025": e2_years["2025"]["point"],
        "E2_change_pp": round(100 * (e2_years["2025"]["point"] - e2_years["2022"]["point"]), 1),
        "E2_change_mc95_pp": [round(100 * float(np.quantile(d_draws, 0.025)), 1),
                              round(100 * float(np.quantile(d_draws, 0.975)), 1)],
        "E2_change_ratio": round(e2_years["2025"]["point"] / e2_years["2022"]["point"], 2),
    }
    out["headline_change_2022_to_2025"] = change

    # ------------------------------------------------- implied petition counts
    counts = {}
    for y in years:
        N = int(Ny[y])
        p = e2_years[y]["point"]
        lo, hi = e2_years[y]["jeffreys_mc95"]
        counts[y] = {
            "petitions_total": N,
            "hmrc_implied": int(round(N * p)),
            "hmrc_implied_95": [int(round(N * lo)), int(round(N * hi))],
            "non_hmrc_implied": int(round(N * (1 - p))),
            "non_hmrc_implied_95": [int(round(N * (1 - hi))), int(round(N * (1 - lo)))],
        }
    out["implied_annual_counts_E2"] = counts

    # --------------------------------------------------------- the headline
    out["headline"] = {
        "statistic": STATEMENT,
        "preferred_estimator": "E2 post-stratified on census-observable notice template",
        "point": e2_all["point"],
        "ci95": e2_all["jeffreys_mc95"],
        "stage0_value_for_comparison": round(e0, 4),
        "correction_vs_stage0_pp": round(100 * (e2_all["point"] - e0), 1),
        "year_profile_E2": {y: e2_years[y]["point"] for y in years},
        "year_profile_E1_sample": {y: per_year[y]["share"] for y in years},
    }

    (RESULTS / "headline.json").write_text(json.dumps(out, indent=2))

    print("UK18 step 11: the abstract-carrying statistic, named then computed")
    print(f"  STATISTIC: {STATEMENT}")
    print(f"\n  E0 pooled sample, unweighted, incl. 2016/2019 backfill (the Stage-0 number): "
          f"{e0:.1%} (k={e0_k}, n={e0_n}, Wilson {out['E0_pooled_sample_unweighted_incl_backfill']['wilson95']})")
    print(f"  E1 year-stratified design estimate: {e1_pt:.1%} "
          f"(SE {e1_se:.3f}, 95% {e1_lo:.1%}-{e1_hi:.1%})")
    print(f"  E2 post-stratified on census template: {e2_all['point']:.1%} "
          f"(95% {e2_all['jeffreys_mc95'][0]:.1%}-{e2_all['jeffreys_mc95'][1]:.1%}, "
          f"Manski {e2_all['manski_bounds'][0]:.1%}-{e2_all['manski_bounds'][1]:.1%})")
    print("\n  template rates in the labelled sample (the reason E2 is sharp):")
    for t, d in cell_pool.items():
        if d["n_labelled"]:
            print(f"    {t:22s} census {d['census_share']:6.2%}  HMRC {d['k_hmrc']:3d}/{d['n_labelled']:3d} "
                  f"= {d['rate_unweighted']:.3f}  Wilson {d['wilson95_unweighted']}")
        else:
            print(f"    {t:22s} census {d['census_share']:6.2%}  NO LABELLED NOTICE (Manski width)")
    print("\n  HMRC share by year:")
    print(f"    {'year':6s} {'E1 sample (n=60)':>22s} {'E2 census post-strat':>26s} {'petitions':>10s}")
    for y in years:
        pv = per_year[y]
        e2 = e2_years[y]
        print(f"    {y:6s} {pv['share']:8.1%} [{pv['wilson95'][0]:.1%},{pv['wilson95'][1]:.1%}]"
              f"   {e2['point']:10.1%} [{e2['jeffreys_mc95'][0]:.1%},{e2['jeffreys_mc95'][1]:.1%}]"
              f"   {pv['census_N']:10,d}")
    print(f"\n  2022 -> 2025 change: E1 sample {change['E1_change_pp']:+.1f} pp "
          f"(z={change['E1_change_z_p'][0]:.2f}, p={change['E1_change_z_p'][1]:.2g}); "
          f"E2 census {change['E2_change_pp']:+.1f} pp "
          f"(95% {change['E2_change_mc95_pp'][0]:+.1f} to {change['E2_change_mc95_pp'][1]:+.1f} pp), "
          f"ratio {change['E2_change_ratio']}x")
    print("\n  implied petition counts (E2):")
    for y in years:
        c = counts[y]
        print(f"    {y}: total {c['petitions_total']:5,d}  HMRC {c['hmrc_implied']:5,d} "
              f"{c['hmrc_implied_95']}  non-HMRC {c['non_hmrc_implied']:5,d} {c['non_hmrc_implied_95']}")
    print(f"\n  wrote {RESULTS/'headline.json'}")


if __name__ == "__main__":
    main()
