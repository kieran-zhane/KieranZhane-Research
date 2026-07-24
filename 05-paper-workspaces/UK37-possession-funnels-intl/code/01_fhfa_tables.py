"""UK-37 G1: FHFA Foreclosure Prevention report tables to machine-readable.

Extracts, from the open 1Q2026 FHFA Foreclosure Prevention, Refinance and
FPM report PDF already on disk (data/raw/fhfa_fpr_1q2026.pdf):

  Table 1(i) Enterprises Combined - Mortgage Performance (# loans, 000s):
    total loans serviced, total delinquent, 30-59, 60-89, 60-plus buckets,
    quarterly 1Q22-1Q26.
  Table 4 Enterprises Combined - Home Forfeiture Actions (# loans):
    short sales, deeds-in-lieu, third-party sales, foreclosure sales,
    foreclosure starts, quarterly 1Q22-1Q26.

Every extracted row is cross-checked where the report provides an identity
(third-party + foreclosure sales = published combined row; 30-59 + 60-plus =
total delinquent). Output: data/processed/fhfa_1q2026_tables.csv and
results/fhfa_extract.json. Also computes the Enterprise-book population
funnel intensity (foreclosure sales per 1,000 60-plus-day delinquent loans)
used as a US population benchmark beside the Freddie loan-level arm.
"""

import json
import re

import fitz
import numpy as np
import pandas as pd

from common37 import RAW, PROC, RESULTS, sha16

PDF = RAW / "fhfa_fpr_1q2026.pdf"
QUARTERS = ["2022Q1", "2022Q2", "2022Q3", "2022Q4",
            "2023Q1", "2023Q2", "2023Q3", "2023Q4",
            "2024Q1", "2024Q2", "2024Q3", "2024Q4",
            "2025Q1", "2025Q2", "2025Q3", "2025Q4", "2026Q1"]
NQ = len(QUARTERS)

doc = fitz.open(PDF)
out = {"script": "01_fhfa_tables.py", "seed": 0,
       "file": PDF.name, "bytes": PDF.stat().st_size,
       "sha256_16": sha16(PDF), "pages": doc.page_count}


def page_with(title: str) -> int:
    for i in range(doc.page_count):
        if title in doc[i].get_text():
            return i
    raise RuntimeError(f"page not found: {title}")


def numbers_after(lines, label, count, start=0):
    """Return `count` numeric values following the line matching `label`.

    Values may sit one per line or many per line (the PDF mixes both), so
    every line is tokenised; a line with no numeric token ends the run once
    collection has started.
    """
    for i in range(start, len(lines)):
        if lines[i].strip().startswith(label):
            vals, j = [], i + 1
            while len(vals) < count and j < len(lines):
                toks = re.findall(r"-?\d[\d,]*(?:\.\d+)?%?",
                                  lines[j].strip())
                if toks:
                    for tk in toks:
                        vals.append(float(tk.replace(",", "")
                                          .replace("%", "")))
                elif lines[j].strip() and vals:
                    break
                j += 1
            if len(vals) < count:
                raise RuntimeError(
                    f"label '{label}': expected {count} values, got {len(vals)}")
            return vals[:count], i
    raise RuntimeError(f"label not found: {label}")


# ------------------------------------------------------- table 1(i) page
p1 = page_with("1(i) Enterprises Combined - Mortgage Performance")
lines1 = doc[p1].get_text().splitlines()
t1 = {}
for label, key in [("Total Loans Serviced", "total_loans_serviced_000"),
                   ("Total Delinquent Loans", "total_delinquent_000"),
                   ("30 - 59 Days Delinquent", "dpd_30_59_000"),
                   ("60 - 89 Days Delinquent", "dpd_60_89_000"),
                   ("60-plus-days Delinquent", "dpd_60_plus_000")]:
    vals, _ = numbers_after(lines1, label, NQ)
    t1[key] = vals

# identity: 30-59 + 60-plus = total delinquent (counts in thousands)
chk1 = np.max(np.abs(np.array(t1["dpd_30_59_000"])
                     + np.array(t1["dpd_60_plus_000"])
                     - np.array(t1["total_delinquent_000"])))
print(f"table 1(i) page {p1+1}: 5 rows x {NQ} quarters extracted; "
      f"identity |3059 + 60plus - total| max = {chk1:.0f} (thousands)")

