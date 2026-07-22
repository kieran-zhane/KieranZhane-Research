# How Much of IFRS 9 Stage 2 Is a Bank Trait? Staging Persistence, Portfolio Composition and Supervisory Comparability in Europe's Public Bank Panel
Target journal: Journal of Financial Stability (ladder: Journal of Banking and Finance, Journal of Financial Intermediation)
Manuscript type: Full-length research article
Status: Draft for submission. All reported figures are produced by a deterministic seeded pipeline on open EBA transparency-exercise data and are frozen in the project results file.

Kieran Zhane
Independent Author
kieranzhane@gmail.com

## Abstract

IFRS 9 moves a loan to stage 2 when credit risk has increased significantly since origination, but the standard prescribes no indicators for that judgement. We ask how much of the cross-bank variation in the stage-2 share is a persistent property of the reporting bank rather than of its book. On 2,343 bank-quarters covering 142 banks over 22 contiguous quarters, 2020Q1 to 2025Q2, assembled from six European Banking Authority EU-wide transparency exercises, an unbalanced one-way variance decomposition with quarter effects attributes 0.865 of the variance to a persistent bank component, a between-bank standard deviation of 6.76 percentage points against a within-bank 2.67. A pre-specified confound attack removes 76.9 per cent of that persistent variance: portfolio composition and observed credit quality cut the share to 0.551 and the component to 3.25 points, and home-supervisor fixed effects take it to 0.475. We report the interval 0.475 to 0.865, not a point, because the portfolio controls are 90.6 per cent between-bank by variance. What survives is persistent out of time, with a split-half correlation of 0.591 across disjoint eleven-quarter halves against a randomisation null whose 95th percentile is 0.012, and roughly twice as persistent as objective deterioration on the same books, 0.613 against 0.282 to 0.392 under identical controls. It does not predict the bank's own four-quarter-ahead stage-3 formation (coefficient 0.0083, standard error 0.0180, minimum detectable effect 0.159 points against a 2.90 point level) and costs 0.006 of area under the curve, while the raw stage-2 share adds 0.029. Priced at 2025Q2 the surviving dispersion is EUR 357.5bn, 23.2 per cent of the stage-2 stock. This is unexplained persistent heterogeneity, an upper bound on discretion rather than evidence of it.

## 1 Introduction

The impairment model in IFRS 9 rests on a single classification decision. A financial asset sits in stage 1 and carries a twelve-month expected credit loss until credit risk has increased significantly since initial recognition, at which point it moves to stage 2 and carries a lifetime expected credit loss; it moves to stage 3 when it becomes credit-impaired. The standard defines the trigger in principle and declines to define it in practice. Supervisory guidance is explicit that IFRS 9 prescribes no list of significant-increase-in-credit-risk indicators and leaves the operational definition to the institution [1]. The consequence was anticipated before the standard was applied: the European Systemic Risk Board warned in 2017 that reliance on institution-specific models and institution-specific triggers would produce dispersion in provisioning practice that would be difficult for outsiders to distinguish from dispersion in underlying risk [2]. Supervisory monitoring since has repeatedly reported that expected-credit-loss outcomes vary across institutions in ways a principle-based standard permits, and that post-model adjustments add a further judgemental layer [3, 4].

Whether the observed dispersion in stage-2 shares reflects portfolios or practice is therefore an old question with a short list of credible answers, all of them built on supervisory microdata. Behn and Couaillier compare loans to the same borrower in the same quarter across banks in AnaCredit and show that banks with less capital headroom provision less and are less likely to move a loan to stage 2 ahead of default [5]. Novotny-Farkas, Oberson and Renner, working on the same public transparency-exercise universe this paper uses, document that banks with less regulatory capital were more reluctant to raise stage-2 allowances and may have avoided stage-2 transfers during 2020, and that post-model adjustments became near-universal in that year [6]. Both are determinants studies: they characterise the cross-bank axis by an observable, capital, and ask how staging responds to it.

This paper asks a different and prior question. Before asking what moves a bank's staging, one can ask how much of it is the bank at all. That is a variance question, not a determinants question, and it has not been asked of IFRS 9 staging on any data. The closest precedents run the decomposition on other objects. Döme and Kerbl take the same EBA transparency panel, regress risk weights on portfolio and destination risk, then add home-supervisor fixed effects, and find headquarters effects that are jointly overwhelming after rich controls [7]; Turk-Ariss uses the same panel to build harmonised-risk-weight counterfactuals [8]. Bischof and Rudolf decompose the variance of discretionary loan loss provisions in United States banks and attribute 18.75 per cent to manager fixed effects and 8.24 per cent to bank fixed effects [9]. Berg and Koziol decompose the variability of internal probability-of-default estimates for the same borrower across German banks and find a systematic bank component of about 5 per cent [10]. The design ancestor of all of these is the manager-style literature, in which a persistent individual effect survives firm and time controls and accounts for a material share of policy heterogeneity [11].

We transplant that decomposition to the IFRS 9 stage-2 share on a panel any reader can rebuild. The EBA EU-wide transparency exercises publish, bank by bank and reference date by reference date, the gross carrying amount and accumulated impairment of loans and advances at amortised cost split by stage, alongside exposure-class, sector and counterparty-country breakdowns of the loan book, non-performing and forborne exposures, past-due buckets and capital ratios. Six vintages downloaded openly from the EBA site give 2,343 bank-quarter observations on 142 banks over 22 contiguous quarters from 2020Q1 to 2025Q2, spanning the COVID shock, the reopening, the 2022 to 2023 rate shock, the March 2023 banking stress and the subsequent normalisation. Twenty-nine home supervisors are represented. At 2025Q2 the panel holds EUR 16,422,842m of loans and advances at amortised cost, of which EUR 1,544,083m sit in stage 2.

Four results follow, and the order in which we present them is deliberate.

First, and this is the result with no close neighbour, the stage-2 classification is a far stickier bank characteristic than objective deterioration measured on the same books. Applying the identical decomposition and the identical portfolio controls to measures that carry no classification judgement, the persistent bank share is 0.613 for the stage-2 share against 0.392 for the performing but past-due 30 to 90 day share, 0.314 for the non-performing ratio and 0.282 for the stage-3 share. The two constructions that are pure model output, stage-1 and stage-2 coverage, are the most persistent of all at 0.720 and 0.703. Because the same coarse controls are applied to the benchmark measures, this comparison is not vulnerable to the obvious objection that the controls are too coarse. The honest counterpoint travels with it: relative to their own means, the objective measures are more dispersed across banks, with a between-bank standard deviation over mean of 0.52 to 0.55 against 0.405 for the stage-2 share. Staging is not more dispersed; it is more persistent.

Second, the persistent component validates out of time. Splitting the panel at 2022Q4 and correlating a bank's residual staging position in the first eleven quarters with its position in the disjoint last eleven gives r = 0.918 before the attack and r = 0.591 after it, against a randomisation null that shuffles bank labels within quarters and yields a median style share of 0.000 and a 95th percentile of 0.012 over 500 draws. Persistence, not level, is the identifying fact, and it is what licenses the word style rather than the word noise.

Third, the headline magnitude is a bound, not a point, and we publish it as such. Quarter effects alone leave a style share of 0.865; the two pre-specified confounds cut it to 0.551; home-supervisor fixed effects cut it to 0.475. The reason the interval cannot be closed on public data is measurable and we measure it: the portfolio controls have a mean between-bank variance share of 0.906, so partialling them out removes much of what a bank fixed effect would remove even where the causal content is staging policy. The 0.475 row also answers the nearest methodological neighbour directly. Döme and Kerbl showed that on this same dataset home-country effects survive rich risk controls and are jointly dominant [7]; a persistent staging component of 0.475 after home-supervisor absorption means the phenomenon documented here is not national supervisory practice relabelled.

Fourth, the surviving component carries no information about the bank's own subsequent credit-impairment formation. Estimated on the first eleven quarters and scored on the last, it does not predict the four-quarter-ahead change in the bank's stage-3 share, with a coefficient of 0.0083, a standard error of 0.0180 and a minimum detectable effect of 0.159 percentage points against a mean stage-3 share of 2.90 points, and adding it to a portfolio-and-quality classifier lowers cross-validated area under the curve by 0.006 at the primary threshold and at every alternative threshold tested. The raw stage-2 share does help, by 0.029, which matters for how the claim is worded: the informative part of the stage-2 share is the portfolio and quality information it embeds, not the bank's idiosyncratic staging position.

Three contributions follow. The first is measurement: a variance decomposition of IFRS 9 staging with an internal discretion-free benchmark and an out-of-time validation, reported as an interval with the identification limit quantified rather than asserted. The second is supervisory: priced on the 105 banks reporting at 2025Q2, equalising the surviving residual staging position at its median would move EUR 188,724m out of stage 2 and EUR 168,825m into it, a gross reallocation of EUR 357,549m, 23.2 per cent of the stage-2 stock, which is the comparability magnitude in the register the Basel Committee's risk-weighted-asset work established. The third is replicability: the credible staging literature runs on credit registers that outside researchers cannot access, and the supervisory benchmarking exercises are not reproducible either, whereas this panel is built from published CSVs with recorded byte counts and checksums, in the tradition of public-disclosure dispersion work in this journal [12].

We are careful about what the paper does not claim. It does not claim discretion. Discretion is earned by comparing the same borrower across banks, and this design conditions only on aggregate exposure-class, sector and country mixes at the bank level. Persistent unobserved portfolio risk that the published templates do not capture would load on the same residual. The surviving component is therefore an upper bound on discretion and the object measured is unexplained persistent heterogeneity. Nor do we claim to contradict the capital-management channel: the transparency exercise publishes no bank-level supervisory review and evaluation process requirement, so the available CET1 ratio is a level and not a headroom, and our null on the capital interaction is a statement about what this data cannot test.

## 2 Related work and position

### 2.1 IFRS 9 staging on supervisory microdata

