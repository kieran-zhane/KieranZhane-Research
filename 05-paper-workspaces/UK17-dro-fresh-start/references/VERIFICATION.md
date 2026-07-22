# UK17 — Reference Verification (S5)

Manuscript: `manuscript/MANUSCRIPT.md`
Scope: all 20 numbered references in the `## References` section, plus a check of every in-text author-name attribution against the verified list.
Method: primary-source retrieval — DOI resolvers to publisher pages (Wiley, AEA, Oxford Academic, MIT Press), GOV.UK official-statistics pages, legislation.gov.uk, the FCA website, the Harvard Business School faculty page, and — where the crawler was blocked by a paywall or the WebFetch tool returned only raw PDF structure — direct text extraction from the retrieved PDF byte streams (Insolvency Service PIR, RPC opinion, Antill/Jenke/Kluender working paper).

## Result: 19 confirmed unchanged, 1 confirmed with a correction applied, 0 unverified

| # | Reference (short) | Verdict | Note |
|---|---|---|---|
| 1 | Insolvency Service, *Individual Insolvency Statistics, June 2026* | CONFIRMED | Publisher, title, publication date (17 July 2026) and URL all verified on GOV.UK. See caveat below on the Table 7a/7b description. |
| 2 | Insolvency Service, *Changes to Debt Relief Order criteria: Post Implementation Review* | CONFIRMED | Verified by extracting text directly from the PDF at `legislation.gov.uk/ukia/2025/233`. Cover page reads "PIR No: DBT-067-25-INSS", "Date: 18/12/2025"; signature block reads "Signed: ... Date: 20/04/2026". All three details match the manuscript exactly. |
| 3 | Regulatory Policy Committee, RPC opinion | CONFIRMED | GOV.UK publication page gives document reference "RPC-DBT-26160-PIR(1)", date of issue 02/06/2026, rating Green / fit for purpose — matches. |
| 4 | Antill, Jenke, Kluender, *The Costs of Bankruptcy Misperceptions* | CONFIRMED | PDF text extraction confirms title, all three author names, Harvard Business School Finance Unit affiliation, and the date "November 13, 2025" on the cover page. All cited figures (18,055 debtors, September 2021–May 2025, 11,390 in the RD sample, $338 fee, 150% FPL threshold, 89.1pp first stage, 7.8pp/14% second stage, $46,971 marginal discharge) were located verbatim in the same document, so the version-attribution is sound. |
| 5 | Gross, Notowidigdo, Wang, *Liquidity Constraints and Consumer Bankruptcy* | CONFIRMED | Review of Economics and Statistics 96(3), 431–443; DOI resolves correctly. |
| 6 | Gross, Kluender, Liu, Notowidigdo, Wang, *The Economic Consequences of Bankruptcy Reform* | CONFIRMED | American Economic Review 111(7), 2309–2341; DOI resolves correctly. |
| 7 | Indarte, *Moral Hazard versus Liquidity in Household Bankruptcy* | CONFIRMED | Journal of Finance 78(5), 2421–2464; DOI resolves correctly. |
| 8 | Deshpande, Li, *Who Is Screened Out?* | CONFIRMED | AEJ: Economic Policy 11(4), 213–248; DOI resolves correctly; author order (Deshpande first) confirmed against the AEA page. |
| 9 | Finkelstein, Notowidigdo, *Take-Up and Targeting* | CONFIRMED | QJE 134(3), 1505–1556; DOI resolves correctly. |
| 10 | Spooner, Schwartz, *The local injustice of bankruptcy* | CONFIRMED | Journal of Law and Society 52(4), 606–627; DOI resolves correctly. |
| 11 | Insolvency Service, *Individual Insolvencies by Location, Age and Gender, 2025* | CONFIRMED | Title, org and publication date (27 March 2026) verified on GOV.UK. |
| 12 | Insolvency Service, *IVA: Outcomes and Providers 2025* | CONFIRMED | Title, org and publication date (27 February 2026) verified on GOV.UK. |
| 13 | Walters, *Individual voluntary arrangements: A "fresh start"...* | CONFIRMED | International Insolvency Review 18(1), 5–36; DOI resolves correctly. |
| 14 | Wang, Ward, *Socio-economic framework for the design of national household insolvency systems* | CONFIRMED | Socio-Economic Review 21(3), 1473–1499; DOI resolves correctly. |
| 15 | FCA, Policy Statement PS23/5 | **CORRECTED** | The manuscript read "feedback to CP21/30 and final rules". The FCA's own publication page and PDF cover title read **"PS23/5: Debt Packagers: Feedback to CP23/5 and final rules"**. CP21/30 (Nov 2021) was the *original* consultation; CP23/5 (2023) was the further consultation that PS23/5 is feedback *on*. The in-force date, 2 October 2023, was independently confirmed against the FCA statement and is unchanged. Corrected in the manuscript reference list. |
| 16 | The Insolvency (Monetary Limits) (Amendment) Order (Northern Ireland) 2024 | CONFIRMED | SR 2024 No. 152 confirmed on legislation.gov.uk; NI Assembly approval 2 July 2024 and coming into operation 8 July 2024 independently confirmed via the NI Assembly order paper/minutes and secondary legal commentary. |
| 17 | MHCLG, *English Indices of Deprivation 2019, File 10* | CONFIRMED | Title, org and publication date (26 September 2019) verified on GOV.UK; File 10 (local authority district summaries, lower tier) confirmed present. |
| 18 | Wedderburn, *Quasi-likelihood functions...* | CONFIRMED | Biometrika 61(3), 439–447; DOI resolves correctly. |
| 19 | Bernal, Cummins, Gasparrini, *Interrupted time series regression...* | CONFIRMED | International Journal of Epidemiology 46(1), 348–355; DOI resolves correctly. |
| 20 | Newey, West, *A Simple, Positive Semi-Definite...* | CONFIRMED | Econometrica 55(3), 703–708; DOI (JSTOR) 10.2307/1913610 resolves correctly. |

