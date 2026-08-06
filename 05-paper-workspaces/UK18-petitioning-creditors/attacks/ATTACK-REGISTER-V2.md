# UK-18 attack register, adversarial protocol v2

Written 2026-08-06 by the ADVERSARY. Append-only from this point: later amendments are
appended with reasons and never overwritten.

Role separation. The author of this file has read `SPEC.md`, `STAGE0.md`, `RESULTS.md`,
`manuscript/MANUSCRIPT.md`, `manuscript/response-to-reviewers.md`,
`references/VERIFICATION.md`, `data/raw/DATA-MANIFEST.md` and the parquet schemas and
column value sets of `data/processed/*.parquet`. It has not opened `code/*.py` or
`results/*.json`, with the single disclosed exception recorded in section 5.

Target journal: Journal of Financial Stability. Status under attack: recorded submission
ready, manuscript and journal-formatted .docx complete, round-1 red team run.

---

## 1. Audit of the attacks the paper already ran

Twelve pre-specified attack steps (A1 to A6, B1 to B6) plus thirteen round-1 corrections
(RT1 to RT13). Judged on one question only: could the step, as constructed, have returned
a result contradicting the claim it was said to test?

| step | capable of contradicting | finding |
|---|---|---|
| A1 levels and volume decomposition | partly | The "did the denominator move" question is answerable and the arithmetic is sound. But HMRC counts are the E2 share multiplied by census totals and non-HMRC is the residual, so A1 carries no information independent of the estimate it defends. Its added clause, "calendar 2022 is the least favourable member of its family", is asserted over a two-member hand-written menu (calendar 2022, annualised H2 2022). NOT CAPABLE as written of finding a lower member, and on the paper's own printed numbers a lower member exists (see attack A-2). |
| A2 base year | yes | Genuine. It produced a result adverse to the paper (+31.0 reduced to +22.7) and drove a withdrawal. |
| A3 pre-COVID anchor | yes | Genuine, and it fired: verdict BLOCKED, deleting an "unprecedented" framing the paper wanted. The clustering diagnostic that killed the 2016 anchor is exactly the diagnostic that is missing from the headline estimator (attack A-1). |
| A4 firm mix | yes, main limb | Genuine: it produced +34.8 falling to +26.6 before the dissolved-firm channel was isolated. Two defects. Its resolution rests entirely on an inherited register snapshot (section 4). Its coverage-stable window set is a hand-written list of four year pairs; the derived space is all ordered year pairs plus the quarter and half-year grid the pipeline already uses. |
| A5 jurisdiction | NO | Structurally incapable. Verified on the census: `jurisdiction` is a near-deterministic coarsening of `template` (7 of 9 templates map to a single jurisdiction; the exceptions are 36 BPC, 1 ChD, 1 county court, 25 district registry and 24 "other" rows out of 24,688). The estimator post-stratifies on `template`. Standardising a post-stratified estimate on a coarsening of its own post-stratification variable can only move it by the within-jurisdiction template-mix component, which is bounded to near zero by construction. The reported movement, +30.8 to +31.0, is that bound, not a null result. "Jurisdiction composition explains nothing" is an algebraic property of the estimator, not a finding. |
| A6 joint least-favourable cut | n/a | Withdrawn at round 1. The withdrawal is correct and the reasons given are correct. Its replacement, the four-member base family, is another hand-written candidate list. |
| B1 parser generation | yes | Genuine. Could have returned a trend gap; returned a level gap. |
| B2 unparsed notices | yes, low power | Genuine but with two failures in 24,688 the bound is uninformative rather than reassuring. |
| B3 leave-one-year-out template stability | yes, underpowered ~5x | Genuine construction, but the paper states its own per-year power at roughly 25 percentage points while the quantity that matters, drift in the two mixed strata, would matter at 5 to 10 points. A pass here certifies nothing. Untested, not certified. |
| B4 map outside the window | yes | Genuine, and it fired at -7.2 points. The best attack in the paper. |
| B5 sampling error | yes | Genuine and it fired: it deleted the 2024 dip and the 2025 spike. |
| B6 day clustering of the headline | NO | The paper diagnoses its own incapability in three independent places and then reports the result anyway: the sample was drawn as a random sample of notices rather than of days so population batching cannot enter the design variance; the degenerate strata carrying about 84 per cent of census weight contribute exactly zero variance by construction; and replicates with an empty stratum substitute the point estimate and renormalise, which shrinks the interval. Three mechanisms each of which guarantees the interval cannot widen. This is the "control world that does not embody the truth of the claim" signature. Decisively, B6 was applied to E2, where it is toothless, and never to E1, which is the estimator the abstract's least favourable interval and the 1.36 dominance factor both rest on. |
| RT6 Advocate General routing | NO | The audit finds zero bare Advocate General strings in the 360-notice labelled sample and concludes the risk is "empirically empty". A null on a sample of 360 cannot bound a routing risk at census level; the control world does not contain the object. Recode sensitivity of "exactly +0.00 pp" is what a search over an empty set returns. |
| RT7 bank classifier false-negative sweep | partly | It fired, and finding six misses is real work. But the sweep is a hand inspection of 118 names, the banned candidate-list defect, and its own conclusion (a lower bound twice over) contradicts the abstract's ceiling wording (attack A-5). |
| RT1, RT2, RT3, RT10, RT11, RT13 | n/a | Corrections, not attacks. All appear sound and several are the kind of self-inflicted damage batch A found missing elsewhere. RT3's three-count refutation of A6 is exemplary. |
| RT12 estimand rescope | NO computation | A scope statement. It asserts a direction ("the HMRC share of petitions presented is at most the share advertised") with no computation anywhere, and defers the sizing to a dataset not on disk. An asserted direction is not a tested one (attack A-6). |

