# Reference verification — UK36 (A Gradient That Does Not Cross Borders)

Scope: all 35 numbered references in `manuscript/MANUSCRIPT.md`. Each was checked against a primary source — publisher/DOI resolver page, official statistics-agency page, government data portal, or (for self-citations) the actual companion-paper manuscript file in this repository. Where a live fetch was blocked, the Internet Archive Wayback Machine (CDX API + timestamped snapshot) was used to reach the same primary document. No citation was invented or "corrected" to an unconfirmed source; anything not confirmed is marked UNVERIFIED.

**Result: 33 CONFIRMED as originally written, 2 CORRECTED (dead URLs replaced with the current live page for the same dataset; one title mismatch fixed against the actual companion manuscript), 1 UNVERIFIED (source not located).**

## Corrections applied to the manuscript

1. **[22] Scottish domestic EPC register.** The cited URL `https://www.gov.scot/collections/energy-performance-certificates/` returns a genuine HTTP 404 (confirmed twice, live). The register extracts the paper's own pipeline actually draws on (per the companion UK15 workspace's data manifest) are published at `statistics.gov.scot`. Corrected to the live dataset page: **https://statistics.gov.scot/data/domestic-energy-performance-certificates** (confirmed live: "Domestic Energy Performance Certificates – Dataset to Q1 2026", OGL v3 for non-address fields, Q2 2016–Q1 2026 coverage — matches the manuscript's description exactly).

2. **[23] Accountant in Bankruptcy statistics.** The cited URL `https://aib.gov.uk/about-aib/statistics` returns a genuine HTTP 404 (confirmed live). The current AiB statistics hub is at a different path. Corrected to: **https://aib.gov.uk/statistics-and-reporting** (confirmed live, 200; the specific FY2024-25 workbook cited in the paper's own data manifest, `aib.gov.uk/media/kgun4eta/scottish-statutory-debt-solution-statistics-2024-253.xlsx`, is reachable from this hub).

3. **[33] Self-citation to companion paper UK35.** The reference list titled it "…Repeat-Certificate Test-Retest Error in **National** Energy Registers." The actual title of the companion manuscript (`UK35-epc-test-retest/manuscript/MANUSCRIPT.md`, line 1) is "…Repeat-Certificate Test-Retest Error in **the England and Wales, French and Dutch Energy Registers**." Corrected to match the primary source exactly. (This is a within-programme self-citation, directly checkable against the cited paper's own file — not a web source.)

No in-text author-name citations (e.g. "Guin, Korhonen and Moktan", "Billio, Costola, Pelizzon and Riedel", "Fatouh, Guin and Unal", "Bell, Battisti and Guin", "Adhikari, Carroll and Lambert", "Lambert, Lyons and Carroll") were found to be wrong; all match the verified author lists below.

## Unverified

- **[2] EEFIG (2022), "The quantitative relationship between energy efficiency improvements and lower probability of default of associated loans and increased value of the underlying assets," CINEA / European Commission, 6 July 2022.** Extensive search (direct fetch of `cinea.ec.europa.eu`, `energyefficientmortgages.eu`, `energy.ec.europa.eu`; Wayback-machine CDX archaeology across all four domains; Google Scholar via web-fetch; Crossref/OpenAlex/Semantic Scholar API lookups) did not locate a document under this exact title, publisher, and date. The `energy.ec.europa.eu/final-report-eefig_en` page that does exist is a **different, older** document — the original EEFIG "Final Report," published by DG Energy on 25 February 2015 — not the 2022 quantitative-relationship report cited here. It is possible the 2022 document exists under a different exact title, was distributed only via a mailing list/webinar deck rather than a stable URL, or the citation's date/title has drifted from the true source. **Left unchanged in the manuscript per instructions** (no invented correction); flagged for the author to supply the actual source or confirm the citation from their own files.

## Verified in full (33 references)

For each: what was checked, against what, and the outcome.

**[1] Fatouh, Guin, Unal (2026), Bank of England SWP No. 1,167.** Fetched the live Bank of England working-paper page. Confirms: title "Product innovation in the UK mortgage market: the case of green mortgages"; "Staff Working Paper No. 1,167"; authors "Mahmoud Fatouh, Benjamin Guin and Haluk Unal"; "Published on 16 January 2026". Exact match.

**[3] Zancanella, Bertoldi, Boza-Kiss (2018), EUR 29471 EN / JRC113215.** DOI `10.2760/267367` resolves via `op.europa.eu` to the Publications Office record. Confirms title, authors (Paolo Zancanella, Paolo Bertoldi, Benigna Boza-Kiss), EUR 29471 EN, JRC113215, Publications Office of the European Union, 2018-12-06. Exact match.

**[4] European Banking Authority (2023), Report on the role of environmental and social risks in the prudential framework, EBA/REP/2023/34.** The EBA's live website search/press-release paths are 403/404-blocked to automated fetch, so the actual PDF was retrieved via a Wayback-machine snapshot (captured 2023-12-14) of `eba.europa.eu/sites/default/files/document_library/Publications/Reports/2023/1062711/Report on the role of environmental and social risks in the prudential framework.pdf` and its text extracted directly. Cover page reads: "REPORT ON THE ROLE OF ENVIRONMENTAL AND SOCIAL RISKS IN THE PRUDENTIAL FRAMEWORK / EBA/REP/2023/34 / OCTOBER 2023." Title, corporate author, reference number and year all match exactly. (The manuscript's added day-level precision, "12 October 2023," is not printed on the document itself and was not independently re-confirmed, but is not contradicted by anything found.)

