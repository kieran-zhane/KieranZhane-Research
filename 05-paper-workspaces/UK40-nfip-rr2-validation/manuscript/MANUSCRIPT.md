# Repricing the Flood: A Claims-Side Backtest of Risk Rating 2.0 and the Limits of Validating a Modelled-Risk Price
Target journal: Journal of Financial Stability (ladder: Journal of Banking and Finance, Climate Policy)
Manuscript type: Full-length research article
Status: Draft for submission. Every reported figure is produced by a deterministic seeded pipeline on open OpenFEMA registers and is frozen in the project results file.

Kieran Zhane
Independent Author
kieranzhane@gmail.com

## Abstract

Between October 2021 and April 2022 the United States Federal Emergency Management Agency replaced the National Flood Insurance Program's fifty-year-old zone-based tariff with Risk Rating 2.0, repricing about 4.7 million policies onto modelled property-level risk. The catastrophe models behind the reform have been validated against historical claims in aggregate, and the fitted rating models were reviewed in sample before deployment; the deployed price has never been scored out of sample for cross-sectional discrimination against realised losses. We run that test on the phase-in overlap, in which Risk Rating 2.0 and legacy policies coexisted on the same books in the same loss year, using open OpenFEMA registers for six states, 4,354,686 contracts and 52,986 regime-attributed 2022-loss claims. The statistic, named before any attack, is the difference in exposure-weighted, cell-level, claim-class area under the curve between the two schedules. It is +0.016, with a tract-cluster bootstrap interval of -0.007 to +0.039 against a minimum detectable difference of 0.033: the two prices are not statistically distinguishable in discrimination. Two pre-specified attacks then overturn the sign. The difference is negative in all six sampled states, so the pooled positive is a cross-state aggregation artefact, and removing named events reverses it to -0.013 (-0.060 to +0.040). Both prices rank one event: Hurricane Ian is 93 per cent of Risk Rating 2.0 claims in the window, and without it both areas under the curve fall from about 0.80 to about 0.64. Aggregate calibration and cross-sectional discrimination come apart, so passing the validation the field currently runs does not establish that a price ranks risk.

## 1 Introduction

Between October 2021 and April 2022 the Federal Emergency Management Agency replaced the pricing engine of the National Flood Insurance Program. Since the 1970s the programme had priced flood risk on a zone-based tariff keyed to a small number of Flood Insurance Rate Map categories, elevation and a handful of structural fields. Risk Rating 2.0, phased in for new business from 1 October 2021 and for renewals from 1 April 2022, replaced that tariff with a property-level schedule built on vendor catastrophe models of pluvial, fluvial, surge and rainfall hazard, on distance to water and on structural attributes, and moved approximately 4.7 million policies onto modelled individual risk [1]. It is the largest actuarial climate-risk repricing executed by any public institution. Its rationale, set against the affordability constraints that had accumulated under the statutory reforms of the previous decade [2, 3], was that the legacy zones mispriced inland, pluvial and outside-Special-Flood-Hazard-Area exposure, and that a modelled property-level price would rank risk more accurately.

The empirical literature that followed the reform studies its consequences and treats the new price as the moving part. Mulder and Kousky document the initial incidence, showing that more than two-thirds of policyholders pay more, that increases are largest where FEMA's own maps class risk as low, and that the in-floodplain and out-of-floodplain premium gap is narrowing [4]. Ortega and Petkov build a policy-level longitudinal panel covering the universe of NFIP policies from 2019 to 2023 and estimate the reform's effect on demand, with heterogeneity by income and floodplain status [5]. Gourevitch, Snyder and Kousky estimate uptake declines of up to 39 per cent for new policies and 13 per cent for existing ones, concentrated in lower-income areas [6]. A companion literature treats insurance prices as shocks to household balance sheets: Keys and Mulder infer more than 74 million homeowners insurance premiums from mortgage escrow payments and document a doubling of disaster-risk pass-through and its capitalisation into house values [7], and Ge, Johnson and Tzur-Ilan show that premium increases raise mortgage delinquency and prepayment through relocation [8]. Each of these designs requires, explicitly or implicitly, that the price carries risk information. None tests whether it does.

A separate literature does confront models with claims, but its object is the input rather than the price. Dusseau, Zobel and Schwalm validate seven catastrophe flood models, including the three that FEMA uses to price Risk Rating 2.0, against the NFIP claims database for 1978 to 2024, and find the three pricing models within 4 per cent of historical NFIP losses on burn rate at national and state level [9]. Wing, Pinter, Bates and Kousky use more than two million NFIP claims to test depth-damage functions empirically and show that observed losses are not monotonic in water depth [10]. FEMA's own methodology appendix records an independent actuarial review that compared average actual against predicted burn rates by state and by predictor variable before deployment [1]. Oversight bodies have separately assessed the reform's actuarial soundness, affordability and debt implications through document review and interview, concluding that the methodology substantially improves ratemaking, but running no predictive test against realised claims [11, 3]. The prior question, whether the deployed price ranks realised losses better in the cross-section than the price it replaced, has not been asked.

It has a design internal to the reform. During the phase-in, legacy-rated and Risk Rating 2.0-rated policies coexisted in the same places and the same loss years, because renewals converted on a staggered schedule and legacy renewals were permitted through 31 March 2023. In the 2022 effective cohort 3,202,968 policies carry the new price against 655,106 on the old one, and the in-force overlap during calendar 2022 is larger still because the 2021 legacy cohort remained on risk. Five loss years have accrued on the open OpenFEMA claims register, including Hurricanes Ian (2022), Idalia (2023), Helene and Milton (2024). The overlap and the accrued claims together permit a head-to-head scoring contest: used as a risk score, does the Risk Rating 2.0 premium rank realised claim incidence better than the legacy premium, within fine geography and evaluated on the claim class?

This paper runs that contest on the open registers and reports an honest null. On the pooled six-state overlap panel the difference in claim-class discrimination between the two schedules is +0.016 in area under the curve, with a tract-cluster bootstrap interval running from -0.007 to +0.039 and a minimum detectable difference of 0.033 at 80 per cent power. The interval includes zero, and the two figures are not statistically distinguishable. The design can see a discrimination gain the size of the minimum detectable difference and there is none. Both pre-specified attacks then remove even the sign. The first, selection into rating regime, leaves the statistic unmoved, because the two books are near-identical on the observables the selection story names. The second, event concentration, reverses it: leaving all named events out gives -0.013, and it is that least-favourable cut that the abstract carries. Separately, the pooled positive is not a within-geography phenomenon at all. It is negative in every one of the six sampled states, so it is a Simpson-type artefact of pooling regimes across states with different score distributions and base rates.

The mechanism behind the reversal is sharp and it generalises. Hurricane Ian accounts for 92.97 per cent of the Risk Rating 2.0 claims in the window and 97.89 per cent of the paid loss. Remove it and both regime areas under the curve collapse together, from 0.805 and 0.788 to 0.650 and 0.639. What both prices rank is one coastal surge event, because coastal flood zone is the dominant loading in either tariff. On the attritional and pluvial layer that Risk Rating 2.0 was expressly built to price, neither schedule discriminates: across the four loss years of the calibration leg the attritional area under the curve runs from 0.538 to 0.639, and the attritional loss ratio is flat across premium quintiles, with a top-to-bottom tilt of 0.92 in 2023 and 0.24 in 2025. That event concentration is a documented property of NFIP losses is not our claim; Nayak and co-authors establish it independently, both as catastrophic hyperclustering that dominates claim volumes [12] and as the observation that a large share of United States flood losses arises from frequent low-return-period precipitation [13]. Our contribution is to make event concentration a property of the validation problem rather than of the loss distribution: a reform priced on modelled risk cannot yet be validated against realised losses precisely because realised losses are event-concentrated, and the size of that limit is measurable.

We state at the outset what this result is and is not. It is a measurement and validation result. Regime status in this data is selected, not assigned: which policies carry the new price at loss time is a function of the renewal calendar, so nothing here is a causal claim about the repricing. Nor is it a claim that Risk Rating 2.0 is miscalibrated in aggregate, which would contradict the evidence in [9]; the point is the opposite and more useful, that aggregate calibration and cross-sectional discrimination come apart, so a price schedule can sit within 4 per cent of historical losses in the aggregate and still fail to out-rank a fifty-year-old zone tariff in the cross-section. Passing the validation the field currently runs does not establish that the price ranks risk.

Four contributions follow. The first is the design: the phase-in overlap used as a two-regime scoring contest rather than as a treatment, which to our knowledge is new, and the first out-of-sample cross-sectional discrimination metric reported for a deployed NFIP premium schedule against realised claims. The second is the epistemic limit, quantified: with event concentration at 93 per cent, one deep loss year of overlap supports a minimum detectable difference of 0.033 in area under the curve, and the sign of the answer depends on whether a single hurricane is in the window. The third is a methodological warning about pooled discrimination metrics in cross-state insurance validation, since the pooled positive here is negative in all six constituent states. The fourth is a measurement-validity warning for the policy-level designs that use the OpenFEMA regime marker as treatment timing: Risk Rating 2.0-coded policies claim at 48 times the legacy frequency in this window, overwhelmingly because the coastal high-risk book renewed first. The evidence is assembled entirely from public-domain registers downloaded without registration, so every number can be recomputed.

## 2 Related work and position

