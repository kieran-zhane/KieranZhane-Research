# Does the Label Lie? Modelled Energy Ratings, Metered Reality, and the Measurement Base of Green Credit

Target journal: Energy Economics (fallbacks: Energy Policy; Ecological Economics)
Manuscript status: G3 working draft, generated from computed results only (RESULTS.md Rev 2, post-audit)

---

## Abstract

Green mortgage products and minimum-efficiency mandates increasingly price and regulate housing on the Energy Performance Certificate (EPC), a modelled rating rather than a measurement. We test that measurement base by joining, at national scale and entirely from open data, EPC-modelled energy consumption (MHCLG live tables, aggregating roughly 29.3 million lodged certificates) with metered domestic gas and electricity consumption (DESNZ) for all 318 local authorities in England and Wales, 2019–2024. Three patterns emerge. First, EPC-modelled and metered consumption are essentially uncorrelated across areas ($r = 0.019$ in 2024): the label carries almost no cross-area signal for realized energy use. Second, metered consumption falls short of the modelled benchmark in 100% of local authorities in 2022–2024, with a national ratio of 0.652 in 2024; restricting metered use to the SAP end-use scope deepens the shortfall to 0.519, so the headline is conservative. Third, the shortfall is socially graded: households in the most deprived decile of English neighbourhoods consume 60% of the modelled benchmark, against 83% in the least deprived; this is the prebound pattern at national scale. Across local authorities, metered consumption, not the label, is associated with mortgage possession claims; conditional on income deprivation and tenure exposure, worse-labelled areas record fewer court possession actions. All estimates are area-level and associational. The findings imply that the risk case for green lending and the targeting of the 2030 EPC-C rental mandate rest partly on a measure nearly orthogonal to realized energy costs across areas.

