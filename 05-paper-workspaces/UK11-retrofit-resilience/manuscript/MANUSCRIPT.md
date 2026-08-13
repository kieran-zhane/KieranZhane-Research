# Retrofitting the Metric: Energy-Efficiency Subsidies and the Reflexivity of England's Fuel-Poverty Indicator
Target journal: Ecological Economics (ladder: Energy Policy, Energy Economics)

## Abstract

A poverty indicator that conditions on the attribute a subsidy upgrades improves by construction, and whether deprivation fell becomes unanswerable from the indicator. We name this metric-embedded treatment and quantify it for England's Low Income Low Energy Efficiency (LILEE) indicator, which counts a household fuel-poor only below Band C, and the Energy Company Obligation (ECO), which raises it. We assemble an open panel of 296 English local authorities (2017 to 2025) linking 3.64 million ECO measures to official fuel poverty and possession claims; delivery is strongly targeted ($r = 0.70$). A within-authority estimate of −1.76 pp per 100 measures per 1,000 households halves under region-by-year fixed effects and, at our headline specification, is +0.08 pp (95% CI [−0.30, +0.45]). That interval bounds one cell, not the family: across the 72 admissible clean-controls cells our own code enumerates, the coefficient runs from −1.38 pp (p = 0.003, contemporaneous cumulative stock, 2021 to 2024, household-weighted) to +1.08 pp, and the deepest effect an admissible interval admits is 2.29 pp. We therefore withdraw the claim that it lies clear of the 0.87 pp reclassification floor: this design cannot bound the metric effect. That inability is the finding: the arithmetic that would separate welfare improvement from definitional reclassification rests on shares published at no geography. Hardship cannot adjudicate either: detection needs treated claims to fall 49 to 245% of baseline. The bill-recovered levy is regressive under both assumptions. The indicator cannot validate the policy it scores, a configuration European buildings policy is now assembling.

Visual abstract: `manuscript/visual_abstract.png`

## Highlights

- Efficiency-conditioned poverty metrics improve by construction when retrofits land
- ECO delivery is strongly targeted at deprived areas ($r = 0.70$ with deprivation)
- The panel estimate spans −1.38 to +1.08 pp across 72 admissible specifications
- The design cannot bound the metric effect against the reclassification floor
- Detecting a hardship effect would need treated claims to fall 49 to 245% of baseline

JEL codes: C23, D63, I32, I38, Q48

Keywords: fuel poverty; energy poverty; metric-embedded treatment; indicator reflexivity; Goodhart's law; measurement reactivity; Energy Company Obligation

## 1. Introduction

Consider a poverty indicator that classifies a household as deprived only if some physical attribute of its dwelling falls below a threshold, and a subsidy programme whose explicit purpose is to move dwellings across that threshold. The programme will improve the indicator. It will do so whether or not any household is better off, because the improvement is an arithmetic consequence of the definition rather than an empirical finding about welfare. We call this configuration metric-embedded treatment: the policy instrument acts directly on a constitutive term of the measure used to score it. Where it holds, the indicator cannot serve as evidence for the policy, because the two are not independent. This is the reflexivity Goodhart and Campbell describe [1,2,3], arriving through honest arithmetic rather than through gaming: nobody need manipulate anything for the measure to stop measuring.

England instantiates this configuration exactly. Since the 2021 fuel-poverty strategy the official indicator has been Low Income Low Energy Efficiency (LILEE): a household is fuel-poor if and only if its dwelling's fuel-poverty energy-efficiency rating is below Band C and its residual income, net of housing and modelled energy costs, falls below the poverty line [4,5]. The statutory target is denominated in the same terms, requiring as many fuel-poor homes as reasonably practicable to reach Band C by 2030 [6]. The principal delivery instrument, the Energy Company Obligation (ECO), is a supplier obligation that has installed 3,641,293 measures across England since 2013 and whose current phase requires precisely that dwellings in bands D to G be upgraded [7,8]. Instrument and indicator meet on the same threshold.

This paper asks what can be learned about such a programme from the indicator that embeds it, and answers: less than the indicator's use in policy presupposes. We assemble a new open-data panel of 296 English lower-tier local authorities over 2017 to 2025. Treatment is cumulative ECO delivery by authority, recovered by differencing eight annual editions of the delivery statistics, which to our knowledge is the first construction of local annual ECO flows from published cumulative snapshots. Outcomes are the official LILEE rate (data years 2019 to 2024) and mortgage and landlord possession claims. Deprivation and baseline fuel poverty measure targeting.

The contribution is three-fold.

Conceptually, we name and formalise metric-embedded treatment and show it is a structural property of efficiency-conditioned energy-poverty indicators rather than a quirk of one English statistic. Section 7.3 traces the same configuration through the instruments now obliging European member states to define, measure, and act on energy poverty while scoring progress against efficiency bands [9,10,11].

Empirically, we demonstrate rather than assert one claim the evaluation literature usually treats as a caveat, and we withdraw a second that we ourselves asserted in an earlier draft. The claim we demonstrate is that a within-authority evaluation of a programme targeted on the outcome does not separate local delivery from the outcome's own construction. Delivery correlates 0.70 with deprivation, and this selection dominates every cross-authority comparison: a raw long-difference gradient of −0.523 pp per 10 measures per 1,000 households collapses to −0.060 under two baseline controls, and a within-authority panel estimate of −1.759 pp per 100 measures per 1,000 households halves under region-by-year fixed effects (−0.920). At the specification we designate the headline, region-by-year fixed effects and deprivation-by-year, both fixed before delivery began, it is +0.075 (p = 0.694, 95% confidence interval [−0.300, +0.451]).

The claim we withdraw is that this interval bounds anything beyond its own cell. Section 6.2 enumerates, from the analysis code itself, the 252-cell product of the control sets, treatment definitions, estimation windows and weightings that code varies, and evaluates the coefficient at every one. Over the 72 cells that satisfy the paper's own definition of clean controls the coefficient runs from −1.3814 (se 0.4658, p = 0.0033, at deprivation-and-region controls, contemporaneous cumulative stock, 2021 to 2024, household-weighted) to +1.0807 (deprivation, region and household controls, lagged cumulative stock, 2019 to 2022, household-weighted), and the deepest effect any admissible interval admits is 2.2944 pp at the first of those cells. Over the wider 252-cell space the coefficient runs from −4.9987 (household controls only, contemporaneous cumulative stock, 2021 to 2024, household-weighted) to +2.7123 (deprivation controls only, lagged cumulative stock, 2019 to 2022, household-weighted). An earlier draft of this paper reported the published cell's lower limit of 0.300 pp as a bound on the metric effect, and used it to exclude the 0.87 pp floor of the reclassification band. That exclusion does not survive the family and is withdrawn. What replaces it is not a smaller effect or a vaguer null but the honest statement that this design cannot bound the metric effect at all: the accounting band that pure definitional reclassification would produce, which we calibrate at 0.87 to 3.88 pp per 100 measures per 1,000 households from published delivery totals, a labelled analogue for the band-crossing share, and a pre-treatment fuel-poverty share published at no geography, lies inside the range the specification family admits rather than outside it.

Methodologically, we show that the hardship question cannot be settled with open data at this resolution, and we show it with arithmetic rather than a shrug. Detecting an area-level effect on landlord possession claims would require treated households' claim rates to fall by between 49 and 245 percent of plausible baselines, implausible at every point in the range. The null is uninformative, and we report it as such.

What survives is a different finding from the evaluation we set out to conduct, and a narrower one than our earlier draft claimed. England's principal retrofit subsidy is progressively targeted; the indicator by which its success is judged yields a coefficient whose sign, magnitude and significance depend on choices the analyst makes rather than on the data, so it cannot be made to answer whether delivery moved it; the accounting band that would separate a genuine effect from mechanical reclassification is calibrated on shares the state publishes at no geography, and lies inside rather than outside what the specification family admits; and the material question, whether households are less deprived, is not answerable from the statistics the state publishes at all. The indicator is structurally incapable of validating the policy it scores. As the Warm Homes Plan commits £15 billion to upgrade up to five million homes and to lift up to a million families out of fuel poverty by 2030 [12], denominated in LILEE, that conclusion is not a technicality.

We are explicit about what this paper does not show. It does not show that ECO fails to reduce fuel poverty, and no result here licenses that reading. It shows that the official statistics cannot distinguish success from reclassification, which is a claim about the measurement system rather than about the programme. Section 2 positions the argument, Section 3 describes the policy setting, Section 4 the data sources, their licences and their coverage, Section 5 the designs and the control battery, Section 6 the results, Section 7 the discussion and generalisation, Section 8 the limitations, and Section 9 concludes.

## 2. Literature

### 2.1 Energy-poverty measurement and the reflexivity of indicators

Since Boardman's diagnosis that cold homes arise from the conjunction of low incomes and inefficient dwellings [13], British policy has treated dwelling efficiency as the durable remedy, and the measurement of the problem has been repeatedly re-engineered around that view, most consequentially by the Hills Review [14]. A substantial literature establishes that who counts as fuel-poor depends heavily on the definition chosen. Moore shows that reasonable definitional variants produce materially different headcounts and profiles [15]; Thomson et al. and Bouzarovski and Petrova argue that no single indicator captures a deprivation that is multidimensional and dynamic [16,17]; Robinson et al. demonstrate that different indicators generate different geographies of English fuel poverty, which matters directly for spatially targeted delivery [18]; and Deller et al. show that official indicators overlap weakly with each other and with households' own reports of being unable to afford energy [19]. Middlemiss's critique of the Low Income High Costs redefinition, that the change in measurement reframed the problem and prioritised efficiency measures as the appropriate solution, is the closest academic antecedent of our argument [20].

The hardship itself is well documented and is not primarily financial-legal. Cold homes damage physical and mental health [21]; energy insecurity is a material and social condition rather than an accounting category [22]; poor households trade heating against food under cold shocks [23,24]. The capabilities strand supplies the reason an efficiency-defined administrative indicator and experienced deprivation can decouple: energy matters as an input to capabilities and to the achievement of necessary functionings, not as an EPC band [25], and the lived experience of energy vulnerability is structured by tenure, health, and the flexibility of household budgets, none of which a band threshold registers [26]. The energy-justice framing makes the same point normatively [27]. This literature is why we treat the metric and the deprivation as distinct objects throughout, and why we regard the state's inability to distinguish them as a substantive failure rather than a technical one.

What changed after 2019 is that the indicator became reflexive to the instrument. Under Low Income High Costs, retrofits affected the indicator through modelled costs; under LILEE a dwelling crossing Band C removes its household from the count outright [4]. The intervention's intermediate output entered the outcome's definition. That the resulting circularity is uncomfortable has been noticed in UK policy commentary and grey literature since the metric change, including in the Committee on Fuel Poverty's annual reporting on progress against the Band C target [28]; we do not claim the observation as ours. What has not been done, and what we do, is quantify it against a national delivery panel and show what it does to the estimates a conventional evaluation would report. The sociology of quantification supplies the general frame: measures reshape what they measure and the conduct organised around them, and indicators acquire authority precisely by appearing to stand outside the activity they assess [29,30].

### 2.2 Evaluating retrofit programmes

The programme-evaluation literature on subsidised residential retrofit is dominated by energy-use outcomes. The benchmark experimental study, of the Michigan Weatherization Assistance Program, found realised energy savings well below engineering projections [31], one instance of the broader energy-efficiency gap debate about ex-ante versus ex-post returns [32]. Part of the shortfall may be behavioural, though Fowlie et al. find no temperature rebound in their own sample [31]. Where it does occur, part of the efficiency improvement is taken as warmer homes rather than lower bills, the direct rebound effect, which Sorrell et al. put at generally below 30% for OECD household energy services [33]. Something of the kind is documented in English retrofit programmes directly, where insulation cut space-heating fuel consumption by 10 to 17% but a new, theoretically more efficient gas central-heating system produced no significant consumption reduction once higher internal temperatures were accounted for [34]. UK-specific ex-post evaluations at area level find positive but heterogeneous energy savings, and not uniformly smaller than predicted: Webber et al. find the Kirklees Warm Zone scheme outperformed its predictions, with smaller performance gaps and rebound than commonly assumed, and savings that tracked predictions in lower-income areas while exceeding them in middle- and higher-income ones [35]; Adan and Fuerst find cavity-wall insulation cut annual gas consumption by 10.5% and measure bundles by up to 13.3% [36]. Assessments of English fuel-poverty programmes are correspondingly mixed: Sovacool's evaluation of Warm Front credits it with reducing fuel poverty and delivering large per-household gains while drawing lessons on eligibility and targeting [37], whereas Rosenow and Eyre's post mortem of the Green Deal documents outright policy failure and the instability of British retrofit design [38].

For fuel-poor households comfort-taking is arguably the intended welfare gain rather than a leakage, which is one reason the financial margins we can observe are a poor test of whether the policy worked. What this literature rarely evaluates is the official poverty classification as the outcome. Yet in England the classification is the statutory objective [6], budget allocations and political claims are scored against it, and since 2019 it is definitionally coupled to the instrument. Government-commissioned ECO evaluations and the Committee on Fuel Poverty's annual reports track delivery and progress against LILEE [28], but to our knowledge none estimates a local-authority dose-response, and none confronts the reflexivity that makes such an estimate hard to interpret.

### 2.3 Dwelling efficiency and household finance

A newer strand connects dwelling energy efficiency to household financial outcomes. Guin et al. show, in UK mortgage micro-data, that loans against energy-efficient properties are less frequently in arrears, robust to income and loan-to-value controls [39]; Kaza et al. find substantially lower default odds for efficient homes in the United States [40]; Billio et al. replicate the association for the Netherlands [41]; and An and Pivo find similar patterns for certified commercial buildings [42]. All are careful to note the evidence is correlational: efficient-dwelling occupants may differ unobservably. The natural next question, whether subsidised retrofit causally improves household financial resilience, has to our knowledge no answer in this literature, which measures either energy use or correlational finance but not retrofit-caused financial outcomes. Our possessions design is a first attempt at the question and, as Section 6.5 shows, it fails on power rather than answering it. The nearer margins where retrofit savings would first appear, energy arrears and prepayment self-disconnection, are published by Ofgem at supplier and national level but not by local authority [43], so they cannot enter this design; we note them as the obvious target for future work rather than pretend possession claims exhaust the space.

### 2.4 Econometrics of staggered, cumulative treatments

