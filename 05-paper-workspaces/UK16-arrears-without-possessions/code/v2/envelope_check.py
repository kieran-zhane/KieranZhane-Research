"""UK16 envelope check: derive the candidate space from the paper's own code
with the shared, validated candidate_space.py tool, evaluate the statistics the
abstract carries over every admissible cell, and compare the true extremes
against the published bounds.

Spaces built (one per abstract-carried quantity):

  E1   headline compression factor C(Y), convention grid
       dims: possession source x stock-denominator convention (x year stratum)
       published: 2025 range 2.484-2.652, floor the abstract carries 2.48
  E1b  severity-denominator family (Finding 3, attack C)
       dims: severity cut (x year stratum), MLAR numerator as coded
  E2   flow-matched aggregate factor (attack A), the quantity that SURVIVES the
       reframe as the attacked figure
       dims: possession source x window length x lag (x year stratum)
       published 2025 family: 1.547 to 1.812
  E2d  the same statistic on the DATA-DERIVED window grid (V2-A2's enumeration
       principle: every (w, l) the MLAR span admits, power floors from UK-37's
       certified restriction ladder), because the reframed abstract will carry
       E2's floor and that floor has never been enveloped beyond the code's
       own five cells
  E3   fully attacked aggregate (flow-matched + inflow-mix standardised)
       dims: source x window x lag x mix base (x year stratum)
       RETIRED BY THE REFRAME (the mix standardisation straddles the 2016Q1
       perimeter move); enveloped here for the record because the abstract
       currently carries 1.40 / 1.22 from it

Everything deterministic; no RNG used. Shared venv python. The estimators are
validated cell-by-cell against the paper's own published JSON before any
extreme is trusted: E1 all 30 grid cells, E1b all 18, E2 all 15 published
family cells, E3 all 24 published cells, tolerance 0.0015 on 3-dp rounding.

Levels are never typed: they are read off the pipeline sources by
candidate_space extractors, or computed by data_derived callables from the
pipeline's own call-site text (lag set, mix-base set) and from the data span
(E2d window grid), each flagged runtime-derived (L3) in the report.
"""

import json
import math
import re
import sys
from pathlib import Path

WS = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
          "Summer 2026 Research/05-paper-workspaces/UK16-arrears-without-possessions")
TOOLS = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
             "Summer 2026 Research/05-paper-workspaces/_shared-tools")
CODE = WS / "code"
sys.path.insert(0, str(TOOLS))
sys.path.insert(0, str(CODE))

from candidate_space import (                                     # noqa: E402
    CandidateSpace, SkipCell, UnderEnumerationError,
    module_literal, dict_keys, for_loop_levels, assigned_subscript_keys,
    function_level, data_derived)
import mlar                                                       # noqa: E402
from odsread import moj_table1                                    # noqa: E402

A3 = CODE / "03_headline.py"
A4 = CODE / "04_attack.py"
R9 = CODE / "9x_redteam_fixes.py"
RESULTS = WS / "results"
OUT_JSON = CODE / "v2" / "_envelope.json"


def p(s=""):
    print(s, flush=True)


p("=" * 78)
p("UK16 ENVELOPE CHECK  --  candidate_space.py over the paper's own pipeline")
p("=" * 78)

# ---------------------------------------------------------------- data layer
m = mlar.load()
qidx = {q: i for i, q in enumerate(m.q)}
possC = m.item("C", 29)
stockC = m.item("C", 5)
inflow = {s: m.item(s, 1) for s in ("A", "B", "C")}
poss_seg = {s: m.item(s, 29) for s in ("A", "B")}
n35C = m.item("C", 35)
item = {i: m.item("C", i) for i in (22, 23, 24, 25, 28, 31)}
ann_ods, _ = moj_table1(mlar.RAW / "moj_possession_tables_2026q1.ods")
uk_lender = ann_ods["possessions_uk_lenders"]

head = json.load(open(RESULTS / "headline.json"))
atk = json.load(open(RESULTS / "attack.json"))
red = json.load(open(RESULTS / "redteam_fixes.json"))

REF = 2009        # validated against module_literal(A3, "REF_YEAR") below
p(f"\nMLAR table 1.7: {len(m.q)} quarters {m.q[0]}..{m.q[-1]}; "
  f"UK Finance annual series loaded")


