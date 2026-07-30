# Default Without Dispossession: Perimeter, Year and the Matched-Severity Dispossession Wedge in Three Mortgage Enforcement Systems
Target journal: Journal of Financial Stability (ladder: Journal of Banking and Finance, then Journal of Housing Economics)
Manuscript type: Full-length research article
Status: Rebuilt draft. Every reported figure is produced by a deterministic seeded pipeline on open Central Bank of Ireland, Courts Service of Ireland, FCA and Bank of England, Ministry of Justice, Freddie Mac, FHFA, INE and CGPJ data, and is frozen in the project results file. This version replaces a first draft whose single-cross-section framing did not survive review; Section 4.7 and the response to reviewers record what was withdrawn.

Kieran Zhane
Independent Author
kieranzhane@gmail.com

## Abstract

How often a mortgage in deep arrears ends in dispossession differs across enforcement systems by far more than the depth of the arrears can account for, but by an amount that is a property of the regulatory perimeter and of the date rather than of the regime. We measure the realised completed-dispossession flow per 1,000 deep-arrears cases in three systems whose published statistics are otherwise non-commensurable, bridging days past due and arrears-balance share with an explicit annuity crosswalk, on open data. On the like-for-like conduct-regulated perimeter, the FCA-regulated English book against the Irish primary-dwelling book covered by the Code of Conduct on Mortgage Arrears, England and Wales completed 26.04 dispossessions per 1,000 arrears cases at or above 1.5 per cent of balance in 2024 against Ireland's 3.49 per 1,000 accounts more than 90 days past due, a ratio of 7.45 (95 per cent interval 6.07 to 9.14), and 7.68 (6.34 to 9.31) in 2025. Pooling the non-regulated English book in, as the published aggregate does, is a different perimeter and gives 13.41 and 11.58: that book carries 21 per cent of English arrears, supplies 54 per cent of possessions and runs at 4.3 times the regulated book's intensity under one law, one market and one year, which is the paper's cleanest evidence that enforcement institutions rather than arrears depth set the outcome. Across the sixteen years both registers cover the conduct-regulated ratio runs from 1.27 to 20.11 and the pooled ratio from 0.91 to 18.32, tracking Ireland's post-Dunne repossession surge, the COVID moratorium and the Mortgage Charter restart; the least-favourable-cut rule over perimeter, convention, matched severity and year returns 0.91, and 1.27 on the conduct-regulated perimeter, so no single floor is defensible and the claim is stated at an explicit scope instead. We withdraw a pre-specified severity attack that we show to be an algebraic identity in the two arrears distributions and replace it with a composition-null admissibility bound, which is sharp, assumes nothing about the unpublished severity split of either dispossession numerator, and can fail: it rejects composition in ten of fourteen years, by about fivefold in the two most recent, and fails to reject in 2015 to 2018, where composition alone accounts for the whole gap. At matched 180-day severity in the United States, non-judicial states complete forced sales at least 1.36 times as fast as judicial states, the direct time ratio is 1.23 at baseline and not distinguishable from 1 at one classification cut, and the eventual probability of forced sale differs by 5.5 points. Reporting the wedge as a single number is the error this paper corrects in its own first draft. Spain enters as a flows panel.

## 1 Introduction

A household falls the same distance behind on its mortgage in Dublin, in Manchester, in Phoenix and in Madrid. Whether it loses its home is not well predicted by how far behind it is. It is predicted by the enforcement institution that sits between the arrears and the sale. This paper measures that institution by placing the realised dispossession outcome of three mortgage systems side by side at matched arrears severity, on public data, and by treating two things a cross-country comparison usually fixes silently, the regulatory perimeter and the calendar year, as dimensions of the comparison.

That decision is the substance of the paper, and it was forced on us. A first version reported the England and Wales leg on the pooled regulated and non-regulated regulatory return for a single year, 2024, and quoted a floor of 11.6 as the least favourable defensible number. Both choices were load-bearing. Splitting the English return at the conduct-regulation perimeter, which is the perimeter the paper's own mechanism runs through, cuts the ratio by 44 per cent; running the identical construction on every year both registers cover moves it by a factor of sixteen and, on the pooled perimeter, reverses its sign in one year. Neither cut is exotic and both were pre-specified. We report the correction in full and have rebuilt the paper around the object that survives it, which is a panel rather than a number.

That arrears need not lead to possession is not new for the United Kingdom: a companion study established, for one country across three episodes, that possession compression is a regulated-book phenomenon, with episode parity on the non-regulated book [1]. Holding the jurisdiction fixed cannot say whether the compression is a British anomaly or a general fact about enforcement regimes, and it implies, as the first draft of this paper did not recognise, that the regulatory perimeter is the one scope dimension a cross-country design in this family may not pool across.

The systems span the institutional range. Ireland's repossession flow is shaped by the Code of Conduct on Mortgage Arrears [2] and by the legal lacuna the 2011 Dunne judgment opened in the statutory basis for possession orders [3]. In England and Wales the regulated book is governed by the Mortgages and Home Finance conduct sourcebook and, since 2023, by the Mortgage Charter [4], and the non-regulated book by neither, so the two are measured separately and Ireland's conduct-regulated book is compared against the English conduct-regulated book. The United States supplies two cells in one system: non-judicial states are the least frictional benchmark available on open microdata, while judicial states add procedural friction without conduct regulation, the decisive fourth cell separating courts are slow from regulation rewired the pipeline. Spain initiates foreclosure at scale and completes it at a falling rate under successive moratoria [5, 6, 7] but publishes no account-level arrears stock, so it enters as a flows-and-events panel and the matched-severity claim is a three-system claim.

The question matters for financial stability. Stability monitoring reads a deep-arrears or non-performing-loan stock as latent loss waiting to crystallise, and cross-country surveillance compares those stocks directly [8, 9, 10, 11]. If the same stock converts to realised dispossession at rates that differ several-fold across regimes, and if that difference is itself a moving quantity, the comparison is between quantities that are not commensurable and cannot be made so by a fixed adjustment. Yet the published cross-country evidence takes the arrears stock ratio itself as the dependent variable [12], the standard cross-country source concedes that its national series are not comparable because of source-level methodological differences [13], and the supervisory exercise closest to a realised-outcome measure conditions on entry into enforcement rather than on borrower distress and rests on confidential returns [14]. The wedge between the arrears stock and the realised dispossession flow is therefore an unmeasured financial-stability object.

The design has a sharp prediction. Conduct regulation operates on the level, making dispossession rare conditional on arrears; judicial process operates on the timing, making it later conditional on default without by itself making the eventual outcome much less likely once severity is matched. If those two signatures separate as predicted, the observed cross-system differences are more plausibly read as enforcement institutions than as the composition of the arrears book, which is what the composition-null bound of Section 4.5 exists to test.

The contribution is measurement, and it must be stated narrowly, because the space around it is crowded; Section 2 names the work already occupying it. What does not exist is the realised completed-dispossession flow per 1,000 deep-arrears cases, computed for three systems at matched arrears severity through an explicit balance-share-to-days-past-due crosswalk with a sensitivity grid, on open data, resolved by regulatory perimeter and traced over every year the registers cover. The crosswalk itself appears to be a first: a search for any published mapping between an arrears-balance share and a days-past-due threshold returned only descriptions of the incompatibility, never a bridge.

A second contribution is negative: any published cross-country enforcement statistic that does not resolve the perimeter and the date is under-identified, and we show how far by exhibiting the whole surface rather than a point on it.

## 2 Related work and position

### 2.1 Cross-country enforcement: the literature measures inputs, this paper measures an output

The mortgage-specific cross-country enforcement literature measures legal design, statutory route and procedure duration: foreclosure indices and typical procedure durations, finding out-of-court routes faster [15, 16]; the creditor-rights and debt-enforcement tradition behind them [17, 18, 19]; an official comparative review of foreclosure processes for European countries and the United States, the closest institutional ancestor of the framing used here [20]; and the housing-studies comparative-repossession precedent in repossession-risk dimensions [21], eviction procedure and human-rights standards [22], household microdata on who falls into arrears [23] and the crisis-era catalogue of government responses [24]. All of this is institutional, indicator-based or incidence-based; none of it measures what happens to a distressed household afterwards, at matched depth of distress, as a realised flow.

Three works are close enough to require explicit positioning. The European Banking Authority's benchmarking of national loan-enforcement frameworks collects loan-by-loan data from more than 160 banks in 27 Member States and publishes per-country recovery rates and times to recovery by asset class including residential real estate [14]. It is the official cross-country enforcement-outcome exercise and occupies the same framing, but it conditions on entry into enforcement rather than on arrears severity, rests on confidential supervisory data, and covers neither post-Brexit England and Wales nor the United States. Stanga, Vlahu and de Haan relate mortgage arrears to macroprudential regulation, lender recourse and institutional quality across 26 countries [12]; their dependent variable is the arrears stock ratio, exactly the quantity this paper argues is non-commensurable, so it is the motivating critique rather than an omission. Hypostat publishes arrears and repossession series country by country [13], and its own caveat that not all data are comparable because of source-level methodological differences is what this paper's crosswalk attempts to fix.

The existing literature therefore measures enforcement inputs, and recovery conditional on having entered enforcement. This paper measures the enforcement output conditional on borrower distress at matched depth, which is the estimand that makes arrears stocks non-commensurable.

### 2.2 Within-system funnel measurement, and where this paper is not first

Two published works overlap directly with the funnel stages reported here. Montebruno, Silva and Szumilo construct a court-level severity measure for England and Wales, orders granted over claims submitted in each county court's catchment, on the same Ministry of Justice family used here [25]; that is the same object as the conversion in Finding 6 below, published a year before this submission, so the England and Wales court-stage funnel is not virgin ground and this paper does not claim it. Kenna codes roughly 12,650 Irish possession cases from the 2019 court lists and reports the same order-grant conversion [26]; the delta here is the machine-extracted 2016 to 2024 series with page-level provenance and cross-vintage restatement checks, and the arrears-severity denominator a court-list study has no access to. Single-system versions of both metrics exist [27, 28]; the claim here is the cross-system matched version of the metric, not the metric.

### 2.3 Ireland: the enforcement and forbearance literature

The nearest neighbour on the Irish arm is O'Malley, who uses the enforcement lapse created by the Dunne judgment as variation in repossession risk and shows, on restricted loan-level Central Bank of Ireland data, that a fall in the probability of repossession raises mortgage default [29]. McCann's Irish mortgage panel for 2008 to 2016 is the authoritative account of why the Irish stock does not resolve [30], describing from the inside the mechanism this paper's Irish leg measures from the outside on open aggregates, and the wider corpus establishes the scale and persistence of Irish arrears and the central role of forbearance in holding the stock open [31, 32, 33, 34, 35]. This paper takes those facts as given.

### 2.4 The United States: delay is established, the matched-severity contrast is not

The judicial-versus-non-judicial literature pre-empts any claim of novelty for the proposition that judicial states are slower: the judicial requirement has been used as an instrument for the speed and volume of foreclosure [36], borrower-protection requirements are shown to lengthen the timeline without materially changing the eventual outcome for most borrowers [37], the crisis-era extension of timelines and a 15 to 24 percentage-point rise in foreclosure costs concentrated in judicial-review states are documented [38], and the judicial classification is established as a meaningful institutional split rather than a labelling convenience [39].

