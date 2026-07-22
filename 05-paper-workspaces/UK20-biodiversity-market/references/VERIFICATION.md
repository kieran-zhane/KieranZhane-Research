# UK20 reference verification (S5)

12 references checked against primary sources (DOI resolvers via Crossref, Semantic Scholar,
publisher pages, legislation.gov.uk, and GOV.UK / environment.data.gov.uk). Verdicts and full
citation metadata are in `references/verified.csv`. This file explains what was checked, what
was wrong, and exactly what was changed in `manuscript/MANUSCRIPT.md`.

## Summary

- 7 references verified as originally written (no change): [1], [3], [4], [6], [8], [12], and [2] (with one flagged note, not corrected — see below).
- 5 references corrected in the manuscript: [5], [7], [9], [10], [11].
- 0 references could not be found (nothing marked UNVERIFIED for lack of a locatable source).
- No in-text author names required correction — every in-text mention of an author name (e.g. "Kujala and colleagues [5]", "Duffus, zu Ermgassen, Grenyer and Lewis [6]", "Miles, Duffus, Bull and zu Ermgassen [7]", "Rampling and colleagues [9]") was checked against the verified author lists and all matched. The errors found were confined to the reference-list entries themselves (wrong/missing venue, wrong/missing authors, wrong volume/pages, or a wrong title), never to how an author was named in running text.

## Confirmed correct, no change

- **[1] Environment Act 2021, c. 30.** Confirmed at legislation.gov.uk: UK Public General Acts, 2021 c. 30, Royal Assent 9 Nov 2021. Citation as given is standard legal-citation style.
- **[3] Statutory Biodiversity Metric v1.0.4 (2024).** The tool and its version-history page are real (GOV.UK / Natural England publications). Version 1.0.4 is a real, documented release (renamed "Unit Shortfall" tab to "Credits", formula corrections, etc.). Joint Defra/Natural England attribution is consistent with how GOV.UK credits the transition from Natural England's voluntary metric to Defra's statutory metric.
- **[4] Jones et al. (2019).** Exact match via Crossref: authors, title, One Earth 1(2), 195-201, DOI 10.1016/j.oneear.2019.09.007.
- **[6] Duffus, zu Ermgassen, Grenyer and Lewis (2025).** Exact match: bioRxiv 2025.06.22.660961, posted 27 June 2025, authors and title as given.
- **[8] zu Ermgassen et al. (2021).** Exact match: Conservation Letters 14(6), e12820, DOI 10.1111/conl.12820.
- **[12] MHCLG (2019), English Indices of Deprivation 2019.** Confirmed real MHCLG publication, September 2019, at LSOA level.

## Flagged but not changed

- **[2] Biodiversity Gain Sites Register.** The dataset, publisher (Natural England), OGL v3.0 licence, and URL (environment.data.gov.uk/biodiversity-net-gain) are all confirmed correct. However, the primary source's own dataset title and the underlying regulations are singular — "Biodiversity Gain **Site** Register" (see environment.data.gov.uk/dataset/6c0d712b-4716-4da9-923c-8d7cb127bff5, and the "Biodiversity Gain Site Register Regulations 2024") — whereas the manuscript uses "Biodiversity Gain **Sites** Register" both in reference [2] and in roughly 15 places in the body text (abstract, intro, §3.1, §3.2). Correcting only the reference-list entry would make it inconsistent with the paper's own running usage; correcting the running usage is a body-text edit outside the scope given (reference list + wrong in-text **author** names only). Left as-is; flagging for a deliberate decision on your side rather than silently editing either the citation or the prose.

## Corrected in the manuscript

- **[5] Kujala, Maron, Kennedy, zu Ermgassen et al. (2022).** The manuscript's 4th named author, "zu Ermgassen, S.O.S.E.", is not an author on this paper. Confirmed independently via Crossref and Semantic Scholar: the real author list is Kujala, H., Maron, M., Kennedy, C.M., **Evans, M.C.**, Bull, J.W., Wintle, B.A., Iftekhar, S.M., Selwood, K.E., Beissner, K., Osborn, D. and Gordon, A. One Earth 5(6), 650-662, DOI 10.1016/j.oneear.2022.05.011. This looks like a copy/paste bleed from the zu-Ermgassen-heavy reference list elsewhere in the paper rather than a real co-authorship. Reference list entry corrected to the full, real author list. (No in-text fix needed: the only in-text mention, "Kujala and colleagues [5]", never names zu Ermgassen.)
- **[7] Miles, Duffus, Bull and zu Ermgassen (2025).** Authors and journal correct. Two errors: the title word "towards" should be "toward" (Crossref record: "...may not direct investment **toward** habitats of national importance"), and volume/issue 7(12) was missing (only "e70199" was given). Both corrected.
- **[9] Rampling, zu Ermgassen, Hawkins and Bull (2023).** Authors correct, but two other things were wrong: (a) the title given, "Achieving biodiversity net gain by addressing governance gaps **in the early-adopter period**," does not match the published title anywhere (Crossref, PubMed, and the Leverhulme Centre for Nature Recovery all agree on "Achieving biodiversity net gain by addressing governance gaps **underpinning ecological compensation policies**") — no preprint or working-paper version with the manuscript's title turned up in any search; (b) the venue given, "Conservation Science and Practice," is wrong — the paper is in **Conservation Biology**, 38(2), e14198 (online 18 Dec 2023, print April 2024), DOI 10.1111/cobi.14198. Both the title and the venue/volume/issue/article-number were corrected.
- **[10] Vaissiere and Levrel (2015).** The manuscript listed no authors at all, just "Ecological Economics (2015), ScienceDirect PII S0921800915000130." Confirmed via Crossref: Vaissiere, A.-C. and Levrel, H., Ecological Economics 110, 81-88, DOI 10.1016/j.ecolecon.2015.01.002. Authors, volume and pages added; DOI is now recoverable from the reference itself rather than only a PII.
- **[11] Kalliolevo, Gordon, Sharma, Bull and Bekessy (2021).** The manuscript listed no authors and no year, just "Conservation Science and Practice, e512." Confirmed via Crossref: Kalliolevo, H., Gordon, A., Sharma, R., Bull, J.W. and Bekessy, S.A. (2021), Conservation Science and Practice 3(10), e512, DOI 10.1111/csp2.512. Authors, year and volume/issue added.

## Method

For each reference: searched for the title/authors, then resolved metadata directly from Crossref
(`api.crossref.org/works/<doi>`) and cross-checked ambiguous author lists against Semantic Scholar's
Graph API. Publisher landing pages (Cell/One Earth, Wiley/Conservation Biology and Conservation
Science and Practice, ScienceDirect, bioRxiv) were attempted directly but mostly returned 403/402 to
the fetch tool; Crossref/Semantic Scholar metadata was used as the authoritative record instead,
since it is sourced from the publishers' own DOI registration data. Government sources ([1], [2],
[3], [12]) were checked directly against legislation.gov.uk and GOV.UK / environment.data.gov.uk.
Nothing was "corrected" to a title, author list, venue, or number that could not be independently
confirmed from one of these primary records; where a discrepancy was noticed but the manuscript's
own usage was judged to be the intentional term of art rather than a citation error (reference [2]),
it was flagged rather than changed.
