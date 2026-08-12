# Did the Warnings Warn? An Outcome Backtest of the ESRB's Residential Real Estate Acts, and the Specification Space It Cannot Escape

Target journal: Journal of Financial Stability (ladder: Journal of Banking and Finance, International Journal of Forecasting)
Manuscript type: Full-length research article
Status: Draft for submission. All reported figures are produced by a deterministic seeded pipeline on open European Systemic Risk Board, European Banking Authority, Eurostat, European Central Bank and Bank for International Settlements data, and are frozen in the project results file.

Kieran Zhane
Independent Author
kieranzhane@gmail.com

## Abstract

Between 2016 and 2021 the European Systemic Risk Board issued 26 dated, country-specific residential real estate acts across 18 countries, immediately before the sharpest tightening in the euro area's history. We confront those acts with the realised outcome record and report what the confrontation can and cannot settle. Three things it settles. The register is exact: 26 acts, three cohorts, 18 warned countries against 13 unwarned European controls, with zero discrepancies against the published index under an attack that deletes acts and rewrites titles. On a constant-composition panel of banks reporting at both endpoints, warned countries' internal-ratings-based residential defaulted share moved 0.895 percentage points worse than controls between 2021Q4 and 2025Q2 (label-permutation p 0.00908, 15 warned against 9 controls), and no contrast of that size appears in the independent Eurostat arrears system (0.579 percentage points, p 0.10179). The design has power: a simulated injection-recovery curve recovers a warned-country effect of 0.58 percentage points 81.5 per cent of the time at a size of 0.072. What the record cannot settle is the conditioned contrast. Deriving the specification space from the pipeline's own source and evaluating every admissible cell, the conditioned warned coefficient runs from -0.9235 to +5.0839 percentage points over 23,744 evaluable specifications, and from -0.5962 to +1.5519 within the 247 cells of the published window alone, with permutation p below 0.05 at both ends of that range. A one-at-a-time robustness star reaches 0.52 per cent of the space. The event window, the horizon and the reporting-bank floor were fixed as module-level constants and never swept; they are dimensions, not settings. The sign of the conditioned answer is a property of the specification rather than of the data, and we publish the bound rather than a point.

## 1 Introduction

Between September 2016 and December 2021 the European Systemic Risk Board issued 26 country-specific legal acts on medium-term vulnerabilities in the residential real estate sector: eight warnings in 2016 to Austria, Belgium, Denmark, Finland, Luxembourg, the Netherlands, Sweden and the United Kingdom; five warnings and six recommendations in 2019 to the Czech Republic, Germany, France, Iceland and Norway, and to the 2016 cohort; and five warnings and two recommendations adopted in December 2021 to Bulgaria, Croatia, Hungary, Liechtenstein and Slovakia, and to Austria and Germany [1]. Taken together they are a complete, public, dated ranking of European housing-credit risk, produced by the institution charged with producing it, and every one of them pre-dates the 2022 tightening. Within a year of the last adoption, policy rates across the region rose by four and a half percentage points, house prices turned, and the distress the acts named became observable.

That sequence makes an unusual thing possible. Almost everything written about early-warning machinery evaluates a model, an indicator, or a compliance record. Very little evaluates the act. The framework that produced these particular acts is published and well documented [2], and the Board's own follow-up reporting on the same acts is extensive, but it asks whether national authorities responded appropriately, not whether the underlying risk assessment was borne out [3]. The single public ex-post reflection by the institution on any of its own warnings is a qualitative one-year-on assessment of a different instrument, the September 2022 general warning, with no control group and no data [4]. The outcome confrontation is the unwritten half, and it is now decidable in part.

This paper writes it, and reports honestly on which part is decidable. We take the issued acts as given, define a warned set of 18 countries and an unwarned European control set of 13, and ask whether the warned countries went on to deteriorate more on realised mortgage-credit distress between the fourth quarter of 2021 and the second quarter of 2025. The primary outcome is the change in the defaulted share of internal-ratings-based retail exposures secured by residential immovable property, by counterparty country, in the European Banking Authority's transparency panel. A second, methodologically independent measurement system, the Eurostat survey series on arrears on mortgage or rent payments, is carried alongside.

The exercise is designed around one obvious problem. Warnings target credit-fuelled booms, so warned status is chosen, not assigned. Any raw warned-versus-unwarned contrast therefore confounds whatever information the assessment carried with the rule used to select the countries assessed. In addition, the unwarned control set is dominated by countries still working down a legacy stock of defaulted loans from the previous crisis, so a contrast in changes is also entangled with mean reversion from different starting levels. Both confounds were named, and the conditioning that would test them was written down, before any estimate was produced. The protocol, in which the attack on the abstract-carrying statistic is specified and executed before any defence of it is offered, and in which every attack must carry a construction on which the claim is false and a construction on which it is true, is transferred from a companion backtest of a supervisory climate stress test in the same programme [5].

The protocol did something to this paper that it was designed to do and that authors rarely report. An earlier draft of this manuscript carried a headline null: conditioning on the pre-warning boom and on the 2021Q4 starting level, the warned coefficient was -0.02 percentage points with a permutation p of 0.92, and that null was presented as bounded and informative. Two independent things then happened. The attack registered against that null could not discriminate: run on a construction built so that the claim is true, it returned a rejection on 17 of 21 seeds, which makes it inadmissible under the protocol's two-sided gate and makes the claim untestable by it. And when the specification space was derived programmatically from the pipeline's own source rather than explored one knob at a time, the same coefficient was found to run from -0.9235 to +5.0839 percentage points across 23,744 evaluable specifications. The published -0.02 was one cell. Neither fact was visible from inside the earlier design, and both are reported here in place of the claim they removed.

What survives is narrower and, we think, more useful. Three claims are certified by attacks that could have failed and did not. The register is exact. The unconditional contrast is real and is not an artefact of changing bank composition, while the independent arrears system shows nothing of that size. And the design has the power to recover an effect of the size at issue, established by simulation rather than by an identity in the fitted standard error. Against those three, the conditioned question is answered by a bound rather than by a point, and the bound is wide enough to contain both signs.

The methodological content of that last sentence is general, and it is why this paper belongs in a journal that publishes backtests. Robustness in this literature is conventionally reported as a star: a base specification, then one knob moved at a time, with the extremes of those sweeps offered as though they bounded the family. Leamer's objection to fragile inference in economics is the ancestor of the point [6], and specification-curve analysis is its modern instrument [7]. Neither is routinely applied to macroprudential validation. What we add is a mechanical version: the space is derived from the analysis code by inspection rather than typed by the analyst, every admissible cell is evaluated, and every extreme is published with the machine descriptor of the cell that produced it. The exercise cost minutes of compute and it moved the paper's central claim.

Section 2 places the exercise. Section 3 describes the data. Section 4 sets out the estimator, the admissibility gate and the envelope construction. Section 5 reports the three certified findings, the envelope, and the four claims the registered attacks could not test. Section 6 discusses what this leaves.

## 2 Related work and position

### 2.1 The object and its published framework

The acts audited here were produced inside a documented methodology. Bengtsson, Grothe and Lepers set out the cross-country residential real estate monitoring framework of the ESRB and ECB lineage, with composite indicators of overvaluation, household leverage, lending standards and bank exposure, signal-tested against historical episodes of real-estate-related banking stress [2]. Two of the three authors were Board or Bank staff, and this is in substance the published methodology behind the indicator families that produced the warned list. The Board's own statement of its assessment methodology [8] and the accompanying vulnerability assessment reports that carried the 2019 and 2021 act cohorts [9, 10] complete the documentary record.

The Board's in-house research had also already built the multivariate counterpart. Behn, Detken, Peltonen and Schudel estimated an early-warning model on 23 European countries and found global and domestic credit growth the strongest predictors, with house price growth and bank capitalisation entering as complements [11]. This matters for how the indicator material in this paper should be read: the institution's own research knew that credit growth dominates before any of these acts were issued, so nothing in Section 5 about the relative content of the indicator families could be a discovery even if the attack registered against it had been admissible.

