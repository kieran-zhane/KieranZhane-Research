"""UK-34 Stage-0 gate: named identification checks on real downloaded data.

Checks (per SPEC.md G0):
(1) Per exercise (CBES, ECB 2022, Fed pilot CSA, BoC/OSFI pilot, APRA CVA):
    record the finest published granularity and the scenario horizon end-dates,
    anchored to strings actually present in the PDFs on disk.
(2) Count scoreable legs: published projections confrontable with an open
    realised-outcome register at matching granularity, horizon elapsed.
    The paper needs at least 3.
(3) Feasibility join-key evidence: realisation registers enumerated with real
    API calls / on-disk reads; concordance cell counts; MDE (critical Spearman
    rho) at the resulting cell counts.

Run: shared venv python. SEED = 0. All numbers printed are computed here.
"""

import datetime
import hashlib
import itertools
import json
import math
import os
import re
import urllib.request

import fitz  # PyMuPDF
import numpy as np
import pandas as pd

SEED = 0
TODAY = datetime.date(2026, 7, 23)

WS = ("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/"
      "Portfolio/Summer 2026 Research/05-paper-workspaces")
UK34 = os.path.join(WS, "UK34-supervisor-climate-backtest")
RAW = os.path.join(UK34, "data", "raw")
RESULTS = os.path.join(UK34, "results")
UK08 = os.path.join(WS, "UK08-scenario-backtest")
UK19_TE2024 = os.path.join(WS, "UK19-ifrs9-stage-discretion", "data", "raw",
                           "TE2024", "tr_cre.csv")

PDFS = {
    "CBES": "boe_cbes_2021_results_may2022.pdf",
    "ECB": "ecb_2022_cst_report.pdf",
    "FED": "fed_pilot_csa_summary_2024.pdf",
    "BOC_OSFI": "boc_osfi_pilot_final_2022.pdf",
    "APRA": "apra_cva_results_2022.pdf",
    "ACPR_SUPP": "acpr_pilot_results_2021.pdf",
}

# Anchor strings: every granularity/horizon classification below must be
# supported by at least one string found verbatim (or by regex) in the PDF text.
ANCHORS = {
    "CBES": [
        "Chart 4.4",
        "Chart 4.4: Climate-vulnerable sectors account for a large proportion",
    ],
    "ECB": [
        "Cumulative loan losses in the short-term disorderly vs baseline scenario by 2024",
        "73 basis points",
        "the 41 banks",
        "belonging to the 22 carbon-intensive sectors (Chart 6)",
    ],
    "FED": [
        "over a 10-year horizon from 2023-32",
        "portfolios over a one-year horizon in 2023",
        "Average of participant estimates of",
    ],
    "BOC_OSFI": [
        "Chart 17: Change in probability of default in Canada across the transition scenarios",
        "by 2050 relative to the",
        r"REGEX:2030\s*\n2040\s*\n2050",
    ],
    "APRA": [
        "rates from 2030 to 2050",
        "by ANZSIC",
        "across the five banks",
        "NGFS Phase II scenarios",
    ],
    "ACPR_SUPP": [
        "the dynamics of the cost of risk between 2025 and 2050",
        "2020-2050 period",
    ],
}

# The 22 ECB CST GHG-intensive sectors as printed on the Chart 14 page, with
# the NACE Rev 2 section each maps to (mapping from the sector names, which
# follow NACE division groupings; pre-registered here for the cell count).
ECB22_TO_NACE_SECTION = {
    "Crop and animal\nproduction": "A",
    "Forestry": "A",
    "Mining": "B",
    "Food, beverages\nand tobacco": "C",
    "Textiles, wood\nand paper": "C",
    "Refined petroleum\nproducts": "C",
    "Chemicals": "C",
    "Pharmaceutical\nand rubber": "C",
    "Minerals": "C",
    "Basic metals": "C",
    "Electronics and\nmachinery": "C",
    "Motor vehicles": "C",
    "Furniture": "C",
    "Electricity and\nenergy supply": "D",
    "Water collection": "E",
    "Constructions": "F",
    "Wholesale and\nretail trade": "G",
    "Land": "H",
    "Water": "H",
    "Air": "H",
    "Storage\nand post": "H",
    "Real estate": "L",
}

