# Default Without Dispossession: Matched-Severity Dispossession Intensity in Three Mortgage Enforcement Systems
Target journal: Journal of Financial Stability (ladder: Journal of Banking and Finance, then Journal of Housing Economics)
Manuscript type: Full-length research article
Status: Complete draft, submission-ready. Every reported figure is produced by a deterministic seeded pipeline on open Central Bank of Ireland, Courts Service of Ireland, FCA and Bank of England, Ministry of Justice, Freddie Mac, FHFA, INE and CGPJ data, and is frozen in the project results file.

Kieran Zhane
Independent Author
kieranzhane@gmail.com

## Abstract

Whether a mortgage in deep arrears ends in dispossession is governed by the enforcement regime, not by the depth of the arrears. We measure the realised completed-dispossession flow per 1,000 deep-arrears cases in three systems whose published statistics are otherwise non-commensurable, bridging days past due and arrears-balance share with a published severity crosswalk, on open data. Per 1,000 accounts more than 90 days past due in 2024, England and Wales completed 44.70 dispossessions and Ireland 3.33, a ratio of 13.4 (95 per cent interval 11.1 to 16.2). Two attacks were pre-specified and run before any defence of the construction. Severity matching, the composition confound, does not close the gap: the ratio widens in every matched cell, from 14.0 at the loosest 90-day match to 24.0 at the deepest match on cases more than two years past due (19.9 to 29.0), and to 28.7 at the widest cut. A stock-flow convention grid never takes the like-for-like ratio below 13.4 in 2024 or 11.6 in 2025. The attack outcome is SURVIVES, and the matched cells are stronger than the named statistic. Under the least-favourable-cut rule we quote at least 11.6 (9.7 to 13.8); the 2024 and 2025 ratios are not statistically distinguishable. The United States supplies the predicted fourth cell: at matched 180-day severity, non-judicial states complete forced sales at least 1.36 times as fast as judicial states (1.45 at baseline), while the eventual probability of forced sale differs by only 5.5 points. Conduct regulation compresses the level; judicial process adds delay without matched-severity level compression. Spain enters as a flows panel.

## 1 Introduction

A household falls the same distance behind on its mortgage in Dublin, in Manchester, in Phoenix and in Madrid. Whether it loses its home is not well predicted by how far behind it is. It is predicted by the enforcement institution that sits between the arrears and the sale. This paper measures that institution by placing the realised dispossession outcome of three mortgage systems side by side at matched arrears severity, on public data, with the calendar held fixed and the jurisdiction varied.

The observation that arrears need not lead to possession is not new for the United Kingdom. A companion study in this programme established, for one country across three episodes, that possession compression is a regulated-book phenomenon: the scope-consistent compression factor on the United Kingdom regulated book runs from 2.55 to 3.82 across cuts against 2009, while the non-regulated book shows episode parity, and the compression tracks the arrival of conduct regulation rather than the state of the cycle [1]. That design holds the jurisdiction fixed and varies the episode. The question it cannot answer is whether the compression it measures is a British institutional anomaly or an instance of a general fact about enforcement regimes. Answering that requires holding the episode fixed and varying the jurisdiction, which is what this paper does.

The systems are chosen to span the institutional range. Ireland is the developed-world extreme. It carries the largest deep-arrears stock in Europe relative to its book, its repossession flow is throttled by the Code of Conduct on Mortgage Arrears [2] and by the legal lacuna the 2011 Dunne judgment opened in the statutory basis for possession orders [3], and its courts are full of cases that never resolve. England and Wales is the second matched-severity system, carried from the companion study: a conduct-regulated system, governed by the Mortgages and Home Finance conduct sourcebook and, since 2023, by the Mortgage Charter [4], that nonetheless completes dispossessions at a rate an order of magnitude above Ireland's. The United States supplies two cells in one system: non-judicial states, where the lender may sell without a court, are the least frictional benchmark available on open microdata, and judicial states, where a court is required, add procedural friction without conduct regulation, which is the decisive fourth cell that separates courts are slow from regulation rewired the pipeline. Spain is the intermediate flows case, a system that initiates foreclosure at scale and completes it at a falling rate under successive moratoria [5, 6, 7], but which publishes no account-level arrears stock and therefore enters this paper as a flows-and-events panel only, outside the matched-severity claim. The matched-severity claim is a three-system claim, and we say so in the abstract rather than in a footnote.

The question matters for financial stability, and not only for housing policy. Stability monitoring reads a deep-arrears or non-performing-loan stock as a quantity of latent loss waiting to crystallise, and cross-country surveillance compares those stocks directly [8, 9, 10]. If the same deep-arrears stock converts to realised loss at rates that differ by an order of magnitude across enforcement regimes, then that comparison is between quantities that are not commensurable. Forbearance and slow enforcement can hold a stock open for years without resolving it, which converts a flow problem into a stock problem and leaves an overhang of unresolved exposures on lender balance sheets, the mechanism that the non-performing-loan and zombie-lending literature identifies as a drag on new lending and restructuring [11]. The published cross-country evidence on mortgage arrears and institutions takes the arrears stock ratio itself as the dependent variable [12], and the standard cross-country data source concedes in its own text that its national arrears and repossession series are not comparable because of source-level methodological differences [13]. The supervisory benchmarking exercise that comes closest to a realised-outcome measure conditions on entry into enforcement rather than on borrower distress, and rests on confidential loan-by-loan supervisory returns [14]. The size of the wedge between the arrears stock and the realised dispossession flow is therefore an unmeasured financial-stability object, and it is an object only a cross-system comparison at matched severity can measure.

The design has a sharp prediction that separates two mechanisms a single-country study cannot tell apart. Conduct regulation, of the Irish or the English kind, operates on the level: it makes dispossession rare conditional on arrears, through forbearance requirements, mandatory alternatives and cooperation frameworks that a lender must exhaust before it may complete. Judicial process, of the American kind, operates on the timing: it makes dispossession later conditional on default, by inserting a court, without by itself making the eventual outcome much less likely once severity is matched. The prediction is therefore a two-signature contrast. Conduct-regulated systems should show level compression, a low probability of dispossession at matched arrears depth. The judicial United States should show delay, a longer time to completion at matched severity, but only a modest level gap against non-judicial states. If the two signatures separate as predicted, the observed cross-system differences are more plausibly read as enforcement institutions than as the composition of the arrears book, which is what the two pre-specified attacks in this paper exist to rule out.

The contribution is measurement, and it must be stated narrowly, because the space around it is more crowded than a casual reading of the cross-country literature suggests. It is not new to compare enforcement regimes across countries, to measure the duration of a foreclosure procedure, to build an index of creditor versus borrower rights, to compute an order-grant conversion rate inside one court system, or to observe that judicial states are slower. Each of those exists, and Section 2 names the work that does it. What does not exist, and is the object of this paper, is the realised completed-dispossession flow per 1,000 deep-arrears cases, computed for three systems at matched arrears severity through an explicit balance-share-to-days-past-due crosswalk with a sensitivity grid, on open data, with the resulting ratio attacked on severity mix and on stock-flow convention before any headline is quoted. Two things inside that object appear to be firsts in their own right. The first is the severity crosswalk itself: a search for any published mapping between an arrears-balance share and a days-past-due threshold returned only descriptions of the incompatibility, never a bridge. The second is the two-signature separation as a single measured contrast: level compression under conduct regulation and delay under judicial process each exist separately in the literature, but no work measures them in one design at matched severity and shows the judicial cell producing delay with a level gap of only 5.5 points against the non-judicial cell.

Seven findings follow, and the order is deliberate. Finding 1 is the headline and it is stated with both attacks already run: England and Wales dispossesses at 13.4 times the Irish rate per deep-arrears case in 2024, the gap survives severity matching and the stock-flow grid, and matching widens rather than narrows it. Finding 2 opens the Irish funnel stage by stage and shows that it is saturated rather than empty. Finding 3 establishes the American delay signature, censoring-aware, and separates a robust sign from a modest magnitude. Finding 4 confirms the loan-level American arm against the whole-Enterprise book. Finding 5 measures Spain as flows. Finding 6 documents the Irish shadow stock inside the courts. Finding 7 reconciles the one data-quality question the Irish repossession series raises and shows the headline is unaffected by it.

## 2 Related work and position

### 2.1 Cross-country enforcement: the literature measures inputs, this paper measures an output

There is a substantial and recent mortgage-specific cross-country enforcement literature, and it would be wrong to position this paper only against the general creditor-rights tradition. The OECD's comparative study of mortgage finance constructs a foreclosure index measuring the balance of borrower against creditor rights and reports the typical duration of the most common foreclosure procedure in each country, finding out-of-court routes faster [15]. The European Commission's study of individual and collective loan-enforcement laws documents statutory enforcement routes and their durations across the Member States [16]. Behind both sits the creditor-rights and debt-enforcement tradition, which established that the legal machinery of enforcement, its speed, cost and completeness, varies enormously across countries and shapes credit outcomes [17, 18], and which was operationalised as cross-country benchmarks of contract enforcement and insolvency resolution [19]. An official comparative review of foreclosure processes for a sample of European countries and the United States argues that differences in mortgage law and practice produce different default and foreclosure outcomes, and is the closest institutional ancestor of the Europe-plus-United-States framing used here [20].

The housing-studies literature supplies the comparative-repossession precedent. Cano Fuentes and co-authors compare Spain against other West European countries and organise repossession risk into six dimensions including lending practice and the effectiveness of repossession-prevention policy [21]; the comparative-legal counterpart assesses eviction procedure and human-rights standards across eleven European jurisdictions [22]. Household-microdata work establishes who falls into arrears across European countries [23], and the crisis-era policy literature catalogues the mortgage-market and possession-prevention responses that governments adopted [24]. All of this is institutional, indicator-based or incidence-based. None of it measures what happens to a distressed household afterwards, at matched depth of distress, as a realised flow.

Three works are close enough that the paper must be positioned against them explicitly rather than around them. The European Banking Authority's benchmarking of national loan-enforcement frameworks collects loan-by-loan data from more than 160 banks in 27 Member States, covering some 1.2 million loans under enforcement, and publishes per-country recovery rates, times to recovery and judicial costs to recovery by asset class including residential real estate [14]. That is the official cross-country enforcement-outcome measurement exercise, and it directly occupies the framing that enforcement regimes differ in realised outcomes so stocks are not comparable. It differs from this paper in estimand and in coverage: it conditions on entry into enforcement rather than on arrears severity, it rests on confidential supervisory data, and it can cover neither post-Brexit England and Wales nor the United States. Stanga, Vlahu and de Haan build a purpose-made cross-country database of 26 countries from 2000 to 2014 and relate mortgage arrears to macroprudential regulation, lender recourse and institutional quality [12]. It is the published cross-country mortgage-arrears-and-institutions paper, it sits in this paper's own second-ladder journal, and its dependent variable is the arrears stock ratio, the value of 90-plus arrears over outstanding mortgage debt. That is exactly the quantity this paper argues is non-commensurable across enforcement regimes, which makes it not an omission to be avoided but the motivating critique. Finally, the European Mortgage Federation's Hypostat publishes arrears and repossession series country by country and is the obvious answer to the question of why one would not simply read the cross-country comparison off an existing source [13]. The answer is in Hypostat's own caveat that not all data are comparable across countries because of source-level methodological differences. This paper's crosswalk is the attempt to fix what that caveat concedes, rather than to restate it.

