# Europe's 2021-22 retail energy supplier failures: a harmonised six-jurisdiction census, and why cross-country failure incidence cannot be read off regime design
Target journal: Energy Policy (ladder: Utilities Policy, Energy Economics)
Manuscript type: Full-length research article, data and measurement
Status: Draft for submission, written to the true outcome of its own pre-specified test, which is OVERTURNED. All figures are produced by a deterministic seeded pipeline (SEED=0) on open, registration-free data and are frozen in the project results files; the cross-regime inference is exact over all 720 permutations of six regime labels. No hazard model is estimated in this paper; the Great Britain retailer-level hazard estimates discussed in Section 6 are the antecedent study's and are cited as prior results, not reproduced here as new evidence.

Kieran Zhane
Independent Author
kieranzhane@gmail.com

## Abstract

The 2021-22 European gas shock met retail electricity markets whose revenue rules differed by an order of magnitude in repricing lag, and suppliers failed under all of them. No harmonised cross-jurisdiction record of that wave exists: the official monitoring reports narrate it without a common event definition. We build it. The artefact is a harmonised registry of 191 supplier-failure and exit events, 178 of them dated and all confidence-graded, across six census jurisdictions and Flanders, assembled from regulators' and gazettes' own public records on one schema that keeps failure, licence-withdrawal, last-resort-proxy and gazette dates distinct. It meets or exceeds the European Commission's parliamentary tally in every checkable jurisdiction. On that census we run one statistic, named before any robustness cut: the Kendall rank correlation between each regime's backward-priced revenue-rigidity exposure (December 2021 day-ahead spot minus the trailing mean over its revenue reset lag) and its crisis-window failure incidence per active supplier, with exact permutation inference over all 720 assignments of six regime labels. The pre-specified attack overturns it. The association is indistinguishable from zero on its face (Kendall tau +0.067, exact p 0.500) and turns negative under the least favourable denominator and event-definition cut (tau -0.200, exact p 0.765); no cut is distinguishable from any other or from zero, and at six regime points no ordering could have reached significance, tau needing +0.600. Per-supplier incidence tracks supplier-population size, 19 to 1,411 active suppliers, not rigidity. One ordinal fact survives every harmonised cut: the single spot-indexed regime, Spain, has the lowest crisis-attributable incidence. Cross-country failure incidence cannot be read off regime design.

## 1 Introduction

Between September 2021 and June 2022 wholesale gas and electricity prices across Europe rose several-fold within a single winter, and the cost landed on households at a scale not seen in the liberalised era [1]. It also landed on the intermediaries. Retail electricity suppliers failed in almost every liberalised European market, and they failed under revenue rules that were not the same in any two jurisdictions. Great Britain ran a default-tariff cap reset roughly six months ahead on a trailing observation window. France froze a regulated tariff and then legislated a price shield. Spain passed the hourly wholesale spot straight through to the regulated retail price. Germany, the Netherlands and Czechia let competitive suppliers sell fixed-price contract books funded on spot. The shock was common and the rules were not, which is the natural setting for a single comparative question: did the rule a market ran change how many of its suppliers failed.

The question cannot currently be asked, because the wave has never been counted on a common definition. The official account is narrative. The European regulators' market-monitoring report for the crisis year records that supplier bankruptcies reduced consumer choice and carries supplier-count changes across capital cities from its underlying commercial research, but it publishes no per-country failure-event registry, names no individual failed suppliers on a common schema, and applies no harmonised event definition [2]. The nearest thing to a count anywhere in the public record is a European Commission answer to a parliamentary question, which names roughly two dozen failures across four member states and gives a jurisdiction-level customer total for one of them [3]. National regulators publish their own lists, on incompatible schemas, in six languages, stamping four different kinds of date. The European Union then legislated on that record: the 2024 electricity market design reform introduced supplier hedging supervision and mandatory supplier-of-last-resort designation across the internal market [4], reforms whose evidential base is the very wave nobody had assembled. The flagship academic account of the crisis is about wholesale market design and does not build retail failure data [5].

There is also a specific mechanism to test. An antecedent study in this programme, built on an owned Ofgem-based Great Britain failure census, isolated within Great Britain the reason retail suppliers failed: the failure signal is carried by a design-free measure of backward-priced revenue rigidity, the gap between a supplier's contracted or permitted revenue and the moving wholesale cost it had to fund, and the cap-specific residual of the regulated allowance carried no independent hazard once that momentum margin was controlled [6]. In that reading the mechanism is backward-priced revenue rigidity in general, of which the Great Britain price cap is one instance and not the cause. If the reading generalises, then ordering six European regimes by the repricing lag their rules imposed should order their per-supplier failure incidence too. That is a falsifiable cross-jurisdiction prediction, and this paper tests it. It is not the only candidate: the consensus explanation for the same failures is inadequate hedging and forward-market illiquidity, a mechanism that has been tied directly to second-tier retailer exit and names Great Britain 2022 as its exemplar [7], and the United Kingdom's national auditor found that 71 per cent of failed Great Britain suppliers cited insufficient hedging in their insolvency reports [8].

We report two things, and we are careful about the altitude of each.

The first is the census, and it is the contribution that stands whatever the mechanism test does. We release a harmonised registry of 191 supplier-failure and exit events across six census jurisdictions (Great Britain, Spain, the Netherlands, Czechia, Germany, France) and the Flemish region of Belgium, 178 of them dated, every row carrying an event type harmonised across legal systems, a fuel, an explicit date-semantics field, a per-event source and a graded confidence field. Against the Commission tally the registry meets or exceeds the count in every checkable jurisdiction.

The second is a measurement result, and it takes the form of an honest null. The pre-specified cross-regime statistic is indistinguishable from zero on its face, turns negative under the least favourable harmonised cut, and could not have reached significance at six regime points under any ordering. We do not present that as a disappointment. It is a specific and citable fact about cross-country retail indicators, and it is not the first of its kind: a harmonised European retail-market indicator has already been shown to be dominated by its own construction choices rather than by the construct it claims to measure [9]. Our result is a clean second instance. The sign of the cross-country failure gradient flips on the choice between the active and the registered supplier count alone, and the per-supplier rate is governed by supplier populations that span 19 to 1,411 across these six markets. A low per-supplier failure rate in a notification regime with a thousand registrants is not evidence of a safer market.

We are explicit about what this paper does not do. There are six regime points. Every cross-regime p value is exact over all 720 permutations of the regime labels, no asymptotic statistic is load-bearing, and the design supports ordinal and case-comparative statements only. No hazard model is estimated here. The Great Britain retailer-level hazard estimates that motivate the test belong to the antecedent study [6]; they are cited in Section 6 as prior results and are not offered as evidence produced by this paper.

Section 2 positions the paper against the published literature and states the delta that survives contact with it. Section 3 documents the data, all of it open and none of it behind any registration, including the translation and field mapping and a worked provenance failure. Section 4 names the statistic before the attack and gives the estimator. Section 5 reports the census and the pre-specified attack with its outcome. Sections 6 and 7 discuss and conclude.

## 2 Related work and position

### 2.1 The official and national record of the wave

The regulatory record of the wave is real, detailed and qualitative, and it is where the raw material for a census sits. National regulators documented their own failures as they happened. The Dutch authority withdrew supply licences and published per-supplier decisions [10]. The Czech regulator maintained a named ceased-supplier list and announced the Bohemia Energy group cessation and its supplier-of-last-resort takeover [11]. The Spanish gazette published disqualification and customer-transfer orders under a stable title formula [12]. The German monitoring report carried an aggregate count of suppliers whose customers were involuntarily switched, with no accompanying names [13]. The French regulator documented a November to December 2021 failure and the switch of several thousand sites into backup supply without naming the supplier in its market observatory [14]. The Flemish regulator and the public broadcaster reported the Vlaamse Energieleverancier and Watz events [15].

Above the national records sit the European regulators' market-monitoring reports for the crisis years [2], [16]. These are the authoritative official account of European retail markets through the shock. We make no claim here about the per-country contents of the 2023 volume [16] beyond its existence as the continuation of the series. What matters for position is what the 2022 volume, the one monitoring the crisis year itself, does and does not do: it reports that bankruptcies reduced consumer choice, it carries supplier-count reductions across European capital cities from its underlying commercial research, and it releases no registry, names no failed suppliers on a common schema, and applies no harmonised event definition [2]. The gap this paper fills is therefore not a gap in the regulators' knowledge. It is a gap in the harmonisation and release of what they already publish separately.

### 2.2 Single-jurisdiction academic treatments, and the closest thing to a comparative one

