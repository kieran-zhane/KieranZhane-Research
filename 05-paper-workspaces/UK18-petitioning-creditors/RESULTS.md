# UK-18 RESULTS - who pulls the trigger: petitioning-creditor composition in the Gazette census (G2)

All numbers below are computed by the pipeline in `code/` on the Gazette and Insolvency
Service files already on disk (`data/raw/DATA-MANIFEST.md`). Nothing is estimated, assumed
or carried forward from Stage 0; where a Stage-0 figure appears it is recomputed here and
labelled as the Stage-0 figure so the two can be compared.

Scripts, all SEED=0 and deterministic (re-running reproduces every JSON byte for byte),
run in order: `10_build_panel.py` (87 s), `11_headline.py` (0.4 s, the named statistic),
`12_attack.py` (38 s, the confound attack), `13_support.py` (0.5 s). Shared extractors and
estimators are in `code/uk18lib.py`. Machine-readable outputs: `results/panel.json`,
`results/headline.json`, `results/attack.json`, `results/support.json`. The Stage-0 record
`results/stage0.json` is unchanged.

Scope, stated before anything else. The full-text fetch that would put a petitioner name on
every notice costs 27.4 hours at the fair-use delay and was not run. This G2 therefore uses
the 24,688-notice bulk census that is on disk plus the 360 per-notice full texts fetched at
Stage 0. That is a 1.22 per cent labelled fraction, and the estimator that carries the
headline is a survey estimator, not a census tabulation. Section "Provenance and caveats"
states what that does and does not permit.

---

## Analysis panel

Layer 1, the census: 24,688 winding-up petition notices (Gazette notice code 2450)
published 2022-01-01 to 2026-07-19, over 55 consecutive months with no empty month
(142 to 770 notices per month). By publication year: 3,336 (2022), 4,834 (2023),
5,685 (2024), 6,881 (2025), 3,952 (2026 to 07-19). Alongside it, a complete census of
14,128 winding-up orders (2452) and 1,018 dismissal notices (2461) over the same window,
and 31,619 official compulsory-liquidation records from the Insolvency Service June 2026
release.

Layer 2, the labelled sample: 360 per-notice full texts, 300 of them inside the window
(60 per publication year, drawn SEED=0 at random within year) and 60 from 2016 and 2019
backfill frames. The petitioning creditor's name exists only in this layer. The Atom feed
truncates notice content at 201 characters; the string "REVENUE" appears in 0.0 per cent of
the 24,688 census snippets and the word "presented" in 2.9 per cent, so the petitioner is
not observable at census level under any parser.

Layer 3, the bridge. What does survive the truncation for every notice is the court
heading, and the court heading identifies which filing route produced the notice. Nine
template families partition the census exactly, and because they are computed from the feed
snippet alone the identical function labels all 24,688 census rows and all 300 sampled rows.
Post-stratifying on them is arithmetic, not a model.

| template family | census share | HMRC in the labelled sample | 95% Wilson |
|---|---:|---:|---|
| High Court (Chancery Division) Companies Court | 45.04% | 125 of 125 | 97.0 - 100% |
| Business and Property Courts | 22.81% | 0 of 85 | 0 - 4.3% |
| High Court of Justice, other heading | 16.06% | 0 of 40 | 0 - 8.8% |
| Scottish submission form (Company Address first) | 7.28% | 16 of 23 | 49.1 - 84.4% |
| Scottish sheriff-court craving form | 2.93% | 0 of 12 | 0 - 24.3% |
| Northern Ireland | 2.85% | 1 of 6 | 3.0 - 56.4% |
| County Court | 1.64% | 0 of 5 | 0 - 43.5% |
| District Registry | 0.66% | 0 of 2 | 0 - 65.8% |
| other | 0.71% | no labelled notice | Manski width 0.71 pp |