### 2.1 The reform and the presumption attached to it

Risk Rating 2.0 prices each property from modelled hazard rather than from its map zone. FEMA's methodology appendix documents the rating variables, the generalised linear models fitted to them and the vendor catastrophe models that supply the hazard [1]; the Congressional Research Service summarises the structure, the phase-in and the statutory rate-increase caps for a legislative audience [3]. The Government Accountability Office assessed the methodology and concluded that it substantially improves ratemaking by aligning premiums with the flood risk of individual properties [11]. That conclusion is a process and design judgement reached through document review and interview, and the report runs no predictive-accuracy test against realised claims. It is nonetheless the authoritative statement of the presumption this paper tests, and it is cited here as such rather than as a rival validation.

### 2.2 The reform as a treatment

The economics literature on Risk Rating 2.0 studies its consequences. Mulder and Kousky characterise the initial incidence and argue that FEMA's maps, left unchanged, blunt the adaptation benefit of the new prices [4]. Ortega and Petkov estimate demand effects on a policy-level panel of the universe of NFIP policies from 2019 to 2023 [5]. Gourevitch, Snyder and Kousky estimate uptake effects with a difference-in-differences design on individual policy transactions from 2009 to 2024, stratifying zip codes by expected premium increase [6]. Wagner estimates flood insurance demand and cost elasticities from house-level premium variation created by earlier congressional reforms, and finds that homeowners select on observable adaptation differences rather than on private information about risk [14]; Bradt, Kousky and Wing test adverse selection in voluntary purchase by combining NFIP policy and claims records with modelled flood risk [15]. Keys and Mulder [7] and Ge, Johnson and Tzur-Ilan [8] work one step further out, on homeowners insurance premiums inferred from escrow and from policy data, and trace pass-through into house values, mortgage delinquency and relocation.

These are determinants-and-effects designs. They characterise what the price does. For identification they require that the price, or the change in it, carries risk information that agents respond to, and the press framing around this literature asserts improved risk signals directly. That requirement is the object of the present paper, and none of these designs tests it. We do not estimate an effect of the price; we score it.

### 2.3 What has already been validated against claims, and how

Three prior validations must be distinguished carefully, because together they bound what can honestly be claimed as new.

First, the vendor models. Dusseau, Zobel and Schwalm validate seven catastrophe flood models, including the three FEMA uses to price Risk Rating 2.0, against the NFIP claims database for 1978 to 2024 together with 2022 policy exposure and FEMA reinsurance data, using burn rate, that is average annual loss per 1,000 dollars of coverage, at national, state and Florida zip-code level. The three NFIP-pricing models come within 4 per cent of historical NFIP losses [9]. This is the closest thing that exists to a claims-side validation of Risk Rating 2.0, and it is close. The object, however, is the vendor model input rather than the deployed premium schedule; the metric is aggregate loss magnitude rather than cross-sectional discrimination; there is no head-to-head against the legacy tariff and no event-concentration analysis. Our result is best read as the discrimination-side complement to theirs, and the juxtaposition is the paper's sharpest claim.

Second, the damage functions. Wing, Pinter, Bates and Kousky test depth-damage functions on more than two million NFIP claims and show that observed losses are not monotonic in water depth and are better fitted by a beta function [10]. Same register, same habit of confronting a model with claims, but the validated object is a component inside the hazard model, not a deployed regulatory price, and there is no regime comparison.

Third, and most constraining, FEMA's own pre-deployment review. The methodology appendix records that the Risk Rating 2.0 generalised linear models were reviewed with residual plots by state, comparing average actual against predicted burn rate across predictor variables, to check that estimated burn rates tracked actual burn rates and that no important variable was omitted; the independent actuarial review was finalised on 25 March 2021 [1]. That is a genuine validation against historical claims. It is in sample on the fitting data, it precedes deployment, it has no legacy comparator, and it reports fit rather than out-of-sample discrimination. Any unqualified claim of a first claims-side validation of Risk Rating 2.0 is exposed to a referee who knows this document, and we do not make one.

### 2.4 Event concentration in NFIP losses

The mechanism behind our reversal is already established descriptively. Nayak, Zhang, Gentine and Lall diagnose NFIP insolvency triggers with unsupervised learning on the claims register and identify catastrophic hyperclustering, large events driven by a common hydrometeorological driver, as dominating claim volumes alongside a separate chronic recurrent-claims regime [12]. Nayak, Gentine and Lall show that a large share of United States flood financial losses arises from frequent low-return-period precipitation rather than rare extremes [13], which is the natural prior for why the attritional layer matters and why a price that ranks only surge is an incomplete price. We cite both and claim neither observation. What we add is the consequence for validation design: if realised losses are event-concentrated to this degree, then a short-window backtest of any modelled-risk price is measuring the ranking of one event, and its sign is not robust to the window. That converts a solvency diagnosis into a stated epistemic limit with a number attached.

### 2.5 Ratemaking, territories and the actuarial venues

The programme's standing rule requires a novelty sweep of the actuarial venues, where a FEMA-adjacent validation could plausibly appear first. Boudreault and Ojeda construct and evaluate ratemaking territories for flood insurance and the adverse selection they induce [16]; Boudreault, Grenier, Pigeon, Potvin and Turcotte price flood insurance with a hierarchical physics-based model [17]. Both are methodological cousins of the cell-level estimand used here, and both design a price rather than score a deployed public tariff against realised claims. Zhang, Lin and Kunreuther analyse the benefits of and strategies for updating NFIP premium rates under climate change [18], which is the forward-looking counterpart to the backward-looking test run here. Gourevitch and co-authors quantify the gap between modelled and priced climate risk in United States housing markets and the overvaluation it implies [19]. A sweep of the North American Actuarial Journal, Variance, ASTIN Bulletin and Insurance: Mathematics and Economics conducted to July 2026 located no claims-side validation of Risk Rating 2.0.

### 2.6 The delta, stated narrowly

What remains unoccupied is specific, and we state it with its qualifiers rather than in the broadest form available. No prior public study confronts the deployed NFIP premium schedule, used as a risk score, with realised claims out of sample. No prior study exploits the phase-in overlap, in which the two regimes coexist on the same books in the same loss year, as a scoring contest rather than as a source of treatment variation. No prior study reports a discrimination metric, claim-class area under the curve or an equivalent, for any NFIP premium against realised claims. And no prior study makes the renewal-timing selection point about the OpenFEMA regime marker.

The delta against each neighbour is therefore: against [9], the object is the deployed price rather than the vendor model input, the metric is cross-sectional discrimination rather than aggregate burn rate, and there is a legacy comparator; against [1], the test is out of sample, post-deployment, and comparative; against [10], the object is a regulatory price rather than a damage function; against [4, 5, 6], the reform is a scoring contest rather than a treatment; against [12, 13], event concentration is treated as a property of the validation problem rather than of the loss distribution; against [11, 3], the metric is realised-claim discrimination rather than process, incidence or affordability. The space is active, and two of the three closest neighbours appeared in 2025 and 2026 in the same journal, so the position stated here is a snapshot as of July 2026 rather than a permanent claim to open ground.

## 3 Data

### 3.1 Provenance and licence

The analysis uses the open OpenFEMA registers of the National Flood Insurance Program. Two datasets carry the panel: NFIP Redacted Policies version 3 and NFIP Redacted Claims version 3, the live successors of the version 2 datasets used at the identification gate, which are frozen as of 1 June 2026 and scheduled for removal by 15 October 2026. Two version 1 metadata entities, OpenFemaDataSets and OpenFemaDataSetFields, supply the official data dictionary. All are United States Government works in the public domain, served over the documented programmatic endpoints under the OpenFEMA Terms and Conditions with a polite identifying request header, with no registration, no authentication and no access wall [20, 21, 22]. Dombrowski, Ratnadiwakara and Slawson provide the reference description of the redacted policies and claims registers, their fields and their known limitations, and their account of the redaction regime is the one adopted here [23]. Table 1 records the provenance.

Table 1. Data provenance. Record counts are the live endpoint counts at retrieval; both version 3 registers were last refreshed on 21 July 2026 and carry no deprecation date.

| dataset | version | endpoint | records at retrieval | key fields used | access |
|---|---|---|---:|---|---|
| NFIP Redacted Policies | v3 | api/open/v3/NfipPolicies | 74,163,589 | rateMethod, totalInsurancePremiumOfThePolicy, censusGeoid, totalBuildingInsuranceCoverage, totalContentsInsuranceCoverage, policyEffectiveDate, policyTerminationDate, cancellationDateOfFloodPolicy, ratedFloodZone, originalConstructionDate, propertyState | open, no registration |
| NFIP Redacted Claims | v3 | api/open/v3/NfipClaims | 2,724,014 | rateMethod, censusGeoid, dateOfLoss, yearOfLoss, floodEvent, amountPaidOnBuildingClaim, amountPaidOnContentsClaim, ratedFloodZone, state | open, no registration |
| OpenFEMA metadata | v1 | api/open/v1/OpenFemaDataSets, OpenFemaDataSetFields | data dictionary, 87 policy fields and 84 claim fields on v3 | field names, types, descriptions, rateMethod code list | open, no registration |

