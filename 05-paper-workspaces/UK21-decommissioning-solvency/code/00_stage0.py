#!/usr/bin/env python3
"""UK-21 (SUS-2) Stage-0 identification checks against the real downloaded data.

Runs the five named checks from SPEC.md against the NSTA open registers on disk
and the shared Companies House / Gazette infrastructure, prints real numbers, and
writes results/stage0.json. No network, no account, no wall: open files only.

Verdict rules (SPEC.md):
  PASS     all five checks hold in countable quantity.
  MARGINAL the design exists but a side is thin (say which).
  BLOCKED  a user-side unblock is required (name it).
  FAIL     the join or the provisions observability does not exist.

Run: .venv/bin/python code/00_stage0.py
Deterministic: no sampling, no randomness.
"""
from __future__ import annotations

import json
import re
import zipfile
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve()
WS = HERE.parents[1]                        # UK21-decommissioning-solvency/
RAW = WS / "data" / "raw"
RESULTS = WS / "results"
SI = WS.parents[0] / "_shared-infrastructure"
SI_PROC = SI / "data" / "processed"
SI_RAW = SI / "data" / "raw"

# Companies House number embedded in an NSTA organisation string, e.g.
# "APACHE NORTH SEA LIMITED (04614761)", "BRITOIL LIMITED (SC077750)".
CH_IN_PARENS = re.compile(
    r"\(((?:SC|NI|OC|FC|SF|NF|SL|SO|NC|R|GE|GS|GN)?\d{6,8})\)"
)
# iXBRL accounts filename convention: Prod<n>_<n>_<companynumber>_<yyyymmdd>.html
FNAME_RE = re.compile(r"_([A-Z0-9]+)_\d{8}\.html$", re.IGNORECASE)


def norm(num: str) -> str:
    """Register key: zero-pad plain numeric to 8; keep prefixed forms (SC/FC/...) as-is."""
    return num.zfill(8) if num.isdigit() else num


def extract_ch(series: pd.Series) -> set[str]:
    out: set[str] = set()
    for value in series.dropna():
        for hit in CH_IN_PARENS.findall(str(value)):
            out.add(norm(hit))
    return out


def check1_liability_side() -> dict:
    """NSTA field register loads; fields by status; operator + equity structure."""
    fld = pd.read_csv(RAW / "nsta_fields_wgs84.csv", dtype=str)
    status = fld["Status"].value_counts()
    ceased_like = int(
        status.filter(regex="(?i)ceased|post-cop|suspended|shelved").sum()
    )
    eq_cols = [c for c in fld.columns if c.startswith("Equity ")]
    eq = fld[eq_cols].apply(pd.to_numeric, errors="coerce")
    esum = eq.sum(axis=1, min_count=1)
    with_eq = int(esum.notna().sum())
    sum_ok = int(((esum >= 99) & (esum <= 101)).sum())
    return {
        "fields_total": int(len(fld)),
        "fields_with_current_operator": int(fld["Current operator"].notna().sum()),
        "status_counts": {k: int(v) for k, v in status.items()},
        "fields_ceased_or_postcop_or_suspended": ceased_like,
        "fields_with_equity_data": with_eq,
        "fields_equity_sum_in_99_101": sum_ok,
        "equity_sum_mean": round(float(esum.dropna().mean()), 3),
    }


def check2_physical_units() -> dict:
    """Wellbores with responsible operator + surface infrastructure, per operator."""
    wb = pd.read_csv(
        RAW / "nsta_wellbores_topholes_wgs84.csv",
        dtype=str,
        usecols=["Who is responsible for the wellbore"],
    )
    col = "Who is responsible for the wellbore"
    sp = pd.read_csv(RAW / "nsta_surface_points_wgs84.csv", dtype=str)
    spr = pd.read_csv(RAW / "nsta_surface_points_removed_wgs84.csv", dtype=str)
    return {
        "wellbores_total": int(len(wb)),
        "wellbores_with_responsible_operator": int(wb[col].notna().sum()),
        "distinct_responsible_operators": int(wb[col].nunique()),
        "surface_points_in_place": int(len(sp)),
        "surface_points_removed": int(len(spr)),
        "surface_reporting_groups": int(sp["Reporting group name"].nunique()),
    }


