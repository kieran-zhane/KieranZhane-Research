# UK29 (CR-7) raw data manifest

Paper: Complained Out of Existence -- ombudsman and regulator conduct
data, redress shocks and lender exit in UK consumer credit.

All files retrieved 2026-07-21 by direct open download (no registration,
no login, no wall bypassed). Two half-yearly series. Raw payloads live in
this directory (gitignored); this MANIFEST.md is the committed record and
is duplicated at the workspace root as DATA-MANIFEST.md.

Total on disk: 12,887,143 bytes (~12.9 MB), far under the 2 GB cap.

## Series 1 -- FCA firm-specific complaints data (27 half-years, 2012 H2 to 2025 H2)

Source: Financial Conduct Authority, firm-level complaints publication,
https://www.fca.org.uk/data/complaints-data/firm-level (and the linked
previous-complaints-data page). Licence: FCA open publication, Crown
copyright, reuse permitted with attribution. Each workbook holds
per-product-group sheets (Opened, Closed, Upheld, Context) and, from
2016 H1, a dedicated Consumer Credit sheet (firm name, group, complaints
received/closed, percentage upheld), firm-level. Publication threshold: firms
reporting 500+ complaints in the half-year (main return). The Consumer Credit
sheet's table number moves across vintages ((1.7) in 2016 H1, (1.9) in
2016 H2, (1.8) from 2017 H1, unnumbered from 2020 H1), so it must be located
by name; matching the number drops periods. Rows are firm reporting periods on
firm-specific accounting windows, and a minority are twelve-month returns, so
the sheet is not a clean calendar half-year panel (see results/STAGE0.md C7).

| Period | Bytes | sha256 (first 16) | Source URL |
|---|---|---|---|
| 2012_h2 | 413,513 | c6a4b1e05982aa66 | https://www.fca.org.uk/publication/data/2012-h2-firm-level-complaints-static-web-file.xlsx |
| 2013_h1 | 1,016,880 | 5a2a1996a23aa23a | https://www.fca.org.uk/publication/data/firm-level-complaints-data-2013-h1.xlsx |
| 2013_h2 | 990,259 | 934b92b271782b71 | https://www.fca.org.uk/publication/data/firm-level-complaints-data-2013-h2.xlsx |
| 2014_h1 | 970,202 | 8b02fab301a73fdd | https://www.fca.org.uk/publication/data/firm-level-complaints-data-2014-h1.xlsx |
| 2014_h2 | 968,126 | d82333fb27afb1a9 | https://www.fca.org.uk/publication/data/firm-level-complaints-data-2014-h2.xlsx |
| 2015_h1 | 970,713 | be3bcf3dec2c225a | https://www.fca.org.uk/sites/default/files/publications/data/firm-level-complaints-data-2015-h1.xlsx |
| 2015_h2 | 954,733 | 03cbf39a3a41ed88 | https://www.fca.org.uk/publication/data/firm-level-complaints-data-2015-h2.xlsx |
| 2016_h1 | 965,042 | e82b42dd7f0a0507 | https://www.fca.org.uk/publication/data/firm-level-complaints-data-2016-h1.xlsx |
| 2016_h2 | 219,091 | 39a6ed5aa45776f6 | https://www.fca.org.uk/publication/data/firm-level-complaints-data-2016-h2_0.xlsx |
| 2017_h1 | 304,287 | bb17b0b9df89ac3f | https://www.fca.org.uk/publication/data/firm-level-complaints-data-2017-h1.xlsx |
| 2017_h2 | 331,201 | a761e4c093b540b8 | https://www.fca.org.uk/publication/data/firm-level-complaints-data-2017-h2.xlsx |
| 2018_h1 | 357,054 | 0b1897a94fc778c6 | https://www.fca.org.uk/publication/data/firm-level-complaints-data-2018-h1.xlsx |
| 2018_h2 | 311,790 | 7740f0a338b6e77a | https://www.fca.org.uk/publication/data/firm-level-complaints-data-2018-h2.xlsx |
| 2019_h1 | 293,686 | b78e1e0580e4a3e3 | https://www.fca.org.uk/publication/data/firm-level-complaints-data-2019-h1.xlsx |
| 2019_h2 | 239,183 | b9dda7b67480b3b5 | https://www.fca.org.uk/publication/data/firm-level-complaints-data-2019-h2.xlsx |
| 2020_h1 | 136,679 | 4562ae59a496d99c | https://www.fca.org.uk/publication/data/firm-level-complaints-data-2020-h1.xlsx |
| 2020_h2 | 146,012 | 7c7115b7c2d55619 | https://www.fca.org.uk/publication/data/firm-level-complaints-data-2020-h2.xlsx |
| 2021_h1 | 207,788 | 6d27176e000a16bc | https://www.fca.org.uk/publication/data/firm-level-complaints-data-2021-h1.xlsx |
| 2021_h2 | 127,101 | 8303b980ddb9cfe8 | https://www.fca.org.uk/publication/data/firm-level-complaints-data-2021-h2.xlsx |
| 2022_h1 | 137,618 | bd53e404416c027d | https://www.fca.org.uk/publication/data/firm-level-complaints-data-2022-h1.xlsx |
| 2022_h2 | 142,099 | 366aeca818ca9f70 | https://www.fca.org.uk/publication/data/firm-level-complaints-data-2022-h2.xlsx |
| 2023_h1 | 165,324 | da1c81aacd91a95e | https://www.fca.org.uk/publication/data/firm-level-complaints-data-2023-h1.xlsx |
| 2023_h2 | 147,179 | b016e164bfe97a2c | https://www.fca.org.uk/publication/data/firm-level-complaints-data-2023-h2.xlsx |
| 2024_h1 | 142,952 | fff38997961baa65 | https://www.fca.org.uk/publication/data/firm-level-complaints-data-2024-h1.xlsx |
| 2024_h2 | 130,901 | aa763117d5090f3e | https://www.fca.org.uk/publication/data/firm-level-complaints-data-2024-h2.xlsx |
| 2025_h1 | 720,069 | 904adaf8915126d8 | https://www.fca.org.uk/publication/data/firm-level-complaints-data-2025-h1.xlsx |
| 2025_h2 | 113,958 | 5e05a8b8e95a1e2e | https://www.fca.org.uk/publication/data/firm-level-complaints-data-2025-h2.xlsx |