**Plain verdict.** Better than batch A, and materially so. Ten of the twelve pre-specified
steps could have contradicted their claim, and five of them actually did: this paper
weakened itself, withdrew its own abstract-carrying rise figure, and recorded a BLOCKED
verdict rather than an answer. Two steps, A5 and B6, are structurally incapable and their
reassurance must be struck. Three claims rest on hand-written candidate lists (A1's least
favourable base, A4's coverage-stable windows, RT7's lender sweep) and are inadmissible as
written under the derived-candidate rule. The round-1 red team, contrary to the batch A
base rate, did detectable work here: it forced a real withdrawal, a real estimand rescope
and a real formula correction. What it did not do is put an interval on the paper's
dominance claim or re-run the clustering diagnostic on the estimator that carries the
abstract.

---

## 2. Manuscript versus results object, checked before any attack

Batch A finding 3. Three discrepancies found by reading the manuscript against `RESULTS.md`.

1. **Ceiling versus floor on the lender share.** The abstract reads "raises that to at most
   6.1 per cent (2.9 to 9.3)". Section 5.4 reads "The figure is therefore a lower bound
   twice over" and Limitation 8 reads "the lender share is a lower bound under both the
   classifier audit and the economic definition". The abstract states as a ceiling what the
   body twice states is a floor. Registered as attack A-5.
2. **The 1.36 factor has no interval anywhere.** It appears in Section 5.1 and in
   `RESULTS.md` Finding 1 as a bare point. Every other headline quantity in the paper
   carries an interval and a least-favourable rule; this one carries neither. Registered as
   attack A-1. Note for the record that 1.36 is not in the abstract; the orchestrating
   brief quoted 1.35, which was the pre-RT13 display value and survives in
   `response-to-reviewers.md` only as the corrected-from figure.
