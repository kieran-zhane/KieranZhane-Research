# The Price of a Fresh Start: Abolishing a GBP90 Fee and the Take-Up of Statutory Debt Relief in England and Wales
Target journal: Journal of Banking and Finance (ladder: Journal of Financial Stability, Fiscal Studies)
Manuscript type: Full-length research article
Status: Draft for submission. Every reported figure is produced by a deterministic seeded pipeline on open Insolvency Service and Ministry of Housing, Communities and Local Government data and is frozen in the project results file.

Kieran Zhane
Independent Author
kieranzhane@gmail.com

## Abstract

On 6 April 2024 England and Wales abolished the GBP90 administration fee for a debt relief order, the statutory route for debtors with negligible assets and no surplus income. We measure the effect on orders made with a quasi-Poisson interrupted time series on monthly official counts, fitted on pre-treatment months only. In the twelve months from abolition there were 9,091 excess orders (95 per cent interval 7,409 to 10,864), 24.7 per cent above the counterfactual (19.2 to 31.0 per cent), or 758 orders a month. The pre-specified attack, that orders were already growing 30.9 per cent a year, weakened the estimate substantially. Across eleven one-at-a-time perturbations of the primary specification, nine counterfactual fit windows and three trend orders, the excess ranges from 2,605 to 11,896 orders. The least favourable is a fifteen-month fit window at 6.0 per cent with an interval of -5,270 to +9,084 that cannot reject zero; the least favourable that survives an out-of-sample sign diagnostic is a cubic trend on the primary window at 6,421 orders, 16.3 per cent, with a lower bound of 408. That diagnostic, which deletes a counterfactual whose forward projection implies a price cut to zero reduced take-up, is reported as a post hoc device and not as a filter: it correlates with the estimate it screens at a Spearman of 0.98, so it can only ever delete low estimates. Three of six placebo reforms have intervals excluding zero, the largest at 11.5 per cent, and netting off announcement-month deferral leaves 8,491. Substitution cannot be priced: net of modelled offsets from own-petition bankruptcy and individual voluntary arrangements the debtor-initiated excess is 1,161 orders (-7,986 to +9,942) and the net-entry share is 12.8 per cent with an interval of -89.1 to +111.1 per cent, against a minimum detectable IVA offset of 9,628. Twenty-seven months on the excess is still 804 orders a month. The same estimator applied to the published individual-insolvency total gives an excess of 1,786 orders (-7,355 to +10,434), 11.4 per cent of the 15,611-order published rise, and an overstatement factor of 1.13 whose interval of 0.68 to 2.98 spans one, so no detectable distortion of the official distress series survives. This is take-up and incidence measurement, not welfare estimation.

## 1 Introduction

A debt relief order is the cheapest formal route out of unpayable consumer debt in England and Wales. It is designed for debtors with low debts, negligible assets and no surplus income, is administered by the Insolvency Service, and can only be applied for through an approved intermediary working at an authorised body, in practice a debt advice charity. Until 6 April 2024 the applicant had to pay a GBP90 administration fee, non-refundable, payable in full and in advance, to a population defined by statute as having no surplus income out of which to pay it. That fee was abolished on 6 April 2024, following an announcement on 6 March 2024. On 28 June 2024, with two working days of that month remaining, the debt ceiling rose from GBP30,000 to GBP50,000 and the exempt vehicle value from GBP2,000 to GBP4,000. Three earlier reforms sit inside the same series: a widening of the eligibility criteria in June 2021, the introduction of DRO hubs in February 2023, and the Financial Conduct Authority's ban on debt-packager referral fees, in force from 2 October 2023, which rewired the acquisition funnel for the fee-charging alternative, the individual voluntary arrangement. The dates and the substance of the DRO reforms are taken from the Insolvency Service's own monthly statistical release and its accompanying notes [1].

The abolition is close to an ideal price experiment on the demand for statutory debt relief. The price moved from GBP90 to zero, on a single date, nationally, for a population whose defining characteristic is that it has no money. The outcome is published monthly, at national and local-authority level, by instrument, back to the instrument's introduction in April 2009. The question this paper answers is narrow and quantitative: how many more debt relief orders were made because the fee went, how confident can anyone be in that number after the obvious confounds have been given their best shot, and how much of the surge is new entry into statutory debt relief rather than movement between instruments.

The answer to the first question is 9,091 extra orders in the twelve months from April 2024, with a 95 per cent interval of 7,409 to 10,864, which is 24.7 per cent above a counterfactual fitted on pre-treatment months only, or 758 extra orders a month. The raw twelve-month change was larger, from 32,902 to 45,925 orders, an increase of 13,023 or 39.6 per cent; the model attributes 3,932 of that increase to pre-existing trend and seasonal structure and 9,091 to the reform.

The answer to the second question is the substance of the paper, and it is not a clean one. The confound most likely to destroy this estimate is that debt relief orders were already growing very fast: calendar-year totals ran 24,221 in 2022, 31,717 in 2023, a rise of 30.9 per cent, and 43,249 in 2024, a rise of 36.4 per cent. A reform-year growth rate of 36.4 per cent against a prior-year rate of 30.9 per cent is not, on its face, a treatment effect. We attacked the estimate with a nine-specification sweep of the counterfactual fit window before writing any defence of it, and, after adversarial review, with a second dimension the original sweep held fixed: the order of the trend. The sweep weakened the estimate. Across the nine fit windows the point excess ranges from 2,605 to 11,896 orders, and the shortest window, fitted to the fifteen months to March 2024 alone, gives 6.0 per cent with a 95 per cent interval of -5,270 to +9,084 orders and cannot reject zero. On the primary ninety-six-month window, replacing the linear trend by a quadratic gives 7,687 orders and by a cubic 6,421, with a lower bound of 408, so the trend order moves the answer by nearly as much as the window does. Across all eleven one-at-a-time perturbations the range is 2,605 to 11,896.

An earlier version of this paper rested its defence on a falsifiability rule applied to the counterfactuals themselves: a counterfactual is discarded if projecting it beyond the evaluation window implies that abolishing a price reduced take-up. The two fit windows that weakened the estimate are exactly the two that fail that test, projecting 61,326 and 69,715 orders for a fifteen-month window in which 59,941 orders actually occurred. We now report that rule as a post hoc diagnostic and no longer use it to define the headline envelope, for a reason set out in Section 4.4: across the specifications it screens, its statistic correlates with the estimate itself at a Spearman of 0.983 and a Pearson of 0.996, so by construction it can only ever delete specifications whose counterfactual is steep and whose estimate is low, and it can never delete one that under-projects. Six placebo reforms run in April of pre-treatment years give a mean of 1.4 per cent and a standard deviation of 7.4, with a largest placebo of 11.5 per cent, and three of the six have intervals that exclude zero, so the true estimate of 24.7 per cent should be read as roughly 13 percentage points of clear space rather than 24.7, on machinery whose realised two-sided false-positive rate on this series is three in six at a nominal 5 per cent level.

The answer to the third question is that we cannot give one, and reporting that is a deliberate part of the paper. The statistic originally named to carry this abstract was the net-entry share of the surge, the fraction of the excess orders that is genuinely new entry into statutory debt relief rather than switching out of own-petition bankruptcy or an individual voluntary arrangement. It was computed before anything else and it does not survive its own standard error. The point estimate is 12.8 per cent with a 95 per cent interval from -89.1 to +111.1 per cent. The cause is measurable: the monthly IVA registration series carries a Pearson dispersion of 147.9 and its twelve-month excess has an interval 19,377 orders wide, more than twice the entire DRO excess it is supposed to offset, with a minimum detectable offset of 9,628 orders against a DRO excess of 9,091. All substitution and no substitution are observationally equivalent on this margin. Net of the modelled offsets the debtor-initiated excess is 1,161 orders with an interval of -7,986 to +9,942, which is not distinguishable from zero in either direction. That quantity is reported in Section 5.1, in Section 5.11 and in Section 6.2, and the reader should carry it wherever the gross count appears, because it is the economically meaningful one and because a reader entitled to the gross number is entitled to know that the net number is not identified on published data. The cross-section of 294 local authorities, which has far more power and differences out the national trend, delivers a one-sided bound rather than a share: the reform-year slope of the change in IVAs on the change in DROs is +0.202 with a 95 per cent interval of +0.076 to +0.328, which excludes one-for-one substitution by an enormous margin and indeed excludes any negative slope at all, but the placebo-year slope is -0.200, so the cross-sectional relationship is not stable enough from year to year to price the margin.

An official evaluation of the same reform now exists and must be engaged directly rather than distinguished away. The Insolvency Service's post-implementation review of the DRO criteria changes runs quasi-Poisson interrupted time series on the same publisher's data and reports that removal of the fee is associated with a significant increase of 78 per cent, with a 95 per cent interval of 38 to 131 per cent, on daily DRO applications between 22 January and 23 June 2024 [2]. The Regulatory Policy Committee rated the review fit for purpose while recording that it has no control group and rests on the assumption that pre-intervention trends would have continued [3]. Two things follow. First, this paper's claim cannot be first-mover status on the proposition that a fee gates debt relief; that proposition is now owned twice over, by the official review on this instrument and by Antill, Jenke and Kluender on United States Chapter 7 filing fees [4]. Second, reconciling 78 per cent with 24.7 per cent is not a threat to this paper but its methodological centre, and Section 5.6 is devoted to it. The two estimates are measured on different outcome units, applications on application date against orders made, over different windows, an eleven-week pre-period against a ninety-six-month fit, and with different treatments of seasonality, trend, working days and the announcement-month deferral that this paper measures at 600 orders, or 18.8 per cent of March 2024. The review's forward-looking figure of 34,496 orders attributable to the fee removal is 78 per cent of a 44,226 volume forecast, not a realised excess; our realised excess is 9,091 over twelve months and 21,707 over twenty-seven.

What this paper contributes, stated so that it survives contact with the incumbents, is six things. First, a realised twelve-month excess count with an interval, and a two-dimensional counterfactual-specification sweep, over fit window and trend order, that reports what the estimate does under every cut rather than only under the favourable ones. Second, persistence: twenty-seven months after the reform the excess is still 804 orders a month and 25.8 per cent, so this is a permanent level shift and not a cleared queue. Third, a clean separation of the fee from the June 2024 eligibility expansion in the correct direction: in the joint dated-step model the fee step is +29.7 per cent with an interval of +24.2 to +35.5 while the ceiling step is -4.1 per cent with an interval of -8.2 to +0.2, and the three-month fee-only window gives 897 extra orders a month against a pooled twelve-month figure of 758. Fourth, a three-comparator rejection of a common distress shock, of which the best is Breathing Space, a statutory debt-respite gateway that was free before and after the reform and is entered through the same regulated adviser who initiates a DRO: it ran flat at a ratio of 0.997 with an interval of 0.987 to 1.006 while DROs ran at 1.396, giving a difference-in-differences of 1.401 with an interval of 1.377 to 1.425 against a minimum detectable ratio of 1.024. Fifth, honest non-identification of the net-entry share, reported with the minimum detectable effect that killed it rather than repaired or quietly dropped. Sixth, a measurement-validity result that is a null and is reported as one: the composition of the published England and Wales individual insolvency series moved sharply across the reform, but its total did not, and the same estimator applied to the published total gives an excess of 1,786 orders with an interval of -7,355 to +10,434, which is 11.4 per cent of the 15,611-order published rise and implies an overstatement factor of 1.13 whose interval of 0.68 to 2.98 spans one. An earlier version of this paper claimed that 58 per cent of the published rise was the fee and that the official series overstated distress by a factor of about 2.4; that claim treated the gross DRO excess as fully additive to the published total, is not supported by the estimator applied to the total itself, and is withdrawn.