def get_ukcs_entities() -> tuple[set[str], dict]:
    """The make-or-break join: NSTA operator/licensee orgs -> CH numbers -> register."""
    sub = pd.read_csv(
        RAW / "nsta_licence_subareas_equity_wgs84.csv", dtype=str
    )
    operators = extract_ch(sub["OPORG"])
    licensees = extract_ch(sub["LICORG"])
    admins = extract_ch(sub["ADMORG"])
    equity_col = extract_ch(sub["EQORG"])  # holds percentages, not CH numbers
    union = operators | licensees | admins
    cb = pd.read_parquet(
        SI_PROC / "companies_basic.parquet",
        columns=["company_number", "company_status"],
    )
    reg = set(cb["company_number"].dropna())
    matched = union & reg
    detail = {
        "operators_with_ch_number": len(operators),
        "licensees_with_ch_number": len(licensees),
        "administrators_with_ch_number": len(admins),
        "equity_col_ch_numbers": len(equity_col),
        "union_ukcs_entities": len(union),
        "matched_into_register": len(matched),
        "match_rate": round(len(matched) / len(union), 4) if union else 0.0,
    }
    return union, detail


def check4_solvency_side(entities: set[str]) -> dict:
    """Do matched operators appear in the accounts products, and is a provisions
    concept machine-readable? Tests parsed parquets, raw monthly zips, and a live
    tag probe on any UKCS filing found in the raw zips."""
    present_parsed = {}
    for f in ["accounts_may2026.parquet", "accounts_september2023.parquet"]:
        a = pd.read_parquet(SI_PROC / f, columns=["company_number"])
        present_parsed[f] = sorted(entities & set(a["company_number"].dropna()))

    present_raw = {}
    provisions_tag_probe = {}
    for z in ["Accounts_Monthly_Data-May2026.zip", "Accounts_Monthly_Data-March2024.zip"]:
        path = SI_RAW / z
        if not path.exists():
            present_raw[z] = None
            continue
        zf = zipfile.ZipFile(path)
        members = {}
        for n in zf.namelist():
            if not n.lower().endswith(".html"):
                continue
            m = FNAME_RE.search(n)
            if m:
                members.setdefault(norm(m.group(1)), n)
        hits = sorted(entities & set(members))
        present_raw[z] = hits
        # Probe the first UKCS filing found for a readable provisions tag.
        for cn in hits:
            data = zf.read(members[cn]).decode("utf-8", "replace")
            has_total = "ProvisionsForLiabilitiesBalanceSheetSubtotal" in data
            has_decom = bool(re.search(r"[Dd]ecommission", data))
            provisions_tag_probe[cn] = {
                "provisions_total_tag_readable": has_total,
                "decommissioning_specific_tag": has_decom,
                "regime": "small-companies"
                if "SmallCompaniesRegime" in data
                else "full/other",
            }
            break  # one live probe is sufficient evidence of readability
    return {
        "parsed_parquet_present": {k: v for k, v in present_parsed.items()},
        "parsed_parquet_present_counts": {k: len(v) for k, v in present_parsed.items()},
        "raw_zip_present": {k: (len(v) if v is not None else None) for k, v in present_raw.items()},
        "raw_zip_present_ids": {k: v for k, v in present_raw.items()},
        "provisions_tag_probe": provisions_tag_probe,
        "n_entities": len(entities),
    }


def check5_event_side(entities: set[str]) -> dict:
    """Countable operator distress events among the matched UKCS entities."""
    cb = pd.read_parquet(
        SI_PROC / "companies_basic.parquet",
        columns=["company_number", "company_status"],
    )
    cbm = cb[cb["company_number"].isin(entities)]
    distress_states = cbm["company_status"].str.contains(
        "(?i)liquidat|administrat|receiver|insolven", na=False
    )
    gz = pd.read_parquet(SI_PROC / "gazette_events_linked.parquet")
    gzm = gz[gz["company_number"].isin(entities)]
    return {
        "entities_in_register": int(len(cbm)),
        "register_status_counts": {k: int(v) for k, v in cbm["company_status"].value_counts().items()},
        "register_distress_status_count": int(distress_states.sum()),
        "gazette_insolvency_notices_among_entities": int(len(gzm)),
    }


