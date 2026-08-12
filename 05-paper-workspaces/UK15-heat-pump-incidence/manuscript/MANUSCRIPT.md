# Who Receives Heat-Pump Subsidy in England? A Well-Powered Null, and Why an Adoption Concentration Index Does Not Identify Subsidy Incidence
Target journal: Energy Policy (fallback ladder: Ecological Economics, then Energy Economics)
Manuscript type: Research article (measurement and identification; reported null)
Status: G4 draft, revised after the protocol v2 adversarial re-verification (attacks/V2-RUN.md, results/v2_results.json) and the full-space envelope check (attacks/ENVELOPE-CHECK.md). All other numbers frozen at the G2 pipeline run recorded in RESULTS.md (2026-07-22) with the corrections in `results/redteam_fixes.json`, SEED = 0 throughout.

Kieran Zhane
Independent Author
kieranzhane@gmail.com

## Abstract

The Boiler Upgrade Scheme pays a flat grant per heat pump with no income test, and the department's 2026-2030 business case asserts that the scheme has no distributional impacts for specific groups. We measure the household-weighted concentration index of retrofit heat-pump adoption detected in the England and Wales energy performance certificate register across the scheme window, on 69,259 English adoptions, 32,844 lower-layer super output areas and 24,845,794 households. Against deprivation the index is C = +0.0173 (95 per cent bootstrap interval -0.0005 to +0.0357, standard error 0.0091). The design's minimum detectable effect is 0.0255 at 80 per cent power, but the exclusion the achieved interval supports is coarser: the 90 per cent interval runs +0.0022 to +0.0329, so true gradients of 0.0329 or larger in either direction are ruled out, smaller ones are not, and the lower limit sits above zero. Against LSOA median property value the paired index is C = +0.1596 (+0.1377 to +0.1781), but this is a dwelling-size gradient rather than a wealth gradient: ranking the identical adoptions on median price per square metre gives C = -0.0051 (-0.0258 to +0.0127). Indirect standardisation on area covariates describing the physical suitability of the dwelling stock removes most of the value gradient: the widest of the three reported cuts, a five-covariate model on gas share, its square, rural share, flat share and mean floor area, leaves +0.0318 (+0.0121 to +0.0506), while standardising on mains-gas prevalence and rural share alone leaves +0.0157 (-0.0039 to +0.0350), or +0.0105 (-0.0086 to +0.0293) on a second, independently constructed gas measure; two area covariates explain 43 per cent of the Poisson deviance. The deprivation null is a cancellation of four opposed tenure blocks, owner-occupied +0.1235 and a 2,693-property tenure-unknown block at +0.1517 against social rented -0.1243 and private rented -0.0117; it is pro-deprived within both rural England (-0.1778) and urban England (-0.0708); and over the full 180-cell product space of the paper's own specification choices it spans -0.0683 (switcher numerator, five-covariate standardisation, rural reweighting) to +0.1531 (no-prior-certificate numerator per lodgement, unstandardised, unreweighted), with 72 of the 180 cells negative. Because the numerator is a certificate lodgement rather than an installation, and lodgement propensity is itself pro-deprived (C = -0.0884), the index is not identified as a subsidy-incidence statistic. On the identical frame, obligation-funded ECO assessments reach C = -0.2484, 14.4 times the aggregate heat-pump index but only 1.4 to 2.3 times the largest heat-pump indices this paper reports.

## 1 Introduction

The Boiler Upgrade Scheme (BUS) is the principal instrument through which the British state currently pays households to replace fossil-fuel heating with a heat pump in England and Wales. It is a flat capital grant per installation, awarded without an income test, a means test or a deprivation trigger. The Department for Energy Security and Net Zero has extended it to 2030 with £1.547bn of additional funding, and the summary business case supporting that extension contains no deprivation, income, decile, rural or equity analysis anywhere in its appraisal [1]. It states instead that the outcome is a non-excludable public good and is therefore expected to benefit the majority of the population without distributional impacts for specific groups [1].

That is a defensible statement about the appraisal of a decarbonisation externality. It is not a defensible statement that no distributional evidence about the scheme exists, and this paper begins by conceding the point that its own earlier framing got wrong. The department's commissioned evaluation already publishes recipient incomes: over half of surveyed BUS property owners, 57 per cent, report annual household income above £52,000 against a national median of £32,300 [2]. Independent grey analysis has ranked heat-pump installations by neighbourhood income deprivation and found 45 per cent in the richest third of areas against 19 per cent in the poorest third [3]. Earlier constituency-level work found take-up highest where house prices and wages sit near the national average [4]. And in the United States, on nationally representative household data, heat-pump adoption has already been shown to have remarkably little correlation with household income, in sharp contrast to rooftop solar and electric vehicles [5, 6]. The question of who receives heat-pump subsidy is not open, and a paper that claimed to open it would deserve to be rejected.

What is open is whether the statistic used to answer that question means what it is taken to mean. The workhorse instrument in this literature is the concentration index: a rank-based summary of how an outcome is distributed across a population ordered by deprivation, income or value. It is compact, it is comparable across schemes, and it is exactly the kind of number that gets quoted in an equity annexe. This paper computes that index for BUS-era retrofit heat-pump adoption in England at census scale and then attacks it, on two lines of attack named in advance of computation, and reports that it does not survive as a distributional statement about the scheme.

The measured values are these. The household-weighted concentration index of observed retrofit heat-pump adoption across 32,844 English lower-layer super output areas (LSOAs), ranked by the 2019 Index of Multiple Deprivation, over the BUS window 23 May 2022 to 31 March 2026, on 69,259 adoptions and 24,845,794 households, is

C_IMD = +0.0173, 95 per cent bootstrap interval -0.0005 to +0.0357, standard error 0.0091.

The design detects a true absolute index of 0.0255 or larger with 80 per cent power at the 5 per cent level. The two-sided interval spans zero, but the exclusion the achieved interval supports is coarser than the power statement: the 90 per cent interval runs +0.0022 to +0.0329, so by two one-sided tests the data rule out a true gradient of 0.0329 or larger in either direction and nothing smaller, and the interval's lower limit sits above zero, which makes the point estimate one-sided significant at the 5 per cent level in the pro-affluent direction. This is a null with a stated resolution, and its value is that the resolution is good: on the identical frame, using the identical machinery, obligation-funded ECO assessments over the same window reach C = -0.2484 (-0.2608 to -0.2374), 14.4 times the aggregate heat-pump index in absolute value and comfortably outside its interval. Section 5.4 states the limits of that comparison, which are narrower than they first appear.

Paired with it is the same index computed against LSOA median property value, and here the answer is not null:

C_value = +0.1596, 95 per cent bootstrap interval +0.1377 to +0.1781.

Adoption is concentrated where area prices are higher while being roughly flat across deprivation deciles. That tension is the organising problem of this paper, and resolving it is what dismantles both indices. Section 5.3 shows that the value gradient is dwelling size, not wealth: ranking the identical adoptions on LSOA median price per square metre instead of median price gives C = -0.0051 (-0.0258 to +0.0127), on rankings that correlate at 0.907, so none of the value gradient survives dividing dwelling size out of the ranking variable. Indirectly standardising the adoption rate on LSOA mains-gas prevalence and rural share, two covariates that together explain 43 per cent of the Poisson deviance in adoption counts, removes between 80 and 93 per cent of the value index across the three reported covariate sets. Section 5.2 shows that the deprivation null is not a flat distribution but a cancellation of four opposed tenure blocks: owner-occupied adoption has C_IMD = +0.1235, social rented adoption has C_IMD = -0.1243, and a tenure-unknown block of 2,693 properties at +0.1517 supplies 34.1 per cent of the aggregate; adoption is pro-deprived inside both rural England (-0.1778) and urban England (-0.0708), the positive aggregate arising entirely from the between-group term.

Section 5.2 also reports the finding that overturned this paper's original framing. The numerator is not a record of installations. It is a record of certificate lodgements, and lodgement is compulsory only on sale, on new letting and on some grant routes. Lodgement propensity is itself unevenly distributed across deprivation, and measurably so: all BUS-window lodgements per household have C = -0.0884 (-0.0915 to -0.0853), so deprived areas certificate their dwellings more often per dwelling. Holding the numerator fixed and changing only what adoption is expressed per moves the headline from +0.0173 (households) to +0.0673 (EPC-covered properties) to +0.1145 (all lodgements). Enumerating every combination of the paper's own published specification choices, 180 in all, moves it from -0.0683 to +0.1531 (Section 5.3). A statistic that moves that far under a change of specification is not identified as the incidence of anything.

The contributions are therefore measurement contributions, and they are stated narrowly:

