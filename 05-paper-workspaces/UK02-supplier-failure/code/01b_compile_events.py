#!/usr/bin/env python3
"""01b_compile_events.py — compile the GB energy supplier failure event list (2016-2025).

The event rows below were compiled by cross-reading five independently
published failure lists plus Ofgem's own press releases / guidance pages
(all listed in SOURCES). This script:

  1. re-fetches and archives every source page it can reach (data/raw/sources/),
     recording HTTP status + sha256 in the manifest appendix;
  2. validates that every 2021-22 failure is corroborated by >= 2 sources;
  3. attaches Wikipedia 'founded' years (from 01_download.py output) where possible;
  4. writes data/raw/supplier_failures.csv  (one row per failure event), and
     data/raw/supplier_census_named.csv     (named supplier spells: failures +
     trade-sale exits + survivors, for the supplier-level survival analysis).

Date conventions: `failure_date` is the date the supplier ceased trading as
reported by the sources (SoLR appointment usually follows within ~a week;
Bulb's date is the special-administration court order, 24 Nov 2021).
Where sources disagree by a few days the modal/most-authoritative date is
used and the discrepancy noted in `notes`.
"""
import csv
import datetime
import hashlib
import json
import pathlib
import re

import requests

ROOT = pathlib.Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
SRC_DIR = RAW / "sources"
SRC_DIR.mkdir(parents=True, exist_ok=True)

UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (research pipeline, academic use)"}

SOURCES = {
    "TES":  "https://www.theenergyshop.com/guides/which-energy-suppliers-have-gone-bust",
    "ES":   "https://www.energyscanner.com/which-energy-suppliers-have-gone-bust/",
    "AS":   "https://www.aquaswitch.co.uk/which-energy-suppliers-have-gone-bust/",
    "CH":   "https://www.choose.co.uk/energy/guide/energy-crisis-2021/",
    "BEUK": "https://www.businessenergyuk.com/failed-energy-companies/",
    "OFG-GBE":    "https://www.ofgem.gov.uk/guidance/gb-energy-supply-customers-your-questions-new-supplier-co-operative-energy",
    "OFG-SOLAR":  "https://www.ofgem.gov.uk/press-release/ofgem-appoints-edf-energy-take-customers-solarplicity",
    "OFG-TOTO":   "https://www.ofgem.gov.uk/press-release/ofgem-appoints-edf-energy-take-customers-toto-energy",
    "OFG-REBEL":  "https://www.ofgem.gov.uk/press-release/ofgem-protects-customers-rebel-energy",
    "OFG-TOMATO": "https://www.ofgem.gov.uk/press-release/ofgem-protects-customers-tomato-energy",
    "CENT-REBEL":  "https://www.centrica.com/media-centre/news/2025/british-gas-to-supply-customers-of-rebel-energy/",
    "CENT-TOMATO": "https://www.centrica.com/media-centre/news/2025/british-gas-steps-in-to-rescue-customers-of-collapsed-tomato-energy/",
}

