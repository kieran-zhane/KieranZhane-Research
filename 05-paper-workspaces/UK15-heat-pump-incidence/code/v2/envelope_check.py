#!/usr/bin/env python3
# WITHDRAWN CLAIM QUOTED AS THE CLAIM UNDER TEST. The string below is the claim this code tests and refutes. It is not asserted here. See attacks/WITHDRAWN.txt.
"""envelope_check.py - UK-15 envelope check (protocol v2, shared tool).

# WITHDRAWN claim quoted as the claim under test; refuted here, not asserted. See attacks/WITHDRAWN.txt.
The abstract states that the deprivation index "ranges from -0.024 to +0.115
across defensible specifications of the same quantity". Those two endpoints
are the extremes of a one-at-a-time STAR through the base cell:
-0.0236 is the five-covariate standardisation with everything else at base,
+0.1145 is the lodgement denominator with everything else at base. The paper
never evaluated the product space. The v2 attack A2 registered a factorial but
was ruled INADMISSIBLE at the control gate, so the range is UNTESTED to date.

This script derives the product space from the paper's OWN analysis code with
the shared candidate_space tool (levels read off the source by AST extractors,
never typed), evaluates the abstract statistic C_IMD - the point estimate, the
same estimator `common.concentration_index` the pipeline uses - over every
admissible cell, and reports the true extremes with their winning cells.

Dimensions discovered from the paper's code:
  D_denominator      3  05_attack.py  A["denominator_swap"] dict keys
  D_numerator        4  05_attack.py  baseline + numerator_variants keys
                        (variant keys runtime-derived from results/attack.json,
                        anchored at A["numerator_variants"])
  D_standardisation  5  05_attack.py  baseline "none" + the four imd_* covariate
                        sets assigned on std[...] (covariate lists read from the
                        paper's own artefact record, not typed)
  D_reweight         3  off + 06_supporting.py attack_B_external_reweight
                        (LSOA-majority, superseded in text but in the paper) +
                        9x_redteam_fixes.py block_r5 property-level reweight

Composition rules where the paper's own scripts never combined two knobs
(recorded, since the paper gives no rule):
  - reweighting recomputes the observed rural share on the numerator SUBSET, so
    the reweighted subset hits the DESNZ 48.83 per cent target (same formula as
    06_supporting.py / 9x block_r5, applied to the subset);
  - reweighting is applied to the numerator BEFORE standardisation, as in the
    adjudicated A2 implementation (reweight y, then fit the Poisson).

Validation gate: all 12 published star values must reproduce to 4 dp before
the enumeration is trusted. SEED never enters: every cell is a point estimate.

Writes code/v2/_envelope.json. Read by attacks/ENVELOPE-CHECK.md.
"""
from __future__ import annotations

import json
import sys
import time
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

WS = Path(__file__).resolve().parent.parent.parent
CODE = WS / "code"
PROC = WS / "data" / "processed"
RES = WS / "results"
TOOLS = WS.parent / "_shared-tools"
sys.path.insert(0, str(TOOLS))
sys.path.insert(0, str(CODE))

from candidate_space import (CandidateSpace, SkipCell, assigned_subscript_keys,
                             data_derived)
from common import concentration_index  # the paper's own estimator

warnings.filterwarnings("ignore")

STATED = (-0.024, 0.115)  # the abstract's published range, star endpoints