Raw CSV pages, monthly for policies and yearly for claims, are cached gzipped under the project data directory with a per-page sha256 digest recorded in the data manifest. The full multi-state pull is 1,061,747,324 bytes of raw payload, 115,985,168 bytes gzipped on disk, under the 2 GB project cap, and completed in 1,360 seconds across nine state-phase pulls with no shed data windows.

### 3.2 Jurisdiction, language and field mapping

The evidence base is single-jurisdiction. Both registers are United States federal administrative records published in English by a single agency under a single data dictionary, so no cross-language concordance, translation mapping or cross-register harmonisation table is required, and none is used. Puerto Rico enters as a United States jurisdiction inside the same federal register, on the same fields, and is not a separate national source. What does require an explicit mapping is the step from register field to analytical construct, since the register's field names do not correspond one-to-one with the quantities the design needs; Table 2 states that mapping.

Table 2. Mapping from register fields to analytical constructs. All constructions are deterministic and are applied identically to both regimes.

| construct | register field or fields | construction |
|---|---|---|
| rating regime | rateMethod (policies and claims) | value RE denotes Risk Rating 2.0; documented legacy codes 1 to 9 and A to W excluding I denote legacy; code I and nulls are dropped and counted |
| premium rate (the risk score) | totalInsurancePremiumOfThePolicy, totalBuildingInsuranceCoverage, totalContentsInsuranceCoverage | policy premium divided by combined building and contents coverage |
| exposure | policyEffectiveDate, policyTerminationDate, cancellationDateOfFloodPolicy | day-count of the term inside the scoring window net of cancellation, in years |
| earned premium | as above plus the premium field | premium times the fraction of the insured term falling inside the window |
| geography (cell) | censusGeoid | tract is the first 11 characters of the 12-character block-group code; block group is the full code |
| flood-zone group | ratedFloodZone | V for coastal high hazard, A for other Special Flood Hazard Area, X for X, B and C non-Special Flood Hazard Area, O otherwise or missing |
| construction era | originalConstructionDate | pre-1975, 1975 to 1999, 2000 onwards, unknown |
| realised loss | amountPaidOnBuildingClaim, amountPaidOnContentsClaim | sum of the two paid amounts |
| named event | floodEvent | a claim is named if floodEvent is non-null; attritional otherwise |

### 3.3 The regime marker pinned on version 3

The version 3 pull re-confirmed field semantics before any analysis, because the endpoints changed between the gate and the build. The rateMethod field carries the legacy code list, digits 1 to 9 and letters A to W for the manual, specific, preferred-risk, group and mapped rating families, plus a distinct value marking a policy priced by the new engine. On version 3 that marker value is the code RE, not the dictionary's literal string RatingEngine, which returns zero rows. This was established empirically: RE returns 719,119 policies in the first quarter of 2023 and 524,882 claims across all years, while RatingEngine returns none of either. The residual code I, Incomplete Data Provisional, which denotes risk-rated renewals provisionally rated when fields are unknown at renewal, is negligible at 494 policies in 2022 and 40 in 2023, and is dropped with nulls and counted. The premium field, totalInsurancePremiumOfThePolicy, is the total policy premium in whole dollars.

The version 3 national tables reproduce the gate's version 2 counts. The 2022 effective cohort holds 3,202,968 Risk Rating 2.0 policies against 655,106 legacy, an 83.0 per cent Risk Rating 2.0 share; the 2021 cohort holds 132,630 against 3,957,950, a 3.2 per cent share; and from 2023 the legacy side is effectively extinct, at 3,919 of 3,738,449 in 2023 and 13,769 of 3,702,581 in 2024. The marker first appears in October 2021 (52,302 policies effective in month) and steps again at the April 2022 renewal phase (293,515), matching the published phase-in dates. National claim counts by loss year on version 3 are 60,261 for 2022, 21,686 for 2023, 102,040 for 2024 and 13,134 for 2025, and claims-side regime attribution is 57,673 of 60,261, or 95.7 per cent Risk Rating 2.0, for 2022 losses. Named events are present and labelled: Hurricane Ian 48,824 claims, Hurricane Idalia 5,521, Hurricane Helene 58,085, Hurricane Milton 21,671, Hurricane Debby 2,436 and Hurricane Nicole 1,625.

Two known-issue checks were carried out at the same time. The residual legacy codes surviving into 2023 and later, flagged at the gate as needing semantics before use, are almost entirely code G, the Group Flood Insurance Policy, at 22,907 rows in Florida and 928 in North Carolina; they are a distinct product rather than a surviving legacy tariff, and they fall outside the overlap window by construction. Some OpenFEMA conjunctive-count and inline-count queries load-shed under congestion on the retrieval day, returning HTTP 503; the pull is therefore built entirely on plain data pages, which serve reliably, and the national tables that shed are recorded as shed and are confirmatory context only. No reported number depends on them.

### 3.4 The overlap window and the sampled states

The head-to-head window, W1, is calendar-2022 losses scored on the effective-2021 and effective-2022 book, which contains every contract on risk during 2022 given one-year terms. This is the window in which the two regimes coexist at scale: the legacy mass comes from the 2021 cohort still on risk, since terms run to their renewal dates and legacy renewals were permitted through 31 March 2023. A window sensitivity, W1x, extends the loss window to 31 March 2023 on the same book. A five-year calibration leg, loss years 2022 to 2025, is built on the core-state Risk Rating 2.0 book with the book for loss year Y taken as the cohorts effective in Y-1 and Y. The legacy comparator does not exist after 2022, so the head-to-head is confined to the 2022 window by construction, and the calibration leg is Risk Rating 2.0-only.

Six states form the analysis panel. Three are forced by the design, being the states carrying the window's dominant events: Florida (Ian, Milton), North Carolina (Helene) and South Carolina. Three are seeded extras, drawn one per rank stratum of a pinned candidate frame of flood-exposed non-core states under a fixed seed, giving Texas, Mississippi and Puerto Rico. The seeded draw is a documented substitution for a live count that would not serve: the 53-state 2022-cohort frame the original design ranked on load-shed persistently on the retrieval day, so the extras were drawn by seeded stratified sampling from a pinned candidate ranking rather than by discretionary choice. Table 3 records the pulled rows.

Table 3. Sampled states and pulled rows. Policy rows kept are rows retained after dropping the residual I code, null rateMethod and null geography. Claim rows are all pulled claim rows for the state across the head-to-head and calibration phases.

| state | role | policy rows pulled | policy rows kept | claim rows | share of claims with zero paid |
|---|---|---:|---:|---:|---:|
| Florida | core | 5,650,603 | 5,611,898 | 141,777 | 0.169 |
| North Carolina | core | 606,447 | 603,684 | 4,732 | 0.175 |
| South Carolina | core | 728,086 | 724,540 | 2,776 | 0.205 |
| Texas | seeded extra | 1,465,969 | 1,453,982 | 1,255 | 0.434 |
| Mississippi | seeded extra | 117,594 | 116,974 | 264 | 0.280 |
| Puerto Rico | seeded extra | 7,703 | 7,066 | 195 | 0.185 |

Row losses are dominated by null geography (38,465 of the 38,705 Florida drops) rather than by regime ambiguity; the I code accounts for 132 Florida rows and null rateMethod for one.

### 3.5 Panel construction and the cell-level estimand

The redacted registers carry no stable property key: the row identifier is a GUID and the geography rounds to a twelve-character block-group code [23]. The finest workable join is therefore a cell, defined as state by census tract by rating regime, exactly as pre-committed at the design stage. The tract is the first eleven characters of the block-group code, and this holds for every pulled row on both datasets.

The built W1 book is 4,354,686 contracts, of which 1,836,400 are Risk Rating 2.0 and 2,518,286 legacy, carrying 52,986 regime-attributed 2022-loss claims. A claim lands in an existing tract-by-regime cell 99.76 per cent of the time (99.77 per cent for Risk Rating 2.0, 99.48 per cent for legacy) and in an existing block-group-by-regime cell 99.69 per cent of the time. Regime is attributed on the claims side: a claim counts to the regime its own rateMethod records, which is the policy in force at loss. This is the correct in-force construction, and it is also the mechanism behind the measurement-validity finding of Section 5.6.

Cells enter the headline panel if they hold at least 20 contracts. The full panel spans 38,530 tract-by-regime cells (19,192 Risk Rating 2.0 and 19,338 legacy) carrying 50,961 and 1,896 claims; of these, 9,867 Risk Rating 2.0 cells and 10,802 legacy cells clear the 20-contract floor and carry 50,462 and 1,852 claims respectively. Two further panels are built for the attacks: a subcell panel that adds flood-zone group and construction era to the key, used as the stratification base for reweighting, and a block-group panel used as a granularity sensitivity.

### 3.6 What the identification gate established

A pre-build gate on the version 2 endpoints established, on live downloads, that the regime marker exists and separates the regimes cleanly at the published phase-in dates; that claims coverage runs through the 2024 and 2025 loss years with named events labelled; that the finest shared join is the census tract by rating and structural attributes, with tract completeness of 99.2 per cent on policy rows and 99.8 per cent on 2022 claim rows in a seeded one-state extract; that both regimes coexist at scale in the 2022 cohort; and that the premium-versus-realised-claims confrontation computes end to end in both regimes at the pre-specified granularity. The gate verdict was marginal, and it named exactly what was thin: the head-to-head is one deep loss year rather than five, and it is dominated by a single event, with Ian at 81.0 per cent of national 2022-loss claims. Both warnings are borne out below, and both are the reason the minimum detectable difference and the leave-one-event-out cut are reported in the headline rather than in an appendix.

