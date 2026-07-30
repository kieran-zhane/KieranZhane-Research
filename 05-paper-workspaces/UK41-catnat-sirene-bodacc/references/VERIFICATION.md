# UK41 Reference Verification

Manuscript: `manuscript/MANUSCRIPT.md`, References section (17 entries, [1]-[17]).
Method: each reference checked against a primary source — publisher/DOI resolver pages via
Crossref API, IDEAS/RePEc and EconPapers for Banque de France working papers, Legifrance for
French statutory texts, and the issuing institutions' own sites (georisques.fr, data.gouv.fr,
CCR, Cour des comptes) for grey-literature and data sources. Where a live page could not be
reached directly, DuckDuckGo HTML search results plus a Crossref bibliographic-search cross-check
were used to locate a fetchable primary URL before accepting a record. No reference was invented
or "corrected" without a fetched primary source confirming the correction; nothing here is
carried over from memory alone.

Full detail for each of the 17 references is in `verified.csv`. Summary below.

## Verdict counts

- VERIFIED (no change needed): 10 — [2] [6] [7] [8] [9] [10] [11] [14] [15] [17]
- VERIFIED-CORRECTED (record confirmed but manuscript entry needed a fix): 6 — [1] [3] [4] [5] [13] [16]
- UNVERIFIABLE (not an error; internal/unpublished self-citation with no external index): 1 — [12]

(10 clean-verified + 6 corrected + 1 unverifiable = 17 total.)

## Corrections applied to the manuscript

**[1] Loi n. 82-600 du 13 juillet 1982.** Title, number and date were all correct. The Legifrance
URL was wrong: `legifrance.gouv.fr/loda/id/LEGITEXT000006068592/` resolves to an unrelated 1977
law on the independence of the Afars and Issas territory, not the 1982 CatNat law. Corrected to
the consolidated-text id for the actual law, confirmed by direct fetch to carry the exact title
"Loi n° 82-600 du 13 juillet 1982 relative à l'indemnisation des victimes de catastrophes
naturelles": `https://www.legifrance.gouv.fr/loda/id/LEGITEXT000006068755/`.

**[3] Code des assurances, articles L125-1 et seq.** Content claim was correct (L125-1 does
establish the mandatory CatNat insurance cover and the certification-decree mechanism, confirmed
by direct fetch of the article). The URL path was wrong and 404'd: `codes/section_lc/...` is not
a valid Legifrance path pattern for a code text. Corrected the path segment to `texte_lc`, same
text id, confirmed to resolve to "Code des assurances":
`https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006073984/`.

**[4] CCR, Bilan 1982-2025, 11th edition.** Confirmed exactly — title "Les catastrophes naturelles
en France | Bilan 1982-2025", and the page states verbatim "CCR publie la 11e édition de son
bilan annuel des catastrophes naturelles en France." The manuscript's URL was only the CCR
homepage (`https://www.ccr.fr/`); upgraded to the specific report page:
`https://www.ccr.fr/les-catastrophes-naturelles-en-france-bilan-1982-2025/`.

**[5] Cour des comptes, sustainability report.** Confirmed exactly — title "L'assurance des
catastrophes naturelles : un enjeu de soutenabilité financière", published 2026-04-27, matching
the manuscript's 2026 date. The manuscript's URL was only the Cour des comptes homepage; upgraded
to the specific publication page:
`https://www.ccomptes.fr/fr/publications/lassurance-des-catastrophes-naturelles-un-enjeu-de-soutenabilite-financiere`.

**[13] Ai and Gao (2023), Global Finance Journal.** The manuscript flagged this record with "DOI
not verified at the time of writing." Now confirmed via Crossref, EconPapers and ScienceDirect:
Global Finance Journal, vol. 55 (Issue C), article number 100805, DOI
`10.1016/j.gfj.2022.100805`. Added the DOI and article number to the reference entry.

**[16] Poontirakul, Brown, Noy, Seville and Vargo — Christchurch earthquake insurance paper.**
This is the most substantive finding. The manuscript explicitly flagged this record as pending
("journal, year, volume and DOI pending verification, see Section 6.5") and cited it under its
2016 Victoria University of Wellington working-paper title, "The role of commercial insurance in
post-disaster recovery: quantitative evidence from the 2011 Christchurch earthquake," with author
order Poontirakul, Brown, Noy, Seville, Vargo.