def num_value(label, y):
    if label.startswith("MLAR"):
        v = m.year_sum(possC, y)
    else:
        v = float(uk_lender[y])
    if not math.isfinite(v):
        raise SkipCell(f"numerator {label} not available for {y}")
    return v


def stock_value(label, y):
    if label == "mean_4Q_stock":
        return m.year_mean(stockC, y)
    n = int(label[1])
    return float(stockC[f"{y}Q{n}"])


def window_inflow(sec, year, w, lag):
    """Annualised inflow over w quarters ending lag quarters before yearQ4.
    Reproduces window_inflow()/trailing_inflow() in the paper's code exactly."""
    end = qidx[f"{year}Q4"] - lag
    start = end - w + 1
    if start < 0:
        raise SkipCell(f"window w={w} lag={lag} for {year} needs quarters "
                       f"before {m.q[0]}")
    v = inflow[sec].iloc[start:end + 1]
    return float(v.sum()) * 4.0 / w


SEV_DEN = {
    "all arrears cases": lambda y: float(stockC[f"{y}Q2"]),
    "excluding the 1.5-2.5 band":
        lambda y: float((item[28] / 100 * n35C)[f"{y}Q2"]),
    "2.5 per cent or more":
        lambda y: float((sum(item[i] for i in (22, 23, 24, 25))
                         / 100 * n35C)[f"{y}Q2"]),
    "5 per cent or more":
        lambda y: float((sum(item[i] for i in (23, 24, 25))
                         / 100 * n35C)[f"{y}Q2"]),
    "10 per cent or more":
        lambda y: float((item[25] / 100 * n35C)[f"{y}Q2"]),
    "excluding cases already in possession":
        lambda y: float(stockC[f"{y}Q2"]) - float(item[31][f"{y}Q2"]),
}

# ------------------------------------------------- audit dismissal machinery
# Every dismissal below is a judgement with a recorded reason. The matcher
# raises on any construct it has no rule for, so nothing is waved through.
KEY_REASONS = {
    "name:SEC": "sections A, B and C are the estimand's own components (the "
                "aggregate statistic is section C; the A/B pair is the retired "
                "segment contrast), not a specification knob",
    "name:DEN_SEV": "severity denominators cut the arrears stock and are the "
                    "dimension of the separate severity space E1b; the "
                    "flow-matched statistic has no stock denominator to cut",
    "name:CUTS": "the paper's own six-cut naming of its window family; the "
                 "derived product D_window_q x D_lag_q covers all six and the "
                 "(12,4) combination the tuple omits, which is exactly the "
                 "truncation this envelope measures",
    "name:FULL_YEARS": "the 2007-2025 index for the R(Y) display series and "
                       "the R2 baseline framing; the reference year is "
                       "definitional to C(Y) = R(2009)/R(Y) and alternative "
                       "baselines are published as framing sensitivity "
                       "(0.87 to 2.86), not cells of the convention space",
    "name:norm_years": "the 2015-19 norm baseline of the R2 framing "
                       "sensitivity; baseline choice is definitional to the "
                       "named statistic, see the FULL_YEARS dismissal",
    "name:COVID": "the five COVID quarters excluded from the Finding-5 ITS "
                  "pre-window; the ITS is a different statistic with its own "
                  "design, outside this envelope",
    "name:pool_years": "alias of YEARS used for the pooled 2023-25 segment "
                       "factors, quantities of the retired segment claim, not "
                       "cells of the per-year aggregate statistic",
    "name:out": "the script's results-dictionary skeleton (metadata keys "
                "script/seed/reference_year), bookkeeping and not a "
                "specification choice",
}
SNIPPET_RULES = [
    (r"\(REF(_YEAR)?,\)\s*\+\s*(COMPARE_)?YEARS",
     "iteration over the reference year plus the comparison years to compute "
     "and print rates; the reference year is D_ref_year (definitional) and "
     "the comparison years are the D_year stratum"),
    (r"for yy in \(REF, y\)",
     "indexing over the reference year and the current comparison year inside "
     "the estimator; not a specification choice"),
    (r"for base in \(2008, 2010, 2019\)",
     "alternative baselines of the R2 framing sensitivity; baseline choice is "
     "definitional to the named statistic, see the FULL_YEARS dismissal"),
    (r"\(2008, 2009, 2010\)",
     "the pooled 2008-10 episode baseline of the retired pooled segment "
     "comparison; baseline choice is definitional, see FULL_YEARS"),
    (r'"A", "regulated"|"regulated", "non_regulated"',
     "segment labels of the retired segment contrast used for display and "
     "grouping; the segments are estimand components, not knobs"),
    (r"\['A', 'B'\]",
     "the two segments enter the estimator jointly (shares and rates summed "
     "over both); the pair is the estimand of the retired contrast, not a "
     "knob"),
    (r"\[2009, 2023, 2024, 2025\]",
     "iteration over the reference year plus the comparison years to compute "
     "and print rates; the reference year is D_ref_year (definitional) and "
     "the comparison years are the D_year stratum"),
    (r"1, 5, 29, 30, 31, 35",
     "workbook section-arithmetic verification items (A+B=C), a data check "
     "and not a specification choice"),
    (r"22, 23, 24, 25|23, 24, 25|range\(21, 27\)",
     "MLAR band item numbers composing a single severity denominator or the "
     "severity-mix display; the severity dimension is the DEN_SEV key set "
     "claimed in space E1b"),
    (r"\"4q\", \"8q\", \"12q\"",
     "string keys reading already-computed trailing results into the "
     "published family summary; the windows themselves are D_window_q"),
    (r"base_2009_as_implemented",
     "Kitagawa mix-share convention labels; the mix share is published as "
     "unidentified across conventions with no point value, so there is no "
     "bound to envelope on it"),
    (r"for s in \(\"A\", \"B\"\)",
     "the two segments enter the estimator jointly (shares and rates summed "
     "over both); the pair is the estimand of the retired contrast, not a "
     "knob"),
]