What none of this literature does is confront the issued acts with outcomes. The Board's February 2024 follow-up report re-assesses stock and cyclical vulnerabilities as of November 2023 and rates each national policy mix appropriate or otherwise; it contains no warned-versus-unwarned comparison of realised defaults, arrears or non-performing loans [3]. The same object, an orthogonal question. We searched for an academic or official outcome backtest of these acts in English, German and French, across the Board's own publication register, the European Central Bank, the International Monetary Fund, the Bank for International Settlements, Crossref, RePEc and Google Scholar over the 2022 to 2026 window, and found none. That search has no falsification condition expressible as a number on this data, so it is reported as a search and not as a priority claim.

### 2.2 What an outcome backtest of issued acts can and cannot settle

The canonical cross-country null belongs to Rose and Spiegel, who tested a very large set of candidate pre-crisis vulnerability indicators against the cross-country incidence of the 2008 crisis and concluded against the accuracy of early-warning systems [12, 13]. Frankel and Saravelos are the counterpoint on the same episode: reserves and past real appreciation do show consistent, statistically significant leading-indicator power for 2008 to 2009 crisis incidence [14]. The pair defines the standing referee question for any cross-country exercise of this kind, which is whether a null is a finding or an artefact of a small, noisy cross-section.

This paper's answer to that question is not the one the earlier draft gave. The earlier draft answered it with an algebraic power statement computed from the fitted standard error of the very specification whose null it was defending. That construction is an identity: it cannot fail, and it says nothing about whether the specification was the right one. It has been withdrawn. In its place Section 5.3 reports a simulated injection-recovery curve, which can fail and which does fail on a deliberately confounded control. And Section 5.4 reports the property that the algebraic statement was hiding, which is that the conditioned coefficient is not stable across the specification space at all.

Berger, Davies and Flannery are the closest older template for the substantive question, having tested whether confidential supervisory assessments of bank performance carry information beyond market and public indicators and found supervisory assessments substantially less accurate than market assessments except immediately after an inspection [15]. We cite them as positioning and nothing more. The general proposition that official assessments add nothing beyond their own inputs is not something 24 countries and one episode can establish, and the earlier draft's transfer of that proposition to macroprudential country warnings has been withdrawn with the null it rested on.

### 2.3 The mechanism literature, and why it enters as background

Greenwood, Hanson, Shleifer and Sorensen show that the joint combination of rapid credit growth and rapid asset price growth over three years raises the probability of a subsequent crisis to roughly 40 per cent against roughly 7 per cent in normal times, in the household and business sectors alike [16]. Mian, Sufi and Verner show that rises in household debt to GDP predict lower subsequent growth and higher unemployment across 30 countries, and that professional forecasters systematically over-predict at the end of household debt booms [17]. Jorda, Schularick and Taylor establish mortgage credit as the crisis-relevant margin of the modern credit cycle across a long historical panel [18].

In the earlier draft, an indicator horse race internal to the Board's own scoreboard families was offered as an episode-specific confirmation of that literature. The attack registered against it proved inadmissible, for a reason computed and reported in Section 5.5: a Holm correction across nine indicators demands a smallest raw conditioned p below 0.0056, which an outcome generated from leverage alone at a Spearman correlation of 0.53 on 24 countries does not reach in most draws, so the attack rejects a true claim more often than not. The correlations are therefore reported as diagnostics and carry no claim in this paper. The evaluation standard for a horse race of this kind is set by Drehmann and Juselius, who specify the timing, stability and loss-function criteria an early-warning indicator must satisfy [19], and by Banbula and Rutkowski on calibration of the countercyclical capital buffer [20]. We do not meet those standards here and do not claim to.

### 2.4 Policy response, forward simulation and the validation genre

The only academic study that takes the European residential real estate warning apparatus itself as its object is Lepers and Thiemann, a fuzzy-set qualitative comparative analysis across 17 European Union countries of why some national authorities acted countercyclically on housing and others did not, with the Board's warnings in the frame [21]. Their dependent variable is policy action, not realised distress. Their central point, that adoption of a borrower-based measure is endogenous to national risk and national politics, is why the earlier draft's descriptive comparison of acting against non-acting warned countries has been withdrawn rather than reported as a bound: no computation on this data has an output that would refute it, which under the protocol makes it an untestable confound rather than a finding.

Valderrama, Gorse, Marinkov and Topalova quantify European household and bank vulnerability to the 2022 rate and cost-of-living shock using household finance and living-conditions microdata, with baseline and adverse simulations of the share of stretched households [22]. Same countries, same shock, adjacent data, but a forward simulation of who could get into trouble rather than an ex-post confrontation of who did, and no warned-versus-unwarned design. Ramadiah, Fricke and Caccioli supply the genre template for validating macroprudential machinery, backtesting fire-sale contagion stress-test models against historical bank data [23], but their object is a researcher's model rather than an authority's published act, and their design has no country dimension.

### 2.5 Position, stated narrowly

The paper contributes an audit object, a protocol result and a bound. The audit object is a set of issued legal acts treated as decisions and confronted with the record they were meant to anticipate, which we have not found done elsewhere and which we report as a search rather than as a priority. The protocol result is that four of eight registered attacks on this paper's own claims proved incapable of returning a pass on a construction where the claim is true, and that reporting them as untestable is more informative than reporting the claims as surviving. The bound is the envelope of Section 5.4.

Three things are explicitly not claimed. Nothing here is a discovery about which indicator family predicts distress [11, 16, 17, 18]. Nothing here establishes a general proposition about official assessments [15]. And nothing here is causal: warned status is selected, not assigned.

## 3 Data

Every series used here is open. Every file was retrieved by direct download with no registration, no account and no paywall of any kind, and byte counts, source URLs and sha256 digests for each are recorded in the project data manifest. Table 1 lists the sources and the role each plays.

Table 1. Data sources and roles. Coverage is the span used in this paper, not the full published span.

| role | source | series used | coverage used |
|---|---|---|---|
| audit object | ESRB warnings and recommendations on residential real estate [1] | 26 country-specific acts with identifier, instrument, adoption date, publication date and country | 2016, 2019 and 2021 cohorts |
| primary outcome | EBA EU-wide Transparency Exercise, full database [24] | IRB retail exposures secured by immovable property (exposure class 406), original exposure and of-which-defaulted, by counterparty country, aggregated across reporting banks | 22 quarters 2020Q1 to 2025Q2, 26 counterparty countries, 544 country-quarter cells |
| second outcome | Eurostat EU-SILC, arrears on mortgage or rent payments (ilc_mdes06) [25] | share of population in arrears, by country and survey year | 2021 base to 2025 endpoint, 28 countries |
| boom and price path | Eurostat house price index, annual (prc_hpi_a) [26] | nominal HPI, 2015 = 100 | 2015, 2021 and 2024 |
| leverage | Eurostat MIP scoreboard household debt, consolidated (tipspd22) [27] | household debt as a percentage of GDP | 2015 and 2021 |
| leverage and price fill | BIS total credit to households (WS_TC) and selected residential property prices (WS_SPP) [28] | household credit as a percentage of GDP for GB and NO; nominal residential property price index for GB | 2015, 2021 and 2024 |
| experienced rate shock | ECB MFI interest rate statistics (MIR) [29] | outstanding-amount annualised agreed rate on lending to households for house purchase | December 2021 to December 2023, euro area members |
| universal rate shock and debt service | BIS central bank policy rates (WS_CBPOL) and household debt service ratios (WS_DSR) [28] | monthly policy rate; household and non-profit debt service ratio | December 2021 to the 2022 or 2023 peak; 2021Q4, 12 countries |
| policy response, retained and unused | ESRB overview of national macroprudential measures [30] | borrower-based measures sheet, 200 measures across 28 countries | held on disk; the arm it supported is withdrawn and no estimate in this paper reads it |
| vintage evidence | ESRB Risk Dashboard and statistical annexes [31] | issues of 29 September 2016, 4 July 2019 and 9 December 2021 | bracketing each adoption date |

### 3.1 The register and the assignment