The correct summary is therefore narrow. The existing cross-country literature measures enforcement inputs: legal design, statutory route, procedure duration, and recovery conditional on having entered enforcement. This paper measures the enforcement output conditional on borrower distress at matched depth. That is a different estimand, and it is the one that makes arrears stocks non-commensurable.

### 2.2 Within-system funnel measurement, and where this paper is not first

Two published works measure objects that overlap directly with the funnel stages reported here, and both post-date the design of this study.

Montebruno, Silva and Szumilo construct a court-level severity measure for England and Wales defined as the ratio of possession orders granted to claims submitted in each county court's catchment, on the same Ministry of Justice possession statistics family used here, and exploit catchment-boundary discontinuities to identify the effect of repossession risk on borrowing and house prices, finding that one standard deviation less borrower protection lowers borrowing and prices by 4.5 per cent [25]. Their treatment variable is the same object as the England and Wales orders-over-claims conversion reported in Finding 2 of this paper, and it was published in a general-interest journal one year before this submission. The England and Wales court-stage funnel is therefore not virgin ground, and this paper does not claim it. The relation is complementary and worth stating precisely: their design is causal and within-country, exploiting variation in court severity across catchments; the stage ratios here are descriptive and cross-system. Their court-severity variation is, in effect, a within-England-and-Wales analogue of the between-system variation this paper measures, which is a reason to read the two together rather than a reason to claim priority.

Kenna codes roughly 12,650 Irish mortgage possession cases from the court lists between April and December 2019 and reports the same order-grant conversion object that appears in Finding 2 here, stating explicitly that for every two orders granted three are not granted, and that orders granted have fallen year on year since 2015, alongside County Registrar handling, representation and circuit geography [26]. The probability that a decided Circuit Court possession case ends in a granted order, 0.472 in 2024, is the same statistic. The delta this paper adds is not the discovery of that conversion but the machine-extracted 2016 to 2024 series with page-level provenance and cross-vintage restatement checks, and the arrears-severity denominator that a court-list study has no access to. We state that rather than presenting the transcription as unprecedented.

Two further works establish that single-system versions of this paper's metrics already exist. Aron and Muellbauer model United Kingdom possessions and arrears jointly from 1983 to 2014 on the same aggregate series family reused here, in a double-trigger frame with a constructed negative-equity share [27]; they are the standing reference for modelling United Kingdom possessions against United Kingdom arrears, though they never express possessions per arrears case at matched severity or against another jurisdiction. Goodman and Zhu report the serious-delinquency-to-foreclosure transition rate for the United States [28], which establishes that the transition metric itself is an existing single-country object. The claim here is therefore the cross-system matched version of the metric, not the metric.

### 2.3 Ireland: the enforcement and forbearance literature

The nearest neighbour on the Irish arm by design is O'Malley, who uses the enforcement lapse created by the Dunne judgment as a source of variation in repossession risk and shows, on restricted loan-level Central Bank of Ireland data, that a fall in the probability of repossession raises mortgage default [29]. That paper identifies a behavioural response to one Irish enforcement shock, causally, on confidential microdata. This paper measures the funnel itself, in three systems, on open data, with severity matched across them. Where O'Malley asks how borrowers respond to a change in enforcement within Ireland, we ask how the enforced outcome differs across enforcement regimes at a fixed point in the cycle, and we make no causal claim.

McCann's near-exhaustive Irish mortgage panel for 2008 to 2016 documents transitions between delinquency states, legacy effects, modification and engagement, and is the authoritative account of why the Irish stock does not resolve [30]; the mechanism it describes from the inside, on confidential loan-level data, is the mechanism this paper's Irish leg measures from the outside on open aggregates. Labonne, McCann and O'Malley evaluate the Mortgage Arrears Resolution Targets regime and frame it explicitly as lessons for the United States [31], which is the same Ireland-against-United-States axis used here, though about the delivery of debt relief rather than about the dispossession funnel. The wider corpus establishes the scale and persistence of Irish arrears and the central role of forbearance in holding the stock open: Kelly and O'Malley model the credit risk of the Irish mortgage book and the transitions into and out of arrears [32]; Kelly and McCann show that the depth of arrears strongly governs the probability of cure, so long-term arrears are far less likely to resolve [33]; Lydon and McCann relate the arrears stock to the income distribution of borrowers [34]; and Danne and McGuinness study loan performance after permanent modification [35]. This paper takes those facts as given rather than re-deriving them.

### 2.4 The United States: delay is established, the matched-severity contrast is not

The judicial-versus-non-judicial foreclosure literature is well developed and pre-empts any claim of novelty for the proposition that judicial states are slower. Mian, Sufi and Trebbi use the judicial requirement as an instrument for the speed and volume of foreclosure and trace its effect on house prices and the real economy [36]. Gerardi, Lambie-Hanson and Willen show that borrower-protection requirements, including the judicial route, lengthen the foreclosure timeline without materially changing the eventual outcome for most borrowers [37]. Cordell, Geng, Goodman and Yang measure foreclosure timelines and their cost on a large national residential mortgage dataset and document the crisis-era extension of timelines and a 15 to 24 percentage-point rise in foreclosure costs concentrated in judicial-review states [38]. Demiroglu, Dudley and James examine how state foreclosure law affects the incidence of default and strengthen the case that the judicial classification is a meaningful institutional split rather than a labelling convenience [39].

The American arm of this paper is confirmatory with respect to that literature on the sign, and contributes in two narrower ways. First, it supplies the uncompressed non-judicial benchmark and the judicial delay cell so that the Irish extreme, which the American within-country contrast alone cannot reach, can be located against a control system where composition is observed at the individual loan. Second, the delay statistic here is censoring-aware. The published magnitudes in this literature are typically medians among completers or timelines conditional on completion, and those condition away the majority of severely delinquent loans that never complete. Section 4.4 replaces the completer-conditional median with a Kaplan-Meier median over all loans ever 180 days past due, a completion hazard, a restricted mean survival time and a lower quantile, and Section 5.3 shows that the completer-conditional statistic overstates the delay ratio by roughly half. That is a methodological improvement over the standard reported quantity, and we sell it as one rather than burying it in a limitation.

The classification of states into judicial and non-judicial regimes is taken from Ghent and Kudlyak, whose table 1 classifies the states by foreclosure procedure and recourse [40]. We use the procedural classification only, not their recourse estimates: 21 judicial states, with the five states whose classification is genuinely contested, Hawaii, Massachusetts, Maryland, Nebraska and Rhode Island, held out of the baseline and tested separately under alternative assignments.

### 2.5 Position

The companion single-country study [1] assembled the England and Wales series reused here and specified the attack battery inherited here, in particular the stock-flow convention discipline. It holds the jurisdiction fixed and varies the episode; this paper holds the episode fixed and varies the jurisdiction. It is a successor, not a duplicate.

Stated narrowly, so that it survives contact with every work above: no study measures the realised completed-dispossession flow per 1,000 deep-arrears cases for three enforcement systems at matched arrears severity, bridging their incompatible severity units, Irish and American days past due against English arrears-balance share, with a published crosswalk and a sensitivity grid, on open data, with the resulting ratio pre-attacked on severity mix and on stock-flow convention and reported at its least favourable defensible convention; and no study measures conduct-driven level compression and judicial delay in one design at matched severity. The financial-stability thesis that cross-country arrears and non-performing-loan stocks are not commensurable is directionally anticipated by the supervisory benchmarking programme [14] and by the non-performing-loan resolution literature [8, 9, 10, 11]; this paper's addition is a quantified wedge on realised dispossession flows for systems that programme cannot cover, not the observation that enforcement regimes differ.

## 3 Data

Every series is open, and every series was retrieved by direct download with no registration, no login and no paywall of any kind. Provenance is recorded in Table 1 and in full, with byte counts and sha256 digests, in the project data manifest. Downloads at the scoping gate came to about 10.3 megabytes, plus about 59 megabytes of Irish annual-report PDFs at the data-real gate.

Table 1. Data sources. All licences permit reuse; all downloads were open. Coverage is the span used in this paper, not necessarily the full published span.

| system | source | series used | licence | coverage |
|---|---|---|---|---|
| Ireland | Central Bank of Ireland, Residential Mortgage Arrears and Repossessions Statistics [41] | arrears by days-past-due bucket, accounts in legal proceedings, duration in proceedings, repossessions split on-order against voluntary; PDH and BTL, banks and non-banks | CC BY 4.0 | quarterly 2009Q3 to 2026Q1, 67 quarters, no gap quarters; latest complete quarter 2025Q4 |
| Ireland | Courts Service of Ireland, open data and annual reports [42] | Property (Possession) incoming and resolved by court; Circuit Court orders granted and not granted | CC BY 4.0 (CSV); Irish public sector information (PDF) | annual 2016 to 2024; eight annual report PDFs |
| England and Wales (United Kingdom basis) | FCA and Bank of England, Mortgage Lenders and Administrators Return, table 1.7 [43] | arrears stock by arrears-balance band, new possessions including voluntary, in-possession stock; regulated and non-regulated book | reuse with attribution | quarterly 2007Q1 to 2026Q1, 77 quarters |
| England and Wales | Ministry of Justice, mortgage and landlord possession statistics [44] | possession claims, orders, warrants and county-court repossessions | Open Government Licence v3 | annual 1999 to 2026Q1 |
| United States | Freddie Mac, Single-Family Loan-Level Dataset [45] | origination and monthly performance, state, ever-180-days-delinquent flag, zero-balance disposition code and date | Freddie Mac terms of use (research; no redistribution of rows) | 107 origination quarters 1999Q1 to 2025Q3; 5,350,000 loans |
| United States | FHFA, Foreclosure Prevention, Refinance and FPM Report [46] | Enterprise delinquency buckets and completed foreclosure and third-party sales; Fannie Mae plus Freddie Mac | United States public domain | quarterly 2022Q1 to 2026Q1, 17 quarters |
| Spain | INE, Estadistica sobre Ejecuciones Hipotecarias [47] | foreclosure initiations on habitual dwellings of natural persons | INE open data | quarterly 2014T1 to 2026T1, 49 quarters |
| Spain | CGPJ, Efecto de la crisis en los organos judiciales [48] | foreclosure filings by regional high court; evictions carried out by originating procedure | CGPJ open data | quarterly 2007T1 to 2026T1, 77 quarters; evictions by procedure from 2013T1, 53 quarters |

### 3.1 The jurisdiction label, stated once and marked on every table

