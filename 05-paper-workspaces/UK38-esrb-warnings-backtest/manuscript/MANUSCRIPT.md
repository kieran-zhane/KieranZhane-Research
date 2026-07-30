# Did the Warnings Warn? Backtesting the ESRB's Residential Real Estate Acts Against the 2022 to 2025 Distress Record
Target journal: Journal of Financial Stability (ladder: Journal of Banking and Finance, International Journal of Forecasting)
Manuscript type: Full-length research article
Status: Draft for submission. All reported figures are produced by a deterministic seeded pipeline on open European Systemic Risk Board, European Banking Authority, Eurostat, European Central Bank and Bank for International Settlements data, and are frozen in the project results file.

Kieran Zhane
Independent Author
kieranzhane@gmail.com

## Abstract

Between 2016 and 2021 the European Systemic Risk Board issued 26 dated, country-specific residential real estate warnings and recommendations across 18 countries, immediately before the sharpest tightening in the euro area's history. We confront the issued acts with the realised outcome record. On the European Banking Authority transparency panel, warned countries' internal-ratings-based residential defaulted share moved 1.00 percentage points worse than unwarned European controls over 2021Q4 to 2025Q2 (standard error 0.43, label-permutation p 0.022, 15 warned against 9 controls). Two attacks were pre-specified before that estimate was computed: selection on the pre-warning boom, and mean reversion from starting levels. They overturn it. Conditioning on 2015 to 2021 house price growth, household debt-to-GDP change and the 2021Q4 starting share, the warned coefficient is -0.02 percentage points (standard error 0.21, permutation p 0.92), with every leave-one-country-out estimate within 0.12 percentage points of zero. The null is informative: the conditioned minimum detectable effect is 0.58 percentage points, 0.63 dropping two thin cells, against a realised cross-country spread of 1.12. The warned set was a leverage ranking, not a price ranking, indistinguishable from controls on the boom (p 0.52) but selected on rising leverage (p 0.009), clean books (p 0.049) and a milder experienced mortgage-rate shock (p 0.045). Of the Board's own scoreboard families only household debt-to-GDP change predicted deterioration (rho +0.53, p 0.008, surviving its own reversion attack at p 0.021); price growth carried nothing (+0.14, p 0.52). An unstable rank-scale ordering residual (permutation p 0.008 under level-only conditioning, 0.034 to 0.062 once both attacks are imposed, absent in the full specifications and throughout the independent arrears system) is flagged, not claimed, and the null is scoped to the magnitude scale. The warnings identified the booms and added no measurable information beyond the indicators they were built on.

## 1 Introduction

Between September 2016 and December 2021 the European Systemic Risk Board issued 26 country-specific legal acts on medium-term vulnerabilities in the residential real estate sector: eight warnings in 2016 to Austria, Belgium, Denmark, Finland, Luxembourg, the Netherlands, Sweden and the United Kingdom; five warnings and six recommendations in 2019 to the Czech Republic, Germany, France, Iceland and Norway, and to the 2016 cohort; and five warnings and two recommendations adopted in December 2021 to Bulgaria, Croatia, Hungary, Liechtenstein and Slovakia, and to Austria and Germany [1]. Taken together they are a complete, public, dated ranking of European housing-credit risk, produced by the institution charged with producing it, and every one of them pre-dates the 2022 tightening. Within a year of the last adoption, policy rates across the region rose by four and a half percentage points, house prices turned, and the distress the acts named became observable.

That sequence makes an unusual thing possible. Almost everything written about early-warning machinery evaluates a model, an indicator, or a compliance record. Very little evaluates the act. The framework that produced these particular acts is published and well documented [2], and the Board's own follow-up reporting on the same acts is extensive, but it asks whether national authorities responded appropriately, not whether the underlying risk assessment was borne out [3]. The single public ex-post reflection by the institution on any of its own warnings is a qualitative one-year-on assessment of a different instrument, the September 2022 general warning, with no control group and no data [4]. The outcome confrontation is the unwritten half, and it is now decidable.

This paper writes it. We take the issued acts as given, define a warned set of 18 countries and an unwarned European control set of 13, and ask whether the warned countries went on to deteriorate more on realised mortgage-credit distress between the fourth quarter of 2021 and the second quarter of 2025. The primary outcome is the change in the defaulted share of internal-ratings-based retail exposures secured by residential immovable property, by counterparty country, in the European Banking Authority's transparency panel. A second, methodologically independent measurement system, the Eurostat survey series on arrears on mortgage or rent payments, is carried alongside as a substitution test.

The exercise is designed around one obvious problem, and the paper is organised around it. Warnings target credit-fuelled booms, so warned status is chosen, not assigned. Any raw warned-versus-unwarned contrast therefore confounds whatever information the assessment carried with the rule used to select the countries assessed. In addition, the unwarned control set is dominated by countries still working down a legacy stock of defaulted loans from the previous crisis, so a contrast in changes is also entangled with mean reversion from different starting levels. Both confounds were named, and the conditioning that would test them was written down, before any estimate was produced. The protocol, in which the attack on the abstract-carrying statistic is specified and executed before any defence of it is offered, is transferred from a companion backtest of a supervisory climate stress test in the same programme [5].

The result is that the attack succeeds and the paper's headline changes. The unconditional contrast is real: warned countries' defaulted shares moved 1.00 percentage points worse than controls, with a label-permutation p of 0.022. Conditioning on the two pre-specified confounds removes it entirely, to -0.02 percentage points with a permutation p of 0.92. The paper's contribution is therefore an informative null rather than a positive finding, and we treat that as the result rather than as a failure. It is informative because the conditioned design's minimum detectable effect, 0.58 percentage points at 80 per cent power, is roughly half the realised cross-country dispersion of outcomes, 1.12 percentage points: the data can exclude a warned-country excess deterioration of half the spread that actually occurred across Europe, and the point estimate is zero.

The claim this supports is narrower and older than it first appears, and we state it in the form it inherits. Berger, Davies and Flannery asked whether confidential supervisory assessments of banks carry information beyond what markets and public data already contain, and found that in general they do not, except immediately after an inspection [6]. The proposition that an official assessment may add no incremental predictive content over the indicators it was built on is therefore not ours. What is ours is the transfer of that proposition from microprudential bank supervision to macroprudential country warnings, where it is unoccupied, and its demonstration on an institution's issued legal acts rather than on a rating or a model.

Nor is the null the first cross-country null on pre-crisis vulnerability rankings. Rose and Spiegel tested more than sixty candidate indicators against the incidence of the 2008 crisis and concluded against the accuracy of early-warning systems [7, 8]; Frankel and Saravelos, on the same episode, found that reserves and past real appreciation did carry consistent leading-indicator power [9]. That unresolved dispute is exactly where a referee will place this paper, and it is where the minimum detectable effect earns its keep: our null is not a failure to reject in an underpowered cross-section, it is a bound that excludes half the realised dispersion. The novelty is the object and the protocol, not the direction of the finding.

Alongside the null the paper carries a mechanism, and we are equally careful about what is new in it. Of the indicator families the Board itself used, only household leverage growth carried predictive content for the 2022 to 2025 record: the change in household debt to GDP between 2015 and 2021 correlates with realised deterioration at Spearman rho +0.53 (permutation p 0.008), and it survives its own mean-reversion attack when conditioned on the starting level (rank permutation p 0.021). House price boom intensity carried nothing, at rho +0.14 (p 0.52). That household debt growth, and not asset price growth, is the crisis-relevant margin is a settled result in the macro-financial literature [10], and we present the finding as an out-of-sample, episode-specific confirmation internal to the Board's own scoreboard, on a bank-reported default outcome rather than a crisis dummy. The defensible sentence is not that we discovered leverage matters. It is that of the families the assessment used, only the one the outside literature had already identified carried content, and the warnings' incremental information over it was zero.

Seven findings follow. Finding 1 is the headline and is stated with the attack already run. Finding 2 establishes what the warned set was actually selected on, and is the paper's most quotable original number. Finding 3 runs the indicator horse race. Finding 4 shows the warning-intensity rank design dies under the same conditioning. Finding 5 reports that the independent arrears system never shows the contrast at all. Finding 6 records the binary designs as descriptive furniture and says so. Finding 7 bounds, without identifying, the self-defeating-prophecy account in which the warnings worked because countries acted on them.

## 2 Related work and position

### 2.1 The object and its published framework

The acts audited here were produced inside a documented methodology. Bengtsson, Grothe and Lepers set out the cross-country residential real estate monitoring framework of the ESRB and ECB lineage, with composite indicators of overvaluation, household leverage, lending standards and bank exposure, signal-tested against historical episodes of real-estate-related banking stress [2]. Two of the three authors were Board or Bank staff, and this is in substance the published methodology behind the indicator families that produced the warned list. The Board's own statement of its assessment methodology [11] and the accompanying vulnerability assessment reports that carried the 2019 and 2021 act cohorts [12, 13] complete the documentary record. Citing this framework is not optional for an audit of the acts, because it is what makes the indicator horse race in Section 5.3 an audit of the Board's scoreboard rather than an arbitrary indicator set of our own choosing.

