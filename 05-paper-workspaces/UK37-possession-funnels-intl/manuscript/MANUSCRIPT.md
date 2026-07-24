# Default Without Dispossession: Arrears-to-Possession Funnels in Four Legal Systems
Target journal: Journal of Financial Stability (ladder: Journal of Banking and Finance, Journal of Housing Economics)
Manuscript type: Full-length research article
Status: Draft for submission. All reported figures are produced by a deterministic seeded pipeline on open Central Bank of Ireland, Courts Service of Ireland, FCA/Bank of England, Ministry of Justice, Freddie Mac, FHFA, INE and CGPJ data, and are frozen in the project results file.

Kieran Zhane
Independent Author
kieranzhane@gmail.com

## Abstract

Across four legal systems, whether a mortgage in deep arrears ends in dispossession differs by an order of magnitude that the severity of the arrears cannot account for. A given deep-arrears stock therefore carries different latent loss and loss timing across enforcement regimes, so cross-country arrears and non-performing-loan monitoring on the stock alone compares non-commensurable quantities. We place the arrears-to-possession funnels of four systems side by side on open data, holding the calendar fixed and varying the jurisdiction. Per 1,000 accounts more than 90 days in arrears in 2024, the United Kingdom, on the regulator's UK-wide return, completed 44.7 dispossessions and Ireland 3.3, a gap of 13.4 times. We pre-specified two attacks and the gap survived both. Matching on arrears depth through a published balance-to-days crosswalk did not close the gap, because Ireland's arrears stock is far deeper than the United Kingdom's; a stock-flow convention grid never took the like-for-like ratio below 11.6 times (2025 cut, sampling interval 9.7 to 13.8), the least favourable defensible number. The United States supplies the loss-timing contrast the design predicts, measured censoring-aware on loan-level data: at matched 180-day severity non-judicial states complete forced sales about 1.45 times as fast as judicial states, at least 1.36 times across every state classification, while the eventual probability of forced sale differs by only 5.5 points. Conduct regulation compresses the level; judicial process adds delay. Ireland's funnel is saturated rather than empty, two-fifths of its in-court stock past a first hearing for more than two years.

## 1 Introduction

A household falls the same distance behind on its mortgage in Dublin, in Manchester, in Phoenix and in Madrid. Whether it loses its home is not well predicted by how far behind it is. It differs across the enforcement institution that sits between the arrears and the sale. This paper measures that institution, in four legal systems, on public data, by placing their arrears-to-possession funnels next to one another with the calendar held fixed and the jurisdiction varied.

The observation that arrears need not lead to possession is not new for the United Kingdom. A companion study in this programme established, for one country across three episodes, that possession compression is a regulated-book phenomenon: the scope-consistent compression factor on the United Kingdom regulated book runs from 2.55 to 3.82 across cuts against 2009, while the non-regulated book shows episode parity, and the compression tracks the arrival of conduct regulation rather than the state of the cycle [1]. That design holds the jurisdiction fixed and varies the episode. The question it cannot answer is whether the compression it measures is a British institutional anomaly or an instance of a general fact about enforcement regimes. Answering that requires holding the episode fixed and varying the jurisdiction, which is what this paper does.

The four systems are chosen to span the institutional range. Ireland is the developed-world extreme. It carries the largest deep-arrears stock in Europe relative to its book, its repossession flow is throttled by the Code of Conduct on Mortgage Arrears [2] and by the legal lacuna the 2011 Dunne judgment opened in the statutory basis for possession orders [3], and its courts are full of cases that never resolve. The United Kingdom is the second matched-severity system, carried from the companion study: its Mortgage Lenders and Administrators Return arrears and possession statistics cover the regulated and non-regulated book across the whole United Kingdom, while its court-stage statistics are England and Wales, and it is a conduct-regulated system that nonetheless completes dispossessions at a rate an order of magnitude above Ireland's. The United States supplies two cells in one system and a within-country confirmatory contrast: non-judicial states, where the lender may sell without a court, are the least frictional benchmark available on open microdata, and judicial states, where a court is required, add procedural friction without conduct regulation. Spain is the intermediate flows case, a system that initiates foreclosure at scale and completes it at a falling rate under successive moratoria, but which publishes no account-level arrears stock and therefore enters this paper as a flows-and-events panel only, outside the matched-severity comparison.

The question matters for financial stability, and not only for housing policy. Stability monitoring reads a deep-arrears or non-performing-loan stock as a quantity of latent loss waiting to crystallise, and cross-country surveillance compares those stocks directly [4, 5]. If the same deep-arrears stock converts to realised loss at rates that differ by an order of magnitude across enforcement regimes, then that comparison is between quantities that are not commensurable: forbearance and slow enforcement can hold a stock open for years without resolving it, which converts a flow problem into a stock problem and can leave an overhang of unresolved exposures on lender balance sheets, the mechanism that the non-performing-loan and forbearance-as-ratchet literature identifies as a drag on new lending and restructuring [6, 7]. The size of the wedge between the arrears stock and the realised-loss flow is therefore itself a financial-stability object, and it is an object that only a cross-system comparison can measure.

The design has a sharp prediction that separates two mechanisms a single-country study cannot tell apart. Conduct regulation, of the Irish or British kind, operates on the level: it makes dispossession rare conditional on arrears, by forbearance requirements, mandatory alternatives and cooperation frameworks that a lender must exhaust before it may complete. Judicial process, of the American kind, operates on the timing: it makes dispossession later conditional on default, by inserting a court, but it does not by itself make the eventual outcome much less likely once severity is matched. The prediction is therefore a two-signature contrast. Conduct-regulated systems should show level compression, a low probability of dispossession at matched arrears depth. The judicial United States should show delay, a longer time to completion at matched severity, but only a modest level gap against non-judicial states. If the two signatures separate as predicted, the observed cross-system differences are more plausibly read as enforcement institutions than as the composition of the arrears book, which is the thing the two pre-specified attacks in this paper exist to rule out.

The contribution is measurement, and it is fourfold. First, no study has put the arrears-to-dispossession funnels of several enforcement regimes side by side on public data at a common annual grain, and none has done so with the arrears severity matched across the definitional wedges that separate the systems' own statistics. Second, the matched-severity comparison is defended against its two most obvious confounds before any construction is offered: a severity-mix attack, because the systems measure arrears depth in incompatible units, and a stock-flow attack, because a ratio of a flow to a stock can be manufactured by the choice of convention. Third, the paper carries the two-signature contrast through to the American loan-level data, where composition can be controlled at the level of the individual loan, and confirms the predicted separation. Fourth, and this is the financial-stability contribution, the paper measures the commensurability wedge directly: a given deep-arrears stock carries different latent loss and different loss timing across enforcement regimes, so a monitor that compares arrears or non-performing-loan stocks across systems without conditioning on the enforcement funnel is comparing non-comparable quantities, and the size of that wedge is quantified here for four systems.

Seven findings follow, and the order is deliberate. Finding 1 is the headline and it is stated with both attacks already run: the United Kingdom dispossesses at 13.4 times the Irish rate per deep-arrears case in 2024, the gap survives severity matching and the stock-flow grid, and the American judicial cell shows the predicted delay without matched-severity level compression. Finding 2 opens the Irish funnel stage by stage and shows that it is saturated rather than empty: cases enter, and then do not convert. Finding 3 establishes that the American delay signature is robust to the state classification, to the COVID window and to the era, once right-censoring is handled correctly. Finding 4 confirms the loan-level American arm against the whole-Enterprise book. Finding 5 measures Spain as flows. Finding 6 documents the Irish shadow stock inside the courts. Finding 7 reconciles the one data-quality question the Irish repossession series raises and shows the headline is unaffected by it.

## 2 Related work and position

### 2.1 The nearest neighbours

The nearest neighbour on the Irish arm by design is O'Malley [8], who uses the enforcement lapse created by the Dunne judgment as a source of variation in repossession risk and shows, on restricted loan-level Central Bank of Ireland data, that a fall in the probability of repossession raises mortgage default. That paper identifies a behavioural response to one Irish enforcement shock, using confidential microdata and a causal design. This paper does something different and complementary: it measures the full funnel, from arrears stock through proceedings and orders to completed dispossession, in four systems, on open data, with the severity matched across systems and the American loss-timing arm attached. Where O'Malley asks how borrowers respond to a change in enforcement within Ireland, we ask how the enforced outcome itself differs across enforcement regimes at a fixed point in the cycle. We do not claim a causal identification; the cross-system comparison is a descriptive contrast of institutions.