Our setting, with continuous treatment intensity, an accumulating stock, and staggered timing, is where two-way fixed-effects estimates are hardest to interpret: under heterogeneous or dynamic effects the estimator aggregates many two-by-two comparisons [44], some with negative weights [45], and continuous-dose designs require stronger assumptions still [46]. The standard remedy is a group-time design with never-treated controls [47]. We implement both, and Section 6.3 reports what is usually left unexamined: the two estimators, in this application, do not weight the same authorities, so their agreement was never evidence of anything. On pre-trends we follow Roth's warning that passing a pre-test is weak evidence when the test is underpowered [48], and we report the power of ours rather than its p-value alone; Rambachan and Roth's sensitivity framework is the natural next step for designs that survive that scrutiny [49], which ours does not.

## 3. Policy setting

The Energy Company Obligation requires large GB energy suppliers to fund efficiency measures in homes, with costs recovered through energy bills. It is the latest in a line of supplier obligations that have carried British energy-efficiency policy since the 1990s [7] and has run in phases since January 2013. Two phases dominate our window. ECO3 (December 2018 to March 2022) was dedicated entirely to the Affordable Warmth obligation: measures had to benefit low-income, fuel-poor, or vulnerable households, identified mainly through receipt of means-tested benefits [50]. ECO4 (April 2022 to March 2026, roughly £1 billion per year) tightened targeting: eligible homes must be in EPC bands D to G, eligibility runs through means-tested benefits with up to 50% of the obligation deliverable through local-authority flexible-eligibility referrals, and a whole-house minimum-improvement requirement obliges deep rather than single-measure retrofits [8,51]. The Great British Insulation Scheme (April 2023 to 31 March 2026) runs alongside ECO4 as a mainly single-measure insulation scheme [52]; it is not part of our treatment variable, which counts ECO measures only. The Green Homes Grant voucher scheme (September 2020 to March 2021) delivered 49,355 measures across English local authorities before closing far below plan [53]; it enters only as a static cross-sectional total.

The indicator is LILEE: a household is fuel-poor if its dwelling's fuel-poverty energy-efficiency rating is below Band C and its residual income, after housing costs and modelled energy needs, falls below the poverty line [4,5]. Both the indicator and the statutory 2030 target [6] are therefore defined on the same dwelling attribute that ECO4 requires suppliers to upgrade. This is the coupling the paper is about, and it operates at the level of the household definition and hence of the national and regional totals.

The sub-regional statistics we use as the outcome are model-based small-area estimates, and their construction determines what our estimates can mean. The small-area model predicts household fuel-poverty status from six static attributes (tenure, dwelling age, household composition, Mosaic classification by postcode, dwelling type, and region), and the resulting authority-level totals are constrained to published regional totals and periodically re-estimated [54]. We machine-read the methodology documents for all six editions spanning the panel (data years 2019 to 2024, published 2021 to 2026): the predictor set is a set of static dwelling, household, and area attributes in every edition, contains no efficiency-linked term in any edition, and every edition states the regional-constraint step. None of those predictors is altered by a retrofit: a dwelling pushed across Band C does not change its age, its type, or its tenure. Local delivery therefore has no direct pathway into its own authority's published rate. It can reach that number only diffusely: by contributing, along with everything else, to the region's total, which the model then allocates across authorities in proportion to their static attribute profiles; and through periodic re-estimation shifting the coefficients on attributes that high-delivery authorities happen to have in abundance. The producer changes the predictor set between editions and warns that year-on-year movements are not reliably comparable, which reinforces rather than qualifies the argument. Section 5.1 develops the consequence and Section 6.2 tests it.

ECO4 and the Great British Insulation Scheme end in March 2026. Their successor, the Warm Homes Plan (published 21 January 2026), commits £15 billion to upgrade up to five million homes by 2030 and to lift up to a million families out of fuel poverty [12]. That second target is denominated in LILEE.

## 4. Data

Table 1 summarises sources, licences, and coverage. All data are open; the full download manifest (URLs, dates, SHA-256 checksums) is in `data/raw/MANIFEST.md`, and the panel is rebuilt end-to-end by the scripts in `code/`. An independent audit reproduced every processed file and figure byte-identically and re-verified the external anchors against freshly downloaded gov.uk files (`audit/AUDIT.md`); an independent referee subsequently re-ran the analysis and regenerated its outputs byte-identically.

Table 1. Data sources, provenance, and coverage after cleaning.

| Dataset | Source (licence) | Coverage after cleaning |
|---|---|---|
| ECO measures by LA (cumulative, per edition) | DESNZ Household Energy Efficiency detailed reports, 8 annual editions 2018 to 2025 [55] (OGL v3.0) | 296 England LADs (April-2023 boundaries) × 8 year-ends (Dec 2018 to Dec 2025); 2,368 rows |
| ECO annual delivery flows | First differences of the above | 296 LADs × 7 years (2019 to 2025); 2,072 rows; 1 negative cell (0.05%) floored at 0 |
| Sub-regional fuel poverty | DESNZ editions 2019 to 2026 (data years 2017 to 2024) [54,56] (OGL v3.0) | 296 LADs × 8 data years; 2,368 rows; LIHC metric 2017 to 2018, LILEE 2019 to 2024, tagged and never spliced |
| Possession claims by LA | MoJ Mortgage and Landlord Possession statistics, Q1 2026 CSV bundle [57] (OGL v3.0) | 2,657 of 2,664 LA-years 2017 to 2025 (Isles of Scilly mostly absent; Melton 2020 and City of London 2023 missing on the mortgage side) |
| Deprivation | MHCLG English IMD 2019, File 10 LA summaries [58] (OGL v3.0) | 296 LADs (average score) |
| Households denominator | ONS Census 2021 table TS041 via Nomis [59] (OGL v3.0) | 296 England LADs |
| Tenure shares | ONS Census 2021 table TS054 via Nomis [60] (OGL v3.0) | 296 England LADs; private and social rented share, tenure control |
| ECO scheme costs | DESNZ HEE detailed reports, table 5.1 (supplier-reported delivery and administrative costs) [55] (OGL v3.0) | GB totals by installation year 2013 to 2025 |
| Household expenditure by income decile | ONS Family Spending workbook 1, FYE 2025, table 3.1 [61] (OGL v3.0) | UK disposable-income deciles; levy incidence |
| Green Homes Grant vouchers | DESNZ final voucher release, Oct 2022, table 2.3 [62] (OGL v3.0) | 49,355 measures across England LADs (static) |
| Merged analysis panel | `data/processed/analysis_panel.csv` | 2,664 rows = 296 LADs × 9 years (2017 to 2025) |

Treatment: edition-differenced ECO delivery. DESNZ publishes ECO delivery by local authority only as cumulative counts of measures installed since January 2013, one snapshot per annual detailed-report edition. We recover annual delivery flows as first differences of successive editions' cumulative counts, giving year-end-to-year-end flows for 2019 to 2025. The method has a known cost: publication revisions land in the year they are published rather than the year the measure was installed, and scheme-phase boundaries (ECO3 ends March 2022; ECO4 starts April 2022) misalign with calendar-year flows by one quarter, which attenuates rather than manufactures any phase contrast. Revisions are almost nonexistent: exactly one of 2,072 authority-year cells is negative (Oxford 2019, −2 measures; 0.05% of cells), which we floor at zero. Two external anchors validate the construction exactly: our 296-authority sum of cumulative measures to December 2025 equals the published England row of the March-2026 edition (3,641,293), and the England annual flows recovered by differencing are 179,127 (2019; 179,129 after flooring the single negative cell), 278,988 (2020), 345,522 (2021), 124,053 (2022), 216,819 (2023), 277,149 (2024), and 206,946 (2025) (Appendix Table A1). Only the flows are recovered by differencing; the cumulative total is read directly from the published edition. Intensities are expressed per 1,000 Census-2021 households, held fixed across years so that intensity variation reflects measure counts rather than denominator drift.

Outcome 1: the official fuel-poverty rate. The sub-regional statistics provide authority-level counts of households and fuel-poor households per data year. Data years 2017 to 2018 use the LIHC metric and 2019 to 2024 use LILEE; the two are tagged and never spliced, and all regressions use LILEE years only (2019 to 2024, a balanced $296 \times 6$ panel). Rates are recomputed from summed counts after boundary harmonisation. Our aggregated England rate for 2024 reproduces the published national figure exactly (2,472,012 / 24,845,794 = 9.95%).

Outcome 2: possession claims. From the MoJ quarterly authority-level file (528,532 raw rows, 2003 to 2026Q1) we sum court claims by claimant type to authority-year: mortgage claims, and landlord claims. We decompose landlord claims into arrears-driven (private plus social) and accelerated (section 21, predominantly no-fault) proceedings, because pooling them mixes a financial-distress margin with one that is not arrears-driven. Coverage is 2,657 of 2,664 authority-years.

Boundary harmonisation. English local government was reorganised repeatedly across our window. Every source is mapped to April-2023 lower-tier boundaries (n = 296) with an explicit predecessor-to-successor code map (Appendix Table A4): counts are summed and rates recomputed; IMD average scores for merged authorities are unweighted means of predecessors. The audit hand-checked the harmonisation cell-by-cell for Birmingham, Rutland, and the seven-district North Yorkshire aggregation against the raw workbooks, and verified that predecessor and successor codes never co-occur within any annual snapshot.

Attribution. This work contains public sector information licensed under the Open Government Licence v3.0 (DESNZ Household Energy Efficiency statistics; DESNZ sub-regional fuel poverty statistics; MoJ Mortgage and Landlord Possession statistics; MHCLG English Indices of Deprivation 2019; DESNZ Green Homes Grant voucher statistics). Census TS041: Source: Office for National Statistics licensed under the Open Government Licence v.3.0.

## 5. Methods

### 5.1 What the indicator can register

The design is ecological: all quantities are local-authority aggregates, and area-level associations need not hold at household level [63]. Two features of the data-generating process govern what any estimate here can mean, and we state them before any specification.

First, the definitional coupling. A household leaves the LILEE count when its dwelling crosses Band C, whatever happens to its budget [4]. This operates at the level of the household definition and therefore aggregates into the national and regional totals. Every fuel-poverty coefficient in this paper is an effect on the official metric, not on hardship, and we do not interpret one as the other.

Second, the transmission channel. As Section 3 set out, the published authority-level rate is a prediction from static attributes constrained to regional totals [54]. Local delivery cannot reach its own authority's published rate directly. It can do so only through (a) the regional total, which does embed measured efficiency improvement and which the model allocates across authorities by their static attribute profiles, and (b) periodic re-estimation, which shifts the coefficients on attributes that high-delivery authorities possess in abundance. Both channels are shared across authorities with similar profiles regardless of whether they received measures. A within-authority estimate of delivery on the published rate therefore does not identify measures arriving in this authority's dwellings; it identifies the covariance between an authority's delivery and its region-and-attribute profile, which the official model uses to allocate a partly definitional national decline. This is testable. Region-by-year fixed effects absorb channel (a) entirely. Baseline-attribute-by-year interactions absorb channel (b) to the extent that deprivation and baseline fuel poverty proxy the model's attribute profile. Section 6.2 runs both. We report this as a decomposition of the measurement channel rather than as a robustness check, because the answer determines what the coefficients are.

### 5.2 Designs and the control battery

The baseline is two-way fixed effects. For authority $i$ in LILEE data year $t$ (2019 to 2024):

$$fp_{it} = \beta \cdot \mathrm{ECOstock}_{i,t-1} + \alpha_{i} + \gamma_{t} + \varepsilon_{it} \qquad (1)$$

where $fp_{it}$ is the official fuel-poverty rate in percentage points, $\mathrm{ECOstock}_{i,t-1}$ is cumulative ECO measures per 1,000 households at the December preceding data year $t$ (scaled per 100 measures per 1,000 households), $\alpha_i$ and $\gamma_t$ are authority and year fixed effects, and standard errors are cluster-robust by authority (296 clusters). Year effects are national and absorb no regional differential.

The control battery adds, cumulatively and separately, terms for the two transmission channels Section 5.1 identifies, the regional total and the periodic re-estimation of the small-area model:

$$fp_{it} = \beta \cdot \mathrm{ECOstock}_{i,t-1} + \alpha_{i} + \gamma_{t} + \delta_{r(i)t} + \theta_{t} \mathrm{IMD}_{i} + \lambda_{t} fp_{i,2019} + \varepsilon_{it} \qquad (2)$$

where $\delta_{r(i)t}$ are region-by-year fixed effects (9 regions by 6 years) and $\theta_{t}$, $\lambda_{t}$ are year-specific coefficients on the 2019 IMD score and the 2019 baseline fuel-poverty rate.

Not all of these controls are admissible in the headline specification, and the distinction is the paper's own method applied to itself. The 2019 IMD score is built from 2015 to 2018 income, employment, and education data, and region is fixed by geography: both are pre-determined with respect to ECO delivery, which a boiler cannot move. The 2019 fuel-poverty rate is not pre-determined. ECO has run since 2013, so 55.3% of the cumulative stock to December 2025 (2,012,689 of 3,641,293 measures) predates the 2019 rate, and that rate correlates 0.50 across authorities with cumulative stock to December 2018. If the metric effect we test for exists, the 2019 rate embeds it, and conditioning on it is conditioning on a treatment-affected variable, a bad control by the very standard this paper applies to other people's designs. We therefore designate as the headline the clean-controls specification, region-by-year fixed effects and IMD-by-year with no baseline-fuel-poverty term, and retain equation (2) as a full battery whose baseline-fuel-poverty arm is a treatment-exposed diagnostic rather than a control.

Because authority fixed effects (296) plus region-by-year effects (54) exceed the number of clusters, the conventional cluster covariance is singular; we estimate these specifications with a purpose-written high-dimensional fixed-effects routine (alternating projections with a manual cluster-robust covariance). Absorbed parameters are counted as levels minus connected components of the fixed-effect incidence graph: authority-and-year forms one component (301 absorbed), whereas authority with region-by-year forms nine, one per government-office region, because a region-by-year cell connects only authorities within its own region (341 absorbed, not 349). The routine reproduces the statsmodels baseline to $10^{-6}$ on the coefficient and $10^{-3}$ on the standard error ($b = -1.7587$, $\mathrm{se} = 0.3146$), which we report as a validation, and its clean-controls and full-battery standard errors match an independent full-dummy exact-rank estimation.

The long difference regresses the change in the official rate from 2021 to 2024 on ECO delivery intensity summed over 2022 to 2024 (per 10 measures per 1,000 households), first raw, then adding the 2021 baseline rate and IMD score (N = 296, robust SEs). The comparison of the two coefficients is itself the result.

