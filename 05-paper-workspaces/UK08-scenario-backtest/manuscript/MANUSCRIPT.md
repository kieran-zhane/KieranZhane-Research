# Backtesting a Supervisory Climate Stress Test: A Validation Protocol and the Endogenous-Policy Blind Spot in Sectoral Credit Rankings

Target journal: Journal of Financial Stability (fallback: Energy Economics)
Manuscript status: G5 red-team revision (Rev 4), 2026-07-18. All empirical values reproduce from the open pipeline in `code/` and are recorded in `RESULTS.md` (see Data and code availability).

---

## Abstract

Supervisory climate stress tests now inform capital planning at the largest banks, yet none of their credit-loss projections has been confronted with a realised credit outcome, and no protocol exists for doing so. This paper contributes a reusable, open validation protocol for supervisory climate scenario exercises and applies it in the first backtest of such an exercise's credit-loss projections. The Bank of England's 2021 Climate Biennial Exploratory Scenario (CBES) published projected 30-year credit-impairment changes for seven climate-vulnerable sectors. The 2021–2024 energy crisis, whose wholesale phase began in August–September 2021, roughly eight months before the CBES results appeared in May 2022, delivered a realised repricing of fossil energy inputs with disorderly-transition features. Using record-level Insolvency Service data for England and Wales, reconciled exactly to the published official statistics, we test whether the CBES Late Action sectoral ranking was informative about near-term insolvency. It was not positively informative: every point estimate is negative (Spearman $\rho = -0.32$, $n = 7$), none is significant (exact null $P(\rho \le -0.321) = 0.249$), and the sign is not robust, reversing to $+0.14$ under sector-specific pre-trend counterfactuals and to $+0.04$ on insolvency rates per active company. Aggregate excess insolvencies were large ($+33.4\%$) but fell on low-energy-intensity services, because targeted fiscal support shielded the flagged energy-intensive sectors: an endogenous-policy blind spot that any scenario omitting the fiscal reaction function will share. Sectoral projections were digitised by the authors from Chart 4.4, © Bank of England.

## Highlights

- First open validation protocol for backtesting supervisory climate stress tests.
- CBES Late Action sectoral ranking was not positively informative about insolvency.
- All rank estimates negative, none significant; sign flips to +0.14 under pre-trends.
- Excess insolvencies (+33.4%) fell on low-energy-intensity services, not industry.
- Targeted energy-bill support shielded exactly the sectors the scenarios flag.

JEL codes: G21, G28, G33, Q41, Q54
Keywords: climate stress testing; scenario analysis; backtesting; validation protocol; corporate insolvency; energy crisis; policy endogeneity; CBES; NGFS

Visual abstract: `visual_abstract.png`, the CBES Late Action sector ranking against the realised excess-insolvency ranking, 2021Q3–2024Q4, annotated with the bound on the finding.

---

## 1. Introduction

Climate scenario analysis has become a core instrument of prudential supervision. The Bank of England's 2021 Climate Biennial Exploratory Scenario (CBES) asked the largest UK banks and insurers to project thirty years of credit losses under three climate policy paths [1,2], built on scenarios developed by the Network for Greening the Financial System (NGFS) [3]; parallel exercises have been run by a growing number of authorities [4], including the European Central Bank's 2022 climate risk stress test [5]. These exercises shape supervisory expectations, disclosure requirements, and, increasingly, the internal credit models of the participating institutions.

Two things are absent from this practice. No supervisory climate stress test's credit-loss projections have been validated against a realised credit outcome, and no protocol exists for carrying out such a validation as realisations become available. This contrasts with conventional stress testing, where a small body of work confronts projections with realisations: macro stress tests failed to flag most historical banking crises [6,7]; European solvency stress tests, once macro outcomes materialised, proved informative on average [8]; the one US supervisory stress test that ran long enough to meet its own stress (OFHEO's exercise for Fannie Mae and Freddie Mac) failed [9]; successive Federal Reserve stress-test rounds became so mutually predictable as to raise questions about their marginal information content [10]; and the macroprudential-model literature has begun to backtest fire-sale stress tests against historical bank data [38]. For supervisory climate exercises no such validation exists, and recent reviews of climate stress testing discuss scenario design, data, and modelling at length, and validation not at all [11].

This paper makes the validation protocol its primary contribution, and runs the first application of it. The protocol is deliberately generic: open data and open code; a machine-readable rendering of the scenario's published sectoral output; an outcome variable reconciled exactly to official statistics under a stated count definition, with a dual definition reported throughout; an explicit grid of baseline counterfactuals, including sector-specific pre-trends and rates per unit of exposure; a digitisation audit; and a confounder decomposition that names each threat rather than netting it away. The protocol's purpose is to make scenario outputs confrontable with outcomes in a way that other exercises can reuse as episodes accumulate. Applying it to the CBES yields a second contribution that is structural rather than episode-specific: the realised outcome embeds the government's fiscal reaction, which shields precisely the sectors the scenario flags, so a scenario that omits the reaction function will systematically misorder net-of-policy outcomes. We call this the endogenous-policy blind spot and argue it is a property of scenario-based supervision, not of this episode.

The application is possible because, between mid-2021 and 2024, Great Britain experienced an energy price shock of the magnitude and speed that disorderly-transition scenarios contemplate. Average non-domestic gas prices, 2.333 p/kWh in 2019, first exceeded twice their 2019 average in 2022Q2 and peaked in 2023Q1 at 6.925 p/kWh (2.97 times the 2019 level), while non-domestic electricity peaked at 27.898 p/kWh in 2023Q4, 2.28 times its 2019 average [12]. The wholesale phase began in August–September 2021, roughly eight months before the CBES results were published on 24 May 2022; the scenarios themselves were fixed in June 2021, before the shock. The shock originated in gas markets and war rather than in carbon policy, and we are explicit below about where the analogy holds (a sudden, large, persistent repricing of fossil energy inputs for energy-using sectors) and where it breaks (energy producers gained revenue rather than losing it, and no carbon-pricing or stranded-asset channel operated). Realised credit outcomes are observable in full: the Insolvency Service publishes record-level company insolvencies for England and Wales with SIC 2007 industry codes [13].

We confront the CBES's published sectoral credit projections with these realised outcomes. The CBES results publication reports, for seven climate-vulnerable sectors, the projected change in the cumulative 30-year impairment rate on participating banks' lending under each scenario (Chart 4.4 of [1]). We digitise these values (no machine-readable annex exists; Section 4 documents the method and its $\pm 0.5$ pp precision), construct realised excess insolvencies by sector over the crisis window 2021Q3–2024Q4 relative to a 2019 baseline, and ask a deliberately modest, ordinal question: was the scenario's sector ranking informative about near-term credit stress? Because we cannot document that supervisors and banks consume CBES-style sectoral rankings as near-term watchlists, we frame the exercise conditionally, as a hypothetical-use test: if the published ordering were consumed as a near-term sectoral vulnerability signal, as sectoral stress-test outputs commonly are, would it have pointed in the right direction for the first realised energy stress?

The answer is that it was not positively informative, and that this negative statement is the strongest claim the data support. Under the official Insolvency Service count definition, the Spearman rank correlation between the CBES Late Action (disorderly) sectoral ranking and realised excess insolvencies is $\rho = -0.321$; every variant we compute within the class of baselines defined against pre-pandemic levels is negative, and none is statistically significant. Three quantifications discipline the reading. First, with $n = 7$ the headline arises by chance roughly one time in four: the exact null gives $P(\rho \le -0.321) = 0.249$, and an exact joint permutation across the six Late Action variants gives $P(\text{all six} < 0) = 0.157$. Second, the sign is not robust. Under sector-specific pre-trend counterfactuals, the sector analogue of the pipeline's own fourth baseline, $\rho$ reverses to $+0.14$ ($p = 0.76$); on insolvency rates per active company it is $+0.04$ ($p = 0.94$). Third, the design has power against a strongly informative ranking (the probability of a positive sample correlation is 0.963 if the true rank correlation is 0.7) but cannot distinguish an uninformative ranking from an anti-informative one. The defensible statement is therefore that the published ranking carried no detectable positive information about near-term insolvency; a strongly informative ranking is rejected, noise is not.

The sector-level anatomy underlying the negative result is itself informative. Two of the three sectors projected to be least stressed under the disorderly scenario, food manufacturing and crop and animal production, suffered the largest realised excess insolvencies ($+92.6\%$ and $+61.7\%$); the second-highest-projected sector, other manufacturing, landed at $+13.9\%$, far below the rest-of-economy benchmark of $+34.8\%$. The economy-wide excess was large (19,694 excess insolvencies over the 18 analysed SIC sections, $+33.4\%$ against a flat 2019 baseline; $+12.7\%$ to $+44.8\%$ across baseline variants), but it fell on low-energy-intensity, consumer-facing services rather than on the energy-intensive industries the scenarios flag. A section-level energy-intensity gradient runs weakly negative rather than positive (Spearman $\rho = -0.19$ across 18 SIC sections, and $-0.222$ on rates per active company), and a difference-in-differences comparison of high- against low-energy-intensity sectors finds, if anything, smaller insolvency increases in the high-intensity group ($-0.093$ log points, $p = 0.23$).

Three caveats discipline the interpretation, and we state them as prominently as the finding. First, with only seven published sectors, no rank correlation of any plausible magnitude is statistically significant, and the paper's claim is the absence of positive information, quantified as above, not the significance of any estimate. Second, there is a scope mismatch, which we regard as part of what a first backtest reveals: CBES projected impairments on large banks' loan books over 30 years; we observe company insolvencies dominated by small firms over 3.5 years. CBES projections were never insolvency forecasts, and this paper does not treat them as such; it tests whether the published sectoral ordering was ordinally informative about near-term credit stress in the sectors' populations of firms. The most bank-relevant observable margin, compulsory liquidation, the procedure closest to creditor-initiated default, is uninformative in either direction ($\rho \approx -0.04$), and this qualifies the credit relevance of the exercise. Third, the realised outcome embeds the policy response: the Energy Bill Relief Scheme (October 2022 to March 2023) and the Energy Bills Discount Scheme (April 2023 to March 2024, with an Energy and Trade Intensive Industries top-up) subsidised non-domestic energy bills, with support explicitly concentrated on energy- and trade-intensive industries [14,15]; these are the sectors the scenarios flag. Insolvency moratoria under the Corporate Insolvency and Governance Act 2020 additionally suppressed and then released insolvencies across the window [16].

We are equally clear about what this paper is not. It is not a demonstration that the CBES was wrong: a 30-year impairment projection cannot be falsified by 3.5 years of small-company insolvencies, and several mechanisms that reconcile the two are themselves findings of the paper. Nor is it a further contribution to the scenario-critique literature, which is already extensive. It is a constructive exercise: a reusable validation protocol, the first realised-outcome backtest of a supervisory climate stress test's credit-loss projections, an empirical account of why the first realised transition-like shock produced a sectoral incidence that carried no positive information about the published ranking, and a structural argument about policy endogeneity.

This paper makes three contributions. First, methodologically, we contribute the validation protocol itself, together with the first machine-readable version of the CBES sectoral projections (digitised, audited, and released), a reconciliation of record-level insolvency data to the published official statistics that is exact to the last digit, and a full accounting of how count definitions, baselines, rates, and insolvency-procedure composition move the answer. Second, to the stress-testing literature, we provide to our knowledge the first backtest of any supervisory climate stress exercise's credit-loss projections against realised credit outcomes, extending the conventional-stress-test validation tradition [6–10,38] to the climate domain where reviews note none exists [11], and we quantify exactly what an $n = 7$ ordinal test can and cannot establish. Third, to the literature on scenario-based supervision, we identify the endogenous-policy blind spot: the realised scenario-to-outcome mapping includes a fiscal reaction that systematically protects the scenario's most-flagged sectors, so no refinement of the price path or the credit model can make a gross-of-policy ranking order net-of-policy outcomes.