## 4 Method

### 4.1 The statistic named before the attack

The abstract-carrying statistic was fixed in the headline script and computed before any attack was run. It is the difference in the exposure-weighted, cell-level, claim-class area under the curve of the premium rate as a risk score, between the two regimes, in the W1 overlap window, on tract-by-regime cells of at least 20 contracts:

$$ \Delta\mathrm{AUC} \;=\; \mathrm{AUC}_{\mathrm{RR2.0}} \;-\; \mathrm{AUC}_{\mathrm{legacy}} . $$

A positive value means the Risk Rating 2.0 price ranks realised 2022 claim incidence better than the legacy price it replaced. Two attacks were pre-specified alongside the statistic, before any construction defence was contemplated: selection into rating regime, and event concentration. The companion calibration statistic, also fixed in advance, is the realised loss ratio by premium-rate quintile within each regime.

### 4.2 Exposure, earned premium and the premium rate

For a contract $k$ with effective date $e_k$, termination date $t_k$ and cancellation date $c_k$, the exposure inside a scoring window $[a,b)$ is the day-count of the insured term falling inside the window, in years:

$$ x_k(a,b) \;=\; \frac{\bigl[\min(t_k, c_k, b) - \max(e_k, a)\bigr]_{+}}{365.25} , $$

where $[\cdot]_{+}$ is the positive part. Earned premium is the policy premium $P_k$ scaled by the fraction of the insured term inside the window,

$$ E_k(a,b) \;=\; P_k \cdot \frac{x_k(a,b)}{\tau_k}, \qquad \tau_k \;=\; \frac{\min(t_k,c_k) - e_k}{365.25} . $$

The risk score is the premium rate, that is premium per dollar of coverage at risk. For contract $k$ with combined building and contents coverage $C_k$,

$$ r_k \;=\; \frac{P_k}{C_k} , $$

and the cell score is the exposure-weighted mean of the contract rates in the cell,

$$ s_c \;=\; \frac{\sum_{k \in c} r_k \, x_k}{\sum_{k \in c} x_k} .$$

Normalising by coverage is what makes the two regimes comparable: a raw premium confounds the price of risk with the amount of insurance bought, and the amount bought differs across books. Cell exposure is $X_c = \sum_{k \in c} x_k$ and cell earned premium is $E_c = \sum_{k \in c} E_k$.

### 4.3 The discrimination metric

Discrimination is evaluated on the claim class, because flood-claim incidence is a rare event, of order 1 per cent per policy-year, and a marginal accuracy metric would flatter both prices. Let $c$ index the cells of one regime, with score $s_c$, claim count $y_c$ and exposure $X_c$. The exposure-weighted claim-class area under the curve is the probability that a randomly drawn claim sits in a cell with a higher score than a randomly drawn exposure-year, with ties split:

$$ \mathrm{AUC} \;=\; \frac{\displaystyle\sum_{c}\sum_{d} y_c X_d \Bigl( \mathbf{1}[s_c > s_d] + \tfrac{1}{2}\mathbf{1}[s_c = s_d] \Bigr)}{\displaystyle\Bigl(\sum_c y_c\Bigr)\Bigl(\sum_d X_d\Bigr)} .$$

Positives are weighted by realised claim counts and negatives by exposure-years, so a cell contributes to both sides in proportion to what it actually did and how long it was actually on risk. The metric is computed within each regime and the difference taken; it is invariant to any monotone transformation of the score, which is the property that makes two differently constructed tariffs comparable at all. Discrimination rather than calibration level is the primary object: the question is whether the price orders realised risk, not whether its level is adequate, and the two are separate properties of a tariff.

### 4.4 The calibration companion

Within each regime, cells are sorted by score and cut into exposure-weighted quintiles, so each bin carries one fifth of the regime's policy-years. Per bin $q$ the realised loss ratio and claim frequency are

$$ \mathrm{LR}_q \;=\; \frac{\sum_{c \in q} \mathrm{paid}_c}{\sum_{c \in q} E_c}, \qquad f_q \;=\; \frac{1000 \sum_{c \in q} y_c}{\sum_{c \in q} X_c} . $$

The pre-registered tilt statistic is the ratio of the top-bin to the bottom-bin loss ratio,

$$ T \;=\; \frac{\mathrm{LR}_{Q5}}{\mathrm{LR}_{Q1}} , $$

which is larger the more steeply a price loads realised loss onto its higher-premium cells, and equals one for a price whose loss ratio is flat across its own rate range. It is reported and flagged rather than leaned on, for the reason given in Section 5.7.

### 4.5 Inference, power and the minimum detectable difference

Inference on $\Delta\mathrm{AUC}$ is by a tract-cluster bootstrap: census tracts are resampled with replacement $B = 500$ times under a fixed seed, all cells of a drawn tract entering together, so that dependence between the two regime arms of the same tract and between neighbouring cells is respected. This is the only stochastic element of the pipeline. The reported interval is the 2.5th to 97.5th percentile of the bootstrap distribution and the reported standard error is its standard deviation.

For every null the minimum detectable difference is computed and reported, so that an absence is bounded rather than asserted. At size $\alpha = 0.05$ two-sided and power $1-\beta = 0.80$,

$$ \mathrm{MDE} \;=\; \bigl(z_{1-\alpha/2} + z_{1-\beta}\bigr)\,\widehat{\mathrm{se}}\bigl(\Delta\mathrm{AUC}\bigr) \;=\; 2.802 \times \widehat{\mathrm{se}}\bigl(\Delta\mathrm{AUC}\bigr) . $$

Rare-event counts carry exact Poisson intervals for frequencies and Wilson intervals for event shares.

### 4.6 Attack 1: selection into rating regime

Legacy status in 2022 is a renewal-timing artefact rather than a random assignment. Contracts renewed in the first quarter of 2022 stayed legacy, later renewals were rewritten onto the new engine, and repriced households may selectively lapse. The attack has three parts.

It first characterises the two books on the observables the selection story names: state, flood-zone group and construction era. For a category with exposure-weighted shares $p_{\mathrm{RR2}}$ and $p_{\mathrm{leg}}$ the standardised difference is

$$ d \;=\; \frac{p_{\mathrm{RR2}} - p_{\mathrm{leg}}}{\sqrt{\tfrac{1}{2}\bigl[p_{\mathrm{RR2}}(1-p_{\mathrm{RR2}}) + p_{\mathrm{leg}}(1-p_{\mathrm{leg}})\bigr]}} .$$

It then removes any composition difference in two independent ways. The first reweights each regime's subcells to the pooled overlap-book composition over state by zone-group by era strata, with stratum weight

$$ w_r(s) \;=\; \frac{\text{pooled exposure share of stratum } s}{\text{regime } r \text{ exposure share of stratum } s} ,$$

and recomputes the named statistic on the weighted subcell panel. The second holds geography fixed entirely, restricting to tracts that carry both regimes at the 20-contract floor and recomputing within them. The reweighted cut is compared both against the tract baseline and against its own unweighted subcell panel, so that the effect of the reweighting is separated from the effect of changing the panel.

### 4.7 Attack 2: event concentration

The window's losses are dominated by Hurricane Ian. The attack removes the shared event in two nested ways and recomputes the named statistic on what is left. Leave-one-event-out deletes Ian claims; leave-all-named-out deletes every claim carrying a named floodEvent label, leaving only the unlabelled attritional and pluvial losses, which are precisely the layer the reform was built to price. A window sensitivity extends the loss window to 31 March 2023 on the same book. The two attacks are also combined, reweighting and leaving Ian out, and within-tract and leaving Ian out. On the Risk Rating 2.0-only calibration leg the same logic is applied year by year, with leave-one-event-out for each named hurricane in the year.

### 4.8 Construction sensitivities and determinism

Three construction choices are varied and reported: geographic granularity, at block-group rather than tract resolution; the contract-count floor, at 10 and 50 rather than 20 contracts per cell; and the loss window, at W1x rather than W1.

Every number is produced by a deterministic pipeline with a fixed seed of zero, run in order: the identification gate on version 2; the version 3 endpoint and field-semantics pin; the seeded, phased and resumable multi-state pull; the tract-by-regime panel build; the headline statistic, before any attack; the two pre-specified attacks; and the supporting findings. The headline and attack scripts were re-run after the calibration-leg pull completed and every difference in area under the curve reproduced to four decimal places. Raw-page sha256 digests are recorded in the data manifest.

## 5 Results

### 5.1 The baseline cut

Table 4 reports the baseline W1 panel. The two regime books differ enormously on realised outcomes, and it is important to see at once that the difference is composition rather than discrimination: the Risk Rating 2.0 book carries a claim frequency of 67.1 per thousand exposure-years against 1.39 for legacy, and a loss ratio of 7.26 against 0.12, because the coastal high-risk properties that flooded in Ian had renewed onto the new price first. Section 5.6 quantifies that selection margin, which is a finding in its own right. The head-to-head asks something narrower, answered by the last column: how well does each price, inside its own book, order realised claims?

Table 4. Baseline W1 cut, pooled six states, tract-by-regime cells of at least 20 contracts. Exposure is in policy-years; earned and paid are in United States dollars; frequency is per 1,000 exposure-years; loss ratio is paid over earned; area under the curve is the exposure-weighted claim-class discrimination of the premium rate.