One labelling convention governs the headline and is stated here rather than in a limitation. The second matched-severity system is labelled England and Wales throughout, and it is measured on the Mortgage Lenders and Administrators Return, which the FCA and the Bank of England publish on a United Kingdom basis covering the regulated and non-regulated residential book. No England-and-Wales-only regulatory arrears and possession return is published, so the return is used as the England and Wales measure and every table carrying a return figure is marked United Kingdom basis. The residual scope wedge is Scotland and Northern Ireland, which operate their own possession procedures and sit inside the return's coverage but outside the label. The court-stage series that enters the funnel of Section 5.2 is Ministry of Justice data and is genuinely England and Wales, so the stage ratios in that table mix a Ministry of Justice England and Wales numerator with a return United Kingdom denominator; those rows are marked as such in the table itself and not only in the caveats.

### 3.2 The severity units do not match, and that is the paper's central data problem

The systems measure arrears severity in incompatible units. Ireland and the Freddie panel measure days past due. The Mortgage Lenders and Administrators Return measures the arrears balance as a share of the outstanding loan balance, banded from 1.5 per cent upward. Spain publishes no account-level arrears stock at all. The days-against-balance wedge is bridged by an explicit crosswalk with sensitivity bounds, set out in Section 4.3, and the Spanish absence is why Spain is a flows panel and not part of the three-system matched-severity claim. The construction of the England and Wales arrears and possession series from the return, including fields, bands and scope, is set out in full in Appendix C so that the paper is self-contained.

At 2025Q4 the Irish book carries 745,765 accounts outstanding, 41,018 in arrears, 26,449 more than 90 days past due, 16,598 more than 720 days past due, and 5,039 accounts in legal proceedings. That 63 per cent of the over-90-day stock is more than two years deep is the Irish signature the comparison is built on, and it is also the composition confound that Attack 1 exists to address.

The Central Bank arrears buckets changed twice: an over-180-day bucket from 2009Q3 to 2012Q2, an over-720-day bucket from 2012Q3 to 2019Q2, and finer one-to-two, two-to-five, five-to-ten and over-ten-year buckets from 2019Q3. The over-720 splice, direct bucket then sum of the finer buckets, steps by minus 5.5 per cent across the 2019Q2 to 2019Q3 boundary, within the prevailing quarterly decline. Early quarters from 2009Q3 to 2012Q1 carry fewer than four entity-format reporting cells as the non-bank population phased in. The 2026Q1 vintage is partial and no 2026 figure enters any headline or attack cell.

### 3.3 Irish court-side granularity

The Courts Service open CSVs cover incoming and resolved possession cases for 2017 to 2024 only; orders granted, and years before 2017, are annual-report grade. Incoming possession proceedings run from 3,941 in 2017 down to 327 in 2020 and back to 1,135 in 2024, with resolved cases falling from 2,674 to 431 over the same span. We transcribed the orders-granted series from eight annual report PDFs with page-level provenance, cross-checking every value against a later vintage of the same report where one exists (Section 5.2). Orders granted are Circuit Court only; the Circuit Court carries 78 to 94 per cent of incoming possession cases across the years with a published jurisdiction split, 78 per cent in 2017 and 94 per cent in 2024, and the High Court publishes no granted split.

### 3.4 Spanish provenance and translation mapping

The Spanish series are used in their original published form and translated at the field level rather than paraphrased. Table 2 gives the mapping. One parser fact is measured rather than assumed: the CGPJ workbook's TOTAL row stores uncached formula strings for 2012T4 to 2024T2, so the national series is computed as the sum of the seventeen regional high court rows, and that sum equals every numeric TOTAL cell that is present, with a maximum absolute difference of zero across the 31, 10 and 10 cells checked in the three affected blocks.

Table 2. Spanish field translation mapping. Original field names as published by INE and CGPJ, with the English term used in this paper.

| original field | English term used here |
|---|---|
| ejecuciones hipotecarias presentadas | mortgage foreclosure cases filed |
| ejecuciones hipotecarias iniciadas (certificaciones registrales) | foreclosure initiations recorded by the property registrars |
| viviendas habituales de personas fisicas | habitual dwellings of natural persons |
| fincas | registered properties |
| lanzamientos practicados | evictions carried out |
| lanzamientos derivados de ejecucion hipotecaria | evictions arising from mortgage foreclosure |
| lanzamientos derivados de la Ley de Arrendamientos Urbanos | evictions arising from urban tenancy law |
| Tribunal Superior de Justicia (TSJ) | regional high court |

The 2013 and 2014 definitional breaks are located rather than smoothed: the evictions-by-procedure series begins in 2013T1 by design and the registrar-certificate series begins in 2014T1 by design, against a statutory background of the 2012 Code of Good Practice and launch moratorium [5], the Court of Justice ruling in Aziz [6] and the 2013 mortgage-law reform [7]. Pre-2013 completions have no procedure-split public measure, so the Spanish funnel is initiation to completion from 2013 onward, with a filings-only series back to 2007.

### 3.5 The American sample

The Freddie panel is the 30-year fixed conventional book at 50,000 loans per origination quarter, so counts are sample-scaled and only probabilities, survival medians and per-exposure intensities travel across systems, never raw counts. The state field is fully populated. Under the baseline classification the panel holds 2,099,628 judicial and 2,936,154 non-judicial loans, with 304,896 loans in the five ambiguous states held out and 9,322 territory loans excluded. Small counts are handled throughout by reporting counts beside rates and attaching exact intervals; Ireland's 2024 dispossession numerator is 109 properties, and nothing in the headline rests on a cell smaller than the 82-order trough of 2021, which is reported descriptively only.

## 4 Method

### 4.1 The statistic, named before the attack

The abstract-carrying statistic was fixed in the estimation script before any attack was run: the matched-severity dispossession intensity for 2024, defined as completed dispossessions per 1,000 deep-arrears cases in the three systems that publish an arrears-severity stock, together with its two compressions. The first compression is the England and Wales over Ireland intensity ratio, return new lender possessions per 1,000 return arrears cases at the fourth-quarter stock over Irish completed repossessions including voluntary surrender per 1,000 accounts more than 90 days past due at the fourth-quarter stock. The second is the United States judicial over non-judicial delay signature at matched 180-day severity, measured censoring-aware on the Freddie loan-level panel under the Ghent and Kudlyak classification with the five ambiguous states held out. Naming the statistic and then attacking it before defending its construction is what disciplines a cross-system comparison against a specification search.

### 4.2 Intensities and intervals

Each system's dispossession intensity is a completed-dispossession flow over a deep-arrears stock. For system $c$ at severity cut $s$, with $F_c$ completed dispossessions in the calendar year and $N_{c,s}$ deep-arrears cases in the stock,

$$ \lambda_{c,s} \;=\; 1000 \times \frac{F_c}{N_{c,s}} , $$

and the cross-system object is the ratio

$$ \theta_s \;=\; \frac{\lambda_{\mathrm{EW},s}}{\lambda_{\mathrm{IE},s}} \;=\; \frac{F_{\mathrm{EW}} / N_{\mathrm{EW},s}}{F_{\mathrm{IE}} / N_{\mathrm{IE},s}} . $$

For Ireland the numerator is repossessions including voluntary surrender and abandonment, matching the return possession count which also includes voluntary possession, and the denominator is accounts more than 90 days past due at the fourth-quarter stock. For England and Wales the numerator is return new possessions and the denominator is return arrears cases at the fourth-quarter stock. Counts are reported beside every rate.

The dispossession count in each system is treated as a Poisson realisation given the stock, so each intensity carries an exact Poisson interval obtained by inverting the Poisson tail probabilities on the count,

$$ \left[ \tfrac{1}{2}\chi^2_{2F,\,\alpha/2} ,\; \tfrac{1}{2}\chi^2_{2F+2,\,1-\alpha/2} \right] \Big/ N_{c,s} \times 1000 . $$

The ratio carries an exact conditional-binomial interval. Conditioning on the total $F_{\mathrm{EW}} + F_{\mathrm{IE}}$, the England and Wales count is binomial with success probability

$$ \pi \;=\; \frac{\theta_s \, N_{\mathrm{EW},s}}{\theta_s \, N_{\mathrm{EW},s} + N_{\mathrm{IE},s}} , $$

so a Clopper-Pearson interval on $\pi$ maps monotonically to an interval on $\theta_s$ through $\theta_s = \frac{\pi}{1-\pi}\cdot\frac{N_{\mathrm{IE},s}}{N_{\mathrm{EW},s}}$.

These intervals are sampling-only. They condition on the observed stocks and quantify noise in the flow counts alone, not the definitional choices that set the denominator. The primary uncertainty object for the headline is therefore not the sampling interval but the stock-flow convention grid of Section 4.5, which spans the plausible ways of forming the ratio and is reported as a range for each year. The Irish numerator additionally carries non-sampling noise, because the published possession-stock identity balances exactly in only 42.5 per cent of fully populated cells (Section 5.7), so the sampling interval understates total uncertainty on the Irish rate and is read alongside the reconciliation bounds.

### 4.3 The severity crosswalk

The severity-mix attack requires the England and Wales arrears bands, measured as the arrears balance as a share of the loan balance, to be expressed in days past due so they can be matched to Irish and American day counts. The mapping is annuity arithmetic. For a fully amortising loan at annual rate $r$ with $n$ monthly payments remaining, the scheduled monthly payment as a share of the outstanding balance is

$$ m(r,n) \;=\; \frac{i}{1 - (1+i)^{-n}} , \qquad i = \frac{r}{12} , $$

and an arrears balance equal to a share $b$ of the loan balance corresponds to a minimum time past due of

$$ d_{\min}(b) \;=\; 30.44 \times \frac{b}{m(r,n)} \ \text{days} , $$

where 30.44 is the mean number of days in a month. The interpretation is a bound, and the bound direction matters for the attack: a balance share $b$ implies at least $b/m$ months past due, with equality only when payments have stopped entirely, because any partial payment lengthens the time needed to accumulate a given arrears balance. The denominator side of the mapping is therefore conservative for the gap: a balance band maps to a minimum days past due, so the matched England and Wales denominators, if anything, include shallower loans than the Irish day-count cut they are matched to.

The crosswalk carries two distinct axes of sensitivity, which are kept separate. The first is the annuity grid. Because no public United Kingdom loan-level arrears data exists to validate the mapping empirically, $m(r,n)$ is recomputed across a grid of $r$ from 2 to 6 per cent and remaining term from 10 to 25 years, with the central case fixed at $r = 4$ per cent and 20 remaining years, giving $m = 0.606$ per cent per month. Under the central case the 90-day cut maps to a 1.79 per cent balance share, the 180-day cut to 3.58 per cent and the 720-day cut to 14.33 per cent; across the grid these ranges are 1.25 to 3.28, 2.51 to 6.56 and 10.03 to 26.26 per cent respectively. The full band-edge and threshold grid is Appendix Table A1. The second axis is band-edge selection. Because a mapped day-cut generally falls inside a published arrears band rather than on its edge, each Irish cut is matched to a loose England and Wales band edge, the lower edge of the straddled band, including the whole band; a tight edge, the next edge up, dropping the straddled band; and where available a grid-maximum edge. The loose, tight and grid-maximum labels in Section 5.1 are band-edge choices at the central annuity case; the annuity grid is the separate robustness in Appendix Table A1.

### 4.4 The censoring-aware American delay estimator

