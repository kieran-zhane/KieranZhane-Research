#!/usr/bin/env python3
"""12_envelope.py -- UK-36: the true envelope of the label-credit gradient over
the derived product space of specifications.

The defect being repaired: robustness was explored one dimension at a time from
a base cell, one hand-chosen "least favourable cut" per jurisdiction (a device now
WITHDRAWN), and those
four cells were published as if they bounded the space.  They do not.  In a
multi-jurisdiction design the per-jurisdiction conventions (which deprivation
index, whether the nation indicator sits in the model, which outcome window the
national publisher supports, whether a certificate-level gas stratum exists)
were never crossed with the estimator choices (which rung of the confound
ladder, which exposure).

Every level below is read off the pipeline's OWN source by an extractor from
_shared-tools/candidate_space.py, or computed from the pipeline's own estimation
samples by data_derived().  No level is typed by hand.

SEED = 0, single process, no network.  Writes code/v2/_envelope.json and prints
its log to stdout.  Nothing in results/ is touched.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent.parent
PROC = PAPER / "data" / "processed"
CODE = PAPER / "code"
SHARED = PAPER.parent / "_shared-tools"

sys.path.insert(0, str(SHARED))
sys.path.insert(0, str(CODE))

from candidate_space import (                                    # noqa: E402
    CandidateSpace, Cell, SkipCell, assigned_subscript_keys, data_derived,
    dict_keys,
)
from g2_common import poisson_gradient                           # noqa: E402

SEED = 0
np.random.seed(SEED)

# --------------------------------------------------------------- the samples
SAMPLES = {}
for _p in sorted(PROC.glob("sample_*.csv")):
    SAMPLES[_p.name[len("sample_"):-len(".csv")]] = pd.read_csv(
        _p, dtype={"dep_code": str, "la_code": str, "gemeente_code": str})

# outcome, offset and cluster, transcribed from the SPECS dict of
# 07_g2_attack.py and the module constants of 11_nl_g2_leg.py.  These are the
# country's identity, not a specification choice: each column exists in one
# sample only, so no crossing is possible and none is claimed.
FRAME = {
    "ew": ("mortgage_claims", "households", "la_code"),
    "scotland": ("insolvencies", "adult_pop", "la_name"),
    "france": ("dossiers_implied", "pop21", "dep_code"),
    "netherlands": ("wsnp_entries", "households", "gemeente_code"),
}

# Columns that are the design rather than a conditioner: the outcome, the
# offset, the exposure in both forms, the fuel control, the certificate counts,
# the cluster key, the time index, the published rate (outcome over offset, so
# circular as a control) and the two subsetting flags the cut dimension uses.
STRUCTURAL_COLS = {
    "year", "fy", "key", "share_efg", "share_efg_gas", "offgas_share",
    "n_certs", "n_certs_gas", "certificates_woning", "households", "adult_pop",
    "pop21", "rate_per_10k_adults", "is_live_2026",
    "mortgage_claims", "insolvencies", "dossiers_implied", "wsnp_entries",
    "la_code", "la_name", "dep_code", "gemeente_code",
}
DEPRIV_VOCAB = ("depriv", "deprivation", "income", "poverty", "woz", "simd",
                "imd", "rank", "quintile", "living")


def _numeric_conditioners(name: str) -> list:
    df = SAMPLES[name]
    return [c for c in df.columns
            if c not in STRUCTURAL_COLS
            and pd.api.types.is_numeric_dtype(df[c])]


def _drop_affine_duplicates(name: str, cols: list) -> list:
    """Two columns that are affine transforms of one another name one knob.
    The standardised form the pipeline itself declares is the one retained."""
    df, drop = SAMPLES[name], set()
    for i, a in enumerate(cols):
        for b in cols[i + 1:]:
            s = df[[a, b]].dropna()
            if len(s) < 5 or s[a].std() == 0 or s[b].std() == 0:
                continue
            if abs(float(np.corrcoef(s[a], s[b])[0, 1])) > 0.9999:
                if a.endswith("_z") and not b.endswith("_z"):
                    drop.add(b)
                elif b.endswith("_z") and not a.endswith("_z"):
                    drop.add(a)
                else:
                    drop.add(max(a, b))
    return [c for c in cols if c not in drop]


def conditioner_sets():
    """Deprivation and income conditioner sets the pipeline's own estimation
    samples carry: each such column entered singly, and the sample's full set."""
    out = set()
    for name in SAMPLES:
        cols = _drop_affine_duplicates(
            name, [c for c in _numeric_conditioners(name)
                   if any(v in c.lower() for v in DEPRIV_VOCAB)])
        if not cols:
            continue
        out.add(tuple(sorted(cols)))
        for c in cols:
            out.add((c,))
    return sorted(out)