The academic literature on this event class is single-jurisdiction, and it is more developed than a first pass suggests. Two dedicated chapters in the 2025 European Energy Law Report cover exactly this object in two of our census jurisdictions. One is an analysis of the Dutch supplier-of-last-resort regime and its behaviour through the 2021-22 failures, the same institutional object over the same window as our 28 Dutch licence-withdrawal rows [17]. The other is a legal and institutional analysis of the 2021-22 Belgian supplier bankruptcies, their causes, consequences and mitigation, occupying the Belgian leg of our census descriptively and in a journal of record for energy law [18]. These two chapters sit together as Part II of the same edited volume, and that Part is the closest thing in print to a comparative treatment of the wave. We say so plainly, and we withdraw any suggestion that the non-Great-Britain jurisdictions are academically undocumented. What the volume does not do is what a census does: it builds no common schema, publishes no event counts on a harmonised definition, and runs no comparative test. It is two country chapters side by side.

For Great Britain the published statement of the rival institutional thesis is that the retail price cap rendered the sector loss-making and drove supplier exit [19]. That is the claim the antecedent study's cap-specific residual null contradicts [6], and it is the antecedent this paper must engage rather than pass over. The canonical taxonomy of failure modes in deregulated retail electricity markets is also prior [20]: our registry's event-type field, which harmonises insolvency, licence revocation or withdrawal, supplier-of-last-resort or last-resort transfer, balancing-group termination, disqualification-and-transfer order and voluntary exit across six legal systems, is a cross-jurisdictional harmonisation of that taxonomy, not an ab initio classification.

### 2.3 Cross-country characterisations of European retail regimes

The regime-coding half of this paper also has a published occupant. A recent study builds a novel cross-country European dataset measuring consumer coverage under regulated retail electricity prices from liberalisation to 2020 and models its political and institutional determinants with fractional logistic regression [21]. That is a harmonised cross-country characterisation of European retail price-formation regimes, and it is the nearest neighbour to our regime table. It does not touch supplier failures. Our delta on this axis is correspondingly narrow and we state it narrowly: we convert regime type into a quantitative repricing-lag exposure on a single euro per megawatt-hour scale and join it to dated failure events.

Our denominators have a published neighbour too. A cross-European assessment of retail electricity market development tracks the estimated number of retailers per member state over 2013 to 2022, from roughly 3,437 to roughly 3,927 European Union wide [22]. Section 5.7 of this paper is entirely a denominator argument, so the harmonised denominator table of Section 3.6 must be positioned as an improvement on an existing supplier-count series rather than as a first. The improvement is specific: our counts are dated to the crisis onset rather than annual, they separate the active from the registered definition wherever the national source supports the distinction, they carry per-row source notes, and they record the harmonisation gaps where the distinction does not exist.

The methodological twin of our own result sits in the same literature. A harmonised European retail-market indicator, constructed to compare member states, has been shown to be dominated by its construction choices rather than by the construct it claims to measure [9]. That finding is the frame for our null. We do not report an isolated disappointment; we report a second documented instance of a known pathology in European cross-country retail indicators, this time in failure incidence rather than in market-barrier scoring, with the sign of the association flipping on a single denominator choice.

### 2.4 Mechanisms, rivals, and the political economy of the intervention

The mechanism under test is backward-priced revenue rigidity, taken from the antecedent Great Britain study [6]. The live rival is hedging: inadequate forward cover and forward-market illiquidity have been tied directly to retailer bankruptcy, with Great Britain 2022 and ERCOT 2021 as the named exemplars, and with falling forward liquidity shown to drive second-tier retailer exit predictably [7]. The rival is not speculative. The United Kingdom's national auditor reported that 71 per cent of failed Great Britain suppliers cited insufficient hedging in their insolvency reports [8]. Section 6.3 states, without waiting for a referee to say it, that our cross-regime null is fully consistent with the hedging account and that at six regime points this design cannot discriminate between the two.

Two further strands bear on the interpretation rather than the test. The political economy of how European governments intervened in electricity pricing through the crisis supplies the candidate reading of why regime lag translated into supplier-level squeeze in some jurisdictions and not others [23], and the open cross-country dataset of national fiscal responses to the crisis is the instrument that reading would need [24]. That instrument names our third pre-specified attack, which we did not run; Section 4.5 says so and says why.

### 2.5 The delta, stated so that it survives the literature above

Two claims, and no more than two.

First, the census. A live pass across English, German, Czech, Spanish, French and Dutch sources found no academic or official harmonised cross-jurisdiction registry of Europe's 2021-22 retail supplier failures. The monitoring reports carry no per-supplier registry [2], the national regulators publish on incompatible schemas [10] to [15], the Commission answer is a tally rather than a registry [3], and the closest academic treatment is two single-country chapters in one volume [17], [18]. This paper releases the first harmonised cross-jurisdiction registry of the wave, with date semantics kept distinct, a per-event source and a graded confidence field, validated against the Commission tally.

Second, the measurement result. No study has tested comparatively whether cross-regime failure incidence follows each regime's backward-priced revenue rigidity, and we report that it does not, that the sign of the association is a denominator artefact, and that at six regime points the test could not have concluded otherwise at conventional significance. That is a result about the interpretability of cross-country retail failure statistics, and it generalises a documented pathology in European retail indicators [9] to a new indicator.

We claim nothing beyond these two. In particular, this paper estimates no hazard model. The retailer-level hazard estimates from the antecedent Great Britain study are discussed in Section 6.2 as prior results with their source named; they are not replicated here, and they are not part of this paper's evidence.

## 3 Data

### 3.1 Provenance and access

All data are open and none required an account, a login, or the crossing of any wall. The Great Britain leg is the owned failure census and wholesale series from the antecedent study [6], with wholesale prices placed on a common euro scale at the central bank's monthly reference rate. The five continental census legs are built from national regulators' and gazettes' own public records, and the pan-European wholesale series is open data. Table 1 lists the load-bearing sources. Byte counts, sha256 digests and source URLs for every file are in the project data manifest.

Table 1. Load-bearing data sources for the census, the denominators and the exposure arm. All open, no registration, no login. Wayback denotes an Internet Archive snapshot of the source organisation's own public page, used only where the live page was unreachable from this network or renders client-side.

| Jurisdiction or layer | Source | Content used | Ref |
|---|---|---|---|
| GB | Owned Ofgem-based failure census and wholesale series (antecedent study) | 56 domestic failure events, 2016-11-26 to 2025-11-05, 51 with customer counts; 47-quarter census panel; 24 cap periods; 198 months of wholesale data | [6] |
| GB (FX) | European Central Bank monthly GBP/EUR reference rate | Places the owned GBP/MWh series on the common EUR/MWh scale | [25] |
| GB (wholesale origin) | Ofgem data portal, via the owned panel | Great Britain wholesale indicators and default-tariff cap periods | [26] |
| NL | ACM supply-licence register (vergunninghouders) and per-supplier withdrawal decisions | Withdrawn (ingetrokken) licences with dates, 2018-09-12 to 2024-12-09; Welkom Energie about 90,000 and SEPA Green Energy about 20,000 customers; active-licence denominator | [10] |
| CZ | ERU ceased-supplier list (Wayback), souhrnna publikace 2021, annual reports 2021 and 2022, Bohemia Energy press release | Named ceased suppliers with DPI end dates; 102 active electricity suppliers; delivery-point base; Bohemia group about 900,000 delivery points | [11] |
| ES | BOE gazette title searches and five full order texts | Disqualification and customer-transfer orders, 2012 to 2023, 69 events, supplier name parsed from title for 65 | [12] |
| ES (denominators) | CNMC informe de supervision del mercado minorista 2021, IS/DE/027/22 | 397 active and 496 registered comercializadores; 22 cessations in calendar 2021, of which 4 by disqualification; electricity customer base | [27] |
| DE | BNetzA Monitoringbericht Energie 2022 | Aggregate bound: 38 electricity suppliers whose customers were involuntarily switched in 2021, about 950,000 customers; 1,411 suppliers; 44,900,000 metering locations | [13] |
| DE (named list) | Two independent press compilations | Press-grade named list of 13 suppliers, 6 insolvencies and 7 balancing-group terminations | [28] |
| FR | CRE observatoire des marches de detail T4 2021 and deliberations 2021-315 and 2022-211 on fourniture de secours | November to December 2021 failure and the switch of several thousand sites into backup supply; 25 national active suppliers, about 40 non-national | [14] |
| FR (naming) | Arrete du 2 decembre 2021, JORF number 0284, NOR TRER2136208A (Wayback of the Legifrance page) | Names Hydroption SAS and the Toulon commercial-court liquidation of 2 December 2021 | [29] |
| BE-VL | VREG news pages (Wayback) and VRT news; European Commission answer E-000053/2022 | Vlaamse Energieleverancier (about 70,000) and Watz (about 22,000 electricity households); Energy2Business | [15], [3] |
| BE-VL (corroboration) | Test Achats press release, 21 December 2021 | Corroborates the Energy2Business failure | [30] |
| Wholesale, five regimes | Ember European wholesale electricity price data, monthly, EUR/MWh, CC BY 4.0 | 3,224 monthly day-ahead observations, 2015-01 to 2024-10, covering CZ, DE, ES, FR, NL | [31] |
| Wholesale, DE cross-check | SMARD open day-ahead series | Independent check on the German spot leg | [32] |
| Coverage benchmark | European Commission answer E-000053/2022 | Named failures (about 6 NL, 5 CZ, 3 BE, several IT); Czech crisis total 946,399 final customers; Italian estimate about 500,000 | [3] |

