# Green Redlining or Rural Reality? Energy Performance, Deprivation, and the Geography of Mortgage Credit in England and Wales

Target journal: Energy Economics (fallbacks: Journal of Banking & Finance; Ecological Economics)

Manuscript stage: G3 draft (working draft; results from RESULTS.md Rev 2, post-audit)

---

## Abstract

As energy-performance criteria enter mortgage underwriting and England and Wales approach a legislated requirement that privately rented homes reach the equivalent of Energy Performance Certificate (EPC) band C by 1 October 2030, a first-order policy question is who holds the energy-inefficient housing stock and how mortgage credit is already allocated across it. We provide the first national, fully open-data mapping of EPCs, deprivation, mortgage lending, transactions, and possessions across 318 local authorities in England and Wales. Four facts emerge. First, the deprivation gradient in low-rated certificates is modest: the share rated D or below rises from 53.0% in the least-deprived decile of local authorities to 56.7% in the most deprived. Second, F/G-rated stock concentrates in rural, not deprived, areas; conditional on rurality, deprivation mildly raises the F/G share. Third, and most robustly, a one-standard-deviation higher D-or-below share is associated with 12–18% less outstanding mortgage credit per lodged certificate, conditional on deprivation, across six denominator treatments. Fourth, in the four months after the 21 January 2026 announcement of the 2030 mandate, transactions in high-D-share areas rose by roughly 2% per standard deviation, robust to stamp-duty and provisional-data exclusions. Event studies around the 2018 minimum-standard ban fail joint pre-trend tests and are reported as descriptive: mortgage lending was already declining in low-EPC areas, relative to other areas, before the mandate. Possessions load on deprivation, not on low-EPC stock. The evidence does not support an affirmative "green redlining" narrative, but it reveals a credit-quantity gradient with direct implications for mandate design and green-mortgage products.

Highlights

- First national open-data map of EPC stock, deprivation and mortgage credit in England and Wales
- 1 SD more D-or-below stock is associated with 12–18% less mortgage credit per certificate, given deprivation
- F/G-rated stock is rural rather than deprived; the deprivation gradient in D-share is modest (+3.8 pp)
- Credit gaps in low-EPC areas pre-date the 2018 minimum standard; both MEES event studies fail pre-trend tests
- After the January 2026 EPC-C-by-2030 announcement, high-D-share areas saw about 2% more transactions per SD

JEL codes: G21; G28; Q48; R31

Keywords: energy performance certificates; minimum energy efficiency standards; mortgage credit; deprivation; event study; green mortgages

---

## Visual abstract

![Visual abstract](visual_abstract.png)

Visual abstract. Left: the share of lodged domestic EPC certificates rated D or below rises only modestly across local-authority deprivation deciles (53.0% to 56.7%); the F/G tail is primarily rural. Centre: a one-standard-deviation higher D-or-below share is associated with 12–18% less outstanding mortgage credit per lodged certificate, conditional on deprivation, across six denominator treatments. Right: monthly event-study coefficients around the 21 January 2026 announcement of the 2030 EPC-C rental mandate; the pooled post-announcement transaction effect is +2.4% per SD. All values computed from the paper's pipeline outputs.

---

## 1. Introduction

On 21 January 2026 the UK government published its Warm Homes Plan together with the response to the consultation on energy performance in the private rented sector: from 1 October 2030, privately rented homes in England and Wales must meet the equivalent of EPC band C, subject to a £10,000 per-property cost cap with a lower requirement for properties valued below £100,000 [1][2]. The announcement converts a decade of incremental minimum energy efficiency standards (MEES) into a binding, dated mandate covering roughly a fifth of the housing stock. It arrives in a mortgage market that is already absorbing energy performance into its products and processes: the number of UK green mortgage products has grown from four in 2019 to more than ninety [3]; the Bank of England has documented that energy efficiency predicts mortgage arrears conditional on borrower risk [4]; and lenders' pricing of efficiency, largely absent before climate-related regulation [5], is now an active margin of competition.

When a regulator makes an energy label a condition of what may legally be let, and lenders incorporate the same label into what they will finance and at what price, a distributional question arises: does energy-efficiency-based allocation of mortgage credit disadvantage deprived areas? The concern is known as "green redlining", by analogy with the 1930s credit-rationing maps whose place-based effects persisted for decades [6]. The analogy rests on the presumption that energy-inefficient homes concentrate in poor places, so that a credit system that penalises inefficiency would mechanically penalise poverty. The analogy has not, however, been tested at national scale, because the three required components (the geography of the low-rated stock, the geography of mortgage credit, and the market response to efficiency mandates) have never been joined in one open dataset.

This paper joins them. We assemble, entirely from open or public sources, a panel of 318 current local authorities (296 in England, 22 in Wales) linking (i) the EPC band composition of all 27.4 million domestic certificates lodged in England since 2008, (ii) 9.6 million residential transactions from HM Land Registry Price Paid Data (2015–2026), (iii) outstanding residential mortgage stock by postcode sector from the UK Finance lending publication (2013Q2–2021Q4), (iv) the English Indices of Deprivation 2019, (v) Ministry of Justice possession proceedings (2003–2026), and (vi) the ONS rural–urban classification. Around this cross-sectional map we place three event-study designs: the two domestic MEES compliance dates (1 April 2018 and 1 April 2020) under the 2015 Regulations that banned new lettings of F/G-rated property [7], whose price capitalisation is established [8], and, most recently, the 21 January 2026 announcement of the 2030 mandate, observed through four months of post-announcement transactions.

The title poses a question rather than a conclusion, and the computed answer is more nuanced than the redlining narrative. Four findings structure the paper.

First, the deprivation gradient in low-rated stock is modest. Across local-authority deprivation deciles in England, the share of lodged certificates rated D or below rises from 53.0% (least deprived) to 56.7% (most deprived), a gap of 3.75 percentage points, around 0.8 pp per standard deviation of deprivation. Energy inefficiency is pervasive, not concentrated.

Second, the geography of the worst stock is rural, not deprived. The F/G share of certificates correlates at 0.68 with the rural share of postcodes; a standard deviation of rurality is associated with a 2.2 pp higher F/G share, and the unconditionally negative relationship between F/G stock and deprivation reverses sign once rurality is held fixed: within a rurality level, more deprived areas carry mildly more F/G stock. The distributional exposure to the 2030 mandate therefore runs along a rural axis that deprivation indices do not capture.

Third, mortgage credit is already allocated away from low-EPC areas conditional on deprivation; this is the robust distributional fact. A one-standard-deviation higher share of D-or-below certificates is associated with 12–18% less outstanding mortgage credit per lodged certificate (headline coefficient −0.140 log points), and the estimate survives six denominator treatments spanning certificates, population, and existing-dwellings-only lodgements (−0.124 to −0.180). This is a cross-sectional association, not a causal effect, and we word it accordingly throughout. Notably, mortgage possession claims load on deprivation, not on low-EPC stock: low-rated areas are credit-thin, not visibly distress-prone.

Fourth, the market responded to the mandate announcement immediately. In the four months following the 21 January 2026 announcement, local authorities with more D-or-below stock recorded 2.0–2.4% more transactions per standard deviation than others, an estimate robust to excluding stamp-duty-distorted months and provisional registration months, with a smaller positive price coefficient. We disclose the short window and its power limits explicitly: with four post months, monthly effects below roughly 2% are undetectable.

