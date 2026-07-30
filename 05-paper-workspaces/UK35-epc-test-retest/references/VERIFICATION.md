# UK-35 Reference Verification

Verified against `manuscript/MANUSCRIPT.md`, current revision, 35 numbered references ([1]-[35]).
This supersedes the prior verification pass (which covered an earlier, 27-reference revision — the
list has since grown with the addition of crossCERT [11], Semple and Jenkins [12], Heidenthaler et
al. [14], Schaffer et al. [15], Organ [17], and Collins and Curtis [16], among others, which
renumbered every subsequent entry). All 35 entries were checked in this pass, independent of the
prior pass's numbering. Every DOI was resolved via `doi.org` and cross-checked against the Crossref
API (`api.crossref.org/works/<doi>`); every non-DOI reference (statutes, directives, government
publications, project pages, open datasets) was checked against its own live primary-source page or
document (fetched directly, including full-text extraction of two BRE PDFs). No paywall bypass, no
account creation, no fabricated URLs.

## Verdict counts

**CONFIRMED: 32. CORRECTED: 3. UNVERIFIED/PARTIAL: 0 (see caveat on [30] below). Total: 35.**

- CONFIRMED (32): [1], [2], [3], [4], [5], [6], [7], [8], [9], [10], [12], [13], [15], [16], [17],
  [18], [19], [20], [21], [22], [23], [24], [25], [26], [27], [28], [29], [31], [32], [33], [34],
  [35]
- CORRECTED (3): [11], [14], [30]

## Corrections applied to the manuscript

### [11] crossCERT — funding programme, project title, and duration were wrong

Manuscript said: "crossCERT (2021-2025). Cross Assessment of Energy Performance Certificates
(Horizon Europe project)..."

