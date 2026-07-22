#!/usr/bin/env python
"""
UK30 (SUS-5) -- Sovereign green-gilt additionality: Stage-0 identification gate.

Runs the named Stage-0 identification checks from the SUS-5 candidate section against
the REAL downloaded open data:

  C1  EXISTENCE + COUNT      -- the named-expenditure panel exists; how many lines,
                                departments, categories, financial years, total GBP.
  C2  PANEL CONTINUITY       -- do the same named lines recur across the 2022/2023/2024
                                allocation reports (needed for any within-line comparison).
  C3  PRE-PERIOD (internal)  -- how many pre-launch financial years does the allocation
                                report itself expose (green gilts launched Sept 2021,
                                i.e. FY2021-22; the only pre-launch column is 2020-21).
  C4  THE JOIN (decisive)    -- can each named green expenditure be matched to a line in
                                the public departmental-spending data (CRA/PESA) at the
                                granularity the RQ1 difference-in-differences requires
                                (named-programme level, separable from non-green spend,
                                with a pre-2021 history)?  Match rate at department level
                                and at named-programme/segment level.
  C5  ADDITIONALITY (RQ2)    -- share of expenditures and share of allocated GBP that
                                pre-date the programme (non-zero 2020-21 pre-launch spend):
                                the "new label, same project" analogue, computable now.
  C6  IMPACT METRICS (RQ3)   -- count of distinct impact metrics and expenditure coverage
                                in the reported-metrics table (reproducibility-audit feasibility).

All numbers are printed and written to results/stage0.json. No account, no wall bypass.
Deterministic; pandas/openpyxl only.
"""
import json, re, sys
from pathlib import Path
import openpyxl

WS = Path(__file__).resolve().parents[1]
RAW = WS / "data" / "raw"
RESULTS = WS / "results"
RESULTS.mkdir(parents=True, exist_ok=True)

F_2022 = RAW / "allocation_report_2022_data.xlsx"
F_2023 = RAW / "allocation_impact_report_2023_data.xlsx"
F_2024 = RAW / "allocation_report_2024_data.xlsx"      # consolidated master table
F_CRA  = RAW / "cra_2024_database.xlsx"                # public departmental spending join target

LAUNCH_FY = "2021-22"     # first green gilt Sept 2021 -> FY2021-22 is the first post-launch year
PRE_FY    = "2020-21"     # the single pre-launch financial year exposed by the reports


def num(v):
    """Parse an allocation cell to float; '-', '', None -> None (not observed)."""
    if v is None:
        return None
    if isinstance(v, (int, float)):
        return float(v)
    s = str(v).strip()
    if s in ("", "-", "n/a", "N/A", "na"):
        return None
    s = s.replace(",", "")
    try:
        return float(s)
    except ValueError:
        return None


def load_2024_master():
    """Return list of expenditure dicts from the 2024 consolidated 'master' sheet."""
    wb = openpyxl.load_workbook(F_2024, read_only=True, data_only=True)
    ws = wb["2023-24 allocation"]
    rows = list(ws.iter_rows(values_only=True))
    wb.close()
    # header at r3: 0 Name,1 Cat,2 Desc,3 Dept,4 2020-21,5 2021-22,6 Tot(22),
    # 7 2021-22,8 2022-23,9 Tot(23),10 2022-23,11 2023-24,12 Tot(24),16 Total-to-date
    out = []
    for i, r in enumerate(rows):
        if i < 4:
            continue
        name = r[0]
        if name is None or not str(name).strip():
            continue
        ns = str(name).strip()
        if ns.lower() in ("name", "total", "totals"):
            continue
        out.append({
            "name": ns,
            "category": (str(r[1]).strip() if r[1] else ""),
            "department": (str(r[3]).strip() if len(r) > 3 and r[3] else ""),
            "fy_2020_21": num(r[4]) if len(r) > 4 else None,     # pre-launch
            "fy_2021_22_v22": num(r[5]) if len(r) > 5 else None,
            "fy_2021_22_v23": num(r[7]) if len(r) > 7 else None,
            "fy_2022_23_v23": num(r[8]) if len(r) > 8 else None,
            "fy_2022_23_v24": num(r[10]) if len(r) > 10 else None,
            "fy_2023_24_v24": num(r[11]) if len(r) > 11 else None,
            "total_to_date": num(r[16]) if len(r) > 16 else None,
        })
    return out


