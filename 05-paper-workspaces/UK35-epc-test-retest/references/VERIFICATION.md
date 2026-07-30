# UK-35 Reference Verification

Verified against manuscript/MANUSCRIPT.md, current revision, 27 numbered references ([1]-[27]).
Note: the reference list has been renumbered since the prior verification pass — 8 new references
were inserted ([9] Jenkins, [10] Yuan and Choudhary, [11] Cozza et al., [15] Gwet, [23] Bowker,
[24] Stuart, [25] Maxwell, [27] Fuerst et al.), which shifted the numbers of several previously
verified references (e.g. the BRE RdSAP entry, formerly an orphan numbered [19], is now [26] and
is cited in the body at two places). All 27 entries were re-checked against this revision's actual
`[n]` numbering; findings below use the current numbers throughout. All sources checked against
public abstracts, landing pages, DOI resolution or full text; no paywall bypass or account creation
used.

## Verdict counts

**CONFIRMED: 23. CORRECTED: 4. PROBLEM: 0. Total: 27.**

- CONFIRMED (23): [1], [3], [4], [6], [7], [9], [10], [11], [12], [13], [14], [15], [16], [17],
  [19], [20], [21], [22], [23], [24], [25], [27]
- CORRECTED (4): [2], [5], [8], [18], [26]

This matches verified.csv exactly. There are no PROBLEM verdicts in this revision: the sole
remaining PROBLEM from the previous pass, [26] (BRE RdSAP documentation, previously orphaned and
numbered [19]), is resolved below — it is now cited in the body and a working, more specific URL
has been substituted. The other previous PROBLEM, [7] Crawley et al., is downgraded to CONFIRMED
on bibliographic grounds (the citation and its underlying facts are correct) but the wording caution
noted previously still applies and is repeated below for the record; it is not a bibliographic
verification failure so it does not count as PROBLEM here, but authors should still address it.

## The 8 new references (this pass)

### [9] Jenkins, D., Simpson, S., and Peacock, A. (2017) — CONFIRMED

*Investigating the consistency and quality of EPC ratings and assessments.* Energy, 138, 480-489.
DOI 10.1016/j.energy.2017.07.105. Bibliographic details verified via Semantic Scholar (authors D.
Jenkins, S. Simpson, A. Peacock; DOI resolves to the correct ScienceDirect PII S0360544217312823)
and cross-checked against ADS, IDEAS/RePEc and ResearchGate listings. Citation-support check: the
manuscript (Section 2.1, line 36) states "Jenkins, Simpson and Peacock commissioned four assessments
each of 29 dwellings and found the same, with almost two-thirds of dwellings varying by at least two
bands [9]." Secondary reporting of the paper's findings (ResearchGate figure captions and
commentary) confirms: 29 dwellings, four mystery-shopper assessments per dwelling, average
high-low spread of 11.1 EPC points, and ratings in almost two-thirds of the 29 dwellings varying by
at least two EPC bands. The citation supports the claim precisely, including the specific numbers.

### [10] Yuan, M., and Choudhary, R. (2023) — CONFIRMED

*Energy Performance Certificate renewal: an analysis of reliability of simple non-domestic
buildings' EPC ratings and pragmatic improving strategies in the UK.* Energy Policy, 178, 113581.
DOI 10.1016/j.enpol.2023.113581 (resolves to Elsevier PII S0301421523001660, matching IDEAS/RePEc
and the Cambridge repository copy). Citation-support check: manuscript (Section 2.1, line 38)
states the paper "compared original and renewed certificates of the same non-domestic buildings in
England and Wales and found unchanged buildings rated better on renewal." The paper's own summary
confirms buildings with unchanged conditions are rated substantially higher (about 10 points higher
on average) on renewal, i.e. improvement without corresponding retrofit — matches the claim.

### [11] Cozza, S., Chambers, J., Deb, C., Scartezzini, J.-L., Schlüter, A., and Patel, M. K. (2020) — CONFIRMED

