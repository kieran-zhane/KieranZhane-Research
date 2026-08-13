"""UK-20 envelope check: true extremes of the abstract's statistic over the
full product space derived from the paper's own analysis code.

Run 2026-08-08 by the ANALYST at the measurement stage after the v2
adjudication.  This is not an attack and carries no falsification condition:
it measures where the true extremes of the derived specification space sit,
and compares them with the range the manuscript publishes (0.834 to 0.906
across defensible cuts).

Three spaces, all derived with _shared-tools/candidate_space.py, which refuses
hand-written level lists:

  S1  H over tie-break x weight x coverage x printed-precision x unit currency,
      the dimensions the pipeline itself varies (code/08_ladder.py,
      code/09_ladder_attack.py, code/v2/lib_ladder.py, code/v2/04_a2.py).
  S2  over-delivery percentage, 100 (P - 1) with P = sum(u/m) / sum(u), over
      the same space without the weight dimension, which enters no formula of P.
  S3  the geography-imputed cut (the abstract's 0.906 and 14.2 per cent) over
      the geography constructions the paper's own build admits: NCA membership
      rule x neighbour vertex tolerance x tier imputation statistic
      (code/v2/07_a5.py, code/v2/lib_geo.py), holding the estimator at the
      paper's own defaults.

SEED = 0.  Single process.  Writes code/v2/_envelope.json.

Run from anywhere; every path resolves relative to this file.  The shared
geography build is cached under code/v2/_cache/ by code/v2/geo_cache.py and is
rebuilt from data/raw and data/processed when that cache is absent, so a cold
checkout reproduces the run without any external state.
"""
import json
import sys
import time
from pathlib import Path

import numpy as np

WS = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(WS / "_shared-tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from candidate_space import (CandidateSpace, Cell, SkipCell, module_literal,   # noqa: E402
                             for_loop_levels, comparison_literals, data_derived)
import lib_ladder as L  # noqa: E402
import lib_geo as G  # noqa: E402
import geo_cache as GC  # noqa: E402

SEED = 0
t0 = time.time()
UK20 = WS / "UK20-biodiversity-market"

geo = GC.load_geo()
ALLOCS = geo.allocs.drop_duplicates(["ref", "dev_ref"])
full = L.load_real()

# --------------------------------------------------------------------------- #
# the estimator cache: one run per (tiebreak, precision, currency)
# --------------------------------------------------------------------------- #
lad_nb_base, nca_nb_base = geo.nb(250.0, 500.0)
RT_BASE = G.required_tier_fn(geo.lad_ncas("min1"), lad_nb_base, nca_nb_base)

_EST = {}


def run_est(tb, prec, cur):
    key = (tb, prec, cur)
    if key in _EST:
        return _EST[key]
    A = L.register_tables(full, modules=cur)
    A, S, g_of = L.estimate(A, tiebreak=tb, relprec=prec)
    A2 = A.merge(ALLOCS[["ref", "dev_ref", "orig_lad24cd", "site_lad24cd"]],
                 on=["ref", "dev_ref"], how="left")
    res = A2[A2.m.notna()].copy()
    imp = None
    if len(res):
        rr = res.copy()
        rr["req"] = [RT_BASE(o, d, geo.site_nca.get(r))
                     for o, d, r in zip(rr.orig_lad24cd, rr.site_lad24cd, rr.ref)]
        mm = rr[rr.req.notna()].groupby("req").m.mean().to_dict()
        d = A2[A2.area_units > 0].copy()
        d["req"] = [RT_BASE(o, dd, geo.site_nca.get(r))
                    for o, dd, r in zip(d.orig_lad24cd, d.site_lad24cd, d.ref)]
        d["m"] = np.where(d.m.notna(), d.m, d.req.map(mm))
        imp = d[d.m.notna()][["area_units", "alloc_ha", "m"]].copy()
    keep = ["area_units", "alloc_ha", "m", "informative"]
    _EST[key] = {"res": res[keep].copy(), "imp": imp}
    return _EST[key]


def sample_for(cell_cov, est):
    if cell_cov == "within-parcel identified only":
        d = est["res"][est["res"].informative]
    elif cell_cov == "directly recovered":
        d = est["res"]
    else:
        d = est["imp"]
    if d is None or not len(d):
        raise SkipCell(f"no allocations resolve under this cell ({cell_cov})")
    return d


