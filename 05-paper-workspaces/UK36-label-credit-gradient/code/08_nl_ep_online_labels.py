"""UK-36: build the Dutch label side from EP-Online and join it to WSNP.

Inputs, both already on disk:
  data/processed/nl_labels_by_gemeente_bagprefix.csv  (built by the shared scan
      of the EP-Online complete file v20260701; 6,185,693 certificates)
  data/processed/nl_labels_by_pc4.csv
  data/raw/netherlands/cbs_84924NED_wsnp_observations.json  (CBS open OData,
      WSNP debt-restructuring entries by gemeente and year)

The label geography key is the four-digit prefix of the BAG addressable-object
identifier, which is the CBS gemeente code of the municipality in which the
object was first registered. CBS RegioS codes in 84924NED are GM plus the same
four digits, so the join is direct. Municipal mergers are the one wrinkle and
are measured rather than assumed: a prefix that is no longer a live gemeente
carries its certificates under a defunct code.

SEED=0, deterministic.

Usage: python 08_nl_ep_online_labels.py
"""
from __future__ import annotations

import csv
import json
import os
from collections import defaultdict

SEED = 0
HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.dirname(HERE)
PROC = os.path.join(PAPER, "data", "processed")
RAW = os.path.join(PAPER, "data", "raw")


def main() -> int:
    # ---- label side ---------------------------------------------------------
    labels = {}
    with open(os.path.join(PROC, "nl_labels_by_gemeente_bagprefix.csv"), encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            labels[r["bag_gemeente_code"]] = r
    total_certs = sum(int(r["certificates"]) for r in labels.values())
    total_w = sum(int(r["certificates_woning"]) for r in labels.values())

    # ---- outcome side -------------------------------------------------------
    obs = json.load(open(os.path.join(RAW, "netherlands", "cbs_84924NED_wsnp_observations.json"),
                         encoding="utf-8"))
    wsnp = defaultdict(dict)          # gm4 -> year -> value
    years_seen = set()
    for o in obs:
        reg = (o["RegioS"] or "").strip()
        if not reg.startswith("GM"):
            continue
        per = (o["Perioden"] or "").strip()
        if not per.endswith("JJ00"):
            continue
        y = int(per[:4])
        years_seen.add(y)
        if o["Value"] is not None:
            wsnp[reg[2:]][y] = float(o["Value"])

    last_year = max(years_seen)

    # ---- the live gemeente classification, 1 January 2026 -------------------
    gin = json.load(open(os.path.join(RAW, "netherlands",
                                      "cbs_86247NED_gebieden_2026_regios.json"), encoding="utf-8"))
    live_2026 = {r["Key"].strip()[2:] for r in gin["value"] if r["Key"].strip().startswith("GM")}

    # ---- join ---------------------------------------------------------------
    matched = sorted(set(labels) & set(wsnp))
    label_only = sorted(set(labels) - set(wsnp))
    wsnp_only = sorted(set(wsnp) - set(labels))
    defunct = sorted(set(labels) - live_2026)
    certs_defunct = sum(int(labels[g]["certificates"]) for g in defunct)

    panel_rows = []
    for g in matched:
        r = labels[g]
        for y in sorted(wsnp[g]):
            if y < 2015:
                continue
            panel_rows.append({
                "gemeente_code": g,
                "year": y,
                "wsnp_entries": int(wsnp[g][y]),
                "certificates": int(r["certificates"]),
                "share_e_or_worse": r["share_e_or_worse"],
                "certificates_woning": int(r["certificates_woning"]),
                "share_e_or_worse_woning": r["share_e_or_worse_woning"],
            })

    dest = os.path.join(PROC, "nl_gemeente_label_wsnp_panel.csv")
    with open(dest, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(panel_rows[0].keys()))
        w.writeheader()
        w.writerows(panel_rows)

    shares = sorted(
        (float(labels[g]["share_e_or_worse_woning"]), g)
        for g in matched if labels[g]["certificates_woning"] and int(labels[g]["certificates_woning"]) >= 500
    )
    nat_w_e = sum(int(labels[g]["e_or_worse_woning"]) for g in labels)

    out = {
        "seed": SEED,
        "label_source": "EP-Online totaalbestand v20260701_v4_csv.zip",
        "certificates_total": total_certs,
        "certificates_dwellings_W": total_w,
        "national_share_e_or_worse_dwellings": round(nat_w_e / total_w, 6),
        "geography": {
            "bag_gemeente_prefixes_with_certificates": len(labels),
            "pc4_districts_with_certificates": sum(
                1 for _ in csv.DictReader(open(os.path.join(PROC, "nl_labels_by_pc4.csv"), encoding="utf-8"))
            ),
        },
        "join_to_wsnp_84924NED": {
            "wsnp_gemeente_codes": len(wsnp),
            "wsnp_last_year": last_year,
            "matched_codes": len(matched),
            "match_rate_label_side": round(len(matched) / len(labels), 6),
            "certificates_matched_share": round(
                sum(int(labels[g]["certificates"]) for g in matched) / total_certs, 6
            ),
            "label_codes_without_wsnp": len(label_only),
            "wsnp_codes_without_labels": len(wsnp_only),
        },
        "gemeente_vintage_alignment_cbs_86247NED_2026": {
            "live_gemeenten_1_jan_2026": len(live_2026),
            "label_prefixes_that_are_live_2026_codes": len(set(labels) & live_2026),
            "label_prefixes_no_longer_live_merged_away": len(defunct),
            "certificates_under_non_live_codes": certs_defunct,
            "certificates_under_non_live_codes_share": round(certs_defunct / total_certs, 6),
            "note": (
                "the BAG object-ID prefix is the gemeente of first registration, so certificates "
                "on objects registered before a municipal merger sit under the pre-merger code; "
                "aligning both sides on one vintage needs the CBS gemeente reclassification "
                "table, a named open step"
            ),
        },
        "wsnp_coverage_by_year": {
            str(y): {
                "gemeente_codes_with_a_value": sum(1 for g in wsnp if y in wsnp[g]),
                "codes_matched_to_labels": sum(1 for g in matched if y in wsnp[g]),
                "entries_total": int(sum(wsnp[g][y] for g in wsnp if y in wsnp[g])),
                "entries_in_matched_codes": int(
                    sum(wsnp[g][y] for g in matched if y in wsnp[g])
                ),
            }
            for y in sorted(y for y in years_seen if y >= 2015)
        },
        "panel": {
            "rows": len(panel_rows),
            "gemeenten": len({r["gemeente_code"] for r in panel_rows}),
            "years": sorted({r["year"] for r in panel_rows}),
        },
        "exposure_spread_dwellings_ge500_certs": {
            "areas": len(shares),
            "min": shares[0][0] if shares else None,
            "p10": shares[len(shares) // 10][0] if shares else None,
            "median": shares[len(shares) // 2][0] if shares else None,
            "p90": shares[9 * len(shares) // 10][0] if shares else None,
            "max": shares[-1][0] if shares else None,
        },
    }
    jdest = os.path.join(PAPER, "results", "nl_ep_online_labels.json")
    os.makedirs(os.path.dirname(jdest), exist_ok=True)
    with open(jdest, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False)
    print(json.dumps(out, indent=1, ensure_ascii=False))
    print(f"[out] {jdest}")
    print(f"[out] {dest} ({len(panel_rows):,} rows)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