def base_control_sets():
    """The area-constant binary indicator a sample carries as a base control,
    and the empty set carried by the samples that have none."""
    out = set()
    for name, df in SAMPLES.items():
        cols = []
        for c in _numeric_conditioners(name):
            vals = set(pd.unique(df[c].dropna()))
            if vals and vals <= {0, 1, 0.0, 1.0}:
                cols.append(c)
        out.add(tuple(sorted(cols)))
    return sorted(out)


def sample_names():
    return sorted(SAMPLES)


# ------------------------------------------------------------- derive levels
space = CandidateSpace(
    paper="UK-36",
    claim="area-level severe-distress rate ratio per +10pp of E-or-worse "
          "certificate share",
    max_exclusion_share=0.96)

a7 = space.add_source(CODE / "07_g2_attack.py", alias="a7")
nl = space.add_source(CODE / "11_nl_g2_leg.py", alias="nl")
space.add_source(
    CODE / "g2_common.py", alias="g2_common", audit=False,
    audit_off_reason="the shared estimator module defines one estimator and one "
                     "meta-analysis helper and varies nothing; it is added so "
                     "that names resolve across the two analysis scripts, and "
                     "no level is read from it")

countries = data_derived(
    sample_names,
    anchor=dict_keys(a7, "SPECS"),
    note="the estimation samples the pipeline writes to data/processed. The "
         "SPECS dict of 07_g2_attack.py names three of the four legs; the "
         "fourth is added by 11_nl_g2_leg.py, which writes its sample without "
         "binding a module-level country name anywhere an extractor can reach, "
         "so the level set is read off the files the pipeline produced")

rungs = assigned_subscript_keys(a7, container="rungs")

cuts = (assigned_subscript_keys(a7, container="cuts")
        + assigned_subscript_keys(nl, within="main", container="cuts")
        + assigned_subscript_keys(nl, within="main", container="cand"))
cuts = cuts.select(
    lambda k: not k.startswith(("sc_", "nl_2022plus", "nl_pre2022")),
    why="the Scottish and Dutch window keys name the same two windows as the "
        "English pair, so keeping all three prefixes would place three "
        "identical restrictions in the product as if they were three "
        "specifications")

conditioners = data_derived(
    conditioner_sets,
    anchor=assigned_subscript_keys(nl, within="main", container="df"),
    note="the deprivation and income conditioners the four estimation samples "
         "carry. The pipeline declares them as list literals "
         "(SPECS[...]['depriv'] and the DEP binding inside "
         "11_nl_g2_leg.main()), which are unhashable and which no extractor "
         "turns into levels, so the sets are recovered from the samples "
         "themselves: every such column singly, plus each sample's full set, "
         "with affine duplicates of a standardised column collapsed onto it")

base = data_derived(
    base_control_sets,
    anchor=dict_keys(a7, "SPECS"),
    note="SPECS declares base_controls=['nation'] for England and Wales and "
         "base_controls=[] for the other legs; those two list literals are "
         "unhashable and no extractor resolves them, so the two levels are "
         "recovered from the samples as the area-constant binary indicator the "
         "England and Wales sample carries and the empty set the other three do")

