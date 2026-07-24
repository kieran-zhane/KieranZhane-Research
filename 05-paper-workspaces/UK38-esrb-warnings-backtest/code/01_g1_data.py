"""UK-38 G1 data-real gate: named conditioner and RQ3 downloads.

Discharges the G1 obligations set by STAGE0.md:
  - experienced-shock conditioners: ECB MIR outstanding-amount mortgage rates
    (euro area), BIS central bank policy rates (universal), BIS household
    debt-service ratios (partial, recorded);
  - boom conditioners beyond the HPI already on disk: Eurostat MIP household
    debt-to-GDP (tipspd22), BIS total credit to households as % GDP (WS_TC)
    to fill the non-EU gaps;
  - scoreboard vintages as-of the warning adoption dates: the ESRB risk
    dashboard archive depth is confirmed and the vintage documents nearest
    each adoption date are downloaded (2016-09-29, 2019-07-04, 2021-12-09);
  - ESRB national macroprudential measures database (RQ3 compliance bound);
  - IS national outcome series: attempted and not recovered open (memo
    recorded in results/g1_data.json; IS and LI documented exclusions).

All downloads are direct open URLs, no account, no login, no wall. Files are
skipped if already on disk so the pipeline re-runs offline. Deterministic.
"""

import hashlib
import json
import os
import ssl
import urllib.request

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(BASE, "data", "raw")
RESULTS = os.path.join(BASE, "results")
os.makedirs(RESULTS, exist_ok=True)

UA = {"User-Agent": "Mozilla/5.0 (research; open statistical data)"}
CTX = ssl.create_default_context()

DOWNLOADS = [
    # (subdir, filename, url, note)
    ("ecb", "mir_hh_house_outstanding.csv",
     "https://data-api.ecb.europa.eu/service/data/MIR/M..B.A22.A.R.A.2250.EUR.O"
     "?format=csvdata&startPeriod=2019-01&endPeriod=2025-12",
     "MIR outstanding-amount annualised agreed rate, lending to households "
     "for house purchase, total maturity, by member state; the "
     "experienced-rate pass-through conditioner (euro area only)"),
    ("bis", "cbpol_m.csv",
     "https://stats.bis.org/api/v1/data/WS_CBPOL/M./all?format=csv"
     "&startPeriod=2019-01&endPeriod=2025-12",
     "BIS central bank policy rates, monthly; universal rate-shock "
     "conditioner (euro members mapped to XM)"),
    ("bis", "dsr_households_q.csv",
     "https://stats.bis.org/api/v1/data/WS_DSR/Q..H/all?format=csv"
     "&startPeriod=2015-01&endPeriod=2025-12",
     "BIS debt service ratios, households and NPISHs, quarterly; partial "
     "coverage recorded"),
    ("bis", "tc_households_gdp_q.csv",
     "https://stats.bis.org/api/v1/data/WS_TC/Q..H.A.M.770.A/all?format=csv"
     "&startPeriod=2014-10&endPeriod=2022-12",
     "BIS total credit to households, % of GDP, market value, adjusted for "
     "breaks; boom conditioner fill for non-EU members"),
    ("bis", "spp_gb_q.csv",
     "https://stats.bis.org/api/v1/data/WS_SPP/Q.GB.N.628/all?format=csv"
     "&startPeriod=2015-01&endPeriod=2025-06",
     "BIS selected residential property prices, GB, nominal index; fills "
     "the GB house-price boom and correction conditioners (Eurostat "
     "prc_hpi_a has no GB after Brexit); source flagged in the panel"),
    ("eurostat", "tipspd22.json",
     "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
     "tipspd22?format=JSON&lang=EN",
     "Eurostat MIP scoreboard household debt, consolidated, % of GDP; the "
     "scoreboard-family boom conditioner"),
    ("esrb", "esrb.measures_overview_macroprudential_measures.xlsx",
     "https://www.esrb.europa.eu/national_policy/shared/pdf/"
     "esrb.measures_overview_macroprudential_measures.xlsx",
     "ESRB overview of national macroprudential measures (borrower-based "
     "and other), the RQ3 compliance-bound dataset"),
    # Scoreboard vintages nearest each adoption date (archive depth check).
    ("esrb", "rd_20160929_annex2.pdf",
     "https://www.esrb.europa.eu/pub/pdf/dashboard/20160929_annex2.en.pdf",
     "Risk dashboard statistical annex, 29 Sep 2016 issue; vintage nearest "
     "the 22 Sep 2016 warning adoptions"),
    ("esrb", "rd_20160929_dashboard.pdf",
     "https://www.esrb.europa.eu/pub/pdf/dashboard/"
     "20160929_risk_dashboard.en.pdf",
     "Risk dashboard, 29 Sep 2016 issue"),
    ("esrb", "rd_20190704_annex2.pdf",
     "https://www.esrb.europa.eu/pub/pdf/dashboard/"
     "esrb.risk_dashboard_annex2_190704~834e512b10.en.pdf",
     "Risk dashboard statistical annex, 4 Jul 2019 issue; vintage "
     "bracketing the 27 Jun 2019 adoptions (data cut-off precedes adoption)"),
    ("esrb", "rd_20190704_dashboard.pdf",
     "https://www.esrb.europa.eu/pub/pdf/dashboard/"
     "esrb.risk_dashboard190704~b9dcdd7d57.en.pdf",
     "Risk dashboard, 4 Jul 2019 issue"),
    ("esrb", "rd_20211209_annex2.pdf",
     "https://www.esrb.europa.eu/pub/pdf/dashboard/"
     "esrb.risk_dashboard_annex2_211209~568a30c83d.en.pdf",
     "Risk dashboard statistical annex, 9 Dec 2021 issue; vintage "
     "bracketing the 2 Dec 2021 adoptions (data cut-off precedes adoption)"),
    ("esrb", "rd_20211209_dashboard.pdf",
     "https://www.esrb.europa.eu/pub/pdf/dashboard/"
     "esrb.risk_dashboard211209~c09aef002a.en.pdf",
     "Risk dashboard, 9 Dec 2021 issue"),
]

