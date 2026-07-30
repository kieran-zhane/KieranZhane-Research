# A Gradient That Does Not Cross Borders: Energy Labels, Heating Fuel and Household Credit Distress on Open Registers in Four Countries
Target journal: Energy Economics (ladder: Ecological Economics, Energy Policy)
Manuscript type: Full-length research article
Status: Draft for submission. All reported figures are produced by a deterministic seeded pipeline on the open England and Wales and Scottish energy performance registers, the French ADEME DPE register, and public possession, insolvency and over-indebtedness statistics, and are frozen in the project results file.

Kieran Zhane
Independent Author
kieranzhane@gmail.com

## Abstract

Green mortgage pricing and the prudential case for label-linked lending rest on separate single-country studies of restricted, lender-supplied loan-level data finding that worse energy labels predict worse credit performance. That claim has never been estimated under one specification, on open data, or with heating-fuel composition held fixed. We do all three across England and Wales (3,424 authority-years, 185,403 possession claims, 23,568,263 certificates), Scotland (320 council-area-years, 94,127 personal insolvencies), France (290 departement-years, 316,210 over-indebtedness dossiers, 14,769,467 diagnostics) and the Netherlands (1,388 municipality-years, 43,515 statutory debt-relief entries, 5,112,661 dwelling certificates). The statistic, named before any control was added, is the area-level distress rate ratio per ten percentage points of certificates rated E or worse (Poisson quasi-maximum likelihood, year fixed effects, log offset, area-clustered errors). The pre-specified attack, ordered fuel first, reversed the headline rather than denting it. Unconditionally the pooled gradient is 0.968 (95 per cent CI 0.915 to 1.023) and null-to-negative everywhere, because off-gas areas carry poor labels and low distress; holding off-gas share fixed lifts England and Wales to 1.114 (1.041 to 1.192) and the pool to 1.079 (1.034 to 1.125). The replication still fails. The conditional gradient is positive in one country of four, the within-mains-gas gradient disagrees in sign across countries (England and Wales 1.481, Scotland 0.604, I-squared 0.95), and no country survives its least-favourable cut: England and Wales 1.024 (0.944 to 1.110), Scotland 0.674 (0.449 to 1.013), France 1.047 (0.982 to 1.117), the Netherlands 0.941 (0.611 to 1.450), at minimum detectable rate ratios of 1.123, 1.789, 1.096 and 1.853. The fourth country also shows that the size of the fuel correction is a property of the national heating stock: where England and Wales has 16.1 per cent of dwellings off gas and the correction reverses the sign of the estimate, the median Dutch municipality has 2.97 per cent off gas and the same control moves the estimate from 1.209 to 1.222. Positive controls fire on the same rows (deprivation 2.04-fold, p 3e-44; French income p 1e-05; Dutch income 0.604 per standard deviation, p 4e-13), so this is an informative null, not an underpowered one. The estimand is area-level.

## 1 Introduction

The proposition that energy-inefficient dwellings carry more household credit risk has travelled from an academic conjecture to a pricing input and from there to a prudential argument. Lenders price green mortgage products off the certificate band, with discounts of up to about fifteen basis points on United Kingdom transaction-level data by 2022 [1]. The European Commission's Energy Efficiency Financial Institutions Group states, as a quantitative finding, that energy efficiency improvements lower the probability of default of the associated loans [2]. The Joint Research Centre published the same link as science for policy [3]. The European Banking Authority has weighed whether energy performance belongs in the prudential framework as a risk driver [4]. Each of these steps presumes an empirical object: a measurable gradient running from the energy label to realised credit distress.

The evidence for that object is real, but it has a specific and rarely stated shape. It is a set of separate national studies, each estimated on restricted, lender-supplied or securitisation loan-level data, each with its own specification and its own institutional setting. The United Kingdom result is Guin, Korhonen and Moktan, published in Economics Letters and developed at length in a Bank of England working paper: mortgages against energy-efficient properties are less often in arrears, robustly to borrower income and loan to value [5, 6]. The Dutch result is Billio, Costola, Pelizzon and Riedel, who find lower default probabilities for better-labelled dwellings, with the effect concentrated among borrowers with constrained disposable income [7]. The Italian result is the same team on roughly seventy thousand mortgages from four financial institutions, again finding better ratings associated with lower default risk [8]. The oldest leg is the United States, where Kaza, Quercia and Tian report roughly thirty-two per cent lower default risk for ENERGY STAR certified homes [9]. The consensus is therefore multi-country, and any paper that calls it single-country is wrong. What it has never been is harmonised. No study estimates the association under one specification in more than one jurisdiction; no study estimates it on data an outside reader can rebuild; and no study holds heating-fuel composition fixed, which is the confound that the exposure and the outcome share most directly.

This paper does those three things and reports the result the data gives. We assemble area-level panels from fully open registers in England and Wales, Scotland and France, each pairing a census-scale stock of energy certificates with a public statistic on a severe household-credit-distress margin, and we estimate one harmonised gradient per country under a specification fixed before any control was added. The estimand is the area-level association between the label composition of an area's certificate stock and its severe-distress rate. No household-level claim is made anywhere. Ecological inference is a named residual threat, not a footnote, and the mismatch between this estimand and the borrower-level hazard that the incumbent literature estimates is stated in Section 2.4 and again in Section 6.1 rather than buried.

The design carries a pre-specified attack, ordered fuel composition first and deprivation second, and the ordering is not arbitrary. A previous paper in this programme found that a headline in the same family was an off-gas composition artefact, and area-level work on English mortgage credit in the same programme found that possessions load on deprivation rather than on low-rated stock [10, 11]. Fuel first is the lesson of those papers written into the pre-specification.

The attack did not dent the headline; it reversed it. Unconditionally there is no positive gradient anywhere. Areas full of E-to-G rated homes do not carry more possession claims, more personal insolvencies or more over-indebtedness filings, and if anything they carry slightly fewer, with a pooled rate ratio of 0.968 per ten percentage points of E-or-worse share. Holding the area off-gas certificate share fixed turns that null-to-negative association into a positive conditional one, pooled 1.078, because off-grid areas are simultaneously badly labelled and, on these outcome margins, unusually quiet. That is the entire action: deprivation conditioning on its own leaves the gradient at 1.020 pooled and 0.964 in England and Wales, while fuel conditioning on its own reaches 1.093 pooled and 1.198 in England and Wales.

The replication nonetheless fails, in three independent ways. First, the conditional gradient is statistically positive in one country of the four, England and Wales at 1.114, with Scotland, France and the Netherlands null. Second, the cleanest version of the claim, the gradient among mains-gas-heated dwellings only, where fuel is held fixed by construction and the label variation is fabric variation, disagrees in sign across countries: 1.481 in England and Wales, 0.604 in Scotland, 1.044 in France, with an I-squared of 0.95 and fixed-effect and random-effects pools that do not agree on the direction of the evidence. Third, and decisively under the programme's standing rule that the headline is the least-favourable defensible cut, no country's conditional gradient survives its own worst cut: 1.024 in England and Wales once the estimation window is restricted to the 2022 to 2025 energy-price crisis, 0.674 in Scotland within mains gas with both confounds, 1.047 in France on the 2024 edition alone, and 0.941 in the Netherlands on the 2022 to 2024 window. The pooled within-gas conditional rung under random effects, the pooling that respects the measured heterogeneity, is 1.081 with an interval from 0.934 to 1.251, also null.

A null is only worth reading if the design could have seen the effect. Ours could. On the same rows, with the same estimator, the deprivation gradient in England and Wales runs 2.04-fold from the least to the most deprived end of the within-nation deprivation percentile, with a p-value of 3e-44, and French dossiers fall by about twelve per cent per standard deviation of departement median standard of living, with a p-value of 1e-05. The panel that fails to carry a label gradient carries a deprivation gradient in the same regression, which is what converts "we could not see it" into "it is not there at the size the consensus implies, at these minimum detectable effects".

Four contributions follow. The first is the replication matrix itself: one specification, four jurisdictions, four severe-distress margins, reported as a table of national results and never as a pooled regression across institutionally different outcomes. The second is a measurement result about the incumbent specification: the whole of the apparent gradient is heating-fuel composition, so a study that conditions on deprivation but not on fuel mix, which is the field default, would report the unconditional null or worse. The third is an honest null with quantified power, in which the positive controls carry the weight of that claim explicitly. The fourth is the first evidence of any kind on the label-to-distress association for France and the first area-level open-data evidence for the Netherlands, together with an audited account of the one leg that cannot supply a gradient row, Ireland, documented rather than assumed or padded.

We are equally careful about what the paper does not claim. It does not claim that energy efficiency is causally irrelevant to household credit risk. It does not claim to overturn a loan-level hazard with an area-level rate ratio, which is not something an area-level rate ratio can do. And it does not claim to be the first null in this genre, because Bell, Battisti and Guin already published one on the pricing side, finding no evidence that United Kingdom lenders charged higher rates against energy-inefficient properties before 2018 [12]. What is claimed is narrower and, we think, more useful: the first cross-country test of the label-to-realised-severe-distress association under one specification on open registers, and the first such evidence for France, returning a null that survives its own attack. The Dutch leg is a further test of that null in the jurisdiction of the incumbent consensus's second-largest study, and it agrees with it.

