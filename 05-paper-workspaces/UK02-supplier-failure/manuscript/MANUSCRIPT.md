# Backward-Priced Revenue Rigidity and Energy-Supplier Failure in Great Britain: Evidence from a Verified Census of 56 Failures, 2016 to 2025

Target journal: Energy Policy (fallbacks: Utilities Policy; The Energy Journal)
Manuscript type: research article
Status: Revised against the adversarial-protocol-v2 adjudication recorded in `attacks/V2-ADJUDICATION.md`. All numbers computed from the audited pipeline (RESULTS.md Rev 4, 2026-08-07); reference verification log in `references/verified.csv`.
Visual abstract: `manuscript/visual_abstract.png`

Kieran Zhane

Independent Author

kieranzhane@gmail.com

---

## Abstract

We assemble and verify a census of 56 Great Britain energy-supplier failures, 2016 to 2025 (51 domestic, including Bulb's special administration), reconciled to National Audit Office counts and correcting two errors in widely cited lists. Seven months, August 2021 to February 2022, hold 51.0% of domestic failures but 5.57% of supplier-months at risk, 17.6 times the rate in the remaining 113 months (start-of-quarter exposure; $p = 1.1 \times 10^{-15}$ corrected over 7,260 candidate windows). In population Poisson hazard models with census-count exposure, the failure hazard tracks the margin between the regulated cap allowance and contemporaneous wholesale cost, not the price level: the hazard ratio is 2.73 per 500 GBP/yr of margin decrease, and it holds under autocorrelation-robust inference. Deleting the crisis window is a family of 33 admissible choices, not one; with the covariate form, count family and cap dummy held at the headline the estimate stays above 1.6 in all 33 and 7 return $p \geq 0.05$, but letting those range jointly with the deletion, over the 6,632-cell product space the pipeline itself defines, the least-favourable well-identified estimate is 1.50 (1.02 to 2.22) at the signed form with the cap dummy out and 2020 Q4 to 2022 Q1 deleted, and 106 of the 504 crisis-deletion fits return $p \geq 0.05$. A cap-free price-momentum benchmark fits at least as well in every specification, better at matched parameter counts, so the mechanism is backward-priced revenue rigidity, not the cap specifically. The allowance's regulatory-specific component returns 0.90 (0.51 to 1.57), against a minimum detectable effect of 2.98 at 80% power, so that interval is uninformative about absence. The covariate improving fit by 14.7 AIC is a deterministic function of the model's exposure offset, so that gain and its margin interaction ($p = 1.2 \times 10^{-4}$) are exposure effects, not cohort effects. This is the first peer-reviewed estimate of a mechanism official post-mortems assert but do not measure.

## Highlights

- A verified census of 56 GB energy-supplier failures, 2016 to 2025, reconciled to the NAO
- 51% of domestic failures in 7 of 120 months, a rate 17.6 times higher in the window
- Failure hazard tracks the allowance-minus-cost margin, not the price level (HR 2.73)
- The 1.6 floor across 33 crisis-window deletions holds at the headline form, family and dummy only; over the pipeline's full 6,632-cell space the least-favourable identified estimate is 1.50, at SOQ exposure with the signed form, the cap dummy out, Poisson and 2020 Q4 to 2022 Q1 deleted
- Backward-priced revenue rigidity, not the cap specifically; the composition control is a function of exposure

JEL classification: G33; L51; L94; Q41; Q48

Keywords: energy supplier failure; retail price cap; backward-looking pricing; supplier of last resort; survival analysis; energy crisis

---

## 1. Introduction

Between August 2021 and February 2022, twenty-six domestic energy suppliers in Great Britain ceased trading, among them Bulb Energy, the market's seventh-largest supplier, which entered a taxpayer-backed special administration ^\[1,2\]^. Those seven months contain more than half of all domestic supplier failures recorded in the decade 2016 to 2025. The proximate trigger is not in dispute: the global gas-price shock that began in mid-2021. The price shock alone is nevertheless a poor account of the incidence of failure. Wholesale prices remained extreme through 2022 and 2023, when almost no suppliers failed, and the suppliers that did fail did so within a narrow window that closed while prices were still climbing. The variable that discriminates the failure window from the surrounding decade is not the level of wholesale cost but the gap between that cost and the revenue a supplier was contractually able to earn from it.

That gap is what a backward-looking pricing rule produces. Since January 2019 the revenue a supplier can earn on its default-tariff customers has been capped by Ofgem's price cap ^\[3,4\]^, whose wholesale-cost allowance is set in advance of each cap period from previously observed market prices. When spot and forward costs surged ahead of the allowance, the cap held retail revenue at a level reflecting earlier costs while input costs were incurred at current ones. This is the mechanism the official post-mortems describe, and it is not specific to a statutory cap. Any retail book whose revenue was fixed in the past, a portfolio of previously sold fixed-term tariffs as much as a capped default book, faces the same margin dynamics when prices rise faster than the book reprices. We call this general property backward-priced revenue rigidity, and we show that it, rather than the cap as a distinct regulatory instrument, is what the failure data identify.

The mechanism is established consensus. The National Audit Office concluded that Ofgem had not considered the effect of the cap under sustained wholesale-price rises and had not stress-tested its design ^\[1\]^; the Bulb investigation documented the same margin logic at the level of a single administration ^\[2\]^; the House of Commons Business, Energy and Industrial Strategy Committee found Ofgem's cap design left suppliers subsidising customers ^\[5\]^; the Public Accounts Committee found that regulatory failure left billpayers with the cost ^\[6\]^; Citizens Advice quantified a multi-billion-pound mutualised bill and attributed it to licensing and financial-resilience failures ^\[7\]^; Oxera documented that failed suppliers were poorly hedged and thinly capitalised and that the cap left insufficient headroom ^\[8\]^; and Littlechild, in a peer-reviewed venue, argued that the cap rendered the sector loss-making and drove exit ^\[9\]^. What none of these provides is a quantitative estimate: a hazard gradient in the allowance-cost margin, a formal test of whether the margin or the price level is the state variable, or a citable event census with a defensible at-risk denominator. Our contribution is to provide the first peer-reviewed estimate of a consensus mechanism, and, in doing so, to correct the mechanism's attribution from the cap to backward pricing more generally.

The setting matters beyond Great Britain. Retail price regulation of default tariffs exists in many liberalised electricity and gas markets, the 2021 to 2022 gas shock was global in reach and burden ^\[10\]^, and the design question of who holds the wedge between backward-priced retail revenue and spiking wholesale cost, and with what buffer, recurs wherever regulated or contracted retail revenue coexists with competitive procurement. In Great Britain the wedge landed on thinly capitalised retail suppliers, and when they failed the costs were mutualised across all consumers through supplier-of-last-resort (SoLR) levies and the Bulb special administration ^\[1,2\]^. Ofgem's post-crisis reforms, quarterly cap indexation from October 2022 ^\[11\]^ and a financial-resilience regime ^\[12\]^, are policy answers to the margin-hazard relationship this paper measures.

We make four contributions. The first is data. We compile and verify a census of 56 GB energy-supplier failure events over 2016 to 2025 (51 domestic, including Bulb; 5 non-domestic-only), each event corroborated by archived sources, with every 2021 to 2022 event carrying three to five independent sources. Verification against Ofgem primary documents corrected two errors that propagate through widely cited published failure lists, namely the appointed SoLR for Solarplicity (EDF Energy, not SSE) and the ceased-trading date of Toto Energy (23 October 2019, not 18 December), and the resulting crisis count matches the National Audit Office's June-2022 figures exactly ^\[1\]^. The census, with per-event sources and recorded count conflicts, is released with the paper and is the contribution most likely to outlast the estimates built on it.

The second is measurement of the state variable. In quarterly population Poisson hazard models with the census count of active suppliers as exposure, the failure hazard responds to the regulated margin, the cap's wholesale allowance minus the contemporaneous market wholesale cost of a typical dual-fuel customer, and not to the raw price level. The hazard ratio is 2.73 per 500 GBP/yr of margin decrease. Its stability is tested by deleting the crisis, and because "the crisis window" is a family of admissible definitions rather than one, we report the family: across all 33 contiguous three to eight quarter deletions containing 2021 Q4, holding the covariate form, the count family and the cap-in-force dummy at their headline settings, the point estimate stays above 1.6 and 7 of the 33 return $p \geq 0.05$. That deletion family is one axis of a larger space. Letting the exposure convention, the covariate form, the count family and the cap dummy range jointly with the deletion gives 6,632 admissible specifications, and over that space the least-favourable estimate whose interval excludes 1.0 is 1.50 (1.02 to 2.22, $p = 0.041$), at the signed covariate form with the cap dummy out, Poisson, start-of-quarter exposure and the deletion of 2020 Q4 to 2022 Q1. Imposing the cap-in-force dummy and holding the deletion inside the 33 lifts that floor only to 1.53 (1.16 to 2.02, $p = 0.0028$), at the clipped form with the deletion of 2021 Q3 to 2022 Q2. The direction therefore does not depend on the episode that motivated the paper; the floor of 1.6 is a property of the signed form at the headline family and dummy rather than of the deletion family, and the significance is not robust to every admissible definition of the window. The gradient holds under autocorrelation-robust and bootstrap inference. A joint specification with the price level is reported as a direction test only; its coefficients are not a gradient and are never quoted as one.

The third is attribution. Because the cap allowance is itself approximately a lagged moving average of past wholesale prices, the regulated margin is observationally close to price momentum, which operates on any backward-priced book with or without a cap. We race the margin against a cap-free momentum benchmark constructed over the full sample. Momentum fits at least as well as the cap allowance in every specification, including within the cap era alone and at matched parameter counts. When the allowance is decomposed into the part a trailing average predicts and a regulatory-specific residual, the residual, which is 49% of allowance variance, is estimated at 0.90 (0.51 to 1.57, $p = 0.70$); the design's minimum detectable regulatory-specific effect at 80% power is a hazard ratio of 2.98 per 500 GBP/yr, so that interval is uninformative about absence and the decomposition adjudicates nothing. The horse race, which does discriminate, points to backward pricing, of which the cap is one instance rather than a privileged one. This tempers the causal attribution the paper's earlier framing, and the official narrative, place on the cap as a distinct instrument.

The fourth is exposure. The homogeneous-hazard premise of a population model is violated in the paper's own data: three quarters at essentially the same margin depth produced 14, 2 and 1 failures. Adding the share of the at-risk pool made up of post-2015 net entrants improves fit by 14.7 AIC, the margin gradient strengthens rather than weakening, and the covariate's interaction with the margin is strongly significant ($p = 1.2 \times 10^{-4}$). That covariate is not, however, a measure of cohort frailty. It is identically $\max(0, 1 - 40/N)$ in the active-supplier count $N$ that the model already carries as its offset, so what the added term buys is a relaxation of the offset's unit exposure elasticity, and the interaction is a margin-by-exposure interaction. We report it as that. The rival consensus explanation, lax licensing and thin capital, is accordingly engaged qualitatively in Section 2.1 and is not measured here.

The design has clear limits, stated throughout rather than deferred. The analysis is an observational population-hazard study with 40 quarters and one dominating episode; all estimates are hazard associations, not causal effects. We report both at-risk conventions and lead with the look-ahead-free start-of-quarter one; flag all post-hoc statistics as descriptive and additionally report scan-corrected values; and confine supplier-level survival analysis to an explicitly caveated named subsample. Any lagged, predictive content is within-episode only. Apportioning failures between capped default books and unhedged fixed-tariff books requires per-supplier default-tariff shares that Ofgem's data aggregate away, so we bound rather than resolve the cap-versus-fixed channel.

The remainder of the paper proceeds as follows. Section 2 positions the paper against the consensus literature and the survival-modelling toolkit. Section 3 sets out the institutional machinery: the cap, the mechanics of backward pricing, the SoLR regime, the crisis, and the reforms. Section 4 describes the data and the census verification method. Section 5 specifies the models. Section 6 presents results, Section 7 the policy discussion, Section 8 limitations, and Section 9 concludes.

## 2. Literature

### 2.1 The GB supplier collapse: an established mechanism awaiting measurement

The qualitative mechanism this paper measures is not new. It is the settled conclusion of every official post-mortem of the 2021 to 2022 GB supplier collapse, and it has been stated in a peer-reviewed venue. We catalogue the prior conclusions and then state the delta.

The National Audit Office's investigation of the supplier market ^\[1\]^ found that Ofgem did not consider the effect of the price cap under sustained wholesale-price increases, did not stress-test the cap's design, and presided over a licensing regime that was light relative to the wholesale risk suppliers carried; it documents suppliers buying energy at spiking prices while revenue was capped, and the mutualisation of failure costs through the SoLR levy. The NAO's Bulb investigation ^\[2\]^ traces the same margin logic through a single special administration. The Business, Energy and Industrial Strategy Committee ^\[5\]^ concluded that Ofgem's design of the cap contributed to instability and left suppliers subsidising customers, and reported twenty-nine supplier failures between July 2021 and May 2022. The Public Accounts Committee ^\[6\]^ found that Ofgem did not balance competition against financial resilience and that the cost of failures fell on billpayers. Citizens Advice ^\[7\]^ quantified a multi-billion-pound mutualised cost and attributed it to Ofgem's licensing and financial-resilience failures. Oxera ^\[8\]^ documented that failed suppliers shared poor liquidity, weak or absent hedging, and over-reliance on customer credit balances, and that the cap left insufficient headroom between capped revenue and cost. Littlechild ^\[9\]^, the most prominent commentator on GB retail regulation, argued in Economic Affairs that the cap rendered the sector loss-making and drove exit; this is a peer-reviewed statement of the qualitative thesis, and any account of the novelty of the present paper must engage it.

What the literature does not contain is measurement. There is no peer-reviewed estimate of the failure-hazard gradient in the cap's wholesale-allowance shortfall, no formal test of whether the margin or the price level is the state variable, no evidence on the lag structure, and no citable, verified event census with a defensible at-risk denominator. The mechanism is consensus; the measurement is the gap. We therefore claim the first peer-reviewed estimate of a consensus mechanism, and we sharpen rather than restate that consensus: Section 6.3 shows that the property doing the work is backward pricing, not the cap as a distinct regulatory instrument, which is a claim none of the post-mortems make and one the design of a market-wide model can, and here does, test.

The rival explanation in these same sources deserves equal billing. NAO, PAC, Citizens Advice and Oxera assign primary weight to the licensing and financial-resilience regime, unhedged business models, and growth funded by customer credit balances and Renewables Obligation receipts, that is, to the buffer rather than to the shock. The two are complements: the margin was the shock, the buffer regime determined who absorbed it, and a population hazard model on market-wide covariates cannot by itself separate trigger from vulnerability, because all the cross-sectional variation in who failed is outside the model. The paper's own census supports a non-trivial buffer channel directly: fifteen domestic failures occurred in 2018 to 2019 under benign prices and a mostly positive or absent margin. Section 6.4 reports the only composition covariate the public data make available and shows that it carries no cohort content, so this paper does not make the complementarity quantitative.

### 2.2 Retail energy market design and price caps

Great Britain ran an early and much-studied experiment in retail energy competition, and its trajectory, full liberalisation, an entry wave, rising regulatory intervention, and finally a universal default-tariff cap, is extensively documented. Littlechild ^\[13\]^ traces the regulatory tightening of 2008 to 2016 and argues that successive interventions eroded the competitive process they were meant to protect. A large empirical literature explains why regulators intervened: residential customers exhibit substantial inertia and pay persistent premia on default tariffs, as Hortaçsu, Madanizadeh and Puller ^\[14\]^ document for Texas. Pollitt and Brophy Haney ^\[15\]^ described the early re-regulation of the GB residential market as a partial dismantling of retail competition well before the cap. For Great Britain, the Competition and Markets Authority's two-year energy market investigation ^\[16\]^ quantified the detriment from the loyalty penalty and paved the way for the Domestic Gas and Electricity (Tariff Cap) Act 2018 ^\[3\]^. Related GB work evaluates specific interventions: non-discrimination clauses raised rather than lowered prices ^\[17,18\]^, and switching behaviour responds to much more than price ^\[19\]^.

A second strand studies what price regulation does to retail market structure. Simshauser ^\[20\]^ analyses price discrimination and the modes of failure of deregulated retail markets, and with Whish-Wilson ^\[21\]^ contrasts Australian jurisdictions with and without price regulation; Esplin et al. ^\[22\]^ evaluate the re-imposition of regulated offers in Australia. Brown, Eckert and Olmstead ^\[23\]^ study the procurement design behind regulated default supply in Alberta; the question of who carries wholesale risk for default customers is a design choice, not an accident. Joskow's synthesis of liberalisation lessons ^\[24\]^ stresses that retail competition rests on wholesale risk being managed by adequately capitalised intermediaries.

The 2021 to 2022 crisis stress-tested these designs in opposite directions. In Texas, winter storm Uri exposed retail customers of pass-through retailers directly to days of scarcity-level wholesale prices ^\[25,26\]^; Levin et al. ^\[27\]^ draw the general lesson that extreme events reveal who in the supply chain bears wholesale risk. In Great Britain the cap pointed the same risk the other way, onto supplier balance sheets. Guan et al. ^\[10\]^ document the global scale of the household cost burden. The present paper adds the quantitative link from the backward-priced margin to supplier failure, and locates the cap within the broader class of backward-priced retail revenue rather than treating it as sui generis.

### 2.3 Firm survival and hazard modelling

Methodologically the paper draws on the survival-analysis toolkit: non-parametric survival estimation ^\[28\]^, proportional-hazards regression ^\[29\]^, and count-data models for event rates ^\[30\]^. In corporate-failure prediction, hazard models superseded static discriminant scores ^\[31\]^ because they use the full time-at-risk structure of panel data ^\[32\]^; Lane, Looney and Wansley ^\[33\]^ introduced Cox regression to bank-failure prediction, a setting that parallels ours in that a regulated intermediary fails when a margin is squeezed faster than its capital can absorb. The industrial-organisation literature on firm survival establishes the stylised facts we test in the GB supplier population: exit hazards decline with firm age and vary with entry-cohort conditions ^\[34,35\]^.

Our primary specification is a population-level Poisson hazard model: quarterly failure counts with the census count of active suppliers as exposure. This design needs no firm-level covariates and therefore runs on the complete population. That property matters here, because the firm-level data that would support a full Cox analysis, incorporation dates for all licensees, are incomplete in public sources, and conditioning on data availability would select against the small, young suppliers that failed (Sections 4.4 and 8). With common market-wide covariates, the Poisson incidence-rate ratio equals the individual hazard ratio ^\[36,37\]^, so the population model estimates the quantity of interest without the selection problem, subject to the homogeneity assumption whose failure Section 6.4 addresses directly.

### 2.4 Positioning

The paper connects these strands. It treats backward-priced retail revenue as a determinant of the intermediary's survival margin and estimates the resulting hazard gradient on a verified census, and it identifies the general mechanism (backward pricing) rather than a single institutional instance of it (the cap). Relative to the market-design and post-mortem literatures it adds the failure-hazard quantification and the momentum decomposition; relative to the survival literature it adds a setting in which the squeezed margin is set by a backward-looking rule and is therefore measurable.

## 3. Institutional setting

### 3.1 The GB retail market and the entry wave

Following full retail liberalisation, the GB domestic supply market experienced a policy-encouraged entry wave in the 2010s. Ofgem's census of active domestic suppliers ^\[38\]^ counts 40 active suppliers at end-2015, a peak of 70 in the March and June 2018 snapshots (a peak independently confirmed by the National Audit Office ^\[1\]^), and 17 by December 2025.¹ Many entrants were small, asset-light retailers with limited hedging programmes and thin capital; official reviews concluded that licensing and ongoing prudential requirements were light relative to the wholesale-market risks suppliers carried ^\[1,8\]^.

¹ Counting-basis footnote: the portal series counts active licensed domestic suppliers with customers, excluding white-label brands. Ofgem's State of the Market highlights (January 2026) cites twenty-two active suppliers on a different counting basis ^\[39\]^; the portal series is this paper's stated basis throughout.

### 3.2 Backward pricing and the mechanics of the margin

The Domestic Gas and Electricity (Tariff Cap) Act 2018 ^\[3\]^ required Ofgem to cap standard variable and default tariffs; the cap took effect on 1 January 2019 ^\[4\]^. The cap is built bottom-up from cost allowances (wholesale energy, network charges, policy costs, operating costs, an earnings margin) for a typical dual-fuel customer. The wholesale allowance, the dominant and most volatile component, is indexed to wholesale prices observed over a window that closes before the cap period begins. The first cap period (January-March 2019) ran for three months; from April 2019 until late 2022 each period lasted six months ^\[4,11\]^. The methodology is backward-looking by design: it reimburses the procurement cost of a supplier that hedged its default-tariff book gradually over the preceding observation window. A supplier that hedged exactly on that schedule would be revenue-neutral through a price spike. Every deviation left the supplier buying some volume at spot, and small entrants deviated systematically, because hedging a growing, churning customer book on thin collateral is expensive ^\[1,8\]^.

The design consequence is mechanical: when wholesale prices rise quickly, the allowance reflects the past observation window while suppliers buy energy at current prices, for customer volumes they cannot refuse to serve and at tariffs they cannot raise. The faster and larger the rise, and the longer the reset interval, the larger and longer the feasible shortfall. Falling markets reverse the sign: the allowance then exceeds current cost. A second timing feature compounded the 2021 episode. The level that took effect in October 2021 had been fixed months earlier, from an observation window that closed before the spike accelerated, so the reset arrived already obsolete and the next was six months away.

We call the difference between the cap's wholesale allowance and the contemporaneous market wholesale cost of the typical dual-fuel customer the regulated margin (negative = shortfall). On the consistent consumption basis defined in Section 4.3, the margin averaged −480 GBP/yr per customer in 2021 Q3, −975 GBP/yr in 2021 Q4 and −976 GBP/yr in 2022 Q1. In late 2021 a supplier serving a typical default-tariff customer faced a market wholesale cost roughly 1,000 GBP/yr above what the cap allowed it to recover. The margin then swung to +2,107 GBP/yr in 2023 Q1 after the allowance had caught up with (by then falling) market prices. On the portal's restated basis the cap's wholesale allowance was 385 GBP/yr in summer 2021 and 520 GBP/yr in the 2021/22 winter period ^\[40\]^ (Appendix B). The regulated margin is a market-wide measure of the unhedged margin on default-tariff supply at spot prices; individual suppliers' effective margins differed with their hedge cover, which is unobserved (Section 8).

The key conceptual point for what follows is that the cap allowance is a backward-looking price. It is approximately a lagged moving average of past wholesale cost. A book of previously sold fixed-term tariffs is priced off past forwards in the same way, with no cap involved. The regulated margin is therefore one instance of a wider quantity, the gap between current wholesale cost and a backward-looking revenue benchmark, and Section 6.3 shows that it is this wider quantity, not the cap-specific component, that the failure data respond to.

### 3.3 Failure machinery: SoLR and special administration

When a supplier fails, Ofgem revokes its licence and appoints a Supplier of Last Resort, another licensee, selected at speed, that absorbs the failed supplier's customers so that no household loses supply. The SoLR inherits a customer book it did not hedge for and must honour the failed supplier's customer credit balances; it can claim these otherwise-unrecoverable costs, including the cost of buying energy for the inherited book at crisis prices, as a Last Resort Supply Payment, recouped through an industry levy on network charges and therefore spread across all consumers' bills over subsequent years ^\[1\]^. Failure costs are consequently not avoided by consumers; they are deferred and redistributed. For a supplier too large for the SoLR route, namely Bulb Energy with roughly 1.5 to 1.7 million customers (the compiled lists carry 1.7 million; the NAO's Bulb investigation reports 1.5 million ^\[2\]^, and the conflict is recorded in the event row), the Energy Special Administration Regime was used for the first time in November 2021, with taxpayer financing until the transfer to Octopus Energy in December 2022 ^\[1,2\]^. Both channels mutualise failure costs, so the counterparty risk of the retail sector is ultimately socialised.

