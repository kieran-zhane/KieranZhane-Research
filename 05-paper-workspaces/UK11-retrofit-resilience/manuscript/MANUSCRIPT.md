# Retrofitting the Metric: What Britain's Energy-Efficiency Subsidies Do and Do Not Change

Target journal: Ecological Economics (fallback: Energy Economics)
Manuscript type: Full-length article
Status: G3 working draft, 15 July 2026. All results from `RESULTS.md` Rev 2 (independently audited; byte-identical reproduction) and `data/processed/analysis_summary.json`.

---

## Abstract

England measures fuel poverty with the Low Income Low Energy Efficiency (LILEE) indicator, under which a household is fuel-poor only if it both has a low income and lives in a dwelling below energy-efficiency Band C. The same government subsidises efficiency retrofits through the Energy Company Obligation (ECO), which upgrades exactly the dwelling attribute the indicator conditions on. We assemble a new panel of 296 English local authorities (2017–2025) linking 3.64 million ECO measures (recovered by differencing eight annual editions of delivery statistics) to official fuel-poverty rates, deprivation, and court possession claims. Three findings emerge. First, ECO is sharply targeted: delivery intensity correlates 0.70 with deprivation, and the most-deprived quintile received 3.5 times the least-deprived quintile's intensity; consistent with this, a raw cross-sectional gradient of −0.52 percentage points (pp) per 10 measures/1,000 households collapses to −0.06 under two baseline controls. Second, within local authorities, accumulated retrofit stock predicts lower official fuel poverty (−1.76 pp per additional 100 measures/1,000 households); a heterogeneity-robust group-time estimator corroborates this (post-onset ATT −0.76 pp, reaching −1.93 pp after four years, with insignificant pre-trends). Because LILEE is partly defined on efficiency, these are effects on the policy metric, not evidence of reduced hardship. Third, the hardship outcomes are null: possession claims show no detectable response. Retrofit subsidies move the indicator they are scored against; whether they relieve material hardship remains an open question for metric-based sustainability policy.

Visual abstract: `manuscript/visual_abstract.png`

## Highlights

- ECO delivery is strongly targeted: 3.5x gradient across deprivation quintiles
- +100 ECO measures per 1,000 households lowers official fuel poverty by 1.8 pp
- Heterogeneity-robust ATT confirms: −0.76 pp, growing to −1.9 pp after 4 years
- Cross-sectional gradient collapses from −0.52 to −0.06 pp under baseline controls
- Possession claims unchanged: the metric improves, hardship evidence does not

JEL codes: C23, D63, I32, I38, Q48

Keywords: fuel poverty; energy poverty; energy-efficiency retrofit; Energy Company Obligation; policy metrics; difference-in-differences

---

## 1. Introduction

Fuel poverty sits at the intersection of the two problems ecological economics cares most about: distribution and the material basis of well-being. Since Boardman's founding diagnosis that cold homes are produced by the conjunction of low incomes and inefficient dwellings [1], British policy has treated dwelling efficiency as the durable remedy, and the measurement of the problem has been repeatedly re-engineered around that view, most consequentially by the Hills Review [2] and most recently by the adoption of the Low Income Low Energy Efficiency (LILEE) indicator, under which a household in England is fuel-poor only if it both has a low residual income and lives in a dwelling whose fuel-poverty energy-efficiency rating (FPEER) is below Band C [3]. England's statutory fuel-poverty target is itself an efficiency target: as many fuel-poor homes as reasonably practicable are to reach Band C by 31 December 2030 [4], a commitment restated in the 2021 fuel-poverty strategy [5].

The main delivery vehicle for subsidised residential retrofit in Great Britain over the past decade has been the Energy Company Obligation (ECO), the latest in a line of supplier obligations that have carried British energy-efficiency policy since the 1990s [6]. Between January 2013 and December 2025, ECO delivered 3,641,293 measures (insulation, heating, and related upgrades) across the 296 English local authorities we study, with delivery increasingly concentrated, by design, on low-income and deprived areas. An obvious and important question is whether this large, sustained, targeted programme reduced fuel poverty and the material hardship it stands for.

This paper's starting point is that, under LILEE, the question splits in two; this split is the paper's central contribution. Because a household exits LILEE fuel poverty when its dwelling reaches Band C, an efficiency retrofit can remove a household from the official count partly by definition, whatever happens to its bills, budget, or hardship. The official indicator is, in the language of Goodhart's and Campbell's laws, a measure that has become a target [7,8,9]: the policy instrument (retrofit) acts directly on the measurement apparatus (the efficiency component of the indicator), so observing the indicator improve where retrofits land cannot, by itself, distinguish relieved hardship from reclassification. The distinction matters for policy evaluation anywhere administrative indicators embed the intervention's intermediate output, a feature that we argue is structural to efficiency-defined energy-poverty metrics generally. We therefore estimate two deliberately separated sets of effects: effects on the official fuel-poverty metric, which we interpret as movement in the policy target, and effects on an independent hardship outcome: county-court possession claims, the severe end of household financial distress and the outcome margin suggested by the emerging literature connecting dwelling efficiency to household finance [10].

We assemble a new open-data panel of 296 English lower-tier local authorities (April-2023 boundaries) over 2017–2025. Treatment is cumulative ECO delivery by local authority, recovered by differencing eight annual editions of the Household Energy Efficiency detailed tables, to our knowledge the first use of edition-differencing to construct annual local ECO flows. Outcomes are the official sub-regional fuel-poverty rate (LILEE for data years 2019–2024, the regression window) and mortgage and landlord possession claims per 1,000 households. Deprivation (IMD 2019) and baseline fuel poverty measure targeting.

Four results organise the paper. First, targeting is strong: cumulative ECO intensity correlates 0.70 with deprivation, and mean intensity rises monotonically from 57.0 measures per 1,000 households in the least-deprived quintile to 198.9 in the most-deprived, a 3.5× gradient. Any cross-sectional comparison of outcomes across retrofit intensity is therefore dominated by programme selection, and we show exactly that: a raw long-difference gradient of −0.52 percentage points (pp) per 10 measures/1,000 households collapses to −0.06 pp (p = 0.067) once baseline fuel poverty and deprivation are controlled. This collapse demonstrates directly that naive evaluations of targeted retrofit programmes mostly recover targeting. Second, within local authorities, the accumulated retrofit stock predicts the official metric: two-way fixed-effects (TWFE) estimates give −1.76 pp per additional 100 measures/1,000 households (p < 0.001). Third, we corroborate the TWFE estimate with a Callaway–Sant'Anna-style group-time design [11] around the onset of high-delivery episodes, because TWFE with a continuous, cumulative, staggered treatment is a weighted average of many two-by-two comparisons [12] with possibly negative weights [13]: the post-onset average treatment effect on the treated (ATT) is −0.757 pp (p = 0.005), growing to −1.93 pp four years after onset, with small and jointly insignificant pre-onset placebos. Fourth, the hardship outcomes are null: neither landlord nor mortgage possession claims respond detectably to retrofit intensity. We also assessed the ECO3→ECO4 rule change as an instrument and rejected it; the diagnostics are reported as a design lesson.

Our causal language is calibrated accordingly. The within-authority designs pass the pre-trend diagnostics available to them, and the heterogeneity-robust estimator agrees with TWFE in sign, significance, and dynamics; the results are therefore consistent with a causal effect of retrofit delivery on the official fuel-poverty metric. They are not evidence of reduced material hardship: on the only hardship margin observable in open data at this resolution, we find nothing. We present the possessions nulls as a finding rather than a failure: Britain's energy-efficiency subsidies change the number the policy is scored against, while the evidence that they change the financial position of poor households is, so far, absent at this level of observation.

The remainder of the paper proceeds as follows. Section 2 positions the contribution in three literatures. Section 3 describes the policy setting. Section 4 documents the data and harmonisation. Section 5 sets out the designs. Section 6 reports results, Section 7 discusses implications for metric-based sustainability policy in the Warm Homes Plan era, Section 8 states limitations, and Section 9 concludes.

