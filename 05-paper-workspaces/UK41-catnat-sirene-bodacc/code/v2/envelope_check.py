"""UK-41 envelope check: the matched establishment-closure margin over the
product space this pipeline's own code defines.

THE DEFECT. The surviving quantitative claim of this paper (K3 in
attacks/ATTACK-REGISTER-V2.md, adjudicated SURVIVES by A9) is a bounded null on
the administrative-closure margin. A9 evaluates it on a 2 x 3 grid: outcome
{any closure, closure with the parent legal unit ceased} by control set
{primary, 2016-2020 purge, department purge}, six cells. Everything else A9
holds still, and the four things it holds still are things this pipeline
demonstrably varies elsewhere, one dimension at a time and never together: the
cohort (06_g2_attack.py loops over three), the clean-versus-all commune rule
(06_g2_attack.py calls the cohort builder both ways), the join concept
(06_g2_attack.py loops over the establishment and the seat commune) and the
horizon (uk41_lib.WIN defines a one-, two- and three-year post window). Six
cells crossed against nothing is a star, and the arms of a star are not the
corners of the product.

WHAT THIS DOES. It derives the seven dimensions from the pipeline's own source
with _shared-tools/candidate_space.py, forms the product, marks the cells that
cannot exist, and evaluates the matched closure excess over every admissible
cell, printing the winning cell beside each extreme. Levels are read off the
code; the enumerator refuses a hand-written list and it refused four of the
shapes this file was first written in.

BEFORE anything is enumerated the base cell is reproduced through this file's
own statistic and checked against results/v2/a9.json to 6 decimal places. If
that check fails the run aborts rather than publish an envelope around a
statistic it cannot tie to the pipeline.

Deterministic, stdlib plus numpy and pyarrow, no network, no new downloads.
"""
import json
import sys
import time
from pathlib import Path

import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq

HERE = Path(__file__).resolve().parent
WS = HERE.parents[1]
sys.path.insert(0, str(WS.parent / "_shared-tools"))
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(WS / "code"))

from candidate_space import (CandidateSpace, SkipCell, dict_keys,  # noqa: E402
                             for_loop_levels, keyword_literals, module_literal)
from lib_v2 import Panel, cohort_communes, control_communes  # noqa: E402
from uk41_lib import PANEL, PROC, date_i, win_days  # noqa: E402

N_CELL = 352          # 22 NAF sections x 4 age bands x 4 commune-size bands
MIN_CTL = 2000        # a9_closure.py's pre-declared NOT COMPUTABLE escape
BASE_TARGET = -2.454716422322284   # results/v2/a9.json real primary|any


# ---------------------------------------------------------------- the panel
t0 = time.time()
p = Panel()
p.op = None                       # the insolvency arm is retired; not read here
NV = p.NV
print(f"[panel] {len(p.commune):,} rows, vocabulary {NV:,} communes "
      f"({time.time() - t0:.0f}s)")

sir = pq.read_table(PANEL / "universe.parquet", columns=["siren"]) \
    .column("siren").to_numpy().astype(np.int64)
ul = pq.read_table(PROC / "ul_slim.parquet",
                   columns=["siren", "etatAdministratifUniteLegale"])
ul_s = ul.column("siren").to_numpy().astype(np.int64)
ul_st = np.asarray(ul.column("etatAdministratifUniteLegale").to_pylist())
del ul
cs_ = np.sort(ul_s[ul_st == "C"])
pos = np.clip(np.searchsorted(cs_, sir), 0, len(cs_) - 1)
CEASED = cs_[pos] == sir
del ul_s, ul_st, cs_, pos, sir
print(f"[ceased] {int(CEASED.sum()):,} universe rows with a ceased parent")