The Board's in-house research had also already built the multivariate counterpart. Behn, Detken, Peltonen and Schudel estimated an early-warning model on 23 European countries and found global and domestic credit growth the strongest predictors, with house price growth and bank capitalisation entering as complements [14]. This matters for how we position our mechanism half: the institution's own research knew that credit growth dominates before any of these acts were issued, which is precisely why the confirmation in Section 5.3 is a confirmation and not a discovery.

What none of this literature does is confront the issued acts with outcomes. The Board's February 2024 follow-up report re-assesses stock and cyclical vulnerabilities as of November 2023 and rates each national policy mix appropriate or otherwise; it contains no warned-versus-unwarned comparison of realised defaults, arrears or non-performing loans [3]. The same object, an orthogonal question. We searched for an academic or official outcome backtest of these acts in English, German and French, across the Board's own publication register, the European Central Bank, the International Monetary Fund, the Bank for International Settlements, Crossref, RePEc and Google Scholar over the 2022 to 2026 window, and found none. Stated narrowly, and only as narrowly as is true: this is the first confrontation of a macroprudential authority's issued legal acts, treated as decisions, with the outcome record they were meant to anticipate.

### 2.2 The null, and why it needs a bound

The canonical cross-country informative null belongs to Rose and Spiegel, who tested a very large set of candidate pre-crisis vulnerability indicators against the cross-country incidence of the 2008 crisis and concluded against the accuracy of early-warning systems [7, 8]. Frankel and Saravelos are the counterpoint on the same episode: reserves and past real appreciation do show consistent, statistically significant leading-indicator power for 2008 to 2009 crisis incidence [9]. The pair defines the standing referee question for any cross-country null of this kind, which is whether the null is a finding or an artefact of a small, noisy cross-section. Our answer is arithmetic rather than rhetorical, and it is reported in Section 5.1: a conditioned minimum detectable effect of 0.58 percentage points against a realised outcome spread of 1.12 percentage points. Relative to Rose and Spiegel, then, the delta is threefold. Their object is a set of researcher-constructed indicators, ours is an institution's issued acts. Their design has no pre-specified attack, ours has two, written before the estimate. Their null is unrejected, ours is bounded.

The proposition the paper actually establishes has a still older template. Berger, Davies and Flannery tested whether confidential supervisory assessments of bank performance carry information beyond market and public indicators, and found supervisory assessments substantially less accurate than market assessments at predicting future performance, except immediately after an inspection [6]. That is the intellectual structure of our claim, that an official assessment adds no incremental predictive content over the public indicators on which it was built, established a quarter of a century ago for microprudential bank supervision. We claim only the transfer to macroprudential country warnings, and we say so explicitly rather than presenting the idea as new.

### 2.3 The mechanism, demoted from discovery to confirmation

Greenwood, Hanson, Shleifer and Sorensen show that the joint combination of rapid credit growth and rapid asset price growth over three years raises the probability of a subsequent crisis to roughly 40 per cent against roughly 7 per cent in normal times, in the household and business sectors alike [15]. Mian, Sufi and Verner show that rises in household debt to GDP predict lower subsequent growth and higher unemployment across 30 countries, and that professional forecasters systematically over-predict at the end of household debt booms [10]. Jorda, Schularick and Taylor establish mortgage credit as the crisis-relevant margin of the modern credit cycle across a long historical panel [16]. Between them these papers occupy the general form of our Finding 3, and we position against them rather than restating them.

Our twist is specific and small. At the country level, for this episode, and on a bank-reported residential default outcome rather than a crisis indicator, the credit leg carried everything and the price leg carried nothing: rho +0.53 against rho +0.14. In Greenwood and co-authors' framing the two legs act jointly; here, on a shorter horizon and a continuous distress measure, they separate cleanly, and the separation is what makes the composition result in Section 5.2 legible. We also note the adjacency of the forecaster-over-prediction result in Mian, Sufi and Verner [10] to our core claim: the closest prior statement of the proposition that official assessments do not fully internalise the leverage signal is theirs, on forecasters, and ours is its analogue on an authority's issued acts.

The evaluation standard against which an indicator horse race of this kind is judged is set by Drehmann and Juselius, who specify the timing, stability and loss-function criteria an early-warning indicator must satisfy and find the credit-to-GDP gap best at long horizons and the debt service ratio best at short ones [17]. Banbula and Rutkowski provide the recent counterpart, evaluating early-warning model performance across credit and real estate indicator categories in order to calibrate the countercyclical capital buffer [18]. We do not claim to improve on either; Section 5.3 is an audit of a fixed, institutionally chosen indicator set against one realised episode, not a general evaluation exercise, and we mark that boundary explicitly because it is where a referee at the International Journal of Forecasting would press.

### 2.4 Policy response, forward simulation and the validation genre

The only academic study that takes the European residential real estate warning apparatus itself as its object is Lepers and Thiemann, a fuzzy-set qualitative comparative analysis across 17 European Union countries of why some national authorities acted countercyclically on housing and others did not, with the Board's warnings in the frame [19]. Their dependent variable is policy action, not realised distress. Their result is directly relevant to Section 5.7, and it supplies the argument we rely on there: adoption of a borrower-based measure is endogenous to national risk and national politics, so the association between adoption and outcome cannot be an identified effect and must be reported as a bound.

Valderrama, Gorse, Marinkov and Topalova quantify European household and bank vulnerability to the 2022 rate and cost-of-living shock using household finance and living-conditions microdata, with baseline and adverse simulations of the share of stretched households [20]. Same countries, same shock, adjacent data, but a forward simulation of who could get into trouble rather than an ex-post confrontation of who did, and no warned-versus-unwarned design. Ramadiah, Fricke and Caccioli supply the genre template for validating macroprudential machinery, backtesting fire-sale contagion stress-test models against historical bank data [21], but their object is a researcher's model rather than an authority's published act, and their design has no country dimension.

### 2.5 Position, stated narrowly

Four things are defensible as first, and nothing beyond them is claimed. First, the audit object: the first confrontation of a macroprudential authority's issued legal acts, as decisions, with the outcome record they were meant to anticipate. Second, the informative null with a mechanism attached: a null that excludes an excess of half the realised cross-country dispersion, reported for an institution's own acts. Third, the composition finding of Section 5.2, that the warned set was a household-leverage ranking rather than a house-price ranking and received the milder subsequent shock. Fourth, the protocol: pre-registered attack before the headline, a minimum detectable effect attached to every null claim, two independent measurement systems that agree only on the null, both level and rank scales reported, and an explicit declaration that the binary arm of the design is uninformative furniture.

Three things are not defensible and are not claimed. The mechanism half is not a discovery [10, 15, 16], and inside the Board's own lineage it was already known [2, 14]. The paper is not the first cross-country null on vulnerability rankings [7, 8]. The proposition that official assessments add no information beyond public data is not a novel proposition [6].

## 3 Data

Every series used here is open. Every file was retrieved by direct download with no registration, no account and no paywall of any kind, and byte counts, source URLs and sha256 digests for each are recorded in the project data manifest. Table 1 lists the sources and the role each plays.

Table 1. Data sources and roles. Coverage is the span used in this paper, not the full published span.

| role | source | series used | coverage used |
|---|---|---|---|
| audit object | ESRB warnings and recommendations on residential real estate [1] | 26 country-specific acts with identifier, instrument, adoption date, publication date and country | 2016, 2019 and 2021 cohorts |
| primary outcome | EBA EU-wide Transparency Exercise, full database [22] | IRB retail exposures secured by immovable property (exposure class 406), original exposure and of-which-defaulted, by counterparty country, aggregated across reporting banks | 22 quarters 2020Q1 to 2025Q2, 26 counterparty countries, 544 country-quarter cells |
| second outcome | Eurostat EU-SILC, arrears on mortgage or rent payments (ilc_mdes06) [23] | share of population in arrears, by country and survey year | 2021 base to 2025 endpoint, 28 countries |
| boom and price path | Eurostat house price index, annual (prc_hpi_a) [24] | nominal HPI, 2015 = 100 | 2015, 2021 and 2024 |
| leverage | Eurostat MIP scoreboard household debt, consolidated (tipspd22) [25] | household debt as a percentage of GDP | 2015 and 2021 |
| leverage fill | BIS total credit to households (WS_TC) [26] | credit to households as a percentage of GDP, market value, break-adjusted | 2015 and 2021, GB and NO only |
| price fill | BIS selected residential property prices (WS_SPP) [26] | nominal residential property price index, GB | 2015, 2021 and 2024 |
| experienced rate shock | ECB MFI interest rate statistics (MIR) [27] | outstanding-amount annualised agreed rate on lending to households for house purchase | December 2021 to December 2023, euro area members |
| universal rate shock | BIS central bank policy rates (WS_CBPOL) [26] | monthly policy rate | December 2021 to the 2022 or 2023 peak |
| debt service | BIS household debt service ratios (WS_DSR) [26] | household and non-profit debt service ratio | 2021Q4, 12 countries |
| policy response | ESRB overview of national macroprudential measures [28] | borrower-based measures sheet, 200 measures across 28 countries | to end-2022 for the RQ3 bound |
| vintage evidence | ESRB Risk Dashboard and statistical annexes [29] | issues of 29 September 2016, 4 July 2019 and 9 December 2021 | bracketing each adoption date |