## 2. Literature

### 2.1 Measuring energy poverty, and what indicators do

A long measurement literature documents that who counts as fuel-poor depends heavily on the definition chosen. The Hills Review's replacement of the "10% of income" indicator with the Low Income High Costs (LIHC) dual indicator re-drew the population of the fuel-poor [2]; Moore showed that reasonable definitional variants produce materially different headcounts and profiles [14]; Thomson et al. and Bouzarovski and Petrova argue that no single indicator captures the underlying deprivation, which is multidimensional and dynamic [15,16]. Middlemiss's critique of the LIHC re-definition (that the change in measurement reframed the problem itself, shrinking its apparent scale and redirecting attention) is the closest antecedent of our argument [17]. Robinson et al. demonstrate that different indicators generate different geographies of English fuel poverty, which matters directly for spatially targeted delivery [18]. Deller et al. show that official indicators overlap only weakly with each other and with households' own reports of being unable to afford energy [19], evidence that administrative classification and experienced hardship are distinct phenomena. The hardship itself is well documented: cold homes damage physical and mental health [20], energy insecurity is a material and social condition rather than an accounting category [21], and poor households trade heating against food when cold shocks hit [22,23].

The 2019 move from LIHC to LILEE sharpened the measurement issue in a specific way that has not, to our knowledge, been examined empirically: LILEE conditions membership on the dwelling's efficiency band, so the indicator is mechanically sensitive to the government's own retrofit instrument. Under LIHC, retrofits affected the indicator through modelled costs; under LILEE, a dwelling crossing Band C removes its household from the count outright [3]. This inserts the intervention's intermediate output into the outcome's definition, an instance of the reflexivity that Goodhart, Campbell, and Strathern describe for targets and social indicators [7,8,9]. Our contribution to this literature is to quantify, with a national delivery programme, how strongly the official metric responds to the instrument it embeds, while independently testing a hardship margin the metric does not embed.

### 2.2 Evaluating retrofit programmes

The programme-evaluation literature on subsidised residential retrofit is dominated by energy-use outcomes. The benchmark experimental study, the Michigan Weatherization Assistance Program evaluation, found realised energy savings well below engineering projections [24], one instance of the broader "energy-efficiency gap" debate about ex-ante versus ex-post returns [25]. Part of the shortfall may be behavioural, though Fowlie et al. find no temperature rebound in their own sample [24]. Where it does occur, part of the efficiency improvement is taken as warmer homes rather than lower bills: the direct rebound effect, which Sorrell et al. put at generally below 30% for OECD household energy services [26]. Something of the kind is documented in English retrofit programmes directly, where insulation cut space-heating fuel consumption by 10–17% but a new, theoretically more efficient gas central-heating system produced no significant consumption reduction once higher internal temperatures were accounted for [27]. UK-specific ex-post evaluations at area level find positive but heterogeneous energy savings from large retrofit schemes, and not uniformly smaller than predicted: Webber et al. find the Kirklees Warm Zone scheme outperformed its predictions, with smaller performance gaps and rebound than commonly assumed, and savings that tracked predictions in lower-income areas while exceeding them in middle- and higher-income ones [28]; Adan and Fuerst find cavity-wall insulation cut annual gas consumption by 10.5% and measure bundles by up to 13.3% [29]. Assessments of English fuel-poverty programmes are correspondingly mixed: Sovacool's evaluation of Warm Front credits it with reducing fuel poverty and delivering large per-household gains while drawing lessons on eligibility and targeting [30], whereas Rosenow and Eyre's post mortem of the Green Deal documents outright policy failure and the instability of British retrofit design [31]. For fuel-poor households, comfort-taking is arguably the intended welfare gain, a point we return to when interpreting our null hardship results.

What this literature rarely evaluates is the official poverty classification itself as the outcome. Yet in England the classification is the statutory objective [4], budget allocations and political claims are scored against it, and, since 2019, it is definitionally coupled to the retrofit instrument. Our panel provides, to our knowledge, the first delivery-linked estimates of how ECO moves the official LILEE rate, explicitly framed as an effect on the metric.

### 2.3 Dwelling efficiency and household finance

A newer strand connects dwelling energy efficiency to household financial outcomes. Guin et al. show, in UK mortgage micro-data, that loans against energy-efficient properties are less frequently in arrears, robust to income and loan-to-value controls [10]; Kaza et al. find substantially lower default odds for efficient homes in the United States [32], and Billio et al. replicate the association for the Netherlands [33]. All three are careful to note the evidence is correlational: efficient-dwelling occupants may differ unobservably. The natural next question is whether subsidised retrofit, which changes efficiency for a policy-selected population, causally improves household financial resilience; the literature offers no answer. Our area-level possessions design is a first, admittedly coarse, test of this question: possession claims are the severe end of the arrears distribution, observable in full administrative census at local-authority level. The null we find bounds what area-level open data can currently show, and motivates the household-level companion study we outline in Section 8.

### 2.4 Econometrics of staggered, cumulative treatments

Our setting (continuous treatment intensity, accumulating stock, staggered timing) is exactly where TWFE estimates are hardest to interpret: under heterogeneous or dynamic effects the TWFE coefficient aggregates many two-by-two comparisons, some with negative weights [12,13], and continuous-dose designs require stronger assumptions still [34]. We follow the modern prescription: report TWFE for comparability, then corroborate with a group-time ATT design in the spirit of Callaway and Sant'Anna, using never-treated controls and a transparent binarisation of treatment onset [11]. We also heed Roth's warning that passing pre-trend tests is weak evidence in itself [35]: we report the tests, note their power limits against slow-moving confounders, and calibrate claims accordingly.

## 3. Policy setting

The Energy Company Obligation obliges large GB energy suppliers to fund efficiency measures in homes, with costs recovered through energy bills; it has run in phases since January 2013 (ECO1–ECO2/2t: 2013–2018), each phase re-weighting sub-obligations and eligibility [6]. Two phases dominate our window. ECO3 (December 2018 – March 2022) was, for the first time, dedicated entirely to the Affordable Warmth / Home Heating Cost Reduction Obligation: measures had to benefit low-income, fuel-poor, or vulnerable households, identified mainly through receipt of means-tested benefits [36]. ECO4 (April 2022 – March 2026, roughly £1 billion per year) tightened targeting again: eligible homes must be in EPC bands D–G, eligibility runs through means-tested benefits with up to 50% of the obligation deliverable through local-authority "flexible eligibility" referrals, and a whole-house minimum-improvement requirement obliges deep rather than single-measure retrofits [37,38]. The Great British Insulation Scheme (April 2023 – 31 March 2026) runs alongside ECO4 as a mainly single-measure insulation scheme [39]; it is not part of our treatment variable, which counts ECO measures only. The short-lived Green Homes Grant voucher scheme (September 2020 – March 2021) delivered 49,355 measures across English local authorities before closing, far below plan [40]; it enters our data only as a static cross-sectional control total.

Since the 2021 strategy, England's official fuel-poverty indicator is LILEE: a household is fuel-poor if (i) its dwelling's fuel-poverty energy-efficiency rating is below Band C and (ii) its residual income, after housing costs and modelled energy needs, falls below the poverty line [3,5]. Both the indicator and the statutory 2030 target [4] are therefore defined on the same dwelling attribute that ECO4 requires suppliers to upgrade. The sub-regional statistics we use as the outcome are model-based small-area estimates: household-level fuel-poverty status is predicted from a small set of static dwelling and household attributes and constrained to published regional totals [41]. The outcome is thus coupled to treatment definitionally, through the Band C threshold. A second, looser channel runs through the estimation itself: the small-area model's own predictors are static attributes (tenure, dwelling age, dwelling type, household composition, Mosaic classification, region) that retrofit does not change, so LA-level movement enters through the regional totals to which the estimates are constrained (totals that do embed measured efficiency improvement) and through the model's annual re-estimation [41]. We keep the definitional coupling in view throughout and label all fuel-poverty estimates as effects on the official metric.

