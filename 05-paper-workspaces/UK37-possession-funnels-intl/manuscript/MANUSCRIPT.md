# Same Courts, Same Market, Same Years: The Conduct-Regulation Perimeter and the Collapse of the Mortgage Possession Funnel
Target journal: Journal of Financial Stability (ladder: Journal of Banking and Finance, then Journal of Housing Economics)
Manuscript type: Full-length research article
Status: Rebuilt draft. Every reported figure is produced by a deterministic seeded pipeline on the open FCA and Bank of England Mortgage Lenders and Administrators Return and on the Freddie Mac Single-Family Loan-Level Dataset, and is frozen in the project results file. This version replaces a draft whose cross-country comparison did not survive adversarial certification. Section 4.7 and the accompanying response to reviewers record what was withdrawn and why.

Kieran Zhane
Independent Author
kieranzhane@gmail.com

## Abstract

A regulatory return that splits one country's mortgage book at the conduct-regulation perimeter offers something a cross-country comparison cannot: two books facing the same courts, the same housing market, the same interest rates and the same sixteen years, differing in whether the conduct sourcebook and, since 2023, the Mortgage Charter apply to them. We use that split to measure what conduct regulation does to the conversion of arrears into possession. Between 2009 and 2024 the FCA-regulated book's possession rate per arrears case fell 6.64-fold, from 169.78 to 25.58 per 1,000, while the non-regulated book's rate did not fall at all, moving from 93.85 to 108.53 per 1,000. The compression ratio, the regulated book's fall divided by the non-regulated book's, is 7.67 in 2024 with a 95 per cent Poisson bootstrap interval of 7.31 to 8.06, 6.45 in 2023 and 5.70 in 2025. Run on every year the return covers, it rises from 1.02 in 2010 to 7.67 in 2024, excludes 1 in fifteen of sixteen years and reaches the adversary's substantiality floor of 1.5 in twelve. The claim was certified under a separation-of-duties protocol in which the attack was registered blind, carried a numeric falsification condition, and was shown capable of returning a rejection on a constructed case before any real number was produced. It survives severity standardisation under three band schedules, a product-mix bound in which buy-to-let possessions run at three times the owner-occupier rate, a geographic reallocation of up to 15 per cent of regulated possessions into the non-regulated numerator, the securitised and unsecuritised instruments taken separately, and the 2016 move of the regulatory boundary, whose estimated break is larger in the regulated book than in the non-regulated one and therefore the wrong sign for the rival story. Over a candidate space of 6,720 definitional cells derived programmatically from the pipeline rather than listed by hand, the least-favourable cell still gives 1.65 in the registered comparison window; extended to the whole panel it does not, and we report where it fails. Two things this design cannot deliver are stated rather than implied: the level contrast between the two books does not survive the same definitional space, and a companion cross-country comparison was abandoned because three registered attacks overturned it.

## 1 Introduction

Two mortgage books sit inside one British regulatory return. One is lending regulated by the Financial Conduct Authority, to which the Mortgages and Home Finance conduct sourcebook applies and to which the 2023 Mortgage Charter was extended [2]. The other is residential lending outside that perimeter, mostly buy-to-let with a legacy specialist and second-charge tail, to which neither applies. They are reported quarterly on the same form, by the same firms, under the same accounting definitions, and they are enforced through the same county courts under the same statute. They have faced the same house-price path, the same base rate and the same two macroeconomic shocks. What separates them is a regulatory perimeter.

This paper measures what that perimeter does to the conversion of mortgage arrears into completed possession. The estimand is deliberately narrow. For each book we take the possession flow in a calendar year over the arrears stock in the same year, a period rate in the same units on both sides, and we ask how much that rate has fallen since 2009. The ratio of the two falls, which we call the compression ratio, is the paper's statistic. It is a difference in differences on rates, so anything that scales both books equally in a year, and anything that is fixed about either book across the window, drops out.

Why a ratio of two falls rather than a difference between two levels is worth settling at the outset, because the choice does most of the identification. A level comparison of the two books at one date asks whether a landlord book and an owner-occupier book dispossess at the same rate per arrears case, which they have no reason to do and which nothing in this design can adjudicate. A comparison of the two books' movements asks whether the two responded alike to fifteen years of shared shocks, which is a question the design can answer, because anything constant within a book across the window leaves the statistic untouched. Section 5.5 shows that this is not a rhetorical preference: the level contrast does not survive the definitional space and the ratio of movements does.

The answer is large and it moves in one direction. In 2009 both books were converting arrears into possession at high rates, the regulated book faster than the non-regulated one. By 2024 the regulated book's rate had fallen 6.64-fold while the non-regulated book's rate was 16 per cent higher than it had been. The compression ratio in 2024 is 7.67, with a 95 per cent interval of 7.31 to 8.06. Run on every year the return covers it rises steadily from parity in 2010, crosses the adversary's substantiality floor of 1.5 in 2014 and stays above it thereafter.

We are unusually explicit about how this claim was certified, because a previous version of this paper made a different claim that did not survive. That version compared England and Wales with Ireland at matched arrears severity. Under a separation-of-duties protocol, in which one agent writes the specification, a second writes the attacks blind and fixes a numeric falsification condition in advance, a third implements them without discretion and a fourth reads the number against the threshold, that comparison was overturned three independent ways: on stock saturation and duration composition, on definitional degrees of freedom, and on the ratio of between-country to within-country measurement dispersion. It is withdrawn in full, and Section 5.7 records the reason without restating any of its numbers. The within-country claim was tested by the same protocol, in the same run, by the same adversary, and survived every registered specification. That asymmetry, one arm dying and one arm living under an identical procedure, is the strongest evidence available that the surviving arm is not an artefact of the procedure.

Three features of the design carry the argument. The first is that everything except the perimeter is held fixed by construction rather than by covariate adjustment. There is no comparison of legal systems, no crosswalk between incompatible severity units, no assumption that two national statistical agencies count the same event. The two series are two rows of one table. The second is the length of the window. A single cross-section of two books is a statement about one year's mix; sixteen years of the same construction, spanning the post-crisis workout, the 2016 boundary move, the pandemic moratorium and the 2023 restart, is a statement about a trajectory. The third is that the least-favourable cut is computed over a candidate space derived by parsing the pipeline's own source rather than written out by hand, so the space cannot quietly omit the dimension that would have moved the answer.

The question matters beyond the United Kingdom. Financial-stability monitoring reads a stock of loans in deep arrears as latent loss waiting to crystallise, and supervisory guidance on non-performing loans is built on the premise that a given stock implies a broadly given flow of realised enforcement [15, 16, 17]. If the conversion rate from arrears to possession can fall by a factor of six inside one country, in one legal system, in fifteen years, while an adjacent book under the same law does not move, then the conversion rate is a regulatory variable rather than a market constant, and a stock read without knowing which side of a conduct perimeter it sits on is not informative about realised loss. The cross-country enforcement literature measures inputs, statutory route and procedure duration [11, 12, 13, 14], and the one official cross-country outcome exercise conditions on entry into enforcement rather than on borrower distress and rests on confidential returns [18]. This paper measures an output, conditional on arrears, on open data, with the perimeter resolved.

The contribution has to be stated against a close neighbour. A companion single-country study established that United Kingdom possession compression is a regulated-book phenomenon, with episode parity on the non-regulated book, across three episodes [1]. What is new here is the estimand and the certification: a compression ratio defined as a ratio of two book-specific falls, computed on every year the return covers rather than on three episodes, standardised for severity composition under three band schedules, bounded for product mix and for the jurisdictional scope of the return, and tested by a blind-registered attack with a numeric falsification condition and a positive control. The negative results are part of the contribution: the level contrast between the books does not survive the definitional space, and the cross-country extension could not be identified at all.

## 2 Related work and position

### 2.1 What is already known about the United Kingdom possession funnel

That arrears need not lead to possession in the United Kingdom is established. The companion study [1] documents the compression across three episodes and locates it inside the regulated book. Aron and Muellbauer model and forecast United Kingdom mortgage delinquency and foreclosure and show how far institutional and policy variables move the possession series relative to the arrears series [7]. Montebruno, Silva and Szumilo construct a court-level severity measure for England and Wales, the share of submitted claims that end in an order for possession in each county court's catchment, and estimate its effect on repossession risk and on housing demand [6]; theirs is a causal design on the court stage of the funnel, and it establishes that the courts themselves vary in a way that matters. This paper is not about the court stage. It holds the courts fixed by comparing two books that use the same courts, and asks what the conduct perimeter adds on top.

The crisis-era comparative literature on government responses to mortgage distress catalogues the policy instruments used and is the source of the standing hypothesis that forbearance policy, rather than the credit cycle, governs realised possession [8]. Household microdata work on who falls into arrears establishes that arrears incidence has determinants of its own [9]; this paper conditions on arrears throughout and therefore says nothing about incidence.

### 2.2 The cross-country enforcement literature, and why this paper is not part of it

