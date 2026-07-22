# UK-19 Reference Verification (S5)

All 28 references in MANUSCRIPT.md were checked against primary sources: publisher pages, DOI
resolvers (via CrossRef metadata and doi.org redirects), the IFRS Foundation's own agenda-paper
PDF, the ECB/EBA/ESRB/BIS/IMF sites for institutional reports, and, for two working papers where
no stable public landing page carries the current title, the corresponding author's own
March-2026 curriculum vitae (Zoltán Novotny-Farkas, WU Vienna), which lists the working papers by
their current title and "under review" status. Full metadata and source URLs are in
`verified.csv`. Verdict: **28 of 28 CONFIRMED**, 4 corrections applied to MANUSCRIPT.md, 0 left
unresolved.

## Corrections applied to MANUSCRIPT.md

### 1. Reference [1] — author misattributed to the institution rather than the named authors

- **Before:** "International Monetary Fund (2026). IFRS 9 Implementation from the Perspective of
  Banking Supervisors. IMF Technical Notes and Manuals 2026/004."
- **After:** "Awad, R., and Riedweg, L. (2026). IFRS 9 Implementation from the Perspective of
  Banking Supervisors. IMF Technical Notes and Manuals 2026/004."
- **Basis:** The IMF's own publication page and the IDEAS/RePEc catalogue entry for IMF Technical
  Notes and Manuals both list this Technical Note under named authors Rachid Awad and Luc
  Riedweg, not under an institutional byline. Every other IMF working paper in this reference
  list ([8], [17]) is already cited by named author, so citing [1] to the institution was an
  inconsistency as well as an inaccuracy.
- Only the reference-list entry needed changing; no in-text citation names the author of [1], so
  no in-text edit was required.

### 2. Reference [7] — author surname misspelled throughout (6 occurrences)

- **Before:** "Doeme, S." (and "Doeme and Kerbl" in five running-text citations).
- **After:** "Döme, S." (and "Döme and Kerbl").
- **Basis:** The Oesterreichische Nationalbank's own Financial Stability Report 34 (December
  2017), the OeNB author-profile page, and independent secondary sources (SUERF, CEPR VoxEU,
  LinkedIn republication) all spell the author's surname "Döme," not "Doeme." "Doeme" is not a
  standard German ö→oe transliteration failure worth preserving here because the manuscript
  otherwise keeps diacritics on other authors' names (e.g., in-text references) and the surname is
  used repeatedly as running prose ("Döme and Kerbl show...") rather than only as an initialised
  citation, so the misspelling was corrected at all six locations: the Introduction (twice),
  Section 2.2, Section 2.5, Section 5.5, and the reference-list entry itself.

### 3. Reference [17] — author surname missing its accent (2 occurrences)

- **Before:** "Le Lesle, V." (in-text and reference-list entry).
- **After:** "Le Leslé, V."
- **Basis:** The IMF working paper's own cover page and byline give the author's name as Vanessa
  Le Leslé. Corrected in the one in-text mention (Section 2.2) and the reference-list entry.

### 4. Reference [24] — online-publication date off by four days

- **Before:** "published online 25 September 2025."
- **After:** "published online 29 September 2025."
- **Basis:** CrossRef's DOI metadata for 10.1080/00014788.2025.2533467 (the publisher-of-record
  registration, which is the authoritative source for an online-first article's publication date)
  gives `published-online`, `created`, `deposited`, and `issued` all as 2025-09-29. One
  institutional repository page (Universidade Católica Portuguesa, populated from the author's own
  submission) instead shows 25 September 2025. Because CrossRef is the publisher's own registered
  record rather than an author-maintained secondary listing, it was treated as authoritative and
  the manuscript was corrected to match it. The claim that volume, issue and page numbers are "not
  yet assigned" is independently confirmed by the same CrossRef record (`journal-issue: None`,
  `volume: None`, `issue: None`) and was left unchanged.

## Notes recorded but not acted on (no correction warranted)

- **[10] Berg and Koziol** carries a real DOI (10.1016/j.jbankfin.2017.01.013, confirmed via
  CrossRef) that the manuscript does not print. Several other references in the same list
  likewise omit a DOI where one exists (working papers without DOIs are expected, but this is a
  published journal article). This is an omission, not an error, and is outside the brief of
  correcting wrong citations, so it was left as-is; flagged here for the author's optional
  attention.
