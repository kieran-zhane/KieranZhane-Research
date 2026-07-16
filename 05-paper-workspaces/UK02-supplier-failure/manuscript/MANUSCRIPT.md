# Energy-Supplier Failure and the Cap-Squeeze: How a Lagging Retail Price Cap Concentrated Supplier Insolvency in the British Energy Crisis

Target journal: Energy Economics (fallbacks: International Journal of Forecasting; International Review of Financial Analysis)
Status: G3 draft. All numbers computed from the audited pipeline (RESULTS.md Rev 2, 2026-07-15); reference verification log in `references/verified.csv`.
Visual abstract: `manuscript/visual_abstract.png`

---

## Abstract

A retail price cap that lags wholesale costs converts price spikes into supplier insolvency. We study the population of Great Britain's domestic energy suppliers over 2016–2025, constructing a multi-source-verified census of 56 failure events (51 domestic, including the Bulb special administration) in which two source-record errors are corrected against Ofgem primary documents and the 2021–22 event count matches the National Audit Office exactly. Failure was concentrated: the seven months from August 2021 to February 2022 contain 4.3–5.6% of supplier-months at risk but 51% of all domestic failures, a failure rate 17.6–23.2 times higher than outside the window (both at-risk conventions reported; descriptive). Population Poisson hazard models with census-count exposure show that the dominant correlate is not the wholesale price level but the cap-squeeze, defined as the shortfall between the default-tariff cap's wholesale allowance and the market wholesale cost of a typical dual-fuel customer. The hazard ratio is 2.7–3.0 per £500/yr of shortfall. Conditional on the squeeze, the raw gas-price gradient is absorbed; this is a mediation decomposition, not a protective effect. Unlike raw prices, the squeeze carries one- and two-quarter-ahead signal (hazard ratios 1.86 and 1.43), and its allowance side is fixed ex ante by the regulator, so a squeeze-based monitoring indicator is implementable in real time. Because failure costs were mutualised through supplier-of-last-resort levies, the squeeze-hazard gradient bears directly on retail market design: cap indexation frequency (Ofgem's post-crisis quarterly resets) and the financial-resilience regime.

(235 words)

## Highlights

- A verified census of 56 GB energy-supplier failures, 2016–2025
- 51% of failures in 7 of 120 months: rates 17.6–23.2x higher in the crisis window
- Cap-squeeze dominates prices: hazard ratio 2.7–3.0 per £500/yr shortfall
- The squeeze leads failures by 1–2 quarters; its allowance side is set ex ante
- Results support quarterly cap indexation and financial-resilience rules

JEL classification: G33; L51; L94; Q41; Q48

Keywords: energy supplier failure; retail price cap; supplier of last resort; survival analysis; energy crisis; retail market design

---

## 1. Introduction

Between August 2021 and February 2022, twenty-six domestic energy suppliers in Great Britain ceased trading, more than half of all domestic supplier failures recorded in the decade 2016–2025, and the market's seventh-largest supplier, Bulb Energy, entered a taxpayer-backed special administration [1,2]. The proximate trigger is well known: the global gas price shock that began in mid-2021. The price shock alone is nevertheless a poor explanation of the incidence of failure. Wholesale prices remained extreme through 2022 and 2023, when almost no suppliers failed; and the suppliers that failed did so within a narrow window. The missing ingredient is regulatory: since January 2019, the revenue that a GB supplier could earn from its default-tariff customers has been fixed by Ofgem's price cap [3,4], whose wholesale-cost allowance is set in advance of each cap period from previously observed market prices. When spot and forward costs surged ahead of the allowance, the cap converted a price spike into a regulated margin squeeze, with retail revenue capped at a level reflecting earlier costs while input costs were incurred at current ones. The squeeze, not the price level, is where the failures cluster.

This paper quantifies that mechanism on the population of GB domestic suppliers. The setting matters beyond Great Britain: retail price regulation of default tariffs exists in many liberalised electricity and gas markets, the 2021–22 gas shock was global in its reach and burden [5], and the design question of who holds the wedge between capped retail prices and spiking wholesale costs, and with what buffer, recurs wherever caps and competitive retail coexist. In Great Britain the wedge landed on thinly capitalised retail suppliers, and when they failed, the costs were mutualised across all consumers through supplier-of-last-resort (SoLR) levies and the Bulb special administration [1,2]. Ofgem's post-crisis reforms, namely quarterly cap indexation from October 2022 [6] and a financial-resilience regime for suppliers [7], are policy answers to the squeeze-hazard relationship this paper measures.

We make five contributions. The first is data: we compile and verify a census of 56 GB energy-supplier failure events over 2016–2025 (51 domestic, including Bulb; 5 non-domestic-only), each event corroborated by archived sources, with every 2021–22 event carrying three to five independent sources. Verification against Ofgem primary documents corrected two errors that propagate through widely cited published failure lists, namely the appointed SoLR for Solarplicity (EDF Energy, not SSE) and the failure date of Toto Energy (23 October 2019, not 18 December), and the resulting crisis count matches the National Audit Office's June-2022 figures exactly [1]. The census, with per-event sources and recorded count conflicts, is released with the paper.

The second is description: we document a pronounced temporal concentration. The window August 2021–February 2022 contains 4.28–5.57% of supplier-months at risk (depending on the at-risk counting convention, both reported) but 26 of 51 domestic failures (51.0%), a rate ratio of 17.6–23.2 relative to all other months. Because the window was chosen after inspecting the data, we present the associated exact binomial p-values (1.5 × 10⁻¹⁹ to 2.3 × 10⁻²²) as descriptive, not confirmatory.

The third is mechanism: in quarterly Poisson hazard models on the full census with the count of active suppliers as exposure, the cap-squeeze, defined as the cap's wholesale allowance minus the contemporaneous market wholesale cost of a typical dual-fuel customer with both on a consistent consumption basis, dominates the raw price level. The failure hazard ratio is 2.73–3.03 per £500/yr of allowance shortfall. In a joint specification the squeeze coefficient strengthens while the gas-price gradient is absorbed; we are explicit that this is a conditional (mediation) decomposition, that collinearity diagnostics rule out an artifact, and that the conditional gas coefficient below one must not be read as a protective effect.

The fourth is early-warning content: the squeeze, unlike the raw gas price, carries statistically significant one-quarter-ahead (hazard ratio 1.86, p = 0.012) and two-quarter-ahead (1.43, p = 0.032) signal. This matters for policy because the allowance side of the squeeze is set ex ante by the regulator and the market side is observable daily: a squeeze-based supervisory indicator is implementable in real time, before failures materialise. We do not claim more than the lags support: the raw price level has no significant lagged association, so the early-warning content runs through the squeeze.

The fifth is design implications: we read the results against Ofgem's post-crisis reforms, namely indexation frequency (quarterly cap resets shorten and shrink feasible squeezes) and the financial-resilience regime (capital and ringfencing requirements size suppliers' buffers against the residual squeeze), and against the contrasting case of the February 2021 Texas crisis, where the design placed the same wedge directly on households (Section 7.4).

The design has clear limits. The analysis is an observational population-hazard study with 40 quarters and one dominating episode; all estimates are hazard associations, not causal effects. We report both at-risk conventions (end-of-quarter, as published by the data source, and the look-ahead-free start-of-quarter convention), flag all post-hoc statistics as descriptive, and confine supplier-level survival analysis (Kaplan–Meier and Cox) to an explicitly caveated named subsample.

The remainder of the paper proceeds as follows. Section 2 positions the paper in the literatures on retail energy market design and firm-survival modelling. Section 3 sets out the institutional machinery: the cap, the SoLR regime, the crisis, and the reforms. Section 4 describes the data and the census verification method. Section 5 specifies the models. Section 6 presents results, Section 7 the policy discussion, Section 8 limitations, and Section 9 concludes.

## 2. Literature

### 2.1 Retail energy market design and price caps

Great Britain ran an early and much-studied experiment in retail energy competition, and its trajectory (full liberalisation, an entry wave, rising regulatory intervention, and finally a universal default-tariff cap) is extensively documented. Littlechild [8] traces the regulatory tightening of 2008–2016 and argues that successive interventions eroded the competitive process they were meant to protect. A large empirical literature explains why regulators intervened anyway: residential customers exhibit substantial inertia and pay persistent premia on default tariffs, as Hortaçsu, Madanizadeh and Puller [9] document for Texas. Pollitt and Brophy Haney [10] described the early re-regulation of the GB residential market as a partial dismantling of retail competition well before the cap. For Great Britain, the Competition and Markets Authority's two-year energy market investigation [11] quantified the detriment from the "loyalty penalty" and paved the way for the Domestic Gas and Electricity (Tariff Cap) Act 2018 [3]. Related GB work evaluates specific interventions: non-discrimination clauses raised rather than lowered prices [12,13], and switching behaviour responds to much more than price [14].