space.add_dimension("D_country", countries)
space.add_dimension("D_rung", rungs)
space.add_dimension("D_cut", cuts)
space.add_dimension("D_conditioner", conditioners)
space.add_dimension("D_base", base)

# ------------------------------------------------------- the rung vocabulary
# (exposure, extra controls, restrict to the gas stratum, takes a conditioner
# set), transcribed from the seven rungs 07_g2_attack.py assigns.
RUNG_SPEC = {
    "S0_year_fe_only":                ("share_efg", [], False, False),
    "A1_fuel_control":                ("share_efg", ["offgas_share"], False, False),
    "A2_deprivation":                 ("share_efg", [], False, True),
    "S3_both_confounds":              ("share_efg", ["offgas_share"], False, True),
    "gas_subsample_S0_all_fuel_expo": ("share_efg", [], True, False),
    "A1s_within_gas_expo":            ("share_efg_gas", [], True, False),
    "S3s_within_gas_both_confounds":  ("share_efg_gas", ["offgas_share"], True, True),
}
assert set(rungs.levels) == set(RUNG_SPEC), (
    f"the rung keys 07_g2_attack.py assigns have changed: "
    f"{sorted(set(rungs.levels) ^ set(RUNG_SPEC))}")

CUT_SPEC = {
    "nl_S3_full":            ("all rows", None),
    "ew_2022plus_S3":        ("year >= 2022", ("year", "ge", 2022)),
    "ew_pre2022_S3":         ("year < 2022", ("year", "lt", 2022)),
    "fr_2024_only_S3":       ("year == 2024", ("year", "eq", 2024)),
    "england_only_S3":       ("nation == 0", ("nation", "eq", 0)),
    "nl_live_codes_only_S3": ("is_live_2026 == 1", ("is_live_2026", "eq", 1)),
}
assert set(cuts.levels) == set(CUT_SPEC), (
    f"the cut keys the pipeline assigns have changed: "
    f"{sorted(set(cuts.levels) ^ set(CUT_SPEC))}")


def restrict(df, cut):
    _, rule = CUT_SPEC[cut]
    if rule is None:
        return df
    col, op, val = rule
    if col not in df.columns:
        return None
    if op == "ge":
        return df[df[col] >= val]
    if op == "lt":
        return df[df[col] < val]
    return df[df[col] == val]


COLS = {k: set(v.columns) for k, v in SAMPLES.items()}
ADMISSIBLE_COND = {
    c: [lv for lv in conditioners.levels if set(lv) <= COLS[c]] for c in SAMPLES}
REPRESENTATIVE_COND = {c: (v[0] if v else None) for c, v in ADMISSIBLE_COND.items()}
GAS_RUNGS = {k for k, v in RUNG_SPEC.items() if v[2]}
COND_RUNGS = {k for k, v in RUNG_SPEC.items() if v[3]}


def _window_empty(country, cut):
    d = restrict(SAMPLES[country], cut)
    return d is None or len(d) <= 30


EMPTY_WINDOW = {(c, k) for c in SAMPLES for k in CUT_SPEC if _window_empty(c, k)}

# ----------------------------------------------------------------- the rules
space.exclude_when(
    "nation_indicator_exists_only_in_england_and_wales",
    lambda c: c["D_base"] and c["D_country"] != "ew",
    kind="out_of_universe",
    reason="the nation indicator separates the two deprivation indices used "
           "inside one leg; Scotland, France and the Netherlands are each one "
           "nation and their registers carry no such second nation to indicate")

space.exclude_when(
    "england_only_restriction_outside_england_and_wales",
    lambda c: c["D_cut"] == "england_only_S3" and c["D_country"] != "ew",
    kind="out_of_universe",
    reason="dropping the Welsh authorities names entities that exist only in "
           "the England and Wales register; no other leg contains them")

space.exclude_when(
    "live_gemeente_code_restriction_outside_the_netherlands",
    lambda c: c["D_cut"] == "nl_live_codes_only_S3" and c["D_country"] != "netherlands",
    kind="out_of_universe",
    reason="the live-code flag is a property of the Dutch municipal "
           "reorganisation record and names no entity in the other registers")

