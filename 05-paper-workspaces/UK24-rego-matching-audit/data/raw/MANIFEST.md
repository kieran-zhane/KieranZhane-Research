# UK-24 (E5) data manifest

Raw files for the REGO temporal-matching audit. Retrieval date 2026-07-21
(files were fetched by an earlier interrupted run on 2026-07-20; this manifest
records them and their integrity hashes on 2026-07-21). All are public,
open-download sources; no account, login or wall was used. Raw files live in
data/raw/ and are gitignored by the root pattern (only MANIFEST.md is excepted,
so a copy of this file is saved as MANIFEST.md alongside).

Byte counts and full sha256 are the integrity record. Where the earlier run did
not preserve the exact retrieval URL, the source is named and the provenance is
flagged for reconfirmation; this is called out honestly rather than guessed.

| file | bytes | sha256 | source and coverage | licence |
|---|---|---|---|---|
| rego_fmd_2010-2011.xlsx | 2,166,945 | b9ad64fea0fd666ecc4362e3a1bad5dfca8500cc2fae075640f7871d00282fbf | Ofgem Renewables and CHP Register, Fuel Mix Disclosure REGO redemption report, 2010-11 compliance year (Apr 2010 to Mar 2011). Per supplier, per accreditation (station), per month: certificates redeemed. 26 sheets (market summary plus one per supplier). Exact retrieval URL not preserved by the interrupted run; provenance to reconfirm (Ofgem historic FMD REGO data). | Crown copyright, Open Government Licence v3 |
| fmd_2024.pdf | 133,065 | 46ba1ffd06bf7dcd11e041da4c27f8e85941080398553ddc98dd823b8b073b62 | DESNZ Fuel Mix Disclosure data table, 2023-24 disclosure year (per-supplier fuel mix percentages, carbon, waste). From the gov.uk fuel-mix-disclosure-data-tables collection. | Crown copyright, OGL v3 |
| fmd_2025.pdf | 227,356 | ab42e5f70e53663a3d6d68337592ef1ef6ea4d6556749c78151160425c30869a | DESNZ Fuel Mix Disclosure data table, 2024-25 disclosure year. Source: https://assets.publishing.service.gov.uk/media/6a0597485f39105e0848a251/fuel-mix-disclosure-data-table-2025.pdf | Crown copyright, OGL v3 |
| ofgem_fmd_letter_2025.pdf | 124,192 | fe255bf5858f742cf40a5b2d90ed894ff40feae75cef4f19e9b27ebaee9f31fb | Ofgem GB FMD REGO cover letter, 2025 cycle (procedure letter, context). ofgem.gov.uk/sites/default/files/ GB-FMD-REGO letter. | Crown copyright, OGL v3 |
| ofgem_fmd_letter_2026.pdf | 139,766 | 31deaee55e0dbcd6dbb211ae67d7bbed18406aa5a7d725621be5f9bcea8603e9 | Ofgem GB FMD REGO cover letter, 2026 cycle (procedure letter, context). ofgem.gov.uk/sites/default/files/2026-05/ GBFMD0004 supplier letter. | Crown copyright, OGL v3 |
| fmd_parent.html | 80,990 | 688a7af5a5467fa2eba43c43abe6179bb6155ba3f2c17681fd367cc2a2e5af98 | Snapshot of gov.uk /government/publications/fuel-mix-disclosure-data-table (page context, links to the current data table). | Crown copyright, OGL v3 |
| fmd_publication.html | 77,073 | 3d0006666cd40128b6e95d97de8f5a8b4ba0fb60a867366142728906a7d6e917 | Snapshot of the gov.uk FMD data table 2024-2025 publication page (page context). | Crown copyright, OGL v3 |
| elexon_bmunits_all.json | 2,102,246 | 023e8a178e7ac5c8c6585e8a024a0402cc9ce84e378f2f937166b34bac637acb | Elexon BMRS BM unit reference list, all units (3,035): national and Elexon BMU ids, fuel type, lead party, generation and demand capacity, GSP group. data.elexon.co.uk reference endpoint. | Elexon BMRS Open Data Licence |
| elexon_b1610_2026-06-15_sp20.json | 1,866,405 | fed6880a9d13a37267b65c238c49d6ab87bb090330505e90e05eebf889221689 | Elexon Insights B1610 actual generation output per BM unit, settlement date 2026-06-15, settlement period 20 (a sample half hour; 9,110 unit rows). Half-hourly metered generation truth. | Elexon BMRS Open Data Licence |
| pvlive_gsp0_2026-06-15.csv | 1,480 | 6e7cdab9c9e47e109f4a29e88203ce1d4338ee99d50ad9359805451aa35f6e49 | Sheffield Solar PV_Live GSP0 national solar outturn, half-hourly, 2026-06-15 (embedded-solar profile proxy). api.pvlive.uk GSP0. | Sheffield Solar PV_Live, open for research use |
| osuked_ids.csv | 33,967 | ce99b838b0236d0223e1a9747c0ff26a507326433d4c109c49fd0f016eb43eef | OSUKED (Open Source UK Electricity Data) Power Station Dictionary id table: 277 stations, station name to settlement BMU id plus REPD, EIC, EUTL, Wikidata ids. github.com/osuked. | Open (OSUKED, MIT / CC) |

## Notes and user-side items

- The Stage-0 blocker is data coverage, not access to any single file. The
  station-level REGO redemption-by-supplier map is on disk for exactly one
  compliance year (2010-11). The paper as specified needs at least five, ideally
  the 2018-19 to 2024-25 price-era years.
- The named user-side unblock: email renewable.enquiry@ofgem.gov.uk for
  instructions to access the Renewable Electricity Register public-report
  SharePoint (uploaded every Tuesday and Friday), from which the station-level
  issuance and redemption reports and the accredited-station register (mapping
  accreditation number to station name, capacity and technology) are downloadable
  for recent compliance years. This is a documented user-side step; the pipeline
  will not bypass it.
- Open fallback to verify: Wayback Machine captures of the decommissioned
  renewablesandchp.ofgem.gov.uk public reports (the live host is gone, its TLS
  certificate now resolving to an azureedge.net CDN wildcard).
- Tooling: the shared venv has no PDF library and installing is disallowed, so the
  FMD PDFs were not machine-parsed at Stage 0. The gov.uk FMD collection provides
  the per-supplier percentages openly at build time; no Stage-0 check depends on
  PDF text.
- Full per-file sha256 above is the integrity record; results/stage0.json carries
  the first-16 hashes and every printed Stage-0 number.