The first row is the measurement finding that makes this G2 possible. HMRC's Solicitor's
Office files under a court heading ("Chancery Division, Companies Court") that the Business
and Property Courts reform superseded in 2017, and no other petitioner in the labelled
sample uses it: 12 of 12 in 2022, 27 of 27 in 2023, 21 of 21 in 2024, 36 of 36 in 2025 and
29 of 29 in 2026. Two strata are genuinely mixed, and together they carry 10.1 per cent of
the census, which is where the residual uncertainty in the headline lives.

---

## The statistic named before the attack

Fixed in `code/11_headline.py` before `12_attack.py` was written: the share of UK company
winding-up petitions whose petitioning creditor is HM Revenue and Customs, over the census
of 24,688 petitions published 2022-01-01 to 2026-07-19, together with the change in that
share between calendar 2022 and calendar 2025.

Three estimators are reported because the difference between them is itself the first
result.

| estimator | point | 95% interval | what it is |
|---|---:|---|---|
| E0 pooled sample, unweighted | 48.2% | 43.0 - 53.4% (Wilson) | the Stage-0 number: 172 of 357, pooling 2016 and 2019 with the window and giving each sampled year equal weight |
| E1 year-stratified design | 50.3% | 44.6 - 55.9% (normal) | sample rate within each year, weighted by that year's census petition count |
| E2 post-stratified on census template | 50.6% | 49.6 - 53.4% (Jeffreys MC), 49.4 - 52.5% (day-clustered bootstrap) | template mix measured on all 24,688 notices, rates from the 298 parsed labelled notices |

E2 is the preferred estimator. Its Manski bound, taking the 0.71 per cent of the census with
no labelled notice to the two extremes, is 50.6 to 51.3 per cent.

---

## Finding 1 (headline) - the level survives, the published year profile does not

The level holds and moves up slightly. HMRC is the petitioning creditor on 50.6 per cent of
the census against the Stage-0 sample figure of 48.2 per cent, a correction of +2.4 pp that
comes entirely from weighting: Stage 0 gave 2022 (3,336 petitions, low HMRC share) the same
weight as 2025 (6,881 petitions, high HMRC share) and folded in the 2016 and 2019 backfill.
Under the standing rule the abstract takes the least favourable admissible interval, which
is E1's 44.6 to 55.9 per cent. A majority cannot be claimed. What can be claimed is that
HMRC is the single largest petitioning creditor by a factor of 1.35 over the entire residual
trade, landlord and individual category combined.

The year profile is a different story. Three of the five annual figures the Stage-0 gate
reported are wrong by more than the Stage-0 text acknowledged.

| year | Stage-0 sample (n about 60) | E2 census post-stratified | day-clustered 95% | gap |
|---|---:|---:|---|---:|
| 2022 | 23.3% | 27.2% | 26.1 - 28.9% | 3.9 pp |
| 2023 | 55.0% | 50.5% | 49.4 - 52.5% | 4.5 pp |
| 2024 | 40.7% | 49.8% | 48.8 - 51.9% | 9.1 pp |
| 2025 | 66.1% | 58.2% | 56.8 - 60.4% | 7.9 pp |
| 2026 to 07-19 | 53.3% | 58.3% | 57.2 - 60.2% | 5.0 pp |

Mean absolute gap 6.1 pp. Two features of the Stage-0 profile are artefacts of sampling 60
notices per year. The 2024 dip to 40.7 per cent, which broke the monotonicity and needed
explaining, does not exist: 2024 is 49.8 per cent, statistically indistinguishable from
2023 (difference 0.7 pp, MDE on census strata 3.6 pp). And the 2025 spike to 66.1 per cent
is 7.9 pp too high; the census figure is 58.2 per cent, with 2026 to date flat on it at
58.3 per cent (difference 0.1 pp, MDE 3.6 pp). The shape is a step up in 2023 and a second
step up in 2025 onto a plateau, not a sharp continuing rise. At n = 60 against n = 60 the
minimum detectable year-on-year difference at 80 per cent power is 25.6 pp, so the Stage-0
design could never have resolved this profile; it could only resolve the 2022-to-2025 gap.