# ---------------------------------------------------------------------------
# Failure events. domestic=False marks non-domestic-only suppliers (kept in the
# CSV, excluded from the domestic survival analysis). customers = approximate
# domestic customer count at failure as reported by the cited sources.
# ---------------------------------------------------------------------------
E = lambda **kw: kw
EVENTS = [
    E(name="GB Energy Supply", date="2016-11-26", customers=160000, solr="Co-operative Energy",
      typ="SoLR", domestic=True, src=["ES", "BEUK", "OFG-GBE"], notes=""),
    E(name="Future Energy", date="2018-01-25", customers=10000, solr="Green Star Energy",
      typ="SoLR", domestic=True, src=["ES", "TES"],
      notes="TES lists a later date (13/09/2018) and 170,000 customers; ES date/count used (25 Jan 2018, 10,000)"),
    E(name="National Gas and Power", date="2018-07-25", customers=None, solr="Hudson Energy",
      typ="SoLR", domestic=False, src=["TES", "BEUK"],
      notes="non-domestic supplier; customer count conflicts across sources (80 vs 22,000)"),
    E(name="Iresa", date="2018-07-27", customers=90000, solr="Octopus Energy",
      typ="SoLR", domestic=True, src=["ES", "TES", "BEUK"], notes="TES lists 13/09/2018; ES/BEUK July 2018 used"),
    E(name="Gen4U", date="2018-09-13", customers=500, solr="Octopus Energy",
      typ="SoLR", domestic=True, src=["ES", "TES"], notes=""),
    E(name="Usio Energy", date="2018-10-15", customers=7000, solr="First Utility",
      typ="SoLR", domestic=True, src=["ES", "TES", "BEUK"], notes=""),
    E(name="Extra Energy", date="2018-11-21", customers=108000, solr="Scottish Power",
      typ="SoLR", domestic=True, src=["ES", "TES", "BEUK"], notes=""),
    E(name="Spark Energy", date="2018-12-10", customers=290000, solr="OVO Energy",
      typ="SoLR", domestic=True, src=["ES", "TES", "BEUK"],
      notes="announced difficulties Nov 2018 (BEUK); ES/TES SoLR date 10 Dec 2018 used"),
    E(name="One Select", date="2018-12-10", customers=36000, solr="Together Energy",
      typ="SoLR", domestic=True, src=["ES", "TES", "BEUK"], notes=""),
    E(name="Economy Energy", date="2019-01-08", customers=235000, solr="OVO Energy",
      typ="SoLR", domestic=True, src=["ES", "TES", "BEUK"], notes=""),
    E(name="Our Power", date="2019-01-25", customers=31000, solr="Utilita",
      typ="SoLR", domestic=True, src=["ES", "TES", "BEUK"], notes=""),
    E(name="Brilliant Energy", date="2019-03-11", customers=17000, solr="SSE",
      typ="SoLR", domestic=True, src=["ES", "TES", "BEUK"], notes=""),
    E(name="Cardiff Energy Supply", date="2019-08-09", customers=800, solr="SSE",
      typ="SoLR", domestic=True, src=["ES", "TES", "BEUK"], notes=""),
    E(name="Solarplicity", date="2019-08-13", customers=7500, solr="EDF Energy",
      typ="SoLR", domestic=True, src=["OFG-SOLAR", "BEUK", "ES"],
      notes="Ofgem press release: EDF appointed, effective 17 Aug 2019; ES/TES wrongly list SSE as SoLR"),
    E(name="Eversmart Energy", date="2019-09-06", customers=29000, solr="Utilita",
      typ="SoLR", domestic=True, src=["ES", "TES", "BEUK"], notes=""),
    E(name="Uttily Energy", date="2019-10-15", customers=None, solr="Total Gas & Power",
      typ="SoLR", domestic=False, src=["TES", "BEUK"],
      notes="non-domestic supplier (aka Rutherford), ~280 business customers"),
    E(name="Toto Energy", date="2019-10-23", customers=134000, solr="EDF Energy",
      typ="SoLR", domestic=True, src=["OFG-TOTO", "ES", "BEUK"], notes="TES lists 18/12/2019; Ofgem/ES date used"),
    E(name="Breeze Energy", date="2019-12-18", customers=18000, solr="British Gas",
      typ="SoLR", domestic=True, src=["ES", "TES", "BEUK"], notes=""),
    E(name="GnERGY", date="2020-03-18", customers=9000, solr="Bulb Energy",
      typ="SoLR", domestic=True, src=["TES", "BEUK"], notes=""),
    E(name="Effortless Energy", date="2020-09-03", customers=2500, solr="Octopus Energy",
      typ="SoLR", domestic=True, src=["ES", "TES", "BEUK"], notes="traded as Go Effortless Energy"),
    E(name="Tonik Energy", date="2020-10-06", customers=130000, solr="Scottish Power",
      typ="SoLR", domestic=True, src=["ES", "TES", "BEUK"], notes=""),
    E(name="Yorkshire Energy", date="2020-12-02", customers=74000, solr="Scottish Power",
      typ="SoLR", domestic=True, src=["ES", "TES", "BEUK"], notes=""),
    E(name="Green Network Energy", date="2021-01-27", customers=360000, solr="EDF Energy",
      typ="SoLR", domestic=True, src=["ES", "TES", "AS", "CH", "BEUK"], notes=""),
    E(name="Simplicity Energy", date="2021-01-27", customers=50000, solr="British Gas Evolve",
      typ="SoLR", domestic=True, src=["ES", "TES", "AS", "CH", "BEUK"], notes=""),
    E(name="Hub Energy", date="2021-08-09", customers=6000, solr="E.ON Next",
      typ="SoLR", domestic=True, src=["TES", "AS", "CH", "BEUK"], notes="plus ~9,000 non-domestic customers"),
    E(name="PFP Energy", date="2021-09-07", customers=82000, solr="British Gas",
      typ="SoLR", domestic=True, src=["ES", "TES", "AS", "CH", "BEUK"], notes="plus ~5,600 non-domestic"),
    E(name="MoneyPlus Energy", date="2021-09-07", customers=9000, solr="British Gas",
      typ="SoLR", domestic=True, src=["ES", "TES", "AS", "CH", "BEUK"], notes=""),
    E(name="People's Energy", date="2021-09-14", customers=350000, solr="British Gas",
      typ="SoLR", domestic=True, src=["ES", "TES", "AS", "CH", "BEUK"], notes="plus ~1,000 non-domestic"),
    E(name="Utility Point", date="2021-09-14", customers=220000, solr="EDF Energy",
      typ="SoLR", domestic=True, src=["ES", "TES", "AS", "CH", "BEUK"], notes=""),
    E(name="Green Supplier Limited", date="2021-09-22", customers=255000, solr="Shell Energy",
      typ="SoLR", domestic=True, src=["ES", "TES", "AS", "CH", "BEUK"], notes="traded as 'Green.'"),
    E(name="Avro Energy", date="2021-09-22", customers=580000, solr="Octopus Energy",
      typ="SoLR", domestic=True, src=["ES", "TES", "AS", "CH", "BEUK"],
      notes="count conflict: 580,000 (ES/TES/AS/CH) vs 600,000 (BEUK); majority value used"),
    E(name="Igloo Energy", date="2021-09-29", customers=179000, solr="E.ON Next",
      typ="SoLR", domestic=True, src=["ES", "TES", "AS", "CH", "BEUK"], notes=""),
    E(name="Symbio Energy", date="2021-09-29", customers=48000, solr="E.ON Next",
      typ="SoLR", domestic=True, src=["ES", "TES", "AS", "CH", "BEUK"], notes=""),
    E(name="ENSTROGA", date="2021-09-29", customers=6000, solr="E.ON Next",
      typ="SoLR", domestic=True, src=["ES", "TES", "AS", "CH", "BEUK"], notes=""),
    E(name="Pure Planet", date="2021-10-13", customers=235000, solr="Shell Energy",
      typ="SoLR", domestic=True, src=["ES", "TES", "AS", "CH", "BEUK"], notes=""),
    E(name="Colorado Energy", date="2021-10-13", customers=15000, solr="Shell Energy",
      typ="SoLR", domestic=True, src=["ES", "TES", "AS", "CH", "BEUK"], notes=""),
    E(name="Daligas", date="2021-10-14", customers=9000, solr="Shell Energy",
      typ="SoLR", domestic=True, src=["ES", "TES", "AS", "CH", "BEUK"], notes=""),
    E(name="GOTO Energy", date="2021-10-18", customers=22000, solr="Shell Energy",
      typ="SoLR", domestic=True, src=["ES", "TES", "AS", "CH", "BEUK"], notes=""),
    E(name="Bluegreen Energy Services", date="2021-11-01", customers=5900, solr="British Gas",
      typ="SoLR", domestic=True, src=["ES", "AS", "CH", "TES", "BEUK"], notes="TES lists 2 Nov; 1 Nov (ES/AS/CH) used"),
    E(name="Ampoweruk", date="2021-11-02", customers=600, solr="Yu Energy",
      typ="SoLR", domestic=True, src=["ES", "TES", "AS", "CH", "BEUK"], notes="~600 domestic plus ~2,000 non-domestic"),
    E(name="Omni Energy", date="2021-11-02", customers=6000, solr="Utilita",
      typ="SoLR", domestic=True, src=["ES", "TES", "AS", "CH", "BEUK"], notes="prepayment specialist"),
    E(name="MA Energy", date="2021-11-02", customers=None, solr="SmartestEnergy Business",
      typ="SoLR", domestic=False, src=["AS", "CH", "TES", "BEUK"], notes="non-domestic, ~300 business customers"),
    E(name="Zebra Power", date="2021-11-02", customers=14800, solr="British Gas",
      typ="SoLR", domestic=True, src=["ES", "TES", "AS", "CH", "BEUK"], notes=""),
    E(name="CNG Energy", date="2021-11-03", customers=None, solr="Pozitive Energy",
      typ="SoLR", domestic=False, src=["AS", "CH", "TES", "BEUK"],
      notes="non-domestic, ~41,000 business customers; TES lists 4 Nov"),
    E(name="Neon Reef", date="2021-11-16", customers=30000, solr="British Gas",
      typ="SoLR", domestic=True, src=["ES", "TES", "AS", "CH", "BEUK"], notes=""),
    E(name="Social Energy Supply", date="2021-11-16", customers=5500, solr="British Gas",
      typ="SoLR", domestic=True, src=["ES", "TES", "AS", "CH", "BEUK"], notes=""),
    E(name="Bulb Energy", date="2021-11-24", customers=1700000, solr="(special administration; acquired by Octopus Energy Dec 2022)",
      typ="special_administration", domestic=True, src=["ES", "TES", "AS", "CH", "BEUK"],
      notes="announced 22 Nov 2021; energy supply company administration order 24 Nov 2021; largest failure of the crisis; "
            "customer count conflicts across sources: 1.7m (TES/ES/BEUK) vs ~1.6m domestic (NAO, June 2022; choose.co.uk lists 1.6m + 12,000 non-domestic)"),
    E(name="Entice Energy", date="2021-11-25", customers=5400, solr="Scottish Power",
      typ="SoLR", domestic=True, src=["ES", "TES", "AS", "CH", "BEUK"], notes=""),
    E(name="Orbit Energy", date="2021-11-25", customers=65000, solr="Scottish Power",
      typ="SoLR", domestic=True, src=["ES", "TES", "AS", "CH", "BEUK"], notes=""),
    E(name="Zog Energy", date="2021-12-01", customers=11700, solr="EDF Energy",
      typ="SoLR", domestic=True, src=["ES", "TES", "AS", "CH", "BEUK"], notes=""),
    E(name="Together Energy", date="2022-01-18", customers=176000, solr="British Gas",
      typ="SoLR", domestic=True, src=["ES", "TES", "AS", "CH", "BEUK"],
      notes="includes Bristol Energy brand customers (Together bought Bristol Energy in 2020)"),
    E(name="Whoop Energy", date="2022-02-18", customers=50, solr="Yu Energy",
      typ="SoLR", domestic=True, src=["ES", "TES", "BEUK"], notes="50 domestic + 212 non-domestic customers"),
    E(name="Xcel Power", date="2022-02-18", customers=None, solr="Yu Energy",
      typ="SoLR", domestic=False, src=["TES", "AS", "BEUK"], notes="non-domestic, ~274 business customers"),
    E(name="UK Energy Incubator Hub", date="2022-07-09", customers=3000, solr="Octopus Energy",
      typ="SoLR", domestic=True, src=["AS", "BEUK", "ES"],
      notes="ES lists under brand names 'NEO Energy/Northumbria Energy'"),
    E(name="Rebel Energy", date="2025-04-01", customers=80000, solr="British Gas",
      typ="SoLR", domestic=True, src=["OFG-REBEL", "CENT-REBEL", "TES"],
      notes="~80,000 domestic + ~10,000 non-domestic; switch-over to British Gas 6 Apr 2025 (84,000 domestic per Centrica)"),
    E(name="Tomato Energy", date="2025-11-05", customers=15000, solr="British Gas",
      typ="SoLR", domestic=True, src=["OFG-TOMATO", "CENT-TOMATO", "TES"],
      notes="~15,000 domestic + ~8,000 non-domestic; SoLR appointed 10 Nov 2025, switch-over 9 Nov 2025"),
]

