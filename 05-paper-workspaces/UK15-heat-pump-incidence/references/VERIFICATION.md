# UK15 Reference Verification (S5)

Manuscript: `manuscript/MANUSCRIPT.md`, References section (19 entries, [1]-[19]).

Method: DOI-bearing references (5-14, 18) resolved via Crossref API (`api.crossref.org/works/<doi>`)
and cross-checked against the publisher landing page (uchicago.edu, ScienceDirect/linkinghub.elsevier.com)
where reachable. Grey-literature references (1-4, 9, 15, 16) were located at the issuing
organisation's own site (gov.uk / assets.publishing.service.gov.uk, resolutionfoundation.org,
nesta.org.uk) and the primary PDF/HTML was fetched and read directly (via pypdf text extraction
for PDFs, since the source PDFs are FlateDecode-compressed and the generic web-fetch summariser
could not parse them). Classic references without a DOI (17, 19) were confirmed via the journal's
own page (Oxford Academic for 17) and the World Bank / EconPapers / Google Books record (19).
Archive.org's Wayback Machine was used to bound an unstated publication date (ref 4).

## Verdicts

19 references checked. 16 VERIFIED as printed. 3 CORRECTED (detailed below). 0 UNVERIFIED /
uncheckable. 0 fabricated or unconfirmable citations found.

| # | Verdict | Note |
|---|---|---|
| 1 | VERIFIED | DESNZ, *Boiler Upgrade Scheme 2026-2030: Summary Business Case* (2026). Confirmed cover page, and confirmed verbatim the "non-excludable public good ... benefit the majority of the population without distributional impacts for specific groups" line (p.9, Public Sector Equalities Duty) and the absence of any deprivation/IMD/decile/rural/equity terms elsewhere in the document. |
| 2 | **CORRECTED** | Identifier was wrong — see below. |
| 3 | VERIFIED | Resolution Foundation, *Turning up the heat*, Z. Leather & J. Marshall, April 2025. PDF confirms authors, title, date, and the 45%/19%/73% statistics cited in-text. |
| 4 | VERIFIED (existing hedge retained) | Nesta, *One year in, what effect has the Boiler Upgrade Scheme had?*, byline Lauren Orso & Andrew Sissons confirmed on the live page. No `datePublished` metadata found on the page itself; earliest Wayback Machine capture is 2023-05-15, consistent with the manuscript's "2023" and its existing "no explicit publication date printed" hedge. Left as-is. |
| 5 | VERIFIED | Crossref: Lucas W. Davis, *The Economic Determinants of Heat Pump Adoption*, Environmental and Energy Policy and the Economy 5 (2024) 162-199, DOI 10.1086/727881. Exact match. |
| 6 | **CORRECTED** | Issue number was wrong — see below. |
| 7 | VERIFIED | Crossref: Severin Borenstein & Lucas W. Davis, *The Distributional Effects of US Clean Energy Tax Credits*, Tax Policy and the Economy 30 (2016) 191-234, DOI 10.1086/685597. Exact match. |
| 8 | VERIFIED | Crossref: Horsfall, Kennedy, Shelton, Taylor, Hurst, Loxham, Dennett, Hardelid — author order, title, Environment International 201 (2025) 109537, DOI 10.1016/j.envint.2025.109537 all match exactly. |
| 9 | **CORRECTED** | Author and date were marked unverified; both located — see below. |
| 10 | VERIFIED | Crossref: Arvanitopoulos, Wilson, Morton, *Decarbonising residential heating...*, Energy Policy 206 (2025) 114787, DOI 10.1016/j.enpol.2025.114787. Exact match. |
| 11 | VERIFIED | Crossref: Fraser Stewart, Energy Policy 157 (2021) 112512, DOI 10.1016/j.enpol.2021.112512. Exact match. |
| 12 | VERIFIED | Crossref: Owen, Middlemiss, Brown, Davis, Hall, Bookbinder, Brisbois, Cairns, Hannon, Mininni — full 10-author order matches manuscript exactly. Energy Research & Social Science 101 (2023) 103123, DOI 10.1016/j.erss.2023.103123. |
| 13 | VERIFIED | Crossref: Bridgen & Robinson, Energy Research & Social Science 101 (2023) 103139, DOI 10.1016/j.erss.2023.103139. Exact match. |
| 14 | VERIFIED | Crossref: Zhou, Essayeh, Darby, Morstyn, iScience 27(2) (2024) 108854, DOI 10.1016/j.isci.2024.108854. Exact match. |
| 15 | VERIFIED | DESNZ PDF cover page reads "RAF052/2223: Evaluation of the Boiler Upgrade Scheme 2025 Interim Report, DESNZ (2026)" — confirms the manuscript's identifier and year exactly (this is the report ref [2] had mistakenly borrowed — see below). |
| 16 | VERIFIED | Nesta blog, Marcus Shepheard, *Four years of the Boiler Upgrade Scheme in four charts*, dated 30 April 2026 on the page. Confirms "almost 80,000 heat pumps" and "52% ... urban areas" cited in-text. |
| 17 | VERIFIED | Kakwani, *Measurement of Tax Progressivity: An International Comparison*, The Economic Journal 87(345) (1977) 71-80. Confirmed via Oxford Academic (journal of record) and RePEc/IDEAS. No DOI exists for this pre-DOI-era article; none fabricated. |
| 18 | VERIFIED | Crossref (DOI 10.1016/S0304-4076(02)00161-6): Wagstaff, van Doorslaer, Watanabe, Journal of Econometrics 112(1) (2003) 207-223 — matches the manuscript's page range exactly. (Note: a secondary aggregator, SCIRP, lists an incorrect "219-227" for this same article; Crossref/the publisher record is authoritative and confirms the manuscript is correct as printed.) |
| 19 | VERIFIED | O'Donnell, van Doorslaer, Wagstaff, Lindelow, *Analyzing Health Equity Using Household Survey Data: A Guide to Techniques and Their Implementation*, World Bank, Washington DC, 2008. Author order and imprint confirmed via World Bank / EconPapers / Google Books records (direct World Bank Open Knowledge Repository page returned 403 to the fetch tool, but is independently corroborated by three secondary records of the same publisher metadata). |