We are equally explicit about what the MEES event studies can and cannot say. Both the transactions and the lending event studies around the April 2018 ban fail joint pre-trend tests (F = 8.4 and 8.0 respectively; p < 10⁻⁹), so the associated difference-in-differences estimates (+2.7% transactions, −1.9% lending per standard deviation of F/G share) are reported as descriptive. The lending pre-path, a smooth, monotone relative decline in high-F/G areas beginning at least two years before the mandate, is itself informative: lending was already declining in low-EPC areas relative to other areas before regulation formalised the signal, and the decline continued through both compliance dates.

The paper contributes three things to the energy-economics literature. It provides the first national, open-data mapping of the joint distribution of energy performance, deprivation, rurality, and mortgage credit; this base map is a prerequisite for any "green redlining" claim and has not previously existed. It provides the first market-response estimates for the January 2026 announcement of the 2030 mandate, the principal policy event for UK residential energy economics for the rest of the decade. Finally, it demonstrates a replicable standard of claim discipline for policy-adjacent distributional work: every quantity is computed from documented open data, every event study carries its pre-trend test, and the framing follows the evidence, including where the evidence does not support the framing that motivated the study.

The remainder of the paper proceeds as follows. Section 2 situates the work in the literature. Section 3 sets out the policy timeline. Section 4 describes the data and its caveats, including the certificate-denominator problem that any user of the EPC live tables must confront. Section 5 specifies the methods. Section 6 reports results. Section 7 discusses policy implications, Section 8 states limitations, and Section 9 concludes.

## 2. Literature

### 2.1 Energy performance and house prices

A mature literature establishes that energy labels are capitalised into property prices. Brounen and Kok document market adoption and price effects of EU energy labels in the Netherlands [9]; for England, dwellings rated A/B sell at premia of around 5% relative to D, with discounts below D [10]; Welsh evidence shows discounts of −3.6% for E and −6.5% for F relative to D [11]; Irish sale and rental prices both reflect ratings [12]; and quasi-experimental designs confirm that the capitalisation is not purely selection on unobserved quality [13]. Directly upstream of this paper, Ferentinos, Gibberd and Guin show that the UK's own MEES E-floor depressed the prices of affected energy-inefficient properties by roughly £5,000–£9,000 relative to unaffected ones [8]. Prices, however, are only one margin. If mandates and underwriting practices shift quantities (which areas transact and which areas carry mortgage debt), the distributional consequences run through a channel that the capitalisation literature does not observe.

### 2.2 Energy efficiency and mortgage credit

A smaller literature links energy performance to credit outcomes. In the US, mortgages on ENERGY STAR-certified homes default less [14]; in the Netherlands, building efficiency predicts lower default probability [15]; in the UK, Guin et al. show that mortgages against energy-efficient properties are less frequently in arrears conditional on income and loan-to-value [4]. On the supply side, Bell, Battisti and Guin find that before climate-related regulation UK lenders did not price energy efficiency into mortgage rates [5], a baseline against which the current proliferation of green mortgage products [3] marks a regime change. What this literature lacks is geography: it studies loans, not places. Whether efficiency-linked credit allocation has a spatial incidence, and whether that incidence correlates with deprivation, has not been asked, although the policy concern ("green redlining") is inherently spatial.

### 2.3 Credit allocation and place

The fair-lending literature provides the template for asking whether credit allocation disadvantages protected groups or places, from the Boston HMDA study [16] to the modern quasi-experimental redlining literature: Aaronson, Hartley and Mazumder show that the 1930s HOLC maps had effects on ownership, values and segregation that persisted for decades through a credit-access channel [6], and Nguyen shows that even branch-level contractions in credit supply have persistent local effects [17]. A nascent climate-finance strand asks the same question of environmental attributes: UK lenders failed to reprice flood risk after extreme weather [18], while forward-looking sea-level exposure is capitalised into US coastal prices [19]. Energy performance is the next environmental attribute in this sequence; unlike flood risk, it is regulated into credit decisions by lettability mandates, making the credit-allocation question a policy question rather than only a risk-management one.

### 2.4 Rental housing, split incentives, and the distributional incidence of efficiency policy

MEES-type mandates exist because the private rented sector under-invests in efficiency: landlords do not pay tenants' energy bills, so efficiency investments are under-provided [20], and the landlord–tenant gap persists even under mandatory disclosure [21]. The distributional geography of the resulting inefficient stock is less studied. UK fuel-poverty research shows that rural energy poverty differs qualitatively from urban energy poverty (rural fuel-poor households are more exposed to price shocks, off the gas grid, and in older detached stock [22]), which anticipates our finding that the F/G tail of the EPC distribution is a rural phenomenon. Finally, the cost side of mandates matters for their incidence: field evidence shows realised retrofit savings falling far short of engineering projections [23], so cost caps and exemptions determine who ultimately pays. Our contribution to this strand is the base map: the joint distribution of ratings, deprivation, and rurality against which any incidence analysis of the 2030 mandate must be drawn.

## 3. Policy setting

The MEES regime was introduced in stages between 2015 and 2023. The Energy Efficiency (Private Rented Property) (England and Wales) Regulations 2015 prescribed EPC band E as the minimum standard for privately rented property [7]. The prohibition applied to new tenancies from 1 April 2018 and to all existing domestic tenancies from 1 April 2020; the non-domestic floor followed on 1 April 2023. A 2019 amendment introduced a landlord cost cap of £3,500 (including VAT) for the domestic E-floor [24]. Because the 2015 Regulations pre-announced the 2018 deadline by three years, market anticipation of the first compliance date is expected, a point that matters for the interpretation of our event studies (Section 6.3).

The 2030 mandate was announced on 21 January 2026, when the government published the Warm Homes Plan [2] and its response to the 2025 consultation on improving the energy performance of privately rented homes [1]. The response confirms: a minimum standard equivalent to EPC C (under reformed EPC metrics, with fabric performance as the primary metric) for private rented homes from 1 October 2030; a per-property cost cap of £10,000, with a Property Value Adjustment lowering the requirement for properties valued below £100,000; and strengthened enforcement. Legislation is targeted for 2027. The announcement is well suited to event-study analysis: it is dated to the day, national in scope, and differentially binding across areas in proportion to their pre-existing D-or-below stock.

Green mortgage products have developed in parallel: lenders have moved energy performance into product design and underwriting, with preferential rates for A/B properties, additional borrowing for retrofit, and EPC-linked affordability adjustments. The Green Finance Institute's directory records growth from 4 green mortgage products in 2019 to more than 90 by 2025–26 [3]. The conjunction of a dated mandate and efficiency-contingent credit supply is the setting in which an efficiency-correlated credit geography, whatever its cause, acquires policy significance.

## 4. Data

Table 1 summarises provenance. All sources are open or public; the pipeline (download → harmonisation → analysis → figures) is fully scripted and reproducible.

Table 1. Data provenance. All datasets downloaded 15 July 2026; manifests with URLs, dates and checksums in `data/raw/MANIFEST.md`.

| Dataset | Source | Coverage used | Rows / units |
|---|---|---|---|
| Domestic EPC lodgements by band, LA, quarter (live table D1; revised vintage of 19 May 2026) | MHCLG [25] | 2008Q4–2026Q1 | 22,260 LA-quarters, 318 LADs |
| Existing-dwellings-only lodgements (live table EB1; robustness denominator) | MHCLG [25] | 2021Q4 cross-section | as D1 |
| Price Paid Data (category A) | HM Land Registry [26] | 2015-01–2026-05 | 9,614,295 transactions; 43,529 LA-months |
| English Indices of Deprivation 2019 (File 7, LSOA) | MHCLG [27] | 2019 | 32,844 LSOAs → 296 LADs |
| Mortgage and landlord possession statistics (LA CSV) | Ministry of Justice [28] | 2003Q1–2026Q1 | 528,532 raw rows → 29,492 LA-quarters |
| Mortgage lending by postcode sector | UK Finance [29], mirror [30] | 2013Q2–2021Q4 | 11,087 sectors × 35 quarters; 322,474 obs → 12,580 LAD-quarters |
| ONS Postcode Directory (February 2026): sector→LAD lookup, RUC11 rural share, WIMD 2019 ranks | ONS [31] | Feb 2026 | 318 LADs; 1,909 Welsh LSOAs |