O'Malley sits within a broader established empirical literature on mortgage arrears and forbearance in Ireland, built largely on confidential Central Bank of Ireland loan-level data. Kelly and O'Malley model the credit risk of the Irish mortgage book and the transitions into and out of arrears [9]; Kelly and McCann show that the depth of arrears strongly governs the probability of cure, so that long-term arrears are far less likely to resolve [10]; Lydon and McCann relate the arrears stock to the income distribution of borrowers [11]; and Danne and McGuinness study the performance of restructured loans after permanent modification [12]. That corpus establishes the scale and persistence of Irish arrears and the central role of forbearance in holding the stock open, and this paper takes those facts as given rather than re-deriving them; its contribution is to place the resulting dispossession funnel against other systems on open data.

The nearest neighbours on the American arm are the judicial-versus-non-judicial foreclosure literature. Mian, Sufi and Trebbi [13] use the judicial requirement as an instrument for the speed and volume of foreclosure and trace its effect on house prices and the real economy. Gerardi, Lambie-Hanson and Willen [14] show that borrower-protection requirements, including the judicial route, lengthen the foreclosure timeline without materially changing the eventual outcome for most borrowers. Our American arm is confirmatory with respect to that result rather than novel against it: it reproduces the delay-without-prevention signature on a matched-severity funnel keyed on the first entry into 180-day delinquency, and its role in this paper is to supply the uncompressed non-judicial benchmark and the judicial delay cell so that the Irish extreme, which the American within-country contrast alone cannot reach, can be located against a control system where composition is observed at the individual loan.

The nearest neighbour by construction is the companion United Kingdom study [1], which assembled the United Kingdom series this paper reuses and specified the attack battery this paper inherits. That study holds the jurisdiction fixed and varies the episode; this one holds the episode fixed and varies the jurisdiction. It is a successor, not a duplicate: it reuses the assembled Mortgage Lenders and Administrators Return and Ministry of Justice series and the least-favourable-cut discipline, and it adds three jurisdictions, the severity crosswalk, and the American loan-level loss-timing arm.

### 2.2 The classification we rely on

The American arm depends on a classification of states into judicial and non-judicial foreclosure regimes, and we take it from Ghent and Kudlyak [15], whose table 1 classifies the states by foreclosure procedure and recourse. We use their judicial classification directly: 21 judicial states, with a set of five states whose classification is genuinely contested in the legal and empirical literature, namely Hawaii, Massachusetts, Maryland, Nebraska and Rhode Island, held out of the baseline and tested separately under alternative assignments. Ghent and Kudlyak established the classification in the course of estimating the effect of recourse on default; we reuse only the procedural classification, not their recourse estimates, and we report the sensitivity of every American figure to the treatment of the ambiguous set.

### 2.3 Position

The financial-stability reading of the result draws on two further literatures. The first is the non-performing-loan and forbearance literature, which treats an unresolved distressed-loan stock as a drag on bank balance sheets and on the supply of new credit, whether framed as a supervisory problem for European banks [4, 5, 6] or as the zombie-lending and depressed-restructuring channel identified for Japan [7]. The second is the cross-country creditor-rights and debt-enforcement tradition, which documents that the legal machinery of enforcement, its speed, cost and completeness, varies enormously across countries and shapes credit outcomes [16, 17], and which the World Bank operationalised as cross-country benchmarks of contract enforcement and insolvency resolution [18]. This paper contributes a directly measured enforcement-outcome wedge to those literatures: it quantifies, on realised dispossession flows over matched deep-arrears stocks, how far apart four systems sit.

Stated narrowly, so that it survives contact with the works above: no study has assembled the arrears-to-possession funnels of Ireland, the United Kingdom, the United States and Spain on open data at a common grain, matched the arrears severity across the systems' incompatible measurement units with a published crosswalk, defended the resulting cross-system ratio against a severity-mix attack and a stock-flow attack, and separated conduct-driven level compression from judicial delay using loan-level data where composition is controlled at the individual loan. The object sits in the intersection of the Irish enforcement literature [8, 9, 10, 11, 12], the American foreclosure-delay literature [13, 14], the single-country compression result [1] and the cross-country enforcement and non-performing-loan literatures [4, 5, 6, 7, 16, 17, 18], rather than in open ground, and we write it as an intersection paper.

## 3 Data

Every series is open, and every series was retrieved by direct download with no registration, no login and no paywall of any kind. Provenance is recorded in Table 1 and in full, with byte counts and sha256 digests, in the project data manifest. One scope point governs the headline throughout: the United Kingdom Mortgage Lenders and Administrators Return covers the FCA-regulated and non-regulated residential book across the whole United Kingdom, so the possession-intensity comparison is a United Kingdom quantity, whereas the Ministry of Justice court-stage series used in the funnel of Finding 2 is England and Wales. Where the two scopes are combined in a single stage table they are labelled as such.

Table 1. Data sources. All licences permit reuse; all downloads were open. Coverage is the span used in this paper, not necessarily the full published span.

| system | source | series used | licence | coverage |
|---|---|---|---|---|
| Ireland | Central Bank of Ireland, Residential Mortgage Arrears and Repossessions Statistics [19] | arrears by days-past-due bucket, accounts in legal proceedings, duration in proceedings, repossessions split on-order versus voluntary; PDH and BTL, banks and non-banks | CC BY 4.0 | quarterly 2009Q3 to 2026Q1; latest complete quarter 2025Q4 |
| Ireland | Courts Service of Ireland, open data and annual reports [20] | Property (Possession) incoming and resolved by court; Circuit Court orders granted and not granted | CC BY 4.0 (CSV); Irish PSI (PDF) | annual 2016 to 2024 |
| United Kingdom | FCA/Bank of England, Mortgage Lenders and Administrators Return, table 1.7 [21] | arrears stock by arrears-balance band, new possessions including voluntary, in-possession stock; United Kingdom, regulated and non-regulated | reuse with attribution | quarterly 2007Q1 to 2026Q1 |
| England and Wales | Ministry of Justice, mortgage and landlord possession statistics [22] | possession claims, orders, warrants and county-court repossessions; England and Wales | Open Government Licence v3 | annual 1999 to 2026Q1 |
| United States | Freddie Mac, Single-Family Loan-Level Dataset [23] | origination and monthly performance, state, ever-180-days-delinquent flag, zero-balance disposition code and date | Freddie Mac Terms of Use (research; no redistribution of rows) | 107 origination quarters 1999Q1 to 2025Q3; 5,350,000 loans |
| United States | FHFA, Foreclosure Prevention, Refinance and FPM Report [24] | Enterprise delinquency buckets and completed foreclosure and third-party sales; Fannie Mae plus Freddie Mac | US public domain | quarterly 2022Q1 to 2026Q1 |
| Spain | INE, Estadistica sobre Ejecuciones Hipotecarias [25] | foreclosure initiations on habitual dwellings of natural persons | INE open data | quarterly 2014T1 to 2026T1 |
| Spain | CGPJ, Efecto de la crisis en los organos judiciales [26] | foreclosure filings by regional high court; evictions carried out by originating procedure | CGPJ open data | quarterly 2007T1 to 2026T1; evictions by procedure 2013T1 onward |

Three properties of the data govern what can and cannot be claimed, and each is a measured object rather than an assumption.

First, the systems measure arrears severity in incompatible units. Ireland and the Freddie panel measure days past due; the Mortgage Lenders and Administrators Return arrears stock is measured as the arrears balance expressed as a share of the loan balance, banded from 1.5 per cent upward; Spain publishes no account-level arrears stock at all. The days-versus-balance wedge is bridged by an explicit crosswalk with sensitivity bounds, set out in Section 4.3, and the Spanish absence is why Spain is a flows panel and not part of the three-system matched-severity claim. The construction of the United Kingdom arrears and possession series from the return, including the fields, bands and scope, is set out in full in Appendix C so that the paper is self-contained and does not rely on the companion study for its construction.

Second, the Irish court-side granularity is uneven. The Courts Service open CSVs cover incoming and resolved possession cases for 2017 to 2024 only; orders granted, and years before 2017, are annual-report grade. We transcribed the orders-granted series from eight annual report PDFs with page-level provenance, cross-checking every value against a later vintage of the same report where one exists (Section 5.2). Orders granted are Circuit Court only; the Circuit Court carries 78 to 94 per cent of incoming possession cases across the years with a published jurisdiction split, 78 per cent in 2017 and 94 per cent in 2024, and the High Court publishes no granted split.

Third, the Central Bank arrears buckets changed twice, the over-180-day bucket running from 2009Q3 to 2012Q2, the over-720-day bucket from 2012Q3 to 2019Q2, and finer buckets thereafter. The over-720 splice steps by minus 5.5 per cent across the 2019Q2 to 2019Q3 boundary, within the prevailing quarterly decline. The 2026Q1 vintage is partial and no 2026 figure enters any headline or attack cell.