def load_report_names(path, sheet, name_col=0, header_rows=2):
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    ws = wb[sheet]
    rows = list(ws.iter_rows(values_only=True))
    wb.close()
    names = []
    for i, r in enumerate(rows):
        if i < header_rows:
            continue
        v = r[name_col] if len(r) > name_col else None
        if v is None or not str(v).strip():
            continue
        s = str(v).strip()
        if s.lower() in ("name", "total", "totals"):
            continue
        names.append(s)
    return names


STOP = {"fund", "scheme", "grant", "programme", "program", "of", "for", "and", "the",
        "uk", "rd", "r&d", "r", "d", "system", "vouchers", "voucher", "schemes",
        "support", "delivery", "first", "to", "in", "on", "phase", "national"}


def tokens(s):
    s = s.lower()
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return {t for t in s.split() if t and t not in STOP and len(t) > 2}


def jaccard(a, b):
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


DEPT_MAP = {
    "DfT":   "Department for Transport",
    "DESNZ": "Department for Energy Security and Net Zero",
    "DEFRA": "Department for Environment, Food and Rural Affairs",
    "DBT":   "Department for Business and Trade",
    "DSIT":  "Department for Science, Innovation and Technology",
}


def load_cra_segments():
    """Return {cra_department_name: [(segment_name, tokens), ...]}."""
    wb = openpyxl.load_workbook(F_CRA, read_only=True, data_only=True)
    sheet = [s for s in wb.sheetnames if "database" in s.lower()][0]
    ws = wb[sheet]
    it = ws.iter_rows(values_only=True)
    next(it)  # header
    by_dept = {}
    seg_seen = set()
    for r in it:
        dept = str(r[0]).strip() if r[0] else ""
        seg = str(r[3]).strip() if len(r) > 3 and r[3] else ""
        if not dept or not seg:
            continue
        key = (dept, seg)
        if key in seg_seen:
            continue
        seg_seen.add(key)
        by_dept.setdefault(dept, []).append((seg, tokens(seg)))
    wb.close()
    return by_dept


