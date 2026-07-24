"""UK-34 G2 step 2: score the five exercises (and ACPR out-of-sample) on the
pre-registered rubric, every cell anchored to a quoted passage verified
verbatim (or by regex) in the PDF text on disk.

Reads results/index_spec.json (written by 01, before this script) and the six
PDFs under data/raw/. Writes results/scoring.json.

Every criterion score below carries `passage`, verified present in the
extracted text; the run aborts loudly if any passage is missing (attack 1 T5:
an unverifiable passage voids the cell and the headline).
"""

import json
import math
import os
import re

import fitz  # PyMuPDF

WS = ("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/"
      "Portfolio/Summer 2026 Research/05-paper-workspaces")
UK34 = os.path.join(WS, "UK34-supervisor-climate-backtest")
RAW = os.path.join(UK34, "data", "raw")
RESULTS = os.path.join(UK34, "results")

PDFS = {
    "CBES": "boe_cbes_2021_results_may2022.pdf",
    "ECB": "ecb_2022_cst_report.pdf",
    "FED": "fed_pilot_csa_summary_2024.pdf",
    "BOC_OSFI": "boc_osfi_pilot_final_2022.pdf",
    "APRA": "apra_cva_results_2022.pdf",
    "ACPR": "acpr_pilot_results_2021.pdf",
}