The American probability of completion given entry into 180-day delinquency carries a Wilson interval. The delay statistic is censoring-aware, which is where it departs from the standard reported quantity in this literature. For every loan $l$ that ever reaches 180 days past due, the pipeline forms a duration $T_l$ in months from that entry to a completed forced sale, defined as a zero-balance disposition code of third-party sale or real-estate-owned disposition, and right-censors at the last observed performance month the loans that never complete. Within regime $g \in \{J, N\}$ the survival function is estimated by the product-limit form

$$ \hat S_g(t) \;=\; \prod_{t_j \le t} \left( 1 - \frac{d_{gj}}{n_{gj}} \right) , $$

with $d_{gj}$ completions and $n_{gj}$ at risk at month $t_j$, and the median time to completion is read off as

$$ \hat t^{\,0.5}_g \;=\; \min \{ t : \hat S_g(t) \le 0.5 \} , \qquad \rho_{\mathrm{KM}} \;=\; \frac{\hat t^{\,0.5}_J}{\hat t^{\,0.5}_N} . $$

The delay ratio is bootstrapped directly, resampling loans with replacement within each regime with 2,000 draws, which gives a genuine interval on the ratio rather than the degenerate integer-month component intervals a completer-only median produces. Because under half of these loans ever complete a forced sale, $\hat S_g$ barely crosses one half and the median sits deep in the sparse right tail, so three censoring-robust magnitudes are carried alongside it. The completion hazard is the same flow-over-stock unit as the Irish and English legs,

$$ h_g \;=\; 1000 \times \frac{C_g}{L_g} , $$

with $C_g$ completions and $L_g$ post-180-day loan-years of exposure. The restricted mean survival time to a common horizon $T$ is

$$ \mathrm{RMST}_g(T) \;=\; \int_0^{T} \hat S_g(u) \, \mathrm{d}u , $$

evaluated at $T = 280$ months at baseline and at the maximum common duration in each window. The third is a lower quantile of time to completion, the 40th percentile, which is reached in both arms and is not tail-fragile. The judicial-slower sign rests on those three, and the median is reported as the direct time ratio with its fragility stated.

### 4.5 The two pre-specified attacks

Attack 1 is severity matching. The concern is composition: 57.9 per cent of Ireland's over-90-day stock is more than 720 days past due at 2024Q4, the England and Wales stock is far shallower, and if deep cases resist dispossession everywhere then an unmatched ratio could reflect the composition of the two books rather than the intensity of enforcement. Each intensity is recomputed at matched arrears depth using the crosswalk, at the 90-day, 180-day and 720-day cuts, with the England and Wales bands taken at the loose, tight and grid-maximum edges that bracket each cut. England and Wales denominators are band counts excluding cases already in possession, and on both sides the numerator is all completed dispossessions attributed to the matched stock under a common upper-bound convention whose properties are set out with the results.

Attack 2 is stock-flow consistency, the lesson inherited from the companion study and the reason that study's headline survived its own scope attack. An intensity is an annual flow divided by a point-in-time stock, and the convention that forms that division is a free choice: which quarter's stock, whether the stock includes cases already in possession, and whether the flow includes voluntary surrender. A ratio of two such intensities can be manufactured by choosing those conventions asymmetrically. Both intensities are therefore recomputed under a common convention grid: the denominator taken at each of the four quarters, at the four-quarter mean and at the prior-year fourth quarter; the England and Wales arrears stock taken including and excluding in-possession cases; and the Irish numerator taken including and excluding voluntary surrender. Because the return possession count includes voluntary possession, the like-for-like scope is voluntary-included on both sides; dropping voluntary surrender from the Irish numerator only is reported as a scope sensitivity and is not used in the headline.

The American classification attack re-runs the delay signature under six schemes: the baseline with the ambiguous set held out; a practice convention assigning Maryland to judicial and the rest of the ambiguous set to non-judicial; the ambiguous set all to judicial; all to non-judicial; the baseline excluding entries into 180-day delinquency in the COVID window from 2020Q2 to 2021Q4; and the baseline restricted to entries between 2007 and 2012.

Under the standing least-favourable-cut rule, the abstract quotes the minimum ratio that any defensible cut produces, matched and convention alike, rather than the most favourable. This converts the apparent multiple-comparisons exposure of running many cuts into a floor.

### 4.6 Determinism

The pipeline is deterministic with a fixed seed of zero. The only stochastic elements are the seeded bootstraps on the American statistics, namely the completer-conditional median bootstrap and the direct Kaplan-Meier delay-ratio bootstrap, both drawing from a generator seeded at zero. A second end-to-end run reproduced every results file byte-identically, checksummed. Measured script runtimes range from 0.7 to 15 seconds.

## 5 Results

### 5.1 Finding 1: the headline, with both attacks already run

Table 3 gives the two matched-severity intensities for 2024 with counts beside rates, as the small-count discipline requires.

Table 3. Matched-severity dispossession intensity, 2024. Ireland: completed repossessions including voluntary surrender per 1,000 accounts more than 90 days past due at 2024Q4. England and Wales: return new possessions per 1,000 return arrears cases at 2024Q4, regulated and non-regulated book, United Kingdom basis (Section 3.1). Intervals are exact Poisson on the count and are sampling-only, conditional on the observed stocks.

| system | dispossessions | deep-arrears stock | per 1,000 | 95% CI (sampling-only) |
|---|---:|---:|---:|---|
| Ireland, more than 90 days past due | 109 | 32,694 | 3.33 | 2.74 to 4.02 |
| England and Wales, all return arrears cases (United Kingdom basis) | 8,209 | 183,658 | 44.70 | 43.74 to 45.67 |

England and Wales dispossesses at 13.4 times the Irish rate per deep-arrears case, with a 95 per cent conditional-binomial interval of 11.1 to 16.2 that is sampling-only. In 2025 the same construction gives Ireland 4.80 per 1,000 on 127 repossessions against a stock of 26,449, and England and Wales 55.59 on 9,418 possessions against 169,426 arrears cases, a ratio of 11.6 (9.7 to 13.8). The two annual ratios are not statistically distinguishable from one another: their intervals overlap substantially, and no claim of a decline between 2024 and 2025 is made.

Both attacks leave the gap intact, and the first of them strengthens it.

Attack 1, severity matching, is reported in full in Table 4. It does not close the gap in any matched cell. The matched ratio ranges from 14.0 at the loosest 90-day match to 28.7 at the widest cut, and stands at 24.0 at the deepest matched cell, per 1,000 cases more than two years in arrears. At that cell England and Wales completes 138.2 dispossessions per 1,000 matched cases a year and Ireland 5.8. The loosest matched cell, 14.0 with an interval of 11.6 to 16.9, is not statistically distinguishable from the unmatched 13.4; the deeper matched cells, from 17.4 upwards, are. The 2025 repetition gives the same pattern, from 12.2 to 25.5.

Table 4. Attack 1, severity-mix matching. England and Wales over Ireland intensity ratio at matched arrears depth, 2024. Matched severity is the Irish day-count cut; the England and Wales cut is the arrears-balance band that maps to it under the crosswalk, taken at the loose, tight and grid-maximum band edges (band-edge selection at the central annuity case). England and Wales denominators are band counts excluding cases already in possession, United Kingdom basis. The per-1,000 intensities are upper bounds in both systems under a common convention (see text). Intervals are conditional-binomial, sampling-only.

| matched severity | England and Wales cut | Ireland per 1,000 | England and Wales per 1,000 | ratio | 95% CI |
|---|---|---:|---:|---:|---|
| more than 90 days | at least 1.5 per cent of balance (loose) | 3.33 | 46.5 | 14.0 | 11.6 to 16.9 |
| more than 90 days | at least 2.5 per cent (tight) | 3.33 | 58.0 | 17.4 | 14.4 to 21.0 |
| more than 90 days | at least 5.0 per cent (grid-max) | 3.33 | 83.9 | 25.2 | 20.8 to 30.4 |
| more than 180 days | at least 2.5 per cent (loose) | 3.82 | 58.0 | 15.2 | 12.6 to 18.3 |
| more than 180 days | at least 5.0 per cent (tight) | 3.82 | 83.9 | 22.0 | 18.2 to 26.5 |
| more than 180 days | at least 7.5 per cent (grid-max) | 3.82 | 109.8 | 28.7 | 23.8 to 34.7 |
| more than 720 days | at least 10 per cent (only available cut) | 5.76 | 138.2 | 24.0 | 19.9 to 29.0 |

The construction is an upper bound applied symmetrically, and its properties determine exactly what the widening does and does not establish. Neither system publishes its dispossession numerator split by arrears severity, so on both sides all completed dispossessions are divided by the deep-arrears stock at the matched cut. Deepening the cut holds each numerator fixed, Ireland at 109 and England and Wales at 8,209, while shrinking each denominator, so the per-1,000 intensities on both sides rise mechanically with depth. We therefore do not read the rising England and Wales cells as a measured increase in the intensity faced by deeper English loans, and we withdraw any such reading. What the table does establish is the claim the attack was set to test. Because Ireland's stock is far deeper than the English stock, with 57.9 per cent of the Irish over-90-day stock more than 720 days past due, the Irish denominator shrinks proportionally less as the cut deepens, so the ratio rises rather than falls. Composition in the direction the critic proposes, that Ireland looks compressed only because its stock is old, cannot produce the observed gap: matching Ireland's depth widens it. Under this symmetric upper-bound convention the matched ratio never falls below the unmatched value, so 13.4 is a floor with respect to the matching operation.

One component of the construction is unambiguously conservative, and it is the denominator crosswalk. A balance band maps to a minimum days past due, because partial payment lengthens the time past due at a given balance share, so the matched England and Wales denominators if anything include shallower loans than the Irish cut they are matched to, which understates the English intensity in each matched cell. The 10 per cent cut sits at about 500 days past due under the central case, and 274 to 718 days across the annuity grid, so even the only available cut for the over-720-day match maps to a minimum below 720 days, in the same conservative direction. What the construction does not do is sign the residual bias in the ratio arising from a numerator severity mix that may differ between the systems; that component is unsigned and we say so.

Attack 1 outcome: SURVIVES, and the gap widens under every matched cut.

Attack 2, stock-flow consistency, is summarised in Table 5, with the full 24-cell grid for 2024 in Appendix Table A6.

Table 5. Attack 2, stock-flow convention grid, like-for-like cells only (Irish numerator including voluntary surrender, matching return voluntary possession). Range across the six denominator conventions and the two England and Wales in-possession scopes.

| year | like-for-like range | least favourable cell | least favourable ratio | 95% CI |
|---|---|---|---:|---|
| 2024 | 13.4 to 14.9 | fourth-quarter stock, including in-possession | 13.4 | 11.1 to 16.2 |
| 2025 | 11.6 to 13.7 | fourth-quarter stock, including in-possession | 11.6 | 9.7 to 13.8 |

