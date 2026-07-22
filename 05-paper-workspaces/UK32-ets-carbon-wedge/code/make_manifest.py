"""Generate data/raw/MANIFEST.md for UK32 / SUS-6.

Bytes and sha256 are computed from the files on disk; source URL, retrieval
date, licence and coverage are recorded per file. Run after any download.
"""
import hashlib
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"

REG = "https://reports.view-emissions-trading-registry.service.gov.uk"
OGL = "Open Government Licence v3.0"

# (filename, source URL, retrieval date, licence, coverage)
ENTRIES = [
    ("uk_ets_compliance_emissions_surrenders_2026.xlsx",
     f"{REG}/ets-reports/section5/UK_ETS_Compliance_Report_Emissions_%26_Surrenders_2026.xlsx",
     "2026-07-21", OGL,
     "UK ETS Compliance Report, emissions and surrenders. 1,415 accounts "
     "(779 operator holding accounts, 636 aircraft operator holding accounts). "
     "Recorded emissions 2021-2026, cumulative surrenders, per-year static "
     "surrender status, NACE code and description. Regenerated daily by the "
     "Registry Administrator; this is the 2026-07-21 snapshot."),

    ("uk_ets_OHA_participants_allocations_2021.xlsx",
     f"{REG}/ets-reports/section1/uk_ets_Standard_Report_OHA_Participants_Allocations_2021_YYYYMMDD010000000.xlsx",
     "2026-07-21", OGL,
     "Operator holding account participants and allocations, scheme year 2021. "
     "784 rows with an Installation ID; allocation entitlement and allocation "
     "delivered. Filename carries the snapshot timestamp."),
    ("uk_ets_OHA_participants_allocations_2022.xlsx",
     f"{REG}/ets-reports/section1/uk_ets_Standard_Report_OHA_Participants_Allocations_2022_YYYYMMDD010000000.xlsx",
     "2026-07-21", OGL,
     "As above, scheme year 2022. 784 rows with an Installation ID."),
    ("uk_ets_OHA_participants_allocations_2023.xlsx",
     f"{REG}/ets-reports/section1/uk_ets_Standard_Report_OHA_Participants_Allocations_2023_YYYYMMDD010000000.xlsx",
     "2026-07-21", OGL,
     "As above, scheme year 2023. 784 rows with an Installation ID."),
    ("uk_ets_OHA_participants_allocations_2024.xlsx",
     f"{REG}/ets-reports/section1/uk_ets_Standard_Report_OHA_Participants_Allocations_2024_YYYYMMDD010000000.xlsx",
     "2026-07-21", OGL,
     "As above, scheme year 2024. 784 rows with an Installation ID."),
    ("uk_ets_OHA_participants_allocations_2025.xlsx",
     f"{REG}/ets-reports/section1/uk_ets_Standard_Report_OHA_Participants_Allocations_2025_YYYYMMDD010000000.xlsx",
     "2026-07-21", OGL,
     "As above, scheme year 2025. 784 rows with an Installation ID."),

    ("uk_ets_registry_transaction_list_2026.xlsx",
     f"{REG}/ets-reports/section6/20260501_UK_ETS_Registry_Transaction_List.xlsx",
     "2026-07-21", OGL,
     "UK ETS Registry transaction list to 1 May 2026. Transfer identifier, "
     "transferring and receiving account holder and type, allowances "
     "transferred, transfer type, completion date and time. Held for the RQ3 "
     "compliance-behaviour read; not used in the Stage-0 verdict."),

    ("uk_ets_allocation_table_2021_2026.xlsx",
     "https://assets.publishing.service.gov.uk/media/6a0dbcf040a9c699fd826eac/"
     "uk-ets-allocation-table-2026.xlsx",
     "2026-07-21", OGL,
     "gov.uk UK ETS Allocation Table for the 2021 to 2026 allocation period, "
     "installations. Permit ID, Installation ID, standard, NER and total "
     "allocation per year 2021-2026. Used as the independent cross-check on "
     "registry free allocation; agrees on 100% of joined rows and to the "
     "allowance on annual totals for 2021-2025."),

    ("eea_eu_ets_2005_2025_v02.zip",
     "catalogue record https://sdi.eea.europa.eu/catalogue/srv/api/records/"
     "a94a5d68-9973-4e2c-9a7a-fd7690ec3473 ; datastore "
     "https://sdi.eea.europa.eu/webdav/datastore/public/"
     "eea_t_eu-emission-trading-scheme_p_2005-2025_v02_r00",
     "2026-07-21", "EEA open data / Copernicus terms",
     "EEA EU ETS data viewer package, July 2026 release, covering 2005-2025. "
     "Ten files: ETS_Database_July_2026.xlsx, the May 2019 activity-code "
     "translation table, the background note, the data-quality note, the user "
     "manual, the ETS scope technical report, the metadata XML and a README. "
     "The three files used are copied alongside this zip with an eea_ prefix."),
    ("eea_ETS_Database_July_2026.xlsx",
     "extracted from eea_eu_ets_2005_2025_v02.zip",
     "2026-07-21", "EEA open data / Copernicus terms",
     "EU ETS verified emissions and freely allocated allowances by country, "
     "main activity code and year, from the Union Registry (EUTL). 30 "
     "countries reporting verified emissions in 2024; 31 distinct main "
     "activity codes. Includes GB 2005-2020 (the pre-Brexit UK baseline) and "
     "XI 2005-2025 (Northern Ireland, still EU-priced under the Windsor "
     "Framework)."),
    ("eea_activity_code_translation.xlsx",
     "extracted from eea_eu_ets_2005_2025_v02.zip",
     "2026-07-21", "EEA open data / Copernicus terms",
     "Translation of EU ETS main activity codes, May 2019. Needed to map the "
     "EU activity dimension onto UK NACE codes for the sector comparison."),
    ("eea_README.md",
     "extracted from eea_eu_ets_2005_2025_v02.zip",
     "2026-07-21", "EEA open data / Copernicus terms",
     "Dataset description supplied with the EEA package."),

    ("desnz_functioning_uk_carbon_market_2021_2022.pdf",
     "https://assets.publishing.service.gov.uk/media/64c251a8331a650014934cbc/"
     "functioning-of-the-uk-carbon-market.pdf",
     "2026-07-22", OGL,
     "DESNZ / UK ETS Authority, Functioning of the UK carbon market for 2021 "
     "and 2022. Carries the UKA auction outcome tables for both scheme years: "
     "16 auctions in 2021 (from 19 May) and 25 in 2022, with allowances "
     "auctioned, clearing price and revenue."),
    ("desnz_functioning_uk_carbon_market_2023.pdf",
     "https://assets.publishing.service.gov.uk/media/673b8ccffc572967fe66a9ca/"
     "functioning-of-uk-carbon-market-report-2023.pdf",
     "2026-07-22", OGL,
     "DESNZ / UK ETS Authority, Report on the functioning of the UK carbon "
     "market for 2023. Table 1 carries 25 UKA auction outcomes."),
    ("desnz_functioning_uk_carbon_market_2024.pdf",
     "https://assets.publishing.service.gov.uk/media/68ee0df182670806f9d5e00f/"
     "report-on-the-functioning-of-the-UK-carbon-market-for-2024.pdf",
     "2026-07-21", OGL,
     "DESNZ / UK ETS Authority, Report on the functioning of the UK carbon "
     "market for 2024 (published October 2025). Table 1 carries 25 UKA "
     "auction outcomes; section 7 states the published installation emissions "
     "total of 76,644,696 tCO2e used as the external validation of the "
     "registry sum. No equivalent report exists yet for scheme year 2025."),

    ("eex_eua_auction_2012_2025.zip",
     "https://www.eex.com/fileadmin/EEX/Downloads/"
     "EUA_Emission_Spot_Primary_Market_Auction_Report/Archive_Reports/"
     "emission-spot-primary-market-auction-report-2012-2025-data.zip",
     "2026-07-22", "EEX public market data, free to download without registration",
     "EEX EUA primary market auction reports, one workbook per year 2012-2025. "
     "Per-auction date, contract, status, clearing price in EUR per tCO2, "
     "auction volume, bids, bidders, revenue and the per-member-state share "
     "including Northern Ireland (XI). Extracted to data/raw/eex_extract/. "
     "Contract T3PA is the general EUA auction and EAA3 the aviation (EUAA) "
     "auction; only T3PA successful auctions are used."),
    ("eex_eua_auction_2026.xlsx",
     "https://public.eex-group.com/eex/eua-auction-report/"
     "emission-spot-primary-market-auction-report-2026-data.xlsx",
     "2026-07-22", "EEX public market data, free to download without registration",
     "EEX EUA primary market auction report for the current year 2026. Held "
     "for the build; outside the Stage-0 panel window."),

    ("ecb_gbp_per_eur_daily.csv",
     "https://data-api.ecb.europa.eu/service/data/EXR/D.GBP.EUR.SP00.A"
     "?format=csvdata&startPeriod=2021-01-01&endPeriod=2026-07-21",
     "2026-07-22", "ECB open data, free reuse with attribution",
     "ECB daily reference exchange rate, pound sterling per euro, 2021-01-04 "
     "to 2026-07-21, 1,421 observations. Used to put the EUA auction series "
     "on a sterling basis."),

    ("uka_auction_prices_2024_desnz.csv",
     "transcribed from desnz_functioning_uk_carbon_market_2024.pdf Table 1 by "
     "an earlier run",
     "2026-07-21", OGL,
     "Superseded. The Stage-0 script now parses the UKA auction tables "
     "directly from the DESNZ PDFs, so this transcription is no longer an "
     "input. Retained only because the parsed 2024 series reproduces it "
     "exactly (25 auctions, mean GBP 37.18, range GBP 32.10 to 46.92)."),
]