| regime | cells | claims | exposure (policy-years) | frequency per 1,000 | earned | paid | loss ratio | AUC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Risk Rating 2.0 | 9,867 | 50,462 | 751,989 | 67.1 | $671.7m | $4,875.0m | 7.26 | 0.8046 |
| legacy | 10,802 | 1,852 | 1,337,170 | 1.39 | $1,090.0m | $134.0m | 0.12 | 0.7884 |

The named statistic is $\Delta\mathrm{AUC} = +0.0161$, with a tract-cluster bootstrap 95 per cent interval of -0.0066 to +0.0392 and a standard error of 0.0117. The interval includes zero. The two areas under the curve, 0.8046 and 0.7884, are not statistically distinguishable: their own bootstrap intervals are 0.781 to 0.826 and 0.757 to 0.821 and overlap heavily. The minimum detectable difference at 80 per cent power is 0.033, so the design could see a discrimination gain twice the observed point estimate and there is none.

### 5.2 The pre-specified attacks and the attack outcome

Table 5 recomputes the named statistic under each pre-specified attack and under each construction sensitivity. This is the centre of the paper and it is reported before any defence of the baseline.

Table 5. The named statistic under each pre-specified attack and construction sensitivity. Intervals are tract-cluster bootstrap 95 per cent intervals on 500 draws; rows marked point are sensitivities computed without a bootstrap.

| cut | delta AUC | 95 per cent interval | AUC RR2.0 / legacy | claims RR2.0 / legacy |
|---|---:|---|---:|---:|
| baseline (tract cells) | +0.0161 | -0.0066 to +0.0392 | 0.805 / 0.788 | 50,462 / 1,852 |
| attack 1: reweight to pooled state by zone by era | +0.0166 | -0.0061 to +0.0450 | 0.826 / 0.810 | 46,878 / 1,712 |
| attack 1: within-tract, both regimes present | +0.0146 | -0.0059 to +0.0420 | 0.805 / 0.790 | 50,413 / 1,832 |
| attack 2: leave Hurricane Ian out | +0.0108 | -0.0486 to +0.0790 | 0.650 / 0.639 | 3,548 / 251 |
| attack 2: leave all named events out | -0.0134 | -0.0599 to +0.0396 | 0.643 / 0.657 | 1,678 / 172 |
| attacks 1 and 2: reweight and leave Ian out | +0.0460 | -0.0198 to +0.1079 | 0.706 / 0.660 | 2,836 / 206 |
| attacks 1 and 2: within-tract and leave Ian out | +0.0118 | -0.0479 to +0.0805 | 0.650 / 0.638 | 3,538 / 238 |
| sensitivity: subcell panel, unweighted | +0.0123 | point | 0.823 / 0.811 | 46,700 / 1,711 |
| sensitivity: block-group granularity | +0.0054 | point | 0.811 / 0.806 | 49,409 / 1,794 |
| sensitivity: W1x window, losses to 31 March 2023 | +0.0194 | point | 0.807 / 0.788 | 50,748 / 1,854 |
| sensitivity: minimum 10 contracts per cell | +0.0158 | point | 0.803 / 0.787 | 50,729 / 1,883 |
| sensitivity: minimum 50 contracts per cell | +0.0174 | point | 0.810 / 0.793 | 49,277 / 1,803 |

Every bootstrap interval spans zero. No cut, singly or in combination, produces a Risk Rating 2.0 advantage distinguishable from zero. Under the standing least-favourable-cut rule the abstract's number is the leave-all-named-out cut, $\Delta\mathrm{AUC} = -0.0134$ with an interval of -0.0599 to +0.0396, in which the point estimate reverses to a slight legacy advantage that is itself not distinguishable from zero.

The attack outcome is therefore overturned. The presumed discrimination gain does not exist at baseline, and it reverses sign under the least-favourable pre-specified cut. Three findings explain why, and each is reported below: selection on observables is negligible and does not move the statistic (Section 5.3); the pooled positive is not a within-geography phenomenon at all but a cross-state aggregation artefact, being negative in every constituent state (Section 5.3); and event concentration removes the shared skill and flips the sign, because what both prices rank is one hurricane (Sections 5.4 and 5.5).

### 5.3 Selection is not on observables, and the pooled positive is a cross-state artefact

The first attack does not move the statistic, and the reason is that the two books are almost identical on the observables the selection story names. Exposure-weighted, the largest standardised difference between regimes across the six states is 0.023 (Texas), across flood-zone groups 0.040 (V zones), and across construction era 0.072, in the unknown-era group, which is 0.3 per cent of the Risk Rating 2.0 book and absent from the legacy book. Every one of these is far below the 0.10 threshold conventionally used to flag imbalance. The exposure-weighted mean premium rate is 0.00308 for Risk Rating 2.0 against 0.00304 for legacy, a difference of about 1 per cent of the level.

Reweighting to a common state by zone by era composition accordingly changes almost nothing. Against the tract baseline the statistic moves from +0.0161 to +0.0166, a change of less than 0.001. Against its own unweighted subcell panel, which is the like-for-like comparison, it moves from +0.0123 to +0.0166, a change of 0.004. Both movements are an order of magnitude below the minimum detectable difference and well inside the bootstrap interval. Holding geography fixed entirely, by restricting to the 9,726 tracts that carry both regimes at scale, gives +0.0146, again with an interval spanning zero. Selection on observables is not what is going on. The selection that matters operates on the renewal margin and is not captured by these covariates, which is the subject of Section 5.6; this is also what Wagner finds in a different setting, that selection into flood insurance operates on observable adaptation differences rather than through the covariates a private-information story would name [14].

The second half of this finding is a methodological warning. Disaggregated by state, the head-to-head is negative everywhere, as Table 6 shows.

Table 6. The head-to-head by state. The three seeded extras are pooled because each carries few legacy claims individually.

| state | delta AUC | AUC RR2.0 / legacy | claims RR2.0 / legacy |
|---|---:|---:|---:|
| Florida | -0.0082 | 0.769 / 0.777 | 48,338 / 1,682 |
| North Carolina | -0.0331 | 0.544 / 0.577 | 320 / 30 |
| South Carolina | -0.0003 | 0.852 / 0.852 | 1,171 / 56 |
| extras pooled (Texas, Mississippi, Puerto Rico) | -0.0593 | 0.672 / 0.731 | 633 / 84 |

In every state legacy discriminates at least as well as Risk Rating 2.0, and the pooled statistic is positive. This is a Simpson-type aggregation effect: the two regimes have different score distributions and different base rates in different states, and pooling them across states manufactures a rank advantage that exists in none of them. The within-geography answer, which is the one the design was built to give, is a uniform absence of a Risk Rating 2.0 advantage, and the within-tract cut in Table 5 says the same holding geography fixed at the finest available level. The general lesson is that a pooled discrimination metric computed across heterogeneous jurisdictions is not a summary of the jurisdiction-level answers and should not be reported without them. That warning applies to any cross-state validation of an insurance price, not only to this one.

### 5.4 The shared discrimination is one hurricane

The window's discrimination is one event. Hurricane Ian is 92.97 per cent of the Risk Rating 2.0 claims in the W1 panel, with a Wilson interval of 92.74 to 93.19 per cent, and 97.89 per cent of Risk Rating 2.0 paid loss; it is 86.45 per cent of legacy claims, with an interval of 84.81 to 87.93 per cent, and 97.50 per cent of legacy paid loss. Removing it collapses both regime areas under the curve together, from 0.805 and 0.788 to 0.650 and 0.639. Removing all named events leaves both near 0.643 and 0.657, with legacy marginally ahead. Roughly half of each price's excess discrimination over chance is one storm.

The reason is structural rather than incidental. A coastal surge event loads on coastal flood zone, and coastal flood zone is the dominant term in either tariff, the legacy one by construction and the new one through its surge module. When the loss year is a surge year, both prices look skilful and they look skilful together. When it is not, both look close to uninformative. The five-year calibration leg on the core-state Risk Rating 2.0 book makes the point year by year, in Table 7.

Table 7. Core-state Risk Rating 2.0 calibration leg by loss year. Attritional excludes all named events. The 2025 loss year is partial. Loss ratios are event-driven, as flood catastrophe pricing must be, and this is a statement about the window rather than about programme solvency.

| loss year | AUC (all claims) | loss ratio (all) | AUC (attritional) | loss ratio (attritional) | claims (all) | claims (attritional) |
|---|---:|---:|---:|---:|---:|---:|
| 2022 (Ian) | 0.783 | 10.22 | 0.639 | 0.038 | 49,829 | 1,180 |
| 2023 | 0.771 | 0.51 | 0.566 | 0.025 | 11,015 | 1,401 |
| 2024 (Helene, Milton) | 0.853 | 5.15 | 0.622 | 0.024 | 82,803 | 1,657 |
| 2025 (partial) | 0.570 | 0.037 | 0.538 | 0.019 | 1,420 | 984 |