A second strand studies what price regulation does to retail market structure. Simshauser [15] analyses price discrimination and the "modes of failure" of deregulated retail markets, and with Whish-Wilson [16] contrasts Australian jurisdictions with and without price regulation; Esplin et al. [17] evaluate the re-imposition of regulated offers in Australia. Brown, Eckert and Olmstead [18] study the procurement design behind regulated default supply in Alberta; the question of who carries wholesale risk for default customers is a design choice, not an accident. Joskow's synthesis of liberalisation lessons [19] stresses that retail competition rests on wholesale risk being managed by adequately capitalised intermediaries.

The 2021–22 energy crisis stress-tested these designs in opposite directions. In Texas, winter storm Uri exposed retail customers of pass-through retailers (most prominently Griddy) directly to days of scarcity-level wholesale prices [20,21]; Levin et al. [22] draw the general lesson that extreme events reveal who in the supply chain actually bears wholesale risk. In Great Britain the cap pointed the same risk the other way, onto supplier balance sheets. Guan et al. [5] document the global scale of the household cost burden of the crisis. What is missing from this literature is a quantitative link from the regulated margin to supplier failure: the GB failure wave is described in official investigations [1,2] and market commentary, but we are not aware of a peer-reviewed estimate of the relationship between the cap's wholesale-allowance shortfall and the population failure hazard. That is the gap this paper fills.

The absence reflects data availability and disciplinary separation. Retail-price and market-structure researchers rarely model firm exit; credit-risk researchers rarely model regulated tariff mechanics; and the raw material, a dated census of supplier failures with a defensible at-risk denominator, has not existed in citable form. The event lists that circulate are maintained by price-comparison and consultancy websites, disagree with each other, and, as we show in Section 4.1, contain errors. Assembling and verifying that census, and pairing it with the regulator's own census of active suppliers and cap-cost series, is what allows the design question to be asked quantitatively.

### 2.2 Firm survival and hazard modelling

Methodologically the paper draws on the survival-analysis toolkit: non-parametric survival estimation [23], proportional-hazards regression [24], and count-data models for event rates [25]. In corporate-failure prediction, hazard models superseded static discriminant scores [26] because they use the full time-at-risk structure of panel data [27]; Lane, Looney and Wansley [28] introduced Cox regression to bank-failure prediction, a setting that parallels ours in that a regulated intermediary fails when a margin is squeezed faster than its capital can absorb. The industrial-organisation literature on firm survival establishes the stylised facts we test in the GB supplier population: exit hazards decline with firm age and vary with entry-cohort conditions [29,30].

Our primary specification is a population-level Poisson hazard model: quarterly failure counts with the census count of active suppliers as exposure. This design needs no firm-level covariates and therefore runs on the complete population. That property matters here, because the firm-level data that would support a full Cox analysis (incorporation dates for all licensees) are incomplete in public sources, and conditioning on data availability would select against the small, young suppliers that failed (Sections 4.4 and 8). With common (market-wide) covariates, the Poisson incidence-rate ratio equals the individual hazard ratio, so the population model estimates the quantity of interest without the selection problem.

### 2.3 Positioning

The paper connects these strands: it treats a retail price cap as a determinant of the regulated intermediary's survival margin and estimates the resulting hazard gradient on a verified census. Relative to the market-design literature it adds the failure-hazard quantification; relative to the survival literature it adds a setting in which the squeezed margin is set by a regulator, in advance, and is therefore both measurable and policy-adjustable.

## 3. Institutional setting

### 3.1 The GB retail market and the entry wave

Following full retail liberalisation, the GB domestic supply market experienced a policy-encouraged entry wave in the 2010s. Ofgem's census of active domestic suppliers (data portal, retail market indicators [31]) counts 40 active suppliers at end-2015, a peak of 70 in the March and June 2018 snapshots (a peak independently confirmed by the National Audit Office [1]), and 17 by December 2025.¹ Many entrants were small, asset-light retailers with limited hedging programmes and thin capital; official reviews concluded that licensing and ongoing prudential requirements were light relative to the wholesale-market risks suppliers carried [1].

¹ Counting-basis footnote: the portal series counts active licensed domestic suppliers with customers, excluding white-label brands. Ofgem's State of the Market highlights (January 2026) cites "22 active suppliers" on a different counting basis [32]; the portal series is this paper's stated basis throughout.

### 3.2 The default tariff cap and the mechanics of the squeeze

The Domestic Gas and Electricity (Tariff Cap) Act 2018 [3] required Ofgem to cap standard variable and default tariffs; the cap took effect on 1 January 2019 [4]. The cap is built bottom-up from cost allowances (wholesale energy, network charges, policy costs, operating costs, an earnings margin) for a typical dual-fuel customer. The wholesale allowance, the dominant and most volatile component, is indexed to wholesale prices observed over a window that closes before the cap period begins, and until late 2022 each cap period lasted six months [4,6]. The methodology is backward-looking by design: it reimburses the procurement cost of a supplier that hedged its default-tariff book gradually over the preceding observation window. A supplier that hedged exactly on the methodology's schedule would be revenue-neutral through a price spike. Every deviation from that schedule left the supplier buying some volume at spot, and small entrants deviated systematically, because hedging a growing, churning customer book on thin collateral is expensive [1].

The design consequence is mechanical: when wholesale prices rise quickly, the allowance reflects the past observation window while suppliers buy energy at current prices, for customer volumes they cannot refuse to serve and at tariffs they cannot raise. The faster and larger the rise, and the longer the reset interval, the larger and longer the feasible shortfall. Falling markets reverse the sign: the allowance then exceeds current costs. A second timing feature compounded the 2021 episode. The level that took effect in October 2021 had been fixed months earlier, from an observation window that closed before the spike accelerated, so the reset arrived already obsolete and the next one was six months away.

We call the difference between the cap's wholesale allowance and the contemporaneous market wholesale cost of the typical dual-fuel customer the cap-squeeze (negative = shortfall). On the consistent consumption basis defined in Section 4.3, the squeeze averaged −£480/yr per customer in 2021 Q3, −£975/yr in 2021 Q4 and −£976/yr in 2022 Q1. In late 2021, that is, a supplier serving a typical default-tariff customer faced a market wholesale cost roughly £1,000/yr above what the cap allowed it to recover. The squeeze then swung to +£2,107/yr in 2023 Q1 after the allowance had caught up with (by then falling) market prices. On the portal's restated basis, the cap's wholesale allowance was £385/yr in summer 2021 and £520/yr in the 2021/22 winter period [33], while the total cap level rose from £1,216/yr (2021/22 winter) to £4,059/yr (January–March 2023) as the methodology absorbed the crisis (Appendix B).

### 3.3 Failure machinery: SoLR and special administration

When a supplier fails, Ofgem revokes its licence and appoints a Supplier of Last Resort (SoLR), another licensee, selected at speed, that absorbs the failed supplier's customers so that no household loses supply. The SoLR inherits a customer book it did not hedge for and must honour the failed supplier's customer credit balances; it can claim these otherwise-unrecoverable costs (including the cost of buying energy for the inherited book at crisis prices) as a Last Resort Supply Payment, recouped through an industry levy on network charges and therefore spread across all consumers' bills over subsequent years [1]. Failure costs are consequently not avoided by consumers; they are deferred and redistributed. For a supplier too large for the SoLR route, namely Bulb Energy with roughly 1.6–1.7 million customers, the Energy Special Administration Regime was used for the first time in November 2021, with taxpayer financing until the transfer to Octopus Energy in December 2022 [1,2]. Both channels mutualise failure costs, so the counterparty risk of the retail sector is ultimately socialised.

### 3.4 The 2021–22 crisis

Gas and electricity day-ahead prices began climbing in mid-2021 and reached record levels by the autumn (Figure 1b). The quarterly failure counts in our census track the squeeze, not the price peak: 10 domestic failures in 2021 Q3, 14 in 2021 Q4 (the quarter with the deepest squeeze, −£975/yr), 2 in 2022 Q1, and then a single further failure in July 2022 and none at all in 2023 or 2024. This pattern holds despite the price peak occurring in 2022, because cap resets in April and October 2022 raised the allowance substantially. The peak failure months were September 2021 (9 events), November 2021 (9) and October 2021 (4). In total the crisis window August 2021–February 2022 contains 26 of the 51 domestic failures in the decade.

### 3.5 Post-crisis reforms

Ofgem's August 2022 decision moved the cap to quarterly updates, shortened the notice period between announcement and implementation, and added backwardation costs to the wholesale methodology [6]; all three changes reduce the feasible size and duration of a squeeze. From April 2023, a financial-resilience decision required suppliers to ringfence Renewables Obligation receipts attributable to domestic supply and enhanced the Financial Responsibility Principle in supply licences [7], addressing the buffer side: how much shock a supplier must be able to absorb before its failure is mutualised. Section 7 reads our estimates against both reforms.

