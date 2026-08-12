# Reference verification — UK-38 (ESRB warnings backtest)

Scope: all 32 numbered references in `manuscript/MANUSCRIPT.md`. Every reference
was checked against a primary source: DOI resolvers / Crossref metadata for
journal articles, the publisher landing page where Crossref alone did not give
page numbers, the ESRB's own site (cross-checked against the project's own
downloaded raw HTML/PDF/XLSX snapshots in `data/raw/esrb/` and the sha256-logged
`data/raw/MANIFEST.md`) for ESRB legal acts and reports, and the Eurostat/BIS/ECB
data portals for the open statistical series. In-text author names were checked
against the same sources. Citation numbering [1]-[32] was confirmed internally
consistent (every number 1-32 appears in the body text at least twice; no gaps,
no orphans, no out-of-range numbers).

## Result

32 / 32 references verified against a primary source. 1 correction applied
(reference [5], a self-citation to an internal companion working paper whose
title had gone stale relative to the actual companion manuscript). No author
name, year, journal, volume, issue, page, or DOI error was found in any of the
other 31 references — this is an unusually clean reference list.

## Verification detail by reference

**[1] ESRB warnings and recommendations register.** Fetched the two live index
pages (`mppa/warnings/html/index.en.html`, `mppa/recommendations/html/index.en.html`)
and cross-checked against the project's own locally archived snapshot
(`data/raw/esrb/warnings_index.html`, sha256-logged in `data/raw/MANIFEST.md`).
Confirmed all three cohorts, all 26 act identifiers, and — the one detail worth
flagging as a positive finding rather than an error — the manuscript's claim
that the 2021 warnings (ESRB/2021/12-16) were "adopted and published 2 December
2021" while the 2021 recommendations (ESRB/2021/10-11) were "adopted 2 December
2021 and published 11 February 2022" is exactly right and non-obvious: the raw
HTML carries `isoDate="2021-12-02"` on the warning documents themselves and a
`22...` (February 2022)-dated filename on the recommendation PDFs, confirming
the two act types were published on different dates despite common adoption.
VERIFIED.

**[2] Bengtsson, Grothe and Lepers (2020).** Crossref metadata for
10.1016/j.jbankfin.2017.12.006 confirms title, all three authors, *Journal of
Banking and Finance* 112, 105268, 2020. The parenthetical "earlier as ECB
Working Paper 2096, 2017" was independently confirmed by fetching
ecb.europa.eu/pub/pdf/scpwps/ecb.wp2096.en.pdf, which carries the identical
title/author list and an August 2017 date. VERIFIED.