Three access constraints were encountered and are documented rather than bypassed. The Czech regulator's site search sits behind an antibot widget, so the named ceased-supplier list was read from an Internet Archive snapshot of the regulator's own public page, which is server-rendered where the live page renders the same list client-side. The Flemish regulator's site times out at TCP connect from this network, so its two event pages were read from Archive snapshots. The French gazette returns an HTTP 403 to non-browser clients, so the arrete naming the failed French supplier was read from an Archive snapshot of the gazette's own page. In each case the snapshot is of the source organisation's own page, is recorded as such in the manifest, and a live re-capture is an obligation at the next gate. Nothing was circumvented and no antibot was crossed.

### 3.2 Translation and field mapping

Six languages carry the primary records, and the registry keeps original field names with a translation map rather than silently anglicising them. Table 2 gives the map for every term that does load-bearing work in the schema, the denominators or the event definitions.

Table 2. Translation and field mapping for the non-English primary sources. The third column states what the term does in the registry, the denominator table or the event definition, so that a reader can audit the harmonisation against the original source.

| Original term | Literal English | Role in this paper |
|---|---|---|
| ingetrokken (NL) | withdrawn | The ACM licence-withdrawal date, the date semantics governing all 28 Dutch rows |
| vergunninghouders (NL) | licence holders | The ACM register page used for the Dutch supplier denominator |
| faillissement (NL, BE) | bankruptcy | Event type for the Flemish court judgment of 7 December 2021 |
| dodavatel posledni instance, DPI (CZ) | supplier of last resort | The Czech transfer mechanism; DPI end date minus the statutory six months is the Czech failure-date proxy |
| Pocet odbernych mist (CZ) | number of delivery points | The Czech customer-base series, and the field at the centre of the data-integrity correction in Section 3.4 |
| souhrnna publikace, rocni zprava (CZ) | summary publication, annual report | Sources of the Czech active-supplier count and the delivery-point base |
| se inhabilita (ES) | is disqualified | BOE order title marker identifying the Spanish disqualification event type |
| traspaso de clientes (ES) | transfer of customers | BOE order title marker identifying the Spanish customer-transfer event type |
| comercializador de referencia (ES) | reference supplier | The Spanish last-resort receiving-supplier role |
| ceses (ES) | cessations | CNMC's whole-market annual exit count, used only as the Spanish numerator stress cut |
| Ersatzversorgung (DE) | substitute supply | The German destination for involuntarily switched customers |
| Grundversorgung (DE) | basic supply | The German default-tariff regime |
| Bilanzkreis (DE) | balancing group | Termination of the balancing-group contract, an event type in the German named list |
| Marktlokationen (DE) | market locations | The German metering-location customer base |
| Monitoringbericht (DE) | monitoring report | Source of the German aggregate bound that governs the German arm |
| fourniture de secours (FR) | backup supply | The French last-resort mechanism |
| arrete portant retrait de l'autorisation de fourniture (FR) | order withdrawing the supply authorisation | The French event record in the official gazette |
| observatoire des marches de detail (FR) | retail markets observatory | Source of the French supplier denominators |

### 3.3 The harmonised registry and its schema

The registry is the paper's primary artefact. Each row is one failure or exit event carrying a jurisdiction, a supplier name where the source gives one, a harmonised event type, a fuel, an explicit date-semantics field, a customer count where a primary or regulator-quoted source gives one, a per-event source, and a graded confidence field.

Date semantics are kept distinct on purpose, because a licence-withdrawal date is not a failure date. The Dutch register stamps the administrative withdrawal, which lags the underlying failure by weeks, so the registry keeps both the event-date proxy and the register date and any window analysis states which is in use. For Czechia the crisis failure date is proxied as the supplier-of-last-resort end date minus the statutory six months. That proxy is validated rather than assumed: it reconstructs the flagship Bohemia Energy group cessation to 14 to 17 October 2021 against a true date of 15 October 2021, an error of one to two days, which is well inside the resolution any monthly window analysis needs. Rows dated only by licence cancellation stay flagged as such. The Spanish rows are dated by gazette publication. The German named rows are undated by construction and are used only as a numerator sensitivity.

The event-type field harmonises six legal instruments onto one classification, and the two event definitions used in the analysis are built from it. Table 3 gives the mapping.

Table 3. Harmonisation of national legal instruments onto the registry event type, and the two event definitions used in the analysis. Narrow counts insolvency and last-resort or disqualification-and-transfer events only. Broad adds any involuntary exit.

| National instrument | Harmonised event type | Narrow | Broad |
|---|---|---|---|
| GB supplier-of-last-resort direction or special administration | Last-resort transfer | Yes | Yes |
| NL intrekking van de vergunning (licence withdrawal) | Licence withdrawal | Only where accompanied by insolvency or last-resort transfer | Yes |
| CZ dodavatel posledni instance activation | Last-resort transfer | Yes | Yes |
| CZ licence cancellation without DPI | Licence revocation | No | Yes |
| ES orden de inhabilitacion y traspaso de clientes | Disqualification and customer transfer | Yes | Yes |
| DE insolvency filing | Insolvency | Yes | Yes |
| DE Bilanzkreis termination and supply stop | Balancing-group termination with transfer to Ersatzversorgung, a last-resort transfer | Yes | Yes |
| FR retrait de l'autorisation de fourniture with court liquidation | Insolvency and authorisation withdrawal | Yes | Yes |
| BE-VL bankruptcy judgment or grid-access termination | Insolvency or network exclusion | Yes | Yes |
| Any jurisdiction, voluntary market exit | Voluntary exit | No | Yes |

The confidence field is graded rather than binary, and the grades across the 191 rows are: owned census 56, gazette 70, register 28, register snapshot 21, press 13, regulator news 2, and official list plus press 1. The gazette grade covers the 69 Spanish orders and the French arrete; the register grade covers the 28 Dutch withdrawals; the register snapshot grade covers the 21 Czech rows read from the archived regulator page; the press grade covers the 13 German names; the remaining three rows are the Flemish events. A reader who wants only registry-grade or better can filter the artefact to 175 rows without re-reading the sources.

### 3.4 A worked provenance failure, and why the confidence field is graded

One data-integrity correction was made during construction and we report it in the main text rather than an appendix, because it is the clearest available demonstration of why a registry of this kind needs graded provenance rather than a boolean verified flag.

An early Czech electricity delivery-point figure, taken by automated extraction from a regulator report, came through as approximately 655 million for a country of 10.5 million people. The error was not a transcription slip but a multi-column table linearisation: the extractor concatenated adjacent numeric columns of a wide table into a single figure. It is a failure mode that produces a syntactically valid number with no error signal, and it would have survived any check that did not compare the value against an external order of magnitude. The correction replaces it with the explicitly labelled Pocet odbernych mist series, 6,139,436 electricity delivery points for 2021, cross-validated between the Czech regulator's 2021 and 2022 annual reports. The Czech customer base used in this paper is 8,959,449, electricity plus gas delivery points, which matches the electricity-plus-gas final-customer scope of the Commission's Czech crisis total [3], [11].

The correction does not affect the paper's headline, which is per active supplier and does not use the customer base. It affects only the Czech row of the per-customer cut in Section 5.8. We report it anyway. A cross-jurisdiction registry assembled from six national record systems in six languages by a mixture of parsing, table extraction and manual reading will contain errors of this type, and the only defence available to a reader is a per-row provenance grade that tells them which rows were read from a labelled series in a primary document and which were extracted from a table. That is what the graded confidence field is for, and this is the case that earned it.

### 3.5 The backward-priced-rigidity exposure

The comparative arm needs one exposure number per regime on a single scale. The exposure is the gap between the December 2021 monthly day-ahead spot and the trailing mean of that spot over the regime's revenue reset lag, in euros per megawatt-hour. The reset lag is coded once per regime from documented rules and it is the object the analysis is most exposed on. Table 4 gives the coding and the resulting exposure. The Great Britain spot is the owned series converted at the monthly reference rate [6], [25]; the other five are the open monthly series [31].

Table 4. Regime revenue instrument, coded reset lag, and the December 2021 backward-priced-rigidity exposure, defined as the day-ahead spot minus the trailing mean of the spot over the reset lag. All figures in EUR/MWh. The final column is the lag-free twelve-month momentum gap, used in Section 5.5 as a post-hoc sensitivity.

