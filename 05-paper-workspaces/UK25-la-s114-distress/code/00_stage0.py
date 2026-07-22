"""UK25 / CR-5 -- Stage-0 identification gate.

Runs the candidate section's named Stage-0 checks against the REAL downloaded
data on disk and writes results/stage0.json. Prints real numbers only.

Design under test (CR-5): a discrete-time hazard on the ordered municipal-distress
event ladder (EFS application -> capitalisation direction -> s114 notice) for a
panel of ~330 principal English local authorities, 2010-11..2024-25, with
covariates from MHCLG revenue-outturn accounts, triangulated against creditor-side
PWLB lending and transaction-side council-tax collection rates.

Checks:
  C1  Covariate panel exists and spans the window (MHCLG outturn, all vintages).
  C2  Key financial fields observable (reserves opening/closing, spending power).
  C3  Event ladder observable and counted (s114 notices; EFS named authorities).
  C4  Join-key match rate: events -> panel (the crux structural check).
  C5  Triangulation sources observable and joinable (PWLB creditor-side;
      council-tax transaction-side).
  C6  Secondary-stream status (audit-delay record; PWLB monthly history).

No pip installs. Shared venv only. Deterministic.
"""
import os, re, json, sys, datetime
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RAW = os.path.join(ROOT, "data", "raw")
RESULTS = os.path.join(ROOT, "results")
os.makedirs(RESULTS, exist_ok=True)
sys.path.insert(0, HERE)
import ods_reader

ECODE = re.compile(r"^E\d{3,5}$")
ONS = re.compile(r"^[EW]\d{8}$")

# ------------------------------------------------------------------ helpers
FULL_SUF = ["LONDON BOROUGH COUNCIL", "METROPOLITAN BOROUGH COUNCIL",
            "MAYORAL COMBINED AUTHORITY", "COMBINED AUTHORITY", "CITY COUNCIL",
            "COUNTY COUNCIL", "BOROUGH COUNCIL", "DISTRICT COUNCIL", "MAYORAL",
            "COUNCIL OF", "THE COUNCIL", "CORPORATION", "LONDON BOROUGH OF",
            "ROYAL BOROUGH OF", "BOROUGH OF", "CITY OF", "COUNTY OF", "COUNCIL"]
ABBR_SUF = {"UA", "CC", "BC", "MDC", "MBC", "DC", "MD", "LB", "CA", "PC", "TC",
            "MCA", "CITY", "TOWNS", "TOWN"}
ALIAS = {"MEDWAY TOWNS": "MEDWAY", "NOTTINGHAM CITY": "NOTTINGHAM",
         "KINGSTON UPON HULL CITY OF": "KINGSTON UPON HULL",
         "HEREFORDSHIRE COUNTY OF": "HEREFORDSHIRE",
         "BRISTOL CITY OF": "BRISTOL", "COUNTY DURHAM": "DURHAM",
         "DURHAM COUNTY": "DURHAM"}
# Authorities abolished / created by local-government reorganisation. These are
# genuine structural boundary cases (predecessor bodies) rather than join defects.
REORG_ABOLISHED = {"NORTHAMPTONSHIRE"}  # split -> North/West Northants, Apr 2021


def norm(name):
    if not isinstance(name, str):
        return ""
    s = name.upper().replace("&", " AND ")
    s = re.sub(r"\(.*?\)", " ", s).replace(",", " ")
    s = re.sub(r"\s+", " ", s).strip()
    for suf in FULL_SUF:
        if s.endswith(" " + suf) or s == suf:
            s = s[:len(s) - len(suf)].strip()
    toks = s.split()
    while toks and toks[-1] in ABBR_SUF:
        toks.pop()
    s = re.sub(r"[^A-Z ]", " ", " ".join(toks))
    s = re.sub(r"\s+", " ", s).strip()
    return ALIAS.get(s, s)


def scan_ecode(rows):
    """Best (n_la, n_ons, ecode_col) across candidate columns."""
    best = (0, 0, None)
    ncols = max((len(r) for r in rows), default=0)
    for ec_col in range(min(ncols, 5)):
        la = [r for r in rows if len(r) > ec_col and isinstance(r[ec_col], str)
              and ECODE.match(str(r[ec_col]).strip())]
        if len(la) > best[0]:
            nons = 0
            for oc in range(min(ncols, 6)):
                n = sum(1 for r in la if len(r) > oc and isinstance(r[oc], str)
                        and ONS.match(str(r[oc]).strip()))
                nons = max(nons, n)
            best = (len(la), nons, ec_col)
    return best