def weighted_H(d, weight):
    m = d.m.to_numpy(float)
    if weight == "credited units u":
        w = d.area_units.to_numpy(float)
    elif weight == "conveyed value u/m":
        w = d.area_units.to_numpy(float) / m
    elif weight == "conveyed hectares h":
        w = d.alloc_ha.to_numpy(float)
    else:
        w = np.ones(len(d))
    ok = np.isfinite(w) & (w > 0)
    if not ok.any():
        raise SkipCell(f"weight {weight} is zero everywhere in this cell")
    return float(np.sum(w[ok] * m[ok]) / np.sum(w[ok]))


def premium_pct(d):
    u = d.area_units.to_numpy(float)
    m = d.m.to_numpy(float)
    ok = np.isfinite(u) & (u > 0)
    return float(100.0 * (np.sum(u[ok] / m[ok]) / np.sum(u[ok]) - 1.0))


# --------------------------------------------------------------------------- #
# shared dismissals for the S1/S2 sources, each a judgement with its reason
# --------------------------------------------------------------------------- #
def dismiss_s1(sp):
    sp.dismiss("name:CUTS",
               "the three CUTS keys are the coverage dimension, already claimed "
               "by D_coverage from 04_a2.py COVERAGE; the labels differ only in "
               "wording ('geography-imputed, whole register' vs 'geography "
               "imputed')")
    sp.dismiss("name:MODULE_UNIT_FIELD",
               "the module set is the unit-currency dimension, claimed by "
               "D_currency from 04_a2.py CURRENCY; this dict is the per-module "
               "field lookup that implements it")
    sp.dismiss("08_ladder.py:99",
               "rows 4 to 6 of workbook sheet G-3 are where the statute prints "
               "its three spatial rungs; fixed by the workbook layout, not a "
               "specification choice")
    sp.dismiss("levels:c5ca0ea268",
               "bootstrap draw index over NBOOT = 4000 replicates in "
               "08_ladder.py; affects the interval, never the point estimate "
               "the envelope bounds. Keyed on the level set rather than on the "
               "line, because the repair stage edited 08_ladder.py above this "
               "loop and a line-pinned dismissal silently stopped matching")
    sp.dismiss("name:ci",
               "the 2.5th and 97.5th percentile pair of the bootstrap interval; "
               "reporting convention, not a specification of H")
    sp.dismiss("09_ladder_attack.py:124",
               "permutation placebo draw index (NPERM = 200); the placebo "
               "tests reproduction rate and no draw enters H")
    sp.dismiss("09_ladder_attack.py:140",
               "the 1b candidate-ladder lattice for x: refits of the "
               "REPRODUCTION RATE under non-statutory ladders {1,x,y}. A "
               "different ladder names a different estimand, not a cell of H, "
               "whose rungs are read from the statutory workbook; the lattice's "
               "own defect (no point between decision boundaries) is already "
               "adjudicated OVERTURNED under A4")
    sp.dismiss("09_ladder_attack.py:141",
               "the 1b candidate-ladder lattice for y; same judgement as the x "
               "lattice above")
    sp.dismiss("09_ladder_attack.py:176",
               "the 1d rung-necessity ladder family ({1}, {1,0.75}, ...); "
               "reproduction-rate refits under restricted ladders, a different "
               "estimand from H for the same reason as the 1b lattice")
    sp.dismiss("09_ladder_attack.py:168",
               "40 placebo permutation draws inside the rounding subsample "
               "test; no draw enters H")
    sp.dismiss("09_ladder_attack.py:233",
               "the 3x3 stencil of the boundary-vertex hash used to detect "
               "neighbouring polygons; an implementation detail of the "
               "neighbour build, whose real knob (the vertex tolerance) is "
               "swept as D_neigh_tol in the S3 imputed-cut space")
    sp.dismiss("kw:n",
               "pandas .agg output column construction (n=('m','size') etc.); "
               "presentation of tables, not a specification")
    sp.dismiss("kw:labels",
               "pd.cut/qcut label formatting for the distance-band and decile "
               "tables; presentation, not a specification")
    sp.dismiss("kw:axis",
               "numpy axis argument inside the vertex hash; not a level of "
               "anything")
    sp.dismiss("name:verdicts",
               "the printed verdict strings of the v1 attack script; reporting, "
               "not a specification")
    sp.dismiss("name:res",
               "the JSON output container of 04_a2.py; reporting, not a "
               "specification")
    sp.dismiss("kw:covered",
               "an empty-frame fill (covered=False) for the degenerate case of "
               "no Stage A rows; bookkeeping, not a level")
    sp.dismiss("04_a2.py:107",
               "bisection iterations that tune the synthetic control registers "
               "to a target true H; control machinery, no effect on the real "
               "register")
    sp.dismiss("kw:seed",
               "SEED is fixed at 0 by the house rule throughout; the second "
               "distinct token is the same seed passed through a name")