| Regime | Revenue instrument | Reset lag (months) | Spot Dec 2021 | Trailing mean over lag | Exposure over lag | Twelve-month gap |
|---|---|---:|---:|---:|---:|---:|
| FR | TRV regulated tariff, frozen by the bouclier tarifaire from February 2022 | 12 | 274.51 | 89.99 | 184.52 | 184.52 |
| CZ | Unregulated fixed-price discounter books | 12 | 228.59 | 85.62 | 142.97 | 142.97 |
| DE | Fixed-price contract book alongside Grundversorgung | 12 | 220.96 | 81.80 | 139.16 | 139.16 |
| GB | Ofgem default-tariff cap | 6 | 309.30 | 178.94 | 130.36 | 180.70 |
| NL | Variable contracts, semi-annual repricing | 6 | 237.80 | 122.04 | 115.76 | 150.94 |
| ES | PVPC regulated tariff, hourly spot indexation | 0 | 238.97 | 193.72 | 45.25 | 143.98 |

The exposure ordering is intuitive: the long-lag regimes carry the largest wedge and the spot-indexed Spanish regime carries the smallest, by a factor of three. The lag coding is a one-number-per-regime approximation from documented rules and is the arm's principal vulnerability, which is why Section 5.5 also reports the lag-free version that removes the coding entirely.

### 3.6 Harmonised supplier-population denominators

The per-supplier rate needs a supplier-population denominator, and these differ across the six jurisdictions by more than an order of magnitude. The denominator table ships every definition the national source supports, with per-row source notes and explicit harmonisation gaps where a definition does not exist. Table 5 gives the counts used in the analysis and its denominator attack.

Table 5. Harmonised supplier-population denominators for electricity, at or near the crisis onset. Active means suppliers with at least one final customer, or for Great Britain active domestic suppliers at start of quarter, constructed look-ahead free. Registered means the licence-register count where a separate one exists. Customer base is electricity delivery points or metering locations where published.

| Jurisdiction | Active | Registered | Customer base | As of | Source and harmonisation note |
|---|---:|---:|---:|---|---|
| GB | 49 | 49 | not in workspace | 2021-07-01 | Owned census panel; licensed-but-inactive count not in the panel, so active is used and the gap is flagged [6] |
| NL | 19 | 19 | not used | 2021-09-01 | ACM register lists licences only, so registered equals active by construction [10] |
| CZ | 102 | 102 | 8,959,449 | 2021 | ERU souhrnna publikace, Tabulka 6; electricity register count not published in this source, so active is used and the gap is flagged (for gas the same source gives 256 registered against 121 active) [11] |
| ES | 397 | 496 | 29,889,828 | 2021, register at 2021-12-31 | CNMC IS/DE/027/22; the only jurisdiction where the two definitions genuinely separate on the electricity side [27] |
| DE | 1,411 | 1,411 | 44,900,000 | 2021 | BNetzA monitoring population; Germany is a notification regime with no licence register, so registered equals active by construction [13] |
| FR | 25 | 65 | not used | 2021-12-31 | CRE observatory Tableau 3; active is national active suppliers and excludes the just-failed Hydroption, so the active count is post-failure; registered adds the roughly 40 non-national suppliers [14] |

Three of the six jurisdictions carry no separable registered count, for three different structural reasons: Germany has no licence register at all, the Dutch register lists licences only, and the Czech electricity register count is not published in the source used. This is recorded in the table rather than papered over, and it is the first indication of the result in Section 5.7: the denominator is not a neutral scaling choice in this comparison, it is a property of each country's registry law.

## 4 Method

### 4.1 The statistic, named before the attack

The abstract-carrying statistic was fixed in the estimation script before any robustness cut was computed. It is the cross-regime incidence gradient: the Kendall rank correlation between each regime's backward-priced-rigidity exposure from Table 4 and its crisis-window failure incidence per active supplier under the narrow event definition, across the six regimes GB, NL, CZ, ES, DE and FR, with exact permutation inference over all $6! = 720$ assignments of the regime labels. The crisis window is 1 September 2021 to 30 June 2022. Naming and attacking the statistic before defending it is what stops the specification search that a six-point comparison otherwise invites, and it is the reason this paper can report a null rather than a rescued positive.

Two attacks were pre-specified with the statistic and are reported in Sections 5.3 and 5.4. The first is denominator integrity: recompute the gradient under every computable supplier-population definition and both event definitions, and take the least favourable cut as the abstract's number. The second is regime-N honesty: compute the exact significance floor attainable at six points and state what claim altitude six points can support.

### 4.2 Exposure and incidence

For regime $r$ let $P_r$ denote the December 2021 monthly day-ahead spot price in EUR/MWh and let $\bar{P}_r(L_r)$ denote the mean of that monthly series over the trailing $L_r$ months, where $L_r$ is the coded revenue reset lag. The backward-priced-rigidity exposure is

$$ E_r \;=\; P_r \;-\; \bar{P}_r(L_r), \qquad \bar{P}_r(L) \;=\; \frac{1}{L}\sum_{k=1}^{L} P_{r,\,t_0-k}, $$

with $t_0$ the December 2021 month. For the spot-indexed regime $L_r = 0$ and the trailing mean is taken over the contemporaneous month, so that the regime enters the comparison with a defined and small, rather than an undefined, exposure.

Let $f_r$ be the crisis-window failure count under the event definition in use and $n_r$ the supplier-population count under the denominator definition in use. The incidence is

$$ y_r \;=\; \frac{f_r}{n_r}. $$

The narrow event definition counts insolvency and last-resort or disqualification-and-transfer events only; the broad definition adds any involuntary exit, per Table 3. The active and registered denominators are those of Table 5.

### 4.3 The rank statistic and exact inference

The gradient is the Kendall rank correlation between exposure and incidence across the $m = 6$ regimes [33]. Writing $C$ and $D$ for the numbers of concordant and discordant regime pairs among the $\binom{m}{2} = 15$ pairs of $(E_r, y_r)$, the tau-b statistic is

$$ \tau_b \;=\; \frac{C - D}{\sqrt{\,(C + D + T_E)(C + D + T_y)\,}}, $$

where $T_E$ and $T_y$ count tied pairs in exposure and in incidence respectively. Neither series contains a tie in any cut reported here, so $T_E = T_y = 0$ throughout and the statistic reduces to

$$ \tau \;=\; \frac{2\,(C - D)}{m(m-1)} \;=\; \frac{C-D}{15}. $$

Because $C + D = 15$ is odd, $C - D$ is odd, and the attainable values of $\tau$ at six regimes are therefore the fifteenths $\pm 1/15, \pm 3/15, \pm 5/15, \ldots, \pm 15/15$, that is $\pm 0.067, \pm 0.200, \pm 0.333, \pm 0.467, \pm 0.600, \pm 0.733, \pm 0.867, \pm 1$. Zero is not attainable. This is not a technicality: it means the observed headline value of $+0.067$ is the smallest non-zero magnitude the design can produce, corresponding to 8 concordant against 7 discordant pairs, one net concordance out of fifteen.

Inference is exact. Under the null that exposure and incidence are unrelated, every one of the $6! = 720$ assignments of the incidence labels to the exposure-ordered regimes is equally likely, and the full null distribution of $\tau$ is enumerated rather than approximated. The one-sided exact p value is

$$ p_{\text{exact}} \;=\; \frac{1}{720}\,\bigl|\{\pi \in S_6 \;:\; \tau(\pi) \ge \tau_{\text{obs}}\}\bigr|. $$

No asymptotic approximation is used anywhere in this paper. The enumerated null is symmetric about zero and, as just shown, takes no zero value, so the smallest attainable positive $\tau$ has $p_{\text{exact}} = 0.500$ by construction. That is exactly the observed headline p, and it is a property of the design rather than a coincidence of the data.

### 4.4 The significance floor at six regimes

The same enumeration gives the design's power ceiling before any data are examined. The smallest attainable p value is $1/720 = 0.00139$, reached only by the single uniquely extreme ordering with $\tau = +1$. The one-sided 0.05 threshold is first crossed at $\tau = +0.600$, that is at 12 concordant against 3 discordant pairs. Any observed $\tau$ below $+0.600$ is not significant at six regimes whatever its sign, magnitude or plausibility. This arithmetic is reported as a pre-specified attack rather than as a post-hoc caveat, because it determines in advance what the comparative arm can and cannot conclude, and because it is the honest response to a comparative design with six units.

### 4.5 The third pre-specified attack, which was not run

Three attacks were pre-specified at the design stage. The third was fiscal-intervention confounding: recompute the gradient conditional on the intensity of national consumer-shielding interventions, coded from the open cross-country dataset of national fiscal policy responses to the crisis [24]. It was not run in this pass, and we state that plainly rather than let a pre-specified check stand as an implied robustness result. Two reasons. First, the intervention coding was never built into this pipeline: the dataset is open and was named in the design, but no intervention-intensity variable exists in the workspace, and reporting a conditional gradient would require constructing it after seeing the unconditional one, which is the specification search the pre-specification discipline exists to prevent. Second, Section 4.4 makes the conditional version undiagnostic in any case. The unconditional statistic cannot reach significance at six points, and conditioning on a covariate can only reduce the effective spread of a six-point rank comparison, so no conditional version of this design could reach a conclusion the unconditional one could not. The attack is therefore deferred rather than abandoned, and it becomes informative only when the census extends to enough jurisdictions for the significance floor to fall. Section 6.4 uses the intervention literature qualitatively, as an interpretation of the French discordance, and labels it as such.

