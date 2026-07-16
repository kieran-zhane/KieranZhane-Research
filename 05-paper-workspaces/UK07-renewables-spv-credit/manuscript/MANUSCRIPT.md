# When the Wind Pays Back: Cannibalisation, Negative Prices, and Credit Risk in Great Britain's Renewables Fleet

**Target journal:** Energy Economics (Elsevier) · **Status:** G3 draft (working manuscript, 2026-07-15)
**Working title in project records:** "Cannibalisation and Credit: Revenue Risk in the UK Renewables Fleet"

---

## Abstract

Renewable electricity fleets increasingly earn less than the average market price for the power they sell, precisely because they sell it at the same time: the cannibalisation effect. We quantify this revenue erosion — and its transmission into project credit risk — for the entire British Contracts-for-Difference (CfD) portfolio, using open contract-level settlement data covering 110,639 unit-days over 2016–2026, hourly reference prices, the full auction and contract registers, and the national renewables planning database. Three facts emerge. First, generation-weighted capture ratios for CfD wind fell from roughly 1.00–1.02 in 2017–18 to 0.88–0.92 in 2024–26, an 8–12 % revenue discount to the time-averaged day-ahead price. Second, negative-price hours on the CfD reference price rose from zero in 2017 to 168 in 2025, and wind fleets generate 1.6–2.2 times more per day on negative-price days — the mechanical channel that links correlated output to value erosion and makes post-2022 contracts' negative-price carve-outs bind. Third, CfD cash flows are two-sided: generators repaid a net £346 million in 2022, the AR4 vintage realized less than its merchant capture price in 2025 (−£2.95/MWh), and no Allocation Round 3 contract has yet activated — 5,454 MW of operational or commissioning offshore wind is running merchant while deferring its contract start, a revealed option value of delay. We map these results into project-finance terms: the value of the strike-price floor, the merchant tail that the floor no longer covers, and the activation-deferral option, and set out how linking the portfolio to SPV accounts can price them.

## Highlights

- Wind capture ratios in the GB CfD fleet fell from ~1.00–1.02 to 0.88–0.92 by 2024–26
- Negative day-ahead hours on the CfD reference price rose from 0 (2017) to 168 (2025)
- Wind fleets generate 1.6–2.2× more per day on negative-price days than on other days
- CfD flows reversed in 2022: generators repaid £346m net; 2025 support hit £2.64bn
- No AR3 CfD is active: 5.5 GW of built or building offshore wind defers activation

**JEL codes:** Q42; Q48; L94; G32; D44
**Keywords:** Contracts for Difference; price cannibalisation; capture price; negative electricity prices; project finance; renewable energy; credit risk

---

## 1. Introduction

The economics of variable renewable electricity has a well-documented self-undermining property: because wind and solar plants produce at near-zero marginal cost and their output is correlated across a region, each additional megawatt-hour they deliver depresses the price received by every other megawatt-hour delivered at the same time [1,2]. The literature measures this as a declining *value factor* or *capture ratio* — the ratio of a technology's generation-weighted price to the time-averaged market price — and has documented its decline in California [3], Germany and Austria [4,5], Italy [6], and across interconnected European markets [7]. A parallel literature documents the emergence of negative wholesale prices as a symptom of system inflexibility combined with support schemes that pay generators irrespective of price [8,9,10].

What this literature has not done is follow the money to the balance sheets that carry it. Utility-scale renewable projects are overwhelmingly financed through special-purpose vehicles (SPVs) with non-recourse project debt sized against contracted revenue streams [11,12]. When capture prices fall relative to the market average, when negative-price hours proliferate, and when support contracts carve out payment during exactly those hours, the revenue floor that project debt was sized against changes shape. Recent work on power purchase agreements notes that counterparty and revenue risk in renewable offtake contracts remains essentially unexplored territory for credit analysis [13]. Great Britain is the natural laboratory for closing this gap: the Low Carbon Contracts Company (LCCC), the statutory counterparty to the Contracts for Difference (CfD) regime, publishes contract-level generation, reference prices, and actual difference payments as open data — a complete settlement record of a national support scheme, updated daily.

This paper uses that record — 110,639 unit-day settlement observations over June 2016 to July 2026, 87,984 hourly reference prices, the full 612-contract portfolio register and 569-project auction outcome register, cross-checked against the half-hourly Elexon market index and set in context with the Renewable Energy Planning Database (REPD) — to deliver the first fleet-level anatomy of revenue risk in the British renewables fleet, and to translate it into the language of project credit. We ask four questions. (i) How far have capture prices in the CfD fleet fallen relative to the market average, by technology and over time? (ii) How has exposure to negative-price hours grown, and how intensely do the fleets generate during those hours? (iii) What do actual CfD payment flows — including the scheme's two-sided payback mechanics — reveal about the revenue floor in operation? (iv) How do awarded strike prices compare with realized market value across allocation rounds, and what does the anomalous non-activation of the entire 2019 (AR3) vintage reveal about the option embedded in the contract?

