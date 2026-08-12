# UK-18 Stage-0 gate: Who Pulls the Trigger? Creditor Identity and the Enforcement Cycle in UK Corporate Insolvency

Candidate CR-3 (NEXT-WAVE-CREDIT.md). Gate run 2026-07-22 by O4.8 on real downloaded
data. Pipeline: code/00_stage0.py in the shared venv, SEED=0, no wall-clock dependence.
Machine record: results/stage0.json. Console log: data/raw/stage0_run.log.

## Verdict: PASS

All five graded checks pass. The design the SPEC describes exists in the data: the
petitioning creditor is recoverable by name from 99.3% of winding-up petition notices,
every notice in the full-text sample yields a company number for the Companies House
join, the petition-to-order sequence is constructible on 7,137 numbered petitions in the
2022-2024H1 window alone, and the Gazette census reconciles against the Insolvency
Service record-level series at 97.2% case-level overlap.

Three caveats are recorded below. None of them blocks the paper, but one of them narrows
RQ4 and one of them sets a real compute budget, so they are stated in full rather than
buried.

| Check | Result | Grade |
|---|---|---|
| S0-2 petitioner-name parseability (the named G1 gate) | 99.3% of 2450 notices 2022-2026 (n=300, 95% Wilson 97.6-99.8%) | pass |
| S0-4 join key: company number in full text | 100.0% (n=360); 98.5% name agreement against Companies House | pass |
| S0-6 reconciliation against the Insolvency Service | case-level overlap 97.2%, quarterly r=0.92, level ratio 0.92 | pass |
| S0-5 petition-to-outcome sequencing | n=7,137 numbered petitions 2022-01..2024-06 | pass |
| S0-3 creditor-type classifiability | HMRC and four other types classifiable; 48.2% pooled HMRC share | pass |

## S0-1 Existence and coverage

Feed totals for notice code 2450 (petitions to wind up, companies) by year, retrieved
from the open Atom feed:

| Year | 2450 | Year | 2450 | Year | 2450 |
|---|---|---|---|---|---|
| 2010 | 7,979 | 2016 | 5,389 | 2022 | 3,336 |
| 2011 | 8,400 | 2017 | 5,111 | 2023 | 4,834 |
| 2012 | 7,459 | 2018 | 5,816 | 2024 | 5,685 |
| 2013 | 6,080 | 2019 | 5,838 | 2025 | 6,881 |
| 2014 | 6,290 | 2020 | 2,197 | 2026 (to 07-19) | 3,952 |
| 2015 | 5,460 | 2021 | 825 | | |

Total 2010-2026: 91,532 petitions. Backfill depth 2010-2019: 63,822. The design's two
policy windows are visible in the raw counts without any modelling: the CIGA 2020 trough
puts 2021 at 0.141 of the 2019 level, and the post-resumption peak puts 2025 at 1.179 of
2019. The bulk census for 2022-01-01 to 2026-07-19 is on disk: 24,688 petitions across 55
months with no empty month (smallest month 142 notices), 1,018 dismissals (2461) and
5,740 winding-up orders (2452) topping up the 2022-2024 orders already held in
_shared-infrastructure.

Partnership petitions (2451) are negligible at 10 to 23 per year and are not a viable
arm; the paper is a company-petition paper.

## S0-2 Petitioner-name parseability, the named G1 gate

The gate the proposal named is whether the petitioner's name survives extraction, and at
what rate by year. It does, at 99.3% for 2022-2026 (n=300 stratified per-notice full
texts, 60 per year, SEED=0) with a 95% Wilson interval of 97.6% to 99.8%. Backfill probes
give 100% for 2016 and 96.7% for 2019 (n=30 each), so the 2010s backfill is not gated out
on parseability.

Two parsers are reported because the difference between them is itself a Stage-0 finding.