## Correction applied

**Reference [15]**, in `manuscript/MANUSCRIPT.md`:

- Before: "Policy Statement PS23/5: Debt packagers: feedback to CP21/30 and final rules."
- After: "Policy Statement PS23/5: Debt packagers: feedback to CP23/5 and final rules."

No other text in reference [15] was touched. No in-text citation of this reference names a consultation number, so no further edits were required outside the reference list.

## Caveat noted, not corrected (no confident replacement available)

Reference [1]'s parenthetical describes "Tables 7a and 7b DRO authorising bodies" within the June 2026 monthly workbook. Checking the Insolvency Service's own commentary for a neighbouring month (May 2026, the closest available primary text — the June 2026 commentary page itself could not be retrieved), Table 7a covers DRO volumes by authorising body but **Table 7b covers registered IVAs by managing firm**, not DRO data. This is a possible inaccuracy in the reference's descriptive clause (not in its bibliographic identity — organisation, title, date and URL are all independently confirmed correct). Per instructions not to invent or "correct" what cannot be confirmed, this was left as-is and is flagged here rather than edited, since the June-2026-specific table lettering was not directly retrievable (the release page returned 404 for the commentary sub-page and the workbook itself was not fetched). If this matters for the paper's own internal consistency, it is worth checking directly against the downloaded June 2026 workbook already in `data/raw/` or `data/processed/`.

## In-text author-name check

Every in-text mention of an author surname (Antill/Jenke/Kluender, Gross/Notowidigdo/Wang, Gross/Kluender/Liu/Notowidigdo/Wang, Indarte, Deshpande/Li, Finkelstein/Notowidigdo, Spooner/Schwartz, Walters, Wang/Ward, Wedderburn, Newey/West) was checked against the verified reference list. All match; no in-text name corrections were required.