The mortgage-specific cross-country literature measures legal design and procedure duration rather than realised outcome per unit of distress: foreclosure indices and typical procedure durations [11], the creditor-rights and debt-enforcement tradition behind them [12, 13], and the enforcement indicators of the Doing Business programme [14]. Stanga, Vlahu and de Haan relate mortgage arrears to macroprudential regulation, lender recourse and institutional quality across 26 countries, with the arrears stock ratio as the dependent variable [10]. Hypostat publishes arrears and repossession series country by country and states in its own front matter that national series are not comparable because of source-level methodological differences [19]. The European Banking Authority's benchmarking of national loan-enforcement frameworks is the official cross-country outcome exercise, collecting loan-by-loan data from more than 160 banks in 27 Member States and publishing per-country recovery rates and times to recovery [18]; it conditions on entry into enforcement rather than on arrears severity and rests on confidential supervisory data.

An earlier version of this paper attempted to add a realised-outcome measure to that literature by comparing England and Wales with Ireland at matched arrears severity. Section 5.7 reports why that attempt failed, and the failure is informative about the literature: the definitional spread available inside one country, under the published conventions of one statistical agency, turned out to exceed the spread between countries. That is a result about the identifiability of the cross-country design, and it is the reason this paper is a within-country paper.

### 2.3 The United States judicial and non-judicial contrast

The judicial requirement has been used as an instrument for the speed and volume of foreclosure [20], borrower-protection requirements are shown to lengthen the timeline without materially changing the eventual outcome for most borrowers [21], the crisis-era extension of timelines and the associated rise in foreclosure costs concentrated in judicial-review states are documented [22], and the judicial classification is established as a meaningful institutional split rather than a labelling convenience [23]. The state classification used here is that of Ghent and Kudlyak [24]. Goodman and Zhu survey what has been done to prevent foreclosures in the United States and what remains [25].

This paper uses the United States only as a contrast case, in Section 5.6, and reports it as explicitly weaker than the main arm. Its role is to separate two mechanisms. Judicial process is procedural friction with no conduct-regulation content, and if procedural friction moves the timing of dispossession without moving its eventual level, then a conduct perimeter that moves the level is doing something a court queue does not do. That is the only work the American arm does here, and its own certification result, reported in full, is that the timing contrast survives follow-up equalisation while the level contrast does not.

## 3 Data

Every series is open and was retrieved by direct download with no registration, login or paywall. Provenance is recorded in Table 1 and in full, with byte counts and sha256 digests, in the project data manifest.

Table 1. Data sources. All licences permit reuse. Coverage is the span used in this paper.

| role | source | licence | coverage |
|---|---|---|---|
| main arm | FCA and Bank of England, Mortgage Lenders and Administrators Return, tables 1.4, 1.6, 1.7 and 1.33 [3] | reuse with attribution | quarterly 2007Q1 to 2026Q1, 77 quarters; 2007Q1 to 2025Q4 used |
| secondary arm | Freddie Mac, Single-Family Loan-Level Dataset [5] | Freddie Mac terms of use (no row redistribution) | 107 origination quarters 1999Q1 to 2025Q3; 5,350,000 loans |

### 3.1 The return and its three sub-tables

The return publishes the residential mortgage book in three sub-tables: A, regulated residential lending to individuals; B, non-regulated residential lending to individuals; and C, the two together. Sub-table A plus sub-table B reconciles to sub-table C exactly for the arrears-case count, the possession flow and the loan-book count in all 77 quarters, with a maximum absolute difference of zero. Sub-table A is the book to which the conduct sourcebook and the Mortgage Charter apply; sub-table B is outside both [2].

Three fields are used. The count of accounts in arrears, which the return publishes as a single number and also as a distribution over five arrears-balance bands, where the band is the arrears balance expressed as a percentage of the outstanding loan balance: 1.5 to under 2.5 per cent, 2.5 to under 5, 5 to under 7.5, 7.5 to under 10, and 10 per cent or more. The count of properties taken into possession in the quarter, which includes voluntary possession and surrender. And the loan-book account count. The return also publishes possession sales in the quarter, which the paper uses as an alternative numerator, and the stock of properties in possession at quarter end, which distinguishes the two arrears-case conventions.

One construction fact governs the band series and is stated here because the previous draft got it wrong. The band rows are not published as counts. They are percentages of the loan book, and a band count is the percentage multiplied by the loan-book account count, which is why the panel carries fractional values. The reconstruction is at `code/v2/v2common.py:240`.

### 3.2 The jurisdiction label

The return is published on a United Kingdom basis. No England-and-Wales-only regulatory arrears and possession return exists. Scotland and Northern Ireland operate their own possession procedures and are inside the return's coverage. Because both books in the comparison carry the same jurisdictional mixture, a common scope error cancels in the compression ratio; what does not cancel is a differential one, if the two books have different Scottish and Northern Irish shares. Section 5.4 bounds that adversarially rather than assuming it away. Every table carrying a return figure is marked United Kingdom basis. An England-and-Wales-only series does exist for the court stage of the funnel [4], which is why the causal work on that stage can be jurisdictionally clean [6]; no equivalent exists for regulatory arrears and possession data, which is why this paper's tables carry the label they do.

### 3.3 What the two books contain, and how that changes

The two books are not fixed populations, and the paper's own attack is aimed at that. Two changes are measurable in the return itself.

The first is product mix. The buy-to-let share of balances rose from 0.3841 of the non-regulated book in 2009 to 0.9547 in 2025, while the regulated book's buy-to-let share fell from 0.0032 to 0.0013. The non-regulated book of 2025 is close to a pure landlord book; the non-regulated book of 2009 was not. Section 5.4 bounds what that can do to the compression ratio.

The second is the perimeter itself. On 21 March 2016 the United Kingdom implementation of the Mortgage Credit Directive brought second-charge lending inside the regulated perimeter and created a separate consumer buy-to-let regime, so accounts moved between the two books mid-window. Section 5.4 tests for a level break at that date in each book separately, and computes the compression ratio on a pre-boundary basis that uses no quarter from 2016Q2 onward.

A third change is visible and is not a confound but a finding. The non-regulated book's share of the combined arrears stock fell from 0.439 in 2009 to 0.218 in 2024 while its share of combined possessions rose from 0.302 to 0.542. The book that shrank as a share of distress grew as a share of realised enforcement.

### 3.4 The American sample

The Freddie panel is the 30-year fixed conventional book at 50,000 loans per origination quarter, so counts are sample-scaled and only probabilities and duration ratios travel. The secondary arm restricts to loans that ever reach 180 days past due, of which there are 181,514 with a severity-entry month, and to the 145,112 of those whose entry is at least 60 months before the panel end of September 2025.

## 4 Method

### 4.1 The estimand

For book $b$ in {regulated, non-regulated} and year $Y$, let $F_{b,Y}$ be the possession flow in the calendar year and $N_{b,Y}$ the arrears stock, and let

$$ R_{b,Y} \;=\; 1000 \times \frac{F_{b,Y}}{N_{b,Y}} , \qquad \mathrm{CF}_b(Y) \;=\; \frac{R_{b,2009}}{R_{b,Y}} , \qquad Q(Y) \;=\; \frac{\mathrm{CF}_{\mathrm{reg}}(Y)}{\mathrm{CF}_{\mathrm{non}}(Y)} . $$

$\mathrm{CF}_b(Y)$ is the factor by which book $b$'s possession rate per arrears case has fallen since the 2009 base year. $Q(Y)$ is the ratio of the two falls. $Q=1$ means the perimeter makes no difference to the trajectory; $Q>1$ means the regulated book compressed further.

The base year 2009 was fixed by the adversary in the attack register before any result was seen, and is not a choice this paper made after looking. It is the peak year of the regulated book's possession rate in the return, which is what makes a compression factor interpretable, and it precedes every policy change under discussion.

Two properties of $Q$ matter. It is a ratio of ratios, so any multiplicative factor common to both books in a year cancels, as does any factor fixed within a book across the window. And it is invariant to the reference distribution used in the severity standardisation of Section 4.4, exactly and by construction, because the reference enters the numerator and the denominator identically; the standardisation therefore turns on the assumed band schedule alone, and we report three.

### 4.2 Numerator, denominator and interval

The numerator is the four quarter-end values of the possession item summed over the calendar year (`code/12_within_perimeter.py:352`). The denominator is the mean over the quarters that the convention dimension names, which at the registered convention is the mean of the four quarter-end arrears stocks and not the fourth-quarter stock alone (`code/12_within_perimeter.py:356`). That distinction is stated here because the previous draft's headline used a fourth-quarter stock and the estimand certified by the adversary uses a four-quarter mean; the fourth-quarter convention is reported as one cell of the sensitivity grid.

Intervals are a Poisson bootstrap that redraws all eight inputs, both possession counts and both arrears stocks in both years, at their observed values, 2,000 draws, seed 0, reporting the 2.5th and 97.5th percentiles of the resulting $Q$ (`code/v2/a5_ew_perimeter.py:111`). Redrawing the denominator as well as the numerator is deliberately conservative: an arrears stock is not a sample and its sampling variance is arguably zero, so this interval is wider than a numerator-only interval would be.