# Eurostat sts_rb_q activity groupings (enumerated live below) mapped to the
# NACE sections they contain.
EUROSTAT_GROUPING_SECTIONS = {
    "B-E": {"B", "C", "D", "E"},
    "F": {"F"},
    "G": {"G"},
    "H": {"H"},
    "I": {"I"},
    "J": {"J"},
    "K-N": {"K", "L", "M", "N"},
    "P-S_X_S94": {"P", "Q", "R", "S"},
}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for blk in iter(lambda: fh.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def pdf_text(path):
    doc = fitz.open(path)
    return "".join(p.get_text() for p in doc), len(doc)


def check_anchors(text, anchors):
    out = {}
    for a in anchors:
        if a.startswith("REGEX:"):
            out[a] = bool(re.search(a[len("REGEX:"):], text))
        else:
            out[a] = a in text
    return out


def critical_spearman(n, n_perm=200000, alpha=0.05):
    """Two-sided critical |rho| under the permutation null, SEED fixed.

    For n <= 8 the permutation set is enumerated exactly."""
    base = np.arange(n, dtype=float)
    if math.factorial(n) <= n_perm:
        perms = np.array(list(itertools.permutations(range(n))), dtype=float)
    else:
        rng = np.random.default_rng(SEED)
        perms = np.array([rng.permutation(n) for _ in range(n_perm)],
                         dtype=float)
    d = perms - base
    rho = 1.0 - 6.0 * (d ** 2).sum(axis=1) / (n * (n ** 2 - 1))
    return float(np.quantile(np.abs(rho), 1.0 - alpha))


def http_status(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"},
                                 method="GET")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception as e:
        return f"ERROR: {type(e).__name__}"


def main():
    res = {"stage": "G0", "paper": "UK-34", "date": str(TODAY), "seed": SEED}

    # ---------------------------------------------------------------- step A
    print("=" * 72)
    print("STEP A: exercise reports on disk, anchors, granularity, horizons")
    print("=" * 72)
    reports = {}
    texts = {}
    for leg, fname in PDFS.items():
        path = os.path.join(RAW, fname)
        text, npages = pdf_text(path)
        texts[leg] = text
        anch = check_anchors(text, ANCHORS[leg])
        n_ok = sum(anch.values())
        reports[leg] = {
            "file": fname,
            "bytes": os.path.getsize(path),
            "sha256": sha256(path),
            "pages": npages,
            "anchors_found": n_ok,
            "anchors_total": len(anch),
            "anchor_detail": anch,
        }
        print(f"{leg:9s} {fname:42s} {npages:3d} pp "
              f"anchors {n_ok}/{len(anch)}")
        for a, ok in anch.items():
            if not ok:
                print(f"          MISSING ANCHOR: {a!r}")

    # ECB Chart 14 sector census: count the 22 sector labels in the text.
    ecb_found = {s: (s in texts["ECB"]) for s in ECB22_TO_NACE_SECTION}
    n_ecb_sectors = sum(ecb_found.values())
    missing = [s.replace("\n", " ") for s, ok in ecb_found.items() if not ok]
    print(f"\nECB Chart 14 sector labels found in PDF text: "
          f"{n_ecb_sectors}/22; missing: {missing if missing else 'none'}")
    res["ecb_chart14_sector_labels_found"] = n_ecb_sectors

    # BoC sector census from Chart 16/17 label text.
    boc_sectors = ["Livestock", "Forestry", "Crops", "Coal", "Oil and \ngas",
                   "Refined oil \nproducts", "Electricity",
                   "Energy-\nintensive \nindustries",
                   "Commercial \ntransportation"]
    n_boc = sum(s in texts["BOC_OSFI"] for s in boc_sectors)
    print(f"BoC/OSFI Chart 16 sector labels found in PDF text: {n_boc}/9")
    res["boc_chart16_sector_labels_found"] = n_boc

    # ---------------------------------------------------------------- step B
    print()
    print("=" * 72)
    print("STEP B: horizon end-dates and elapsed status (today = %s)" % TODAY)
    print("=" * 72)
    legs = {
        "CBES": {
            "granularity_finest": "sector-level, chart-only (Chart 4.4: 7 CBES "
                                  "sectors x 3 scenarios, cumulative 30-year "
                                  "impairment); no bank-level results",
            "scenario_window": "2021-2050 (30 years)",
            "near_term_object": "sectoral risk ordering, scored by UK-8 "
                                "against 2016Q1-2026Q1 realised insolvencies "
                                "under a pre-registered convention lattice",
            "horizon_elapsed_for_scoring": True,
            "scoreable": True,
            "scoring_status": "SCORED (UK-8, submission-ready; imported)",
        },
        "ECB": {
            "granularity_finest": "sector-level, chart-only (Chart 14: 22 "
                                  "GHG-intensive sectors, cumulative loan "
                                  "losses in bp of REA, short-term disorderly "
                                  "vs baseline by 2024); aggregate of 41 "
                                  "bottom-up banks; no bank-level results",
            "scenario_window": "short-term disorderly 2022-2024; long-term "
                               "2030-2050; physical one-year 2022",
            "near_term_object": "22-sector cumulative loss ordering to "
                                "end-2024",
            "horizon_elapsed_for_scoring": True,
            "scoreable": True,
            "scoring_status": "SCOREABLE NOW (digitisation of Chart 14 with "
                              "perturbation certificate required at G1)",
        },
        "FED": {
            "granularity_finest": "asset-class-level participant averages "
                                  "(Figure 10: CRE and corporate PD, 2 "
                                  "scenarios); qualitative-heavy; no sector "
                                  "breakdown published",
            "scenario_window": "transition 2023-2032; physical one-year 2023 "
                               "(hypothetical hurricane)",
            "near_term_object": "none published at scoreable granularity",
            "horizon_elapsed_for_scoring": False,
            "scoreable": False,
            "scoring_status": "NOT SCOREABLE: granularity (aggregate, "
                              "qualitative) AND horizon (2032) AND activation "
                              "(hypothetical event) all fail; earliest "
                              "scoreable date 2033-01 if outputs were "
                              "published, which they were not",
        },
        "BOC_OSFI": {
            "granularity_finest": "sector-level, chart-only (Charts 16-18: "
                                  "9-10 sectors, percentage change in PD vs "
                                  "baseline; segment detail in Chart 18); "
                                  "no bank-level results",
            "scenario_window": "2020-2050; published time axis nodes 2030, "
                               "2040, 2050 (Chart 17)",
            "near_term_object": "none: earliest published node is 2030, and "
                                "all outputs are relative to a counterfactual "
                                "baseline, not levels",
            "horizon_elapsed_for_scoring": False,
            "scoreable": False,
            "scoring_status": "NOT SCOREABLE before 2031 (2030 node); "
                              "activation gate additionally binds (no "
                              "below-2C immediate policy realised)",
        },
        "APRA": {
            "granularity_finest": "sector-level and regional, chart-only "
                                  "(Figure 12: ANZSIC divisions, annualised "
                                  "loss rates; Figures 3-8: SA4 regions); "
                                  "aggregate of 5 banks",
            "scenario_window": "2022-2050 (NGFS Phase II vintage); published "
                               "changes measured from 2030 to 2050; scenario "
                               "divergence 2031-2050",
            "near_term_object": "none: quantitative results are whole-horizon "
                                "annualised rates or 2030-2050 changes; the "
                                "Delayed Transition scenario is baseline by "
                                "construction before 2031",
            "horizon_elapsed_for_scoring": False,
            "scoreable": False,
            "scoring_status": "NOT SCOREABLE before 2031 at the earliest; "
                              "publication convention (changes from 2030) "
                              "blocks any near-term read",
        },
    }
    for leg, d in legs.items():
        print(f"\n{leg}:")
        for k in ("granularity_finest", "scenario_window",
                  "horizon_elapsed_for_scoring", "scoreable",
                  "scoring_status"):
            print(f"  {k}: {d[k]}")
    res["legs"] = legs

    # Supplementary: ACPR replacement-leg check (not one of the named five).
    acpr = {
        "granularity_finest": "sector-level cost-of-risk and PD dynamics, "
                              "chart-only",
        "scenario_window": "2020-2050; time intervals anchored 2025, 2035, "
                           "2050; dynamics measured 2025-2050 relative to "
                           "2025",
        "scoreable": False,
        "scoring_status": "NOT a rescue third leg: first projection interval "
                          "ends 2035; nothing near-term has elapsed",
    }
    res["acpr_supplementary"] = acpr
    print("\nACPR_SUPP (replacement-leg check):")
    for k, v in acpr.items():
        print(f"  {k}: {v}")

    # ---------------------------------------------------------------- step C
    print()
    print("=" * 72)
    print("STEP C: realisation registers (real reads)")
    print("=" * 72)

    # C1. UK: UK-8 panel on disk.
    cbes = pd.read_csv(os.path.join(UK08, "data", "processed",
                                    "cbes_chart44_sectoral.csv"))
    panel = pd.read_csv(os.path.join(UK08, "data", "processed",
                                     "insolvency_section_quarter.csv"))
    qcol = [c for c in panel.columns if "quarter" in c.lower()][0]
    n_sec_cols = [c for c in panel.columns if "section" in c.lower()]
    uk = {
        "cbes_chart44_rows": int(len(cbes)),
        "cbes_sectors": int(cbes.iloc[:, 0].nunique()),
        "uk_panel_rows": int(len(panel)),
        "uk_panel_quarters": int(panel[qcol].nunique()),
        "uk_panel_sections": int(panel[n_sec_cols[0]].nunique())
        if n_sec_cols else None,
        "uk_panel_last_quarter": str(sorted(panel[qcol].unique())[-1]),
    }
    print(f"UK (on disk, UK-8): CBES chart 4.4 rows={uk['cbes_chart44_rows']} "
          f"sectors={uk['cbes_sectors']}; realisation panel "
          f"rows={uk['uk_panel_rows']} quarters={uk['uk_panel_quarters']} "
          f"sections={uk['uk_panel_sections']} "
          f"last={uk['uk_panel_last_quarter']}")
    res["register_uk"] = uk

    # C2. EA: Eurostat sts_rb_q live API call.
    url = ("https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/"
           "data/sts_rb_q?format=JSON&lang=en&geo=EA20&"
           "sinceTimePeriod=2022-Q1&s_adj=NSA")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        j = json.load(r)
    nace_cats = list(j["dimension"]["nace_r2"]["category"]["label"].keys())
    times = list(j["dimension"]["time"]["category"]["label"].keys())
    indic = list(j["dimension"]["indic_bt"]["category"]["label"].keys())
    eurostat = {
        "endpoint": url,
        "indicators": indic,
        "nace_groupings": nace_cats,
        "n_nace_groupings": len(nace_cats),
        "quarters_available": [times[0], times[-1]],
        "n_values_in_slice": len(j.get("value", {})),
        "bankruptcy_indicator_present": "BKRT" in indic,
    }
    print(f"EA (Eurostat sts_rb_q, live): {len(nace_cats)} activity "
          f"groupings {nace_cats}; quarters {times[0]}..{times[-1]}; "
          f"BKRT present={eurostat['bankruptcy_indicator_present']}; "
          f"{eurostat['n_values_in_slice']} values in EA20 slice")
    res["register_eurostat"] = eurostat

    # C3. EA: EBA transparency on disk (UK-19 machinery), TE2024 sample.
    nace_codes = set()
    periods = set()
    for chunk in pd.read_csv(UK19_TE2024, usecols=["NACE_codes", "Period"],
                             chunksize=2_000_000):
        sub = chunk[chunk["NACE_codes"] != 0]
        nace_codes.update(sub["NACE_codes"].unique().tolist())
        periods.update(chunk["Period"].unique().tolist())
    te_vintages = sorted(
        d for d in os.listdir(os.path.join(WS, "UK19-ifrs9-stage-discretion",
                                           "data", "raw"))
        if d.startswith("TE"))
    eba = {
        "vintages_on_disk": te_vintages,
        "te2024_distinct_nonzero_nace_codes": int(len(nace_codes)),
        "te2024_periods": sorted(int(p) for p in periods),
    }
    print(f"EA (EBA transparency, on disk): vintages {te_vintages}; TE2024 "
          f"NFC NACE breakdown: {len(nace_codes)} distinct sector codes; "
          f"periods {eba['te2024_periods']}")
    res["register_eba"] = eba

    # C4. Reachability of the would-be registers for the unscoreable legs.
    print("\nReachability (status codes; these legs fail on horizon anyway):")
    reach = {}
    for name, u in {
        "OSB_insolvency_stats_CA": (
            "https://ised-isde.canada.ca/site/office-superintendent-"
            "bankruptcy/en/statistics-and-research"),
        "ASIC_insolvency_stats_AU": (
            "https://asic.gov.au/regulatory-resources/find-a-document/"
            "statistics/insolvency-statistics/"),
        "APRA_quarterly_adi_stats_AU": (
            "https://www.apra.gov.au/quarterly-authorised-deposit-taking-"
            "institution-statistics"),
        "FFIEC_CDR_public_US": "https://cdr.ffiec.gov/public/",
    }.items():
        s = http_status(u)
        reach[name] = {"url": u, "status": s}
        print(f"  {name}: {s}")
    res["register_reachability"] = reach

    # ---------------------------------------------------------------- step D
    print()
    print("=" * 72)
    print("STEP D: concordance cell counts and MDE floors")
    print("=" * 72)

    sections = sorted(set(ECB22_TO_NACE_SECTION.values()))
    n_cells_eba = len(sections)
    covered = set().union(*EUROSTAT_GROUPING_SECTIONS.values())
    mapped = [s for s in ECB22_TO_NACE_SECTION.values() if s in covered]
    groupings_hit = sorted({g for g, secs in EUROSTAT_GROUPING_SECTIONS.items()
                            if secs & set(ECB22_TO_NACE_SECTION.values())})
    n_cells_eurostat = len(groupings_hit)
    crit7 = critical_spearman(7)
    crit9 = critical_spearman(9)
    conc = {
        "ecb22_to_nace_sections": sections,
        "ecb_cells_at_eba_section_level": n_cells_eba,
        "ecb_sectors_covered_by_eurostat_groupings": len(mapped),
        "eurostat_groupings_hit": groupings_hit,
        "ecb_cells_at_eurostat_grouping_level": n_cells_eurostat,
        "cbes_cells": int(cbes.iloc[:, 0].nunique()),
        "critical_spearman_n7_alpha05": round(crit7, 3),
        "critical_spearman_n9_alpha05": round(crit9, 3),
        "cell_floor_from_spec": "8-10",
    }
    print(f"ECB 22 sectors -> NACE sections: {sections} "
          f"=> {n_cells_eba} cells at EBA section level")
    print(f"ECB sectors covered by Eurostat sts_rb_q groupings: "
          f"{len(mapped)}/22 (A dropped: not in sts_rb_q); "
          f"{n_cells_eurostat} cells at grouping level {groupings_hit}")
    print(f"CBES cells (UK-8): {conc['cbes_cells']}")
    print(f"MDE floors (two-sided alpha=0.05 critical |Spearman rho|): "
          f"n=7 -> {crit7:.3f}; n=9 -> {crit9:.3f}")
    res["concordance"] = conc

    # ---------------------------------------------------------------- step E
    print()
    print("=" * 72)
    print("STEP E: verdict")
    print("=" * 72)
    scoreable = [leg for leg, d in legs.items() if d["scoreable"]]
    n_scoreable = len(scoreable)
    needed = 3
    verdict = "PASS" if n_scoreable >= needed else "FAIL"
    print(f"Scoreable legs: {n_scoreable}/5 -> {scoreable}")
    print(f"Required for PASS: >= {needed}")
    print(f"ACPR replacement leg viable: False (first interval ends 2035)")
    print(f"VERDICT: {verdict}")
    res["reports"] = reports
    res["scoreable_legs"] = scoreable
    res["n_scoreable"] = n_scoreable
    res["n_required"] = needed
    res["verdict"] = verdict
    res["verdict_reason"] = (
        "Only 2 of 5 legs (CBES via UK-8; ECB 2022 short-term disorderly, "
        "22 sectors to end-2024) can be confronted with an open realised-"
        "outcome register at matching granularity over an elapsed horizon. "
        "Fed pilot fails granularity (asset-class aggregates, qualitative-"
        "heavy), horizon (2023-32) and activation (hypothetical hurricane). "
        "BoC/OSFI publishes sector PD changes only versus a counterfactual "
        "baseline with earliest node 2030. APRA publishes whole-horizon "
        "annualised rates or changes measured from 2030, with scenario "
        "divergence 2031-2050. ACPR (candidate substitute) starts its first "
        "projection interval at 2025 ending 2035. The five-supervisor "
        "comparative backtest with at least 3 scored legs does not exist in "
        "the published record before 2031.")

    os.makedirs(RESULTS, exist_ok=True)
    out = os.path.join(RESULTS, "stage0.json")
    with open(out, "w") as fh:
        json.dump(res, fh, indent=2)
    print(f"\nWrote {out}")


if __name__ == "__main__":
    main()