BASE = {"D_tiebreak": "highest", "D_weight": "credited units u",
        "D_coverage": "directly recovered", "D_precision": None,
        "D_currency": ("areas",)}

# --------------------------------------------------------------------------- #
# S1: H over the full derived product
# --------------------------------------------------------------------------- #
print("S1: H over tie-break x weight x coverage x precision x currency")
s1 = CandidateSpace(paper="UK-20",
                    claim="abstract H against the published cut range 0.834 to 0.906")
a8 = s1.add_source(UK20 / "code" / "08_ladder.py", alias="a8")
a9 = s1.add_source(UK20 / "code" / "09_ladder_attack.py", alias="a9")
lib = s1.add_source(UK20 / "code" / "v2" / "lib_ladder.py", alias="lib")
a2 = s1.add_source(UK20 / "code" / "v2" / "04_a2.py", alias="a2")
s1.add_dimension("D_tiebreak", module_literal(a2, "TIEBREAKS"),
                 comparison_literals(lib, "tiebreak"))
s1.add_dimension("D_weight", module_literal(a2, "WEIGHTS"),
                 comparison_literals(a2, "weight"))
s1.add_dimension("D_coverage", module_literal(a2, "COVERAGE"),
                 comparison_literals(a2, "cov"))
s1.add_dimension("D_precision", module_literal(a2, "PRECISION"),
                 for_loop_levels(a9, target="thr"))
s1.add_dimension("D_currency", module_literal(a2, "CURRENCY"))
dismiss_s1(s1)
s1.build()
print(s1.summary())


def stat_H(cell):
    est = run_est(cell["D_tiebreak"], cell["D_precision"], cell["D_currency"])
    return weighted_H(sample_for(cell["D_coverage"], est), cell["D_weight"])


r1 = s1.extremes(stat_H)
base1 = Cell(BASE)
print()
print(r1.report(title="S1  H over the derived product space", direction="min",
                base_cell=base1))

# --------------------------------------------------------------------------- #
# S2: over-delivery percentage over the same space without the weight dim
# --------------------------------------------------------------------------- #
print("\nS2: over-delivery percentage, same space without the weight dimension")
s2 = CandidateSpace(paper="UK-20",
                    claim="over-delivery percentage against the published 14.2 / 19.2 / 28.4")
b8 = s2.add_source(UK20 / "code" / "08_ladder.py", alias="a8")
b9 = s2.add_source(UK20 / "code" / "09_ladder_attack.py", alias="a9")
blib = s2.add_source(UK20 / "code" / "v2" / "lib_ladder.py", alias="lib")
b2 = s2.add_source(UK20 / "code" / "v2" / "04_a2.py", alias="a2")
s2.add_dimension("D_tiebreak", module_literal(b2, "TIEBREAKS"),
                 comparison_literals(blib, "tiebreak"))
s2.add_dimension("D_coverage", module_literal(b2, "COVERAGE"),
                 comparison_literals(b2, "cov"))
s2.add_dimension("D_precision", module_literal(b2, "PRECISION"),
                 for_loop_levels(b9, target="thr"))
s2.add_dimension("D_currency", module_literal(b2, "CURRENCY"))
dismiss_s1(s2)
s2.dismiss("name:WEIGHTS",
           "the premium is credited-unit-weighted by definition, P = sum(u/m) "
           "/ sum(u) (manuscript section 4.3); the weight switch is a "
           "dimension of the H claim, enumerated in the S1 space, and enters "
           "no formula of P")