The remainder of the paper proceeds as follows. Section 2 positions the paper in four literatures. Section 3 describes the institutional setting. Section 4 describes the data, the official-definition reconciliation, and the digitisation. Section 5 specifies the methods and the validation protocol. Section 6 reports results, including the exact quantification of the $n = 7$ evidence, the sector-pre-trend and rate counterfactuals that bound the sign, and the powered aggregate test. Section 7 discusses the endogenous-policy blind spot and the implications for scenario-based supervision. Section 8 states limitations, and Section 9 concludes.

## 2. Literature

### 2.1 Climate stress testing

Academic climate stress testing begins with Battiston et al. [17], who propose a network-based climate stress test of European banks and establish the field's central claim: transition risk is material, unevenly distributed across sectors, and amplified by financial interconnection. Monasterolo [18] surveys the ensuing literature; Campiglio et al. [19] frame the policy question for central banks and financial regulators. On the supervisory side, De Nederlandsche Bank's energy-transition stress test [20] pioneered the translation of disruptive transition scenarios into industry-level financial stress; the ECB's economy-wide climate stress test [21] built a top-down counterpart covering millions of firms; and the ECB's 2022 supervisory exercise [5] tested banks' own capabilities. Reinders et al. [22] develop a contingent-claims approach that maps carbon-price shocks into debt and equity revaluations at the industry level. Acharya et al. [11] provide the canonical review of how supervisory climate scenarios are designed and mapped into financial outcomes. Two features of this literature motivate our exercise: sectoral rankings (which sectors are most exposed) are its most operational output; and no validation of these outputs against realised credit outcomes has, to date, been published.

### 2.2 Scenario critique

A parallel literature questions the epistemic status of long-horizon climate-economy scenarios. Pindyck's critique of integrated assessment models [23], that key inputs are arbitrary and the models close to useless as guides to policy magnitudes, transfers with little modification to the damage and transition modules underlying financial scenarios. Chenet et al. [24] argue that climate-related financial risk is radically uncertain, so probabilistic scenario outputs invite misplaced confidence; Fiedler et al. [25] warn that climate analytics for business risk have outrun the underlying science; and the Institute and Faculty of Actuaries' widely discussed report [26] catalogues the ways regulatory scenarios may understate risk, including benign-seeming outputs from severe narratives. The NGFS itself responded to one strand of this critique, the mismatch between multi-decade scenario horizons and the decision horizons of financial institutions, by publishing, in May 2025, its first short-term (five-year) scenarios [27]. A separate, market-based literature has confronted transition-risk measures with realised equity returns around the same 2022 shock: Deng et al. [40] find that stocks more exposed to transition-policy risk outperformed after the invasion, which they read as investors pricing a slowdown of the transition. Our contribution differs in kind from both: rather than critiquing how scenarios are constructed, or reading market prices, we test a supervisory exercise's published credit-loss output against a realised credit outcome. The distinction matters because the validation literature for supervisory climate exercises does not exist, and because our finding, that the realised ranking carried no positive information even though the aggregate shock was large, is not one the construction-critique literature predicts.

### 2.3 Backtesting and validation of stress tests

The conventional stress-testing literature offers the template we adapt. Borio et al. [6] argue that macro stress tests are structurally ill-suited to early warning; Alfaro and Drehmann [7] show that pre-crisis stress scenarios rarely matched the severity of subsequent crises. On the validation side, Philippon et al. [8] recover banks' factor exposures from EU stress-test disclosures and show that, conditional on realised macro outcomes, projected losses predicted realised losses without systematic bias: stress tests can pass a backtest. Frame et al. [9] dissect the one that failed: OFHEO's stress test held its model and scenario static for a decade, underpredicting GSE mortgage losses just as the stress it contemplated arrived. Glasserman and Tangirala [10] show that successive Fed stress-test results became highly correlated across rounds, questioning their marginal information; Parlatore and Philippon [28] provide a theory of scenario design as optimal learning about unknown exposures. Closest in method to the present paper, Ramadiah, Fricke and Caccioli [38] backtest macroprudential fire-sale stress-test models against historical bank data; that exercise validates a class of contagion models rather than a supervisory exercise's published output, and it is not a climate exercise, but it is the nearest antecedent to backtesting stress tests as a research programme, and our priority claim is scoped against it. We import three lessons: validation requires confronting projections with realisations conditional on the realised shock (our energy-price conditioning); definitional choices in the outcome variable must be transparent (our dual count definitions and baseline grid); and a single backtest is informative about the mapping from scenario to outcome, not necessarily about the scenario itself (our decomposition in Section 7).

### 2.4 The 2021–2024 energy crisis and corporate distress

The macroeconomics of energy price shocks is classical [29]; the 2021–2024 crisis originated in European natural-gas markets and prompted a fiscal response of unprecedented breadth. Guan et al. [30] quantify the global household cost-of-living burden; Moll et al. [31] document that feared worst-case output losses in Germany did not materialise, in large part because substitution margins exceeded engineering priors, a caution against mechanical scenario-to-outcome mappings that our results echo on the credit margin. On corporate distress under large liquidity shocks, Gourinchas et al. [32] show for the COVID episode that government support severed the usual link between shock exposure and SME failure; this is the closest analogue to our finding that energy-bill support inverted the expected insolvency gradient. For Great Britain specifically, an early official analysis by the Office for National Statistics linked the rising insolvency count to energy prices within the crisis window [39]; that analysis is descriptive, covers roughly the first third of our window, and applies no scenario confrontation, count-definition duality, or baseline sensitivity, all of which we add. To our knowledge no prior work connects either literature to the validation of climate stress tests.

## 3. Institutional setting

### 3.1 The CBES and its scenarios

The Bank of England launched the CBES in June 2021 [2] and published results on 24 May 2022 [1]. Participants, the largest UK banks and insurers, projected losses over a 30-year horizon (2021–2050) under three scenarios on fixed balance sheets: Early Action (an orderly transition beginning immediately), Late Action (a disorderly transition delayed to 2031 and then compressed), and No Additional Action (no new climate policy; physical risks dominate). For banks, the exercise centred on credit risk in the lending book. The published sectoral output, the object we test, is Chart 4.4 of the results publication (p. 43): the projected change in the cumulative 30-year impairment rate (percentage points, relative to a counterfactual with no additional climate-related headwinds) for seven climate-vulnerable sectors, with the sectors' shares of participating banks' lending printed on the chart. The publication notes that projections for these transition-vulnerable sectors implied roughly a third of scenario provisions against 14% of exposures [1]; this sectoral concentration claim is central to transition-risk supervision.

Two design features matter for everything that follows. First, the CBES scenarios are built on NGFS pathways: the results publication states (p. 21) that the CBES takes the NGFS Net Zero 2050, Delayed Transition, and Current Policies scenarios as a starting point, while cautioning that the CBES scenarios are not identical to those produced by the NGFS [1,3]. Throughout this paper, CBES Late Action is treated as the NGFS Delayed Transition (disorderly) scenario as operationalised by the Bank, and our findings speak to NGFS sectoral orderings only through that operationalisation. Second, the exercise was exploratory: the Bank did not use CBES to set capital requirements [2]. Neither feature weakens the case for validation, since sectoral rankings from exploratory exercises still steer supervisory attention, but both features constrain what a backtest can claim.

### 3.2 A realised stress arrives: the 2021–2024 energy crisis

The scenario's core mechanism, a sudden, large, persistent repricing of fossil energy, materialised over 2021–2024, though it originated in war rather than carbon policy, and its wholesale phase preceded the CBES results. Wholesale gas and electricity prices spiked from August–September 2021, roughly eight months before the results were published in May 2022; in the DESNZ Quarterly Energy Prices data [12], average non-domestic gas prices first reached twice their 2019 average in 2022Q2 and peaked at 2.97 times that average in 2023Q1 (6.925 p/kWh against a 2019 mean of 2.333 p/kWh); electricity peaked at 2.28 times its 2019 average in 2023Q4 (27.898 p/kWh against 12.239 p/kWh). Retail non-domestic prices remained far above their pre-crisis baseline through 2024. We accordingly define the crisis window as 2021Q3–2024Q4 (14 quarters) and probe sensitivity to the window throughout, including a strictly post-publication window (2022Q3 onwards). The chronology strengthens the exercise: participants producing their projections in the first half of 2022 could partially observe the emerging shock, and the published ranking still failed to inform.

The analogy to a disorderly transition is precise for energy users: an unanticipated, roughly threefold input-price shock concentrated where energy intensity is highest, arriving faster than capital stocks can adjust. This is the defining stress of the Late Action narrative, and the NGFS itself acknowledged the resemblance in September 2022, noting that the crisis illustrated a disorderly-transition scenario but was more adverse and more immediate than any of the NGFS scenarios [33]. The analogy is inverted for energy producers: extraction revenues rise with prices, where a transition scenario would compress them via demand destruction and carbon pricing. Section 7 shows the results do not hinge on this asymmetry, but any reading of the backtest must take it into account.

### 3.3 The policy environment: CIGA, EBRS, EBDS

Three interventions saturate the outcome window. First, the Corporate Insolvency and Governance Act 2020 [16] restricted statutory demands and winding-up petitions from June 2020 to March 2022, mechanically suppressing insolvencies before and during the first three quarters of our window and releasing pent-up cases thereafter; it also shifted the procedural composition of insolvencies away from compulsory liquidations towards creditors' voluntary liquidations (CVLs). Second, the Energy Bill Relief Scheme (EBRS) discounted non-domestic gas and electricity prices for all eligible businesses from 1 October 2022 to 31 March 2023 [14]. Third, its successor, the Energy Bills Discount Scheme (EBDS), ran from 1 April 2023 to 31 March 2024 with a baseline discount and a substantially higher tier for Energy and Trade Intensive Industries (ETII) [15], an explicit sectoral targeting of energy-intensive firms. The fiscal response was thus not only large but also aimed at the top of the CBES vulnerability ranking. This is the sense in which the confounder is itself a finding: any backtest of a scenario that omits fiscal reaction will measure the scenario-to-outcome mapping inclusive of a policy response that systematically protects the scenario's most-flagged sectors.

## 4. Data

### 4.1 Sources and provenance

Table 1 summarises the five datasets. All except the Bank of England publication are Crown or ONS material licensed under the Open Government Licence v3; download scripts, URLs, retrieval dates, and SHA-256 checksums are in the repository manifest.

Table 1: Data provenance. All data retrieved 2026-07-15 (active-company denominator 2026-07-16) by `code/01_download.py`; checksums in `data/raw/MANIFEST.md`.