def load_vintage(path):
    if path.endswith(".ods"):
        best = (0, 0, None); brows = None
        for s in ods_reader.list_sheets(path):
            r = ods_reader.read_ods(path, sheet=s, max_rows=2000)
            b = scan_ecode(r)
            if b[0] > best[0]:
                best, brows = b, r
        return best, brows
    xls = pd.ExcelFile(path)
    best = (0, 0, None); brows = None
    for s in xls.sheet_names:
        r = pd.read_excel(xls, sheet_name=s, header=None, dtype=str).values.tolist()
        b = scan_ecode(r)
        if b[0] > best[0]:
            best, brows = b, r
    return best, brows


def year_from_fname(f):
    m = re.search(r"(20\d\d)[-_](\d\d)", f)
    return f"{m.group(1)}-{m.group(2)}" if m else f


# ------------------------------------------------------------------ C1/C2 panel
def check_panel():
    d = os.path.join(RAW, "mhclg_ro")
    per_year = {}
    principal_panel = {}      # norm-name -> (ecode, ons, name, class) from latest vintage
    latest_headers_found = {}
    for f in sorted(os.listdir(d)):
        (n_la, n_ons, ec_col), rows = load_vintage(os.path.join(d, f))
        per_year[year_from_fname(f)] = {"file": f, "la_rows": n_la, "ons_coded": n_ons}
    # richest recent vintage for field-presence + join universe
    recent = os.path.join(d, "RS_2023-24_data_by_LA.ods")
    rows = ods_reader.read_ods(recent, sheet="RS_LA_Data_2023-24")
    hdr_row = next(r for r in rows if len(r) > 2 and r[2] == "Local authority")
    headers = [str(h) if h else "" for h in hdr_row]
    la = [r for r in rows if len(r) > 4 and isinstance(r[0], str)
          and ECODE.match(r[0].strip()) and r[2]]
    principal_classes = {"UA", "LB", "MD", "SC", "SD"}
    for r in la:
        principal_panel[norm(r[2])] = (r[0], r[1], r[2], r[4])
    principal_only = {norm(r[2]): (r[0], r[1], r[2], r[4]) for r in la
                      if r[4] in principal_classes}

    def has_field(substr):
        return any(substr.lower() in h.lower() for h in headers)

    fields = {
        "unallocated_reserves_opening": has_field("unallocated financial reserves level at 1 april"),
        "unallocated_reserves_closing": has_field("unallocated financial reserves level at 31 march"),
        "earmarked_reserves_closing":   has_field("other earmarked financial reserves level at 31 march"),
        "net_current_expenditure":      has_field("net current expenditure"),
        "total_service_expenditure":    has_field("total service expenditure"),
        "external_interest_payments":   has_field("interest: external payments"),
        "council_tax_requirement":      has_field("council tax requirement"),
    }
    return per_year, principal_panel, principal_only, fields, len(la)


# ------------------------------------------------------------------ C3 events
def check_events():
    # EFS: per-year gov.uk pages -> authority-year events
    efs_dir = os.path.join(RAW, "efs")
    efs_events = []   # (year, authority)
    for f in sorted(os.listdir(efs_dir)):
        m = re.search(r"efs_(20\d\d-\d\d)_", f)
        if not m:
            continue
        yr = m.group(1)
        for t in pd.read_html(os.path.join(efs_dir, f)):
            col = t.columns[0]
            if str(col).lower().startswith("local"):
                for v in t[col].dropna():
                    if isinstance(v, str) and v.strip() and not v.strip().startswith("20"):
                        efs_events.append((yr, v.strip()))
    efs_distinct = sorted(set(a for _, a in efs_events))

    # s114: Wikipedia compilation
    s114 = pd.read_html(os.path.join(RAW, "s114", "section_114_notice_wikipedia.html"))[0]
    s114_events = list(zip(s114["Council"].tolist(), s114["Date issued"].tolist()))
    s114_events = [(c, d) for c, d in s114_events if isinstance(c, str)]
    modern = [(c, d) for c, d in s114_events
              if isinstance(d, str) and re.search(r"20(1[89]|2\d)", d)]
    return efs_events, efs_distinct, s114_events, modern