The answers, in brief. Wind capture ratios fell from approximately 1.00–1.02 in 2017–18 to 0.88–0.92 in 2024–26 as intermittent CfD generation grew from 1.5 TWh to 27.2 TWh per year — a decline we present as a descriptive association, while identifying one strictly mechanical channel: wind fleets generate 1.6–2.2 times more per day on days containing negative-price hours than on other days, so their output is disproportionately sold into the weakest hours. Negative-price hours on the hourly day-ahead CfD reference price rose from zero in 2017 to 155 in 2024 and 168 in 2025; the half-hourly intraday index shows counts roughly 1.4–2.1 times higher. Payment flows are genuinely two-sided: in 2022 the portfolio as a whole *repaid* £346 million to the levy system, and by the first half of 2026 the solar CfD fleet was again a net payer (−£9.7 m, driven by the AR4 vintage's −£9.8 m). The 2025 realized strike-versus-capture gaps span £130.55/MWh (Investment Contracts) down to *minus* £2.95/MWh (AR4) — the first vintage whose indexed strike sits below its own realized capture price. And the AR3 finding: zero of twenty-two AR3 contracts have activated; fifteen (5,454 MW, all offshore wind) remain "Pre-Start Date" with register expected start dates between July 2026 and March 2028, even though the underlying plants — Seagreen, the Dogger Bank phases, Sofia — are operational or commissioning. This is not missing capacity; it is deliberate deferral of contract activation in favour of interim merchant operation, a revealed real option [14] whose exercise pattern we document from the register.

Our contributions are fourfold. First, we provide the first published capture-ratio series computed from the CfD settlement record itself — unit-day generation weighted against the contractually binding reference price, rather than reconstructed from meteorological reanalysis or exchange data. Second, we quantify negative-price exposure *of the supported fleet* on the price series that actually governs its payments, including the generation-intensity mechanism that makes the post-2022 negative-price rules bind. Third, we document the scheme's payment-flow reversal and the cross-vintage dispersion of realized strike-reference gaps, including the AR3 activation anomaly, which has to our knowledge not been systematically documented in the academic literature. Fourth, we translate these fleet-level facts into a credit-risk agenda for project finance: the value of the revenue floor, the merchant tail that survives it, and the activation-deferral option — and we specify the SPV-accounts linkage (via Companies House) that would carry this agenda to project-level credit outcomes.

The paper proceeds as follows. Section 2 positions the work in three literatures. Section 3 sets out the institutional detail of the CfD regime that our results exploit. Section 4 describes the data and licences; Section 5 the methods, exactly as computed. Section 6 presents results. Section 7 develops the credit-risk implications. Section 8 states limitations and further work, and Section 9 concludes.

## 2. Literature

**Cannibalisation and the market value of renewables.** The theoretical starting point is the merit-order effect: zero-marginal-cost generation shifts the supply curve outward in the hours it runs, depressing the clearing price in those hours [1,6,4]. Because wind and solar output is spatially correlated, the price depression is concentrated in the hours when the depressing technology itself produces, so its *unit revenue* falls faster than the time-averaged price — the value-factor decline formalised by Hirth [2] and dubbed cannibalisation in the subsequent empirical literature [3]. Joskow's [15] critique of levelized-cost comparisons rests on the same point: what matters is the price *when the plant runs*. Empirically, value factors decline with penetration in essentially every studied market [5,3], and recent work shows the decline propagates across interconnectors, with wind value factors falling roughly one percentage point per percentage point of combined domestic-plus-neighbour penetration [7]. Whether the decline is inevitable is contested — Brown and Reichenberg [16] show it is partly an artefact of forcing capacity into systems rather than pricing carbon — but its presence in realized data is not. Early GB-specific modelling anticipated exactly the pattern we document: Green and Vasilakos [17] projected that large-scale wind would depress wind-weighted prices and raise revenue volatility in the British market, and the increasing weather-dependence of the GB system has been documented at the system level [18]. What has been missing for Britain is a realized, fleet-wide capture-price record: our contribution is to compute it from the settlement data of the support scheme itself.

The magnitudes in this literature calibrate expectations for our results. Hirth's model-and-data synthesis puts the wind value factor at roughly 110 % of the average price at negligible penetration, declining to 50–80 % at 30 % market share [2]; Clò et al. estimate that each additional GWh of average hourly solar and wind production reduced Italian wholesale prices by €2.3/MWh and €4.2/MWh respectively [6]; and Stiewe et al. estimate wind value factors falling by just over one percentage point for each percentage-point rise in combined domestic and neighbouring wind penetration, with solar closer to four [7]. Against that backdrop, the decline we measure for the British CfD fleet — from parity to 0.88–0.92 at a stage when intermittent CfD output alone reached 27.2 TWh/yr — sits comfortably inside the range the cross-market literature predicts, which matters because our series is short and we deliberately avoid causal claims from ten annual observations. Two further features distinguish our measurement from most of this literature: the price we weight by is the *contractually settled* unit-day reference price rather than an exchange series matched by timestamp, and the weights are metered CfD generation rather than modelled feed-in, so the resulting ratio is the one that actually governs cash flows under the scheme.

**Negative prices and support-scheme design.** Negative day-ahead prices arise when inflexible generation meets low demand, and support payments that accrue irrespective of the price make it privately rational to generate through them [8,10]. Fanone et al. [9] treat negative spikes as a structural feature of day-ahead price formation. The design response — carving support payments out of negative-price periods — is now standard in the literature on CfD design, which argues that conventional CfDs distort dispatch and investment incentives, proposes financial variants that decouple payments from actual production [19], and quantifies the market-efficiency trade-offs of alternative design elements [20]. The defence of CfDs rests on their risk-transfer function: by stabilising revenue they lower the cost of capital, which dominates the cost structure of capital-intensive renewables [21,22]. The UK's Electricity Market Reform is the canonical implementation [23,24,25], its auctions have been studied as price-discovery mechanisms [26], and the collapse of offshore-wind auction prices across European markets to potentially subsidy-free levels by 2019 [27] frames the AR3/AR4 strike prices at the centre of our Section 6.4. The 2021–22 energy crisis then inverted the scheme's cash-flow direction and reopened the European market-design debate [28]. Our contribution here is not design analysis but measurement: we show, from settlement data, when and where the carve-outs and the two-sided mechanics actually bit.

**Project finance and credit.** Renewable generation is disproportionately financed via non-recourse project finance [11]: Steffen documents that project finance dominates renewables investment even in low-risk jurisdictions, driven by the debt-overhang constraints of non-utility sponsors, so the SPV — not a corporate balance sheet — is the credit-bearing entity for most of the fleet. The empirical banking literature shows that offtake and revenue contracts are priced into project loan spreads and leverage: Corielli et al. find that nonfinancial contracts shifting market risk away from the SPV reduce spreads and support higher gearing across more than a thousand deals [29]; Kleimeier and Megginson establish project loans as a distinct, cash-flow-dependent asset class [12]; Byoun and Xu show offtake contracts substituting for other governance and risk mitigants [30]. On the renewables side specifically, financing conditions respond to perceived revenue risk over time — margins, tenors and debt-service cover requirements for German wind and solar improved as lenders accumulated experience [31] — and the cost of capital, which these conditions determine, is a first-order driver of renewable competitiveness and systematically highest for offshore wind among the major technologies [32]. The real-options literature supplies the second ingredient we need: when a decision is irreversible and the environment stochastic, delaying a commitment has value [14,33], and support-scheme design interacts with option exercise — Boomsma et al. show that the choice and anticipated revision of support schemes shifts optimal investment timing and capacity [34]. The credit side of renewable offtake, however, is thin: a 2026 valuation framework for renewable PPAs notes that counterparty credit risk in these contracts — with its joint price and volume uncertainty — is "yet to be explored" [13]. We supply the empirical revenue-risk layer that any such credit model needs for the British market, and Section 7 states the mapping explicitly.

Relative to all three literatures, the paper's niche is the join: realized cannibalisation and negative-price exposure measured on the contractually binding reference price of a national support scheme, connected to the scheme's actual two-sided cash flows and contract-status register, and interpreted through the lens of project credit.

## 3. Institutional setting

**The CfD regime.** The Contracts for Difference scheme, established under the Energy Act 2013 [35] as part of Electricity Market Reform [23], awards low-carbon generators a 15-year private-law contract with the Low Carbon Contracts Company, a government-owned counterparty funded by a statutory levy on electricity suppliers. The contract pays the generator the difference between an administratively indexed *strike price* and a market *reference price* for each unit of metered output; when the reference price exceeds the strike, the generator pays the difference back. For intermittent technologies the reference price is the Intermittent Market Reference Price (IMRP) — the hourly GB day-ahead price, volume-weighted across the GB day-ahead auctions — applied in settlement as a generation-weighted unit-day average, so each unit's reference reflects the hours in which it actually generated. Baseload technologies settle against a season-ahead Baseload Market Reference Price (BMRP). Strike prices are indexed annually to CPI. Auction results for Allocation Rounds 1–6 are quoted in 2012 real prices; AR7 results were re-based and published in both 2012 and 2024 prices [36] — a detail that matters when comparing rounds (Section 6.4).

Three design features bear directly on our results. First, the contract is *two-sided*: unlike a feed-in premium, it claws back revenue above the strike, which is why Section 6.3 can observe the portfolio paying money back in 2022. Second, payments run off *metered output times a market reference*, not off availability: a plant that does not generate receives nothing, so any rule that suppresses generation (or any weather pattern that concentrates it into low-priced hours) passes straight through to contract cash flow. Third, the scheme's costs and paybacks flow through a statutory levy on licensed electricity suppliers (the Supplier Obligation), making the LCCC a pass-through counterparty whose credit quality rests on the levy mechanism rather than on a corporate balance sheet — the design feature that distinguishes CfD counterparty risk from the bilateral PPA counterparty risk studied in the valuation literature [13]. Auctions allocate contracts within technology "pots" (established and less-established technologies) under capacity and budget caps, with pay-as-clear pricing within delivery years [23,26]; the register also contains fourteen bilaterally negotiated Investment Contracts and one bespoke contract alongside the 597 auction-awarded CfDs.

**Allocation rounds.** Before competitive allocation, early offshore projects received bilaterally negotiated Investment Contracts (FIDeR, 2014) at high strikes. Seven auctions followed; the dates below are the outcome-publication dates recorded in the LCCC auction register used in this paper: AR1 (February 2015), AR2 (September 2017), AR3 (September 2019), AR4 (July 2022), AR5 (September 2023), AR6 (September 2024) and AR7 (offshore results January 2026; remaining technologies February 2026). Offshore wind strikes fell from £117.77/MWh (capacity-weighted, 2012 prices) in AR1 to £39.65–£41.61 in AR3 [37] and £37.35 in AR4, then rose again in AR6 (£54.23–£58.87 [38]) and AR7 (£64.23–£65.45 in 2012 prices, published as £89.49–£91.20 in 2024 prices [36]). AR5 attracted no offshore wind bids at all — the register records only geothermal, onshore wind, remote-island wind, solar and tidal awards in that round.

**Negative-price rules.** The contract's treatment of negative prices tightened over time, creating three regimes that our vintage-level results exploit. Investment Contracts and AR1 contracts have no negative-price carve-out: difference payments continue however low the reference price goes. From AR2, the "six-hour rule" applies: no difference payments are made for any period in which the hourly day-ahead reference price is negative for six or more consecutive hours [39]. From AR4, following the 2020 scheme amendments [40], the carve-out extends to *any* settlement hour with a negative day-ahead reference price. The carve-outs convert the CfD from a full price floor into a floor with holes — holes that open exactly when correlated renewable output is highest (Section 6.2).

**Contract milestones and activation.** A CfD does not begin paying at award. The generator must satisfy a Milestone Delivery Date (demonstrating committed spend or project progress), then commission within a Target Commissioning Window ahead of a contractual Longstop Date; the register tracks each contract's status ("Pre-MDD", "Pre-Start Date", "Live", "Terminated") and expected start date. Crucially, the start of the 15-year payment term within the allowed window is, in practice, at the generator's discretion: a commissioned plant can sell merchant and defer activation. This flexibility is the institutional basis of the AR3 anomaly in Section 6.4: plants such as Seagreen — fully operational since October 2023 [41] — appear nowhere in the CfD settlement record because their contracts have not started, not because the turbines are idle. (AR3 was awarded in 2019 with delivery years from 2023/24, so the absence spans the vintage's delivery window, not the dataset's full decade.)

## 4. Data

All data are open. Table 1 summarises provenance; URLs and SHA-256 checksums for every raw file are in the repository manifest (`data/raw/MANIFEST.md`). All datasets were downloaded on 15 July 2026.

**Table 1: Data provenance.** *All sources open-licence; no API keys or registration. Rows are as parsed by the pipeline.*

| # | Dataset | Source | Rows | Span | Licence |
|---|---|---|---|---|---|
| 1 | Actual CfD Generation and avoided GHG emissions (unit-day settlement: generation, reference price, payments) | LCCC Data Portal [42] | 110,639 | 2016-06-30 → 2026-07-05 | OGL v3 [43] |
| 2 | IMRP actuals (hourly GB day-ahead reference price) | LCCC Data Portal | 87,984 | 2016-06-30 → 2026-07-13 | OGL v3 |
| 3 | CfD Contract Portfolio Status (register) | LCCC Data Portal | 612 contracts | IC + AR1–AR7 + 1 bespoke | OGL v3 |
| 4 | Auction Outcomes (strike prices by round) | LCCC Data Portal | 569 projects | AR1–AR7 | OGL v3 |
| 5 | Forecast CfD Payments (not used in any result; retained for completeness) | LCCC Data Portal | 1,380 | Q3–Q4 2026 determinations | OGL v3 |
| 6 | Elexon Market Index Data (MID; half-hourly, volume-weighted across providers; cross-check series) | Elexon Insights API [44] | 328,494 raw / 164,118 settlement periods after aggregation | 2016-09-12 → 2026-07-15 | Elexon BSC open data (attribution required) |
| 7 | Renewable Energy Planning Database (REPD), Q1 2026 | DESNZ [45] | 14,316 parsed records | GB + NI planning database | OGL v3 |

Dataset 1 is the core: each row is one CfD unit on one settlement day, carrying metered CfD generation, the unit-day generation-weighted reference price (`Weighted_IMRP` for intermittent units; BMRP for baseload), the CPI-indexed nominal strike, and the actual difference payment (negative when the generator pays back). The reference price is genuinely unit-specific — we observe up to 69 distinct unit-day reference prices on a single day across the 82 units that appear in settlement — which is what allows capture prices to be computed *as settled* rather than reconstructed. Dataset 2 is the hourly price series from which annual baselines and negative-hour counts are computed; it is the contractually relevant series for intermittent CfD revenue. Dataset 6 provides an independent half-hourly market index for cross-checking negative-price counts; zero-volume index publications are excluded before volume-weighting. Dataset 7 provides fleet context only; REPD covers larger sites (≥150 kW) and therefore understates national capacity — in particular, REPD operational solar (10,918 MW) excludes sub-150 kW rooftop capacity and must not be read as UK total solar capacity.

Three external ground-truth checks support the pipeline: capacity-weighted AR6 offshore strikes reproduce the DESNZ-published clearing prices exactly [38]; annual net top-up totals match independent computations from the same public dataset to rounding (2022: −£346 m; 2025: £2.64 bn); and day-ahead negative-hour counts are consistent in magnitude and trend with published N2EX-based counts (e.g., 107 hours in 2023, 149 in January–September 2024 [46]), with exact equality not expected because the IMRP volume-weights across GB day-ahead auctions rather than tracking a single exchange.

*Licence statements.* This paper contains public sector information licensed under the Open Government Licence v3.0 [43]. It also contains BMRS data: © Elexon Limited copyright and database right 2026 [44]; use of Elexon data does not imply Elexon's endorsement of this work.

## 5. Methods

All computations are performed by a four-script Python pipeline (`code/01_download.py` … `04_figures.py`) whose outputs are the seven analysis tables in `data/processed/analysis/` and Figures 1–4; every number in Section 6 traces to those tables. Definitions follow, exactly as computed.

**Capture price and capture ratio.** For technology $T$ and calendar year $y$, using intermittent-reference (IMRP) unit-days with positive generation:

$$P^{capture}_{T,y} = \frac{\sum_{i,d \in T,y} g_{i,d} \, \bar{p}_{i,d}}{\sum_{i,d \in T,y} g_{i,d}},$$

where $g_{i,d}$ is unit $i$'s CfD generation (MWh) on day $d$ and $\bar{p}_{i,d}$ is the unit-day generation-weighted reference price (£/MWh) as settled. The baseline price $P^{base}_{y}$ is the simple time-average of the hourly IMRP series over the same year, and the capture ratio is $P^{capture}_{T,y} / P^{base}_{y}$. A ratio below one indicates the fleet earns less than the time-averaged market price — cannibalisation in the value-factor sense of [2]. Because the numerator uses the settled unit-day reference, the ratio captures *when* units generated, not bidding behaviour or imbalance outcomes.

**Negative-price hours and exposure.** Negative-price hours per year are counted directly on the hourly IMRP series (price < 0). The Elexon MID cross-check counts negative half-hourly settlement periods and divides by two. Exposure is measured two ways on IMRP unit-days with positive generation: (i) the share of a technology-year's generation occurring on days with at least one negative hour; and (ii) the *generation-intensity ratio* — mean daily fleet generation on negative-price days divided by mean daily generation on other days. The intensity ratio is the mechanical link between correlated output and value erosion: a ratio above one means the fleet disproportionately produces into the weakest days.

**Payment decomposition.** For each technology group and year, market revenue is generation × reference price (unit-day `Weighted_IMRP` for intermittent; BMRP for baseload), and the top-up is the sum of actual CfD difference payments (negative = generator pays back). Totals are reported in £ million nominal; no deflation is applied to payment flows.

**Strike-price comparisons.** Awarded strikes are capacity-weighted means of final auction outcomes by round and technology, in the price base of the award (2012 prices for AR1–AR6; 2024 prices for AR7 — see Section 6.4). Capacity weighting is appropriate for awarded strikes because awarded projects have no generation history; realized comparisons switch to generation weighting because settlement exposure is proportional to output, not nameplate. Realized comparisons avoid the price-base problem entirely by using the CPI-indexed *nominal* strike carried in the settlement data, generation-weighted by round-year, against the same round-year's generation-weighted realized capture price; the gap is the per-MWh top-up earned (positive) or repaid (negative).

**Partial years.** The settlement record starts 30 June 2016 and the download closes mid-July 2026; 2016 and 2026 are flagged partial in every table and figure, and no partial year is annualised. A window-alignment check for 2026 (generation to 5 July vs baseline to 13 July) moves the 2026 baseline from £92.95 to £92.55/MWh and capture ratios by less than 0.005 — immaterial.

**Integrity checks.** Negative-hour counts respect clock changes: the raw hourly IMRP series is local-time with genuine 23-hour spring-forward and 25-hour fall-back days, and deduplication drops zero rows (87,984 in, 87,984 out), so annual counts are true hour counts. The settlement panel contains no duplicate unit-day keys and no negative-generation rows; 3,919 zero-generation rows carry approximately zero payments in aggregate and are harmless to the payment decomposition. Auction outcomes are filtered to final-version records (all 569 rows), precluding initial/final double counting. The full pipeline reproduces byte-identically from the archived raw files, whose SHA-256 checksums are pinned in the manifest.

## 6. Results

### 6.1 Capture prices: the cannibalisation record (Figure 1)

![](figures/Figure_1_capture_ratio.png)

**Figure 1** (`figures/Figure_1_capture_ratio.png`): *Capture ratios (generation-weighted capture price ÷ time-averaged hourly day-ahead price) for the CfD offshore wind, onshore wind and solar PV fleets, GB 2017–2026. Values below 1 indicate price cannibalisation; open markers mark partial years (2026 to mid-July). The solar PV fleet is small (<30 GWh/yr) before 2025. Sources: LCCC Actual CfD Generation dataset; LCCC IMRP actuals.*

Table 2 reports the full series. In 2017–18, the young offshore fleet captured the market average or slightly better (1.02 in 2017, 1.00 in 2018); onshore wind's first, tiny year (43.5 GWh in 2018) came in at 1.06. By 2024–26 the wind fleets capture 0.88–0.92: offshore 0.9249 in 2024, 0.914 in 2025, 0.903 in the first half of 2026; onshore 0.884, 0.889 and 0.887. That is an 8–12 % generation-weighted revenue discount to the time-averaged day-ahead price. Over the same period, intermittent CfD generation grew eighteen-fold, from 1.5 TWh (2017) to 27.2 TWh in 2025 (offshore 25,363 GWh; onshore 1,522 GWh; solar 291 GWh) as successive vintages commissioned.

**Table 2: Capture ratios by technology-year.** *Baseline = time-averaged hourly IMRP. 2026 partial to mid-July. Source: `capture_ratios.csv`.*

| Year | Offshore wind | Onshore wind | Solar PV | Baseline IMRP (£/MWh) |
|---|---|---|---|---|
| 2017 | 1.02 | — | 0.95 | 45.32 |
| 2018 | 1.00 | 1.06 | 0.99 | 57.44 |
| 2019 | 0.96 | 0.94 | 0.96 | 42.94 |
| 2020 | 0.98 | 0.96 | 0.89 | 35.26 |
| 2021 | 0.98 | 0.95 | 0.84 | 117.85 |
| 2022 | 0.86 | 0.87 | 1.00 | 204.70 |
| 2023 | 0.95 | 0.96 | 0.96 | 94.13 |
| 2024 | 0.92 | 0.88 | 0.89 | 72.52 |
| 2025 | 0.91 | 0.89 | 0.85 | 80.66 |
| 2026* | 0.90 | 0.89 | 0.91 | 92.95 |

The capture *ratio* is the appropriate metric here precisely because the price *level* moved so violently over the sample: the annual baseline ranges from £35.26/MWh (2020) to £204.70/MWh (2022). Dividing by the time-averaged price nets out the gas-price cycle and isolates the temporal-correlation component of revenue — what a megawatt-hour of the fleet's output earned relative to a flat-profile megawatt-hour in the same year. Read this way, the two wind technologies move in near-lockstep from 2019 onwards (the two ratios never differ by more than 0.04 in any year from 2019), which is what the mechanical account of Section 6.2 predicts: both fleets face the same weather system and the same correlated-output discount. It is also worth stating what the capture ratio does *not* measure: because the numerator is the settled reference price rather than achieved revenue, it excludes balancing-market outcomes, curtailment compensation and bilateral hedging — it is the pure day-ahead value of the generation profile, which is exactly the quantity the CfD settles against.

Three features deserve care. First, the decline is not monotone: the 2022 trough (0.86–0.87 for wind) coincides with the gas-crisis price level of £204.70/MWh average and reflects extreme within-year price volatility rather than renewable penetration — treating 2022 as a cannibalisation observation would overstate the trend, so we read the series as 2017–18 versus 2023–26 and treat the association with fleet growth as correlational; the literature's cross-market evidence [2,3,7] supplies the causal interpretation we do not attempt here. Second, one channel *is* mechanical and internal to our data: Section 6.2 shows wind fleets generate 1.6–2.2 times more on negative-price days, which arithmetically drags generation-weighted capture below the time average. Third, solar ratios before 2025 rest on five AR1 units generating under 30 GWh/yr and are noisy (the 2022 value of 1.00 is a small-fleet artefact); the 2025–26 readings (0.85, 0.91) reflect the AR4+ build-out (291.2 GWh in 2025; 566.9 GWh in the first half of 2026 alone) and are the first informative solar observations.

### 6.2 Negative-price hours and exposure (Figure 2)

![](figures/Figure_2_negative_hours.png)

**Figure 2** (`figures/Figure_2_negative_hours.png`): *Negative-price hours per year in the GB power market, 2017–2026: hourly day-ahead reference price (LCCC IMRP) and half-hourly intraday market index (Elexon MID, volume-weighted across providers). 2026 partial to mid-July. Sources: LCCC IMRP actuals; Elexon Insights MID.*

**Table 3: Negative-price hours per year.** *IMRP = hourly day-ahead CfD reference price (primary); MID = Elexon half-hourly market index, negative settlement periods ÷ 2 (cross-check). Source: `negative_hours.csv`.*

| Year | Neg. hours (IMRP) | Neg. hours (MID) | Min IMRP (£/MWh) |
|---|---|---|---|
| 2017 | 0 | 20.5 | 1.57 |
| 2018 | 0 | 5.5 | 9.09 |
| 2019 | 1 | 29.5 | −2.84 |
| 2020 | 91 | 160.5 | −38.80 |
| 2021 | 8 | 32.5 | −14.47 |
| 2022 | 22 | 66.5 | −44.51 |
| 2023 | 98 | 210.0 | −51.52 |
| 2024 | 155 | 241.0 | −23.77 |
| 2025 | 168 | 242.5 | −32.17 |
| 2026* | 56 | 116.5 | −41.08 |

The day-ahead reference price never went negative before 2019. The lockdown year 2020 produced a first spike (91 hours), the tight years 2021–22 suppressed the count, and the structural climb then resumed: 98 hours in 2023, 155 in 2024, 168 in 2025 (1.92 % of all hours), with 56 hours already by mid-July 2026. Intraday counts run 1.4–2.1 times higher — negative pricing is more frequent within-day than day-ahead — and the floor has deepened, with minima of −£51.52/MWh (2023, day-ahead) and −£99.01/MWh (2025, half-hourly index).

Exposure of the supported fleet is substantial. In 2024, 11.9 % of offshore and 13.8 % of onshore CfD generation occurred on days containing at least one negative day-ahead hour (2025: 10.0 % and 12.1 %); solar's exposure was 9.9 % in 2024 and 6.2 % in 2025. The mechanism is the intensity ratio: over the full years 2019–2025, wind fleets generated 1.6–2.2 times more per day on negative-price days than on other days (minimum 1.57, maximum 2.21). In 2025, for example, the offshore fleet averaged 105.3 GWh/day on negative-price days against 67.0 GWh/day on other days. This is the mechanical face of cannibalisation — the fleet's own weather-correlated output is what makes those days negative — and it is exactly the configuration in which the AR2 six-hour rule and the AR4 any-hour rule withhold support. Solar shows no comparable intensification (ratios 0.4–1.4 across 2019–2025): GB negative-price days are predominantly high-wind, not high-sun, events.

The gap between the two counting conventions is itself informative. The six-hour rule (AR2–AR3 contracts) requires *consecutive* negative day-ahead hours, so scattered single negative hours — the typical early pattern — never triggered it; the AR4+ any-hour rule bites on every one of the 155–168 annual hours in Table 3. And because the intraday index goes negative 1.4–2.1 times more often than the day-ahead reference, a plant that clears the day-ahead but balances intraday faces negative realized prices even in hours where its CfD still pays — a wedge between the contractual reference and physical reality that grows with the intraday count. Finally, the deepening of the tail matters as much as the count: the worst day-ahead hour moved from −£2.84/MWh (2019) to −£51.52 (2023), and the worst half-hourly index observation reached −£99.01/MWh in 2025. For an unsupported merchant plant those are realized selling prices; for an AR4+ CfD plant they are hours of zero support in which generating at all costs money.

### 6.3 Payment flows: the two-sided floor in operation (Figure 3)

![](figures/Figure_3_payment_flows.png)

**Figure 3** (`figures/Figure_3_payment_flows.png`): *CfD portfolio revenue split between market revenue at reference prices and CfD top-up payments, £ million nominal, 2017–2026 (2026 partial to mid-July). Red segment: net generator payback in 2022. Bar labels give the net total. Source: LCCC Actual CfD Generation dataset.*

**Table 4: CfD portfolio market revenue vs top-up (£ million, nominal).** *Market revenue = generation × reference price (unit-day weighted IMRP for intermittent; BMRP for baseload). Negative top-up = generators pay back. Source: `payment_flows.csv` (2018 and 2020 rows are sums of the same table's technology rows).*

| Year | Market revenue | CfD top-up | Net total | Top-up share |
|---|---|---|---|---|
| 2017 | 243 | 420 | 663 | 63.4 % |
| 2018 | 599 | 903 | 1,503 | 60.1 % |
| 2019 | 775 | 1,496 | 2,271 | 65.9 % |
| 2020 | 833 | 2,296 | 3,129 | 73.4 % |
| 2021 | 2,118 | 997 | 3,115 | 32.0 % |
| 2022 | 3,488 | −346 | 3,142 | −11.0 % |
| 2023 | 1,932 | 1,394 | 3,325 | 41.9 % |
| 2024 | 2,261 | 2,360 | 4,621 | 51.1 % |
| 2025 | 2,730 | 2,640 | 5,370 | 49.2 % |
| 2026* | 1,630 | 1,331 | 2,961 | 44.9 % |

Until 2020 the scheme was predominantly subsidy: top-ups were 60–73 % of portfolio revenue. The 2021–22 price shock inverted the contract: in 2022 — the only net-payback year — generators repaid £346 million net (offshore wind −£173 m; onshore −£117 m; baseload −£52 m; solar −£3 m), demonstrating that the two-sided design transfers windfalls back to the levy system in practice, not just on paper [28]. Payback is not rare at the daily level: 25,910 of 110,639 unit-days (23 %) carry negative payments. Support then rebounded to record nominal levels — £2,360 m in 2024 and £2,640 m in 2025 — as post-crisis vintages commissioned and prices normalised; cumulative net top-up since scheme inception reached £12.2 bn by end-2025. A new reversal is already visible at vintage level: in the first half of 2026 the solar CfD fleet as a whole was a net *payer* (−£9.7 m), driven by AR4 solar (−£9.8 m, partly offset by other rounds) — young contracts, at low strikes, meeting a period of firm daytime prices.

The composition of the rebound is worth unpacking, because it is a vintage effect rather than a price effect. The 2024–25 baseline prices (£72.52 and £80.66/MWh) are unremarkable by post-crisis standards, yet nominal support set records in both years. The reason is visible in the technology rows of `payment_flows.csv`: offshore generation grew from 17.2 TWh (2023) to 22.0 TWh (2024) and 25.4 TWh (2025) as high-strike capacity commissioned, and the top-up per unit of output is dominated by the Investment Contract and AR1 vintages whose indexed strikes (Section 6.4) had climbed above £150–£204/MWh. In other words, record support coexists with an AR4 vintage paying money back: the portfolio aggregate conceals exactly the cross-vintage dispersion that Section 6.4 measures and Section 7 prices. For the levy payer, the same table reads as a hedge: in the crisis year the scheme returned £346 m and market revenue carried the portfolio; in normal years the top-up is the price of having fixed twenty-five terawatt-hours of low-carbon output at pre-crisis strikes.

### 6.4 Strike versus reference by allocation round, and the AR3 anomaly (Figure 4)

![](figures/Figure_4_strike_vs_reference.png)

**Figure 4** (`figures/Figure_4_strike_vs_reference.png`): *Generation-weighted CPI-indexed nominal strike prices by allocation round vs the annual mean GB day-ahead price, 2017–2026 (2026 partial to mid-July). Investment Contracts and AR1 lock in strikes ≈2–2.5× recent market prices, while AR4 strikes sit at or below market. AR3 is absent: no AR3 contract has activated. Sources: LCCC Actual CfD Generation dataset; LCCC IMRP actuals.*

**Awarded strikes.** Capacity-weighted awarded strikes for offshore wind fell AR1 £117.77 → AR2 £62.14 → AR3 £40.67 → AR4 £37.35 (all 2012 prices), then rose to AR6 £57.39 (2012 prices) and AR7 £90.91 — the AR7 figure being in the round's new 2024 price base, equivalent to £64.23–£65.45 in 2012 prices per the official results [36]. (The LCCC register stores AR7 strikes in the 2024 base; AR1–AR6 in the 2012 base. Appendix Table A1 reports all rounds and technologies with this caveat.) Onshore wind runs AR1 £82.04 → AR4 £42.47 → AR5 £52.29 → AR6 £50.90 → AR7 £72.24 (2024 base); solar AR1 £65.80 → AR4 £45.99 → AR5 £47.00 → AR6 £50.07 → AR7 £65.23 (2024 base). The V-shape — a decade of decline through AR4, then a post-crisis re-rating [27,26] — defines each vintage's distance from the market. Floating offshore wind traces the same repricing in miniature and more steeply: a single 32 MW AR4 award at £87.30 (2012 prices) was followed by 400 MW at £139.93 in AR6 and 192.5 MW at £216.49 (2024 base) in AR7, a reminder that the cost re-rating after 2022 hit capital-intensive emerging technologies hardest. The scale shift across rounds matters as much as the prices: AR4 alone cleared 6,994 MW of fixed-bottom offshore wind at the sample's lowest strike, and AR7 cleared 8,245 MW at its highest since AR1 — so the fleet's *future* vintage composition tilts toward exactly the collar-like (AR4) and re-rated (AR7) contract types whose credit profiles Section 7 distinguishes.

**Realized gaps.** In settlement, the dispersion across vintages is extreme. In 2025 the generation-weighted indexed strike versus realized capture price was: Investment Contracts £204.38 vs £73.83 (gap +£130.55/MWh; strike ≈2.5× the year's mean day-ahead price); AR1 £153.44 vs £70.97 (+£82.47; ≈1.9×); AR2 £86.60 vs £74.92 (+£11.68); AR4 £65.68 vs £68.63 (**−£2.95** — the first vintage to realize *less* than its own capture price, i.e., its CfD was out of the money on average). In the crisis year 2022, AR1 and AR2 both paid back heavily (−£49.60 and −£79.81/MWh respectively). In the partial year 2026, AR4 (−£18.39), AR5 (−£11.58) and AR6 (−£6.16) are all running below market. The scheme thus simultaneously contains vintages functioning as deep subsidies and vintages functioning as generator-funded price caps.

The AR2 path traces the whole cycle in one vintage. Its first generation year, 2021, opened *under water*: an £88.59 indexed strike against a £150.65 realized capture price (−£62.06/MWh), deepening to −£79.81 in 2022 — the vintage effectively sold its output at a self-funded cap through the crisis. Normalisation flipped the sign (+£12.65 in 2023, +£18.86 in 2024, +£11.68 in 2025), and by the first half of 2026 the gap had narrowed to +£4.78 as capture prices firmed. Meanwhile the Investment Contracts never went materially negative even in 2022 (+£1.08/MWh): their strikes were so high that the worst price year in the sample barely reached them. Between these poles, every allocation round is a different financial instrument sharing one legal template.

**The AR3 anomaly.** AR3 does not appear in Figure 4 at all, because no AR3 generation appears anywhere in the settlement record: zero of the 22 AR3 contracts in the portfolio register are "Live". Fifteen contracts — 5,454.0 MW, all offshore wind: the Seagreen, Sofia and Dogger Bank A/B/C phases — remain "Pre-Start Date" with register expected start dates from July 2026 to March 2028; four were terminated (234.6 MW, including the 12 MW Forthwind demonstrator and 189 MW Muaitheabhal); and three Remote Island Wind contracts (86.2 MW) are pre-milestone with expected starts 2028–2030. The correct reading — and the one we insist on — is *not* that AR3 capacity failed to materialise. Seagreen has been fully operational since October 2023 [41]; the Dogger Bank phases are operational or commissioning. These plants have sold merchant power for years while their CfDs — struck at £39.65–£41.61 in 2012 prices when the market subsequently averaged £72–205/MWh (Table 2) — remain unactivated within their contractual windows. Absence from settlement reflects deliberate deferral of contract activation with interim merchant operation, not absent generation. Section 7.3 develops what this revealed option exercise means for credit.

### 6.5 Fleet context

The CfD portfolio is only part of the exposed fleet. REPD (Q1 2026, operational, larger sites only) records 15,271 MW of onshore wind across 778 sites, 15,129 MW of offshore wind across 48 sites, 10,918 MW of solar PV across 1,393 sites, and 4,755 MW of batteries (171 sites) in GB and Northern Ireland. The 612 CfD register contracts therefore hedge a fraction of operating renewable capacity; the remainder — merchant, Renewables Obligation and feed-in-tariff capacity — faces the capture-price and negative-price environment of Sections 6.1–6.2 *without* a strike-price floor, an extrapolation we flag as an assumption in Section 8 since our ratios are computed on the CfD fleet itself. (REPD's ≥150 kW threshold means these totals exclude small rooftop capacity and are not national capacity statistics.)

## 7. Credit-risk implications

This section translates the fleet-level record into project-finance terms. It is institutional analysis: we compute no default probabilities or spreads here — the SPV-accounts linkage that would support them is Section 8's agenda — but each mechanism below is disciplined by a measured quantity from Section 6.

### 7.1 The revenue floor and its holes

Project debt against renewable assets is sized on contracted revenue: the empirical banking literature finds offtake contracts materially reduce spreads and support higher leverage [29,30,12], and CfDs exist precisely to perform this risk transfer at national scale [21,23]. Our results let one see the floor working — and leaking — in realized cash flows.

*The floor works.* Investment Contract and AR1 units earned £130.55 and £82.47/MWh above their realized capture prices in 2025 (Section 6.4). For those vintages the capture-ratio decline of Section 6.1 is almost fully absorbed by the counterparty: cannibalisation erodes the *reference* leg, and the top-up expands mechanically to fill the gap. A lender to an IC/AR1 SPV holds, in effect, an inflation-indexed revenue stream from a statutory levy-funded counterparty; the 2022 payback year (−£346 m portfolio-wide) demonstrates the symmetric obligation, which is a liquidity consideration — cash flows out of the SPV whenever the reference exceeds the strike — rather than a solvency one for plants whose strike still far exceeds cost.

*The floor leaks where output concentrates.* For AR2+ vintages the negative-price carve-outs remove support in exactly the hours Section 6.2 shows the fleet over-produces: 155–168 negative day-ahead hours per year in 2024–25, wind generating 1.6–2.2× its normal daily rate on those days, and 10–14 % of annual wind generation falling on negative-price days. Under the AR4+ any-hour rule the rational response is to curtail (revenue in those hours is otherwise negative-price merchant exposure), so the carve-out converts price risk into *volume* risk — lost production that debt service must absorb; the behavioural response is already documented for the six-hour rule, with AR2 generators cutting output by 77–92 % when prices are negative for six or more consecutive hours [47]. The materialisation in cash flow is visible in our data: AR4 solar was a net payer of £9.8 m in the first half of 2026, and the AR4 vintage as a whole realized £2.95/MWh *below* its capture price in 2025. An AR4 contract at a £37.35 (2012 prices) strike is not a subsidy stream; it is a collar whose floor sits near — in 2025, below — realized market value, with payment suspended in the fleet's highest-output hours. Debt sized on the assumption that "a CfD is a CfD" mis-prices the vintage cross-section documented in Section 6.4.

*Sizing and covenant mechanics.* The practical channel from these facts to credit metrics is the debt-service cover ratio. Project debt is sized so that projected revenue covers scheduled service with a contracted-revenue cushion; lenders apply lower cover requirements to contracted than to merchant revenue [31,29]. Every mechanism above enters that calculation differently by vintage. For IC/AR1, the cushion is levy-backed and CPI-indexed and the only stochastic term is volume. For AR2–AR3, projected revenue must haircut hours lost to the six-hour rule — a haircut whose realized frequency (Table 3) was near zero when those deals were financed in 2017–2019 and is now two orders of magnitude larger. For AR4+, the model needs a joint distribution of negative-hour counts and fleet-correlated output — precisely the two series this paper publishes — because the lost hours are the plant's *highest-output* hours, not average hours: weighting by the 1.6–2.2× intensity ratio roughly doubles the revenue-at-risk per negative hour relative to a naive uniform assumption. None of this is priced by treating "CfD-backed" as a binary credit enhancement.

### 7.2 The merchant tail

Section 6.5 bounds the hedge: CfD contracts cover part of a fleet of ~30.4 GW of large-site wind and 10.9 GW of large-site solar. Capacity outside the CfD — merchant, RO, FiT — earns the capture prices of Table 2 with no floor at all, and RO-era assets were financed on certificate-plus-merchant revenue whose merchant leg has eroded 8–12 % relative to the market average. For these SPVs the negative-hour growth (0 → 168 hours/year across a decade) is a direct revenue subtraction, and the trend is structural in the sense that it survives the post-crisis normalisation of price levels (Table 3). We emphasise the correlational status of the trend (Section 6.1) — but a lender's stress scenario does not require causal identification, only the realized distribution: our tables provide exactly the year-by-year severity (e.g., minimum day-ahead price −£51.52/MWh; intraday −£99.01/MWh) a downside case needs. The cost-of-capital literature already shows financing conditions respond to revenue-risk perceptions [31,32]; what has been missing is a public, contract-grade record of the risk factor itself for the British market.

Two features make the merchant tail heavier than the CfD-fleet numbers alone suggest. First, composition: the unhedged stock is disproportionately *older* — wind accredited under the Renewables Obligation before that scheme closed to new capacity [25] — and refinances or trades on secondary markets against today's revenue outlook, not its vintage's; a capture discount that has widened from ≈0 to 8–12 % since 2017 lands directly on those valuations. Second, convexity: the negative-hour count grew faster than linearly outside crisis years (1 → 91 → 98 → 155 → 168 across 2019–2025, with the suppressed 2021–22 counts explained by crisis prices), and each negative hour costs a merchant plant its own realized price rather than a fixed amount, with the tail deepening as Section 6.2 documents. A merchant or RO stress case built on pre-2020 history — zero to one negative hours per year, minimum price above −£3/MWh — is not a conservative case anymore; it is the wrong distribution.

### 7.3 The activation-deferral option

The AR3 record is, to our knowledge, the cleanest publicly observable exercise of the CfD activation option: fifteen contracts (5,454 MW) held unactivated for years while the underlying plants sold merchant into a market whose annual mean price (£72.52–£204.70/MWh, 2022–25) far exceeded their £39.65–£41.61 (2012 prices) strikes. The structure is a textbook option to wait [14,33,34]: activating starts a 15-year clock on a low fixed price; deferring preserves merchant upside while the contract — within milestone and longstop constraints — remains available as insurance against a price collapse. That the entire surviving vintage deferred is the market's revealed valuation: the option value of merchant operation exceeded the floor value of a £40-class strike throughout 2021–2025.

For credit analysis this cuts both ways. On one side, deferral demonstrates equity-friendly flexibility that standard project-finance modelling of "contracted" assets ignores: the asset is not a fixed-price annuity but a switchable claim, and the switch has been exercised. On the other, an SPV operating merchant while its CfD sleeps carries merchant risk *now* — the capture-ratio and negative-price exposure of Sections 6.1–6.2 — with debt that may have been marketed on the strength of the contract; the register's expected start dates (July 2026 – March 2028) imply the vintage will activate onto strikes far below the current market as its merchant window closes. And the option is vintage-specific: it was valuable for AR3 because merchant prices exploded above a record-low strike; for the re-rated AR6/AR7 strikes the same option is likely worthless at issue. Counterparty risk, the focus of the emerging PPA-CVA literature [13], is comparatively benign here — the LCCC is statutory and levy-funded — which isolates the *market-risk* channels above as the binding credit question for CfD-backed SPVs.

The deferral also has a distributional and a timing consequence that a credit file should record. Distributionally, every deferred year is a year in which the levy payer neither supports the plant nor recovers the difference between merchant prices and a £40-class strike — the two-sided hedge of Section 6.3 simply does not exist for capacity whose contract is dormant, in years (2022–25) when an active AR3 CfD would have been a large net *payer* into the levy. For the SPV, symmetric logic applies at activation: the register's expected start dates fall in 2026–2028, so the AR3 fleet is scheduled to begin its 15-year term on strikes of £39.65–£41.61 (2012 prices) precisely as its merchant premium closes; the credit profile then inverts in one step from a merchant asset with an insurance option to a tightly collared contracted asset carrying the AR2-era six-hour carve-out into a market that now produces 155–168 negative day-ahead hours per year. Both states are analysable with the series in this paper; what is not defensible is modelling the vintage as though it had been a contracted annuity since 2023.

### 7.4 Summary for practitioners

The vintage cross-section, not the scheme average, is the unit of credit analysis. IC/AR1 paper is levy-backed annuity with payback liquidity risk; AR2/AR3 paper carries the six-hour carve-out and, in AR3's case, live merchant exposure under deferral; AR4+ paper is a collar with an any-hour carve-out whose floor has already traded below realized market value for a full year. All of it sits on a market whose negative-hour count has grown monotonically outside crisis years and whose wind fleet mechanically over-delivers into the worst hours. Three series from this paper transfer directly into a lender's or rating analyst's toolkit: the capture-ratio table (Table 2) as the merchant-revenue haircut path; the negative-hour and exposure tables (Table 3, Table A3) as the frequency-and-severity inputs for carve-out and curtailment modelling; and the realized gap panel (Table A2) as the observed moneyness of each vintage's contract. All three update daily with the underlying open data.

## 8. Limitations and further work

**Limitations.** (1) Capture ratios are computed on the CfD fleet; extending them to merchant/RO/FiT capacity (Section 7.2) assumes similar generation profiles — plausible for co-located technologies but untested here. (2) The capture-decline *trend* is correlational; only the intensity-ratio channel (Section 6.2) is mechanical, and the 2022 observation is a volatility artefact that we exclude from trend statements. (3) REPD covers sites ≥150 kW; its totals are not national capacity. (4) Baseload "market revenue" is valued at the BMRP settlement convention, not achieved bilateral prices. (5) Day-ahead and intraday negative-hour counts differ by construction (the IMRP volume-weights across GB auctions); comparisons with exchange-specific published counts should expect level differences [46]. (6) Solar capture ratios before 2025 rest on five AR1 units and are noisy. (7) 2016 and 2026 are partial years throughout; 2026 statements are explicitly to mid-July. (8) Awarded-strike comparisons across AR6/AR7 must respect the price-base change (2012 vs 2024 prices); our realized-gap analysis is immune because it uses indexed nominal strikes from settlement.

**Further work: from fleet to SPV.** The natural next stage — deliberately not attempted here, and the reason none of Section 7's mechanisms is presented as a computed credit metric — is to match the 612 CfD register counterparties and REPD operators to Companies House numbers (join keys: the register's `Name_of_CFD_Unit` and REPD's `Operator (or Applicant)` fields, fuzzy-matched by name and address; the register's naming conventions, visible in Table A4, suggest most CfD units map to dedicated single-asset companies). Attaching filed accounts, charges and insolvency events to each project SPV would allow the mechanisms of Section 7 to be tested as credit outcomes: do AR4+ SPVs carry lower leverage or higher pricing than observationally similar AR1 SPVs, as the collar-versus-annuity distinction predicts? Did AR3 SPVs' accounts reflect merchant windfalls during deferral, and do their charge documents anticipate activation? Do RO-era SPVs' impairments and going-concern language track the capture-ratio decline year by year? The revenue-risk series constructed here — capture ratios, negative-hour counts, exposure shares, vintage-level realized gaps — become the right-hand-side variables of that analysis. UK project SPVs file public accounts, making Britain the one jurisdiction where the full chain — hourly prices → contract cash flows → audited SPV balance sheets → insolvency events — is open data end to end.

## 9. Conclusion

Using the complete open settlement record of the British CfD regime, we documented an 8–12 % capture-price discount for wind by 2024–26 where near-parity prevailed in 2017–18; a rise in negative-price hours on the contractual reference price from zero (2017) to 168 (2025), with wind fleets mechanically over-producing into those hours by a factor of 1.6–2.2; a support scheme whose cash flows reversed sign portfolio-wide in 2022 (−£346 m) and at vintage level again in 2026 (solar, −£9.7 m); realized strike-reference gaps in 2025 spanning +£130.55/MWh (Investment Contracts) to −£2.95/MWh (AR4); and a 2019 auction vintage — 5,454 MW of built or building offshore wind — that has yet to activate a single contract, preferring merchant revenue while the option retains value. Together these facts replace the folk model of the CfD fleet as a uniform subsidised annuity with what the settlement data actually show: a cross-section of vintages ranging from deep in-the-money annuities to at-the-money collars with output-correlated holes, wrapped around a merchant fleet with no floor at all. That cross-section — not the scheme average — is where the credit risk of the energy transition's project debt will be decided, and the open UK data infrastructure makes it fully researchable.

---

## Data and code availability

All data sources are open: the LCCC Data Portal (CfD settlement, register, auction outcomes, IMRP; OGL v3), the Elexon Insights API (MID; Elexon BSC open data licence), and the DESNZ Renewable Energy Planning Database (OGL v3). Raw-data download scripts, SHA-256 manifests, the full cleaning/analysis/figure pipeline (`code/01_download.py` … `04_figures.py`), all analysis tables (`data/processed/analysis/*.csv`), and this manuscript are available in the project repository at `05-paper-workspaces/UK07-renewables-spv-credit/`. Every figure is reproducible with `python code/04_figures.py`; every number in the text traces to a named CSV in the analysis folder.

## Acknowledgements and attributions

This work contains public sector information licensed under the Open Government Licence v3.0. It contains BMRS data © Elexon Limited copyright and database right 2026; the use of Elexon data does not imply endorsement by Elexon of this work. Contains data from the Low Carbon Contracts Company Data Portal and the DESNZ Renewable Energy Planning Database.

## References

1. Sensfuß, F., Ragwitz, M., Genoese, M., 2008. The merit-order effect: A detailed analysis of the price effect of renewable electricity generation on spot market prices in Germany. Energy Policy 36(8), 3086–3094. https://doi.org/10.1016/j.enpol.2008.03.035
2. Hirth, L., 2013. The market value of variable renewables: The effect of solar wind power variability on their relative price. Energy Economics 38, 218–236. https://doi.org/10.1016/j.eneco.2013.02.004
3. López Prol, J., Steininger, K.W., Zilberman, D., 2020. The cannibalization effect of wind and solar in the California wholesale electricity market. Energy Economics 85, 104552. https://doi.org/10.1016/j.eneco.2019.104552
4. Würzburg, K., Labandeira, X., Linares, P., 2013. Renewable generation and electricity prices: Taking stock and new evidence for Germany and Austria. Energy Economics 40(S1), S159–S171. https://doi.org/10.1016/j.eneco.2013.09.011
5. Zipp, A., 2017. The marketability of variable renewable energy in liberalized electricity markets – An empirical analysis. Renewable Energy 113, 1111–1121. https://doi.org/10.1016/j.renene.2017.06.072
6. Clò, S., Cataldi, A., Zoppoli, P., 2015. The merit-order effect in the Italian power market: The impact of solar and wind generation on national wholesale electricity prices. Energy Policy 77, 79–88. https://doi.org/10.1016/j.enpol.2014.11.038
7. Stiewe, C., Xu, A.L., Eicke, A., Hirth, L., 2025. Cross-border cannibalization: Spillover effects of wind and solar energy on interconnected European electricity markets. Energy Economics 143, 108251. https://doi.org/10.1016/j.eneco.2025.108251
8. Nicolosi, M., 2010. Wind power integration and power system flexibility – An empirical analysis of extreme events in Germany under the new negative price regime. Energy Policy 38(11), 7257–7268. https://doi.org/10.1016/j.enpol.2010.08.002
9. Fanone, E., Gamba, A., Prokopczuk, M., 2013. The case of negative day-ahead electricity prices. Energy Economics 35, 22–34. https://doi.org/10.1016/j.eneco.2011.12.006
10. De Vos, K., 2015. Negative wholesale electricity prices in the German, French and Belgian day-ahead, intra-day and real-time markets. The Electricity Journal 28(4), 36–50. https://doi.org/10.1016/j.tej.2015.04.001
11. Steffen, B., 2018. The importance of project finance for renewable energy projects. Energy Economics 69, 280–294. https://doi.org/10.1016/j.eneco.2017.11.006
12. Kleimeier, S., Megginson, W.L., 2000. Are project finance loans different from other syndicated credits? Journal of Applied Corporate Finance 13(1), 75–87. https://doi.org/10.1111/j.1745-6622.2000.tb00043.x
13. Bartolini, N., Romagnoli, S., Santini, A., 2026. Renewing reliability: Valuation and credit risk adjustments for renewable power purchase agreements. arXiv:2607.04781. https://doi.org/10.48550/arXiv.2607.04781
14. McDonald, R., Siegel, D., 1986. The value of waiting to invest. Quarterly Journal of Economics 101(4), 707–727. https://doi.org/10.2307/1884175
15. Joskow, P.L., 2011. Comparing the costs of intermittent and dispatchable electricity generating technologies. American Economic Review 101(3), 238–241. https://doi.org/10.1257/aer.101.3.238
16. Brown, T., Reichenberg, L., 2021. Decreasing market value of variable renewables can be avoided by policy action. Energy Economics 100, 105354. https://doi.org/10.1016/j.eneco.2021.105354
17. Green, R., Vasilakos, N., 2010. Market behaviour with large amounts of intermittent generation. Energy Policy 38(7), 3211–3220. https://doi.org/10.1016/j.enpol.2009.07.038
18. Staffell, I., Pfenninger, S., 2018. The increasing impact of weather on electricity supply and demand. Energy 145, 65–78. https://doi.org/10.1016/j.energy.2017.12.051
19. Schlecht, I., Maurer, C., Hirth, L., 2024. Financial contracts for differences: The problems with conventional CfDs in electricity markets and how forward contracts can help solve them. Energy Policy 186, 113981. https://doi.org/10.1016/j.enpol.2024.113981
20. Veenstra, A., Mulder, M., 2024. Impact of Contracts for Differences for non-carbon electricity generation on efficiency of electricity market. Energy Economics 136, 107674. https://doi.org/10.1016/j.eneco.2024.107674
21. Beiter, P., Guillet, J., Jansen, M., Wilson, E., Kitzing, L., 2024. The enduring role of contracts for difference in risk management and market creation for renewables. Nature Energy 9, 20–26. https://doi.org/10.1038/s41560-023-01401-w
22. Newbery, D., 2016. Missing money and missing markets: Reliability, capacity auctions and interconnectors. Energy Policy 94, 401–410. https://doi.org/10.1016/j.enpol.2015.10.028
23. Grubb, M., Newbery, D., 2018. UK electricity market reform and the energy transition: Emerging lessons. The Energy Journal 39(6), 1–26. https://doi.org/10.5547/01956574.39.6.mgru
24. Onifade, T.T., 2016. Hybrid renewable energy support policy in the power sector: The contracts for difference and capacity market case study. Energy Policy 95, 390–401. https://doi.org/10.1016/j.enpol.2016.05.020
25. Bunn, D., Yusupov, T., 2015. The progressive inefficiency of replacing renewable obligation certificates with contracts-for-differences in the UK electricity market. Energy Policy 82, 298–309. https://doi.org/10.1016/j.enpol.2015.01.002
26. Welisch, M., Poudineh, R., 2020. Auctions for allocation of offshore wind contracts for difference in the UK. Renewable Energy 147, 1266–1274. https://doi.org/10.1016/j.renene.2019.09.085
27. Jansen, M., Staffell, I., Kitzing, L., Quoilin, S., Wiggelinkhuizen, E., Bulder, B., Riepin, I., Müsgens, F., 2020. Offshore wind competitiveness in mature markets without subsidy. Nature Energy 5, 614–622. https://doi.org/10.1038/s41560-020-0661-2
28. Fabra, N., 2023. Reforming European electricity markets: Lessons from the energy crisis. Energy Economics 126, 106963. https://doi.org/10.1016/j.eneco.2023.106963
29. Corielli, F., Gatti, S., Steffanoni, A., 2010. Risk shifting through nonfinancial contracts: Effects on loan spreads and capital structure of project finance deals. Journal of Money, Credit and Banking 42(7), 1295–1320. https://doi.org/10.1111/j.1538-4616.2010.00342.x
30. Byoun, S., Xu, Z., 2014. Contracts, governance, and country risk in project finance: Theory and evidence. Journal of Corporate Finance 26, 124–144. https://doi.org/10.1016/j.jcorpfin.2014.03.003
31. Egli, F., Steffen, B., Schmidt, T.S., 2018. A dynamic analysis of financing conditions for renewable energy technologies. Nature Energy 3, 1084–1092. https://doi.org/10.1038/s41560-018-0277-y
32. Steffen, B., 2020. Estimating the cost of capital for renewable energy projects. Energy Economics 88, 104783. https://doi.org/10.1016/j.eneco.2020.104783
33. Dixit, A.K., Pindyck, R.S., 1994. Investment under Uncertainty. Princeton University Press, Princeton, NJ. ISBN 9780691034102.
34. Boomsma, T.K., Meade, N., Fleten, S.-E., 2012. Renewable energy investments under different support schemes: A real options approach. European Journal of Operational Research 220(1), 225–237. https://doi.org/10.1016/j.ejor.2012.01.017
35. UK Parliament, 2013. Energy Act 2013, c.32. https://www.legislation.gov.uk/ukpga/2013/32/contents
36. Department for Energy Security and Net Zero, 2026. Contracts for Difference Allocation Round 7 results (accessible webpage), 14 January / 10 February 2026. https://www.gov.uk/government/publications/contracts-for-difference-cfd-allocation-round-7-results/contracts-for-difference-allocation-round-7-results-accessible-webpage
37. Department for Business, Energy and Industrial Strategy, 2019. Contracts for Difference (CfD) Allocation Round 3: results, 20 September 2019 (rev. 11 October 2019). https://www.gov.uk/government/publications/contracts-for-difference-cfd-allocation-round-3-results/contracts-for-difference-cfd-allocation-round-3-results
38. Department for Energy Security and Net Zero, 2024. Contracts for Difference Allocation Round 6 results, 3 September 2024. https://assets.publishing.service.gov.uk/media/66d6ad7c6eb664e57141db4b/Contracts_for_Difference_Allocation_Round_6_results.pdf
39. Frontier Economics, n.d. Impact of negative pricing on renewable support (undated; content c. 2020). https://www.frontier-economics.com/uk/en/news-and-insights/articles/article-i7847-impact-of-negative-pricing-on-renewable-support/ (accessed 15 July 2026)
40. Department for Business, Energy and Industrial Strategy, 2020. Contracts for Difference (CfD): proposed amendments to the scheme 2020 — government response, November 2020. https://www.gov.uk/government/consultations/contracts-for-difference-cfd-proposed-amendments-to-the-scheme-2020
41. SSE plc, 2023. Scotland's largest offshore wind farm now fully operational, 17 October 2023. https://www.sse.com/news-and-views/2023/10/scotland-s-largest-offshore-wind-farm-now-fully-operational/
42. Low Carbon Contracts Company, 2026. LCCC Data Portal: Actual CfD Generation and avoided GHG emissions (and companion datasets). https://dp.lowcarboncontracts.uk/dataset/actual-cfd-generation-and-avoided-ghg-emissions
43. The National Archives, 2013. Open Government Licence v3.0. https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/
44. Elexon Limited, 2026. Copyright and licensing of BMRS data. https://www.elexon.co.uk/bsc/data/balancing-mechanism-reporting-agent/copyright-licence-bmrs-data/
45. Department for Energy Security and Net Zero, 2026. Renewable Energy Planning Database: quarterly extract, Q1 2026. https://www.gov.uk/government/publications/renewable-energy-planning-database-monthly-extract
46. Modo Energy, 2024. Negative prices: Why do they happen and why will they continue to grow? 18 September 2024. https://modoenergy.com/research/sep-24-negative-price-explainer-marginal-generators-subsidized-nuclear-rego-ro-cfd-contracts-for-difference
47. Van Steenberghe, M., Ovaere, M., 2025. Market inefficiencies in renewable support policies: Evidence from offshore wind Contracts for Difference in Great Britain. Ghent University Faculty of Economics and Business Administration Working Paper 2025/1124. https://wps-feb.ugent.be/Papers/wp_25_1124.pdf

---

## Appendix

### Table A1: Capacity-weighted awarded strike prices by allocation round (intermittent and floating technologies)

*Values in the price base of the award: 2012 prices for AR1–AR6; **2024 prices for AR7** (DESNZ publishes AR7 in both bases: offshore £91.20 (2024) = £65.45 (2012); Scotland £89.49 (2024) = £64.23 (2012)). Source: `auction_strikes_by_round.csv` (final auction outcomes); price-base note per DESNZ AR7 results.*

| Round | Offshore wind £/MWh (MW) | Onshore wind £/MWh (MW) | Solar PV £/MWh (MW) | Floating offshore £/MWh (MW) |
|---|---|---|---|---|
| AR1 (2015) | 117.77 (1,162) | 82.04 (749) | 65.80 (72) | — |
| AR2 (2017) | 62.14 (3,196) | — | — | — |
| AR3 (2019) | 40.67 (5,466) | — | — | — |
| AR4 (2022) | 37.35 (6,994) | 42.47 (838) | 45.99 (2,209) | 87.30 (32) |
| AR5 (2023) | — | 52.29 (1,481) | 47.00 (1,928) | — |
| AR6 (2024) | 57.39 (4,942) | 50.90 (990) | 50.07 (3,288) | 139.93 (400) |
| AR7 (2026)† | 90.91 (8,245) | 72.24 (1,306) | 65.23 (4,905) | 216.49 (193) |

† 2024 price base.

### Table A2: Realized generation-weighted strike vs capture price by round-year (£/MWh, nominal)

*Gap = indexed strike − realized capture (per-MWh top-up earned; negative = repaid). 2026 partial to mid-July. Source: `realized_strike_vs_reference.csv`. Selected years shown; the CSV carries the full panel.*

| Round | Year | Gen. (GWh) | Indexed strike | Capture price | Gap |
|---|---|---|---|---|---|
| Investment Contract | 2022 | 11,751 | 177.26 | 176.18 | +1.08 |
| Investment Contract | 2025 | 11,816 | 204.38 | 73.83 | +130.55 |
| AR1 | 2022 | 4,140 | 129.98 | 179.58 | −49.60 |
| AR1 | 2025 | 5,600 | 153.44 | 70.97 | +82.47 |
| AR2 | 2022 | 1,235 | 93.30 | 173.11 | −79.81 |
| AR2 | 2025 | 9,498 | 86.60 | 74.92 | +11.68 |
| AR4 | 2025 | 258 | 65.68 | 68.63 | −2.95 |
| AR4 | 2026* | 516 | 66.83 | 85.23 | −18.39 |
| AR5 | 2025 | 5 | 67.34 | 65.74 | +1.60 |
| AR5 | 2026* | 17 | 69.89 | 81.47 | −11.58 |
| AR6 | 2026* | 22 | 74.08 | 80.24 | −6.16 |

### Table A3: Generation exposure to negative-price days, wind fleets (full years 2019–2025)

*Share = % of annual CfD generation on days with ≥1 negative day-ahead hour; intensity ratio = mean daily generation on negative-price days ÷ other days. Source: `negative_exposure.csv`.*

| Year | Offshore share % | Offshore intensity | Onshore share % | Onshore intensity |
|---|---|---|---|---|
| 2019 | 0.5 | 1.88 | 0.6 | 2.14 |
| 2020 | 7.4 | 1.63 | 7.3 | 1.61 |
| 2021 | 1.8 | 2.21 | 1.3 | 1.64 |
| 2022 | 3.6 | 1.93 | 3.5 | 1.84 |
| 2023 | 8.2 | 1.71 | 9.3 | 1.98 |
| 2024 | 11.9 | 1.63 | 13.8 | 1.93 |
| 2025 | 10.0 | 1.57 | 12.1 | 1.95 |

### Table A4: AR3 contract register status (July 2026)

*Source: LCCC CfD Contract Portfolio Status register (`contracts.parquet`).*

| Status | Contracts | Capacity (MW) | Composition | Expected start dates |
|---|---|---|---|---|
| Live | 0 | 0 | — | — |
| Pre-Start Date | 15 | 5,454.0 | All offshore wind: Seagreen 1–3, Sofia 1–3, Dogger Bank A/B/C phases | Jul 2026 – Mar 2028 |
| Pre-MDD | 3 | 86.2 | Remote Island Wind: Costa Head (16.3 MW), Hesta Head (20.4 MW), Druim Leathann (49.5 MW) | Jun 2028 – Oct 2030 |
| Terminated | 4 | 234.6 | Forthwind (12 MW, offshore), Muaitheabhal (189 MW, RIW), two ACT units | — |

### Table A5: REPD operational fleet context (Q1 2026, larger sites only, GB+NI)

*REPD covers sites ≥150 kW; totals are not national capacity (sub-150 kW rooftop solar in particular is excluded). Source: `repd_operational_fleet.csv`.*

| Technology | Sites | Capacity (MW) |
|---|---|---|
| Onshore wind | 778 | 15,271 |
| Offshore wind | 48 | 15,129 |
| Solar PV | 1,393 | 10,918 |
| Battery storage | 171 | 4,755 |

### Note A6: Methodological footnotes

(a) The 2026 partial-year capture ratios pair generation through 5 July with a baseline through 13 July; aligning the windows moves the 2026 baseline from £92.95 to £92.55/MWh and the ratios by <0.005. (b) Zero-volume Elexon MID publications are excluded before volume-weighting. (c) The contract register comprises 612 entries: 27 AR1, 16 AR2, 22 AR3, 99 AR4, 92 AR5, 130 AR6, 211 AR7, 14 Investment Contracts and 1 bespoke contract. (d) Onshore wind's 2018 capture ratio (1.06) rests on 43.5 GWh from the fleet's first units and, like early solar, should be read as small-fleet noise.