The American arm is confirmatory on the sign and contributes in two narrower ways. It supplies the uncompressed non-judicial benchmark and the judicial delay cell, so the Irish extreme can be located against a control system where composition is observed at the individual loan. And its delay statistic is censoring-aware, where the published magnitudes are typically medians among completers, which condition away the majority of severely delinquent loans that never complete; Section 5.7 shows that the completer-conditional statistic overstates the delay ratio by roughly half. That is a partial correction rather than a clean improvement, since the estimator removes the completer-conditioning but treats competing exits as independent censoring. The state classification is taken from Ghent and Kudlyak [40]; we use the procedural classification only, 21 judicial states, with the five genuinely contested cases, Hawaii, Massachusetts, Maryland, Nebraska and Rhode Island, held out of the baseline and tested separately.

### 2.5 Position

The companion study [1] assembled the England and Wales series reused here and specified the attack battery inherited here, in particular the stock-flow convention discipline and the regulatory perimeter. Stated narrowly, so that it survives contact with every work above: no study measures the realised completed-dispossession flow per 1,000 deep-arrears cases for three enforcement systems at matched arrears severity, bridging their incompatible severity units with a published crosswalk, on open data, resolved by regulatory perimeter and traced over every year the registers cover; none measures conduct-driven level compression and judicial delay in one design at matched severity; and none, so far as we can establish, exhibits how far such a comparison moves with the perimeter and the date. The thesis that cross-country stocks are not commensurable is directionally anticipated by the supervisory benchmarking programme [14] and by the non-performing-loan resolution literature [8, 9, 10, 11]; this paper's addition is the quantified wedge.

## 3 Data

Every series is open and was retrieved by direct download with no registration, login or paywall. Provenance is recorded in Table 1 and in full, with byte counts and sha256 digests, in the project data manifest.

Table 1. Data sources. All licences permit reuse; all downloads were open. Coverage is the span used in this paper. The fields taken from each source are listed in the project data manifest.

| system | source | licence | coverage |
|---|---|---|---|
| Ireland | Central Bank of Ireland, Residential Mortgage Arrears and Repossessions Statistics [41] | CC BY 4.0 | quarterly 2009Q3 to 2026Q1, 67 quarters, no gaps; latest complete quarter 2025Q4 |
| Ireland | Courts Service of Ireland, open data and annual reports [42] | CC BY 4.0 (CSV); Irish public sector information (PDF) | annual 2016 to 2024; eight annual report PDFs |
| England and Wales (United Kingdom basis) | FCA and Bank of England, Mortgage Lenders and Administrators Return, table 1.7 [43] | reuse with attribution | quarterly 2007Q1 to 2026Q1, 77 quarters |
| England and Wales | Ministry of Justice, mortgage and landlord possession statistics [44] | Open Government Licence v3 | annual 1999 to 2026Q1 |
| United States | Freddie Mac, Single-Family Loan-Level Dataset [45] | Freddie Mac terms of use (no row redistribution) | 107 origination quarters 1999Q1 to 2025Q3; 5,350,000 loans |
| United States | FHFA, Foreclosure Prevention, Refinance and FPM Report [46] | United States public domain | quarterly 2022Q1 to 2026Q1, 17 quarters |
| Spain | INE, Estadistica sobre Ejecuciones Hipotecarias [47] | INE open data | quarterly 2014T1 to 2026T1, 49 quarters |
| Spain | CGPJ, Efecto de la crisis en los organos judiciales [48] | CGPJ open data | quarterly 2007T1 to 2026T1, 77 quarters; evictions by procedure from 2013T1, 53 quarters |

### 3.1 The jurisdiction label, stated once and marked on every table

The second matched-severity system is labelled England and Wales throughout but is measured on the Mortgage Lenders and Administrators Return, which the FCA and the Bank of England publish on a United Kingdom basis. No England-and-Wales-only regulatory arrears and possession return exists, so every table carrying a return figure is marked United Kingdom basis. The residual scope wedge is Scotland and Northern Ireland, which operate their own possession procedures and sit inside the return's coverage but outside the label. The court-stage series in Section 5.6 is Ministry of Justice data and is genuinely England and Wales, so those stage ratios mix a Ministry of Justice numerator with a return United Kingdom denominator and are marked as such in the table.

### 3.2 The regulatory perimeter, and why it is a scope dimension rather than a choice

The return publishes the residential book in three sections: A, regulated residential lending to individuals; B, non-regulated residential lending to individuals; and C, the two together. A plus B reconciles to C exactly for the arrears stock, the possession flow and the loan book in all 77 quarters, with a maximum absolute difference of zero. Section A is the book to which the conduct sourcebook and the Mortgage Charter apply; section B is outside both. Ireland has the analogous split, the Code of Conduct on Mortgage Arrears applying to the primary dwelling house book and not to buy-to-let [2].

The perimeter has to be a dimension of the comparison. Pooling is asymmetric, because the English non-regulated segment is far more possession-intensive relative to its share of the arrears stock than the Irish out-of-code segment is, so it raises the English numerator relative to Ireland's and does not raise Ireland's, as Section 5.2 quantifies; and the paper's proposed mechanism is conduct regulation, so a measure blending a conduct-regulated book with one where the mechanism is absent cannot be evidence about it. Every headline is therefore reported on the conduct-regulated perimeter, with the pooled cell beside it and labelled, and with the outside-the-perimeter cell reported too, because its much higher intensity is itself informative.

### 3.3 The severity units do not match, and that is the paper's central data problem

The systems measure arrears severity in incompatible units. Ireland and the Freddie panel measure days past due; the return measures the arrears balance as a share of the outstanding loan balance, banded from 1.5 per cent upward; Spain publishes no account-level arrears stock at all. The days-against-balance wedge is bridged by the crosswalk of Section 4.3, and the Spanish absence is why Spain is a flows panel. The construction of the England and Wales series from the return is in Appendix C. At 2025Q4 the Irish book carries 745,765 accounts outstanding, 41,018 in arrears, 26,449 more than 90 days past due, 16,598 more than 720 days past due, and 5,039 accounts in legal proceedings. That 63 per cent of the over-90-day stock is more than two years deep is the Irish signature the comparison is built on, and it is also the composition confound the admissibility bound of Section 4.5 exists to test.

The Central Bank arrears buckets changed twice, an over-180-day bucket to 2012Q2, an over-720-day bucket to 2019Q2 and finer buckets from 2019Q3; the over-720 splice steps by minus 5.5 per cent across the 2019Q2 to 2019Q3 boundary, within the prevailing quarterly decline. Early quarters from 2009Q3 to 2012Q1 carry fewer than four entity-format reporting cells as the non-bank population phased in. The 2026Q1 vintage is partial, and no 2026 figure enters any headline or attack cell.

### 3.4 Irish court-side granularity

The Courts Service open CSVs cover incoming and resolved possession cases for 2017 to 2024 only; orders granted, and years before 2017, are annual-report grade. Incoming proceedings run from 3,941 in 2017 down to 327 in 2020 and back to 1,135 in 2024. The orders-granted series was transcribed from eight annual report PDFs with page-level provenance, cross-checked against a later vintage where one exists (Section 5.6). Orders granted are Circuit Court only, and the High Court publishes no granted split.

### 3.5 Spanish provenance and translation mapping

The Spanish series are translated at the field level rather than paraphrased; the mapping is Appendix Table A11. One parser fact is measured rather than assumed: the CGPJ workbook's TOTAL row stores uncached formula strings for 2012T4 to 2024T2, so the national series is computed as the sum of the seventeen regional high court rows, which equals every numeric TOTAL cell present with a maximum absolute difference of zero. The 2013 and 2014 definitional breaks are located rather than smoothed: the evictions-by-procedure series begins in 2013T1 and the registrar-certificate series in 2014T1, both by design, against the statutory background of the 2012 Code of Good Practice and launch moratorium [5], the Aziz ruling [6] and the 2013 mortgage-law reform [7]. Pre-2013 completions have no procedure-split public measure, so the Spanish funnel runs from 2013 onward with a filings-only series back to 2007.

### 3.6 The American sample

The Freddie panel is the 30-year fixed conventional book at 50,000 loans per origination quarter, so counts are sample-scaled and only probabilities, survival medians and per-exposure intensities travel across systems, never raw counts. Under the baseline classification it holds 2,099,628 judicial and 2,936,154 non-judicial loans, with 304,896 loans in the five ambiguous states held out and 9,322 territory loans excluded. Small counts are handled by reporting counts beside rates and attaching exact intervals; Ireland's 2024 dispossession numerator is 109 properties, and nothing in the headline rests on a cell smaller than the 82-order trough of 2021, which is reported descriptively only.

## 4 Method

### 4.1 The statistic, and the two scope dimensions it is indexed by

The statistic is the matched-severity dispossession intensity, completed dispossessions per 1,000 deep-arrears cases, with two compressions: the England and Wales over Ireland intensity ratio, return new lender possessions in the calendar year per 1,000 return arrears cases at the fourth-quarter stock over Irish completed repossessions including voluntary surrender per 1,000 accounts more than 90 days past due at the same stock; and the United States judicial over non-judicial delay signature at matched 180-day severity, measured censoring-aware on the Freddie panel with the five ambiguous states held out.

The first compression is indexed by two scope dimensions the first draft fixed silently: the regulatory perimeter of Section 3.2, in the three pairings A against primary dwelling house (conduct-regulated, the one the paper leads with), C against primary dwelling house plus buy-to-let (pooled) and B against buy-to-let (outside the perimeter); and the calendar year, run on every year for which both registers publish a complete four-quarter flow and a fourth-quarter stock, 2010 to 2025 on both perimeters. The two denominators are in different units, accounts more than 90 days past due for Ireland against arrears cases at or above 1.5 per cent of balance for England and Wales, which Section 4.3 maps to a minimum of about 75 days past due centrally and 41 days at the grid minimum; the matched-severity cells exist precisely because they are different cuts. The first draft described the England and Wales figure in the Irish units, which was wrong and is corrected here and in every table.

### 4.2 Intensities and intervals

For system $c$ at severity cut $s$, with $F_c$ completed dispossessions in the calendar year and $N_{c,s}$ deep-arrears cases in the stock, the intensity and the cross-system object are

$$ \lambda_{c,s} \;=\; 1000 \times \frac{F_c}{N_{c,s}} , \qquad \theta_s \;=\; \frac{\lambda_{\mathrm{EW},s}}{\lambda_{\mathrm{IE},s}} \;=\; \frac{F_{\mathrm{EW}} / N_{\mathrm{EW},s}}{F_{\mathrm{IE}} / N_{\mathrm{IE},s}} . $$

For Ireland the numerator is repossessions including voluntary surrender and abandonment, matching the return possession count which also includes voluntary possession; for England and Wales it is return new possessions. Counts are reported beside every rate. Each intensity carries an exact Poisson interval on the count, and the ratio a conditional-binomial interval obtained by conditioning on $F_{\mathrm{EW}} + F_{\mathrm{IE}}$ and mapping an interval on the resulting binomial probability monotonically onto $\theta_s$. That interval is Wilson score; the first draft described it as Clopper-Pearson and called the ratio intervals exact, and neither was true. Wilson is not exact, the word is deleted from every ratio interval, and the numerical difference is immaterial to two decimal places at the lower bound. The Poisson intervals on the counts are exact in the Garwood sense and keep the label.