# ---------------------------------------------------------------------------
# 1. The space, derived from the paper's own code
# ---------------------------------------------------------------------------
def build_space() -> CandidateSpace:
    space = CandidateSpace(
        paper="UK-15",
# WITHDRAWN claim quoted as the claim under test; refuted here, not asserted. See attacks/WITHDRAWN.txt.
        claim=('abstract: C_IMD "ranges from -0.024 to +0.115 across '
               'defensible specifications of the same quantity"'))
    a4 = space.add_source(CODE / "04_headline.py", alias="a4")
    a5 = space.add_source(CODE / "05_attack.py", alias="a5")
    a6 = space.add_source(CODE / "06_supporting.py", alias="a6")
    a9 = space.add_source(CODE / "9x_redteam_fixes.py", alias="a9")

    # D_denominator: the three denominators of the paper's own swap. The dict
    # literal's VALUES are runtime ci_bootstrap calls, so the keys are read
    # from the artefact the anchored assignment writes.
    def denominator_keys():
        atk = json.loads((RES / "attack.json").read_text())
        return list(atk["attack_A_observability"]["denominator_swap"].keys())

    anchor_den = (assigned_subscript_keys(a5, container="A")
                  .select(lambda v: v == "denominator_swap",
                          "the dict literal assigned here holds runtime "
                          "bootstrap results; its keys name the levels"))
    space.add_dimension("D_denominator", data_derived(
        denominator_keys, anchor_den,
        note=("denominator labels read from the paper's own "
              "results/attack.json attack_A_observability.denominator_swap, "
              "written by the anchored assignment in 05_attack.py")))

    # D_numerator: the baseline numerator plus the paper's three variants
    base_num = (assigned_subscript_keys(a5, container="out")
                .select(lambda v: v == "baseline",
                        "the baseline block of 05_attack.py is the base cell")
                .map(lambda v: "all_detected"))

    def variant_keys():
        atk = json.loads((RES / "attack.json").read_text())
        ks = atk["attack_A_observability"]["numerator_variants"].keys()
        return [k for k in ks if not k.endswith("__value")]

    anchor_var = (assigned_subscript_keys(a5, container="A")
                  .select(lambda v: v == "numerator_variants",
                          "the loop writing numerator_variants is not "
                          "statically resolvable (tuple elements are runtime "
                          "DataFrames); its keys are read from the artefact"))
    var_lvls = data_derived(
        variant_keys, anchor_var,
        note=("IMD-arm numerator variant tags read from the paper's own "
              "results/attack.json attack_A_observability.numerator_variants, "
              "written by the anchored assignment in 05_attack.py"))
    space.add_dimension("D_numerator", base_num, var_lvls)

    # D_standardisation: none + the four IMD covariate sets the paper fits
    base_std = (assigned_subscript_keys(a5, container="out")
                .select(lambda v: v == "baseline",
                        "the unstandardised index is the base cell")
                .map(lambda v: "none"))
    imd_sets = (assigned_subscript_keys(a5, container="std")
                .select(lambda v: v.startswith("imd"),
                        "the abstract quantity is the deprivation index; the "
                        "value_* sets standardise the value arm, a different "
                        "rank variable and a different claim"))
    space.add_dimension("D_standardisation", base_std, imd_sets)

    # D_reweight: off + the paper's two external rural reweightings
    base_rw = (assigned_subscript_keys(a5, container="out")
               .select(lambda v: v == "baseline",
                       "no external reweighting is the base cell")
               .map(lambda v: "off"))
    lsoa_rw = (assigned_subscript_keys(a6, container="out")
               .select(lambda v: v == "attack_B_external_reweight",
                       "the LSOA-majority external reweight of "
                       "06_supporting.py, quoted as superseded but published")
               .map(lambda v: "lsoa_majority_reweight"))
    prop_rw = (assigned_subscript_keys(a9, within="block_r5")
               .select(lambda v: v == "w",
                       "the property-level weight column of the corrected "
                       "reweight in 9x block_r5")
               .map(lambda v: "property_level_reweight"))
    space.add_dimension("D_reweight", base_rw, lsoa_rw, prop_rw)

    # ---- audit dismissals, each a judgement a reader can check -------------
    space.dismiss_many(
        ["kw:on", "kw:how", "kw:columns", "kw:dtype"],
        "merge join keys, join types, rename maps and array dtypes are schema "
        "plumbing of the build, not specification choices of the estimand")
    space.dismiss("kw:sheet_name",
                  "worksheet coordinates of the official DESNZ workbook, "
                  "fixed by the publisher's layout")
    space.dismiss("kw:skiprows",
                  "row offsets of the official DESNZ workbook, fixed by the "
                  "publisher's layout")
    space.dismiss("kw:seed",
                  "the R2 seed sweep characterises bootstrap Monte Carlo "
                  "error of INTERVALS; the enumerated statistic is the "
                  "deterministic point estimate, which no seed enters")
    space.dismiss("kw:reps",
                  "bootstrap replication count (1,000 vs 20,000) moves "
                  "interval Monte Carlo error only; the point estimate does "
                  "not depend on reps")
    # The five judgements below were pinned to LINE NUMBERS until 2026-08-13.
    # Line pins do not survive an edit anywhere above them: a later repair round
    # added two lines to 9x_redteam_fixes.py, both of its pins slid off the
    # constructs they were written for, and this check stopped running. Each is
    # now keyed by the sha of its own literal level set, which moves with the
    # code and, correctly, expires if the levels themselves ever change.
    space.dismiss("levels:6bce6d4874",   # 05_attack.py, the three IMD axes
                  "stratification axes of the within/between decomposition "
                  "(Tables 5-6); each stratum is a COMPONENT of the aggregate "
                  "index, not an alternative specification of it, and the "
                  "aggregate C_total inside each call is already in the space")
    space.dismiss("levels:d42af2b082",   # 05_attack.py, the two value axes
                  "same decomposition axes for the value arm, which ranks on "
                  "median_price and is not the abstract's deprivation index")
    space.dismiss("levels:caf9f3061c",   # 06_supporting.py, the two encodings
                  "CSV encoding fallback (utf-8-sig then latin-1) for the "
                  "Scottish register read; IO mechanics, not a specification")
    space.dismiss("levels:f55c73dae8",   # 9x_redteam_fixes.py, years 2012-2026
                  "R3 streams the annual register files 2012-2026 to "
                  "reconcile subtype counters; a coverage loop over input "
                  "files, not a specification lever, and it reaches no "
                  "quantity this statistic reads")
    space.dismiss("levels:74ddd3b909",   # 9x_redteam_fixes.py, range(60)
                  "IRLS iteration cap inside the R8 Poisson refit; solver "
                  "internals, not a specification lever. The enumerated "
                  "statistic does not use that solver at all: it standardises "
                  "through statsmodels GLM, so the cap cannot reach it")
    space.build()
    return space


