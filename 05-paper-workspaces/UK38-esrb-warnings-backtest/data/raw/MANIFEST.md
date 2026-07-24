# UK-38 (W3A-6) data manifest

All files retrieved 2026-07-23 by direct open download; no registration, no
login, no wall anywhere in this candidate. Total new downloads at this gate:
about 1.2 MB (well within the 2 GB cap). The EBA transparency panel (about
746 MB) is on disk from the UK-19 gate and is referenced in place, not copied.

## Downloaded at this gate

| File | Bytes | sha256 | Source URL | Licence | Coverage |
|---|---|---|---|---|---|
| esrb/warnings_index.html | 164554 | 1161b76f4a01e3481729e593d588f05828df33e181b2e737aa7415db9956ce21 | https://www.esrb.europa.eu/mppa/warnings/html/index.en.html | ESRB website reuse permitted with source acknowledgement | All ESRB warnings incl. the RRE warnings 2016 (ESRB/2016/05-12), 2019 (ESRB/2019/10-14), 2021 (ESRB/2021/12-16), with adoption and publication dates and links to the legal-act PDFs |
| esrb/recommendations_index.html | 511410 | fde39edcd687cef31391572816462fb7aeed493a7b91c1e486cafd9387844766 | https://www.esrb.europa.eu/mppa/recommendations/html/index.en.html | as above | All ESRB recommendations incl. the RRE recommendations 2019 (ESRB/2019/04-09) and 2021 (ESRB/2021/10-11) |
| eurostat/ilc_mdes06.json | 552054 | c13953003a6863378702a52ce439c4683e5533d6d7d8770fb0e884b7487b0ed9 | https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/ilc_mdes06?format=JSON&lang=EN | Eurostat open reuse (CC BY 4.0 equivalent) | EU-SILC arrears on mortgage or rent payments, pct of population, country x year 2003-2025, dims freq x hhcomp x rskpovth x unit x geo x time (analysis uses hhcomp=TOTAL, rskpovth=TOTAL) |
| eurostat/prc_hpi_a.json | 14535 | f1a39c166aee446ae0205c29175ee952707dd3d465fb6b5225b948c6fdc83f5e | https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/prc_hpi_a?format=JSON&lang=EN&purchase=TOTAL&unit=I15_A_AVG | Eurostat open reuse | House price index, annual average, 2015=100, 38 geos, 2005-2025 |

## Downloaded at the G1 gate (2026-07-24)

All by direct open download via code/01_g1_data.py; no registration, no
login, no wall. About 6.7 MB new; running total still far inside the cap.
Licences: ECB data free reuse with attribution; BIS statistics free reuse
with attribution; Eurostat open reuse; ESRB website reuse permitted with
source acknowledgement.