def build_with_dismissals(space):
    """build(strict=True), dismissing audited constructs only via the reason
    table above; anything unmatched raises loudly."""
    for attempt in range(6):
        try:
            space.build()
            return space
        except UnderEnumerationError:
            fresh = 0
            for c in list(space._unclaimed):
                reason = KEY_REASONS.get(c.key)
                if reason is None:
                    for pat, r_ in SNIPPET_RULES:
                        if re.search(pat, c.snippet) or (
                                c.levels is not None
                                and re.search(pat, str(c.levels))):
                            reason = r_
                            break
                if reason is None:
                    raise RuntimeError(
                        f"no dismissal rule for construct {c.key} at "
                        f"{Path(c.file).name}:{c.lineno}: {c.snippet!r} "
                        f"levels={c.levels}. Write a reasoned rule; nothing "
                        f"is waved through.")
                space.dismiss(c.key, reason)
                fresh += 1
            if fresh == 0:
                raise
    raise RuntimeError("dismissal loop did not converge")


def check(name, mine, published, tol=1.5e-3):
    d = abs(mine - published)
    if d > tol:
        raise AssertionError(f"validation FAILED {name}: mine {mine:.4f} vs "
                             f"published {published:.4f}")
    return d


def compact(cell, drop=("D_ref_year",)):
    bits = []
    for k, v in cell.items():
        if k in drop:
            continue
        v = str(v)
        v = (v.replace("MLAR_new_possessions_UK", "MLAR")
             .replace("UKFinance_lender_possessions_UK", "UKF")
             .replace("_stock", ""))
        k = (k.replace("D_num_source", "src").replace("D_denominator", "den")
             .replace("D_window_q", "w").replace("D_lag_q", "l")
             .replace("D_mix_base", "mix").replace("D_severity_cut", "sev"))
        bits.append(f"{k}={v}")
    return "|".join(bits)


results = {"tool": "candidate_space.py + envelope_check.py",
           "date": "2026-08-07", "spaces": {}}
YEARS = ("2023", "2024", "2025")


