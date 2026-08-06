"""UK-34 v2 shared object: the arm table (register TASK THREE, shared object).

One row per published projection arm across the six PDFs. The ROW SET is
derived, never typed: rows are the caption objects the documents themselves
print. Rules, fixed before the table was inspected:

R1 ROWS. Every caption matching (Chart|Figure|Table) <number> in the E1 text,
   deduplicated by (kind, number) per document. A caption is a PROJECTION ARM
   if its window (caption start, +450 chars) contains at least one
   projection-output token and at least one numeric token.
R2 RESOLUTION from caption-window vocabulary, precedence bank > sector >
   region > portfolio > aggregate. Rank: bank 0, sector 1, region 1,
   portfolio 2, aggregate 3.
R3 NODE YEARS, geometry first: (a) chart year-axis rows in the arm's page
   region, defined as >= 3 distinct 4-digit years in 2019-2060 sharing a
   y-centre within 1 pt, assigned to the nearest preceding caption on the
   page; else (b) calendar years inside horizon phrases in the caption window
   ("by YYYY", "from YYYY to YYYY", "YYYY-YYYY", "YYYY-YY", "in YYYY",
   "from YYYY"); else (c) None. If node years exist and the window carries a
   cumulative/annualised-over-horizon marker, earliest = max(node years),
   else earliest = min(node years); window_end = max(node years).
R4 level_anchored = no counterfactual-relative marker in the window.
R5 machine_readable = False for every row (A3 is the test of that).
R6 conditional_on_hypothetical_event = "hurricane" or "hypothetical" in window.
R7 verbatim_anchor_string = the caption's first 100 characters, re-confirmed
   by extractor E2 (independent assembly and normalisation). Rows failing
   confirmation are excluded from every attack verdict.

Note recorded before running: an arm whose horizon is published only in
relative years ("thirty year", "10-year horizon") has NO calendar node and
gets earliest = None. That is a property of the publication, not a coding gap.
"""

import collections
import os
import re

import pandas as pd

import lib

CAP = re.compile(r"\b(Chart|Figure|Table)\s+([A-Z]?\.?\d+(?:\.\d+)?[a-z]?)[:. ]")
YEAR = re.compile(r"^(20[1-6]\d)$")
NUMTOK = re.compile(r"\d")

OUT_VOCAB = ["loss rate", "losses", "probability of default", " pd ",
             "impairment", "net income", "cost of risk", "market value",
             "valuation", "credit rating impact", "basis points",
             "loan losses", "default"]
RES_VOCAB = [
    ("bank", ["by bank", "individual bank", "per bank", "by participant",
              "participant-level", "by institution", "across the banks"]),
    ("sector", ["sector", "anzsic division", "nace", "industry", "industries",
                "by division", "sectoral"]),
    ("region", ["sa4", "by region", "postcode", "regional", "by area",
                "flood region"]),
    ("portfolio", ["portfolio", "commercial real estate", "residential",
                   "corporate loans", "asset class", "cre", "rre",
                   "mortgage", "business lending", "invested assets"]),
]
RES_RANK = {"bank": 0, "sector": 1, "region": 1, "portfolio": 2,
            "aggregate": 3}
REL_MARK = ["relative to baseline", "relative to the baseline",
            "versus baseline", "vs baseline", "vs. baseline",
            "compared with the baseline", "compared to baseline",
            "deviation from baseline", "change in probability of default",
            "change in global sectoral net income", "change in components",
            "change in sectoral net income", "increase in loss rates",
            "vs baseline scenario", "compared with the baseline scenario",
            "difference between", "minus year 0", "changes in impairment"]
CUM_MARK = ["cumulative", "cumulated", "accumulated", "total losses",
            "annualised", "annualized", "over the scenario horizon", "by 20"]
HORIZ = [re.compile(r"by (20[1-6]\d)"),
         re.compile(r"from (20[1-6]\d) to (20[1-6]\d)"),
         re.compile(r"(20[1-6]\d)\s*[-–]\s*(20[1-6]\d)"),
         re.compile(r"(20[1-6]\d)\s*[-–]\s*(\d\d)\b"),
         re.compile(r"\bin (20[1-6]\d)"),
         re.compile(r"\bfrom (20[1-6]\d)")]


