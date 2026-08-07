"""UK-8 envelope check + digitisation-precision invariance (2026-08-07).

Stage: post-adjudication measurement pass, before repair.

Part 1 (DO THIS FIRST): the paper states a digitisation precision of
+/-0.5 pp for the seven Chart 4.4 bar values (MANUSCRIPT.md section 4.3,
5.3, 8; RESULTS.md section 0). Every rank statistic in the paper reads the
predictor off those bars, per scenario arm. This part enumerates, for each
arm and for error widths e in {0.2, 0.5, 1.0} pp, every strict sector
ordering achievable when each digitised value may move by at most e
(a reversal of i,j is achievable iff |v_i - v_j| < 2e), and recomputes the
headline-specification statistics under every achievable ordering. The
Late Action pooled rho is expected to be invariant (min adjacent gap
2.01 pp); the No Additional Action arm, promoted by the v2 adjudication as
the calendar-matched arm (+0.214), has adjacent gaps of 0.23 and 0.31 pp
and is expected NOT to be invariant. Both directions are reported.

Part 2 (ENVELOPE): derives the paper's full product space of
specifications from its own code with the validated shared tool
_shared-tools/candidate_space.py (AST inspection of code/v2/v2_common.py,
audited alongside code/03_analysis.py and code/03b_redteam.py), and
evaluates the statistic the abstract carries -- the pooled Spearman rho
between a scenario arm's digitised ranking and realised percentage excess
insolvency -- over every admissible cell, stratified by arm. True min and
max with winning cells, star comparison against the paper's own headline
base cell, and the sub-space slices the manuscript's section 7.1 sentence
claims to bound.

All outcome vectors come from the paper's own machinery (v2_common.Panel,
pct_excess_vec, fast_spearman, fast_wcorr); this script caches them per
outcome cell and VALIDATES the cache against a fresh v2_common.build_grid
run before using it (assert exact agreement on every row).

Run on the shared venv. Writes code/v2/_envelope_check_out.json and prints
a full log. Deterministic; no seeds needed (no simulation).
"""
import itertools
import json
import os
import sys

import numpy as np
import pandas as pd
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
SHARED_TOOLS = os.path.abspath(os.path.join(
    HERE, "..", "..", "..", "_shared-tools"))
sys.path.insert(0, SHARED_TOOLS)

import v2_common as vc  # noqa: E402  (the paper's own machinery)
from candidate_space import (  # noqa: E402
    CandidateSpace, SkipCell, module_literal, dict_keys, for_loop_levels)

OUT = {}


# =====================================================================
# Part 1. Digitisation precision
# =====================================================================
def achievable_orderings(vals, e):
    """Every strict ascending ordering (as a tuple of sector indices)
    achievable when each value may move by at most e. Reversal of the
    digitised order of i (higher) and j (lower) requires v_i - v_j < 2e."""
    n = len(vals)
    out = []
    for perm in itertools.permutations(range(n)):
        ok = True
        for a in range(n):
            for b in range(a + 1, n):
                i, j = perm[a], perm[b]  # i placed strictly below j
                if vals[i] - vals[j] >= 2 * e - 1e-12:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            out.append(perm)
    return out


def realise(vals, perm, e):
    """A concrete value vector inside the +/-e intervals realising `perm`
    (ascending). Greedy; asserts feasibility."""
    v = np.empty_like(vals)
    prev = -np.inf
    for i in perm:
        v[i] = max(vals[i] - e, prev + 1e-9)
        assert v[i] <= vals[i] + e + 1e-9, "infeasible ordering"
        prev = v[i]
    return v