We are careful about what is not claimed. This is an incidence and take-up measurement, not a welfare evaluation. We do not estimate the value to a debtor of obtaining an order, we do not estimate creditor losses, and we take no position on whether the reform was good policy. We cannot speak to informal debt arrangements, which appear in no official series, so net entry here means net of the two statutory alternatives only. We cannot speak to provider-level IVA outcomes, because firm-level termination rates are not published in the current edition of the provider statistics. And this is a national policy change with no untreated England and Wales comparison group, so every estimate rests on a modelled counterfactual, which is why twenty-seven of them are reported and none is suppressed.

## 2 Related work and position

### 2.1 The official evaluation, and why it does not close the question

The nearest neighbour is not an academic paper. The Insolvency Service's post-implementation review of the DRO criteria changes, carried as a United Kingdom impact assessment, uses the same data owner, the same instrument and the same estimator family as this paper [2]. It runs quasi-Poisson interrupted time series on DRO application monitoring data and reports the fee effect directly: removal of the GBP90 fee is associated with a significant increase of 78 per cent, interval 38 to 131 per cent, on daily applications over 22 January to 23 June 2024, with no post-intervention trend change. It reports the 2021 criteria change at +27 per cent on weekly data from 1 July 2020 to 30 June 2022, and the June 2024 criteria change at +9 per cent with an interval of -16 to +43 per cent, not significant, over 8 April to 18 September 2024. It runs a previously-eligible-cases-only counterfactual interrupted time series, at -15 per cent and not significant. It runs quasi-Poisson interrupted time series on DRO-eligible debtor bankruptcies, at -32 per cent with an interval of 18 to 44 per cent for the 2021 change and +17 per cent and not significant for the 2024 change, and segmented ARIMA(2,0,0) and quasi-Poisson models on IVA approvals, both null. It reports bunching histograms at the debt and vehicle limits as a moral-hazard test and DRO rates per 10,000 for ten English and Welsh regions from 2021 to 2024, descriptively.

That is a serious piece of work and it occupies the same instrument, the same estimator family, the same substitution question and the same geographic question as this paper. Four things it does not do leave the question open. It does not estimate a realised excess count: its figure of 34,496 orders as a result of the fee removal is forward-looking value-for-money arithmetic, 78 per cent applied to a 44,226 volume forecast, and the review states explicitly that evaluating the fee removal is out of scope and that its interrupted time series was run only to understand the influence of external factors. It does not sweep the counterfactual specification, and its own specification sits at the extreme short-window end of the sweep reported in Section 5.4, where we show the estimate becomes unstable. It reports its substitution nulls without stating power, so a reader cannot tell whether the null IVA result is evidence of no substitution or evidence of no precision; this paper reports a minimum detectable IVA offset of 9,628 orders against a DRO excess of 9,091 and concludes the latter. And it has no comparator that is untreated by the reform, which is the criticism the Regulatory Policy Committee makes in its own opinion on the review: no control group, and reliance on the assumption that pre-intervention trends would have continued [3]. The Breathing Space, Scotland and Northern Ireland comparators of Section 5.5 exist precisely to answer that criticism. So does the two-dimensional specification sweep of Section 5.4, although, as Section 4.4 sets out, the sweep answers it by showing how much the estimate moves with the counterfactual rather than by removing the dependence.

### 2.2 The price of access to debt relief

The closest causal estimate of a fee gating debt relief anywhere is Antill, Jenke and Kluender [4]. Using administrative data from a free Chapter 7 filing service covering 18,055 debtors who completed bankruptcy paperwork between September 2021 and May 2025, of whom 11,390 fall in the regression-discontinuity sample, they exploit the 150 per cent Federal Poverty Level threshold for fee-waiver eligibility. The first stage is an increase of 89.1 percentage points in waiver applications below the threshold; the instrumented second stage is an increase of 7.8 percentage points, about 14 per cent, in the probability of filing when the USD 338 fee is waived, and the marginal filer discharges USD 46,971 of debt. The paper is paired with a preregistered randomised experiment correcting misperceptions about bankruptcy. A later version circulating in June 2026 is reported in secondary summaries as giving 11.3 percentage points, or 22 per cent; we were unable to read that version directly and therefore cite only the 7.8 percentage point figure from the version we read, and we do not rely on the larger number anywhere.

The design differences with this paper are the point of both. Their estimate is micro-level and internally very clean, identified off a sharp eligibility threshold within a selected sample of people already deep in the application funnel. Ours is aggregate and rests on a modelled counterfactual, but it is measured on the universe of orders made, it prices a national abolition rather than a means-tested waiver, it has a substitution margin across three statutory instruments, it has geography, and it has an implication for the official statistics that a micro design cannot produce. The two answers are complements: a 14 per cent increase in filing probability from waiving a USD 338 fee in the United States and a 24.7 per cent increase in orders from abolishing a GBP90 fee in England and Wales are the same phenomenon measured at different points of the funnel and on different populations.

The prior literature established the proposition indirectly. Gross, Notowidigdo and Wang exploit the randomised timing of the 2001 and 2008 United States tax rebates and find bankruptcy filings rose roughly 2 per cent and 7 per cent respectively, inferring that legal fees bind on liquidity-constrained households [5]. Gross, Kluender, Liu, Notowidigdo and Wang run the mirror-image price experiment on the 2005 bankruptcy reform, which raised the mean monetary cost of filing from USD 868 to USD 1,309 for Chapter 7 and from USD 2,260 to USD 2,861 for Chapter 13, largely through a 38 per cent median rise in attorney fees: filings fell, the probability that an uninsured hospitalisation was followed by bankruptcy relief fell about 70 per cent, and a one-percentage-point fall in filing risk cut credit card interest rates by 70 to 90 basis points [6]. Indarte supplies the mechanism the size of our estimate requires: filing is roughly five times more responsive to cash-on-hand than to the generosity of relief, and 83 per cent of the filing response to dischargeable debt is a liquidity effect rather than moral hazard [7]. If filing decisions are dominated by liquidity rather than by the value of discharge, a GBP90 cash cost imposed on a population with no surplus income can plausibly move a quarter of the caseload, which is what we find.

### 2.3 Ordeals, targeting and who is screened out

The distributional arm of this paper speaks to the ordeal literature. Deshpande and Li show that application costs in United States disability programmes screen out applicants who are poorer, less educated and more severely disabled [8]; Finkelstein and Notowidigdo, in an experiment on SNAP, find that information and assistance interventions raise take-up most among those least likely to enrol and that the marginal enrollee brought in by reducing the burden is needier than the average [9]. Both concern ordeals of time, information and paperwork rather than a monetary price, and neither concerns debt relief. The GBP90 fee is a rare clean price ordeal, set nationally and then set to zero, and our answer is a two-part one that neither literature has been able to give for a price: the proportional response is essentially flat across the deprivation distribution, with a reform-specific gradient of +0.57 per cent per standard deviation of deprivation at z = 0.38 against a minimum detectable effect of 2.97 per cent, while the absolute response is more than twice as large in the most deprived quintile, +3.20 against +1.47 orders per 10,000 adults, because the pre-reform rate was already 1.77 times higher there. The reform was progressive in levels through the composition of the eligible population, not through a differential behavioural response to price.

### 2.4 Geography, instruments and the supply side

Spooner and Schwartz build an English local-authority-district panel of personal insolvency rates split by instrument from the Insolvency Service location statistics, with median income, employment, tenure, debt levels, advice availability, rurality, ethnicity and deprivation rank as covariates, explaining roughly 70 per cent of cross-authority variation in total insolvencies, and find that the IVA share is higher in lower-median-income districts, contrary to rational sorting [10]. That is the direct incumbent on the data used in our Sections 5.8 and 5.9, and it is cross-sectional and descriptive-explanatory: no policy discontinuity, no 2024 reform, no time-series counterfactual, no causal estimate. Our contribution on that panel is the long difference around a dated national price change, and the fact that we report the deprivation gradient as a null with its minimum detectable effect attached rather than as a point estimate. The underlying statistics are the location release [11] and the provider release [12].

The institutional boundary this paper measures between DROs and IVAs is documented by Walters, who traces the individual voluntary arrangement from a trader instrument to a mass-market consumer debt relief product and remains the standard reference for the boundary [13]. Wang and Ward build a normative framework for household insolvency system design across seventeen countries, with no filing-volume econometrics and no evaluation of cost-barrier reforms [14]; it is the comparative frame for the claim that a national fee is a design parameter rather than an administrative detail. On the supply side there is no quantitative incumbent at all. The Financial Conduct Authority's ban on debt-packager referral fees, in force 2 October 2023, was aimed squarely at the acquisition funnel that feeds fee-charging IVAs [15], and no academic evaluation of it exists; it enters our full-sample model as a dated step at +13.0 per cent on DRO volumes, with an interval of +7.3 to +19.1.

### 2.5 The delta

The gap here is narrowing rather than open, and we state the position accordingly. The official evaluation and the United States micro literature establish that an access fee deters debt relief. This paper is the first to price a national fee abolition in realised orders rather than percentage steps, to report that count under every cut of a two-dimensional counterfactual sweep whether or not the cut is favourable, and to show that the shift is permanent rather than a queue. On the measurement question the paper's contribution is a null: the composition of the official insolvency series moved sharply across the reform while its total did not detectably move at all.

Four subsidiary claims have no incumbent that we can find. The Breathing Space comparator, a statutory gateway that was free before and after the reform and is entered through the same regulated adviser, is not used anywhere as a control for debt relief take-up. The staggered treatment structure of the Northern Ireland comparator, whose own DRO monetary limits were raised by a statutory rule in operation from 8 July 2024 [16], turns a twelve-month null into a predicted consequence of later treatment rather than an unexplained limitation. The reporting of a pre-registered headline that died, with the minimum detectable effect that killed it, is a discipline the official review's unpowered nulls cannot deliver. And the two-sided supply-side result, that the free route concentrated while the fee-charging route fragmented, has no quantitative competitor.

## 3 Data

### 3.1 The monthly outcome

The primary outcome is the monthly count of debt relief orders made in England and Wales, taken from the long-run series published with the Insolvency Service's Individual Insolvency Statistics, June 2026 release [1]. The file carries 318 monthly rows from January 2000 to June 2026 with zero calendar gaps, split by instrument into bankruptcies, debt relief orders and individual voluntary arrangements, both seasonally adjusted and not seasonally adjusted, with the creditor and debtor bankruptcy split, rates per 10,000 adults, and Breathing Space registrations from May 2021. The DRO series begins in April 2009 at the instrument's introduction. All five dated reforms sit inside coverage with at least twelve months on each side: the June 2021 criteria widening has 146 pre and 61 post months, the February 2023 hubs 166 and 41, the October 2023 referral ban 174 and 33, the April 2024 fee abolition 180 and 27, and the June 2024 ceiling change 182 and 25.

The discontinuity is visible without any modelling. Not-seasonally-adjusted orders ran 2,592 in March 2024, 3,808 in April, 4,006 in May and 3,869 in June. The 2024 Q2 mean of 3,894 is 39.2 per cent above the 2024 Q1 mean of 2,797. Year on year the step is 59.7 per cent in April and 59.9 per cent in May. The twelve months from April 2024 total 45,925 orders against 32,902 in the preceding twelve, a rise of 39.6 per cent, and record months continue through the sample, with a maximum of 4,637 in March 2026.

