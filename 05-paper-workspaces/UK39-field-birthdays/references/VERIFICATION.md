# UK-39 Reference Verification

Verified against live sources (Crossref, publisher/DOI landing pages, official register/regulator sites) and cross-checked against the manuscript sentence each reference is attached to. Full detail per reference is in `references/verified.csv`. Reference numbers below match the current 27-row `verified.csv` / manuscript reference list.

## Counts by verdict (all 27 references)

- **CONFIRMED: 21** — refs 1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 13, 14, 16, 18, 21, 22, 23, 24, 25, 26, 27
- **CORRECTED: 6** — refs 9, 12, 15, 17, 19, 20
- **PROBLEM: 0**

Total: 27/27 references checked.

## S5 pass: the 6 new forecasting-literature references (this revision)

Refs [1], [2], [3], [12], [13], [27] were added in the current manuscript revision (the forecasting-under-breaks / real-time-data framing in Section 2.2, and the Diebold-Mariano test in Finding 6, Section 5.6). All six are real, correctly attributed, canonical works. Verdicts:

- **[1] Pesaran & Timmermann (2007), "Selection of estimation window in the presence of breaks," Journal of Econometrics 137(1), 134-161.** CONFIRMED. Crossref matches every field (title, authors, journal, volume/issue, pages, DOI 10.1016/j.jeconom.2006.03.010, which resolves 200). Content supports Section 2.2's forecasting-under-breaks framing and is the explicit target of the Section 5.6 attack ("the schema-naive analyst applies a textbook estimation-window reset ... in the manner Pesaran and Timmermann prescribe").
- **[2] Rossi (2013), "Advances in Forecasting under Instability," Handbook of Economic Forecasting, Volume 2B, 1203-1324.** CONFIRMED. Crossref, RePEc/EconPapers and IDEAS agree on title, sole authorship, pages and year; the DOI's embedded ISBN (978-0-444-62731-5) matches Volume 2B specifically (not 2A), with G. Elliott and A. Timmermann as editors, exactly as the manuscript's reference list states. DOI resolves 200. Content (window selection, discounted least squares, model averaging under instability) matches Section 2.2's description.
- **[3] Clements & Hendry (1998), Forecasting Economic Time Series, Cambridge University Press.** CONFIRMED. Crossref confirms title, both authors, publisher, 1998; DOI 10.1017/CBO9780511599286 resolves 200 to Cambridge Core. The book's central thesis (deterministic shifts, not stochastic breaks per se, are the dominant source of systematic forecast failure) matches the manuscript's attribution exactly.
- **[12] Croushore & Stark (2001), "A real-time data set for macroeconomists," Journal of Econometrics 105(1), 111-130.** CORRECTED (DOI only). The manuscript's DOI, 10.1016/S0304-4076(01)00072-**8**, returns HTTP 404. The correct DOI is 10.1016/S0304-4076(01)00072-**0** — confirmed both via Crossref lookup and by reconstructing it from the Elsevier PII (S0304407601000720), and it resolves 200 to the correct ScienceDirect record with identical authors/title/journal/volume/issue/pages. Every other field was already correct. This is a single-digit DOI typo, not a fabricated or misattributed reference; content (the ur-real-time-data-vintage paper) is exactly what Section 2.2 needs as the value-side complement to the schema-side field-birthday pathology. **Both `references/verified.csv` and the manuscript's own reference [12] (line ~273 of MANUSCRIPT.md) have been corrected to the right DOI.**
- **[13] Orphanides & van Norden (2002), "The Unreliability of Output-Gap Estimates in Real Time," Review of Economics and Statistics 84(4), 569-583.** CONFIRMED. Crossref matches exactly, including the "unreliability" title (the manuscript already has this right). DOI resolves 200. Content (real-time output-gap decisions can be sharply wrong because of subsequent revisions) supports the Section 2.2 real-time-data reliability point.
- **[27] Diebold & Mariano (1995), "Comparing Predictive Accuracy," Journal of Business and Economic Statistics 13(3), 253-263.** CONFIRMED. Crossref matches exactly. DOI resolves 200. This is the canonical equal-predictive-accuracy test; the manuscript's DM statistic and squared-error loss differential in Finding 6 (Section 5.6) are the standard formulation this paper introduces.

**No plausible-but-nonexistent reference was found among the 6.** The only issue was the one wrong digit in ref [12]'s DOI, now fixed in both the CSV and the manuscript.

## Ref [17] spot-check (MHCLG UPRN, previously flagged PROBLEM, now CORRECTED to November 2021)