### 3.4 The 2021 to 2022 crisis and the 2022 puzzle

Gas and electricity day-ahead prices began climbing in mid-2021 and reached record levels by the autumn (Figure 1b). The quarterly failure counts in our census track the margin, not the price peak: 10 domestic failures in 2021 Q3, 14 in 2021 Q4 (the quarter with the deepest shortfall, −975 GBP/yr), 2 in 2022 Q1, then a single further failure in July 2022 and none in 2023 or 2024. The peak failure months were September 2021 (9 events), November 2021 (9) and October 2021 (4). In total the window August 2021 to February 2022 contains 26 of the 51 domestic failures in the decade.

The pattern is not explained by the cap resets alone, and Section 6.4 shows why. The April 2022 reset raised the wholesale allowance from 520 to 1,019 GBP/yr (+499) and the October 2022 reset from 1,019 to 2,335 GBP/yr (+1,316). Yet 2022 Q3 still ran a −925 GBP/yr shortfall, within 5% of the 2021 Q4 trough, because it ran on the April allowance while market cost spiked to 1,944 GBP/yr and the October reset had not yet arrived. An earlier account of these events attributed the absence of a second failure wave to the resets raising the allowance; that attribution is false for 2022 Q3, where the shortfall was nearly as deep as at the peak. What differed was not the margin but the count of suppliers exposed to it: 49 active suppliers entered 2021 Q3 against 24 entering 2022 Q3. The resets did not prevent a deep shortfall, and Section 6.4 states what the population model can and cannot say about the difference between those quarters.

### 3.5 Post-crisis policy and its several moving parts

The 2023 to 2024 record of zero domestic failures cannot be attributed to any single reform, because several measures operated simultaneously. Ofgem's August 2022 decision moved the cap to quarterly updates, shortened the notice period between announcement and implementation, and added backwardation costs to the wholesale methodology ^\[11\]^; all three reduce the feasible size and duration of a shortfall. From April 2023 a financial-resilience decision required suppliers to ringfence Renewables Obligation receipts attributable to domestic supply and enhanced the Financial Responsibility Principle in supply licences ^\[12\]^, addressing the buffer. Ofgem's February 2022 short-term-intervention decision introduced a Market Stabilisation Charge from April 2022 ^\[41\]^, removing the asymmetric loss suppliers faced on churn when prices fell below the cap index. From October 2022 to June 2023 households did not pay the cap level at all: the Energy Price Guarantee held a typical bill below the cap and the government paid suppliers the difference from public funds ^\[42\]^, so the 3,371 GBP/yr (October-December 2022) and 4,059 GBP/yr (January-March 2023) cap totals in Appendix B were never retail prices, and supplier unit revenue over that window was the cap allowance topped up by public subsidy. Two further institutional facts bound the pre-cap baseline: a prepayment-meter safeguard cap operated from April 2017, extended to certain vulnerable-customer default tariffs in 2019, so default-tariff revenue was partially regulated before the universal cap; and the entry and prudential regime was itself tightened in stages from 2019 ^\[1\]^. Section 7 reads the estimates against this package while acknowledging that the population model cannot isolate the contribution of any one element.

## 4. Data

Table 1 summarises all data sources, spans and licences. All raw downloads are documented with URLs, retrieval timestamps and SHA-256 checksums in the repository manifest (`data/raw/MANIFEST.md`); the full pipeline (download, cleaning, analysis, figures, red-team analysis) is reproducible from six numbered scripts (Section: Data and code availability). Ofgem data-portal series are served as chart data via everviz and were verified byte-identical to the live portal payloads before use.

Table 1: Data provenance. All Ofgem data-portal series are Crown copyright, Open Government Licence v3.0. The failure-event census is compiled by the authors from the cited primary and secondary sources.