The American counts are sample-scaled: the Freddie panel is the 30-year fixed conventional book at 50,000 loans per origination quarter, so only probabilities, survival medians and per-exposure intensities travel across systems, never raw counts. Small counts are handled throughout by reporting counts beside rates and attaching exact intervals; Ireland's 2024 dispossession numerator is 109 properties, and nothing in the headline rests on a cell smaller than the 82-order trough of 2021, which is reported descriptively only.

## 4 Methods

### 4.1 The statistic, named before the attack

The abstract-carrying statistic was fixed in the estimation script before any attack was run: the matched-severity dispossession intensity for 2024, defined as completed dispossessions per 1,000 deep-arrears cases in the three systems that publish an arrears-severity stock, together with its two compressions. The first compression is the United Kingdom over Ireland intensity ratio, Mortgage Lenders and Administrators Return new lender possessions per 1,000 return arrears cases at the fourth-quarter stock over Irish completed repossessions including voluntary surrender per 1,000 accounts more than 90 days past due at the fourth-quarter stock. The second is the United States judicial over non-judicial delay signature at matched 180-day severity, measured censoring-aware on the Freddie loan-level panel under the Ghent and Kudlyak classification with the five ambiguous states held out: the Kaplan-Meier median time from first entry into 180-day delinquency to completed forced sale over all such loans, with the completion-flow hazard and the restricted-mean survival time carried as the censoring-robust magnitudes. Naming and then attacking the statistic before defending its construction is what disciplines a cross-system comparison against a specification search.

### 4.2 Intensities and intervals

Each system's dispossession intensity is a completed-dispossession flow over a deep-arrears stock, expressed per 1,000. For Ireland the numerator is repossessions including voluntary surrender and abandonment, matching the return possession count which also includes voluntary possession, and the denominator is accounts more than 90 days past due at the fourth-quarter stock. For the United Kingdom the numerator is return new possessions and the denominator is return arrears cases at the fourth-quarter stock. Counts are reported beside every rate.

The dispossession count in each system is treated as a Poisson realisation given the stock, so each intensity carries an exact Poisson interval on its count, and the cross-system ratio carries an exact conditional-binomial interval after adjustment for the two exposures. These intervals are sampling-only: they condition on the observed stocks and quantify the noise in the flow counts alone, not the definitional choices that set the denominator. The primary uncertainty object for the headline is therefore not the sampling interval but the stock-flow convention grid of Section 4.4, which spans the plausible ways of forming the ratio and is reported as a range for each year. The Irish numerator additionally carries non-sampling noise, because the published possession-stock identity balances exactly in only 42.5 per cent of fully populated cells (Finding 7), so the sampling interval is an underestimate of the total uncertainty on the Irish rate and is read alongside the reconciliation bounds rather than on its own.

The American probability of completion given entry into 180-day delinquency carries a Wilson interval. The American delay statistic is censoring-aware: for every loan that ever reaches 180 days past due the pipeline forms a duration from that entry to completed forced sale, right-censoring the loans that never complete at their last observed performance month, estimates the Kaplan-Meier survival function per regime, and reads off the median time to completion. The delay ratio is bootstrapped directly, resampling loans with replacement within each regime, which is the single stochastic element in the pipeline. Because under half of these loans ever complete a forced sale, the Kaplan-Meier median lies deep in the sparse right tail and is fragile; the completion-flow hazard (completions per 1,000 post-180-day loan-years), the restricted-mean survival time to a common horizon, and a lower-quantile time-to-completion are therefore carried as censoring-robust magnitudes, and the judicial-slower sign rests on those.

### 4.3 The severity crosswalk

The severity-mix attack requires the United Kingdom arrears bands, which are measured as the arrears balance as a share of the loan balance, to be expressed in days past due so that they can be matched to the Irish and American day counts. The mapping is annuity arithmetic. For a fully amortising loan at annual rate $r$ with $n$ monthly payments remaining, the scheduled monthly payment as a share of the outstanding balance is

$$ m(r,n) = \frac{i}{1 - (1+i)^{-n}}, \qquad i = \frac{r}{12} , $$

and an arrears balance equal to a share $b$ of the loan balance corresponds to a minimum time past due of

$$ d_{\min}(b) = 30.44 \, \frac{b}{m(r,n)} \text{ days} , $$

where 30.44 is the mean days per month. The interpretation is a bound: a balance share $b$ implies at least $b/m$ months past due, with equality only when payments have stopped entirely, because any partial payment lengthens the time needed to accumulate a given arrears balance. This makes the denominator side of the mapping conservative for the gap in a direction we make explicit in Section 6.1: a balance band maps to a minimum days-past-due, so the matched United Kingdom denominators, if anything, include shallower loans than the Irish day-count cut they are matched to.

The crosswalk carries two distinct axes of sensitivity, which are kept separate. The first is the annuity grid: because no public United Kingdom loan-level arrears data exists to validate the mapping empirically, the payment share $m(r,n)$ is recomputed across a grid of $r$ from 2 to 6 per cent and remaining term from 10 to 25 years, with the central case fixed at $r = 4$ per cent and 20 remaining years ($m = 0.606$ per cent per month), and the full band-edge and threshold grid ships as Appendix Table A1. Under the central case the 90-day cut maps to a 1.79 per cent balance share, the 180-day cut to 3.58 per cent and the 720-day cut to 14.33 per cent; across the grid these ranges are 1.25 to 3.28, 2.51 to 6.56 and 10.03 to 26.26 per cent respectively. The second axis is band-edge selection: because a mapped day-cut generally falls inside a published arrears band rather than on its edge, each Irish cut is matched to a loose United Kingdom band edge (the lower edge of the straddled band, including the whole band), a tight edge (the next edge up, dropping the straddled band), and where available a grid-maximum edge, so that the reported ratio is bracketed by the choice of band edge as well as by the annuity parameters. The loose, tight and grid-maximum labels in Section 6.1 are band-edge choices at the central annuity case; the annuity grid is the separate robustness reported in Appendix Table A1.

### 4.4 The two attacks

Attack 1 is severity matching. The concern is that Ireland's arrears stock is far deeper than the United Kingdom stock, with 57.9 per cent of the Irish over-90-day stock more than 720 days past due at 2024Q4, so that an unmatched ratio could reflect the composition of the two books rather than the intensity of enforcement. Each intensity is recomputed at matched arrears depth using the crosswalk, at the 90-day, 180-day and 720-day cuts, with the United Kingdom bands taken at the loose, tight and grid-maximum edges that bracket each cut. The United Kingdom denominators exclude cases already in possession, and on both sides the numerator is all completed dispossessions attributed to the matched stock under a common upper-bound convention, the properties of which are set out with the results in Section 6.1.

Attack 2 is stock-flow consistency, the lesson inherited from the companion study. Both intensities are recomputed as an annual flow over a stock under a common convention grid: the denominator taken at each of the four quarters, at the four-quarter mean and at the prior-year fourth quarter; the United Kingdom arrears stock taken including and excluding in-possession cases; and the Irish numerator taken including and excluding voluntary surrender. Because the return possession count includes voluntary possession, the like-for-like scope is voluntary-included on both sides; dropping voluntary surrender from the Irish numerator only is reported as a scope sensitivity, not used in the headline.

The American classification attack re-runs the delay ratio under six schemes: the baseline with the ambiguous set held out, a practice convention assigning Maryland to judicial and the rest to non-judicial, the ambiguous set all to judicial, all to non-judicial, the baseline excluding COVID-era entries into 180-day delinquency, and the baseline restricted to 2007 to 2012 entries.

### 4.5 Determinism

The pipeline is deterministic with a fixed seed of zero. The only stochastic element is the seeded bootstrap on the American statistics, namely the completer-conditional median bootstrap and the direct Kaplan-Meier delay-ratio bootstrap. A second end-to-end run reproduced every results file byte-identically. Measured script runtimes are between 0.7 and 15 seconds.

## 5 Results

### 5.1 Finding 1: the gap survives both attacks

Table 2 gives the two matched-severity intensities for 2024 with counts beside rates, as the small-count discipline requires. The United Kingdom row is on the Mortgage Lenders and Administrators Return basis, which covers the regulated and non-regulated book across the whole United Kingdom; it is not England and Wales, and the England and Wales court-stage series enters only in the funnel of Section 5.2.

Table 2. Matched-severity dispossession intensity, 2024. Ireland: completed repossessions including voluntary surrender per 1,000 accounts more than 90 days past due at 2024Q4. United Kingdom: return new possessions per 1,000 return arrears cases at 2024Q4, regulated and non-regulated book, United Kingdom-wide. Intervals are exact Poisson on the count and are sampling-only, conditional on the observed stocks.

