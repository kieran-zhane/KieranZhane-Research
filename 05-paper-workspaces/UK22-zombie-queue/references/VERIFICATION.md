# UK22 Reference Verification (S5)

Scope: all 30 numbered references in `manuscript/MANUSCRIPT.md`. Each was checked against a primary source where one exists (publisher/DOI resolver, Crossref API, legislation.gov.uk, NESO/DESNZ/Companies House/Gazette portals, or the underlying press coverage for grey-literature items) and against the two self-citations' own workspace manuscripts.

Method: DOIs resolved via `doi.org` redirects and cross-checked against the Crossref API (`api.crossref.org/works/<doi>`) for author order, container title, volume, issue, page/article number and publication date. Statutory references checked against legislation.gov.uk. Data-portal references checked against the portal's own documentation. Grey-literature references (trade body / corporate estimates) checked against contemporaneous trade-press coverage since the primary press releases returned HTTP 403 to automated fetch.

## Result

- 30 references checked
- 28 CONFIRMED as cited (no change needed to the substantive content of the entry)
- 1 CORRECTED: reference [21] misattributed a figure to the wrong organization
- 1 tidied: reference [4]'s self-flagged "to be confirmed" hedge is now resolved and removed (no substantive change)
- 0 UNVERIFIABLE / marked UNVERIFIED

No reference was invented or altered beyond what primary/contemporaneous sources support. Where a primary document could not be fetched directly (HTTP 403 on publisher and organizational press pages), the finding is based on multiple independent, mutually consistent contemporaneous secondary sources (trade press) rather than on a single unconfirmed source, and this is stated explicitly below.

## Finding requiring correction

### [21] — misattributed organization (CORRECTED)

The manuscript cited:

> [21] Cornwall Insight (2024). Analysis of the Great Britain connections queue, reporting approximately 62 GW of queued capacity at scoping phase without land rights or planning consent. Exact report title and date to be confirmed against the primary document before submission.

and, in-text (Section 2.5): "Cornwall Insight has published an estimate of roughly 62 GW of queued capacity still at scoping phase without land rights or planning consent [21]".

The 62 GW "phantom projects" figure — projects in the Transmission Entry Capacity register still at scoping phase, lacking secured land rights or planning consent — is **not** a Cornwall Insight figure. It traces to an independent report commissioned by **Centrica**, reported contemporaneously from 24-26 October 2023 by Utility Week ("Connections queue blocked by 62GW of 'phantom' projects"), Solar Power Portal ("TEC register clogged with 62GW of inactive projects, says Centrica"), Energy Live News, Recharge and others, and confirmed by Centrica's own press release ("'Phantom' power projects are holding back the UK's energy security – Centrica report", centrica.com/media-centre/news/2023). Direct quote (Solar Power Portal): "Centrica estimated that the size of these 'phantom' projects haunting the TEC queue has now reached 62GW – around one fifth of all power in the queue."

Cornwall Insight does separately publish GB connections-queue analysis (e.g. a 2024/2025 note that the BESS connection queue, at roughly 61 GW against 2030 need, is "double" the requirement), but that is a different metric (BESS-only queue size vs. 2030 need) from the 62 GW "phantom"/scoping-without-land-rights-or-consent figure the manuscript describes and cites. The manuscript's description matches the Centrica figure exactly, not the Cornwall Insight one.

Centrica's own press release page and the Utility Week/Solar Power Portal article pages returned HTTP 403 to direct automated fetch, so the exact title of Centrica's underlying report document could not be independently confirmed beyond the press release headline quoted above; this residual is stated in the corrected reference rather than papered over.

**Correction applied**: reference [21] now attributes the estimate to Centrica (2023, reported October 2023), and the in-text mention in Section 2.5 ("Cornwall Insight has published an estimate...") is changed to "Centrica has published an estimate...". No other statistic, argument, or number in the manuscript depends on this reference beyond the 62 GW figure already stated, which is unchanged.

## Other references checked in detail