These intervals are sampling-only: they condition on the observed stocks and quantify noise in the flow counts alone, not the definitional choices that set the denominator. The first draft claimed the primary uncertainty object was the stock-flow convention grid rather than the sampling interval. That was false as the grid was then constructed, spanning about 11 per cent against a sampling interval of about 40 per cent, and it is true only of the enlarged scope space used here, in which the perimeter moves the ratio by 80 per cent and the calendar by a factor of sixteen. The Irish numerator also carries non-sampling noise, because the published possession-stock identity balances exactly in only 42.5 per cent of fully populated cells (Section 5.11), which moves the ratio by about 1 per cent.

### 4.3 The severity crosswalk

The England and Wales arrears bands must be expressed in days past due. The mapping is annuity arithmetic: for a fully amortising loan at annual rate $r$ with $n$ monthly payments remaining, the scheduled monthly payment as a share of the outstanding balance, and the minimum time past due implied by an arrears balance equal to a share $b$ of the loan balance, are

$$ m(r,n) \;=\; \frac{i}{1 - (1+i)^{-n}} , \quad i = \frac{r}{12} , \qquad d_{\min}(b) \;=\; 30.44 \times \frac{b}{m(r,n)} \ \text{days} , $$

where 30.44 is the mean number of days in a month. The interpretation is a bound, and its direction matters: a balance share $b$ implies at least $b/m$ months past due, with equality only when payments have stopped entirely, so the matched England and Wales denominators, if anything, include shallower loans than the Irish day-count cut they are matched to.

Two axes of sensitivity are kept separate. The first is the annuity grid: because no public United Kingdom loan-level arrears data exists to validate the mapping empirically, $m(r,n)$ is recomputed across $r$ from 2 to 6 per cent and remaining term from 10 to 25 years, with the central case at $r = 4$ per cent and 20 remaining years, giving $m = 0.606$ per cent per month. Centrally the 90-day cut maps to a 1.79 per cent balance share, the 180-day cut to 3.58 per cent and the 720-day cut to 14.33 per cent; the grid ranges are in Appendix Table A1. The second is band-edge selection: a mapped day-cut generally falls inside a published band, so each Irish cut is matched to a loose edge, the lower edge of the straddled band; a tight edge, the next edge up; and where available a grid-maximum edge.

### 4.4 The censoring-aware American delay estimator

The American probability of completion given entry into 180-day delinquency carries a Wilson interval. The delay statistic is censoring-aware, which is where it departs from the standard quantity in this literature: for every loan that ever reaches 180 days past due the pipeline forms a duration in months from that entry to a completed forced sale, a zero-balance disposition code of third-party sale or real-estate-owned disposition, right-censoring at the last observed performance month the loans that never complete. Within regime $g \in \{J, N\}$ the survival function is the product-limit form $\hat S_g(t) = \prod_{t_j \le t} ( 1 - d_{gj} / n_{gj} )$, and the median time to completion and the delay ratio are

$$ \hat t^{\,0.5}_g \;=\; \min \{ t : \hat S_g(t) \le 0.5 \} , \qquad \rho_{\mathrm{KM}} \;=\; \frac{\hat t^{\,0.5}_J}{\hat t^{\,0.5}_N} . $$

The delay ratio is bootstrapped directly, resampling loans with replacement within each regime with 2,000 draws. Because under half of these loans ever complete a forced sale, the median sits deep in the sparse right tail, so three censoring-robust magnitudes are carried alongside it: the completion hazard $h_g = 1000 \times C_g / L_g$, with $C_g$ completions and $L_g$ post-180-day loan-years of exposure, the same flow-over-stock unit as the Irish and English legs; the restricted mean survival time to 280 months at baseline and to the maximum common duration in each window; and the 40th percentile of time to completion, reached in both arms and not tail-fragile. The judicial-slower sign rests on those three, and the median is reported as the direct time ratio with its fragility stated.

One property of this estimator has to be stated at the point of construction, because the first draft oversold it. The right-censoring treats every non-foreclosure termination, prepayment, cure, modification followed by payoff, short sale, note sale and repurchase, as non-informative. Those are competing events, not censoring: a loan that prepays cannot later be foreclosed. The Kaplan-Meier quantities are therefore cause-specific under an independence assumption the dominant exit mechanism violates, and the gap is visible in our own output, with raw completion shares of 0.309 and 0.363 against $1 - \hat S_{\min}$ of 0.441 and 0.416. The two are different estimands and only the raw share is assumption-free. We report both, we no longer describe the estimator as an unqualified improvement on the completer-conditional medians the literature reports, and a competing-risks re-estimation with an Aalen-Johansen cumulative incidence function is the correct fix and is left as the next step.

### 4.5 The scope grid, the retained attack and the replacement attack

Four attacks were pre-specified for this design. The first draft ran two of them and described the battery as two. That was a misstatement, and the two not run, a least-favourable scope cut and a buy-to-let against primary-dwelling composition test, are exactly the two that break the first draft's headline. Both are run here.

The scope grid crosses the perimeter (three pairings), the calendar year (sixteen years), the denominator convention (each of the four quarters, the four-quarter mean, the prior-year fourth quarter), the England and Wales in-possession scope, and the Irish numerator scope, with voluntary-included the like-for-like cell because the return possession count includes voluntary possession; 164 candidate cuts enter the least-favourable calculation. The retained attack inside it is stock-flow consistency: an intensity is an annual flow over a point-in-time stock, and a ratio of two such intensities can be manufactured by choosing those conventions asymmetrically. It is now run inside each perimeter rather than across the pooled book only.

The withdrawn attack is severity matching in the form the first draft ran it. With neither register publishing its dispossession numerator by severity band, that construction held both numerators fixed and shrank both denominators, making the matched ratio an exact function of the two stock distributions,

$$ \theta_s \;=\; \theta_{\mathrm{base}} \times \frac{N_{\mathrm{IE},s} / N_{\mathrm{IE},90}}{N_{\mathrm{EW},s} / N_{\mathrm{EW},\mathrm{all}}} , $$

with no dispossession count entering the comparison of one cell with another. The matched ratio therefore rises if and only if Ireland's book is the deeper of the two, which is the composition confound's own premise, so the attack cannot fail and cannot be evidence.

The replacement attack states the confound as a hypothesis with content. Let $H_{\mathrm{comp}}$ be the proposition that there is no enforcement-regime difference at all: both systems apply the same dispossession-intensity schedule, it depends only on arrears depth, and the entire observed difference is composition. Under $H_{\mathrm{comp}}$ there exist non-negative bin intensities $\lambda_b$, common to both systems, with $\lambda_c = \sum_b w_{c,b}\lambda_b$ where $w_{c,b}$ is system $c$'s share of its deep-arrears stock in depth bin $b$, so the observed ratio is a ratio of two weighted averages of the same numbers and for every admissible schedule

$$ \min_b \frac{w_{\mathrm{EW},b}}{w_{\mathrm{IE},b}} \;\le\; \theta \;\le\; \max_b \frac{w_{\mathrm{EW},b}}{w_{\mathrm{IE},b}} \;=:\; U . $$

The upper bound $U$ is sharp, attained by putting all intensity in one bin, and it assumes nothing about how either dispossession numerator is distributed over severity, the unpublished quantity the withdrawn attack had to assume. If $\theta > U$, composition cannot generate the observed gap; if $\theta \le U$, $H_{\mathrm{comp}}$ survives and that year's gap is fully attributable to composition. This attack can therefore fail, and in Section 5.4 it does fail in four of the fourteen years for which it can be run, which is the property the withdrawn attack lacked.

The bins are the paper's own loose crosswalk used as a partition: 91 to 180 days past due against 1.5 to 2.5 per cent of balance, 181 to 720 days against 2.5 to 10 per cent, and more than 720 days against 10 per cent or more. The Irish over-720-day bucket begins in 2012Q3, so the three-bin form runs from 2012 and a coarser two-bin form runs the whole panel. The middle boundary is varied between the loose (2.5 per cent) and tight (5.0 per cent) edges, and the tight variant is reported because it is the one that lets the null survive in more years.

The American classification attack re-runs the delay signature under the six schemes of Table 7. The standing least-favourable-cut rule requires the minimum ratio any defensible cut produces to be quoted; applied to the enlarged grid it no longer yields a single number, so Section 5.5 reports its output at three explicit scopes.

### 4.6 Determinism

The pipeline is deterministic with a fixed seed of zero, the only stochastic elements being the seeded bootstraps on the American statistics, with scheme order fixed. A second end-to-end run reproduced every results file byte-identically, checksummed.

### 4.7 What changed from the first draft

For transparency, and because a reader comparing versions is entitled to it: this version fixes a classification bug in the United States delay script that made scheme S1 a duplicate of scheme S3; corrects the England and Wales denominator's stated severity units; adds the regulatory perimeter and the calendar year to the scope grid; withdraws the severity-matching attack as an identity and replaces it with the composition bound; and rewrites the abstract, results and discussion accordingly. The full list of withdrawn claims is in the response to reviewers that accompanies this manuscript and in the project results file.

## 5 Results

### 5.1 Finding 1: the like-for-like conduct-regulated comparison

Table 2 gives the rebuilt headline, with counts beside rates.

Table 2. Matched-severity dispossession intensity on the conduct-regulated perimeter. Ireland: completed repossessions including voluntary surrender on the primary-dwelling book, which the Code of Conduct on Mortgage Arrears covers. England and Wales: return new possessions on the FCA-regulated book, which the conduct sourcebook and the Mortgage Charter cover, per 1,000 regulated arrears cases, United Kingdom basis (Section 3.1). Stocks are fourth-quarter. Intervals are exact Poisson on the count and sampling-only.

| year | system | dispossessions | deep-arrears stock | per 1,000 | 95% CI (sampling-only) |
|---|---|---:|---:|---:|---|
| 2024 | Ireland, primary dwelling, more than 90 days past due | 94 | 26,899 | 3.49 | 2.82 to 4.28 |
| 2024 | England and Wales, regulated, arrears at or above 1.5 per cent of balance | 3,758 | 144,309 | 26.04 | 25.22 to 26.89 |
| 2025 | Ireland, primary dwelling, more than 90 days past due | 106 | 21,833 | 4.86 | 3.97 to 5.87 |
| 2025 | England and Wales, regulated, arrears at or above 1.5 per cent of balance | 4,940 | 132,424 | 37.30 | 36.27 to 38.36 |

On the conduct-regulated perimeter England and Wales dispossesses at 7.45 times the Irish rate per deep-arrears case in 2024, with a 95 per cent conditional-binomial interval of 6.07 to 9.14, and at 7.68 times in 2025 (6.34 to 9.31); the two years are not statistically distinguishable. The pooled figures, which are what the published aggregate produces if the perimeter is not resolved, are 44.70 against 3.33 per 1,000 in 2024, a ratio of 13.41 (11.10 to 16.19), and 55.59 against 4.80 in 2025, a ratio of 11.58 (9.72 to 13.79). Those are a different perimeter, not a different estimate of the same quantity.

Three first-draft claims die here and are withdrawn: that at least 11.6 is the least favourable defensible cut, which lies outside the whole conduct-regulated interval in both years; that no convention brings the two systems within an order of magnitude, when 7.45 and 7.68 are both below 10; and that the comparison is between two conduct-regulated European systems, untrue of the pooled measure actually computed though true of Table 2. The complete withdrawal record, twenty claims with the arithmetic of each, is in the accompanying response to reviewers.