## The attack

Two confounds, both chosen before any result was computed, both from inside this paper's
own data.

### Attack A - composition: is this a change in HMRC's behaviour or in who petitions at all?

A1, levels. Carrying the E2 shares onto the census counts: HMRC petitions go from 907 in
2022 to 4,005 in 2025, a factor of 4.42. Non-HMRC petitions go from 2,429 to 2,876, a factor
of 1.18. Of the +3,545 recovery in total annual petitions, 87.4 per cent is HMRC. The
composition story requires the denominator to have moved; it did not move much. This part
of the attack fails and reinforces the headline.

A2, the base year. It does not follow that 2022 is a legitimate base. The CIGA 2020 tapered
restrictions ran to 2022-03-31, and the monthly census series shows the regime change
directly: the HMRC share of petitions is 5.2 per cent in 2022-01, 8.2 per cent across
2022 Q1, 14.1 per cent in Q2, 33.3 per cent in Q3 and 37.3 per cent in Q4. The 2022 annual
figure of 27.2 per cent is an average over a policy transition, not a rate. Rebased on
2022 H2 (35.5 per cent over the 2,204 petitions published after the taper expired), the rise
to 2025 is +22.7 pp rather than +31.0 pp.

A3, the pre-COVID anchor, and A3b, why it cannot be used. If HMRC's share was already high
before COVID, the 2022 to 2025 movement is a recovery rather than an escalation, and the
paper's framing changes. The 2016 and 2019 backfill frames are the only pre-COVID data on
disk. The labelled 2016 frame gives 23 of 30 (76.7 per cent), well above the 2025 census
figure, and an exact binomial test of it against the 2025 census share returns p = 0.057.
That reading does not survive its own clustering check. The 2016 frame spans three
publication days, and all 23 HMRC notices fall on one of them (2016-07-27: 23 of 25;
2016-07-28: 0 of 3; 2016-07-29: 0 of 2). Resampling publication days gives a 95 per cent
interval of 0 to 92 per cent and a design effect of 23.5. The 2016 anchor is one HMRC bulk
listing day, not a 2016 rate. The 2019 frame is better behaved (29 notices over 10 days,
day-clustered 95 per cent interval 8.7 to 37.1 per cent, design effect 0.8) and puts July
2019 near the 2022 level, but a fortnight in one July is not a pre-COVID baseline either.
Verdict on A3: the question of whether the 2025 level is historically high is BLOCKED on the
data on disk. It is not answered in either direction, and the paper must not claim
"unprecedented" or "merely a recovery" until a real backfill census exists.

A4, which firms get petitioned. Joining the census to Companies House on the snippet company
number gives 13,428 petitions (54.4 per cent of the census) with a SIC division and a firm
age, in 320 sector-by-age cells. Direct standardisation of the year profile onto the pooled
cell mix cuts the 2022-to-2025 rise on those rows from +34.8 pp to +26.6 pp, so firm mix
appears to account for 23.6 per cent of it. That apparent effect is mostly an artefact of
the programme's standing dissolved-firm constraint: the Companies House match rate rises
from 60.6 per cent for 2022 petitions to 94.7 per cent for 2026 petitions, because a company
wound up in 2022 has since been dissolved off the register snapshot. Repeating the
standardisation over windows with stable coverage removes the effect entirely: the
attenuation factor is 0.764 for 2022 to 2025, 0.941 for 2023 to 2025, 1.100 for 2023 to
2026 and 1.112 for 2024 to 2026. Firm mix does not explain the rise; it is retained as a
conservative bound only because the standing rule requires the least favourable cut.