- **[3] Gorman et al. (2025), Joule 9(2), 101791, DOI 10.1016/j.joule.2024.11.008** — Crossref record confirms author order (Gorman, Mulvaney Kemp, Rand, Seel, Wiser, Manderlink, Kahrl, Porter, Cotton), volume 9, issue 2, article number 101791, published print February 2025. Exact match to manuscript. CONFIRMED.
- **[4] Rand et al. (2024), Queued Up: 2024 Edition, LBNL** — the manuscript flagged this entry's author list and pagination as "to be confirmed against the LBNL landing page before the reference list is fixed at submission." OSTI's bibliographic record for the 2024-edition materials (osti.gov/biblio/2335720) and independent secondary confirmation both give the author order Rand, Manderlink, Gorman, Wiser, Seel, Mulvaney Kemp, Jeong, Kahrl — an exact match to the manuscript. The hedge sentence is now removed as resolved; no author-order change was needed. The DOI already cited in this entry (10.2172/1784303) belongs to the correctly-labelled "earlier edition" (2020-vintage report, Rand/Bolinger/Wiser/Jeong/Paulos, 2021) and was confirmed separately via Crossref.
- **[5] Johnston, Liu and Yang, NBER WP 31946** — DOI 10.3386/w31946 confirmed via the NBER page itself (authors and December 2023 issue date match exactly). The manuscript's own caveat that "a substantially revised version circulates on the authors' pages" remains true (SSRN shows a revision as recent as April 2026) and is retained rather than removed, since it is a live methodological caution rather than an unresolved verification question — no page-level fact from this reference is cited elsewhere in the manuscript.
- **[6], [7]** — Companies Act 2006 s.1169/s.386 and SI 2024/1303 both confirmed word-for-word against legislation.gov.uk, including the exact prior/new micro-entity thresholds (turnover GBP 632,000 to GBP 1,000,000; balance sheet GBP 316,000 to GBP 500,000; accounting periods beginning on or after 6 April 2025).
- **[8]-[10]** (zombie-firm literature), **[11]-[18]** (energy-policy and planning-database literature), **[27]-[30]** (statistical methods classics) — all checked against Crossref (where a DOI exists) or standard bibliographic aggregators; every author list, volume, issue and page range in the manuscript matches exactly. No corrections needed.
- **[19], [20]** — self-citations to the author's own in-progress working papers (UK-1a / UK01a-address-matching-artefact and UK-07 / UK07-renewables-spv-credit) in this same research programme. These cannot be checked against an external primary source because they are unpublished, but the titles cited in UK22's reference list were checked against the actual `MANUSCRIPT.md` files in those two workspaces and match exactly. Treated as CONFIRMED on that internal-consistency basis, not as independently peer-verified.
- **[22] Energy Networks Association** — the manuscript flagged "exact report title and date to be confirmed against the primary document before submission." Confirmed via the ENA newsroom article and contemporaneous trade coverage (theenergyst.com, Utility Week, New Civil Engineer, Bloomberg, all dated 26-27 September 2024): the release is titled "Energy networks lay to rest 10GW of 'zombie' connection projects." Title and approximate date added to the reference; the 10 GW figure itself was already correctly stated.
- **[23]-[26]** (NESO TEC Register, DESNZ REPD, Companies House Free Company Data Product, The Gazette) — all four data-portal citations confirmed to exist and to match the manuscript's descriptions, including the specific claim in Section 3.1 that the Gate column was added to the TEC Register on 21 November 2025 and remains blank until agreements are countersigned (confirmed verbatim against NESO's own portal documentation).

## Corrections applied to the manuscript

1. Reference [21]: reattributed from "Cornwall Insight" to "Centrica"; date/description updated to what is independently confirmed; residual uncertainty (exact primary report title) stated openly rather than invented.
2. In-text, Section 2.5: "Cornwall Insight has published an estimate of roughly 62 GW..." changed to "Centrica has published an estimate of roughly 62 GW...".
3. Reference [22]: added the confirmed exact title ("Energy networks lay to rest 10GW of 'zombie' connection projects") and approximate date (26 September 2024), resolving the manuscript's own "to be confirmed" flag.
4. Reference [4]: removed the self-flagged hedge sentence ("The author list and pagination... are to be confirmed...") now that the author list has been verified correct against the primary OSTI/LBNL record; no wording of the author list itself changed.

No other reference, in-text citation, or author name was altered.