# ------------------------------------------------------- table 4 page
p4 = page_with("4 Enterprises Combined - Home Forfeiture Actions")
lines4 = doc[p4].get_text().splitlines()
t4 = {}
# rows with a YTD column carry NQ+1 values; keep the first NQ (quarters)
for label, key in [("Short Sales", "short_sales"),
                   ("Deeds-in-lieu", "deeds_in_lieu"),
                   ("Third-party Sales", "third_party_sales"),
                   ("Foreclosure Sales", "foreclosure_sales")]:
    vals, _ = numbers_after(lines4, label, NQ + 1)
    t4[key] = vals[:NQ]

# The combined third-party & foreclosure sales row and foreclosure starts
# are typeset interleaved (36 numbers alternating pairwise after the two
# labels). Collect all numbers after the 'Third-party &' label line.
idx = next(i for i, ln in enumerate(lines4)
           if ln.strip().startswith("Third-party &"))
nums = []
for ln in lines4[idx:]:
    for tok in re.findall(r"\d[\d,]*", ln):
        nums.append(float(tok.replace(",", "")))
    if len(nums) >= 2 * (NQ + 1):
        break
pairs = nums[:2 * (NQ + 1)]
t4["third_party_and_foreclosure_sales"] = pairs[0::2][:NQ]
t4["foreclosure_starts"] = pairs[1::2][:NQ]

chk4 = np.max(np.abs(np.array(t4["third_party_sales"])
                     + np.array(t4["foreclosure_sales"])
                     - np.array(t4["third_party_and_foreclosure_sales"])))
print(f"table 4 page {p4+1}: 6 rows x {NQ} quarters extracted; "
      f"identity |tps + fs - combined| max = {chk4:.0f} (loans)")

# ------------------------------------------------------------------ assemble
tab = pd.DataFrame({"quarter": QUARTERS})
for k, v in {**t1, **t4}.items():
    tab[k] = v
PROC.mkdir(parents=True, exist_ok=True)
tab.to_csv(PROC / "fhfa_1q2026_tables.csv", index=False)
print(f"written: {PROC / 'fhfa_1q2026_tables.csv'}  shape={tab.shape}")

# population benchmark: completed forced sales per 1,000 60+dpd loans, annual
tab["year"] = tab["quarter"].str[:4].astype(int)
bench = {}
for y in [2022, 2023, 2024, 2025]:
    g = tab[tab["year"] == y]
    sales = float(g["third_party_and_foreclosure_sales"].sum())
    starts = float(g["foreclosure_starts"].sum())
    stock60 = float(g["dpd_60_plus_000"].mean()) * 1000.0
    bench[str(y)] = {
        "third_party_and_foreclosure_sales": sales,
        "foreclosure_starts": starts,
        "mean_60plus_dpd_stock": stock60,
        "sales_per_1000_60plus": round(1000.0 * sales / stock60, 2),
        "starts_per_1000_60plus": round(1000.0 * starts / stock60, 2),
    }
    print(f"  {y}: sales {sales:,.0f}, starts {starts:,.0f}, "
          f"mean 60+ stock {stock60:,.0f} -> "
          f"{bench[str(y)]['sales_per_1000_60plus']:.1f} sales and "
          f"{bench[str(y)]['starts_per_1000_60plus']:.1f} starts per 1,000")

out["table_1i"] = {"page": p1 + 1, "rows": list(t1.keys()),
                   "identity_max_abs_err_000": float(chk1)}
out["table_4"] = {"page": p4 + 1, "rows": list(t4.keys()),
                  "identity_max_abs_err": float(chk4)}
out["quarters"] = QUARTERS
out["population_benchmark_per_1000_60plus"] = bench
out["note"] = ("counts in table 1(i) are thousands of loans; table 4 is "
               "loans. Enterprises = Fannie Mae + Freddie Mac combined, "
               "whole conventional book (30.6-31.0m loans).")
out["pass"] = bool(chk1 <= 1.0 and chk4 <= 1.0)

RESULTS.mkdir(parents=True, exist_ok=True)
with open(RESULTS / "fhfa_extract.json", "w") as f:
    json.dump(out, f, indent=1)
print(f"written: {RESULTS / 'fhfa_extract.json'}  pass={out['pass']}")