The identified evidence on staging behaviour is built on loan-level supervisory data. Behn and Couaillier use around 30 million quarterly loan observations from AnaCredit, comparing IFRS 9 and national-GAAP loans through the 2020 and 2022 shocks, with firm by quarter fixed effects so that cross-bank differences are identified on the same borrower in the same quarter [5]. They establish that expected-credit-loss provisions are higher before default under IFRS 9 than under national GAAP but that the bulk of provisioning still occurs at or just after default; that a large share of loans remains in stage 1 shortly before default; and that banks with less capital headroom provision less for the same borrower, are less likely to move a loan to stage 2 ahead of default, and attach lower provisions conditional on stage. Their own summary of the standard is that it permits considerable heterogeneity in accounting practices across banks. They do not decompose the variance of the stage-2 share, do not estimate a persistent bank component, do not validate persistence out of time, and do not test whether staging predicts a bank's own future stage-3 formation; their cross-bank axis is capital headroom, not a bank effect.

Novotny-Farkas, Oberson and Renner are the closest neighbour on data [6]. Their sample is documented in the IASB staff literature review as 122 banks from 27 countries, all covered by the EBA transparency exercise, from 2018Q4 to 2022Q2 [13], which is the same public panel used here over a window almost entirely inside ours. They find that banks with lower regulatory capital were more reluctant to increase the allowance on stage-2 loans and may have avoided stage-2 transfers, that banks with less capital understated allowances more during 2020 despite greater COVID exposure, that benchmarking allowances against stress-test results reveals the largest shortfall on stage-3 assets, and that 91 per cent of sample banks used post-model adjustments in 2020 against 25 per cent in 2019, averaging 15 per cent of the total allowance. Their design is a levels and determinants design keyed on capital, exposure and a stress-test benchmark. A companion working paper by the same authors extends the analysis across the credit cycle and contrasts the standard's forward-looking design with backward-looking implementation [14]. Neither, on the evidence available at the time of writing, estimates a persistent bank component of the stage-2 share, runs an out-of-time split-half persistence test, or benchmarks staging persistence against objective deterioration on the same books. We flag their work as the paper this one must be read alongside, and we do not claim to be the first academic use of the transparency exercise for IFRS 9 staging.

Bischof, Haselmann, Kohl and Schlueter provide the sharpest existing evidence that the input to staging is bank-discretionary [15]. On German supervisory loan-level data covering 81 IFRS-applying banks and 470 local-GAAP banks over 2015 to 2018, identified on borrowers with at least one adopter and one non-adopter lender, they find that IFRS 9 adopters assign better internal ratings to the same borrowers around the investment-grade cut-off and cut lending to borrowers most at risk of falling below it. That mechanism is what a discretionary reading of our residual would require, and their design earns the reading in a way ours cannot. Buchetti, Perdichizzi and Santoni, also on AnaCredit, show that provisions rise on stage downgrades and fall on upgrades, that lending contracts immediately on downgrade but recovers only cautiously on upgrade, and describe stage 2 as an advance risk indicator [16]. Our result does not contradict them once stated precisely: the raw stage-2 share adds 0.029 of cross-validated area under the curve in our own predictive test, and it is only the component orthogonal to portfolio and observed quality that adds nothing.

### 2.2 Comparability of model-based measurement

The question of whether dispersion in bank-reported model outputs is risk or practice predates IFRS 9. Le Leslé and Avramova catalogued the drivers of risk-weighted-asset dispersion across jurisdictions and the candidate remedies [17]; the Basel Committee's Regulatory Consistency Assessment Programme combined a top-down analysis with a hypothetical-portfolio exercise on common obligors and established that material differences in capital ratios arise from factors other than portfolio risk, setting out the disclosure, supervisory and floor-based policy responses that became the output floor [18]. Behn, Haselmann and Vig show on German loan-level data that banks systematically underreport risk under internal models, more so where the gain from underreporting is larger [19]. Plosser and Santos show that within loan syndicates banks with less capital report lower risk estimates for the same credit, that the sensitivity survives bank fixed effects, and that low-capital banks' estimates carry less price-relevant information [20]. Begley, Purnanandam and Zheng document rising trading-book value-at-risk violations after equity capital falls [21]. Firestone and Rezende, using syndicated loans held in common by nine large United States banks, find large dispersion in probability of default and loss given default assigned to identical loans, with many banks' loss-given-default estimates differing systematically [22]. Stepankova and Teply, on 4.9 million probability-of-default estimates from 28 global banks between 2016 and mid-2020, find that a considerable part of the cross-bank variance is systematic rather than noise and that COVID-19 amplified it [23].

Two of these run on our exact dataset. Döme and Kerbl build a bank by asset-class by destination-country panel from six transparency-exercise reference periods between 2013 and 2016, regress risk weights on portfolio and destination risk indicators, then add home-supervisor fixed effects to separate intended from unintended heterogeneity; their first-stage R-squared climbs from 46 to 57 per cent as controls and destination effects are added, headquarters effects are jointly overwhelming, and headquarters dummies alone deliver 32 per cent of the variance [7]. Their concluding remark signposts the extension this paper takes up: with the transition to IFRS 9, internal credit-risk models also determine provisions, so comparability of model outcomes becomes more relevant still. Turk-Ariss uses the same panel to document risk-weight heterogeneity by asset class and counterparty country and to construct harmonised-risk-weight capital ratios [8]. Ferri and Pesic demonstrate on 239 European banks' Pillar 3 disclosures that a public-data dispersion design can identify regulatory arbitrage through risk weights once the denominator is chosen carefully [12], which is both a template for defending public-data measurement work and the precedent that this journal publishes the genre.

### 2.3 Style as a variance component, and the calibration problem

The construct we estimate descends from Bertrand and Schoar, who match managers to firms, fit manager fixed effects that survive firm and time controls, and show that a substantial share of policy heterogeneity is attributable to persistent individual style [11]. Bischof and Rudolf bring the design into bank provisioning: on 13,906 manager-year observations covering 2,201 managers and 174 United States banks from 1993 to 2021, identified through manager mobility with a Shapley decomposition of variance, manager fixed effects explain about 18.75 per cent of the variation in discretionary loan loss provisions against 8.24 per cent for bank fixed effects, and manager style correlates with weaker mapping of the allowance into future charge-offs [9]. Berg and Koziol decompose the variability of probability-of-default estimates for the same borrower across 40 German banks and roughly 17,000 corporate borrowers and find that bank-specific factors explain only about 5 per cent of the variation, with the remainder idiosyncratic [10].

These two numbers, 8 per cent and 5 per cent, are the calibration threat to our 0.475 to 0.865 interval and we address it directly rather than in a footnote. Three differences account for the gap and none of them is favourable to a naive comparison. Our outcome is a classification share of a portfolio, not a residual from a first-stage non-discretionary provisioning model; a share of a book is mechanically far more persistent than an accrual residual, which is precisely why our discretion-free benchmark in Section 5.6 is the load-bearing comparison rather than the level of the style share itself. Our conditioning set is aggregate portfolio mix, whereas Berg and Koziol condition on the identical borrower; a bank component estimated on aggregate conditioning is an upper bound on what borrower-level conditioning would leave, and we say so wherever the number appears. And our setting is a cross-jurisdiction European panel of consolidated groups under a principle-based standard, not a single national credit register. What we cannot do, because no manager-mobility data exists in the transparency exercise, is split the persistent bank component into manager style and institutional style, which is the split Bischof and Rudolf identify and the main thing their design has that ours does not.

### 2.4 Comparability, predictive ability and the accounting frame

On the accounting side, Fontes, Panaretou and Shakespeare find that IFRS 9 adoption is associated with a decrease in accounting comparability among banks and that the expected-credit-loss model is the primary driver, while classification, measurement and hedge accounting push the other way [24]. Lejard, Paget-Blanc and Casta document that the dispersion of coverage ratios rose after adoption, that heterogeneity of provisioning practice increased, and that the association between allowances and one-year-ahead charge-offs was not improved [25]. Both findings are prior art for two of our results and we present ours as sharper versions rather than as new claims: our coverage work is a decomposition into portfolio, quality and residual rather than a raw dispersion statistic, and our predictive test is a class-conditional out-of-time evaluation of an orthogonalised component rather than a contemporaneous association. Gebhardt and Novotny-Farkas examine whether the incurred-loss approach improved cross-country comparability and predictive ability of allowances in the European Union and find that differences persisted precisely where supervisors were reluctant to enforce [26]; that paper is the direct ancestor of both our home-supervisor specification and our predictive-ability test, and running both without citing it would be careless. Beatty and Liao's survey is the necessary framing for any claim about discretion in bank provisioning, and it is also the source a sceptical reader should use to note that our residual is not an established discretion measure [27]. Kund and Rugilo examine whether IFRS 9 increases banks' resilience using stress-test-based projections [28], a complementary object to the reported actuals used here. The official record is the policy anchor: the ESRB's 2017 statement of the dispersion hypothesis [2], the EBA's 2023 monitoring report attributing part of the observed cross-institution variability in expected credit loss on high-default portfolios to the variety of practices a principle-based standard permits [3], the ECB's 2024 quantification of overlay usage on 53 significant institutions [4], and the IMF's 2026 supervisory technical note recording that the standard prescribes no significant-increase indicators [1].

### 2.5 The delta

Stated narrowly, so that it survives contact with the literature above: no study, on public or supervisory data, has estimated how much of the cross-bank variance in the IFRS 9 stage-2 share is a persistent bank component, validated that component out of time against a randomisation null, benchmarked it against objective deterioration measured on the same books under identical controls, and reported it as a bound whose width is set by a measured property of the controls. Behn and Couaillier and Novotny-Farkas and co-authors characterise cross-bank differences by capital [5, 6]. Döme and Kerbl and Turk-Ariss run the portfolio-versus-practice decomposition on this panel for risk weights [7, 8]. Bischof and Rudolf, Berg and Koziol, and Firestone and Rezende run variance decompositions on provisions and rating inputs in other settings [9, 10, 22]. The specific object is unoccupied, but it sits in the intersection of four occupied literatures rather than in open ground, and we write it as an intersection paper.