The group-time design binarises treatment as the onset of a high-delivery episode: an authority is treated from the first LILEE-era year in which its annual ECO flow reaches the pooled 75th percentile (10.26 measures per 1,000 households). Group-time average treatment effects on the treated are estimated against never-treated controls [47]: for onset cohort $g$ at year $t \geq g$, $\mathrm{ATT}(g,t)$ compares outcome changes from base year $g-1$ between cohort $g$ and never-treated authorities; pre-onset placebos use short differences. Inference uses an authority-clustered bootstrap (B = 999, seed 11). Because the binarisation threshold is a tuning choice rather than a feature of the policy, we estimate at the 70th, 75th, and 80th percentiles and report the range. Because the design excludes authorities already high-delivery in 2019, we report balance across never-treated, treated cohorts, and excluded always-treated groups, and we compute each class's share of the TWFE regressor variance, so that the two estimators' populations can be compared rather than assumed equal.

### 5.3 Calibrating the definitional channel

To quantify how much of any estimated metric effect pure reclassification could produce, we calibrate an accounting bound. Its delivery inputs are published; its two share parameters are not, and we say so wherever the bound is used. Per 100 measures per 1,000 households, mechanical LILEE exits in percentage points are

$$\Delta_{\mathrm{mech}} = \frac{h \cdot s \cdot f}{10}, \qquad h = \frac{100}{m} \qquad (3)$$

where $m$ is measures per treated household, $h$ the treated homes per 1,000 households, $s$ the share of treated dwellings crossing to Band C or better, and $f$ the share of treated households LILEE-counted before treatment. We compute $m = 1.722$ directly from published England totals (3,641,293 measures over 2,114,533 households receiving ECO), giving $h = 58.1$ treated homes per 1,000 households, or 5.81% of stock. The ECO band-crossing matrix is not published in any edition, a gap we state rather than paper over: DESNZ publishes pre- and post-install EPC matrices for the Exchequer-funded schemes only. We therefore use the pooled grant-scheme analogue over 109,382 sub-Band-C dwellings ($s = 0.742$) as a clearly labelled analogue, never as an ECO figure, and report a sensitivity grid over $s \in \{0.3, 0.4, 0.5, 0.742\}$ and $f \in \{0.5, 0.7, 0.9\}$, since $f$ is not published at all. Section 6.4 uses this band in its falsifiable direction, testing whether the estimated coefficient can be as large in magnitude as the band's floor, rather than only whether a point estimate falls inside the band.

### 5.4 Power

No null is reported without the effect size the design could have detected. For each outcome we compute the minimum detectable effect at 80% power as $\mathrm{MDE} = 2.8 \times \mathrm{se}$ and translate it through the dilution arithmetic of Section 5.3: since 100 measures per 1,000 households treats 5.81% of stock, an area-level MDE of $M$ requires treated households' rates to fall by $M / 0.0581$. We report that implied fall against the outcome's baseline mean. The same calculation is applied to the pre-trend tests, so that a passed test is reported with its power rather than as evidence.

### 5.5 A rejected instrument, reported as a design lesson

The ECO3-to-ECO4 rule change shifted delivery (median annual intensity fell from 6.41 to 4.93 measures per 1,000 households), and we assessed the wave-to-wave shift as an instrument. It fails on both counts. Relevance is weak: regressing each authority's delivery shift on baseline (2019) fuel poverty and IMD gives a joint model $F$ of 5.9, which is a shifter-relevance diagnostic and not a literal IV first-stage $F$. Exclusion fails decisively: the shift loads on deprivation ($b = -0.287$, p < 0.001, conditional on baseline fuel poverty; baseline fuel poverty $b = +0.186$, p = 0.134), and deprivation directly predicts fuel-poverty dynamics through mean reversion and differential energy-price exposure. No IV estimates are reported as causal (Appendix Table A2). The lesson generalises: eligibility-rule changes in targeted programmes re-target by construction, and re-targeting is exactly what an exclusion restriction cannot absorb.

### 5.6 Testing the collapse, and enumerating the specification family

A coefficient that moves toward zero under controls must be shown not to have moved there by over-control, and we run two checks at the headline cell. First, we residualise the treatment on each specification's full control set and measure the within-authority treatment variance that survives; a battery that had absorbed the identifying variation, rather than outcome noise, would leave little of it and would raise the treatment standard error rather than lower it. Second, we run a semi-synthetic Monte Carlo on the observed delivery paths, which are never simulated. Authority effects, year effects, a baseline-fuel-poverty-loaded convergence term, and the residual standard deviation are calibrated by least squares on the real outcome; a known treatment effect is then imposed and the specification battery re-estimated (200 replications per data-generating process, seed 20260716). Three processes are compared: zero effect with convergence only; a true homogeneous effect of −1.0 per 100 measures per 1,000 households; and a true effect proportional to baseline fuel poverty (mean −1.0), the configuration most collinear with the controls and hence the worst case for a genuine effect surviving the battery. The test asks which process reproduces the movement observed in the real data, from a baseline of −1.76 to the headline cell's +0.075. Because the conventional estimate is −1.759 rather than −1.0, a fourth process imposes that magnitude itself, homogeneously, and is run separately under each of four confounder structures with the nuisance parameters recalibrated by least squares for each (200 replications per structure, seed 0); it is the run that licenses the word conventional in Section 6.2 and is reported there. Both checks are properties of one cell, and neither is evidence about any other.

The third check is the one this paper's earlier drafts lacked, and it governs everything Section 6.2 reports. Robustness explored one dimension at a time from a chosen base cell touches $1 + \sum_d (|D_d| - 1)$ of the $\prod_d |D_d|$ cells the analysis actually spans, so the extremes of that star are not bounds on the family. We therefore derive the family rather than choose it, by parsing the analysis module with Python's `ast` and reading its dimensions and their levels off the code: the control sets its pre-determined rule selects, the treatment columns its own numerical de-duplication test keeps, the estimation windows its window rule enumerates, and its weighting literal. The product of those four dimensions is formed in full, every cell is estimated, and each reported extreme is quoted with the cell that produced it. Where a reported extreme has no cell beside it in what follows, it is because the extreme is a count rather than an estimate. The derivation and its audit trail, including the constructs inspected and dismissed with written reasons, are in the replication materials.

## 6. Results

### 6.1 Targeting is real, and it is the paper's one robust positive finding

Figure 1 shows the distribution of cumulative ECO delivery intensity across the 296 authorities, coloured by IMD quintile. The median authority received 103 measures per 1,000 households; the maximum is Bradford at 602 and the minimum the Isles of Scilly at 0.

![](figures/Figure_1.png)

Figure 1. Cumulative ECO delivery intensity across England local authorities. Ranked distribution of cumulative ECO measures per 1,000 households (January 2013 to December 2025) for 296 local authority districts (April-2023 boundaries), coloured by English IMD 2019 quintile. Median 103; maximum Bradford, 602; minimum Isles of Scilly, 0. The most-deprived quintile dominates the upper tail, which is ECO targeting by design.

Table 2 quantifies the targeting on the cross-section of cumulative delivery to December 2021. Intensity correlates $r = 0.697$ with the IMD 2019 average score and $r = 0.508$ with the baseline (2019, LILEE) rate; mean intensity rises monotonically across deprivation quintiles from 57.0 to 198.9 measures per 1,000 households, a 3.5-fold gradient. This is a genuine achievement of the obligation mechanism and it is the finding in this paper that survives every subsequent test, because it is descriptive and requires no counterfactual. Two caveats bound it. It licenses claims about areas, not households [63]; the household-level evidence for progressivity is the eligibility rule itself, which runs through means-tested benefits [8,50]. And it is one side of a distributional ledger whose other side, the levy that funds the programme, we take up in Section 6.6.

Table 2. ECO delivery is targeted at deprived areas. Cross-section of 296 authorities, cumulative ECO measures per 1,000 households to December 2021.

| Quantity | Value |
|---|---|
| Pearson $r$, IMD 2019 average score | 0.697 |
| Pearson $r$, baseline fuel-poverty rate (2019, LILEE) | 0.508 |
| Mean intensity, IMD quintile Q1 (least deprived) | 57.0 |
| Q2 | 76.5 |
| Q3 | 88.4 |
| Q4 | 119.0 |
| Q5 (most deprived) | 198.9 |
| Q5/Q1 ratio | 3.5 |

### 6.2 Naive evaluation recovers targeting, and the estimate does not survive its own specification family

This is the paper's central empirical demonstration, and we make it twice: once in the cross-section, where it is familiar, and once in the panel, where it is not.

In the cross-section, regressing the 2021-to-2024 change in the official rate on ECO4-era delivery intensity gives −0.523 pp per 10 measures per 1,000 households (robust se 0.082, p < 0.001, $R^2 = 0.378$, N = 296). Adding only the 2021 baseline rate and the IMD score collapses the coefficient by nearly an order of magnitude to −0.060 (se 0.033, p = 0.067, $R^2 = 0.867$). Figure 2 shows the same collapse graphically.

![](figures/Figure_2.png)

Figure 2. Retrofit intensity and subsequent change in the official fuel-poverty metric. Binned scatter (20 equal-count bins) of ECO measures per 1,000 households delivered 2022 to 2024 against the change in LILEE fuel-poverty rate 2021 to 2024, across 296 local authorities. Panel (a), raw: slope −0.052 pp per measure per 1,000 households (robust se 0.008), equivalently −0.523 per 10 measures as in Table 3. Panel (b), residualised on the 2021 fuel-poverty rate and IMD 2019 score: slope −0.006 (robust se 0.003). Fitted lines are estimated on unbinned authority-level data.

Table 3. Long difference over the ECO4 era: change in official fuel-poverty rate 2021 to 2024 on delivery intensity (N = 296; robust SEs in parentheses).

| | (1) Raw | (2) Plus baseline controls |
|---|---|---|
| ECO4-era intensity (per 10 measures/1,000 hh) | −0.523 (0.082) | −0.060 (0.033) |
| Baseline fuel-poverty rate 2021 | | yes |
| IMD 2019 average score | | yes |
| p | < 0.001 | 0.067 |
| $R^2$ | 0.378 | 0.867 |

The panel result is the new one. Table 4 and Figures 4 and 5 report specification (1) and the terms of (2). The conventional within-authority estimate is −1.759 pp per 100 measures per 1,000 households (se 0.315, p < 0.001, N = 1,776). Adding region-by-year fixed effects halves it to −0.920 (se 0.222, p < 0.001), retaining 52.3% of the baseline: absorbing the regional-total channel alone removes half the estimate. Adding the pre-determined deprivation control removes the rest. On the clean-controls specification, region-by-year fixed effects and IMD-by-year with no treatment-exposed term, the estimate is +0.075 (se 0.191, p = 0.694, 95% confidence interval [−0.300, +0.451]). The full battery, which adds the baseline-fuel-poverty diagnostic, returns +0.175 (se 0.173, p = 0.312). The headline is the clean-controls specification, because it conditions only on variables fixed before delivery began; the baseline-fuel-poverty-by-year row is reported as a treatment-exposed diagnostic, not as a control, for the reason Section 5.2 gives. IMD-by-year alone, added to the baseline, is already sufficient to remove the estimate (+0.106, se 0.325, p = 0.744). Every number in this paragraph is a statement about one cell of a larger specification family, and the rest of this subsection reports the family.

Table 4. The estimated metric effect under the control battery. Outcome: official (LILEE) fuel-poverty rate, pp. England LADs, LILEE data years 2019 to 2024. N = 1,776; 296 clusters; cluster-robust SEs by authority.

| Specification | b (pp per +100 measures/1,000 hh) | se | p |
|---|---|---|---|
| LA + year FE (the conventional estimate) | −1.759 | 0.315 | < 0.001 |
| Plus $\text{region} \times \text{year}$ FE | −0.920 | 0.222 | < 0.001 |
| Plus $\text{IMD 2019} \times \text{year}$ | +0.106 | 0.325 | 0.744 |
| $\text{Baseline (2019) fuel poverty} \times \text{year}$ (treatment-exposed diagnostic) | +0.585 | 0.269 | 0.031 |
| Clean controls ($\text{region} \times \text{year}$ + $\text{IMD} \times \text{year}$): headline cell | +0.075 | 0.191 | 0.694 |
| Full battery (clean controls + baseline fuel poverty $\times$ year) | +0.175 | 0.173 | 0.312 |

Notes: The clean-controls row is the headline; both its controls are pre-determined with respect to ECO delivery. The baseline-fuel-poverty row is a treatment-exposed diagnostic, not a control: 55.3% of the cumulative stock predates the 2019 rate and that rate correlates 0.50 with the 2018 stock, so it embeds any metric effect (Section 5.2). The IMD-by-year and diagnostic rows each add their single stated term to the LA and year FE baseline. Estimated by high-dimensional fixed effects (alternating projections, manual cluster-robust covariance), which reproduces the statsmodels baseline to $10^{-6}$ (coefficient) and $10^{-3}$ (standard error) in row 1 and matches an independent full-dummy exact-rank estimation on the controlled rows. The 95% confidence interval on the clean-controls headline cell is [−0.300, +0.451]. That interval describes this cell and no other; the range the specification family admits is reported below and in Appendix Table A8, and it is much wider.

![](figures/Figure_4.png)

Figure 4. The estimated metric effect does not survive controls for regional and attribute-profile trends. Estimated effect of +100 cumulative ECO measures per 1,000 households on the official (LILEE) fuel-poverty rate, England LADs, LILEE data years 2019 to 2024, under five specifications: LA + year FE (the conventional estimate, −1.76 pp); plus $\text{region} \times \text{year}$ FE (−0.92 pp); plus $\text{IMD 2019} \times \text{year}$ (+0.11 pp, not significant); the baseline fuel poverty $\times$ year row (+0.59 pp), which is a treatment-exposed diagnostic and not a control (Section 5.2); and the full battery (+0.18 pp, not significant). Bars are 95% confidence intervals from authority-clustered standard errors; filled markers are significant at 5%. All five are single cells of the specification family enumerated later in this subsection; Figure 5 plots the clean-controls headline cell and that family against the reclassification band.

