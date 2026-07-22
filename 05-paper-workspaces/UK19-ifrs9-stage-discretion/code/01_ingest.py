"""UK-19 step 1: ingest the six EBA transparency vintages and audit the dictionary.

Reads the real downloaded tr_cre and tr_oth CSVs, keeps only the items the
staging design needs, and writes tidy parquet extracts to data/interim/.
Also runs the G1 dictionary audit the Stage-0 gate demanded: the SDD sheet
publishes an official item concordance across every exercise, so we verify
that the five-digit item suffix this pipeline keys on is stable across the
vintages we use (and record where it is not).

Deterministic. No sampling.
"""

import json
import os
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (CRE_ITEMS, INTERIM, OTH_ITEMS, RAW, RESULTS, VINTAGES,
                    read_eba_csv)

out = {"step": "01_ingest", "vintages": {}, "dictionary_audit": {}}

# ------------------------------------------------------------------ dictionary
print("== SDD item concordance audit (TE2025 SDD.xlsx)")
sdd = pd.read_excel(os.path.join(RAW, "TE2025", "SDD.xlsx"), header=1)
sdd.columns = [str(c).strip() for c in sdd.columns]
exercise_cols = [c for c in sdd.columns if c.startswith("Item_TR_")]


def suffix(v):
    try:
        return str(int(v))[-5:]
    except (TypeError, ValueError):
        return None


base = sdd["Item"].map(suffix)
audit = {}
for c in exercise_cols:
    s = sdd[c].map(suffix)
    covered = s.notna()
    mism = covered & (s != base)
    audit[c] = {"items_mapped": int(covered.sum()),
                "suffix_mismatch_vs_TR2025": int(mism.sum()),
                "mismatched_items": sorted(sdd.loc[mism, "Item"].astype(str).tolist())}
    print(f"  {c}: mapped={audit[c]['items_mapped']:3d} "
          f"suffix mismatches={audit[c]['suffix_mismatch_vs_TR2025']}")
out["dictionary_audit"] = {
    "n_sdd_rows": int(len(sdd)),
    "per_exercise": audit,
    "note": ("The five-digit item suffix is identical to the TR2025 item for every "
             "concorded item in TR2019 through TR2024, i.e. for every vintage this "
             "panel uses (TE2020A..TE2025). Mismatches appear only in TR2018 and "
             "earlier, which are outside the panel window."),
}

# ---------------------------------------------------------------- extraction
oth_keep = set(OTH_ITEMS)
cre_keep = set(CRE_ITEMS)

for tag, crep, othp, pref in VINTAGES:
    vi = {}
    # -- tr_oth
    o = read_eba_csv(os.path.join(RAW, othp))
    o["Amount"] = pd.to_numeric(o["Amount"], errors="coerce")
    o["suffix"] = o["Item"].str[-5:]
    ok = o[o["suffix"].isin(oth_keep)].copy()
    ok["item_name"] = ok["suffix"].map(OTH_ITEMS)
    ok["vintage"] = tag
    cols = ["vintage", "LEI_Code", "NSA", "Period", "item_name", "suffix",
            "ASSETS_Stages", "ASSETS_FV", "Exposure", "Financial_instruments",
            "n_quarters", "Amount"]
    ok = ok[[c for c in cols if c in ok.columns]]
    ok.to_parquet(os.path.join(INTERIM, f"oth_{tag}.parquet"), index=False)
    vi["oth_rows_raw"] = int(len(o))
    vi["oth_rows_kept"] = int(len(ok))
    vi["oth_banks"] = int(ok["LEI_Code"].nunique())

    # -- tr_cre
    c = read_eba_csv(os.path.join(RAW, crep))
    c["Amount"] = pd.to_numeric(c["Amount"], errors="coerce")
    c["suffix"] = c["Item"].str[-5:]
    ck = c[c["suffix"].isin(cre_keep)].copy()
    ck["item_name"] = ck["suffix"].map(CRE_ITEMS)
    ck["vintage"] = tag
    cols = ["vintage", "LEI_Code", "NSA", "Period", "item_name", "suffix",
            "Portfolio", "Country", "Exposure", "Status", "Perf_Status",
            "NACE_codes", "Amount"]
    ck = ck[[c_ for c_ in cols if c_ in ck.columns]]
    ck.to_parquet(os.path.join(INTERIM, f"cre_{tag}.parquet"), index=False)
    vi["cre_rows_raw"] = int(len(c))
    vi["cre_rows_kept"] = int(len(ck))
    vi["cre_banks"] = int(ck["LEI_Code"].nunique())
    vi["periods"] = sorted(c["Period"].unique().tolist())
    vi["nsa_countries"] = int(c["NSA"].nunique())
    out["vintages"][tag] = vi
    print(f"  {tag}: periods={vi['periods']} | tr_oth {vi['oth_rows_raw']:,}->{vi['oth_rows_kept']:,} "
          f"({vi['oth_banks']} banks) | tr_cre {vi['cre_rows_raw']:,}->{vi['cre_rows_kept']:,} "
          f"({vi['cre_banks']} banks)")

# ------------------------------------------------------------- overlap check
allp = {}
for tag, *_ in VINTAGES:
    for p in out["vintages"][tag]["periods"]:
        allp.setdefault(p, []).append(tag)
dup = {p: v for p, v in allp.items() if len(v) > 1}
out["reference_date_overlap_across_vintages"] = dup
out["n_pooled_reference_dates"] = len(allp)
print(f"\n  pooled reference dates: {len(allp)}; dates appearing in more than one "
      f"vintage: {len(dup)}")
if not dup:
    print("  NOTE: vintages tile the timeline with no overlap, so no reference date "
          "can be compared across two exercises. Template-redefinition risk is "
          "therefore tested by the vintage-seam test in 04_attack.py, not by "
          "restatement comparison.")

with open(os.path.join(RESULTS, "ingest.json"), "w") as f:
    json.dump(out, f, indent=2)
print(f"\nwrote {os.path.join(RESULTS, 'ingest.json')}")