| Dataset | Source and licence | Coverage used | Role |
|---|---|---|---|
| Record-level company insolvencies | Insolvency Service, May 2026 release [13]; OGL v3 | 214,420 records (203,686 England & Wales; 10,734 Scotland), Jan 2016–May 2026, SIC 2007 to 5 digits | Outcome variable |
| CBES sectoral projections, Chart 4.4 | Bank of England CBES results, 24 May 2022 [1]; © Bank of England | 7 sectors $\times$ 3 scenarios (authors' digitisation; §4.3) | Prediction under test |
| Energy intensity by industry | ONS UK Environmental Accounts [34]; OGL v3 | 20 SIC sections, 2019 values (TJ per £ million GVA, reallocated to final consumer) | Exposure gradient |
| Non-domestic energy prices | DESNZ Quarterly Energy Prices, table 3.4.1 [12]; OGL v3 | 89 quarters, 2004Q1–2026Q1, gas and electricity p/kWh excl. CCL | Shock dating |
| Active companies by industry | ONS UK Business Counts via Nomis (NM_142_1) [37]; OGL v3 | Enterprises with legal status "Company", E&W, by SIC division, 2016–2024 | Rate denominator |

The analysis panel is England and Wales only (Scotland's 10,734 records are retained in the raw data but excluded to match the official E&W statistics; Northern Ireland is not covered by the record-level release). Records from the partial quarter 2026Q2 are dropped. The panel comprises 902 section–quarter cells: 41 quarters (2016Q1–2026Q1) $\times$ 22 SIC sections, containing 189,806 insolvencies under the official count definition (199,656 under the broad definition defined below). Industry is missing ("industry not captured", section V) for 2.0% of E&W records over the full panel and 1.2% within the analysis window; section V is excluded from all sectoral tables, as are sections O, T and U (public administration, households as employers, extraterritorial bodies), which are not meaningfully subject to corporate insolvency.

### 4.2 Count definitions and exact reconciliation to the official statistics

The Insolvency Service's guidance for the record-level data recommends excluding bulk cases, 'Administration to CVL' records (companies passing from administration into CVL, which would otherwise be counted twice), and Moratorium records when counting companies entering insolvency. Our official definition applies exactly this filter and is the headline throughout; the broad definition (all records) is retained as a robustness variant, because the choice is not innocuous: Administration-to-CVL cases were more numerous in the 2019 baseline year than in crisis-window years and are concentrated in larger-company sectors, so the broad definition mechanically strengthens the measured negative correlation (Section 6.7).

The official definition reconciles exactly with the published statistics: aggregating our record-level panel reproduces the Insolvency Service's published Table 1b total for 2023 (25,164 company insolvencies; quarterly 5,957 / 6,403 / 6,007 / 6,797) and the Table 1c count for Manufacturing in 2023 (1,993) to the last digit; an independent audit of this workspace verified the full section $\times$ year grid against the published tables with zero discrepancies. Every headline in this paper rests on counts identical to those the Insolvency Service itself publishes. Where aggregate totals are quoted for the analysed sectors, the count is over the 18 SIC sections meaningfully subject to corporate insolvency; the all-section E&W official total over the window is 79,650, the difference from the 78,588 analysed total being sections O, T and U (125 records) and section V, "industry not captured" (937 records).

### 4.3 Digitisation of the CBES sectoral projections (disclosure)

No machine-readable annex of the CBES sectoral results exists: the Bank published the sectoral projections only as a chart. The seven sector values used here were therefore digitised by the authors from Chart 4.4 (p. 43) of the results publication [1]: the page was rendered at high resolution, bar heights were measured by colour segmentation, and the pixel-to-value scale was calibrated by least squares on the axis gridlines (`code/02_clean.py`). Stated precision is $\pm 0.5$ pp; an independent re-digitisation with separate code and a different rendering scale agreed with the pipeline values to $\le 0.2$ pp, and a workspace audit caught and corrected an earlier calibration defect (a spurious top-edge gridline biasing the scale by $-2.1\%$) before the values reported here were fixed. All downstream use of these values is rank-based. The smallest adjacent gap in the Late Action ranking is 2.01 pp (between forestry and fishing and crop and animal production), so two sectors can swap ranks only if the sum of their errors exceeds 2.01 pp; with errors bounded by $\pm 1.0$ pp no rank can flip, and a Monte Carlo over 20,000 draws per error width returns $\rho = -0.321$ in every draw up to $\pm 1.0$ pp (at $\pm 2.0$ pp the only alternative that occurs is a stronger $-0.393$). The digitisation risk is therefore closed for the rank statistic. The values are re-plotted in this paper (Figure 2, visual abstract) rather than reproduced as a chart image, and are attributed as: "Source: Bank of England, Results of the 2021 Climate Biennial Exploratory Scenario (May 2022), Chart 4.4, © Bank of England; values digitised by the authors." We note that a formal request to the Bank for the underlying Chart 4.4 values is the appropriate primary route to the data and had not been made at the time of writing; a positive response would remove the digitisation apparatus, and a refusal would itself support the case in Section 7.4 for publishing backtestable outputs. Table 2 reports the digitised values in full, with the exposure shares printed on the chart.

Table 2: CBES Chart 4.4 sectoral projections as digitised (authors' digitisation, $\pm 0.5$ pp). Projected change in the cumulative 30-year impairment rate (percentage points) on participating banks' lending, by scenario; exposure share = sector share of participating banks' lending as printed on the chart. Source: Bank of England, Results of the 2021 CBES (May 2022), Chart 4.4, © Bank of England.

| CBES sector (SIC 2007 mapping) | Exposure share (%) | Early Action (pp) | Late Action (pp) | No Additional Action (pp) |
|---|---|---|---|---|
| Manufacturing, coke & petroleum (C19) | 0.43 | 29.9 | 29.0 | 12.0 |
| Gas, steam, electricity & AC supply (D35) | 2.25 | 20.4 | 18.5 | 7.1 |
| Petroleum & gas extraction, mining & quarrying (B05–09) | 1.94 | 39.4 | 45.4 | 19.5 |
| Manufacturing, other (C13–33 excl. 19) | 6.90 | 38.5 | 38.7 | 19.9 |
| Manufacturing, food (C10–12) | 1.25 | 13.8 | 14.0 | 12.3 |
| Crop & animal production (A01) | 1.12 | 8.4 | 10.2 | 9.5 |
| Forestry & fishing (A02–03) | 0.04 | 7.6 | 8.2 | 8.2 |

### 4.4 Energy intensity, prices, and the active-company denominator

Sectoral energy intensity is the ONS Environmental Accounts measure (terajoules of energy use, reallocated to final consumer, per £ million of gross value added) at SIC section level for 2019, the last pre-shock year [34]. Shock dating uses DESNZ Quarterly Energy Prices table 3.4.1, average prices of gas and electricity purchased by non-domestic consumers excluding the Climate Change Levy [12]. The denominator for insolvency rates is the ONS UK Business Counts measure of active enterprises with legal status "Company (including building society)", England and Wales, by SIC division, retrieved via the Nomis API [37]; the E&W company population grew from 1,824,805 in 2019 to 1,906,290 in 2024 ($+4.5\%$), with wide dispersion across sectors that Section 6.5 shows to matter.

## 5. Methods

### 5.1 The validation protocol

The protocol has five components, each reusable for a future scenario exercise. (i) A machine-readable rendering of the scenario's published sectoral output, with a stated precision and a rank-invariance argument (Section 4.3). (ii) An outcome variable reconciled exactly to official statistics under a stated count definition, with a dual definition carried throughout (Section 4.2). (iii) A grid of baseline counterfactuals against which "excess" is measured: level-type baselines (flat, seasonal, multi-year average) and, critically, sector-specific pre-trend baselines and rates per unit of exposure, because these are the counterfactuals most likely to overturn a level-based finding (Sections 5.2 and 6.4–6.5). (iv) An exact treatment of the small-sample evidence: exact permutation null, joint permutation across dependent variants, and a power calculation (Section 6.3). (v) A confounder decomposition that names each threat and probes it by windowing and margin, rather than netting it away (Section 5.5). The protocol's output is not a single correlation but a characterisation of the sign's identification across these dimensions.

### 5.2 Excess insolvencies and baselines

For sector $s$, the realised excess over the crisis window under a level baseline is

$$\mathrm{excess}_{s} = A_{s} - E_{s}, \qquad E_{s} = 14 \times b_{s}, \qquad (1)$$

where $A_{s}$ is the actual insolvency count over 2021Q3–2024Q4 (14 quarters) and $b_{s}$ is the sector's mean quarterly count in 2019, the last full pre-pandemic year. Percentage excess is $\mathrm{excess}_{s} / E_{s}$. The flat-2019 baseline is the headline; 2019 is the highest pre-pandemic year, so a flat-2019 baseline yields a smaller excess than any backward average, but it is not conservative against a trend counterfactual (official counts were rising steeply pre-COVID). We therefore report four level baselines (flat 2019, quarter-of-year-matched 2019, the 2017–19 average, and a linear trend fitted to 2016Q1–2019Q4 and extrapolated over the window) and, as the decisive test, the sector-specific analogues of the trend baseline. A trend baseline replaces $E_{s}$ with a sector-specific linear or Poisson log-linear extrapolation of the sector's 2016Q1–2019Q4 quarterly counts. Rate-based excess replaces $E_{s}$ with the 2019 insolvency rate per active company multiplied by the sector's active-company count in each window quarter, so that a sector's growth in its company population does not enter measured distress.

### 5.3 The backtest statistic and its scope

The backtest asks whether the CBES sectoral ordering was ordinally informative: we compute the Spearman rank correlation $\rho$ between the digitised scenario values (pp) and realised percentage excess insolvencies across the seven sectors, for each scenario, count definition, baseline, and window. Rank correlation is appropriate for three reasons: the units of prediction (30-year bank-book impairment points) and outcome (3.5-year insolvency excess) are incommensurable, so only ordinal agreement is testable; ranks are invariant to the $\pm 0.5$ pp digitisation error (Section 4.3); and sectoral rankings are the operational form in which such projections are consumed. We frame the test as a hypothetical-use exercise: we do not document that supervisors consume CBES-style sectoral rankings as near-term watchlists, so we ask the conditional question of whether such a use, were it made, would have been informative.

With $n = 7$, statistical power is intrinsically limited, and we treat the small sample exactly rather than by asymptotic approximation. All $p$-values for $\rho$ are exact permutation values over the $7! = 5040$ orderings; the minimum attainable two-sided value, at $\rho = 1$, is $2/5040 \approx 0.0004$. No correlation in this paper is statistically significant at conventional levels, and none is claimed to be. The finding we defend is the absence of positive ordinal information and its bound across baselines, not the significance of any estimate. We report, in Section 6.3, the exact null probability of the headline, an exact joint permutation across the dependent variants, and a power calculation against an informative ranking; these define what the design can establish. The realised inversion is, as a description of the 2021–2024 episode, an exact historical fact (the panel is a census of E&W company insolvencies, not a sample); the $p$-values speak only to the generalisation of that fact to future episodes.

### 5.4 The energy-intensity gradient and difference-in-differences

Because the CBES publishes only seven sectors, we complement the backtest with an economy-wide exposure gradient: the Spearman correlation between 2019 energy intensity and percentage excess insolvencies across the 18 SIC sections with meaningful insolvency counts, and the OLS regression of percentage excess on $\log_{10}(\mathrm{intensity})$,

$$\mathrm{excess}_{s} / E_{s} = \beta_{0} + \beta_{1} \log_{10}(\mathrm{intensity}_{s}) + \varepsilon_{s}, \qquad (2)$$

where $\mathrm{excess}_{s} / E_{s}$ is the percentage excess of Section 5.2 and $\mathrm{intensity}_{s}$ is the section's 2019 energy intensity. As a panel counterpart we estimate the difference-in-differences specification on $\log(1 + \text{quarterly insolvencies})$ over 2019Q1–2024Q4,

$$\log(1 + Y_{st}) = \alpha_{s} + \gamma_{t} + \delta \, (\mathrm{high}_{s} \times \mathrm{post}_{t}) + \varepsilon_{st}, \qquad (3)$$

where $Y_{st}$ is the quarterly insolvency count of section $s$ in quarter $t$, $\mathrm{high}_{s}$ equals 1 for the six highest-intensity sections (A, B, C, D, E, H) and 0 for the six lowest (J, K, L, M, N, P), $\mathrm{post}_{t}$ equals 1 from 2021Q3 onwards, and $\alpha_{s}$ and $\gamma_{t}$ are section and quarter fixed effects; standard errors are clustered by section. With only 12 clusters, cluster-robust inference is fragile [35]; the estimates are reported as indicative and are in any case statistically insignificant. As a powered complement, we run a Poisson difference-in-differences of window counts against baseline-implied expectations, flagged (the seven CBES sectors, which are exactly SIC sections A, B, C and D) against the rest of the economy, at SIC-division granularity with division-clustered inference, and its hardenings (negative binomial, rate offset, division-specific trends).

### 5.5 Confounder handling

The design is explicitly descriptive: the window is saturated with policy interventions (Section 3.3), so no causal effect of energy prices on insolvencies is identified, and none is claimed. Confounders are handled by windowing, rebasing, and decomposition rather than netted away: (i) CIGA-era distortions are addressed by re-running the backtest on 2022Q2–2024Q4 (post-restrictions) and 2022Q3–2024Q4 (post-publication); (ii) the CIGA-induced shift in procedural composition is probed by recomputing the backtest on CVL-only, compulsory-only, and administration-only counts; (iii) count-definition sensitivity is addressed by dual-reporting official and broad definitions everywhere; (iv) sector-specific pre-trends and company-population growth are addressed by the trend and rate baselines of Section 5.2, which turn out to be the binding threats; and (v) the fiscal response cannot be netted out (EBRS/EBDS support was universal and its ETII targeting binds on the exposure gradient) and is instead treated as a structural feature of the object under test (Section 7.2).

## 6. Results

### 6.1 The aggregate excess and its timing

Figure 1 shows the quarterly insolvency index (2019 average = 100) for the seven CBES climate-vulnerable sectors in aggregate and for the rest of the economy, above the non-domestic energy price series. Three features organise everything that follows. First, the CIGA trough: insolvencies fell by roughly half during 2020–21 while winding-up restrictions were in force. Second, the crisis-era surge: from late 2021, insolvencies climbed steeply and remained elevated through 2024. Third, throughout the crisis window the index for the rest of the economy rises above that for the climate-vulnerable aggregate: the opposite ordering to the CBES sectoral stress ranking. Note also that over 2016–2019 the rest-of-economy line was already climbing while the climate-vulnerable aggregate was roughly flat, which is the visual signature of the pre-trend threat that Section 6.4 makes decisive.

![](figures/Figure_1_timeline.png)

Figure 1: Company insolvencies in England & Wales (official Insolvency Service count definition), quarterly index (2019 average = 100), 2016Q1–2025Q4: the seven CBES climate-vulnerable sectors (Chart 4.4 aggregate) versus the rest of the economy (top panel); DESNZ average non-domestic gas and electricity prices in pence per kWh excluding CCL (bottom panel). Grey shading marks the energy-crisis analysis window 2021Q3–2024Q4. Throughout the crisis the rest of the economy rises above the climate-vulnerable aggregate, the opposite ordering to the CBES sectoral stress ranking; over 2016–2019 the rest-of-economy line was already rising while the aggregate was flat. CIGA insolvency restrictions (June 2020–March 2022) explain the 2020–21 trough. (`figures/Figure_1_timeline.png`)

Over 2021Q3–2024Q4, the 18 analysed SIC sections in England and Wales recorded 78,588 company insolvencies (official definition) against an expectation of 58,894 under the flat 2019 baseline: 19,694 excess insolvencies, $+33.4\%$. The magnitude is baseline-sensitive in an instructive way (Table A1): a seasonal-matched 2019 baseline gives $+33.8\%$; a 2017–19 average baseline gives $+44.8\%$ (official counts were rising steeply pre-COVID, so averaging over earlier years lowers the expectation); and a linear 2016–19 pre-trend extrapolated over the window gives $+12.7\%$; the headline roughly halves under a trend counterfactual because part of the surge continues a pre-existing upward trend. The headline must therefore be read as relative to a flat baseline at the highest pre-pandemic year; under every variant, however, the excess is positive and economically large.

Its sectoral incidence is the paper's central fact. The largest percentage excesses (official definition) are in Education ($+83.9\%$), Other services ($+56.5\%$), Agriculture, forestry and fishing ($+53.6\%$), Transport and storage ($+50.2\%$), Information and communication ($+48.6\%$), and Real estate ($+42.2\%$); the smallest are Water and waste ($-8.4\%$), Electricity and gas supply ($+10.2\%$), Manufacturing ($+20.1\%$), Administrative services ($+22.5\%$), and Construction ($+25.8\%$) (Table A2). The realised excess concentrated in low-energy-intensity, consumer-facing services rather than in energy-intensive industry, although under the official definition mining and quarrying ($+36.3\%$) sits slightly above the all-section aggregate.

### 6.2 The backtest within level baselines: no positive information

Table 3 reports realised excess insolvencies for the seven CBES sectors against the Late Action projections; Figure 2 plots them. The two most stressed sectors in the realisation, food manufacturing ($+92.6\%$) and crop and animal production ($+61.7\%$), are two of the three sectors the disorderly scenario ranked least stressed (14.0 pp and 10.2 pp; only forestry and fishing, at 8.2 pp, ranked lower, at $+33.3\%$). Of the two sectors the scenario ranked most stressed, other manufacturing (38.7 pp) came in at $+13.9\%$, far below the rest-of-economy benchmark of $+34.8\%$, while oil and gas extraction and mining (45.4 pp) came in at $+36.3\%$, marginally above the benchmark under the official definition (and below it, $+21.9\%$ against $+32.7\%$, under the broad definition). Gas, steam and electricity supply, projected at 18.5 pp, recorded the smallest realised excess of the seven ($+10.2\%$). The one sector where prediction and realisation broadly agree in rank, coke and petroleum manufacturing, has trivially small counts (4 insolvencies against 3.5 expected) and carries no weight.

Table 3: Realised excess company insolvencies by CBES sector, 2021Q3–2024Q4 versus 2019 baseline (E&W). Late Action projections from Table 2 (authors' digitisation of Chart 4.4, © Bank of England). Expected $= 14 \times$ mean 2019 quarterly count. Official definition = Insolvency Service recommended count filter; broad = all records.

| CBES sector | Late Action (pp) | Expected | Actual | % excess (official) | % excess (broad) |
|---|---|---|---|---|---|
| Petroleum & gas extraction, mining | 45.4 | 91 | 124 | +36.3% | +21.9% |
| Manufacturing (other) | 38.7 | 4,781 | 5,445 | +13.9% | +9.0% |
| Manufacturing (coke & petroleum) | 29.0 | 3.5 | 4 | +14.3% (tiny cells) | +42.9% |
| Gas, steam, electricity & AC supply | 18.5 | 245 | 270 | +10.2% | +15.1% |
| Manufacturing (food) | 14.0 | 406 | 782 | +92.6% | +82.3% |
| Crop & animal production | 10.2 | 133 | 215 | +61.7% | +63.2% |
| Forestry & fishing | 8.2 | 52.5 | 70 | +33.3% | +33.3% |
| Rest of economy | n/a | 53,182 | 71,678 | +34.8% | +32.7% |

![](figures/Figure_2_backtest_scatter.png)

Figure 2: Realised excess company insolvencies (E&W, official definition, 2021Q3–2024Q4 vs 2019 baseline, %) against the CBES Late Action projected change in the cumulative 30-year bank impairment rate (pp; authors' digitisation of Chart 4.4, p. 43, © Bank of England), seven sectors. Spearman $\rho = -0.32$ ($n = 7$, exact $p = 0.48$; exact null $P(\rho \le -0.321) = 0.25$). Two of the three lowest-projected-stress sectors, food manufacturing and crop and animal production, carry the largest realised excess, while the highest-projected sectors land near (oil and gas extraction/mining, $+36\%$) or far below (other manufacturing, $+14\%$) the rest-of-economy benchmark of $+35\%$ (dashed line). The negative sign holds against pre-pandemic levels only: under sector-specific pre-trend counterfactuals it reverses to $+0.14$ (Figure 4) and on rates per active company it is $+0.04$. (`figures/Figure_2_backtest_scatter.png`)

Table 4 assembles the correlation evidence within the class of baselines defined against pre-pandemic levels. The headline Spearman correlation between the Late Action ranking and realised excess (official definition, full window) is $\rho = -0.321$ (exact $p = 0.482$; Pearson $r = -0.438$, $p = 0.326$). Restricting to 2022Q2–2024Q4, the window free of CIGA winding-up restrictions, gives $\rho = -0.500$ ($p = 0.253$); the strictly post-publication window 2022Q3–2024Q4 also gives $-0.500$. Under the broad count definition the full-window figure is $-0.536$ ($p = 0.215$), and broad combined with the post-CIGA window is $-0.643$ ($p = 0.119$); these are two changes, not one, and the definition alone moves $-0.321$ to $-0.536$ while the window alone moves it to $-0.500$. Composition variants are informative and qualify the credit relevance of the exercise: the CVL-only correlation is $-0.200$ ($n = 6$; coke and petroleum drops out for lack of a 2019 CVL baseline); the administration-only correlation, the margin on which secured bank creditors actually appear, is $-0.314$ ($n = 6$, $p = 0.544$); and the compulsory-liquidation-only correlation over the 2023Q1–2024Q4 recovery of that procedure, the margin closest to creditor-initiated default, is $-0.036$, essentially zero in either direction. Within level baselines, every Late Action variant is negative, and none is significant.

Table 4: Backtest rank correlations, CBES Late Action projections vs realised excess insolvencies within level baselines ($n = 7$ CBES sectors except where noted). Spearman $\rho$ with exact two-sided $p$-values. No estimate is statistically significant at conventional levels. Full scenario grid including Early Action and No Additional Action in Table A3.

| Variant | $\rho$ | $p$ |
|---|---|---|
| Official definition, 2021Q3–2024Q4 [headline] | −0.321 | 0.482 |
| Official, 2022Q2–2024Q4 (post-CIGA) | −0.500 | 0.253 |
| Official, 2022Q3–2024Q4 (post-publication) | −0.500 | 0.253 |
| Broad definition, 2021Q3–2024Q4 | −0.536 | 0.215 |
| Broad, 2022Q2–2024Q4 | −0.643 | 0.119 |
| Official, CVL-only ($n = 6$) | −0.200 | 0.704 |
| Official, administration-only ($n = 6$) | −0.314 | 0.544 |
| Official, compulsory-only, 2023Q1–2024Q4 | −0.036 | 0.939 |

The scope of the negative statement must be stated precisely, because a wider version is false. Early Action ranks the seven sectors identically to Late Action, so its correlations coincide throughout. No Additional Action, however, is positive in three official variants ($+0.214$ headline, $+0.179$ post-CIGA, $+0.357$ compulsory-only; Table A3), so a claim that no computed variant is positive is contradicted by the paper's own scenario grid. The correct statement is that no Late Action (or rank-identical Early Action) variant within level baselines is positive.

### 6.3 What the $n = 7$ evidence is worth

The negative estimates must be weighed against what a seven-sector ordinal test can establish, computed exactly rather than asserted. Under the null of an uninformative ranking, the exact permutation distribution gives $P(\rho \le -0.321) = 0.249$: the headline arises by chance roughly one time in four. $P(\rho \le -0.5) = 0.133$ and $P(\rho \le -0.643) = 0.055$. The several Late Action variants are not several independent pieces of evidence: they re-use the same seven sectors with overlapping windows and definitions. An exact joint permutation, permuting the sector labels once and jointly across the six Late Action outcome vectors so as to preserve their dependence, gives $P(\text{all six } \rho < 0) = 0.157$ and $P(\text{mean } \rho \le \text{observed } -0.373) = 0.153$; the strongest available formulation, that every Late Action variant is negative, therefore carries an exact $p$ of about 0.16.

The design is not, however, vacuous as a directional test. Simulating a truly informative ranking (Gaussian copula, 200,000 draws), the probability of a positive sample correlation is 0.963 if the true rank correlation is 0.7, 0.876 at 0.5, 0.740 at 0.3, and 0.998 at 0.9. Observing uniformly negative estimates is thus informative against a strongly informative ranking, while being entirely consistent with an uninformative one. The epistemically correct statement is: no detectable positive ordinal information; a strongly informative ranking is rejected; noise is not.

### 6.4 The decisive test: sector-specific pre-trends reverse the sign

The negative sign holds only within the class of baselines defined against pre-pandemic levels, and it does not survive the baseline family the level class omits. Table 5 and Figure 4 report the sector-level analogues of the four baselines of Section 5.2. The level-type baselines are uniformly negative ($\rho \in [-0.714, -0.179]$, negative in 4 of 4): flat 2019 gives $-0.321$, seasonal-matched $-0.179$, 2018–19 average $-0.536$, and 2017–19 average $-0.714$. The trend-type baselines are not: a linear 2016–19 pre-trend with the degenerate sector dropped gives $-0.371$ ($n = 6$), but the same linear trend with the degenerate sector scored as maximal excess, and a Poisson log-linear trend, both give $+0.143$ ($p = 0.76$). The trend family is positive in 2 of 3 specifications.

Table 5: Sector-specific baseline family and the bound on the sign. Spearman $\rho$ between the CBES Late Action ranking and realised sectoral excess (official definition, 2021Q3–2024Q4) under seven baseline counterfactuals. Trends fitted on 2016Q1–2019Q4 quarterly official counts and extrapolated across the window. Source: `data/processed/redteam_baseline_family_rho.csv`.

| Sector-level baseline | Family | $n$ | $\rho$ |
|---|---|---|---|
| 2019 seasonal-matched | level | 7 | −0.179 |
| Flat 2019 (headline) | level | 7 | −0.321 |
| 2018–19 average | level | 7 | −0.536 |
| 2017–19 average | level | 7 | −0.714 |
| Linear trend 2016–19, degenerate sector dropped | trend | 6 | −0.371 |
| Linear trend 2016–19, degenerate scored as maximal excess | trend | 7 | +0.143 |
| Poisson log-linear trend 2016–19 | trend | 7 | +0.143 |

![](figures/Figure_4_baseline_family_rho.png)

Figure 4: The bound on the claim. Spearman $\rho$ between the CBES Late Action sectoral ranking and realised excess company insolvency (E&W, official definition, 2021Q3–2024Q4), under seven baseline counterfactuals. Level-type baselines, which measure excess against pre-pandemic levels, give $\rho \in [-0.71, -0.18]$, negative in 4 of 4. Sector-specific pre-trend counterfactuals fitted on 2016Q1–2019Q4 give $\rho \in [-0.37, +0.14]$, positive in 2 of 3. The sign of the backtest is not identified across baseline families; no variant is significant at $n = 7$ (exact null $P(\rho \le -0.32) = 0.25$). The degenerate specification is extraction and mining, whose steep pre-2019 downtrend (54 to 26 insolvencies a year) drives a linear trend to a negative expected count. (`figures/Figure_4_baseline_family_rho.png`)

The mechanism is traceable and is not a numerical artefact. Extraction and mining was on a steep pre-2019 downtrend, its annual official insolvencies falling 54, 29, 29, 26 over 2016–19 as the 2015–16 oil-price collapse unwound. A trend counterfactual therefore expects very few: the Poisson-trend expected count is 36.2 against a realised 124, a $+243\%$ excess, at the top of the CBES ranking, exactly where the scenario would place it. Under a linear trend the expected count goes negative ($-21.9$), which is why that specification is degenerate and must be reported both ways. Utilities (D35) was trending up pre-2019, its annual insolvencies rising 47, 45, 62, 70 during the small-supplier failure wave, so a trend counterfactual expects 468.4 against a realised 270, a $-42\%$ shortfall, at a mid-high projected rank. Neither extrapolation is credible as truth: four years of fitted trend pushed five years out, on counts of 6 to 70 a year. The point is precisely that $+0.14$ is as uninformative as $-0.32$ ($p = 0.76$): the sign of this backtest is not identified across baseline families.

### 6.5 Insolvency rates per active company

A second counterfactual points the same way. Excess counts conflate growth in a sector's company population with distress. Rebasing on rates (expected = the 2019 rate per active company multiplied by active companies in each window quarter) gives $\rho = +0.036$ ($p = 0.94$) between the Late Action ranking and rate-based excess (Table 6): the negative sign disappears entirely. The reason is visible in the table: the three sectors whose count excess drove the negative correlation, food manufacturing, crop and animal production, and forestry and fishing, had the fastest-growing company populations ($+21.4\%$, $+11.4\%$, $+28.3\%$ over 2019–2024), while other manufacturing, the large-exposure sector that undershot its high projected rank, was the only flagged sector whose population shrank ($-3.9\%$). Section-level population growth confirms the mechanism: Education $+15.2\%$, Human health $+31.1\%$, Accommodation and food $+29.3\%$, Other services $+28.7\%$ and Real estate $+28.7\%$, the sectors carrying the largest count-based excess, against Information and communication $-17.2\%$ and Professional services $-10.4\%$. The count-based excess loads on sector population dynamics that have nothing to do with the energy shock; this is the same defect as Section 6.4 seen from another angle.

Table 6: Insolvency rates per active company by CBES sector. Company population 2019 to 2024, count-based excess, and rate-based excess (expected = 2019 rate per active company $\times$ active companies per window quarter). Source: `data/processed/redteam_rates_cbes.csv`.

| CBES sector | Company population 2019 to 2024 | Count excess | Rate excess |
|---|---|---|---|
| Manufacturing (food) | +21.4% | +92.6% | +59.5% |
| Crop & animal production | +11.4% | +61.7% | +48.1% |
| Petroleum & gas extraction, mining | +0.6% | +36.3% | +33.3% |
| Forestry & fishing | +28.3% | +33.3% | +9.3% |
| Manufacturing (other) | −3.9% | +13.9% | +15.3% |
| Manufacturing (coke & petroleum) | 0.0% | +14.3% | +11.1% |
| Gas, steam, electricity & AC supply | +7.7% | +10.2% | +2.0% |
| Rest of economy | +4.8% | +34.8% | +29.1% |

The energy-intensity gradient of Section 6.8, by contrast, survives the rate rebasing ($\rho = -0.222$ on rates against $-0.189$ on counts across 18 sections), so the denominator problem is specific to the seven-sector backtest rather than general to the exposure gradient.

### 6.6 The powered flagged-versus-rest test

The seven CBES sectors are exactly SIC sections A, B, C and D (crop A01 and forestry/fishing A02–03 make up A; extraction B05–09 is B; food C10–12, coke and petroleum C19, and other C13–33 make up C; utilities D35 is D). Comparing the flagged group against the rest of the economy uses thousands of insolvencies rather than seven ranks, and it tests exactly the binary claim supervision acts on, that these sectors are the vulnerable ones. Descriptively, the flagged group ran $+21.0\%$ excess against $+34.8\%$ for the rest of the economy (Table 7), a ratio of proportional rises of 0.898: the flagged group's rise was 10.2% lower. But the test does not reach significance. A Poisson difference-in-differences at SIC-division granularity with 84 division clusters gives a flagged-times-post coefficient of $-0.1063$ (SE 0.0560, $p = 0.058$; 95% CI $[-0.216, +0.003]$, which contains zero). Every hardening shrinks the estimate and raises the $p$-value above 0.38: a negative binomial gives $-0.0331$ ($p = 0.568$), a Poisson with a log-active-companies offset gives $-0.0430$ ($p = 0.444$), and Poisson with division-specific log-linear trends gives $-0.0568$ ($p = 0.382$). The pre-trend and rate threats that bound the rank statistic bound this test too. It is reported as what it is, a directionally consistent but statistically insignificant contrast, not promoted because it points the way the rank statistic does.

Table 7: The flagged-versus-rest contrast and its inference. Flagged = the seven CBES sectors (SIC sections A, B, C, D); rest = all other analysed sections. Source: `data/processed/redteam_flagged_vs_rest.csv`.

| Quantity | Value |
|---|---|
| Flagged expected / actual | 5,712 / 6,910 (+21.0%) |
| Rest expected / actual | 53,182 / 71,678 (+34.8%) |
| Ratio of proportional rises | 0.898 |
| Poisson DiD, flagged $\times$ post (84 clusters) | −0.1063 (SE 0.0560, $p = 0.058$) |
| … negative binomial | −0.0331 ($p = 0.568$) |
| … rate offset (log active companies) | −0.0430 ($p = 0.444$) |
| … division-specific log-linear trends | −0.0568 ($p = 0.382$) |

### 6.7 Robustness of the negative sign within level baselines

Within the level-baseline class, the negative sign is stable to several perturbations, none of which resurrects positive information. First, sector mapping. Recomputing the backtest under every combination of the defensible boundary choices (food in {C10–12, C10–11, C10}; extraction in {B05–09, B05–08, B06+B09}; other manufacturing in {C13–33 excl. 19, C13–32 excl. 19}; crop in {A01, A01 excl. 01.6/01.7}), a grid of 36 mappings, gives $\rho \in [-0.429, -0.072]$ under the official definition and headline window, positive in 0 of 36; $[-0.536, -0.286]$ post-CIGA, 0 of 36; and $[-0.679, +0.036]$ under the broad definition, positive in 2 of 36 at the least defensible corner. The single most influential choice is the extraction boundary: narrowing "mining and quarrying" to oil and gas only (B06+B09) raises that sector's realised excess and moves the headline $\rho$ from $-0.321$ to $-0.143$. The chart label says "mining and quarrying", so B05–09 is the correct base mapping, but the sensitivity is real and is reported.

Second, exposure weighting. Because the negative correlation is driven by sectors that are 1.1–1.3% of participating banks' loan books, we report a weighted rank statistic (weights = CBES exposure shares). Weighting does not overturn the sign; it slightly strengthens the headline (official headline $-0.321$ to $-0.362$; broad headline $-0.536$ to $-0.705$), because the large-exposure sector (other manufacturing, 6.90%) undershot its high projected rank. Under the post-CIGA window the weighted figure is $-0.365$ against an unweighted $-0.500$.

Third, leave-one-out, reported in both directions. Dropping oil and gas extraction and mining, the sector whose realised shock runs opposite to a transition shock, strengthens the correlation to $-0.600$; dropping the degenerate 4-insolvency coke and petroleum cell weakens it to $-0.257$; dropping either of the two sectors with the largest realised excess (food, crop) roughly halves it to $-0.143$ (Table A8). No single sector drives the result, and no deletion produces a positive ordering.

Fourth, window. Across three starts (2021Q3, 2022Q2, 2022Q3) and three ends (2023Q4, 2024Q4, 2025Q4), the correlation is negative in 0 of 9 cells, ranging from $-0.214$ to $-0.577$ (Table A7). Within the level-baseline class the sign is stable to the window dimension.

Fifth, count definition and composition. The broad definition strengthens the correlation from $-0.32$ to $-0.54$ because Administration-to-CVL cases, concentrated in larger-company sectors including manufacturing, were more numerous in the 2019 baseline than in the window; one supporting detail flips with the definition (oil and gas extraction/mining lands marginally above the benchmark under the official definition and below it under the broad one). We headline the official definition because it reconciles exactly with the published statistics. The negative correlation is CVL-led: on the compulsory margin it is essentially zero, and on the administration margin it is $-0.314$; in no case does the composition detail produce a positive ordering.

### 6.8 The energy-intensity gradient

If the energy crisis had stressed firms along the exposure gradient the scenarios encode, excess insolvencies should rise with energy intensity. They do not. Across 18 SIC sections, the Spearman correlation between 2019 energy intensity and percentage excess (official definition) is $-0.189$ ($p = 0.453$; $-0.166$ post-CIGA; $-0.255$ under the broad definition), and the OLS slope is $-6.4$ percentage points of excess per tenfold increase in energy intensity (Figure 3). The difference-in-differences panel estimate points the same way: the high-intensity tercile's insolvencies rose by 0.093 log points less than the low-intensity tercile's after 2021Q3 (SE 0.077, $p = 0.231$; broad definition $-0.115$, SE 0.075, $p = 0.123$; $n = 288$; Table A4). Unlike the seven-sector backtest, this gradient survives the rate rebasing ($\rho = -0.222$ on rates per active company), so the finding that the toll did not follow the energy-intensity gradient is more robust than the seven-sector correlation.

![](figures/Figure_3_intensity_gradient.png)

Figure 3: Realised excess company insolvencies by SIC section (letters, E&W, official definition, 2021Q3–2024Q4 vs 2019, %) against ONS 2019 energy intensity (TJ per £ million GVA, reallocated to final consumer, log scale), 18 sections. Spearman $\rho = -0.19$ ($p = 0.45$); OLS slope $-6.4$ pp per tenfold intensity increase. Excess insolvencies in the energy crisis did not follow the energy-intensity gradient; if anything the relationship ran the other way, consistent with targeted non-domestic energy-bill support and a services-led post-moratorium rebound. This gradient survives the rate rebasing ($\rho = -0.222$ on rates per active company). (`figures/Figure_3_intensity_gradient.png`)

## 7. Discussion

### 7.1 The negative result, stated precisely

The strongest claim the data support is bounded, and stating it precisely is the point of the protocol. The CBES Late Action sectoral ranking, the NGFS Delayed Transition scenario as operationalised by the Bank, carried no detectable positive information about which UK sectors would suffer near-term insolvency stress in the first realised energy shock. Measured against pre-pandemic levels, every estimate is negative ($\rho = -0.321$ headline; $-0.04$ to $-0.71$ across four level baselines, nine windows, 36 sector mappings, seven leave-one-out deletions and four procedure margins) and none is significant (exact null $P(\rho \le -0.321) = 0.249$; joint $p \approx 0.157$ across variants). The design can reject a strongly informative ranking (power 0.963 at true rank correlation 0.7) but cannot distinguish an uninformative ranking from an anti-informative one. The negative sign is not robust: it reverses to $+0.14$ under sector-specific pre-trend counterfactuals and to $+0.04$ on insolvency rates per active company, and the aggregate flagged-versus-rest contrast ($+21\%$ against $+34.8\%$) points the same way but is not significant ($p = 0.058$ at best; $p > 0.38$ once overdispersion, rates, or sector trends are allowed for).

We resist two over-readings at once. The over-reading from the critique side is that the CBES got it wrong: it did not forecast insolvencies, its 30-year impairment projections remain untested on their own terms, and a war-driven gas shock under large-scale fiscal support is not the Late Action scenario. The over-reading from the defence side is that the episode is therefore uninformative: if such rankings were consumed as near-term sectoral vulnerability signals, then on their first encounter with a realised energy stress they carried no positive information, and on the compulsory margin closest to what CBES actually projects they were uninformative in either direction. A validation exercise does not need the realisation to match the scenario exactly; it needs to establish whether the exercise's outputs were informative about the realisation that occurred, conditional on it. Conditional on the 2021–2024 shock, they were not positively so.

### 7.2 Endogenous policy as a structural blind spot

The most durable finding is not the correlation but the reason the realised outcome cannot order along the scenario's exposure gradient, and it generalises beyond this episode. Climate transition scenarios, including the NGFS pathways, specify government policy as an exogenous driver (carbon prices, regulation) and omit the reactive fiscal function: what governments do when energy prices actually spike. The 2021–2024 episode reveals that reaction function to be fast, large, and targeted precisely at the sectors transition scenarios flag as vulnerable. EBRS discounted every non-domestic energy bill in the country for the peak two quarters of the shock; EBDS then targeted a higher discount tier at Energy and Trade Intensive Industries for a further year [14,15]. The realised scenario-to-outcome mapping therefore includes a policy shield that the scenario excludes, and if that reaction function is stable, scenario-implied sectoral credit rankings will systematically overstate relative stress in politically salient, energy-intensive sectors and understate it elsewhere. The COVID literature documents exactly this pattern for a different shock: government support severed the link between shock exposure and firm failure [32]. Moll et al. [31] draw a related lesson from the German gas debate, where substitution margins made worst-case engineering scenarios poor forecasts; our result adds the fiscal margin: governments also substitute, absorbing private-sector stress onto the public balance sheet.

This is a structural property of the object being validated, not a nuisance of the sample, because a realised outcome can only ever test the net-of-policy version of a ranking. Whether the CBES ordering was correct gross of policy is unidentified here, and we do not claim it was wrong on those terms. The implication for scenario-based supervision is that either scenarios begin to model the reactive fiscal function, with all the political-economy modelling that entails, or their sectoral outputs must be labelled explicitly as gross-of-policy exposure orderings that may not order net-of-policy outcomes, and should not be recruited as near-term watchlists without that caveat. One internal tension bounds the strength of the fiscal-shield claim, and we state it: food manufacturing is itself energy-intensive and ETII-eligible, yet has the largest realised excess; universal EBRS did not begin until October 2022, and the ETII tier only from April 2023. The shield explains why heavy industry did not fail; it does not by itself explain why food and agriculture did, which is why Section 7.3 keeps the other mechanisms live.

### 7.3 Why the sign is not identified: four mechanisms

Four mechanisms plausibly generated the negative level-based correlation, and the protocol's diagnostics bear on each. The first is the endogenous fiscal response of Section 7.2, live but not solely responsible. The second is the horizon and unit mismatch: CBES projects impairments on large banks' books over 30 years, while the insolvency register is dominated by small companies over 3.5 years; oil and gas extraction and mining is 1.94% of participating banks' lending, and bank exposure in the flagged sectors is skewed towards large corporates with the balance-sheet depth to absorb input-cost shocks, so ordinal disagreement between the two objects is possible without either being wrong. The exposure-weighted statistic (Section 6.7) does not overturn the sign, so this mechanism does not by itself account for the pattern, but the compulsory margin being uninformative (Section 6.2) is consistent with it. The third is the producer/user asymmetry: the 2021–2024 shock raised extraction revenues while a transition scenario would compress them, so extraction's realisation should not be scored against the scenario; the leave-one-out shows the correlation does not hinge on extraction (dropping it strengthens the correlation to $-0.600$), so this asymmetry does not drive the result. The fourth is procedural composition under CIGA: the post-moratorium wave was CVL-led and concentrated in consumer-facing services, and the correlation is strongest on that margin, so part of the realised excess is a delayed clearing of pandemic-era distress in services rather than an energy-price effect.

Crucially, the sector-pre-trend and rate counterfactuals (Sections 6.4–6.5) show that these mechanisms are not merely candidate stories but the reason the sign is not identified: once sectors are allowed their own pre-2019 trajectories, or measured as rates per active company, the count-based negative correlation dissolves. We cannot cleanly apportion the result across the four channels with seven sectors and one episode, and we do not attempt to. The constructive point is that all four channels are generic. Any future backtest of any climate stress exercise will face endogenous policy, horizon mismatch, shock-analogy asymmetries, and procedural composition, and a validation protocol that makes them explicit, as ours does, is the precondition for the accumulation of episodes to become informative.

### 7.4 The validation protocol and implications for scenario-based supervision

The protocol is the paper's reusable contribution, and the episode calibrates three design implications. First, publish backtestable outputs. The CBES sectoral projections exist only as a chart, which this paper had to digitise; machine-readable sectoral outputs with defined SIC mappings, at annual or five-year horizons rather than a single 30-year cumulative number, are the minimum infrastructure of validability. The NGFS's May 2025 move to short-term (five-year) scenarios [27] is the right development on the horizon dimension, and we would argue the short-term scenarios should ship with a stated validation plan naming the realised variables (insolvency rates by sector, arrears, impairment charges by industry) against which the vintage will be scored, and the horizon over which; the protocol here is directly applicable. Second, treat ordinal informativeness as a design requirement. Exercises should state explicitly which realised variables their rankings are meant to order (bank impairments, firm defaults, insolvencies), over what horizon, and gross or net of anticipated policy response. Had the CBES stated that its ranking orders 30-year bank-book impairments gross of fiscal reaction, and is not intended to order near-term firm-population insolvency, our result would confirm rather than contradict it, and its recruitment as a near-term watchlist should then be retired. Third, embed the fiscal reaction function: a repeat exercise could include a policy-shielded scenario variant in which observed EBRS/EBDS-style support rules attach to the price path, letting the exercise reveal how much of the flagged sectoral stress survives realistic policy reaction. The episode provides the calibration target.

### 7.5 The aggregate lesson

The aggregate stress was real and large: 19,694 excess insolvencies over the analysed sectors is a material credit event, and an exercise concerned only with system-level loss magnitudes would not be contradicted by the episode. The failure of information is specifically allocative, concerning which sectors were stressed, and that is the margin on which climate stress tests claim distinctive value over conventional macro scenarios. A conventional recession scenario would also have missed the episode's sectoral pattern, but it would not have claimed to predict it.

## 8. Limitations

The first limitation is the small number of sectors. The Bank published sectoral projections for only seven climate-vulnerable sectors; bank-level projections for services sectors were collected in the CBES templates but never published. All correlation-based conclusions carry $n = 7$, are statistically insignificant by construction, and are claims about the absence of positive information and its bound, not about magnitude.

Second, the identification of the sign is incomplete by design. The negative correlation holds against pre-pandemic levels but reverses under sector-specific pre-trend counterfactuals and vanishes on rates per active company; neither the level nor the trend baseline is more credible than the other on annual counts of 6 to 70 per sector, so the sign of the seven-sector backtest is not identified, and we report a bound rather than a point. Resolving it would require a sector-level counterfactual insolvency model whose own validity is precisely what a backtest is meant to test.

Third, the evidence comes from one episode with an imperfect analogy to a transition. The 2021–2024 crisis is one realisation, driven by war and gas scarcity rather than carbon policy; the producer/user asymmetry means the extraction sector's realisation cannot be scored against a transition scenario. Accumulating future episodes, and future, shorter-horizon scenario vintages [27], is the only remedy.

Fourth, there is a scope mismatch. The tested object is the published sectoral ranking, confronted with firm-population insolvencies; the CBES's own quantitative object, 30-year impairments on participating banks' books, remains unobservable and untested. The most bank-relevant observable margin, compulsory liquidation, is uninformative in either direction, which further limits the credit-risk reading.

Fifth, the design is descriptive. The window is saturated with interventions (CIGA, EBRS/EBDS, the wider post-pandemic recovery); no causal effect of energy prices on insolvencies is identified. The difference-in-differences estimate is indicative only, with 12 clusters [35] and statistically insignificant coefficients, and the powered flagged-versus-rest test is also insignificant.

Sixth, measurement is imperfect. The CBES values are the authors' digitisation, precise to $\pm 0.5$ pp, which is immaterial for ranks (minimum adjacent gap 2.01 pp) but not exact, and the underlying values were not requested from the Bank before digitising. Under the official definition the aggregate reconciles exactly with published statistics, but industry is unrecorded for 1.2% of in-window records, and coverage is England and Wales only (no Northern Ireland; Scotland excluded to match the official E&W statistics).

Seventh, insolvency is not impairment. Company insolvency is one margin of credit distress; forbearance, restructuring, equity injections, and exit by dissolution are others. A backtest on banks' realised sectoral impairment charges (data not publicly available at this granularity) could order sectors differently.

Eighth, the licence for the test is conditional. We do not document that supervisors and banks consume CBES-style sectoral rankings as near-term watchlists, so the exercise is framed as a hypothetical-use test; if such rankings are in fact not so used, the scope mismatch is the whole story rather than a caveat.

## 9. Conclusion

Supervisory climate stress tests have never been validated against realised credit outcomes, and no protocol existed for doing so. This paper supplies both a reusable, fully open validation protocol and its first application, to the Bank of England's 2021 CBES, whose first realised transition-like stress arrived, in the form of the 2021–2024 energy crisis, with its wholesale phase beginning roughly eight months before the projections were published. The aggregate credit event was severe: 19,694 excess company insolvencies over the analysed sectors, one third above a flat 2019 baseline. But the published Late Action sectoral ranking carried no detectable positive information about the near-term allocation of that stress. Every rank correlation against pre-pandemic levels is negative and none is significant at $n = 7$ (exact null $P(\rho \le -0.321) = 0.249$; joint $p \approx 0.157$), the energy-intensity gradient of the excess is flat to inverted, and the sectors the scenarios rank safest, food manufacturing and agriculture, bore the heaviest realised burden while a targeted fiscal shield covered the sectors ranked most vulnerable. The negative sign is not robust: it reverses to $+0.14$ under sector-specific pre-trend counterfactuals and to $+0.04$ on insolvency rates per active company, so the honest statement is the absence of positive information, bounded, not a demonstrated inversion. None of this falsifies the CBES's 30-year bank-book projections, which were never insolvency forecasts. What it establishes is that a realised outcome can only test the net-of-policy version of a sectoral ranking, and that a scenario omitting the fiscal reaction function will systematically misorder net-of-policy outcomes, because governments reliably shield the sectors scenarios flag. The remedy is not fewer scenarios but testable ones: machine-readable sectoral outputs, shorter stated horizons, explicit declarations of what the rankings are meant to order and whether they are gross or net of policy reaction, and a standing commitment to backtesting as realisations accumulate. This paper supplies the protocol, the first application, and the data to repeat it.

---

## Data and code availability

All analysis inputs are open data: Insolvency Service record-level company insolvency statistics (May 2026 release), ONS UK Environmental Accounts energy-intensity tables, DESNZ Quarterly Energy Prices table 3.4.1, and ONS UK Business Counts (active enterprises by legal status and industry, retrieved via the Nomis API), all used under the Open Government Licence v3 [12,13,34,37]. The Bank of England CBES results publication is © Bank of England and is not redistributed with this paper; readers can obtain it from the Bank's website via the landing page cited in [1], and the authors' digitised values of Chart 4.4 are provided in machine-readable form (`data/processed/cbes_chart44_sectoral.csv`) with the attribution stated in Section 4.3. The complete pipeline (download manifests with checksums; cleaning, analysis, red-team, and figure code, `code/01_download.py` through `code/04_figures.py`; the processed datasets; and the visual-abstract script) reproduces every number, table, and figure in this paper from public sources. NGFS scenario data underlying the CBES are accessible via the NGFS Scenario Explorer [36] (registration required); this paper uses the NGFS Delayed Transition scenario only as operationalised by the Bank in [1].

## Acknowledgements and attribution

Contains public sector information licensed under the Open Government Licence v3.0 (Insolvency Service, DESNZ, ONS). ONS data © Crown copyright, used under OGL v3.0. CBES sectoral values are the authors' own digitisation of Chart 4.4 of: Bank of England, Results of the 2021 Climate Biennial Exploratory Scenario (May 2022), © Bank of England; the chart itself is not reproduced.

---

## References

[1] Bank of England (2022). Results of the 2021 Climate Biennial Exploratory Scenario (CBES). 24 May 2022. https://www.bankofengland.co.uk/stress-testing/2022/results-of-the-2021-climate-biennial-exploratory-scenario

[2] Bank of England (2021). Key elements of the 2021 Biennial Exploratory Scenario: Financial risks from climate change. 8 June 2021. https://www.bankofengland.co.uk/stress-testing/2021/key-elements-2021-biennial-exploratory-scenario-financial-risks-climate-change

[3] NGFS (2021). NGFS Climate Scenarios for Central Banks and Supervisors (Phase II). Network for Greening the Financial System, June 2021. https://www.ngfs.net/en/publications-and-statistics/publications/ngfs-climate-scenarios-central-banks-and-supervisors

[4] Baudino, P., and Svoronos, J.-P. (2021). Stress-testing banks for climate change: a comparison of practices. FSI Insights on policy implementation No 34, Bank for International Settlements. https://www.bis.org/fsi/publ/insights34.htm

[5] European Central Bank (2022). 2022 Climate Risk Stress Test. ECB Banking Supervision, July 2022. https://doi.org/10.2866/97350 (report: https://www.bankingsupervision.europa.eu/ecb/pub/pdf/ssm.climate_stress_test_report.20220708~2e3cc0999f.en.pdf)

[6] Borio, C., Drehmann, M., and Tsatsaronis, K. (2014). Stress-testing macro stress testing: Does it live up to expectations? Journal of Financial Stability, 12, 3–15. https://doi.org/10.1016/j.jfs.2013.06.001

[7] Alfaro, R., and Drehmann, M. (2009). Macro stress tests and crises: what can we learn? BIS Quarterly Review, December 2009. https://www.bis.org/publ/qtrpdf/r_qt0912e.htm

[8] Philippon, T., Pessarossi, P., and Camara, B. (2017). Backtesting European stress tests. NBER Working Paper 23083. https://doi.org/10.3386/w23083

[9] Frame, W. S., Gerardi, K., and Willen, P. S. (2015). The failure of supervisory stress testing: Fannie Mae, Freddie Mac, and OFHEO. Federal Reserve Bank of Boston Working Paper 15-4. https://www.bostonfed.org/publications/research-department-working-paper/2015/the-failure-of-supervisory-stress-testing-fannie-mae-freddie-mac-and-ofheo.aspx (SSRN: https://doi.org/10.2139/ssrn.2593492)

[10] Glasserman, P., and Tangirala, G. (2016). Are the Federal Reserve's stress test results predictable? Journal of Alternative Investments, 18(4), 82–97. https://doi.org/10.3905/jai.2016.18.4.082

[11] Acharya, V. V., Berner, R., Engle, R. F., Jung, H., Stroebel, J., Zeng, X., and Zhao, Y. (2023). Climate stress testing. Annual Review of Financial Economics, 15, 291–326. https://doi.org/10.1146/annurev-financial-110921-101555

[12] Department for Energy Security and Net Zero (2026). Quarterly Energy Prices, table 3.4.1: Prices of fuels purchased by non-domestic consumers in the UK excluding CCL. https://www.gov.uk/government/statistical-data-sets/gas-and-electricity-prices-in-the-non-domestic-sector

[13] Insolvency Service (2026). Company Insolvency Statistics: May 2026 (record-level data, data tables, long-run series). https://www.gov.uk/government/statistics/company-insolvencies-may-2026

[14] Department for Business, Energy & Industrial Strategy / DESNZ (2022). Energy Bill Relief Scheme: help for businesses and other non-domestic customers. https://www.gov.uk/guidance/energy-bill-relief-scheme-help-for-businesses-and-other-non-domestic-customers

[15] Department for Energy Security and Net Zero (2023). Energy Bills Discount Scheme. https://www.gov.uk/guidance/energy-bills-discount-scheme

[16] Corporate Insolvency and Governance Act 2020 (c. 12). https://www.legislation.gov.uk/ukpga/2020/12/contents

[17] Battiston, S., Mandel, A., Monasterolo, I., Schütze, F., and Visentin, G. (2017). A climate stress-test of the financial system. Nature Climate Change, 7, 283–288. https://doi.org/10.1038/nclimate3255

[18] Monasterolo, I. (2020). Climate change and the financial system. Annual Review of Resource Economics, 12, 299–320. https://doi.org/10.1146/annurev-resource-110119-031134

[19] Campiglio, E., Dafermos, Y., Monnin, P., Ryan-Collins, J., Schotten, G., and Tanaka, M. (2018). Climate change challenges for central banks and financial regulators. Nature Climate Change, 8, 462–468. https://doi.org/10.1038/s41558-018-0175-0

[20] Vermeulen, R., Schets, E., Lohuis, M., Kölbl, B., Jansen, D.-J., and Heeringa, W. (2021). The heat is on: A framework for measuring financial stress under disruptive energy transition scenarios. Ecological Economics, 190, 107205. https://doi.org/10.1016/j.ecolecon.2021.107205

[21] Alogoskoufis, S., Dunz, N., Emambakhsh, T., Hennig, T., Kaijser, M., Kouratzoglou, C., Muñoz, M. A., Parisi, L., and Salleo, C. (2021). ECB economy-wide climate stress test: Methodology and results. ECB Occasional Paper 281. https://doi.org/10.2866/460490

[22] Reinders, H. J., Schoenmaker, D., and van Dijk, M. A. (2023). A finance approach to climate stress testing. Journal of International Money and Finance, 131, 102797. https://doi.org/10.1016/j.jimonfin.2022.102797

[23] Pindyck, R. S. (2013). Climate change policy: What do the models tell us? Journal of Economic Literature, 51(3), 860–872. https://doi.org/10.1257/jel.51.3.860

[24] Chenet, H., Ryan-Collins, J., and van Lerven, F. (2021). Finance, climate-change and radical uncertainty: Towards a precautionary approach to financial policy. Ecological Economics, 183, 106957. https://doi.org/10.1016/j.ecolecon.2021.106957

[25] Fiedler, T., Pitman, A. J., Mackenzie, K., Wood, N., Jakob, C., and Perkins-Kirkpatrick, S. E. (2021). Business risk and the emergence of climate analytics. Nature Climate Change, 11, 87–94. https://doi.org/10.1038/s41558-020-00984-6

[26] Trust, S., Joshi, S., Lenton, T., and Oliver, J. (2023). The Emperor's New Climate Scenarios: Limitations and assumptions of commonly used climate-change scenarios in financial services. Institute and Faculty of Actuaries and University of Exeter, July 2023. https://actuaries.org.uk/media/qeydewmk/the-emperor-s-new-climate-scenarios.pdf

[27] NGFS (2025). NGFS Short-term Climate Scenarios for central banks and supervisors. Network for Greening the Financial System, May 2025. https://www.ngfs.net/en/publications-and-statistics/publications/ngfs-short-term-climate-scenarios-central-banks-and-supervisors

[28] Parlatore, C., and Philippon, T. (2025). Designing stress scenarios. Journal of Finance, 80(2), 833–873. https://doi.org/10.1111/jofi.13422

[29] Kilian, L. (2008). The economic effects of energy price shocks. Journal of Economic Literature, 46(4), 871–909. https://doi.org/10.1257/jel.46.4.871

[30] Guan, Y., Yan, J., Shan, Y., Zhou, Y., Hang, Y., Li, R., Liu, Y., Liu, B., Nie, Q., Bruckner, B., Feng, K., and Hubacek, K. (2023). Burden of the global energy price crisis on households. Nature Energy, 8, 304–316. https://doi.org/10.1038/s41560-023-01209-8

[31] Moll, B., Schularick, M., and Zachmann, G. (2023). The power of substitution: The great German gas debate in retrospect. Brookings Papers on Economic Activity, Fall 2023, 395–481. https://doi.org/10.1353/eca.2023.a935431

[32] Gourinchas, P.-O., Kalemli-Özcan, Ş., Penciakova, V., and Sander, N. (2025). SME failures under large liquidity shocks: an application to the COVID-19 crisis. Journal of the European Economic Association, 23(2), 431–480. https://doi.org/10.1093/jeea/jvae041

[33] NGFS (2022). Not too late: Confronting the growing odds of a late and disorderly transition. Network for Greening the Financial System, September 2022. https://www.ngfs.net/sites/default/files/media/2022/09/07/not_too_late_-_confronting_the_growing_odds_of_a_late_and_disorderly_transition.pdf

[34] Office for National Statistics (2026). Energy use: by industry reallocated to final consumer and energy intensity (UK Environmental Accounts), release 5 June 2026. https://www.ons.gov.uk/economy/environmentalaccounts/datasets/ukenvironmentalaccountsenergyreallocatedenergyconsumptionandenergyintensityunitedkingdom

[35] Cameron, A. C., Gelbach, J. B., and Miller, D. L. (2008). Bootstrap-based improvements for inference with clustered errors. Review of Economics and Statistics, 90(3), 414–427. https://doi.org/10.1162/rest.90.3.414

[36] NGFS. NGFS Scenarios Portal. https://www.ngfs.net/ngfs-scenarios-portal/

[37] Office for National Statistics (2026). UK Business Counts: enterprises by industry and legal status (IDBR), dataset NM_142_1, retrieved via the Nomis API. https://www.nomisweb.co.uk/datasets/idbrent

[38] Ramadiah, A., Fricke, D., and Caccioli, F. (2022). Backtesting macroprudential stress tests. Journal of Economic Dynamics and Control, 137, 104333. https://doi.org/10.1016/j.jedc.2022.104333

[39] Office for National Statistics (2022). Rising business insolvencies and high energy prices. 7 October 2022. https://www.ons.gov.uk/businessindustryandtrade/changestobusiness/bankruptcyinsolvency/articles/risingbusinessinsolvenciesandhighenergyprices/2022-10-07

[40] Deng, M., Leippold, M., Wagner, A. F., and Wang, Q. (2022). Stock prices and the Russia-Ukraine war: Sanctions, energy and ESG. Swiss Finance Institute Research Paper / CEPR Discussion Paper 17207. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4121382

---

## Appendix

### Table A1: Baseline sensitivity of the aggregate excess (E&W, 2021Q3–2024Q4)

Actual insolvencies over the 18 analysed sections: 78,588 (official definition); the all-section E&W official total over the window is 79,650, and the all-section broad total is 80,625. Expected = baseline construction over the 14-quarter window. Source: `data/processed/baseline_sensitivity.csv`; all-section totals from `RESULTS.md` §7.3.

| Baseline | Expected (official) | Excess | % excess | % excess (broad) |
|---|---|---|---|---|
| Flat 2019 [headline] | 58,894 | +19,694 | +33.4% | +31.0% |
| 2019 seasonal-matched | 58,729 | +19,859 | +33.8% | +31.4% |
| 2017–19 average | 54,268 | +24,320 | +44.8% | +31.6% |
| Linear pre-trend 2016–19, extrapolated | 69,738 | +8,850 | +12.7% | +12.2% |

The near-identity of the broad-definition 2017–19 variant ($+31.6\%$) is an artefact of bulk-processed cases inflating 2017–18 broad counts. Official counts were rising steeply pre-COVID, so an average-based baseline raises the measured excess while a trend-based counterfactual roughly halves it.

### Table A2: Realised excess insolvencies by SIC section (E&W, official definition, 2021Q3–2024Q4 vs 2019)

Sections O, T, U (negligible corporate insolvency exposure) and V (industry not captured) excluded. Intensity: ONS 2019 energy use per £ million GVA, reallocated to final consumer. Source: `data/processed/excess_by_section.csv`.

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
| E | Water supply; sewerage and waste | −8.4% | −12.1% | 3.72 |

### Table A3: Full rank-correlation grid, CBES scenario projections vs realised excess insolvencies (level baselines)

Spearman $\rho$ (exact two-sided $p$), $n = 7$ CBES sectors except where noted. Early Action ranks the seven sectors identically to Late Action, so its correlations coincide. Source: `data/processed/rank_correlations.csv`.

| Scenario | Variant | $n$ | $\rho$ | $p$ |
|---|---|---|---|---|
| Late Action | official, 2021Q3–2024Q4 [headline] | 7 | −0.321 | 0.482 |
| Late Action | official, 2022Q2–2024Q4 (post-CIGA) | 7 | −0.500 | 0.253 |
| Late Action | broad def., 2021Q3–2024Q4 | 7 | −0.536 | 0.215 |
| Late Action | broad def., 2022Q2–2024Q4 | 7 | −0.643 | 0.119 |
| Late Action | official, CVL-only, 2021Q3–2024Q4 | 6 | −0.200 | 0.704 |
| Late Action | official, administration-only | 6 | −0.314 | 0.544 |
| Late Action | official, compulsory-only, 2023Q1–2024Q4 | 7 | −0.036 | 0.939 |
| Early Action | (identical ranking to Late Action) | 7 | −0.321 | 0.482 |
| No Additional Action | official, 2021Q3–2024Q4 | 7 | +0.214 | 0.645 |
| No Additional Action | official, 2022Q2–2024Q4 | 7 | +0.179 | 0.702 |
| No Additional Action | broad def., 2021Q3–2024Q4 | 7 | −0.143 | 0.760 |
| No Additional Action | broad def., 2022Q2–2024Q4 | 7 | +0.036 | 0.939 |
| No Additional Action | official, CVL-only | 6 | −0.029 | 0.957 |
| No Additional Action | official, compulsory-only, 2023Q1–2024Q4 | 7 | +0.357 | 0.432 |

Headline-window Pearson correlation, Late Action vs official excess: $r = -0.438$ ($p = 0.326$).

### Table A4: Difference-in-differences estimates, high vs low energy-intensity terciles

Dependent variable: $\log(1 + \text{quarterly insolvencies})$, equation (3), 2019Q1–2024Q4; high tercile $\{\text{A, B, C, D, E, H}\}$ (top third by 2019 energy intensity), low tercile $\{\text{J, K, L, M, N, P}\}$ (bottom third; middle six sections dropped); section and quarter fixed effects; post = 2021Q3 onwards; SEs clustered by section (12 clusters; inference indicative only). Source: `data/processed/did_estimates.csv`.

| Specification | $\mathrm{high} \times \mathrm{post}$ (log points) | SE | $p$ | $n$ |
|---|---|---|---|---|
| Official definition | −0.093 | 0.077 | 0.231 | 288 |
| Broad definition | −0.115 | 0.075 | 0.123 | 288 |

### Table A5: Dating the energy price shock (DESNZ QEP 3.4.1, non-domestic, excl. CCL)

Source: `data/processed/shock_dating.csv`.

| Metric | Value |
|---|---|
| Gas, 2019 average | 2.333 p/kWh |
| Electricity, 2019 average | 12.239 p/kWh |
| First quarter gas $\geq 2 \times$ 2019 average | 2022Q2 |
| Gas peak | 2023Q1: 6.925 p/kWh ($2.97 \times$ 2019) |
| Electricity peak | 2023Q4: 27.898 p/kWh ($2.28 \times$ 2019) |
| Analysis window | 2021Q3–2024Q4 |

### Table A6: The $n = 7$ evidence, quantified exactly

Exact permutation over the $7! = 5040$ orderings; joint permutation across the six Late Action variants (labels permuted once, jointly); power by 200,000-draw Gaussian-copula simulation. Source: `data/processed/redteam_evidence.csv`.

| Quantity | Value |
|---|---|
| Exact null $P(\rho \le -0.321)$ | 0.249 |
| Exact null $P(\rho \le -0.5)$ | 0.133 |
| Exact null $P(\rho \le -0.643)$ | 0.055 |
| Joint exact $P(\text{all six variants} < 0)$ | 0.157 |
| Joint exact $P(\text{mean } \rho \le -0.373)$ | 0.153 |
| Power $P(\text{sample } \rho > 0 \mid \text{true } \rho_s = 0.3)$ | 0.740 |
| Power $P(\text{sample } \rho > 0 \mid \text{true } \rho_s = 0.5)$ | 0.876 |
| Power $P(\text{sample } \rho > 0 \mid \text{true } \rho_s = 0.7)$ | 0.963 |
| Power $P(\text{sample } \rho > 0 \mid \text{true } \rho_s = 0.9)$ | 0.998 |

### Table A7: Window start and end grid (Late Action, official definition, level baseline)

Spearman $\rho$; positive in 0 of 9 cells. Source: `data/processed/redteam_window_grid.csv`.

| start \ end | 2023Q4 | 2024Q4 | 2025Q4 |
|---|---|---|---|
| 2021Q3 (shock onset) | −0.214 | −0.321 | −0.464 |
| 2022Q2 (post-CIGA) | −0.536 | −0.500 | −0.577 |
| 2022Q3 (post-publication) | −0.536 | −0.500 | −0.500 |

### Table A8: Leave-one-out, both directions (Late Action, official definition, headline window)

Spearman $\rho$ on the remaining six sectors. Source: `data/processed/redteam_leave_one_out.csv`.

| Excluded sector | $\rho$ ($n = 6$) |
|---|---|
| Petroleum & gas extraction, mining | −0.600 (favourable) |
| Forestry & fishing | −0.429 |
| Gas, steam, electricity & AC supply | −0.314 |
| Manufacturing (other) | −0.257 |
| Manufacturing (coke & petroleum) | −0.257 (unfavourable) |
| Manufacturing (food) | −0.143 |
| Crop & animal production | −0.143 |

### Table A9: Sector-mapping perturbation and exposure weighting

Left: Spearman $\rho$ range across the 36 defensible SIC mappings (`data/processed/redteam_mapping_grid.csv`). Right: unweighted versus CBES-exposure-weighted rank correlation (`data/processed/redteam_exposure_weighted.csv`).

| Mapping variant | $\rho$ range | Positive |
|---|---|---|
| Official, headline window | [−0.429, −0.072] | 0 of 36 |
| Official, post-CIGA | [−0.536, −0.286] | 0 of 36 |
| Broad, headline window | [−0.679, +0.036] | 2 of 36 |

| Weighting variant | Unweighted $\rho$ | Exposure-weighted $\rho$ |
|---|---|---|
| Official headline | −0.321 | −0.362 |
| Official post-CIGA | −0.500 | −0.365 |
| Broad headline | −0.536 | −0.705 |
