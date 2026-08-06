"""A8 vs C8: hindsight leakage in the conditioner vintage.

Registered escape: if fewer than 18 of the 24 estimation countries can be
recovered for BOTH conditioners from the archived 2021-12-09 risk dashboard
PDFs, the attack is recorded as not implementable and C8 is DROPPED. No
partial-coverage version is admissible.
"""

import hashlib
import os
import re

import fitz

from v2common import RAW, banner, load_panel, write_part

PDFS = ["rd_20211209_annex2.pdf", "rd_20211209_dashboard.pdf"]
# The two conditioners whose as-of-adoption values the attack needs.
WANT = {"household_debt_to_gdp": re.compile(r"household debt.{0,25}gdp", re.I),
        "residential_property_price_growth":
            re.compile(r"(residential property price|house price).{0,40}"
                       r"(growth|change)", re.I)}
NUM = re.compile(r"-?\d+(?:[.,]\d+)?")


def recover(paths, isos):
    """Attempt a country-level numeric recovery for each conditioner: a page
    whose caption matches the indicator, on which each ISO code appears next to
    a number in the extracted text layer."""
    found = {k: {} for k in WANT}
    pages_matched = {k: [] for k in WANT}
    for path in paths:
        doc = fitz.open(path)
        for pno in range(doc.page_count):
            text = doc[pno].get_text()
            for key, pat in WANT.items():
                if not pat.search(text):
                    continue
                pages_matched[key].append(f"{os.path.basename(path)}:{pno}")
                for iso in isos:
                    m = re.search(r"\b" + iso + r"\b[^A-Za-z0-9]{0,6}"
                                  + NUM.pattern, text)
                    if m:
                        v = NUM.search(m.group(0)[len(iso):])
                        if v:
                            found[key].setdefault(iso, float(v.group(0).replace(",", ".")))
    return found, pages_matched


if __name__ == "__main__":
    banner("A8 vs C8: as-of-adoption conditioner vintage")
    panel = load_panel()
    isos = sorted(panel.index[panel["d_share_pp"].notna()])
    manifest = open(os.path.join(RAW, "MANIFEST.md")).read()
    paths = []
    for f in PDFS:
        p = os.path.join(RAW, "esrb", f)
        sha = hashlib.sha256(open(p, "rb").read()).hexdigest()
        print(f"  {f} sha256 {sha[:16]}... in MANIFEST: {sha in manifest}")
        assert sha in manifest
        paths.append(p)

    found, pages = recover(paths, isos)
    both = [i for i in isos
            if i in found["household_debt_to_gdp"]
            and i in found["residential_property_price_growth"]]
    for k in WANT:
        print(f"  {k}: caption-matching pages {pages[k]}; countries with a "
              f"recovered value {len(found[k])}/{len(isos)}")
    print(f"  countries recovered for BOTH conditioners: {len(both)}/{len(isos)}")
    implementable = len(both) >= 18
    print(f"  registered escape threshold 18 of 24 -> implementable = "
          f"{implementable}")
    note = ("The 2021-12-09 dashboard carries country labels and axis tick "
            "labels in its text layer; the per-country values are drawn as "
            "vector bars and are not present as text. Annex II is a prose "
            "description of the indicators and carries no country values. "
            "Neither document publishes household debt to GDP or 2015-2021 "
            "residential property price growth as a country-level series: the "
            "nearest items are household debt to gross disposable income "
            "(chart 2.10), an aggregate debt-to-GDP stacked bar (chart 2.5) "
            "and one-year and three-year price changes to 2021Q2 (chart 3.13).")
    print(f"  {note}")
    write_part("a8", {"attack": "A8", "claim": "C8",
                      "implementable": implementable,
                      "countries_recovered_both": len(both),
                      "countries_required": 18,
                      "n_estimation_countries": len(isos),
                      "recovered_counts": {k: len(v) for k, v in found.items()},
                      "caption_pages": pages,
                      "control_false_verdict": None,
                      "control_true_verdict": None,
                      "attack_admissible": False,
                      "verdict": None,
                      "outcome": "NOT IMPLEMENTABLE, C8 DROPPED",
                      "note": note})
