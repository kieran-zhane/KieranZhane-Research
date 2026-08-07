#!/usr/bin/env python3
"""01_download.py -- UK-2 backward-priced revenue rigidity and supplier failure

Downloads the REAL public datasets used by the paper:

1. Ofgem Data Portal chart data (served by everviz at
   https://app.everviz.com/inject/{chart_id}/ — the same endpoint the
   ofgem.gov.uk data-portal pages load their interactive charts from;
   chart ids were extracted from the data-portal page HTML
   [data-js-chart-modal-data attributes]):

   -7wWeiqwF  Number of active domestic suppliers by fuel type (GB), quarterly
   KcdezkehJ  Supplier entries and exits in the domestic retail market (GB), quarterly
   n9WSDfgxc  Electricity Prices: Day Ahead Baseload Contracts - Monthly Average (GB), GBP/MWh
   YFsS4g98P  Gas Prices: Day Ahead Contracts - Monthly Average (GB), p/therm
   RbkixPAU1  Spark and dark spreads (GB), monthly, GBP/MWh
   lVeuoASKI  Costs included in price cap level: Direct Debit, Jan 2019 - Sep 2026 (GBP/yr, typical dual fuel)
   NKlKhEial  Costs included in price cap level: prepayment (incl. 2017-18 safeguard cap)
   qRvAxIgho  Prepayment price cap and prices since January 2016 (GB)

2. Wikipedia (MediaWiki API) infobox 'founded' years for named suppliers
   (used for entry-cohort construction 'where possible').

Every payload is stored raw under data/raw/ and its URL, retrieval time and
sha256 recorded in data/raw/MANIFEST.md.
"""
import datetime
import hashlib
import json
import pathlib
import re
import sys

import requests

ROOT = pathlib.Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
EVERVIZ_DIR = RAW / "everviz"
EVERVIZ_DIR.mkdir(parents=True, exist_ok=True)

UA = {"User-Agent": "Mozilla/5.0 (research pipeline; academic use; contact: kieranzhane@gmail.com)"}

CHARTS = {
    "-7wWeiqwF": ("ofgem_active_domestic_suppliers.csv",
                  "Number of active domestic suppliers by fuel type (GB) - Ofgem data portal, retail market indicators"),
    "KcdezkehJ": ("ofgem_supplier_entries_exits.csv",
                  "Supplier entries and exits in the domestic energy retail market (GB) - Ofgem data portal"),
    "n9WSDfgxc": ("ofgem_elec_day_ahead_monthly.csv",
                  "Electricity Prices: Day Ahead Baseload Contracts - Monthly Average (GB), GBP/MWh - Ofgem data portal, wholesale market indicators"),
    "YFsS4g98P": ("ofgem_gas_day_ahead_monthly.csv",
                  "Gas Prices: Day Ahead Contracts - Monthly Average (GB), p/therm - Ofgem data portal, wholesale market indicators"),
    "RbkixPAU1": ("ofgem_spark_dark_spreads.csv",
                  "Spark and dark spreads (GB), monthly, GBP/MWh - Ofgem data portal, wholesale market indicators"),
    "lVeuoASKI": ("ofgem_cap_costs_direct_debit.csv",
                  "Costs included in price cap level: payment by Direct Debit, Jan 2019 - Sep 2026 - Ofgem data portal"),
    "NKlKhEial": ("ofgem_cap_costs_prepayment.csv",
                  "Costs included in price cap level: payment by prepayment (incl. 2017-18 safeguard cap periods) - Ofgem data portal"),
    "qRvAxIgho": ("ofgem_prepayment_cap_prices.csv",
                  "Prepayment price cap and prices since January 2016 (GB) - Ofgem data portal"),
}

