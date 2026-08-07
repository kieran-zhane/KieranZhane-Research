#!/usr/bin/env python3
"""UK-1a candidate space: the band F / band A odds ratio on the filtered join.

Levels are read off the paper's own pipeline by the shared enumerator's AST
extractors. Nothing here is a hand-written list.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

WS = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
          "Summer 2026 Research/05-paper-workspaces")
sys.path.insert(0, str(WS / "_shared-tools"))

from candidate_space import (CandidateSpace, arg_default,        # noqa: E402
                             data_derived, for_loop_levels,
                             function_level, keyword_literals, off_level)

P = WS / "UK01a-address-matching-artefact"
PROC = P / "data" / "processed"


def realised_cuts():
    """Distinct realised concentration values inside the region the pipeline
    registers as the filtered join. a9_threshold_sweep.py builds its own grid
    the same way, from np.unique of this column at runtime."""
    s = pd.read_parquet(PROC / "analysis_sample.parquet",
                        columns=["n_companies_at_address"])["n_companies_at_address"]
    return sorted(int(v) for v in s.unique() if 1 <= int(v) <= 5)


def build() -> CandidateSpace:
    space = CandidateSpace(
        paper="UK-1a",
        claim="band F and band A odds ratio versus band C on the filtered join "
              "(abstract: 2.034 [1.380, 2.999] and 0.466)")

    a03 = space.add_source(P / "code" / "03_analysis.py", alias="a03")
    v2c = space.add_source(P / "code" / "v2" / "_v2common.py", alias="v2common")
    space.add_source(P / "code" / "v2" / "_v2design.py", alias="v2design")
    a5 = space.add_source(P / "code" / "v2" / "a5_vintage.py", alias="a5")
    a6 = space.add_source(P / "code" / "v2" / "a6_clustering_ladder.py", alias="a6")

    # ---- 1. the concentration cut N inside the registered filtered join
    space.add_dimension(
        "D_threshold",
        data_derived(realised_cuts,
                     function_level("addr_le_N", v2c, "primary"),
                     note="distinct realised values of n_companies_at_address "
                          "at or below the registered cut of five, read from "
                          "data/processed/analysis_sample.parquet"))

    # ---- 2. the outcome column, from the pipeline's own outcome loops
    space.add_dimension(
        "D_outcome",
        for_loop_levels(a03, target="y").select(
            lambda k: k.startswith("open_insolvency"),
            why="the two columns 03_analysis builds from the register status "
                "field as open-insolvency indicators; the gz_* arms of the same "
                "loop are Gazette 2022-2024 notice indicators over a different "
                "observation window, published as separate models M2 and M3"))

    # ---- 3. missing-SIC handling
    space.add_dimension(
        "D_sic_missing",
        arg_default(a03, "fit_logit", "sic_missing_category"),
        keyword_literals(a03, "sic_missing_category"))

    # ---- 4./5. sector energy intensity, and the band x intensity interaction
    space.add_dimension("D_intensity",
                        arg_default(a03, "fit_logit", "use_intensity"),
                        keyword_literals(a03, "use_intensity"))
    space.add_dimension("D_interact",
                        arg_default(a03, "fit_logit", "interact"),
                        keyword_literals(a03, "interact"))

    # ---- 6. certificate-vintage fixed effects
    space.add_dimension(
        "D_vintage_fe",
        off_level("none", arg_default(a5, "variant", "fe")),
        keyword_literals(a5, "fe"))

    # ---- 7. the address key the concentration is counted on
    space.add_dimension("D_conc_key",
                        function_level("reg_addr_key", v2c, "primary"),
                        function_level("pc_primary_number", a6, "refilter"))

    space.exclude_when(
        "interaction_without_the_intensity_column",
        lambda c: (c["D_interact"] is True) and (c["D_intensity"] is False),
        kind="undefined",
        reason="build_design multiplies each band dummy by log_intensity to "
               "form the interaction columns, but drops rows missing "
               "log_intensity only when use_intensity is set; with the "
               "intensity switch off those columns carry missing values and no "
               "design matrix exists.")

    # ------------------------------------------------------------- dismissals
    D = space.dismiss
    D("name:INSOLVENT_STATUS",
      "the twelve register statuses are the membership of the open_insolvency "
      "column, which is already a level of D_outcome; the pipeline varies the "
      "definition by switching column, not by editing the set.")
    D("name:INSOLVENT_STRICT",
      "the five terminal statuses are the membership of the "
      "open_insolvency_strict column, already a level of D_outcome.")
    D("name:CONC_BINS",
      "reporting strata for the descriptive event-rate-by-concentration curve "
      "of section 6.2; they enter no regression and no odds ratio.")
    D("name:CONC_LABELS",
      "the printed labels of CONC_BINS; presentation only, entering no fit.")
    D("levels:0d7197dd69",
      "the Gazette years 2022-2024 build the gz_wa_{yr} indicator columns, "
      "whose union gz_wa_any is an arm of the outcome loop this space "
      "deliberately restricts away from as a different estimand.")
    D("levels:21dc3d3079",
      "bands A, F and G are the coefficients read out of a fitted model, that "
      "is the statistic itself, not a specification choice.")
    D("levels:ab83a34fca",
      "bands A and F are the coefficients read out of a fitted model, that is "
      "the statistic itself, not a specification choice.")
    D("name:LADDER",
      "the nine address coarsenings vary the cluster level, which changes the "
      "covariance only: the point estimate the statistic reads is identical at "
      "every level (manuscript Table 10 reports 2.034 at all nine). It is "
      "reported as an interval axis beside each winning cell rather than as a "
      "grid dimension of the odds ratio.")
    D("kw:prefix",
      "the string pandas prefixes dummy column names with; naming only.")
    D("kw:drop_first",
      "the dummy-coding convention. Band dummies are built with drop_first "
      "False and band_C dropped explicitly on the next line, which is the same "
      "reference coding by another route.")
    D("kw:columns",
      "band C is the reference category the published odds ratio is defined "
      "against and band_OTHER is the pooled below-threshold level; changing "
      "either changes the estimand rather than the specification.")
    D("kw:errors", "pandas drop() error policy; no effect on any estimate.")
    D("kw:on", "the merge key joining the concentration table to the register.")
    D("kw:n", "a named-aggregation output label in groupby().agg(n='size').")
    D("kw:maxiter",
      "the optimiser iteration cap; both values are ceilings a converged fit "
      "does not reach.")
    D("kw:dtype", "a pandas dtype for a constructed string column.")
    D("kw:groups",
      "the cluster grouping vector, covered by the LADDER dismissal above.")
    D("kw:band_col",
      "band_syn and band_shuf are the registered FALSE controls' synthetic and "
      "shuffled band columns, built to fail; they are control arms, not "
      "specifications of the published estimate.")
    D("levels:3b5f74133a",
      "300 replications of a6's random-effect simulation control; a Monte "
      "Carlo index, not a specification.")
    D("levels:97a2691c31",
      "the random-effect standard deviations of a6's simulation control, which "
      "generates synthetic outcomes rather than estimating the paper's.")
    D("kw:band_at_building",
      "a switch of a6's synthetic-data generator, not of the estimator.")
    D("kw:band_effect",
      "a switch of a6's synthetic-data generator, not of the estimator.")
    D("kw:seed_off",
      "the seed offset of a6's simulation control; a Monte Carlo index.")
    return space