## 3 Data

### 3.1 The EBA EU-wide transparency exercise

The EBA publishes, alongside or between stress-test exercises, a bank-by-bank disclosure of supervisory reporting for a large sample of European banks. Each exercise is released as a set of flat CSV files organised by template family, with a supervisory data dictionary and a metadata workbook that includes the list of institutions and an official cross-exercise concordance of institution identifiers. Four files carry the bulk of the content: credit risk (tr_cre), market risk (tr_mrk), sovereign exposures (tr_sov) and other (tr_oth). Each row identifies an institution by legal entity identifier, a reference date, an item code, and the axes relevant to that item.

We downloaded six vintages openly from eba.europa.eu on 20 July 2026, with no registration or authentication of any kind: the 2020 autumn exercise and the 2021, 2022, 2023, 2024 and 2025 exercises, approximately 782 MB in total. Byte counts, sha256 digests and source URLs are recorded in the project data manifest. Raw file sizes and retained row counts by vintage are given in Table 1.

Table 1. Vintages, reference dates and retained rows.

| vintage | reference dates | tr_oth rows raw | tr_oth rows kept | tr_cre rows raw | tr_cre rows kept | banks | home supervisors |
|---|---|---:|---:|---:|---:|---:|---:|
| TE2020 autumn | 2020-03, 2020-06 | 53,526 | 6,225 | 396,232 | 80,668 | 136 | 28 |
| TE2021 | 2020-09 to 2021-06 | 95,307 | 10,902 | 802,844 | 148,028 | 121 | 26 |
| TE2022 | 2021-09 to 2022-06 | 95,914 | 10,918 | 683,340 | 144,728 | 123 | 27 |
| TE2023 | 2022-09 to 2023-06 | 100,223 | 11,372 | 610,325 | 133,429 | 124 | 27 |
| TE2024 | 2023-09 to 2024-06 | 99,324 | 11,226 | 606,922 | 132,314 | 124 | 27 |
| TE2025 | 2024-09 to 2025-06 | 91,277 | 10,908 | 648,951 | 146,872 | 120 | 26 |

The six vintages tile the calendar with no overlapping reference date. Every reference date appears in exactly one exercise, 22 dates in total, so there is no restatement to reconcile and no de-duplication rule is required. It also means no restatement comparison is possible, which constrains the redefinition test reported in Section 5.14.

### 3.2 Panel construction

The unit of analysis is the bank by reference date. The stage panel comes from the financial-assets template in tr_oth, using the five-digit item suffixes for gross carrying amount and accumulated impairment on loans and advances at amortised cost by stage. The stage-2 share is

$$ s_{it} = \frac{G^{(2)}_{it}}{G^{(1)}_{it} + G^{(2)}_{it} + G^{(3)}_{it}} $$

where $G^{(k)}_{it}$ is the gross carrying amount of loans and advances at amortised cost in stage $k$ for bank $i$ at reference date $t$. Rows require a strictly positive stage total. All 2,343 surviving rows have a stage-2 share inside the unit interval, so no observation is trimmed for the headline statistic.

Portfolio and quality controls come from tr_cre: loans and advances by exposure class, loans to non-financial corporations by NACE sector, original exposure by counterparty country and exposure class with the standardised versus internal-ratings-based split, non-performing and forborne exposures, past-due buckets, and impairment on loans and advances. Capital comes from the transitional CET1 ratio in tr_oth. Legal entity identifiers link vintages directly, and the metadata workbook publishes an official cross-exercise concordance back to 2015; observed retention across vintage steps runs from 84.6 to 96.8 per cent.

The resulting analysis panel has 2,343 bank-quarter observations on 142 banks over 22 contiguous quarters, 2020Q1 to 2025Q2, with 29 home supervisors. Coverage per quarter ranges from 99 to 120 banks with a median of 105.5. Depth is uneven: 114 banks contribute at least eight quarters, 93 at least sixteen, and 79 all twenty-two. Variance components are estimated on banks with at least four quarters, which is 126 of 142 banks and 2,311 of 2,343 rows. At 2025Q2 the panel holds EUR 16,422,842m of loans and advances at amortised cost, of which EUR 1,544,083m are in stage 2 and EUR 348,343m in stage 3, with a median bank stage-3 share of 2.05 per cent.

Regime windows were fixed before estimation in the project configuration and are not published by the EBA: COVID (2020Q1 to 2021Q2, 651 observations), reopening (2021Q3 to 2022Q1, 306), rate shock (2022Q2 to 2023Q1, 436), 2023 banking stress (2023Q2 to 2023Q4, 321) and post (2024Q1 to 2025Q2, 629).

Coverage of the constructed variables is high. The stage-2 share and the core-lending weight are non-missing on every row; the non-performing ratio, the 30 to 90 day past-due share and the forborne share are complete; the transitional CET1 ratio is present on 99.8 per cent of rows; the construction sector share is present on 99.5 per cent; the internal-ratings-based share is present on 88.5 per cent; the least complete counterparty-country weight used is present on 86.1 per cent. Missing controls are median-imputed with an explicit missingness indicator entered in the design, so no bank is silently dropped.

### 3.3 Scope limits recorded at the identification gate

The identification gate run on the downloaded data before any estimation returned a pass with one recorded design narrowing, and four scope limits are carried into this paper unchanged.

First, and this is the narrowing, no counterparty-country by stage split exists in any vintage: zero rows across all six files. The full stage split by exposure class exists in the 2025 exercise only, which yields 3,865 bank by period by exposure-class rows over 108 banks, four reference dates and ten exposure classes. A non-performing of-which-stage-3 split by exposure class does exist in every vintage, 22,890 rows in total. The consequence is that dispersion conditional on portfolio cannot be estimated within country by sector by asset-class cells as originally worded. It is estimated instead on bank-level stage shares with portfolio-mix controls built from the non-stage tr_cre axes, with the 2025 within-class cross-section serving as a validation layer.

Second, two measurement scopes are mixed and the gap is measured rather than assumed. The stage panel is amortised cost only; the tr_cre controls cover loans and advances at amortised cost and at fair value. The ratio of the two totals has a median of 0.9948 and a fifth percentile of 0.7096, so the mix controls are proxies for the amortised-cost book rather than identities, and a bank with a large fair-value loan book is measured with more error.

Third, only stocks are observable. There is no stage-flow reporting, so what the design specification called stage-2 inflow is measured as a change in a stock, and any within-quarter round trip is invisible.

Fourth, United Kingdom banks leave the exercise after the 2020 autumn vintage: six banks with a GB home supervisor at the 2020Q1 and 2020Q2 reference dates and none thereafter. The United Kingdom therefore cannot be a panel arm in this design.

### 3.4 Descriptive dispersion

The stage-2 share is widely dispersed at every reference date and the dispersion narrows only slowly. Pooled across 2,343 observations the mean is 9.50 per cent with a standard deviation of 7.23 percentage points. Quarter by quarter, the median ratio of the ninetieth to the tenth percentile is 5.18. At 2020Q1 the cross-section runs from 2.73 per cent at the tenth percentile through a median of 7.05 per cent to 14.70 per cent at the ninetieth, an interquartile range of 5.30 points on 117 banks. At 2020Q4 the corresponding figures are 3.37, 9.36 and 17.15 per cent with an interquartile range of 8.72 points on 103 banks. At 2025Q2, on 105 banks, they are 2.39, 7.87 and 14.16 per cent with an interquartile range of 5.75 points. The five-year picture is of a stable median with a slowly compressing spread, which is the raw material the decomposition works on.

Persistence is visible before any model is fitted. Among the 84 banks reporting at both 2020Q4 and 2025Q2, the rank correlation of the stage-2 share across four and a half years is 0.563.

## 4 Method

### 4.1 The statistic, named before the attack

The abstract-carrying statistic was fixed in the estimation script before any control was added: the staging-style share of variance, defined as the fraction of the cross-bank variance in the IFRS 9 stage-2 share of loans and advances at amortised cost that is a persistent bank-level component once common quarter effects are removed. It is estimated by an unbalanced one-way analysis-of-variance decomposition that charges the first-stage design's degrees of freedom against the within-bank residual, cross-checked by an out-of-time split-half validation and by a randomisation null, and then attacked with pre-specified confounds. The order matters: naming and attacking the statistic before defending it is what stops the specification search that a variance decomposition otherwise invites.

### 4.2 Two-stage estimation

The first stage removes common time variation and, in the attacked specifications, the confounds. For bank $i$ at reference date $t$,

$$ s_{it} = \alpha + \gamma_t + x_{it}'\beta + e_{it} $$

where $\gamma_t$ are reference-date effects and $x_{it}$ is the control vector for the specification at hand. The equation is fitted by pooled ordinary least squares on the whole panel. Let $k$ denote the rank of the first-stage design matrix and $\hat e_{it}$ the residuals.

The second stage treats the residual as a one-way random-effects structure,

$$ \hat e_{it} = \mu_i + \varepsilon_{it}, \qquad \mathrm{Var}(\mu_i) = \sigma^2_\mu, \qquad \mathrm{Var}(\varepsilon_{it}) = \sigma^2_\varepsilon $$

with $\mu_i$ the persistent bank component and $\varepsilon_{it}$ the transitory within-bank component. Writing $T_i$ for the number of quarters bank $i$ contributes, $n$ for the number of banks with at least four quarters, $N = \sum_i T_i$ for the retained observations, $\bar e_{i\cdot}$ for a bank mean and $\bar e_{\cdot\cdot}$ for the grand mean, the between and within sums of squares are

$$ SS_B = \sum_{i=1}^{n} T_i \left( \bar e_{i\cdot} - \bar e_{\cdot\cdot} \right)^2, \qquad SS_W = \sum_{i=1}^{n} \sum_{t \in \mathcal{T}_i} \left( \hat e_{it} - \bar e_{i\cdot} \right)^2 . $$

The degrees-of-freedom correction is the point of the estimator and is stated explicitly. The within variance is

$$ \hat\sigma^2_\varepsilon = \frac{SS_W}{N - n - (k - 1)} $$