The register was parsed from the Board's own legal-acts index pages, and reproduces the published cohorts exactly. The 2016 cohort comprises warnings ESRB/2016/05 through ESRB/2016/12 to Austria, Belgium, Denmark, Finland, Luxembourg, the Netherlands, Sweden and the United Kingdom, adopted 22 September 2016 and published 28 November 2016. The 2019 cohort comprises warnings ESRB/2019/10 through ESRB/2019/14 to the Czech Republic, Germany, France, Iceland and Norway, and recommendations ESRB/2019/04 through ESRB/2019/09 to Belgium, Denmark, Finland, Luxembourg, the Netherlands and Sweden, all adopted 27 June 2019 and published 23 September 2019. The 2021 cohort comprises warnings ESRB/2021/12 through ESRB/2021/16 to Bulgaria, Croatia, Hungary, Liechtenstein and Slovakia, adopted and published 2 December 2021, and recommendations ESRB/2021/10 and ESRB/2021/11 to Austria and Germany, adopted 2 December 2021 and published 11 February 2022.

The warned set is the union of countries receiving any pre-shock residential real estate act, and contains 18 countries. The control set is the remaining European Economic Area and United Kingdom universe, 13 countries: Cyprus, Estonia, Spain, Greece, Ireland, Italy, Lithuania, Latvia, Malta, Poland, Portugal, Romania and Slovenia. Every act pre-dates the 2022 tightening, so assignment is fixed before the shock window opens and there is no scope for reverse timing. Section 5.1 reports the attack that establishes the register is exact.

Two warned countries carry no comparable open outcome series and are documented exclusions rather than imputations. Iceland has no transparency-panel cell at both endpoints, survey delivery stops before 2022, and the alternative national financial-soundness aggregate that was attempted is a whole-book non-performing-loan ratio that would not be definition-comparable with an internal-ratings-based residential defaulted share. Liechtenstein has no comparable open register at all. Sixteen of the 18 warned countries are therefore covered by at least one measurement system, a share of 0.889 with a Wilson 95 per cent interval of [0.672, 0.969] [32], and 15 of 18 on the banking leg, 0.833 with [0.608, 0.942].

### 3.2 Provenance and harmonisation across sources

The paper draws on five separate statistical systems, and the harmonisation choices are stated rather than buried. All source documents and databases used here are published in English, so no translation of source material was required; the multilingual element of this project is confined to the prior-work search described in Section 2.1, which was run in English, German and French because the national supervisory literature on these acts, where it exists, is national-language.

Country identifiers are two-letter codes throughout, with GB for the United Kingdom and GR for Greece. Three harmonisation mappings are load-bearing and each is flagged in the panel at country level. Euro area members, including Croatia after its 2023 accession, are mapped to the euro area aggregate on the policy-rate series, since the relevant policy instrument for them is the single rate; this is why the warned and control median policy-rate rise is identical at 4.5 percentage points. Household debt to GDP for the United Kingdom and Norway is filled from the Bank for International Settlements total-credit series rather than the Eurostat scoreboard series, which does not cover them; the two series are constructed on the same consolidated-household-debt concept but are not identical, and countries filled this way are labelled in the panel. United Kingdom house prices come from the Bank for International Settlements residential property price series rather than Eurostat, whose annual house price index has no United Kingdom entry after the withdrawal from the European Union.

Panel coverage differs by variable and is reported rather than balanced away: the banking outcome covers 24 of 31 countries, the arrears outcome 28, the boom and price-path and leverage conditioners 29 each, the policy-rate conditioner 29, the outstanding-mortgage-rate conditioner 18, the pre-window trend 25 and the debt service ratio only 12. Every estimate in Section 5 reports its own n, and no specification is run on an imputed cell. The two conditioners whose coverage falls below the panel's own floor, the debt service ratio and the outstanding mortgage rate, are excluded from the specification space of Section 5.4 by a published-coverage rule rather than by preference.

### 3.3 What the primary outcome is, and is not

The primary outcome deserves an explicit statement of scope, because it is the quantity on which everything turns. The transparency exercise publishes, for each reporting bank, exposures broken down by exposure class and counterparty country, with an of-which-defaulted split. We take exposure class 406, internal-ratings-based retail exposures secured by immovable property, aggregate original exposure and defaulted exposure across reporting banks within each counterparty country, and form the defaulted share. The outcome is the change in that share between two reporting quarters, in percentage points.

Three properties follow and constrain the claims. The cell is the aggregate of the transparency-exercise sample of banks with exposure to a given country, not that country's national banking system; the exercise covers the large European banks and their large mortgage books, but a country's small domestic lenders are outside it. The standardised leg of the same reporting, exposure class 501, publishes no defaulted-by-country split, so the outcome is internal-ratings-based only by construction rather than by choice. And bank counts and exposure mass vary enormously across the country cells: Bulgaria's cell rests on two banks and under 0.1 billion euro of exposure, Hungary's on three banks and 2.2 billion euro. The earlier draft handled that by dropping those two countries by name in a robustness cut. This draft treats the reporting-bank floor as a dimension of the specification space, which is what it is, and sweeps it. Forbearance conventions also differ across countries within the harmonised default definition, which is one of the two reasons the second measurement system is load-bearing rather than decorative.

The second measurement system is a household survey rather than a bank return, and its independence from the first is the point. It is timed by survey year rather than by quarter, it has no United Kingdom entry after 2018, and its concept, arrears on mortgage or rent, is broader than mortgage default in one direction and narrower in another. It cannot corroborate a precise magnitude. It can, and in Section 5.2 does, tell us whether a contrast of a given size survives a change of measurement system entirely.

### 3.4 Vintage, and why it stays untested

An audit of a dated act must not condition on information the act could not have had. The Board's risk dashboard issues bracketing each adoption date, on 29 September 2016, 4 July 2019 and 9 December 2021, are each published within seven days of the corresponding adoption and each carry a data cut-off preceding it; all three, with their statistical annexes, are held on disk as vintage evidence and both 2021 documents are sha256-verified [31].

The conditioning in Section 4 uses current-vintage Eurostat and Bank for International Settlements series for the same indicator definitions, not the dashboard numbers themselves, so revisions between the vintage and today are a residual leakage channel. The earlier draft asserted that this channel was small. That assertion has been withdrawn, because the attack registered to test it turned out not to be implementable on the source: recovery of as-of-vintage country values from the December 2021 dashboard and its annex yields 1 of 24 countries for household debt and 0 of 24 for residential property price growth, against a registered floor of 18. The reason is the document, not the parser. The dashboard prints country labels and axis tick labels in its text layer while the per-country values are drawn as vector bars, Annex II is prose and carries no country values, and the highest count of ISO-adjacent numbers on any page of either document is 5. Vintage leakage is therefore an untestable limitation of this design, stated with the recovered count, and not a claim in either direction.

## 4 Method

### 4.1 The statistic, named before the attack

The abstract-carrying statistic was fixed before any conditioning was run. It is the warned-minus-control difference in the change of the internal-ratings-based residential real estate defaulted-loan share between two reporting quarters, conditional on pre-warning boom intensity, which is the selection rule the Board itself applied, and on the starting defaulted-share level.

The two attacks were pre-specified with it. Attack 1 is selection on the boom: warnings target credit-fuelled booms, so any raw contrast confounds the assessment's information with the selection rule, and the differential must be recomputed conditional on the scoreboard-family indicators the Board used. Attack 2 is mean reversion from starting levels: the control group is dominated by countries still running down a legacy stock of defaulted loans, so a contrast in changes is entangled with regression from different starting points, and the differential must be recomputed conditional on the starting level.

Naming the statistic and its attacks before computing either is what disciplines a cross-country contrast of this size against a specification search. It is not sufficient, and the central methodological lesson of this paper is why. Pre-specifying which conditioners enter says nothing about which measurement window the outcome is taken over, and in this pipeline that window was a module-level constant that no robustness cut ever touched.

### 4.2 The estimator

For country $i$ let $\Delta_i$ be the change in the defaulted share between the base quarter and the end quarter in percentage points, let $W_i$ be one if country $i$ received any pre-shock residential real estate act and zero otherwise, and let $x_i$ be a vector of conditioners. The estimating equation is