3. **Year intervals identical to the pooled window interval.** Manuscript Table 2 gives the
   2023 Jeffreys interval as 49.6 to 53.4, which is character for character the pooled
   window interval in Table 1; `RESULTS.md` gives the 2023 day-clustered interval as 49.4
   to 52.5, again character for character the pooled window day-clustered interval. Two
   different treatments both reproducing the pooled interval exactly in the same year is
   the literal-duplication signature. The ANALYST must recompute the five year intervals
   under both treatments and print them beside the pooled interval; any exact reproduction
   is to be reported as a defect, not a coincidence.

---

## 3. Registered attacks

Common rules. Shared venv `_shared-credit-data/.venv/bin/python`, SEED=0, Python only, no
network. Every candidate space is enumerated programmatically from the columns and value
sets of `data/processed/census_petitions.parquet` and
`data/processed/labelled_sample.parquet`; no candidate list in this register may be typed
into the implementation by hand. Every attack prints the winning cell beside every reported
number. Every attack carries two positive controls and is inadmissible, with its claim
recorded as untested, if either control fails.

### A-1. The dominance factor and the "least favourable admissible interval"

**Claim attacked.** Section 5.1 and `RESULTS.md` Finding 1: "HMRC is the single largest
petitioning creditor by a factor of 1.36 over the entire residual trade, landlord and
individual category combined." Abstract: "the least favourable admissible estimator, the
year-stratified design at 50.3 per cent with interval 44.6 to 55.9 per cent".

**Confound.** HMRC files in same-day batches. The paper proves this matters: it is the
diagnostic that destroyed the 2016 anchor at a design effect of 23.5. The design variance
of E1, and of every row of the composition table, is inflated by within-year day clustering
that the paper never estimates, because the only clustering treatment it runs (B6) is
applied to E2, where its own Section 4.2 says three separate mechanisms prevent it from
widening anything. The factor 1.36 is a ratio of two correlated multinomial shares reported
with no uncertainty at all.

**Exact computation.** Derive the admissible cell space programmatically as the product of
(a) estimators enumerated from the panel's own weighting dimensions: unweighted in-window
pool, year-stratified on `year` census counts (E1), template-post-stratified on `template`
census counts (E2, HMRC only); (b) uncertainty treatments enumerated from the pipeline's own
grid: normal, Wilson, Jeffreys Monte Carlo (20,000 draws), and a paired day-cluster
bootstrap resampling distinct values of `published_date` with replacement within `year`
(10,000 replicates); (c) rate-homogeneity band off and on, the band taken as the pooled
Wilson box over all nine strata. Exclude only the cells the paper's own Section 4.2 rules
inadmissible (E0 with backfill pooled in; the 2016 anchor). In every cell compute, on the
same replicate, the HMRC share and the residual `other_trade_landlord_individual` share,
and the ratio R of the two. Report the minimum lower bound of the HMRC share interval over
the space, and the minimum 2.5th percentile of R over the space.

**Falsification conditions.**
- Least-favourable claim: OVERTURNED if the minimum admissible lower bound on the window
  HMRC share is below 44.6 per cent. SURVIVES if it is 44.6 or above.
- Dominance claim: OVERTURNED if the 2.5th percentile of R is at or below 1.00 in any
  admissible cell. WEAKENED if the minimum 2.5th percentile lies in (1.00, 1.10].
  SURVIVES if it exceeds 1.10 in every admissible cell.
- Point defensibility: WEAKENED additionally if the spread of R across admissible cells
  exceeds 0.20, since a factor quoted to two decimals cannot span more than that.

**Positive control, claim FALSE by construction.** Build a synthetic labelled sample with
the observed n, `year`, `template` and `published_date` structure, in which creditor type is
drawn so the HMRC and residual shares are exactly equal (R = 1.00) and HMRC labels are
assigned in same-day blocks of the observed batch size. The attack run unchanged must
return OVERTURNED on the dominance limb. For the share limb, a synthetic sample with a true
share of 0.400 must return a minimum lower bound below 44.6, that is OVERTURNED.