## 5 Results

### 5.1 The census

The harmonised cross-jurisdiction failure registry exists as a released artefact: 191 events across six census jurisdictions and Flanders, 178 of them dated, every row carrying an event type, a fuel, a date-semantics field, a per-event source and a graded confidence field. Table 6 gives the composition.

Table 6. Composition of the harmonised failure registry by jurisdiction: total events, dated events, events with an attached customer count, and the governing date semantics. The 13 German rows are undated by construction and are used only as a numerator sensitivity.

| Jurisdiction | Events | Dated | With customer count | Date semantics |
|---|---:|---:|---:|---|
| GB | 56 | 56 | 51 | Failure dates, owned census, 2016-11-26 to 2025-11-05 |
| ES | 69 | 69 | 0 | BOE disqualification and customer-transfer order dates, 2012 to 2023 |
| NL | 28 | 28 | 2 | ACM licence-withdrawal (ingetrokken) dates, 2018-09-12 to 2024-12-09 |
| CZ | 21 | 21 | 1 | ERU ceased-supplier list; DPI-end-minus-six-months failure proxy |
| DE | 13 | 0 | 0 | Press-grade named list, undated, bounded by the BNetzA aggregate |
| FR | 1 | 1 | 0 | Hydroption SAS, Toulon court liquidation, 2021-12-02 |
| BE-VL | 3 | 3 | 2 | VREG events plus Energy2Business |
| Total | 191 | 178 | 56 | |

The registry is validated against the only external tally that exists. Against the Commission's parliamentary answer [3], the registry meets or exceeds the count in every checkable jurisdiction: 9 Dutch crisis-window events against roughly 6, 7 Czech against roughly 5, 3 Flemish against 3, and the French event named where the Commission answer names it too. By supplier name the registry recovers 4 of the 6 Commission-named Dutch suppliers (Welkom, SEPA Green, Naked Energy and Fenor found; Anode and EnergyXS not), 4 of 5 Czech (Bohemia Energy, Kolibrik, Ray Energy and Microenergy found; A-Plus not), 3 of 3 Flemish, and 1 of 1 French. The registry does not attempt an Italian arm, and the Commission's Italian failures and its estimate of about 500,000 affected Italian customers are recorded as a coverage gap rather than as census rows.

Four arms that the design stage flagged as thin were closed during construction and one was not. France is now named: the arrete of 2 December 2021 names Hydroption SAS and the Toulon commercial-court liquidation [29], matching the regulator observatory's several-thousand-sites backup-supply event [14]. The third Flemish event is now named: Energy2Business, from the Commission answer [3] corroborated by a consumer-organisation press release of 21 December 2021 [30], which lifts Flemish coverage to the full Commission tally of three. Customer counts, empty outside Great Britain at the design stage, now attach for two Dutch and two Flemish events. The German named list remains the arm that did not close: 13 named suppliers, 6 insolvencies and 7 balancing-group terminations, recovered from two independent press compilations [28], which is 34.2 per cent of the regulator's aggregate bound of 38. It stays undated, marked press, bounded by and cited against the aggregate, and used only as a numerator sensitivity.

### 5.2 The named statistic, on its face

Table 7 gives the exposure, the crisis-window narrow failure count, the active-supplier denominator and the resulting incidence per active supplier for the six regimes.

Table 7. Backward-priced-rigidity exposure and crisis-window failure incidence per active supplier, narrow event definition, six regimes, window 1 September 2021 to 30 June 2022. Exposure is the momentum gap over each regime's own reset lag from Table 4.

| Regime | Exposure (EUR/MWh) | Reset lag (months) | Failures (narrow) | Active suppliers | Incidence per supplier |
|---|---:|---:|---:|---:|---:|
| FR | 184.5 | 12 | 1 | 25 | 4.00 per cent |
| CZ | 143.0 | 12 | 7 | 102 | 6.86 per cent |
| DE | 139.2 | 12 | 38 | 1,411 | 2.69 per cent |
| GB | 130.4 | 6 | 25 | 49 | 51.02 per cent |
| NL | 115.8 | 6 | 4 | 19 | 21.05 per cent |
| ES | 45.2 | 0 | 3 | 397 | 0.76 per cent |

The Kendall tau between exposure and incidence is +0.067 with an exact one-sided permutation p of 0.500 over the 720 assignments; the Spearman rank correlation is +0.086. The association is indistinguishable from zero before any attack is applied, and by the arithmetic of Section 4.3 it is the smallest non-zero value the design can return: 8 concordant regime pairs against 7 discordant, one net concordance out of fifteen.

The two orderings are informative about where the discordance sits. Exposure orders the regimes FR, CZ, DE, GB, NL, ES. Incidence orders them GB, NL, CZ, FR, DE, ES. They agree only at the bottom, where Spain is last in both, and they are discordant at the top: France carries the largest rigidity wedge in Europe and the second-lowest per-supplier incidence, while Great Britain carries by far the highest incidence on a middling wedge. Any story that reads failure incidence off regime design has to explain France, and Section 6.4 sets out the candidate explanation that this design cannot test.

### 5.3 Attack 1: denominator integrity and event definition

The gradient was recomputed under every computable combination of supplier-population definition and event definition, with exact permutation inference throughout, and with two further numerator sensitivities on the two arms whose numerators are contestable. Table 8 gives the cuts.

Table 8. The cross-regime incidence gradient under every computable denominator and event-definition cut, with the Kendall tau, the exact one-sided permutation p over 720 assignments, and the resulting incidence ordering. The final two rows are numerator sensitivities on the German and Spanish arms.

| Event definition and denominator | tau | Exact p | Incidence ordering |
|---|---:|---:|---|
| Narrow, active | +0.067 | 0.500 | GB > NL > CZ > FR > DE > ES |
| Narrow, registered | -0.067 | 0.640 | GB > NL > CZ > DE > FR > ES |
| Broad, active | +0.067 | 0.500 | GB > NL > CZ > FR > DE > ES |
| Broad, registered | -0.067 | 0.640 | GB > NL > CZ > DE > FR > ES |
| Narrow, active, DE numerator = named press list (13) | +0.067 | 0.500 | German numerator sensitivity |
| Broad, active, ES numerator = 22 CNMC cessations, calendar 2021 | -0.200 | 0.765 | Spanish numerator sensitivity |

Three things follow. First, the sign of the gradient depends on one choice and one choice only: whether the denominator is the active or the registered supplier count. Moving between the narrow and the broad event definition, which is the harmonisation choice a comparative reader would expect to be decisive, does not change the tau at all under either denominator. It changes only the Dutch and Czech incidence levels, the Netherlands from 21.05 to 47.37 per cent and Czechia from 6.86 to 13.73 per cent, without disturbing the rank ordering. The choice that flips the sign is the one that is not about failures at all: it is about how each country's registry law counts suppliers, and it moves only two rows, Spain from 0.76 to 0.60 per cent and France from 4.00 to 1.54 per cent, because those are the only two jurisdictions where a separate registered count exists.

Second, no cut reaches significance in either direction, and no cut is statistically distinguishable from any other. All six exact p values lie between 0.500 and 0.765, which is to say all six sit in the middle of the same null distribution.

Third, the least favourable computable cut is tau -0.200 with an exact p of 0.765, which arises when the Spanish numerator is inflated from the three crisis-attributable disqualification-and-transfer orders to the 22 whole-market cessations that the Spanish competition authority records for calendar 2021, of which only 4 were disqualifications. Under this programme's standing least-favourable-cut rule, that is the abstract's number.

### 5.4 Attack 2: regime-N honesty

The second pre-specified attack is arithmetic and it is decisive. The exact null distribution of tau over the 720 label assignments requires tau to reach +0.600 for a one-sided exact p of 0.05 or below, and the minimum attainable p at six regimes is 0.00139, corresponding to a single uniquely extreme ordering. The observed headline tau of +0.067 sits at the fiftieth percentile of its own null, which as Section 4.3 shows it does by construction, being the smallest positive value the design admits.

Six regime points cannot support a regression-grade gradient claim at any observable tau below +0.600, that is at anything short of 12 concordant against 3 discordant pairs out of fifteen. This was pre-registered before the data were assembled. It means the comparative arm of this paper was, by design, capable of reporting only two outcomes: a very strong ordinal concordance, or a null. It reported a null.

### 5.5 The attack outcome, and the post-hoc cuts that do not rescue it

The outcome of the pre-specified attack is OVERTURNED. The named statistic is null on its face (tau +0.067, exact p 0.500), flips to negative under the least favourable denominator and event-definition cut (tau -0.200, exact p 0.765), and could not have reached significance at six regimes in any case. There is no cross-regime incidence gradient in these data, and there was no ordering of these six regimes at which the design would have found a publishable one.

Two post-hoc cuts were computed and neither rescues the statistic, which we report for completeness rather than as evidence.