These intervals are sampling-only. They do not quantify the definitional choices that set the denominator, which is what the candidate space of Section 4.5 exists to price, and on this design the definitional dimension is much the larger of the two.

### 4.3 Severity standardisation, and why it is not a direct standardisation

The obvious rival explanation is composition: the two books' arrears distributions could have diverged, so that the regulated book's falling possession rate reflects a shallower book rather than a different response to the same depth. Direct standardisation is the textbook fix and it is not computable here, because the return does not publish possessions by arrears band. Only the arrears stock is banded.

What is computable, and what the pipeline does, is a multiplicative composition adjustment under an assumed common band schedule. Let $w_{b,Y}$ be book $b$'s band-share vector in year $Y$, $s$ a non-negative vector of band-specific possession intensities common to both books, and $w^\star$ a reference distribution. Each book-year's rate is multiplied by $(w^\star \cdot s) / (w_{b,Y} \cdot s)$ (`code/12_within_perimeter.py:411`), which is the factor that would map its observed mix onto the reference mix if the schedule were true. Band shares are computed as the mean over the year's quarters of the quarterly shares (`code/12_within_perimeter.py:347`).

Three schedules are reported. The first is identified from the data under the register's own null that the two books share one schedule, by non-negative least squares of the aggregate rate on the five band shares across both books and all covered years, weighted by the square root of the possession count (`code/12_within_perimeter.py:372`). The second and third are fixed and assumption-led: a geometric schedule 1:2:4:8:16 across the five bands, and a schedule proportional to the band midpoints. Reporting three is not decoration. The fitted schedule turns out to be economically perverse, and we report that rather than repair it: on 38 book-years it loads 326.30 per 1,000 on the shallowest band, 47.19 on the next, and exactly zero on the three deepest. A schedule under which deep arrears never produce a possession is not credible as a description of the world; it is what the common-schedule null implies when forced onto data that do not satisfy it, and it is itself evidence against that null.

### 4.4 The registered attack, its falsification conditions and its positive control

The claim was certified under a protocol with four separated roles. A designer wrote the specification and saw no results. An adversary, who saw only the specification and the data dictionary and none of the analysis code or output, wrote the attack, fixed its computation, and fixed a numeric falsification condition before any analysis was run. An analyst implemented the attack exactly as registered, with no authority to alter the condition. An adjudicator, who wrote none of the above, compared the computed statistic against the registered threshold. The register is in the workspace and was not editable after registration.

The adversary's attack on this claim named three rival explanations, each sufficient on its own: product mix, because the non-regulated book is predominantly buy-to-let and a regulated-against-non-regulated contrast may be an owner-occupier-against-landlord contrast; the moving boundary of March 2016; and the geographic scope of the return, which is a United Kingdom book while the claim is about conduct regulation in England and Wales. The registered computation was: the base specification; severity standardisation to the 2009 regulated and the 2009 non-regulated band distributions; a product-mix bound under an equal-rate and a three-times-rate assumption for buy-to-let; a pre-boundary recomputation and a break test at 2016Q2; an adversarial geographic reallocation of a fraction $f$ of regulated possessions into the non-regulated numerator for $f$ in {0, 0.05, 0.10, 0.15}; and a repetition on the unsecuritised and securitised instruments.

The registered falsification conditions were numeric. The claim was to be recorded as overturned if the 95 per cent interval for $Q$ covered 1.0 in at least two of the three comparison years under the severity-standardised specification, or under the product-mix equal-rate specification, or at $f = 0.10$; or if the point estimate fell below 1.5 in at least two of the three years under severity standardisation; or if the 2016Q2 break in the non-regulated book's log possessions per arrears case exceeded 0.35 in absolute value while the regulated book's break was below 0.15. It was to be recorded as weakened if any of those held in exactly one of the three years, or if the securitised-only instrument differed from the pooled instrument by more than a factor of 2 in at least two years.

The protocol also requires that an attack be shown capable of failing before its result is admissible. The adversary specified the construction: a synthetic two-book quarterly panel from 2007Q1 to 2025Q4 in which the two books have identical true possession propensity conditional on band, so the true $Q$ is 1, and in which two confounds are imposed at known magnitude, the non-regulated book's deepest-band share falling from 0.40 in 2009 to 0.12 in 2024 and 20 per cent of its accounts reclassified into the regulated book at 2016Q2. Run unchanged on that panel, the attack returns overturned on both criteria: the severity-standardised interval covers 1.0 in all three comparison years, at 1.053, 1.001 and 0.938, and the 2016Q2 break in the non-regulated book is -0.711 while the regulated book's is +0.143. The unstandardised $Q$ on the constructed panel is 0.148 to 0.189, a factor of 5.3 to 6.8 from 1. The attack can therefore detect exactly the confound it was written to detect, at the magnitude at which it was written to detect it.

One registered secondary control did not behave as written, and it is reported rather than worked around. The adversary predicted that restricting both books to the deepest published band, where composition is largely removed by construction, would move $Q$ toward 1 by at least a quarter of the log distance. It moves it away from 1, and by a large margin. That is a failed prediction about the direction of the composition confound, not a failure of the claim, and Section 5.4 gives the numbers.

### 4.5 The candidate space, derived rather than listed

Where a least-favourable cut is reported, the protocol requires the candidate space to be enumerated programmatically from the dimensions the pipeline actually varies, discovered by inspecting the code rather than by writing them out, with the winning cut printed beside every reported number. The previous draft failed this: its space of 164 cuts was hand-written and omitted dimensions the pipeline varied.

The space is now derived by parsing the pipeline sources with Python's `ast` module (`code/12_within_perimeter.py:135`). Module-level constants, literal for-loop iterables, keyword arguments at call sites and function-argument defaults are read out of the source and become dimension levels. The eight dimensions and their provenance are in Table 2. The product excluding the year is 13,824 raw combinations; 6,720 are admissible once the product-mix dimension is restricted to the instrument on which the pipeline varies it and the reference distribution is dropped where no schedule is applied. With the sixteen comparison years the space is 107,520 cells. The script asserts a floor of 24 non-year cells and aborts otherwise.

Table 2. The candidate space, discovered from the pipeline sources. Levels are read off the code, not listed.

| dimension | levels | discovered from |
|---|---:|---|
| instrument | 3 | the default of `book_panel(sheet=)` plus the sheets in the step-6 loop: 1.7 pooled, 1.4 unsecuritised, 1.6 securitised |
| possession numerator | 2 | return items whose verified label names a possession flow: new possessions in quarter, possession sales in quarter |
| denominator base | 4 | the published arrears-case count, the sum of the five bands which excludes the in-possession line, the loan-book count, and the deepest band alone which the pipeline varies through a `deep_only` flag |
| denominator convention | 6 | the quarter list in the panel script: each of the four quarters, the four-quarter mean, the prior-year fourth quarter |
| severity schedule | 4 | none, the schedule fitted by non-negative least squares, and the two fixed schedules in the pipeline's schedule dictionary |
| reference distribution | 2 | the two standards passed to the compression routine, the 2009 regulated and 2009 non-regulated band distributions |
| geographic reallocation | 4 | the literal fractions in the step-5 loop: 0, 0.05, 0.10, 0.15 |
| product-mix multiplier | 3 | the multipliers passed at the step-3 call sites, 1 and 3, plus the unadjusted level |

### 4.6 Determinism and the Methods-to-code map

The pipeline is deterministic with a fixed seed of zero, the only stochastic elements being the seeded Poisson bootstraps. A second end-to-end run reproduced the results file byte-identically.

Every statistic named in this section carries the script and line that computes it, and a check script resolves each of the seventeen named statistics to exactly one line of source by regular expression, so the map cannot go stale silently (`code/14_methods_code_check.py`). Two entries in that map carry corrections, and both are in the secondary American arm. The previous draft's Methods said the American duration runs from the month a loan reaches 180 days past due; the code runs it from the shared builder's first-credit-event month, which is the earlier of that month and the first month carrying a credit-event zero-balance code (`_shared-credit-data/code/gse_freddie.py:495`). The window is corrected here. The previous draft's Methods named the 40th percentile of time to completion as an estimand; the code applies a data-adaptive rule that takes the highest of a candidate set of quantiles reached in both arms (`code/09_us_km.py:52`). This draft does not report that quantile at all, and records the rule rather than the realised value.

### 4.7 What changed from the previous draft

The cross-country comparison is withdrawn in full, with its supporting Irish funnel description and the composition bound that tested it; Section 5.7 gives the reason. The least-favourable cut is now computed over a derived rather than a listed space. The two Methods-to-code mismatches above are corrected. The American arm is retained only as a secondary contrast on timing, with its level contrast dropped. A repository-wide sweep, which harvests the withdrawn claims' distinctive numbers from the artefacts that computed them and greps every file in the workspace, reports the surviving instances by surface (`code/13_withdrawal_sweep.py`); the manuscript, the results file, the response to reviewers and the figure script are clean, and the one stale artefact is named in Section 6.4.

## 5 Results

### 5.1 The two books, 2007 to 2025

Table 3 gives the possession rate per 1,000 arrears cases for each book, every year the return covers, on the registered convention.