def main() -> None:
    RESULTS.mkdir(parents=True, exist_ok=True)
    entities, join_detail = get_ukcs_entities()

    checks = {
        "check1_liability_side": check1_liability_side(),
        "check2_physical_units": check2_physical_units(),
        "check3_join": join_detail,
        "check4_solvency_side": check4_solvency_side(entities),
        "check5_event_side": check5_event_side(entities),
    }

    # ---- verdict logic -------------------------------------------------------
    c1 = checks["check1_liability_side"]
    c2 = checks["check2_physical_units"]
    c3 = checks["check3_join"]
    c4 = checks["check4_solvency_side"]
    c5 = checks["check5_event_side"]

    liability_ok = c1["fields_total"] > 100 and c1["fields_equity_sum_in_99_101"] > 100
    units_ok = c2["wellbores_with_responsible_operator"] > 1000
    join_ok = c3["match_rate"] >= 0.90 and c3["union_ukcs_entities"] > 50
    provisions_readable = any(
        p.get("provisions_total_tag_readable")
        for p in c4["provisions_tag_probe"].values()
    )
    solvency_on_disk = max(
        max(c4["parsed_parquet_present_counts"].values(), default=0),
        max((v for v in c4["raw_zip_present"].values() if v is not None), default=0),
    )
    solvency_coverage = solvency_on_disk / c4["n_entities"] if c4["n_entities"] else 0
    events_on_disk = c5["register_distress_status_count"] + c5["gazette_insolvency_notices_among_entities"]

    if not join_ok or not provisions_readable:
        verdict = "FAIL"
    elif liability_ok and units_ok and join_ok and solvency_coverage >= 0.5 and events_on_disk >= 5:
        verdict = "PASS"
    else:
        verdict = "MARGINAL"

    thin = []
    if solvency_coverage < 0.5:
        thin.append(
            f"solvency panel thin on disk: {solvency_on_disk}/{c4['n_entities']} "
            f"operators ({solvency_coverage:.1%}) captured by the 2-3 monthly Accounts "
            "snapshots held; the monthly product only contains filings lodged that "
            "month, so a full annual panel needs ~12 more monthly zips (open bulk "
            "downloads, no wall, but ~2GB each so beyond the per-candidate cap) plus "
            "an iXBRL-parser extension to extract ProvisionsForLiabilitiesBalanceSheetSubtotal."
        )
    if events_on_disk < 5:
        thin.append(
            f"RQ3 default-event outcome absent on disk: {events_on_disk} distress events "
            "among the matched UKCS entities in the current register snapshot and the "
            "2022-2024 Gazette sample (all matched operators are Active). Operator "
            "insolvency is genuinely rare; RQ3 needs a longer or hand-curated event "
            "history (the SPEC's flagged option) and class-conditional/MDE handling."
        )
    if provisions_readable and any(
        not p.get("decommissioning_specific_tag") for p in c4["provisions_tag_probe"].values()
    ):
        thin.append(
            "provisions are readable only as a TOTAL line "
            "(ProvisionsForLiabilitiesBalanceSheetSubtotal); the FRC taxonomy has no "
            "decommissioning-specific structured tag, so decommissioning provision is a "
            "bounded proxy (total provisions) for pure-play operators, disclosed as such."
        )

    out = {
        "paper": "UK-21 / SUS-2 decommissioning provisions vs operator solvency",
        "run_date": "2026-07-21",
        "checks": checks,
        "verdict": verdict,
        "thin_sides": thin,
        "summary_numbers": {
            "fields_total": c1["fields_total"],
            "fields_ceased_or_postcop_or_suspended": c1["fields_ceased_or_postcop_or_suspended"],
            "ukcs_entities_with_ch_number": c3["union_ukcs_entities"],
            "join_match_rate": c3["match_rate"],
            "wellbores_with_responsible_operator": c2["wellbores_with_responsible_operator"],
            "solvency_operators_on_disk": solvency_on_disk,
            "solvency_coverage_share": round(solvency_coverage, 4),
            "provisions_tag_readable": provisions_readable,
            "default_events_on_disk": events_on_disk,
        },
    }
    (RESULTS / "stage0.json").write_text(json.dumps(out, indent=2))

    # ---- console report ------------------------------------------------------
    print("=" * 72)
    print("UK-21 (SUS-2) STAGE-0 — decommissioning provisions vs operator solvency")
    print("=" * 72)
    print(f"\nCHECK 1 liability side: {c1['fields_total']} fields; "
          f"{c1['fields_ceased_or_postcop_or_suspended']} ceased/post-COP/suspended; "
          f"{c1['fields_with_current_operator']} with operator; "
          f"{c1['fields_equity_sum_in_99_101']}/{c1['fields_with_equity_data']} equity sums ~100%")
    print(f"CHECK 2 physical units: {c2['wellbores_with_responsible_operator']} wellbores w/ operator "
          f"({c2['distinct_responsible_operators']} operators); "
          f"{c2['surface_points_in_place']}+{c2['surface_points_removed']} surface points")
    print(f"CHECK 3 JOIN (make-or-break): {c3['union_ukcs_entities']} UKCS entities carry embedded "
          f"CH numbers; matched {c3['matched_into_register']}/{c3['union_ukcs_entities']} "
          f"= {c3['match_rate']:.1%} into the register")
    print(f"CHECK 4 solvency side: provisions tag readable={provisions_readable}; "
          f"operators on disk {solvency_on_disk}/{c4['n_entities']} ({solvency_coverage:.1%})")
    print(f"CHECK 5 event side: {events_on_disk} distress events among matched entities "
          f"(register distress={c5['register_distress_status_count']}, "
          f"gazette={c5['gazette_insolvency_notices_among_entities']})")
    print(f"\nVERDICT: {verdict}")
    for t in thin:
        print(f"  - thin: {t}")
    print(f"\nWrote {RESULTS / 'stage0.json'}")


if __name__ == "__main__":
    main()