A5, jurisdiction. England and Wales is 87.4 per cent of the census in 2022 and 86.0 per cent
in 2025; the Scottish filing routes fall from 11.0 per cent to 10.0 per cent and Northern
Ireland rises from 1.2 per cent to 3.8 per cent. Standardising the year profile on the pooled
jurisdiction mix moves the rise from +30.8 pp to +31.0 pp. Jurisdiction composition explains
nothing.

A6, the joint least-favourable cut. Rebasing on 2022 H2 and applying the firm-mix
attenuation together gives +17.1 pp, from 35.5 per cent to 52.6 per cent, a factor of 1.48.
That is the number the abstract must carry, against the +42.8 pp that the Stage-0 annual
figures implied.

### Attack B - parser and coverage differing by year

B1, parser generation. Rebuilding the whole estimator on v1 labels (the England-and-Wales
sentence template only) gives a year profile of 23.0, 46.9, 46.7, 54.0, 54.8 per cent
against v2's 27.2, 50.5, 49.8, 58.2, 58.3. The maximum gap is 4.18 pp and the shape is
identical. v1 fails on 14.3 per cent of in-window notices and 83.7 per cent of those failures
are Scottish-route notices, whose HMRC share is 45.7 per cent, so v1 depresses the level
roughly uniformly across years. The Stage-0 decision to mandate v2 was right, and it is a
level correction rather than a trend correction.

B2, unparsed notices. The v2 parser leaves 1 notice unparsed in 2024 and 1 in 2025 and none
in the other three years, so the Manski width from parser failure is at most 1.67 pp in any
year.

B3, is the template map stable within the window? The Companies Court stratum is 125 of 125
HMRC with no exception in any of the five years. Leave-one-year-out validation, refitting all
nine stratum rates on four years and predicting the fifth, gives a maximum absolute error of
9.3 pp (2024), and every year's discrepancy is inside sampling noise: p = 0.41, 0.48, 0.15,
0.20, 0.43. The map does not drift inside the window.

B4, does the map hold outside it? No, and this is worth stating because it bounds the
paper's backfill ambitions. Applied to the 2016 frame the map predicts 73.9 per cent against
a labelled 76.7 per cent, an error of -2.8 pp. Applied to the 2019 frame it predicts
16.9 per cent against a labelled 24.1 per cent, an error of -7.2 pp, and inside that frame
the Companies Court stratum is 2 of 4 HMRC rather than the in-window 125 of 125. Court
headings are a period-specific proxy. Any backfill before 2022 needs its own labelled sample.

B5, sampling error alone. This is where the Stage-0 year profile went wrong, and it is
quantified above: mean absolute gap 6.1 pp, maximum 9.1 pp, against a minimum detectable
year-on-year difference of 25.6 pp at n = 60.

B6, day clustering of the headline estimator. HMRC files in same-day batches, so the same
objection that destroyed the 2016 anchor is put to the estimator that carries the abstract.
The 300 labelled notices span 51, 42, 44, 47 and 37 distinct publication days in the five
years. Resampling publication days with replacement inside each year, 2,000 replicates,
gives an overall interval of 49.4 to 52.5 per cent and a 2022-to-2025 rise of +30.5 to
+31.9 pp. The headline estimator is not day-clustered, because the strata that do the work
are degenerate and the census template mix is measured on every notice rather than sampled.

### Attack outcome: WEAKENED

The level and the direction survive every cut. The published magnitudes do not.

| claim | Stage 0 | after the attack |
|---|---|---|
| HMRC share of petitions | 48.2% | 50.6%, least favourable interval 44.6 - 55.9% |
| 2022 share | 23.3% | 27.2% |
| 2025 share | 66.1% | 58.2%, and 2026 flat on it at 58.3% |
| 2024 dip below 2023 | 14.3 pp | 0.7 pp, indistinguishable from zero |
| rise 2022 to 2025 | +42.8 pp | +31.0 pp crude, +22.7 pp rebased after the CIGA taper, +17.1 pp on the joint least-favourable cut (1.48x) |
| is the 2025 level historically high | not asked | BLOCKED: the only pre-COVID data on disk is one HMRC bulk listing day |

