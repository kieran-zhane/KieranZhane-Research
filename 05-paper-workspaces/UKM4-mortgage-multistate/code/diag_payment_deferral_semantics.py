"""Diagnostic: is the deferral sub-state's 0.000 exit rate a definitional artefact?

Checks payment_deferral_flag semantics on raw SFLLD: value distribution, and whether
the flag, once set on a loan, ever clears (if it never clears, my state rule traps the
loan in FORB_MOD by construction and the 0.000 exit rate is manufactured, not measured).
Compares against modification_flag, where 'P' (prior period) is already excluded.
"""
import sys
from pathlib import Path

import pandas as pd

ROOT = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research")
sys.path.insert(0, str(ROOT / "05-paper-workspaces/_shared-credit-data/code"))
import gse_freddie as gf  # noqa: E402

QUARTER = sys.argv[1] if len(sys.argv) > 1 else "2020Q2"
COLS = ["loan_sequence_number", "monthly_reporting_period",
        "current_loan_delinquency_status", "modification_flag",
        "payment_deferral_flag", "borrower_assistance_status_code"]

FREDDIE_ROOT = ROOT / "02-datasets/Freddie Data"
pairs = {q.key: q for q in gf.discover_files(FREDDIE_ROOT)}
ref = pairs[QUARTER].performance
df = gf.read_performance(ref, usecols=COLS)
print(f"{QUARTER}: {len(df):,} performance rows\n")

for col in ("payment_deferral_flag", "modification_flag", "borrower_assistance_status_code"):
    vc = df[col].str.strip().str.upper().value_counts(dropna=False).head(8)
    print(f"{col} value counts:\n{vc.to_string()}\n")

pdfl = df["payment_deferral_flag"].str.strip().str.upper()
mrp = pd.to_numeric(df["monthly_reporting_period"], errors="coerce")
clds = pd.to_numeric(df["current_loan_delinquency_status"].str.strip(), errors="coerce")
d = pd.DataFrame({"lid": df["loan_sequence_number"], "mrp": mrp,
                  "pdfl": pdfl, "clds": clds}).sort_values(["lid", "mrp"])

set_loans = d.loc[d["pdfl"].isin(("Y", "P")), "lid"].unique()
print(f"loans ever deferral-flagged (Y or P): {len(set_loans):,}")
sub = d[d["lid"].isin(set_loans)]

# does the flag ever clear after being set?
g = sub.groupby("lid", sort=False)
first_set = g.apply(lambda x: x.loc[x["pdfl"].isin(("Y", "P")), "mrp"].min(),
                    include_groups=False)
after = sub.merge(first_set.rename("first_set"), left_on="lid", right_index=True)
after = after[after["mrp"] > after["first_set"]]
cleared = after.groupby("lid")["pdfl"].apply(lambda s: (~s.isin(("Y", "P"))).any())
print(f"of those with any later month, flag CLEARS later on: "
      f"{int(cleared.sum()):,}/{len(cleared):,} ({cleared.mean():.1%})")

# among months after first set, what fraction are still flagged, and are they current?
still = after["pdfl"].isin(("Y", "P"))
print(f"post-set months still flagged: {still.mean():.1%} "
      f"(n={len(after):,} post-set loan-months)")
cur_and_flagged = after[still & (after["clds"] == 0)]
print(f"post-set months BOTH flagged AND delinquency-status 0 (current): "
      f"{len(cur_and_flagged):,} ({len(cur_and_flagged)/max(len(after),1):.1%}) "
      f"<-- these are loans my rule calls FORB_MOD although the servicer calls them current")

# separate Y from P
for v in ("Y", "P"):
    n = int((sub["pdfl"] == v).sum())
    if n:
        m = sub[sub["pdfl"] == v]
        print(f"  flag=='{v}': {n:,} loan-months; of these, delinquency status 0 on "
              f"{(m['clds'] == 0).mean():.1%}")