# ---------------------------------------------------------------------------
# Named supplier spells for the supplier-level analysis.
# entry_year comes ONLY from data/raw/wikipedia_founded_years.json (01_download).
# Trade-sale/brand exits are censoring events; end_check is a phrase that must
# appear in the (already-downloaded) Wikipedia wikitext to verify the exit.
# ---------------------------------------------------------------------------
FAILED_WIKI = {  # failure-event name -> wikipedia title with founded year
    "Spark Energy": "Spark Energy", "Solarplicity": "Solarplicity",
    "Bulb Energy": "Bulb Energy", "Extra Energy": "Extra Energy",
    "Avro Energy": "Avro Energy", "Breeze Energy": "Breeze Energy",
    "Pure Planet": "Pure Planet", "Our Power": "Our Power",
    "People's Energy": "People's Energy",
}

SURVIVORS = [  # (name, wiki title, censor_date, end_type, end_check_page, end_check_phrase)
    ("British Gas", "British Gas", "2025-12-31", "active_censor", None, None),
    ("EDF Energy", "EDF Energy", "2025-12-31", "active_censor", None, None),
    ("E.ON UK", "E.ON SE", "2025-12-31", "active_censor", None, None),
    ("ScottishPower", "ScottishPower", "2025-12-31", "active_censor", None, None),
    ("OVO Energy", "OVO Energy", "2025-12-31", "active_censor", None, None),
    ("Octopus Energy", "Octopus Energy", "2025-12-31", "active_censor", None, None),
    ("Utilita", "Utilita Energy", "2025-12-31", "active_censor", None, None),
    ("Utility Warehouse", "Utility Warehouse", "2025-12-31", "active_censor", None, None),
    ("Good Energy", "Good Energy", "2025-12-31", "active_censor", None, None),
    ("Ecotricity", "Ecotricity", "2025-12-31", "active_censor", None, None),
    ("Green Energy UK", "Green Energy UK", "2025-12-31", "active_censor", None, None),
    ("Outfox the Market", "Outfox the Market", "2025-12-31", "active_censor", None, None),
    ("Fuse Energy", "Fuse Energy", "2025-12-31", "active_censor", None, None),
    ("npower", "Npower (United Kingdom)", "2021-03-31", "trade_exit", "Npower (United Kingdom)", "E.ON"),
    ("SSE Energy Services", "SSE plc", "2020-01-15", "trade_exit", "SSE plc", "OVO"),
    ("Shell Energy (ex First Utility)", "First Utility", "2023-12-31", "trade_exit", "Shell Energy", "Octopus"),
    ("Robin Hood Energy", "Robin Hood Energy", "2020-09-30", "trade_exit", "Robin Hood Energy", "British Gas"),
    ("Bristol Energy", "Bristol Energy", "2020-09-30", "trade_exit", "Bristol Energy", "Together Energy"),
    ("Co-op Energy", "Co-op Energy", "2019-08-31", "trade_exit", "Co-op Energy", "Octopus"),
    ("Flow Energy", "Flow Energy", "2018-05-31", "trade_exit", "Flow Energy", "Co-op Energy"),
]