def run_space(tag, space, stat, published_by_year, validate_cells,
              direction="min"):
    """Evaluate per year stratum, validate against published cells, report."""
    p("\n" + "=" * 78)
    p(f"SPACE {tag}")
    p("=" * 78)
    p(space.summary())
    nchk = 0
    for cell_dict, year, pub in validate_cells:
        probe = dict(cell_dict)
        probe["D_year"] = int(year)
        v = stat_probe(stat, space, probe)
        check(f"{tag} {compact(cell_dict)} {year}", v, pub)
        nchk += 1
    p(f"\nVALIDATION: {nchk} published cells reproduced to 0.0015")
    by = space.extremes_by_stratum(stat)
    rows = []
    for scell, res in sorted(by.items(), key=lambda kv: str(kv[0].as_dict())):
        year = str(scell["D_year"])
        pub = published_by_year.get(year, (None, None))
        row = {
            "year": year,
            "true_min": round(res.min_value, 3),
            "min_cell": compact(res.min_cell),
            "true_max": round(res.max_value, 3),
            "max_cell": compact(res.max_cell),
            "n_evaluated": res.n_evaluated,
            "n_admissible": res.n_admissible,
            "n_product": res.n_product,
            "n_skipped": res.n_skipped,
            "published_min": pub[0], "published_max": pub[1],
        }
        if pub[0] is not None:
            row["floor_matches_published"] = bool(
                abs(res.min_value - pub[0]) <= 5e-3)
            row["true_min_below_published_floor"] = bool(
                res.min_value < pub[0] - 5e-3)
            row["true_max_above_published_max"] = bool(
                res.max_value > pub[1] + 5e-3)
        rows.append(row)
        p(f"\n{tag} {year}: true [{res.min_value:.3f}, {res.max_value:.3f}] "
          f"over {res.n_evaluated}/{res.n_admissible} cells "
          f"(product {res.n_product}, skipped {res.n_skipped}); "
          f"published [{pub[0]}, {pub[1]}]")
        p(f"    min at {compact(res.min_cell)}")
        p(f"    max at {compact(res.max_cell)}")
    allmin = min(r["true_min"] for r in rows)
    allmax = max(r["true_max"] for r in rows)
    results["spaces"][tag] = {
        "claim": space.claim, "counts": space.counts(),
        "n_star_cells": space.n_star_cells(),
        "by_year": rows, "all_years_min": allmin, "all_years_max": allmax,
        "validated_cells": nchk,
        "space_json": space.to_json()}
    p(f"\n{tag} ALL YEARS: [{allmin:.3f}, {allmax:.3f}]")
    return rows


def stat_probe(stat, space, probe_dict):
    from candidate_space import Cell
    return stat(Cell(probe_dict))


# ===========================================================================
# E1  headline convention grid
# ===========================================================================
sp1 = CandidateSpace(paper="UK-16", claim="E1 headline compression factor "
                     "C(Y): possession source x stock convention")
a3 = sp1.add_source(A3, alias="a3")
sp1.add_dimension("D_ref_year", module_literal(a3, "REF_YEAR"))
sp1.add_dimension("D_num_source", dict_keys(a3, "NUMERATORS"))
sp1.add_dimension(
    "D_denominator",
    for_loop_levels(a3, target="n", why="stock quarter in the DENOMS "
                    "comprehension").map(lambda n: f"Q{n}_stock")
    + assigned_subscript_keys(a3, container="DENOMS"))
sp1.add_dimension("D_year", module_literal(a3, "COMPARE_YEARS"),
                  role="stratum")
build_with_dismissals(sp1)


def e1_stat(cell):
    y, ref = cell["D_year"], cell["D_ref_year"]
    num, den = cell["D_num_source"], cell["D_denominator"]
    r0 = num_value(num, ref) / stock_value(den, ref)
    rY = num_value(num, y) / stock_value(den, y)
    return r0 / rY


e1_validate = [({"D_ref_year": 2009, "D_num_source": nk.split("|")[0],
                 "D_denominator": nk.split("|")[1]}, nk.split("|")[2], v)
               for nk, v in head["convention_grid"].items()]
e1_pub = {y: tuple(head["convention_range_by_year"][y]) for y in YEARS}
run_space("E1", sp1, e1_stat, e1_pub, e1_validate)

# ===========================================================================
# E1b severity family (Finding 3)
# ===========================================================================
sp1b = CandidateSpace(paper="UK-16", claim="E1b severity-denominator family "
                      "(attack C)")