No convention brings the two systems within an order of magnitude of one another. The least favourable like-for-like cell is the named fourth-quarter convention itself, 13.4 in 2024 and 11.6 in 2025. Dropping voluntary surrender from the Irish numerator only, which removes 56 of the 109 dispossessions in 2024, pushes the ratio up, to 30.7 at the extreme; it is reported as a scope sensitivity and is not used, because the return possession count includes voluntary possession and the like-for-like scope must match it. Attack 2 outcome: SURVIVES.

Applying the least-favourable-cut rule across every computed cut, matched and convention alike, the floor is 11.6, the 2025 fourth-quarter convention cell, and that is the number the abstract quotes. The per-year floors are 13.4 in 2024 and 11.6 in 2025, and every matched-severity cell lies above both.

The American companion signature separates the two mechanisms as the design predicts, and it is reported censoring-aware. At matched 180-day severity, non-judicial states complete forced sales about 1.45 times as fast as judicial states, a completion hazard of 131 against 90 completions per 1,000 post-180-day loan-years, and at least 1.36 times as fast at the least-favourable state classification. The Kaplan-Meier median time from entry into 180-day delinquency to completed forced sale is 1.23 times longer in judicial states, 125 against 102 months, with a direct-bootstrap 95 per cent interval of 1.13 to 1.32, a magnitude that is tail-fragile because under half of these loans ever complete. The level gap is modest: the probability of forced sale given ever reaching 180 days past due is 0.309 in judicial states (Wilson 0.306 to 0.312, 24,628 of 79,790) against 0.363 in non-judicial states (0.360 to 0.367, 33,320 of 91,685), a level difference of minus 5.5 points, about a 15 per cent relative reduction. Conduct-regulated Ireland shows level compression, dispossession rarely happening at all. The American judicial cell shows delay, dispossession happening later at a similar eventual level. The predicted two-signature contrast is present in the data.

### 5.2 Finding 2: the Irish funnel is saturated, not empty

The Irish enforcement pipeline is not idle. Table 6 walks 1,000 deep-arrears accounts through the two conduct-regulated funnels for 2024. The stages are same-year cross-sections, not entry-cohort probabilities: an order granted in a year does not resolve to a repossession in the same year, because of the pipeline lag between stages, so the ratios describe the standing throughput of the funnel in a calendar year rather than the fate of a tracked cohort. The public aggregates cannot support entry-cohort funnels for either system, which is a stated limit rather than an approximated one, and it is the standing constraint on the cohort form of the design's first research question.

Table 6. Funnel stages per 1,000 deep-arrears cases, 2024, same-year cross-section. Ireland: per 1,000 accounts more than 90 days past due. England and Wales: per 1,000 return arrears cases. The measurement basis of each cell is marked in the row, because the court-stage rows mix a Ministry of Justice England and Wales numerator with a return United Kingdom denominator.

| stage | Ireland | England and Wales | basis of the England and Wales cell |
|---|---:|---:|---|
| in legal proceedings, stock | 141 | not published on a comparable basis | not applicable |
| new proceedings or claims in the year | 35 | 126 | MoJ England and Wales numerator over return United Kingdom denominator |
| orders granted in the year | 4.3 | 80 | MoJ England and Wales numerator over return United Kingdom denominator |
| completed dispossessions in the year | 3.3 | 45 | return United Kingdom numerator and denominator |

Ireland lodges new proceedings against 35 of every 1,000 deep-arrears accounts and already holds 141 of them in legal proceedings, yet grants only 4.3 possession orders and completes only 3.3 dispossessions per 1,000, of which 1.6 on foot of an order. The probability that a decided Circuit Court possession case ends in a granted order is 0.472 (Wilson 0.416 to 0.528) in 2024, which is the same conversion object reported from the 2019 court lists by Kenna [26], recovered here as a machine-extracted annual series. The English court stages convert 126 claims per 1,000 into 80 orders, with an order granted in 0.631 of same-year claims, and 45 dispossessions per 1,000 complete. The two order-conversion figures are constructed differently, one conditional on cases decided and one on same-year claims, and are not directly comparable; they are reported to characterise each funnel, not to be differenced.

The orders-granted series, transcribed at the data-real gate from the annual report PDFs with page-level provenance, is given in Appendix Table A3. Every value is machine-extracted, and all seven cross-vintage restatements agree exactly. Orders granted fell 87 per cent from 2016 to 2024, from 1,088 to 141, while the deep-arrears stock remained the largest in Europe. Granted plus not-granted equals the Circuit Court resolved-by-court count exactly in every year except 2020, where the published table is itself internally short by 20 cases, a discrepancy we record rather than smooth. Not-granted is unpublished for 2018. Orders granted are Circuit Court only, the Circuit Court carrying 78 to 94 per cent of incoming possession cases across the years with a published jurisdiction split. This is the court-side granularity limit the data-real gate required to be pinned, and it is now a documented feature of the released panel rather than an open question.

### 5.3 Finding 3: the American delay signature, sign-robust and modest under censoring

Table 7 reports the American delay signature under six classification schemes on the 5,350,000-loan panel, measured censoring-aware.

Table 7. Judicial against non-judicial forced-sale completion at matched 180-day severity, six classification schemes, censoring-aware. KM median is the Kaplan-Meier median months to completed forced sale over all loans ever 180 days past due, with the loans that never complete right-censored; the delay ratio is the direct-bootstrap ratio with its 95 per cent interval. Hazard is completions per 1,000 post-180-day loan-years. P(completion) is the probability of completed forced sale given ever reaching 180 days past due. Loan counts per scheme are in Appendix Table A2.

| scheme | KM median judicial / non-judicial (months) | KM delay ratio (95% CI) | hazard judicial / non-judicial (ratio) | P(completion) judicial / non-judicial |
|---|---|---|---|---|
| S0 baseline, ambiguous held out | 125 / 102 | 1.23 (1.13 to 1.32) | 90 / 131 (0.69) | 0.309 / 0.363 |
| S1 practice convention, Maryland judicial | 125 / 117 | 1.07 (0.98 to 1.15) | 90 / 122 (0.74) | 0.305 / 0.356 |
| S2 all five ambiguous to judicial | 138 / 102 | 1.35 (1.24 to 1.47) | 87 / 131 (0.66) | 0.301 / 0.363 |
| S3 all five ambiguous to non-judicial | 125 / 117 | 1.07 (0.98 to 1.15) | 90 / 122 (0.74) | 0.309 / 0.351 |
| S4 excluding COVID-era entries, 2020Q2 to 2021Q4 | 65 / 30 | 2.17 (2.06 to 2.23) | 110 / 172 (0.64) | 0.377 / 0.457 |
| S5 GFC-era entries only, 2007 to 2012 | 59 / 24 | 2.46 (2.38 to 2.61) | 109 / 179 (0.61) | 0.444 / 0.541 |

The Kaplan-Meier median is reached in both arms at every scheme, but at the baseline and the two symmetric ambiguous cuts it sits deep in the sparse right tail, because only about 56 to 58 per cent of these loans ever complete a forced sale, so the survival curve barely crosses one half. That is why the median delay ratio is modest, 1.23 at baseline, and why at the least-favourable classification cut, schemes S1 and S3, its 95 per cent interval touches 1, at 0.98 to 1.15. We state that plainly: at that classification the Kaplan-Meier median delay is not statistically distinguishable from no delay at all. The COVID-excluded and GFC-only windows have much higher completion probability, so their medians are reached early and their ratios are larger, 2.17 and 2.46.

The judicial-slower sign is nonetheless robust. Three censoring-robust magnitudes agree at every classification cut, each with an interval excluding the null. The completion hazard, which is the same flow-over-stock unit as the Irish and English legs, is 90 completions per 1,000 post-180-day loan-years in judicial states against 131 in non-judicial states at baseline, a ratio between 0.66 and 0.74 across cuts, so non-judicial states complete forced sales 1.36 to 1.51 times as fast. The restricted mean survival time to a common horizon of 280 months leaves judicial loans 4 to 9 per cent longer in the unresolved post-180-day state, 152.2 against 142.9 months at baseline, with a bootstrap interval excluding 1 at every cut. The 40th-percentile time to completion, a lower quantile reached in both arms and not tail-fragile, is 61 months in judicial states against 31 in non-judicial at baseline, a ratio between 1.6 and 2.1 across cuts. The least-favourable defensible delay magnitude is therefore the completion-flow form: non-judicial states complete forced sales at least 1.36 times as fast as judicial states, 1.45 times at baseline, with the Kaplan-Meier median delay ratio of 1.23 (1.13 to 1.32) carried as the direct time ratio and understood to be tail-fragile.

The completer-conditional statistic is retained as a labelled sensitivity and is not the headline. Among the loans that did complete, the plain median time from 180-day entry to completion was 21 months in judicial states against 11 in non-judicial, a ratio of 1.91 spanning 1.75 to 2.00 across the six schemes. That statistic conditions on completion and so ignores the right-censoring of the majority that never complete, which inflates the ratio by roughly half relative to the censoring-aware median. It is reported to show precisely that, and because it is the quantity the published literature most often reports; it is a reason to prefer the censoring-aware estimator, not a second headline.

The post-180-day completion intensity, 90 completions per 1,000 loan-years of post-180-day exposure in judicial states and 131 in non-judicial, is 27 to 40 times Ireland's 3.3 per 1,000 deep-arrears cases and about twice the English intensity. The units differ, per loan-year of post-default exposure against per case per calendar year, so the comparison is an order-of-magnitude statement rather than a like-for-like ratio. The classification table with a statutory anchor per state ships as a supplementary file, listing the 21 judicial states and the contested statutes for each of the five ambiguous states.

### 5.4 Finding 4: the whole-Enterprise book confirms the loan-level arm

The Freddie loan-level arm is a sample; the FHFA report is the population. Appendix Table A4 gives the whole-Enterprise benchmark, extracted from the FHFA tables with the published internal identities verified: third-party plus foreclosure sales equals the published combined row in all 17 quarters, and the delinquency buckets sum to the published total within rounding. On the combined Fannie Mae and Freddie Mac book of 30.9 million loans, the Enterprises completed 12,059 forced sales in 2024 against a mean 60-plus-day stock of 230,250, or 52.4 per 1,000, ranging from 46.9 to 62.7 across 2022 to 2025, with 343 foreclosure starts per 1,000. On the population book, at a shallower severity grain, the United States completes forced sales at about 16 times Ireland's deep-arrears intensity and slightly above England and Wales, and the loan-level matched-severity figures of Section 5.3 are consistent with these aggregates.

### 5.5 Finding 5: Spain converts filings to evictions at a collapsing rate

Spain has no public account-level arrears stock, so it cannot enter the matched-severity claim and is measured as flows. Appendix Table A5 gives the mortgage evictions carried out per same-year foreclosure filing, which is a ratio of two same-year flows and not a cohort conversion rate: it does not track a set of filings through to their eventual evictions, and no cohort statement is made about it. The ratio moves down across the decade, from 0.31 in 2013 through a peak of 0.82 in 2019 to 0.34 in 2021, 0.27 in 2023, 0.22 in 2024 and 0.14 in 2025, with 23,164 foreclosure filings and 5,073 mortgage evictions in 2024. The Spanish system initiates at scale while the same-year completion ratio falls, a co-movement consistent with the successive moratoria overlays, the 2012 Code of Good Practice and launch moratorium [5], the mortgage-law reform that followed the Court of Justice ruling in Aziz [6, 7], and the later COVID-era and cost-of-living extensions, whose distributional incidence across Spanish households is documented in the evictions literature [49]. This is the panel that the comparative Spanish repossession literature [21] characterises qualitatively; the contribution here is only to put its conversion ratio on the same annual grid as the other systems. With no public arrears stock the severity-matched intensity cannot be computed, which is exactly why Spain sits outside the three-system claim.

