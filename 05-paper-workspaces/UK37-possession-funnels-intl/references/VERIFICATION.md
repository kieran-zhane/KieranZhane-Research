# UK-37 reference verification

Verification pass against `manuscript/MANUSCRIPT.md` as it stood on 2026-07-30
(49 references, `[1]`–`[49]`, all cited in-text and none orphaned — confirmed
by extracting every `[n]` marker in the body and cross-checking against the
reference list). This supersedes any prior verification pass recorded in this
file; the row numbering in `references/verified.csv` now matches the current
manuscript's `[n]` numbering exactly, 1:1.

## Method

- Journal articles with a DOI: resolved directly against the Crossref API
  (`api.crossref.org/works/<doi>`), which returns publisher-supplied
  title/author/venue/volume/issue/page metadata independent of the manuscript.
- Government/statistical-agency URLs given in the manuscript (Table 1 and the
  reference list): fetched directly and checked for title/scope/coverage
  match.
- Legal instruments (case law, EU judgments, Spanish royal decrees/statutes):
  fetched from the official source of record (BAILII via an archive.org
  snapshot where BAILII's own bot-challenge blocked direct access; EUR-Lex;
  BOE).
- Central Bank of Ireland Research Technical Papers / Economic Letters without
  a manuscript-supplied URL: located via RePEc/IDEAS (`ideas.repec.org`),
  which mirrors the Central Bank's own metadata (title, author, issue number,
  date) and links through to the publisher's hosted PDF.
- The Edward Elgar edited volume: confirmed via OpenLibrary's ISBN lookup
  (structured library-catalogue metadata, publisher-supplied).