## Corrections applied to the manuscript reference list

**[2] Identifier corrected.** The manuscript read:
> `RAF052/2223, prepared by ICF with Eunomia, UCL and BMG Research, July 2024, published January 2025.`

The PDF (`bus-evaluation-2024-interim-report.pdf`) and the GOV.UK publications page both carry the
identifier **"DESNZ Research Paper Number 2024/020"** for the *2024 Interim Report*, not RAF052/2223.
RAF052/2223 is the identifier printed on the cover of the *2025 Interim Report* (this manuscript's own
ref [15]) — the two report numbers had been swapped between entries [2] and [15]. Everything else in
[2] (evaluator consortium ICF/Eunomia/UCL/BMG Research, completion July 2024, publication January 2025,
the 57%/£52,000/£32,300 income figures, the 58% rural / 53% on-gas figures cited in-text) was confirmed
correct against the PDF and left unchanged. Corrected to:
> `DESNZ Research Paper Number 2024/020, prepared by ICF with Eunomia, UCL and BMG Research, July 2024, published January 2025.`

**[6] Issue number corrected.** The manuscript read `National Tax Journal 78(2) (2025) 263-288`.
Crossref, the University of Chicago Press journal landing page title ("National Tax Journal: Vol 78,
No 1"), and the NBER working-paper page all agree the published version is **Volume 78, Issue 1**, not
issue 2. Volume, year, page range (263-288), and DOI (10.1086/733564) were all already correct.
Corrected to `National Tax Journal 78(1) (2025) 263-288`.

**[9] Author and date resolved (were flagged unverified).** The manuscript read:
> `Nesta with Energy Saving Trust, 'Using Energy Performance Certificates to predict heat pump uptake', project update. (Publication date unverified.)`

The live Nesta page (`nesta.org.uk/project-updates/using-energy-performance-certificates-predict-heat-pump-uptake/`)
carries a visible byline, **Christopher Williamson** (Junior Data Scientist, Data Analytics Practice),
and a visible date, **29 March 2022**, confirmed both via the tool's rendered read and independently by
grepping the raw HTML (`29 March 2022` and `Christopher Williamson` both appear literally in the page
source). The page is explicitly subtitled "Learnings from our collaboration with the Energy Saving
Trust," and confirms the project-abandonment rationale and the off-gas/higher-income correlates the
manuscript attributes to this source. Corrected to:
> `C. Williamson, 'Using Energy Performance Certificates to predict heat pump uptake', Nesta project update, in collaboration with the Energy Saving Trust, 29 March 2022.`

## In-text author names

Every in-text citation with an author-name form — Leather and Marshall [3], Orso and Sissons [4],
Davis [5], Borenstein and Davis [6, 7], Horsfall et al. [8], Arvanitopoulos et al. [10], Stewart [11],
Owen et al. [12], Bridgen and Robinson [13], Zhou et al. [14] — was checked against the corresponding
reference-list entry and the confirmed primary-source author list/order. All match; no in-text author
name required correction.

## Flagged but NOT corrected (out of scope for this pass)

The task scope is the reference list and in-text author names only ("change nothing else"). One
in-text **numerical** claim tied to a reference was checked in passing and appears to be wrong, but is
left untouched since it is neither a reference-list field nor an author name:

- Introduction (line 16): "extended it to 2030 with **£1.547bn** of additional funding ... [1]." The
  cited Summary Business Case (ref [1]) itself states the BUS extension is funded by **£2,392 million**
  of *additional* CDEL budget across 2026/27-2029/30 (Table 1 / Table 5, "supported by an additional
  £2,392 million across 2026/27 to 2029/30"), with a **£2,687 million** total including the pre-committed
  2025/26 tranche, and the Warm Homes Plan text elsewhere cites **£2.7 billion**. No figure in the
  document matches £1.547bn. This looks like it should be corrected by the author, but per instructions
  I have not touched manuscript body text, only the reference list and in-text author names.

No reference was found to be fabricated, non-existent, or unconfirmable. No UNVERIFIED verdicts were
required — the two references the manuscript itself had already flagged as uncertain (4, 9) were run to
ground: ref 4's hedge was confirmed accurate and left as-is; ref 9's hedge was resolved with a primary
source and corrected.