def part1(data, classes):
    chart = data["chart"].set_index("cbes_sector").reindex(vc.SECTORS)
    arms = {a: chart[a].to_numpy(float) for a in vc.ARMS}

    # headline-specification realised outcome (official counts, flat2019,
    # 2021Q3-2024Q4, base mapping), via the paper's own machinery
    divpan, crop = vc.division_panels(data["gp"])
    panel = vc.Panel(vc.mapped_series(divpan, crop, vc.BASE_MAPPING,
                                      "n_official"))
    win = vc.qrange("2021Q3", "2024Q4")
    widx = [vc.QPOS[q] for q in win]
    pct, keep = vc.pct_excess_vec(panel, win, widx, "flat2019")
    assert keep.all()
    y_head = pct

    # rates outcome at the headline cell (flat2019 only, per the pipeline)
    act_s = vc.active_by_sector(data["act"], vc.BASE_MAPPING).reindex(
        columns=vc.SECTORS)
    act19 = act_s.loc[2019].to_numpy(float)
    # quarter x sector exposure MATRIX, as Panel.expected_vec consumes it
    # (see the 2026-08-07 fix note in v2_common.build_grid)
    actw = np.array([act_s.loc[int(q[:4])].to_numpy(float)
                     for q in win]) / 4.0
    pct_r, keep_r = vc.pct_excess_vec(panel, win, widx, "flat2019",
                                      act19, actw)
    assert keep_r.all()
    y_rate = pct_r
    # acceptance test: the corrected rates vector must reproduce the
    # paper's Table 6 (RESULTS.md section 5) to one decimal place
    table6 = {"Manufacturing (food)": 59.5, "Crop and animal production": 48.1,
              "Petrol and gas extraction, mining and quarrying": 33.3,
              "Forestry and fishing": 9.3, "Manufacturing (other)": 15.3,
              "Manufacturing (coke and petrol)": 11.1,
              "Gas, steam, electricity and AC supply": 2.0}
    for s, v in zip(vc.SECTORS, y_rate):
        assert abs(v - table6[s]) < 0.05, (s, v, table6[s])
    la_rates = vc.fast_spearman(
        stats.rankdata(chart["late_action_pp"].to_numpy(float)), y_rate)
    assert abs(la_rates - 0.035714285714285712) < 1e-12, la_rates
    print("acceptance: corrected rates vector reproduces Table 6 exactly; "
          f"LA rates rho {la_rates:+.4f} (paper: +0.036)")

    part = classes["class_index_by_bar"]
    res = {}
    for arm in vc.ARMS:
        vals = arms[arm]
        srt = np.sort(vals)
        gaps = np.round(np.diff(srt), 4).tolist()
        res[arm] = {"values": vals.tolist(), "adjacent_gaps_sorted": gaps,
                    "min_gap": float(min(gaps)), "by_e": {}}
        for e in (0.2, 0.5, 1.0):
            perms = achievable_orderings(vals, e)
            rho_counts, rho_rates, within = [], [], []
            for perm in perms:
                v = realise(vals, perm, e)
                xr = stats.rankdata(v)
                rho_counts.append(vc.fast_spearman(xr, y_head))
                rho_rates.append(vc.fast_spearman(xr, y_rate))
                cw = []
                for cls in (0, 1, 2):
                    ix = [k for k in range(7) if part[k] == cls]
                    if len(ix) == 2:
                        cw.append(float(np.sign(
                            (v[ix[1]] - v[ix[0]])
                            * (y_head[ix[1]] - y_head[ix[0]]))))
                    else:
                        cw.append(vc.fast_spearman(
                            stats.rankdata(v[ix]), y_head[ix]))
                within.append(cw)
            res[arm]["by_e"][str(e)] = {
                "n_orderings": len(perms),
                "pooled_rho_headline_set": sorted(set(
                    round(r, 4) for r in rho_counts)),
                "pooled_rho_rates_set": sorted(set(
                    round(r, 4) for r in rho_rates)),
                "within_class_sets": [sorted(set(round(w[c], 4)
                                              for w in within))
                                      for c in (0, 1, 2)],
            }
    OUT["part1"] = {
        "stated_precision_pp": 0.5,
        "cross_digitisation_agreement_pp": 0.2,
        "realised_headline_pct_excess": {s: round(float(v), 4) for s, v
                                         in zip(vc.SECTORS, y_head)},
        "realised_rates_pct_excess": {s: round(float(v), 4) for s, v
                                      in zip(vc.SECTORS, y_rate)},
        "arms": res,
    }
    print("\n== PART 1: digitisation precision ==")
    for arm in vc.ARMS:
        r = res[arm]
        print(f"\n{arm}: min adjacent gap {r['min_gap']:.2f} pp; "
              f"gaps {r['adjacent_gaps_sorted']}")
        for e, blk in r["by_e"].items():
            print(f"  e=+/-{e}: {blk['n_orderings']} achievable orderings; "
                  f"pooled rho set {blk['pooled_rho_headline_set']}; "
                  f"rates rho set {blk['pooled_rho_rates_set']}; "
                  f"within-class sets {blk['within_class_sets']}")
    return arms, y_head