# ---------------------------------------------------------------------------
# 2. Data, assembled exactly as the paper's scripts assemble it
# ---------------------------------------------------------------------------
DEN_COL = {"households_dwelling_stock": "households",
           "epc_covered_uprn_stock": "n_uprn_distinct",
           "bus_window_lodgements": "n_cert_bus"}


def load_all():
    f = pd.read_parquet(PROC / "lsoa_analysis_plus.parquet")
    eng = set(f["lsoa11cd"])
    inst = pd.read_parquet(PROC / "bus_installs.parquet")
    prior = pd.read_parquet(PROC / "prior_cert.parquet").rename(
        columns={"uprn_i": "uprn_key"})
    inst["uprn_key"] = pd.to_numeric(inst["uprn"], errors="coerce")
    m = inst.merge(prior[["uprn_key", "prior_date", "prior_is_hp"]],
                   on="uprn_key", how="left")
    m = m[m["lsoa11cd"].isin(eng)].copy()
    m["prior_is_hp_b"] = m["prior_is_hp"].astype("object")
    m = m.merge(f[["lsoa11cd", "rural"]].rename(
        columns={"rural": "lsoa_rural"}), on="lsoa11cd", how="left")

    sup = json.loads((RES / "supporting.json").read_text())
    tgt = sup["bus_official"]["table_1_5_rural_urban_to_may2026"]["Rural"]["share"]

    atk = json.loads((RES / "attack.json").read_text())
    std_covs = {k: v["covariates"] for k, v in
                atk["attack_B_gas_rurality"]["indirect_standardisation"].items()
                if k.startswith("imd")}
    return f, m, tgt, std_covs


def numerator_masks(m: pd.DataFrame) -> dict:
    return {
        "all_detected": np.ones(len(m), dtype=bool),
        "observed_switchers_only": (m["prior_is_hp_b"] == False).to_numpy(),  # noqa: E712
        "excluding_prior_heat_pump": (m["prior_is_hp_b"] != True).to_numpy(),  # noqa: E712
        "no_prior_certificate_only": m["prior_date"].isna().to_numpy(),
    }