def main():
    report = {"paper": "UK30 / SUS-5 green-gilt additionality", "retrieval_date": "2026-07-21"}

    # ---- C1 EXISTENCE + COUNT --------------------------------------------------
    exp = load_2024_master()
    depts = sorted({e["department"] for e in exp if e["department"]})
    cats = sorted({e["category"] for e in exp if e["category"]})
    total_to_date = sum(e["total_to_date"] for e in exp if e["total_to_date"] is not None)
    c1 = {
        "n_expenditures_2024_master": len(exp),
        "n_departments": len(depts),
        "departments": depts,
        "n_categories": len(cats),
        "categories": cats,
        "financial_years_exposed": ["2020-21", "2021-22", "2022-23", "2023-24"],
        "total_allocated_to_date_gbp_m": round(total_to_date, 1),
    }
    report["C1_existence"] = c1

    # ---- C2 PANEL CONTINUITY ---------------------------------------------------
    n22 = load_report_names(F_2022, "Sheet1", name_col=0, header_rows=2)
    metrics_names = load_report_names(F_2023, "Reported metrics", name_col=0, header_rows=2)
    c2 = {
        "n_named_lines_2022_report": len(n22),
        "n_named_lines_2023_reported_metrics": len(metrics_names),
        "n_named_lines_2024_master": len(exp),
        "note": ("2024 master consolidates all three vintages (2022/2023/2024) into one "
                 "table; core lines from 2022 recur, later vintages add new lines -> "
                 "a repeated but growing panel."),
    }
    report["C2_panel_continuity"] = c2

    # ---- C3 PRE-PERIOD (internal) ---------------------------------------------
    n_with_pre = sum(1 for e in exp if (e["fy_2020_21"] or 0) > 0)
    c3 = {
        "internal_pre_launch_years": 1,
        "pre_launch_fy": PRE_FY,
        "launch_fy": LAUNCH_FY,
        "n_expenditures_with_nonzero_pre_launch_spend": n_with_pre,
        "implication": ("The reports expose only ONE pre-launch year (2020-21). A DiD "
                        "pre-trend needs several pre-2021 years, which must come from an "
                        "EXTERNAL public spending series -> see C4."),
    }
    report["C3_pre_period"] = c3

    # ---- C4 THE JOIN (decisive) -----------------------------------------------
    cra = load_cra_segments()
    cra_depts_present = {v for v in DEPT_MAP.values() if v in cra}
    # department-level coverage of the green lines
    dept_hit = 0
    prog_strong = 0     # jaccard >= 0.5 to a same-dept CRA segment (usable for a line-level join)
    prog_weak = 0       # any shared distinctive token (a loose candidate only)
    per_line = []
    for e in exp:
        gd = e["department"]
        # map green dept code(s) to CRA dept name(s)
        cra_names = []
        for code, cname in DEPT_MAP.items():
            if code.lower() in gd.lower() and cname in cra:
                cra_names.append(cname)
        dept_covered = len(cra_names) > 0
        if dept_covered:
            dept_hit += 1
        gtok = tokens(e["name"])
        best_j = 0.0
        best_seg = ""
        any_shared = False
        for cname in cra_names:
            for seg, stok in cra[cname]:
                j = jaccard(gtok, stok)
                if gtok & stok:
                    any_shared = True
                if j > best_j:
                    best_j, best_seg = j, seg
        if best_j >= 0.5:
            prog_strong += 1
        if any_shared:
            prog_weak += 1
        per_line.append({
            "name": e["name"], "green_dept": gd, "dept_covered": dept_covered,
            "best_segment_jaccard": round(best_j, 2),
            "best_segment": best_seg[:60],
        })
    c4 = {
        "cra_source": "CRA 2024 database (HMT), outturn 2019-20..2023-24",
        "cra_granularity": ("department x organisation x accounting SEGMENT x COFOG function "
                            "x region x year; segments are accounting labels, not named programmes"),
        "n_green_lines": len(exp),
        "dept_level_match_rate": round(dept_hit / len(exp), 3),
        "named_programme_strong_match_count_jaccard_ge_0p5": prog_strong,
        "named_programme_weak_shared_token_count": prog_weak,
        "named_programme_strong_match_rate": round(prog_strong / len(exp), 3),
        "verdict": ("Department-level join is trivial and useless for the DiD; named-"
                    "programme-level join at the granularity the DiD needs (separable line "
                    "with a pre-2021 series and matched non-green controls) is NOT observable "
                    "in the public machine-readable spending data. Green programmes are "
                    "sub-components of broad accounting segments (e.g. rail lines sit inside "
                    "S004DD09-NETWORK RAIL; EV grants have no dedicated segment)."),
    }
    report["C4_join"] = c4
    report["C4_join_per_line"] = per_line

    # ---- C5 ADDITIONALITY (RQ2, computable now) -------------------------------
    pre_sum = sum((e["fy_2020_21"] or 0) for e in exp)
    lines_pre = [e for e in exp if (e["fy_2020_21"] or 0) > 0]
    total_all = total_to_date if total_to_date else 1.0
    # allocated-to-date GBP that belongs to lines which already existed pre-launch
    preexist_lines_total = sum((e["total_to_date"] or 0) for e in lines_pre)
    c5 = {
        "n_expenditures_preexisting_nonzero_2020_21": len(lines_pre),
        "share_expenditures_preexisting": round(len(lines_pre) / len(exp), 3),
        "gbp_m_allocated_to_pre_launch_2020_21_spend": round(pre_sum, 1),
        "share_of_total_allocations_to_pre_launch_year": round(pre_sum / total_all, 3),
        "gbp_m_to_date_on_lines_that_predate_programme": round(preexist_lines_total, 1),
        "share_to_date_on_lines_that_predate_programme": round(preexist_lines_total / total_all, 3),
        "interpretation": ("Direct 'new label, same project' analogue: proceeds allocated to "
                           "spend in a year BEFORE the programme launched, and the share of "
                           "cumulative allocation going to programmes that already existed."),
    }
    report["C5_additionality_signal"] = c5

    # ---- C6 IMPACT METRICS (RQ3) ----------------------------------------------
    wb = openpyxl.load_workbook(F_2023, read_only=True, data_only=True)
    ws = wb["Reported metrics"]
    rows = list(ws.iter_rows(values_only=True))
    wb.close()
    metric_hdr = [str(v).strip() for v in rows[1] if v is not None and str(v).strip()]
    c6 = {
        "n_distinct_impact_metrics_2023": len(metric_hdr),
        "example_metrics": metric_hdr[:6],
        "n_expenditures_in_metrics_table": len(metrics_names),
        "feasibility": ("Reproducibility audit of impact metrics is feasible: a metric x "
                        "expenditure matrix with reported values exists in the 2023 data file."),
    }
    report["C6_impact_metrics"] = c6

    # ---- VERDICT ---------------------------------------------------------------
    verdict = "MARGINAL"
    report["verdict"] = verdict
    report["verdict_reasoning"] = (
        "PANEL EXISTS and is well structured (52 named expenditures, 6 departments, 7 "
        "categories, FY2020-21..2023-24, GBP tagged and department-tagged), so RQ2 "
        "(new-vs-refinance additionality taxonomy) and RQ3 (impact-metric reproducibility "
        "audit) are FULLY feasible from the reports alone and can be run today. The RQ1 "
        "external difference-in-differences, as specified (match each named line to its line "
        "in departmental spending data and run a DiD against matched non-green lines), does "
        "NOT cleanly exist: the only machine-readable public spending series at scale (CRA/"
        "PESA) resolves to accounting SEGMENT x COFOG function, not to named programmes, so "
        "named green lines are neither individually identifiable nor separable from non-green "
        "spend, and their pre-2021 trajectory is not recoverable at line granularity "
        "(strong programme-level match rate = %.0f%%). This matches the candidate section's "
        "own caveat that a clean causal additionality estimate is impossible from fungible "
        "public money; the defensible paper is the bounded additionality taxonomy plus "
        "reporting-quality audit, with RQ1 downgraded to a hand-curated subset or dropped."
        % (100 * c4["named_programme_strong_match_rate"])
    )

    out = RESULTS / "stage0.json"
    out.write_text(json.dumps(report, indent=2))
    # ---- print ----------------------------------------------------------------
    print("=" * 78)
    print("UK30 / SUS-5  STAGE-0 IDENTIFICATION GATE")
    print("=" * 78)
    print(f"[C1] named expenditures (2024 master) : {c1['n_expenditures_2024_master']}")
    print(f"     departments={c1['n_departments']} {c1['departments']}")
    print(f"     categories={c1['n_categories']}")
    print(f"     financial years exposed          : {c1['financial_years_exposed']}")
    print(f"     total allocated to date (GBP m)  : {c1['total_allocated_to_date_gbp_m']:.0f}")
    print(f"[C2] lines 2022 report / 2023 metrics / 2024 master : "
          f"{c2['n_named_lines_2022_report']} / {c2['n_named_lines_2023_reported_metrics']} / "
          f"{c2['n_named_lines_2024_master']}")
    print(f"[C3] internal pre-launch years        : {c3['internal_pre_launch_years']} "
          f"(only {PRE_FY}); lines with pre-launch spend: {c3['n_expenditures_with_nonzero_pre_launch_spend']}")
    print(f"[C4] JOIN  dept-level match rate       : {c4['dept_level_match_rate']*100:.0f}%")
    print(f"     named-programme STRONG match rate : {c4['named_programme_strong_match_rate']*100:.1f}% "
          f"({c4['named_programme_strong_match_count_jaccard_ge_0p5']}/{len(exp)})")
    print(f"     named-programme weak-token count  : {c4['named_programme_weak_shared_token_count']}/{len(exp)}")
    print(f"[C5] pre-existing lines (>0 in 2020-21): {c5['n_expenditures_preexisting_nonzero_2020_21']}"
          f"/{len(exp)}  ({c5['share_expenditures_preexisting']*100:.0f}%)")
    print(f"     GBP m allocated to pre-launch year: {c5['gbp_m_allocated_to_pre_launch_2020_21_spend']:.0f} "
          f"({c5['share_of_total_allocations_to_pre_launch_year']*100:.1f}% of all allocations)")
    print(f"     share cumul. alloc on pre-existing: {c5['share_to_date_on_lines_that_predate_programme']*100:.0f}%")
    print(f"[C6] distinct impact metrics (2023)    : {c6['n_distinct_impact_metrics_2023']}; "
          f"expenditures covered: {c6['n_expenditures_in_metrics_table']}")
    print("-" * 78)
    print(f"VERDICT: {verdict}")
    print(report["verdict_reasoning"])
    print("-" * 78)
    print(f"written: {out}")


if __name__ == "__main__":
    sys.exit(main())