Re-verified in this pass. The manuscript's current text (Section 5.3, Table 2, Appendix A, and the reference itself) states UPRN fields were added to the published EPC open-data extract in **November 2021**, distinct from energy assessors beginning to populate UPRNs from AddressBase in September 2020. This is corroborated by:
- Owen Boswarva's data-policy blog: "Since November 2021, DLUHC has appended UPRNs to most of the EPC data."
- The Ordnance Survey blog post on OS Open Identifiers enabling EPC data to incorporate UPRN, published 1 December 2021, discussing the addition as a recent event.
- The cited guidance-hub URL (`get-energy-performance-data.communities.gov.uk/guidance`) is live (200 OK) and correctly describes the England and Wales EPC open-data service, though it does not itself state the UPRN-addition date — the date rests on the independent corroborating sources above, as the CSV note already discloses.

The November 2021 date is confirmed correct and the reference is properly downgraded from the prior PROBLEM (which had flagged an erroneous "November 2020" in an earlier manuscript draft) to CORRECTED. No further action needed on ref [17].

## Historical corrections carried forward (pre-existing, confirmed still valid at current numbering)

- **[9] Brown, Durbin & Evans (1975).** Manuscript's pagination (149-192) does not match the journal's/Crossref's official pagination (149-163); 149-192 is a JSTOR combined article-plus-discussion range some secondary bibliographies propagate. DOI added (10.1111/j.2517-6161.1975.tb01532.x). Content correctly supports the CUSUM citation in Section 2.1 alongside ref [7].
- **[15] Rahm & Do (2000).** Original URL 404s (missing `/A00dec/` path segment); working URL confirmed at `http://sites.computer.org/debull/A00dec/A00DEC-CD.pdf`. Paper itself is a real, heavily-cited data-cleaning survey, correctly used in Section 2.2.
- **[17] MHCLG UPRN (see spot-check above).** Corrected to November 2021 throughout the manuscript; resolves the prior PROBLEM flag.
- **[19] ADEME DPE dataset.** The single cited URL (`data.ademe.fr/datasets/dpe-france`) resolves only to the pre-July-2021 generation, not "both generations" as claimed; the post-2021 generation is `data.ademe.fr/datasets/dpe03existant`. Recommend citing both URLs (already reflected in the manuscript's reference [19] and Section 3).
- **[20] RVO NTA 8800.** Original URL 404s (RVO site reorganised); working replacement confirmed live, verbatim-matching the citation.

## Methodological references (verified especially carefully)

The eight structural-break/CUSUM/software references — Andrews 1993 [5], Bai & Perron 1998 [6], Bai & Perron 2003 [7], Bai 1997 [8], Brown/Durbin/Evans 1975 [9], Ploberger & Krämer 1992 [10], Zeileis et al. 2002 [11], plus the antecedent [4] — were confirmed as real, correctly attributed papers via Crossref/DOI resolution or direct publisher fetch, with authors, journal, volume/issue, year and pages all matching (except ref [9]'s page range, corrected above). Each is cited in Section 2.1/2.4 for exactly the test it introduces.

**Ref [4] (UK-M4 antecedent):** confirmed as a genuine internal-programme working paper, not a document masquerading as an external publication. It exists at `05-paper-workspaces/UKM4-mortgage-multistate` under the title "What a Multistate Mortgage Model Can Learn from Public Loan-Level Data..."; its own abstract independently documents the Freddie borrower-assistance-code and payment-deferral-flag findings UK-39 describes as the antecedent's exemplar. Correctly carries no DOI/URL.

**Ref [16] (Freddie Mac release notes)** was checked unusually hard because so much of Section 5.2/Finding 2 and Table 2/Appendix A rests on it: the live PDF was fetched and read directly, corroborating every specific claim attributed to it (Release 25 September 2020, Release 21 October 2018, Release 24 April 2020, Release 28 July 2021). No discrepancies found.

## Citation-support checks (new refs, this pass)

- [1], [2], [3] each support exactly the sentence in Section 2.2 that names them (post-break estimation windows; the wider instability-forecasting survey; deterministic shifts as dominant forecast-failure source), and [1] specifically is the named method the Section 5.6 attack pipeline follows.
- [12], [13] together support the real-time-data (value-side revision) positioning in Section 2.2, correctly framed as orthogonal to and additive with the paper's schema-side field-birthday pathology.
- [27] supports the equal-predictive-accuracy test used in Finding 6 (Section 5.6); the manuscript's DM formula matches the standard definition.

No fabricated or plausible-but-nonexistent references were found among the 27.