**Positive control, claim TRUE by construction.** A synthetic sample on the same structure
with HMRC at 70 per cent and the residual at 20 per cent (R = 3.50) must return SURVIVES on
the dominance limb; and a synthetic sample with a true share of 0.620 and no day batching
must return a minimum lower bound above 44.6, that is SURVIVES on the share limb.

### A-2. The volume decomposition is not least favourable on its own base family

**Claim attacked.** Abstract: "HMRC accounts for 87.4 per cent of the recovery in annual
advertised-petition volume after the pandemic-era restrictions lapsed (95 per cent interval
83.1 to 91.7), and every rebasing that answers the base-year objection raises that share."
Section 5.3 A1: "the calendar-2022 figure is the least favourable member of its family and
is what the abstract carries."

**Confound.** The base window is a free parameter and the claim of least-favourability is
asserted over a two-member hand-written menu. The paper's own rise family already contains
a base (the 2023 plateau) it never applies to the volume decomposition.

**Exact computation.** Derive the base space programmatically from the census month grid:
all contiguous windows over the 55 months in `census_petitions.month` with length in
{3, 6, 12} months (the quarter, half and year granularities the pipeline itself uses),
starting on or after 2022-04 (so no window is contaminated by the CIGA taper, which is what
"answers the base-year objection" means) and ending on or before 2024-12. For each base,
annualise petition volume, apply the E2 template-mix share of that window and of calendar
2025, and compute the HMRC share of the volume recovery, ΔHMRC / Δtotal. Print the full
distribution, the minimum, and the winning base beside it.

**Falsification conditions.** OVERTURNED if any derived base yields a recovery share below
83.1 per cent, the lower bound the abstract quotes. WEAKENED if the minimum lies in
[83.1, 87.4). SURVIVES only if the minimum over the derived space is 87.4 per cent or above.
Report separately whether the minimum base is one the paper already names.

Recorded in advance, so the register is honest about what the ADVERSARY expects: from the
manuscript's own Table 3, calendar 2023 as a base gives (4,005 - 2,443) / (6,881 - 4,834) =
76.3 per cent, which is below 83.1. This attack is expected to fire. The ANALYST must
recompute from the panel and must not import this arithmetic.

**Positive control, claim FALSE by construction.** A synthetic census in which non-HMRC
volume grows 3 times as fast as HMRC volume from every base to 2025 (true recovery share
about 30 per cent) must return OVERTURNED.

**Positive control, claim TRUE by construction.** A synthetic census in which non-HMRC
monthly volume is exactly flat across the whole window, so every base gives a recovery share
of exactly 100 per cent, must return SURVIVES.

### A-3. Census recall against an external frame

**Claim attacked.** Abstract and Section 1: "the first reproducible census of advertised
petitions: 24,688 published between 1 January 2022 and 19 July 2026". Manifest and Section
5.6: "the combined winding-up order record for 2022-2026 is a complete census (14,128), not
a sample" and "The Gazette orders record itself is complete: its year totals match the feed
totals exactly."

**Confound.** Completeness is established by comparing the pulled parquet with a totals CSV
produced by the same pull, from the same feed, at the same time. That is an algebraic
identity, not a completeness test. The only external check reported runs in the precision
direction: 97.2 per cent of Gazette order numbers appear in the official record. Recall,
the fraction of the external frame that the Gazette record captures, is never computed, and
the paper's own mean level ratio of 0.920 is a count-level hint that it is below one. This
is the check that overturned UK-33 at a recall of 0.60.

**Exact computation.** From `official_compulsory.parquet` take compulsory liquidations with
`month_registered` in 2025-07 to 2026-05, the most recent full months, chosen so that the
antecedent petition and order both fall inside the census window and register attrition is
smallest. Resolve company numbers to registered names in
`_shared-infrastructure/data/processed/companies_basic.parquet`. Compute (a) order recall,
the fraction whose number appears in `orders_census.parquet`; (b) petition recall, the
fraction whose number appears in `census_petitions.company_number_snip` or whose normalised
register name matches a normalised `census_petitions.company_name`. Report both by month and
by `template` of the matched petition, and report the recall of the numbered channel alone
so the 64.5 per cent snippet-number ceiling is visible and not confounded with true misses.