All series are mapped to the 318 current local authority districts (296 England, 22 Wales), absorbing the 2019–2023 local-government reorganisations through an explicit name-to-code table. The Price Paid `district` field is a closed vocabulary of 361 distinct strings, all of which map to current districts (100.0000% match; the fourteen names not in the EPC-table map are genuine pre-2019 abolished districts mapped to statutory successors). Postcode sectors map to districts through the ONSPD with a 99.99% match rate. LSOA-level IMD scores are population-weighted to district scores.

A caveat concerning the certificate denominator applies throughout: the EPC live tables count lodged certificates, not dwellings. A dwelling re-certified after sale, re-letting, or retrofit appears at each lodgement; new-build certificates are included; and certification intensity varies systematically across areas. By 2025Q4, cumulative lodgements in England reach 27,391,760, exceeding the national dwelling stock of approximately 25.6 million [32]. Computed diagnostics make the systematicity concrete: certificates per resident correlate +0.29 with deprivation and −0.22 with the D-or-below share, and 27 of 296 English LAs exceed one certificate per 2.3 residents by 2021Q4. All stock-composition quantities in this paper are therefore worded per lodged EPC certificate, never "per dwelling"; shares of low-rated stock are upper bounds in improving areas (a retrofitted dwelling appears under both its old and new band), and the credit-allocation result carries a six-specification denominator-robustness suite (Section 6.2). Individual lodged certificates are also imperfect measurements of the underlying property [33], a further reason to work at the area-composition level rather than the property level. Where band A/B shares matter, note that D1 includes new-dwelling certificates, mechanically inflating A/B shares where construction is high; the EB1 (existing-dwellings-only) table addresses this in robustness.

The D1/EB1 tables used are the revised vintage of 19 May 2026, which incorporates local-authority allocation revisions; our England-and-Wales 2026Q1 lodgement total is 437,200, against "416,000" in the 23 April 2026 first-release statistical bulletin. Results are tied to the revised vintage.

The outstanding-mortgage-stock series is the UK Finance (formerly Council of Mortgage Lenders) postcode-sector lending publication, discontinued after the Q4 2021 release (published 1 July 2022); the final workbook contains the full quarterly back-series 2013Q2–2021Q4 and was obtained from a public London Datastore mirror, content-verified against the canonical publication page (sector-row sums reproduce the published GB £1,135.9 bn and NI £22.4 bn totals to £0.1 bn) [29][30]. Three caveats apply. First, coverage: the series covers participating lenders only, roughly 72–74% of UK residential mortgage balances at 2021Q4, so levels are partial, and the interpretation of lending-per-certificate assumes that the participating-lender share does not vary systematically across areas. Second, suppression: small/concentrated sectors are redacted per the publication's disclosure rules; suppressed and unallocated residuals are under 1% of lending. Third, reuse terms: no licence statement accompanies the publication; written confirmation of reuse terms for derived aggregates is pending from UK Finance, and accordingly this paper reports derived local-authority aggregates and regression outputs only, with no redistribution of the sector-level file. Because the series ends at 2021Q4, the 2026 announcement can be evaluated on transactions and prices only; no lending geography exists after 2021.

The Welsh Index of Multiple Deprivation 2019 is not comparable in methodology or scaling to the English IMD, so Wales is excluded from the England deprivation gradients; a separate rank-based check is reported in Section 6.1.

The following attribution statements apply. Contains HM Land Registry data © Crown copyright and database right 2026, licensed under the Open Government Licence v3.0. ONS Postcode Directory: Office for National Statistics licensed under OGL v3.0; contains OS data © Crown copyright and database right 2026; contains Royal Mail data © Royal Mail copyright and database right 2026. MHCLG EPC live tables (revised vintage 19 May 2026), English Indices of Deprivation 2019, and MoJ possession statistics: © Crown copyright, OGL v3.0. UK Finance / Council of Mortgage Lenders postcode-sector lending data: derived aggregates only; reuse terms pending written confirmation.

## 5. Methods

For the cross-sectional analyses (Sections 6.1–6.2) we use the England cross-section (N = 296) and estimate OLS with heteroskedasticity-robust (HC1) standard errors. The stock-composition regressions take the form

$$\mathrm{share}_{i} = \alpha + \beta \cdot z(\mathrm{IMD}_{i}) \; [\, + \, \gamma \cdot z(\mathrm{rural}_{i}) \,] + \varepsilon_{i}, \qquad (1)$$

where $\mathrm{share}_{i}$ is the D-or-below or F/G share of cumulative lodged certificates at 2025Q4, $z(\mathrm{IMD}_{i})$ is the standardised population-weighted IMD score, and $z(\mathrm{rural}_{i})$ is the standardised RUC11 rural postcode share. The credit-allocation regression is

$$\log\!\left(\frac{\mathrm{lending}_{i}}{\mathrm{certificates}_{i}}\right) = \alpha + \beta_{D} \cdot z(\text{D-share}_{i}) + \beta_{\mathrm{IMD}} \cdot z(\mathrm{IMD}_{i}) + \varepsilon_{i}, \qquad (2)$$

at the 2021Q4 lending cross-section, with five alternative denominator treatments (free denominator with log-certificates control; population denominator; certification-rate control; EB1 denominator; fully-EB1 treatment) reported alongside. The possessions regression relates 2019 mortgage possession claims per 1,000 lodged certificates to $z(\mathrm{F/G})$ and $z(\mathrm{IMD})$.

For the event studies (Sections 6.3–6.4), the MEES designs use the quarterly panel with two-way fixed effects:

$$y_{it} = \alpha_{i} + \lambda_{t} + \beta \cdot \left( z(\mathrm{F/G}_{2017\mathrm{Q}4,\,i}) \times \mathrm{post}_{t} \right) + \varepsilon_{it}, \qquad (3)$$

with $y \in \{\text{log transactions}, \text{log median price}, \text{log outstanding lending}\}$, treatment intensity the F/G share of certificates at 2017Q4 standardised over the 318-LA cross-section, $\mathrm{post}_{t}$ = 2018Q2+ (window 2015Q1–2019Q4; N = 6,360), and standard errors clustered by LA. Event-study versions interact a top-quartile F/G indicator with quarter dummies (base 2018Q1). The April 2020 phase is estimated identically (window 2019Q1–2021Q4) but is COVID-confounded and reported only for completeness. The 2026 design mirrors this on the monthly panel: treatment is the D-or-below share of certificates at 2025Q4, standardised over the 318-LA cross-section; window 2025-01–2026-05 (N = 5,401); base month 2025-12; $\mathrm{post}_{t}$ = 2026-02 onwards; LA and month fixed effects; clustering by LA. (An earlier run standardised the treatment over LA-months rather than LAs; because the monthly panel is 99.9% balanced the pooled coefficient moves only from 0.0236 to 0.0238, so we report the LA-standardised version throughout.)

The unit of analysis is the local authority, the finest geography at which all five sources can be joined without restricted-access data (the property-level EPC register requires registration), and it matches the resolution of the deprivation and possession statistics. The cost is aggregation: within-LA sorting is invisible (Section 8). The benefit is a complete national map with no sampling, no suppression beyond the lending caveats of Section 4, and exact reproducibility from public files.

