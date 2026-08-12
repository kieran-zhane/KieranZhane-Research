# UK39 (Field Birthdays) — Reference Verification

Verified against primary sources: Crossref metadata API (authoritative registration
records), DOI resolution, publisher/journal pages, and the government/institutional
pages, statutes and internal working-paper files cited directly. All 51 references
in the current MANUSCRIPT.md were checked (this manuscript has grown considerably
since an earlier, 27-row verification pass — Section 2.1's expanded literature
review added most of refs 6, 7, 9-16, 33-39, so this pass fully supersedes the
earlier one). Where a DOI/Crossref record was available it was treated as
authoritative for title/authors/venue/volume/issue/pages/year; for the eleven
non-DOI government, institutional and dataset citations ([40]-[44], [46]-[51]) the
cited URL (or, for two BRE PDFs and the Freddie Mac release notes, the downloaded
document itself) was fetched and its content checked against the citation and,
where applicable, against the specific factual claim the manuscript attaches to it.

## Result

- 51 references checked
- 46 CONFIRMED as given
- 5 CORRECTED (below); all 5 corrections have been applied directly to
  MANUSCRIPT.md's reference list
- 0 UNVERIFIED / could not be checked

## Corrections applied

**[8] Zhane, K. (2026) — wrong title for an internal self-citation.**
The manuscript's reference list gave the title "Administrative field population
histories as a measurement instrument: the field-birthday pathology in a
mortgage-performance panel" for the programme's own antecedent working paper,
"reference UK-M4." The actual UK-M4 manuscript, on disk at
`05-paper-workspaces/UKM4-mortgage-multistate/manuscript/MANUSCRIPT.md` (and
mirrored at `06-papers-by-status/Completed Papers/UK-M4/README.md`), is titled
"What a Multistate Mortgage Model Can Learn from Public Loan-Level Data, and What
It Cannot: Instrument Change, Degenerate Support and Absent Discrimination." The
citation target is correct — UK-M4's abstract independently documents the same
borrower-assistance-code (2014) and payment-deferral-flag (2016) population starts
that UK39 says the antecedent paper used as its exemplar — only the stated title was
wrong, evidently a leftover from an earlier working title of UK-M4. Corrected in
MANUSCRIPT.md's reference [8]. (An earlier verification pass, before Section 2.1 was
expanded, had actually found and quoted UK-M4's real title in passing but did not
flag the mismatch — this pass corrects it.)

**[11] Slavova et al. (2018) — a co-author was dropped.**
Crossref's author list for DOI 10.1186/s40621-018-0165-8 is Slavova, Costich, Luu,
Fields, Gabella, Tarima **and Bunn, T. L.** (seven authors); the manuscript's
reference list stopped at six, omitting Bunn. Corrected in MANUSCRIPT.md's
reference [11].

**[33] Gebru et al. (2021), "Datasheets for Datasets" — a co-author was dropped.**
Crossref and Semantic Scholar both give the author list as Gebru, Morgenstern,
Vecchione, Vaughan, Wallach, Daumé **and Crawford, K.** (seven authors); the
manuscript's reference list stopped at six, omitting Crawford. Corrected in
MANUSCRIPT.md's reference [33].

**[40] Freddie Mac release notes — wrong document title.**
The manuscript cited the document at the given URL as "General User Guide and
Release Notes." Freddie Mac's own dataset landing page
(freddiemac.com/research/datasets/sf-loanlevel-dataset) lists "General User Guide"
and "Release Notes" as two separate, separately linked documents; the cited URL's
own link text there is exactly "Release Notes," and the downloaded PDF's header
reads "Single-Family Loan-Level Dataset / Release Notes," not a combined title. All
of the substantive claims sourced to this reference (Release 25 September 2020
adding the disaster, assistance and deferral fields in one release; Release 21
October 2018 adding estimated LTV for cycles on/after April 2017; Release 24 April
2020 adding removal UPB and delinquent accrued interest; Release 28 July 2021
adding monthly modification cost) were independently confirmed by parsing the live
document with pypdf, so only the title needed correction — corrected in
MANUSCRIPT.md's reference [40]. (The document is continuously updated — it is now
at Release 47/July 2026 — so "January 2026 edition, retrieved 2026-07-24" is left as
originally stated; on 2026-07-24, five days before Release 47 published, Release 46
of 2026-01-28 would indeed have been the current edition, so no date correction is
needed.)