| Dataset | Contents | Span | Source / licence |
|---|---|---|---|
| Failure-event census | 56 events: ceased-trading date, SoLR appointed, approx. domestic customers, per-event source URLs, recorded count conflicts | 2016 to 2025 | Compiled: Ofgem press releases/guidance + five published failure lists ^\[43-47\]^; archived 2026-07-15 |
| Active domestic suppliers | Quarterly census counts by fuel type (GB), end-of-quarter snapshots | Dec 2004 to Dec 2025 | Ofgem data portal ^\[38\]^, OGL v3 |
| Supplier entries and exits | Quarterly counts | 2016 Q1 to 2025 Q4 | Ofgem data portal ^\[38\]^, OGL v3 |
| Electricity day-ahead baseload | Monthly average, GBP/MWh (GB) | Jun 2010 to Mar 2026 | Ofgem data portal ^\[48\]^, OGL v3 |
| Gas day-ahead (NBP) | Monthly average, p/therm | Oct 2009 to Mar 2026 | Ofgem data portal ^\[48\]^, OGL v3 |
| Spark and dark spreads | Monthly, GBP/MWh; spark (central efficiency) used | Oct 2007 to Mar 2026 | Ofgem data portal ^\[48\]^, OGL v3 |
| Cap cost components (Direct Debit) | Cap level and wholesale allowance per cap period, GBP/yr, typical dual-fuel customer; restated at current TDCVs | 2018/19 winter to Jul-Sep 2026 (24 periods) | Ofgem data portal ^\[40\]^, OGL v3 |
| Named supplier spells | 71 spells; 29 with entry year from Wikipedia infoboxes | 2004 to 2025 | MediaWiki API ^\[49\]^, CC BY-SA |

### 4.1 The failure-event census: construction and verification

No single machine-readable list of GB supplier failures exists. We compile the census event-by-event from Ofgem press releases and guidance pages together with five independently maintained published failure lists ^\[43-47\]^, all fetched and archived (HTTP 200, hashes recorded) on 15 July 2026. Validation is enforced in code: every event row must carry at least one fetched source URL, and every 2021 to 2022 event at least two independent sources (in practice all 32 events of 2021 to 2022 carry three to five). Where sources conflict on dates (announcement versus SoLR-appointment, typically by days), the discrepancy is recorded in the event row; the analysis is monthly and quarterly, so day-level discrepancies do not move any estimate.

The verification pass against Ofgem primary documents is itself a data-quality contribution, because the secondary lists, widely quoted in commentary, contain errors that we correct and document. Two are material: two lists name SSE as the SoLR for Solarplicity (August 2019), whereas Ofgem's press release appoints EDF Energy ^\[50\]^; and one list dates Toto Energy's failure to 18 December 2019, whereas Ofgem's release establishes 23 October 2019 ^\[51\]^. Both corrections were confirmed by an independent audit of this pipeline against archived and live Ofgem pages. Where customer counts conflict across sources, we record the conflict in the event row rather than silently choosing: Bulb is carried at 1.7 million (three lists) against the NAO's 1.5 to 1.6 million ^\[1,2\]^; Avro Energy at 580,000 (four lists) against one list's 600,000.

The census comprises 56 events: 51 domestic-supplier failures (including the Bulb special administration) and 5 non-domestic-only failures, the latter flagged and excluded from the domestic analysis. Domestic failures by year: 2016: 1; 2018: 7; 2019: 8; 2020: 4; 2021: 26; 2022: 3; 2025: 2 (none in 2017, 2023, 2024). Approximately 5,934,250 domestic customer accounts were transferred to SoLRs or placed in special administration across the 51 events. As external ground truth, the NAO's June-2022 investigation reports 28 suppliers entering the SoLR process since July 2021 plus Bulb in special administration; our pipeline reproduces exactly 28 SoLR events over August 2021 to February 2022 (including the non-domestic events) plus Bulb ^\[1\]^. The full census is Appendix Table A1/A2.

### 4.2 At-risk denominators and counting conventions

The at-risk population is Ofgem's quarterly census of active domestic suppliers ^\[38\]^, the complete population, independent of our event list. One feature is disclosed here because it moves headline magnitudes: the portal snapshot labelled, for example, December 2021 is the end-of-quarter survivor count, so for 2021 Q4 it counts the 26 suppliers left after that quarter's 14 failures. Using it as exposure embeds look-ahead. We therefore dual-report every population-level statistic under both conventions, end-of-quarter (EOQ), matching the source's labelling, and start-of-quarter (SOQ), the previous quarter's end snapshot, which is look-ahead-free. We lead with SOQ throughout as the safer citation; EOQ is reported alongside. The two conventions bracket all headline numbers (for example the concentration rate ratio, 17.6 times SOQ against 23.2 times EOQ; Section 6).

### 4.3 Prices, the cap allowance, the margin, and price momentum on a consistent basis

Wholesale prices are Ofgem's monthly day-ahead series ^\[48\]^: GB electricity baseload (GBP/MWh) and NBP gas (p/therm, converted at 29.3071 kWh/therm to GBP/MWh). The cap series is the data portal's cost-components series for Direct Debit payment ^\[40\]^; as we verified against published cap levels and document in the repository, that series restates all cap periods at the current Typical Domestic Consumption Values (TDCVs: 2,700 kWh electricity, 11,500 kWh gas per year). For consistency the market wholesale cost of the typical customer is computed on the same basis:

$$\text{market wholesale cost (GBP/yr)} = 2.7\,\text{MWh} \times \text{elec price (GBP/MWh)} + 11.5\,\text{MWh} \times \text{gas price (GBP/MWh)}.$$

The regulated margin is the cap's wholesale allowance minus this quantity, averaged monthly to quarters, defined as 0 before the cap existed. On this basis the anchor values are −975 GBP/yr (2021 Q4) and +2,107 GBP/yr (2023 Q1). An earlier draft of the pipeline mixed consumption bases (2.9/12.0 MWh against the restated allowance), overstating margin magnitudes by about 8%; the audit identified and we corrected this.

To test whether the cap specifically, rather than backward pricing in general, drives the hazard, we construct a cap-free price-momentum benchmark on the identical GBP/yr-per-typical-customer basis: the current market wholesale cost minus a strictly backward trailing average of itself, over 6-month and 12-month windows, defined over the full 2016 to 2025 sample (where the regulated margin is 0 by construction before the cap). This introduces no look-ahead beyond what the regulated margin already carries. Momentum correlates with the regulated margin at 0.836 (6-month) and 0.881 (12-month) over the full sample, and 0.847 within the cap era.

### 4.4 Composition: the entrant-pool covariate and what it measures

To control for the changing composition of the at-risk pool we construct the share of active suppliers that are post-2015 net entrants still trading, from the portal's quarterly entries-and-exits series ^\[38\]^, on both exposure conventions. Because that series does not name firms, the covariate is a cumulative-net-entry approximation rather than a firm-level count.

It is also, and more importantly, an exact function of the exposure count itself. The portal's net-entry series telescopes to the census level difference, so on every row where the covariate is defined the entrant-pool count equals $\max(0, N - 40)$, where $N$ is the active-supplier count on the matching convention and 40 is the December 2015 census level (Section 3.1); the maximum absolute deviation from that identity is exactly zero on both conventions. Entered as a share it is therefore $\max(0, 1 - 40/N)$, a clipped monotone deterministic function of the same $N$ that already enters every model as the offset $\log N$. It reaches exactly zero from 2022 Q1 onward, which is the statement that $N \leq 40$ in each of the sixteen quarters from 2022 Q1. Section 5.4 enters that share as an additive term and as an interaction on that reading, and Section 6.4 reports the quarters it bears on.

### 4.5 The named-supplier subsample

For supplier-level survival analysis we need entry dates, which no public census provides for the full population (Ofgem aggregates small suppliers in its market-share tables). Founding years could be parsed from Wikipedia infoboxes ^\[49\]^ for 29 named spells (of 71 compiled), covering only 9 of the 51 domestic failures. Two selection problems follow, and we state them wherever the subsample is used: the 2021 crisis casualties are mostly small suppliers without Wikipedia articles, so crisis events are under-represented; and survivors enter the subsample through Wikipedia notability, which correlates with size and incumbency, so incumbent survival advantages are partly notability artefacts. Entry timing is year-precision (entry set to 1 July of the founding year). The population model is therefore the paper's primary estimate; the subsample results are corroborative. Incorporation dates for every failed supplier are obtainable from the Companies House API, which requires a registered key (pending at the time of writing); that is the immediate next step for the research programme and would support a full-census Cox analysis.

### 4.6 Licences and redistribution

Ofgem data-portal series are Crown copyright under the Open Government Licence v3.0 and are redistributed with attribution. Wikipedia-derived entry years are CC BY-SA. The third-party failure-list pages archived for verification are copyrighted content: they are retained as a local verification archive only and are not redistributed with the repository; the census CSV instead carries their URLs per event.

## 5. Methods

### 5.1 Population-level Poisson hazard model (primary)

Let $y_q$ be the count of domestic-supplier failures in quarter $q$ (2016 Q1 to 2025 Q4; 40 quarters; 51 events) and $N_q$ the count of active domestic suppliers. We estimate Poisson generalised linear models

$$y_q \sim \text{Poisson}(\mu_q), \qquad \log \mu_q = \log N_q + \beta_0 + \mathbf{x}_q'\boldsymbol\beta,$$