$$ \Delta_i \;=\; \beta_0 \;+\; \beta \, W_i \;+\; x_i^{\top} \gamma \;+\; \varepsilon_i , $$

fitted by ordinary least squares, with $\beta$ the quantity of interest throughout. With no conditioners, $\hat\beta$ is the difference in group means.

Inference is by permutation, not by asymptotic approximation, because $n$ is 24. For the unconditional specification the permutation is a simple relabelling: the warned indicator is permuted across countries and $\hat\beta$ recomputed. For conditioned specifications the permutation follows Freedman and Lane [33], which permutes the part of the outcome that the conditioners do not explain and so preserves the association between the conditioners and the outcome under the null. Writing $\hat\gamma_0$ and $\hat e_i$ for the coefficients and residuals of the reduced regression of $\Delta$ on $x$ alone, each draw forms

$$ \Delta_i^{\pi} \;=\; \hat\beta_{0,0} \;+\; x_i^{\top}\hat\gamma_0 \;+\; \hat e_{\pi(i)} , $$

for a random permutation $\pi$, refits the full model, and records $\hat\beta^{\pi}$. With $B$ draws the two-sided p-value is

$$ p \;=\; \frac{1}{B+1}\left( 1 + \sum_{b=1}^{B} \mathbf{1}\!\left\{ \left| \hat\beta^{\pi_b} \right| \ge \left| \hat\beta \right| \right\} \right) . $$

We use $B = 100{,}000$ seeded draws for every reported p-value. The permutation draws are the only stochastic element anywhere in the pipeline.

Group contrasts are also reported with the Hodges-Lehmann shift estimator [34], the median of all warned-minus-control pairwise differences,

$$ \hat\delta_{\mathrm{HL}} \;=\; \operatorname{median} \left\{ \Delta_i - \Delta_j \;:\; i \in \mathcal{W}, \; j \in \mathcal{C} \right\} , $$

with its distribution-free 95 per cent interval. Binomial coverage shares carry Wilson intervals [32]. Where several indicators are tested together the family-wise error rate is controlled by the Holm step-down procedure [35], and Section 5.5 reports what that correction does to the power of an attack built on it.

Every specification is reported on two scales. On the level scale the outcome is $\Delta_i$ in percentage points, and $\hat\beta$ is a magnitude. On the rank scale the outcome is replaced by its rank among the countries in the estimation sample, and $\hat\beta$ measures displacement in ordering. The two answer different questions and are not commensurable, which is why the envelope of Section 5.4 is built twice rather than treating the scale as a further dimension: a minimum taken over a set whose members are in different units bounds nothing.

### 4.3 The admissibility gate on every attack

An attack that cannot fail establishes nothing, and an attack that cannot pass establishes nothing either. Every attack registered against a claim in this paper therefore carries two constructions, and is inadmissible until both return as registered. CONTROL-FALSE is a construction in which the claim is false, and the attack must return an overturning verdict on it. CONTROL-TRUE is a construction in which the claim is true, and the attack must return a surviving verdict on it. Both run through the same code path as the real application with no parameter changed, both verdicts are printed beside the real verdict, and no falsification threshold may be moved to make a control pass. Where a construction involves random draws the verdict is the modal verdict over seeds 0 to 20 inclusive and the per-seed verdicts are printed.

An attack that returns the same verdict on both controls is deleted, and its claim is reported as untestable by it. Four of the eight registered attacks on this paper met that fate, and Section 5.5 reports each with the computation that explains why.

### 4.4 The specification space and its envelope

The conventional robustness section moves one knob at a time away from a base cell and reports the extremes of those sweeps. For $D$ dimensions with $|D_d|$ levels each, that star touches $1 + \sum_d (|D_d| - 1)$ cells out of $\prod_d |D_d|$. In this paper's space the star touches 207 of 39,704 admissible cells, which is 0.52 per cent. Extremes read off a star are not bounds, and the direction of the error is not random: a star reaches the arms and never the corners.

The space is therefore derived rather than declared. The analysis sources are parsed with an abstract syntax tree inspector that discovers module-level literals, configuration dictionaries, loop and comprehension iterables, keyword-argument grids and comparison switches, and that refuses to build a space until every varying construct it finds is either claimed by a dimension or dismissed in writing with a reason. Levels are read off the code and the data the code reads; none is supplied by hand. Four dimensions were discovered for this claim.

The conditioner subset takes 176 levels, being every subset of size zero to three of the ten-column conditioner set that the pipeline's own rule derives from the panel's numeric columns and their measurement dates. The base quarter takes 8 levels, the reporting quarters at or before the last pre-tightening quarter. The end quarter takes 22 levels, every reporting quarter the transparency panel carries. The reporting-bank floor takes 4 levels, spanning the two cells the analysis script names as thin, read off the panel's own bank counts. The full product is 123,904 cells.

Cells are excluded only where a combination cannot exist, never where it is unfavourable, and every exclusion records a closed-vocabulary kind and a written reason. Five rules apply: an end quarter at or before the base quarter is degenerate, since the outcome is the change between them; a window closing before 2022Q1 is out of universe, since the estimand is the record of the 2022 to 2025 episode; a subset containing a conditioner the source publishes for fewer countries than the estimator needs is excluded as not published; a pre-window trend at the first quarter of the panel is undefined; and a pre-window share coinciding with the base share is structurally the same column. That leaves 39,704 admissible cells, of which 23,744 are computable on the data at the pipeline's own minimum sample of 20 countries. Cells that are not computable are recorded as data gaps with the number of countries carrying every column, not silently dropped.

The statistic is then evaluated on every computable cell and the true minimum and maximum are reported with the machine descriptor of the winning cell. The instrument's own limitations are printed with every run and apply here: the space is a lower bound on the true space, dimensions varied outside the parsed files or by editing a file between runs are invisible, and continuous parameters are enumerated only at the values the code names.

### 4.5 Detectability by simulation

A null claim needs a power statement that can fail. The earlier draft used an algebraic minimum detectable difference computed from the fitted standard error of the specification it was defending, which is an identity in that standard error and cannot fail; it has been withdrawn. In its place we inject a known warned-country effect $d$ into the observed outcome, refit the conditioned specification, and record the rejection rate over 1,000 replications at each of seven values of $d$, with Freedman-Lane inference at 2,000 draws inside each replication. The rejection rate at $d = 0$ is the realised size; the smallest grid value at which the rejection rate reaches 0.80 is the recovery point. Both are properties of the design and the data rather than of the algebra, and Section 5.3 reports a control on which the procedure fails.

### 4.6 Determinism

The pipeline runs with a fixed seed of zero throughout, in a single ordered sequence of scripts covering the identification gate, the conditioner assembly, the panel build, the named statistic, the two attacks and the supporting statistics, followed by the eight registered attacks and the envelope. The full pipeline was re-run end to end after completion, and every machine-readable results file reproduced byte-identically; every raw input file's sha256 digest matches the data manifest. The envelope is a pure function of the frozen panel and the pipeline source.

## 5 Results

### 5.1 Finding 1: the register is exact, and the assignment it fixes is not in doubt

The first attack targets the object itself. If the parsed register does not reproduce the Board's published acts, nothing downstream means anything. The country-name table used by the parser was generated from three code tables read off disk, the tz database country file, the transparency exercise metadata country sheet and three Eurostat geography label dictionaries, giving 317 names over 253 ISO codes with no country name typed into the script. Both index snapshots are sha256-verified against the manifest.

The parsed register comprises 26 country-specific acts across three cohorts adopted in 2016, 2019 and 2021 only, defining a warned set of 18 countries and an unwarned control set of 13 as the complement of the 31-state universe. There are zero symmetric-set-difference discrepancies against the published index and zero publication-date mismatches.

The attack is admissible and it survives. On a construction in which the claim is false, with two 2016 residential entries deleted and one non-residential title rewritten to contain the phrase, the parser reports 24 acts and 17 warned countries and the attack overturns on three separate triggers. On a construction in which the claim is true, with the phrase re-cased in 26 act titles, all entry blocks reversed in document order and four country names replaced by alternative valid forms drawn from the same on-disk tables, including Britain (UK) in ESRB/2016/12 and Czechia in ESRB/2019/10, the attack survives. That the true construction can fail was demonstrated rather than asserted: a deliberately brittle extractor differing only in word-boundary and case handling survives on the untouched snapshots and overturns on the amended construction.