a3b = sp1b.add_source(A3, alias="a3", audit=False, audit_off_reason=
                      "audited in full in space E1 of this same run; added "
                      "here only for the NUMERATORS source levels")
a4b = sp1b.add_source(A4, alias="a4", audit=False, audit_off_reason=
                      "audited in full in spaces E2 and E3 of this same run; "
                      "added here only for the DEN_SEV severity keys")
sp1b.add_dimension("D_ref_year", module_literal(a4b, "REF"))
sp1b.add_dimension(
    "D_num_source",
    dict_keys(a3b, "NUMERATORS").select(
        lambda v: v.startswith("MLAR"),
        why="04_attack.py computes the severity grid on MLAR possessions "
            "only (P['C'])"))
sp1b.add_dimension("D_severity_cut", dict_keys(a4b, "DEN_SEV"))
sp1b.add_dimension("D_year", module_literal(a4b, "YEARS"), role="stratum")
build_with_dismissals(sp1b)


def e1b_stat(cell):
    y, ref = cell["D_year"], cell["D_ref_year"]
    fn = SEV_DEN[cell["D_severity_cut"]]
    num = cell["D_num_source"]
    return (num_value(num, ref) / fn(ref)) / (num_value(num, y) / fn(y))


sev_pub = atk["attack_C_severity_composition"]["denominator_grid"]
e1b_validate = [({"D_ref_year": 2009,
                  "D_num_source": "MLAR_new_possessions_UK",
                  "D_severity_cut": k}, y, sev_pub[k]["compression"][y])
                for k in sev_pub for y in YEARS]
e1b_pub = {y: (min(sev_pub[k]["compression"][y] for k in sev_pub),
               max(sev_pub[k]["compression"][y] for k in sev_pub))
           for y in YEARS}
rows1b = run_space("E1b", sp1b, e1b_stat, e1b_pub, e1b_validate)
# direction claim of Finding 3: every non-headline severity cell >= headline
dir_ok = all(
    e1b_stat_v >= sev_pub["all arrears cases"]["compression"][y] - 5e-3
    for y in YEARS
    for k in sev_pub
    for e1b_stat_v in [sev_pub[k]["compression"][y]])
results["spaces"]["E1b"]["direction_claim_conditioning_raises_factor"] = dir_ok

# ===========================================================================
# E2  flow-matched aggregate (attack A) -- the surviving attacked figure
# ===========================================================================
sp2 = CandidateSpace(paper="UK-16", claim="E2 flow-matched aggregate factor "
                     "(attack A): source x window x lag")
a3c = sp2.add_source(A3, alias="a3", audit=False, audit_off_reason=
                     "audited in full in space E1 of this same run; added "
                     "here only for the NUMERATORS source levels")
a4c = sp2.add_source(A4, alias="a4")
r9c = sp2.add_source(R9, alias="r9")
sp2.add_dimension("D_ref_year", module_literal(a4c, "REF"))
sp2.add_dimension("D_num_source", dict_keys(a3c, "NUMERATORS"))
sp2.add_dimension(
    "D_window_q",
    for_loop_levels(a4c, target="nq", why="trailing windows in 04_attack.py")
    + for_loop_levels(r9c, target="nq", why="trailing and lagged windows in "
                      "9x_redteam_fixes.py"),
    sort_key=int)


def _derive_lags():
    lags = set()
    text = R9.read_text() + A4.read_text()
    for mt in re.finditer(
            r'(?:window_inflow|trailing_inflow)\(\s*[^,]+,\s*'
            r'f"\{(?:REF|y|yy)(?:\s*-\s*(\d+))?\}Q4"', text):
        off = mt.group(1)
        lags.add(0 if off is None else 4 * int(off))
    if not lags:
        raise RuntimeError("lag scan matched nothing")
    return sorted(lags)


LAG_LS = data_derived(
    _derive_lags, function_level("window_inflow", r9c, "window_inflow"),
    note="lag levels read from the pipeline's own window end-quarter "
         "expressions: trailing windows end at YQ4 (lag 0) and the R3 lagged "
         "windows end at (Y-1)Q4 (lag 4 quarters); scanned from "
         "window_inflow call sites in 9x_redteam_fixes.py")