| system | dispossessions | deep-arrears stock | per 1,000 | 95% CI (sampling-only) |
|---|---:|---:|---:|---|
| Ireland (more than 90 days past due) | 109 | 32,694 | 3.33 | 2.74 to 4.02 |
| United Kingdom (all MLAR arrears cases) | 8,209 | 183,658 | 44.70 | 43.74 to 45.67 |

The United Kingdom dispossesses at 13.4 times the Irish rate per deep-arrears case, with a 95 per cent conditional-binomial interval of 11.1 to 16.2 that is sampling-only. In 2025 the same construction gives Ireland 4.80 per 1,000 on 127 repossessions and the United Kingdom 55.59, a gap of 11.6 times (9.7 to 13.8). The uncertainty that matters more than the sampling interval is the stock-flow convention grid: across the plausible conventions the 2024 ratio spans 13.4 to 14.9 times (Section 6.2), and it is that range, not the narrower sampling interval, that is the primary uncertainty object for the headline.

Both attacks leave the gap intact. The severity-matching attack of Section 6.1 does not close the gap in any matched cell; under the upper-bound convention it uses, the matched ratio never falls below the unmatched value. The stock-flow convention grid of Section 6.2 never takes the like-for-like ratio below 13.4 times in 2024 or 11.6 times in 2025. The least-favourable-cut rule quotes the minimum over every computed cut, matched and convention alike, which is an anti-cherry-picking device: rather than selecting the most favourable specification, the abstract quotes the smallest ratio any defensible construction produces, so the apparent multiple-comparisons exposure of running many cuts is converted into a floor. That minimum is 11.6 times, the 2025 fourth-quarter convention cut; the per-year floors are 13.4 times in 2024 and 11.6 times in 2025, and the matched-severity cells lie above both. The attack outcome is SURVIVES.

The American companion signature separates the two mechanisms as the design predicts, and it is reported censoring-aware. At matched 180-day severity, non-judicial states complete forced sales about 1.45 times as fast as judicial states, a completion hazard of 131 against 90 completions per 1,000 post-180-day loan-years, and at least 1.36 times as fast at the least-favourable state classification. The Kaplan-Meier median time from entry into 180-day delinquency to completed forced sale is 1.23 times longer in judicial states (125 against 102 months, direct-bootstrap 95 per cent interval 1.13 to 1.32), a magnitude that is tail-fragile because under half of these loans ever complete. The level gap is modest: the probability of forced sale given ever reaching 180 days past due is 0.309 in judicial states (Wilson 0.306 to 0.312, 24,628 of 79,790) against 0.363 in non-judicial states (0.360 to 0.367, 33,320 of 91,685), a level difference of minus 5.5 points, about a 15 per cent relative reduction. Conduct-regulated Ireland shows level compression, dispossession rarely happening at all; the American judicial cell shows delay, dispossession happening later at a similar eventual level; the predicted two-signature contrast is present in the data.

### 5.2 Finding 2: the Irish funnel is saturated, not empty

The Irish enforcement pipeline is not idle. Table 3 walks 1,000 deep-arrears accounts through the two conduct-regulated funnels for 2024. The stages are same-year cross-sections, not entry-cohort probabilities: an order granted in a year does not resolve to a repossession in the same year, because of the pipeline lag between stages, so the ratios describe the standing throughput of the funnel in a calendar year rather than the fate of a tracked cohort. The public aggregates cannot support entry-cohort funnels for either system, which is a stated limit rather than an approximated one.

Table 3. Funnel stages per 1,000 deep-arrears cases, 2024, same-year cross-section. Ireland: per 1,000 accounts more than 90 days past due. United Kingdom column: per 1,000 return arrears cases, but the claims and orders rows are Ministry of Justice England and Wales counts and the dispossessions row is return (United Kingdom) possessions, so the United Kingdom column mixes an England and Wales court numerator with a United Kingdom denominator and is labelled accordingly (a scope wedge documented in the companion study).

| stage | Ireland | United Kingdom |
|---|---:|---:|
| in legal proceedings (stock) | 141 | not comparable |
| new proceedings or claims in year | 35 | 126 |
| orders granted in year | 4.3 | 80 |
| completed dispossessions in year | 3.3 | 45 |

Ireland lodges new proceedings against 35 of every 1,000 deep-arrears accounts and already holds 141 of them in legal proceedings, yet grants only 4.3 possession orders and completes only 3.3 dispossessions per 1,000, of which 1.6 on foot of an order. The probability that a decided Circuit Court possession case ends in a granted order is 0.472 (Wilson 0.416 to 0.528) in 2024. The England and Wales court stages, by contrast, convert 126 claims per 1,000 into 80 orders and the United Kingdom completes 45 dispossessions per 1,000, with an order granted in 0.631 of same-year claims. The Irish funnel leaks at every stage: it is saturated at entry and non-converting thereafter.

The orders-granted series, transcribed at the data-real gate from the annual report PDFs with page-level provenance, is given in Appendix Table A3. Every value is machine-extracted, and all seven cross-vintage restatements agree exactly. Orders granted fell 87 per cent from 2016 to 2024, from 1,088 to 141, while the deep-arrears stock remained the largest in Europe. Granted plus not-granted equals the Circuit Court resolved-by-court count exactly in every year except 2020, where the published table is itself internally short by 20 cases, a discrepancy we record rather than smooth. Not-granted is unpublished for 2018. This is the court-side granularity limit the data-real gate required be pinned, and it is now a documented feature of the released panel rather than an open question.

### 5.3 Finding 3: the American delay signature is sign-robust and its magnitude is modest under censoring

Table 4 reports the American delay signature under six classification schemes on the 5,350,000-loan panel, measured censoring-aware. The Kaplan-Meier median is the median months from entry into 180-day delinquency to completed forced sale over all such loans, with the loans that never complete right-censored; the delay ratio is bootstrapped directly.

Table 4. Judicial versus non-judicial forced-sale completion at matched 180-day severity, six classification schemes, censoring-aware. KM median is the Kaplan-Meier median months to completed forced sale over all loans ever 180 days past due; the delay ratio is the direct-bootstrap ratio with its 95 per cent interval. Hazard is completions per 1,000 post-180-day loan-years. P(compl) is the probability of completed forced sale given ever reaching 180 days past due. Loan counts per scheme are in Appendix Table A2.

| scheme | KM median jud / non-jud (mo) | KM delay ratio (95% CI) | hazard jud / non-jud (ratio) | P(compl) jud / non-jud |
|---|---|---|---|---|
| S0 baseline (ambiguous held out) | 125 / 102 | 1.23 (1.13 to 1.32) | 90 / 131 (0.69) | 0.309 / 0.363 |
| S1 practice convention (MD judicial) | 125 / 117 | 1.07 (0.98 to 1.15) | 90 / 122 (0.74) | 0.305 / 0.356 |
| S2 all five ambiguous to judicial | 138 / 102 | 1.35 (1.24 to 1.47) | 87 / 131 (0.66) | 0.301 / 0.363 |
| S3 all five ambiguous to non-judicial | 125 / 117 | 1.07 (0.98 to 1.15) | 90 / 122 (0.74) | 0.309 / 0.351 |
| S4 excluding COVID-era entries (2020Q2 to 2021Q4) | 65 / 30 | 2.17 (2.06 to 2.23) | 110 / 172 (0.64) | 0.377 / 0.457 |
| S5 GFC-era entries only (2007 to 2012) | 59 / 24 | 2.46 (2.38 to 2.61) | 109 / 179 (0.61) | 0.444 / 0.541 |

The Kaplan-Meier median is reached in both arms at every scheme, but at the baseline and the two symmetric ambiguous cuts it sits deep in the sparse right tail, because only about 56 to 58 per cent of these loans ever complete a forced sale, so the survival curve barely crosses one-half. That is why the median delay ratio is modest, 1.23 at baseline, and why at the least-favourable classification cut (S1 and S3) its 95 per cent interval touches 1 (0.98 to 1.15). The COVID-excluded and GFC-only windows have much higher completion probability, so their medians are reached early and the ratio is larger, 2.17 and 2.46.

The judicial-slower sign is nonetheless robust: three censoring-robust magnitudes agree at every classification cut, each with an interval excluding the null. The completion hazard, which is the same flow-over-stock unit as the Irish and United Kingdom legs, is 90 completions per 1,000 post-180-day loan-years in judicial states against 131 in non-judicial states at baseline, a ratio between 0.66 and 0.74 across cuts, so non-judicial states complete forced sales 1.36 to 1.51 times as fast. The restricted-mean survival time to a common horizon leaves judicial loans 4 to 9 per cent longer in the unresolved post-180-day state (ratio 1.04 to 1.09, bootstrap interval excluding 1 at every cut). The 40th-percentile time-to-completion, a lower quantile reached in both arms and not tail-fragile, is 61 months in judicial states against 31 in non-judicial at baseline, a ratio between 1.6 and 2.1 across cuts. The least-favourable defensible delay magnitude is therefore the completion-flow form, non-judicial states completing forced sales at least 1.36 times as fast as judicial states (1.45 times at baseline), with the Kaplan-Meier median delay ratio of 1.23 (1.13 to 1.32) carried as the direct time-ratio and understood to be tail-fragile.