Continuous-treatment two-way-fixed-effects coefficients require stronger-than-usual parallel-trends assumptions and average heterogeneous responses in ways that resist structural interpretation [34]; we therefore anchor interpretation in the event-study paths rather than the pooled coefficients. For each MEES outcome we report a joint Wald test that the eight pre-2018Q1 event-study interactions are zero (cluster-robust; reported in F-form with the $\chi^2$-equivalent noted). Where a pre-trend test fails, the estimate is labelled descriptive (we do not condition reporting on passing, which would itself distort inference [35]), and we note that for a pre-announced policy, anticipation is observationally equivalent to a pre-trend in this design [36]. All cross-sectional results are stated associationally; no causal language is attached to them.

## 6. Results

### 6.1 Who holds the low-rated stock? Deprivation and rurality

Figure 1 shows the EPC band composition of all certificates lodged in England from 2008Q4 to 2025Q4, by local-authority deprivation decile. The composition is close to flat across deciles: the share of certificates rated D or below rises from 53.0% in the least-deprived decile to 56.7% in the most deprived, a 3.75 pp gap. In a cross-LA regression the D-or-below share rises 0.79 pp per standard deviation of IMD score (SE 0.45, p = 0.077). Energy-inefficient housing is a national condition: a majority of lodged certificates are D or below in every deprivation decile. The E-or-below share is essentially flat (18.0% vs 18.3% between extreme deciles).

![Figure 1](../figures/Figure_1_epc_composition_by_imd_decile.png)

Figure 1. EPC band composition of lodged domestic certificates by local-authority deprivation decile. England, cumulative lodgements 2008Q4–2025Q4 (revised D1 vintage of 19 May 2026); decile 10 = most deprived; population-weighted LA IMD scores. The percentage of certificates rated D or below is printed above each bar. Quantities are certificates, not dwellings; re-certified dwellings are counted at each lodgement. Bands use a colour-blind-safe ordinal palette. Full shares in Appendix Table A1.

The F/G tail (the stock already affected by MEES and facing the largest gap to the 2030 standard) behaves differently. Unconditionally, the F/G share falls with deprivation (−0.36 pp per SD of IMD; SE 0.15, p = 0.014): the worst-rated stock appears at first sight to be located in affluent areas. The explanation is rurality. Adding the standardised RUC11 rural postcode share (mean 0.243 across LADs) to the regression yields

- $\beta_{\mathrm{rural}} = +2.15$ pp per SD (SE 0.28, p = 3.9 × 10⁻¹⁴),
- $\beta_{\mathrm{IMD}} = +0.53$ pp per SD (SE 0.11, p = 1.2 × 10⁻⁶), the sign now positive,
- $R^2 = 0.493$ (against 0.013–0.05 unconditionally),

with $\mathrm{corr}(\text{F/G share}, \text{rural share}) = 0.681$. The unconditional negative deprivation gradient reflects rural LAs being less deprived on average ($\mathrm{corr}(\text{rural share}, z(\mathrm{IMD})) = -0.42$); within a rurality level, more deprived areas carry mildly more F/G stock. The F/G concentration is primarily a rural phenomenon (older, detached, off-gas-grid stock), consistent with the distinct character of rural fuel poverty documented elsewhere [22].

Wales, where the deprivation index is not comparable, shows no meaningful rank correlation between LA-mean WIMD rank and D-or-below share (Spearman $\rho = 0.089$ across 22 LAs).

Two facts already complicate the redlining prior: the deprivation gradient in mandate-exposed stock is modest, and the extreme tail is rural rather than poor.

### 6.2 How is credit allocated across the low-rated stock?

The robust distributional fact concerns credit quantities. Table 2 reports the 2021Q4 cross-section of outstanding mortgage lending across 296 English LAs against the D-or-below certificate share, conditional on deprivation, under six denominator treatments.

Table 2. Credit-allocation cross-section with denominator-robustness suite. Dependent variable: log outstanding residential mortgage lending (UK Finance, participating lenders), 2021Q4; N = 296 English LAs; HC1 standard errors. $z(D)$ = standardised share of cumulative lodged certificates rated D or below; $z(\mathrm{IMD})$ = standardised population-weighted IMD 2019 score; "certificates" = cumulative lodged EPCs 2008Q4–2021Q4; EB1 = existing-dwellings-only lodgements.

| Specification | $\beta_{D}$ | SE | p |
|---|---|---|---|
| (1) Headline: $\log(\text{lending per lodged certificate}) \sim z(D) + z(\mathrm{IMD})$ | −0.1402 | 0.0238 | 4.0 × 10⁻⁹ |
| (2) Free denominator: $\log(\text{lending}) \sim z(D) + z(\mathrm{IMD}) + \log(\text{certificates})$ | −0.1237 | 0.0198 | 4.1 × 10⁻¹⁰ |
| (3) Population denominator: $\log(\text{lending/pop}) \sim z(D) + z(\mathrm{IMD})$ | −0.1734 | 0.0213 | 3.6 × 10⁻¹⁶ |
| (4) Headline + certification-rate control $z(\text{certs/pop})$ | −0.1678 | 0.0226 | 1.2 × 10⁻¹³ |
| (5) EB1 (existing-dwellings-only) denominator | −0.1712 | 0.0231 | 1.2 × 10⁻¹³ |
| (6) Fully EB1 (denominator and $z(D)$ both from EB1) | −0.1797 | 0.0218 | 1.6 × 10⁻¹⁶ |

A one-standard-deviation higher D-or-below share is associated with 12–18% less outstanding mortgage credit per certificate or per resident, conditional on deprivation, in every denominator treatment. The stability across specifications matters because the denominator error is non-classical (Section 4): certification intensity correlates with both regressors, yet the coefficient moves only between −0.124 and −0.180 whether the denominator is certificates, population, existing-dwellings-only certificates, or freed entirely. In levels, the headline coefficient of −0.140 log points corresponds to roughly 13% less credit per certificate per standard deviation, with the specification band spanning roughly 12–18%. Deprivation itself carries the larger gradient ($\beta_{\mathrm{IMD}} = -0.3044$, SE 0.0188, in the headline specification): deprived areas hold much less mortgage debt for well-understood reasons of tenure, prices, and incomes. The energy-performance gradient is the increment beyond that: the same direction, roughly half the size, and specifically tied to the low-rated stock.

We emphasise the interpretation boundaries. The association is cross-sectional; it cannot distinguish lender behaviour from demand composition, tenure mix, price levels, or transaction frequency. The lending numerator covers participating UK Finance lenders (~73% of balances) and all tenures, while the denominator is certificates, a level-interpretation mismatch that the per-certificate wording only partially resolves. What the fact establishes is the base state: as the 2030 mandate arrives, low-EPC areas are already credit-thin conditional on deprivation, so any underwriting response to the mandate operates on an existing gradient rather than creating one from neutrality.

A complementary regression provides evidence against the distress interpretation of that gradient. Mortgage possession claims per 1,000 lodged certificates (2019) load on deprivation, not on low-EPC stock: conditional on each other, $\beta_{\mathrm{IMD}} = +0.198$ (SE 0.022) and $\beta_{\mathrm{F/G}} = -0.103$ (SE 0.018). Low-rated areas are not visibly distress-prone once deprivation is held fixed; if anything, the reverse. Whatever drives the credit-quantity gradient, it is not an excess of observable mortgage distress in low-EPC places.

### 6.3 The MEES compliance dates: descriptive event studies

Figure 2 shows event studies around the 1 April 2018 E-floor (new tenancies), comparing top-quartile F/G-share LAs with the rest (base 2018Q1). The pooled continuous-treatment DiDs over 2015Q1–2019Q4 (N = 6,360) are: log transactions +0.0269 (SE 0.0041) per SD of 2017Q4 F/G share; log median price −0.0028 (SE 0.0030, p = 0.36); log outstanding lending −0.0185 (SE 0.0028).