sp2.add_dimension("D_lag_q", LAG_LS)
sp2.add_dimension("D_year", module_literal(a4c, "YEARS")
                  + module_literal(r9c, "YEARS"), role="stratum")
build_with_dismissals(sp2)


def e2_stat(cell):
    y, ref = cell["D_year"], cell["D_ref_year"]
    num, w, lag = cell["D_num_source"], cell["D_window_q"], cell["D_lag_q"]
    r0 = num_value(num, ref) / window_inflow("C", ref, w, lag)
    rY = num_value(num, y) / window_inflow("C", y, w, lag)
    return r0 / rY


trail = atk["attack_A_stock_vs_flow"]["trailing_window_sensitivity"]
lagg = red["R3_lagged_windows"]["aggregate_flow_matched_lagged"]
e2_pubcells = {}
for y in YEARS:
    e2_pubcells[y] = {
        (4, 0): trail["4q"][y], (8, 0): trail["8q"][y],
        (12, 0): trail["12q"][y],
        (4, 4): lagg["4q_ending_4q_earlier"][y],
        (8, 4): lagg["8q_ending_4q_earlier"][y]}
e2_validate = [({"D_ref_year": 2009,
                 "D_num_source": "MLAR_new_possessions_UK",
                 "D_window_q": w, "D_lag_q": l}, y, v)
               for y in YEARS for (w, l), v in e2_pubcells[y].items()]
e2_pub = {y: (min(e2_pubcells[y].values()), max(e2_pubcells[y].values()))
          for y in YEARS}
run_space("E2", sp2, e2_stat, e2_pub, e2_validate)

# duration share of the log compression over the same space (abstract: 36-53%)
p("\nE2 derived quantity: duration share of the log compression, "
  "1 - ln(C_flow)/ln(C_stock), same source")


def e2_share(cell):
    y, ref = cell["D_year"], cell["D_ref_year"]
    num = cell["D_num_source"]
    c_flow = e2_stat(cell)
    c_stock = ((num_value(num, ref) / stock_value("Q2_stock", ref))
               / (num_value(num, y) / stock_value("Q2_stock", y)))
    return 1.0 - math.log(c_flow) / math.log(c_stock)


share_rows = []
by = sp2.extremes_by_stratum(e2_share)
for scell, res in sorted(by.items(), key=lambda kv: str(kv[0].as_dict())):
    share_rows.append({
        "year": str(scell["D_year"]),
        "true_min_pct": round(100 * res.min_value, 1),
        "min_cell": compact(res.min_cell),
        "true_max_pct": round(100 * res.max_value, 1),
        "max_cell": compact(res.max_cell),
        "n_evaluated": res.n_evaluated})
    p(f"    {scell['D_year']}: share [{100 * res.min_value:.1f}%, "
      f"{100 * res.max_value:.1f}%]  min {compact(res.min_cell)}  "
      f"max {compact(res.max_cell)}")
results["spaces"]["E2_duration_share"] = {
    "published_2025_pct": red["R3_lagged_windows"]
    ["duration_share_2025_range_pct"],
    "by_year": share_rows}

# ===========================================================================
# E2d  the same statistic on the data-derived (w, l) grid (V2-A2 principle)
# ===========================================================================
sp2d = CandidateSpace(paper="UK-16", claim="E2d flow-matched aggregate on the "
                      "data-derived window grid, power floors from UK-37")
a3d = sp2d.add_source(A3, alias="a3", audit=False, audit_off_reason=
                      "audited in full in space E1 of this same run; added "
                      "here only for the NUMERATORS source levels")
a4d = sp2d.add_source(A4, alias="a4", audit=False, audit_off_reason=
                      "audited in full in space E2 of this same run; added "
                      "here for REF, YEARS and the estimator anchor")
r9d = sp2d.add_source(R9, alias="r9", audit=False, audit_off_reason=
                      "audited in full in space E2 of this same run; added "
                      "here for the window_inflow anchor")
sp2d.add_dimension("D_ref_year", module_literal(a4d, "REF"))
sp2d.add_dimension("D_num_source", dict_keys(a3d, "NUMERATORS"))
_max_w = qidx["2009Q4"] + 1


def _derive_ws():
    return list(range(1, _max_w + 1))