The old completer-conditional statistic is retained as a labelled sensitivity, not the headline: among the loans that did complete, the plain median time from 180-day entry to completion was 21 months in judicial states against 11 in non-judicial, a ratio of 1.91 spanning 1.75 to 2.00 across the six schemes. That statistic conditions on completion and so ignores the right-censoring of the majority that never complete, which inflates the ratio relative to the censoring-aware Kaplan-Meier median; it is reported only to show that the earlier magnitude was an artefact of conditioning, not a robust delay.

The post-180-day completion intensity, 90 completions per 1,000 loan-years of post-180-day exposure in judicial states and 131 in non-judicial, is 27 to 40 times Ireland's 3.3 per 1,000 deep-arrears cases and about twice the United Kingdom intensity. The classification table with a statutory anchor per state ships as a supplementary file (Appendix Table A2), listing the 21 judicial states and the contested statutes for each of the five ambiguous states.

### 5.4 Finding 4: the whole-Enterprise book confirms the loan-level arm

The Freddie loan-level arm is a sample; the FHFA report is the population. Appendix Table A4 gives the whole-Enterprise benchmark, extracted from the FHFA tables with the published internal identities verified: third-party plus foreclosure sales equals the published combined row in all 17 quarters, and the delinquency buckets sum to the published total within rounding. On the combined 30.9 million loan book the Enterprises completed 12,059 forced sales in 2024 against a mean 60-plus-day stock of 230,250, or 52.4 per 1,000 (46.9 to 62.7 across 2022 to 2025), with 343 foreclosure starts per 1,000. On the population book, at a shallower severity grain, the United States completes forced sales at about 16 times Ireland's deep-arrears intensity and slightly above the United Kingdom, and the loan-level matched-severity figures of Finding 3 are consistent with these aggregates.

### 5.5 Finding 5: Spain's evictions-per-filing ratio falls across the decade

Spain has no public account-level arrears stock, so it cannot enter the matched-severity claim and is measured as flows. Appendix Table A5 gives the mortgage evictions carried out per same-year foreclosure filing, which is a ratio of two same-year flows rather than a cohort conversion rate: it does not track a set of filings through to their eventual evictions, and no cohort statement is made about it. The ratio co-moves down across the decade, from 0.31 in 2013 to 0.14 in 2025, with 23,164 foreclosure filings and 5,073 mortgage evictions in 2024. The Spanish system initiates at scale while the same-year completion ratio falls, a co-movement consistent with the successive moratoria overlays: the 2012 Code of Good Practice and launch moratorium [27], the mortgage-law reform that followed the Court of Justice ruling in Aziz [28, 29], and the COVID-era and cost-of-living extensions, whose distributional incidence across Spanish households is documented in the desahucios literature [30]. With no public arrears stock the severity-matched intensity cannot be computed, which is exactly why Spain sits outside the three-system claim.

### 5.6 Finding 6: Ireland's shadow stock inside the courts

The Irish compression is not queue congestion at the entrance to the courts; it is cases that enter and then do not resolve. Of in-court possession cases past their first hearing at 2024Q4, 39.7 per cent had been past that hearing for more than two years and 23.6 per cent for more than five years. At 2025Q4, on a larger base of 5,039 cases, the figures are 38.0 and 18.5 per cent. Combined with Finding 2, this establishes that the Irish funnel's compression operates after entry: cases enter, sit for years, and exit without dispossession.

### 5.7 Finding 7: the repossession-series reconciliation leaves the headline unaffected

The one data-quality question the Irish repossession series raises is whether cells omitted from the open CSV are structural zeros or suppressed positives. We reconcile it against the published possession-stock identity, that the end-of-quarter in-possession stock equals the beginning stock plus on-order and voluntary additions minus disposals, per entity-format cell. The identity balances exactly in only 42.5 per cent of the 186 fully populated cells, with a maximum residual of 260 and a mean absolute residual of 9.3, so the fully populated cells themselves carry timing and reclassification noise and the identity can bound but not adjudicate individual absences. Of the 58 partially populated cells, 24 are zero-consistent and 34 carry a residual that the absent cell would absorb. Reconstructing those residuals bounds the annual repossession flows: the largest annual understatement is 78 properties in 2018, but in the headline years the bound is a single property, 109 against an upper bound of 110 in 2024 and 127 against 128 in 2025, so the headline is unaffected at two decimal places. The absent cells are a mix rather than pure zero-omission; the reported flows are used and the upper bounds are carried as a sensitivity (Appendix Table A7).

## 6 Robustness

### 6.1 Attack 1: severity-mix matching

The composition confound is the sharpest objection to the unmatched gap: 57.9 per cent of Ireland's over-90-day stock is more than 720 days past due, the United Kingdom stock is far shallower, and if deep cases resist dispossession everywhere then the unmatched 13.4 times could be composition rather than enforcement. Table 5 recomputes both intensities at matched depth through the crosswalk.

Table 5. United Kingdom over Ireland intensity ratio at matched arrears depth, 2024. Matched severity is the Irish day-count cut; the United Kingdom cut is the arrears-balance band that maps to it under the crosswalk, taken at the loose, tight and grid-maximum band edges (band-edge selection at the central annuity case). The per-1,000 intensities are upper bounds in both systems (see text). United Kingdom denominators exclude in-possession cases. Intervals are conditional-binomial, sampling-only.

| matched severity | United Kingdom cut | IE per 1,000 (upper bound) | UK per 1,000 (upper bound) | UK/IE | 95% CI |
|---|---|---:|---:|---:|---|
| more than 90 days | at least 1.5% of balance (loose) | 3.33 | 46.5 | 14.0 | 11.6 to 16.9 |
| more than 90 days | at least 2.5% (tight) | 3.33 | 58.0 | 17.4 | 14.4 to 21.0 |
| more than 90 days | at least 5.0% (grid-max) | 3.33 | 83.9 | 25.2 | 20.8 to 30.4 |
| more than 180 days | at least 2.5% (loose) | 3.82 | 58.0 | 15.2 | 12.6 to 18.3 |
| more than 180 days | at least 5.0% (tight) | 3.82 | 83.9 | 22.0 | 18.2 to 26.5 |
| more than 180 days | at least 7.5% (grid-max) | 3.82 | 109.8 | 28.7 | 23.8 to 34.7 |
| more than 720 days | at least 10% (only cut) | 5.76 | 138.2 | 24.0 | 19.9 to 29.0 |

The construction is an upper bound applied symmetrically, and its properties determine what it can and cannot show. Neither system publishes its dispossession numerator split by arrears-balance band, so on both sides all completed dispossessions are divided by the deep-arrears stock at the matched cut. Deepening the cut holds each numerator fixed, Ireland at 109 and the United Kingdom at 8,209, while shrinking each denominator, so the per-1,000 intensities on both sides rise mechanically with depth; the rising matched intensities are an artefact of this convention and not a measured increase in the intensity faced by deeper loans. Because Ireland's stock is far deeper than the United Kingdom's, with 57.9 per cent of the Irish over-90-day stock more than 720 days past due, the Irish denominator shrinks proportionally less as the cut deepens, so the ratio rises rather than falls: matching Ireland's arrears depth cannot close the gap. Under this upper-bound convention the matched ratio never falls below the unmatched value, so the unmatched 13.4 times is a floor with respect to the matching operation.

What the construction does not do is sign the residual bias in the ratio. Because neither numerator is split by band, the matched intensities are upper bounds in both systems, and the direction of any bias in their ratio, arising from a numerator severity mix that may differ between the systems, is unsigned; we therefore withdraw any reading in which the matched cells show that deeper United Kingdom arrears face a higher measured possession intensity, or in which matching is conservative by construction for the ratio. The one component that is validly conservative is the denominator crosswalk: a balance band maps to a minimum days-past-due, because partial payment lengthens the time past due at a given balance share, so the matched United Kingdom denominators if anything include shallower loans than the Irish cut they are matched to, which understates the United Kingdom intensity in each matched cell. The 10-per-cent cut sits at about 500 days past due under the central case, and 274 to 718 days across the annuity grid, so even the only available cut for the over-720-day match maps to a minimum below 720 days, in the same conservative direction on the denominator. The 2025 repetition gives the same pattern, between 12.2 and 25.5 times. The attack outcome is SURVIVES: matching on severity does not close the gap, and the least-favourable matched cell (14.0 times) sits above the unmatched value.