## Series 2 -- FOS business-specific complaints data (32 half-years, 2009 H1 to 2025 H1)

Source: Financial Ombudsman Service, complaints data about named
businesses, https://www.financial-ombudsman.org.uk/data-insight/
previous-complaints-data and the individual half-yearly pages. Licence:
FOS open publication (Crown copyright / OGL-style reuse with attribution).
Each workbook holds a New-cases sheet (business name, group, total new
cases and a product-group split incl. Banking & Credit) and a Resolved
sheet (the ombudsman percentage upheld, total and by product group).
Publication threshold: businesses with 30+ new AND 30+ resolved complaints
in the half-year. Asset base URL: https://www.financial-ombudsman.org.uk/<path>.
H2 2024 not included: its page returned HTTP 404 to open clients on
2026-07-21 (see DATA-MANIFEST.md user-side note); FCA covers 2024 H2.

| Period | Bytes | sha256 (first 16) | Source path |
|---|---|---|---|
| 2009 H1 | 27,016 | d0590f950240ba47 | files/289404/Business-complaints-data-H1-2009.xlsx |
| 2009 H2 | 30,943 | f30e085b0f53ef65 | files/289403/Business-complaints-data-H2-2009.xlsx |
| 2010 H1 | 30,788 | 6efb3ec3add34217 | files/289401/Business-complaints-data-H1-2010.xlsx |
| 2010 H2 | 31,678 | 8c02780b537e4157 | files/289400/Business-complaints-data-H2-2010.xlsx |
| 2011 H1 | 32,236 | 430fbb76ddcc3f4b | files/289398/Business-complaints-data-H1-2011.xlsx |
| 2011 H2 | 32,808 | cf75c3ddb5e7a179 | files/289397/Business-complaints-data-H2-2011.xlsx |
| 2012 H1 | 33,145 | 47b3c25c8d5643f9 | files/289395/Business-complaints-data-H1-2012.xlsx |
| 2012 H2 | 35,591 | 07426e4775d0d9e6 | files/289394/Business-complaints-data-H2-2012.xlsx |
| 2013 H1 | 36,144 | 18c3072b6e01388f | files/289392/Business-complaints-data-H1-2013.xlsx |
| 2013 H2 | 37,401 | 5166b594d9e4de79 | files/289391/Business-complaints-data-H2-2013.xlsx |
| 2014 H1 | 37,467 | 4273e450a0e8521d | files/289389/Business-complaints-data-H1-2014.xlsx |
| 2014 H2 | 36,295 | 3cb2fc74b22b3f5b | files/289388/Business-complaints-data-H2-2014.xlsx |
| 2015 H1 | 37,783 | 7c62fa6f2c920a90 | files/289386/Business-complaints-data-H1-2015.xlsx |
| 2015 H2 | 38,773 | 99326c2315521687 | files/289384/Business-complaints-data-H2-2015.xlsx |
| 2016 H1 | 38,805 | e6420cc045875f7e | files/289383/Business-complaints-data-H1-2016.xlsx |
| 2016 H2 | 41,170 | ce4efd28fbd425d4 | files/289382/Business-complaints-data-H2-2016.xlsx |
| 2017 H1 | 42,176 | 067b4a89a416bdc3 | files/289196/Business-complaints-data-H1-2017.xlsx |
| 2017 H2 | 41,328 | fdfecedb4d169acd | files/289197/Business-complaints-data-H2-2017.xlsx |
| 2018 H1 | 40,700 | 215ca3da34c1edc4 | files/289194/Business-complaints-data-H1-2018.xlsx |
| 2018 H2 | 43,218 | 008c14d413f37fe1 | files/289195/Business-complaints-data-H2-2018.xlsx |
| 2019 H1 | 41,543 | 88a56f9603831b8e | files/289189/Business-complaints-data-H1-2019.xlsx |
| 2019 H2 | 43,818 | fb7786ed275bb2b1 | files/289188/Business-complaints-data-H2-2019.xlsx |
| 2020 H1 | 40,391 | 68a6bb37dc51d417 | files/284921/Business-complaints-data-H1-2020.xlsx |
| 2020 H2 | 38,881 | 0aec079ae2d0c2ae | files/295942/Business-complaints-data-H2-2020.xlsx |
| 2021 H1 | 42,256 | 9c9355c1c2833307 | files/312969/Business-complaints-data-H1-2021.xlsx |
| 2021 H2 | 40,583 | 2bdbbe81c72ed5d3 | files/323924/Business-complaints-data-H2-2021.xlsx |
| 2022 H1 | 38,262 | 992b8bda5bf468f9 | files/324042/Business-complaints-data-H1-2022.xlsx |
| 2022 H2 | 36,200 | 860f16e94ab52128 | files/324187/Business-complaints-data-H2-2022.xlsx |
| 2023 H1 | 41,915 | fb9db5c831e59e17 | files/324341/Business-complaints-data-H1-2023.xlsx |
| 2023 H2 | 40,986 | 929c88e83a63f17b | files/324426/Business-complaints-data-H2-2023.xlsx |
| 2024 H1 | 70,775 | eff9aa57bf546b87 | files/324493/Business-complaints-data-H1-2024.xlsx |
| 2025 H1 | 62,628 | 8707864e9d27d8bc | files/324668/Business-complaints-data-H1-2025.xlsx |

## Not downloaded here (covariate / context layers, named for G1)

- FCA Financial Services Register (firm status, permission-cancellation
  dates) -- free API, requires a user-side API-key registration. Exit dating
  can also be read from the complaints panel itself (last-observed period).
- Companies House accounts and administrators' reports (redress provisions
  vs impairments in the notes) -- free API, requires a user-side API key.
- Bank of England Bankstats consumer-credit aggregates (open, direct) --
  the credit-supply denominator for RQ4; pull at G1.
- FCA aggregate complaints data (open, direct, same publication) -- the
  below-threshold residual; optional context.