def _derive_ls():
    return list(range(0, _max_w))


sp2d.add_dimension("D_window_q", data_derived(
    _derive_ws, function_level("window_inflow", r9d, "window_inflow"),
    note="every window length w for which a window of w quarters ending at "
         "2009Q4 lies inside the MLAR span 2007Q1-2026Q1 (w <= 12); "
         "enumerated from the workbook's own quarter index"))
sp2d.add_dimension("D_lag_q", data_derived(
    _derive_ls, function_level("window_inflow", r9d, "window_inflow"),
    note="every lag l for which some window ending l quarters before 2009Q4 "
         "lies inside the MLAR span (l <= 11); enumerated from the "
         "workbook's own quarter index"))
sp2d.add_dimension("D_year", module_literal(a4d, "YEARS"), role="stratum")
build_with_dismissals(sp2d)

EVENT_FLOOR, DENOM_FLOOR = 25, 500     # UK-37 certified restriction ladder


def e2d_stat(cell):
    y, ref = cell["D_year"], cell["D_ref_year"]
    num, w, lag = cell["D_num_source"], cell["D_window_q"], cell["D_lag_q"]
    f0 = window_inflow("C", ref, w, lag) * w / 4.0   # un-annualised count
    fY = window_inflow("C", y, w, lag) * w / 4.0
    if f0 < DENOM_FLOOR or fY < DENOM_FLOOR:
        raise SkipCell("derived denominator floor (500) from UK-37's ladder")
    if num_value(num, ref) < EVENT_FLOOR or num_value(num, y) < EVENT_FLOOR:
        raise SkipCell("derived event floor (25) from UK-37's ladder")
    return e2_stat(cell)


run_space("E2d", sp2d, e2d_stat, e2_pub, e2_validate)
# how many cells sit at or below parity, per year
parity = {}
for scell, res in sp2d.extremes_by_stratum(e2d_stat).items():
    vals = res.values
    parity[str(scell["D_year"])] = {
        "n_cells": len(vals),
        "n_at_or_below_1": sum(1 for v in vals.values() if v <= 1.0),
        "n_below_published_floor": sum(
            1 for v in vals.values()
            if v < e2_pub[str(scell["D_year"])][0] - 5e-3)}
results["spaces"]["E2d"]["parity_census"] = parity
p(f"\nE2d parity census: {parity}")

# ===========================================================================
# E3  fully attacked aggregate -- RETIRED BY REFRAME, enveloped for the record
# ===========================================================================
sp3 = CandidateSpace(paper="UK-16", claim="E3 fully attacked aggregate "
                     "(flow-matched, inflow-mix standardised) -- retired by "
                     "the reframe; envelope for the record")
a3e = sp3.add_source(A3, alias="a3", audit=False, audit_off_reason=
                     "audited in full in space E1 of this same run; added "
                     "here only for the NUMERATORS source levels")
a4e = sp3.add_source(A4, alias="a4")
r9e = sp3.add_source(R9, alias="r9")
sp3.add_dimension("D_ref_year", module_literal(a4e, "REF"))
sp3.add_dimension("D_num_source", dict_keys(a3e, "NUMERATORS"))
sp3.add_dimension(
    "D_window_q",
    for_loop_levels(a4e, target="nq", why="trailing windows in 04_attack.py")
    + for_loop_levels(r9e, target="nq", why="trailing and lagged windows in "
                      "9x_redteam_fixes.py"),
    sort_key=int)
sp3.add_dimension("D_lag_q", data_derived(
    _derive_lags, function_level("window_inflow", r9e, "window_inflow"),
    note="lag levels read from the pipeline's own window end-quarter "
         "expressions, as in space E2"))


def _derive_bases():
    bases = set()
    for mt in re.finditer(r'"mix_at_(2009|year)"', R9.read_text()):
        bases.add(mt.group(1))
    if len(bases) < 2:
        raise RuntimeError("mix-base scan matched fewer than two bases")
    return sorted(bases)


sp3.add_dimension("D_mix_base", data_derived(
    _derive_bases, function_level("kitagawa", a4e, "kitagawa"),
    note="mix-standardisation bases read from the pipeline's own result keys "
         "mix_at_2009 / mix_at_year in 9x_redteam_fixes.py (matching at09 / "
         "atY in 04_attack.py): inflow shares held at the reference year or "
         "at the comparison year"))