### 5.2 Finding 2: the perimeter decomposition is stronger evidence than the cross-country ratio

Table 3 gives the like-for-like diagonal of the perimeter crossing; the full crossing is in the project results file.

Table 3. Dispossession intensity by regulatory perimeter, fourth-quarter convention. England and Wales sections are return table 1.7 sections A (regulated), B (non-regulated) and C (all); Irish segments are primary dwelling house, buy-to-let and the two together. Intervals are conditional-binomial, sampling-only.

| pairing | 2024 England and Wales per 1,000 | 2024 Ireland per 1,000 | 2024 ratio (95% CI) | 2025 ratio (95% CI) |
|---|---:|---:|---|---|
| conduct-regulated: A against primary dwelling | 26.04 | 3.49 | 7.45 (6.07 to 9.14) | 7.68 (6.34 to 9.31) |
| outside the perimeter: B against buy-to-let | 113.12 | 2.59 | 43.70 (26.46 to 72.17) | 26.60 (17.38 to 40.71) |
| pooled: C against primary dwelling plus buy-to-let | 44.70 | 3.33 | 13.41 (11.10 to 16.19) | 11.58 (9.72 to 13.79) |

The decomposition does two things. First, it explains the pooled figure. The English non-regulated book runs at 113.12 dispossessions per 1,000 arrears cases against the regulated book's 26.04, a 4.34-fold internal spread, and carries 21.4 per cent of the English arrears stock while supplying 54.2 per cent of English possessions. The Irish out-of-code segment moves the other way and moves less, buy-to-let at 2.59 against primary dwelling at 3.49, carrying 17.7 per cent of the deep-arrears stock and supplying 13.8 per cent of repossessions. Pooling therefore raises the English numerator relative to Ireland's and does not raise Ireland's, which is the whole of the difference between 13.41 and 7.45. In 2025 the asymmetry is weaker: the English spread is 3.24-fold, 121.02 against 37.30, and the Irish segments have nearly converged at 4.55 against 4.86.

Second, and more importantly, the English internal spread is the cleanest evidence in this paper for its own thesis: two books, one legal system, one housing market, one court service, one calendar year, one regulatory return, differing in whether the conduct sourcebook and the Mortgage Charter apply, and differing in realised dispossession intensity by a factor of 4.3. Nothing in a cross-country comparison holds that much fixed.

### 5.3 Finding 3: the sixteen-year panel, which is the paper's spine

Both registers cover sixteen common years, and Table 4 runs the identical construction on every one of them.

Table 4. The dispossession-intensity ratio, every year both registers cover, fourth-quarter convention, on both perimeters. Irish pooled figures for 2010 and 2011 are primary-dwelling only, the Central Bank publishing no buy-to-let cells before 2012Q2; those rows are marked and are not used for any perimeter statement.

| year | conduct-regulated: Ireland per 1,000 | conduct-regulated: England and Wales per 1,000 | conduct-regulated ratio | pooled ratio |
|---|---:|---:|---:|---:|
| 2010 | 8.13 | 133.90 | 16.46 | 13.54 (marked) |
| 2011 | 8.77 | 144.06 | 16.43 | 13.74 (marked) |
| 2012 | 6.53 | 131.30 | 20.11 | 18.32 |
| 2013 | 7.94 | 123.06 | 15.50 | 13.48 |
| 2014 | 16.66 | 104.69 | 6.28 | 6.05 |
| 2015 | 24.79 | 58.57 | 2.36 | 2.06 |
| 2016 | 30.79 | 39.27 | 1.27 | 1.18 |
| 2017 | 28.69 | 37.76 | 1.32 | 0.91 |
| 2018 | 19.11 | 33.48 | 1.75 | 1.97 |
| 2019 | 12.72 | 41.08 | 3.23 | 4.04 |
| 2020 | 4.07 | 11.23 | 2.76 | 3.59 |
| 2021 | 3.05 | 10.98 | 3.60 | 3.40 |
| 2022 | 2.71 | 26.68 | 9.83 | 10.59 |
| 2023 | 3.24 | 20.21 | 6.24 | 9.96 |
| 2024 | 3.49 | 26.04 | 7.45 | 13.41 |
| 2025 | 4.86 | 37.30 | 7.68 | 11.58 |

The conduct-regulated ratio runs from 1.27 in 2016 to 20.11 in 2012, a factor of 15.8, with a median of 6.26; the pooled ratio runs from 0.91 in 2017 to 18.32 in 2012, a factor of 20.2, with a median of 8.01. Twelve of the sixteen conduct-regulated years and eleven of the sixteen pooled years fall below the first draft's quoted floor of 11.6. In 2017 the pooled ratio falls below 1: Ireland dispossessed more per deep-arrears case than England and Wales, 49.90 against 45.19 per 1,000.

Two measured facts govern how that reversal should be read. It is a pooled-perimeter phenomenon: on the like-for-like pairing the ratio never falls below 1 in any of the sixteen years, its minimum being 1.27, and the 2017 pooled figure is driven by a single quarter, 2017Q4 recording 1,364 Irish voluntary surrenders against 350 to 502 in adjacent quarters, of which 1,191 are buy-to-let, so the inversion comes from the segment the perimeter cut removes. And the sign is the least interesting thing the panel destroys: what it destroys is the magnitude, the like-for-like ratio moving by a factor of sixteen under an unchanged Code of Conduct on Mortgage Arrears and an unchanged conduct sourcebook, so any statement of the form "England and Wales dispossesses at N times the Irish rate" is a statement about a date.

The movements line up with enforcement events rather than with the credit cycle. The 2014 to 2018 collapse is Ireland's own post-Dunne repossession surge: the 2011 judgment opened a lacuna in the statutory basis for possession orders [3], the 2013 reform closed it, and Irish completions rose from 362 in 2010 to 3,413 in 2017 before falling back to 109 in 2024. That is the enforcement-institution variation this paper invokes to explain Ireland, appearing inside Ireland, and the first draft discarded it by taking one cross-section. The 2020 to 2021 trough is the COVID moratorium in both systems, English regulated possessions falling to 1,309 in 2021, and the 2022 to 2025 recovery is the post-moratorium English restart under the 2023 Mortgage Charter [4].

### 5.4 Finding 4: the composition confound, tested by something that can fail

The severity attack the first draft ran cannot fail, and is withdrawn. We verified the identity of Section 4.5 on the pipeline's own outputs: the maximum absolute deviation between predicted and actual matched ratio across all seven cells is 3.55e-15 on both perimeters, and all of the reported widening came from raising the English band edge, deepening the Irish cut alone narrowing the ratio. Two further first-draft statements about that table are withdrawn with it: its loosest cell applied no severity restriction to England and Wales at all and is numerically the in-possession scope toggle, and the claim that some matched cells were statistically distinguishable from the unmatched headline is not a defined test, because every cell shares the identical numerators. The arithmetic of each withdrawal is in the response to reviewers, and the matched cells are retained in Appendix Table A10 as a description of the relative depth of the two books, carrying no independent evidence.

The replacement is the composition-null admissibility bound. Table 5 reports it on the conduct-regulated perimeter under the loose crosswalk; the pooled companion is Appendix Table A9, whose verdicts match year for year.

Table 5. The composition-null admissibility bound, conduct-regulated perimeter, three-bin loose crosswalk. The admissible band is where the ratio must lie if the two systems share any common depth-intensity schedule whatever. The observed ratio is taken on the stock the bins partition, the arrears stock excluding cases already in possession, so it differs slightly from the headline convention. The null is rejected when the lower confidence bound exceeds the top of the band.

| year | observed ratio (95% CI) | admissible band under the composition null | observed / upper bound | verdict |
|---|---|---|---:|---|
| 2012 | 21.07 (19.43 to 22.84) | 0.374 to 1.691 | 12.46 | null rejected |
| 2013 | 16.12 (15.00 to 17.33) | 0.284 to 2.137 | 7.54 | null rejected |
| 2014 | 6.51 (6.15 to 6.88) | 0.229 to 2.957 | 2.20 | null rejected |
| 2015 | 2.42 (2.29 to 2.55) | 0.220 to 3.136 | 0.77 | null survives |
| 2016 | 1.29 (1.23 to 1.37) | 0.423 to 2.355 | 0.55 | null survives |
| 2017 | 1.34 (1.26 to 1.42) | 0.459 to 2.217 | 0.60 | null survives |
| 2018 | 1.78 (1.65 to 1.91) | 0.505 to 2.201 | 0.81 | null survives |
| 2019 | 3.29 (3.01 to 3.60) | 0.497 to 2.067 | 1.59 | null rejected |
| 2020 | 2.78 (2.36 to 3.27) | 0.526 to 1.938 | 1.43 | null rejected |
| 2021 | 3.63 (2.98 to 4.44) | 0.560 to 1.866 | 1.95 | null rejected |
| 2022 | 9.98 (8.01 to 12.44) | 0.554 to 1.836 | 5.44 | null rejected |
| 2023 | 6.38 (5.20 to 7.83) | 0.544 to 1.698 | 3.75 | null rejected |
| 2024 | 7.64 (6.23 to 9.38) | 0.607 to 1.508 | 5.07 | null rejected |
| 2025 | 7.96 (6.57 to 9.64) | 0.578 to 1.655 | 4.81 | null rejected |

The attack fails in 2015 to 2018 on both perimeters: the observed ratio lies inside the admissible band, some common depth-intensity schedule reproduces the gap exactly, and composition alone accounts for all of it. Under the tight band-edge variant the null also survives 2019 to 2021, so seven of the fourteen years. We report the failures because an attack that cannot fail is not an attack, and because they fall precisely in the years of Ireland's post-Dunne enforcement surge, when the two books were closest in both intensity and depth.

In the years the headline is drawn from, the null is rejected decisively. In 2024, on the conduct-regulated perimeter, the observed ratio of 7.64 is 5.07 times the largest ratio any common depth schedule can produce, and its 95 per cent lower bound of 6.23 is more than four times that ceiling, so composition can account for a factor of at most 1.51 of a 7.64-fold gap; the pooled perimeter gives the same verdict more strongly, 13.95 against a ceiling of 1.583.

A second form asks whether composition can drive the panel rather than a single year: the largest multiplicative movement any fixed admissible schedule can produce is the widest admissible band. Observed movement is 16.27 against an admissible 14.25 on the conduct-regulated perimeter and 20.75 against 8.31 on the pooled perimeter, so composition cannot generate the observed time variation on either; but the conduct-regulated margin is only 1.14-fold, so this form is suggestive and the conclusion rests on the per-year test.

### 5.5 Finding 5: the convention grid, and the least favourable defensible cut

The stock-flow convention grid is retained and re-run inside each perimeter; the full cells are Appendix Tables A6 and A8. On the conduct-regulated perimeter the like-for-like cells span 7.45 to 8.13 in 2024 and 7.68 to 8.91 in 2025; on the pooled perimeter, 13.41 to 14.91 and 11.58 to 13.74; outside the perimeter, 43.70 to 53.32 and 26.24 to 34.53. The least favourable like-for-like cell on each perimeter is the named fourth-quarter convention itself. The convention the first draft treated as the paper's primary uncertainty object therefore moves the ratio by at most 9 per cent, against 80 per cent for the perimeter and a factor of sixteen for the calendar.