so that every parameter fitted in the first stage is charged against the within-bank residual and cannot inflate the estimated persistent component. In the baseline specification this gives $N - n - (k-1) = 2311 - 126 - 21 = 2164$ within degrees of freedom; under the full attack the first-stage rank rises to 82 and the within degrees of freedom fall to 2,104. The unbalanced-design constant is

$$ T_0 = \frac{1}{n-1}\left( N - \frac{\sum_i T_i^2}{N} \right) $$

which equals 18.33 in the baseline, and the persistent variance is recovered as

$$ \hat\sigma^2_\mu = \max\left\{ \frac{SS_B / (n-1) - \hat\sigma^2_\varepsilon}{T_0},\; 0 \right\} . $$

The reported statistic is the style share

$$ \lambda = \frac{\hat\sigma^2_\mu}{\hat\sigma^2_\mu + \hat\sigma^2_\varepsilon} $$

and the bank-level style effect is the residual bank mean $\hat\mu_i = \bar e_{i\cdot}$. Inference on the null of no persistent bank component uses

$$ F = \frac{SS_B / (n-1)}{\hat\sigma^2_\varepsilon} \sim F\big(n-1,\; N - n - (k-1)\big) $$

under the null. Three properties of this estimator matter for reading the results. It is noise-corrected, so it is not the R-squared of a bank-dummy regression and does not mechanically approach one as $T_i$ falls. It errs towards a smaller persistent component whenever the first stage is rich, by construction. And $\hat\sigma^2_\mu$ is truncated at zero, so the randomisation null in Section 4.4 is bounded below by zero and its median of exactly zero is the expected behaviour of the estimator under no bank effect, not a coincidence.

### 4.3 Out-of-time split-half validation

A persistent component estimated and evaluated on the same observations is vulnerable to the objection that it is an in-sample artefact. We therefore split the 22 quarters at 2022Q4 into two disjoint eleven-quarter halves, compute the residual bank mean separately in each half for the 106 banks with at least three quarters in both, and correlate them. Pearson and Spearman correlations are reported, together with the out-of-sample variance share $r^2$. Nothing in the second half informs the first-half estimate, so the correlation is a genuine out-of-time validation of persistence rather than of level.

### 4.4 Randomisation null and cluster bootstrap

The randomisation null permutes bank labels within each reference date and re-estimates the style share, 500 times. This preserves the quarter composition of the panel and the marginal distribution of residuals exactly, while destroying any persistent bank position. It is the appropriate null because the estimator is truncated at zero and the F distribution assumes normality that residualised shares need not satisfy.

A bank-cluster bootstrap resamples banks with replacement, 1,000 times, re-running the whole two-stage estimation on each resample. It is reported as a composition sensitivity rather than as an unbiased interval, for a reason that is specific to this design and is stated wherever the interval appears: resampling banks with replacement shrinks the number of distinct portfolios in the sample, which lets near-time-invariant portfolio controls absorb more style, so the bootstrap distribution sits below the full-sample point estimate by construction. The F test and the randomisation null carry the inference on the null of no persistent bank component.

### 4.5 The pre-specified confound attack

Two confounds were specified before estimation.

Confound one is portfolio. The persistent bank effect may simply be a persistent portfolio. Two channels are separated. The mechanical denominator channel is that the stage-2 share is computed on all loans and advances, which include central-bank, general-government, credit-institution and other-financial exposures that are almost always stage 1, so a bank whose book is 40 per cent such exposures has a mechanically lower stage-2 share whatever its staging policy; this is controlled by the dilutive-counterparty weight alone in specification S1a. The composition channel covers exposure-class mix, including the small and medium enterprise, commercial real estate, residential real estate and consumer legs; NACE sector mix of the corporate book with a Herfindahl concentration index; counterparty-country mix with a concentration index and a top-country share; the standardised versus internal-ratings-based mix; and size measured by log assets. Together these are 48 controls in S1b.

Confound two is credit quality. The dispersion may be information rather than style, since a bank with a genuinely deteriorating book should carry more stage 2. The controls are the objective, non-stage measures that the same templates publish: the non-performing ratio, the performing but past-due 30 to 90 day share, which is the observable counterpart of the IFRS 9 thirty-day rebuttable presumption measured outside the stage classification, the forborne share, non-performing coverage, and the stage-3 composition of the non-performing book. These are five controls in S2.

The specification ladder is S0 quarter effects only; S1a adding the dilution control; S1b adding full portfolio composition; S2 adding credit quality only; S3 adding both, which is the attack; and S4 adding home-supervisor fixed effects on top of the attack. S4 is a diagnostic rather than the preferred specification, because a home-supervisor effect absorbs both national supervisory practice and any genuine national portfolio commonality, and because the persistent component is defined at bank level.

We also report an identification diagnostic that is essential to reading the ladder: for each control, the share of its own variance that is between banks rather than within. A control that is nearly bank-invariant will absorb style whenever style is correlated with a stable portfolio, whatever the true causal content.

### 4.6 The discretion-free benchmark

The obvious objection to any residual-based claim is that the controls are too coarse. We answer it by applying the identical decomposition, the identical panel and the identical portfolio controls to measures of the same loan books that carry no classification judgement: the performing but past-due 30 to 90 day share, which is a day count; the non-performing ratio, which follows the regulatory definition; the stage-3 share, which is credit-impaired status; and the total, stage-1 and stage-2 coverage ratios, which are model output. If coarse controls mechanically generate a large persistent component, they should do so for the day-count and regulatory measures too. Each measure is trimmed at its own 0.1 and 99.9 percentiles so that a single reporting artefact in a ratio with a small denominator cannot drive the comparison; the stage-2 row therefore runs on 2,340 of 2,343 observations.

### 4.7 Predictive audit and class-conditional discipline

The informational content test estimates style on the first eleven quarters only and scores it on the last eleven, so nothing looks ahead. The outcome is the change in the bank's stage-3 share over the following four quarters. The regressors are the persistent staging component estimated in the first half and the within-bank deviation from it, with reference-date effects and the credit-quality controls included and standard errors clustered by bank. Because stage-3 formation is a minority outcome, the primary evaluation is class-conditional: the event is a rise in the stage-3 share of more than 0.5 percentage points over four quarters, and discrimination is measured by area under the receiver operating characteristic curve under five-fold cross-validation with folds split by bank so that no bank appears in both training and evaluation. Alternative event thresholds are reported. Every null claim in this paper is accompanied by a minimum detectable effect at 80 per cent power and 5 per cent size, expressed per standard deviation of the regressor and in percentage points of the outcome.

The whole pipeline is deterministic with a fixed seed. The only stochastic elements are the bank-cluster bootstrap, the randomisation null and the cross-validation folds, all drawn from a seeded generator or a deterministic splitter, and the pipeline reproduced identical figures on a second run.

## 5 Results

### 5.1 The headline before the attack

Quarter effects explain almost nothing about the stage-2 share: the reference-date dummies deliver a first-stage R-squared of 0.0038. What is left is almost entirely a bank trait. On 126 banks and 2,311 observations, the persistent bank component has a standard deviation of 6.76 percentage points against a within-bank transitory standard deviation of 2.67 points, giving a style share of 0.865 with F(125, 2164) = 118.7.

The out-of-time validation is strong at this stage. Splitting at 2022Q4, a bank's residual staging position in the first eleven quarters correlates with its position in the disjoint last eleven at r = 0.918, Spearman 0.759, on 106 banks, an out-of-sample variance share of 0.842 and an identity-map R-squared of 0.833. The bank-cluster bootstrap on this specification gives a median of 0.858 with a 2.5 to 97.5 percentile range of 0.714 to 0.926.

The implied dispersion of bank effects is large. Across the 126 banks, the estimated style effect runs from minus 6.93 percentage points at the tenth percentile through minus 1.07 at the median to plus 5.47 at the ninetieth, a spread of 12.40 points and a standard deviation of 8.33 points, against a pooled mean stage-2 share of 9.50 points. Taken at face value this would say that the classification is almost entirely institutional. It should not be taken at face value, which is what the attack is for.

### 5.2 The specification ladder and the attack outcome

Table 2 reports the full ladder. Each row is the same two-stage estimation with a different first stage.

Table 2. Specification ladder for the staging-style share of variance. Sigma values are standard deviations in percentage points of the stage-2 share. Split-half r is the out-of-time Pearson correlation of first-half and second-half residual bank means on 106 banks.

| spec | controls | first-stage R2 | sigma_mu | sigma_eps | style share | F | split-half r |
|---|---:|---:|---:|---:|---:|---:|---:|
| S0 quarter effects only | 0 | 0.0038 | 6.76 pp | 2.67 pp | 0.8652 | 118.7 | 0.918 |
| S1a + mechanical denominator dilution | 1 | 0.0040 | 6.76 pp | 2.67 pp | 0.8651 | 118.6 | 0.917 |
| S1b + full portfolio composition | 48 | 0.5252 | 3.90 pp | 3.10 pp | 0.6129 | 30.0 | 0.655 |
| S2 + observed credit quality only | 5 | 0.0958 | 6.45 pp | 2.51 pp | 0.8680 | 121.5 | 0.931 |
| S3 + both confounds (the attack) | 53 | 0.6362 | 3.25 pp | 2.93 pp | 0.5514 | 23.5 | 0.591 |
| S4 + home-supervisor fixed effects | 53 | 0.7054 | 2.72 pp | 2.87 pp | 0.4747 | 17.6 | 0.458 |

The attack outcome is weakened, not overturned, and the weakening is severe. The two confounds together remove 76.9 per cent of the persistent between-bank variance in the stage-2 share. The style share falls from 0.865 to 0.551 and the persistent standard deviation from 6.76 to 3.25 percentage points. Three quarters of what the unconditional decomposition attributed to the bank is attributable instead to the bank's published portfolio and observed credit quality. Any reading of this paper that quotes 0.865 without that sentence attached is a misreading.