## 2 Related work and position

### 2.1 The consensus, and how it was assembled

The claim under test is not a single paper but a chain. At the bottom of the chain sit four national loan-level estimates. Guin, Korhonen and Moktan match a restricted United Kingdom lender book at year-end 2017 to Energy Performance Certificate records and find that mortgages against energy-efficient properties are less often in arrears, robustly to borrower income and loan to value [5]; the working-paper version develops the matching and the prudential reading at greater length [6]. Billio, Costola, Pelizzon and Riedel merge Dutch loan-level mortgages with Netherlands Enterprise Agency energy ratings and estimate logit and extended Cox models in which better energy efficiency is associated with a lower default probability, concentrated among borrowers with constrained disposable income [7]. The same authors repeat the exercise on about seventy thousand Italian residential mortgages from four financial institutions, again finding lower default risk for better ratings, robust to property, household, mortgage, market and region-time controls, and improving probability-of-default forecasting when energy efficiency is added [8]. Kaza, Quercia and Tian, the oldest leg and the one most quoted in policy documents, report roughly thirty-two per cent lower default risk and lower prepayment risk for ENERGY STAR certified homes in the United States, with a within-certified gradient [9].

Above them sit the syntheses that convert four national estimates into a general prior. The Joint Research Centre's science-for-policy report asserts the efficiency-to-lower-default link at European Union level [3]. The Energy Efficiency Financial Institutions Group states that a significant statistical correlation exists between energy efficiency and credit risk, drawn from the same restricted-data national studies [2]. The European Banking Authority's report on environmental and social risks in the prudential framework is the destination [4], and product pricing is the live application: Fatouh, Guin and Unal show, on transaction-level United Kingdom data, that the certificate becomes pricing-relevant from 2018, with green discounts up to about fifteen basis points by 2022, concentrated in new-build [1].

Three properties of that chain matter for what follows. Every empirical link is single-country. Every empirical link uses restricted, lender-supplied or securitisation data that an outside researcher cannot rebuild. And no empirical link conditions on heating-fuel composition; deprivation, income and loan to value are the field defaults.

### 2.2 The three nearest neighbours and the delta

Searching by topic and data source rather than by title, the three closest existing works are as follows.

First, Guin, Korhonen and Moktan (2022), with the Bank of England working paper behind it [5, 6]. This is the nearest neighbour on question and on setting: it is the founding estimate of the label-to-arrears gradient, and its jurisdiction is the one our largest leg covers. The delta is data, harmonisation and conditioning. Their estimate is a borrower-level hazard on a restricted lender book in a single country with no fuel conditioning; ours is an area-level rate ratio on the fully open Energy Performance of Buildings register at census scale, estimated identically in three jurisdictions, with heating-fuel composition attacked first by pre-specification. Where they report one number for one country, we report a replication matrix, and we report that the matrix does not close.

Second, Billio, Costola, Pelizzon and Riedel (2022) on the Dutch case [7], with their Italian companion [8]. These are the nearest neighbours on the generality question, because between them they establish that the consensus is not a British artefact. The delta is that they are two separate single-country studies with different specifications on two restricted datasets, whereas the object we produce is one specification applied unchanged across three open registers, with a heterogeneity statistic attached to the cross-country comparison. Their Dutch setting is one we do activate, at area level and on open registers rather than on their restricted loan-level data, and it returns a null; Section 5.2 reports it and Section 6.1 states plainly why an area-level null on 286 municipalities does not overturn a loan-level hazard on the same country.

Third, Bell, Battisti and Guin (2023) [12]. This is the nearest neighbour on outcome direction, because it is the published null in this genre: across 1.8 million United Kingdom mortgages originated before 2018, there is no evidence that lenders charged higher rates on mortgages against energy-inefficient properties. The delta is what the null is about. Theirs is a null on lender pricing behaviour in one country; ours is a null on realised severe distress, across four countries, on open data, after a fuel attack. Their existence is also why this paper makes no unqualified first-null claim.

### 2.3 What is unoccupied, and what is not available to claim

Six things are genuinely unoccupied, and the scan that established this was run by data source as well as by topic.

No study of any kind estimates a label-to-credit-distress association at area level on open registers, in any country. No study runs one harmonised specification across more than one jurisdiction; the literature is a stack of separate national studies and no cross-country replication table exists. No study conditions the gradient on heating-fuel composition, which makes the asymmetry we report in Section 5.3, that deprivation alone does nothing while fuel alone flips the sign, a new fact about the incumbent specification rather than a restatement of a known one. France has no label-credit result at all: the Banque de France's own annual typology of over-indebtedness carries no housing energy performance variable [13], and the November 2025 edition of the national energy-poverty dashboard is the first French official document to place surendettement data beside energy-poverty indicators, and it estimates no association between them, reporting the two literatures side by side and descriptively [14]. Ireland likewise has no such result: the Central Bank of Ireland's Financial Stability Note on climate-related transition risk in Irish mortgage lending imputes household energy and emissions onto loan-level data from the Household Budget Survey and simulates carbon-price scenarios, using the Building Energy Rating only as an indicative benchmark for carbon intensity, with no sub-national geography and no estimation on realised arrears [15]; the companion note on green mortgage financing is descriptive on take-up, borrower characteristics and an efficiency-gap-by-income warning, with no credit-risk estimation [16]. Finally, the within-mains-gas sign disagreement we report in Section 5.4 has no counterpart anywhere in this literature.

Two claims are not available and are not made. First null in the green-credit genre is taken by Bell, Battisti and Guin [12]. Correction to a single-country consensus is false, because the Italian and United States legs of the consensus exist [8, 9]; the accurate description, and the one this paper uses throughout, is a consensus assembled from separate single-country studies on restricted, loan-level, lender-supplied data, never estimated under one specification, never on open data, and never with heating-fuel composition held fixed.

### 2.4 The estimand mismatch, stated up front

The incumbents estimate a borrower-level hazard of arrears or default conditional on income and loan to value. We estimate an area-level rate of severe distress conditional on the composition of an area's certificate stock, with a population offset. These are different quantities, and a null in ours cannot logically overturn a positive result in theirs. Aggregation can attenuate a household-level relationship, reverse it, or leave it intact, depending on how the exposure and the unobserved determinants of distress covary within areas, and no open register carries the joint distribution that would settle which.

What the area-level design can establish is a bound on a different and policy-relevant object: whether the gradient is detectable in open aggregate data at the scale the policy chain presumes, once fuel composition is held fixed. Section 4.5 attaches a minimum detectable effect to every null so that the bound is quantitative, and Section 5.7 reports positive controls so that the bound is credible. The residual threat that no amount of power addresses is ecological inference, and it is named here, in the abstract, and again in Section 6.1.

## 3 Data

### 3.1 Design and the five legs

The unit of analysis is the area by year. Each leg pairs a census-scale stock of energy certificates, aggregated to the finest open geography at which both sides exist, with a public statistic on a severe household-credit-distress margin at that same geography, plus a within-nation deprivation or income confound layer and a heating-fuel confound built from the register itself. Three legs clear all four requirements on fully open data with no registration and no account: England and Wales, Scotland and France. A fourth, the Netherlands, clears them on weaker terms, and the terms are stated rather than glossed: its label register requires a free personal key and is published under no open licence, it carries no heating-fuel field so its fuel control has to come from a separate statistical table, its exposure is a single cross-section, and its outcome is suppressed below counts of ten. It is reported as an analysis leg with those four qualifications attached wherever its numbers appear. One further leg, Ireland, clears one side and not the other and enters the paper as an audited finding rather than a gradient row. Table 1 records provenance, licence and analysis role for all five.

Table 1. Data provenance and analysis role by country leg. Certificate and outcome counts are the totals behind each estimation sample; areas is the number of clusters carried in estimation.

| Leg | Geography (areas) | Label side (certificates) | Distress outcome (count) | Confound layer | Licence and access | Role |
|---|---|---|---|---|---|---|
| England and Wales | Local authority (312) | Energy Performance of Buildings register, 23,568,263 [17] | Mortgage possession claims, 185,403 [18] | IMD 2019 (England) [19], WIMD 2019 (Wales) [20]; register main fuel; census TS054 households as offset [21] | OGL v3, open | Analysis leg |
| Scotland | Council area (32) | Scottish domestic EPC register, 1,328,715 [22] | Personal insolvencies, 94,127 [23] | SIMD 2020v2 [24]; register main fuel; published-rate-implied adult population as offset | OGL v3, open | Analysis leg |
| France | Departement (98) | ADEME DPE (dpe03existant), 14,769,467 [25] | Surendettement dossiers, 316,210 implied [13] | INSEE Filosofi 2021 median standard of living and poverty rate [26]; register main heating energy; Filosofi persons as offset | Licence Ouverte / Etalab 2.0, open, no registration | Analysis leg |
| Ireland | County (52 on the label side) | CSO domestic BER audits, 1,350,427 [27] | No sub-national machine-readable outcome exists; national over-ninety-day arrears 3.13 per cent [28]; Courts Service datasets carry no geography [29] | CSO county incomes | CC BY 4.0, open | Audited absent leg |
| Netherlands | Gemeente (286 in the estimation panel) | EP-Online complete file v20260701, 5,112,661 dwelling certificates in panel [30] | WSNP statutory debt-relief entries, 43,515 [31]; registered problem debts published only via a dashboard [32] | CBS 70072ned mean standardised household income and mean WOZ value; CBS 84948NED off-gas share; CBS private households as offset | Outcome CC BY 4.0; label side free personal key, no open licence | Analysis leg, qualified |