def observed_rural_shares(t: pd.DataFrame) -> dict:
    """The observed rural share each of the paper's two reweightings measures,
    computed on whatever table it is handed. Composition rule A hands it the
    numerator SUBSET; rule B hands it the full table once and reuses the
    result. Both formulas are the paper's own, transcribed from
    06_supporting.py (LSOA majority class) and 9x block_r5 (property flag)."""
    vc = t["lsoa_rural"].value_counts(normalize=True)
    known = t["rural_flag"].notna()
    return {
        "lsoa_majority_reweight": float(vc.get("rural", np.nan)),
        "property_level_reweight": (float(t.loc[known, "rural_flag"].mean())
                                    if known.any() else float("nan")),
    }


def weights_for(sub: pd.DataFrame, mode: str, tgt: float,
                shares: dict) -> np.ndarray:
    """Per-property weights, the paper's own two constructions.

    `shares` supplies the observed rural share the weights are built from. Under
    composition rule A it was measured on `sub`; under rule B it was measured
    once on the full numerator table, so every subset carries the same fixed
    weights. Nothing about the formulas changes between the rules.
    """
    if mode == "off":
        return np.ones(len(sub))
    obs = shares.get(mode, float("nan"))
    if not np.isfinite(obs) or obs <= 0 or obs >= 1:
        raise SkipCell(f"rural share degenerate for {mode}")
    w_r, w_u = tgt / obs, (1 - tgt) / (1 - obs)
    if mode == "lsoa_majority_reweight":
        # 06_supporting.py: share among known LSOA classes, unknown class
        # weighted as urban by the same np.where
        return np.where(sub["lsoa_rural"] == "rural", w_r, w_u)
    if mode == "property_level_reweight":
        # 9x block_r5: flag-known share, missing flag weight 1.0
        return np.where(sub["rural_flag"] == 1.0, w_r,
                        np.where(sub["rural_flag"] == 0.0, w_u, 1.0))
    raise SkipCell(f"unknown reweight mode {mode}")


def build_numerator_cache(f, m, tgt, rule: str = "A") -> dict:
    """rule 'A': the observed rural share is recomputed on each numerator
    subset, so every reweighted subset hits the DESNZ target (the adjudicated
    A2 convention). rule 'B': the share is measured once on the full numerator
    table and the resulting weights are held fixed across subsets, which is
    literally what 06_supporting.py and 9x block_r5 do on their own single
    table. Neither weight is typed in; both are measured from the data."""
    if rule not in ("A", "B"):
        raise SystemExit(f"unknown composition rule {rule!r}")
    masks = numerator_masks(m)
    full_shares = observed_rural_shares(m)
    cache = {}
    for nk, msk in masks.items():
        sub = m[msk]
        shares = full_shares if rule == "B" else observed_rural_shares(sub)
        for rw in ("off", "lsoa_majority_reweight", "property_level_reweight"):
            w = weights_for(sub, rw, tgt, shares)
            c = (sub.assign(_w=w).groupby("lsoa11cd")["_w"].sum()
                 .rename("n").reset_index())
            g = f[["lsoa11cd"]].merge(c, on="lsoa11cd", how="left")
            cache[(nk, rw)] = g["n"].fillna(0).to_numpy(dtype=float)
    return cache


# ---------------------------------------------------------------------------
# 3. The statistic: C_IMD point estimate at one cell
# ---------------------------------------------------------------------------
def make_statistic(f, cache, std_covs):
    rank = f["imd_rank"].to_numpy(dtype=float)
    fits = {"n": 0}

    def statistic(cell) -> float:
        n = cache[(cell["D_numerator"], cell["D_reweight"])]
        pop = f[DEN_COL[cell["D_denominator"]]].to_numpy(dtype=float)
        std = cell["D_standardisation"]
        if std == "none":
            return concentration_index(n, pop, rank)
        covs = std_covs[std]
        C = f[covs].to_numpy(dtype=float)
        ok = (np.isfinite(C).all(axis=1) & np.isfinite(pop) & (pop > 0)
              & np.isfinite(rank) & np.isfinite(n))
        if n[ok].sum() <= 0:
            raise SkipCell("no events on the covariate-complete frame")
        X = sm.add_constant(C[ok])
        mfit = sm.GLM(n[ok], X, family=sm.families.Poisson(),
                      offset=np.log(pop[ok])).fit()
        mu = np.asarray(mfit.predict(X, offset=np.log(pop[ok])))
        keep = mu > 0
        fits["n"] += 1
        return concentration_index(n[ok][keep], mu[keep], rank[ok][keep])

    return statistic, fits