What survives is nonetheless nowhere near chance. The F statistic against no bank effect is 23.5 on 125 and 2,104 degrees of freedom, with a p-value of order $10^{-312}$. The randomisation null that shuffles bank labels within each quarter, preserving quarter composition and the residual marginal distribution, produces a style share with a median of 0.000 and a 95th percentile of 0.012 over 500 draws, with a maximum of 0.022, against an observed 0.551. On the unattacked specification the corresponding null has a 95th percentile of 0.014 and a maximum of 0.036. The out-of-time correlation of 0.591 on the attacked residual, with p of order $10^{-11}$ and a Spearman of 0.517, is the substantive validation: a bank's residual staging position in 2020Q1 to 2022Q3 predicts its residual staging position in 2022Q4 to 2025Q2, on data that played no part in estimating it.

The bank-cluster bootstrap on the attacked specification gives a median of 0.434 with a 2.5 to 97.5 percentile range of 0.235 to 0.575. As set out in Section 4.4 this sits below the point estimate by construction and is reported as a composition sensitivity.

### 5.3 Why the headline is an interval

The identification diagnostic explains why the ladder cannot be collapsed to a point. The portfolio controls have a mean between-bank variance share of 0.906 and a median of 0.944, against 0.870 for the stage-2 share itself. That is, a bank's exposure-class, sector and country mix barely moves within the bank over five years. Individual controls are extreme: the general-government weight is 0.980 between-bank, the real-estate sector share 0.985, the country weights between 0.889 and 0.999, log assets 0.990. Partialling out a near-time-invariant regressor removes much of what a bank fixed effect would remove, whether or not its causal content is portfolio. The quality controls are less absorptive, at a mean of 0.716, with the non-performing ratio at 0.573 and the 30 to 90 day past-due share at 0.577.

The honest object is therefore an interval. 0.551 is a lower bound on the persistent staging component and 0.865 an upper bound, with 0.475 the further lower bound once home-supervisor effects are absorbed. Public data cannot point-identify between them. We prefer 0.551 as the within-interval working figure because it is the pre-specified attacked specification, but the interval is the result and the interval is what should be quoted.

### 5.4 The attack is portfolio; credit quality does nothing

The two confounds are not symmetric, and the asymmetry is informative. Observed credit quality on its own explains 9.6 per cent of the variance of the stage-2 share and leaves the style share at 0.868, marginally above the 0.865 baseline. The rise is not an anomaly: quality controls remove transitory within-bank variation as well as between-bank variation, so the ratio can increase. The out-of-time correlation actually rises, to 0.931. Portfolio composition on its own explains 52.5 per cent and cuts the style share to 0.613 with the out-of-time correlation falling to 0.655. Essentially all of the joint 76.9 per cent reduction in persistent variance is portfolio.

Within portfolio, the mechanical denominator channel is not the culprit. The share of the loan book in central-bank, government, interbank and other-financial counterparties has a standard deviation of 20.2 percentage points across bank-quarters, and it is 0.945 between-bank by variance, yet controlling for it alone moves the style share from 0.8652 to 0.8651 and the out-of-time correlation from 0.918 to 0.917. Dilution operates through the same near-invariant composition as everything else rather than as a separable mechanical artefact. This matters for the interpretation of S1b: the composition effect is not arithmetic, it is that banks with persistently different books stage persistently differently, and the design cannot say whether the book or the policy is doing the work.

### 5.5 The persistent component is not national supervisory practice

The most obvious alternative explanation, given that Döme and Kerbl showed on this exact dataset that home-country effects survive rich risk controls and that headquarters dummies alone explain 32 per cent of risk-weight variation [7], is that staging style is national supervisory practice relabelled. Specification S4 addresses it directly by adding home-supervisor fixed effects to the full attack, absorbing everything common to banks under the same national competent authority.

The persistent bank component survives. The style share falls from 0.551 to 0.475, the persistent standard deviation from 3.25 to 2.72 percentage points, the first-stage R-squared rises from 0.636 to 0.705, and the F statistic against no bank effect remains 17.6 on 125 and 2,076 degrees of freedom. The out-of-time correlation falls to 0.458, Spearman 0.460, an out-of-sample variance share of 0.210, which is materially weaker but remains far outside the randomisation null. The conclusion is that the persistent staging component is a within-jurisdiction phenomenon: banks supervised by the same authority, holding similar published portfolios, with similar observed credit quality, still occupy stable and different staging positions. The caveat is symmetric with the portfolio caveat: home-supervisor effects across 29 supervisors also absorb genuine national portfolio commonality that the mix controls miss, so 0.475 is a floor rather than a corrected estimate.

### 5.6 The discretion-free benchmark: staging is stickier than deterioration

Table 3 is the result with no close neighbour in the literature and, in our view, the strongest thing in the paper. It applies the identical decomposition, the identical panel and the identical portfolio controls to measures of the same loan books that carry no classification judgement.

Table 3. The same decomposition applied to measures of the same loan books. Each measure is trimmed at its own 0.1 and 99.9 percentiles. The final column is the residual between-bank standard deviation after portfolio controls, expressed relative to the measure's own mean.

| measure | mean | style share, quarter only | style share, after portfolio | portfolio R2 | sigma_mu / mean |
|---|---:|---:|---:|---:|---:|
| stage-2 share (the classification under study) | 9.42% | 0.852 | 0.613 | 0.497 | 0.405 |
| performing but past due 30 to 90 days | 0.29% | 0.639 | 0.392 | 0.395 | 0.547 |
| non-performing ratio | 3.00% | 0.592 | 0.314 | 0.418 | 0.525 |
| stage-3 share | 2.90% | 0.547 | 0.282 | 0.396 | 0.524 |
| total coverage ratio | 1.93% | 0.651 | 0.328 | 0.493 | 0.434 |
| stage-2 coverage ratio | 4.24% | 0.867 | 0.703 | 0.458 | 0.475 |
| stage-1 coverage ratio | 0.29% | 0.896 | 0.720 | 0.577 | 0.591 |

Conditional on the same portfolio, the stage-2 classification is roughly twice as persistent a bank characteristic, at 0.613, as the objective day-count and regulatory deterioration measures on those same books, at 0.282 to 0.392. The gap is not an artefact of the controls being weak, because the same controls are applied to the benchmark measures and explain a similar share of their variance, 0.39 to 0.42 against 0.50 for the stage-2 share. It is not an artefact of the trimming, because the trimmed stage-2 row reproduces the untrimmed result to within a thousandth after portfolio controls. Two constructions that are pure model output, the stage-1 and stage-2 coverage ratios, are the most persistent of all at 0.720 and 0.703, which is what one would expect if the expected-credit-loss model itself, and not only the staging trigger, is an institutional trait.

The counterpoint belongs in the same paragraph rather than in an appendix. Relative to their own means, the objective measures are more dispersed across banks than the stage-2 share: a residual between-bank standard deviation over mean of 0.52 to 0.55 for the day-count and regulatory measures against 0.405 for stage 2. The stage-2 share is not more dispersed than objective deterioration; it is more persistent. The claim this table supports is about the stickiness of a classification, not about its spread, and it should be quoted that way.

### 5.7 Robustness, including the least favourable cut

Table 4 reports the attacked specification on four alternative samples and constructions. We lead with the least favourable because it is the one a referee will run.

Table 4. The attacked specification (S3) on alternative samples.

| cut | banks | obs | first-stage R2 | sigma_mu | style share | F | split-half r |
|---|---:|---:|---:|---:|---:|---:|---:|
| full panel (S3) | 126 | 2,311 | 0.6362 | 3.25 pp | 0.5514 | 23.5 | 0.591 |
| banks with at least 16 quarters | 93 | 1,984 | 0.5826 | 1.84 pp | 0.3177 | 10.9 | 0.257 |
| stage-2 share winsorised at 1 and 99 | 126 | 2,311 | 0.5760 | 2.46 pp | 0.4630 | 16.8 | 0.527 |
| loan book at least EUR 10bn | 103 | 1,997 | 0.7059 | 2.89 pp | 0.5146 | 21.5 | 0.434 |
| at least half the book in core lending | 117 | 2,109 | 0.5099 | 2.81 pp | 0.5282 | 21.2 | 0.436 |

The continuous-reporter cut is the binding one. Restricting to the 93 banks with at least sixteen quarters drops 49 banks and 359 bank-quarters and halves the raw dispersion of the outcome: the standard deviation of the stage-2 share is 0.0498 on this core against 0.0723 on the full panel. The attacked style share falls to 0.318, with a persistent standard deviation of 1.84 percentage points, F = 10.9, an out-of-time correlation of 0.257 with p = 0.013 and Spearman 0.214 with p = 0.039, and a bootstrap composition range of 0.104 to 0.288. This is a real weakening and we do not minimise it. Two readings are available and the data cannot separate them: either the thinly reporting banks are unusual institutions whose extreme staging inflates the full-panel figure, or the continuously reporting core is the set of large diversified banks whose portfolios are most similar to each other and therefore most fully absorbed by portfolio controls that are 90.6 per cent between-bank. Both readings are consistent with the identification diagnostic. The defensible statement is that on the continuously reporting core the persistent staging component is smaller but still present at F = 10.9 and still validates out of time, and that the full interval, taking this cut into account, runs from 0.318 to 0.865.

The other cuts are milder. Winsorising the stage-2 share at the first and ninety-ninth percentiles gives 0.463 with an out-of-time correlation of 0.527. Restricting to banks with a loan book above EUR 10bn gives 0.515. Restricting to banks with at least half their book in core non-financial-corporate and household lending gives 0.528.

Specialised institutions are in the panel and they matter for any level statistic. Morgan Stanley Europe Holding SE reports a mean stage-2 share of 67.6 per cent with 1.2 per cent of its loans and advances in non-financial corporate or household lending; Volkswagen Financial Services AG reports 58.1 per cent with 94.3 per cent core lending over its four quarters; Kommuninvest Grupp reports 0.0 per cent across all 22 quarters. These are correct readings of the published data, not errors. They are the reason the core-lending restriction is reported in the main text rather than in an appendix, and any level statistic on this panel is a statistic about a universe that includes them.