# Suppliers to look up on Wikipedia for a 'founded' year (entry cohort, where possible)
WIKI_TITLES = [
    # failed / SoLR suppliers
    "Bulb Energy", "Avro Energy", "Iresa", "Spark Energy", "Economy Energy",
    "Extra Energy", "Together Energy", "Pure Planet", "Igloo Energy",
    "People's Energy", "Utility Point", "Green Network Energy", "Tonik Energy",
    "GB Energy", "Our Power", "Solarplicity", "Toto Energy",
    "Green (energy supplier)", "Zog Energy", "Orbit Energy", "Yorkshire Energy",
    "Breeze Energy", "Eversmart Energy", "GnERGY", "Simplicity Energy",
    "Future Energy (company)", "Usio Energy", "OneSelect", "Brilliant Energy",
    "Effortless Energy", "Daligas", "Goto Energy", "Symbio Energy",
    "Enstroga", "Whoop Energy", "Rebel Energy", "Tomato Energy",
    "Bristol Energy", "Robin Hood Energy", "Co-op Energy", "Flow Energy",
    "Green Star Energy", "ISupplyEnergy", "Npower (United Kingdom)",
    # survivors / majors
    "Octopus Energy", "OVO Energy", "So Energy", "Good Energy", "Ecotricity",
    "Utilita Energy", "Utility Warehouse", "British Gas", "EDF Energy",
    "E.ON UK", "E.ON Next", "ScottishPower", "SSE Energy Services",
    "Shell Energy", "First Utility", "Outfox the Market", "Green Energy UK",
    "Fuse Energy", "Boost Power",
    # alternate titles for pages that miss under the names above
    "Ovo Energy", "Utilita", "SSE plc", "Economy Energy", "GB Energy Supply",
    "Together Energy (company)", "So Energy (company)", "Iresa Limited",
    "Green.energy", "Utility Point (company)", "E.ON SE",
]

manifest_rows = []


