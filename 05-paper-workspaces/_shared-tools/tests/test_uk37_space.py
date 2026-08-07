#!/usr/bin/env python3
"""candidate_space.py against UK-37, whose space is already certified.

UK-37's `code/12_within_perimeter.py` derived its own space with a bespoke
`discover_candidate_space()` and certified 6,720 admissible non-year cells
(13,824 in the naive product, two admissibility rules), recorded in
`results/within_perimeter.json`. This rebuilds that space with the SHARED module
and asserts it reproduces the certified figures dimension by dimension.

Nothing here is hand-listed: every level is read off the pipeline source by an
extractor. The two admissibility rules are re-stated in the shared module's
closed vocabulary of impossibility kinds.

Run:
  _shared-credit-data/.venv/bin/python _shared-tools/tests/test_uk37_space.py
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from candidate_space import (  # noqa: E402
    CandidateSpace, Cell, arg_default, assigned_subscript_keys, dict_items_where,
    dict_keys, dict_values, for_loop_levels, function_level, keyword_literals,
    keyword_names, module_literal, off_level, subscript_assign,
)

UK37 = HERE.parents[1] / "UK37-possession-funnels-intl"
CODE = UK37 / "code"
CERTIFIED = UK37 / "results" / "within_perimeter.json"

CERT_N_ADMISSIBLE = 6720
CERT_N_PRODUCT = 13824


def build():
    space = CandidateSpace(paper="UK-37",
                           claim="compression ratio Q(Y), within-perimeter arm")

    a5 = space.add_source(CODE / "v2" / "a5_ew_perimeter.py", alias="A5")
    pp = space.add_source(CODE / "10_perimeter_panel.py", alias="PP")
    vc = space.add_source(
        CODE / "v2" / "v2common.py", alias="V", audit=False,
        audit_off_reason="data dictionary and MLAR reader; it verifies item "
                         "labels against the published workbook and varies no "
                         "specification. Read here only for the item vocabulary.")
    w12 = space.add_source(
        CODE / "12_within_perimeter.py", alias="W", audit=False,
        audit_off_reason="the reporting script itself, which consumes the space "
                         "rather than defining it. Read here only for the panel "
                         "column keys and the comparison-year axis.")

    # ---- D_sheet: the MLAR instrument -------------------------------------
    # the default instrument of book_panel(), plus the sub-book instruments the
    # securitisation battery loops over
    space.add_dimension(
        "D_sheet",
        arg_default(a5, "book_panel", "sheet"),
        for_loop_levels(
            a5,
            select=lambda v: (v[0] if isinstance(v, tuple) and v
                              and isinstance(v[0], str) and v[0].startswith("1.")
                              else None),
            why="MLAR sheet identifiers in the securitisation loop"),
        sort_key=float)

    # ---- D_perimeter: the regulated / non-regulated contrast ---------------
    # the contrast IS the estimand, so the pair is one specification, not two
    space.add_dimension(
        "D_perimeter",
        dict_values(pp, "EW_PERIM",
                    keys=["regulated", "non_regulated"]).as_single_level())

    # ---- D_schedule: the severity schedules --------------------------------
    space.add_dimension(
        "D_schedule",
        off_level("none", arg_default(a5, "compute_Q", "schedule")),
        function_level("fitted_nnls", a5, "fit_schedule"),
        dict_keys(a5, "FIXED_SCHEDULES"))

    # ---- D_standard: the reference band distributions ----------------------
    std = keyword_names(a5, "standard")
    space.add_dimension("D_standard", std)
    base_standard = std.levels[0]          # derived, not typed: the first arm

    # ---- D_geo: the geographic reallocation fractions ----------------------
    space.add_dimension(
        "D_geo",
        for_loop_levels(a5, select=lambda v: v if isinstance(v, float) else None,
                        why="geographic reallocation fractions"))

    # ---- D_btl: the product-mix multipliers ---------------------------------
    space.add_dimension(
        "D_btl",
        off_level("none", arg_default(a5, "compute_Q", "btl_rate_mult")),
        keyword_literals(a5, "btl_rate_mult").map(lambda v: f"k={v:g}"))

    # ---- D_conv: the denominator convention --------------------------------
    space.add_dimension("D_conv", module_literal(pp, "QUARTER_CONV"))

    # ---- D_num: the possession numerator ------------------------------------
    space.add_dimension(
        "D_num",
        dict_items_where(
            vc, "MLAR_EXPECT",
            lambda k, v: (isinstance(v, str) and "possession" in v
                          and "stock" not in v and isinstance(k, int) and k >= 29),
            why="verified MLAR label names a possession FLOW (item >= 29)"))

    # ---- D_base: the denominator base ---------------------------------------
    # exactly the columns the panel builder constructs as candidate denominators
    space.add_dimension(
        "D_base",
        assigned_subscript_keys(w12, within="sheet_panel", container="d"))

    # ---- D_year: a reporting axis, not a robustness axis ---------------------
    space.add_dimension("D_year", subscript_assign(w12, "dims", "D_year"),
                        role="stratum")

    # ---- admissibility: only the impossible ---------------------------------
    space.exclude_when(
        "product_mix_not_published_for_sub_books",
        lambda c: c["D_btl"] != "none" and c["D_sheet"] != "1.7",
        kind="not_published",
        reason="MLAR table 1.33 publishes the buy-to-let balance split for the "
               "whole book only, which is instrument 1.7. The securitised and "
               "unsecuritised sub-books carry no published purpose split, so a "
               "product-mix multiplier has no value to take on them.")
    space.exclude_when(
        "reference_distribution_inert_without_a_schedule",
        lambda c: c["D_schedule"] == "none" and c["D_standard"] != base_standard,
        kind="undefined",
        reason="the reference band distribution is an argument of the severity "
               "schedule adjustment. With no schedule the adjustment is the "
               "identity and the standard enters no formula, so the two levels "
               "name one and the same specification.")

    # ---- the audit: every other varying construct in the audited sources ------
    # Each of these is a judgement that a construct is NOT a specification
    # dimension of this claim. The reasons are printed in the report so a reader
    # can check them one by one; that is the point of forcing them to be typed.
    A5F, PPF = "a5_ew_perimeter.py", "10_perimeter_panel.py"

    space.dismiss(
        "name:BAND_ITEMS",
        "the five arrears-band item numbers of the MLAR return. The loops walk "
        "all five to read the band distribution; the bands are a fixed property "
        "of the published instrument, not alternatives to choose between.")
    space.dismiss(
        f"{A5F}:34",
        "the two MLAR sub-tables A and B with their book names. This is the "
        "regulated / non-regulated contrast itself, claimed as D_perimeter.")
    space.dismiss(
        f"{A5F}:220",
        "the same two sub-tables paired with their table 1.33 balance item "
        "numbers. The item number follows from the sub-table; no choice is made.")
    space.dismiss_many(
        [f"{A5F}:244", f"{A5F}:255", f"{A5F}:448"],
        "output row keys of the registered specification battery. These are "
        "report labels; the choices behind them are D_schedule, D_standard, "
        "D_btl, D_geo and D_base, all enumerated.")
    space.dismiss_many(
        [f"{A5F}:49", f"{PPF}:181"],
        "the four quarters of a calendar year. The return is quarterly, so the "
        "arithmetic reads all four; WHICH quarters enter the denominator is "
        "D_conv.")
    space.dismiss(
        f"{A5F}:70",
        "every year the MLAR return covers, read to build the panel. The "
        "comparison year is the D_year reporting axis.")
    space.dismiss(
        f"{A5F}:346",
        "the five band positions walked deepest-first inside the geographic "
        "reallocation arithmetic. All five are always traversed; the choice is "
        "the fraction f, claimed as D_geo.")
    space.dismiss(
        "name:out",
        "the results dictionary the script writes to JSON; a container, not a "
        "specification choice.")
    space.dismiss(
        "name:PAIRINGS",
        "the three perimeters, INCLUDING the pooled book. The within-perimeter "
        "estimand is defined as regulated against non-regulated and the pooled "
        "book is their sum, not a third arm of that contrast. Recorded here "
        "because it is the one construct in these sources that carries a level "
        "the space deliberately does not range over.")
    space.dismiss_many(
        ["name:IE_PERIM", "name:MATCHED", "kw:formats", f"{PPF}:113",
         f"{PPF}:128", f"{PPF}:290", f"{PPF}:272"],
        "constructs of the cross-country (Ireland against England and Wales) "
        "arm, which UK-37 withdrew. Nothing in the within-perimeter claim reads "
        "them.")
    space.dismiss_many(
        [f"{PPF}:110", f"{PPF}:190"],
        "the two years the cross-country comparison tables were published for. "
        "The within-perimeter claim runs every year the return covers, and its "
        "year axis is D_year.")
    space.dismiss(
        f"{PPF}:180",
        "the arms of the denominator-convention switch, which implement the "
        "QUARTER_CONV levels already claimed by D_conv.")
    space.dismiss(
        "name:BANDS",
        "the arrears-band boundaries published in the MLAR return (both files "
        "carry them). A fixed property of the instrument, not a choice.")
    space.dismiss(
        "name:COMPARE_YEARS",
        "the registered comparison years. D_year runs every year the return "
        "covers, so this is a strict subset of an axis already enumerated. Note "
        "that a5 REASSIGNS this global to [2014, 2015] for the pre-boundary "
        "basis -- a limitation L6 construct -- and both settings lie inside "
        "D_year.")
    space.dismiss(
        "kw:btl",
        "the table of buy-to-let balance shares passed into the battery, which "
        "is data read from MLAR 1.33. The specification choice is the rate "
        "multiplier applied to it, claimed as D_btl.")
    space.dismiss(
        f"{PPF}:197",
        "the cross-country grid of the withdrawn Ireland arm. Its England-and-"
        "Wales denominator-scope axis is claimed by D_base and its convention "
        "axis by D_conv; its Irish numerator-scope axis belongs to the arm "
        "UK-37 withdrew.")
    return space


def main():
    space = build()
    # first pass: let the audit speak before anything is asserted
    try:
        space.build()
    except Exception as exc:                                    # noqa: BLE001
        print(type(exc).__name__ + ":", exc)
        raise

    print(space.summary())
    counts = space.counts()

    print("\n" + "=" * 78)
    print("CHECK AGAINST THE CERTIFIED UK-37 SPACE")
    print("=" * 78)
    cert = json.load(open(CERTIFIED))["candidate_space"]
    cert_dims = {k: len(v) for k, v in cert["dimensions"].items()}
    ours = {d.name: len(d) for d in space.dimensions}
    ok = True
    for name in cert_dims:
        a, b = cert_dims[name], ours.get(name)
        flag = "ok" if a == b else "MISMATCH"
        ok &= (a == b)
        print(f"  {name:<14} certified {a:>3}   shared module {str(b):>4}   {flag}")
    print(f"  {'product':<14} certified {CERT_N_PRODUCT:>3}   "
          f"shared module {counts['n_product']:>4}   "
          f"{'ok' if counts['n_product'] == CERT_N_PRODUCT else 'MISMATCH'}")
    print(f"  {'ADMISSIBLE':<14} certified {CERT_N_ADMISSIBLE:>3}   "
          f"shared module {counts['n_admissible']:>4}   "
          f"{'ok' if counts['n_admissible'] == CERT_N_ADMISSIBLE else 'MISMATCH'}")
    assert ok, "a dimension's level count differs from the certified space"
    assert counts["n_product"] == CERT_N_PRODUCT
    assert counts["n_admissible"] == CERT_N_ADMISSIBLE
    assert cert["n_non_year_cells"] == CERT_N_ADMISSIBLE
    assert counts["n_strata"] == len(cert["dimensions"]["D_year"])
    assert counts["n_admissible_x_strata"] == cert["n_cells_with_year"]

    # independent arithmetic on the two rules, not a re-run of the same loop
    n_sheet_btl = 1 * 3 + 2 * 1          # 1.7 keeps all btl levels; 1.4/1.6 none
    n_sched_std = 1 * 1 + 3 * 2          # 'none' keeps one standard; others both
    rest = 4 * 6 * 2 * 4 * 1             # geo x conv x num x base x perimeter
    assert n_sheet_btl * n_sched_std * rest == CERT_N_ADMISSIBLE
    print(f"\n  closed-form check {n_sheet_btl} x {n_sched_std} x {rest} = "
          f"{n_sheet_btl * n_sched_std * rest}  ok")

    # ---- exercise the evaluation machinery on a SURROGATE statistic ---------
    # Not UK-37's Q: recomputing Q needs the MLAR workbook and the Poisson
    # bootstrap. This is a deterministic function of the cell, used only to
    # confirm that extremes(), the winning-cell reporting and the star
    # comparison behave over a 6,720-cell space.
    W_SHEET = {"1.4": 0.06, "1.6": -0.05, "1.7": 0.0}
    W_CONV = {"Q1": 0.03, "Q2": 0.01, "Q3": -0.02, "Q4": -0.04,
              "mean4Q": 0.0, "prevQ4": 0.05}
    W_BASE = {"arrears_cases_item5": 0.0, "total_accounts_item35": -0.07,
              "arrears_cases_excl_in_possession": 0.02,
              "deepest_band_only": 0.09}

    def surrogate(cell):
        v = 1.60
        v += W_SHEET[cell["D_sheet"]]
        v += W_CONV[cell["D_conv"]]
        v += W_BASE[cell["D_base"]]
        v -= 1.4 * cell["D_geo"]
        v += 0.04 if cell["D_num"] == 30 else 0.0
        v += {"none": 0.0, "fitted_nnls": -0.03,
              "geometric_1_2_4_8_16": 0.02, "band_midpoint": -0.01}[cell["D_schedule"]]
        v += 0.015 if cell["D_standard"] != "reg09" else 0.0
        v += {"none": 0.0, "k=1": -0.02, "k=3": 0.03}[cell["D_btl"]]
        return v

    res = space.extremes(surrogate)
    base = Cell({"D_sheet": "1.7", "D_perimeter": ("A", "B"),
                 "D_schedule": "none", "D_standard": "reg09", "D_geo": 0.0,
                 "D_btl": "none", "D_conv": "mean4Q", "D_num": 29,
                 "D_base": "arrears_cases_item5"})
    print("\n" + "=" * 78)
    print("EVALUATION MACHINERY, SURROGATE STATISTIC (not UK-37's Q)")
    print("=" * 78)
    print(res.report(title="surrogate statistic over the derived space",
                     direction="min", base_cell=base))
    assert res.n_evaluated == CERT_N_ADMISSIBLE
    sc = res.star_comparison(base)
    # 21 nominal star points (1 + sum over dimensions of |D| - 1); one of them,
    # schedule='none' with standard='non09', is inadmissible, so 20 are evaluated
    assert space.n_star_cells() == 21, space.n_star_cells()
    assert sc["n_star_cells_evaluated"] == 20, sc["n_star_cells_evaluated"]
    assert sc["true_min_outside_star"] and sc["true_max_outside_star"]
    for c in res.claims():
        assert c["winning_cell_label"], "a claim without a winning cell"

    print("\nRESULT: the shared module reproduces UK-37's certified space "
          f"({CERT_N_ADMISSIBLE} admissible cells) from the pipeline source, "
          "with no hand-written list.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