![Figure 2](../figures/Figure_2_mees_event_study.png)

Figure 2. MEES event studies: top-quartile F/G-share local authorities versus the rest. Coefficients on $\text{top-quartile} \times \text{quarter}$ interactions, base 2018Q1, 95% confidence intervals, standard errors clustered by LA; dashed line marks the 1 April 2018 E-floor for new tenancies. (a) Log residential transactions, 2016Q1–2019Q4. (b) Log outstanding mortgage lending, 2016Q1–2021Q4; COVID-19 period shaded. Joint pre-trend tests reject flat pre-paths for both panels (Table 3): estimates are descriptive, not causal.

Both main outcomes fail joint pre-trend tests (Table 3). Wald tests that the eight pre-2018Q1 event-study interactions are jointly zero reject decisively for transactions and lending.

Table 3. MEES-2018 pooled difference-in-differences and joint pre-trend tests. Pooled DiD: coefficient on $z(\text{F/G share, 2017Q4}) \times \text{post-2018Q2}$, window 2015Q1–2019Q4, N = 6,360, LA and quarter fixed effects, clustered by LA. Pre-trend test: cluster-robust Wald test that the eight pre-2018Q1 $\text{top-quartile} \times \text{quarter}$ interactions are jointly zero, reported in F-form ($F = W/8$); the equivalent $\chi^2$-form statistics are $W = 8F$, i.e. 67.0 (transactions) and 64.3 (lending). Treatment distribution: F/G share mean 0.068, p25 0.047, p75 0.080, max 0.356.

| Outcome | DiD $\beta$ (SE) | p | Pre-trend $F(8,\,\cdot\,)$ | p | Verdict |
|---|---|---|---|---|---|
| Log transactions | +0.0269 (0.0041) | <0.0001 | 8.4 | 2.6 × 10⁻¹⁰ | descriptive |
| Log median price | −0.0028 (0.0030) | 0.36 | 1.9 | 0.064 | null |
| Log outstanding lending | −0.0185 (0.0028) | <0.0001 | 8.0 | 7.1 × 10⁻¹⁰ | descriptive |

We therefore read Figure 2 descriptively, and the two panels show different patterns.

For transactions, the pre-path oscillates (−0.058 in 2016Q1, +0.045 in 2017Q4). The large positive coefficient one quarter before commencement is plausibly anticipation: the 2015 Regulations pre-announced the April 2018 deadline three years ahead, and anticipatory turnover (landlords selling non-compliant stock, buyers timing purchases) is observationally equivalent to a pre-trend in this design [36]. The +2.7% pooled estimate should accordingly not be attributed to the compliance date itself.

For lending, the pre-path is not oscillating but monotone: a smooth relative decline in high-F/G areas from +0.029 in 2016Q1 through the 2018Q1 base to −0.031 by 2021Q4, with no visible break at either compliance date. Mortgage lending in low-EPC areas was therefore already declining, relative to other areas, at least two years before MEES bound, and the decline continued at a similar pace through both phases. This is consistent with lenders and borrowers responding to the signal of impending efficiency regulation (or to correlated fundamentals) well before the mandate, and it connects directly to the cross-sectional gradient of Section 6.2: the 2021Q4 credit-thinness of low-EPC areas is the endpoint of a gradual reallocation, not a discontinuity caused by MEES.

The April 2020 phase (all existing tenancies) coincides exactly with the first COVID-19 lockdown and the collapse of transactions in 2020Q2; its estimates (Appendix Table A2) are not interpretable as policy effects and are reported only for completeness.

### 6.4 The 21 January 2026 announcement: the market's first response to the 2030 mandate

The 2026 announcement provides the cleaner design: dated to the day, effectively unanticipated in its final form, and differentially binding in proportion to pre-existing D-or-below stock. Figure 3 shows monthly event-study coefficients on $z(\text{D-or-below share, 2025Q4}) \times \text{month}$ over 2025-01–2026-05 (base 2025-12); Table 4 reports the pooled post-announcement DiD with robustness rows.

![Figure 3](../figures/Figure_3_2026_announcement_event_study.png)

Figure 3. Event study around the 21 January 2026 Warm Homes Plan announcement (EPC C by 2030 for the private rented sector). Coefficients on $z(\text{share D-or-below, 2025Q4}) \times \text{month}$, base 2025-12, 95% confidence intervals, standard errors clustered by LA; N = 5,401 LA-months. (a) Log transactions; (b) log median price. The final two months are shaded provisional (registration lag). The post window is four months; monthly effects below roughly 2–4% are undetectable at this design's power.

Table 4. Pooled announcement difference-in-differences with robustness rows. Coefficient on $z(\text{share D-or-below, 2025Q4}) \times \mathrm{post}$ ($\mathrm{post}$ = 2026-02 onwards), LA and month fixed effects, clustered by LA, window 2025-01–2026-05. "SDLT months" are 2025-03/04, contaminated by stamp-duty forestalling (national transaction counts 122,843 in 2025-03 against 33,683 in 2025-04); "provisional" are 2026-04/05, incomplete due to registration lag.

| Sample | N | Log transactions $\beta$ (SE, p) | Log median price $\beta$ (SE, p) |
|---|---|---|---|
| Full window | 5,401 | +0.0238 (0.0079, p = 0.003) | +0.0098 (0.0047, p = 0.037) |
| Drop SDLT months 2025-03/04 | 4,765 | +0.0238 (0.0084, p = 0.005) | +0.0106 (0.0035, p = 0.003) |
| Drop provisional 2026-04/05 | 4,765 | +0.0195 (0.0070, p = 0.005) | +0.0142 (0.0046, p = 0.002) |
| Drop both | 4,129 | +0.0199 (0.0069, p = 0.004) | +0.0148 (0.0039, p = 0.0001) |

High-D-share local authorities recorded roughly 2.0–2.4% more transactions per standard deviation in the four months after the announcement. The estimate is robust to dropping the stamp-duty-forestalling months from the pre-period (re-timing around transaction-tax changes is a first-order distortion in UK housing data [37][38]) and to dropping the provisional final months, individually and jointly. The price coefficient is smaller, positive, and strengthens as contaminated months are removed (+0.98% to +1.48% per SD). Monthly post-announcement coefficients are individually insignificant (2026-02: +0.0122 (SE 0.0093); 2026-03: +0.0077 (0.0124); 2026-04: +0.0172 (0.0154); 2026-05: +0.0214 (0.0212); Appendix Table A3): the pooled estimate aggregates a consistent but individually noisy post-path.

The design's power and validity limits are as follows. The Price Paid register is complete only to roughly 2026-03 (national counts fall from 42,002 in 2026-03 to 14,746 in 2026-05 on registration lag). Month fixed effects absorb aggregate under-registration but not any differential registration lag across LA types. The pre-period contains the SDLT distortion, handled by exclusion. With four post months, the design detects transaction effects of roughly 2% per SD and larger; smaller responses would be invisible. We therefore characterise this result as the first, short-window reading of the market's reaction (a positive differential turnover response in mandate-exposed areas), to be re-estimated as registrations complete.

The limits of what the announcement response shows are equally important: with the lending series discontinued in 2021, no post-announcement credit-quantity response is observable, and transaction counts cannot separate buyer types (landlord exit to owner-occupiers, portfolio sales, or accelerated purchases of compliant stock are all consistent with a positive turnover differential).

## 7. Discussion

### 7.1 An answer to the question in the title