### 3.2 England and Wales

The label side is the Energy Performance of Buildings register for England and Wales, streamed in place and aggregated to local authority by lodgement year by band by seven main-fuel categories. The aggregate is 140,634 rows and sums to exactly 23,568,263 certificates, matching the tenure aggregate built for a companion study on the same register. The main-fuel vocabulary changes across successive RdSAP vintages, and the seven buckets used to absorb that are recorded in code and in the machine-readable results.

The outcome is mortgage possession claims by local authority from the Ministry of Justice's quarterly possession statistics, aggregated to the year, 185,403 claims across the estimation sample. The offset is Census 2021 households by lower-tier local authority. Deprivation is a within-nation percentile: the Index of Multiple Deprivation 2019 local-authority composite for England and the Welsh Index of Multiple Deprivation 2019 composite for Wales, built here from the small-area ranks for all 1,909 Welsh lower-layer output areas and matched to all twenty-two Welsh local authorities. The two indices are never compared across the border; the specification carries a nation indicator, and the percentile is computed within nation. Wales entering the deprivation layer is what makes this leg genuinely England and Wales rather than England alone, and a robustness cut in Section 5.6 reports the England-only estimate for comparison.

### 3.3 Scotland

The label side is the Scottish domestic EPC register, quarterly extracts covering register vintages 2016Q2 to 2026Q1, streamed in place to the same local authority by year by band by fuel shape, 1,328,715 certificates. Main fuel is missing on 9.7 per cent of Scottish certificates and the missingness concentrates in recent quarters, so fuel shares use known-fuel denominators. This measurement also corrects a Stage-0 figure of the present project: computed over four quarters including missing fuel, the Scottish mains-gas share appeared to be 22.6 per cent; computed correctly on known-fuel denominators over the whole register it is 76.9 per cent. The correction is recorded because it changes the interpretation of the Scottish fuel confound entirely.

The outcome is personal insolvencies by local authority from the Accountant in Bankruptcy's statutory debt solution statistics, extended across ten financial years from 2015-16 to 2024-25 for 320 authority-year cells and 94,127 insolvencies, of which 7,386 fall in 2024-25. The offset is the adult population implied by the published rates per 10,000 adults in the same tables, which keeps numerator and denominator internally consistent with the publication. Deprivation is the population-weighted share of an authority's datazones in the most-deprived quintile of the Scottish Index of Multiple Deprivation 2020 version 2, which joins the register's datazone field at 100 per cent across 6,976 datazones. The local-authority insolvency tables are annual only; the quarterly Scottish publications carry no local grain, which fixes the Scottish panel at ten annual observations per area.

### 3.4 France, with the original field names and their translation

The label side is the ADEME dpe03existant register of energy performance diagnostics for existing dwellings, pulled through the public aggregation interface with no registration. The pull returns 14,769,467 labelled post-July-2021 diagnostics that carry a departement code, distributed as 219,742 A, 727,613 B, 5,370,703 C, 4,607,535 D, 2,377,865 E, 933,210 F and 532,799 G. A departement-code audit closes the loose end left at Stage-0: Corsica's 2A and 2B codes join cleanly, and the three codes that do not correspond to metropolitan or overseas departements are Saint-Pierre-et-Miquelon (2 diagnostics), Saint-Martin (4) and Nouvelle-Caledonie (21), together 27 of 14.77 million, a share of 0.000002, recorded and excluded by design. The label by fuel by departement three-way, 3,863 cells, closes at 100.0 per cent against the per-label pulls.

The outcome is the Banque de France's surendettement typology, from the per-departement sheets in the regional annexes of the annual reports [13]. Three editions are machine-readable at departement grain on the public site and form the panel: 2022 (96 sheets, 102,884 dossiers implied nationally), 2023 (96 sheets, 101,960) and 2024 (101 sheets, 112,117). The 2022 and 2023 editions are metropolitan only. Pre-2022 departement annexes were not found in machine-readable form. The per-departement dossier count is implied from the published financial-debts row, dividing the number of case files concerned by their published share, the same construction validated at Stage-0. One sheet-name typographical error in the Banque de France workbook, Indre-et-Loir for Indre-et-Loire, is aliased in code.

The confound layer is INSEE's Filosofi 2021 localised social and fiscal income file, which supplies a median standard of living and a poverty rate for 98 of 101 departements; Guadeloupe, Guyane and Mayotte lack Filosofi values and drop from the 2024 cross-section only. The median of departement medians is 22,230 euros and departement poverty rates span 9.1 to 36.1 per cent.

Because the French sources are not in English, the original field names and their translations are recorded here as well as in the project manifest.

Table 2. French source fields, original name and translation as used in this paper.

| Original field | Translation as used here |
|---|---|
| etiquette_dpe | DPE energy label class, A to G |
| code_departement_ban | Departement code from the address-geocoded record |
| type_energie_principale_chauffage | Main heating energy carrier |
| date_etablissement_dpe | Certificate issue date |
| Nombre de dossiers traites | Number of over-indebtedness case files processed |
| Part des dossiers concernes | Share of case files concerned, per cent |
| Dettes financieres | Financial debts, the debt-category row used to imply total dossiers per departement |
| Encours des dettes | Outstanding debt balances |
| MED_SL, mediane du niveau de vie | Median equivalised disposable income, the median standard of living |
| PR_MD60, taux de pauvrete au seuil de 60 pour cent | Poverty rate at 60 per cent of median income |

The fifteen French heating-energy categories are mapped to the same seven buckets used for the two British registers. Mains gas is Gaz naturel; the off-gas categories comprise electricity in its two recorded forms, urban heat and cooling networks, domestic fuel oil, solid biomass in its five recorded forms, liquefied petroleum gas in its three, and unassigned. The full mapping is recorded in the machine-readable results.

### 3.5 Instrument scope, coverage and what the exposure is not

The exposure is the stock-as-lodged share of an area's certificates rated E or worse across the register's full window, which is 2012 to 2026 for England and Wales, 2016 to 2026 for Scotland, and post-July-2021 for France, where the method reform makes earlier diagnostics non-comparable and they are excluded rather than pooled silently. The exposure is therefore time-invariant within country, and the gradient is identified from cross-area variation with year fixed effects absorbing national time patterns. Nothing in this design is identified from within-area movement in the label distribution.

Three scope facts limit what the exposure represents and are carried into the discussion rather than the appendix. Certificates exist only for dwellings that have been transacted, newly let, newly built or subsidised, so the register is a selected flow accumulated into a stock and not a census of dwellings. Repeat certificates are counted as lodged. And the letter band is a modelled output with its own test-retest error, measured directly on these same two registers in a companion study which finds that 24.8 per cent of characteristics-identical short-interval English repeat pairs disagree after unrecorded renovation and re-certification selection are attacked, with an assumption-free renovation-proof floor of 3.5 per cent [33]; the independent English repeat-certificate literature reports that only 48 per cent of repeat pairs stay in band [34]. Section 6.2 treats the attenuation this implies as the leading referee objection to a null and answers it quantitatively.

### 3.6 The Netherlands, on weaker terms, and the one absent leg

Ireland has a rich label side and no outcome. The machine-readable annual-report datasets published on the Courts Service open data portal were downloaded and audited: their schema is jurisdiction by area of law by year by category, with no county or court-office dimension at all, so the county-grain possession outcome named at Stage-0 as a gate check does not exist in open form. The national rows for 2024 are 1,064 incoming and 299 resolved Circuit Court property possession matters and 71 incoming and 132 resolved in the High Court [29]. The Central Bank of Ireland's arrears statistics are national quarterly, with a 3.13 per cent over-ninety-day arrears rate on principal dwelling houses at 2025Q4, being 21,833 of 698,445 accounts [28]. The Irish leg therefore enters this paper as a county-grain label census of 1,350,427 audits across 52 counties and Dublin postal districts from 2009 to 2026, with the fuel dimension present in the same open cube [27], and a national-only outcome caveat. It contributes no gradient row.

The Netherlands enters as an analysis leg on terms weaker than the other three, and the terms are set out here so that its numbers can be discounted appropriately wherever they appear.

The outcome side is open but thin and censored. Entries into statutory debt restructuring by municipality and year are published as open data, but the national series has collapsed from 11,210 in 2015 to 1,225 in 2023 and 1,800 in 2024, and CBS suppresses counts below ten and rounds the rest to multiples of five, so municipal coverage falls from 266 municipalities in 2015 to 67 in 2023 and the missingness is correlated with municipality size [31]. The well-powered Dutch outcome, the 724,110 households with registered problem debts at 1 January 2025, is served through an interactive dashboard with no static machine-readable route found [32]. The estimation panel is what survives all of that: 1,388 municipality-years on 286 municipalities, carrying 43,515 entries.