Table 3. Possessions per 1,000 arrears cases by book, return table 1.7, United Kingdom basis. Numerator is new possessions in the quarter summed over the calendar year; denominator is the mean of the four quarter-end arrears-case counts. The spread is the non-regulated rate over the regulated rate, with a Poisson bootstrap interval.

| year | regulated rate | possessions / arrears cases | non-regulated rate | possessions / arrears cases | spread |
|---|---:|---|---:|---|---:|
| 2007 | 145.54 | 14,502 / 99,644 | 77.79 | 13,407 / 172,346 | 0.535 |
| 2008 | 191.22 | 30,803 / 161,088 | 94.51 | 16,143 / 170,809 | 0.494 |
| 2009 | 169.78 | 36,978 / 217,797 | 93.85 | 15,985 / 170,320 | 0.553 |
| 2010 | 131.58 | 27,163 / 206,443 | 74.02 | 10,654 / 143,938 | 0.563 |
| 2011 | 139.67 | 27,098 / 194,019 | 80.01 | 10,625 / 132,791 | 0.573 |
| 2012 | 130.94 | 23,709 / 181,074 | 91.03 | 10,830 / 118,975 | 0.695 |
| 2013 | 115.42 | 20,173 / 174,783 | 84.16 | 9,142 / 108,630 | 0.729 |
| 2014 | 97.12 | 14,254 / 146,760 | 83.95 | 7,399 / 88,140 | 0.864 |
| 2015 | 56.28 | 7,077 / 125,754 | 52.49 | 4,050 / 77,151 | 0.933 |
| 2016 | 39.77 | 5,874 / 147,695 | 55.12 | 3,291 / 59,703 | 1.386 |
| 2017 | 36.46 | 5,156 / 141,418 | 62.07 | 3,297 / 53,116 | 1.702 |
| 2018 | 33.58 | 4,620 / 137,601 | 62.76 | 2,973 / 47,368 | 1.869 |
| 2019 | 39.64 | 5,271 / 132,964 | 80.66 | 3,555 / 44,073 | 2.035 |
| 2020 | 11.28 | 1,459 / 129,331 | 32.92 | 1,376 / 41,793 | 2.919 |
| 2021 | 10.53 | 1,309 / 124,260 | 35.04 | 1,321 / 37,703 | 3.326 |
| 2022 | 26.96 | 3,168 / 117,525 | 67.24 | 2,224 / 33,074 | 2.495 |
| 2023 | 21.80 | 2,946 / 135,139 | 77.77 | 2,901 / 37,302 | 3.568 |
| 2024 | 25.58 | 3,758 / 146,895 | 108.53 | 4,451 / 41,012 | 4.242 |
| 2025 | 36.39 | 4,940 / 135,746 | 114.59 | 4,478 / 39,077 | 3.149 |

The pattern is a divergence, not a standing gap, and the direction of the level contrast reverses inside the window. From 2007 to 2015 the regulated book converted arrears into possession faster than the non-regulated book, by roughly a factor of two at the start. The ordering reverses in 2016 and the gap then widens to 4.24-fold in 2024, with a bootstrap interval of 4.07 to 4.43. Reading the 2024 level gap on its own would say the perimeter has always mattered in one direction; the panel says it has mattered in both directions and that what changed is the trajectory.

Two facts about the composition of the two books belong beside this table. The non-regulated book's share of the combined arrears stock fell from 0.439 in 2009 to 0.218 in 2024, while its share of combined possessions rose from 0.302 to 0.542. And between 2009 and 2024 the non-regulated book's arrears stock fell by 76 per cent while the regulated book's fell by 33 per cent, so the smaller book is also the faster-shrinking one, which is why the paper works in rates throughout.

### 5.2 The compression ratio, every year the return covers

Table 4 gives the compression ratio against the 2009 base, with both books' compression factors beside it.

Table 4. The compression ratio $Q(Y)$ against the 2009 base, base specification. $\mathrm{CF}$ is the factor by which each book's possession rate per arrears case has fallen since 2009. Intervals are the registered Poisson bootstrap, 2,000 draws, seed 0.

| year | regulated compression factor | non-regulated compression factor | Q(Y) | 95 per cent interval |
|---|---:|---:|---:|---|
| 2010 | 1.290 | 1.268 | 1.018 | 0.985 to 1.049 |
| 2011 | 1.216 | 1.173 | 1.036 | 1.005 to 1.069 |
| 2012 | 1.297 | 1.031 | 1.258 | 1.219 to 1.297 |
| 2013 | 1.471 | 1.115 | 1.319 | 1.276 to 1.363 |
| 2014 | 1.748 | 1.118 | 1.564 | 1.511 to 1.621 |
| 2015 | 3.017 | 1.788 | 1.687 | 1.614 to 1.763 |
| 2016 | 4.269 | 1.703 | 2.507 | 2.387 to 2.630 |
| 2017 | 4.657 | 1.512 | 3.080 | 2.935 to 3.232 |
| 2018 | 5.057 | 1.495 | 3.382 | 3.215 to 3.559 |
| 2019 | 4.283 | 1.164 | 3.681 | 3.511 to 3.862 |
| 2020 | 15.050 | 2.851 | 5.280 | 4.884 to 5.741 |
| 2021 | 16.117 | 2.679 | 6.017 | 5.547 to 6.529 |
| 2022 | 6.298 | 1.396 | 4.513 | 4.240 to 4.788 |
| 2023 | 7.788 | 1.207 | 6.454 | 6.118 to 6.828 |
| 2024 | 6.637 | 0.865 | 7.674 | 7.313 to 8.059 |
| 2025 | 4.665 | 0.819 | 5.697 | 5.445 to 5.968 |

The ratio runs from 1.018 in 2010 to 7.674 in 2024, with a median of 3.231. Its interval excludes 1 in fifteen of the sixteen years, the exception being 2010, and it is at or above the adversary's substantiality floor of 1.5 in twelve. The series is close to monotone: it rises in thirteen of the fifteen year-on-year steps, and the two falls are 2022, when the post-moratorium restart hit the regulated book harder, and 2025.

The decomposition is more informative than the ratio. By 2024 the regulated book's possession rate per arrears case had fallen 6.64-fold since 2009. The non-regulated book's had not fallen: its compression factor is 0.865 in 2024 and 0.819 in 2025, meaning its 2025 rate is 22 per cent above its 2009 rate. The compression is not a shared national trend of which the regulated book got more. It is a trend in one book and its absence in the other.

The two shocks in the window are visible and they are informative. In 2020 and 2021 both books fell, so the compression ratio rises to 5.28 and 6.02 but from a common cause, and those two years are the least useful in the panel for separating regulation from a moratorium that applied across the market. The post-moratorium years are the useful ones: by 2023 to 2025 the non-regulated book had returned to and passed its 2009 rate while the regulated book had not, and the ratio in those three years, 6.45, 7.67 and 5.70, is measured against a non-regulated book that has fully restarted.

The trajectory has three visible phases, and the dates line up with policy rather than with the credit cycle, which we report as a reading of the timing and not as an estimate of an effect. From 2010 to 2013 the two books move together and the ratio sits between 1.018 and 1.319. The separation opens in 2014 and 2015, when the regulated book's rate falls by 42 per cent in a single year while the non-regulated book's falls by 37 per cent and then stalls, and it is in those two pre-boundary years that the ratio first clears the substantiality floor. From 2016 the regulated book's rate stays in the thirties per 1,000 while the non-regulated book's climbs back through the fifties, sixties and eighties, so the ratio doubles again without either book being in crisis. The 2020 and 2021 peaks are a common moratorium and carry the least information. The most informative years are the last three, in which the non-regulated book completes its return to and past its 2009 rate while the regulated book, under the Mortgage Charter from 2023, recovers only to a fifth of its 2009 rate.

### 5.3 The least-favourable cut over the derived candidate space

Table 5 gives the minimum of $Q$ over the 6,720 admissible cells in each year, with the winning cut printed beside it as the protocol requires.

Table 5. Least-favourable cut by year over the derived candidate space. Each row is the minimum of $Q(Y)$ over 6,720 definitional cells, with its own bootstrap interval, the median over cells, and the cell that produced the minimum. Cut fields are instrument, numerator item, denominator base, denominator convention, severity schedule, reference distribution, geographic fraction, product-mix multiplier.