**Falsification conditions.** OVERTURNED on the orders census if order recall is below 0.95.
OVERTURNED on the petition census if petition recall on the number-or-name channel is below
0.90. WEAKENED at 0.95 to 0.99 and 0.90 to 0.95 respectively. Additionally, OVERTURNED on
the composition estimate if the recall gap between the ChD_CompaniesCourt template and the
pooled remainder exceeds 5 percentage points, since a template-correlated miss rate biases
every share in the paper.

**Positive control, claim FALSE by construction.** Delete a seeded random 25 per cent of
rows from `orders_census.parquet` and from `census_petitions.parquet` and re-run unchanged.
The attack must return recall near 0.75 and OVERTURNED on both limbs.

**Positive control, claim TRUE by construction.** Build the query set from the census
itself: draw 2,000 census petitions, map their company numbers through the identical
register-name and normalisation pipeline, and query. Recall must return 0.99 or above, that
is SURVIVES. Without this control a low recall cannot be distinguished from a weak matcher,
and the attack is inadmissible.

### A-4. Notices are not petitions: repeat advertisement in the denominator

**Claim attacked.** Every count in the paper. "24,688 petitions", the 3,336 / 4,834 / 5,685
/ 6,881 / 3,952 year denominators, the +3,545 recovery, and by extension the shares carried
on them.

**Confound.** A petition that is adjourned, restored, re-advertised after an amended hearing
date, or advertised in more than one edition generates more than one 2450 notice. The
pipeline counts notices and calls them petitions. If the repeat rate is template-correlated,
and HMRC bulk listings versus private-creditor adjournments are exactly the kind of process
that would make it so, the composition estimate inherits the bias directly. Structural
support: `orders_census.parquet` already contains 113 exactly duplicated
(company_number, company_name, published_date) rows, so repeated notices for one event are
known to occur in this source.

**Exact computation.** Group the census by `company_number_snip` where present and by
normalised `company_name` where absent. For each window W in a grid derived from the census
date range rather than chosen, W in {30, 60, 90, 180, 365} days, count companies with two or
more notices inside W. Report the repeat share overall and by `template`. Then collapse each
repeat group to its first notice and recompute, on the reduced census, the E2 window share,
the five year shares, the 2022-to-2025 rise and the volume decomposition.

**Falsification conditions.** OVERTURNED if the de-duplicated E2 window share moves by more
than 1.0 percentage point at any W, or if the 2022-to-2025 rise moves by more than 5.1
percentage points, the paper's own census-strata MDE. WEAKENED if the repeat share is 2.0
per cent or more at W = 365 while the share moves less than 1.0 point. SURVIVES if the
repeat share is below 2.0 per cent at W = 365 and no reported quantity moves by more than
1.0 point.

**Positive control, claim FALSE by construction.** Inject duplicate notices for 15 per cent
of ChD_CompaniesCourt petitions only, at a 45-day lag, and re-run unchanged. The attack must
return a share move above 1.0 point, that is OVERTURNED.

**Positive control, claim TRUE by construction.** Build a synthetic census in which every
company appears exactly once. The attack must return a repeat share of 0.0 at every W and
SURVIVES.

### A-5. The lender ceiling in the abstract

**Claim attacked.** Abstract: "recoding the finance companies the classifier audit found
missed raises that to at most 6.1 per cent (2.9 to 9.3), still less than a quarter of the
tax authority's share even at the least favourable bounds."

**Confound.** The 6.1 figure comes from a hand inspection of 118 residual names, which is
the banned candidate-list defect, and the body of the paper twice describes it as a lower
bound. A ceiling derived from a hand search is a ceiling on what the searcher noticed.

