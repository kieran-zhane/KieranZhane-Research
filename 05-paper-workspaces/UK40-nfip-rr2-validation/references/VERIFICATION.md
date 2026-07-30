# Reference verification — UK40 (NFIP Risk Rating 2.0 validation)

Verified against: DOI resolvers (doi.org), Crossref API (api.crossref.org/works), publisher
landing pages (AEA, Elsevier/ScienceDirect, Nature, Wiley, Taylor & Francis), the FEMA/OpenFEMA
website and live API endpoints, GAO.gov, CRS mirrors (everycrsreport.com), NBER.org, the Dallas
Fed research-papers site, Google Scholar, and the Journal of Catastrophe Risk and Resilience's
own site (journalofcrr.com) for the two references that carry that journal's DOI prefix.
23 references checked, all in Section "References" of MANUSCRIPT.md ([1]–[23]).

Overall: 21 CONFIRMED as originally written, 2 CORRECTED (applied to the manuscript), 0 marked
UNVERIFIED outright. One CONFIRMED reference ([9]) carries a critical, non-bibliographic flag
that the author should see before submission (below).

## Corrections applied to MANUSCRIPT.md

**[17] Boudreault, Grenier, Pigeon, Potvin (2020) — missing co-author.**
Crossref (via DOI 10.1080/10920277.2019.1667830) and the Taylor & Francis landing page both list
a fifth author, **Richard Turcotte**, omitted from the manuscript's reference-list entry and from
the in-text mention in Section 2.5. Also added the page range 251-274 (present at the publisher
and on Crossref, absent from the manuscript entry). Volume/issue (24(2)) and year (2020, matching
the print date of 2 April 2020; online 18 December 2019) were already correct.
- Reference list: `Boudreault, M., Grenier, P., Pigeon, M., and Potvin, J.-M.` → `Boudreault, M.,
  Grenier, P., Pigeon, M., Potvin, J.-M., and Turcotte, R.`; added `, 251-274` after `24(2)`.
- Section 2.5 in-text: `Boudreault, Grenier, Pigeon and Potvin price flood insurance...` →
  `Boudreault, Grenier, Pigeon, Potvin and Turcotte price flood insurance...`.

**[18] Zhang, Lin, Kunreuther — missing volume/issue/pages, print year.**
Crossref (DOI 10.1111/risa.14048) gives published-online 24 October 2022 but published-print
August 2023, volume 43, issue 8, pages 1627-1640. The manuscript cited only "(2022). ... Risk
Analysis." with no volume/issue/pages. Corrected the reference-list entry to the standard
print-issue citation: `(2023)` and `43(8), 1627-1640` added. DOI unchanged (already correct).
No in-text author-name issue for this reference.

## Notes and flags (no manuscript change made)

**[9] Dusseau, Zobel, Schwalm (2026) — post-publication correction notice on the source itself.**
This reference is bibliographically CONFIRMED — title, three-author list, journal (Journal of
Catastrophe Risk and Resilience), volume 4 article 1, DOI 10.63024/k6yh-a2v6, and the 20 February
2026 publication date all match the publisher's own article page exactly. However, that same page
carries an editorial notice, quoted here in full: *"The authors have alerted the Journal to data
and methodological errors. The paper is currently undergoing post-publication peer review to
assess a major correction."* This is not a citation error and I have not altered the reference or
any text that relies on it, per the instruction to change nothing but confirmed/wrong bibliographic
detail. But [9] is load-bearing throughout the manuscript — it is the paper's chosen "closest
existing validation" comparator, discussed at length in Sections 2.3, 2.6, 6.1 and the abstract's
framing ("within 4 per cent of historical NFIP losses"). The author should check
https://journalofcrr.com/research/04-01-dusseau-et-al/ directly before submission, since a major
correction to that paper's burn-rate comparison could change how Section 6.1's juxtaposition
should be framed.

**[6] and [9] — DOIs do not resolve via doi.org or the Crossref API.**
Both `10.63024/32za-vmy3` ([6]) and `10.63024/k6yh-a2v6` ([9]) return HTTP 404 from doi.org and
from api.crossref.org/works/{doi}, and neither DOI appears in the 19-item Crossref list of works
registered under prefix 10.63024 (which the same prefix lookup confirms is owned by "The Journal
of Catastrophe Risk and Resilience"). I did not treat this as invalidating the references: both
DOIs, exactly as cited, along with matching authors, titles, volume/article numbers and dates,
are printed on the publisher's own article pages (journalofcrr.com/research/03-07-gourevitch-et-al/
and .../04-01-dusseau-et-al/), and Google Scholar independently indexes both under the same venue
and year. The likeliest explanation is a very new, small journal whose DOI registrations have not
yet propagated to the Crossref public index. Flagging so the author can re-check doi.org resolution
closer to submission, since a referee who tries to click the DOI today will hit a dead link.

**[3] Horn, CRS Report R45999 — "updated 28 May 2024" not independently confirmable from R45999
itself.** everycrsreport.com's archive of R45999 tops out at a version dated 4 April 2022, and
crsreports.congress.gov blocks automated fetches (403/JS-gated on every attempt). However, CRS
Insight IN11777 — the report's own named companion product, same author (Diane P. Horn), same
topic — is independently confirmed via everycrsreport.com to have been most recently updated on
**28 May 2024**, the identical date the manuscript gives for R45999. Companion CRS products by the
same analyst are routinely refreshed together, so I read this as corroborating rather than
contradicting the manuscript's date, and made no change. Title, author, and report number for
R45999 are independently confirmed.