The peer-reviewed published version of this paper has a **different title, a different author
order, and full bibliographic details** that were absent from the manuscript:

> Poontirakul, P., Brown, C., Seville, E., Vargo, J., and Noy, I. (2017). "Insurance as a
> Double-Edged Sword: Quantitative Evidence from the 2011 Christchurch Earthquake." *The Geneva
> Papers on Risk and Insurance — Issues and Practice*, 42(4), 609-632. DOI:
> 10.1057/s41288-017-0067-y.

Confirmed via Crossref (title, authors, container-title, volume, issue, pages, year, DOI all
returned together and cross-checked against the Victoria University of Wellington institutional
repository page, which explicitly links the 2016 working paper to this 2017 published version).
Note the author-order change: Noy is the last author in the published version, not the third
author as in the working-paper version the manuscript had used. The reference entry has been
replaced with the published version's title, author order, journal, volume/issue, pages and DOI.
The manuscript's finding of "weak and largely statistically insignificant evidence of a survival
benefit" (Sections 2.3, 5.5 sic, 6.1) is consistent with this paper's actual content as
described by secondary sources, so no textual claim needs revision — only the reference-list
entry.

## Not corrected / left as-is

**[2] GASPAR / Georisques.** Bulk file confirmed live and matches description (contains a file
named consistent with a 2026-07-08 CatNat export). The manuscript attributes the dataset to
"Ministere de la Transition ecologique"; the operating unit is specifically the Direction
Générale de la Prévention des Risques (DGPR), which sits inside that ministry, so the higher-level
attribution is accurate and was left unchanged. Licence Ouverte (Etalab) confirmed.

**[6] Banque de France WP 1022 (de l'Estoile, Kerdelhué, Verdier, 2025)** and **[7] Banque de
France WP 1047 (Berardi, Vertier, Zapha, Malhaire, Tapin, 2026)**: both confirmed via IDEAS/RePEc
and EconPapers exactly as the manuscript states (title, authors, working-paper number, year,
abstract content). No DOI exists for either — that is normal for Banque de France working papers
and is not an omission. [7]'s full text is still inaccessible (HTTP 403), exactly as the
manuscript itself discloses; this is an existing, correctly self-disclosed limitation, not a
citation error.

**[8] INSEE SIRENE** and **[9] DILA BODACC**: publisher, licence and coverage all confirmed
directly against the hosting pages. No change.

**[10] Bressan et al. (2024, Nature Communications 15:5371)**, **[11] Addoum, Ng and Ortiz-Bobea
(2020, RFS 33(3):1331-1366)**, **[14] Cole, Elliott, Okubo and Strobl (2019, J. Econ. Geography
19(2):373-408)**, **[15] Basker and Miranda (2018, J. Econ. Geography 18(6):1285-1313)**, **[17]
Rehse, Riordan, Rottke and Zietz (2019, J. Financial Economics 134(2):318-332)**: all five
confirmed as exact matches (authors, year, title, journal, volume, issue, pages, DOI) via the
Crossref API. Note for [14] and [15]: Crossref's `published-online` date is one year earlier than
`published-print` in both cases (online-first behaviour typical of these journals); the
manuscript's cited year is the print year in both cases and is the correct citation year.

**[12] Zhane, K. (2026), "The registered-address artefact in firm-level exposure attribution."**
Self-citation to an internal, unpublished same-programme working paper. Not indexed anywhere
externally, so no independent verification is possible; this is expected for this kind of
citation and is not treated as a defect.

## In-text author names

No in-text author-name errors were found. The one in-text author reference outside the numbered
citations ("Berardi and co-authors combine French firms' financial information...", Section 2.1)
correctly names the first author of [7] and required no change. No other in-text prose names an
author from the reference list.

## What was not fully resolved

The search budget for this session's `WebSearch` tool was exhausted partway through verification
(shared session quota, not specific to this task); DuckDuckGo HTML search via `WebFetch` was used
as a substitute for the remainder and reached the same primary sources (Crossref, IDEAS/RePEc,
Legifrance, CCR, Cour des comptes, Victoria University of Wellington repository) in every case, so
no reference verification was left undone. [7]'s own full text remains behind a 403, matching
what the manuscript already discloses as an open pre-submission item — this verification pass
does not change that status, since only [7]'s abstract-level metadata (which is what the
reference entry itself asserts) was checked.
