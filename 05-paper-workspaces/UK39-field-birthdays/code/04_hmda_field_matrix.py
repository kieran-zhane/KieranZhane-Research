"""UK-39 G1: HMDA full-file field x year populated matrix (2017 pre, 2018 post).

Both DC files are read whole (they were already full files at Stage 0; this
script extends the census from the headline subset to EVERY field in each
year's schema) and produces:

1. Per-field populated share for 2017 (46 code fields) and 2018 (99 fields),
   with the Exempt token share per 2018 field (partial-exemption regime).
2. The pre-named G2 demonstration: the naive series 'share of LAR records with
   an applicant aged 62 or over' built by pooling annual files and coalescing
   a missing field to No. applicant_age_above_62 does not exist in 2017, so
   the naive 2017 value is 0 by construction; the 2018 value is computed, with
   a Wilson interval. A two-point series cannot host a break battery; the
   discontinuity magnitude IS the demonstration statistic for this register,
   recorded as such.

Deterministic, full files. Output: results/hmda_field_matrix.json
"""
import json
import math
from pathlib import Path

import pandas as pd

ROOT = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research")
RAW = ROOT / "05-paper-workspaces/UK39-field-birthdays/data/raw/hmda"
OUT = ROOT / "05-paper-workspaces/UK39-field-birthdays/results"
MISSING = {"", "NA", "N/A"}


def wilson(k: int, n: int, z: float = 1.959964):
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return round(c - h, 4), round(c + h, 4)


df17 = pd.read_csv(RAW / "hmda_2017_dc_all-records_labels.csv", dtype=str,
                   keep_default_na=False, na_filter=False)
df18 = pd.read_csv(RAW / "hmda_2018_dc_lar.csv", dtype=str,
                   keep_default_na=False, na_filter=False)

cols17 = [c for c in df17.columns if "_name" not in c and c != "agency_abbr"]
cols18 = list(df18.columns)


def matrix(df, cols):
    out = {}
    n = len(df)
    for c in cols:
        v = df[c].str.strip()
        pop = int((~v.isin(MISSING)).sum())
        ex = int((v == "Exempt").sum())
        out[c] = {"populated": pop, "share": round(pop / n, 4),
                  "exempt": ex, "exempt_share": round(ex / n, 4)}
    return out

mat17 = matrix(df17, cols17)
mat18 = matrix(df18, cols18)

# G2 demonstration: naive 62+ share, missing coalesced to No.
n17, n18 = len(df17), len(df18)
k18 = int((df18["applicant_age_above_62"].str.strip() == "Yes").sum())
age_pop_18 = mat18["applicant_age_above_62"]
lo, hi = wilson(k18, n18)
demo = {
    "series": "share of LAR records with applicant_age_above_62 == 'Yes', "
              "missing field coalesced to No (the naive pooled read)",
    "value_2017": 0.0,
    "value_2017_note": "applicant_age_above_62 absent from the 2017 schema; "
                       "the naive coalesce makes the 2017 value 0 by "
                       "construction",
    "records_2017": n17,
    "value_2018": round(k18 / n18, 4),
    "records_2018": n18,
    "count_2018_yes": k18,
    "wilson_95_2018": [lo, hi],
    "field_populated_share_2018": age_pop_18["share"],
    "manufactured_jump_pp": round(100 * k18 / n18, 2),
    "note": "two annual points cannot host a break battery; the discontinuity "
            "magnitude is the demonstration statistic for this register",
}

out = {
    "state": "DC",
    "records": {"2017": n17, "2018": n18},
    "fields": {"2017": len(cols17), "2018": len(cols18)},
    "matrix_2017": mat17,
    "matrix_2018": mat18,
    "demo_applicant_age": demo,
    "fields_2018_fully_populated": sorted(
        c for c in cols18 if mat18[c]["share"] >= 0.999),
}
with open(OUT / "hmda_field_matrix.json", "w") as f:
    json.dump(out, f, indent=1)
print(f"2017: {n17:,} records x {len(cols17)} fields; "
      f"2018: {n18:,} x {len(cols18)}")
print(f"naive 62+ share: 2017 = 0 (field absent), 2018 = {k18/n18:.4f} "
      f"[{lo}, {hi}] (n={n18:,})")
print("wrote results/hmda_field_matrix.json")