### 5.8 The surviving style predicts nothing about the bank's own stage-3 formation

Style is estimated on the first eleven quarters only and scored on the last eleven. The outcome is the change in the bank's stage-3 share over the following four quarters. The sample is 675 bank-quarters on 102 banks with target dates from 2022Q4 to 2024Q2, with reference-date effects and the credit-quality controls included and standard errors clustered by bank. The regression R-squared is 0.193.

Table 5. Four-quarter-ahead stage-3 formation on out-of-sample staging style.

| regressor | coefficient | s.e. | p | effect per SD | MDE at 80% power, 5% size |
|---|---:|---:|---:|---:|---:|
| persistent staging style | +0.0083 | 0.0180 | 0.646 | +0.026 pp | 0.159 pp |
| within-bank deviation from own style | +0.0049 | 0.0113 | 0.665 | +0.016 pp | 0.100 pp |

Both are null and the minimum detectable effects are tight relative to the object. A one standard deviation move in staging style would have had to shift the four-quarter change in the stage-3 share by 0.159 percentage points to be detected, against a mean stage-3 share of 2.90 points, so the design excludes effects larger than about 5 per cent of the stage-3 level per standard deviation of style.

The class-conditional evaluation confirms it on the minority outcome. The event is a rise in the stage-3 share of more than 0.5 percentage points over four quarters: 73 events in 675 bank-quarters, a base rate of 10.8 per cent. Under five-fold cross-validation with folds split by bank, the mean of per-fold areas under the curve is 0.7988 for portfolio and credit quality alone, with fold values of 0.784, 0.734, 0.739, 0.913 and 0.824. Adding the staging style and the within-bank deviation gives 0.7930, a change of minus 0.0058. Adding the raw stage-2 share instead gives 0.8278, a change of plus 0.0290. The raw stage-2 share alone reaches 0.6966, and as a single signal it scores 0.711 against 0.536 for style and 0.518 for the deviation.

The negative contribution is not a threshold accident. At every alternative event definition the staging components cost discrimination: minus 0.018 for any rise, on 327 events; minus 0.010 for a rise above 0.25 percentage points, on 142 events; minus 0.005 for a rise above 1 percentage point, on 34 events.

The claim must be stated precisely, because loosely stated it would read as a contradiction of published work that finds stage 2 informative [16, 25]. The stage-2 share does carry signal about a bank's subsequent impairment formation; our own numbers put that increment at 0.029 of area under the curve. What carries the signal is the portfolio and quality information the share embeds. The component of staging that is orthogonal to published portfolio and observed quality, which is exactly the persistent component this paper measures, carries none.

### 5.9 The capital channel cannot be tested on this data

The design specification proposed a discretion test through capital: staging should be less informative where capital pressure is greater. In the pooled specification the interaction of staging style with the CET1 ratio is positive and nominally significant, at plus 0.772 with a standard error of 0.301 and p = 0.012, with a weaker deviation interaction at plus 0.371, standard error 0.219, p = 0.093, on 661 observations and 100 banks. It does not survive an interpretable restatement. Re-running the predictive regression within CET1 terciles gives style coefficients of minus 0.013 with p = 0.49 on 45 banks in the low tercile, where CET1 runs from 9.4 to 15.0 per cent; minus 0.013 with p = 0.72 on 56 banks in the middle tercile, 15.0 to 18.0 per cent; and plus 0.017 with p = 0.41 on 44 banks in the high tercile, 18.0 to 58.9 per cent. None is significant and the pattern is a monotone but statistically empty gradient. Cross-sectionally, style and a bank's median CET1 ratio are unrelated, with a Spearman correlation of minus 0.055 and p = 0.568 on 112 banks.

We report this as a null with the tercile standard errors as the minimum detectable effects, and we do not offer it as evidence against the capital-management channel documented on supervisory data [5, 6, 20]. The reason is a data limit rather than a finding. The transparency exercise publishes no bank-level supervisory review and evaluation process requirement, so the CET1 ratio available here is a level, not a headroom over a binding constraint, and the papers that identify the channel use either headroom over a bank-specific requirement or within-bank variation in capital around the same credit. This panel has neither. The correct statement is that the consolidated public panel lacks the binding constraint, so the capital-management channel cannot be tested, and the two nominally significant interaction terms out of the specification's coefficient set do not survive the split.

### 5.10 What supervisors can and cannot decompose in coverage ratios

Table 6 applies the ladder to provisioning intensity rather than classification, which is the object supervisors and analysts actually benchmark.

Table 6. Coverage-ratio decomposition. Residual sigma_mu is the persistent between-bank standard deviation after portfolio and quality controls.

| coverage measure | mean | style share, quarter only | after portfolio | after portfolio and quality | residual sigma_mu |
|---|---:|---:|---:|---:|---:|
| total coverage of loans at amortised cost | 1.93% | 0.651 | 0.328 | 0.546 | 0.41 pp |
| stage-2 coverage | 4.24% | 0.867 | 0.703 | 0.630 | 1.73 pp |
| stage-3 coverage | 41.93% | 0.866 | 0.616 | 0.195 | 1.21 pp |

Stage-3 coverage is the one provisioning ratio that observables largely explain. Its style share falls from 0.866 to 0.195 once portfolio and quality are included, with the combined first stage reaching an R-squared of 0.973. This is intuitive: coverage of credit-impaired assets is disciplined by collateral, vintage and workout status, which the published templates proxy well. Stage-2 coverage behaves in the opposite way, falling only from 0.867 to 0.630 with a combined first-stage R-squared of 0.556, and leaving the largest residual persistent component of the three at 1.73 percentage points on a mean of 4.24 per cent. The non-monotonicity in the total-coverage row, where the style share rises from 0.328 to 0.546 when quality controls are added, is the mechanism of Section 5.4: quality controls strip within-bank variation as well as between-bank variation, so a ratio of the two can rise. It is reported rather than smoothed.

The supervisory reading is direct. Benchmarking stage-3 coverage across banks is a defensible exercise, because after conditioning on portfolio and observed quality the persistent institutional component falls to 0.195. Benchmarking stage-2 coverage across banks is not, because after the same conditioning 0.630 of what remains is a persistent institutional position.

### 5.11 Style is stable across regimes; the crisis did not create it

Table 7 splits the panel into the five pre-specified regimes.

Table 7. Regime stability of the stage-2 share and of staging style.

| regime | quarters | obs | banks | median stage-2 | IQR | style, quarter only | style, after both | residual sigma_mu |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| COVID | 2020Q1 to 2021Q2 | 651 | 126 | 8.30% | 7.60 pp | 0.839 | 0.565 | 2.67 pp |
| reopening | 2021Q3 to 2022Q1 | 306 | 107 | 8.49% | 7.07 pp | 0.947 | 0.528 | 1.97 pp |
| rate shock | 2022Q2 to 2023Q1 | 436 | 115 | 8.43% | 6.95 pp | 0.930 | 0.518 | 2.66 pp |
| banking stress 2023 | 2023Q2 to 2023Q4 | 321 | 111 | 8.40% | 6.52 pp | 0.969 | 0.518 | 2.12 pp |
| post | 2024Q1 to 2025Q2 | 629 | 111 | 8.27% | 6.00 pp | 0.967 | 0.657 | 3.74 pp |

The median stage-2 share is remarkably flat across five years and four macroeconomic regimes, moving only between 8.27 and 8.49 per cent, while the cross-bank interquartile range narrows steadily from 7.60 to 6.00 percentage points. The attacked style share sits in a band of 0.518 to 0.657 throughout, with the highest value in the most recent and most benign regime. Whatever the persistent component is, it was not manufactured by COVID overlays and it did not wash out afterwards. This is a mild contrast with the probability-of-default literature, where the COVID shock sharply amplified cross-bank dispersion in risk estimates [23]; on the classification margin, at the consolidated level, the shock left the structure of cross-bank differences essentially untouched. Regime windows are an analyst choice fixed before estimation and the EBA publishes no regime label.

### 5.12 The 2025 by-class cross-section validates the measure

The 2025 exercise is the only vintage publishing the full stage split by exposure class, so the core-lending stage-2 share can be computed directly rather than proxied. On 426 bank-quarters over 108 banks, the median stage-2 share on non-financial corporate and household lending is 9.28 per cent against 7.52 per cent on all counterparties, which confirms that the whole-book denominator dilutes the level. The cross-bank ranking is barely affected: the Spearman correlation between the core and whole-book measures is 0.911, Pearson 0.887, and between the core measure and the panel's tr_oth measure on the 414 matched bank-quarters it is 0.856 Spearman and 0.939 Pearson. Interquartile ranges are similar at 6.72 percentage points on the core measure and 6.18 on the whole book.

Computed on the true core-lending measure over those four quarters the style share is 0.939, with a persistent standard deviation of 9.39 percentage points against a within-bank 2.40, on 408 observations and 102 banks, F(101, 303) = 62.2. This is higher than the panel baseline, consistent with the dilution channel being a level effect rather than a ranking effect. Four quarters is too short a window to attack, so this stands as validation that the panel's proxied measure ranks banks the same way the direct measure does, not as an independent estimate of style.

### 5.13 The economic size of the surviving dispersion

Across the 126 banks with at least four quarters, the residual style that survives the attack runs from minus 3.96 percentage points at the tenth percentile through minus 0.24 at the median to plus 3.72 at the ninetieth, a spread of 7.68 points on a mean stage-2 share of 9.50 points. Priced on the 105 banks reporting at 2025Q2, if every bank applied the median residual staging position to its own book, EUR 188,724m would leave stage 2 and EUR 168,825m would enter it, a gross reallocation of EUR 357,549m. That is 23.2 per cent of the EUR 1,544,083m stage-2 stock in the panel, on a total of EUR 16,422,842m of loans and advances at amortised cost.

