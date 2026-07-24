"""UK-34 G1 step 1: pre-registration of the scoreability index and both attacks.

REFRAMED PAPER (per the Stage-0 fallback recorded in the wave-3 index): the
publication-standard registry. The object of study is the five exercises' own
published documents; the headline is a scoreability index per exercise, with
the CBES and ECB legs' first-cut confrontations as the demonstration that the
index separates scoreable from unscoreable publication choices.

THIS SCRIPT RUNS FIRST AND WRITES THE RUBRIC, THE CONVENTIONS AND THE ATTACK
DECISION RULES BEFORE ANY DOCUMENT IS SCORED AND BEFORE ANY CONFRONTATION IS
COMPUTED. Scripts 02-06 read this file's output and must not redefine any of
it. That ordering is the answer to pre-specified attack 1: the criteria are
fixed from the backtesting literature's generic requirements, not from the
documents' known contents, and every score must be reproducible from a quoted
passage verified verbatim in the PDF text.

Run: shared venv python. Deterministic, no data touched, SEED irrelevant here.
"""

import json
import os

WS = ("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/"
      "Portfolio/Summer 2026 Research/05-paper-workspaces")
UK34 = os.path.join(WS, "UK34-supervisor-climate-backtest")
RESULTS = os.path.join(UK34, "results")

