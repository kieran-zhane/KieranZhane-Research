# Backtesting a Supervisory Climate Stress Test: A Validation Protocol and a Pooling Artefact in Sectoral Credit Rankings

Target journal: Journal of Banking Regulation (alternative: International Review of Financial Analysis; floor: Journal of Financial Regulation and Compliance)
Manuscript status: v2 adversarial reverification repair (Rev 5), 2026-08-07. All empirical values reproduce from the open pipeline in `code/` and are recorded in `RESULTS.md` (see Data and code availability).

---

## Abstract

Supervisory climate stress tests now inform capital planning at the largest banks, yet none of their credit-loss projections has been confronted with a realised credit outcome, and no protocol exists for doing so. This paper contributes a reusable, open validation protocol for supervisory climate scenario exercises and applies it in the first backtest of such an exercise's credit-loss projections. The Bank of England's 2021 Climate Biennial Exploratory Scenario (CBES) published projected 30-year credit-impairment changes for seven climate-vulnerable sectors, printed in three risk-channel classes. Using record-level Insolvency Service data for England and Wales, reconciled exactly to the published official statistics, we confront the Late Action sectoral ranking with realised insolvency over the 2021-2024 energy crisis. Pooled across the seven sectors the ranking correlates negatively with realised excess insolvency (Spearman $\rho = -0.321$, $n = 7$, exact $p = 0.498$), but that pooled figure is an artefact of combining the three risk-channel classes the chart prints separately: within each class the projected ordering matches the realised ordering exactly at the headline specification ($\rho = +1.000$ in all three, on official counts, on broad counts and on rates per active company), and the same pooled negative appears in pre-shock placebo windows containing no energy shock (median $-0.368$), so it is not a property of the energy crisis. Over the paper's full derived space of 24,840 admissible specifications the backtest's sign is unidentified, and both directions reach nominal significance. Aggregate excess insolvencies were large ($+33.4\%$) and fell on low-energy-intensity services, while targeted energy-bill support was concentrated on precisely the sectors the scenario flags, an endogenous-policy blind spot for any scenario that omits the fiscal reaction function. The validation lesson is self-demonstrating: a protocol that renders a chart without reading the classes printed on it manufactures exactly the negative reading this exercise first drew. Sectoral projections were digitised by the authors from Chart 4.4, © Bank of England.

## Highlights

- First open validation protocol for backtesting supervisory climate stress tests.
- Pooled CBES Late Action rank correlation is negative but is a pooling artefact.
- Within each printed risk-channel class the projected ordering was exactly right.
- The pooled negative also appears in pre-shock placebo windows (median -0.37).
- Sign unidentified over 24,840 specifications; both signs reach nominal significance.

JEL codes: G21, G28, G33, Q41, Q54
Keywords: climate stress testing; scenario analysis; backtesting; validation protocol; corporate insolvency; energy crisis; policy endogeneity; CBES; NGFS

Visual abstract: `visual_abstract.png`, the CBES Late Action sector ranking against the realised excess-insolvency ranking, 2021Q3-2024Q4, with the three printed risk-channel classes marked.

---

## 1. Introduction

Climate scenario analysis has become a core instrument of prudential supervision. The Bank of England's 2021 Climate Biennial Exploratory Scenario (CBES) asked the largest UK banks and insurers to project thirty years of credit losses under three climate policy paths [1,2], built on scenarios developed by the Network for Greening the Financial System (NGFS) [3]; parallel exercises have been run by a growing number of authorities [4], including the European Central Bank's 2022 climate risk stress test [5]. These exercises shape supervisory expectations, disclosure requirements, and, increasingly, the internal credit models of the participating institutions.

Two things are absent from this practice. No supervisory climate stress test's credit-loss projections have been validated against a realised credit outcome, and no protocol exists for carrying out such a validation as realisations become available. This contrasts with conventional stress testing, where a small body of work confronts projections with realisations: macro stress tests failed to flag most historical banking crises [6,7]; European solvency stress tests, once macro outcomes materialised, proved informative on average [8]; the one US supervisory stress test that ran long enough to meet its own stress (OFHEO's exercise for Fannie Mae and Freddie Mac) failed [9]; successive Federal Reserve stress-test rounds became so mutually predictable as to raise questions about their marginal information content [10]; and the macroprudential-model literature has begun to backtest fire-sale stress tests against historical bank data [11]. For supervisory climate exercises no such validation exists, and recent reviews of climate stress testing discuss scenario design, data, and modelling at length, and validation not at all [12].

This paper makes the validation protocol its primary contribution, and runs the first application of it. The protocol is deliberately generic: open data and open code; a machine-readable rendering of the scenario's published sectoral output that preserves the chart's printed structure and states its precision; an outcome variable reconciled exactly to official statistics under a stated count definition, with a dual definition reported throughout; an explicit grid of baseline counterfactuals, including sector-specific pre-trends and rates per unit of exposure; pre-shock placebo windows; a digitisation audit; and a confounder decomposition that names each threat rather than netting it away. Applying the protocol to the CBES yields a methodological finding that we did not anticipate and that is self-demonstrating: our own first pass rendered Chart 4.4 into seven numbers without reading the three risk-channel classes printed on it, and the pooled statistic that results is negative even though the projected ordering is exactly right within every printed class. A validation protocol that ignores the published structure of the object it validates will manufacture a negative verdict. The corrected protocol reads the classes, quotes cross-class statistics only with that caveat, and treats the digitisation precision as a constraint on which rank statements the chart can support at all.

The application is possible because, between mid-2021 and 2024, Great Britain experienced an energy price shock of the magnitude and speed that disorderly-transition scenarios contemplate. Average non-domestic gas prices, 2.333 p/kWh in 2019, first exceeded twice their 2019 average in 2022Q2 and peaked in 2023Q1 at 6.925 p/kWh (2.97 times the 2019 level), while non-domestic electricity peaked at 27.898 p/kWh in 2023Q4, 2.28 times its 2019 average [13]. The wholesale phase began in August-September 2021, roughly eight months before the CBES results were published on 24 May 2022; the scenarios themselves were fixed in June 2021, before the shock. The shock originated in gas markets and war rather than in carbon policy, and we are explicit below about where the analogy holds and where it breaks. One documentary fact disciplines the whole exercise: the Late Action scenario schedules its additional transition stress from 2031, so the tested window 2021Q3-2024Q4 lies wholly inside the scenario's implementation delay decade, and the arm whose scenario calendar matches the window is No Additional Action (Section 3.2). Realised credit outcomes are observable in full: the Insolvency Service publishes record-level company insolvencies for England and Wales with SIC 2007 industry codes [14].

We confront the CBES's published sectoral credit projections with these realised outcomes. The CBES results publication reports, for seven climate-vulnerable sectors, the projected change in the cumulative 30-year impairment rate on participating banks' lending under each scenario (Chart 4.4 of [1]). We digitise these values (no machine-readable annex exists; Section 4 documents the method, its $\pm 0.5$ pp precision, and which rank statements that precision supports), construct realised excess insolvencies by sector over the crisis window 2021Q3-2024Q4 relative to a 2019 baseline, and ask a deliberately modest, ordinal question: how did the scenario's sector ranking relate to near-term insolvency stress? Because we cannot document that supervisors and banks consume CBES-style sectoral rankings as near-term watchlists, we frame the exercise conditionally, as a hypothetical-use test.

The answer has three layers, and stating all three is the point of the protocol. First, the pooled statistic: under the official count definition, the Spearman rank correlation between the CBES Late Action sectoral ranking and realised excess insolvencies is $\rho = -0.321$ ($n = 7$, exact $p = 0.498$), and every variant in the headline table is negative. Second, the decomposition: the chart prints the seven sectors in three risk-channel classes, and within each class the projected ordering matches the realised ordering exactly at the headline specification ($\rho = +1.000$ in all three classes, on official counts, on broad counts and on rates per active company); an exact block permutation shows the observed within-class configuration is the one that maximises the pooled statistic, so the pooled negative is a between-class artefact, not a ranking failure. Third, the identification: the same pooled negative appears in pre-shock placebo windows containing no energy shock (median $-0.368$), and across the full derived space of 24,840 admissible specifications the statistic ranges from $-1.0000$ to $+0.9429$ with both directions reaching nominal significance, so the sign of the pooled backtest is not identified, and we publish the space rather than a bound (Sections 6.2 to 6.4 and 7.1).

The sector-level anatomy behind these statistics is itself informative. Two of the three sectors projected to be least stressed under the disorderly scenario, food manufacturing and crop and animal production, suffered the largest realised excess insolvencies ($+92.6\%$ and $+61.7\%$); both belong to the chart's physical-risk class, within which their ordering is exactly as projected. The economy-wide excess was large (19,694 excess insolvencies over the 18 analysed SIC sections, $+33.4\%$ against a flat 2019 baseline; $+12.7\%$ to $+44.8\%$ across baseline variants), and it fell on low-energy-intensity, consumer-facing services rather than on the energy-intensive industries the scenarios flag. A section-level energy-intensity gradient runs weakly negative rather than positive (Spearman $\rho = -0.19$ across 18 SIC sections, $-0.222$ on rates per active company), and unlike the pooled seven-sector statistic this gradient does not appear in pre-shock placebo windows (placebo median $+0.131$), so it is specific to the crisis window.

Three caveats discipline the interpretation, and we state them as prominently as the findings. First, with only seven published sectors, no rank correlation of any plausible magnitude is statistically significant, and Section 6.3 quantifies exactly what the design can and cannot establish. Second, there is a scope mismatch, which we regard as part of what a first backtest reveals: CBES projected impairments on large banks' loan books over 30 years; we observe company insolvencies dominated by small firms over 3.5 years. CBES projections were never insolvency forecasts, and this paper does not treat them as such. The most bank-relevant observable margin, compulsory liquidation, is uninformative in either direction ($\rho = -0.036$). Third, the realised outcome embeds the policy response: the Energy Bill Relief Scheme (October 2022 to March 2023) and the Energy Bills Discount Scheme (April 2023 to March 2024, with an Energy and Trade Intensive Industries top-up) subsidised non-domestic energy bills, with support explicitly concentrated on energy- and trade-intensive industries [15,16], the sectors the scenarios flag; insolvency moratoria under the Corporate Insolvency and Governance Act 2020 additionally suppressed and then released insolvencies across the window [17]. Whether that fiscal shield caused the observed incidence is not identified here, and we do not claim it; what is structural is that a realised outcome can only ever test the net-of-policy version of a ranking (Section 7.2).

We are equally clear about what this paper is not. It is not a demonstration that the CBES was wrong, and it is no longer a demonstration that the CBES ranking failed: within the classes the Bank printed, the ranking was exactly right at the headline specification, and the widely available negative reading is manufactured by a pooling the publication never licensed. Nor is the paper a further contribution to the scenario-critique literature. It is a constructive exercise: a reusable validation protocol whose first application caught its own most instructive failure mode, the first realised-outcome backtest of a supervisory climate stress test's credit-loss projections, an exact accounting of what seven published sectors can identify, and a structural argument about policy endogeneity.

This paper makes three contributions. First, methodologically, we contribute the validation protocol itself, together with the first machine-readable version of the CBES sectoral projections (digitised, audited, released with a stated precision and the printed class structure), a reconciliation of record-level insolvency data to the published official statistics that is exact to the last digit, and a full accounting of how count definitions, baselines, rates, windows, mappings and insolvency-procedure composition move the answer, including the full product space of those choices. Second, to the stress-testing literature, we provide to our knowledge the first backtest of any supervisory climate stress exercise's credit-loss projections against realised credit outcomes, extending the conventional-stress-test validation tradition [6,7,8,9,10,11] to the climate domain where reviews note none exists [12], and we quantify exactly what an $n = 7$ ordinal test can and cannot establish. Third, to the literature on scenario-based supervision, we document the endogenous-policy blind spot as a structural property of validation: the realised scenario-to-outcome mapping includes a fiscal reaction targeted at the scenario's most-flagged sectors, so no refinement of the price path or the credit model can make a gross-of-policy ranking testable against net-of-policy outcomes without modelling that reaction.

The remainder of the paper proceeds as follows. Section 2 positions the paper in four literatures. Section 3 describes the institutional setting, including the scenario calendar. Section 4 describes the data, the official-definition reconciliation, and the digitisation with its precision limits. Section 5 specifies the methods and the validation protocol. Section 6 reports results: the pooled backtest and its decomposition into the printed classes, the exact quantification of the $n = 7$ evidence, the pre-shock placebo, the sector-pre-trend and rate counterfactuals, and the powered aggregate test. Section 7 discusses the derived specification space, the endogenous-policy blind spot, and the implications for scenario-based supervision. Section 8 states limitations, and Section 9 concludes.

## 2. Literature

### 2.1 Climate stress testing

Academic climate stress testing begins with Battiston et al. [18], who propose a network-based climate stress test of European banks and establish the field's central claim: transition risk is material, unevenly distributed across sectors, and amplified by financial interconnection. Monasterolo [19] surveys the ensuing literature; Campiglio et al. [20] frame the policy question for central banks and financial regulators. On the supervisory side, De Nederlandsche Bank's energy-transition stress test [21] pioneered the translation of disruptive transition scenarios into industry-level financial stress; the ECB's economy-wide climate stress test [22] built a top-down counterpart covering millions of firms; and the ECB's 2022 supervisory exercise [5] tested banks' own capabilities. Reinders et al. [23] develop a contingent-claims approach that maps carbon-price shocks into debt and equity revaluations at the industry level. Acharya et al. [12] provide the canonical review of how supervisory climate scenarios are designed and mapped into financial outcomes. Two features of this literature motivate our exercise: sectoral rankings (which sectors are most exposed) are its most operational output; and no validation of these outputs against realised credit outcomes has, to date, been published.