**Exact computation.** Derive the lender candidate space programmatically. Normalise every
`pet_v2` petitioner string in the labelled sample; match to `companies_basic.parquet` on
normalised name; read `sic_code_1`. Classify as a lender any petitioner whose registered SIC
falls in divisions 64, 65 or 66. Separately, derive a name-token rule with no hand input:
compute token frequencies over the registered names of all companies in
`companies_basic.parquet` with SIC in 64, 65 or 66, take tokens whose lift over the whole
register exceeds a threshold fixed by the token-frequency distribution rather than chosen,
and apply that token set to the petitioner strings. Recompute the lender share on E1 with
census year weights, and its interval, under each rule and under their union.

**Falsification conditions.** OVERTURNED on the ceiling if the derived lender share point
estimate exceeds 6.1 per cent under any of the three rules. OVERTURNED on the quarter claim
if the derived lender upper bound divided by 44.6, the abstract's own least favourable HMRC
bound, exceeds 0.25. WEAKENED if the point stays at or below 6.1 while the upper bound
exceeds 9.3. SURVIVES if the point is at or below 6.1 and the upper bound at or below 9.3
under every rule.

**Positive control, claim FALSE by construction.** Recode 20 seeded random residual notices
to petitioner names drawn from register entries with SIC 64191 and re-run unchanged. The
attack must return a share above 6.1 per cent, that is OVERTURNED.

**Positive control, claim TRUE by construction.** Replace every non-HMRC petitioner string
with a name drawn from register entries with SIC in division 47, retail. The attack must
return a derived lender share no higher than the published 4.5 per cent, that is SURVIVES.

### A-6. The advertised-versus-presented direction, and the publication-date estimand

**Claim attacked.** Abstract: "pre-advertisement settlement is creditor-correlated, and its
likely direction means the HMRC share of petitions presented is at most the share
advertised." Section 5.7: "Any monthly reading of UK compulsory insolvency that does not
adjust for this is reading an HMRC listing calendar."

**Confound.** Every date in the census is a publication date. The notice text carries the
presentation date, and `labelled_sample.presented_date_raw` is populated on all 360 rows. If
the advertisement lag differs by creditor type, the publication-dated year and month
profiles are creditor-differentially smeared, the December-to-January seasonal may be a
gazetting artefact rather than a listing calendar, and the asserted direction of the
pre-advertisement selection is not merely unsized but possibly signed the other way. RT12
rescoped the estimand and computed nothing.

**Exact computation.** Parse `presented_date_raw` (mixed formats, "18 October 2022" and
"12th January 2022" both occur) to a date; compute lag = publication minus presentation for
the 298 parsed in-window notices; report the lag distribution by `ctype_v2` and the mean
difference between HMRC and the rest with a day-clustered interval. Reassign each labelled
notice to its presentation year and recompute the E1 year-stratified HMRC share for 2022 and
2025. Repeat at month level for the December and January cells that carry the seasonal
claim.

**Falsification conditions.** OVERTURNED on the direction claim if the mean HMRC lag differs
from the non-HMRC lag by more than 14 days in either direction, since a differential lag of
that size means the publication-dated series is not a monotone image of the presentation
series and the asserted "at most" direction is unsupported. OVERTURNED on the year profile
if presentation-dated reassignment moves the 2022 or the 2025 share by more than 5.1
percentage points, the paper's own census-strata MDE. WEAKENED if either moves by more than
half that. SURVIVES if all three quantities are inside.

**Positive control, claim FALSE by construction.** Add a synthetic 60-day lag to every HMRC
notice and re-run unchanged. The attack must return OVERTURNED on both limbs.

**Positive control, claim TRUE by construction.** Set every notice's presentation date to
its publication date minus exactly 21 days. The attack must return a lag difference of
exactly 0 days and no year-share movement, that is SURVIVES.

---

## 4. What this paper inherits

UK-18 inherits no shared estimator. `code/uk18lib.py` is local, and the batch A quartet's
failure mode, one shared function making every regime boundary a vintage displacement, has
no analogue here. Its exposure is the second batch A channel: shared panels.