### 6.2 Attack 2: stock-flow consistency

Table 6 summarises the convention grid; the full 24-cell grid for 2024 is in Appendix Table A6. The like-for-like scope, voluntary-included on both sides, is the block that supports the headline.

Table 6. Stock-flow convention grid, like-for-like cells (Irish numerator including voluntary surrender, matching return voluntary possession). Range across the six denominator conventions and the two United Kingdom in-possession scopes.

| year | like-for-like range | least favourable cell | least favourable ratio | 95% CI |
|---|---|---|---:|---|
| 2024 | 13.4 to 14.9 times | Q4 stock, incl. in-possession | 13.4 | 11.1 to 16.2 |
| 2025 | 11.6 to 13.7 times | Q4 stock, incl. in-possession | 11.6 | 9.7 to 13.8 |

No convention brings the two systems within an order of magnitude of one another. The least favourable like-for-like cell is the named Q4 convention itself, 13.4 times in 2024 and 11.6 times in 2025. The abstract's least-favourable number, at least 11.6 times, is that 2025 fourth-quarter cell; it is a per-year floor and not a within-2024 floor, which is 13.4 times. Dropping voluntary surrender from the Irish numerator only, 56 of the 109 dispossessions in 2024, pushes the ratio up, to 30.7 times at the extreme; it is reported as a scope sensitivity and is not used, because the return possession count includes voluntary possession and the like-for-like scope must match it. The attack outcome is SURVIVES.

### 6.3 The American classification attack

The censoring-aware delay signature is robust in sign across all six schemes of Table 4: the completion hazard is below one on the judicial-over-non-judicial ratio at every cut (0.66 to 0.74), the restricted-mean survival time is longer for judicial loans at every cut (ratio 1.04 to 1.09), and the 40th-percentile completion time is longer for judicial loans at every cut. The Kaplan-Meier median delay ratio is smaller and tail-fragile, spanning 1.07 to 1.35 across the four classification cuts and reaching an interval that touches 1 at the least-favourable cut, which is reported honestly rather than suppressed. The abstract therefore quotes the delay at its censoring-robust magnitude, the completion-flow form, at least 1.36 times faster completion in non-judicial states, and not the completer-conditional median ratio.

## 7 Discussion and policy implications

### 7.1 Two enforcement signatures, separated

The paper's central empirical result is that two mechanisms which look alike in a single country, both producing few dispossessions, separate once the jurisdiction is varied and the severity is matched. Conduct regulation is associated with a compressed level. In Ireland the Code of Conduct on Mortgage Arrears and the enforcement lacuna of the Dunne judgment together accompany a rare dispossession outcome conditional on deep arrears: 3.3 completions per 1,000 accounts more than 90 days past due, and the gap to the United Kingdom does not close when the arrears depth is matched. Judicial process, by contrast, is associated with delay and only a modest level gap. In the United States non-judicial states complete forced sales about 1.45 times as fast as judicial states at matched severity, the censoring-aware median time to completion is 1.23 times longer in judicial states though tail-fragile, and the completer-conditional median that appeared to double the timeline (21 against 11 months) is retained only as a sensitivity because it ignores the censoring of the majority that never complete. The eventual probability of forced sale differs by 5.5 points, about a 15 per cent relative reduction, which is small relative to the timing gap and far smaller than the order-of-magnitude Ireland-United Kingdom level gap. The United Kingdom sits between the two as a conduct-regulated system that nonetheless completes at an order of magnitude above Ireland, which locates the Irish outcome as an extreme of conduct-driven compression rather than a generic feature of regulated books.

The distinction matters because the two signatures have different implications for what the arrears stock represents. A judicial delay is a queue: the cases are moving, slowly, towards a resolution whose eventual distribution is close to the non-judicial benchmark. A conduct-driven compression is not a queue but a reservoir: the Irish cases enter the courts, and then 39.7 per cent of them sit past their first hearing for more than two years without resolving. The distinction is invisible to a single-country study and it is the thing the four-system design recovers.

### 7.2 What compression means for financial-stability monitoring

The finding has a direct implication for how deep-arrears and non-performing-loan stocks should be read in stability monitoring [4, 5, 6]. A given stock of loans more than 90 days past due is not a given quantity of latent loss crystallisation. In a non-judicial American state that stock converts to completed sales at 131 per 1,000 loan-years; in Ireland the comparable deep-arrears stock converts at 3.3 per 1,000. The same headline arrears number therefore carries a different meaning for expected loss timing, for collateral turnover and for the pace at which a book cleans, depending on the enforcement regime. A monitor that compares arrears or non-performing-loan stocks across systems without conditioning on the enforcement funnel is comparing quantities that are not commensurable, and the wedge quantified here is the correction that conditioning would apply.

The Irish case is the one where this matters most, because compression does not remove the loss, it defers and accumulates it. The reservoir of long-duration in-court cases is a stock of unrealised outcomes that conduct regulation has held open. That is a defensible social choice about dispossession, but it converts a flow problem into a stock problem, and the stock is now the largest deep-arrears reservoir in Europe, the kind of unresolved-exposure overhang that the non-performing-loan and zombie-lending literature associates with weaker subsequent lending and restructuring [7]. The monitoring implication is that the informative Irish quantity is not the dispossession flow, which is small by design, but the age structure of the in-court stock, which Finding 6 shows is ageing.

### 7.3 Scope and what the paper does not claim

The comparison is descriptive and we do not claim a causal identification of any institution's effect. The cross-system differences are contrasts of enforcement regimes at a fixed point in the cycle, not treatment effects, and the two attacks rule out the two most mechanical alternative explanations, arrears composition and stock-flow convention, rather than establishing causality. The matched-severity claim is a three-system claim, Ireland, the United Kingdom and the United States, and within the United States it is a within-country contrast; Spain is a flows-and-events panel because it publishes no arrears stock, and no matched-severity statement is made about it. The American severity match is at 180 days; a deeper American cut would require the monthly performance strings and is left as an extension. The crosswalk that bridges the balance-versus-days wedge is annuity arithmetic rather than loan-level validation, because no public United Kingdom loan-level arrears data exists, so every matched figure is reported across the annuity grid and the band-edge selection, and the matched intensities are upper bounds whose ratio has an unsigned residual bias, as Section 6.1 sets out.

## 8 Conclusion

A household that falls the same distance behind on its mortgage faces a probability of losing its home that differs across four legal systems by an amount no single-country study can see, and by an amount that the severity of its arrears cannot account for. Per 1,000 accounts more than 90 days in arrears in 2024, the United Kingdom completed 44.7 dispossessions on the regulator's UK-wide return and Ireland 3.3, a gap of 13.4 times. The gap was attacked before it was defended, and it survived both attacks: matching on arrears depth through a published balance-to-days crosswalk did not close it, because Ireland's stock is far deeper than the United Kingdom's and the matching convention is an upper bound whose ratio cannot fall below the unmatched value, and a stock-flow convention grid never took the like-for-like ratio below 11.6 times. The United States separated the two enforcement mechanisms the comparison was built to distinguish: non-judicial states complete forced sales about 1.45 times as fast as judicial states at matched 180-day severity, at least 1.36 times across every classification, with only a 5.5-point difference in the eventual probability of forced sale, delay without matched-severity level compression. Conduct regulation compresses the level; judicial process adds delay. Ireland's funnel is saturated rather than empty, with 141 of every 1,000 deep-arrears accounts in legal proceedings and two-fifths of the in-court stock past its first hearing for more than two years, which converts a dispossession-flow question into an ageing-stock question that stability monitoring should read as such: a given deep-arrears stock is not commensurable across enforcement regimes, and the wedge is measured here. The evidence is assembled entirely from open data with recorded provenance, so every number can be recomputed, which is the property that lets a four-system institutional comparison rest on public sources rather than on any one jurisdiction's confidential records.

## References

[1] Zhane, K. (2026). Arrears Without Possessions: The UK Mortgage Forbearance Wedge Is Confined to the Regulatory Perimeter. Companion working paper (UK-16), PhD-by-publication programme. Working paper.

[2] Central Bank of Ireland (2013). Code of Conduct on Mortgage Arrears. Central Bank of Ireland, revised 2013 (as amended). https://www.centralbank.ie/docs/default-source/Regulation/consumer-protection/other-codes-of-conduct/24-gns-4-2-7-2013-ccma.pdf