The label side is now in hand, but on a free personal key rather than an anonymous route, and data.overheid.nl records the EP-Online webservice under no open licence [30], so the Dutch rows are analysed and reported as aggregates and derived statistics and are never redistributed. This leg therefore does not meet the fully-open standard the other three do, and a reader who requires that standard should read the matrix as three open legs plus one.

Two construction problems had to be solved and both are reported with their accuracy. First, EP-Online carries no heating-fuel field among its 42 columns. In every other leg the fuel variables are built from the certificate register itself, which is what makes the within-mains-gas exposure possible; here the off-gas control has to come from a separate CBS dwelling-stock table, and the within-gas exposure cannot be built at all, so those two rungs are not identified for this country and are not estimated. Second, the register carries no municipality field: the geography available is the BAG object identifier, whose first four digits are the municipality of first registration, so 121 pre-merger codes carry 503,140 certificates, 8.78 per cent of the total, under municipalities that no longer exist. No machine-readable open crosswalk exists to repair that; the CBS open-data catalogue returns one hit for herindeling, a 2000-2002 election table, and none for gemeentelijke indeling, and the Gebieden in Nederland series lists each year's live codes without any old-code to new-code mapping. We therefore use a register-internal rule, assigning a certificate on a defunct code to the modal live code among the certificates sharing its four-digit postcode district and never moving a certificate already on a live code, and we audit that rule on the population it does not touch: applied to the 5,228,989 certificates whose municipality is already known, it reproduces that municipality for 99.998 per cent of them. It resolves 484,315 of the 503,140 defunct-code certificates, leaving 0.33 per cent of all certificates unresolved.

Ireland remains the one leg that cannot supply a gradient row at all, for the reason given above.

## 4 Method

### 4.1 The statistic, named before the attack

The abstract-carrying statistic was fixed in code before any control was added and before any attack rung ran. It is the area-level label-to-distress gradient, expressed as the severe-distress rate ratio per plus ten percentage points of the area share of certificates rated E or worse, estimated by Poisson quasi-maximum likelihood with a log link, year fixed effects, a log population or household offset and standard errors clustered by area, with one number per country and an inverse-variance pool of the per-country log rate ratios. The pre-specified attack order was heating-fuel and off-grid composition first, deprivation and income conditioning second.

### 4.2 The per-country estimator

Let $y_{at}$ be the count of severe-distress events in area $a$ in year $t$, let $n_{at}$ be the offset population, being census households for England and Wales, published-rate-implied adults for Scotland and Filosofi persons for France, and let $s_a \in [0,1]$ be the area share of certificates rated E or worse. Write the exposure in units of ten percentage points as $\tilde{s}_a = 10\,s_a$. The estimating equation is