## 4. Data

Table 1 summarises all data sources, spans and licences. All raw downloads are documented with URLs, retrieval timestamps and SHA-256 checksums in the repository manifest (`data/raw/MANIFEST.md`); the full pipeline (download → cleaning → analysis → figures) is reproducible from five numbered scripts (Section: Data and code availability).

Table 1: Data provenance. All Ofgem data-portal series are Crown copyright, Open Government Licence v3.0. The failure-event census is compiled by the authors from the cited primary and secondary sources.

| Dataset | Contents | Span | Source / licence |
|---|---|---|---|
| Failure-event census | 56 events: ceased-trading date, SoLR appointed, approx. domestic customers, per-event source URLs, recorded count conflicts | 2016–2025 | Compiled: Ofgem press releases/guidance + five published failure lists [34–38]; archived 2026-07-15 |
| Active domestic suppliers | Quarterly census counts by fuel type (GB), end-of-quarter snapshots | Dec 2004 – Dec 2025 | Ofgem data portal [31], OGL v3 |
| Supplier entries and exits | Quarterly counts | 2016 Q1 – 2025 Q4 | Ofgem data portal [31], OGL v3 |
| Electricity day-ahead baseload | Monthly average, £/MWh (GB) | Jun 2010 – Mar 2026 | Ofgem data portal [39], OGL v3 |
| Gas day-ahead (NBP) | Monthly average, p/therm | Oct 2009 – Mar 2026 | Ofgem data portal [39], OGL v3 |
| Spark and dark spreads | Monthly, £/MWh; spark (central efficiency) used | Oct 2007 – Mar 2026 | Ofgem data portal [39], OGL v3 |
| Cap cost components (Direct Debit) | Cap level and wholesale allowance per cap period, £/yr, typical dual-fuel customer; restated at current TDCVs | 2018/19 winter – Jul–Sep 2026 (24 periods) | Ofgem data portal [33], OGL v3 |
| Named supplier spells | 71 spells; 29 with entry year from Wikipedia infoboxes | 2004–2025 | MediaWiki API [40], CC BY-SA |

### 4.1 The failure-event census: construction and verification

No single machine-readable list of GB supplier failures exists. We compile the census event-by-event from Ofgem press releases and guidance pages together with five independently maintained published failure lists [34–38], all fetched and archived (HTTP 200, hashes recorded) on 15 July 2026. Validation is enforced in code: every event row must carry at least one fetched source URL, and every 2021–22 event at least two independent sources (in practice all 32 events of 2021–22 carry three to five). Where sources conflict on dates (announcement versus SoLR-appointment, typically ± days), the discrepancy is recorded in the event row; the analysis is monthly and quarterly, so day-level discrepancies do not move any estimate.

The verification pass against Ofgem primary documents is itself a data-quality contribution, because the secondary lists, which are widely quoted in commentary, contain errors that we correct and document. Two are material: (i) two lists name SSE as the SoLR for Solarplicity (August 2019), whereas Ofgem's press release appoints EDF Energy [41]; (ii) one list dates Toto Energy's failure to 18 December 2019, whereas Ofgem's release establishes 23 October 2019 [42]. Both corrections were subsequently confirmed by an independent audit of this pipeline against archived and live Ofgem pages. Where customer counts conflict across sources, we record the conflict in the event row rather than silently choosing: Bulb is carried at 1.7 million customers (three lists) against the NAO's ~1.6 million [1]; Avro Energy at 580,000 (four lists) against one list's 600,000.

The census comprises 56 events: 51 domestic-supplier failures (including the Bulb special administration) and 5 non-domestic-only failures, the latter flagged and excluded from the domestic analysis. Domestic failures by year: 2016: 1; 2018: 7; 2019: 8; 2020: 4; 2021: 26; 2022: 3; 2025: 2 (none in 2017, 2023, 2024). Approximately 5,934,250 domestic customer accounts were transferred to SoLRs or placed in special administration across the 51 events. As external ground truth, the NAO's June-2022 investigation reports 28 suppliers entering the SoLR process since July 2021 plus Bulb in special administration; our pipeline reproduces exactly 28 SoLR events over August 2021–February 2022 (including the non-domestic events) plus Bulb [1]. The full census is Appendix Table A1/A2.

### 4.2 At-risk denominators and counting conventions

The at-risk population is Ofgem's quarterly census of active domestic suppliers [31], the complete population, independent of our event list's construction. One feature is disclosed here because it moves headline magnitudes: the portal snapshot labelled e.g. December 2021 is the end-of-quarter survivor count, so for 2021 Q4 it counts the 26 suppliers left after that quarter's 14 failures. Using it as exposure embeds look-ahead. We therefore dual-report every population-level statistic under both conventions: end-of-quarter (EOQ), matching the source's labelling, and start-of-quarter (SOQ), the previous quarter's end snapshot, which is look-ahead-free and is the convention we treat as the safer citation. The two conventions bracket all headline numbers (e.g. concentration rate ratio 23.2× EOQ vs 17.6× SOQ; Section 6).

### 4.3 Prices, the cap, and the squeeze on a consistent basis

Wholesale prices are Ofgem's monthly day-ahead series [39]: GB electricity baseload (£/MWh) and NBP gas (p/therm, converted at 29.3071 kWh/therm to £/MWh). The cap series is the data portal's cost-components series for Direct Debit payment [33]. As we verified against published cap levels and document in the repository, that series restates all cap periods at the current Typical Domestic Consumption Values (TDCVs: 2,700 kWh electricity, 11,500 kWh gas per year). For consistency, the market wholesale cost of the typical customer is computed on the same basis:

$$\text{market wholesale cost (£/yr)} = 2.7\,\text{MWh} \times \text{elec price (£/MWh)} + 11.5\,\text{MWh} \times \text{gas price (£/MWh)},$$

and the cap-squeeze is the cap's wholesale allowance minus this quantity, averaged monthly to quarters, defined as 0 before the cap existed. On this consistent basis the anchor values are −£975/yr (2021 Q4) and +£2,107/yr (2023 Q1). An earlier draft of the pipeline mixed consumption bases (2.9/12.0 MWh against the restated allowance), overstating squeeze magnitudes by about 8%; the audit identified and we corrected this. The squeeze is a market-wide measure of the unhedged margin on default-tariff supply at spot prices; individual suppliers' effective squeezes differed with their hedge cover, which is unobserved (Section 8).

### 4.4 The named-supplier subsample

For supplier-level survival analysis we need entry dates, which no public census provides for the full population (Ofgem aggregates small suppliers in its market-share tables). Founding years could be parsed from Wikipedia infoboxes [40] for 29 named spells (of 71 compiled), covering only 9 of the 51 domestic failures. Two selection problems follow, and we state them wherever the subsample is used: (i) the 2021 crisis casualties are mostly small suppliers without Wikipedia articles, so crisis events are under-represented; (ii) survivors enter the subsample through Wikipedia notability, which correlates with size and incumbency, so incumbent survival advantages are partly notability artifacts. Entry timing is year-precision (entry set to 1 July of the founding year). The population model of Section 5.1, which needs no names, is therefore the paper's primary estimate; the subsample results are corroborative.

### 4.5 Licences and redistribution

Ofgem data-portal series are Crown copyright under the Open Government Licence v3.0 and are redistributed with attribution. Wikipedia-derived entry years are CC BY-SA. The third-party failure-list pages archived for verification are copyrighted content: they are retained as a local verification archive only and are not redistributed with the repository; the census CSV instead carries their URLs per event.

## 5. Methods

### 5.1 Population-level Poisson hazard model (primary)

Let \(y_q\) be the count of domestic-supplier failures in quarter \(q\) (2016 Q1–2025 Q4; 40 quarters; 51 events) and \(N_q\) the count of active domestic suppliers. We estimate Poisson generalised linear models