Removing the reset-lag coding entirely, and using the lag-free twelve-month momentum gap from the final column of Table 4 as the exposure, raises the association to tau +0.333 with an exact p of 0.235. That is the highest tau any specification in this paper produces and it remains well below the +0.600 significance floor, so it changes nothing about the conclusion. It is also worse on the one fact that does survive, because the lag-free measure moves Spain off the bottom of the exposure ordering: the twelve-month gap for Spain is 143.98 EUR/MWh, close to the German and Czech values, so the specification that most improves the headline is the specification that destroys the ordinal regularity of Section 5.6. We take that as an argument against the lag-free specification, not for it.

Dropping France, the single most discordant regime, gives tau +0.200. Since the significance floor of +0.600 applies to any six-point ordering and a fortiori to any five-point one, this is not a rescue either, and dropping the most inconvenient unit from a six-unit comparison is not a robustness check. It is recorded so that a reader does not have to wonder.

### 5.6 The one ordinal fact that survives every harmonised cut

Under all four harmonised crisis-attributable definitions, narrow and broad event by active and by registered denominator, the spot-indexed Spanish regime has the lowest failure incidence per supplier of the six: between 0.60 and 0.76 per cent, against 2.69 to 51.02 per cent for the other five. Spain is the regime whose regulated retail price tracked the wholesale spot at near-zero lag, so its retail books were never squeezed by a backward-priced tariff during the ramp.

This is the single directional prediction of the backward-pricing account that survives at the cross-regime level, and it is an ordinal fact about one regime, not a gradient across six. It reverses only under the Spanish numerator sensitivity, where the three crisis-attributable disqualification-and-transfer orders are replaced by the 22 whole-market annual cessations including voluntary exits, which is a different object counted on a different definition. On the like-for-like crisis-attributable count Spain is unambiguously lowest in every cut. We do not build anything on this beyond what one regime can carry: it is a case-comparative observation, consistent with the mechanism, that a single further jurisdiction with near-zero repricing lag could confirm or break.

### 5.7 Why the per-supplier gradient cannot hold: the denominator dominates

The per-supplier incidence in this comparison is a statement about registry structure, not about rigidity, and the German and British arms show it in a single comparison. Germany recorded more absolute crisis failures than Great Britain, 38 electricity suppliers whose customers were involuntarily switched in 2021 against 25 Great Britain domestic failures in the window. Its per-supplier incidence is one-nineteenth of Great Britain's, 2.69 against 51.02 per cent, entirely because the German notification regime carries about 1,411 electricity suppliers where the Great Britain licensing regime carried about 49 active domestic suppliers.

Across the six jurisdictions the active supplier populations are 19 in the Netherlands, 25 in France, 49 in Great Britain, 102 in Czechia, 397 in Spain and 1,411 in Germany: a spread of 74 to one. The exposure measure spans a factor of four, from 45.25 to 184.52 EUR/MWh. A denominator that varies by 74 to one across units will swamp a numerator signal driven by a covariate that varies by four to one, whatever the underlying mechanism, and it will do so in a way that has nothing to do with market risk. Whether a country appears in the numerator's registry at all is a matter of national administrative law: Germany requires notification, Great Britain requires a licence, and the Netherlands issues licences without maintaining a separate register of inactive holders.

This is exactly the denominator-integrity concern that was named in advance, and it is why this paper never lets a conclusion rest on the per-supplier rate. The released denominator table ships every definition each national source supports, with per-row source notes and explicit harmonisation gaps, so that a reader can see which comparisons are like-for-like and which are not. The wider point is the one already established for European retail-market indicators generally [9]: a harmonised cross-country retail indicator can end up measuring its own construction rather than its construct, and cross-country per-supplier failure incidence is a new instance of that failure, with the sign of the headline association turning on a definitional choice about registry law.

### 5.8 Socialisation: the per-customer cut, viable in part

The alternative denominator is the customer base, and it is the one that matters for the socialisation question of who paid. Customer counts were attached from primary and regulator-quoted sources where they exist: in the Netherlands, Welkom Energie about 90,000 and SEPA Green Energy about 20,000 from the regulator's own decisions [10]; in Flanders, Vlaamse Energieleverancier about 70,000 and Watz about 22,000 electricity households from regulator and public-broadcaster reporting [15]. Jurisdiction-level crisis totals are recorded from the Commission answer, 946,399 Czech final customers and about 500,000 in Italy [3], and from the German monitoring report, about 950,000 electricity customers involuntarily switched [13].

The per-customer cut is cleanly countable for two regimes only and cannot carry a gradient. Czechia: 946,399 crisis final customers against 8,959,449 electricity plus gas delivery points, a share of 10.56 per cent. Germany: about 950,000 involuntarily switched electricity customers against 44,900,000 metering locations, a share of 2.12 per cent. Great Britain has 4,030,950 domestic customers affected in the window in the owned data, including 1.7 million at the single largest failure, but no national customer-base file sits in this workspace, so Great Britain is excluded from the ratio rather than scaled by an external number. The Netherlands has a known lower bound of about 110,000 from the two attached decisions and Spain carries no per-event counts in the fetched sources, so both are excluded too.

Two ratios are not a cross-country accounting of socialisation, and we do not present them as one. What they establish is the direction of the remaining work: the customer-count layer is the census's thinnest element, the routes to filling it are named and unwalled, and until it fills for a third and fourth jurisdiction the question of who paid is answerable only case by case.

## 6 Discussion

### 6.1 What the null is, and what it is not

The result of the comparative arm is not that backward-priced revenue rigidity is irrelevant to retail supplier failure. It is that cross-country per-supplier failure incidence cannot be used to test the proposition, and the reason is measured rather than asserted. The sign of the association flips on the single choice between the active and the registered supplier count. The supplier populations that form the denominator span 74 to one across six markets and are determined by national registry law rather than by market structure. And the design's own significance floor, computed before the data were assembled, sits at tau +0.600, so no ordering of six regimes could have produced a positive finding at conventional significance.

Read that way the paper reports a measurement result rather than a failed hypothesis test, and it has a direct antecedent: a harmonised European retail-market indicator has already been shown to be dominated by its construction choices rather than by the construct it purports to measure [9]. Cross-country failure incidence is a second instance of the same pathology, arriving from a different direction. The practical implication is immediate and it applies well beyond this paper: league tables of per-supplier failure rates across European retail markets, of the kind that circulate in policy discussion after every crisis, are not interpretable without the denominator definition attached, and the denominator definition is not a modelling choice but a fact about each country's administrative law.

### 6.2 What this paper does not estimate

The comparative arm was motivated by a retailer-level finding in an antecedent study of the Great Britain census, where a design-free price-momentum margin carried a supplier-failure hazard of 1.665 to 1.679 with p below 0.001, holding even when the 2021-22 crisis window was excluded entirely, while the cap-specific residual of the regulated allowance carried no independent hazard (hazard ratio 0.90, 95 per cent confidence interval 0.51 to 1.57, p 0.70) [6]. That is the antecedent's result. It is cited here as prior work and its source is named. No hazard model is estimated in this paper, on this census or on any other panel, and nothing in these results reproduces, replicates or independently corroborates those estimates. We are explicit about this because the temptation to present the antecedent's hazard ratios as this paper's statistical weight is obvious and would be duplicate publication.

That leaves an honest asymmetry, and it is the paper's main structural limitation. The comparative arm is a null on a six-unit design that could not have concluded otherwise, and the census is a measurement artefact. Neither is a mechanism estimate. The census does, however, make a genuine internal estimate possible for the first time: with 178 dated events across six jurisdictions and a harmonised event definition, a retailer-level or jurisdiction-quarter hazard model can be estimated inside this registry rather than borrowed from outside it. That is the natural next step and it is named as such, not claimed here.

### 6.3 The rival mechanism, which this design cannot rule out

The consensus explanation for the same failures is not repricing lag but hedging. Inadequate forward cover and declining forward-market liquidity have been shown to drive second-tier retailer exit, with Great Britain 2022 and ERCOT 2021 as the named crisis exemplars [7], and the United Kingdom's national auditor reported that 71 per cent of failed Great Britain suppliers cited insufficient hedging in their insolvency reports [8]. We state plainly that our cross-regime null is fully consistent with that account. A supplier that has not hedged fails when spot rises whatever its repricing cadence, and a hedging-failure story predicts, as ours does, that failure counts will be concentrated among small, thinly capitalised entrants and will therefore track the number and composition of such entrants in each national registry rather than the regime's revenue rule.

At six regime points this design cannot discriminate between the two accounts, and no denominator choice or event definition would let it. Discriminating would require within-jurisdiction, retailer-level hedging or forward-position data for more than one country, which does not exist in open form for the continental jurisdictions in this census. The two accounts are also not exclusive: repricing lag determines how long an unhedged or partially hedged book bleeds before it can reprice, so a rigidity mechanism and a hedging mechanism compound rather than compete. Any future test will have to be built to separate them, and this paper does not.