Nothing here overturns the paper. The composition confound fails outright (A1, A5) and the
firm-mix channel dissolves once the dissolved-firm selection is isolated (A4). What the
attack does is halve the headline movement and delete the two features of the Stage-0
profile that would have needed a story: the 2024 dip and the 2025 spike.

---

## Supporting findings

### S1 - full creditor-type composition

Year-stratified design estimates on 298 parsed labelled notices, census year weights.

| creditor type | census-weighted share | 95% | sample |
|---|---:|---|---:|
| HMRC | 50.2% | 44.6 - 55.9% | 142 of 298 |
| trade, landlord, individual (residual) | 37.1% | 31.6 - 42.5% | 118 of 298 |
| bank or lender | 4.5% | 1.5 - 7.5% | 14 of 298 |
| local authority | 3.3% | 0.5 - 6.0% | 10 of 298 |
| government other | 3.2% | 0.3 - 6.1% | 8 of 298 |
| company, directors or officeholder | 1.8% | 0.0 - 4.2% | 6 of 298 |

Banks and asset-based lenders present 4.5 per cent of winding-up petitions. That is the
number that matters for the credit-risk reading of the paper: the compulsory-liquidation
label in UK corporate default data is overwhelmingly a tax-authority artefact, not a lender
decision. The residual 37.1 per cent bucket is not decomposed here and is stated as an open
measurement problem, not a result.

### S2 - RQ4 as the Stage-0 gate forced it to be restated

The gate found that only 4.1 per cent of petitions attract a dismissal notice (1,018 against
24,688), so RQ4 measures order versus no observed order and cannot decompose the no-order
branch into dismissed, withdrawn and paid. On petitions published 2022-01-01 to 2024-06-30
with outcomes observable to 2026-07 (n = 11,200 in the window, 7,137 with a snippet company
number), 66.7 per cent reach a Gazette winding-up order or an official compulsory-liquidation
record and 33.3 per cent reach neither.

By creditor type the answer is a null, and an instructive one. The numbered arm puts HMRC at
65.6 per cent conversion against 68.4 per cent for everyone else (difference +2.8 pp,
p = 0.015). The name-match arm, which needs no company number and therefore covers all
11,200 petitions, puts HMRC at 63.8 per cent against 61.5 per cent (difference -2.3 pp,
p = 0.016). The two arms disagree in sign at almost identical p values, so the difference is
an artefact of the matching key. The reason is selection: the feed snippet carries a company
number for 98.4 per cent of Companies Court notices but 51.8 per cent of Business and
Property Courts notices, 17.1 per cent of other High Court notices and 0.0 per cent of the
Scottish submission form. MDE for this comparison on the numbered arm is 3.21 pp, so a true
difference larger than about 3 pp would have been detected. RQ4's by-creditor conversion
claim is not supported at this coverage and needs the full-text census.

### S3 - the census reconciles against the official statistics

Recomputed inside this pipeline over 54 months, 2022-01 to 2026-06: monthly correlation
between Gazette winding-up orders and the Insolvency Service record-level compulsory
liquidations r = 0.712, quarterly r = 0.921, mean level ratio 0.920, and 97.2 per cent of the
13,348 distinct company numbers on Gazette orders appear in the official record. The monthly
figure is lower because publication date and registration month differ by days to weeks.

### S4 - the monthly enforcement series, which is the paper's actual product

55 monthly HMRC shares and implied HMRC petition counts, carrying no month-level sampling
error because the census template mix is observed for every notice. The series runs from
5.2 per cent (2022-01, the CIGA taper still in force) to 66.9 per cent (2026-01). It also
carries a clean seasonal: the mean December share is 36.1 per cent against a mean January
share of 48.0 per cent, a gap of 11.9 pp, consistent with HMRC not listing petitions over the
Christmas vacation and clearing the backlog in January. Any monthly series of UK compulsory
insolvency that does not adjust for this is reading an HMRC listing calendar.