# =====================================================================
# Part 2a. Outcome-cell cache, mirroring v2_common.build_grid exactly
# =====================================================================
def outcome_cache(data):
    divpan, crop = vc.division_panels(data["gp"])
    chart = data["chart"].set_index("cbes_sector").reindex(vc.SECTORS)
    wts = chart["exposure_share_pct"].to_numpy(float)
    cache = {}
    for mapping in itertools.product(vc.FOOD, vc.EXTR, vc.OTHM, vc.CROP):
        act_s = vc.active_by_sector(data["act"], mapping).reindex(
            columns=vc.SECTORS)
        act19 = act_s.loc[2019].to_numpy(float)
        max_act_year = int(act_s.index.max())
        panels = {}
        for cdef, ccol in vc.COUNT_DEFS.items():
            for margin, mcol in vc.MARGINS.items():
                col = ccol if margin == "all" else mcol
                defined_margin = (margin == "all") or (cdef == "official")
                if col not in panels:
                    panels[col] = vc.Panel(
                        vc.mapped_series(divpan, crop, mapping, col))
                panel = panels[col]
                for ws, we in itertools.product(vc.WIN_STARTS, vc.WIN_ENDS):
                    win = vc.qrange(ws, we)
                    if margin == "compulsory_only":
                        win = [q for q in win if q >= vc.COMPULSORY_FIRST_Q]
                    widx = [vc.QPOS[q] for q in win]
                    for baseline in vc.BASELINES:
                        for den in vc.DENOMINATORS:
                            defined = defined_margin and len(win) >= 4
                            if den == "rates_per_active_company":
                                defined = (defined
                                           and baseline == "flat2019"
                                           and int(we[:4]) <= max_act_year)
                            if not defined:
                                continue
                            if den == "rates_per_active_company":
                                actw = np.array(
                                    [act_s.loc[int(q[:4])].to_numpy(float)
                                     for q in win]) / 4.0
                                pct, keep = vc.pct_excess_vec(
                                    panel, win, widx, baseline, act19, actw)
                            else:
                                pct, keep = vc.pct_excess_vec(
                                    panel, win, widx, baseline)
                            if keep.sum() < 3:
                                continue
                            key = (mapping[0], mapping[1], mapping[2],
                                   mapping[3], cdef, margin, ws, we,
                                   baseline, den)
                            cache[key] = (pct[keep], keep.copy(), wts[keep])
    return cache


def validate_cache(grid, cache, arms_vals):
    """Every row of the paper's own grid must reproduce from the cache."""
    worst = 0.0
    for row in grid.itertuples(index=False):
        key = (row.food, row.extraction, row.other_manuf, row.crop,
               row.count_def, row.margin, row.win_start, row.win_end,
               row.baseline, row.denominator)
        y, keep, w = cache[key]
        xr = stats.rankdata(arms_vals[row.arm][keep])
        r = (vc.fast_spearman(xr, y) if row.weighting == "unweighted"
             else vc.fast_wcorr(xr, y, w))
        worst = max(worst, abs(r - row.rho))
    assert worst < 1e-12, f"cache does not reproduce the grid: {worst}"
    return worst