### 3.1 The register and the assignment

The register was parsed from the Board's own legal-acts index pages, and reproduces the published cohorts exactly. The 2016 cohort comprises warnings ESRB/2016/05 through ESRB/2016/12 to Austria, Belgium, Denmark, Finland, Luxembourg, the Netherlands, Sweden and the United Kingdom, adopted 22 September 2016 and published 28 November 2016. The 2019 cohort comprises warnings ESRB/2019/10 through ESRB/2019/14 to the Czech Republic, Germany, France, Iceland and Norway, and recommendations ESRB/2019/04 through ESRB/2019/09 to Belgium, Denmark, Finland, Luxembourg, the Netherlands and Sweden, all adopted 27 June 2019 and published 23 September 2019. The 2021 cohort comprises warnings ESRB/2021/12 through ESRB/2021/16 to Bulgaria, Croatia, Hungary, Liechtenstein and Slovakia, adopted and published 2 December 2021, and recommendations ESRB/2021/10 and ESRB/2021/11 to Austria and Germany, adopted 2 December 2021 and published 11 February 2022.

The warned set is the union of countries receiving any pre-shock residential real estate act, and contains 18 countries. The control set is the remaining European Economic Area and United Kingdom universe, 13 countries: Cyprus, Estonia, Spain, Greece, Ireland, Italy, Lithuania, Latvia, Malta, Poland, Portugal, Romania and Slovenia. Every act pre-dates the 2022 tightening, so assignment is fixed before the shock window opens and there is no scope for reverse timing.

Two warned countries carry no comparable open outcome series and are documented exclusions rather than imputations. Iceland has no transparency-panel cell at both endpoints, survey delivery stops before 2022, and the alternative national financial-soundness aggregate that was attempted is a whole-book non-performing-loan ratio that would not be definition-comparable with an internal-ratings-based residential defaulted share. Liechtenstein has no comparable open register at all. The warned outcome set is therefore 16 of 18 across the union of the two measurement systems, and 15 of 18 on the banking leg.

### 3.2 Provenance and harmonisation across sources

The paper draws on five separate statistical systems, and the harmonisation choices are stated rather than buried. All source documents and databases used here are published in English, so no translation of source material was required; the multilingual element of this project is confined to the prior-work search described in Section 2.1, which was run in English, German and French because the national supervisory literature on these acts, where it exists, is national-language.

Country identifiers are two-letter codes throughout, with GB for the United Kingdom and GR for Greece. Three harmonisation mappings are load-bearing and each is flagged in the panel at country level. Euro area members, including Croatia after its 2023 accession, are mapped to the euro area aggregate on the policy-rate series, since the relevant policy instrument for them is the single rate; this is why the warned and control median policy-rate rise is identical at 4.5 percentage points. Household debt to GDP for the United Kingdom and Norway is filled from the Bank for International Settlements total-credit series rather than the Eurostat scoreboard series, which does not cover them; the two series are constructed on the same consolidated-household-debt concept but are not identical, and countries filled this way are labelled in the panel. United Kingdom house prices come from the Bank for International Settlements residential property price series rather than Eurostat, whose annual house price index has no United Kingdom entry after the withdrawal from the European Union.

Panel coverage differs by variable and is reported rather than balanced away: the banking outcome covers 24 of 31 countries, the arrears outcome 28, the boom and price-path and leverage conditioners 29 each, the policy-rate conditioner 29, the outstanding-mortgage-rate conditioner 18, the pre-window trend 25 and the debt service ratio only 12. Every estimate in Section 5 reports its own n, and no specification is run on an imputed cell.

### 3.3 What the primary outcome is, and is not

The primary outcome deserves an explicit statement of scope, because it is the quantity on which the headline turns. The transparency exercise publishes, for each reporting bank, exposures broken down by exposure class and counterparty country, with an of-which-defaulted split. We take exposure class 406, internal-ratings-based retail exposures secured by immovable property, aggregate original exposure and defaulted exposure across reporting banks within each counterparty country, and form the defaulted share. The outcome is the change in that share between 2021Q4 and 2025Q2, in percentage points.

Three properties follow and constrain the claims. The cell is the aggregate of the transparency-exercise sample of banks with exposure to a given country, not that country's national banking system; the exercise covers the large European banks and their large mortgage books, but a country's small domestic lenders are outside it. The standardised leg of the same reporting, exposure class 501, publishes no defaulted-by-country split, so the outcome is internal-ratings-based only by construction rather than by choice. And bank counts and exposure mass vary enormously across the country cells: Bulgaria's cell rests on two banks and under 0.1 billion euro of exposure, Hungary's on three banks and 2.2 billion euro. Every headline table in Section 5 is reported both with and without those two thin cells, and no claim rests on their inclusion. Forbearance conventions also differ across countries within the harmonised default definition, which is one of the two reasons the second measurement system is load-bearing rather than decorative.

The second measurement system is a household survey rather than a bank return, and its independence from the first is the point. It is timed by survey year rather than by quarter, it has no United Kingdom entry after 2018, and its concept, arrears on mortgage or rent, is broader than mortgage default in one direction and narrower in another. It cannot corroborate a precise magnitude. It can, and in Section 5.5 does, tell us whether the sign and significance of a contrast survive a change of measurement system entirely.

### 3.4 Vintage and the hindsight-leakage question

An audit of a dated act must not condition on information the act could not have had. The Board's risk dashboard issues bracketing each adoption date, on 29 September 2016, 4 July 2019 and 9 December 2021, are each published within seven days of the corresponding adoption and each carry a data cut-off preceding it; all three, with their statistical annexes, are held on disk as vintage evidence [29].

The quantitative conditioning in Section 4, however, uses current-vintage Eurostat and Bank for International Settlements series for the same indicator definitions, not the dashboard numbers themselves. Revisions between the vintage and today are therefore a residual leakage channel, and we flag it rather than dismiss it. Its expected size is small: the conditioners are slow-moving stock quantities, cumulated house price growth over six years and household debt ratios, for which revisions of the magnitude that would flip a permutation p are not plausible. It is not zero, and it is recorded here as a limitation of the conditioning rather than of the register, which is exact.

## 4 Method

### 4.1 The statistic, named before the attack

The abstract-carrying statistic was fixed before any conditioning was run. It is the warned-minus-control difference in the change of the internal-ratings-based residential real estate defaulted-loan share between 2021Q4 and 2025Q2, conditional on pre-warning boom intensity, which is the selection rule the Board itself applied, and on the starting defaulted-share level.

The two attacks were pre-specified with it. Attack 1 is selection on the boom: warnings target credit-fuelled booms, so any raw contrast confounds the assessment's information with the selection rule, and the differential must be recomputed conditional on the scoreboard-family indicators the Board used. Attack 2 is mean reversion from starting levels: the control group is dominated by countries still running down a legacy stock of defaulted loans, so a contrast in changes is entangled with regression from different starting points, and the differential must be recomputed conditional on the 2021Q4 level. Two further pre-specified robustness requirements accompany them, an experienced-shock conditioning requirement, because identical policy moves delivered different household shocks through different pass-through architectures, and a measurement-system substitution requirement.

Naming the statistic and its attacks before computing either is what disciplines a cross-country contrast of this size against a specification search. It is also, in this case, what converts a positive headline into a null, which is precisely the situation the protocol exists to handle.

### 4.2 The estimator

For country $i$ let $\Delta_i$ be the change in the defaulted share between 2021Q4 and 2025Q2 in percentage points, let $W_i$ be one if country $i$ received any pre-shock residential real estate act and zero otherwise, and let $x_i$ be a vector of conditioners. The estimating equation is

$$ \Delta_i \;=\; \beta_0 \;+\; \beta \, W_i \;+\; x_i^{\top} \gamma \;+\; \varepsilon_i , $$

fitted by ordinary least squares, with $\beta$ the quantity of interest throughout. With no conditioners, $\hat\beta$ is the difference in group means.

Inference is by permutation, not by asymptotic approximation, because $n$ is 24. For the unconditional specification the permutation is a simple relabelling: the warned indicator is permuted across countries and $\hat\beta$ recomputed. For conditioned specifications the permutation follows Freedman and Lane [30], which permutes the part of the outcome that the conditioners do not explain and so preserves the association between the conditioners and the outcome under the null. Writing $\hat\gamma_0$ and $\hat e_i$ for the coefficients and residuals of the reduced regression of $\Delta$ on $x$ alone, each draw forms

$$ \Delta_i^{\pi} \;=\; \hat\beta_{0,0} \;+\; x_i^{\top}\hat\gamma_0 \;+\; \hat e_{\pi(i)} , $$

for a random permutation $\pi$, refits the full model, and records $\hat\beta^{\pi}$. With $B$ draws the two-sided p-value is

$$ p \;=\; \frac{1}{B+1}\left( 1 + \sum_{b=1}^{B} \mathbf{1}\!\left\{ \left| \hat\beta^{\pi_b} \right| \ge \left| \hat\beta \right| \right\} \right) . $$

We use $B = 100{,}000$ seeded draws for every reported p-value. The permutation draws are the only stochastic element anywhere in the pipeline.