QUARANTINE = [
    ("quarantine/carbon_price_annual_reference.csv",
     "Hand-entered by an earlier run with no source URL. The UKA, EUA and "
     "EUR/GBP annual figures in it could not be traced to any published "
     "series, and the EUA values differ from the EEX auction record (for "
     "example 2024 EUA of EUR 65.0 against a volume-weighted EEX figure of "
     "EUR 64.75, and 2025 EUR/GBP of 0.840 against an ECB annual mean of "
     "0.8568). Moved out of the input set on 2026-07-22 and replaced by the "
     "EEX auction archive and the ECB reference rate. Do not use."),
]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    lines = [
        "# UK32 / SUS-6 raw data manifest",
        "",
        "Workspace: 05-paper-workspaces/UK32-ets-carbon-wedge.",
        "Everything below is open public data. No account was created, no login",
        "was used and no access wall was encountered or bypassed.",
        "",
        f"Manifest generated {date.today().isoformat()} by code/make_manifest.py.",
        "Bytes and sha256 are computed from the files on disk at generation time.",
        "",
    ]
    missing = []
    for name, url, retrieved, lic, coverage in ENTRIES:
        p = RAW / name
        if not p.exists():
            missing.append(name)
            continue
        lines += [
            f"## {name}",
            "",
            f"- Source: {url}",
            f"- Retrieved: {retrieved}",
            f"- Licence: {lic}",
            f"- Bytes: {p.stat().st_size:,}",
            f"- sha256: {sha256(p)}",
            f"- Coverage: {coverage}",
            "",
        ]
    lines += ["## Quarantined, not an input", ""]
    for name, why in QUARANTINE:
        p = RAW / name
        if p.exists():
            lines += [f"### {name}", "",
                      f"- Bytes: {p.stat().st_size:,}",
                      f"- sha256: {sha256(p)}",
                      f"- Reason: {why}", ""]
    if missing:
        lines += ["## Listed but absent from disk", ""]
        lines += [f"- {m}" for m in missing] + [""]

    out = RAW / "MANIFEST.md"
    out.write_text("\n".join(lines))
    print(f"wrote {out} ({len(ENTRIES) - len(missing)} files described)")
    if missing:
        print("MISSING:", missing)


if __name__ == "__main__":
    main()