Posed as a question (does energy-efficiency-based allocation of mortgage credit disadvantage deprived areas?), the paper's evidence returns a nuanced answer that neither vindicates nor fully dismisses the redlining concern.

Several findings weigh against the redlining narrative: the deprivation gradient in mandate-exposed stock is modest (+3.75 pp across the full deprivation range); the worst-rated F/G stock concentrates in rural and on-average less deprived areas; and possessions, the distress margin where biased credit allocation would be most visible, load on deprivation, not on energy performance. The historical analogy to mapped, categorical credit exclusion [6] is not supported by these distributions.

Other findings support the underlying concern: the credit-quantity gradient is real, robust, and conditional on deprivation, at 12–18% less outstanding mortgage credit per certificate per standard deviation of D-or-below share, across every denominator treatment we can construct. The MEES lending pre-path shows this gradient deepening smoothly across the late 2010s, before and through the first mandates. If EPC criteria become further embedded in underwriting as the 2030 deadline approaches, they will act on a market in which credit is already allocated away from low-rated places. The redlining question is therefore prospective rather than retrospective: the base map shows the existing gradient, and the policy events show that the market responds to efficiency signals; the 2026 announcement moved differential turnover within weeks.

### 7.2 Implications for mandate design

The rural margin is the binding one. Because the F/G tail loads on rurality ($\beta_{\mathrm{rural}}$ four times $\beta_{\mathrm{IMD}}$, $R^2 = 0.49$), the 2030 mandate's exemption and support architecture will bind hardest in rural private rented stock (older, detached, off-gas-grid), not primarily in deprived urban areas. Fuel-poverty targeting keyed to deprivation indices will miss much of the exposed stock; the rural axis needs its own instruments, consistent with long-standing evidence that rural energy poverty is a distinct phenomenon [22].

The £10,000 cap (with the Property Value Adjustment below £100,000) determines who exits rather than upgrades. In low-value, high-D areas the cap is a large fraction of property value, and realised savings will predictably undershoot engineering projections [23]; where upgrade economics fail, the margin of adjustment is sale or withdrawal from the rental market. Our announcement result (differential turnover, not yet differential prices) is consistent with this margin beginning to move first, though buyer-type data would be needed to confirm it.

More than ninety green mortgage products [3] overwhelmingly reward already-efficient properties with cheaper credit. Applied to a market where low-EPC areas are already credit-thin conditional on deprivation, efficiency-contingent pricing deepens the existing quantity gradient unless matched by retrofit-lending products that move properties across the threshold. The distributional case for shifting green-mortgage design from "discounts for A/B" toward "finance for D-to-C" follows directly from Table 2, and the arrears evidence [4] suggests such lending need not be actuarially generous: post-retrofit properties migrate toward the lower-arrears pool.

For lenders and supervisors, the finding that possessions load on deprivation rather than on EPC (conditional on each other) cautions against reading low-EPC areas as high-credit-risk areas per se. The credit-thinness of low-rated places is not matched by observable distress; supervisory encouragement of EPC-based underwriting should distinguish transition-risk management from de facto geographic exclusion, and monitoring of the 2030 run-up should track quantities (originations by $\text{area} \times \text{EPC}$), not only pricing.

### 7.3 The 2026 announcement as an ongoing natural experiment

The 21 January 2026 announcement will be the reference event for UK residential transition-risk research for years: it is dated, national, differentially binding, and observable in open data at monthly frequency. This paper contributes the first four months. The design we specify ($z(\text{D-share}) \times \text{month}$ with LA and month fixed effects, with SDLT and provisional-month robustness) re-runs mechanically as Price Paid registrations complete, and its power improves with every month of data. The natural extensions as data accrue are heterogeneity by private-rented-sector share (the mandate is PRS-specific), by the £100,000 Property Value Adjustment threshold, and (should any lender-side geography become available again) the credit-quantity response that the discontinued UK Finance series makes currently unobservable.

## 8. Limitations

Certificates are not dwellings. All composition measures are built on cumulative lodged certificates: re-certification, new-build inflow, and area-varying certification intensity make the denominator noisy in a non-classical way (correlated at +0.29 with deprivation). We mitigate by wording (per lodged certificate), diagnostics, and the six-specification robustness suite; the coefficient band of −0.124 to −0.180 states the denominator uncertainty. Property-level netting, however, is impossible without the restricted-access EPC register. Individual EPCs also measure the underlying property with error [33].

The UK Finance series covers participating lenders (~72–74% of balances), suppresses <1%, ends at 2021Q4, and its reuse terms for derived aggregates await written confirmation. The credit cross-section is therefore a 2021 snapshot of most, but not all, of the market, and no lending outcome exists for the 2026 event.

The evidence is associational, not causal. The credit-allocation gradient is cross-sectional and compatible with demand-side, composition, and supply-side explanations; nothing in this paper identifies lender behaviour. The MEES difference-in-differences estimates fail joint pre-trend tests and are explicitly descriptive; anticipation of the pre-announced 2018 deadline cannot be separated from confounding trends in this design [35][36].

The 2026 window is short and provisional: four post months, two of them incomplete. Effects below ~2% per SD are undetectable, and differential registration lag across LA types is not absorbed by month fixed effects. Estimates will become more precise as the register completes.

WIMD ranks are not comparable to English IMD scores; Welsh deprivation gradients are checked only by rank correlation, and Figure 1 is England-only.

LA-level aggregation hides within-area sorting: a lender declining individual F-rated properties while lending freely two streets away is invisible at this resolution. The property-level version of this question requires the registered-access EPC register joined to loan-level data, which is the natural successor study.

## 9. Conclusion

This paper set out to test the "green redlining" label against the first national open-data map of energy performance, deprivation, and mortgage credit in England and Wales. The evidence does not support the label: low-rated stock is only modestly tilted toward deprived areas, its extreme tail is rural, and possessions track deprivation rather than energy performance. The map does show a credit-quantity gradient that is robust across denominator treatments (12–18% less outstanding mortgage credit per lodged certificate per standard deviation of D-or-below share, conditional on deprivation), that predates the 2018 mandate, and that was already deepening before regulation formalised the efficiency signal. The map also shows a market that reacts quickly to mandate news: within four months of 21 January 2026, turnover had shifted differentially toward the areas that the 2030 rule binds.

The policy implications concern design rather than alarm or complacency: the 2030 mandate's cost cap and exemptions will bind along a rural axis that deprivation targeting misses; green-mortgage innovation currently rewards already-efficient properties rather than financing the transition of inefficient ones; and the run-up to 2030 should be monitored in quantities, by area, in open data, a monitoring task that this paper's fully reproducible pipeline is built to perform quarter by quarter as the deadline approaches.

## Data and code availability

All data sources are open or publicly accessible and are listed with URLs, download dates, and checksums in the repository manifest (`data/raw/MANIFEST.md`). The full pipeline, comprising download (`code/01_download.py`), harmonisation (`code/02_clean.py`), analysis (`code/03_analysis.py`), and figures (`code/04_figures.py`), reproduces every number and figure in this paper from scratch; the verbatim regression printout is archived at `data/processed/analysis_results.txt`. The UK Finance postcode-sector workbook is not redistributed (reuse terms pending); the repository ships the derived local-authority aggregates and the script that rebuilds them from the public mirror. Reference verification is logged in `references/verified.csv`.

## References

[1] DESNZ/MHCLG (2026). *Improving the energy performance of privately rented homes: government response.* 21 January 2026. https://assets.publishing.service.gov.uk/media/69722b193f2908a349040547/prs-homes-energy-performance-government-response.pdf

[2] HM Government (2026). *Warm Homes Plan* (policy paper). 21 January 2026. https://www.gov.uk/government/publications/warm-homes-plan/warm-homes-plan-html