Every specification is reported on two scales. On the level scale the outcome is $\Delta_i$ in percentage points, and $\hat\beta$ is a magnitude. On the rank scale the outcome is replaced by its rank among the countries in the estimation sample, and $\hat\beta$ measures displacement in ordering. The two answer different questions, and reporting only the more convenient of them is the standard failure mode of this kind of exercise. Where they disagree, as they do here, the disagreement is the finding.

### 4.3 The conditioner sets

Six specifications are reported, and the set is fixed by the pre-specified attacks rather than chosen after inspection.

S0 is unconditional. S1 implements attack 1 with the two boom conditioners, house price index growth from 2015 to 2021 and the change in household debt to GDP over the same window. S2 implements attack 2 with the 2021Q4 starting defaulted share. S2b is a variant of attack 2 that conditions instead on the pre-window trend in the same series between 2020Q1 and 2021Q4, which captures the direction a country's book was already travelling in without conditioning on the level directly. S3 combines both attacks, with all three conditioners. S4 adds the two experienced-shock conditioners required by the pre-specification, the 2021 to 2024 house price path and the policy-rate rise from December 2021 to its peak.

Three robustness cuts accompany the main table. The first drops the two thin outcome cells, Bulgaria and Hungary. The second replaces the policy rate in S4 with the experienced change in the outstanding-amount mortgage rate between December 2021 and December 2023, which is available for euro area members only and so runs on 15 countries. The third substitutes the survey arrears outcome for the banking outcome throughout, which is the pre-specified measurement-system attack.

Stability is assessed by a leave-one-country-out jackknife on S3, refitting the specification 24 times with each country in turn removed.

### 4.4 Making the null informative

A null claim without a power statement is not a claim, and every null in this paper carries one. For a conditioned specification with estimated standard error $\widehat{\mathrm{se}}(\hat\beta)$, the minimum detectable effect at a two-sided size of 0.05 and 80 per cent power is

$$ \mathrm{MDE} \;=\; \left( z_{0.975} + z_{0.80} \right)\, \widehat{\mathrm{se}}(\hat\beta) \;\approx\; 2.802 \; \widehat{\mathrm{se}}(\hat\beta) . $$

For the unconditional two-sample comparison with group sizes $n_1$ and $n_0$ and pooled outcome standard deviation $s$ the corresponding quantity is

$$ \mathrm{MDE}_{2} \;=\; 2.802 \; s \, \sqrt{ \frac{1}{n_1} + \frac{1}{n_0} } . $$

A null is called informative in this paper only when its minimum detectable effect is small relative to the realised cross-country dispersion of the outcome, so that the estimate excludes differences of a magnitude that actually occurred. It is called uninformative otherwise, and where it is uninformative we say so and refuse to lean on it, which is what happens to the binary arm of the design in Section 5.6.

For rank designs the analogous quantity is the minimum detectable Spearman correlation, computed on the Fisher z scale as

$$ \rho_{\min} \;=\; \frac{ z_{0.975} + z_{0.80} }{ \sqrt{ n - 3 } } , $$

reported without back-transformation, which makes it a slightly conservative statement of the detectable correlation.

### 4.5 Descriptive and supporting statistics

Group contrasts in the outcome and in the selection gradient are reported with exact Mann-Whitney tests and with the Hodges-Lehmann shift estimator [31], the median of all warned-minus-control pairwise differences,

$$ \hat\delta_{\mathrm{HL}} \;=\; \operatorname{median} \left\{ \Delta_i - \Delta_j \;:\; i \in \mathcal{W}, \; j \in \mathcal{C} \right\} , $$

with its distribution-free 95 per cent interval. Binomial proportions carry Wilson intervals [32], which behave properly at the small counts and boundary cases that occur here. Bivariate associations between indicators and realised deterioration are Spearman rank correlations with permutation p-values on the same seeded machinery.

### 4.6 Determinism

The pipeline runs with a fixed seed of zero throughout, in a single ordered sequence of scripts covering the identification gate, the conditioner assembly, the panel build, the named statistic, the two attacks and the supporting findings. The full pipeline was re-run end to end after completion, and every machine-readable results file reproduced byte-identically; every raw input file's sha256 digest matches the data manifest. The only stochastic elements are the seeded permutation draws.

## 5 Results

### 5.1 Finding 1: the pre-specified attack overturns the headline

The unconditional contrast is real, and it is the strongest number the design ever produces. Between 2021Q4 and 2025Q2 the warned countries' defaulted shares moved by a median of +0.02 percentage points against -0.49 for the controls. Both group means are negative, at -0.11 for the warned and -1.11 for the controls, so the honest description is not that warned countries deteriorated while controls improved but that warned countries improved far less. The mean difference is +1.004 percentage points with a standard error of 0.431, an exact Mann-Whitney p of 0.0054, a Hodges-Lehmann shift of +0.64 percentage points with a 95 per cent interval of [+0.19, +1.80], and a label-permutation p of 0.022, on 15 warned countries and 9 controls.

The pre-specified attack was then run. Table 2 reports it.

Table 2. The pre-specified attack on the banking outcome. Freedman-Lane permutation inference, 100,000 seeded draws, on levels and on ranks. Coefficients are the warned-minus-control difference in the 2021Q4 to 2025Q2 change in the defaulted share, in percentage points.

| specification | conditioners | n | beta warned (pp) | se | permutation p | rank permutation p |
|---|---|---:|---:|---:|---:|---:|
| S0 unconditional | none | 24 | +1.004 | 0.431 | 0.022 | 0.005 |
| S1 attack 1, boom | HPI growth 2015-21, household debt/GDP change 2015-21 | 24 | +0.499 | 0.456 | 0.290 | 0.074 |
| S2 attack 2, starting level | defaulted share 2021Q4 | 24 | +0.115 | 0.207 | 0.590 | 0.008 |
| S2b attack 2 variant | pre-window trend 2020Q1-2021Q4 | 24 | +0.569 | 0.416 | 0.191 | 0.039 |
| S3 both attacks | boom and starting level | 24 | -0.020 | 0.208 | 0.924 | 0.062 |
| S4 plus experienced shock | S3, HPI path 2021-24, policy-rate rise | 23 | -0.236 | 0.324 | 0.479 | 0.297 |

The attack outcome is that the contrast is overturned. Each attack alone removes about half the gap, S1 taking it from +1.00 to +0.50 and S2 to +0.12, and together they remove all of it: S3 gives -0.020 percentage points with a standard error of 0.208 and a permutation p of 0.924. No conditioned specification on the level scale comes near significance in either direction, and adding the experienced-shock conditioners in S4 moves the point estimate further below zero rather than restoring it. The leave-one-country-out jackknife on S3 places every one of the 24 estimates inside [-0.12, +0.12] percentage points, with the extremes reached by dropping Lithuania and by dropping Hungary respectively, so the null is not the product of a single influential country.

Table 3 reports the same specifications with the two thin outcome cells removed.

Table 3. The attack excluding the thin cells, Bulgaria (2 banks, 7 million euro) and Hungary (3 banks, 2.2 billion euro).

| specification | n | beta warned (pp) | se | permutation p | rank permutation p |
|---|---:|---:|---:|---:|---:|
| S0 unconditional | 22 | +1.160 | 0.373 | 0.0007 | 0.002 |
| S1 attack 1, boom | 22 | +0.652 | 0.321 | 0.057 | 0.016 |
| S2 attack 2, starting level | 22 | +0.223 | 0.234 | 0.353 | 0.003 |
| S2b attack 2 variant | 22 | +0.276 | 0.399 | 0.500 | 0.036 |
| S3 both attacks | 22 | +0.117 | 0.226 | 0.613 | 0.034 |
| S4 plus experienced shock | 22 | +0.146 | 0.286 | 0.619 | 0.105 |

Dropping the thin cells strengthens the unconditional contrast, to +1.160 with a permutation p of 0.0007, and leaves the conditioned conclusion unchanged: S3 gives +0.117 with a permutation p of 0.613. The euro area subsample with the experienced outstanding-mortgage-rate conditioner in place of the policy rate gives +0.278 with a permutation p of 0.536 on 15 countries. Across every specification that imposes both attacks, in the full sample, the drop-thin sample and the euro subsample, the warned coefficient on the level scale lies between -0.236 and +0.278 percentage points, and the least favourable permutation p for the original positive claim is 0.924.

The single-attack specifications do not settle the question on their own, and we say so. In the drop-thin sample the boom conditioning alone leaves +0.652 percentage points with a permutation p of 0.057, and the same specification in the full sample leaves +0.499 with a p of 0.290. Conditioning on the starting level alone leaves +0.115 and +0.223. It is the combination of the two pre-specified attacks, not either one, that removes the contrast, which is precisely why both were written down in advance rather than one.

The null this leaves behind is informative, and the arithmetic is worth stating explicitly because it is the paper's defence against the Rose and Spiegel versus Frankel and Saravelos question [7, 8, 9]. The conditioned design's minimum detectable effect at 80 per cent power is 0.583 percentage points in the full sample and 0.633 dropping the thin cells, against a realised cross-country outcome standard deviation of 1.117 percentage points. The design can therefore exclude a warned-country excess deterioration of a little over half the realised dispersion of outcomes across Europe, and the estimate it returns is zero. This compares with an unconditional two-sample minimum detectable effect of 1.32 percentage points at the realised group sizes, which is why the conditioning improves precision at the same time as it destroys the point estimate: the confounders were absorbing a great deal of outcome variance.