ECO4 and GBIS end in March 2026. Their successor, the Warm Homes Plan (published 21 January 2026), commits £15 billion to upgrade up to five million homes by 2030 and to lift up to a million families out of fuel poverty, with capital grants for low-income households and loans for others [42]. Evaluation architecture for that programme is being designed now; our results speak directly to which indicators it should and should not be scored against.

## 4. Data

Table 1 summarises sources, licences, and coverage. All data are open; the full download manifest (URLs, dates, SHA-256 checksums) is in `data/raw/MANIFEST.md`, and the panel is rebuilt end-to-end by four scripts (`code/01_download.py` … `04_figures.py`). An independent audit reproduced every processed file and figure byte-identically and re-verified the external anchors against freshly downloaded gov.uk files (`audit/AUDIT.md`).

Table 1. Data sources, provenance, and coverage after cleaning.

| Dataset | Source (licence) | Coverage after cleaning |
|---|---|---|
| ECO measures by LA (cumulative, per edition) | DESNZ Household Energy Efficiency detailed reports, 8 annual editions 2018–2025 [43] (OGL v3.0) | 296 England LADs (April-2023 boundaries) × 8 year-ends (Dec 2018–Dec 2025); 2,368 rows |
| ECO annual delivery flows | First differences of the above | 296 LADs × 7 years (2019–2025); 2,072 rows; 1 negative cell (0.05%) floored at 0 |
| Sub-regional fuel poverty | DESNZ editions 2019–2026 (data years 2017–2024) [41,44] (OGL v3.0) | 296 LADs × 8 data years; 2,368 rows; LIHC metric 2017–18, LILEE 2019–24, tagged and never spliced |
| Possession claims by LA | MoJ Mortgage and Landlord Possession statistics, Q1 2026 CSV bundle [45] (OGL v3.0) | 2,657 of 2,664 LA-years 2017–2025 (Isles of Scilly mostly absent; Melton 2020 and City of London 2023 missing on the mortgage side) |
| Deprivation | MHCLG English IMD 2019, File 10 LA summaries [46] (OGL v3.0) | 296 LADs (average score) |
| Households denominator | ONS Census 2021 table TS041 via Nomis [47] (OGL v3.0) | 296 England LADs |
| Green Homes Grant vouchers | DESNZ final voucher release, Oct 2022, Table 2.3 [48] (OGL v3.0) | 49,355 measures across England LADs (static) |
| Merged analysis panel | `data/processed/analysis_panel.csv` | 2,664 rows = 296 LADs × 9 years (2017–2025) |

The treatment variable is edition-differenced ECO delivery. DESNZ publishes ECO delivery by local authority only as cumulative counts of measures installed since January 2013, one snapshot per annual detailed-report edition ("Total ECO measures installed", table T3.4/T1.4 depending on edition). We recover annual delivery flows as first differences of successive editions' cumulative counts, giving year-end-to-year-end flows for 2019–2025. The method has a known cost: publication revisions land in the year they are published rather than the year the measure was installed, and scheme-phase boundaries (ECO3 ends March 2022; ECO4 starts April 2022) misalign with calendar-year flows by one quarter; this misalignment attenuates, rather than manufactures, any ECO3/ECO4 contrast. Revisions are almost nonexistent: exactly one of 2,072 LA-year cells is negative (Oxford 2019, −2 measures; 0.05% of cells), which we floor at zero. Two external anchors validate the construction exactly: our 296-LA sum of cumulative measures to December 2025 equals the published England row of the March-2026 edition (3,641,293), and the England annual flows recovered by differencing are 179,127 (2019; 179,129 after flooring the single negative cell), 278,988 (2020), 345,522 (2021), 124,053 (2022), 216,819 (2023), 277,149 (2024), and 206,946 (2025) (Appendix Table A1). Intensities are expressed per 1,000 Census-2021 households; the denominator is held fixed across years so that intensity variation reflects measure counts rather than denominator drift (a disclosed limitation: differential household growth 2013–2025 slightly distorts intensity levels across LAs; within-LA identification limits but does not remove this).

The first outcome is the official fuel-poverty rate. The sub-regional fuel-poverty statistics provide LA-level counts of households and fuel-poor households per data year. Data years 2017–2018 use the LIHC metric and 2019–2024 use LILEE; the two are tagged and never spliced, and all regressions use LILEE years only (2019–2024, a balanced 296 × 6 panel). Rates are recomputed from summed counts after boundary harmonisation. Our aggregated England rate for 2024 reproduces the published national figure exactly (2,472,012 / 24,845,794 = 9.95%). These LA figures are model-based small-area estimates [41]; we defer the interpretive consequences to Sections 5 and 8.

The second outcome is possession claims. From the MoJ quarterly LA-level file (528,532 raw rows, 2003–2026Q1) we sum court claims by claimant type to LA × calendar year: mortgage claims, and landlord claims (private + social + accelerated). Claims, the entry point of the possession process, are the widest-coverage severe-distress measure. Coverage is 2,657 of 2,664 LA-years (the Isles of Scilly are mostly absent; Melton 2020 and City of London 2023 are missing on the mortgage side).