The counterfactual is deliberately conservative in two ways. It is computed on the attacked residual, not on raw dispersion, so three quarters of the unconditional between-bank variance has already been removed. And it equalises to the median rather than to any notional correct level, so it is a statement about cross-bank comparability rather than about aggregate provisioning adequacy. The register is the one the Basel Committee's risk-weighted-asset work established for capital [18]: a counterfactual harmonisation number that quantifies how much of a reported aggregate is attributable to who is reporting it.

### 5.14 No template redefinition is detected, but the test is weak by construction

Because the panel splices six exercises, a redefinition of the stage items across vintages would masquerade as behaviour. Two checks are run.

The dictionary audit is the primary evidence. The supervisory data dictionary publishes an official item concordance across exercises. Auditing 335 dictionary rows, the five-digit item suffix this pipeline keys on is identical to the 2025 item for all 288 to 329 concorded items in every exercise from 2019 through 2024, with zero mismatches, which covers every vintage the panel uses. Mismatches begin only at the 2018 exercise, with five items, then five at 2017, six at 2016, and become total at 2015, where all 229 concorded items differ. That bounds any future backfill of this panel and is recorded for that purpose.

The seam test is the direct check on the data. Across 501 seam steps the median absolute quarter-on-quarter move in the stage-2 share is 0.355 percentage points against 0.506 points across 1,664 within-vintage steps, with means of 0.791 and 1.047 and a Mann-Whitney p-value of 5.5 times ten to the minus five. Moves at seams are if anything smaller, so no break is detected. The test is weak by construction and we record that rather than gloss it: every vintage seam is the same calendar step, June to September, because each exercise ends at a June reference date and the next begins at September, so the seam indicator is perfectly collinear with that calendar step and the test can only fail to find a break.

What the seams do carry is population churn. The median symmetric difference in the reporting bank set is 0.099 at the five seams against 0.029 across the sixteen within-vintage steps, so bank entry and exit is concentrated at exercise boundaries. Any level series computed on this panel must be read on a fixed bank set, and the variance decomposition is estimated on banks with at least four quarters for that reason.

## 6 Discussion

### 6.1 What the persistent component is, and what it is not

The finding is that a bank's position in the cross-sectional distribution of IFRS 9 stage-2 shares is a stable institutional characteristic that published portfolio composition, observed credit quality and home-supervisor identity together explain only in part. The component that survives all three is smaller than the raw dispersion suggests, by a factor of about four in variance terms, and it is nonetheless persistent across disjoint multi-year windows at correlations far outside a randomisation null.

We are deliberate about the words. This is unexplained persistent heterogeneity. It is not demonstrated discretion, and the distinction is not a formality. Discretion is a claim about a bank choosing differently when facing the same credit, and it is earned by designs that hold the credit fixed: firm by quarter fixed effects on a credit register [5], the same borrower across adopters and non-adopters [15], the same syndicated loan across lenders [20, 22]. This design conditions on aggregate exposure-class, sector and counterparty-country mixes at the consolidated group level. Persistent unobserved portfolio risk that those aggregates do not capture, and there is plenty of it, would load on exactly the same residual. The surviving component is therefore an upper bound on discretion, and the sharper statement available from the data is the ordering rather than the level: whatever mixture of unobserved portfolio and institutional practice the residual contains, that mixture is roughly twice as persistent for the stage-2 classification as for objective deterioration on the same books, and it is most persistent of all for the coverage ratios that are pure model output.

It is also not earnings management, and nothing in this design speaks to intent. The literature that estimates discretion in bank provisioning does so by first fitting a non-discretionary model and treating the residual as discretion, a procedure whose limits are well documented [27]. Our residual is not that residual and should not be read as an established discretion measure.

Three readings of the surviving component are consistent with everything reported here, and the data cannot separate them. The first is unobserved portfolio risk: banks differ persistently in loan characteristics that exposure class, sector and country do not capture, such as vintage distribution, loan-to-value profile, contractual structure and internal rating distribution. The second is model architecture: the significant-increase trigger is operationalised through internal ratings, lifetime probability-of-default curves and forward-looking scenario weights, all of which are institution-specific and change slowly, and the fact that stage-1 and stage-2 coverage ratios are the most persistent measures in Table 3 is consistent with the model rather than the trigger being the trait. The third is policy choice, including the qualitative and backstop criteria that supplement the quantitative trigger and the post-model adjustments that supervisors have documented at scale [4, 6]. The second and third are close to indistinguishable in principle, and the first is the one that makes the bound a bound.

### 6.2 What it means for supervisory comparability

For supervisors and for the standard-setter, the operational question is not whether staging differs across banks but whether cross-bank staging comparisons can be made to mean something. Three results speak to that.

First, the comparison that works and the comparison that does not are now separated. Stage-3 coverage is largely explained by observables, with the persistent institutional share falling to 0.195 once portfolio and quality are conditioned on. Stage-2 coverage is not, with 0.630 remaining and the largest residual dispersion of the three coverage measures. Cross-bank benchmarking of stage-3 provisioning intensity is on firmer ground than cross-bank benchmarking of stage-2 provisioning intensity, and the gap between them is measurable on public data.

Second, the phenomenon is not a jurisdiction story. Absorbing home-supervisor effects leaves a persistent bank component of 0.475 that still validates out of time. Harmonisation of national supervisory practice, which is where the risk-weight comparability literature concentrated its policy attention [7, 18], would not by itself close the staging gap. The relevant heterogeneity is between banks within jurisdictions.

Third, the magnitude is in the range where policy has historically acted. Equalising the surviving residual staging position at its median would gross-reallocate EUR 357.5bn of stage-2 classification, 23.2 per cent of the panel's stage-2 stock. That is computed after the attack, so it is not the raw dispersion figure. The Basel response to comparable evidence on risk weights was a combination of disclosure, supervisory benchmarking and floors [18], and the parallel is worth stating without being pushed: the staging analogue of a benchmarking exercise would be a hypothetical-portfolio exercise on common obligors for the significant-increase trigger, which is precisely the instrument that public disclosure cannot substitute for.

We should also be clear about what this evidence does not license. It does not show that any bank is under-staging or over-staging, because there is no benchmark of correct staging in these data, and our own prediction test says the residual carries no information about subsequent impairment in either direction. A supervisor reading this paper should conclude that stage-2 shares are not comparable across banks in the way an unconditional peer table implies, not that outliers in that table are misreporting.

### 6.3 What it means for users of stage-2 disclosures

Stage-2 shares and stage-2 coverage are used by analysts, rating agencies and investors as forward-looking credit signals, and the accounting literature has already found that IFRS 9 reduced rather than improved cross-bank comparability [24, 25]. Our results give that finding a mechanism and a qualification.

The mechanism is that a large, persistent and portfolio-unexplained part of the level of a bank's stage-2 share is institutional. A cross-sectional comparison of stage-2 shares is partly a comparison of measurement conventions, and the part of it that is measurement convention is stable, which means it does not average out over time.

The qualification is that the disclosure is not uninformative. In our own class-conditional test the raw stage-2 share adds 0.029 of area under the curve to a portfolio-and-quality model and reaches 0.711 as a single signal for a rise in stage-3 formation over the following year. That information is real. It is, however, information the share carries because it embeds portfolio and observed quality, and the residual staging position adds nothing, indeed costs 0.006 at the primary threshold and is negative at every threshold tested. The practical implication is that the level of a bank's stage-2 share should be read relative to the bank's own history rather than against peers, and that changes are more interpretable than levels because the persistent component differences out. That is the same conclusion the literature reached about internal ratings from a very different direction [10, 22], and the convergence is worth noting.

### 6.4 Limits

The limits are structural and we list them rather than argue them away.

The headline is an interval, 0.475 to 0.865 in the main ladder and 0.318 to 0.865 once the continuous-reporter cut is included, and the width is set by a measured property of the data. The portfolio controls have a mean between-bank variance share of 0.906, so they absorb style wherever style is correlated with a stable portfolio, and no public dataset can break that collinearity.

The S4 specification is a diagnostic with two-sided interpretation. Home-supervisor effects absorb national supervisory practice, which is what we want them to do, but they also absorb genuine national portfolio commonality that the exposure-class, sector and country mixes miss, which we do not want. The 0.475 figure is therefore a floor, and the correct statement is that the persistent component is not exhausted by jurisdiction rather than that jurisdiction accounts for the difference between 0.551 and 0.475.

The panel is a survivorship-affected and composition-changing object. Bank coverage moves between 99 and 120 per quarter, only 79 banks report in all 22 quarters, and entry and exit concentrate at vintage seams, where the median symmetric difference in the reporting set is 0.099 against 0.029 within vintages. The 93-bank continuous-reporter cut, on which the attacked style share falls to 0.318, is the most direct expression of this limit and it is reported in the main results table for that reason.

Stage-2 shares are disclosures with definitional latitude, not measurements. Institutions apply their own significant-increase criteria, their own low-credit-risk exemptions where used, their own backstops beyond the thirty-day presumption, and their own post-model adjustments, and the transparency exercise publishes none of that detail. This is simultaneously the thing that makes the question interesting and the thing that stops the residual being attributable.

The measurement scopes of the numerator and the controls differ. The stage panel is amortised cost only and the mix controls cover amortised cost and fair value; the ratio of totals has a median of 0.9948 but a fifth percentile of 0.7096, so banks with large fair-value loan books are measured with more error, and that error is persistent within bank, which is the direction that inflates a style estimate.

The design observes stocks only. There is no stage-flow reporting in any vintage, so stage-2 inflow is measured as a change in a stock and within-quarter round trips are invisible, which weakens the dynamic content of the predictive test.

The conditioning cell is coarser than originally specified. No counterparty-country by stage split exists in any vintage, and the by-exposure-class stage split exists only in the 2025 exercise, so dispersion conditional on portfolio is estimated with bank-level mix controls rather than within country by sector cells. The 2025 cross-section validates that the proxied measure ranks banks like the direct one, with a Spearman correlation of 0.856, but four quarters is too short to attack.

The capital channel is untestable here, as set out in Section 5.9, because no bank-level requirement is published and the CET1 ratio is therefore a level rather than a headroom.