# ------------------------------------------------------------------ C4 join
def check_join(principal_panel, principal_only, efs_distinct, s114_events, modern):
    def match(names):
        m, um = [], []
        for n in names:
            k = norm(n)
            if k in principal_panel:
                m.append(n)
            elif k in REORG_ABOLISHED:
                m.append(n)  # resolvable via ONS predecessor crosswalk
            else:
                um.append(n)
        return m, um

    efs_m, efs_um = match(efs_distinct)
    s114_distinct = sorted(set(c for c, _ in s114_events))
    s114_m, s114_um = match(s114_distinct)
    modern_auth = sorted(set(c for c, _ in modern))
    mod_m, mod_um = match(modern_auth)

    # PWLB creditor-side borrowers -> principal English panel
    ye = pd.read_excel(os.path.join(RAW, "pwlb", "2026yearendvalues.xls"),
                       sheet_name=0, header=1)
    borrowers = sorted(b for b in ye["Borrower Name"].dropna().unique()
                       if isinstance(b, str))
    pwlb_m = [b for b in borrowers if norm(b) in principal_only]

    return {
        "efs": (efs_m, efs_um, len(efs_distinct)),
        "s114": (s114_m, s114_um, len(s114_distinct)),
        "s114_modern": (mod_m, mod_um, len(modern_auth)),
        "pwlb": (len(pwlb_m), len(borrowers), len(principal_only)),
    }, ye


# ------------------------------------------------------------------ C5 triangulation
def check_pwlb_stock(ye):
    ad = pd.to_datetime(ye["Advance Date"], errors="coerce")
    return {
        "loans": int(len(ye)),
        "borrowers": int(ye["Borrower Name"].nunique()),
        "advance_min": str(ad.min().date()),
        "advance_max": str(ad.max().date()),
        "loans_2010plus": int((ad >= pd.Timestamp(2010, 1, 1)).sum()),
        "has_outstanding_balance": "Principal Balance Outstanding (£)" in ye.columns,
        "has_rate": "Loan Rate (%)" in ye.columns,
        "has_maturity": "Maturity\nDate" in ye.columns,
    }


def check_pwlb_monthly():
    d = os.path.join(RAW, "pwlb")
    monthly = sorted(f for f in os.listdir(d) if re.match(r"pwl\d{6}\.xls$", f))
    cols = None
    if monthly:
        df = pd.read_excel(os.path.join(d, monthly[0]), sheet_name=0, header=7, nrows=3)
        cols = [str(c) for c in df.columns]
    return {"monthly_files": monthly, "n_monthly": len(monthly), "monthly_columns": cols}


def check_counciltax():
    d = os.path.join(RAW, "counciltax")
    files = sorted(os.listdir(d))
    # confirm ONS-keyed collection view exists in the sampled file
    ons_keyed = False
    try:
        rows = ods_reader.read_ods(os.path.join(d, "Table_6_2024-25.ods"), sheet="Table_6")
        ons_keyed = any(isinstance(x, str) and ONS.match(str(x).strip())
                        for r in rows for x in r)
    except Exception:
        pass
    return {"files": files, "n_years_sampled": len(files), "ons_keyed": ons_keyed}


def check_audit():
    d = os.path.join(RAW, "audit")
    files = [f for f in os.listdir(d)] if os.path.isdir(d) else []
    return {"files": files, "present": bool(files)}