### 2.2 Scenario critique

A parallel literature questions the epistemic status of long-horizon climate-economy scenarios. Pindyck's critique of integrated assessment models [24], that key inputs are arbitrary and the models close to useless as guides to policy magnitudes, transfers with little modification to the damage and transition modules underlying financial scenarios. Chenet et al. [25] argue that climate-related financial risk is radically uncertain, so probabilistic scenario outputs invite misplaced confidence; Fiedler et al. [26] warn that climate analytics for business risk have outrun the underlying science; and the Institute and Faculty of Actuaries' widely discussed report [27] catalogues the ways regulatory scenarios may understate risk, including benign-seeming outputs from severe narratives. The NGFS itself responded to one strand of this critique, the mismatch between multi-decade scenario horizons and the decision horizons of financial institutions, by publishing, in May 2025, its first short-term (five-year) scenarios [28]. A separate, market-based literature has confronted transition-risk measures with realised equity returns around the same 2022 shock: Deng et al. [29] find that stocks more exposed to transition-policy risk outperformed after the invasion, which they read as investors pricing a slowdown of the transition. Our contribution differs in kind from both: rather than critiquing how scenarios are constructed, or reading market prices, we test a supervisory exercise's published credit-loss output against a realised credit outcome, and we document how the act of rendering that output machine-readable can itself manufacture the verdict if the published structure is ignored.

### 2.3 Backtesting and validation of stress tests

The conventional stress-testing literature offers the template we adapt. Borio et al. [6] argue that macro stress tests are structurally ill-suited to early warning; Alfaro and Drehmann [7] show that pre-crisis stress scenarios rarely matched the severity of subsequent crises. On the validation side, Philippon et al. [8] recover banks' factor exposures from EU stress-test disclosures and show that, conditional on realised macro outcomes, projected losses predicted realised losses without systematic bias: stress tests can pass a backtest. Frame et al. [9] dissect the one that failed: OFHEO's stress test held its model and scenario static for a decade, underpredicting GSE mortgage losses just as the stress it contemplated arrived. Glasserman and Tangirala [10] show that successive Fed stress-test results became highly correlated across rounds, questioning their marginal information; Parlatore and Philippon [30] provide a theory of scenario design as optimal learning about unknown exposures. Closest in method to the present paper, Ramadiah, Fricke and Caccioli [11] backtest macroprudential fire-sale stress-test models against historical bank data; that exercise validates a class of contagion models rather than a supervisory exercise's published output, and it is not a climate exercise, but it is the nearest antecedent to backtesting stress tests as a research programme, and our priority claim is scoped against it. We import three lessons: validation requires confronting projections with realisations conditional on the realised shock (our energy-price conditioning); definitional choices in the outcome variable must be transparent (our dual count definitions, baseline grid, and derived specification space); and a single backtest is informative about the mapping from scenario to outcome, not necessarily about the scenario itself (our decomposition in Section 7).

### 2.4 The 2021-2024 energy crisis and corporate distress

The macroeconomics of energy price shocks is classical [31]; the 2021-2024 crisis originated in European natural-gas markets and prompted a fiscal response of unprecedented breadth. Guan et al. [32] quantify the global household cost-of-living burden; Moll et al. [33] document that feared worst-case output losses in Germany did not materialise, in large part because substitution margins exceeded engineering priors, a caution against mechanical scenario-to-outcome mappings that our results echo on the credit margin. On corporate distress under large liquidity shocks, Gourinchas et al. [34] show for the COVID episode that government support severed the usual link between shock exposure and SME failure; this is the closest analogue to the fiscal-shield channel we discuss in Section 7.2. For Great Britain specifically, an early official analysis by the Office for National Statistics linked the rising insolvency count to energy prices within the crisis window [35]; that analysis is descriptive, covers roughly the first third of our window, and applies no scenario confrontation, count-definition duality, or baseline sensitivity, all of which we add. To our knowledge no prior work connects either literature to the validation of climate stress tests.

## 3. Institutional setting

### 3.1 The CBES, its scenarios, and the printed structure of its sectoral output

The Bank of England launched the CBES in June 2021 [2] and published results on 24 May 2022 [1]. Participants, the largest UK banks and insurers, projected losses over a 30-year horizon (2021-2050) under three scenarios on fixed balance sheets: Early Action (an orderly transition beginning immediately), Late Action (a disorderly transition delayed to 2031 and then compressed), and No Additional Action (no new climate policy; physical risks dominate). For banks, the exercise centred on credit risk in the lending book.

The published sectoral output, the object we test, is Chart 4.4 of the results publication (p. 43): the projected change in the cumulative 30-year impairment rate, in percentage points measured relative to the year 0 impairment rate, for seven climate-vulnerable sectors, with the sectors' shares of participating banks' lending printed on the chart. The chart's own footnote defines the bars as gross of the exercise's no-additional-headwinds counterfactual; a net-of-counterfactual wording appears in the publication only for the aggregate Chart 4.3, and the two must not be conflated. Three features of the chart matter for everything that follows. First, the seven sectors are printed in three risk-channel classes, separated by dashed rules and headed, in order: Transition-vulnerable (manufacturing of coke and petroleum; gas, steam, electricity and air conditioning supply), Transition and physical risk-vulnerable (petroleum and gas extraction, mining and quarrying; other manufacturing), and Physical risk-vulnerable (food manufacturing; crop and animal production; forestry and fishing). Only two of the seven sectors carry the label Transition-vulnerable; any statistic pooled across all seven crosses the chart's own printed classification, and Section 6.2 shows this matters decisively. Second, the values are published only as a raster chart, with no data annex and no numeric labels, which forces digitisation and makes the chart's native resolution a binding constraint on rank statements (Section 4.3). Third, the exposure shares printed on the chart range from 0.04 to 6.90 per cent of participating banks' lending.

Two design features of the exercise matter as well. First, the CBES scenarios are built on NGFS pathways: the results publication states (p. 21) that the CBES takes the NGFS Net Zero 2050, Delayed Transition, and Current Policies scenarios as a starting point, while cautioning that the CBES scenarios are not identical to those produced by the NGFS [1,3]. Throughout this paper, CBES Late Action is treated as the NGFS Delayed Transition (disorderly) scenario as operationalised by the Bank, and our findings speak to NGFS sectoral orderings only through that operationalisation. Second, the exercise was exploratory: the Bank did not use CBES to set capital requirements [2]. Neither feature weakens the case for validation, since sectoral rankings from exploratory exercises still steer supervisory attention, but both features constrain what a backtest can claim.

### 3.2 The scenario calendar and the 2021-2024 energy crisis

An energy repricing with disorderly-transition features arrived over 2021-2024, though it originated in war rather than carbon policy, and its wholesale phase preceded the CBES results. Wholesale gas and electricity prices spiked from August-September 2021, roughly eight months before the results were published in May 2022; in the DESNZ Quarterly Energy Prices data [13], average non-domestic gas prices first reached twice their 2019 average in 2022Q2 and peaked at 2.97 times that average in 2023Q1 (6.925 p/kWh against a 2019 mean of 2.333 p/kWh); electricity peaked at 2.28 times its 2019 average in 2023Q4 (27.898 p/kWh against 12.239 p/kWh). Retail non-domestic prices remained far above their pre-crisis baseline through 2024. We accordingly define the crisis window as 2021Q3-2024Q4 (14 quarters) and probe sensitivity to the window throughout, including a strictly post-publication window (2022Q3 onwards).

The scenario calendar, however, must be read beside the crisis calendar, and the original version of this exercise did not read it. In the Late Action narrative the transition is delayed by a decade: no additional climate policy arrives before 2031 (the scenario holds the carbon price flat until 2030), the compressed transition then begins, and the publication notes that around 40 per cent of the scenario's losses arrive in the first five years of that transition, with losses more concentrated in time than in Early Action [1]. The tested window 2021Q3-2024Q4 therefore lies wholly inside the Late Action scenario's delay decade, during which that scenario schedules no additional transition stress; the scenario arm whose calendar matches the tested window is No Additional Action. Section 6.2 reports the No Additional Action arm accordingly, and Section 4.3 explains why its statistics can only be quoted as intervals: the arm's ordering rests on bar-height gaps of one and two native pixels, below the paper's own digitisation precision. The analogy between the realised shock and a disorderly transition is precise for energy users in kind (an unanticipated, roughly threefold input-price shock concentrated where energy intensity is highest) but not in schedule, and it is inverted for energy producers: extraction revenues rise with prices, where a transition scenario would compress them via demand destruction and carbon pricing. The NGFS acknowledged the resemblance in September 2022, noting that the crisis illustrated a disorderly-transition scenario but was more adverse and more immediate than any of the NGFS scenarios [36].

### 3.3 The policy environment: CIGA, EBRS, EBDS

Three interventions saturate the outcome window. First, the Corporate Insolvency and Governance Act 2020 [17] restricted statutory demands and winding-up petitions from June 2020 to March 2022, mechanically suppressing insolvencies before and during the first three quarters of our window and releasing pent-up cases thereafter; it also shifted the procedural composition of insolvencies away from compulsory liquidations towards creditors' voluntary liquidations (CVLs). Second, the Energy Bill Relief Scheme (EBRS) discounted non-domestic gas and electricity prices for all eligible businesses from 1 October 2022 to 31 March 2023 [15]. Third, its successor, the Energy Bills Discount Scheme (EBDS), ran from 1 April 2023 to 31 March 2024 with a baseline discount and a substantially higher tier for Energy and Trade Intensive Industries (ETII) [16], an explicit sectoral targeting of energy-intensive firms. The fiscal response was thus not only large but also aimed at the top of the CBES vulnerability ranking. Whether it caused the realised sectoral incidence is not identified in this design (Section 5.5); its structural implication for validation is developed in Section 7.2.

## 4. Data

### 4.1 Sources and provenance

Table 1 summarises the five datasets. All except the Bank of England publication are Crown or ONS material licensed under the Open Government Licence v3; download scripts, URLs, retrieval dates, and SHA-256 checksums are in the repository manifest.

Table 1: Data provenance. All data retrieved 2026-07-15 (active-company denominator 2026-07-16) by `code/01_download.py`; checksums in `data/raw/MANIFEST.md`.