| year | minimum Q | 95 per cent interval | median over cells | winning cut |
|---|---:|---|---:|---|
| 2010 | 0.633 | 0.601 to 0.667 | 1.122 | 1.6, 29, loan book, prior-year Q4, 1:2:4:8:16, reg 2009, 0.00, none |
| 2011 | 0.576 | 0.544 to 0.611 | 1.197 | 1.6, 29, bands only, Q3, 1:2:4:8:16, reg 2009, 0.00, none |
| 2012 | 0.693 | 0.639 to 0.750 | 1.407 | 1.6, 29, deepest band, Q4, 1:2:4:8:16, reg 2009, 0.00, none |
| 2013 | 0.591 | 0.542 to 0.645 | 1.530 | 1.6, 29, deepest band, Q3, 1:2:4:8:16, reg 2009, 0.00, none |
| 2014 | 0.630 | 0.573 to 0.694 | 1.745 | 1.6, 29, deepest band, Q1, 1:2:4:8:16, reg 2009, 0.00, none |
| 2015 | 0.401 | 0.360 to 0.448 | 1.928 | 1.6, 29, deepest band, Q4, 1:2:4:8:16, reg 2009, 0.00, none |
| 2016 | 0.297 | 0.262 to 0.339 | 2.988 | 1.6, 29, deepest band, prior-year Q4, 1:2:4:8:16, non-reg 2009, 0.00, none |
| 2017 | 0.694 | 0.617 to 0.774 | 3.912 | 1.6, 29, loan book, Q4, fitted, reg 2009, 0.00, none |
| 2018 | 0.576 | 0.513 to 0.647 | 4.340 | 1.6, 29, loan book, Q2, fitted, reg 2009, 0.00, none |
| 2019 | 0.973 | 0.888 to 1.066 | 4.741 | 1.6, 29, loan book, Q4, fitted, reg 2009, 0.15, none |
| 2020 | 1.046 | 0.889 to 1.239 | 6.370 | 1.6, 29, loan book, Q2, fitted, reg 2009, 0.15, none |
| 2021 | 1.224 | 1.051 to 1.422 | 8.076 | 1.6, 29, loan book, Q4, fitted, reg 2009, 0.15, none |
| 2022 | 1.392 | 1.239 to 1.573 | 5.973 | 1.6, 29, loan book, Q2, fitted, non-reg 2009, 0.15, none |
| 2023 | 1.650 | 1.544 to 1.760 | 8.149 | 1.7, 30, arrears cases, Q4, fitted, reg 2009, 0.15, three times |
| 2024 | 2.512 | 2.363 to 2.661 | 10.090 | 1.7, 30, arrears cases, Q4, fitted, reg 2009, 0.15, three times |
| 2025 | 1.647 | 1.526 to 1.797 | 8.699 | 1.6, 29, arrears cases, Q2, fitted, non-reg 2009, 0.15, none |

The result has a sharp boundary and we state the claim at that boundary rather than at a flattering scope. In the three comparison years the adversary registered, 2023 to 2025, the least-favourable cell of 6,720 gives 1.65, 2.51 and 1.65, every interval excludes 1, and every one of the 6,720 cells in each of those years is at or above 1.5. In those years the claim does not depend on any definitional choice this pipeline can make. Extended to the whole sixteen-year panel it does depend on them: the minimum falls below 1.5 in thirteen years and below 1.0 in ten, and the least-favourable cell over everything is 0.297, in 2016, on the securitised instrument with the deepest arrears band as the denominator, the prior-year fourth quarter as the convention and the geometric severity schedule.

Two things should be said about that. The first is that the winning cuts before 2019 are dominated by two levers used together: the securitised-only instrument, which is a small and volatile book, and the deepest-band denominator, which in the mid-decade years is a small slice of a shrinking book. The second is that we make no attempt to exclude those cells. They are published definitions applied to published data, and the honest report of a least-favourable rule is the number it returns, not the number it returns after the inconvenient cells have been removed.

### 5.4 The registered specification battery

Table 6 gives the registered specifications for the three comparison years, each with the cut that produced it.

Table 6. The registered specification battery. All cells use the 2009 base year, the pooled instrument and the four-quarter mean convention unless the row names otherwise. Intervals are the registered Poisson bootstrap.

| specification | 2023 | 2024 | 2025 |
|---|---|---|---|
| base | 6.454 (6.118 to 6.828) | 7.674 (7.313 to 8.059) | 5.697 (5.445 to 5.968) |
| severity standardised, fitted schedule, 2009 regulated reference | 4.281 (4.058 to 4.529) | 5.600 (5.336 to 5.880) | 4.148 (3.965 to 4.346) |
| severity standardised, fitted schedule, 2009 non-regulated reference | 4.281 (4.058 to 4.529) | 5.600 (5.336 to 5.880) | 4.148 (3.965 to 4.346) |
| severity standardised, geometric 1:2:4:8:16 | 12.960 (12.286 to 13.711) | 14.654 (13.963 to 15.388) | 10.836 (10.358 to 11.352) |
| severity standardised, band midpoints | 10.226 (9.695 to 10.818) | 11.672 (11.122 to 12.257) | 8.648 (8.266 to 9.060) |
| product mix, buy-to-let rate equal to owner-occupier | 6.454 (6.118 to 6.828) | 7.674 (7.313 to 8.059) | 5.697 (5.445 to 5.968) |
| product mix, buy-to-let rate three times owner-occupier | 3.957 (3.751 to 4.186) | 4.673 (4.453 to 4.907) | 3.450 (3.298 to 3.614) |
| geographic reallocation, 5 per cent | 6.078 (5.751 to 6.451) | 7.169 (6.836 to 7.551) | 5.388 (5.143 to 5.659) |
| geographic reallocation, 10 per cent | 5.774 (5.462 to 6.100) | 6.759 (6.441 to 7.107) | 5.137 (4.917 to 5.371) |
| geographic reallocation, 15 per cent | 5.521 (5.212 to 5.859) | 6.419 (6.117 to 6.743) | 4.929 (4.707 to 5.165) |
| possession sales as numerator | 5.060 (4.731 to 5.390) | 6.613 (6.229 to 7.038) | 5.872 (5.551 to 6.211) |
| whole loan book as denominator | 6.249 (5.930 to 6.603) | 8.028 (7.669 to 8.432) | 6.603 (6.313 to 6.901) |
| arrears cases excluding in-possession | 6.831 (6.470 to 7.228) | 8.340 (7.948 to 8.769) | 6.361 (6.072 to 6.660) |
| deepest arrears band only | 34.168 (32.177 to 36.459) | 39.440 (37.270 to 41.760) | 29.524 (28.052 to 31.099) |
| unsecuritised instrument, table 1.4 | 5.737 (5.326 to 6.168) | 6.432 (6.043 to 6.849) | 6.879 (6.495 to 7.293) |
| securitised instrument, table 1.6 | 8.147 (7.356 to 9.020) | 9.759 (8.996 to 10.635) | 3.994 (3.683 to 4.328) |
| fourth-quarter denominator | 5.561 (5.272 to 5.891) | 7.267 (6.919 to 7.642) | 5.428 (5.185 to 5.679) |

Read against the registered falsification conditions, none is triggered. The interval covers 1.0 in none of the three years under any specification named in the conditions. The point estimate falls below 1.5 in none of the three years under severity standardisation, its minimum there being 4.148. The securitised instrument differs from the pooled instrument by factors of 1.262, 1.272 and 1.426, inside the registered factor of 2.

Four of these rows deserve comment.

Severity standardisation lowers the ratio under the fitted schedule and raises it under both fixed schedules. The direction depends entirely on the schedule, which is what one would expect when the schedule is not identified by the data, and the fitted one is perverse in the way Section 4.3 describes. The honest reading is that the most favourable-to-the-null schedule available removes 27 per cent of the 2024 ratio and leaves the rest, and that any schedule rising with arrears depth moves the ratio the other way.

The product-mix bound is the tightest of the registered adjustments and it does not break the claim. Assuming buy-to-let possessions run at three times the owner-occupier rate, which is a strong assumption in the direction of the rival explanation, the 2024 ratio falls from 7.67 to 4.67 and its interval still excludes 1 by a wide margin. The equal-rate assumption leaves the ratio unchanged by construction, because the adjustment is multiplicative and cancels.

The geographic bound is mild. Moving 15 per cent of the regulated book's possessions into the non-regulated numerator, standing in for an unobservable and entirely one-sided Scottish and Northern Irish scope mismatch, takes the 2024 ratio from 7.67 to 6.42.

The deepest-band restriction is the registered secondary control, and it fails in the direction that makes the composition explanation less rather than more plausible. Restricting both books to accounts at least 10 per cent in arrears, where composition is largely removed by construction, moves $Q$ from 6.45, 7.67 and 5.70 to 34.17, 39.44 and 29.52. The adversary predicted that this restriction would move $Q$ toward 1 by at least a quarter of the log distance; it moves it away by 89, 80 and 95 per cent of that distance. We report the failed prediction as a failed prediction.

The two securitisation instruments agree in 2023 and 2024 and part company in 2025, at 6.879 on the unsecuritised book against 3.994 on the securitised one. That is inside the adversary's tolerance and it is not a threat to the claim, but it is worth naming, because it is the one place in the battery where the instrument choice moves the answer by more than a third. The securitised book is small and its non-regulated half is the smallest cell in the whole design, so a single year's issuance or redemption can move it; the same instrument shows the only statistically insignificant boundary break in Table A3. We report the securitised instrument throughout rather than dropping it, and we would not build a claim on 2025 alone.