### 5.2 Finding 2: the unconditional contrast is real and is not a composition artefact

The unconditional contrast is the strongest number this design produces, and the attack registered against it asks whether it is an artefact of changing bank composition between the two reporting vintages. A country cell is an aggregate over whichever banks reported it, and banks enter and leave the transparency exercise between vintages; a zero-default bank leaving a warned country's cell would raise that country's defaulted share with no borrower defaulting anywhere.

The attack builds a constant-composition panel from the 2021Q4 vintage, 63 reporting banks, and the 2025Q2 vintage, 66 reporting banks, on exposure class 406 by counterparty country, retaining only banks that report at both dates. Table 2 reports it.

Table 2. The unconditional contrast on a constant-composition bank panel. Label-permutation inference at 100,000 seeded draws. Differences are warned minus control in the change of the defaulted share, in percentage points.

| cut | difference, pp | inference | n warned, control |
|---|---:|---|---|
| balanced bank panel | +0.895 | label-permutation p 0.00908 | 15, 9 |
| balanced, Hodges-Lehmann shift | +0.619 | 95 per cent interval [+0.202, +1.782] | 15, 9 |
| countries retaining at least 80 per cent of 2021Q4 exposure mass | +0.990 | p 0.00019, on 17 countries against a registered floor of 15 | |
| unbalanced, as the main pipeline computes it | +1.004 | p 0.02116 | 15, 9 |
| arrears system, matched country set | +0.579 | p 0.10179 | |

The attack is admissible. On a construction in which the claim is false, a synthetic two-vintage panel in which no bank's true defaulted share moves and four zero-default banks per warned country exit, the unbalanced difference is +1.025 percentage points while the balanced difference is +0.017, and the attack overturns as the modal verdict over 21 seeds. On a construction in which the claim is true, the same exits plus a genuine +1.0 percentage point warned rise present in the balanced subset, the attack survives on 20 of 21 seeds.

Two things follow, and both are narrow. The unconditional warned-minus-control difference is not manufactured by bank entry and exit: it is +0.895 percentage points on a panel whose composition is held fixed, with a permutation p of 0.00908, and it strengthens rather than weakens on the 17 countries that retain at least 80 per cent of their starting exposure mass. And the independent arrears system shows no contrast of that size: +0.579 percentage points with a p of 0.10179, above the 0.05 that would have falsified the second half of the claim. A reader who wants the positive contrast to be a fact about European mortgage distress rather than about one bank return has to explain why only one of the two measurement systems shows it.

### 5.3 Finding 3: the design can recover an effect of the size at issue

Whether a conditioned estimate near zero means anything depends on whether the design could have found an effect had one been there. Table 3 reports the simulated injection-recovery curve.

Table 3. Rejection rates from injection-recovery. A warned-country effect of size d is added to the observed outcome, the conditioned specification is refitted, and the rejection rate is recorded over 1,000 replications at each grid point, with Freedman-Lane inference at 2,000 draws inside each replication.

| d, percentage points | 0.00 | 0.25 | 0.50 | 0.58 | 0.75 | 1.00 | 1.50 |
|---|---:|---:|---:|---:|---:|---:|---:|
| level-scale rejection rate | 0.072 | 0.221 | 0.699 | 0.815 | 0.984 | 1.000 | 1.000 |
| rank-scale rejection rate | 0.051 | 0.246 | 0.594 | 0.719 | 0.894 | 0.999 | 1.000 |

The realised size at d equal to zero is 0.072 on the level scale, inside the registered ceiling of 0.075 but not comfortably, and we report it that way rather than rounding it down. The rejection rate reaches 0.815 at an injected effect of 0.58 percentage points, so 0.58 is the recovery point of this design at 80 per cent power.

The attack is admissible, and the demonstration that it can fail is worth stating because the quantity it replaces could not. On a construction in which the claim is false, with the warned indicator replaced by an indicator sharing 52.5 per cent of its variance with the conditioner, the rejection rate at 0.58 percentage points falls to 0.604, below the registered floor of 0.70, and the attack overturns. On a construction in which the claim is true, a 240-country replicated panel, size is 0.044 and power is 1.000 from an injected effect of 0.25 percentage points upward, and the attack survives.

### 5.4 Finding 4: the conditioned coefficient is not identified by the specification space

This is the paper's central result and it replaces the earlier draft's headline. The base cell of the derived space reproduces the pipeline exactly: at conditioners eba_t0_share_pct, boom_hpi_15_21 and d_hh_debt_15_21, base quarter 2021Q4, end quarter 2025Q2 and bank floor 0, the coefficient is -0.0200 percentage points with a standard error of 0.2076 and a permutation p of 0.92427 on 24 countries, against the pipeline's own -0.020, 0.208 and 0.924. The unconditional cell reproduces at +1.0038 percentage points, standard error 0.4312, permutation p 0.02195. The envelope machinery is therefore evaluating the same estimator on the same data as the paper, and the difference between it and the earlier draft is only that it evaluates all of the cells rather than one.

Table 4 reports the extremes over the whole derived space and over two named restrictions of it.

Table 4. The warned coefficient over the derived specification space, with the winning cell for each extreme. Level scale unless stated. Permutation p is computed at the winning cell at 100,000 seeded draws.

| scope | cells evaluated | extreme | coefficient, pp | permutation p | winning cell |
|---|---:|---|---:|---:|---|
| whole derived space | 23,744 | minimum | -0.9235 | 0.01057 | conditioners eba_pre_share_pct, d_pre_pp and silc_2021, base quarter 2020Q2, end quarter 2022Q2, bank floor 2 |
| whole derived space | 23,744 | maximum | +5.0839 | 0.01602 | conditioner hh_debt_gdp_2021 alone, base quarter 2020Q2, end quarter 2022Q4, bank floor 2 |
| published window only, 247 cells | 247 | minimum | -0.5962 | 0.04294 | conditioners eba_pre_share_pct, boom_hpi_15_21 and d_hh_debt_15_21, bank floor 3 |
| published window only, 247 cells | 247 | maximum | +1.5519 | 0.00524 | conditioner boom_hpi_15_21 alone, bank floor 3 |
| restricted to both pre-specified attacks, 3,456 cells | 3,456 | minimum | -0.6938 | 0.07018 | conditioners eba_t0_share_pct, d_pre_pp and d_hh_debt_15_21, base quarter 2021Q4, end quarter 2024Q3, bank floor 3 |
| restricted to both pre-specified attacks, 3,456 cells | 3,456 | maximum | +1.0937 | 0.05814 | conditioners eba_t0_share_pct, hh_debt_gdp_2021 and d_hh_debt_15_21, base quarter 2021Q3, end quarter 2022Q1, bank floor 0 |

Over the whole derived space of 23,744 evaluated cells the coefficient runs from a minimum of -0.9235 percentage points, at conditioners eba_pre_share_pct, d_pre_pp and silc_2021 with base quarter 2020Q2, end quarter 2022Q2 and bank floor 2, to a maximum of +5.0839 percentage points, at the single conditioner hh_debt_gdp_2021 with base quarter 2020Q2, end quarter 2022Q4 and bank floor 2. Both extremes carry permutation p below 0.02 and they have opposite signs. Within the 247 cells that hold the window at the values the earlier draft published, and vary only the two knobs that draft did sweep, the coefficient still runs from -0.5962 percentage points at conditioners eba_pre_share_pct, boom_hpi_15_21 and d_hh_debt_15_21 with bank floor 3, to +1.5519 percentage points at the single conditioner boom_hpi_15_21 with the same bank floor 3, again significant at both ends with opposite signs. Restricting further to the 3,456 cells that impose both pre-specified attacks, by carrying the starting share together with a leverage or boom term, the range is from -0.6938 percentage points at conditioners eba_t0_share_pct, d_pre_pp and d_hh_debt_15_21 with base quarter 2021Q4 and end quarter 2024Q3, to +1.0937 percentage points at conditioners eba_t0_share_pct, hh_debt_gdp_2021 and d_hh_debt_15_21 with base quarter 2021Q3 and end quarter 2022Q1.