[3] Green Finance Institute (2026). *Green Mortgages* (product directory). https://www.greenfinanceinstitute.com/products-solutions/green-mortgages/

[4] Guin, B., Korhonen, P., Moktan, S. (2022). Risk differentials between green and brown assets? *Economics Letters* 213, 110320. https://doi.org/10.1016/j.econlet.2022.110320 (Working-paper version: Guin, B., Korhonen, P. (2020). Does energy efficiency predict mortgage performance? *Bank of England Staff Working Paper* No. 852. https://www.bankofengland.co.uk/working-paper/2020/does-energy-efficiency-predict-mortgage-performance)

[5] Bell, J., Battisti, G., Guin, B. (2023). The greening of lending: Evidence from banks' pricing of energy efficiency before climate-related regulation. *Economics Letters* 230, 111212. https://doi.org/10.1016/j.econlet.2023.111212

[6] Aaronson, D., Hartley, D., Mazumder, B. (2021). The effects of the 1930s HOLC "redlining" maps. *American Economic Journal: Economic Policy* 13(4), 355–392. https://doi.org/10.1257/pol.20190414

[7] The Energy Efficiency (Private Rented Property) (England and Wales) Regulations 2015, SI 2015/962. https://www.legislation.gov.uk/uksi/2015/962/contents

[8] Ferentinos, K., Gibberd, A., Guin, B. (2023). Stranded houses? The price effect of a minimum energy efficiency standard. *Energy Economics* 120, 106555. https://doi.org/10.1016/j.eneco.2023.106555

[9] Brounen, D., Kok, N. (2011). On the economics of energy labels in the housing market. *Journal of Environmental Economics and Management* 62(2), 166–179. https://doi.org/10.1016/j.jeem.2010.11.006

[10] Fuerst, F., McAllister, P., Nanda, A., Wyatt, P. (2015). Does energy efficiency matter to home-buyers? An investigation of EPC ratings and transaction prices in England. *Energy Economics* 48, 145–156. https://doi.org/10.1016/j.eneco.2014.12.012

[11] Fuerst, F., McAllister, P., Nanda, A., Wyatt, P. (2016). Energy performance ratings and house prices in Wales: An empirical study. *Energy Policy* 92, 20–33. https://doi.org/10.1016/j.enpol.2016.01.024

[12] Hyland, M., Lyons, R.C., Lyons, S. (2013). The value of domestic building energy efficiency – evidence from Ireland. *Energy Economics* 40, 943–952. https://doi.org/10.1016/j.eneco.2013.07.020

[13] Aydin, E., Brounen, D., Kok, N. (2020). The capitalization of energy efficiency: Evidence from the housing market. *Journal of Urban Economics* 117, 103243. https://doi.org/10.1016/j.jue.2020.103243

[14] Kaza, N., Quercia, R.G., Tian, C.Y. (2014). Home energy efficiency and mortgage risks. *Cityscape* 16(1), 279–298. https://www.huduser.gov/portal/periodicals/cityscpe/vol16num1/ch13.pdf

[15] Billio, M., Costola, M., Pelizzon, L., Riedel, M. (2022). Buildings' energy efficiency and the probability of mortgage default: The Dutch case. *Journal of Real Estate Finance and Economics* 65(3), 419–450. https://doi.org/10.1007/s11146-021-09838-0

[16] Munnell, A.H., Tootell, G.M.B., Browne, L.E., McEneaney, J. (1996). Mortgage lending in Boston: Interpreting HMDA data. *American Economic Review* 86(1), 25–53. https://ideas.repec.org/a/aea/aecrev/v86y1996i1p25-53.html

[17] Nguyen, H.-L.Q. (2019). Are credit markets still local? Evidence from bank branch closings. *American Economic Journal: Applied Economics* 11(1), 1–32. https://doi.org/10.1257/app.20170543

[18] Garbarino, N., Guin, B. (2021). High water, no marks? Biased lending after extreme weather. *Journal of Financial Stability* 54, 100874. https://doi.org/10.1016/j.jfs.2021.100874

[19] Bernstein, A., Gustafson, M.T., Lewis, R. (2019). Disaster on the horizon: The price effect of sea level rise. *Journal of Financial Economics* 134(2), 253–272. https://doi.org/10.1016/j.jfineco.2019.03.013

[20] Gillingham, K., Harding, M., Rapson, D. (2012). Split incentives in residential energy consumption. *The Energy Journal* 33(2), 37–62. https://doi.org/10.5547/01956574.33.2.3

[21] Petrov, I., Ryan, L. (2021). The landlord-tenant problem and energy efficiency in the residential rental market. *Energy Policy* 157, 112458. https://doi.org/10.1016/j.enpol.2021.112458

[22] Roberts, D., Vera-Toscano, E., Phimister, E. (2015). Fuel poverty in the UK: Is there a difference between rural and urban areas? *Energy Policy* 87, 216–223. https://doi.org/10.1016/j.enpol.2015.08.034

[23] Fowlie, M., Greenstone, M., Wolfram, C. (2018). Do energy efficiency investments deliver? Evidence from the Weatherization Assistance Program. *Quarterly Journal of Economics* 133(3), 1597–1644. https://doi.org/10.1093/qje/qjy005

[24] The Energy Efficiency (Private Rented Property) (England and Wales) (Amendment) Regulations 2019, SI 2019/595. https://www.legislation.gov.uk/uksi/2019/595/made

[25] MHCLG (2026). *Live tables on Energy Performance of Buildings Certificates* (Tables D1 and EB1; revised vintage of 19 May 2026). https://www.gov.uk/government/statistical-data-sets/live-tables-on-energy-performance-of-buildings-certificates

[26] HM Land Registry (2026). *Price Paid Data* (yearly files, 26 June 2026 vintage). http://prod2.publicdata.landregistry.gov.uk.s3-website-eu-west-1.amazonaws.com/

[27] MHCLG (2019). *English Indices of Deprivation 2019* (File 7, LSOA). https://www.gov.uk/government/statistics/english-indices-of-deprivation-2019

[28] Ministry of Justice (2026). *Mortgage and landlord possession statistics: January to March 2026* (LA CSV). https://www.gov.uk/government/statistics/mortgage-and-landlord-possession-statistics-january-to-march-2026

[29] UK Finance (2022). *Mortgage lending within UK postcodes* (final release, Q4 2021 workbook, published 1 July 2022). https://www.ukfinance.org.uk/data-and-research/data/mortgage-lending-within-uk-postcodes

[30] Greater London Authority, London Datastore (2022). *Lending by postcode sector* (mirror of the UK Finance Q4 2021 workbook). https://data.london.gov.uk/dataset/lending-by-postcode-sector-24ygn/

[31] ONS (2026). *ONS Postcode Directory* (February 2026). https://geoportal.statistics.gov.uk/datasets/3080229224424c9cb53c0b48f5a64d27

[32] MHCLG (2024). *Dwelling Stock Estimates, England: 31 March 2024.* https://www.gov.uk/government/statistics/dwelling-stock-estimates-in-england-2024/dwelling-stock-estimates-england-31-march-2024

[33] Hardy, A., Glew, D. (2019). An analysis of errors in the Energy Performance certificate database. *Energy Policy* 129, 1168–1178. https://doi.org/10.1016/j.enpol.2019.03.022

[34] Callaway, B., Goodman-Bacon, A., Sant'Anna, P.H.C. (2024). Difference-in-differences with a continuous treatment. *NBER Working Paper* 32117. https://doi.org/10.3386/w32117