$$\mathbb{E}\big[y_{at} \mid \tilde{s}_a, \mathbf{x}_{at}\big] \;=\; n_{at}\exp\!\big(\alpha + \beta\,\tilde{s}_a + \mathbf{x}_{at}'\boldsymbol{\gamma} + \delta_t\big),$$

with $\delta_t$ a full set of year fixed effects and $\mathbf{x}_{at}$ the rung-specific control vector defined in Section 4.4. The reported statistic is the rate ratio

$$\mathrm{RR}_{10} \;=\; \exp(\beta),$$

the multiplicative change in the severe-distress rate associated with a ten-percentage-point higher share of E-or-worse certificates, holding the rung's controls and the year fixed.

Estimation is by quasi-maximum likelihood: the Poisson family fixes the mean model, and inference does not lean on equidispersion, because the variance is estimated by the cluster-robust sandwich

$$\widehat{\mathbf{V}} \;=\; \big(\mathbf{X}'\mathbf{W}\mathbf{X}\big)^{-1}\left(\sum_{a=1}^{A} \mathbf{X}_a'\hat{\mathbf{u}}_a\hat{\mathbf{u}}_a'\mathbf{X}_a\right)\big(\mathbf{X}'\mathbf{W}\mathbf{X}\big)^{-1},$$

with clusters at the area, $\mathbf{W}$ the working weights and $\hat{\mathbf{u}}_a$ the stacked score contributions of area $a$. Poisson quasi-maximum likelihood point estimates are consistent under the stated mean model whether or not the counts are equidispersed, which is why it, rather than the negative binomial named in the project specification, carries the main results; the negative-binomial variant is deferred. Scotland has only thirty-two clusters and its intervals should be read with that in mind. France has three outcome years, so its time dimension is thin.

### 4.3 Cross-country pooling, and why it is a replication table

The countries are pooled only by meta-analysis of the per-country log rate ratios, never by a regression that stacks their rows. The outcomes are institutionally different objects: a secured-credit court margin in England and Wales, a statutory debt-relief margin in Scotland, an administrative over-indebtedness filing in France, and a statutory debt-restructuring entry in the Netherlands. The claim tested is replication of sign and of robustness pattern, never equality of magnitude, and a stacked regression would silently assert the latter.

With $\hat\beta_c$ and $\widehat{\mathrm{se}}_c$ the per-country estimates and weights $w_c = \widehat{\mathrm{se}}_c^{-2}$, the fixed-effect pool is

$$\hat\beta_{\mathrm{FE}} \;=\; \frac{\sum_c w_c \hat\beta_c}{\sum_c w_c}, \qquad \widehat{\mathrm{se}}_{\mathrm{FE}} \;=\; \Big(\textstyle\sum_c w_c\Big)^{-1/2},$$

and the heterogeneity statistics are

$$Q \;=\; \sum_c w_c\big(\hat\beta_c - \hat\beta_{\mathrm{FE}}\big)^2, \qquad \hat\tau^2 \;=\; \max\!\left(0,\; \frac{Q-(k-1)}{\sum_c w_c - \sum_c w_c^2 \big/ \sum_c w_c}\right), \qquad I^2 \;=\; \max\!\left(0,\; \frac{Q-(k-1)}{Q}\right),$$

with the DerSimonian and Laird random-effects pool obtained by reweighting on $\big(\widehat{\mathrm{se}}_c^2 + \hat\tau^2\big)^{-1}$. Where $I^2$ is large the fixed-effect pool is reported for completeness but is not the object of interest; the random-effects pool and the per-country rows are.

### 4.4 The rungs of the attack

Six rungs are estimated per country, identically defined in all four, except that the two within-gas rungs are not identified for the Netherlands and are estimated for three countries only.

S0, year fixed effects only, is the pre-specified headline. A1 adds the area off-gas certificate share, defined as one minus the share of known-fuel certificates recorded as mains gas, and is the fuel attack. A2 adds the deprivation or income layer instead: the within-nation deprivation percentile for England and Wales, the most-deprived-quintile datazone share for Scotland, the standardised median standard of living together with the standardised poverty rate for France, and the standardised mean standardised household income together with the standardised mean property value for the Netherlands. S3 adds both confound layers and is the conditional gradient. Two further rungs change the exposure rather than the controls: the within-mains-gas rung recomputes the E-or-worse share using mains-gas certificates only, so that fuel is held fixed by construction and the remaining label variation is fabric variation, and it is reported both alone and with both confound layers.

The within-gas exposure is computed only where an area has at least one hundred mains-gas certificates, which drops one English or Welsh authority and two Scottish island authorities from that rung alone, taking Scotland from 320 area-years on 32 areas to 300 on 30. The three island authorities with no mains-gas stock at all, Orkney, Shetland and the Western Isles, are retained in every main sample by construction: requiring the gas-stratum exposure throughout would have silently deleted exactly the areas that carry the confound under attack. To separate a sample effect from an exposure-definition effect, a further rung estimates the all-fuel exposure on the gas-restricted sample.

Deprivation conditioners are slow-moving stocks held fixed across outcome years, because time-varying deprivation is not available open at these grains. The English and Welsh indices are used only within nation, never across the border. The Dutch exposure is likewise a single cross-section, because the register publishes only current labels and purges superseded ones, so there is no Dutch label history to vary by year and the year fixed effects carry all Dutch time variation.

### 4.5 Minimum detectable effects, the least-favourable cut and the positive controls

Every null in this paper carries a minimum detectable effect, so that no gradient is a statement with a size attached. At five per cent two-sided significance and eighty per cent power, the smallest rate ratio a rung could have detected is

$$\mathrm{RR}^{\mathrm{MDE}}_{80} \;=\; \exp\!\big(2.8\,\widehat{\mathrm{se}}\big),$$

using the standard $z_{1-\alpha/2} + z_{1-\gamma} = 1.96 + 0.84$ constant and the rung's own cluster-robust standard error.

The project's standing reporting rule is that where robustness cuts give a range, the abstract quotes the least-favourable cut rather than the most flattering one. For a paper testing whether a positive gradient replicates, the least-favourable cut is the lowest conditional estimate that any pre-specified robustness restriction produces for that country. Those cuts are identified in Section 5.6 and are the numbers the abstract carries.

Finally, the design carries positive controls. On the same rows, with the same estimator and the same offset, the deprivation or income conditioner is promoted from control to exposure. If those coefficients fire, the outcome data are demonstrably capable of carrying an area-level gradient, and a null on the label exposure is a statement about the label and not about the data.

### 4.6 Samples and determinism

The estimation samples were fixed before any attack rung ran: 3,424 local-authority-years on 312 local authorities for England and Wales, 2015 to 2025; 320 council-area-years on all 32 Scottish council areas, financial years 2015-16 to 2024-25; 290 departement-years on 98 departements across the three surendettement editions. The Netherlands was added after those three were fixed and carries 1,388 municipality-years on 286 municipalities from 2015 to 2024, estimated by the same function on the same rung definitions. The rare-event rule that would trigger Wilson intervals is not reached anywhere, the smallest outcome cell being 37 dossiers. The pipeline is deterministic with a seed fixed at zero and nothing stochastic beyond it; the two analysis scripts re-run in about two minutes and reproduced identical figures on a second run, and the register streams re-run in about five minutes combined.

## 5 Results

### 5.1 There is no unconditional gradient in any country

Before any model, the descriptive contrast points the wrong way for the consensus. Comparing the top and bottom quintiles of areas by E-or-worse share, the severe-distress rate ratio is 0.949 in England and Wales, 0.785 in Scotland and 1.081 in France. Two of the three descriptive comparisons are negative.

The pre-specified statistic agrees. At the year-fixed-effects-only rung the gradient is 0.949 (95 per cent CI 0.866 to 1.041, p 0.270) in England and Wales, 0.910 (0.817 to 1.015, p 0.090) in Scotland 1.031 (0.940 to 1.130, p 0.517) in France and 1.209 (0.909 to 1.609, p 0.192) in the Netherlands, pooling to 0.976 (0.924 to 1.031) with $I^2$ 0.45. Areas full of E-to-G rated homes do not carry more possession claims, more personal insolvencies, more over-indebtedness filings or more statutory debt-restructuring entries. The minimum detectable rate ratios at this rung are 1.141, 1.167, 1.141 and 1.504, so a gradient of the magnitude the policy chain presumes would have been visible in the three well-powered legs.

### 5.2 The pre-specified attack, and its outcome

The attack was then run in the pre-specified order, fuel first. Table 3 is the complete ladder, with the same rows estimated identically in each country.

Table 3. The attack ladder. Rate ratio per plus ten percentage points of E-or-worse certificate share, with 95 per cent confidence intervals; pooled columns are inverse-variance meta-analyses of the per-country log rate ratios, never a stacked regression.

| Rung | England and Wales | Scotland | France | Netherlands | Pooled FE | Pooled RE | I-squared |
|---|---|---|---|---|---|---|---|
| S0 year FE only | 0.949 [0.866, 1.041] | 0.910 [0.817, 1.015] | 1.031 [0.940, 1.130] | 1.209 [0.909, 1.609] | 0.976 [0.924, 1.031] | 0.980 [0.905, 1.061] | 0.45 |
| A1 plus off-gas share (fuel attack) | 1.198 [1.090, 1.318] | 0.984 [0.782, 1.239] | 1.020 [0.931, 1.117] | 1.222 [0.947, 1.577] | 1.100 [1.034, 1.169] | 1.100 [0.984, 1.230] | 0.59 |
| A2 plus deprivation or income only | 0.964 [0.897, 1.036] | 0.958 [0.821, 1.118] | 1.066 [1.007, 1.127] | 1.104 [0.858, 1.421] | 1.023 [0.980, 1.066] | 1.014 [0.946, 1.087] | 0.47 |
| S3 both confounds (conditional gradient) | 1.114 [1.041, 1.192] | 1.118 [0.813, 1.536] | 1.052 [0.994, 1.113] | 1.107 [0.882, 1.389] | 1.079 [1.034, 1.125] | 1.079 [1.034, 1.125] | 0.00 |
| Within-mains-gas exposure | 1.481 [1.370, 1.600] | 0.604 [0.432, 0.843] | 1.044 [0.926, 1.177] | not identified | 1.298 [1.218, 1.384] | 1.014 [0.700, 1.471] | 0.95 |
| Within-gas plus both confounds | 1.211 [1.126, 1.303] | 0.674 [0.449, 1.013] | 1.076 [1.013, 1.144] | not identified | 1.122 [1.072, 1.175] | 1.081 [0.934, 1.251] | 0.83 |

The two within-gas rungs are three-country pools, because they require heating fuel at certificate level and the Dutch register publishes no fuel field. The first four rungs are four-country pools.

The recorded verdict on the attack is that the headline was weakened drastically, and in a specific way that matters more than the label: the fuel attack did not merely dent the headline, it reversed its sign. Holding off-grid composition fixed turns a null-to-negative unconditional association into a positive conditional one, pooled 1.078 (1.032 to 1.125) with zero measured heterogeneity at that rung. A reader who stopped there would report a confirmed gradient.

The rest of the ladder is why that reading does not survive. The conditional gradient is statistically positive in one country of four, England and Wales at 1.114 (1.041 to 1.192, p 0.0018). Scotland is null at 1.118 with an interval from 0.813 to 1.536 and a minimum detectable rate ratio of 1.575, so the Scottish design cannot rule out even a large gradient and its point estimate is sign-unstable across rungs. France is null at 1.052 (0.994 to 1.113, p 0.079) with a minimum detectable rate ratio of 1.084, which is tight enough to rule out a French conditional gradient above about eight per cent per ten percentage points. The Netherlands is null at 1.107 (0.882 to 1.389, p 0.381) with a minimum detectable rate ratio of 1.383, so it agrees with the null in direction but resolves only gradients above roughly thirty-eight per cent per ten percentage points and cannot on its own rule out one of the English size. Read as a replication of the green-credit-risk consensus, the matrix returns one of four, and the three countries with no published label-credit result of their own supply nulls rather than first confirmations.

The Dutch leg also isolates the confounder rather than the gradient, and this is the clearest single piece of evidence in the paper about what the fuel correction actually is. In England and Wales the off-gas control moves the estimate from 0.949 to 1.198 and reverses its sign; in the Netherlands it moves it from 1.209 to 1.222, which is nothing at all. The reason is in the exposure to the confounder rather than in the outcome: the median Dutch municipality has 2.97 per cent of its dwellings off gas altogether, against 16.1 per cent in England and Wales, 18.7 in Scotland and 62.9 in France. A confounder cannot confound where it does not vary. The size of the fuel correction is therefore a property of the national heating stock and is predictable in advance from it, which converts what could look like an unstable specification choice into a structural fact about where the correction is needed.

### 5.3 The whole of the action is fuel composition; deprivation alone does nothing

The two confounds are not symmetric, and the asymmetry is the single most transferable result in this paper, because it is a fact about the incumbent specification rather than about our data.

In England and Wales, conditioning on deprivation alone leaves the gradient at 0.964 (0.897 to 1.036), statistically indistinguishable from the unconditional 0.949 and from one. Conditioning on off-gas share alone flips it to 1.198 (1.090 to 1.318). In the pooled row the same asymmetry holds: fuel alone reaches 1.093 while deprivation alone reaches 1.020, an interval that contains one. The mechanism is visible in the exposure itself. Off-grid areas have poor labels and low measured distress on these margins, because they are rural, owner-occupied and older-householder areas; median off-gas certificate shares are 16.1 per cent in England and Wales, 18.7 per cent in Scotland and 62.9 per cent in France. The off-gas share is negatively associated with the outcome and positively associated with the exposure, so omitting it biases the label coefficient downwards, and the omission is large enough to reverse the sign.

The consequence for the literature is direct. Deprivation, income and loan to value are the field defaults; heating fuel is conditioned on nowhere. A study of this exposure that conditions on deprivation but not on fuel mix would, on these three registers, have reported the unconditional null or worse. That is not an argument that the incumbent loan-level results are wrong, since their estimand differs and their controls include borrower attributes we cannot see. It is an argument that fuel composition is a first-order omitted variable in this exposure, and that it has never been reported.

### 5.4 The within-fuel gradient disagrees in sign across countries

The cleanest version of the claim under test restricts the exposure to mains-gas-heated dwellings. Fuel is then held fixed by construction, the meter is the same, and the remaining label variation is fabric variation. This is the specification a physical bills-transmission story predicts should be strongest, and it is where the replication dies hardest.

The within-gas gradients are 1.481 (1.370 to 1.600) in England and Wales, 0.604 (0.432 to 0.843) in Scotland and 1.044 (0.926 to 1.177) in France. $I^2$ across the three is 0.95, with $Q$ 43.9 on two degrees of freedom. The fixed-effect pool is 1.298 and the random-effects pool is 1.014 (0.700 to 1.471); the two poolings do not agree on the direction of the evidence, which is the correct diagnostic reading of that much heterogeneity rather than a defect of the estimator. Adding both confound layers narrows the disagreement without resolving it: 1.211 in England and Wales, 0.674 in Scotland, 1.076 in France, random-effects pool 1.081 (0.934 to 1.251), which contains one.

The Scottish reversal is not fragile noise. It survives both confounds at 0.674 (0.449 to 1.013, p 0.058), and it has a legible geography: the gas-stock E-or-worse share is highest in Aberdeen City and Aberdeenshire, areas with high oil-industry incomes and below-median insolvency rates. The England and Wales jump is also not a sample effect. Estimating the all-fuel exposure on the same gas-restricted sample returns 0.949 (0.866 to 1.041), identical to the full-sample headline, so the move from 0.949 to 1.481 is entirely a change in what the exposure measures and not a change in which areas are measured.

Whatever the England and Wales within-gas gradient is measuring, it is not a portable physical fact about inefficient dwellings. A physical mechanism operating through bills should not change sign between Great Britain's two neighbouring national markets, which share a wholesale gas price, a supplier set and a regulator.

### 5.5 The crisis flattened the one national gradient rather than steepening it

The third research question asked whether the 2021 to 2024 energy-price crisis steepened the gradient, as a bills-transmission story predicts. The answer is the reverse of the prior.

In England and Wales the conditional gradient is 1.175 (1.100 to 1.255, p 1.5e-06) before 2022 and 1.024 (0.944 to 1.110, p 0.575) in 2022 to 2025, when household energy bills were at their maximum. In Scotland the same split gives 1.119 (0.817 to 1.532) before 2022 and 1.113 (0.792 to 1.562) after, both null and both with minimum detectable rate ratios above 1.56, so Scotland is uninformative on this question rather than contradictory. If label-linked bill exposure drove household credit distress, 2022 to 2025 is exactly when the gradient should have been steepest. Instead the one national gradient in the data flattened to null, in a period when possession volumes recovered from their pandemic suppression and the Mortgage Charter re-timed claims. The gradient the design does find in England and Wales is a pre-crisis, possession-margin object, and that sits awkwardly with the mechanism usually invoked to explain it.

### 5.6 No country survives its least-favourable cut

Under the standing reporting rule, each country's headline is the least favourable conditional estimate any pre-specified robustness restriction produces. Table 4 collects them.

Table 4. Least-favourable conditional cut per country, with minimum detectable effect at eighty per cent power.

| Country | Least-favourable conditional cut | RR per 10pp | 95 per cent CI | MDE (80 per cent power) |
|---|---|---:|---|---:|
| England and Wales | 2022 to 2025 crisis window, S3 | 1.024 | [0.944, 1.110] | 1.123 |
| Scotland | Within-gas plus both confounds | 0.674 | [0.449, 1.013] | 1.789 |
| France | 2024 edition only, S3 | 1.047 | [0.982, 1.117] | 1.096 |
| Netherlands | 2022 to 2024 window, S3 | 0.941 | [0.611, 1.450] | 1.853 |

None of the four is distinguishable from one. Two further cuts are reported for completeness and neither rescues the matrix. Restricting England and Wales to England alone, which removes the Welsh authorities and their separate deprivation index, gives 1.106 (1.029 to 1.190) on 3,182 authority-years across 290 authorities, statistically indistinguishable from the 1.114 of the full leg, so the Welsh addition is not doing the work. The pooled within-gas conditional rung under random effects, the pooling that respects the measured heterogeneity, is 1.081 (0.934 to 1.251), also null.

The one-sentence statement the data supports is therefore this. On fully open registers at census scale, the energy-label to credit-distress gradient that underwrites green mortgage pricing is invisible unconditionally, appears only once heating-fuel composition is held fixed, and then replicates in one country of four, in one period only, with the within-fuel version disagreeing in sign across the countries where it can be built at all.

### 5.7 Positive controls: the design detects gradients where they exist

A null label gradient would be uninformative if the outcome data were too noisy to carry any area-level gradient at all. They are not, and the demonstration is run on the same rows with the same estimator and the same offsets.

In England and Wales, promoting the within-nation deprivation percentile from control to exposure gives a coefficient of 0.712 with a standard error of 0.051 and a p-value of 3e-44, a rate ratio of 2.04 across the full range of the percentile. Possession claims rise about two-fold from the least to the most deprived end of the distribution, which is what the incumbent aggregate model of United Kingdom mortgage arrears and possessions, a model that contains no energy variable whatsoever, is built to capture [35].

In France, the departement median standard of living carries a coefficient of $-0.129$ with a p-value of 1e-05, a rate ratio of 0.879 per standard deviation, so surendettement dossiers fall by about twelve per cent per standard deviation of income. Poverty alone gives a rate ratio of 1.080 per standard deviation (p 0.044), but poverty carries nothing once income is held fixed (rate ratio 0.999, p 0.97). The French over-indebtedness geography is income-shaped rather than poverty-shaped, which is itself a finding about that institution and one the Banque de France's own descriptive typology is consistent with [13].

In Scotland the positive control is directionally right but not powered: the coefficient on the most-deprived-quintile datazone share is 0.599, a rate ratio of 1.82 per unit of share, with a p-value of 0.13 on 32 clusters. Scotland is the leg where the honest statement is that the design has limited power on any exposure, which is why its minimum detectable effects are reported alongside every Scottish null in this paper.

Two of three positive controls fire decisively on the same data, in the same specification, in which the label exposure returns nothing. That is what converts the label result from we could not see it into it is not there at the size the consensus implies, at these minimum detectable effects.

## 6 Discussion

### 6.1 What this null does and does not overturn

The result must be read against the estimand. The incumbent studies estimate a borrower-level hazard of arrears or default, conditional on income and loan to value, on restricted loan books [5, 6, 7, 8, 9]. We estimate an area-level rate of severe distress conditional on the composition of an area's certificate stock, with a population offset and cluster-robust inference. A null in ours cannot overturn a positive result in theirs, and this paper does not assert that it does. Ecological inference runs in both directions: an area-level null is consistent with a household-level gradient that averages away, and it is equally consistent with a household-level gradient that never existed and was proxying for something the loan-level controls did not capture.

What the design does establish is a bound of independent policy interest. At minimum detectable rate ratios of 1.123 in England and Wales, 1.096 in France, 1.789 in Scotland and 1.853 in the Netherlands, a gradient of the size the policy chain presumes is not detectable in open aggregate data once heating-fuel composition is held fixed, in four countries and on four distress margins, while the same data carry a two-fold deprivation gradient in England and Wales, a strongly significant income gradient in France and a Dutch income gradient of 0.604 per standard deviation at p 4e-13. Two of those four minimum detectable effects are tight. The Scottish and Dutch ones are not, and those rows should be read as uninformative on magnitude rather than as evidence of absence, except in the Scottish within-gas rung, where the point estimate is not merely null but on the other side of one.

A second boundary matters as much. The exposure is identified from cross-area variation, because the certificate stock share is time-invariant within country. Nothing here is identified from a change in an area's label distribution, so this is not an event study and cannot speak to what happens when a dwelling or an area is upgraded.

### 6.2 The attenuation objection, answered rather than deferred

The readiest referee explanation for a null in this literature is classical measurement error in the exposure, which attenuates a gradient towards one. The exposure is built from a modelled letter band with documented test-retest error: only 48 per cent of England and Wales repeat certificate pairs stay in band, with 33 per cent moving up and 19 per cent down [34], and a companion measurement study on these same two registers finds a 24.8 per cent disagreement rate among characteristics-identical short-interval English repeat pairs after attacking unrecorded renovation and re-certification selection, with a renovation-proof floor of 3.5 per cent that no assumption can remove [33]. The objection is real and we do not dismiss it.

Three features of the design answer it. First, the exposure is an area aggregate over tens of thousands of certificates per area, with a median of 41,838 certificates per English or Welsh local authority. Classical independent measurement error at the certificate level averages down in the share, so the attenuation at area level is far smaller than the certificate-level disagreement rate suggests; what does not average away is any systematic assessor or vintage effect correlated with geography, and that is a bias of unknown sign rather than an attenuation towards one. Second, the same exposure construction, on the same rows, sits in regressions that recover a two-fold deprivation gradient and a highly significant French income gradient, so the panel is not so noisy that gradients cannot be recovered from it. Third, and most directly, attenuation cannot explain the result that does the most damage to the consensus: attenuation shrinks estimates towards one, it does not make them disagree in sign across countries, and it does not make an England and Wales within-gas gradient of 1.481 sit beside a Scottish one of 0.604 estimated on the identical specification.

### 6.3 Fuel composition is the finding the literature can use immediately

The most portable result here is not the null. It is the demonstration that the entire apparent gradient in this exposure is heating-fuel composition, and that the standard control set does not touch it.

Off-grid dwellings are badly labelled almost by construction, because the rating penalises the carrier as well as the fabric, and off-grid areas are rural, owner-occupied and older-householder areas whose measured severe-distress rates on court and statutory margins are low. That produces a negative unconditional association strong enough to swamp any positive one, and it is invisible to a deprivation control. In France, where the median departement has 62.9 per cent of its certificates off mains gas, the composition problem is not a rural edge case; it is the modal situation.

Two operational implications follow for anyone estimating this relationship. Heating fuel belongs in the specification of any label-to-credit study, at loan level as well as at area level, and its absence should be treated as a specification defect rather than a robustness footnote. And where fuel is held fixed and the label still moves, the sign is not stable across countries, which is a warning that the surviving variation is capturing something local rather than something physical.

### 6.4 What the England and Wales gradient probably is

One national gradient survives the conditional rung, and honesty requires characterising it rather than discarding it. It is a possession-margin association in one jurisdiction that is positive before 2022, null during the energy-price crisis, and strongest in the within-gas exposure where a bills story would predict it. That last pattern is the one piece of evidence in the paper that points towards the consensus mechanism. Against it stand three facts: the association disappears exactly when bills peak, its within-gas counterpart in the neighbouring Scottish market is on the other side of one, and its least-favourable cut is 1.024.

The reading we prefer, and cannot prove with open data, is within-authority sorting: older, less efficient housing within an English or Welsh local authority is occupied by more financially fragile owner-occupiers, and possession claims track the household rather than the fabric. No open register carries the joint distribution of dwelling efficiency and household finances at sub-authority grain, so this remains an interpretation and is labelled as one. It is also directly testable by anyone holding the loan-level data the incumbents used, by adding the heating-fuel field their registers already contain.

### 6.5 Policy implications

The policy chain that runs from four national loan-level studies to a European prudential argument [2, 3, 4] and to priced green mortgage products [1] is carrying more weight than the evidence base can bear in one specific respect: the relationship has never been shown to hold under one specification in more than one country, on data anyone can check, with the composition of heating fuel held fixed. On the open evidence assembled here it does not.

Three concrete implications follow. First, a risk differential justified by the label should not be assumed to transfer across jurisdictions. The within-gas sign disagreement between two neighbouring national markets that share a wholesale gas price, a supplier set and a regulator is the sharpest available demonstration that transfer is not automatic. Second, where a differential is priced, the fuel carrier should be priced separately from the fabric, because the label bundles them and the bundling is what produces the unconditional negative association. Third, prudential use of the label should be accompanied by a measurement statement: the instrument has a documented test-retest error [33, 34], and any capital treatment keyed to a band boundary inherits that error at the boundary.

None of this argues against energy efficiency policy, which rests on bills, emissions and comfort rather than on credit risk. It argues against using an unreplicated credit-risk differential as the justification for it.

### 6.6 Limits

The design is area-level and every estimate is associational; ecological inference is the named residual threat and no household-level claim is made. The three outcomes are institutionally different margins and the paper tests replication of sign and robustness pattern, never equality of magnitude. Certificates cover a selected flow of transacted, let, new and subsidised dwellings rather than the standing stock, and repeat certificates are counted as lodged. The exposure is time-invariant within country, so the gradient is a cross-sectional object with year fixed effects and not a within-area change. Deprivation and income conditioners are slow-moving stocks held fixed across outcome years, because time-varying versions are not open at these grains. Scotland has 32 clusters and France has three outcome years, and both thinness limits are carried in the reported intervals and minimum detectable effects rather than argued away. The French dossier count is implied from a published share, following the construction validated at Stage-0, and the 2022 and 2023 editions are metropolitan only. Scottish main fuel is missing on 9.7 per cent of certificates, with the missingness concentrated in recent quarters, and fuel shares therefore use known-fuel denominators. The negative-binomial variant named in the project specification is deferred; Poisson quasi-maximum likelihood point estimates are consistent under the same mean model and the clustered sandwich does not lean on equidispersion. The design cannot distinguish a within-gas England and Wales gradient driven by dwelling fabric from one driven by unobserved within-authority sorting, and it can say nothing about arrears short of court or statutory action. The Dutch leg carries four qualifications of its own, all in Section 3.6: its register is behind a free personal key and under no open licence, its fuel control is external because the register carries no fuel field, so that its two within-gas rungs are not identified; its exposure is a single cross-section; and its outcome is suppressed below counts of ten, which thins municipal coverage from 266 municipalities in 2015 to 67 in 2023. Its municipality assignment also rests on a register-internal postcode rule rather than an official crosswalk, because no machine-readable open crosswalk exists; the rule reproduces the known municipality for 99.998 per cent of the certificates whose municipality is already known, and 0.33 per cent of certificates remain unassigned. Finally, the matrix has four legs and not five: the Irish sub-national outcome does not exist in machine-readable form, and that absence is audited in Section 3.6 rather than assumed.

## 7 Conclusion

We ran one specification across four national registers to ask whether the energy-label to credit-distress gradient that underwrites green mortgage pricing replicates. Unconditionally it does not exist: the pooled gradient is 0.976 per ten percentage points of E-or-worse certificate share. The pre-specified attack, ordered fuel first, reversed that sign rather than denting it, lifting the pooled conditional gradient to 1.079 and the England and Wales gradient to 1.114, which shows that heating-fuel composition, not deprivation, is the whole of the action in this exposure and that the field's default control set does not remove it.

The replication still fails. One country of four has a statistically positive conditional gradient; the within-mains-gas gradient, the cleanest version of the claim, disagrees in sign across the countries where it can be built at all, at an $I^2$ of 0.95; the England and Wales gradient is null in the energy-price crisis window in which a bills mechanism predicts it should peak; and no country survives its least-favourable cut, at 1.024 in England and Wales, 0.674 in Scotland, 1.047 in France and 0.941 in the Netherlands, with minimum detectable rate ratios of 1.123, 1.789, 1.096 and 1.853. The Netherlands, the jurisdiction of the incumbent consensus's second-largest study, agrees with the null at area level, and it also shows that the fuel correction is large only where off-grid heating is common: the median Dutch municipality has 2.97 per cent of dwellings off gas and the correction there is nil. The same rows, the same estimator and the same offsets recover a two-fold deprivation gradient in England and Wales, a strongly significant income gradient in France and a Dutch income gradient of 0.604 per standard deviation, so the null is informative rather than underpowered.

This is not a refutation of the loan-level literature, and it is not the first null in the genre. It is the first cross-country test of the association on realised severe distress from open registers, the first evidence of any kind for France, and a specification result the loan-level literature can act on immediately: put heating fuel in the model. Until the relationship is shown to hold under one specification, in more than one country, on data that can be checked, with fuel held fixed, the prudential and pricing use of a label-linked credit differential is resting on an object that three census-scale open registers cannot see.

## References

[1] Fatouh, M., Guin, B., and Unal, H. (2026). Product innovation in the UK mortgage market: the case of green mortgages. Bank of England Staff Working Paper No. 1,167, 16 January 2026. https://www.bankofengland.co.uk/working-paper/2026/product-innovation-in-the-uk-mortgage-market-the-case-of-green-mortgages

[2] EEFIG (Energy Efficiency Financial Institutions Group) (2022). The quantitative relationship between energy efficiency improvements and lower probability of default of associated loans and increased value of the underlying assets. CINEA / European Commission, 6 July 2022.

[3] Zancanella, P., Bertoldi, P., and Boza-Kiss, B. (2018). Energy efficiency, the value of buildings and the payment default risk. EUR 29471 EN, JRC113215, Publications Office of the European Union, Luxembourg. https://doi.org/10.2760/267367

[4] European Banking Authority (2023). Report on the role of environmental and social risks in the prudential framework. EBA/REP/2023/34, 12 October 2023.

[5] Guin, B., Korhonen, P., and Moktan, S. (2022). Risk differentials between green and brown assets? Economics Letters, 213, 110320. https://doi.org/10.1016/j.econlet.2022.110320

[6] Guin, B., and Korhonen, P. (2020). Does energy efficiency predict mortgage performance? Bank of England Staff Working Paper No. 852, 31 January 2020. https://www.bankofengland.co.uk/working-paper/2020/does-energy-efficiency-predict-mortgage-performance

[7] Billio, M., Costola, M., Pelizzon, L., and Riedel, M. (2022). Buildings' Energy Efficiency and the Probability of Mortgage Default: The Dutch Case. Journal of Real Estate Finance and Economics, 65(3), 419-450. https://doi.org/10.1007/s11146-021-09838-0

[8] Billio, M., Costola, M., Pelizzon, L., and Riedel, M. (2022). Creditworthiness and buildings' energy efficiency in the Italian mortgage market. SAFE Working Paper Series No. 352, Leibniz Institute for Financial Research SAFE. SSRN abstract 4149430.

[9] Kaza, N., Quercia, R. G., and Tian, C. Y. (2014). Home Energy Efficiency and Mortgage Risks. Cityscape, 16(1), 279-298. SSRN abstract 2416949.

[10] Zhane, K. (2026). Does the Label Lie? Modelled Energy Ratings, Metered Reality, and the Measurement Base of Green Credit. Companion working paper (UK12), PhD-by-publication programme.

[11] Zhane, K. (2026). Green Redlining or Rural Reality? Energy Performance, Deprivation, and the Geography of Mortgage Credit in England and Wales. Companion working paper (UK04), PhD-by-publication programme.

[12] Bell, J., Battisti, G., and Guin, B. (2023). The greening of lending: Evidence from banks' pricing of energy efficiency before climate-related regulation. Economics Letters, 230, 111212. https://doi.org/10.1016/j.econlet.2023.111212

[13] Banque de France (2025). Enquete typologique sur le surendettement des menages en 2024, fevrier 2025, with the regional annexes SUREN-2022, SUREN-2023 and SUREN-2024 carrying per-departement debt sheets. https://www.banque-france.fr/fr/publications-et-statistiques/statistiques/enquete-typologique-sur-le-surendettement-des-menages-en-2024

[14] Observatoire national de la precarite energetique (2025). Tableau de bord de la precarite energetique, edition novembre 2025. https://www.precarite-energie.org/wp-content/uploads/2025/11/onpe-tableau-de-bord-v12-compressed.pdf

[15] Adhikari, T., Carroll, J., and Lambert, D. (2023). An Estimate of Climate-Related Transition Risk in Irish Mortgage Lending. Central Bank of Ireland Financial Stability Note, Vol. 2023, No. 1, January 2023.

[16] Lambert, D., Lyons, P., and Carroll, J. (2023). Going Green: The Growth in Green Mortgage Financing in Ireland. Central Bank of Ireland Financial Stability Note, Vol. 2023, No. 4, April 2023.

[17] Ministry of Housing, Communities and Local Government. Energy Performance of Buildings Data: England and Wales, domestic certificate register bulk extract. Open Government Licence v3. https://epc.opendatacommunities.org

[18] Ministry of Justice. Mortgage and Landlord Possession Statistics, quarterly, county court possession actions by local authority. Open Government Licence v3. https://www.gov.uk/government/collections/mortgage-and-landlord-possession-statistics

[19] Ministry of Housing, Communities and Local Government (2019). English Indices of Deprivation 2019, local authority district summaries. Open Government Licence v3. https://www.gov.uk/government/statistics/english-indices-of-deprivation-2019

[20] Welsh Government (2019). Welsh Index of Multiple Deprivation 2019: index and domain ranks by small area. Open Government Licence v3. https://www.gov.wales/welsh-index-multiple-deprivation-full-index-update-ranks-2019

[21] Office for National Statistics (2022). Census 2021, table TS054 (tenure), households by lower-tier local authority, England and Wales. Open Government Licence v3.

[22] Scottish Government. Domestic Energy Performance Certificates, quarterly register extracts, 2016Q2 to 2026Q1. Open Government Licence v3. https://statistics.gov.scot/data/domestic-energy-performance-certificates

[23] Accountant in Bankruptcy (2025). Scottish Statutory Debt Solution Statistics 2024-25, annual tables by local authority. Open Government Licence v3. https://aib.gov.uk/statistics-and-reporting

[24] Scottish Government (2020). Scottish Index of Multiple Deprivation 2020 version 2, datazone ranks. Open Government Licence v3. https://www.gov.scot/collections/scottish-index-of-multiple-deprivation-2020/

[25] ADEME. Diagnostics de performance energetique pour les logements existants (dpe03existant), aggregation interface. Licence Ouverte / Etalab 2.0. https://data.ademe.fr/datasets/dpe03existant

[26] INSEE. Filosofi 2021: dispositif sur les revenus localises sociaux et fiscaux, indicateurs de distribution des revenus au niveau departemental et supra-communal. https://www.insee.fr/fr/statistiques/7756855

[27] Central Statistics Office (Ireland). Table EBA02: domestic Building Energy Ratings by county, year, rating band, dwelling type and main space heating fuel. CC BY 4.0. https://data.cso.ie/table/EBA02

[28] Central Bank of Ireland. Residential Mortgage Arrears and Repossessions Statistics, quarterly open data file, 2009Q3 to 2026Q1. https://opendata.centralbank.ie/dataset/residential-mortgage-arrears-and-repossession-statistics

[29] Courts Service of Ireland. Annual report datasets, 2017 to 2024 editions (jurisdiction by area of law by category; no geographic dimension). https://data.courts.ie

[30] Netherlands Enterprise Agency (RVO). EP-Online energy label register, complete file v20260701 (free personal API key required; recorded on data.overheid.nl under no open licence). https://www.ep-online.nl

[31] Statistics Netherlands (CBS). Table 84924NED: persons entering statutory debt restructuring (WSNP) by region and year, 1999 to 2024. CC BY 4.0. https://datasets.cbs.nl/odata/v1/CBS/84924NED

[32] Statistics Netherlands (CBS) (2025). Schuldenproblematiek in beeld: households with registered problematic debts, 1 January 2025 (interactive dashboard).

[33] Zhane, K. (2026). Reliable to a Band, Decisive at the Boundary: Repeat-Certificate Test-Retest Error in the England and Wales, French and Dutch Energy Registers. Companion working paper (UK35), PhD-by-publication programme.

[34] Crawley, J., Biddulph, P., Northrop, P. J., Wingfield, J., Oreszczyn, T., and Elwell, C. (2019). Quantifying the Measurement Error on England and Wales EPC Ratings. Energies, 12(18), 3523. https://doi.org/10.3390/en12183523

[35] Aron, J., and Muellbauer, J. (2016). Modelling and forecasting mortgage delinquency and foreclosure in the UK. Journal of Urban Economics, 94, 32-53. https://doi.org/10.1016/j.jue.2016.03.005

## Appendix

### A. Estimation samples and coverage

England and Wales: 3,424 local-authority-years on 312 local authorities, 2015 to 2025; 185,403 mortgage possession claims; 23,568,263 certificates behind the exposure, aggregated into 140,634 local authority by lodgement year by band by fuel rows across seven fuel categories; median 41,838 certificates per authority; median E-or-worse certificate share 14.2 per cent; median off-gas share 16.1 per cent.

Scotland: 320 council-area-years on all 32 council areas, financial years 2015-16 to 2024-25; 94,127 personal insolvencies, of which 7,386 in 2024-25; 1,328,715 certificates across 40 streamed quarterly files, register vintages 2016Q2 to 2026Q1; known-fuel share 90.3 per cent, of which 76.9 per cent mains gas; median off-gas share 18.7 per cent; the Scottish Index of Multiple Deprivation 2020 version 2 joins the register datazone field for all 6,976 datazones.

France: 290 departement-years on 98 departements across the 2022, 2023 and 2024 surendettement editions; 316,210 implied dossiers in the estimation sample; 14,769,467 post-July-2021 diagnostics; median off-gas share 62.9 per cent; Filosofi 2021 median of departement medians 22,230 euros, poverty rates from 9.1 to 36.1 per cent.

Netherlands: 1,388 gemeente-years on 286 municipalities, 2015 to 2024; 43,515 WSNP entries in the estimation sample; 5,112,661 dwelling certificates; median off-gas share 2.97 per cent; exposure from 0.07 to 24.23 per cent with a median of 10.64 against a national 10.40.

Smallest outcome cell across all four legs: 37 dossiers. The rare-event rule that would require Wilson intervals is not triggered anywhere.

### B. French code and panel audit

ADEME returns 104 departement-level codes. 101 join the departement register, including Corsica's 2A and 2B. The three that do not are Saint-Pierre-et-Miquelon (2 diagnostics), Saint-Martin (4) and Nouvelle-Caledonie (21), together 27 diagnostics, a share of $2 \times 10^{-6}$ of the register, excluded by design and recorded. The label by fuel by departement three-way comprises 3,863 cells and closes at 100.0 per cent against the per-label pulls. The surendettement panel is 96 matched departement sheets in the 2022 edition, 96 in 2023 and 101 in 2024, 293 cells in total, of which 290 carry both a population denominator and Filosofi conditioners; Guadeloupe, Guyane and Mayotte drop from the 2024 cross-section only.

### C. Estimator and conditioning notes

Poisson quasi-maximum likelihood with a log link, year fixed effects and a log offset; cluster-robust standard errors by area. Offsets: census households (England and Wales), published-rate-implied adult population (Scotland), Filosofi persons (France). Deprivation conditioning is within-nation percentile (Index of Multiple Deprivation 2019 for England and Welsh Index of Multiple Deprivation 2019 for Wales, never compared across the border), population-weighted most-deprived-quintile datazone share (Scotland), and standardised median standard of living together with the standardised poverty rate (France, 2021 vintage held fixed across the three outcome years). The within-gas exposure requires at least 100 mains-gas certificates in an area, which drops one England and Wales authority and two Scottish island authorities from that rung only, taking the Scottish rung to 300 area-years on 30 areas. Minimum detectable effects are computed as $\exp(2.8\,\widehat{\mathrm{se}})$ at five per cent two-sided significance and eighty per cent power.

### D. Reproduction

The pipeline runs as a fixed sequence of deterministic scripts: the England and Wales register stream to a local authority by year by band by fuel aggregate; the Scottish register stream, Accountant in Bankruptcy panel and Scottish Index of Multiple Deprivation composite; the Welsh Index of Multiple Deprivation local-authority composite; the French departement-code audit, label by fuel by departement pull, Filosofi conditioners and three-edition surendettement panel; the Irish courts and Central Statistics Office audit; the panel assembly and named statistic; and the pre-specified attack. A shared estimator module is imported by both analysis scripts so that every rung of the ladder runs the identical estimator. The seed is fixed at zero and nothing is stochastic beyond it. Machine-readable outputs are written one file per step, and the project results file is the single source of truth for every number reported above. The two analysis scripts re-run in about two minutes and reproduced identical figures on a second run; the register streams re-run in about five minutes combined. Data licences and download provenance, including original French field names and their translations, are recorded in the project data manifest. The released artefact is the harmonised area-level panel, aggregates only, together with the label and fuel crosswalks.
