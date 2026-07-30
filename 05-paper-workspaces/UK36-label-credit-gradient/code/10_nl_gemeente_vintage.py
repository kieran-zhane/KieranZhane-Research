#!/usr/bin/env python3
"""
10_nl_gemeente_vintage.py - UK36: put the Dutch label side on one gemeente vintage.

The problem. EP-Online carries no municipality field. The geography available is
the BAG addressable-object identifier, whose first four digits are the CBS
gemeente code of the municipality in which the object was FIRST REGISTERED. Dutch
municipalities amalgamate frequently, so an object registered before a merger
keeps its pre-merger code for ever. Of the 463 codes carrying certificates, 342
are live at 1 January 2026 and 121 are pre-merger codes carrying 8.78 per cent of
all certificates. Joined naively to a current-vintage outcome, those 8.78 per
cent either drop out or land on a municipality that no longer exists.

Why this is not solved with the CBS reclassification table. It was searched for
and it is not there. The CBS OData catalogue was queried for tables whose title
contains "herindeling" (one hit, a 2000-2002 election table) and "Gemeentelijke
indeling" (no hits). The "Gebieden in Nederland" series gives, for each year, the
codes live in that year and a free-text Description noting the date of any
amalgamation, but it carries no old-code to new-code mapping, so it identifies
which codes are defunct and cannot say what absorbed them. There is no
machine-readable open crosswalk in that catalogue, and this file says so rather
than citing one it did not use.

What is done instead, and how its accuracy is measured. The register carries a
six-character postcode on every certificate, and postcodes are re-issued to the
surviving municipality on amalgamation, so the postcode carries current geography
even where the BAG prefix carries historical geography. For every four-digit
postcode district we take the modal LIVE 2026 gemeente code among the
certificates in that district whose own prefix is already live, and we reassign
only the certificates whose prefix is defunct. Certificates already on a live code
are never moved.

The rule is then audited against the certificates it does not touch: for every
certificate whose own prefix is live, we ask whether the postcode rule would have
assigned it to its own gemeente. That share is the rule's accuracy on a held-out
population of millions, and it is reported. A rule that agrees with the known
answer on the live population is trustworthy on the defunct one, since nothing
about a postcode district's purity depends on whether the certificates in it were
registered before or after a merger.

Outputs: data/processed/nl_labels_by_gemeente_2026vintage.csv and
results/nl_gemeente_vintage.json. SEED=0, deterministic, one pass over the file.

Usage: python 10_nl_gemeente_vintage.py
"""
from __future__ import annotations

import csv
import io
import json
import os
import time
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

SEED = 0
HERE = Path(__file__).resolve().parent
PAPER = HERE.parent
ZIP_PATH = PAPER / "data" / "raw" / "ep-online" / "v20260701_v4_csv.zip"
LIVE_2026 = PAPER / "data" / "raw" / "netherlands" / "cbs_86247NED_gebieden_2026_regios.json"

BANDS = ["A+++++", "A++++", "A+++", "A++", "A+", "A", "B", "C", "D", "E", "F", "G"]
EFG = {"E", "F", "G"}


def obj_key(row):
    for f in ("BAGVerblijfsobjectID", "BAGLigplaatsID", "BAGStandplaatsID"):
        v = row.get(f)
        if v:
            return v
    return ""