The standing least-favourable-cut rule applies in both directions, and we apply it in both. For the original positive claim the least favourable conditioned cut is S3 on levels, at -0.020 percentage points with a permutation p of 0.924, and the claim is overturned. For the null claim the least favourable cut is not on the level scale at all but on the rank scale, where a residual ordering signal appears at a permutation p of 0.008 under level-only conditioning in S2, weakens to between 0.034 and 0.062 in the S3 cuts, and disappears in the full specifications, at 0.105 and 0.297, and in the euro subsample at 0.537. That residual is unstable across cuts, has no level-scale counterpart at any specification, and fails to replicate in the second measurement system, where the rank-scale permutation p never falls below 0.126 in any specification. We therefore scope the null claim to the magnitude scale and flag the ordering residual rather than suppressing it. This is the one number a referee could press, and Section 6.4 addresses it directly.

### 5.2 Finding 2: what the warned set was actually selected on

The composition of the warned set is not what the framing of the acts would suggest, and it is the paper's most quotable original number. Table 4 reports the selection gradient.

Table 4. The selection gradient. Warned and control medians with exact Mann-Whitney p-values, on the largest sample available for each indicator.

| indicator | warned median | control median | p | n warned, control |
|---|---:|---:|---:|---|
| HPI growth 2015-21, per cent | +49.3 | +46.9 | 0.521 | 17, 12 |
| household debt/GDP change 2015-21, pp | +1.6 | -3.9 | 0.009 | 16, 13 |
| household debt/GDP level 2021, per cent | 64.3 | 38.0 | 0.030 | 16, 13 |
| defaulted share 2021Q4, per cent | 0.88 | 2.81 | 0.049 | 15, 10 |
| pre-window trend 2020Q1-2021Q4, pp | -0.19 | -0.64 | 0.002 | 15, 10 |
| HPI path 2021-24, per cent | +11.1 | +25.2 | 0.039 | 17, 12 |
| policy-rate rise 2021m12 to peak, pp | +4.5 | +4.5 | 0.377 | 16, 13 |
| outstanding mortgage rate change 2021m12 to 2023m12, pp | +0.51 | +2.47 | 0.045 | 8, 10 |

The warned set was a household-leverage ranking, not a house-price-growth ranking. On the 2015 to 2021 house price boom, the thing the acts are nominally about, the warned and control countries are indistinguishable, at medians of +49.3 against +46.9 per cent with a p of 0.521. On household leverage they separate sharply: warned countries saw their household debt-to-GDP ratio rise by a median of 1.6 percentage points over the same window while controls saw theirs fall by 3.9, at a p of 0.009, and warned countries carried a much higher level of household debt in 2021, at 64.3 against 38.0 per cent of GDP.

Two further gradients matter for how the raw contrast in Section 5.1 should be read, and they cut in the same direction. Warned countries began the window with much cleaner books, at a median defaulted share of 0.88 per cent against 2.81 for controls, and with a much shallower pre-window improvement trend, at -0.19 against -0.64 percentage points. Mechanically, a country at 0.88 per cent has far less room to improve than one at 2.81 per cent, which is the whole content of attack 2. And warned countries then received the milder shock: a subsequent house price path of +11.1 per cent against +25.2 for controls, and, among euro area members, an experienced increase in the outstanding-amount mortgage rate of 0.51 percentage points against 2.47. The policy-rate rise itself is identical across the groups at 4.5 percentage points, which is a direct consequence of most of both groups sharing the single monetary policy, and it is exactly why the experienced-rate conditioner rather than the policy rate is the informative shock measure.

The last point is the one a referee should notice. The warned group received the softer experienced shock, so the unconditional contrast, if anything, understates rather than overstates the selection problem. Had warned countries received the harsher shock, one could argue the raw gap reflected the shock rather than the assessment; as it is, the raw gap survives despite the warned group being shocked less, which means it must be coming from the starting position, which is what the conditioned estimate confirms.

The starting-level strata make attack 2 visible without any modelling at all. Among the 13 countries starting below 1 per cent, the 10 warned move by a median of +0.12 percentage points and the 3 controls by -0.06. Among the 6 starting between 1 and 2.5 per cent, the 4 warned move by -0.10 and the 2 controls by -0.43. Among the 5 starting above 2.5 per cent, the single warned country moves by -2.83 and the 4 controls by -1.86. Within every stratum the warned-control gap is a fraction of the pooled gap, and in the highest stratum it reverses. The pooled contrast is the composition of the strata, not a difference within them.

### 5.3 Finding 3: only the leverage indicator carried predictive content

The horse race asks which of the indicator families the Board itself used actually predicted the 2022 to 2025 record. Table 5 reports Spearman correlations with realised deterioration, on both outcome systems, with permutation p-values.

Table 5. Indicator horse race. Spearman rank correlations with realised deterioration and permutation p-values, on the banking outcome and the arrears outcome.

| indicator | banking rho | p | n | arrears rho | p | n |
|---|---:|---:|---:|---:|---:|---:|
| household debt/GDP change 2015-21 | +0.53 | 0.008 | 24 | +0.29 | 0.139 | 28 |
| household debt/GDP level 2021 | +0.34 | 0.101 | 24 | +0.30 | 0.118 | 28 |
| HPI growth 2015-21 | +0.14 | 0.525 | 24 | +0.04 | 0.838 | 27 |
| defaulted share 2021Q4 | -0.85 | 0.000 | 24 | -0.36 | 0.085 | 24 |
| pre-window trend 2020Q1-2021Q4 | +0.41 | 0.045 | 24 | +0.56 | 0.005 | 24 |
| HPI path 2021-24 | -0.37 | 0.072 | 24 | -0.41 | 0.036 | 27 |
| policy-rate rise | -0.45 | 0.032 | 23 | -0.41 | 0.034 | 27 |
| outstanding mortgage rate change | -0.34 | 0.213 | 15 | +0.01 | 0.960 | 18 |
| BIS household DSR 2021Q4 | +0.39 | 0.215 | 12 | +0.73 | 0.013 | 11 |

Of the scoreboard families, the one that predicted realised deterioration is household credit growth, at rho +0.53 on the banking outcome with a permutation p of 0.008. It survives its own mean-reversion attack: conditioned on the starting defaulted share, the rank-scale Freedman-Lane permutation p is 0.021. House price boom intensity, the family the acts are named after, carried nothing at all, at rho +0.14 with a permutation p of 0.525 on the banking outcome and +0.04 with a p of 0.838 on the arrears outcome. On the arrears outcome the leverage correlation is the same sign but weaker and not individually significant, at +0.29 with a p of 0.139, which is what the wider concept and coarser timing of a household survey would predict and which we report rather than reconcile away.

Three rows in Table 5 are conditioners rather than findings and must be read as such. The dominant correlate of deterioration is the starting defaulted share itself, at rho -0.85, which is largely mechanical reversion and is exactly why attack 2 bites so hard. The negative correlations of the price path and the policy-rate rise with deterioration are composition effects in the same direction: the countries that experienced the biggest subsequent price corrections and the largest rate rises were disproportionately the legacy-improvers, so those variables enter the specifications of Section 5.1 as conditioners and never as substantive results. The debt-service-ratio row runs on 11 or 12 countries and is recorded, not leaned on, notwithstanding its large arrears-side correlation of +0.73.

The correct reading of this table against the outside literature is set out in Section 6.3, and it is a confirmation rather than a discovery. What is specific to this paper is the internal comparison: within the indicator families the assessing institution itself selected, the one with content is the one the outside literature had already identified [10, 15, 16] and the institution's own research had already found dominant [14], and the assessment's incremental information over it, from Section 5.1, is zero.

### 5.4 Finding 4: the intensity design dies under the same conditioning

A natural refinement of the binary design is a dose-response one. Countries received between zero and three acts across the three cohorts, and the number received correlates with realised deterioration at rho +0.544 with a permutation p of 0.007 on the banking outcome, and +0.409 with a p of 0.032 on the arrears outcome. Taken alone, this looks like a stronger result than the binary contrast.

It is not a different result. Conditioned on the same three confounders as S3, on the rank scale with Freedman-Lane inference, the intensity design gives a permutation p of 0.085. The intensity gradient is the same selection gradient in another functional form, since the countries that received repeated acts are the ones whose leverage was highest and rising, and it does not survive the same attack. We report it because a referee will ask for it and because its failure is informative, not because it adds a finding. The minimum detectable Spearman correlation at these sample sizes is 0.61 on the banking outcome and 0.56 on the arrears outcome, which places the raw correlations only marginally inside the detectable range and is a further reason not to build on them.

### 5.5 Finding 5: the second measurement system never shows the contrast

The pre-specified measurement-system substitution fails in the strong sense: the arrears outcome does not reproduce even the unconditional contrast at conventional significance. Warned countries' arrears rates moved by a median of +0.0 percentage points against -0.5 for controls, with a Mann-Whitney p of 0.133 and a Hodges-Lehmann shift of +0.30 percentage points with an interval of [-0.10, +1.00], on 15 warned countries and 13 controls. Table 6 reports the conditioned specifications.