def _axis_rows(page):
    import fitz  # noqa: F401
    rows = collections.defaultdict(set)
    ypos = {}
    for w in page.get_text("words"):
        t = w[4].strip()
        if YEAR.match(t):
            y = round((w[1] + w[3]) / 2.0, 0)
            rows[y].add(int(t))
            ypos[y] = y
    return {y: sorted(v) for y, v in rows.items() if len(v) >= 3}


def build():
    import fitz
    rows = []
    for ex, fn in lib.PDFS.items():
        path = os.path.join(lib.RAW, fn)
        pages1 = lib.extract_E1(path)
        pages2 = lib.extract_E2(path)
        doc = fitz.open(path)
        seen = set()
        for pi, ptxt in enumerate(pages1):
            axes = _axis_rows(doc[pi])
            caps = [(m.start(), m.group(1), m.group(2))
                    for m in CAP.finditer(ptxt)]
            for ci, (pos, kind, num) in enumerate(caps):
                key = (kind, num)
                if key in seen:
                    continue
                seen.add(key)
                win = ptxt[pos:pos + 450]
                wl = " " + win.lower() + " "
                if not any(v in wl for v in OUT_VOCAB):
                    continue
                if not NUMTOK.search(win):
                    continue
                res = "aggregate"
                for name, vocab in RES_VOCAB:
                    if any(v in wl for v in vocab):
                        res = name
                        break
                yrs = set()
                src = None
                if axes and ci == len(caps) - 1:
                    for v in axes.values():
                        yrs |= set(v)
                    src = "chart_year_axis"
                elif axes and ci == 0 and len(caps) == 1:
                    for v in axes.values():
                        yrs |= set(v)
                    src = "chart_year_axis"
                if not yrs:
                    for rx in HORIZ:
                        for m in rx.finditer(win):
                            for g in m.groups():
                                if g is None:
                                    continue
                                gi = int(g)
                                if gi < 100:
                                    gi += 2000
                                if 2019 <= gi <= 2060:
                                    yrs.add(gi)
                    if yrs:
                        src = "caption_horizon_phrase"
                cum = any(c in wl for c in CUM_MARK)
                if yrs:
                    earliest = max(yrs) if cum else min(yrs)
                    wend = max(yrs)
                else:
                    earliest = wend = None
                    src = "none_published"
                anchor = re.sub(r"\s+", " ", ptxt[pos:pos + 100]).strip()
                rows.append({
                    "exercise_id": ex,
                    "arm_id": f"{ex}:{kind} {num}",
                    "resolution_level": res,
                    "resolution_rank": RES_RANK[res],
                    "earliest_numeric_node_year": earliest,
                    "window_end_year": wend,
                    "node_year_source": src,
                    "level_anchored": not any(r in wl for r in REL_MARK),
                    "machine_readable": False,
                    "conditional_on_hypothetical_event":
                        ("hurricane" in wl or "hypothetical" in wl),
                    "source_page": pi,
                    "verbatim_anchor_string": anchor,
                    "anchor_confirmed_E2": lib.anchor_confirmed(anchor,
                                                                pages2),
                })
        doc.close()
    return pd.DataFrame(rows)


if __name__ == "__main__":
    df = build()
    out = os.path.join(lib.PROC, "arm_table.csv")
    df.to_csv(out, index=False)
    print(f"rows {len(df)}; confirmed by E2 {int(df.anchor_confirmed_E2.sum())}")
    print(df.groupby(["exercise_id", "resolution_level"])
          ["earliest_numeric_node_year"].agg(["count", "min"]))
    print(df[df.exercise_id.isin(lib.FIVE)]
          [["arm_id", "resolution_level", "earliest_numeric_node_year",
            "window_end_year", "level_anchored", "node_year_source",
            "anchor_confirmed_E2"]].to_string(index=False))
    print(f"wrote {out}")