# ---------------------------------------------------------------------------
# 4. Validation gate: the 12 published star values, to 4 dp
# ---------------------------------------------------------------------------
STAR = [  # (den, num, std, rw, published point estimate, where published)
    ("households_dwelling_stock", "all_detected", "none", "off",
     +0.0173, "abstract headline"),
    ("epc_covered_uprn_stock", "all_detected", "none", "off",
     +0.0673, "s5.2 denominator swap"),
    ("bus_window_lodgements", "all_detected", "none", "off",
     +0.1145, "s5.2 denominator swap = published max"),
    ("households_dwelling_stock", "observed_switchers_only", "none", "off",
     -0.0108, "s5.2 numerator variants"),
    ("households_dwelling_stock", "excluding_prior_heat_pump", "none", "off",
     +0.0164, "s5.2 numerator variants"),
    ("households_dwelling_stock", "no_prior_certificate_only", "none", "off",
     +0.0574, "s5.2 numerator variants"),
    ("households_dwelling_stock", "all_detected", "imd_gas_rural", "off",
     -0.0190, "Table 7"),
    ("households_dwelling_stock", "all_detected", "imd_gas_rural_flex", "off",
     -0.0199, "Table 7"),
    ("households_dwelling_stock", "all_detected", "imd_gas_rural_stock", "off",
     -0.0236, "Table 7 = published min"),
    ("households_dwelling_stock", "all_detected", "imd_gasflag_rural", "off",
     -0.0168, "Table 7"),
    ("households_dwelling_stock", "all_detected", "none",
     "lsoa_majority_reweight", -0.0028, "s5.2 superseded reweight"),
    ("households_dwelling_stock", "all_detected", "none",
     "property_level_reweight", -0.0067, "s5.2 corrected reweight"),
]


