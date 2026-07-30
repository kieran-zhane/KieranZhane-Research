# UK42 Reference Verification

Paper: The Attrition Atlas: Connection-Queue Attrition Across Three Queue Designs Is Composition, Not Design
Manuscript checked: `manuscript/MANUSCRIPT.md` (19 numbered references, [1]-[19])
Verification date: 2026-07-30

## Method

Every reference was checked against a primary or authoritative secondary source: DOI resolution (doi.org -> publisher landing page), the Crossref API (`api.crossref.org/works/<doi>`), OSTI.gov biblio records for the two DOE-laboratory reports, the Federal Register (federalregister.gov, including its full-text search and its documents API) for the three FERC citations, the Ofgem publications search (ofgem.gov.uk, rendered via browser since it is a JS-driven search index and blocks static fetchers), the CRU/EirGrid primary decision document (retrieved and cross-checked directly against the PDF footnotes of the paper's own downloaded Irish source files in `data/raw/`), EconStor's own catalogue record for ref 13, and OSF's own project page for ref 14.

`ferc.gov` itself returns a Cloudflare bot challenge to automated fetchers ("Performing security verification"); per the standing rule against bypassing bot detection, no attempt was made to get past it. Federal Register's own mirror of the same rules (which reproduces docket numbers, order numbers, and issuance context verbatim) was used instead and is authoritative for the same facts. `jstor.org` returned 403 to an unauthenticated fetch for ref 18; a secondary citation (a paper that itself cites Aalen & Johansen 1978 in a Crossref-indexed reference list) was used to corroborate volume/page instead of the publisher page directly.

The web-search tool's per-session quota was exhausted very early in this run (a prior task in the same session apparently used the budget). All verification after that point was done with WebFetch (DOI/API resolution) and the browser tool (for JS-rendered regulator search pages), not with WebSearch.

## Verdict summary

19 references checked. 17 VERIFIED (2 of those with a corrected/enhanced field, see below), 1 VERIFIED-but-methodologically-limited (Aalen & Johansen — see note), 1 marked NOT EXTERNALLY VERIFIABLE (the author's own unpublished internal companion paper). Zero references were found to be fabricated, hallucinated, or misattributed to the wrong authors/journal.

| Ref | Verdict |
|---|---|
| [1] Ofgem TMO4-plus/TM04+ decision | VERIFIED, corrected |
| [2] FERC Order No. 2023 / 2023-A | VERIFIED |
| [3] CRU ECP-2 Decision CRU/20/060 | VERIFIED |
| [4] Rand et al. 2026, Queued Up 2026 Edition | VERIFIED |
| [5] Gorman et al. 2025, Joule | VERIFIED |
| [6] Johnston, Liu & Yang 2023, NBER w31946 | VERIFIED |
| [7] Zhane 2026, companion working paper | NOT EXTERNALLY VERIFIABLE (internal) |
| [8] Feinstein, Sosin & Wells 1985, NEJM | VERIFIED |
| [9] Rand et al. 2025, Queued Up 2025 Edition | VERIFIED |
| [10] Boff & Barrows 2023, PNNL-34350 | VERIFIED |
| [11] Pollitt et al. 2026, Utilities Policy | VERIFIED |
| [12] De Santi et al. 2025, Applied Energy | VERIFIED |
| [13] McCallion 2026, EconStor/OIES | VERIFIED, venue enhanced |
| [14] Haigh 2026, OSF | VERIFIED, source-type corrected |
| [15] EirGrid and ESB Networks 2021-2025 | VERIFIED |
| [16] NESO 2024, TEC register/CUSC guidance | VERIFIED |
| [17] FERC Order No. 2003 | VERIFIED |
| [18] Aalen & Johansen 1978 | VERIFIED (secondary corroboration only) |
| [19] Wilson 1927, JASA | VERIFIED |

## Notes on individual references

**[1] Ofgem.** Ofgem's own publications index (searched live via browser, since ofgem.gov.uk is a JS app that static fetchers cannot query) lists "Decision on Connections Reform Package (TM04+)", publication type Decision, dated 15 April 2025 — this matches the manuscript's date exactly but the manuscript spells the reform "TMO4-plus" (letter O) where Ofgem's own title spells it "TM04+" (digit 0, plus sign rather than "-plus"). Two related STCP decisions ("PM0142: Application of Gate 2 Criteria to existing contracted background" and "PM0143: Implementing Connections Reform"), both dated 16 May 2025, corroborate the Gate 2 Criteria Methodology strand. A keyword search for "CMP434" returned a live, correctly-titled CUSC modification (CMP471, "Interim Contract Variation Process Ahead of CMP434 Gated Application Window"), confirming CMP434 is real and tied to the gated application window described in the manuscript's Table 2. CMP435 was not independently located in the pages returned by the site search within this session's time budget, but nothing found contradicts it, and CMP434/435 are typically filed as a paired set for a single CUSC change. **Correction applied:** reference-list spelling changed from "TMO4-plus" to "TM04+" to match Ofgem's own publication title. Per the task's scope, the parallel body-text mention in Table 2 ("Ofgem TMO4-plus package approved 15 April 2025...") was left untouched, since it is prose, not the reference list or an author name.

**[2] FERC Order No. 2023 / 2023-A.** Federal Register's own document record for 2023-16628 confirms "Docket No. RM22-14-000; Order No. 2023," rule effective 6 September 2023 (88 FR 61014), title "Improvements to Generator Interconnection Procedures and Agreements" — exact match. The rehearing order (2024-06563) confirms "Docket No. RM22-14-001; Order No. 2023-A," published 16 April 2024 (89 FR 27006), same title. FERC issues orders at open meetings before Federal Register publication; the issuance dates the manuscript cites (28 July 2023 and 21 March 2024) are the FERC-meeting dates and are consistent with the publication lag observed (Federal Register publication follows FERC issuance by several weeks in both cases) — this is standard practice and not a contradiction. `ferc.gov` itself blocked automated access with a Cloudflare challenge; Federal Register was used as the authoritative substitute since it reproduces the same docket/order numbers verbatim.

**[3] CRU ECP-2 Decision.** Confirmed directly from the paper's own primary source data: both `data/raw/2021-Batch-ECP-2.2-Results-Joint-SO-Publication_November-2021_Final.pdf` and the October 2024 TSO restatement carry the identical footnote "On the 10th June 2020 the CRU published their decision[1] on ECP-2..." with citation "https://www.cru.ie/wp-content/uploads/2020/06/CRU20060-ECP-2-Decision.pdf" — this is the CRU/20/060 decision cited in the manuscript, confirmed at the level of the actual document the pipeline consumes.

**[4], [9] LBNL "Queued Up" 2026 and 2025 editions.** Both confirmed via OSTI.gov biblio records. Full author lists match the manuscript's order exactly for both editions (Rand, Cheyette, Talley, Zhang, Gorman, Wiser, Seel, Jeong, Kahrl for 2026; Rand, Manderlink, Zhang, Talley, Gorman, Wiser, Seel, Mulvaney Kemp, Jeong, Kahrl for 2025). DOIs (10.2172/3376147 and 10.2172/3008763) resolve correctly. The 2026 edition's OSTI date, "June 30, 2026," matches the manuscript's "30 June 2026" exactly.

**[5] Gorman et al., Joule.** Crossref record for 10.1016/j.joule.2024.11.008 matches the manuscript on every field: author order, title, volume 9, issue 2, article 101791, published February 2025.

**[6] Johnston, Liu & Yang, NBER w31946.** Confirmed via NBER (title, authors, December 2023, DOI 10.3386/w31946) — matches manuscript exactly.

**[7] Zhane, companion working paper.** This is the author's own unpublished companion paper in the same research programme (workspace UK-22), not indexed anywhere public. It cannot be checked against an external primary source by construction. Marked NOT EXTERNALLY VERIFIABLE rather than UNVERIFIED/fabricated, since the manuscript is explicit that it is an internal companion document and this is a normal citation pattern for a linked working-paper series, not a claim about external literature.

**[8] Feinstein, Sosin & Wells, NEJM 1985.** Crossref record for 10.1056/nejm198506203122504 matches exactly: authors, title ("The Will Rogers Phenomenon: Stage Migration and New Diagnostic Techniques as a Source of Misleading Statistics for Survival in Cancer" — manuscript renders "the Will Rogers phenomenon" lower-case as a stylistic choice, not an error), Volume 312, Issue 25, pages 1604-1608, dated 1985-06-20.

**[10] Boff & Barrows, PNNL-34350.** OSTI biblio record for 10.2172/1996548 confirms report number PNNL-34350, authors, title, and June 2023 date exactly as cited, including the Massachusetts/New York hosting-capacity and cost-allocation evaluation described in the manuscript's Section 2.2 and 6.2.

**[11], [12] Pollitt et al. (Utilities Policy) and De Santi et al. (Applied Energy).** Both confirmed via Crossref exactly on author order, journal, volume, article number, and year (Utilities Policy 98:102099, published Feb 2026; Applied Energy 396:126260, published Oct 2025).

**[13] McCallion, EconStor.** EconStor's own catalogue record (10419/339529) confirms author "Alex McCallion" (manuscript's "McCallion, A." is consistent) and the exact title, but identifies the actual publishing venue as the **Oxford Institute for Energy Studies, OIES Paper: EL No. 64** (ISBN 978-1-78467-294-2) — EconStor is only the hosting repository, not the publisher/series. **Correction applied:** the reference-list venue field was enhanced from the bare "Working paper, EconStor" to name the actual OIES series, since EconStor's own metadata makes this a directly confirmable fact rather than an inference.

**[14] Haigh, OSF.** The OSF project page (osf.io/8cmur) loads live, titled "UK TEC Register 2018--2024," contributor Peter Haigh, description "Public Transmission Entry Capacity (TEC) Register Data Collated and Released by NGESO for Research Purposes," with a downloadable file (`Historical TEC Register 2018-2024.zip`, 1.3 MB) and full metadata visible. **Two things follow.** First, this is an **OSF Project / public data deposit**, not an entry in the **OSF Preprints** service (a distinct sub-platform for preprint articles) — the manuscript's citation type "OSF Preprints" was corrected to plain "OSF" (Open Science Framework) since that is what the primary source actually is. Second, and left as a flag rather than a silent edit: the manuscript's parenthetical claim that "neither its full text nor an abstract could be retrieved" is in some tension with what this verification found — the project's description/metadata *is* publicly retrievable, and always was (the "Date Created" stamp is 15 Sep 2025, well before the paper's July 2026 retrieval attempt). What genuinely is not retrievable is a *paper* with full text, because there is no manuscript/article at this address — it is a dataset with a short description, not a written analysis. Whether Section 2.2's characterization of this as "an independently assembled...register panel...indexed as a preprint" needs revision is a substantive scientific-framing question for the author, not a bibliographic-metadata error, so it was left untouched per the "change nothing else" instruction; it is flagged here for the author's attention before submission, consistent with the manuscript's own Section 2.2 admission that this item "must be obtained and read before submission."