### 6.4 France, and what the paper deliberately did not test

France is the sharpest discordance in Table 7: the largest rigidity wedge of the six at 184.52 EUR/MWh and the second-lowest per-supplier incidence at 4.00 per cent, one failure among 25 national active suppliers. On the registered denominator, which adds the roughly 40 non-national suppliers, French incidence falls further to 1.54 per cent, second lowest again.

The candidate explanation is political rather than technical, and it is well documented in the literature on how European governments intervened in electricity pricing through the crisis [23]: where the state absorbed the wedge between frozen regulated revenue and rising wholesale cost through fiscal and tariff instruments, the regime's repricing lag never became a supplier-level squeeze at all. A regime can be maximally backward-priced on paper and impose no rigidity cost on suppliers if someone else pays the difference. Testing that requires exactly the intervention-intensity coding that constitutes this paper's third pre-specified attack, built from the open cross-country dataset of national fiscal responses [24], and Section 4.5 states why it was not run. We therefore offer this as the leading candidate reading of the French row and not as a finding. It is also a warning about the exposure measure itself: an exposure constructed from prices and rules, as ours is, measures the wedge that existed, not the wedge that suppliers were made to carry.

### 6.5 Policy reading

Three points follow, and all three are at the altitude the evidence supports.

First, on comparative statistics. Cross-country per-supplier failure rates should not be used to rank the safety of European retail markets. A low rate in a notification regime with 1,411 registrants and a high rate in a licensing regime with 49 active suppliers can arise from the same shock and a similar squeeze. Any regulator or institution publishing such a comparison should publish the denominator definition with it, and should expect the ranking to move when the definition does.

Second, on the reform. The 2024 electricity market design reform introduced supplier hedging supervision and mandatory supplier-of-last-resort designation across the internal market [4], legislating from a record that was narrative rather than counted. This paper does not evaluate that reform and six regime points could not. What it supplies is the auditable base the evaluation will need: a harmonised, dated, graded registry of the wave the reform responded to, against which a post-reform census can be compared on the same definitions. The reform's hedging-supervision limb is also, on the evidence in Section 6.3, aimed at the better-supported of the two candidate mechanisms.

Third, on socialisation. The question of who paid, per failed customer and per national base, is countable cleanly for two of six regimes at present, at 10.56 per cent of the Czech delivery-point base and 2.12 per cent of the German metering-location base. The cost-recovery provisions of the reform will be evaluable only when that layer fills, and filling it is a matter of assembling curator reports, market-operator statistics and transfer-order annexes that are open but scattered. That is the highest-value extension of this artefact.

### 6.6 Limitations

The comparative arm has six units and a pre-computed significance floor at tau +0.600; it can carry ordinal and case-comparative statements only, and it carries no gradient. The third pre-specified attack was not run. The German arm is a calendar-2021 aggregate bound of 38 suppliers and about 950,000 customers set against a September 2021 to June 2022 crisis window, a window mismatch that is recorded rather than adjusted away, and the German named list recovers only 34.2 per cent of that bound, is undated, and is used only as a numerator sensitivity where it returns the identical headline tau. The registered against active distinction does not exist in Germany, Czechia or the owned Great Britain panel, so the denominator attack separates only two of the six rows. Spanish fuel labels are parsed from gazette titles that the search interface truncates, and at least one dual-fuel order is labelled gas-only in the current cut; classification from the five full order texts on disk is the fix and it does not move the incidence counts used here. The Czech, Flemish and French records rest on Internet Archive snapshots of the regulators' and gazette's own pages, for the documented access reasons in Section 3.1, and a live re-capture is outstanding. The customer-count layer attaches to 56 of 191 rows, almost all of them British. The census covers six jurisdictions and Flanders and does not attempt Italy, Austria or Denmark, so the Commission's Italian failures sit outside it. Finally, the exposure measure is constructed from prices and coded rules and cannot see fiscal absorption, which Section 6.4 identifies as the leading candidate explanation for its most discordant unit.

## 7 Conclusion

Europe's retail electricity suppliers failed everywhere in 2021-22, under revenue rules that differed by an order of magnitude in repricing lag, and until now nobody had counted the wave on a common definition. This paper counts it. The artefact is a harmonised cross-jurisdiction registry of 191 supplier-failure and exit events across six census jurisdictions and Flanders, 178 of them dated, every row carrying a harmonised event type, an explicit date-semantics field, a per-event source and a graded confidence grade, validated against the only external tally that exists and meeting or exceeding it in every checkable jurisdiction. That artefact is the paper's durable contribution and it is released so that the mechanism tests, the socialisation accounting and the post-reform comparison can be run on a growing registry rather than rebuilt from scratch each time.

On that census we ran one pre-specified test and it was overturned by its own pre-specified attack. The cross-regime association between backward-priced revenue-rigidity exposure and failure incidence per active supplier is indistinguishable from zero on its face (Kendall tau +0.067, exact permutation p 0.500, n 6), turns negative under the least favourable denominator and event-definition cut (tau -0.200, exact p 0.765), and could not have reached significance at six regime points under any ordering, since tau would have needed to reach +0.600. No cut is statistically distinguishable from any other. We report that as the result.

The reason is measurable and it generalises. The sign of the association turns on the single choice between the active and the registered supplier count, and the supplier populations that form the denominator span 74 to one across these markets because national registry law differs, not because market risk does. Cross-country per-supplier failure incidence therefore measures its own construction more than it measures failure, which is the second documented instance of that pathology in a harmonised European retail indicator. One ordinal fact survives every harmonised cut: the single spot-indexed regime, Spain under the PVPC, has the lowest crisis-attributable failure incidence per supplier, between 0.60 and 0.76 per cent. It is consistent with the rigidity account and it is one regime, so we let it carry no more than that. The rival hedging account remains fully consistent with our null and this design cannot discriminate against it. Cross-country failure incidence cannot be read off regime design, and the census is what makes that statement checkable.

## References

[1] Guan, Y., Yan, J., Shan, Y., Zhou, Y., Hang, Y., Li, R., Liu, Y., Liu, B., Nie, Q., Bruckner, B., Feng, K. and Hubacek, K. (2023). Burden of the global energy price crisis on households. Nature Energy, 8(3), 304-316. DOI 10.1038/s41560-023-01209-8.

[2] Agency for the Cooperation of Energy Regulators and Council of European Energy Regulators (2022). Annual Report on the Results of Monitoring the Internal Electricity and Natural Gas Markets in 2021 - Energy Retail and Consumer Protection Volume. ACER/CEER, October 2022. https://www.acer.europa.eu/sites/default/files/documents/Publications/MMR_2021_Energy_Retail_Consumer_Protection_Volume.pdf

[3] European Commission (2022). Answer given by Ms Simson on behalf of the European Commission to parliamentary question E-000053/2022 on energy supplier bankruptcies. European Parliament, 17 February 2022. https://www.europarl.europa.eu/doceo/document/E-9-2022-000053-ASW_EN.html

[4] Regulation (EU) 2024/1747 of the European Parliament and of the Council of 13 June 2024 amending Regulations (EU) 2019/942 and (EU) 2019/943 as regards improving the Union's electricity market design. Official Journal of the European Union, L 2024/1747, 26 June 2024. https://eur-lex.europa.eu/eli/reg/2024/1747/oj

[5] Fabra, N. (2023). Reforming European electricity markets: Lessons from the energy crisis. Energy Economics, 126, 106963. DOI 10.1016/j.eneco.2023.106963.

[6] Zhane, K. (2026). Backward-priced revenue rigidity and retail energy supplier failure: a design-free hazard analysis of the Great Britain census, 2016-2025. UK-2, owned programme working paper, KieranZhane-Research. Census panel, cap periods and wholesale series on file; the hazard estimates cited in Section 6.2 are that paper's and are not re-estimated here.

[7] Flottmann, J., Simshauser, P., Wild, P. and Todorova, N. (2025). The forward market dilemma in energy-only electricity markets. Energy Economics, 148, 108676. DOI 10.1016/j.eneco.2025.108676.

[8] National Audit Office (2022). The energy supplier market. HC 68, Session 2022-23, 22 June 2022. https://www.nao.org.uk/reports/the-energy-supplier-market/

[9] de Almeida, L., Esposito, F. and van Zeben, J. (2022). When indicators fail electricity policies: Pitfalls of the EU's retail energy market Barrier Index. Energy Policy, 165, 112892. DOI 10.1016/j.enpol.2022.112892.

[10] Autoriteit Consument en Markt (2021-2022). Register van vergunninghouders voor de levering van elektriciteit en gas, and supplier-specific licence-withdrawal decisions including Welkom Energie and SEPA Green Energy. ACM. https://www.acm.nl/nl/energie/elektriciteit-en-gas/energie-verkopen/energie-leveren-met-vergunning