**[8] Ge, Johnson, Tzur-Ilan — SSRN mirror title differs slightly from the working-paper title.**
The Dallas Fed working paper (WP 2505, DOI 10.24149/wp2505) title matches the manuscript exactly:
"Climate Risk, Insurance Premiums and the Effects on Mortgage and Credit Outcomes." Crossref lists
the companion SSRN posting (4992281) under a slightly different working title, "Rising Insurance
Premiums' Effect on Mortgage Delinquency and Relocation" — a common artefact of SSRN indexing an
earlier draft title of the same underlying paper. The manuscript only cites the SSRN ID
parenthetically as a mirror, not as an independent title, so no correction was made.

## Per-reference verdicts

| ref | short cite | verdict | key source(s) |
|---|---|---|---|
| 1 | FEMA (2022), RR2.0 Methodology and Data Sources | CONFIRMED | fema.gov PDF; Milliman review dates (draft 28 Sep 2020 / revised 11 Mar 2021 / final 25 Mar 2021) match the PDF verbatim |
| 2 | Biggert-Waters PL 112-141; Homeowner Flood Ins. Affordability Act PL 113-89 | CONFIRMED | govinfo.gov PLAW pages; Biggert-Waters is Division F of PL 112-141 (MAP-21), enacted 6 Jul 2012; PL 113-89 enacted 21 Mar 2014 |
| 3 | Horn, CRS R45999 (updated 28 May 2024) + IN11777 | CONFIRMED | everycrsreport.com (title, author, report number; date corroborated via companion IN11777) |
| 4 | Mulder & Kousky (2023), AEA P&P 113:299-303 | CONFIRMED | Crossref + pubs.aeaweb.org |
| 5 | Ortega & Petkov (2025), JEEM 134:103228 | CONFIRMED | Crossref; IZA DP 17021 companion confirmed via iza.org |
| 6 | Gourevitch, Snyder & Kousky (2025), JCRR 3(7) | CONFIRMED | journalofcrr.com article page (exact author/affiliation/DOI/date match) |
| 7 | Keys & Mulder (2024), NBER WP 32579 | CONFIRMED | nber.org/papers/w32579 |
| 8 | Ge, Johnson & Tzur-Ilan (2025), Dallas Fed WP 2505 | CONFIRMED | dallasfed.org (title matches verbatim); see SSRN note above |
| 9 | Dusseau, Zobel & Schwalm (2026), JCRR 4(1) | CONFIRMED — see critical flag above | journalofcrr.com article page; carries publisher's own correction notice |
| 10 | Wing, Pinter, Bates & Kousky (2020), Nat. Comm. 11:1444 | CONFIRMED | Crossref |
| 11 | GAO-23-105977 (31 Jul 2023) | CONFIRMED | gao.gov |
| 12 | Nayak, Zhang, Gentine & Lall (2025), npj Nat. Hazards 2(1) | CONFIRMED | Crossref |
| 13 | Nayak, Gentine & Lall (2025), Nature Water 3(11):1256-1267 | CONFIRMED | Crossref |
| 14 | Wagner (2022), AEJ:EP 14(3):380-421 | CONFIRMED | Crossref + pubs.aeaweb.org |
| 15 | Bradt, Kousky & Wing (2021), JEEM 110:102515 | CONFIRMED | Crossref |
| 16 | Boudreault & Ojeda (2022), Ins. Math. Econ. 107:349-360 | CONFIRMED | Crossref |
| 17 | Boudreault, Grenier, Pigeon, Potvin (& Turcotte) (2020), NAAJ 24(2):251-274 | **CORRECTED** | Crossref (twice) + tandfonline.com — added missing 5th author and pages |
| 18 | Zhang, Lin & Kunreuther, Risk Analysis 43(8):1627-1640 | **CORRECTED** | Crossref — added vol/issue/pages, print year 2023 |
| 19 | Gourevitch et al. (2023), Nature Climate Change 13(3):250-257 | CONFIRMED | Crossref |
| 20 | OpenFEMA NFIP Redacted Policies v3 | CONFIRMED | live fetch of api/open/v3/NfipPolicies |
| 21 | OpenFEMA NFIP Redacted Claims v3 | CONFIRMED | live fetch of api/open/v3/NfipClaims |
| 22 | OpenFEMA API documentation / data dictionary | CONFIRMED | fema.gov OpenFEMA pages; API structure verified live |
| 23 | Dombrowski, Ratnadiwakara & Slawson (2021), J. Real Estate Lit. 28(2):190-212 | CONFIRMED | Crossref (online-first date Feb 2021 matches manuscript's cited year; print Jul 2020) |

## Manuscript edits made

File: `manuscript/MANUSCRIPT.md`
1. Reference [17]: added missing author "Turcotte, R." and page range "251-274".
2. Reference [18]: changed year 2022 → 2023 (print/issue year) and added "43(8), 1627-1640".
3. Section 2.5, in-text: "Boudreault, Grenier, Pigeon and Potvin" → "Boudreault, Grenier, Pigeon,
   Potvin and Turcotte" (matches the corrected author list of [17]).

No other text was changed.