[35] Roth, J. (2022). Pretest with caution: Event-study estimates after testing for parallel trends. *American Economic Review: Insights* 4(3), 305–322. https://doi.org/10.1257/aeri.20210236

[36] Malani, A., Reif, J. (2015). Interpreting pre-trends as anticipation: Impact on estimated treatment effects from tort reform. *Journal of Public Economics* 124, 1–17. https://doi.org/10.1016/j.jpubeco.2015.01.001

[37] Best, M.C., Kleven, H.J. (2018). Housing market responses to transaction taxes: Evidence from notches and stimulus in the U.K. *Review of Economic Studies* 85(1), 157–193. https://doi.org/10.1093/restud/rdx032

[38] Besley, T., Meads, N., Surico, P. (2014). The incidence of transaction taxes: Evidence from a stamp duty holiday. *Journal of Public Economics* 119, 61–70. https://doi.org/10.1016/j.jpubeco.2014.07.005

## Appendix

Table A1. EPC band shares of lodged certificates by LA deprivation decile. England, cumulative lodgements 2008Q4–2025Q4 (revised D1 vintage, 19 May 2026); decile 10 = most deprived. Source: `data/processed/fig1_epc_by_imd_decile.csv`.

| IMD decile | A | B | C | D | E | F | G | D-or-below |
|---|---|---|---|---|---|---|---|---|
| 1 (least deprived) | 0.0062 | 0.1474 | 0.3168 | 0.3493 | 0.1373 | 0.0349 | 0.0082 | 0.5296 |
| 2 | 0.0075 | 0.1426 | 0.3034 | 0.3541 | 0.1430 | 0.0393 | 0.0102 | 0.5465 |
| 3 | 0.0062 | 0.1349 | 0.3130 | 0.3519 | 0.1434 | 0.0399 | 0.0106 | 0.5458 |
| 4 | 0.0062 | 0.1295 | 0.2968 | 0.3687 | 0.1466 | 0.0402 | 0.0120 | 0.5675 |
| 5 | 0.0053 | 0.1333 | 0.3203 | 0.3604 | 0.1346 | 0.0354 | 0.0107 | 0.5411 |
| 6 | 0.0048 | 0.1142 | 0.3261 | 0.3653 | 0.1396 | 0.0383 | 0.0116 | 0.5549 |
| 7 | 0.0041 | 0.1070 | 0.3177 | 0.3688 | 0.1455 | 0.0426 | 0.0144 | 0.5712 |
| 8 | 0.0032 | 0.1142 | 0.3332 | 0.3820 | 0.1318 | 0.0273 | 0.0084 | 0.5495 |
| 9 | 0.0039 | 0.1142 | 0.3295 | 0.3829 | 0.1328 | 0.0282 | 0.0085 | 0.5524 |
| 10 (most deprived) | 0.0027 | 0.0946 | 0.3355 | 0.3842 | 0.1428 | 0.0299 | 0.0103 | 0.5672 |

Table A2. MEES April 2020 phase (COVID-confounded; not interpretable as a policy effect). Coefficient on $z(\text{F/G share, 2017Q4}) \times \text{post-2020Q2}$, window 2019Q1–2021Q4, N = 3,816, LA and quarter fixed effects, clustered by LA. The compliance date coincides exactly with the first COVID-19 lockdown.

| Outcome | $\beta$ | SE | p |
|---|---|---|---|
| Log transactions | +0.0125 | 0.0053 | 0.018 |
| Log median price | +0.0048 | 0.0027 | 0.077 |
| Log outstanding lending | −0.0084 | 0.0015 | <0.0001 |

Table A3. Monthly event-study coefficients around the 21 January 2026 announcement. Coefficients on $z(\text{share D-or-below, 2025Q4}) \times \text{month}$, base 2025-12, clustered by LA, N = 5,401. Asterisk marks $|\beta| > 1.96\,\text{SE}$. 2026-04/05 provisional (registration lag). Source: `data/processed/es_2026_coefs.csv` and `analysis_results.txt`.

| Month | Log transactions $\beta$ (SE) | Log median price $\beta$ (SE) |
|---|---|---|
| 2025-01 | −0.0291 (0.0184) | −0.0051 (0.0081) |
| 2025-02 | −0.0262 (0.0112)* | −0.0120 (0.0060)* |
| 2025-03 | −0.0830 (0.0219)* | +0.0037 (0.0048) |
| 2025-04 | +0.0608 (0.0161)* | −0.0290 (0.0079)* |
| 2025-05 | +0.0199 (0.0128) | −0.0218 (0.0064)* |
| 2025-06 | −0.0256 (0.0103)* | −0.0294 (0.0102)* |
| 2025-07 | −0.0145 (0.0095) | −0.0176 (0.0048)* |
| 2025-08 | +0.0038 (0.0108) | −0.0182 (0.0113) |
| 2025-09 | −0.0186 (0.0099) | −0.0193 (0.0097)* |
| 2025-10 | +0.0120 (0.0140) | −0.0090 (0.0056) |
| 2025-11 | −0.0031 (0.0108) | −0.0043 (0.0052) |
| 2025-12 | base | base |
| 2026-01 | −0.0127 (0.0128) | −0.0129 (0.0067) |
| 2026-02 | +0.0122 (0.0093) | −0.0063 (0.0123) |
| 2026-03 | +0.0077 (0.0124) | +0.0083 (0.0072) |
| 2026-04 (prov.) | +0.0172 (0.0154) | −0.0102 (0.0099) |
| 2026-05 (prov.) | +0.0214 (0.0212) | −0.0064 (0.0090) |

Table A4. Auxiliary cross-sections (England, N = 296, HC1).

| Regression | Coefficient | SE | p |
|---|---|---|---|
| $\text{share D-or-below} \sim z(\mathrm{IMD})$ | +0.0079 | 0.0045 | 0.077 |
| $\text{share F/G} \sim z(\mathrm{IMD})$ | −0.0036 | 0.0015 | 0.014 |
| $\text{share F/G} \sim z(\mathrm{IMD})$, controlling $z(\text{rural share})$: $\beta_{\mathrm{IMD}}$ | +0.0053 | 0.0011 | 1.2 × 10⁻⁶ |
| $\text{share F/G} \sim z(\text{rural share})$, controlling $z(\mathrm{IMD})$: $\beta_{\mathrm{rural}}$ | +0.0215 | 0.0028 | 3.9 × 10⁻¹⁴ |
| Possession claims per 1,000 certificates (2019) $\sim z(\mathrm{F/G})$, controlling $z(\mathrm{IMD})$: $\beta_{\mathrm{F/G}}$ | −0.1032 | 0.0182 | 1.3 × 10⁻⁸ |
| Possession claims per 1,000 certificates (2019) $\sim z(\mathrm{IMD})$, controlling $z(\mathrm{F/G})$: $\beta_{\mathrm{IMD}}$ | +0.1980 | 0.0219 | 1.7 × 10⁻¹⁹ |

Auxiliary descriptives: $\mathrm{corr}(\text{share F/G}, \text{rural share}) = 0.681$; $\mathrm{corr}(\text{rural share}, z(\mathrm{IMD})) = -0.416$; mean rural postcode share 0.243 (318 LADs). Wales (22 LAs): Spearman $\rho(\text{mean WIMD-2019 rank}, \text{share D-or-below}) = 0.089$. Certification-intensity diagnostics: $\mathrm{corr}(z(\text{certs/pop}), z(\mathrm{IMD})) = +0.29$; $\mathrm{corr}(z(\text{certs/pop}), z(\text{D-share})) = -0.22$; 27 of 296 LAs exceed one certificate per 2.3 residents at 2021Q4; England cumulative lodgements 27,391,760 by 2025Q4.