The 2016 boundary move is the rival explanation the adversary rated most likely to be decisive, and it is the wrong sign. Fitting a level break at 2016Q2 in log possessions per arrears case against a linear quarterly trend gives a break of -0.978, with a 95 per cent interval of -1.447 to -0.508, in the regulated book, and -0.487, with an interval of -0.836 to -0.138, in the non-regulated book. The registered condition required the non-regulated break to exceed 0.35 while the regulated break stayed below 0.15; instead the regulated break is twice the non-regulated one. The unsecuritised instrument gives -0.978 against -0.593 and the securitised instrument -1.084 against -0.131. Whatever the boundary move did, it did not manufacture the divergence by moving accounts.

Two further pieces of evidence point the same way. The compression ratio computed on a pre-boundary basis, comparing 2009 with 2014 and 2015 and using no quarter from 2016Q2 onward, is 1.564 with an interval of 1.511 to 1.621 and 1.687 with an interval of 1.614 to 1.763. Both are above the substantiality floor and both exclude 1, so the divergence was already open before the boundary moved. And the buy-to-let share of the non-regulated book was already 0.7584 in 2016, so most of the product-mix shift the boundary is blamed for had happened before it.

### 5.5 What the level contrast does not survive

The compression ratio survives the definitional space in the registered window. The level contrast does not, and the difference between them is the reason the paper is built on the ratio.

Applying the same least-favourable rule to the level spread, the non-regulated book's possession rate divided by the regulated book's in the same year, over the same 6,720 cells, the minimum is below 1.0 in every one of the sixteen years. In 2024 the 4.24-fold level spread of Table 3 can be pushed to 0.961, with an interval of 0.910 to 1.015, by taking possession sales rather than new possessions as the numerator, the prior-year fourth quarter as the convention, the fitted severity schedule, and the assumption that buy-to-let possessions run at three times the owner-occupier rate. In 2010 it can be pushed to 0.034.

The mechanism is not mysterious. The level spread is a comparison of two books at one date, so any adjustment that reweights the books relative to one another moves it directly, and the two most aggressive adjustments in the space, the deepest-band denominator and the three-times buy-to-let multiplier, both work in that direction and compound. The compression ratio is a ratio of ratios, so an adjustment that is stable within a book across the window cancels out of it, and only an adjustment that changes differently in the two books over time can move it.

We therefore do not claim that the non-regulated book dispossesses more than the regulated book per arrears case. We claim that its conversion of arrears into possession did not fall while the regulated book's fell by a factor of six or seven, and that this is what survives.

### 5.6 A secondary contrast: procedural friction without conduct regulation

The main arm shows a perimeter that changes a level trajectory. A natural objection is that any friction between arrears and sale would do the same, so that nothing specifically regulatory has been identified. The United States judicial and non-judicial split is the cleanest available test of that objection, because judicial process is procedural friction with no conduct-regulation content, and it is reported here as a secondary and explicitly weaker arm.

The registered attack on this arm targeted differential censoring, portfolio exit and the classification of five contested states. Its finding, adjudicated mechanically against numeric thresholds, was that the arm is weakened. We report the weakening and then use only what survived it.

What survived is the timing contrast. On loans that reach the severity threshold at least 60 months before the panel end, so that both groups have equal follow-up, the ratio of the judicial to the non-judicial median months from entry to forced sale is between 1.33 and 2.25 in every entry year from 2000 to 2019, and falls below the registered threshold of 1.25 only in the 2020 entry cohort, one of 22 years, under all four assignments of the contested states. The pooled ratio is 1.727. Leaving out each of the thirteen states contributing more than 5 per cent of severity entries in either class moves it by at most 10.5 per cent, for Florida. A permutation control that reassigns the judicial labels across states 1,000 times places the observed ratio outside the null interval of 0.750 to 1.417 with a permutation p-value of 0.000.

What did not survive is the level contrast, and it is dropped. The sign of the judicial minus non-judicial difference in the probability of forced sale within 60 months of entry flips between the two competing-risk extremes in five to six of 22 entry years depending on the classification, its absolute value exceeds 10 percentage points in seven to nine of them, and the pooled difference of -9.66 points lies inside the permutation null interval of -10.45 to +11.62 with a p-value of 0.083. A contrast that a random relabelling of states reproduces is not evidence, and no level statement is made from this arm.

The contrast with the main arm is therefore between a friction that moves timing and a perimeter that moves the level trajectory. That is suggestive rather than decisive, for three reasons we state rather than bury. The two arms are different estimands, a period rate ratio on one side and a cohort duration ratio on the other, so no number crosses between them. The American arm is inferred at the loan level while judicial status varies at the state level, so its intervals are narrower than the design supports. And the arm is a weakened one by its own registered adjudication.

### 5.7 What could not be identified

An earlier version of this paper compared England and Wales with Ireland on a matched-severity basis. That comparison is withdrawn in full and none of its numbers is restated here. The reason is worth recording, because it is a result about the design rather than about the two countries.

Three registered attacks were run against it and all three returned overturned. The first replaced the stock denominator with an entry-flow denominator constructed identically in each country and recomputed the comparison on entry cohorts; the ratio the stock-based construction produced did not survive, falling below the registered threshold in three quarters of the covered entry years, and the flow-matched ratio inverting relative to the stock-based one in six of the sixteen years. The second enumerated the published definitional choices available on both sides, the severity crosswalk cell, the numerator scope, the instrument and the denominator base, and found that the minimum over that grid fell below the registered substantiality threshold in fifteen of sixteen years and reversed the ordering of the two countries, at counts too large to be noise, in fourteen. The third compared between-country dispersion with the dispersion produced inside each country by defensible measurement choices alone, and found the between-country signal smaller than the within-country measurement noise in all fifteen covered years, with a permutation test showing the observed between-country signal smaller than under random reassignment of the country labels.

The reading we take is not that the two countries enforce alike. It is that on published aggregates, with incompatible severity units bridged by a crosswalk, the comparison is not identified: the instrument noise exceeds the institutional signal. Ireland appears in this paper only in this paragraph and for this reason.

## 6 Discussion

### 6.1 What a perimeter can do

The central number is not the compression ratio but its decomposition. Between 2009 and 2024 one book's conversion of arrears into possession fell by a factor of 6.64 and the adjacent book's did not fall at all. Both books were enforced through the same courts, under the same possession statute, against the same housing market, over the same fifteen years, by an overlapping set of firms filing one return. The difference between them is which conduct rules apply.

That does not identify a causal effect, and we do not claim one. Conduct regulation is not randomly assigned to books, and the two books differ in ways the return does not report. What the design does do is exhaust the usual alternatives. A macroeconomic explanation would have to act on one book and not the other in the same year. A judicial-capacity explanation would have to act on one book and not the other in the same courts. A composition explanation has to survive standardisation under three band schedules, a product-mix bound at three times the owner-occupier possession rate, and the deepest-band restriction, which moves the ratio the wrong way for it. A boundary explanation has to survive a break test that puts the larger break in the wrong book and a pre-boundary recomputation that finds the divergence already open. What remains after those is a perimeter.

The mechanism this is consistent with is not exotic. The conduct sourcebook constrains when a regulated lender may commence possession proceedings and requires forbearance to be considered first; the Mortgage Charter, extended to the regulated book in 2023, added a minimum period before repossession [2]. A lender outside that perimeter faces no such constraint and, as Table 3 shows, has behaved accordingly, returning to and passing its 2009 conversion rate while the regulated book has recovered only a third of the way back.

### 6.2 What this means for reading an arrears stock

Supervisory practice reads a stock of loans in arrears as latent loss awaiting crystallisation, and non-performing-loan guidance is built on that premise [15, 16, 17]. The result here says the crystallisation rate is a regulatory variable of the first order. A given arrears stock in the regulated book in 2024 converted to possession at a seventh of the rate the same stock would have converted at in 2009; the same stock in the adjacent non-regulated book converted at slightly more than its 2009 rate. Aggregating the two, as the return's pooled sub-table invites, produces a conversion rate that is a weighted average of two very different regimes with weights that themselves moved sharply over the window, the non-regulated share of arrears falling by half while its share of possessions nearly doubled.

The practical implication is narrow and testable. A monitor holding an arrears stock and wanting a possession forecast needs the perimeter split, not a national average, and needs a recent conversion rate rather than a historical one, because the regulated book's rate moved by a factor of six inside fifteen years. Translating this into a balance-sheet loss quantity would need assumptions about collateral value paths and discount rates that this paper's open-data discipline does not support, and is not attempted.

### 6.3 What the certification procedure showed

Two features of the procedure did work that a conventional robustness section would not have done, and both are worth transferring.

The first is the positive control on the attack. Requiring that the attack be run unchanged on a constructed case where the claim is false by construction, and shown to return a rejection there, is what licenses reading its non-rejection on the real data as informative. On the constructed panel the attack returns overturned on both registered criteria. Without that, a composition test that fails to reject is indistinguishable from a composition test that cannot reject.

The second is deriving the candidate space from the code. The hand-written space in the previous draft had 164 cuts and omitted, among others, the possession-sales numerator, the loan-book denominator and the severity schedule. The derived space has 6,720 non-year cells, and the cells that produce the least-favourable value in the pre-2019 years use precisely the dimensions the hand-written space omitted. A least-favourable cut over a space chosen by the author is not a least-favourable cut.