### 5.6 Finding 6: Ireland's shadow stock inside the courts

The Irish compression is not queue congestion at the entrance to the courts; it is cases that enter and then do not resolve. Of in-court possession cases past their first hearing at 2024Q4, on a base of 4,615 cases, 39.7 per cent had been past that hearing for more than two years and 23.6 per cent for more than five years. At 2025Q4, on a larger base of 5,039, the figures are 38.0 and 18.5 per cent. Combined with Finding 2, this establishes that the Irish funnel's compression operates after entry: cases enter, sit for years, and exit without dispossession.

### 5.7 Finding 7: the repossession-series reconciliation leaves the headline unaffected

The one data-quality question the Irish repossession series raises is whether cells omitted from the open CSV are structural zeros or suppressed positives. We reconcile it against the published possession-stock identity, that the end-of-quarter in-possession stock equals the beginning stock plus on-order and voluntary additions minus disposals, per entity-format cell. The identity balances exactly in only 42.5 per cent of the 186 fully populated cells, with a maximum residual of 260 and a mean absolute residual of 9.3, so the fully populated cells themselves carry timing and reclassification noise and the identity can bound but not adjudicate individual absences. Of the 58 partially populated cells, 24 are zero-consistent and 34 carry a residual that the absent cell would absorb. Reconstructing those residuals bounds the annual repossession flows: the largest annual understatement is 78 properties in 2018, but in the headline years the bound is a single property, 109 against an upper bound of 110 in 2024 and 127 against 128 in 2025, so the headline is unaffected at two decimal places. The absent cells are a mix rather than pure zero-omission; the reported flows are used and the upper bounds are carried as a sensitivity in Appendix Table A7.

## 6 Discussion

### 6.1 Two enforcement signatures, separated in one design

The central empirical result is that two mechanisms which look alike within a single country, both producing few dispossessions, separate once the jurisdiction is varied and the severity is matched.

Conduct regulation is associated with a compressed level. In Ireland the Code of Conduct on Mortgage Arrears [2] and the enforcement lacuna of the Dunne judgment [3] together accompany a rare dispossession outcome conditional on deep arrears: 3.3 completions per 1,000 accounts more than 90 days past due, and a gap to England and Wales that widens rather than closes when arrears depth is matched. Judicial process is associated with delay and only a modest level gap. In the United States non-judicial states complete forced sales about 1.45 times as fast as judicial states at matched severity, the censoring-aware median time to completion is 1.23 times longer in judicial states though tail-fragile, and the eventual probability of forced sale differs by 5.5 points, about a 15 per cent relative reduction. That is small relative to the timing gap and far smaller than the order-of-magnitude level gap between Ireland and England and Wales. England and Wales sits between the two as a conduct-regulated system that nonetheless completes at an order of magnitude above Ireland, which locates the Irish outcome as an extreme of conduct-driven compression rather than a generic feature of regulated books.

The separation matters because the two signatures imply different things about what an arrears stock represents. A judicial delay is a queue: the cases are moving, slowly, towards a resolution whose eventual distribution is close to the non-judicial benchmark, which is the delay-without-prevention finding of the American literature [37, 38] recovered here under censoring. A conduct-driven compression is not a queue but a reservoir: the Irish cases enter the courts, and then two-fifths of them sit past their first hearing for more than two years without resolving. The distinction is invisible to a single-country study, including to the two single-country studies whose objects overlap with the funnel stages measured here [25, 26], and recovering it is the reason for the cross-system design.

### 6.2 What compression means for financial-stability monitoring

The finding has a direct implication for how deep-arrears and non-performing-loan stocks are read in stability monitoring [8, 9, 10]. A given stock of loans more than 90 days past due is not a given quantity of latent loss crystallisation. In a non-judicial American state that stock converts to completed sales at 131 per 1,000 loan-years of post-default exposure; in Ireland the comparable deep-arrears stock converts at 3.3 per 1,000 cases a year. The same headline arrears number therefore carries different implications for expected loss timing, for collateral turnover and for the pace at which a book cleans, depending on the enforcement regime.

This is the point at which the paper meets the published cross-country evidence head on. The dependent variable in the standard cross-country study of mortgage arrears and institutions is the arrears stock ratio [12], and the standard cross-country data source publishes arrears and repossession series side by side while conceding that they are not comparable [13]. The wedge measured here is the size of the correction that conditioning on the enforcement funnel would apply: between two conduct-regulated European systems, at matched arrears depth, realised dispossession intensity differs by a factor of at least 11.6 and by 24.0 at the deepest matched cell. A monitor comparing arrears stocks across those systems without conditioning on the funnel is comparing quantities that are not commensurable, and the supervisory benchmarking programme that comes closest to correcting for this [14] cannot reach either post-Brexit England and Wales or the United States, which is where an open-data measurement earns its place.

The Irish case is where this matters most, because compression does not remove the loss, it defers and accumulates it. The reservoir of long-duration in-court cases is a stock of unrealised outcomes that conduct regulation has held open. That may be a defensible social choice about dispossession, and this paper takes no position on it, but it converts a flow problem into a stock problem, and the stock is now the largest deep-arrears reservoir in Europe: the kind of unresolved-exposure overhang that the non-performing-loan and zombie-lending literature associates with weaker subsequent lending and restructuring [11], and that the Irish loan-level literature documents from the inside [30, 31]. The monitoring implication is that the informative Irish quantity is not the dispossession flow, which is small by design, but the age structure of the in-court stock, which Finding 6 shows is ageing.

### 6.3 What the paper does not claim

The comparison is descriptive and we claim no causal identification of any institution's effect. The cross-system differences are contrasts of enforcement regimes at a fixed point in the cycle, not treatment effects, and the two attacks rule out the two most mechanical alternative explanations, arrears composition and stock-flow convention, rather than establishing causality. Readers wanting causal estimates of court severity on outcomes within a single system are better served by the discontinuity design of Montebruno, Silva and Szumilo [25] or by the Irish enforcement-lapse design of O'Malley [29]; this paper supplies the between-system magnitudes those designs cannot see.

The matched-severity claim is a three-system claim, Ireland, England and Wales and the United States, and within the United States it is a within-country contrast. Spain is a flows-and-events panel because it publishes no arrears stock, and no matched-severity statement is made about it. The England and Wales label is applied to a return published on a United Kingdom basis, for the reason and with the residual wedge set out in Section 3.1, and the court-stage rows of Table 6 mix that denominator with an England and Wales numerator, which is marked in the table.

The crosswalk that bridges the balance-against-days wedge is annuity arithmetic rather than loan-level validation, because no public United Kingdom loan-level arrears data exists, so every matched figure is reported across the annuity grid and the band-edge selection, and the matched intensities are upper bounds whose ratio carries an unsigned residual bias from any difference in numerator severity mix. The American severity match is at 180 days; a deeper American cut would require the monthly performance strings and is left as an extension. Stage ratios are same-year cross-sections rather than entry-cohort probabilities, because the public aggregates cannot support cohort funnels for either aggregate system. Finally, the Irish orders stage is Circuit Court only, and the 2020 published table is internally short by 20 cases, both recorded rather than adjusted.

## 7 Conclusion

A household that falls the same distance behind on its mortgage faces a probability of losing its home that differs across enforcement systems by an amount no single-country study can see, and by an amount that the severity of its arrears cannot account for. Per 1,000 accounts more than 90 days in arrears in 2024, England and Wales completed 44.70 dispossessions and Ireland 3.33, a ratio of 13.4 with a sampling interval of 11.1 to 16.2.

The ratio was attacked before it was defended, and it survived both attacks. Severity matching, the composition confound, did not close the gap: it widened it in every matched cell, to 24.0 at the deepest match on cases more than two years past due, because Ireland's stock is so much deeper that matching shrinks the Irish denominator proportionally less. A stock-flow convention grid never took the like-for-like ratio below 13.4 in 2024 or 11.6 in 2025. Under the least-favourable-cut rule the number carried forward is at least 11.6, and the 2024 and 2025 ratios are not distinguishable from one another.

The United States separated the two enforcement mechanisms the design was built to distinguish. At matched 180-day severity, non-judicial states complete forced sales at least 1.36 times as fast as judicial states and 1.45 times at baseline, with only a 5.5-point difference in the eventual probability of forced sale: delay without matched-severity level compression. Measured censoring-aware, the direct time ratio is a modest 1.23 and, at the least-favourable state classification, not distinguishable from 1, which is a correction to the completer-conditional magnitudes that this literature usually reports and that this paper's own earlier construction produced. Conduct regulation compresses the level; judicial process adds delay.

Ireland's funnel is saturated rather than empty. It holds 141 of every 1,000 deep-arrears accounts in legal proceedings, grants 4.3 orders and completes 3.3 dispossessions per 1,000, and two-fifths of its in-court stock has been past a first hearing for more than two years. That converts a dispossession-flow question into an ageing-stock question, and stability monitoring should read it as such: a deep-arrears stock is not commensurable across enforcement regimes, and the wedge is measured here, on three systems, at matched severity, at its least favourable defensible convention. The evidence is assembled entirely from open sources with recorded provenance, so every number can be recomputed, which is the property that lets a cross-system institutional comparison rest on public data rather than on any one jurisdiction's confidential records.

## References

[1] Zhane, K. (2026). Arrears Without Possessions: The UK Mortgage Forbearance Wedge Is Confined to the Regulatory Perimeter. Companion working paper (UK-16), PhD-by-publication programme. Working paper.

[2] Central Bank of Ireland (2013). Code of Conduct on Mortgage Arrears. Central Bank of Ireland, revised 2013, as amended. https://www.centralbank.ie/docs/default-source/Regulation/consumer-protection/other-codes-of-conduct/24-gns-4-2-7-2013-ccma.pdf

[3] Start Mortgages Ltd and others v Gunn and others [2011] IEHC 275 (High Court of Ireland, Dunne J., 25 July 2011). https://www.bailii.org/ie/cases/IEHC/2011/H275.html

[4] Financial Conduct Authority. Mortgages and Home Finance: Conduct of Business sourcebook (MCOB), FCA Handbook, chapter 13 (arrears, payment shortfalls and repossessions); and HM Treasury, the Financial Conduct Authority and participating lenders (2023). Mortgage Charter. GOV.UK, June 2023. The Mortgage Charter is a separate voluntary agreement published alongside, not inside, the FCA Handbook.