space.exclude_when(
    "gas_stratum_absent_from_ep_online",
    lambda c: c["D_rung"] in GAS_RUNGS and c["D_country"] == "netherlands",
    kind="not_published",
    reason="EP-Online publishes no heating-fuel field of any kind, so a "
           "certificate-level mains-gas stratum cannot be built for the Dutch "
           "leg at any granularity")

space.exclude_when(
    "conditioner_absent_from_the_register",
    lambda c: (c["D_rung"] in COND_RUNGS
               and not set(c["D_conditioner"]) <= COLS[c["D_country"]]),
    kind="not_published",
    reason="the conditioner names a column the national statistical institute "
           "does not publish at this geography, so the pair cannot be formed")

space.exclude_when(
    "conditioner_enters_no_formula_at_this_rung",
    lambda c: (c["D_rung"] not in COND_RUNGS
               and c["D_conditioner"] != REPRESENTATIVE_COND[c["D_country"]]),
    kind="undefined",
    reason="a rung whose control set carries no deprivation term gives the "
           "conditioner coordinate nothing to enter, so every level of it names "
           "one and the same specification; one representative level is kept "
           "and the rest have no meaning to define")

space.exclude_when(
    "nation_indicator_constant_once_one_nation_is_dropped",
    lambda c: c["D_cut"] == "england_only_S3" and c["D_base"],
    kind="degenerate",
    reason="restricting to one of the two nations makes the nation indicator "
           "identically zero, so it duplicates the intercept and the design "
           "matrix is singular")

space.exclude_when(
    "window_outside_the_editions_the_publisher_issues",
    lambda c: (c["D_country"], c["D_cut"]) in EMPTY_WINDOW,
    kind="out_of_universe",
    reason="the window names outcome years the national publisher does not "
           "issue at this geography, so the restricted sample is empty or too "
           "small for the estimator to be defined")

# ------------------------------------------------- the audit's own findings
space.dismiss(
    "name:out",
    "the results object 07_g2_attack.py serialises; its three keys are a paper "
    "label, a step label and the seed, none of which enters an estimate")
space.dismiss(
    "name:lfc",
    "the hand-chosen least-favourable cut, one cell per country, a device now WITHDRAWN. This is the "
    "defect this envelope replaces: its three entries are three cells of the "
    "space enumerated here, not a dimension of it")
space.dismiss_many(
    ["kw:df", "kw:y", "kw:offset", "kw:cluster"],
    "the sample frame, the outcome count, the offset denominator and the "
    "cluster key. Each level names a column that exists in one estimation "
    "sample only, so the four move together and are the country coordinate "
    "under another name; D_country carries them")
space.dismiss(
    "kw:base_controls",
    "the base-control lists SPECS declares. Both levels are carried by D_base, "
    "which recovers them from the samples because the two list literals are "
    "unhashable and no extractor turns a list into a level")
space.dismiss(
    "kw:depriv",
    "the deprivation-conditioner lists SPECS declares. Every level is carried "
    "by D_conditioner, which recovers them from the samples for the same "
    "reason: the literals are lists and lists are not levels")
space.dismiss(
    "levels:289db6ab4d",
    "the three Dutch columns coerced to numeric before the panel is assembled. "
    "A dtype coercion applied to all three is not a choice between them")
space.dismiss(
    "levels:0bfb4b0e28",
    "the three countries whose per-rung results are re-pooled when the Dutch "
    "leg is added. The pool is a reporting device over the same estimates, and "
    "the countries themselves are D_country")
space.dismiss(
    "kw:on",
    "the join keys of the two merges that assemble the Dutch panel; a merge key "
    "is the panel's identity and changing it would build a different panel, "
    "not a different specification of this one")

space.build()
print(space.summary())
print(space.limitations())

# ------------------------------------------------------------- the statistic
FITS = {}