The procedure also produced a negative result that a conventional treatment would have suppressed. Under an identical protocol, in the same run, by the same adversary, the cross-country arm of this project was overturned three ways while the within-country arm survived every registered specification. We report both. A protocol that never kills anything is not a protocol.

### 6.4 What would change the reading

The reading offered here makes predictions that later vintages of the same return will test without any further data collection, which is unusual enough in this literature to be worth stating.

If the divergence is conduct regulation, the regulated book's rate should stay well below its 2009 level for as long as the sourcebook and the Charter stand, and the compression ratio should be roughly flat or drifting up as the non-regulated book normalises. If the divergence is instead a composition drift that this paper has failed to standardise away, the ratio should keep rising mechanically as the non-regulated book completes its conversion into a pure landlord book, and it should keep rising fastest in the years when the buy-to-let share moves fastest. Those two are separable: the buy-to-let share is published quarterly and has already risen from 0.3841 to 0.9547, so most of the available drift has happened, and the ratio's steepest years, 2016 to 2019 and 2023 to 2024, are not the years of fastest share movement.

A third possibility is that the regulated book's compression is a deferral rather than a reduction, in which case the regulated possession rate should rise sharply as forbearance cohorts exhaust. The 2022 and 2025 rises are consistent with the beginning of that, and they are the only two years in the panel in which the regulated rate rose while the ratio fell. One further year of the return will separate a partial normalisation from a full one, and we would treat a return of the regulated rate to within a factor of two of its 2009 level as a serious problem for the reading given here.

### 6.5 What the paper does not claim

The comparison is descriptive and no causal identification of conduct regulation's effect is claimed. The dates named against the panel, the 2016 boundary move, the pandemic moratorium and the 2023 Mortgage Charter, are a reading of the timing and not an estimate of an effect.

The level contrast between the two books is not claimed, for the reason given in Section 5.5: it does not survive the same definitional space that the compression ratio survives. The 4.24-fold level spread in 2024 is reported as a base-specification fact, not as a finding.

The claim holds at an explicit scope. In the three comparison years the adversary registered, the least-favourable cell of the derived space gives 1.65 or above; over the full sixteen-year panel it does not, and Table 5 shows exactly where and by how much it fails. Readers who want a claim about the early 2010s will not find one here.

The return is a United Kingdom book and the conduct perimeter it splits is a United Kingdom perimeter, so the Scottish and Northern Irish component is inside the measurement. Section 5.4 bounds a one-sided version of that mismatch and does not eliminate it. The severity standardisation is not a direct standardisation, because the return does not publish possessions by band, and its fitted schedule is perverse. The buy-to-let share used in the product-mix bound is a share of balances, not of arrears cases, which the return does not publish. The American arm is a sample, its judicial status varies at a level coarser than its inference, and it is a weakened arm by its own adjudication.

Two housekeeping disclosures. Five of the twenty-five references below could not be independently confirmed against a primary source in the accompanying reference audit, where they are marked rather than silently corrected, and the March 2016 boundary instrument is stated from the return's own structure and the conduct sourcebook rather than from an independently verified citation. And one artefact in the project repository, a Word rendering of the previous draft, has deliberately not been regenerated at this revision and still carries the withdrawn cross-country claim; the withdrawal sweep names it, and it should not be circulated.

## 7 Conclusion

One regulatory return splits a national mortgage book at the conduct-regulation perimeter and reports both halves quarterly on the same form, under the same definitions, enforced through the same courts. Between 2009 and 2024 the regulated half's conversion of arrears into completed possession fell 6.64-fold, from 169.78 to 25.58 per 1,000 arrears cases. The non-regulated half's did not fall: it ran at 93.85 per 1,000 in 2009 and 108.53 in 2024. The ratio of the two falls is 7.67 in 2024, with a 95 per cent interval of 7.31 to 8.06, and run on every year the return covers it rises from 1.02 in 2010 to 7.67 in 2024, excluding 1 in fifteen of sixteen years.

The claim was tested by an attack registered blind, with numeric falsification conditions fixed in advance and a positive control demonstrating that the attack could reject a claim of this kind at the magnitude in question. It survives severity standardisation under three band schedules, a product-mix bound at three times the buy-to-let possession rate, a geographic reallocation of up to 15 per cent of regulated possessions, both securitisation instruments taken separately, and the 2016 boundary move, whose estimated break is larger in the regulated book than in the non-regulated one. Over 6,720 definitional cells derived by parsing the pipeline's own source, the least-favourable cell in the registered comparison window still gives 1.65.

Two limits are part of the result. The level contrast between the books does not survive that same space and is not claimed. And a cross-country version of this design, tested by the same adversary in the same run, was overturned three independent ways, because the definitional spread available inside one country exceeded the spread between countries. The within-country design works for the reason the cross-country one failed: it holds the instrument fixed and varies only the perimeter.

## References

[1] Zhane, K. (2026). Arrears Without Possessions: The UK Mortgage Forbearance Wedge Is Confined to the Regulatory Perimeter. Companion working paper (UK-16), PhD-by-publication programme. Working paper.

[2] Financial Conduct Authority. Mortgages and Home Finance: Conduct of Business sourcebook (MCOB), FCA Handbook, chapter 13 (arrears, payment shortfalls and repossessions); and HM Treasury, the Financial Conduct Authority and participating lenders (2023). Mortgage Charter. GOV.UK, June 2023. The Mortgage Charter is a separate voluntary agreement published alongside, not inside, the FCA Handbook.

[3] Financial Conduct Authority and Bank of England (2026). Mortgage Lenders and Administrators Return (MLAR) statistics, tables 1.4, 1.6, 1.7 and 1.33. United Kingdom, regulated and non-regulated book, quarterly 2007Q1 to 2026Q1. https://www.fca.org.uk/data/mortgage-lending-statistics

[4] Ministry of Justice (2026). Mortgage and landlord possession statistics, England and Wales. GOV.UK, annual and quarterly to 2026Q1. Open Government Licence v3. https://www.gov.uk/government/collections/mortgage-and-landlord-possession-statistics

[5] Freddie Mac (2026). Single-Family Loan-Level Dataset. freddiemac.com, standard 30-year fixed sample, origination quarters 1999Q1 to 2025Q3. https://www.freddiemac.com/research/datasets/sf-loanlevel-dataset

[6] Montebruno, P., Silva, O., and Szumilo, N. (2025). Judge Dread: Court severity, repossession risk and demand in mortgage and housing markets. The Economic Journal, 135(669), 1677-1710. DOI 10.1093/ej/ueaf006.

[7] Aron, J., and Muellbauer, J. (2016). Modelling and forecasting mortgage delinquency and foreclosure in the UK. Journal of Urban Economics, 94, 32-53. DOI 10.1016/j.jue.2016.03.005.

[8] Scanlon, K., Lunde, J., and Whitehead, C. (2011). Responding to the housing and financial crises: mortgage lending, mortgage products and government policies. International Journal of Housing Policy, 11(1), 23-49. DOI 10.1080/14616718.2011.548585.

[9] Gerlach-Kristen, P., and Lyons, S. (2018). Determinants of mortgage arrears in Europe: evidence from household microdata. International Journal of Housing Policy, 18(4), 545-567. DOI 10.1080/19491247.2017.1357398.

[10] Stanga, I., Vlahu, R., and de Haan, J. (2020). Mortgage arrears, regulation and institutions: Cross-country evidence. Journal of Banking and Finance, 118, 105889. DOI 10.1016/j.jbankfin.2020.105889.

[11] van Hoenselaar, F., Cournede, B., De Pace, F., and Ziemann, V. (2021). Mortgage finance across OECD countries. OECD Economics Department Working Papers No. 1693, OECD Publishing, Paris. DOI 10.1787/f97d7fe0-en.

[12] Djankov, S., McLiesh, C., and Shleifer, A. (2007). Private credit in 129 countries. Journal of Financial Economics, 84(2), 299-329. DOI 10.1016/j.jfineco.2006.03.004.

[13] Djankov, S., Hart, O., McLiesh, C., and Shleifer, A. (2008). Debt Enforcement around the World. Journal of Political Economy, 116(6), 1105-1149. DOI 10.1086/595015.

[14] World Bank (2020). Doing Business 2020: Comparing Business Regulation in 190 Economies. Enforcing Contracts and Resolving Insolvency indicators. World Bank, Washington DC.

[15] European Central Bank (2017). Guidance to banks on non-performing loans. ECB Banking Supervision, Frankfurt, March 2017.

[16] European Systemic Risk Board (2019). Macroprudential approaches to non-performing loans. European Systemic Risk Board, Frankfurt, January 2019. Marked unverified in the accompanying reference audit.

[17] Aiyar, S., Bergthaler, W., Garrido, J. M., Ilyina, A., Jobst, A., Kang, K., Kovtun, D., Liu, Y., Monaghan, D., and Moretti, M. (2015). A Strategy for Resolving Europe's Problem Loans. IMF Staff Discussion Note SDN/15/19, International Monetary Fund, Washington DC. Marked unverified in the accompanying reference audit.