# ---------------------------------------------------------------------------
# Scores with evidence. Grading levels applied are those of index_spec.json.
# Passage strings are matched after whitespace normalisation (the PDFs break
# lines inside sentences); "REGEX:" prefixed entries are matched as regex on
# the raw text.
# ---------------------------------------------------------------------------
SCORING = {
    "CBES": {
        "arm": "sectoral cumulative 30-year impairment (Chart 4.4)",
        "G": {"score": 0.5, "passage": (
            "Chart 4.4: Climate-vulnerable sectors account for a large "
            "proportion"),
            "reading": ("7-sector x 3-scenario numeric cross-section "
                        "published chart-only; no machine-readable annex "
                        "(UK-8 digitised it with a certificate)")},
        "H": {"score": 0.5, "passage": (
            "Each scenario is assumed to take place over a period of 30 "
            "years."),
            "reading": ("no elapsed node: the only published sectoral "
                        "quantity is the 30-year cumulative object "
                        "(2021-2050); confrontable now only under UK-8's "
                        "pre-registered ordinal-stability convention; the "
                        "strict reading scores 0")},
        "C": {"score": 1.0, "passage": (
            "were projected by banks to have cumulative impairment rates "
            "of 35%, more than twice the aggregate projected impairment "
            "rate on corporate portfolios"),
            "reading": ("sectoral impairment quantities are published as "
                        "rates and changes from the scenario's observed "
                        "start, not versus an unpublished counterfactual "
                        "path (the counterfactual-relative presentation in "
                        "Chart 4.3 is portfolio-level, not the scored arm)")},
        "R": {"score": 1.0, "passage": None,
              "reading": ("Insolvency Service record-level register by SIC "
                          "on disk in UK-8 (902-row section x quarter "
                          "panel); register existence is a fact of this "
                          "programme's holdings, not of the CBES text")},
    },
    "ECB": {
        "arm": "short-term disorderly sectoral losses by 2024 (Chart 14)",
        "G": {"score": 0.5, "passage": (
            "Cumulative loan losses in the short-term disorderly vs "
            "baseline scenario by 2024"),
            "reading": ("22-sector numeric cross-section, chart-only (no "
                        "machine-readable annex of Chart 14); digitised in "
                        "03 with a perturbation certificate")},
        "H": {"score": 1.0, "passage": (
            "banks show an increase in cumulated impairments of around 73 "
            "basis points compared with the baseline over the scenario "
            "horizon"),
            "reading": ("the short-term disorderly scenario runs 2022-2024 "
                        "(Chart 13 axis 2022/2023/2024); end-2024 has "
                        "elapsed")},
        "C": {"score": 0.5, "passage": (
            "Losses from 22 GHG-intensive sectors increase significantly "
            "in a short-term disorderly transition scenario"),
            "reading": ("the chart is titled 'short-term disorderly vs "
                        "baseline' and the text mixes level language "
                        "('cumulated loan losses of more than 200 basis "
                        "points') with increase language; whether bars are "
                        "levels or excesses over the model baseline is not "
                        "stated on the chart, so the confrontation survives "
                        "only ordinally")},
        "R": {"score": 1.0, "passage": None,
              "reading": ("EBA transparency NACE template on disk (UK-19) "
                          "and Eurostat sts_rb_q live; both verified at "
                          "Stage-0 and built in 04")},
    },
    "FED": {
        "arm": "transition module PD paths 2023-32 (Figure 10)",
        "G": {"score": 0.0, "passage": (
            "Figure 10. Average of participant estimates of probability of "
            "default in the transition risk module"),
            "reading": ("participant-average PD for 2 portfolios (CRE, "
                        "corporate) x 2 scenarios: a 2-cell cross-section, "
                        "below the 5-cell floor at which a rank test can "
                        "ever reject; no sector breakdown anywhere in the "
                        "publication")},
        "H": {"score": 0.0, "passage": (
            "on corporate and CRE loan portfolios over a 10-year horizon "
            "from 2023-32"),
            "reading": "window ends 2032; nothing has elapsed"},
        "C": {"score": 1.0, "passage": (
            "The Federal Reserve did not independently estimate the impact "
            "on risk parameters. All reported results are based on "
            "estimates provided by participants."),
            "reading": ("Figure 10 shows PD levels under named NGFS "
                        "pathways; level-anchored, though scenario-"
                        "conditional; the binding failures are G and H")},
        "R": {"score": 1.0, "passage": None,
              "reading": ("FFIEC CDR call-report aggregates by loan class "
                          "(HTTP 200 at Stage-0) match the published "
                          "asset-class resolution")},
        "second_arm": {
            "name": "physical module one-year 2023 hypothetical shock",
            "C": {"score": 0.0, "passage": (
                "The physical risk module focused on estimating the effect "
                "of common and idiosyncratic shocks of varying levels of "
                "severity on residential real estate (RRE) and commercial "
                "real estate (CRE) loan portfolios over a one-year horizon "
                "in 2023"),
                "reading": ("conditional on a hypothetical severe hurricane "
                            "(common shock) that did not occur: "
                            "counterfactual event, unscoreable")},
        },
    },
    "BOC_OSFI": {
        "arm": "sectoral PD change vs baseline, nodes 2030/2040/2050",
        "G": {"score": 0.5, "passage": (
            "the exposure-weighted average percentage change in PD for "
            "each sector (by 2050 relative to the baseline) projected by "
            "the estimated credit model"),
            "reading": ("9-10 sector numeric cross-section, chart-only "
                        "(Charts 16-18)")},
        "H": {"score": 0.0, "passage": "REGEX:2030\\s*\\n2040\\s*\\n2050",
              "reading": ("the published time axis starts at 2030 (Chart "
                          "17 nodes 2030/2040/2050); nothing has elapsed")},
        "C": {"score": 0.0, "passage": (
            "baseline (2019 policies)"),
            "reading": ("all credit outputs are percentage changes in PD "
                        "relative to the 2019-policies counterfactual "
                        "baseline; baseline PD levels are not published, so "
                        "no realised quantity can be arithmetically "
                        "confronted without reconstructing the baseline")},
        "R": {"score": 1.0, "passage": None,
              "reading": ("OSB insolvency statistics by NAICS reachable "
                          "(HTTP 200 at Stage-0)")},
    },
    "APRA": {
        "arm": "ANZSIC-division lending loss rates, changes 2030 to 2050",
        "G": {"score": 0.5, "passage": (
            "Aggregate increases in lending losses under the Delayed "
            "Transition Scenario arose predominantly from the mining, "
            "manufacturing, and transport sectors (Figure 12)"),
            "reading": ("ANZSIC-division cross-section, chart-only "
                        "(Figure 12); regional SA4 arm also chart-only "
                        "(Figures 3-8)")},
        "H": {"score": 0.0, "passage": (
            "The NGFS model assumes current climate policies until 2030."),
            "reading": ("the Delayed Transition scenario equals current "
                        "policies until 2030 by construction, and published "
                        "quantitative changes are measured from 2030 to "
                        "2050; no near-term object exists")},
        "C": {"score": 1.0, "passage": (
            "increases in loss rates from 2030 to 2050"),
            "reading": ("annualised loss rates and their changes are "
                        "published as levels within scenario, anchored to "
                        "observable units; the binding failure is H")},
        "R": {"score": 0.5, "passage": None,
              "reading": ("ASIC insolvency statistics cover the ANZSIC "
                          "sector arm (HTTP 200); no open bank-loss "
                          "register exists at SA4 resolution, so the "
                          "regional arm is uncovered")},
    },
    # out-of-sample application (attack 1 T4), same rubric
    "ACPR": {
        "arm": "sectoral cost-of-risk dynamics, intervals 2025/2035/2050",
        "G": {"score": 0.5, "passage": (
            "the dynamics of the cost of risk between 2025 and 2050"),
            "reading": "sector cost-of-risk dynamics published chart-only"},
        "H": {"score": 0.0, "passage": (
            "the dynamics of the cost of risk between 2025 and 2050"),
            "reading": ("first projection interval is 2025-2035: nothing "
                        "has elapsed before 2035")},
        "C": {"score": 0.5, "passage": (
            "This cost is 12.2% higher than that observed"),
            "reading": ("dynamics expressed as variations between scenario "
                        "bounds and vs the orderly path; partially "
                        "scenario-relative")},
        "R": {"score": 1.0, "passage": None,
              "reading": ("Banque de France / INSEE insolvency series by "
                          "sector are open; not verified at Stage-0 because "
                          "the leg fails on H regardless")},
    },
}