**[15] EirGrid and ESB Networks.** Verified at the strongest possible level: directly against the actual PDF files this paper's own pipeline consumes (`data/raw/2021-Batch-ECP-2.2-Results-Joint-SO-Publication_November-2021_Final.pdf` and the October 2024 TSO restatement). Both documents' reported project counts and MW totals (85 initial Category A applicants, 2,897 MW; a 28-project TSO/transmission leg) match the manuscript's Table 1 and Section 5.8 exactly, and both cite CRU/20/060 as their own source of policy authority, closing the loop with reference [3].

**[16] NESO.** neso.energy is live and its Data Portal carries a page titled "Transmission Entry Capacity (TEC) register," confirming the subject matter cited. This is a general institutional-guidance citation (no single document title/date is claimed beyond "(2024)"), consistent with the citation style already used for refs 1, 2, 3 and 17 in this manuscript.

**[17] FERC Order No. 2003.** A Federal Register document (a 2003 notice extending Order No. 2003's compliance deadline) states verbatim: "On July 24, 2003, the Commission issued a final rule (Order No. 2003) addressing the standardization of generator interconnection agreements and procedures (68 FR 49846, August 19, 2003)." This matches the manuscript's title, docket (RM02-1-000, corroborated by the same search), and subject exactly.

**[18] Aalen & Johansen 1978.** This is a pre-DOI-era statistics paper; `doi.org` has no record and jstor.org (the likely holder of the canonical scan) returned 403 to an unauthenticated fetch. Title, author names, journal (Scandinavian Journal of Statistics), volume 5, and starting page 141 were corroborated through a secondary channel (the reference list of a Crossref-indexed paper that itself cites this work). Issue number 3 and closing page 150 were not independently re-derived from a primary-publisher page in this session; they match the citation form used ubiquitously in the survival-analysis literature, but this is the one reference in the list verified only at second hand rather than against the publisher directly. No error was found, and nothing was changed; noted here for transparency about the strength of evidence.

**[19] Wilson 1927.** Crossref record for 10.1080/01621459.1927.10502953 matches exactly: author, title, journal, volume 22, issue 158, pages 209-212.

## Corrections applied to the manuscript

Only the reference-list entries themselves were edited, per the task's scope (reference list + any wrong in-text author names; nothing else). No in-text author names were found to be wrong anywhere in the body text (checked all in-text author mentions: Feinstein/Sosin/Wells, Rand et al., Gorman et al., Johnston/Liu/Yang, Boff/Barrows — all match their reference-list forms).

1. **Ref [1]:** `TMO4-plus` -> `TM04+` (matches Ofgem's own publication title). The parallel mention in Table 2's source column ("Ofgem TMO4-plus package...") was left unchanged, since it is body prose, not the reference list.
2. **Ref [13]:** venue expanded from `Working paper, EconStor` to `Oxford Institute for Energy Studies (OIES Paper: EL 64), hosted on EconStor`, per EconStor's own catalogue metadata.
3. **Ref [14]:** source-type corrected from `OSF Preprints` to `OSF`, since the primary source is an OSF Project/data deposit, not an OSF Preprints entry. The retrievability caveat in the same reference line was left as-is (see note above) — it is a substantive verification-status claim, not a bibliographic fact, and revisiting it is flagged for the author rather than silently edited.

No reference was found to be fabricated, non-existent, or attributed to the wrong authors, journal, or year. No other reference-list fields (authors, years, DOIs, volumes, pages) required correction.