The rank scale is a separate space with its own units. Over its 23,990 evaluated cells the coefficient runs from -3.2744 at conditioners d_pre_pp, hh_debt_gdp_2021 and policy_2021m12 with base quarter 2021Q4 and end quarter 2022Q3, with a permutation p of 0.44554, to +13.8344 at conditioners d_pre_pp, hh_debt_gdp_2021 and d_hh_debt_15_21 with base quarter 2021Q3 and end quarter 2022Q1, with a permutation p of 0.00017, against a base-cell value of +3.2493 at a permutation p of 0.06202.

What the maximum is made of is worth stating, because it is instructive rather than mysterious. At a reporting-bank floor of 2, Greece remains in the sample, and its defaulted share falls by 28.13 percentage points between 2020Q2 and 2022Q4 as the legacy stock is wound down. A specification that conditions on the level of household debt but not on the starting defaulted share reads that wind-down as a control-group improvement, and returns a large positive warned coefficient. That is not a robustness of the positive contrast. It is the mean-reversion confound entering unconditioned, and it is precisely the thing attack 2 was written to catch, arriving through a dimension the earlier draft never swept.

### 5.5 Finding 5: four registered attacks could not discriminate, and that is reportable

Four of the eight attacks registered against this paper's claims returned the same verdict on both controls and are inadmissible. Under the protocol their claims are untestable by the design registered against them, which is neither a confirmation nor a refutation. Table 5 records them with the computed reason.

Table 5. The four inadmissible attacks. Verdicts on the two registered constructions, and the computation that explains the failure.

| claim | verdict on the false construction | verdict on the true construction | why the attack cannot discriminate |
|---|---|---|---|
| composition of the warned set | overturned on 21 of 21 seeds | overturned on 20 of 21 seeds | the realised pooled standard deviation of the change in household debt to GDP is 12.04 pp, so the registered warned shift of 5.5 pp is 0.46 of a standard deviation, and at 16 warned against 12 controls the exact test rarely reaches the raw p below 0.005 that a Holm correction over ten indicators demands |
| a milder realised shock | overturned on 20 of 21 seeds | weakened on 10 of 21, surviving on 2 | the non-euro subsample is 7 warned against 2 controls, and with two controls the smallest attainable two-sided exact p is 0.056, so the registered weakening limb fires on nearly any draw |
| the conditioned null on the magnitude scale | overturned | weakened on 17 of 21 seeds, surviving on none | the construction sets the warned effect to zero only in expectation, with a coefficient standard deviation of 0.189 pp across residual permutations against a 0.58 pp threshold, and the curve it scores contains every under-conditioned specification, so 66.7 per cent of it clears the bar on a panel the register calls claim-true |
| the indicator horse race | overturned on 21 of 21 seeds | overturned on 12 of 21 seeds | a Holm correction over nine indicators requires the smallest raw conditioned p below 0.0056, which an outcome generated from leverage alone at a Spearman correlation of 0.53 on 24 countries does not reach in most draws: at seed 0 the realised correlation is 0.415, the conditioned p 0.0667 and the Holm-adjusted p 0.534 |

The diagnostics computed on the real data for each of these claims are recorded in the project results file and carry no claim here. Two of them are worth repeating only because a referee will otherwise ask. The selection gradient shows warned and control countries indistinguishable on 2015 to 2021 house price growth, at medians of +49.3 against +46.9 per cent with a Mann-Whitney p of 0.521, and separated on household leverage, at +1.6 against -3.9 percentage points with a p of 0.009. Household debt to GDP change correlates with realised deterioration at a Spearman correlation of +0.53 with a permutation p of 0.008, while house price growth carries +0.14 at 0.525. Neither is a finding of this paper. The first is untestable because the attack registered against it rejects a true composition claim on 20 of 21 seeds; the second because the attack registered against it rejects a true horse-race claim on 12 of 21.

The third row of Table 5 deserves a separate sentence, because it is where the envelope came from. The attack on the conditioned null failed for a structural reason rather than a sample-size one: its candidate space was wider than the claim it was scoring, so a panel constructed to make the claim true still tripped it. That diagnosis pointed directly at the question the envelope answers, which is what the candidate space actually contains. The answer, in Section 5.4, is a coefficient running from -0.9235 to +5.0839 percentage points.

## 6 Discussion

### 6.1 What the envelope means, and what it does not

The envelope does not say that the warnings were uninformative, and it does not say they were informative. It says the conditioned contrast is not identified by this design at the resolution the earlier draft claimed for it. A reader who wants a number can have any number between -0.9235 and +5.0839 percentage points by choosing a specification, and 23,744 of the choices are defensible on their face, in the sense that each conditions on a subset of the panel's own admissible indicators, over a window the data support, on a sample the reporting floor defines.

That is not an argument for despair, and it is not an argument against conditioning. It is an argument for reporting the family rather than a member of it. Three claims are unaffected, because none of them is a member of the conditioned family. The register of Section 5.1, and the warned set it fixes, is exact whatever the specification. The constant-composition contrast of Section 5.2 is computed at one window because that window is the estimand, and its attack concerns bank composition rather than conditioner choice. The recovery point of Section 5.3 is a property of the design's power, established at an injected effect of 0.58 percentage points rather than at a particular conditioner choice.

### 6.2 Why the star was misleading here, specifically

It is worth being concrete about how a well-intentioned robustness section produced a bound that was wrong by an order of magnitude. The earlier draft swept two knobs. It varied the conditioner set across six named specifications, and it varied the country sample across three cuts. It reported that across every specification imposing both attacks the coefficient lay between -0.236 and +0.278 percentage points. Within the star that was true.

Two things were outside the star. The first is the interaction: the draft never crossed a conditioner choice with a sample choice, so it never reached a corner. The second is more serious, and it is the general lesson. The measurement window was not a knob at all. The base quarter, the end quarter and the pre-window quarter were fixed as module-level constants in the panel builder, and no robustness cut in the paper varied any of them. A constant that no sweep touches is invisible to a robustness section by construction, and it is invisible in exactly the way that matters, because the reader cannot tell from the paper whether it was considered and rejected or never considered at all.

The derived space finds such constants because it is built by parsing the source rather than by asking the author what varied. Holding the window fixed at the published values and sweeping only what the earlier draft swept, the coefficient over 247 cells already runs from -0.5962 to +1.5519 percentage points, so the interaction alone widens the published interval by a factor of about four. Opening the window widens it again. This is a mechanical instance of the fragility Leamer described [6] and of what specification-curve analysis is designed to expose [7], with the difference that the enumeration is not the analyst's to choose.

### 6.3 The two measurement systems, and what their disagreement is worth

The independent arrears system does not reproduce the unconditional contrast: +0.579 percentage points with a permutation p of 0.10179 on the matched country set, against +0.895 with a p of 0.00908 on the balanced banking panel. That disagreement was pre-specified as a test and it is reported as one.

Two readings are available and the design cannot choose between them. The bank return and the household survey measure different things on different timings, so a contrast that appears in one and not the other may simply reflect that the banking measure is sharper. Or the banking contrast may be a feature of the transparency-exercise sample rather than of European mortgage distress. What can be said is bounded: the contrast that survives a composition attack survives it in one measurement system, and the second system's estimate is of the same sign but does not clear conventional significance.

### 6.4 What an inadmissible attack is worth

Reporting four of eight attacks as inadmissible looks like a failure and we would rather it were read as an instrument reading. Three of the four failed for a common reason that has nothing to do with this paper's data and everything to do with attack design: they demanded more separation than the sample can supply, because a multiplicity correction over ten or nine indicators, or a control subsample of two countries, sets a bar the effect sizes the claim itself asserts cannot clear. An attack calibrated to reject a true claim is not a stringent attack. It is a broken instrument, and its verdict on the real data would have been uninterpretable in either direction.