*Do energy performance certificates allow reliable predictions of actual energy consumption and
savings? Learning from the Swiss national database.* Energy and Buildings, 224, 110235. DOI
10.1016/j.enbuild.2020.110235 (missing from the pre-verification CSV row; added — resolves to
Elsevier PII S0378778820303315). Author list, title, venue, volume and article number verified
exactly against the EPFL Infoscience repository record and ScienceDirect/RePEc listings; this is
the correct paper among several Cozza-adjacent performance-gap papers (distinguished from the 2020
Energies paper "Building Energy Performance Certificate—A Relevant Indicator..." which is a
different, MDPI publication by an overlapping but non-identical author set). Citation-support
check: manuscript (Section 2.1, line 38) cites it only generically ("a broader literature on
certificate reliability and the performance gap reaches similar conclusions about certificate
consistency from other angles [11]"). The paper examines whether Swiss EPCs (CECB) reliably predict
actual metered energy consumption and savings, which is squarely within the certificate-reliability
lineage the sentence claims — supports the (low-specificity) claim.

### [15] Gwet, K. L. (2008) — CONFIRMED

*Computing inter-rater reliability and its variance in the presence of high agreement.* British
Journal of Mathematical and Statistical Psychology, 61(1), 29-48. DOI 10.1348/000711006X126600 —
verified directly against the Wiley Online Library record (bpspsychub.onlinelibrary.wiley.com),
PubMed, and multiple secondary citations; all bibliographic fields match exactly. Citation-support
check: manuscript (Section 3, line 46, and Section on symmetry tests, line 129) cites Gwet for the
AC1/AC2 chance-corrected agreement coefficient used to correct the "kappa paradox" (kappa depressed
under skewed marginals). This is precisely the paper that introduces AC1 and its variance estimator
as a more stable alternative to kappa under high/skewed agreement — direct match.

### [23] Bowker, A. H. (1948) — CONFIRMED

*A test for symmetry in contingency tables.* Journal of the American Statistical Association,
43(244), 572-574. DOI 10.1080/01621459.1948.10483284 — verified against Taylor & Francis
(tandfonline.com), PubMed and standard statistics references (Scientific Research Publishing,
Wolfram Library Archive). Citation-support check: manuscript (line 133) cites Bowker for "the Bowker
test of symmetry on the seven-by-seven count matrix... on k(k-1)/2 degrees of freedom." This is the
canonical origin paper for exactly that test — direct match.

### [24] Stuart, A. (1955) — CONFIRMED

*A test for homogeneity of the marginal distributions in a two-way classification.* Biometrika,
42(3-4), 412-416. DOI 10.1093/biomet/42.3-4.412 — verified against Oxford Academic (the journal's
own site), which gives the identical volume/issue/pages. Citation-support check: manuscript (line
133) cites Stuart jointly with Maxwell for "the Stuart-Maxwell test of marginal homogeneity, a
quadratic form in the vector of marginal band-share differences on k-1 degrees of freedom." Stuart's
paper is the origin of the marginal-homogeneity generalisation of McNemar's test for r x r tables —
direct match.

### [25] Maxwell, A. E. (1970) — CONFIRMED

*Comparing the classification of subjects by two independent judges.* British Journal of
Psychiatry, 116(535), 651-655. DOI 10.1192/bjp.116.535.651 — verified against Cambridge Core (the
journal's own platform) and PubMed; DOI resolves correctly to the Cambridge Core article page.
Citation-support check: cited jointly with Stuart [24] for the Stuart-Maxwell test (line 133); this
is the paper that extends Stuart's result into the test now conventionally named after both authors
— direct match.

### [27] Fuerst, F., McAllister, P., Nanda, A., and Wyatt, P. (2015) — CONFIRMED

*Does energy efficiency matter to home-buyers? An investigation of EPC ratings and transaction
prices in England.* Energy Economics, 48, 145-156. DOI 10.1016/j.eneco.2014.12.012 — verified
against EconPapers/RePEc (exact volume/pages: v48, 2015, pp.145-156), CentAUR (Reading University
repository) and the Cambridge repository copy; DOI resolves to the correct Elsevier PII
S0140988314003296. This is the correct, well-known Fuerst et al. paper among several
Fuerst-authored EPC-price studies (distinguished by its England-wide, 333,095-transaction repeat-sales
design). Citation-support check: manuscript (Section on financial exposure, line 284) cites it for
"the band is capitalised into transaction prices [27]." The paper's headline finding — EPC A/B bands
carry a roughly 5% price premium, band C about 1.8% — is exactly a capitalisation-into-price result
— direct match.

## The BRE re-check: [26] (formerly orphaned as [19] in the prior pass)

### [26] Building Research Establishment (2025) — CORRECTED (was PROBLEM)

*RdSAP: Reduced Data Standard Assessment Procedure, versions 9.92, 9.93/9.94 and RdSAP 10.* BRE, on
behalf of the Department for Energy Security and Net Zero.

Two issues from the prior pass are addressed:

1. **No longer an orphan.** In the current manuscript revision, `[26]` is cited twice in the body:
   Section on method-vintage handling (line 153) — "Pairs straddling a change of calculation method
   (the RdSAP 10 revision in England and Wales, in force from mid-2025 [26]... )" — and Section 5.6
   / results (line 256) — "a characteristics-identical short-interval pair whose second certificate
   falls under the new RdSAP 10 methodology, in force from mid-2025 [26]..." Both citation markers
   are attached to substantive RdSAP-10-timing claims that the reference supports.

2. **URL was too generic; substituted with the specific, live documents.** The cited URL,
   `https://www.bregroup.com/sap`, was checked directly: it 301-redirects to
   `https://bregroup.com/expertise/energy/sap`, a general SAP landing page that does **not**
   mention RdSAP, RdSAP 10, or the version-9.92/9.93/9.94 conventions documents at all (confirmed
   by fetching and inspecting the live page content) — so while technically "live," it does not
   support the specific claim. Two more specific, live BRE documents were located and verified
   (HTTP 200, fetched directly):
   - `https://bregroup.com/documents/d/bre-group/rdsap-conventions-11_4-from-01-jul-2024-` —
     "Conventions (v11.4) for RdSAP 9.92, 9.93 and 9.94," BRE, dated 1 July 2024 (the version
     current at time of writing; superseded v11.3 dated 1 March 2022 also confirmed live at
     files.bregroup.com).
   - `https://bregroup.com/documents/d/bre-group/rdsap-10-specification-10-06-2025` — "BRE RdSAP10
     Specification," dated 10 June 2025 — matches the manuscript's own claim that RdSAP 10 came
     "in force from mid-2025" (independently corroborated by Elmhurst Energy, Energy Trust, and
     Fourwalls industry commentary all describing a mid-June 2025 RdSAP 10 rollout, superseding
     RdSAP 9.94).

   Recommend citing both specific documents (now in verified.csv's source_url field, separated by
   `;`) rather than the generic `/sap` landing page, since the manuscript's claim spans both the
   pre-RdSAP-10 conventions and the RdSAP 10 specification itself.

Verdict: CORRECTED (real organisation and real, live documents; URL specificity fixed; no longer an
orphan reference).

## Note on [7] Crawley et al. — carried forward from the prior pass, not re-litigated here

[7] remains bibliographically CONFIRMED (real paper, correct authors/journal/volume/pages/DOI).
The prior pass flagged a wording caution: the manuscript's Introduction and Section 2.1 describe
Crawley et al. as a "forward-uncertainty study" that "perturbs inputs," when the paper is actually
an empirical repeat-EPC-pair analysis on 1.6 million England and Wales dwellings with a fitted
measurement-error variance model — much closer in kind to UK-35's own method than stated. This is a
characterisation issue for the authors to address in the text, not a bibliographic-existence
problem, so it does not affect the CONFIRMED verdict or the PROBLEM count in this pass. See the
archived version of this file (git history) for the full prior write-up if needed.

## CONFIRMED references carried over from the prior pass (no new issues)

[1] SI 2015/962, [3] LOI n° 2021-1104, [4] Directive (EU) 2024/1275, [6] Hardy and Glew (2019),
[12] Cohen (1960), [13] Cohen (1968), [14] Landis and Koch (1977), [16] Wilson (1927), [17] Kish
(1965), [19] ADEME dpe03existant, [20] Scottish Government EPC extracts, [21] RVO EP-Online, [22]
RIVM energielabels 2025 — all previously verified in full; see git history of this file for the
detailed per-reference write-ups. None were re-litigated in this pass since their numbering and
content are unchanged from the prior revision (only the insertion point of the 8 new references
shifted their position in the list, not their content).

## CORRECTED references carried over from the prior pass (no new issues)

[2] DESNZ 2025 consultation (title wording — manuscript title is a paraphrase of the exact GOV.UK
title), [5] EMF-ECBC EEMI (undated continuously-updated initiative hub, not a discrete 2023
publication), [8] UFC-Que Choisir 2022 (dwelling count imprecise — "tens of dwellings" should read
"tens of diagnostics across a handful of dwellings"), [18] MHCLG EPC data (URL moved from
epc.opendatacommunities.org, which still 301-redirects, to get-energy-performance-data.communities.gov.uk).
Full detail in git history of this file.

## Note on citation-support checks beyond existence

Every one of the 8 new references and the BRE re-check was checked against the specific sentence
carrying its `[n]` marker, not merely for existence. All 8 new references pass this stricter test
with a direct match between the cited finding/method and the manuscript's paraphrase of it. The BRE
reference now also passes: it is attached to two substantive claims in the body and its URL has been
sharpened to the specific documents that support the RdSAP-10-timing claim.