| File | Bytes | sha256 | Source URL (query strings in code/01_g1_data.py) |
|---|---|---|---|
| ecb/mir_hh_house_outstanding.csv | 1004852 | 3b91da550d77bfc86bfe2c4f37c35425632f362bd9925d3eab65e4f136be00ae | https://data-api.ecb.europa.eu/service/data/MIR/M..B.A22.A.R.A.2250.EUR.O |
| bis/cbpol_m.csv | 1397655 | ff14de2ac8675b4508c1b3a110756f4ce360ae8864580761ff554be0c909d04f | https://stats.bis.org/api/v1/data/WS_CBPOL/M./all |
| bis/dsr_households_q.csv | 49235 | ea4b23c7ad1905c0976510d4ef91664acc7bc10af13c426898bad35ae738a5b2 | https://stats.bis.org/api/v1/data/WS_DSR/Q..H/all |
| bis/tc_households_gdp_q.csv | 260785 | 078d86588dc808880e99b4c1318172ec7991f5c3cd8616c00855f017d1ef77ab | https://stats.bis.org/api/v1/data/WS_TC/Q..H.A.M.770.A/all |
| bis/spp_gb_q.csv | 1719 | 40540252982f8ad0bf87b83125dc9c37964683b8a60b47529fff6199791f89ae | https://stats.bis.org/api/v1/data/WS_SPP/Q.GB.N.628/all |
| eurostat/tipspd22.json | 32349 | a02a9863ae46232d94d97efad1f1ca0f45a075a9f28f42a158476be5a57bc6b5 | https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/tipspd22 |
| esrb/esrb.measures_overview_macroprudential_measures.xlsx | 379189 | 79d7d74140746cc328de84299c21fa7c149df03cd1329f23145041d4b0f88bd1 | https://www.esrb.europa.eu/national_policy/shared/pdf/esrb.measures_overview_macroprudential_measures.xlsx |
| esrb/rd_20160929_annex2.pdf | 216161 | fa0769f1f6a62f1908dc3a0f5394bb16efe09c2ed6912f838f9857d49c312f4f | https://www.esrb.europa.eu/pub/pdf/dashboard/20160929_annex2.en.pdf |
| esrb/rd_20160929_dashboard.pdf | 1050531 | e4aace1f2e4fc44bc874b6957abad816f5ad36ad0dbb1a79703b3713292e813f | https://www.esrb.europa.eu/pub/pdf/dashboard/20160929_risk_dashboard.en.pdf |
| esrb/rd_20190704_annex2.pdf | 159623 | 71a651ff690920b64f0c2479919642b248753babb82eeb9dd204c420845c633c | https://www.esrb.europa.eu/pub/pdf/dashboard/esrb.risk_dashboard_annex2_190704~834e512b10.en.pdf |
| esrb/rd_20190704_dashboard.pdf | 867508 | 299a573668e84a73c3027f2b127818dd6074483f3cee9c05150b43fd12881b03 | https://www.esrb.europa.eu/pub/pdf/dashboard/esrb.risk_dashboard190704~b9dcdd7d57.en.pdf |
| esrb/rd_20211209_annex2.pdf | 204303 | 9cd3bb384b69332d5946e83b17a009c1aea5719a87d82fb2ef78eaa3763abba2 | https://www.esrb.europa.eu/pub/pdf/dashboard/esrb.risk_dashboard_annex2_211209~568a30c83d.en.pdf |
| esrb/rd_20211209_dashboard.pdf | 1069278 | 7b6fe93fc11eaee3fdd9e722a3a7ef0eb8a7e9736cf576289bc6573776375788 | https://www.esrb.europa.eu/pub/pdf/dashboard/esrb.risk_dashboard211209~c09aef002a.en.pdf |

G1 notes.

- The scoreboard vintage documents (risk dashboard issues 2016-09-29,
  2019-07-04, 2021-12-09) each bracket a warning adoption date within seven
  days with a data cut-off preceding adoption; they are on disk as the
  as-of-vintage evidence. The quantitative conditioning in the G2 scripts
  uses current-vintage Eurostat/BIS series of the same indicator families;
  the revision caveat is recorded in RESULTS.md.
- GB house prices are filled from the BIS residential property price index
  (annual averages of the quarterly nominal series) because prc_hpi_a
  carries no GB after Brexit; source flagged per country in the panel.
- IS and LI: no open, definition-comparable RRE distress series was
  recovered (attempt log in results/g1_data.json); documented exclusions.
- data/processed/ additions: analysis_panel.csv (regenerable from
  code/02_panel.py).

## Referenced in place (not copied)

EBA EU-wide Transparency Exercise full-database CSVs, vintages TE2020-autumn
through TE2025, at ../../UK19-ifrs9-stage-discretion/data/raw/ (see that
workspace's DATA-MANIFEST.md for URLs, bytes, sha256 and licence; retrieved
2026-07-20, about 746 MB). UK-38 uses tr_cre items 2520505/2520515 pattern
(prefix varies by vintage): IRB retail exposures secured by real estate
property (Exposure class 406), original exposure and of-which defaulted, by
counterparty country (Country dimension decoded per TR_Metadata Country
sheet).

## Notes

- The Eurostat geo codes EL and UK are recoded to GR and GB in processing for
  consistency with the EBA country dimension.
- No non-English source is load-bearing at this gate; the ESRB acts are
  published in English.
- data/processed/ holds the gate outputs: eba_rre_country_quarter.csv (country
  x quarter defaulted share panel), silc_arrears_country_year.csv,
  hpi_boom_correction.csv. All regenerable from code/00_stage0.py.