### S5 - coverage, jurisdiction and the dissolved-firm constraint

Full text exists for 1.22 per cent of the census; completing it costs 27.4 hours at the
fair-use delay. The Scottish filing routes are 10.2 per cent of the census (11.0 per cent in
2022 falling to 9.0 per cent in 2026) and their HMRC share is 45.7 per cent, so the Stage-0
ruling that mandated the v2 parser protected a tenth of the census. Northern Ireland grows
from 1.2 per cent to 3.8 per cent of petitions across the window. On the dissolved-firm
constraint, 84.3 per cent of the 15,922 census company numbers resolve to a record in the
Companies House snapshot, but that rate is 60.6 per cent for 2022 petitions and 94.7 per cent
for 2026 petitions: attrition off the register is a function of how long ago the petition was
presented, which is exactly why no survival design can run off the current register alone.

### S6 - minimum detectable effects for the nulls stated above

| null | observed | MDE |
|---|---:|---:|
| no change in the HMRC share 2023 to 2024 | -0.7 pp | 3.6 pp on census strata (25.7 pp on the n=60 sample) |
| no change in the HMRC share 2025 to 2026 to date | +0.1 pp | 3.6 pp on census strata |
| no difference in petition-to-order conversion, HMRC against others | +2.8 pp or -2.3 pp depending on the matching key | 3.21 pp |

---

## Provenance and caveats

All data open, retrieved anonymously, no account and no wall at any point. Gazette content is
Open Government Licence v3.0 with personal-data reuse excluded; Insolvency Service statistics
are OGL v3.0. Sources, bytes, sha256 digests and licences are in `data/raw/DATA-MANIFEST.md`.
Analysis is at creditor-type level throughout and no named individual petitioner is
reproduced in this file or in any `results/*.json`.

1. The binding limitation is the 1.22 per cent labelled fraction. Every creditor-type number
   in this file is a survey estimate carried onto census counts, not a tabulation of 24,688
   petitioner names. The E2 estimator is sharp only because five of the nine census strata
   are degenerate in the labelled sample; the two mixed strata carry 10.1 per cent of the
   census and their rates rest on 23 and 6 notices respectively. Completing the full-text
   fetch is the single highest-value next step and would remove this caveat entirely.
2. The Companies Court heading is a proxy for HMRC, validated at 125 of 125 in the window and
   shown in B4 to fail outside it. It must be revalidated on any period the paper extends to,
   and the paper should present it as a measurement contribution with its error bounds, not
   as a definition.
3. The 2016 and 2019 backfill frames are not annual samples. They are single feed pages
   covering three publication days in late July 2016 and ten publication days in the second
   half of July 2019. The 2016 frame is one HMRC bulk listing day. No pre-COVID comparison
   is claimed.
4. Company-number availability in the feed snippet is 64.5 per cent overall and ranges from
   0.0 per cent to 99.6 per cent across templates, which is correlated with creditor type.
   Any analysis conditioned on having a company number, including the whole of RQ4 and the
   firm-covariate join, is selected on creditor type and is reported with that caveat.
5. The dissolved-firm constraint bites with a time gradient (60.6 per cent register match for
   2022 petitions against 94.7 per cent for 2026). Cross-year comparisons that require the
   Companies House join are contaminated by it; A4 documents the size of the contamination.
6. Petition-to-order sequencing respects right-censoring by restricting to petitions
   published on or before 2024-06-30, so every petition has at least two years of follow-up.
7. The 2026 year is partial (to 2026-07-19) and is labelled as such everywhere.
8. Causal language is not used. The policy windows are sharply dated and the monthly series
   is presented as an event-time description of the enforcement calendar.