1. **`_shared-infrastructure/data/processed/gazette_events_sample.parquet`.** Supplies 8,388
   of the 14,128 winding-up orders, that is 59.4 per cent of the orders census, covering
   2022 to 2024. Verified structurally by the ADVERSARY: 2452 rows by year 2,057 / 2,928 /
   3,403, no duplicate `notice_id`, 96.85 per cent carrying a company number. It was pulled
   by another workspace, under that workspace's date and dedup conventions, and is named
   "sample". The only test applied before adopting it as a census was a year-total match
   against the same feed it was pulled from, which is the identity described in attack A-3.
   A defect there propagates to: the completeness claim, the conversion range 60.6 to 66.7
   per cent, RT1's four cuts and their -9.5 to +2.8 point spread, the Section 5.6
   reconciliation (r = 0.712 and 0.921, level ratio 0.920, 97.2 per cent overlap), and the
   3.21 and 3.57 point MDEs. It does not touch the headline share, which is petition-side
   only.
2. **`_shared-infrastructure/data/processed/companies_basic.parquet`.** 5,734,779 rows with
   `company_status`, `dissolution_date` and `sic_code_1`. Supplies A4's 320 sector-by-age
   cells, the 84.3 / 60.6 / 94.7 per cent register-match gradient, the 98.5 per cent name
   agreement, and the dissolved-firm constraint the paper uses to dissolve the only confound
   that materially moved its rise (+34.8 to +26.6). This is the sharpest inherited exposure
   in the paper: if the coverage gradient is a property of the snapshot's vintage or of the
   free product's exclusion of dissolved companies rather than of dissolution timing, then
   A4's dismissal of firm mix is unsupported, the attenuation factor is not "mostly the
   dissolved-firm artefact", and the withdrawal of the +17.1 point cut rests on a reason
   that does not hold, even though the withdrawal itself would still be right for RT3's
   other two counts. Attacks A-3 and A-5 both route through this file and will surface a
   defect in it if one exists.
3. **`_shared-infrastructure/code/gazette_pull.py` and `link_gazette_companies.py`.** The
   pull and linkage code shared with the other Gazette-dependent papers. A pagination or
   window-boundary defect here is exactly what attack A-3 is built to detect, and it would
   be shared with every paper drawing on the same pull.
4. **Downstream, not upstream.** `SPEC.md` records that UK-10's BritCredit default labels
   are meant to inherit this paper's finding. A defect here propagates outward as well as
   inward, which raises the cost of certifying anything on this record loosely.

---

## 5. Disclosures

The ADVERSARY did not open `code/*.py` or `results/*.json`. One exception: a repository-wide
grep for the literals "1.35", "1.36" and "17.1", run to check whether withdrawn or corrected
numbers survive elsewhere in the workspace as protocol v2 requires, returned two matching
lines from `results/redteam_fixes.json` and one from `code/9x_redteam_fixes.py`. Their
content, the string "1.36 unrounded (0.5025/0.3706)", was visible in the grep output and is
recorded here rather than concealed. It changed one thing: an earlier draft of attack A-1
alleged that 1.36 was reachable only by mixing the E2 numerator with the E1 denominator.
That allegation is withdrawn before registration, because 0.5025 / 0.3706 = 1.3559 is a
consistent within-E1 ratio that rounds to 1.36. The registered A-1 tests the interval, which
the paper does not report, not the point, which is arithmetically fine.

The withdrawn +17.1 figure survives in seven files. All seven appearances read as explicit
records of the withdrawal, which is correct practice, and none is a live claim. Recorded so
the repository-wide withdrawal sweep is not run twice.

No attack in this register requires a network call, a pip install, or any file outside the
workspace and `_shared-infrastructure`. Intermediates from A-1's bootstraps and A-3's
matcher must be written outside `results/` or kept under 50 MB.