The all-claims area under the curve tracks the size of the year's dominant surge event and falls to 0.570 in the quiet partial year. Leave-one-event-out confirms that a single event carries each year: 2022 without Ian falls to 0.619 on 1,735 residual claims; 2024 without Helene falls to 0.722, which identifies Helene rather than Milton as the discriminating 2024 event, while 2024 without Milton rises to 0.892 and without Debby stands at 0.866. For reference, the core-state event census over the four years records Helene at 57,068 claims and $6,691m paid, Ian at 48,790 and $4,917m, Milton at 21,662 and $1,205m, Idalia at 5,434 and $382m, and the April 2023 Florida flooding at 3,443 and $247m.

### 5.5 Neither price ranks the attritional layer

The attritional columns of Table 7 carry the finding that matters most for the reform's stated rationale. Risk Rating 2.0 was justified on the ground that the legacy zones mispriced inland, pluvial and outside-floodplain exposure. On realised claims, in the layer where that exposure shows up, the new price does not rank loss. The attritional area under the curve never exceeds 0.639 and falls to 0.538 in 2025. The attritional loss ratio is flat across the price's own quintiles: in 2022 it runs 0.025, 0.026, 0.043, 0.040, 0.041 from the cheapest to the most expensive fifth of exposure; in 2023 it runs 0.011, 0.026, 0.067, 0.029, 0.011, a top-to-bottom tilt of 0.92, that is slightly inverted; in 2024, 0.015, 0.025, 0.033, 0.022, 0.023; and in 2025, 0.019, 0.019, 0.064, 0.015, 0.005, a tilt of 0.24. On the all-claims cut the same quintiles are steeply ordered, from 0.81 to 16.67 in 2022 and from 0.79 to 10.28 in 2024. The price sorts catastrophe exposure and is close to flat on everything else.

This is consistent with, and gives a pricing-side reading of, the finding that a large share of United States flood losses arises from frequent low-return-period precipitation rather than from rare extremes [13]. If a material part of the loss distribution sits in the attritional layer, and the deployed price does not rank that layer, then the price is incomplete in exactly the dimension the reform advertised, and a validation window dominated by hurricanes will not reveal it.

### 5.6 A measurement-validity warning for policy-level regime-timing designs

One result survives every cut and it is the paper's most portable. The regime a policy carries at loss time is severely confounded with realised risk. Across calendar 2022 the in-force Risk Rating 2.0 exposure share rises from 3.1 per cent in January to 82.1 per cent in December as renewals convert, yet the claims-side Risk Rating 2.0 share is far higher in every single month, at 78.9 per cent in January and 96.7 per cent in the Ian month. The two series are ordinally related, with a correlation of 0.946, but the mean absolute gap between them is 0.51 in level terms, or 0.37 when weighted by claims. Table 8 shows the divergence month by month.

Table 8. Calendar-2022 in-force Risk Rating 2.0 exposure share against the claims-side Risk Rating 2.0 share, by loss month, on the W1 book. Claim counts are regime-attributed W1 claims in the month.

| loss month | exposure RR2.0 share | claims RR2.0 share | claims RR2.0 | claims legacy |
|---|---:|---:|---:|---:|
| 2022-01 | 0.031 | 0.789 | 150 | 40 |
| 2022-02 | 0.039 | 0.778 | 42 | 12 |
| 2022-03 | 0.048 | 0.708 | 34 | 14 |
| 2022-04 | 0.087 | 0.802 | 97 | 24 |
| 2022-05 | 0.165 | 0.854 | 117 | 20 |
| 2022-06 | 0.265 | 0.864 | 361 | 57 |
| 2022-07 | 0.390 | 0.925 | 147 | 12 |
| 2022-08 | 0.500 | 0.929 | 457 | 35 |
| 2022-09 (Ian) | 0.596 | 0.967 | 47,087 | 1,627 |
| 2022-10 | 0.693 | 0.971 | 764 | 23 |
| 2022-11 | 0.766 | 0.976 | 1,703 | 41 |
| 2022-12 | 0.821 | 0.992 | 121 | 1 |

The consequence in the panel is a Risk Rating 2.0 claim frequency of 67.1 per thousand exposure-years, with an exact Poisson interval of 66.5 to 67.7, against a legacy frequency of 1.39 per thousand, with an interval of 1.32 to 1.45. That 48-fold gap is overwhelmingly composition. In January 2022, when barely 3 per cent of exposure carried the new price, 79 per cent of claims did. The coastal, higher-risk, mortgage-mandated properties in the counties that Ian later struck had renewed onto Risk Rating 2.0 first.

The addressee of this warning needs to be stated precisely, because the obvious target is the wrong one. Designs built on homeowners insurance premiums inferred from mortgage escrow or from insurer policy data [7, 8] do not use the NFIP regime marker at all, and the renewal-timing margin documented here does not bite on them; they are consumers of the premium-as-risk-signal presumption but not targets of this particular selection warning. The designs it does address are the policy-level OpenFEMA designs that use the rateMethod regime transition as treatment timing. Ortega and Petkov build precisely the 2019 to 2023 policy-level panel in which regime timing is the treatment [5], and Gourevitch, Snyder and Kousky stratify by expected premium increase over an overlapping period [6]. For those designs, Risk Rating 2.0-versus-legacy status at a point in time is a renewal-timing selection margin, correlated with coastal location, mortgage status and prior claim history, and not an exogenous repricing event. The remedy is not complicated: condition on the renewal calendar and on fine geography, treat in-force regime as endogenous to both, and do not read a regime-coded outcome difference as a price effect. This result holds independently of the discrimination null in Section 5.2, and it is the one finding here that does not depend on the short window.

### 5.7 Within-regime calibration, and the instability of the tilt

Within each regime the premium does order realised loss monotonically across exposure-weighted quintiles, as Table 9 reports. This is calibration inside a book rather than discrimination between books, and it does not favour either regime.

Table 9. Realised loss ratio and claim frequency by exposure-weighted premium-rate quintile, within each regime, W1 window. Each quintile carries one fifth of that regime's exposure.

| quintile of premium rate | RR2.0 loss ratio | RR2.0 frequency per 1,000 | legacy loss ratio | legacy frequency per 1,000 |
|---|---:|---:|---:|---:|
| Q1 (lowest) | 0.518 | 6.15 | 0.007 | 0.20 |
| Q2 | 1.277 | 14.09 | 0.009 | 0.29 |
| Q3 | 2.234 | 26.64 | 0.023 | 0.52 |
| Q4 | 5.316 | 76.69 | 0.123 | 1.81 |
| Q5 (highest) | 13.845 | 211.89 | 0.229 | 4.10 |

The pre-registered tilt is 26.7 for Risk Rating 2.0 and 34.2 for legacy. It should not be leaned on. The legacy bottom-quintile loss ratio is 0.007, close enough to zero that the ratio is numerically unstable: its bootstrap interval runs from 15.0 to 161.2, against 16.8 to 46.2 for the Risk Rating 2.0 tilt. The two tilts are not distinguishable, and the difference in the point estimates points the wrong way for the reform in any case. At decile grain the ordering is locally non-monotone in both books, with the Risk Rating 2.0 decile-2 loss ratio at 0.367 below decile 1 at 0.699, and legacy deciles 3, 4 and 8 dipping below their predecessors (0.011 after 0.013, 0.007 after 0.011, and 0.073 after 0.185), so the quintile vectors and the areas under the curve are the stable calibration evidence. Reweighting the quintiles by earned premium rather than by exposure gives tilts of 24.5 and 37.0, the same picture. Both tariffs put more realised loss in their higher-premium cells; Risk Rating 2.0 is not the better-calibrated of the two on the 2022 overlap.

### 5.8 What the null is bounded at

The construction sensitivities in the lower panel of Table 5 are consistent with the null and locate its edges. Moving to block-group granularity shrinks the pooled positive to +0.0054, which is what the cross-state artefact reading predicts: finer geography removes more of the aggregation effect. Moving the contract floor to 10 or 50 contracts per cell gives +0.0158 and +0.0174. Extending the loss window into the first quarter of 2023 gives +0.0194 on 286 additional Risk Rating 2.0 claims and two additional legacy claims, which is not a meaningful extension of the evidence and is reported for completeness rather than as an independent test. The subcell panel without weights gives +0.0123.

The null is bounded at 0.033 in area under the curve, at 80 per cent power. This is not a tight bound and we do not present it as one. It is the bound that one deep loss year of two-regime overlap, 1,852 legacy claims of which 1,601 are Ian, and a redacted register that resolves to census tract, can support. A referee is entitled to say that a discrimination gain of 0.02 would be economically interesting and is not excluded here; the correct response is that a gain of 0.02 is also not detected, that the point estimate is negative in all six states and negative overall under the least-favourable cut, and that no larger sample can be constructed from the open data because the legacy book ceased to exist in 2023.

Two provenance sensitivities are recorded. The seeded extras were drawn by fixed-seed stratified sampling from a pinned candidate frame because the live 53-state count would not serve on the retrieval day; the head-to-head is negative in the three forced core states taken alone, so the extras do not drive the result. The national conjunction tables that partly load-shed on the retrieval day are confirmatory context only, are recorded as shed where so, and support no reported number.

## 6 Discussion

### 6.1 Aggregate calibration and cross-sectional discrimination come apart

The single most useful way to read this paper is alongside the closest existing validation. Dusseau, Zobel and Schwalm find that the three catastrophe models FEMA uses to price Risk Rating 2.0 sit within 4 per cent of historical NFIP losses on aggregate burn rate [9]. We find that the deployed price built on those models does not out-rank a fifty-year-old zone tariff in the cross-section: $\Delta\mathrm{AUC} = +0.016$ with an interval of -0.007 to +0.039 against a minimum detectable difference of 0.033, and -0.013 once named events are removed. Both results can be true, and we believe both are. They are statements about different properties of a price.