def main() -> None:
    t0 = time.time()
    print("UK-15 envelope check: deriving the space from the paper's code")
    space = build_space()
    print(space.summary())

    f, m, tgt, std_covs = load_all()
    print(f"\nframe {len(f):,} LSOAs; numerator table {len(m):,} properties; "
          f"DESNZ rural target {tgt}")
    cache = build_numerator_cache(f, m, tgt)
    # the base numerator must equal the paper's own installs column exactly
    assert np.array_equal(cache[("all_detected", "off")],
                          f["installs"].to_numpy(dtype=float)), \
        "recounted base numerator differs from the paper's installs column"
    statistic, fits = make_statistic(f, cache, std_covs)

    # ---- validation gate
    from candidate_space import Cell
    print("\nvalidation gate: the 12 published star values")
    worst = 0.0
    worst_round = True
    star_rows = []
    for den, num, std, rw, pub, where in STAR:
        c = Cell({"D_denominator": den, "D_numerator": num,
                  "D_standardisation": std, "D_reweight": rw})
        got = statistic(c)
        diff = abs(got - pub)
        worst = max(worst, diff)
        star_rows.append({"cell": c.as_dict(), "published": pub,
                          "recomputed": round(float(got), 6),
                          "abs_diff": round(float(diff), 6), "where": where})
        # The pipeline stores C_IMD ROUNDED TO 4 dp (common.ci_bootstrap rounds
        # before writing results/*.json), so no artefact in this workspace
        # carries a sixth decimal place to tie against. The tie is therefore
        # made exact at the only precision the paper published: the recomputed
        # value must round to the published value, not merely fall within a
        # tolerance of it. The estimator itself is the pipeline's own
        # common.concentration_index, called on a numerator array asserted
        # array-equal to the pipeline's own installs column above.
        exact = round(float(got), 4) == pub
        star_rows[-1]["rounds_to_published_4dp"] = exact
        worst_round = worst_round if exact else False
        flag = "OK " if exact else "FAIL"
        print(f"  {flag} {den[:14]:14s} {num[:24]:24s} {std[:18]:18s} "
              f"{rw[:22]:22s} pub {pub:+.4f} got {got:+.4f}")
    if not worst_round:
        raise SystemExit("validation gate FAILED: a recomputed star value does "
                         "not round to its published value; the enumeration "
                         "would not be the paper's estimator")
    if worst >= 5e-5:
        raise SystemExit(f"validation gate FAILED, worst |diff| {worst:.6f}; "
                         f"the enumeration would not be the paper's estimator")
    print(f"  gate passed: all {len(STAR)} values round to the published 4 dp; "
          f"worst |diff| {worst:.2e} (the published rounding)")

    # ---- the enumeration
    print("\nevaluating the statistic over the admissible cells...")
    res = space.extremes(statistic)
    print(res.report())

    vals = {}
    for c, v in res.values.items():
        key = "|".join(f"{k}={c[k]}" for k in sorted(c.as_dict()))
        vals[key] = round(float(v), 6)
    below = {k: v for k, v in vals.items() if v < STATED[0]}
    above = {k: v for k, v in vals.items() if v > STATED[1]}

    out = {
        "paper": "UK-15",
        "claim": space.claim,
        # The line above quotes the abstract sentence this envelope was built to
        # test, and that sentence is WITHDRAWN. It is reproduced here as the
        # audit trail's record of what was evaluated, not as an assertion. This
        # sibling key carries the marker on the adjacent line, which is how the
        # withdrawal sweep exempts a quotation; a bare marker line inserted into
        # the JSON would break it.
        "claim_status": ("WITHDRAWN -- quoted above only to record which claim "
                         "this envelope evaluated; the paper does not assert it"),
        "stated_range": list(STATED),
        "counts": space.counts(),
        "validation_gate": {"worst_abs_diff": round(float(worst), 8),
                            "rows": star_rows},
        "composition_rules": [
            "reweighting recomputes the observed rural share on the numerator "
            "subset so the reweighted subset hits the DESNZ target",
            "reweighting is applied to the numerator before standardisation "
            "(the adjudicated A2 convention)"],
        "true_min": {"value": round(res.min_value, 6),
                     "cell": res.min_cell.as_dict()},
        "true_max": {"value": round(res.max_value, 6),
                     "cell": res.max_cell.as_dict()},
        "escape_below_stated_min": round(STATED[0] - res.min_value, 6),
        "escape_above_stated_max": round(res.max_value - STATED[1], 6),
        "n_cells_below_stated_min": len(below),
        "n_cells_above_stated_max": len(above),
        "n_cells_outside_stated_range": len(below) + len(above),
        "cells_below_stated_min": dict(sorted(below.items(),
                                              key=lambda kv: kv[1])),
        "cells_above_stated_max": dict(sorted(above.items(),
                                              key=lambda kv: -kv[1])),
        "glm_fits": fits["n"],
        "all_values": dict(sorted(vals.items(), key=lambda kv: kv[1])),
        "dimensions": [d.to_json() for d in space.dimensions],
        "sources": [s.to_json() for s in space.sources],
        "limitations": [list(t) for t in
                        __import__("candidate_space").LIMITATIONS],
        "runtime_seconds": round(time.time() - t0, 1),
    }
    (Path(__file__).parent / "_envelope.json").write_text(
        json.dumps(out, indent=2))
    print(f"\nstated range [{STATED[0]:+.4f}, {STATED[1]:+.4f}]  "
          f"true [{res.min_value:+.4f}, {res.max_value:+.4f}]")
    print(f"cells outside the stated range: {len(below) + len(above)} of "
          f"{len(vals)} ({len(below)} below, {len(above)} above)")
    print(f"wrote {Path(__file__).parent / '_envelope.json'} "
          f"({time.time() - t0:.0f}s)")


if __name__ == "__main__":
    main()