The two substitution series are complete over the relevant window, with zero missing months from 2019 to 2026. Over the twelve months either side of April 2024, bankruptcies moved from 662.5 to 619.1 per month, a fall of 6.6 per cent, and IVAs from 5,206.5 to 5,465.6, a rise of 5.0 per cent. Both margins move far less than DROs.

### 3.2 Comparators

Three comparator series are used, all untouched by the England and Wales fee abolition. Breathing Space registrations, formally the Debt Respite Scheme, are inside the same long-run file from May 2021, split into standard and mental-health-crisis moratoria: 62 monthly observations to June 2026. The scheme was free before the reform and free after it, is statutory, and is entered through the same Financial Conduct Authority-authorised debt adviser who initiates a debt relief order, which makes it a near-ideal measure of the flow of people seeking regulated debt advice. Northern Ireland runs the same instrument under a separate devolved regime and appears as Table 9 of the same release, 90 monthly rows from January 2019, sourced by the Insolvency Service from the Department for the Economy. Scotland has no DRO; its nearest instrument is minimal-asset-process bankruptcy, reported quarterly in Table 8, sourced from the Accountant in Bankruptcy, 41 quarters from 2016 Q1.

Northern Ireland is the thinnest series in the paper and its own policy timeline matters for interpretation. The Insolvency (Monetary Limits) (Amendment) Order (Northern Ireland) 2024 raised the Northern Ireland DRO monetary limits, and was in operation from 8 July 2024 [16], which places Northern Ireland's own eligibility expansion after the fee-only quarter and after the six-month window used in Section 5.5. Secondary sources also date a Northern Ireland DRO fee removal to June 2024; we have not verified that date against a primary Department for the Economy source and therefore treat it as an unconfirmed candidate explanation rather than an established fact.

### 3.3 The local-authority panel and the deprivation join

The distributional and cross-sectional substitution arms use Tables 1a, 2a, 3a, 3b and 4a of the Individual Insolvencies by Location, Age and Gender, England and Wales, 2015 to 2025 release [11]: annual counts and rates per 10,000 adults by local authority and instrument. The panel holds 294 English lower-tier authorities with zero suppressed or missing DRO cells in 2023, 2024 or 2025. Coherence with the monthly file is reported at three levels, because they are not the same check. The location release's own England and Wales total row for 2024, 43,249 orders, reconciles to the long-run monthly series at 100.00 per cent, but that is an agreement between two published national totals and says nothing about the rows used here. The 316 England and Wales lower-tier rows sum to 43,016, or 99.46 per cent of the national total, the residual being rounding and suppression at authority level. The 294 English rows that actually enter the panel sum to 40,811, which is 94.36 per cent of the England and Wales total and 94.87 per cent of the lower-tier row sum, the difference being the 2,205 orders made in the 22 Welsh authorities that the England-only deprivation index excludes.

Deprivation is the English Index of Multiple Deprivation 2019, File 10, local authority district summaries at lower tier [17]. The index covers England only, so 22 Welsh authorities drop out of the distributional arm. Of 294 English authorities, 285 match the 2019 boundaries on exact code. The nine that do not are post-2019 mergers and recodes. Buckinghamshire, North Northamptonshire, West Northamptonshire, Cumberland, Westmorland and Furness, North Yorkshire and Somerset are aggregated from their constituent 2019 districts by an unweighted mean of the average IMD score, because File 10 carries no small-area counts with which to weight; Barnsley and Sheffield are pure statistical recodes with unchanged boundaries and are exact. The unweighted-mean aggregation is an approximation affecting seven of 294 authorities and is flagged in the panel by a match-quality column. Eighteen of the 294 authorities have fewer than 30 DROs in 2023, the smallest 13; the quintile analysis is population-weighted so these carry little weight, but the Poisson gradient model treats them as independent observations.

### 3.4 Channel and provider tables

The supply-side arm uses two sources. DRO authorising-body volumes come from Tables 7a and 7b of the monthly workbook accompanying the June 2026 release, monthly from January 2023 to June 2026, covering 15 bodies. IVA registrations by firm come from Table 3 of the Individual Voluntary Arrangements: Outcomes and Providers 2025 release [12], annual from 2015 to 2025 and monthly from January 2023 to December 2025, covering 30 firms in the assembled panel. Firm-level termination rates are not published in the 2025 edition; termination outcomes exist only as aggregate cohort rates by registration year. The provider arm of this paper is therefore scoped to registration dynamics and market structure, and no provider-level failure statistic is computed anywhere. Two caveats carried from the publication apply: registrations by firm may be unreliable where IVAs transferred between providers, and a November 2025 case-management migration caused a temporary registration backlog. Both fall outside the headline window and touch only the 2025 column of Section 5.10.

### 3.5 The working-day covariate

Monthly order counts depend mechanically on how many working days the month contains. No official working-day series accompanies the insolvency statistics, so we construct one deterministically: weekdays less England and Wales bank holidays, with Easter computed by the anonymous Gregorian algorithm and the documented one-off holidays of 2020, 2022 and 2023 included. Across the sample the count has a mean of 21.06, a minimum of 18 and a maximum of 23, with eight bank holidays in 2024. Because the covariate is our own construction rather than a published series, Section 5.4 reports the headline with the term dropped.

Table 1. Source files.

| file | release | coverage used |
|---|---|---|
| Long-run series CSV | Individual Insolvency Statistics, June 2026 [1] | monthly England and Wales, 2000-01 to 2026-06, by instrument, plus Breathing Space from 2021-05 |
| Monthly data tables workbook | Individual Insolvency Statistics, June 2026 [1] | Table 8 Scotland quarterly, Table 9 Northern Ireland monthly, Tables 7a and 7b DRO authorising bodies |
| Location workbook | Individual Insolvencies by Location, 2015 to 2025 [11] | Tables 1a, 2a, 3a, 3b, 4a; 294 English lower-tier authorities |
| Provider workbook | IVA Outcomes and Providers 2025 [12] | Table 3, IVA registrations by firm, annual 2015 to 2025 and monthly 2023-01 to 2025-12 |
| IMD 2019 File 10 | English Indices of Deprivation 2019 [17] | 317 English lower-tier districts on 2019 boundaries, average score |

All files are open direct downloads under the Open Government Licence v3.0, retrieved on 20 July 2026, with byte counts, source URLs and sha256 digests recorded in the project data manifest. No registration, authentication or scraping was involved.

## 4 Method

### 4.1 The estimator

One estimator is used for every series, every window and every attack, so that the headline and the attacks on it are computed by identical code. Let $y_t$ be the count of orders in month $t$, $W_t$ the number of working days, $D_{m,t}$ a calendar-month indicator, $S_{k,t} = \mathbf{1}\{t \ge \tau_k\}$ a dated step for reform $k$, and $A_t$ an indicator for March 2024, the month between announcement and implementation. The conditional mean is

$$ \log \mathbb{E}[y_t \mid x_t] \;=\; \alpha \;+\; \beta t \;+\; \sum_{m=2}^{12} \delta_m D_{m,t} \;+\; \gamma \log W_t \;+\; \sum_{k \in \mathcal{K}} s_k S_{k,t} \;+\; \pi A_t . $$

The steps entered in the pre-treatment fit are the June 2021 criteria widening, the February 2023 hubs and the October 2023 referral ban. The fee and ceiling steps enter only in the full-sample joint model of Section 5.7. Estimation is by Poisson quasi-likelihood, so that the mean-variance relationship is

$$ \operatorname{Var}(y_t \mid x_t) \;=\; \phi\, \mu_t, \qquad \mu_t = \mathbb{E}[y_t \mid x_t], $$

with the dispersion estimated from the Pearson residuals of the fitted sample $\mathcal{F}$ of size $n_F$ with $p$ parameters,

$$ \hat\phi \;=\; \max\left\{ 1,\; \frac{1}{n_F - p} \sum_{t \in \mathcal{F}} \frac{(y_t - \hat\mu_t)^2}{\hat\mu_t} \right\} . $$

This is the quasi-likelihood construction of Wedderburn [18], applied in the interrupted-time-series form standard for dated policy changes on count outcomes [19]. Because monthly insolvency counts are serially correlated, the covariance of $\hat\theta$ is estimated by a heteroskedasticity and autocorrelation consistent estimator with a Bartlett kernel and six lags [20],