Applying the least-favourable-cut rule over all 164 candidate cuts gives three numbers, and we report all three rather than the flattering scope. Over the whole grid the minimum is 0.91, the 2017 pooled cell in which Ireland dispossessed more per deep-arrears case than England and Wales; restricted to the conduct-regulated perimeter it is 1.27, in 2016; over the post-moratorium window 2022 to 2025 on that perimeter it is 6.24, in 2023; and within the two named years, over every perimeter, convention and matched cell, it is 7.45. No single floor is defensible, because the quantity is not a constant, and the paper's claim is stated at an explicit scope rather than as a number with an implicit one.

### 5.6 Finding 6: the Irish funnel is saturated, not empty

The Irish enforcement pipeline is not idle. Table 6 walks 1,000 deep-arrears accounts through the two conduct-regulated funnels for 2024. The stages are same-year cross-sections, not entry-cohort probabilities, so they describe standing throughput rather than the fate of a tracked cohort; the public aggregates cannot support entry-cohort funnels for either system, which is a stated limit rather than an approximated one.

Table 6. Funnel stages per 1,000 deep-arrears cases, 2024, same-year cross-section. Ireland: per 1,000 accounts more than 90 days past due. England and Wales: per 1,000 return arrears cases. The measurement basis is marked in each row.

| stage | Ireland | England and Wales | basis of the England and Wales cell |
|---|---:|---:|---|
| in legal proceedings, stock | 141 | not published on a comparable basis | not applicable |
| new proceedings or claims in the year | 35 | 126 | MoJ England and Wales numerator over return United Kingdom denominator |
| orders granted in the year | 4.3 | 80 | MoJ England and Wales numerator over return United Kingdom denominator |
| completed dispossessions in the year | 3.3 | 45 | return United Kingdom numerator and denominator |

Ireland lodges new proceedings against 35 of every 1,000 deep-arrears accounts and already holds 141 of them in legal proceedings, yet grants only 4.3 possession orders and completes only 3.3 dispossessions per 1,000, of which 1.6 on foot of an order. The probability that a decided Circuit Court possession case ends in a granted order is 0.472 (Wilson 0.416 to 0.528) in 2024, the same conversion object reported from the 2019 court lists by Kenna [26]. The English stages convert 126 claims per 1,000 into 80 orders, with an order granted in 0.631 of same-year claims; the two conversion figures are constructed differently, one conditional on cases decided and one on same-year claims, and are not to be differenced.

The orders-granted series is Appendix Table A3: every value is machine-extracted, all seven cross-vintage restatements agree exactly, and orders granted fell 87 per cent from 2016 to 2024, from 1,088 to 141, while the deep-arrears stock stayed large relative to the book. The granted-plus-not-granted identity against the Circuit Court resolved-by-court count is checkable in six of the nine years: it holds exactly in five, fails in 2020, where the published table is itself internally short by 20 cases, and is untestable in three years that publish no resolved-by-court count or no not-granted figure. The first draft described the check as holding in every year except 2020, which overstated its coverage. Orders granted are Circuit Court only, that court carrying 77.5 to 94 per cent of incoming possession cases across the years with a published jurisdiction split.

### 5.7 Finding 7: the American delay signature, sign-robust and modest under censoring

Table 7 reports the American delay signature under six classification schemes on the 5,350,000-loan panel, measured censoring-aware.

Table 7. Judicial against non-judicial forced-sale completion at matched 180-day severity, six classification schemes, censoring-aware. KM median is the Kaplan-Meier median months to completed forced sale over all loans ever 180 days past due, non-completers right-censored; the delay ratio is the direct-bootstrap ratio. Hazard is completions per 1,000 post-180-day loan-years. Loan counts per scheme are in Appendix Table A2.

| scheme | KM median judicial / non-judicial (months) | KM delay ratio (95% CI) | hazard judicial / non-judicial (ratio) | P(completion) judicial / non-judicial |
|---|---|---|---|---|
| S0 baseline, ambiguous held out | 125 / 102 | 1.23 (1.13 to 1.32) | 90 / 131 (0.69) | 0.309 / 0.363 |
| S1 practice convention, Maryland judicial | 128 / 113 | 1.13 (1.05 to 1.25) | 89 / 126 (0.70) | 0.305 / 0.356 |
| S2 all five ambiguous to judicial | 138 / 102 | 1.35 (1.24 to 1.47) | 87 / 131 (0.66) | 0.301 / 0.363 |
| S3 all five ambiguous to non-judicial | 125 / 117 | 1.07 (0.98 to 1.15) | 90 / 122 (0.74) | 0.309 / 0.351 |
| S4 excluding COVID-era entries, 2020Q2 to 2021Q4 | 65 / 30 | 2.17 (2.06 to 2.23) | 110 / 172 (0.64) | 0.377 / 0.457 |
| S5 GFC-era entries only, 2007 to 2012 | 59 / 24 | 2.46 (2.38 to 2.61) | 109 / 179 (0.61) | 0.444 / 0.541 |

Table 7 corrects a code fault in the first draft. Scheme S1, the practice convention assigning Maryland to the judicial set, was not implemented in the delay script: its classifier omitted the assignment line the classification script carries, so Maryland fell through to non-judicial and every S1 delay figure delivered was in fact scheme S3. With the fault fixed, S1 has 83,948 judicial and 96,665 non-judicial loans ever 180 days past due, medians of 128 and 113 months, a delay ratio of 1.133 (1.052 to 1.248) and a hazard ratio of 0.705.

The Kaplan-Meier median is reached in both arms at every scheme, but at the baseline and the two symmetric ambiguous cuts it sits deep in the sparse right tail. The observed completion shares are 0.309 and 0.363; the survival curve implies eventual completion of 55.9 and 58.4 per cent, but that rests on the independent-censoring assumption competing exits violate (Section 4.4), and the two are different estimands. The first draft asserted both in support of the same point, and that is withdrawn. The median delay ratio is modest, 1.23 at baseline, and at the least-favourable classification cut its interval touches 1, at 0.976 to 1.147; after the S1 fix that cut is S3 alone, and the first draft's statement that S1 and S3 both touch 1 was an artefact of the duplication. S4 and S5 are window restrictions rather than robustness cuts on the same population, so their medians are reached early and their ratios larger.

The judicial-slower sign is nonetheless robust, on three censoring-robust magnitudes that agree at every classification cut, each with an interval excluding the null. The completion hazard, the same flow-over-stock unit as the Irish and English legs, is 90 completions per 1,000 post-180-day loan-years in judicial states against 131 in non-judicial at baseline, a ratio between 0.665 and 0.736 across the four classification cuts, so non-judicial states complete forced sales 1.36 to 1.50 times as fast; the floor is 1.358 exactly and survives the S1 fix. The restricted mean survival time to 280 months leaves judicial loans 4 to 9 per cent longer in the unresolved post-180-day state, 152.2 against 142.9 months at baseline, with a bootstrap interval excluding 1 at every cut. The 40th-percentile time to completion is 61 months against 31 at baseline, a ratio between 1.61 and 2.06; that quantile is not pre-specified, since the code selects the highest of a candidate set reached in both arms, so the estimand is the intended one but the rule is data-adaptive. The least-favourable defensible delay magnitude is therefore the completion-flow form, at least 1.36 times as fast and 1.45 at baseline, with the median delay ratio of 1.23 (1.13 to 1.32) carried as the direct time ratio and understood to be tail-fragile.

The completer-conditional statistic is retained as a labelled sensitivity, not a second headline: among loans that did complete, the plain median time from 180-day entry to completion was 21 months in judicial states against 11 in non-judicial, a ratio of 1.91 spanning 1.75 to 2.00 across the six schemes. Conditioning on completion ignores the right-censoring of the majority that never complete, which inflates the ratio by roughly half relative to the censoring-aware median. The state classification with a statutory anchor per state ships as a supplementary file.

### 5.8 Finding 8: the whole-Enterprise book confirms the loan-level arm

The Freddie loan-level arm is a sample; the FHFA report is the population. Appendix Table A4 gives the whole-Enterprise benchmark, extracted with the published internal identities verified: on the combined book of 30.9 million loans the Enterprises completed 12,059 forced sales in 2024 against a mean 60-plus-day stock of 230,250, or 52.4 per 1,000, ranging from 46.9 to 62.7 across 2022 to 2025. That severity grain, 60 days, is shallower than the Irish 90-day cut and than the England and Wales balance-band cut, so the first draft's statement that the United States completes at about 16 times Ireland's deep-arrears intensity is a ratio of two differently defined denominators and is withdrawn; the qualitative statement stands.

### 5.9 Finding 9: Spain converts filings to evictions at a collapsing rate

Spain has no public account-level arrears stock, so it cannot enter the matched-severity claim and is measured as flows. Appendix Table A5 gives mortgage evictions carried out per same-year foreclosure filing, a ratio of two same-year flows and not a cohort conversion rate, so no cohort statement is made about it. It moves down across the decade, from 0.31 in 2013 through a peak of 0.82 in 2019 to 0.22 in 2024 and 0.14 in 2025, with 23,164 filings and 5,073 mortgage evictions in 2024, a co-movement consistent with the successive moratoria overlays [5, 6, 7] and the later COVID-era and cost-of-living extensions, whose distributional incidence is documented in the evictions literature [49]. The comparative Spanish repossession literature [21] characterises this panel qualitatively; the contribution here is to put its conversion ratio on the same annual grid as the other systems.

### 5.10 Finding 10: Ireland's shadow stock inside the courts

The Irish compression is not queue congestion at the entrance to the courts; it is cases that enter and then do not resolve. Of in-court possession cases past their first hearing at 2024Q4, on a base of 4,615, 39.7 per cent had been past that hearing for more than two years and 23.6 per cent for more than five; at 2025Q4, on a base of 5,039, the figures are 38.0 and 18.5 per cent. With Finding 6 this establishes that the compression operates after entry. It does not establish that the stock is ageing, and the first draft's claim that it is, is withdrawn: both duration shares fell between the two available observations, the count past five years falling from 1,088 to 933 and the under-one-year count rising from 1,842 to 2,067.

### 5.11 Finding 11: the repossession-series reconciliation, bounded

The one data-quality question the Irish repossession series raises is whether cells omitted from the open CSV are structural zeros or suppressed positives. We reconcile against the published possession-stock identity per entity-format cell. It balances exactly in only 42.5 per cent of the 186 fully populated cells, so those cells themselves carry timing and reclassification noise and the identity can bound but not adjudicate individual absences; of the 58 partially populated cells, 24 are zero-consistent and 34 carry a residual the absent cell would absorb. Reconstructing those residuals bounds the annual flows, the largest understatement being 78 properties in 2018 and the bound in the named years a single property (Appendix Table A7). The first draft claimed the headline was unaffected at two decimal places, which is false and is withdrawn: the bound moves the 2024 pooled Irish rate from 3.3339 to 3.3645, the 2024 ratio from 13.4067 to 13.2848 and the 2025 ratio from 11.5767 to 11.4862. The reconciliation therefore moves the ratio by about 1 per cent, an order of magnitude less than the perimeter and two orders less than the calendar, so it is not the binding uncertainty.

## 6 Discussion

### 6.1 What the panel changes about the claim