**[41] UK EPC UPRN citation — URL pointed at the wrong page.**
The manuscript's cited URL (`.../guidance`) is a general guidance hub that does not
itself mention UPRNs. The specific claim ("Unique Property Reference Number fields
added to the published extract November 2021") is stated verbatim on a sub-page,
`.../guidance/changes-to-the-format-and-methodology` ("November 2021 – UPRNs
(Unique Property Reference Numbers) were added to the data."). The department name
(Ministry of Housing, Communities and Local Government) and the underlying fact are
both correct; only the URL has been sharpened to point at the page that actually
supports the claim. Corrected in MANUSCRIPT.md's reference [41].

## Notes on verification method by reference type

- **[1]-[7], [9], [10], [12]-[39], [45]** (DOI-bearing academic articles/books/
  chapters): checked against the Crossref API record for the exact DOI given, which
  returns title, full author list, container title, volume, issue, pages and
  publication year as registered by the publisher. All matched on every field
  except the two dropped-author cases noted above. A follow-up `curl -L` batch
  against `doi.org` for all 40 DOI-bearing references returned HTTP 200 for
  publishers that don't bot-block a bare `curl` (Elsevier's `linkinghub`, Cambridge
  Core, Copernicus, Springer's ER2015 chapter host, Wiley's IEEE-adjacent hosts,
  RSS/Cambridge, IEEE ST&T) and HTTP 403 for those that do (JSTOR/Econometrica
  mirrors, Wiley, Taylor & Francis, SAGE, ACM, BMJ, GigaScience/OUP) — the 403s are
  anti-scraping responses to a bare `curl`, not evidence of a broken or incorrect
  DOI, and every one of those DOIs independently resolved through the Crossref
  metadata record and, in several cases, through a successful browser-style
  WebFetch redirect chain earlier in the same check.
- **[4]** additionally cross-checked via Elsevier's shop page for ISBN
  9780444627315, which confirms Volume 2B, 1st edition, July 2013, edited by Graham
  Elliott and Allan Timmermann — exactly the in-text editor attribution.
- **[8]** internal programme working paper: verified by reading the actual
  manuscript file on disk rather than an external source (see correction above).
- **[40], [46], [47]** (Freddie Mac release notes; two BRE PDFs): these PDFs render
  as compressed streams to a naive fetch, so each was downloaded with `curl` and
  parsed locally with `pypdf` to extract real text, then checked against the
  specific release-by-release and version-by-version claims the manuscript makes
  (Section 5.4, Table 2, Appendix A for Freddie; Sections 5.1/5.5 for the two BRE
  documents).
- **[41]-[44], [48]-[51]** (government/institutional guidance pages, statutes,
  open-data dataset pages): fetched directly and checked for the specific dated
  claim or document identity the manuscript attaches to each.
- No reference required inventing or guessing a correction; every correction above
  is drawn directly from a primary source (Crossref's registered author list, the
  cited institution's own site, or the cited internal manuscript file). No reference
  was left UNVERIFIED — every one of the 51 was either confirmed as given or
  corrected against a primary source that was actually retrieved.

## Prior verification pass (27-reference manuscript revision, superseded)

An earlier pass in this workspace verified a 27-reference version of the manuscript
(before Section 2.1's literature review was expanded to add the climate-
homogenization, survey-redesign, ICD coding-transition, EHR/health-informatics and
several finance/EPC-literature references now numbered [6], [7], [9]-[16], [33]-[39]
above). That pass's corrections — the Brown/Durbin/Evans page range and missing
DOI, the Croushore & Stark DOI typo, the Rahm & Do URL path, the UPRN date
(November 2021, not an earlier draft's incorrect "November 2020"), and the ADEME/
RVO URL fixes — are all still present and correct in the current manuscript; this
pass re-confirmed each of them independently under the new numbering rather than
assuming they still held.

## Scope note

Only the reference list (Section "References") was corrected, and only where a
primary source contradicted it. No in-text author names elsewhere in the manuscript
were found to be wrong — the prose mentions of Andrews, Bai and Perron, Brown/
Durbin/Evans, Ploberger and Krämer, and Diebold and Mariano all match their
corresponding reference-list entries and the primary-source author lists. No
numerical results, claims, or other prose were changed.

## JOS-revision note, 2026-08-12

The manuscript was rebuilt for the Journal of Official Statistics from the
certified claim set of the v2 adjudication. Its reference list now carries 45
entries. Forty-two are drawn unchanged (renumbered) from the 51 verified above,
with all five earlier corrections carried over; six of the 51 were dropped with
the withdrawn material (Inoue et al.; Clements and Hendry; Venema et al.;
Perez-Benito et al.; Bai 1997; Bai and Perron 2003 -- the last two because the
rebuilt manuscript uses only the single-shift sup-F, citing Andrews 1993 and
Bai and Perron 1998 for the toolkit; Harrison et al. was already unused).
Three references are new, verified against the Crossref API on 2026-08-12 and
appended to verified.csv as rows JOS-33 to JOS-35: Newey and West (1987),
Politis and Romano (1994) and Wilson (1927), which source the Newey-West
variance, the stationary bootstrap and the Wilson score bound named in the
manuscript's methods. Reference [9] (MHCLG open-data service change log) was
additionally re-retrieved directly on 2026-08-12 and its November 2021 entry
re-confirmed verbatim: "UPRNs (Unique Property Reference Numbers) were added
to the data."