$$ \hat V \;=\; \left(X'\hat{W}X\right)^{-1} \hat\Omega \left(X'\hat{W}X\right)^{-1}, \qquad \hat\Omega \;=\; \hat\Omega_0 + \sum_{\ell=1}^{6}\left(1 - \frac{\ell}{7}\right)\left(\hat\Omega_\ell + \hat\Omega_\ell'\right). $$

The fitting sample for the primary specification is January 2015 to March 2024 with the COVID block, March 2020 to May 2021, dropped, leaving 96 months. The dropped block covers the period in which courts, advice services and the Insolvency Service were operating under emergency arrangements and the insolvency series bears no relation to the underlying flow of distress. The estimated dispersion for the DRO series on this sample is 12.56.

### 4.2 Counterfactual, excess and interval

The counterfactual for an evaluation window $\mathcal{P}$ is the fitted model projected forward with all post-treatment steps set to zero,

$$ \hat C_{\mathcal{P}} \;=\; \sum_{t \in \mathcal{P}} \exp\!\left(x_t' \hat\theta\right), \qquad \hat E_{\mathcal{P}} \;=\; Y_{\mathcal{P}} - \hat C_{\mathcal{P}}, \qquad Y_{\mathcal{P}} = \sum_{t \in \mathcal{P}} y_t . $$

The interval on $\hat E_{\mathcal{P}}$ must carry two distinct sources of uncertainty: uncertainty in the extrapolated trend, and month-to-month overdispersed noise around it. We draw both, with a fixed seed, in a two-part bootstrap of 4,000 replications. For replication $b$,

$$ \theta^{(b)} \;=\; \hat\theta + \hat V^{1/2} z^{(b)}, \qquad z^{(b)} \sim N(0, I_p), \qquad \mu^{(b)}_t = \exp\!\left(x_t' \theta^{(b)}\right), $$

$$ \lambda^{(b)}_t \;\sim\; \mathrm{Gamma}\!\left( \frac{\mu^{(b)}_t}{\hat\phi - 1},\; \hat\phi - 1 \right), \qquad \tilde y^{(b)}_t \;\sim\; \mathrm{Poisson}\!\left(\lambda^{(b)}_t\right), $$

so that $\operatorname{Var}(\tilde y^{(b)}_t \mid \theta^{(b)}) = \hat\phi\, \mu^{(b)}_t$ by construction. The bootstrap counterfactual and excess are

$$ C^{(b)} \;=\; \sum_{t \in \mathcal{P}} \tilde y^{(b)}_t, \qquad E^{(b)} \;=\; Y_{\mathcal{P}} - C^{(b)}, $$

and the reported 95 per cent interval is the 2.5th to 97.5th percentile of $\{E^{(b)}\}$. The percentage excess is reported as the corresponding percentile interval of $100\,(Y_{\mathcal{P}} / C^{(b)} - 1)$. Every null claim in this paper is accompanied by the minimum detectable effect at 95 per cent,

$$ \mathrm{MDE}_{95} \;=\; 1.96 \times \widehat{\operatorname{sd}}\!\left(E^{(b)}\right), $$

which is the smallest excess the design could have distinguished from zero on that series and window.

One caveat on the bootstrap. The same seed is used for every series, so parameter draws are aligned across series rather than independent. This matters only for the draw-by-draw net-entry share of Section 5.1, which is reported as unidentified in any case. Every single-series interval is unaffected.

### 4.3 Reproducibility and the order of operations

The pipeline is deterministic with a fixed seed of zero throughout and reproduces byte-identical output on re-run. The order in which it was run is part of the design and is reported as such. The statistic named to carry the abstract, the net-entry share, was computed first, in a script that contains no robustness checks. The attack on that statistic was written and run before any defence of it. Only then were the supporting findings computed. A fifth script was added last, after an adversarial verification pass, and it is the source of the trend-order dimension of Section 5.4, the correlation diagnostics of Section 4.4, the attribution table of Section 5.11 and the coherence figures of Section 3.3. That script exists because the verification pass found claims in the preceding four that the data do not support, and the corrections it produced are reported as withdrawals in the sections concerned rather than absorbed silently.

Where the primary and the sweep runs of the same specification differ, they differ only in the number of bootstrap replications: the primary run uses 4,000 draws and gives a twelve-month interval of 7,416 to 10,864, and the 2,000-draw run used inside the sweep gives 7,409 to 10,837 on the identical point estimate of 9,090.9. The two differ by at most 27 orders and nothing in the paper depends on which is quoted; where a choice is needed we quote the wider envelope, which is 7,409 to 10,864 in counts and 19.24 to 30.99 in per cent.

### 4.4 The specification sweep and the out-of-sample sign diagnostic

A national reform has no untreated comparison group, so the entire estimate rests on a modelled counterfactual, and the counterfactual is a choice. Two features of it are swept. The first is the fit window, across nine start dates, all ending March 2024 and all evaluated on the same twelve-month post window. The second, added after adversarial review found the original sweep to be one-dimensional, is the order of the trend, across linear, quadratic and cubic. The two dimensions are reported both one at a time from the primary specification, which gives eleven cells, and as a full nine-by-three cross, which gives twenty-seven.

Short fit windows use two Fourier harmonics in place of the eleven calendar-month indicators, because a fifteen-month or twenty-one-month window cannot identify twelve seasonal parameters. Windows starting January 2019 or earlier use the full month indicators. Residual degrees of freedom are reported for every cell of the cross, because the short windows cannot support the higher-order trends: the fifteen-month window with a cubic trend leaves three residual degrees of freedom and its forward projection diverges.

Alongside the sweep we report a sign diagnostic on the counterfactuals themselves. Let $\mathcal{L}$ be a later window that no specification was fitted to, here April 2025 to June 2026, and let $\hat\theta_f$ be the parameters from specification $f$. The diagnostic statistic is

$$ G_f \;=\; Y_{\mathcal{L}} - \sum_{t \in \mathcal{L}} \exp\!\left(x_t' \hat\theta_f\right), $$

and a specification is flagged when $G_f \le 0$, that is, when projecting its counterfactual beyond the evaluation window implies that abolishing a price reduced take-up.

We must be explicit about the standing of this device, because an earlier version of this paper overstated it. It is post hoc. It appears in no design document for this project; it was introduced in the attack script after the sweep excesses had already been computed and printed, and it is reported here for the first time as such. It is also not independent of the quantity it screens. $G_f$ and the twelve-month excess are both monotone functions of the same extrapolated trend, and across the nine fit-window specifications they correlate at a Spearman of 0.983 and a Pearson of 0.996. The consequence is structural rather than incidental: the diagnostic can only ever flag a specification whose counterfactual is steep, and a steep counterfactual is precisely one that yields a low estimate. It cannot flag a specification that under-projects, however implausible the implied later effect. The 2022-01 window is retained with $G_f = +20{,}186$ over fifteen months, or 1,346 orders a month, against this paper's own twenty-seven-month persistence estimate of 804 a month, and on the full cross the diagnostic retains a cell implying an effect of +544 per cent. We therefore report $G_f$ as a description of each counterfactual's out-of-sample behaviour and do not use it to define the headline envelope or to exclude low estimates.

### 4.5 Comparator, incidence and substitution estimators

Comparator contrasts are ratios of Poisson totals rather than model projections, because the comparator series are short and, in the Northern Ireland case, very thin. For treated series $T$ and control series $C$ over matched pre and post windows,

$$ \hat R \;=\; \frac{Y^{T}_{\text{post}} / Y^{T}_{\text{pre}}}{Y^{C}_{\text{post}} / Y^{C}_{\text{pre}}}, \qquad \widehat{\operatorname{se}}\!\left(\log \hat R\right) = \left( \frac{1}{Y^{T}_{\text{post}}} + \frac{1}{Y^{T}_{\text{pre}}} + \frac{1}{Y^{C}_{\text{post}}} + \frac{1}{Y^{C}_{\text{pre}}} \right)^{1/2}, $$

with a log-normal interval, and a minimum detectable ratio at 80 per cent power of $\exp\{(z_{0.975} + z_{0.80})\,\widehat{\operatorname{se}}(\log \hat R)\}$, which is reported at every horizon so that a null can be read against what the series could have detected.

The incidence gradient is a Poisson growth model on local authorities with the prior year's count as an offset,

$$ \log \mathbb{E}\!\left[N_{i,2024}\right] \;=\; a \;+\; \theta\, z_i \;+\; \log N_{i,2023}, $$

where $z_i$ is the standardised average IMD score, estimated with HC1 robust standard errors. The same model is fitted for the 2022 to 2023 placebo year and for the 2024 to 2025 following year. The reform-specific gradient is the difference $\Delta = \theta_{2023 \to 2024} - \theta_{2022 \to 2023}$ with standard error $(\operatorname{se}_1^2 + \operatorname{se}_2^2)^{1/2}$, and its minimum detectable effect at 95 per cent is reported alongside.

The cross-sectional substitution test is a population-weighted regression of the change in one instrument on the change in DROs, both expressed per 10,000 adults,

$$ \Delta y_i \;=\; a \;+\; b\, \Delta d_i \;+\; u_i, \qquad \Delta d_i = 10^4 \times \frac{D_{i,2024} - D_{i,2023}}{P_i}, $$

with HC1 standard errors and adult population weights. A slope of $-1$ is one-for-one substitution and a slope of $0$ is none. The same regression is run on the 2022 to 2023 change as a placebo.

## 5 Results

### 5.1 The statistic named first, and its failure

The statistic named to carry this paper's abstract, before any estimation, was the net-entry share of the surge: the fraction of the excess orders in the twelve months from April 2024 that is genuinely new entry into statutory debt relief rather than switching out of own-petition bankruptcy or an individual voluntary arrangement,

$$ \text{net entry share} \;=\; \frac{\hat E_{\mathcal{P}}(\text{DRO} + \text{own-petition bankruptcy} + \text{IVA})}{\hat E_{\mathcal{P}}(\text{DRO})} . $$

It does not survive its own standard error. Table 2 gives the four series.

Table 2. Twelve months from April 2024, quasi-Poisson counterfactual fitted on pre-treatment months only.

| series | actual | counterfactual | excess | 95 per cent interval | dispersion |
|---|---:|---:|---:|---|---:|
| debt relief orders | 45,925 | 36,834 | +9,091 | [+7,416, +10,864] | 12.6 |
| own-petition bankruptcies | 5,473 | 6,816 | -1,343 | [-1,772, -912] | 5.3 |
| individual voluntary arrangements | 65,587 | 71,851 | -6,264 | [-16,515, +2,862] | 147.9 |
| all three, debtor-initiated | 116,985 | 115,824 | +1,161 | [-7,986, +9,942] | 89.9 |

The net-entry share is 12.8 per cent with a 95 per cent interval of -89.1 to +111.1 per cent. The interval spans everything, and the reason is measurable. The monthly IVA registration series carries a Pearson dispersion of 147.9, an order of magnitude above the DRO series, and its twelve-month excess interval is 19,377 orders wide, more than twice the entire DRO excess it is supposed to offset. The minimum detectable IVA offset at 95 per cent is 9,628 orders against a DRO excess of 9,091, so a world in which every extra order is substituted away from an IVA and a world in which none is are observationally equivalent on this margin.

The point estimate is not stable either. Under the interrupted time series it is 12.8 per cent; under a flat pre-period mean or a seasonal-naive prior-year counterfactual it is 118.6 per cent, because those counterfactuals put the IVA excess at +3,109 rather than -6,264. The cross-section does not rescue it, as Section 5.9 shows.

We report this and do not repair it. The economically meaningful quantity for anyone asking whether the reform expanded access to debt relief or merely rearranged it is the debtor-initiated excess of +1,161 orders with an interval of -7,986 to +9,942, and that quantity is not distinguishable from zero in either direction. It is stated here, in Section 5.11 and in Section 6.2. It is not repeated beside every appearance of the gross count, and the reader should carry it: the gross figure of 9,091 is a count of orders made, not a count of people brought into statutory debt relief who would otherwise have had none. What the published monthly series can support is the gross count and a one-sided cross-sectional bound on substitution, and that is what the rest of the paper reports.

One arithmetic point in Table 2 needs stating, because the rows do not add. The three separate excesses sum to +1,484 orders, while the fourth row, the debtor-initiated total, is +1,161. The two differ by 324 because the counterfactual of a sum is not the sum of the counterfactuals: each series carries its own multiplicative log-linear model, so the directly fitted model of the summed series projects 115,824 orders where the three separate fits project 115,501. We report the directly fitted figure, because it is the one whose interval is estimated on the series it describes, and the difference is immaterial against an interval 17,929 orders wide.

### 5.2 The headline

Abolishing the GBP90 debt relief order fee on 6 April 2024 produced 9,091 extra debt relief orders in England and Wales in the following twelve months, with a 95 per cent interval of 7,409 to 10,864, which is 24.7 per cent above the counterfactual with an interval of 19.24 to 30.99 per cent, or 758 extra orders a month. Both intervals are the wider envelope across the 2,000-draw and 4,000-draw bootstrap runs of the identical specification, per Section 4.3; the 4,000-draw run alone gives 7,416 to 10,864 and 19.26 to 30.99. The counterfactual itself is 36,834 orders with an interval of 35,061 to 38,509, against an actual 45,925. The minimum detectable excess on this series and window is 1,709 orders, so the estimate is roughly five times the smallest effect the design could have seen. That is the estimate under the primary specification only; Section 5.4 reports what it does under ten alternatives, and the answer is that it moves a great deal.

The raw twelve-month change was larger. Orders went from 32,902 to 45,925, an increase of 13,023 or 39.6 per cent. The model attributes 3,932 of that increase to pre-existing trend and seasonal structure and 9,091 to the reform. Anyone quoting the raw change as the effect of the fee abolition overstates it by about 43 per cent relative to our estimate.

In the full-sample dated-step model, which estimates all five reforms jointly on January 2015 to June 2026, the fee step is +29.7 per cent with an interval of +24.2 to +35.5 and $z = 11.80$. The other dated steps in the same model are the February 2023 hubs at +27.3 per cent ($z = 6.92$), the October 2023 referral ban at +13.0 per cent ($z = 4.58$), the June 2021 criteria widening at -22.8 per cent ($z = -6.30$, a COVID-exit period which the model dates as a step but which the dropped-COVID sample makes hard to read), and the March 2024 announcement month at -17.7 per cent ($z = -6.21$). The step estimate of +29.7 per cent and the twelve-month average excess of +24.7 per cent are different objects: the first is an instantaneous level shift in the fitted model, the second is a cumulative excess averaged over a year in which the level shift decays slightly from its initial value.

### 5.3 The effect is a level shift, not a cleared queue

If the surge were a queue of applicants who had been waiting for the fee to go, the excess would decay. It does not. Table 3 gives the excess by post-window length on the primary specification.

Table 3. Excess orders by post-window length.

| post window | months | excess | 95 per cent interval | per month | per cent |
|---|---:|---:|---|---:|---:|
| 2024-04 to 2024-06 | 3 | 2,690 | [1,892, 3,438] | 897 | +29.9 |
| 2024-04 to 2024-09 | 6 | 5,874 | [4,625, 7,041] | 979 | +32.5 |
| 2024-04 to 2025-03 | 12 | 9,091 | [7,409, 10,837] | 758 | +24.7 |
| 2024-04 to 2025-09 | 18 | 14,445 | [11,830, 16,802] | 803 | +26.1 |
| 2024-04 to 2026-03 | 24 | 19,518 | [16,401, 22,608] | 813 | +26.1 |
| 2024-04 to 2026-06 | 27 | 21,707 | [18,334, 24,845] | 804 | +25.8 |

Twenty-seven months after the reform the excess is still 804 orders a month and 25.8 per cent, statistically indistinguishable from the twelve-month figure of 758 and 24.7 per cent, whose intervals overlap heavily. The acceleration or timing component of the decomposition is therefore bounded near zero over this horizon, and the surge is a permanent change in the level of statutory debt relief rather than a pull-forward. This is the single strongest argument that what was measured is a price effect on a stock of people who could not afford the fee, and not a transient clearing of a queue.

### 5.4 The attack on trend and seasonality: pre-specified, and extended after review

This is the confound most likely to destroy the headline, and it was attacked first. Calendar-year DRO totals run 24,177 in 2015, 26,196 in 2016, 24,894 in 2017, 27,684 in 2018, 27,467 in 2019, 20,473 in 2020, 20,136 in 2021, 24,221 in 2022, 31,717 in 2023, 43,249 in 2024 and 46,939 in 2025. The 2023 rise is 30.9 per cent and the 2024 rise is 36.4 per cent. A model that extrapolates the 2023 recovery aggressively will absorb most of the 2024 step, and a reader is entitled to see what happens when it does.

Table 4 gives the sweep. All nine specifications end March 2024, all hold the trend linear, and all are evaluated on the same twelve-month post window. The last column records whether the specification is flagged by the out-of-sample sign diagnostic described below and in Section 4.4; it is a description of the counterfactual, not a filter on the envelope.

Table 4. Counterfactual fit-window sweep, linear trend throughout.

| fit window starts | months fitted | counterfactual | excess | 95 per cent interval | per cent | flagged by the diagnostic |
|---|---:|---:|---:|---|---:|---|
| 2015-01 | 96 | 36,834 | 9,091 | [7,409, 10,837] | +24.7 | no |
| 2016-01 | 84 | 36,982 | 8,943 | [7,177, 10,718] | +24.2 | no |
| 2017-01 | 72 | 37,612 | 8,313 | [6,463, 10,144] | +22.1 | no |
| 2018-01 | 60 | 36,804 | 9,121 | [7,018, 11,148] | +24.8 | no |
| 2019-01 | 48 | 37,713 | 8,212 | [5,314, 10,805] | +21.8 | no |
| 2021-06 | 34 | 37,379 | 8,546 | [5,692, 11,205] | +22.9 | no |
| 2022-01 | 27 | 34,029 | 11,896 | [7,606, 15,937] | +35.0 | no |
| 2022-07 | 21 | 40,911 | 5,014 | [417, 9,516] | +12.3 | yes |
| 2023-01 | 15 | 43,320 | 2,605 | [-5,270, 9,084] | +6.0 | yes |

The attack worked. Across all nine specifications the point excess ranges from 2,605 to 11,896 orders, a factor of 4.6, and the shortest window cannot reject zero: fitted to the fifteen months to March 2024 alone, the counterfactual extrapolates the 2023 recovery so steeply that it absorbs most of the step, leaving +6.0 per cent with an interval of -5,270 to +9,084. The 21-month window leaves +12.3 per cent with a lower bound of 417 orders. That is the documented weakening, and it is real. Nothing in this paper should be read as claiming that the headline is invariant to the counterfactual.

Table 5 reports the out-of-sample sign diagnostic of Section 4.4 for each of the nine, projecting them to the fifteen months from April 2025 to June 2026, a window none of them was fitted to, in which 59,941 orders actually occurred.

Table 5. The out-of-sample sign diagnostic, linear-trend specifications.

| fit window starts | twelve-month excess | projected 2025-04 to 2026-06 | diagnostic statistic | flagged |
|---|---:|---:|---:|---|
| 2015-01 | 9,091 | 47,325 | +12,616 | no |
| 2016-01 | 8,943 | 47,347 | +12,594 | no |
| 2017-01 | 8,313 | 49,319 | +10,622 | no |
| 2018-01 | 9,121 | 47,030 | +12,911 | no |
| 2019-01 | 8,212 | 49,891 | +10,050 | no |
| 2021-06 | 8,546 | 49,860 | +10,081 | no |
| 2022-01 | 11,896 | 39,755 | +20,186 | no |
| 2022-07 | 5,014 | 61,326 | -1,385 | yes |
| 2023-01 | 2,605 | 69,715 | -9,774 | yes |

The two specifications that weakened the headline are exactly the two that are flagged. They project 61,326 and 69,715 orders for a window in which 59,941 occurred, which is to say they imply that cutting a price to zero reduced take-up by 1,385 and 9,774 orders respectively. An earlier version of this paper treated that as settling the matter, reported the seven unflagged specifications as the headline envelope, at 8,212 to 11,896 orders with a lowest 95 per cent lower bound of 5,314, and described the rule as pre-committed and checkable before the excess is seen. All three of those moves are withdrawn. Table 5 makes the reason visible in its own columns: the diagnostic statistic tracks the twelve-month excess almost exactly, at a Spearman of 0.983 and a Pearson of 0.996, so flagging on it is close to flagging on the estimate. The rule cannot flag a specification that under-projects, and 2022-01 is retained while implying 1,346 extra orders a month over the later window against this paper's own twenty-seven-month persistence estimate of 804 a month. We keep the column because a reader should know how each counterfactual behaves out of sample, and we no longer use it to bound the answer.

The sweep in Table 4 also has a defect of construction, found in adversarial review rather than by us: it varies one thing. All nine specifications hold the trend linear, so the range it produces is the range attributable to the fit window and to nothing else. Table 5a varies the trend order on the primary ninety-six-month window instead, holding everything else at the primary setting.

Table 5a. Trend order on the primary fit window, January 2015 to March 2024.

| trend | parameters | residual degrees of freedom | counterfactual | excess | 95 per cent interval | per cent | diagnostic statistic |
|---|---:|---:|---:|---:|---|---:|---:|
| linear | 18 | 78 | 36,834 | 9,091 | [7,409, 10,837] | +24.7 | +12,616 |
| quadratic | 19 | 77 | 38,238 | 7,687 | [4,214, 10,819] | +20.1 | +7,834 |
| cubic | 20 | 76 | 39,504 | 6,421 | [408, 11,391] | +16.3 | +2,415 |

Trend order moves the estimate by almost as much as the fit window does, and none of the three is flagged by the diagnostic. Taking the eleven one-at-a-time perturbations of the primary specification together, nine fit windows and three trend orders, the point excess ranges from 2,605 to 11,896 orders and one of the eleven cannot reject zero. Restricting to the nine that the diagnostic does not flag, the range is 6,421 to 11,896 with a lowest 95 per cent lower bound of 408, not the 8,212 to 11,896 with a lowest bound of 5,314 that the earlier version reported. The least favourable cut of this design is therefore an estimate that cannot reject zero, and the least favourable that survives the diagnostic is 6,421 orders, +16.3 per cent, with a lower bound of 408.

The full nine-by-three cross is computed and reported in the project results file. It is not a usable envelope, and saying why is more informative than quoting it. Short windows cannot carry high-order trends: the fifteen-month window with a cubic trend leaves three residual degrees of freedom and its projection diverges to a number with sixty-five digits. Across the twenty-six cells that do not diverge the point excess runs from -23,661 to +38,793 and nine cannot reject zero, and the sign diagnostic retains a cell implying +544 per cent. The honest summary is that this design is well behaved when the fit window is long, in which case trend order costs 2,670 orders of the estimate on the primary window, and is not identified at all when the fit window is short, whatever the diagnostic says about it.

The second half of the attack is a placebo distribution. The same machinery was run with a fake 6 April reform in each pre-treatment year, each fitted from January 2015 to the month before the fake reform and evaluated over the following twelve months. Table 6 gives the results.

Table 6. Placebo reform dates.

| placebo date | excess | 95 per cent interval | per cent |
|---|---:|---|---:|
| 2016-04 | -2,306 | [-3,618, -979] | -8.3 |
| 2017-04 | -515 | [-3,593, +2,201] | -2.0 |
| 2018-04 | +2,015 | [+523, +3,482] | +7.7 |
| 2019-04 | -1,079 | [-2,651, +532] | -3.8 |
| 2022-04 | +804 | [-1,319, +2,875] | +3.4 |
| 2023-04 | +3,390 | [+917, +5,896] | +11.5 |

The placebo mean is +1.4 per cent with a standard deviation of 7.4, and the true reform at +24.7 per cent sits 3.12 placebo standard deviations above the mean and 13.2 percentage points above the largest placebo. Three of the six intervals exclude zero: 2016-04 on the negative side and 2018-04 and 2023-04 on the positive. The realised two-sided false-positive rate of this machinery on this series is therefore three in six against a nominal 5 per cent, and its realised positive false-positive rate is two in six, reaching +11.5 per cent. Two consequences follow and we state both plainly. The headline should be read as roughly 13 percentage points of clear space rather than 24.7. And the nominal 95 per cent intervals reported throughout this paper, including the headline interval, are demonstrably too narrow on this series: a procedure that rejects the null on half of six known nulls is not delivering 5 per cent coverage error, and every interval in the paper should be read as an understatement of the true uncertainty. The 2023-04 placebo is not a pure placebo in any case, because the February 2023 hub reform sits two months before it and is only partly absorbed by the step term.

Two further robustness passes leave the estimate where it is. Running the same estimator on the Insolvency Service's own X-13 seasonally adjusted DRO series, without month indicators or the working-day term, gives 9,499 excess orders with an interval of 7,766 to 11,180, or +26.1 per cent; the raw twelve-month means of that series move from 2,766 to 3,824 orders a month, +38.2 per cent. Dropping the working-day control, which is our own construction rather than a published series, gives 8,857 with an interval of 7,064 to 10,805, or +23.9 per cent.

The verdict on attack one is that a positive effect survives, and that its magnitude does not. Every one of the eleven one-at-a-time perturbations gives a positive point estimate, the sign is never in doubt, and the effect clears the placebo distribution by about 13 percentage points. But the point estimate runs from 2,605 to 11,896 orders across those eleven, one of them cannot reject zero, and the least favourable that the sign diagnostic does not flag is 6,421 orders with a lower bound of 408. A reader who wants a single number should take 9,091 as the primary-specification estimate and treat anything from about 6,400 upwards as consistent with the data under a defensible alternative specification.

### 5.5 The pre-specified attack on a contemporaneous distress shock

If household distress rose in 2024, take-up of every debt-relief route would have risen regardless of price. Three gateways the England and Wales fee abolition did not touch say otherwise.

Breathing Space registrations are the sharpest control available, because the scheme was free before and after, is statutory, and is entered through the same regulated debt adviser who initiates a DRO. Annual totals run 70,787 in 2022, 88,390 in 2023, 89,020 in 2024 and 89,130 in 2025. Over the matched twelve-month windows there were 89,352 registrations before against 89,042 after, a ratio of 0.997 with a 95 per cent interval of 0.987 to 1.006. Over the same windows DROs went from 32,902 to 45,925, a ratio of 1.396. The difference-in-differences of DROs against Breathing Space is 1.401 with an interval of 1.377 to 1.425, against a minimum detectable ratio at 80 per cent power of 1.024. Demand for regulated debt advice was flat to within 1 per cent while orders rose 40 per cent. We note for completeness that running the full interrupted time series on the Breathing Space series over-predicts badly, at -18.8 per cent, because the scheme launched in May 2021 and was still ramping through the fit window; that specification is reported in the results file and is not used.

Scotland moved the other way over the same twelve months. Minimal-asset-process bankruptcies fell from 1,410 to 1,310, a ratio of 0.929 with an interval of 0.862 to 1.002, and all individual insolvencies fell from 8,082 to 7,403, a ratio of 0.916 with an interval of 0.888 to 0.945.

Northern Ireland runs the same instrument under a separate devolved regime, and the result depends on the horizon in a way that is informative rather than embarrassing. Table 7 gives the three windows.

Table 7. Northern Ireland difference-in-differences.

| window | England and Wales | Northern Ireland | difference-in-differences | minimum detectable ratio at 80 per cent power |
|---|---|---|---|---:|
| fee-only, 3 months | 7,209 to 11,683 (x1.621) | 55 to 41 (x0.745) | x2.174 [1.449, 3.261] | x1.79 |
| 6 months | 15,503 to 23,958 (x1.545) | 96 to 100 (x1.042) | x1.484 [1.120, 1.964] | x1.49 |
| 12 months | 32,902 to 45,925 (x1.396) | 166 to 227 (x1.367) | x1.021 [0.835, 1.248] | x1.33 |

Northern Ireland DROs fell 25 per cent in the clean fee-only quarter while England and Wales rose 62 per cent, and the differential is significant at three months and at six. At twelve months the differential is gone. The natural reading is staggered treatment rather than failure: the Northern Ireland monetary limits were themselves raised by a statutory rule in operation from 8 July 2024 [16], which falls after the fee-only quarter and after the six-month window, so Northern Ireland is untreated exactly where the differential is large and significant and treated thereafter. Secondary sources additionally date a Northern Ireland DRO fee removal to June 2024, which would place its own price change in the same period; we have not verified that date against a primary source and do not rest anything on it. An alternative reading remains available and this file cannot exclude it, that the twelve-month convergence is a common recovery from a historic low, since Northern Ireland DROs fell from 515 in 2019 to 168 in 2023 before recovering to 203 in 2024 and 246 in 2025. The series is too thin to arbitrate: 227 orders in the post window give a minimum detectable differential of 1.33 at twelve months, so the twelve-month null is a statement about power as much as about Northern Ireland.

The verdict on attack two is that the common-distress-shock confound is rejected. Breathing Space and Scotland are decisive and both are large-sample. Northern Ireland supports the fee effect at the horizons where the fee is the only change on either side, and goes null at twelve months, which is a limitation on the twelve-month magnitude rather than a refutation of the effect.

### 5.6 Reconciling with the official post-implementation review

The official review reports the fee effect as +78 per cent, with a 95 per cent interval of 38 to 131 per cent, on daily DRO applications over 22 January to 23 June 2024 [2]. This paper reports +24.7 per cent, with an interval of 19.2 to 31.0, on orders made over twelve months, and a step of +29.7 per cent, with an interval of 24.2 to 35.5, in the joint dated-step model. Those intervals do not overlap. We do not claim the review is wrong, because the two estimates are not estimates of the same object, and we set out the four differences that account for the gap.

The first is the outcome unit. The review analyses applications on the date of application; this paper analyses orders made. Between the two sits the intermediary's assessment and the Insolvency Service's determination, which smooths and lags any step and removes applications that do not become orders. An application series will show a sharper jump than an order series for the same underlying behavioural change.

The second is the pre-period. The review's window begins on 22 January 2024, giving roughly eleven weeks of pre-intervention daily data with no trend term, no seasonality and no working-day control, and it reports no post-intervention trend change. This paper fits ninety-six months with a linear trend, eleven calendar-month indicators and a log working-day term. The sweep in Table 4 is the direct evidence on what the pre-period length does to this estimand: short windows produce unstable answers, and the review's specification sits well beyond the shortest window we were able to run at monthly granularity.

The third, and the most concrete, is the announcement. The abolition was announced on 6 March 2024 and took effect on 6 April 2024, so an eleven-week pre-period beginning 22 January contains the announcement and the deferral it induced. Section 5.7 measures that deferral: March 2024 came in at 2,592 orders against a counterfactual of 3,192, a shortfall of 600 orders or 18.8 per cent, and it is the only year-on-year March decline in the post-COVID series. A jump measured against a base that includes the deferral trough is measured against an artificially depressed base, and this mechanism pushes the review's estimate up and ours down relative to a common truth.

The fourth is the horizon. The review measures a jump; this paper measures a twelve-month average. Our own three-month excess is +29.9 per cent and our six-month excess is +32.5 per cent, both above the twelve-month +24.7 per cent, so the horizon accounts for part of the gap, though nowhere near all of it. At monthly granularity the observed step is +47 per cent from March to April 2024 and about +60 per cent year on year in April and May, which is closer to the review's figure than our modelled excess is and further from it than a naive reading would suggest; the difference between +47 per cent measured off a depressed March and +24.7 per cent measured against a fitted counterfactual is exactly the quantity this paper exists to estimate.

Two further comparisons are worth stating precisely. The review's forward-looking figure of 34,496 orders as a result of the fee removal is 78 per cent applied to a 44,226 volume forecast, and is not a realised excess; our realised excess is 9,091 orders over twelve months and 21,707 over twenty-seven, so even the twenty-seven-month realised figure is well below the forward-looking arithmetic. And on the June 2024 eligibility change the two studies agree: the review reports +9 per cent with an interval of -16 to +43, not significant, and our joint step model gives -4.1 per cent with an interval of -8.2 to +0.2. Those two intervals overlap substantially and neither is distinguishable from zero, so on the ceiling and vehicle limits the official evaluation and this paper report the same null.

### 5.7 The ceiling and the announcement

Two named auxiliary checks were pre-specified, because the twelve-month window pools the fee abolition with the June 2024 eligibility expansion, and because the month between announcement and implementation gives applicants a reason to wait.

The ceiling. The clean fee-only window is April to June 2024, because the debt threshold and vehicle limit rose on 28 June 2024 with two working days of that month left. In that window the excess is 2,690 orders with an interval of 1,892 to 3,438, or +29.9 per cent, which is 897 orders a month, larger than the pooled twelve-month figure of 758 and not smaller. In the full-sample model with both steps entered separately, the fee step is +29.7 per cent with an interval of +24.2 to +35.5 and the ceiling step is -4.1 per cent with an interval of -8.2 to +0.2 and $z = -1.85$. Raising the debt ceiling from GBP30,000 to GBP50,000 and the vehicle exemption from GBP2,000 to GBP4,000 added nothing measurable to DRO volumes. The two reforms bind on different populations: the ceiling binds on debtors with GBP30,000 to GBP50,000 of debt, and the price binds at the bottom of the distribution. Only the price moved the count. The twelve-month headline is therefore fee-attributable despite pooling the two reforms.

The announcement. Year-on-year March growth in orders was -12.9 per cent in 2015, then +11.0, -2.5, -3.6 and +2.6 per cent in 2016 to 2019, and +57.7, +34.6, +43.2 and +24.9 per cent in 2022, 2023, 2025 and 2026. March 2024 was -23.4 per cent. That is the only year-on-year March decline in the post-COVID series, and the only fall of that size anywhere in the sample apart from March 2021, at -31.1 per cent, which sits inside the dropped COVID block. Against a counterfactual fitted only to January 2015 to February 2024, March 2024 came in at 2,592 orders against 3,192, a shortfall of 600 with an interval of 176 to 1,049, or -18.8 per cent. If every one of those deferred orders is treated as a mechanical addition to the post window, the twelve-month excess falls from 9,091 to 8,491, which retains 93.4 per cent of the headline. The deferral is real, visible, and small relative to the effect.

The channel. The step is not one authorising body reorganising its casework. Of the ten bodies with at least 100 orders in either window, eight grew by more than 10 per cent: the National Association of Citizens Advice Bureau by 1.58, National Debt Line by 1.60, AdviceUK by 1.44, the Institute of Money Advisers by 1.43, Benesse Advice Ltd by 1.37, Community Money Advice by 1.27, Payplan Partnership Limited by 1.20 and Moneyplus by 5.72, against Christians Against Poverty at 0.97 and StepChange Debt Charity at zero. The StepChange line is a transfer of its DRO book that completed in mid-2023, before the window opens. The Herfindahl index of the intermediary channel is essentially unchanged across the reform, 3,544 before against 3,651 after, so the surge was absorbed broadly rather than by one provider.

### 5.8 Incidence: progressive in levels, flat in proportions

Table 8 gives the DRO rate per 10,000 adults by IMD 2019 quintile, population-weighted, across 294 English lower-tier authorities, with quintile 5 the most deprived.

Table 8. DRO rate per 10,000 adults by deprivation quintile.

| IMD quintile | authorities | 2022 | 2023 | 2024 | 2025 | 2023 to 2024 ratio | change per 10,000 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 (least deprived) | 59 | 3.38 | 4.38 | 5.86 | 6.40 | 1.336 | +1.47 |
| 2 | 59 | 4.30 | 5.72 | 7.78 | 8.57 | 1.361 | +2.06 |
| 3 | 58 | 4.69 | 6.04 | 8.16 | 8.76 | 1.351 | +2.12 |
| 4 | 59 | 5.29 | 7.05 | 9.59 | 10.30 | 1.360 | +2.54 |
| 5 (most deprived) | 59 | 5.87 | 7.76 | 10.96 | 12.06 | 1.412 | +3.20 |

The proportional response is nearly flat across the deprivation distribution. The most deprived quintile grew by a factor of 1.412 against 1.336 in the least deprived, a ratio of ratios of 1.057 with a 95 per cent interval of 1.001 to 1.116, which only just excludes one. The model-based test, which nets out the pre-reform gradient, is a clean null: the Poisson growth model with deprivation entered continuously gives +1.64 per cent per standard deviation in the reform year ($z = 1.75$) against +1.06 per cent in the 2022 to 2023 placebo year ($z = 0.91$), so the reform-specific gradient is the difference, +0.57 per cent per standard deviation with $z = 0.38$ and a minimum detectable effect at 95 per cent of 2.97 per cent per standard deviation. The two tests are not in conflict so much as differently powered, and the honest summary is that the fee did not bind detectably harder in deprived areas conditional on the size of the eligible population, and that the design could not have detected a reform-specific gradient smaller than about 3 per cent per standard deviation of deprivation. In the following year, 2024 to 2025, the gradient disappears entirely, at -0.11 per cent per standard deviation with $z = -0.12$.

The absolute incidence is another matter, and it is the part that matters for policy. Because the pre-reform rate was already 1.77 times higher in the most deprived quintile, a roughly proportional response delivers more than twice the absolute gain: +3.20 against +1.47 orders per 10,000 adults, a gap of +1.72. The reform was progressive in levels through the composition of the eligible population, not through a differential behavioural response to price. That is a different answer from the one the ordeal literature gives for time and paperwork costs [8, 9], and it is the answer a price ordeal produces when the price is uniform and the eligible population is not.

### 5.9 The cross-sectional bound on substitution

The time-series substitution margin failed in Section 5.1. The cross-section of 294 English local authorities has far more power and differences out the national trend. Table 9 gives population-weighted regressions of the change in one instrument on the change in DROs, both per 10,000 adults, from 2023 to 2024.

Table 9. Cross-sectional substitution.

| relationship | slope | standard error | 95 per cent interval | minimum detectable effect at 95 per cent |
|---|---:|---:|---|---:|
| change in IVAs on change in DROs, reform year | +0.202 | 0.064 | [+0.076, +0.328] | 0.126 |
| change in bankruptcies on change in DROs, reform year | +0.024 | 0.015 | [-0.005, +0.053] | 0.029 |
| change in IVAs on change in DROs, 2022 to 2023 placebo | -0.200 | 0.125 | [-0.444, +0.044] | 0.244 |

A slope of -1 is one-for-one substitution and 0 is none. In the reform year both slopes are positive and one-for-one substitution is rejected by an enormous margin: the reform-year IVA interval excludes any slope below +0.076, which excludes any substitution at all. The bankruptcy slope is not distinguishable from zero. But the placebo year gives -0.200, so the cross-sectional DRO to IVA relationship is not stable from year to year, and the positive reform-year slope cannot be cleanly separated from a common local demand component. Taken at face value the reform-year slopes imply a net-entry share of 122.6 per cent with an interval of 107.1 to 138.1, which is above one and therefore not interpretable as a share at all. That arithmetic is itself the argument: the cross-section delivers a one-sided bound, that substitution is not large, and it does not deliver a net-entry share. Together with Section 5.1 this is the paper's answer to the second attack axis, and it is a bound rather than a decomposition.

### 5.10 The supply side moved in opposite directions on the two instruments

The free route concentrated while the fee-charging route fragmented. Tables 10 and 11 give the two market structures.

Table 10. IVA registrations by provider.

| year | registrations | active firms | top-1 share | top-5 share | Herfindahl index |
|---|---:|---:|---:|---:|---:|
| 2022 | 87,848 | 23 | 29.1 per cent | 64.2 per cent | 1,278 |
| 2023 | 64,018 | 27 | 20.7 per cent | 56.8 per cent | 940 |
| 2024 | 67,089 | 28 | 14.1 per cent | 51.6 per cent | 775 |
| 2025 | 71,855 | 25 | 19.8 per cent | 46.4 per cent | 769 |

Table 11. DRO orders by authorising body.

| year | orders | authorising bodies | top-1 share | Herfindahl index |
|---|---:|---:|---:|---:|
| 2023 | 31,717 | 12 | 44.5 per cent | 2,911 |
| 2024 | 43,249 | 10 | 51.0 per cent | 3,644 |
| 2025 | 46,939 | 10 | 53.4 per cent | 3,797 |

The DRO share of DRO-plus-IVA volume rose from 34.5 per cent in the twelve months before the reform to 41.2 per cent after, and stands at 38.1 per cent in the latest twelve months to June 2026. The Herfindahl index of the DRO authorising channel rose from 2,911 to 3,797 across the same period while the IVA provider index fell from 1,278 to 769. We report this as a description of the two market structures across the reform and not as a causal claim about either: the referral-fee ban of October 2023 [15] sits inside the IVA window, and the reduction in authorising bodies from twelve to ten reflects at least one book transfer documented in Section 5.7. The scope note carried from the design stage applies here: firm-level IVA termination rates are not published in the 2025 edition [12], so the provider-outcome arm is limited to registration dynamics and market structure, and no provider-level failure statistic appears anywhere in this paper.

### 5.11 The published insolvency total: composition moved, level did not

Published individual insolvencies in England and Wales over April 2024 to March 2025 total 118,941, against 103,330 in the preceding twelve months, a rise of 15,611 orders or 15.11 per cent. The question this section asks is how much of that rise is the fee rather than distress, and the answer depends entirely on what is subtracted, so we report all three candidates.

Table 12. Attributions of the published rise to the reform.

| what is subtracted from the published total | excess | 95 per cent interval | share of the 15,611 rise | menu-adjusted change | overstatement factor | interval on the factor |
|---|---:|---|---:|---:|---:|---|
| gross DRO excess | 9,091 | [7,416, 10,864] | 58.2 per cent | +6.31 per cent | 2.39 | [1.90, 3.29] |
| published total series, same estimator | 1,786 | [-7,355, +10,434] | 11.4 per cent | +13.38 per cent | 1.13 | [0.68, 2.98] |
| debtor-initiated total, same estimator | 1,161 | [-7,986, +9,942] | 7.4 per cent | +13.98 per cent | 1.08 | [0.66, 2.69] |

An earlier version of this paper quoted the first row and concluded that 58 per cent of the published rise was the fee and that the official series overstates distress by a factor of about 2.4. That is withdrawn. The first row assumes that every extra debt relief order is an addition to the published total, which is to say that the modelled offsets on the other two instruments are exactly zero. This paper's own Table 2 says otherwise: own-petition bankruptcies came in 1,343 below counterfactual and individual voluntary arrangements 6,264 below. Subtracting the gross DRO excess from a total that also contains those two series double-counts the switching that Section 5.1 could not price.

The second row is the correct comparison, because it applies the identical estimator to the outcome the claim is about. The published total shows an excess of 1,786 orders with a 95 per cent interval of -7,355 to +10,434, or +1.5 per cent, against a minimum detectable effect of 8,863. That is 11.4 per cent of the published rise, with an interval running from -47.1 to +66.8 per cent, and it implies an overstatement factor of 1.13 whose interval of 0.68 to 2.98 spans one. The third row, the debtor-initiated total, gives 7.4 per cent and a factor of 1.08 and tells the same story.

What survives is a statement about composition and a null about level. The composition of the published series moved sharply across the reform: debt relief orders rose 9,091 above counterfactual while own-petition bankruptcies fell 1,343 below and individual voluntary arrangements 6,264 below. The level did not detectably move at all. An analyst who reads the reform-year total as a distress signal is not, on this evidence, demonstrably wrong about the magnitude; the design cannot show that the total is distorted, because the offsets are as imprecise as they are large. What the analyst is wrong about is the instrument mix, and Section 6.3 sets out why that still matters.

The local geography is less stable than a cross-sectional reader might assume. The Spearman correlation of local-authority rankings by DRO rate between 2023 and 2024 is 0.892, and 148 of 294 authorities move more than 20 places. Anyone using local insolvency rankings as a distress measure across this reform is measuring, in part, the administrative reach of the advice sector.

## 6 Discussion

### 6.1 What the number is

The estimate is that abolishing a GBP90 fee raised the volume of statutory debt relief orders in England and Wales by 9,091 in twelve months, 24.7 per cent above counterfactual, under the primary specification, with alternative specifications of the same design giving as little as 6,421 and as much as 11,896, and that the shift is still running at 804 orders a month twenty-seven months later. It is a gross count of orders made; Section 5.1 explains why it cannot be converted into a count of debtors brought into statutory relief who would otherwise have had none. Stated as an elasticity-like magnitude, a price cut of GBP90 to zero on a population defined by statute as having no surplus income moved about a quarter of the caseload. That is large in the way Indarte's liquidity result predicts it should be [7]: if filing decisions are dominated by cash-on-hand rather than by the value of discharge, then a modest absolute cash cost imposed on a population with no cash is a binding constraint, and removing it produces a level shift rather than a timing shift.

The comparison with the United States micro evidence is instructive rather than contradictory. Antill, Jenke and Kluender find a 7.8 percentage point, roughly 14 per cent, increase in filing probability when a USD 338 fee is waived, among people who had already completed the paperwork [4]. Their population is deep in the funnel and their counterfactual is a person, not a series. Our 24.7 per cent is measured on the full national flow of orders, includes people who never began an application because of the fee, and includes any response by the advice sector to a cheaper product. The two numbers bound the same phenomenon from different ends.

### 6.2 What the number is not

It is not a welfare estimate. This paper measures incidence and take-up. We do not estimate the value of an order to the debtor, we do not estimate the loss to creditors, we do not model the counterfactual repayment path of the marginal debtor, and we do not evaluate whether the reform was good policy. Anyone wanting those quantities needs micro data on the marginal applicant that no official publication provides.

It is not a decomposition into new relief and switching. Section 5.1 reports the failure of that statistic in full, and Section 5.9 reports the one-sided bound that replaces it. The economically meaningful quantity, the excess net of substitution from own-petition bankruptcy and individual voluntary arrangements, is +1,161 orders with an interval of -7,986 to +9,942 and is not distinguishable from zero in either direction. What can be said with the published data is that one-for-one substitution is firmly rejected in the cross-section, that own-petition bankruptcies fell by 1,343 against counterfactual with an interval of -1,772 to -912, and that the IVA margin is too volatile to price at all, with a minimum detectable offset of 9,628 orders against a DRO excess of 9,091. Anyone quoting 12.8 per cent as the net-entry share of this reform, including a reader of an earlier version of this project's own scaffolding, is quoting a number whose interval runs from -89.1 to +111.1 per cent.

It is not a claim about informal debt arrangements, which appear in no official series. Net entry here means net of the two statutory alternatives only, and a debtor who moved from an unrecorded informal arrangement into a DRO appears in our excess as new entry when he is in substance a switcher.

### 6.3 Implications for the use of insolvency counts

Insolvency counts are used routinely as a proxy for household financial distress, in credit-risk modelling, in regional economic monitoring and in this research programme's own work on other United Kingdom questions. An earlier version of this paper claimed that over April 2024 to March 2025 that proxy is wrong by a factor of about 2.4 in England and Wales. Section 5.11 withdraws the claim. The arithmetic behind it subtracted the gross debt relief order excess from a total that also contains the two instruments the orders may have been switched out of, and the same estimator applied to the published total gives an excess of 1,786 orders whose interval spans zero and an overstatement factor of 1.13 whose interval spans one. On the level of the published series this design finds nothing.

What remains, and it is narrower but not nothing, is a warning about composition and about power. The composition of the series changed sharply: debt relief orders 9,091 above counterfactual, own-petition bankruptcies 1,343 below, individual voluntary arrangements 6,264 below. Anyone using the instrument split, or using debt relief orders alone as a distress series, is reading a price change. Anyone using the total is safe only in the weak sense that the design cannot show a distortion, and the reason it cannot is that the offsetting movement on the IVA margin carries a minimum detectable effect of 9,627 orders against a gross DRO excess of 9,091. A distortion of the total large enough to matter would not have been detected here.

The general lesson survives the withdrawal, because it does not depend on the size of the net effect. Any instrument whose take-up is gated by an access cost is a menu outcome as much as a distress outcome, and the menu changes on dates that are published and easy to control for. The five dated reforms modelled here move DRO volumes by -22.8, +27.3, +13.0, +29.7 and -4.1 per cent respectively. A distress series containing steps of that size, none of them distress, should not be read without them, and a study that aggregates across instruments to avoid the problem is buying safety at the price of the imprecision documented in Section 5.1.

### 6.4 What the supply side suggests

The two market structures moved in opposite directions across the reform: the DRO authorising channel concentrated, from a Herfindahl index of 2,911 in 2023 to 3,797 in 2025, while the IVA provider market fragmented, from 1,278 in 2022 to 769 in 2025, and the DRO share of the combined volume rose from 34.5 to 41.2 per cent before settling at 38.1. The institutional literature on the DRO and IVA boundary would read this as a shift in the balance between a free, adviser-gated, charity-delivered instrument and a fee-charging, commercially delivered one [13, 14]. We report the movement and decline to attribute it, because the referral-fee ban [15] sits inside the same window, because a documented book transfer accounts for part of the DRO concentration, and because firm-level outcomes that would discipline any such claim are not published [12].

### 6.5 Limitations

Seven limitations are load-bearing and are stated together rather than distributed through the paper. First, this is a national policy change with no untreated England and Wales comparison group, so every estimate rests on a modelled counterfactual; that is why twenty-seven are reported, none is suppressed, and six placebos are run. Second, the estimate is not invariant to the counterfactual, and this is the paper's most serious weakness rather than a formality: across the eleven one-at-a-time perturbations the point excess ranges from 2,605 to 11,896 orders, one of them cannot reject zero, and the out-of-sample sign diagnostic that an earlier version used to discard the two weakest is post hoc, is not stated in any design document for this project, and correlates with the estimate it screens at a Spearman of 0.983, so it can only ever discard low estimates. Third, the nominal intervals are too narrow: three of six placebo reforms produce intervals excluding zero, so the machinery's realised two-sided false-positive rate on this series is three in six against a nominal 5 per cent, and every interval in this paper should be read as an understatement. Fourth, the design cannot decompose the surge into substitution and net entry, for the reasons given in Sections 5.1 and 5.9, and it therefore cannot establish that the reform changed the level of the published insolvency total, as Section 5.11 sets out. Fifth, it cannot separate the fee from the June 2024 ceiling change beyond the three-month fee-only window, although within that window and in the joint step model the ceiling contributes nothing measurable. Sixth, the Northern Ireland comparator is very thin, 166 orders in the pre window and 227 in the post, and its twelve-month null carries a minimum detectable differential of 1.33; the staggered-treatment reading is supported by the dated Northern Ireland monetary-limits rule [16] but the Northern Ireland fee timeline is not verified against a primary source here. Seventh, the working-day covariate is our own deterministic construction rather than a published series, and dropping it moves the headline from 9,091 to 8,857.

Two data caveats carried from the source publications also apply. Registrations by firm may be unreliable where IVAs transferred between providers, and a November 2025 case-management migration caused a temporary registration backlog; both fall outside the headline window and touch only the 2025 column of Section 5.10. The Breathing Space series shows an unexplained level break from December 2025, at 3,884 registrations against around 7,700 in preceding months and 4,495 to 5,464 through 2026; this is after the control window used in Section 5.5, which ends March 2025, but the series should not be used past November 2025 without investigation.

## 7 Conclusion

England and Wales abolished a GBP90 fee for the cheapest formal route out of unpayable consumer debt, on a single date, for a population defined by having no surplus income. In the following twelve months there were 9,091 more debt relief orders than a counterfactual fitted on pre-treatment months alone implies, with a 95 per cent interval of 7,409 to 10,864, or 24.7 per cent, or 758 orders a month. The pre-specified attack on that number weakened it substantially without changing its sign. Across eleven one-at-a-time perturbations of the specification, nine counterfactual fit windows and three trend orders, the point excess ranges from 2,605 to 11,896 orders and the fifteen-month fit window cannot reject zero. An out-of-sample sign diagnostic flags the two lowest fit-window specifications, but it correlates with the estimate it screens at a Spearman of 0.983, was not stated in any design document, and can only ever flag low estimates, so we report it and do not filter on it; the least favourable unflagged cut is a cubic trend on the primary window at 6,421 orders, +16.3 per cent, with a lower bound of 408. Against a placebo distribution the estimate carries about 13 percentage points of clear space rather than 24.7, on machinery that returns intervals excluding zero on three of six known nulls. Three untreated gateways, of which the sharpest is a statutory scheme that was free before and after and is entered through the same adviser, reject a common distress shock, and the effect is still running at 804 orders a month after twenty-seven.

The second attack axis, whether this is net new debt relief or displacement from bankruptcy and IVAs, cannot be settled on published data, and we report that rather than repairing it. Net of the modelled offsets the debtor-initiated excess is 1,161 orders with an interval of -7,986 to +9,942, and the net-entry share of 12.8 per cent has an interval from -89.1 to +111.1 per cent against a minimum detectable IVA offset of 9,628. The cross-section of 294 local authorities rejects one-for-one substitution decisively and prices nothing.

Three things follow for readers outside the debt-relief literature. A monetary access cost of GBP90 gated about a quarter of the caseload of a statutory relief instrument, which is a large number for a small price and is what a liquidity-dominated model of filing predicts. The incidence of removing it was progressive in absolute terms and flat in proportional terms, so a uniform price ordeal on a non-uniform eligible population delivers its benefit where the eligible population is, not where the behavioural response is largest. And the composition of the England and Wales individual insolvency series changed sharply across the reform year while its total did not detectably change at all, so any study using the instrument split as a distress proxy across April 2024 is reading a price change, while any study using the total is relying on offsets this design cannot measure. An earlier version of this paper put the second of those points as a claim that 58 per cent of the published rise was the fee and that the series overstates distress by a factor of about 2.4; that claim is withdrawn in Section 5.11 rather than softened, because the estimator applied to the published total gives an excess whose interval spans zero.

## References

[1] Insolvency Service (2026). Individual Insolvency Statistics, June 2026. Official statistics release, published 17 July 2026, including the long-run monthly series in CSV format, the monthly data tables workbook (Tables 1a to 9, comprising the England and Wales instrument series, Table 8 Scotland sourced from the Accountant in Bankruptcy, Table 9 Northern Ireland sourced from the Department for the Economy, and Tables 7a and 7b DRO authorising bodies) and the accompanying commentary notes dating the DRO reforms. Open Government Licence v3.0. https://www.gov.uk/government/statistics/individual-insolvencies-june-2026

[2] Insolvency Service (2025). Changes to Debt Relief Order criteria: Post Implementation Review. PIR No. DBT-067-25-INSS, dated 18 December 2025, signed 20 April 2026; published as UK Impact Assessment 2025 No. 233. https://www.legislation.gov.uk/ukia/2025/233

[3] Regulatory Policy Committee (2026). RPC opinion: changes to Debt Relief Order criteria (PIR). RPC-DBT-26160-PIR(1), 2 June 2026. Rating: green, fit for purpose.

[4] Antill, S., Jenke, E., and Kluender, R. (2025). The Costs of Bankruptcy Misperceptions. Working paper, Harvard Business School, 13 November 2025. A June 2026 version circulates under the title "Misperceptions and Ordeals in Consumer Bankruptcy"; figures cited here are from the November 2025 version.

[5] Gross, T., Notowidigdo, M. J., and Wang, J. (2014). Liquidity Constraints and Consumer Bankruptcy: Evidence from Tax Rebates. Review of Economics and Statistics, 96(3), 431-443. DOI 10.1162/REST_a_00391.

[6] Gross, T., Kluender, R., Liu, F., Notowidigdo, M. J., and Wang, J. (2021). The Economic Consequences of Bankruptcy Reform. American Economic Review, 111(7), 2309-2341. DOI 10.1257/aer.20191311.

[7] Indarte, S. (2023). Moral Hazard versus Liquidity in Household Bankruptcy. The Journal of Finance, 78(5), 2421-2464. DOI 10.1111/jofi.13263.

[8] Deshpande, M., and Li, Y. (2019). Who Is Screened Out? Application Costs and the Targeting of Disability Programs. American Economic Journal: Economic Policy, 11(4), 213-248. DOI 10.1257/pol.20180076.

[9] Finkelstein, A., and Notowidigdo, M. J. (2019). Take-Up and Targeting: Experimental Evidence from SNAP. Quarterly Journal of Economics, 134(3), 1505-1556. DOI 10.1093/qje/qjz013.

[10] Spooner, J., and Schwartz, S. (2025). The local injustice of bankruptcy: geographical variation in access to debt relief in England. Journal of Law and Society, 52(4), 606-627. DOI 10.1111/jols.70030.

[11] Insolvency Service (2026). Individual Insolvencies by Location, Age and Gender, England and Wales, 2025. Official statistics release, published 27 March 2026. Open Government Licence v3.0. https://www.gov.uk/government/statistics/individual-insolvencies-by-location-age-and-gender-england-and-wales-2025

[12] Insolvency Service (2026). Individual Voluntary Arrangements: Outcomes and Providers 2025. Official statistics release, published 27 February 2026. Open Government Licence v3.0. https://www.gov.uk/government/statistics/individual-voluntary-arrangements-outcomes-and-providers-2025

[13] Walters, A. (2009). Individual voluntary arrangements: A "fresh start" for salaried consumer debtors in England and Wales. International Insolvency Review, 18(1), 5-36. DOI 10.1002/iir.166.

[14] Wang, X., and Ward, A. M. (2023). Socio-economic framework for the design of national household insolvency systems. Socio-Economic Review, 21(3), 1473-1499. DOI 10.1093/ser/mwad011.

[15] Financial Conduct Authority (2023). Policy Statement PS23/5: Debt packagers: feedback to CP23/5 and final rules. Ban on debt packager referral fees, in force 2 October 2023.

[16] The Insolvency (Monetary Limits) (Amendment) Order (Northern Ireland) 2024, SR 2024 No. 152. Approved by the Northern Ireland Assembly 2 July 2024, in operation 8 July 2024, with the accompanying Department for the Economy regulatory impact assessment.

[17] Ministry of Housing, Communities and Local Government (2019). English Indices of Deprivation 2019, File 10: local authority district summaries (lower-tier). Published 26 September 2019. Open Government Licence v3.0. https://www.gov.uk/government/statistics/english-indices-of-deprivation-2019

[18] Wedderburn, R. W. M. (1974). Quasi-likelihood functions, generalized linear models, and the Gauss-Newton method. Biometrika, 61(3), 439-447. DOI 10.1093/biomet/61.3.439.

[19] Bernal, J. L., Cummins, S., and Gasparrini, A. (2017). Interrupted time series regression for the evaluation of public health interventions: a tutorial. International Journal of Epidemiology, 46(1), 348-355. DOI 10.1093/ije/dyw098.

[20] Newey, W. K., and West, K. D. (1987). A Simple, Positive Semi-Definite, Heteroskedasticity and Autocorrelation Consistent Covariance Matrix. Econometrica, 55(3), 703-708. DOI 10.2307/1913610.

## Appendix A. Reproduction

The pipeline is five Python scripts and one shared estimator module, run in order on a shared virtual environment with a fixed seed of zero. Script 01 ingests the five source files and builds the monthly England and Wales panel, the Northern Ireland monthly panel, the Scotland quarterly panel, the local-authority panel with its deprivation join, the channel and provider tables and the working-day series. Script 02 names and computes the abstract-carrying statistic of Section 5.1 and contains no robustness checks. Script 03 is the attack of Sections 5.4, 5.5 and 5.7, and was written and run before any defence was drafted. Script 04 computes the supporting findings of Sections 5.8 to 5.11. Script 9x, added after an adversarial verification pass, computes the trend-order sweep of Table 5a and the full nine-by-three cross, the correlation between the sign diagnostic and the estimate it screens, the three attributions of Table 12, the reconciliation of the debtor-initiated excess with Table 2, the placebo false-positive count and the three-level local-authority coherence check of Section 3.3. Each writes a machine-readable JSON file, and re-running the four analysis scripts reproduces byte-identical output.

Every number in this manuscript is taken from those JSON files or from the project results file that summarises them. Source files are recorded in the project data manifest with URL, byte count, sha256 digest and licence; all are open direct downloads under the Open Government Licence v3.0, retrieved on 20 July 2026.