[3] Start Mortgages Ltd and others v Gunn and others [2011] IEHC 275 (High Court of Ireland, Dunne J., 25 July 2011). https://www.bailii.org/ie/cases/IEHC/2011/H275.html

[4] European Systemic Risk Board (2019). Macroprudential approaches to non-performing loans. European Systemic Risk Board, Frankfurt.

[5] Aiyar, S., Bergthaler, W., Garrido, J. M., Ilyina, A., Jobst, A., Kang, K., Kovtun, D., Liu, Y., Monaghan, D., and Moretti, M. (2015). A Strategy for Resolving Europe's Problem Loans. IMF Staff Discussion Note SDN/15/19, International Monetary Fund.

[6] European Central Bank (2017). Guidance to banks on non-performing loans. ECB Banking Supervision, Frankfurt.

[7] Caballero, R. J., Hoshi, T., and Kashyap, A. K. (2008). Zombie Lending and Depressed Restructuring in Japan. American Economic Review, 98(5), 1943-1977.

[8] O'Malley, T. (2021). The Impact of Repossession Risk on Mortgage Default. The Journal of Finance, 76(2), 623-650. DOI 10.1111/jofi.12990.

[9] Kelly, R., and O'Malley, T. (2016). The good, the bad and the impaired: A credit risk model of the Irish mortgage market. Journal of Financial Stability, 22, 1-9.

[10] Kelly, R., and McCann, F. (2016). Some defaults are deeper than others: Understanding long-term mortgage arrears. Journal of Banking and Finance, 72, 15-27. https://doi.org/10.1016/j.jbankfin.2016.07.006

[11] Lydon, R., and McCann, F. (2017). The income distribution and the Irish mortgage market. Central Bank of Ireland Economic Letter series.

[12] Danne, C., and McGuinness, A. (2016). Mortgage restructuring and the resolution of mortgage arrears. Central Bank of Ireland Research Technical Paper.

[13] Mian, A., Sufi, A., and Trebbi, F. (2015). Foreclosures, House Prices, and the Real Economy. The Journal of Finance, 70(6), 2587-2634. DOI 10.1111/jofi.12310.

[14] Gerardi, K., Lambie-Hanson, L., and Willen, P. S. (2013). Do borrower rights improve borrower outcomes? Evidence from the foreclosure process. Journal of Urban Economics, 73(1), 1-17. DOI 10.1016/j.jue.2012.06.003.

[15] Ghent, A. C., and Kudlyak, M. (2011). Recourse and Residential Mortgage Default: Evidence from US States. The Review of Financial Studies, 24(9), 3139-3186. DOI 10.1093/rfs/hhr055.

[16] Djankov, S., McLiesh, C., and Shleifer, A. (2007). Private credit in 129 countries. Journal of Financial Economics, 84(2), 299-329.

[17] Djankov, S., Hart, O., McLiesh, C., and Shleifer, A. (2008). Debt Enforcement around the World. Journal of Political Economy, 116(6), 1105-1149.

[18] World Bank (2020). Doing Business 2020: Comparing Business Regulation in 190 Economies (Enforcing Contracts and Resolving Insolvency indicators). World Bank, Washington DC.

[19] Central Bank of Ireland (2026). Residential Mortgage Arrears and Repossessions Statistics. Open data, opendata.centralbank.ie, quarterly 2009Q3 to 2026Q1, retrieved 23 July 2026. CC BY 4.0. https://opendata.centralbank.ie/dataset/23075b1d-a112-4ae8-b1b2-f52eea3c2a6e

[20] Courts Service of Ireland (2017 to 2024). Annual Reports and open case-statistics data. courts.ie and data.courts.ie, retrieved 24 July 2026. https://data.courts.ie/

[21] Financial Conduct Authority and Bank of England (2026). Mortgage Lenders and Administrators Return (MLAR) statistics, table 1.7. United Kingdom, regulated and non-regulated book, quarterly 2007Q1 to 2026Q1. https://www.fca.org.uk/data/mortgage-lending-statistics

[22] Ministry of Justice (2026). Mortgage and landlord possession statistics. England and Wales. GOV.UK, annual and quarterly to 2026Q1. Open Government Licence v3. https://www.gov.uk/government/collections/mortgage-and-landlord-possession-statistics

[23] Freddie Mac (2026). Single-Family Loan-Level Dataset. freddiemac.com, standard 30-year fixed sample, origination quarters 1999Q1 to 2025Q3. https://www.freddiemac.com/research/datasets/sf-loanlevel-dataset

[24] Federal Housing Finance Agency (2026). Foreclosure Prevention, Refinance and FPM Report, first quarter 2026. FHFA, Washington DC. https://www.fhfa.gov/document/d/fprp/foreclosure-prevention-refi-fpm-report-1q2026

[25] Instituto Nacional de Estadistica (2026). Estadistica sobre Ejecuciones Hipotecarias (EH). INE, jaxiT3 series, quarterly 2014T1 to 2026T1. https://www.ine.es/jaxiT3/Datos.htm?t=7709

[26] Consejo General del Poder Judicial (2026). Efecto de la crisis en los organos judiciales: series por Tribunal Superior de Justicia. CGPJ, quarterly 2007T1 to 2026T1. https://www.poderjudicial.es/cgpj/es/Temas/Estadistica-Judicial/Estudios-e-Informes/Efecto-de-la-Crisis-en-los-organos-judiciales/Efecto-de-la-Crisis-en-los-organos-judiciales

[27] Real Decreto-ley 6/2012, de 9 de marzo, de medidas urgentes de proteccion de deudores hipotecarios sin recursos (Code of Good Practice), and Real Decreto-ley 27/2012, de 15 de noviembre, de medidas urgentes para reforzar la proteccion a los deudores hipotecarios (launch moratorium). Boletin Oficial del Estado, Spain. https://www.boe.es/buscar/act.php?id=BOE-A-2012-3394 ; https://www.boe.es/buscar/act.php?id=BOE-A-2012-14115

[28] Court of Justice of the European Union (2013). Mohamed Aziz v Caixa d'Estalvis de Catalunya, Tarragona i Manresa (Catalunyacaixa), Case C-415/11, judgment of 14 March 2013. ECLI:EU:C:2013:164. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:62011CJ0415

[29] Ley 1/2013, de 14 de mayo, de medidas para reforzar la proteccion a los deudores hipotecarios, reestructuracion de deuda y alquiler social. Boletin Oficial del Estado, Spain. https://www.boe.es/buscar/act.php?id=BOE-A-2013-5073

[30] Gutierrez, A., and Delclos, C. (2016). The uneven geography of evictions in Spain's Great Recession. International Journal of Urban and Regional Research, 40(6), 1093-1109.

## Appendix

### Appendix A. Supplementary tables

Table A1. Severity crosswalk grid. Days-past-due equivalent of each United Kingdom arrears-balance band edge, and balance-share equivalent of each Irish day-count threshold, under the central case ($r = 4$ per cent, 20 remaining years, $m = 0.606$ per cent per month) and across the annuity grid ($r$ from 2 to 6 per cent, remaining term 10 to 25 years).

| band edge (share of balance) | central days | grid-min days | grid-max days |
|---|---:|---:|---:|
| 1.5% | 75 | 41 | 108 |
| 2.5% | 126 | 69 | 180 |
| 5.0% | 251 | 137 | 359 |
| 7.5% | 377 | 206 | 539 |
| 10.0% | 502 | 274 | 718 |

| days-past-due threshold | central share | grid-min share | grid-max share |
|---|---:|---:|---:|
| 90 days | 1.79% | 1.25% | 3.28% |
| 180 days | 3.58% | 2.51% | 6.56% |
| 720 days | 14.33% | 10.03% | 26.26% |

Table A2. United States judicial classification, six schemes. Loan counts and completion outcomes per scheme, Freddie loan-level panel. Baseline follows Ghent and Kudlyak [15] table 1: 21 judicial states, ambiguous set {HI, MA, MD, NE, RI} held out, territories excluded. The full state-level classification with a statutory anchor per state ships as data/processed/us_state_classification.csv. Censoring-aware delay statistics for these schemes are in Table 4.

| scheme | judicial loans | judicial ever-D180 | judicial completions | non-judicial loans | non-judicial ever-D180 | non-judicial completions |
|---|---:|---:|---:|---:|---:|---:|
| S0 baseline | 2,099,628 | 79,790 | 24,628 | 2,936,154 | 91,685 | 33,320 |
| S1 practice (MD judicial) | 2,215,716 | 83,948 | 25,647 | 3,124,962 | 96,665 | 34,404 |
| S2 ambiguous to judicial | 2,404,524 | 88,928 | 26,731 | 2,936,154 | 91,685 | 33,320 |
| S3 ambiguous to non-judicial | 2,099,628 | 79,790 | 24,628 | 3,241,050 | 100,823 | 35,423 |
| S4 excluding COVID entries | 2,084,394 | 64,558 | 24,360 | 2,916,625 | 72,158 | 33,002 |
| S5 GFC-era entries only | 37,461 | 36,833 | 16,352 | 45,073 | 43,763 | 23,690 |