Aggregate calibration asks whether total modelled loss matches total realised loss. Cross-sectional discrimination asks whether the property that pays more is the property that floods. A model can be excellent at the first and no better than its predecessor at the second, because the aggregate is dominated by the same handful of large coastal events that the old zones already identified. The practical implication is uncomfortable and worth stating plainly: the validation the field currently runs, aggregate burn-rate comparison against historical claims, does not license the inference that the price ranks risk, which is the inference that everything downstream of the price, adaptation incentives, equity assessments, and the use of premiums as risk signals in credit and housing research, actually depends on. Discrimination has to be tested separately, and until this paper it had not been tested for any deployed NFIP tariff.

### 6.2 Why realised losses cannot yet validate a modelled-risk price

The deeper result is about validation design rather than about flood insurance. A modelled-risk price is built to rank the expected loss distribution. Realised losses over any short window are a draw from that distribution, and in flood the draw is event-concentrated to an extreme degree: 93 per cent of the claims in our overlap window come from one hurricane, and the descriptive literature has independently established that this hyperclustering is the normal state of NFIP losses rather than a feature of 2022 [12, 13]. The consequence is that a claims-side backtest over a short window is, mechanically, a test of how well the price ranks the event that happened. Both prices rank Ian, because both load on coastal zone. Remove Ian and both fall to near-uninformative, and the difference between them changes sign.

This is a stated epistemic limit, not a defect of the estimator, and it generalises beyond flood to any peril whose losses are event-driven and any price that claims to improve on a coarse predecessor. Three implications follow. First, the window required to validate discrimination is set by the event structure and not by the sample size in policies: we have 4.35 million contracts and 52,986 claims and still a minimum detectable difference of 0.033, because the effective number of independent loss events is of order one. Second, an out-of-sample validation of a repricing must be designed while the old regime still exists; here the legacy book was extinct within fifteen months of the overlap opening, which permanently caps what the open data can answer. Third, validators should report the event decomposition as a first-class result rather than as a robustness footnote, because the sign of the headline can depend on it, as it does here.

### 6.3 What this does and does not say about the reform

The reform was justified on the premise that a modelled property-level price would rank flood risk more accurately than the legacy zones, and in particular that it would price the inland, pluvial and outside-floodplain exposure the zones missed [1, 11]. On five loss years of realised claims, and inside the window where the two prices can be scored on the same books, that premise is not borne out. The new price does not discriminate realised claims better than the old one; the small pooled advantage is a cross-state aggregation artefact; and the discrimination both prices exhibit is a coastal-surge phenomenon carried by a single hurricane rather than the attritional skill the reform was built to add.

We are careful about what does not follow. This is not a finding that Risk Rating 2.0 is actuarially unsound; the aggregate evidence points the other way [9], and soundness is a level property that this design does not test. It is not a causal claim about the repricing: regime status is selected, not assigned. It is not a claim about affordability or distributional incidence, which are separate objectives assessed elsewhere [4, 11] and are not evaluated here. And it is not a claim that Risk Rating 2.0 will not out-discriminate the legacy tariff on a longer or differently composed window; it is a claim that on the evidence the open register currently permits, it does not, and that the bound on what could have been detected is 0.033.

There is also a transparency reading. The deployed schedule is not published at property level, so the premium itself, aggregated to a cell, is the only observable proxy for the price a household faces. That opacity is a constraint on external validation, and the claims-side backtest reported here is the sharpest confrontation the open data currently permit. A published rate table, or an official out-of-sample discrimination statistic reported annually alongside the burn-rate comparison, would resolve in a paragraph what this design can only bound.

### 6.4 Implications for designs that consume the register

For the policy-level designs that use the OpenFEMA regime marker, Section 5.6 is the operative result and it should change practice. Regime status at loss time is a renewal-timing selection margin. In January 2022 the new price covered 3 per cent of exposure and 79 per cent of claims. Designs that use the regime transition as treatment timing on the policy-level register [5, 6] are differencing across a margin that is correlated with coastal location and prior risk, not across an exogenous repricing. Conditioning on the renewal calendar and on fine geography is the minimum defence, and reporting the exposure-share and claims-share series by month, as Table 8 does, is a cheap diagnostic that will reveal the problem wherever it exists.

For the wider literature that treats an insurance premium as a risk signal, including the escrow-based and policy-based premium-shock designs [7, 8] that this warning does not directly touch, the discrimination null is the relevant caution. If the deployed price does not rank realised losses better than a coarse zone map in the cross-section, then interpreting premium variation as variation in true underlying risk is an assumption that carries real content and should be defended rather than assumed. The same applies to the growing use of modelled-versus-priced risk gaps as measures of unpriced climate exposure [19]: the modelled side and the priced side may both be poorly ranked against realised losses, and the gap between them inherits both errors.

For standard-setters, the result complements process and affordability audits [11, 3] with a claims-side metric that can be computed on open data by anyone. Whether the new price ranks realised risk better than the old is answerable, and on the evidence inside the overlap the answer is that it does not yet, with an explicit bound on how large an improvement could have escaped detection. Forward-looking work on how NFIP premiums should be updated under climate change [18] would benefit from the same discipline: any proposed update should carry a stated backtest design and a stated detectable effect size, agreed before the loss years accrue.

### 6.5 Limitations

Four limitations bound the claim, and each is a consequence of the data rather than of the design.

The head-to-head is one deep loss year, 2022, plus terms running into early 2023, because the legacy book is extinct from 2023 at 0.1 per cent of the cohort. The comparison is Ian-conditional by construction and is reported as event-conditional throughout rather than as a five-year head-to-head; the five-year leg is Risk Rating 2.0-only and has no legacy comparator.

The legacy arm is thin. The design turns on 1,852 legacy claims in the headline panel, of which 1,601 are Ian, and the least-favourable cut leaves 172 legacy claims. Every legacy statistic carries a wide interval, which is why the bootstrap and the minimum detectable difference are in the headline and why the paper is scoped to an absence rather than to a demonstrated reversal. The point estimate under the least-favourable cut is negative, and we do not claim that legacy is better; we claim that the two are not distinguishable and that the presumed advantage is not there.

The estimand is a cell contrast rather than a property contrast, because the redacted register carries no stable property key [23]. Redaction plausibly coarsens the analysis cell below the resolution of the pricing signal, which biases towards a null. The minimum detectable difference of 0.033 is reported precisely so that this null is bounded rather than assumed, and the block-group cut, which is finer than the tract, moves the statistic towards zero rather than away from it, which is not what a resolution-driven attenuation story alone would predict.

The panel is six states of a national programme, chosen as three forced event states plus three seeded extras. The forced states are where the window's claims are, so the panel captures most of the relevant loss mass, but the result is a six-state result and states outside it, particularly riverine interior states with different event structures, are not represented. A national replication is the natural extension and requires only compute, since the register is open.

## 7 Conclusion

Between October 2021 and April 2022 the National Flood Insurance Program replaced its fifty-year-old zone-based tariff with Risk Rating 2.0, the largest actuarial climate-risk repricing executed by a public institution, on the premise that a modelled property-level price would rank flood risk more accurately. The catastrophe models behind that price have been validated against historical claims in the aggregate, and the fitted rating models were reviewed in sample before deployment. Neither exercise tested whether the deployed price ranks realised losses better in the cross-section than the price it replaced.

We ran that test on the phase-in overlap, in which the two regimes coexisted on the same books in the same loss year, using open OpenFEMA registers for six states, 4,354,686 contracts and 52,986 regime-attributed 2022-loss claims. The difference in exposure-weighted, cell-level, claim-class discrimination is +0.016 in area under the curve, with a tract-cluster bootstrap interval of -0.007 to +0.039 and a minimum detectable difference of 0.033. The two prices are not statistically distinguishable. The pooled positive is negative in every one of the six states and is a cross-state aggregation artefact; under the pre-specified event-concentration attack the statistic reverses to -0.013 once named events are removed. Both prices rank one thing, Hurricane Ian, which is 93 per cent of the Risk Rating 2.0 claims in the window; without it both areas under the curve fall from about 0.80 to about 0.64, and on the attritional and inland layer the reform was expressly built to price, neither tariff discriminates, with attritional loss ratios flat across each price's own quintiles in every year from 2022 to 2025.

Two service results follow. A pooled discrimination metric across heterogeneous jurisdictions is not a summary of the jurisdiction-level answers and manufactured a positive here that exists in none of the six states. And the OpenFEMA regime marker is not an exogenous treatment: Risk Rating 2.0-coded policies bear 93 per cent of the Ian claims and claim at 48 times the legacy frequency despite covering a minority of early-2022 exposure, because the coastal high-risk book renewed first, so regime status at loss time is a renewal-timing selection margin and the policy-level designs that use it as treatment timing are reading that margin.