The first draft claimed that whether a mortgage in deep arrears ends in dispossession is governed by the enforcement regime, and supported it with a single cross-section. The panel does not support a claim of that form. At any given date the wedge between the two conduct-regulated systems is large and is not explained by the composition of their arrears books, but its magnitude is not a property of the two regimes: it moves by a factor of sixteen across sixteen years under unchanged codes on both sides and by 80 per cent with the perimeter, and in four of the fourteen testable years, seven under the tight crosswalk variant, the entire gap is admissible as composition.

That is a finding about how cross-country enforcement comparisons are made, not a caveat about this one. The published literature reports enforcement outcomes as country attributes, in indices, typical durations and per-country recovery rates [12, 14, 15, 16, 19]. If the realised outcome per unit of distress in one country pair moves by a factor of sixteen inside sixteen years, a country attribute is the wrong object and a comparison at one date is under-identified in a way no confidence interval reports.

### 6.2 Two enforcement signatures, still separated

The two-signature contrast survives at the dates where it can be measured. Conduct regulation is associated with a compressed level, and the composition test rejects the explanation that this is merely the shape of the two books, with the perimeter decomposition inside England and Wales pointing the same way and holding far more fixed. Judicial process is associated with delay and only a modest level gap, the eventual probability of forced sale differing by 5.5 points, about a 15 per cent relative reduction.

Two things must be said against this contrast rather than for it. The arms are different estimands: the European object is an annual flow over a point-in-time stock, a period rate with no cohort interpretation, while the American level object is a cumulative lifetime probability, so 5.5 points and 7.45 times are not on a common scale and the comparison is qualitative. And the American arm is inferred at the loan level while judicial status is a state attribute, so its intervals are narrower than the design supports; a state-clustered treatment would widen them materially and is the correct next step. Neither point disturbs the sign, which is what the argument needs.

### 6.3 What compression means for financial-stability monitoring

The implication for how deep-arrears and non-performing-loan stocks are read in stability monitoring [8, 9, 10] survives the rebuild but changes shape. A given stock of loans in deep arrears is not a given quantity of latent loss crystallisation, and the correction needed to make two countries' stocks commensurable is not a constant: on the like-for-like perimeter it was about 7.5 in 2024, about 1.3 in 2016 and about 20 in 2012. A monitor cannot take a published enforcement multiplier off the shelf, because the multiplier is dated. What it can do is what this paper does: resolve the regulatory perimeter, because pooling across it is asymmetric and inflates whichever country has the larger unregulated segment; compute the wedge for the date in question rather than importing one; and bound the part of it composition can explain, which the admissibility bound does with no unpublished inputs. Translating the wedge into a balance-sheet quantity would need assumptions about collateral value paths and discount rates that this paper's open-data discipline does not support, and is not attempted here.

One first-draft reading of the Irish case is withdrawn. Compression does defer dispossession and the in-court stock is long-lived, but the claim that the stock is ageing is not supported by the two available observations, and the deep-arrears stock itself is draining, from 44,776 in 2021 to 26,449 in 2025 on the pooled measure. The same distress evidently resolves through routes this paper does not measure, cure, capitalisation, restructure, assisted voluntary sale, mortgage-to-rent, personal insolvency and receivership. The wedge measured here is between dispossession routes, not between resolution and non-resolution, and the accumulation language of the first draft went further than the evidence.

### 6.4 What the paper does not claim

The comparison is descriptive and we claim no causal identification of any institution's effect. The institutional events named against the panel in Section 5.3, the Dunne judgment and its legislative fix, the COVID moratorium and the Mortgage Charter, are a reading of the timing and not an estimate of an effect. Readers wanting causal estimates of court severity within a single system are better served by the discontinuity design of Montebruno, Silva and Szumilo [25] or by the Irish enforcement-lapse design of O'Malley [29].

The matched-severity claim is a three-system claim, and within the United States it is a within-country contrast; Spain is a flows-and-events panel because it publishes no arrears stock. The England and Wales label is applied to a return published on a United Kingdom basis, with the residual Scotland and Northern Ireland wedge of Section 3.1. Numerator and denominator units differ within each system, properties against accounts on both sides, and the mismatch largely cancels in the ratio.

The crosswalk is annuity arithmetic rather than loan-level validation, because no public United Kingdom loan-level arrears data exists, and its grid spans fully amortising repayment loans only. Interest-only and reduced-payment products, common in the non-regulated book and in restructured Irish arrears, sit outside it, which is why the composition bound is reported at both the loose and the tight middle band edge, the tight variant letting the null survive three further years. The American severity match is at 180 days, its delay estimator treats competing exits as independent censoring, and its intervals ignore state-level clustering; all three are stated limits rather than solved problems. Stage ratios are same-year cross-sections rather than entry-cohort probabilities. The Irish orders stage is Circuit Court only, and the 2020 published table is internally short by 20 cases. Of the 49 references below, eight could not be independently confirmed against a primary source in the accompanying reference audit, where they are marked rather than silently corrected, and the archived analysis carries no citable persistent identifier.

Finally, and unusually, this paper carries an explicit record of its own withdrawn claims. Twenty statements from the first draft, including its abstract's headline floor, its units, its severity attack and one code-level implementation, are listed in the accompanying response to reviewers and in the project results file.

## 7 Conclusion

A household that falls the same distance behind on its mortgage faces a probability of losing its home that differs across enforcement systems by an amount the depth of its arrears cannot account for. On the like-for-like conduct-regulated perimeter, England and Wales completed 26.04 dispossessions per 1,000 arrears cases at or above 1.5 per cent of the outstanding balance in 2024 against Ireland's 3.49 per 1,000 accounts more than 90 days past due, a ratio of 7.45 with a sampling interval of 6.07 to 9.14. Pooling the non-regulated English book in raises that to 13.41 on a different perimeter, and the difference is a book that carries a fifth of English arrears and supplies more than half of English possessions from outside conduct regulation, at 4.3 times the regulated book's intensity under one law and one calendar year. The composition explanation was tested with a bound that could have failed and does fail elsewhere: in 2024 the observed ratio is five times the largest ratio any common depth-intensity schedule can produce, while in 2015 to 2018 composition accounts for all of the gap, which we report.

The claim we cannot make, and that the first draft made, is that this is a property of the two regimes. Run on every year both registers cover, the identical construction gives a ratio from 1.27 to 20.11 on the conduct-regulated perimeter and from 0.91 to 18.32 on the pooled one, under codes that did not change, tracking Ireland's post-Dunne repossession surge, the COVID moratorium and the Mortgage Charter restart. A single cross-section can be made to yield almost any answer, and which one it yields is a matter of the date and of the perimeter rather than of the institutions. No single floor is defensible. That is a result about how such comparisons should be made, and it is the one we would defend hardest.

Ireland's funnel is saturated rather than empty, holding 141 of every 1,000 deep-arrears accounts in legal proceedings, granting 4.3 orders and completing 3.3 dispossessions per 1,000, while the United States separates the two mechanisms the design was built to distinguish, non-judicial states completing at least 1.36 times as fast as judicial states with a level gap of 5.5 points. The evidence is assembled entirely from open sources with recorded provenance, so every number can be recomputed, including the ones we have withdrawn.

## References

[1] Zhane, K. (2026). Arrears Without Possessions: The UK Mortgage Forbearance Wedge Is Confined to the Regulatory Perimeter. Companion working paper (UK-16), PhD-by-publication programme. Working paper.

[2] Central Bank of Ireland (2013). Code of Conduct on Mortgage Arrears. Central Bank of Ireland, revised 2013, as amended. https://www.centralbank.ie/docs/default-source/Regulation/consumer-protection/other-codes-of-conduct/24-gns-4-2-7-2013-ccma.pdf

[3] Start Mortgages Ltd and others v Gunn and others [2011] IEHC 275 (High Court of Ireland, Dunne J., 25 July 2011). https://www.bailii.org/ie/cases/IEHC/2011/H275.html

[4] Financial Conduct Authority. Mortgages and Home Finance: Conduct of Business sourcebook (MCOB), FCA Handbook, chapter 13 (arrears, payment shortfalls and repossessions); and HM Treasury, the Financial Conduct Authority and participating lenders (2023). Mortgage Charter. GOV.UK, June 2023. The Mortgage Charter is a separate voluntary agreement published alongside, not inside, the FCA Handbook.

[5] Real Decreto-ley 6/2012, de 9 de marzo, de medidas urgentes de proteccion de deudores hipotecarios sin recursos (Code of Good Practice), and Real Decreto-ley 27/2012, de 15 de noviembre, de medidas urgentes para reforzar la proteccion a los deudores hipotecarios (launch moratorium). Boletin Oficial del Estado, Spain. https://www.boe.es/buscar/act.php?id=BOE-A-2012-3394 and https://www.boe.es/buscar/act.php?id=BOE-A-2012-14115

[6] Court of Justice of the European Union (2013). Mohamed Aziz v Caixa d'Estalvis de Catalunya, Tarragona i Manresa (Catalunyacaixa), Case C-415/11, judgment of 14 March 2013. ECLI:EU:C:2013:164. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:62011CJ0415

[7] Ley 1/2013, de 14 de mayo, de medidas para reforzar la proteccion a los deudores hipotecarios, reestructuracion de deuda y alquiler social. Boletin Oficial del Estado, Spain. https://www.boe.es/buscar/act.php?id=BOE-A-2013-5073

[8] European Systemic Risk Board (2019). Macroprudential approaches to non-performing loans. European Systemic Risk Board, Frankfurt, January 2019.

[9] Aiyar, S., Bergthaler, W., Garrido, J. M., Ilyina, A., Jobst, A., Kang, K., Kovtun, D., Liu, Y., Monaghan, D., and Moretti, M. (2015). A Strategy for Resolving Europe's Problem Loans. IMF Staff Discussion Note SDN/15/19, International Monetary Fund, Washington DC.

[10] European Central Bank (2017). Guidance to banks on non-performing loans. ECB Banking Supervision, Frankfurt, March 2017.

[11] Caballero, R. J., Hoshi, T., and Kashyap, A. K. (2008). Zombie Lending and Depressed Restructuring in Japan. American Economic Review, 98(5), 1943-1977. DOI 10.1257/aer.98.5.1943.

[12] Stanga, I., Vlahu, R., and de Haan, J. (2020). Mortgage arrears, regulation and institutions: Cross-country evidence. Journal of Banking and Finance, 118, 105889. DOI 10.1016/j.jbankfin.2020.105889.

[13] European Mortgage Federation (2025). Hypostat 2025: A Review of Europe's Mortgage and Housing Markets. EMF-ECBC, Brussels. Thirty-one European countries plus nine others, data to end-2024.

[14] European Banking Authority (2020). Report on the benchmarking of national loan enforcement frameworks, response to the European Commission Call for Advice. EBA, Paris, 18 November 2020. Loan-by-loan collection from more than 160 banks in 27 Member States covering about 1.2 million loans under enforcement.

[15] van Hoenselaar, F., Cournede, B., De Pace, F., and Ziemann, V. (2021). Mortgage finance across OECD countries. OECD Economics Department Working Papers No. 1693, OECD Publishing, Paris. DOI 10.1787/f97d7fe0-en.

[16] European Commission (2019). Study on the analysis of the individual and collective loan enforcement laws in the EU Member States. Publications Office of the European Union, Luxembourg.