Table 6. The attack on the arrears outcome. Same conditioner sets as Table 2, with the 2021 arrears level in place of the 2021Q4 defaulted share.

| specification | n | beta warned (pp) | se | permutation p | rank permutation p |
|---|---:|---:|---:|---:|---:|
| S0 unconditional | 28 | +0.351 | 0.327 | 0.305 | 0.126 |
| S1 attack 1, boom | 27 | +0.374 | 0.306 | 0.233 | 0.223 |
| S2 attack 2, starting level | 28 | +0.369 | 0.340 | 0.290 | 0.126 |
| S3 both attacks | 27 | +0.453 | 0.295 | 0.140 | 0.133 |
| S4 plus experienced shock | 26 | +0.330 | 0.336 | 0.336 | 0.596 |

No specification moves it, on either scale, with permutation p-values running from 0.126 to 0.596 across the whole table. The two-systems-agree robustness claim is therefore available only for the null, and we state it that way: both measurement systems agree that the conditioned warned-control contrast is indistinguishable from zero, with an arrears-side conditioned minimum detectable effect of 0.826 percentage points. They do not agree on the unconditional contrast, because only one system shows it. A reader who wanted the positive headline to survive would have to explain why it appears in one measurement system and not the other; a reader who accepts the null has two independent systems supporting it.

### 5.6 Finding 6: the binary designs are furniture, and we say so

For completeness, and because the gate that opened this project specified them, the binary contingency designs are reported here and used nowhere. Counting any rise in the defaulted share as deterioration, 8 of 15 warned countries deteriorated, a share of 0.53 with a Wilson interval of [0.30, 0.75], against 1 of 9 controls, a share of 0.11 with an interval of [0.02, 0.43], for a Fisher odds ratio of 9.14 and an exact p of 0.080. At a 25 basis point threshold the counts are 3 of 15, a share of 0.20 with an interval of [0.07, 0.45], against 0 of 9, a share of 0.00 with an interval of [0.00, 0.30], and a Fisher p of 0.266.

The minimum detectable differences in deterioration share at these group sizes are +0.46 and +0.34 respectively. A null in either table is therefore uninformative, since only an enormous difference in deterioration shares could be detected at all, and no claim in this paper rests on them. We record them, mark them uninformative, and move on. Declaring an arm of one's own design uninformative before a referee does is cheap and we recommend it.

### 5.7 Finding 7: the self-defeating-prophecy bound

The obvious defence of the acts against the null is that the warnings worked: countries acted on them, the action prevented distress, and the conditioned contrast is zero because the treatment was administered. This account cannot be identified with these data, but it can be bounded, and the bound is descriptive.

From the Board's own database of national macroprudential measures, whose borrower-based sheet carries 200 measures across 28 countries, 11 of the 18 warned countries had a post-warning borrower-based measure in force by the end of 2022, a share of 0.61 with a Wilson interval of [0.39, 0.80]. The acting countries are Austria, Belgium, the Czech Republic, Finland, France, the United Kingdom, Iceland, Luxembourg, Norway, Sweden and Slovakia; the non-acting are Bulgaria, Germany, Denmark, Croatia, Hungary, Liechtenstein and the Netherlands. The United Kingdom's borrower-based toolkit, the 2014 affordability limits of its Financial Policy Committee, predates its warning, and this is recorded rather than counted as a response.

Among warned countries the acting group shows no lower realised deterioration than the non-acting group. On the banking outcome the medians are +0.06 percentage points for the acting group against -0.04 for the non-acting; on the arrears outcome, +0.30 against -0.20. Both comparisons run in the wrong direction for the self-defeating-prophecy account, and both are on very small groups.

The descriptive record therefore does not support a large warnings-worked explanation of the conditioned null. It does not refute it either, and we do not claim that it does. Adoption of a borrower-based measure is endogenous to national risk and to national politics, which is exactly the object Lepers and Thiemann study [19]: countries that act are countries with something to act on. A negative descriptive contrast between actors and non-actors is therefore consistent both with the measures having no effect and with the measures having an effect that is masked by the selection into acting. This is a bound on the story, never an identified effect, and it is the weakest of the paper's seven findings by design.

## 6 Discussion

### 6.1 What the null means, and what it does not

The finding is not that the warned countries turned out to be safe. It is that, once you condition on the boom and the starting level, warned status carries no additional information about realised deterioration. Those are different statements and the distinction is the whole content of the paper.

A useful way to see it is to ask what a user of the acts would have gained. Suppose a supervisor in December 2021 held the Board's scoreboard, which is public, and also the list of warned countries, which is public. The scoreboard alone would have told her that household leverage growth was the informative indicator, at rho +0.53. Adding the warned list to the scoreboard would have added, on the level scale, an estimated -0.02 percentage points of predictive content with a standard error of 0.21 against a cross-country dispersion of 1.12. The acts, considered as a forecast, were an efficient summary of their own inputs and nothing more. That is the sense in which we say the warnings identified the booms and added no measurable information beyond the indicators they were built on.

This is the macroprudential analogue of Berger, Davies and Flannery's microprudential result [6], and the analogy is close enough to be worth spelling out. Their supervisory ratings encoded information that was largely already in public and market indicators, and were less accurate than market assessments except in the immediate aftermath of an inspection. Our warnings encode information that was already in the published scoreboard. In both cases the assessment is not wrong; it is redundant with respect to its own inputs. In both cases the practical implication is not to stop assessing but to be clear about what the assessment is for, which we take up in Section 6.7.

It is also worth being precise about a limit that is intrinsic to the design rather than incidental. The paper cannot separate the warnings' information from the indicators they were built on, because conditioning on those indicators is what removes the contrast. That is not a flaw in the design; it is the finding, expressed as a limitation. If the acts contained judgement beyond their inputs, and that judgement was informative for the 2022 to 2025 record at a magnitude of half the realised dispersion or more, the design would have found it.

### 6.2 The composition result strengthens the null rather than weakening it

The natural objection to a selection-based null is that the conditioning has thrown away the signal along with the confound. If the assessing institution selected countries on precisely the indicators that predict distress, then conditioning on those indicators mechanically guarantees a null, and the exercise is vacuous.

The composition result in Section 5.2 is the answer, and it has two parts. First, the warned set was not selected on the price boom at all, at a p of 0.521, so conditioning on it costs nothing and the objection cannot apply to the price leg. It was selected on leverage, at a p of 0.009, and conditioning on leverage does absorb signal, but that is a substantive statement rather than a mechanical one: it says the acts were, functionally, a leverage ranking, which is not how they are framed and not what the price-centred assessment reports suggest.

Second, and more decisively, the warned group received the milder shock. Their subsequent house price path was +11.1 per cent against +25.2 for controls, and their experienced outstanding mortgage rate rose by 0.51 percentage points against 2.47. A design in which the treated group receives the softer shock and still shows a raw excess of deterioration is a design in which the raw excess is coming from somewhere other than the shock, and the conditioning identifies where: the starting level. The direction of this asymmetry means the unconditional contrast understates the selection problem, so the objection that conditioning is too aggressive runs against the data rather than with it.

### 6.3 The mechanism half is a confirmation, and is presented as one

The result that household credit growth predicted the 2022 to 2025 record while house price growth did not is not new in general form. Jorda, Schularick and Taylor established mortgage credit as the crisis-relevant margin of the modern credit cycle [16]; Mian, Sufi and Verner established that rises in household debt to GDP predict subsequent macroeconomic deterioration across 30 countries [10]; Greenwood, Hanson, Shleifer and Sorensen established that credit growth combined with asset price growth raises crisis probability sharply [15]. Inside the assessing institution's own lineage the same fact was already known: Bengtsson, Grothe and Lepers built the monitoring framework around household leverage among other families [2], and Behn, Detken, Peltonen and Schudel found domestic and global credit growth the strongest predictors in a European early-warning model with house prices as complements [14].

We claim only three specific things over that base. The horse race is internal to the assessing institution's own indicator families rather than to a researcher-chosen set, which is what makes it an audit. The outcome is a bank-reported residential default share rather than a crisis dummy, which is a finer and more direct measure of the distress the acts were about. And, on this episode and this outcome, the two legs of the Greenwood and co-authors combination separate completely, with the credit leg at rho +0.53 and the price leg at +0.14, rather than acting jointly. We would not over-read the separation from 24 countries and one episode. We would read it as consistent with the priority the literature already assigns to the credit margin, and as an argument that a real-estate vulnerability assessment framed around overvaluation is framed around the wrong leg.

Against the evaluation criteria set out by Drehmann and Juselius [17], this exercise satisfies some and not others. It has a fixed, policy-relevant horizon of three and a half years and a single realised episode, so it speaks to signal content at that horizon but says nothing about timing stability across episodes, and it is not an evaluation of an indicator's general early-warning performance in the sense that Banbula and Rutkowski or Drehmann and Juselius intend [17, 18]. We mark the boundary rather than blur it.

### 6.4 The rank-scale residual, stated plainly

The one number in this paper that a referee should press is the rank-scale ordering residual, and we would rather press it ourselves.