The general conclusion is about validation rather than about flood. Aggregate calibration and cross-sectional discrimination come apart, so a price schedule can sit within 4 per cent of historical losses in aggregate and still fail to out-rank a fifty-year-old zone map in the cross-section. And a price built on modelled risk cannot yet be validated against realised losses over a short window, because realised losses are event-concentrated: with 93 per cent of claims from a single hurricane, the sign of the answer depends on whether that hurricane is in the window. This is a bound on what claims-side validation can currently establish, stated with the number attached, and it applies to any modelled-risk price in any event-driven peril. The evidence is assembled entirely from public-domain registers downloaded without registration, so every number in this paper can be recomputed by anyone, which is the property a claims-side validation of a deployed public price should have.

## References

[1] Federal Emergency Management Agency (2022). National Flood Insurance Program Risk Rating 2.0: Methodology and Data Sources. FEMA, United States Department of Homeland Security, January 2022. Includes the independent actuarial review conducted by Milliman (draft 28 September 2020, revised 11 March 2021, final report 25 March 2021).

[2] United States Congress (2012, 2014). Biggert-Waters Flood Insurance Reform Act of 2012 (Public Law 112-141) and Homeowner Flood Insurance Affordability Act of 2014 (Public Law 113-89).

[3] Horn, D. P. (2024). National Flood Insurance Program: The Current Rating Structure and Risk Rating 2.0. Congressional Research Service Report R45999, updated 28 May 2024. Companion product: CRS Insight IN11777, Risk Rating 2.0: Frequently Asked Questions.

[4] Mulder, P., and Kousky, C. (2023). Risk Rating without Information Provision. AEA Papers and Proceedings, 113, 299-303. DOI 10.1257/pandp.20231102

[5] Ortega, F., and Petkov, I. (2025). To improve is to change: The effects of Risk Rating 2.0 on flood insurance demand. Journal of Environmental Economics and Management, 134, 103228. DOI 10.1016/j.jeem.2025.103228 (earlier version: IZA Discussion Paper 17021)

[6] Gourevitch, J. D., Snyder, M., and Kousky, C. (2025). Effects of Risk-based Pricing Reform on Flood Insurance Uptake. Journal of Catastrophe Risk and Resilience, 3, article 7. DOI 10.63024/32za-vmy3

[7] Keys, B. J., and Mulder, P. (2024). Property Insurance and Disaster Risk: New Evidence from Mortgage Escrow Data. NBER Working Paper 32579, National Bureau of Economic Research.

[8] Ge, S., Johnson, S., and Tzur-Ilan, N. (2025). Climate Risk, Insurance Premiums and the Effects on Mortgage and Credit Outcomes. Federal Reserve Bank of Dallas Working Paper 2505 (also SSRN 4992281).

[9] Dusseau, D., Zobel, Z., and Schwalm, C. R. (2026). Validation and Comparison of U.S. Loss Estimates from Catastrophe Flood Models. Journal of Catastrophe Risk and Resilience, 4, article 1. DOI 10.63024/k6yh-a2v6

[10] Wing, O. E. J., Pinter, N., Bates, P. D., and Kousky, C. (2020). New insights into US flood vulnerability revealed from flood insurance big data. Nature Communications, 11, 1444. DOI 10.1038/s41467-020-15264-2

[11] United States Government Accountability Office (2023). Flood Insurance: FEMA's New Rate-Setting Methodology Improves Actuarial Soundness but Highlights Need for Broader Program Reform. GAO-23-105977, 31 July 2023.

[12] Nayak, A., Zhang, M., Gentine, P., and Lall, U. (2025). Catastrophic 'hyperclustering' and recurrent losses: diagnosing U.S. flood insurance insolvency triggers. npj Natural Hazards, 2(1). DOI 10.1038/s44304-025-00136-w

[13] Nayak, A., Gentine, P., and Lall, U. (2025). Financial losses associated with US floods occur with frequent low-return-period precipitation. Nature Water, 3(11), 1256-1267. DOI 10.1038/s44221-025-00506-8

[14] Wagner, K. R. H. (2022). Adaptation and Adverse Selection in Markets for Natural Disaster Insurance. American Economic Journal: Economic Policy, 14(3), 380-421. DOI 10.1257/pol.20200378

[15] Bradt, J. T., Kousky, C., and Wing, O. E. J. (2021). Voluntary purchases and adverse selection in the market for flood insurance. Journal of Environmental Economics and Management, 110, 102515. DOI 10.1016/j.jeem.2021.102515

[16] Boudreault, M., and Ojeda, A. (2022). Ratemaking territories and adverse selection for flood insurance. Insurance: Mathematics and Economics, 107, 349-360. DOI 10.1016/j.insmatheco.2022.09.005

[17] Boudreault, M., Grenier, P., Pigeon, M., Potvin, J.-M., and Turcotte, R. (2020). Pricing Flood Insurance with a Hierarchical Physics-Based Model. North American Actuarial Journal, 24(2), 251-274. DOI 10.1080/10920277.2019.1667830

[18] Zhang, F., Lin, N., and Kunreuther, H. (2023). Benefits of and strategies to update premium rates in the US National Flood Insurance Program under climate change. Risk Analysis, 43(8), 1627-1640. DOI 10.1111/risa.14048

[19] Gourevitch, J. D., Kousky, C., Liao, Y., Nolte, C., Pollack, A., Porter, J. R., and Weill, J. (2023). Unpriced climate risk and the potential consequences of overvaluation in US housing markets. Nature Climate Change, 13(3), 250-257. DOI 10.1038/s41558-023-01594-8

[20] Federal Emergency Management Agency (2026). OpenFEMA Dataset: NFIP Redacted Policies v3. United States Government public domain, OpenFEMA Terms and Conditions. Endpoint api/open/v3/NfipPolicies, retrieved 24 July 2026.

[21] Federal Emergency Management Agency (2026). OpenFEMA Dataset: NFIP Redacted Claims v3. United States Government public domain, OpenFEMA Terms and Conditions. Endpoint api/open/v3/NfipClaims, retrieved 24 July 2026.

[22] Federal Emergency Management Agency (2026). OpenFEMA API documentation, data dictionary entities OpenFemaDataSets and OpenFemaDataSetFields, and OpenFEMA Terms and Conditions.

[23] Dombrowski, T., Ratnadiwakara, D., and Slawson, V. C. (2021). The FIMA NFIP's Redacted Policies and Redacted Claims Datasets. Journal of Real Estate Literature, 28(2), 190-212. DOI 10.1080/09277544.2021.1876435

## Appendix

### Appendix A. Reproduction

The analysis runs as seven deterministic scripts with a fixed seed of zero, executed in order: the identification gate on the version 2 endpoints; the version 3 endpoint and field-semantics pin, with the national regime and claims tables; the seeded, phased and resumable multi-state pull; the tract-by-regime cell panel build; the headline statistic, computed before any attack; the two pre-specified attacks; and the supporting findings. Machine-readable outputs are written to one JSON file per step, and the project results file is the single source of truth for every number reported above. The headline and attack scripts were re-run after the calibration-leg pull completed and every difference in area under the curve reproduced to four decimal places. The only stochastic element is the tract-cluster bootstrap, 500 draws under numpy default_rng(0).

Source data are the OpenFEMA NFIP Redacted Policies v3 and NFIP Redacted Claims v3 registers, plus the v1 metadata entities for the data dictionary, retrieved over the documented api/open endpoints with a polite identifying request header and no registration or authentication. The raw payload is 1,061,747,324 bytes across the six states, 115,985,168 bytes gzipped on disk, under the 2 GB cap; monthly policy windows and yearly claim windows are cached gzipped with a per-page sha256 digest recorded in the data manifest. The Risk Rating 2.0 marker on version 3 is the rateMethod value RE; the premium numerator is totalInsurancePremiumOfThePolicy; the coverage denominator is the sum of totalBuildingInsuranceCoverage and totalContentsInsuranceCoverage; the geography key is the first eleven characters of the twelve-character censusGeoid; contract exposure is a day-count of the term inside the scoring window net of any cancellation date; and a claim is named if its floodEvent field is non-null.

### Appendix B. Scope and known limits

The estimand is a state by tract by regime cell contrast, because the redacted register carries no stable property key; 99.76 per cent of claims join an existing cell. The premium rate uses combined building and contents coverage as the denominator. Regime is attributed on the claims side, being the policy in force at loss, which is the correct in-force construction and is the mechanism behind the measurement-validity finding, but it means the head-to-head compares books whose composition is itself a function of the renewal margin. The head-to-head is one deep loss year, 2022, plus terms into early 2023; from 2023 the legacy book is extinct at 0.1 per cent of the cohort, so the five-year calibration leg is Risk Rating 2.0-only and the comparison is Ian-conditional by construction. The 2025 loss year is partial. The legacy arm is thin, at 1,852 headline claims of which 1,601 are Ian, so every legacy statistic carries a wide interval. Zero-paid claims are retained as claims in the incidence metric and contribute zero to loss ratios; their share ranges from 0.169 in Florida to 0.434 in Texas. Residual legacy rating codes surviving into 2023 and later are almost entirely Group Flood Insurance Policies, a distinct product outside the overlap window. The national conjunction tables that partly load-shed on the retrieval day are confirmatory context only and support no reported number. The three seeded extra states were drawn by fixed-seed stratified sampling from a pinned candidate frame because the live 53-state count would not serve on the retrieval day. Every statement is measurement and validation of a deployed price against realised claims, with no causal claim about the repricing; the analysis is six states of one national programme, on the aggregation grain the redacted register permits, and the tilt statistic is reported and flagged as unstable rather than leaned on.