with the census count entering as offset (exposure), so $e^{\beta_j}$ is the incidence-rate ratio per unit of covariate $j$, which for market-wide covariates is the population failure hazard ratio ^\[30,36,37\]^. If every active supplier faces a piecewise-constant hazard $\lambda_q = \lambda_0 \exp(\mathbf{x}_q'\boldsymbol\beta)$ depending only on market-wide covariates, the quarterly failure count is Poisson with mean $N_q \lambda_q$, and the aggregate Poisson regression with offset $\log N_q$ recovers the same $\boldsymbol\beta$ as the individual-level exponential hazard model without requiring supplier identities ^\[36,37\]^. Static heterogeneity across suppliers loads into overdispersion, which is why we pair the Poisson estimates with robust (HC0) standard errors and a negative-binomial re-estimate. Dynamic heterogeneity, the selective early exit of frail suppliers, is not absorbed by an overdispersion term and instead changes the population-average hazard over time; Section 5.4 and Section 6.4 report the composition covariate the public data make available and the limits of what it can carry.

Every model is estimated under both exposure conventions (offset $\log N_q$ with $N_q$ EOQ or SOQ), with SOQ leading. Covariates are scaled for interpretability: gas day-ahead per +50 GBP/MWh; the regulated margin per 500 GBP/yr of decrease, accompanied by a cap-in-force dummy so the margin coefficient is identified within the cap era; spark spread (central efficiency) per +10 GBP/MWh. The primary specifications are: M1, gas only; M2a, the regulated margin plus cap dummy; M2, gas plus margin plus cap dummy (reported as a direction test only, Section 5.2); M3, a negative-binomial re-estimate with the dispersion parameter estimated ($\hat\alpha$); and M4, spark spread only, a generation-margin falsification check (retail suppliers do not earn the spark spread). Estimation uses statsmodels ^\[52\]^.

The margin covariate is entered in signed form (the allowance-minus-cost margin, which ranges from −4.21 to +1.95 in units of 500 GBP/yr and is negative in 22 of 40 quarters), so that surplus quarters contribute identifying variation, and additionally in clipped form (shortfall only, 0 in surplus quarters), and as a split specification with separate shortfall and surplus arms, so that the symmetry the log-linear signed form imposes can be inspected rather than assumed. The signed form is the headline; both are reported.

### 5.2 The joint model as a direction test, and the margin-sufficiency reparameterisation

The regulated margin is constructed as $s_q = A_q - (2.7\,e_q + 11.5\,g_q)$, where $A$ is the cap wholesale allowance and $e,g$ are the same market prices that enter M1. It therefore contains the price level by construction, and the joint model M2 is a near-rotation of the covariate space, not the addition of a separately realised mediator. We report M2 only as a sign or direction test and never quote its coefficients as a gradient. Its interpretive value is established by simulation (Section 5.5). To probe whether the margin is a sufficient statistic for the price level, we reparameterise the identity into its components and regress the hazard on the market cost and the allowance separately over the cap-era sample, testing the pure-margin restriction that they enter with equal and opposite weight ($\beta_{\text{cost}} + \beta_{\text{allowance}} = 0$) by a Wald test. Rejection of that restriction is reported as a finding about the fixed-weight construct, not as evidence that the allowance is a privileged regulatory lever; Section 5.3 supplies the test that adjudicates the regulatory interpretation.

### 5.3 The momentum horse race and the regulatory residual

Because the allowance is a backward-looking price, we race the regulated margin against the cap-free momentum benchmark constructed in Section 4.3 above. The two are compared by non-nested AIC of the separate single-covariate models (scale-invariant, and not dependent on an unstable joint contrast), both over the full sample and within the cap era alone, and additionally with the composition control of Section 5.4 added to both. Because a joint margin-plus-momentum model has the same effective-collinearity problem as M2 (the $\mu$-weighted correlation of the two is 0.94 to 0.95), its coefficients are likewise not quoted as a contrast. The sharpest test of cap-specificity decomposes the allowance, by an auxiliary regression on a mechanical trailing average of cost, into a predicted part and a regulatory-specific residual (the discreteness and reset-lag that make the cap a cap and that momentum cannot mimic), and enters momentum and the regulatory residual jointly. If the regulatory residual carries hazard signal, the cap is doing work beyond backward pricing; if it does not, it is not.

### 5.4 Composition control

To address the dynamic-heterogeneity violation of Section 5.1, we add the entrant-pool share of active suppliers constructed in Section 4.4 to M2a (per 10 percentage points), both additively and as an interaction with the regulated margin. Because that share is an exact function of the exposure count already entering as the offset (Section 4.4), the two terms must be read for what they are: the additive term relaxes the offset's restriction that the hazard scale with $N$ at unit elasticity, and the interaction is a margin-by-exposure interaction. Neither is a test of cohort frailty, and we draw no cohort inference from either. Model fit is compared by AIC.

### 5.5 Inference, lags, and the concentration test

Two inference issues govern interpretation. First, the 40 quarterly observations are serially dependent (residual lag-1 autocorrelation 0.17 to 0.18; persistent covariates; SoLR cascades), so HC0 standard errors understate uncertainty. We therefore report, for the key specifications, Newey-West HAC standard errors (4 lags) and a moving-block bootstrap (block length 4, 2,000 replications) alongside HC0. Second, the crisis-window concentration statistic uses a window chosen after inspecting the data. We report its exact binomial p-value as descriptive and two scan-corrected p-values, so the post-hoc objection is answered rather than conceded: one Bonferroni-adjusts over the 114 seven-month windows in the sample, which is the space within which the window is the argmin, and one over the full space of 7,260 (start month, length) windows, which is the space the window was in fact selected from. The second is the honest correction and is the one Section 6.1 leads with.

Third, "excluding the crisis window" is a family of admissible deletions rather than one. We therefore enumerate the family: all contiguous deletions of three to eight quarters that contain 2021 Q4, of which there are 33 on the 40-quarter panel, and we report the range of the point estimate across the family and the number of members that return $p \geq 0.05$.

Fourth, the deletion is not the only choice this pipeline makes, and a robustness range built by varying one choice at a time from a preferred cell is not a range over the specifications the paper's own code defines. We therefore enumerate the product of the choices rather than a star through them. Five choices vary: the exposure convention (SOQ or EOQ), the covariate form (signed or clipped), the count family (Poisson or negative binomial), the cap-in-force dummy (in or out), and the deletion, taken over the full enumeration of 414 contiguous windows plus the no-deletion member. The product is 6,640 cells, of which 8 are degenerate because a deletion of all twelve pre-cap quarters makes the cap-in-force dummy collinear with the intercept, leaving 6,632 admissible; 6,393 are computable, 168 failing because the deletion leaves the clipped covariate without variation and 71 because the fit does not converge. Section 6.2 reports the extremes of that space with the specification that attains each, the least-favourable estimate whose 95% interval excludes 1.0, and the same statistics restricted to the 33-member deletion family. Two things this enumeration does not cover are stated rather than assumed: it ranges over point estimates and not intervals, since the covariance estimator changes the interval and leaves the coefficient unaltered; and joint specifications entering the margin alongside a rival covariate are excluded by the scoping of Sections 5.2 and 5.3, which decline to read those coefficients as a gradient, an exclusion that is not conservative and whose refits are therefore reported in Section 6.2 rather than suppressed.

Lagged specifications enter the gas price and the regulated margin at one- and two-quarter lags on SOQ exposure (L1a, L1b, L2a, L2b), using only information available before the failure quarter. Because any lagged signal is a candidate early-warning indicator, we test whether it survives excluding the 2021 to 2022 crisis window; the honest scope of a predictive claim is whatever survives that test.

### 5.6 Named-subsample survival models (corroborative)

On the 29-spell named subsample (9 failure events) we estimate Kaplan-Meier survival curves ^\[28\]^ on the age timescale by entry cohort (pre-2010 incumbents; 2010 to 2014 entrants; 2015+ entrants), with the log-rank statistic reported as descriptive given the selection mechanism of Section 4.5, and noting that the two distressed trade exits in the subsample are 2015+ spells, so treating them as non-informative censoring biases the cohort contrast in the direction of strengthening it. A Cox model with time-varying market covariates ^\[29\]^ is estimated on the supplier-month panel (2,314 supplier-months, 2016-01 to 2025-12) with a ridge penalty (0.01) given 9 events, plus an unpenalised age-only specification; implementation in lifelines ^\[53\]^.

### 5.7 Figures and reporting

All figures are 300 dpi with an Okabe-Ito colour-blind-safe palette; palette discriminability under protan/deutan simulation ^\[54\]^ is validated computationally in the pipeline (minimum pairwise $\Delta E$ across each figure's mark set 33.8 to 91.9, all passing the $\geq 12$ threshold, with line styles and direct labels as secondary encoding). Units are SI-based throughout (GBP/MWh; GBP/yr; MWh/yr).

## 6. Results

### 6.1 Temporal concentration

Figure 1 shows the raw anatomy of the decade: monthly failures (panel a), wholesale prices (panel b), and the regulated margin (panel c). The failure cluster sits on the margin trough, not the price peak: prices peaked in 2022, when the reset cap had already restored the allowance and failures had stopped.

Table 2: Temporal concentration of domestic supplier failures, August 2021 to February 2022 (7 of 120 months). The window was chosen after inspecting the data; the exact binomial p-value is descriptive. Two scan corrections are reported: over the 114 seven-month windows, and over the full space of 7,260 (start month, length) windows the observed window was in fact selected from. SOQ leads (look-ahead-free); EOQ is the source-labelling convention.

| Quantity | SOQ (primary) | EOQ |
|---|---|---|
| Failures in window | 26/51 (51.0%) | 26/51 (51.0%) |
| Supplier-months in window | 282/5,067 (5.57%) | 214/4,998 (4.28%) |
| Exact binomial p (descriptive) | $1.5 \times 10^{-19}$ | $2.3 \times 10^{-22}$ |
| Scan-corrected p (114 seven-month windows, Bonferroni) | $1.7 \times 10^{-17}$ | $2.6 \times 10^{-20}$ |
| Scan-corrected p (7,260 windows, Bonferroni) | $1.1 \times 10^{-15}$ | n/a |
| Failure rate in window (per 100 supplier-months) | 9.22 | 12.15 |
| Failure rate outside window | 0.52 | 0.52 |
| Rate ratio | 17.6 times | 23.2 times |

Under either convention, a window containing roughly one-twentieth of the decade's supplier-months contains half its failures, at a rate 17.6 to 23.2 times the rate prevailing in the other 113 months. The window is the argmin of the 114 seven-month windows, which is the scan Section 5.5 defines, but it is not the argmin of the 7,260 (start, length) windows it was actually selected from: over that full space five windows beat it, and the argmin is September to November 2021, three months, holding 22 of the 51 domestic failures at a rate ratio of 27.3. This costs the concentration finding nothing. Corrected over all 7,260 windows the observed seven-month window still returns $p = 1.1 \times 10^{-15}$, so the concentration survives full multiplicity correction over the space it was chosen from with about fourteen orders of magnitude to spare against a 0.05 threshold; only the argmin sentence, and not the concentration, was overstated. The peak months (September 2021 with 9 failures, November 2021 with 9, October 2021 with 4) bracket the October 2021 cap reset, whose allowance was already obsolete on arrival.

### 6.2 The margin, not the price level, is the state variable

Table 3 reports the population hazard models; Figure 3 plots the fitted M2a gradient against the quarterly data on SOQ exposure.

Table 3: Population Poisson hazard models, 2016 Q1 to 2025 Q4 (40 quarters, 51 events; offset log active suppliers; HC0 robust standard errors). Hazard-ratio estimates; associations, not causal effects. SOQ leads.

| Model | Covariate | SOQ (primary) | EOQ |
|---|---|---|---|
| M1 | gas day-ahead, per +50 GBP/MWh | 4.67 (2.00 to 10.87), $p = 4 \times 10^{-4}$ | 5.25 (1.98 to 13.97), $p = 9 \times 10^{-4}$ |
| M2a (signed) | margin, per 500 GBP/yr decrease | 2.73 (1.95 to 3.82), $p = 4.9 \times 10^{-9}$ | 3.03 (1.94 to 4.74), $p = 1.2 \times 10^{-6}$ |
| M2a (clipped) | shortfall only, per 500 GBP/yr | 3.31 (2.22 to 4.92), $p = 3.6 \times 10^{-9}$ | 3.76 (2.22 to 6.36), $p = 8.3 \times 10^{-7}$ |
| M2a (split) | shortfall arm | 2.53 (1.57 to 4.09), $p = 1.5 \times 10^{-4}$ | 2.88 (1.56 to 5.31), $p = 7 \times 10^{-4}$ |
| M2a (split) | surplus arm | 0.25 (0.05 to 1.34), $p = 0.11$ (n.s.) | 0.25 (0.05 to 1.38), $p = 0.11$ (n.s.) |
| M3 (NB, $\hat\alpha = 0.49$) | margin, per 500 GBP/yr | 2.79 (1.87 to 4.18), $p = 5.5 \times 10^{-7}$ | 3.18 (1.99 to 5.07), $p = 1.3 \times 10^{-6}$ |
| M4 | spark spread, per +10 GBP/MWh | n/a | 1.42 (1.12 to 1.81), $p = 0.003$ |

Three results stand out. First, the raw gas price is strongly associated with contemporaneous failure hazard (M1: 4.67 to 5.25 per +50 GBP/MWh), the reading in which price spikes alone account for failure. Second, the regulated margin (M2a) is a tighter and more stable correlate: hazard ratio 2.73 to 3.03 per 500 GBP/yr of decrease, with the look-ahead-free SOQ estimate the more precisely determined ($p = 4.9 \times 10^{-9}$). At the full sample the result does not depend on the signed form: clipping the covariate to the shortfall alone gives a slightly larger gradient (3.31 to 3.76), and the split specification shows the significance is carried by the shortfall arm, the surplus arm being insignificant, so the symmetric log-linear form is not rejected but is not what identifies the result. That form-independence is a full-sample statement and does not extend to the deleted samples: as the next two paragraphs report, it is the clipped form combined with a crisis deletion that produces the weakest well-identified estimate in the paper. The negative-binomial re-estimate with an estimated dispersion parameter ($\hat\alpha = 0.49$) is essentially unchanged (2.79 to 3.18). The spark-spread falsification check (M4) is positively associated with hazard but is not the retail mechanism.

How far the M2a gradient depends on the episode that motivated the paper is tested by deleting the crisis, and the answer depends on which deletion is meant. The paper's own deletion drops all three crisis quarters (2021 Q3 to 2022 Q1), removing 26 of the 51 failures and leaving 37 quarters and 25 failures; the gradient is then 1.66 (1.23 to 2.25, $p = 8.9 \times 10^{-4}$) on SOQ and 1.68 (1.24 to 2.28, $p = 9.5 \times 10^{-4}$) on EOQ, and dropping 2021 Q4 alone gives 2.24 to 2.29 ($p = 4 \times 10^{-4}$). That deletion is one member of a family of 33 admissible ones (Section 5.5), and the family is what we report. Holding the covariate form, the count family and the cap-in-force dummy at their headline settings, across all 33 the point estimate stays above 1.6, with a minimum of 1.6103 at the deletion of 2020 Q2 to 2022 Q1 (SOQ, signed form, dummy in, Poisson, 32 quarters and 20 failures), so the direction is stable; but 21.2% of the 33 intervals cover 1.0, and 7 of the 33 leave the gradient insignificant at $p \geq 0.05$, the weakest being the deletion of 2021 Q3 to 2023 Q2 at 1.86 (0.41 to 8.57, $p = 0.42$) and the strongest of the seven the deletion of 2021 Q1 to 2022 Q3 at 3.90 (0.98 to 15.59, $p = 0.054$). Every one of the seven leaves a point estimate above 1.8, so within that scope what the family costs is significance rather than sign.

That scope is narrower than the set of specifications this paper's own pipeline builds, and the distinction matters for how the 1.6 figure should be read. Ranging the exposure convention, the covariate form, the count family and the cap dummy jointly with the deletion gives the 6,632-cell space of Section 5.5, of which 6,393 are computable. Its extremes fall outside the range above in both directions but neither is an identified estimate: the minimum is 0.16 (SOQ, clipped form, dummy in, Poisson, deleting 2021 Q3 to 2024 Q2) and the maximum 3,469 (EOQ, clipped form, dummy out, negative binomial with $\alpha = 1$, deleting 2021 Q2 to 2022 Q3), and at both the deletion leaves the clipped covariate with almost no variation, so the intervals span four to ten orders of magnitude and neither number should be quoted as a bound on anything. The decision-relevant statistic is the least-favourable estimate whose 95% interval still excludes 1.0, and it moves with the restriction imposed, so we give it at each restriction beside the cell that attains it. Over the whole space 6,039 cells return an interval excluding 1.0, and the least favourable of them is 1.5013 (1.02 to 2.22, $p = 0.041$) at SOQ with the signed form, the dummy out, Poisson, and 2020 Q4 to 2022 Q1 deleted, on 34 quarters and 21 failures; the same cell is also the least favourable of the 398 identified fits that lie inside the 33-member deletion family. Requiring the cap-in-force dummy raises that value to 1.5140 (1.07 to 2.15, $p = 0.020$) over 2,998 identified fits, at SOQ with the clipped form, Poisson, and 2020 Q1 to 2022 Q2 deleted, on 30 quarters and 19 failures. Imposing the cap-in-force dummy that Section 5.1 specifies and staying inside the 33-member deletion family, it is 1.5281 (1.16 to 2.02, $p = 0.0028$) at SOQ with the clipped form, Poisson, and 2021 Q3 to 2022 Q2 deleted, on 36 quarters and 25 failures, the least favourable of 210 identified fits. Requiring that dummy together with the signed form leaves 1,498 identified fits and 1.6062 (1.22 to 2.11, $p = 0.00066$), at SOQ with Poisson and 2020 Q1 to 2022 Q1 deleted, on 31 quarters and 19 failures, which is the only one of these four cuts in which the floor of 1.6 survives. Over those same 33 deletions, letting the form, family, dummy and convention range gives 504 fits, of which 85 fall below 1.6, 15 below 1.0, and 106 return $p \geq 0.05$, against the 7 of 33 reported above. The floor of 1.6 is therefore a property of the signed form at the headline family and dummy, where it clears 1.6 by 0.006, and not a property of the deletion family. Two boundaries of this enumeration are worth stating with the result. It ranges over point estimates and not intervals. And it excludes joint specifications by the scoping of Sections 5.2 and 5.3; refitted at the full sample with no deletion those give margin hazard ratios of 9.42 with the gas price, 2.53 with the surplus arm, 5.69 with the entrant-pool term, but 1.19 with six-month momentum and 0.71 with twelve-month momentum, so a reader who declines that scoping takes the least-favourable value below 1.0 without deleting anything, which is the same conclusion Section 6.3 reaches by a different route.

What we therefore claim is that the gradient is identified out of more than the crisis and is directionally stable across every admissible way of deleting it; that its least-favourable well-identified value over the paper's own specification space is 1.50 rather than 1.6; and that it does not survive significantly under every admissible combination of deletion and specification. Table C1 (Appendix C) reports the inference robustness: HC0 coverage is 91% at nominal 95% before any serial-dependence allowance, but the HAC(4) interval for M2a SOQ is 2.10 to 3.55 (tighter than HC0, $p = 7 \times 10^{-14}$) and the moving-block bootstrap interval is 1.59 to 7.09, comfortably excluding one. The margin gradient is the paper's robust quantity, and 2.73 is the least-favourable of the 16 full-sample cells rather than the most favourable: every other combination of form, family, dummy and convention at the undeleted sample returns a larger gradient, up to 4.83.

The identity between the margin and the price level requires the joint model M2 to be read as a direction test, and we give it no more weight than that. A simulation clarifies what it can and cannot show. Under a gas-only data-generating process (M1 fitted to the data), the observed configuration of a below-one conditional gas coefficient and an above-one margin coefficient with both significant appears in 0 of 2,000 draws; under a margin-only process the sign pattern appears 53.2% of the time with a median margin hazard ratio of 3.15. The margin-versus-level contrast is therefore genuinely identified: had the price level been the driver, the post-2022 quarters that combine high gas prices with restored allowances and near-zero failures would have contained failures, and the contrast would not flip. What the joint model cannot deliver is a gradient. Weighted by the fitted Poisson mean, the correlation of the gas price and the margin is 0.97, with 31 to 33% of the total fitted mass in two quarters, so the joint magnitudes are unstable across defensible perturbations (they range over 6 to 24 depending on covariate form and dispersion assumption, against a simulation median of 3.15) and are noise-inflated tail draws. We therefore report no joint hazard ratio as a gradient. Reparameterising the identity into its components over the cap-era sample, the market cost enters at 3.10 (2.13 to 4.49) per 500 GBP/yr and the allowance at 0.08 (0.02 to 0.25) on SOQ (cost 3.56, allowance 0.06 on EOQ), and the pure-margin restriction that the two enter with equal and opposite weight is rejected ($\chi^2 = 8.63$, $p = 0.0033$ SOQ; $\chi^2 = 9.85$, $p = 0.0017$ EOQ). The allowance side thus carries about twice the log-weight of the cost side. That rejection means the fixed-weight margin construct is imposed rather than found. It does not license reading the allowance as a privileged regulatory lever: Section 6.3 shows that the allowance's apparent dominance is a property of the allowance as a backward-looking price, and that the test which would have adjudicated its regulatory-specific content is not powered to do so.

### 6.3 Backward pricing, not the cap: the momentum horse race

The cap allowance is a backward-looking price, so the regulated margin is observationally close to price momentum, which operates on any backward-priced book with or without a cap. Table 4 races the margin against the cap-free momentum benchmark.

Table 4: The margin against a cap-free momentum benchmark (SOQ exposure, full 2016 to 2025 sample), compared by AIC (non-nested, scale-invariant). Each specification carries one market covariate, but the margin model also carries the cap-in-force dummy that Methods 5.1 requires, so it has three parameters against the momentum models' two. The race is therefore reported at both matched parameter counts as well: with the dummy added to every model, and with it removed from all of them. Momentum is current market wholesale cost minus its strictly backward trailing average, on the identical GBP/yr basis.

| Specification | Margin HR | Momentum HR | AIC as reported | AIC, dummy in every model | AIC, dummy in no model |
|---|---|---|---|---|---|
| Margin only (M2a, carries the dummy) | 2.73 (1.95 to 3.82) | n/a | 106.0 | 106.0 | 110.7 |
| Momentum-6m only (cap-free) | n/a | 8.38 (5.28 to 13.31), $p = 2 \times 10^{-19}$ | 100.5 | 99.2 | 100.5 |
| Momentum-12m only (cap-free) | n/a | 5.13 (3.80 to 6.93), $p = 2 \times 10^{-26}$ | 99.6 | 98.4 | 99.6 |

Momentum fits at least as well as the regulated margin, and on AIC better. The gap the paper previously reported, 6.4 AIC between momentum-12m and the margin, was taken from a mismatched comparison of a three-parameter margin model with a two-parameter momentum model. At matched parameter counts the gap is larger, not smaller: 7.6 AIC with the cap-in-force dummy in every model and 11.0 AIC with it in none. Correcting the mismatch therefore moves the result further in the direction this section already concluded. This is also not an artefact of the pre-cap years, where the margin is 0 by construction and momentum is not: restricting to the cap era (2019 Q1 onward), so momentum draws no advantage from years the margin cannot reach, momentum still wins on AIC (70.4 against 76.1 on SOQ; 73.9 against 82.9 on EOQ), one parameter apiece there because the dummy is identically 1 within the cap era and drops. A head-to-head model is uninformative here for the same reason M2 is: the $\mu$-weighted correlation of margin and momentum is 0.94 to 0.95, so their joint coefficients are not a contrast, which is why we rely on the non-nested AIC comparison of the separate models.

Two further tests were run. First, when the exposure covariate the data demand (Section 6.4) is added to each benchmark, the margin and momentum become statistically indistinguishable (AIC 91.3 against 90.7 on SOQ, a difference of 0.6; 95.2 against 93.2 on EOQ, a difference of 2.0), and in a joint model with that covariate both retain independent significance (margin 2.56, $p = 0.044$; momentum-6m 3.48, $p = 0.008$ on SOQ). Second, we decompose the allowance into the part a mechanical trailing average predicts and a regulatory-specific residual (the discreteness and reset-lag that make the cap a cap). The auxiliary regression has $R^2 = 0.51$, so 49% of allowance variance is regulatory-specific. Entered jointly with momentum, that residual returns a hazard ratio of 0.90 (0.51 to 1.57, $p = 0.70$) on SOQ and 0.97 (0.48 to 1.94, $p = 0.93$) on EOQ, while momentum retains a large, significant coefficient. We do not read this as showing that the regulatory-specific component is inert. Simulating the same design at a grid of true residual effects, its power to detect a residual hazard ratio of 1.20 is 0.19 and of 1.73 is 0.37, and the minimum detectable effect at 80% power is a hazard ratio of 2.98 per 500 GBP/yr. An interval running from 0.51 to 1.57 is what a design of this size returns whether the residual effect is zero or moderate, so this test is uninformative about absence and adjudicates nothing either way.

The verdict is that the cap attribution is not earned at the mechanism level, and that it rests on the horse race alone. Without the exposure covariate, momentum outperforms the regulated margin, by more at matched parameter counts than the paper previously reported; with it, the two are indistinguishable and both significant. The decomposition of the allowance neither adds to that nor subtracts from it, because the design cannot detect anything short of a near-tripling in the regulatory-specific component. What the race supports is backward-priced revenue rigidity: the failure hazard responds to the gap between current wholesale cost and a backward-looking revenue benchmark, of which Ofgem's cap allowance is one instance and not a privileged one. The property that makes the cap distinctive is not that it caused the cluster but that its backward-looking side is published by the regulator in advance, which is a policy-observability point (Section 7.3), not an identification one. We report one caveat for completeness: the pre-cap-only race (12 quarters, 8 failures) is far too thin to carry inference (it yields an uninterpretable momentum hazard ratio of order $10^{3}$ with a confidence interval spanning seven orders of magnitude, $p = 0.053$) and is reported only to forestall the suggestion that momentum's advantage was tested there.

### 6.4 The 2022 puzzle, and what the composition covariate can and cannot carry

The population model assumes a homogeneous hazard, and the paper's own data reject it. Table 5 sets quarters of essentially identical margin depth against their realised hazards.

Table 5: The 2022 puzzle. Quarters of near-identical margin depth with very different hazards (SOQ exposure). The entrant-pool column is a count of post-2015 net entrants still trading, not a share; as a share of the quarter's at-risk population it is 18.4% in 2021 Q3, 9.1% in 2021 Q4 and 0% thereafter. Section 4.4 establishes that this entrant count is identically $\max(0, N - 40)$ in the at-risk count $N$ of active suppliers in the same column.

| Quarter | Margin (GBP/yr) | Failures | SOQ at risk | Hazard per 100 supplier-months | Entrant pool, count (SOQ) |
|---|---|---|---|---|---|
| 2021 Q3 | −480 | 10 | 49 | 6.80 | 9 |
| 2021 Q4 | −975 | 14 | 44 | 10.61 | 4 |
| 2022 Q1 | −976 | 2 | 26 | 2.56 | 0 |
| 2022 Q3 | −925 | 1 | 24 | 1.39 | 0 |

The three deep-shortfall quarters span 50.44 GBP/yr in margin depth on the committed values (−975.52, −975.17, −925.08) and produced hazards spanning a factor of 7.6 on SOQ (12.4 on EOQ, whose denominator already nets out the failures; 14 on raw counts). This is a direct violation of the homogeneous-hazard premise: the covariate is nearly the same and the outcome is not.

Adding the entrant-pool share to M2a (per 10 percentage points) improves fit sharply (AIC 91.3 against 106.0, a change of −14.7), the margin gradient strengthens rather than weakening (from 2.73 to 5.69, 2.69 to 12.06, $p = 5.6 \times 10^{-6}$), the added term is itself significant (2.16 per 10 points, $p = 0.017$), and the margin-by-share interaction is 1.65 (1.28 to 2.13, $p = 1.2 \times 10^{-4}$). None of that arithmetic is in question, and none of the margin gradient is explained away by the added term; if anything it strengthens.

What that added term measures is a different matter, and it is narrower than composition. Section 4.4 shows the covariate is $\max(0, 1 - 40/N)$, a deterministic clipped function of the at-risk count $N$ that already enters every one of these models as the offset $\log N$. It therefore carries no information about the population beyond its size. Three consequences follow and we draw no others. The 14.7 AIC gain is a relaxation of the offset's restriction that the hazard scale with $N$ at unit elasticity, not the discovery of a second covariate. The interaction is a margin-by-exposure interaction: the estimated margin gradient is steeper in quarters with more active suppliers, which is a statement about the shape of the exposure response and not about who those suppliers were. And "the entrant pool was empty by 2022 Q1" is the statement that $N \leq 40$, which holds in each of the sixteen quarters from 2022 Q1 onward.

The 2022 puzzle is therefore not resolved here. Nothing above rehabilitates the attribution of the 2022 calm to the cap resets that Section 3.4 disavows, since 2022 Q3 ran a −925 GBP/yr shortfall on the raised April allowance, and the quarters that differ in outcome at nearly the same margin also differ in at-risk count, 49 entering 2021 Q3 against 24 entering 2022 Q3. Whether the suppliers active in 2022 were also less frail than those active in 2021 is the explanation the post-mortems assert (Section 2.1), but no covariate in the public data separates frailty from exposure, so this paper does not test it. Section 8 records what would: firm-level incorporation and capitalisation data, which Companies House holds and Ofgem's aggregates do not.

### 6.5 Any early-warning content is within-episode only

Table C1 (Appendix C) reports the lagged specifications. The regulated margin carries a one-quarter-ahead association in the full sample (L1b: 1.86, 1.15 to 3.00, $p = 0.012$) and a weaker two-quarter-ahead one (L2b: 1.43, 1.03 to 1.99, $p = 0.032$), while the raw gas price carries no significant lagged association (L1a: 1.99, $p = 0.14$). Neither margin lag survives the obvious stress test. Excluding the crisis window, L1b falls to 1.16 (0.81 to 1.66, $p = 0.42$) and L2b to 1.18 ($p = 0.27$); under HAC inference L2b already loses significance ($p = 0.089$) and the block-bootstrap interval for L1b is 1.09 to 9.04, barely excluding one. The lagged signal is therefore an artefact of the single episode: it is estimated entirely within the crisis and does not generalise. We report it as within-episode only, and Section 7.3 accordingly treats a margin-based indicator as corroboration of the design logic of Ofgem's existing monitoring rather than as a validated predictive instrument.

### 6.6 Named-subsample survival: cohorts and age

Table 6: Kaplan-Meier by entry cohort, named subsample (29 spells, 9 events; Wikipedia-sourced entry years; log-rank descriptive given notability selection).

| Cohort | n | Events | $S(10\,\mathrm{y})$ | Median survival |
|---|---|---|---|---|
| pre-2010 incumbent | 15 | 2 | 1.00 | not reached |
| 2010 to 2014 entrant | 4 | 2 | 0.38 | 8.4 y |
| 2015+ entrant | 10 | 5 | 0.34 | 6.3 y |

Survival separates by cohort (Figure 2; log-rank $\chi^2 = 12.58$, $p = 0.002$, descriptive): no pre-2010 incumbent in the subsample fails within ten years of entry, while the 2015+ entrant cohort's ten-year survival is 0.34 with median survival 6.3 years. Both selection caveats of Section 4.5 apply, and the incumbent $S(10\,\mathrm{y}) = 1.00$ is knife-edge (Solarplicity's spell is 10.12 years under the 1-July entry convention, so a late-2009 founding would place its failure inside ten years), so we read the cohort contrast as directional corroboration of the entry-cohort stylised facts ^\[34,35\]^, not as an estimate. The time-varying Cox model on the same panel (29 suppliers, 2,314 supplier-months, 9 events; ridge 0.01) is underpowered for market-wide covariates, as expected given that it excludes most crisis casualties: gas 0.970 per +10 GBP/MWh (0.789 to 1.192, $p = 0.77$); margin shortfall 0.942 per 500 GBP/yr (0.403 to 2.202, $p = 0.89$); age 0.972 per year (0.933 to 1.012, $p = 0.17$). The unpenalised age-only specification recovers the established age gradient: 0.836 per additional year of age (0.725 to 0.964, $p = 0.014$), directionally consistent with the cohort contrast. The population model remains the paper's estimate for market-wide covariates.

### Figures

![](figures/Figure_1.png)

Figure 1: The 2021 failure cluster against wholesale prices and the regulated margin. (a) Monthly GB domestic supplier failures (SoLR appointments plus the Bulb special administration), 2015 to 2025; (b) GB day-ahead wholesale prices, monthly averages, GBP/MWh (gas converted from p/therm at 29.3071 kWh/therm); (c) price-cap wholesale allowance minus contemporaneous market wholesale cost, typical dual-fuel Direct-Debit customer on the current-TDCV basis, GBP/yr, where negative (vermillion) = shortfall; 2021 Q4 quarterly mean −975 GBP/yr. Shaded band: August 2021 to February 2022. Sources: Ofgem data portal ^\[38,40,48\]^; failure census (Appendix A). (File: `figures/Figure_1.png`.)

![](figures/Figure_2.png)

Figure 2: Kaplan-Meier survival of GB domestic suppliers by entry cohort, named subsample (29 suppliers, 9 failures; entry years from Wikipedia infoboxes, year precision; notability-selection caveat in Section 4.5). Shaded: 95% confidence intervals. Log-rank $\chi^2 = 12.6$, $p = 0.002$ (descriptive). (File: `figures/Figure_2.png`.)

![](figures/Figure_3.png)

Figure 3: Regulated margin versus realised failure hazard, price-cap era (2019 Q1 to 2025 Q4), on start-of-quarter exposure. Points: quarters (x = cap wholesale allowance − market wholesale cost, GBP/yr, current-TDCV basis; y = domestic failures per 100 supplier-months, start-of-quarter exposure). Curve: Poisson fit (M2a) with 95% confidence interval. The 2021 Q3, 2021 Q4, 2022 Q1 and 2022 Q3 quarters are labelled: the last three sit within 50.44 GBP/yr of one another in margin depth with 14, 2 and 1 failures, so something other than the margin differs across them, and Section 6.4 states what the public data can and cannot identify it as. (File: `figures/Figure_3.png`.)

## 7. Policy discussion

### 7.1 Converting price risk into supplier credit risk, and then mutualising it

A backward-looking retail price does not eliminate the wedge between what energy costs and what households pay; it assigns it. Over August 2021 to February 2022 the GB default-tariff design assigned roughly 1,000 GBP per typical customer per year (the 2021 Q4 to 2022 Q1 shortfall) to supplier balance sheets. For well-capitalised, well-hedged suppliers this was absorbable; for others it was not, and 26 domestic suppliers failed within seven months. Which suppliers sat on which side of that line is not identified by the public data (Sections 4.5, 6.4). The failure costs did not disappear: SoLR levies are recouped through network charges on all consumers, and the Bulb administration was financed by the taxpayer until the Octopus transfer ^\[1,2\]^. The design therefore functioned, ex post, as a forced intertemporal transfer, rerouted through insolvency processes and their associated deadweight and disruption (nearly six million customer accounts were transferred across the decade's failures). One qualification belongs with that incidence statement. For the eight months from October 2022 to June 2023 the wedge was not held by suppliers or by households at all: the Energy Price Guarantee held a typical bill below the cap and the government paid suppliers the difference from public funds ^\[42\]^, so the 2022 to 2023 leg of the transfer was substantially taxpayer-funded rather than mutualised through bills (Section 3.5). Levy recovery and the Bulb administration remain the channels for the 2021 to 2022 failures themselves. Our estimates quantify the conversion rate: each 500 GBP/yr of margin decrease was associated with a 2.7 to 3.0-fold multiplication of the population failure hazard (Table 3), and across the window the realised failure rate was 9.22 per 100 supplier-months on start-of-quarter exposure, 12.15 on end-of-quarter (Table 2). The margin-by-exposure interaction adds that the estimated conversion rate is not a population constant: it is steeper in quarters with a larger at-risk population and shallower in quarters with a smaller one (Section 6.4).

### 7.2 Indexation frequency, and why the cap is the setting rather than the cause

The margin exists because retail revenue is priced off a backward-looking window. Its feasible depth scales with how much markets can move within one reset interval plus the observation lag. Ofgem's August 2022 move to quarterly updates with a shorter notice period ^\[11\]^ roughly halves the reset interval that applied in 2021, and directly targets both the period length and the observation lag identified in Section 3.2. Because the mechanism is backward pricing rather than the cap as a distinct instrument (Section 6.3), the same logic applies to unregulated fixed-tariff books: shortening the horizon over which revenue is fixed relative to procurement reduces the feasible shortfall whether the horizon is a cap period or a fixed-term contract. We do not translate the gradient into a counterfactual number of failures, because the gradient is identified overwhelmingly by one episode and, as Section 6.4 shows, averages over a population whose size the crisis itself halved; a gradient estimated largely on an at-risk population twice the size of the current one is a weak instrument for out-of-sample forecasting. The direction and the mechanism are nonetheless what the reform targets, and the post-reform record of zero domestic failures in 2023 to 2024 is consistent with the reform package, though not attributable to indexation alone (Section 7.3). The residual trade-off is pass-through speed: faster indexation shifts volatility back to households, which is the reason caps exist, so indexation frequency is a choice of where to sit between the Texas and 2021-GB poles (Section 7.4). Symmetric treatment of the downside also matters for market structure: the large positive margins of 2023 (+2,107 GBP/yr in 2023 Q1) were the mirror image of the 2021 shortfall, and a methodology that overshoots on the way down transfers from households to incumbents just as the 2021 configuration transferred from entrants to the levy base.

### 7.3 Financial resilience, composition, and the limits of a margin-based indicator

The complementary lever is the buffer suppliers must hold against the shortfall that indexation still permits. Ofgem's financial-resilience regime, ringfencing of Renewables Obligation receipts and an enhanced Financial Responsibility Principle ^\[12\]^, targets the amplifiers of 2021, when customer credit balances and accrued RO obligations functioned as unsecured working capital lost in insolvencies and recovered through levies ^\[1,7\]^. Our estimates do not speak to this lever. The only composition covariate the public data make available is a function of the at-risk count and carries no information about capitalisation (Section 6.4), so this paper measures the shortfall and not the buffer of the suppliers exposed to it, and it cannot say whether the two regimes are substitutes or complements.

On the early-warning question we are deliberately narrow. The allowance side of the margin is published before each cap period and the market side is observable daily, so a prospective margin exposure is computable in real time. But the only lagged predictive content we can find is within-episode (Section 6.5): the one-quarter-ahead association does not survive removal of the crisis, so it is hindsight with error bars, not out-of-sample signal. Moreover Ofgem has, since its December 2021 action plan and the 2022 to 2023 financial-resilience decisions, operated supplier stress-testing keyed to price scenarios and the published cap path, so a margin-based monitor is not a novel proposal but a description of supervision the regulator already performs. We therefore present the margin path as corroboration of the design logic of that existing regime, and quantify the signal it would have carried in 2021, rather than proposing it as a new instrument.

### 7.4 The Texas mirror

The February 2021 Texas crisis is the contrasting case, and we confine the comparison to what our verified references support. There, scarcity-level wholesale prices persisted for days, and the design exposure ran the other way: customers of pass-through retailers such as Griddy faced the wholesale price directly and received very large bills, while several retailers defaulted on their market obligations ^\[25-27\]^. Great Britain's cap put the same wedge on suppliers instead of households, though GB customers on fixed-term tariffs were insulated in the same way Texan retail-choice customers on fixed plans were; the GB/Texas contrast concerns who holds the wedge for the default or variable segment. Both designs ended with a socialised residual: Texan bills and market defaults were mutualised through securitisation and uplift, British failures through SoLR levies and a special administration. The common lesson is that the allocation of extreme wholesale risk is a design variable that must be chosen jointly with the buffer regime of whoever holds it, whether households, suppliers, or the state. Explicit prudential regulation of retail intermediaries, as in banking ^\[33\]^, is a further extension; that it lagged banking by decades reflects the late recognition that a retail energy supplier is a maturity- and price-risk-transforming intermediary.

### 7.5 Scope of the claim

Three boundaries apply. First, our estimates are hazard associations from one market and, dominantly, one episode; we do not claim the gradient is invariant to the reforms it motivated, since those reforms are intended to remove it. Second, the mechanism is backward pricing, not the cap as a distinct instrument, and the census cannot apportion failures between the capped default-book channel and the unhedged fixed-tariff channel, because that apportionment needs per-supplier default-tariff shares that Ofgem's data aggregate away (Section 8); we therefore bound the cap-specific claim rather than assert it. Third, the margin is not the only failure channel: the census contains a baseline of idiosyncratic exits in benign quarters, including Rebel Energy and Tomato Energy in 2025, when the margin was positive (quarterly means of about +8 to +298 GBP/yr in 2025), so resilience policy cannot be reduced to margin management alone.

## 8. Limitations

Several limitations bound the design. The analysis is observational, with 40 quarters and one dominating episode supplying most of the identifying variation. All estimates are hazard associations; no counterfactual (a capless GB in 2021) is available, and we do not attempt structural identification of the cap's causal effect. The concentration-window statistics are post-hoc; we report the scan-corrected version over the full 7,260-window space rather than relying on the naive one or on the narrower 114-window correction. The 40 quarterly observations are serially dependent, so HC0 understates uncertainty (coverage 91%); we report HAC and block-bootstrap inference for the key specifications, under which the margin gradient tightens and the lagged results weaken. Deleting the crisis window is a family of choices and the family does not deliver uniform significance: 7 of the 33 admissible deletions leave the gradient at $p \geq 0.05$ (Section 6.2), so a reader should treat the leave-out-crisis result as evidence of a stable sign rather than of a significant gradient outside the episode. Nor is the deletion the only choice that matters. Over the 6,632-cell space formed by ranging the exposure convention, the covariate form, the count family and the cap dummy jointly with the deletion, the least-favourable estimate whose interval excludes 1.0 is 1.50 (1.02 to 2.22) at SOQ with the signed form, the dummy out, Poisson and 2020 Q4 to 2022 Q1 deleted, and 106 of the 504 fits over the 33 deletions return $p \geq 0.05$. That enumeration is a lower bound on the true specification space in three respects: it covers only the choices the analysis code names explicitly, so any choice made by editing a file between runs is invisible to it; it ranges over the point estimate and not the interval, since the covariance estimator moves the interval and leaves the coefficient unchanged; and it honours the scoping of Sections 5.2 and 5.3 in excluding joint specifications, an exclusion that is not conservative, because two of those refits return margin hazard ratios below the headline and one below 1.0 (Section 6.2).

The design cannot resolve small differences between correlated backward-looking series, and this bounds the horse race as well as the margin. On simulated panels in which the regulated margin is the sole driver, this design does not keep correlated backward-looking market series more than 2.0 AIC away from the margin: 40 quarters, 51 events and 26 of those events in three quarters do not support discrimination among series that co-move as strongly as these do. The AIC gaps of Section 6.3 should be read as evidence that momentum is not worse than the margin, and not as a ranking that this design could have established at fine resolution.

The attribution is bounded, not resolved. Because the cap allowance is a backward-looking price, the regulated margin is observationally close to price momentum, and momentum fits at least as well in every specification (Section 6.3). The decomposition test of the allowance adds nothing to that either way: its minimum detectable regulatory-specific effect at 80% power is a hazard ratio of 2.98 per 500 GBP/yr, so its 0.51 to 1.57 interval is uninformative about absence and cannot be cited as evidence that the cap-specific component is inert. Apportioning failures between capped default books and unhedged fixed books would require per-supplier default-tariff shares, which Ofgem's portal aggregates into a small-suppliers column and which are therefore not derivable from the data in hand; that apportionment needs administrators' reports or an Ofgem information request and is the main remaining threat to any cap-specific claim. We accordingly claim backward-priced revenue rigidity and bound the cap attribution.

Exposure and composition measurement are limitations. The at-risk series is a quarterly snapshot census; we dual-report EOQ and look-ahead-free SOQ conventions rather than suppressing the choice, and headline magnitudes move between them (17.6 against 23.2 times). The census counting basis (active licensed suppliers with customers, white labels excluded) differs from at least one other Ofgem publication's basis (footnote 1). The entrant-pool composition covariate is a cumulative-net-entry approximation from an unnamed entries-and-exits series, and it is an exact function of the at-risk count that already enters every model as the offset (Section 4.4). It therefore carries no cohort content, and the paper draws none from it: the fit gain it produces is a relaxation of the offset's unit exposure elasticity and its interaction with the margin is a margin-by-exposure interaction. Testing whether the frailty of the entering cohort conditions the margin gradient, which is the reading the official post-mortems would support, needs firm-level incorporation and capitalisation data that the Ofgem aggregates do not carry.

Supplier-level data gaps constrain the firm-level analysis. Entry dates for the full population are unavailable in public sources: founding years exist for only 29 named spells covering 9 of 51 domestic failures, with Wikipedia-notability selection that favours incumbents. Incorporation dates for every failed supplier are obtainable from the Companies House API, which requires a registered key (pending at the time of writing) and would enable a full-census Cox analysis; until then the population Poisson model is primary and supplier-level results are corroborative. Customer counts at failure are approximate, with conflicts recorded per event rather than resolved.

Mechanism measurement is approximate. The margin is a market-wide construct at spot prices on the typical-consumption basis; it proxies the unhedged default-tariff margin. Supplier-level hedge cover, tariff-mix, and customer-book composition are unobserved, so the estimated gradient averages over heterogeneous effective exposures, and the rejection of the pure-margin restriction (Section 6.2) is consistent with those effective weights differing from the TDCV weights. The cap series is the portal's restatement at current TDCVs; we match the market-cost basis to it, and note that this restatement means quoted cap levels differ from the values announced contemporaneously (Appendix B).

External validity is limited. The gradient is estimated on one national market, most of whose identifying variation comes from a single global shock. Its portability to other markets is a hypothesis, not a finding. The mechanism, a backward-looking revenue benchmark meeting continuously repriced procurement, is nevertheless generic to lagged-pricing retail books whether capped or contracted, and the qualitative prediction that failures cluster on the margin rather than the price level is testable wherever a backward-looking benchmark and a failure record coexist. Within Great Britain, the post-2022 reforms deliberately changed the data-generating process, so the estimated gradient describes the pre-reform design; that is what makes it useful as the baseline against which the reforms should be judged.

## 9. Conclusion

Using a newly verified census of every GB energy-supplier failure over 2016 to 2025, this paper shows that the supplier insolvency wave of 2021 to 2022 was, in the data, a backward-pricing phenomenon. Failures concentrated 17.6 to 23.2-fold in the seven months when the price cap's wholesale allowance fell up to 975 GBP/yr per typical customer short of market cost, and the concentration holds at $p = 1.1 \times 10^{-15}$ after correction over the full window space it was chosen from. The margin between backward-priced revenue and current cost dominates the raw price level in population hazard models (2.73 to 3.03 per 500 GBP/yr of decrease), and at the headline covariate form, count family and cap dummy the gradient stays above 1.6 across all 33 admissible deletions of the crisis window, though 7 of the 33 leave it insignificant. Letting those three range jointly with the deletion, over the 6,632 specifications the pipeline itself defines, the least-favourable estimate whose interval excludes 1.0 is 1.50 (1.02 to 2.22) at SOQ with the signed form, the cap dummy out, Poisson and 2020 Q4 to 2022 Q1 deleted, so the direction survives the joint variation and the 1.6 floor does not. The mechanism is not specific to the cap: a cap-free price-momentum benchmark fits at least as well in every specification, and better at matched parameter counts, so the cap is one instance of backward pricing rather than a privileged one. The decomposition of the allowance into a predicted part and a regulatory-specific residual does not add to that conclusion, because the design cannot detect a residual hazard ratio below 2.98 at 80% power. Who failed at a given margin is a question this paper leaves open: the only composition covariate the public data provide is a function of the at-risk count and cannot separate the frailty of the entering cohort from the size of the population exposed. The costs of the wave were mutualised through SoLR levies and a special administration, which makes the margin-hazard gradient a market-design quantity: it prices the trade-off between how fast retail revenue tracks cost and how much failure risk the retail sector accumulates. Ofgem's post-crisis reforms, quarterly indexation and financial-resilience requirements, move the lever our estimates identify and a second one they do not. The census, reconciled to the National Audit Office and correcting two errors in widely cited secondary lists, is the contribution most likely to outlast the estimates built on it.

---

## Data and code availability

All analysis is reproducible from the accompanying repository (paper workspace `UK02-supplier-failure`): `code/01_download.py` and `code/01b_compile_events.py` (data acquisition, event-census compilation, source archiving and validation), `code/02_clean.py` (processed panels, including the TDCV-consistent margin, the SOQ exposure, the momentum benchmarks and the entrant-pool proxy), `code/03_analysis.py` (Rev 2 statistics), `code/04_figures.py` (Figures 1 to 3), `code/05_palette_check.py` (palette validation), and `code/06_redteam_analysis.py` (the momentum horse race, composition control, reparameterisation, scan correction, and HAC/bootstrap inference), with pinned dependencies (`requirements.txt`) and a download manifest recording URL, retrieval timestamp and SHA-256 for every raw file. The adversarial re-estimation reported in Sections 6.1 to 6.4 and Appendix C is in `code/v2/`: `a1_price_level_race.py` (the price-level and matched-parameter races), `a2_composition.py` (the entrant-pool covariate and the margin-by-exposure interaction), `a3_leaveout_windows.py` (the 33-member leave-out family), `a4_residual_power.py` (the power curve and minimum detectable effect for the regulatory residual), `a5_placebo_battery.py` (the discrimination limit reported in Section 8), `a6_full_scan.py` (the 7,260-window scan correction) and `a7_envelope_space.py` (the 6,632-cell specification space of Sections 5.5 and 6.2, whose dimensions and levels are read off the pipeline source rather than listed by hand, and whose fitter is validated against the `statsmodels` estimates used elsewhere to a worst relative difference of $3.6 \times 10^{-6}$). The failure-event census (`data/raw/supplier_failures.csv`), including per-event source URLs and recorded count conflicts, is released with the paper; independent deposit with a DOI is in progress. Ofgem data-portal series contain public sector information licensed under the Open Government Licence v3.0. Supplier entry years derive from Wikipedia infoboxes (CC BY-SA; per-supplier pages listed in the repository). Archived copies of third-party web pages used for event verification are retained locally for audit and are not redistributed; their URLs are recorded per event. The visual abstract is generated by `manuscript/visual-abstract.py` from the processed data only.

## Declaration of interests

None.

---

## References

[1] National Audit Office (2022) The energy supplier market. HC 68, Session 2022-23. London: National Audit Office. Available at: https://www.nao.org.uk/reports/the-energy-supplier-market/ (accessed 15 July 2026).

[2] National Audit Office (2023) Investigation into Bulb Energy. HC 1202, Session 2022-23. London: National Audit Office. Available at: https://www.nao.org.uk/reports/investigation-into-bulb-energy/ (accessed 15 July 2026).

[3] Domestic Gas and Electricity (Tariff Cap) Act 2018, c. 21. London: The Stationery Office. Available at: https://www.legislation.gov.uk/ukpga/2018/21/contents (accessed 15 July 2026).

[4] Ofgem (2018) Default tariff cap: decision, overview. London: Ofgem. Available at: https://www.ofgem.gov.uk/publications/default-tariff-cap-decision-overview (accessed 15 July 2026).

[5] House of Commons Business, Energy and Industrial Strategy Committee (2022) Energy pricing and the future of the energy market. Third Report of Session 2022-23, HC 236, 26 July 2022. London: House of Commons. Available at: https://publications.parliament.uk/pa/cm5803/cmselect/cmbeis/236/report.html (accessed 15 July 2026).

[6] House of Commons Committee of Public Accounts (2022) Regulation of energy suppliers. HC 41, Session 2022-23. London: House of Commons. Available at: https://publications.parliament.uk/pa/cm5803/cmselect/cmpubacc/41/report.html (accessed 15 July 2026).

[7] Citizens Advice (2021) Market Meltdown: how regulatory failures landed us with a multi-billion pound bill. London: Citizens Advice. Available at: https://www.citizensadvice.org.uk/about-us/our-work/policy/policy-research-topics/energy-policy-research-and-consultation-responses/energy-policy-research/market-meltdown-how-regulatory-failures-landed-us-with-a-multi-billion-pound-bill/ (accessed 15 July 2026).

[8] Oxera (2022) The energy crisis: where next for the UK energy retail sector? 30 June 2022. Oxford: Oxera. Available at: https://www.oxera.com/insights/agenda/articles/the-energy-crisis-where-next-for-the-uk-energy-retail-sector/ (accessed 15 July 2026).

[9] Littlechild, S. (2021) The challenge of removing a mistaken price cap. Economic Affairs, 41(3), pp. 391-415. doi: 10.1111/ecaf.12498.

[10] Guan, Y., Yan, J., Shan, Y., Zhou, Y., Hang, Y., Li, R., Liu, Y., Liu, B., Nie, Q., Bruckner, B., Feng, K. and Hubacek, K. (2023) Burden of the global energy price crisis on households. Nature Energy, 8, pp. 304-316. doi: 10.1038/s41560-023-01209-8.

[11] Ofgem (2022) Price cap: decision on changes to the wholesale methodology. London: Ofgem. Available at: https://www.ofgem.gov.uk/publications/price-cap-decision-changes-wholesale-methodology (accessed 15 July 2026).

[12] Ofgem (2023) Decision on strengthening financial resilience. London: Ofgem. Available at: https://www.ofgem.gov.uk/publications/decision-strengthening-financial-resilience (accessed 15 July 2026).

[13] Littlechild, S. (2019) Promoting competition and protecting customers? Regulation of the GB retail energy market 2008 to 2016. Journal of Regulatory Economics, 55, pp. 107-139. doi: 10.1007/s11149-019-09381-0.

[14] Hortaçsu, A., Madanizadeh, S.A. and Puller, S.L. (2017) Power to choose? An analysis of consumer inertia in the residential electricity market. American Economic Journal: Economic Policy, 9(4), pp. 192-226. doi: 10.1257/pol.20150235.

[15] Pollitt, M.G. and Brophy Haney, A. (2014) Dismantling a competitive retail electricity market: residential market reforms in Great Britain. The Electricity Journal, 27(1), pp. 66-73. doi: 10.1016/j.tej.2013.12.010.

[16] Competition and Markets Authority (2016) Energy market investigation: final report. London: Competition and Markets Authority. Available at: https://www.gov.uk/cma-cases/energy-market-investigation (accessed 15 July 2026).

[17] Hviid, M. and Waddams Price, C. (2012) Non-discrimination clauses in the retail energy sector. The Economic Journal, 122(562), pp. F236-F252. doi: 10.1111/j.1468-0297.2012.02537.x.

[18] Waddams Price, C. and Zhu, M. (2016) Non-discrimination clauses: their effect on British retail energy prices. The Energy Journal, 37(2), pp. 111-132. doi: 10.5547/01956574.37.2.cpri.

[19] Deller, D., Giulietti, M., Loomes, G., Waddams Price, C., Moniche, A. and Jeon, J.Y. (2021) Switching energy suppliers: it is not all about the money. The Energy Journal, 42(3), pp. 1-26. doi: 10.5547/01956574.42.3.ddel.

[20] Simshauser, P. (2018) Price discrimination and the modes of failure in deregulated retail electricity markets. Energy Economics, 75, pp. 54-70. doi: 10.1016/j.eneco.2018.08.007.

[21] Simshauser, P. and Whish-Wilson, P. (2017) Price discrimination in Australia's retail electricity markets: an analysis of Victoria and Southeast Queensland. Energy Economics, 62, pp. 92-103. doi: 10.1016/j.eneco.2016.12.016.

[22] Esplin, R., Davis, B., Rai, A. and Nelson, T. (2020) The impacts of price regulation on price dispersion in Australia's retail electricity markets. Energy Policy, 147, 111829. doi: 10.1016/j.enpol.2020.111829.

[23] Brown, D.P., Eckert, A. and Olmstead, D.E.H. (2022) Procurement auctions for regulated retail service contracts in restructured electricity markets. Energy Economics, 116, 106387. doi: 10.1016/j.eneco.2022.106387.

[24] Joskow, P.L. (2008) Lessons learned from electricity market liberalization. The Energy Journal, 29(SI2), pp. 9-42. doi: 10.5547/issn0195-6574-ej-vol29-nosi2-3.

[25] Busby, J.W., Baker, K., Bazilian, M.D., Gilbert, A.Q., Grubert, E., Rai, V., Rhodes, J.D., Shidore, S., Smith, C.A. and Webber, M.E. (2021) Cascading risks: understanding the 2021 winter blackout in Texas. Energy Research and Social Science, 77, 102106. doi: 10.1016/j.erss.2021.102106.

[26] Littlechild, S. and Kiesling, L. (2021) Hayek and the Texas blackout. The Electricity Journal, 34(6), 106969. doi: 10.1016/j.tej.2021.106969.

[27] Levin, T., Botterud, A., Mann, W.N., Kwon, J. and Zhou, Z. (2022) Extreme weather and electricity markets: key lessons from the February 2021 Texas crisis. Joule, 6(1), pp. 1-7. doi: 10.1016/j.joule.2021.12.015.

[28] Kaplan, E.L. and Meier, P. (1958) Nonparametric estimation from incomplete observations. Journal of the American Statistical Association, 53, pp. 457-481. doi: 10.1080/01621459.1958.10501452.

[29] Cox, D.R. (1972) Regression models and life-tables. Journal of the Royal Statistical Society, Series B, 34(2), pp. 187-202. doi: 10.1111/j.2517-6161.1972.tb00899.x.

[30] Cameron, A.C. and Trivedi, P.K. (2013) Regression Analysis of Count Data. 2nd edn. Cambridge: Cambridge University Press. doi: 10.1017/CBO9781139013567.

[31] Altman, E.I. (1968) Financial ratios, discriminant analysis and the prediction of corporate bankruptcy. The Journal of Finance, 23(4), pp. 589-609. doi: 10.1111/j.1540-6261.1968.tb00843.x.

[32] Shumway, T. (2001) Forecasting bankruptcy more accurately: a simple hazard model. The Journal of Business, 74(1), pp. 101-124. doi: 10.1086/209665.

[33] Lane, W.R., Looney, S.W. and Wansley, J.W. (1986) An application of the Cox proportional hazards model to bank failure. Journal of Banking and Finance, 10(4), pp. 511-531. doi: 10.1016/s0378-4266(86)80003-6.

[34] Audretsch, D.B. and Mahmood, T. (1995) New firm survival: new results using a hazard function. The Review of Economics and Statistics, 77(1), pp. 97-103. doi: 10.2307/2109995.

[35] Mata, J. and Portugal, P. (1994) Life duration of new firms. The Journal of Industrial Economics, 42(3), pp. 227-245. doi: 10.2307/2950567.

[36] Holford, T.R. (1980) The analysis of rates and of survivorship using log-linear models. Biometrics, 36(2), pp. 299-305. doi: 10.2307/2529982.

[37] Laird, N. and Olivier, D. (1981) Covariance analysis of censored survival data using log-linear analysis techniques. Journal of the American Statistical Association, 76(374), pp. 231-240. doi: 10.1080/01621459.1981.10477634.

[38] Ofgem (2026) Data portal: retail market indicators. Series used: number of active domestic suppliers by fuel type (GB); supplier entries and exits. London: Ofgem, Open Government Licence v3.0. Available at: https://www.ofgem.gov.uk/energy-data-and-research/data-portal/retail-market-indicators (accessed 15 July 2026).

[39] Ofgem (2026) State of the market: energy retail highlights, January 2026. London: Ofgem. Available at: https://www.ofgem.gov.uk/transparency-document/state-market-energy-retail-highlights-january-2026 (accessed 15 July 2026).

[40] Ofgem (2026) Data portal: costs included in the price cap level, Direct Debit (cap level and wholesale allowance per period, restated at current TDCVs). London: Ofgem, Open Government Licence v3.0. Available at: https://www.ofgem.gov.uk/energy-data-and-research/data-portal/all-available-charts (accessed 15 July 2026).

[41] Ofgem (2022) Decision on short-term interventions to address risks to consumers from market volatility (Market Stabilisation Charge). 16 February 2022, in force 14 April 2022. London: Ofgem. Available at: https://www.ofgem.gov.uk/decision/decision-short-term-interventions-address-risks-consumers-market-volatility (accessed 15 July 2026).

[42] HM Government (2022) Energy Price Guarantee. In force 1 October 2022. Available at: https://www.gov.uk/government/publications/energy-bills-support/energy-bills-support-factsheet-8-september-2022 (accessed 15 July 2026).

[43] The Energy Shop (2026) Which energy suppliers have gone bust? Available at: https://www.theenergyshop.com/guides/which-energy-suppliers-have-gone-bust (archived 15 July 2026).

[44] EnergyScanner (2026) Which energy suppliers have gone bust? Available at: https://www.energyscanner.com/which-energy-suppliers-have-gone-bust/ (archived 15 July 2026).

[45] AquaSwitch (2026) Which energy suppliers have gone bust? Available at: https://www.aquaswitch.co.uk/which-energy-suppliers-have-gone-bust/ (archived 15 July 2026).

[46] Choose.co.uk (2026) Energy crisis 2021 guide. Available at: https://www.choose.co.uk/energy/guide/energy-crisis-2021/ (archived 15 July 2026).

[47] BusinessEnergyUK (2026) List of the UK energy companies that have gone bust since 2016. Available at: https://www.businessenergyuk.com/failed-energy-companies/ (archived 15 July 2026).

[48] Ofgem (2026) Data portal: wholesale market indicators. Series used: GB day-ahead electricity (GBP/MWh), NBP day-ahead gas (p/therm), spark and dark spreads (GBP/MWh). London: Ofgem, Open Government Licence v3.0. Available at: https://www.ofgem.gov.uk/news-and-insight/data/data-portal/wholesale-market-indicators (accessed 15 July 2026).

[49] Wikipedia contributors (2026) Supplier infobox founding years, retrieved through the MediaWiki API (29 spells from 28 distinct pages, CC BY-SA). Available at: https://en.wikipedia.org/w/api.php (accessed 15 July 2026).

[50] Ofgem (2019) Ofgem appoints EDF Energy to take on customers of Solarplicity. Press release, August 2019. Available at: https://www.ofgem.gov.uk/press-release/ofgem-appoints-edf-energy-take-customers-solarplicity (accessed 15 July 2026).

[51] Ofgem (2019) Ofgem protects customers of failed supplier Toto Energy. Press release, 23 October 2019, establishing the ceased-trading date. Available at: https://www.ofgem.gov.uk/press-release/ofgem-protects-customers-failed-supplier-toto-energy (accessed 15 July 2026). See also Ofgem (2019) Ofgem appoints EDF Energy to take on customers of Toto Energy. Press release, 26 October 2019, establishing the SoLR appointment. Available at: https://www.ofgem.gov.uk/press-release/ofgem-appoints-edf-energy-take-customers-toto-energy (accessed 15 July 2026).

[52] Seabold, S. and Perktold, J. (2010) Statsmodels: econometric and statistical modeling with Python. Proceedings of the 9th Python in Science Conference, pp. 92-96. doi: 10.25080/Majora-92bf1922-011.

[53] Davidson-Pilon, C. (2019) lifelines: survival analysis in Python. Journal of Open Source Software, 4(40), 1317. doi: 10.21105/joss.01317.

[54] Machado, G.M., Oliveira, M.M. and Fernandes, L.A.F. (2009) A physiologically-based model for simulation of color vision deficiency. IEEE Transactions on Visualization and Computer Graphics, 15(6), pp. 1291-1298. doi: 10.1109/TVCG.2009.113.


## Appendix A. The failure-event census

Table A1: Domestic supplier failures, Great Britain, 2016 to 2025 (51 events). Dates are ceased-trading/SoLR dates as recorded in the census; per-event source URLs and recorded count conflicts are in `data/raw/supplier_failures.csv`. Bulb Energy is the sole special administration; all other events are SoLR appointments. Customer counts are approximate; conflicts (for example Bulb 1.7 million against NAO 1.5 to 1.6 million; Avro 580,000 against 600,000) are recorded in the event rows rather than resolved.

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

B.1 At-risk conventions. The Ofgem census snapshot labelled a given month is an end-of-quarter survivor count for the quarter containing that month. The EOQ convention uses that count as the quarter's exposure (it divides 2021 Q4's 14 failures by the 26 survivors counted after those failures); the SOQ convention uses the previous quarter's end snapshot (44 suppliers entering 2021 Q4) and is look-ahead-free. Every population-level quantity in Tables 2 to 5 is reported under both conventions; the SOQ figures lead and the EOQ figures match the data source's labelling. Total exposure 2016 Q1 to 2025 Q4: 4,998 supplier-months (EOQ) against 5,067 (SOQ).

B.2 Cap periods (portal series, restated at current TDCVs). Values are GBP/yr for a typical dual-fuel Direct-Debit customer at 2,700 kWh electricity + 11,500 kWh gas. Because the portal restates all periods at current TDCVs, these values differ from the cap levels announced contemporaneously (for example the April 2019 announced level was 1,254 at the then-applicable TDCVs against 1,159 restated). The regulated margin in this paper is computed against this restated series on the matching consumption basis. From October 2022 to June 2023 the Energy Price Guarantee held the household-facing bill below these totals and reimbursed suppliers the difference ^\[42\]^, so the October-2022 and January-2023 totals were not retail prices.

| Cap period | Months | Cap level (total) | Wholesale allowance |
|---|---|---|---|
| 2018/19 winter | 2019-01 to 2019-03 | 1,053 | 422 |
| 2019 summer | 2019-04 to 2019-09 | 1,159 | 495 |
| 2019/20 winter | 2019-10 to 2020-03 | 1,089 | 426 |
| 2020 summer | 2020-04 to 2020-09 | 1,073 | 399 |
| 2020/21 winter | 2020-10 to 2021-03 | 993 | 318 |
| 2021 summer | 2021-04 to 2021-09 | 1,084 | 385 |
| 2021/22 winter | 2021-10 to 2022-03 | 1,216 | 520 |
| 2022 summer | 2022-04 to 2022-09 | 1,877 | 1,019 |
| Oct-Dec 2022 | 2022-10 to 2022-12 | 3,371 | 2,335 |
| Jan-Mar 2023 | 2023-01 to 2023-03 | 4,059 | 2,965 |
| Apr-Jun 2023 | 2023-04 to 2023-06 | 3,116 | 2,051 |
| Jul-Sep 2023 | 2023-07 to 2023-09 | 1,976 | 994 |
| Oct-Dec 2023 | 2023-10 to 2023-12 | 1,834 | 898 |
| Jan-Mar 2024 | 2024-01 to 2024-03 | 1,928 | 985 |
| Apr-Jun 2024 | 2024-04 to 2024-06 | 1,690 | 720 |
| Jul-Sep 2024 | 2024-07 to 2024-09 | 1,568 | 613 |
| Oct-Dec 2024 | 2024-10 to 2024-12 | 1,717 | 736 |
| Jan-Mar 2025 | 2025-01 to 2025-03 | 1,738 | 755 |
| Apr-Jun 2025 | 2025-04 to 2025-06 | 1,849 | 841 |
| Jul-Sep 2025 | 2025-07 to 2025-09 | 1,720 | 734 |
| Oct-Dec 2025 | 2025-10 to 2025-12 | 1,755 | 720 |
| Jan-Mar 2026 | 2026-01 to 2026-03 | 1,758 | 690 |
| Apr-Jun 2026 | 2026-04 to 2026-06 | 1,641 | 652 |
| Jul-Sep 2026 | 2026-07 to 2026-09 | 1,663 | 729 |

From October 2022 the cap moved to quarterly periods under the August 2022 wholesale-methodology decision ^\[11\]^. Quarterly margin anchors on the matching basis: 2021 Q3 −480 GBP/yr; 2021 Q4 −975 GBP/yr; 2022 Q1 −976 GBP/yr; 2022 Q3 −925 GBP/yr; 2022 Q4 +1,167 GBP/yr; 2023 Q1 +2,107 GBP/yr (quarterly means of monthly values; `data/processed/census_quarterly.csv`).

## Appendix C. Lagged specifications and inference robustness

Table C1: Lagged specifications and autocorrelation-robust inference (SOQ exposure; only pre-quarter information). Full-sample and leave-out-crisis estimates for the lagged models, and HC0 against HAC(4) and moving-block bootstrap for the contemporaneous margin and the lags. Lag-model dispersion is elevated (Pearson $\chi^2/\mathrm{df}$ 2.8 to 5.3); confidence intervals should be read cautiously.

| Specification | Full sample | Excluding crisis window |
|---|---|---|
| L1a gas, lagged 1 quarter | 1.99 (0.81 to 4.92), $p = 0.14$ (n.s.) | n/a |
| L1b margin, lagged 1 quarter | 1.86 (1.15 to 3.00), $p = 0.012$ | 1.16 (0.81 to 1.66), $p = 0.42$ |
| L1b margin, excluding 2021 Q4 only | n/a | 1.44 (1.03 to 2.00), $p = 0.031$ |
| L2b margin, lagged 2 quarters | 1.43 (1.03 to 1.99), $p = 0.032$ | 1.18 (0.88 to 1.60), $p = 0.27$ |

| Specification | HC0 | HAC (Newey-West, 4 lags) | Moving-block bootstrap (L = 4, 2,000 reps) |
|---|---|---|---|
| M2a margin (SOQ) | 2.73 (1.95 to 3.82), $p = 4.9 \times 10^{-9}$ | 2.73 (2.10 to 3.55), $p = 7 \times 10^{-14}$ | 2.73 (1.59 to 7.09) |
| M2a margin (EOQ) | 3.03 (1.94 to 4.74) | 3.03 (2.18 to 4.22), $p = 4.6 \times 10^{-11}$ | n/a |
| L1b margin (SOQ) | 1.86 (1.15 to 3.00), $p = 0.012$ | 1.86 (1.22 to 2.84), $p = 0.0042$ | 1.86 (1.09 to 9.04) |
| L2b margin (SOQ) | 1.43 (1.03 to 1.99), $p = 0.032$ | 1.43 (0.95 to 2.17), $p = 0.089$ | n/a |

Residual lag-1 autocorrelation is 0.17 (M2a SOQ) and 0.18 (M2a EOQ). The contemporaneous margin gradient is unaffected by the serial-dependence correction (HAC tightens it; the block bootstrap widens it but excludes one comfortably). The lagged results do not survive: L2b loses significance under HAC, the block-bootstrap interval for L1b barely excludes one, and both die on removal of the crisis window (Section 6.5).

Table C2: The crisis-deletion axis (SOQ exposure, signed margin per 500 GBP/yr of decrease, Poisson, cap-in-force dummy in). All 33 contiguous deletions of three to eight quarters containing 2021 Q4 were estimated. These 33 are the deletion axis of the 6,632-cell specification space of Section 5.5, not the space itself: every row below holds the exposure convention, the covariate form, the count family and the cap dummy at their headline settings. At those settings the point estimate stays above 1.6 in all 33, with a minimum of 1.6103 at the deletion of 2020 Q2 to 2022 Q1; 21.2% of the 33 intervals cover 1.0. The seven members returning $p \geq 0.05$ are listed in full; the paper's own deletion, 2021 Q3 to 2022 Q1, is a member of the axis and returns 1.66 (1.23 to 2.25, $p = 8.9 \times 10^{-4}$). Letting the other four choices range over these same 33 deletions gives 504 fits, of which 85 fall below 1.6 and 106 return $p \geq 0.05$; the least-favourable of them whose interval still excludes 1.0 is 1.50 (1.02 to 2.22, $p = 0.041$), at SOQ exposure with the signed covariate form, the cap dummy out, Poisson, and 2020 Q4 to 2022 Q1 deleted, on 34 quarters and 21 failures; requiring the cap dummy narrows those 504 fits to 210 identified ones and the least favourable of those is 1.53 (1.16 to 2.02, $p = 0.0028$), at SOQ exposure with the clipped covariate form, Poisson, and 2021 Q3 to 2022 Q2 deleted, on 36 quarters and 25 failures (Section 6.2).

| Deletion | HR | 95% interval | p | Events remaining |
|---|---|---|---|---|
| 2021 Q3 to 2022 Q3 | 2.411 | 0.924 to 6.289 | 0.072 | 24 |
| 2021 Q3 to 2022 Q4 | 2.213 | 0.797 to 6.146 | 0.128 | 24 |
| 2021 Q1 to 2022 Q3 | 3.902 | 0.977 to 15.589 | 0.054 | 22 |
| 2021 Q3 to 2023 Q1 | 2.111 | 0.653 to 6.825 | 0.212 | 24 |
| 2020 Q4 to 2022 Q3 | 3.547 | 0.753 to 16.715 | 0.109 | 20 |
| 2021 Q1 to 2022 Q4 | 3.605 | 0.779 to 16.676 | 0.101 | 22 |
| 2021 Q3 to 2023 Q2 | 1.863 | 0.405 to 8.568 | 0.424 | 24 |