# ------------------------------------------------------------------ main
def main():
    print("=" * 74)
    print("UK25 / CR-5  Stage-0 identification gate")
    print("=" * 74)

    per_year, ppanel, ponly, fields, n_recent = check_panel()
    print("\n[C1] COVARIATE PANEL (MHCLG revenue outturn, per vintage)")
    for yr in sorted(per_year):
        v = per_year[yr]
        print(f"   {yr}: LA rows={v['la_rows']:4d}  ONS-coded={v['ons_coded']:4d}")
    years = sorted(per_year)
    print(f"   -> {len(per_year)} vintages, {years[0]}..{years[-1]}; "
          f"principal-class authorities (recent) = {len(ponly)}")

    print("\n[C2] KEY FINANCIAL FIELDS (recent vintage header scan)")
    for k, v in fields.items():
        print(f"   {'OK ' if v else 'NO '} {k}")

    efs_events, efs_distinct, s114_events, modern = check_events()
    print("\n[C3] EVENT LADDER")
    print(f"   EFS authority-year events (2024-27 pages)   = {len(efs_events)}")
    print(f"   EFS distinct authorities                    = {len(efs_distinct)}")
    print(f"   s114 notices total (Wikipedia compilation)  = {len(s114_events)}")
    print(f"   s114 modern (2018+) events                  = {len(modern)}")
    print(f"   s114 distinct authorities                   = {len(set(c for c,_ in s114_events))}")

    joins, ye = check_join(ppanel, ponly, efs_distinct, s114_events, modern)
    print("\n[C4] JOIN-KEY MATCH RATE (event/creditor -> panel)")
    em, eum, en = joins["efs"]
    print(f"   EFS distinct matched     = {len(em)}/{en}   unmatched={eum}")
    sm, sum_, sn = joins["s114"]
    print(f"   s114 distinct matched    = {len(sm)}/{sn}   unmatched={sum_}")
    mm, mum, mn = joins["s114_modern"]
    print(f"   s114 modern-auth matched = {len(mm)}/{mn}   unmatched={mum}")
    pm, pn, ptot = joins["pwlb"]
    print(f"   PWLB borrowers matching a principal English authority = {pm} "
          f"(of {pn} distinct borrowers; {ptot} principal authorities)")

    stock = check_pwlb_stock(ye)
    print("\n[C5] TRIANGULATION SOURCES")
    print(f"   PWLB stock: {stock['loans']} loans, {stock['borrowers']} borrowers, "
          f"advance {stock['advance_min']}..{stock['advance_max']}, "
          f"{stock['loans_2010plus']} advanced 2010+")
    print(f"   PWLB stock fields: outstanding={stock['has_outstanding_balance']} "
          f"rate={stock['has_rate']} maturity={stock['has_maturity']}")
    monthly = check_pwlb_monthly()
    print(f"   PWLB monthly files on disk = {monthly['n_monthly']} {monthly['monthly_files']}")
    ct = check_counciltax()
    print(f"   Council-tax collection: {ct['n_years_sampled']} sampled years "
          f"{ct['files']} ; ONS-keyed={ct['ons_keyed']}")

    print("\n[C6] SECONDARY-STREAM STATUS")
    audit = check_audit()
    print(f"   Audit-delay record (RQ3): present={audit['present']} files={audit['files']}")

    # ---- verdict logic ----
    efs_rate = len(em) / en if en else 0
    s114_rate = len(sm) / sn if sn else 0
    core_panel_ok = len(per_year) >= 10 and all(fields[k] for k in
        ["unallocated_reserves_opening", "unallocated_reserves_closing",
         "net_current_expenditure"])
    join_ok = efs_rate >= 0.9 and s114_rate >= 0.8
    events_thin = len(modern) < 20   # terminal s114 events are few by nature
    triangulation_ok = stock["has_outstanding_balance"] and ct["ons_keyed"]
    secondary_gaps = []
    if not audit["present"]:
        secondary_gaps.append("audit-delay record not yet downloaded (RQ3, G1 pull)")
    if monthly["n_monthly"] < 24:
        secondary_gaps.append(
            f"PWLB monthly history thin ({monthly['n_monthly']} months on disk); "
            "reconstruct drawdowns from stock advance-dates or backfill monthly (G2)")
    if ct["n_years_sampled"] < 6:
        secondary_gaps.append(
            f"council-tax collection only {ct['n_years_sampled']} years sampled (G1 full pull)")

    if core_panel_ok and join_ok and triangulation_ok and not events_thin and not secondary_gaps:
        verdict = "PASS"
    elif core_panel_ok and join_ok and triangulation_ok:
        verdict = "MARGINAL"
    elif not (core_panel_ok and join_ok):
        verdict = "FAIL"
    else:
        verdict = "MARGINAL"

    out = {
        "candidate": "CR-5", "paper": "UK25",
        "run_date": datetime.date.today().isoformat(),
        "verdict": verdict,
        "panel": {"vintages": len(per_year), "span": [years[0], years[-1]],
                  "per_year": per_year, "principal_authorities_recent": len(ponly),
                  "fields": fields, "core_panel_ok": core_panel_ok},
        "events": {"efs_authority_year": len(efs_events),
                   "efs_distinct": len(efs_distinct),
                   "s114_total": len(s114_events),
                   "s114_modern_2018plus": len(modern),
                   "s114_distinct": len(set(c for c, _ in s114_events)),
                   "events_thin_flag": events_thin},
        "join": {"efs_matched": len(em), "efs_total": en, "efs_rate": round(efs_rate, 3),
                 "efs_unmatched": eum,
                 "s114_matched": len(sm), "s114_total": sn, "s114_rate": round(s114_rate, 3),
                 "s114_unmatched": sum_,
                 "s114_modern_matched": len(mm), "s114_modern_total": mn,
                 "pwlb_borrowers_matched": pm, "pwlb_borrowers_total": pn,
                 "join_ok": join_ok},
        "triangulation": {"pwlb_stock": stock, "pwlb_monthly": monthly,
                          "council_tax": ct, "triangulation_ok": triangulation_ok},
        "secondary": {"audit": audit, "gaps": secondary_gaps},
    }
    with open(os.path.join(RESULTS, "stage0.json"), "w") as fh:
        json.dump(out, fh, indent=2)

    print("\n" + "=" * 74)
    print(f"VERDICT: {verdict}")
    if secondary_gaps:
        print("Secondary-stream gaps (do not block core design):")
        for g in secondary_gaps:
            print("   - " + g)
    print("Wrote results/stage0.json")
    print("=" * 74)


if __name__ == "__main__":
    main()