FIVE = ["CBES", "ECB", "FED", "BOC_OSFI", "APRA"]


def norm(s):
    return re.sub(r"\s+", " ", s)


def wilson(k, n, z=1.959963984540054):
    p = k / n
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return ((c - h) / d, (c + h) / d)


def main():
    with open(os.path.join(RESULTS, "index_spec.json")) as fh:
        spec = json.load(fh)
    print("Rubric loaded from index_spec.json (pre-registered by 01).")

    texts, ntexts = {}, {}
    for leg, fname in PDFS.items():
        doc = fitz.open(os.path.join(RAW, fname))
        texts[leg] = "".join(p.get_text() for p in doc)
        ntexts[leg] = norm(texts[leg])

    # -------------------------------------------------- passage verification
    print("\nPassage verification (attack 1 T5):")
    n_checked = 0
    failures = []
    for leg, cells in SCORING.items():
        for crit in ("G", "H", "C", "R"):
            p = cells[crit]["passage"]
            if p is None:
                continue
            n_checked += 1
            if p.startswith("REGEX:"):
                ok = bool(re.search(p[len("REGEX:"):], texts[leg]))
            else:
                ok = norm(p) in ntexts[leg]
            print(f"  {leg:8s} {crit}: {'FOUND' if ok else 'MISSING'}  {p[:60]!r}")
            if not ok:
                failures.append((leg, crit, p))
        extra = cells.get("second_arm")
        if extra:
            p = extra["C"]["passage"]
            n_checked += 1
            ok = norm(p) in ntexts[leg]
            print(f"  {leg:8s} C(second arm): {'FOUND' if ok else 'MISSING'}")
            if not ok:
                failures.append((leg, "C-second", p))
    if failures:
        raise SystemExit(f"ABORT: {len(failures)} passages unverifiable: "
                         f"{failures}. Attack 1 T5 voids the headline.")
    print(f"  all {n_checked} quoted passages verified in the PDF text")

    # ------------------------------------------------------------- indices
    print("\nGraded scoreability index (product G x H x C x R, best arm):")
    out_scores = {}
    for leg in FIVE + ["ACPR"]:
        cells = SCORING[leg]
        g, h, c, r = (cells[k]["score"] for k in ("G", "H", "C", "R"))
        idx = g * h * c * r
        out_scores[leg] = {
            "arm": cells["arm"],
            "G": g, "H": h, "C": c, "R": r,
            "index": idx,
            "evidence": {k: {kk: vv for kk, vv in cells[k].items()}
                         for k in ("G", "H", "C", "R")},
        }
        if "second_arm" in cells:
            out_scores[leg]["second_arm_note"] = cells["second_arm"]
        tag = " (out-of-sample)" if leg == "ACPR" else ""
        print(f"  {leg:8s} G={g:.1f} H={h:.1f} C={c:.1f} R={r:.1f} "
              f"-> index {idx:.3f}{tag}")

    zero_set = [l for l in FIVE if out_scores[l]["index"] == 0.0]
    nonzero = {l: out_scores[l]["index"] for l in FIVE
               if out_scores[l]["index"] > 0}
    k = len(zero_set)
    lo, hi = wilson(k, 5)
    max_idx = max(out_scores[l]["index"] for l in FIVE)

    print(f"\nHEADLINE (named in 01): {k} of 5 exercises score exactly zero "
          f"({zero_set}); Wilson 95pc on 3/5: [{lo:.3f}, {hi:.3f}]")
    print(f"Nonzero indices: {nonzero}; maximum achieved = {max_idx:.2f} "
          f"of an attainable 1.0")

    res = {
        "stage": "G2 scoring",
        "paper": "UK-34",
        "date": "2026-07-24",
        "rubric_source": "results/index_spec.json (pre-registered)",
        "passages_checked": n_checked,
        "passages_failed": 0,
        "scores": out_scores,
        "headline": {
            "statistic": spec["named_headline_statistic"],
            "zero_count_of_5": k,
            "zero_set": zero_set,
            "wilson_95_on_zero_share": [round(lo, 4), round(hi, 4)],
            "nonzero_indices": nonzero,
            "max_index_achieved": max_idx,
        },
    }
    out = os.path.join(RESULTS, "scoring.json")
    with open(out, "w") as fh:
        json.dump(res, fh, indent=2, ensure_ascii=False)
    print(f"\nWrote {out}")


if __name__ == "__main__":
    main()