The collapse is a result, not an over-controlling artefact, and the two checks of Section 5.6 establish it. First, the identifying variation survives: residualising the treatment on the full battery leaves 56.7% of its within-authority variance, and the treatment standard error falls from 0.315 to 0.173, the opposite of what a specification that had absorbed the identifying variation would show. Second, the battery does not erase true effects of the conventional magnitude. On the observed delivery paths, a true homogeneous effect of −1.0 survives the full battery at −0.98, and a true effect concentrated in high-baseline authorities, the configuration most collinear with the controls, survives at −1.31; only the zero-effect process reproduces the observed collapse, and the observed full-battery coefficient sits 0.9 standard deviations from the zero-effect simulation against more than five from either true-effect simulation. Because −1.0 is not the conventional magnitude, we impose the conventional magnitude itself. A true homogeneous effect of −1.759 survives the full battery at −1.77 under the baseline-fuel-poverty confounder structure and at −1.76 to −1.77 under the other three, none of the four returning a mean anywhere near the observed interval. The claim that the battery would have recovered an effect of the size a conventional evaluation reports is therefore tested at that size, not at a smaller one. The reversal of sign under the baseline-fuel-poverty diagnostic is not evidence of convergence, or of anything: it is what a noise-laden, treatment-exposed control produces under several processes, and we do not interpret it. Both checks are conducted at the headline cell, and neither licenses a statement about any other cell.

That distinction matters, because the specification family is where this design fails. An earlier draft of this paper reported the headline cell's lower limit, 0.300 pp, as though it bounded the metric effect, and varied one dimension at a time from that cell to check robustness. A one-at-a-time star through a base cell touches only $1 + \sum_d (|D_d| - 1)$ of the $\prod_d |D_d|$ cells of the product, and here that is 15 of 252, under 6% of the space. We therefore derived the product itself, by inspecting the analysis code rather than by listing candidates by hand. Four dimensions are varied in that code: the set of pre-determined controls (7 non-empty subsets of region, deprivation score and household count, with region switching the fixed effects from authority-and-year to authority plus region-by-year); the treatment definition (3, being annual flow, contemporaneous cumulative stock, and lagged cumulative stock, harmonised to the same units); the estimation window (6 pairs of LILEE data years at least three years apart); and the weighting (2, unweighted and household-weighted). The product is $7 \times 3 \times 6 \times 2 = 252$ cells. No combination is impossible, so all 252 are admissible, and all 252 were estimated.

Over those 252 cells the coefficient runs from −4.9987 (se 1.1325, p = 1.4 $\times$ 10$^{-5}$) at household-count controls with contemporaneous cumulative stock over 2021 to 2024, household-weighted, to +2.7123 at deprivation controls with lagged cumulative stock over 2019 to 2022, household-weighted; the deepest effect any admissible interval admits is 7.2185 pp, at the first of those cells. Ninety-seven of the 252 are significantly negative at 5%. That widest reading takes the abstract's phrase "controls fixed before delivery" at its word. Section 5.2 gives a narrower definition, under which clean controls means region-by-year and deprivation-by-year both present. On that definition 72 cells qualify. Over those 72 the coefficient runs from −1.3814 (se 0.4658, p = 0.0033) at deprivation-and-region controls with contemporaneous cumulative stock over 2021 to 2024, household-weighted, to +1.0807 (se 0.4270, p = 0.0119) at deprivation, region and household-count controls with lagged cumulative stock over 2019 to 2022, household-weighted; the deepest effect an admissible interval admits is 2.2944 pp, again at the first cell. Eight of the 72 are significantly negative, and 19 have lower limits at or below −0.87. Tightening further, to Section 5.2's controls and this paper's own lagged cumulative stock, leaves 24 cells, over which the coefficient reaches −1.1884 (se 0.3803, p = 0.0020) at 2021 to 2024, household-weighted, with a lower limit of −1.9338; four of the 24 are significantly negative and all four are at or beyond −0.87. Appendix Table A8 gives the three readings in full.

The dimension that carries this is the estimation window, and it is the one the earlier draft never varied. Holding Section 5.2's controls and this paper's own lagged cumulative stock and moving only the window, the coefficient falls monotonically from +0.806 (p = 0.033) unweighted and +1.033 (p = 0.012) household-weighted over 2019 to 2022, through +0.075 (p = 0.694) and +0.129 (p = 0.526) over the published 2019 to 2024, to −0.963 (p = 0.005) and −1.188 (p = 0.002) over 2021 to 2024. The published estimate is the middle of a monotone profile whose two ends are significant at 5% with opposite signs. The star we did not run would already have found −1.4041 in the 252-cell space and −0.9633 in the 72-cell space, both deeper than the reclassification floor of Section 6.4; the true extremes lie 3.595 and 0.418 further out again.

We report this as a result about the design, not as a menu from which to pick. Asked honestly whether the deepest cells are effects or selection over 252 chances, the paper's own zero-effect construction (authority-and-year fitted values, $\sigma = 1.0344$, 200 replications) says both things. Across the 72-cell family the deepest lower limit, −2.2944, is close to what a true zero produces anyway, reached in 36.5% of zero-effect replications, which is precisely why a maximum over cells should not be published as a bound in either direction. Within the 24-cell family the depth is not selection noise: only 0.5% of zero-effect replications reach a coefficient as deep as −1.1884 and 3.5% a lower limit as deep as −1.9338. Neither reading rescues a bound. A sentence that says the deepest effect the interval admits is 0.300 pp is false when an admissible cell's interval admits 1.93 pp, whatever the multiplicity correction.

The group-time design tells the same story. Residualising the outcome on region-by-year before estimating the ATT cuts the post-onset estimate from −0.757 to −0.275 pp (bootstrap se 0.130, p = 0.034), a 64% attenuation to roughly a third of the original magnitude; this conditioned estimate also has visibly worse pre-onset behaviour than the unconditioned design, with an event-time −4 placebo of −0.248 comparable to the post-onset estimate itself, so its residual nominal significance is not read as support for an effect.

We draw the conclusion plainly, and it is narrower than the one we drew before. The within-authority estimate of the metric effect is not separable from regional and attribute-profile trends. A conventional evaluation of this programme, run competently on the official statistics, would have reported −1.76 pp; at the specification the outcome's own construction demands it is +0.075; and across the specification family that same construction admits, it is anything from −1.38 to +1.08, with eight of 72 cells significantly negative and one cell reaching p = 0.003. The estimate is therefore not a null, not an effect, and not bounded: it is a quantity this design cannot pin down. That is the paper's central empirical finding, and it is a finding about the evaluation of targeted programmes on reflexive indicators rather than about ECO. We resist the temptation to read the instability itself as evidence of a small effect. It is evidence of an unidentified one.

### 6.3 The corroborating design does not corroborate

A group-time design of the kind now standard in this literature appears at first to corroborate the conventional estimate. It does not, and the reasons are instructive enough to report in full.

The estimate is threshold-sensitive. Across defensible binarisation thresholds the post-onset ATT spans −0.62 to −1.26 pp, a factor of 2.02 (Table 5). No point estimate should be quoted from this design; the range is the result.

Table 5. Threshold sensitivity of the group-time design. Overall post-onset ATT on the official fuel-poverty rate (pp), authority-clustered bootstrap (B = 999).

| Threshold | $\tau$ (measures/1,000 hh) | ATT | boot se | p | Cohorts (2020/21/23/24) | Always-treated excluded | Never-treated |
|---|---|---|---|---|---|---|---|
| p70 | 9.02 | −0.624 | 0.258 | 0.016 | 46/26/7/11 | 65 | 141 |
| p75 | 10.26 | −0.757 | 0.267 | 0.005 | 43/27/7/10 | 51 | 158 |
| p80 | 12.44 | −1.257 | 0.270 | < 0.001 | 33/24/11/7 | 40 | 181 |

The two estimators never described the same population. Table 6 reports the balance. Never-treated controls, which supply the counterfactual, have mean IMD 15.89 and mean 2021 rate 10.70%; treated cohorts have 22.21 and 13.72%; the excluded always-treated authorities, which are the programme's most-treated core, have 27.98 and 16.03%, with mean cumulative stock 223.5 per 1,000 households against 121.6 for the cohorts. The paper's own targeting result ($r = 0.70$) is what disqualifies these groups from unconditional comparability. The estimators also weight them differently: computing each class's share of the regressor's residual variance after two-way (authority and year) partialling, TWFE places 72.0% of its weight on the 51 always-treated authorities that the group-time design excludes entirely, 9.0% on the treated cohorts, and 19.0% on the never-treated. The TWFE coefficient is dominated by precisely the authorities the group-time ATT drops. Agreement between them was never an apples-to-apples comparison.

Table 6. The two estimators do not cover the same authorities. Balance and TWFE variance weights by group-time class.

| Class | n | Mean IMD 2019 | Mean 2021 LILEE rate (%) | Mean cumulative stock Dec-2021 (/1,000 hh) | Share of TWFE regressor variance |
|---|---|---|---|---|---|
| Never-treated (controls) | 158 | 15.89 | 10.70 | 62.8 | 19.0% |
| Treated cohorts (the ATT sample) | 87 | 22.21 | 13.72 | 121.6 | 9.0% |
| Always-treated (excluded from ATT) | 51 | 27.98 | 16.03 | 223.5 | 72.0% |

Note: the variance-share column is the share of the treatment regressor's residual variance after two-way (authority and year) partialling, which is what the TWFE estimator weights. Partialling on authority alone, which omits the common national growth of the cumulative stock, would give 4.4/23.2/72.4; the year absorption changes the never-treated and cohort cells but leaves the always-treated share, and the qualitative conclusion, intact.

The pre-trend test is close to vacuous. Table 7 reports its composition. Cohort 2020 supplies 43 of 87 treated authorities and is the sole source of the event-time $+4$ estimate, and it contributes zero pre-onset placebos, because its only pre-year is 2019 and the short-difference placebo would require 2018, a LIHC year outside the estimation panel. The joint Wald statistic (2.95, df 4, p = 0.566) therefore never touches the cohort that drives the result. Its power is the point: per-event minimum detectable effects are 0.58 to 1.17 pp, larger than the overall ATT of −0.757 pp that the test is meant to protect. A test that cannot detect a pre-trend the size of the effect licenses nothing. The $e = -1$ placebo (−0.367 pp) is roughly half the overall ATT and shares its sign, consistent with anticipation or with differential trends. Any description of these pre-trends as clean is withdrawn.

Table 7. Pre-trend composition and power. Event-time cells of the group-time design at the p75 threshold.

| Event time | Cohorts contributing | Calendar years | Treated LAs | ATT (pp) | Pre-trend MDE at 80% power |
|---|---|---|---|---|---|
| −4 | 2024 | 2020 | 10 | −0.037 | 0.58 |
| −3 | 2023, 2024 | 2020, 2021 | 17 | +0.044 | 0.68 |
| −2 | 2023, 2024 | 2021, 2022 | 17 | −0.088 | 1.17 |
| −1 | 2021, 2023, 2024 | 2020, 2022, 2023 | 44 | −0.367 | 0.69 |
| 0 | 2020, 2021, 2023, 2024 | 2020, 2021, 2023, 2024 | 87 | −0.221 | |
| +1 | 2020, 2021, 2023 | 2021, 2022, 2024 | 77 | −0.475 | |
| +2 | 2020, 2021 | 2022, 2023 | 70 | −0.512 | |
| +3 | 2020, 2021 | 2023, 2024 | 70 | −1.255 | |
| +4 | 2020 | 2024 | 43 | −1.933 | |

Notes: Joint pre-onset Wald = 2.95 (df 4), p = 0.566. Cohort 2020 contributes no pre-onset placebo.

Finally, the two designs agree only where the data can discipline them. Multiplying the extra cumulative stock accumulated by treated cohorts relative to never-treated by the TWFE coefficient gives the dose the TWFE estimate implies at each event time. Against the group-time profile: −0.19 versus −0.22 at $e = 0$ (ratio 1.16), −0.38 versus −0.48 at $e = +1$ (1.25), −0.48 versus −0.51 at $e = +2$ (1.06), then −0.63 versus −1.25 at $e = +3$ (2.00) and −0.89 versus −1.93 at $e = +4$ (2.17). The designs agree within 0.10 pp at $e = 0$ to $+2$ and diverge two-fold at $e = +3$ and $+4$, which are exactly the cells identified from calendar years 2023 to 2024 by the cohort that is never pre-tested, and exactly where differential-shock confounding would appear. Any claim that sign, significance, and dynamics all match is withdrawn.

For completeness, the raw quartile contrast that motivates the conventional reading is in Appendix Table A3 and Figure 3: pre-2022 paths are approximately flat and parallel relative to the post-2022 divergence, and the formal leads are individually and jointly insignificant (joint $F = 1.11$, p = 0.332). Given the pre-trend composition and power that Table 7 reports, and Section 6.2's battery, we read this contrast as calendar-time coincidence between delivery intensification and the 2023 to 2024 national movement, not as support for a delivery effect.

![](figures/Figure_3.png)

Figure 3. Official fuel poverty around the ECO4 rollout. Mean LILEE fuel-poverty rate relative to 2021 for the top versus bottom quartile of ECO4-era delivery intensity, data years 2019 to 2024, with the ECO4 start (April 2022) marked. By 2024 the top quartile is 4.76 pp below its 2021 level against 1.07 pp for the bottom quartile. The contrast is descriptive; Sections 6.2 and 6.3 show it does not survive controls for regional and attribute-profile trends.

### 6.4 The reclassification band cannot be excluded, and that is the point

The definitional channel can be bounded, on published delivery totals and two share parameters that are not published. Applying equation (3) with the computed $m = 1.722$ measures per treated household and $h = 58.1$ treated homes per 1,000 households, Table 8 reports the mechanical exits implied by the sensitivity grid. The band runs from 0.87 to 3.88 pp per 100 measures per 1,000 households: it is the range within which a purely definitional response, one that requires no household to be better off, would fall.

Table 8. Pure-reclassification accounting band. Mechanical LILEE exits (pp) per 100 measures per 1,000 households, by band-crossing share $s$ and pre-treatment LILEE share $f$.

| $s$ (band-crossing) | $f = 0.5$ | $f = 0.7$ | $f = 0.9$ |
|---|---|---|---|
| 0.742 (grant-scheme analogue) | 2.15 | 3.02 | 3.88 |
| 0.5 | 1.45 | 2.03 | 2.61 |
| 0.4 | 1.16 | 1.63 | 2.09 |
| 0.3 | 0.87 | 1.22 | 1.57 |

The conventional estimate of −1.759 pp lies inside this band, which is to say pure reclassification could have produced an effect of that size (equivalently, it implies 0.176 LILEE exits per measure). We report this containment but do not lean on it, because it is close to unfalsifiable. The band spans a factor of 4.5, and its floor of 0.87 pp is the lowest cell of a grid we chose ($s = 0.3$, $f = 0.5$), not a computed bound; a lower assumed band-crossing or pre-treatment share would drop the floor toward 0.3 and admit almost any estimate this literature produces. Containment of a single point estimate is arithmetic, not a test.