def sha256(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def log(url, path, note):
    manifest_rows.append({
        "url": url,
        "file": str(path.relative_to(ROOT)),
        "retrieved_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "sha256": sha256(path.read_bytes()),
        "note": note,
    })


def fetch_everviz():
    for cid, (csv_name, desc) in CHARTS.items():
        url = f"https://app.everviz.com/inject/{cid}/"
        r = requests.get(url, headers=UA, timeout=60)
        r.raise_for_status()
        raw_path = EVERVIZ_DIR / f"inject_{cid}.js"
        raw_path.write_bytes(r.content)
        log(url, raw_path, f"everviz inject payload for Ofgem data-portal chart: {desc}")
        m = re.search(r"var options = (\{.*?\});\s*\n", r.text, re.S)
        if not m:
            print(f"ERROR: no options JSON in {cid}", file=sys.stderr)
            continue
        opts = json.loads(m.group(1))
        csv_text = opts.get("data", {}).get("csv", "")
        title = re.sub(r"<[^>]+>", "", opts.get("title", {}).get("text", "")).strip()
        out = RAW / csv_name
        out.write_text(csv_text, encoding="utf-8")
        log(url, out, f"CSV extracted from chart options. Chart title: '{title}'. {desc}")
        print(f"{cid} -> {csv_name}: {len(csv_text.splitlines())} rows | {title}")


def fetch_wikipedia_founded():
    """Query the MediaWiki API for infobox 'founded'/'foundation' years."""
    api = "https://en.wikipedia.org/w/api.php"
    results = {}
    raw_store = {}
    for i in range(0, len(WIKI_TITLES), 20):
        batch = WIKI_TITLES[i:i + 20]
        params = {
            "action": "query", "prop": "revisions", "rvprop": "content",
            "rvslots": "main", "format": "json", "redirects": 1,
            "titles": "|".join(batch),
        }
        r = requests.get(api, params=params, headers=UA, timeout=60)
        r.raise_for_status()
        data = r.json()
        raw_store[f"batch_{i}"] = {"url": r.url, "data": data}
        redirects = {rd["from"]: rd["to"] for rd in data.get("query", {}).get("redirects", [])}
        norm = {n["from"]: n["to"] for n in data.get("query", {}).get("normalized", [])}
        title_map = {}
        for t in batch:
            t2 = norm.get(t, t)
            t2 = redirects.get(t2, t2)
            title_map[t2] = t
        for page in data.get("query", {}).get("pages", {}).values():
            orig = title_map.get(page.get("title"), page.get("title"))
            if "missing" in page:
                results[orig] = {"page": None, "founded_year": None}
                continue
            try:
                text = page["revisions"][0]["slots"]["main"]["*"]
            except (KeyError, IndexError):
                results[orig] = {"page": page.get("title"), "founded_year": None}
                continue
            m = re.search(r"\|\s*(?:founded|foundation|founding)\s*=\s*([^\n]*)", text, re.I)
            year = None
            if m:
                ym = re.search(r"(19|20)\d{2}", m.group(1))
                if ym:
                    year = int(ym.group(0))
            if year is None:
                # fall back: 'established in YYYY' / 'founded in YYYY' in lead
                m2 = re.search(r"(?:founded|established|launched)\s+(?:in\s+|in\s+\w+\s+)?((?:19|20)\d{2})", text[:4000], re.I)
                if m2:
                    year = int(m2.group(1))
            results[orig] = {"page": page.get("title"), "founded_year": year}
    out = RAW / "wikipedia_founded_years.json"
    out.write_text(json.dumps({"results": results}, indent=1), encoding="utf-8")
    log(api, out, "MediaWiki API query (action=query&prop=revisions) for supplier infobox founded years; parsed from wikitext")
    raw_out = RAW / "wikipedia_api_raw.json"
    raw_out.write_text(json.dumps(raw_store)[:2_000_000], encoding="utf-8")
    log(api, raw_out, "Raw MediaWiki API responses (truncated at 2MB) for audit")
    found = {k: v["founded_year"] for k, v in results.items() if v["founded_year"]}
    print(f"Wikipedia founded years parsed: {len(found)}/{len(WIKI_TITLES)}")
    for k, v in sorted(found.items()):
        print(f"  {k}: {v}")


def write_manifest():
    p = RAW / "MANIFEST.md"
    lines = ["# Data manifest — UK-2 supplier failure",
             "",
             "All files retrieved by `code/01_download.py` (this table is regenerated on each run)",
             "and `code/01b_compile_events.py` (event-source URLs listed in supplier_failures.csv itself).",
             "",
             "| file | source URL | retrieved (UTC) | sha256 | note |",
             "|---|---|---|---|---|"]
    for r in manifest_rows:
        lines.append(f"| {r['file']} | {r['url']} | {r['retrieved_utc']} | {r['sha256'][:16]}… | {r['note']} |")
    lines += [
        "",
        "## Provenance notes",
        "",
        "- **Ofgem data portal**: the interactive charts on",
        "  https://www.ofgem.gov.uk/energy-data-and-research/data-portal/retail-market-indicators and",
        "  https://www.ofgem.gov.uk/news-and-insight/data/data-portal/wholesale-market-indicators",
        "  are rendered by everviz; chart ids appear in the page HTML (`data-js-chart-modal-data`).",
        "  The inject payload contains the exact CSV the portal's own 'download data' feature serves.",
        "  Licence: Open Government Licence v3 (Ofgem public data).",
        "- **Gas day-ahead prices** are in p/therm (NBP day-ahead); electricity in GBP/MWh (GB day-ahead baseload).",
        "- **supplier_failures.csv**: compiled by 01b_compile_events.py; every row carries the URLs of the",
        "  fetched sources that corroborate it (>= 2 independent sources for every 2021-22 failure).",
        "- **Wikipedia founded years**: parsed from infoboxes via the MediaWiki API; year-level precision only;",
        "  used solely for entry-cohort assignment 'where possible'.",
    ]
    p.write_text("\n".join(lines), encoding="utf-8")
    print(f"manifest written: {p} ({len(manifest_rows)} entries)")


if __name__ == "__main__":
    fetch_everviz()
    fetch_wikipedia_founded()
    write_manifest()