sp3.add_dimension("D_year", module_literal(a4e, "YEARS")
                  + module_literal(r9e, "YEARS"), role="stratum")
sp3.exclude_when(
    "ukf_has_no_segment_split",
    lambda c: c["D_num_source"].startswith("UKFinance"),
    kind="not_published",
    reason="UK Finance publishes lender possessions for the whole market "
           "only; no split by MLAR regulatory section A or B exists in any "
           "public table, so segment rates cannot be formed from this "
           "numerator at all")
build_with_dismissals(sp3)


def e3_stat(cell):
    y, ref = cell["D_year"], cell["D_ref_year"]
    w, lag = cell["D_window_q"], cell["D_lag_q"]
    base_year = ref if cell["D_mix_base"] == "2009" else y
    f0 = {s: window_inflow(s, ref, w, lag) for s in ("A", "B")}
    fY = {s: window_inflow(s, y, w, lag) for s in ("A", "B")}
    fb = {s: window_inflow(s, base_year, w, lag) for s in ("A", "B")}
    sh = {s: fb[s] / (fb["A"] + fb["B"]) for s in ("A", "B")}
    r0 = {s: m.year_sum(poss_seg[s], ref) / f0[s] for s in ("A", "B")}
    rY = {s: m.year_sum(poss_seg[s], y) / fY[s] for s in ("A", "B")}
    return (sum(sh[s] * r0[s] for s in sh)
            / sum(sh[s] * rY[s] for s in sh))


both = atk["both_attacks"]
btrail = atk["both_attacks_trailing_window"]
flagged = red["R3_lagged_windows"]["fully_attacked_lagged"]
e3_pubcells = {}
for y in YEARS:
    e3_pubcells[y] = {
        (4, 0, "2009"): both[y]["compression_flow_matched_mix_at_2009"],
        (4, 0, "year"): both[y]["compression_flow_matched_mix_at_year"],
        (8, 0, "2009"): btrail["8q"][y],
        (12, 0, "2009"): btrail["12q"][y],
        (4, 4, "2009"): flagged["lag4q"][y]["mix_at_2009"],
        (4, 4, "year"): flagged["lag4q"][y]["mix_at_year"],
        (8, 4, "2009"): flagged["lag8q"][y]["mix_at_2009"],
        (8, 4, "year"): flagged["lag8q"][y]["mix_at_year"]}
e3_validate = [({"D_ref_year": 2009,
                 "D_num_source": "MLAR_new_possessions_UK",
                 "D_window_q": w, "D_lag_q": l, "D_mix_base": b}, y, v)
               for y in YEARS for (w, l, b), v in e3_pubcells[y].items()]
# the family range as the paper reports it (at09 trailing + lagged least)
e3_family = {y: [both[y]["compression_flow_matched_mix_at_2009"],
                 btrail["8q"][y], btrail["12q"][y],
                 flagged["lag4q"][y]["least"], flagged["lag8q"][y]["least"]]
             for y in YEARS}
e3_pub = {y: (min(e3_family[y]), max(e3_family[y])) for y in YEARS}
run_space("E3", sp3, e3_stat, e3_pub, e3_validate)
results["spaces"]["E3"]["note"] = (
    "RETIRED BY REFRAME: the mix standardisation uses section A/B inflow "
    "shares and rates that straddle the documented 2016Q1 perimeter move "
    "(UK-37 certified; V2-A1). The envelope is recorded because the abstract "
    "currently carries 1.40/1.22 from this quantity.")
results["spaces"]["E3"]["published_cells_outside_quoted_family"] = {
    y: [f"({w},{l},{b})={v}" for (w, l, b), v in e3_pubcells[y].items()
        if v > e3_pub[y][1] + 5e-3 or v < e3_pub[y][0] - 5e-3]
    for y in YEARS}

# ---------------------------------------------------------------- write out
with open(OUT_JSON, "w") as fh:
    json.dump(results, fh, indent=2, default=str)
p(f"\nwritten: {OUT_JSON}")
p("=" * 78)
p("ENVELOPE CHECK COMPLETE")