[17] Djankov, S., McLiesh, C., and Shleifer, A. (2007). Private credit in 129 countries. Journal of Financial Economics, 84(2), 299-329. DOI 10.1016/j.jfineco.2006.03.004.

[18] Djankov, S., Hart, O., McLiesh, C., and Shleifer, A. (2008). Debt Enforcement around the World. Journal of Political Economy, 116(6), 1105-1149. DOI 10.1086/595015.

[19] World Bank (2020). Doing Business 2020: Comparing Business Regulation in 190 Economies. Enforcing Contracts and Resolving Insolvency indicators. World Bank, Washington DC.

[20] Chapter 22, Mortgage Markets and Foreclosure Processes in Europe and the United States, in Enoch, C., Everaert, L., Tressel, T., and Zhou, J.-P. (eds.) (2014). From Fragmentation to Financial Integration in Europe. International Monetary Fund, Washington DC. Cited without an author attribution because the chapter's authorship could not be independently verified.

[21] Cano Fuentes, G., Etxezarreta Etxarri, A., Dol, K., and Hoekstra, J. (2013). From Housing Bubble to Repossessions: Spain Compared to Other West European Countries. Housing Studies, 28(8), 1197-1217. DOI 10.1080/02673037.2013.818622.

[22] Kenna, P., Nasarre-Aznar, S., Sparkes, P., and Schmid, C. U. (eds.) (2018). Loss of Homes and Evictions across Europe: A Comparative Legal and Policy Examination. Edward Elgar, Cheltenham. ISBN 9781788116985.

[23] Gerlach-Kristen, P., and Lyons, S. (2018). Determinants of mortgage arrears in Europe: evidence from household microdata. International Journal of Housing Policy, 18(4), 545-567. DOI 10.1080/19491247.2017.1357398.

[24] Scanlon, K., Lunde, J., and Whitehead, C. (2011). Responding to the housing and financial crises: mortgage lending, mortgage products and government policies. International Journal of Housing Policy, 11(1), 23-49. DOI 10.1080/14616718.2011.548585.

[25] Montebruno, P., Silva, O., and Szumilo, N. (2025). Judge Dread: Court severity, repossession risk and demand in mortgage and housing markets. The Economic Journal, 135(669), 1677-1710. DOI 10.1093/ej/ueaf006.

[26] Kenna, P. (2020). A Lost Decade: Study on Mortgage Possession Court Lists in Ireland. Centre for Housing Law, Rights and Policy, National University of Ireland Galway.

[27] Aron, J., and Muellbauer, J. (2016). Modelling and forecasting mortgage delinquency and foreclosure in the UK. Journal of Urban Economics, 94, 32-53. DOI 10.1016/j.jue.2016.03.005.

[28] Goodman, L., and Zhu, J. (2024). Preventing Foreclosures: What Has Been Done? What Is to Come? Urban Institute, Washington DC, July 2024.

[29] O'Malley, T. (2021). The Impact of Repossession Risk on Mortgage Default. The Journal of Finance, 76(2), 623-650. DOI 10.1111/jofi.12990.

[30] McCann, F. (2017). Resolving a Non-Performing Loan crisis: The ongoing case of the Irish mortgage market. Central Bank of Ireland Research Technical Paper 10/RT/17; also European Systemic Risk Board Working Paper Series No. 71, February 2018.

[31] Labonne, C., McCann, F., and O'Malley, T. (2021). Delivering debt relief through the banking sector: Lessons from the Irish mortgage market. Central Bank of Ireland Research Technical Paper 6/RT/21; also circulated by the Federal Reserve Bank of Boston, 2021.

[32] Kelly, R., and O'Malley, T. (2016). The good, the bad and the impaired: A credit risk model of the Irish mortgage market. Journal of Financial Stability, 22, 1-9. DOI 10.1016/j.jfs.2015.09.005.

[33] Kelly, R., and McCann, F. (2016). Some defaults are deeper than others: Understanding long-term mortgage arrears. Journal of Banking and Finance, 72, 15-27. DOI 10.1016/j.jbankfin.2016.07.006.

[34] Lydon, R., and McCann, F. (2017). The income distribution and the Irish mortgage market. Central Bank of Ireland Economic Letter, Vol. 2017 No. 5 (05/EL/17).

[35] Danne, C., and McGuinness, A. (2016). Mortgage modifications and loan performance. Central Bank of Ireland Research Technical Paper 05/RT/16.

[36] Mian, A., Sufi, A., and Trebbi, F. (2015). Foreclosures, House Prices, and the Real Economy. The Journal of Finance, 70(6), 2587-2634. DOI 10.1111/jofi.12310.

[37] Gerardi, K., Lambie-Hanson, L., and Willen, P. S. (2013). Do borrower rights improve borrower outcomes? Evidence from the foreclosure process. Journal of Urban Economics, 73(1), 1-17. DOI 10.1016/j.jue.2012.06.003.

[38] Cordell, L., Geng, L., Goodman, L. S., and Yang, L. (2015). The Cost of Foreclosure Delay. Real Estate Economics, 43(4), 916-956. DOI 10.1111/1540-6229.12107.

[39] Demiroglu, C., Dudley, E., and James, C. M. (2014). State Foreclosure Laws and the Incidence of Mortgage Default. Journal of Law and Economics, 57(1), 225-280. DOI 10.1086/674868.

[40] Ghent, A. C., and Kudlyak, M. (2011). Recourse and Residential Mortgage Default: Evidence from US States. The Review of Financial Studies, 24(9), 3139-3186. DOI 10.1093/rfs/hhr055.

[41] Central Bank of Ireland (2026). Residential Mortgage Arrears and Repossessions Statistics. Open data, opendata.centralbank.ie, quarterly 2009Q3 to 2026Q1, retrieved 23 July 2026. CC BY 4.0. https://opendata.centralbank.ie/dataset/23075b1d-a112-4ae8-b1b2-f52eea3c2a6e

[42] Courts Service of Ireland (2017 to 2024). Annual Reports and open case-statistics data. courts.ie and data.courts.ie, retrieved 24 July 2026. https://data.courts.ie/

[43] Financial Conduct Authority and Bank of England (2026). Mortgage Lenders and Administrators Return (MLAR) statistics, table 1.7. United Kingdom, regulated and non-regulated book, quarterly 2007Q1 to 2026Q1. https://www.fca.org.uk/data/mortgage-lending-statistics

[44] Ministry of Justice (2026). Mortgage and landlord possession statistics, England and Wales. GOV.UK, annual and quarterly to 2026Q1. Open Government Licence v3. https://www.gov.uk/government/collections/mortgage-and-landlord-possession-statistics

[45] Freddie Mac (2026). Single-Family Loan-Level Dataset. freddiemac.com, standard 30-year fixed sample, origination quarters 1999Q1 to 2025Q3. https://www.freddiemac.com/research/datasets/sf-loanlevel-dataset

[46] Federal Housing Finance Agency (2026). Foreclosure Prevention, Refinance and FPM Report, first quarter 2026. FHFA, Washington DC. https://www.fhfa.gov/document/d/fprp/foreclosure-prevention-refi-fpm-report-1q2026

[47] Instituto Nacional de Estadistica (2026). Estadistica sobre Ejecuciones Hipotecarias (EH). INE, jaxiT3 series, quarterly 2014T1 to 2026T1. https://www.ine.es/jaxiT3/Datos.htm?t=7709

[48] Consejo General del Poder Judicial (2026). Efecto de la crisis en los organos judiciales: series por Tribunal Superior de Justicia. CGPJ, quarterly 2007T1 to 2026T1. https://www.poderjudicial.es/cgpj/es/Temas/Estadistica-Judicial/Estudios-e-Informes/Efecto-de-la-Crisis-en-los-organos-judiciales/Efecto-de-la-Crisis-en-los-organos-judiciales

[49] Gutierrez, A., and Delclos, C. (2016). The uneven distribution of evictions as new evidence of urban inequality: A spatial analysis approach in two Catalan cities. Cities, 56, 101-108. DOI 10.1016/j.cities.2016.04.007.

## Appendix

### Appendix A. Supplementary tables

Table A1. Severity crosswalk grid. Days-past-due equivalent of each England and Wales arrears-balance band edge, and balance-share equivalent of each Irish day-count threshold, under the central case ($r = 4$ per cent, 20 remaining years, $m = 0.606$ per cent per month) and across the annuity grid ($r$ from 2 to 6 per cent, remaining term 10 to 25 years).

| band edge, share of balance | central days | grid-minimum days | grid-maximum days |
|---|---:|---:|---:|
| 1.5 per cent | 75 | 41 | 108 |
| 2.5 per cent | 126 | 69 | 180 |
| 5.0 per cent | 251 | 137 | 359 |
| 7.5 per cent | 377 | 206 | 539 |
| 10.0 per cent | 502 | 274 | 718 |

| days-past-due threshold | central share | grid-minimum share | grid-maximum share |
|---|---:|---:|---:|
| 90 days | 1.79 per cent | 1.25 per cent | 3.28 per cent |
| 180 days | 3.58 per cent | 2.51 per cent | 6.56 per cent |
| 720 days | 14.33 per cent | 10.03 per cent | 26.26 per cent |

Table A2. United States judicial classification, six schemes. Loan counts and completion outcomes per scheme, Freddie loan-level panel. Baseline follows Ghent and Kudlyak [40] table 1: 21 judicial states, ambiguous set of Hawaii, Massachusetts, Maryland, Nebraska and Rhode Island held out, territories excluded. The full state-level classification with a statutory anchor per state ships as a processed data file. Censoring-aware delay statistics for these schemes are in Table 7.

| scheme | judicial loans | judicial ever-180-day | judicial completions | non-judicial loans | non-judicial ever-180-day | non-judicial completions |
|---|---:|---:|---:|---:|---:|---:|
| S0 baseline | 2,099,628 | 79,790 | 24,628 | 2,936,154 | 91,685 | 33,320 |
| S1 practice, Maryland judicial | 2,215,716 | 83,948 | 25,647 | 3,124,962 | 96,665 | 34,404 |
| S2 ambiguous to judicial | 2,404,524 | 88,928 | 26,731 | 2,936,154 | 91,685 | 33,320 |
| S3 ambiguous to non-judicial | 2,099,628 | 79,790 | 24,628 | 3,241,050 | 100,823 | 35,423 |
| S4 excluding COVID entries | 2,084,394 | 64,558 | 24,360 | 2,916,625 | 72,158 | 33,002 |
| S5 GFC-era entries only | 37,461 | 36,833 | 16,352 | 45,073 | 43,763 | 23,690 |

Table A3. Circuit Court possession orders granted and not granted, Ireland, 2016 to 2024, transcribed from Courts Service annual reports with page-level provenance. Not published is shown as n/p.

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

Table A5. Spain, foreclosure filings and mortgage evictions carried out, full annual series 2013 to 2025. Filings are CGPJ foreclosure cases filed; evictions are evictions carried out arising from mortgage foreclosure. Evictions per filing is a ratio of two same-year flows, not a cohort conversion rate.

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

Table A6. Stock-flow convention grid, pooled perimeter, full cells, 2024, retained from the first draft for comparability. Denominator convention across the four quarters, the four-quarter mean and the prior-year fourth quarter; England and Wales arrears stock including and excluding in-possession cases (United Kingdom basis); Irish numerator including voluntary surrender (like-for-like) and on-order only (scope sensitivity, not used). The like-for-like cells are the including-voluntary rows. The conduct-regulated version of this grid is Table A8.