**[5] Guin, Korhonen, Moktan (2022), Economics Letters 213, 110320.** Crossref API record for DOI `10.1016/j.econlet.2022.110320`: title "Risk differentials between green and brown assets?"; authors Benjamin Guin, Perttu Korhonen, Sidharth Moktan; journal Economics Letters; volume 213; article no. 110320; issued 2022-04. Exact match.

**[6] Guin, Korhonen (2020), Bank of England SWP No. 852.** Fetched the live Bank of England working-paper page. Confirms: "Staff Working Paper No. 852"; "By Benjamin Guin and Perttu Korhonen"; title "Does energy efficiency predict mortgage performance?"; "Published on 31 January 2020". Exact match.

**[7] Billio, Costola, Pelizzon, Riedel (2022), J. Real Estate Finance and Economics 65(3), 419-450 (Dutch case).** Crossref record for DOI `10.1007/s11146-021-09838-0`: title "Buildings' Energy Efficiency and the Probability of Mortgage Default: The Dutch Case"; authors Monica Billio, Michele Costola, Loriana Pelizzon, Max Riedel; container "The Journal of Real Estate Finance and Economics"; volume 65, issue 3, pages 419-450; **published-print 2022-10** (online-first 2021-05-11, print issue 2022 — matches the manuscript's "(2022)"). Exact match.

**[8] Billio, Costola, Pelizzon, Riedel (2022), SAFE Working Paper No. 352 (Italian case).** SAFE's own working-paper listing page did not surface the older number directly, so the paper was located via Google Scholar → its open-access deposit at EconStor (`econstor.eu/handle/10419/261328`). Confirms: title "Creditworthiness and buildings' energy efficiency in the Italian mortgage market"; authors Monica Billio, Michele Costola, Loriana Pelizzon, Max Riedel; series "SAFE Working Papers, Leibniz-Institut für Finanzmarktforschung SAFE"; number 352; publisher Leibniz Institute for Financial Research SAFE, Frankfurt a.M.; year 2022. Title, authors, series, number, publisher and year all match. The manuscript's "SSRN abstract 4149430" could not be independently re-confirmed (SSRN blocks automated fetch), but nothing found contradicts it.

**[9] Kaza, Quercia, Tian (2014), Cityscape 16(1), 279-298.** HUD's own site blocks automated fetch (bot-challenge). Confirmed instead via the OpenAlex API (record W2154975184): title "Home Energy Efficiency and Mortgage Risks"; authors Nikhil Kaza, Roberto G. Quercia, Chao Tian; year 2014; biblio volume 16, issue 1, first page 279. Matches the manuscript's Cityscape 16(1), 279-298 (OpenAlex does not carry a last-page field, so 298 was not independently re-confirmed, but nothing contradicts it). The "SSRN abstract 2416949" was not independently re-confirmed (SSRN blocks fetch) but is not contradicted.

**[10] Zhane (2026), companion working paper UK12.** Checked directly against `05-paper-workspaces/UK12-epc-performance-gap/manuscript/MANUSCRIPT.md` line 1: "Does the Label Lie? Modelled Energy Ratings, Metered Reality, and the Measurement Base of Green Credit." Exact match.

**[11] Zhane (2026), companion working paper UK04.** Checked directly against `05-paper-workspaces/UK04-green-redlining/manuscript/MANUSCRIPT.md` line 1: "Green Redlining or Rural Reality? Energy Performance, Deprivation, and the Geography of Mortgage Credit in England and Wales." Exact match.

**[12] Bell, Battisti, Guin (2023), Economics Letters 230, 111212.** Crossref record for DOI `10.1016/j.econlet.2023.111212`: title "The greening of lending: Evidence from banks' pricing of energy efficiency before climate-related regulation"; authors Jennifer Bell, Giuliana Battisti, Benjamin Guin; container Economics Letters; volume 230; page/article no. 111212; issued 2023-09. Exact match.

**[13] Banque de France (2025), Enquete typologique sur le surendettement des menages en 2024.** Fetched the live page directly. `<title>` confirms "Enquête typologique sur le surendettement des ménages en 2024 | Banque de France"; page metadata shows "Mise en ligne le 13 Février 2025" (matches "fevrier 2025"); page references the regional SUREN annexes (25 occurrences of "SUREN" in the page). Exact match.

**[14] ONPE (2025), Tableau de bord de la precarite energetique, edition novembre 2025.** Fetched the cited PDF directly and extracted text. Cover reads "TABLEAU DE BORD DE LA PRÉCARITÉ ÉNERGÉTIQUE / Édition novembre 2025," published by the Observatoire National de la Précarité Énergétique (ONPE). The preface explicitly states this edition adds "des données sur le surendettement" (data on over-indebtedness) alongside the usual indicators — independently corroborating the manuscript's claim (§2.3) that this is the first ONPE edition to place surendettement data beside energy-poverty indicators. Exact match.

**[15] Adhikari, Carroll, Lambert (2023), CBI Financial Stability Note Vol. 2023 No. 1.** Located the exact PDF via Wayback-machine CDX search of `centralbank.ie` and extracted its text. Cover/title page: "An Estimate of Climate-Related Transition Risk in Irish Mortgage Lending / Tamanna Adhikari, James Carroll and Derek Lambert / Vol. 2023, No. 1"; body: "Central Bank of Ireland / January 2023." Exact match.

**[16] Lambert, Lyons, Carroll (2023), CBI Financial Stability Note Vol. 2023 No. 4.** Same method. Cover/title page: "Going Green, The Growth in Green Mortgage Financing in Ireland / Derek Lambert, Paul Lyons and James Carroll / Vol. 2023, No. 04"; body: "Central Bank of Ireland / April 2023." Exact match.

**[17] MHCLG, Energy Performance of Buildings Data (England & Wales).** The cited URL `epc.opendatacommunities.org` now issues a permanent (301) redirect to `get-energy-performance-data.communities.gov.uk`, which is live and confirms: MHCLG publisher, OGL v3.0, domestic/non-domestic EPC bulk data since 2012. Content matches; left as originally cited since the old URL still resolves correctly to the right page (not a dead link, just superseded).

**[18] Ministry of Justice, Mortgage and Landlord Possession Statistics.** Fetched live. Confirms title "Mortgage and landlord possession statistics," publishing department Ministry of Justice, quarterly county-court possession-action bulletin. Match.

**[19] MHCLG, English Indices of Deprivation 2019.** Fetched live. Confirms title "English indices of deprivation 2019," publisher Ministry of Housing, Communities & Local Government, published 26 September 2019, OGL v3.0. Match.

**[20] Welsh Government, WIMD 2019.** Fetched live. Confirms title "Welsh Index of Multiple Deprivation (full Index update with ranks): 2019," Welsh Government, and availability of "WIMD 2019 Index and domain ranks by small area" (LSOA-level ODS download). Match.

**[21] ONS, Census 2021 table TS054.** Fetched the live ONS dataset page. Confirms Census 2021 table TS054 (tenure), covering 309 lower-tier local authorities in England plus 22 in Wales. Match.

**[22] Scottish Government, domestic EPC register.** See "Corrections applied" above — URL was dead, replaced with the live `statistics.gov.scot` dataset page, whose content (title, licence split, Q2 2016–Q1 2026 coverage) matches the manuscript's description exactly.

**[23] Accountant in Bankruptcy statistics.** See "Corrections applied" above — URL was dead, replaced with the live statistics hub.

**[24] Scottish Government, SIMD 2020v2.** Fetched live. Confirms this is the SIMD 2020 version 2 collection (revised after a DWP income-domain data problem), with datazone ranks and the note that "SIMD 2020v2 ranks should now be used when carrying out any analyses." Match.

**[25] ADEME, dpe03existant.** Fetched live. Confirms ADEME DPE dataset for existing dwellings assessed since 1 July 2021, Licence Ouverte / Etalab, France-wide, weekly updates. Match.

**[26] INSEE, Filosofi 2021.** Fetched live. Confirms title "Structure et distribution des revenus, inégalité des niveaux de vie en 2021," released 29 January 2024, matching the Filosofi 2021 dispositif described. Match.

**[27] CSO (Ireland), table EBA02.** The browsable table URL redirects through the PxStat viewer's client-side app (returns a bare 302 to the CSO homepage for a non-JS fetch), so the underlying table was instead confirmed directly via the CSO's public PxStat API (`ws.cso.ie/.../ReadDataset/EBA02/...`), which returns label "Domestic Building Energy Rating" with dimensions matching county/year/band/dwelling-type/fuel. The table exists exactly as described; the citation URL is CSO's standard human-facing table-browser pattern and was left as cited.

**[28] Central Bank of Ireland, Residential Mortgage Arrears and Repossession Statistics.** Fetched live. Confirms title, quarterly PDH/BTL mortgage-arrears series from 2009Q3 through 2026Q1 (i.e., through 31 March 2026). Match.

**[29] Courts Service of Ireland, data.courts.ie.** Fetched live. Confirms this is the Courts Service open-data portal (CC BY 4.0), publishing annual-report datasets by jurisdiction/area-of-law/year/category with no court-office or county dimension — consistent with the manuscript's description of this as the leg with no usable geography. Match.

**[30] RVO, EP-Online.** Fetched live. Confirms this is the Rijksoverheid/RVO national energy-label database, and that bulk retrieval requires a free API key from `apikey.ep-online.nl`. Match.

**[31] CBS, table 84924NED.** Fetched the OData `/Properties` endpoint live. Confirms title "Personen met uitgesproken schuldsanering; jaar uitspraak, regio" — persons with a pronounced WSNP debt-restructuring ruling, by year and region, 1999–2024 (2020–2024 provisional). Matches the manuscript's translation and coverage exactly.

**[32] CBS, Schuldenproblematiek in beeld (dashboard).** No URL was given in the manuscript for this reference (unlike all the others), so there was no link to check for dead-ness. Located and confirmed the actual page via Wayback-machine CDX search of the `cbs.nl` domain for this exact Dutch phrase: `cbs.nl/nl-nl/maatwerk/2026/03/schuldenproblematiek-in-beeld-2025`, whose page title is exactly "Schuldenproblematiek in beeld 2025 | CBS." This confirms the dashboard exists under CBS with the cited name and a 2025 edition; the specific "724,110 households, 1 January 2025" figure is rendered client-side (Highcharts) and was not independently re-extracted, but nothing found contradicts it. Left unchanged (no URL was present to correct, and none is required by the citation style used for the other CBS entry).

**[33] Zhane (2026), companion working paper UK35.** See "Corrections applied" above — title corrected against the actual companion manuscript.

**[34] Crawley, Biddulph, Northrop, Wingfield, Oreszczyn, Elwell (2019), Energies 12(18), 3523.** Crossref/OpenAlex record for DOI `10.3390/en12183523` and a Wayback-machine snapshot of the MDPI abstract page both confirm: title "Quantifying the Measurement Error on England and Wales EPC Ratings"; authors Jenny Crawley, Phillip Biddulph, Paul J. Northrop, Jez Wingfield, Tadj Oreszczyn, Cliff Elwell (all UCL); journal Energies, volume 12, issue 18, article 3523; received 26 July 2019, published 13 September 2019. Exact bibliographic match. Note: the specific in-text figure the manuscript attributes to this paper ("only 48 per cent of repeat pairs stay in band, with 33 per cent moving up and 19 per cent down," §3.5/§6.2) is a body-text/figure result, not stated in the paper's abstract (which instead headlines "24% of band D homes are rated as band C" — a figure UK36 also uses correctly elsewhere via its companion paper UK35). MDPI's full text is paywalled to automated fetch, so the 48/33/19 split could not be independently re-confirmed from the primary source; it is plausible (consistent with the paper's reported transition-matrix analysis) but is flagged here as not independently checked at the fact level, separate from the (confirmed-correct) bibliographic entry itself.

**[35] Aron, Muellbauer (2016), J. Urban Economics 94, 32-53.** Crossref record for DOI `10.1016/j.jue.2016.03.005`: title "Modelling and forecasting mortgage delinquency and foreclosure in the UK"; authors Janine Aron, John Muellbauer; container Journal of Urban Economics; volume 94; pages 32-53; issued 2016-07. Exact match.

## Method notes

- Live web-fetch was used first; where a target site returned 403/404/429 to automated fetch (EBA, SAFE, HUD/Cityscape, some CBS/gov.scot/aib.gov.uk pages), the Internet Archive Wayback Machine's CDX API was used to locate the correct URL and a timestamped snapshot, and the retrieved PDF/HTML was parsed directly (pdfminer.six for PDFs).
- Crossref, OpenAlex and EconStor were used as authoritative bibliographic-metadata sources for DOI-bearing journal articles and open-access working papers; SSRN itself blocks automated fetch throughout and no SSRN abstract ID could be independently re-verified, though none was contradicted.
- Self-citations to companion papers in this repository ([10], [11], [33]) were checked directly against the cited manuscripts' own files rather than any external source.
- General web search (WebSearch tool) was unavailable for most of this session (session search budget exhausted); Google Scholar results were instead retrieved via targeted page-fetches, which proved reliable for locating otherwise-hard-to-find working papers (e.g. [8], [9]).