def statistic(cell: Cell):
    country = cell["D_country"]
    y, off, cluster = FRAME[country]
    expo, extra, gas, takes = RUNG_SPEC[cell["D_rung"]]
    df = SAMPLES[country]
    if gas:
        df = df[df[expo if expo.endswith("gas") else "share_efg_gas"].notna()
                & (df["n_certs_gas"] >= 100)]
    d = restrict(df, cell["D_cut"])
    if d is None or len(d) <= 30:
        raise SkipCell("the restricted sample is empty or below the estimator's "
                       "minimum size")
    controls = list(cell["D_base"]) + list(extra)
    if takes:
        controls += list(cell["D_conditioner"])
    controls = [c for c in controls if c in d.columns]
    keep = [c for c in controls if d[c].notna().any() and d[c].std(ddof=0) > 0]
    if len(keep) != len(controls):
        raise SkipCell("a control is constant on the restricted sample, so the "
                       "design matrix is singular")
    try:
        r = poisson_gradient(d, y, off, expo, controls, cluster)
    except Exception as exc:                                  # noqa: BLE001
        raise SkipCell(f"the estimator did not converge: {type(exc).__name__}")
    if not np.isfinite(r["rate_ratio_per10pp"]) or not np.isfinite(r["se"]):
        raise SkipCell("the estimate or its standard error is not finite")
    FITS[cell.label()] = {"cell": cell.to_json(), **r}
    return r["rate_ratio_per10pp"]


# The cell each published per-country row sits at, used only to check that the
# evaluation machinery returns the paper's own numbers before it is trusted.
PUBLISHED_COND = {
    "ew": ("depriv_pctile",),
    "scotland": ("share_dz_most_deprived_quintile",),
    "france": ("income_z", "poverty_z"),
    "netherlands": ("income_z", "woz_z"),
}

res = space.extremes(statistic, min_coverage=0.9)
BASE_CELL = Cell({"D_country": "ew", "D_rung": "S3_both_confounds",
                  "D_cut": "nl_S3_full",
                  "D_conditioner": REPRESENTATIVE_COND["ew"],
                  "D_base": ("nation",)})
print(res.report(title="UK-36 conditional gradient, whole derived product",
                 direction="min", base_cell=BASE_CELL))

# ---------------------------------------------------- per-jurisdiction views
per_country = {}
for c, v in res.values.items():
    per_country.setdefault(c["D_country"], []).append((v, c))
country_view = {}
for k, rows in per_country.items():
    rows.sort(key=lambda t: t[0])
    lo, lo_c = rows[0]
    hi, hi_c = rows[-1]
    n_excl = sum(1 for _, cc in rows
                 if FITS[cc.label()]["ci95"][0] > 1.0)
    country_view[k] = {
        "n_cells": len(rows),
        "min": lo, "min_cell": lo_c.label(), "min_fit": FITS[lo_c.label()],
        "max": hi, "max_cell": hi_c.label(), "max_fit": FITS[hi_c.label()],
        "n_cells_interval_above_one": n_excl,
        "share_interval_above_one": n_excl / len(rows),
    }
    print(f"\n[{k}] {len(rows)} cells | min {lo:.4f} @ {lo_c.label()}"
          f"\n        max {hi:.4f} @ {hi_c.label()}"
          f"\n        interval above one in {n_excl}/{len(rows)} cells")

out = {
    "paper": "UK-36",
    "seed": SEED,
    "tool": "candidate_space.py",
    "space": space.to_json(),
    "whole_product": res.to_json(base_cell=BASE_CELL),
    "by_country": country_view,
    "reproduction_check": {
        k: FITS.get(Cell({"D_country": k, "D_rung": "S3_both_confounds",
                          "D_cut": "nl_S3_full", "D_conditioner": cond,
                          "D_base": ("nation",) if k == "ew" else ()}).label())
        for k, cond in PUBLISHED_COND.items()},
    "all_cells": FITS,
}
(HERE / "_envelope.json").write_text(json.dumps(out, indent=1, default=str))
print(f"\n[out] {HERE / '_envelope.json'}")