1. A quantified demonstration, at census scale, that an area-level concentration index of heat-pump adoption is not identified as a subsidy-incidence statistic, with the failure decomposed into an observability channel, a tenure channel, a stratification channel and a detector-error channel.
2. The dwelling-size and gas-grid decomposition of the value gradient: ranking on price per square metre removes all of it, and indirect standardisation on either of two independently constructed measures of LSOA mains-gas prevalence removes most of what the raw ranking shows.
3. A sign reversal on stratification (Simpson's paradox in a live policy statistic), with the within and between components reported separately.
4. Both error bounds of the EPC-lodgement install detector, anchored against an external official count, and the demonstration that a near-unity raw ratio is a coincidence of offsetting errors.
5. Inference discipline: bootstrap intervals on every index reported, a minimum detectable effect for every null, and an internal benchmark scheme measured on the identical frame.

No causal claim is made anywhere. The design cannot say what the subsidy caused, and it cannot separate the BUS-funded component of the numerator from ECO, from legacy Renewable Heat Incentive activity, from social landlord retrofit programmes or from unsubsidised installation, because no open property-level record of BUS vouchers exists. Every incidence number in this paper is an incidence of observed heat-pump adoption, and never an audited incidence of scheme expenditure.

## 2 Related work and position

### 2.1 What is already known, and what this paper concedes

The gap this paper originally claimed has narrowed to the point of closing, and the honest course is to say where.

The distributional question on BUS-era heat pumps has been answered publicly by three separate parties. Leather and Marshall [3] analyse GB heat-pump adoption at LSOA level on an overlapping data family, the MCS installation dataset combined with the EPC register, with areas ranked on the IMD income deprivation domain: 45 per cent of heat pumps in use sit in the top-income LSOA tertile against 19 per cent in the poorest third, and the least dense third of the country holds 73 per cent of them. Their figure 4 is a 2008 to 2024 time series in which the poorest-third share rises after 2022, attributed to ECO. There are no confidence intervals, no index, no standardisation, no tenure split and no per-household denominator, but the geography and the data family are this paper's own. Orso and Sissons [4] analysed the scheme's first year of vouchers at constituency level and concluded that take-up is highest where house prices are near the national average and wages around or just below it, which is the inverted-U profile of Section 5.1 stated three years earlier at coarser geography. And the department's own commissioned evaluation [2] publishes the recipient-income figure quoted in Section 1. The same evaluation reports an installation profile of 58 per cent rural against 42 per cent urban and 53 per cent on the gas grid against 47 per cent off it.

On the underlying economics, Davis [5] established on nationally representative United States household data that heat-pump adoption is essentially flat in household income, from below $30,000 to above $150,000, and argued explicitly that this makes heat-pump subsidy incidence different from rooftop solar and electric vehicles. Borenstein and Davis [6], extending their earlier work on clean-energy tax credits [7], measured the same thing on individual-level administrative tax-credit data and found heat-pump credits markedly less concentrated at the top than photovoltaic or vehicle credits. The null reported here is a confirmation of an established result in a new country and on a new data type. It is cited as the prior, not as a foil.

On method, Horsfall et al. [8] applied precisely this pipeline to a different heat source: 26 million EPC records from 2009 to 2025, a keyword search on the heat-source description to detect a heating technology, UPRN linkage to LSOA, England and Wales, analysed against IMD 2019, with an explicit treatment of EPC coverage of 63 per cent of the stock, of property-type selection bias, and a Census-based missingness correction resting on a stated conditional-independence assumption. Their finding is that wood burners concentrate in affluent LSOAs. A grey precedent exists for the exact heat-pump detector used here, pairing a later certificate showing a heat pump with an earlier certificate that does not [9]; that project was abandoned because EPC alone lacks household socio-economic data, and it had already noted the off-gas and higher-income correlates. On the correlates themselves, Arvanitopoulos et al. [10] establish in a peer-reviewed venue that early-adopting GB areas are rural, off the gas grid and previously on solid fuel or oil, that roughly one installation in three spills into a neighbouring local authority, and they frame the resulting effectiveness-versus-equality-of-access trade-off.

Accordingly the following claims are dropped and are not made anywhere in this paper: that this is the first census-scale property-level measurement of GB heat-pump diffusion; that this is the first subsidy-incidence quantification for the scheme; that distributional monitoring of BUS does not exist publicly, which has been false since January 2025; and any description of the measured index as the audited incidence of scheme expenditure, which the 24.0 per cent false-positive floor of Section 5.5 makes indefensible.

### 2.2 The genre this paper is entering

Two adjacent literatures set the standard the measurement here has to meet. The first is UK small-area analysis of who receives low-carbon subsidy. Stewart [11] measured LSOA-level receipt of feed-in tariff support and showed that household installations skew affluent while community projects reach more deprived areas; that is the methodological template for heat, and this paper is the heat analogue rather than a new genre. Owen et al. [12] built a UK-wide neighbourhood typology of who applies for domestic energy incentives across ECO, the Renewable Heat Incentive and the feed-in tariff, and found strongly non-monotone, geodemographically clustered uptake, including low-income Asian-origin owner-occupiers in energy-inefficient terraces applying for ECO at twelve times the expected rate. That result is the direct ancestor of this paper's argument in Section 6.1 that a rank index over deprivation cannot represent a clustered, multi-programme uptake process. Bridgen and Robinson [13] evaluated whether ECO obligation delivery reached the English areas with entrenched energy deprivation between 2010 and 2019 and concluded that targeting was poor relative to need. That is the external counterpart to the internal ECO yardstick in Section 5.4, and their more critical reading must be carried: the statement made here, that the targeted scheme has a gradient the flat grant does not, is a statement about the presence and size of a gradient, not a claim that ECO targeting was adequate.

The second is the United States incidence-measurement literature already cited [5, 6, 7], which works on individual-level administrative records. That design identifies the recipient; the design used here does not. What the area-level English design buys instead is census coverage of the dwelling stock and an open, reproducible frame. This paper positions on that trade-off explicitly rather than on novelty of the question.

Context-only work is noted and not leaned on: Zhou et al. [14] model the fuel-poverty and network-cost consequences of replacing off-gas heating with heat pumps in England and Scotland and identify priority regions, which is a prospective modelling exercise rather than an adoption census or an incidence measurement.

### 2.3 The defensible delta

What survives is not the null and not the question. It is the measurement-identification result: that a concentration index of heat-pump adoption is not identified as a subsidy-incidence statistic, demonstrated quantitatively on the census. Five components support it, and none of them appears in any source above.

First, the dwelling-size and gas-grid decomposition (Section 5.3). C_value = +0.1596 falls to -0.0051 (-0.0258 to +0.0127) when the ranking variable itself is divided by mean floor area, collapses to +0.0157 (-0.0039 to +0.0350) under indirect standardisation on LSOA gas prevalence and rural share, on either of two independently constructed gas measures that agree at r = 0.9684, and to +0.0318 (+0.0121 to +0.0506) on the widest reported specification, which adds a quadratic gas term, the flat share and mean floor area. Arvanitopoulos et al. [10] named rural and off-gas status as drivers; removing them from a distributional index and showing the index die is new, and it is what reinterprets the 45-against-19 headline of Leather and Marshall [3].

Second, the Simpson reversal (Section 5.3). C_IMD decomposes into a within rural-urban component of -0.1316 and a between residual of +0.1489. A live policy statistic whose sign flips on stratification is a publishable object in its own right.

Third, the tenure decomposition (Section 5.2). The aggregate zero is the event-weighted sum of four opposed tenure blocks, owner-occupied +0.1235 and tenure-unknown +0.1517 against social rented -0.1243 and private rented -0.0117, with social landlord retrofit at 36.9 per cent of the numerator, alongside 6,592 lodgements tagged ECO assessment, 1,826 tagged RHI application and 1,355 tagged grant scheme in the same stream. No existing analysis separates them, including [3], which mixes the same programmes.

Fourth, the observability gradient (Section 5.2). Lodgement propensity per household is itself pro-deprived at C = -0.0884 (-0.0915 to -0.0853), and EPC-covered stock per household at C = -0.0455 (-0.0472 to -0.0438). This signs the bias rather than merely noting it, and it is a general warning to every EPC-based small-area study, including [8], whose Census correction assumes missingness is uncorrelated with the outcome within LSOA and housing type.

Fifth, both detector error bounds, externally anchored (Section 5.5). Horsfall et al. [8] had no external count to validate against. Here there is one: 79,704 official BUS heat-pump redemptions paid to March 2026.

Supporting all five is inference discipline. Every existing distributional statement about GB heat pumps is a share or a correlation reported without uncertainty. Here every index carries a bootstrap interval, every null carries a minimum detectable effect, and the null is calibrated against a targeted scheme measured on the identical frame with the identical estimator. No signal at a resolution where a targeted instrument on the same data shows one 14.4 times as large is a claim no other source can currently make.

### 2.4 Reconciliation with the nearest neighbour

This paper does not contradict Leather and Marshall [3], and it should not be read as rebutting them. The two measurements differ in era, numerator, denominator and deprivation domain: theirs is a stock of installations in use over 2008 to 2024 ranked on the IMD income domain, with no per-household denominator; this one is a flow of BUS-window retrofit lodgements per household ranked on the overall IMD. Once the eras are separated, the two agree. The era series measured here on a single consistent frame is +0.1078 pre-RHI, +0.0746 in the RHI era and +0.0173 in the BUS window (Section 5.4), which is exactly their post-2022 convergence towards the poorer third, measured with an index and an interval rather than a share. The first two of those three are not statistically distinguishable from each other; the RHI-era and BUS-window values are.

The residual literature risk is recorded here in the open. The BUS Evaluation Final Report is due in 2026, and the 2025 Interim Report is already published [15]. Neither interim report contains any deprivation, IMD, LSOA, decile or rural analysis, verified by full-text search, so the small-area incidence corner remains open; the final report is nevertheless a live threat to any survey-adjacent framing and the literature should be re-scanned before submission. A recent grey summary [16] reports nearly 80,000 heat pumps supported over four years of the scheme and 52 per cent of cumulative grants going to urban homes, again with no socio-economic stratification.

## 3 Data

### 3.1 The certificate register and the adoption numerator

The lead source is the domestic Energy Performance Certificate register for England and Wales, held locally as annual extracts `certificates-2012.csv` through `certificates-2026.csv`, comprising 23,568,263 certificates. The full register is streamed in a single pass in 132 seconds. Every certificate carries a heat-source free-text description, main fuel, lodgement date, transaction type, tenure, floor area, property type, postcode, local authority and, for most records, a Unique Property Reference Number (UPRN).

The adoption detector fires when `mainheat_description` matches "heat pump" or the Welsh-language "pwmp gwres". Detector behaviour across schema vintages was verified before any pipeline was built: the `mainheat_description` fill rate is 1.000 in every annual file from 2012 to 2026, the detector fires in every year from 7,459 certificates in 2012 to 64,596 in 2025, and UPRN fill runs from 97.3 to 99.2 per cent by year. Over the whole register the detector returns 378,981 heat-pump certificates, 1.61 per cent of the register. The heat-source description resolves them exhaustively into 341,657 air source, 32,753 ground source, 2,738 water source, 431 community and 1,402 that name no source type, on a mutually exclusive assignment with priority community, then water, then air, then ground; 363 of the descriptions are in Welsh, which is a language tag rather than a technology and cuts across those five categories. An earlier Stage-0 pass reported 342,027 air source and 32,849 ground source using independent substring counters that can fire more than once on the same description; the 370-row and 96-row differences are exactly the descriptions that also name a water source or a community scheme, and those Stage-0 figures are superseded here. New-dwelling lodgements are separated from retrofit lodgements using `transaction_type`, giving 181,170 new-dwelling and 197,811 retrofit-candidate lodgements.

The analysis numerator is the set of retrofit heat-pump lodgements dated within the BUS window of 23 May 2022 to 31 March 2026, deduplicated to the earliest such lodgement per UPRN. Rows without a UPRN are retained as separate properties. This gives 82,691 lodgements resolving to 75,393 distinct properties in England and Wales, of which 69,343 are in England and 6,048 in Wales. After the postcode-to-LSOA join, which succeeds at 99.88 per cent, 69,259 English properties enter the incidence frame.

The Scottish domestic register enters the diffusion census only. It comprises 40 quarterly extracts from 2016 Q2 to 2026 Q1 and 1,500,351 certificates, all 40 files carrying every required field. BUS does not operate in Scotland and no SIMD rank file is held locally, so there is no Scottish deprivation arm.

### 3.2 Denominators

The primary denominator is the count of households per LSOA from the DESNZ sub-regional fuel poverty statistics, 2024 edition, England only, totalling 24,845,794 households. The published table is on 2021 LSOA geography and the deprivation and price frames are on 2011 geography, so household counts are apportioned from 2021 to 2011 codes through an ONS Postcode Directory crosswalk (February 2026 edition) weighted by EPC dwelling stock. Of the 33,755 published 2021 codes, 31,810 exist unchanged in the 2011 geography, so the apportionment binds on 1,945 codes, and it preserves the national household total exactly.

Two alternative denominators are used in the observability attack and are constructed from the register itself: the count of distinct EPC-covered UPRNs per LSOA, and the count of all certificate lodgements in the BUS window per LSOA (6,176,944 in England).

### 3.3 Ranking variables

Deprivation is the 2019 English Index of Multiple Deprivation, File 7, LSOA level. Deciles run 1 for the most deprived to 10 for the least deprived, so a positive concentration index means adoption is concentrated in less deprived areas throughout this paper.

Property value is the LSOA median transacted price from HM Land Registry Price Paid data, 2019 to 2026, restricted to arms-length transactions, 5,989,395 sales in total. Exactly one of the 32,844 English LSOAs records no arms-length transaction at all and therefore has no median, so the value arm runs on 32,843 areas. A stricter rule requiring at least five qualifying transactions would drop a further nine; Section 5.1 shows those nine make no difference to anything, since they carry no adoptions, and the reported value arm is the 32,843 frame throughout. This is an area median, not the transacted value of the adopting property, and every value-arm result inherits that approximation.

Because IMD 2019 is an English index and the fuel poverty household table is England only, the incidence measurement is England only. Wales enters the counts and the coverage validation but not the indices.

### 3.4 Gas-grid and rurality covariates

No gas-grid connection record is held locally. Two independent LSOA measures of mains-gas prevalence are therefore built from the register, both over all certificates rather than heat-pump certificates. The first, `gas_share`, is the share of an LSOA's 2012 to 2026 certificates whose main fuel is mains gas. The second, `gasflag_share`, is the share of certificates with a readable `mains_gas_flag` that carry Y; the flag is readable on 15,683,910 of 23,568,263 certificates. The two agree at Pearson r = 0.9684 across 32,844 LSOAs, and every standardisation is reported on both. Neither is a connection record: main fuel says what the dwelling burns, and the flag is missing on 57.2 per cent of the 378,981 heat-pump certificates lodged from 2012 to 2026 and on 57.7 per cent of the 180,119 lodged inside the BUS window. That missingness is almost entirely a new-dwelling artefact: the flag is readable on 2 of the 97,428 new-dwelling heat-pump certificates in the window against 76,157 of the 82,691 retrofit ones, so within the retrofit population the paper actually measures it is missing on 7.9 per cent. The Xoserve off-gas postcode list, which would give a direct connection measure, is an open download that has not been taken and is the obvious next improvement.

Rurality is the ONS rural-urban classification of the property postcode, carried through the ONS Postcode Directory, aggregated to an LSOA rural share. Two further stock covariates enter the widest standardisation: the LSOA share of certificates for flats, and mean certificate floor area.

### 3.5 External official statistics

The DESNZ Boiler Upgrade Scheme official statistics, May 2026 edition, provide the external anchor. The relevant tables are the national monthly series (M1.1), the local authority cumulative table to March 2026 (Q1.2), the local authority by financial year table (A1.7), the rural-urban split (1.5) and the on-gas and off-gas split (1.6). A scope limit recorded before the build and carried here: the scheme publishes no local authority by month table, so all coverage validation runs on the local authority cumulative table, the local authority by financial year table and the national monthly series. Redemptions paid for heat pumps to March 2026 total 79,704 for England and Wales. The rural-urban table (1.5) to May 2026 records 41,231 rural and 43,203 urban heat pumps, a rural share of 48.83 per cent. The gas-grid table (1.6) records 52,376 on the gas grid and 32,058 off it, an on-grid share of 62.03 per cent.

### 3.6 Data availability

Every source is a public, open download requiring no account: the domestic EPC registers for England and Wales and for Scotland; the DESNZ Boiler Upgrade Scheme official statistics; the English Index of Multiple Deprivation 2019; the ONS Postcode Directory; the DESNZ sub-regional fuel poverty statistics; and HM Land Registry Price Paid data. Raw payloads are not redistributed. The analysis pipeline is deterministic with SEED = 0 in every script, the only stochastic element being the bootstrap, which draws from `numpy.random.default_rng(0)`. Full-data runtimes are 132 s for the register extract, 81 s for stock composition, 24 s for the geography build, 77 s for the prior-certificate pass, 18 s for the headline, 73 s for the attack, 14 s for the supporting results and 269 s for the red-team recomputation, which includes a second streaming pass over the heat-source description field and the full refitted standardisation bootstrap.

## 4 Method

### 4.1 The concentration index

Let $i = 1,\dots,N$ index LSOAs, let $n_i$ be the count of detected adoptions in area $i$, let $h_i$ be the count of households, and let areas be sorted ascending on the ranking variable (deprivation rank, so that low ranks are the most deprived, or LSOA median price). Write the household share $w_i = h_i / \sum_j h_j$, the area adoption rate $y_i = n_i / h_i$, and the national rate $\mu = \sum_i n_i / \sum_i h_i$. Define the fractional household rank at the midpoint of each area's mass,

$$R_i \;=\; \sum_{j<i} w_j \;+\; \tfrac{1}{2} w_i .$$

The household-weighted concentration index is

$$C \;=\; \frac{2}{\mu} \sum_{i=1}^{N} w_i \, y_i \left( R_i - \tfrac{1}{2} \right) \;=\; \frac{2\,\operatorname{cov}_w\!\left(y, R\right)}{\mu} .$$

$C$ is bounded on $[-1, 1]$. It is zero when the adoption rate is equal in every area, positive when adoption is concentrated at the high end of the ranking variable, and negative when it is concentrated at the low end. With the deprivation ranking used throughout, positive means pro-affluent and negative means pro-deprived. The estimator, and the Kakwani-style progressivity comparison in Section 5.1, follow the standard formulation used in the distributional-incidence literature [17, 18, 19].

Because the BUS grant is a flat payment per installation, the concentration index of scheme spending is identically the concentration index of adoption, whatever the grant level. No spending total is required and none is reported. This equivalence holds only for the subpopulation actually funded by the scheme, which Section 5.2 shows the numerator is not.

### 4.2 Uncertainty, and the minimum detectable effect

All intervals are non-parametric bootstrap intervals over areas: LSOAs are resampled with replacement, $B = 1{,}000$ replicates at SEED = 0 for every index reported in the main tables, and $B = 400$ for the stratified within-group indices in Section 5.3. The reported interval is the 2.5th to 97.5th percentile of the replicate distribution and the reported standard error $\widehat{\mathrm{se}}(C)$ is its standard deviation.

Because the headline is a null, its resolution is stated rather than assumed. The minimum detectable effect at 80 per cent power and the 5 per cent two-sided level is

$$\mathrm{MDE}_{80} \;=\; \left( z_{1-\alpha/2} + z_{0.80} \right) \widehat{\mathrm{se}}(C) \;=\; 2.802\, \widehat{\mathrm{se}}(C).$$

Every null in this paper is reported with its MDE. The MDE is a power statement: a true index of at least $\mathrm{MDE}_{80}$ in absolute value would have been detected with 80 per cent probability, and anything smaller would not. It is not an exclusion statement, and the two are kept distinct throughout. Where an exclusion is claimed it is derived from the achieved interval by two one-sided tests: the smallest supportable equivalence bound is $\max(|L_{90}|, |U_{90}|)$, the larger absolute endpoint of the achieved 90 per cent interval. For the headline that bound is 0.0329, against an MDE of 0.0255; an earlier draft converted the power statement into an exclusion at the MDE itself, and that conversion is withdrawn.

Cell-level adoption rates carry exact Poisson intervals, with the lower and upper limits at level $\alpha$ for a count $c$ over exposure $e$ given by $\tfrac{1}{2}\chi^2_{\alpha/2, 2c} / e$ and $\tfrac{1}{2}\chi^2_{1-\alpha/2, 2c+2} / e$. Rate ratios between groups carry log-normal Poisson intervals with standard error $\sqrt{1/c_1 + 1/c_0}$.

### 4.3 Decomposition by stratum

To test whether the aggregate index is a stratification artefact, partition the LSOAs into groups $k$ (rural against urban, gas-prevalence quintile, or their interaction). Let $w_k$ be the household share of group $k$, $\mu_k$ its adoption rate and $C_k$ the concentration index computed within the group. The index decomposes as

$$C \;=\; \underbrace{\sum_{k} w_k \, \frac{\mu_k}{\mu} \, C_k}_{\text{within}} \;+\; \underbrace{B}_{\text{between}},$$

where the between component $B$ is the residual, capturing the covariance between group adoption rates and group position in the deprivation ranking. A sign disagreement between $C$ and the within component is Simpson's paradox in the index, and is reported as such.

### 4.4 Indirect standardisation

To ask what the index would be if areas did not differ in the physical determinants of heat-pump suitability, adoption counts are indirectly standardised. A Poisson generalised linear model with a log household offset is fitted across all LSOAs,

$$\mathbb{E}\!\left[ n_i \mid \mathbf{x}_i \right] \;=\; h_i \exp\!\left( \alpha + \mathbf{x}_i' \boldsymbol{\beta} \right),$$

where $\mathbf{x}_i$ contains the mains-gas prevalence and rural share of area $i$, and in the widest specification also the squared gas share, the flat share and mean floor area. Writing $\hat{n}_i$ for the fitted expected count, the standardised index is the concentration index of the observed-to-expected ratio $\rho_i = n_i / \hat{n}_i$, weighted by expected counts,

$$C^{*} \;=\; \frac{2}{\bar{\rho}} \sum_{i} \tilde{w}_i \, \rho_i \left( R_i - \tfrac{1}{2} \right), \qquad \tilde{w}_i = \frac{\hat{n}_i}{\sum_j \hat{n}_j}, \qquad \bar{\rho} = \frac{\sum_i n_i}{\sum_i \hat{n}_i},$$

with $R_i$ the fractional expected-count rank. Model fit is reported as the share of null deviance explained, $1 - D/D_0$.

The bootstrap for $C^{*}$ is not the same object as the bootstrap for $C$, and the difference is stated rather than glossed. The intervals reported in Table 7 fit the Poisson model once on the full sample, hold the fitted expected counts $\hat{n}_i$ fixed, and then resample areas. They are therefore conditional on the fitted model and propagate no coefficient uncertainty. A full bootstrap that refits the model inside every replicate is reported alongside them in Table 7b. It does not widen the intervals; it narrows them, by between 2 and 28 per cent, because a refitted expectation absorbs part of the resampling variation in the observed counts. The wider conditional interval is the one retained in the main text throughout, as the more conservative of the two, and the one place where the choice changes a verbal conclusion is flagged in Section 5.3.

Indirect standardisation is a descriptive device here. It answers what the index looks like once areas are compared to like areas on gas and rurality. It does not identify a causal effect of the gas grid on adoption, and none is claimed.

### 4.5 Pre-specification

The abstract-carrying statistic was named before computation at the Stage-0 identification gate: the BUS-era incidence index of observed heat-pump adoption across the deprivation and property-value distributions, with the instruction to attack it first. Two lines of attack were named at the same time and are reported in Sections 5.2 and 5.3 whatever their outcome. The gate also recorded, in advance, that EPC lodgement is voluntary outside sale, letting and grant triggers, that the detector's false-negative bound is a headline deliverable rather than a footnote, and that the near-unity national ratio between detected lodgements and official redemptions must never be presented as coverage.

After the first revision the paper went through a second adversarial round it had not previously had: six further attacks registered in advance with numeric falsification conditions, each gated by paired synthetic-world controls that must fire on a constructed false world and stay quiet on a constructed true one. Four were admissible. Three overturned specific readings that are repaired in this text, namely the exclusion reading of the MDE, the wealth attribution of the value gradient and the two-block tenure account; the fourth sustained the gas standardisation against outcome contamination in the covariate. Two attacks failed their claim-true control gates and were ruled inadmissible, so the claims they targeted, the published specification range and the least-favourable-cut reading of the five-covariate standardisation, were left untested by attack; the specification range was subsequently measured directly by full enumeration of the paper's own specification space, reported in Section 5.3, and the least-favourable label is simply not asserted.

## 5 Results

### 5.0 The named statistic and the outcome of the pre-specified attack

The named statistic and its attack verdict are stated first, before any table, because the verdict conditions everything that follows.

Measured values: C_IMD = +0.0173 (-0.0005 to +0.0357) and C_value = +0.1596 (+0.1377 to +0.1781).

Attack outcome: overturned. Neither index survives as a distributional statement about the scheme. C_IMD is a cancellation of large opposed components: it moves from -0.1243 to +0.1517 across tenure blocks, and the full product space of the paper's own defensible specification choices, 180 cells enumerated in Section 5.3, spans -0.0683 to +0.1531 with 72 cells negative and 108 positive. C_value is a dwelling-size gradient: re-ranked on price per square metre it is -0.0051, and it loses between 80 and 93 per cent of its magnitude across the three reported standardisations on gas prevalence and rurality. The finding is reported as it stands. No repaired headline has been constructed, and the pipeline was stopped rather than searched for one.

The rest of this section reports the null, the two attacks, the internal benchmark, the detector bounds and the diffusion profile in that order.

### 5.1 Finding 1: the deprivation index is null, and the null is not informative

Table 1 gives the adoption rate per 1,000 households by deprivation decile over the BUS window, England, with exact Poisson intervals.

Table 1. Observed retrofit heat-pump adoption by IMD 2019 decile, BUS window, England.

| IMD decile | LSOAs | households | adoptions | per 1,000 | 95% CI |
|---|---:|---:|---:|---:|---|
| 1 (most deprived) | 3,284 | 2,443,094 | 5,055 | 2.069 | 2.012 to 2.127 |
| 2 | 3,284 | 2,473,684 | 4,673 | 1.889 | 1.835 to 1.944 |
| 3 | 3,285 | 2,532,857 | 5,607 | 2.214 | 2.156 to 2.272 |
| 4 | 3,284 | 2,542,288 | 8,344 | 3.282 | 3.212 to 3.353 |
| 5 | 3,285 | 2,531,615 | 9,241 | 3.650 | 3.576 to 3.725 |
| 6 | 3,284 | 2,571,458 | 10,439 | 4.060 | 3.982 to 4.138 |
| 7 | 3,284 | 2,493,111 | 9,005 | 3.612 | 3.538 to 3.687 |
| 8 | 3,285 | 2,484,893 | 7,545 | 3.036 | 2.968 to 3.106 |
| 9 | 3,284 | 2,434,579 | 5,574 | 2.290 | 2.230 to 2.350 |
| 10 (least deprived) | 3,285 | 2,338,215 | 3,776 | 1.615 | 1.564 to 1.667 |

The profile is an inverted U peaking in decile 6, not a gradient. The least deprived decile adopts at 0.78 times the rate of the most deprived (0.748 to 0.814), and 52.5 per cent of adoptions fall in the less deprived half of England, which holds 49.6 per cent of households. The concentration index summarising the ten decile rates is C_IMD = +0.0173 (-0.0005 to +0.0357), with a bootstrap standard error of 0.0091 on 69,259 adoptions across 32,844 LSOAs, giving a minimum detectable effect of 0.0255 at 80 per cent power. The power statement supported by the design is that a true absolute index of 0.0255 or larger would have been detected with 80 per cent probability. The exclusion statement supported by the achieved interval is coarser: the 90 per cent interval runs +0.0022 to +0.0329, so the smallest equivalence bound the data support by two one-sided tests is 0.0329, true gradients of 0.0329 or larger in either direction are ruled out, and smaller ones are not resolvable at this sample size. An earlier draft converted the power statement into an exclusion at the MDE itself; that reading is withdrawn, since every true gradient between 0.0255 and 0.0357 lies inside the achieved two-sided confidence set. Because the 90 per cent lower limit sits above zero, the point estimate is also one-sided significant at the 5 per cent level in the pro-affluent direction. The statement not supported by the data is that there is no gradient.

Even that carefully phrased exclusion is of limited use, for two reasons developed below. A rank-based summary index cannot represent a non-monotone profile, and the adoption profile by decile in Table 1 is emphatically non-monotone. And this particular zero is the arithmetic sum of components that are individually large.

Table 2 gives the paired value arm.

Table 2. Observed retrofit heat-pump adoption by LSOA median-price decile, BUS window, England. The deciles are cut on the stricter 32,834-area frame described in Section 3.3, which is why the LSOA column sums to 32,834 rather than 32,843; the nine areas that differ carry no adoptions, so the adoption column is complete.

| value decile | LSOAs | households | adoptions | per 1,000 | 95% CI |
|---|---:|---:|---:|---:|---|
| 1 (lowest value) | 3,284 | 2,407,835 | 4,862 | 2.019 | 1.963 to 2.077 |
| 2 | 3,283 | 2,479,454 | 3,697 | 1.491 | 1.443 to 1.540 |
| 3 | 3,283 | 2,491,481 | 4,332 | 1.739 | 1.687 to 1.791 |
| 4 | 3,284 | 2,507,863 | 5,719 | 2.280 | 2.222 to 2.340 |
| 5 | 3,283 | 2,517,764 | 6,924 | 2.750 | 2.686 to 2.816 |
| 6 | 3,283 | 2,538,287 | 7,920 | 3.120 | 3.052 to 3.190 |
| 7 | 3,284 | 2,538,581 | 8,961 | 3.530 | 3.457 to 3.604 |
| 8 | 3,283 | 2,513,867 | 8,768 | 3.488 | 3.415 to 3.562 |
| 9 | 3,283 | 2,448,339 | 9,033 | 3.689 | 3.614 to 3.766 |
| 10 (highest value) | 3,284 | 2,397,177 | 9,043 | 3.772 | 3.695 to 3.851 |

The value profile is close to monotone above decile 2, and the index is positive at the published specification, C_value = +0.1596 with a bootstrap interval of +0.1377 to +0.1781 and a standard error of 0.0102, an interval on sampling error at that single cell rather than a bound across specifications, on 69,259 adoptions across 32,843 LSOAs. Section 5.3 shows what it is positive about: dwelling size, not price per unit of floor area.

Two intervals for this one index appear in the pipeline artefacts, +0.1408 to +0.1782 from the headline script and +0.1377 to +0.1781 from the attack script, and an earlier draft attributed the gap to the two scripts running on slightly different LSOA frames, 32,834 areas against 32,843. That explanation was wrong and is withdrawn. The nine extra areas in the wider frame are areas with fewer than five qualifying price transactions; between them they carry zero adoptions and 0.019 per cent of the households, and they move the point estimate by 5e-05, from +0.159586 to +0.159636. The actual cause is Monte Carlo error. The resampler draws `rng.integers(0, m, m)`, so changing the number of areas m changes the random stream: the two runs are independent bootstrap draws at B = 1,000, not the same draw on different data. Rerunning both frames across twenty seeds each at B = 1,000 gives lower limits anywhere between +0.1374 and +0.1414 and upper limits anywhere between +0.1753 and +0.1797, a range that contains both reported intervals, and the two frames have indistinguishable mean bootstrap standard errors of 0.0097. Taking B = 20,000 converges them, to +0.1396 to +0.1778 on the narrower frame and +0.1396 to +0.1779 on the wider. The wider of the two B = 1,000 intervals, +0.1377 to +0.1781, is the one quoted throughout the paper, as the least favourable cut; no substantive statement depends on the choice.

For completeness the Kakwani-style comparison, C_value minus a household-weighted Gini of LSOA median price of 0.2993, is -0.1397. That figure inherits every limitation of the area-median value proxy, is not a household-level progressivity statistic, and is not quoted as a headline.

So the two arms of the named statistic disagree in a specific way: adoption is concentrated where area prices are higher while being roughly flat across deprivation deciles. Sections 5.2 and 5.3 resolve the disagreement. In resolving it they destroy both numbers.

### 5.2 Finding 2, pre-specified attack A: the numerator is lodgements from several programmes, and its composition drives the index

The detector fires on a certificate lodgement, not on an installation. Lodgement is compulsory on sale, on new letting and on some grant routes, and is otherwise voluntary. Four tests follow.

Test 1: denominator swap, Table 3. The numerator is held fixed at the same 69,259 adoptions; only what adoption is expressed per changes.

Table 3. The headline index under three denominators, same numerator.

| denominator | C_IMD | 95% CI | SE | MDE (80%) |
|---|---:|---|---:|---:|
| households (dwelling stock) | +0.0173 | -0.0005 to +0.0357 | 0.0091 | 0.0255 |
| distinct EPC-covered UPRNs | +0.0673 | +0.0490 to +0.0865 | 0.0093 | 0.0260 |
| all BUS-window lodgements | +0.1145 | +0.0960 to +0.1334 | 0.0094 | 0.0263 |

The three intervals do not overlap. The gap between them is the lodgement-propensity gradient itself, which is directly measurable and is pro-deprived: all BUS-window lodgements per household have C = -0.0884 (-0.0915 to -0.0853) on 6,176,944 events, and EPC-covered stock per household has C = -0.0455 (-0.0472 to -0.0438) on 16,977,464 properties. Deprived areas lodge more certificates per dwelling, because they transact and re-let more often, so a household-denominated index of a lodgement-detected event is dragged towards the deprived end by observability alone.

This is the finding that overturned the original framing of this paper, and it deserves to be stated in its uncomfortable form. The direction of the observability bias is known rather than assumed, and it works against the null: relative to what actually gets certificated, heat pumps are distinctly pro-affluent. The household-denominated headline of +0.0173 is the most pro-deprived of the three defensible denominators, and it is the one the original design named.

Test 2: numerator composition by tenure. Table 4 splits the numerator into tenure blocks with separate indices. An earlier draft's version of this table showed three tenures and omitted the 2,693 properties whose certificate tenure is unknown; the omission is repaired here, and it matters.

Table 4. The numerator by tenure, with separate indices. The tenure-unknown block was quantified in the second adversarial round against the deprivation ranking only, so its value-arm index was not computed and is not reported.

| tenure | properties | share | C_IMD | 95% CI | C_value | 95% CI |
|---|---:|---:|---:|---|---:|---|
| owner-occupied | 32,907 | 47.5% | +0.1235 | +0.1066 to +0.1398 | +0.2372 | +0.2176 to +0.2540 |
| social rented | 25,589 | 36.9% | -0.1243 | -0.1537 to -0.0916 | +0.0165 | -0.0200 to +0.0490 |
| private rented | 8,070 | 11.7% | -0.0117 | -0.0507 to +0.0274 | +0.2166 | +0.1733 to +0.2580 |
| unknown on the certificate | 2,693 | 3.9% | +0.1517 | +0.0965 to +0.2106 | . | . |

Because the ranks are fixed by the household distribution, the aggregate index is exactly the event-weighted mean of the block indices over any partition of the numerator, and the four blocks of Table 4 reconstruct +0.0173 to four decimal places, with contributions of +0.0587 from owner-occupied, -0.0459 from social rented, -0.0014 from private rented and +0.0059 from the tenure-unknown block. An earlier draft described the aggregate as a cancellation of the owner-occupied block against the social rented block alone; that two-term account is withdrawn as incomplete, because the three blocks it named reproduce only +0.0114 of the +0.0173. The residual 2,693 properties, 3.89 per cent of the numerator and all carrying the tenure value unknown, have the largest deprivation index in the decomposition, +0.1517 (+0.0965 to +0.2106), and supply 34.1 per cent of the aggregate. The cancellation of large opposed tenure components is confirmed; the two-term account of it was not complete. Social landlord retrofit is 36.9 per cent of the numerator and is not the same funding route as a household applying for a BUS voucher. The transaction-type field confirms that several programmes are visibly present in the same stream: within the window's heat-pump lodgements, 6,592 carry transaction type "ECO assessment", 1,826 "RHI application", 1,355 "grant scheme", 489 "assessment for green deal" and 285 "following green deal", alongside 22,931 "marketed sale", 21,478 "rental", 13,433 "none of the above" and 3,323 "stock condition survey". A concentration index computed over that mixture is not the incidence of any one scheme. Two of the tenure-specific value indices, owner-occupied at +0.2372 and private rented at +0.2166, are not statistically distinguishable from each other.

Test 3: numerator variants from the prior certificate. Of the 69,259 English BUS-window properties, 31,165 have a previous non-heat-pump certificate and therefore an observed switch, 17,339 already showed a heat pump on their previous certificate, and 20,755 have no earlier certificate at all. Table 5 recomputes both indices on each.

Table 5. Both indices on four numerator definitions.

| numerator | adoptions | C_IMD | 95% CI | C_value | 95% CI |
|---|---:|---:|---|---:|---|
| all detected | 69,259 | +0.0173 | -0.0005 to +0.0357 | +0.1596 | +0.1377 to +0.1781 |
| observed switchers only | 31,165 | -0.0108 | -0.0315 to +0.0097 | +0.0993 | +0.0774 to +0.1204 |
| excluding known prior heat pump | 51,920 | +0.0164 | -0.0020 to +0.0353 | +0.1449 | +0.1244 to +0.1629 |
| no prior certificate only | 20,755 | +0.0574 | +0.0303 to +0.0835 | +0.2134 | +0.1866 to +0.2388 |

Restricting to properties that demonstrably lodge certificates moves C_IMD to the pro-deprived side of zero; restricting to properties new to the register moves it to +0.0574, which is distinguishable from zero. The index is a function of which subpopulation is measured, and no principled argument selects one of these four as the target. The all-detected and excluding-prior-heat-pump variants are not distinguishable from each other, which is the one reassuring comparison in the table. These four numerators and the three denominators of Table 3 are two of the four dimensions of the specification space enumerated in Section 5.3.

The fourth test, reported in Section 5.5, bounds the detector's two error channels against the official redemption count.

### 5.3 Finding 3, pre-specified attack B and its successor: the value gradient is dwelling size and gas-grid geography, not wealth

Before conditioning on anything, the ranking variable itself contains most of the answer. An LSOA median transacted price is a joint function of price per unit of floor area and of the size mix of what transacts, and rural off-gas areas transact larger dwellings. Ranking the identical 69,259 adoptions on the price-per-square-metre proxy, LSOA median price divided by mean certificate floor area, with the identical estimator and the identical B = 1,000 bootstrap at SEED = 0, gives C_ppsm = -0.0051 (-0.0258 to +0.0127), against C_value = +0.1596, on rankings whose household-weighted rank correlation is 0.907. None of the value gradient survives dividing dwelling size out of the ranking variable. The paired synthetic-world controls discriminate in both directions: a numerator generated from floor area alone returns C_ppsm = +0.0502 under this test, and one generated from price per square metre alone returns +0.1738, so the test fires on a size gradient and spares a genuine price gradient. The value gradient of Table 2 is therefore a dwelling-size gradient: adoption concentrates where homes are larger, not where they are worth more per unit of floor area. An earlier draft presented C_value as clearly positive evidence of concentration in higher-value property; that wealth reading is withdrawn, and the standardisations below explain the size gradient's geography rather than remove a wealth effect.

Heat pumps are installed where mains gas is absent, and gas absence is spatially organised in a way that correlates with deprivation, property value and dwelling size alike. Table 6 gives adoption by household-weighted gas-prevalence quintile, with the deprivation and value indices computed within each quintile.

Table 6. Adoption and within-quintile indices by LSOA mains-gas prevalence.

| gas quintile | LSOAs | adoptions | per 1,000 | C_IMD within | 95% CI | C_value within | 95% CI |
|---|---:|---:|---:|---:|---|---:|---|
| 1 (least gas) | 6,005 | 43,260 | 8.706 | +0.0723 | +0.0469 to +0.0997 | +0.1510 | +0.1229 to +0.1781 |
| 2 | 6,275 | 11,591 | 2.333 | +0.0004 | -0.0538 to +0.0442 | +0.0419 | -0.0071 to +0.0920 |
| 3 | 6,582 | 6,993 | 1.407 | +0.0016 | -0.0401 to +0.0411 | -0.0212 | -0.0592 to +0.0182 |
| 4 | 6,869 | 4,964 | 0.999 | -0.0588 | -0.0939 to -0.0183 | -0.0129 | -0.0522 to +0.0242 |
| 5 (most gas) | 7,113 | 2,451 | 0.493 | -0.0027 | -0.0345 to +0.0324 | +0.0102 | -0.0201 to +0.0448 |

The adoption rate falls by a factor of 17.7 from the least to the most gas-connected quintile. By the ONS rural-urban classification the ratio is 5.99, rural areas adopting at 8.788 per 1,000 on 39,355 adoptions against urban 1.468 on 29,904. Jointly, rural low-gas areas adopt at 15.966 per 1,000 against 0.487 in urban high-gas areas, a factor of 32.8.

The stratification reverses the sign of the deprivation index. Decomposing C_IMD by rural and urban gives a within component of -0.1316 and a between residual of +0.1489: adoption is pro-deprived inside rural England, C = -0.1778 (-0.2017 to -0.1537), and pro-deprived inside urban England, C = -0.0708 (-0.0981 to -0.0445), and the entire positive aggregate is the between-group term produced by rural areas being simultaneously less deprived and far more likely to adopt. The rural-by-gas decomposition gives the same answer, a within component of -0.0700 against a between residual of +0.0873. Decomposing by gas quintile alone gives a within component of +0.0411 and a between residual of -0.0238; the sign reversal is therefore specific to the rural-urban partition, which is the partition that separates the physical determinant from the deprivation ranking most sharply.

Table 7 gives the indirect standardisations. Two covariates, LSOA gas prevalence and rural share, explain 43.0 per cent of the Poisson deviance in adoption counts, rising to 45.2 per cent with a quadratic gas term, the flat share and mean floor area.

Table 7. Indirectly standardised indices, Poisson model with log household offset. Each row names its covariates in full; the rows are alternative specifications and are not cumulative.

| covariates in the Poisson model | k | deviance explained | C_IMD* | 95% CI | MDE (80%) |
|---|---:|---:|---:|---|---:|
| none (raw index) | 0 | . | +0.0173 | -0.0005 to +0.0357 | 0.0255 |
| gas share, rural share | 2 | 0.4301 | -0.0190 | -0.0368 to +0.0005 | 0.0259 |
| gas share, gas share squared, rural share | 3 | 0.4432 | -0.0199 | -0.0373 to -0.0003 | 0.0257 |
| gas flag share, rural share | 2 | 0.4282 | -0.0168 | -0.0349 to +0.0029 | 0.0259 |
| gas share, gas share squared, rural share, flat share, mean floor area | 5 | 0.4523 | -0.0236 | -0.0408 to -0.0043 | 0.0254 |

| covariates in the Poisson model | k | deviance explained | C_value* | 95% CI | MDE (80%) |
|---|---:|---:|---:|---|---:|
| none (raw index) | 0 | . | +0.1596 | +0.1377 to +0.1781 | 0.0287 |
| gas share, rural share | 2 | 0.4301 | +0.0157 | -0.0039 to +0.0350 | 0.0268 |
| gas flag share, rural share | 2 | 0.4282 | +0.0105 | -0.0086 to +0.0293 | 0.0268 |
| gas share, gas share squared, rural share, flat share, mean floor area | 5 | 0.4523 | +0.0318 | +0.0121 to +0.0506 | 0.0267 |

The value index, the one arm of the named headline whose interval was clear of zero, collapses. The largest of the three reported standardised values comes from the five-covariate model, and it is the one quoted first: standardising on gas share, its square, rural share, the flat share and mean floor area leaves +0.0318 with a bootstrap interval of +0.0121 to +0.0506 at that cell alone, which is distinguishable from zero there but still barely a fifth of the raw index and only modestly above the design's own detection floor of 0.0267. On gas prevalence and rurality alone, which is the two-covariate specification and not the five-covariate one, the index retains a tenth of its magnitude, at this specification and not as a bound over the family: +0.0157 (-0.0039 to +0.0350) on the main-fuel gas measure and +0.0105 (-0.0086 to +0.0293) on the certificate flag measure, both intervals spanning zero as published; the purged-covariate check below shows the first of the two acquires an interval clear of zero once the covariate is decontaminated. The honest summary across the three reported specifications is that between 80 and 93 per cent of the value gradient is removed by area covariates that describe the physical suitability of the dwelling stock rather than the wealth of its occupants. No claim is made that the five-covariate model is the least favourable admissible covariate set: the design has not bounded the standardised index over the lattice of admissible covariate sets, the one registered attempt to do so failed its own control gate and was inadmissible, and the enumerated envelope below refutes the analogous least-favourable reading on the deprivation arm directly. One further consequence of the re-ranking result is a reading note for Table 7: mean floor area is one of the covariates in the five-covariate row, so part of what that specification removes is the size composition that generates the value gradient in the first place, not a wealth effect.

The deprivation index changes sign under the same treatment, from +0.0173 to between -0.0168 and -0.0236, with two of the four standardised intervals excluding zero. None of the four standardised deprivation values of Table 7 is large: those four sit inside a band of roughly plus or minus 0.024, which is at the edge of what the design can resolve. That band describes the standardisation dimension alone, varied from the base cell; the enumeration at the end of this section shows what happens when it is varied jointly with the others.

Table 7b gives the same seven specifications under a full bootstrap that refits the Poisson model inside every replicate, so that coefficient uncertainty is propagated rather than conditioned away. Every point estimate is unchanged to four decimal places. Every interval is narrower, not wider, by between 2 and 28 per cent, because a refitted expectation absorbs part of the resampling variation in the observed counts; the standard error ratios run from 0.72 to 0.98.

Table 7b. The same standardisations under the conditional bootstrap reported above and under a full bootstrap refitting the model in every replicate, B = 1,000 at SEED = 0 in both.

| covariates | index | conditional 95% CI | full 95% CI | width ratio |
|---|---|---|---|---:|
| gas share, rural share | C_IMD* | -0.0368 to +0.0005 | -0.0355 to -0.0009 | 0.93 |
| gas share, gas share squared, rural share | C_IMD* | -0.0373 to -0.0003 | -0.0360 to -0.0020 | 0.92 |
| gas flag share, rural share | C_IMD* | -0.0349 to +0.0029 | -0.0326 to +0.0009 | 0.89 |
| five covariates | C_IMD* | -0.0408 to -0.0043 | -0.0377 to -0.0083 | 0.81 |
| gas share, rural share | C_value* | -0.0039 to +0.0350 | -0.0032 to +0.0337 | 0.95 |
| gas flag share, rural share | C_value* | -0.0086 to +0.0293 | -0.0077 to +0.0294 | 0.98 |
| five covariates | C_value* | +0.0121 to +0.0506 | +0.0175 to +0.0453 | 0.72 |

One verbal conclusion depends on the choice. Under the conditional bootstrap two of the four standardised deprivation intervals exclude zero; under the full bootstrap three do, because the interval for C_IMD* on gas share and rural share tightens from one that just spans zero to one that just excludes it. The wider conditional intervals are the ones retained for the standardised indices of Table 7 and in every statement in this paper, as the more conservative choice. Nothing in the value arm changes sign or significance.

A separate check concerns the gas covariate itself, which is outcome-contaminated by construction: gas_share is computed over all 2012 to 2026 certificates including the heat-pump certificates that form the numerator, so every adoption depresses its own LSOA's gas share. The second adversarial round rebuilt the covariate with every heat-pump certificate removed from both counts, 347,676 certificates with a readable main fuel removed from the denominator and the 2,893 of them recording mains gas removed from the numerator as well. The purged measure correlates with the published one at 0.9961, and the standardisations move little: C_value* on gas share and rural share goes from +0.0157 to +0.0226 (+0.0028 to +0.0416), on the gas-flag measure from +0.0105 to +0.0143 (-0.0050 to +0.0331), on the five covariates from +0.0318 to +0.0267 (+0.0067 to +0.0461), and C_IMD* on gas share and rural share from -0.0190 to -0.0258 (-0.0436 to -0.0062). The registered attack on this ground did not overturn, and its controls discriminate, leaving +0.1595 of a gradient generated by price alone and +0.0000 of one generated by gas and rurality alone. One reading does change: on the decontaminated main-fuel covariate the two-covariate value index acquires an interval that excludes zero, so the earlier statement that the two-covariate indices are not distinguishable from zero holds on the certificate-flag measure, is fragile on the main-fuel measure, and is stated in that conditional form throughout this text.

The property-level evidence agrees with the area-level story. Of the 31,165 observed switchers in the English frame, 8,938 were on mains gas before installing a heat pump. That is 28.68 per cent of all switchers and 28.79 per cent of the 31,047 whose prior certificate carries a readable main fuel, the two denominators differing by the 118 switchers with no readable prior fuel; the first is the figure quoted here and in Appendix Table A2, because it is the one the decile table's columns sum to. The share is U-shaped in deprivation: 65.25 per cent in decile 1 and 62.11 per cent in decile 10, against 14.42 per cent in decile 5 (Appendix Table A2). Adoption at the two ends of the deprivation distribution is a different physical event, replacement of a mains gas boiler, from adoption in the middle, replacement of oil, LPG, solid fuel or electric heating off the gas grid. That is exactly why a single rank index over the whole distribution has no stable meaning here.

A final external check on the same confound, and it has to be done at the right grain. DESNZ table 1.5 classifies each redeeming property individually, so the EPC comparator must classify each detected property individually too, using the ONS rural-urban class of its own postcode rather than the majority class of its LSOA. Both flags are available. At property level 57.94 per cent of the 69,259 English detected adoptions are rural, against 56.82 per cent under the LSOA majority rule; the two disagree on 1,466 properties, 1,120 rural properties sitting in majority-urban LSOAs and 346 urban properties in majority-rural ones. The property-level flag is the like-for-like one and is used here.

DESNZ table 1.5 puts 48.83 per cent of BUS heat-pump redemptions in rural areas. Reweighting detected adoptions to that share, with weights of 0.8428 on rural and 1.2166 on urban properties, gives C_IMD = -0.0067 (-0.0247 to +0.0126) and C_value = +0.1323 (+0.1098 to +0.1514). The reweighted deprivation index is not distinguishable from the unweighted one, and both are nulls. The reweighted value index is not distinguishable from the unweighted one either, but the point estimate falls by 17.1 per cent from +0.1596, so the detector's rural over-representation accounts for about a sixth of the raw value index before any conditioning at all. The superseded LSOA-majority version of this check gave -0.0028 and +0.1359, a 14.9 per cent fall, so the correction strengthens the finding slightly rather than weakening it.

Each of the specification devices above was published one dimension at a time from the household-denominated base: three denominators (Table 3), four numerator definitions (Table 5), five standardisation states (the covariates of Table 7, counting none) and three rural reweighting states (off, the superseded LSOA-majority weights and the property-level weights). Their product is a space of 3 x 4 x 5 x 3 = 180 specifications of the same quantity, every level being one this paper itself presents as defensible, and all 180 cells are computable. The second adversarial round enumerated the full space from the pipeline's own code; the enumeration is deterministic, uses the published estimator, and reproduces all twelve one-dimension-at-a-time values to four decimal places. Those twelve star cells span -0.0236 to +0.1145 and reach 6.7 per cent of the space; the full space spans -0.068317 to +0.153125, quoted at four decimal places as -0.0683 and +0.1531 hereafter. The minimum sits at the interaction of the switcher-only numerator, the five-covariate standardisation and the property-level rural reweighting on the household denominator (machine cell households_dwelling_stock x observed_switchers_only x imd_gas_rural_stock x property_level_reweight); the maximum at the no-prior-certificate numerator on the lodgement denominator with no standardisation and no reweighting (machine cell bus_window_lodgements x no_prior_certificate_only x none x off). Neither extreme is reachable by varying one dimension at a time. 42 of the 180 cells fall outside the one-at-a-time range, 39 below it and 3 above, the enumerated range is 1.59 times its width, and the sign itself is a specification choice: 72 cells are negative and 108 positive, with a median cell of +0.0041. An earlier draft quoted the one-at-a-time endpoints as a specification range of -0.024 to +0.115; that reading is withdrawn, because the endpoints of a one-dimension-at-a-time sweep are not bounds on the joint space. The minimum survives deleting the reweighting dimension entirely, -0.0588 with reweighting off, and the maximum uses neither of the two composition rules the enumeration had to fix for knobs the paper never combined, so the verdict rests on neither rule. The enumerated space is also a lower bound on the true specification space, since dimensions the paper never explored cannot appear in it. The corrected statement is stronger, not weaker, for this paper's thesis: across its own defensible specification choices the index moves by 0.22 and does not keep its sign, which is what a statistic that is not identified looks like.

### 5.4 Finding 4: the internal benchmark, and what a real gradient looks like on this frame

The six indices in Table 8 are computed on the identical frame with the identical estimator and the identical bootstrap. That is why they are comparable to one another in a way that citing an external correlation would not be.

Table 8. Six populations on one frame, England, household-denominated.

| population | events | C_IMD | 95% CI | SE | MDE (80%) |
|---|---:|---:|---|---:|---:|
| ECO assessment lodgements, BUS window | 154,094 | -0.2484 | -0.2608 to -0.2374 | 0.0061 | 0.0170 |
| all lodgements, BUS window | 6,176,944 | -0.0884 | -0.0915 to -0.0853 | 0.0016 | 0.0045 |
| BUS-window retrofit heat pumps | 69,259 | +0.0173 | -0.0005 to +0.0357 | 0.0091 | 0.0255 |
| RHI-era retrofit heat pumps | 75,322 | +0.0746 | +0.0503 to +0.0990 | 0.0122 | 0.0342 |
| pre-RHI retrofit heat pumps | 10,773 | +0.1078 | +0.0747 to +0.1430 | 0.0174 | 0.0487 |
| BUS-window new-dwelling heat pumps | 85,743 | +0.1502 | +0.1267 to +0.1729 | 0.0117 | 0.0328 |

The obligation-funded scheme designed to target deprivation reaches C = -0.2484. An earlier draft called this an order of magnitude larger in absolute value than anything measured for heat pumps. That was false and is withdrawn. It is 14.4 times the aggregate BUS-window heat-pump index of +0.0173, but the aggregate is a near-zero number, so a ratio against it says almost nothing about magnitude. Against the heat-pump indices that are not near zero the multiple is small: 1.40 times the within-rural index of -0.1778 (Table A3), 1.65 times the new-dwelling index of +0.1502 in the row three above, 2.01 times the owner-occupied index of +0.1235 (Table 4), 2.00 times the social rented index of -0.1243 and 2.30 times the pre-RHI retrofit index of +0.1078. The defensible statement is therefore the narrower one: the ECO gradient is between 1.4 and 2.3 times the largest gradients this paper measures for heat pumps, and 14.4 times the aggregate that the paper's own headline reports.

Against that yardstick the relevant statement about the flat grant is not that it is regressive but that it carries no deprivation signal in aggregate, in either direction, at a resolution where a targeted instrument on the same data and the same estimator shows one clearly. This is the sense in which the null is well powered rather than merely quiet. It is not a claim that heat-pump adoption contains no gradients comparable to ECO's, because Table 4 and Table A3 show that it does; it is a claim that they cancel in the aggregate.

The three heat-pump eras drift monotonically towards the deprived end over time, from +0.1078 pre-RHI through +0.0746 in the RHI era to +0.0173 in the BUS window. The drift is real between the RHI era and the BUS window, whose intervals do not overlap. It is not established between the pre-RHI and RHI eras, whose intervals overlap substantially and which are therefore not statistically distinguishable from each other. New-build heat pumps, which no household subsidy touches, are the most pro-affluent series in the table, at +0.1502; they are not distinguishable from the pre-RHI retrofit series, and they are distinguishable from every other row.

Two cautions on Table 8. First, the ECO row is a count of assessment lodgements, not of measures installed, and it inherits the same lodgement-observability problem as the heat-pump rows, though with the bias running in the same direction as the finding rather than against it. Second, this internal comparison is a comparison of gradients, not of targeting adequacy; independent evaluation of ECO delivery against entrenched need has been considerably more critical of its targeting than the size of this gradient alone would suggest [13].

### 5.5 Finding 5: both detector error bounds are large, and they offset

The Stage-0 gate recorded a national ratio of EPC-detected BUS-era retrofit heat-pump lodgements to official redemptions of 1.046 (83,378 against 79,704) and warned that it must never be read as coverage. Table 9 below reports 0.946. The two are not the same ratio, and the reconciliation is exact rather than approximate.

Stage 0 counted lodgements at month grain, taking every month from 2022-05 to 2026-03 inclusive and keeping only rows with a local authority code, which gives 83,378. The analysis pipeline counts them at date grain, from 23 May 2022 to 31 March 2026, on all rows: removing the 778 lodgements made between 1 and 22 May 2022 and adding back the 91 window lodgements with no local authority code gives 83,378 minus 778 plus 91, which is exactly the 82,691 lodgements of Section 3.1. Those 82,691 lodgements then deduplicate to 75,393 distinct properties, 7,298 of them being repeat lodgements on a property already counted. So the numerator of 1.046 is lodgements and the numerator of 0.946 is properties. Stated on one denominator of 79,704 redemptions, the three ratios are 1.0461 for Stage-0 month-grain lodgements, 1.0375 for date-exact window lodgements and 0.9459 for deduplicated properties. Only the last is the ratio Table 9 uses, and none of the three is a coverage rate.

Detector validation against the official statistics was otherwise reassuring: all 318 BUS local authorities matched EPC local authority codes at a rate of 1.000; the cross-section over those 318 authorities gave Pearson r = 0.8424 (0.7112 in logs) and Spearman rho = 0.7112; the national monthly series correlated at r = 0.7359 across 49 overlapping months, best at lag zero; and the three largest authorities by redemptions gave Cornwall 2,947 detected against 2,934 redeemed (ratio 1.004), Wiltshire 1,492 against 1,511 (0.987) and North Yorkshire 2,726 against 1,928 (1.414), the last inflated by the 2023 local government reorganisation.

The prior-certificate pass shows why the aggregate agreement is nevertheless meaningless as a coverage claim. Table 9 works on the deduplicated England and Wales population.

Table 9. Detector error bounds against the official redemption count.

| quantity, England and Wales | value |
|---|---:|
| BUS-window retrofit heat-pump properties detected | 75,393 |
| BUS heat-pump redemptions paid to March 2026 | 79,704 |
| raw ratio | 0.946 |
| properties whose previous certificate already showed a heat pump | 18,096 |
| false-positive share on that ground alone | 24.0% |
| properties after stripping known prior heat pumps | 57,297 |
| ratio after stripping | 0.719 |

At least 24.0 per cent of detected BUS-window heat-pump lodgements are relodgements of properties that already had a heat pump before the scheme opened. This is a floor, not an estimate, because it counts only properties with an observable earlier certificate; on the English analysis frame the equivalent share is 25.0 per cent. Stripping those properties leaves a count 28 per cent below the official redemption total, so the false-negative channel, installations that never trigger a relodgement, is at least as large as the false-positive channel. The two errors are of similar magnitude and opposite sign, and that is the entire explanation of the near-unity raw ratio.

The detected population is also compositionally different from the official one. On the property-level ONS classification, which is the grain DESNZ table 1.5 uses, 59.94 per cent of the 75,302 detected England and Wales properties with a readable rural class are rural, against 48.83 per cent of redemptions; restricting to the English analysis frame of 69,259 properties, all of which carry a readable class, the detected share is 57.94 per cent. It is the second of these that the reweighting in Section 5.3 exploits, because the reweighting runs on the English frame. A like-for-like comparison on gas is not available: BUS table 1.6 measures Xoserve gas-grid connection of the postcode (62.03 per cent on grid) while the EPC switcher figure measures the dwelling's own pre-install heating fuel (28.68 per cent previously on mains gas), and these are not the same quantity. Only the rural-urban comparison is like for like, and it is the one used for the reweighting check.

Any use of EPC lodgements as an install census must carry both bounds. Neither bound is small, and the offsetting structure means that agreement in the aggregate is not evidence that either is small.

### 5.6 Finding 6: the diffusion profile

Table 10 gives all 378,981 detected heat-pump lodgements from 2012 to 2026 in England and Wales, split by subsidy regime and by whether the certificate is for a new dwelling.

Table 10. Heat-pump lodgements by era and dwelling status, England and Wales.

| era | new dwelling | retrofit |
|---|---:|---:|
| pre-RHI (to 2014-04-08) | 11,458 | 12,440 |
| RHI (2014-04-09 to 2022-05-22) | 60,028 | 94,889 |
| BUS window (2022-05-23 to 2026-03-31) | 97,428 | 82,691 |
| after the window (to the register cut) | 12,256 | 7,791 |

New-build overtook retrofit during the BUS window. The 75,393 BUS-window retrofit properties are 61.2 per cent houses, 21.9 per cent bungalows, 15.8 per cent flats and 1.0 per cent maisonettes, with a median floor area of 82 square metres; on the same exhaustive assignment used in Section 3.1, 93.1 per cent are air source (70,179), 6.3 per cent ground source (4,719) and the remaining 0.7 per cent water source (427), unnamed (59) or community (9). Of the 34,284 observed switchers in England and Wales, 29,784 (86.9 per cent) held a prior energy band of D or worse (D 12,928, E 10,073, F 4,848, G 1,935) against 4,500 in bands A to C, so the switching stock is drawn from the poorer-performing end of the register. The most common prior main fuels among switchers are electricity (12,072), mains gas (8,693) and oil (7,024).

Scotland, which enters the diffusion census only, shows the same acceleration: heat-pump certificates rise from 1,204 in 2016 to 11,202 in 2025 within a register of 1,500,351 certificates, and the Scottish heat-pump stock is 55.8 per cent owner-occupied and 21.8 per cent social rented.

## 6 Discussion

### 6.1 Why the index fails, stated as a general point

The concentration index is a good instrument for a well-defined transfer received by a well-defined population from a well-defined register. None of those three conditions holds here, and the diagnosis generalises beyond heat pumps.

The population is not identified. The numerator mixes at least four funding routes, visible in the transaction-type field and in the tenure split, and the aggregate index is a weighted average of components whose signs disagree by a quarter of an index point (Table 4). Owen et al. [12] reached a version of this conclusion from the demand side, showing that uptake of domestic energy incentives is clustered geodemographically rather than ordered along a deprivation rank; the supply-side counterpart shown here is that a single rank index computed over a mixture of programmes summarises nothing that corresponds to any one of them.

The register is not neutral. The numerator is an act of documentation and the denominator is a stock of dwellings, and the mapping between them varies systematically with deprivation. This paper measures that mapping directly rather than assuming it away: lodgement propensity per household has C = -0.0884 and EPC-covered stock per household has C = -0.0455, both estimated with very high precision on millions of events. The consequence is that the sign of the observability bias is known. It runs pro-deprived, and it therefore biases a household-denominated index of any EPC-detected event towards the deprived end. Applied to this paper's own headline, that means the true index for the underlying event is more pro-affluent than +0.0173, not less. Applied more widely, it is a warning to every EPC-based small-area study, including the wood-burner mapping of Horsfall et al. [8], whose Census-based correction assumes missingness is uncorrelated with the outcome within LSOA and housing type. That assumption is testable in the direction shown here, and it should be tested rather than stated.

The ranking variable is not the treatment-relevant one. Heat-pump installation is governed first by whether a dwelling is on the gas grid and second by its form, and both are spatially organised. Once those are conditioned on, a value gradient of +0.1596 becomes +0.0318 on the least favourable five-covariate cut and +0.0157 or +0.0105 on the two-covariate cuts (Table 7), and a deprivation index of +0.0173 becomes -0.0190. The between-group term is not noise to be adjusted away; it is the whole of the positive aggregate, and it exists because rural England is both less deprived and vastly more likely to adopt. Arvanitopoulos et al. [10] documented the rural and off-gas correlates qualitatively; the contribution here is to show that removing them from a distributional index removes the index.

Taken together, these three failures mean that the concentration index of heat-pump adoption is not identified as a subsidy-incidence statistic. It is identified as a description of where the adoptions that get certificated happen to be, which is a much weaker object, and one that should not be quoted in an equity annexe.

### 6.2 What the null does and does not say

The headline null should be read exactly as follows. Over 69,259 English adoptions and 24,845,794 households, no deprivation gradient in observed BUS-era retrofit heat-pump adoption is detectable, and any true gradient with absolute concentration index of 0.0255 or more would have been detected with 80 per cent probability. Gradients below that threshold are not excluded. That is a bounded absence of signal, not an established absence of a phenomenon.

Two features make this bound worth having. The first is the internal benchmark: on the identical frame, with the identical estimator, ECO assessments reach -0.2484 and all lodgements reach -0.0884, so the design demonstrably resolves gradients of the relevant kind when they exist. The second is that the null replicates an established finding from a different country and a different data type. Davis [5] found essentially no income gradient in United States heat-pump adoption on nationally representative household data, and Borenstein and Davis [6, 7] found heat-pump tax credits markedly less concentrated at the top than photovoltaic or vehicle credits on administrative tax records. That a very differently constructed English area-level measurement lands in the same place is a modest confirmation, and it is offered as such.

What the null does not license is any statement that the scheme is distributionally neutral, and the arguments in Section 6.1 are the reason. Behind the zero sit an owner-occupied component of +0.1235, a social rented component of -0.1243, a within-rural component of -0.1778, a between component of +0.1489, and an observability bias of known pro-deprived sign. A number that is the sum of those is not a summary of them.

### 6.3 Reconciliation with the existing distributional statements

The distributional picture in the public domain is pro-affluent in sign: 45 per cent of installations in the richest LSOA tertile against 19 per cent in the poorest [3]; 57 per cent of surveyed BUS property owners above £52,000 of household income against a £32,300 national median [2]; take-up highest around the middle of the price and wage distribution at constituency level [4]. Nothing measured here contradicts any of them, and the paper should not be read as a rebuttal.

Three reconciliations do the work. First, era. The measurement here is confined to the BUS window, where the index is +0.0173; on the same frame the RHI era gives +0.0746 and the pre-RHI period +0.1078. The convergence towards the poorer end that [3] observes after 2022, and attributes to ECO, is exactly what the era series shows when it is measured with an index and an interval rather than a share. Second, denominator. Shares of installations are not rates per household, and the three-denominator result in Table 3 shows how much of the apparent gradient is denominator choice. Third, unit of observation. The 57 per cent income figure in [2] is a household-level survey statistic about the subset that applied for a voucher and answered a questionnaire, whereas the index here is an area-level statistic over every certificated adoption regardless of funding route, of which owner-occupied voucher applicants are under half. Both can be true. Once the eras, denominators and units are separated, the sources agree more than they disagree, and this paper's contribution is not a different sign but a demonstration that the sign is not the identified quantity.

### 6.4 Policy implications, stated cautiously

Three implications follow, and only three.

First, on appraisal. The 2026-2030 business case extends the scheme with £1.547bn and contains no distributional appraisal, resting on the public-good argument [1]. That argument is defensible on its own terms for an externality-reduction outcome. What it should not be allowed to imply is that no distributional evidence exists, since the department's own commissioned evaluation publishes recipient incomes [2] and neither interim evaluation report contains any small-area or deprivation analysis [2, 15]. The gap is not evidence; it is the connection between the evidence that exists and the appraisal that ignores it.

Second, on what to monitor. If an equity statistic for the scheme is wanted, an adoption concentration index is the wrong one, for the reasons in Section 6.1. A defensible monitoring statistic would be computed on the voucher population rather than on certificated adoption, would be denominated on an explicit and stated eligible stock rather than on all households, and would be stratified by tenure and by gas-grid status before aggregation rather than after. None of those requires new data collection beyond linking the voucher record to the property register, which the department can do and no external analyst can.

Third, on the physical constraint. The single largest fact in the data is not distributional at all: adoption is 17.7 times higher in the least gas-connected quintile than in the most, 6.0 times higher in rural than urban England, and 32.8 times higher in rural low-gas areas than in urban high-gas ones. Two area covariates explain 43 per cent of the deviance in adoption counts. Any programme design that wants adoption to reach the on-gas urban majority is working against a gradient far steeper than any distributional gradient measured in this paper, and the effectiveness-versus-access trade-off framed by Arvanitopoulos et al. [10] is the right frame for that problem.

### 6.5 Limitations

The limitations are structural rather than incidental, and several have already carried the argument.

The numerator is not the BUS population. It is every heat-pump lodgement in the BUS window, including ECO, legacy RHI, social landlord retrofit and unsubsidised installation, and it excludes BUS installations that never triggered a relodgement. Section 5.5 bounds both errors. No open property-level record of BUS vouchers exists, so no analysis outside the department can do better; the tenure and transaction-type splits are the closest available proxy.

The design supports no causal claim about what the subsidy caused, and none is made.

Deprivation coverage is England only, because IMD 2019 is an English index and the fuel poverty household table is England only. Wales enters counts and coverage validation but not the indices; Scotland enters the diffusion census only, and without SIMD ranks on disk there is no Scottish deprivation arm.

Property value is an LSOA median of 2019 to 2026 arms-length sales, not the transacted value of the adopting dwelling. The value arm is therefore an area-level approximation throughout, and the Kakwani-style figure derived from it is reported for completeness only.

Neither gas measure is a gas-grid connection record. Main fuel says what a dwelling burns, and the certificate flag is missing on 57.2 per cent of all heat-pump certificates across the full period and on 57.7 per cent of those inside the BUS window, the two figures being close because the missingness is a new-dwelling artefact rather than a period effect; within the BUS-window retrofit population that the paper actually measures the flag is missing on 7.9 per cent. Both measures are built over all certificates rather than heat-pump certificates, they agree at r = 0.9684, and both are carried through the standardisation. The Xoserve off-gas postcode list would give a direct connection measure and is an open download that has not been taken; that is the obvious next improvement and it would strengthen or falsify Section 5.3 directly.

Thin cells are not interpreted. In the rural-by-gas decomposition the rural high-gas cells are small, 559 adoptions in rural quintile 4 and 169 in rural quintile 5, with minimum detectable effects of 0.109 and 0.159, so nothing is inferred from them. Every other cell reported carries at least 1,221 adoptions.

Coverage validation grain is a recorded scope limit: the scheme publishes no local authority by month table, so validation runs on the local authority cumulative table, the local authority by financial year table and the national monthly series, and not on a finer grain.

Two limitations of the inference machinery itself are recorded rather than buried. First, the bootstrap is Monte Carlo at B = 1,000, and Section 5.1 shows that at that size the 2.5th percentile of the value index moves by up to 0.004 between seeds. Two runs of the same estimator on essentially the same data therefore produced +0.1408 to +0.1782 and +0.1377 to +0.1781; the wider is quoted throughout, and a B = 20,000 run converges to +0.1396 to +0.1778. Any interval in this paper should be read as carrying that much Monte Carlo error on top of its sampling error. Second, the standardised intervals in Table 7 are conditional on a Poisson model fitted once on the full sample and so propagate no coefficient uncertainty. Table 7b shows that refitting the model inside every replicate narrows them rather than widening them, so the reported intervals are the conservative ones, but they are not the intervals a fully propagated design would give.

## 7 Conclusion

The household-weighted deprivation concentration index of BUS-era retrofit heat-pump adoption in England is +0.0173, with a 95 per cent bootstrap interval of -0.0005 to +0.0357 and a standard error of 0.0091, on 69,259 adoptions across 32,844 LSOAs and 24,845,794 households. The design would have detected a true index of 0.0255 or larger with 80 per cent probability, but the achieved 90 per cent interval reaches +0.0329, so the smallest equivalence bound these data support is 0.0329: gradients above that magnitude are ruled out and smaller ones are not. Measured against property value instead, the same adoptions give +0.1596 at that specification. That gradient is dwelling size rather than wealth: ranking the identical adoptions on price per square metre gives -0.0051 (-0.0258 to +0.0127), and mean floor area alone removes 84.3 per cent of the value index. Adoption is concentrated in larger property while being roughly flat across deprivation deciles.

Resolving that tension destroys both numbers. Indirect standardisation on two area covariates that describe the gas grid and rurality, and that explain 43 per cent of the Poisson deviance in adoption counts, removes between 80 and 93 per cent of the value index, leaving it indistinguishable from zero on gas prevalence and rurality alone. The deprivation null is not flatness but cancellation: owner-occupied +0.1235 against social rented -0.1243, pro-deprived within both rural and urban England with the entire positive aggregate coming from the between-group term, and, across the 180 specifications enumerated from the pipeline's own code, a range of -0.0683 (households, switcher-only numerator, five-covariate standardisation, property-level reweighting) to +0.1531 (lodgement denominator, no-prior-certificate numerator, no standardisation, no reweighting), a span over which the sign itself changes. And the numerator is a certificate lodgement rather than an installation, on a register whose lodgement propensity is itself pro-deprived at C = -0.0884, with a false-positive floor of 24.0 per cent and a false-negative channel of at least comparable size.

The conclusion is therefore a measurement conclusion rather than a policy verdict. A concentration index of heat-pump adoption is not identified as a statistic about who receives heat-pump subsidy, and this paper is the quantitative demonstration of that on the census. The null is real, it is well powered, and it should be reported; but its main use is to show how little a well-powered index of the wrong quantity can tell anyone. On the same frame, with the same estimator, an obligation-funded scheme designed to target deprivation reaches -0.2484. That is what a distributional gradient looks like when the population, the register and the ranking variable line up. For the flat grant, they do not.

## References

[1] Department for Energy Security and Net Zero, 'Boiler Upgrade Scheme 2026-2030: Summary Business Case', DESNZ, 2026.

[2] Department for Energy Security and Net Zero, 'Evaluation of the Boiler Upgrade Scheme: 2024 Interim Report', DESNZ Research Paper Number 2024/020, prepared by ICF with Eunomia, UCL and BMG Research, July 2024, published January 2025.

[3] Z. Leather and J. Marshall, 'Turning up the heat: making the home heating transition work for low-income households', Resolution Foundation briefing, April 2025.

[4] L. Orso and A. Sissons, 'One year in, what effect has the Boiler Upgrade Scheme had?', Nesta, 2023. (Byline verified on the page; no explicit publication date printed, exact date unverified.)

[5] L. W. Davis, 'The economic determinants of heat pump adoption', Environmental and Energy Policy and the Economy 5 (2024) 162-199. DOI 10.1086/727881.

[6] S. Borenstein and L. W. Davis, 'The distributional effects of US tax credits for heat pumps, solar panels, and electric vehicles', National Tax Journal 78(1) (2025) 263-288. DOI 10.1086/733564. Earlier as NBER Working Paper 32688, 2024.

[7] S. Borenstein and L. W. Davis, 'The distributional effects of US clean energy tax credits', Tax Policy and the Economy 30 (2016) 191-234. DOI 10.1086/685597.

[8] L. Horsfall, C. Kennedy, N. Shelton, J. Taylor, J. R. Hurst, M. Loxham, A. Dennett and P. Hardelid, 'High-resolution mapping of residential wood burning heat sources using Energy Performance Certificates: a case study of England and Wales', Environment International 201 (2025) 109537. DOI 10.1016/j.envint.2025.109537.

[9] C. Williamson, 'Using Energy Performance Certificates to predict heat pump uptake', Nesta project update, in collaboration with the Energy Saving Trust, 29 March 2022.

[10] T. Arvanitopoulos, C. Wilson and C. Morton, 'Decarbonising residential heating: local conditions and spatial spillovers driving heat pump uptake', Energy Policy 206 (2025) 114787. DOI 10.1016/j.enpol.2025.114787.

[11] F. Stewart, 'All for sun, sun for all: can community energy help to overcome socioeconomic inequalities in low-carbon technology subsidies?', Energy Policy 157 (2021) 112512. DOI 10.1016/j.enpol.2021.112512.

[12] A. Owen, L. Middlemiss, D. Brown, M. Davis, S. Hall, R. Bookbinder, M. C. Brisbois, I. Cairns, M. Hannon and G. Mininni, 'Who applies for energy grants?', Energy Research & Social Science 101 (2023) 103123. DOI 10.1016/j.erss.2023.103123.

[13] P. Bridgen and C. Robinson, 'A decade of fuel poverty in England: a spatio-temporal analysis of needs-based targeting of domestic energy efficiency obligations', Energy Research & Social Science 101 (2023) 103139. DOI 10.1016/j.erss.2023.103139.

[14] Y. Zhou, C. Essayeh, S. Darby and T. Morstyn, 'Evaluating the social benefits and network costs of heat pumps as an energy crisis intervention', iScience 27(2) (2024) 108854. DOI 10.1016/j.isci.2024.108854.

[15] Department for Energy Security and Net Zero, 'Evaluation of the Boiler Upgrade Scheme: 2025 Interim Report', RAF052/2223, DESNZ, 2026.

[16] M. Shepheard, 'Four years of the Boiler Upgrade Scheme in four charts', Nesta, 30 April 2026.

[17] N. C. Kakwani, 'Measurement of tax progressivity: an international comparison', The Economic Journal 87(345) (1977) 71-80.

[18] A. Wagstaff, E. van Doorslaer and N. Watanabe, 'On decomposing the causes of health sector inequalities with an application to malnutrition inequalities in Vietnam', Journal of Econometrics 112(1) (2003) 207-223.

[19] O. O'Donnell, E. van Doorslaer, A. Wagstaff and M. Lindelow, Analyzing Health Equity Using Household Survey Data: A Guide to Techniques and Their Implementation, World Bank, Washington DC, 2008.

## Appendix A. Supporting tables

Table A1. Rural-by-gas strata, deprivation index within each cell, BUS window, England. Cells with fewer than 30 adoptions or fewer than 50 LSOAs are not computed. The two rural high-gas cells are reported for completeness and are not interpreted, their minimum detectable effects being 0.109 and 0.159.

| stratum | LSOAs | adoptions | per 1,000 | C_IMD | 95% CI | MDE (80%) |
|---|---:|---:|---:|---:|---|---:|
| rural, gas q1 | 2,757 | 34,088 | 15.966 | -0.1145 | -0.1392 to -0.0915 | 0.0368 |
| rural, gas q2 | 1,176 | 3,318 | 3.508 | +0.0693 | -0.0015 to +0.1485 | 0.1123 |
| rural, gas q3 | 787 | 1,221 | 1.898 | +0.0460 | -0.0108 to +0.1046 | 0.0824 |
| rural, gas q4 | 609 | 559 | 1.177 | +0.1108 | +0.0384 to +0.1844 | 0.1092 |
| rural, gas q5 | 350 | 169 | 0.604 | +0.0651 | -0.0507 to +0.1689 | 0.1593 |
| urban, gas q1 | 3,248 | 9,172 | 3.236 | -0.0027 | -0.0704 to +0.0625 | 0.0969 |
| urban, gas q2 | 5,099 | 8,273 | 2.056 | -0.0847 | -0.1363 to -0.0249 | 0.0809 |
| urban, gas q3 | 5,795 | 5,772 | 1.334 | -0.0301 | -0.0816 to +0.0181 | 0.0735 |
| urban, gas q4 | 6,260 | 4,405 | 0.980 | -0.0862 | -0.1250 to -0.0450 | 0.0561 |
| urban, gas q5 | 6,763 | 2,282 | 0.487 | -0.0109 | -0.0436 to +0.0257 | 0.0478 |

Table A2. Share of observed switchers previously heated by mains gas, by IMD decile, England. The table covers all 31,165 English observed switchers. The prior main fuel is readable on 31,047 of them; the 118 without a readable prior fuel are retained in the denominator and cannot be on mains gas, so the fourth column is the share quoted in Section 5.3 and the fifth is the same numerator over the readable subset only. The two differ by at most 0.4 percentage points in any decile.

| IMD decile | switchers | of which readable prior fuel | previously on mains gas | share of switchers | share of readable |
|---|---:|---:|---:|---:|---:|
| 1 (most deprived) | 2,509 | 2,505 | 1,637 | 65.25% | 65.35% |
| 2 | 2,553 | 2,529 | 1,004 | 39.33% | 39.70% |
| 3 | 2,721 | 2,701 | 760 | 27.93% | 28.14% |
| 4 | 3,652 | 3,628 | 667 | 18.26% | 18.38% |
| 5 | 4,120 | 4,107 | 594 | 14.42% | 14.46% |
| 6 | 4,608 | 4,599 | 695 | 15.08% | 15.11% |
| 7 | 3,801 | 3,793 | 717 | 18.86% | 18.90% |
| 8 | 3,158 | 3,151 | 903 | 28.59% | 28.66% |
| 9 | 2,235 | 2,227 | 838 | 37.49% | 37.63% |
| 10 (least deprived) | 1,808 | 1,807 | 1,123 | 62.11% | 62.15% |
| all | 31,165 | 31,047 | 8,938 | 28.68% | 28.79% |

Table A3. Rural and urban strata for both ranking variables, BUS window, England. The value arm runs on one fewer urban LSOA (27,164) because one urban area, E01000422, records no arms-length price transaction at all over 2019 to 2026 and so has no median; it holds 547 households and zero adoptions, so adoption counts are unaffected.

| stratum | LSOAs | adoptions | per 1,000 | C_IMD | 95% CI | C_value | 95% CI |
|---|---:|---:|---:|---:|---|---:|---|
| rural | 5,679 | 39,355 | 8.788 | -0.1778 | -0.2017 to -0.1537 | +0.1204 | +0.0971 to +0.1456 |
| urban | 27,165 | 29,904 | 1.468 | -0.0708 | -0.0981 to -0.0445 | +0.0279 | +0.0001 to +0.0565 |
| within component | . | . | . | -0.1316 | . | +0.0805 | . |
| between residual | . | . | . | +0.1489 | . | +0.0791 | . |

Table A4. Transaction types recorded on BUS-window retrofit heat-pump lodgements, England and Wales, deduplicated to properties. The table lists the twelve largest recorded categories; smaller residual categories are omitted, so the column does not sum to 75,393.

| transaction type | properties |
|---|---:|
| marketed sale | 22,931 |
| rental | 21,478 |
| none of the above | 13,433 |
| eco assessment | 6,592 |
| stock condition survey | 3,323 |
| rhi application | 1,826 |
| re-mortgaging | 1,677 |
| non-marketed sale | 1,612 |
| grant scheme | 1,355 |
| assessment for green deal | 489 |
| following green deal | 285 |
| missing | 151 |