Early-warning tools are conventionally judged on rank-ordering performance, which is the standard implied both by the signal-extraction approach in the Board's own monitoring framework [2] and by the evaluation criteria in Drehmann and Juselius [17]. A null scoped to the magnitude scale, while an ordering residual flickers on the rank scale, is therefore the vulnerable seam of the paper, and pretending otherwise would be dishonest.

The residual is as follows. Under level-only conditioning in S2, the rank-scale permutation p is 0.008, and in the drop-thin variant of the same specification it is 0.003. In the combined S3 specification it weakens to 0.062 in the full sample and 0.034 dropping the thin cells. In the full S4 specifications it vanishes, at 0.297 and 0.105, and in the euro subsample at 0.537. In the arrears measurement system it never appears at all, with rank permutation p-values from 0.126 to 0.596 across every specification. It has no level-scale counterpart anywhere: at the S2 specification where the rank p is 0.008 the level coefficient is +0.115 percentage points with a permutation p of 0.590.

The honest reading is that there may be a weak residual tendency for warned countries to sit slightly higher in the ordering of deterioration than their conditioners alone would predict, that it is not robust to the choice of conditioner set or of measurement system, and that if it is real it is small enough to leave no detectable magnitude. The claim we make is therefore explicitly scoped: on the magnitude scale, and at the resolution this design achieves, the warned-control contrast is zero. On the ordering scale we make no claim in either direction, and we report the residual so that a better-powered study can settle it. A longer horizon, more countries, or an outcome measure with less mechanical reversion would all help.

### 6.5 The policy-response bound, and why it stays a bound

Section 5.7 reports that 11 of 18 warned countries had a post-warning borrower-based measure in force by the end of 2022, and that the acting group shows no lower realised deterioration than the non-acting group. It would be easy, and wrong, to read this as evidence that the measures did not work.

Lepers and Thiemann's analysis of pathways to macroprudential action and inaction across 17 European Union countries [19] makes the reason plain: the decision to act is a function of national vulnerability, national institutional configuration and national politics, so acting and non-acting countries are not comparable and the direction of the selection is towards action where risk is higher. A raw comparison of outcomes between actors and non-actors is therefore uninformative about the measures' effect in either direction. We report it because the self-defeating-prophecy account is the first thing a defender of the acts will raise, and because a bound is better than silence, but the correct summary is that the descriptive record does not support a large warnings-worked explanation of the null and cannot rule out a modest one.

### 6.6 What the design cannot support

Four limits are stated as such and none of them is repairable within this data.

The horizon ends at 2025Q2. The 2021 cohort of acts is being evaluated over three and a half years, and the design cannot decide whether those warnings would predict distress over a longer window. Mortgage distress is slow, fixed-rate resets continue to arrive, and a follow-up on the same design in five years would be a different and possibly more informative test.

The outcome is a proxy. The counterparty-country cell aggregates the transparency-exercise sample of banks rather than the national banking system, the standardised leg carries no defaulted-by-country split so the measure is internal-ratings-based only by construction, and forbearance conventions vary within the harmonised default definition. Two country cells are thin, and every table is shown with and without them.

The sample is 24 countries on the primary leg. All inference here is exact or permutation-based and no asymptotic p-value is load-bearing, but no amount of correct inference manufactures power that the European Economic Area does not contain. This is the binding constraint on the whole genre, and it is why the minimum detectable effect is reported everywhere rather than only where it is flattering.

The conditioning uses current-vintage indicator series rather than the as-of-warning dashboard values, with the vintage documents held as evidence but not used numerically. For slow-moving stock indicators this is a second-order concern, and it is flagged in Section 3.4 rather than resolved.

Finally, and most importantly, warned status is selected rather than assigned. Every statement in this paper is measurement and validation. No causal claim is load-bearing anywhere, and the policy-response result is explicitly a bound.

### 6.7 Implications for macroprudential practice

Three implications follow, and each is modest.

The first concerns what a warning is for. If an issued act is an efficient summary of a public scoreboard, then its value cannot lie in its predictive content, because there is none beyond the scoreboard. It may lie somewhere else entirely: in coordination, in giving a national authority external cover for a domestically costly measure, in creating a documented record that makes later inaction attributable. Those are real functions and this paper says nothing against them. What it says is that they should be the stated purpose, because the predictive claim, on this episode, does not survive.

The second concerns which leg of the assessment carries the content. The vulnerability assessments and their public framing are organised heavily around overvaluation and price dynamics. On this episode and this outcome, price dynamics carried nothing and leverage carried everything, which is what the institution's own research had already found [14] and what the wider literature says [10, 15, 16]. An assessment framework that weights the price leg heavily is weighting the leg with no measured content for realised mortgage distress at this horizon.

The third concerns evaluation itself. There is currently no routine ex-post confrontation of issued macroprudential acts with outcomes. The Board's follow-up machinery assesses compliance thoroughly [3] and its only public ex-post reflection on any warning is qualitative and concerns a different instrument [4]. The exercise conducted here is cheap: it took a public register, an open bank-reporting panel, three open statistical APIs, and a pre-specified attack. Nothing prevents it being run as a standing exercise, and running it as a standing exercise would be worth more than any single result it produced, including this one.

## 7 Conclusion

We took 26 issued, dated, country-specific legal acts on residential real estate vulnerabilities and confronted them with the outcome record they were meant to anticipate. The warned countries did deteriorate more than the unwarned controls, by 1.00 percentage points of defaulted share with a label-permutation p of 0.022. The two attacks specified before that estimate was computed, selection on the pre-warning boom and mean reversion from starting levels, remove the whole of it, to -0.02 percentage points with a permutation p of 0.92, with every leave-one-country-out estimate within 0.12 percentage points of zero and no conditioned level-scale specification anywhere near significance in either direction.

That null is informative rather than merely unrejected. Its minimum detectable effect of 0.58 percentage points, 0.63 dropping the thin cells and 0.83 in the independent arrears system, sits at roughly half the realised cross-country dispersion of 1.12 percentage points, so the design excludes a warned-country excess deterioration of half the spread that actually occurred. An unstable rank-scale ordering residual, at permutation p between 0.034 and 0.062 in the combined specifications, absent in the full specifications and absent throughout the second measurement system, is reported and not claimed; the null is scoped to the magnitude scale.

The mechanism completes the account. The warned set was a household-leverage ranking rather than a house-price ranking, indistinguishable from controls on the 2015 to 2021 boom at a p of 0.521 but strongly selected on rising leverage at 0.009, on clean starting books at 0.049, and on a milder subsequent price path and experienced mortgage-rate shock at 0.039 and 0.045. Of the scoreboard families the assessing institution itself used, only household debt-to-GDP change carried predictive content for the realised record, at rho +0.53 and surviving its own reversion attack at 0.021, while house price boom intensity carried nothing at +0.14. That ranking of the two legs is a confirmation of an established result, transported into the institution's own indicator set and onto a bank-reported default outcome, not a discovery.

The proposition the paper establishes is old in its microprudential form and unoccupied in its macroprudential one: an official assessment can add no incremental predictive content over the public indicators on which it was built. On the acts examined here, over this window, at a resolution of half the realised cross-country dispersion, it did not. The warnings identified the booms. They added nothing beyond the indicators they were built on.

## References

[1] European Systemic Risk Board (2016, 2019, 2021). Warnings and Recommendations on medium-term vulnerabilities in the residential real estate sector. ESRB/2016/05 to ESRB/2016/12 (adopted 22 September 2016, published 28 November 2016); ESRB/2019/04 to ESRB/2019/09 and ESRB/2019/10 to ESRB/2019/14 (adopted 27 June 2019, published 23 September 2019); ESRB/2021/10 to ESRB/2021/16 (adopted 2 December 2021, published 2 December 2021 and 11 February 2022). European Systemic Risk Board, Frankfurt. https://www.esrb.europa.eu/mppa/warnings/html/index.en.html and https://www.esrb.europa.eu/mppa/recommendations/html/index.en.html

[2] Bengtsson, E., Grothe, M., and Lepers, E. (2020). Home, safe home: Cross-country monitoring framework for vulnerabilities in the residential real estate sector. Journal of Banking and Finance, 112, 105268. https://doi.org/10.1016/j.jbankfin.2017.12.006 (earlier as ECB Working Paper 2096, 2017).

[3] European Systemic Risk Board (2024). Follow-up report on vulnerabilities in the residential real estate sectors of the EEA countries. European Systemic Risk Board, Frankfurt, February 2024. https://www.esrb.europa.eu/pub/pdf/reports/esrb.report.vulnerabilitiesresidentialrealestatesectors202402~df77b00f9a.en.pdf

[4] Lagarde, C. (2023). The ESRB's first general warning one year on. Speech, European Systemic Risk Board, 16 November 2023 (also BIS Review r231120d). https://www.esrb.europa.eu/news/speeches/date/2023/html/esrb.sp231116~056c402992.en.html

[5] Zhane, K. (2026). Backtesting a Supervisory Climate Stress Test: A Validation Protocol and the Endogenous-Policy Blind Spot in Sectoral Credit Rankings. Companion working paper (UK-8), PhD-by-publication programme. Working paper.

