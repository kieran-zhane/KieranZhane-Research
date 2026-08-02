# UK-37 reference verification: the current 32-reference measurement list

Rebuilt 2026-08-02 against `manuscript/MANUSCRIPT.md` as it now stands, which
carries 32 references numbered [1] to [32].

This file replaces the pass dated 2026-07-30, which verified a 49-reference list
belonging to the withdrawn four-jurisdiction and within-country framing. That
pass covered a reference list the manuscript no longer has: of its 49 entries the
current manuscript retains none by number and only a subset by content. Its
per-reference record survives in `references/verified.csv`, which is retained as
the record of that pass and is NOT a record of the current list. Nothing in this
file is carried over from it.

## What this pass is, and what it is not

This is a DOCUMENTARY cross-check. Each of the 32 current references is matched
against the verification record in `references/MEASUREMENT-LIT.md`, section
"TASK THREE. References", which was compiled on 2026-08-01 with live source
checks and which records a verification tag against every entry it holds.

No network retrieval was performed in this pass. Nothing was fetched, resolved
or re-confirmed against a publisher, an index or Crossref on 2026-08-02. Where
`MEASUREMENT-LIT.md` records that a detail was not observed, that is what is
recorded here. No DOI has been supplied, derived, guessed or completed, and no
entry has been promoted to verified on the strength of its plausibility.

## Method

1. The 32 reference entries were extracted mechanically from the manuscript's
   reference list, and every in-text marker of the form `^[n]^` was extracted
   from the body and cross-checked against them.
2. Each entry was matched to its entry in `MEASUREMENT-LIT.md` TASK THREE by
   author surnames, year and title.
3. For every matched pair, the volume, issue and page range printed in the
   manuscript were compared mechanically against the volume, issue and page
   range recorded in `MEASUREMENT-LIT.md`.
4. Each entry was checked mechanically for the presence of a DOI.
5. The verification tag recorded in `MEASUREMENT-LIT.md` was carried across
   unchanged. The tags mean what that file's own legend says they mean:
   `[V]` full bibliographic detail confirmed against at least one authoritative
   record; `[V-doc]` official document verified by direct retrieval of the file,
   including quoted content; `[V-partial]` existence and core detail confirmed
   but the DOI not directly observed; `[V-listing]` existence confirmed from a
   publisher or index listing only.

## Summary

- 32 references, all cited in the body, none orphaned, no in-text marker
  pointing outside the list. 41 marker groups carrying 50 individual citations
  across 32 distinct references, counted on the assembled manuscript of
  2026-08-02.
- All 32 matched to an entry in `MEASUREMENT-LIT.md`. No current reference is
  absent from that record.
- Volume, issue and page ranges agree between the manuscript and the record for
  every entry that carries them. Zero mismatches.
- VERIFIED, 17: entries whose bibliographic detail was confirmed against an
  authoritative record, or whose document was retrieved directly. These are
  [1], [2], [5], [7], [9], [11], [12], [13], [14], [16], [19], [21], [24], [25],
  [26], [29], [32].
- VERIFIED EXCEPT FOR THE DOI, 9: core detail confirmed, DOI not observed. These
  are [3], [4], [6], [8], [10], [15], [22], [27], [28].
- UNVERIFIED, 6: existence recorded from a listing only, document not retrieved.
  These are [17], [18], [20], [23], [30], [31].
- NO DOI PRINTED, 18 of 32: [1], [3], [4], [6], [8], [10], [15], [17], [18],
  [19], [20], [22], [23], [25], [27], [28], [30], [31].

## Per-reference record

`LIT` is the entry number in `references/MEASUREMENT-LIT.md` TASK THREE.
`DOI` is whether the manuscript's own entry prints one.

