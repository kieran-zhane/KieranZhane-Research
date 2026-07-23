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