\(y_q \sim \text{Poisson}(\mu_q), \qquad \log \mu_q = \log N_q + \beta_0 + \mathbf{x}_q'\boldsymbol\beta,\)

with the census count entering as offset (exposure), so \(e^{\beta_j}\) is the incidence-rate ratio per unit of covariate \(j\), which for market-wide covariates is the population failure hazard ratio [25,43,44]. The equivalence is worth stating because it is what licenses the hazard language for an aggregate model: if every active supplier faces a piecewise-constant hazard \(\lambda_q = \lambda_0 \exp(\mathbf{x}_q'\boldsymbol\beta)\) that depends only on market-wide covariates, the quarterly failure count is Poisson with mean \(N_q \lambda_q\) (up to the discreteness of within-quarter exits), and the aggregate Poisson regression with offset \(\log N_q\) recovers the same \(\boldsymbol\beta\) as the individual-level exponential hazard model, without requiring supplier identities [43,44]. Heterogeneity across suppliers in baseline hazard or exposure loads into overdispersion, which is why we pair the Poisson estimates with robust (HC0) standard errors and a negative-binomial re-estimate. Every model is estimated under both exposure conventions of Section 4.2 (offset \(\log N_q\) with \(N_q\) EOQ or SOQ). Covariates are scaled for interpretability: gas day-ahead per +£50/MWh; cap-squeeze per £500/yr of shortfall (the negative part; 0 pre-cap), accompanied by a cap-in-force dummy so the squeeze coefficient is identified within the cap era; spark spread (central efficiency) per +£10/MWh. The specifications are: M1, gas only; M2a, squeeze plus cap dummy; M2, gas plus squeeze plus cap dummy (a conditional/mediation decomposition, with collinearity diagnostics, namely pairwise correlation and variance inflation factors, reported so the conditional gas coefficient is not misread); M3, which re-estimates M2 as negative binomial (\(\alpha = 1\)) as an overdispersion robustness check; and M4, spark spread only (a generation-margin check motivated by the project's original title, not the retail mechanism). Lagged specifications L1a, L1b, L2a and L2b enter the gas price and the squeeze at one- and two-quarter lags on SOQ exposure, so that only information available before the failure quarter is used; these are the paper's only claims with predictive (as opposed to contemporaneous-association) content. Estimation uses statsmodels [45].

Two inference caveats govern interpretation throughout. First, the design is observational with a single dominating episode; we report hazard associations and reserve causal language for the discussion of mechanism design. Second, the crisis-window concentration statistic uses a window chosen after inspecting the data; its exact binomial p-value (the exact conditional test comparing Poisson intensities inside/outside the window, conditional on the total) is reported as descriptive.

### 5.2 Named-subsample survival models (corroborative)

On the 29-spell named subsample (9 failure events) we estimate Kaplan–Meier survival curves [23] on the age timescale by entry cohort (pre-2010 incumbents; 2010–2014 entrants; 2015+ entrants), with the log-rank statistic reported as descriptive given the selection mechanism of Section 4.4. A Cox model with time-varying market covariates [24] is estimated on the supplier-month panel (2,314 supplier-months, 2016-01–2025-12) with a ridge penalty (0.01) given 9 events, plus an unpenalised age-only specification; implementation in lifelines [46].

### 5.3 Figures and reporting

All figures are 300 dpi with an Okabe–Ito colour-blind-safe palette; palette discriminability under protan/deutan simulation [47] is validated computationally in the pipeline (minimum pairwise \(\Delta E\) across each figure's mark set 33.8–91.9, all passing the \(\geq 12\) threshold, with line styles and direct labels as secondary encoding). Units are SI-based throughout (£/MWh; £/yr; MWh/yr).

## 6. Results

### 6.1 Temporal concentration on the squeeze window

Figure 1 shows the raw anatomy of the decade: monthly failures (panel a), wholesale prices (panel b), and the cap-squeeze (panel c). The failure cluster sits on the squeeze trough, not the price peak: prices peaked in 2022, when the reset cap had already restored the allowance and failures had stopped.

Table 2: Temporal concentration of domestic supplier failures, August 2021–February 2022 (7 of 120 months). The window was chosen after inspecting the data; p-values are descriptive. EOQ = end-of-quarter exposure (source convention, embeds look-ahead); SOQ = start-of-quarter (look-ahead-free).

| Quantity | EOQ | SOQ |
|---|---|---|
| Failures in window | 26/51 (51.0%) | 26/51 (51.0%) |
| Supplier-months in window | 214/4,998 (4.28%) | 282/5,067 (5.57%) |
| Exact binomial p (descriptive) | 2.3 × 10⁻²² | 1.5 × 10⁻¹⁹ |
| Failure rate in window (per 100 supplier-months) | 12.15 | 9.22 |
| Failure rate outside window | 0.52 | 0.52 |
| Rate ratio | 23.2× | 17.6× |

Under either convention, a window containing roughly one-twentieth of the decade's supplier-months contains half its failures, at a failure rate 17.6–23.2 times the rate prevailing in the other 113 months. The peak months (September 2021 with 9 failures, November 2021 with 9, and October 2021 with 4) bracket the October 2021 cap reset, whose allowance was already obsolete on arrival.

### 6.2 The cap-squeeze dominates the price level

Table 3 reports the population hazard models; Figure 3 plots the fitted M2a gradient against the quarterly data.

Table 3: Population Poisson hazard models, 2016 Q1–2025 Q4 (40 quarters, 51 events; offset log active suppliers; HC0 robust standard errors). Hazard-ratio estimates; associations, not causal effects.

| Model (offset basis) | Covariate | Hazard ratio | 95% CI | p |
|---|---|---|---|---|
| M1 (EOQ) | gas day-ahead, per +£50/MWh | 5.25 | 1.98–13.97 | 0.0009 |
| M1 (SOQ) | gas day-ahead, per +£50/MWh | 4.67 | 2.00–10.87 | 0.0004 |
| M2a (EOQ) | cap squeeze, per £500/yr shortfall | 3.03 | 1.94–4.74 | 1.2 × 10⁻⁶ |
| M2a (SOQ) | cap squeeze, per £500/yr shortfall | 2.73 | 1.95–3.82 | 4.9 × 10⁻⁹ |
| M2 joint (EOQ) | cap squeeze | 11.80 | 3.32–41.92 | 0.0001 |
| M2 joint (EOQ) | gas (conditional on squeeze) | 0.10 | 0.02–0.67 | 0.017 |
| M2 joint (SOQ) | cap squeeze | 9.42 | 2.87–30.90 | 0.0002 |
| M2 joint (SOQ) | gas (conditional on squeeze) | 0.12 | 0.02–0.77 | 0.025 |
| M3 NB robustness (EOQ, $\alpha = 1$) | cap squeeze | 6.48 | 2.00–21.04 | 0.002 |
| M3 NB robustness | gas | 0.25 | 0.03–1.86 | 0.18 (n.s.) |
| M4 (EOQ) | spark spread (central eff.), per +£10/MWh | 1.42 | 1.12–1.81 | 0.003 |

Three results stand out. First, the raw gas price is strongly associated with contemporaneous failure hazard (M1: hazard ratio 4.67–5.25 per +£50/MWh), which is the reading in which price spikes alone account for failure. Second, the squeeze alone (M2a) is a tighter and more stable correlate: hazard ratio 2.73–3.03 per £500/yr of allowance shortfall, with the SOQ (look-ahead-free) estimate the more precisely determined (p = 4.9 × 10⁻⁹). Third, when both enter jointly (M2), the squeeze coefficient strengthens (9.42–11.80) while the gas coefficient falls below one (0.10–0.12).

The M2 reversal requires careful reading, and we give it the conditional interpretation the design supports. It is not a collinearity artifact: on the estimation sample the gas–squeeze correlation is 0.28 and all variance inflation factors lie in 1.18–1.32. It is a mediation-style decomposition identified by the quarters in which the two covariates decouple: post-2022 quarters combine high gas prices with large positive allowances (+£2,107/yr in 2023 Q1) and zero failures, while 2021 Q4 combines a −£975/yr shortfall with 14 failures. Once the cap-versus-cost margin is held fixed, the raw price gradient is absorbed. The conditional gas hazard ratio below one must not be read as high gas prices being protective; it says that the gas price's association with failure runs through the squeeze. Consistent with this, the negative-binomial robustness check (M3) attenuates the conditional gas term to non-significance while the squeeze term survives. The spark spread (M4), a generation margin included because the project's original working title invoked it, is positively associated with failure hazard (1.42 per +£10/MWh) but is a robustness check, not the retail mechanism: retail suppliers do not earn the spark spread.

The magnitudes are large in economic terms. The M2a gradient of 2.73–3.03 is expressed per £500/yr of shortfall, and the realised squeeze reached −£975/yr in 2021 Q4, nearly two full increments of the gradient. That is how a market that produced 25 failures in the 113 months outside the window (a rate of 0.52 per 100 supplier-months) produced fourteen in a single quarter. Figure 3 makes the same point non-parametrically: the price-cap-era quarters trace a convex hazard curve in the squeeze, with the deep-shortfall quarters of 2021–22 sitting far off the mass of near-zero-failure quarters at positive margins. The fitted curve is a two-parameter description of 28 quarters, and we do not rely on its exact shape; what the figure establishes is that no positive-margin quarter in the cap era produced a failure rate comparable to the shortfall quarters.

### 6.3 Early-warning content runs through the squeeze

Table 4: Lagged specifications (SOQ exposure; only pre-quarter information). Lag-model dispersion is elevated (Pearson \(\chi^2/\mathrm{df}\) 2.8–5.3); confidence intervals should be read cautiously.

| Spec | Covariate | Hazard ratio | 95% CI | p |
|---|---|---|---|---|
| L1a | gas, lagged 1 quarter | 1.99 | 0.81–4.92 | 0.14 (n.s.) |
| L1b | cap squeeze, lagged 1 quarter | 1.86 | 1.15–3.00 | 0.012 |
| L2a | gas, lagged 2 quarters | 0.80 | 0.39–1.63 | 0.53 (n.s.) |
| L2b | cap squeeze, lagged 2 quarters | 1.43 | 1.03–1.99 | 0.032 |

The gas price level has no significant lagged association with failure: the contemporaneous M1 gradient does not survive as a leading indicator. The cap squeeze does carry lagged signal, one quarter ahead (hazard ratio 1.86 per £500/yr, p = 0.012) and, more weakly, two quarters ahead (1.43, p = 0.032). The paper's predictive claim is therefore narrow: contemporaneous hazard association with the squeeze, plus modest lagged signal through the squeeze, rather than general early-warning prediction from raw market prices. The policy relevance of even this narrow claim comes from the squeeze's construction: its allowance side is published by Ofgem before each cap period begins, and its market side is observable daily, so the indicator is computable in real time by the regulator (Section 7.3). Two mechanisms plausibly generate the lag structure, and the data cannot separate them: a genuine delay between margin erosion and insolvency (losses take time to exhaust capital, and the SoLR process itself takes weeks), and serial correlation in the squeeze (a quarter of deep shortfall tends to be followed by another). Under either mechanism the operational content is the same: a deep published shortfall this quarter is associated with elevated failure hazard next quarter, which is the window in which supervisory intervention is feasible.

### 6.4 Named-subsample survival: cohorts and age

Table 5: Kaplan–Meier by entry cohort, named subsample (29 spells, 9 events; Wikipedia-sourced entry years; log-rank descriptive given notability selection).

| Cohort | n | Events | $S(10\,\mathrm{y})$ | Median survival |
|---|---|---|---|---|
| pre-2010 incumbent | 15 | 2 | 1.00 | not reached |
| 2010–2014 entrant | 4 | 2 | 0.38 | 8.4 y |
| 2015+ entrant | 10 | 5 | 0.34 | 6.3 y |

Survival separates by cohort (Figure 2; log-rank \(\chi^2 = 12.58\), p = 0.002, descriptive): no pre-2010 incumbent in the subsample fails within ten years of entry, while the 2015+ entrant cohort's ten-year survival is 0.34 with median survival 6.3 years. Both selection caveats of Section 4.4 apply, and in particular survivors enter via Wikipedia notability, which favours incumbents, so we read the cohort contrast as directional corroboration of the entry-cohort stylised facts [29,30], not as an estimate.

The time-varying Cox model on the same panel (29 suppliers, 2,314 supplier-months, 9 events; ridge 0.01) is underpowered for market-wide covariates, as expected given that it excludes most crisis casualties: gas 0.970 per +£10/MWh (0.789–1.192, p = 0.77); squeeze shortfall 0.942 per £500/yr (0.403–2.202, p = 0.89); age 0.972 per year (0.933–1.012, p = 0.17). The unpenalised age-only specification recovers the established age gradient: hazard ratio 0.836 per additional year of age (0.725–0.964, p = 0.014), directionally consistent with the cohort contrast. The population model of Section 6.2 remains the paper's estimate for market-wide covariates.

### Figures

![](figures/Figure_1.png)

Figure 1: The 2021 cap-squeeze failure cluster. (a) Monthly GB domestic supplier failures (SoLR appointments plus the Bulb special administration), 2015–2025; (b) GB day-ahead wholesale prices, monthly averages, £/MWh (gas converted from p/therm at 29.3071 kWh/therm); (c) price-cap wholesale allowance minus contemporaneous market wholesale cost, typical dual-fuel Direct-Debit customer on the current-TDCV basis, £/yr, where negative (vermillion) = squeeze; 2021 Q4 quarterly mean −£975/yr. Shaded band: August 2021–February 2022. Sources: Ofgem data portal [31,33,39]; failure census (Appendix A). (File: `figures/Figure_1.png`.)

![](figures/Figure_2.png)

Figure 2: Kaplan–Meier survival of GB domestic suppliers by entry cohort, named subsample (29 suppliers, 9 failures; entry years from Wikipedia infoboxes, year precision; notability-selection caveat in Section 4.4). Shaded: 95% confidence intervals. Log-rank \(\chi^2 = 12.6\), p = 0.002 (descriptive). (File: `figures/Figure_2.png`.)

![](figures/Figure_3.png)

Figure 3: Cap-squeeze margin versus realised failure hazard, price-cap era (2019 Q1–2025 Q4). Points: quarters (x = cap wholesale allowance − market wholesale cost, £/yr, current-TDCV basis; y = domestic failures per 100 supplier-months, end-of-quarter exposure). Curve: Poisson fit (M2a) with 95% CI. (File: `figures/Figure_3.png`.)

## 7. Policy discussion

### 7.1 Converting price risk into supplier credit risk, and then mutualising it

A price cap that lags costs does not eliminate the wedge between what energy costs and what households pay; it assigns it. Over August 2021–February 2022 the GB design assigned roughly £1,000 per typical customer per year (the 2021 Q4–2022 Q1 squeeze) to supplier balance sheets. For well-capitalised, well-hedged suppliers this was absorbable; for the entry wave of the late 2010s it was not, and 26 of them failed within seven months. The failure costs did not disappear: SoLR levies are recouped through network charges on all consumers, and the Bulb administration was financed by the taxpayer until the Octopus transfer [1,2]. The cap therefore functioned, ex post, as a forced intertemporal transfer: households paid less than cost during the squeeze and repaid the difference afterwards, rerouted through insolvency processes and the associated deadweight and disruption (nearly six million customer accounts were transferred across the decade's failures). Our estimates quantify the conversion rate: each £500/yr of allowance shortfall was associated with a 2.7–3.0-fold multiplication of the population failure hazard (Table 3), and at the trough the realised failure rate reached 12 per 100 supplier-months (Table 2).

### 7.2 Indexation frequency

The squeeze exists because the allowance is reset discretely from a backward-looking window. Its feasible depth scales with how much markets can move within one reset interval plus the observation lag. Ofgem's August 2022 move to quarterly updates with a shorter notice period [6] roughly halves the reset interval that applied in 2021. On our hazard gradient, design changes that cap the achievable shortfall translate multiplicatively into hazard: a squeeze held to half its 2021 Q4 depth (−£975/yr) would, on the M2a gradient, be associated with roughly a 2.7–3.0-fold lower hazard multiplier per £500/yr avoided. We state this as gradient arithmetic, not an out-of-sample forecast, because the gradient is identified overwhelmingly by one episode. The direction and the mechanism are nonetheless what the reform targets, and the post-reform record in our census, namely zero domestic failures in 2023–2024 despite volatile prices and with the allowance tracking costs (Figure 1c), is consistent with it. The residual trade-off is pass-through speed: faster indexation shifts volatility back to households, which is the reason caps exist. Indexation frequency is therefore a choice of where to sit between the Texas and 2021-GB poles (Section 7.4). Two further design margins follow from the mechanics in Section 3.2. First, the observation-window lag matters independently of period length: an allowance computed from a window that closes months before implementation guarantees staleness in fast markets, so shortening the announcement-to-implementation gap, the second element of the August 2022 decision [6], reduces the squeeze without touching household-facing volatility. Second, symmetric treatment of the downside matters for market structure: the large positive margins of 2023 (+£2,107/yr in 2023 Q1 on our measure) were the mirror image of the 2021 shortfall, and a methodology that overshoots on the way down transfers from households to incumbents just as the 2021 configuration transferred from entrants to the levy base.

### 7.3 Financial resilience and a squeeze-based supervisory indicator

The complementary lever is the buffer suppliers must hold against the squeeze that indexation still permits. Ofgem's financial-resilience regime, comprising ringfencing of Renewables Obligation receipts and an enhanced Financial Responsibility Principle [7], targets the failure amplifiers of 2021, when customer credit balances and accrued RO obligations functioned as unsecured working capital that was lost in insolvencies and recovered through levies [1]. Our lag results add an operational point. Because the allowance side of the squeeze is set ex ante and the market side is observable daily, the regulator can compute every supplier's prospective squeeze exposure for the current and next cap period in real time, and the one-quarter-ahead hazard association (1.86 per £500/yr, p = 0.012) indicates that this quantity, unlike the raw price level, carried advance signal in the one large realisation available. A supervisory rule could tie intensified monitoring, stress-testing against announced-allowance scenarios, and capital or hedging attestations to the published squeeze path. This is a market-wide indicator rather than a supplier-level default model, and it is implementable with data the regulator already publishes.

### 7.4 The Texas mirror

The February 2021 Texas crisis is the contrasting case, and we confine the comparison to what our verified references support. There, scarcity-level wholesale prices persisted for days, and the design exposure ran the other way: customers of pass-through retailers such as Griddy faced the wholesale price directly and received very large bills, while several retailers defaulted on their obligations to the market [20,21,22]. Great Britain's cap put the same wedge on suppliers instead of households, and both designs ended with a socialised residual: Texan bills and market defaults were mutualised through securitisation and uplift, British failures through SoLR levies and a special administration. The common lesson is that the allocation of extreme wholesale risk is a design variable that must be chosen jointly with the buffer regime of whoever holds it, whether households (Texas), suppliers (GB 2021), or the state. The GB post-crisis package of faster indexation plus supplier resilience requirements is one coherent answer; explicit prudential regulation of retail intermediaries, as in banking [28], is a further extension.

### 7.5 Scope of the claim

Two boundaries apply. First, our estimates are hazard associations from one market and, dominantly, one episode; we do not claim the gradient is invariant to the reforms it motivated, since those reforms are intended to remove it. Second, the squeeze is not the only failure channel: the census contains a baseline of idiosyncratic exits in benign quarters, including Rebel Energy and Tomato Energy in 2025, when the allowance margin was positive (+£8/yr to +£298/yr quarterly means in 2025), so resilience policy cannot be reduced to squeeze management alone.

## 8. Limitations

Several limitations bound the design. The analysis is observational, with 40 quarters and one dominating episode supplying most of the identifying variation. All estimates are hazard associations; no counterfactual (a capless GB in 2021) is available, and we do not attempt structural identification of the cap's causal effect. The concentration-window statistics are post-hoc and labelled descriptive. Lagged models show elevated dispersion (Pearson \(\chi^2/\mathrm{df}\) 2.8–5.3), so their confidence intervals are indicative.

Exposure measurement is a second limitation. The at-risk series is a quarterly snapshot census; we dual-report end-of-quarter and look-ahead-free start-of-quarter conventions rather than suppressing the choice, and headline magnitudes move between them (23.2× vs 17.6×; M2 joint squeeze 11.80 vs 9.42). The census counting basis (active licensed suppliers with customers, white labels excluded) differs from at least one other Ofgem publication's basis (footnote 1).

Supplier-level data gaps constrain the firm-level analysis. Entry dates for the full population are unavailable in public sources: founding years exist for only 29 named spells covering 9 of 51 domestic failures, with Wikipedia-notability selection that favours incumbents. Incorporation dates for every failed supplier are obtainable from the Companies House API; that fix requires a registered API key (user registration pending at the time of writing) and is the immediate next step for this research programme, enabling a full-census Cox analysis. Until then, supplier-level results are corroborative and the population Poisson model is primary. Customer counts at failure are approximate, with conflicts recorded per event rather than resolved.

Mechanism measurement is approximate. The squeeze is a market-wide construct at spot prices on the typical-consumption basis; it proxies the unhedged default-tariff margin. Supplier-level hedge cover, tariff-mix, and customer-book composition are unobserved, so the estimated gradient averages over heterogeneous effective exposures. The cap series is the portal's restatement at current TDCVs; we match the market-cost basis to it, and note that this restatement (verified against published cap levels) means quoted cap levels differ from the values announced contemporaneously.

External validity is limited. The gradient is estimated on one national market under one cap methodology, most of whose identifying variation comes from a single global shock. Its portability to other capped retail markets is a hypothesis, not a finding. The mechanism (a discretely reset, backward-looking allowance meeting continuously repriced procurement) is nevertheless generic to lagged-indexation caps, and the qualitative prediction that failures cluster on the squeeze rather than the price level is testable wherever a cap methodology and a failure record coexist. Within Great Britain, the post-2022 reforms deliberately changed the data-generating process, so the estimated gradient describes the pre-reform design; that is what makes it useful as the counterfactual against which the reforms should be judged.

## 9. Conclusion

Using a newly verified census of every GB energy-supplier failure over 2016–2025, this paper shows that the supplier insolvency wave of 2021–22 was, in the data, a cap-squeeze phenomenon. Failures concentrated 17.6–23.2-fold in the seven months when the price cap's wholesale allowance fell up to £975/yr per typical customer short of market costs; the squeeze dominates the raw price level in population hazard models (2.7–3.0 per £500/yr of shortfall, with the price gradient absorbed once the squeeze is held fixed); and only the squeeze, whose allowance side the regulator sets in advance, carried one- to two-quarter-ahead signal. The costs of that wave were mutualised through SoLR levies and a special administration, which makes the squeeze-hazard gradient a market-design quantity: it prices the trade-off between how fast a cap tracks costs and how much failure risk the retail sector accumulates. Ofgem's post-crisis reforms, quarterly indexation and financial-resilience requirements, move both levers our estimates identify. The gradient reported here is the quantity against which those reforms should be evaluated.

---

## Data and code availability

All analysis is reproducible from the accompanying repository (paper workspace `UK02-supplier-failure`): `code/01_download.py` and `code/01b_compile_events.py` (data acquisition, event-census compilation, source archiving and validation), `code/02_clean.py` (processed panels), `code/03_analysis.py` (all statistics), `code/04_figures.py` (Figures 1–3), `code/05_palette_check.py` (palette validation), with pinned dependencies (`requirements.txt`) and a download manifest recording URL, retrieval timestamp and SHA-256 for every raw file. The failure-event census (`data/raw/supplier_failures.csv`), including per-event source URLs and recorded count conflicts, is released with the paper. Ofgem data-portal series contain public sector information licensed under the Open Government Licence v3.0. Supplier entry years derive from Wikipedia infoboxes (CC BY-SA; per-supplier pages listed in the repository). Archived copies of third-party web pages used for event verification are retained locally for audit and are not redistributed; their URLs are recorded per event. The visual abstract is generated by `manuscript/visual-abstract.py` from the processed data only.

## Declaration of interests

None.

---

## References

[1] National Audit Office. *The energy supplier market.* HC 68, Session 2022-23, 22 June 2022. https://www.nao.org.uk/reports/the-energy-supplier-market/

[2] National Audit Office. *Investigation into Bulb Energy.* HC 1202, Session 2022-23, March 2023. https://www.nao.org.uk/reports/investigation-into-bulb-energy/

[3] Domestic Gas and Electricity (Tariff Cap) Act 2018, c. 21. https://www.legislation.gov.uk/ukpga/2018/21/contents

[4] Ofgem. *Default tariff cap: decision – overview.* November 2018. https://www.ofgem.gov.uk/publications/default-tariff-cap-decision-overview

[5] Guan, Y., Yan, J., Shan, Y., Zhou, Y., Hang, Y., Li, R., Liu, Y., Liu, B., Nie, Q., Bruckner, B., Feng, K., Hubacek, K. Burden of the global energy price crisis on households. *Nature Energy* 8 (2023) 304–316. https://doi.org/10.1038/s41560-023-01209-8

[6] Ofgem. *Price cap: decision on changes to the wholesale methodology.* August 2022. https://www.ofgem.gov.uk/publications/price-cap-decision-changes-wholesale-methodology

[7] Ofgem. *Decision on strengthening financial resilience.* April 2023. https://www.ofgem.gov.uk/publications/decision-strengthening-financial-resilience

[8] Littlechild, S. Promoting competition and protecting customers? Regulation of the GB retail energy market 2008–2016. *Journal of Regulatory Economics* 55 (2019) 107–139. https://doi.org/10.1007/s11149-019-09381-0

[9] Hortaçsu, A., Madanizadeh, S.A., Puller, S.L. Power to Choose? An analysis of consumer inertia in the residential electricity market. *American Economic Journal: Economic Policy* 9(4) (2017) 192–226. https://doi.org/10.1257/pol.20150235

[10] Pollitt, M.G., Brophy Haney, A. Dismantling a competitive retail electricity market: residential market reforms in Great Britain. *The Electricity Journal* 27(1) (2014) 66–73. https://doi.org/10.1016/j.tej.2013.12.010

[11] Competition and Markets Authority. *Energy market investigation: final report.* June 2016. https://www.gov.uk/cma-cases/energy-market-investigation

[12] Hviid, M., Waddams Price, C. Non-discrimination clauses in the retail energy sector. *The Economic Journal* 122(562) (2012) F236–F252. https://doi.org/10.1111/j.1468-0297.2012.02537.x

[13] Waddams Price, C., Zhu, M. Non-discrimination clauses: their effect on British retail energy prices. *The Energy Journal* 37(2) (2016) 111–132. https://doi.org/10.5547/01956574.37.2.cpri

[14] Deller, D., Giulietti, M., Loomes, G., Waddams Price, C., Moniche, A., Jeon, J.Y. Switching energy suppliers: it's not all about the money. *The Energy Journal* 42(3) (2021) 1–26. https://doi.org/10.5547/01956574.42.3.ddel

[15] Simshauser, P. Price discrimination and the modes of failure in deregulated retail electricity markets. *Energy Economics* 75 (2018) 54–70. https://doi.org/10.1016/j.eneco.2018.08.007

[16] Simshauser, P., Whish-Wilson, P. Price discrimination in Australia's retail electricity markets: an analysis of Victoria & Southeast Queensland. *Energy Economics* 62 (2017) 92–103. https://doi.org/10.1016/j.eneco.2016.12.016

[17] Esplin, R., Davis, B., Rai, A., Nelson, T. The impacts of price regulation on price dispersion in Australia's retail electricity markets. *Energy Policy* 147 (2020) 111829. https://doi.org/10.1016/j.enpol.2020.111829

[18] Brown, D.P., Eckert, A., Olmstead, D.E.H. Procurement auctions for regulated retail service contracts in restructured electricity markets. *Energy Economics* 116 (2022) 106387. https://doi.org/10.1016/j.eneco.2022.106387

[19] Joskow, P.L. Lessons learned from electricity market liberalization. *The Energy Journal* 29(SI2) (2008) 9–42. https://doi.org/10.5547/issn0195-6574-ej-vol29-nosi2-3

[20] Busby, J.W., Baker, K., Bazilian, M.D., Gilbert, A.Q., Grubert, E., Rai, V., Rhodes, J.D., Shidore, S., Smith, C.A., Webber, M.E. Cascading risks: understanding the 2021 winter blackout in Texas. *Energy Research & Social Science* 77 (2021) 102106. https://doi.org/10.1016/j.erss.2021.102106

[21] Littlechild, S., Kiesling, L. Hayek and the Texas blackout. *The Electricity Journal* 34(6) (2021) 106969. https://doi.org/10.1016/j.tej.2021.106969

[22] Levin, T., Botterud, A., Mann, W.N., Kwon, J., Zhou, Z. Extreme weather and electricity markets: key lessons from the February 2021 Texas crisis. *Joule* 6(1) (2022) 1–7. https://doi.org/10.1016/j.joule.2021.12.015

[23] Kaplan, E.L., Meier, P. Nonparametric estimation from incomplete observations. *Journal of the American Statistical Association* 53 (1958) 457–481. https://doi.org/10.1080/01621459.1958.10501452

[24] Cox, D.R. Regression models and life-tables. *Journal of the Royal Statistical Society, Series B* 34(2) (1972) 187–202. https://doi.org/10.1111/j.2517-6161.1972.tb00899.x

[25] Cameron, A.C., Trivedi, P.K. *Regression Analysis of Count Data,* 2nd ed. Cambridge University Press, 2013. https://doi.org/10.1017/CBO9781139013567

[26] Altman, E.I. Financial ratios, discriminant analysis and the prediction of corporate bankruptcy. *The Journal of Finance* 23(4) (1968) 589–609. https://doi.org/10.1111/j.1540-6261.1968.tb00843.x

[27] Shumway, T. Forecasting bankruptcy more accurately: a simple hazard model. *The Journal of Business* 74(1) (2001) 101–124. https://doi.org/10.1086/209665

[28] Lane, W.R., Looney, S.W., Wansley, J.W. An application of the Cox proportional hazards model to bank failure. *Journal of Banking & Finance* 10(4) (1986) 511–531. https://doi.org/10.1016/s0378-4266(86)80003-6

[29] Audretsch, D.B., Mahmood, T. New firm survival: new results using a hazard function. *The Review of Economics and Statistics* 77(1) (1995) 97–103. https://doi.org/10.2307/2109995

[30] Mata, J., Portugal, P. Life duration of new firms. *The Journal of Industrial Economics* 42(3) (1994) 227–245. https://doi.org/10.2307/2950567

[31] Ofgem. Data portal: retail market indicators. Series used: number of active domestic suppliers by fuel type (GB); supplier entries and exits. https://www.ofgem.gov.uk/energy-data-and-research/data-portal/retail-market-indicators (Open Government Licence v3.0; retrieved 15 July 2026)

[32] Ofgem. *State of the market: energy retail highlights.* January 2026. https://www.ofgem.gov.uk/transparency-document/state-market-energy-retail-highlights-january-2026

[33] Ofgem. Data portal: costs included in the price cap level, Direct Debit (cap level and wholesale allowance per period; restated at current TDCVs). https://www.ofgem.gov.uk/energy-data-and-research/data-portal/all-available-charts (OGL v3.0; retrieved 15 July 2026)

[34] The Energy Shop. Which energy suppliers have gone bust? https://www.theenergyshop.com/guides/which-energy-suppliers-have-gone-bust (archived 15 July 2026)

[35] EnergyScanner. Which energy suppliers have gone bust? https://www.energyscanner.com/which-energy-suppliers-have-gone-bust/ (archived 15 July 2026)

[36] AquaSwitch. Which energy suppliers have gone bust? https://www.aquaswitch.co.uk/which-energy-suppliers-have-gone-bust/ (archived 15 July 2026)

[37] Choose.co.uk. Energy crisis 2021 guide. https://www.choose.co.uk/energy/guide/energy-crisis-2021/ (archived 15 July 2026)

[38] BusinessEnergyUK. List of the UK energy companies that have gone bust since 2016. https://www.businessenergyuk.com/failed-energy-companies/ (archived 15 July 2026)

[39] Ofgem. Data portal: wholesale market indicators. Series used: GB day-ahead electricity (£/MWh), NBP day-ahead gas (p/therm), spark and dark spreads (£/MWh). https://www.ofgem.gov.uk/news-and-insight/data/data-portal/wholesale-market-indicators (OGL v3.0; retrieved 15 July 2026)

[40] Wikipedia contributors, via the MediaWiki API. Supplier infobox founding years (29 spells from 28 distinct Wikipedia pages; CC BY-SA). https://en.wikipedia.org/w/api.php (retrieved 15 July 2026)

[41] Ofgem. Press release: Ofgem appoints EDF Energy to take on customers of Solarplicity. August 2019. https://www.ofgem.gov.uk/press-release/ofgem-appoints-edf-energy-take-customers-solarplicity

[42] Ofgem. Press release: Ofgem protects customers of failed supplier Toto Energy, 23 October 2019 (establishing the ceased-trading date). https://www.ofgem.gov.uk/press-release/ofgem-protects-customers-failed-supplier-toto-energy . Ofgem. Press release: Ofgem appoints EDF Energy to take on customers of Toto Energy, 26 October 2019 (establishing the SoLR appointment). https://www.ofgem.gov.uk/press-release/ofgem-appoints-edf-energy-take-customers-toto-energy

[43] Holford, T.R. The analysis of rates and of survivorship using log-linear models. *Biometrics* 36(2) (1980) 299–305. https://doi.org/10.2307/2529982

[44] Laird, N., Olivier, D. Covariance analysis of censored survival data using log-linear analysis techniques. *Journal of the American Statistical Association* 76(374) (1981) 231–240. https://doi.org/10.1080/01621459.1981.10477634

[45] Seabold, S., Perktold, J. Statsmodels: econometric and statistical modeling with Python. *Proceedings of the 9th Python in Science Conference* (2010) 92–96. https://doi.org/10.25080/Majora-92bf1922-011

[46] Davidson-Pilon, C. lifelines: survival analysis in Python. *Journal of Open Source Software* 4(40) (2019) 1317. https://doi.org/10.21105/joss.01317

[47] Machado, G.M., Oliveira, M.M., Fernandes, L.A.F. A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics* 15(6) (2009) 1291–1298. https://doi.org/10.1109/TVCG.2009.113

---

## Appendix A. The failure-event census

Table A1: Domestic supplier failures, Great Britain, 2016–2025 (51 events). Dates are ceased-trading/SoLR dates as recorded in the census; per-event source URLs and recorded count conflicts are in `data/raw/supplier_failures.csv`. Bulb Energy is the sole special administration; all other events are SoLR appointments. Customer counts are approximate; conflicts (e.g. Bulb 1.7 m vs NAO ~1.6 m; Avro 580,000 vs 600,000) are recorded in the event rows rather than resolved.

| Supplier | Ceased trading | SoLR appointed | Approx. domestic customers | Sources |
|---|---|---|---|---|
| GB Energy Supply | 2016-11-26 | Co-operative Energy | 160,000 | 3 |
| Future Energy | 2018-01-25 | Green Star Energy | 10,000 | 2 |
| Iresa | 2018-07-27 | Octopus Energy | 90,000 | 3 |
| Gen4U | 2018-09-13 | Octopus Energy | 500 | 2 |
| Usio Energy | 2018-10-15 | First Utility | 7,000 | 3 |
| Extra Energy | 2018-11-21 | Scottish Power | 108,000 | 3 |
| Spark Energy | 2018-12-10 | OVO Energy | 290,000 | 3 |
| One Select | 2018-12-10 | Together Energy | 36,000 | 3 |
| Economy Energy | 2019-01-08 | OVO Energy | 235,000 | 3 |
| Our Power | 2019-01-25 | Utilita | 31,000 | 3 |
| Brilliant Energy | 2019-03-11 | SSE | 17,000 | 3 |
| Cardiff Energy Supply | 2019-08-09 | SSE | 800 | 3 |
| Solarplicity | 2019-08-13 | EDF Energy | 7,500 | 3 |
| Eversmart Energy | 2019-09-06 | Utilita | 29,000 | 3 |
| Toto Energy | 2019-10-23 | EDF Energy | 134,000 | 3 |
| Breeze Energy | 2019-12-18 | British Gas | 18,000 | 3 |
| GnERGY | 2020-03-18 | Bulb Energy | 9,000 | 2 |
| Effortless Energy | 2020-09-03 | Octopus Energy | 2,500 | 3 |
| Tonik Energy | 2020-10-06 | Scottish Power | 130,000 | 3 |
| Yorkshire Energy | 2020-12-02 | Scottish Power | 74,000 | 3 |
| Green Network Energy | 2021-01-27 | EDF Energy | 360,000 | 5 |
| Simplicity Energy | 2021-01-27 | British Gas Evolve | 50,000 | 5 |
| Hub Energy | 2021-08-09 | E.ON Next | 6,000 | 4 |
| PFP Energy | 2021-09-07 | British Gas | 82,000 | 5 |
| MoneyPlus Energy | 2021-09-07 | British Gas | 9,000 | 5 |
| People's Energy | 2021-09-14 | British Gas | 350,000 | 5 |
| Utility Point | 2021-09-14 | EDF Energy | 220,000 | 5 |
| Green Supplier Limited | 2021-09-22 | Shell Energy | 255,000 | 5 |
| Avro Energy | 2021-09-22 | Octopus Energy | 580,000 | 5 |
| Igloo Energy | 2021-09-29 | E.ON Next | 179,000 | 5 |
| Symbio Energy | 2021-09-29 | E.ON Next | 48,000 | 5 |
| ENSTROGA | 2021-09-29 | E.ON Next | 6,000 | 5 |
| Pure Planet | 2021-10-13 | Shell Energy | 235,000 | 5 |
| Colorado Energy | 2021-10-13 | Shell Energy | 15,000 | 5 |
| Daligas | 2021-10-14 | Shell Energy | 9,000 | 5 |
| GOTO Energy | 2021-10-18 | Shell Energy | 22,000 | 5 |
| Bluegreen Energy Services | 2021-11-01 | British Gas | 5,900 | 5 |
| Ampoweruk | 2021-11-02 | Yu Energy | 600 | 5 |
| Omni Energy | 2021-11-02 | Utilita | 6,000 | 5 |
| Zebra Power | 2021-11-02 | British Gas | 14,800 | 5 |
| Neon Reef | 2021-11-16 | British Gas | 30,000 | 5 |
| Social Energy Supply | 2021-11-16 | British Gas | 5,500 | 5 |
| Bulb Energy | 2021-11-24 | (special administration; acquired by Octopus Energy Dec 2022) | 1,700,000 | 5 |
| Entice Energy | 2021-11-25 | Scottish Power | 5,400 | 5 |
| Orbit Energy | 2021-11-25 | Scottish Power | 65,000 | 5 |
| Zog Energy | 2021-12-01 | EDF Energy | 11,700 | 5 |
| Together Energy | 2022-01-18 | British Gas | 176,000 | 5 |
| Whoop Energy | 2022-02-18 | Yu Energy | 50 | 3 |
| UK Energy Incubator Hub | 2022-07-09 | Octopus Energy | 3,000 | 3 |
| Rebel Energy | 2025-04-01 | British Gas | 80,000 | 3 |
| Tomato Energy | 2025-11-05 | British Gas | 15,000 | 3 |

Table A2: Non-domestic-only supplier failures (5 events; excluded from the domestic analysis).

| Supplier | Ceased trading | SoLR appointed | Business customers (approx., per sources) | Sources |
|---|---|---|---|---|
| National Gas and Power | 2018-07-25 | Hudson Energy | conflicting (80 vs 22,000) | 2 |
| Uttily Energy | 2019-10-15 | Total Gas & Power | ~280 | 2 |
| MA Energy | 2021-11-02 | SmartestEnergy Business | ~300 | 4 |
| CNG Energy | 2021-11-03 | Pozitive Energy | ~41,000 | 4 |
| Xcel Power | 2022-02-18 | Yu Energy | ~274 | 3 |

## Appendix B. Dual-convention exposure and the cap-period series

B.1 At-risk conventions. The Ofgem census snapshot labelled a given month is an end-of-quarter survivor count for the quarter containing that month. The EOQ convention uses that count as the quarter's exposure (it divides 2021 Q4's 14 failures by the 26 survivors counted after those failures); the SOQ convention uses the previous quarter's end snapshot (44 suppliers entering 2021 Q4) and is look-ahead-free. Every population-level quantity in Tables 2–3 is reported under both conventions; the SOQ figures are the safer citation and the EOQ figures match the data source's labelling. Total exposure 2016 Q1–2025 Q4: 4,998 supplier-months (EOQ) vs 5,067 (SOQ).

B.2 Cap periods (portal series, restated at current TDCVs). Values are £/yr for a typical dual-fuel Direct-Debit customer at 2,700 kWh electricity + 11,500 kWh gas. Because the portal restates all periods at current TDCVs, these values differ from the cap levels announced contemporaneously (e.g. the April 2019 announced level was £1,254 at the then-applicable TDCVs vs £1,159 restated). The squeeze in this paper is computed against this restated series on the matching consumption basis.

| Cap period | Months | Cap level (total) | Wholesale allowance |
|---|---|---|---|
| 2018/19 winter | 2019-01–2019-03 | 1,053 | 422 |
| 2019 summer | 2019-04–2019-09 | 1,159 | 495 |
| 2019/20 winter | 2019-10–2020-03 | 1,089 | 426 |
| 2020 summer | 2020-04–2020-09 | 1,073 | 399 |
| 2020/21 winter | 2020-10–2021-03 | 993 | 318 |
| 2021 summer | 2021-04–2021-09 | 1,084 | 385 |
| 2021/22 winter | 2021-10–2022-03 | 1,216 | 520 |
| 2022 summer | 2022-04–2022-09 | 1,877 | 1,019 |
| Oct–Dec 2022 | 2022-10–2022-12 | 3,371 | 2,335 |
| Jan–Mar 2023 | 2023-01–2023-03 | 4,059 | 2,965 |
| Apr–Jun 2023 | 2023-04–2023-06 | 3,116 | 2,051 |
| Jul–Sep 2023 | 2023-07–2023-09 | 1,976 | 994 |
| Oct–Dec 2023 | 2023-10–2023-12 | 1,834 | 898 |
| Jan–Mar 2024 | 2024-01–2024-03 | 1,928 | 985 |
| Apr–Jun 2024 | 2024-04–2024-06 | 1,690 | 720 |
| Jul–Sep 2024 | 2024-07–2024-09 | 1,568 | 613 |
| Oct–Dec 2024 | 2024-10–2024-12 | 1,717 | 736 |
| Jan–Mar 2025 | 2025-01–2025-03 | 1,738 | 755 |
| Apr–Jun 2025 | 2025-04–2025-06 | 1,849 | 841 |
| Jul–Sep 2025 | 2025-07–2025-09 | 1,720 | 734 |
| Oct–Dec 2025 | 2025-10–2025-12 | 1,755 | 720 |
| Jan–Mar 2026 | 2026-01–2026-03 | 1,758 | 690 |
| Apr–Jun 2026 | 2026-04–2026-06 | 1,641 | 652 |
| Jul–Sep 2026 | 2026-07–2026-09 | 1,663 | 729 |

From October 2022 the cap moved to quarterly periods under the August 2022 wholesale-methodology decision [6]. Quarterly squeeze anchors on the matching basis: 2021 Q3 −£480/yr; 2021 Q4 −£975/yr; 2022 Q1 −£976/yr; 2022 Q3 −£925/yr; 2022 Q4 +£1,167/yr; 2023 Q1 +£2,107/yr (quarterly means of monthly values; `data/processed/census_quarterly.csv`).