SPEC = {
    "stage": "G1/G2 pre-registration",
    "paper": "UK-34 (reframed: publication-standard registry)",
    "date_fixed": "2026-07-24",

    # ------------------------------------------------------------------
    # The named statistic (G2 rule: named before computation)
    # ------------------------------------------------------------------
    "named_headline_statistic": (
        "The number of the five first-generation supervisory climate "
        "exercises (CBES, ECB 2022 CST, Fed pilot CSA, BoC/OSFI pilot, APRA "
        "CVA) whose scoreability index is exactly zero under the graded "
        "rubric below, reported with the maximum index value achieved by any "
        "exercise. The index of an exercise is the maximum over its published "
        "projection arms of the product G x H x C x R."),

    # ------------------------------------------------------------------
    # The four criteria, derived from generic backtesting requirements
    # ------------------------------------------------------------------
    "literature_basis": {
        "statement": (
            "A published projection is backtestable if and only if the four "
            "generic requirements of the backtesting and forecast-evaluation "
            "literature are met by the publication itself, independently of "
            "any bank-internal data. The four requirements, each mapped to "
            "one criterion: (1) an ex-ante quantified prediction recorded at "
            "a stated resolution, the precondition of every exceptions-count "
            "or rank test (Kupiec 1995, Journal of Derivatives; Basel "
            "Committee on Banking Supervision 1996, Supervisory framework "
            "for the use of backtesting in conjunction with the internal "
            "models approach); (2) a defined evaluation window that has "
            "elapsed at scoring time, the precondition of any out-of-sample "
            "comparison (Diebold and Mariano 1995, Journal of Business and "
            "Economic Statistics; Mincer and Zarnowitz 1969); (3) a "
            "verifying observation that exists without reconstructing an "
            "unpublished counterfactual, the anchoring requirement implicit "
            "in scoring-rule evaluation (Gneiting and Raftery 2007, JASA); "
            "(4) an outcome register in which the verifying observation can "
            "actually be read, at the projection's own resolution. "
            "References named here are classics of the backtesting "
            "literature and are re-verified at G3/G4 per programme rule."),
        "tailoring_guard": (
            "No criterion references any property specific to one of the "
            "five documents. The grading levels below are generic "
            "publication forms (machine-readable table / chart-only / "
            "absent) applicable to any supervisory publication."),
    },
    "criteria": {
        "G_granularity": {
            "question": ("Did the exercise publish numeric projections as a "
                         "sub-aggregate cross-section with at least 5 cells "
                         "(the minimum at which a two-sided rank test at "
                         "alpha 0.05 can ever reject)?"),
            "levels": {
                "1.0": "machine-readable numeric table published",
                "0.5": ("numeric cross-section published chart-only, "
                        "recoverable by digitisation carrying a perturbation "
                        "certificate"),
                "0.0": ("no numeric sub-aggregate cross-section with >= 5 "
                        "cells (aggregate-only, qualitative, or < 5 cells)"),
            },
        },
        "H_horizon": {
            "question": ("Has the earliest published projection node's "
                         "end-date elapsed by the evaluation date "
                         "(2026-07-24)?"),
            "levels": {
                "1.0": "yes, a stated projection end-date has elapsed",
                "0.5": ("no elapsed node, but the published object is a "
                        "cross-sectional ordering confrontable now under a "
                        "documented ordinal-stability auxiliary convention "
                        "imported from a pre-registered protocol (UK-8); the "
                        "strict reading scores 0 and is reported in attack "
                        "1's strict variant"),
                "0.0": "no published node has elapsed and no such convention exists",
            },
        },
        "C_anchoring": {
            "question": ("Can the published quantity be arithmetically "
                         "confronted with a realised quantity without "
                         "reconstructing an unpublished counterfactual "
                         "baseline or conditioning on a counterfactual "
                         "event?"),
            "levels": {
                "1.0": ("published as levels, or as changes from an observed "
                        "starting point"),
                "0.5": ("published as scenario-versus-baseline objects where "
                        "the confrontation survives only ordinally, under "
                        "the auxiliary assumption that baseline differences "
                        "do not reorder the cross-section; or the chart "
                        "leaves level-versus-excess ambiguous"),
                "0.0": ("published only relative to an unpublished "
                        "counterfactual baseline, or conditional on a "
                        "counterfactual event that did not occur"),
            },
        },
        "R_register": {
            "question": ("Does an open realised-outcome register exist at "
                         "the projection's own resolution (verified on disk "
                         "or reachable)?"),
            "levels": {
                "1.0": "yes, at matching resolution",
                "0.5": "only for part of the projection's cells or arms",
                "0.0": "no open register at that resolution",
            },
        },
    },
    "index_formula": ("index(exercise) = max over published projection arms "
                      "of G x H x C x R; graded values in {0, 0.5, 1}"),

    # ------------------------------------------------------------------
    # Arms to be scored (enumeration fixed here; scores come from 02 with
    # quoted passages; nothing in this list pre-assigns a score)
    # ------------------------------------------------------------------
    "arms": {
        "CBES": ["sectoral cumulative 30-year impairment (Chart 4.4, 7 sectors x 3 scenarios)"],
        "ECB": ["short-term disorderly sectoral cumulative losses by 2024 (Chart 14, 22 sectors)",
                "long-term projections 2030-2050",
                "physical one-year 2022 (drought and heat, flood)"],
        "FED": ["transition module PD paths 2023-32 (Figure 10, 2 portfolios x 2 scenarios)",
                "physical module one-year 2023 hypothetical common shock (Figure 6)"],
        "BOC_OSFI": ["sectoral PD percentage change vs baseline, nodes 2030/2040/2050 (Charts 16-18)"],
        "APRA": ["ANZSIC-division lending loss rates, changes 2030 to 2050 (Figure 12)",
                 "SA4 regional mortgage loss rates (Figures 3-8)"],
    },
    "out_of_sample_exercise": {
        "ACPR": ["sectoral cost-of-risk dynamics, intervals 2025/2035/2050"],
        "purpose": ("criteria fixed on generic literature requirements are "
                    "applied unchanged to a sixth exercise not among the "
                    "named five; consistency of the resulting score with the "
                    "Stage-0 calendar facts is evidence against tailoring"),
    },

    # ------------------------------------------------------------------
    # Demonstration-leg conventions (fixed before any digitisation or join)
    # ------------------------------------------------------------------
    "ecb_confrontation": {
        "projection": ("ECB 2022 CST Chart 14, 22 sectors, cumulative loan "
                       "losses in bp of REA of exposures in scope, short-term "
                       "disorderly vs baseline by 2024; digitised from the "
                       "PDF vector layer with a Monte Carlo perturbation "
                       "certificate (threshold: section-level ranking "
                       "identical in >= 95 per cent of 20,000 seeded draws)"),
        "concordance": ("the 22 sectors -> NACE Rev 2 sections exactly as "
                        "pre-registered in 00_stage0.py: A(2), B(1), C(10), "
                        "D(1), E(1), F(1), G(1), H(4), L(1) -> 9 cells"),
        "aggregation_primary": "unweighted mean of sector values within section",
        "aggregation_robustness": [
            "median within section",
            ("Chart 7 interest-income-share weights within section, if the "
             "Chart 7 bars and labels are recoverable with an unambiguous "
             "bar-to-sector assignment; otherwise dropped with a flag"),
        ],
        "realisation_primary": (
            "EBA transparency exercise NACE template (item x21301): change "
            "in the non-performing ratio (Perf_Status 2 over Perf_Status 0) "
            "by NACE section, 2021-12 (TE2022) to 2024-12 (TE2025), summed "
            "over the fixed set of euro-area (EA19 NSA) banks present at "
            "both dates, in percentage points"),
        "realisation_robustness": [
            ("EBA accumulated impairment ratio (item x21302 PS0 over x21301 "
             "PS0) change over the same window, same fixed bank set"),
            ("Eurostat sts_rb_q BKRT bankruptcy-declaration index, EA20, "
             "NSA: mean 2022Q1-2024Q4 relative to mean 2021Q1-2021Q4, per "
             "activity grouping; 5 joinable cells (B-E, F, G, H, K-N; "
             "section A not covered)"),
            "drop L (real estate) from the EBA cut: n = 8",
        ],
        "test": ("Spearman rank correlation; EXACT permutation two-sided "
                 "p-value (full enumeration of n! permutations at n <= 9); "
                 "exact critical absolute rho at alpha 0.05 reported beside "
                 "every estimate as the MDE (programme rule: MDE beside "
                 "every null)"),
        "framing_rule": ("attack 2's binding rule: if no |rho| in the grid "
                         "reaches its exact critical value, every statement "
                         "of the leg is 'capacity demonstrated, verdict "
                         "withheld at the published granularity', never an "
                         "informativeness verdict in either direction"),
    },
    "cbes_confrontation": {
        "import": ("UK-8 (submission-ready) is imported, not recomputed: "
                   "headline levels rho recomputed from UK-8's processed "
                   "CSVs on disk as an integrity check, and the convention "
                   "lattice range read from UK-8's published robustness "
                   "files (baseline family and rates variants)"),
        "cells": 7,
    },

    # ------------------------------------------------------------------
    # The two pre-registered attacks and their decision rules
    # ------------------------------------------------------------------
    "attack_1_construction": {
        "claim_attacked": ("the index is constructed so that CBES and ECB "
                           "win by definition"),
        "tests": [
            ("T1 leave-one-criterion-out: recompute the zero set dropping "
             "each criterion in turn; record which exercises flip"),
            ("T2 degeneracy: does any single criterion alone reproduce the "
             "graded index's zero/nonzero partition of the five?"),
            ("T3 strictness lattice: recompute the zero count under (a) "
             "strict H (auxiliary conventions score 0), (b) strict G "
             "(chart-only scores 0, machine-readable required), (c) both; "
             "report the full range of the headline count"),
            ("T4 out-of-sample: score ACPR with the unchanged rubric"),
            ("T5 reproducibility: every criterion score of every arm must "
             "carry a quoted passage verified verbatim (or by regex) in the "
             "PDF text; any unverifiable passage voids the cell and the "
             "headline"),
        ],
        "decision_rule": (
            "OVERTURNED if T5 fails for any cell feeding the headline, or "
            "if the graded nonzero set differs from the set of exercises "
            "whose first-cut confrontation actually computes in 05 (the "
            "index would then be misclassifying at the only points where it "
            "can be checked). WEAKENED if T2 finds the zero/nonzero "
            "partition reproduced by a single criterion (the gate is then "
            "one-dimensional on this sample and the four-factor structure "
            "grades severity but does not gate), or if T3's range moves the "
            "headline count. SURVIVES only if the partition is genuinely "
            "multi-criterion, the range is a point, and T4/T5 pass."),
    },
    "attack_2_mde": {
        "claim_attacked": ("the ECB first-cut confrontation could be read "
                           "as an informativeness verdict when its MDE "
                           "cannot support one"),
        "tests": [
            ("exact critical |rho| at n = 9 computed by full enumeration "
             "and reported beside the estimate"),
            ("the confrontation grid's maximum |rho| compared with the "
             "critical value at its own n"),
            ("the perturbation certificate must hold (>= 95 per cent "
             "ranking stability) for the digitised projection to be used "
             "at all"),
        ],
        "decision_rule": (
            "OVERTURNED (for the demonstration leg) if the certificate "
            "fails or the registers do not join at 9 cells: the index's "
            "nonzero cell for the ECB would then be wrong and the headline "
            "with it. Otherwise the leg is reported as capacity "
            "demonstration with MDE; any |rho| below critical is 'verdict "
            "withheld', and the abstract may not carry a directional "
            "informativeness claim for the ECB leg."),
    },

    "least_favourable_rule": (
        "Standing programme rule applied to the headline: where the "
        "strictness lattice in attack 1 gives a range for the zero count, "
        "the abstract states the range and leads with the least favourable "
        "cut for the claim being made in the sentence where it is quoted."),
    "evaluation_date": "2026-07-24",
}


def main():
    os.makedirs(RESULTS, exist_ok=True)
    out = os.path.join(RESULTS, "index_spec.json")
    with open(out, "w") as fh:
        json.dump(SPEC, fh, indent=2, ensure_ascii=False)
    print("Pre-registration written BEFORE any scoring or confrontation.")
    print("Named headline statistic:")
    print("  " + SPEC["named_headline_statistic"])
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