def _dept_of_commune():
    tab = pq.read_table(PANEL / "universe.parquet", columns=["commune", "dept"])
    cc, dd = tab.column("commune"), tab.column("dept")
    if isinstance(cc, pa.ChunkedArray):
        cc = cc.unify_dictionaries().combine_chunks()
        dd = dd.unify_dictionaries().combine_chunks()
    ccat, dcat = cc.dictionary.to_pylist(), dd.dictionary.to_pylist()
    ci = np.asarray(cc.indices.to_numpy(zero_copy_only=False))
    di = np.asarray(dd.indices.to_numpy(zero_copy_only=False))
    pair = np.unique(ci.astype(np.int64) * 1000 + di.astype(np.int64))
    return {ccat[v // 1000]: dcat[v % 1000] for v in pair.tolist()}


DEPT = _dept_of_commune()

_acts = pq.read_table(PANEL / "catnat_acts.parquet", columns=["commune", "deb_days"])
_ac = np.asarray(_acts.column("commune").to_pylist())
_ad = _acts.column("deb_days").to_numpy()
HIT_1620 = set(_ac[(_ad >= date_i("2016-01-01")) & (_ad <= date_i("2020-12-31"))].tolist())
del _acts, _ac, _ad

CTL_PRIMARY = sorted(control_communes())


def idx_of(communes):
    """Commune codes -> the vocabulary indices this panel carries for them."""
    out = [p.vidx[c] for c in communes if c in p.vidx]
    return np.array(sorted(set(out)), dtype=np.int64)


EXPOSED = {}      # (cohort, clean) -> vocabulary indices
for _coh in ("flood2023", "flood2022", "drought2022"):
    for _cl in (True, False):
        EXPOSED[(_coh, _cl)] = idx_of(cohort_communes(_coh, clean_only=_cl))

CONTROL = {}      # (cohort, ctlset) -> vocabulary indices
CTL_N = {}        # (cohort, ctlset) -> number of control communes
for _coh in ("flood2023", "flood2022", "drought2022"):
    _cert = cohort_communes(_coh, clean_only=False)
    _dep_hit = {DEPT.get(c) for c in _cert}
    sets = {"primary": CTL_PRIMARY,
            "purge1620": sorted(set(CTL_PRIMARY) - HIT_1620),
            "purgedept": sorted(c for c in CTL_PRIMARY if DEPT.get(c) not in _dep_hit)}
    for _k, _v in sets.items():
        CONTROL[(_coh, _k)] = idx_of(_v)
        CTL_N[(_coh, _k)] = len(_v)
print("[control sets]", json.dumps({f"{a}|{b}": n for (a, b), n in CTL_N.items()}))
print("[exposed sets]", json.dumps({f"{a}|{b}": int(len(v))
                                    for (a, b), v in EXPOSED.items()}))


# --------------------------------------------------- per (window, join) grids
_c = np.arange(N_CELL, dtype=np.int64)
RUNG_MAP = {"S0_raw": np.zeros(N_CELL, dtype=np.int64),
            "S1_size": _c % 4,
            "S2_sector_size": (_c // 16) * 4 + (_c % 4),
            "S3_full": _c}
RUNG_N = {"S0_raw": 1, "S1_size": 4, "S2_sector_size": 88, "S3_full": N_CELL}

_CACHE = {}


def grids(window, join):
    """(N, E_any, E_restr) as (NV+1, 352) count matrices for one window and join."""
    key = (window, join)
    if key in _CACHE:
        return _CACHE[key]
    _CACHE.clear()
    start, end = win_days(window)
    expo = p.commune if join == "commune" else p.siege
    alive = (p.creation <= start) & (p.closure > start)
    age = p.age(start)
    size = p.size_lut[expo]
    cell = ((p.section.astype(np.int64) * 4 + age.astype(np.int64)) * 4
            + size.astype(np.int64))
    k = expo.astype(np.int64) * N_CELL + cell
    y_any = (p.closure >= start) & (p.closure <= end)
    ka = k[alive]
    nb = (NV + 1) * N_CELL
    N = np.bincount(ka, minlength=nb).reshape(NV + 1, N_CELL)
    ya = y_any[alive]
    E1 = np.bincount(ka[ya], minlength=nb).reshape(NV + 1, N_CELL)
    E2 = np.bincount(ka[ya & CEASED[alive]], minlength=nb).reshape(NV + 1, N_CELL)
    del k, ka, ya, cell, size, age, alive, y_any
    _CACHE[key] = (N, E1, E2)
    return _CACHE[key]


def excess_per_1000(n1, e1, n0, e0):
    """uk41_lib.point_estimate's excess, on collapsed cell vectors."""
    cov = (n1 > 0) & (n0 > 0)
    if not cov.any():
        raise SkipCell("no matching cell is populated in both arms")
    N1 = n1[cov].sum()
    if N1 <= 0:
        raise SkipCell("the exposed arm is empty on covered cells")
    p1 = e1[cov].sum() / N1
    p0 = float(np.sum((n1[cov] / N1) * (e0[cov] / n0[cov])))
    return float((p1 - p0) * 1000.0)


def evaluate(window, join, cohort, clean, ctlset, outcome, rung):
    N, E1, E2 = grids(window, join)
    E = E1 if outcome == "any" else E2
    ei = EXPOSED[(cohort, clean)]
    ci = CONTROL[(cohort, ctlset)]
    if ei.size == 0 or ci.size == 0:
        raise SkipCell("one arm has no commune in the panel vocabulary")
    m, nc = RUNG_MAP[rung], RUNG_N[rung]
    n1 = np.bincount(m, weights=N[ei].sum(0).astype(np.float64), minlength=nc)
    e1 = np.bincount(m, weights=E[ei].sum(0).astype(np.float64), minlength=nc)
    n0 = np.bincount(m, weights=N[ci].sum(0).astype(np.float64), minlength=nc)
    e0 = np.bincount(m, weights=E[ci].sum(0).astype(np.float64), minlength=nc)
    return excess_per_1000(n1, e1, n0, e0)


# ---------------------------------------------- base-cell reproduction, first
BASE = {"D_window": "post", "D_join": "commune", "D_cohort": "flood2023",
        "D_clean": True, "D_control": "primary", "D_outcome": "any",
        "D_rung": "S3_full"}
base_val = evaluate("post", "commune", "flood2023", True, "primary", "any", "S3_full")
print(f"[base cell] {base_val!r} against a9.json {BASE_TARGET!r}")
if abs(base_val - BASE_TARGET) > 5e-7:
    raise SystemExit(
        f"BASE CELL NOT REPRODUCED: {base_val} vs {BASE_TARGET} "
        f"(difference {base_val - BASE_TARGET:.3e}). The statistic in this file "
        f"is not the pipeline's; refusing to publish an envelope around it.")
print(f"[base cell] reproduced to {abs(base_val - BASE_TARGET):.3e}")


# ------------------------------------------------------------------ the space
space = CandidateSpace(
    paper="UK-41",
    claim="matched establishment-closure excess per 1,000 after certified CatNat events")
lib = space.add_source(WS / "code" / "uk41_lib.py", alias="uk41_lib")
atk = space.add_source(WS / "code" / "06_g2_attack.py", alias="a06")
a9 = space.add_source(HERE / "a9_closure.py", alias="a9")
lv2 = space.add_source(HERE / "lib_v2.py", alias="lib_v2")

# Declared window-first and join-first so the product iterates with the two
# expensive dimensions slowest-varying and the one-entry grid cache holds.
space.add_dimension("D_window", dict_keys(lib, "WIN"))
space.add_dimension("D_join", for_loop_levels(atk, target="exposure_col"))
space.add_dimension("D_cohort", for_loop_levels(atk, target="coh_name"))
space.add_dimension("D_clean", keyword_literals(atk, "clean_only"))
space.add_dimension("D_control", module_literal(a9, "CTLSETS"))
space.add_dimension("D_outcome", module_literal(a9, "OUTCOMES"))
space.add_dimension("D_rung", for_loop_levels(atk, target="name"))

space.exclude_when(
    "pre_period_window",
    lambda c: c["D_window"] in ("pre", "pre_1yr"),
    kind="out_of_universe",
    reason="K3 is a statement about the window after the certification year. "
           "uk41_lib.WIN's 'pre' and 'pre_1yr' entries are the pre-period "
           "placebo windows, which end before the post window opens, so a cell "
           "on them measures the placebo and not the post-window closure "
           "margin the claim is about.",
)
space.exclude_when(
    "department_purge_below_the_declared_floor",
    lambda c: (c["D_control"] == "purgedept"
               and CTL_N[(c["D_cohort"], "purgedept")] < MIN_CTL),
    kind="degenerate",
    reason="a9_closure.py declares a NOT COMPUTABLE escape below 2,000 control "
           "communes. For this cohort the department purge leaves fewer than "
           "that, so the matched control arm has no defensible denominator and "
           "the cell is not computable.",
)

for key, why in [
    ("name:DAY", "a numpy dtype alias for the day-count columns"),
    ("name:NA_I32", "the integer sentinel for a missing date, a storage "
                    "convention rather than a specification choice"),
    ("name:FAR_FUTURE", "the integer sentinel for an open-ended closure date, "
                        "the same storage convention"),
    ("name:NAF2_SECTIONS", "the official INSEE division-to-section structure; "
                           "it is the nomenclature, not a free choice, and the "
                           "sector axis it feeds is inside D_rung"),
    ("name:SECTION_ORDER", "the fixed ordering of the same nomenclature, used "
                           "to code sections as integers"),
    ("name:SECTION_CODE", "the inverse map of that same fixed ordering"),
    ("name:AGE_EDGES", "the age-band edges of the matching cell; the decision "
                       "the pipeline varies is whether age enters the match at "
                       "all, and that is D_rung"),
    ("name:SIZE_EDGES", "the commune-size band edges of the matching cell, on "
                        "the same footing as the age edges"),
    ("name:OP_COLS", "the four attached BODACC opening-judgment columns. The "
                     "insolvency arm is retired under Part 3R of the register "
                     "and no cell of this space reads them."),
    ("name:DIM_N", "the cardinality of each matching axis, a property of the "
                   "nomenclature rather than a choice"),
    ("name:DIM_ALL", "the ordered list of matching axes; which subset of them "
                     "enters the cell is D_rung"),
    ("name:WS", "the workspace root directory path"),
    ("name:RAW", "an input directory path"),
    ("name:PROC", "an input directory path"),
    ("name:PANEL", "an input directory path"),
    ("name:RES", "an output directory path"),
    ("name:UA", "the polite identifying user-agent string for downloads"),
    ("name:RETRIEVAL_DATE", "the retrieval date recorded in the manifest; the "
                            "vintage is fixed by the data on disk and cannot be "
                            "varied without a new download"),
    ("name:SEED", "the random seed, fixed at 0 by programme rule; resampling is "
                  "not specification"),
    ("name:REPS", "the number of bootstrap draws; resampling is not "
                  "specification and no cell of this space resamples"),
    ("name:LAD_FULL", "the full matching rung, which is one level of D_rung"),
    ("name:N_SECTION", "the count of NAF sections, a property of the nomenclature"),
    ("name:N_SIZE", "the count of commune-size bands, a property of the "
                    "band edges already dismissed above"),
    ("name:N_AGE", "the count of age bands, on the same footing"),
    ("name:V2OUT", "an output directory path"),
    ("name:CODE", "a source directory path"),
    ("name:REF", "A9's registered +7.35 per 1,000 reference threshold; a "
                 "verdict boundary, not a specification of the statistic"),
    ("name:MIN_CTL", "A9's declared 2,000-control floor; it is the "
                     "admissibility rule this space applies, not a dimension"),
    ("name:OUTCOMES", "claimed by D_outcome"),
    ("name:CTLSETS", "claimed by D_control"),
    ("kw:columns", "the parquet reader's column projection, which selects what "
                   "is loaded and not how anything is estimated"),
    ("kw:minlength", "a numpy bincount length argument fixed by the cell "
                     "vocabulary"),
    ("kw:dtype", "numpy storage dtypes"),
    ("kw:side", "a searchsorted tie rule fixed by the band definition"),
    ("kw:reps", "the number of bootstrap draws, resampling not specification"),
    ("kw:seed", "the fixed random seed"),
    ("kw:clean_only", "claimed by D_clean"),
    ("kw:z", "the 1.96 normal quantile of the Wilson interval, an inference "
             "constant rather than a specification of the point estimate"),
    ("kw:alpha", "the 0.05 test size of the retired MDE calculation"),
    ("kw:power", "the 0.80 power of the retired MDE calculation"),
    ("kw:errors", "a pandas date-parsing error policy"),
    ("kw:kind", "a numpy sort stability flag"),
    ("kw:replace", "a numpy choice sampling flag inside a positive control"),
    ("kw:size", "a numpy draw size inside a positive control"),
    ("kw:timeout", "an HTTP timeout for downloads"),
    ("kw:indent", "a JSON pretty-printing width"),
    ("kw:ensure_ascii", "a JSON encoder flag for non-ASCII output"),
    ("kw:default", "the JSON encoder fallback serialiser"),
    ("kw:headers", "the polite identifying HTTP headers"),
    ("kw:stat", "the callable a bootstrap reduces its draws with; it selects "
                "which already-specified quantity is resampled"),
    ("kw:n_age", "the number of age bands, passed through from the dismissed "
                 "N_AGE constant"),
    ("kw:n_cells", "the cell count passed through from the nomenclature"),
    ("kw:extra_rows", "the reinstated-row argument of A1's permissive universe; "
                      "A1 is deleted from the register and C1 is dropped, so it "
                      "is not a live specification"),
    ("kw:zero_copy_only", "a pyarrow conversion flag"),
    ("kw:ordered", "a pyarrow dictionary-encoding flag"),
    ("kw:axis", "a numpy array concatenation axis"),
    ("kw:ddof", "the divisor of the bootstrap standard deviation, an inference "
                "detail of a resampling step no cell of this space performs"),
    ("kw:parents", "a directory-creation flag"),
    ("kw:exist_ok", "a directory-creation flag"),
    ("kw:audit", "an argument of this enumerator itself"),
    ("kw:name", "a column or field name argument"),
    ("levels:b303937c96", "the loop that expands the official INSEE "
                          "division-to-section table into NAF2_SECTIONS; it "
                          "builds the nomenclature, and whether the sector axis "
                          "enters the matching cell is D_rung"),
    ("levels:3068caa6c2", "the pre-and-post pair the difference-in-differences "
                          "of the retired insolvency arm iterates over; the "
                          "window itself is D_window and no cell of this space "
                          "differences two windows"),
    ("levels:02b6deebe1", "the four attached BODACC opening-judgment columns "
                          "y_open scans; the insolvency arm is retired under "
                          "Part 3R and the closure outcome does not read them"),
    ("levels:d1be96124d", "the same four opening-judgment columns at their "
                          "load site in the panel loader, on the same footing"),
]:
    space.dismiss(key, why)

space.build()
print(space.summary())


def statistic(cell):
    return evaluate(cell["D_window"], cell["D_join"], cell["D_cohort"],
                    cell["D_clean"], cell["D_control"], cell["D_outcome"],
                    cell["D_rung"])


res = space.extremes(statistic)
print()
print(res.report(title="UK-41 matched closure excess per 1,000", direction="min",
                 base_cell=BASE))
print()
print(space.limitations())

# --------------------------------------------- the star, measured not asserted
vals = res.values
star_cells = [c for c in vals
              if sum(1 for k in BASE if c[k] != BASE[k]) <= 1]
star_vals = [vals[c] for c in star_cells]
a9_cells = [c for c in vals
            if all(c[k] == BASE[k] for k in ("D_window", "D_join", "D_cohort",
                                             "D_clean", "D_rung"))]
a9_vals = [vals[c] for c in a9_cells]
print(f"\nstar through the base cell: {len(star_cells)} of {len(vals)} cells, "
      f"span {min(star_vals):+.4f} to {max(star_vals):+.4f}")
print(f"A9's own 2 x 3 grid: {len(a9_cells)} cells, span "
      f"{min(a9_vals):+.4f} to {max(a9_vals):+.4f}")
print(f"true space: {min(vals.values()):+.4f} to {max(vals.values()):+.4f}")

# ------------------------------- commune-cluster intervals at the named cells
# lib_v2.boot's scheme, reproduced here so an extreme can be quoted with an
# interval rather than as a bare point. SEED=0, 400 draws, weights drawn in the
# same order bootstrap_stats draws them, which is why the base cell reproduces
# a9.json's interval endpoint for endpoint as well as its point estimate.
REPS = 400


def interval(cell, reps=REPS, seed=0):
    N, E1, E2 = grids(cell["D_window"], cell["D_join"])
    E = E1 if cell["D_outcome"] == "any" else E2
    ei = EXPOSED[(cell["D_cohort"], cell["D_clean"])]
    ci = CONTROL[(cell["D_cohort"], cell["D_control"])]
    ne, nc = len(ei), CTL_N[(cell["D_cohort"], cell["D_control"])]
    m, ncl = RUNG_MAP[cell["D_rung"]], RUNG_N[cell["D_rung"]]
    rng = np.random.default_rng(seed)
    W1 = np.empty((reps, ne), dtype=np.float64)
    W0 = np.empty((reps, nc), dtype=np.float64)
    for b in range(reps):
        W1[b] = rng.multinomial(ne, np.full(ne, 1 / ne))
        W0[b] = rng.multinomial(nc, np.full(nc, 1 / nc))
    n1 = W1 @ N[ei].astype(np.float64)
    e1 = W1 @ E[ei].astype(np.float64)
    n0 = W0 @ N[ci].astype(np.float64)
    e0 = W0 @ E[ci].astype(np.float64)
    draws = np.empty(reps)
    for b in range(reps):
        a = np.bincount(m, weights=n1[b], minlength=ncl)
        bq = np.bincount(m, weights=e1[b], minlength=ncl)
        c0 = np.bincount(m, weights=n0[b], minlength=ncl)
        d0 = np.bincount(m, weights=e0[b], minlength=ncl)
        cov = (a > 0) & (c0 > 0)
        N1 = a[cov].sum()
        draws[b] = (bq[cov].sum() / N1
                    - float(np.sum((a[cov] / N1) * (d0[cov] / c0[cov])))) * 1000 \
            if N1 > 0 else np.nan
    return [float(np.nanpercentile(draws, 2.5)),
            float(np.nanpercentile(draws, 97.5))]


def _named(c):
    return {k: c[k] for k in BASE}


NAMED = {"base_cell": BASE,
         "space_minimum": _named(res.min_cell.as_dict()),
         "space_maximum": _named(res.max_cell.as_dict())}
_s3 = sorted(((c.as_dict(), v) for c, v in vals.items()
              if c["D_rung"] == "S3_full"),
             key=lambda kv: kv[1])
NAMED["matched_S3_minimum"] = _named(_s3[0][0])
NAMED["matched_S3_maximum"] = _named(_s3[-1][0])
INTERVALS = {}
for nm, c in NAMED.items():
    INTERVALS[nm] = {"cell": c, "point": (base_val if nm == "base_cell"
                                          else statistic(c)),
                     "ci95_commune_cluster": interval(c)}
    print(f"[interval] {nm:22s} {INTERVALS[nm]['point']:+9.4f}  "
          f"[{INTERVALS[nm]['ci95_commune_cluster'][0]:+.4f}, "
          f"{INTERVALS[nm]['ci95_commune_cluster'][1]:+.4f}]")
A9_BASE_CI = [-7.172030426825327, 1.8723024307615839]
_d = max(abs(a - b) for a, b in zip(INTERVALS["base_cell"]["ci95_commune_cluster"],
                                    A9_BASE_CI))
print(f"[interval] base-cell interval against a9.json: max endpoint "
      f"difference {_d:.3e}")
if _d > 5e-7:
    raise SystemExit("BASE-CELL INTERVAL NOT REPRODUCED; refusing to publish it.")

n_over = sum(1 for v in vals.values() if v > 7.35)
n_under = sum(1 for v in vals.values() if v < -7.35)
print(f"[reference] {n_over} of {len(vals)} cells exceed A9's +7.35 reference; "
      f"{n_under} fall below -7.35")

out = {
    "paper": "UK-41",
    "claim": space.claim,
    "base_cell": BASE,
    "base_cell_value": base_val,
    "base_cell_target_a9json": BASE_TARGET,
    "base_cell_abs_difference": abs(base_val - BASE_TARGET),
    "space": space.to_json(),
    "closure_excess": res.to_json(base_cell=BASE),
    "star": {"n_cells": len(star_cells), "min": min(star_vals), "max": max(star_vals)},
    "a9_grid": {"n_cells": len(a9_cells), "min": min(a9_vals), "max": max(a9_vals)},
    "intervals_at_named_cells": INTERVALS,
    "a9_base_ci_target": A9_BASE_CI,
    "base_ci_max_endpoint_difference": _d,
    "cells_over_reference_7_35": n_over,
    "cells_under_minus_reference_7_35": n_under,
    "matched_S3_range": [_s3[0][1], _s3[-1][1]],
    "control_set_sizes": {f"{a}|{b}": n for (a, b), n in CTL_N.items()},
    "exposed_commune_counts": {f"{a}|{b}": int(len(v)) for (a, b), v in EXPOSED.items()},
    "all_cells": [{"cell": dict(c.items()) if hasattr(c, "items") else str(c),
                   "value": v} for c, v in vals.items()],
}
(HERE / "_envelope.json").write_text(json.dumps(out, indent=1, default=str))
print("\nwrote code/v2/_envelope.json")