The fourth failed differently and more usefully. Its candidate space was wider than the claim it scored, which is the same defect, seen from the other side, that the envelope over the specification space in Section 5.4 measures as a range of the warned coefficient. Only a two-sided control finds that kind of failure. A protocol that requires an attack to pass on a construction where the claim is true is more expensive than one that does not, and on this paper it was the difference between publishing a bounded null and publishing a bound.

### 6.5 What the design cannot support

Five limits are stated as such and none of them is repairable within this data.

The conditioned contrast is not identified over the specification space, which is the finding of Section 5.4 rather than a caveat on it. No amount of further conditioning repairs this, because the problem is that the family of defensible conditionings is wide, not that any particular member of it is badly estimated.

The horizon ends at 2025Q2. The 2021 cohort of acts is being evaluated over three and a half years, mortgage distress is slow, and fixed-rate resets continue to arrive. A follow-up on the same design in five years would be a different and possibly more informative test, and would also add end-quarter levels to the space.

The outcome is a proxy. The counterparty-country cell aggregates the transparency-exercise sample of banks rather than the national banking system, the standardised leg carries no defaulted-by-country split so the measure is internal-ratings-based only by construction, and forbearance conventions vary within the harmonised default definition.

The sample is 24 countries on the primary leg. All inference here is exact or permutation-based and no asymptotic p-value is load-bearing, but no amount of correct inference manufactures power that the European Economic Area does not contain. This is the binding constraint on the whole genre, and it is why four registered attacks proved unable to discriminate.

Vintage leakage is untestable on the published documents, as Section 3.4 records, with 1 of 24 countries recovered for household debt and 0 of 24 for residential property price growth against a registered floor of 18.

### 6.6 What a warning might be for, which this paper does not evidence

The following paragraph is opinion and is marked as such. Nothing in the results reported above evidences it, and it forms no part of the claim set.

If an issued act is largely an efficient summary of a public scoreboard, its value may lie somewhere other than in incremental prediction: in coordination, in giving a national authority external cover for a domestically costly measure, in creating a documented record that makes later inaction attributable. Those are real functions and nothing in this paper speaks against them. What this paper does suggest, as an observation about evaluation rather than about policy, is that there is currently no routine ex-post confrontation of issued macroprudential acts with outcomes, and that such an exercise is cheap: it took a public register, an open bank-reporting panel, three open statistical portals and a pre-specified attack. Running it as a standing exercise would be worth more than any single result it produced, including this one.

## 7 Conclusion

We took 26 issued, dated, country-specific legal acts on residential real estate vulnerabilities and confronted them with the outcome record they were meant to anticipate. Three things survived attacks that could have failed. The register is exact, with zero discrepancies against the published index under a construction that deletes acts, rewrites titles and substitutes country names. On a constant-composition panel of banks reporting at both endpoints, warned countries' defaulted share moved 0.895 percentage points worse than unwarned controls between 2021Q4 and 2025Q2, with a label-permutation p of 0.00908, while the independent arrears system shows +0.579 percentage points at a p of 0.10179. And the design recovers an injected warned-country effect of 0.58 percentage points 81.5 per cent of the time at a realised size of 0.072.

The conditioned question is answered by a bound. Deriving the specification space from the analysis code rather than declaring it, and evaluating the coefficient on every admissible cell, the warned coefficient runs from a minimum of -0.9235 percentage points, at conditioners eba_pre_share_pct, d_pre_pp and silc_2021 with base quarter 2020Q2 and end quarter 2022Q2, to a maximum of +5.0839 percentage points, at the conditioner hh_debt_gdp_2021 alone with base quarter 2020Q2 and end quarter 2022Q4. Holding the window at the published values and sweeping only what the earlier draft swept, the range across those 247 cells is -0.5962 to +1.5519 percentage points, with the minimum at conditioners eba_pre_share_pct, boom_hpi_15_21 and d_hh_debt_15_21 at bank floor 3 and the maximum at boom_hpi_15_21 alone at the same floor. A one-at-a-time robustness star reaches 0.52 per cent of the space, and the value the earlier draft published was one cell of 23,744.

The general point is not about the European Systemic Risk Board. It is that a robustness section which moves one knob at a time cannot see a constant that no knob touches, and that in this pipeline the constant was the measurement window, which is to say the thing a backtest is about. Deriving the space from the code rather than from the author's memory of what varied is cheap, mechanical, and on this paper it changed the answer.

## References

[1] European Systemic Risk Board (2016, 2019, 2021). Warnings and Recommendations on medium-term vulnerabilities in the residential real estate sector. ESRB/2016/05 to ESRB/2016/12 (adopted 22 September 2016, published 28 November 2016); ESRB/2019/04 to ESRB/2019/09 and ESRB/2019/10 to ESRB/2019/14 (adopted 27 June 2019, published 23 September 2019); ESRB/2021/10 to ESRB/2021/16 (adopted 2 December 2021, published 2 December 2021 and 11 February 2022). European Systemic Risk Board, Frankfurt. https://www.esrb.europa.eu/mppa/warnings/html/index.en.html and https://www.esrb.europa.eu/mppa/recommendations/html/index.en.html

[2] Bengtsson, E., Grothe, M., and Lepers, E. (2020). Home, safe home: Cross-country monitoring framework for vulnerabilities in the residential real estate sector. Journal of Banking and Finance, 112, 105268. https://doi.org/10.1016/j.jbankfin.2017.12.006 (earlier as ECB Working Paper 2096, 2017).

[3] European Systemic Risk Board (2024). Follow-up report on vulnerabilities in the residential real estate sectors of the EEA countries. European Systemic Risk Board, Frankfurt, February 2024. https://www.esrb.europa.eu/pub/pdf/reports/esrb.report.vulnerabilitiesresidentialrealestatesectors202402~df77b00f9a.en.pdf

[4] Lagarde, C. (2023). The ESRB's first general warning one year on. Speech, European Systemic Risk Board, 16 November 2023 (also BIS Review r231120d). https://www.esrb.europa.eu/news/speeches/date/2023/html/esrb.sp231116~056c402992.en.html

[5] Zhane, K. (2026). Backtesting a Supervisory Climate Stress Test: A Validation Protocol and the Endogenous-Policy Blind Spot in Sectoral Credit Rankings. Companion working paper (UK-8), PhD-by-publication programme. Working paper.

[6] Leamer, E. E. (1983). Let's Take the Con Out of Econometrics. American Economic Review, 73(1), 31-43.

[7] Simonsohn, U., Simmons, J. P., and Nelson, L. D. (2020). Specification curve analysis. Nature Human Behaviour, 4(11), 1208-1214. https://doi.org/10.1038/s41562-020-0912-z

[8] European Systemic Risk Board (2019). Methodologies for the assessment of real estate vulnerabilities and macroprudential policies. European Systemic Risk Board, Frankfurt, September 2019.

[9] European Systemic Risk Board (2019). Vulnerabilities in the residential real estate sectors of the EEA countries. European Systemic Risk Board, Frankfurt, September 2019.

[10] European Systemic Risk Board (2022). Vulnerabilities in the residential real estate sectors of the EEA countries. European Systemic Risk Board, Frankfurt, February 2022.

[11] Behn, M., Detken, C., Peltonen, T., and Schudel, W. (2017). Predicting Vulnerabilities in the EU Banking Sector: The Role of Global and Domestic Factors. International Journal of Central Banking, 13(4), 147-189 (also ESRB Working Paper 29, November 2016).

[12] Rose, A. K., and Spiegel, M. M. (2012). Cross-country causes and consequences of the 2008 crisis: Early warning. Japan and the World Economy, 24(1), 1-16. https://doi.org/10.1016/j.japwor.2011.11.001

[13] Rose, A. K., and Spiegel, M. M. (2011). Cross-country causes and consequences of the crisis: An update. European Economic Review, 55(3), 309-324. https://doi.org/10.1016/j.euroecorev.2010.12.006

[14] Frankel, J., and Saravelos, G. (2012). Can leading indicators assess country vulnerability? Evidence from the 2008-09 global financial crisis. Journal of International Economics, 87(2), 216-231. https://doi.org/10.1016/j.jinteco.2011.12.009