- **[3] EBA (2023) monitoring report** — the institution, year, month (November 2023, report
  EBA/Rep/2023/36, published 17 November 2023) and subject matter are all confirmed against the
  EBA's own site and press materials. The exact cover-page title string could not be
  character-for-character confirmed because the source PDF renders as corrupted/garbled text
  under the available extraction tools; every secondary description of the report (EBA press
  release, IAS Plus, national regulator republications) is consistent with the title as printed
  in the manuscript. Verdict recorded as CONFIRMED on the strength of that convergent secondary
  evidence, with this caveat noted rather than silently upgraded to full confirmation.
- **[6] and [14] Novotny-Farkas, Oberson and Renner** — both titles ("IFRS 9 under Stress:
  Provisioning, Prudential Regulation, and Procyclicality" and "IFRS 9 Expected Credit Loss
  Provisioning across the Credit Cycle: Forward-Looking Design versus Backward-Looking
  Implementation") do not currently resolve to a public SSRN or journal landing page under those
  exact titles — the live SSRN entry (4918921) still carries the earlier circulated title "IFRS 9
  under Stress: Loan Loss Provisioning under the Expected Credit Loss Model." This is exactly what
  the manuscript's own reference text says ("Earlier version circulated as..."), and the author's
  own March-2026 CV lists both current titles verbatim under "Working Papers," each marked "Under
  review," with the same co-authors and affiliations the manuscript gives. Treated as CONFIRMED on
  that basis rather than left unverified, since the CV is the researcher's own primary record of
  his current working papers and matches the manuscript exactly, word for word.
- **Diacritics on other names** (e.g., "Casta, J.-F.", "Novotny-Farkas, Z.") were already correct
  in the manuscript as printed (initials only, no diacritic-bearing full first names spelled out),
  so no changes were needed there.

## Verification method by reference

| ref | how confirmed |
|---|---|
| 1 | IMF publication page + IDEAS/RePEc (author byline); DOI 10.5089/9798229036580.005 |
| 2 | ESRB press release + official PDF (esrb.europa.eu) |
| 3 | EBA press release, IAS Plus summary, national-regulator republications; official PDF (garbled on extraction, see note above) |
| 4 | ECB Banking Supervision official PDF and Governing Council decision record |
| 5 | CrossRef DOI metadata (10.1016/j.jacceco.2025.101856); ECB working-paper PDF for WP 2841 |
| 6 | Author's own CV (WU Vienna, March 2026); SSRN 4918921 for the earlier-circulated title |
| 7 | OeNB Financial Stability Report 34 official PDF; OeNB author page |
| 8 | IMF official publication page and PDF (WP/17/137) |
| 9 | CrossRef DOI metadata (10.1007/s11142-025-09905-4) |
| 10 | CrossRef DOI metadata (10.1016/j.jbankfin.2017.01.013) |
| 11 | CrossRef DOI metadata (10.1162/003355303322552775) |
| 12 | CrossRef DOI metadata (10.1016/j.jfs.2016.10.006) |
| 13 | Full text of the IFRS Foundation staff paper read directly (agenda ref. 27C, Feb 2024) |
| 14 | Author's own CV (WU Vienna, March 2026) |
| 15 | CrossRef DOI metadata (10.2139/ssrn.4325220); TRR 266 Accounting for Transparency series page |
| 16 | CrossRef DOI metadata (10.1016/j.econlet.2025.112446) |
| 17 | IMF official publication page and PDF (WP/12/90) |
| 18 | BIS official publication page and PDF (bcbs256) |
| 19 | CrossRef DOI metadata (10.1111/jofi.13124) |
| 20 | CrossRef DOI metadata (10.1093/rfs/hhy028) |
| 21 | CrossRef DOI metadata (10.1093/rfs/hhx036) |
| 22 | CrossRef DOI metadata (10.1007/s10693-015-0224-z) |
| 23 | CrossRef DOI metadata (10.1016/j.jbankfin.2023.106969) |
| 24 | CrossRef DOI metadata (10.1080/00014788.2025.2533467) |
| 25 | SSRN page (abstract_id=3782584) |
| 26 | Author's own CV (WU Vienna, March 2026); SSRN page (abstract_id=3174016) |
| 27 | CrossRef DOI metadata (10.1016/j.jacceco.2014.08.009) |
| 28 | ECB working-paper PDF (WP 2792) and SSRN page (abstract_id=4376699) |

## Summary counts

- References checked: 28
- CONFIRMED: 28
- UNVERIFIED: 0
- Corrections applied to MANUSCRIPT.md: 4 (author byline on [1]; surname spelling on [7], 6
  occurrences; surname spelling on [17], 2 occurrences; publication date on [24])