[5] Real Decreto-ley 6/2012, de 9 de marzo, de medidas urgentes de proteccion de deudores hipotecarios sin recursos (Code of Good Practice), and Real Decreto-ley 27/2012, de 15 de noviembre, de medidas urgentes para reforzar la proteccion a los deudores hipotecarios (launch moratorium). Boletin Oficial del Estado, Spain. https://www.boe.es/buscar/act.php?id=BOE-A-2012-3394 and https://www.boe.es/buscar/act.php?id=BOE-A-2012-14115

[6] Court of Justice of the European Union (2013). Mohamed Aziz v Caixa d'Estalvis de Catalunya, Tarragona i Manresa (Catalunyacaixa), Case C-415/11, judgment of 14 March 2013. ECLI:EU:C:2013:164. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:62011CJ0415

[7] Ley 1/2013, de 14 de mayo, de medidas para reforzar la proteccion a los deudores hipotecarios, reestructuracion de deuda y alquiler social. Boletin Oficial del Estado, Spain. https://www.boe.es/buscar/act.php?id=BOE-A-2013-5073

[8] European Systemic Risk Board (2019). Macroprudential approaches to non-performing loans. European Systemic Risk Board, Frankfurt, January 2019.

[9] Aiyar, S., Bergthaler, W., Garrido, J. M., Ilyina, A., Jobst, A., Kang, K., Kovtun, D., Liu, Y., Monaghan, D., and Moretti, M. (2015). A Strategy for Resolving Europe's Problem Loans. IMF Staff Discussion Note SDN/15/19, International Monetary Fund, Washington DC.

[10] European Central Bank (2017). Guidance to banks on non-performing loans. ECB Banking Supervision, Frankfurt, March 2017.

[11] Caballero, R. J., Hoshi, T., and Kashyap, A. K. (2008). Zombie Lending and Depressed Restructuring in Japan. American Economic Review, 98(5), 1943-1977. DOI 10.1257/aer.98.5.1943.

[12] Stanga, I., Vlahu, R., and de Haan, J. (2020). Mortgage arrears, regulation and institutions: Cross-country evidence. Journal of Banking and Finance, 118, 105889. DOI 10.1016/j.jbankfin.2020.105889.

[13] European Mortgage Federation (2025). Hypostat 2025: A Review of Europe's Mortgage and Housing Markets. EMF-ECBC, Brussels. Thirty-one European countries plus nine others, data to end-2024.

[14] European Banking Authority (2020). Report on the benchmarking of national loan enforcement frameworks, response to the European Commission Call for Advice. EBA, Paris, 18 November 2020. Loan-by-loan collection from more than 160 banks in 27 Member States covering about 1.2 million loans under enforcement.

[15] van Hoenselaar, F., Cournede, B., De Pace, F., and Ziemann, V. (2021). Mortgage finance across OECD countries. OECD Economics Department Working Papers No. 1693, OECD Publishing, Paris. DOI 10.1787/f97d7fe0-en.

[16] European Commission (2019). Study on the analysis of the individual and collective loan enforcement laws in the EU Member States. Publications Office of the European Union, Luxembourg.

[17] Djankov, S., McLiesh, C., and Shleifer, A. (2007). Private credit in 129 countries. Journal of Financial Economics, 84(2), 299-329. DOI 10.1016/j.jfineco.2006.03.004.

[18] Djankov, S., Hart, O., McLiesh, C., and Shleifer, A. (2008). Debt Enforcement around the World. Journal of Political Economy, 116(6), 1105-1149. DOI 10.1086/595015.

[19] World Bank (2020). Doing Business 2020: Comparing Business Regulation in 190 Economies. Enforcing Contracts and Resolving Insolvency indicators. World Bank, Washington DC.

[20] Chapter 22, Mortgage Markets and Foreclosure Processes in Europe and the United States, in Enoch, C., Everaert, L., Tressel, T., and Zhou, J.-P. (eds.) (2014). From Fragmentation to Financial Integration in Europe. International Monetary Fund, Washington DC. Cited without an author attribution because the chapter's authorship could not be independently verified.

[21] Cano Fuentes, G., Etxezarreta Etxarri, A., Dol, K., and Hoekstra, J. (2013). From Housing Bubble to Repossessions: Spain Compared to Other West European Countries. Housing Studies, 28(8), 1197-1217. DOI 10.1080/02673037.2013.818622.

[22] Kenna, P., Nasarre-Aznar, S., Sparkes, P., and Schmid, C. U. (eds.) (2018). Loss of Homes and Evictions across Europe: A Comparative Legal and Policy Examination. Edward Elgar, Cheltenham. ISBN 9781788116985.

[23] Gerlach-Kristen, P., and Lyons, S. (2018). Determinants of mortgage arrears in Europe: evidence from household microdata. International Journal of Housing Policy, 18(4), 545-567. DOI 10.1080/19491247.2017.1357398.

[24] Scanlon, K., Lunde, J., and Whitehead, C. (2011). Responding to the housing and financial crises: mortgage lending, mortgage products and government policies. International Journal of Housing Policy, 11(1), 23-49. DOI 10.1080/14616718.2011.548585.

[25] Montebruno, P., Silva, O., and Szumilo, N. (2025). Judge Dread: Court severity, repossession risk and demand in mortgage and housing markets. The Economic Journal, 135(669), 1677-1710. DOI 10.1093/ej/ueaf006.

[26] Kenna, P. (2020). A Lost Decade: Study on Mortgage Possession Court Lists in Ireland. Centre for Housing Law, Rights and Policy, National University of Ireland Galway.

[27] Aron, J., and Muellbauer, J. (2016). Modelling and forecasting mortgage delinquency and foreclosure in the UK. Journal of Urban Economics, 94, 32-53. DOI 10.1016/j.jue.2016.03.005.

[28] Goodman, L., and Zhu, J. (2024). Preventing Foreclosures: What Has Been Done? What Is to Come? Urban Institute, Washington DC, July 2024.

[29] O'Malley, T. (2021). The Impact of Repossession Risk on Mortgage Default. The Journal of Finance, 76(2), 623-650. DOI 10.1111/jofi.12990.

[30] McCann, F. (2017). Resolving a Non-Performing Loan crisis: The ongoing case of the Irish mortgage market. Central Bank of Ireland Research Technical Paper 10/RT/17; also European Systemic Risk Board Working Paper Series No. 71, February 2018.

[31] Labonne, C., McCann, F., and O'Malley, T. (2021). Delivering debt relief through the banking sector: Lessons from the Irish mortgage market. Central Bank of Ireland Research Technical Paper 6/RT/21; also circulated by the Federal Reserve Bank of Boston, 2021.

[32] Kelly, R., and O'Malley, T. (2016). The good, the bad and the impaired: A credit risk model of the Irish mortgage market. Journal of Financial Stability, 22, 1-9. DOI 10.1016/j.jfs.2015.09.005.

[33] Kelly, R., and McCann, F. (2016). Some defaults are deeper than others: Understanding long-term mortgage arrears. Journal of Banking and Finance, 72, 15-27. DOI 10.1016/j.jbankfin.2016.07.006.

[34] Lydon, R., and McCann, F. (2017). The income distribution and the Irish mortgage market. Central Bank of Ireland Economic Letter, Vol. 2017 No. 5 (05/EL/17).

[35] Danne, C., and McGuinness, A. (2016). Mortgage modifications and loan performance. Central Bank of Ireland Research Technical Paper 05/RT/16.

[36] Mian, A., Sufi, A., and Trebbi, F. (2015). Foreclosures, House Prices, and the Real Economy. The Journal of Finance, 70(6), 2587-2634. DOI 10.1111/jofi.12310.

[37] Gerardi, K., Lambie-Hanson, L., and Willen, P. S. (2013). Do borrower rights improve borrower outcomes? Evidence from the foreclosure process. Journal of Urban Economics, 73(1), 1-17. DOI 10.1016/j.jue.2012.06.003.

[38] Cordell, L., Geng, L., Goodman, L. S., and Yang, L. (2015). The Cost of Foreclosure Delay. Real Estate Economics, 43(4), 916-956. DOI 10.1111/1540-6229.12107.

[39] Demiroglu, C., Dudley, E., and James, C. M. (2014). State Foreclosure Laws and the Incidence of Mortgage Default. Journal of Law and Economics, 57(1), 225-280. DOI 10.1086/674868.

[40] Ghent, A. C., and Kudlyak, M. (2011). Recourse and Residential Mortgage Default: Evidence from US States. The Review of Financial Studies, 24(9), 3139-3186. DOI 10.1093/rfs/hhr055.

[41] Central Bank of Ireland (2026). Residential Mortgage Arrears and Repossessions Statistics. Open data, opendata.centralbank.ie, quarterly 2009Q3 to 2026Q1, retrieved 23 July 2026. CC BY 4.0. https://opendata.centralbank.ie/dataset/23075b1d-a112-4ae8-b1b2-f52eea3c2a6e

[42] Courts Service of Ireland (2017 to 2024). Annual Reports and open case-statistics data. courts.ie and data.courts.ie, retrieved 24 July 2026. https://data.courts.ie/

[43] Financial Conduct Authority and Bank of England (2026). Mortgage Lenders and Administrators Return (MLAR) statistics, table 1.7. United Kingdom, regulated and non-regulated book, quarterly 2007Q1 to 2026Q1. https://www.fca.org.uk/data/mortgage-lending-statistics

[44] Ministry of Justice (2026). Mortgage and landlord possession statistics, England and Wales. GOV.UK, annual and quarterly to 2026Q1. Open Government Licence v3. https://www.gov.uk/government/collections/mortgage-and-landlord-possession-statistics

[45] Freddie Mac (2026). Single-Family Loan-Level Dataset. freddiemac.com, standard 30-year fixed sample, origination quarters 1999Q1 to 2025Q3. https://www.freddiemac.com/research/datasets/sf-loanlevel-dataset

[46] Federal Housing Finance Agency (2026). Foreclosure Prevention, Refinance and FPM Report, first quarter 2026. FHFA, Washington DC. https://www.fhfa.gov/document/d/fprp/foreclosure-prevention-refi-fpm-report-1q2026

[47] Instituto Nacional de Estadistica (2026). Estadistica sobre Ejecuciones Hipotecarias (EH). INE, jaxiT3 series, quarterly 2014T1 to 2026T1. https://www.ine.es/jaxiT3/Datos.htm?t=7709

[48] Consejo General del Poder Judicial (2026). Efecto de la crisis en los organos judiciales: series por Tribunal Superior de Justicia. CGPJ, quarterly 2007T1 to 2026T1. https://www.poderjudicial.es/cgpj/es/Temas/Estadistica-Judicial/Estudios-e-Informes/Efecto-de-la-Crisis-en-los-organos-judiciales/Efecto-de-la-Crisis-en-los-organos-judiciales

[49] Gutierrez, A., and Delclos, C. (2016). The uneven distribution of evictions as new evidence of urban inequality: A spatial analysis approach in two Catalan cities. Cities, 56, 101-108. DOI 10.1016/j.cities.2016.04.007.

## Appendix

### Appendix A. Supplementary tables