Boundary harmonisation is required because English local government was reorganised repeatedly across our window (2019: Bournemouth-Christchurch-Poole, Dorset, East/West Suffolk, Somerset West and Taunton; 2020: Buckinghamshire; 2021: North and West Northamptonshire; 2023: Cumberland, Westmorland and Furness, North Yorkshire, Somerset). Every source is mapped to April-2023 lower-tier boundaries (n = 296) with an explicit predecessor→successor code map (Appendix Table A4): counts are summed and rates recomputed; IMD average scores for merged authorities are unweighted means of predecessors. Two further code families are handled: the 2023 GSS relabels of Barnsley and Sheffield (the panel carries the pre-relabel codes E08000016/E08000019, following the Census TS041 extract; newer sources' E08000038/E08000039 are mapped onto them, a cosmetic 1:1 relabel), and six pre-2013/14 relabels used only by the two LIHC-year fuel-poverty editions (Northumberland, Gateshead, East Hertfordshire, St Albans, Stevenage, Welwyn Hatfield), added after the audit so that the fuel-poverty join is complete at 296 LADs in all eight data years. The audit hand-checked the harmonisation cell-by-cell for Birmingham, Rutland, and the seven-district North Yorkshire aggregation against the raw workbooks, and verified that predecessor and successor codes never co-occur within any annual snapshot (no double counting).

This work contains public sector information licensed under the Open Government Licence v3.0 (DESNZ Household Energy Efficiency statistics; DESNZ sub-regional fuel poverty statistics; MoJ Mortgage and Landlord Possession statistics; MHCLG English Indices of Deprivation 2019; DESNZ Green Homes Grant voucher statistics). Census TS041: Source: Office for National Statistics licensed under the Open Government Licence v.3.0.

## 5. Methods

The design is ecological: all quantities are local-authority aggregates, and area-level associations need not hold at household level [49]. Throughout, we distinguish two estimands. Effects on the official fuel-poverty metric capture movement in the LILEE indicator, the statutory policy target, which responds to retrofits by definition through the Band C threshold [3], and which is measured by a small-area model whose LA-level estimates are constrained to regional totals that themselves embed efficiency improvement [41]. Effects on hardship are estimated only from the possessions outcomes, which have no definitional coupling to efficiency. No fuel-poverty coefficient in this paper is interpreted as hardship relief.

The first design is two-way fixed effects (TWFE). For LA *i* in LILEE data year *t* (2019–2024):

$$fp_{it} = \beta \cdot \mathrm{ECOstock}_{i,t-1} + \alpha_{i} + \gamma_{t} + \varepsilon_{it} \qquad (1)$$

where fp is the official fuel-poverty rate (%), ECOstock is cumulative ECO measures per 1,000 households at the December preceding data year *t* (scaled per 100 measures/1,000 households), α_i and γ_t are LA and year fixed effects, and standard errors are cluster-robust by LA (296 clusters). Year effects absorb national shocks, including the large national fuel-poverty movements of 2023–24 driven by energy prices and stock-wide efficiency trends, so identification is cross-LA within year. Variants replace the stock with the lagged one-year flow, and add a lead (next year's flow) as a placebo; because delivery is highly persistent across waves (r = 0.778), the flow-based lead test has limited power against slow-moving targeting-on-trends, so we do not rely on it.

The second design is a long difference. Across the ECO4 era we regress the change in the official rate 2021→2024 on ECO delivery intensity summed over 2022–2024 (per 10 measures/1,000 households), first raw, then adding the 2021 baseline rate and IMD score (N = 296, robust SEs). The comparison of the two coefficients is itself a result: it quantifies how much of the cross-sectional association is targeting and mean reversion.

The third design is a heterogeneity-robust group-time design. TWFE with a continuous, cumulative, staggered-intensity treatment is a weighted average of many 2×2 comparisons with possibly negative weights, and mixes short- and long-run responses [12,13,34]. As a robust check we binarise treatment as the onset of a high-delivery episode: an LA is treated from the first LILEE-era year (2019–2024) in which its annual ECO flow reaches the pooled 75th percentile (10.26 measures per 1,000 households). Group-time ATTs are estimated Callaway–Sant'Anna-style [11] against never-treated controls: for onset cohort *g* at year *t* ≥ *g*, ATT(g,t) compares outcome changes from the base year *g*−1 between cohort *g* and never-treated LAs; pre-onset placebos use short differences. Cohorts are 2020 (43 LAs), 2021 (27), 2023 (7), and 2024 (10); 158 LAs are never-treated; 51 LAs already high-delivery in 2019 are excluded as always-treated (no pre-period). Group-size-weighted aggregation gives an overall post-onset ATT and an event-time profile e = t − g from −4 to +4. Inference uses an LA-clustered bootstrap (B = 999, seed 11), including a joint Wald test that all pre-onset placebo ATTs are zero.

For transparency we also present an event-style quartile contrast: we plot the official rate, normalised to 2021, for the top versus bottom quartile of ECO4-era delivery intensity (Figure 3), and estimate the corresponding event-study regression on the quartile subsample (N = 888; LA and year fixed effects; interactions of top-quartile status with years 2019, 2020, 2022, 2023, 2024; 2021 base; cluster-robust SEs), with a joint F-test of the two pre-2022 leads. Following Roth [35], we treat passed pre-trend tests as necessary, not sufficient: high-delivery LAs are more deprived, and the national 2023–24 fall in the official rate may itself be steeper in inefficient-stock areas, so the contrast is descriptive support for the panel estimates rather than standalone causal proof.

Finally, we assessed and rejected an instrument, which we report as a design lesson. The ECO3→ECO4 rule change (benefits-list changes, EPC D–G restriction, whole-house requirement) shifted delivery (median annual intensity fell from 6.41 to 4.93 measures per 1,000 households), and we assessed the wave-to-wave shift as an instrument for retrofit intensity. It fails on both relevance and exclusion. Relevance is weak: regressing each LA's delivery shift on baseline (2019) fuel poverty and IMD gives a joint model F of 5.9, a shifter-relevance diagnostic (not a literal IV first-stage F, which would regress treatment on an excluded instrument). Exclusion fails decisively: the shift loads on deprivation (b = −0.287, p < 0.001, conditional on baseline fuel poverty; baseline fuel poverty b = +0.186, p = 0.134), and deprivation directly predicts fuel-poverty dynamics through mean reversion and differential energy-price exposure. A deprivation-linked shifter cannot be excluded from the outcome equation, so no IV estimates are reported as causal (full diagnostics in Appendix Table A2). The lesson for the retrofit-evaluation literature is that eligibility-rule changes in targeted programmes re-target by construction, and re-targeting is exactly what exclusion restrictions cannot absorb. Identification in this paper therefore rests on the within-LA designs, with the selection analysis stated first.

## 6. Results

### 6.1 Selection first: ECO delivery tracks deprivation

Figure 1 shows the distribution of cumulative ECO delivery intensity (January 2013 – December 2025) across the 296 local authorities, coloured by IMD quintile. The median authority received 103 measures per 1,000 households; the maximum is Bradford at 602 and the minimum is the Isles of Scilly at 0. The most-deprived quintile dominates the upper tail.

![](figures/Figure_1.png)

Figure 1. Cumulative ECO delivery intensity across England local authorities. Ranked distribution of cumulative ECO measures per 1,000 households (January 2013 – December 2025) for 296 local authority districts (April-2023 boundaries), coloured by English IMD 2019 quintile. Median 103; maximum Bradford, 602; minimum Isles of Scilly, 0. The most-deprived quintile dominates the upper tail: ECO targeting by design. (`figures/Figure_1.png`)

Table 2 quantifies the targeting on the cross-section of cumulative delivery to December 2021 (pre-ECO4). Intensity correlates r = 0.70 with the IMD 2019 average score and r = 0.51 with the baseline (2019, LILEE) fuel-poverty rate; mean intensity rises monotonically across deprivation quintiles from 57.0 to 198.9 measures per 1,000 households, a 3.5× gradient. As descriptive equity evidence, this indicates that the subsidy reached deprived areas at several times the rate of affluent ones. For evaluation, the implication is that outcomes cannot be compared across delivery intensity without accounting for selection.

Table 2. ECO delivery is targeted at deprived areas (cross-section of 296 LADs, cumulative ECO measures per 1,000 households to December 2021).

| Quantity | Value |
|---|---|
| Pearson r, IMD 2019 average score | 0.697 |
| Pearson r, baseline fuel-poverty rate (2019, LILEE) | 0.508 |
| Mean intensity, IMD quintile Q1 (least deprived) | 57.0 |
| Q2 | 76.5 |
| Q3 | 88.4 |
| Q4 | 119.0 |
| Q5 (most deprived) | 198.9 |
| Q5/Q1 ratio | 3.5 |

The long difference quantifies this selection problem. Regressing the 2021→2024 change in the official rate on ECO4-era delivery intensity gives −0.523 pp per 10 measures/1,000 households raw (robust se 0.082, p < 0.001, R² = 0.378, N = 296); adding just the 2021 baseline rate and the IMD score collapses the coefficient by nearly an order of magnitude to −0.060 (se 0.033, p = 0.067, R² = 0.867) (Table 3; Figure 2). Most of the raw cross-LA association is programme targeting plus mean reversion. The residual association stays negative but is only marginally significant; this is the conservative estimate we use when describing cross-sectional evidence.

Table 3. Long difference over the ECO4 era: Δ official fuel-poverty rate 2021→2024 on delivery intensity (N = 296; robust SEs in parentheses).

| | (1) Raw | (2) + baseline controls |
|---|---|---|
| ECO4-era intensity (per 10 measures/1,000 hh) | −0.523*** (0.082) | −0.060† (0.033) |
| Baseline fuel-poverty rate 2021 | | yes |
| IMD 2019 average score | | yes |
| R² | 0.378 | 0.867 |

Notes: Outcome in percentage points (LILEE). *** p < 0.001, † p < 0.10. Column (2) is the paper's preferred cross-sectional estimate.

![](figures/Figure_2.png)

Figure 2. Retrofit intensity and subsequent change in the official fuel-poverty metric. Binned scatter (20 equal-count bins) of ECO measures per 1,000 households delivered 2022–2024 against the change in LILEE fuel-poverty rate 2021→2024, across 296 local authorities. Panel (a), raw: slope −0.052 pp per measure/1,000 households (robust se 0.008). Panel (b), residualised on the 2021 fuel-poverty rate and IMD 2019 score: slope −0.006 (robust se 0.003). The gradient collapses by roughly a factor of nine under two baseline controls: cross-sectional comparisons of targeted programmes mostly recover targeting. (`figures/Figure_2.png`)

### 6.2 Within-authority estimates: the official metric moves

Table 4 reports the TWFE estimates on the balanced LILEE panel (296 LADs × 2019–2024). The headline specification (column 1) associates a 100-measures-per-1,000-households increase in the lagged cumulative retrofit stock with a 1.76 pp lower official fuel-poverty rate (se 0.315, p < 0.001). We state the interpretation alongside the estimate: because LILEE is defined on sub-Band-C efficiency, part of this coefficient is the metric responding to efficiency upgrades by construction. It is evidence that ECO moves the policy metric; it is not, by itself, evidence of reduced hardship.

Single-year flows are too noisy to detect (column 2: +0.012, p = 0.135): the association operates through the accumulated stock, as expected if measure-by-measure upgrades shift dwellings across the Band C threshold cumulatively. The lead placebo (column 3) is small and insignificant (−0.008, p = 0.355), with the caveat already noted that a flow-based lead test has limited power against persistent targeting.

Table 4. Two-way fixed effects: official fuel-poverty rate (LILEE, pp) on lagged ECO delivery, 2019–2024. LA and year fixed effects; SEs clustered by LA (296 clusters).

| | (1) Stock | (2) Flow | (3) Lead placebo |
|---|---|---|---|
| Cumulative ECO, Dec of t−1 (per 100 measures/1,000 hh) | −1.759*** (0.315) | | |
| Annual flow, t−1 (per measure/1,000 hh) | | +0.012 (0.008) | +0.014 (0.009) |
| Annual flow, t+1 (per measure/1,000 hh) | | | −0.008 (0.009) |
| N | 1,776 | 1,480 | 1,184 |
| R² | 0.858 | 0.877 | 0.909 |

Notes: *** p < 0.001. Column (3) includes both the lead (placebo) and lagged flow. All coefficients are effects on the official metric (see Section 5).

The heterogeneity-robust design corroborates. Binarising treatment as the onset of a high-delivery episode and estimating group-time ATTs against never-treated controls (Section 5) yields an overall post-onset ATT of −0.757 pp (bootstrap se 0.267, p = 0.005). The event-time profile (Table 5) shows the effect on the metric growing as measures accumulate: −0.22 pp at onset, −1.26 pp at e = +3, −1.93 pp at e = +4. Pre-onset placebos are small (the largest is −0.37 pp at e = −1) and jointly insignificant (Wald = 2.95, df = 4, p = 0.566). Sign, significance, and dynamics all match the TWFE stock estimate; the agreement between a continuous-stock TWFE and a binarised-onset group-time design is the paper's main internal-validity result for the metric outcome.

Table 5. Group-time ATT estimates (Callaway–Sant'Anna-style, never-treated controls): official fuel-poverty rate, pp. LA-clustered bootstrap SEs (B = 999).

| Event time e | ATT (pp) | Bootstrap se |
|---|---|---|
| −4 | −0.04 | 0.21 |
| −3 | +0.04 | 0.24 |
| −2 | −0.09 | 0.42 |
| −1 | −0.37 | 0.25 |
| 0 | −0.22 | 0.16 |
| +1 | −0.48 | 0.26 |
| +2 | −0.51 | 0.38 |
| +3 | −1.26 | 0.36 |
| +4 | −1.93 | 0.48 |
| Overall post-onset ATT | −0.757 | 0.267 (p = 0.005) |
| Joint pre-onset Wald (df 4) | 2.95 | p = 0.566 |

Notes: Treatment onset = first LILEE-era year with annual flow ≥ pooled 75th percentile (10.26 measures/1,000 hh). Cohorts: 2020 (43 LAs), 2021 (27), 2023 (7), 2024 (10); never-treated 158; 51 always-treated (2019) excluded.

Figure 3 shows the corresponding raw contrast: official fuel poverty, normalised to 2021, for the top versus bottom quartile of ECO4-era delivery. Pre-2022 paths are approximately flat and parallel relative to the post-2022 divergence (the bottom-quartile path swings 0.43 pp over 2019–21, about a tenth of the later top-quartile divergence); after ECO4 begins, the top quartile falls 4.76 pp by 2024 against 1.07 pp for the bottom quartile. The formal event study on the quartile subsample (Appendix Table A3) confirms: leads are individually and jointly insignificant (top × 2019 = −0.351, p = 0.304; top × 2020 = +0.063, p = 0.799; joint pre-trend F = 1.11, p = 0.332), while lags are large and precise (top × 2023 = −1.949, p < 0.001; top × 2024 = −3.692, p < 0.001). We repeat the standing caveat: high-delivery areas are more deprived, and the national 2023–24 fall in the official rate may be steeper in inefficient-stock areas for reasons unrelated to ECO, so this contrast is descriptive support for the panel estimates, not standalone causal proof.

![](figures/Figure_3.png)

Figure 3. Official fuel poverty around the ECO4 rollout. Mean LILEE fuel-poverty rate relative to 2021 for the top versus bottom quartile of ECO4-era delivery intensity, data years 2019–2024, with the ECO4 start (April 2022) marked. Pre-2022 paths are approximately flat and parallel relative to the post-2022 divergence; joint pre-trend F = 1.11 (p = 0.332). By 2024 the top quartile is 4.76 pp below its 2021 level against 1.07 pp for the bottom quartile. Descriptive support for the panel estimates (see Section 6.2 caveats). (`figures/Figure_3.png`)

### 6.3 The hardship test: possession claims do not move

Table 6 reports the same TWFE design on the hardship outcomes over 2019–2025. Neither margin responds. Landlord possession claims per 1,000 households are flat in retrofit stock (−0.025, se 0.148, p = 0.864); mortgage claims are negative but far from significance (−0.042, se 0.029, p = 0.145). Since Section 6.2's metric outcome is partly mechanical, these nulls are the paper's only direct evidence on household financial distress, and they do not show a resilience benefit.

Table 6. Two-way fixed effects: possession claims per 1,000 households on lagged cumulative ECO intensity, 2019–2025. LA and year fixed effects; SEs clustered by LA.

| | (1) Landlord claims | (2) Mortgage claims |
|---|---|---|
| Cumulative ECO, Dec of t−1 (per 100 measures/1,000 hh) | −0.025 (0.148) | −0.042 (0.029) |
| p | 0.864 | 0.145 |
| N | 2,066 | 2,064 |
| R² | 0.843 | 0.863 |

Notes: Landlord = private + social + accelerated claims. Sample: 2,072 LA-years less Isles of Scilly (6 landlord / 6 mortgage LA-years), Melton 2020 and City of London 2023 (mortgage side).

Three readings are consistent with these nulls, and we are explicit that the design cannot separate them. First, retrofits may genuinely not reduce severe financial distress on this horizon, plausibly because efficiency gains are taken partly as warmth rather than cash [26,27]: a real welfare gain for cold households, but one that does not pass through household budgets to arrears and courts. Second, effects may exist but be too small or too concentrated (possession claims are rare events, and treated households are a minority of any LA's stock) for an area-level reduced form to detect; the mortgage-claims confidence interval does not exclude modest beneficial effects. Third, possession claims are the extreme tail of distress; earlier margins (energy arrears, payment plans, disconnection) are unobservable in open LA-level data. What the nulls do establish is an asymmetry that is the paper's core empirical fact: the official metric responds strongly and robustly to retrofit delivery, and the best available independent hardship measure does not respond at all.

## 7. Discussion

### 7.1 Metric versus hardship: a Goodhart problem built into the indicator

Our headline estimates indicate that Britain's principal retrofit subsidy moves the indicator by which Britain defines the problem. Under LILEE, that statement is closer to tautology than to evaluation: dwellings pushed to Band C carry their households out of the official count by definition [3], and the sub-regional outcome series is a modelled estimate constrained to regional fuel-poverty totals that themselves move with the national efficiency of the stock [41]. The measurement literature has long argued that indicator choice changes the apparent size and geography of fuel poverty [2,14,17,18]; our results extend that argument dynamically: indicator choice also changes what interventions appear to achieve. An efficiency-defined poverty metric scores an efficiency subsidy on its intermediate output, not on its welfare outcome: Goodhart's and Campbell's laws operate here not through gaming but through the arithmetic of the indicator's definition [7,8].

We stress what this argument does and does not claim. It does not claim the LILEE improvements are illusory: raising cold homes to Band C is precisely what the statutory strategy intends, the 2030 target is written in those terms [4], and the CS-style event profile (effects deepening from −0.22 to −1.93 pp as measures accumulate, with clean pre-trends) is what a genuinely effective delivery programme should produce on such a metric. It claims that the metric's improvement is uninformative about hardship, and that the two have empirically decoupled in our panel: on the only independent hardship margin observable at this resolution, seven years of targeted delivery left no detectable response. A falling fuel-poverty headcount alongside unchanged payment distress is the pattern an efficiency-defined indicator permits, and the pattern that indicators anchored in experienced deprivation [19,21] are designed to detect.

### 7.2 Successful targeting and its consequences for evaluation

The distributional side of the evaluation is unambiguous: a 3.5× delivery gradient across deprivation quintiles and a 0.70 correlation with IMD mean that the obligation mechanism steered private delivery capital toward deprived areas, a nontrivial achievement given the documented targeting and delivery difficulties of earlier British schemes [30,31]. The same targeting, however, invalidates naive evaluation: the collapse of the raw −0.52 pp cross-sectional gradient to −0.06 under two baseline controls quantifies the selection bias in direct comparisons of delivery intensity with outcomes. Published assessments of area-based programmes routinely make such comparisons. The collapse also disciplines our own within-LA estimates: designs that pass their pre-trend diagnostics can still harbour slow-moving targeting-on-trends [35], which is why we characterise even the corroborated metric effect as "consistent with a causal effect on the official metric" and claim no more.

### 7.3 Implications for the Warm Homes Plan era

The policy relevance is immediate. ECO4 and GBIS expire in March 2026; the Warm Homes Plan commits £15 billion to upgrade up to five million homes by 2030 [42], and its success will, by default, be scored against LILEE and the Band C statutory target [4]. The plan sets the goal of lifting up to a million families out of fuel poverty by 2030 [42], a target denominated in the metric this paper shows to be partly definitional in the retrofit instrument. Our results imply three design recommendations for that evaluation architecture. First, dual-track reporting: progress on the official metric should be published alongside independent hardship indicators (energy arrears, prepayment self-disconnection, court possession actions, and self-reported inability to keep warm) so that mechanical progress and material progress can be distinguished in real time; the weak overlap between administrative and experienced measures [19] makes this essential. Second, delivery-linked measurement: the LILEE small-area model should publish treated-stock counts as a by-product, so that the definitional component of measured fuel-poverty falls (dwellings crossing Band C) can be decomposed from income-side movements, a decomposition our open-data design cannot perform but the department's microdata can. Third, bill-and-budget evaluation: the household-finance margin on which retrofit subsidies are increasingly justified [10,32,33] should be tested against realised financial outcomes for treated households, not inferred from efficiency correlations; our area-level nulls set the current bound of what open data show, and Section 8 outlines the registered-data companion study that can extend beyond it.

## 8. Limitations

First, the design is ecological: all estimates are local-authority aggregates, and no household-level effect follows from them [49]. The possessions nulls, in particular, bound area-level reduced forms, not household experiences: treated households are a minority within any LA, and dilution alone could mask household-scale effects. A household-level companion study is planned using Understanding Society (UK Household Longitudinal Study) [50], linking retrofit receipt to subsequent arrears and financial-distress transitions; it awaits UK Data Service End User Licence registration, and we flag it as the decisive test the present design cannot deliver.

Second, the outcome is modelled: the sub-regional fuel-poverty series is a model-based small-area estimate constrained to regional totals [41]. The model's own predictors are static dwelling and household attributes that retrofit does not alter, so the small-area machinery is not itself a mechanical transmission channel from treatment to outcome; movement reaches the LA estimates through the regional constraint and annual re-estimation. Beyond the definitional coupling we have made central, modelling error correlated with dwelling-stock change could still contribute to the measured association; this reinforces, rather than qualifies, our insistence on the "official metric" framing.

Third, the treatment is edition-differenced, so annual flows inherit publication-year timing: revisions land when published, and scheme-phase boundaries misalign with calendar years by one quarter (attenuating the ECO3/ECO4 contrast). Revisions are demonstrably negligible (one negative cell in 2,072), and cumulative totals anchor exactly to published England figures, but sub-annual timing is beyond the data.

Fourth, the denominator is fixed: intensities use Census-2021 households throughout, so differential household growth over 2013–2025 distorts intensity levels across LAs; within-LA identification limits but does not remove this.

Fifth, outcome coverage is limited: possession claims capture the severe tail of distress only; energy arrears, the margin where retrofit savings would first appear, are unobservable at LA level in open data. The analysis is England-only (sub-regional fuel-poverty statistics exist only for England), while ECO is GB-wide. LIHC years (2017–18) are descriptive only; no regression splices metrics. Finally, treatment counts measures, not expenditure or engineering depth: a loft insulation and a whole-house retrofit each count once, which biases against finding dose-response, making the strong stock gradient on the metric the more notable.

## 9. Conclusion

We built an audited, fully open panel linking every ECO measure delivered across 296 English local authorities to the official fuel-poverty metric and to court possession claims, and asked what Britain's largest energy-efficiency subsidy changed. The answer is that it changed the metric. Delivery was strongly progressive across deprivation; within authorities, accumulated retrofit stock predicts substantial falls in official LILEE fuel poverty, corroborated by a heterogeneity-robust group-time design with clean pre-trends and deepening dynamics; and the naive cross-sectional gradient nine times that size is shown to be mostly targeting. On the one independent hardship margin observable in open data, we detect no movement. Because the metric is partly defined on the dwelling attribute the subsidy upgrades, the improvement in the official count, although real, statutory, and policy-relevant, cannot be read as hardship relief. As Britain scales retrofit spending under the Warm Homes Plan, the evaluation infrastructure should be built so that the next decade of progress can be shown to be more than definitional movement in the indicator.

## Data and code availability

All data are open government statistics; a manifest with source URLs, download dates, and SHA-256 checksums is provided (`data/raw/MANIFEST.md`). The full pipeline (download, cleaning, harmonisation, analysis, figures) is four documented Python scripts (`code/01_download.py`–`04_figures.py`); every number and figure in this paper reproduces from them, and an independent audit reproduced all processed outputs byte-identically (`audit/AUDIT.md`). Processed panel: `data/processed/analysis_panel.csv`; all estimates: `data/processed/analysis_summary.json`.

Contains public sector information licensed under the Open Government Licence v3.0. Census 2021 TS041 via Nomis: Source: Office for National Statistics licensed under the Open Government Licence v.3.0.

## References

[1] Boardman, B. (1991). *Fuel Poverty: From Cold Homes to Affordable Warmth.* Belhaven Press, London.

[2] Hills, J. (2012). *Getting the Measure of Fuel Poverty: Final Report of the Fuel Poverty Review.* CASE Report 72, Centre for Analysis of Social Exclusion, London School of Economics. https://sticerd.lse.ac.uk/dps/case/cr/CASEreport72.pdf

[3] DESNZ (2026). *Fuel Poverty Methodology Handbook (Low Income Low Energy Efficiency).* Department for Energy Security and Net Zero, London. https://assets.publishing.service.gov.uk/media/69c3b33b380a2a73a7cf9e43/Methodology\_Handbook\_\_2026\_Fuel\_Poverty\_Statistics\_Publication\_.pdf

[4] The Fuel Poverty (England) Regulations 2014, SI 2014/3220. https://www.legislation.gov.uk/uksi/2014/3220/contents/made

[5] BEIS (2021). *Sustainable Warmth: Protecting Vulnerable Households in England.* HM Government, February 2021 (gov.uk page marked withdrawn; cited as the historical strategy). https://www.gov.uk/government/publications/sustainable-warmth-protecting-vulnerable-households-in-england

[6] Rosenow, J. (2012). Energy savings obligations in the UK: A history of change. *Energy Policy* 49, 373–382. https://doi.org/10.1016/j.enpol.2012.06.052

[7] Goodhart, C.A.E. (1984). Problems of monetary management: the UK experience. In *Monetary Theory and Practice*, pp. 91–121. Macmillan, London. https://doi.org/10.1007/978-1-349-17295-5_4

[8] Campbell, D.T. (1979). Assessing the impact of planned social change. *Evaluation and Program Planning* 2(1), 67–90. https://doi.org/10.1016/0149-7189(79)90048-X

[9] Strathern, M. (1997). 'Improving ratings': audit in the British University system. *European Review* 5(3), 305–321. https://doi.org/10.1017/S1062798700002660

[10] Guin, B., Korhonen, P., Moktan, S. (2022). Risk differentials between green and brown assets? *Economics Letters* 213, 110320. https://doi.org/10.1016/j.econlet.2022.110320 (working-paper version: Bank of England Staff Working Paper No. 852, 2020)

[11] Callaway, B., Sant'Anna, P.H.C. (2021). Difference-in-Differences with multiple time periods. *Journal of Econometrics* 225(2), 200–230. https://doi.org/10.1016/j.jeconom.2020.12.001

[12] Goodman-Bacon, A. (2021). Difference-in-differences with variation in treatment timing. *Journal of Econometrics* 225(2), 254–277. https://doi.org/10.1016/j.jeconom.2021.03.014

[13] de Chaisemartin, C., D'Haultfœuille, X. (2020). Two-way fixed effects estimators with heterogeneous treatment effects. *American Economic Review* 110(9), 2964–2996. https://doi.org/10.1257/aer.20181169

[14] Moore, R. (2012). Definitions of fuel poverty: Implications for policy. *Energy Policy* 49, 19–26. https://doi.org/10.1016/j.enpol.2012.01.057

[15] Thomson, H., Bouzarovski, S., Snell, C. (2017). Rethinking the measurement of energy poverty in Europe: A critical analysis of indicators and data. *Indoor and Built Environment* 26(7), 879–901. https://doi.org/10.1177/1420326X17699260

[16] Bouzarovski, S., Petrova, S. (2015). A global perspective on domestic energy deprivation: Overcoming the energy poverty–fuel poverty binary. *Energy Research & Social Science* 10, 31–40. https://doi.org/10.1016/j.erss.2015.06.007

[17] Middlemiss, L. (2017). A critical analysis of the new politics of fuel poverty in England. *Critical Social Policy* 37(3), 425–443. https://doi.org/10.1177/0261018316674851

[18] Robinson, C., Bouzarovski, S., Lindley, S. (2018). 'Getting the measure of fuel poverty': The geography of fuel poverty indicators in England. *Energy Research & Social Science* 36, 79–93. https://doi.org/10.1016/j.erss.2017.09.035

[19] Deller, D., Turner, G., Waddams Price, C. (2021). Energy poverty indicators: Inconsistencies, implications and where next? *Energy Economics* 103, 105551. https://doi.org/10.1016/j.eneco.2021.105551

[20] Liddell, C., Morris, C. (2010). Fuel poverty and human health: A review of recent evidence. *Energy Policy* 38(6), 2987–2997. https://doi.org/10.1016/j.enpol.2010.01.037

[21] Hernández, D. (2016). Understanding 'energy insecurity' and why it matters to health. *Social Science & Medicine* 167, 1–10. https://doi.org/10.1016/j.socscimed.2016.08.029

[22] Bhattacharya, J., DeLeire, T., Haider, S., Currie, J. (2003). Heat or eat? Cold-weather shocks and nutrition in poor American families. *American Journal of Public Health* 93(7), 1149–1154. https://doi.org/10.2105/AJPH.93.7.1149

[23] Beatty, T.K.M., Blow, L., Crossley, T.F. (2014). Is there a 'heat-or-eat' trade-off in the UK? *Journal of the Royal Statistical Society: Series A* 177(1), 281–294. https://doi.org/10.1111/rssa.12013

[24] Fowlie, M., Greenstone, M., Wolfram, C. (2018). Do energy efficiency investments deliver? Evidence from the Weatherization Assistance Program. *Quarterly Journal of Economics* 133(3), 1597–1644. https://doi.org/10.1093/qje/qjy005

[25] Allcott, H., Greenstone, M. (2012). Is there an energy efficiency gap? *Journal of Economic Perspectives* 26(1), 3–28. https://doi.org/10.1257/jep.26.1.3

[26] Sorrell, S., Dimitropoulos, J., Sommerville, M. (2009). Empirical estimates of the direct rebound effect: A review. *Energy Policy* 37(4), 1356–1371. https://doi.org/10.1016/j.enpol.2008.11.026

[27] Hong, S.H., Oreszczyn, T., Ridley, I. (2006). The impact of energy efficient refurbishment on the space heating fuel consumption in English dwellings. *Energy and Buildings* 38(10), 1171–1181. https://doi.org/10.1016/j.enbuild.2006.01.007

[28] Webber, P., Gouldson, A., Kerr, N. (2015). The impacts of household retrofit and domestic energy efficiency schemes: A large scale, ex post evaluation. *Energy Policy* 84, 35–43. https://doi.org/10.1016/j.enpol.2015.04.020

[29] Adan, H., Fuerst, F. (2016). Do energy efficiency measures really reduce household energy consumption? A difference-in-difference analysis. *Energy Efficiency* 9, 1207–1219. https://doi.org/10.1007/s12053-015-9418-3

[30] Sovacool, B.K. (2015). Fuel poverty, affordability, and energy justice in England: Policy insights from the Warm Front Program. *Energy* 93, 361–371. https://doi.org/10.1016/j.energy.2015.09.016

[31] Rosenow, J., Eyre, N. (2016). A post mortem of the Green Deal: Austerity, energy efficiency, and failure in British energy policy. *Energy Research & Social Science* 21, 141–144. https://doi.org/10.1016/j.erss.2016.07.005

[32] Kaza, N., Quercia, R.G., Tian, C.Y. (2014). Home energy efficiency and mortgage risks. *Cityscape* 16(1), 279–298. https://www.huduser.gov/portal/periodicals/cityscpe/vol16num1/ch13.pdf

[33] Billio, M., Costola, M., Pelizzon, L., Riedel, M. (2022). Buildings' energy efficiency and the probability of mortgage default: The Dutch case. *Journal of Real Estate Finance and Economics* 65, 419–450. https://doi.org/10.1007/s11146-021-09838-0

[34] Callaway, B., Goodman-Bacon, A., Sant'Anna, P.H.C. (2024). Difference-in-differences with a continuous treatment. NBER Working Paper 32117. https://doi.org/10.3386/w32117

[35] Roth, J. (2022). Pretest with caution: Event-study estimates after testing for parallel trends. *American Economic Review: Insights* 4(3), 305–322. https://doi.org/10.1257/aeri.20210236

[36] The Electricity and Gas (Energy Company Obligation) Order 2018, SI 2018/1183. https://www.legislation.gov.uk/uksi/2018/1183/contents/made

[37] The Electricity and Gas (Energy Company Obligation) Order 2022, SI 2022/875. https://www.legislation.gov.uk/uksi/2022/875/contents/made

[38] BEIS (2022). *Energy Company Obligation ECO4: 2022–2026. Government Response.* April 2022. https://assets.publishing.service.gov.uk/media/6246c8c4d3bf7f32b65d72ca/eco4-government-response.pdf

[39] The Electricity and Gas (Energy Company Obligation) Order 2023, SI 2023/873 (establishing the ECO4A scheme, the legal basis of the Great British Insulation Scheme, for the period to 31 March 2026). https://www.legislation.gov.uk/uksi/2023/873/contents/made; and Ofgem, *Great British Insulation Scheme* (scheme page). https://www.ofgem.gov.uk/environmental-and-social-schemes/great-british-insulation-scheme

[40] National Audit Office (2021). *Green Homes Grant Voucher Scheme.* HC 302, Session 2021–22, 8 September 2021. https://www.nao.org.uk/reports/green-homes-grant/

[41] DESNZ (2026). *Sub-Regional Fuel Poverty in England, 2026 (2024 data): Methodology Document.* 14 May 2026. https://assets.publishing.service.gov.uk/media/6a0300e04fb0713aa63ea793/fuel-poverty-sub-regional-2026-methodology.pdf

[42] DESNZ (2026). *Warm Homes Plan.* HM Government, 21 January 2026. https://www.gov.uk/government/publications/warm-homes-plan

[43] DESNZ. *Household Energy Efficiency Statistics: detailed reports* (annual editions 2018–2025). https://www.gov.uk/government/collections/household-energy-efficiency-national-statistics

[44] DESNZ (2026). *Sub-regional fuel poverty data 2026 (2024 data)* and prior editions 2019–2025. https://www.gov.uk/government/statistics/sub-regional-fuel-poverty-data-2026-2024-data

[45] Ministry of Justice (2026). *Mortgage and Landlord Possession Statistics: January to March 2026* (CSV bundle). https://www.gov.uk/government/statistics/mortgage-and-landlord-possession-statistics-january-to-march-2026

[46] MHCLG (2019). *English Indices of Deprivation 2019, File 10: Local Authority District Summaries.* https://www.gov.uk/government/statistics/english-indices-of-deprivation-2019

[47] ONS (2022). *Census 2021, table TS041: Number of households* (lower-tier local authorities, via Nomis). https://www.nomisweb.co.uk/datasets/c2021ts041

[48] BEIS (2022). *Green Homes Grant voucher release, October 2022* (final release). https://www.gov.uk/government/statistics/green-homes-grant-voucher-release-october-2022

[49] Robinson, W.S. (1950). Ecological correlations and the behavior of individuals. *American Sociological Review* 15(3), 351–357. https://doi.org/10.2307/2087176

[50] University of Essex, Institute for Social and Economic Research (2026). *Understanding Society: Waves 1–15, 2009–2024 and Harmonised BHPS: Waves 1–18, 1991–2009.* [data collection]. 21st Edition. UK Data Service. SN: 6614. https://doi.org/10.5255/UKDA-SN-6614-22

## Appendix

### Table A1. Validation of edition-differenced ECO flows against published England totals

| Quantity | Value | External anchor |
|---|---|---|
| Cumulative ECO measures, England, to Dec 2025 | 3,641,293 | Equals the England row of DESNZ HEE detailed tables (March 2026 edition), Table 1.4, exactly; file re-downloaded and checksum-matched during audit |
| England fuel-poverty rate 2024 (aggregated from 296 LADs) | 9.95% | Equals published "All households" row of the 2026-edition sub-regional Table 1 exactly (2,472,012 / 24,845,794) |
| England annual ECO flow 2019 (edition difference) | 179,127 raw; 179,129 after flooring | Single negative cell: Oxford 2019, −2 (publication revision), floored at 0 |
| England annual ECO flows 2020–2025 | 278,988; 345,522; 124,053; 216,819; 277,149; 206,946 | Raw edition differences (no other negative cells) |
| Negative flow cells | 1 of 2,072 (0.05%) | Oxford 2019 only |
| Green Homes Grant voucher measures, England | 49,355 | Cross-corroborated against the England GHG column of the HEE 2025-edition Table 1.4 |

### Table A2. ECO3→ECO4 shifter diagnostics (instrument assessed and rejected)

| Quantity | Value |
|---|---|
| Median annual delivery, ECO3 era 2019–2021 (measures/1,000 hh) | 6.41 |
| Median annual delivery, ECO4 era 2022–2025 (measures/1,000 hh) | 4.93 |
| Cross-LA persistence of intensity across waves (Pearson r) | 0.778 |
| Wave shift on IMD 2019 score (conditional on baseline fuel poverty) | b = −0.287 (se 0.085, p < 0.001) |
| Wave shift on baseline fuel-poverty rate 2019 | b = +0.186 (se 0.124, p = 0.134) |
| Joint model F (shifter-relevance diagnostic; N = 296) | 5.9 |

Notes: The joint F is the model F of regressing each LA's ECO4-minus-ECO3 mean annual delivery shift on baseline fuel poverty and IMD, a relevance/confounding diagnostic for a candidate shifter, not a literal IV first-stage F. The shifter is weak and deprivation-linked; the exclusion restriction is not credible; no IV estimates are reported as causal (Section 5).

### Table A3. Event-study on the quartile contrast (Figure 3): official fuel-poverty rate, top vs bottom quartile of ECO4-era delivery

| Term | Coefficient (pp) | se | p |
|---|---|---|---|
| top × 2019 | −0.351 | 0.341 | 0.304 |
| top × 2020 | +0.063 | 0.248 | 0.799 |
| top × 2021 | (base) | | |
| top × 2022 | +0.018 | 0.285 | 0.949 |
| top × 2023 | −1.949 | 0.258 | < 0.001 |
| top × 2024 | −3.692 | 0.276 | < 0.001 |
| Joint pre-trend F (2019, 2020 leads) | 1.11 | | 0.332 |

Notes: N = 888 (148 LAs × 6 LILEE years); LA and year fixed effects; SEs clustered by LA; R² = 0.897. Mean rates relative to 2021 by quartile (pp): top quartile −0.05 (2019), −0.05 (2020), 0.00 (2021), −0.08 (2022), −2.53 (2023), −4.76 (2024); bottom quartile +0.31, −0.12, 0.00, −0.10, −0.58, −1.07.

### Table A4. Boundary harmonisation and coverage notes

| Item | Treatment in pipeline |
|---|---|
| 2019 reorganisations | Bournemouth+Christchurch+Poole → E06000058; five Dorset districts → E06000059; Suffolk Coastal+Waveney → E07000244; Forest Heath+St Edmundsbury → E07000245; Taunton Deane+West Somerset → (E07000246) → E06000066 |
| 2020 reorganisation | Four Buckinghamshire districts → E06000060 |
| 2021 reorganisations | Corby+East Northants+Kettering+Wellingborough → E06000061; Daventry+Northampton+South Northants → E06000062 |
| 2023 reorganisations | Allerdale+Carlisle+Copeland → E06000063; Barrow+Eden+South Lakeland → E06000064; seven North Yorkshire districts → E06000065; Mendip+Sedgemoor+South Somerset+Somerset West and Taunton → E06000066 |
| 2023 relabels | E08000038/E08000039 (Barnsley/Sheffield) mapped to E08000016/E08000019; panel carries the pre-relabel codes, following the Census TS041 extract (cosmetic) |
| Pre-2013/14 relabels (LIHC-year fuel-poverty editions only) | E06000048→E06000057 (Northumberland); E08000020→E08000037 (Gateshead); E07000097→E07000242 (East Hertfordshire); E07000100→E07000240 (St Albans); E07000101→E07000243 (Stevenage); E07000104→E07000241 (Welwyn Hatfield) |
| Aggregation rules | Counts summed, rates recomputed; IMD average scores of merged LAs are unweighted predecessor means; audit hand-checks (Birmingham, Rutland, North Yorkshire) matched raw workbooks exactly |
| Possessions coverage | 2,657 of 2,664 LA-years (Isles of Scilly mostly absent; Melton 2020 and City of London 2023 missing on the mortgage side); MoJ predecessor/successor codes partition by quarter (verified), so post-mapping sums involve no double counting |
| MoJ raw file | 528,532 rows, 2003–2026Q1; claims by claimant type summed to LA × calendar year |