The band has an apparently falsifiable use in the other direction, and an earlier draft of this paper made it. If the published local rate registered the band-crossings delivered within an authority, the authority-level coefficient could not be smaller in magnitude than the band's floor. At the headline cell it is: the deepest effect that cell's interval admits is 0.300 pp, and the deepest the full battery admits is 0.164 pp, so every reclassification floor above 0.300 pp lies outside that interval, the 0.87 pp floor of the pure-reclassification accounting band in Table 8 among them. On that basis the earlier draft concluded that the published local rate registers less than the minimum mechanical reclassification local delivery would generate.

We withdraw that conclusion. It is a statement about the whole specification family dressed as a statement about one cell's interval, and the family does not support it. Section 6.2 enumerates 252 admissible cells from the analysis code itself. Under Section 5.2's own definition of clean controls, 72 of them qualify, and at deprivation-and-region controls with contemporaneous cumulative stock over 2021 to 2024, household-weighted, the coefficient is −1.3814 (se 0.4658, p = 0.0033) with an interval reaching −2.2944. That interval contains the 0.87 to 3.88 pp band rather than sitting clear of it, and the coefficient itself is deeper than the band's floor. Nineteen of the 72 cells have lower limits at or below −0.87. The exclusion therefore fails at admissible cells, not at contrived ones, and it fails under the tightest reading the manuscript's own text supports: restricting further to this paper's own lagged cumulative stock leaves 24 cells, of which four are significantly negative, the deepest at −1.1884 (se 0.3803, p = 0.0020) with a lower limit of −1.9338.

The earlier draft conceded one arm of this and retreated to the wrong shelter. It noted that the exclusion does not hold for the annual flow, where inside the same control space over 2019 to 2024 the lower limits are −1.012, −0.979, −0.928 and −0.899, all below the 0.87 pp floor, and attributed that to precision rather than magnitude, since the flow point estimates run −0.24 to −0.40 with standard errors of 0.29 to 0.35 against 0.19 for the cumulative stock. It then retreated to the claim that the exclusion holds for the cumulative stock, the treatment used throughout. That retreat is also wrong. The concession varied the treatment while holding the window at 2019 to 2024; varying the window instead, on the cumulative stock, breaks the exclusion on both cumulative definitions, as the window profile in Section 6.2 shows. A pairs-cluster bootstrap of the headline and full-battery cells (B = 999, authorities resampled with replacement and re-labelled as distinct clusters, seed 11) returns standard errors that bracket the analytic ones, 0.183 against 0.191 under clean controls and 0.175 against 0.173 under the full battery. That establishes only that the hand-rolled covariance is sound at those two cells. It was never evidence about the family, and we no longer present it as though it were.

What remains is weaker and, we think, more useful. The reclassification band cannot be excluded by these statistics, and neither can it be confirmed: the family admits coefficients above the floor and below it, of both signs, and the band's own floor is the lowest cell of a grid we chose over two shares the state publishes at no geography. The transmission model of Section 5.1 is therefore not confirmed out of sample here, as the earlier draft claimed. It stands or falls on the published methodology of the small-area model, which states that authority rates are predicted from static attributes and constrained to regional totals, and that documentary basis is unaffected by anything in this subsection.

![](figures/Figure_5.png)