# =====================================================================
# Part 2b. Candidate space via the shared tool
# =====================================================================
def build_space():
    space = CandidateSpace(
        paper="UK-8",
        claim=("abstract statistic: pooled Spearman rho, digitised CBES "
               "Chart 4.4 arm ranking vs realised % excess insolvency, "
               "seven sectors"))
    v2c = space.add_source(os.path.join(HERE, "v2_common.py"), alias="v2c")
    a3 = space.add_source(os.path.join(HERE, "..", "03_analysis.py"),
                          alias="a3")
    rt = space.add_source(os.path.join(HERE, "..", "03b_redteam.py"),
                          alias="rt")

    # arm and count definition are claimed from BOTH the v2 grid module and
    # the pipeline's own 03_analysis.py loops, so the dimension is anchored
    # in the paper's pipeline, not only in the attack machinery.
    space.add_dimension("arm", module_literal(v2c, "ARMS"),
                        for_loop_levels(a3, target="pred"), role="stratum")
    space.add_dimension("count_def", dict_keys(v2c, "COUNT_DEFS"),
                        for_loop_levels(a3, target="defn"))
    space.add_dimension("margin", dict_keys(v2c, "MARGINS"))
    space.add_dimension("baseline", module_literal(v2c, "BASELINES"))
    space.add_dimension("win_start", module_literal(v2c, "WIN_STARTS"))
    space.add_dimension("win_end", module_literal(v2c, "WIN_ENDS"))
    space.add_dimension("weighting", module_literal(v2c, "WEIGHTINGS"))
    space.add_dimension("denominator", module_literal(v2c, "DENOMINATORS"))
    space.add_dimension("food", dict_keys(v2c, "FOOD"))
    space.add_dimension("extraction", dict_keys(v2c, "EXTR"))
    space.add_dimension("other_manuf", dict_keys(v2c, "OTHM"))
    space.add_dimension("crop", dict_keys(v2c, "CROP"))

    space.exclude_when(
        "margin_subcounts_are_definition_free",
        lambda c: c["margin"] != "all" and c["count_def"] == "broad",
        kind="structural",
        reason=("the procedure margins are read off single panel columns "
                "(n_cvl, n_compulsory, n_admin) that the official/broad "
                "switch never touches, so broad x margin would duplicate "
                "official x margin rather than name a distinct "
                "specification"))
    space.exclude_when(
        "rates_defined_only_for_flat2019",
        lambda c: (c["denominator"] == "rates_per_active_company"
                   and c["baseline"] != "flat2019"),
        kind="undefined",
        reason=("the pipeline constructs the rate expectation only as the "
                "2019 rate per active company times active companies in "
                "each window quarter (03b_redteam.py section 6); under any "
                "other baseline the rate denominator enters no formula"))
    space.exclude_when(
        "rates_denominator_ends_2024",
        lambda c: (c["denominator"] == "rates_per_active_company"
                   and c["win_end"] == "2025Q4"),
        kind="not_published",
        reason=("the ONS UK Business Counts active-company series pulled "
                "by 01_download.py covers 2016-2024 only; no denominator "
                "exists for any 2025 quarter"))
    return space