[15] Berger, A. N., Davies, S. M., and Flannery, M. J. (2000). Comparing Market and Supervisory Assessments of Bank Performance: Who Knows What When? Journal of Money, Credit and Banking, 32(3, part 2), 641-667. https://doi.org/10.2307/2601200

[16] Greenwood, R., Hanson, S. G., Shleifer, A., and Sorensen, J. A. (2022). Predictable Financial Crises. The Journal of Finance, 77(2), 863-921. https://doi.org/10.1111/jofi.13105

[17] Mian, A., Sufi, A., and Verner, E. (2017). Household Debt and Business Cycles Worldwide. The Quarterly Journal of Economics, 132(4), 1755-1817. https://doi.org/10.1093/qje/qjx017

[18] Jorda, O., Schularick, M., and Taylor, A. M. (2016). The great mortgaging: housing finance, crises, and business cycles. Economic Policy, 31(85), 107-152. https://doi.org/10.1093/epolic/eiv017

[19] Drehmann, M., and Juselius, M. (2014). Evaluating early warning indicators of banking crises: Satisfying policy requirements. International Journal of Forecasting, 30(3), 759-780. https://doi.org/10.1016/j.ijforecast.2013.10.002

[20] Banbula, P., and Rutkowski, A. (2025). When and at What Level? Calibration of the Countercyclical Capital Buffer Using Early Warning Models. The Quarterly Journal of Finance, 15(1), 2550003. https://doi.org/10.1142/s201013922550003x

[21] Lepers, E., and Thiemann, M. (2024). Taming the real estate boom in the EU: Pathways to macroprudential (in)action. Regulation and Governance, 18(2), 513-533. https://doi.org/10.1111/rego.12529

[22] Valderrama, L., Gorse, P., Marinkov, M., and Topalova, P. (2023). European Housing Markets at a Turning Point: Risks, Household and Bank Vulnerabilities, and Policy Options. IMF Working Paper 2023/076, International Monetary Fund. https://doi.org/10.5089/9798400237782.001

[23] Ramadiah, A., Fricke, D., and Caccioli, F. (2022). Backtesting macroprudential stress tests. Journal of Economic Dynamics and Control, 137, 104333. https://doi.org/10.1016/j.jedc.2022.104333

[24] European Banking Authority (2020 to 2025). EU-wide Transparency Exercise, full database. Vintages autumn 2020 to 2025. European Banking Authority, Paris. https://www.eba.europa.eu/risk-and-data-analysis/risk-analysis/eu-wide-transparency-exercise

[25] Eurostat (2026). Arrears on mortgage or rent payments (ilc_mdes06). EU statistics on income and living conditions. Open dissemination API. https://ec.europa.eu/eurostat/databrowser/view/ilc_mdes06

[26] Eurostat (2026). House price index, annual data (prc_hpi_a), 2015 = 100. Open dissemination API. https://ec.europa.eu/eurostat/databrowser/view/prc_hpi_a

[27] Eurostat (2026). Private sector debt, consolidated: household debt as a percentage of GDP (tipspd22), macroeconomic imbalance procedure scoreboard. Open dissemination API. https://ec.europa.eu/eurostat/databrowser/view/tipspd22

[28] Bank for International Settlements (2026). Central bank policy rates (WS_CBPOL); debt service ratios for the private non-financial sector, households (WS_DSR); total credit to the non-financial sector, households (WS_TC); selected residential property prices (WS_SPP). BIS Data Portal API. https://stats.bis.org/

[29] European Central Bank (2026). MFI interest rate statistics (MIR): annualised agreed rate on outstanding amounts, lending to households for house purchase. ECB Data Portal API. https://data.ecb.europa.eu/

[30] European Systemic Risk Board (2026). Overview of national macroprudential measures. Borrower-based measures sheet. European Systemic Risk Board, Frankfurt. https://www.esrb.europa.eu/national_policy/shared/pdf/esrb.measures_overview_macroprudential_measures.xlsx

[31] European Systemic Risk Board (2016, 2019, 2021). ESRB Risk Dashboard and statistical annexes, issues of 29 September 2016, 4 July 2019 and 9 December 2021. European Systemic Risk Board, Frankfurt. https://www.esrb.europa.eu/pub/rd/html/index.en.html

[32] Wilson, E. B. (1927). Probable Inference, the Law of Succession, and Statistical Inference. Journal of the American Statistical Association, 22(158), 209-212.

[33] Freedman, D., and Lane, D. (1983). A Nonstochastic Interpretation of Reported Significance Levels. Journal of Business and Economic Statistics, 1(4), 292-298.

[34] Hodges, J. L., and Lehmann, E. L. (1963). Estimates of Location Based on Rank Tests. The Annals of Mathematical Statistics, 34(2), 598-611.

[35] Holm, S. (1979). A Simple Sequentially Rejective Multiple Test Procedure. Scandinavian Journal of Statistics, 6(2), 65-70.

## Appendix

### Appendix A. The derived specification space in full

Table A1 records the four dimensions, how each was derived, and the exclusion rules applied to the product.

Table A1. Dimensions of the derived space, with the construct each was read from.

| dimension | levels | derived from |
|---|---:|---|
| conditioner subset | 176 | every subset of size zero to three of the ten-column conditioner set the pipeline's own rule reads off the panel's numeric columns and their measurement dates |
| base quarter | 8 | reporting quarters at or before the last pre-tightening quarter, read off the transparency panel on disk; the panel builder fixes this to one quarter |
| end quarter | 22 | every reporting quarter the same panel carries; the panel builder fixes this to one quarter |
| reporting-bank floor | 4 | bank counts of the two cells the analysis script names as thin, plus the first count above them and the no-floor level the main specification uses |

Table A2. Exclusion rules applied to the product of 123,904 cells, each with its closed-vocabulary kind.

| rule | kind | cells excluded |
|---|---|---:|
| end quarter at or before the base quarter | degenerate | 25,344 |
| window closes before the 2022 to 2025 episode | out_of_universe | 18,424 |
| conditioner below the published coverage floor | not_published | 36,232 |
| pre-window trend undefined at the first quarter | undefined | 3,864 |
| pre-window share duplicates the base share | structural | 336 |

Admissible cells number 39,704. Of these, 23,744 are computable on the level scale and 23,990 on the rank scale at the pipeline's own minimum sample of 20 countries; the remainder are recorded as data gaps with the number of countries carrying every column of the cell.

### Appendix B. Starting-level strata, as a display

Table A3 shows the outcome by starting-level stratum at the published window, without any modelling. It is a display of the mean-reversion confound and no numerical claim rests on it: the high stratum contains one warned country.

Table A3. Median change in the defaulted share 2021Q4 to 2025Q2 by 2021Q4 starting-level stratum, percentage points.

| stratum, defaulted share 2021Q4 | warned n | warned median | control n | control median |
|---|---:|---:|---:|---:|
| at or below 1 per cent | 10 | +0.12 | 3 | -0.06 |
| above 1 and at or below 2.5 per cent | 4 | -0.10 | 2 | -0.43 |
| above 2.5 per cent | 1 | -2.83 | 4 | -1.86 |

The warned members of the low stratum are Bulgaria, the Czech Republic, Germany, Denmark, France, Luxembourg, the Netherlands, Norway, Sweden and Slovakia; its controls are Estonia, Lithuania and Latvia. The middle stratum contains Austria, Belgium, Finland and the United Kingdom as warned, and Poland and Portugal as controls. The high stratum contains Hungary as the only warned country against Spain, Ireland, Italy and Romania as controls.

### Appendix C. Reproduction

The pipeline runs with a fixed seed of zero in a single ordered sequence: the identification gate, the conditioner and policy-response assembly, the panel build, the named statistic, the two attacks and the supporting statistics, with shared estimation helpers; then the eight registered attacks with their two constructions each; then the envelope. Machine-readable outputs are written at every stage. The pipeline was re-run end to end after completion and every results file reproduced byte-identically; every raw input file's sha256 digest matches the data manifest. The only stochastic elements are the seeded permutation draws, at 100,000 per reported p-value. The frozen transcripts of the superseded run, which record the withdrawn arms as they were computed, are retained unedited in the project audit directory.