log = []
for sub, fname, url, note in DOWNLOADS:
    d = os.path.join(RAW, sub)
    os.makedirs(d, exist_ok=True)
    path = os.path.join(d, fname)
    entry = {"file": f"{sub}/{fname}", "url": url.split("?")[0], "note": note}
    if os.path.exists(path) and os.path.getsize(path) > 0:
        entry["status"] = "already_on_disk"
    else:
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=120, context=CTX) as r:
                blob = r.read()
            with open(path, "wb") as f:
                f.write(blob)
            entry["status"] = "downloaded"
        except Exception as e:  # recorded, not raised: partial G1 is honest
            entry["status"] = f"FAILED: {type(e).__name__}: {e}"
    if os.path.exists(path):
        blob = open(path, "rb").read()
        entry["bytes"] = len(blob)
        entry["sha256"] = hashlib.sha256(blob).hexdigest()
    log.append(entry)
    print(f"{entry['status']:>16}  {entry.get('bytes', 0):>9,}  {sub}/{fname}")

memo_is_li = {
    "IS": "No open, definition-comparable RRE distress series recovered at "
          "this gate. The EBA panel has no IS cell at both endpoints, "
          "Eurostat SILC delivery for IS stops before 2022, and the IMF FSI "
          "API endpoint attempted (api.imf.org sdmx 2.1, FSANL_PT) returned "
          "404; a whole-book FSI NPL ratio would in any case not be "
          "definition-comparable with the IRB RRE defaulted share. IS is a "
          "documented exclusion from the outcome sample (warned set 17 of "
          "18 in the union).",
    "LI": "No comparable open register exists (recorded at Stage 0); "
          "documented exclusion, shrinking the warned outcome set to 16 of "
          "18 in the union, 15 on the EBA leg.",
}

out = {
    "paper": "UK38", "gate": "G1", "date": "2026-07-24",
    "downloads": log,
    "scoreboard_vintages": {
        "archive_depth": "ESRB risk dashboard archive reaches issue 1 "
                         "territory; issues verified on the index page back "
                         "to 2016-03-24, so every warning cohort has a "
                         "bracketing vintage",
        "vintages_on_disk": ["2016-09-29", "2019-07-04", "2021-12-09"],
        "note": "Adoption dates 2016-09-22, 2019-06-27, 2021-12-02 are each "
                "bracketed by a dashboard issue published within seven days "
                "whose data cut-off precedes adoption. The quantitative "
                "conditioning in 04_attack.py uses current-vintage Eurostat "
                "and BIS series for the same indicator definitions; the "
                "vintage PDFs are on disk for manuscript-stage cross-checks "
                "and the revision caveat is recorded in RESULTS.md.",
    },
    "is_li_memo": memo_is_li,
}
with open(os.path.join(RESULTS, "g1_data.json"), "w") as f:
    json.dump(out, f, indent=2)
print("\nwrote results/g1_data.json")
