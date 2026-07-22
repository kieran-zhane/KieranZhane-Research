# Who Pulls the Trigger? Petitioning-Creditor Identity and the Enforcement Cycle in UK Compulsory Liquidation

Target journal: Journal of Financial Stability (submission ladder: Journal of Banking and Finance, then Journal of Corporate Finance)
Manuscript type: Research article (empirical measurement)
Status: G3 draft; every number computed by the deterministic G2 pipeline and recorded in RESULTS.md and results/*.json

Kieran Zhane
Independent Author
kieranzhane@gmail.com

## Abstract

Every petition to wind up a company registered in the United Kingdom is advertised in The Gazette, yet no reproducible census of who presents them exists. This paper builds one: 24,688 winding-up petitions published between 1 January 2022 and 19 July 2026, with petitioning-creditor identity estimated by post-stratifying a 360-notice labelled sample on nine court-heading template families observable for every notice in the census. HM Revenue and Customs is the petitioning creditor on 50.6 per cent of petitions (day-clustered 95 per cent interval 49.4 to 52.5 per cent). Because the least favourable admissible estimator, the year-stratified design at 50.3 per cent with interval 44.6 to 55.9 per cent, spans one half, a majority is not claimed; the practitioner folk figure of about 60 per cent lies outside every interval computed here. Banks and asset-based lenders present 4.5 per cent of petitions. The HMRC share rises from 27.2 per cent of petitions in 2022 to 58.2 per cent in 2025; under the pre-specified least favourable robustness cut, which rebases on the second half of 2022 after the pandemic-era restrictions expired and standardises on firm mix, the rise is 17.1 percentage points, a factor of 1.48. HMRC accounts for 87.4 per cent of the recovery in annual petition volume after those restrictions lapsed. Two thirds of petitions (66.7 per cent) convert to a winding-up order or an official compulsory-liquidation record. Whether the 2025 level is historically unprecedented cannot be determined from the data assembled here. The compulsory-liquidation default label in UK credit data predominantly records one tax authority's enforcement stance, not a lender's decision.

## 1 Introduction

Compulsory liquidation is the terminal enforcement event in UK corporate credit. The Insolvency Service's monthly statistics record that compulsory liquidations reached their highest level since 2012 during 2025 [1]. Yet a winding-up order is not a spontaneous event. It begins when a creditor presents a petition to the court under the Insolvency Act 1986 [2], and the identity of that creditor is recorded nowhere in the official statistics. Djankov, Hart, McLiesh and Shleifer established debt enforcement as a measurable economic object across jurisdictions [3]; this paper measures who operates the enforcement machinery within one jurisdiction, creditor by creditor and month by month.

The raw material has been in plain sight for decades. Every winding-up petition against a UK company is advertised in The Gazette under notice code 2450, alongside subsequent winding-up orders (2452) and dismissals (2461), and the petitioning creditor is named in the notice text [4]. This is a public census of who forces firms into compulsory liquidation, and when. Nobody has built it. This paper builds it for the period 1 January 2022 to 19 July 2026: 24,688 petitions, 14,128 winding-up orders and 1,018 dismissal notices, reconciled against 31,619 record-level compulsory liquidations from the Insolvency Service.

The window is not arbitrary. The Corporate Insolvency and Governance Act 2020 [5] suspended most winding-up petitions from June 2020, with restrictions tapering to expiry on 31 March 2022; the Insolvency Service's post-implementation review [6] and the University of Wolverhampton evaluation reports [7] document the moratorium's operation but contain no quantitative account of who resumed petitioning afterwards. On the tax side, the National Audit Office [8] and the House of Commons Committee of Public Accounts [9] documented the pandemic accumulation of tax debt and pressed HMRC on how it would be collected. What happened next is, on the evidence assembled here, the dominant fact of post-pandemic UK corporate insolvency: the enforcement recovery ran overwhelmingly through one creditor.

A version of this fact already circulates as practitioner folklore. Law-firm and restructuring-advisory releases, typically built on court records or freedom-of-information requests, report large increases in HMRC winding-up petitions [10], multi-hundred-per-cent rises in HMRC-initiated insolvencies [11], and a rule of thumb that HMRC presents about 60 per cent of petitions [12]. None of these is a reproducible census; none gives the full creditor composition, a validated extraction method, a monthly series, conversion rates by creditor type, or a policy-window decomposition; and the folk level turns out to be too high. The measured share is 50.6 per cent, and the folk figure of about 60 per cent lies outside every admissible 95 per cent interval this paper computes.

The paper makes four contributions. First, it constructs the first reproducible census of petitioning-creditor identity, in the UK or, to the author's knowledge, anywhere: 24,688 petitions over 55 consecutive months, with a documented and error-bounded extraction method that covers the Scottish and Northern Ireland notice templates the folk numbers ignore. Second, it reports the full creditor-type composition rather than a single share. Banks and asset-based lenders present 4.5 per cent of petitions (95 per cent interval 1.5 to 7.5). This converts the census into a credit-risk measurement result: the compulsory-liquidation default label in UK corporate data is predominantly the enforcement stance of a single tax authority, not a lender decision, which directly contaminates Gazette-derived default labels used in scorecards and academic default studies. Third, it builds the monthly enforcement series, running from an HMRC share of 5.2 per cent in January 2022 to 66.9 per cent in January 2026, and decomposes the 2022 to 2025 rise across policy windows: +31.0 percentage points on the census, +22.7 rebased on the post-taper second half of 2022, and +17.1 on the joint least favourable cut, a factor of 1.48. Fourth, it measures petition-to-order conversion, 66.7 per cent to either a Gazette order or an official liquidation record, and restates what the record can and cannot support: only 4.1 per cent of petitions attract a dismissal notice, so the no-order branch cannot be decomposed into dismissed, withdrawn and paid.

The paper's discipline is as much a part of the contribution as its numbers. The headline statistic was named and computed in code before the confound attack was written, and the attack's outcome is reported prominently: WEAKENED. The level and the direction survive every cut, but the published magnitudes from the paper's own Stage-0 sample do not. The apparent 2024 dip and 2025 spike in the annual profile are sampling artefacts and are deleted; the 2022 base year is shown to be an average over a policy transition rather than a rate; and the least favourable admissible rise is roughly half the crude one. One question the data cannot answer is flagged as blocked rather than answered: whether the 2025 level is historically unprecedented. The only pre-COVID observations on disk reduce to one HMRC bulk listing day in 2016 (design effect 23.5) and a fortnight in July 2019, so no claim is made in either direction.

The nearest academic ancestor, Franks and Sussman's study of bank-led restructuring of distressed UK SMEs from proprietary bank files [13], attacked the workout margin for one creditor type two decades ago. The initiation margin, who pulls the trigger on compulsory liquidation, has remained unmeasured. Section 2 positions the paper; Section 3 describes the data and its construction facts; Section 4 sets out the estimators; Section 5 reports the results, with the pre-specified attack at their centre; Section 6 discusses implications and limitations; Section 7 concludes.

## 2 Related work and position

No academic literature occupies the gap this paper fills. Nothing in the winding-up petition, HMRC enforcement, CIGA, creditor-coordination or insolvency-initiation literatures builds petitioning-creditor identity from the Gazette record, in the UK or elsewhere. The nearest neighbours attack adjacent margins, and it is worth being precise about which margin each occupies.

The canonical UK creditor-enforcement paper is Franks and Sussman [13], who studied how UK banks resolved distressed small and medium-sized companies inside their rescue units, using proprietary bank files on pre-2000 cases. That is the workout margin, one creditor type, private data. The present paper is the initiation margin, all creditor types, public data; and its central compositional finding, that banks present 4.5 per cent of winding-up petitions, shows how little of the initiation margin the banking literature's canonical setting covers. Armour, Hsu and Walters [14] hand-collected 284 UK corporate insolvencies to compare realisations, costs and creditor recoveries around the Enterprise Act 2002: empirical UK insolvency with creditor-type structure, but on procedure choice and recoveries, not on who initiates.

On the initiation margin itself, the closest conceptual relative is Hynes and Walt [15], a historical and doctrinal analysis of creditor-initiated (involuntary) bankruptcy in the United States, documenting that only about 0.05 per cent of US petitions are involuntary and analysing why creditors rarely file. The same margin in the UK looks entirely different: compulsory liquidation is creditor-initiated by construction, and the question becomes which creditor. Hynes and Walt have no tax-authority composition and no census; the UK record supplies both.

The nearest published analogue to this paper's policy-window decomposition is Dörr, Licht and Murmann [16], who quantified the German COVID insolvency gap among financially weak small firms caused by the suspension of the filing duty and liquidity subsidies. Their mechanism is debtor-side filing suspension; the mechanism here is creditor-side enforcement stance, with the creditor identified. Jacobson and von Schedvin [17] used exhaustive Swedish registry data on trade-creditor claims to quantify the propagation of corporate failure through trade credit: the benchmark for trade creditors and corporate failure, but on exposure and contagion, not on enforcement initiation. Djankov, Hart, McLiesh and Shleifer [3] made enforcement efficiency a cross-country object against a standardised insolvent firm; there is no creditor identity and no time series.

Closest of all in subject, and furthest in method, are the commercial and practitioner sources. CompanyDebt's winding-up petition tracker [18] publishes monthly counts of Gazette-advertised petitions, orders and dismissals with a rough conversion rate; direct inspection confirms it does not identify petitioning creditors or isolate the HMRC share. It proves the data parses and occupies none of the research design. The practitioner and FOI-based statistics [10, 11, 12] are the closest occupants of the headline statistic itself: point estimates of HMRC petition counts and a circulating share of about 60 per cent. None offers a reproducible method, full composition, error bounds, Scottish and Northern Irish coverage, a monthly series, conversion by creditor type or a policy-window decomposition. One further practitioner series, a restructuring adviser's page of HMRC debt and enforcement statistics, could not be retrieved for verification while this manuscript was prepared, so no claim is made that no commercial series reports HMRC petition counts. Finally, two official series bracket the object measured here: the Insolvency Service's company insolvency statistics [1], against which Section 5.6 reconciles the census, and the Ministry of Justice's Civil Justice Statistics Quarterly [19], which reports court-level counts of company winding-up petitions for England and Wales and constitutes a second official reconciliation target ahead of submission.

The defensible delta is therefore measurement, and the paper frames it that way deliberately, because the headline level is practitioner folklore rather than virgin territory. The contribution is the census, its validated and error-bounded extraction method, the full composition, the monthly series with its policy-window decomposition, and the conversion analysis, together with the corrections these impose on the circulating numbers: the folk majority claim is deleted, and the enforcement rise is roughly halved under the least favourable admissible cut.

## 3 Data

### 3.1 The Gazette notice record

The Gazette advertises winding-up petitions against companies under notice code 2450, winding-up orders under 2452 and dismissals of petitions under 2461, through an open data service under the Open Government Licence v3.0 with personal-data reuse excluded [4]. All data used here were retrieved anonymously at fair-use rate limits; no account and no paywall were encountered at any point. Analysis is conducted at creditor-type level throughout and no named individual petitioner is reproduced.

The census window is 1 January 2022 to 19 July 2026: 24,688 petition notices over 55 consecutive months with no empty month (142 to 770 notices per month). By publication year: 3,336 (2022), 4,834 (2023), 5,685 (2024), 6,881 (2025) and 3,952 (2026 to 19 July; the partial year is labelled as such throughout). Alongside the petitions sit a complete census of 14,128 winding-up orders (2,057 in 2022, 2,928 in 2023, 3,403 in 2024, 3,636 in 2025 and 2,104 in 2026 to 19 July) and 1,018 dismissal notices over the same window. Feed totals for 2450 notices from 2010 to 2026 sum to 91,532 petitions, and the design's two policy windows are visible in the raw counts without any modelling: the CIGA trough puts 2021 (825 petitions) at 0.141 of the 2019 level (5,838), and the post-resumption peak puts 2025 at 1.179 of 2019. Partnership petitions (code 2451) run at 10 to 23 per year and are excluded; this is a company-petition paper.

### 3.2 Three layers: census, labelled sample, bridge

The petitioning creditor's name does not survive to the census layer. The Atom feed truncates notice content at 201 characters, before the sentence naming the petitioner: the string "REVENUE" appears in 0.0 per cent of the 24,688 census snippets, and the word "presented" in 2.9 per cent. No parser can observe the petitioner at census level.

The second layer is a labelled sample of 360 per-notice full texts: 300 inside the window (60 per publication year, drawn at random within year with a fixed seed) and 60 from backfill frames in 2016 and 2019. On these documents the v2 extraction parser recovers a petitioner name from 99.3 per cent of in-window notices (95 per cent Wilson interval 97.6 to 99.8), and a company number from 100 per cent, with the registered company name agreeing with the notice's company name in 98.5 per cent of resolvable cases. The labelled fraction is 1.22 per cent of the census; completing the full-text fetch for all 24,688 notices would cost 27.4 hours at the fair-use delay and is the single highest-value extension (Section 6.5).

Two construction facts about the parser are stated here because they are load-bearing. First, the v2 parser carries the Scottish and Northern Ireland notice templates from the start: the England-and-Wales sentence template alone (the v1 parser) fails on 14.3 per cent of in-window notices, and 83.7 per cent of those failures are Scottish-route notices, whose HMRC share is 45.7 per cent. The Scottish filing routes are 10.2 per cent of the census (11.0 per cent in 2022 falling to 9.0 per cent in 2026) and Northern Ireland grows from 1.2 to 3.8 per cent of petitions across the window; a parser without those templates would have silently dropped a tenth of the census. Second, the dissolved-firm constraint: in the audited full-text sample, 75.6 per cent of petitions (272 of 360 extracted company numbers) resolve to a record in the current Companies House register snapshot, because a company wound up on a petition is routinely dissolved off the register. At census level 84.3 per cent of the 15,922 snippet company numbers resolve, and the rate has a steep time gradient, 60.6 per cent for 2022 petitions against 94.7 per cent for 2026 petitions. Attrition off the register is a function of how long ago the petition was presented, which is why no survival design can be run from the current register alone and why the firm-mix analysis of Section 5.3 must be read through this constraint.

### 3.3 The bridge: court-heading template families

What does survive the snippet truncation for every notice is the court heading, and the court heading identifies which filing route produced the notice. Nine template families partition the census exactly, and because they are computed from the feed snippet alone, the identical function labels all 24,688 census rows and all 300 in-window sampled rows. Post-stratifying on them is arithmetic, not a model.

| Template family | Census share | HMRC in labelled sample | 95% Wilson |
|---|---:|---:|---|
| High Court (Chancery Division) Companies Court | 45.04% | 125 of 125 | 97.0 - 100% |
| Business and Property Courts | 22.81% | 0 of 85 | 0 - 4.3% |
| High Court of Justice, other heading | 16.06% | 0 of 40 | 0 - 8.8% |
| Scottish submission form (company address first) | 7.28% | 16 of 23 | 49.1 - 84.4% |
| Scottish sheriff-court craving form | 2.93% | 0 of 12 | 0 - 24.3% |
| Northern Ireland | 2.85% | 1 of 6 | 3.0 - 56.4% |
| County Court | 1.64% | 0 of 5 | 0 - 43.5% |
| District Registry | 0.66% | 0 of 2 | 0 - 65.8% |
| Other | 0.71% | no labelled notice | Manski width 0.71 pp |

The first row is the measurement finding that makes the census tractable. HMRC's Solicitor's Office files under a court heading, "Chancery Division, Companies Court", that the Business and Property Courts reform superseded in 2017, and no other petitioner in the labelled sample uses it: 12 of 12 in 2022, 27 of 27 in 2023, 21 of 21 in 2024, 36 of 36 in 2025 and 29 of 29 in 2026. Five of the nine strata are degenerate in the labelled sample; the two genuinely mixed strata (the Scottish submission form and Northern Ireland) carry 10.1 per cent of the census between them, and that is where the residual uncertainty in the headline lives. The heading is presented as a validated period-specific proxy with error bounds, not as a definition: Section 5.3 (attack B4) shows it fails outside the window and must be revalidated on any extension.

### 3.4 Auxiliary data

The official reconciliation target is the Insolvency Service's June 2026 release of record-level compulsory liquidations, 31,619 records [1]. Firm covariates (SIC division and firm age) come from the Companies House register snapshot and bulk data products [20], joined on the snippet company number; the snippet carries a company number for 64.5 per cent of the census, ranging from 0.0 to 99.6 per cent across template families, a range that is correlated with creditor type and therefore makes any number-conditioned analysis selected on creditor type (Sections 5.3 and 5.5 carry this caveat explicitly).

### 3.5 Backfill frames

The only pre-COVID data on disk are two single feed pages: 100 notice identifiers from 27 to 29 July 2016 and 100 from 19 to 31 July 2019, with 30 notices labelled from each. These are frames spanning three and ten publication days respectively, not annual samples, and Section 5.3 shows the 2016 frame is dominated by one HMRC bulk listing day. They are used only as anchors with stated design effects, and no pre-COVID comparison is claimed from them.

## 4 Method

### 4.1 Estimand and estimators

The estimand fixed in code before any attack was written is the share of UK company winding-up petitions whose petitioning creditor is HM Revenue and Customs, over the census of $N = 24{,}688$ petitions published between 1 January 2022 and 19 July 2026, together with the change in that share between calendar 2022 and calendar 2025.

Index census notices by $i$, publication years by $y$ with census counts $N_y$, and template families by $s = 1, \dots, 9$ with census counts $N_s$. The labelled sample supplies, within each cell, a count $n$ of parsed notices and $k$ of HMRC petitions. Three estimators are reported, because the difference between them is itself the first result.

The pooled sample estimator (the Stage-0 figure) ignores the census entirely:

$$\hat p^{(0)} = \frac{k}{n} = \frac{172}{357} = 0.482,$$

pooling the 2016 and 2019 backfill with the window and weighting each sampled year equally.

The year-stratified design estimator weights within-year sample rates by census year counts:

$$\hat p^{(1)} = \sum_{y} \frac{N_y}{N} \, \frac{k_y}{n_y} = 0.503.$$

The post-stratified estimator, the paper's preferred estimator, weights template-family rates by the template mix measured on all 24,688 notices:

$$\hat p^{(2)} = \sum_{s=1}^{9} \frac{N_s}{N} \, \hat p_s, \qquad \hat p_s = \frac{k_s}{n_s}, \qquad \hat p^{(2)} = 0.506,$$

with the stratum rates estimated on the 298 parsed labelled notices. Because the template function is computed from the snippet alone, the weights $N_s / N$ carry no sampling error; all uncertainty enters through the nine $\hat p_s$. Year-specific shares $\hat p^{(2)}_y$ replace $N_s$ with the year-by-template census counts.

### 4.2 Uncertainty

Four uncertainty treatments are applied to $\hat p^{(2)}$. The analytic variance is

$$\widehat{\operatorname{Var}}\left(\hat p^{(2)}\right) = \sum_{s=1}^{9} \left(\frac{N_s}{N}\right)^{2} \frac{\hat p_s \left(1 - \hat p_s\right)}{n_s}.$$

Because five strata are degenerate ($\hat p_s \in \{0, 1\}$ exactly), the analytic variance understates stratum-rate uncertainty, so a Jeffreys Monte Carlo interval is computed by drawing

$$p_s^{(r)} \sim \operatorname{Beta}\left(k_s + \tfrac{1}{2},\; n_s - k_s + \tfrac{1}{2}\right)$$

for each stratum and propagating through the weights; the resulting interval is asymmetric about the point estimate precisely because the degenerate strata can only move inward from 0 and 1. Third, because HMRC files in same-day batches, publication days are resampled with replacement within each year (2,000 replicates) to give a day-clustered bootstrap interval; the 300 labelled notices span 51, 42, 44, 47 and 37 distinct publication days in the five years. Fourth, the 0.71 per cent of the census falling in the template family with no labelled notice is bounded by Manski worst cases, setting its rate to 0 and to 1:

$$\hat p^{(2)} \;\le\; p \;\le\; \hat p^{(2)} + W_{0}, \qquad W_{0} = 0.0071.$$

A standing rule of the research programme governs reporting: the abstract quotes the least favourable admissible interval across estimators, and a minimum detectable effect (MDE) accompanies every claimed null, computed for two-proportion comparisons at 80 per cent power and 5 per cent size.

### 4.3 Pre-specification and the attack protocol

The headline statistic was fixed in the pipeline step 11_headline.py before the attack step 12_attack.py was written. The attack menu was chosen before any attack result was computed and draws only on the paper's own data: attack A asks whether the headline is an artefact of composition (who petitions at all, the base year, the pre-COVID level, firm mix, jurisdiction mix), and attack B asks whether it is an artefact of the measurement apparatus (parser generation, parser failure, template-map stability inside and outside the window, sampling error, day clustering). The outcome is reported in Section 5.3 with the same prominence as the headline.

### 4.4 Standardisation, rebasing and conversion

Compositional attacks use direct standardisation. For year $y$ and cells $c$ (SIC division by firm-age band, $C = 320$ cells on the joined subsample),

$$\hat p_y^{\mathrm{std}} = \sum_{c=1}^{C} \bar w_c \, \hat p_{yc},$$

where $\bar w_c$ is the pooled cell mix. The attenuation factor for a year pair is the ratio of the standardised to the crude change, $\alpha = \Delta^{\mathrm{std}} / \Delta^{\mathrm{crude}}$, and the joint least favourable cut applies the firm-mix attenuation to the census rise rebased on the second half of 2022, after the CIGA taper expired.

Petition-to-order conversion is defined on petitions published on or before 30 June 2024, so that every petition has at least two years of follow-up to July 2026: a petition converts if a Gazette winding-up order or an official compulsory-liquidation record is observed for the same company, matched on company number (the numbered arm) or on normalised company name (the name-match arm).

## 5 Results

### 5.1 The headline: level

Table 1 reports the three estimators of the HMRC share of the 24,688-petition census.

Table 1. The HMRC share of winding-up petitions, 2022-01-01 to 2026-07-19.

| Estimator | Point | 95% interval | What it is |
|---|---:|---|---|
| E0 pooled sample, unweighted | 48.2% | 43.0 - 53.4% (Wilson) | Stage-0 number: 172 of 357, pooling 2016 and 2019 backfill, equal year weights |
| E1 year-stratified design | 50.3% | 44.6 - 55.9% (normal) | within-year sample rates, census year weights |
| E2 post-stratified on census template | 50.6% | 49.6 - 53.4% (Jeffreys MC); 49.4 - 52.5% (day-clustered bootstrap) | census template mix on all 24,688 notices, rates from 298 parsed labelled notices |

The preferred estimate is E2: HM Revenue and Customs is the petitioning creditor on 50.6 per cent of UK company winding-up petitions, with a day-clustered 95 per cent interval of 49.4 to 52.5 per cent. The Manski bound from the unlabelled stratum is 50.6 to 51.3 per cent. Under the standing rule, the abstract carries the least favourable admissible interval, which is E1's 44.6 to 55.9 per cent. Because that interval spans one half, a majority is not claimed. What can be claimed is that HMRC is the single largest petitioning creditor by a factor of 1.35 over the entire residual trade, landlord and individual category combined, and that the practitioner folk share of about 60 per cent lies outside every 95 per cent interval in Table 1.

The +2.4 percentage point correction from the Stage-0 figure of 48.2 per cent comes entirely from weighting: Stage 0 gave 2022 (3,336 petitions, low HMRC share) the same weight as 2025 (6,881 petitions, high HMRC share) and folded in the 2016 and 2019 backfill.

### 5.2 The headline: year profile

The level survives the move from sample to census; the published year profile does not. Table 2 compares the Stage-0 sample profile with the census post-stratified profile.

Table 2. HMRC share by publication year: Stage-0 sample versus census post-stratification.

| Year | Stage-0 sample (n about 60) | E2 census post-stratified | Day-clustered 95% | Gap |
|---|---:|---:|---|---:|
| 2022 | 23.3% | 27.2% | 26.1 - 28.9% | 3.9 pp |
| 2023 | 55.0% | 50.5% | 49.4 - 52.5% | 4.5 pp |
| 2024 | 40.7% | 49.8% | 48.8 - 51.9% | 9.1 pp |
| 2025 | 66.1% | 58.2% | 56.8 - 60.4% | 7.9 pp |
| 2026 (to 19 July) | 53.3% | 58.3% | 57.2 - 60.2% | 5.0 pp |

The mean absolute gap is 6.1 percentage points and the maximum 9.1. Two features of the Stage-0 profile are artefacts of sampling 60 notices per year, and both are deleted. The 2024 dip to 40.7 per cent, which broke monotonicity and would have needed a story, does not exist: the census figure for 2024 is 49.8 per cent, statistically indistinguishable from 2023 (difference 0.7 percentage points against an MDE of 3.6 on census strata). The 2025 spike to 66.1 per cent is 7.9 points too high: the census figure is 58.2 per cent, and 2026 to date is flat on it at 58.3 per cent (difference 0.1 points, MDE 3.6). These two pairs are stated plainly as not statistically distinguishable. The corrected shape is a step up in 2023 and a second step up in 2025 onto a plateau, not a sharp continuing rise. At 60 notices per year the minimum detectable year-on-year difference at 80 per cent power is 25.6 percentage points, so the Stage-0 design could never have resolved this profile; it could only resolve the 2022-to-2025 gap.

Carrying the census shares onto the census counts gives the implied annual volumes in Table 3.

Table 3. Implied annual petition counts by creditor (E2 shares on census totals).

| Year | Petitions | HMRC implied | 95% | Non-HMRC implied |
|---|---:|---:|---|---:|
| 2022 | 3,336 | 907 | 892 - 1,023 | 2,429 |
| 2023 | 4,834 | 2,443 | 2,399 - 2,581 | 2,391 |
| 2024 | 5,685 | 2,830 | 2,784 - 3,007 | 2,855 |
| 2025 | 6,881 | 4,005 | 3,913 - 4,191 | 2,876 |
| 2026 (to 19 July) | 3,952 | 2,304 | 2,261 - 2,401 | 1,648 |

On the crude census comparison, the HMRC share rises by +31.0 percentage points from 2022 to 2025 (day-clustered 95 per cent interval on the rise: 30.5 to 31.9; Monte Carlo interval 29.2 to 31.4), a ratio of 2.14. Sections 5.3 and the abstract report what survives of that number under the pre-specified attack.

### 5.3 The pre-specified confound attack and its outcome

The attack is the centre of the paper's results and is reported in full. Two families of confounds were fixed before any attack number was computed, both drawn from the paper's own data.

#### Attack A: composition

A1, levels. If the rise in the HMRC share merely reflected other creditors withdrawing, the denominator would have moved; it did not move much. HMRC petitions go from 907 in 2022 to 4,005 in 2025, a factor of 4.42; non-HMRC petitions go from 2,429 to 2,876, a factor of 1.18. Of the +3,545 recovery in total annual petitions between 2022 and 2025, 87.4 per cent is HMRC. The composition version of the story fails outright and reinforces the headline: the post-CIGA petition recovery is overwhelmingly an HMRC phenomenon.

A2, the base year. It does not follow that calendar 2022 is a legitimate base. The CIGA restrictions tapered to expiry on 31 March 2022, and the monthly census series shows the regime change directly: the HMRC share is 5.2 per cent in January 2022, 8.2 per cent across 2022 Q1 (486 petitions), 14.1 per cent in Q2 (646), 33.3 per cent in Q3 (978) and 37.3 per cent in Q4 (1,226). The 2022 annual figure of 27.2 per cent is an average over a policy transition, not a rate. Rebased on the second half of 2022 (35.5 per cent over the 2,204 petitions published after the taper expired), the rise to 2025 is +22.7 percentage points rather than +31.0.

A3, the pre-COVID anchor, and why it is blocked. If HMRC's share was already high before COVID, the 2022 to 2025 movement is a recovery rather than an escalation, and the framing changes. The labelled 2016 frame gives 23 of 30 notices HMRC (76.7 per cent, Wilson 59.1 to 88.2), above the 2025 census figure, with an exact binomial test against the 2025 census share returning p = 0.057. That reading does not survive its own clustering check. The 2016 frame spans three publication days, and all 23 HMRC notices fall on one of them (23 of 25 on 27 July 2016; 0 of 3 and 0 of 2 on the following days). Resampling publication days gives a 95 per cent interval of 0 to 92 per cent and a design effect of 23.5. The 2016 anchor is one HMRC bulk listing day, not a 2016 rate, and it is reported here as blocked. The 2019 anchor is better behaved and stands: 7 of 29 notices (24.1 per cent), spanning ten publication days, day-clustered 95 per cent interval 8.7 to 37.1, design effect 0.8, placing July 2019 near the 2022 level; but a fortnight in one July is not a pre-COVID baseline either. The verdict on A3 is that the question of whether the 2025 level is historically high is blocked on the data assembled here. It is not answered in either direction, and this paper claims neither "unprecedented" nor "merely a recovery".

A4, which firms get petitioned. Joining the census to Companies House on the snippet company number gives 13,428 petitions (54.4 per cent of the census) with a SIC division and firm age, in 320 sector-by-age cells. Direct standardisation of the year profile onto the pooled cell mix cuts the 2022-to-2025 rise on those rows from +34.8 to +26.6 percentage points, so firm mix appears to account for 23.6 per cent of the rise. Most of that apparent effect is an artefact of the dissolved-firm constraint: the Companies House match rate rises from 60.6 per cent for 2022 petitions to 94.7 per cent for 2026 petitions, because a company wound up in 2022 has since been dissolved off the register snapshot. Repeating the standardisation over windows with stable coverage removes the effect entirely: the attenuation factor is 0.764 for 2022 to 2025, 0.941 for 2023 to 2025, 1.100 for 2023 to 2026 and 1.112 for 2024 to 2026. Firm mix does not explain the rise. The 2022-to-2025 attenuation is nevertheless retained in the least favourable cut, because the standing rule requires the least favourable admissible reading and the contamination cannot be fully separated on these data.

A5, jurisdiction. England and Wales is 87.4 per cent of the census in 2022 and 86.0 per cent in 2025; the Scottish filing routes fall from 11.0 to 10.0 per cent and Northern Ireland rises from 1.2 to 3.8 per cent. Standardising the year profile on the pooled jurisdiction mix moves the rise from +30.8 to +31.0 percentage points. Jurisdiction composition explains nothing.

A6, the joint least favourable cut. Rebasing on the second half of 2022 and applying the firm-mix attenuation together gives a rise of +17.1 percentage points, from 35.5 to 52.6 per cent, a factor of 1.48. That is the number the abstract carries, against the +42.8 points the Stage-0 annual figures implied.

#### Attack B: parser and coverage

B1, parser generation. Rebuilding the whole estimator on v1 labels (the England-and-Wales sentence template only) gives a year profile of 23.0, 46.9, 46.7, 54.0 and 54.8 per cent against v2's 27.2, 50.5, 49.8, 58.2 and 58.3. The maximum gap is 4.18 percentage points and the shape is identical. v1 fails on 14.3 per cent of in-window notices, 83.7 per cent of those failures are Scottish-route notices, and the Scottish route's HMRC share is 45.7 per cent, so v1 depresses the level roughly uniformly across years: a level correction, not a trend correction. The Stage-0 ruling that mandated the v2 parser is vindicated.

B2, unparsed notices. v2 leaves one notice unparsed in 2024, one in 2025 and none elsewhere, so the Manski width from parser failure is at most 1.67 percentage points in any year.

B3, template-map stability inside the window. The Companies Court stratum is 125 of 125 HMRC with no exception in any year. Leave-one-year-out validation, refitting all nine stratum rates on four years and predicting the fifth, gives a maximum absolute error of 9.3 percentage points (2024), and every year's discrepancy is inside sampling noise (p = 0.41, 0.48, 0.15, 0.20, 0.43). The map does not drift inside the window.

B4, the map outside the window. It does not hold, and this bounds the paper's backfill ambitions. Applied to the 2016 frame, the map predicts 73.9 per cent against a labelled 76.7 (error -2.8 points); applied to the 2019 frame it predicts 16.9 against a labelled 24.1 (error -7.2 points), and inside that frame the Companies Court stratum is 2 of 4 HMRC rather than the in-window 125 of 125. Court headings are a period-specific proxy. Any backfill before 2022 needs its own labelled sample.

B5, sampling error alone. This is where the Stage-0 year profile went wrong, quantified in Table 2: mean absolute gap 6.1 points, maximum 9.1, against a minimum detectable year-on-year difference of 25.6 points at 60 notices per year.

B6, day clustering of the headline estimator. HMRC files in same-day batches, so the objection that destroyed the 2016 anchor is put to the estimator carrying the abstract. Resampling publication days with replacement within each year (2,000 replicates; the labelled notices span 51, 42, 44, 47 and 37 days across the five years) gives an overall interval of 49.4 to 52.5 per cent and a 2022-to-2025 rise of 30.5 to 31.9 points. The headline estimator is not day-clustered, because the strata that do the work are degenerate and the census template mix is measured on every notice rather than sampled.

#### Attack outcome: WEAKENED

The level and the direction survive every cut. The published magnitudes do not. Table 4 records what changed.

Table 4. The pre-specified attack: claims before and after.

| Claim | Stage 0 | After the attack |
|---|---|---|
| HMRC share of petitions | 48.2% | 50.6%; least favourable interval 44.6 - 55.9% |
| 2022 share | 23.3% | 27.2% |
| 2025 share | 66.1% | 58.2%, with 2026 flat on it at 58.3% |
| 2024 dip below 2023 | 14.3 pp | 0.7 pp, indistinguishable from zero |
| Rise 2022 to 2025 | +42.8 pp | +31.0 pp crude; +22.7 pp rebased after the CIGA taper; +17.1 pp on the joint least favourable cut (1.48x) |
| Is the 2025 level historically high | not asked | BLOCKED: the only pre-COVID data on disk is one HMRC bulk listing day |

Nothing here overturns the paper. The composition confound fails outright (A1, A5) and the firm-mix channel dissolves once the dissolved-firm selection is isolated (A4). What the attack does is halve the headline movement under the least favourable admissible cut and delete the two features of the Stage-0 profile that would have needed a story: the 2024 dip and the 2025 spike.

### 5.4 Full creditor-type composition

Table 5 reports the full composition, estimated on the year-stratified design with census year weights over the 298 parsed labelled notices.

Table 5. Petitioning-creditor composition, 2022-2026.

| Creditor type | Census-weighted share | 95% | Sample |
|---|---:|---|---:|
| HMRC | 50.2% | 44.6 - 55.9% | 142 of 298 |
| Trade, landlord, individual (residual) | 37.1% | 31.6 - 42.5% | 118 of 298 |
| Bank or lender | 4.5% | 1.5 - 7.5% | 14 of 298 |
| Local authority | 3.3% | 0.5 - 6.0% | 10 of 298 |
| Government other | 3.2% | 0.3 - 6.1% | 8 of 298 |
| Company, directors or officeholder | 1.8% | 0.0 - 4.2% | 6 of 298 |

The HMRC row is the E1 estimator of Table 1 (point 0.5025; the two tables round it differently). The number that matters for the credit-risk reading of the paper is the third row: banks and asset-based lenders present 4.5 per cent of winding-up petitions. The compulsory-liquidation label in UK corporate default data is overwhelmingly a tax-authority artefact, not a lender decision. The residual 37.1 per cent bucket mixes trade creditors, landlords, insurers and individuals; separating it needs a Companies House name match on the petitioner, which is not attempted on 298 notices, and it is stated here as an open measurement problem rather than a result.

### 5.5 Petition-to-order conversion (RQ4, restated)

The dismissal record forces a restatement of the conversion question before it is answered: only 4.1 per cent of petitions attract a Gazette dismissal notice (1,018 against 24,688), so the analysis measures order versus no observed order and cannot decompose the no-order branch into dismissed, withdrawn and paid.

On petitions published between 1 January 2022 and 30 June 2024 with outcomes observable to July 2026 (11,200 petitions in the window, 7,137 of them with a snippet company number), 66.7 per cent reach a Gazette winding-up order or an official compulsory-liquidation record, and 33.3 per cent reach neither. Petitioning is not a synonym for liquidation: a third of petitions produce no observed order, consistent with the petition operating partly as a collection device.

By creditor type, the answer is a null, and an instructive one. The numbered arm puts HMRC conversion at 65.6 per cent against 68.4 per cent for all other creditors (difference +2.8 percentage points, p = 0.015). The name-match arm, which needs no company number and therefore covers all 11,200 petitions, puts HMRC at 63.8 per cent against 61.5 (difference -2.3 points, p = 0.016). The two arms disagree in sign at almost identical p values, so the difference is an artefact of the matching key, not a finding, and the two figures are stated plainly as not distinguishable in any robust sense. The mechanism is selection: the feed snippet carries a company number for 98.4 per cent of Companies Court notices but 51.8 per cent of Business and Property Courts notices, 17.1 per cent of other High Court notices and 0.0 per cent of the Scottish submission form, and company-number availability is therefore correlated with creditor type. The MDE on the numbered arm is 3.21 percentage points, so a true difference larger than about 3 points would have been detected. A by-creditor conversion claim is not supported at this coverage and needs the full-text census.

### 5.6 Reconciliation against the official statistics

The census reconciles against the Insolvency Service's record-level compulsory liquidations over the 54 months from January 2022 to June 2026: monthly correlation r = 0.712, quarterly correlation r = 0.921, mean level ratio 0.920, and 97.2 per cent of the 13,348 distinct company numbers on Gazette winding-up orders appear in the official record. The monthly correlation is lower than the quarterly because Gazette publication date and official registration month differ by days to weeks; aggregation to quarters absorbs the offset. The Gazette orders record itself is complete: its year totals match the feed totals exactly.

### 5.7 The monthly enforcement series

The paper's operational product is a 55-month series of HMRC petition shares and implied HMRC petition counts, January 2022 to July 2026. Because the census template mix is observed for every notice, the series carries no month-level sampling error; its only uncertainty is the nine stratum rates common to all months. The series runs from 5.2 per cent in January 2022, with the CIGA taper still in force, to 66.9 per cent in January 2026, the maximum of the series.

The series also carries a clean seasonal signature of the enforcement calendar: the mean December share is 36.1 per cent against a mean January share of 48.0 per cent, a gap of 11.9 percentage points, consistent with HMRC not listing petitions over the Christmas court vacation and clearing the backlog in January. Any monthly reading of UK compulsory insolvency that does not adjust for this is reading an HMRC listing calendar, not a distress signal.

### 5.8 Minimum detectable effects for the stated nulls

Table 6. MDEs accompanying every null claimed above.

| Null | Observed | MDE |
|---|---:|---:|
| No change in HMRC share, 2023 to 2024 | -0.7 pp | 3.6 pp on census strata (25.7 pp on the n = 60 sample) |
| No change in HMRC share, 2025 to 2026 to date | +0.1 pp | 3.6 pp on census strata |
| No difference in conversion, HMRC v others | +2.8 pp or -2.3 pp by matching key | 3.21 pp |

The census-strata MDE is small because the template mix is measured on the whole census; the binding uncertainty is the nine stratum rates estimated on 298 notices, which is common to all years and largely differences out of year-on-year comparisons.

## 6 Discussion

### 6.1 What the census means for default labels

The composition result reframes what a UK compulsory-liquidation event measures. If banks and asset-based lenders present 4.5 per cent of petitions while a single tax authority presents about half, then the compulsory-liquidation flag in Gazette-derived default data is not primarily a lender's judgement that a loan has failed; it is predominantly the enforcement stance of HM Revenue and Customs, and that stance moved by tens of percentage points across sharply dated policy windows inside this paper's own observation period. Default labels built from this record are state-contingent: two firms in identical financial distress in January 2022 and January 2026 faced compulsory-liquidation hazards that differ for reasons unrelated to their balance sheets. Credit-risk models trained on Gazette-derived labels inherit the enforcement cycle, and time-pooled estimation across the CIGA boundary mixes label regimes. The monthly series in Section 5.7 is offered as the correction instrument: it prices the label's drift month by month, and its December-to-January swing of 11.9 percentage points warns against reading any single month of compulsory-liquidation counts as a distress signal.

### 6.2 Enforcement stance, not (necessarily) new distress

The decomposition in Section 5.3 shows that 87.4 per cent of the post-CIGA recovery in petition volume is one creditor, that non-HMRC petitioning moved by a factor of only 1.18, and that neither firm mix nor jurisdiction mix explains the rise. Consistent with the programme's rules, no causal claim is made: the policy windows are sharply dated and the series is presented as an event-time description of the enforcement calendar. But the accounting alone is informative for how the 2022 to 2025 compulsory-liquidation wave, the highest since 2012 on the official commentary [1], should be read. The wave's composition is dominated by the resumption of tax-authority enforcement following the moratorium documented in the CIGA evaluations [6, 7] and the tax-debt accumulation documented by the NAO and the Public Accounts Committee [8, 9]. Whether the level of enforcement is high by historical standards is a separate question, and this paper's answer is deliberately: blocked. The 2016 anchor is one bulk listing day (design effect 23.5) and the 2019 anchor (24.1 per cent, day-clustered interval 8.7 to 37.1) is a fortnight in one July. Neither supports "unprecedented", and neither supports "merely a recovery".

### 6.3 What the attack changed, and why it is reported this way

The paper's own Stage-0 estimates, published in its gate record, were wrong in ways the attack quantifies: three of five annual figures off by more than the acknowledged sampling error, a 2024 dip that does not exist, a 2025 spike overstated by 7.9 points, and a headline rise of +42.8 points that the least favourable admissible reading halves to +17.1. Reporting the attack prominently, with its WEAKENED verdict, is a deliberate feature of the design: the statistic was named before the attack was written, the attack menu was fixed before any attack number was computed, and the abstract quotes the least favourable cut. The practitioner numbers this paper corrects downward were produced without any of those constraints, which is precisely the argument for a reproducible census.

### 6.4 Limitations

Six limitations are stated without decoration. First, the binding limitation: the labelled fraction is 1.22 per cent of the census, so every creditor-type number is a survey estimate carried onto census counts, not a tabulation of 24,688 petitioner names. The estimator is sharp only because five of nine strata are degenerate; the two mixed strata carry 10.1 per cent of the census on 23 and 6 labelled notices respectively. Second, the Companies Court heading is a proxy for HMRC, validated at 125 of 125 inside the window and shown to fail outside it (errors of -2.8 and -7.2 points on the 2016 and 2019 frames); it must be revalidated on any period the census extends to. Third, the pre-COVID comparison is blocked, as detailed above. Fourth, company-number availability in the feed snippet (64.5 per cent overall, 0.0 to 99.6 per cent across templates) is correlated with creditor type, so every number-conditioned analysis, including the whole of the conversion analysis and the firm-covariate join, is selected on creditor type. Fifth, the dissolved-firm constraint bites with a time gradient (60.6 per cent register match for 2022 petitions against 94.7 per cent for 2026), contaminating any cross-year comparison that requires the register join; Section 5.3 documents the size of the contamination. Sixth, the no-order branch of the conversion analysis cannot be decomposed, because dismissal notices exist for only 4.1 per cent of petitions; whether a non-converting petition was dismissed, withdrawn or paid is unobservable in this record.

### 6.5 Validation agenda before submission

Three validation steps are named as pre-submission work rather than future research. The full-text fetch of all 24,688 notices costs 27.4 hours at the fair-use delay and would replace the survey estimator with a tabulation, removing the binding limitation entirely; a backfill census to 2010 (91,532 notices, roughly 101.7 hours) is viable on parseability but requires its own labelled samples per period, per attack B4. Second, FOI-derived official counts of HMRC petitions may exist for parts of the window; they should be sought and reconciled against the census as an external validation of the level. Third, the census should be reconciled against the Ministry of Justice's Civil Justice Statistics Quarterly petition counts for England and Wales [19], a second official series independent of the Insolvency Service reconciliation already performed.

## 7 Conclusion

This paper builds the first reproducible census of who initiates compulsory liquidation in the United Kingdom: 24,688 winding-up petitions over 55 months, with petitioning-creditor identity recovered through a validated, error-bounded two-layer design. HM Revenue and Customs presents 50.6 per cent of petitions (day-clustered 95 per cent interval 49.4 to 52.5); because the least favourable admissible interval spans one half, a majority is not claimed, and the circulating practitioner figure of about 60 per cent is rejected by every interval computed. Banks and lenders present 4.5 per cent. The HMRC share rose from 27.2 per cent in 2022 to a 58.2 per cent plateau in 2025, held in 2026; the least favourable admissible reading of that rise is +17.1 percentage points, a factor of 1.48, and 87.4 per cent of the post-moratorium recovery in petition volume is HMRC. Two thirds of petitions convert to an order; the remainder cannot be decomposed further on the public record. Whether the current enforcement level is historically unprecedented is explicitly unresolved on these data.

The census's meaning for financial stability and credit measurement is direct: the UK compulsory-liquidation default label is, in the current period, chiefly a record of one tax authority's enforcement calendar. Models, statistics and commentary that treat it as a market-driven default signal are measuring HMRC policy with noise. The monthly enforcement series constructed here is the instrument for correcting that reading, and completing the full-text census is the single step that would convert every estimate in this paper into arithmetic.

## References

[1] Insolvency Service, Company Insolvency Statistics, monthly releases and record-level data, Insolvency Service, London; December 2025 release commentary notes compulsory liquidations at their highest level since 2012 (gov.uk, accessed July 2026).

[2] Insolvency Act 1986, c. 45.

[3] Djankov, S., Hart, O., McLiesh, C. and Shleifer, A. (2008), Debt enforcement around the world, Journal of Political Economy 116(6), 1105-1150.

[4] The Gazette (The Stationery Office on behalf of The National Archives), insolvency notices data service, thegazette.co.uk/data, Open Government Licence v3.0, personal-data reuse excluded (accessed July 2026).

[5] Corporate Insolvency and Governance Act 2020, c. 12.

[6] Insolvency Service (2023), Post Implementation Review of the Corporate Insolvency and Governance Act 2020, 27 June 2023, Insolvency Service, London.

[7] Walton, P. and Jacobs, L. (2022), Evaluation of the Corporate Insolvency and Governance Act 2020: interim report (2022) and final evaluation report, University of Wolverhampton, published in the gov.uk CIGA evaluation reports collection.

[8] National Audit Office (2021), Managing tax debt through the pandemic, National Audit Office, London.

[9] House of Commons Committee of Public Accounts (2022), HMRC's management of tax debt, House of Commons, London.

[10] Tax Journal, report of a 46 per cent increase in HMRC winding-up petitions, taxjournal.com (practitioner news report, accessed July 2026).

[11] RPGCC, HMRC insolvencies up 600 per cent, rpgcc.co.uk (practitioner briefing, accessed July 2026).

[12] Company Rescue, practitioner guidance describing HMRC as presenting about 60 per cent of winding-up petitions, companyrescue.co.uk (accessed July 2026).

[13] Franks, J. and Sussman, O. (2005), Financial distress and bank restructuring of small to medium size UK companies, Review of Finance 9(1), 65-96.

[14] Armour, J., Hsu, A.W. and Walters, A. (2008), Corporate insolvency in the United Kingdom: the impact of the Enterprise Act 2002, European Company and Financial Law Review 5(2), 148-171.

[15] Hynes, R.M. and Walt, S.D. (2020), Revitalizing involuntary bankruptcy, Iowa Law Review 105(3), 1127.

[16] Dörr, J.O., Licht, G. and Murmann, S. (2022), Small firms and the COVID-19 insolvency gap, Small Business Economics 58(2), 887-917.

[17] Jacobson, T. and von Schedvin, E. (2015), Trade credit and the propagation of corporate failure: an empirical analysis, Econometrica 83(4), 1315-1371.

[18] CompanyDebt, Winding-Up Petition Tracker, monthly Gazette-derived counts of petitions, orders and dismissals, companydebt.com/data/winding-up-petition-tracker (accessed July 2026).

[19] Ministry of Justice, Civil Justice Statistics Quarterly, England and Wales, company winding-up petition counts, quarterly releases, gov.uk.

[20] Companies House, bulk register snapshot and free company data products, Companies House, Cardiff (accessed 2026).