Table A1. Severity crosswalk grid. Days-past-due equivalent of each England and Wales arrears-balance band edge, and balance-share equivalent of each Irish day-count threshold, under the central case ($r = 4$ per cent, 20 remaining years, $m = 0.606$ per cent per month) and across the annuity grid ($r$ from 2 to 6 per cent, remaining term 10 to 25 years).

| band edge, share of balance | central days | grid-minimum days | grid-maximum days |
|---|---:|---:|---:|
| 1.5 per cent | 75 | 41 | 108 |
| 2.5 per cent | 126 | 69 | 180 |
| 5.0 per cent | 251 | 137 | 359 |
| 7.5 per cent | 377 | 206 | 539 |
| 10.0 per cent | 502 | 274 | 718 |

| days-past-due threshold | central share | grid-minimum share | grid-maximum share |
|---|---:|---:|---:|
| 90 days | 1.79 per cent | 1.25 per cent | 3.28 per cent |
| 180 days | 3.58 per cent | 2.51 per cent | 6.56 per cent |
| 720 days | 14.33 per cent | 10.03 per cent | 26.26 per cent |

Table A2. United States judicial classification, six schemes. Loan counts and completion outcomes per scheme, Freddie loan-level panel. Baseline follows Ghent and Kudlyak [40] table 1: 21 judicial states, ambiguous set of Hawaii, Massachusetts, Maryland, Nebraska and Rhode Island held out, territories excluded. The full state-level classification with a statutory anchor per state ships as a processed data file. Censoring-aware delay statistics for these schemes are in Table 7.

| scheme | judicial loans | judicial ever-180-day | judicial completions | non-judicial loans | non-judicial ever-180-day | non-judicial completions |
|---|---:|---:|---:|---:|---:|---:|
| S0 baseline | 2,099,628 | 79,790 | 24,628 | 2,936,154 | 91,685 | 33,320 |
| S1 practice, Maryland judicial | 2,215,716 | 83,948 | 25,647 | 3,124,962 | 96,665 | 34,404 |
| S2 ambiguous to judicial | 2,404,524 | 88,928 | 26,731 | 2,936,154 | 91,685 | 33,320 |
| S3 ambiguous to non-judicial | 2,099,628 | 79,790 | 24,628 | 3,241,050 | 100,823 | 35,423 |
| S4 excluding COVID entries | 2,084,394 | 64,558 | 24,360 | 2,916,625 | 72,158 | 33,002 |
| S5 GFC-era entries only | 37,461 | 36,833 | 16,352 | 45,073 | 43,763 | 23,690 |

Table A3. Circuit Court possession orders granted and not granted, Ireland, 2016 to 2024, transcribed from Courts Service annual reports with page-level provenance. Not published is shown as n/p.

| year | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| orders granted | 1,088 | 878 | 700 | 443 | 125 | 82 | 208 | 212 | 141 |
| orders not granted | 1,904 | 1,153 | n/p | 902 | 335 | 353 | 340 | 169 | 158 |

Table A4. Whole-Enterprise (Fannie Mae plus Freddie Mac) foreclosure intensity, per 1,000 loans 60 or more days past due. Mean 60-plus stock is the annual mean of the quarterly stock. Extracted from the FHFA tables with the published internal identities verified.

| year | completed forced and third-party sales | foreclosure starts | mean 60-plus stock | sales per 1,000 60-plus | starts per 1,000 60-plus |
|---|---:|---:|---:|---:|---:|
| 2022 | 13,375 | 76,032 | 285,500 | 46.9 | 266.3 |
| 2023 | 14,380 | 75,948 | 229,500 | 62.7 | 330.9 |
| 2024 | 12,059 | 78,949 | 230,250 | 52.4 | 342.9 |
| 2025 | 13,127 | 94,768 | 242,500 | 54.1 | 390.8 |

Table A5. Spain, foreclosure filings and mortgage evictions carried out, full annual series 2013 to 2025. Filings are CGPJ foreclosure cases filed; evictions are evictions carried out arising from mortgage foreclosure. Evictions per filing is a ratio of two same-year flows, not a cohort conversion rate.

| year | filings | mortgage evictions | evictions per filing |
|---|---:|---:|---:|
| 2013 | 82,688 | 25,811 | 0.31 |
| 2014 | 80,785 | 28,877 | 0.36 |
| 2015 | 68,165 | 29,225 | 0.43 |
| 2016 | 48,410 | 26,397 | 0.55 |
| 2017 | 30,094 | 22,330 | 0.74 |
| 2018 | 27,404 | 18,945 | 0.69 |
| 2019 | 17,411 | 14,193 | 0.82 |
| 2020 | 20,460 | 6,915 | 0.34 |
| 2021 | 27,874 | 10,103 | 0.36 |
| 2022 | 24,935 | 8,509 | 0.34 |
| 2023 | 19,577 | 5,260 | 0.27 |
| 2024 | 23,164 | 5,073 | 0.22 |
| 2025 | 31,416 | 4,346 | 0.14 |

Table A6. Stock-flow convention grid, full cells, 2024. Denominator convention across the four quarters, the four-quarter mean and the prior-year fourth quarter; England and Wales arrears stock including and excluding in-possession cases (United Kingdom basis); Irish numerator including voluntary surrender (like-for-like) and on-order only (scope sensitivity, not used). The like-for-like cells are the including-voluntary rows.

| denominator | England and Wales scope | Ireland numerator | Ireland per 1,000 | England and Wales per 1,000 | ratio |
|---|---|---|---:|---:|---:|
| Q1 | including in-possession | including voluntary | 3.04 | 43.05 | 14.1 |
| Q1 | excluding in-possession | including voluntary | 3.04 | 44.46 | 14.6 |
| Q2 | including in-possession | including voluntary | 3.12 | 43.04 | 13.8 |
| Q2 | excluding in-possession | including voluntary | 3.12 | 44.56 | 14.3 |
| Q3 | including in-possession | including voluntary | 3.20 | 44.00 | 13.8 |
| Q3 | excluding in-possession | including voluntary | 3.20 | 45.63 | 14.3 |
| Q4 | including in-possession | including voluntary | 3.33 | 44.70 | 13.4 |
| Q4 | excluding in-possession | including voluntary | 3.33 | 46.52 | 14.0 |
| mean of four quarters | including in-possession | including voluntary | 3.17 | 43.69 | 13.8 |
| mean of four quarters | excluding in-possession | including voluntary | 3.17 | 45.28 | 14.3 |
| prior-year Q4 | including in-possession | including voluntary | 3.00 | 43.45 | 14.5 |
| prior-year Q4 | excluding in-possession | including voluntary | 3.00 | 44.68 | 14.9 |
| Q4 | including in-possession | on-order only | 1.62 | 44.70 | 27.6 |
| Q4 | excluding in-possession | on-order only | 1.62 | 46.52 | 28.7 |
| prior-year Q4 | excluding in-possession | on-order only | 1.46 | 44.68 | 30.7 |

Table A7. Central Bank of Ireland repossession-flow reconciliation, annual bounds. Reported is the published repossession flow; upper is the flow after reconstructing the residual that a suppression-type absent cell would absorb. Years with a zero gap are omitted. Headline years carry a bound of a single property.

| year | reported | upper bound | gap |
|---|---:|---:|---:|
| 2014 | 1,771 | 1,825 | 54 |
| 2015 | 2,376 | 2,393 | 17 |
| 2017 | 3,413 | 3,419 | 6 |
| 2018 | 1,303 | 1,381 | 78 |
| 2022 | 128 | 129 | 1 |
| 2023 | 113 | 114 | 1 |
| 2024 | 109 | 110 | 1 |
| 2025 | 127 | 128 | 1 |

### Appendix B. Reproduction and archival

The analysis runs as nine deterministic scripts with a fixed seed of zero, executed in order: FHFA table extraction with internal identities verified (01), Irish orders-granted transcription with page-level provenance (02), United States judicial classification under six schemes (03), the severity crosswalk with grid bounds (04), the Central Bank repossession-cell reconciliation (05), the named headline statistic (06), the two pre-specified attacks (07), the supporting funnel matrices and panels (08), and the censoring-aware Kaplan-Meier United States delay signature (09), which was added at revision to replace the completer-conditional median as the headline delay statistic. Machine-readable outputs are written to nine JSON files, one per step, and the project results file is the single source of truth for every number reported above, including the appendix bounding exercises. The only stochastic elements are the seeded bootstraps on the United States statistics; a second end-to-end run reproduced every results file byte-identically, checksummed. Measured runtimes are 1.2, 2.6, 12.5, 0.7, 0.8, 1.0, 0.9, 1.0 and 15 seconds for scripts 01 through 09.

The pipeline is Python with the numeric stack pinned in the workspace requirements file, and the environment version and the sha256 digests of every raw input are recorded in the project data manifest so that a run can be reproduced exactly; the manifest also carries the Spanish-to-English field mapping reproduced as Table 2. The code, the processed intermediate tables and the JSON outputs are archived in the project repository; the small licence-permitting inputs travel with it, while the bulk raw data are not redistributed but are recoverable from the manifest URLs and digests. Every source is open, with no registration, login or paywall, with one licence caveat: the Freddie Mac Single-Family Loan-Level Dataset may not be redistributed row by row under its terms of use, so the United States arm is reproduced by the reader's own licensed pull of that dataset against the origination-quarter and field list documented here and in the manifest, after which the pipeline reproduces every United States figure deterministically.

### Appendix C. Construction of the England and Wales arrears and possession series

So that the paper is self-contained and does not depend on the companion study [1] for its construction, the England and Wales arrears and possession series are read directly from the FCA and Bank of England Mortgage Lenders and Administrators Return, table 1.7, which reports the regulated and non-regulated residential mortgage book on a United Kingdom basis for the reason set out in Section 3.1. The fields used are three. The first is the count of accounts in arrears by arrears-balance band, where the band is the arrears balance expressed as a percentage of the outstanding loan balance, published as 1.5 to under 2.5 per cent, 2.5 to under 5 per cent, 5 to under 7.5 per cent, 7.5 to under 10 per cent, and 10 per cent or more. The second is the count of properties taken into possession in the quarter, which includes voluntary possession and surrender, matching the Irish numerator scope. The third is the stock of properties in possession at quarter end.

The arrears-cases denominator in the headline is the sum of the arrears-balance bands at the fourth-quarter stock, 183,658 accounts in 2024 and 169,426 in 2025. The matched-severity denominators in Section 5.1 restrict this sum to the bands at or above the crosswalk-selected edge and exclude the in-possession stock. The possession numerator is the four-quarter sum of new possessions in the calendar year, 8,209 in 2024 and 9,418 in 2025. No definitional splice is required within the window used here, 2007Q1 to 2026Q1: the return arrears bands are on a single basis throughout, unlike the Central Bank of Ireland day-count buckets, whose two redefinitions are handled in Section 3.2. The band edges named here are exactly the edges the severity crosswalk of Section 4.3 maps to days past due, so the loose, tight and grid-maximum cuts of Table 4 correspond to taking the sum from the 1.5 per cent, 2.5 per cent and 5.0 per cent edges upward respectively at the 90-day match, and analogously for the deeper matches.