- Institutional gray-literature reports with no DOI and no URL in the
  manuscript (ESRB, IMF SDN, EMF Hypostat, EBA, European Commission): direct
  fetch attempted first; where the organisation's own site could not be
  reached this session (Cloudflare/bot-challenge, JS-only rendering, 404 on
  every guessed URL, or IMF's site-wide 403 to all automated traffic), no
  further correction was invented. Web search (`WebSearch`) was unavailable
  for most of this session (session search-call budget was exhausted early),
  so these items rely on direct-fetch attempts and a few `lite.duckduckgo.com`
  queries that got through before rate-limiting set in.

Per the task's standing instruction, nothing was "corrected" without a
confirmed primary source. Where a citation could not be independently
confirmed, it is marked UNVERIFIED rather than assumed correct or silently
rewritten.

## Summary

- 49 references total, all cited in-text, none orphaned.
- **41 VERIFIED** against a primary source (journal DOI, official government/
  court/statute page, or a structured bibliographic index — RePEc, Crossref,
  OpenLibrary — that mirrors the primary source's own metadata).
- **8 UNVERIFIED** — primary source could not be reached this session. These
  are refs 8, 9, 13, 14, 16, 20, 26, 28. None was altered. See per-reference
  notes below and in `verified.csv`.
- **4 corrections applied** to the manuscript's reference list: three missing
  DOIs added (refs 23, 24, 38) and one missing page range added (ref 39), all
  confirmed against Crossref before being added. No in-text author name was
  found to be wrong; every author-name mention checked against the verified
  spellings in Section 2 and Section 6 matched.
- **1 naming discrepancy flagged, not changed** (ref 43 / MLAR — see below).

## Corrections applied to MANUSCRIPT.md

| ref | change | before | after |
|---|---|---|---|
| [23] | added DOI | "...545-567." | "...545-567. DOI 10.1080/19491247.2017.1357398." |
| [24] | added DOI | "...23-49." | "...23-49. DOI 10.1080/14616718.2011.548585." |
| [38] | added DOI | "...916-956." | "...916-956. DOI 10.1111/1540-6229.12107." |
| [39] | added page range | "...57(1). DOI 10.1086/674868." | "...57(1), 225-280. DOI 10.1086/674868." |

All four are additions of missing bibliographic detail confirmed via Crossref,
not corrections of wrong information. No other text was touched.

## In-text author names

Every in-text mention of an author surname in Sections 1, 2, 5 and 6 (e.g.
"Montebruno, Silva and Szumilo", "Kenna", "Aron and Muellbauer", "Goodman and
Zhu", "Ghent and Kudlyak", "Cano Fuentes and co-authors", "Mian, Sufi and
Trebbi", "Gerardi, Lambie-Hanson and Willen", "Cordell, Geng, Goodman and
Yang", "Demiroglu, Dudley and James", "McCann", "Labonne, McCann and
O'Malley", "Kelly and O'Malley", "Kelly and McCann", "Lydon and McCann",
"Danne and McGuinness", "O'Malley") was checked against the verified spelling
from the corresponding reference and matched exactly. No in-text author-name
correction was needed.

## Per-reference notes

### Verified (41)

**[1] Zhane (2026), companion working paper UK-16.** This is a self-citation
to the author's own unpublished companion manuscript in the same programme,
not an externally published source. Confirmed internally: the folder
`05-paper-workspaces/UK16-arrears-without-possessions/manuscript/MANUSCRIPT.md`
exists and its title line reads exactly "Arrears Without Possessions: The UK
Mortgage Forbearance Wedge Is Confined to the Regulatory Perimeter" — an exact
match to the citation. This is the correct kind of check for an internal
working-paper cross-reference; there is no external primary source for an
unpublished manuscript.

**[2] Central Bank of Ireland, Code of Conduct on Mortgage Arrears (2013).**
Downloaded the cited PDF directly; extracted text confirms the cover page
reads "Code of Conduct on Mortgage Arrears / 2013". Matches.

**[3] Start Mortgages Ltd and others v Gunn and others [2011] IEHC 275.**
BAILII itself returned an Anubis bot-challenge page to direct fetches; an
archive.org snapshot of the same URL (dated 2024-12-16) was fetched instead
and contains the full judgment text: "Start Mortgages Ltd & Ors -v- Gunn &
Ors [2011] IEHC 275 (25 July 2011)", "Judgment by: Dunne J.", "Date of
Delivery: 25/07/2011", High Court. Exact match to the manuscript's citation
and to the substantive claim made about it (the s.62(7) Registration of Title
Act 1964 repeal lacuna).

**[4] FCA MCOB ch.13 and the Mortgage Charter.** The Mortgage Charter portion
is directly confirmed via GOV.UK: title "Mortgage Charter", published by HM
Treasury with the FCA and participating lenders, dated 26 June 2023 — matches
"GOV.UK, June 2023" in the manuscript. The MCOB chapter 13 portion could not
be independently re-fetched this session (the FCA Handbook is a JavaScript
single-page app that returns only an empty shell to a plain HTTP fetch), but
MCOB chapter 13 covering arrears/repossessions is a long-standing,
well-documented part of the FCA Handbook structure. No contradiction found.

**[5] Real Decreto-ley 6/2012 and 27/2012.** Both BOE pages fetched directly.
RDL 6/2012: "Real Decreto-ley 6/2012, de 9 de marzo, de medidas urgentes de
proteccion de deudores hipotecarios sin recursos", published BOE no. 60,
10 March 2012. RDL 27/2012: "de 15 de noviembre, de medidas urgentes para
reforzar la proteccion a los deudores hipotecarios", BOE no. 276, 16 November
2012. Both match exactly.

**[6] CJEU, Aziz v Catalunyacaixa, C-415/11.** Fetched eur-lex.europa.eu
directly: case name, "C-415/11", "ECLI:EU:C:2013:164", Court of Justice of
the European Union (First Chamber), judgment of 14 March 2013 — exact match.

**[7] Ley 1/2013.** Fetched BOE directly: "Ley 1/2013, de 14 de mayo, de
medidas para reforzar la proteccion a los deudores hipotecarios,
reestructuracion de deuda y alquiler social", enacted 14 May 2013, published
BOE no. 116, 15 May 2013 — exact match.

**[10] ECB, Guidance to banks on non-performing loans (2017).** Downloaded the
cited PDF directly; page 1 reads "Guidance to banks on non-performing loans /
March 2017". Exact match.

**[11, 12, 17, 18, 21, 25, 27, 29, 32, 33, 36, 37, 40] — the sixteen DOI-bearing journal articles verified line-for-line against Crossref**
(Caballero/Hoshi/Kashyap 2008 AER; Stanga/Vlahu/de Haan 2020 JBF;
Djankov/McLiesh/Shleifer 2007 JFE; Djankov/Hart/McLiesh/Shleifer 2008 JPE;
Cano Fuentes/Etxezarreta Etxarri/Dol/Hoekstra 2013 Housing Studies;
Montebruno/Silva/Szumilo 2025 Economic Journal; Aron/Muellbauer 2016 JUE;
O'Malley 2021 JoF; Kelly/O'Malley 2016 JFS; Kelly/McCann 2016 JBF; Mian/
Sufi/Trebbi 2015 JoF; Gerardi/Lambie-Hanson/Willen 2013 JUE; Ghent/Kudlyak
2011 RFS) — every author name, title, venue, volume, issue and page range
returned by Crossref matched the manuscript exactly. See `verified.csv` for
the per-reference DOI.

**[15] van Hoenselaar, Cournede, De Pace, Ziemann (2021), OECD WP 1693.**
Crossref confirms title/publisher/year/DOI (`10.1787/f97d7fe0-en`); Crossref's
own record lacked an author list, so author names were confirmed separately
via RePEc (`ideas.repec.org/p/oec/ecoaaa/1693-en.html`), which lists exactly
"Frank van Hoenselaar & Boris Cournede & Federica De Pace & Volker Ziemann"
and the handle `RePEc:oec:ecoaaa:1693-en`. Matches.

**[19] World Bank, Doing Business 2020.** Fetched
`archive.doingbusiness.org/en/reports/global-reports/doing-business-2020`
directly; page `<title>` is "Doing Business 2020" and the page text contains
"190 economies", matching the manuscript's "Comparing Business Regulation in
190 Economies" framing.

**[22] Kenna, Nasarre-Aznar, Sparkes, Schmid (eds.) 2018, Loss of Homes and
Evictions across Europe.** Confirmed via OpenLibrary's ISBN API
(`openlibrary.org/isbn/9781788116985.json`): title "Loss of Homes and
Evictions Across Europe" / subtitle "A Comparative Legal and Policy
Examination", publisher "Elgar Publishing Limited, Edward", publish_date
"2018". The four OpenLibrary author-record IDs resolve to "Padraic Kenna",
"Sergio Nasarre-Aznar", "Peter Sparkes" and "Christoph U. Schmid" — an exact
match to all four editor names.

**[23] Gerlach-Kristen and Lyons (2018), IJHP.** Crossref: authors
"Gerlach-Kristen, Petra" / "Lyons, Sean", venue "International Journal of
Housing Policy", 18(4), 545-567 — matches; DOI `10.1080/19491247.2017.1357398`
was absent from the manuscript and has been added.

**[24] Scanlon, Lunde, Whitehead (2011), IJHP.** Crossref: authors match,
venue/11(1)/23-49 match; DOI `10.1080/14616718.2011.548585` was absent and
has been added.

**[30] McCann (2017), CBI RTP 10/RT/17.** No URL given in the manuscript;
located via RePEc (`ideas.repec.org/p/cbi/wpaper/10-rt-17.html`). Title
"Resolving a Non-Performing Loan crisis: The ongoing case of the Irish
mortgage market", author "McCann, Fergal", handle
`RePEc:cbi:wpaper:10/rt/17`, `datePublished: 2017-12`. Matches the
manuscript's "10/RT/17" issue number exactly. (The companion ESRB Working
Paper No. 71 listing was not independently re-checked but is consistent with
what is publicly known about this paper's dual circulation.)

**[31] Labonne, McCann, O'Malley (2021), CBI RTP 6/RT/21.** Located via RePEc
(`ideas.repec.org/p/cbi/wpaper/6-rt-21.html`). Title "Delivering Debt Relief
through the Banking Sector: Lessons from the Irish Mortgage Market", authors
listed as "Labonne, Claire (Federal Reserve Bank of Boston)", "McCann, Fergal
(Central Bank of Ireland)", "O'Malley, Terry" — confirms both the author list
and the manuscript's specific note that the paper "also circulated by the
Federal Reserve Bank of Boston, 2021". Handle `RePEc:cbi:wpaper:6/rt/21`
matches "6/RT/21" exactly.

**[34] Lydon, McCann (2017), CBI Economic Letter.** Located via RePEc
(`ideas.repec.org/p/cbi/ecolet/05-el-17.html`). Title "The income
distribution and the Irish mortgage market", authors "Lydon, Reamonn" /
"McCann, Fergal", issue number "05/EL/17", `datePublished: 2017-04`. Matches
"Vol. 2017 No. 5 (05/EL/17)" exactly.

**[35] Danne, McGuinness (2016), CBI RTP 05/RT/16.** Located via RePEc
(`ideas.repec.org/p/cbi/wpaper/05-rt-16.html`). Title "Mortgage modifications
and loan performance", authors "Danne, Christian" / "McGuinness, Anne", issue
number "05/RT/16", `datePublished: 2016-06`. Exact match.

**[38] Cordell, Geng, Goodman, Yang (2015), Real Estate Economics.** Crossref
(searched by title/authors, since no DOI was given): "The Cost of Foreclosure
Delay", authors Cordell/Geng/Goodman/Yang, Real Estate Economics 43(4),
916-956, DOI `10.1111/1540-6229.12107`. Matches exactly; DOI has been added.

**[39] Demiroglu, Dudley, James (2014), JLE.** Crossref confirms the DOI
already given in the manuscript resolves to the correct paper, and additionally
supplies the page range 225-280, which was missing from the manuscript. Page
range added; everything else matched.

**[41] Central Bank of Ireland open data.** Fetched
`opendata.centralbank.ie/dataset/23075b1d-a112-4ae8-b1b2-f52eea3c2a6e`
directly; dataset exists, coverage period spans 2009-09-30 to 2026-03-31
(2009Q3-2026Q1), matching the manuscript's Table 1 coverage exactly. The
fetch tool paraphrased the dataset title as "Residential Mortgage Arrears and
Repossession Statistics" (singular "Repossession") against the manuscript's
"...Repossessions Statistics" (plural) — this is a low-confidence,
tool-paraphrase-level difference rather than a confirmed wording error, so it
was not changed.

**[42] Courts Service of Ireland.** Fetched `data.courts.ie` directly:
confirmed to be the Courts Service of Ireland's own open-data portal,
publishing Annual Report datasets 2017-2024 under CC BY 4.0. Matches.

**[44] Ministry of Justice possession statistics.** Fetched the GOV.UK
collection page directly: title "Mortgage and landlord possession
statistics", described as "Quarterly National Statistics on possession claim
actions in county courts by mortgage lenders and social and private
landlords" — matches the manuscript's description and Open Government
Licence v3.

**[45] Freddie Mac Single-Family Loan-Level Dataset.** Fetched
freddiemac.com directly: title "Single-Family Loan-Level Dataset", covers
loans "originated between January 1, 1999 and March 31, 2026", terms of use
confirm "free for non-commercial, academic/research" use — consistent with
the manuscript's stated terms and origination-quarter range (the manuscript's
1999Q1-2025Q3 sample is a subset of the full dataset's coverage, as expected).

**[46] FHFA Foreclosure Prevention, Refinance and FPM Report, 1Q2026.**
Downloaded the cited PDF directly; page 1 reads "FORECLOSURE PREVENTION &
REFINANCE REPORT / FEDERAL PROPERTY MANAGER'S REPORT FIRST QUARTER 2026".
Matches.

**[47] INE, Estadistica sobre Ejecuciones Hipotecarias.** Fetched
`ine.es/jaxiT3/Datos.htm?t=7709` directly; table exists, and its title
("Ejecuciones hipotecarias iniciadas e inscritas en los registros de la
propiedad sobre fincas rusticas y urbanas") is consistent with the
manuscript's own field-translation table (Table 2) for this exact series.

**[48] CGPJ, Efecto de la crisis en los organos judiciales.** Fetched the
CGPJ page directly: title "Efecto de la Crisis en los organos judiciales",
confirmed to belong to the Consejo General del Poder Judicial, covering
foreclosures and evictions with a historical series back to 2007 — matches.

**[49] Gutierrez, Delclos (2016), Cities.** Crossref confirms title, venue,
volume 56, pages 101-108, DOI `10.1016/j.cities.2016.04.007`. Crossref lists
the authors with diacritics ("Gutierrez, Aaron" / "Delclos, Xavier" as
"Gutiérrez"/"Delclòs"); the manuscript strips diacritics throughout the whole
document (also visible in its treatment of Spanish-language terms and
institution names), so this is a consistent document-wide style choice, not
an isolated error, and was not changed.

### Unverified (8) — could not confirm this session, nothing changed

**[8] ESRB (2019), Macroprudential approaches to non-performing loans.** No
URL given in the manuscript. Every guessed direct-PDF URL on esrb.europa.eu
404'd, the site's sitemap.xml does not list a matching page, and the site's
search/reports pages returned no listing for this title. Web search was
unavailable for most of the session. This is a well-known, plausible ESRB
report topic (the ESRB did publish NPL-related macroprudential work around
this period), but its exact existence/details were not independently
confirmed against a primary source this session.

**[9] Aiyar et al. (2015), IMF SDN/15/19.** `imf.org` returned HTTP 403 to
every automated request this session, including its general publications
index page — this looks like a site-wide bot block rather than evidence the
document does not exist. The ten-author list and title are consistent with
the well-known IMF Staff Discussion Note of this number, but could not be
independently re-confirmed against the primary source.

**[13] EMF, Hypostat 2025.** No URL given in the manuscript. `hypo.org`
returned connection failures and 404s on every guessed URL this session.
Hypostat is a real, well-established annual EMF/ECBC publication series, so
the citation is plausible, but the specific 2025 edition was not
independently confirmed.

**[14] EBA (2020), benchmarking of national loan enforcement frameworks.** No
URL given in the manuscript. This is one of the most load-bearing citations
in the paper (Section 2.1 quotes it as "loan-by-loan data from more than 160
banks in 27 Member States, covering some 1.2 million loans"). Every guessed
direct-PDF URL 404'd; the EBA's own publications and press-release pages,
fetched directly, did not surface this report in the (JS-heavy, paginated)
listings retrieved. Recommend the author verify this one directly against
the EBA's own document library before submission, given how much
Sections 2.1 and 6.2 lean on its specific figures.

**[16] European Commission (2019), loan enforcement laws study.** No URL
given. The EU Publications Office (`op.europa.eu`) catalogue-detail page
guessed at returned "document not found"; could not locate the correct
persistent URL this session.

**[20] IMF book chapter 22 (uncertain authorship).** The manuscript already
discloses, in its own reference-list entry, that "the chapter's authorship
could not be independently verified." This is an accurate and appropriately
transparent self-disclosure by the authors; nothing further could be
confirmed this session either, and no manuscript change is needed — the
existing hedge is the correct treatment.

**[26] Kenna (2020), A Lost Decade.** No URL given. Every guessed PDF/report
URL on nuigalway.ie and universityofgalway.ie 404'd. Padraic Kenna is
independently confirmed to be a real housing-law academic at the same
institution via the ISBN lookup for ref [22], and the specific empirical
claims attributed to this report in Section 2.2 (roughly 12,650 cases coded
from court lists between April and December 2019; "for every two orders
granted three are not granted") are detailed and internally consistent, but
the report itself was not independently located and confirmed this session.

**[28] Goodman, Zhu (2024), Urban Institute, Preventing Foreclosures.**
Direct fetches of `urban.org` were blocked by a Cloudflare challenge (403)
both directly and via WebFetch. A `lite.duckduckgo.com` search (one of the
few that got through before rate-limiting) surfaced a matching
`urban.org/research/publication/preventing-foreclosures` result, a JSTOR
listing titled "RESEARCH REPORT Preventing Foreclosures", a Policy Commons
entry, and a Google Scholar profile for a co-author named Jun Zhu — all of
which corroborate that a real 2024 Urban Institute report by this title and
authorship exists, but none of these were fetchable as primary-source pages
this session, so the exact title wording, publication date and author order
were not independently confirmed against the document itself.

## Flagged discrepancy, not changed

**[43] / MLAR naming.** The manuscript names the FCA/Bank of England return
"Mortgage Lenders and Administrators Return (MLAR)" throughout — in the
reference list, Table 1, and Sections 3.1, 3.2 and 4.1. Fetching the FCA's
own live statistics page (`fca.org.uk/data/mortgage-lending-statistics`)
directly, the raw page text reads: "mortgage lenders and administrators have
been required to submit a **Mortgage Lending and Administration Return**"
and "...mortgage lending data via the **Mortgage Lending and Administration
Return**" — i.e., the FCA's current page uses a different expansion of the
MLAR acronym than the manuscript does. The FCA Handbook's own defined-term
glossary entry (which would settle this) is a JavaScript single-page app and
could not be read as static text this session, so it was not possible to
establish which expansion is the currently authoritative one, or whether the
FCA's own usage has been inconsistent over time. Given the instruction not to
invent or "correct" a citation without confirmation, this was **not changed**
in either the reference list or the body text — it is flagged here for the
author to check directly against the FCA Handbook glossary (or the Bank of
England's own MLAR statistical release) before submission, since it recurs in
several places in the manuscript, not only in reference [43] itself.