CORDIS (grant agreement 101033778, https://cordis.europa.eu/project/id/101033778) and the project's
own site (crosscert.eu) both state, verbatim:
- Funding programme: **Horizon 2020** (H2020), not Horizon Europe. The site's own funding
  disclaimer reads: "This project has received funding from the European Union's Horizon 2020
  research and innovation programme under Grant Agreement 101033778."
- Official project title: **"Cross Assessment of Energy Certificates in Europe"** (acronym
  crossCert), not "Cross Assessment of Energy Performance Certificates."
- Duration: **1 September 2021 to 30 November 2024**, not 2021-2025.

The Deliverable numbers/titles (D2.4 EPC cross-testing procedure, D3.5 Sensitivity analysis of
chosen input parameters on EPC outputs) and the "over 140 buildings across 10 member states" order
of magnitude were confirmed directly against crosscert.eu (the manuscript's in-text figure of "147
recruited buildings across ten member states" could not be independently confirmed beyond the site's
own "more than 140" wording, but is consistent with it and was not changed).

**Fix applied** (reference list only): year range corrected to (2021-2024); title corrected to
"Cross Assessment of Energy Certificates in Europe"; funding programme corrected to "Horizon 2020
project" with the grant agreement number added for traceability. In-text mentions of the acronym
"crossCERT" (stylised in all-caps CERT in the manuscript's prose, vs. CORDIS's "crossCert") were
left untouched — this is a branding/stylisation question, not a factual error, and the instruction
scope is the reference list plus wrong in-text *author* names, not project-name capitalisation.

### [14] Heidenthaler, Leeb, and "Loffler" — missing umlaut in author surname

Manuscript said "Loffler" both in the reference list and in-text (Section 2.3: "Heidenthaler, Leeb
and Loffler read the same class of unexplained certificate movement..."). Crossref
(10.1016/j.enbuild.2025.116892) and Semantic Scholar both give the author as **Gerhard Löffler**
(with umlaut).

**Fix applied**: corrected "Loffler" to "Löffler" in the reference-list entry [14] and in the
in-text author mention. Year (2025), venue (Energy and Buildings, 353, 116892) and DOI were all
independently confirmed correct and left unchanged — the article is available online (Crossref
deposit/license date late December 2025) with formal Volume 353 print-dated February 2026; the
manuscript's citation year of 2025 matches how the paper is indexed by Semantic Scholar
(publicationDate 2025-12-01, year 2025), so it was not changed, unlike the analogous online/print
split already flagged and annotated by the authors themselves at reference [12] (Semple and
Jenkins).

### [30] BRE RdSAP documentation — reference conflated two separate documents under one URL

Manuscript said: "Building Research Establishment (2025). RdSAP: Reduced Data Standard Assessment
Procedure, conventions and specification, versions 9.92, 9.93/9.94 and RdSAP 10. On behalf of the
Department for Energy Security and Net Zero." with a single URL
(`.../rdsap-10-specification-10-06-2025`).

Full-text extraction of the PDF at that single URL (114 pages) shows it is titled "BRE RdSAP10
Specification" (version 3.0, dated 9 June 2025) and contains **no mention anywhere** of RdSAP
versions 9.92, 9.93 or 9.94 — it documents RdSAP 10 only. The "9.92, 9.93/9.94" part of the title
therefore was not supported by the cited URL. However, a second, real BRE document exists and was
located and full-text-verified: "Conventions (v11.4) for RdSAP 9.92, 9.93 and 9.94" (applicable from
1 July 2024), at `https://bregroup.com/documents/d/bre-group/rdsap-conventions-11_4-from-01-jul-2024-`
— its opening line reads verbatim "This document contains conventions applicable to RdSAP 2012
version 9.92, 9.93 and 9.94." So the manuscript's title is accurate as a description of *two*
documents but only cited one of their URLs.

Neither document, on full-text search, contains the phrase "Department for Energy Security and Net
Zero" or "DESNZ" — the RdSAP10 Specification instead says (verbatim) "RdSAP specification has been
developed by BRE on behalf of the government." The more specific department attribution in the
manuscript could not be corroborated from either document's text (it is a plausible inference, since
DESNZ is the department that currently owns SAP/RdSAP policy, but not a verbatim-confirmed fact).

**Fix applied**: reference list entry now cites both documents by their specific, verified titles
and dates, with both URLs, and the government attribution is now the confirmable "on behalf of the
government" wording rather than the unconfirmed department name. Year field changed from a single
"(2025)" to "(2024-2025)" to reflect that the Conventions document is dated 1 July 2024 and the
RdSAP10 Specification 9 June 2025.

## References confirmed with no changes needed

[1] SI 2015/962 (legislation.gov.uk) — [2] DESNZ 2025 consultation and 2026 government response
(gov.uk) — [3] LOI n° 2021-1104 (Légifrance) — [4] Directive (EU) 2024/1275 (EUR-Lex/data.europa.eu)
— [5] EEMI (energyefficientmortgages.eu, EMF-ECBC, Brussels) — [6] Hardy and Glew (2019), Energy
Policy 129:1168-1178, DOI confirmed via Crossref — [7] Crawley et al. (2019), Energies 12(18):3523,
DOI confirmed — [8] Jenkins, Simpson and Peacock (2017), Energy 138:480-489, DOI confirmed — [9]
UFC-Que Choisir (2022) survey "du grand n'importe quoi, encore et toujours," independently confirmed
published 22 September 2022 via secondary press coverage (the organisation has since been renamed
"Que Choisir Ensemble," but was UFC-Que Choisir at time of publication) — [10] Cour des comptes
(2025), "La mise en oeuvre du diagnostic de performance énergétique," confirmed published 3 June
2025 on ccomptes.fr — [12] Semple and Jenkins (2020), Energy Policy 137:111127, DOI confirmed,
online/print date split as already annotated by the authors — [13] Yuan and Choudhary (2023), Energy
Policy 178:113581, DOI confirmed (Crossref renders the title with an em-dash rather than the
manuscript's colon; not a substantive discrepancy, not changed) — [15] Schaffer et al. (2026),
Lecture Notes in Civil Engineering (CLIMA 2025 proceedings), 1161-1170, DOI confirmed — [16] Collins
and Curtis (2018), Applied Energy 211:662-676, DOI confirmed — [17] Organ (2020), International
Journal of Building Pathology and Adaptation 39(4):581-601, DOI confirmed; online-first 22 Oct 2020,
formally print-dated 29 Oct 2021 in the issue, but 2020 matches standard indexing (Semantic Scholar)
and was not changed — [18] DESNZ (2026), EPC accuracy research, confirmed published 26 May 2026, 218
pp. on gov.uk — [19] Cozza et al. (2020), Energy and Buildings 224:110235, DOI confirmed — [20]-[24],
[32]-[34] the eight statistics-methodology references (Cohen 1960, Cohen 1968, Landis and Koch 1977,
Gwet 2008, Wilson 1927, Bowker 1948, Stuart 1955, Maxwell 1970) all DOI-confirmed exactly against
Crossref, author names, journals, volumes and pages all matching — [25] Kish (1965) Survey Sampling,
John Wiley and Sons, New York, confirmed via OpenLibrary (publisher "J. Wiley," New York, 1965) — [26]
MHCLG Energy Performance of Buildings Data (get-energy-performance-data.communities.gov.uk),
publisher, licence and 2012-onward domestic-certificate coverage confirmed — [27] ADEME dpe03existant
(data.ademe.fr), publisher, licence (Etalab 2.0) and July-2021-onward coverage confirmed — [28]
Scottish Government Domestic EPC quarterly extracts (statistics.gov.scot), publisher and quarterly
cadence confirmed (address-level fields carry a separate Royal Mail licence restriction alongside
the OGL, noted for completeness but not a citation error) — [29] RVO EP-Online (ep-online.nl),
publisher and description confirmed — [31] RIVM energielabels 2025 dataset, file
`energielabels_2025.zip` confirmed to exist on data.rivm.nl/data/alo/ — [35] Fuerst, McAllister,
Nanda and Wyatt (2015), Energy Economics 48:145-156, DOI confirmed.

## Method

Every DOI-bearing reference was resolved two ways: `doi.org/<doi>` redirect-followed to the
publisher landing page, and independently cross-checked against the Crossref REST API
(`api.crossref.org/works/<doi>`) for authors, container-title, volume, issue, page and
published-print/online date, so that publisher-side paywalls or JS-rendered landing pages (which
blocked several direct WebFetch attempts, e.g. ScienceDirect, IJBPA/Emerald) did not prevent
verification. Non-DOI references (statutes, an EU directive, a Horizon 2020 project, government and
national-register web pages, two BRE technical PDFs) were fetched and read directly; the two BRE
PDFs required local text extraction (`pdfplumber`) after WebFetch returned raw, undecoded PDF byte
streams for both. No reference was invented, guessed, or "corrected" without a positively identified
primary source; the one item flagged with residual uncertainty ([30]'s DESNZ department attribution)
is disclosed above rather than silently resolved either way.