[18] European Banking Authority (2020). Report on the benchmarking of national loan enforcement frameworks, response to the European Commission Call for Advice. EBA, Paris, 18 November 2020. Marked unverified in the accompanying reference audit.

[19] European Mortgage Federation (2025). Hypostat 2025: A Review of Europe's Mortgage and Housing Markets. EMF-ECBC, Brussels. Marked unverified in the accompanying reference audit.

[20] Mian, A., Sufi, A., and Trebbi, F. (2015). Foreclosures, House Prices, and the Real Economy. The Journal of Finance, 70(6), 2587-2634. DOI 10.1111/jofi.12310.

[21] Gerardi, K., Lambie-Hanson, L., and Willen, P. S. (2013). Do borrower rights improve borrower outcomes? Evidence from the foreclosure process. Journal of Urban Economics, 73(1), 1-17. DOI 10.1016/j.jue.2012.06.003.

[22] Cordell, L., Geng, L., Goodman, L. S., and Yang, L. (2015). The Cost of Foreclosure Delay. Real Estate Economics, 43(4), 916-956. DOI 10.1111/1540-6229.12107.

[23] Demiroglu, C., Dudley, E., and James, C. M. (2014). State Foreclosure Laws and the Incidence of Mortgage Default. Journal of Law and Economics, 57(1), 225-280. DOI 10.1086/674868.

[24] Ghent, A. C., and Kudlyak, M. (2011). Recourse and Residential Mortgage Default: Evidence from US States. The Review of Financial Studies, 24(9), 3139-3186. DOI 10.1093/rfs/hhr055.

[25] Goodman, L., and Zhu, J. (2024). Preventing Foreclosures: What Has Been Done? What Is to Come? Urban Institute, Washington DC, July 2024. Marked unverified in the accompanying reference audit.

## Appendix

### Appendix A. Supplementary tables

Table A1. The fitted common band schedule, return table 1.7, registered convention. Non-negative least squares of the aggregate possession rate on the five band shares, both books, 38 book-years, weighted by the square root of the possession count. Reported rather than repaired: a schedule loading nothing on the three deepest bands is not credible, and is evidence against the common-schedule null the standardisation assumes.

| band, arrears as a share of balance | fitted intensity, possessions per 1,000 arrears cases per year |
|---|---:|
| 1.5 to under 2.5 per cent | 326.30 |
| 2.5 to under 5 per cent | 47.19 |
| 5 to under 7.5 per cent | 0.00 |
| 7.5 to under 10 per cent | 0.00 |
| 10 per cent or more | 0.00 |

Table A2. Buy-to-let share of balances by book, return table 1.33. The component rows in the balances block are percentages of the book and only the total row carries the amount, so the share is the component row divided by 100 (regulated item 16, non-regulated item 13).

| year | regulated | non-regulated |
|---|---:|---:|
| 2009 | 0.0032 | 0.3841 |
| 2016 | 0.0025 | 0.7584 |
| 2023 | 0.0017 | 0.9379 |
| 2024 | 0.0014 | 0.9471 |
| 2025 | 0.0013 | 0.9547 |

Table A3. Level break at 2016Q2 in log possessions per arrears case, by book and instrument, against a linear quarterly trend, 77 quarters. The registered condition required the non-regulated break to exceed 0.35 in absolute value while the regulated break stayed below 0.15.

| instrument | regulated | non-regulated |
|---|---|---|
| 1.7, both | -0.978 (-1.447 to -0.508) | -0.487 (-0.836 to -0.138) |
| 1.4, unsecuritised | -0.978 (-1.467 to -0.489) | -0.593 (-0.929 to -0.258) |
| 1.6, securitised | -1.084 (-1.526 to -0.641) | -0.131 (-0.586 to +0.325) |

Table A4. Non-regulated shares of the combined book, registered convention.

| year | share of combined arrears cases | share of combined possessions |
|---|---:|---:|
| 2009 | 0.439 | 0.302 |
| 2016 | 0.288 | 0.359 |
| 2020 | 0.244 | 0.485 |
| 2024 | 0.218 | 0.542 |
| 2025 | 0.224 | 0.475 |

Table A5. Least-favourable level spread, non-regulated over regulated possession rate, over the same 6,720 cells. The minimum is below 1 in every year, which is why the paper's claim is the compression ratio and not the level.

| year | minimum spread | 95 per cent interval |
|---|---:|---|
| 2010 | 0.034 | 0.033 to 0.035 |
| 2011 | 0.039 | 0.038 to 0.040 |
| 2012 | 0.048 | 0.047 to 0.050 |
| 2013 | 0.050 | 0.049 to 0.052 |
| 2014 | 0.058 | 0.056 to 0.060 |
| 2015 | 0.048 | 0.044 to 0.053 |
| 2016 | 0.038 | 0.034 to 0.042 |
| 2017 | 0.354 | 0.339 to 0.371 |
| 2018 | 0.351 | 0.334 to 0.368 |
| 2019 | 0.473 | 0.452 to 0.495 |
| 2020 | 0.602 | 0.569 to 0.635 |
| 2021 | 0.818 | 0.755 to 0.882 |
| 2022 | 0.602 | 0.561 to 0.645 |
| 2023 | 0.744 | 0.699 to 0.789 |
| 2024 | 0.961 | 0.910 to 1.015 |
| 2025 | 0.954 | 0.905 to 1.003 |

Table A6. The compression ratio under all six denominator conventions, return table 1.7, numerator item 29. The registered convention is the mean of the four quarters; the fourth-quarter convention is the one the previous draft used.

| denominator convention | 2023 | 2024 | 2025 |
|---|---|---|---|
| first quarter | 7.471 (7.082 to 7.895) | 8.249 (7.865 to 8.673) | 6.076 (5.797 to 6.359) |
| second quarter | 7.064 (6.694 to 7.472) | 7.825 (7.462 to 8.219) | 5.769 (5.515 to 6.037) |
| third quarter | 5.987 (5.678 to 6.340) | 7.347 (7.017 to 7.732) | 5.508 (5.260 to 5.770) |
| fourth quarter | 5.561 (5.272 to 5.891) | 7.267 (6.919 to 7.642) | 5.428 (5.185 to 5.679) |
| mean of the four quarters | 6.454 (6.118 to 6.828) | 7.674 (7.313 to 8.059) | 5.697 (5.445 to 5.968) |
| prior-year fourth quarter | 7.892 (7.473 to 8.341) | 8.696 (8.288 to 9.143) | 7.231 (6.901 to 7.569) |

### Appendix B. Reproduction and archival

The main arm runs as one deterministic script with a fixed seed of zero (`code/12_within_perimeter.py`), which discovers the candidate space from the pipeline sources, builds the two-book panel from the return, computes the level panel, the compression-ratio panel, the least-favourable cut and the registered specification battery, and writes a single machine-readable results file. Two audit scripts run beside it: the repository-wide withdrawal sweep (`code/13_withdrawal_sweep.py`), which harvests the withdrawn claims' distinctive numbers from the artefacts that computed them and reports every surviving instance by surface, and the Methods-to-code check (`code/14_methods_code_check.py`), which resolves every statistic named in Section 4 to exactly one line of source. The figure is generated from the results file by `code/9v_visual_abstract.py`. The registered attack, its positive control and the adjudication are in the workspace attack register and run log.

The only stochastic elements are the seeded Poisson bootstraps, drawn from a generator seeded at zero and consumed in a fixed order; a second end-to-end run reproduced the results file byte-identically. The environment version and the sha256 digests of every raw input are recorded in the project data manifest. Every source is open, with one licence caveat: the Freddie Mac Single-Family Loan-Level Dataset may not be redistributed row by row under its terms of use, so the secondary arm is reproduced by the reader's own licensed pull of that dataset against the origination-quarter and field list documented in the manifest.

### Appendix C. Construction of the two-book series from the return

So that the paper is self-contained, the two series are read directly from the return in three sub-tables, A regulated, B non-regulated and C the two together, with A plus B reconciling to C exactly for the arrears-case count, the possession flow and the loan-book count in all 77 quarters, at a maximum absolute difference of zero.

The possession numerator is the four-quarter sum of new possessions in the quarter, which includes voluntary possession and surrender: 36,978 on the regulated book and 15,985 on the non-regulated book in 2009, 3,758 and 4,451 in 2024. Possession sales in the quarter is the alternative numerator in the candidate space.

The arrears denominator is the published arrears-case count, averaged over the four quarter-end stocks: 217,797 and 170,320 in 2009, 146,895 and 41,012 in 2024. That published count is the sum of the severity bands including the in-possession line, so the excluding-in-possession convention reconstructs the denominator from the five arrears bands alone. Those band counts are not published as counts: the band rows are percentages of the loan book and the counts are reconstructed as the percentage multiplied by the loan-book account count, which is why the panel carries fractional denominators. The loan-book account count and the deepest band alone are the remaining two denominator bases in the candidate space.

No definitional splice is required within the window used here. The return's arrears bands are on a single basis throughout 2007Q1 to 2026Q1, and the 2026Q1 vintage is partial and enters no reported cell.