s2.dismiss("cmp:weight",
           "the weighted_H switch implements the S1 weight dimension; it "
           "enters no formula of the premium, as recorded against "
           "name:WEIGHTS above")
s2.build()


def stat_P(cell):
    est = run_est(cell["D_tiebreak"], cell["D_precision"], cell["D_currency"])
    return premium_pct(sample_for(cell["D_coverage"], est))


r2 = s2.extremes(stat_P)
base2 = Cell({k: v for k, v in BASE.items() if k != "D_weight"})
print()
print(r2.report(title="S2  over-delivery percentage over the derived space",
                direction="min", base_cell=base2))

# --------------------------------------------------------------------------- #
# S3: the geography-imputed cut over the admissible geography constructions
# --------------------------------------------------------------------------- #
print("\nS3: geography-imputed cut over membership x tolerance x imputation stat")
kd = geo.k_percentiles()
cell_counts = [n for v in geo.centroid_counts.values() for n in v.values()]
kc = [max(1, int(round(np.percentile(cell_counts, q)))) for q in (25, 50, 75)]
MINK = [f"mink{k}" for k in sorted(set(kd + kc))]
print(f"  mink levels derived from the geo build: {MINK}")

s3 = CandidateSpace(paper="UK-20",
                    claim="geography-imputed H (the abstract's 0.906 and 14.2 per cent)")
a5 = s3.add_source(UK20 / "code" / "v2" / "07_a5.py", alias="a5")
gsrc = s3.add_source(UK20 / "code" / "v2" / "lib_geo.py", alias="geo")
rule_anchor = comparison_literals(gsrc, "rule")
s3.add_dimension("D_membership", rule_anchor,
                 data_derived(lambda: MINK, rule_anchor,
                              note="mink k thresholds at the 25th, 50th and 75th "
                                   "percentiles of the per-district and per "
                                   "district-NCA LSOA centroid counts, computed "
                                   "from the geo build exactly as 07_a5.py "
                                   "derives them"))
s3.add_dimension("D_neigh_tol", module_literal(a5, "NEIGH"))
s3.add_dimension("D_imp_stat", module_literal(a5, "STATS"),
                 comparison_literals(a5, "how"))
s3.dismiss("07_a5.py:32",
           "the 25/50/75 percentile anchors that generate the mink levels; "
           "part of the D_membership derivation recorded in its data_derived "
           "note")
s3.dismiss("lib_geo.py:172",
           "same percentile anchors inside k_percentiles(); part of the "
           "D_membership derivation")
s3.dismiss("lib_geo.py:61",
           "the 3x3 stencil of the boundary-vertex hash; implementation "
           "detail of the neighbour build whose knob is D_neigh_tol")
s3.dismiss("07_a5.py:129",
           "bisection iterations tuning the synthetic control registers; "
           "control machinery, no effect on the real register")
s3.dismiss("kw:seed",
           "SEED fixed at 0 by the house rule; the second distinct token is "
           "the same seed passed through a name")
s3.dismiss("name:res",
           "the JSON output container of 07_a5.py; reporting, not a "
           "specification")
s3.build()

est_base = run_est("highest", None, ("areas",))
res_base = est_base["res"]
A_base = L.register_tables(full, modules=("areas",))
A_base, _, _ = L.estimate(A_base)
A_base = A_base.merge(ALLOCS[["ref", "dev_ref", "orig_lad24cd", "site_lad24cd"]],
                      on=["ref", "dev_ref"], how="left")

_RULES_CACHE = {}


def rule_sets(rule):
    if rule not in _RULES_CACHE:
        _RULES_CACHE[rule] = geo.lad_ncas(rule)
        if rule == "intersect":
            GC.save_intersect(geo)
    return _RULES_CACHE[rule]


def tier_stat(series, how):
    if how == "mean":
        return float(series.mean())
    if how == "median":
        return float(series.median())
    vc = series.value_counts()
    return float(vc.index[vc.to_numpy().argmax()])


_S3_VALS = {}


