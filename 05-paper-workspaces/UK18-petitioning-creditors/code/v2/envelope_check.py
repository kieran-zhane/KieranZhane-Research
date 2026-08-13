#!/usr/bin/env python3
"""UK-18 envelope check: the abstract statistic over its derived product space.

The space is DERIVED from the paper's own analysis code by
_shared-tools/candidate_space.py (AST inspection; hand-written lists refused):

  D_estimator    from the loop `for est in [...]`  in a1_dominance.run_attack
  D_uncertainty  from the loop `for unc in [...]`  in a1_dominance.run_attack
  D_band         from the loop `for band in [...]` in a1_dominance.run_attack

The statistic the abstract carries is the window HMRC share of advertised
petitions. Three functionals are evaluated over every admissible cell: the
point estimate, the 95 per cent interval lower bound and the upper bound.
Published bounds compared against: point 0.506 (E2, preferred), "least
favourable admissible interval" 0.446 to 0.559 (E1 normal).

Lower bounds are cross-checked cell by cell against the paper's own
a1_dominance.run_attack grid (SEED=0), which the v2 ADJUDICATOR independently
rebuilt; upper bounds mirror the identical code paths. The dominance ratio
R = HMRC share / residual share (Section 5.1's factor 1.36) is evaluated over
the same space as a secondary statistic. The volume-recovery statistic re-runs
the paper's own a2_volume.run_attack to name both extreme bases.

Outputs: code/v2/_envelope.json and a printed report. SEED=0 throughout.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
WS = HERE.parents[1]
sys.path.insert(0, str(WS.parents[0] / "_shared-tools"))
sys.path.insert(0, str(HERE))

from candidate_space import CandidateSpace, for_loop_levels  # noqa: E402

import a1_dominance as A  # noqa: E402
import a2_volume as A2    # noqa: E402
import v2lib as V         # noqa: E402
from v2lib import L       # noqa: E402

T = L.TEMPLATE_ORDER


# ---------------------------------------------------------------- cell values
def cell_table(lab, cen):
    """(point, lo95, hi95) per (estimator, uncertainty) cell, band off.

    Identical code paths to a1_dominance.run_attack for the point and the lower
    bound (same seeds, same draw counts); the upper bound is the mirrored
    quantile or z-limit of the same object.
    """
    rows, Ny, Nt = A._prep(lab, cen)
    pt = A._point(rows, Ny, Nt)
    acc = A._boot(rows, Ny, Nt, A.BOOT, V.SEED)
    cells = {
        "pool": [(len(cen), int(lab.hmrc_v2.sum()),
                  int((lab.ctype_v2 == V.RESIDUAL).sum()), int(len(lab)))],
        "E1_year": A._cells3(lab, cen, "year", V.YEARS),
        "E2_template": A._cells3(lab, cen, "template", T),
    }
    out = {}
    for est in ["pool", "E1_year", "E2_template"]:
        p1, p2 = pt[est]
        c3 = cells[est]
        if est == "pool":
            n = len(lab)
            v1 = p1 * (1 - p1) / n
            se1 = v1 ** .5
        else:
            by = "year" if est == "E1_year" else "template"
            m = V.multinomial_cells(lab.assign(_res=(lab.ctype_v2 == V.RESIDUAL)),
                                    cen, by, "hmrc_v2", "_res")
            _, _, v1, _, _ = V.strat_multinomial_moments(m)
            se1 = v1 ** .5
        for unc in ["normal", "wilson", "jeffreys_mc", "day_cluster_boot"]:
            if unc == "normal":
                lo, hi = p1 - 1.96 * se1, p1 + 1.96 * se1
            elif unc == "wilson":
                if est == "pool":
                    lo, hi = L.wilson(int(lab.hmrc_v2.sum()), len(lab))
                else:
                    n1 = p1 * (1 - p1) / v1 if v1 > 0 else 1e9
                    lo, hi = L.wilson(int(round(p1 * n1)), int(round(n1)))
            elif unc == "jeffreys_mc":
                if est == "pool":
                    k, n = int(lab.hmrc_v2.sum()), len(lab)
                    dr = L.jeffreys_draws(k, n, A.DRAWS, np.random.default_rng(V.SEED))
                    lo, hi = float(np.quantile(dr, .025)), float(np.quantile(dr, .975))
                else:
                    cc = [(a, b, d) for a, b, _, d in c3]
                    mc = L.poststrat_posterior(cc, A.DRAWS, V.SEED)
                    lo, hi = mc[1], mc[2]
            else:
                a = acc[est][:, 0]
                lo, hi = float(np.quantile(a, .025)), float(np.quantile(a, .975))
            out[(est, unc)] = {"point": p1, "lo95": lo, "hi95": hi}
    return out


def main():
    cen, lab = V.load_census(), V.load_labelled()

    # ---------------------------------------------------------- derive space
    space = CandidateSpace(
        paper="UK-18",
        claim="abstract statistic: window HMRC share of advertised petitions "
              "(point and 95 per cent interval bounds), 2022-01-01 to 2026-07-19")
    a1 = space.add_source(HERE / "a1_dominance.py", alias="a1")
    space.add_source(HERE / "v2lib.py", alias="V")
    space.add_source(WS / "code" / "uk18lib.py", alias="L")

    space.add_dimension("D_estimator", for_loop_levels(a1, target="est"))
    space.add_dimension("D_uncertainty", for_loop_levels(a1, target="unc"))
    space.add_dimension("D_band", for_loop_levels(a1, target="band"))

    space.exclude_when(
        "band_double_counts_stratum_uncertainty",
        lambda c: bool(c["D_band"]),
        kind="structural",
        reason="the homogeneity band is the pooled Wilson half-width over the "
               "same nine stratum rates whose sampling variance the interval "
               "treatment already carries, so subtracting it from an interval "
               "bound counts one uncertainty twice and the result is not a 95 "
               "per cent bound of any estimator; both registered claim-true "
               "controls fail on this sub-grid (a true share of 0.620 returns "
               "a bound of 0.3812 where 0.446 must be cleared, a true ratio "
               "of 3.50 returns a 2.5th percentile of 1.0327 where 1.10 must "
               "be cleared; V2-RUN.md section 1), which is the register's own "
               "test for a cell space that cannot score.")

    # judgements on every audited construct no dimension claims
    space.dismiss("name:T", "the nine template families are the fixed "
                  "post-stratification partition of the E2 estimator, applied "
                  "identically in every cell; a stratum list, not a knob")
    space.dismiss("name:TEMPLATE_ORDER", "same stratum list at its definition "
                  "site in uk18lib; the fixed E2 partition, not a knob")
    space.dismiss("name:YEARS", "the five publication years are the strata the "
                  "window statistic pools by census weights; reporting axes of "
                  "the single window share, not alternative specifications")
    space.dismiss("levels:86c1b32610", "range(5) indexes the same five years "
                  "inside the bootstrap; array plumbing over a stratum list")
    space.dismiss("levels:bf4e21932f", "the four synthetic control worlds "
                  "validate the attack machinery before it touches real data; "
                  "they are worlds, not specifications of the real statistic")
    space.dismiss("levels:637110cdbf", "the two band-on control checks "
                  "document the exclusion this space records as a rule")
    space.dismiss("levels:3ab17f36ca", "three output-dict key names used to "
                  "print the winning cell; presentation, not specification")
    space.dismiss("kw:weights", "bincount numerator switch between the HMRC "
                  "and residual indicator columns; both shares are computed in "
                  "every cell, so this is the statistic pair, not a knob")
    space.dismiss("kw:minlength", "bincount padding to the fixed number of "
                  "year (5) and template (9) strata; array plumbing")
    space.dismiss("cmp:est", "dispatch arms over the estimator levels already "
                  "claimed by D_estimator from the loop header; same knob")
    space.dismiss("cmp:unc", "dispatch arms over the treatment levels already "
                  "claimed by D_uncertainty from the loop header; same knob")
    space.dismiss("cmp:mode", "dispatch over the synthetic control worlds "
                  "dismissed above; same construct")
    space.dismiss("name:PETITIONER_RES_V1", "the v1 petitioner regexes are a "
                  "measurement instrument the paper's own Stage-0 gate ruled "
                  "out before any result: v1 fails to parse 14.3 per cent of "
                  "in-window notices, 83.7 per cent of failures Scottish-route "
                  "(HMRC share 45.7 per cent), so it under-covers a tenth of "
                  "the census differentially; B1 retains it as an error probe "
                  "(level gap at most 4.18 pp, no trend gap) under the same "
                  "rule that makes E0-with-backfill and the 2016 anchor "
                  "inadmissible. Recorded in ENVELOPE-CHECK.md as a sensitivity "
                  "note, not an admissible cell")
    space.dismiss("name:PETITIONER_RES_V2", "the v2 petitioner regexes are the "
                  "single mandated extraction instrument (Stage-0 gate); one "
                  "level, so no dimension")
    space.dismiss("name:TYPE_PATTERNS", "the creditor-type classifier is one "
                  "fixed rule set; the HMRC pattern is checked first and RT6 "
                  "audited its routing at a recode sensitivity of exactly "
                  "0.00 pp on the labelled sample; A-5 derived alternative "
                  "lender rules programmatically and its verdict on the lender "
                  "share stands outside this space")
    space.build(strict=True)
    counts = space.counts()
    print(space.summary())

    # ------------------------------------------------- evaluate the statistic
    tab = cell_table(lab, cen)

    def look(cell, key):
        if cell["D_band"]:
            return None
        return tab[(cell["D_estimator"], cell["D_uncertainty"])][key]

    res_lo = space.extremes(lambda c: look(c, "lo95"))
    res_hi = space.extremes(lambda c: look(c, "hi95"))
    # D_uncertainty is live on both interval functionals (it is what selects the
    # interval construction, and the four levels give four distinct lo95 and
    # four distinct hi95 in every estimator: spread up to 0.0121 on E2's lower
    # bound). It cannot move the POINT functional, and not because the point
    # statistic fails to read it: the level is read on every cell as the second
    # half of the cell_table key, and the entry it selects exists. The point
    # inside that entry is invariant because the paper's own
    # a1_dominance.run_attack computes `p1, p2 = pt[est]` at line 141, OUTSIDE
    # and ABOVE the `for unc` loop at line 155, so every uncertainty treatment
    # reads one point per estimator by construction. A point estimator cannot
    # depend on the method used to put an interval around it. This is the
    # degeneracy case, acknowledged per functional and never on lo95 or hi95.
    _pt_inert = {"D_uncertainty":
                 "the point functional only: the interval treatment is read on "
                 "every cell (it moves lo95 and hi95 in all three estimators) "
                 "but a1_dominance computes the point above the `for unc` loop, "
                 "so the point estimate is invariant to the interval "
                 "construction by construction, not by a dead branch"}
    res_pt = space.extremes(lambda c: look(c, "point"), inert_ok=_pt_inert)

    # evidence for that acknowledgement, recomputed rather than asserted
    degeneracy_evidence = {}
    for e in ["pool", "E1_year", "E2_template"]:
        row = [tab[(e, u)] for u in ["normal", "wilson", "jeffreys_mc",
                                     "day_cluster_boot"]]
        degeneracy_evidence[e] = {
            "distinct_points": len({r["point"] for r in row}),
            "distinct_lo95": len({r["lo95"] for r in row}),
            "distinct_hi95": len({r["hi95"] for r in row}),
            "lo95_spread": round(max(r["lo95"] for r in row)
                                 - min(r["lo95"] for r in row), 6),
            "hi95_spread": round(max(r["hi95"] for r in row)
                                 - min(r["hi95"] for r in row), 6)}

    # base-cell tie: the abstract's least favourable interval (E1 year-stratified,
    # normal 95, band off) must reproduce the pipeline's own stored headline
    # object through the pipeline's own estimator, exactly.
    cells_year = [(int((cen.year == y).sum()),
                   int(lab[lab.year == y].hmrc_v2.sum()),
                   int(len(lab[lab.year == y]))) for y in V.YEARS]
    p_pt, _p_se, p_lo, p_hi, _p_unl = L.strat_estimate(cells_year)
    base = tab[("E1_year", "normal")]
    base_tie = {"cell": "D_estimator=E1_year x D_uncertainty=normal x D_band=False",
                "pipeline_11_headline_strat_estimate":
                    [p_pt, p_lo, p_hi],
                "envelope_statistic": [base["point"], base["lo95"], base["hi95"]],
                "max_abs_difference": max(abs(p_pt - base["point"]),
                                          abs(p_lo - base["lo95"]),
                                          abs(p_hi - base["hi95"])),
                "stored_results_headline_json": [0.5025, 0.4461, 0.5590]}
    if base_tie["max_abs_difference"] > 5e-7:
        raise SystemExit(f"base cell does not reproduce the pipeline: {base_tie}")
    print(f"\nBASE-CELL TIE (E1_year x normal x band off) v "
          f"11_headline.strat_estimate: max abs diff "
          f"{base_tie['max_abs_difference']:.1e} (point {p_pt:.10f}, "
          f"lo {p_lo:.10f}, hi {p_hi:.10f})")

    # cross-check against the paper's own A-1 grid, byte-for-byte code path
    a1_real = A.run_attack(lab, cen, "real")
    mism = []
    for g in a1_real["grid"]:
        if g["homogeneity_band"]:
            continue
        mine = tab[(g["estimator"], g["uncertainty"])]
        if abs(round(mine["lo95"], 4) - g["hmrc_lo95"]) > 5e-5:
            mism.append((g["estimator"], g["uncertainty"],
                         round(mine["lo95"], 4), g["hmrc_lo95"]))
        if abs(round(mine["point"], 4) - g["hmrc_point"]) > 5e-5:
            mism.append((g["estimator"], g["uncertainty"], "point",
                         round(mine["point"], 4), g["hmrc_point"]))
    print(f"\nCROSS-CHECK v cell-by-cell against a1_dominance.run_attack grid: "
          f"{'CLEAN' if not mism else mism}")

    # secondary statistic: the dominance ratio R over the same admissible cells
    adm = [g for g in a1_real["grid"] if not g["homogeneity_band"]]
    r_pt_min = min(adm, key=lambda g: g["R_point"])
    r_pt_max = max(adm, key=lambda g: g["R_point"])
    r_lo_min = min(adm, key=lambda g: g["R_lo95"])

    # band-on sensitivity (excluded cells), reported not scored
    bon = [g for g in a1_real["grid"] if g["homogeneity_band"]]
    bon_floor = min(g["hmrc_lo95"] for g in bon)

    # volume-recovery statistic over the paper's own derived base space (A-2)
    a2 = A2.run_attack(cen, lab, "real")
    bases = [b for b in a2["all_bases"] if b["delta_total"] > 0]
    b_min = min(bases, key=lambda b: b["recovery_share"])
    b_max = max(bases, key=lambda b: b["recovery_share"])

    star = res_lo.star_comparison({"D_estimator": "E2_template",
                                   "D_uncertainty": "jeffreys_mc",
                                   "D_band": False})

    out = {
        "paper": "UK-18", "seed": V.SEED,
        "space": space.to_json(),
        "counts": counts,
        "published": {
            "point_preferred_E2": 0.506,
            "abstract_least_favourable_interval": [0.446, 0.559],
            "abstract_interval_source": "E1 year-stratified, normal95, "
                                        "MANUSCRIPT.md Table 1"},
        "base_cell_tie": base_tie,
        "inert_dimension_adjudication": {
            "dimension": "D_uncertainty",
            "verdict": "GENUINE DEGENERACY, point functional only",
            "acknowledged_on": ["point"],
            "live_on": ["lo95", "hi95"],
            "evidence_per_estimator": degeneracy_evidence,
            "source_evidence": "a1_dominance.run_attack line 141 binds "
                               "`p1, p2 = pt[est]` above the `for unc` loop at "
                               "line 155; the level is consumed as the second "
                               "half of the cell key on every cell"},
        "share_point": res_pt.claims(),
        "share_lower_bound": res_lo.claims(),
        "share_upper_bound": res_hi.claims(),
        "cross_check_mismatches": mism,
        "star_comparison_lower_bound": star,
        "dominance_ratio_R": {
            "R_point_min": {k: r_pt_min[k] for k in
                            ("estimator", "uncertainty", "R_point")},
            "R_point_max": {k: r_pt_max[k] for k in
                            ("estimator", "uncertainty", "R_point")},
            "R_lo95_min": {k: r_lo_min[k] for k in
                           ("estimator", "uncertainty", "R_lo95")},
            "survey_only_min_R_lo95": 1.0332,
        },
        "band_on_cells_scored_separately": {
            "n": len(bon), "min_hmrc_lower_bound": round(bon_floor, 4),
            "reason_excluded": "claim-true controls fail; see exclusion rule"},
        "volume_recovery_base_space": {
            "n_bases": len(bases),
            "min": b_min, "max": b_max,
            "n_below_abstract_floor_831": sum(
                1 for b in bases if b["recovery_share"] < 0.831)},
        "grid_band_off": {f"{e}|{u}": {k: round(v, 4) for k, v in
                                       tab[(e, u)].items()}
                          for e in ["pool", "E1_year", "E2_template"]
                          for u in ["normal", "wilson", "jeffreys_mc",
                                    "day_cluster_boot"]},
    }
    (HERE / "_envelope.json").write_text(json.dumps(out, indent=1))

    print("\n================ ENVELOPE, THE ABSTRACT STATISTIC ================")
    print(f"cells: product {counts['n_product']}, admissible {counts['n_admissible']}, "
          f"star reach {counts['n_star_cells']}")
    for name, r in [("point", res_pt), ("lower bound", res_lo),
                    ("upper bound", res_hi)]:
        print(f"  {name:12s} min {r.min_value:.4f} at [{r.min_cell.label()}]")
        print(f"  {name:12s} max {r.max_value:.4f} at [{r.max_cell.label()}]")
    print(f"  published: point 0.506 (E2); least favourable interval 0.446 to 0.559")
    print(f"  band-on floor (excluded, controls fail): {bon_floor:.4f}")
    print(f"  star through (E2, jeffreys_mc): min {star['star_min']:.4f} v true "
          f"{star['true_min']:.4f}; true min outside star: "
          f"{star['true_min_outside_star']}")
    print(f"\n  R point {r_pt_min['R_point']:.4f} ({r_pt_min['estimator']}) to "
          f"{r_pt_max['R_point']:.4f} ({r_pt_max['estimator']}); "
          f"min R 2.5th pct {r_lo_min['R_lo95']:.4f} "
          f"({r_lo_min['estimator']} x {r_lo_min['uncertainty']})")
    print(f"\n  volume recovery over {len(bases)} derived bases: "
          f"min {b_min['recovery_share']:.4f} ({b_min['start']}..{b_min['end']}), "
          f"max {b_max['recovery_share']:.4f} ({b_max['start']}..{b_max['end']})")
    print(f"\nwrote {HERE / '_envelope.json'}")


if __name__ == "__main__":
    main()