DISMISSALS = {
    # ---- calendar scaffolding (quarter-index construction, trend-fit and
    # baseline component quarters; the window dimension itself is claimed)
    "levels:6a728550f4": "calendar scaffolding: the 2016-2026 quarter index "
                         "(ALL_Q), not a specification choice",
    "levels:d1be96124d": "calendar scaffolding: the four quarters of a year "
                         "inside quarter-index comprehensions",
    "levels:281c226ffe": "the 2016-19 trend-fit years are a component of "
                         "the trend baselines already claimed (BASELINES)",
    "levels:cecebff71f": "the 2021-24 crisis-window years are a component "
                         "of the window dimensions already claimed",
    "levels:49e843cd04": "the 2018-19 years are a component of the "
                         "avg2018_19 baseline level already claimed",
    "name:BASE_Q": "the 2019 baseline quarters are a component of the "
                   "flat2019 and seasonal2019 baseline levels already "
                   "claimed (BASELINES)",
    "levels:27b99bb922": "the 2017-19 years are a component of the "
                         "avg2017_19 baseline level already claimed",
    # ---- components and iteration sites of claimed dimensions
    "levels:3fe2e0f7a7": "division list inside the C13-32 mapping level: a "
                         "component of the other_manuf dimension's levels",
    "levels:291d99932d": "division list inside the C13-33 mapping level: a "
                         "component of the other_manuf dimension's levels",
    "cmp:baseline": "dispatch switch of the baseline dimension already "
                    "claimed from BASELINES; identical level set",
    "cmp:margin": "dispatch of the margin dimension already claimed from "
                  "MARGINS (all vs sub-count column)",
    "v2_common.py:379": "iteration site of the four mapping dimensions "
                        "already claimed (FOOD x EXTR x OTHM x CROP)",
    "v2_common.py:391": "iteration site of the window dimensions already "
                        "claimed (WIN_STARTS x WIN_ENDS)",
    "03b_redteam.py:520": "the pipeline's own 36-mapping product: same "
                          "level sets as the four claimed mapping "
                          "dimensions, iterated in 03b section 5",
    "levels:5b3fcab1e4": "sector-level 2017-19/2018-19 baseline labels: "
                         "components of the baseline dimension already "
                         "claimed",
    # ---- headline base cell and per-cell record constructors
    "kw:count_def": "call sites of the headline base-cell dict and the "
                    "per-cell record constructor; values are levels of the "
                    "claimed count_def dimension",
    "kw:margin": "headline base-cell dict / record constructor; levels of "
                 "the claimed margin dimension",
    "kw:win_start": "headline base-cell dict / record constructor; levels "
                    "of the claimed win_start dimension",
    "kw:win_end": "headline base-cell dict / record constructor; levels of "
                  "the claimed win_end dimension",
    "kw:baseline": "headline base-cell dict / record constructor; levels "
                   "of the claimed baseline dimension",
    "kw:denominator": "headline base-cell dict / record constructor; "
                      "levels of the claimed denominator dimension",
    "kw:weighting": "headline base-cell dict / record constructor; levels "
                    "of the claimed weighting dimension",
    "name:HEADLINE": "the paper's headline base cell: coordinates on "
                     "dimensions already claimed, not a new dimension",
    "name:BASE_MAPPING": "the base cell's coordinates on the four mapping "
                         "dimensions already claimed (FOOD/EXTR/OTHM/CROP)",
    # ---- estimand constants, not knobs
    "name:SECTORS": "the estimand's seven published sectors; the sector "
                    "universe is the object under test, not a knob",
    "name:EXCLUDE_SECTIONS": "sections O/T/U/V are outside the estimand "
                             "(no corporate insolvency / industry not "
                             "captured); fixed by the register, not varied",
    "name:DROP_CBES": "panel hygiene: drops the Unknown and Excluded "
                      "buckets that are outside the estimand by register",
    "levels:aabfa6c52f": "the SIC 2007 division-to-section boundary table, "
                         "a fixed statutory taxonomy, not a choice",
    "cmp:d": "special-casing of divisions 19/35 inside the fixed SIC "
             "mapping construction, not a specification switch",
    "name:cols": "the five count columns are the union of the count_def "
                 "and margin dimensions already claimed",
    "levels:068ff0cf40": "index loop over the seven estimand sectors "
                         "(range(len(SECTORS))), not a level set",
    # ---- diagnostics that are not the abstract's statistic
    "levels:0d5b5c4cb4": "thresholds (-0.5, -0.643) inside the exact "
                         "evidence quantification of RESULTS 3.3, a "
                         "diagnostic on the statistic, not a spec of it",
    "levels:a83f7e7466": "true-rho grid of the power simulation (RESULTS "
                         "3.3), a design diagnostic, not a specification",
    "levels:c83feb879a": "flagged/rest group labels of the section-4 DiD "
                         "contrast, a different statistic from the "
                         "abstract's rank correlation",
    "levels:5860c132a6": "DiD specification loop of 03_analysis (section "
                         "6.8 gradient), a different statistic from the "
                         "abstract's rank correlation",
    "levels:a06b32f08c": "reporting slice: the exposure-weighting "
                         "diagnostic's three variant columns re-index "
                         "cells of the claimed window/count_def dimensions",
    "levels:5295cb43e1": "reporting slice: 03_analysis's named variants "
                         "(headline, post-CIGA, broad) re-label cells of "
                         "the claimed window and count_def dimensions",
    "cmp:label": "dispatch of the sector-baseline labels dismissed above "
                 "(components of the claimed baseline dimension)",
    "cmp:vname": "dispatch of the reporting-slice variant labels "
                 "dismissed above",
    # ---- dataframe / IO plumbing
    "kw:columns": "pandas plumbing (reindex/DataFrame column lists), not "
                  "an analysis specification",
    "kw:index": "pandas plumbing (pivot/to_csv index arguments), not an "
                "analysis specification",
    "kw:values": "pandas pivot value-column plumbing, not an analysis "
                 "specification",
    "kw:axis": "numpy/pandas axis arguments, not an analysis "
               "specification",
    "kw:on": "pandas merge key plumbing, not an analysis specification",
    "kw:subset": "pandas dropna subset plumbing, not an analysis "
                 "specification",
    "kw:tol": "agreement tolerances of the referee-value checker, a "
              "verification harness, not a specification",
    "kw:fmt": "print formatting of the referee-value checker, not a "
              "specification",
}