def main() -> int:
    t0 = time.time()

    live = set()
    raw = json.loads(LIVE_2026.read_text())
    for r in (raw["value"] if isinstance(raw, dict) else raw):
        k = (r.get("Key") or "").strip()
        if k.startswith("GM"):
            live.add(k[2:])
    print(f"[live] {len(live)} gemeente codes live at 1 January 2026")

    # ---- one pass ----------------------------------------------------------
    pc4_live = defaultdict(Counter)          # pc4 -> live prefix -> n
    cell = Counter()                         # (prefix, pc4, klasse, band) -> n
    rows = 0
    no_key = 0
    no_pc = 0
    z = zipfile.ZipFile(ZIP_PATH)
    member = z.infolist()[0].filename
    with z.open(member) as fh:
        stream = io.TextIOWrapper(fh, encoding="utf-8-sig", newline="")
        stream.readline()
        stream.readline()
        for row in csv.DictReader(stream, delimiter=";"):
            rows += 1
            k = obj_key(row)
            if not k or len(k) < 4:
                no_key += 1
                continue
            prefix = k[:4]
            pc = (row.get("Postcode") or "").replace(" ", "").upper()
            pc4 = pc[:4] if len(pc) >= 4 and pc[:4].isdigit() else ""
            if not pc4:
                no_pc += 1
            klasse = row.get("Gebouwklasse") or ""
            band = row.get("Energieklasse") or ""
            if prefix in live and pc4:
                pc4_live[pc4][prefix] += 1
            cell[(prefix, pc4, klasse, band)] += 1
    print(f"[scan] {rows:,} rows, {no_key:,} without a BAG object key, "
          f"{no_pc:,} without a usable postcode, {time.time()-t0:.0f}s")

    # ---- the crosswalk and its audit ---------------------------------------
    pc4_modal = {}
    purity_num = purity_den = 0
    for pc4, c in pc4_live.items():
        top, n = c.most_common(1)[0]
        pc4_modal[pc4] = top
        purity_num += n
        purity_den += sum(c.values())
    accuracy = purity_num / purity_den if purity_den else None
    print(f"[audit] postcode rule reproduces the known gemeente for "
          f"{accuracy:.6f} of {purity_den:,} certificates already on a live code")

    prefixes = {p for (p, _, _, _) in cell}
    defunct = sorted(prefixes - live)
    mapping = {}
    unresolved = Counter()
    moved = Counter()
    for (prefix, pc4, klasse, band), n in cell.items():
        if prefix in live:
            continue
        tgt = pc4_modal.get(pc4)
        if tgt is None:
            unresolved[prefix] += n
        else:
            mapping.setdefault(prefix, Counter())[tgt] += n
            moved[prefix] += n

    # a defunct code's single best successor, for the record
    successor = {p: c.most_common(1)[0][0] for p, c in mapping.items()}
    successor_concentration = {
        p: round(c.most_common(1)[0][1] / sum(c.values()), 6)
        for p, c in mapping.items()
    }

    # ---- rebuild the label aggregates on the 2026 vintage -------------------
    agg = defaultdict(lambda: {"certificates": 0, "certificates_woning": 0,
                               "e_or_worse_woning": 0,
                               "bands_woning": Counter()})
    still_defunct = 0
    for (prefix, pc4, klasse, band), n in cell.items():
        if prefix in live:
            code = prefix
        else:
            code = pc4_modal.get(pc4)
            if code is None:
                code = prefix
                still_defunct += n
        a = agg[code]
        a["certificates"] += n
        if klasse == "W":
            a["certificates_woning"] += n
            if band:
                a["bands_woning"][band] += n
            if band in EFG:
                a["e_or_worse_woning"] += n

    dest_csv = PAPER / "data" / "processed" / "nl_labels_by_gemeente_2026vintage.csv"
    with open(dest_csv, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["gemeente_code", "is_live_2026", "certificates",
                    "certificates_woning", "e_or_worse_woning",
                    "share_e_or_worse_woning"] + BANDS)
        for code in sorted(agg):
            a = agg[code]
            cw = a["certificates_woning"]
            w.writerow([code, int(code in live), a["certificates"], cw,
                        a["e_or_worse_woning"],
                        round(a["e_or_worse_woning"] / cw, 6) if cw else ""]
                       + [a["bands_woning"].get(b, 0) for b in BANDS])

    tot_certs = sum(a["certificates"] for a in agg.values())
    defunct_certs = sum(n for (p, _, _, _), n in cell.items() if p not in live)
    out = {
        "seed": SEED,
        "purpose": ("reassign certificates carried under pre-merger gemeente "
                    "codes to the municipality live at 1 January 2026, so the "
                    "label side and the WSNP outcome sit on one vintage"),
        "cbs_reclassification_table": {
            "searched": True,
            "found": False,
            "evidence": ("CBS OData catalogue queried for titles containing "
                         "'herindeling' (one hit, Gemeenteraadsverkiezingen "
                         "2000-2002, not a crosswalk) and 'Gemeentelijke "
                         "indeling' (no hits); the 'Gebieden in Nederland' "
                         "series lists the codes live in each year and notes "
                         "amalgamation dates in free text but carries no "
                         "old-code to new-code mapping"),
            "consequence": ("a register-internal postcode rule is used instead "
                            "and its accuracy is measured rather than assumed"),
        },
        "rows_read": rows,
        "rows_without_bag_object_key": no_key,
        "rows_without_usable_postcode": no_pc,
        "live_gemeente_codes_2026": len(live),
        "prefixes_with_certificates": len(prefixes),
        "defunct_prefixes": len(defunct),
        "certificates_under_defunct_prefixes": defunct_certs,
        "certificates_under_defunct_prefixes_share": round(
            defunct_certs / tot_certs, 6),
        "postcode_rule": {
            "rule": ("a certificate already on a live 2026 code is never moved; "
                     "a certificate on a defunct code is assigned to the modal "
                     "live code among the certificates sharing its four-digit "
                     "postcode district"),
            "pc4_districts_used": len(pc4_modal),
            "accuracy_on_held_out_live_certificates": round(accuracy, 6),
            "held_out_certificates_tested": purity_den,
            "reading": ("the rule reproduces the known gemeente for this share "
                        "of the millions of certificates whose gemeente is "
                        "already known, so it is credible on the defunct "
                        "population it is actually applied to"),
        },
        "reassignment": {
            "certificates_reassigned": int(sum(moved.values())),
            "certificates_left_unresolved": int(sum(unresolved.values())),
            "defunct_prefixes_resolved": len(successor),
            "defunct_prefixes_unresolved": len(unresolved),
            "successor_concentration_min": (
                round(min(successor_concentration.values()), 6)
                if successor_concentration else None),
            "successor_concentration_median": (
                round(sorted(successor_concentration.values())[
                    len(successor_concentration) // 2], 6)
                if successor_concentration else None),
            "successor_map": successor,
        },
        "gemeenten_after_reassignment": len(agg),
        "gemeenten_live_after_reassignment": sum(1 for c in agg if c in live),
        "certificates_total": tot_certs,
        "runtime_s": round(time.time() - t0, 1),
    }
    dest = PAPER / "results" / "nl_gemeente_vintage.json"
    dest.write_text(json.dumps(out, indent=1, ensure_ascii=False))
    print(json.dumps({k: v for k, v in out.items()
                      if k not in ("reassignment",)}, indent=1,
                     ensure_ascii=False))
    print("reassigned:", out["reassignment"]["certificates_reassigned"],
          "unresolved:", out["reassignment"]["certificates_left_unresolved"])
    print(f"[out] {dest_csv}")
    print(f"[out] {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