Figure 5. The clean-controls specification family overlaps the reclassification band. Estimated effect of +100 cumulative ECO measures per 1,000 households on the official (LILEE) fuel-poverty rate, England LADs, under four single specifications estimated over LILEE data years 2019 to 2024: the conventional estimate (−1.76 pp); plus $\text{region} \times \text{year}$ FE (−0.92 pp); the clean-controls headline cell (region-by-year FE and IMD-by-year, pre-determined controls only, +0.08 pp, p = 0.69); and the full battery (+0.18 pp). The fifth column is not a specification but the family: the range of the coefficient across all 72 admissible clean-controls cells Section 6.2 enumerates, from −1.38 pp (deprivation and region controls, contemporaneous cumulative stock, 2021 to 2024, household-weighted) to +1.08 pp, with the outer whisker marking the deepest and shallowest interval limits any admissible cell reaches, −2.29 pp and +1.99 pp. The shaded region is the pure-reclassification accounting band (0.87 to 3.88 pp, sign-flipped to the coefficient's scale), whose floor is the lowest cell of a chosen grid and whose pre-treatment share is unpublished. The family overlaps the band, so these statistics neither exclude nor confirm pure reclassification. Bars on the four single specifications are 95% confidence intervals from authority-clustered standard errors.

We state the limits of the calibration. The ECO band-crossing share is not published: DESNZ publishes pre- and post-install EPC matrices for the Exchequer-funded schemes only, and no ECO matrix exists in any edition we examined. Our $s$ is a labelled analogue pooled over 109,382 sub-Band-C dwellings in those schemes, and its components range widely (Social Housing Decarbonisation Fund waves reach 0.95 to 1.00 and inflate the pooled figure; Local Authority Delivery and Home Upgrade Grant schemes run 0.38 to 0.60). The pre-treatment LILEE share $f$ is not published at all and is entered as a grid. Neither the abstract nor the introduction should be read as claiming otherwise: the band is calibrated on published delivery totals and two unpublished shares, and a referee who presses the 0.87 pp floor is pressing a parameter no statistical authority publishes. The point is not that reclassification explains any exact number. It is that the two quantities a reader would need in order to tell reclassification from relief are both unavailable: the coefficient, because the specification family the analysis code itself defines admits values from −1.38 to +1.08 pp under the paper's own definition of clean controls; and the band, because its floor rests on shares published at no geography. Combined with the specification family Section 6.2 enumerates, the two failures compound in the same direction. The estimate does not survive its own specification family, and the yardstick against which it would have been read is itself a grid of assumptions. The official statistics cannot settle the question, and this subsection is the demonstration rather than a caveat on one.

### 6.5 Hardship is unmeasured, not unchanged

The obvious response is to ask what happened to hardship. This design cannot say, and we quantify the failure rather than report a null.

Table 9 reports the possession outcomes with their minimum detectable effects and the dilution arithmetic of Section 5.4. The pooled landlord-claims coefficient is −0.026 (se 0.148, p = 0.864) against a mean of 2.92 claims per 1,000 households. Its MDE is 0.415 claims per 1,000, which is 14.2% of the mean. Because 100 measures per 1,000 households treats only 5.81% of stock, an area-level effect that size requires treated households' claims to fall by 7.14 per 1,000. The size of that required fall depends on what treated households' baseline claim rate is, and the paper's own targeting result is that it is not the population average: ECO recipients are means-tested-benefit households in deprived areas. Expressed against the population mean the required fall is 245% of baseline; against a treated baseline of three times the mean it is 82%, and against five times the mean, 49%. It is implausible at every point in that 49 to 245 percent range, so the null is uninformative, but the flat claim that the design could not detect complete elimination of possession risk holds only at the population-average baseline and is not asserted. The other margins behave the same way, with population-baseline required falls of 212% for arrears-driven claims, 541% for accelerated claims, and 217% for mortgage claims. The dilution is in fact worse than a uniform 5.81% treated share implies, because landlord claims can fall only among the roughly 30% of ECO recipients who rent and mortgage claims only among owner-occupiers: the effective treated share is 1.75% of stock for the landlord margin and 4.06% for the mortgage margin, which makes both less detectable still. Any reading of these nulls as direct evidence that retrofit delivers no resilience payoff is withdrawn.

Table 9. Possession outcomes, with minimum detectable effects and dilution arithmetic. TWFE 2019 to 2025, LA and year FE, cluster-robust SEs.

| Outcome | b | se | p | Mean (/1,000 hh) | MDE at 80% power | MDE as % of mean | Implied required fall among treated (/1,000) | As % of population baseline (1×) |
|---|---|---|---|---|---|---|---|---|
| Landlord claims (pooled) | −0.026 | 0.148 | 0.864 | 2.92 | 0.415 | 14.2% | 7.14 | 245% |
| Arrears-driven only (private + social) | −0.223 | 0.093 | 0.017 | 2.12 | 0.261 | 12.3% | 4.49 | 212% |
| Accelerated (s.21 no-fault) | +0.199 | 0.090 | 0.028 | 0.81 | 0.253 | 31.4% | 4.36 | 541% |
| Mortgage claims | −0.042 | 0.029 | 0.145 | 0.64 | 0.081 | 12.6% | 1.39 | 217% |

Notes: The final column expresses the required fall against the all-tenure population mean, which the paper's targeting result shows treated households do not have. Re-based against a treated baseline of three times the population mean, the required falls are 82% (landlord pooled), 71% (arrears), 181% (accelerated), and 72% (mortgage); against five times the mean, 49%, 42%, 108%, and 43%. The conclusion that the design is grossly underpowered survives every entry.

Decomposing the pooled landlord null, as the composition of the outcome demands, reveals two offsetting coefficients: arrears-driven claims at −0.223 (p = 0.017) and accelerated section 21 claims at +0.199 (p = 0.028), which nearly cancel. Excluding the 2020 to 2021 possession moratorium sharpens both (arrears −0.485, p < 0.001). Subjecting them to the same battery that removed the metric headline is instructive, and the outcome must be read per margin rather than for the table as a whole. The arrears coefficient collapses to +0.076 (p = 0.566) and is fragile. But two margins survive the full battery, both positive: pooled landlord claims at +0.419 (p = 0.018) and accelerated section 21 claims at +0.344 (p < 0.001), the latter significant in every specification. Applying the label fragile to margins that survived would be the same asymmetry of evidential standards this paper exists to criticise, so we report and interpret them.

How far these coefficients could be treatment effects is bounded by the paper's own dilution model, and the bound disposes of one of them rather than all of them. The largest area-level change any treated-household movement can generate is the treated share of stock times the treated households' claim rate, attained when every treated household's claim risk falls to zero. Evaluated at the population baseline that feasibility ceiling is 0.170 claims per 1,000 for the pooled landlord margin, 0.047 for the accelerated margin and 0.037 for the mortgage margin, and the coefficients that survive the battery exceed those ceilings by factors of 2.47, 7.35 and 1.73. But the population baseline is not the baseline the treated group has, as the note to Table 9 states in the adjacent power calculation: ECO recipients are means-tested-benefit households in deprived areas, and that note treats treated baselines of three and five times the population mean as the plausible range. The ceiling scales with the treated baseline, so at three times the population mean it covers any coefficient below three times the ceiling computed at one. Only the accelerated margin, at 7.35, remains outside. We therefore retain the infeasibility disposal for section 21 claims and withdraw it for the pooled landlord and mortgage margins, on the paper's own published ceilings and against the multiple the paper itself adopts elsewhere.

What that leaves is more awkward than the disposal it replaces. A positive and significant association between cumulative delivery and possession claims survives the full battery on the pooled landlord margin (+0.419, p = 0.018) and on the mortgage margin (+0.064, p = 0.027), and at a plausible treated baseline this design can no longer rule either out on feasibility grounds. It does not follow that they are treatment effects, and we do not read them as any evidence that retrofit raises possession risk. It follows that the arithmetic which previously disposed of them does not, and that they need an explanation the design does not supply.

The leading candidate confounder is refuted by direct test, and the test is now shown to have the power that makes a refutation worth anything. ECO targets private-rented stock, and section 21 exists only in the rented sector, so the natural explanation is tenure composition, which the battery does not control. Adding private-rented-share-by-year (Census 2021 table TS054 [60]) moves the section 21 coefficient from +0.344 to +0.345, and controlling private and social rented share together gives +0.319; the pooled landlord coefficient behaves the same way (+0.419 to +0.417). A control that does nothing is uninformative unless it can be shown to do something when there is something for it to absorb, so we construct an outcome in which the tenure channel is the only channel: authority effects, year effects, and a private-rented-share-by-year term scaled so that the full-battery coefficient it induces on delivery matches the observed +0.3436. It matches at +0.3440. Adding private-rented-share-by-year to that synthetic outcome drives the coefficient to +0.0004, complete absorption, against the 0.0013 by which the same control moves the real one (200 replications, seed 0). The control has power over a pure-tenure coefficient of exactly the size observed, and it leaves the observed one where it was. One qualification belongs with the demonstration: the calibration scale is $\lambda = -157.5$, so absorption is established in a world where the tenure channel loads roughly 157 times more strongly, with the opposite year profile, than least squares on the real data returns. Every other tenure category in the same table behaves the same way, moving the real coefficient by at most 0.022.

The honest statement is narrower than either a targeting artefact or a second finding. Tenure composition does not explain the surviving positives. The feasibility ceiling disposes of the section 21 margin and does not dispose of the pooled landlord or mortgage margins. What remains is unexplained: plausibly differential post-2022 cost-of-living and eviction dynamics in high-delivery areas that this design cannot separate, plausibly something else, and the paper does not claim to know which. They are reported, not resolved; the displacement or renoviction reading of the section 21 coefficient belongs in the future-work agenda as a live question, not as evidence this paper holds in either direction. Appendix Table A5 reports the full-battery column with an explicit per-margin verdict.

Running the group-time design on possessions, so that the null gets the paper's best design rather than its weakest, returns larger negative point estimates (landlord pooled −0.223, boot se 0.147, p = 0.129; arrears −0.248, boot se 0.122, p = 0.041; mortgage −0.131, boot se 0.026, p < 0.001) on the same uninformative power footing (MDEs 0.41, 0.34, 0.073) and without the region and attribute conditioning that Section 6.2 shows is decisive. Two of the three clear five per cent, and against their own feasibility ceilings the two divide: the mortgage ATT is 3.5 times its ceiling and so stays outside what a treated baseline of three times the population mean would make feasible, the same threshold the section 21 margin exceeds and the surviving full-battery landlord and mortgage coefficients do not, while the arrears ATT at 2.0 times its ceiling stays inside it. No hardship conclusion is drawn either way.

Two further limits deserve statement rather than concealment. Possession claims are the extreme tail of financial distress, and the nearer margins where retrofit savings would first appear, energy arrears and self-disconnection, are not published at authority level [43]. And the hardship constitutive of fuel poverty is thermal, health-related, and capability-based [21,22,25]: a retrofit that lets a household keep warm without rationing is hardship relief that every financial-distress measure used here scores as a null. What we can say is bounded accordingly: this design bounds the severe financial-legal margin, with power that bounds almost nothing.

### 6.6 The cost side

ECO is a supplier obligation recovered through energy bills, so its distributional evaluation cannot stop at where the measures landed. From published supplier-reported costs over GB households, the mean levy is £57.23 per household-year across 2023 to 2025, and the cumulative programme cost 2013 to 2025 is £11.32 billion (Appendix Table A6). ECO4-era costs run at £1.63 billion per year, reaching £1.90 billion in 2024 alone.

The levy falls on all bill-payers, including the sub-Band-C low-income households who never receive a measure. This interacts with the indicator in a way that sharpens the paper's argument: because LILEE's income arm is net of modelled fuel costs, the levy pushes households toward the indicator on the income arm while retrofits push them out of it on the efficiency arm. The indicator nets two opposing arms of the same policy and reports the difference as progress.

The levy arm can be signed, though the net effect cannot. Signing the net effect, the delivery gradient minus the levy incidence, would require benefit incidence at household level, which open data does not provide. The levy arm alone is computable from the ONS Family Spending decile tables [61], published under the same Open Government Licence as every other source here and requiring no microdata access. Energy expenditure shares fall steeply with income, from 12.73% of disposable income in the lowest decile to 1.84% in the highest. Against the £57.23 per-household-year levy, a flat per-household pass-through takes 0.537% of the lowest decile's income and 0.040% of the highest, a ratio of 13.3; a pass-through proportional to energy consumption takes 0.390% and 0.057%, a ratio of 6.9. The levy is regressive under both bracketing assumptions, and the sign is robust to the pass-through choice while only the magnitude moves. Appendix Table A7 reports the decile incidence. Three caveats bound it: Family Spending is a UK series while the levy is GB-wide and the fuel-poverty outcome is England-only; these are band calculations under two bracketing assumptions rather than an estimated incidence model, since actual supplier pass-through by tariff and payment method is not published; and the exercise signs the levy arm alone. Any claim that the distributional side of this programme as a whole is unambiguous is withdrawn: the levy arm is regressive, and the net effect is not computed.

## 7. Discussion

### 7.1 What the indicator can and cannot register

The paper set out to evaluate a retrofit subsidy using the state's own poverty statistics and discovered that those statistics cannot perform the task. Three findings compound into that conclusion.

The estimate a conventional evaluation would report does not survive the controls that the outcome's own construction demands, and what replaces it does not survive the choice of specification. Because the published authority rate is a prediction from static attributes constrained to regional totals [54], an authority's delivery has no direct channel into its own number; when we absorb the regional channel the estimate halves, and at the specification we designate the headline it is +0.075. But that is one cell. Across the 72 admissible cells the same definition of clean controls admits, the coefficient runs from −1.3814 (p = 0.0033, at deprivation-and-region controls, contemporaneous cumulative stock, 2021 to 2024, household-weighted) to +1.0807, and it is the estimation window, never varied in our earlier draft, that carries the movement (Section 6.2). What a within-authority regression recovers here is the official model's spatial allocation of a national decline across authority types that happen to correlate with delivery, sliced at whichever years the analyst chooses. It is not local treatment moving a local outcome, and no amount of clustering or event-study machinery converts it into one.

The instability is not an absence of evidence about the programme; it is evidence about the indicator. A household that crosses Band C leaves the count whatever happened to its budget, but that definitional exit operates on the household definition and the national and regional totals, not on the authority's own modelled rate, so there is no quantity in the published local series that a local dose-response is estimating. An earlier draft of this paper claimed to have shown the consequence observationally, by excluding the mechanical reclassification floor from the headline interval. That claim was a family-wide statement made from a single cell, it fails at admissible cells, and it is withdrawn (Section 6.4). The structural claim does not depend on it. The indicator fails definitionally at construction, and the published series is too weakly connected to local delivery for any specification of a local dose-response to be preferred over its neighbours. This is metric-embedded treatment in its pure form: the indicator's response to the instrument is not evidence about the indicator's subject matter, and here it is not even a stable response.

And the hardship question that would adjudicate cannot be answered from the available statistics, because detection requires household-level effects of between 49 and 245 percent of plausible treated baselines (Section 6.5), implausible across the range. This is not a gap in our data collection that a future author will fill with more effort. Possession claims are the severe tail; the nearer financial margins are not published at authority level; and the deprivation that fuel poverty denotes is substantially thermal and capability-based [25,26], which no financial-distress series registers at all.

Put together: the official indicator cannot be shown to respond to local delivery in any way that survives the analyst's own specification choices, the accounting band that would separate relief from reclassification rests on shares published at no geography, and the material question is unmeasured. The indicator is structurally incapable of validating the policy it scores. That is not a claim that ECO does not work. It is a claim that the statistics the state uses to say ECO works cannot support the sentence, which is a different and, for a system that has committed £15 billion on the strength of such sentences, a more troubling proposition.

### 7.2 Targeting, and what a delivery map cannot tell you

The one robust positive result is distributional and descriptive. A 3.5-fold delivery gradient and an $r = 0.70$ correlation with deprivation mean the obligation mechanism steered private delivery capital firmly toward deprived areas, a real achievement given the documented targeting and delivery difficulties of earlier British schemes [37,38].

But the same success is what destroys naive evaluation, and this paper is in effect a quantified warning about reading a delivery map against an outcome map. The warning has two magnitudes. In the cross-section it is a factor of nine (−0.523 to −0.060). In the within-authority panel, where practitioners generally believe fixed effects have solved the problem, it is total: −1.759 becomes +0.075 at one clean-controls cell, −1.3814 at another, and +1.0807 at a third, all three admissible under the same stated control rule. The panel demonstration is the one worth carrying away, because authority-and-year fixed effects are exactly what a competent analyst would reach for, and they are not enough when treatment is allocated on levels of the outcome and the outcome is itself a model-based allocation of aggregates across those levels. We do not think this is special to ECO. It is a property of any programme targeted on the thing it is meant to fix and evaluated on an indicator constructed by allocating aggregates across areas by static profiles.

### 7.3 The generalisation: efficiency-conditioned energy-poverty indicators

If LILEE were an English eccentricity this paper would be a national curiosity. It is not. The configuration we describe requires only that an indicator condition deprivation status on a physical attribute and that policy target that attribute, and European buildings and energy policy is converging on precisely that pairing.

The 2023 Commission Recommendation on energy poverty asks member states to define, measure, and monitor energy poverty and to direct efficiency support to affected households [9]. The recast Energy Efficiency Directive obliges member states to deliver a share of required energy savings among energy-poor and vulnerable households [10]. The recast Energy Performance of Buildings Directive builds an entire apparatus on efficiency bands, including minimum energy performance standards, worst-performing-building trajectories, and renovation passports, while requiring attention to energy poverty in their implementation [11]. Where a member state defines its energy-poor population by reference to those same bands, or scores progress on energy poverty by counting dwellings lifted above a band threshold, it will reproduce the reflexivity we quantify here: the metric will improve because the policy did what it was told to do to the metric's own input, and the improvement will carry no information about deprivation.

The contrast identifies the design margin. Expenditure-based indicators (the 2M and hidden-energy-poverty families) and self-reported indicators (the EU-SILC inability-to-keep-warm item) are not reflexive to retrofit in this way: retrofit affects them only through realised outcomes, bills, or reported experience, which is what one wants an indicator to register. They have their own problems, including measurement error and the weak overlap with administrative measures that Deller et al. document [19]. But they are not definitionally coupled to the instrument, and that property is worth protecting deliberately rather than losing by accident. The design lesson is not that efficiency indicators are bad: efficiency is exactly the right target for a retrofit programme, and Band C is a defensible engineering objective. It is that an efficiency indicator cannot simultaneously be the delivery target and the welfare score. England currently asks LILEE to be both.

### 7.4 Implications for evaluation architecture

ECO4 and the Great British Insulation Scheme expire in March 2026, and the Warm Homes Plan commits £15 billion to upgrade up to five million homes by 2030 and to lift up to a million families out of fuel poverty [12]. That second target is denominated in LILEE, which is to say the largest retrofit programme in British history will be scored on an indicator this paper shows cannot distinguish its success from its own arithmetic. Three design recommendations follow, addressed to any government operating an efficiency-conditioned deprivation metric, with England as the worked example.

Report on two tracks. Progress against the official metric should be published alongside indicators anchored in experience rather than in dwelling attributes: energy arrears, prepayment self-disconnection, court possession actions, and self-reported inability to keep warm. The weak overlap between administrative and experienced measures [19] is what makes this necessary, and the reflexivity we quantify is what makes it urgent: without an unembedded indicator there is no series that can fail.

Publish the decomposition, because only the department can. Our calibration is a band rather than a number precisely because the ECO band-crossing matrix is unpublished (Section 6.4) and the pre-treatment LILEE share of treated households is not published at all. DESNZ holds both. Publishing an ECO pre- and post-install band matrix, and the LILEE status of treated households, would convert our band into an estimate and let anyone separate mechanical exits from the rest. That this is currently impossible from open data, while the same department reports progress against the same metric, is itself a finding about the evaluation architecture.

Evaluate the household-finance claim on household data. The financial case for retrofit subsidy rests on correlational efficiency-arrears evidence [39,40,41,42]. Our area-level design cannot test it: the MDE arithmetic in Section 6.5 sets the bound on what open aggregates can show. The test requires household-level linkage of retrofit receipt to subsequent arrears, which Section 8 sets out.

## 8. Limitations

Ecological inference. All estimates are authority aggregates; no household-level effect follows [63]. The possessions nulls in particular bound area-level reduced forms with almost no power, not household experiences.

The specification family is a lower bound on itself. The 252 cells of Section 6.2 are what the analysis code varies, read off that code. Four things they cannot cover, and we state them rather than let the count imply completeness. Dimensions varied by editing a file between runs leave no trace to parse. Levels built at runtime from the data, which is how three of our four dimensions are constructed, are flagged as such rather than proved exhaustive. Continuous parameters are enumerated only at the values the code names. And one treatment level we know to be missing, a lagged annual flow constructed in the cross-sectional script but never written to the analysis panel, would widen the family rather than narrow it. A reader should therefore treat the ranges we report as the narrowest defensible statement of the instability, not the widest.

A modelled outcome. The sub-regional series is a model-based small-area estimate constrained to regional totals [54]. Its predictors are static attributes that retrofit does not alter, which is not a peripheral caveat but the reason Section 6.2's battery is the paper's governing result.

The estimand of the group-time design. It excludes the always-treated authorities that are the programme's most-treated core (Table 6), so it describes mid-intensity, late-onset adopters, while TWFE places 72.0% of its weight on the excluded group. Neither estimator describes the effect of ECO.

Treatment measurement. Annual flows inherit publication-year timing, revisions land when published, and phase boundaries misalign with calendar years by one quarter. Treatment counts measures, not expenditure or engineering depth, so a loft insulation and a whole-house retrofit each count once. Intensities use a fixed Census-2021 denominator, so differential household growth distorts intensity levels across authorities. Onset is defined on calendar-year flows while fuel-poverty data years are modelled statistics with their own reference timing, so ATT(g,g) mixes partial exposure.

Scope. The analysis is England-only, because sub-regional fuel poverty exists only for England, while ECO is delivered GB-wide; no estimate here describes Scotland or Wales. LIHC years (2017 to 2018) are descriptive only.

What would settle the question. A household-level companion study is planned using Understanding Society [64], linking retrofit receipt to subsequent arrears and financial-distress transitions, which is the design that can carry the hardship claim this paper cannot. It awaits UK Data Service End User Licence registration, documented in this workspace as a blocker. Two further extensions are necessary rather than optional: the definitional decomposition, which requires the unpublished departmental inputs of Section 7.4; and levy incidence by income decile, which requires consumption-by-decile data (Section 6.6). Each is a question the open statistics cannot answer, which is, in the end, this paper's subject.

## 9. Conclusion

We built an audited open panel linking every ECO measure delivered across 296 English local authorities to the official fuel-poverty metric and to court possession claims, and asked what the state's own statistics can establish about the state's principal retrofit subsidy. The answer is: less than they are used to establish.

Delivery is strongly and progressively targeted, which is real and robust. Everything after that dissolves under scrutiny, including one claim we ourselves made in an earlier draft. A conventional within-authority estimate of −1.76 pp per 100 measures per 1,000 households halves under region-by-year fixed effects and, at the specification we designate the headline, is +0.08 (95% confidence interval [−0.30, +0.45]). That interval bounds its own cell and nothing else. Deriving the specification family from the analysis code gives 252 admissible cells, of which 72 satisfy this paper's own definition of clean controls, and across those 72 the coefficient runs from −1.3814 (p = 0.0033, at deprivation-and-region controls, contemporaneous cumulative stock, 2021 to 2024, household-weighted) to +1.0807, with the deepest admissible interval reaching −2.2944. The earlier draft used the 0.300 pp lower limit to exclude the 0.87 pp floor of the reclassification band; that exclusion fails at admissible cells and is withdrawn. We do not replace it with a smaller effect or a hedged null. This design cannot bound the metric effect, and the band our calibration puts at 0.87 to 3.88 pp on two shares the state does not publish lies inside what the family admits rather than outside it. And the hardship margins that would adjudicate are measured with so little power that detecting an effect would require treated households' possession claims to fall by between 49 and 245 percent of plausible baselines.

The finding is therefore about measurement, not about ECO. When a poverty indicator conditions on the attribute a subsidy upgrades, the indicator cannot validate the subsidy, and no econometric sophistication applied to the indicator repairs that: the problem is in the definition, upstream of the estimator. England has committed £15 billion to a programme whose fuel-poverty target is denominated in exactly such an indicator, and the same configuration is being written into European buildings policy as member states pair energy-poverty obligations with band-based standards. The remedy is not better estimation. It is an indicator that can fail: one anchored in what households experience rather than in the attribute the policy was funded to change.

## Data and code availability

All data are open government statistics; a manifest with source URLs, download dates, and SHA-256 checksums is provided (`data/raw/MANIFEST.md`). The full pipeline (download, cleaning, harmonisation, analysis, red-team computations, figures) is documented Python in `code/`; every number and figure in this paper reproduces from it. An independent audit reproduced all processed outputs byte-identically (`audit/AUDIT.md`), and an independent referee subsequently re-ran the analysis and regenerated its outputs byte-identically. Processed panel: `data/processed/analysis_panel.csv`; estimates: `data/processed/analysis_summary.json`, `data/processed/redteam_summary.json`, and `data/processed/round2_summary.json`. The adversarial battery of Sections 5.6, 6.4 and 6.5, including the simulation imposing the conventional magnitude, the annual-flow specification sweep and the calibrated tenure-absorption test, is in `code/v2/` with its outputs in `results/`. An archival DOI will be minted at submission.

Contains public sector information licensed under the Open Government Licence v3.0. Census 2021 TS041 via Nomis: Source: Office for National Statistics licensed under the Open Government Licence v.3.0.

## References

[1] Goodhart, C.A.E. (1984). Problems of monetary management: the UK experience. In *Monetary Theory and Practice*, pp. 91-121. Macmillan, London. https://doi.org/10.1007/978-1-349-17295-5_4

[2] Campbell, D.T. (1979). Assessing the impact of planned social change. *Evaluation and Program Planning* 2(1), 67-90. https://doi.org/10.1016/0149-7189(79)90048-X

[3] Strathern, M. (1997). 'Improving ratings': audit in the British University system. *European Review* 5(3), 305-321. https://doi.org/10.1017/S1062798700002660

[4] DESNZ (2026). *Fuel Poverty Methodology Handbook (Low Income Low Energy Efficiency).* Department for Energy Security and Net Zero, London. https://assets.publishing.service.gov.uk/media/69c3b33b380a2a73a7cf9e43/Methodology_Handbook__2026_Fuel_Poverty_Statistics_Publication_.pdf

[5] BEIS (2021). *Sustainable Warmth: Protecting Vulnerable Households in England.* HM Government, February 2021 (gov.uk page marked withdrawn; cited as the historical strategy). https://www.gov.uk/government/publications/sustainable-warmth-protecting-vulnerable-households-in-england

[6] The Fuel Poverty (England) Regulations 2014, SI 2014/3220. https://www.legislation.gov.uk/uksi/2014/3220/contents/made

[7] Rosenow, J. (2012). Energy savings obligations in the UK: a history of change. *Energy Policy* 49, 373-382. https://doi.org/10.1016/j.enpol.2012.06.052

[8] The Electricity and Gas (Energy Company Obligation) Order 2022, SI 2022/875. https://www.legislation.gov.uk/uksi/2022/875/contents/made

[9] Commission Recommendation (EU) 2023/2407 of 20 October 2023 on energy poverty. OJ L, 2023/2407, 23.10.2023. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=OJ%3AL_202302407

[10] Directive (EU) 2023/1791 of the European Parliament and of the Council of 13 September 2023 on energy efficiency (recast). https://eur-lex.europa.eu/eli/dir/2023/1791/oj

[11] Directive (EU) 2024/1275 of the European Parliament and of the Council of 24 April 2024 on the energy performance of buildings (recast). https://eur-lex.europa.eu/eli/dir/2024/1275/oj

[12] DESNZ (2026). *Warm Homes Plan.* HM Government, 21 January 2026. https://www.gov.uk/government/publications/warm-homes-plan

[13] Boardman, B. (1991). *Fuel Poverty: From Cold Homes to Affordable Warmth.* Belhaven Press, London.

[14] Hills, J. (2012). *Getting the Measure of Fuel Poverty: Final Report of the Fuel Poverty Review.* CASE Report 72, Centre for Analysis of Social Exclusion, London School of Economics. https://sticerd.lse.ac.uk/dps/case/cr/CASEreport72.pdf

[15] Moore, R. (2012). Definitions of fuel poverty: implications for policy. *Energy Policy* 49, 19-26. https://doi.org/10.1016/j.enpol.2012.01.057

[16] Thomson, H., Bouzarovski, S., Snell, C. (2017). Rethinking the measurement of energy poverty in Europe: a critical analysis of indicators and data. *Indoor and Built Environment* 26(7), 879-901. https://doi.org/10.1177/1420326X17699260

[17] Bouzarovski, S., Petrova, S. (2015). A global perspective on domestic energy deprivation: overcoming the energy poverty-fuel poverty binary. *Energy Research & Social Science* 10, 31-40. https://doi.org/10.1016/j.erss.2015.06.007

[18] Robinson, C., Bouzarovski, S., Lindley, S. (2018). 'Getting the measure of fuel poverty': the geography of fuel poverty indicators in England. *Energy Research & Social Science* 36, 79-93. https://doi.org/10.1016/j.erss.2017.09.035

[19] Deller, D., Turner, G., Waddams Price, C. (2021). Energy poverty indicators: inconsistencies, implications and where next? *Energy Economics* 103, 105551. https://doi.org/10.1016/j.eneco.2021.105551

[20] Middlemiss, L. (2017). A critical analysis of the new politics of fuel poverty in England. *Critical Social Policy* 37(3), 425-443. https://doi.org/10.1177/0261018316674851

[21] Liddell, C., Morris, C. (2010). Fuel poverty and human health: a review of recent evidence. *Energy Policy* 38(6), 2987-2997. https://doi.org/10.1016/j.enpol.2010.01.037

[22] Hernández, D. (2016). Understanding 'energy insecurity' and why it matters to health. *Social Science & Medicine* 167, 1-10. https://doi.org/10.1016/j.socscimed.2016.08.029

[23] Bhattacharya, J., DeLeire, T., Haider, S., Currie, J. (2003). Heat or eat? Cold-weather shocks and nutrition in poor American families. *American Journal of Public Health* 93(7), 1149-1154. https://doi.org/10.2105/AJPH.93.7.1149

[24] Beatty, T.K.M., Blow, L., Crossley, T.F. (2014). Is there a 'heat-or-eat' trade-off in the UK? *Journal of the Royal Statistical Society: Series A* 177(1), 281-294. https://doi.org/10.1111/rssa.12013

[25] Day, R., Walker, G., Simcock, N. (2016). Conceptualising energy use and energy poverty using a capabilities framework. *Energy Policy* 93, 255-264. https://doi.org/10.1016/j.enpol.2016.03.019

[26] Middlemiss, L., Gillard, R. (2015). Fuel poverty from the bottom-up: characterising household energy vulnerability through the lived experience of the fuel poor. *Energy Research & Social Science* 6, 146-154. https://doi.org/10.1016/j.erss.2015.02.001

[27] Sovacool, B.K., Dworkin, M.H. (2015). Energy justice: conceptual insights and practical applications. *Applied Energy* 142, 435-444. https://doi.org/10.1016/j.apenergy.2015.01.002

[28] Committee on Fuel Poverty (2024). *Committee on Fuel Poverty Annual Report: 2024.* 28 August 2024. https://www.gov.uk/government/publications/committee-on-fuel-poverty-annual-report-2024

[29] Porter, T.M. (1995). *Trust in Numbers: The Pursuit of Objectivity in Science and Public Life.* Princeton University Press, Princeton.

[30] Merry, S.E. (2016). *The Seductions of Quantification: Measuring Human Rights, Gender Violence, and Sex Trafficking.* University of Chicago Press, Chicago.

[31] Fowlie, M., Greenstone, M., Wolfram, C. (2018). Do energy efficiency investments deliver? Evidence from the Weatherization Assistance Program. *Quarterly Journal of Economics* 133(3), 1597-1644. https://doi.org/10.1093/qje/qjy005

[32] Allcott, H., Greenstone, M. (2012). Is there an energy efficiency gap? *Journal of Economic Perspectives* 26(1), 3-28. https://doi.org/10.1257/jep.26.1.3

[33] Sorrell, S., Dimitropoulos, J., Sommerville, M. (2009). Empirical estimates of the direct rebound effect: a review. *Energy Policy* 37(4), 1356-1371. https://doi.org/10.1016/j.enpol.2008.11.026

[34] Hong, S.H., Oreszczyn, T., Ridley, I. (2006). The impact of energy efficient refurbishment on the space heating fuel consumption in English dwellings. *Energy and Buildings* 38(10), 1171-1181. https://doi.org/10.1016/j.enbuild.2006.01.007

[35] Webber, P., Gouldson, A., Kerr, N. (2015). The impacts of household retrofit and domestic energy efficiency schemes: a large scale, ex post evaluation. *Energy Policy* 84, 35-43. https://doi.org/10.1016/j.enpol.2015.04.020

[36] Adan, H., Fuerst, F. (2016). Do energy efficiency measures really reduce household energy consumption? A difference-in-difference analysis. *Energy Efficiency* 9, 1207-1219. https://doi.org/10.1007/s12053-015-9418-3

[37] Sovacool, B.K. (2015). Fuel poverty, affordability, and energy justice in England: policy insights from the Warm Front Program. *Energy* 93, 361-371. https://doi.org/10.1016/j.energy.2015.09.016

[38] Rosenow, J., Eyre, N. (2016). A post mortem of the Green Deal: austerity, energy efficiency, and failure in British energy policy. *Energy Research & Social Science* 21, 141-144. https://doi.org/10.1016/j.erss.2016.07.005

[39] Guin, B., Korhonen, P., Moktan, S. (2022). Risk differentials between green and brown assets? *Economics Letters* 213, 110320. https://doi.org/10.1016/j.econlet.2022.110320 (working-paper version: Bank of England Staff Working Paper No. 852, 2020)

[40] Kaza, N., Quercia, R.G., Tian, C.Y. (2014). Home energy efficiency and mortgage risks. *Cityscape* 16(1), 279-298. https://www.huduser.gov/portal/periodicals/cityscpe/vol16num1/ch13.pdf

[41] Billio, M., Costola, M., Pelizzon, L., Riedel, M. (2022). Buildings' energy efficiency and the probability of mortgage default: the Dutch case. *Journal of Real Estate Finance and Economics* 65, 419-450. https://doi.org/10.1007/s11146-021-09838-0

[42] An, X., Pivo, G. (2020). Green buildings in commercial mortgage-backed securities: the effects of LEED and Energy Star certification on default risk and loan terms. *Real Estate Economics* 48(1), 7-42. https://doi.org/10.1111/1540-6229.12228

[43] Ofgem. *Debt and arrears indicators* (data publication). https://www.ofgem.gov.uk/publications/debt-and-arrears-indicators

[44] Goodman-Bacon, A. (2021). Difference-in-differences with variation in treatment timing. *Journal of Econometrics* 225(2), 254-277. https://doi.org/10.1016/j.jeconom.2021.03.014

[45] de Chaisemartin, C., D'Haultfœuille, X. (2020). Two-way fixed effects estimators with heterogeneous treatment effects. *American Economic Review* 110(9), 2964-2996. https://doi.org/10.1257/aer.20181169

[46] Callaway, B., Goodman-Bacon, A., Sant'Anna, P.H.C. (2024). Difference-in-differences with a continuous treatment. NBER Working Paper 32117. https://doi.org/10.3386/w32117

[47] Callaway, B., Sant'Anna, P.H.C. (2021). Difference-in-differences with multiple time periods. *Journal of Econometrics* 225(2), 200-230. https://doi.org/10.1016/j.jeconom.2020.12.001

[48] Roth, J. (2022). Pretest with caution: event-study estimates after testing for parallel trends. *American Economic Review: Insights* 4(3), 305-322. https://doi.org/10.1257/aeri.20210236

[49] Rambachan, A., Roth, J. (2023). A more credible approach to parallel trends. *Review of Economic Studies* 90(5), 2555-2591. https://doi.org/10.1093/restud/rdad018

[50] The Electricity and Gas (Energy Company Obligation) Order 2018, SI 2018/1183. https://www.legislation.gov.uk/uksi/2018/1183/contents/made

[51] BEIS (2022). *Energy Company Obligation ECO4: 2022-2026. Government Response.* April 2022. https://assets.publishing.service.gov.uk/media/6246c8c4d3bf7f32b65d72ca/eco4-government-response.pdf

[52] The Electricity and Gas (Energy Company Obligation) Order 2023, SI 2023/873 (establishing the ECO4A scheme, the legal basis of the Great British Insulation Scheme, for the period to 31 March 2026). https://www.legislation.gov.uk/uksi/2023/873/contents/made and Ofgem, *Great British Insulation Scheme* (scheme page). https://www.ofgem.gov.uk/environmental-and-social-schemes/great-british-insulation-scheme

[53] National Audit Office (2021). *Green Homes Grant Voucher Scheme.* HC 302, Session 2021-2022, 8 September 2021. https://www.nao.org.uk/reports/green-homes-grant/

[54] DESNZ (2026). *Sub-Regional Fuel Poverty in England, 2026 (2024 data): Methodology Document.* 14 May 2026. https://assets.publishing.service.gov.uk/media/6a0300e04fb0713aa63ea793/fuel-poverty-sub-regional-2026-methodology.pdf

[55] DESNZ. *Household Energy Efficiency Statistics: detailed reports* (annual editions 2018-2025). https://www.gov.uk/government/collections/household-energy-efficiency-national-statistics

[56] DESNZ (2026). *Sub-regional fuel poverty data 2026 (2024 data)* and prior editions 2019-2025. https://www.gov.uk/government/statistics/sub-regional-fuel-poverty-data-2026-2024-data

[57] Ministry of Justice (2026). *Mortgage and Landlord Possession Statistics: January to March 2026* (CSV bundle). https://www.gov.uk/government/statistics/mortgage-and-landlord-possession-statistics-january-to-march-2026

[58] MHCLG (2019). *English Indices of Deprivation 2019, File 10: Local Authority District Summaries.* https://www.gov.uk/government/statistics/english-indices-of-deprivation-2019

[59] ONS (2022). *Census 2021, table TS041: Number of households* (lower-tier local authorities, via Nomis). https://www.nomisweb.co.uk/datasets/c2021ts041

[60] ONS (2022). *Census 2021, table TS054: Tenure* (lower-tier local authorities, via Nomis). https://www.nomisweb.co.uk/datasets/c2021ts054

[61] ONS (2025). *Family Spending Workbook 1: Detailed expenditure and trends* (financial year ending 2025), table 3.1. https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/expenditure/datasets/familyspendingworkbook1detailedexpenditureandtrends

[62] BEIS (2022). *Green Homes Grant voucher release, October 2022* (final release). https://www.gov.uk/government/statistics/green-homes-grant-voucher-release-october-2022

[63] Robinson, W.S. (1950). Ecological correlations and the behavior of individuals. *American Sociological Review* 15(3), 351-357. https://doi.org/10.2307/2087176

[64] University of Essex, Institute for Social and Economic Research (2026). *Understanding Society: Waves 1-15, 2009-2024 and Harmonised BHPS: Waves 1-18, 1991-2009.* [data collection]. 21st Edition. UK Data Service. SN: 6614. https://doi.org/10.5255/UKDA-SN-6614-22 (UK Data Service DOI suffixes and edition labels are offset by one: the `-22` suffix denotes the 21st Edition, verified against the DataCite record; `-23` does not exist.)

## Appendix

### Table A1. Validation of edition-differenced ECO flows against published England totals

| Quantity | Value | External anchor |
|---|---|---|
| Cumulative ECO measures, England, to Dec 2025 | 3,641,293 | Equals the England row of DESNZ HEE detailed tables (March 2026 edition), table 1.4, exactly; file re-downloaded and checksum-matched during audit |
| England fuel-poverty rate 2024 (aggregated from 296 LADs) | 9.95% | Equals published "All households" row of the 2026-edition sub-regional Table 1 exactly (2,472,012 / 24,845,794) |
| England annual ECO flow 2019 (edition difference) | 179,127 raw; 179,129 after flooring | Single negative cell: Oxford 2019, −2 (publication revision), floored at 0 |
| England annual ECO flows 2020 to 2025 | 278,988; 345,522; 124,053; 216,819; 277,149; 206,946 | Raw edition differences (no other negative cells) |
| Negative flow cells | 1 of 2,072 (0.05%) | Oxford 2019 only |
| Green Homes Grant voucher measures, England | 49,355 | Cross-corroborated against the England GHG column of the HEE 2025-edition table 1.4 |
| Measures per treated household (England, to Dec 2025) | 1.722 | 3,641,293 measures / 2,114,533 households receiving ECO (HEE 2025 ed, T1.4 / T1.6, England rows) |

### Table A2. ECO3 to ECO4 shifter diagnostics (instrument assessed and rejected)

| Quantity | Value |
|---|---|
| Median annual delivery, ECO3 era 2019 to 2021 (measures/1,000 hh) | 6.41 |
| Median annual delivery, ECO4 era 2022 to 2025 (measures/1,000 hh) | 4.93 |
| Cross-LA persistence of intensity across waves (Pearson $r$) | 0.778 |
| Wave shift on IMD 2019 score (conditional on baseline fuel poverty) | $b = -0.287$ (se 0.085, p < 0.001) |
| Wave shift on baseline fuel-poverty rate 2019 | $b = +0.186$ (se 0.124, p = 0.134) |
| Joint model $F$ (shifter-relevance diagnostic; N = 296) | 5.9 |

Notes: The joint $F$ is the model $F$ of regressing each authority's ECO4-minus-ECO3 mean annual delivery shift on baseline fuel poverty and IMD, which is a relevance and confounding diagnostic for a candidate shifter, not a literal IV first-stage $F$. The shifter is weak and deprivation-linked; the exclusion restriction is not credible; no IV estimates are reported as causal (Section 5.5).

### Table A3. Event-study on the quartile contrast (Figure 3), retained as descriptive

| Term | Coefficient (pp) | se | p |
|---|---|---|---|
| $\text{top} \times \text{2019}$ | −0.351 | 0.341 | 0.304 |
| $\text{top} \times \text{2020}$ | +0.063 | 0.248 | 0.799 |
| $\text{top} \times \text{2021}$ | (base) | | |
| $\text{top} \times \text{2022}$ | +0.018 | 0.285 | 0.949 |
| $\text{top} \times \text{2023}$ | −1.949 | 0.258 | < 0.001 |
| $\text{top} \times \text{2024}$ | −3.692 | 0.276 | < 0.001 |
| Joint pre-trend $F$ (2019 and 2020 leads) | 1.11 | | 0.332 |

Notes: N = 888 (148 authorities × 6 LILEE years); LA and year fixed effects; SEs clustered by authority; $R^2 = 0.897$. The joint pre-trend $F$ over the 2019 and 2020 leads is the final row. Mean rates relative to 2021 by quartile (pp): top quartile −0.05 (2019), −0.05 (2020), 0.00 (2021), −0.08 (2022), −2.53 (2023), −4.76 (2024); bottom quartile +0.31, −0.12, 0.00, −0.10, −0.58, −1.07. Section 6.3 explains why this contrast is not read as support for a delivery effect.

### Table A4. Boundary harmonisation and coverage notes

| Item | Treatment in pipeline |
|---|---|
| 2019 reorganisations | Bournemouth+Christchurch+Poole → E06000058; five Dorset districts → E06000059; Suffolk Coastal+Waveney → E07000244; Forest Heath+St Edmundsbury → E07000245; Taunton Deane+West Somerset → (E07000246) → E06000066 |
| 2020 reorganisation | Four Buckinghamshire districts → E06000060 |
| 2021 reorganisations | Corby+East Northants+Kettering+Wellingborough → E06000061; Daventry+Northampton+South Northants → E06000062 |
| 2023 reorganisations | Allerdale+Carlisle+Copeland → E06000063; Barrow+Eden+South Lakeland → E06000064; seven North Yorkshire districts → E06000065; Mendip+Sedgemoor+South Somerset+Somerset West and Taunton → E06000066 |
| 2023 relabels | E08000038/E08000039 (Barnsley/Sheffield) mapped to E08000016/E08000019, following the Census TS041 extract (cosmetic) |
| Pre-2013/14 relabels (LIHC-year fuel-poverty editions only) | E06000048→E06000057 (Northumberland); E08000020→E08000037 (Gateshead); E07000097→E07000242 (East Hertfordshire); E07000100→E07000240 (St Albans); E07000101→E07000243 (Stevenage); E07000104→E07000241 (Welwyn Hatfield) |
| Harmonised geography | April-2023 lower-tier boundaries throughout; n = 296 authorities |
| Aggregation rules | Counts summed, rates recomputed; IMD average scores of merged authorities are unweighted predecessor means (approximately 10 authorities affected); audit hand-checks (Birmingham, Rutland, North Yorkshire) matched raw workbooks exactly |
| Possessions coverage | 2,657 of 2,664 authority-years (Isles of Scilly mostly absent; Melton 2020 and City of London 2023 missing on the mortgage side); MoJ predecessor and successor codes partition by quarter (verified), so post-mapping sums involve no double counting |
| MoJ raw file | 528,532 rows, 2003 to 2026Q1; claims by claimant type summed to authority-year |

### Table A5. The landlord decomposition under the same battery, with a per-margin verdict

| Outcome | Baseline TWFE | Excluding 2020 to 2021 moratorium | Plus $\text{region} \times \text{year}$ FE | Full battery | Full-battery verdict |
|---|---|---|---|---|---|
| Landlord (pooled) | −0.026 (p = 0.864) | −0.331 (p = 0.015) | +0.661 (p < 0.001) | +0.419 (p = 0.018) | survives; unexplained ($2.47\times$ ceiling) |
| Arrears-driven only | −0.223 (p = 0.017) | −0.485 (p < 0.001) | +0.113 (p = 0.347) | +0.076 (p = 0.566) | collapses; fragile |
| Accelerated (s.21) | +0.199 (p = 0.028) | +0.156 (p = 0.011) | +0.548 (p < 0.001) | +0.344 (p < 0.001) | survives; infeasible ($7.35\times$ ceiling) |
| Mortgage | −0.042 (p = 0.145) | −0.186 (p < 0.001) | +0.052 (p = 0.048) | +0.064 (p = 0.027) | survives; unexplained ($1.73\times$ ceiling) |

Notes: The battery is the same as Table 4 ($\text{region} \times \text{year}$ FE, $\text{IMD} \times \text{year}$, $\text{baseline fuel poverty} \times \text{year}$). The label fragile applies only to the arrears margin, which does not survive the battery. The final column states the ratio of the coefficient to the dilution feasibility ceiling of Section 6.5 computed at the population baseline. Because that ceiling scales with the treated group's own baseline, and the power calculation of Table 9 treats treated baselines of three to five times the population mean as plausible, only a ratio above 3 supports the infeasibility disposal. The section 21 margin clears it at 7.35; the pooled landlord and mortgage margins, at 2.47 and 1.73, do not, and the earlier verdict of infeasible is withdrawn for those two. Adding private-rented-share-by-year (Census 2021 TS054) does not absorb any of them: the section 21 coefficient moves from +0.344 to +0.345, against complete absorption of a calibrated pure-tenure coefficient of the same size, so the tenure explanation is refuted. Applying a single per-table label would reproduce the asymmetry of evidential standards the paper exists to criticise.

### Table A6. ECO scheme cost and levy per household

| Installation year | ECO cost (GB) | Per GB household-year |
|---|---|---|
| 2019 | £0.410bn | £14.41 |
| 2020 | £0.548bn | £19.28 |
| 2021 | £0.756bn | £26.61 |
| 2022 | £0.505bn | £17.76 |
| 2023 | £1.516bn | £53.34 |
| 2024 | £1.901bn | £66.90 |
| 2025 | £1.462bn | £51.46 |

Notes: Supplier-reported delivery plus administrative costs (HEE 2025 edition, table 5.1) over 28,415,721 GB households (HEE table 1.4, row K03000001). Mean 2023 to 2025 levy £57.23 per household-year; cumulative programme cost 2013 to 2025 £11.32bn. These are mean levy burdens across GB households; the incidence by income decile is in Table A7.

### Table A7. ECO levy incidence by disposable-income decile

| Decile | Mean disposable income (£/wk) | Energy expenditure (£/wk) | Energy as % of income | Levy % of income (flat) | Levy % of income (∝ consumption) |
|---|---|---|---|---|---|
| 1 (lowest) | 205 | 26.10 | 12.73 | 0.537 | 0.390 |
| 2 | 374 | 29.90 | 7.99 | 0.294 | 0.245 |
| 3 | 500 | 30.40 | 6.08 | 0.220 | 0.186 |
| 4 | 629 | 34.20 | 5.44 | 0.175 | 0.167 |
| 5 | 760 | 33.70 | 4.43 | 0.145 | 0.136 |
| 6 | 894 | 37.00 | 4.14 | 0.123 | 0.127 |
| 7 | 1,057 | 37.90 | 3.59 | 0.104 | 0.110 |
| 8 | 1,258 | 38.60 | 3.07 | 0.088 | 0.094 |
| 9 | 1,591 | 41.00 | 2.58 | 0.069 | 0.079 |
| 10 (highest) | 2,732 | 50.40 | 1.84 | 0.040 | 0.057 |

Notes: From ONS Family Spending workbook 1, financial year ending 2025, table 3.1 (detailed household expenditure by disposable-income decile, UK), against the £57.23 per-household-year levy (£1.101 per week). Under a flat per-household pass-through the levy takes 0.537% of the lowest decile's income and 0.040% of the highest, a ratio of 13.3; under a pass-through proportional to energy consumption it takes 0.390% and 0.057%, a ratio of 6.9. The levy is regressive under both assumptions because energy expenditure shares fall steeply with income (12.73% to 1.84%). These are band calculations under two bracketing assumptions, not an estimated incidence model, and sign the levy arm only; Family Spending is a UK series while the levy is GB-wide and the fuel-poverty outcome is England-only (Section 6.6).

### Table A8. The clean-controls coefficient over its derived specification family

Panel A. Three nested readings of "controls fixed before delivery". Every extreme is quoted with the cell that produced it. Coefficients and interval limits are pp per +100 cumulative ECO measures per 1,000 households.

| Reading | Cells | Extreme | Value | Winning cell (controls · treatment · window · weighting) |
|---|---|---|---|---|
| All pre-determined control subsets | 252 | min b | −4.9987 (se 1.1325, p 1.4 $\times$ 10$^{-5}$) | households · contemporaneous cumulative stock · 2021 to 2024 · household-weighted |
| | | max b | +2.7123 | deprivation · lagged cumulative stock · 2019 to 2022 · household-weighted |
| | | min L | −7.2185 | households · contemporaneous cumulative stock · 2021 to 2024 · household-weighted |
| | | max U | +4.2451 | deprivation · lagged cumulative stock · 2019 to 2022 · household-weighted |
| Section 5.2's clean controls (region and deprivation both present) | 72 | min b | −1.3814 (se 0.4658, p 0.0033) | deprivation + region · contemporaneous cumulative stock · 2021 to 2024 · household-weighted |
| | | max b | +1.0807 (se 0.4270, p 0.0119) | deprivation + region + households · lagged cumulative stock · 2019 to 2022 · household-weighted |
| | | min L | −2.2944 | deprivation + region · contemporaneous cumulative stock · 2021 to 2024 · household-weighted |
| | | max U | +1.9885 | deprivation + region + households · contemporaneous cumulative stock · 2019 to 2022 · household-weighted |
| Section 5.2's controls and this paper's lagged cumulative stock | 24 | min b | −1.1884 (se 0.3803, p 0.0020) | deprivation + region · lagged cumulative stock · 2021 to 2024 · household-weighted |
| | | min L | −1.9338 | deprivation + region · lagged cumulative stock · 2021 to 2024 · household-weighted |

Panel B. The window profile. Section 5.2's controls and this paper's own lagged cumulative stock, varying only the estimation window.

| Window | b, unweighted | p | b, household-weighted | p |
|---|---|---|---|---|
| 2019 to 2022 | +0.806 | 0.033 | +1.033 | 0.012 |
| 2019 to 2023 | +0.318 | 0.273 | +0.445 | 0.157 |
| 2019 to 2024 (published cell) | +0.075 | 0.694 | +0.129 | 0.526 |
| 2020 to 2023 | +0.091 | 0.744 | +0.229 | 0.468 |
| 2020 to 2024 | −0.147 | 0.388 | −0.114 | 0.544 |
| 2021 to 2024 | −0.963 | 0.005 | −1.188 | 0.002 |

Panel C. What a one-at-a-time star through the published cell would have reported.

| Space | Star cells reached | Star range | True range | True minimum outside the star by |
|---|---|---|---|---|
| 252 cells | 15 of 252 (5.95%) | [−1.4041, +0.8059] | [−4.9987, +2.7123] | 3.595 |
| 72 cells | 10 of 72 (13.9%) | [−0.9633, +0.8059] | [−1.3814, +1.0807] | 0.418 |

Notes: Dimensions and their levels are read off `code/v2/a2_interval.py` by static inspection, not supplied: 7 non-empty subsets of the pre-determined columns its own rule selects (region, deprivation score, household count), with region switching the fixed effects from authority-and-year to authority plus region-by-year; 3 treatment definitions surviving its own de-duplication test at 1e-10 (annual flow, contemporaneous cumulative stock, lagged cumulative stock); 6 window pairs of LILEE data years at least three apart; 2 weightings. Product $7 \times 3 \times 6 \times 2 = 252$; no combination is impossible, so all 252 are admissible and all 252 were estimated. The published cell (deprivation + region · lagged cumulative stock · 2019 to 2024 · unweighted) returns b = +0.0755, se = 0.1913, p = 0.6935, 95% interval [−0.2996, +0.4505], N = 1,776, 296 clusters, reproducing Table 4 row 5. Of the 252 cells, 97 are significantly negative at 5% and 92 have b at or below −0.87; of the 72, 8 are significantly negative, 8 have b at or below −0.87 and 19 have lower limits at or below −0.87; of the 24, 4 are significantly negative and all 4 are at or beyond −0.87. Section 8 states what this enumeration cannot see.