# =====================================================================
def main():
    print("== loading ==")
    data = vc.load()
    classes = data["classes"]

    arms_vals, y_head = part1(data, classes)

    print("\n== building the paper's own grid (v2_common.build_grid) ==")
    part = classes["class_index_by_bar"]
    subsets = {
        "transition_union": [vc.SECTORS[k] for k in range(7)
                             if part[k] in (0, 1)],
        "physical": [vc.SECTORS[k] for k in range(7) if part[k] == 2],
    }
    grid, nominal = vc.build_grid(data, subsets=subsets)
    print(f"grid rows {len(grid):,} of nominal {nominal:,}")

    print("\n== outcome cache + validation ==")
    cache = outcome_cache(data)
    print(f"outcome cells cached: {len(cache):,}")
    worst = validate_cache(grid, cache, {
        a: data["chart"].set_index("cbes_sector").reindex(vc.SECTORS)[a]
        .to_numpy(float) for a in vc.ARMS})
    print(f"cache reproduces every grid row exactly "
          f"(max |diff| = {worst:.2e})")

    # ---- per-achievable-ordering grid distributions at e = 0.5
    chart = data["chart"].set_index("cbes_sector").reindex(vc.SECTORS)
    print("\n== grid distributions under every achievable ordering "
          "(e = +/-0.5 pp) ==")
    pert = {}
    for arm in vc.ARMS:
        vals = chart[arm].to_numpy(float)
        perms = achievable_orderings(vals, 0.5)
        stats_rows = []
        for perm in perms:
            v = realise(vals, perm, 0.5)
            rhos = []
            for (key, (y, keep, w)) in cache.items():
                xr = stats.rankdata(v[keep])
                r_u = vc.fast_spearman(xr, y)
                r_w = vc.fast_wcorr(xr, y, w)
                if np.isfinite(r_u):
                    rhos.append(r_u)
                if np.isfinite(r_w):
                    rhos.append(r_w)
            rhos = np.array(rhos)
            head_key = ("C10-12", "B05-09", "C13-33 ex19", "A01",
                        "official", "all", "2021Q3", "2024Q4", "flat2019",
                        "counts")
            yh, keeph, _ = cache[head_key]
            head_rho = vc.fast_spearman(stats.rankdata(v[keeph]), yh)
            stats_rows.append({
                "ordering": [vc.SECTORS[i] for i in perm],
                "headline_rho": round(float(head_rho), 4),
                "n_cells": int(len(rhos)),
                "median_rho": round(float(np.median(rhos)), 4),
                "share_positive": round(float((rhos > 0).mean()), 4),
            })
        pert[arm] = stats_rows
        print(f"\n{arm}: {len(perms)} orderings")
        for s in stats_rows:
            print(f"  headline {s['headline_rho']:+.4f}  median "
                  f"{s['median_rho']:+.4f}  share>0 {s['share_positive']:.3f}")
    OUT["part1_grid_under_perturbation"] = pert

    # ---- candidate space
    print("\n== candidate space (shared tool) ==")
    space = build_space()
    for k, v in DISMISSALS.items():
        space.dismiss(k, v)
    space.build()
    print(space.summary())

    lookup = {}
    for row in grid.itertuples(index=False):
        lookup[(row.food, row.extraction, row.other_manuf, row.crop,
                row.count_def, row.margin, row.win_start, row.win_end,
                row.baseline, row.denominator, row.arm,
                row.weighting)] = float(row.rho)

    def statistic(cell):
        key = (cell["food"], cell["extraction"], cell["other_manuf"],
               cell["crop"], cell["count_def"], cell["margin"],
               cell["win_start"], cell["win_end"], cell["baseline"],
               cell["denominator"], cell["arm"], cell["weighting"])
        if key not in lookup:
            raise SkipCell("rho not computable by the pipeline on the data "
                           "(undefined or non-finite)")
        return lookup[key]

    results = space.extremes_by_stratum(statistic)
    OUT["part2"] = {"counts": space.counts(), "strata": {}}
    head_base = {"food": "C10-12", "extraction": "B05-09",
                 "other_manuf": "C13-33 ex19", "crop": "A01",
                 "count_def": "official", "margin": "all",
                 "win_start": "2021Q3", "win_end": "2024Q4",
                 "baseline": "flat2019", "denominator": "counts",
                 "weighting": "unweighted"}
    from candidate_space import Cell
    for stratum, res in results.items():
        arm = stratum["arm"]
        vals = np.array(list(res.values.values()))
        blk = {
            "n_evaluated": res.n_evaluated,
            "n_admissible": res.n_admissible,
            "n_skipped": res.n_skipped,
            "min": res.min_value, "min_cell": res.min_cell.label(),
            "max": res.max_value, "max_cell": res.max_cell.label(),
            "median": float(np.median(vals)),
            "share_positive": float((vals > 0).mean()),
            "n_positive": int((vals > 0).sum()),
        }
        base_cell = next(c for c in res.values
                         if c.as_dict() == head_base)
        blk["headline_cell_rho"] = float(res.values[base_cell])
        star = res.star_comparison(base_cell)
        blk["star"] = star
        # section 7.1 scoped slice: four level baselines, counts, unweighted
        LEVELS = ("flat2019", "seasonal2019", "avg2018_19", "avg2017_19")
        sl = {c: v for c, v in res.values.items()
              if c["baseline"] in LEVELS and c["denominator"] == "counts"
              and c["weighting"] == "unweighted"}
        sv = np.array(list(sl.values()))
        mn = min(sl, key=lambda c: sl[c])
        mx = max(sl, key=lambda c: sl[c])
        blk["s71_slice_level_counts_unweighted"] = {
            "n": len(sl), "min": float(sv.min()), "min_cell": mn.label(),
            "max": float(sv.max()), "max_cell": mx.label(),
            "n_positive": int((sv > 0).sum()),
            "n_positive_official": int(sum(
                1 for c, v in sl.items()
                if v > 0 and c["count_def"] == "official")),
        }
        OUT["part2"]["strata"][arm] = blk
        print(f"\n--- stratum arm={arm} ---")
        print(f"evaluated {res.n_evaluated:,} of {res.n_admissible:,} "
              f"admissible (skipped {res.n_skipped})")
        print(f"TRUE MIN {res.min_value:+.4f} at {res.min_cell.label()}")
        print(f"TRUE MAX {res.max_value:+.4f} at {res.max_cell.label()}")
        print(f"median {blk['median']:+.4f}; positive "
              f"{blk['n_positive']:,} ({blk['share_positive']:.1%})")
        print(f"star through headline base cell: {star}")
        s71 = blk["s71_slice_level_counts_unweighted"]
        print(f"s7.1 slice (4 level baselines x counts x unweighted, "
              f"n={s71['n']:,}): [{s71['min']:+.4f}, {s71['max']:+.4f}], "
              f"{s71['n_positive']} positive "
              f"({s71['n_positive_official']} official)")

    with open(os.path.join(HERE, "_envelope_check_out.json"), "w") as fh:
        json.dump(OUT, fh, indent=1, default=str)
    print("\nwritten: _envelope_check_out.json")


if __name__ == "__main__":
    main()