[6] Berger, A. N., Davies, S. M., and Flannery, M. J. (2000). Comparing Market and Supervisory Assessments of Bank Performance: Who Knows What When? Journal of Money, Credit and Banking, 32(3, part 2), 641-667. https://doi.org/10.2307/2601200

[7] Rose, A. K., and Spiegel, M. M. (2012). Cross-country causes and consequences of the 2008 crisis: Early warning. Japan and the World Economy, 24(1), 1-16. https://doi.org/10.1016/j.japwor.2011.11.001

[8] Rose, A. K., and Spiegel, M. M. (2011). Cross-country causes and consequences of the crisis: An update. European Economic Review, 55(3), 309-324. https://doi.org/10.1016/j.euroecorev.2010.12.006

[9] Frankel, J., and Saravelos, G. (2012). Can leading indicators assess country vulnerability? Evidence from the 2008-09 global financial crisis. Journal of International Economics, 87(2), 216-231. https://doi.org/10.1016/j.jinteco.2011.12.009

[10] Mian, A., Sufi, A., and Verner, E. (2017). Household Debt and Business Cycles Worldwide. The Quarterly Journal of Economics, 132(4), 1755-1817. https://doi.org/10.1093/qje/qjx017

[11] European Systemic Risk Board (2019). Methodologies for the assessment of real estate vulnerabilities and macroprudential policies. European Systemic Risk Board, Frankfurt, September 2019.

[12] European Systemic Risk Board (2019). Vulnerabilities in the residential real estate sectors of the EEA countries. European Systemic Risk Board, Frankfurt, September 2019.

[13] European Systemic Risk Board (2022). Vulnerabilities in the residential real estate sectors of the EEA countries. European Systemic Risk Board, Frankfurt, February 2022.

[14] Behn, M., Detken, C., Peltonen, T., and Schudel, W. (2017). Predicting Vulnerabilities in the EU Banking Sector: The Role of Global and Domestic Factors. International Journal of Central Banking, 13(4), 147-189 (also ESRB Working Paper 29, November 2016).

[15] Greenwood, R., Hanson, S. G., Shleifer, A., and Sorensen, J. A. (2022). Predictable Financial Crises. The Journal of Finance, 77(2), 863-921. https://doi.org/10.1111/jofi.13105

[16] Jorda, O., Schularick, M., and Taylor, A. M. (2016). The great mortgaging: housing finance, crises, and business cycles. Economic Policy, 31(85), 107-152. https://doi.org/10.1093/epolic/eiv017

[17] Drehmann, M., and Juselius, M. (2014). Evaluating early warning indicators of banking crises: Satisfying policy requirements. International Journal of Forecasting, 30(3), 759-780. https://doi.org/10.1016/j.ijforecast.2013.10.002

[18] Banbula, P., and Rutkowski, A. (2025). When and at What Level? Calibration of the Countercyclical Capital Buffer Using Early Warning Models. The Quarterly Journal of Finance, 15(1), 2550003. https://doi.org/10.1142/s201013922550003x

[19] Lepers, E., and Thiemann, M. (2024). Taming the real estate boom in the EU: Pathways to macroprudential (in)action. Regulation and Governance, 18(2), 513-533. https://doi.org/10.1111/rego.12529

[20] Valderrama, L., Gorse, P., Marinkov, M., and Topalova, P. (2023). European Housing Markets at a Turning Point: Risks, Household and Bank Vulnerabilities, and Policy Options. IMF Working Paper 2023/076, International Monetary Fund. https://doi.org/10.5089/9798400237782.001

[21] Ramadiah, A., Fricke, D., and Caccioli, F. (2022). Backtesting macroprudential stress tests. Journal of Economic Dynamics and Control, 137, 104333. https://doi.org/10.1016/j.jedc.2022.104333

[22] European Banking Authority (2020 to 2025). EU-wide Transparency Exercise, full database. Vintages autumn 2020 to 2025. European Banking Authority, Paris. https://www.eba.europa.eu/risk-and-data-analysis/risk-analysis/eu-wide-transparency-exercise

[23] Eurostat (2026). Arrears on mortgage or rent payments (ilc_mdes06). EU statistics on income and living conditions. Open dissemination API. https://ec.europa.eu/eurostat/databrowser/view/ilc_mdes06

[24] Eurostat (2026). House price index, annual data (prc_hpi_a), 2015 = 100. Open dissemination API. https://ec.europa.eu/eurostat/databrowser/view/prc_hpi_a

[25] Eurostat (2026). Private sector debt, consolidated: household debt as a percentage of GDP (tipspd22), macroeconomic imbalance procedure scoreboard. Open dissemination API. https://ec.europa.eu/eurostat/databrowser/view/tipspd22

[26] Bank for International Settlements (2026). Central bank policy rates (WS_CBPOL); debt service ratios for the private non-financial sector, households (WS_DSR); total credit to the non-financial sector, households (WS_TC); selected residential property prices (WS_SPP). BIS Data Portal API. https://stats.bis.org/

[27] European Central Bank (2026). MFI interest rate statistics (MIR): annualised agreed rate on outstanding amounts, lending to households for house purchase. ECB Data Portal API. https://data.ecb.europa.eu/

[28] European Systemic Risk Board (2026). Overview of national macroprudential measures. Borrower-based measures sheet. European Systemic Risk Board, Frankfurt. https://www.esrb.europa.eu/national_policy/shared/pdf/esrb.measures_overview_macroprudential_measures.xlsx

[29] European Systemic Risk Board (2016, 2019, 2021). ESRB Risk Dashboard and statistical annexes, issues of 29 September 2016, 4 July 2019 and 9 December 2021. European Systemic Risk Board, Frankfurt. https://www.esrb.europa.eu/pub/rd/html/index.en.html

[30] Freedman, D., and Lane, D. (1983). A Nonstochastic Interpretation of Reported Significance Levels. Journal of Business and Economic Statistics, 1(4), 292-298.

[31] Hodges, J. L., and Lehmann, E. L. (1963). Estimates of Location Based on Rank Tests. The Annals of Mathematical Statistics, 34(2), 598-611.

[32] Wilson, E. B. (1927). Probable Inference, the Law of Succession, and Statistical Inference. Journal of the American Statistical Association, 22(158), 209-212.

## Appendix

### Appendix A. Leave-one-country-out jackknife on specification S3

Table A1 reports the warned coefficient from specification S3 when each country in turn is removed from the estimation sample. The full-sample estimate is -0.020 percentage points.

Table A1. Jackknife estimates of the warned coefficient, S3, in percentage points.

| country dropped | S3 beta | country dropped | S3 beta | country dropped | S3 beta |
|---|---:|---|---:|---|---:|
| AT | -0.049 | FR | -0.015 | NO | +0.001 |
| BE | -0.017 | GB | -0.050 | PL | +0.062 |
| BG | -0.022 | HU | +0.120 | PT | +0.021 |
| CZ | -0.011 | IE | +0.054 | RO | +0.045 |
| DE | -0.021 | IT | -0.092 | SE | -0.012 |
| DK | -0.080 | LT | -0.120 | SK | -0.019 |
| EE | -0.083 | LU | -0.038 | | |
| ES | +0.011 | LV | -0.034 | | |
| FI | -0.023 | NL | -0.030 | | |

The range is [-0.120, +0.120], reached by dropping Lithuania and Hungary respectively. No single country moves the estimate more than 0.14 percentage points from the full-sample value, and no jackknife estimate approaches the conditioned minimum detectable effect of 0.583 percentage points.

### Appendix B. Starting-level strata

Table A2 shows the outcome by starting-level stratum without any modelling, which is the visible form of attack 2.

Table A2. Median change in the defaulted share 2021Q4 to 2025Q2 by 2021Q4 starting-level stratum, percentage points.

| stratum, defaulted share 2021Q4 | warned n | warned median | control n | control median |
|---|---:|---:|---:|---:|
| at or below 1 per cent | 10 | +0.12 | 3 | -0.06 |
| above 1 and at or below 2.5 per cent | 4 | -0.10 | 2 | -0.43 |
| above 2.5 per cent | 1 | -2.83 | 4 | -1.86 |

The warned members of the low stratum are Bulgaria, the Czech Republic, Germany, Denmark, France, Luxembourg, the Netherlands, Norway, Sweden and Slovakia; its controls are Estonia, Lithuania and Latvia. The middle stratum contains Austria, Belgium, Finland and the United Kingdom as warned, and Poland and Portugal as controls. The high stratum contains Hungary as the only warned country against Spain, Ireland, Italy and Romania as controls. The single-country cell in the high stratum is why the strata are reported as a visualisation of the confound rather than as an estimation strategy, and why the conditioning in Table 2 is regression-based.

### Appendix C. Reproduction

The pipeline runs with a fixed seed of zero in a single ordered sequence: the identification gate, the conditioner and policy-response assembly, the panel build, the named statistic, the two attacks and the supporting findings, with shared estimation helpers. Machine-readable outputs are written for the gate, the conditioner assembly, the panel, the headline, the attack and the supporting findings, and the complete printed run is preserved. The pipeline was re-run end to end after completion and every results file reproduced byte-identically; every raw input file's sha256 digest matches the data manifest. The only stochastic elements are the seeded permutation draws, at 100,000 per test.