**[3] ESRB (2024) follow-up report.** PDF fetched and parsed directly (title
page reads "Follow-up report on vulnerabilities in the residential real estate
sectors of the EEA countries / February 2024"). VERIFIED.

**[4] Lagarde (2023) speech.** Fetched the ESRB speech page; title, speaker,
date (16 November 2023) and subject (the ESRB's first general warning, one
year on) all confirmed. VERIFIED.

**[5] Zhane (2026) companion working paper.** This is a self-citation to
another paper in the same PhD-by-publication programme, not an externally
indexed source, so the only available "primary source" is the companion
manuscript itself. Found it at
`05-paper-workspaces/UK08-scenario-backtest/manuscript/MANUSCRIPT.md` (UK-8
identifier confirmed correct). Its actual title is "Backtesting a Supervisory
Climate Stress Test: A Validation Protocol and the Endogenous-Policy Blind Spot
in Sectoral Credit Rankings" — not the shorter working title
("Backtesting a supervisory climate stress test against the realised
insolvency record") that UK-38's reference list carried. CORRECTED: reference
[5]'s title updated in the manuscript to match the companion paper's actual
current title. Nothing else about the citation (author, year, working-paper
status, UK-8 identifier) was wrong.

**[6] Berger, Davies and Flannery (2000).** Crossref for 10.2307/2601200 and
Semantic Scholar both confirm title, all three authors, *Journal of Money,
Credit and Banking* 32(3), pages 641-667, published August 2000 (Crossref
`issued`/`published-print` = [2000,8]). VERIFIED.

**[7] Rose and Spiegel (2012), "Early warning."** Crossref for
10.1016/j.japwor.2011.11.001 confirms title, authors, *Japan and the World
Economy* 24(1), 1-16, 2012. VERIFIED.

**[8] Rose and Spiegel (2011), "An update."** Crossref for
10.1016/j.euroecorev.2010.12.006 confirms title, authors, *European Economic
Review* 55(3), 309-324, 2011. VERIFIED.

**[9] Frankel and Saravelos (2012).** Crossref for 10.1016/j.jinteco.2011.12.009
confirms title, authors, *Journal of International Economics* 87(2), 216-231,
2012. VERIFIED.

**[10] Mian, Sufi and Verner (2017).** Crossref for 10.1093/qje/qjx017 and the
OUP landing page confirm title, all three authors, *The Quarterly Journal of
Economics* 132(4), 1755-1817, 2017. VERIFIED.

**[11], [12], [13] ESRB methodology/vulnerability-assessment reports.**
Cross-checked against the locally archived `warnings_index.html` snapshot,
which links each report by its actual publication filename: the September 2019
methodology report and the September 2019 vulnerability-assessment report both
carry the filename fragment `190923` (23 September 2019), and the February
2022 vulnerability-assessment report carries `220211` (11 February 2022). All
three match the manuscript's stated dates exactly. VERIFIED.

**[14] Behn, Detken, Peltonen and Schudel (2017).** No DOI is carried in the
manuscript or by the publisher. Confirmed via the *International Journal of
Central Banking* table of contents (ijcb.org) and the RePEc/IDEAS record
(ideas.repec.org/a/ijc/ijcjou/y2017q4a5.html), which gives title, all four
authors, volume 13, issue 4, pages 147-189, 2017 — matching the manuscript
exactly, including the "(also ESRB Working Paper 29, November 2016)"
parenthetical (the ESRB working paper PDF was located at
esrb.europa.eu/pub/pdf/wp/esrbwp29.en.pdf, though its embedded text could not be
parsed in full, the filename/number match is confirmatory). VERIFIED.

**[15] Greenwood, Hanson, Shleifer and Sorensen (2022).** Crossref for
10.1111/jofi.13105 confirms title, authors (Crossref spells the fourth author
"Jakob Ahm Sørensen"; the manuscript's ASCII "Sorensen" is a standard
diacritic-dropping convention, not a name error), *The Journal of Finance*
77(2), 863-921, 2022. VERIFIED.

**[16] Jorda, Schularick and Taylor (2016).** Crossref for 10.1093/epolic/eiv017
confirms title, authors ("Òscar Jordà" ASCII-simplified to "Jorda" in the
manuscript, same non-error convention), *Economic Policy* 31(85), 107-152,
2016. VERIFIED.

**[17] Drehmann and Juselius (2014).** Crossref for
10.1016/j.ijforecast.2013.10.002 confirms title, authors, *International
Journal of Forecasting* 30(3), 759-780, 2014. VERIFIED.

**[18] Banbula and Rutkowski (2025).** Crossref for 10.1142/s201013922550003x
confirms title, authors ("Piotr Bańbułą" ASCII-simplified, same convention),
*The Quarterly Journal of Finance* 15(1), article 2550003, 2025. VERIFIED.

**[19] Lepers and Thiemann (2024).** Crossref for 10.1111/rego.12529 confirms
title, authors, *Regulation and Governance* 18(2), 513-533, 2024. VERIFIED.

**[20] Valderrama, Gorse, Marinkov and Topalova (2023).** Crossref for
10.5089/9798400237782.001 confirms all four authors and IMF Working Paper
2023/076, March 2023 (the DOI also resolves to the IMF eLibrary page for the
same paper). The manuscript's title uses a colon where the IMF's own metadata
uses an en-dash ("Turning Point: Risks..." vs "Turning Point – Risks..."); this
is a typographical variant, not a substantive title error, and was not changed.
VERIFIED.

**[21] Ramadiah, Fricke and Caccioli (2022).** Crossref for
10.1016/j.jedc.2022.104333 confirms title, authors, *Journal of Economic
Dynamics and Control* 137, article 104333, 2022. VERIFIED.

**[22] EBA EU-wide Transparency Exercise.** Fetched the live EBA page; confirms
the exercise, its purpose, and (as of the fetch) that it has been discontinued
from June 2025, consistent with the manuscript's "vintages autumn 2020 to
2025" and 2025Q2 outcome-window endpoint. Cross-checked against
`data/raw/MANIFEST.md`, which documents the exercise's data as referenced in
place from a sibling workspace (UK-19) with its own sha256 log. VERIFIED.

**[23], [24], [25] Eurostat series.** Fetched the Eurostat dissemination API
JSON for all three codes directly. `ilc_mdes06` labels itself "Arrears on
mortgage or rent payments"; `prc_hpi_a` labels itself "House price index -
annual data"; `tipspd22` labels itself "Household debt including non-profit
institutions serving households, consolidated" (the MIP household-debt-to-GDP
scoreboard series the manuscript describes). All three dataset codes and
descriptions match Table 1's stated roles. VERIFIED.

**[26] BIS Data Portal.** `stats.bis.org` (the URL in the manuscript) 301s to
`data.bis.org`, the BIS's current statistics portal, which was confirmed to
host central bank policy rates, credit-to-households statistics, debt service
ratios and residential property prices — the four series families the
manuscript cites (WS_CBPOL, WS_TC, WS_DSR, WS_SPP). Cross-checked against
`data/raw/MANIFEST.md`, whose logged source URLs
(`stats.bis.org/api/v1/data/WS_CBPOL/...` etc.) match the series codes named
in the reference. VERIFIED.

**[27] ECB Data Portal / MIR.** `data.ecb.europa.eu` returned a 503 to the
WebFetch tool (likely bot mitigation) but resolved cleanly (HTTP 200) via a
direct curl with a standard user agent, confirming it is a live, correctly
named ECB site ("ECB Data Portal") rather than a dead or wrong URL; its
homepage release calendar explicitly lists "Euro area bank interest rate
statistics (Dataset: MIR)", confirming the dataset code the manuscript cites.
Cross-checked against `data/raw/MANIFEST.md`'s logged source URL
(`data-api.ecb.europa.eu/service/data/MIR/...`). VERIFIED.

**[28] ESRB overview of national macroprudential measures.** The cited XLSX
was already on disk (`data/raw/esrb/esrb.measures_overview_macroprudential_measures.xlsx`,
sha256-logged); opened it directly and confirmed a sheet literally named
"BoBM" with header "Borrower Based measures", matching the manuscript's
"borrower-based measures sheet" description. VERIFIED.

**[29] ESRB Risk Dashboard and statistical annexes.** Fetched the live ESRB
risk-dashboard index page, which lists "ESRB Risk Dashboard, September 2016
(Issue 17)" published 29 September 2016, the June 2019 issue published 4 July
2019, and the November 2021 issue published 9 December 2021 — the exact three
dates the manuscript cites as bracketing the three adoption dates. The project
also holds the four corresponding PDFs on disk. VERIFIED.

**[30] Freedman and Lane (1983).** Crossref bibliographic search confirms
title, both authors, *Journal of Business and Economic Statistics* 1(4),
292-298, 1983 (JSTOR 1391660). VERIFIED.

**[31] Hodges and Lehmann (1963).** Crossref bibliographic search confirms
title, both authors, *The Annals of Mathematical Statistics* 34(2), 598-611,
1963 (JSTOR 2238406). VERIFIED.

**[32] Wilson (1927).** Crossref bibliographic search confirms title, author,
*Journal of the American Statistical Association* 22(158), 209-212, 1927
(JSTOR 2276774). VERIFIED.

## Author-name spot check (in-text)

Every in-text author-name citation (Bengtsson/Grothe/Lepers; Behn/Detken/
Peltonen/Schudel; Berger/Davies/Flannery; Rose/Spiegel; Frankel/Saravelos;
Mian/Sufi/Verner; Greenwood/Hanson/Shleifer/Sorensen; Jorda/Schularick/Taylor;
Drehmann/Juselius; Banbula/Rutkowski; Lepers/Thiemann; Valderrama/Gorse/
Marinkov/Topalova; Ramadiah/Fricke/Caccioli; Hodges-Lehmann; Lagarde) was
checked against the reference-list entry and the primary source above and
matches in full name and in author order. No in-text author-name correction
was needed.

## Numbering integrity

Grep of all `[n]` and `[n, m, ...]` citation markers in the body confirms every
integer 1 through 32 is used at least twice and no integer outside 1-32
appears, so the reference list and the in-text citation numbering are
internally consistent.

## Corrections applied to MANUSCRIPT.md

- Reference [5]: title changed from "Backtesting a supervisory climate stress
  test against the realised insolvency record" to "Backtesting a Supervisory
  Climate Stress Test: A Validation Protocol and the Endogenous-Policy Blind
  Spot in Sectoral Credit Rankings" to match the current title of the actual
  companion manuscript (UK-8). No other change was made anywhere in the
  manuscript.

---

## Addendum after the protocol v2 repair pass

The manuscript was rewritten after the round-2 attack run and the envelope
check. The reference list moved from 32 entries to 35. Nothing was removed: the
32 previously verified entries all remain cited, including [30] the ESRB
national measures database, whose row in Table 1 is now marked as retained on
disk and unused because the arm it supported is withdrawn.

Three entries were added and have NOT been through the verification instrument.
They are recorded here as pending rather than as verified, and a verification
pass should close them before submission.

| new entry | citation as written | status |
|---|---|---|
| [6] | Leamer, E. E. (1983). Let's Take the Con Out of Econometrics. American Economic Review, 73(1), 31-43. | pending verification |
| [7] | Simonsohn, U., Simmons, J. P., and Nelson, L. D. (2020). Specification curve analysis. Nature Human Behaviour, 4(11), 1208-1214. https://doi.org/10.1038/s41562-020-0912-z | pending verification |
| [35] | Holm, S. (1979). A Simple Sequentially Rejective Multiple Test Procedure. Scandinavian Journal of Statistics, 6(2), 65-70. | pending verification |

Reference numbering was rebuilt in first-appearance order for the new text, so
the numbers of the previously verified entries have moved. The mapping is
recoverable by title from `references/verified.csv`, which still carries the
original numbering and is left unedited.