Visual abstract: `visual_abstract.png` (modelled versus metered consumption by local authority, with the deprivation-decile gradient inset; all values computed from the paper's processed data).

## Highlights

- EPC-modelled and metered energy use are near-uncorrelated across areas ($r = 0.02$)
- Metered use is below EPC-modelled levels in all 318 local authorities, 2022–2024
- Deprived areas realize 60% of the modelled benchmark vs 83% in the least deprived
- Metered use, not the EPC label, is associated with mortgage possession claims
- Like-for-like SAP-scope ratio is 0.52, so the headline 0.65 gap is conservative

JEL classification: D12; G21; G28; Q41; Q48; R31

Keywords: energy performance certificates; performance gap; prebound effect; green mortgages; credit risk; fuel poverty; energy efficiency policy

---

## 1. Introduction

The Energy Performance Certificate (EPC) has become the pricing basis of Europe's residential energy transition. In the United Kingdom, lenders market "green mortgages" whose eligibility and pricing turn on a dwelling's EPC band; the government has committed to upgrading as many privately rented homes as possible to EPC band C by 2030, "where practical, cost-effective and affordable" [1] (the 2026 government response confirms a single compliance date of 1 October 2030 [2]), within a Warm Homes Plan whose stated purpose is to cut energy bills by upgrading homes [3]; and the prudential debate over a "green supporting factor" (differentiated capital requirements for energy-efficient collateral) presumes that the label maps into the cash flows that determine credit risk [4,5]. Each of these uses embeds the same assumption: that the EPC, a modelled rating produced by the Standard Assessment Procedure (SAP) under standardised occupancy [6], is informative about the energy costs households actually face.

Building scientists have long documented reasons for doubt. Modelled ratings systematically overstate the consumption of the least efficient dwellings (the "prebound effect" [7,8]), and the broader "performance gap" between predicted and measured building energy use is among the most replicated findings in building research [9,10]. Recent work using Great Britain's smart-meter research panel finds EPCs over-predict metered energy intensity for most of the housing stock [11]. In parallel, an empirical literature in energy and real-estate economics reports that energy-efficient collateral is associated with lower mortgage default: in the United States [12,13], the Netherlands [14], and the United Kingdom [5]. That literature motivates the affordability mechanism (efficient homes mean lower bills, hence more disposable income, hence fewer arrears) but measures efficiency by the label. If the label mismeasures realized energy costs, the efficiency–default correlation may reflect selection on property and borrower characteristics rather than an energy-bill cash-flow channel, a possibility acknowledged in the working-paper version of the leading UK study, which notes that unobserved borrower attributes may drive the association [15], but which no one has been able to test directly.

These two literatures, the building-science measurement critique and the energy-efficiency-and-credit-risk literature, have never been joined. This paper joins them at national scale using only open data. We construct, for all 318 local authorities in England and Wales, a comparable pair of quantities: the EPC-modelled energy consumption of certificates lodged in the area (from MHCLG live tables aggregating roughly 29.3 million certificates) and the metered domestic gas plus electricity consumption of the same areas (from DESNZ subnational statistics covering 26.5 million electricity meters), observed annually through the 2019–2024 period that spans the European energy crisis. We then ask three questions. First, how much cross-area information does the modelled rating carry about realized consumption? Second, how large is the modelled-versus-metered gap, and how is it socially patterned across the deprivation distribution? Third, when modelled and metered measures compete to explain area-level distress outcomes (fuel poverty, landlord and mortgage possession claims, repossessions), which measure carries the signal?

First, EPC-modelled and metered consumption are essentially uncorrelated across local authorities: the 2024 correlation is $r = 0.019$ on a per-dwelling basis (Spearman 0.102) and $r = 0.025$ on an intensity basis. An area's certificate-book rating tells a lender or regulator almost nothing about how much energy the area's households actually buy. Second, metered consumption falls below the modelled benchmark in 100% of the 318 local authorities in 2022, 2023 and 2024, with a household-weighted national ratio of 0.652 in 2024. This headline is conservative: the SAP rating excludes appliances and cooking while meters include them, so restricting metered consumption to the SAP scope deepens the like-for-like ratio to 0.519; conversely, rebasing the denominator from electricity meters to Census households raises it to 0.698. We therefore present the level as a band of roughly 0.52–0.70 and treat the patterns, which are invariant to every one of these level adjustments, as the estimand. Third, the shortfall is steeply socially graded: in the most deprived decile of English neighbourhoods, metered consumption is 60.2% of the modelled benchmark, rising monotonically (from decile 6) to 83.0% in the least deprived decile. Labels overstate realized energy use most exactly where fuel-poverty and retrofit policy is targeted; this is the prebound pattern of Sunikka-Blank and Galvin [7], reproduced across 33,755 neighbourhoods.

The distress analysis then delivers the paper's most policy-relevant contrast. Across English local authorities, conditional on income deprivation, the EPC label is not positively associated with court-based distress: areas with worse labels record fewer mortgage possession claims, landlord claims and repossessions, while higher metered consumption is associated with more of every court-based outcome. For mortgage possession claims, the outcome closest to the green-mortgage argument, the metered measure dominates outright, and the contrast survives controls for tenure composition and rebasing to claims per mortgaged household. Realized consumption, not the label, carries the area-level distress signal. Only fuel poverty shows a robust positive label gradient, and that association is partly mechanical, because the official LILEE fuel-poverty metric embeds an EPC-based efficiency component by construction [16].

We are explicit about what this design can and cannot support. Every estimate in the paper is ecological: computed on area aggregates, identified from cross-area variation, and associational. EPC live tables describe certificates lodged (a selected flow of sold, newly let and newly built dwellings), not the stock; metered data cover all metered dwellings and embed occupancy, behaviour, prices and weather. We make no household-level or causal claims; the level of the gap mixes definition with behaviour, which is precisely why the analysis leads with cross-area and cross-decile patterns rather than levels. A property-level extension using the certificate-level EPC register, which requires a registration step, is planned as a companion study and is registered before execution (Section 7).

The paper contributes to three literatures. To energy economics, it provides the first national-scale, open-data measurement of the modelled-versus-metered gap across the full geography of England and Wales, with its social gradient, extending sample-based prebound estimates [7,8,11] to a census of areas. To the credit-risk literature, it supplies the missing measurement test: the informativeness of the label about realized energy costs, and a direct comparison between label and meter in predicting the distress outcomes that motivate green credit products [5,12,14]. To policy, it quantifies the measurement base on which the 2030 rental mandate [1,2] and green-mortgage underwriting currently stand, and shows that base to be close to uninformative about realized costs across areas, with the additional distributional finding that the mismeasurement is largest in deprived areas. The entire pipeline, from download scripts to figures, is reproducible from public URLs (Section: Data and code availability).

Section 2 situates the paper in the three literatures. Section 3 describes the data and their provenance. Section 4 sets out the comparability construction and the estimation framework, including the scope-wedge and denominator computations that bound the level of the gap. Section 5 presents results; Section 6 discusses implications for EPC reform, green-mortgage underwriting and the 2030 mandate; Section 7 states limitations; Section 8 concludes.

## 2. Literature

### 2.1 The performance gap and the prebound effect

The gap between predicted and measured building energy use is a foundational result of building science. de Wilde [9] systematises its sources into modelling, construction and operational stages; Majcen et al. [10] show, for around 200,000 labelled Dutch dwellings, that low-rated dwellings consume far less than their theoretical rating while high-rated dwellings consume more, and trace the causes to average indoor temperature, ventilation rate and the accuracy of assumed U-values, while finding occupant numbers and internal heat loads to matter comparatively little [17]. van den Brom et al. [18] demonstrate that the gap varies systematically with household characteristics, not just building characteristics, a warning against reading labels as household cost predictors. The same asymmetric pattern appears in the Swiss national database [19], in Irish certificate audits [20] and in heat-loss measurements [21].

Sunikka-Blank and Galvin [7] name the phenomenon that matters most for distributional policy: the prebound effect. German households consumed on average roughly 30% less heating energy than their calculated rating, and, decisively for what follows, the shortfall rises as the calculated rating worsens: about 40% for dwellings rated around 300 kWh/m²·yr against about 17% at 150 kWh/m²·yr [7]. The association with low income, and with heating fewer rooms to lower temperatures, is developed in [8], whose corollary is that modelled "savings" from retrofit are overstated ex ante, because part of the engineering saving is already being "taken" as forgone comfort. UK evidence is consistent: energy-efficiency ratings explain surprisingly little of actual consumption in English homes once socio-economic variables enter [22]; low-income households systematically under-heat and self-ration [23], with behaviour rivalling technology as a determinant of consumption [24]. Most directly, Few et al. [11], using metered data from Great Britain's Smart Energy Research Lab, find EPCs over-predict primary energy intensity for the large majority of dwellings, with over-prediction concentrated in the worst bands; this is the certificate-level microfoundation for the area-level patterns we document.

Economics reads the same facts through two lenses. The rebound literature quantifies how behavioural responses erode engineering savings [25,26]. The energy-efficiency-gap literature asks whether apparent under-investment in efficiency is a market failure or an artefact of overstated engineering estimates [27,28]; ex-post evaluations find realized savings well below projections, from home-improvement billing data [29] to the Weatherization Assistance Program, where measured savings are roughly a third of engineering predictions [30]. Our contribution to this strand is scale and coverage: a census of areas rather than a sample of dwellings, and a social gradient measured against the deprivation distribution of an entire country.

### 2.2 EPC accuracy and information content

A second strand interrogates the certificate itself. Crawley et al. [31] quantify measurement error in England and Wales EPC ratings, finding uncertainty wide enough to misclassify a substantial share of dwellings by at least one band; Hardy and Glew [32] document error rates and implausible entries in the EPC database, concentrated in particular assessment fields. Beyond error, there is the question of information: Olaussen et al. [33] find Norwegian labels add little information to prices beyond what informed parties already know; Stangenberg et al. [34] estimate the information value of Dutch labels and find it modest relative to their policy weight. At the same time, a large capitalization literature shows that labels do move prices: green premia in commercial property [35], label effects in Dutch housing [36,37], Irish transactions [38] and English sales [39]. Labels are also increasingly treated as data infrastructure for urban energy policy [40]. The tension this creates is exactly the one we test: an instrument that moves prices and gates policy while measuring realized costs poorly transmits mismeasurement into markets. The capitalization literature shows the transmission is active; the accuracy literature shows the input is noisy.

### 2.3 Energy efficiency and credit risk

The third strand connects efficiency to credit outcomes. Kaza et al. [12], in the first large-sample test, find US mortgages on ENERGY STAR-certified homes default less (the odds of default roughly one-third lower than in the control group) and interpret the result through the utility-bill channel. An and Pivo [13] find analogous effects for certified commercial collateral in CMBS. For the UK, Guin et al. [5] show, on a unique micro-level mortgage dataset, that mortgages against energy-efficient properties are less frequently in payment arrears than those against energy-inefficient properties, robust to borrower income and loan-to-value (the "green versus brown" risk differential); in the working-paper version of that study the authors are careful to note that the residual association may reflect unobserved borrower selection rather than the bill channel [15]. Billio et al. [14] find Dutch default probabilities decline with provisional (modelled) building energy ratings, framing energy costs as a component of debt-service capacity. Policy-side work examines minimum-standard transition risk, finding a sale-price discount of roughly £5,000–£9,000 on F/G-rated properties across all tenures following the UK's MEES regulations for the private rented sector [41]; before those regulatory interventions, there is no evidence that UK lenders priced energy efficiency into mortgage rates at all [42]. On the prudential side, the green-supporting-factor debate asks whether capital requirements should be differentiated by collateral efficiency [4].

Every paper in this strand measures efficiency by a certificate or label. None tests whether the label tracks the realized energy costs that constitute its proposed mechanism. Residential energy expenditures depend heavily on dwelling characteristics and especially on household size, which drives the largest changes in expenditure [43] and is precisely the quantity SAP's standardised-occupancy assumption holds fixed; the energy-crisis literature shows bill burdens diverging sharply across the income distribution under price shocks [44]. Both facts suggest that a standardised-occupancy model may track realized costs poorly precisely where credit risk concentrates. That is the gap this paper fills: a national-scale informativeness test of the label against the meter, and a re-estimation of distress gradients under both measures, on open data that any lender, regulator or referee can reproduce.

## 3. Data

Table 1 summarises the sources. All are open data published under the Open Government Licence v3.0; download scripts, URLs, retrieval dates and SHA-256 checksums for every file are recorded in the repository manifest (`data/raw/MANIFEST.md`). This work contains public sector information licensed under the Open Government Licence v3.0; source: Office for National Statistics licensed under the OGL v3.0, containing OS data © Crown copyright and database right 2022 (ONS Open Geography lookup); Census 2021 (TS054) estimates are © Crown copyright, ONS; DESNZ, MHCLG and MoJ statistics are Crown copyright, OGL v3.0.

Table 1: Data sources and provenance. All files retrieved 15 July 2026; full URLs and SHA-256 checksums in the repository manifest.

| Dataset (publisher) | File / table | Coverage | Role |
|---|---|---|---|
| EPC live table D3: floor area and modelled energy use by LA $\times$ quarter (MHCLG) [45] | `D3_by_LA` | 23,464 LA-quarter rows, 2008Q4–2026Q1 | Modelled (label) consumption |
| EPC live table D1: certificates by EER band, LA $\times$ quarter (MHCLG) [45] | `D1_by_LA` | 23,464 LA-quarter rows | Alternative label measure (band shares) |
| Domestic electricity by LSOA, stacked (DESNZ) [46] | 2010–2024 | 639,300 rows; 51,147 area codes | Metered consumption; meter counts |
| Domestic gas by LSOA, stacked (DESNZ) [47] | 2010–2024 | 639,300 rows | Metered consumption |
| English Indices of Deprivation 2019, File 7 (MHCLG) [48] | LSOA 2011 | 32,844 LSOAs | Deprivation scores, income domain |
| Sub-regional fuel poverty 2026 (2024 data), LILEE (DESNZ) [49] | Table 4 | 33,755 LSOAs | Fuel-poverty outcome |
| Mortgage and landlord possession statistics (MoJ) [50] | LA CSV | 528,532 rows, 2003–2026Q1 | Court distress outcomes |
| Census 2021 TS054: tenure of household (ONS/Nomis) [51] | LTLA | 331 LTLAs → 318 harmonised LAs | Tenure exposure controls and denominators |
| ECUK 2025 end-use tables, Table U3 (DESNZ) [52] | 1970–2024 | UK domestic end-use split | Scope-wedge computation |
| LSOA11→LSOA21→LAD22 best-fit lookup (ONS Open Geography) [53] | n/a | 35,796 rows | Geography harmonisation |

### 3.1 Modelled consumption: EPC live table D3

The modelled (label) variable is available openly and exactly at local-authority level: MHCLG live table D3 publishes, for every local authority and quarter since 2008Q4, the sum over lodged domestic certificates of the EPC's modelled energy-consumption intensity (SAP/RdSAP "energy consumption current", covering space heating, hot water and lighting under standardised occupancy [6]), together with total floor area and the number of lodgements. Dividing the intensity total by lodgements yields the mean modelled intensity in kWh/m²·yr. We verified this construction against the file's own published averages to full floating-point precision at three points spanning the panel: Adur 2008Q4 ($178{,}042 \div 522 = 341.08$ kWh/m²·yr), Manchester 2024Q4 (200.51) and Brent 2023Q2 (213.93). Two provenance notes matter for replication. First, MHCLG's column header "Average Energy Use per Dwelling" is mislabelled at source: its units are kWh/m²·yr, not kWh per dwelling; our pipeline derives the intensity from the published totals and does not rely on that header. Second, the live tables describe certificates lodged, a flow of transacted, newly let and newly built dwellings (roughly 29.3 million lodgements from 2009 to 2026Q1), not the dwelling stock; this selection is carried through the interpretation of every result.

The headline label measure uses certificates lodged in 2020Q1–2024Q4 (the "recent" window); a "pre" window of 2015Q1–2019Q4 provides the contemporaneous benchmark for 2019. Modelled kWh per dwelling is the product of the window-mean intensity and the window-mean certificate floor area, both from the same certificates; no external floor-area assumption enters (Section 4.1 treats the aggregation-order bias this product can introduce). Band counts from table D1 provide an alternative label measure (share of certificates rated E–G) used in robustness checks.

### 3.2 Metered consumption: DESNZ subnational gas and electricity

Metered consumption is annual domestic gas plus electricity in kWh from DESNZ subnational statistics at LSOA level, divided by the count of domestic electricity meters as the household proxy. In 2024 the England and Wales panel aggregates 88.63 TWh of domestic electricity and 255.21 TWh of domestic gas across 26,517,262 electricity meters; an independent QA audit reproduced these totals from DESNZ's separately published local-authority product to within 0.05% and confirmed the meter count against DESNZ's published summary. Metered consumption covers all end uses (including appliances and cooking, which the SAP figure excludes) under actual occupancy, behaviour, prices and weather. Two timing conventions apply: the DESNZ gas year runs mid-May to mid-May (the "2024" gas year is May 2024–May 2025) and gas figures are weather-corrected, while electricity is calendar-year and EPC windows are calendar quarters. Electricity meters exceed Census 2021 households by 7.0% nationally (26,517,262 meters versus 24,783,164 households), reflecting second homes, voids and metering arrangements; Section 4.3 quantifies the effect of this denominator choice on the gap level.

### 3.3 Deprivation, fuel poverty, possessions, tenure

Deprivation comes from the English Indices of Deprivation 2019 (File 7: overall IMD score and the income-domain score) [48], published on 2011 LSOAs and re-based onto 2021 LSOAs via the ONS best-fit lookup with population weighting: 33,755 English 2021-LSOAs carry IMD scores, with deciles re-ranked to equal counts (3,375–3,376 LSOAs per decile). Split 2011 LSOAs (5.33% of 2021 LSOAs) replicate their parent's score; merged or irregular cases (0.35%) take population-weighted parent scores. Fuel poverty is the official Low Income Low Energy Efficiency (LILEE) rate for 2024 [49]; because LILEE embeds an EPC-based energy-efficiency component by construction [16], any association between the label and LILEE fuel poverty is partly mechanical, and we flag it as such wherever it appears. Court-based distress outcomes are Ministry of Justice mortgage and landlord possession statistics at local-authority level [50]: claims, orders and repossessions by county courts, of which we use 2025 claims and repossessions (and 2019 for comparison, rated against year-matched meter counts). Rows unallocated to a local authority ("Not Identified"; about 2% of 2025 mortgage claims) cannot be assigned and are excluded from numerators. Tenure exposure comes from Census 2021 table TS054 [51]: across England and Wales, 24,783,164 households, of which 7,362,426 owned with a mortgage or loan (including shared ownership) and 9,251,251 rented (social plus private). The ECUK 2025 end-use tables (Table U3) [52] provide the annual share of domestic energy consumption attributable to appliances and cooking, used to compute the like-for-like scope adjustment.

### 3.4 Panel construction

All geographies are harmonised to the post-April-2023 local-authority map: 318 local authorities in England and Wales (296 in England, which carry IMD and fuel-poverty data), and 35,672 2021-LSOAs matched per analysis year (Scottish data zones present in the DESNZ files are dropped). Analysis years are 2019, 2022, 2023 and 2024; 96.3% of LSOA-years have gas data (the remainder are off-gas areas, treated in robustness). The LSOA panel has 142,688 rows; the LA panel has 1,272 rows (318 LAs $\times$ 4 years) with 100% EPC coverage and 99.7% possession-outcome coverage. The full cleaning log, including every drop and match rate, is generated by the pipeline (`data/processed/cleaning_log.txt`).


## 4. Methods

### 4.1 The comparability construction

The paper's central object is the ratio, for local authority $a$ in year $t$, of metered to modelled consumption:

$$\text{gap ratio}(a, t) = \frac{\text{metered kWh per household}(a, t)}{\text{modelled kWh per dwelling}(a)}.$$

The numerator is total domestic gas plus electricity kWh divided by domestic electricity meters. The denominator is built in two verified steps from EPC live table D3, using certificates lodged in the 2020Q1–2024Q4 window:

1. Mean modelled intensity $I(a) = \sum(\text{published intensity totals}) \big/ \sum(\text{lodgements})$, in kWh/m²·yr. This derivation reproduces MHCLG's own published per-dwelling averages to full floating-point precision (Section 3.1), so the semantics of the source column (a sum of per-certificate SAP intensities) are confirmed, not assumed.
2. Mean certificate floor area $A(a) = \sum(\text{published floor-area totals}) \big/ \sum(\text{lodgements})$, in m². Floor area comes from the same certificates as the intensity: no external floor-area source is imported.

Modelled kWh per dwelling is the product $I(a) \times A(a)$. Because a product of means is not the mean of products, this construction is exact only if intensity and floor area are uncorrelated across certificates within the window. We addressed this aggregation-order (Jensen) concern in three ways. Between aggregation cells, the bias is measurable and negligible: recomputing the national modelled figure from quarter-level products rather than window grand means changes it by +0.02% (individual local authorities range from −0.45% to +0.65%), and the correlation between cell-mean intensity and cell-mean floor area across all 6,557 LA-quarter cells is −0.045. Within cells, the certificate-level covariance is not computable from any open aggregate (D3 publishes no size $\times$ intensity cross-tabulation), but its sign is negative in the literature (smaller dwellings are more energy-intense per square metre), which makes $I \times A$ an overstatement of the stock-consistent modelled figure and therefore makes the measured gap, if anything, too large in level terms. Section 4.3 carries a bound for this bias into the sensitivity band; no pattern claim depends on it. The independent audit of the pipeline additionally recomputed the construction end-to-end from the raw source file for three local authorities (Brent, Isles of Scilly, Manchester) and reproduced the panel values exactly.

Both sides of the ratio are stated per occupied unit (meter or dwelling) per year, in kWh. What the ratio deliberately does not hold constant is everything the label itself does not hold constant when it is used in underwriting or regulation: end-use scope, occupancy, behaviour, prices and weather. The level of the ratio therefore mixes definitional and behavioural components, which is why the analysis is designed around two objects that are invariant to uniform level distortions: the cross-area correlation between modelled and metered consumption, and the cross-decile pattern of the ratio. The level is reported as a band (Section 4.3).

### 4.2 The scope wedge: a like-for-like ratio

The SAP "energy consumption current" figure covers space heating, hot water and lighting under standard occupancy [6]; metered consumption additionally includes appliances and cooking. This wedge inflates the numerator of the gap ratio, so the headline ratio overstates how much of the label is realized. Scope differences therefore cannot explain the gap; correcting for them deepens it. We quantify the wedge from ECUK 2025 Table U3 [52], the official UK domestic end-use split: appliances plus cooking account for 17.8% (2019), 20.1% (2022), 20.3% (2023) and 20.4% (2024) of domestic final energy consumption. The like-for-like ratio restricts metered consumption to the SAP scope by removing that share (a national, all-fuel sensitivity parameter; no area-level end-use split exists). Under the like-for-like scope the 2024 national ratio falls from 0.652 to 0.519, a 48% shortfall on common definitions.

### 4.3 Denominators and the level band

Electricity meters exceed Census 2021 households by 7.0% nationally; using Census households as the denominator raises the 2024 national ratio from 0.652 to 0.698. Appendix Table A2 combines the audit's assumption-transparent bounds: correcting the denominator to households gives 0.698; a within-cell Jensen correction at a plausible certificate-level correlation of −0.3 between intensity and floor area gives 0.690, or 0.797 at the theoretical maximum of −1; stacking both maximum-parity corrections gives 0.853; and re-imposing the like-for-like end-use scope pulls the ratio back to approximately 0.67–0.71. No construction choice reaches parity. We therefore read the level as "approximately 0.65, indicatively 0.52–0.70", and emphasise throughout that the three pattern claims (the near-zero cross-area correlation, the 100%-below-the-line finding, and the deprivation gradient) are invariant to every uniform rescaling in this band.

### 4.4 The social gradient

For the deprivation analysis, each English 2021-LSOA $i$ in local authority $a$ is assigned $\mathrm{gap}(i) = \text{LSOA metered kWh per household} \div \text{modelled kWh per dwelling of its local authority}$, since no open aggregate publishes modelled consumption below LA level. The decile gradient is therefore driven by within-LA variation in metered consumption; it conflates dwelling size with behavioural shortfall, and we state it as an area-level pattern, not a household prediction error. Decile means are household-weighted (electricity meters). A complementary between-LA regression (weighted least squares of log gap ratio on the standardised IMD score, weights equal to households, heteroskedasticity-robust (HC1) standard errors) tests whether the gradient also exists between local authorities.

### 4.5 Distress gradients: label versus meter

The final design puts the two energy measures into direct competition. For England's local authorities ($n = 296$ with fuel-poverty data; 295 with possession data), we estimate cross-sectional WLS regressions (weights = households; HC1 standard errors) of four distress outcomes on: the standardised label (EPC-modelled intensity, kWh/m²·yr, recent window), the standardised meter (metered kWh per household, 2024), and, in every specification, the standardised IMD income-deprivation score, which absorbs the first-order confounder of both energy use and distress. Outcomes are the 2024 LILEE fuel-poverty rate (%) and 2025 MoJ landlord possession claims, mortgage possession claims and repossessions per 1,000 households (all tenures). Each outcome is estimated three ways: label alone, meter alone, both together. Because possession rates per all-tenure household embed tenure composition (areas with more mortgaged owner-occupiers mechanically generate more mortgage claims per household), the mortgage-claims contrast is re-estimated with the Census 2021 mortgaged-household share as a control and, separately, with claims rebased to per 1,000 mortgaged households; landlord claims are treated symmetrically with the rented share and per-rented-household rates. Robustness variants use the E–G band share as the label, unweighted OLS, and an LSOA-level supplement.

### 4.6 Design statement

All estimates are ecological: area-level aggregates, cross-sectional association, no causal identification. Cross-level inference from area correlations to household behaviour is invalid in general [54], and nothing below should be read as "efficient homes cause fewer defaults" or "bills push households into arrears". The estimand is the information structure of the measures themselves: how much cross-area signal the label carries about realized consumption, and which measure co-moves with area distress. That estimand is exactly the one relevant for area-targeted policy (the 2030 mandate is targeted on certificates) and for portfolio-level underwriting analytics, both of which operate on aggregates of labels.

## 5. Results

### 5.1 The label carries almost no cross-area signal for realized consumption

Figure 1 plots the 2024 cross-section: each point is one of 318 local authorities, EPC-modelled consumption on the horizontal axis, metered consumption on the vertical, both in kWh per dwelling (household) per year. Two facts organise the whole paper.

First, the cloud lies below the 45-degree line: metered consumption falls short of the modelled benchmark in 100% of local authorities in 2022, 2023 and 2024 (98.4% already in 2019). The 2024 median ratio is 0.674 (10th percentile 0.497, 90th percentile 0.783); the extremes are 0.200 (Isles of Scilly, an off-gas, second-home artefact, annotated and excluded from any interpretation) and 0.955 (Brent).

Second, and more consequential for the label's use in credit and policy, the cloud has essentially no slope. The cross-area correlation between modelled and metered consumption in 2024 is $r = 0.019$ per dwelling (Spearman 0.102) and $r = 0.025$ on an intensity basis (Spearman 0.170); in 2019 the correlations are 0.013 and 0.034. Knowing an area's certificate-book rating provides almost no information about how much energy its households actually purchase. For comparison, the mean modelled intensity across local authorities is 230.1 kWh/m²·yr against a metered intensity (metered consumption over EPC mean floor area) of 149.3 kWh/m²·yr in 2024.

![](figures/Figure_1.png)

Figure 1: Metered versus EPC-modelled consumption, England and Wales local authorities, 2024. (`figures/Figure_1.png`) Each point is one local authority (size proportional to households). Horizontal axis: EPC-modelled energy use of certificates lodged 2020Q1–2024Q4 (mean kWh/m²·yr $\times$ mean certificate floor area, kWh per dwelling per year). Vertical axis: metered domestic gas plus electricity, 2024 (kWh per household per year). The dashed 45-degree line marks $\text{label} = \text{meter}$. All 318 local authorities lie below the line (median ratio 0.674); the cross-sectional correlation is $r = 0.019$. Modelled covers space heating, hot water and lighting at standard occupancy; metered covers all end uses at actual occupancy, a wedge that makes the shortfall conservative (like-for-like ratio 0.519, Section 5.2). Isles of Scilly (0.200) is an off-gas/second-home artefact.

Table 2 reports the national aggregates. The household-weighted national ratio is 0.652 in 2024 (metered 12,967 kWh per household against modelled 19,874 kWh per dwelling). Against the fixed 2020–2024 certificate window, the 2019 ratio was 0.763; the fall to 0.652 is entirely a crisis-era fall in metered consumption of roughly 14.5% between 2019 and 2022–24, consistent with the price-shock literature [44], not a widening of the measurement gap. Under contemporaneous windows the gap is stable: measured against certificates lodged 2015Q1–2019Q4, the 2019 national ratio is 0.649 (LA median 0.675; 100% of LAs below parity), economically indistinguishable from the 0.652 of 2024. The stock-consistent conclusion is that metered consumption runs at about 65% of the modelled benchmark in both periods, and that the certified benchmark barely moved while realized consumption absorbed the energy crisis.

Table 2: National aggregates, England and Wales. Metered = domestic gas + electricity per electricity meter. Modelled = certificates lodged 2020Q1–2024Q4 (household-weighted across LAs). Like-for-like restricts metered consumption to the SAP end-use scope using ECUK Table U3 shares (Section 4.2); the Census-household basis replaces the meter denominator (Section 4.3, computed for 2024).

| Year | Metered (kWh/hh) | Modelled (kWh/dwelling) | Headline ratio | Like-for-like (SAP scope) | Census-household basis |
|---|---|---|---|---|---|
| 2019 | 15,169 | 19,885 | 0.763 | 0.627 | n/a |
| 2022 | 12,793 | 19,881 | 0.643 | 0.514 | n/a |
| 2023 | 13,022 | 19,878 | 0.655 | 0.522 | n/a |
| 2024 | 12,967 | 19,874 | 0.652 | 0.519 | 0.698 |

Window-matched 2019 benchmark (certificates lodged 2015Q1–2019Q4): national ratio 0.649; LA median 0.675; 100% of LAs below parity.

### 5.2 The level is a band; the wedge deepens, not explains, the gap

Because the SAP figure excludes appliances and cooking while meters include them, the headline ratio overstates how much of the label is realized. Removing the ECUK appliances-and-cooking share (20.4% in 2024) from metered consumption gives a like-for-like 2024 ratio of 0.519: on common scope, households consume roughly half of what their area's certificates model (Table 2; full band by year in Appendix Table A1). In the other direction, rebasing the denominator from electricity meters to Census 2021 households raises the 2024 ratio to 0.698. The audit's maximum-parity bound (Census households plus a certificate-level intensity–floor-area correlation forced to its theoretical extreme of −1) reaches only 0.853 before the like-for-like scope correction pulls it back to approximately 0.67–0.71 (Appendix Table A2). No defensible construction reaches parity, and most plausible constructions lie between 0.52 and 0.70. Off-gas mismeasurement does not drive the result either: restricting to local authorities where gas meters are at least 70% of electricity meters ($n = 284$) the 2024 median ratio is 0.693; at the 85% threshold ($n = 199$) it is 0.700 (Appendix Table A4).

The pattern claims are invariant to all of the above: rescaling every area's ratio by a common factor changes neither the cross-area correlation ($r = 0.019$), nor the share of areas below any correspondingly rescaled line, nor the decile gradient to which we now turn.

### 5.3 The gap is socially graded: the prebound pattern at national scale

Figure 2 traces the household-weighted mean gap ratio across IMD deciles of England's 33,755 neighbourhoods (LSOAs). In 2024, households in the most deprived decile consume 60.2% of their local authority's modelled benchmark; the ratio rises monotonically from decile 6 to 83.0% in the least deprived decile (decile-1/decile-10 ratio 0.726). The same gradient holds in 2019 (0.691 to 0.969; ratio 0.713): the crisis shifted the whole profile down by roughly 0.09–0.14, but its shape (labels overstate realized consumption most in deprived areas) is stable across the largest energy-price shock in the sample period. In levels, metered consumption in the most deprived decile was 11,540 kWh per household in 2024 against 17,081 in the least deprived (ratio 0.676). The gradient is not an off-gas artefact: restricted to on-gas LSOAs it runs from 0.603 (decile 1) to 0.831 (decile 10). Full decile means for both years are in Appendix Table A3.

![](figures/Figure_2.png)

Figure 2: The performance gap by deprivation decile, England, 2019 versus 2024. (`figures/Figure_2.png`) Household-weighted mean of (LSOA metered kWh per household $\div$ its local authority's EPC-modelled kWh per dwelling), by IMD 2019 decile of 2021-LSOAs; decile 1 is most deprived. 2024: 0.602 (decile 1) rising to 0.830 (decile 10); 2019: 0.691 to 0.969. Modelled consumption is only openly published at local-authority level, so the within-LA gradient reflects metered differences (including dwelling size); the inference is ecological (area-level), not household-level.

This is the prebound pattern [7] measured against the deprivation distribution of an entire country: the areas whose housing the label rates as most energy-intensive are precisely the areas whose households buy the least energy relative to that rating, through some combination of smaller dwellings among certificates, under-heating, self-rationing and prepayment behaviour documented at household level in the literature [18,23]. Two further facts sharpen the pattern. Between local authorities, the gradient runs slightly the other way: a WLS regression of the log gap ratio on the standardised IMD score across 296 English LAs gives +0.0260 (HC1 SE 0.0083, $p = 0.0017$); more-deprived local authorities have marginally higher ratios, so the Figure 2 gradient is a within-LA, between-neighbourhood phenomenon, which is exactly where fuel-poverty targeting operates. The label and the meter also disagree about which areas are energy-intensive: across English LAs in 2024, deprivation is associated with higher modelled intensity (standardised coefficient +0.292, SE 0.073) but fewer E–G-rated certificates (−0.181, SE 0.042), while meters show deprived areas using less energy in total (−0.170, SE 0.065) though more per certificate floor-area square metre (+0.331, SE 0.056). An analyst ranking areas by "energy stress" would obtain materially different rankings from the label than from the meter.

### 5.4 Does the label survive the meter? Distress gradients under both measures

Table 3 and Figure 3 report the label-versus-meter comparison. Conditional on income deprivation, the label and the meter are entered alone and together for each of the four distress outcomes.

Table 3: Distress gradients under label and metered measures, England local authorities. WLS (weights = households), HC1 standard errors in parentheses; all regressors z-scored; income-deprivation score controlled in every specification; label = EPC-modelled intensity (kWh/m²·yr, 2020Q1–2024Q4 window); metered = kWh per household, 2024. Outcomes per 1,000 households (all tenures) except fuel poverty (%). The LILEE fuel-poverty metric embeds an EPC-based efficiency component; its label association is partly mechanical.

| Outcome ($n$, mean) | Label alone | Label, with metered | Metered alone | Metered, with label | $R^2$ (both) |
|---|---|---|---|---|---|
| Fuel poverty rate 2024, % (296, 9.72) | +0.760 (0.093) | +0.852 (0.098) | −0.154 (0.131), n.s. | −0.375 (0.085) | 0.556 |
| Landlord possession claims 2025 (295, 3.15) | −1.060 (0.185) | −1.171 (0.189) | +0.144 (0.192), n.s. | +0.450 (0.147) | 0.355 |
| Mortgage possession claims 2025 (295, 0.87) | −0.021 (0.021), n.s. | −0.055 (0.016) | +0.120 (0.014) | +0.135 (0.016) | 0.363 |
| Repossessions 2025 (295, 1.16) | −0.323 (0.100) | −0.382 (0.098) | +0.138 (0.082), n.s. | +0.238 (0.065) | 0.278 |

Three regularities stand out. First, for fuel poverty the label survives the meter (the label coefficient strengthens from +0.760 to +0.852 when metered consumption enters), but this is the one outcome where the finding is partly mechanical, because LILEE classifies households using an EPC-based efficiency component [16]; it should be read as internal consistency of label-based statistics, not as independent validation of the label. Notably, metered consumption is conditionally negative for fuel poverty (−0.375), consistent with fuel-poor areas under-consuming.

Second, for mortgage possession claims, the outcome closest to the green-mortgage risk argument, the meter dominates outright. Metered consumption alone carries a strong positive association (+0.120, SE 0.014); the label alone is null (−0.021, SE 0.021); jointly, the meter remains dominant (+0.135, SE 0.016) while the label turns significantly negative (−0.055, SE 0.016). Areas whose households buy more energy record more mortgage possession claims; areas whose certificates look worse record, if anything, fewer.

Third, for landlord claims and repossessions, the label survives conditioning on the meter but with a negative sign: worse-labelled areas have fewer court possession actions (landlord claims −1.171; repossessions −0.382), while higher metered use is associated with more of both (+0.450 and +0.238). Whatever the label is proxying for in these regressions (housing-stock vintage, tenure mix, urban form), it is not operating as "worse label, higher energy costs, more distress".

![](figures/Figure_3.png)

Figure 3: Distress gradients under label versus metered measures. (`figures/Figure_3.png`) Standardised WLS coefficients (95% confidence intervals, HC1) on the EPC label (blue) and metered consumption (yellow), alone and jointly, income deprivation controlled, for the 2024 LILEE fuel-poverty rate and 2025 MoJ landlord claims, mortgage claims and repossessions per 1,000 households (all tenures), England local authorities. Tenure-exposure robustness in Table 4.

Possession rates per all-tenure household embed tenure composition, so Table 4 re-estimates the two claims outcomes with Census 2021 tenure controls and rebased denominators. The mortgage-claims contrast survives: with the mortgaged-household share controlled, metered consumption stays positive and highly significant (+0.100, $p = 4.3 \times 10^{-6}$ per 1,000 all-tenure households; +0.453, $p = 4.3 \times 10^{-6}$ per 1,000 mortgaged households with the share controlled), while the label is negative in every specification. In the one uncontrolled per-mortgaged-household specification the metered coefficient is borderline (+0.150, $p = 0.051$); adding the tenure-share control, which is strongly warranted since the share itself enters significantly, restores the full contrast. For landlord claims, tenure adjustment strengthens the pattern: within rental exposure, higher metered use predicts more claims (+0.711 per 1,000 all-tenure households with the rented share controlled; +1.578 per 1,000 rented households) and worse-labelled areas still show fewer (−0.522 and −1.905). Tenure exposure was masking, not creating, the metered association.

Table 4: Tenure-exposure robustness for possession claims, England local authorities ($n = 295$). WLS (weights = households), HC1 standard errors; z-scored regressors; income deprivation controlled throughout; tenure shares and denominators from Census 2021 TS054 (mortgaged includes shared ownership; rented = social + private).

| Outcome and specification | Label | Metered | Tenure term | $R^2$ |
|---|---|---|---|---|
| Mortgage claims per 1,000 all-tenure hh, + mortgaged-share control | −0.049 (0.017, $p$ = 3.5e−03) | +0.100 (0.022, $p$ = 4.3e−06) | +0.070 ($p$ = 5.8e−03) | 0.392 |
| Mortgage claims per 1,000 mortgaged hh | −0.268 (0.076, $p$ = 3.9e−04) | +0.150 (0.077, $p$ = 5.1e−02) | n/a | 0.376 |
| Mortgage claims per 1,000 mortgaged hh, + mortgaged-share control | −0.316 (0.074, $p$ = 2.1e−05) | +0.453 (0.099, $p$ = 4.3e−06) | −0.610 ($p$ = 7.5e−04) | 0.486 |
| Landlord claims per 1,000 all-tenure hh, + rented-share control | −0.522 (0.138, $p$ = 1.6e−04) | +0.711 (0.133, $p$ = 8.2e−08) | +1.700 ($p$ = 5.5e−20) | 0.589 |
| Landlord claims per 1,000 rented hh | −1.905 (0.317, $p$ = 1.9e−09) | +1.578 (0.304, $p$ = 2.0e−07) | n/a | 0.260 |

Robustness checks preserve every qualitative conclusion (Appendix Table A5): measuring the label as the E–G certificate share reproduces the sign structure across all four outcomes; unweighted OLS reproduces it; and an LSOA-level supplement ($n = 33{,}754$) confirms that fuel-poor neighbourhoods under-consume conditional on income deprivation (metered coefficient −0.122, SE 0.024).

### 5.5 Reading the results together

The three findings discipline each other. Because the cross-area correlation between label and meter is $\sim 0.02$, the label and the meter are close to independent measures at area level; a distress regression that swaps one for the other is therefore not re-testing the same variable, and the sign structure in Tables 3–4 is informative. That structure runs counter to simple green-credit narratives in both directions: conditional on income deprivation and tenure exposure, worse-labelled areas record fewer court possession actions, while higher realized consumption predicts more of every court-based outcome. The area-level evidence is consistent with realized energy expenditure being the financially binding quantity, and with the label proxying for stock and neighbourhood characteristics that are, if anything, inversely related to court distress once deprivation is held fixed. All of this is associational and ecological; none of it identifies household-level mechanisms. It is, however, precisely at this aggregate level that portfolio underwriting standards, prudential risk weights and area-targeted mandates operate, and at that level the meter, not the label, carries the signal.


## 6. Discussion

### 6.1 What the near-zero correlation means for green credit

The result that organises the policy discussion is not the level of the gap (levels mix definition with behaviour, and we bound them accordingly) but the information result: across the 318 local authorities of England and Wales, the correlation between the certificate book's modelled consumption and metered consumption is 0.019. Green-mortgage products, and the prudential case for treating efficient collateral as lower-risk, are motivated by an affordability channel: better label → lower bills → more debt-service capacity [5,12,14]. At the area level at which portfolios, risk weights and mandates aggregate, the first link of that chain is close to noise. This does not contradict the loan-level finding that efficient-property mortgages perform better (the authors of the leading UK study themselves flag unobserved borrower selection as a candidate explanation in its working-paper version [15]), but it relocates the burden of proof. If labels do not track realized energy costs across areas, then label-based risk differentials are more plausibly selection effects (who buys new, efficient homes) than cash-flow effects, and a green supporting factor calibrated on labels would hard-wire a mismeasured input into capital requirements [4]. Our distress results point in the same direction: conditional on income deprivation and tenure exposure, the label's association with court-based distress is negative, while metered consumption, the realized-cost measure, is the one positively associated with mortgage claims, landlord claims and repossessions. Underwriting analytics that want the affordability channel should use the meter (or bills), not the label: the smart-meter research infrastructure used by Few et al. [11] shows certificate-to-meter reconciliation is already feasible at scale under consented access, and consent-based data-sharing routes could extend comparable access to lenders.

### 6.2 EPC reform in the Warm Homes Plan era

The UK is revisiting its home-energy policy architecture under the Warm Homes Plan, whose stated purpose is to cut energy bills by upgrading homes [3], and EPC reform sits inside that agenda. Our results give the reform a quantitative target and a distributional warning. On the quantitative target, the current baseline is an area-level rank correlation of 0.10 between modelled and metered consumption; any reformed metric should be benchmarked against metered outturns, area by area, before it is embedded in lending or regulation. The distributional warning is that, because the shortfall is largest in deprived areas (0.602 versus 0.830 across deciles), the bill-savings case for retrofit is most overstated exactly where retrofit subsidy is targeted. This does not argue against retrofit in deprived areas: the prebound literature implies the benefit there arrives substantially as warmth (restored comfort from under-heated baselines) rather than as bill reductions [7,8], and warmth has health value. It argues against financing structures that capitalise modelled savings: green mortgage top-ups, property-linked finance and "pay-as-you-save" instruments sized on SAP-modelled savings will systematically under-deliver cash flow in deprived areas, and the shortfall will be borne by the households least able to absorb it.

### 6.3 Targeting the 2030 rental mandate

The commitment to bring privately rented homes to EPC C by 2030 (qualified as applying "where practical, cost-effective and affordable" [1], and given a single compliance date of 1 October 2030 by the 2026 government response [2]) is targeted on the certificate. Two of our findings bear directly on its design. First, the label-versus-meter inversion (Section 5.3): deprivation is associated with higher modelled intensity but fewer E–G certificates, and with lower total metered consumption but higher metered intensity per certificate square metre. Which areas "most need" upgrading is therefore metric-dependent, and a band-based mandate does not necessarily concentrate effort where realized energy costs (or under-heating) are worst. Second, the compliance-cost side: landlords face an investment whose modelled return (bill savings passed through, or rent premia) is overstated most in deprived rental markets; meanwhile, conditional on income deprivation, court-based landlord-tenant distress per rented household is associated with high realized consumption, not with bad labels (Table 4). Mandate design that allowed metered-performance evidence as an alternative compliance route (demonstrating that a dwelling's realized intensity meets a threshold) would target the actual policy object (energy costs and carbon) rather than the model of it, would automatically absorb the reform of the certificate itself, and would give the mandate's own "practical, cost-effective and affordable" qualifier [1] an empirical rather than a modelled basis.

### 6.4 Fuel-poverty measurement

The LILEE fuel-poverty results are a caution about statistical circularity in policy targets. The official fuel-poverty metric embeds the label; the label therefore predicts fuel poverty partly by construction (Table 3), and this internal consistency can be mistaken for external validation in policy evaluation. Meanwhile the metered data show fuel-poor areas under-consuming conditional on income (−0.375 in the joint specification; −0.122 at LSOA level): the energy-affordability problem manifests as forgone consumption, not high recorded consumption, exactly as the household-level deprivation literature reports [23]. Fuel-poverty statistics built on metered under-consumption diagnostics (low absolute consumption conditional on household size and income) would identify a materially different, and arguably more policy-relevant, population than label-based measures.

## 7. Limitations

The first limitation is ecological inference: every estimate is an area-level association. Cross-level inference from area correlations to household behaviour is invalid in general [54]; nothing here estimates the household-level accuracy of an individual certificate, and no causal claim ("bills cause arrears"; "labels misprice individual mortgages") is made or supported. The area level is, however, the operative level for portfolio underwriting, prudential calibration and area-targeted mandates, which is why the design is informative despite this limit.

Second, certificates are a selected flow. EPC live tables describe certificates lodged (roughly 29.3 million, 2009–2026Q1), that is, dwellings sold, newly let or newly built, not the stock. Metered data cover all metered dwellings. The gap ratio therefore compares the certificate book's model to the whole area's meters. This selection cannot generate the near-zero cross-area correlation by itself (certified flows are large and their composition varies smoothly across areas), but it does mean the level of the ratio is not a stock-consistent prediction error, and we never present it as one.

Third, levels mix definition and behaviour. The headline 0.652 bundles end-use scope, occupancy assumptions, denominators and behaviour. We bound it (0.52–0.70) rather than decompose it; an area-level design cannot separate under-heating from model bias. The like-for-like scope correction uses a national end-use share (ECUK Table U3); no sub-national end-use split exists.

Fourth, the construction carries an aggregation-order bias. Modelled kWh per dwelling multiplies window-mean intensity by window-mean floor area. Between aggregation cells this bias is measured and negligible ($\pm 0.65\%$ at LA level); within cells the certificate-level covariance of intensity and floor area is not computable from open aggregates, is negative in the literature, and is bounded in Appendix Table A2: at its theoretical extreme it moves the national ratio to 0.797 before scope corrections pull it back below 0.71.

Fifth, off-gas fuels and denominator choices matter. Unmetered oil and LPG attenuate metered totals in off-gas areas (robustness in Appendix Table A4 restricts to on-gas areas); electricity meters exceed Census households by 7.0% and vary across areas with second homes and voids, an effect quantified in Section 4.3 and the reason the Isles of Scilly outlier is annotated as an artefact.

Sixth, outcome and timing conventions differ across sources. The DESNZ gas year runs mid-May to mid-May and is weather-corrected while electricity is calendar-year; MoJ possession claims are allocated to local authorities by court records, with roughly 2% of 2025 mortgage claims unallocated and excluded; LILEE fuel poverty mechanically embeds the label; IMD 2019 scores are re-based onto 2021 LSOAs with split children (5.33% of 2021 LSOAs) replicating parent scores and merges (0.35%) population-weighted.

Finally, the design admits a property-level extension. The certificate-level EPC register (address-level modelled consumption, floor area, band and lodgement date) requires a registration step for bulk access. A property-level companion study (LSOA-aggregated certificate data joined to the same metered panel, enabling stock-consistent and within-area estimates) is planned and will be registered before execution; the present paper's area-level design and all of its claims are stated so as to remain valid alongside that extension.

## 8. Conclusion

Joining two open national datasets that had never been combined, the modelled energy consumption of Britain's EPC certificate book and the metered consumption of its housing stock, yields three facts with direct consequences for energy and credit policy. Across the 318 local authorities of England and Wales, the label is nearly uninformative about realized consumption (r = 0.019). Metered consumption sits below the modelled benchmark in every single local authority, at a national ratio of about 0.65 that deepens to 0.52 on like-for-like scope; the shortfall is therefore not a definitional artefact, and the certificate book overstates the energy actually at stake. The overstatement is socially graded, largest in the most deprived neighbourhoods (0.60 versus 0.83); this is the prebound effect, visible across the deprivation distribution of an entire country. When label and meter compete to explain area-level distress, the meter dominates for the outcome that matters most for green credit: mortgage possession claims follow realized consumption, not the label, and the contrast survives tenure adjustment; the label's conditional association with court distress is negative throughout.

The constructive reading is not that energy certification is pointless; it is that the certificate currently measures a model, and the model is close to orthogonal, across areas, to the cash flows that matter for green credit and efficiency mandates. Metered data at national scale already exist, openly, at neighbourhood resolution. Certificates that are benchmarked against meters, financing that is sized on realized rather than modelled savings, and mandates that admit metered-performance compliance would align the policy instruments with the measurable object. Until then, the answer to the title's question, at the level where portfolios and policies aggregate, is that the label does not exactly lie, but it is close to uninformative about realized energy use.

## Data availability and declarations

Data and code availability: the complete pipeline (download, cleaning, analysis, figures) is provided in the paper repository (`code/01_download.py` … `04_figures.py`, Python, pinned dependencies): every figure and every number in this manuscript is reproduced by running the four scripts in order from public URLs. Raw data are open (OGL v3.0) and are not redistributed; the manifest records URL, retrieval date and SHA-256 checksum for each file. Processed panels (`la_panel.csv`, `lsoa_panel.parquet`) and the full analysis log (`analysis_output.txt`) accompany the repository. An independent QA audit reproduced all outputs byte-identically prior to drafting.

Declaration of interests: none.

Funding: no external funding.

Acknowledgement of sources: contains public sector information licensed under the Open Government Licence v3.0. Source: Office for National Statistics licensed under the Open Government Licence v3.0; contains OS data © Crown copyright and database right 2022. Census 2021 (TS054) estimates are © Crown copyright, ONS. DESNZ, MHCLG and MoJ statistics are Crown copyright, OGL v3.0.

## References

[1] Department for Energy Security and Net Zero, 2025. Improving the energy performance of privately rented homes. GOV.UK consultation outcome, published 30 September 2020, updated 7 February 2025 (accessed 15 July 2026). https://www.gov.uk/government/consultations/improving-the-energy-performance-of-privately-rented-homes

[2] Department for Energy Security and Net Zero, 2026. Improving the energy performance of privately rented homes: 2025 update – government response. GOV.UK, published 7 February 2025, government response 21 January 2026 (accessed 15 July 2026). https://www.gov.uk/government/consultations/improving-the-energy-performance-of-privately-rented-homes-2025-update

[3] Department for Energy Security and Net Zero, 2026. Warm Homes Plan. GOV.UK policy paper, published 21 January 2026, updated 18 March 2026 (accessed 15 July 2026). https://www.gov.uk/government/publications/warm-homes-plan

[4] Dafermos, Y., Nikolaidi, M., 2021. How can green differentiated capital requirements affect climate risks? A dynamic macrofinancial analysis. Journal of Financial Stability 54, 100871. https://doi.org/10.1016/j.jfs.2021.100871

[5] Guin, B., Korhonen, P., Moktan, S., 2022. Risk differentials between green and brown assets? Economics Letters 213, 110320. https://doi.org/10.1016/j.econlet.2022.110320

[6] Department for Energy Security and Net Zero, 2026. Standard Assessment Procedure. GOV.UK guidance, updated 8 June 2026 (accessed 15 July 2026). https://www.gov.uk/guidance/standard-assessment-procedure

[7] Sunikka-Blank, M., Galvin, R., 2012. Introducing the prebound effect: the gap between performance and actual energy consumption. Building Research & Information 40(3), 260–273. https://doi.org/10.1080/09613218.2012.690952

[8] Galvin, R., Sunikka-Blank, M., 2016. Quantification of (p)rebound effects in retrofit policies – Why does it matter? Energy 95, 415–424. https://doi.org/10.1016/j.energy.2015.12.034

[9] de Wilde, P., 2014. The gap between predicted and measured energy performance of buildings: A framework for investigation. Automation in Construction 41, 40–49. https://doi.org/10.1016/j.autcon.2014.02.009

[10] Majcen, D., Itard, L., Visscher, H., 2013. Theoretical vs. actual energy consumption of labelled dwellings in the Netherlands: Discrepancies and policy implications. Energy Policy 54, 125–136. https://doi.org/10.1016/j.enpol.2012.11.008

[11] Few, J., Manouseli, D., McKenna, E., Pullinger, M., Zapata-Webborn, E., Elam, S., Shipworth, D., Oreszczyn, T., 2023. The over-prediction of energy use by EPCs in Great Britain: A comparison of EPC-modelled and metered primary energy use intensity. Energy and Buildings 288, 113024. https://doi.org/10.1016/j.enbuild.2023.113024

[12] Kaza, N., Quercia, R.G., Tian, C.Y., 2014. Home Energy Efficiency and Mortgage Risks. Cityscape 16(1), 279–298. https://www.huduser.gov/portal/periodicals/cityscpe/vol16num1/ch16.pdf

[13] An, X., Pivo, G., 2020. Green Buildings in Commercial Mortgage-Backed Securities: The Effects of LEED and Energy Star Certification on Default Risk and Loan Terms. Real Estate Economics 48(1), 7–42. https://doi.org/10.1111/1540-6229.12228

[14] Billio, M., Costola, M., Pelizzon, L., Riedel, M., 2022. Buildings’ Energy Efficiency and the Probability of Mortgage Default: The Dutch Case. Journal of Real Estate Finance and Economics 65, 419–450. https://doi.org/10.1007/s11146-021-09838-0

[15] Guin, B., Korhonen, P., 2020. Does energy efficiency predict mortgage performance? Bank of England Staff Working Paper No. 852 (working-paper version of Guin, Korhonen & Moktan 2022). https://doi.org/10.2139/ssrn.3532373

[16] Department for Energy Security and Net Zero, 2026. Fuel poverty statistics methodology handbooks. GOV.UK guidance, updated 26 March 2026 (accessed 15 July 2026). https://www.gov.uk/government/publications/fuel-poverty-statistics-methodology-handbook

[17] Majcen, D., Itard, L., Visscher, H., 2013. Actual and theoretical gas consumption in Dutch dwellings: What causes the differences? Energy Policy 61, 460–471. https://doi.org/10.1016/j.enpol.2013.06.018

[18] van den Brom, P., Meijer, A., Visscher, H., 2018. Performance gaps in energy consumption: household groups and building characteristics. Building Research & Information 46(1), 54–70. https://doi.org/10.1080/09613218.2017.1312897

[19] Cozza, S., Chambers, J., Deb, C., Scartezzini, J.-L., Schlüter, A., Patel, M.K., 2020. Do energy performance certificates allow reliable predictions of actual energy consumption and savings? Learning from the Swiss national database. Energy and Buildings 224, 110235. https://doi.org/10.1016/j.enbuild.2020.110235

[20] Coyne, B., Denny, E., 2021. Mind the Energy Performance Gap: testing the accuracy of building Energy Performance Certificates in Ireland. Energy Efficiency 14(6), 57. https://doi.org/10.1007/s12053-021-09960-1

[21] Meles, T.H., Farrell, N., Curtis, J., 2023. How well do building energy performance certificates predict heat loss? Energy Efficiency 16(7), 74. https://doi.org/10.1007/s12053-023-10146-0

[22] Kelly, S., 2011. Do homes that are more energy efficient consume less energy? A structural equation model of the English residential sector. Energy 36(9), 5610–5620. https://doi.org/10.1016/j.energy.2011.07.009

[23] Anderson, W., White, V., Finney, A., 2012. Coping with low incomes and cold homes. Energy Policy 49, 40–52. https://doi.org/10.1016/j.enpol.2012.01.002

[24] Gram-Hanssen, K., 2013. Efficient technologies or user behaviour, which is the more important when reducing households’ energy consumption? Energy Efficiency 6, 447–457. https://doi.org/10.1007/s12053-012-9184-4

[25] Sorrell, S., Dimitropoulos, J., Sommerville, M., 2009. Empirical estimates of the direct rebound effect: A review. Energy Policy 37(4), 1356–1371. https://doi.org/10.1016/j.enpol.2008.11.026

[26] Aydin, E., Kok, N., Brounen, D., 2017. Energy efficiency and household behavior: the rebound effect in the residential sector. RAND Journal of Economics 48(3), 749–782. https://doi.org/10.1111/1756-2171.12190

[27] Allcott, H., Greenstone, M., 2012. Is There an Energy Efficiency Gap? Journal of Economic Perspectives 26(1), 3–28. https://doi.org/10.1257/jep.26.1.3

[28] Gerarden, T.D., Newell, R.G., Stavins, R.N., 2017. Assessing the Energy-Efficiency Gap. Journal of Economic Literature 55(4), 1486–1525. https://doi.org/10.1257/jel.20161360

[29] Metcalf, G.E., Hassett, K.A., 1999. Measuring the Energy Savings from Home Improvement Investments: Evidence from Monthly Billing Data. Review of Economics and Statistics 81(3), 516–528. https://doi.org/10.1162/003465399558274

[30] Fowlie, M., Greenstone, M., Wolfram, C., 2018. Do Energy Efficiency Investments Deliver? Evidence from the Weatherization Assistance Program. Quarterly Journal of Economics 133(3), 1597–1644. https://doi.org/10.1093/qje/qjy005

[31] Crawley, J., Biddulph, P., Northrop, P.J., Wingfield, J., Oreszczyn, T., Elwell, C., 2019. Quantifying the Measurement Error on England and Wales EPC Ratings. Energies 12(18), 3523. https://doi.org/10.3390/en12183523

[32] Hardy, A., Glew, D., 2019. An analysis of errors in the Energy Performance certificate database. Energy Policy 129, 1168–1178. https://doi.org/10.1016/j.enpol.2019.03.022

[33] Olaussen, J.O., Oust, A., Solstad, J.T., 2017. Energy performance certificates – Informing the informed or the indifferent? Energy Policy 111, 246–254. https://doi.org/10.1016/j.enpol.2017.09.029

[34] Stangenberg, L., van Wickeren, S., Zhang, L., 2026. The information value of energy labels: Evidence from the Dutch residential housing market. Ecological Economics 240, 108791. https://doi.org/10.1016/j.ecolecon.2025.108791

[35] Eichholtz, P., Kok, N., Quigley, J.M., 2010. Doing Well by Doing Good? Green Office Buildings. American Economic Review 100(5), 2492–2509. https://doi.org/10.1257/aer.100.5.2492

[36] Brounen, D., Kok, N., 2011. On the economics of energy labels in the housing market. Journal of Environmental Economics and Management 62(2), 166–179. https://doi.org/10.1016/j.jeem.2010.11.006

[37] Aydin, E., Brounen, D., Kok, N., 2020. The capitalization of energy efficiency: Evidence from the housing market. Journal of Urban Economics 117, 103243. https://doi.org/10.1016/j.jue.2020.103243

[38] Hyland, M., Lyons, R.C., Lyons, S., 2013. The value of domestic building energy efficiency – evidence from Ireland. Energy Economics 40, 943–952. https://doi.org/10.1016/j.eneco.2013.07.020

[39] Fuerst, F., McAllister, P., Nanda, A., Wyatt, P., 2015. Does energy efficiency matter to home-buyers? An investigation of EPC ratings and transaction prices in England. Energy Economics 48, 145–156. https://doi.org/10.1016/j.eneco.2014.12.012

[40] Pasichnyi, O., Wallin, J., Levihn, F., Shahrokni, H., Kordas, O., 2019. Energy performance certificates – New opportunities for data-enabled urban energy policy instruments? Energy Policy 127, 486–499. https://doi.org/10.1016/j.enpol.2018.11.051

[41] Ferentinos, K., Gibberd, A., Guin, B., 2023. Stranded houses? The price effect of a minimum energy efficiency standard. Energy Economics 120, 106555. https://doi.org/10.1016/j.eneco.2023.106555

[42] Bell, J., Battisti, G., Guin, B., 2023. The greening of lending: Evidence from banks’ pricing of energy efficiency before climate-related regulation. Economics Letters 230, 111212. https://doi.org/10.1016/j.econlet.2023.111212

[43] Longhi, S., 2015. Residential energy expenditures and the relevance of changes in household circumstances. Energy Economics 49, 440–450. https://doi.org/10.1016/j.eneco.2015.03.018

[44] Guan, Y., Yan, J., Shan, Y., Zhou, Y., Hang, Y., Li, R., et al., 2023. Burden of the global energy price crisis on households. Nature Energy 8, 304–316. https://doi.org/10.1038/s41560-023-01209-8

[45] Ministry of Housing, Communities and Local Government, 2026. Live tables on Energy Performance of Buildings Certificates: tables D1 and D3, domestic properties by local authority and quarter. GOV.UK statistical data set (accessed 15 July 2026). https://www.gov.uk/government/statistical-data-sets/live-tables-on-energy-performance-of-buildings-certificates

[46] Department for Energy Security and Net Zero, 2025. Stacked electricity consumption statistics data. GOV.UK statistical data set, updated 18 December 2025 (accessed 15 July 2026). https://www.gov.uk/government/statistical-data-sets/stacked-electricity-consumption-statistics-data

[47] Department for Energy Security and Net Zero, 2026. Stacked gas consumption statistics data. GOV.UK statistical data set, updated 5 May 2026 (accessed 15 July 2026). https://www.gov.uk/government/statistical-data-sets/stacked-gas-consumption-statistics-data

[48] Ministry of Housing, Communities and Local Government, 2019. English indices of deprivation 2019: File 7, all IoD2019 scores, ranks, deciles and population denominators. GOV.UK (accessed 15 July 2026). https://www.gov.uk/government/statistics/english-indices-of-deprivation-2019

[49] Department for Energy Security and Net Zero, 2026. Sub-regional fuel poverty data 2026 (2024 data): Low Income Low Energy Efficiency. GOV.UK (accessed 15 July 2026). https://www.gov.uk/government/statistics/sub-regional-fuel-poverty-data-2026-2024-data

[50] Ministry of Justice, 2026. Mortgage and landlord possession statistics: January to March 2026 (local-authority CSV bundle). GOV.UK (accessed 15 July 2026). https://www.gov.uk/government/statistics/mortgage-and-landlord-possession-statistics-january-to-march-2026

[51] Office for National Statistics, 2022. Census 2021, table TS054: Tenure of household. Nomis bulk data product (accessed 15 July 2026). https://www.nomisweb.co.uk/sources/census_2021_bulk

[52] Department for Energy Security and Net Zero, 2025. Energy Consumption in the UK (ECUK) 2025: end-use tables (Table U3). GOV.UK (accessed 15 July 2026). https://www.gov.uk/government/statistics/energy-consumption-in-the-uk-2025

[53] Office for National Statistics, Open Geography Portal, 2022. LSOA (2011) to LSOA (2021) to LAD (2022) Best Fit Lookup for England and Wales (LSOA11_LSOA21_LAD22_EW_LU_v5), ArcGIS FeatureServer (accessed 15 July 2026). https://services1.arcgis.com/ESMARspQHYMw9BZ9/ArcGIS/rest/services/LSOA11_LSOA21_LAD22_EW_LU_v5/FeatureServer/0

[54] Robinson, W.S., 1950. Ecological Correlations and the Behavior of Individuals. American Sociological Review 15(3), 351–357. https://doi.org/10.2307/2087176

## Appendix

### Table A1: Scope sensitivity, like-for-like (SAP-scope) ratios by year

Metered consumption restricted to the SAP end-use scope (space heating, hot water, lighting) by removing the ECUK 2025 Table U3 appliances-plus-cooking share of domestic end-use (UK, all fuels; national parameter). England and Wales, household-weighted.

| Year | Appliances + cooking share (ECUK U3) | SAP-scope metered (kWh/hh) | Like-for-like ratio | Headline ratio |
|---|---|---|---|---|
| 2019 | 17.8% | 12,472 | 0.627 | 0.763 |
| 2022 | 20.1% | 10,219 | 0.514 | 0.643 |
| 2023 | 20.3% | 10,378 | 0.522 | 0.655 |
| 2024 | 20.4% | 10,318 | 0.519 | 0.652 |

### Table A2: Denominator and aggregation-bias bounding of the 2024 national ratio

Assumption-transparent bounds from the independent audit of the pipeline (each row moves the construction in the direction favouring parity; Census households 24,783,164 vs 26,517,262 electricity meters, +7.0%; within-cell Jensen bounds use certificate-level $\mathrm{sd}(\text{intensity}) \approx 80$ kWh/m²·yr, $\mathrm{sd}(\text{floor area}) \approx 45$ m²).

| Adjustment (direction favouring parity) | 2024 national ratio |
|---|---|
| Headline (metered per electricity meter $\div$ modelled per certificate dwelling) | 0.652 |
| (a) Census 2021 households as denominator (+7.0%) | 0.698 |
| (b) Within-cell Jensen correction at plausible $\mathrm{corr}(\text{intensity, floor area}) = -0.3$ | 0.690 |
| (b′) Within-cell Jensen at the theoretical maximum $\mathrm{corr} = -1$ | 0.797 |
| (a) + (b′) stacked | 0.853 |
| (a) + (b′) + like-for-like SAP end-use scope | $\approx$ 0.67–0.71 |

Between-cell aggregation bias is measured directly and negligible: recomputing the national modelled figure from quarter-level products changes it by +0.02% (LA range −0.45% to +0.65%); $\mathrm{corr}(\text{cell intensity, cell floor area}) = -0.045$ across 6,557 LA-quarter cells. Pattern claims ($r = 0.019$; 100% of LAs below parity; the decile gradient) are invariant to all rows of this table.

### Table A3: Gap ratio by IMD 2019 decile of LSOA, England (household-weighted means)

| Decile (1 = most deprived) | 2019 | 2024 |
|---|---|---|
| 1 | 0.691 | 0.602 |
| 2 | 0.728 | 0.625 |
| 3 | 0.740 | 0.633 |
| 4 | 0.734 | 0.627 |
| 5 | 0.735 | 0.627 |
| 6 | 0.740 | 0.631 |
| 7 | 0.784 | 0.667 |
| 8 | 0.830 | 0.708 |
| 9 | 0.885 | 0.755 |
| 10 | 0.969 | 0.830 |
| Decile 1 $\div$ decile 10 | 0.713 | 0.726 |

Metered consumption levels: 2019, decile 1 = 13,250 and decile 10 = 19,938 kWh/hh (ratio 0.665); 2024, decile 1 = 11,540 and decile 10 = 17,081 kWh/hh (ratio 0.676).

### Table A4: Off-gas robustness, 2024

| Sample | $n$ (LAs) | Median gap ratio | p10 | p90 |
|---|---|---|---|---|
| All local authorities | 318 | 0.674 | 0.497 | 0.783 |
| Gas meters $\geq$ 70% of electricity meters | 284 | 0.693 | 0.564 | 0.794 |
| Gas meters $\geq$ 85% of electricity meters | 199 | 0.700 | 0.617 | 0.796 |

On-gas LSOAs only, 2024 decile gradient: decile 1 = 0.603, decile 10 = 0.831 (ratio 0.725).

### Table A5: Alternative specifications for the distress gradients

(a) Label measured as EPC share of E–G certificates (joint specification with metered, income controlled; WLS, HC1):

| Outcome | Label (E–G share) | Metered | $R^2$ |
|---|---|---|---|
| Fuel poverty rate 2024 (%) | +0.984 (0.135, $p$ = 3.5e−13) | +0.112 (0.111), n.s. | 0.543 |
| Landlord claims 2025 /1,000 hh | −1.166 (0.195, $p$ = 2.2e−09) | −0.170 (0.185), n.s. | 0.302 |
| Mortgage claims 2025 /1,000 hh | −0.033 (0.019, $p$ = 7.1e−02) | +0.111 (0.016) | 0.339 |
| Repossessions 2025 /1,000 hh | −0.383 (0.099, $p$ = 1.1e−04) | +0.035 (0.092), n.s. | 0.247 |

(b) Unweighted OLS, joint specification, label = modelled intensity:

| Outcome | Label | Metered |
|---|---|---|
| Fuel poverty rate 2024 (%) | +0.928 ($p$ = 5.1e−23) | −0.513 ($p$ = 7.3e−10) |
| Landlord claims 2025 /1,000 hh | −0.952 ($p$ = 1.7e−08) | +0.378 ($p$ = 4.0e−04) |
| Mortgage claims 2025 /1,000 hh | −0.050 ($p$ = 7.2e−04) | +0.109 ($p$ = 8.3e−09) |
| Repossessions 2025 /1,000 hh | −0.301 ($p$ = 4.0e−04) | +0.209 ($p$ = 1.3e−05) |

(c) LSOA-level supplement (England, 2024; $n = 33{,}754$): fuel-poverty rate on $z(\text{metered kWh/hh})$ with income deprivation controlled: −0.122 (SE 0.024); income coefficient +1.833; $R^2 = 0.232$.