| denominator | England and Wales scope | Ireland numerator | Ireland per 1,000 | England and Wales per 1,000 | ratio |
|---|---|---|---:|---:|---:|
| Q1 | including in-possession | including voluntary | 3.04 | 43.05 | 14.1 |
| Q1 | excluding in-possession | including voluntary | 3.04 | 44.46 | 14.6 |
| Q2 | including in-possession | including voluntary | 3.12 | 43.04 | 13.8 |
| Q2 | excluding in-possession | including voluntary | 3.12 | 44.56 | 14.3 |
| Q3 | including in-possession | including voluntary | 3.20 | 44.00 | 13.8 |
| Q3 | excluding in-possession | including voluntary | 3.20 | 45.63 | 14.3 |
| Q4 | including in-possession | including voluntary | 3.33 | 44.70 | 13.4 |
| Q4 | excluding in-possession | including voluntary | 3.33 | 46.52 | 14.0 |
| mean of four quarters | including in-possession | including voluntary | 3.17 | 43.69 | 13.8 |
| mean of four quarters | excluding in-possession | including voluntary | 3.17 | 45.28 | 14.3 |
| prior-year Q4 | including in-possession | including voluntary | 3.00 | 43.45 | 14.5 |
| prior-year Q4 | excluding in-possession | including voluntary | 3.00 | 44.68 | 14.9 |
| Q4 | including in-possession | on-order only | 1.62 | 44.70 | 27.6 |
| Q4 | excluding in-possession | on-order only | 1.62 | 46.52 | 28.7 |
| prior-year Q4 | excluding in-possession | on-order only | 1.46 | 44.68 | 30.7 |

Table A7. Central Bank of Ireland repossession-flow reconciliation, annual bounds. Reported is the published repossession flow; upper is the flow after reconstructing the residual that a suppression-type absent cell would absorb. Years with a zero gap are omitted. Headline years carry a bound of a single property.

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

Table A8. Stock-flow convention grid, conduct-regulated perimeter, like-for-like cells, 2024 and 2025. Section A of the return against the Irish primary-dwelling book. The like-for-like cells are those with the Irish numerator including voluntary surrender, matching the return's inclusion of voluntary possession.

| denominator | England and Wales scope | 2024 Ireland per 1,000 | 2024 England and Wales per 1,000 | 2024 ratio | 2025 ratio |
|---|---|---:|---:|---:|---:|
| Q1 | including in-possession | 3.27 | 25.29 | 7.74 | 8.62 |
| Q1 | excluding in-possession | 3.27 | 25.84 | 7.91 | 8.85 |
| Q2 | including in-possession | 3.33 | 25.23 | 7.57 | 8.32 |
| Q2 | excluding in-possession | 3.33 | 25.79 | 7.74 | 8.59 |
| Q3 | including in-possession | 3.39 | 25.78 | 7.61 | 8.34 |
| Q3 | excluding in-possession | 3.39 | 26.40 | 7.79 | 8.64 |
| Q4 | including in-possession | 3.49 | 26.04 | 7.45 | 7.68 |
| Q4 | excluding in-possession | 3.49 | 26.72 | 7.65 | 7.96 |
| mean of four quarters | including in-possession | 3.37 | 25.58 | 7.59 | 8.25 |
| mean of four quarters | excluding in-possession | 3.37 | 26.18 | 7.77 | 8.52 |
| prior-year Q4 | including in-possession | 3.24 | 25.78 | 7.96 | 8.69 |
| prior-year Q4 | excluding in-possession | 3.24 | 26.33 | 8.13 | 8.91 |

Table A9. The composition-null admissibility bound on the pooled perimeter, three-bin loose crosswalk, the companion to Table 6. Verdicts match the conduct-regulated perimeter year for year.

| year | observed ratio | admissible band | observed / upper bound | verdict |
|---|---:|---|---:|---|
| 2012 | 19.17 | 0.700 to 1.534 | 12.50 | null rejected |
| 2013 | 14.01 | 0.508 to 1.912 | 7.32 | null rejected |
| 2014 | 6.28 | 0.399 to 2.746 | 2.29 | null rejected |
| 2015 | 2.11 | 0.357 to 2.965 | 0.71 | null survives |
| 2016 | 1.20 | 0.453 to 2.449 | 0.49 | null survives |
| 2017 | 0.92 | 0.480 to 2.286 | 0.40 | null survives |
| 2018 | 2.00 | 0.514 to 2.335 | 0.86 | null survives |
| 2019 | 4.14 | 0.505 to 2.245 | 1.84 | null rejected |
| 2020 | 3.62 | 0.533 to 2.083 | 1.74 | null rejected |
| 2021 | 3.45 | 0.569 to 1.992 | 1.73 | null rejected |
| 2022 | 10.82 | 0.549 to 1.955 | 5.53 | null rejected |
| 2023 | 10.24 | 0.506 to 1.778 | 5.76 | null rejected |
| 2024 | 13.95 | 0.582 to 1.583 | 8.82 | null rejected |
| 2025 | 12.25 | 0.548 to 1.787 | 6.85 | null rejected |

Table A10. Matched-severity cells recomputed on each perimeter, 2024, the withdrawn construction retained as a description of relative book depth. These cells are a deterministic function of the two arrears distributions (Section 5.4) and carry no independent evidence.

| matched severity | England and Wales cut | conduct-regulated ratio | pooled ratio | outside-perimeter ratio |
|---|---|---:|---:|---:|
| more than 90 days | at least 1.5 per cent (loose) | 7.65 | 13.95 | 48.05 |
| more than 90 days | at least 2.5 per cent (tight) | 9.56 | 17.41 | 59.39 |
| more than 90 days | at least 5.0 per cent (grid-max) | 13.88 | 25.18 | 84.37 |
| more than 180 days | at least 2.5 per cent (loose) | 8.23 | 15.18 | 54.92 |
| more than 180 days | at least 5.0 per cent (tight) | 11.95 | 21.97 | 78.02 |
| more than 180 days | at least 7.5 per cent (grid-max) | 15.62 | 28.73 | 101.99 |
| more than 720 days | at least 10 per cent (only cut) | 12.59 | 23.98 | 98.36 |

Table A11. Spanish field translation mapping. Original field names as published by INE and CGPJ, with the English term used in this paper.

| original field | English term used here |
|---|---|
| ejecuciones hipotecarias presentadas | mortgage foreclosure cases filed |
| ejecuciones hipotecarias iniciadas (certificaciones registrales) | foreclosure initiations recorded by the property registrars |
| viviendas habituales de personas fisicas | habitual dwellings of natural persons |
| fincas | registered properties |
| lanzamientos practicados | evictions carried out |
| lanzamientos derivados de ejecucion hipotecaria | evictions arising from mortgage foreclosure |
| lanzamientos derivados de la Ley de Arrendamientos Urbanos | evictions arising from urban tenancy law |
| Tribunal Superior de Justicia (TSJ) | regional high court |

### Appendix B. Reproduction and archival

The analysis runs as eleven deterministic scripts with a fixed seed of zero, executed in order: FHFA table extraction with internal identities verified (01), Irish orders-granted transcription with page-level provenance (02), United States judicial classification under six schemes (03), the severity crosswalk with grid bounds (04), the Central Bank repossession-cell reconciliation (05), the named statistic (06), the first-draft attacks (07, retained so that the withdrawn severity construction can be reproduced and checked against the identity), the supporting funnel matrices and panels (08), the censoring-aware Kaplan-Meier United States delay signature (09, with the scheme-S1 classification fault corrected at this revision), the regulatory-perimeter crossing and the full year panel (10), and the composition-null admissibility bound (11). Machine-readable outputs are written to eleven JSON files, one per step, and the project results file is the single source of truth for every number reported above, including the appendix bounding exercises. The only stochastic elements are the seeded bootstraps on the United States statistics, drawn from a generator seeded at zero and consumed in a fixed scheme order; a second end-to-end run reproduced every results file byte-identically, checksummed.

The pipeline is Python with the numeric stack pinned in the workspace requirements file, and the environment version and the sha256 digests of every raw input are recorded in the project data manifest so that a run can be reproduced exactly; the manifest also carries the Spanish-to-English field mapping reproduced as Table A11. The code, the processed intermediate tables and the JSON outputs are archived in the project repository; the small licence-permitting inputs travel with it, while the bulk raw data are not redistributed but are recoverable from the manifest URLs and digests. Every source is open, with no registration, login or paywall, with one licence caveat: the Freddie Mac Single-Family Loan-Level Dataset may not be redistributed row by row under its terms of use, so the United States arm is reproduced by the reader's own licensed pull of that dataset against the origination-quarter and field list documented here and in the manifest, after which the pipeline reproduces every United States figure deterministically.

### Appendix C. Construction of the England and Wales arrears and possession series

So that the paper is self-contained and does not depend on the companion study [1] for its construction, the England and Wales arrears and possession series are read directly from the FCA and Bank of England Mortgage Lenders and Administrators Return, table 1.7, which reports the residential mortgage book on a United Kingdom basis for the reason set out in Section 3.1, in three sections: A regulated, B non-regulated and C the two together. Every series described below is read separately for each section, and A plus B reconciles to C exactly for items 5, 29 and 35 in all 77 quarters, with a maximum absolute difference of zero. The headline uses section A; the pooled comparison uses section C. The fields used are three. The first is the count of accounts in arrears by arrears-balance band, where the band is the arrears balance expressed as a percentage of the outstanding loan balance, published as 1.5 to under 2.5 per cent, 2.5 to under 5 per cent, 5 to under 7.5 per cent, 7.5 to under 10 per cent, and 10 per cent or more. The second is the count of properties taken into possession in the quarter, which includes voluntary possession and surrender, matching the Irish numerator scope. The third is the stock of properties in possession at quarter end.

The arrears-cases denominator is the published arrears-case count at the fourth-quarter stock: on the regulated book 144,309 accounts in 2024 and 132,424 in 2025, and on the pooled book 183,658 and 169,426. Note that the published count is item 5, which equals the sum of the severity bands INCLUDING the in-possession band, so the excluding-in-possession convention reconstructs the denominator from bands 21 to 25. Note also that those band counts are not published as counts: items 21 to 26 are percentages of the loan book, and the counts are reconstructed as percentage times the loan-book count, which is why the panel carries fractional values such as 59,404.19. The first draft described them as published counts. The matched-severity denominators in Section 5.4 restrict this sum to the bands at or above the crosswalk-selected edge and exclude the in-possession stock. The possession numerator is the four-quarter sum of new possessions in the calendar year: 3,758 in 2024 and 4,940 in 2025 on the regulated book, 8,209 and 9,418 on the pooled book. No definitional splice is required within the window used here, 2007Q1 to 2026Q1: the return arrears bands are on a single basis throughout, unlike the Central Bank of Ireland day-count buckets, whose two redefinitions are handled in Section 3.3. The band edges named here are exactly the edges the severity crosswalk of Section 4.3 maps to days past due, so the loose, tight and grid-maximum cuts reported in Section 5.4 correspond to taking the sum from the 1.5 per cent, 2.5 per cent and 5.0 per cent edges upward respectively at the 90-day match, and analogously for the deeper matches.
