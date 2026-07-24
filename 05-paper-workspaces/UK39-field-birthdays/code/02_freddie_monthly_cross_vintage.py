"""UK-39 G1: Freddie monthly naive series + cross-vintage birth confirmation.

Streams the same 27-vintage set as 01_freddie_field_matrix.py (one vintage per
origination year, Q3 preferred), with five usecols, and produces:

1. The pre-named naive demonstration series: monthly share of loan-months in an
   active borrower-assistance state (borrower_assistance_status_code in
   {F, R, T}; blank coalesced to no assistance, which is exactly what a naive
   pooled read of the file does). This is the G2 demonstration series for the
   Freddie register, fixed here BEFORE any break test is run.
2. Truth witnesses that predate the field birth: monthly share of loan-months
   90+ days delinquent (current_loan_delinquency_status numeric >= 3) and
   monthly share with a modification flag set (nonblank). Both fields are
   populated from the earliest calendar years, so they can testify whether any
   distress or loss-mitigation phenomenon moved at the assistance field's
   birth date.
3. The cross-vintage backfill/lifecycle test (G2 attack 2 input): for each
   vintage separately, the first calendar month in which each instrument field
   is populated. If the birth is a reporting-time schema event, every vintage
   old enough shows the SAME calendar month regardless of loan age; if it were
   a lifecycle or vintage artefact, the month would drift with the vintage.

Deterministic, no sampling (full performance files of the 27 vintages).
Output: results/freddie_monthly.json
"""
import json
import sys
import time
from collections import defaultdict
from pathlib import Path

import pandas as pd

ROOT = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research")
sys.path.insert(0, str(ROOT / "05-paper-workspaces/_shared-credit-data/code"))
import gse_freddie as gf  # noqa: E402

OUT = ROOT / "05-paper-workspaces/UK39-field-birthdays/results"
FREDDIE = ROOT / "02-datasets/Freddie Data"
CHUNK = 2_000_000
ASSIST_ACTIVE = {"F", "R", "T"}
INSTRUMENT_FIELDS = ["borrower_assistance_status_code", "payment_deferral_flag",
                     "estimated_loan_to_value", "delinquency_due_to_disaster"]
USECOLS = ["monthly_reporting_period", "current_loan_delinquency_status",
           "modification_flag", "borrower_assistance_status_code",
           "payment_deferral_flag", "estimated_loan_to_value",
           "delinquency_due_to_disaster"]

t0 = time.time()
pairs = {q.key: q for q in gf.discover_files(FREDDIE)}
picks = []
for yr in range(1999, 2026):
    for q in ("Q3", "Q1", "Q2", "Q4"):
        k = f"{yr}{q}"
        if k in pairs:
            picks.append(k)
            break
print(f"vintages: {len(picks)} ({picks[0]}..{picks[-1]})", flush=True)

tot = defaultdict(int)            # month -> loan-months
assist = defaultdict(int)         # month -> active-assistance loan-months
d90 = defaultdict(int)            # month -> 90+ dpd loan-months
mod = defaultdict(int)            # month -> modification-flag loan-months
assist_codes = defaultdict(int)   # global value counts of the assistance code
first_by_vintage = {}             # vintage -> field -> first populated month

for key in picks:
    ref = pairs[key].performance
    fmin = {f: None for f in INSTRUMENT_FIELDS}
    n = 0
    for chunk in pd.read_csv(
            gf._open_text(ref), sep="|", header=None,
            names=gf.PERFORMANCE_COLUMNS, usecols=USECOLS, dtype=str,
            na_filter=False, engine="c", chunksize=CHUNK):
        mrp = chunk["monthly_reporting_period"]
        for m, c in mrp.value_counts().items():
            tot[m] += int(c)
        a = chunk["borrower_assistance_status_code"]
        for v, c in a.value_counts().items():
            assist_codes[v] += int(c)
        act = a.isin(ASSIST_ACTIVE)
        for m, c in mrp[act].value_counts().items():
            assist[m] += int(c)
        dstat = pd.to_numeric(chunk["current_loan_delinquency_status"],
                              errors="coerce")
        for m, c in mrp[dstat >= 3].value_counts().items():
            d90[m] += int(c)
        for m, c in mrp[chunk["modification_flag"] != ""].value_counts().items():
            mod[m] += int(c)
        for f in INSTRUMENT_FIELDS:
            nb = chunk[f] != ""
            if nb.any():
                fm = mrp[nb].min()
                if fmin[f] is None or fm < fmin[f]:
                    fmin[f] = fm
        n += len(chunk)
    first_by_vintage[key] = dict(fmin)
    print(f"[{key}] {n:,} rows  ({time.time()-t0:.0f}s)  first: "
          f"{ {f: fmin[f] for f in INSTRUMENT_FIELDS} }", flush=True)

months = sorted(m for m in tot if m.isdigit())
out = {
    "vintages": picks,
    "series_definition": {
        "naive_assistance_share": "loan-months with borrower_assistance_status_code in {F,R,T} over all loan-months, per monthly_reporting_period; blank coalesced to no assistance (the naive pooled read)",
        "witness_d90_share": "loan-months with current_loan_delinquency_status >= 3 over all loan-months",
        "witness_mod_share": "loan-months with modification_flag nonblank over all loan-months",
    },
    "assistance_code_value_counts": {k: v for k, v in sorted(
        assist_codes.items(), key=lambda x: -x[1])},
    "monthly": {
        "total": {m: tot[m] for m in months},
        "assist_active": {m: assist.get(m, 0) for m in months},
        "d90": {m: d90.get(m, 0) for m in months},
        "mod": {m: mod.get(m, 0) for m in months},
    },
    "first_populated_month_by_vintage": first_by_vintage,
    "elapsed_s": round(time.time() - t0, 1),
}
with open(OUT / "freddie_monthly.json", "w") as f:
    json.dump(out, f, indent=1)
print(f"\nDONE in {out['elapsed_s']}s -> results/freddie_monthly.json", flush=True)