| ref | short cite | LIT | tag | verdict | DOI |
|---|---|---|---|---|---|
| [1] | FCA and Bank of England (2021) MLAR Technical Notes | 28 | [V-doc] | VERIFIED | none, and none expected |
| [2] | Buchak, Matvos, Piskorski and Seru (2018) | 23 | [V] | VERIFIED | yes |
| [3] | Aron and Muellbauer (2016) | 22 | [V-partial] | VERIFIED except for the DOI | no |
| [4] | Altman and Bland (1995) | 17 | [V-partial] | VERIFIED except for the DOI | no |
| [5] | Hoenig and Heisey (2001) | 16 | [V] | VERIFIED | yes |
| [6] | Signorini (1991) | 14 | [V-partial] | VERIFIED except for the DOI | no |
| [7] | Wedderburn (1974) | 10 | [V] | VERIFIED | yes |
| [8] | Anderson, Minino, Hoyert and Rosenberg (2001) | 32 | [V-partial] | VERIFIED except for the DOI, and the page range was not observed | no |
| [9] | Chen, Zeichner, Anderson, Espey, Kim and Feuer (2020) | 1 | [V] | VERIFIED | yes |
| [10] | van den Brakel, Smith and Compton (2008) | 4 | [V-partial] | VERIFIED except for the DOI | no |
| [11] | van den Brakel and Roels (2010) | 3 | [V] | VERIFIED | yes |
| [12] | Smith, van den Brakel and Horsfield (2024) | 2 | [V] | VERIFIED | yes |
| [13] | von Bromssen, Folster, Futter and McEwan (2018) | 9 | [V] | VERIFIED, with a caveat on the article number | yes |
| [14] | Zhang (2012) | 5 | [V] | VERIFIED | yes |
| [15] | Reid, Zabala and Holmberg (2017) | 6 | [V-partial] | VERIFIED except for the DOI | no |
| [16] | McCrary (2008) | 21 | [V] | VERIFIED | yes |
| [17] | Office for Statistics Regulation (n.d.) | 39 | [V-listing] | UNVERIFIED | no |
| [18] | Ministry of Housing, Communities and Local Government (2018) | 40 | [V-listing] | UNVERIFIED | no |
| [19] | UK Statistics Authority (2018) Code of Practice, edition 2.0 | 31 | [V-doc] | VERIFIED, with a caveat on the edition in force | none, and none expected |
| [20] | European Central Bank (2024) MFI balance sheet manual | 36 | [V-listing] | UNVERIFIED | no |
| [21] | Ver Hoef and Boveng (2007) | 13 | [V] | VERIFIED | yes |
| [22] | Shieh (2001) | 15 | [V-partial] | VERIFIED except for the DOI | no |
| [23] | McCullagh and Nelder (1989) | 44 | [V-listing] | UNVERIFIED | none, and none expected |
| [24] | Breslow (1984) | 11 | [V] | VERIFIED | yes |
| [25] | Cameron and Trivedi (1990) | 12 | [V] | VERIFIED; see the DOI note below | no |
| [26] | Findley, Monsell, Bell, Otto and Chen (1998) | 20 | [V] | VERIFIED, with a caveat on the page range | yes |
| [27] | Bai and Perron (1998) | 19 | [V-partial] | VERIFIED except for the DOI | no |
| [28] | Groen (2012) | 7 | [V-partial] | VERIFIED except for the DOI | no |
| [29] | Berzofsky, Liao, Barnett-Ryan and Smith (2025) | 8 | [V] | VERIFIED | yes |
| [30] | Government Analysis Function (2018) | 38 | [V-listing] | UNVERIFIED | no |
| [31] | Eurostat (2020) ESS quality handbook | 37 | [V-listing] | UNVERIFIED | no |
| [32] | Lakens (2017) | 18 | [V] | VERIFIED | yes |

## The six unverified references, and what is missing from each

None was altered, and none was removed. Each is cited in the body, so each is a
live exposure until it is retrieved.

- [17] Office for Statistics Regulation, the quality of police recorded crime
  statistics for England and Wales. `MEASUREMENT-LIT.md` records a URL observed
  at `osr.statisticsauthority.gov.uk` and no retrieval. The manuscript entry
  carries no date, no URL and no access date, and prints "(n.d.)". All three
  referees raised this entry. Retrieve, date and locate it, or drop it.
- [18] Ministry of Housing, Communities and Local Government, changes to
  statutory homelessness statistics. URL observed at
  `assets.publishing.service.gov.uk`, not retrieved. No locator in the
  manuscript.