[11] Energeticky regulacni urad (2021-2022). Informace pro zakazniky dodavatelu, kteri ukoncili cinnost (ceased-supplier list); Souhrnna publikace o podnikani v energetice 2021; Rocni zprava o provozu elektrizacni soustavy 2021 and 2022; Bohemia Energy group supplier-of-last-resort press release. ERU. https://eru.gov.cz/

[12] Boletin Oficial del Estado (2012-2023). Ordenes por las que se inhabilita a comercializadoras de energia y se acuerda el traspaso de sus clientes a comercializadores de referencia. BOE. https://www.boe.es/

[13] Bundesnetzagentur und Bundeskartellamt (2022). Monitoringbericht Energie 2022. Bundesnetzagentur. https://data.bundesnetzagentur.de/Bundesnetzagentur/SharedDocs/Mediathek/Monitoringberichte/MonitoringberichtEnergie2022.pdf

[14] Commission de regulation de l'energie (2021-2022). Observatoire des marches de detail, quatrieme trimestre 2021; deliberations 2021-315 and 2022-211 relatives a la fourniture de secours. CRE. https://www.cre.fr/

[15] Vlaamse Regulator van de Elektriciteits- en Gasmarkt and VRT NWS (2021). Faillissement Vlaamse Energieleverancier, 7 December 2021, and Fluvius beeindigt de toegang van Watz tot het net, 21 December 2021. https://www.vreg.be/ and https://www.vrt.be/vrtnws/

[16] Agency for the Cooperation of Energy Regulators and Council of European Energy Regulators (2023). Energy Retail and Consumer Protection 2023 Market Monitoring Report. ACER/CEER. https://acer.europa.eu/sites/default/files/documents/Publications/2023_MMR_Energy_Retail_Consumer_Protection.pdf

[17] van 't Hoft, R. (2025). The Supplier of Last Resort in the Netherlands: Developments and Observations. In: Roggenkamp, M.M. and Banet, C. (eds), European Energy Law Report XV, pp. 113-138. Intersentia. DOI 10.1017/9781839704635.007.

[18] Haverbeke, D. and Baclin, G. (2025). Bankruptcies of Energy Suppliers in Belgium: Causes, Consequences and Mitigation. In: Roggenkamp, M.M. and Banet, C. (eds), European Energy Law Report XV, pp. 139-160. Intersentia. DOI 10.1017/9781839704635.008.

[19] Littlechild, S. (2021). The challenge of removing a mistaken price cap. Economic Affairs, 41(3), 391-415. DOI 10.1111/ecaf.12498.

[20] Simshauser, P. (2018). Price discrimination and the modes of failure in deregulated retail electricity markets. Energy Economics, 75, 54-70. DOI 10.1016/j.eneco.2018.08.007.

[21] Lueken genannt Klassen, H. (2026). Emergency measures before the crisis? The puzzling pattern of price controls in the EU electricity market. Renewable and Sustainable Energy Reviews, 226, 116155. DOI 10.1016/j.rser.2025.116155.

[22] Klopcic, A.L., Hojnik, J. and Bojnec, S. (2022). What is the state of development of retail electricity markets in the EU? The Electricity Journal, 35(3), 107092. DOI 10.1016/j.tej.2022.107092.

[23] Bolton, R. (2026). The politics of electricity pricing during Europe's energy crisis. Oxford Open Energy, 5, oiag002. DOI 10.1093/ooenergy/oiag002.

[24] Sgaravatti, G., Tagliapietra, S., Trasi, C. and Zachmann, G. (2021, version of 26 June 2023). National fiscal policy responses to the energy crisis. Bruegel Datasets. DOI 10.64153/LQHK8283.

[25] European Central Bank (2024). Euro foreign exchange reference rates, GBP, monthly. ECB Data Portal, series EXR/M.GBP.EUR.SP00.A. https://data.ecb.europa.eu/

[26] Ofgem (2024). Wholesale energy market indicators and default tariff cap datasets. Ofgem data portal. https://www.ofgem.gov.uk/energy-data-and-research/data-portal

[27] Comision Nacional de los Mercados y la Competencia (2023). Informe de supervision de los mercados minoristas de gas y electricidad. Ano 2021 y avance 2022. IS/DE/027/22. CNMC. https://www.cnmc.es/

[28] Verbraucherhilfe-Stromanbieter and DealDoktor (2021-2022). Press compilations of insolvent German electricity suppliers and balancing-group terminations in the 2021-22 crisis, used as press-grade corroboration only. https://verbraucherhilfe-stromanbieter.de/problem/welcher-stromanbieter-ist-pleite/ and https://www.dealdoktor.de/magazin/neckermann-stromanbieter-insolvenz/

[29] Arrete du 2 decembre 2021 retirant une autorisation d'exercer l'activite d'achat d'electricite pour revente aux clients finals et aux gestionnaires de reseaux pour leurs pertes (Hydroption SAS). JORF number 0284 of 7 December 2021, NOR TRER2136208A. Legifrance. https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000044441254

[30] Test Achats / Test Aankoop (2021). Crise energetique: press release of 21 December 2021 documenting the Energy2Business failure. https://www.test-achats.be/maison-energie/gaz-electricite-mazout-pellets/presse/crise-energetique-21122021

[31] Ember (2024). European Wholesale Electricity Price Data, monthly, EUR/MWh. Ember open data, CC BY 4.0. https://ember-energy.org/data/european-wholesale-electricity-price-data/

[32] Bundesnetzagentur (2024). SMARD Strommarktdaten: day-ahead wholesale electricity price series, Germany. https://www.smard.de/

[33] Kendall, M. G. (1938). A new measure of rank correlation. Biometrika, 30(1-2), 81-93. DOI 10.1093/biomet/30.1-2.81.

## Appendix

### Appendix A. The German named list and its bound

The German arm is a calendar-2021 aggregate bound of 38 electricity suppliers and about 950,000 involuntarily switched customers, set against a September 2021 to June 2022 crisis window [13]. The window mismatch is recorded and not adjusted away. The named press-grade list assembled during construction recovers 13 of the 38, corroborated across two independent press compilations [28], a recovered share of 34.2 per cent. The 13 are six insolvencies (Otima Energie AG, Smiling Green Energy, Lition Energie, Fulminant Energie, Dreischtrom GmbH, Neckermann Strom AG) and seven balancing-group terminations or supply stops (Berla Energie, Envitra, gas.de and Grunwelt Energie, way2energy, Stromio, LCG Energy, Phoenix Corporate Services). The list is undated, marked press in the confidence field, bounded by and cited against the regulator's aggregate, and used only as a numerator sensitivity in Table 8, where substituting 13 for 38 returns the identical headline tau of +0.067 with exact p 0.500. The German rows are therefore in the census as a named-supplier record and out of the headline numerator.

### Appendix B. The per-customer cut, in full

Czechia: 946,399 crisis-window final customers from the Commission answer [3], against a customer base of 8,959,449 electricity plus gas delivery points from the Czech regulator's annual reports and summary publication [11], giving 10.56 per cent. Germany: about 950,000 involuntarily switched electricity customers against 44,900,000 metering locations, both from the monitoring report [13], giving 2.12 per cent. Great Britain: 4,030,950 domestic customers affected in the window in the owned census, including 1.7 million at the single largest failure [6]; no national customer-base file sits in this workspace, so Great Britain is excluded from the ratio rather than scaled by an external number. The Netherlands: a known lower bound of about 110,000 from the two decisions with attached counts [10], excluded. Spain: no per-event customer counts in the fetched sources, excluded. Flanders: about 92,000 across two of the three events [15], excluded as a regional rather than national arm. Two computable ratios cannot carry a cross-country gradient and none is offered.

### Appendix C. Determinism, reproduction and the correction log

The pipeline is deterministic with a fixed seed (SEED=0) and was re-run end to end after completion; every results file and every processed table reproduced byte-identically. There are no stochastic elements anywhere in the analysis: the cross-regime inference enumerates all 720 permutations of the six regime labels exactly, and no asymptotic statistic appears in the paper. The census stage was assembled in two passes, the first producing 177 dated events across six jurisdictions on 12 of 13 pre-specified data conditions, the second closing the French naming, the third Flemish event, the German named list and the first non-British customer counts to reach the 191 rows reported here.

One data-integrity correction was made and is reported in Section 3.4 rather than buried here: an early Czech delivery-point figure of approximately 655 million, produced by a multi-column table linearisation for a country of 10.5 million people, was replaced by the explicitly labelled Pocet odbernych mist series at 6,139,436 electricity delivery points for 2021, cross-validated between the Czech regulator's 2021 and 2022 annual reports, giving the electricity-plus-gas base of 8,959,449 used in Appendix B [11]. The correction does not touch the headline, which is per active supplier.

Outstanding items, each recorded rather than resolved: a live re-capture of the Czech, Flemish and French pages currently read from Internet Archive snapshots of the source organisations' own pages; reclassification of Spanish fuel labels from the five full order texts on disk rather than from truncated gazette titles, which does not move any incidence count used here; and the customer-count layer, which attaches to 56 of 191 rows.