def s3_cell(cell):
    key = (cell["D_membership"], cell["D_neigh_tol"], cell["D_imp_stat"])
    if key in _S3_VALS:
        return _S3_VALS[key]
    lt, nt = cell["D_neigh_tol"]
    lad_nb, nca_nb = geo.nb(float(lt), float(nt))
    rt = G.required_tier_fn(rule_sets(cell["D_membership"]), lad_nb, nca_nb)
    d = A_base.copy()
    d["req"] = [rt(o, s, geo.site_nca.get(r))
                for o, s, r in zip(d.orig_lad24cd, d.site_lad24cd, d.ref)]
    rr = d[d.m.notna() & d.req.notna()]
    mmap = {t: tier_stat(sub.m, cell["D_imp_stat"]) for t, sub in rr.groupby("req")}
    p = d[d.area_units > 0].copy()
    p["m_imp"] = np.where(p.m.notna(), p.m, p.req.map(mmap))
    p = p[p.m_imp.notna()]
    H = float(np.sum(p.area_units * p.m_imp) / np.sum(p.area_units))
    P = float(np.sum(p.area_units / p.m_imp) / np.sum(p.area_units))
    _S3_VALS[key] = (H, 100.0 * (P - 1.0), float(p.area_units.sum()))
    return _S3_VALS[key]


def stat_s3_H(cell):
    return s3_cell(cell)[0]


def stat_s3_over(cell):
    return s3_cell(cell)[1]


r3 = s3.extremes(stat_s3_H)
base3 = Cell({"D_membership": "min1", "D_neigh_tol": (250.0, 500.0),
              "D_imp_stat": "mean"})
print()
print(r3.report(title="S3  geography-imputed H over the derived constructions",
                direction="min", base_cell=base3))
r3p = s3.extremes(stat_s3_over)
print()
print(r3p.report(title="S3p  geography-imputed over-delivery percentage",
                 direction="min", base_cell=base3))

# --------------------------------------------------------------------------- #
# reproduction checks and per-dimension sensitivity, for the report
# --------------------------------------------------------------------------- #
checks = {
    "base_H": stat_H(base1),
    "within_parcel_H": stat_H(Cell(dict(BASE, D_coverage="within-parcel identified only"))),
    "imputed_H": stat_H(Cell(dict(BASE, D_coverage="geography imputed"))),
    "base_over": stat_P(base2),
    "imputed_over": stat_P(Cell(dict(base2.as_dict(), D_coverage="geography imputed"))),
    "within_over": stat_P(Cell(dict(base2.as_dict(),
                                    D_coverage="within-parcel identified only"))),
}
print("\nreproduction checks against the paper's own numbers:")
print(f"  H direct {checks['base_H']:.4f} (paper 0.8872), within "
      f"{checks['within_parcel_H']:.4f} (0.8343), imputed {checks['imputed_H']:.4f} (0.9062)")
print(f"  over-delivery direct {checks['base_over']:.2f} (paper 19.18), within "
      f"{checks['within_over']:.2f} (28.41), imputed {checks['imputed_over']:.2f} (14.17)")

sens = {}
for d in s1.dimensions:
    rows = {}
    for lv in d.levels:
        vals = [v for c, v in r1.values.items() if c[d.name] == lv]
        if vals:
            rows[str(lv)] = (min(vals), max(vals))
    sens[d.name] = rows

out = {
    "tool": "candidate_space.py v1.0 via code/v2/11_envelope.py",
    "date": "2026-08-08", "seed": SEED,
    "published_range_H": [0.834, 0.906],
    "published_overdelivery": {"imputed": 14.17, "direct": 19.18, "within": 28.41,
                               "assumption_free_floor": 9.33},
    "reproduction_checks": checks,
    "S1_H": r1.to_json(base_cell=base1),
    "S1_space": s1.to_json(),
    "S2_overdelivery": r2.to_json(base_cell=base2),
    "S3_imputed_H": r3.to_json(base_cell=base3),
    "S3_imputed_overdelivery": r3p.to_json(base_cell=base3),
    "S1_sensitivity_by_dimension": sens,
    "runtime_s": round(time.time() - t0, 1),
}
(UK20 / "code" / "v2" / "_envelope.json").write_text(
    json.dumps(out, indent=1, default=str))
print(f"\nwrote code/v2/_envelope.json  ({out['runtime_s']} s)")