- [20] European Central Bank, manual on MFI balance sheet statistics. Two
  editions were observed in listings, January 2019 and February 2024; neither
  was retrieved. The manuscript cites the 2024 edition and carries no chapter
  locator, although this reference is the paper's one concrete precedent for the
  fix it recommends. Retrieve the current edition and cite the
  reclassification-adjustment section by chapter.
- [23] McCullagh and Nelder, Generalized Linear Models, second edition. Recorded
  as standard and certain but not re-verified; the series number and ISBN were
  not observed. The manuscript cites author, year, title, edition and publisher
  only, all of which are within what the listing supports.
- [30] Government Analysis Function, communicating quality, uncertainty and
  change. Recorded as latest version published late 2018, updating 2014
  guidance. Not retrieved. No locator in the manuscript.
- [31] Eurostat, European Statistical System handbook for quality and metadata
  reports, 2020 edition. Publication code KS-GQ-19-006 recorded from a listing.
  Not retrieved.

## References carrying no DOI

Eighteen of the 32 entries print no DOI. They fall into two groups and the
distinction matters, because only one of the groups is a defect.

NO DOI EXPECTED, 8. Official documents, standards, guidance and a monograph, for
which the venue does not assign DOIs: [1], [17], [18], [19], [20], [23], [30],
[31]. What these need is a locator, not a DOI: a paragraph number for [1], a
practice number for [19], a chapter for [20], and a date and URL for [17].

DOI NOT OBSERVED, 10 article-type entries: [3], [4], [6], [8], [10], [15], [22],
[25], [27], [28]. For each of these `MEASUREMENT-LIT.md` records that the DOI
was not directly observed, and in several cases records the form it is expected
to take. Those expected forms are NOT reproduced here and have NOT been added to
the manuscript, because an expected form is a guess and this file does not carry
guesses. Entry [8] is a numbered report in a report series rather than a journal
article, so a DOI may not exist for it at all; its page range was also not
observed.

Two of these ten need naming explicitly.

- [25] Cameron and Trivedi (1990). `MEASUREMENT-LIT.md` tags this entry `[V]`
  and its bibliographic detail is confirmed, but the DOI it records is annotated
  as derived from a ScienceDirect PII and flagged for confirmation. A derived
  DOI is not an observed DOI. It has not been added to the manuscript and it is
  not repeated here.
- [28] Groen (2012). Verified except for the DOI, and the only one of the ten
  the red-team certification's own count of nine DOI-less journal articles
  omitted. Recorded here so that the count is right.

## Caveats recorded against otherwise verified entries

- [13] von Bromssen and others (2018). Verified, with the record noting that the
  article number should be checked against the publisher record for formatting.
  The DOI is observed and the manuscript prints it.
- [19] UK Statistics Authority (2018). The document was retrieved and its
  practice numbering verified by direct extraction. The record notes that a
  later edition may now be in force and that the practice numbering must be
  re-checked at submission if it has moved.
- [26] Findley and others (1998). Verified, with the record noting that some
  indexes give the page range as 127-177, which includes the published
  discussion. The manuscript prints 127-152, the article itself, which is the
  form the record recommends.

## Coverage gap: sources used but absent from the reference list

Recorded, not repaired, and not a verification failure of any entry above.

Section 2.8 of the manuscript names four publishers besides the FCA and Bank of
England whose published series make up the screening panel: the Ministry of
Justice, the Consejo General del Poder Judicial, the Instituto Nacional de
Estadistica and the Central Bank of Ireland. None of the four appears anywhere
in `references/MEASUREMENT-LIT.md`, none appears in the manuscript's reference
list, and section 2.8 carries no citation marker against any of them. Verified
mechanically: zero occurrences of each name in both files.

The screening panel is the paper's transportable deliverable, so four uncited
data sources behind it is a live submission exposure rather than a tidiness
point. Nothing has been invented to close it: no entry has been drafted for any
of the four, because none has been retrieved and verified.

## What this pass did not do

- It did not fetch, resolve or re-confirm anything over the network.
- It did not add, complete, derive or correct a single DOI.
- It did not promote any entry from unverified to verified.
- It did not edit `manuscript/MANUSCRIPT.md`. No correction was applied to the
  reference list in this pass, because no correction could be established
  without retrieval.
- It did not delete `references/verified.csv`, which documents the withdrawn
  49-reference list and is retained as the record of that pass.