Table A3. Circuit Court possession orders granted and not granted, Ireland, 2016 to 2024, transcribed from Courts Service annual reports with page-level provenance. n/p denotes not published.

| year | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| orders granted | 1,088 | 878 | 700 | 443 | 125 | 82 | 208 | 212 | 141 |
| orders not granted | 1,904 | 1,153 | n/p | 902 | 335 | 353 | 340 | 169 | 158 |

Table A4. Whole-Enterprise (Fannie Mae plus Freddie Mac) foreclosure intensity, per 1,000 loans 60 or more days past due. Mean 60-plus stock is the annual mean of the quarterly stock. Extracted from the FHFA tables with the published internal identities verified.

| year | completed forced and third-party sales | foreclosure starts | mean 60-plus stock | sales per 1,000 60-plus | starts per 1,000 60-plus |
|---|---:|---:|---:|---:|---:|
| 2022 | 13,375 | 76,032 | 285,500 | 46.9 | 266.3 |
| 2023 | 14,380 | 75,948 | 229,500 | 62.7 | 330.9 |
| 2024 | 12,059 | 78,949 | 230,250 | 52.4 | 342.9 |
| 2025 | 13,127 | 94,768 | 242,500 | 54.1 | 390.8 |

Table A5. Spain, foreclosure filings and mortgage evictions carried out, full annual series 2013 to 2025. Filings are CGPJ foreclosure cases filed; evictions are lanzamientos carried out arising from mortgage foreclosure. Evictions per filing is a ratio of two same-year flows, not a cohort conversion rate.

| year | filings | mortgage evictions | evictions per filing |
|---|---:|---:|---:|
| 2013 | 82,688 | 25,811 | 0.31 |
| 2014 | 80,785 | 28,877 | 0.36 |
| 2015 | 68,165 | 29,225 | 0.43 |
| 2016 | 48,410 | 26,397 | 0.55 |
| 2017 | 30,094 | 22,330 | 0.74 |
| 2018 | 27,404 | 18,945 | 0.69 |
| 2019 | 17,411 | 14,193 | 0.82 |
| 2020 | 20,460 | 6,915 | 0.34 |
| 2021 | 27,874 | 10,103 | 0.36 |
| 2022 | 24,935 | 8,509 | 0.34 |
| 2023 | 19,577 | 5,260 | 0.27 |
| 2024 | 23,164 | 5,073 | 0.22 |
| 2025 | 31,416 | 4,346 | 0.14 |

Table A6. Stock-flow convention grid, full cells, 2024. Denominator convention across the four quarters, the four-quarter mean and the prior-year fourth quarter; United Kingdom arrears stock including and excluding in-possession cases; Irish numerator including voluntary surrender (like-for-like) and on-order only (scope sensitivity, not used). The like-for-like cells are the incl.-voluntary rows.

| denominator | UK scope | IE numerator | IE per 1,000 | UK per 1,000 | UK/IE |
|---|---|---|---:|---:|---:|
| Q1 | incl. in-possession | incl. voluntary | 3.04 | 43.05 | 14.1 |
| Q1 | excl. in-possession | incl. voluntary | 3.04 | 44.46 | 14.6 |
| Q2 | incl. in-possession | incl. voluntary | 3.12 | 43.04 | 13.8 |
| Q2 | excl. in-possession | incl. voluntary | 3.12 | 44.56 | 14.3 |
| Q3 | incl. in-possession | incl. voluntary | 3.20 | 44.00 | 13.8 |
| Q3 | excl. in-possession | incl. voluntary | 3.20 | 45.63 | 14.3 |
| Q4 | incl. in-possession | incl. voluntary | 3.33 | 44.70 | 13.4 |
| Q4 | excl. in-possession | incl. voluntary | 3.33 | 46.52 | 14.0 |
| mean 4Q | incl. in-possession | incl. voluntary | 3.17 | 43.69 | 13.8 |
| mean 4Q | excl. in-possession | incl. voluntary | 3.17 | 45.28 | 14.3 |
| prior Q4 | incl. in-possession | incl. voluntary | 3.00 | 43.45 | 14.5 |
| prior Q4 | excl. in-possession | incl. voluntary | 3.00 | 44.68 | 14.9 |
| Q4 | incl. in-possession | on-order only | 1.62 | 44.70 | 27.6 |
| Q4 | excl. in-possession | on-order only | 1.62 | 46.52 | 28.7 |

Table A7. Central Bank of Ireland repossession-flow reconciliation, annual bounds. Reported is the published repossession flow; upper is the flow after reconstructing the residual that a suppression-type absent cell would absorb. Headline years carry a bound of a single property.

| year | reported | upper bound | gap |
|---|---:|---:|---:|
| 2014 | 1,771 | 1,825 | 54 |
| 2015 | 2,376 | 2,393 | 17 |
| 2017 | 3,413 | 3,419 | 6 |
| 2018 | 1,303 | 1,381 | 78 |
| 2022 | 128 | 129 | 1 |
| 2023 | 113 | 114 | 1 |
| 2024 | 109 | 110 | 1 |
| 2025 | 127 | 128 | 1 |

### Appendix B. Reproduction and archival

The analysis runs as nine deterministic scripts with a fixed seed of zero, executed in order: FHFA table extraction with identities verified (01), Irish orders-granted transcription with page-level provenance (02), United States judicial classification under six schemes (03), the severity crosswalk with grid bounds (04), the Central Bank repossession-cell reconciliation (05), the named headline statistic (06), the two pre-specified attacks (07), the supporting funnel matrices and panels (08), and the censoring-aware Kaplan-Meier United States delay signature (09), which was added at revision to replace the completer-conditional median as the headline delay statistic. Machine-readable outputs are written to nine JSON files, one per step, and the project results file is the single source of truth for every number reported above, including the appendix bounding exercises. The only stochastic element is the seeded bootstrap on the United States statistics; a second end-to-end run reproduced every results file byte-identically, checksummed.

The pipeline is Python with the numeric stack pinned in the workspace requirements file (a fixed NumPy, pandas and pdf-parsing stack), and the environment version and the sha256 digests of every raw input are recorded in the project data manifest so that a run can be reproduced exactly. The code, the processed intermediate tables and the JSON outputs are archived in the project repository; the small licence-permitting inputs travel with it, while the bulk raw data are not redistributed but are recoverable from the manifest URLs and digests. Every source is open, with no registration, login or paywall, with one licence caveat: the Freddie Mac Single-Family Loan-Level Dataset may not be redistributed row by row under its terms of use, so the United States arm is reproduced by the reader's own licensed pull of that dataset against the origination-quarter and field list documented here and in the manifest, after which the pipeline reproduces every United States figure deterministically.

### Appendix C. Construction of the United Kingdom MLAR arrears and possession series

So that the paper is self-contained and does not depend on the companion study [1] for its construction, the United Kingdom arrears and possession series are read directly from the FCA and Bank of England Mortgage Lenders and Administrators Return, table 1.7, which reports the regulated and non-regulated residential mortgage book for the whole United Kingdom. The fields used are three. The first is the count of accounts in arrears by arrears-balance band, where the band is the arrears balance expressed as a percentage of the outstanding loan balance, published as 1.5 to under 2.5 per cent, 2.5 to under 5 per cent, 5 to under 7.5 per cent, 7.5 to under 10 per cent, and 10 per cent or more. The second is the count of properties taken into possession in the quarter, which includes voluntary possession and surrender, matching the Irish numerator scope. The third is the stock of properties in possession at quarter end.

The arrears-cases denominator in the headline is the sum of the arrears-balance bands at the fourth-quarter stock, 183,658 accounts in 2024. The matched-severity denominators in Section 6.1 restrict this sum to the bands at or above the crosswalk-selected edge, and in the like-for-like convention exclude the in-possession stock. The possession numerator is the four-quarter sum of new possessions in the calendar year, 8,209 in 2024. No definitional splice is required within the window used here (2007Q1 to 2026Q1); the return arrears bands are on a single basis throughout, unlike the Central Bank of Ireland day-count buckets, whose two redefinitions are handled in Section 3. The band edges named here are exactly the edges the severity crosswalk of Section 4.3 maps to days past due, so the loose, tight and grid-maximum cuts of Table 5 correspond to taking the sum from the 1.5 per cent, 2.5 per cent and 5.0 per cent edges upward respectively at the 90-day match, and analogously for the deeper matches.