def sha256(b):
    return hashlib.sha256(b).hexdigest()


def archive_sources():
    rows = []
    for key, url in SOURCES.items():
        fn = SRC_DIR / (key.lower().replace("-", "_") + ".html")
        status, note = None, ""
        try:
            r = requests.get(url, headers=UA, timeout=60)
            status = r.status_code
            if r.ok:
                fn.write_bytes(r.content)
                note = f"archived {len(r.content)} bytes sha256={sha256(r.content)[:16]}…"
            else:
                note = "not archived (non-200); content was read on 2026-07-15 via assisted fetch"
        except Exception as e:  # noqa: BLE001
            status, note = "ERR", f"fetch error: {e}; content was read on 2026-07-15 via assisted fetch"
        rows.append((key, url, status, note))
        print(f"  [{status}] {key}: {note[:70]}")
    with open(RAW / "SOURCES_ARCHIVE.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["key", "url", "http_status", "note", "archived_utc"])
        ts = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
        for k, u, s, n in rows:
            w.writerow([k, u, s, n, ts])
    return dict((k, s) for k, u, s, n in rows)


def load_founded():
    j = json.loads((RAW / "wikipedia_founded_years.json").read_text())
    return {k: v["founded_year"] for k, v in j["results"].items() if v.get("founded_year")}


def load_wikitext():
    """Wikitext of every fetched page, for verifying trade-exit statements."""
    raw = json.loads((RAW / "wikipedia_api_raw.json").read_text())
    texts = {}
    for batch in raw.values():
        for page in batch["data"].get("query", {}).get("pages", {}).values():
            try:
                texts[page["title"]] = page["revisions"][0]["slots"]["main"]["*"]
            except (KeyError, IndexError):
                pass
    return texts


def main():
    print("archiving sources…")
    archive_sources()
    founded = load_founded()
    wikitext = load_wikitext()

    # -- validation ---------------------------------------------------------
    problems = []
    for ev in EVENTS:
        d = datetime.date.fromisoformat(ev["date"])
        if not (2016 <= d.year <= 2025):
            problems.append(f"{ev['name']}: date {d} outside 2016-2025")
        if not ev["src"]:
            problems.append(f"{ev['name']}: no sources")
        if 2021 <= d.year <= 2022 and len(ev["src"]) < 2:
            problems.append(f"{ev['name']}: 2021-22 failure with <2 sources")
        for s in ev["src"]:
            if s not in SOURCES:
                problems.append(f"{ev['name']}: unknown source key {s}")
    if problems:
        raise SystemExit("VALIDATION FAILED:\n" + "\n".join(problems))
    print(f"validated {len(EVENTS)} events "
          f"({sum(e['domestic'] for e in EVENTS)} domestic, "
          f"{sum(not e['domestic'] for e in EVENTS)} non-domestic-only)")

    # -- supplier_failures.csv ---------------------------------------------
    with open(RAW / "supplier_failures.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["supplier", "failure_date", "solr_appointed", "customers_domestic_approx",
                    "failure_type", "domestic_supplier", "entry_year_wikipedia",
                    "n_sources", "source_urls", "notes"])
        for ev in sorted(EVENTS, key=lambda e: e["date"]):
            wik = FAILED_WIKI.get(ev["name"])
            entry = founded.get(wik) if wik else None
            w.writerow([ev["name"], ev["date"], ev["solr"], ev["customers"] or "",
                        ev["typ"], ev["domestic"], entry or "",
                        len(ev["src"]), "; ".join(SOURCES[s] for s in ev["src"]),
                        ev["notes"]])
    print(f"wrote supplier_failures.csv ({len(EVENTS)} rows)")

    # -- named census (spells) ---------------------------------------------
    spells = []
    for ev in EVENTS:
        if not ev["domestic"]:
            continue
        wik = FAILED_WIKI.get(ev["name"])
        entry = founded.get(wik) if wik else None
        spells.append({
            "supplier": ev["name"], "entry_year": entry,
            "entry_source": f"Wikipedia infobox '{wik}'" if entry else "",
            "end_date": ev["date"], "end_type": "failure",
            "end_source": "; ".join(SOURCES[s] for s in ev["src"]),
        })
    dropped = []
    for name, wik, cend, etype, cpage, cphrase in SURVIVORS:
        entry = founded.get(wik)
        if entry is None:
            dropped.append((name, "no founded year parsed"))
            continue
        if etype == "trade_exit":
            text = wikitext.get(cpage, "")
            if cphrase not in text:
                dropped.append((name, f"exit phrase '{cphrase}' not found in fetched wikitext of '{cpage}'"))
                continue
            end_src = f"Wikipedia '{cpage}' (fetched wikitext mentions transfer to {cphrase})"
        else:
            end_src = "still active at 2025-12-31 (Ofgem active-supplier count Sep 2025: 17; right-censored)"
        spells.append({
            "supplier": name, "entry_year": entry,
            "entry_source": f"Wikipedia infobox '{wik}'",
            "end_date": cend, "end_type": etype, "end_source": end_src,
        })
    if dropped:
        print("WARNING — spells dropped from named census:")
        for n, why in dropped:
            print(f"  {n}: {why}")
    with open(RAW / "supplier_census_named.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["supplier", "entry_year", "entry_source",
                                          "end_date", "end_type", "end_source"])
        w.writeheader()
        w.writerows(sorted(spells, key=lambda s: s["end_date"]))
    n_entry = sum(1 for s in spells if s["entry_year"])
    print(f"wrote supplier_census_named.csv: {len(spells)} spells, {n_entry} with entry year")


if __name__ == "__main__":
    main()