| Stratum | n | v1 parse rate | v2 parse rate |
|---|---|---|---|
| 2450 2022 | 60 | 90.0% | 100.0% |
| 2450 2023 | 60 | 76.7% | 100.0% |
| 2450 2024 | 60 | 85.0% | 98.3% |
| 2450 2025 | 60 | 90.0% | 98.3% |
| 2450 2026 | 60 | 86.7% | 100.0% |
| backfill 2016 | 30 | 100.0% | 100.0% |
| backfill 2019 | 30 | 63.3% | 96.7% |
| pooled 2022-2026 | 300 | 85.7% | 99.3% |

v1 implements only the England and Wales sentence template ("presented on <date> by
<petitioner> of <address>"). v2 adds the Scottish sheriff-court template ("a petition was
presented to <court> by <petitioner> craving the Court") and the Northern Ireland form.
The gap matters because v1's failures are not a random thinning of the census: 83.3% of
them are Scottish notices, against a 12.8% Scottish share of the sample as a whole. A
petitioner series built on the v1 template would have silently dropped most of Scotland,
including the Advocate General for Scotland route through which HMRC petitions there.

Honesty note on what that does and does not imply. The jurisdictional selectivity is
unambiguous. The consequent distortion of the headline creditor composition is not
demonstrated at this sample size: the pooled HMRC share moves only from 49.3% under v1 to
48.2% under v2, and among the 51 notices that only v2 recovers the HMRC share is 41.2%
with a 95% Wilson interval of 28.8% to 54.8%, which overlaps the v1 figure. The claim
that survives is about coverage of Scotland, not about bias in the HMRC share.

Residual: 3 of 360 notices (0.8%) name no petitioner anywhere in the notice text. These
are Scottish craving-form petitions that identify the debtor and the court but not the
petitioner, plus one group petition by many individuals. This is a property of the
notices, not of the parser.

## S0-3 Creditor-type classifiability

Type shares on v2-parsed petitioner names (n=357 classified):

| Type | Share |
|---|---|
| HMRC | 48.2% |
| Other: trade, landlord, individual | 38.7% |
| Bank or lender | 4.8% |
| Local authority | 3.6% |
| Government other | 3.1% |
| Company, directors or officeholder (self-petition) | 1.7% |

HMRC share by year on the 2022-2026 strata, with 95% Wilson intervals (n is about 60 per
year, so these are wide and are stated as such):

| Year | HMRC share | 95% Wilson | n |
|---|---|---|---|
| 2022 | 23.3% | 14.4-35.4% | 60 |
| 2023 | 55.0% | 42.5-66.9% | 60 |
| 2024 | 40.7% | 29.1-53.4% | 59 |
| 2025 | 66.1% | 53.4-76.9% | 59 |
| 2026 | 53.3% | 40.9-65.4% | 60 |

The 2022 to 2025 movement is large relative to the intervals and is consistent with the
HMRC enforcement resumption the SPEC describes, but it is a sample estimate from 60
notices per year and is not the paper's result. The full census removes the sampling
error entirely, which is the point of the census.

Classification is regex-based on institutional name patterns and is a measurement
contribution in its own right, per the UK-1a template. The residual 38.7% "other" bucket
is where the G2 work sits: separating trade creditors, landlords and individuals needs
the Companies House name match the SPEC sketches. OGL v3.0 personal-data exclusion is
respected throughout: analysis is at creditor-type level and no named individual is
reproduced in this artefact or in results/stage0.json.

## S0-4 Join keys

| Source | v1 | v2 |
|---|---|---|
| Per-notice full text (n=360) | 88.9% | 100.0% |
| Feed snippet, bulk (n=24,688) | 64.4% | 64.5% |

The full-text company-number rate is 100.0%. Extraction splits 320 from the keyword form
("Company Number: SC020732"), 38 from the bare parenthetical the modern London and Belfast
Gazette template uses ("A Petition to wind up ... X LIMITED ( 11318433 ) of <address>"),
and 2 from a wind-up anchored fallback. v1 missed the bare parenthetical entirely, which
is the whole of its 11.1% shortfall.

Precision, not just recall, was audited against the Companies House register: 272 of 360
extracted numbers (75.6%) resolve to a register record, and of those the registered name
agrees with the notice's company name for 98.5%. The 24.4% that do not resolve are the
programme's standing dissolved-firm constraint, since a company wound up on a petition is
routinely removed from the current register snapshot; they are not extraction errors.

The feed snippet does not improve under v2 (64.4% to 64.5%) because the snippet truncates
before the parenthetical. This is the operational finding behind S0-7: the census requires
a per-notice full-text fetch and cannot be built from the feed alone.

## S0-5 Petition-to-outcome sequencing

Petitions published 2022-01 to 2024-06, outcomes observable to 2026-07, so at least two
years of follow-up and right-censoring respected.

| Base | n | to Gazette winding-up order | to official compulsory liquidation | to either |
|---|---|---|---|---|
| Full-text sample | 149 | 59.1% | 69.1% | 69.8% |
| Bulk, snippet numbers | 7,137 | 60.6% | 65.6% | 66.7% |

The sequence the SPEC needs (2450 to 2452 on company number) is constructible and the two
independent outcome sources agree closely. About a third of petitions (33.3% in bulk)
reach no observed order, which is the RQ4 substance: petitioning as a collection device
rather than a liquidation device.

Constraint on RQ4. Dismissal notices carry a company number reliably (100% of the 25-notice
full-text sample, 82.4% of the 1,018 bulk dismissals), but there are only 1,018 dismissals
against 24,688 petitions, a ratio of 0.041. A 2461 notice is evidently not published for
most petitions that do not end in an order. RQ4 can therefore measure order versus
no-order cleanly, but it cannot decompose the no-order branch into dismissed, withdrawn
and paid. RQ4 must be restated to that effect before G2.

## S0-6 Aggregate reconciliation

Gazette winding-up orders 2022-2026 total 14,128 (2022: 2,057; 2023: 2,928; 2024: 3,403;
2025: 3,636; 2026 to 07-19: 2,104). These match the 2452 feed year totals exactly, so the
> WITHDRAWN CLAIM, quoted here as the record of its withdrawal or as the claim under test:
orders record is a complete census rather than a sample.

Against the Insolvency Service June 2026 release over 54 months, 2022-01 to 2026-06:

- Case-level: of 13,348 distinct company numbers on Gazette orders, 97.2% appear in the
  official record-level compulsory-liquidation file. This is the strongest test and it is
  the census claim.
- Quarterly correlation with the record-level series: r = 0.921.
- Monthly correlation: r = 0.712 with the record-level file, r = 0.695 with the long-run
  England and Wales series. The monthly figure is lower because Gazette publication date
  and official registration month differ by days to weeks; aggregating to quarters
  absorbs that, which is why the quarterly figure is the meaningful one.
- Level ratio, mean of Gazette over official: 0.920.

## S0-7 Census feasibility

Because the petitioner name and 35.5 percentage points of the company numbers live only in
the per-notice full text, the census needs a full-text fetch of every 2450 notice at the
4.0 s fair-use delay the pull scripts observe:

- 2022-2026: 24,688 notices, about 27.4 hours.
- 2010-2026 full backfill: 91,532 notices, about 101.7 hours.

This is a scheduling constraint, not a blocker, and it is well within the programme's
existing pull practice. The 2022-2026 window alone satisfies the SPEC's stated viability
condition.

## What this gate changed in the design

1. The parser must carry the Scottish and Northern Ireland templates from the start.
   Building on the England and Wales template alone would have dropped most Scottish
   petitions from the census.
2. RQ4 narrows. Petition-to-order conversion is measurable; dismissal versus withdrawal is
   not, because only 4.1% of petitions attract a dismissal notice.
3. The full backfill to 2010 is viable on parseability (96.7% at 2019, 100% at 2016) and
   costs about 102 hours of polite fetching. The start date does not have to be 2022.

## Provenance and guardrails

All data open, retrieved anonymously, no account and no wall encountered at any point.
Gazette content is Open Government Licence v3.0 with personal-data reuse excluded;
Insolvency Service statistics are OGL v3.0. Sources, bytes, sha256 digests, licences and
coverage are in data/raw/DATA-MANIFEST.md. Every number in this file was computed by
code/00_stage0.py on the downloaded files; none is carried over from the earlier
unverified run.