The panel contains specialised institutions whose staging is correct but unrepresentative, and no restriction removes them cleanly without also removing legitimate diversity. We report the core-lending-restricted figure of 0.528 alongside the full-universe 0.551 rather than choosing between them.

Finally, the persistent component cannot be attributed to individuals. Bischof and Rudolf show that in United States banks manager style is roughly twice bank style in discretionary provisioning [9]; the transparency exercise carries no manager identifiers and no mobility, so what we call a bank trait is the union of institutional and managerial style and cannot be decomposed further on this data.

## 7 Conclusion

Two banks in the same jurisdiction, holding similar published portfolios, showing similar observed credit quality, report persistently different fractions of their loan books in IFRS 9 stage 2, and they keep doing so for years. On 2,343 bank-quarters covering 142 banks and 22 quarters of the EBA transparency exercise, quarter effects leave 0.865 of the variance of the stage-2 share as a persistent bank component; a pre-specified confound attack removes 76.9 per cent of that persistent variance and leaves 0.551; home-supervisor fixed effects leave 0.475; the least favourable sample cut leaves 0.318. The interval, not the point, is the result, and its width is set by the fact that the published portfolio controls are 90.6 per cent between-bank by variance.

The component that survives is persistent out of time, at a split-half correlation of 0.591 across disjoint eleven-quarter halves against a randomisation null whose 95th percentile is 0.012, and it is roughly twice as persistent a bank characteristic as objective day-count and regulatory deterioration measured on the same books under identical controls. It is stable across the COVID shock, the rate shock and the 2023 banking stress. It does not predict the bank's own subsequent stage-3 formation, with a minimum detectable effect of 0.159 percentage points against a 2.90 point level, and it costs discrimination at every event threshold tested, while the raw stage-2 share adds 0.029 of area under the curve because of the portfolio and quality information it embeds. Priced at 2025Q2 the surviving dispersion corresponds to EUR 357.5bn of stage-2 classification, 23.2 per cent of the stage-2 stock.

What this supports is a measurement conclusion about comparability, not a behavioural conclusion about discretion. Stage-2 classification is a sticky institutional characteristic whose persistent part carries no information about the bank's own future impairments, which is what makes it a comparability problem rather than a signal. Cross-bank benchmarking of stage-3 coverage survives conditioning on observables; cross-bank benchmarking of stage-2 coverage does not. The evidence is assembled entirely from published CSV files with recorded checksums, so every number in this paper can be recomputed by anyone, which is the property the credit-register literature on this question cannot offer and the reason a bounded public-data estimate remains useful alongside it.

## References

[1] Awad, R., and Riedweg, L. (2026). IFRS 9 Implementation from the Perspective of Banking Supervisors. IMF Technical Notes and Manuals 2026/004.

[2] European Systemic Risk Board (2017). Financial stability implications of IFRS 9. ESRB, July 2017.

[3] European Banking Authority (2023). IFRS 9 Implementation by EU Institutions: 2023 Monitoring Report. EBA, November 2023.

[4] European Central Bank Banking Supervision (2024). IFRS 9 overlays and model improvements for novel risks. ECB, July 2024.

[5] Behn, M., and Couaillier, C. (2026). Weak capital, weak provisions: credit risk provisioning under IFRS 9. Journal of Accounting and Economics, 81(3), article 101856. DOI 10.1016/j.jacceco.2025.101856. Working-paper version: ECB Working Paper Series No. 2841, August 2023, circulated as "Same same but different: credit risk provisioning under IFRS 9".

[6] Novotny-Farkas, Z., Oberson, R., and Renner, E. (2026). IFRS 9 under Stress: Provisioning, Prudential Regulation, and Procyclicality. Working paper, IESEG School of Management and Vienna University of Economics and Business, under review. Earlier version circulated as "IFRS 9 under Stress: Loan Loss Provisioning under the Expected Credit Loss Model", SSRN Working Paper 4918921, August 2024.

[7] Döme, S., and Kerbl, S. (2017). Comparability of Basel risk weights in the EU banking sector. Oesterreichische Nationalbank, Financial Stability Report 34, December 2017, pp. 68-89.

[8] Turk-Ariss, R. (2017). Heterogeneity of Bank Risk Weights in the EU: Evidence by Asset Class and Country of Counterparty Exposure. IMF Working Paper WP/17/137, June 2017.

[9] Bischof, J., and Rudolf, N. (2025). Manager characteristics and the informativeness of banks' loan loss provisioning. Review of Accounting Studies, 30(4), 3677-3718. DOI 10.1007/s11142-025-09905-4.

[10] Berg, T., and Koziol, P. (2017). An analysis of the consistency of banks' internal ratings. Journal of Banking and Finance, 78, 27-41.

[11] Bertrand, M., and Schoar, A. (2003). Managing with Style: The Effect of Managers on Firm Policies. Quarterly Journal of Economics, 118(4), 1169-1208. DOI 10.1162/003355303322552775.

[12] Ferri, G., and Pesic, V. (2017). Bank regulatory arbitrage via risk weighted assets dispersion. Journal of Financial Stability, 33, 331-345. DOI 10.1016/j.jfs.2016.10.006.

[13] IASB staff (2024). Post-implementation Review of IFRS 9, Impairment: Literature review update. IFRS Foundation staff paper, agenda reference 27C, February 2024.

[14] Novotny-Farkas, Z., Oberson, R., and Renner, E. (2026). IFRS 9 Expected Credit Loss Provisioning across the Credit Cycle: Forward-Looking Design versus Backward-Looking Implementation. Working paper, IESEG School of Management and Vienna University of Economics and Business, under review.

[15] Bischof, J., Haselmann, R., Kohl, F., and Schlueter, O. (2023). Limitations of Implementing an Expected Credit Loss Model. LawFin Working Paper No. 48, Goethe University Center for Advanced Studies on the Foundations of Law and Finance, and TRR 266 Accounting for Transparency Working Paper Series No. 124. SSRN 4325220. DOI 10.2139/ssrn.4325220. Working paper.

[16] Buchetti, B., Perdichizzi, S., and Santoni, A. (2025). Fast to cut, slow to restore: Bank lending responses to IFRS 9 stage migrations. Economics Letters, 254, article 112446. DOI 10.1016/j.econlet.2025.112446.

[17] Le Leslé, V., and Avramova, S. (2012). Revisiting Risk-Weighted Assets: Why Do RWAs Differ Across Countries and What Can Be Done About It? IMF Working Paper WP/12/90, March 2012.

[18] Basel Committee on Banking Supervision (2013). Regulatory Consistency Assessment Programme (RCAP): Analysis of risk-weighted assets for credit risk in the banking book. Bank for International Settlements, July 2013.

[19] Behn, M., Haselmann, R., and Vig, V. (2022). The Limits of Model-Based Regulation. The Journal of Finance, 77(3), 1635-1684. DOI 10.1111/jofi.13124.

[20] Plosser, M. C., and Santos, J. A. C. (2018). Banks' Incentives and Inconsistent Risk Models. Review of Financial Studies, 31(6), 2080-2112.

[21] Begley, T. A., Purnanandam, A., and Zheng, K. (2017). The Strategic Underreporting of Bank Risk. The Review of Financial Studies, 30(10), 3376-3415. DOI 10.1093/rfs/hhx036.

[22] Firestone, S., and Rezende, M. (2016). Are Banks' Internal Risk Parameters Consistent? Evidence from Syndicated Loans. Journal of Financial Services Research, 50(2), 211-242. DOI 10.1007/s10693-015-0224-z.

[23] Stepankova, B., and Teply, P. (2023). Consistency of banks' internal probability of default estimates: Empirical evidence from the COVID-19 crisis. Journal of Banking and Finance, 154, article 106969. DOI 10.1016/j.jbankfin.2023.106969.

[24] Fontes, J. C., Panaretou, A., and Shakespeare, C. (2025). The effect of IFRS 9 on comparability. Accounting and Business Research, published online 29 September 2025. DOI 10.1080/00014788.2025.2533467. Volume, issue and page numbers not yet assigned.

[25] Lejard, C., Paget-Blanc, E., and Casta, J.-F. (2021). The Effects of the Adoption of IFRS 9 on the Comparability and the Predictive Ability of Banks' Loan Loss Allowances. Working paper, SSRN 3782584.

[26] Gebhardt, G., and Novotny-Farkas, Z. (2018). Comparability and Predictive Ability of Loan Loss Provisions: The Role of Accounting Regulation (IFRS) versus Bank Supervision. Working paper, Goethe University Frankfurt and Vienna University of Economics and Business. SSRN 3174016.

[27] Beatty, A., and Liao, S. (2014). Financial accounting in the banking industry: A review of the empirical literature. Journal of Accounting and Economics, 58(2-3), 339-383.

[28] Kund, A.-G., and Rugilo, D. (2023). Does IFRS 9 increase banks' resilience? ECB Working Paper Series No. 2792. Also SSRN 4376699.

## Appendix A. Reproduction

The analysis runs as five deterministic scripts with a fixed seed of zero, executed in order: dictionary audit and extraction, panel assembly, the headline statistic, the confound attack, and the supporting findings. The full pipeline re-runs end to end in about 34 seconds on a laptop and reproduced identical figures on a second run. Machine-readable outputs are written to five JSON files, one per step, and the project results file is the single source of truth for every number reported above.

Source data are the EBA EU-wide transparency exercise full-database CSVs for the 2020 autumn, 2021, 2022, 2023, 2024 and 2025 exercises, approximately 782 MB, downloaded openly from eba.europa.eu on 20 July 2026 with no registration or authentication. Byte counts, sha256 digests and source URLs are recorded in the project data manifest. The stage panel uses tr_oth item suffixes 21019 and 21029, being gross carrying amount and accumulated impairment on loans and advances at amortised cost by stage. Portfolio and quality controls use tr_cre item suffixes 20605, 21301, 20502, 20603, 20613 and 20703. Capital uses tr_oth item suffix 20140. The five-digit suffix keying is validated by the supervisory data dictionary concordance, which shows zero mismatches against the 2025 items for every concorded item in every exercise from 2019 through 2024.