| Dataset | Source and licence | Coverage used | Role |
|---|---|---|---|
| Record-level company insolvencies | Insolvency Service, May 2026 release [14]; OGL v3 | 214,420 records (203,686 England & Wales; 10,734 Scotland), Jan 2016-May 2026, SIC 2007 to 5 digits | Outcome variable |
| CBES sectoral projections, Chart 4.4 | Bank of England CBES results, 24 May 2022 [1]; © Bank of England | 7 sectors $\times$ 3 scenarios, in 3 printed classes (authors' digitisation; §4.3) | Prediction under test |
| Energy intensity by industry | ONS UK Environmental Accounts [37]; OGL v3 | 20 SIC sections, 2019 values (TJ per £ million GVA, reallocated to final consumer) | Exposure gradient |
| Non-domestic energy prices | DESNZ Quarterly Energy Prices, table 3.4.1 [13]; OGL v3 | 89 quarters, 2004Q1-2026Q1, gas and electricity p/kWh excl. CCL | Shock dating |
| Active companies by industry | ONS UK Business Counts via Nomis (NM_142_1) [38]; OGL v3 | Enterprises with legal status "Company", E&W, by SIC division, 2016-2024 | Rate denominator |

The analysis panel is England and Wales only (Scotland's 10,734 records are retained in the raw data but excluded to match the official E&W statistics; Northern Ireland is not covered by the record-level release). Records from the partial quarter 2026Q2 are dropped. The panel comprises 902 section-quarter cells: 41 quarters (2016Q1-2026Q1) $\times$ 22 SIC sections, containing 189,806 insolvencies under the official count definition (199,656 under the broad definition defined below). Industry is missing ("industry not captured", section V) for 2.0% of E&W records over the full panel and 1.2% within the analysis window; section V is excluded from all sectoral tables, as are sections O, T and U (public administration, households as employers, extraterritorial bodies), which are not meaningfully subject to corporate insolvency.

### 4.2 Count definitions and exact reconciliation to the official statistics

The Insolvency Service's guidance for the record-level data recommends excluding bulk cases, 'Administration to CVL' records (companies passing from administration into CVL, which would otherwise be counted twice), and Moratorium records when counting companies entering insolvency. Our official definition applies exactly this filter and is the headline throughout; the broad definition (all records) is retained as a robustness variant, because the choice is not innocuous: Administration-to-CVL cases were more numerous in the 2019 baseline year than in crisis-window years and are concentrated in larger-company sectors, so the broad definition mechanically strengthens the measured negative correlation (Section 6.8).

The official definition reconciles exactly with the published statistics: aggregating our record-level panel reproduces the Insolvency Service's published 2023 total in its table 1b (25,164 company insolvencies; quarterly 5,957 / 6,403 / 6,007 / 6,797) and the Manufacturing 2023 count in its table 1c (1,993) to the last digit; an independent audit of this workspace verified the full section $\times$ year grid against the published tables with zero discrepancies. Every headline in this paper rests on counts identical to those the Insolvency Service itself publishes. Where aggregate totals are quoted for the analysed sectors, the count is over the 18 SIC sections meaningfully subject to corporate insolvency; the all-section E&W official total over the window is 79,650, the difference from the 78,588 analysed total being sections O, T and U (125 records) and section V, "industry not captured" (937 records).

### 4.3 Digitisation of the CBES sectoral projections: method, precision, and which rank statements the chart supports

No machine-readable annex of the CBES sectoral results exists: the Bank published the sectoral projections only as a chart, an embedded 712 by 567 pixel raster whose page carries no numeric bar values in its text layer. The seven sector values used here were therefore digitised by the authors from Chart 4.4 (p. 43) of the results publication [1]: the page was rendered at high resolution, bar heights were measured by colour segmentation, and the pixel-to-value scale was calibrated by least squares on the axis gridlines (`code/02_clean.py`). Stated precision is $\pm 0.5$ pp; an independent re-digitisation with separate code and a different rendering scale agreed with the pipeline values to $\le 0.2$ pp, and a workspace audit caught and corrected an earlier calibration defect (a spurious top-edge gridline biasing the scale by $-2.1\%$) before the values reported here were fixed. The chart's measured native resolution is 4.99 pixels per percentage point (least squares over all 21 bars), so the stated $\pm 0.5$ pp corresponds to about 2.5 native pixels.

The precision determines which rank statements the chart can support, arm by arm, and this is an algebraic property of the digitised values, not a simulation result. Two sectors can swap rank only if the sum of their two errors exceeds their digitised gap. In the Late Action arm the smallest adjacent gap is 2.01 pp (10 native pixels, between crop and animal production and forestry and fishing), so with errors bounded by $\pm 1.0$ pp, twice the stated precision, no Late Action rank can flip: the Late Action ordering, and every statistic read from it, is exact under the stated error model. An earlier draft presented a digitisation Monte Carlo as evidence here; it is an identity, since no draw inside $\pm 1.0$ pp can cross a 2.01 pp gap, and it is restated as such. The other two arms are different. Early Action's two smallest adjacent gaps are 0.77 and 0.93 pp (4 native pixels each), and No Additional Action's are 0.23 and 0.31 pp, which are one and two native pixels of the published raster, below the stated $\pm 0.5$ pp and below even the 0.2 pp cross-digitisation agreement. At the stated precision the Early Action and No Additional Action arms each admit four distinct sector orderings. Every Early Action or No Additional Action rank statistic in this paper is therefore quoted as the interval over admissible readings, never as a point, and no ordering of the affected sector pairs (No Additional Action: food versus coke and petroleum, other manufacturing versus extraction; Early Action: crop versus forestry, extraction versus other manufacturing) is asserted as a fact about the Bank's projections. The released dataset (`data/processed/cbes_chart44_sectoral.csv`) carries this precision statement beside the values so that downstream use cannot seed rank claims the chart does not support.

All downstream use of the values is rank-based. The values are re-plotted in this paper (Figure 2, visual abstract) rather than reproduced as a chart image, and are attributed as: "Source: Bank of England, Results of the 2021 Climate Biennial Exploratory Scenario (May 2022), Chart 4.4, © Bank of England; values digitised by the authors." We note that a formal request to the Bank for the underlying Chart 4.4 values is the appropriate primary route to the data and had not been made at the time of writing; a positive response would remove the digitisation apparatus, and a refusal would itself support the case in Section 7.4 for publishing backtestable outputs. Table 2 reports the digitised values in full, with the exposure shares and the printed risk-channel classes.

Table 2: CBES Chart 4.4 sectoral projections as digitised (authors' digitisation, $\pm 0.5$ pp). Projected change in the cumulative 30-year impairment rate (percentage points, relative to the year 0 impairment rate, gross of the exercise's counterfactual) on participating banks' lending, by scenario; exposure share = sector share of participating banks' lending as printed on the chart; class = risk-channel class as printed on the chart (T = Transition-vulnerable, T+P = Transition and physical risk-vulnerable, P = Physical risk-vulnerable). Source: Bank of England, Results of the 2021 CBES (May 2022), Chart 4.4, © Bank of England.

| CBES sector (SIC 2007 mapping) | Class | Exposure share (%) | Early Action (pp) | Late Action (pp) | No Additional Action (pp) |
|---|---|---|---|---|---|
| Manufacturing, coke & petroleum (C19) | T | 0.43 | 29.9 | 29.0 | 12.0 |
| Gas, steam, electricity & AC supply (D35) | T | 2.25 | 20.4 | 18.5 | 7.1 |
| Petroleum & gas extraction, mining & quarrying (B05-09) | T+P | 1.94 | 39.4 | 45.4 | 19.5 |
| Manufacturing, other (C13-33 excl. 19) | T+P | 6.90 | 38.5 | 38.7 | 19.9 |
| Manufacturing, food (C10-12) | P | 1.25 | 13.8 | 14.0 | 12.3 |
| Crop & animal production (A01) | P | 1.12 | 8.4 | 10.2 | 9.5 |
| Forestry & fishing (A02-03) | P | 0.04 | 7.6 | 8.2 | 8.2 |

### 4.4 Energy intensity, prices, and the active-company denominator

Sectoral energy intensity is the ONS Environmental Accounts measure (terajoules of energy use, reallocated to final consumer, per £ million of gross value added) at SIC section level for 2019, the last pre-shock year [37]. Shock dating uses DESNZ Quarterly Energy Prices table 3.4.1, average prices of gas and electricity purchased by non-domestic consumers excluding the Climate Change Levy [13]. The denominator for insolvency rates is the ONS UK Business Counts measure of active enterprises with legal status "Company (including building society)", England and Wales, by SIC division, retrieved via the Nomis API [38]; the E&W company population grew from 1,824,805 in 2019 to 1,906,290 in 2024 ($+4.5\%$). The dispersion of that company population growth across sectors is wide, from $-3.9\%$ for other manufacturing to $+28.3\%$ for forestry and fishing among the flagged sectors, and Section 6.6 shows it drives the rate-based results.

## 5. Methods

### 5.1 The validation protocol

The protocol has five components, each reusable for a future scenario exercise. (i) A machine-readable rendering of the scenario's published sectoral output that preserves the chart's printed structure (here, the three risk-channel classes), states its digitisation precision, and derives from that precision which rank statements the rendering supports at all (Section 4.3). The first pass of this exercise executed component (i) without reading the printed classes, and Section 6.2 shows that this single omission manufactures the pooled negative verdict; the component is stated in this corrected form precisely because its violation is the paper's own most instructive result. (ii) An outcome variable reconciled exactly to official statistics under a stated count definition, with a dual definition carried throughout (Section 4.2). (iii) A grid of baseline counterfactuals against which "excess" is measured: level-type baselines (flat, seasonal, multi-year average) and, critically, sector-specific pre-trend baselines and rates per unit of exposure, because these are the counterfactuals most likely to overturn a level-based finding (Sections 5.2 and 6.5-6.6), together with pre-shock placebo windows that test whether a statistic is specific to the episode at all (Section 6.4). (iv) An exact treatment of the small-sample evidence: exact permutation nulls, joint permutation across dependent variants, and a power calculation (Section 6.3). (v) A confounder decomposition that names each threat and probes it by windowing and margin, rather than netting it away (Section 5.5). The protocol's output is not a single correlation but a characterisation of the statistic's identification across these dimensions, up to and including the full product space of specification choices (Section 7.1).

### 5.2 Excess insolvencies and baselines

For sector $s$, the realised excess over the crisis window under a level baseline is

$$\mathrm{excess}_{s} = A_{s} - E_{s}, \qquad E_{s} = 14 \times b_{s}, \qquad (1)$$

where $A_{s}$ is the actual insolvency count over 2021Q3-2024Q4 (14 quarters) and $b_{s}$ is the sector's mean quarterly count in 2019, the last full pre-pandemic year. Percentage excess is $\mathrm{excess}_{s} / E_{s}$. The flat-2019 baseline is the headline; 2019 is the highest pre-pandemic year, so a flat-2019 baseline yields a smaller excess than any backward average, but it is not conservative against a trend counterfactual (official counts were rising steeply pre-COVID). We therefore report four level baselines (flat 2019, quarter-of-year-matched 2019, the 2017-19 average, and a linear trend fitted to 2016Q1-2019Q4 and extrapolated over the window) and, as the decisive test, the sector-specific analogues of the trend baseline. A trend baseline replaces $E_{s}$ with a sector-specific linear or Poisson log-linear extrapolation of the sector's 2016Q1-2019Q4 quarterly counts. Rate-based excess replaces $E_{s}$ with the 2019 insolvency rate per active company multiplied by the sector's active-company count in each window quarter, so that a sector's growth in its company population does not enter measured distress.

### 5.3 The backtest statistic and its scope

The backtest asks how the CBES sectoral ordering related to realised near-term insolvency stress: we compute the Spearman rank correlation $\rho$ between the digitised scenario values (pp) and realised percentage excess insolvencies across the seven sectors, for each scenario, count definition, baseline, and window, and we decompose every pooled statistic into the chart's three printed risk-channel classes. Rank correlation is appropriate for three reasons: the units of prediction (30-year bank-book impairment points) and outcome (3.5-year insolvency excess) are incommensurable, so only ordinal agreement is testable; the Late Action ordering, from which the headline statistic is read, is invariant to the stated digitisation error, while the other two arms' statistics are reported as intervals over the orderings the precision admits (Section 4.3); and sectoral rankings are the operational form in which such projections are consumed. We frame the test as a hypothetical-use exercise: we do not document that supervisors consume CBES-style sectoral rankings as near-term watchlists, so we ask the conditional question of whether such a use, were it made, would have been informative.

With $n = 7$, statistical power is intrinsically limited, and we treat the small sample exactly rather than by asymptotic approximation. P-values for the seven-sector and six-sector rank statistics are exact permutation values, computed by full enumeration of the $7! = 5040$ (or $6! = 720$) orderings, two-sided, with permutations attaining the observed value counted in the tail; the minimum attainable two-sided value at $n = 7$, at $\rho = 1$, is $2/5040 \approx 0.0004$. The single Pearson coefficient and all 18-section statistics carry asymptotic p-values and are labelled as such. No correlation in this paper is statistically significant at conventional levels, and none is claimed to be. We report, in Section 6.3, the exact null tail probabilities, an exact joint permutation across the dependent variants, and a power calculation against an informative ranking; these define what the design can establish. The realised sectoral incidence is, as a description of the 2021-2024 episode, an exact historical fact (the panel is a census of E&W company insolvencies, not a sample); the p-values speak only to the generalisation of that fact to future episodes.

### 5.4 The energy-intensity gradient and difference-in-differences

Because the CBES publishes only seven sectors, we complement the backtest with an economy-wide exposure gradient: the Spearman correlation between 2019 energy intensity and percentage excess insolvencies across the 18 SIC sections with meaningful insolvency counts, and the OLS regression of percentage excess on $\log_{10}(\mathrm{intensity})$,

$$\mathrm{excess}_{s} / E_{s} = \beta_{0} + \beta_{1} \log_{10}(\mathrm{intensity}_{s}) + \varepsilon_{s}, \qquad (2)$$

where $\mathrm{excess}_{s} / E_{s}$ is the percentage excess of Section 5.2 and $\mathrm{intensity}_{s}$ is the section's 2019 energy intensity. As a panel counterpart we estimate the difference-in-differences specification on $\log(1 + \text{quarterly insolvencies})$ over 2019Q1-2024Q4,

$$\log(1 + Y_{st}) = \alpha_{s} + \gamma_{t} + \delta \, (\mathrm{high}_{s} \times \mathrm{post}_{t}) + \varepsilon_{st}, \qquad (3)$$

where $Y_{st}$ is the quarterly insolvency count of section $s$ in quarter $t$, $\mathrm{high}_{s}$ equals 1 for the six highest-intensity sections (A, B, C, D, E, H) and 0 for the six lowest (J, K, L, M, N, P), $\mathrm{post}_{t}$ equals 1 from 2021Q3 onwards, and $\alpha_{s}$ and $\gamma_{t}$ are section and quarter fixed effects; standard errors are clustered by section. With only 12 clusters, cluster-robust inference is fragile [39]; the estimates are reported as indicative and are in any case statistically insignificant. As a powered complement, we run a Poisson difference-in-differences of window counts against baseline-implied expectations, flagged (the seven CBES sectors, which are exactly SIC sections A, B, C and D) against the rest of the economy, at SIC-division granularity with division-clustered inference, and its hardenings (negative binomial, rate offset, division-specific trends).

### 5.5 Confounder handling

The design is explicitly descriptive: the window is saturated with policy interventions (Section 3.3), so no causal effect of energy prices on insolvencies is identified, and none is claimed. Confounders are handled by windowing, rebasing, and decomposition rather than netted away: (i) CIGA-era distortions are addressed by re-running the backtest on 2022Q2-2024Q4 (post-restrictions) and 2022Q3-2024Q4 (post-publication); (ii) the CIGA-induced shift in procedural composition is probed by recomputing the backtest on CVL-only, compulsory-only, and administration-only counts; (iii) count-definition sensitivity is addressed by dual-reporting official and broad definitions everywhere; (iv) sector-specific pre-trends and company-population growth are addressed by the trend and rate baselines of Section 5.2, and episode-specificity by the pre-shock placebo windows of Section 6.4, which turn out to be binding threats; and (v) the fiscal response cannot be netted out (EBRS/EBDS support was universal and its ETII targeting binds on the exposure gradient) and is instead treated as a structural feature of the object under test (Section 7.2).

## 6. Results

### 6.1 The aggregate excess and its timing

Figure 1 shows the quarterly insolvency index (2019 average = 100) for the seven CBES climate-vulnerable sectors in aggregate and for the rest of the economy, above the non-domestic energy price series. Three features organise everything that follows. First, the CIGA trough: insolvencies fell by roughly half during 2020-21 while winding-up restrictions were in force. Second, the crisis-era surge: from late 2021, insolvencies climbed steeply and remained elevated through 2024. Third, throughout the crisis window the index for the rest of the economy rises above that for the climate-vulnerable aggregate. Note also that over 2016-2019 the rest-of-economy line was already climbing while the climate-vulnerable aggregate was roughly flat: the sector-specific pre-trend baselines of Section 6.5 turn exactly this feature into a reversal of the pooled sign.

![](figures/Figure_1_timeline.png)

Figure 1: Company insolvencies in England & Wales (official Insolvency Service count definition), quarterly index (2019 average = 100), 2016Q1-2025Q4: the seven CBES climate-vulnerable sectors (Chart 4.4 aggregate) versus the rest of the economy (top panel); DESNZ average non-domestic gas and electricity prices in pence per kWh excluding CCL (bottom panel). Grey shading marks the energy-crisis analysis window 2021Q3-2024Q4. Throughout the crisis the rest of the economy rises above the climate-vulnerable aggregate; over 2016-2019 the rest-of-economy line was already rising while the aggregate was flat. CIGA insolvency restrictions (June 2020-March 2022) explain the 2020-21 trough. (`figures/Figure_1_timeline.png`)

Over 2021Q3-2024Q4, the 18 analysed SIC sections in England and Wales recorded 78,588 company insolvencies (official definition) against an expectation of 58,894 under the flat 2019 baseline: 19,694 excess insolvencies, $+33.4\%$. The magnitude is baseline-sensitive in an instructive way (Table A1): a seasonal-matched 2019 baseline gives $+33.8\%$; a 2017-19 average baseline gives $+44.8\%$ (official counts were rising steeply pre-COVID, so averaging over earlier years lowers the expectation); and a linear 2016-19 pre-trend extrapolated over the window gives $+12.7\%$; the headline roughly halves under a trend counterfactual because part of the surge continues a pre-existing upward trend. The headline must therefore be read as relative to a flat baseline at the highest pre-pandemic year; under every variant, however, the excess is positive and economically large.

Its sectoral incidence is unambiguous at section level. The largest percentage excesses (official definition) are in Education ($+83.9\%$), Other services ($+56.5\%$), Agriculture, forestry and fishing ($+53.6\%$), Transport and storage ($+50.2\%$), Information and communication ($+48.6\%$), and Real estate ($+42.2\%$); the smallest are Water and waste ($-8.4\%$), Electricity and gas supply ($+10.2\%$), Manufacturing ($+20.1\%$), Administrative services ($+22.5\%$), and Construction ($+25.8\%$) (Table A2). The realised excess concentrated in low-energy-intensity, consumer-facing services rather than in energy-intensive industry, although under the official definition mining and quarrying ($+36.3\%$) sits slightly above the all-section aggregate.

### 6.2 The pooled backtest and its decomposition into the printed risk-channel classes

Table 3 reports realised excess insolvencies for the seven CBES sectors against the Late Action projections; Figure 2 plots them with the printed classes marked. Two of the three sectors the disorderly scenario ranked least stressed, food manufacturing (14.0 pp) and crop and animal production (10.2 pp), carry the largest realised excess ($+92.6\%$ and $+61.7\%$); of the two sectors the scenario ranked most stressed, other manufacturing (38.7 pp) came in at $+13.9\%$, far below the rest-of-economy benchmark of $+34.8\%$, while oil and gas extraction and mining (45.4 pp) came in at $+36.3\%$, marginally above the benchmark under the official definition (and below it, $+21.9\%$ against $+32.7\%$, under the broad definition). Gas, steam and electricity supply, projected at 18.5 pp, recorded the smallest realised excess of the seven ($+10.2\%$). The coke and petroleum cell has trivially small counts (4 insolvencies against 3.5 expected) and carries no weight.

Table 3: Realised excess company insolvencies by CBES sector, 2021Q3-2024Q4 versus 2019 baseline (E&W). Late Action projections and printed classes from Table 2 (authors' digitisation of Chart 4.4, © Bank of England). Expected $= 14 \times$ mean 2019 quarterly count. Official definition = Insolvency Service recommended count filter; broad = all records.

| CBES sector | Class | Late Action (pp) | Expected | Actual | % excess (official) | % excess (broad) |
|---|---|---|---|---|---|---|
| Petroleum & gas extraction, mining | T+P | 45.4 | 91 | 124 | +36.3% | +21.9% |
| Manufacturing (other) | T+P | 38.7 | 4,781 | 5,445 | +13.9% | +9.0% |
| Manufacturing (coke & petroleum) | T | 29.0 | 3.5 | 4 | +14.3% (tiny cells) | +42.9% |
| Gas, steam, electricity & AC supply | T | 18.5 | 245 | 270 | +10.2% | +15.1% |
| Manufacturing (food) | P | 14.0 | 406 | 782 | +92.6% | +82.3% |
| Crop & animal production | P | 10.2 | 133 | 215 | +61.7% | +63.2% |
| Forestry & fishing | P | 8.2 | 52.5 | 70 | +33.3% | +33.3% |
| Rest of economy | n/a | n/a | 53,182 | 71,678 | +34.8% | +32.7% |

![](figures/Figure_2_backtest_scatter.png)

Figure 2: Realised excess company insolvencies (E&W, official definition, 2021Q3-2024Q4 vs 2019 baseline, %) against the CBES Late Action projected change in the cumulative 30-year bank impairment rate (pp; authors' digitisation of Chart 4.4, p. 43, © Bank of England), seven sectors, coloured by the chart's printed risk-channel class. Pooled Spearman $\rho = -0.32$ ($n = 7$, exact $p = 0.498$; exact null $P(\rho \le -0.321) = 0.249$). Within each printed class the projected ordering matches the realised ordering exactly at this specification ($\rho = +1.00$ in all three classes): the pooled negative arises between classes, not within them. The physical-risk class (food, crop, forestry) sits low in projection and high in realisation; the two transition classes sit high in projection and low in realisation. The rest-of-economy benchmark of $+35\%$ is the dashed line. The pooled sign is also baseline-dependent: under sector-specific pre-trend counterfactuals it reverses to $+0.14$ (Figure 4), and on rates per active company it is $+0.04$. (`figures/Figure_2_backtest_scatter.png`)

Table 4 assembles the pooled correlation evidence within the class of baselines defined against pre-pandemic levels. The headline Spearman correlation between the Late Action ranking and realised excess (official definition, full window) is $\rho = -0.321$ (exact $p = 0.498$; Pearson $r = -0.438$, asymptotic $p = 0.326$). Restricting to 2022Q2-2024Q4, the window free of CIGA winding-up restrictions, gives $\rho = -0.500$ (exact $p = 0.267$); the strictly post-publication window 2022Q3-2024Q4 also gives $-0.500$. Under the broad count definition the full-window figure is $-0.536$ ($p = 0.236$), and broad combined with the post-CIGA window is $-0.643$ ($p = 0.139$); these are two changes, not one, and the definition alone moves $-0.321$ to $-0.536$ while the window alone moves it to $-0.500$. Composition variants qualify the credit relevance of the exercise: the CVL-only correlation is $-0.200$ ($n = 6$, $p = 0.714$; coke and petroleum drops out for lack of a 2019 CVL baseline); the administration-only correlation, the margin on which secured bank creditors actually appear, is $-0.314$ ($n = 6$, $p = 0.564$); and the compulsory-liquidation-only correlation over the 2023Q1-2024Q4 recovery of that procedure, the margin closest to creditor-initiated default, is $-0.036$ ($p = 0.964$), essentially zero in either direction. Every Late Action variant in Table 4 is negative and none approaches significance; the widest mapping grid contains two positive broad-definition corners (Table A9, Section 6.8), so we make no universal negativity claim.

Table 4: Pooled backtest rank correlations, CBES Late Action projections vs realised excess insolvencies within level baselines ($n = 7$ CBES sectors except where noted). Spearman $\rho$ with exact two-sided permutation $p$-values (full enumeration; permutations attaining the observed value counted in the tail). No estimate is statistically significant at conventional levels. Full scenario grid including Early Action and No Additional Action in Table A3.

| Variant | $\rho$ | exact $p$ |
|---|---|---|
| Official definition, 2021Q3-2024Q4 [headline] | -0.321 | 0.498 |
| Official, 2022Q2-2024Q4 (post-CIGA) | -0.500 | 0.267 |
| Official, 2022Q3-2024Q4 (post-publication) | -0.500 | 0.267 |
| Broad definition, 2021Q3-2024Q4 | -0.536 | 0.236 |
| Broad, 2022Q2-2024Q4 | -0.643 | 0.139 |
| Official, CVL-only ($n = 6$) | -0.200 | 0.714 |
| Official, administration-only ($n = 6$) | -0.314 | 0.564 |
| Official, compulsory-only, 2023Q1-2024Q4 | -0.036 | 0.964 |

The pooled statistic, however, crosses the chart's own printed classification, and decomposing it along that classification changes the reading entirely. Within the Transition-vulnerable class, the projected ordering (coke and petroleum 29.0 pp above utilities 18.5 pp) matches the realised ordering ($+14.3\%$ above $+10.2\%$). Within the Transition and physical class, extraction (45.4 pp) above other manufacturing (38.7 pp) matches $+36.3\%$ above $+13.9\%$. Within the Physical class, food (14.0 pp) above crop (10.2 pp) above forestry (8.2 pp) matches $+92.6\%$ above $+61.7\%$ above $+33.3\%$. At the headline specification the within-class rank correlation is $+1.000$ in all three classes, and this holds on official counts, on the broad definition, and on rates per active company. An exact block-stratified permutation over all 24 within-class relabellings returns $p = 1.000$ in the direction of the pooled statistic: the observed configuration is the one that maximises the pooled $\rho$, meaning no reshuffling of sectors within the printed classes could make the pooled figure less negative. The pooled negative is generated entirely between classes: the physical-risk class was projected least stressed and realised most stressed. Consistent with this, the transition-exposed union of the two transition classes ($n = 4$) returns $+0.800$ on official counts and $+1.000$ on rates, and the only negative cross-class unions are the two that mix physical with transition sectors ($-0.500$ and $-0.100$). The within-class result is exact at the headline specification and must be scoped honestly across the specification space: over the full derived Late Action space of Section 7.1 the transition-exposed union is positive in 82.0 per cent of cells (exactly $+1$ in 18.7 per cent) and the physical-class statistic is positive in 67.7 per cent (exactly $+1$ in 35.1 per cent), so the decomposition is a property of most of the space, not of every cell.

The scenario grid must respect the digitisation precision (Section 4.3). Early Action's digitised values imply the same point ordering as Late Action, so its point statistics coincide with Table 4; but at the stated $\pm 0.5$ pp the Early Action ordering is not determined (four admissible orderings), its pooled headline statistic is the interval $[-0.500, -0.321]$, and its rates statistic spans zero ($[-0.143, +0.036]$), so the apparent coincidence is a property of the point read, not of the published chart. The No Additional Action arm, whose scenario calendar matches the tested window (Section 3.2), is positive under every reading the precision admits on the headline specification: counts from $+0.07$ to $+0.32$, rates from $+0.43$ to $+0.61$, grid medians from $+0.14$ to $+0.26$ ($n = 7$; no admissible reading significant, smallest exact $p = 0.167$). No point value exists for this arm at the paper's own precision, because its ordering rests on bar-height gaps of one and two native pixels; Table A3 reports all its variants as intervals.

### 6.3 What the $n = 7$ evidence is worth

The pooled estimates must be weighed against what a seven-sector ordinal test can establish, computed exactly rather than asserted. Under the null of an uninformative ranking, the exact permutation distribution gives $P(\rho \le -0.321) = 0.249$: the headline arises by chance roughly one time in four. $P(\rho \le -0.5) = 0.133$ and $P(\rho \le -0.643) = 0.069$ (tail probabilities include permutations attaining the boundary value; an earlier draft printed 0.055 for the last of these by excluding them). The several Late Action variants are not several independent pieces of evidence: they re-use the same seven sectors with overlapping windows and definitions. An exact joint permutation, permuting the sector labels once and jointly across the six Late Action outcome vectors so as to preserve their dependence, gives $P(\text{all six } \rho < 0) = 0.157$ and $P(\text{mean } \rho \le \text{observed } -0.373) = 0.153$.

The design is not, however, vacuous as a directional test. Simulating a truly informative ranking (Gaussian copula, 200,000 draws), the probability of a positive sample correlation is 0.963 if the true rank correlation is 0.7, 0.876 at 0.5, 0.740 at 0.3, and 0.998 at 0.9. The design can therefore reject a strongly informative pooled ranking and cannot distinguish an uninformative one from an anti-informative one; and Section 6.4 shows that the pooled negative is not even specific to the crisis episode.

### 6.4 Pre-shock placebo: the pooled negative predates the shock

If the pooled negative correlation measured a property of the energy crisis, it should be absent in windows containing no energy shock. It is not. Constructing every admissible pre-shock placebo window from the panel's own quarter index (baseline year $b$, window starting in Q1 of $b+1$ and ending by 2019Q4, minimum four quarters: six windows) and computing the Late Action statistic under both count definitions gives twelve placebo values with median $-0.368$ (official definition only, $-0.411$), range $-0.536$ to $+0.259$. The pre-shock median is at least as negative as the crisis-window headline of $-0.321$. The pooled negative is therefore a standing feature of the pre-2020 sectoral insolvency distribution confronted with this fixed ranking, not a property of the energy crisis, and no reading of the crisis-window pooled statistic as episode-specific evidence survives this placebo.

The energy-intensity gradient of Section 6.9 behaves in exactly the opposite way, and the contrast is the strongest identification result in the paper. The same six placebo windows on the 18-section gradient give a median placebo $\rho$ of $+0.131$ (official only, $+0.152$), range $-0.340$ to $+0.479$: nothing resembling the crisis-window $-0.189$ appears before the shock. The gradient is specific to the crisis window; the pooled seven-sector statistic is not.

### 6.5 Sector-specific pre-trends reverse the pooled sign

The pooled negative holds only within the class of baselines defined against pre-pandemic levels, and it does not survive the baseline family the level class omits. Table 5 and Figure 4 report the sector-level analogues of the four baselines of Section 5.2. The level-type baselines are uniformly negative ($\rho \in [-0.714, -0.179]$, negative in 4 of 4): flat 2019 gives $-0.321$, seasonal-matched $-0.179$, 2018-19 average $-0.536$, and 2017-19 average $-0.714$. The trend-type baselines are not: a linear 2016-19 pre-trend with the degenerate sector dropped gives $-0.371$ ($n = 6$, exact $p = 0.497$), but the same linear trend with the degenerate sector scored as maximal excess, and a Poisson log-linear trend, both give $+0.143$ (exact $p = 0.783$). The trend family is positive in 2 of 3 specifications.

Table 5: Sector-specific baseline family and the pooled sign. Spearman $\rho$ between the CBES Late Action ranking and realised sectoral excess (official definition, 2021Q3-2024Q4) under seven baseline counterfactuals. Trends fitted on 2016Q1-2019Q4 quarterly official counts and extrapolated across the window. Source: `data/processed/redteam_baseline_family_rho.csv`.

| Sector-level baseline | Family | $n$ | $\rho$ |
|---|---|---|---|
| 2019 seasonal-matched | level | 7 | -0.179 |
| Flat 2019 (headline) | level | 7 | -0.321 |
| 2018-19 average | level | 7 | -0.536 |
| 2017-19 average | level | 7 | -0.714 |
| Linear trend 2016-19, degenerate sector dropped | trend | 6 | -0.371 |
| Linear trend 2016-19, degenerate scored as maximal excess | trend | 7 | +0.143 |
| Poisson log-linear trend 2016-19 | trend | 7 | +0.143 |

![](figures/Figure_4_baseline_family_rho.png)

Figure 4: The pooled statistic across baseline families. Spearman $\rho$ between the CBES Late Action sectoral ranking and realised excess company insolvency (E&W, official definition, 2021Q3-2024Q4), under seven baseline counterfactuals. Level-type baselines, which measure excess against pre-pandemic levels, give $\rho \in [-0.71, -0.18]$, negative in 4 of 4. Sector-specific pre-trend counterfactuals fitted on 2016Q1-2019Q4 give $\rho \in [-0.37, +0.14]$, positive in 2 of 3. The sign of the pooled backtest is not identified across baseline families; no variant is significant at $n = 7$ (exact null $P(\rho \le -0.32) = 0.25$). The degenerate specification is extraction and mining, whose steep pre-2019 downtrend (54 to 26 insolvencies a year) drives a linear trend to a negative expected count. (`figures/Figure_4_baseline_family_rho.png`)

The mechanism is traceable and is not a numerical artefact. Extraction and mining was on a steep pre-2019 downtrend, its annual official insolvencies falling 54, 29, 29, 26 over 2016-19 as the 2015-16 oil-price collapse unwound. A trend counterfactual therefore expects very few: the Poisson-trend expected count is 36.2 against a realised 124, a $+243\%$ excess, at the top of the CBES ranking, exactly where the scenario would place it. Under a linear trend the expected count goes negative ($-21.9$), which is why that specification is degenerate and must be reported both ways. Utilities (D35) was trending up pre-2019, its annual insolvencies rising 47, 45, 62, 70 during the small-supplier failure wave, so a trend counterfactual expects 468.4 against a realised 270, a $-42\%$ shortfall, at a mid-high projected rank. Neither extrapolation is credible as truth: four years of fitted trend pushed five years out, on counts of 6 to 70 a year. The point is precisely that $+0.14$ is as uninformative as $-0.32$: the sign of the pooled backtest is not identified across baseline families.

### 6.6 Insolvency rates per active company

A second counterfactual points the same way. Excess counts conflate growth in a sector's company population with distress. Rebasing on rates (expected = the 2019 rate per active company multiplied by active companies in each window quarter) gives $\rho = +0.036$ (exact $p = 0.964$) between the Late Action ranking and rate-based excess (Table 6): the pooled negative disappears entirely. The reason is visible in the table: the three sectors whose count excess drove the pooled negative, food manufacturing, crop and animal production, and forestry and fishing, had the fastest-growing company populations ($+21.4\%$, $+11.4\%$, $+28.3\%$ over 2019-2024), while other manufacturing, the large-exposure sector that undershot its high projected rank, was the only flagged sector whose population shrank ($-3.9\%$). Section-level population growth confirms the mechanism: Education $+15.2\%$, Human health $+31.1\%$, Accommodation and food $+29.3\%$, Other services $+28.7\%$ and Real estate $+28.7\%$, the sectors carrying the largest count-based excess, against Information and communication $-17.2\%$ and Professional services $-10.4\%$. The count-based excess loads on sector population dynamics that have nothing to do with the energy shock; this is the same defect as Section 6.5 seen from another angle. The within-class decomposition is unaffected: the three printed classes' orderings remain exactly right on rates at the headline specification (Section 6.2).

Table 6: Insolvency rates per active company by CBES sector. Company population 2019 to 2024, count-based excess, and rate-based excess (expected = 2019 rate per active company $\times$ active companies per window quarter). The pooled Late Action correlation on rate-based excess is $\rho = +0.036$ (exact $p = 0.964$). Source: `data/processed/redteam_rates_cbes.csv`.

| CBES sector | Company population 2019 to 2024 | Count excess | Rate excess |
|---|---|---|---|
| Manufacturing (food) | +21.4% | +92.6% | +59.5% |
| Crop & animal production | +11.4% | +61.7% | +48.1% |
| Petroleum & gas extraction, mining | +0.6% | +36.3% | +33.3% |
| Forestry & fishing | +28.3% | +33.3% | +9.3% |
| Manufacturing (other) | -3.9% | +13.9% | +15.3% |
| Manufacturing (coke & petroleum) | 0.0% | +14.3% | +11.1% |
| Gas, steam, electricity & AC supply | +7.7% | +10.2% | +2.0% |
| Rest of economy | +4.8% | +34.8% | +29.1% |

The energy-intensity gradient of Section 6.9, by contrast, survives the rate rebasing ($\rho = -0.222$ on rates against $-0.189$ on counts across 18 sections), so the denominator problem is specific to the seven-sector pooled statistic rather than general to the exposure gradient.

### 6.7 The powered flagged-versus-rest test

The seven CBES sectors are exactly SIC sections A, B, C and D (crop A01 and forestry/fishing A02-03 make up A; extraction B05-09 is B; food C10-12, coke and petroleum C19, and other C13-33 make up C; utilities D35 is D). Comparing the flagged group against the rest of the economy uses thousands of insolvencies rather than seven ranks, and it tests exactly the binary claim supervision acts on, that these sectors are the vulnerable ones. Descriptively, the flagged group ran $+21.0\%$ excess against $+34.8\%$ for the rest of the economy (Table 7). The comparison is a ratio of growth factors, $1.210 / 1.348 = 0.898$; equivalently, the flagged group's percentage excess is 39.7 per cent below the rest-of-economy figure. But the test does not reach significance. A Poisson difference-in-differences at SIC-division granularity with 84 division clusters gives a flagged-times-post coefficient of $-0.1063$ (SE 0.0560, $p = 0.058$; 95% CI $[-0.216, +0.003]$, which contains zero). Every hardening shrinks the estimate and raises the $p$-value above 0.38: a negative binomial gives $-0.0331$ ($p = 0.568$), a Poisson with a log-active-companies offset gives $-0.0430$ ($p = 0.444$), and Poisson with division-specific log-linear trends gives $-0.0568$ ($p = 0.382$). The pre-trend and rate threats that bound the rank statistic bound this test too. It is reported as what it is, a directionally consistent but statistically insignificant contrast.

Table 7: The flagged-versus-rest contrast and its inference. Flagged = the seven CBES sectors (SIC sections A, B, C, D); rest of the economy = all other analysed sections. Source: `data/processed/redteam_flagged_vs_rest.csv`.

| Quantity | Value |
|---|---|
| Flagged expected / actual | 5,712 / 6,910 (+21.0%) |
| Rest expected / actual | 53,182 / 71,678 (+34.8%) |
| Ratio of growth factors | 0.898 |
| Poisson DiD, flagged $\times$ post (84 clusters) | -0.1063 (SE 0.0560, $p = 0.058$) |
| ... negative binomial | -0.0331 ($p = 0.568$) |
| ... rate offset (log active companies) | -0.0430 ($p = 0.444$) |
| ... division-specific log-linear trends | -0.0568 ($p = 0.382$) |

### 6.8 Robustness of the pooled statistic within level baselines

Within the level-baseline class, the pooled negative point estimate is stable to several perturbations. First, sector mapping. Recomputing the backtest under every combination of the defensible boundary choices (food in {C10-12, C10-11, C10}; extraction in {B05-09, B05-08, B06+B09}; other manufacturing in {C13-33 excl. 19, C13-32 excl. 19}; crop in {A01, A01 excl. 01.6/01.7}), a grid of 36 mappings, gives $\rho \in [-0.429, -0.072]$ under the official definition and headline window, positive in 0 of 36; $[-0.536, -0.286]$ post-CIGA, 0 of 36; and $[-0.679, +0.036]$ under the broad definition, positive in 2 of 36 at the least defensible corner, so even this grid is not uniformly negative. The single most influential choice is the extraction boundary: narrowing "mining and quarrying" to oil and gas only (B06+B09) raises that sector's realised excess and moves the headline $\rho$ from $-0.321$ to $-0.143$. The chart label says "mining and quarrying", so B05-09 is the correct base mapping, but the sensitivity is real and is reported.

Second, exposure weighting. Because the pooled negative is driven by sectors that are 1.1-1.3% of participating banks' loan books, we report a weighted rank statistic (weights = CBES exposure shares). Weighting does not overturn the sign; it slightly strengthens the headline (official headline $-0.321$ to $-0.362$; broad headline $-0.536$ to $-0.705$), because the large-exposure sector (other manufacturing, 6.90%) undershot its high projected rank. Under the post-CIGA window the weighted figure is $-0.365$ against an unweighted $-0.500$.

Third, leave-one-out, reported in both directions. Dropping oil and gas extraction and mining, the sector whose realised shock runs opposite to a transition shock, strengthens the pooled correlation to $-0.600$; dropping the degenerate 4-insolvency coke and petroleum cell weakens it to $-0.257$; dropping either of the two sectors with the largest realised excess (food, crop) roughly halves it to $-0.143$ (Table A8). No single sector drives the pooled point estimate.

Fourth, window. Across three starts (2021Q3, 2022Q2, 2022Q3) and three ends (2023Q4, 2024Q4, 2025Q4), the pooled correlation is positive in 0 of 9 cells, ranging from $-0.214$ to $-0.577$ (Table A7).

Fifth, count definition and composition. The broad definition strengthens the pooled correlation from $-0.32$ to $-0.54$ because Administration-to-CVL cases, concentrated in larger-company sectors including manufacturing, were more numerous in the 2019 baseline than in the window; one supporting detail flips with the definition (oil and gas extraction/mining lands marginally above the benchmark under the official definition and below it under the broad one). We headline the official definition because it reconciles exactly with the published statistics. The pooled negative is CVL-led: on the compulsory margin it is essentially zero, and on the administration margin it is $-0.314$.

These stabilities are within-slice facts, not bounds on the statistic: Section 6.4 shows the same stable negative appears before the shock, and Section 7.1 reports the statistic's true range over the full product space of these dimensions, which includes both signs at nominal significance.

### 6.9 The energy-intensity gradient

If the energy crisis had stressed firms along the exposure gradient the scenarios encode, excess insolvencies should rise with energy intensity. They do not. Across 18 SIC sections, the Spearman correlation between 2019 energy intensity and percentage excess (official definition) is $-0.189$ (asymptotic $p = 0.453$; $-0.166$ post-CIGA; $-0.255$ under the broad definition), and the OLS slope is $-6.4$ percentage points of excess per tenfold increase in energy intensity (Figure 3). The difference-in-differences panel estimate points the same way: the high-intensity tercile's insolvencies rose by 0.093 log points less than the low-intensity tercile's after 2021Q3 (SE 0.077, $p = 0.231$; broad definition $-0.115$, SE 0.075, $p = 0.123$; $n = 288$; Table A4). Unlike the seven-sector pooled statistic, this gradient survives the rate rebasing ($\rho = -0.222$ on rates per active company) and does not appear in pre-shock placebo windows (placebo median $+0.131$; Section 6.4), so it is both more robust and more episode-specific than the pooled correlation.

![](figures/Figure_3_intensity_gradient.png)

Figure 3: Realised excess company insolvencies by SIC section (letters, E&W, official definition, 2021Q3-2024Q4 vs 2019, %) against ONS 2019 energy intensity (TJ per £ million GVA, reallocated to final consumer, log scale), 18 sections. Spearman $\rho = -0.19$ (asymptotic $p = 0.45$); OLS slope $-6.4$ pp per tenfold intensity increase. Excess insolvencies in the energy crisis did not follow the energy-intensity gradient; if anything the relationship ran the other way, consistent with targeted non-domestic energy-bill support and a services-led post-moratorium rebound, though no causal attribution is identified. This gradient survives the rate rebasing ($\rho = -0.222$ on rates per active company) and is absent in pre-shock placebo windows. (`figures/Figure_3_intensity_gradient.png`)

## 7. Discussion

### 7.1 What the backtest establishes, stated over the full specification space

The protocol requires the finding to be stated over the space of defensible specifications, not from a chosen cell, and an earlier version of this paper failed that requirement: it published a range of $-0.04$ to $-0.71$ obtained by varying one dimension at a time from the headline cell, a 23-cell star that covers 0.09 per cent of the space and whose readout is $[-0.7143, +0.1429]$. The full space was then derived programmatically from the paper's own code: count definition, procedure margin, baseline, window start and end, weighting, denominator and four sector-boundary dimensions give 72,576 product cells per scenario arm, of which 24,840 are admissible (the excluded cells are structurally undefined, not disfavoured: margin sub-counts are definition-free, rates are defined only against the flat-2019 baseline, and the rates denominator is unpublished for 2025). All 24,840 were evaluated, none skipped.

Over that space the Late Action statistic ranges from $-1.0000$ ($n = 5$, exact $p = 0.017$; official definition, CVL-only margin, linear-trend baseline with the degenerate sector dropped, window 2021Q3-2023Q4, unweighted counts, other manufacturing C13-32 excl. 19) to $+0.9429$ ($n = 6$, exact $p = 0.017$; official definition, compulsory-only margin, linear-trend baseline with the degenerate sector dropped, window 2021Q3-2025Q4, unweighted counts, food C10-11, extraction B05-08). The median is $-0.20$ and one third of cells are positive (8,280 of 24,840). Restricting to cells that retain all seven sectors ($n = 7$; 16,704 cells), the range is $[-0.9484, +0.7559]$: the minimum (exact $p = 0.003$) at official definition, CVL-only margin, 2018-19 average baseline, window 2022Q2-2024Q4, exposure-weighted; the maximum (exact $p = 0.048$) at broad definition, Poisson-trend baseline, window 2022Q2-2025Q4, exposure-weighted, food C10. Both directions of the backtest therefore reach nominal significance inside the paper's own specification space, and the true extremes lie outside the earlier published range on both sides. The design cannot bound the sign of the pooled statistic, and we publish the space rather than a bound.

Two scoped statements survive with their slices named. On the slice the earlier sentence itself named (four level baselines by nine windows by 36 mappings, crossed with the four procedure margins and both count definitions, unweighted counts: 6,480 cells), the true range is $[-0.9429, +0.5429]$ with 944 positive cells, 914 of them under the official definition (minimum at official, administration-only, 2018-19 average, 2021Q3-2024Q4, crop A01 excl. 01.6/01.7; maximum at official, administration-only, 2017-19 average, 2021Q3-2023Q4, food C10, extraction B06+B09). On the narrower continuity slice (margin all, unweighted counts: 2,592 cells), the range is $[-0.8571, +0.2500]$ with 30 positive cells, every one under the broad definition and none under the official definition; equivalently, no cell of the 1,296-cell official-definition slice of four level baselines by nine windows by 36 mappings is positive, while 30 of the 1,296 broad-definition cells are.

What, then, does the backtest establish? Three things, each stated with its evidence. First, the pooled Late Action point estimate at the headline specification is negative ($-0.321$, exact $p = 0.498$), is stable within the level-baseline slice (Section 6.8), and is exactly as negative in pre-shock placebo windows (median $-0.368$; Section 6.4), so it carries no information about the energy crisis. Second, the pooled figure is an artefact of crossing the chart's printed classes: within each printed class the projected ordering matches the realised ordering exactly at the headline specification, on all three outcome measures, and the block permutation shows the pooled negative is the maximum the within-class structure permits (Section 6.2). Third, over the full specification space the pooled statistic's sign is unidentified, with both directions nominally significant somewhere in the space. The honest summary for a supervisor is not that the ranking failed, and not that it succeeded: it is that the pooled seven-sector confrontation is uninformative by construction (small $n$, unidentified sign, placebo-positive), while the within-class confrontation, which respects the chart's own structure, was exactly right at the headline specification and positive in roughly seven to eight tenths of the space.

### 7.2 Endogenous policy as a structural blind spot

Climate transition scenarios, including the NGFS pathways, specify government policy as an exogenous driver (carbon prices, regulation) and omit the reactive fiscal function: what governments do when energy prices actually spike. The 2021-2024 episode reveals that reaction function to be fast, large, and targeted precisely at the sectors transition scenarios flag as vulnerable. EBRS discounted every non-domestic energy bill in the country for the peak two quarters of the shock; EBDS then targeted a higher discount tier at Energy and Trade Intensive Industries for a further year [15,16]. The realised scenario-to-outcome mapping therefore includes a policy response that the scenario excludes. Whether that response caused the realised sectoral incidence is not identified in this design, and this paper's evidence for any shielding effect is weaker than an earlier version claimed: the within-class orderings were right, the flagged-versus-rest contrast is statistically insignificant (Section 6.7), and the causal connective has no admissible test in this data. What is structural, and does not depend on this episode's causal reading, is the observation that a realised outcome can only ever test the net-of-policy version of a ranking. If the reaction function is stable, scenario-implied sectoral credit rankings will be confronted, episode after episode, with outcomes that embed a policy response aimed at the top of the ranking, and a validation exercise that ignores this will misattribute the divergence to the scenario. The COVID literature documents the same severing of the exposure-to-failure link by government support [34]; Moll et al. [33] draw a related lesson from substitution margins. The implication for scenario-based supervision is that either scenarios begin to model the reactive fiscal function, or their sectoral outputs must be labelled explicitly as gross-of-policy exposure orderings that realised outcomes cannot directly test. One internal tension bounds any shielding story, and we state it: food manufacturing is itself energy-intensive and ETII-eligible, yet has the largest realised excess; universal EBRS did not begin until October 2022, and the ETII tier only from April 2023.

### 7.3 Why the pooled statistic misleads: mechanisms

Five mechanisms bear on the pooled negative, and the protocol's diagnostics separate them. The first is the pooling itself, and it is dispositive at the headline specification: the chart prints three risk-channel classes, the within-class orderings are exactly right, and the pooled statistic is negative only because the physical-risk class was projected least stressed and realised most stressed (Section 6.2). A supervisory reader who consumes the chart as printed, class by class, would have been correctly ordered within every class. The second is the endogenous fiscal response of Section 7.2, a candidate explanation for the between-class pattern that this design cannot test. The third is the horizon and unit mismatch: CBES projects impairments on large banks' books over 30 years, while the insolvency register is dominated by small companies over 3.5 years; the compulsory margin, closest to creditor-initiated default, is uninformative in either direction ($-0.036$), which is consistent with this mismatch. The fourth is the producer/user asymmetry: the 2021-2024 shock raised extraction revenues while a transition scenario would compress them; the leave-one-out shows the pooled point estimate does not hinge on extraction (dropping it strengthens the correlation to $-0.600$), so this asymmetry does not drive the pooled figure. The fifth is procedural composition under CIGA: the post-moratorium wave was CVL-led and concentrated in consumer-facing services, the pooled negative is CVL-led, and the pre-shock placebo (Section 6.4) shows the same negative predates the shock entirely, which is what a standing compositional feature, rather than an energy-crisis effect, would produce. We cannot apportion the between-class pattern across the last four channels with seven sectors and one episode, and we do not attempt to. The constructive point is that all five channels are generic, and a validation protocol that makes them explicit is the precondition for the accumulation of episodes to become informative.

### 7.4 The validation protocol and implications for scenario-based supervision

The protocol is the paper's reusable contribution, and the episode calibrates four design implications. First, publish backtestable outputs. The CBES sectoral projections exist only as Chart 4.4, which this paper had to digitise; machine-readable sectoral outputs with defined SIC mappings, stated precision, and the classification structure the authority itself considers meaningful are the minimum infrastructure of validability. The NGFS's May 2025 move to short-term (five-year) scenarios [28] is the right development on the horizon dimension, and we would argue the short-term scenarios should ship with a stated validation plan naming the realised variables (insolvency rates by sector, arrears, impairment charges by industry) against which the vintage will be scored, and the horizon over which. Second, read the published structure, and validate against it. The single most consequential step in this exercise was not a statistical choice but a rendering choice: pooling seven bars across three printed classes. A validation protocol must carry the chart's own classification into every statistic it computes, and must treat the rendering's precision as a constraint on which rank statements exist at all; two of this chart's orderings rest on gaps of one and two native pixels that no digitisation can resolve. Third, state what the rankings are meant to order. Exercises should declare which realised variables their sectoral outputs are meant to order (bank impairments, firm defaults, insolvencies), over what horizon, whether within or across risk-channel classes, and gross or net of anticipated policy response. Had the CBES stated that its ranking orders 30-year bank-book impairments gross of fiscal reaction, within risk-channel classes, our within-class result would read as a confirmation on the only margin the data can see. Fourth, embed the fiscal reaction function: a repeat exercise could include a policy-shielded scenario variant in which observed EBRS/EBDS-style support rules attach to the price path. The episode provides the calibration target.

### 7.5 The aggregate lesson

The aggregate stress was real and large: 19,694 excess insolvencies over the analysed sectors is a material credit event, and an exercise concerned only with system-level loss magnitudes would not be contradicted by the episode. The allocative question, which sectors were stressed, is the margin on which climate stress tests claim distinctive value, and on that margin this episode supports a narrower conclusion than either the critics or the defenders of scenario exercises might want: the pooled cross-class ordering is untestable in practice (unidentified sign, placebo-positive, seven observations), while the within-class orderings, the ones the chart actually prints, were exactly right at the headline specification. The realised incidence itself, services-led and flat-to-inverted along the energy-intensity gradient, is a documented historical fact that any future scenario design should be able to accommodate.

## 8. Limitations

The first limitation is the small number of sectors. The Bank published sectoral projections for only seven climate-vulnerable sectors; bank-level projections for services sectors were collected in the CBES templates but never published. All correlation-based conclusions carry $n = 7$ (within-class, $n = 2$ or $3$), are statistically insignificant by construction, and concern identification and decomposition, not magnitude.

Second, the sign of the pooled statistic is unidentified by design, and the pooled statistic itself is not episode-specific. The pooled negative holds against pre-pandemic levels but reverses under sector-specific pre-trend counterfactuals, vanishes on rates per active company, appears with the same magnitude in pre-shock placebo windows containing no energy shock (median $-0.368$), and spans $[-1.0000, +0.9429]$ over the full specification space with both ends nominally significant (Section 7.1, with winning cells). Neither the level nor the trend baseline is more credible than the other on annual counts of 6 to 70 per sector. Resolving the sign would require a sector-level counterfactual insolvency model whose own validity is precisely what a backtest is meant to test.

Third, the within-class result is exact only at the headline specification. Over the full derived space the transition-exposed union is positive in 82.0 per cent of cells and the physical class in 67.7 per cent; the decomposition characterises most of the space, not all of it, and with classes of two, two and three sectors no within-class correlation can be significant on its own.

Fourth, the evidence comes from one episode with an imperfect analogy to a transition. The 2021-2024 crisis is one realisation, driven by war and gas scarcity rather than carbon policy; the producer/user asymmetry means the extraction sector's realisation cannot be scored against a transition scenario; and the Late Action scenario schedules its stress from 2031, so the calendar-matched arm is No Additional Action, whose ordering the published chart does not resolve at the paper's own digitisation precision. Accumulating future episodes, and future, shorter-horizon scenario vintages [28], is the only remedy.

Fifth, there is a scope mismatch. The tested object is the published sectoral ranking, confronted with firm-population insolvencies; the CBES's own quantitative object, 30-year impairments on participating banks' books, remains unobservable and untested. The most bank-relevant observable margin, compulsory liquidation, is uninformative in either direction, which further limits the credit-risk reading.

Sixth, the design is descriptive. The window is saturated with interventions (CIGA, EBRS/EBDS, the wider post-pandemic recovery); no causal effect of energy prices on insolvencies is identified, and no causal role for the fiscal response is claimed. The difference-in-differences estimate is indicative only, with 12 clusters [39] and statistically insignificant coefficients, and the powered flagged-versus-rest test is also insignificant.

Seventh, measurement is imperfect, and the imperfection is arm-specific. The CBES values are the authors' digitisation, precise to $\pm 0.5$ pp against a chart whose native resolution is 4.99 pixels per percentage point. That precision resolves the Late Action ordering completely (minimum adjacent gap 2.01 pp, an algebraic invariance) but does not resolve Early Action (gaps of 0.77 and 0.93 pp) or No Additional Action (gaps of 0.23 and 0.31 pp, one and two native pixels), whose statistics are therefore intervals, and the underlying values were not requested from the Bank before digitising. Under the official definition the aggregate reconciles exactly with published statistics, but industry is unrecorded for 1.2% of in-window records, and coverage is England and Wales only.

Eighth, insolvency is not impairment. Company insolvency is one margin of credit distress; forbearance, restructuring, equity injections, and exit by dissolution are others. A backtest on banks' realised sectoral impairment charges (data not publicly available at this granularity) could order sectors differently.

Ninth, the licence for the test is conditional. We do not document that supervisors and banks consume CBES-style sectoral rankings as near-term watchlists, so the exercise is framed as a hypothetical-use test; if such rankings are in fact not so used, the scope mismatch is the whole story rather than a caveat.

## 9. Conclusion

Supervisory climate stress tests have never been validated against realised credit outcomes, and no protocol existed for doing so. This paper supplies both a reusable, fully open validation protocol and its first application, to the Bank of England's 2021 CBES, confronted with the 2021-2024 energy crisis through record-level insolvency data reconciled exactly to the official statistics. The aggregate credit event was severe: 19,694 excess company insolvencies over the analysed sectors, one third above a flat 2019 baseline, concentrated in low-energy-intensity services. The application's headline finding is methodological, and it is self-demonstrating. The pooled confrontation of the seven published sectors with realised insolvency returns a negative rank correlation ($-0.321$, exact $p = 0.498$), and an earlier version of this paper read that figure as evidence the ranking failed. It is not: the chart prints its seven sectors in three risk-channel classes, within every printed class the projected ordering matches the realised ordering exactly at the headline specification, the pooled negative is the maximum the within-class structure permits under block permutation, the same negative appears in pre-shock windows containing no energy shock, and over the full derived space of 24,840 admissible specifications the statistic spans both signs at nominal significance. A validation protocol that renders a chart without reading the classes printed on it, or that quotes rank statistics finer than the chart's own resolution, manufactures its verdict; ours did, and the corrected protocol carries the printed structure, the stated precision, the placebo windows and the full specification space as mandatory components. What the episode does establish empirically is the incidence of the realised stress: services-led, flat to inverted along the energy-intensity gradient (a gradient that survives rate rebasing and is absent before the shock), with targeted energy-bill support concentrated on the flagged sectors, and a fiscal reaction function that any scenario omitting it will leave untested against net-of-policy outcomes. None of this falsifies the CBES's 30-year bank-book projections, which were never insolvency forecasts. The remedy is not fewer scenarios but testable ones: machine-readable sectoral outputs with stated precision and classification structure, shorter stated horizons, explicit declarations of what the rankings are meant to order and whether they are gross or net of policy reaction, and a standing commitment to backtesting as realisations accumulate. This paper supplies the protocol, the first application, the data to repeat it, and a documented account of the failure mode to avoid.

---

## Data and code availability

All analysis inputs are open data: Insolvency Service record-level company insolvency statistics (May 2026 release), ONS UK Environmental Accounts energy-intensity tables, DESNZ Quarterly Energy Prices table 3.4.1, and ONS UK Business Counts (active enterprises by legal status and industry, retrieved via the Nomis API), all used under the Open Government Licence v3 [13,14,37,38]. The Bank of England CBES results publication is © Bank of England and is not redistributed with this paper; readers can obtain it from the Bank's website via the landing page cited in [1], and the authors' digitised values of Chart 4.4 are provided in machine-readable form (`data/processed/cbes_chart44_sectoral.csv`) with the attribution stated in Section 4.3, the printed risk-channel classes, and the digitisation precision statement carried beside the values. The complete pipeline (download manifests with checksums; cleaning, analysis, red-team, and figure code, `code/01_download.py` through `code/04_figures.py`; the processed datasets; and the visual-abstract script) reproduces every number, table, and figure in this paper from public sources. NGFS scenario data underlying the CBES are accessible via the NGFS Scenario Explorer [40] (registration required); this paper uses the NGFS Delayed Transition scenario only as operationalised by the Bank in [1].

## Acknowledgements and attribution

Contains public sector information licensed under the Open Government Licence v3.0 (Insolvency Service, DESNZ, ONS). ONS data © Crown copyright, used under OGL v3.0. CBES sectoral values are the authors' own digitisation of Chart 4.4 of: Bank of England, Results of the 2021 Climate Biennial Exploratory Scenario (May 2022), © Bank of England; the chart itself is not reproduced.

---

## References

[1] Bank of England (2022). Results of the 2021 Climate Biennial Exploratory Scenario (CBES). 24 May 2022. https://www.bankofengland.co.uk/stress-testing/2022/results-of-the-2021-climate-biennial-exploratory-scenario

[2] Bank of England (2021). Key elements of the 2021 Biennial Exploratory Scenario: Financial risks from climate change. 8 June 2021. https://www.bankofengland.co.uk/stress-testing/2021/key-elements-2021-biennial-exploratory-scenario-financial-risks-climate-change

[3] NGFS (2021). NGFS Climate Scenarios for Central Banks and Supervisors (Phase II). Network for Greening the Financial System, June 2021. https://www.ngfs.net/en/publications-and-statistics/publications/ngfs-climate-scenarios-central-banks-and-supervisors

[4] Baudino, P., and Svoronos, J.-P. (2021). Stress-testing banks for climate change: a comparison of practices. FSI Insights on policy implementation No 34, Bank for International Settlements. https://www.bis.org/fsi/publ/insights34.htm

[5] European Central Bank (2022). 2022 Climate Risk Stress Test. ECB Banking Supervision, July 2022. https://doi.org/10.2866/97350 (report: https://www.bankingsupervision.europa.eu/ecb/pub/pdf/ssm.climate_stress_test_report.20220708~2e3cc0999f.en.pdf)

[6] Borio, C., Drehmann, M., and Tsatsaronis, K. (2014). Stress-testing macro stress testing: Does it live up to expectations? Journal of Financial Stability, 12, 3-15. https://doi.org/10.1016/j.jfs.2013.06.001

[7] Alfaro, R., and Drehmann, M. (2009). Macro stress tests and crises: what can we learn? BIS Quarterly Review, December 2009. https://www.bis.org/publ/qtrpdf/r_qt0912e.htm

[8] Philippon, T., Pessarossi, P., and Camara, B. (2017). Backtesting European stress tests. NBER Working Paper 23083. https://doi.org/10.3386/w23083

[9] Frame, W. S., Gerardi, K., and Willen, P. S. (2015). The failure of supervisory stress testing: Fannie Mae, Freddie Mac, and OFHEO. Federal Reserve Bank of Boston Working Paper 15-4. https://www.bostonfed.org/publications/research-department-working-paper/2015/the-failure-of-supervisory-stress-testing-fannie-mae-freddie-mac-and-ofheo.aspx (SSRN: https://doi.org/10.2139/ssrn.2593492)

[10] Glasserman, P., and Tangirala, G. (2016). Are the Federal Reserve's stress test results predictable? Journal of Alternative Investments, 18(4), 82-97. https://doi.org/10.3905/jai.2016.18.4.082

[11] Ramadiah, A., Fricke, D., and Caccioli, F. (2022). Backtesting macroprudential stress tests. Journal of Economic Dynamics and Control, 137, 104333. https://doi.org/10.1016/j.jedc.2022.104333

[12] Acharya, V. V., Berner, R., Engle, R. F., Jung, H., Stroebel, J., Zeng, X., and Zhao, Y. (2023). Climate stress testing. Annual Review of Financial Economics, 15, 291-326. https://doi.org/10.1146/annurev-financial-110921-101555

[13] Department for Energy Security and Net Zero (2026). Quarterly Energy Prices, table 3.4.1: Prices of fuels purchased by non-domestic consumers in the UK excluding CCL. https://www.gov.uk/government/statistical-data-sets/gas-and-electricity-prices-in-the-non-domestic-sector

[14] Insolvency Service (2026). Company Insolvency Statistics: May 2026 (record-level data, data tables, long-run series). https://www.gov.uk/government/statistics/company-insolvencies-may-2026

[15] Department for Business, Energy & Industrial Strategy / DESNZ (2022). Energy Bill Relief Scheme: help for businesses and other non-domestic customers. https://www.gov.uk/guidance/energy-bill-relief-scheme-help-for-businesses-and-other-non-domestic-customers

[16] Department for Energy Security and Net Zero (2023). Energy Bills Discount Scheme. https://www.gov.uk/guidance/energy-bills-discount-scheme

[17] Corporate Insolvency and Governance Act 2020 (c. 12). https://www.legislation.gov.uk/ukpga/2020/12/contents

[18] Battiston, S., Mandel, A., Monasterolo, I., Schütze, F., and Visentin, G. (2017). A climate stress-test of the financial system. Nature Climate Change, 7, 283-288. https://doi.org/10.1038/nclimate3255

[19] Monasterolo, I. (2020). Climate change and the financial system. Annual Review of Resource Economics, 12, 299-320. https://doi.org/10.1146/annurev-resource-110119-031134

[20] Campiglio, E., Dafermos, Y., Monnin, P., Ryan-Collins, J., Schotten, G., and Tanaka, M. (2018). Climate change challenges for central banks and financial regulators. Nature Climate Change, 8, 462-468. https://doi.org/10.1038/s41558-018-0175-0

[21] Vermeulen, R., Schets, E., Lohuis, M., Kölbl, B., Jansen, D.-J., and Heeringa, W. (2021). The heat is on: A framework for measuring financial stress under disruptive energy transition scenarios. Ecological Economics, 190, 107205. https://doi.org/10.1016/j.ecolecon.2021.107205

[22] Alogoskoufis, S., Dunz, N., Emambakhsh, T., Hennig, T., Kaijser, M., Kouratzoglou, C., Muñoz, M. A., Parisi, L., and Salleo, C. (2021). ECB economy-wide climate stress test: Methodology and results. ECB Occasional Paper 281. https://doi.org/10.2866/460490

[23] Reinders, H. J., Schoenmaker, D., and van Dijk, M. A. (2023). A finance approach to climate stress testing. Journal of International Money and Finance, 131, 102797. https://doi.org/10.1016/j.jimonfin.2022.102797

[24] Pindyck, R. S. (2013). Climate change policy: What do the models tell us? Journal of Economic Literature, 51(3), 860-872. https://doi.org/10.1257/jel.51.3.860

[25] Chenet, H., Ryan-Collins, J., and van Lerven, F. (2021). Finance, climate-change and radical uncertainty: Towards a precautionary approach to financial policy. Ecological Economics, 183, 106957. https://doi.org/10.1016/j.ecolecon.2021.106957

[26] Fiedler, T., Pitman, A. J., Mackenzie, K., Wood, N., Jakob, C., and Perkins-Kirkpatrick, S. E. (2021). Business risk and the emergence of climate analytics. Nature Climate Change, 11, 87-94. https://doi.org/10.1038/s41558-020-00984-6

[27] Trust, S., Joshi, S., Lenton, T., and Oliver, J. (2023). The Emperor's New Climate Scenarios: Limitations and assumptions of commonly used climate-change scenarios in financial services. Institute and Faculty of Actuaries and University of Exeter, July 2023. https://actuaries.org.uk/media/qeydewmk/the-emperor-s-new-climate-scenarios.pdf

[28] NGFS (2025). NGFS Short-term Climate Scenarios for central banks and supervisors. Network for Greening the Financial System, May 2025. https://www.ngfs.net/en/publications-and-statistics/publications/ngfs-short-term-climate-scenarios-central-banks-and-supervisors

[29] Deng, M., Leippold, M., Wagner, A. F., and Wang, Q. (2022). Stock prices and the Russia-Ukraine war: Sanctions, energy and ESG. Swiss Finance Institute Research Paper / CEPR Discussion Paper 17207. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4121382

[30] Parlatore, C., and Philippon, T. (2025). Designing stress scenarios. Journal of Finance, 80(2), 833-873. https://doi.org/10.1111/jofi.13422

[31] Kilian, L. (2008). The economic effects of energy price shocks. Journal of Economic Literature, 46(4), 871-909. https://doi.org/10.1257/jel.46.4.871

[32] Guan, Y., Yan, J., Shan, Y., Zhou, Y., Hang, Y., Li, R., Liu, Y., Liu, B., Nie, Q., Bruckner, B., Feng, K., and Hubacek, K. (2023). Burden of the global energy price crisis on households. Nature Energy, 8, 304-316. https://doi.org/10.1038/s41560-023-01209-8

[33] Moll, B., Schularick, M., and Zachmann, G. (2023). The power of substitution: The great German gas debate in retrospect. Brookings Papers on Economic Activity, Fall 2023, 395-481. https://doi.org/10.1353/eca.2023.a935431

[34] Gourinchas, P.-O., Kalemli-Özcan, Ş., Penciakova, V., and Sander, N. (2025). SME failures under large liquidity shocks: an application to the COVID-19 crisis. Journal of the European Economic Association, 23(2), 431-480. https://doi.org/10.1093/jeea/jvae041

[35] Office for National Statistics (2022). Rising business insolvencies and high energy prices. 7 October 2022. https://www.ons.gov.uk/businessindustryandtrade/changestobusiness/bankruptcyinsolvency/articles/risingbusinessinsolvenciesandhighenergyprices/2022-10-07

[36] NGFS (2022). Not too late: Confronting the growing odds of a late and disorderly transition. Network for Greening the Financial System, September 2022. https://www.ngfs.net/sites/default/files/media/2022/09/07/not_too_late_-_confronting_the_growing_odds_of_a_late_and_disorderly_transition.pdf

[37] Office for National Statistics (2026). Energy use: by industry reallocated to final consumer and energy intensity (UK Environmental Accounts), release 5 June 2026. https://www.ons.gov.uk/economy/environmentalaccounts/datasets/ukenvironmentalaccountsenergyreallocatedenergyconsumptionandenergyintensityunitedkingdom

[38] Office for National Statistics (2026). UK Business Counts: enterprises by industry and legal status (IDBR), dataset NM_142_1, retrieved via the Nomis API. https://www.nomisweb.co.uk/datasets/idbrent

[39] Cameron, A. C., Gelbach, J. B., and Miller, D. L. (2008). Bootstrap-based improvements for inference with clustered errors. Review of Economics and Statistics, 90(3), 414-427. https://doi.org/10.1162/rest.90.3.414

[40] NGFS. NGFS Scenarios Portal. https://www.ngfs.net/ngfs-scenarios-portal/

---

## Appendix

### Table A1: Baseline sensitivity of the aggregate excess (E&W, 2021Q3-2024Q4)

| Baseline | Expected (official) | Excess | % excess | % excess (broad) |
|---|---|---|---|---|
| Flat 2019 [headline] | 58,894 | +19,694 | +33.4% | +31.0% |
| 2019 seasonal-matched | 58,729 | +19,859 | +33.8% | +31.4% |
| 2017-19 average | 54,268 | +24,320 | +44.8% | +31.6% |
| Linear pre-trend 2016-19, extrapolated | 69,738 | +8,850 | +12.7% | +12.2% |

Actual insolvencies over the 18 analysed sections: 78,588 (official definition); the all-section E&W official total over the window is 79,650, and the all-section broad total is 80,625. Expected = baseline construction over the 14-quarter window. Source: `data/processed/baseline_sensitivity.csv`; all-section totals from `RESULTS.md` §7.3.

The near-identity of the broad-definition 2017-19 variant ($+31.6\%$) is an artefact of bulk-processed cases inflating 2017-18 broad counts. Official counts were rising steeply pre-COVID, so an average-based baseline raises the measured excess while a trend-based counterfactual roughly halves it.

### Table A2: Realised excess insolvencies by SIC section (E&W, official definition, 2021Q3-2024Q4 vs 2019)

| Section | Name | % excess (official) | % excess (broad) | Energy intensity 2019 (TJ/£m GVA) |
|---|---|---|---|---|
| P | Education | +83.9% | +79.3% | 0.55 |
| S | Other service activities | +56.5% | +54.0% | 0.76 |
| A | Agriculture, forestry and fishing | +53.6% | +54.7% | 8.10 |
| H | Transport and storage | +50.2% | +45.8% | 14.52 |
| J | Information and communication | +48.6% | +46.1% | 0.33 |
| L | Real estate activities | +42.2% | +42.3% | 0.08 |
| M | Professional, scientific and technical | +39.8% | +37.1% | 0.32 |
| G | Wholesale and retail trade | +37.7% | +34.7% | 1.52 |
| B | Mining and quarrying | +36.3% | +21.9% | 5.75 |
| K | Financial and insurance activities | +34.6% | +32.2% | 0.16 |
| I | Accommodation and food services | +34.2% | +33.5% | 1.85 |
| R | Arts, entertainment and recreation | +30.6% | +29.6% | 1.07 |
| Q | Human health and social work | +28.7% | +26.5% | 0.66 |
| F | Construction | +25.8% | +23.6% | 1.59 |
| N | Administrative and support services | +22.5% | +20.9% | 0.42 |
| C | Manufacturing | +20.1% | +14.8% | 7.23 |
| D | Electricity, gas, steam and AC supply | +10.2% | +15.1% | 2.82 |
| E | Water supply; sewerage and waste | -8.4% | -12.1% | 3.72 |

Sections O, T, U (negligible corporate insolvency exposure) and V (industry not captured) excluded. Intensity: ONS 2019 energy use per £ million GVA, reallocated to final consumer. Source: `data/processed/excess_by_section.csv`.

### Table A3: Full scenario grid (level baselines), with the digitisation precision respected

| Scenario | Variant | $n$ | $\rho$ | exact $p$ |
|---|---|---|---|---|
| Late Action | official, 2021Q3-2024Q4 [headline] | 7 | -0.321 | 0.498 |
| Late Action | official, 2022Q2-2024Q4 (post-CIGA) | 7 | -0.500 | 0.267 |
| Late Action | official, 2022Q3-2024Q4 (post-publication) | 7 | -0.500 | 0.267 |
| Late Action | broad def., 2021Q3-2024Q4 | 7 | -0.536 | 0.236 |
| Late Action | broad def., 2022Q2-2024Q4 | 7 | -0.643 | 0.139 |
| Late Action | official, CVL-only, 2021Q3-2024Q4 | 6 | -0.200 | 0.714 |
| Late Action | official, administration-only | 6 | -0.314 | 0.564 |
| Late Action | official, compulsory-only, 2023Q1-2024Q4 | 7 | -0.036 | 0.964 |
| Late Action | official, rates per active company | 7 | +0.036 | 0.964 |
| Early Action | official, 2021Q3-2024Q4 | 7 | [-0.500, -0.321] | $\ge$ 0.267 |
| Early Action | official, 2022Q2-2024Q4 | 7 | [-0.571, -0.500] | $\ge$ 0.200 |
| Early Action | broad def., 2021Q3-2024Q4 | 7 | [-0.679, -0.536] | $\ge$ 0.088 |
| Early Action | broad def., 2022Q2-2024Q4 | 7 | [-0.679, -0.607] | $\ge$ 0.088 |
| Early Action | official, CVL-only | 6 | [-0.600, -0.200] | $\ge$ 0.242 |
| Early Action | official, compulsory-only, 2023Q1-2024Q4 | 7 | [-0.143, +0.071] | $\ge$ 0.713 |
| Early Action | official, rates per active company | 7 | [-0.143, +0.036] | $\ge$ 0.713 |
| No Additional Action | official, 2021Q3-2024Q4 | 7 | [+0.071, +0.321] | $\ge$ 0.498 |
| No Additional Action | official, 2022Q2-2024Q4 | 7 | [0.000, +0.214] | $\ge$ 0.595 |
| No Additional Action | broad def., 2021Q3-2024Q4 | 7 | [-0.214, -0.071] | $\ge$ 0.595 |
| No Additional Action | broad def., 2022Q2-2024Q4 | 7 | [-0.107, +0.036] | $\ge$ 0.840 |
| No Additional Action | official, CVL-only | 6 | [-0.029, +0.200] | $\ge$ 0.714 |
| No Additional Action | official, compulsory-only, 2023Q1-2024Q4 | 7 | [+0.036, +0.357] | $\ge$ 0.444 |
| No Additional Action | official, rates per active company | 7 | [+0.429, +0.607] | $\ge$ 0.167 |

Spearman $\rho$ with exact two-sided permutation $p$; $n = 7$ CBES sectors except where noted. The Late Action ordering is determined at the stated $\pm 0.5$ pp digitisation precision (minimum adjacent gap 2.01 pp), so its rows are point values. The Early Action and No Additional Action orderings are not determined at that precision (four admissible orderings each; Section 4.3): their rows report the interval of $\rho$ over admissible readings and the smallest exact $p$ any reading attains. Point statistics for those two arms exist only at the digitised point values, which the chart's resolution cannot certify. Source: `data/processed/rank_correlations.csv`; intervals from `code/v2/_repair_precision_intervals.json`.

Headline-window Pearson correlation, Late Action vs official excess: $r = -0.438$ (asymptotic $p = 0.326$).

### Table A4: Difference-in-differences estimates, high vs low energy-intensity terciles

| Specification | $\mathrm{high} \times \mathrm{post}$ (log points) | SE | $p$ | $n$ |
|---|---|---|---|---|
| Official definition | -0.093 | 0.077 | 0.231 | 288 |
| Broad definition | -0.115 | 0.075 | 0.123 | 288 |

Dependent variable: $\log(1 + \text{quarterly insolvencies})$, equation (3), 2019Q1-2024Q4; high tercile $\{\text{A, B, C, D, E, H}\}$ (top third by 2019 energy intensity), low tercile $\{\text{J, K, L, M, N, P}\}$ (bottom third; middle six sections dropped); section and quarter fixed effects; post = 2021Q3 onwards; SEs clustered by section (12 clusters; inference indicative only). Source: `data/processed/did_estimates.csv`.

### Table A5: Dating the energy price shock (DESNZ QEP 3.4.1, non-domestic, excl. CCL)

| Metric | Value |
|---|---|
| Gas, 2019 average | 2.333 p/kWh |
| Electricity, 2019 average | 12.239 p/kWh |
| First quarter gas $\geq 2 \times$ 2019 average | 2022Q2 |
| Gas peak | 2023Q1: 6.925 p/kWh ($2.97 \times$ 2019) |
| Electricity peak | 2023Q4: 27.898 p/kWh ($2.28 \times$ 2019) |
| Analysis window | 2021Q3-2024Q4 |

Source: `data/processed/shock_dating.csv`.

### Table A6: The $n = 7$ evidence, quantified exactly

| Quantity | Value |
|---|---|
| Exact null $P(\rho \le -0.321)$ | 0.249 |
| Exact null $P(\rho \le -0.5)$ | 0.133 |
| Exact null $P(\rho \le -0.643)$ | 0.069 |
| Joint exact $P(\text{all six variants} < 0)$ | 0.157 |
| Joint exact $P(\text{mean } \rho \le -0.373)$ | 0.153 |
| Power $P(\text{sample } \rho > 0 \mid \text{true } \rho_s = 0.3)$ | 0.740 |
| Power $P(\text{sample } \rho > 0 \mid \text{true } \rho_s = 0.5)$ | 0.876 |
| Power $P(\text{sample } \rho > 0 \mid \text{true } \rho_s = 0.7)$ | 0.963 |
| Power $P(\text{sample } \rho > 0 \mid \text{true } \rho_s = 0.9)$ | 0.998 |

Exact permutation over the $7! = 5040$ orderings; tail probabilities include permutations attaining the boundary value. Joint permutation across the six Late Action variants (labels permuted once, jointly); power by 200,000-draw Gaussian-copula simulation. Source: `data/processed/redteam_evidence.csv`; boundary convention per `RESULTS.md` §13.

### Table A7: Window start and end grid; the pooled correlation is positive in 0 of 9 cells (Late Action, official definition, level baseline)

| start \ end | 2023Q4 | 2024Q4 | 2025Q4 |
|---|---|---|---|
| 2021Q3 (shock onset) | -0.214 | -0.321 | -0.464 |
| 2022Q2 (post-CIGA) | -0.536 | -0.500 | -0.577 |
| 2022Q3 (post-publication) | -0.536 | -0.500 | -0.500 |

Spearman $\rho$; positive in 0 of 9 cells. Source: `data/processed/redteam_window_grid.csv`.

### Table A8: Leave-one-out, both directions (Late Action, official definition, headline window)

| Excluded sector | $\rho$ ($n = 6$) |
|---|---|
| Petroleum & gas extraction, mining | -0.600 (favourable) |
| Forestry & fishing | -0.429 |
| Gas, steam, electricity & AC supply | -0.314 |
| Manufacturing (other) | -0.257 |
| Manufacturing (coke & petroleum) | -0.257 (unfavourable) |
| Manufacturing (food) | -0.143 |
| Crop & animal production | -0.143 |

Spearman $\rho$ on the remaining six sectors. Source: `data/processed/redteam_leave_one_out.csv`.

### Table A9: Sector-mapping perturbation and exposure weighting

| Mapping variant | $\rho$ range | Positive |
|---|---|---|
| Official, headline window | [-0.429, -0.072] | 0 of 36 |
| Official, post-CIGA | [-0.536, -0.286] | 0 of 36 |
| Broad, headline window | [-0.679, +0.036] | 2 of 36 |

| Weighting variant | Unweighted $\rho$ | Exposure-weighted $\rho$ |
|---|---|---|
| Official headline | -0.321 | -0.362 |
| Official post-CIGA | -0.500 | -0.365 |
| Broad headline | -0.536 | -0.705 |

Left: Spearman $\rho$ range across the 36 defensible SIC mappings (`data/processed/redteam_mapping_grid.csv`). Right: unweighted versus CBES-exposure-weighted rank correlation (`data/processed/redteam_exposure_weighted.csv`).

